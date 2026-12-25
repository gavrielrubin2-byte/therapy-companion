#!/usr/bin/env python3
"""Builds the public marketing website (the root *.html pages) from this one file.
Change BRAND (and DOMAIN) here, run `python3 site-src/build.py`, and every page updates.
The portal itself lives in app.html; every "Sign in" button points there."""
import html, pathlib

BRAND = "Counseling Companion"          # swap in the new name here once it is chosen
EMAIL = "TherapyCompanion1@gmail.com"
PHONE = "(551) 286-4066"
PORTAL = "app.html"
ROOT = pathlib.Path(__file__).resolve().parent.parent
e = html.escape

NAV_FEATURES = [("features.html", "All features", "The whole platform on one page"),
                ("clinical.html", "Clinical workflow", "Prep, notes, plans and signing"),
                ("between-sessions.html", "Between-session care", "Exercises, check-ins and the patient app"),
                ("couples.html", "Couples and families", "Built for two partners from day one"),
                ("operations.html", "Practice operations", "Scheduling, reminders, reports, settings"),
                ("telehealth.html", "Telehealth", "Video, phone and live chat sessions"),
                ("insurance.html", "Insurance and payments", "Claims, cards, Apple Pay, HSA and FSA")]
NAV_WHO = [("couples.html", "Couples and family therapists", "Two partners, one case, separate privacy"),
           ("practices.html#solo", "Solo private practice", "Everything in one place from $59"),
           ("practices.html#new", "New and pre-licensed", "Start clean while you build a caseload"),
           ("practices.html#group", "Group practices", "Custom pricing for teams"),
           ("telehealth.html", "Telehealth-only practices", "Video, phone and chat sessions")]
NAV_TOOLS = [("policy-tracker.html", "Policy Tracker", "Federal rules and bills that affect therapists"),
             ("library.html", "Activity library preview", "Browse all 403 exercises and worksheets"),
             ("compare.html#costs", "Software cost comparison", "Published prices, side by side")]
NAV_MORE = [("practices.html", "Solo and group practices"), ("migration.html", "Switching to us"), ("security.html", "Privacy and safety"),
            ("about.html", "About"), ("founding.html", "Founding therapists"), ("contact.html", "Contact")]

CSS = """
.site-header nav{align-items:center}
main>.inner{max-width:1120px;margin:0 auto;padding-left:max(20px,env(safe-area-inset-left));padding-right:max(20px,env(safe-area-inset-right))}
.menu summary{white-space:nowrap}
.logo{white-space:nowrap}
@media(max-width:600px){.hdr-actions .btn:not(.secondary){display:none}.site-hero{padding:28px 0 40px}}
.menu{position:relative}
.menu summary{list-style:none;cursor:pointer;font-weight:500;font-size:.95rem;min-height:auto;display:inline}
.menu summary::-webkit-details-marker{display:none}
.menu summary::after{content:" \\25BE";font-size:.75em}
.menu[open] .drop{display:grid}
.drop{display:none;position:absolute;top:30px;left:-12px;z-index:40;background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:10px;min-width:290px;box-shadow:0 18px 40px #1e282026;gap:2px}
.drop a{display:block;padding:9px 12px;border-radius:10px;white-space:normal!important}
.drop a:hover{background:var(--sage-soft)}
.drop small{display:block;color:var(--muted);font-weight:400}
.hdr-actions{display:flex;gap:10px;align-items:center}
.hdr-actions .btn{min-height:42px;padding:8px 16px}
.cta-band{text-align:center}
.cta-band .btn-row{justify-content:center}
.card-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:18px}
.card-grid .card{margin:0;padding:22px}
.card-grid .card h3{font-family:var(--font);font-weight:700}
.card-grid .card p{color:var(--muted);margin:0}
.card-grid a.card{color:inherit;text-decoration:none}
.card-grid a.card:hover{border-color:var(--sage)}
.pt-item h3 a{color:var(--charcoal);text-decoration:none}.pt-item h3 a:hover{text-decoration:underline}\n.pill{display:inline-block;background:var(--sage-soft);color:var(--sage-strong);border-radius:999px;padding:3px 12px;font-size:.8rem;font-weight:700;margin-bottom:12px}
.soon{display:inline-block;background:var(--amber-soft);color:var(--amber);border-radius:999px;padding:1px 9px;font-size:.72rem;font-weight:700;vertical-align:middle;margin-left:6px}
.shot{border:1px solid var(--border);border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 20px 50px #1e282024}
.shot img{display:block;width:100%}
.shot.phone{max-width:330px;margin:0 auto;border:8px solid #1d211e;border-radius:30px}
.stat-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.stat-row div{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:20px}
.stat-row strong{display:block;font-family:var(--serif);font-size:2rem}
.stat-row span{color:var(--muted);font-size:.95rem}
@media(max-width:760px){.stat-row{grid-template-columns:1fr 1fr}.drop{position:fixed;left:12px;right:12px;top:110px}}
.compare-table td,.compare-table th{padding:12px}
.compare-table td:nth-child(2){font-weight:600}
.flow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.flow>div{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:22px}
.flow h3{font-family:var(--font);font-weight:700}
.flow p{color:var(--muted);margin:0}
@media(max-width:760px){.flow{grid-template-columns:1fr}}
.notice-band{background:var(--amber-soft);color:#4a3200;text-align:center;font-size:.9rem;padding:8px 16px}
.site-footer .cols>div{min-width:150px}
.site-footer h4{margin:0 0 10px;color:#fff;font-size:.85rem;letter-spacing:.08em;text-transform:uppercase}
.site-footer ul{list-style:none;margin:0;padding:0}
.site-footer li{margin:6px 0}
.site-footer a{text-decoration:none}
.legal{margin-top:28px;border-top:1px solid #33403a;padding-top:18px;font-size:.85rem}
"""

