(function (MT) {
  'use strict';
  const Z = MT.zufall;
  const L = MT.latex;
  const R = String.raw;

  const kontexte = [
    (n, p) => R`In einer Lieferung von \(${n}\) Glühbirnen ist jede unabhängig mit der Wahrscheinlichkeit \(${p}\) defekt. \(X\) sei die Anzahl defekter Glühbirnen.`,
    (n, p) => R`Bei einer Umfrage werden \(${n}\) Personen zufällig befragt. Jede stimmt mit der Wahrscheinlichkeit \(${p}\) zu. \(X\) sei die Anzahl der Zustimmungen.`,
    (n, p) => R`Ein Online-Shop verschickt \(${n}\) Pakete. Jedes kommt mit der Wahrscheinlichkeit \(${p}\) verspätet an. \(X\) sei die Anzahl verspäteter Pakete.`,
  ];

  MT.registriereThema({
    kurs: 'abi-hessen',
    modul: 'stochastik',
    id: 'erwartungswert-binomial',
    titel: 'Erwartungswert und Standardabweichung',
    beschreibung: 'Kenngrößen einer binomialverteilten Zufallsgröße berechnen und deuten.',

    erzeuge() {
      const n = Z.auswahl([20, 25, 40, 50, 60, 80, 100, 120, 150, 200]);
      const p = Z.auswahl([0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.6, 0.75, 0.8]);
      const q = 1 - p;
      const mu = n * p;
      const varianz = n * p * q;
      const sigma = Math.sqrt(varianz);

      const pT = L.dez(p);
      const muT = L.dez(mu, 2);
      const varT = L.dez(varianz, 4);
      const sigmaT = L.dez(sigma, 2, true);

      const schritte = [
        R`\(X\) ist binomialverteilt mit \(n = ${n}\) und \(p = ${pT}\): \(X \sim B(${n};\, ${pT})\).`,
        R`Erwartungswert: \[\mu = n \cdot p = ${n} \cdot ${pT} = ${muT}\]`,
        R`Varianz: \[\sigma^2 = n \cdot p \cdot (1-p) = ${n} \cdot ${pT} \cdot ${L.dez(q)} = ${varT}\]`,
        R`Standardabweichung: \[\sigma = \sqrt{${varT}} \approx ${sigmaT}\]`,
        R`Deutung: Im Mittel sind etwa \(${muT}\) Treffer zu erwarten; typische Abweichungen davon liegen in der Größenordnung von \(${sigmaT}\).`,
      ];

      return {
        aufgabe: kontexte[Z.ganz(0, kontexte.length - 1)](n, pT) + ' Berechne den Erwartungswert \\(\\mu\\) und die Standardabweichung \\(\\sigma\\) von \\(X\\).',
        loesung: R`\(\mu = ${muT}\), \(\sigma \approx ${sigmaT}\)`,
        loesungsweg: schritte,
      };
    },
  });
})(MatheTrainer);
