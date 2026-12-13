/*
 * Liest Themenblöcke aus Markdown-Dateien (inhalte/…/*.md) und wandelt
 * Markdown mit LaTeX-Formeln in HTML um.
 *
 * Aufbau einer Datei: siehe ANLEITUNG.md.
 */
(function (global) {
  'use strict';

  const MB = (global.MatheBuch = global.MatheBuch || {});

  // ------------------------------------------------------------ Hilfen

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  /** LaTeX mit KaTeX setzen. Ohne KaTeX (offline) bleibt der Quelltext lesbar stehen. */
  function tex(quelle, abgesetzt) {
    if (global.katex) {
      return global.katex.renderToString(quelle, { displayMode: abgesetzt, throwOnError: false, strict: 'ignore' });
    }
    return '<code>' + escapeHtml(abgesetzt ? '$$' + quelle + '$$' : '$' + quelle + '$') + '</code>';
  }

  const ZAHL = /^[-−]?\d+(?:[.,]\d+)?$/;
  const zahlTex = (s) => s.replace('−', '-').replace(/[.,]/, '{,}');

  /**
   * Kurzer Text, z. B. eine Tabellenzelle oder Baumbeschriftung:
   * $…$ wird als Formel gesetzt, nackte Zahlen (0,25 / 95 %) ebenfalls.
   */
  function inline(s) {
    s = String(s ?? '').trim();
    if (ZAHL.test(s)) return tex(zahlTex(s), false);
    const prozent = s.match(/^([-−]?\d+(?:[.,]\d+)?)\s*%$/);
    if (prozent) return tex(zahlTex(prozent[1]) + '\\,\\%', false);
    let out = '';
    let pos = 0;
    const re = /\$([^$]+)\$/g;
    let m;
    while ((m = re.exec(s))) {
      out += escapeHtml(s.slice(pos, m.index)) + tex(m[1], false);
      pos = re.lastIndex;
    }
    return out + escapeHtml(s.slice(pos));
  }

  function slug(s) {
    return String(s).toLowerCase()
      .replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss')
      .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'abschnitt';
  }

  // ------------------------------------------------------ Zeichnungen

  /** Zeichner für ```typ-Blöcke (baum, vierfeldertafel, …), siehe zeichnen.js. */
  const zeichner = {};
  MB.registriereZeichner = (typ, fn) => { zeichner[typ.toLowerCase()] = fn; };

  // -------------------------------------------------- Erweiterungen

  /**
   * Erweiterungen, die unter jeder Aufgabe etwas anhängen (später z. B. eine
   * Schreibfläche für den Apple Pencil). Jede Erweiterung bekommt einen
   * leeren Container und {blockId, aufgabeId, aufgabe}.
   *   MatheBuch.registriereAufgabenErweiterung({ id, erzeuge(container, info) {…} })
   */
  MB.aufgabenErweiterungen = [];
  MB.registriereAufgabenErweiterung = (def) => {
    if (!def || !def.id || typeof def.erzeuge !== 'function') throw new Error('Erweiterung braucht id und erzeuge().');
    MB.aufgabenErweiterungen.push(def);
  };

  // --------------------------------------------------------- Markdown

  /**
   * Markdown → HTML. Reihenfolge: Zeichnungen und Formeln werden zuerst
   * durch Platzhalter ersetzt, damit Markdown sie nicht verändert.
   */
  function markdown(text) {
    if (!text) return '';
    const ablage = [];
    const merke = (html) => '⟦' + (ablage.push(html) - 1) + '⟧';

    // 1. Zeichnungen (```baum, ```vierfeldertafel …)
    text = text.replace(/^```[ \t]*([\w-]+)[^\n]*\n([\s\S]*?)^```[ \t]*$/gm, (ganz, typ, quelle) => {
      const fn = zeichner[typ.toLowerCase()];
      if (!fn) return ganz;
      try {
        return '\n' + merke(fn(quelle)) + '\n';
      } catch (e) {
        return '\n' + merke(`<div class="warnung">Zeichnung „${escapeHtml(typ)}“ fehlerhaft: ${escapeHtml(e.message)}</div>`) + '\n';
      }
    });

    // 2. Code vor der Formelerkennung schützen
    const code = [];
    text = text
      .replace(/^```[\s\S]*?^```[ \t]*$/gm, (g) => '⟪C' + (code.push(g) - 1) + '⟫')
      .replace(/`[^`\n]+`/g, (g) => '⟪C' + (code.push(g) - 1) + '⟫');

    // 3. Formeln
    text = text
      .replace(/\\\$/g, () => merke('$'))
      .replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => merke(tex(t.trim(), true)))
      .replace(/\$([^$\n]+?)\$/g, (_, t) => merke(tex(t, false)));

    text = text.replace(/⟪C(\d+)⟫/g, (_, i) => code[i]);

    // 4. Markdown
    // breaks: Zeilen wie „**a)** …“ direkt untereinander bleiben getrennt
    let html = global.marked ? global.marked.parse(text, { gfm: true, breaks: true }) : '<p>' + escapeHtml(text) + '</p>';

    // 5. Platzhalter zurück
    return html
      .replace(/<p>\s*⟦(\d+)⟧\s*<\/p>/g, (_, i) => ablage[i])
      .replace(/⟦(\d+)⟧/g, (_, i) => ablage[i]);
  }

  /** Reiner Text ohne Formeln/Markdown, für die Suche. */
  function klartext(md) {
    return String(md || '')
      .replace(/<!--[\s\S]*?-->/g, ' ')
      .replace(/^```[\s\S]*?^```/gm, ' ')
      .replace(/\$\$[\s\S]*?\$\$/g, ' ')
      // kurze Formeln als einfachen Text behalten: $P_B(A)$ → P_B(A), $\overline{S}$ → S
      .replace(/\$([^$\n]*)\$/g, (_, t) => t.replace(/\\[a-zA-Z]+/g, ' ').replace(/[{}\\]/g, '').replace(/\s+/g, ' ').trim())
      .replace(/[#*_>`|~[\]]/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  // ---------------------------------------------------- Block zerlegen

  function frontMatter(text) {
    const m = text.match(/^﻿?---[ \t]*\n([\s\S]*?)\n---[ \t]*(?:\n|$)/);
    if (!m) return { meta: {}, rumpf: text };
    const meta = {};
    for (const zeile of m[1].split('\n')) {
      const t = zeile.match(/^\s*([\w-]+)\s*:\s*(.*)$/);
      if (t) meta[t[1].toLowerCase()] = t[2].trim();
    }
    return { meta, rumpf: text.slice(m[0].length) };
  }

  /** „Titel {#id .klasse}“ → {text, id, klassen} */
  function attribute(kopf) {
    const res = { text: kopf.trim(), id: null, klassen: [] };
    const m = kopf.match(/\s*\{([^}]*)\}\s*$/);
    if (!m) return res;
    res.text = kopf.slice(0, m.index).trim();
    for (const teil of m[1].trim().split(/\s+/)) {
      if (teil.startsWith('#')) res.id = teil.slice(1);
      else if (teil.startsWith('.')) res.klassen.push(teil.slice(1).toLowerCase());
    }
    return res;
  }

  /** Zerlegt Text an Überschriften genau der Ebene `ebene`; Code-Blöcke werden übersprungen. */
  function zerlege(text, ebene) {
    const prefix = '#'.repeat(ebene) + ' ';
    const teile = [{ kopf: null, zeilen: [] }];
    let imCode = false;
    for (const zeile of text.split('\n')) {
      if (/^\s*```/.test(zeile)) imCode = !imCode;
      if (!imCode && zeile.startsWith(prefix)) teile.push({ kopf: zeile.slice(prefix.length), zeilen: [] });
      else teile[teile.length - 1].zeilen.push(zeile);
    }
    return teile.map((t) => ({ kopf: t.kopf, text: t.zeilen.join('\n').trim() }));
  }

  const STUFEN = ['basis', 'mittel', 'abi'];

  function zerlegeBlock(quelltext, blockId) {
    const warnungen = [];
    const { meta, rumpf } = frontMatter(quelltext.replace(/\r\n?/g, '\n'));
    if (!meta.titel) warnungen.push('Im Kopf der Datei fehlt „titel:“.');

    const block = {
      id: blockId,
      titel: meta.titel || blockId,
      untertitel: meta.untertitel || '',
      stichworte: meta.stichworte || '',
      meta,
      abschnitte: [],
      aufgabenEinleitung: '',
      aufgaben: [],
      warnungen,
    };

    const teile = zerlege(rumpf, 2);
    if (teile[0].text) block.abschnitte.push({ titel: null, id: 'einleitung', klassen: [], md: teile[0].text });
    let aufgabenGefunden = false;

    for (const teil of teile.slice(1)) {
      const a = attribute(teil.kopf);
      if (/^aufgaben\b/i.test(a.text)) {
        aufgabenGefunden = true;
        leseAufgaben(teil.text, block);
        continue;
      }
      const id = a.id || slug(a.text);
      if (block.abschnitte.some((x) => x.id === id)) warnungen.push(`Abschnitt „${a.text}“: die ID „${id}“ kommt doppelt vor.`);
      block.abschnitte.push({ titel: a.text, id, klassen: a.klassen, md: teil.text });
    }
    if (!aufgabenGefunden) warnungen.push('Es gibt keinen Abschnitt „## Aufgaben“.');
    return block;
  }

  function leseAufgaben(text, block) {
    const w = block.warnungen;
    const teile = zerlege(text, 3);
    block.aufgabenEinleitung = teile[0].text;
    let letzteStufe = -1;

    teile.slice(1).forEach((teil, i) => {
      const nr = i + 1;
      const a = attribute(teil.kopf);
      const unter = zerlege(teil.text, 4);
      const aufgabe = {
        nr,
        id: a.id,
        titel: a.text,
        klassen: a.klassen,
        stufe: a.klassen.find((k) => STUFEN.includes(k)) || null,
        unsicher: a.klassen.includes('unsicher'),
        text: unter[0].text,
        hinweise: [],
        loesungsweg: '',
        ergebnis: '',
      };
      for (const u of unter.slice(1)) {
        const name = u.kopf.trim().toLowerCase();
        if (name.startsWith('hinweis')) aufgabe.hinweise.push(u.text);
        else if (name.startsWith('lösungsweg') || name.startsWith('loesungsweg')) aufgabe.loesungsweg = u.text;
        else if (name.startsWith('ergebnis') || name.startsWith('lösung') || name.startsWith('loesung')) aufgabe.ergebnis = u.text;
        else w.push(`Aufgabe ${nr}: unbekannter Teil „#### ${u.kopf}“ (erlaubt: Hinweis, Lösungsweg, Ergebnis).`);
      }

      if (!aufgabe.id) {
        w.push(`Aufgabe ${nr} („${a.text}“) hat keine ID, z. B. {#mein-name .basis}. Ohne ID geht der Fortschritt beim Umsortieren verloren.`);
        aufgabe.id = 'aufgabe-' + nr;
      }
      if (block.aufgaben.some((x) => x.id === aufgabe.id)) w.push(`Aufgabe ${nr}: die ID „${aufgabe.id}“ kommt doppelt vor.`);
      if (!aufgabe.stufe) w.push(`Aufgabe ${nr}: Schwierigkeit fehlt (.basis, .mittel oder .abi).`);
      else {
        const s = STUFEN.indexOf(aufgabe.stufe);
        if (s < letzteStufe) w.push(`Aufgabe ${nr}: ist leichter als die Aufgabe davor – bitte nach Schwierigkeit sortieren.`);
        letzteStufe = Math.max(letzteStufe, s);
      }
      if (!aufgabe.text) w.push(`Aufgabe ${nr}: der Aufgabentext fehlt.`);
      if (!aufgabe.hinweise.length) w.push(`Aufgabe ${nr}: „#### Hinweis“ fehlt.`);
      if (!aufgabe.loesungsweg) w.push(`Aufgabe ${nr}: „#### Lösungsweg“ fehlt.`);
      if (!aufgabe.ergebnis) w.push(`Aufgabe ${nr}: „#### Ergebnis“ fehlt.`);

      block.aufgaben.push(aufgabe);
    });
  }

  MB.inhalt = { escapeHtml, tex, inline, markdown, klartext, zerlegeBlock, slug };
})(typeof window !== 'undefined' ? window : globalThis);
