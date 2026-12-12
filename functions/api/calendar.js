// Cloudflare Pages Function: /api/calendar
// Fetches the troop's public Google Calendar feed so the calendar page can
// show it in the site's own style (browsers can't read Google's feed directly).
const FEED = "https://calendar.google.com/calendar/ical/miamitroop143%40gmail.com/public/basic.ics";

export async function onRequestGet() {
  try {
    const res = await fetch(FEED, { cf: { cacheTtl: 600, cacheEverything: true } });
    if (!res.ok) throw new Error("Google returned " + res.status);
    return new Response(await res.text(), {
      headers: {
        "content-type": "text/calendar; charset=utf-8",
        "cache-control": "public, max-age=600",
      },
    });
  } catch (err) {
    return new Response("Calendar unavailable: " + err.message, { status: 502 });
  }
}
