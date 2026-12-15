---
titel: Drohnen über einem Hang
untertitel: Geraden und Ebenen im Sachzusammenhang – Spurpunkte, Geschwindigkeit, Aufprall, Winkel und Abstände
sachgebiet: geometrie
teil: B
hilfsmittel: WTR
be: 30
zeit: ca. 60 min
themen: ebenen, geraden, vektoren-grundlagen, lage-ebenen, skalarprodukt-winkel, abstaende, lage-geraden
stichworte: Abi, Abituraufgabe, Drohne, Hang, Ebene, Gerade, Spurpunkte, Durchstoßpunkt, Schnittwinkel, Abstand, windschief
---

## Material {#material}

Ein ebener Hang wird modellhaft durch die Ebene

$$E\colon x + 2y + 2z = 24$$

beschrieben. Eine Drohne fliegt geradlinig entlang

$$g\colon \vec x = \begin{pmatrix} 4 \\ 2 \\ 11 \end{pmatrix} + t\begin{pmatrix} 2 \\ -2 \\ -1 \end{pmatrix}$$

Dabei ist $t$ die Zeit in Sekunden nach Beobachtungsbeginn. $1$ Längeneinheit entspricht $10$ Metern.

## Aufgaben

### a) Spurpunkte des Hangs · 3 BE {#a .abi}

Bestimme die Schnittpunkte von $E$ mit den Koordinatenachsen.

#### Hinweis

Für den Schnittpunkt mit der $x$-Achse $y = z = 0$ setzen, entsprechend für die anderen Achsen.

#### Lösungsweg

$x = 24$, $2y = 24 \Rightarrow y = 12$, $2z = 24 \Rightarrow z = 12$.

#### Ergebnis

$S_x(24 \mid 0 \mid 0)$, $S_y(0 \mid 12 \mid 0)$, $S_z(0 \mid 0 \mid 12)$.

<!-- pruefen: S_x = 24 -->
<!-- pruefen: S_y = 12 -->
<!-- pruefen: S_z = 12 -->

### b) Geschwindigkeit und Höhe · 4 BE {#b .abi}

Berechne die Geschwindigkeit der Drohne in Metern pro Sekunde und ihren Abstand vom Hang zu Beginn der Beobachtung.

#### Hinweis

Geschwindigkeit = Länge des Richtungsvektors pro Sekunde. Abstand Punkt–Ebene mit der Hesseschen Normalform, $|\vec n| = 3$.

#### Lösungsweg

$\left|\begin{pmatrix} 2 \\ -2 \\ -1 \end{pmatrix}\right| = \sqrt{4 + 4 + 1} = 3$ LE pro Sekunde, also $30$ m/s.

$$d = \frac{|4 + 4 + 22 - 24|}{3} = \frac{6}{3} = 2$$

#### Ergebnis

Die Drohne fliegt mit $30$ m/s. Zu Beginn ist sie $2$ LE, also $20$ m, vom Hang entfernt.

<!-- pruefen: v = 30 -->
<!-- pruefen: d = 2 -->

### c) Aufprallpunkt · 4 BE {#c .abi}

Die Drohne fällt aus und fliegt ungebremst weiter. Bestimme, wann und wo sie auf den Hang trifft.

#### Hinweis

Die Koordinaten von $g$ in die Ebenengleichung einsetzen.

#### Lösungsweg

$$\begin{aligned}
(4 + 2t) + 2(2 - 2t) + 2(11 - t) &= 24 \\
30 - 4t &= 24 \\
t &= 1{,}5
\end{aligned}$$

Einsetzen: $D(7 \mid -1 \mid 9{,}5)$. Probe: $7 - 2 + 19 = 24$.

#### Ergebnis

Nach $1{,}5$ Sekunden trifft die Drohne im Punkt $D(7 \mid -1 \mid 9{,}5)$ auf.

<!-- pruefen: t_D = 1,5 -->
<!-- pruefen: D_z = 9,5 -->

### d) Aufprallwinkel · 3 BE {#d .abi}

Berechne den Winkel, unter dem die Flugbahn auf den Hang trifft.

#### Hinweis

Winkel Gerade–Ebene: $\sin\varphi = \dfrac{|\vec n \cdot \vec v|}{|\vec n|\,|\vec v|}$.

#### Lösungsweg

