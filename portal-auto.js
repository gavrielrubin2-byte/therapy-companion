/* Counseling Companion demo: automations, to-do list, check-in change notes, group sessions,
   and "Send to extension" for the Notes plan. Everything here is simulated with fictional data:
   nothing is emailed, texted or billed. The real rules run on the server (src/automations.js). */

const AUTO_TRIGGERS = {
  patient_added: { label: "A new patient is added" },
  appointment_booked: { label: "An appointment is booked" },
  before_appointment: { label: "Before an appointment", hours: "hours before", min: 1, max: 168 },
  after_appointment: { label: "After a completed appointment", hours: "hours after", min: 0, max: 168 },
  note_unsigned: { label: "A session's note isn't signed yet", hours: "hours after the session", min: 1, max: 336 },
  no_show: { label: "A patient doesn't show up" },
  invoice_unpaid: { label: "A bill is still unpaid", hours: "hours after the bill", min: 24, max: 2160 },
};
const AUTO_NOTICES = { forms: "You have forms to fill out", checkin: "A short check-in is ready", practice: "Time for your practice", rebook: "Book your next appointment", balance: "You have a balance", missed: "We missed you" };
const AUTO_MEASURES = ["PHQ-9", "GAD-7", "PCL-5", "AUDIT-C", "Relationship check-in"];
const AUTO_ACTIONS = { email_patient: "Email the patient a private notice", send_checkin: "Send the patient a check-in", add_task: "Add a task to my to-do list", notify_me: "Email me a notice" };
const AUTO_RECIPES = [
  { name: "Intake forms for new patients", trigger: "appointment_booked", hours: 0, actions: [{ type: "email_patient", message: "forms" }, { type: "add_task", text: "Check intake forms before the first session" }] },
  { name: "PHQ-9 the day before each session", trigger: "before_appointment", hours: 24, actions: [{ type: "send_checkin", measure: "PHQ-9" }] },
  { name: "Remind me to sign notes", trigger: "note_unsigned", hours: 24, actions: [{ type: "notify_me" }, { type: "add_task", text: "Sign the note for this session" }] },
  { name: "Practice reminder after each session", trigger: "after_appointment", hours: 48, actions: [{ type: "email_patient", message: "practice" }] },
  { name: "Follow up on no-shows", trigger: "no_show", hours: 0, actions: [{ type: "email_patient", message: "missed" }, { type: "add_task", text: "Reach out after the missed session" }] },
  { name: "Unpaid bill after 7 days", trigger: "invoice_unpaid", hours: 168, actions: [{ type: "email_patient", message: "balance" }] },
];
const CHANGE_THRESHOLD = { phq9: 5, gad7: 4, rel: 3 };

const A_ = () => (S.auto ??= { rules: [], runs: {}, tasks: [{ id: "t0", text: "Patient 1042: call back about Thursday", source: "manual", at: iso(Date.now() - 864e5), done: false }], groups: [
  { id: "g1", label: "Tuesday skills group", when: new Date(Date.now() + 5 * 864e5).toISOString(), minutes: 90, place: "Video",
    members: [1201, 1202, 1203, 1204, 1205].map((code) => ({ code, status: "booked", billed: false })) }] });

const describeRule = (r) => {
  const h = `${r.hours} hour${r.hours === 1 ? "" : "s"}`;
  const when = { patient_added: "When a new patient is added", appointment_booked: "When an appointment is booked", before_appointment: `${h} before each appointment`,
    after_appointment: `${h} after each completed appointment`, note_unsigned: `If a note isn't signed ${h} after the session`, no_show: "When a patient doesn't show up",
    invoice_unpaid: `If a bill is unpaid after ${r.hours % 24 === 0 ? `${r.hours / 24} day${r.hours === 24 ? "" : "s"}` : h}` }[r.trigger];
  const what = r.actions.map((a) => a.type === "email_patient" ? `email the patient "${AUTO_NOTICES[a.message]}"` : a.type === "send_checkin" ? `send the ${a.measure}` : a.type === "add_task" ? `add the task "${a.text}"` : "email me").join(", then ");
  return `${when}: ${what}.`;
};

