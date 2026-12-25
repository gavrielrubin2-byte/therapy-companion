// Runs only on the Counseling Companion portal page. Passes a note the therapist chose to send
// to the extension. Accepts messages only from this same page, never from other sites or frames.
window.addEventListener("message", (e) => {
  if (e.source !== window || e.origin !== location.origin) return;
  const d = e.data;
  if (!d || d.source !== "counseling-companion" || d.type !== "note") return;
  chrome.runtime.sendMessage({ type: "note", text: d.text, sections: d.sections, label: d.label });
});
