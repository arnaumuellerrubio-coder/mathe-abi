---
titel: Flächen berechnen
untertitel: Flächen zwischen Graph und x-Achse und zwischen zwei Graphen
stichworte: Flächeninhalt, Fläche unter Graph, Fläche zwischen Graph und x-Achse, Fläche zwischen zwei Graphen, Differenzfunktion, Schnittstellen, Nullstellen, Betrag, Integral, Tangente, Parameter, Q1.2, Integralrechnung
---

## Worum geht's {#worum}

Das Integral rechnet Flächen **unter** der $x$-Achse negativ. Ein **Flächeninhalt** ist aber nie negativ. Sobald der Graph die Achse kreuzt, darf man deshalb nicht einfach „von links nach rechts“ integrieren.

**Die Lösung:** an den Nullstellen aufteilen, jedes Stück einzeln integrieren und die **Beträge** addieren.

Bei der Fläche **zwischen zwei Graphen** ist es dasselbe – nur mit der **Differenzfunktion** $d(x) = f(x) - g(x)$. Wo $d$ seine Nullstellen hat, schneiden sich die Graphen.

> **Typischer Fehler:** $\int_{-2}^{2} (x^3 - 4x)\,\mathrm{d}x = 0$ als Fläche angeben. Die Fläche ist natürlich nicht $0$ – die Teile über und unter der Achse heben sich nur in der Bilanz auf.

**Faustregel:** Bevor du integrierst, mach immer eine Skizze oder bestimme die Nullstellen bzw. Schnittstellen. Erst dann weißt du, wo du aufteilen musst.

## Definitionen und Formeln {#formeln .formeln}

**Fläche zwischen Graph und $x$-Achse** über $[a;b]$:

1. Nullstellen von $f$ in $[a;b]$ bestimmen: $x_1 < x_2 < \dots$
2. Integral über jedes Teilstück berechnen.
3. Beträge addieren:

$$A = \left|\int_a^{x_1} f(x)\,\mathrm{d}x\right| + \left|\int_{x_1}^{x_2} f(x)\,\mathrm{d}x\right| + \dots$$

**Fläche zwischen zwei Graphen:**

1. Differenzfunktion $d(x) = f(x) - g(x)$ bilden.
2. Schnittstellen: $d(x) = 0$ lösen.
3. Zwischen benachbarten Schnittstellen integrieren und die Beträge addieren:

$$\begin{aligned} A = {} & \left|\int_{x_1}^{x_2} \big(f(x) - g(x)\big)\,\mathrm{d}x\right| \\ & + \left|\int_{x_2}^{x_3} \big(f(x) - g(x)\big)\,\mathrm{d}x\right| + \dots \end{aligned}$$

Ob $f$ oder $g$ oben liegt, ist dabei egal – der Betrag macht das Ergebnis positiv. Wenn du weißt, welcher Graph oben liegt, kannst du auch direkt „oben minus unten“ integrieren.

**Lage der Graphen ist egal:** Es zählt nur der Abstand $f(x) - g(x)$. Ob die Fläche über oder unter der $x$-Achse liegt oder sie schneidet, spielt keine Rolle.

## Beispiel: Integral null, Fläche nicht {#beispiel .beispiel}

**Aufgabe:** Berechne $\displaystyle\int_0^3 (x^2 - 2x)\,\mathrm{d}x$ und den Inhalt der Fläche, die der Graph von $f(x) = x^2 - 2x$ über $[0;3]$ mit der $x$-Achse einschließt.

**Schritt 1: Nullstellen.** $x^2 - 2x = x(x - 2) = 0$ ergibt $x = 0$ und $x = 2$. In $[0;3]$ muss bei $x = 2$ aufgeteilt werden.

**Schritt 2: Stammfunktion** $F(x) = \frac{1}{3}x^3 - x^2$ mit $F(0) = 0$, $F(2) = -\frac{4}{3}$, $F(3) = 0$.

**Schritt 3: Teilintegrale.**

$$\begin{aligned} \int_0^2 f(x)\,\mathrm{d}x &= -\tfrac{4}{3} - 0 = -\tfrac{4}{3} \\ \int_2^3 f(x)\,\mathrm{d}x &= 0 - \left(-\tfrac{4}{3}\right) = \tfrac{4}{3} \end{aligned}$$