/* ---------- pages */
function automationsPage() {
  const A = A_(), v = view.autoNew;
  const rules = A.rules.length ? `<ul class="list">${A.rules.map((r) => `<li><div class="row between" style="gap:10px;flex-wrap:wrap"><div><strong>${esc(r.name)}</strong> ${badge(r.enabled ? "On" : "Paused", r.enabled ? "ok" : "warn")}<br><small class="muted">${esc(describeRule(r))}</small><br><small class="muted">Ran ${A.runs[r.id]?.length || 0} times${A.runs[r.id]?.length ? `, last ${fmtDT(A.runs[r.id].at(-1).at)}` : ""}</small></div>
      <div class="btn-row" style="margin:0">${btn(r.enabled ? "Pause" : "Turn on", "auto-toggle", `data-id="${r.id}"`, "btn secondary")}${btn("Delete", "auto-del", `data-id="${r.id}"`, "btn quiet")}</div></div></li>`).join("")}</ul>` : `<p class="muted">No rules yet. Add a ready-made one below, or build your own.</p>`;
  const t = v ? AUTO_TRIGGERS[v.trigger] : null;
  const builder = v ? `<section class="card"><h2 style="margin-top:0">New rule</h2>
      <label>Name<input id="an-name" value="${esc(v.name)}" maxlength="80"></label>
      <label>When<select id="an-trigger">${Object.entries(AUTO_TRIGGERS).map(([k, x]) => `<option value="${k}" ${k === v.trigger ? "selected" : ""}>${esc(x.label)}</option>`).join("")}</select></label>
      ${t.hours ? `<label>How many ${esc(t.hours)} (${t.min} to ${t.max})<input id="an-hours" type="number" min="${t.min}" max="${t.max}" value="${v.hours}"></label>` : ""}
      <h3>Then</h3>${v.actions.map((a, i) => `<div class="row" style="gap:8px;flex-wrap:wrap;align-items:end"><label style="flex:1">Action ${i + 1}<select id="an-type-${i}">${Object.entries(AUTO_ACTIONS).map(([k, l]) => `<option value="${k}" ${k === a.type ? "selected" : ""}>${esc(l)}</option>`).join("")}</select></label>
        <label style="flex:1">Details<select id="an-msg-${i}" ${a.type === "email_patient" ? "" : "hidden"}>${Object.entries(AUTO_NOTICES).map(([k, l]) => `<option value="${k}" ${k === a.message ? "selected" : ""}>${esc(l)}</option>`).join("")}</select>
        <select id="an-measure-${i}" ${a.type === "send_checkin" ? "" : "hidden"}>${AUTO_MEASURES.map((m) => `<option ${m === a.measure ? "selected" : ""}>${m}</option>`).join("")}</select>
        <input id="an-text-${i}" maxlength="120" placeholder="What the task says" value="${esc(a.text || "")}" ${a.type === "add_task" ? "" : "hidden"}></label></div>`).join("")}
      <div class="btn-row">${v.actions.length < 5 ? btn("+ Add an action", "auto-add-action", "", "btn secondary") : ""}${btn("Save (starts paused)", "auto-save")}${btn("Cancel", "auto-cancel", "", "btn quiet")}</div>
      <p class="hint">Patient emails only say something is waiting and to sign in. They never name the practice's patients, diagnoses or what the session was about.</p></section>` : "";
  return toolHead("Automations", "Rules that do routine steps for you. Nothing runs until you turn a rule on, and you can pause or delete any rule.") + `
    <p class="notice info">Demo: rules run against fictional patients and nothing is really sent. Press "Run now" to see what would happen.</p>
    <section class="card"><div class="row between"><h2 style="margin:0">Your rules</h2>${btn("Run now (simulated)", "auto-run", "", "btn secondary")}</div>${rules}</section>
    ${builder || `<div class="btn-row">${btn("+ Build a rule", "auto-new")}</div>`}
    <h2>Ready-made rules</h2><div class="grid">${AUTO_RECIPES.map((r, i) => `<div class="tile"><strong>${esc(r.name)}</strong><span>${esc(describeRule(r))}</span>${btn(A.rules.some((x) => x.name === r.name) ? "Added" : "Add (paused)", "auto-recipe", `data-i="${i}" ${A.rules.some((x) => x.name === r.name) ? "disabled" : ""}`, "btn secondary")}</div>`).join("")}</div>
    <section class="card tint" style="margin-top:16px"><h2 style="margin-top:0">Always true</h2><ul>
      <li>New rules start paused.</li><li>A rule runs once per appointment, patient or bill, so nobody gets the same thing twice.</li>
      <li>Rules never reach back to old sessions. A "before an appointment" rule only covers sessions still ahead.</li>
      <li>Journals, transcripts and notes are never sent by a rule.</li><li>Your to-do list shows "Patient 1042", never a name, in case someone looks over your shoulder.</li></ul></section>`;
}

