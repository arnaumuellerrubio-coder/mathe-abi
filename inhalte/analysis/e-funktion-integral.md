---
titel: Integrale von e-Funktionen
untertitel: Stammfunktionen, lineare Substitution und Flächen
stichworte: Stammfunktion e-Funktion, Integral e-Funktion, lineare Substitution, lineare Verkettung, Aufleiten, Fläche unter e-Funktion, Zuflussrate, uneigentliches Integral, unbegrenzte Fläche, Q1.3, Integralrechnung
---

## Worum geht's {#worum}

Da $\left(e^x\right)' = e^x$ ist, ist $e^x$ auch seine eigene **Stammfunktion**. Spannend wird es bei $e^{kx}$: Beim Ableiten kommt der Faktor $k$ dazu, also muss man beim Aufleiten durch $k$ **teilen**.

Das gilt allgemein für jede **lineare Verkettung** $f(kx + b)$ – also wenn innen nur $kx + b$ steht. Diese Regel heißt **lineare Substitution**. Sie funktioniert genauso für $(2x + 1)^3$ oder $\sqrt{2x + 1}$.

**Probe immer durch Ableiten:** $\left(\frac{1}{2}e^{2x}\right)' = \frac{1}{2} \cdot 2e^{2x} = e^{2x}$ ✓

> **Typischer Fehler:** Beim Aufleiten mit $k$ **multiplizieren** statt dividieren: Die Stammfunktion von $e^{-0{,}5x}$ ist $-2e^{-0{,}5x}$, nicht $-0{,}5e^{-0{,}5x}$. Die lineare Substitution gilt auch **nur**, wenn innen etwas Lineares steht – für $e^{x^2}$ gibt es keine einfache Stammfunktion.

## Definitionen und Formeln {#formeln .formeln}

**Stammfunktionen von e-Funktionen** (jeweils $+\,C$):

| $f(x)$ | $F(x)$ |
|---|---|
| $e^x$ | $e^x$ |
| $e^{kx}$ | $\frac{1}{k}e^{kx}$ |
| $a \cdot e^{kx + b}$ | $\frac{a}{k}e^{kx + b}$ |

**Lineare Substitution allgemein:** Ist $G$ eine Stammfunktion von $g$, dann gilt für $k \neq 0$:

$$\begin{aligned} f(x) &= g(kx + b) \\ \Rightarrow\; F(x) &= \frac{1}{k}\,G(kx + b) \end{aligned}$$

Beispiele: $(2x + 1)^3 \to \frac{1}{2} \cdot \frac{1}{4}(2x + 1)^4 = \frac{1}{8}(2x + 1)^4$ und $\frac{1}{\sqrt{2x + 1}} \to \frac{1}{2} \cdot 2\sqrt{2x + 1} = \sqrt{2x + 1}$.

**Unbegrenzte Flächen (uneigentliches Integral):** Wird die Grenze immer größer, kann die Fläche trotzdem endlich bleiben:

$$\begin{aligned} \int_0^{\infty} e^{-kx}\,\mathrm{d}x &= \lim_{b \to \infty}\Big[-\tfrac{1}{k}e^{-kx}\Big]_0^b \\ &= \frac{1}{k} \qquad (k > 0) \end{aligned}$$

denn $e^{-kb} \to 0$ für $b \to \infty$.

## Beispiel: Fläche unter einer e-Funktion {#beispiel .beispiel}

**Aufgabe:** Berechne $\displaystyle\int_0^2 e^{0{,}5x}\,\mathrm{d}x$.

**Schritt 1: Stammfunktion.** Innen steht $0{,}5x$, also $k = 0{,}5$. Durch $0{,}5$ teilen heißt mal $2$:

$$F(x) = \frac{1}{0{,}5}e^{0{,}5x} = 2e^{0{,}5x}$$

**Schritt 2: Probe.** $F'(x) = 2 \cdot 0{,}5e^{0{,}5x} = e^{0{,}5x}$ ✓

**Schritt 3: Hauptsatz.**

$$\begin{aligned} \int_0^2 e^{0{,}5x}\,\mathrm{d}x &= 2e^{1} - 2e^{0} \\ &= 2e - 2 \approx 3{,}437 \end{aligned}$$

Da $e^{0{,}5x}$ immer positiv ist, ist das gleichzeitig der Flächeninhalt.

```graph
f(x) = e^(0,5x)
x: -1 .. 3
y: 0 .. 3,5
flaeche: f, 0 .. 2
```

<!-- pruefen: integral = 3,437 -->

## Aufgaben {#aufgaben}

### Stammfunktionen bestimmen {#stammfunktionen .basis}

Bestimme jeweils eine Stammfunktion.

**a)** $f(x) = 3e^x$
**b)** $f(x) = e^{2x}$
**c)** $f(x) = 4e^{-0{,}5x}$
**d)** $f(x) = e^{3x - 1}$

#### Hinweis

Faktor vor der $e$-Funktion stehen lassen, durch den Faktor vor dem $x$ im Exponenten teilen. Probe durch Ableiten!

#### Lösungsweg

**a)** $F(x) = 3e^x$

