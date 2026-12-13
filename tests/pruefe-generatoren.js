#!/usr/bin/env node
/*
 * Lädt alle Kurse/Themen wie im Browser und ruft jeden Generator oft auf.
 * Prüft die Form {aufgabe, loesung, loesungsweg} und sucht nach typischen
 * Fehlern wie NaN, undefined oder Infinity im Text.
 *
 * Aufruf:  node tests/pruefe-generatoren.js [Durchläufe] [--beispiel]
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const wurzel = path.resolve(__dirname, '..');
const durchlaeufe = Number(process.argv.find((a) => /^\d+$/.test(a))) || 500;
const beispiel = process.argv.includes('--beispiel');

const kontext = vm.createContext({ console });
const lade = (rel) => vm.runInContext(fs.readFileSync(path.join(wurzel, rel), 'utf8'), kontext, { filename: rel });

lade('js/kern.js');
lade('themen/manifest.js');
const MT = kontext.MatheTrainer;
for (const datei of MT.manifest) lade(datei);

const verboten = /NaN|undefined|Infinity|\[object Object\]|null/;
let fehlerZahl = 0;
let themenZahl = 0;

for (const kurs of MT.kurse.values()) {
  for (const modul of kurs.module) {
    for (const thema of modul.themen) {
      themenZahl++;
      const name = `${kurs.id}/${modul.id}/${thema.id}`;
      let fehlerHier = 0;
      for (let i = 0; i < durchlaeufe && fehlerHier < 3; i++) {
        let a;
        try {
          a = thema.erzeuge();
        } catch (e) {
          console.error(`✗ ${name}: Ausnahme – ${e.message}`);
          fehlerHier++;
          continue;
        }
        const probleme = MT.pruefeAufgabe(a);
        const text = [a.aufgabe, a.loesung, ...(a.loesungsweg || [])].join('\n');
        if (verboten.test(text)) probleme.push(`verdächtiger Text: ${text.match(verboten)[0]}`);
        if (probleme.length) {
          console.error(`✗ ${name}: ${probleme.join('; ')}\n${text}\n`);
          fehlerHier++;
        }
      }
      fehlerZahl += fehlerHier;
      if (!fehlerHier) console.log(`✓ ${name}`);
      if (beispiel) {
        const a = thema.erzeuge();
        console.log(`  Aufgabe: ${a.aufgabe}\n  Lösung:  ${a.loesung}\n  Weg:\n    - ${a.loesungsweg.join('\n    - ')}\n`);
      }
    }
  }
}

console.log(`\n${themenZahl} Themen, je ${durchlaeufe} Durchläufe, ${fehlerZahl} Fehler.`);
process.exit(fehlerZahl ? 1 : 0);
