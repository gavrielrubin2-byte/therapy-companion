#!/usr/bin/env python3
"""Builds the public marketing website (the root *.html pages) from this one file.
Change BRAND here, run `python3 site-src/build.py`, and every page updates.
The portal itself lives in app.html; every "Sign in" button points there."""
import html, pathlib

BRAND = "Counseling Companion"
EMAIL = "TherapyCompanion1@gmail.com"
PHONE = "(551) 286-4066"
PORTAL = "app.html"
ROOT = pathlib.Path(__file__).resolve().parent.parent
e = html.escape

NAV = [("therapists.html", "For therapists"), ("patients.html", "For patients"), ("insurance.html", "Insurance"), ("pricing.html", "Pricing"), ("about.html", "About")]
# Old page names now forward to where that content lives.
MOVED = {"library.html": "therapists.html", "features.html": "therapists.html", "clinical.html": "therapists.html#notes", "operations.html": "therapists.html#schedule",
         "telehealth.html": "therapists.html#video", "between-sessions.html": "patients.html",
         "couples.html": "patients.html#couples", "founding.html": "early-access.html",
         "migration.html": "switching.html", "compare.html": "pricing.html#compare", "policy-tracker.html": "policy-watch.html",
         "security.html": "privacy.html", "contact.html": "about.html#contact"}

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

