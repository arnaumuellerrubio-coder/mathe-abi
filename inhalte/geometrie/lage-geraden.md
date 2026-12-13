---
titel: Lage von Geraden
untertitel: Parallel, identisch, schneidend oder windschief
stichworte: Lagebeziehung, Lage zweier Geraden, parallel, echt parallel, identisch, schneidend, Schnittpunkt, windschief, gleichsetzen, Richtungsvektoren kollinear, Flugbahnen, Kollision, Abstand zweier Flugzeuge, Parameter, Q2.3
---

## Worum geht's {#worum}

Zwei Geraden im Raum können auf **vier** Arten zueinander liegen:

- **identisch** – es ist dieselbe Gerade, nur anders aufgeschrieben
- **echt parallel** – gleiche Richtung, aber kein gemeinsamer Punkt
- **schneidend** – genau ein gemeinsamer Punkt
- **windschief** – weder parallel noch schneidend. Das gibt es nur im Raum: Denk an eine Straße und eine Brücke, die quer darüber führt.

Du entscheidest in **zwei Schritten**: Erst die Richtungsvektoren vergleichen, dann – je nach Ergebnis – eine Punktprobe oder ein Gleichsetzen.

> **Typischer Fehler:** Beim Gleichsetzen für **beide** Geraden denselben Parameter verwenden. Die Geraden haben **unabhängige** Parameter – nenne sie $r$ und $s$. Sonst findest du nur Punkte, die beide Geraden „zur selben Zeit“ erreichen.

## Definitionen und Formeln {#formeln .formeln}

Gegeben sind $g\colon \vec{x} = \vec{a} + r\vec{u}$ und $h\colon \vec{x} = \vec{b} + s\vec{v}$.

**Schritt 1: Sind $\vec{u}$ und $\vec{v}$ kollinear?**

**Ja** → parallel oder identisch. Punktprobe mit dem Stützpunkt $B$ von $h$ in $g$:

- $B$ liegt auf $g$ → **identisch**
- $B$ liegt nicht auf $g$ → **echt parallel**

**Nein** → schneidend oder windschief. Gleichsetzen:

$$\vec{a} + r\vec{u} = \vec{b} + s\vec{v}$$

Das sind drei Gleichungen für $r$ und $s$.

- Eine Lösung → **schneidend**. Den Schnittpunkt bekommst du, indem du $r$ in $g$ (oder $s$ in $h$) einsetzt.
- Widerspruch → **windschief**.

**Übersicht:**

| Richtungen kollinear? | gemeinsame Punkte | Lage |
|---|---|---|
| ja | alle | identisch |
| ja | keine | echt parallel |
| nein | einer | schneidend |
| nein | keine | windschief |

## Beispiel: Schnittpunkt bestimmen {#beispiel .beispiel}

**Aufgabe:** Untersuche die Lage von

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix} + r \begin{pmatrix} 1 \\ 2 \\ -1 \end{pmatrix}$$

$$h\colon \vec{x} = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} + s \begin{pmatrix} 2 \\ 1 \\ 1 \end{pmatrix}$$

**Schritt 1:** Die Richtungsvektoren sind nicht kollinear (aus der ersten Zeile $2 = 2 \cdot 1$, aus der zweiten $1 \neq 2 \cdot 2$).

**Schritt 2:** Gleichsetzen:

$$\begin{aligned} \text{I:}\quad 1 + r &= 2s \\ \text{II:}\quad 2r &= 1 + s \\ \text{III:}\quad 2 - r &= s \end{aligned}$$

I + III: $3 = 3s$, also $s = 1$ und $r = 1$. Probe in II: $2 = 2$ ✓

**Schnittpunkt:** $r = 1$ in $g$: $S(2 \mid 2 \mid 1)$.

<!-- pruefen: r = 1 -->
<!-- pruefen: s = 1 -->
<!-- pruefen: S1 = 2 -->
<!-- pruefen: S2 = 2 -->
<!-- pruefen: S3 = 1 -->

## Aufgaben {#aufgaben}

### Parallel oder identisch? {#parallel .basis}

Gegeben ist $g\colon \vec{x} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix} + r \begin{pmatrix} 2 \\ -1 \\ 4 \end{pmatrix}$.

