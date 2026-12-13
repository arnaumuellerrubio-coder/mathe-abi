---
titel: Bestimmtes Integral und Hauptsatz
untertitel: Orientierte Flächen mit Stammfunktionen berechnen
stichworte: bestimmtes Integral, Integral, Hauptsatz der Differential- und Integralrechnung, HDI, Integrationsgrenzen, orientierte Fläche, Flächenbilanz, Rechenregeln, Intervalladditivität, Symmetrie, Integralfunktion, Parameter im Integral, Q1.1, Integralrechnung
---

## Worum geht's {#worum}

Das **bestimmte Integral** $\int_a^b f(x)\,\mathrm{d}x$ misst die Fläche zwischen dem Graphen von $f$ und der $x$-Achse im Bereich von $x = a$ bis $x = b$ – aber **mit Vorzeichen**:

- Flächen **oberhalb** der $x$-Achse zählen **positiv**,
- Flächen **unterhalb** der $x$-Achse zählen **negativ**.

Man spricht deshalb von der **orientierten Fläche** oder der **Flächenbilanz**. Ist $f$ eine Änderungsrate (z. B. Zufluss pro Stunde), dann ist das Integral die **Gesamtänderung** des Bestands im Zeitraum von $a$ bis $b$.

Berechnet wird es fast immer mit dem **Hauptsatz**: Stammfunktion bilden, obere Grenze einsetzen, untere Grenze einsetzen, abziehen.

> **Typischer Fehler:** Integral und Flächeninhalt gleichsetzen. Liegt ein Teil des Graphen unter der $x$-Achse, ist das Integral **kleiner** als die Fläche – es kann sogar $0$ werden, obwohl Fläche da ist. Wie man echte Flächeninhalte berechnet, kommt im Block „Flächen berechnen“.

**Die Konstante $C$ ist hier egal:** Beim Abziehen $F(b) - F(a)$ fällt sie weg. Man nimmt deshalb immer die einfachste Stammfunktion mit $C = 0$.

## Definitionen und Formeln {#formeln .formeln}

**Hauptsatz der Differential- und Integralrechnung:** Ist $F$ eine Stammfunktion von $f$, dann gilt

$$\int_a^b f(x)\,\mathrm{d}x = \Big[F(x)\Big]_a^b = F(b) - F(a)$$

**Rechenregeln:**

- Faktorregel: $\displaystyle\int_a^b k \cdot f(x)\,\mathrm{d}x = k \cdot \int_a^b f(x)\,\mathrm{d}x$
- Summenregel: $\displaystyle\int_a^b \big(f(x) + g(x)\big)\,\mathrm{d}x = \int_a^b f(x)\,\mathrm{d}x + \int_a^b g(x)\,\mathrm{d}x$
- Intervalladditivität: $\displaystyle\int_a^b f(x)\,\mathrm{d}x + \int_b^c f(x)\,\mathrm{d}x = \int_a^c f(x)\,\mathrm{d}x$
- Grenzen vertauschen: $\displaystyle\int_b^a f(x)\,\mathrm{d}x = -\int_a^b f(x)\,\mathrm{d}x$
- Gleiche Grenzen: $\displaystyle\int_a^a f(x)\,\mathrm{d}x = 0$

**Symmetrie** (Integrationsbereich symmetrisch zu $0$):

- $f$ achsensymmetrisch (nur gerade Potenzen): $\displaystyle\int_{-a}^{a} f(x)\,\mathrm{d}x = 2\int_0^a f(x)\,\mathrm{d}x$
- $f$ punktsymmetrisch zum Ursprung (nur ungerade Potenzen): $\displaystyle\int_{-a}^{a} f(x)\,\mathrm{d}x = 0$

**Integralfunktion:** Hält man die untere Grenze fest und lässt die obere wandern, erhält man eine Funktion:

$$I_a(x) = \int_a^x f(t)\,\mathrm{d}t$$

Es gilt $I_a(a) = 0$ und $I_a'(x) = f(x)$ – jede Integralfunktion ist also eine Stammfunktion von $f$.

## Beispiel: ein Integral mit dem Hauptsatz {#beispiel .beispiel}

