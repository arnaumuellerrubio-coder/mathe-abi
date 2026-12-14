---
titel: Ableitungsregeln
untertitel: Potenzregel, Summen- und Faktorregel, höhere Ableitungen und Schnittwinkel
stichworte: Ableitungsregeln, Potenzregel, negative Exponenten, Bruch ableiten, 1/x, Wurzel ableiten, rationale Exponenten, Summenregel, Faktorregel, Konstantenregel, höhere Ableitungen, zweite Ableitung, dritte Ableitung, Steigungswinkel, Schnittwinkel, Tangente durch einen Punkt, Grundlagen, E-Phase
---

## Worum geht's {#worum}

Mit der h-Methode jede Ableitung einzeln auszurechnen, wäre mühsam. Zum Glück gibt es wenige **Regeln**, mit denen du fast alle Funktionen der Oberstufe ableiten kannst. Die wichtigste ist die **Potenzregel**: Exponent nach vorne, Exponent um eins verringern.

Sie gilt nicht nur für $x^2$ oder $x^5$, sondern auch für **Brüche** und **Wurzeln** – wenn du sie vorher als Potenz schreibst:

$$\frac{1}{x^2} = x^{-2}, \qquad \sqrt{x} = x^{\frac{1}{2}}$$

> **Typischer Fehler:** $\frac{1}{x^2}$ „direkt“ ableiten und $\frac{1}{2x}$ schreiben. Erst umschreiben, dann ableiten: $\left(x^{-2}\right)' = -2x^{-3} = -\frac{2}{x^3}$.

## Definitionen und Formeln {#formeln .formeln}

**Potenzregel** (für jede reelle Zahl $r$):

$$f(x) = x^r \quad\Rightarrow\quad f'(x) = r \cdot x^{r-1}$$

**Wichtige Spezialfälle:**

| $f(x)$ | $f'(x)$ |
|---|---|
| $c$ (Konstante) | $0$ |
| $x$ | $1$ |
| $\frac{1}{x} = x^{-1}$ | $-\frac{1}{x^2}$ |
| $\sqrt{x} = x^{\frac{1}{2}}$ | $\frac{1}{2\sqrt{x}}$ |

**Faktorregel:** $(c \cdot f)' = c \cdot f'$

**Summenregel:** $(f + g)' = f' + g'$

**Höhere Ableitungen:** $f''$ ist die Ableitung von $f'$, $f'''$ die von $f''$ usw.

**Steigungswinkel** einer Geraden oder Tangente mit Steigung $m$:

$$\tan(\alpha) = m$$

**Schnittwinkel** zweier Graphen in einem Schnittpunkt: der Winkel zwischen den beiden Tangenten. Mit den Steigungswinkeln $\alpha_1$, $\alpha_2$ ist er $|\alpha_1 - \alpha_2|$ – oder $180°$ minus diesen Wert, falls er über $90°$ liegt.

## Beispiel: Umschreiben und ableiten {#beispiel .beispiel}

**Aufgabe:** Leite $f(x) = 3x^4 - \frac{2}{x} + \sqrt{x}$ ab und berechne $f'(1)$.

**Umschreiben:**

$$f(x) = 3x^4 - 2x^{-1} + x^{\frac{1}{2}}$$

**Ableiten** mit Potenz-, Faktor- und Summenregel:

$$\begin{aligned} f'(x) &= 12x^3 + 2x^{-2} + \tfrac{1}{2}x^{-\frac{1}{2}} \\ &= 12x^3 + \frac{2}{x^2} + \frac{1}{2\sqrt{x}} \end{aligned}$$

**Wert:**

$$f'(1) = 12 + 2 + \tfrac{1}{2} = 14{,}5$$

<!-- pruefen: f_strich_1 = 14,5 -->

## Aufgaben {#aufgaben}

### Potenzregel {#potenzregel .basis}

Leite ab und berechne jeweils den Wert der Ableitung an der angegebenen Stelle.

**a)** $f(x) = x^5$, Stelle $2$

**b)** $f(x) = \frac{1}{x^2}$, Stelle $2$

**c)** $f(x) = \sqrt{x}$, Stelle $4$

**d)** $f(x) = x\sqrt{x}$, Stelle $4$

#### Hinweis

d) $x\sqrt{x} = x^1 \cdot x^{\frac{1}{2}} = x^{\frac{3}{2}}$.

#### Lösungsweg

**a)** $f'(x) = 5x^4$, $f'(2) = 5 \cdot 16 = 80$

**b)** $f(x) = x^{-2}$, $f'(x) = -2x^{-3} = -\frac{2}{x^3}$, $f'(2) = -\frac{2}{8} = -\frac{1}{4}$

**c)** $f'(x) = \frac{1}{2\sqrt{x}}$, $f'(4) = \frac{1}{4}$

**d)** $f'(x) = \frac{3}{2}x^{\frac{1}{2}} = \frac{3}{2}\sqrt{x}$, $f'(4) = \frac{3}{2} \cdot 2 = 3$

#### Ergebnis

**a)** $80$ **b)** $-\frac{1}{4}$ **c)** $\frac{1}{4}$ **d)** $3$

<!-- pruefen: a = 80 -->
<!-- pruefen: b = -1/4 -->
<!-- pruefen: c = 1/4 -->
<!-- pruefen: d = 3 -->

### Summen- und Faktorregel {#summe .basis}

Bestimme $f'(x)$ und $g'(x)$ sowie $f'(1)$ und $g'(1)$.

$$f(x) = 4x^3 - 5x^2 + 7x - 2$$

$$g(x) = \frac{2}{x} + 3\sqrt{x}$$

#### Hinweis

