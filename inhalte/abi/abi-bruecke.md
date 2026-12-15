---
titel: Ein Tunnel unter der Bahn
untertitel: Parabel aufstellen, Flächen, optimales Fenster und Steigungswinkel
sachgebiet: analysis
teil: B
hilfsmittel: WTR
be: 28
zeit: ca. 55 min
themen: rekonstruktion, extremwertprobleme, flaechen, bestimmtes-integral, ableitungsregeln-grundlagen, kurvendiskussion, aenderungsrate-ableitung
stichworte: Abi, Abituraufgabe, Brücke, Parabel, Steckbrief, Rekonstruktion, Extremwertproblem, Rechteck, Fläche zwischen Graphen, Steigungswinkel
---

## Material {#material}

Ein Fußgängertunnel unter einer Bahnstrecke hat einen parabelförmigen Querschnitt. Im Koordinatensystem ist der Boden die $x$-Achse; $1$ Längeneinheit entspricht $1$ Meter. Der Bogen setzt bei $x = -10$ und $x = 10$ auf dem Boden auf und ist in der Mitte $5$ m hoch.

## Aufgaben

### a) Funktionsgleichung des Bogens · 4 BE {#a .abi}

Bestimme eine Gleichung der Parabel $f$, die den Bogen beschreibt.

#### Hinweis

Der Bogen ist symmetrisch zur $y$-Achse: Ansatz $f(x) = ax^2 + c$.

#### Lösungsweg

Scheitel $(0 \mid 5)$ liefert $c = 5$. Aus $f(10) = 0$ folgt $100a + 5 = 0$, also $a = -0{,}05$.

```graph
f(x) = -0,05x^2 + 5 | [-10; 10]
x: -11 .. 11
y: -1 .. 7
punkte: S(0|5); (-10|0); (10|0)
```

#### Ergebnis

$f(x) = -0{,}05x^2 + 5$.

<!-- pruefen: a = -0,05 -->
<!-- pruefen: c = 5 -->

### b) Querschnittsfläche · 4 BE {#b .abi}

Berechne den Flächeninhalt des Tunnelquerschnitts.

#### Hinweis

Nutze die Symmetrie: $A = 2\displaystyle\int_0^{10} f(x)\,dx$.

#### Lösungsweg

$$\begin{aligned}
A &= 2\int_0^{10} \big(-0{,}05x^2 + 5\big)\,dx \\
&= 2\Big[-\tfrac{1}{60}x^3 + 5x\Big]_0^{10} \\
&= 2\left(-\tfrac{1000}{60} + 50\right) = \tfrac{200}{3}
\end{aligned}$$

#### Ergebnis

Der Querschnitt hat eine Fläche von $\tfrac{200}{3} \approx 66{,}67\,\text{m}^2$.

<!-- pruefen: A = 200/3 -->

### c) Steigungswinkel am Fuß · 4 BE {#c .abi}

Berechne, unter welchem Winkel der Bogen bei $x = 10$ auf den Boden trifft.

#### Hinweis

$\tan\alpha = |f'(10)|$.

#### Lösungsweg

$f'(x) = -0{,}1x$, also $f'(10) = -1$. $\tan\alpha = 1 \Rightarrow \alpha = 45^\circ$.

#### Ergebnis

Der Bogen trifft unter einem Winkel von $45^\circ$ auf den Boden.

<!-- pruefen: f'(10) = -1 -->
<!-- pruefen: alpha = 45 -->

### d) Größtes rechteckiges Tor · 8 BE {#d .abi}

In den Tunnel soll ein rechteckiges Tor eingebaut werden, dessen untere Ecken auf dem Boden und dessen obere Ecken auf dem Bogen liegen. Bestimme die Maße des Tores mit dem größten Flächeninhalt und gib an, welchen Anteil des Querschnitts es einnimmt.

#### Hinweis

Obere rechte Ecke $(u \mid f(u))$ mit $0 < u < 10$. Breite $2u$, Höhe $f(u)$.

#### Lösungsweg

$$\begin{aligned}
A(u) &= 2u \cdot f(u) = 10u - 0{,}1u^3 \\
A'(u) &= 10 - 0{,}3u^2 = 0 \\
u &= \sqrt{\tfrac{100}{3}} \approx 5{,}77
\end{aligned}$$

$A''(u) = -0{,}6u < 0$: Maximum. Am Rand ($u \to 0$, $u \to 10$) ist $A = 0$.

Breite $2u \approx 11{,}55$ m, Höhe $f(u) = 5 - \tfrac{0{,}05 \cdot 100}{3} = \tfrac{10}{3} \approx 3{,}33$ m.

$A_{\max} = 2u \cdot \tfrac{10}{3} \approx 38{,}49\,\text{m}^2$, Anteil $\dfrac{38{,}49}{66{,}67} \approx 57{,}7\,\%$.

#### Ergebnis

Das größte Tor ist etwa $11{,}55$ m breit und $\tfrac{10}{3} \approx 3{,}33$ m hoch. Es hat rund $38{,}49\,\text{m}^2$, das sind etwa $57{,}7\,\%$ des Querschnitts.

<!-- pruefen: u = 5,77 -->
<!-- pruefen: Hoehe = 10/3 -->
<!-- pruefen: A_max = 38,49 -->
<!-- pruefen: Anteil = 57,7 -->

### e) Fläche über einer Plattform · 8 BE {#e .abi}

Im Tunnel wird in $3$ m Höhe eine waagerechte Plattform eingezogen. Berechne den Flächeninhalt des Querschnitts oberhalb der Plattform.

#### Hinweis

Schnittstellen von $f$ mit $y = 3$ bestimmen, dann $\displaystyle\int (f(x) - 3)\,dx$ zwischen ihnen.

#### Lösungsweg

$-0{,}05x^2 + 5 = 3 \Rightarrow x^2 = 40 \Rightarrow x = \pm\sqrt{40} \approx \pm 6{,}32$.

$$\begin{aligned}
A &= 2\int_0^{\sqrt{40}} \big(2 - 0{,}05x^2\big)\,dx \\
&= 2\Big[2x - \tfrac{1}{60}x^3\Big]_0^{\sqrt{40}} \\
&= 2\sqrt{40}\left(2 - \tfrac{40}{60}\right) \\
&= \tfrac{8}{3}\sqrt{40} \approx 16{,}87
\end{aligned}$$

#### Ergebnis

Die Plattform reicht von $x \approx -6{,}32$ bis $x \approx 6{,}32$. Oberhalb liegen etwa $16{,}87\,\text{m}^2$.

<!-- pruefen: x_S = 6,32 -->
<!-- pruefen: A_oben = 16,87 -->