**b)** $F(x) = \frac{1}{2}e^{2x}$

**c)** $F(x) = \frac{4}{-0{,}5}e^{-0{,}5x} = -8e^{-0{,}5x}$. Probe: $-8 \cdot (-0{,}5)e^{-0{,}5x} = 4e^{-0{,}5x}$ ✓

**d)** $F(x) = \frac{1}{3}e^{3x - 1}$

#### Ergebnis

**a)** $F(x) = 3e^x$
**b)** $F(x) = \frac{1}{2}e^{2x}$
**c)** $F(x) = -8e^{-0{,}5x}$
**d)** $F(x) = \frac{1}{3}e^{3x - 1}$

<!-- pruefen: a_koeff = 3 -->
<!-- pruefen: b_koeff = 1/2 -->
<!-- pruefen: c_koeff = -8 -->
<!-- pruefen: d_koeff = 1/3 -->

### Integrale berechnen {#integrale .basis}

Berechne exakt und auf drei Nachkommastellen.

**a)** $\displaystyle\int_0^1 e^x\,\mathrm{d}x$
**b)** $\displaystyle\int_0^{\ln 2} e^{2x}\,\mathrm{d}x$
**c)** $\displaystyle\int_{-1}^{1} \left(e^x + x\right)\mathrm{d}x$

#### Hinweis

Bei b): $e^{2\ln 2} = \left(e^{\ln 2}\right)^2 = 2^2 = 4$. Bei c): Der Summand $x$ ist ungerade – sein Integral über $[-1;1]$ ist $0$.

#### Lösungsweg

**a)** $\Big[e^x\Big]_0^1 = e - 1 \approx 1{,}718$

**b)** $\Big[\tfrac{1}{2}e^{2x}\Big]_0^{\ln 2} = \tfrac{1}{2} \cdot 4 - \tfrac{1}{2} \cdot 1 = \tfrac{3}{2}$

**c)**

$$\begin{aligned} \Big[e^x + \tfrac{1}{2}x^2\Big]_{-1}^{1} &= \left(e + \tfrac{1}{2}\right) - \left(e^{-1} + \tfrac{1}{2}\right) \\ &= e - \tfrac{1}{e} \approx 2{,}350 \end{aligned}$$

#### Ergebnis

**a)** $e - 1 \approx 1{,}718$
**b)** $\frac{3}{2} = 1{,}5$
**c)** $e - \frac{1}{e} \approx 2{,}350$

<!-- pruefen: a = 1,718 -->
<!-- pruefen: b = 3/2 -->
<!-- pruefen: c = 2,350 -->

### Lineare Substitution ohne e {#substitution .mittel}

Berechne mit linearer Substitution.

**a)** $\displaystyle\int_0^1 (2x + 1)^3\,\mathrm{d}x$
**b)** $\displaystyle\int_0^4 \frac{1}{\sqrt{2x + 1}}\,\mathrm{d}x$

#### Hinweis

a) Stammfunktion von $u^3$ ist $\frac{1}{4}u^4$, dann noch durch $2$ teilen. b) $\frac{1}{\sqrt{u}} = u^{-\frac{1}{2}}$ hat die Stammfunktion $2\sqrt{u}$, dann durch $2$ teilen.

#### Lösungsweg

**a)** $F(x) = \frac{1}{2} \cdot \frac{1}{4}(2x + 1)^4 = \frac{1}{8}(2x + 1)^4$

$$\Big[\tfrac{1}{8}(2x + 1)^4\Big]_0^1 = \tfrac{81}{8} - \tfrac{1}{8} = 10$$

**b)** $F(x) = \frac{1}{2} \cdot 2\sqrt{2x + 1} = \sqrt{2x + 1}$

$$\Big[\sqrt{2x + 1}\Big]_0^4 = \sqrt{9} - \sqrt{1} = 2$$

#### Ergebnis

**a)** $10$
**b)** $2$

<!-- pruefen: a = 10 -->
<!-- pruefen: b = 2 -->

### Fläche zwischen zwei e-Funktionen {#zwischen .mittel}

Berechne den Inhalt der Fläche, die die Graphen von $f(x) = e^x$ und $g(x) = e^{-x}$ über dem Intervall $[0;1]$ einschließen.

```graph
f(x) = e^x
g(x) = e^(-x)
x: -1 .. 1,6
y: 0 .. 3,5
flaeche: f, g, 0 .. 1
```

#### Hinweis

Die Graphen schneiden sich bei $x = 0$. Auf $[0;1]$ liegt $e^x$ oben. Stammfunktion von $e^{-x}$ ist $-e^{-x}$.

#### Lösungsweg

$$\begin{aligned} A &= \int_0^1 \left(e^x - e^{-x}\right)\mathrm{d}x = \Big[e^x + e^{-x}\Big]_0^1 \\ &= \left(e + \tfrac{1}{e}\right) - (1 + 1) \\ &= e + \tfrac{1}{e} - 2 \approx 1{,}086 \end{aligned}$$

#### Ergebnis

$A = e + \frac{1}{e} - 2 \approx 1{,}086$

<!-- pruefen: A = 1,086 -->

