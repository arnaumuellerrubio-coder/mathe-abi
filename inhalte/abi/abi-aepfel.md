---
titel: Apfelernte
untertitel: Normalverteilung, Ziehen ohne Zurücklegen, Prognose- und Konfidenzintervall
sachgebiet: stochastik
teil: B
hilfsmittel: WTR
be: 30
zeit: ca. 60 min
themen: normalverteilung, kombinatorik, binomialverteilung, intervalle
stichworte: Abi, Abituraufgabe, Normalverteilung, Sigma, Kombinatorik, ohne Zurücklegen, hypergeometrisch, Prognoseintervall, Konfidenzintervall, Äpfel
---

## Material {#material}

Ein Obsthof erntet Äpfel. Die Masse eines zufällig ausgewählten Apfels (in Gramm) wird als normalverteilt mit $\mu = 180$ und $\sigma = 20$ angenommen.

## Aufgaben

### a) Wahrscheinlichkeiten zur Masse · 5 BE {#a .abi}

Berechne die Wahrscheinlichkeit, dass ein zufällig ausgewählter Apfel

1. zwischen $160$ g und $200$ g wiegt,
2. mehr als $220$ g wiegt,
3. weniger als $150$ g wiegt.

#### Hinweis

Mit dem WTR (Normalverteilung, kumuliert) oder über die Standardisierung $z = \dfrac{x - \mu}{\sigma}$.

#### Lösungsweg

1. $[160; 200] = [\mu - \sigma;\ \mu + \sigma]$: $P \approx 0{,}6827$.
2. $220 = \mu + 2\sigma$: $P(X > 220) = 1 - \Phi(2) \approx 0{,}0228$.
3. $150 = \mu - 1{,}5\sigma$: $P(X < 150) = \Phi(-1{,}5) \approx 0{,}0668$.

#### Ergebnis

1. $\approx 0{,}6827$ 2. $\approx 0{,}0228$ 3. $\approx 0{,}0668$

<!-- pruefen: P1 = 0,6827 -->
<!-- pruefen: P2 = 0,0228 -->
<!-- pruefen: P3 = 0,0668 -->

### b) Gleichmäßigere Äpfel · 5 BE {#b .abi}

Durch einen anderen Baumschnitt soll der Anteil der Äpfel über $220$ g auf $1\,\%$ sinken, bei gleichem Mittelwert $\mu = 180$. Bestimme die dafür nötige Standardabweichung.

#### Hinweis

Gesucht ist $\sigma$ mit $P(X > 220) = 0{,}01$, also $\Phi\!\left(\tfrac{40}{\sigma}\right) = 0{,}99$. Der WTR liefert $z \approx 2{,}326$ für $\Phi(z) = 0{,}99$.

#### Lösungsweg

$$\frac{40}{\sigma} = 2{,}3263 \;\Rightarrow\; \sigma = \frac{40}{2{,}3263} \approx 17{,}19$$

#### Ergebnis

Die Standardabweichung müsste auf etwa $17{,}19$ g sinken.

<!-- pruefen: sigma = 17,19 -->

### c) Kiste mit Druckstellen · 6 BE {#c .abi}

In einer Kiste liegen $20$ Äpfel, $4$ davon haben eine Druckstelle. Eine Kundin nimmt zufällig $6$ Äpfel heraus. Berechne die Wahrscheinlichkeit, dass

1. keiner der $6$ Äpfel eine Druckstelle hat,
2. genau einer eine Druckstelle hat.

#### Hinweis

Ziehen ohne Zurücklegen: günstige Auswahlen durch alle Auswahlen, mit Binomialkoeffizienten.

#### Lösungsweg

Alle Auswahlen: $\binom{20}{6} = 38760$.

1. $\dfrac{\binom{16}{6}}{\binom{20}{6}} = \dfrac{8008}{38760} \approx 0{,}2066$
2. $\dfrac{\binom{4}{1}\binom{16}{5}}{\binom{20}{6}} = \dfrac{4 \cdot 4368}{38760} \approx 0{,}4508$