$\vec n \cdot \vec v = 2 - 4 - 2 = -4$, also $\sin\varphi = \dfrac{4}{3 \cdot 3} = \dfrac49$.

$\varphi \approx 26{,}39^\circ$.

#### Ergebnis

Die Drohne trifft unter etwa $26{,}39^\circ$ auf den Hang.

<!-- pruefen: phi = 26,39 -->

### e) Warnsignal · 4 BE {#e .abi}

Die Drohne sendet ein Warnsignal, sobald ihr Abstand zum Hang nur noch $10$ m beträgt. Bestimme Zeitpunkt und Position.

#### Hinweis

Abstand in Abhängigkeit von $t$: $d(t) = \dfrac{|30 - 4t - 24|}{3}$. $10$ m sind $1$ LE.

#### Lösungsweg

Vor dem Aufprall ist $6 - 4t > 0$:

$$\frac{6 - 4t}{3} = 1 \;\Rightarrow\; t = 0{,}75$$

Position: $(4 + 1{,}5 \mid 2 - 1{,}5 \mid 11 - 0{,}75) = (5{,}5 \mid 0{,}5 \mid 10{,}25)$.

#### Ergebnis

Nach $0{,}75$ Sekunden im Punkt $P(5{,}5 \mid 0{,}5 \mid 10{,}25)$.

<!-- pruefen: t_P = 0,75 -->
<!-- pruefen: P_z = 10,25 -->

### f) Zweite Drohne · 8 BE {#f .abi}

Eine zweite Drohne fliegt entlang

$$h\colon \vec x = \begin{pmatrix} 10 \\ 0 \\ 4 \end{pmatrix} + s\begin{pmatrix} 0 \\ 2 \\ 1 \end{pmatrix}$$

Zeige, dass sich die Flugbahnen nicht schneiden, und berechne ihren kleinsten Abstand in Metern.

#### Hinweis

Erst prüfen: parallel? Dann gleichsetzen. Für windschiefe Geraden: $d = \dfrac{|\overrightarrow{PQ} \cdot (\vec u \times \vec v)|}{|\vec u \times \vec v|}$.

#### Lösungsweg

Die Richtungen sind nicht parallel. Gleichsetzen:

$$\begin{aligned}
4 + 2t &= 10 &&\Rightarrow t = 3 \\
2 - 2t &= 2s &&\Rightarrow s = -2 \\
11 - t &= 4 + s &&\Rightarrow 8 \neq 2
\end{aligned}$$

Widerspruch, also windschief.

$$\vec u \times \vec v = \begin{pmatrix} 2 \\ -2 \\ -1 \end{pmatrix} \times \begin{pmatrix} 0 \\ 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ -2 \\ 4 \end{pmatrix}$$

$$d = \frac{\left|\begin{pmatrix} 6 \\ -2 \\ -7 \end{pmatrix} \cdot \begin{pmatrix} 0 \\ -2 \\ 4 \end{pmatrix}\right|}{\sqrt{20}} = \frac{24}{\sqrt{20}} \approx 5{,}37$$

#### Ergebnis

Die Bahnen sind windschief. Ihr kleinster Abstand beträgt etwa $5{,}37$ LE, also rund $53{,}7$ m.

<!-- pruefen: windschief = ja -->
<!-- pruefen: d = 5,37 -->
<!-- pruefen: d_m = 53,7 -->

### g) Landung der zweiten Drohne · 4 BE {#g .abi}

Untersuche, ob die zweite Drohne auf ihrer Bahn den Hang erreicht, und bestimme gegebenenfalls den Punkt.

#### Hinweis

$\vec n \cdot \vec v \neq 0$ bedeutet: Die Gerade ist nicht parallel zur Ebene.

#### Lösungsweg

$\vec n \cdot \vec v = 0 + 4 + 2 = 6 \neq 0$, also gibt es einen Schnittpunkt.

$$\begin{aligned}
10 + 2 \cdot 2s + 2(4 + s) &= 24 \\
18 + 6s &= 24 \;\Rightarrow\; s = 1
\end{aligned}$$

Punkt: $L(10 \mid 2 \mid 5)$. Probe: $10 + 4 + 10 = 24$.

#### Ergebnis

Ja, im Punkt $L(10 \mid 2 \mid 5)$ (bei $s = 1$).

<!-- pruefen: s_L = 1 -->
<!-- pruefen: L_z = 5 -->
