---
titel: Geraden im Raum
untertitel: Parametergleichung, Punktprobe, Strecken und Spurpunkte
stichworte: Gerade, Geradengleichung, Parametergleichung, Parameterform, Stützvektor, Ortsvektor, Richtungsvektor, Parameter, Punktprobe, Punkt auf Gerade, Strecke, Teilungspunkt, Spurpunkt, Koordinatenebene, Flugbahn, Bewegung, Q2.3
---

## Worum geht's {#worum}

Eine Gerade im Raum beschreibst du wie eine Wegbeschreibung: „Starte am Punkt $A$ und laufe beliebig weit in Richtung $\vec{u}$ – vorwärts oder rückwärts.“

$$g\colon \vec{x} = \vec{a} + r \cdot \vec{u}$$

Jeder Wert des **Parameters** $r$ liefert einen Punkt der Geraden: $r = 0$ gibt $A$, $r = 1$ den Punkt einen Richtungsvektor weiter, $r = -1$ einen zurück.

Viele Abi-Aufgaben haben eine **Bewegung** als Hintergrund (Flugzeug, Drohne, Boot). Dann ist der Parameter oft die **Zeit** $t$, und der Richtungsvektor gibt an, wie weit man pro Zeiteinheit kommt.

> **Typischer Fehler:** Bei der **Punktprobe** nur eine Zeile ausrechnen. Du bekommst aus jeder Zeile einen Wert für $r$ – der Punkt liegt nur dann auf der Geraden, wenn **alle drei Werte gleich** sind.

## Definitionen und Formeln {#formeln .formeln}

**Parametergleichung** einer Geraden durch $A$ und $B$:

$$g\colon \vec{x} = \vec{a} + r \cdot \overrightarrow{AB}, \quad r \in \mathbb{R}$$

- $\vec{a}$: **Stützvektor** (Ortsvektor eines Punktes der Geraden)
- $\vec{u} = \overrightarrow{AB}$: **Richtungsvektor**

Eine Gerade hat viele Gleichungen: Jeder Punkt der Geraden taugt als Stützpunkt, jedes Vielfache $\neq \vec{0}$ von $\vec{u}$ als Richtungsvektor.

**Punktprobe:** $P$ liegt auf $g$, wenn $\vec{p} = \vec{a} + r\vec{u}$ für **ein** $r$ in allen drei Zeilen gilt.

**Strecke** $\overline{AB}$: dieselbe Gleichung, aber nur $0 \le r \le 1$.

**Spurpunkte** – dort durchstößt die Gerade die Koordinatenebenen:

| Ebene | Bedingung |
|---|---|
| $x_1x_2$-Ebene | $x_3 = 0$ |
| $x_1x_3$-Ebene | $x_2 = 0$ |
| $x_2x_3$-Ebene | $x_1 = 0$ |

Die Bedingung liefert $r$, Einsetzen liefert den Punkt.

## Beispiel: Gerade durch zwei Punkte {#beispiel .beispiel}

**Aufgabe:** Stelle eine Gleichung der Geraden $g$ durch $A(1 \mid 2 \mid 3)$ und $B(3 \mid 3 \mid 1)$ auf. Prüfe, ob $P(5 \mid 4 \mid -1)$ und $Q(3 \mid 3 \mid 2)$ auf $g$ liegen.

**Gleichung:** $\overrightarrow{AB} = \begin{pmatrix} 2 \\ 1 \\ -2 \end{pmatrix}$, also

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix} + r \cdot \begin{pmatrix} 2 \\ 1 \\ -2 \end{pmatrix}$$

**Punktprobe für $P$:**

$$\begin{aligned} 5 &= 1 + 2r \;\Rightarrow\; r = 2 \\ 4 &= 2 + r \;\Rightarrow\; r = 2 \\ -1 &= 3 - 2r \;\Rightarrow\; r = 2 \end{aligned}$$