def header(active):
    feat = "".join(f'<a href="{h}"><strong>{e(t)}</strong><small>{e(s)}</small></a>' for h, t, s in NAV_FEATURES)
    who = "".join(f'<a href="{h}"><strong>{e(t)}</strong><small>{e(x)}</small></a>' for h, t, x in NAV_WHO)
    tools = "".join(f'<a href="{h}"><strong>{e(t)}</strong><small>{e(x)}</small></a>' for h, t, x in NAV_TOOLS)
    def a(h, t): return f'<a href="{h}"{" aria-current=page" if active == h else ""}>{e(t)}</a>'
    return f"""<div class="notice-band">{e(BRAND)} is in development. The demo portal uses fictional data only.</div>
<header class="site-header"><div class="inner">
  <a class="logo" href="index.html"><img src="icon.png" alt="">{e(BRAND)}</a>
  <nav aria-label="Main">
    <details class="menu"><summary>Who it's for</summary><div class="drop">{who}</div></details>
    <details class="menu"><summary>Platform</summary><div class="drop">{feat}</div></details>
    <details class="menu"><summary>Free tools</summary><div class="drop">{tools}</div></details>
    {a("pricing.html", "Pricing")}{a("compare.html", "Why switch")}
  </nav>
  <div class="hdr-actions"><a class="btn secondary" href="{PORTAL}">Sign in</a><a class="btn" href="founding.html">Get early access</a></div>
</div></header>"""

def footer():
    cols = [("Product", [(h, t) for h, t, _ in NAV_FEATURES] + [("insurance.html", "Insurance and billing")]),
            ("Practice", [("pricing.html", "Pricing"), ("practices.html", "Solo and group"), ("migration.html", "Switching to us"), ("security.html", "Privacy and safety"), ("policy-tracker.html", "Policy Tracker")]),
            ("Free tools", [("policy-tracker.html", "Policy Tracker"), ("library.html", "Activity library preview"), ("compare.html#costs", "Cost comparison"), ("compare.html#checklist", "Software checklist")]),
            ("Company", [("about.html", "About"), ("founding.html", "Founding therapists"), ("contact.html", "Contact"), ("contact.html#demo", "Book a demo"), (PORTAL, "Sign in")])]
    body = "".join(f'<div><h4>{e(t)}</h4><ul>{"".join(f"<li><a href={chr(34)}{h}{chr(34)}>{e(x)}</a></li>" for h, x in links)}</ul></div>' for t, links in cols)
    return f"""<footer class="site-footer"><div class="inner">
  <div class="cols"><div style="max-width:300px"><a class="logo" href="index.html" style="color:#fff"><img src="icon.png" alt="">{e(BRAND)}</a>
    <p style="margin-top:12px">The practice platform built around the work patients do between sessions, with couples and families in mind.</p>
    <p><a href="mailto:{EMAIL}">{EMAIL}</a><br>{PHONE}</p></div>{body}</div>
  <div class="legal">© 2026 {e(BRAND)}. In development: features marked "coming soon" are not available yet, and the demo uses fictional data. {e(BRAND)} is not a crisis service; in an emergency call 911, or call or text 988.</div>
</div></footer>"""

