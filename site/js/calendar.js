// Miami Troop 143: calendar page
// Reads the troop Google Calendar (via /api/calendar) and draws a month grid
// or an agenda list in the site's colors. Click an event for details.
(function () {
  const root = document.getElementById("troop-calendar");
  if (!root) return;
  const TZ = "America/New_York";
  const GCAL = "https://calendar.google.com/calendar/embed?src=miamitroop143%40gmail.com&ctz=America%2FNew_York";

  const grid = root.querySelector(".cal-body");
  const title = root.querySelector(".cal-title");
  const pop = document.getElementById("cal-pop");
  let view = window.matchMedia("(max-width: 700px)").matches ? "agenda" : "month";
  let cursor = new Date(); cursor.setDate(1); cursor.setHours(0, 0, 0, 0);
  let comps = null;

  const esc = (s) => String(s || "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const sameDay = (a, b) => a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate();
  const tFmt = (d) => d.toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit", timeZone: TZ }).replace(":00", "");
  const dFmt = (d, o) => d.toLocaleDateString("en-US", Object.assign({ timeZone: TZ }, o));

  function status(html) { grid.innerHTML = '<div class="cal-status">' + html + "</div>"; }

  async function load() {
    status("Loading the troop calendar…");
    try {
      const res = await fetch("/api/calendar");
      if (!res.ok) throw new Error(res.status);
      const jcal = ICAL.parse(await res.text());
      const cal = new ICAL.Component(jcal);
      cal.getAllSubcomponents("vtimezone").forEach((tz) => ICAL.TimezoneService.register(tz));
      comps = cal.getAllSubcomponents("vevent").map((v) => new ICAL.Event(v));
      render();
    } catch (e) {
      status('We couldn\'t load the calendar right now. <a href="' + GCAL + '" target="_blank" rel="noopener">Open it in Google Calendar</a>.');
    }
  }

  // All occurrences between from and to (JS Dates)
  function occurrences(from, to) {
    const out = [];
    for (const ev of comps) {
      if (ev.isRecurrenceException && ev.isRecurrenceException()) continue;
      const allDay = ev.startDate.isDate;
      const durMs = ev.duration ? ev.duration.toSeconds() * 1000 : 0;
      const push = (start, item) => {
        const s = start.toJSDate();
        const e = new Date(s.getTime() + durMs);
        if (e < from || s > to) return;
        out.push({ start: s, end: e, allDay, title: item.summary, where: item.location, desc: item.description });
      };
      if (ev.isRecurring()) {
        const it = ev.iterator();
        let next, guard = 0;
        while ((next = it.next()) && guard++ < 1500) {
          const js = next.toJSDate();
          if (js > to) break;
          const det = ev.getOccurrenceDetails(next);
          push(det.startDate, det.item);
        }
      } else {
        push(ev.startDate, ev);
      }
    }
    return out.sort((a, b) => a.start - b.start);
  }

  function render() {
    root.querySelectorAll(".seg button[data-view]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.view === view));
    if (view === "month") renderMonth(); else renderAgenda();
  }

  function chip(o) {
    const meet = /meeting/i.test(o.title || "");
    const label = (o.allDay ? "" : tFmt(o.start) + " ") + (o.title || "(no title)");
    const b = document.createElement("button");
    b.className = "ev" + (meet ? " meeting" : "");
    b.type = "button";
    b.textContent = label;
    b.title = label;
    b.addEventListener("click", () => show(o));
    return b;
  }

  function renderMonth() {
    const y = cursor.getFullYear(), m = cursor.getMonth();
    title.textContent = cursor.toLocaleDateString("en-US", { month: "long", year: "numeric" });
    const first = new Date(y, m, 1);
    const start = new Date(first); start.setDate(1 - first.getDay());
    const end = new Date(start); end.setDate(start.getDate() + 42);
    const occ = occurrences(start, end);
    const wrap = document.createElement("div");
    wrap.className = "cal-grid";
    ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].forEach((d) => {
      const h = document.createElement("div"); h.className = "dow"; h.textContent = d; wrap.appendChild(h);
    });
    const today = new Date();
    for (let i = 0; i < 42; i++) {
      const d = new Date(start); d.setDate(start.getDate() + i);
      const cell = document.createElement("div");
      cell.className = "day" + (d.getMonth() !== m ? " other" : "") + (sameDay(d, today) ? " today" : "");
      cell.innerHTML = '<span class="dnum">' + String(d.getDate()).padStart(2, "0") + "</span>";
      const dayEnd = new Date(d); dayEnd.setDate(d.getDate() + 1);
      occ.filter((o) => o.start < dayEnd && (o.end > d || (o.end.getTime() === o.start.getTime() && sameDay(o.start, d))))
        .forEach((o) => cell.appendChild(chip(o)));
      wrap.appendChild(cell);
    }
    grid.replaceChildren(wrap);
  }

  function renderAgenda() {
    const from = new Date(); from.setHours(0, 0, 0, 0);
    const to = new Date(from); to.setMonth(to.getMonth() + 4);
    title.textContent = "Coming Up";
    const occ = occurrences(from, to);
    if (!occ.length) { status("Nothing on the calendar yet. Check back soon!"); return; }
    const ul = document.createElement("ul"); ul.className = "agenda";
    occ.forEach((o) => {
      const li = document.createElement("li");
      li.innerHTML = '<div class="when">' + esc(dFmt(o.start, { weekday: "short", month: "short", day: "numeric" })) +
        "<br><small>" + (o.allDay ? "All day" : esc(tFmt(o.start) + " – " + tFmt(o.end))) + "</small></div>" +
        '<div><div class="what"></div>' + (o.where ? '<div class="where">📍 ' + esc(o.where) + "</div>" : "") + "</div>";
      const what = li.querySelector(".what");
      const a = document.createElement("a"); a.href = "#"; a.textContent = o.title || "(no title)";
      a.addEventListener("click", (e) => { e.preventDefault(); show(o); });
      what.appendChild(a);
      ul.appendChild(li);
    });
    grid.replaceChildren(ul);
  }

  function show(o) {
    pop.querySelector("h3").textContent = o.title || "(no title)";
    const when = o.allDay
      ? dFmt(o.start, { weekday: "long", month: "long", day: "numeric" })
      : dFmt(o.start, { weekday: "long", month: "long", day: "numeric" }) + ", " + tFmt(o.start) + " – " + tFmt(o.end);
    pop.querySelector(".meta").textContent = when + (o.where ? " · " + o.where : "");
    pop.querySelector(".desc").textContent = (o.desc || "").replace(/<[^>]+>/g, "");
    pop.hidden = false;
    pop.querySelector("button").focus();
  }
  pop.addEventListener("click", (e) => { if (e.target === pop || e.target.closest("[data-close]")) pop.hidden = true; });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") pop.hidden = true; });

  root.querySelector("[data-prev]").addEventListener("click", () => { view = "month"; cursor.setMonth(cursor.getMonth() - 1); render(); });
  root.querySelector("[data-next]").addEventListener("click", () => { view = "month"; cursor.setMonth(cursor.getMonth() + 1); render(); });
  root.querySelector("[data-today]").addEventListener("click", () => { cursor = new Date(); cursor.setDate(1); cursor.setHours(0, 0, 0, 0); render(); });
  root.querySelectorAll(".seg button[data-view]").forEach((b) => b.addEventListener("click", () => { view = b.dataset.view; if (comps) render(); }));

  load();
})();
