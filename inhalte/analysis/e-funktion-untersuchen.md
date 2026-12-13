---
titel: e-Funktionen untersuchen
untertitel: Extrempunkte, Wendepunkte und Verhalten im Unendlichen
stichworte: e-Funktion untersuchen, Kurvendiskussion e-Funktion, Funktionsuntersuchung, Exponentialfunktion, Verhalten im Unendlichen, Grenzwert, Asymptote, waagrechte Asymptote, e dominiert, Produkt mit e-Funktion, Glockenkurve, Gaußkurve, Extrempunkt, Wendepunkt, Satz vom Nullprodukt, Q2.1
---

## Worum geht's {#worum}

Im Abi sind die meisten Funktionen von der Form **Polynom mal e-Funktion**, zum Beispiel $f(x) = x \cdot e^{-x}$ oder $f(x) = (x - 1)e^x$. Die Untersuchung läuft wie bei Polynomen – mit zwei Besonderheiten:

1. **Ableiten** geht mit Produkt- und Kettenregel. Danach klammerst du den $e$-Faktor aus. Weil $e^{\ldots}$ **nie null** und **immer positiv** ist, bestimmt allein der Polynom-Faktor die Nullstellen und das Vorzeichen.
2. **Verhalten im Unendlichen:** Die e-Funktion „gewinnt“ gegen jede Potenz von $x$. So geht $x^5 \cdot e^{-x}$ für $x \to \infty$ trotzdem gegen $0$.

> **Typischer Fehler:** Nach dem Ableiten den $e$-Faktor nicht ausklammern und dann versuchen, die ganze Summe gleich null zu setzen. Immer erst **ausklammern**: $f'(x) = (1 - x)e^{-x}$, dann reicht $1 - x = 0$.

## Definitionen und Formeln {#formeln .formeln}

**Ableitung von Polynom mal e-Funktion** (Produkt- und Kettenregel):

$$\big(p(x) \cdot e^{kx}\big)' = \big(p'(x) + k \cdot p(x)\big) \cdot e^{kx}$$

Beispiel: $\big(x \cdot e^{-x}\big)' = (1 - x)e^{-x}$.

**Vorzeichen:** $e^{\ldots} > 0$, also

$$\text{VZ}\big(p(x) \cdot e^{kx}\big) = \text{VZ}\big(p(x)\big)$$

**Die e-Funktion dominiert** jede Potenz $x^n$:

| Grenzwert | Ergebnis |
|---|---|
| $x^n \cdot e^{-x}$ für $x \to \infty$ | $0$ |
| $x^n \cdot e^{x}$ für $x \to -\infty$ | $0$ |
| $e^{x}$ für $x \to -\infty$ | $0$ |
| $e^{-x}$ für $x \to \infty$ | $0$ |

Geht ein Teil gegen $0$, nähert sich der Graph einer **waagrechten Asymptote**. Bei $f(x) = 2e^{-x} + 1$ ist das $y = 1$.

## Beispiel: f(x) = x · e^(−x) {#beispiel .beispiel}

**Nullstelle:** $x \cdot e^{-x} = 0$ und $e^{-x} \neq 0$, also $x = 0$.

**Unendlich:** Für $x \to \infty$ geht $f(x) \to 0$ (e dominiert): Die $x$-Achse ist Asymptote. Für $x \to -\infty$ gehen $x \to -\infty$ und $e^{-x} \to \infty$, also $f(x) \to -\infty$.

**Ableitungen:**

$$\begin{aligned} f'(x) &= 1 \cdot e^{-x} + x \cdot (-e^{-x}) \\ &= (1 - x)e^{-x} \\ f''(x) &= -e^{-x} - (1 - x)e^{-x} \\ &= (x - 2)e^{-x} \end{aligned}$$