function todoPage() {
  const A = A_(), open = A.tasks.filter((t) => !t.done).sort((a, b) => (b.urgent ? 1 : 0) - (a.urgent ? 1 : 0)), done = A.tasks.filter((t) => t.done);
  const li = (t) => `<li class="row between" style="gap:10px"><label style="display:flex;gap:10px;align-items:flex-start;margin:0"><input type="checkbox" data-act="todo-done" data-id="${t.id}" ${t.done ? "checked" : ""}><span>${t.urgent ? badge("Review soon", "danger") + " " : ""}${esc(t.text)}<br><small class="muted">${t.source === "automation" ? "From a rule" : t.source === "checkin" ? "From a check-in" : "Added by you"} · ${fmtDT(t.at)}</small></span></label></li>`;
  return toolHead("To-do list", "Everything waiting on you, in one list: tasks from your rules, check-in changes and your own reminders.") + `
    <section class="card"><div class="row" style="gap:8px"><input id="todo-in" maxlength="160" placeholder="Add a task" style="flex:1">${btn("Add", "todo-add")}</div>
      ${open.length ? `<ul class="list">${open.map(li).join("")}</ul>` : `<p class="muted">Nothing waiting. Nice.</p>`}</section>
    ${done.length ? `<h2>Done</h2><section class="card"><ul class="list">${done.slice(-10).map(li).join("")}</ul></section>` : ""}
    <p class="hint">Notes from check-ins are information for you, never a finding or diagnosis.</p>`;
}

function groupsPage() {
  const A = A_(), g = view.groupId ? A.groups.find((x) => x.id === view.groupId) : null;
  if (g) return toolHead(g.label, `${fmtDT(g.when)} · ${g.minutes} minutes · ${g.place}`) + `
    <p class="notice info">Demo with fictional patients. Members only see the time and join link, never who else is in the group or its name.</p>
    <section class="card"><h2 style="margin-top:0">Attendance and notes</h2><ul class="list">${g.members.map((m, i) => `<li class="row between" style="gap:10px;flex-wrap:wrap"><strong>Patient ${m.code}</strong>
      <div class="btn-row" style="margin:0">${["attended", "absent"].map((s) => btn(s === "attended" ? "Attended" : "Absent", "group-mark", `data-i="${i}" data-s="${s}"`, m.status === s ? "btn" : "btn secondary")).join("")}
      ${m.status === "attended" ? (m.billed ? badge("Note signed · billed 90853", "ok") : btn("Sign note and bill", "group-bill", `data-i="${i}"`, "btn secondary")) : m.status === "absent" ? badge("Not billed", "warn") : ""}</div></li>`).join("")}</ul>
      <p class="hint">Each patient gets their own note and bill. Only patients marked as attended are billed (code 90853, group psychotherapy). Billing is simulated here.</p></section>
    <div class="btn-row">${btn("← All groups", "group-back", "", "btn secondary")}</div>`;
  return toolHead("Group sessions", "Run a group with 2 to 15 patients. Attendance, notes and bills are kept per patient.") + `
    <section class="card"><ul class="list">${A.groups.map((x) => `<li class="row between"><div><strong>${esc(x.label)}</strong><br><small class="muted">${fmtDT(x.when)} · ${x.members.length} patients · ${x.place}</small></div>${btn("Open", "group-open", `data-id="${x.id}"`, "btn secondary")}</li>`).join("")}</ul></section>
    <section class="card"><h2 style="margin-top:0">New group</h2>
      <label>Group name (only you see it)<input id="gn-label" maxlength="60" placeholder="e.g. Thursday anxiety group"></label>
      <div class="row" style="gap:10px;flex-wrap:wrap"><label style="flex:1">Date and time<input id="gn-when" type="datetime-local"></label><label style="flex:1">Minutes<input id="gn-min" type="number" value="90" min="30" max="240"></label>
      <label style="flex:1">Where<select id="gn-place"><option>Video</option><option>In person</option></select></label><label style="flex:1">Patients (2 to 15)<input id="gn-n" type="number" value="6" min="2" max="15"></label></div>
      <div class="btn-row">${btn("Create group", "group-create")}</div></section>`;
}

