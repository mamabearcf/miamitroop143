// Miami Troop 143: shared page behavior
(function () {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // Flapping eagle on the home page: flaps when the page opens, and again on tap/click
  const eagle = $(".eagle-fly");
  if (eagle && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const flap = () => { eagle.classList.remove("flap"); void eagle.offsetWidth; eagle.classList.add("flap"); };
    flap();
    eagle.addEventListener("click", flap);
    eagle.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); flap(); } });
  }

  // Mobile menu
  const toggle = $(".nav-toggle"), nav = $(".main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open);
    });
  }

  // Shrink header + back-to-top
  const header = $(".site-header"), top = $(".to-top");
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle("scrolled", y > 60);
    top && top.classList.toggle("show", y > 600);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  top && top.addEventListener("click", () => window.scrollTo({ top: 0 }));

  // Reveal on scroll
  const io = "IntersectionObserver" in window ? new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.12 }) : null;
  $$(".reveal").forEach((el) => (io ? io.observe(el) : el.classList.add("in")));

  // Count-up numbers
  const fmt = (n) => n.toLocaleString("en-US");
  const counters = $$("[data-count]");
  const cio = "IntersectionObserver" in window ? new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target, end = +el.dataset.count, suffix = el.dataset.suffix || "";
      const t0 = performance.now(), dur = 1600;
      const step = (t) => {
        const p = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
        el.textContent = fmt(v) + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
      cio.unobserve(el);
    });
  }, { threshold: 0.5 }) : null;
  counters.forEach((el) => (cio ? cio.observe(el) : null));

  // Next meeting line (Wednesdays 7:00-8:30 pm, Miami time)
  const next = $("[data-next-meeting]");
  if (next) {
    const now = new Date();
    const d = new Date(now);
    const day = d.getDay();
    let add = (3 - day + 7) % 7;
    const endToday = new Date(now); endToday.setHours(20, 30, 0, 0);
    if (add === 0 && now > endToday) add = 7;
    d.setDate(d.getDate() + add); d.setHours(19, 0, 0, 0);
    const inMeeting = add === 0 && now >= d && now <= endToday;
    const label = inMeeting ? "happening right now!"
      : add === 0 ? "tonight at 7 pm"
      : add === 1 ? "tomorrow at 7 pm"
      : d.toLocaleDateString("en-US", { weekday: "long", month: "short", day: "numeric" }) + " at 7 pm";
    next.innerHTML = "Next meeting: <b>" + label + "</b> · always check the chat for changes";
  }

  // Camping checklists: remember ticks on this device
  $$(".checklist input[type=checkbox]").forEach((box) => {
    const key = "t143:" + box.id;
    try { box.checked = localStorage.getItem(key) === "1"; } catch (e) {}
    box.addEventListener("change", () => { try { localStorage.setItem(key, box.checked ? "1" : "0"); } catch (e) {} });
  });
  const clear = $("[data-clear-lists]");
  clear && clear.addEventListener("click", () => {
    $$(".checklist input[type=checkbox]").forEach((b) => { b.checked = false; try { localStorage.removeItem("t143:" + b.id); } catch (e) {} });
  });
  const print = $("[data-print]");
  print && print.addEventListener("click", () => window.print());

  // Contact form → troop Gmail via the site's own /api/contact
  const form = $("#contact-form");
  if (form) {
    form.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const msg = $(".form-msg", form) || form.appendChild(Object.assign(document.createElement("div"), { className: "form-msg" }));
      const btn = $("button[type=submit]", form);
      if (form.botcheck && form.botcheck.checked) return;
      btn.disabled = true; btn.textContent = "Sending…";
      try {
        const data = Object.fromEntries(new FormData(form));
        data.botcheck = form.botcheck && form.botcheck.checked;
        const res = await fetch("/api/contact", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data),
        });
        const out = await res.json().catch(() => ({}));
        if (!out.ok) throw new Error(out.error || "send failed");
        msg.hidden = false; msg.className = "form-msg ok";
        msg.textContent = "Thanks for submitting! We'll get back to you soon.";
        form.reset();
      } catch (e) {
        msg.hidden = false; msg.className = "form-msg err";
        msg.innerHTML = 'Sorry, that didn\'t go through. Please email us at <a href="mailto:miamitroop143@gmail.com">miamitroop143@gmail.com</a>.';
      } finally {
        btn.disabled = false; btn.textContent = "Submit";
      }
    });
  }
})();