Untersuche die Lage von $g$ zu

$$h\colon \vec{x} = \begin{pmatrix} 5 \\ 0 \\ 11 \end{pmatrix} + s \begin{pmatrix} -4 \\ 2 \\ -8 \end{pmatrix}$$

$$k\colon \vec{x} = t \begin{pmatrix} 2 \\ -1 \\ 4 \end{pmatrix}$$

#### Hinweis

Alle drei Richtungsvektoren sind kollinear. Mach jeweils die Punktprobe mit dem Stützpunkt in $g$. Der Stützpunkt von $k$ ist der Ursprung.

#### Lösungsweg

**$h$:** $\begin{pmatrix} -4 \\ 2 \\ -8 \end{pmatrix} = -2 \begin{pmatrix} 2 \\ -1 \\ 4 \end{pmatrix}$: kollinear. Punktprobe $(5 \mid 0 \mid 11)$ in $g$: alle Zeilen liefern $r = 2$. **Identisch.**

**$k$:** gleicher Richtungsvektor. Punktprobe $(0 \mid 0 \mid 0)$ in $g$: Erste Zeile $r = -\frac{1}{2}$, zweite Zeile $r = 2$. Widerspruch: **echt parallel**.

#### Ergebnis

$g$ und $h$ sind identisch, $g$ und $k$ sind echt parallel.

<!-- pruefen: h_identisch = ja -->
<!-- pruefen: k_identisch = nein -->

### Schnittpunkt {#schnittpunkt .mittel}

Zeige, dass sich die Geraden schneiden, und bestimme den Schnittpunkt.

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix} + r \begin{pmatrix} 1 \\ -1 \\ 2 \end{pmatrix}$$

$$h\colon \vec{x} = \begin{pmatrix} 2 \\ -3 \\ 3 \end{pmatrix} + s \begin{pmatrix} 1 \\ 2 \\ 1 \end{pmatrix}$$

#### Hinweis

Gleichsetzen und zwei Gleichungen nach $r$ und $s$ lösen. Die dritte ist die Probe.

#### Lösungsweg

Nicht kollinear (erste Zeile Faktor $1$, zweite Faktor $-2$).

$$\begin{aligned} \text{I:}\quad 1 + r &= 2 + s \\ \text{II:}\quad 1 - r &= -3 + 2s \\ \text{III:}\quad 2r &= 3 + s \end{aligned}$$

I + II: $2 = -1 + 3s$, also $s = 1$ und $r = 2$. Probe in III: $4 = 4$ ✓

Schnittpunkt ($r = 2$ in $g$): $S(3 \mid -1 \mid 4)$.

#### Ergebnis

Die Geraden schneiden sich in $S(3 \mid -1 \mid 4)$ ($r = 2$, $s = 1$).

<!-- pruefen: S1 = 3 -->
<!-- pruefen: S2 = -1 -->
<!-- pruefen: S3 = 4 -->

### Windschief {#windschief .mittel}

Zeige, dass die Geraden windschief sind.

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} + r \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}$$

$$h\colon \vec{x} = \begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix} + s \begin{pmatrix} 1 \\ -1 \\ 1 \end{pmatrix}$$

#### Hinweis

Zuerst zeigen, dass die Richtungen nicht kollinear sind. Dann führt das Gleichsetzen auf einen Widerspruch.

#### Lösungsweg

Richtungen: Erste Zeile Faktor $1$, zweite Faktor $-1$ – nicht kollinear.

$$\begin{aligned} \text{I:}\quad 1 + r &= s \\ \text{II:}\quad r &= 1 - s \\ \text{III:}\quad 0 &= 1 + s \end{aligned}$$

Aus III: $s = -1$. Aus II: $r = 2$. In I: $3 = -1$ – Widerspruch.

Keine gemeinsamen Punkte und nicht parallel: **windschief**.

#### Ergebnis

Nicht kollinear und kein Schnittpunkt ($3 \neq -1$): windschief.

<!-- pruefen: kollinear = nein -->
<!-- pruefen: schnittpunkt = nein -->

### Zwei Flugzeuge {#flugzeuge .abi}