Dreimal $r = 2$: $P$ liegt auf $g$.

**Punktprobe für $Q$:**

$$\begin{aligned} 3 &= 1 + 2r \;\Rightarrow\; r = 1 \\ 3 &= 2 + r \;\Rightarrow\; r = 1 \\ 2 &= 3 - 2r \;\Rightarrow\; r = 0{,}5 \end{aligned}$$

Widerspruch: $Q$ liegt nicht auf $g$.

<!-- pruefen: u1 = 2 -->
<!-- pruefen: u2 = 1 -->
<!-- pruefen: u3 = -2 -->
<!-- pruefen: r_P = 2 -->
<!-- pruefen: q_auf = nein -->

## Aufgaben {#aufgaben}

### Gerade aufstellen {#aufstellen .basis}

**a)** Stelle eine Gleichung der Geraden $g$ durch $A(2 \mid 0 \mid 1)$ und $B(4 \mid 3 \mid -1)$ auf.

**b)** Bestimme die Punkte von $g$ für $r = 2$ und $r = -1$.

#### Hinweis

Richtungsvektor $\overrightarrow{AB} = \vec{b} - \vec{a}$. Für b) den Wert von $r$ einsetzen.

#### Lösungsweg

**a)**

$$g\colon \vec{x} = \begin{pmatrix} 2 \\ 0 \\ 1 \end{pmatrix} + r \cdot \begin{pmatrix} 2 \\ 3 \\ -2 \end{pmatrix}$$

**b)** $r = 2$: $(2 + 4 \mid 0 + 6 \mid 1 - 4) = (6 \mid 6 \mid -3)$.

$r = -1$: $(2 - 2 \mid 0 - 3 \mid 1 + 2) = (0 \mid -3 \mid 3)$.

#### Ergebnis

**a)** $\vec{x} = \begin{pmatrix} 2 \\ 0 \\ 1 \end{pmatrix} + r \cdot \begin{pmatrix} 2 \\ 3 \\ -2 \end{pmatrix}$
**b)** $(6 \mid 6 \mid -3)$ und $(0 \mid -3 \mid 3)$

<!-- pruefen: u1 = 2 -->
<!-- pruefen: u2 = 3 -->
<!-- pruefen: u3 = -2 -->
<!-- pruefen: P1 = 6 -->
<!-- pruefen: P3 = -3 -->
<!-- pruefen: Q2 = -3 -->

### Punktprobe {#punktprobe .basis}

Gegeben ist $g\colon \vec{x} = \begin{pmatrix} 1 \\ -1 \\ 2 \end{pmatrix} + r \cdot \begin{pmatrix} 2 \\ 1 \\ 3 \end{pmatrix}$.

Prüfe, ob $P(5 \mid 1 \mid 8)$ und $Q(3 \mid 0 \mid 4)$ auf $g$ liegen.

#### Hinweis

Jede Zeile nach $r$ auflösen und vergleichen.

#### Lösungsweg

**$P$:** $5 = 1 + 2r$ ergibt $r = 2$. $1 = -1 + r$ ergibt $r = 2$. $8 = 2 + 3r$ ergibt $r = 2$. $P$ liegt auf $g$ (mit $r = 2$).

**$Q$:** $3 = 1 + 2r$ ergibt $r = 1$. $0 = -1 + r$ ergibt $r = 1$. $4 = 2 + 3r$ ergibt $r = \frac{2}{3}$. Widerspruch: $Q$ liegt nicht auf $g$.

#### Ergebnis

$P$ liegt auf $g$ ($r = 2$), $Q$ nicht.

<!-- pruefen: p_auf = ja -->
<!-- pruefen: r_P = 2 -->
<!-- pruefen: q_auf = nein -->

### Punkte auf einer Strecke {#strecke .mittel}

Gegeben sind $A(1 \mid 2 \mid 0)$ und $B(7 \mid -1 \mid 6)$.

