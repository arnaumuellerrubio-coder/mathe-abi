(function (MT) {
  'use strict';
  const Z = MT.zufall;
  const L = MT.latex;
  const B = MT.Bruch;
  const R = String.raw;

  MT.registriereThema({
    kurs: 'abi-hessen',
    modul: 'geometrie',
    id: 'punktprobe-gerade',
    titel: 'Punktprobe: Liegt ein Punkt auf einer Geraden?',
    beschreibung: 'Punkt in die Geradengleichung einsetzen und den Parameter vergleichen.',

    erzeuge() {
      const a = [Z.ganz(-5, 5), Z.ganz(-5, 5), Z.ganz(-5, 5)];
      const v = [Z.ganzOhneNull(-4, 4), Z.ganzOhneNull(-4, 4), Z.ganzOhneNull(-4, 4)];
      const t0 = Z.ganzOhneNull(-3, 3);
      const p = a.map((ai, i) => ai + t0 * v[i]);
      if (!Z.wahrscheinlich(0.5)) {
        p[Z.ganz(0, 2)] += Z.ganzOhneNull(-2, 2); // Punkt knapp neben die Gerade schieben
      }

      const t = p.map((pi, i) => new B(pi - a[i], v[i]));
      const liegtDrauf = t.every((ti) => ti.gleich(t[0]));
      const gerade = R`g\colon\ \vec x = ${L.vektor(a)} + t \cdot ${L.vektor(v)}`;

      const zeilen = p.map((pi, i) =>
        R`\(\text{${['I', 'II', 'III'][i]}}\colon\ ${pi} = ${L.poly([a[i], v[i]], 't')} \;\Rightarrow\; t = ${t[i].latex()}\)`
      );

      const schritte = [
        R`Ortsvektor von \(P\) mit der Geradengleichung gleichsetzen: \[${L.vektor(p)} = ${L.vektor(a)} + t \cdot ${L.vektor(v)}\]`,
        'Jede Zeile nach \\(t\\) auflösen:<br>' + zeilen.join('<br>'),
        liegtDrauf
          ? R`Alle drei Zeilen liefern denselben Wert \(t = ${t[0].latex()}\). Das Gleichungssystem ist lösbar, also liegt \(P\) auf \(g\).`
          : R`Die Werte für \(t\) stimmen nicht überein. Das Gleichungssystem hat keine Lösung, also liegt \(P\) nicht auf \(g\).`,
      ];

      return {
        aufgabe: R`Gegeben sind die Gerade \[${gerade}\] und der Punkt \(${L.punkt('P', p)}\). Prüfe, ob \(P\) auf \(g\) liegt.`,
        loesung: liegtDrauf
          ? R`\(P\) liegt auf \(g\) (Parameter \(t = ${t[0].latex()}\)).`
          : R`\(P\) liegt nicht auf \(g\).`,
        loesungsweg: schritte,
      };
    },
  });
})(MatheTrainer);
