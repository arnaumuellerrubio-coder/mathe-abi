/*
 * Zufallstrainer: die Generatoren aus themen/ (siehe kern.js) als
 * Zusatz zum Buch. Jede Aufgabe wird neu erzeugt.
 */
(function () {
  'use strict';

  const MB = window.MatheBuch;
  const MT = window.MatheTrainer;
  if (!MB || !MT) return;
  const $ = (sel) => document.querySelector(sel);

  const zustand = { thema: null, aufgabe: null, schritteGezeigt: 0 };

  function ladeSkript(src) {
    return new Promise((ok, fehler) => {
      const s = document.createElement('script');
      s.src = src;
      s.onload = ok;
      s.onerror = () => fehler(new Error(`Datei konnte nicht geladen werden: ${src}`));
      document.head.appendChild(s);
    });
  }

  async function lade() {
    const fehler = [];
    for (const src of MT.manifest) {
      try { await ladeSkript(src); } catch (e) { fehler.push(e.message); }
    }
    if (fehler.length) throw new Error(fehler.join('<br>'));
  }

  function themen() {
    const liste = [];
    for (const kurs of MT.kurse.values()) {
      for (const modul of kurs.module) {
        for (const thema of modul.themen) {
          liste.push({ kurs, modul, thema, link: `#/trainer/${kurs.id}/${modul.id}/${thema.id}` });
        }
      }
    }
    return liste;
  }

  function zeige(main, [kursId, modulId, themaId]) {
    const eintrag = themen().find((t) => t.kurs.id === kursId && t.modul.id === modulId && t.thema.id === themaId);
    if (!eintrag) {
      main.innerHTML = '<p class="hinweis">Dieses Trainer-Thema gibt es nicht. <a href="#/">Zur Startseite</a></p>';
      return;
    }
    const { modul, thema } = eintrag;
    zustand.thema = thema;
    document.title = `${thema.titel} – Zufallstrainer`;

    main.innerHTML = `
      <div id="trainer-ansicht">
        <header class="seitenkopf">
          <p class="brotkrumen"><a href="#/">Start</a> › Zufallstrainer › <span></span></p>
          <h1></h1>
          <p class="beschreibung"></p>
        </header>
        <section class="karte">
          <h2 class="karten-titel">Aufgabe</h2>
          <div id="aufgabe-text" class="mathe-text"></div>
        </section>
        <div class="knoepfe">
          <button id="knopf-schritt" type="button">Nächster Schritt <kbd>S</kbd></button>
          <button id="knopf-weg" type="button">Ganzer Lösungsweg</button>
          <button id="knopf-loesung" type="button">Nur Lösung</button>
          <button id="knopf-neu" type="button" class="primaer">Neue Aufgabe <kbd>N</kbd></button>
        </div>
        <section id="weg-karte" class="karte" hidden>
          <h2 class="karten-titel">Lösungsweg</h2>
          <ol id="schritte" class="schritte mathe-text"></ol>
        </section>
        <section id="loesung-karte" class="karte loesung" hidden>
          <h2 class="karten-titel">Lösung</h2>
          <div id="loesung-text" class="mathe-text"></div>
        </section>
      </div>`;
    main.querySelector('.brotkrumen span').textContent = modul.titel;
    main.querySelector('h1').textContent = thema.titel;
    main.querySelector('.beschreibung').textContent = thema.beschreibung;

    $('#knopf-schritt').addEventListener('click', naechsterSchritt);
    $('#knopf-weg').addEventListener('click', ganzerWeg);
    $('#knopf-loesung').addEventListener('click', zeigeLoesung);
    $('#knopf-neu').addEventListener('click', neueAufgabe);
    neueAufgabe();
  }

  function neueAufgabe() {
    const thema = zustand.thema;
    if (!thema || !$('#trainer-ansicht')) return;
    let aufgabe;
    try {
      aufgabe = thema.erzeuge();
      const fehler = MT.pruefeAufgabe(aufgabe);
      if (fehler.length) throw new Error(fehler.join(', '));
    } catch (e) {
      $('#aufgabe-text').textContent = `Der Generator ist fehlgeschlagen: ${e.message}`;
      return;
    }
    zustand.aufgabe = aufgabe;
    zustand.schritteGezeigt = 0;
    const text = $('#aufgabe-text');
    text.innerHTML = aufgabe.aufgabe;
    mathe(text);
    $('#schritte').innerHTML = '';
    $('#weg-karte').hidden = true;
    $('#loesung-karte').hidden = true;
    aktualisiereKnoepfe();
  }

  function naechsterSchritt() {
    const a = zustand.aufgabe;
    if (!a || !$('#trainer-ansicht') || zustand.schritteGezeigt >= a.loesungsweg.length) return;
    const li = document.createElement('li');
    li.innerHTML = a.loesungsweg[zustand.schritteGezeigt];
    mathe(li);
    $('#schritte').appendChild(li);
    $('#weg-karte').hidden = false;
    zustand.schritteGezeigt++;
    if (zustand.schritteGezeigt === a.loesungsweg.length) zeigeLoesung();
    aktualisiereKnoepfe();
  }

  function ganzerWeg() {
    const a = zustand.aufgabe;
    if (!a) return;
    while (zustand.schritteGezeigt < a.loesungsweg.length) naechsterSchritt();
  }

  function zeigeLoesung() {
    const a = zustand.aufgabe;
    const karte = $('#loesung-karte');
    if (!a || !karte) return;
    if (karte.hidden) {
      const t = $('#loesung-text');
      t.innerHTML = a.loesung;
      mathe(t);
      karte.hidden = false;
    }
    aktualisiereKnoepfe();
  }

  function aktualisiereKnoepfe() {
    const a = zustand.aufgabe;
    const fertig = !a || zustand.schritteGezeigt >= a.loesungsweg.length;
    $('#knopf-schritt').disabled = fertig;
    $('#knopf-weg').disabled = fertig;
    $('#knopf-loesung').disabled = !a || !$('#loesung-karte').hidden;
  }

  document.addEventListener('keydown', (e) => {
    if (!$('#trainer-ansicht') || e.metaKey || e.ctrlKey || e.altKey) return;
    if (/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName)) return;
    const taste = e.key.toLowerCase();
    if (taste === 'n') { e.preventDefault(); neueAufgabe(); }
    else if (taste === 's') { e.preventDefault(); naechsterSchritt(); }
  });

  function mathe(el) {
    if (typeof window.renderMathInElement !== 'function') return;
    window.renderMathInElement(el, {
      delimiters: [
        { left: '\\[', right: '\\]', display: true },
        { left: '\\(', right: '\\)', display: false },
      ],
      throwOnError: false,
    });
  }

  MB.trainer = { lade, themen, zeige };
})();
