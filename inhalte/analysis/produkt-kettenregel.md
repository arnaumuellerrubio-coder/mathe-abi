---
titel: Produkt-, Ketten- und Quotientenregel
untertitel: Zusammengesetzte und verkettete Funktionen ableiten
stichworte: Produktregel, Kettenregel, Quotientenregel, verkettete Funktion, Verkettung, innere Funktion, äußere Funktion, innere Ableitung, äußere Ableitung, zusammengesetzte Funktion, Wurzelfunktion ableiten, Tangente, Q1.3, Ableitungsregeln
---

## Worum geht's {#worum}

Mit Potenz-, Summen- und Faktorregel kannst du Polynome ableiten. Viele Funktionen sind aber **zusammengesetzt**:

- als **Produkt** zweier Funktionen: $x^2 \cdot \sqrt{x}$, $x \cdot e^x$
- als **Verkettung** – eine Funktion steckt *in* einer anderen: $(3x + 2)^4$, $\sqrt{x^2 + 9}$, $e^{-0{,}5x}$
- als **Quotient**: $\frac{2x + 1}{x - 1}$

Dafür gibt es drei Regeln. Die wichtigste fürs Abi ist die **Kettenregel**, weil du sie für jede e-Funktion der Form $e^{kx}$ brauchst.

> **Typischer Fehler:** Die Ableitung eines Produkts ist **nicht** das Produkt der Ableitungen: $(x^2 \cdot x^3)' = 5x^4$, aber $2x \cdot 3x^2 = 6x^3$. Ebenso: Bei $(3x + 2)^4$ die **innere Ableitung** $3$ vergessen.

**Erkennen, welche Regel:** Frag dich, was du *zuletzt* rechnen würdest, wenn du einen $x$-Wert einsetzt. Bei $x^2 \cdot \sqrt{x}$ ist das „mal“ → Produktregel. Bei $(3x + 2)^4$ ist das „hoch 4“ von etwas, das schon ausgerechnet wurde → Kettenregel.

## Definitionen und Formeln {#formeln .formeln}

**Produktregel:** $f(x) = u(x) \cdot v(x)$

$$f'(x) = u'(x) \cdot v(x) + u(x) \cdot v'(x)$$

Merksatz: „Ableitung vom ersten mal zweiten plus erster mal Ableitung vom zweiten.“

**Kettenregel:** $f(x) = u\big(v(x)\big)$ mit **äußerer** Funktion $u$ und **innerer** Funktion $v$

$$f'(x) = u'\big(v(x)\big) \cdot v'(x)$$

Merksatz: „Äußere Ableitung (innen bleibt stehen) mal innere Ableitung.“

**Quotientenregel:** $f(x) = \dfrac{u(x)}{v(x)}$ mit $v(x) \neq 0$

$$f'(x) = \frac{u'(x) \cdot v(x) - u(x) \cdot v'(x)}{\big(v(x)\big)^2}$$

Merksatz: „NAZ minus ZAN durch N²“ (**N**enner mal **A**bleitung **Z**ähler minus …).

**Häufige Spezialfälle der Kettenregel:**

| $f(x)$ | $f'(x)$ |
|---|---|
| $(ax + b)^n$ | $n \cdot a \cdot (ax + b)^{n-1}$ |
| $\sqrt{v(x)}$ | $\dfrac{v'(x)}{2\sqrt{v(x)}}$ |
| $\dfrac{1}{v(x)}$ | $-\dfrac{v'(x)}{\big(v(x)\big)^2}$ |
| $e^{v(x)}$ | $v'(x) \cdot e^{v(x)}$ |

## Beispiel: Produkt- und Kettenregel zusammen {#beispiel .beispiel}

**Aufgabe:** Leite $f(x) = x \cdot (2x - 1)^3$ ab und berechne $f'(1)$.

**Schritt 1: Struktur erkennen.** Zuletzt wird multipliziert: Produkt aus $u(x) = x$ und $v(x) = (2x - 1)^3$. Der zweite Faktor ist selbst verkettet.

**Schritt 2: Einzelne Ableitungen.**

$$\begin{aligned} u'(x) &= 1 \\ v'(x) &= 3(2x - 1)^2 \cdot 2 = 6(2x - 1)^2 \end{aligned}$$

Bei $v'$: äußere Ableitung $3(\ldots)^2$ mal innere Ableitung $2$.

**Schritt 3: Produktregel.**

$$f'(x) = 1 \cdot (2x - 1)^3 + x \cdot 6(2x - 1)^2$$

**Schritt 4: Vereinfachen.** $(2x - 1)^2$ ausklammern:

$$\begin{aligned} f'(x) &= (2x - 1)^2 \big((2x - 1) + 6x\big) \\ &= (2x - 1)^2 (8x - 1) \end{aligned}$$

**Schritt 5: Einsetzen.** $f'(1) = 1^2 \cdot 7 = 7$.

Das Ausklammern lohnt sich: In der faktorisierten Form siehst du sofort die Nullstellen von $f'$ ($x = \frac{1}{2}$ und $x = \frac{1}{8}$).

<!-- pruefen: f'(1) = 7 -->

## Aufgaben {#aufgaben}

### Kettenregel {#kette .basis}

Bestimme jeweils die Ableitung und den angegebenen Wert.

**a)** $f(x) = (3x + 2)^4$, berechne $f'(0)$.
**b)** $g(x) = \sqrt{2x + 1}$, berechne $g'(4)$.
**c)** $h(x) = \dfrac{1}{x^2 + 1}$, berechne $h'(1)$.

