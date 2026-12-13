(function (MT) {
  'use strict';
  const Z = MT.zufall;
  const L = MT.latex;
  const R = String.raw;

  MT.registriereThema({
    kurs: 'abi-hessen',
    modul: 'analysis',
    id: 'ableitung-polynom',
    titel: 'Ableitung ganzrationaler Funktionen',
    beschreibung: 'Potenz-, Faktor- und Summenregel anwenden.',

    erzeuge() {
      const grad = Z.ganz(2, 4);
      const f = [];
      for (let k = 0; k <= grad; k++) f[k] = Z.ganz(-9, 9);
      f[grad] = Z.ganzOhneNull(-6, 6);
      const fs = f.slice(1).map((c, i) => (i + 1) * c); // fs[k-1] = k·f[k]

      const zeilen = [];
      for (let k = grad; k >= 1; k--) {
        if (f[k] === 0) continue;
        const pfeil = R`${L.term(f[k], k)} \;\longrightarrow\; `;
        zeilen.push(k === 1
          ? R`\(${pfeil}${L.zahl(f[k])}\)`
          : R`\(${pfeil}${k}\cdot ${L.klammer(f[k])}\cdot ${L.potenz(k - 1)} = ${L.term(k * f[k], k - 1)}\)`);
      }

      const schritte = [
        R`Regeln: Potenzregel \((x^n)' = n\cdot x^{n-1}\), Faktorregel \((c\cdot g)' = c\cdot g'\) und Summenregel – jeder Summand wird einzeln abgeleitet.`,
        'Summanden einzeln ableiten:<br>' + zeilen.join('<br>'),
      ];
      if (f[0] !== 0) schritte.push(R`Der konstante Summand \(${f[0]}\) fällt beim Ableiten weg.`);
      schritte.push(R`Zusammengefasst: \(f'(x) = ${L.poly(fs)}\)`);

      return {
        aufgabe: R`Bestimme die erste Ableitung der Funktion \[f(x) = ${L.poly(f)}.\]`,
        loesung: R`\[f'(x) = ${L.poly(fs)}\]`,
        loesungsweg: schritte,
      };
    },
  });
})(MatheTrainer);