def page(fname, title, desc, body):
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)} | {e(BRAND)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)} | {e(BRAND)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="icon.png">
<link rel="icon" href="icon.png"><link rel="stylesheet" href="app.css"><style>{CSS}</style></head><body>
{header(fname)}<main>{body}</main>{footer()}
<script>document.addEventListener("click",e=>{{document.querySelectorAll("details.menu[open]").forEach(d=>{{if(!d.contains(e.target))d.removeAttribute("open")}})}});</script>
</body></html>"""
    (ROOT / fname).write_text(doc)

# ---------- building blocks
def hero(eyebrow, h1, lede, img=None, phone=False, buttons=True):
    btns = f'<div class="btn-row"><a class="btn big" href="contact.html#demo">Book a demo</a><a class="btn big secondary" href="{PORTAL}">Try the live demo</a></div>' if buttons else ""
    pic = f'<div class="shot{" phone" if phone else ""}"><img src="img/{img}.png" alt="{e(h1)}: screenshot from the demo portal with fictional data"></div>' if img else ""
    grid = ' style="grid-template-columns:1fr"' if not img else ""
    return f'<div class="inner"><section class="site-hero"{grid}><div><p class="eyebrow">{e(eyebrow)}</p><h1>{e(h1)}</h1><p class="lede">{e(lede)}</p>{btns}</div>{pic}</section></div>'

def section(eyebrow, h2, p, inner, cls=""):
    return f'<section class="site-section {cls}"><div class="inner"><div class="section-head"><p class="eyebrow">{e(eyebrow)}</p><h2>{e(h2)}</h2>{f"<p>{e(p)}</p>" if p else ""}</div>{inner}</div></section>'

def cards(items, links=False):
    out = []
    for it in items:
        t, d = it[0], it[1]
        soon = '<span class="soon">coming soon</span>' if len(it) > 2 and it[2] == "soon" else ""
        if links and len(it) > 2 and it[2] != "soon":
            out.append(f'<a class="card" href="{it[2]}"><h3>{e(t)} →</h3><p>{e(d)}</p></a>')
        else:
            out.append(f'<div class="card"><h3>{e(t)}{soon}</h3><p>{e(d)}</p></div>')
    return f'<div class="card-grid">{"".join(out)}</div>'

def split(h, p, bullets, img, phone=False, flip=False):
    pic = f'<div class="shot{" phone" if phone else ""}"><img src="img/{img}.png" alt="Screenshot from the demo portal with fictional data"></div>'
    text = f'<div><h2>{e(h)}</h2><p class="muted" style="font-size:1.08rem">{e(p)}</p><ul class="checks">{"".join(f"<li>{e(b)}</li>" for b in bullets)}</ul></div>'
    return f'<div class="split" style="margin:40px 0">{pic + text if flip else text + pic}</div>'

def flow(steps):
    return f'<div class="flow">{"".join(f"<div><p class={chr(34)}eyebrow{chr(34)}>{e(a)}</p><h3>{e(b)}</h3><p>{e(c)}</p></div>" for a, b, c in steps)}</div>'

def cta(h="See it with your own caseload in mind.", p="A 20-minute walkthrough of the portal, using fictional patients. No commitment."):
    return section("Get started", h, p, f'<div class="btn-row"><a class="btn big" href="contact.html#demo">Book a demo</a><a class="btn big secondary" href="{PORTAL}">Open the live demo</a><a class="btn big quiet" href="pricing.html">See pricing</a></div>', "dark cta-band")

def faq(qs):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in qs) + "</div>"

PT_BODY = (ROOT / "site-src" / "policy-tracker.html").read_text()

PLANS = [("Light", "$59", "Up to 20 patients a week", "Part-time therapists"), ("Standard", "$89", "Up to 35 patients a week", "Most therapists"), ("Full", "$119", "Up to 50 patients a week", "A full caseload")]

# ---------- pages
page("index.html", "Practice software built around the work between sessions",
     "One platform for therapists and their patients: sessions, notes, billing and a 403-activity library of exercises patients do during the week. Built with couples in mind.",
     hero("For couples, family and individual therapists",
          "The practice software that follows your patients home.",
          f"{BRAND} brings scheduling, notes, billing and telehealth together with the part most systems skip: the exercises, check-ins and couple work your patients do during the week.",
          "counselor-home")
     + section("Why therapists look at us", "Everything a practice needs, plus the week in between.", "",
        '<div class="stat-row"><div><strong>403</strong><span>ready-made activities, more than half of them weekly exercises</span></div><div><strong>8</strong><span>multi-week programs that open one week at a time</span></div><div><strong>4</strong><span>standard symptom check-ins with progress charts</span></div><div><strong>$59</strong><span>a month to start, with every feature included</span></div></div>', "alt")
     + section("How it fits together", "One record from booking to billing.", "Each piece shares the same patient record, so nothing gets retyped.",
        flow([("Before", "Prep that's already done", "See which exercises the patient practiced, their latest check-in scores and anything they chose to share."),
              ("During", "Video, phone, chat or in person", "Run the session your way. Notes start from your own words, and you decide how AI is used for each patient."),
              ("After", "Sign, assign, bill", "Approve the note, assign next week's exercise, and send the claim or charge the card on file.")]))
     + section("Explore the platform", "Start with the part of your week you'd like back.", "", cards([
        ("Clinical workflow", "Session prep, notes in your preferred style, treatment plans and signing.", "clinical.html"),
        ("Between-session care", "Exercises, reminders, check-ins, journaling and a patient app.", "between-sessions.html"),
        ("Couples and families", "Two partners, separate privacy, and a shared couple space.", "couples.html"),
        ("Insurance and payments", "Eligibility, claims, cards, Apple Pay, Google Pay, HSA and FSA.", "insurance.html"),
        ("Practice operations", "Online booking, reminders, reports and settings you control.", "operations.html"),
        ("Telehealth", "Video, phone-only and live chat sessions in the browser.", "telehealth.html")], True), "alt")
     + section("For patients", "A calm place to do the work between appointments.", "",
        split("Practice that actually happens", "Patients see what to do this week, check off each day they practice, and get a gentle reminder that never says what the exercise is.",
              ["A 7-day tracker without guilt-inducing streaks", "Guided audio for breathing, grounding and relaxation", "A 'Help me right now' button with 988 and 911 always visible", "Patients choose who can see each answer"], "exercise", True))
     + cta())

page("features.html", "All features", "Every part of the platform in one place: clinical workflow, between-session care, couples tools, billing, telehealth and practice operations.",
     hero("All features", "One connected platform for the whole practice.", "Here's everything in one place. Items marked \"coming soon\" are planned but not built yet.", buttons=False)
     + section("Clinical", "Before, during and after the session.", "", cards([
        ("Session prep", "Patient check-ins, exercise progress and shared reflections in one view."),
        ("Progress notes", "SOAP, DAP, BIRP or your own template, drafted from your notes and signed by you."),
        ("AI transcription, your choice", "Off unless you turn it on for a patient. Transcripts can be deleted after the note is signed."),
        ("Treatment plans", "Goals and objectives tied to notes and check-in scores."),
        ("Symptom check-ins", "PHQ-9, GAD-7, PCL-5, AUDIT-C and a relationship check-in, with charts."),
        ("Session tools", "Whiteboard, EMDR bilateral tool, timer, notepad, interpreter and photo sharing.")]))
     + section("Between sessions", "The week in between.", "", cards([
        ("Activity library", "403 activities by condition: marriage, depression, anxiety, PTSD, ADHD, drugs, alcohol and more."),
        ("Programs", "Eight plans of 4 to 8 weeks that open one week at a time."),
        ("Create your own", "Write your own exercises and worksheets and reuse them."),
        ("Reminders and progress", "Daily reminders with private wording, and 'done 4 of 7 days' progress."),
        ("Help me right now", "Short coping steps for cravings, panic, triggers, anger and sleep, with crisis numbers always shown."),
        ("Guided audio", "Eight short guided practices with captions."),
        ("Journal and check-ins", "Private by default; patients choose what to share."),
        ("Patient AI assistant", "A balanced, non-judgmental helper you can turn off for any patient."),
        ("Phone app", "iPhone app for patients and therapists.", "soon")]), "alt")
     + section("Couples", "Built for two partners.", "", cards([
        ("Two partners, one case", "Joint and individual sessions under one couple."),
        ("Per-partner privacy", "Only me, me and my counselor, both of us, or shared once we've both finished."),
        ("Couple space", "Daily connection questions; answers appear once both partners answer."),
        ("Relationship check-in", "A short scale for both partners, charted side by side.")]))
     + section("Practice", "Running the business.", "", cards([
        ("Online booking and calendar sync", "Patients book open times; sync with your calendar."),
        ("Reminders", "Text and email reminders with no private details in them."),
        ("Insurance claims", "Eligibility checks, claims, and denial follow-up."),
        ("Payments", "Cards, Apple Pay, Google Pay, HSA and FSA through Stripe or Square; AutoPay."),
        ("Accounting", "Connect QuickBooks or Square."),
        ("E-signatures and forms", "Intake packets and consents signed online."),
        ("Secure messaging", "With an option to let patients remove a message."),
        ("Supervision and licensing", "Supervised hours, co-signing and license deadlines.", "soon"),
        ("Action list", "One list of everything waiting on you.", "soon"),
        ("Custom reports", "Build and save your own reports.", "soon")]), "alt")
     + cta())

page("clinical.html", "Clinical workflow", "Session prep, notes in your style, treatment plans and measurement-based care, with the clinician in control at every step.",
     hero("Clinical workflow", "Walk into every session already knowing how the week went.",
          "Prep, documentation and treatment planning share one record, and nothing is final until you sign it.", "outcomes")
     + section("Before, during and after", "You stay in charge at every step.", "", flow([
        ("Before the session", "Prep is ready", "Which exercises they practiced, their latest check-in scores, and anything they chose to share with you."),
        ("During the session", "Your way", "Type your own notes, or turn on AI transcription for patients who agree. It's off unless you switch it on."),
        ("After the session", "Review and sign", "A draft in your note style. You edit, you sign, and only then does it go to billing.")]))
     + section("Documentation", "Notes that sound like you.", "", cards([
        ("Your note style", "SOAP, DAP, BIRP, narrative or a template you write."),
        ("Clearly marked AI drafts", "AI wording is labeled as a draft and is never a clinical finding or diagnosis."),
        ("Length and detail you choose", "Ask for a shorter or longer note; settings always follow your preferences."),
        ("Signed and locked", "Signed notes are locked, and edits become addenda.")]), "alt")
     + section("Measurement-based care", "See progress, not just feel it.", "",
        split("Check-ins with charts", "Choose which standard questionnaires each patient fills out and how often. Scores chart over time, with both partners side by side for couples.",
              ["PHQ-9 for depression, GAD-7 for anxiety", "PCL-5 for PTSD (public domain, VA National Center for PTSD)", "AUDIT-C for alcohol use", "A relationship check-in for couples", "A score is information for you, never a diagnosis"], "outcomes"))
     + cta())

page("between-sessions.html", "Between-session care", "A 403-activity library, multi-week programs, reminders, guided audio and a Help me right now button for the week between appointments.",
     hero("Between-session care", "Most of therapy happens in the 167 hours between sessions.",
          "Give patients clear, small things to practice and see what they actually did, without anyone feeling watched.", "exercise", True)
     + section("The activity library", "403 activities, written for real conditions.", "More than half are exercises to practice during the week, not just forms to fill in.",
        split("Find the right exercise in seconds", "Search by condition, approach and who it's for, then assign it to one partner or both, or print it.",
              ["Marriage and couples: 106 activities", "Drug use and alcohol: 79", "Depression, anxiety and ADHD: 39 each", "PTSD and trauma: 31", "Plus anger, grief, sleep, self-esteem, parenting and more", "Write your own and reuse them"], "library"), "alt")
     + section("Programs", "Plans that open one week at a time.", "",
        split("Assign a whole plan in one click", "Each week pairs an exercise to practice with a worksheet. Later weeks stay hidden until they open.",
              ["Communication for couples (8 weeks)", "Reconnecting as a couple (6 weeks)", "Early recovery from drug use (6 weeks)", "Cutting back on alcohol (4 weeks)", "Depression, anxiety, PTSD coping and ADHD (6 weeks each)"], "programs", flip=True))
     + section("For the patient", "Support that's there when they need it.", "", cards([
        ("Reminders that stay private", "They say 'Time for your practice,' never what the exercise is."),
        ("Progress without guilt", "'Done 4 of the last 7 days.' Missed days don't erase anything."),
        ("Help me right now", "Pick what's happening and get 2 to 5 minutes of steps. 988 and 911 are always shown."),
        ("Guided audio", "Breathing, grounding, muscle relaxation, body scan, safe place and urge surfing."),
        ("They choose who sees what", "Every answer has a sharing setting. Journals are never shared automatically."),
        ("Phone app", "Native iPhone app with real notifications.", "soon")]), "alt")
     + '<div class="inner" style="padding:40px 20px"><div class="split"><div class="shot phone"><img src="img/help-now.png" alt="Help me right now screen from the demo"></div><div><h2>Never a replacement for crisis care</h2><p class="muted">The Help me right now screen shows coping steps and keeps 988 and 911 in view. It isn\'t monitored in real time, and patients decide whether their counselor is told they used it.</p></div></div></div>'
     + cta())

page("couples.html", "Couples and family therapy", "Two-partner cases, separate privacy for each partner, a couple space and couples programs. Built for marriage and family therapists.",
     hero("Couples and families", "Most software was built for one patient at a time. Couples therapy isn't.",
          f"{BRAND} treats a couple as a case with two people in it, each with their own privacy, their own check-ins and a shared space for the two of them.", "couple-space", True)
     + section("Built for two", "What changes when the case has two people.", "", cards([
        ("Joint and individual sessions", "Book together or separately; notes stay with the right person."),
        ("Separate privacy for each partner", "Each answer can be only me, me and my counselor, both of us, or shared once both have finished."),
        ("Couple space", "A daily connection question or an exercise you send; each partner sees the other's answer only after answering."),
        ("Counselor sees only what they agree to", "You see whether they answered. You read answers only if both partners choose to share."),
        ("Charts side by side", "Both partners' relationship check-ins on one chart."),
        ("106 couples activities", "Listening, repair, appreciation, conflict, trust and intimacy exercises.")]))
     + section("Programs for couples", "Ready-made plans you can adjust.", "", cards([
        ("Communication for couples", "8 weeks: listening, soft start-up, breaks when flooded, repair, turning toward, validating, a weekly meeting and appreciation."),
        ("Reconnecting as a couple", "6 weeks: small rituals, reunion conversations, dates, curiosity, touch and gratitude.")]), "alt")
     + cta("See how a couple's week looks in the portal."))

page("operations.html", "Practice operations", "Online booking, reminders, calendar sync, secure messaging, reports and settings every therapist controls.",
     hero("Practice operations", "The admin work, handled in the same place as the care.", "Booking, reminders, forms, messages and reports run on the same record as your notes.", buttons=True)
     + section("Day to day", "What runs in the background.", "", cards([
        ("Online booking", "Patients pick from times you open; you approve or auto-accept."),
        ("Calendar sync", "Works alongside the calendar you already use."),
        ("Reminders", "Text and email reminders that never include private details."),
        ("Intake and e-signatures", "Forms and consents completed and signed before the first session."),
        ("Secure messaging", "Messages stay in the portal, not on your personal phone."),
        ("Your settings, always", "Homework, AI use, note style, session length and more can be changed any time.")]))
     + section("On the way", "Planned next.", "", cards([
        ("Action list", "One list of unsigned notes, open requests and claims needing attention.", "soon"),
        ("Supervision and licensing", "Count supervised hours, queue co-signatures and track license and CE deadlines.", "soon"),
        ("Custom reports", "Pick the measures and period, save the report, export it.", "soon")]), "alt")
     + cta())

page("telehealth.html", "Telehealth", "Video, phone-only and live chat sessions launched from the appointment, in the browser, with the right billing codes attached.",
     hero("Telehealth", "Video, phone or chat, launched right from the appointment.", "No extra app for patients. They click a link and the session opens in their browser.", buttons=True)
     + section("Session formats", "Meet patients the way that works for them.", "", cards([
        ("Video", "Browser-based video with a waiting room."),
        ("Phone (audio only)", "For patients without good video, billed with the audio-only modifier where insurers allow it."),
        ("Live chat", "A scheduled typed session. Not billed to insurance."),
        ("In person", "Same record and notes for office visits.")]))
     + section("Around the session", "Everything stays attached to the appointment.", "", flow([
        ("Prepare", "Context first", "Recent exercises, check-ins and forms are ready before you join."),
        ("Meet", "Start from the calendar", "Admit from the waiting room; use the whiteboard, EMDR tool or interpreter if needed."),
        ("Follow up", "Close the loop", "Sign the note, assign the next activity, and the claim gets the right place of service and modifier.")]), "alt")
     + cta())

page("insurance.html", "Insurance and payments", "Eligibility checks, claims through a clearinghouse, denial follow-up, card payments, Apple Pay, Google Pay and HSA/FSA.",
     hero("Insurance and payments", "Get paid by insurers and patients without living in a portal.",
          "Check coverage, send claims and take payments from the same record you document in.", buttons=True)
     + section("Insurance", "From coverage check to payment.", "Insurance features connect through Stedi, a claims clearinghouse. In the demo, they're simulated.", flow([
        ("Before the session", "Coverage known", "Check eligibility and benefits, so copays and deductibles aren't a surprise."),
        ("At submission", "Clean claims", "Codes, place of service and telehealth modifiers are checked before the claim goes out."),
        ("After submission", "Nothing forgotten", "Track status and follow up on denials with the reason and record together.")]))
     + section("Patient payments", "Every common way to pay.", "", cards([
        ("Cards, Apple Pay, Google Pay", "Through Stripe or Square, whichever you use."),
        ("HSA and FSA cards", "Accepted like any other card."),
        ("AutoPay and superbills", "Charge the card on file after each session or give out-of-network patients a superbill."),
        ("QuickBooks and Square", "Payments flow to your books automatically."),
        ("Denial appeal help", "Help writing appeals for denied claims.", "soon")]), "alt")
     + '<div class="inner" style="padding:30px 20px"><p class="hint">Insurance tools help you do the work. They don\'t guarantee coverage, authorization or payment. Card processors charge their usual fee (about 2.9% + 30¢); we add nothing on top.</p></div>'
     + cta())

page("practices.html", "Solo and group practices", "Plans for solo therapists today, with group practice features on the way.",
     '<span id="solo"></span><span id="new"></span><span id="group"></span>' + hero("Solo and group practices", "Built for the solo therapist first, and growing with your practice.", "Every plan is for one therapist and includes every feature. Group practices can contact us for a custom price.", buttons=True)
     + section("Who it's for", "Choose what sounds like you.", "", cards([
        ("New and pre-licensed therapists", "A clean setup from the start, with supervision tools on the way."),
        ("Solo private practice", "Care, billing and the patient app in one place, from $59 a month."),
        ("Couples and family practices", "Two-partner cases and couples programs built in."),
        ("Telehealth-only practices", "Video, phone and chat sessions with the right billing codes."),
        ("Group practices", "Shared templates, owner views, supervision and central billing.", "soon")]))
     + cta())

page("migration.html", "Switching to us", "How moving from another practice system works, step by step, with your review before anything goes live.",
     hero("Switching to us", "Move your practice at your pace. Nothing goes live until you say so.", "We'll help you bring over your patients, appointments and records, and you review everything before any patient is invited.", buttons=True)
     + section("How it works", "Four steps.", "", '<div class="steps-row" style="grid-template-columns:repeat(4,minmax(0,1fr))"><div><h3>Export</h3><p class="muted">Download an export from your current system. We\'ll walk you through it.</p></div><div><h3>We map it</h3><p class="muted">Patients, appointments and documents are matched into your new account.</p></div><div><h3>You review</h3><p class="muted">Check everything in your own account before going live.</p></div><div><h3>Go live</h3><p class="muted">You choose when patients get their invitation.</p></div></div>')
     + section("Coming from", "Common systems.", "Our import tool is still being built, so during the founding period we do imports with you by hand.", cards([
        ("SimplePractice", "Export of clients, appointments and documents."), ("TherapyNotes", "Export of patients and records."), ("Jane", "Export of patients and appointments."),
        ("Anything else", "A spreadsheet or custom export works too."), ("Self-serve import tool", "Upload your export and review the result yourself.", "soon")]), "alt")
     + section("Your data stays yours", "Leave whenever you like.", "", "<p>You can export all your records at any time, before, during and after a switch.</p>")
     + cta())

page("pricing.html", "Pricing", "Simple pricing for therapists: Light $59, Standard $89, Full $119 a month. Every feature included.",
     hero("Pricing", "Every feature on every plan. Pick by caseload.", "Prices are planned and may change before launch. Founding therapists keep their price for life.", buttons=False)
     + '<div class="inner"><div class="card-grid">' + "".join(f'<div class="card{" tint" if n == "Standard" else ""}"><h3>{n}{" · Most popular" if n == "Standard" else ""}</h3><p style="margin:8px 0"><strong style="font-family:var(--serif);font-size:2.2rem;color:var(--charcoal)">{p}</strong> /month</p><p><strong>{l}</strong></p><p>{f}</p><div class="btn-row"><a class="btn{"" if n == "Standard" else " secondary"}" href="contact.html#demo">Start a free trial</a></div></div>' for n, p, l, f in PLANS) + '</div></div>'
     + section("Every plan includes", "Nothing locked behind a higher tier.", "", '<ul class="checks" style="columns:2;max-width:900px">' + "".join(f"<li>{x}</li>" for x in ["Patient portal and phone-friendly app", "Scheduling, online booking, calendar sync", "Text and email reminders", "Video, phone and live chat sessions", "AI notes and transcription, your choice per patient", "403-activity library and 8 programs", "Couple space and per-partner privacy", "Symptom check-ins with charts", "Insurance eligibility and claims", "Cards, Apple Pay, Google Pay, HSA and FSA", "QuickBooks and Square", "E-signatures and secure messaging"]) + "</ul>", "alt")
     + section("The fine print, in plain words", "No surprises.", "", faq([
        ("Is there a free trial?", "Yes, 30 days, no card needed."),
        ("What if I go over my weekly limit?", "Sessions are never blocked and you're never charged extra. If you're over two weeks in a row, we'll suggest the next plan and you decide."),
        ("Is there a yearly price?", "Pay yearly and get two months free."),
        ("Are there other fees?", "Only the card processor's fee on patient payments (about 2.9% + 30¢). It goes to the processor, not to us."),
        ("Group practice or more than 50 patients a week?", "Contact us and we'll work out a price together."),
        ("Can I cancel?", "Month to month. Cancel any time and export all your data.")]))
     + cta())

COSTS = [('SimplePractice', '$49, $79 or $99 a month', 'AI notes +$35/mo (or AI assistant bundle +$59/mo); optional insurance service $1.79 per claim', 'https://www.simplepractice.com/pricing/'), ('TherapyNotes', 'Solo and group plans (see their site)', 'AI notes +$40/mo; premium telehealth +$15/mo; 25¢ per e-claim, 14¢ per eligibility check, 14¢ per text reminder', 'https://www.therapynotes.com/pricing/'), ('Jane', '$59 (20 appointments a month), $79 or $99 a month', 'AI scribe, group telehealth and insurance billing are add-ons', 'https://jane.app/pricing'), ('Blueprint', 'All-in-one EHR $129 a month', 'Also sold as AI added to another EHR', 'https://www.blueprint.ai/pricing')]
page("compare.html", "Why switch", "Why therapists switch: everything included from $59 a month, couples tools, a 403-activity library, and published competitor prices side by side.",
     hero("Why switch", "Stop paying extra for the features you actually use.", "Most practice software starts cheap and adds fees for AI notes, telehealth upgrades, claims and reminders. Every feature we offer is included in one price.", buttons=False)
     + section("Price", "Published prices, side by side.", "Taken from each company's own pricing page on December 25, 2026, without limited-time promotions. Prices change, so check their current pages.",
        '<div class="table-wrap" id="costs"><table class="compare-table"><thead><tr><th>Company</th><th>Monthly plans (one clinician)</th><th>Common extra charges</th></tr></thead><tbody>'
        + '<tr style="background:var(--sage-soft)"><td><strong>' + e(BRAND) + '</strong></td><td>$59, $89 or $119 a month, by weekly caseload</td><td>None. AI notes, telehealth, claims, eligibility checks and reminders are included. Card processor fee only.</td></tr>'
        + "".join(f'<tr><td><a href="{u}" target="_blank" rel="noopener">{e(n)}</a></td><td>{e(p)}</td><td>{e(x)}</td></tr>' for n, p, x, u in COSTS)
        + '</tbody></table></div>', "alt")
     + section("What's different", "Built for the work other systems skip.", "", cards([
        ("Couples are a first-class case", "Two partners, joint and individual sessions, and separate privacy for each partner."),
        ("A real activity library", "403 activities and 8 programs, more than half of them exercises to do during the week."),
        ("Patients get support between sessions", "Private reminders, guided audio, and a Help me right now button with crisis numbers always shown."),
        ("Measurement built in", "PHQ-9, GAD-7, PCL-5, AUDIT-C and a relationship check-in, charted over time."),
        ("AI only if you want it", "Off unless you turn it on for a patient. AI drafts are labeled and are never a diagnosis."),
        ("Leave any time", "Month to month, and you can export all your data whenever you like.")]))
     + section("Checklist", "Questions to ask any company, including us.", "Use the same fictional patient with every company you try.", '<div class="table-wrap"><table class="compare-table" id="checklist"><thead><tr><th>Question</th><th>Our answer</th></tr></thead><tbody>' + "".join(f"<tr><td>{e(q)}</td><td>{e(x)}</td></tr>" for q, x in [
        ("What's the full monthly price for my setup, with add-ons and per-claim fees?", "$59, $89 or $119. No add-ons, no per-claim fees."),
        ("Can I run joint and individual sessions for a couple in one case?", "Yes."),
        ("Can each partner keep some answers private?", "Yes, answer by answer."),
        ("Is there a library of exercises patients do during the week?", "Yes: 403 activities and 8 programs."),
        ("Which standard questionnaires are built in?", "PHQ-9, GAD-7, PCL-5, AUDIT-C and a relationship check-in."),
        ("Are sessions recorded? Can I turn AI off?", "Only if you turn it on for that patient. Off is always available."),
        ("Is there a signed BAA and an outside HIPAA review?", "Planned before launch with real patient data. Ask us for the current status."),
        ("Can I export everything if I leave?", "Yes, at any time.")]) + "</tbody></table></div>", "alt")
     + cta())

page("policy-tracker.html", "Policy Tracker", "A free tracker of federal rules and bills that affect therapists: telehealth, Medicare payment, parity, privacy and substance use. Every item links to its official source.",
     hero("Free tool for therapists", "Policy Tracker", "Federal rules and bills that can change how you practice and get paid, pulled from official government sources and sorted by topic. Free, no sign-up.", buttons=False)
     + PT_BODY)

LIB_SCRIPTS = "".join(f'<script src="{x}"></script>' for x in ["worksheets.js"] + [f"worksheets/{n}.js" for n in ["marriage", "marriage-exercises", "depression", "anxiety", "ptsd", "adhd", "substance", "other-exercises", "samhsa"]])
page("library.html", "Activity library preview", "Browse all 403 therapy exercises and worksheets by condition: marriage and couples, depression, anxiety, PTSD, ADHD, drug use, alcohol and more.",
     hero("Free preview", "Browse the activity library.", "All 403 activities, by condition and type. Therapists assign them, print them or turn them into a program in the portal, where the full steps and check-in questions live.", buttons=False)
     + """<section class="site-section" style="padding-top:10px"><div class="inner">
  <div class="card" style="padding:20px"><div class="grid">
    <div><label for="l-q">Search</label><input id="l-q" type="text" placeholder="e.g. listening, cravings, sleep"></div>
    <div><label for="l-cat">Condition or topic</label><select id="l-cat"><option value="">All</option></select></div>
    <div><label for="l-kind">Type</label><select id="l-kind"><option value="">Exercises and worksheets</option><option>Exercise</option><option>Worksheet</option></select></div></div></div>
  <p id="l-count" class="muted" style="margin:16px 0 8px"></p><div class="card-grid" id="l-list"></div>
  <div class="btn-row"><button type="button" class="btn secondary" id="l-more" hidden>Show more</button><a class="btn" href="app.html">See the full library in the demo</a></div>
  <p class="hint">Written for us from widely used techniques, plus some adapted from free public-domain SAMHSA handouts, credited on each one. They support a therapist's care and aren't treatment on their own. Not yet reviewed by a licensed clinician.</p>
</div></section>""" + LIB_SCRIPTS + """<script>(()=>{const W=window.WORKSHEETS||[],$=s=>document.querySelector(s),esc=t=>String(t??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));let n=36;
[...new Set(W.map(w=>w.category))].sort().forEach(c=>$("#l-cat").insertAdjacentHTML("beforeend",`<option>${esc(c)}</option>`));
function draw(){const q=$("#l-q").value.trim().toLowerCase(),c=$("#l-cat").value,k=$("#l-kind").value;const L=W.filter(w=>(!c||w.category===c)&&(!k||w.kind===k)&&(!q||(w.title+" "+w.purpose).toLowerCase().includes(q)));
$("#l-count").textContent=`${L.length} of ${W.length} activities`;$("#l-list").innerHTML=L.slice(0,n).map(w=>`<div class="card"><div class="row" style="gap:6px;margin-bottom:8px"><span class="badge ${w.kind==="Exercise"?"ok":"info"}">${esc(w.kind)}</span><span class="badge">${esc(w.category)}</span>${w.often?`<span class="badge warn">${esc(w.often)}</span>`:""}</div><h3>${esc(w.title)}</h3><p>${esc(w.purpose)}</p></div>`).join("");$("#l-more").hidden=L.length<=n;}
["#l-q","#l-cat","#l-kind"].forEach(s=>$(s).addEventListener(s==="#l-q"?"input":"change",()=>{n=36;draw();}));$("#l-more").addEventListener("click",()=>{n+=36;draw();});draw();})();</script>""")

page("security.html", "Privacy and safety", "How we protect patient information, what we never do, and where we are on HIPAA, stated honestly.",
     hero("Privacy and safety", "Privacy decisions are built into every screen.", "Here's how we protect information today, what we'll never do, and what still has to happen before real patient data.", buttons=False)
     + section("Built in", "How information is protected.", "", cards([
        ("Patients choose who sees what", "Every answer, journal and check-in has a sharing setting. Nothing is shared with the counselor automatically."),
        ("Nothing private in reminders", "Texts, emails and notifications never include names of exercises, conditions or session details."),
        ("Role-based access", "Patients, partners and counselors each see only what they're allowed to."),
        ("Audit log", "A record of who opened or changed what."),
        ("Secrets stay on the server", "Payment and insurance keys never reach the browser."),
        ("Your data, exportable", "Export everything at any time; no lock-in.")]))
     + section("What we never do", "Clear lines.", "", cards([
        ("Never sell patient data", "Not to advertisers, not to anyone."),
        ("Never record without a choice", "AI transcription is off unless the therapist turns it on for a patient who agrees."),
        ("Never diagnose", "AI drafts are labeled as drafts and are never clinical findings."),
        ("Never share journals automatically", "Patients decide.")]), "alt")
     + section("Honest status", "Where we are on HIPAA.", "",
        "<p>We do not claim HIPAA compliance yet. Before any real patient data is used, we will have signed Business Associate Agreements (BAAs) with our hosting and service providers, a completed security risk assessment, written policies, and two-step sign-in. Until then, the demo uses fictional data only.</p>")
     + cta())

page("about.html", "About", f"Why {BRAND} exists and who is building it.",
     hero("About", "Built around what happens between sessions.", "", buttons=False)
     + '<section class="site-section"><div class="inner prose">'
     + f"<p>{BRAND} started with a simple observation from conversations with practicing psychologists: the work patients do between sessions matters, but most practice software treats it as an afterthought, and almost none of it was built for couples.</p>"
     + "<p>So we're building one platform that handles the business side of a practice, including scheduling, notes, insurance and payments, and makes the week between sessions as easy to support as the session itself.</p>"
     + "<h2>Who's building it</h2><p>Founded by Gavriel Rubin, a student at Yeshiva University, and shaped by ongoing interviews with licensed psychologists about what they actually need.</p>"
     + "<h2>What we believe</h2><ul class='checks'><li>Therapists should control every setting.</li><li>Patients should control what they share.</li><li>AI should help with paperwork, never make clinical decisions.</li><li>Pricing should be simple and fair.</li></ul>"
     + '</div></section>' + cta())

TYPES = [("new", "New graduate or pre-licensed", "Start with a clean setup while supervision, notes and billing are still taking shape. Supervision tools are on the way."),
         ("solo", "Solo private practice", "Run sessions, notes, billing and the patient app in one place instead of five separate tools."),
         ("couples", "Couples and family practice", "Two-partner cases, separate privacy for each partner, the couple space and couples programs."),
         ("group", "Group practice", "Shared templates, owner views and central billing. Tell us how many clinicians you have."),
         ("tele", "Telehealth only", "Video, phone and chat sessions with the right billing codes, built around remote care.")]
page("founding.html", "Founding therapists", "Join as one of our first 25 therapists: keep your price for life and help shape what we build. Apply as a new graduate, solo, couples, group or telehealth-only practice.",
     hero("Founding therapists", "Help build it. Keep your price for life.", "The first 25 therapists to join keep their plan's price for as long as they stay, and work directly with us on what gets built next. A person reviews every application.", buttons=False)
     + '<section class="site-section" style="padding-top:20px"><div class="inner"><div class="card-grid" style="margin-bottom:28px"><div class="card"><h3>No card needed</h3><p>Applying doesn\'t charge anything.</p></div><div class="card"><h3>No account created</h3><p>We&#39;ll reach out to set one up with you.</p></div><div class="card"><h3>Reviewed by a person</h3><p>Applying doesn&#39;t guarantee a spot or a discount.</p></div></div>'
     + '<div class="section-head"><p class="eyebrow">Your practice</p><h2>Which sounds most like you?</h2><p>Pick one, and the application opens set up for your kind of practice.</p></div><div class="card-grid">'
     + "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p><div class="btn-row"><a class="btn secondary" href="#apply" data-type="{k}">Apply as {e(t.lower())}</a></div></div>' for k, t, d in TYPES)
     + '</div></div></section>'
     + section("What founding therapists get", "A real partnership, in writing.", "", cards([
        ("Your price, for life", "Lock in Light, Standard or Full at today's price."),
        ("Direct input", "Regular feedback calls that shape the roadmap."),
        ("Personal setup", "One-on-one onboarding and help moving your records."),
        ("Terms in writing", "What you get is confirmed in a written agreement.")]), "alt")
     + f"""<section class="site-section" id="apply"><div class="inner"><div class="card" style="max-width:720px;padding:26px"><h2 style="margin-top:0">Founding therapist application</h2>
  <form id="fm" onsubmit="event.preventDefault();const f=new FormData(this);location.href='mailto:{EMAIL}?subject='+encodeURIComponent('Founding therapist application: '+f.get('type'))+'&body='+encodeURIComponent(['Practice type: '+f.get('type'),'Name: '+f.get('name'),'License type: '+f.get('lic'),'State: '+f.get('state'),'Patients a week: '+f.get('n'),'Clinicians (group only): '+f.get('team'),'Current software: '+f.get('sw'),'Biggest headache: '+f.get('pain')].join('\\n'));">
    <label for="type">Practice type</label><select id="type" name="type">{''.join(f'<option value="{e(t)}" data-k="{k}">{e(t)}</option>' for k, t, _ in TYPES)}</select>
    <label for="name">Your name</label><input id="name" name="name" type="text" required>
    <label for="lic">License type</label><select id="lic" name="lic"><option>LMFT</option><option>LCSW</option><option>LPC / LMHC</option><option>Psychologist (PhD / PsyD)</option><option>Pre-licensed / associate</option><option>Other</option></select>
    <label for="state">State</label><input id="state" name="state" type="text">
    <label for="n">Roughly how many patients a week?</label><input id="n" name="n" type="text">
    <div id="teamwrap" hidden><label for="team">How many clinicians?</label><input id="team" name="team" type="text"></div>
    <label for="sw">What software do you use now?</label><input id="sw" name="sw" type="text" placeholder="e.g. SimplePractice, paper, none">
    <label for="pain">What's the most frustrating part of your week?</label><textarea id="pain" name="pain" rows="3"></textarea>
    <div class="btn-row"><button class="btn big" type="submit">Send application</button></div>
    <p class="hint">This opens an email to us. Please don't include any patient information.</p></form></div></div></section>