function notesExportPage() {
  const approved = S.summaries.filter((m) => m.status === "approved");
  return toolHead("Send notes to your other EHR", "On the Notes plan you keep your current EHR. Send a signed note to the Counseling Companion browser extension, then right-click the note box in your EHR to insert it.") + `
    <p class="notice info">Install the extension from the <code>extension</code> folder (Chrome: Developer mode, Load unpacked). It keeps the note in browser memory for up to 30 minutes and never reads other websites.</p>
    <section class="card">${approved.length ? `<ul class="list">${approved.map((m) => `<li class="row between"><span>${esc(S.couple)} · ${fmtDate(sessionById(m.sessionId)?.date)} · version ${m.version}</span>${btn("Send to extension", "ext-send", `data-id="${m.id}"`, "btn secondary")}</li>`).join("")}</ul>` : `<p class="muted">No approved notes yet. Approve a session summary first.</p>`}</section>
    <p class="hint">Or copy it: ${btn("Copy latest note", "ext-copy", approved.length ? "" : "disabled", "btn quiet")}</p>`;
}

const extNoteText = (m) => SECTIONS.filter(([k]) => (m.sections[k] || []).length).map(([k, l]) => `${secLabel(l)}\n${m.sections[k].map((i) => "- " + i.text).join("\n")}`).join("\n\n");

/* ---------- running rules (simulated) */
function runRulesNow() {
  const A = A_(), now = Date.now();
  let fired = 0;
  for (const r of A.rules.filter((x) => x.enabled)) {
    const seen = new Set((A.runs[r.id] || []).map((x) => x.subject));
    const since = new Date(r.onAt).getTime();
    const appts = S.appointments.filter((a) => {
      const t = new Date(a.when).getTime(), end = t + (a.minutes || 50) * 60e3;
      if (r.trigger === "before_appointment") return a.status === "scheduled" && t > now && t <= now + r.hours * 3600e3;
      if (r.trigger === "appointment_booked") return a.status === "scheduled" && t > now; // demo: treats upcoming bookings as new
      if (r.trigger === "after_appointment") return a.status === "completed" && end + r.hours * 3600e3 <= now && t > since - 30 * 864e5; // demo shows recent sessions
      if (r.trigger === "note_unsigned") return a.status === "completed" && a.sessionId && sessionById(a.sessionId)?.status !== "summary_approved";
      return false;
    });
    for (const a of appts) {
      if (seen.has(a.id)) continue;
      const who = a.attendees === "both" ? ["A", "B"] : [a.attendees];
      for (const act of r.actions) {
        if (act.type === "email_patient") who.forEach((w) => notify(w, "care", AUTO_NOTICES[act.message] + ". Sign in to see it."));
        if (act.type === "send_checkin") who.forEach((w) => notify(w, "care", "A short check-in is ready. It takes a few minutes."));
        if (act.type === "add_task") A.tasks.push({ id: uid(), text: `Patient ${a.attendees === "B" ? 1043 : 1042}: ${act.text}`, source: "automation", at: iso(now), done: false });
        if (act.type === "notify_me") notify("c", "care", `Your rule "${r.name}" ran.`);
      }
      (A.runs[r.id] ??= []).push({ subject: a.id, at: iso(now) }); fired++;
    }
  }
  return fired;
}

/* Called after a patient submits a check-in (see app.html mq-submit). */
function checkinChanged(r) {
  const prev = C_().results.filter((x) => x.who === r.who && x.m === r.m && x.id !== r.id).sort((a, b) => a.at.localeCompare(b.at)).at(-1);
  const limit = CHANGE_THRESHOLD[r.m];
  if (prev && limit && Math.abs(r.score - prev.score) >= limit) {
    A_().tasks.push({ id: uid(), text: `Patient ${r.who === "B" ? 1043 : 1042}: ${MEASURES[r.m].name} went from ${prev.score} to ${r.score}. Information for you, not a finding.`, source: "checkin", at: iso(Date.now()), done: false });
    notify("c", "care", "A check-in score changed. See your to-do list.");
  }
  if (r.m === "phq9" && r.ans[8] > 0) A_().tasks.push({ id: uid(), urgent: true, text: `Patient ${r.who === "B" ? 1043 : 1042}: answered above 0 on PHQ-9 question 9. Please review soon. Information for you, not a diagnosis.`, source: "checkin", at: iso(Date.now()), done: false });
}

function todoTile() {
  const open = A_().tasks.filter((t) => !t.done), urgent = open.filter((t) => t.urgent).length;
  return `<button type="button" class="tile as-button" data-act="tool" data-id="todo"><strong>${open.length} on your to-do list ${urgent ? badge(urgent + " to review soon", "danger") : ""}</strong><span>From your rules, check-ins and you</span></button>
    <button type="button" class="tile as-button" data-act="tool" data-id="automations"><strong>Automations</strong><span>${A_().rules.filter((r) => r.enabled).length} rules on</span></button>`;
}

