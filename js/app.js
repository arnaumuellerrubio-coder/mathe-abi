/*
 * Oberfläche des Mathe-Buchs: Startseite, Themenseiten, Suche, Fortschritt.
 * Kennt keine einzelnen Themen – alles kommt aus inhalte/index.json und
 * den Markdown-Dateien. Neue Themen brauchen hier keine Änderung.
 */
(function () {
  'use strict';

  const MB = window.MatheBuch;
  const I = MB.inhalt;
  const esc = I.escapeHtml;
  const $ = (sel, el = document) => el.querySelector(sel);

  const STUFEN = { basis: 'Basis', mittel: 'Mittel', abi: 'Abi-Niveau' };
  const daten = { titel: 'Mathe-Abi', untertitel: '', bereiche: [], bloecke: new Map(), fehler: [] };
  let suchindex = [];
  let aktuelleSeite = null;

  // ------------------------------------------------------------ Fortschritt
  // Nur lokal im Browser. Schlüssel: "<block>/<aufgabe>".

  const SPEICHER = 'mathebuch.erledigt.v1';
  let fortschritt = {};
  try { fortschritt = JSON.parse(localStorage.getItem(SPEICHER) || '{}') || {}; } catch (e) { fortschritt = {}; }

  const schluessel = (blockId, aufgabeId) => `${blockId}/${aufgabeId}`;
  const istErledigt = (blockId, aufgabeId) => fortschritt[schluessel(blockId, aufgabeId)] === true;
  const anzahlErledigt = (block) => block.aufgaben.filter((a) => istErledigt(block.id, a.id)).length;

  function setzeErledigt(blockId, aufgabeId, wert) {
    if (wert) fortschritt[schluessel(blockId, aufgabeId)] = true;
    else delete fortschritt[schluessel(blockId, aufgabeId)];
    try { localStorage.setItem(SPEICHER, JSON.stringify(fortschritt)); } catch (e) { /* z. B. privater Modus */ }
  }

  // ------------------------------------------------------------------ Laden

  async function holeText(pfad) {
    const antwort = await fetch(pfad, { cache: 'no-cache' });
    if (!antwort.ok) throw new Error(`HTTP ${antwort.status}`);
    return antwort.text();
  }

  async function ladeInhalte() {
    let index;
    try {
      index = JSON.parse(await holeText('inhalte/index.json'));
    } catch (e) {
      daten.fehler.push(location.protocol === 'file:'
        ? 'Die Inhalte lassen sich nicht direkt aus der Datei laden. Starte im Projektordner <code>python3 -m http.server</code> und öffne <code>http://localhost:8000</code>.'
        : `inhalte/index.json konnte nicht gelesen werden: ${esc(e.message)}`);
      return;
    }
    daten.titel = index.titel || daten.titel;
    daten.untertitel = index.untertitel || '';
    daten.bereiche = (index.bereiche || []).map((b) => ({
      id: b.id, titel: b.titel, beschreibung: b.beschreibung || '', pfade: b.bloecke || [], bloecke: [],
    }));

    await Promise.all(daten.bereiche.map(async (bereich) => {
      const geladen = await Promise.all(bereich.pfade.map(async (pfad) => {
        const id = pfad.split('/').pop().replace(/\.md$/i, '');
        try {
          const block = I.zerlegeBlock(await holeText('inhalte/' + pfad), id);
          block.pfad = pfad;
          block.bereich = bereich;
          return block;
        } catch (e) {
          daten.fehler.push(`inhalte/${esc(pfad)}: ${esc(e.message)}`);
          return null;
        }
      }));
      bereich.bloecke = geladen.filter(Boolean);
    }));

    for (const bereich of daten.bereiche) {
      for (const block of bereich.bloecke) {
        if (daten.bloecke.has(block.id)) daten.fehler.push(`Der Dateiname „${esc(block.id)}.md“ kommt doppelt vor – Dateinamen müssen eindeutig sein.`);
        daten.bloecke.set(block.id, block);
      }
    }
  }

  // ------------------------------------------------------------------ Suche

  const normiere = (s) => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss');

  function baueSuchindex() {
    suchindex = [];
    for (const block of daten.bloecke.values()) {
      const roh = [block.untertitel, ...block.abschnitte.map((a) => (a.titel || '') + ' ' + I.klartext(a.md))].join(' ');
      suchindex.push({
        art: 'Thema', titel: block.titel, ort: block.bereich.titel, link: `#/thema/${block.id}`,
        titelNorm: normiere(block.titel + ' ' + block.stichworte), text: normiere(roh + ' ' + block.stichworte), roh,
      });
      for (const a of block.aufgaben) {
        const roh2 = I.klartext(a.text);
        suchindex.push({
          art: 'Aufgabe', titel: `Aufgabe ${a.nr}: ${I.klartext(a.titel)}`, ort: block.titel, link: `#/thema/${block.id}/${a.id}`,
          titelNorm: normiere(a.titel), text: normiere(a.titel + ' ' + roh2), roh: roh2, stufe: a.stufe,
        });
      }
    }
    if (MB.trainer) {
      for (const t of MB.trainer.themen()) {
        suchindex.push({
          art: 'Zufallstrainer', titel: t.thema.titel, ort: t.modul.titel, link: t.link,
          titelNorm: normiere(t.thema.titel), text: normiere(t.thema.titel + ' ' + t.thema.beschreibung), roh: t.thema.beschreibung,
        });
      }
    }
  }

  function suche(anfrage) {
    const woerter = normiere(anfrage).split(/\s+/).filter(Boolean);
    if (!woerter.length) return [];
    return suchindex
      .filter((e) => woerter.every((w) => e.text.includes(w) || e.titelNorm.includes(w)))
      .map((e) => ({ e, punkte: woerter.filter((w) => e.titelNorm.includes(w)).length * 10 + (e.art === 'Thema' ? 1 : 0) }))
      .sort((a, b) => b.punkte - a.punkte)
      .map((x) => x.e);
  }

  function markiere(text, woerter) {
    let html = esc(text);
    for (const w of woerter) {
      if (w.length < 2) continue;
      const re = new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
      html = html.replace(re, '<mark>$1</mark>');
    }
    return html;
  }

  function ausschnitt(roh, woerter) {
    const klein = roh.toLowerCase();
    let pos = -1;
    for (const w of woerter) { pos = klein.indexOf(w); if (pos >= 0) break; }
    if (pos < 0) return roh.length > 160 ? roh.slice(0, 160) + ' …' : roh;
    const start = Math.max(0, pos - 60);
    return (start > 0 ? '… ' : '') + roh.slice(start, start + 170) + (start + 170 < roh.length ? ' …' : '');
  }

  // ------------------------------------------------------------------ Start

  async function start() {
    $('#menu-knopf').addEventListener('click', () => setzeMenu(!document.body.classList.contains('menu-offen')));

    const feld = $('#suchfeld');
    feld.addEventListener('input', () => {
      const q = feld.value.trim();
      const ziel = q ? '#/suche/' + encodeURIComponent(q) : '#/';
      if (location.hash.startsWith('#/suche/')) location.replace(ziel);
      else location.hash = ziel;
    });
    feld.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') { feld.value = ''; feld.blur(); location.hash = '#/'; }
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === '/' && !/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName)) { e.preventDefault(); feld.focus(); }
    });

    await Promise.all([
      ladeInhalte(),
      MB.trainer ? MB.trainer.lade().catch((e) => daten.fehler.push('Zufallstrainer: ' + e.message)) : null,
    ]);
    baueSuchindex();
    window.addEventListener('hashchange', route);
    route();
  }

  // ----------------------------------------------------------------- Routen

  function route() {
    const teile = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean).map((s) => {
      try { return decodeURIComponent(s); } catch (e) { return s; }
    });
    const [art, ...rest] = teile;
    baueNavigation(art === 'thema' ? rest[0] : null);
    setzeMenu(false);

    if (art !== 'suche' && document.activeElement !== $('#suchfeld')) $('#suchfeld').value = '';

    if (art === 'thema') return zeigeBlock(rest[0], rest[1]);
    if (art === 'suche') return zeigeSuche(rest.join('/'));
    if (art === 'trainer' && MB.trainer) {
      aktuelleSeite = null;
      MB.trainer.zeige($('#inhalt'), rest);
      window.scrollTo(0, 0);
      return;
    }
    zeigeStart();
  }

  function setzeMenu(offen) {
    document.body.classList.toggle('menu-offen', offen);
    $('#menu-knopf').setAttribute('aria-expanded', String(offen));
  }

  // ------------------------------------------------------------- Navigation

  function baueNavigation(aktiverBlock) {
    const nav = $('#navigation');
    let html = `<a class="nav-start${!location.hash || location.hash === '#/' ? ' aktiv' : ''}" href="#/">Startseite</a>`;
    for (const bereich of daten.bereiche) {
      html += `<h2 class="nav-bereich">${esc(bereich.titel)}</h2><ul>`;
      if (!bereich.bloecke.length) html += '<li class="nav-leer">noch keine Themen</li>';
      for (const b of bereich.bloecke) {
        const aktiv = b.id === aktiverBlock;
        html += `<li><a href="#/thema/${encodeURIComponent(b.id)}"${aktiv ? ' class="aktiv" aria-current="page"' : ''}>
          <span>${esc(b.titel)}</span><span class="nav-zahl" data-fortschritt="${esc(b.id)}">${anzahlErledigt(b)}/${b.aufgaben.length}</span></a></li>`;
      }
      html += '</ul>';
    }
    if (MB.trainer && MB.trainer.themen().length) {
      html += '<h2 class="nav-bereich">Zufallstrainer</h2><ul>';
      for (const t of MB.trainer.themen()) {
        html += `<li><a href="${t.link}"${location.hash === t.link ? ' class="aktiv" aria-current="page"' : ''}>${esc(t.thema.titel)}</a></li>`;
      }
      html += '</ul>';
    }
    nav.innerHTML = html;
  }

  function fehlerBox() {
    return daten.fehler.length ? `<div class="fehler" role="alert">${daten.fehler.join('<br>')}</div>` : '';
  }

  function fortschrittsBalken(block) {
    const n = block.aufgaben.length;
    const k = anzahlErledigt(block);
    return `<div class="fortschritt" data-fortschritt-balken="${esc(block.id)}">
      <div class="fortschritt-leiste"><span style="width:${n ? (k / n) * 100 : 0}%"></span></div>
      <span class="fortschritt-text">${k} von ${n} Aufgaben erledigt</span></div>`;
  }

  function aktualisiereFortschritt(block) {
    for (const el of document.querySelectorAll(`[data-fortschritt="${CSS.escape(block.id)}"]`)) {
      el.textContent = `${anzahlErledigt(block)}/${block.aufgaben.length}`;
    }
    for (const el of document.querySelectorAll(`[data-fortschritt-balken="${CSS.escape(block.id)}"]`)) {
      el.outerHTML = fortschrittsBalken(block);
    }
  }

  // ------------------------------------------------------------- Startseite

  function zeigeStart() {
    aktuelleSeite = 'start';
    document.title = daten.titel;
    let html = `${fehlerBox()}
      <header class="start-kopf">
        <h1>${esc(daten.titel)}</h1>
        <p class="beschreibung">${esc(daten.untertitel)}</p>
      </header>`;

    for (const bereich of daten.bereiche) {
      html += `<section class="bereich"><h2>${esc(bereich.titel)}</h2>`;
      if (bereich.beschreibung) html += `<p class="bereich-text">${esc(bereich.beschreibung)}</p>`;
      if (!bereich.bloecke.length) {
        html += '<p class="leer">Hier kommen bald Themen dazu.</p>';
      } else {
        html += '<div class="block-gitter">';
        for (const b of bereich.bloecke) {
          html += `<a class="block-karte" href="#/thema/${encodeURIComponent(b.id)}">
            <strong>${esc(b.titel)}</strong>
            <span class="block-unter">${esc(b.untertitel)}</span>
            ${fortschrittsBalken(b)}
          </a>`;
        }
        html += '</div>';
      }
      html += '</section>';
    }

    if (MB.trainer && MB.trainer.themen().length) {
      html += `<section class="bereich"><h2>Zufallstrainer</h2>
        <p class="bereich-text">Rechenaufgaben, die bei jedem Klick neu erzeugt werden – zum Üben von Routinen.</p>
        <div class="block-gitter klein">`;
      for (const t of MB.trainer.themen()) {
        html += `<a class="block-karte" href="${t.link}"><strong>${esc(t.thema.titel)}</strong><span class="block-unter">${esc(t.modul.titel)}</span></a>`;
      }
      html += '</div></section>';
    }

    $('#inhalt').innerHTML = html;
    window.scrollTo(0, 0);
  }

  // ------------------------------------------------------------ Themenseite

  function zeigeBlock(blockId, anker) {
    const block = daten.bloecke.get(blockId);
    if (!block) {
      aktuelleSeite = null;
      $('#inhalt').innerHTML = `${fehlerBox()}<p class="hinweis">Dieses Thema gibt es nicht. <a href="#/">Zur Startseite</a></p>`;
      return;
    }
    const seite = 'thema:' + block.id;
    if (aktuelleSeite !== seite) {
      renderBlock(block);
      aktuelleSeite = seite;
      if (!anker) window.scrollTo(0, 0);
    }
    if (anker) {
      const ziel = document.getElementById('aufgabe-' + anker) || document.getElementById('abschnitt-' + anker);
      if (ziel) requestAnimationFrame(() => ziel.scrollIntoView({ block: 'start', behavior: 'smooth' }));
    }
  }

  function renderBlock(block) {
    document.title = `${block.titel} – ${daten.titel}`;
    const main = $('#inhalt');
    const link = (anker) => `#/thema/${encodeURIComponent(block.id)}/${encodeURIComponent(anker)}`;

    const toc = [
      ...block.abschnitte.filter((a) => a.titel).map((a) => `<a href="${link(a.id)}">${esc(a.titel)}</a>`),
      block.aufgaben.length ? `<a href="${link('aufgaben')}">Aufgaben</a>` : '',
    ].join('');

    let html = `${fehlerBox()}
      <header class="seitenkopf">
        <p class="brotkrumen"><a href="#/">Start</a> › ${esc(block.bereich.titel)}</p>
        <h1>${esc(block.titel)}</h1>
        ${block.untertitel ? `<p class="beschreibung">${esc(block.untertitel)}</p>` : ''}
        <nav class="toc" aria-label="Inhalt dieser Seite">${toc}</nav>
      </header>`;

    if (block.warnungen.length) {
      html += `<details class="warnung" open><summary>Hinweise zur Datei <code>inhalte/${esc(block.pfad)}</code> (${block.warnungen.length})</summary>
        <ul>${block.warnungen.map((w) => `<li>${esc(w)}</li>`).join('')}</ul></details>`;
    }

    for (const a of block.abschnitte) {
      html += `<section class="abschnitt ${a.klassen.map((k) => 'abschnitt-' + esc(k)).join(' ')}" id="abschnitt-${esc(a.id)}">
        ${a.titel ? `<h2>${I.inline(a.titel)}</h2>` : ''}
        <div class="md">${I.markdown(a.md)}</div>
      </section>`;
    }

    html += `<section class="abschnitt abschnitt-aufgaben" id="abschnitt-aufgaben">
      <h2>Aufgaben</h2>
      ${fortschrittsBalken(block)}
      ${block.aufgabenEinleitung ? `<div class="md">${I.markdown(block.aufgabenEinleitung)}</div>` : ''}
      <div class="aufgaben-liste"></div>
    </section>`;

    main.innerHTML = html;
    const liste = $('.aufgaben-liste', main);
    for (const a of block.aufgaben) liste.appendChild(baueAufgabe(block, a));
  }

  function baueAufgabe(block, a) {
    const el = document.createElement('article');
    el.className = 'aufgabe' + (istErledigt(block.id, a.id) ? ' ist-erledigt' : '');
    el.id = 'aufgabe-' + a.id;
    el.dataset.aufgabe = schluessel(block.id, a.id);
    el.innerHTML = `
      <header class="aufgabe-kopf">
        <div class="aufgabe-meta">
          <span class="aufgabe-nr">Aufgabe ${a.nr}</span>
          ${a.stufe ? `<span class="badge stufe-${a.stufe}">${STUFEN[a.stufe]}</span>` : ''}
          ${a.unsicher ? '<span class="badge unsicher" title="Diese Lösung ist noch nicht sicher geprüft.">Lösung ungeprüft</span>' : ''}
        </div>
        <h3>${I.inline(a.titel)}</h3>
        <label class="erledigt-schalter"><input type="checkbox"${istErledigt(block.id, a.id) ? ' checked' : ''}> erledigt</label>
      </header>
      <div class="md aufgabe-text">${I.markdown(a.text)}</div>
      <div class="aufdecken"></div>
      <div class="aufgabe-knoepfe">
        <button type="button" class="primaer weiter"></button>
        <button type="button" class="leise alles">Alles aufdecken</button>
        <button type="button" class="leise zuklappen" hidden>Lösungen zuklappen</button>
      </div>
      <div class="aufgabe-erweiterungen"></div>`;

    const stufen = [
      ...a.hinweise.map((md, i) => ({
        art: 'hinweis', md,
        titel: a.hinweise.length > 1 ? `Hinweis ${i + 1}` : 'Hinweis',
        knopf: i === 0 ? 'Hinweis zeigen' : 'Weiteren Hinweis zeigen',
      })),
      ...(a.loesungsweg ? [{ art: 'loesungsweg', titel: 'Lösungsweg', knopf: 'Lösungsweg zeigen', md: a.loesungsweg }] : []),
      ...(a.ergebnis ? [{ art: 'ergebnis', titel: 'Ergebnis', knopf: 'Ergebnis zeigen', md: a.ergebnis }] : []),
    ];
    let gezeigt = 0;
    const bereich = $('.aufdecken', el);
    const weiter = $('.weiter', el);
    const alles = $('.alles', el);
    const zu = $('.zuklappen', el);

    const aktualisiere = () => {
      const fertig = gezeigt >= stufen.length;
      weiter.hidden = fertig;
      alles.hidden = fertig || stufen.length - gezeigt < 2;
      zu.hidden = gezeigt === 0;
      if (!fertig) weiter.textContent = stufen[gezeigt].knopf;
    };
    const zeigeNaechste = () => {
      const s = stufen[gezeigt++];
      const div = document.createElement('section');
      div.className = 'stufe stufe-' + s.art;
      div.innerHTML = `<h4>${s.titel}</h4><div class="md">${I.markdown(s.md)}</div>`;
      bereich.appendChild(div);
      return div;
    };

    weiter.addEventListener('click', () => {
      const div = zeigeNaechste();
      aktualisiere();
      div.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    });
    alles.addEventListener('click', () => {
      while (gezeigt < stufen.length) zeigeNaechste();
      aktualisiere();
    });
    zu.addEventListener('click', () => {
      bereich.innerHTML = '';
      gezeigt = 0;
      aktualisiere();
      el.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    });
    aktualisiere();

    $('.erledigt-schalter input', el).addEventListener('change', (e) => {
      setzeErledigt(block.id, a.id, e.target.checked);
      el.classList.toggle('ist-erledigt', e.target.checked);
      aktualisiereFortschritt(block);
    });

    const slot = $('.aufgabe-erweiterungen', el);
    for (const erw of MB.aufgabenErweiterungen) {
      try {
        const box = document.createElement('div');
        box.className = 'erweiterung erweiterung-' + erw.id;
        slot.appendChild(box);
        erw.erzeuge(box, { blockId: block.id, aufgabeId: a.id, aufgabe: a });
      } catch (e) {
        console.error(`Erweiterung ${erw.id}:`, e);
      }
    }
    return el;
  }

  // ------------------------------------------------------------------ Suche

  function zeigeSuche(anfrage) {
    aktuelleSeite = null;
    const feld = $('#suchfeld');
    if (document.activeElement !== feld) feld.value = anfrage;
    const woerter = anfrage.toLowerCase().split(/\s+/).filter(Boolean);
    const treffer = suche(anfrage);
    document.title = `Suche: ${anfrage} – ${daten.titel}`;

    let html = `<header class="seitenkopf"><h1>Suche</h1>
      <p class="beschreibung">${treffer.length ? `${treffer.length} Treffer` : 'Keine Treffer'} für „${esc(anfrage)}“</p></header>`;
    if (treffer.length) {
      html += '<ul class="suchtreffer">';
      for (const t of treffer) {
        html += `<li><a href="${t.link}">
          <span class="treffer-art">${esc(t.art)} · ${esc(t.ort)}${t.stufe ? ' · ' + STUFEN[t.stufe] : ''}</span>
          <strong>${markiere(t.titel, woerter)}</strong>
          <span class="treffer-text">${markiere(ausschnitt(t.roh, woerter), woerter)}</span>
        </a></li>`;
      }
      html += '</ul>';
    } else {
      html += '<p class="hinweis">Tipp: Probiere ein einzelnes Stichwort wie „Bayes“, „Baum“ oder „Vierfeldertafel“.</p>';
    }
    $('#inhalt').innerHTML = html;
  }

  start();
})();