#### Hinweis

Innere Funktion jeweils: $3x + 2$, $2x + 1$, $x^2 + 1$. Bei c) schreibe $h(x) = (x^2 + 1)^{-1}$.

#### Lösungsweg

**a)** $f'(x) = 4(3x + 2)^3 \cdot 3 = 12(3x + 2)^3$, also $f'(0) = 12 \cdot 8 = 96$.

**b)** $g(x) = (2x + 1)^{\frac{1}{2}}$:

$$g'(x) = \tfrac{1}{2}(2x + 1)^{-\frac{1}{2}} \cdot 2 = \frac{1}{\sqrt{2x + 1}}$$

$g'(4) = \frac{1}{\sqrt{9}} = \frac{1}{3}$.

**c)**

$$\begin{aligned} h'(x) &= -1 \cdot (x^2 + 1)^{-2} \cdot 2x \\ &= -\frac{2x}{(x^2 + 1)^2} \end{aligned}$$

$h'(1) = -\frac{2}{4} = -\frac{1}{2}$.

#### Ergebnis

**a)** $f'(x) = 12(3x + 2)^3$, $f'(0) = 96$
**b)** $g'(x) = \frac{1}{\sqrt{2x + 1}}$, $g'(4) = \frac{1}{3}$
**c)** $h'(x) = -\frac{2x}{(x^2 + 1)^2}$, $h'(1) = -\frac{1}{2}$

<!-- pruefen: f'(0) = 96 -->
<!-- pruefen: g'(4) = 1/3 -->
<!-- pruefen: h'(1) = -1/2 -->

### Produktregel {#produkt .basis}

**a)** Leite $f(x) = (x^2 + 1)(3x - 2)$ mit der Produktregel ab und berechne $f'(1)$. Kontrolliere, indem du erst ausmultiplizierst.

**b)** Leite $g(x) = \sqrt{x} \cdot (x - 4)$ ab und berechne $g'(4)$.

#### Hinweis

a) $u = x^2 + 1$, $v = 3x - 2$. b) $u = \sqrt{x}$ mit $u' = \frac{1}{2\sqrt{x}}$, $v = x - 4$.

#### Lösungsweg

**a)**

$$\begin{aligned} f'(x) &= 2x(3x - 2) + (x^2 + 1) \cdot 3 \\ &= 6x^2 - 4x + 3x^2 + 3 \\ &= 9x^2 - 4x + 3 \end{aligned}$$

Kontrolle: $f(x) = 3x^3 - 2x^2 + 3x - 2$, also $f'(x) = 9x^2 - 4x + 3$ ✓. Damit $f'(1) = 8$.

**b)**

$$g'(x) = \frac{1}{2\sqrt{x}} \cdot (x - 4) + \sqrt{x} \cdot 1$$

$g'(4) = \frac{1}{4} \cdot 0 + 2 = 2$.

#### Ergebnis

**a)** $f'(x) = 9x^2 - 4x + 3$, $f'(1) = 8$
**b)** $g'(x) = \frac{x - 4}{2\sqrt{x}} + \sqrt{x}$, $g'(4) = 2$

<!-- pruefen: f'(1) = 8 -->
<!-- pruefen: g'(4) = 2 -->

### Quotientenregel {#quotient .mittel}

**a)** $f(x) = \dfrac{2x + 1}{x - 1}$. Bestimme $f'(x)$ und $f'(2)$.

**b)** $g(x) = \dfrac{x^2}{x + 1}$. Bestimme $g'(x)$ und $g'(1)$.

**c)** Begründe mit a), dass der Graph von $f$ keine waagrechte Tangente hat.

#### Hinweis

$u$ ist der Zähler, $v$ der Nenner. Im Zähler der Ableitung erst ausmultiplizieren und zusammenfassen, den Nenner $(\ldots)^2$ stehen lassen.

#### Lösungsweg

**a)** $u = 2x + 1$, $u' = 2$, $v = x - 1$, $v' = 1$:

