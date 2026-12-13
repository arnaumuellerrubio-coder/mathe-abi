/*
 * Zeichnungen, die im Browser entstehen (keine Bilder):
 *   ```baum             Baumdiagramm
 *   ```vierfeldertafel  Vierfeldertafel
 * Syntax: siehe ANLEITUNG.md.
 */
(function (global) {
  'use strict';

  const MB = global.MatheBuch;
  const I = MB.inhalt;

  // ------------------------------------------------------ Baumdiagramm

  /** „$A$: 0,3“ → ['$A$', '0,3'] – der erste Doppelpunkt außerhalb von $…$ trennt. */
  function trenneBeschriftung(zeile) {
    let inFormel = false;
    for (let i = 0; i < zeile.length; i++) {
      const c = zeile[i];
      if (c === '$' && zeile[i - 1] !== '\\') inFormel = !inFormel;
      else if (c === ':' && !inFormel) return [zeile.slice(0, i).trim(), zeile.slice(i + 1).trim()];
    }
    return [zeile.trim(), ''];
  }

  /** Zahlwert einer Beschriftung (0,95 · 95 % · 1/3 · $\frac{1}{3}$) oder null. */
  function leseWert(s) {
    let t = String(s).trim().replace(/^\$\s*/, '').replace(/\s*\$$/, '').trim();
    let m;
    if ((m = t.match(/^\\[dt]?frac\{(\d+)\}\{(\d+)\}$/))) return m[1] / m[2];
    if ((m = t.match(/^(\d+)\s*\/\s*(\d+)$/))) return m[1] / m[2];
    t = t.replace('{,}', ',');
    if ((m = t.match(/^(\d+(?:[.,]\d+)?)\s*(\\?%)?$/))) {
      const x = parseFloat(m[1].replace(',', '.'));
      return m[2] ? x / 100 : x;
    }
    return null;
  }

  function formatiere(x) {
    return x.toFixed(4).replace(/0+$/, '').replace(/\.$/, '').replace('.', '{,}');
  }

  function baum(quelle) {
    const wurzel = { kinder: [], tiefe: 0, label: '', wert: '' };
    const stapel = [{ einr: -1, knoten: wurzel }];
    let pfade = false;

    for (const roh of quelle.split('\n')) {
      if (!roh.trim()) continue;
      if (roh.trim().toLowerCase() === '@pfade') { pfade = true; continue; }
      const einr = roh.match(/^[ \t]*/)[0].replace(/\t/g, '  ').length;
      const [label, wert] = trenneBeschriftung(roh.trim());
      while (stapel.length > 1 && stapel[stapel.length - 1].einr >= einr) stapel.pop();
      const eltern = stapel[stapel.length - 1].knoten;
      const k = { label, wert, kinder: [], tiefe: eltern.tiefe + 1, eltern };
      eltern.kinder.push(k);
      stapel.push({ einr, knoten: k });
    }
    if (!wurzel.kinder.length) throw new Error('Der Baum ist leer.');

    const blaetter = [];
    let maxTiefe = 0;
    (function sammle(k) {
      if (k !== wurzel && !k.kinder.length) blaetter.push(k);
      maxTiefe = Math.max(maxTiefe, k.tiefe);
      k.kinder.forEach(sammle);
    })(wurzel);

    const ZEILE = 58;
    const SPALTE = 180;
    const RAND = 22;
    const KNOTEN = 28; // halbe Breite einer Knotenbeschriftung
    const ERGEBNIS = pfade ? 96 : 0;

    blaetter.forEach((b, i) => { b.y = RAND + ZEILE / 2 + i * ZEILE; });
    (function setzeY(k) {
      if (!k.kinder.length) return;
      k.kinder.forEach(setzeY);
      k.y = (k.kinder[0].y + k.kinder[k.kinder.length - 1].y) / 2;
    })(wurzel);
    (function setzeX(k) {
      k.x = RAND + k.tiefe * SPALTE;
      k.kinder.forEach(setzeX);
    })(wurzel);

    const W = RAND + maxTiefe * SPALTE + KNOTEN + ERGEBNIS + RAND;
    const H = blaetter.length * ZEILE + 2 * RAND;
    const pos = (x, y) => `left:${((x / W) * 100).toFixed(3)}%;top:${((y / H) * 100).toFixed(3)}%`;

    const linien = [];
    const texte = [];
    (function zeichne(k) {
      for (const c of k.kinder) {
        const x1 = k === wurzel ? k.x + 4 : k.x + KNOTEN;
        const x2 = c.x - KNOTEN;
        linien.push(`<line x1="${x1}" y1="${k.y}" x2="${x2}" y2="${c.y}"/>`);
        // Beschriftung über dem Ast, wenn er nach oben geht, sonst darunter
        const lage = c.y > k.y ? 'unten' : 'oben';
        if (c.wert) texte.push(`<span class="baum-text baum-kante baum-kante-${lage}" style="${pos((x1 + x2) / 2, (k.y + c.y) / 2)}">${I.inline(c.wert)}</span>`);
        texte.push(`<span class="baum-text baum-knoten" style="${pos(c.x, c.y)}">${I.inline(c.label)}</span>`);
        zeichne(c);
      }
    })(wurzel);

    if (pfade) {
      for (const b of blaetter) {
        let p = 1;
        for (let k = b; k !== wurzel && p !== null; k = k.eltern) {
          const w = leseWert(k.wert);
          p = w === null ? null : p * w;
        }
        if (p !== null) {
          texte.push(`<span class="baum-text baum-pfad" style="${pos(b.x + KNOTEN + 12, b.y)}">${I.tex('\\rightarrow\\ ' + formatiere(p), false)}</span>`);
        }
      }
    }

    return `<div class="zeichnung"><div class="baum" role="img" aria-label="Baumdiagramm"
      style="width:${W}px;aspect-ratio:${W}/${H};min-width:${Math.round(W * 0.52)}px">
      <svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true">
        ${linien.join('')}<circle cx="${wurzel.x}" cy="${wurzel.y}" r="3.5"/>
      </svg>${texte.join('')}</div></div>`;
  }

  // -------------------------------------------------- Vierfeldertafel

  function vierfeldertafel(quelle) {
    const zeilen = quelle.split('\n')
      .map((z) => z.trim())
      .filter((z) => z && !/^\|?[\s:|-]+\|?$/.test(z)); // Trennlinien wie |---|---| erlaubt
    if (zeilen.length < 2) throw new Error('Die Tafel braucht mindestens eine Kopfzeile und eine Datenzeile.');
    // Führendes | bedeutet: erste Zelle (Ecke) ist leer.
    const zellen = zeilen.map((z) => z.replace(/\|$/, '').split('|').map((s) => s.trim()));
    const istSumme = (s) => /^(summe|gesamt|σ|\$\\sum\$)$/i.test(s || '');
    const summenSpalte = istSumme(zellen[0][zellen[0].length - 1]);
    const summenZeile = istSumme(zellen[zellen.length - 1][0]);

    const zelle = (inhalt, r, c) => {
      const klassen = [];
      if ((summenSpalte && c === zellen[0].length - 1) || (summenZeile && r === zellen.length - 1)) klassen.push('vft-summe');
      if (inhalt === '' || inhalt === '?') {
        klassen.push('vft-luecke');
        return `<td class="${klassen.join(' ')}"><span class="sr">gesucht</span>${inhalt === '?' ? '?' : ''}</td>`;
      }
      return `<td class="${klassen.join(' ')}">${I.inline(inhalt)}</td>`;
    };

    let html = '<div class="zeichnung"><table class="vft"><thead><tr>';
    zellen[0].forEach((k, c) => {
      html += c === 0
        ? `<th class="vft-ecke">${I.inline(k)}</th>`
        : `<th scope="col"${summenSpalte && c === zellen[0].length - 1 ? ' class="vft-summe"' : ''}>${I.inline(k)}</th>`;
    });
    html += '</tr></thead><tbody>';
    for (let r = 1; r < zellen.length; r++) {
      const z = zellen[r];
      html += `<tr><th scope="row"${summenZeile && r === zellen.length - 1 ? ' class="vft-summe"' : ''}>${I.inline(z[0])}</th>`;
      for (let c = 1; c < zellen[0].length; c++) html += zelle(z[c] ?? '', r, c);
      html += '</tr>';
    }
    return html + '</tbody></table></div>';
  }

  MB.registriereZeichner('baum', baum);
  MB.registriereZeichner('vierfeldertafel', vierfeldertafel);
  MB.zeichnen = { leseWert };
})(window);