**Schritt 4: Vergleich.** Das Integral über $[0;3]$ ist die Bilanz:

$$-\tfrac{4}{3} + \tfrac{4}{3} = 0$$

Der Flächeninhalt ist die Summe der Beträge:

$$A = \tfrac{4}{3} + \tfrac{4}{3} = \tfrac{8}{3} \approx 2{,}67$$

```graph
f(x) = x^2 - 2x
x: -0,5 .. 3,5
y: -1,5 .. 3,5
flaeche: f, 0 .. 3 | vorzeichen
```

<!-- pruefen: integral = 0 -->
<!-- pruefen: A = 8/3 -->

## Aufgaben {#aufgaben}

### Fläche unter einer Parabel {#parabel .basis}

Der Graph von $f(x) = -x^2 + 4$ schließt mit der $x$-Achse eine Fläche ein. Berechne ihren Inhalt.

```graph
f(x) = -x^2 + 4
x: -3 .. 3
y: -1 .. 5
flaeche: f, -2 .. 2
```

#### Hinweis

„Schließt mit der $x$-Achse ein“: Die Grenzen sind die Nullstellen. Die Fläche liegt komplett oberhalb der Achse. Achsensymmetrie spart Rechenarbeit.

#### Lösungsweg

Nullstellen: $-x^2 + 4 = 0$ ergibt $x = \pm 2$. Der Graph ist achsensymmetrisch:

$$\begin{aligned} A &= 2\int_0^2 (-x^2 + 4)\,\mathrm{d}x \\ &= 2\Big[-\tfrac{1}{3}x^3 + 4x\Big]_0^2 \\ &= 2\left(-\tfrac{8}{3} + 8\right) = \tfrac{32}{3} \end{aligned}$$

#### Ergebnis

$A = \frac{32}{3} \approx 10{,}67$

<!-- pruefen: A = 32/3 -->

### Graph kreuzt die Achse {#kreuzt .basis}

Gegeben ist $f(x) = x^2 - 1$.

**a)** Berechne $\displaystyle\int_0^2 f(x)\,\mathrm{d}x$.

**b)** Berechne den Inhalt der Fläche zwischen dem Graphen von $f$ und der $x$-Achse über dem Intervall $[0;2]$.

#### Hinweis

Für b): Wo liegt in $[0;2]$ eine Nullstelle? Dort aufteilen und die Beträge addieren.

#### Lösungsweg

$F(x) = \frac{1}{3}x^3 - x$ mit $F(0) = 0$, $F(1) = -\frac{2}{3}$, $F(2) = \frac{2}{3}$.

**a)** $F(2) - F(0) = \frac{2}{3}$

**b)** Nullstelle bei $x = 1$.

$$\begin{aligned} \int_0^1 f(x)\,\mathrm{d}x &= -\tfrac{2}{3} \\ \int_1^2 f(x)\,\mathrm{d}x &= \tfrac{2}{3} - \left(-\tfrac{2}{3}\right) = \tfrac{4}{3} \\ A &= \tfrac{2}{3} + \tfrac{4}{3} = 2 \end{aligned}$$

#### Ergebnis

**a)** $\frac{2}{3}$
**b)** $A = 2$

<!-- pruefen: integral = 2/3 -->
<!-- pruefen: A = 2 -->

### Zwischen Parabel und Gerade {#parabel-gerade .mittel}

Gegeben sind $f(x) = x^2$ und $g(x) = x + 2$.

**a)** Bestimme die Schnittstellen der beiden Graphen.

**b)** Berechne den Inhalt der Fläche, die die beiden Graphen einschließen.

```graph
f(x) = x^2
g(x) = x + 2
x: -2 .. 3
y: -0,5 .. 5,5
flaeche: g, f, -1 .. 2
```

#### Hinweis

Gleichsetzen: $x^2 = x + 2$. Zwischen den Schnittstellen liegt die Gerade oben – integriere also $g(x) - f(x)$.

#### Lösungsweg

**a)** $x^2 - x - 2 = 0$, also $(x + 1)(x - 2) = 0$: $x_1 = -1$, $x_2 = 2$.

**b)** Differenzfunktion $d(x) = g(x) - f(x) = -x^2 + x + 2$, Stammfunktion $D(x) = -\frac{1}{3}x^3 + \frac{1}{2}x^2 + 2x$.

