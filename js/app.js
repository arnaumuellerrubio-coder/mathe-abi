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
  const daten = {
    titel: 'Mathe-Abi', untertitel: '', bereiche: [], bloecke: new Map(), fehler: [],
    abi: { id: 'abi', titel: 'Abi-Training', beschreibung: '', pfade: [], bloecke: [] },
    abiZuThema: new Map(),
    altklausuren: null,
  };
  const GEBIETE = { analysis: 'Analysis', geometrie: 'Geometrie', 'lineare-algebra': 'Lineare Algebra', stochastik: 'Stochastik' };
  const ZULETZT = 'mathebuch.zuletzt.v1';

  // Kleine Strich-Icons (currentColor)
  const svg = (pfad) => `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${pfad}</svg>`;
  const ICON = {
    start: svg('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>'),
    themen: svg('<path d="M4 5h16M4 12h16M4 19h16"/>'),
    abi: svg('<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M7 10.5V16c0 1.5 2.5 3 5 3s5-1.5 5-3v-5.5"/>'),
    archiv: svg('<rect x="3" y="4" width="18" height="5" rx="1"/><path d="M5 9v10h14V9M10 13h4"/>'),
    trainer: svg('<path d="M16 3h5v5M21 3l-7 7M8 21H3v-5M3 21l7-7"/>'),
    pfeil: svg('<path d="M5 12h14M13 6l6 6-6 6"/>'),
    extern: svg('<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>'),
  };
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

    const abi = index.abitraining || {};
    Object.assign(daten.abi, { titel: abi.titel || 'Abi-Training', beschreibung: abi.beschreibung || '', pfade: abi.aufgaben || [] });

    await Promise.all([...daten.bereiche, daten.abi].map(async (bereich) => {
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

    for (const bereich of [...daten.bereiche, daten.abi]) {
      for (const block of bereich.bloecke) {
        if (daten.bloecke.has(block.id)) daten.fehler.push(`Der Dateiname „${esc(block.id)}.md“ kommt doppelt vor – Dateinamen müssen eindeutig sein.`);
        daten.bloecke.set(block.id, block);
      }
    }

    // Abi-Aufgaben: Kopfangaben lesen und den Themen zuordnen
    for (const b of daten.abi.bloecke) {
      const m = b.meta;
      b.istAbi = true;
      b.themen = (m.themen || '').split(',').map((t) => t.trim()).filter(Boolean);
      b.sachgebiet = (m.sachgebiet || '').toLowerCase();
      b.teil = m.teil || 'B';
      b.hilfsmittel = m.hilfsmittel || '';
      b.be = m.be || '';
      b.zeit = m.zeit || '';
      b.vorlage = m.vorlage || '';
      for (const t of b.themen) {
        if (!daten.bloecke.has(t) || daten.bloecke.get(t).istAbi) { b.warnungen.push(`themen: „${t}“ ist kein Themenblock.`); continue; }
        if (!daten.abiZuThema.has(t)) daten.abiZuThema.set(t, []);
        daten.abiZuThema.get(t).push(b);
      }
      if (!GEBIETE[b.sachgebiet]) b.warnungen.push('sachgebiet: analysis, geometrie, lineare-algebra oder stochastik angeben.');
    }
  }

  async function ladeAltklausuren() {
    if (daten.altklausuren) return daten.altklausuren;
    daten.altklausuren = JSON.parse(await holeText('inhalte/altklausuren.json'));
    return daten.altklausuren;
  }

  const alleThemenBloecke = () => daten.bereiche.flatMap((b) => b.bloecke);
  const summe = (bloecke) => bloecke.reduce((s, b) => [s[0] + anzahlErledigt(b), s[1] + b.aufgaben.length], [0, 0]);

  // ------------------------------------------------------------------ Suche

  const normiere = (s) => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss');

  function baueSuchindex() {
    suchindex = [];
    for (const block of daten.bloecke.values()) {
      const roh = [block.untertitel, ...block.abschnitte.map((a) => (a.titel || '') + ' ' + I.klartext(a.md))].join(' ');
      suchindex.push({
        art: block.bereich === daten.abi ? 'Abi-Aufgabe' : 'Thema', titel: block.titel, ort: block.bereich.titel, link: `#/thema/${block.id}`,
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
    $('#navigation').addEventListener('click', (e) => { if (e.target.closest('a')) setzeMenu(false); });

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
    markiereTabs(art === 'thema' && daten.bloecke.get(rest[0])?.istAbi ? 'abi' : art || 'start');
    setzeMenu(false);

    if (art !== 'suche' && document.activeElement !== $('#suchfeld')) $('#suchfeld').value = '';

    if (art === 'thema') return zeigeBlock(rest[0], rest[1]);
    if (art === 'suche') return zeigeSuche(rest.join('/'));
    if (art === 'abi') return zeigeAbiUebersicht(rest[0]);
    if (art === 'altklausuren') return zeigeAltklausuren(rest[0], rest[1]);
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
    $('#menu-knopf').classList.toggle('offen', offen);
  }

  // ------------------------------------------------------------- Navigation

  function markiereTabs(art) {
    for (const el of document.querySelectorAll('[data-tab]')) {
      const aktiv = el.dataset.tab === art || (el.dataset.tab === 'start' && art === 'thema');
      el.classList.toggle('aktiv', aktiv);
      if (el.tagName === 'A') { if (aktiv) el.setAttribute('aria-current', 'page'); else el.removeAttribute('aria-current'); }
    }
  }

  function baueNavigation(aktiverBlock) {
    const nav = $('#navigation');
    const hash = location.hash || '#/';
    const [ak, an] = summe(daten.abi.bloecke);
    let html = `<div class="nav-haupt">
      <a href="#/"${hash === '#/' ? ' class="aktiv"' : ''}>${ICON.start}<span>Startseite</span></a>
      <a href="#/abi"${hash.startsWith('#/abi') ? ' class="aktiv"' : ''}>${ICON.abi}<span>Abi-Training</span>${an ? `<span class="nav-zahl">${ak}/${an}</span>` : ''}</a>
      <a href="#/altklausuren"${hash.startsWith('#/altklausuren') ? ' class="aktiv"' : ''}>${ICON.archiv}<span>Altklausuren</span></a>
    </div>`;
    for (const bereich of daten.bereiche) {
      const [k, n] = summe(bereich.bloecke);
      html += `<details class="nav-gruppe farbe-${esc(bereich.id)}" open>
        <summary><span class="nav-punkt"></span><span>${esc(bereich.titel)}</span><span class="nav-zahl">${k}/${n}</span></summary><ul>`;
      if (!bereich.bloecke.length) html += '<li class="nav-leer">noch keine Themen</li>';
      for (const b of bereich.bloecke) {
        const aktiv = b.id === aktiverBlock;
        html += `<li><a href="#/thema/${encodeURIComponent(b.id)}"${aktiv ? ' class="aktiv" aria-current="page"' : ''}>
          <span>${esc(b.titel)}</span><span class="nav-zahl" data-fortschritt="${esc(b.id)}">${anzahlErledigt(b)}/${b.aufgaben.length}</span></a></li>`;
      }
      html += '</ul></details>';
    }
    if (MB.trainer && MB.trainer.themen().length) {
      const offen = hash.startsWith('#/trainer');
      html += `<details class="nav-gruppe"${offen ? ' open' : ''}><summary><span class="nav-punkt"></span><span>Zufallstrainer</span></summary><ul>`;
      for (const t of MB.trainer.themen()) {
        html += `<li><a href="${t.link}"${hash === t.link ? ' class="aktiv" aria-current="page"' : ''}>${esc(t.thema.titel)}</a></li>`;
      }
      html += '</ul></details>';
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
    const offen = [...document.querySelectorAll('#navigation details')].map((d) => d.open);
    const scroll = $('#navigation').scrollTop;
    baueNavigation(block.id);
    document.querySelectorAll('#navigation details').forEach((d, i) => { if (i < offen.length) d.open = offen[i]; });
    $('#navigation').scrollTop = scroll;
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
    const [k, n] = summe(alleThemenBloecke());
    const zuletzt = daten.bloecke.get(localStorage.getItem(ZULETZT) || '');
    const erster = alleThemenBloecke()[0];
    const weiter = zuletzt || erster;
    const [ak, an] = summe(daten.abi.bloecke);

    let html = `${fehlerBox()}
      <header class="held">
        <div class="held-text">
          <p class="held-ueber">Mathe-Leistungskurs · Hessen</p>
          <h1>${esc(daten.titel)}</h1>
          <p>${esc(daten.untertitel)}</p>
          ${weiter ? `<a class="knopf hell" href="#/thema/${encodeURIComponent(weiter.id)}">${zuletzt ? 'Weitermachen: ' : 'Loslegen: '}${esc(weiter.titel)} ${ICON.pfeil}</a>` : ''}
        </div>
        <div class="held-ring" style="--anteil:${n ? k / n : 0}" role="img" aria-label="${k} von ${n} Aufgaben erledigt">
          <span><strong>${n ? Math.round((k / n) * 100) : 0} %</strong><small>${k} von ${n}<br>Aufgaben</small></span>
        </div>
      </header>

      <div class="schnell">
        <a class="schnell-karte farbe-abi" href="#/abi">${ICON.abi}<strong>Abi-Training</strong>
          <span>${daten.abi.bloecke.length} ${daten.abi.bloecke.length === 1 ? 'Aufgabe' : 'Aufgaben'} im Abi-Stil mit Lösungen${an ? ` · ${ak}/${an} Teile erledigt` : ''}</span></a>
        <a class="schnell-karte farbe-archiv" href="#/altklausuren">${ICON.archiv}<strong>Altklausuren</strong>
          <span>Original-Abiaufgaben aus dem Länderpool mit Erwartungshorizont</span></a>
      </div>`;

    for (const bereich of daten.bereiche) {
      const [bk, bn] = summe(bereich.bloecke);
      html += `<section class="bereich farbe-${esc(bereich.id)}"><div class="bereich-kopf"><span class="nav-punkt gross"></span>
        <div><h2>${esc(bereich.titel)}</h2>${bereich.beschreibung ? `<p class="bereich-text">${esc(bereich.beschreibung)} · ${bk}/${bn} erledigt</p>` : ''}</div></div>`;
      if (!bereich.bloecke.length) {
        html += '<p class="leer">Hier kommen bald Themen dazu.</p>';
      } else {
        html += '<div class="block-gitter">';
        for (const b of bereich.bloecke) {
          const abiZahl = (daten.abiZuThema.get(b.id) || []).length;
          html += `<a class="block-karte" href="#/thema/${encodeURIComponent(b.id)}">
            <strong>${esc(b.titel)}</strong>
            <span class="block-unter">${esc(b.untertitel)}</span>
            ${abiZahl ? `<span class="block-abi">${ICON.abi} ${abiZahl} Abi-Aufgabe${abiZahl > 1 ? 'n' : ''}</span>` : ''}
            ${fortschrittsBalken(b)}
          </a>`;
        }
        html += '</div>';
      }
      html += '</section>';
    }

    if (MB.trainer && MB.trainer.themen().length) {
      html += `<section class="bereich"><div class="bereich-kopf"><span class="nav-punkt gross"></span><div><h2>Zufallstrainer</h2>
        <p class="bereich-text">Rechenaufgaben, die bei jedem Klick neu erzeugt werden – zum Üben von Routinen.</p></div></div>
        <div class="block-gitter klein">`;
      for (const t of MB.trainer.themen()) {
        html += `<a class="block-karte" href="${t.link}"><strong>${esc(t.thema.titel)}</strong><span class="block-unter">${esc(t.modul.titel)}</span></a>`;
      }
      html += '</div></section>';
    }

    $('#inhalt').innerHTML = html;
    window.scrollTo(0, 0);
  }

  // --------------------------------------------------------- Abi-Training

  function abiKarte(b) {
    const chips = [GEBIETE[b.sachgebiet], b.teil === 'A' ? 'Teil A · ohne Hilfsmittel' : `Teil B${b.hilfsmittel ? ' · ' + b.hilfsmittel : ''}`, b.be ? b.be + ' BE' : '', b.zeit]
      .filter(Boolean).map((c) => `<span class="chip">${esc(c)}</span>`).join('');
    return `<a class="block-karte abi-karte farbe-${esc(b.sachgebiet)}" href="#/thema/${encodeURIComponent(b.id)}">
      <strong>${esc(b.titel)}</strong><span class="block-unter">${esc(b.untertitel)}</span>
      <span class="chips">${chips}</span>${fortschrittsBalken(b)}</a>`;
  }

  function zeigeAbiUebersicht(filter) {
    aktuelleSeite = null;
    document.title = `Abi-Training – ${daten.titel}`;
    const alle = daten.abi.bloecke;
    const gebiete = Object.keys(GEBIETE).filter((g) => alle.some((b) => b.sachgebiet === g));
    const f = GEBIETE[filter] ? filter : '';
    let html = `${fehlerBox()}<header class="seitenkopf">
      <p class="brotkrumen"><a href="#/">Start</a> › Abi-Training</p>
      <h1>Abi-Training</h1>
      <p class="beschreibung">${esc(daten.abi.beschreibung)}</p>
      <nav class="filter" aria-label="Sachgebiet">
        <a href="#/abi"${!f ? ' class="aktiv"' : ''}>Alle</a>
        ${gebiete.map((g) => `<a href="#/abi/${g}"${f === g ? ' class="aktiv"' : ''}>${GEBIETE[g]}</a>`).join('')}
      </nav></header>`;
    for (const g of gebiete) {
      if (f && f !== g) continue;
      html += `<section class="bereich farbe-${g}"><div class="bereich-kopf"><span class="nav-punkt gross"></span><div><h2>${GEBIETE[g]}</h2></div></div>
        <div class="block-gitter">${alle.filter((b) => b.sachgebiet === g).map(abiKarte).join('')}</div></section>`;
    }
    if (!alle.length) html += '<p class="leer">Hier kommen bald Abi-Aufgaben dazu.</p>';
    html += `<p class="hinweis klein">Die Aufgaben sind selbst geschrieben und orientieren sich an Aufbau und Schwierigkeit echter Abiaufgaben aus dem Länderpool.
      Die Originale findest du unter <a href="#/altklausuren">Altklausuren</a>.</p>`;
    $('#inhalt').innerHTML = html;
    window.scrollTo(0, 0);
  }

  /** Nächste passende Abi-Aufgabe zu einem Thema: zuerst eine noch nicht fertige. */
  function naechsteAbiAufgabe(blockId) {
    const liste = daten.abiZuThema.get(blockId) || [];
    return liste.find((b) => anzahlErledigt(b) < b.aufgaben.length) || liste[0] || null;
  }

  // ---------------------------------------------------------- Altklausuren

  const teilText = (e) => e.teil === 'A'
    ? `Teil A · ohne Hilfsmittel · ${e.ag === 1 ? 'leichter (AG1)' : 'schwerer (AG2)'}`
    : `Teil B · ${e.hilfsmittel === 'WTR' ? 'Taschenrechner (WTR)' : 'CAS/MMS'}`;

  async function zeigeAltklausuren(gebiet, teil) {
    const neu = aktuelleSeite !== 'altklausuren';
    aktuelleSeite = 'altklausuren';
    document.title = `Altklausuren – ${daten.titel}`;
    const main = $('#inhalt');
    let d;
    try { d = await ladeAltklausuren(); } catch (e) {
      main.innerHTML = `<div class="fehler">Die Liste der Altklausuren konnte nicht geladen werden: ${esc(e.message)}</div>`;
      return;
    }
    if (!location.hash.startsWith('#/altklausuren')) return;
    const g = GEBIETE[gebiet] ? gebiet : 'alle';
    const t = ['A', 'WTR', 'CAS'].includes(teil) ? teil : 'alle';
    const passt = (e) => (g === 'alle' || e.gebiet === g) && (t === 'alle' || (t === 'A' ? e.teil === 'A' : e.teil === 'B' && e.hilfsmittel === t));
    const liste = d.aufgaben.filter(passt);
    const link = (gg, tt) => `#/altklausuren/${gg}/${tt}`;
    const erledigt = liste.filter((e) => fortschritt['altklausur/' + e.code]).length;

    let html = `<header class="seitenkopf">
      <p class="brotkrumen"><a href="#/">Start</a> › Altklausuren</p>
      <h1>Altklausuren</h1>
      <p class="beschreibung">Original-Abiaufgaben (Leistungskurs) aus dem gemeinsamen Aufgabenpool der Länder, den auch Hessen im Landesabitur nutzt.
        Jede PDF enthält die Aufgabe, den Erwartungshorizont und die Bewertung.</p>
      <nav class="filter" aria-label="Sachgebiet">
        ${['alle', ...Object.keys(GEBIETE)].map((x) => `<a href="${link(x, t)}"${g === x ? ' class="aktiv"' : ''}>${x === 'alle' ? 'Alle' : GEBIETE[x]}</a>`).join('')}
      </nav>
      <nav class="filter klein" aria-label="Prüfungsteil">
        ${[['alle', 'Alle Teile'], ['A', 'Teil A · ohne Hilfsmittel'], ['WTR', 'Teil B · WTR'], ['CAS', 'Teil B · CAS']].map(([x, txt]) => `<a href="${link(g, x)}"${t === x ? ' class="aktiv"' : ''}>${txt}</a>`).join('')}
      </nav>
      <p class="zaehler">${liste.length} Aufgaben · ${erledigt} erledigt</p>
    </header>`;
    if (g === 'lineare-algebra') html += '<p class="warnung">Lineare Algebra mit Matrizen steht nicht im hessischen Erlass. Frag deine Lehrkraft, ob ihr das braucht.</p>';

    const jahre = [...new Set(liste.map((e) => e.jahr))].sort((a, b) => (a === 'Beispiel') - (b === 'Beispiel') || String(b).localeCompare(String(a)));
    for (const j of jahre) {
      html += `<details class="jahr" ${j === jahre[0] ? 'open' : ''}><summary><strong>${j === 'Beispiel' ? 'Beispielaufgaben' : 'Abitur ' + esc(j)}</strong>
        <span class="nav-zahl">${liste.filter((e) => e.jahr === j).length}</span></summary><ul class="klausur-liste">`;
      for (const e of liste.filter((x) => x.jahr === j)) {
        const url = d.pdf.replace('{code}', encodeURIComponent(e.code));
        const ok = fortschritt['altklausur/' + e.code] === true;
        html += `<li class="${ok ? 'ist-erledigt' : ''}">
          <span class="punkt-gebiet farbe-${e.gebiet}"></span>
          <a href="${url}" target="_blank" rel="noopener"><strong>${GEBIETE[e.gebiet]}${e.nr ? ' ' + e.nr : ''}</strong><span>${teilText(e)}</span></a>
          <label class="erledigt-schalter klein"><input type="checkbox" data-code="${esc(e.code)}"${ok ? ' checked' : ''}> erledigt</label>
        </li>`;
      }
      html += '</ul></details>';
    }
    html += `<section class="abschnitt"><h2>Offizielle Unterlagen aus Hessen</h2><ul class="link-liste">
      ${d.hessen.map((x) => `<li><a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.titel)} ${ICON.extern}</a></li>`).join('')}
      <li><a href="${esc(d.quelle)}" target="_blank" rel="noopener">Alle Aufgaben beim IQB ${ICON.extern}</a></li></ul>
      <p class="hinweis klein">Die vollständigen hessischen Abiturklausuren gibt das Land nur an Schulen heraus – frag deine Lehrkraft.
      Die PDFs öffnen sich direkt beim IQB.</p></section>`;
    main.innerHTML = html;
    for (const box of main.querySelectorAll('.klausur-liste input')) {
      box.addEventListener('change', () => {
        const key = 'altklausur/' + box.dataset.code;
        if (box.checked) fortschritt[key] = true; else delete fortschritt[key];
        try { localStorage.setItem(SPEICHER, JSON.stringify(fortschritt)); } catch (e) { /* privat */ }
        box.closest('li').classList.toggle('ist-erledigt', box.checked);
      });
    }
    if (neu) window.scrollTo(0, 0);
  }

  // ------------------------------------------------------------ Themenseite

  function zeigeBlock(blockId, anker) {
    const block = daten.bloecke.get(blockId);
    if (!block) {
      aktuelleSeite = null;
      $('#inhalt').innerHTML = `${fehlerBox()}<p class="hinweis">Dieses Thema gibt es nicht. <a href="#/">Zur Startseite</a></p>`;
      return;
    }
    if (!block.istAbi) { try { localStorage.setItem(ZULETZT, block.id); } catch (e) { /* privat */ } }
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

    let kopfExtra = '';
    if (block.istAbi) {
      const chips = [GEBIETE[block.sachgebiet], block.teil === 'A' ? 'Teil A · ohne Hilfsmittel' : `Teil B${block.hilfsmittel ? ' · ' + block.hilfsmittel : ''}`, block.be ? block.be + ' BE' : '', block.zeit]
        .filter(Boolean).map((c) => `<span class="chip">${esc(c)}</span>`).join('');
      const themen = block.themen.filter((t) => daten.bloecke.has(t))
        .map((t) => `<a class="chip chip-link" href="#/thema/${encodeURIComponent(t)}">${esc(daten.bloecke.get(t).titel)}</a>`).join('');
      kopfExtra = `<div class="chips">${chips}</div>
        ${themen ? `<p class="themen-zeile"><span>Themen zum Wiederholen:</span> ${themen}</p>` : ''}`;
    } else {
      const abi = naechsteAbiAufgabe(block.id);
      const anzahl = (daten.abiZuThema.get(block.id) || []).length;
      const gebiet = block.bereich.id in GEBIETE ? block.bereich.id : '';
      kopfExtra = `<div class="abi-box">
        <div class="abi-box-text">${ICON.abi}<div><strong>Bereit fürs Abi?</strong>
          <span>${abi ? `${anzahl === 1 ? 'Eine Abi-Aufgabe' : anzahl + ' Abi-Aufgaben'} mit diesem Thema – im Stil der Prüfung, mit Lösungen.` : 'Übe mit Original-Abiaufgaben aus dem Länderpool.'}</span></div></div>
        <div class="abi-box-knoepfe">
          ${abi ? `<a class="knopf primaer" href="#/thema/${encodeURIComponent(abi.id)}">Abi-Aufgabe starten ${ICON.pfeil}</a>` : ''}
          <a class="knopf" href="#/altklausuren/${gebiet || 'alle'}/alle">Originale</a>
        </div></div>`;
    }

    let html = `${fehlerBox()}
      <header class="seitenkopf">
        <p class="brotkrumen"><a href="#/">Start</a> › ${block.istAbi ? '<a href="#/abi">Abi-Training</a>' : esc(block.bereich.titel)}</p>
        <h1>${esc(block.titel)}</h1>
        ${block.untertitel ? `<p class="beschreibung">${esc(block.untertitel)}</p>` : ''}
        ${block.istAbi ? kopfExtra : ''}
        <nav class="toc" aria-label="Inhalt dieser Seite">${toc}</nav>
        ${block.istAbi ? '' : kopfExtra}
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

    if (block.istAbi) {
      const weitere = daten.abi.bloecke.filter((b) => b !== block && b.sachgebiet === block.sachgebiet);
      html += `<section class="abschnitt abi-ende">
        ${block.vorlage ? `<p class="hinweis klein">Angelehnt an Aufbau und Anforderungen der Poolaufgabe
          <a href="https://www.iqb.hu-berlin.de/media/exercise_files/Abituraufgaben_Mathematik/${encodeURIComponent(block.vorlage)}_Aufgabe.pdf" target="_blank" rel="noopener">${esc(block.vorlage)} ${ICON.extern}</a>.
          Texte und Zahlen sind neu.</p>` : ''}
        ${weitere.length ? `<h2>Weitere Abi-Aufgaben</h2><div class="block-gitter">${weitere.slice(0, 4).map(abiKarte).join('')}</div>` : ''}
      </section>`;
    }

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
          <span class="aufgabe-nr">${block.istAbi ? 'Teilaufgabe' : 'Aufgabe ' + a.nr}</span>
          ${a.stufe && !block.istAbi ? `<span class="badge stufe-${a.stufe}">${STUFEN[a.stufe]}</span>` : ''}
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