**a)** Bestimme den Punkt $T$, der die Strecke $\overline{AB}$ im Verhältnis $1 : 2$ teilt (also ein Drittel des Weges von $A$ nach $B$).

**b)** Prüfe, ob $C(4 \mid 0{,}5 \mid 3)$ und $D(9 \mid -2 \mid 8)$ auf der Strecke $\overline{AB}$ liegen.

#### Hinweis

$\vec{x} = \vec{a} + r \cdot \overrightarrow{AB}$ mit $0 \le r \le 1$. Ein Drittel des Weges heißt $r = \frac{1}{3}$.

#### Lösungsweg

$\overrightarrow{AB} = \begin{pmatrix} 6 \\ -3 \\ 6 \end{pmatrix}$.

**a)** $r = \frac{1}{3}$: $(1 + 2 \mid 2 - 1 \mid 0 + 2)$, also $T(3 \mid 1 \mid 2)$.

**b)** $C$: Alle drei Zeilen liefern $r = 0{,}5$. Wegen $0 \le 0{,}5 \le 1$ liegt $C$ auf der Strecke (genau in der Mitte).

$D$: Alle drei Zeilen liefern $r = \frac{4}{3}$. $D$ liegt auf der Geraden $AB$, aber wegen $\frac{4}{3} > 1$ **nicht** auf der Strecke – er liegt hinter $B$.

#### Ergebnis

**a)** $T(3 \mid 1 \mid 2)$
**b)** $C$ liegt auf der Strecke ($r = 0{,}5$). $D$ liegt auf der Geraden, aber nicht auf der Strecke ($r = \frac{4}{3}$).

<!-- pruefen: T1 = 3 -->
<!-- pruefen: T2 = 1 -->
<!-- pruefen: T3 = 2 -->
<!-- pruefen: c_strecke = ja -->
<!-- pruefen: d_gerade = ja -->
<!-- pruefen: d_strecke = nein -->

### Spurpunkte {#spurpunkte .mittel}

Bestimme die Spurpunkte der Geraden

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 2 \\ 4 \end{pmatrix} + r \cdot \begin{pmatrix} 1 \\ -1 \\ 2 \end{pmatrix}$$

#### Hinweis

Für den Spurpunkt in der $x_1x_2$-Ebene muss die dritte Koordinate null sein: $4 + 2r = 0$.

#### Lösungsweg

**$x_1x_2$-Ebene:** $4 + 2r = 0$ ergibt $r = -2$: $S_{12}(-1 \mid 4 \mid 0)$.

**$x_1x_3$-Ebene:** $2 - r = 0$ ergibt $r = 2$: $S_{13}(3 \mid 0 \mid 8)$.

**$x_2x_3$-Ebene:** $1 + r = 0$ ergibt $r = -1$: $S_{23}(0 \mid 3 \mid 2)$.

#### Ergebnis

$S_{12}(-1 \mid 4 \mid 0)$, $S_{13}(3 \mid 0 \mid 8)$, $S_{23}(0 \mid 3 \mid 2)$

<!-- pruefen: S12_1 = -1 -->
<!-- pruefen: S12_2 = 4 -->
<!-- pruefen: S13_1 = 3 -->
<!-- pruefen: S13_3 = 8 -->
<!-- pruefen: S23_2 = 3 -->
<!-- pruefen: S23_3 = 2 -->

### Flugbahn {#flugbahn .abi}

Ein Flugzeug fliegt geradlinig mit konstanter Geschwindigkeit. Zum Zeitpunkt $t = 0$ ist es im Punkt $P(10 \mid 20 \mid 3)$, eine Minute später im Punkt $Q(16 \mid 28 \mid 3{,}5)$ (Angaben in km; die $x_3$-Koordinate ist die Höhe).

**a)** Stelle eine Gleichung der Flugbahn auf, bei der der Parameter $t$ die Zeit in Minuten ist.