Zwei Flugzeuge fliegen geradlinig. Ihre Positionen ($t$ in Minuten, Koordinaten in km, $x_3$ = Höhe) sind

$$F_1\colon \vec{x} = \begin{pmatrix} 0 \\ 0 \\ 5 \end{pmatrix} + t \begin{pmatrix} 4 \\ 3 \\ 0 \end{pmatrix}$$

$$F_2\colon \vec{x} = \begin{pmatrix} 20 \\ 0 \\ 6 \end{pmatrix} + t \begin{pmatrix} -2 \\ 6 \\ -0{,}5 \end{pmatrix}$$

**a)** Zeige, dass sich die Flugbahnen schneiden, und bestimme den Schnittpunkt.

**b)** Untersuche, ob es zu einer Kollision kommt.

**c)** Berechne den Abstand der Flugzeuge nach 3 Minuten. Runde auf drei Nachkommastellen.

#### Hinweis

Für a) die **Bahnen** untersuchen – also verschiedene Parameter verwenden ($t_1$ und $t_2$). Eine Kollision gibt es nur, wenn beide **zur selben Zeit** am Schnittpunkt sind.

#### Lösungsweg

**a)** Gleichsetzen mit $t_1$ und $t_2$:

$$\begin{aligned} \text{I:}\quad 4t_1 &= 20 - 2t_2 \\ \text{II:}\quad 3t_1 &= 6t_2 \\ \text{III:}\quad 5 &= 6 - 0{,}5t_2 \end{aligned}$$

Aus III: $t_2 = 2$. Aus II: $t_1 = 4$. Probe in I: $16 = 16$ ✓

Schnittpunkt: $S(16 \mid 12 \mid 5)$.

**b)** $F_1$ ist nach 4 Minuten in $S$, $F_2$ schon nach 2 Minuten. Sie sind nicht gleichzeitig dort: **keine Kollision**.

**c)** Nach 3 Minuten: $F_1$ bei $(12 \mid 9 \mid 5)$, $F_2$ bei $(14 \mid 18 \mid 4{,}5)$.

$$d = \sqrt{2^2 + 9^2 + 0{,}5^2} = \sqrt{85{,}25} \approx 9{,}233$$

#### Ergebnis

**a)** $S(16 \mid 12 \mid 5)$
**b)** keine Kollision: $F_1$ ist nach 4 min dort, $F_2$ nach 2 min
**c)** etwa $9{,}233\,\text{km}$

<!-- pruefen: S1 = 16 -->
<!-- pruefen: S2 = 12 -->
<!-- pruefen: S3 = 5 -->
<!-- pruefen: kollision = nein -->
<!-- pruefen: abstand = 9,233 -->

### Geraden mit Parameter {#parameter .abi}

Gegeben sind

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 2 \\ 0 \end{pmatrix} + r \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}$$

$$h_a\colon \vec{x} = \begin{pmatrix} 3 \\ a \\ 2 \end{pmatrix} + s \begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix}$$

**a)** Bestimme $a$ so, dass sich $g$ und $h_a$ schneiden, und gib den Schnittpunkt an.

**b)** Gib die Lage von $g$ und $h_a$ für alle anderen Werte von $a$ an.

#### Hinweis

Die Zeilen ohne $a$ legen $r$ und $s$ fest. Die Zeile mit $a$ entscheidet dann.

#### Lösungsweg

**a)**

$$\begin{aligned} \text{I:}\quad 1 + r &= 3 \\ \text{II:}\quad 2 &= a + s \\ \text{III:}\quad r &= 2 + s \end{aligned}$$

Aus I: $r = 2$. Aus III: $s = 0$. Aus II: $a = 2$.

Schnittpunkt: $S(3 \mid 2 \mid 2)$.

**b)** Die Richtungsvektoren sind nie kollinear (erste Zeile: $0$ gegen $1$). Für $a \neq 2$ gibt es keinen Schnittpunkt: **windschief**.

#### Ergebnis

**a)** $a = 2$, $S(3 \mid 2 \mid 2)$
**b)** für $a \neq 2$ windschief

<!-- pruefen: a = 2 -->
<!-- pruefen: S1 = 3 -->
<!-- pruefen: S2 = 2 -->
<!-- pruefen: S3 = 2 -->