$$\begin{aligned} D(2) &= -\tfrac{8}{3} + 2 + 4 = \tfrac{10}{3} \\ D(-1) &= \tfrac{1}{3} + \tfrac{1}{2} - 2 = -\tfrac{7}{6} \\ A &= \tfrac{10}{3} + \tfrac{7}{6} = \tfrac{27}{6} = \tfrac{9}{2} \end{aligned}$$

#### Ergebnis

**a)** $x_1 = -1$, $x_2 = 2$
**b)** $A = \frac{9}{2} = 4{,}5$

<!-- pruefen: x1 = -1 -->
<!-- pruefen: x2 = 2 -->
<!-- pruefen: A = 9/2 -->

### Drei Schnittpunkte {#drei-schnitte .mittel}

Die Graphen von $f(x) = x^3$ und $g(x) = x$ schließen zwei Flächenstücke ein.

**a)** Lisa rechnet $\displaystyle\int_{-1}^{1} (x^3 - x)\,\mathrm{d}x$. Was kommt heraus, und warum ist das nicht der Flächeninhalt?

**b)** Berechne den Gesamtinhalt der beiden Flächenstücke.

```graph
f(x) = x^3
g(x) = x
x: -1,6 .. 1,6
y: -1,6 .. 1,6
flaeche: f, g, -1 .. 1 | vorzeichen
```

#### Hinweis

Schnittstellen: $x^3 = x$, also $x(x^2 - 1) = 0$. Es gibt drei. Zwischen $-1$ und $0$ liegt ein anderer Graph oben als zwischen $0$ und $1$.

#### Lösungsweg

**a)** $x^3 - x$ ist punktsymmetrisch, also ist das Integral über $[-1;1]$ gleich $0$. Die beiden Flächenstücke sind gleich groß, gehen aber mit verschiedenen Vorzeichen in die Bilanz ein.

**b)** Schnittstellen $-1$, $0$, $1$. Wegen der Symmetrie sind beide Stücke gleich groß. Auf $[0;1]$ liegt $g$ oben (z. B. $g(0{,}5) = 0{,}5 > 0{,}125 = f(0{,}5)$):

$$\begin{aligned} A &= 2\int_0^1 (x - x^3)\,\mathrm{d}x \\ &= 2\Big[\tfrac{1}{2}x^2 - \tfrac{1}{4}x^4\Big]_0^1 \\ &= 2 \cdot \tfrac{1}{4} = \tfrac{1}{2} \end{aligned}$$

#### Ergebnis

**a)** Das Integral ist $0$, weil sich die beiden gleich großen Flächen in der Bilanz aufheben.
**b)** $A = \frac{1}{2}$

<!-- pruefen: integral = 0 -->
<!-- pruefen: A = 1/2 -->

### Fläche mit Parameter {#parameter .mittel}

Für $a > 0$ ist $f_a(x) = ax - x^2$ gegeben.

**a)** Zeige, dass der Graph von $f_a$ mit der $x$-Achse eine Fläche vom Inhalt $A(a) = \frac{a^3}{6}$ einschließt.

**b)** Berechne $A(3)$.

**c)** Bestimme $a$ so, dass die Fläche den Inhalt $36$ hat.

#### Hinweis

Nullstellen: $x(a - x) = 0$. Dazwischen ist $f_a$ positiv (nach unten geöffnete Parabel). Beim Integrieren ist $a$ eine feste Zahl.

#### Lösungsweg

**a)** Nullstellen $0$ und $a$.

$$\begin{aligned} A(a) &= \int_0^a (ax - x^2)\,\mathrm{d}x = \Big[\tfrac{a}{2}x^2 - \tfrac{1}{3}x^3\Big]_0^a \\ &= \tfrac{a^3}{2} - \tfrac{a^3}{3} = \tfrac{a^3}{6} \end{aligned}$$

**b)** $A(3) = \frac{27}{6} = \frac{9}{2}$

**c)** $\frac{a^3}{6} = 36$, also $a^3 = 216$ und $a = 6$.

#### Ergebnis

**a)** $A(a) = \frac{a^3}{6}$
**b)** $A(3) = \frac{9}{2} = 4{,}5$
**c)** $a = 6$

