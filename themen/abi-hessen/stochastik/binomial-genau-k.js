(function (MT) {
  'use strict';
  const Z = MT.zufall;
  const L = MT.latex;
  const R = String.raw;

  function binomKoeff(n, k) {
    let e = 1;
    for (let i = 1; i <= k; i++) e = (e * (n - k + i)) / i;
    return Math.round(e);
  }

  const kontexte = [
    (n, p, k) => R`Eine Basketballspielerin trifft beim Freiwurf mit der Wahrscheinlichkeit \(${p}\). Sie wirft \(${n}\)-mal. Berechne die Wahrscheinlichkeit, dass sie genau \(${k}\)-mal trifft.`,
    (n, p, k) => R`Ein Glücksrad zeigt mit der Wahrscheinlichkeit \(${p}\) das Feld „Gewinn“. Es wird \(${n}\)-mal gedreht. Berechne die Wahrscheinlichkeit für genau \(${k}\) Gewinne.`,
    (n, p, k) => R`Eine Maschine produziert ein Bauteil mit der Wahrscheinlichkeit \(${p}\) fehlerhaft. Es werden \(${n}\) Bauteile zufällig entnommen. Berechne die Wahrscheinlichkeit, dass genau \(${k}\) davon fehlerhaft sind.`,
    (n, p, k) => R`Ein Saatkorn keimt mit der Wahrscheinlichkeit \(${p}\). Es werden \(${n}\) Körner ausgesät. Berechne die Wahrscheinlichkeit, dass genau \(${k}\) Körner keimen.`,
  ];

  MT.registriereThema({
    kurs: 'abi-hessen',
    modul: 'stochastik',
    id: 'binomial-genau-k',
    titel: 'Binomialverteilung: genau k Treffer',
    beschreibung: 'Bernoulli-Kette erkennen und P(X = k) mit der Bernoulli-Formel berechnen.',

    erzeuge() {
      const n = Z.ganz(5, 20);
      const p = Z.auswahl([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 0.9]);
      const k = Math.max(0, Math.min(n, Math.round(n * p) + Z.ganz(-2, 2)));
      const q = 1 - p;
      const c = binomKoeff(n, k);
      const P = c * p ** k * q ** (n - k);

      const pT = L.dez(p);
      const qT = L.dez(q);
      const ergebnis = R`P(X = ${k}) \approx ${L.dez(P, 4, true)} = ${L.dez(P * 100, 2, true)}\,\%`;

      const schritte = [
        R`Modell: \(X\) = Anzahl der Treffer. Es gibt \(n = ${n}\) unabhängige Versuche mit je zwei Ausgängen und konstanter Trefferwahrscheinlichkeit \(p = ${pT}\). Also ist \(X\) binomialverteilt: \(X \sim B(${n};\, ${pT})\).`,
        R`Bernoulli-Formel: \[P(X = k) = \binom{n}{k} \cdot p^k \cdot (1-p)^{n-k}\]`,
        R`Einsetzen: \[P(X = ${k}) = \binom{${n}}{${k}} \cdot {${pT}}^{${k}} \cdot {${qT}}^{${n - k}}\]`,
        R`Binomialkoeffizient: \(\binom{${n}}{${k}} = ${c}\) (Taschenrechner: nCr).`,
        R`Ergebnis: \[${ergebnis}\]`,
      ];

      return {
        aufgabe: kontexte[Z.ganz(0, kontexte.length - 1)](n, pT, k),
        loesung: R`\[${ergebnis}\]`,
        loesungsweg: schritte,
      };
    },
  });
})(MatheTrainer);
