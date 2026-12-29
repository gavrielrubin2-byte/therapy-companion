// Website motion: reveal on scroll, a note that types itself, a week tracker that fills in,
// a couple card that flips, and counters. Everything shown is fictional sample content.
(() => {
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const seen = (el, fn, t = 0.35) => {
    if (still || !("IntersectionObserver" in window)) return fn(true);
    const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { io.disconnect(); fn(false); } }), { threshold: t });
    io.observe(el);
  };
  // 1. sections and blocks rise in
  document.querySelectorAll(".block, .trio > div, .card-grid > .card, .demo-tile, .pv-tile, .pv-node, .pv-steps li, .stat, .ex-card, .aud, .feat, .steps4 li").forEach(el => {
    if (still) return; el.classList.add("rise"); seen(el, () => el.classList.add("in"), 0.15);
  });
  // 2. note types itself
  document.querySelectorAll("[data-type-lines]").forEach(box => {
    const lines = JSON.parse(box.dataset.typeLines), out = box.querySelector(".typed");
    seen(box, instant => {
      if (instant) { out.innerHTML = lines.map(l => `<p><b>${l[0]}</b> ${l[1]}</p>`).join(""); box.classList.add("done"); return; }
      let i = 0, j = 0, p = null;
      const tick = () => {
        if (i >= lines.length) { box.classList.add("done"); return; }
        if (!p) { p = document.createElement("p"); p.innerHTML = `<b>${lines[i][0]}</b> <span></span>`; out.appendChild(p); }
        const s = lines[i][1]; p.querySelector("span").textContent = s.slice(0, ++j);
        if (j >= s.length) { i++; j = 0; p = null; setTimeout(tick, 350); } else setTimeout(tick, 18);
      };
      tick();
    });
  });
  // 3. week tracker fills in, day by day
  document.querySelectorAll("[data-week]").forEach(w => {
    const done = w.dataset.week.split("").map(Number), dots = w.querySelectorAll(".day"), label = w.querySelector(".week-count");
    seen(w, instant => {
      let n = 0;
      done.forEach((d, k) => setTimeout(() => { if (d) { dots[k].classList.add("on"); n++; } label.textContent = `Done ${n} of the last ${k + 1} day${k ? "s" : ""}`; }, instant ? 0 : 260 * (k + 1)));
    });
  });
  // 4. couple card flips once "both answered"
  document.querySelectorAll(".flip").forEach(f => {
    seen(f, instant => setTimeout(() => f.classList.add("flipped"), instant ? 0 : 1400), 0.6);
    f.addEventListener("click", () => f.classList.toggle("flipped"));
    f.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); f.classList.toggle("flipped"); } });
  });
  // 5. counters
  document.querySelectorAll("[data-count]").forEach(c => {
    const end = +c.dataset.count, pre = c.dataset.pre || "";
    seen(c, instant => {
      if (instant) { c.textContent = pre + end; return; }
      const t0 = performance.now(), dur = 1100;
      const step = t => { const k = Math.min(1, (t - t0) / dur); c.textContent = pre + Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    });
  });
})();
// 6. insurance page: the sample claim ticks off each step as its section scrolls into view
document.querySelectorAll("[data-claim]").forEach(wrap => {
  const steps = [...wrap.querySelectorAll(".ins-step")], items = [...wrap.querySelectorAll(".ins-list li")], paid = wrap.querySelector(".ins-paid");
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const set = n => { // n = index of the step now in view
    steps.forEach((s, i) => s.classList.toggle("on", i === n || still));
    items.forEach((li, i) => { li.classList.toggle("done", i < n || (i === n && n === items.length - 1)); li.classList.toggle("now", i === n && n < items.length - 1); li.classList.toggle("cur", i === Math.max(0, n)); });
    // other looks: progress (0 to 1) for lines, rings and charts; chart points; phone dots; how many cards are stacked
    const len = items.length, done = Math.max(0, n + 1);
    wrap.style.setProperty("--p", n < 0 ? 0 : done / len); wrap.style.setProperty("--q", n < 1 ? 0 : n / (len - 1)); wrap.style.setProperty("--n", Math.max(0, n));
    wrap.querySelectorAll(".pt").forEach((pt, i) => pt.classList.toggle("on", i <= n));
    wrap.querySelectorAll(".phone-dots i").forEach((d, i) => { d.style.background = i === Math.max(0, n) ? "#fff" : ""; d.style.width = i === Math.max(0, n) ? "18px" : ""; });
    if (paid) paid.classList.toggle("show", n >= +(paid.dataset.show || 5));
  };
  if (still || !("IntersectionObserver" in window)) { set(items.length - 1); return; }
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) set(+x.target.dataset.i); }), { rootMargin: "-45% 0px -45% 0px" });
  steps.forEach(s => io.observe(s)); set(-1);
});
// 7. menu dropdowns: click or tap to open, Escape or a click elsewhere to close
(() => {
  const dds = [...document.querySelectorAll(".nav-dd")];
  const close = except => dds.forEach(d => { if (d !== except) { if (d.classList.contains("open")) { d.classList.add("shut"); d.addEventListener("mouseleave", () => d.classList.remove("shut"), { once: true }); } d.classList.remove("open"); d.querySelector("button").setAttribute("aria-expanded", "false"); } });
  dds.forEach(d => d.querySelector("button").addEventListener("click", ev => {
    ev.stopPropagation(); const open = !d.classList.contains("open"); close(d); d.classList.remove("shut"); if (!open) d.classList.add("shut");
    d.classList.toggle("open", open); ev.currentTarget.setAttribute("aria-expanded", String(open));
  }));
  document.addEventListener("click", ev => { if (!ev.target.closest(".nav-dd")) close(); });
  document.addEventListener("keydown", ev => { if (ev.key === "Escape") close(); });
})();
// 8. zoom effects tied to scrolling
(() => {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  // big product screenshots grow from 86% to full size as they scroll into view
  const shots = [...document.querySelectorAll(".wide-shot, .block .shot")];
  const tick = () => {
    const vh = innerHeight;
    shots.forEach(el => {
      const r = el.getBoundingClientRect(), k = Math.min(1, Math.max(0, (vh - r.top) / (vh * 0.75)));
      el.style.transform = `scale(${0.86 + 0.14 * k})`;
    });
  };
  if (shots.length) { addEventListener("scroll", () => requestAnimationFrame(tick), { passive: true }); tick(); }
  // cards and stat tiles pop up from smaller as they arrive
  const pops = document.querySelectorAll(".stat, .ex-card, .aud, .steps4 li, .pv-node");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }), { threshold: 0.25 });
    pops.forEach(el => { el.classList.remove("rise"); el.classList.add("zoom-in"); io.observe(el); });
  }
  // statistic numbers count up ("38%", "1 in 5", "Under 1%")
  document.querySelectorAll("[data-num]").forEach(el => {
    const m = el.dataset.num.match(/^(\D*)(\d+)(.*)$/); if (!m) return;
    const [, pre, n, post] = m, end = +n; el.textContent = pre + "0" + post;
    const io = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; io.disconnect();
      const t0 = performance.now(); const step = t => { const k = Math.min(1, (t - t0) / 1200); el.textContent = pre + Math.round(end * (1 - Math.pow(1 - k, 3))) + post; if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); }, { threshold: 0.5 });
    io.observe(el);
  });
})();
// 9. keep the section shortcuts sticking just under the menu bar, whatever its height
(() => { const h = document.querySelector(".site-header"); if (!h) return;
  const set = () => document.documentElement.style.setProperty("--hdr-h", h.offsetHeight + "px"); set(); addEventListener("resize", set); })();