**b)** Berechne die Geschwindigkeit in $\frac{\text{km}}{\text{h}}$. Runde auf ganze Zahlen.

**c)** Bestimme, wann und wo das Flugzeug eine Höhe von $6\,\text{km}$ erreicht.

**d)** Am Boden steht im Punkt $T(40 \mid 60 \mid 0)$ ein Funkturm. Untersuche, ob das Flugzeug genau über den Turm fliegt, und gib gegebenenfalls die Flughöhe dort an.

#### Hinweis

Richtungsvektor = Weg in einer Minute = $\overrightarrow{PQ}$. Geschwindigkeit = Länge dieses Vektors pro Minute. Für d): Die ersten beiden Koordinaten müssen zum Turm passen, die Höhe ist egal.

#### Lösungsweg

**a)**

$$f\colon \vec{x} = \begin{pmatrix} 10 \\ 20 \\ 3 \end{pmatrix} + t \cdot \begin{pmatrix} 6 \\ 8 \\ 0{,}5 \end{pmatrix}$$

**b)** $\left|\overrightarrow{PQ}\right| = \sqrt{36 + 64 + 0{,}25} = \sqrt{100{,}25} \approx 10{,}012$ km pro Minute. Mal $60$: etwa $601\,\frac{\text{km}}{\text{h}}$.

**c)** $3 + 0{,}5t = 6$ ergibt $t = 6$. Ort: $(10 + 36 \mid 20 + 48 \mid 6) = (46 \mid 68 \mid 6)$.

**d)** $10 + 6t = 40$ ergibt $t = 5$; $20 + 8t = 60$ ergibt $t = 5$ ✓. Nach 5 Minuten ist das Flugzeug genau über dem Turm, in der Höhe $3 + 2{,}5 = 5{,}5\,\text{km}$.

#### Ergebnis

**a)** $\vec{x} = \begin{pmatrix} 10 \\ 20 \\ 3 \end{pmatrix} + t \cdot \begin{pmatrix} 6 \\ 8 \\ 0{,}5 \end{pmatrix}$
**b)** etwa $601\,\frac{\text{km}}{\text{h}}$
**c)** nach $6$ Minuten im Punkt $(46 \mid 68 \mid 6)$
**d)** Ja, nach $5$ Minuten in $5{,}5\,\text{km}$ Höhe.

<!-- pruefen: v = 601 -->
<!-- pruefen: t_6 = 6 -->
<!-- pruefen: ort1 = 46 -->
<!-- pruefen: ort2 = 68 -->
<!-- pruefen: ueber_turm = ja -->
<!-- pruefen: hoehe = 5,5 -->

### Punkt mit Parameter {#parameter .abi}

Gegeben ist $g\colon \vec{x} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix} + r \cdot \begin{pmatrix} 2 \\ 1 \\ 2 \end{pmatrix}$ und der Punkt $P_a(5 \mid a \mid 7)$.

**a)** Bestimme $a$ so, dass $P_a$ auf $g$ liegt.

**b)** Begründe, dass es keinen Wert von $a$ gibt, für den $R_a(5 \mid a \mid 8)$ auf $g$ liegt.

#### Hinweis

Die Zeilen ohne $a$ legen $r$ fest.

#### Lösungsweg

**a)** Erste Zeile: $5 = 1 + 2r$, also $r = 2$. Dritte Zeile: $3 + 4 = 7$ ✓. Zweite Zeile: $a = 2 + 2 = 4$.

**b)** Erste Zeile: $r = 2$. Dritte Zeile: $3 + 2 \cdot 2 = 7 \neq 8$. Egal welches $a$ – die dritte Zeile passt nie.

#### Ergebnis

**a)** $a = 4$
**b)** Die erste Zeile erzwingt $r = 2$, dann liefert die dritte Zeile $7 \neq 8$.

<!-- pruefen: a = 4 -->
<!-- pruefen: r_moeglich = nein -->
