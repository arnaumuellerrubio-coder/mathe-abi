---
titel: Funktionenscharen
untertitel: Extrem- und Wendepunkte in Abhängigkeit vom Parameter, Ortskurven, Parameter bestimmen
stichworte: Funktionenschar, Kurvenschar, Schar, Parameter, Scharparameter, f_t, f_a, f_k, Ortskurve, Ortslinie, gemeinsame Punkte, Extrempunkte abhängig vom Parameter, Wendepunkte abhängig vom Parameter, Parameter bestimmen, e-Funktion mit Parameter, Q4.1
---

## Worum geht's {#worum}

Eine **Funktionenschar** ist eine ganze Familie von Funktionen, die sich nur durch einen **Parameter** unterscheiden – zum Beispiel

$$f_t(x) = x^3 - 3tx^2$$

Für jeden Wert von $t$ erhältst du eine andere Funktion: $f_1(x) = x^3 - 3x^2$, $f_2(x) = x^3 - 6x^2$, …

Du rechnest genauso wie bei einer einzelnen Funktion. Der Parameter wird dabei wie eine **feste Zahl** behandelt. Die Ergebnisse hängen dann von $t$ ab: Der Tiefpunkt liegt zum Beispiel bei $T(2t \mid -4t^3)$.

Typische Fragen:

- Wo liegen die Extrem- und Wendepunkte, abhängig vom Parameter?
- Auf welcher Kurve wandern diese Punkte, wenn sich der Parameter ändert? (**Ortskurve**)
- Für welchen Parameter erfüllt der Graph eine Bedingung?
- Welche Punkte haben alle Graphen gemeinsam?

> **Typischer Fehler:** Beim Ableiten den Parameter wie eine Variable behandeln. Abgeleitet wird **nach $x$** – der Parameter ist ein konstanter Faktor: $(3tx^2)' = 6tx$, nicht $6tx + 3x^2$.

## Definitionen und Formeln {#formeln .formeln}

**Ableiten:** Der Parameter ist eine Konstante.

$$f_t(x) = x^3 - 3tx^2 \quad\Rightarrow\quad f_t'(x) = 3x^2 - 6tx$$

**Fallunterscheidung:** Hängt die Art eines Punktes vom Vorzeichen des Parameters ab, unterscheide $t > 0$ und $t < 0$.

**Ortskurve** der Punkte $P_t(x(t) \mid y(t))$:

1. $x = x(t)$ nach $t$ auflösen.
2. In $y = y(t)$ einsetzen.
3. Ergebnis: eine Gleichung $y = \ldots$ nur mit $x$.

**Gemeinsame Punkte aller Graphen:** $f_a(x) = f_b(x)$ für $a \neq b$ ansetzen. Oder: $f_t(x)$ nach $t$ ordnen – dort, wo alle Terme mit $t$ verschwinden, ist der Funktionswert für alle $t$ gleich.

**Parameter bestimmen:** Bedingung aufstellen (z. B. „Tiefpunkt liegt auf …“) und nach dem Parameter auflösen.

## Beispiel: Extrempunkte und Ortskurve {#beispiel .beispiel}

**Aufgabe:** Gegeben ist $f_a(x) = x^3 - 3a^2x$ mit $a > 0$. Bestimme die Extrempunkte und die Ortskurve der Tiefpunkte.

**Ableitung:** $f_a'(x) = 3x^2 - 3a^2 = 3(x - a)(x + a)$

**Nullstellen von $f_a'$:** $x = -a$ und $x = a$. $f_a'$ ist eine nach oben offene Parabel: positiv außerhalb, negativ zwischen den Nullstellen.

| Bereich | $f_a'(x)$ | $f_a$ |
|---|---|---|
| $x < -a$ | $+$ | steigt |
| $-a < x < a$ | $-$ | fällt |
| $x > a$ | $+$ | steigt |

**Punkte:**

$$\begin{aligned} f_a(-a) &= -a^3 + 3a^3 = 2a^3 \\ f_a(a) &= a^3 - 3a^3 = -2a^3 \end{aligned}$$

Hochpunkt $H(-a \mid 2a^3)$, Tiefpunkt $T(a \mid -2a^3)$.