$$f'(x) = \frac{2(x - 1) - (2x + 1)}{(x - 1)^2} = \frac{-3}{(x - 1)^2}$$

$f'(2) = \frac{-3}{1} = -3$.

**b)** $u = x^2$, $u' = 2x$, $v = x + 1$, $v' = 1$:

$$g'(x) = \frac{2x(x + 1) - x^2}{(x + 1)^2} = \frac{x^2 + 2x}{(x + 1)^2}$$

$g'(1) = \frac{3}{4}$.

**c)** Der Zähler von $f'(x)$ ist immer $-3 \neq 0$. Also ist $f'(x)$ nie null – es gibt keine waagrechte Tangente. (Der Graph fällt überall, wo er definiert ist.)

#### Ergebnis

**a)** $f'(x) = -\frac{3}{(x - 1)^2}$, $f'(2) = -3$
**b)** $g'(x) = \frac{x^2 + 2x}{(x + 1)^2}$, $g'(1) = \frac{3}{4}$
**c)** $f'(x) \neq 0$ für alle $x$, weil der Zähler $-3$ ist.

<!-- pruefen: f'(2) = -3 -->
<!-- pruefen: g'(1) = 3/4 -->
<!-- pruefen: waagrecht = nein -->

### Extrempunkte mit Produkt- und Kettenregel {#extrema .mittel}

Gegeben ist $f(x) = x \cdot (x - 2)^3$.

**a)** Zeige: $f'(x) = (x - 2)^2(4x - 2)$.

**b)** Bestimme die Extrempunkte des Graphen von $f$.

**c)** Erkläre, was bei $x = 2$ passiert.

#### Hinweis

Für a): Produktregel mit $u = x$, $v = (x - 2)^3$, dann $(x - 2)^2$ ausklammern.

#### Hinweis

Für b): $(x - 2)^2$ ist nie negativ. Das Vorzeichen von $f'$ hängt also nur von $4x - 2$ ab – außer genau bei $x = 2$.

#### Lösungsweg

**a)**

$$\begin{aligned} f'(x) &= 1 \cdot (x - 2)^3 + x \cdot 3(x - 2)^2 \\ &= (x - 2)^2\big((x - 2) + 3x\big) \\ &= (x - 2)^2(4x - 2) \end{aligned}$$

**b)** $f'(x) = 0$ bei $x = \frac{1}{2}$ und $x = 2$. Bei $x = \frac{1}{2}$ wechselt $4x - 2$ von $-$ nach $+$: Tiefpunkt.

$$f\left(\tfrac{1}{2}\right) = \tfrac{1}{2} \cdot \left(-\tfrac{3}{2}\right)^3 = -\tfrac{27}{16}$$

**c)** Bei $x = 2$ ist $f'(2) = 0$, aber $f'$ wechselt das Vorzeichen nicht (links und rechts ist $4x - 2 > 0$ und $(x - 2)^2 > 0$). Das ist ein **Sattelpunkt** $S(2 \mid 0)$.

```graph
f(x) = x(x - 2)^3
x: -0,8 .. 3,2
y: -2,5 .. 2,5
punkte: T(1/2|-27/16); S(2|0)
```

#### Ergebnis

**a)** siehe Lösungsweg
**b)** Tiefpunkt $T\left(\frac{1}{2} \mid -\frac{27}{16}\right)$
**c)** Sattelpunkt $S(2 \mid 0)$, kein Extrempunkt

<!-- pruefen: x_T = 1/2 -->
<!-- pruefen: y_T = -27/16 -->
<!-- pruefen: x_S = 2 -->

### Tangente an eine Wurzelfunktion {#tangente .mittel}

Gegeben ist $f(x) = \sqrt{x^2 + 9}$.

**a)** Bestimme $f'(x)$.

**b)** Bestimme die Gleichung der Tangente an den Graphen von $f$ an der Stelle $x = 4$.

#### Hinweis

Kettenregel mit der Wurzel als äußerer Funktion: $\left(\sqrt{v}\right)' = \frac{v'}{2\sqrt{v}}$. Tangente: $t(x) = f'(4)(x - 4) + f(4)$.

#### Lösungsweg

**a)**

$$f'(x) = \frac{2x}{2\sqrt{x^2 + 9}} = \frac{x}{\sqrt{x^2 + 9}}$$

**b)** $f(4) = \sqrt{25} = 5$ und $f'(4) = \frac{4}{5}$.

$$\begin{aligned} t(x) &= \tfrac{4}{5}(x - 4) + 5 \\ &= \tfrac{4}{5}x + \tfrac{9}{5} \end{aligned}$$