**Aufgabe:** Berechne $\displaystyle\int_1^3 (x^2 - 2x + 2)\,\mathrm{d}x$.

**Schritt 1: Stammfunktion** (mit $C = 0$):

$$F(x) = \frac{1}{3}x^3 - x^2 + 2x$$

**Schritt 2: Grenzen einsetzen.** Erst oben, dann unten:

$$\begin{aligned} F(3) &= 9 - 9 + 6 = 6 \\ F(1) &= \tfrac{1}{3} - 1 + 2 = \tfrac{4}{3} \end{aligned}$$

**Schritt 3: Abziehen.**

$$\int_1^3 (x^2 - 2x + 2)\,\mathrm{d}x = 6 - \frac{4}{3} = \frac{14}{3} \approx 4{,}67$$

Der Graph liegt im ganzen Bereich oberhalb der $x$-Achse (sein Tiefpunkt ist $(1 \mid 1)$). Hier ist das Integral also wirklich der Flächeninhalt der markierten Fläche.

```graph
f(x) = x^2 - 2x + 2
x: -0,5 .. 3,5
y: -0,5 .. 6
flaeche: f, 1 .. 3
```

<!-- pruefen: integral = 14/3 -->

## Aufgaben {#aufgaben}

### Integrale mit dem Hauptsatz {#hauptsatz .basis}

Berechne.

**a)** $\displaystyle\int_0^2 3x^2\,\mathrm{d}x$
**b)** $\displaystyle\int_1^4 (2x + 1)\,\mathrm{d}x$
**c)** $\displaystyle\int_{-1}^2 (x^3 - x)\,\mathrm{d}x$

#### Hinweis

Stammfunktion bilden, dann $F(\text{oben}) - F(\text{unten})$. Bei negativen Grenzen Klammern setzen: $(-1)^4 = 1$.

#### Lösungsweg

**a)** $\Big[x^3\Big]_0^2 = 8 - 0 = 8$

**b)** $\Big[x^2 + x\Big]_1^4 = (16 + 4) - (1 + 1) = 18$

**c)** $F(x) = \frac{1}{4}x^4 - \frac{1}{2}x^2$

$$\begin{aligned} F(2) &= 4 - 2 = 2 \\ F(-1) &= \tfrac{1}{4} - \tfrac{1}{2} = -\tfrac{1}{4} \\ F(2) - F(-1) &= 2 + \tfrac{1}{4} = \tfrac{9}{4} \end{aligned}$$

#### Ergebnis

**a)** $8$
**b)** $18$
**c)** $\frac{9}{4} = 2{,}25$

<!-- pruefen: a = 8 -->
<!-- pruefen: b = 18 -->
<!-- pruefen: c = 9/4 -->

### Orientierte Fläche an einer Geraden {#gerade .basis}

Gegeben ist $f(x) = x - 1$.

```graph
f(x) = x - 1
x: -0,5 .. 3,5
y: -1,5 .. 2,5
flaeche: f, 0 .. 3 | vorzeichen
```

**a)** Berechne $\displaystyle\int_0^3 (x - 1)\,\mathrm{d}x$ ohne Stammfunktion, nur mit Dreiecksflächen.

**b)** Bestätige das Ergebnis mit dem Hauptsatz.

**c)** Bestimme $b > 0$ so, dass $\displaystyle\int_0^b (x - 1)\,\mathrm{d}x = 0$ ist, und erkläre am Graphen, warum das möglich ist.

#### Hinweis

Zwischen $0$ und $1$ liegt ein Dreieck **unter** der Achse (zählt negativ), zwischen $1$ und $3$ eins **darüber**. Dreiecksfläche: $\frac{1}{2} \cdot \text{Grundseite} \cdot \text{Höhe}$.

#### Lösungsweg

**a)** Unteres Dreieck: Grundseite $1$, Höhe $1$, also $\frac{1}{2}$, zählt negativ. Oberes Dreieck: Grundseite $2$, Höhe $f(3) = 2$, also $2$.

$$\int_0^3 (x - 1)\,\mathrm{d}x = -\frac{1}{2} + 2 = \frac{3}{2}$$