**Ortskurve der Tiefpunkte:** $x = a$, also $y = -2x^3$ (für $x > 0$).

```graph
f(x) = x^3 - 3x
g(x) = x^3 - 12x | gestrichelt
h(x) = -2x^3 | [0; 2,2]
x: -3,5 .. 3,5
y: -20 .. 20
punkte: (1|-2); (2|-16)
```

Blau: $f_1$, gestrichelt: $f_2$, grün: die Ortskurve $h$. Die Tiefpunkte $(1 \mid -2)$ und $(2 \mid -16)$ liegen auf der Ortskurve $y = -2x^3$.

<!-- pruefen: yT_faktor = -2 -->
<!-- pruefen: yH_faktor = 2 -->

## Aufgaben {#aufgaben}

### Parabelschar {#parabeln .basis}

Gegeben ist $f_a(x) = x^2 - ax$ mit $a \in \mathbb{R}$.

**a)** Bestimme die Nullstellen von $f_a$.

**b)** Bestimme den Scheitelpunkt in Abhängigkeit von $a$. Gib ihn für $a = 4$ an.

**c)** Zeige, dass alle Graphen der Schar durch einen gemeinsamen Punkt gehen.

#### Hinweis

a) $x$ ausklammern. b) Der Scheitel liegt in der Mitte zwischen den Nullstellen – oder $f_a'(x) = 0$.

#### Lösungsweg

**a)** $x(x - a) = 0$ ergibt $x = 0$ und $x = a$.

**b)** $f_a'(x) = 2x - a = 0$ ergibt $x = \frac{a}{2}$.

$$f_a\!\left(\tfrac{a}{2}\right) = \tfrac{a^2}{4} - \tfrac{a^2}{2} = -\tfrac{a^2}{4}$$

Scheitel $S\!\left(\frac{a}{2} \mid -\frac{a^2}{4}\right)$. Für $a = 4$: $S(2 \mid -4)$.

**c)** $f_a(0) = 0$ für jedes $a$: Alle Graphen gehen durch $(0 \mid 0)$.

#### Ergebnis

**a)** $x = 0$ und $x = a$ **b)** $S\!\left(\frac{a}{2} \mid -\frac{a^2}{4}\right)$, für $a = 4$: $S(2 \mid -4)$ **c)** gemeinsamer Punkt $(0 \mid 0)$

<!-- pruefen: xS_bei_4 = 2 -->
<!-- pruefen: yS_bei_4 = -4 -->

### Extrem- und Wendepunkte {#extrema .mittel}

Gegeben ist $f_t(x) = x^3 - 3tx^2$ mit $t > 0$.

**a)** Bestimme die Extrempunkte in Abhängigkeit von $t$.

**b)** Bestimme den Wendepunkt.

**c)** Gib alle Punkte für $t = 1$ an.

#### Hinweis

$f_t'(x) = 3x^2 - 6tx = 3x(x - 2t)$. Wegen $t > 0$ ist $0 < 2t$.

#### Lösungsweg

**a)** $f_t'(x) = 3x(x - 2t) = 0$ ergibt $x = 0$ und $x = 2t$.

| Bereich | $f_t'(x)$ | $f_t$ |
|---|---|---|
| $x < 0$ | $+$ | steigt |
| $0 < x < 2t$ | $-$ | fällt |
| $x > 2t$ | $+$ | steigt |

$f_t(0) = 0$ und $f_t(2t) = 8t^3 - 12t^3 = -4t^3$.

Hochpunkt $H(0 \mid 0)$, Tiefpunkt $T(2t \mid -4t^3)$.

**b)** $f_t''(x) = 6x - 6t = 0$ ergibt $x = t$ (Vorzeichenwechsel, da $f_t''$ eine steigende Gerade ist).

$f_t(t) = t^3 - 3t^3 = -2t^3$, also $W(t \mid -2t^3)$.

**c)** $t = 1$: $H(0 \mid 0)$, $T(2 \mid -4)$, $W(1 \mid -2)$.

#### Ergebnis