```graph
f(x) = sqrt(x^2 + 9)
t(x) = 0,8x + 1,8 | gestrichelt
x: -6 .. 7
y: 0 .. 8
punkte: P(4|5)
```

#### Ergebnis

**a)** $f'(x) = \frac{x}{\sqrt{x^2 + 9}}$
**b)** $t(x) = \frac{4}{5}x + \frac{9}{5} = 0{,}8x + 1{,}8$

<!-- pruefen: m = 4/5 -->
<!-- pruefen: b = 9/5 -->

### Medikament im Blut {#medikament .abi}

Die Konzentration eines Medikaments im Blut wird beschrieben durch

$$c(t) = \frac{10t}{t^2 + 4}$$

($t$ in Stunden nach der Einnahme, $c$ in $\frac{\text{mg}}{\text{L}}$).

**a)** Zeige, dass $c'(t) = \dfrac{10(4 - t^2)}{(t^2 + 4)^2}$ gilt.

**b)** Bestimme den Zeitpunkt der höchsten Konzentration und die Konzentration zu diesem Zeitpunkt.

**c)** Berechne $c'(1)$ und deute das Ergebnis im Sachzusammenhang.

**d)** Beschreibe, wie sich die Konzentration langfristig entwickelt.

#### Hinweis

Quotientenregel mit $u = 10t$, $v = t^2 + 4$. Für b): Nur der Zähler von $c'$ kann null werden, der Nenner ist immer positiv.

#### Lösungsweg

**a)**

$$\begin{aligned} c'(t) &= \frac{10(t^2 + 4) - 10t \cdot 2t}{(t^2 + 4)^2} \\ &= \frac{10(4 - t^2)}{(t^2 + 4)^2} \end{aligned}$$

**b)** $4 - t^2 = 0$ ergibt $t = 2$ (für $t \ge 0$). Für $t < 2$ ist $c' > 0$, für $t > 2$ ist $c' < 0$: Maximum.

$$c(2) = \frac{20}{8} = \frac{5}{2} = 2{,}5$$

**c)** $c'(1) = \frac{10 \cdot 3}{25} = \frac{6}{5} = 1{,}2$. Eine Stunde nach der Einnahme steigt die Konzentration um etwa $1{,}2\,\frac{\text{mg}}{\text{L}}$ pro Stunde.

**d)** Für große $t$ wächst der Nenner $t^2 + 4$ viel schneller als der Zähler $10t$. Die Konzentration geht gegen $0$ – das Medikament wird abgebaut.

```graph
c(t) = 10t/(t^2 + 4)
x: 0 .. 12
y: 0 .. 3
punkte: H(2|2,5)
achsen: t, c
```

#### Ergebnis

**a)** siehe Lösungsweg
**b)** nach $2$ Stunden, $c(2) = 2{,}5\,\frac{\text{mg}}{\text{L}}$
**c)** $c'(1) = 1{,}2$: Die Konzentration steigt dann um $1{,}2\,\frac{\text{mg}}{\text{L}}$ pro Stunde.
**d)** Sie geht langfristig gegen $0$.

<!-- pruefen: t_max = 2 -->
<!-- pruefen: c_max = 5/2 -->
<!-- pruefen: c'(1) = 6/5 -->

### Regeln ohne Funktionsterm {#ohne-term .abi}

Von einer Funktion $f$ weiß man: $f(1) = 3$, $f'(1) = -2$ und $f'(3) = 5$.

Berechne:

**a)** $g'(1)$ für $g(x) = f(2x + 1)$
**b)** $h'(1)$ für $h(x) = \big(f(x)\big)^2$
**c)** $k'(1)$ für $k(x) = x \cdot f(x)$

#### Hinweis

Die Regeln funktionieren auch, wenn du $f$ nicht kennst. a): Kettenregel mit innerer Funktion $2x + 1$ – an welcher Stelle brauchst du dann $f'$? b): Kettenregel mit äußerer Funktion „hoch 2“. c): Produktregel.

#### Lösungsweg

**a)** $g'(x) = f'(2x + 1) \cdot 2$. Bei $x = 1$ ist $2x + 1 = 3$:

$$g'(1) = f'(3) \cdot 2 = 5 \cdot 2 = 10$$

**b)** $h'(x) = 2f(x) \cdot f'(x)$:

$$h'(1) = 2 \cdot 3 \cdot (-2) = -12$$

**c)** $k'(x) = 1 \cdot f(x) + x \cdot f'(x)$:

$$k'(1) = 3 + 1 \cdot (-2) = 1$$

#### Ergebnis

**a)** $g'(1) = 10$
**b)** $h'(1) = -12$
**c)** $k'(1) = 1$

<!-- pruefen: g'(1) = 10 -->
<!-- pruefen: h'(1) = -12 -->
<!-- pruefen: k'(1) = 1 -->