**b)** $\Big[\frac{1}{2}x^2 - x\Big]_0^3 = \frac{9}{2} - 3 - 0 = \frac{3}{2}$ ✓

**c)**

$$\begin{aligned} \tfrac{1}{2}b^2 - b &= 0 \\ b\left(\tfrac{1}{2}b - 1\right) &= 0 \end{aligned}$$

Wegen $b > 0$ ist $b = 2$. Am Graphen: Von $0$ bis $1$ liegt ein Dreieck mit Fläche $\frac{1}{2}$ unter der Achse, von $1$ bis $2$ ein gleich großes darüber. Die beiden heben sich in der Bilanz auf.

#### Ergebnis

**a)** und **b)** $\frac{3}{2}$
**c)** $b = 2$

<!-- pruefen: integral = 3/2 -->
<!-- pruefen: b = 2 -->

### Rechenregeln anwenden {#rechenregeln .mittel}

Von zwei Funktionen $f$ und $g$ ist bekannt:

$$\begin{aligned} \int_0^2 f(x)\,\mathrm{d}x &= 5 \\ \int_2^5 f(x)\,\mathrm{d}x &= -3 \\ \int_0^2 g(x)\,\mathrm{d}x &= 4 \end{aligned}$$

Berechne, ohne $f$ und $g$ zu kennen:

**a)** $\displaystyle\int_0^5 f(x)\,\mathrm{d}x$
**b)** $\displaystyle\int_2^0 f(x)\,\mathrm{d}x$
**c)** $\displaystyle\int_0^2 \big(2f(x) - 3g(x)\big)\,\mathrm{d}x$
**d)** $\displaystyle\int_5^5 f(x)\,\mathrm{d}x$

#### Hinweis

a) Intervalle aneinanderhängen. b) Grenzen vertauscht – was passiert mit dem Vorzeichen? c) Faktor- und Summenregel.

#### Lösungsweg

**a)** $\displaystyle\int_0^5 f = \int_0^2 f + \int_2^5 f = 5 + (-3) = 2$

**b)** $\displaystyle\int_2^0 f = -\int_0^2 f = -5$

**c)** $\displaystyle 2\int_0^2 f - 3\int_0^2 g = 2 \cdot 5 - 3 \cdot 4 = 10 - 12 = -2$

**d)** Gleiche Grenzen: Die Fläche hat die Breite $0$, also $0$.

#### Ergebnis

**a)** $2$
**b)** $-5$
**c)** $-2$
**d)** $0$

<!-- pruefen: a = 2 -->
<!-- pruefen: b = -5 -->
<!-- pruefen: c = -2 -->
<!-- pruefen: d = 0 -->

### Symmetrie ausnutzen {#symmetrie .mittel}

Berechne möglichst geschickt.

**a)** $\displaystyle\int_{-2}^{2} (x^3 - 4x)\,\mathrm{d}x$
**b)** $\displaystyle\int_{-3}^{3} (x^2 + 1)\,\mathrm{d}x$
**c)** $\displaystyle\int_{-1}^{1} (x^5 + 3x^2)\,\mathrm{d}x$

#### Hinweis

Schau dir die Exponenten an: nur ungerade → punktsymmetrisch → Integral über $[-a;a]$ ist $0$. Nur gerade (eine Zahl zählt als $x^0$) → achsensymmetrisch → doppeltes Integral über $[0;a]$. Bei c) die Summe aufteilen.

#### Lösungsweg

**a)** $x^3 - 4x$ hat nur ungerade Potenzen, der Graph ist punktsymmetrisch zum Ursprung. Die Flächen links und rechts heben sich auf:

$$\int_{-2}^{2} (x^3 - 4x)\,\mathrm{d}x = 0$$

**b)** Nur gerade Potenzen, also achsensymmetrisch:

$$\begin{aligned} 2\int_0^3 (x^2 + 1)\,\mathrm{d}x &= 2\Big[\tfrac{1}{3}x^3 + x\Big]_0^3 \\ &= 2 \cdot (9 + 3) = 24 \end{aligned}$$