**Extrempunkt:** $1 - x = 0$ bei $x = 1$; $1 - x$ wechselt von $+$ nach $-$: Hochpunkt $H\left(1 \mid \frac{1}{e}\right) \approx H(1 \mid 0{,}368)$.

**Wendepunkt:** $x - 2 = 0$ bei $x = 2$, mit Vorzeichenwechsel: $W\left(2 \mid \frac{2}{e^2}\right) \approx W(2 \mid 0{,}271)$.

```graph
f(x) = x e^(-x)
x: -1 .. 7
y: -1,5 .. 0,7
punkte: H(1|0,368); W(2|0,271)
```

<!-- pruefen: x_H = 1 -->
<!-- pruefen: y_H = 0,368 -->
<!-- pruefen: x_W = 2 -->
<!-- pruefen: y_W = 0,271 -->

## Aufgaben {#aufgaben}

### Verhalten im Unendlichen {#unendlich .basis}

Untersuche das Verhalten im Unendlichen und gib, falls vorhanden, die waagrechte Asymptote an.

**a)** $f(x) = 2e^{-x} + 1$
**b)** $g(x) = x^2 e^{-x}$
**c)** $h(x) = (x + 1)e^{x}$

#### Hinweis

Betrachte die Faktoren einzeln. Wenn ein Faktor gegen $0$ und der andere gegen $\pm\infty$ geht: Die e-Funktion gewinnt.

#### Lösungsweg

**a)** $x \to \infty$: $e^{-x} \to 0$, also $f(x) \to 1$. $x \to -\infty$: $e^{-x} \to \infty$, also $f(x) \to \infty$. Asymptote $y = 1$ (rechts).

**b)** $x \to \infty$: e dominiert, $g(x) \to 0$. $x \to -\infty$: $x^2 \to \infty$ und $e^{-x} \to \infty$, also $g(x) \to \infty$. Asymptote $y = 0$ (rechts).

**c)** $x \to \infty$: beide Faktoren $\to \infty$, also $h(x) \to \infty$. $x \to -\infty$: e dominiert, $h(x) \to 0$. Asymptote $y = 0$ (links).

#### Ergebnis

**a)** rechts $\to 1$, links $\to \infty$; Asymptote $y = 1$
**b)** rechts $\to 0$, links $\to \infty$; Asymptote $y = 0$
**c)** rechts $\to \infty$, links $\to 0$; Asymptote $y = 0$

<!-- pruefen: a_asymptote = 1 -->
<!-- pruefen: b_asymptote = 0 -->
<!-- pruefen: c_asymptote = 0 -->

### Tiefpunkt und Wendepunkt {#tiefpunkt .basis}

Untersuche $f(x) = (x - 1)e^x$ auf Nullstellen, Extrempunkte und Wendepunkte.

#### Hinweis

$f'(x) = 1 \cdot e^x + (x - 1)e^x$. Fasse zusammen und klammere $e^x$ aus.

#### Lösungsweg

**Nullstelle:** $x - 1 = 0$, also $x = 1$.

**Ableitungen:**

$$\begin{aligned} f'(x) &= (1 + x - 1)e^x = x \cdot e^x \\ f''(x) &= (1 + x)e^x \end{aligned}$$

**Extrempunkt:** $x = 0$, Vorzeichenwechsel von $-$ nach $+$: Tiefpunkt $T(0 \mid -1)$, denn $f(0) = -1 \cdot e^0 = -1$.

**Wendepunkt:** $1 + x = 0$ bei $x = -1$, mit Vorzeichenwechsel:

$$f(-1) = -2e^{-1} = -\tfrac{2}{e} \approx -0{,}736$$

```graph
f(x) = (x - 1)e^x
x: -5 .. 1,8
y: -1,5 .. 2
punkte: T(0|-1); W(-1|-0,736)
```

#### Ergebnis

Nullstelle $x = 1$; $T(0 \mid -1)$; $W\left(-1 \mid -\frac{2}{e}\right) \approx W(-1 \mid -0{,}736)$