/* ---------- actions. Returns null if the action isn't ours. */
function autoAct(a, el) {
  if (a.startsWith("demo-plan") || a.startsWith("demo-busy")) return usageAct(a, el);
  if (a.startsWith("ins-rec")) return insRecAct(a, el);
  const A = A_();
  const readBuilder = () => {
    const v = view.autoNew; v.name = document.getElementById("an-name").value; v.trigger = document.getElementById("an-trigger").value;
    const h = document.getElementById("an-hours"); if (h) v.hours = +h.value;
    v.actions = v.actions.map((_, i) => { const type = document.getElementById(`an-type-${i}`).value; return { type, message: document.getElementById(`an-msg-${i}`).value, measure: document.getElementById(`an-measure-${i}`).value, text: document.getElementById(`an-text-${i}`).value }; });
  };
  switch (a) {
    case "auto-new": view.autoNew = { name: "", trigger: "before_appointment", hours: 24, actions: [{ type: "send_checkin", measure: "PHQ-9", message: "forms", text: "" }] }; return true;
    case "auto-cancel": view.autoNew = null; return true;
    case "auto-trigger": { readBuilder(); const t = AUTO_TRIGGERS[view.autoNew.trigger]; if (t.hours) view.autoNew.hours = Math.min(t.max, Math.max(t.min, view.autoNew.hours || t.min)); return "render"; }
    case "auto-add-action": readBuilder(); view.autoNew.actions.push({ type: "add_task", message: "forms", measure: "PHQ-9", text: "" }); return "render";
    case "auto-save": {
      readBuilder(); const v = view.autoNew, t = AUTO_TRIGGERS[v.trigger];
      if (!v.name.trim()) { say("danger", "Give the rule a name."); return true; }
      if (t.hours && !(Number.isInteger(v.hours) && v.hours >= t.min && v.hours <= t.max)) { say("danger", `Choose between ${t.min} and ${t.max} ${t.hours}.`); return true; }
      if (v.actions.some((x) => x.type === "add_task" && !x.text.trim())) { say("danger", "Write what each task should say."); return true; }
      if (v.trigger === "invoice_unpaid" && v.actions.some((x) => x.type === "send_checkin")) { say("danger", "Check-ins can't be sent from a billing rule."); return true; }
      A.rules.push({ id: uid(), name: v.name.trim().slice(0, 80), trigger: v.trigger, hours: t.hours ? v.hours : 0, enabled: false, onAt: null,
        actions: v.actions.map((x) => x.type === "email_patient" ? { type: x.type, message: x.message } : x.type === "send_checkin" ? { type: x.type, measure: x.measure } : x.type === "add_task" ? { type: x.type, text: x.text.trim().slice(0, 120) } : { type: x.type }) });
      view.autoNew = null; log("automation.created"); say("ok", "Rule saved. It's paused until you turn it on."); return true;
    }
    case "auto-recipe": { const r = AUTO_RECIPES[+el.dataset.i]; A.rules.push({ ...structuredClone(r), id: uid(), enabled: false, onAt: null }); log("automation.created"); say("ok", `Added "${r.name}". It's paused until you turn it on.`); return true; }
    case "auto-toggle": { const r = A.rules.find((x) => x.id === el.dataset.id); r.enabled = !r.enabled; if (r.enabled) r.onAt = iso(Date.now()); log(r.enabled ? "automation.turned_on" : "automation.paused"); say("ok", r.enabled ? `"${r.name}" is on.` : `"${r.name}" is paused.`); return true; }
    case "auto-del": { A.rules = A.rules.filter((x) => x.id !== el.dataset.id); log("automation.deleted"); say("ok", "Rule deleted."); return true; }
    case "auto-run": { const n = runRulesNow(); log("automation.run"); say(n ? "ok" : "info", n ? `Your rules acted ${n} time${n > 1 ? "s" : ""} (simulated). Check your to-do list and the patients' notifications.` : "Nothing to do right now. Turn on a rule, or everything it applies to has already been handled."); return true; }
    case "todo-add": { const v = document.getElementById("todo-in").value.trim(); if (!v) return null; A.tasks.push({ id: uid(), text: v.slice(0, 160), source: "manual", at: iso(Date.now()), done: false }); return true; }
    case "todo-done": { const t = A.tasks.find((x) => x.id === el.dataset.id); t.done = !t.done; return true; }
    case "group-open": view.groupId = el.dataset.id; return true;
    case "group-back": view.groupId = null; return true;
    case "group-mark": { const g = A.groups.find((x) => x.id === view.groupId), m = g.members[+el.dataset.i]; if (!m.billed) m.status = el.dataset.s; return true; }
    case "group-bill": { const g = A.groups.find((x) => x.id === view.groupId), m = g.members[+el.dataset.i]; m.billed = true; log("group.note_signed"); say("ok", `Note signed for Patient ${m.code}. Billed 90853 (simulated).`); return true; }
    case "group-create": {
      const label = document.getElementById("gn-label").value.trim() || "Group", when = document.getElementById("gn-when").value, n = +document.getElementById("gn-n").value, min = +document.getElementById("gn-min").value;
      if (!when) { say("danger", "Pick a date and time."); return true; }
      if (!(n >= 2 && n <= 15)) { say("danger", "A group needs 2 to 15 patients."); return true; }
      if (!(min >= 30 && min <= 240)) { say("danger", "Group length must be 30 to 240 minutes."); return true; }
      const start = 1300 + A.groups.length * 20;
      A.groups.push({ id: uid(), label: label.slice(0, 60), when: new Date(when).toISOString(), minutes: min, place: document.getElementById("gn-place").value, members: Array.from({ length: n }, (_, i) => ({ code: start + i, status: "booked", billed: false })) });
      log("group.created"); say("ok", `"${label}" created with ${n} fictional patients. Each gets a private reminder the day before.`); return true;
    }
    case "ext-send": case "ext-copy": {
      const m = a === "ext-send" ? S.summaries.find((x) => x.id === el.dataset.id) : S.summaries.filter((x) => x.status === "approved").at(-1);
      if (!m) return true;
      const text = extNoteText(m);
      if (a === "ext-copy") { navigator.clipboard?.writeText(text).then(() => { say("ok", "Copied. Paste it into your other EHR."); render(); }, () => { say("danger", "Your browser blocked copying."); render(); }); return "render"; }
      window.postMessage({ source: "counseling-companion", type: "note", text, label: `${S.couple} note`, sections: {} }, location.origin);
      say("ok", "Sent. If the extension is installed, right-click your EHR's note box and choose Insert Counseling Companion note. (Nothing happens if it isn't installed.)"); return true;
    }
  }
  return null;
}