**c)** Aufteilen: $\int_{-1}^{1} x^5\,\mathrm{d}x = 0$ (ungerade) und

$$\int_{-1}^{1} 3x^2\,\mathrm{d}x = 2\Big[x^3\Big]_0^1 = 2$$

```graph
f(x) = x^3 - 4x
x: -2,5 .. 2,5
y: -4 .. 4
flaeche: f, -2 .. 2 | vorzeichen
```

#### Ergebnis

**a)** $0$
**b)** $24$
**c)** $2$

<!-- pruefen: a = 0 -->
<!-- pruefen: b = 24 -->
<!-- pruefen: c = 2 -->

### Wurzeln und Brüche im Integral {#potenzen .mittel}

Berechne.

**a)** $\displaystyle\int_1^4 \sqrt{x}\,\mathrm{d}x$
**b)** $\displaystyle\int_1^2 \frac{1}{x^2}\,\mathrm{d}x$
**c)** $\displaystyle\int_1^3 \frac{x^2 + 1}{x^2}\,\mathrm{d}x$

#### Hinweis

Als Potenz schreiben: $\sqrt{x} = x^{\frac{1}{2}}$, $\frac{1}{x^2} = x^{-2}$. Bei c) zuerst den Bruch aufteilen: $\frac{x^2 + 1}{x^2} = 1 + \frac{1}{x^2}$.

#### Lösungsweg

**a)** Stammfunktion $\frac{2}{3}x^{\frac{3}{2}} = \frac{2}{3}\sqrt{x}^{\,3}$. Mit $\sqrt{4}^{\,3} = 8$ und $\sqrt{1}^{\,3} = 1$:

$$\frac{2}{3} \cdot 8 - \frac{2}{3} \cdot 1 = \frac{14}{3}$$

**b)** Stammfunktion $-\frac{1}{x}$:

$$\Big[-\tfrac{1}{x}\Big]_1^2 = -\tfrac{1}{2} - (-1) = \tfrac{1}{2}$$

**c)** $f(x) = 1 + x^{-2}$, Stammfunktion $x - \frac{1}{x}$:

$$\begin{aligned} \Big[x - \tfrac{1}{x}\Big]_1^3 &= \left(3 - \tfrac{1}{3}\right) - (1 - 1) \\ &= \tfrac{8}{3} \end{aligned}$$

#### Ergebnis

**a)** $\frac{14}{3} \approx 4{,}67$
**b)** $\frac{1}{2}$
**c)** $\frac{8}{3} \approx 2{,}67$

<!-- pruefen: a = 14/3 -->
<!-- pruefen: b = 1/2 -->
<!-- pruefen: c = 8/3 -->

### Grenzen und Parameter bestimmen {#parameter .abi}

**a)** Bestimme $k > 0$ so, dass $\displaystyle\int_0^k x^2\,\mathrm{d}x = 9$ ist.

**b)** Bestimme $a$ so, dass $\displaystyle\int_0^2 (ax^2 - x)\,\mathrm{d}x = 4$ ist.

**c)** Bestimme $b > 1$ so, dass $\displaystyle\int_1^b 2x\,\mathrm{d}x = 8$ ist.

#### Hinweis

Rechne das Integral ganz normal aus – nur steht dann statt einer Zahl ein Term mit $k$, $a$ oder $b$ da. Den setzt du gleich dem vorgegebenen Wert und löst die Gleichung.

#### Lösungsweg

**a)**

$$\begin{aligned} \Big[\tfrac{1}{3}x^3\Big]_0^k = \tfrac{1}{3}k^3 &= 9 \\ k^3 &= 27 \\ k &= 3 \end{aligned}$$

**b)** $a$ ist beim Integrieren ein fester Faktor:

$$\begin{aligned} \Big[\tfrac{a}{3}x^3 - \tfrac{1}{2}x^2\Big]_0^2 &= \tfrac{8a}{3} - 2 = 4 \\ \tfrac{8a}{3} &= 6 \\ a &= \tfrac{18}{8} = \tfrac{9}{4} \end{aligned}$$

**c)**

