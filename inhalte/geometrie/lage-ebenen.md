---
titel: Lage mit Ebenen
untertitel: Durchstoßpunkt, Schnittgerade und Winkel mit Ebenen
stichworte: Lage Gerade Ebene, Durchstoßpunkt, Schnittpunkt Gerade Ebene, Gerade parallel zur Ebene, Gerade liegt in Ebene, Lage zweier Ebenen, Schnittgerade, parallele Ebenen, Winkel zwischen Gerade und Ebene, Winkel zwischen Ebenen, Neigungswinkel, Dachneigung, Schatten, Lichtstrahl, Q2.3
---

## Worum geht's {#worum}

Eine **Gerade** und eine **Ebene** können

- sich in genau einem Punkt schneiden (der Gerade „durchstößt“ die Ebene),
- parallel zueinander sein, ohne gemeinsamen Punkt,
- oder die Gerade liegt ganz **in** der Ebene.

Zwei **Ebenen** sind entweder parallel (oder identisch) oder schneiden sich in einer **Schnittgeraden**.

Mit der **Koordinatenform** der Ebene geht alles am schnellsten: Du setzt die Geradengleichung zeilenweise ein und bekommst eine Gleichung mit nur einer Unbekannten.

> **Typischer Fehler:** Beim Winkel zwischen Gerade und Ebene den **Kosinus** nehmen. Der Normalenvektor steht senkrecht auf der Ebene – deshalb gehört hier der **Sinus** in die Formel. Bei zwei Ebenen ist es dagegen der Kosinus.

## Definitionen und Formeln {#formeln .formeln}

**Gerade $g\colon \vec{x} = \vec{a} + t\vec{u}$ und Ebene $E\colon \vec{n} \cdot \vec{x} = d$:**

Einsetzen der Geradenkoordinaten in $E$ ergibt eine Gleichung für $t$.

| Ergebnis | Lage |
|---|---|
| genau ein $t$ | Schnittpunkt (Durchstoßpunkt) |
| Widerspruch, z. B. $3 = 6$ | $g$ parallel zu $E$ |
| immer wahr, z. B. $6 = 6$ | $g$ liegt in $E$ |

Kurzer Test vorab: Ist $\vec{n} \cdot \vec{u} = 0$, dann ist $g$ parallel zu $E$ oder liegt in $E$.

**Zwei Ebenen:** Sind die Normalenvektoren kollinear, sind die Ebenen parallel oder identisch. Sonst gibt es eine **Schnittgerade**: Man löst das LGS aus beiden Koordinatengleichungen mit einem Parameter. Ihr Richtungsvektor ist $\vec{n}_1 \times \vec{n}_2$.

**Winkel zwischen Gerade und Ebene:**

$$\sin(\alpha) = \frac{|\vec{n} \cdot \vec{u}|}{|\vec{n}| \cdot |\vec{u}|}$$

**Winkel zwischen zwei Ebenen:**

$$\cos(\alpha) = \frac{|\vec{n}_1 \cdot \vec{n}_2|}{|\vec{n}_1| \cdot |\vec{n}_2|}$$

## Beispiel: Durchstoßpunkt {#beispiel .beispiel}

**Aufgabe:** Bestimme den Schnittpunkt der Geraden $g\colon \vec{x} = t \cdot \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$ mit der Ebene $E\colon x_1 - 2x_2 + 4x_3 = 9$.

**Einsetzen:** Die Gerade hat die Koordinaten $x_1 = t$, $x_2 = t$, $x_3 = t$.

$$t - 2t + 4t = 9 \quad\Rightarrow\quad 3t = 9 \quad\Rightarrow\quad t = 3$$

**Schnittpunkt:** $t = 3$ in $g$ einsetzen: $S(3 \mid 3 \mid 3)$.

**Probe:** $3 - 6 + 12 = 9$ ✓

<!-- pruefen: t = 3 -->
<!-- pruefen: S1 = 3 -->

