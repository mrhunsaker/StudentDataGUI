function renderMermaidDiagrams() {
  if (!window.mermaid) return;
  window.mermaid.initialize({
    startOnLoad: false,
    securityLevel: "strict",
    theme: "neutral",
    flowchart: { htmlLabels: false },
  });
  window.mermaid.run({ querySelector: ".mermaid" });
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", renderMermaidDiagrams, { once: true });
} else {
  renderMermaidDiagrams();
}
