#!/usr/bin/env node
// Policy Tracker data job. Pulls official federal records that affect therapists and writes data/policies.json.
// Sources: Federal Register API (no key) and Congress.gov API (CONGRESS_API_KEY, or the public DEMO_KEY).
// Optional: OPENSTATES_API_KEY adds state bills. Nothing here is legal advice; every item links to its source.
// Run: node site-src/policy_fetch.mjs     (Node 18+, no packages needed)
import { writeFileSync, mkdirSync, readFileSync, existsSync } from "node:fs";

const OUT = new URL("../data/policies.json", import.meta.url);
const SINCE = "2025-01-01";
const CONGRESS = 119;
const CONGRESS_KEY = process.env.CONGRESS_API_KEY || "DEMO_KEY";
const OS_KEY = process.env.OPENSTATES_API_KEY || "";

// what counts as relevant to a therapy practice
const RELEVANT = /\b(mental health|behavioral health|mental illness|psychotherap|psycholog|counselors?\b|counseling services|social workers?|marriage and family|family therap|telehealth|telemedicine|substance use|opioid use disorder|addiction|alcohol use disorder|suicid|988|crisis line|mental health parity|confidentiality of substance|eating disorder|post-?traumatic|ptsd|physician fee schedule)/i;
const NOT = /\b(veterinar|firearm sale|pesticide|aircraft|fisher|repatriation|medical devices;|reproductive health|tobacco|head start|hospice wage)/i;

// categories, in order of priority; each with a short note we wrote about why it can matter
const CATS = [
  ["Telehealth", /telehealth|telemedicine|audio-only|remote (care|services)|virtual (care|visit)/i, "Could change whether, where and how you can see and bill patients by video or phone."],
  ["Privacy and records", /42 cfr part 2|confidentiality of substance|hipaa|privacy|health information|interoperab/i, "Could change how you store, share or release patient records, especially substance use records."],
  ["Parity", /parity/i, "Parity rules require insurers to cover mental health and substance use care on terms comparable to medical care, which affects denials and limits."],
  ["Payment rates", /fee schedule|payment rate|reimburse|rate increase|payment (policies|update)/i, "Could raise or lower what insurers pay you per session."],
  ["Prior authorization", /prior auth|utilization management|step therapy/i, "Could change how often you need insurer approval before treating."],
  ["Medicare", /medicare/i, "Affects therapists who see Medicare patients, including LMFTs and mental health counselors, who can bill Medicare since 2024."],
  ["Medicaid", /medicaid|chip\b/i, "Affects therapists who accept Medicaid, including coverage and payment."],
  ["Licensing and compacts", /licens|compact|interstate/i, "Could change who can practice where, including across state lines."],
  ["Substance use", /substance use|opioid|addiction|alcohol|naloxone|buprenorphine/i, "Affects addiction treatment, coverage and funding."],
  ["Crisis and suicide prevention", /suicid|988|crisis/i, "Affects crisis services and how you connect patients to them."],
  ["Workforce and training", /workforce|training|loan|scholarship|supervis/i, "Could fund training, loan repayment or supervision for mental health professionals."],
  ["Youth and families", /child|youth|adolescen|school|family|marriage|parent/i, "Affects care for children, teens, couples and families."],
  ["Mental health access", /mental health|behavioral health/i, "Could change access to mental health care, or the programs and coverage that pay for it."],
  ["Veterans", /veteran/i, "Affects mental health care for veterans and community providers who serve them."],
  ["Funding and grants", /grant|funding|appropriat|samhsa/i, "Could create or change funding for mental health programs."],
];
const LICENSES = [["LMFT", /marriage and family/i], ["LPC / LMHC", /mental health counselor|professional counselor|counselor/i], ["LCSW", /social work/i], ["Psychologist", /psycholog/i], ["Addiction counselor", /addiction counsel|substance use counsel|peer recovery/i]];

const get = async (url, headers = {}) => {
  for (let i = 0; i < 3; i++) {
    const r = await fetch(url, { headers: { accept: "application/json", ...headers } });
    if (r.ok) return r.json();
    if (r.status === 429 || r.status >= 500) { await new Promise((s) => setTimeout(s, 2000 * (i + 1))); continue; }
    throw new Error(`${r.status} ${url.replace(/api_key=[^&]+/, "api_key=…")}`);
  }
  throw new Error("gave up " + url.replace(/api_key=[^&]+/, "api_key=…"));
};
const clean = (s = "") => s.replace(/\s+/g, " ").trim();
function classify(text) {
  const cats = CATS.filter(([, re]) => re.test(text)).map(([n]) => n);
  const lic = LICENSES.filter(([, re]) => re.test(text)).map(([n]) => n);
  return { categories: cats.length ? cats : ["Other mental health policy"], licenses: lic };
}
function impact(item) {
  const big = ["Telehealth", "Payment rates", "Parity", "Prior authorization", "Privacy and records"].some((c) => item.categories.includes(c));
  const final = item.kind === "Final rule" || /became public law|signed by president|presented to president|passed (house|senate)|passed the (house|senate)|enacted/i.test(item.status || "");
  if (big && final) return "high";
  if (big || final || item.kind === "Proposed rule") return "medium";
  return "low";
}