<!-- pruefen: nullstelle = 1 -->
<!-- pruefen: x_T = 0 -->
<!-- pruefen: y_T = -1 -->
<!-- pruefen: x_W = -1 -->
<!-- pruefen: y_W = -0,736 -->

### Glockenkurve {#glocke .mittel}

Gegeben ist $f(x) = e^{-\frac{1}{2}x^2}$.

**a)** Untersuche Symmetrie und Verhalten im Unendlichen.

**b)** Bestimme den Hochpunkt und die Wendepunkte.

#### Hinweis

Kettenregel: innere Funktion $-\frac{1}{2}x^2$, innere Ableitung $-x$. Für $f''$: Produktregel auf $-x \cdot e^{-\frac{1}{2}x^2}$.

#### Lösungsweg

**a)** $f(-x) = f(x)$, weil nur $x^2$ vorkommt: achsensymmetrisch. Für $x \to \pm\infty$ geht $-\frac{1}{2}x^2 \to -\infty$, also $f(x) \to 0$.

**b)**

$$\begin{aligned} f'(x) &= -x \cdot e^{-\frac{1}{2}x^2} \\ f''(x) &= -e^{-\frac{1}{2}x^2} + x^2 e^{-\frac{1}{2}x^2} \\ &= (x^2 - 1)e^{-\frac{1}{2}x^2} \end{aligned}$$

$f'(x) = 0$ bei $x = 0$; $-x$ wechselt von $+$ nach $-$: Hochpunkt $H(0 \mid 1)$.

$f''(x) = 0$ bei $x = \pm 1$, jeweils mit Vorzeichenwechsel. $f(\pm 1) = e^{-\frac{1}{2}} \approx 0{,}607$.

```graph
f(x) = e^(-0,5x^2)
x: -3,5 .. 3,5
y: 0 .. 1,3
punkte: H(0|1); (-1|0,607); (1|0,607)
```

Diese Form kennst du aus der Stochastik: Es ist die (noch nicht normierte) **Gaußsche Glockenkurve**.

#### Ergebnis

**a)** achsensymmetrisch; $f(x) \to 0$ für $x \to \pm\infty$
**b)** $H(0 \mid 1)$; $W_{1,2}\left(\pm 1 \mid e^{-\frac{1}{2}}\right) \approx (\pm 1 \mid 0{,}607)$

<!-- pruefen: x_H = 0 -->
<!-- pruefen: y_H = 1 -->
<!-- pruefen: x_W = 1 -->
<!-- pruefen: y_W = 0,607 -->

### Zwei Extrempunkte, zwei Wendepunkte {#zwei .mittel}

Untersuche $f(x) = x^2 e^{-x}$ auf Extrem- und Wendepunkte. Runde auf drei Nachkommastellen.

#### Hinweis

$f'(x) = (2x - x^2)e^{-x}$. Für die Wendestellen brauchst du die $pq$-Formel.

#### Lösungsweg

$$\begin{aligned} f'(x) &= 2x e^{-x} - x^2 e^{-x} = x(2 - x)e^{-x} \\ f''(x) &= (2 - 2x)e^{-x} - (2x - x^2)e^{-x} \\ &= (x^2 - 4x + 2)e^{-x} \end{aligned}$$

**Extrempunkte:** $x(2 - x)$ ist eine nach unten offene Parabel mit Nullstellen $0$ und $2$.

| Bereich | $f'(x)$ |
|---|---|
| $x < 0$ | $-$ |
| $0 < x < 2$ | $+$ |
| $x > 2$ | $-$ |

Tiefpunkt $T(0 \mid 0)$, Hochpunkt $H\left(2 \mid \frac{4}{e^2}\right) \approx H(2 \mid 0{,}541)$.

