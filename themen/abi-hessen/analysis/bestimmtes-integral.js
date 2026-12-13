(function (MT) {
  'use strict';
  const Z = MT.zufall;
  const L = MT.latex;
  const B = MT.Bruch;
  const R = String.raw;

  const wert = (koeff, x) => koeff.reduce((s, c, k) => s.plus(B.von(c).mal(x ** k)), new B(0));

  MT.registriereThema({
    kurs: 'abi-hessen',
    modul: 'analysis',
    id: 'bestimmtes-integral',
    titel: 'Bestimmtes Integral',
    beschreibung: 'Stammfunktion bilden und mit dem Hauptsatz auswerten.',

    erzeuge() {
      const a = Z.ganzOhneNull(-3, 3);
      const b = Z.ganz(-6, 6);
      const c = Z.ganz(-6, 6);
      const u = Z.ganz(-3, 2);
      const o = Z.ganz(u + 1, 4);

      const f = [c, b, a];
      const F = [new B(0), new B(c), new B(b, 2), new B(a, 3)];
      const Fo = wert(F, o);
      const Fu = wert(F, u);
      const I = Fo.minus(Fu);
      const integral = R`\int_{${u}}^{${o}} \left(${L.poly(f)}\right)\,dx`;
      const naeherung = I.istGanz() ? '' : R` \approx ${L.dez(I.wert(), 3, true)}`;

      const schritte = [
        R`Stammfunktion mit \(\int x^n\,dx = \frac{x^{n+1}}{n+1}\) bilden: \[F(x) = ${L.poly(F)}\]`,
        R`Hauptsatz der Differential- und Integralrechnung: \[${integral} = \big[F(x)\big]_{${u}}^{${o}} = F(${o}) - F(${u})\]`,
        R`Obere Grenze: \[F(${o}) = ${L.einsetzen(F, o)} = ${Fo.latex()}\]`,
        R`Untere Grenze: \[F(${u}) = ${L.einsetzen(F, u)} = ${Fu.latex()}\]`,
        R`Differenz: \[F(${o}) - F(${u}) = ${Fo.latex()} - ${L.klammer(Fu)} = ${I.latex()}${naeherung}\]`,
      ];

      return {
        aufgabe: R`Berechne das Integral \[${integral}.\]`,
        loesung: R`\[${integral} = ${I.latex()}${naeherung}\]`,
        loesungsweg: schritte,
      };
    },
  });
})(MatheTrainer);