**a)** $H(0 \mid 0)$, $T(2t \mid -4t^3)$ **b)** $W(t \mid -2t^3)$ **c)** $H(0 \mid 0)$, $T(2 \mid -4)$, $W(1 \mid -2)$

<!-- pruefen: yT_faktor = -4 -->
<!-- pruefen: yW_faktor = -2 -->
<!-- pruefen: yT_bei_1 = -4 -->

### Ortskurve {#ortskurve .mittel}

Für $f_t(x) = x^3 - 3tx^2$ ($t > 0$) gilt nach der vorigen Aufgabe: $T(2t \mid -4t^3)$ und $W(t \mid -2t^3)$.

**a)** Bestimme die Ortskurve der Wendepunkte.

**b)** Bestimme die Ortskurve der Tiefpunkte.

**c)** Prüfe, ob der Punkt $P(4 \mid -32)$ ein Tiefpunkt eines Graphen der Schar ist.

#### Hinweis

b) Aus $x = 2t$ folgt $t = \frac{x}{2}$.

#### Lösungsweg

**a)** $x = t$ in $y = -2t^3$ einsetzen: $y = -2x^3$ (für $x > 0$).

**b)** $t = \frac{x}{2}$ in $y = -4t^3$:

$$y = -4 \cdot \frac{x^3}{8} = -\frac{1}{2}x^3$$

**c)** $-\frac{1}{2} \cdot 4^3 = -32$ ✓ – $P$ liegt auf der Ortskurve. Mit $x = 2t = 4$ ist $t = 2$: $P$ ist der Tiefpunkt von $f_2$.

#### Ergebnis

**a)** $y = -2x^3$ **b)** $y = -\frac{1}{2}x^3$ **c)** ja, Tiefpunkt von $f_2$ ($t = 2$)

<!-- pruefen: ortW = -2 -->
<!-- pruefen: ortT = -1/2 -->
<!-- pruefen: t_P = 2 -->

### Parameter bestimmen {#parameter .mittel}

Gegeben ist $f_a(x) = ax^2 + (1 - a)x$ mit $a \neq 0$.

**a)** Zeige, dass alle Graphen durch $(0 \mid 0)$ und $(1 \mid 1)$ gehen.

**b)** Bestimme $a$ so, dass der Graph bei $x = 2$ einen Extrempunkt hat. Gib den Punkt und seine Art an.

**c)** Bestimme $a$ so, dass der Graph im Ursprung die Steigung $3$ hat.

#### Hinweis

a) Nach $a$ ordnen: $f_a(x) = a(x^2 - x) + x$. b) $f_a'(2) = 0$.

#### Lösungsweg

**a)** $f_a(x) = a(x^2 - x) + x$. Für $x^2 - x = 0$, also $x = 0$ oder $x = 1$, fällt $a$ heraus: $f_a(0) = 0$, $f_a(1) = 1$.

**b)** $f_a'(x) = 2ax + 1 - a$.

$$\begin{aligned} f_a'(2) = 4a + 1 - a &= 0 \\ a &= -\tfrac{1}{3} \end{aligned}$$

$f_{-1/3}(x) = -\frac{1}{3}x^2 + \frac{4}{3}x$ ist eine nach unten offene Parabel: Hochpunkt.

$$f\!\left(2\right) = -\tfrac{4}{3} + \tfrac{8}{3} = \tfrac{4}{3}$$

**c)** $f_a'(0) = 1 - a = 3$ ergibt $a = -2$.

#### Ergebnis

**b)** $a = -\frac{1}{3}$, Hochpunkt $H\!\left(2 \mid \frac{4}{3}\right)$ **c)** $a = -2$

<!-- pruefen: a_extrem = -1/3 -->
<!-- pruefen: yH = 4/3 -->
<!-- pruefen: a_steigung = -2 -->

### Schar mit e-Funktion {#e-schar .abi}

Gegeben ist $f_k(x) = x \cdot e^{-kx}$ mit $k > 0$.

**a)** Bestimme den Hochpunkt in Abhängigkeit von $k$.

**b)** Bestimme die Ortskurve der Hochpunkte.

