---
titel: Eine Schar kubischer Funktionen
untertitel: Wendepunkt, Integralbedingung, Tangente mit zweitem Schnittpunkt und Fläche
sachgebiet: analysis
teil: B
hilfsmittel: WTR
be: 30
zeit: ca. 60 min
themen: funktionenscharen, kurvendiskussion, kruemmung-wendepunkte, monotonie-extrempunkte, ableitungsregeln-grundlagen, bestimmtes-integral, stammfunktionen, flaechen
vorlage: 2025MerhoehtBAnalysisWTR1
stichworte: Abi, Abituraufgabe, Funktionenschar, Parameter, Wendepunkt, Tangente, Faktorisieren, Fläche zwischen Graphen
---

## Material {#material}

Betrachtet wird die Schar der in $\mathbb{R}$ definierten Funktionen

$$f_a(x) = x^3 - 3ax + 2a \qquad (a \in \mathbb{R})$$

```graph
f(x) = x^3 - 9x + 6
x: -4,5 .. 4,5
y: -25 .. 25
punkte: (0|6)
```

## Aufgaben

### a) Den abgebildeten Graphen zuordnen · 2 BE {#a .abi}

Der abgebildete Graph verläuft durch den Punkt $(0 \mid 6)$. Begründe, dass es der Graph von $f_3$ ist.

#### Hinweis

Setze $x = 0$ in $f_a$ ein.

#### Lösungsweg

$f_a(0) = 2a$. Aus $2a = 6$ folgt $a = 3$.

#### Ergebnis

$f_a(0) = 2a = 6$ liefert $a = 3$, also ist es der Graph von $f_3$.

<!-- pruefen: a = 3 -->

### b) Genau ein Wendepunkt · 4 BE {#b .abi}

Zeige rechnerisch, dass jeder Graph der Schar genau einen Wendepunkt hat, und gib seine Koordinaten an.

#### Hinweis

$f_a''(x) = 6x$ hat genau eine Nullstelle. Prüfe den Vorzeichenwechsel oder $f_a'''$.

#### Lösungsweg

$$\begin{aligned}
f_a'(x) &= 3x^2 - 3a \\
f_a''(x) &= 6x \\
f_a'''(x) &= 6
\end{aligned}$$

$f_a''(x) = 0$ nur für $x = 0$, und $f_a'''(0) = 6 \neq 0$ (bzw. $6x$ wechselt bei $0$ das Vorzeichen). Also gibt es genau eine Wendestelle. $f_a(0) = 2a$.

#### Ergebnis

Jeder Graph hat genau einen Wendepunkt $W_a(0 \mid 2a)$, unabhängig von $a$ immer auf der $y$-Achse. Für $f_3$ ist das $W(0 \mid 6)$.

<!-- pruefen: x_W = 0 -->
<!-- pruefen: y_W_3 = 6 -->

### c) Parameter aus einem Integral · 5 BE {#c .abi}

Bestimme den Wert von $a$, für den $\displaystyle\int_0^2 f_a(x)\,dx = 0$ gilt.

#### Hinweis

Stammfunktion $F_a(x) = \tfrac14 x^4 - \tfrac32 a x^2 + 2ax$, dann Grenzen einsetzen und nach $a$ auflösen.

#### Lösungsweg

$$\begin{aligned}
\int_0^2 f_a(x)\,dx &= \Big[\tfrac14 x^4 - \tfrac32 a x^2 + 2ax\Big]_0^2 \\
&= 4 - 6a + 4a = 4 - 2a
\end{aligned}$$

$4 - 2a = 0 \Rightarrow a = 2$.

#### Ergebnis

Für $a = 2$ ist das Integral null: Die Flächenanteile über und unter der $x$-Achse sind auf $[0; 2]$ gleich groß.

<!-- pruefen: a = 2 -->

### d) Extrempunkte von f₃ · 5 BE {#d .abi}

Im Folgenden ist $f = f_3$, also $f(x) = x^3 - 9x + 6$. Bestimme die Extrempunkte des Graphen von $f$.

#### Hinweis

$f'(x) = 3x^2 - 9 = 0$ liefert $x = \pm\sqrt3$. Prüfe den Vorzeichenwechsel von $f'$.

#### Lösungsweg

$f'(x) = 3(x^2 - 3)$ ist links von $-\sqrt3$ positiv, zwischen $-\sqrt3$ und $\sqrt3$ negativ und rechts von $\sqrt3$ wieder positiv.

$$\begin{aligned}
f(-\sqrt3) &= -3\sqrt3 + 9\sqrt3 + 6 = 6 + 6\sqrt3 \\
f(\sqrt3) &= 6 - 6\sqrt3
\end{aligned}$$

#### Ergebnis

Hochpunkt $H(-\sqrt3 \mid 6 + 6\sqrt3) \approx H(-1{,}73 \mid 16{,}39)$, Tiefpunkt $T(\sqrt3 \mid 6 - 6\sqrt3) \approx T(1{,}73 \mid -4{,}39)$.

<!-- pruefen: x_H = -1,73 -->
<!-- pruefen: y_H = 16,39 -->
<!-- pruefen: y_T = -4,39 -->

### e) Tangente mit zweitem Schnittpunkt · 7 BE {#e .abi}

Die Tangente $t$ an den Graphen von $f$ im Punkt $P(2 \mid f(2))$ hat die Gleichung $y = 3x - 10$.

Zeige durch Termumformung, dass $f(x) - (3x - 10) = (x - 2)^2(x + 4)$ gilt. Begründe damit, dass $t$ und der Graph von $f$ außer $P$ genau einen weiteren gemeinsamen Punkt $Q$ haben, und gib $Q$ an.

#### Hinweis

Multipliziere die rechte Seite aus. Gemeinsame Punkte gibt es genau dort, wo die Differenz null ist.

#### Lösungsweg

Links: $x^3 - 9x + 6 - 3x + 10 = x^3 - 12x + 16$.

$$\begin{aligned}
(x-2)^2(x+4) &= (x^2 - 4x + 4)(x + 4) \\
&= x^3 - 12x + 16
\end{aligned}$$

Die Differenz ist null für $x = 2$ (doppelt: dort berührt $t$ den Graphen) und für $x = -4$. Es gibt also genau einen weiteren Punkt:

$f(-4) = -64 + 36 + 6 = -22$, zur Kontrolle $t(-4) = -12 - 10 = -22$.

#### Ergebnis

Die Umformung stimmt. Neben $P(2 \mid -4)$ gibt es genau einen weiteren gemeinsamen Punkt $Q(-4 \mid -22)$.

<!-- pruefen: x_Q = -4 -->
<!-- pruefen: y_Q = -22 -->

### f) Fläche zwischen Graph und Tangente · 7 BE {#f .abi}

Berechne den Inhalt der Fläche, die der Graph von $f$ und die Tangente $t$ einschließen.

#### Hinweis

Integriere die Differenz aus e) von $-4$ bis $2$. Sie ist dort nicht negativ, weil $(x-2)^2 \ge 0$ und $x + 4 \ge 0$.

#### Lösungsweg

$$\begin{aligned}
A &= \int_{-4}^{2} \big(x^3 - 12x + 16\big)\,dx \\
&= \Big[\tfrac14 x^4 - 6x^2 + 16x\Big]_{-4}^{2} \\
&= (4 - 24 + 32) - (64 - 96 - 64) \\
&= 12 - (-96) = 108
\end{aligned}$$

#### Ergebnis

Die eingeschlossene Fläche hat den Inhalt $108$ Flächeneinheiten.

<!-- pruefen: A = 108 -->