// ---------- Federal Register: rules and proposed rules from health agencies
async function federalRegister() {
  const terms = ["mental health", "behavioral health", "psychotherapy", "telehealth", "substance use disorder", "parity", "physician fee schedule", "suicide prevention", "Part 2 confidentiality"];
  const seen = new Map();
  for (const term of terms) {
    const q = new URLSearchParams({ "conditions[term]": term, "conditions[publication_date][gte]": SINCE, per_page: "100", order: "newest" });
    ["RULE", "PRORULE"].forEach((t) => q.append("conditions[type][]", t));
    ["health-and-human-services-department", "centers-for-medicare-medicaid-services", "substance-abuse-and-mental-health-services-administration", "employee-benefits-security-administration", "veterans-affairs-department", "drug-enforcement-administration", "internal-revenue-service"].forEach((a) => q.append("conditions[agencies][]", a));
    ["title", "publication_date", "agencies", "html_url", "abstract", "type", "document_number", "action", "effective_on", "comments_close_on"].forEach((f) => q.append("fields[]", f));
    const j = await get("https://www.federalregister.gov/api/v1/documents.json?" + q);
    for (const d of j.results || []) {
      const text = `${d.title} ${d.abstract || ""}`;
      if (!RELEVANT.test(text) || NOT.test(text) || seen.has(d.document_number)) continue;
      const c = classify(text);
      const kind = d.type === "Rule" ? "Final rule" : "Proposed rule";
      seen.set(d.document_number, { id: "fr-" + d.document_number, source: "Federal Register", jurisdiction: "US", kind, title: clean(d.title),
        summary: clean(d.abstract || "").slice(0, 600), agency: (d.agencies || []).map((a) => a.name).filter(Boolean).slice(-1)[0] || "",
        date: d.publication_date, status: [d.action, d.effective_on ? `Effective ${d.effective_on}` : "", d.comments_close_on ? `Comments close ${d.comments_close_on}` : ""].filter(Boolean).join(" · "),
        url: d.html_url, ...c });
    }
  }
  return [...seen.values()];
}

// ---------- Congress.gov: recently active bills, filtered by title
async function congress() {
  const out = [], pages = process.env.CONGRESS_API_KEY ? 6 : 2; // the public DEMO_KEY allows only a few calls an hour
  for (const type of ["hr", "s"]) {
    for (let offset = 0; offset < pages * 250; offset += 250) {
      let j; try { j = await get(`https://api.congress.gov/v3/bill/${CONGRESS}/${type}?format=json&limit=250&offset=${offset}&sort=updateDate+desc&api_key=${CONGRESS_KEY}`); } catch (e) { console.error("Congress.gov stopped early:", e.message); if (out.length) return out; throw e; }
      for (const b of j.bills || []) {
        if (!RELEVANT.test(b.title) || NOT.test(b.title)) continue;
        const chamber = type === "hr" ? "house-bill" : "senate-bill";
        const c = classify(b.title);
        out.push({ id: `us-${CONGRESS}-${type}${b.number}`, source: "Congress.gov", jurisdiction: "US", kind: "Bill", number: `${type === "hr" ? "H.R." : "S."} ${b.number}`,
          title: clean(b.title), summary: "", agency: "U.S. Congress", date: b.latestAction?.actionDate || b.updateDate?.slice(0, 10),
          status: clean(b.latestAction?.text || ""), url: `https://www.congress.gov/bill/${CONGRESS}th-congress/${chamber}/${b.number}`, ...c });
      }
      if (!j.bills || j.bills.length < 250) break;
    }
  }
  return out;
}

// ---------- Open States: state bills (only if a key is set)
async function openStates() {
  if (!OS_KEY) return [];
  const out = [], states = (process.env.PT_STATES || "nj,ny").split(",");
  for (const st of states) for (const q of ["mental health", "telehealth", "behavioral health", "counselor", "marriage and family", "substance use"]) {
    const j = await get(`https://v3.openstates.org/bills?jurisdiction=${st}&q=${encodeURIComponent(q)}&sort=updated_desc&per_page=20&updated_since=${SINCE}`, { "X-API-KEY": OS_KEY });
    for (const b of j.results || []) {
      if (out.some((x) => x.id === b.id) || !RELEVANT.test(b.title)) continue;
      out.push({ id: b.id, source: "Open States", jurisdiction: st.toUpperCase(), kind: "Bill", number: b.identifier, title: clean(b.title), summary: "",
        agency: `${st.toUpperCase()} Legislature`, date: (b.latest_action_date || b.updated_at || "").slice(0, 10), status: clean(b.latest_action_description || ""),
        url: b.openstates_url, ...classify(b.title) });
    }
  }
  return out;
}

const run = async (name, fn) => { try { const r = await fn(); console.log(`${name}: ${r.length}`); return r; } catch (e) { console.error(`${name} failed: ${e.message}`); return null; } };
const prev = existsSync(OUT) ? JSON.parse(readFileSync(OUT, "utf8")) : { items: [] };
const keepOld = (src, got) => got ?? prev.items.filter((i) => i.source === src); // if a source fails, keep its last good data
const items = [...keepOld("Federal Register", await run("Federal Register", federalRegister)), ...keepOld("Congress.gov", await run("Congress.gov", congress)), ...keepOld("Open States", await run("Open States", openStates))]
  .map((i) => ({ ...i, impact: impact(i), why: CATS.find(([n]) => n === i.categories[0])?.[2] || "May affect mental health care or the people you serve." }))
  .sort((a, b) => (b.date || "").localeCompare(a.date || ""));
mkdirSync(new URL("../data/", import.meta.url), { recursive: true });
writeFileSync(OUT, JSON.stringify({ updated: new Date().toISOString(), since: SINCE, sources: ["Federal Register", "Congress.gov", ...(OS_KEY ? ["Open States"] : [])], count: items.length, items }, null, 1));
console.log("wrote", items.length, "items");
