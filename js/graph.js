/*
 * ```graph – Funktionsgraphen als SVG, im Browser gezeichnet.
 *
 *   ```graph
 *   f(x) = x^3 - 6x^2 + 9x + 1
 *   f'(x) = 3x^2 - 12x + 9 | gestrichelt
 *   x: -0,5 .. 4,5
 *   y: -3 .. 7
 *   punkte: H(1|5); T(3|1)
 *   achsen: t, B
 *   ```
 *
 * Die Variable darf auch anders heißen, z. B. B(t) = -10t^3 + 90t^2.
 * Stückweise: v(t) = 2t | [0; 5]  und  v(t) = 10 | [5; 9]  (gleicher Name)
 * flaeche: f, 0 .. 2  bzw.  flaeche: f, g, -1 .. 2  (optional „| vorzeichen“)
 * Terme: + - * / ^, Klammern, Malpunkt darf fehlen (3x, 2(x+1)),
 * e, pi, sqrt, sin, cos, tan, exp, ln, abs. Dezimalkomma oder -punkt.
 */
(function (global) {
  'use strict';

  const MB = global.MatheBuch;

  // ------------------------------------------------------- Term-Parser

  const FUNKTIONEN = { sqrt: Math.sqrt, wurzel: Math.sqrt, sin: Math.sin, cos: Math.cos, tan: Math.tan, exp: Math.exp, ln: Math.log, abs: Math.abs };
  const NAMEN = ['wurzel', 'sqrt', 'sin', 'cos', 'tan', 'exp', 'abs', 'ln', 'pi'];

  function zerlegeTerm(text) {
    const s = text.replace(/[·⋅×]/g, '*').replace(/[−–]/g, '-').replace(/\s+/g, '');
    const tokens = [];
    let i = 0;
    while (i < s.length) {
      const c = s[i];
      if (/[0-9.,]/.test(c)) {
        let j = i;
        while (j < s.length && /[0-9.,]/.test(s[j])) j++;
        const roh = s.slice(i, j).replace(',', '.');
        if (!/^(\d+\.?\d*|\.\d+)$/.test(roh)) throw new Error(`Zahl „${s.slice(i, j)}“ ist ungültig`);
        tokens.push({ art: 'zahl', wert: parseFloat(roh) });
        i = j;
      } else if (/[a-zA-Z]/.test(c)) {
        const name = NAMEN.find((n) => s.startsWith(n, i));
        const wert = name || c;
        tokens.push({ art: 'name', wert });
        i += wert.length;
      } else if ('+-*/^()'.includes(c)) {
        tokens.push({ art: c });
        i++;
      } else {
        throw new Error(`Unbekanntes Zeichen „${c}“`);
      }
    }
    return tokens;
  }

  /** Term → Funktion x ↦ y. Kein eval: eigener kleiner Parser. */
  function uebersetze(text, variable = 'x') {
    const t = zerlegeTerm(text);
    let p = 0;
    const blick = () => t[p];
    const ist = (art) => t[p] && t[p].art === art;

    function ausdruck() {
      let links = term();
      while (ist('+') || ist('-')) {
        const op = t[p++].art;
        const rechts = term();
        const a = links;
        links = op === '+' ? (x) => a(x) + rechts(x) : (x) => a(x) - rechts(x);
      }
      return links;
    }
    function term() {
      let links = unaer();
      for (;;) {
        if (ist('*') || ist('/')) {
          const op = t[p++].art;
          const rechts = unaer();
          const a = links;
          links = op === '*' ? (x) => a(x) * rechts(x) : (x) => a(x) / rechts(x);
        } else if (blick() && (ist('zahl') || ist('name') || ist('('))) {
          const rechts = potenz(); // Malpunkt weggelassen: 3x, 2(x+1)
          const a = links;
          links = (x) => a(x) * rechts(x);
        } else {
          return links;
        }
      }
    }
    function unaer() {
      if (ist('-')) { p++; const u = unaer(); return (x) => -u(x); }
      if (ist('+')) { p++; return unaer(); }
      return potenz();
    }
    function potenz() {
      const basis = primaer();
      if (ist('^')) {
        p++;
        const exp = unaer();
        return (x) => Math.pow(basis(x), exp(x));
      }
      return basis;
    }
    function primaer() {
      const tok = t[p++];
      if (!tok) throw new Error('Der Term endet zu früh');
      if (tok.art === 'zahl') { const w = tok.wert; return () => w; }
      if (tok.art === '(') {
        const e = ausdruck();
        if (!ist(')')) throw new Error('Schließende Klammer fehlt');
        p++;
        return e;
      }
      if (tok.art === 'name') {
        const n = tok.wert;
        if (n === variable) return (x) => x;
        if (n === 'e') return () => Math.E;
        if (n === 'pi') return () => Math.PI;
        if (FUNKTIONEN[n]) {
          const fn = FUNKTIONEN[n];
          const arg = ist('(') ? primaer() : potenz();
          return (x) => fn(arg(x));
        }
        throw new Error(`Unbekannter Name „${n}“ – erlaubt sind ${variable}, e, pi und ${Object.keys(FUNKTIONEN).join(', ')}`);
      }
      throw new Error(`Unerwartetes Zeichen „${tok.art}“`);
    }

    const f = ausdruck();
    if (p < t.length) throw new Error(`Unerwartetes „${t[p].art === 'zahl' || t[p].art === 'name' ? t[p].wert : t[p].art}“`);
    return f;
  }

  // --------------------------------------------------------- Zeichnen

  function zahl(s) {
    const t = String(s).trim().replace(/[−–]/g, '-').replace(',', '.');
    const m = t.match(/^(-?\d+)\s*\/\s*(\d+)$/);
    const w = m ? m[1] / m[2] : Number(t);
    if (!Number.isFinite(w)) throw new Error(`„${s}“ ist keine Zahl`);
    return w;
  }

  const anzeige = (v) => String(Math.round(v * 1e6) / 1e6).replace('.', ',').replace('-', '−');

  function schritt(spanne) {
    const roh = spanne / 7;
    const zehner = Math.pow(10, Math.floor(Math.log10(roh)));
    for (const f of [1, 2, 5, 10]) if (f * zehner >= roh) return f * zehner;
    return 10 * zehner;
  }

  let zaehler = 0;

  function graph(quelle) {
    const kurven = [];
    const punkte = [];
    let xb = [-5, 5];
    let yb = null;
    let achsen = ['x', 'y'];
    const flaechen = [];

    for (const roh of quelle.split('\n')) {
      const z = roh.trim();
      if (!z) continue;
      let m;
      if ((m = z.match(/^x\s*:\s*(.+?)\s*\.\.\s*(.+)$/i))) { xb = [zahl(m[1]), zahl(m[2])]; continue; }
      if ((m = z.match(/^y\s*:\s*(.+?)\s*\.\.\s*(.+)$/i))) { yb = [zahl(m[1]), zahl(m[2])]; continue; }
      if ((m = z.match(/^achsen\s*:\s*([^,]+),\s*(.+)$/i))) { achsen = [m[1].trim(), m[2].trim()]; continue; }
      if ((m = z.match(/^fl(?:ä|ae)che\s*:\s*([^,|]+?)\s*,\s*(?:([^,|]+?)\s*,\s*)?(.+?)\s*\.\.\s*([^|]+?)\s*(?:\|\s*(.*))?$/i))) {
        // flaeche: f, 0 .. 2          (zwischen f und x-Achse)
        // flaeche: f, g, -1 .. 2      (zwischen f und g)
        // flaeche: f, -2 .. 2 | vorzeichen   (über/unter der Achse verschieden gefärbt)
        flaechen.push({ oben: m[1].trim(), unten: m[2] ? m[2].trim() : null, a: zahl(m[3]), b: zahl(m[4]), vorzeichen: /vorzeichen/i.test(m[5] || '') });
        continue;
      }
      if ((m = z.match(/^punkte\s*:\s*(.+)$/i))) {
        for (const teil of m[1].split(';')) {
          if (!teil.trim()) continue;
          const pm = teil.trim().match(/^([^()]*)\(\s*([^|]+?)\s*\|\s*([^)]+?)\s*\)$/);
          if (!pm) throw new Error(`Punkt „${teil.trim()}“ nicht lesbar – Form: H(1|5); T(3|1)`);
          punkte.push({ name: pm[1].trim(), x: zahl(pm[2]), y: zahl(pm[3]), xt: pm[2], yt: pm[3] });
        }
        continue;
      }
      if ((m = z.match(/^([A-Za-z][\w']*)\s*\(\s*([a-z])\s*\)\s*=\s*([^|]+?)\s*(?:\|\s*(.*))?$/))) {
        // Variable darf x, t, … heißen: f(x) = …, B(t) = …
        // Stückweise: mehrere Zeilen mit gleichem Namen und Bereich, z. B. „v(t) = 2t | [0; 5]“
        const zusatz = m[4] || '';
        const fn = uebersetze(m[3], m[2]);
        const bm = zusatz.match(/\[\s*([^;\]]+?)\s*;\s*([^\]]+?)\s*\]/);
        const stueck = bm ? { a: zahl(bm[1]), b: zahl(bm[2]), f: fn } : { a: -Infinity, b: Infinity, f: fn };
        const da = kurven.find((k) => k.name === m[1]);
        if (da) {
          da.stuecke.push(stueck);
          da.term += '; ' + m[3];
        } else {
          const k = { name: m[1], term: m[3], gestrichelt: /gestrichelt/i.test(zusatz), stuecke: [stueck] };
          k.f = (x) => {
            const st = k.stuecke.find((q) => x >= q.a - 1e-12 && x <= q.b + 1e-12);
            return st ? st.f(x) : NaN;
          };
          kurven.push(k);
        }
        continue;
      }
      throw new Error(`Zeile „${z}“ nicht verstanden`);
    }
    if (!kurven.length && !punkte.length) throw new Error('Keine Funktion angegeben, z. B. f(x) = x^2');
    if (!(xb[1] > xb[0])) throw new Error('Bei „x: a .. b“ muss a kleiner als b sein');

    // y-Bereich automatisch, wenn nicht angegeben
    if (!yb) {
      let lo = Infinity;
      let hi = -Infinity;
      for (const k of kurven) {
        for (let i = 0; i <= 200; i++) {
          const y = k.f(xb[0] + ((xb[1] - xb[0]) * i) / 200);
          if (Number.isFinite(y)) { lo = Math.min(lo, y); hi = Math.max(hi, y); }
        }
      }
      for (const pt of punkte) { lo = Math.min(lo, pt.y); hi = Math.max(hi, pt.y); }
      if (!Number.isFinite(lo)) { lo = -5; hi = 5; }
      const rand = (hi - lo) * 0.1 || 1;
      yb = [Math.min(lo - rand, 0), Math.max(hi + rand, 0)];
    }
    if (!(yb[1] > yb[0])) throw new Error('Bei „y: a .. b“ muss a kleiner als b sein');

    const W = 360;
    const H = 250;
    const L = 30;
    const R = 12;
    const O = 12;
    const U = 22;
    const [x0, x1] = xb;
    const [y0, y1] = yb;
    const X = (x) => L + ((x - x0) / (x1 - x0)) * (W - L - R);
    const Y = (y) => H - U - ((y - y0) / (y1 - y0)) * (H - O - U);
    const id = 'graph-' + ++zaehler;

    const teile = [];
    const sx = schritt(x1 - x0);
    const sy = schritt(y1 - y0);
    const achseY = y0 <= 0 && 0 <= y1 ? 0 : y0; // waagrechte Achse
    const achseX = x0 <= 0 && 0 <= x1 ? 0 : x0; // senkrechte Achse
    const imUrsprung = achseX === 0 && achseY === 0;

    // Gitter und Beschriftung
    teile.push('<g class="graph-gitter">');
    for (let v = Math.ceil(x0 / sx) * sx; v <= x1 + 1e-9; v += sx) teile.push(`<line x1="${X(v)}" y1="${Y(y0)}" x2="${X(v)}" y2="${Y(y1)}"/>`);
    for (let v = Math.ceil(y0 / sy) * sy; v <= y1 + 1e-9; v += sy) teile.push(`<line x1="${X(x0)}" y1="${Y(v)}" x2="${X(x1)}" y2="${Y(v)}"/>`);
    teile.push('</g><g class="graph-zahlen">');
    for (let v = Math.ceil(x0 / sx) * sx; v <= x1 + 1e-9; v += sx) {
      if (Math.abs(v - achseX) < 1e-9 && imUrsprung) continue;
      if (X(v) > W - R - 8) continue;
      teile.push(`<text x="${X(v)}" y="${Y(achseY) + 14}" text-anchor="middle">${anzeige(v)}</text>`);
    }
    for (let v = Math.ceil(y0 / sy) * sy; v <= y1 + 1e-9; v += sy) {
      if (Math.abs(v - achseY) < 1e-9 && imUrsprung) continue;
      if (Y(v) < O + 8) continue;
      teile.push(`<text x="${X(achseX) - 5}" y="${Y(v) + 4}" text-anchor="end">${anzeige(v)}</text>`);
    }
    if (imUrsprung) teile.push(`<text x="${X(0) - 5}" y="${Y(0) + 14}" text-anchor="end">0</text>`);
    teile.push('</g>');

    // Achsen mit Pfeilen
    const xe = X(x1) + 6;
    const yo = Y(y1) - 6;
    teile.push(`<g class="graph-achse">
      <line x1="${X(x0)}" y1="${Y(achseY)}" x2="${xe}" y2="${Y(achseY)}"/>
      <line x1="${X(achseX)}" y1="${Y(y0)}" x2="${X(achseX)}" y2="${yo}"/>
      <path d="M${xe + 1},${Y(achseY)} l-7,-3.5 v7 z M${X(achseX)},${yo - 1} l-3.5,7 h7 z"/>
    </g>
    <text class="graph-achsname" x="${xe}" y="${Y(achseY) - 7}" text-anchor="end">${MB.inhalt.escapeHtml(achsen[0])}</text>
    <text class="graph-achsname" x="${X(achseX) + 7}" y="${yo + 6}">${MB.inhalt.escapeHtml(achsen[1])}</text>`);

    const spanneYF = y1 - y0;
    // Flächen (vor den Kurven, damit die Kurven darüber liegen)
    const kurveNamens = (name) => {
      const k = kurven.find((kk) => kk.name === name);
      if (!k) throw new Error(`Fläche: Funktion „${name}“ ist oben nicht angegeben`);
      return k.f;
    };
    const flaechenTeile = [];
    for (const fl of flaechen) {
      const fo = kurveNamens(fl.oben);
      const fu = fl.unten ? kurveNamens(fl.unten) : () => 0;
      const a = Math.max(Math.min(fl.a, fl.b), x0);
      const b = Math.min(Math.max(fl.a, fl.b), x1);
      const n = 200;
      const xs = Array.from({ length: n + 1 }, (_, i) => a + ((b - a) * i) / n);
      const klemm = (y) => Math.max(y0 - spanneYF, Math.min(y1 + spanneYF, y));
      const polygon = (yOben, yUnten) =>
        xs.map((x) => `${X(x).toFixed(2)},${Y(klemm(yOben(x))).toFixed(2)}`).join(' ') + ' ' +
        xs.slice().reverse().map((x) => `${X(x).toFixed(2)},${Y(klemm(yUnten(x))).toFixed(2)}`).join(' ');
      if (fl.vorzeichen) {
        flaechenTeile.push(`<polygon class="graph-flaeche plus" points="${polygon((x) => Math.max(fo(x) - fu(x), 0) + fu(x), fu)}"/>`);
        flaechenTeile.push(`<polygon class="graph-flaeche minus" points="${polygon((x) => Math.min(fo(x) - fu(x), 0) + fu(x), fu)}"/>`);
      } else {
        flaechenTeile.push(`<polygon class="graph-flaeche" points="${polygon(fo, fu)}"/>`);
      }
    }

    // Kurven
    teile.push(`<clipPath id="${id}-clip"><rect x="${X(x0)}" y="${Y(y1)}" width="${X(x1) - X(x0)}" height="${Y(y0) - Y(y1)}"/></clipPath>`);
    teile.push(`<g clip-path="url(#${id}-clip)">`);
    teile.push(...flaechenTeile);
    const N = 600;
    const spanneY = y1 - y0;
    kurven.forEach((k, nr) => {
      let d = '';
      let vorher = null;
      let letzterSichtbar = null;
      for (let i = 0; i <= N; i++) {
        const x = x0 + ((x1 - x0) * i) / N;
        const y = k.f(x);
        if (!Number.isFinite(y)) { vorher = null; continue; }
        // großer Sprung (Polstelle): Linie neu ansetzen statt senkrecht verbinden
        const sprung = vorher !== null && Math.abs(y - vorher) > 3 * spanneY;
        const yy = Math.max(y0 - spanneY, Math.min(y1 + spanneY, y));
        d += (vorher === null || sprung ? 'M' : 'L') + X(x).toFixed(2) + ',' + Y(yy).toFixed(2);
        vorher = y;
        // Platz für den Namen: gut sichtbar, nicht ganz am Rand
        const innen = y >= y0 + 0.08 * spanneY && y <= y1 - 0.12 * spanneY;
        if (innen && x <= x0 + 0.9 * (x1 - x0)) letzterSichtbar = { x, y };
      }
      k.etikett = letzterSichtbar;
      teile.push(`<path class="graph-kurve graph-farbe-${nr % 4}${k.gestrichelt ? ' gestrichelt' : ''}" d="${d}"/>`);
    });
    teile.push('</g>');

    // Namen an die Kurven (links oberhalb des Etikett-Punkts, ohne Überlappung)
    const belegt = [];
    kurven.forEach((k, nr) => {
      if (!k.etikett) return;
      const px = X(k.etikett.x) - 6;
      let py = Y(k.etikett.y) - 7;
      while (belegt.some((b) => Math.abs(b.x - px) < 30 && Math.abs(b.y - py) < 15)) py += 16;
      belegt.push({ x: px, y: py });
      teile.push(`<text class="graph-name graph-farbe-${nr % 4}" x="${px}" y="${py}" text-anchor="end">${MB.inhalt.escapeHtml(k.name)}</text>`);
    });

    // Punkte
    for (const pt of punkte) {
      const px = X(pt.x);
      const py = Y(pt.y);
      teile.push(`<circle class="graph-punkt" cx="${px}" cy="${py}" r="3.5"/>`);
      if (pt.name) {
        const rechts = px < W - 90;
        const text = `${pt.name}(${pt.xt.trim()} | ${pt.yt.trim()})`.replace(/-/g, '−').replace(/\./g, ',');
        // „T_1“ → T mit tiefgestellter 1
        const html = MB.inhalt.escapeHtml(text).replace(/_(\w+)/g, '<tspan baseline-shift="sub" font-size="75%">$1</tspan>');
        teile.push(`<text class="graph-punkt-text" x="${rechts ? px + 7 : px - 7}" y="${py < O + 20 ? py + 16 : py - 7}" text-anchor="${rechts ? 'start' : 'end'}">${html}</text>`);
      }
    }

    const beschreibung = kurven.map((k) => `${k.name}(x) = ${k.term}`).join('; ');
    return `<div class="zeichnung"><svg class="graph" viewBox="0 0 ${W} ${H}" role="img" aria-label="Graph: ${MB.inhalt.escapeHtml(beschreibung)}">${teile.join('')}</svg></div>`;
  }

  MB.registriereZeichner('graph', graph);
  MB.graph = { uebersetze };
})(window);
