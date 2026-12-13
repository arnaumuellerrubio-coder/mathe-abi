/*
 * Kern des Mathe-Trainers: Register für Kurse/Module/Themen sowie
 * Hilfsmittel für Generatoren (Zufall, Brüche, LaTeX-Formatierung).
 *
 * Läuft als klassisches Skript (auch per file://) und in Node (Tests).
 */
(function (global) {
  'use strict';

  // ---------------------------------------------------------------- Register

  const kurse = new Map();

  function registriereKurs(def) {
    if (!def || !def.id || !def.titel || !Array.isArray(def.module)) {
      throw new Error('registriereKurs: id, titel und module sind Pflicht.');
    }
    if (kurse.has(def.id)) throw new Error(`Kurs "${def.id}" ist schon registriert.`);
    kurse.set(def.id, {
      id: def.id,
      titel: def.titel,
      beschreibung: def.beschreibung || '',
      module: def.module.map((m) => ({ id: m.id, titel: m.titel, beschreibung: m.beschreibung || '', themen: [] })),
    });
  }

  function registriereThema(def) {
    for (const feld of ['kurs', 'modul', 'id', 'titel']) {
      if (!def || !def[feld]) throw new Error(`registriereThema: Feld "${feld}" fehlt.`);
    }
    if (typeof def.erzeuge !== 'function') {
      throw new Error(`Thema "${def.id}": erzeuge() muss eine Funktion sein.`);
    }
    const kurs = kurse.get(def.kurs);
    if (!kurs) throw new Error(`Thema "${def.id}": unbekannter Kurs "${def.kurs}".`);
    const modul = kurs.module.find((m) => m.id === def.modul);
    if (!modul) throw new Error(`Thema "${def.id}": unbekanntes Modul "${def.modul}".`);
    if (modul.themen.some((t) => t.id === def.id)) {
      throw new Error(`Thema "${def.id}" ist in Modul "${def.modul}" schon registriert.`);
    }
    modul.themen.push({
      id: def.id,
      titel: def.titel,
      beschreibung: def.beschreibung || '',
      kurs: def.kurs,
      modul: def.modul,
      erzeuge: def.erzeuge,
    });
  }

  /** Prüft, ob ein Generator-Ergebnis die Form {aufgabe, loesung, loesungsweg[]} hat. */
  function pruefeAufgabe(a) {
    const fehler = [];
    if (!a || typeof a !== 'object') return ['Ergebnis ist kein Objekt'];
    if (typeof a.aufgabe !== 'string' || !a.aufgabe.trim()) fehler.push('aufgabe fehlt');
    if (typeof a.loesung !== 'string' || !a.loesung.trim()) fehler.push('loesung fehlt');
    if (!Array.isArray(a.loesungsweg) || a.loesungsweg.length === 0) fehler.push('loesungsweg fehlt');
    else if (a.loesungsweg.some((s) => typeof s !== 'string' || !s.trim())) fehler.push('leerer Schritt im loesungsweg');
    return fehler;
  }

  // ------------------------------------------------------------------ Zufall

  const zufall = {
    /** Ganze Zahl in [min, max]. */
    ganz(min, max) {
      return min + Math.floor(Math.random() * (max - min + 1));
    },
    /** Ganze Zahl in [min, max] ohne 0. */
    ganzOhneNull(min, max) {
      let x;
      do x = zufall.ganz(min, max); while (x === 0);
      return x;
    },
    auswahl(liste) {
      return liste[Math.floor(Math.random() * liste.length)];
    },
    /** true mit Wahrscheinlichkeit p. */
    wahrscheinlich(p = 0.5) {
      return Math.random() < p;
    },
  };

  // ------------------------------------------------------------------ Brüche

  function ggT(a, b) {
    a = Math.abs(a);
    b = Math.abs(b);
    while (b) [a, b] = [b, a % b];
    return a;
  }

  /** Exakter Bruch z/n mit ganzen Zahlen, immer gekürzt, Nenner > 0. */
  class Bruch {
    constructor(z, n = 1) {
      if (!Number.isInteger(z) || !Number.isInteger(n) || n === 0) {
        throw new Error(`Ungültiger Bruch ${z}/${n}`);
      }
      if (n < 0) { z = -z; n = -n; }
      const g = ggT(z, n) || 1;
      this.z = z / g || 0; // || 0 vermeidet -0
      this.n = this.z === 0 ? 1 : n / g;
    }
    static von(x) { return x instanceof Bruch ? x : new Bruch(x, 1); }
    plus(b) { b = Bruch.von(b); return new Bruch(this.z * b.n + b.z * this.n, this.n * b.n); }
    minus(b) { b = Bruch.von(b); return new Bruch(this.z * b.n - b.z * this.n, this.n * b.n); }
    mal(b) { b = Bruch.von(b); return new Bruch(this.z * b.z, this.n * b.n); }
    durch(b) { b = Bruch.von(b); return new Bruch(this.z * b.n, this.n * b.z); }
    gleich(b) { b = Bruch.von(b); return this.z === b.z && this.n === b.n; }
    istGanz() { return this.n === 1; }
    vorzeichen() { return Math.sign(this.z); }
    abs() { return new Bruch(Math.abs(this.z), this.n); }
    wert() { return this.z / this.n; }
    latex() {
      if (this.n === 1) return String(this.z);
      return (this.z < 0 ? '-' : '') + '\\frac{' + Math.abs(this.z) + '}{' + this.n + '}';
    }
  }

  // ------------------------------------------------------------------- LaTeX

  /**
   * Dezimalzahl mit deutschem Komma ({,} verhindert Abstand in KaTeX).
   * fest = true behält Nullen am Ende (für gerundete Näherungswerte).
   */
  function dez(x, stellen = 4, fest = false) {
    let s = Number(x).toFixed(stellen);
    if (!fest && s.includes('.')) s = s.replace(/0+$/, '').replace(/\.$/, '');
    if (s === '-0') s = '0';
    return s.replace('.', '{,}');
  }

  /** Zahl oder Bruch als LaTeX. */
  function zahl(x) {
    if (x instanceof Bruch) return x.latex();
    return Number.isInteger(x) ? String(x) : dez(x);
  }

  /** Negative Zahlen eingeklammert, z. B. für 3·(-2). */
  function klammer(x) {
    const w = x instanceof Bruch ? x.wert() : x;
    if (w >= 0) return zahl(x);
    return x instanceof Bruch && !x.istGanz() ? '\\left(' + zahl(x) + '\\right)' : '(' + zahl(x) + ')';
  }

  /** v^k ohne Koeffizient: '' für k=0, 'x' für k=1, 'x^{k}' sonst. */
  function potenz(k, v = 'x') {
    if (k === 0) return '';
    if (k === 1) return v;
    return v + '^{' + k + '}';
  }

  function betragTerm(a, k, v) {
    if (k === 0) return a.latex();
    if (a.gleich(1)) return potenz(k, v);
    return a.latex() + potenz(k, v);
  }

  /** Einzelner Term c·v^k mit Vorzeichen. */
  function term(c, k, v = 'x') {
    const b = Bruch.von(c);
    if (b.z === 0) return '0';
    return (b.z < 0 ? '-' : '') + betragTerm(b.abs(), k, v);
  }

  /** Polynom aus Koeffizienten; koeff[k] gehört zu v^k. */
  function poly(koeff, v = 'x') {
    let out = '';
    for (let k = koeff.length - 1; k >= 0; k--) {
      const b = Bruch.von(koeff[k] ?? 0);
      if (b.z === 0) continue;
      const neg = b.z < 0;
      out += out === '' ? (neg ? '-' : '') : (neg ? ' - ' : ' + ');
      out += betragTerm(b.abs(), k, v);
    }
    return out || '0';
  }

  /** Polynom mit eingesetztem Wert, z. B. 2\cdot(-1)^{3} - 4\cdot(-1). */
  function einsetzen(koeff, x) {
    let out = '';
    for (let k = koeff.length - 1; k >= 0; k--) {
      const b = Bruch.von(koeff[k] ?? 0);
      if (b.z === 0) continue;
      const neg = b.z < 0;
      out += out === '' ? (neg ? '-' : '') : (neg ? ' - ' : ' + ');
      const a = b.abs();
      if (k === 0) { out += a.latex(); continue; }
      const xt = k === 1 ? klammer(x) : klammer(x) + '^{' + k + '}';
      out += a.gleich(1) ? xt : a.latex() + '\\cdot ' + xt;
    }
    return out || '0';
  }

  function vektor(werte) {
    return '\\begin{pmatrix}' + werte.map(zahl).join(' \\\\ ') + '\\end{pmatrix}';
  }

  /** √n, bei Quadratzahlen direkt die Wurzel. */
  function wurzel(n) {
    const r = Math.round(Math.sqrt(n));
    return r * r === n ? String(r) : '\\sqrt{' + n + '}';
  }

  /** Punkt P(x|y|…) */
  function punkt(name, koord) {
    return name + '\\left(' + koord.map(zahl).join('\\,|\\,') + '\\right)';
  }

  const latex = { dez, zahl, klammer, potenz, term, poly, einsetzen, vektor, wurzel, punkt };

  // ------------------------------------------------------------------ Export

  global.MatheTrainer = {
    kurse,
    registriereKurs,
    registriereThema,
    pruefeAufgabe,
    zufall,
    Bruch,
    ggT,
    latex,
    manifest: [],
  };
})(typeof window !== 'undefined' ? window : globalThis);
