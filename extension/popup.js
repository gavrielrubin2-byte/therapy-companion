const s = document.getElementById("s");
chrome.storage.session.get("note", ({ note }) => { s.textContent = note && Date.now() - note.at < 30 * 60e3 ? `Ready: ${note.label}` : "No note waiting."; });
document.getElementById("c").onclick = () => chrome.storage.session.remove("note", () => { s.textContent = "Cleared."; });