<!-- pruefen: A(3) = 9/2 -->
<!-- pruefen: a = 6 -->

### Wer liegt oben? {#wer-oben .abi}

Gegeben sind $f(x) = x^3 - 2x^2$ und $g(x) = x^2 - 2x$.

**a)** Bestimme die Schnittstellen der Graphen.

**b)** Gib für jedes Teilintervall an, welcher Graph oben liegt.

**c)** Berechne den Inhalt der eingeschlossenen Fläche.

#### Hinweis

$f(x) - g(x) = x^3 - 3x^2 + 2x$. Klammere $x$ aus und faktorisiere den Rest.

#### Hinweis

Für b): Setze eine Zahl aus jedem Teilintervall in $d(x) = f(x) - g(x)$ ein. Ist $d > 0$, liegt $f$ oben.

#### Lösungsweg

**a)** $d(x) = x^3 - 3x^2 + 2x = x(x - 1)(x - 2)$, Schnittstellen $0$, $1$, $2$.

**b)** $d(0{,}5) = 0{,}5 \cdot (-0{,}5) \cdot (-1{,}5) = 0{,}375 > 0$: Auf $[0;1]$ liegt $f$ oben. $d(1{,}5) = 1{,}5 \cdot 0{,}5 \cdot (-0{,}5) = -0{,}375 < 0$: Auf $[1;2]$ liegt $g$ oben.

**c)** $D(x) = \frac{1}{4}x^4 - x^3 + x^2$ mit $D(0) = 0$, $D(1) = \frac{1}{4}$, $D(2) = 4 - 8 + 4 = 0$.

$$\begin{aligned} \int_0^1 d(x)\,\mathrm{d}x &= \tfrac{1}{4} \\ \int_1^2 d(x)\,\mathrm{d}x &= 0 - \tfrac{1}{4} = -\tfrac{1}{4} \\ A &= \tfrac{1}{4} + \tfrac{1}{4} = \tfrac{1}{2} \end{aligned}$$

```graph
f(x) = x^3 - 2x^2
g(x) = x^2 - 2x
x: -0,5 .. 2,6
y: -1,6 .. 1,5
flaeche: f, g, 0 .. 2 | vorzeichen
```

#### Ergebnis

**a)** $x = 0$, $x = 1$, $x = 2$
**b)** Auf $[0;1]$ liegt $f$ oben, auf $[1;2]$ liegt $g$ oben.
**c)** $A = \frac{1}{2}$

<!-- pruefen: f_oben_01 = ja -->
<!-- pruefen: f_oben_12 = nein -->
<!-- pruefen: A = 1/2 -->

### Fläche zwischen Graph und Tangente {#tangente .abi}

Gegeben ist $f(x) = x^2$.

**a)** Bestimme die Gleichung der Tangente $t$ an den Graphen von $f$ im Punkt $P(1 \mid 1)$.

**b)** Der Graph von $f$, die Tangente $t$ und die $y$-Achse schließen eine Fläche ein. Berechne ihren Inhalt.

#### Hinweis

Tangente: $t(x) = f'(1) \cdot (x - 1) + f(1)$. Die Fläche reicht von der $y$-Achse ($x = 0$) bis zum Berührpunkt ($x = 1$); die Parabel liegt oberhalb der Tangente.

#### Lösungsweg

**a)** $f'(x) = 2x$, also $f'(1) = 2$ und

$$t(x) = 2(x - 1) + 1 = 2x - 1$$

**b)** Differenz: $f(x) - t(x) = x^2 - 2x + 1 = (x - 1)^2 \ge 0$.

$$\begin{aligned} A &= \int_0^1 (x^2 - 2x + 1)\,\mathrm{d}x \\ &= \Big[\tfrac{1}{3}x^3 - x^2 + x\Big]_0^1 = \tfrac{1}{3} \end{aligned}$$

```graph
f(x) = x^2
t(x) = 2x - 1
x: -0,5 .. 2
y: -1,5 .. 3
flaeche: f, t, 0 .. 1
punkte: P(1|1)
```

#### Ergebnis

**a)** $t(x) = 2x - 1$
**b)** $A = \frac{1}{3}$

<!-- pruefen: m = 2 -->
<!-- pruefen: b = -1 -->
<!-- pruefen: A = 1/3 -->
