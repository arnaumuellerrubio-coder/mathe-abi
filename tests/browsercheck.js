// Im Browser (Konsole oder Testwerkzeug) auf http://localhost:8123 ausführen:
// lädt jeden Block, deckt alle Lösungen auf und meldet, was bei der aktuellen Breite übersteht.
(async () => {
  const idx = await (await fetch('inhalte/index.json', { cache: 'reload' })).json();
  const ids = [...idx.bereiche.flatMap((b) => b.bloecke), ...((idx.abitraining || {}).aufgaben || [])]
    .map((f) => f.split('/').pop().replace('.md', ''));
  const bericht = {};
  for (const id of ids) {
    location.hash = '#/thema/' + id;
    await new Promise((r) => setTimeout(r, 1200));
    document.querySelectorAll('.aufgabe button').forEach((b) => { if (/alles/i.test(b.textContent)) b.click(); });
    await new Promise((r) => setTimeout(r, 500));
    const W = document.documentElement.clientWidth;
    bericht[id] = {
      seitlich: document.documentElement.scrollWidth > W,
      scrollendeFormeln: [...document.querySelectorAll('.katex-display')].filter((e) => e.scrollWidth > e.clientWidth + 1).map((e) => e.textContent.slice(0, 50)),
      scrollendeTabellen: [...document.querySelectorAll('main table')].filter((t) => t.scrollWidth > t.clientWidth + 1).length,
      fehler: [...document.querySelectorAll('.zeichnung-fehler, .katex-error, .warnung')].map((e) => e.textContent.slice(0, 120)),
    };
  }
  return bericht;
})();
