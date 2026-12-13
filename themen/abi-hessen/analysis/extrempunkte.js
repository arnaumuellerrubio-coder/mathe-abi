(function (MT) {
  'use strict';
  const Z = MT.zufall;
  const L = MT.latex;
  const R = String.raw;

  const wert = (koeff, x) => koeff.reduce((s, c, k) => s + c * x ** k, 0);

  MT.registriereThema({
    kurs: 'abi-hessen',
    modul: 'analysis',
    id: 'extrempunkte',
    titel: 'Extrempunkte einer Funktion 3. Grades',
    beschreibung: 'Notwendige und hinreichende Bedingung, pq-Formel, Hoch- und Tiefpunkt.',

    erzeuge() {
      // Extremstellen x1 < x2 so wählen, dass alles ganzzahlig bleibt (x1 + x2 gerade).
      let x1, x2;
      do {
        x1 = Z.ganz(-3, 3);
        x2 = Z.ganz(-3, 3);
      } while (x1 === x2 || (x1 + x2) % 2 !== 0);
      if (x1 > x2) [x1, x2] = [x2, x1];

      const a = Z.auswahl([-2, -1, 1, 2]);
      const d = Z.ganz(-5, 5);
      const m = (x1 + x2) / 2; // Mitte, ganzzahlig
      const r = (x2 - x1) / 2; // halber Abstand, ganzzahlig

      // f'(x) = 3a(x - x1)(x - x2)
      const f = [d, 3 * a * x1 * x2, -3 * a * m, a];
      const f1 = [3 * a * x1 * x2, -6 * a * m, 3 * a];
      const f2 = [-6 * a * m, 6 * a];
      const p = -2 * m; // normierte Form x² + px + q
      const q = x1 * x2;

      const schritte = [];
      schritte.push(R`Ableitungen bilden: \(f'(x) = ${L.poly(f1)}\) und \(f''(x) = ${L.poly(f2)}\).`);
      schritte.push(
        R`Notwendige Bedingung \(f'(x) = 0\):` +
        R`\[${L.poly(f1)} = 0 \qquad \big|\, : ${L.klammer(3 * a)}\]` +
        R`\[${L.poly([q, p, 1])} = 0\]`
      );
      schritte.push(
        R`\(pq\)-Formel mit \(p = ${p}\) und \(q = ${q}\):` +
        R`\[x_{1,2} = ${L.zahl(-p / 2)} \pm \sqrt{${L.klammer(p / 2)}^2 - ${L.klammer(q)}} = ${L.zahl(m)} \pm \sqrt{${r * r}} = ${L.zahl(m)} \pm ${r}\]` +
        R`also \(x_1 = ${x1}\) und \(x_2 = ${x2}\).`
      );

      const art = (x) => (wert(f2, x) < 0 ? 'Hochpunkt' : 'Tiefpunkt');
      const zeichen = (x) => (wert(f2, x) < 0 ? '< 0' : '> 0');
      schritte.push(
        R`Hinreichende Bedingung mit \(f''\):<br>` +
        R`\(f''(${x1}) = ${L.einsetzen(f2, x1)} = ${wert(f2, x1)} ${zeichen(x1)}\) \(\Rightarrow\) ${art(x1)} bei \(x_1 = ${x1}\)<br>` +
        R`\(f''(${x2}) = ${L.einsetzen(f2, x2)} = ${wert(f2, x2)} ${zeichen(x2)}\) \(\Rightarrow\) ${art(x2)} bei \(x_2 = ${x2}\)`
      );
      schritte.push(
        R`\(y\)-Werte berechnen:<br>` +
        R`\(f(${x1}) = ${L.einsetzen(f, x1)} = ${wert(f, x1)}\)<br>` +
        R`\(f(${x2}) = ${L.einsetzen(f, x2)} = ${wert(f, x2)}\)`
      );

      const P1 = L.punkt(art(x1) === 'Hochpunkt' ? 'H' : 'T', [x1, wert(f, x1)]);
      const P2 = L.punkt(art(x2) === 'Hochpunkt' ? 'H' : 'T', [x2, wert(f, x2)]);

      return {
        aufgabe: R`Bestimme Lage und Art der Extrempunkte von \[f(x) = ${L.poly(f)}.\]`,
        loesung: R`${art(x1)} \(${P1}\), ${art(x2)} \(${P2}\)`,
        loesungsweg: schritte,
      };
    },
  });
})(MatheTrainer);
