// Miami Troop 143: Cloudflare Worker
// Serves the static site from /site, plus:
//  /api/calendar  reads the troop's public Google Calendar so the calendar
//                 page can draw it in the site's own style.
//  /api/contact   emails contact-form messages to miamitroop143@gmail.com
//                 through Cloudflare Email Routing (binding CONTACT_EMAIL).
import { EmailMessage } from "cloudflare:email";

const TO = "miamitroop143@gmail.com";
const FROM = "website@miamitroop143.com";
const FEED = "https://calendar.google.com/calendar/ical/miamitroop143%40gmail.com/public/basic.ics";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/calendar") {
      try {
        const res = await fetch(FEED, { cf: { cacheTtl: 600, cacheEverything: true } });
        if (!res.ok) throw new Error("Google returned " + res.status);
        return new Response(await res.text(), {
          headers: { "content-type": "text/calendar; charset=utf-8", "cache-control": "public, max-age=600" },
        });
      } catch (err) {
        return new Response("Calendar unavailable: " + err.message, { status: 502 });
      }
    }
    if (url.pathname === "/api/contact") {
      if (request.method !== "POST") return json({ ok: false, error: "POST only" }, 405);
      return contact(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};

function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json" } });
}

const clean = (v, max) => String(v || "").replace(/\r/g, "").trim().slice(0, max);
const oneLine = (v, max) => clean(v, max).replace(/\n/g, " ");

async function contact(request, env) {
  let data;
  try { data = await request.json(); } catch { return json({ ok: false, error: "bad request" }, 400); }
  if (data.botcheck) return json({ ok: true }); // honeypot: pretend success for bots
  const name = oneLine(data.name, 120), email = oneLine(data.email, 200);
  const subject = oneLine(data.subject, 200), message = clean(data.message, 5000);
  if (!name || !message || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
    return json({ ok: false, error: "Please fill in your name, a valid email and a message." }, 400);
  }
  if (!env.CONTACT_EMAIL) return json({ ok: false, error: "not configured" }, 503);
  const body = `New message from the miamitroop143.com contact form\n\nName: ${name}\nEmail: ${email}\nSubject: ${subject}\n\n${message}\n`;
  const raw = [
    `From: Troop 143 Website <${FROM}>`,
    `To: ${TO}`,
    `Reply-To: ${name} <${email}>`,
    `Subject: Website: ${subject || "New message"}`,
    `Message-ID: <${crypto.randomUUID()}@miamitroop143.com>`,
    `Date: ${new Date().toUTCString()}`,
    "MIME-Version: 1.0",
    "Content-Type: text/plain; charset=utf-8",
    "Content-Transfer-Encoding: 8bit",
    "",
    body,
  ].join("\r\n");
  try {
    await env.CONTACT_EMAIL.send(new EmailMessage(FROM, TO, raw));
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: "send failed" }, 502);
  }
}