$$\Big[x^2\Big]_1^b = b^2 - 1 = 8 \quad\Rightarrow\quad b^2 = 9$$

Wegen $b > 1$ ist $b = 3$ (die Lösung $b = -3$ fällt weg).

#### Ergebnis

**a)** $k = 3$
**b)** $a = \frac{9}{4}$
**c)** $b = 3$

<!-- pruefen: k = 3 -->
<!-- pruefen: a = 9/4 -->
<!-- pruefen: b = 3 -->

### Die Integralfunktion {#integralfunktion .abi}

Gegeben ist $f(t) = t^2 - 4t + 3$ und die Integralfunktion

$$I(x) = \int_0^x f(t)\,\mathrm{d}t$$

**a)** Bestimme einen Funktionsterm von $I$ ohne Integralzeichen.

**b)** Bestimme die Nullstellen von $I$.

**c)** Bestimme die Extrempunkte des Graphen von $I$.

**d)** Berechne $\displaystyle\int_0^1 f(t)\,\mathrm{d}t$ und $\displaystyle\int_1^3 f(t)\,\mathrm{d}t$ und erkläre damit, warum $I(3) = 0$ ist.

#### Hinweis

Für a): Hauptsatz mit oberer Grenze $x$: $I(x) = F(x) - F(0)$.

#### Hinweis

Für c): $I'(x) = f(x)$. Die Extremstellen von $I$ sind also die Nullstellen von $f$ mit Vorzeichenwechsel – und $f(t) = (t-1)(t-3)$.

#### Lösungsweg

**a)** $F(t) = \frac{1}{3}t^3 - 2t^2 + 3t$ und $F(0) = 0$, also

$$I(x) = \frac{1}{3}x^3 - 2x^2 + 3x$$

**b)** Ausklammern:

$$\begin{aligned} I(x) &= \tfrac{1}{3}x\,(x^2 - 6x + 9) \\ &= \tfrac{1}{3}x\,(x - 3)^2 \end{aligned}$$

Nullstellen: $x = 0$ und $x = 3$ (doppelt).

**c)** $I'(x) = f(x) = (x-1)(x-3)$, Nullstellen $1$ und $3$. Bei $x = 1$ wechselt $f$ von $+$ nach $-$ (Hochpunkt), bei $x = 3$ von $-$ nach $+$ (Tiefpunkt).

$$\begin{aligned} I(1) &= \tfrac{1}{3} - 2 + 3 = \tfrac{4}{3} \\ I(3) &= 9 - 18 + 9 = 0 \end{aligned}$$

**d)** Mit der Stammfunktion aus a):

$$\begin{aligned} \int_0^1 f(t)\,\mathrm{d}t &= I(1) - I(0) = \tfrac{4}{3} \\ \int_1^3 f(t)\,\mathrm{d}t &= I(3) - I(1) = -\tfrac{4}{3} \end{aligned}$$

Von $0$ bis $1$ liegt $f$ oberhalb der Achse, von $1$ bis $3$ unterhalb – mit genau gleich großer Fläche. In der Bilanz $I(3)$ heben sich beide Teile auf.

```graph
f(x) = x^2 - 4x + 3 | gestrichelt
I(x) = x^3/3 - 2x^2 + 3x
x: -0,5 .. 4,2
y: -1,5 .. 3
flaeche: f, 0 .. 3 | vorzeichen
punkte: H(1|4/3); T(3|0)
```

#### Ergebnis

**a)** $I(x) = \frac{1}{3}x^3 - 2x^2 + 3x$
**b)** Nullstellen $x = 0$ und $x = 3$
**c)** Hochpunkt $H\left(1 \mid \frac{4}{3}\right)$, Tiefpunkt $T(3 \mid 0)$
**d)** $\frac{4}{3}$ und $-\frac{4}{3}$, sie heben sich auf, also $I(3) = 0$.

<!-- pruefen: x_H = 1 -->
<!-- pruefen: y_H = 4/3 -->
<!-- pruefen: x_T = 3 -->
<!-- pruefen: y_T = 0 -->
<!-- pruefen: A_01 = 4/3 -->
<!-- pruefen: A_13 = -4/3 -->