**Wendepunkte:** $x^2 - 4x + 2 = 0$ ergibt $x = 2 \pm \sqrt{2}$, also $x_1 \approx 0{,}586$ und $x_2 \approx 3{,}414$, beide mit Vorzeichenwechsel. $f(x_1) \approx 0{,}191$, $f(x_2) \approx 0{,}384$.

```graph
f(x) = x^2 e^(-x)
x: -1 .. 8
y: -0,1 .. 0,8
punkte: T(0|0); H(2|0,541); (0,586|0,191); (3,414|0,384)
```

#### Ergebnis

$T(0 \mid 0)$, $H(2 \mid 0{,}541)$; $W_1(0{,}586 \mid 0{,}191)$, $W_2(3{,}414 \mid 0{,}384)$

<!-- pruefen: x_T = 0 -->
<!-- pruefen: x_H = 2 -->
<!-- pruefen: y_H = 0,541 -->
<!-- pruefen: x_W1 = 0,586 -->
<!-- pruefen: y_W1 = 0,191 -->
<!-- pruefen: x_W2 = 3,414 -->
<!-- pruefen: y_W2 = 0,384 -->

### Wirkstoff im Blut {#wirkstoff .abi}

Die Konzentration eines Wirkstoffs im Blut wird beschrieben durch

$$c(t) = 10t \cdot e^{-0{,}5t}$$

($t$ in Stunden nach der Einnahme, $c$ in $\frac{\text{mg}}{\text{L}}$).

**a)** Bestimme den Zeitpunkt der höchsten Konzentration und diese Konzentration.

**b)** Bestimme den Zeitpunkt, zu dem die Konzentration am stärksten abnimmt, und die Abnahmerate.

**c)** Beschreibe das langfristige Verhalten.

#### Hinweis

Stärkste Abnahme: Minimum von $c'$, also Wendestelle von $c$.

#### Lösungsweg

**a)**

$$\begin{aligned} c'(t) &= 10e^{-0{,}5t} + 10t \cdot (-0{,}5)e^{-0{,}5t} \\ &= 10(1 - 0{,}5t)e^{-0{,}5t} \end{aligned}$$

$1 - 0{,}5t = 0$ bei $t = 2$, Vorzeichenwechsel von $+$ nach $-$: Maximum. $c(2) = 20e^{-1} = \frac{20}{e} \approx 7{,}358$.

**b)**

$$\begin{aligned} c''(t) &= 10 \cdot (-0{,}5)e^{-0{,}5t} \\ &\quad + 10(1 - 0{,}5t)(-0{,}5)e^{-0{,}5t} \\ &= 10(0{,}25t - 1)e^{-0{,}5t} \end{aligned}$$

$0{,}25t - 1 = 0$ bei $t = 4$, Vorzeichenwechsel von $-$ nach $+$: $c'$ hat dort ein Minimum.

$$\begin{aligned} c'(4) &= 10 \cdot (-1) \cdot e^{-2} \\ &= -\tfrac{10}{e^2} \approx -1{,}353 \end{aligned}$$

**c)** Für $t \to \infty$ geht $c(t) \to 0$ (e dominiert): Der Wirkstoff wird vollständig abgebaut.

```graph
c(t) = 10t e^(-0,5t)
x: 0 .. 14
y: 0 .. 8,5
punkte: H(2|7,358); W(4|5,413)
achsen: t, c
```

#### Ergebnis

**a)** nach $2$ Stunden, $c(2) = \frac{20}{e} \approx 7{,}358\,\frac{\text{mg}}{\text{L}}$
**b)** nach $4$ Stunden, Abnahme um etwa $1{,}353\,\frac{\text{mg}}{\text{L}}$ pro Stunde ($c'(4) \approx -1{,}353$)
**c)** $c(t) \to 0$

<!-- pruefen: t_max = 2 -->
<!-- pruefen: c_max = 7,358 -->
<!-- pruefen: t_W = 4 -->
<!-- pruefen: rate = -1,353 -->