### Stammfunktion durch einen Punkt {#punkt .mittel}

Bestimme die Stammfunktion $F$ von $f(x) = e^{2x}$, deren Graph durch $P(0 \mid 3)$ geht, und berechne $F(1)$ auf drei Nachkommastellen.

#### Hinweis

$F(x) = \frac{1}{2}e^{2x} + C$ und $F(0) = 3$.

#### Lösungsweg

$F(0) = \frac{1}{2} + C = 3$, also $C = \frac{5}{2}$:

$$F(x) = \tfrac{1}{2}e^{2x} + \tfrac{5}{2}$$

$F(1) = \frac{1}{2}e^2 + \frac{5}{2} \approx 6{,}195$

#### Ergebnis

$F(x) = \frac{1}{2}e^{2x} + \frac{5}{2}$, also $C = \frac{5}{2}$, und $F(1) \approx 6{,}195$

<!-- pruefen: C = 5/2 -->
<!-- pruefen: F(1) = 6,195 -->

### Nachlassender Zufluss {#zufluss .abi}

In ein leeres Becken fließt Wasser mit der Rate

$$r(t) = 20e^{-0{,}1t}$$

($t$ in Minuten, $r$ in Litern pro Minute).

**a)** Berechne, wie viel Wasser in den ersten 10 Minuten zufließt.

**b)** Zeige, dass die Wassermenge im Becken nie $200$ Liter erreicht.

**c)** Bestimme, nach wie vielen Minuten $100$ Liter zugeflossen sind.

#### Hinweis

Wassermenge nach $t$ Minuten: $W(t) = \int_0^t r(s)\,\mathrm{d}s$. Stammfunktion von $20e^{-0{,}1t}$: durch $-0{,}1$ teilen.

#### Lösungsweg

**a)** Stammfunktion $R(t) = \frac{20}{-0{,}1}e^{-0{,}1t} = -200e^{-0{,}1t}$.

$$\begin{aligned} W(10) &= -200e^{-1} - \left(-200e^{0}\right) \\ &= 200\left(1 - e^{-1}\right) \approx 126{,}42 \end{aligned}$$

**b)** Allgemein ist $W(t) = 200\left(1 - e^{-0{,}1t}\right)$. Da $e^{-0{,}1t} > 0$ ist, bleibt $W(t) < 200$. Für $t \to \infty$ nähert sich $W(t)$ den $200$ Litern nur an.

**c)**

$$\begin{aligned} 200\left(1 - e^{-0{,}1t}\right) &= 100 \\ e^{-0{,}1t} &= 0{,}5 \\ t &= -10\ln(0{,}5) \\ &= 10\ln 2 \approx 6{,}93 \end{aligned}$$

```graph
r(t) = 20e^(-0,1t)
x: 0 .. 30
y: 0 .. 22
flaeche: r, 0 .. 10
achsen: t, r
```

#### Ergebnis

**a)** $200\left(1 - e^{-1}\right) \approx 126{,}42$ Liter
**b)** $W(t) = 200\left(1 - e^{-0{,}1t}\right) < 200$, Grenzwert $200$
**c)** nach $10\ln 2 \approx 6{,}93$ Minuten

<!-- pruefen: W(10) = 126,42 -->
<!-- pruefen: grenze = 200 -->
<!-- pruefen: t = 6,93 -->

### Unbegrenzte Fläche {#unbegrenzt .abi}

**a)** Zeige: Für $k > 0$ hat die nach rechts unbegrenzte Fläche unter dem Graphen von $f_k(x) = e^{-kx}$ über $[0;\infty)$ den Inhalt $\frac{1}{k}$.

**b)** Bestimme $k$ so, dass diese Fläche den Inhalt $4$ hat.

**c)** Für $k = 1$: Bestimme $b$ so, dass die Fläche über $[0;b]$ genau $90\,\%$ der unbegrenzten Fläche ausmacht.

#### Hinweis

Erst mit einer festen oberen Grenze $b$ rechnen, dann $b \to \infty$ laufen lassen. Für c): $\int_0^b e^{-x}\,\mathrm{d}x = 0{,}9$.

#### Lösungsweg

**a)**

$$\int_0^b e^{-kx}\,\mathrm{d}x = \Big[-\tfrac{1}{k}e^{-kx}\Big]_0^b = \tfrac{1}{k}\left(1 - e^{-kb}\right)$$

Für $b \to \infty$ geht $e^{-kb} \to 0$, die Fläche nähert sich $\frac{1}{k}$.

**b)** $\frac{1}{k} = 4$, also $k = \frac{1}{4}$.

**c)**

$$\begin{aligned} 1 - e^{-b} &= 0{,}9 \\ e^{-b} &= 0{,}1 \\ b &= -\ln(0{,}1) = \ln(10) \approx 2{,}303 \end{aligned}$$

#### Ergebnis

**a)** Fläche $\frac{1}{k}\left(1 - e^{-kb}\right) \to \frac{1}{k}$
**b)** $k = \frac{1}{4}$
**c)** $b = \ln(10) \approx 2{,}303$

<!-- pruefen: k = 1/4 -->
<!-- pruefen: b = 2,303 -->