#### Ergebnis

1. $\approx 0{,}2066$ 2. $\approx 0{,}4508$

<!-- pruefen: P_keiner = 0,2066 -->
<!-- pruefen: P_einer = 0,4508 -->

### d) Prognoseintervall · 5 BE {#d .abi}

Erfahrungsgemäß haben $8\,\%$ aller Äpfel eine Druckstelle. Bestimme das $95\,\%$-Prognoseintervall für die Anzahl der Äpfel mit Druckstelle unter $400$ Äpfeln.

#### Hinweis

$\mu = np$, $\sigma = \sqrt{np(1-p)}$, Intervall $[\mu - 1{,}96\sigma;\ \mu + 1{,}96\sigma]$, nach innen runden. Prüfe die Laplace-Bedingung $\sigma > 3$.

#### Lösungsweg

$\mu = 32$, $\sigma = \sqrt{400 \cdot 0{,}08 \cdot 0{,}92} = \sqrt{29{,}44} \approx 5{,}43 > 3$.

$$\begin{aligned}
&[32 - 1{,}96 \cdot 5{,}43;\ 32 + 1{,}96 \cdot 5{,}43] \\
&\approx [21{,}37;\ 42{,}63]
\end{aligned}$$

#### Ergebnis

Mit etwa $95\,\%$ Wahrscheinlichkeit haben zwischen $22$ und $42$ der $400$ Äpfel eine Druckstelle.

<!-- pruefen: unten = 22 -->
<!-- pruefen: oben = 42 -->

### e) Wenige Druckstellen · 3 BE {#e .abi}

Berechne die Wahrscheinlichkeit, dass unter $50$ Äpfeln höchstens $2$ eine Druckstelle haben.

#### Hinweis

$Y \sim B(50;\,0{,}08)$, gesucht $P(Y \le 2)$.

#### Lösungsweg

$$\begin{aligned}
P(Y \le 2) &= \sum_{i=0}^{2} \binom{50}{i}\,0{,}08^i\,0{,}92^{50-i} \\
&\approx 0{,}2260
\end{aligned}$$

#### Ergebnis

$P(Y \le 2) \approx 0{,}2260$.

<!-- pruefen: P = 0,2260 -->

### f) Schorf schätzen · 6 BE {#f .abi}

Bei einer Stichprobe von $500$ Äpfeln einer neuen Sorte haben $60$ Schorf. Bestimme ein $95\,\%$-Konfidenzintervall für den Anteil $p$ der Äpfel mit Schorf (Näherung mit $h$) und beurteile die Aussage des Züchters „höchstens $10\,\%$ haben Schorf“.

#### Hinweis

$h = \tfrac{60}{500}$, Intervall $\left[h - 1{,}96\sqrt{\tfrac{h(1-h)}{n}};\ h + 1{,}96\sqrt{\tfrac{h(1-h)}{n}}\right]$.

#### Lösungsweg

$h = 0{,}12$, $\sqrt{\tfrac{0{,}12 \cdot 0{,}88}{500}} \approx 0{,}01453$.

$$\begin{aligned}
&[0{,}12 - 0{,}0285;\ 0{,}12 + 0{,}0285] \\
&\approx [0{,}0915;\ 0{,}1485]
\end{aligned}$$

$10\,\%$ liegt im Intervall – die Aussage ist mit der Stichprobe verträglich, aber ein Anteil bis knapp $15\,\%$ ebenfalls.

#### Ergebnis

Konfidenzintervall $\approx [0{,}0915;\ 0{,}1485]$. Die Aussage des Züchters wird durch die Stichprobe nicht widerlegt, aber auch nicht bestätigt.

<!-- pruefen: unten = 0,0915 -->
<!-- pruefen: oben = 0,1485 -->
<!-- pruefen: verträglich = ja -->