// 10. keep wide dropdowns on screen: shift left if they would run off the right edge
(() => {
  const fit = dd => { const m = dd.querySelector(".mega"); if (!m || innerWidth <= 980) return; m.style.left = "-24px";
    requestAnimationFrame(() => { const r = m.getBoundingClientRect(), over = r.right - (innerWidth - 16); if (over > 0) m.style.left = (-24 - over) + "px"; }); };
  document.querySelectorAll(".nav-dd").forEach(dd => { dd.addEventListener("mouseenter", () => fit(dd)); dd.querySelector("button").addEventListener("click", () => fit(dd)); });
})();
// 11. cost calculator: estimates from each company's published fees (December 2026)
document.querySelectorAll("[data-calc]").forEach(c => {
  const $ = s => c.querySelector(s), out = k => c.querySelector(`[data-out="${k}"]`), money = n => "$" + Math.round(n).toLocaleString();
  const calc = () => {
    const n = +$("#c-n").value, ins = +$("#c-ins").value / 100, ai = $("#c-ai").checked, from = $("#c-from").value;
    const perMonth = n * 52 / 12, claims = perMonth * ins;
    let them = 0, more = false, how = [], notes = [];
    if (from === "sp") { them = 79; how.push("$79 plan"); if (ai) { them += 35; how.push("$35 AI"); } if (claims) { them += claims * 1.79; how.push(`${Math.round(claims)} claims × $1.79`); } }
    if (from === "tn") { them = 69; how.push("$69 plan"); if (ai) { them += 40; how.push("$40 AI"); } if (claims) { them += claims * 0.25 + claims * 0.14; how.push(`${Math.round(claims)} claims and eligibility checks`); } them += perMonth * 0.14; how.push(`${Math.round(perMonth)} text reminders × 14¢`); }
    if (from === "jane") { them = perMonth > 20 ? 79 : 59; how.push(`$${them} plan`); if (ai || claims) { more = true; notes.push("AI and insurance add-ons not published"); } }
    if (from === "nest") { them = 59; how.push("$59 plan"); if (ai) { them += 35; how.push("$35 AI scribe"); } if (claims) { more = true; notes.push("billing costs not included"); } }
    if (from === "iq") { them = 84.9; how.push("$84.90 plan"); more = true; notes.push("extra fees not included"); }
    if (from === "sessions") { them = 39; how.push("$39 plan"); if (ai) { them += 35; how.push("$35 AI Assist"); } if (claims) { them += claims * 0.25 + claims * 0.15; how.push(`${Math.round(claims)} claims and eligibility checks`); } }
    if (from === "stack") { them = claims ? 35 : 25; how.push(`$${them} plan`); if (claims) { const k = Math.round(claims); them += Math.min(k, 5) * 1 + Math.max(0, k - 5) * 0.2; how.push(`${k} claims`); } if (ai) { more = true; notes.push("no AI notes listed"); } }
    if (from === "upheal") { const pay = perMonth + (ai ? 39 : 0); them = Math.min(pay, 99); how.push(them === 99 ? "$99 EHR Pro" : `${Math.round(perMonth)} sessions × $1${ai ? " + $39 AI Assistant Pro" : ""}`); if (claims) { more = true; notes.push("insurance billing costs not included"); } }
    const plan = n <= 20 ? ["Light", 59] : n <= 35 ? ["Standard", 89] : n <= 50 ? ["Full", 119] : ["Group", 0];
    out("n").textContent = n; out("ins").textContent = Math.round(ins * 100) + "%";
    out("them").textContent = money(them) + (more ? "+" : ""); out("how").textContent = how.join(" + ") + " a month" + (notes.length ? ". " + notes.join("; ").replace(/^./, (x) => x.toUpperCase()) + "." : "");
    out("us").textContent = money(plan[1]); out("plan").textContent = `${plan[0]} plan. Same features on every plan; AI notes, claims and reminders are coming soon.`;
    const save = (them - plan[1]) * 12, el = out("save");
    el.textContent = save > 0 ? `You'd save about ${money(save)}${more ? "+" : ""} a year` : save < 0 ? `About ${money(-save)} a year more` : "About the same";
    const box = el.parentElement; box.classList.remove("bump"); void box.offsetWidth; box.classList.add("bump");
  };
  c.querySelectorAll("input, select").forEach(i => i.addEventListener("input", calc)); calc();
});
// 12. tabbed feature switcher (click or arrow keys)
document.querySelectorAll("[data-tabs]").forEach(t => {
  const bs = [...t.querySelectorAll('[role="tab"]')];
  const pick = b => { bs.forEach(x => { const on = x === b; x.setAttribute("aria-selected", on); x.tabIndex = on ? 0 : -1; t.querySelector("#" + x.getAttribute("aria-controls")).hidden = !on; }); };
  bs.forEach((b, i) => { b.tabIndex = i ? -1 : 0; b.addEventListener("click", () => pick(b));
    b.addEventListener("keydown", ev => { const d = ev.key === "ArrowRight" ? 1 : ev.key === "ArrowLeft" ? -1 : 0; if (d) { const n = bs[(i + d + bs.length) % bs.length]; pick(n); n.focus(); } }); });
});