.hero-c{text-align:center;padding:64px 0 28px;max-width:860px;margin:0 auto}
.hero-c h1{font-size:clamp(2.2rem,5vw,3.6rem);line-height:1.08;margin:.2em 0}
.hero-c .lede{margin:0 auto;max-width:680px}
.hero-c .btn-row{justify-content:center}
.wide-shot{max-width:1040px;margin:10px auto 0;padding:0 20px}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--border);border-bottom:1px solid var(--border)}
.trio>div{padding:26px 24px;border-left:1px solid var(--border)}.trio>div:first-child{border-left:0}
.trio strong{display:block;font-family:var(--serif);font-size:1.35rem;margin-bottom:6px}.trio p{margin:0;color:var(--muted)}
@media(max-width:760px){.trio{grid-template-columns:1fr}.trio>div{border-left:0;border-top:1px solid var(--border)}}
.jump{position:sticky;top:var(--hdr-h,65px);z-index:20;background:var(--cream);border-bottom:1px solid var(--border)}
.jump .inner{max-width:1120px;margin:0 auto;display:flex;gap:8px;overflow-x:auto;padding:10px 20px}
.jump a{white-space:nowrap;border:1px solid var(--border);border-radius:999px;padding:6px 14px;text-decoration:none;color:var(--charcoal);font-size:.9rem;background:var(--surface)}
.jump a:hover{border-color:var(--sage)}
.block{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:40px;align-items:start;padding:44px 0;border-bottom:1px solid var(--border)}
.block:last-child{border-bottom:0}
.block h2{margin-top:0}.block .lst{columns:2;column-gap:28px;margin:0;padding-left:18px}.block .lst li{margin:0 0 8px;break-inside:avoid}
@media(max-width:760px){.block{grid-template-columns:1fr;gap:16px}.block .lst{columns:1}}
.cta-band .section-head{margin-left:auto;margin-right:auto;text-align:center;max-width:760px}
.dark .btn.secondary{background:transparent;color:#fff;border-color:#ffffff99}
.site-header nav{flex-wrap:nowrap;gap:15px}.site-header nav a{font-size:.9rem}
.site-header .inner{max-width:1240px}
@media(max-width:980px){.site-header .logo{flex:1}.site-header nav{order:3;flex:0 0 100%;justify-content:center;overflow-x:auto;padding:0 0 10px;scrollbar-width:none}}
@media(max-width:600px){.site-header nav{justify-content:flex-start;flex-wrap:wrap;column-gap:16px;row-gap:0;overflow:visible}}
.rise{opacity:0;transform:translateY(22px);transition:opacity .6s ease,transform .6s ease}.rise.in{opacity:1;transform:none}
.demo-row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
@media(max-width:900px){.demo-row{grid-template-columns:1fr}}
.demo-tile{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:22px;min-height:290px;display:flex;flex-direction:column}
.demo-tile h3{font-family:var(--font);font-weight:700;margin:0 0 4px}.demo-tile>p.muted{margin:0 0 14px;font-size:.95rem}
.note-box{flex:1;background:#fff;border:1px solid var(--border);border-radius:14px;padding:14px 16px;font-size:.92rem;position:relative}
.note-box{padding-top:34px!important}.note-box .typed p{margin:0 0 8px}.note-box .typed p:not(:last-child) span::after{content:""!important}.note-box .tag{position:absolute;top:10px;right:12px;font-size:.72rem;font-weight:700;color:var(--amber);background:var(--amber-soft);border-radius:999px;padding:2px 8px}
.note-box .typed span::after{content:"▍";color:var(--sage);animation:blink 1s steps(1) infinite}.note-box.done .typed span::after{content:""}
@keyframes blink{50%{opacity:0}}
.week{flex:1;display:flex;flex-direction:column;justify-content:center;gap:16px;background:#fff;border:1px solid var(--border);border-radius:14px;padding:18px}
.days{display:grid;grid-template-columns:repeat(7,1fr);gap:8px;text-align:center;font-size:.78rem;color:var(--muted)}
.day{aspect-ratio:1;border-radius:50%;border:2px solid var(--border);margin-bottom:4px;transition:background .3s,border-color .3s,transform .3s}
.day.on{background:var(--sage);border-color:var(--sage);transform:scale(1.08)}
.week-count{font-weight:700;text-align:center}
.flip{flex:1;perspective:900px;cursor:pointer;min-height:180px}.flip:focus-visible{outline:3px solid var(--sage);border-radius:14px}
.flip-in{position:relative;height:100%;min-height:180px;transition:transform .8s;transform-style:preserve-3d}.flip.flipped .flip-in{transform:rotateY(180deg)}
.face{position:absolute;inset:0;backface-visibility:hidden;border-radius:14px;padding:16px;border:1px solid var(--border);background:#fff;display:flex;flex-direction:column;justify-content:center}
.face.back{transform:rotateY(180deg);background:var(--sage-soft)}.face p{margin:0 0 8px;font-size:.92rem}.face small{color:var(--muted)}
@media(prefers-reduced-motion:reduce){.flip-in,.day,.rise{transition:none}}
.pv-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:18px}
.pv-tile{background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:24px;transition:transform .25s,box-shadow .25s}
.pv-tile:hover{transform:translateY(-3px);box-shadow:0 14px 30px #1e28201a}
.pv-tile h3{font-family:var(--font);font-weight:700;margin:14px 0 6px}.pv-tile p{margin:0;color:var(--muted)}
.pv-ico{display:inline-grid;place-items:center;width:52px;height:52px;border-radius:16px;background:var(--sage-soft);color:var(--sage-strong)}
.pv-ico svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pv-ico.no{background:#f7e3dc;color:#9a3d22}.pv-tile.no{border-color:#ecd2c8}
.pv-flow{display:flex;align-items:stretch;justify-content:center;gap:10px;margin:8px auto 40px;max-width:980px}
.pv-node{flex:1;background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:20px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:6px}
.pv-node small{color:var(--muted)}.pv-key{border-color:var(--sage);box-shadow:0 0 0 4px var(--sage-soft)}
.pv-arrow{align-self:center;font-size:1.6rem;color:var(--sage)}
@media(max-width:760px){.pv-flow{flex-direction:column}.pv-arrow{transform:rotate(90deg)}}
.pv-steps{list-style:none;padding:0;margin:0;max-width:760px;position:relative}
.pv-steps:before{content:"";position:absolute;left:11px;top:14px;bottom:14px;width:2px;background:var(--border)}
.pv-steps li{position:relative;display:flex;align-items:center;gap:14px;padding:12px 0}
.pv-steps .dot{flex:none;width:24px;height:24px;border-radius:50%;border:2px solid var(--border);background:var(--cream);z-index:1}
.pv-steps .st-done .dot{background:var(--sage);border-color:var(--sage)}
.pv-steps .txt{flex:1}.pv-steps .pill{font-size:.78rem;font-weight:700;border-radius:999px;padding:3px 10px;background:var(--amber-soft);color:var(--amber)}
.pv-steps .st-done .pill{background:var(--sage-soft);color:var(--sage-strong)}.pv-steps .st-after .pill{background:#eceae4;color:var(--muted)}
.ins-wrap{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:48px;align-items:start}
.ins-step{min-height:62vh;display:flex;flex-direction:column;justify-content:center;opacity:.35;transition:opacity .4s}
.ins-step.on{opacity:1}.ins-step h2{font-size:clamp(1.6rem,3vw,2.2rem);margin:.2em 0 .4em}.ins-step p:not(.eyebrow){font-size:1.08rem;color:var(--muted);max-width:520px}
.ins-card{position:sticky;top:120px;background:var(--surface);border:1px solid var(--border);border-radius:24px;padding:26px;box-shadow:0 18px 40px #1e28201a}
.ins-card h3{font-family:var(--font);font-weight:700;margin:6px 0 2px}
.ins-list{list-style:none;margin:0;padding:0}.ins-list li{display:flex;align-items:center;gap:12px;padding:9px 0;border-bottom:1px solid var(--border);color:var(--muted);transition:color .3s}
.ins-list li:last-child{border-bottom:0}.ins-list li{border-bottom:0!important;margin:2px 0}
.ins-list .tick{flex:none;width:24px;height:24px;border-radius:50%;border:2px solid var(--border);display:grid;place-items:center;transition:background .3s,border-color .3s,transform .3s}
.ins-list li.done{color:var(--charcoal);font-weight:600}.ins-list li.done .tick{background:var(--sage);border-color:var(--sage);transform:scale(1.08)}
.ins-list li.done .tick::after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:translateY(-1px) rotate(45deg)}
.ins-list li.now{color:var(--sage-strong)}
.ins-paid{display:grid;grid-template-columns:1fr auto;gap:4px 10px;margin-top:16px;padding:14px;border-radius:14px;background:var(--sage-soft);opacity:0;transform:translateY(8px);transition:opacity .4s,transform .4s}
.ins-paid.show{opacity:1;transform:none}
@media(max-width:860px){.ins-wrap{grid-template-columns:1fr}.ins-card{order:-1;top:100px;z-index:2;padding:16px}.ins-card h3,.ins-card .muted{display:none}.ins-list{display:grid;grid-template-columns:1fr 1fr;gap:0 12px;font-size:.85rem}.ins-list li{padding:5px 0}.ins-step{min-height:50vh}.ins-paid{display:none}}
@media(prefers-reduced-motion:reduce){.ins-step,.ins-list li,.ins-list .tick,.ins-paid{transition:none}}
.stat-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
@media(max-width:860px){.stat-row{grid-template-columns:1fr 1fr}}
.stat{display:flex;flex-direction:column;gap:6px;background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:22px;color:var(--charcoal);text-decoration:none;transition:transform .25s,box-shadow .25s}
.stat:hover{transform:translateY(-3px);box-shadow:0 14px 30px #1e28201a}.stat strong{font-family:var(--serif);font-size:2.6rem;line-height:1;color:var(--sage-strong)}.stat small{color:var(--muted);margin-top:auto}
.ex-row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}@media(max-width:900px){.ex-row{grid-template-columns:1fr}}
.ex-card{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:22px}.ex-card h3{font-family:var(--font);font-weight:700;margin:6px 0 12px}
.ex-card dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0}.ex-card dt{color:var(--muted)}.ex-card dd{margin:0;font-weight:600;text-align:right}
.ex-note{margin:14px 0 0;font-size:.9rem;color:var(--muted)}.ex-warn{background:var(--amber-soft);color:var(--charcoal);border-radius:12px;padding:10px 12px}
.ex-bad{border-color:#ecd2c8}.ex-bad .eyebrow{color:#9a3d22}
.nav-dd{position:relative}
.nav-top{display:inline-flex;align-items:center;gap:4px;background:none;border:0;padding:8px 2px;font:inherit;font-size:.92rem;font-weight:500;color:var(--charcoal);text-decoration:none;cursor:pointer;white-space:nowrap}
.nav-top:hover,.nav-top[aria-expanded=true]{color:var(--sage-strong)}.nav-top svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.2;transition:transform .2s}
.nav-top[aria-expanded=true] svg{transform:rotate(180deg)}
.mega{position:absolute;top:calc(100% + 10px);left:-24px;z-index:40;display:none;gap:8px 28px;grid-auto-flow:column;background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:20px 22px 14px;box-shadow:0 24px 50px #1e282026;min-width:max-content}
.nav-dd.open .mega{display:grid}
@media(hover:hover) and (min-width:981px){.nav-dd:not(.shut):hover .mega{display:grid}.nav-dd:hover .nav-top svg{transform:rotate(180deg)}}
.nav-dd::after{content:"";position:absolute;left:0;right:0;top:100%;height:12px}
.mm-col{display:flex;flex-direction:column;gap:2px;min-width:250px}.mm-h{margin:0 0 6px 10px;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:700}
.mm-link{display:flex;gap:12px;align-items:center;padding:8px 10px;border-radius:12px;color:var(--charcoal);text-decoration:none}.mm-link:hover{background:var(--sage-soft)}
.mm-link .pv-ico{width:36px;height:36px;border-radius:10px;flex:none}.mm-link .pv-ico svg{width:19px;height:19px}
.mm-link strong{display:block;font-size:.93rem}.mm-link small{display:block;color:var(--muted);font-size:.8rem}
.mm-more{grid-column:1/-1;grid-row:2;margin-top:6px;padding:10px 10px 4px;border-top:1px solid var(--border);color:var(--sage-strong);font-weight:600;text-decoration:none;font-size:.9rem}
@media(max-width:980px){.mega{position:fixed;left:12px;right:12px;top:auto;min-width:0;grid-auto-flow:row;max-height:70vh;overflow:auto}.mm-col{min-width:0}.mm-more{grid-row:auto}}
.foot-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:28px}@media(max-width:700px){.foot-grid{grid-template-columns:1fr}}
.foot-grid>div{display:flex;flex-direction:column;gap:8px}.foot-grid a{color:#dfe6dc;text-decoration:none}.foot-grid a:hover{color:#fff;text-decoration:underline}
.foot-h{margin:0 0 4px;color:#fff;font-weight:700;font-size:.85rem;letter-spacing:.06em;text-transform:uppercase}
.foot-contact{color:#c9d1c6;margin:10px 0 0;line-height:1.7}.foot-legal{border-top:1px solid #ffffff22;margin-top:28px;padding-top:18px;color:#b9c2b6;font-size:.82rem}
.aud-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}@media(max-width:1000px){.aud-row{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:560px){.aud-row{grid-template-columns:1fr}}
.aud,.feat{display:flex;flex-direction:column;gap:6px;background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:20px;color:var(--charcoal);text-decoration:none;transition:transform .25s,box-shadow .25s,border-color .25s}
.aud:hover,.feat:hover{transform:translateY(-3px);box-shadow:0 14px 30px #1e28201a;border-color:var(--sage)}
.aud strong{margin-top:8px;font-size:1.05rem}.aud span,.feat p{color:var(--muted);margin:0}.aud em,.feat em{margin-top:auto;padding-top:8px;font-style:normal;font-weight:600;color:var(--sage-strong);font-size:.9rem}
.feat-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}@media(max-width:900px){.feat-grid{grid-template-columns:1fr 1fr}}@media(max-width:560px){.feat-grid{grid-template-columns:1fr}}
.feat h3{font-family:var(--font);font-weight:700;margin:10px 0 0}
.steps4{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;counter-reset:none}@media(max-width:900px){.steps4{grid-template-columns:1fr 1fr}}@media(max-width:560px){.steps4{grid-template-columns:1fr}}
.steps4 li{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:22px;position:relative}
.steps4 span{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--sage);color:#fff;font-weight:700}
.steps4 h3{font-family:var(--font);font-weight:700;margin:12px 0 4px}.steps4 p{margin:0;color:var(--muted)}
.pt-block .pv-ico{margin-bottom:10px}.pt-plan{margin-top:10px;font-size:.95rem}
.wide-shot,.block .shot{transform-origin:50% 0;will-change:transform}
.ins-step h2{transform:scale(.86);transform-origin:0 50%;transition:transform .5s cubic-bezier(.2,.8,.2,1)}.ins-step.on h2{transform:scale(1.08)}
.ins-step .eyebrow{transition:letter-spacing .5s}.ins-step.on .eyebrow{letter-spacing:.14em}
.ins-list li{transition:color .3s,background .3s,transform .35s,padding .35s;border-radius:12px}
.ins-list li.now{background:var(--sage-soft);transform:scale(1.06);padding-left:10px;padding-right:10px;font-weight:700;color:var(--sage-strong)}
.ins-list li.now .tick{border-color:var(--sage);box-shadow:0 0 0 5px #56715c33;animation:pulse 1.4s ease-in-out infinite}
@keyframes pulse{50%{box-shadow:0 0 0 9px #56715c11}}
.zoom-in{transform:scale(.82);opacity:.4;transition:transform .8s cubic-bezier(.2,.8,.2,1),opacity .8s}.zoom-in.in{transform:none;opacity:1}
@media(prefers-reduced-motion:reduce){.ins-step h2,.ins-list li,.zoom-in{transition:none;transform:none;animation:none;opacity:1}}
.site-header{z-index:60}
.foot-links{display:flex;flex-wrap:wrap;gap:8px 22px;margin:18px 0}
.chooser{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr));gap:10px;margin:8px 0 14px}
.chooser label{display:block;border:1px solid var(--border);border-radius:14px;padding:12px 14px;cursor:pointer;margin:0;background:var(--surface)}
.chooser input{margin-right:8px}.chooser label:has(input:checked){border-color:var(--sage);background:var(--sage-soft)}
.chooser small{display:block;color:var(--muted);font-weight:400;margin-top:4px}
"""

MENU = [
  ("Features", [
     ("Run your practice", [("therapists.html#notes", "note", "Notes and AI drafts", "SOAP, DAP, BIRP or your own"), ("therapists.html#schedule", "cal", "Scheduling and reminders", "Online booking, private reminders"),
                            ("therapists.html#video", "video", "Video sessions", "No app for patients to install"), ("insurance.html", "shield", "Insurance billing", "Coverage checks, claims, payments"),
                            ("therapists.html#billing", "card", "Payments", "Cards, AutoPay and superbills"), ("therapists.html#measures", "chart", "Check-ins and outcomes", "PHQ-9, GAD-7 and more, charted")]),
     ("Between sessions", [("patients.html", "user", "Patient app", "This week's exercise and a tracker"), ("patients.html#week", "book", "Activity library", "403 exercises and worksheets"), ("patients.html#couples", "heart", "Couples tools", "Two partners, one case")]),
  ], ("therapists.html", "See every feature")),
  ("Who it's for", [
     ("Practice type", [("practices.html#solo", "user", "Solo practice", "Just you, everything in one place"), ("practices.html#group", "users", "Group practice", "Several clinicians, one account"),
                        ("practices.html#couples", "heart", "Couples and family", "Built around two-partner cases"), ("practices.html#new", "grad", "Pre-licensed clinicians", "A plan for a smaller caseload"),
                        ("practices.html#tele", "video", "Telehealth only", "Every session remote")]),
  ], ("practices.html", "Compare practice types")),
  ("Pricing", "pricing.html"),
  ("Resources", [
     ("Learn", [("switching.html", "arrow", "Switching from another EHR", "What comes over, step by step"), ("policy-watch.html", "list", "Policy Watch (free)", "Federal rules that affect therapists"),
                ("pricing.html#compare", "tag", "How our price compares", "Real monthly totals"), ("privacy.html", "lock", "Privacy and safety", "Our honest HIPAA status")]),
  ], ("about.html#contact", "Talk to us")),
  ("About", "about.html"),
]

def header(active):
    def item(lbl, target):
        if isinstance(target, str):
            return f'<a class="nav-top" href="{target}"{" aria-current=page" if active == target else ""}>{e(lbl)}</a>'
        groups, (more_h, more_t) = target
        cols = "".join(f'<div class="mm-col"><p class="mm-h">{e(g)}</p>' + "".join(f'<a class="mm-link" href="{h}">{ico(k)}<span><strong>{e(t)}</strong><small>{e(d)}</small></span></a>' for h, k, t, d in links) + '</div>' for g, links in groups)
        return (f'<div class="nav-dd"><button type="button" class="nav-top" aria-expanded="false">{e(lbl)}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>'
                f'<div class="mega">{cols}<a class="mm-more" href="{more_h}">{e(more_t)} →</a></div></div>')
    links = "".join(item(l, t if isinstance(t, str) else (t, more)) for l, *rest in MENU for t, more in [(rest[0], rest[1] if len(rest) > 1 else None)])
    return f"""<div class="notice-band">{e(BRAND)} is in development. The demo portal uses fictional data only.</div>
<header class="site-header"><div class="inner">
  <a class="logo" href="index.html"><img src="icon.png" alt="">{e(BRAND)}</a>
  <nav aria-label="Main">{links}</nav>
  <div class="hdr-actions"><a class="btn secondary" href="{PORTAL}">Sign in</a><a class="btn" href="early-access.html">Get early access</a></div>
</div></header>"""

def footer():
    cols = [("Learn more", [("patients.html#couples", "Couples therapy"), ("switching.html", "Switching from another EHR"), ("policy-watch.html", "Policy Watch (free)"), ("pricing.html#compare", "How our price compares"), ("privacy.html", "Privacy and safety")]),
            ("Get started", [("early-access.html", "Early access"), (PORTAL, "Try the demo"), ("about.html#contact", "Contact us")])]
    return f"""<footer class="site-footer"><div class="inner"><div class="foot-grid">
  <div><a class="logo" href="index.html" style="color:#fff"><img src="icon.png" alt="">{e(BRAND)}</a><p class="foot-contact"><a href="mailto:{EMAIL}">{EMAIL}</a><br>{PHONE}</p></div>
  {"".join(f'<div><p class="foot-h">{e(h)}</p>' + "".join(f'<a href="{u}">{e(t)}</a>' for u, t in ls) + '</div>' for h, ls in cols)}
  </div><p class="foot-legal">© 2026 {e(BRAND)}. In development: features marked "coming soon" aren't available yet, and the demo uses fictional data. {e(BRAND)} is not a crisis service. In an emergency call 911, or call or text 988.</p>
</div></footer>"""

def page(fname, title, desc, body):
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)} | {e(BRAND)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)} | {e(BRAND)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="icon.png">
<link rel="icon" href="icon.png"><link rel="stylesheet" href="app.css"><style>{CSS}</style></head><body>
{header(fname)}<main>{body}</main>{footer()}
<script src="js/site.js" defer></script>
</body></html>"""
    (ROOT / fname).write_text(doc)

ICON = {  # simple line icons, drawn for this site
 "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 "book": '<path d="M4 4h11a3 3 0 0 1 3 3v13H7a3 3 0 0 1-3-3z"/><path d="M4 17a3 3 0 0 1 3-3h11"/>',
 "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2A5 5 0 0 1 21.5 19"/>',
 "list": '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>',
 "box": '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
 "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
 "steth": '<path d="M6 3v6a5 5 0 0 0 10 0V3"/><path d="M11 14v2a4 4 0 0 0 8 0v-2"/><circle cx="19" cy="12" r="2"/>',
 "share": '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/>',
}
def ico(k, cls=""): return f'<span class="pv-ico {cls}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg></span>'
def tiles(items, cls=""): return '<div class="pv-grid">' + "".join(f'<div class="pv-tile {cls}">{ico(k, cls)}<h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, t, d in items) + '</div>'
ICON.update({
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "video": '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "heart": '<path d="M12 20s-8-4.6-8-10.5A4.5 4.5 0 0 1 12 7a4.5 4.5 0 0 1 8 2.5C20 15.4 12 20 12 20z"/>',
 "note": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h5"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "grad": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
})

def chero(eyebrow, h1, lede, buttons=True, img=None):
    btns = f'<div class="btn-row"><a class="btn big" href="{PORTAL}">Try the demo</a><a class="btn big secondary" href="early-access.html">Get early access</a></div>' if buttons else ""
    pic = f'<div class="wide-shot"><div class="shot"><img src="img/{img}.png" alt="Screenshot from the demo portal with fictional data"></div></div>' if img else ""
    return f'<div class="inner"><div class="hero-c"><p class="eyebrow">{e(eyebrow)}</p><h1>{e(h1)}</h1>{f"<p class=lede>{e(lede)}</p>" if lede else ""}{btns}</div></div>{pic}'

def section(eyebrow, h2, p, inner, cls="", id_=""):
    i = f' id="{id_}"' if id_ else ""
    return f'<section class="site-section {cls}"{i}><div class="inner"><div class="section-head"><p class="eyebrow">{e(eyebrow)}</p><h2>{e(h2)}</h2>{f"<p>{e(p)}</p>" if p else ""}</div>{inner}</div></section>'

def cards(items):
    out = []
    for it in items:
        soon = '<span class="soon">coming soon</span>' if len(it) > 2 and it[2] == "soon" else ""
        out.append(f'<div class="card"><h3>{e(it[0])}{soon}</h3><p>{e(it[1])}</p></div>')
    return f'<div class="card-grid">{"".join(out)}</div>'

def block(id_, h, p, items, img=None, phone=False):
    lst = "".join(f"<li>{e(x)}{' <span class=soon>coming soon</span>' if s else ''}</li>" for x, s in [(i[:-7], True) if i.endswith(" (soon)") else (i, False) for i in items])
    pic = f'<div class="shot{" phone" if phone else ""}" style="margin-top:18px"><img src="img/{img}.png" alt="Screenshot from the demo portal with fictional data"></div>' if img else ""
    return f'<div class="block" id="{id_}"><div><h2>{e(h)}</h2><p class="muted">{e(p)}</p>{pic}</div><ul class="lst">{lst}</ul></div>'

def jump(items):
    return '<div class="jump"><div class="inner">' + "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in items) + '</div></div>'

def cta(h="Click around the demo. It takes five minutes.", p="Every patient in it is made up, so you can try anything."):
    return section("Try it", h, p, f'<div class="btn-row"><a class="btn big" href="{PORTAL}">Open the demo</a><a class="btn big secondary" href="early-access.html">Get early access</a><a class="btn big quiet" href="about.html#contact">Talk to us</a></div>', "dark cta-band")

def faq(qs):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in qs) + "</div>"

PT_BODY = (ROOT / "site-src" / "policy-tracker.html").read_text()
PLANS = [("Light", "$59", "Up to 20 patients a week", "Part-time therapists"), ("Standard", "$89", "Up to 35 patients a week", "Most therapists"), ("Full", "$119", "Up to 50 patients a week", "A full caseload")]

# ---------- home
page("index.html", "Practice software that keeps going after the session",
     "Scheduling, notes, billing and video, plus 403 exercises and worksheets your patients use during the week. Built with couples therapy in mind.",
     chero("Counseling software for therapists and the people they help",
           "Your patients spend one hour with you and 167 without you.",
           f"{BRAND} handles the running of your practice, and gives patients something real to work on between appointments, with couples built in from the start.", img="counselor-home")
     + '<section class="site-section" style="padding-top:36px"><div class="inner"><div class="trio">'
       '<div><strong>One price, nothing extra</strong><p>AI notes, video, claims and reminders come with every plan. No add-ons.</p></div>'
       '<div><strong>Two partners, one case</strong><p>Joint and individual sessions, with separate privacy for each partner.</p></div>'
       '<div><strong><span data-count="403">403</span> ready-made activities</strong><p>More than half are exercises to practice during the week, sorted by condition.</p></div></div></div></section>'
     + '<section class="site-section"><div class="inner"><div class="section-head"><p class="eyebrow">See it move</p><h2>Three things that happen in a normal week.</h2><p>Sample content with made-up patients.</p></div><div class="demo-row"><div class="demo-tile"><h3>A note drafts itself</h3><p class="muted">If you turn AI on for a patient, a draft is waiting after the session. You edit and sign.</p><div class="note-box" data-type-lines="[[&quot;S:&quot;, &quot;Partner A says arguments start over chores and end with both shutting down.&quot;], [&quot;O:&quot;, &quot;Both completed the listening exercise 4 of 7 days. Relationship check-in up 3 points.&quot;], [&quot;A:&quot;, &quot;Repair attempts are happening sooner. Draft for therapist review.&quot;], [&quot;P:&quot;, &quot;Continue the daily check-in; add a weekly 20-minute meeting.&quot;]]"><span class="tag">DRAFT</span><div class="typed"></div></div></div><div class="demo-tile"><h3>Practice adds up</h3><p class="muted">Patients tick off the days they practiced. Missed days don&#39;t erase anything.</p><div class="week" data-week="1101101"><div class="days"><div><div class="day"></div>Mon</div><div><div class="day"></div>Tue</div><div><div class="day"></div>Wed</div><div><div class="day"></div>Thu</div><div><div class="day"></div>Fri</div><div><div class="day"></div>Sat</div><div><div class="day"></div>Sun</div></div><div class="week-count">Done 0 of the last 1 day</div></div></div><div class="demo-tile"><h3>Answers open together</h3><p class="muted">In the couple space, each partner sees the other&#39;s answer only after both have answered.</p><div class="flip" tabindex="0" role="button" aria-label="Flip the couple card"><div class="flip-in"><div class="face"><small>Today&#39;s question</small><p style="font-family:var(--serif);font-size:1.2rem;margin-top:6px">What&#39;s one small thing your partner did this week that you appreciated?</p><small>Waiting for both of you…</small></div><div class="face back"><small>Both answered</small><p><b>Sam:</b> You made coffee before my early shift.</p><p><b>Jordan:</b> You asked how my interview went and really listened.</p><small>Tap to flip back</small></div></div></div></div></div></div></section>'
     + section("Who it's for", "Made for how you practice.", "", '<div class="aud-row">' + "".join(f'<a class="aud" href="practices.html#{k}">{ico(i)}<strong>{e(t)}</strong><span>{e(d)}</span><em>Learn more →</em></a>' for k, i, t, d in [
        ("solo", "user", "Solo practice", "Run the whole practice yourself, without five tools."), ("group", "users", "Group practice", "Shared calendar, one bill, each clinician's own caseload."),
        ("couples", "heart", "Couples and family", "Two partners in one case, each with their own privacy."), ("new", "grad", "Pre-licensed", "Start small with a plan sized for a growing caseload."), ("tele", "video", "Telehealth only", "Video, booking and payments, all online.")]) + '</div>', "alt")
     + section("Everything in one place", "One login instead of five.", "Each part shares the same patient record, so nothing is typed twice.", '<div class="feat-grid">' + "".join(f'<a class="feat" href="{h}">{ico(i)}<h3>{e(t)}</h3><p>{e(d)}</p><em>Explore →</em></a>' for h, i, t, d in [
        ("therapists.html#notes", "note", "Notes", "Your format or ours, with optional AI drafts you review and sign."), ("therapists.html#schedule", "cal", "Scheduling", "Online booking and reminders that never say what they're for."),
        ("therapists.html#video", "video", "Video sessions", "Patients click a link. Phone and live chat work too."), ("insurance.html", "shield", "Insurance", "Coverage checks, claims from notes, payments posted for you."),
        ("therapists.html#billing", "card", "Payments", "Cards, AutoPay with consent, and superbills."), ("therapists.html#measures", "chart", "Outcomes", "PHQ-9, GAD-7, PCL-5 and AUDIT-C, scored and charted."),
        ("patients.html", "user", "Patient app", "This week's exercise, a 7-day tracker and a Help me right now button."), ("patients.html#week", "book", "Activity library", "403 exercises and worksheets, sorted by condition."),
        ("patients.html#couples", "heart", "Couples tools", "A daily question both partners answer before either sees the other's.")]) + '</div>')
     + section("Getting started", "Four steps, and we do most of the work.", "", '<ol class="steps4">' + "".join(f'<li><span>{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate([
        ("Request early access", "Two minutes. Tell us your practice type and what you use now."), ("Have a 20-minute call", "We walk you through it and answer every question."),
        ("Bring your records", "We move your patient list and past notes with you, after a signed BAA."), ("Invite your patients", "You choose when. They get a link, no app to install.")], 1)) + '</ol>'
        + '<div class="btn-row" style="justify-content:center;margin-top:20px"><a class="btn" href="early-access.html">Get early access</a></div>', "alt")
     + section("What you can count on", "How we work with you.", "", '<div class="trio">'
        '<div><strong>Shaped by practice owners</strong><p>Therapists who run their own practices review what we build.</p></div>'
        '<div><strong>One clear price</strong><p>No per-claim fees, no AI add-on, no charge per reminder.</p></div>'
        '<div><strong>A person answers</strong><p>Email or call us and you reach the person building it.</p></div></div>')
     + section("Pricing", "$59, $89 or $119 a month.", "You choose by how many patients you see each week. Every feature is on every plan.", '<div class="btn-row"><a class="btn secondary" href="pricing.html">See plans and how we compare</a></div>', "alt")
     + section("Questions", "Quick answers.", "", faq([
        ("Is it ready to use with real patients?", "Not yet. It's in development and the demo uses made-up patients. Early-access therapists will be the first to use it with real patients, after the privacy steps on our privacy page are done."),
        ("Do I have to use AI?", "No. AI is off unless you turn it on for a specific patient, and you can turn it off again any time."),
        ("Does it work for individual therapy, not just couples?", "Yes. Couples tools are built in, but most of the platform works the same for one patient."),
        ("Can I leave?", "Yes, month to month, and you can export all your data whenever you want.")]))
     + cta())

# ---------- therapists
page("therapists.html", "For therapists", "Everything a therapist uses: notes, check-ins, scheduling, video, insurance and payments, in one record.",
     chero("For therapists", "Everything you use in a week, in one place.", "Here's what's included. Anything marked coming soon is planned but not built yet.", buttons=False)
     + jump([("notes", "Sessions and notes"), ("measures", "Check-ins"), ("schedule", "Scheduling and messages"), ("video", "Video, phone and chat"), ("billing", "Insurance and payments"), ("settings", "Your settings")])
     + '<div class="inner">'
     + block("notes", "Sessions and notes", "Write it yourself or start from a draft. Nothing is final until you sign it.",
        ["Prep view: last week's exercises, check-in scores and anything shared with you", "SOAP, DAP, BIRP, narrative or your own template", "AI transcription only for patients you choose who agree", "AI drafts labeled as drafts, never as clinical findings", "Ask for a shorter or longer note", "Signed notes lock; changes become addenda", "Treatment plans tied to notes and scores", "Whiteboard, EMDR tool, timer and interpreter in session"], "outcomes")
     + block("measures", "Check-ins and progress", "Pick which questionnaires each patient fills out and how often. Scores chart over time; couples show side by side.",
        ["PHQ-9 (depression)", "GAD-7 (anxiety)", "PCL-5 (PTSD)", "AUDIT-C (alcohol use)", "A short relationship check-in for couples", "A score is information for you, never a diagnosis"])
     + block("schedule", "Scheduling and messages", "The admin side runs on the same record as the care.",
        ["Online booking from times you open", "Calendar sync", "Text and email reminders with no private details", "Intake forms and e-signatures", "Secure messages inside the portal", "One list of everything waiting on you (soon)", "Supervision hours and co-signing (soon)", "Custom reports (soon)"])
     + block("video", "Video, phone and chat", "Patients click a link. No app to install.",
        ["Browser video with a waiting room", "Phone-only sessions, with the audio-only code where insurers allow it", "Scheduled live chat sessions (not billed to insurance)", "In-person visits use the same notes and record"])
     + block("billing", "Insurance and payments", "Insurance tools connect through the Stedi clearinghouse. In the demo they're simulated.",
        ["Eligibility and benefits checks", "Claims checked before they're sent", "Claim status and denial follow-up", "Cards, Apple Pay and Google Pay through Stripe or Square", "HSA and FSA cards", "AutoPay and superbills", "QuickBooks and Square sync", "Help writing appeals (soon)"])
     + block("settings", "Your settings, always", "Every default can be changed by you, per patient or for your whole practice.",
        ["Homework and reminder style", "AI on or off per patient", "Note format and length", "Session lengths and booking rules", "Which check-ins each patient gets", "Export all your data any time"])
     + '<p class="hint" style="padding-bottom:30px">Insurance tools help with the work; they don\'t guarantee coverage or payment. Card processors charge their usual fee (about 2.9% + 30¢); we add nothing.</p></div>'
     + cta())

# ---------- patients
page("patients.html", "For patients and couples", "What patients see: this week's exercise, private reminders, guided audio, a Help me right now button, and a shared space for couples.",
     chero("For patients and couples", "A calm place to do the work between appointments.", "Patients open the portal and see what their therapist suggested for this week. Here's what that looks like.", buttons=False)
     + jump([("week", "This week"), ("support", "When it's hard"), ("privacy", "Their privacy"), ("couples", "For couples")])
     + '<div class="inner">'
     + block("week", "This week's practice", "One clear thing to do, with a way to mark the days they did it.",
        ["Exercises and worksheets from a 403-activity library", "Programs that open one week at a time", "'Done 4 of the last 7 days' with no streaks to break", "Reminders that just say 'Time for your practice'", "A phone app (soon)"], "exercise", True)
     + block("support", "When it's hard", "Short, practical steps, and crisis numbers that never disappear.",
        ["Help me right now: steps for cravings, panic, triggers, anger and sleep", "988 and 911 always on screen", "Eight guided audio practices with captions", "Breathing, grounding, body scan and urge surfing", "Not monitored in real time; the patient decides if their therapist is told"], "help-now", True)
     + block("privacy", "Their privacy", "Patients decide who sees what, one answer at a time.",
        ["Journals are private unless the patient shares", "Each answer: only me, me and my therapist, or both partners", "Nothing private in texts, emails or notifications", "A balanced AI helper the therapist can turn off"])
     + block("couples", "For couples", "Most software treats every case as one person. Here a couple is one case with two people, each with their own privacy.",
        ["Joint and individual sessions in one case", "A daily question for the two of them", "Each partner sees the other's answer only after answering", "The therapist reads answers only if both partners share", "Relationship check-ins charted side by side", "106 couples activities and two couples programs"], "couple-space", True)
     + '</div>' + cta("See the patient side in the demo."))

# ---------- pricing (with comparison and switching)
COSTS = [
    ("SimplePractice", "$49, $79 or $99", "AI notes +$35/mo; insurance billing service $1.79 per claim", "https://www.simplepractice.com/pricing/"),
    ("TherapyNotes (with TherapyPortal)", "Solo $69", "AI notes +$40/mo; premium video +$15/mo; 25¢ per e-claim; 14¢ per eligibility check and per text reminder", "https://www.therapynotes.com/pricing/"),
    ("Jane", "$59 (20 appointments a month), $79 or $99", "AI scribe, group video and insurance billing cost extra", "https://jane.app/pricing"),
    ("TheraNest (Ensora Health)", "$29, $59 or $89", "AI scribe +$35/mo", "https://ensorahealth.com/pricing/theranest-mental-health/"),
    ("IntakeQ / PracticeQ", "$59.90 or $84.90", "Extra fees for added clinicians; caps on appointments and texts on some plans", "https://intakeq.com/pricing"),
]
TYPICAL = [  # one therapist, 25 sessions a week (about 100 a month), AI notes on, insurance billed for every session
    ("SimplePractice", "$79 Essential + $35 AI notes + 100 claims × $1.79", "$293"),
    ("TherapyNotes", "$69 + $40 AI notes + 100 e-claims × 25¢ + 100 eligibility checks × 14¢ + 100 text reminders × 14¢", "$162"),
    ("TheraNest", "$59 + $35 AI scribe, before any billing costs", "$94 or more"),
    ("Jane", "$79, plus AI scribe and insurance billing add-ons", "$79 plus add-ons"),
    ("IntakeQ / PracticeQ", "$84.90, plus any extra-clinician or usage fees", "$84.90 or more"),
]
page("pricing.html", "Pricing", "Light $59, Standard $89, Full $119 a month, every feature included, with the published prices of SimplePractice, TherapyNotes, Jane, TheraNest and IntakeQ side by side.",
     chero("Pricing", "Choose by caseload. Everything is included.", "Planned prices, which may change before launch. Early-access therapists keep their price for as long as they stay.", buttons=False)
     + '<div class="inner"><div class="card-grid">' + "".join(f'<div class="card{" tint" if n == "Standard" else ""}"><h3>{n}</h3><p style="margin:8px 0"><strong style="font-family:var(--serif);font-size:2.2rem;color:var(--charcoal)">{p}</strong> a month</p><p><strong>{l}</strong></p><p>{f}</p><div class="btn-row"><a class="btn{"" if n == "Standard" else " secondary"}" href="early-access.html">Get early access</a></div></div>' for n, p, l, f in PLANS) + '</div>'
     + '<p class="muted" style="margin-top:22px"><strong>On every plan:</strong> patient portal, scheduling and reminders, video/phone/chat, AI notes (your choice per patient), the 403-activity library and programs, couples tools, check-ins with charts, insurance claims, card payments and secure messages.</p></div>'
     + section("How we compare", "Published prices from the five platforms therapists mention most.", "Taken from each company's pricing page or recent independent pricing guides in December 2026, for one clinician, without promotions. Prices change, so check the links.",
        '<div class="table-wrap" id="compare"><table class="compare-table"><thead><tr><th>Platform</th><th>Monthly price</th><th>Extra charges</th></tr></thead><tbody>'
        + f'<tr style="background:var(--sage-soft)"><td><strong>{e(BRAND)}</strong></td><td>$59, $89 or $119</td><td>None. Card processor fee only.</td></tr>'
        + "".join(f'<tr><td><a href="{u}" target="_blank" rel="noopener">{e(n)}</a></td><td>{e(p)}</td><td>{e(x)}</td></tr>' for n, p, x, u in COSTS)
        + '</tbody></table></div>'
        + '<h3 style="margin-top:34px">What a typical month actually costs</h3><p class="muted">One therapist, 25 sessions a week (about 100 a month), AI notes turned on, and insurance billed for every session. Worked out only from the published fees in the table above.</p>'
        + '<div class="table-wrap"><table class="compare-table"><thead><tr><th>Platform</th><th>How it adds up</th><th>Monthly total</th></tr></thead><tbody>'
        + f'<tr style="background:var(--sage-soft)"><td><strong>{e(BRAND)}</strong></td><td>Standard plan. AI notes, claims, eligibility checks and reminders are included.</td><td><strong>$89</strong></td></tr>'
        + "".join(f'<tr><td>{e(n)}</td><td>{e(h)}</td><td><strong>{e(t)}</strong></td></tr>' for n, h, t in TYPICAL)
        + '</tbody></table></div>'
        + '<div class="trio" style="margin-top:22px"><div><h3>No per-claim fees</h3><p>Send 10 claims or 200. The price stays the same.</p></div><div><h3>No AI add-on</h3><p>AI note drafts come with every plan, for the patients you choose.</p></div><div><h3>No per-text fees</h3><p>Reminders and eligibility checks are included.</p></div></div>'
        + '<p class="hint">TherapyPortal is the patient portal that comes with TherapyNotes. Trademarks belong to their owners; we are not affiliated with these companies.</p>', "alt")
     + section("Switching", "Coming from another EHR?", "We move your records with you, and nothing goes live until you've checked it.", '<div class="btn-row" id="switch"><a class="btn secondary" href="switching.html">How switching works</a></div>')
     + section("Fine print", "In plain words.", "", faq([
        ("Is there a free trial?", "Yes, 30 days, no card needed."),
        ("What if I go over my weekly number?", "Nothing is blocked and there's no surprise charge. If it happens two weeks in a row, we'll suggest the next plan and you decide."),
        ("Is there a yearly price?", "Yes: pay for the year and get two months free."),
        ("Any other fees?", "Only the card processor's fee on patient payments (about 2.9% + 30¢), which goes to the processor."),
        ("Group practice, or more than 50 patients a week?", "Talk to us and we'll set a price together."),
        ("Can I cancel?", "Yes, any time, and you can export everything.")]), "alt")
     + cta())

# ---------- who it's for
PTYPES = [
 ("solo", "user", "Solo practice", "You're the therapist, the scheduler and the biller.", ["Booking, notes, claims and payments in one place", "AI note drafts for the patients you choose", "Reminders and payments that run themselves", "Most solo therapists fit the Light or Standard plan"], "Light $59 or Standard $89"),
 ("group", "users", "Group practice", "Several clinicians sharing patients, rooms and billing.", ["One account with each clinician's own caseload", "A shared calendar and shared billing", "Owners set practice-wide defaults; each clinician can adjust their own", "Roles so each person sees only what they need"], "Priced together with you"),
 ("couples", "heart", "Couples and family", "Most software treats every case as one person. Yours aren't.", ["Two partners in one case, with joint and individual sessions", "Each partner has their own private journal and settings", "A daily question both answer before either sees the other's", "Relationship check-ins charted over time"], "Any plan"),
 ("new", "grad", "Pre-licensed and new practices", "Building a caseload and keeping costs down.", ["Start on the Light plan and move up when you grow", "The same features as every other plan", "Ready-made activities so you don't build homework from scratch", "Month to month, so you're never locked in"], "Light $59"),
 ("tele", "video", "Telehealth only", "Every session happens on a screen.", ["Video, phone and live chat with no app for patients", "Online booking patients can do any time", "Card payments and AutoPay with consent", "Intake forms and consents signed online"], "Any plan"),
]
page("practices.html", "Who it's for", "Counseling Companion for solo practices, group practices, couples and family therapists, pre-licensed clinicians and telehealth-only practices.",
     chero("Who it's for", "Whatever your practice looks like.", "The same platform, set up around how you work. Every plan includes every feature.", buttons=False)
     + jump([(k, t) for k, i, t, *_ in PTYPES])
     + '<div class="inner">' + "".join(f'<div class="block pt-block" id="{k}"><div>{ico(i)}<h2>{e(t)}</h2><p>{e(d)}</p><p class="pt-plan">Usually: <strong>{e(plan)}</strong></p></div><ul class="checks">' + "".join(f'<li>{e(x)}</li>' for x in pts) + '</ul></div>' for k, i, t, d, pts, plan in PTYPES) + '</div>'
     + cta("Not sure which fits? Tell us about your practice.", "We'll suggest a plan, and you can change it any time."))

# ---------- insurance
INS = [('Coverage checked', 'Before the first visit', "Check a patient's mental health benefits in one click: whether they're covered, their copay or coinsurance, and how much deductible is left. The patient sees an estimate before they book."), ('Claim filled in from the note', 'After you sign the note', 'Signing the note fills in the claim: the session code from its length, the diagnosis you chose, the date, place of service and your practice details. Nothing is typed twice.'), ('Errors caught before sending', 'Before it leaves', 'Missing details, like an NPI, a member ID or a diagnosis code, are flagged in plain words before the claim goes out, so fewer come back.'), ('Claim sent', 'Same day', "Claims go electronically to the insurer through our clearinghouse partner, one at a time or all of the day's at once."), ('Status updates', 'Over the next days', "When the insurer accepts or rejects the claim, its status changes on its own. You don't have to log in to a payer website to find out."), ('Payment posted', 'When the insurer pays', "The insurer's payment report is read for you. What they paid is posted to the patient's account and matched to the session."), ("Patient's share billed", 'Right after', "Whatever the insurer didn't cover, like a copay or deductible, goes to the patient as one clear bill, and can be paid by saved card if they agreed."), ('Denials flagged with the reason', 'If something goes wrong', "A denied claim is flagged with the insurer's reason in plain words, so you can fix it and send it again.")]
page("insurance.html", "Insurance billing", "Check coverage, send claims from signed notes, track status, post insurer payments and bill the patient's share, all inside Counseling Companion.",
     chero("Insurance", "From session to paid claim, without the paperwork.", "Scroll down and watch a sample claim go from coverage check to payment. Every step happens inside the portal.", buttons=False)
     + '<section class="site-section" style="padding-top:10px"><div class="inner"><div class="ins-wrap" data-claim>'
     + '<div class="ins-steps">' + "".join(f'<div class="ins-step" data-i="{i}"><p class="eyebrow">Step {i + 1} · {e(w)}</p><h2>{e(t)}</h2><p>{e(d)}</p></div>' for i, (t, w, d) in enumerate(INS)) + '</div>'
     + '<aside class="ins-card" aria-label="Sample claim progress"><p class="eyebrow" style="margin:0">Sample claim</p><h3>Patient 1042 · 53-minute session</h3><p class="muted" style="margin:0 0 14px">Made-up patient. Code 90837.</p><ol class="ins-list">'
     + "".join(f'<li data-i="{i}"><span class="tick"></span><span>{e(t)}</span></li>' for i, (t, w, d) in enumerate(INS)) + '</ol>'
     + '<div class="ins-paid" data-show="5"><span>Insurer paid</span><strong>$142.00</strong><span>Patient share</span><strong>$30.00</strong></div></aside>'
     + '</div></div></section>'
     + section("Why it matters", "Insurance is where therapists lose the most time.", "Published numbers from KFF and the American Psychological Association.",
        '<div class="stat-row">'
        + "".join(f'<a class="stat zoomable" href="{u}" target="_blank" rel="noopener"><strong data-num="{n}">{n}</strong><span>{t}</span><small>{src}</small></a>' for n, t, src, u in [
          ("1 in 5", "in-network claims were denied by HealthCare.gov plans in 2023", "KFF", "https://www.kff.org/private-insurance/claims-denials-and-appeals-in-aca-marketplace-plans-in-2023/"),
          ("Under 1%", "of denied claims were appealed in 2024", "KFF", "https://www.kff.org/private-insurance/claims-denials-and-appeals-in-aca-marketplace-plans-in-2024/"),
          ("38%", "of psychologists didn't accept any insurance in 2025", "APA Practitioner Survey", "https://www.apa.org/pubs/reports/practitioner/2025/index"),
          ("82%", "of psychologists named low pay rates as a barrier to joining insurance networks", "APA, 2024", "https://www.apa.org/news/press/releases/2024/12/insurance-challenges-limit-psychologists")])
        + '</div><p class="hint" style="margin-top:14px">KFF figures cover HealthCare.gov marketplace plans, not every insurer. Tap a number to read the source.</p>', "alt")
     + section("What you'll see", "Plain words, not codes.", "Made-up examples of what the portal shows.",
        '<div class="ex-row">'
        '<div class="ex-card"><p class="eyebrow">Coverage check · Patient 1042</p><h3>Covered for outpatient therapy</h3><dl><dt>Copay</dt><dd>$30 a session</dd><dt>Deductible left</dt><dd>$0 of $1,500</dd><dt>Prior authorization</dt><dd>Not needed</dd><dt>Visit limit</dt><dd>None listed</dd></dl><p class="ex-note">The patient sees "Your estimated cost: $30" before booking.</p></div>'
        '<div class="ex-card"><p class="eyebrow">Before sending · Patient 1077</p><h3>1 thing to fix</h3><p class="ex-warn">The member ID has 8 characters. This insurer\'s IDs have 11.</p><p class="ex-note">Caught before the claim left, so it doesn\'t come back weeks later.</p></div>'
        '<div class="ex-card ex-bad"><p class="eyebrow">Denied · Patient 1063</p><h3>Missing information</h3><p>Insurer\'s code: CO-16</p><p class="ex-warn"><strong>In plain words:</strong> the claim didn\'t include the diagnosis code from your note.</p><p><strong>What to do:</strong> add the diagnosis and send a corrected claim. This is a fix, not an appeal.</p></div>'
        '</div>')
     + section("Questions therapists ask first", "Straight answers.", "", faq([
        ("Is my patients' data safe?", "Patient details are stored encrypted on our server, and only the people in your practice can see them. Claims carry only what the insurer requires. Before any real claim is sent, we'll have signed Business Associate Agreements with you and with our clearinghouse partner. We're not HIPAA compliant yet, and our Privacy page lists what's left."),
        ("How is this different from doing it in-house?", "It is in-house. We're software, not a billing company: we don't take a percentage of your collections, and nobody outside your practice works your claims. What changes is the busywork. Claims fill in from your notes, errors are caught before sending, status and payments update on their own, and denials arrive with the reason in plain words."),
        ("Which denials are worth appealing?", "Missing or wrong information (a member ID, a diagnosis code, a date) usually isn't an appeal at all. You fix it and send a corrected claim. Medical-necessity and prior-authorization denials are often worth appealing, with your notes and treatment plan attached. Timely-filing denials are worth fighting only if you can prove you sent the claim on time, and the portal keeps that record for you. Services the plan doesn't cover, like couples therapy under many plans, rarely win on appeal. Check the patient's benefits instead and talk with them about paying privately."),
        ("Do you write appeals for me?", "Not today. The portal shows the denial reason, what to fix and the notes to attach. You or your biller send the appeal. We'll say so on this page if that changes."),
        ("Is there a per-claim fee?", "No. Coverage checks and claims are included in every plan."),
        ("How fast will I get paid?", "That depends on the insurer, not on us. Electronic claims are usually paid faster than paper ones, and you see each claim's status as soon as the insurer reports it."),
        ("Which insurers?", "Most US commercial insurers and many Medicaid and Medicare plans accept electronic claims through our clearinghouse partner. Some need a one-time enrollment, and we'll help you with it."),
        ("Is this working today?", "It's in development. The claims connection is built and tested with made-up claims, and isn't switched on for real insurers yet. In the demo it's simulated."),
        ("Do I have to take insurance?", "No. Private-pay practices can turn insurance off and use card payments and superbills instead.")]), "alt")
     + cta("Spending your evenings on claims? Let's talk.", "Tell us how you bill today, and we'll show you what changes."))

# ---------- switching
SOURCES = [
  ("SimplePractice", "A full data export (Settings, then Data export) arrives as a ZIP of folders: records, notes, billing and stored documents, mostly as PDFs. Client details come separately as a CSV report.", "https://support.simplepractice.com/hc/en-us/articles/42705938010381-Transferring-client-data-FAQs"),
  ("TherapyNotes", "They recommend requesting a data export before you cancel. Notes can also be downloaded as PDFs. Ask their support what the export includes for your account.", "https://support.therapynotes.com/hc/en-us/articles/30661442725787-Account-Termination-Account-Abandonment"),
  ("Jane", "The patient list exports to CSV from Reports. A full chart export is requested by the account owner from Jane support. Psychotherapy notes export per patient as CSV or PDF.", "https://jane.app/guide/batch-chart-export-for-practitioners"),
  ("Headway", "Headway's charts are shared between every Headway provider who sees the patient, and we found no public guide to exporting them. Ask Headway support for your patients' records before you leave.", "https://help.headway.co/hc/en-us/articles/13042026808212"),
  ("TheraPlatform", "Has an Export Data feature for client data and notes, including to CSV, meant for switching or closing a practice.", "https://theraplatform.zendesk.com/hc/en-us/articles/360013393952-Export-Data"),
  ("Practice Better", "Each client's file can be saved as an archive from the client list. For every client at once, ask their support for a bulk export.", "https://help.practicebetter.io/hc/en-us/articles/234807887-Exporting-Client-Records-From-Practice-Better"),
]
page("switching.html", "Switching to Counseling Companion", "How moving from SimplePractice, TherapyNotes, Jane, Headway, TheraPlatform or Practice Better works: what each lets you export, what comes over, and what stays a PDF.",
     chero("Switching", "Bring your practice with you.", "Every major system lets you take your records when you leave. Here's what each one gives you, and what we do with it.", buttons=False)
     + '<section class="site-section"><div class="inner"><div class="section-head"><p class="eyebrow">How it works</p><h2>A sample move, step by step.</h2><p>Scroll down and watch a made-up practice move over from SimplePractice.</p></div><div class="ins-wrap" data-claim>'
     + '<div class="ins-steps">' + "".join(f'<div class="ins-step" data-i="{i}"><p class="eyebrow">Step {i + 1} · {e(w)}</p><h2>{e(t)}</h2><p>{e(d)}</p></div>' for i, (t, w, d) in enumerate([('Agreement signed', 'Day 1', 'We sign a Business Associate Agreement with you before a single record moves.'), ('Export requested', 'Day 1', 'You ask your current EHR for your data, using the guides further down this page. Most take a few days.'), ('Files uploaded securely', 'When it arrives', 'You upload the export straight into your account. Never by email.'), ('Patients matched', 'Within a few days', 'Names, contact details and insurance are matched into patient records. During early access we do this with you by hand.'), ('Past notes attached', 'Same step', 'Old notes come over as read-only PDFs, filed under each patient.'), ('You check every patient', 'Before going live', "Nothing goes live until you've looked through it and said it's right."), ('Patients invited', 'When you choose', 'Patients get a link to their new portal. No app to install.')])) + '</div>'
     + '<aside class="ins-card" aria-label="Sample move progress"><p class="eyebrow" style="margin:0">Sample move</p><h3>Maple Street Counseling</h3><p class="muted" style="margin:0 0 14px">Made-up practice, 48 patients, from SimplePractice.</p><ol class="ins-list">'
     + "".join(f'<li data-i="{i}"><span class="tick"></span><span>{e(t)}</span></li>' for i, (t, w, d) in enumerate([('Agreement signed', 'Day 1', 'We sign a Business Associate Agreement with you before a single record moves.'), ('Export requested', 'Day 1', 'You ask your current EHR for your data, using the guides further down this page. Most take a few days.'), ('Files uploaded securely', 'When it arrives', 'You upload the export straight into your account. Never by email.'), ('Patients matched', 'Within a few days', 'Names, contact details and insurance are matched into patient records. During early access we do this with you by hand.'), ('Past notes attached', 'Same step', 'Old notes come over as read-only PDFs, filed under each patient.'), ('You check every patient', 'Before going live', "Nothing goes live until you've looked through it and said it's right."), ('Patients invited', 'When you choose', 'Patients get a link to their new portal. No app to install.')])) + '</ol>'
     + '<div class="ins-paid" data-show="5"><span>Patients moved</span><strong>48 of 48</strong><span>Notes attached</span><strong>1,204 PDFs</strong></div></aside>'
     + '</div><p class="hint" style="margin-top:18px">A self-serve import tool is coming. Until then, we do the matching with you.</p></div></section>'
     + '<div class="inner">'
     + block("moves", "What comes over", "How much is structured depends on what your old system exports.",
        ["Patient names, contact details and insurance (from a CSV)", "Upcoming appointments, re-entered or imported from a list", "Past notes, attached to each patient as PDFs", "Intake forms, consents and other documents as files", "Balances you enter as starting amounts", "Your note templates, rebuilt with you"])
     + block("stays", "What doesn't come over", "Being upfront saves surprises.",
        ["Past notes don't become editable notes; they stay as read-only PDFs", "Claims still open in the old system are best finished there", "Saved cards can't be moved; patients add a card again", "Patient portal logins; patients get a new invitation", "Telehealth links; new ones are made automatically"])
     + '</div>'
     + section("Where to start", "Exporting from your current EHR.", "From each company's own help pages, checked December 2026. Menus change, so follow their current steps.",
        '<div class="card-grid">' + "".join(f'<div class="card"><h3>{e(n)}</h3><p>{e(d)}</p><p style="margin-top:10px"><a href="{u}" target="_blank" rel="noopener">{"Their notes help page" if n == "Headway" else "Their export guide"}</a></p></div>' for n, d, u in SOURCES) + '</div>'
        + '<p class="hint" style="margin-top:18px">Anything else, including a spreadsheet or paper charts, works too. Keep your old account open until you have checked your export, and keep records for as long as your state requires. Trademarks belong to their owners; we are not affiliated with these companies.</p>', "alt")
     + cta("Thinking about switching? Tell us what you use now.", "We'll tell you honestly what will come over from your system."))

# ---------- policy watch
page("policy-watch.html", "Policy Watch", "A free list of federal rules and bills that affect therapists, such as telehealth, Medicare payment, parity and privacy, each linked to the official text and updated daily.",
     chero("Free tool", "Policy Watch", "Federal rules and bills that could change how you practice or get paid, updated every day from official government sources.", buttons=False) + PT_BODY)

# ---------- privacy
STATUS = [("Fictional data only in the demo", "done"), ("Secrets kept on the server, never in the browser", "done"),
          ("Signed BAAs with hosting and service providers", "planned"), ("Security risk assessment", "planned"),
          ("Written privacy and security policies", "planned"), ("Two-step sign-in", "planned"), ("First real patients", "after the above")]
page("privacy.html", "Privacy and safety", "How patient information is protected, what we will never do, and our honest HIPAA status.",
     chero("Privacy and safety", "Privacy choices are built into every screen.", "What protects information today, the lines we won't cross, and exactly where we are before real patients.", buttons=False)
     + '<div class="inner"><div class="pv-flow" aria-label="How a patient answer is shared">'
       '<div class="pv-node">' + ico("book") + '<strong>Patient writes</strong><small>A journal entry or answer</small></div><div class="pv-arrow">→</div>'
       '<div class="pv-node pv-key">' + ico("eye") + '<strong>Patient chooses</strong><small>Only me · me and my therapist · both partners</small></div><div class="pv-arrow">→</div>'
       '<div class="pv-node">' + ico("users") + '<strong>Only those people see it</strong><small>Nothing is shared by default</small></div></div></div>'
     + section("Built in", "How information is protected.", "", tiles([
        ("eye", "Patients choose who sees what", "Every answer, journal and check-in has its own sharing setting."),
        ("bell", "Nothing private in reminders", "Texts, emails and notifications never name an exercise, condition or session detail."),
        ("users", "Each role sees only its part", "Patients, partners and therapists see what their role allows, nothing more."),
        ("list", "A record of access", "A log of who opened or changed what."),
        ("key", "Keys stay on the server", "Payment and insurance keys never reach anyone's browser."),
        ("box", "Your data, exportable", "Export everything at any time. No lock-in.")]), "alt")
     + section("Lines we won't cross", "Four promises.", "", tiles([
        ("tag", "We never sell patient data", "Not to advertisers, not to anyone."),
        ("mic", "No recording without a choice", "AI transcription is off unless the therapist turns it on for a patient who agrees."),
        ("steth", "AI never diagnoses", "AI text is labeled as a draft and is never a clinical finding."),
        ("share", "Journals are never shared automatically", "The patient decides, every time.")], "no"))
     + section("Honest status", "Where we are on HIPAA.", "We don't claim HIPAA compliance yet. This is the list we finish before any real patient data.",
        '<ol class="pv-steps">' + "".join(f'<li class="st-{k.split()[0]}"><span class="dot"></span><span class="txt">{e(t)}</span><span class="pill">{e(k)}</span></li>' for t, k in STATUS) + '</ol>', "alt")
     + cta())

# ---------- about + contact
page("about.html", "About and contact", f"Why {BRAND} exists, who is building it, and how to reach us.",
     chero("About", "We're small, and we're trying to help.", "Counseling Companion is being built by one student with advice from therapists who run their own practices. Here's the whole story.", buttons=False)
     + '<section class="site-section" style="padding-top:10px"><div class="inner prose">'
     + "<h2>How it started</h2>"
     + f"<p>{BRAND} began as a college project. Gavriel Rubin, a student at Yeshiva University, set out to interview psychologists about what makes their work harder than it needs to be. The answers were remarkably alike.</p>"
     + "<p>Therapists told us they pay for one system for notes, another for video, another for reminders and sometimes another for worksheets. They told us the price on a pricing page is rarely the price on the bill, once AI notes, claims, text reminders and eligibility checks are each charged separately. And they told us that the work patients do between sessions matters a great deal, but the software they use barely supports it, especially for couples.</p>"
     + "<h2>Who's behind it</h2>"
     + "<p>Gavriel builds the product. He is advised by several licensed therapists who own and run their own practices and employ other therapists. They run the business side every day, so they know what scheduling, billing and paperwork cost in time and money. They review what we build and tell us when something won't work in a real practice.</p>"
     + "<h2>What we're trying to do</h2>"
     + "<p>Build one place that runs a practice and helps patients between sessions, at one price that covers everything. No per-claim fees, no AI add-on and no charge for each text reminder. Most therapists in private practice are running a small business, and they shouldn't have to read the fine print to know what they'll pay.</p>"
     + "<h2>Where we are, honestly</h2>"
     + "<ul class='checks'><li>The portal is in development. The demo uses made-up patients only.</li><li>We are not HIPAA compliant yet. Our <a href='privacy.html'>Privacy page</a> lists exactly what's left before any real patient data.</li><li>Prices are planned and may change before launch. Early-access therapists keep theirs.</li><li>We'll tell you plainly what we can't do yet, and won't promise what we haven't built.</li></ul>"
     + "<h2>What we believe</h2><ul class='checks'><li>Therapists control every setting.</li><li>Patients control what they share.</li><li>AI helps with paperwork and never makes clinical decisions.</li><li>One clear price, with no surprise fees.</li></ul></div></section>"
     + f"""<section class="site-section alt" id="contact"><div class="inner"><div class="split" style="align-items:start">
  <div class="card" style="margin:0;padding:24px"><h2 style="margin-top:0">Talk to us</h2>
    <form onsubmit="event.preventDefault();const f=new FormData(this);location.href='mailto:{EMAIL}?subject='+encodeURIComponent('Question or demo request')+'&body='+encodeURIComponent('Name: '+f.get('n')+'\\nState: '+f.get('s')+'\\nGood times for a call: '+f.get('w')+'\\n\\n'+f.get('m'));">
      <label for="n">Your name</label><input id="n" name="n" type="text" required>
      <label for="s">State</label><input id="s" name="s" type="text">
      <label for="w">Good times for a 20-minute call (optional)</label><input id="w" name="w" type="text">
      <label for="m">Message</label><textarea id="m" name="m" rows="3"></textarea>
      <div class="btn-row"><button class="btn" type="submit">Send</button></div>
      <p class="hint">This opens an email to us. Please don't include any patient information.</p></form></div>
  <div><h2>Other ways to reach us</h2><p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Phone: {PHONE}</p><p>Want to look around first? <a href="{PORTAL}">Open the demo</a>. Every patient in it is made up.</p>
    <p class="hint">If you or someone you know is in crisis, call or text 988, or call 911. We can't respond to emergencies.</p></div>
</div></div></section>""")

# ---------- early access
TYPES = [("solo", "Solo private practice", "Just me"), ("new", "Pre-licensed or new graduate", "Still building hours"), ("couples", "Couples and family", "Mostly two-partner cases"),
         ("group", "Group practice", "Several clinicians"), ("tele", "Telehealth only", "All sessions remote")]
page("early-access.html", "Early access", "Be one of our first 25 therapists: keep your price as long as you stay and help decide what we build next.",
     chero("Early access", "Be one of the first 25 therapists.", "Early-access therapists keep their price for as long as they stay and talk with us regularly about what to build next. A person reads every request.", buttons=False)
     + f"""<section class="site-section" style="padding-top:10px"><div class="inner"><div class="split" style="align-items:start">
  <div class="card" style="margin:0;padding:26px"><h2 style="margin-top:0">Request early access</h2>
  <form id="fm" onsubmit="event.preventDefault();const f=new FormData(this);location.href='mailto:{EMAIL}?subject='+encodeURIComponent('Early access request: '+f.get('type'))+'&body='+encodeURIComponent(['Practice: '+f.get('type'),'Name: '+f.get('name'),'License: '+f.get('lic'),'State: '+f.get('state'),'Patients a week: '+f.get('n'),'Clinicians (group only): '+f.get('team'),'Current software: '+f.get('sw'),'Biggest headache: '+f.get('pain')].join('\\n'));">
    <p style="margin:0 0 4px;font-weight:600">What kind of practice?</p><div class="chooser">{''.join(f'<label><input type="radio" name="type" value="{e(t)}" data-k="{k}"{" checked" if k == "solo" else ""}>{e(t)}<small>{e(d)}</small></label>' for k, t, d in TYPES)}</div>
    <div id="teamwrap" hidden><label for="team">How many clinicians?</label><input id="team" name="team" type="text"></div>
    <label for="name">Your name</label><input id="name" name="name" type="text" required>
    <label for="lic">License</label><select id="lic" name="lic"><option>LMFT</option><option>LCSW</option><option>LPC / LMHC</option><option>Psychologist (PhD / PsyD)</option><option>Pre-licensed / associate</option><option>Other</option></select>
    <label for="state">State</label><input id="state" name="state" type="text">
    <label for="n">About how many patients a week?</label><input id="n" name="n" type="text">
    <label for="sw">What do you use now?</label><input id="sw" name="sw" type="text" placeholder="e.g. SimplePractice, paper, nothing yet">
    <label for="pain">What eats up the most time in your week?</label><textarea id="pain" name="pain" rows="3"></textarea>
    <div class="btn-row"><button class="btn big" type="submit">Send request</button></div>
    <p class="hint">This opens an email to us. Please don't include any patient information.</p></form></div>
  <div><h2>What you get</h2><ul class="checks"><li>Your plan's price, kept for as long as you stay</li><li>Regular calls where your feedback shapes what we build</li><li>One-on-one setup, and help moving your records</li><li>All of it confirmed in writing</li></ul>
  <h2>What it isn't</h2><ul class="checks"><li>No card and no charge to ask</li><li>No account is created until we talk</li><li>Asking doesn't guarantee a spot</li></ul></div>
</div></div></section>
<script>(()=>{{const tw=document.getElementById("teamwrap");const upd=()=>{{const c=document.querySelector('input[name=type]:checked');tw.hidden=!c||c.dataset.k!=="group";}};
document.querySelectorAll('input[name=type]').forEach(r=>r.addEventListener("change",upd));const k=new URLSearchParams(location.search).get("type");const r=k&&document.querySelector('input[data-k="'+k+'"]');if(r)r.checked=true;upd();}})();</script>""")

# ---------- forwarding pages for old addresses
for old, new in MOVED.items():
    (ROOT / old).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{new}"><title>Moved</title></head><body><p>This page moved to <a href="{new}">{new}</a>.</p></body></html>')

print("built", len(list(ROOT.glob("*.html"))), "html files")