/* ---------- insurance records: each insurer gets notes in the format the therapist chooses */
const INS_FORMATS = () => Object.entries(NOTE_FORMATS).filter(([k]) => k !== "intake");
const insFmtFor = (payer) => { const b = B_(); return (b.payerFormats || {})[payer] || b.insNoteFormat || S.noteFormat || "soap"; };
function insFormatSettings(b) {
  if (privatePay()) return "";
  const opts = (sel, withDefault) => (withDefault ? `<option value="">Same as above</option>` : "") + INS_FORMATS().map(([k, f]) => `<option value="${k}" ${sel === k ? "selected" : ""}>${f.name}</option>`).join("");
  const payers = [...new Set(["A", "B"].map((w) => bc(w).ins?.payer).filter(Boolean).concat(Object.keys(b.payerFormats || {})))];
  return `<h3>Notes for insurance</h3>
    <p class="hint" style="margin-top:0">When an insurer asks for records, for a review, more sessions or an audit, the note is sent in this format. You can still write in any format day to day.</p>
    <label for="bs-insfmt">Note format for insurance</label><select id="bs-insfmt">${opts(b.insNoteFormat || S.noteFormat || "soap")}</select>
    ${payers.length ? `<details style="margin-top:8px"><summary>A different format for one insurer</summary><div class="cols">${payers.map((py, i) => `<div><label for="bs-pf-${i}">${esc(py)}</label><select id="bs-pf-${i}" data-payer="${esc(py)}">${opts((b.payerFormats || {})[py] || "", true)}</select></div>`).join("")}</div></details>` : ""}`;
}
function readInsFormatSettings(b) {
  const f = document.getElementById("bs-insfmt"); if (!f) return;
  b.insNoteFormat = f.value; b.payerFormats = {};
  document.querySelectorAll("[id^=bs-pf-]").forEach((el) => { if (el.value) b.payerFormats[el.dataset.payer] = el.value; });
}
function sessionForItem(it) {
  const want = it.kind === "joint" ? "joint" : "individual", d = dayKey(it.date);
  const same = S.sessions.filter((s) => s.type === want && s.date <= d).sort((a, b) => b.date.localeCompare(a.date));
  return same.find((s) => s.date === d) || same[0] || null;
}
function insRecordText(c, fmt) {
  const b = B_(), it = itemById(c.itemId), s = sessionForItem(it), p = b.provider;
  const signed = (b.insRecords || {})[c.id + ":" + fmt]; if (signed) return { text: signed.text, signed };
  const head = `Clinical record for ${c.payer}\nPatient: ${nameOf(it.client)} · Member ${mask(c.memberId || "")}\nDate of service: ${fmtDate(it.date)} · ${codeLabel(it)} · Diagnosis ${c.dx || "—"} · ${it.minutes} minutes\nProvider: ${p.name || S.practice.counselor} · NPI ${p.npi || "—"} · ${p.license || ""}\n\n`;
  if (!s) return { text: head + "No session note found for this date.", missing: true };
  const sum = latestSummary(s.id, true) || draftOrApproved(s.id);
  const saved = T_().savedNotes[s.id + ":" + fmt];
  const body = saved ? saved.text : sum ? noteText(fmt, s, sum) : "This session doesn't have a note yet. Write and save the note before sending records.";
  return { text: head + body.replace(/^.*AI draft for clinician review.*\n/m, ""), draft: !saved, missing: !sum };
}
function insRecordPanel(c) {
  const fmt = view.recFmt?.[c.id] || insFmtFor(c.payer), r = insRecordText(c, fmt);
  return `<tr><td colspan="9"><div class="card tint" style="margin:6px 0">
    <div class="row between"><h3 style="margin:0">Records for ${esc(c.payer)}</h3>${r.signed ? badge("Signed " + fmtDate(r.signed.at), "ok") : badge(r.missing ? "No note yet" : "Review before signing", "warn")}</div>
    <p class="hint">Only send records when the insurer asks. This is the progress note only. Transcripts, journals, session summaries and private psychotherapy notes are never included.</p>
    <div class="row" role="group" aria-label="Format for this insurer" style="gap:6px;margin:8px 0">${INS_FORMATS().map(([k, f]) => `<button type="button" class="btn ${k === fmt ? "" : "secondary"}" data-act="ins-rec-fmt" data-id="${c.id}" data-v="${k}" aria-pressed="${k === fmt}">${f.name}</button>`).join("")}</div>
    <p class="hint" style="margin-top:0">${esc(c.payer)} gets ${NOTE_FORMATS[fmt].name} notes${(B_().payerFormats || {})[c.payer] ? " (set for this insurer)" : ""}. Change the default in Billing settings.</p>
    <label for="rec-text-${c.id}">Note to send</label><textarea id="rec-text-${c.id}" rows="12" ${r.signed ? "readonly" : ""}>${esc(r.text)}</textarea>
    <div class="btn-row">${r.signed ? "" : btn("Sign this record", "ins-rec-sign", `data-id="${c.id}" data-fmt="${fmt}"`)}${btn("Download", "ins-rec-dl", `data-id="${c.id}"`, "btn secondary")}${btn("Copy", "ins-rec-copy", `data-id="${c.id}"`, "btn quiet")}</div>
    <p class="hint">Demo: nothing is sent. With a real account you'd upload it to the insurer's portal or send it through the claims connection.</p></div></td></tr>`;
}
function insRecAct(a, el) {
  const b = B_(), id = el.dataset.id;
  switch (a) {
    case "ins-rec": view.recClaim = view.recClaim === id ? null : id; return "render";
    case "ins-rec-fmt": (view.recFmt ??= {})[id] = el.dataset.v; return "render";
    case "ins-rec-sign": { const t = document.getElementById("rec-text-" + id).value.trim(); if (!t) { say("danger", "The record is empty."); return "render"; }
      if (/doesn't have a note yet|No session note found/.test(t)) { say("danger", "Write and save the session note first."); return "render"; }
      (b.insRecords ??= {})[id + ":" + el.dataset.fmt] = { text: t, at: iso(Date.now()) }; log("billing.records_signed"); say("ok", `${NOTE_FORMATS[el.dataset.fmt].name} record signed for ${id}.`); return true; }
    case "ins-rec-dl": { const t = document.getElementById("rec-text-" + id).value, u = URL.createObjectURL(new Blob([t], { type: "text/plain" }));
      const x = document.createElement("a"); x.href = u; x.download = `record-${id}.txt`; x.click(); setTimeout(() => URL.revokeObjectURL(u), 1000); return "keep"; }
    case "ins-rec-copy": navigator.clipboard?.writeText(document.getElementById("rec-text-" + id).value); say("ok", "Copied."); return "render";
  }
  return null;
}

/* ---------- plan usage: a "near your limit" heads-up for the therapist. Never blocks anything. */
const PLAN_LIMIT = { light: ["Light", 20], standard: ["Standard", 35], full: ["Full", 50] };
function weekStart(d = new Date()) { const x = new Date(d); x.setHours(0, 0, 0, 0); x.setDate(x.getDate() - ((x.getDay() + 6) % 7)); return x; }
function seenThisWeek() {
  const a = weekStart(), b = new Date(+a + 7 * 864e5);
  return S.appointments.filter((x) => x.status !== "cancelled" && new Date(x.when) >= a && new Date(x.when) < b).length + (S.demoExtraSeen || 0);
}
function planUsageCard() {
  const key = S.demoPlan || "standard", [name, limit] = PLAN_LIMIT[key], seen = seenThisWeek();
  const near = seen >= Math.ceil(limit * 0.8);
  const msg = seen > limit ? `You're over your plan this week: ${seen} of ${limit} patients. Nothing is blocked and nothing extra is charged.`
    : seen === limit ? `You've reached your plan's limit this week: ${seen} of ${limit} patients. You can keep seeing patients; nothing is blocked.`
    : `You're near your plan's limit this week: ${seen} of ${limit} patients. You can keep seeing patients; nothing is blocked.`;
  const pct = Math.min(100, Math.round((seen / limit) * 100));
  return `<div class="card ${near ? "tint" : ""}" role="${near ? "status" : "region"}" aria-label="Plan usage this week">
    <div class="row between"><strong>${name} plan · ${seen} of ${limit} patients this week</strong>${near ? badge(seen > limit ? "Over the limit" : seen === limit ? "At the limit" : "Near your limit", "warn") : ""}</div>
    <div style="height:8px;border-radius:4px;background:var(--line,#ddd);margin:8px 0;overflow:hidden"><div style="height:100%;width:${pct}%;background:${near ? "var(--warn,#b7791f)" : "var(--accent,#4a6b57)"}"></div></div>
    ${near ? `<p style="margin:0">${msg}${key !== "full" ? ` If this keeps happening, the ${PLAN_LIMIT[key === "light" ? "standard" : "full"][0]} plan fits better.` : ""}</p>` : `<small class="muted">You'll see a heads-up here at ${Math.ceil(limit * 0.8)} patients. Going over never blocks a session or adds a charge.</small>`}
    <div class="btn-row" style="margin-top:8px"><label for="demo-plan" class="sr-only">Demo plan</label><select id="demo-plan" data-act="demo-plan" style="width:auto;margin:0">${Object.entries(PLAN_LIMIT).map(([k, [n]]) => `<option value="${k}" ${k === key ? "selected" : ""}>${n} plan</option>`).join("")}</select>${btn("Simulate a busy week", "demo-busy", "", "btn quiet")}${S.demoExtraSeen ? btn("Reset", "demo-busy-reset", "", "btn quiet") : ""}</div>
    <small class="muted">Demo: choose a plan and add pretend sessions to see the heads-up.</small></div>`;
}
function usageAct(a, el) {
  if (a === "demo-plan") { S.demoPlan = el.value; return true; }
  if (a === "demo-busy") { const [, limit] = PLAN_LIMIT[S.demoPlan || "standard"]; S.demoExtraSeen = Math.max(0, Math.ceil(limit * 0.8) - (seenThisWeek() - (S.demoExtraSeen || 0))) + (S.demoExtraSeen ? 3 : 0); return true; }
  if (a === "demo-busy-reset") { S.demoExtraSeen = 0; return true; }
  return null;
}

/* ---------- plug into the demo */
Object.assign(TOOL_PAGES, { automations: automationsPage, todo: todoPage, groups: groupsPage, "notes-export": notesExportPage });
TOOL_GROUPS.push(["Practice", [
  ["automations", "Automations", "Rules that send forms, check-ins and reminders for you. Paused until you turn them on.", "c"],
  ["todo", "To-do list", "Tasks from your rules, check-in changes and your own reminders.", "c"],
  ["groups", "Group sessions", "2 to 15 patients, attendance and a bill per patient.", "c"],
  ["notes-export", "Send notes to another EHR", "For the Notes plan: insert signed notes into the EHR you already use.", "c"],
]]);
PLANS.unshift({ name: "Notes", price: "$29", per: "/month", for: "Keep your current EHR", items: ["AI notes and transcription for every patient", "Insert notes into your EHR with our browser extension", "No scheduling or insurance tools", "Unlimited sessions"] });
// Changing the trigger or an action type redraws the form so the right fields show.
document.addEventListener("change", (e) => { if (e.target.id === "demo-plan") { usageAct("demo-plan", e.target); save(); render(); return; } if (view.autoNew && (e.target.id === "an-trigger" || e.target.id?.startsWith("an-type-"))) { autoAct("auto-trigger", e.target); render(); } });