**c)** Für welches $k$ liegt der Hochpunkt bei $x = 0{,}25$? Gib die $y$-Koordinate auf vier Nachkommastellen an.

#### Hinweis

Produktregel: $f_k'(x) = e^{-kx} - kx\,e^{-kx} = (1 - kx)\,e^{-kx}$. Da $e^{-kx} > 0$, entscheidet $1 - kx$.

#### Lösungsweg

**a)** $(1 - kx)\,e^{-kx} = 0$ ergibt $x = \frac{1}{k}$. Für $x < \frac{1}{k}$ ist $1 - kx > 0$, danach negativ: Hochpunkt.

$$f_k\!\left(\tfrac{1}{k}\right) = \tfrac{1}{k} \cdot e^{-1} = \tfrac{1}{ke}$$

$H\!\left(\frac{1}{k} \mid \frac{1}{ke}\right)$

**b)** $x = \frac{1}{k}$, also $y = \frac{x}{e}$. Die Hochpunkte liegen auf der Geraden $y = \frac{1}{e}x$.

**c)** $\frac{1}{k} = 0{,}25$ ergibt $k = 4$. $y = \frac{0{,}25}{e} \approx 0{,}0920$.

```graph
f(x) = x*e^(-x)
g(x) = x*e^(-4x) | gestrichelt
h(x) = x/e | [0; 3]
x: -0,3 .. 3
y: -0,2 .. 0,5
punkte: (1|0,368); (0,25|0,092)
```

#### Ergebnis

**a)** $H\!\left(\frac{1}{k} \mid \frac{1}{ke}\right)$ **b)** $y = \frac{1}{e}x$ **c)** $k = 4$, $y \approx 0{,}0920$

<!-- pruefen: k = 4 -->
<!-- pruefen: yH = 0,0920 -->

### Gemeinsame Punkte und Fallunterscheidung {#fallunterscheidung .abi}

Gegeben ist $f_t(x) = tx^3 - 3x$ mit $t \neq 0$.

**a)** Zeige, dass alle Graphen durch den Ursprung gehen und dort dieselbe Steigung haben.

**b)** Untersuche, für welche $t$ der Graph Extrempunkte hat, und bestimme sie für $t = \frac{1}{4}$.

**c)** Bestimme den Wendepunkt.

#### Hinweis

b) $f_t'(x) = 3tx^2 - 3 = 0$ führt auf $x^2 = \frac{1}{t}$. Das hat nur für $t > 0$ Lösungen.

#### Lösungsweg

**a)** $f_t(0) = 0$ und $f_t'(x) = 3tx^2 - 3$, also $f_t'(0) = -3$ für alle $t$.

**b)** $x^2 = \frac{1}{t}$:

- $t < 0$: keine Lösung, also keine Extrempunkte. ($f_t' < 0$ überall, der Graph fällt streng.)
- $t > 0$: $x = \pm\frac{1}{\sqrt{t}}$.

Für $t = \frac{1}{4}$: $x = \pm 2$. $f_t'$ ist eine nach oben offene Parabel, also bei $x = -2$ ein Hochpunkt, bei $x = 2$ ein Tiefpunkt.

$$\begin{aligned} f\!\left(-2\right) &= \tfrac{1}{4} \cdot (-8) + 6 = 4 \\ f\!\left(2\right) &= \tfrac{1}{4} \cdot 8 - 6 = -4 \end{aligned}$$

$H(-2 \mid 4)$, $T(2 \mid -4)$.

**c)** $f_t''(x) = 6tx = 0$ ergibt $x = 0$ (Vorzeichenwechsel, da $t \neq 0$). Wendepunkt $W(0 \mid 0)$ für alle $t$.

#### Ergebnis

**a)** $f_t(0) = 0$, $f_t'(0) = -3$ **b)** Extrempunkte nur für $t > 0$; für $t = \frac{1}{4}$: $H(-2 \mid 4)$, $T(2 \mid -4)$ **c)** $W(0 \mid 0)$

<!-- pruefen: steigung0 = -3 -->
<!-- pruefen: yH = 4 -->
<!-- pruefen: yT = -4 -->
<!-- pruefen: extrema_bei_negativem_t = nein -->