<script>(()=>{{const sel=document.getElementById("type"),tw=document.getElementById("teamwrap");const pick=k=>{{const o=[...sel.options].find(o=>o.dataset.k===k);if(o)sel.value=o.value;tw.hidden=sel.selectedOptions[0].dataset.k!=="group";}};
document.querySelectorAll("[data-type]").forEach(a=>a.addEventListener("click",()=>pick(a.dataset.type)));sel.addEventListener("change",()=>pick(sel.selectedOptions[0].dataset.k));
const h=new URLSearchParams(location.search).get("type");if(h)pick(h);}})();</script>""")

page("contact.html", "Contact and demo", "Book a demo or get in touch.",
     hero("Contact", "Book a demo or ask us anything.", "", buttons=False)
     + f"""<section class="site-section" id="demo"><div class="inner"><div class="split" style="align-items:start">
  <div class="card" style="margin:0;padding:24px"><h2 style="margin-top:0">Book a demo</h2>
    <form onsubmit="event.preventDefault();const f=new FormData(this);location.href='mailto:{EMAIL}?subject='+encodeURIComponent('Demo request')+'&body='+encodeURIComponent('Name: '+f.get('n')+'\\nPractice type: '+f.get('t')+'\\nState: '+f.get('s')+'\\nBest times: '+f.get('w'));">
      <label for="n">Your name</label><input id="n" name="n" type="text" required>
      <label for="t">Practice type</label><select id="t" name="t"><option>Solo</option><option>Couples and family</option><option>Group</option><option>Telehealth only</option><option>Pre-licensed</option></select>
      <label for="s">State</label><input id="s" name="s" type="text">
      <label for="w">Good times for a 20-minute call</label><input id="w" name="w" type="text">
      <div class="btn-row"><button class="btn" type="submit">Request a demo</button></div>
      <p class="hint">This opens an email to us. Please don't include any patient information.</p></form></div>
  <div><h2>Other ways to reach us</h2><p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Phone: {PHONE}</p><p>Want to look around first? <a href="{PORTAL}">Open the live demo</a>. It uses fictional patients only.</p>
    <p class="hint">If you or someone you know is in crisis, call or text 988, or call 911. We can't respond to emergencies.</p></div>
</div></div></section>""")

print("built", len(list(ROOT.glob("*.html"))), "html files")