## Aufgaben {#aufgaben}

### Durchstoßpunkt {#durchstoss .basis}

Bestimme den Schnittpunkt von $E\colon 2x_1 + x_2 - x_3 = 4$ und

$$g\colon \vec{x} = \begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix} + t \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$$

#### Hinweis

Koordinaten der Geraden: $x_1 = t$, $x_2 = 1 + t$, $x_3 = 1 + t$.

#### Lösungsweg

$$\begin{aligned} 2t + (1 + t) - (1 + t) &= 4 \\ 2t &= 4 \\ t &= 2 \end{aligned}$$

$S(2 \mid 3 \mid 3)$. Probe: $4 + 3 - 3 = 4$ ✓

#### Ergebnis

$S(2 \mid 3 \mid 3)$

<!-- pruefen: S1 = 2 -->
<!-- pruefen: S2 = 3 -->
<!-- pruefen: S3 = 3 -->

### Parallel oder in der Ebene? {#parallel .basis}

Gegeben ist $E\colon x_1 + x_2 + x_3 = 6$. Untersuche die Lage von $E$ zu

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} + t \begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}$$

$$h\colon \vec{x} = \begin{pmatrix} 2 \\ 2 \\ 2 \end{pmatrix} + t \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}$$

#### Hinweis

Einsetzen – das $t$ fällt jeweils heraus. Dann entscheidet, ob die übrig gebliebene Gleichung stimmt.

#### Lösungsweg

**$g$:** $(1 + t) + (1 - t) + 1 = 6$ ergibt $3 = 6$ – Widerspruch. $g$ ist **parallel** zu $E$.

**$h$:** $(2 + t) + 2 + (2 - t) = 6$ ergibt $6 = 6$ – immer wahr. $h$ **liegt in** $E$.

#### Ergebnis

$g$ ist parallel zu $E$, $h$ liegt in $E$.

<!-- pruefen: g_parallel = ja -->
<!-- pruefen: h_in_E = ja -->

### Winkel zwischen Gerade und Ebene {#winkel .mittel}

Berechne den Winkel zwischen $E\colon 2x_1 + x_2 + 2x_3 = 5$ und einer Geraden mit dem Richtungsvektor $\vec{u} = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}$. Runde auf zwei Nachkommastellen.

#### Hinweis

Sinus, nicht Kosinus. $|\vec{n}| = 3$.

#### Lösungsweg

$\vec{n} \cdot \vec{u} = 2 + 0 + 2 = 4$, $|\vec{n}| = 3$, $|\vec{u}| = \sqrt{2}$:

$$\begin{aligned} \sin(\alpha) &= \frac{4}{3\sqrt{2}} \approx 0{,}9428 \\ \alpha &\approx 70{,}53° \end{aligned}$$

#### Ergebnis

$\alpha \approx 70{,}53°$

<!-- pruefen: winkel = 70,53 -->

### Schnittgerade zweier Ebenen {#schnittgerade .mittel}

Bestimme eine Gleichung der Schnittgeraden von $E_1\colon x_1 + x_2 + x_3 = 3$ und $E_2\colon x_1 - x_2 = 1$.

#### Hinweis

Zwei Gleichungen, drei Unbekannte: Setze $x_2 = t$ und drücke $x_1$ und $x_3$ durch $t$ aus.

#### Lösungsweg

Aus $E_2$: $x_1 = 1 + t$. In $E_1$: $1 + t + t + x_3 = 3$, also $x_3 = 2 - 2t$.

$$s\colon \vec{x} = \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix} + t \begin{pmatrix} 1 \\ 1 \\ -2 \end{pmatrix}$$

Kontrolle: $\vec{n}_1 \times \vec{n}_2 = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} \times \begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \\ -2 \end{pmatrix}$ ✓

#### Ergebnis

