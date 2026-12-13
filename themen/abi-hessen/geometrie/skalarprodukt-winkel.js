(function (MT) {
  'use strict';
  const Z = MT.zufall;
  const L = MT.latex;
  const R = String.raw;

  function zufallsVektor() {
    let v;
    do v = [Z.ganz(-5, 5), Z.ganz(-5, 5), Z.ganz(-5, 5)];
    while (v.every((x) => x === 0));
    return v;
  }

  MT.registriereThema({
    kurs: 'abi-hessen',
    modul: 'geometrie',
    id: 'skalarprodukt-winkel',
    titel: 'Winkel zwischen zwei Vektoren',
    beschreibung: 'Skalarprodukt, Beträge und Kosinus-Formel.',

    erzeuge() {
      const u = zufallsVektor();
      const v = zufallsVektor();
      const s = u[0] * v[0] + u[1] * v[1] + u[2] * v[2];
      const nu = u.reduce((t, x) => t + x * x, 0);
      const nv = v.reduce((t, x) => t + x * x, 0);
      const cos = Math.max(-1, Math.min(1, s / Math.sqrt(nu * nv)));
      const winkel = s === 0 ? 90 : (Math.acos(cos) * 180) / Math.PI;
      const winkelText = s === 0 ? '90^\\circ' : R`${L.dez(winkel, 2, true)}^\circ`;
      const gleich = s === 0 || Number.isInteger(winkel) ? '=' : '\\approx';

      const betrag = (name, w, n) =>
        R`\(|\vec ${name}| = \sqrt{${w.map((x) => L.klammer(x) + '^2').join(' + ')}} = ${L.wurzel(n)}` +
        (L.wurzel(n).startsWith('\\sqrt') ? R` \approx ${L.dez(Math.sqrt(n), 3, true)}` : '') + R`\)`;

      const schritte = [
        R`Formel: \[\cos\varphi = \frac{\vec u \cdot \vec v}{|\vec u| \cdot |\vec v|}\]`,
        R`Skalarprodukt: \[\vec u \cdot \vec v = ${u.map((x, i) => L.klammer(x) + '\\cdot ' + L.klammer(v[i])).join(' + ')} = ${s}\]`,
        'Beträge:<br>' + betrag('u', u, nu) + '<br>' + betrag('v', v, nv),
      ];
      if (s === 0) {
        schritte.push(R`Das Skalarprodukt ist \(0\), also \(\cos\varphi = 0\): Die Vektoren stehen senkrecht aufeinander, \(\varphi = 90^\circ\).`);
      } else {
        schritte.push(R`Einsetzen: \[\cos\varphi = \frac{${s}}{${L.wurzel(nu)} \cdot ${L.wurzel(nv)}} \approx ${L.dez(cos, 4, true)}\]`);
        schritte.push(R`Umkehrfunktion: \[\varphi = \cos^{-1}\!\left(${L.dez(cos, 4, true)}\right) ${gleich} ${winkelText}\]`);
      }

      return {
        aufgabe: R`Gegeben sind die Vektoren \[\vec u = ${L.vektor(u)} \quad\text{und}\quad \vec v = ${L.vektor(v)}.\] Berechne den Winkel \(\varphi\) zwischen \(\vec u\) und \(\vec v\).`,
        loesung: R`\(\vec u \cdot \vec v = ${s}\), \(\varphi ${gleich} ${winkelText}\)`,
        loesungsweg: schritte,
      };
    },
  });
})(MatheTrainer);