Jeden Summanden einzeln ableiten, Faktoren bleiben stehen. Die Konstante $-2$ fällt weg.

#### Lösungsweg

$$f'(x) = 12x^2 - 10x + 7, \qquad f'(1) = 9$$

$$\begin{aligned} g'(x) &= -\frac{2}{x^2} + \frac{3}{2\sqrt{x}} \\ g'(1) &= -2 + 1{,}5 = -0{,}5 \end{aligned}$$

#### Ergebnis

$f'(1) = 9$, $g'(1) = -0{,}5$

<!-- pruefen: f1 = 9 -->
<!-- pruefen: g1 = -0,5 -->

### Höhere Ableitungen {#hoehere .basis}

Gegeben ist $f(x) = x^4 - 2x^3 + x$.

**a)** Bestimme $f'$, $f''$, $f'''$ und $f^{(4)}$.

**b)** Berechne $f''(2)$ und $f'''(1)$.

**c)** Was ist $f^{(5)}(x)$?

#### Hinweis

Einfach immer weiter ableiten.

#### Lösungsweg

**a)**

$$\begin{aligned} f'(x) &= 4x^3 - 6x^2 + 1 \\ f''(x) &= 12x^2 - 12x \\ f'''(x) &= 24x - 12 \\ f^{(4)}(x) &= 24 \end{aligned}$$

**b)** $f''(2) = 48 - 24 = 24$ und $f'''(1) = 24 - 12 = 12$.

**c)** $f^{(5)}(x) = 0$ – die Ableitung einer Konstanten.

#### Ergebnis

**b)** $f''(2) = 24$, $f'''(1) = 12$ **c)** $0$

<!-- pruefen: f2_2 = 24 -->
<!-- pruefen: f3_1 = 12 -->

### Schnittwinkel {#schnittwinkel .mittel}

**a)** Unter welchem Winkel schneidet der Graph von $f(x) = x^2 - 1$ die $x$-Achse bei $x = 1$?

**b)** Die Graphen von $f(x) = x^2$ und $g(x) = 2 - x^2$ schneiden sich im Punkt $S(1 \mid 1)$. Berechne den Schnittwinkel.

Runde auf zwei Nachkommastellen.

#### Hinweis

Steigungswinkel mit $\tan^{-1}$. b) Erst beide Steigungswinkel bestimmen, dann die Differenz. Liegt sie über $90°$, von $180°$ abziehen.

#### Lösungsweg

**a)** $f'(1) = 2$, also $\alpha = \tan^{-1}(2) \approx 63{,}43°$.

**b)** $f'(1) = 2$: $\alpha_1 \approx 63{,}43°$. $g'(1) = -2$: $\alpha_2 \approx -63{,}43°$.

Differenz: $126{,}87°$. Das ist über $90°$, also ist der Schnittwinkel

$$180° - 126{,}87° = 53{,}13°$$

#### Ergebnis

**a)** $\approx 63{,}43°$ **b)** $\approx 53{,}13°$

<!-- pruefen: a = 63,43 -->
<!-- pruefen: b = 53,13 -->

### Erst umformen {#umformen .mittel}

Forme so um, dass du die Potenzregel anwenden kannst, und bestimme $f'(2)$ bzw. $g'(2)$.

$$f(x) = \frac{x^2 + 1}{x}$$

$$g(x) = (2x - 1)^2$$

#### Hinweis

$f$: Bruch aufteilen. $g$: binomische Formel.

#### Lösungsweg

$f(x) = x + \frac{1}{x}$, also $f'(x) = 1 - \frac{1}{x^2}$ und $f'(2) = 1 - \frac{1}{4} = \frac{3}{4}$.

$g(x) = 4x^2 - 4x + 1$, also $g'(x) = 8x - 4$ und $g'(2) = 12$.

#### Ergebnis

$f'(2) = \frac{3}{4}$, $g'(2) = 12$

<!-- pruefen: f2 = 3/4 -->
<!-- pruefen: g2 = 12 -->

### Tangente durch einen Punkt {#tangente-punkt .abi}

Vom Punkt $Q(-4 \mid 0)$ aus soll eine Tangente an den Graphen von $f(x) = \sqrt{x}$ gelegt werden.

**a)** Bestimme den Berührpunkt $P$.

**b)** Gib die Tangentengleichung an.

#### Hinweis

Allgemeine Tangente im Punkt $(a \mid \sqrt{a})$ aufstellen. Dann soll $Q$ darauf liegen: $x = -4$ einsetzen, $y = 0$ setzen und nach $a$ auflösen.

#### Lösungsweg

**a)** Tangente in $(a \mid \sqrt{a})$ mit $f'(a) = \frac{1}{2\sqrt{a}}$:

$$t(x) = \frac{1}{2\sqrt{a}}(x - a) + \sqrt{a}$$

$Q$ einsetzen und mit $2\sqrt{a}$ multiplizieren:

$$\begin{aligned} 0 &= \frac{-4 - a}{2\sqrt{a}} + \sqrt{a} \\ 0 &= -4 - a + 2a \\ a &= 4 \end{aligned}$$

Berührpunkt $P(4 \mid 2)$.

**b)** $f'(4) = \frac{1}{4}$:

$$t(x) = \tfrac{1}{4}(x - 4) + 2 = \tfrac{1}{4}x + 1$$

Probe: $t(-4) = -1 + 1 = 0$ ✓

#### Ergebnis

**a)** $P(4 \mid 2)$ **b)** $t(x) = \frac{1}{4}x + 1$

<!-- pruefen: a = 4 -->
<!-- pruefen: m = 1/4 -->
<!-- pruefen: b = 1 -->