zum Beispiel $s\colon \vec{x} = \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix} + t \begin{pmatrix} 1 \\ 1 \\ -2 \end{pmatrix}$

<!-- pruefen: u1 = 1 -->
<!-- pruefen: u2 = 1 -->
<!-- pruefen: u3 = -2 -->

### Dachneigung {#dachneigung .abi}

Die Dachfläche aus dem Block „Ebenen“ liegt in der Ebene $D\colon -2x_2 + 3x_3 = 12$ (Angaben in m). Der Dachboden liegt in der Ebene $B\colon x_3 = 4$.

**a)** Berechne den Neigungswinkel des Daches gegenüber der Waagrechten. Runde auf zwei Nachkommastellen.

**b)** Bestimme die Schnittgerade von $D$ und $B$ (die Traufkante).

#### Hinweis

a) Die Waagrechte hat den Normalenvektor $\begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}$. b) $x_3 = 4$ in $D$ einsetzen.

#### Lösungsweg

**a)**

$$\begin{aligned} \cos(\alpha) &= \frac{|0 + 0 + 3|}{\sqrt{13} \cdot 1} = \frac{3}{\sqrt{13}} \\ \alpha &\approx 33{,}69° \end{aligned}$$

**b)** $-2x_2 + 12 = 12$ ergibt $x_2 = 0$. $x_1$ ist beliebig:

$$k\colon \vec{x} = \begin{pmatrix} 0 \\ 0 \\ 4 \end{pmatrix} + t \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$$

Die Traufkante verläuft entlang der $x_1$-Achse in $4\,\text{m}$ Höhe.

#### Ergebnis

**a)** $\alpha \approx 33{,}69°$
**b)** $k\colon \vec{x} = \begin{pmatrix} 0 \\ 0 \\ 4 \end{pmatrix} + t \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$

<!-- pruefen: winkel = 33,69 -->
<!-- pruefen: x2 = 0 -->

### Schatten eines Mastes {#schatten .abi}

Die Spitze eines Mastes befindet sich im Punkt $P(4 \mid 2 \mid 6)$. Sonnenlicht fällt in Richtung $\vec{v} = \begin{pmatrix} -1 \\ -1 \\ -2 \end{pmatrix}$ ein.

**a)** Bestimme den Schattenpunkt der Spitze auf dem ebenen Boden $x_3 = 0$.

**b)** Neben dem Mast steht eine schräge Wand in der Ebene $W\colon x_1 + x_3 = 4$. Bestimme, wo der Lichtstrahl durch die Spitze auf die Wand trifft.

**c)** Entscheide, ob der Schatten der Spitze auf dem Boden oder auf der Wand zu sehen ist.

#### Hinweis

Lichtstrahl: $\vec{x} = \vec{p} + t\vec{v}$ mit $t > 0$. Das Licht trifft zuerst auf das Hindernis mit dem **kleineren** $t$.

#### Lösungsweg

Strahl: $x_1 = 4 - t$, $x_2 = 2 - t$, $x_3 = 6 - 2t$.

**a)** $6 - 2t = 0$ ergibt $t = 3$: Schattenpunkt $(1 \mid -1 \mid 0)$.

**b)** $(4 - t) + (6 - 2t) = 4$ ergibt $t = 2$: Treffpunkt $(2 \mid 0 \mid 2)$.

**c)** Die Wand wird schon bei $t = 2$ erreicht, der Boden erst bei $t = 3$. Der Schatten liegt **auf der Wand** im Punkt $(2 \mid 0 \mid 2)$.

#### Ergebnis

**a)** $(1 \mid -1 \mid 0)$
**b)** $(2 \mid 0 \mid 2)$
**c)** auf der Wand, denn $t = 2 < 3$

<!-- pruefen: boden1 = 1 -->
<!-- pruefen: boden2 = -1 -->
<!-- pruefen: wand1 = 2 -->
<!-- pruefen: wand3 = 2 -->
<!-- pruefen: auf_wand = ja -->
