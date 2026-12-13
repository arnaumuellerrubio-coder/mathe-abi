---
titel: Punkte und Vektoren im Raum
untertitel: Koordinaten, Verbindungsvektoren, Betrag und Rechnen mit Vektoren
stichworte: Vektor, Vektoren, Punkt im Raum, dreidimensionales Koordinatensystem, 3D, Ortsvektor, Verbindungsvektor, Betrag, Länge, Abstand zweier Punkte, Mittelpunkt, Vektoraddition, Skalarmultiplikation, Vielfaches, kollinear, parallel, Parallelogramm, Würfel, Q2.2
---

## Worum geht's {#worum}

In der analytischen Geometrie beschreibst du Punkte im Raum mit **drei Koordinaten**: $P(x_1 \mid x_2 \mid x_3)$. Die $x_1$-Achse zeigt (schräg) nach vorne, die $x_2$-Achse nach rechts und die $x_3$-Achse nach oben.

Ein **Vektor** ist eine **Verschiebung**: „3 nach vorne, 4 nach rechts, 0 nach oben“. Man schreibt ihn als Spalte:

$$\vec{v} = \begin{pmatrix} 3 \\ 4 \\ 0 \end{pmatrix}$$

Ein Vektor hat keinen festen Ort – jeder Pfeil mit derselben Richtung und Länge stellt denselben Vektor dar. Der **Ortsvektor** $\vec{p}$ eines Punktes $P$ ist der Pfeil vom Ursprung zu $P$; er hat dieselben Einträge wie die Koordinaten.

> **Typischer Fehler:** Beim Verbindungsvektor $\overrightarrow{AB}$ falsch herum rechnen. Es gilt **„Spitze minus Fuß“**: $\overrightarrow{AB} = \vec{b} - \vec{a}$, nicht $\vec{a} - \vec{b}$.

## Definitionen und Formeln {#formeln .formeln}

**Verbindungsvektor** von $A$ nach $B$:

$$\overrightarrow{AB} = \vec{b} - \vec{a} = \begin{pmatrix} b_1 - a_1 \\ b_2 - a_2 \\ b_3 - a_3 \end{pmatrix}$$

**Betrag** (Länge) eines Vektors – gleichzeitig der **Abstand** von $A$ und $B$, wenn $\vec{v} = \overrightarrow{AB}$:

$$|\vec{v}| = \sqrt{v_1^2 + v_2^2 + v_3^2}$$

**Rechnen mit Vektoren** – immer komponentenweise:

$$\vec{a} + \vec{b} = \begin{pmatrix} a_1 + b_1 \\ a_2 + b_2 \\ a_3 + b_3 \end{pmatrix}, \qquad r \cdot \vec{a} = \begin{pmatrix} r a_1 \\ r a_2 \\ r a_3 \end{pmatrix}$$

**Mittelpunkt** der Strecke $AB$:

$$\vec{m} = \tfrac{1}{2}\left(\vec{a} + \vec{b}\right)$$

**Kollinear** (parallel): $\vec{a}$ und $\vec{b}$ sind kollinear, wenn es eine Zahl $r$ gibt mit $\vec{b} = r \cdot \vec{a}$. Der Faktor $r$ muss in **allen drei** Zeilen derselbe sein.

**Parallelogramm** $ABCD$: $\overrightarrow{AB} = \overrightarrow{DC}$ und $\overrightarrow{AD} = \overrightarrow{BC}$. Daraus folgt

$$\vec{d} = \vec{a} + \overrightarrow{BC}$$

## Beispiel: Strecke im Raum {#beispiel .beispiel}

**Aufgabe:** Gegeben sind $A(1 \mid 2 \mid 3)$ und $B(4 \mid 6 \mid 3)$. Bestimme $\overrightarrow{AB}$, die Länge der Strecke $\overline{AB}$ und ihren Mittelpunkt.

**Verbindungsvektor** (Spitze minus Fuß):

$$\overrightarrow{AB} = \begin{pmatrix} 4 - 1 \\ 6 - 2 \\ 3 - 3 \end{pmatrix} = \begin{pmatrix} 3 \\ 4 \\ 0 \end{pmatrix}$$

**Länge:**

$$\left|\overrightarrow{AB}\right| = \sqrt{3^2 + 4^2 + 0^2} = \sqrt{25} = 5$$

**Mittelpunkt:**

$$\vec{m} = \tfrac{1}{2}\begin{pmatrix} 1 + 4 \\ 2 + 6 \\ 3 + 3 \end{pmatrix} = \begin{pmatrix} 2{,}5 \\ 4 \\ 3 \end{pmatrix}$$

Also $M(2{,}5 \mid 4 \mid 3)$.

<!-- pruefen: AB1 = 3 -->
<!-- pruefen: AB2 = 4 -->
<!-- pruefen: AB3 = 0 -->
<!-- pruefen: laenge = 5 -->
<!-- pruefen: M1 = 2,5 -->

## Aufgaben {#aufgaben}

### Verbindungsvektor und Länge {#verbindung .basis}

Gegeben sind $A(2 \mid -1 \mid 0)$ und $B(5 \mid 3 \mid 12)$.

**a)** Bestimme $\overrightarrow{AB}$ und $\overrightarrow{BA}$.

**b)** Berechne den Abstand der Punkte $A$ und $B$.

**c)** Bestimme den Mittelpunkt $M$ der Strecke $\overline{AB}$.

#### Hinweis

$\overrightarrow{BA}$ ist der Gegenvektor: $\overrightarrow{BA} = -\overrightarrow{AB}$.

#### Lösungsweg

**a)**

$$\overrightarrow{AB} = \begin{pmatrix} 3 \\ 4 \\ 12 \end{pmatrix}, \qquad \overrightarrow{BA} = \begin{pmatrix} -3 \\ -4 \\ -12 \end{pmatrix}$$

**b)** $\sqrt{9 + 16 + 144} = \sqrt{169} = 13$

**c)** $\vec{m} = \frac{1}{2}\begin{pmatrix} 7 \\ 2 \\ 12 \end{pmatrix}$, also $M(3{,}5 \mid 1 \mid 6)$.

#### Ergebnis

**a)** $\overrightarrow{AB} = \begin{pmatrix} 3 \\ 4 \\ 12 \end{pmatrix}$, $\overrightarrow{BA} = \begin{pmatrix} -3 \\ -4 \\ -12 \end{pmatrix}$
**b)** $13$
**c)** $M(3{,}5 \mid 1 \mid 6)$

<!-- pruefen: AB1 = 3 -->
<!-- pruefen: AB2 = 4 -->
<!-- pruefen: AB3 = 12 -->
<!-- pruefen: abstand = 13 -->
<!-- pruefen: M1 = 3,5 -->
<!-- pruefen: M2 = 1 -->
<!-- pruefen: M3 = 6 -->

### Mit Vektoren rechnen {#rechnen .basis}

Gegeben sind $\vec{a} = \begin{pmatrix} 1 \\ -2 \\ 2 \end{pmatrix}$ und $\vec{b} = \begin{pmatrix} 3 \\ 0 \\ -4 \end{pmatrix}$.

Berechne $\vec{a} + \vec{b}$, $2\vec{a} - \vec{b}$, $|\vec{a}|$ und $|\vec{b}|$.

#### Hinweis

Komponentenweise rechnen. Bei $2\vec{a} - \vec{b}$ erst verdoppeln, dann abziehen.

#### Lösungsweg

$$\vec{a} + \vec{b} = \begin{pmatrix} 4 \\ -2 \\ -2 \end{pmatrix}$$

$$2\vec{a} - \vec{b} = \begin{pmatrix} 2 - 3 \\ -4 - 0 \\ 4 + 4 \end{pmatrix} = \begin{pmatrix} -1 \\ -4 \\ 8 \end{pmatrix}$$

$|\vec{a}| = \sqrt{1 + 4 + 4} = 3$ und $|\vec{b}| = \sqrt{9 + 0 + 16} = 5$.

#### Ergebnis

$\vec{a} + \vec{b} = \begin{pmatrix} 4 \\ -2 \\ -2 \end{pmatrix}$, $2\vec{a} - \vec{b} = \begin{pmatrix} -1 \\ -4 \\ 8 \end{pmatrix}$, $|\vec{a}| = 3$, $|\vec{b}| = 5$

<!-- pruefen: s1 = 4 -->
<!-- pruefen: s2 = -2 -->
<!-- pruefen: s3 = -2 -->
<!-- pruefen: d1 = -1 -->
<!-- pruefen: d2 = -4 -->
<!-- pruefen: d3 = 8 -->
<!-- pruefen: betrag_a = 3 -->
<!-- pruefen: betrag_b = 5 -->

### Kollinear oder nicht? {#kollinear .basis}

Untersuche, ob die Vektoren kollinear sind.

**a)** $\vec{u} = \begin{pmatrix} 2 \\ -4 \\ 6 \end{pmatrix}$ und $\vec{v} = \begin{pmatrix} -3 \\ 6 \\ -9 \end{pmatrix}$

**b)** $\vec{u} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}$ und $\vec{v} = \begin{pmatrix} 2 \\ 4 \\ 5 \end{pmatrix}$

#### Hinweis

Bestimme $r$ aus der ersten Zeile von $\vec{v} = r \cdot \vec{u}$ und prüfe, ob es in den anderen Zeilen auch passt.

#### Lösungsweg

**a)** Erste Zeile: $-3 = r \cdot 2$, also $r = -1{,}5$. Zweite: $-1{,}5 \cdot (-4) = 6$ ✓. Dritte: $-1{,}5 \cdot 6 = -9$ ✓. Kollinear mit $\vec{v} = -1{,}5\,\vec{u}$.

**b)** Erste Zeile: $r = 2$. Zweite: $2 \cdot 2 = 4$ ✓. Dritte: $2 \cdot 3 = 6 \neq 5$. Nicht kollinear.

#### Ergebnis

**a)** kollinear, $\vec{v} = -1{,}5\,\vec{u}$
**b)** nicht kollinear

<!-- pruefen: a_kollinear = ja -->
<!-- pruefen: r = -1,5 -->
<!-- pruefen: b_kollinear = nein -->

### Parallelogramm ergänzen {#parallelogramm .mittel}

Die Punkte $A(1 \mid 0 \mid 2)$, $B(4 \mid 1 \mid 2)$ und $C(5 \mid 4 \mid 3)$ sind drei Eckpunkte des Parallelogramms $ABCD$.

**a)** Bestimme den vierten Eckpunkt $D$.

**b)** Bestimme den Schnittpunkt der Diagonalen.

#### Hinweis

Gehe von $A$ aus um denselben Vektor, der von $B$ nach $C$ führt. Die Diagonalen halbieren sich gegenseitig: Ihr Schnittpunkt ist der Mittelpunkt von $\overline{AC}$.

#### Lösungsweg

**a)**

$$\overrightarrow{BC} = \begin{pmatrix} 1 \\ 3 \\ 1 \end{pmatrix}, \qquad \vec{d} = \vec{a} + \overrightarrow{BC} = \begin{pmatrix} 2 \\ 3 \\ 3 \end{pmatrix}$$

Also $D(2 \mid 3 \mid 3)$.

**b)** Mittelpunkt von $\overline{AC}$: $\frac{1}{2}\begin{pmatrix} 6 \\ 4 \\ 5 \end{pmatrix}$, also $S(3 \mid 2 \mid 2{,}5)$.

Kontrolle mit der anderen Diagonale: $\frac{1}{2}(\vec{b} + \vec{d}) = \frac{1}{2}\begin{pmatrix} 6 \\ 4 \\ 5 \end{pmatrix}$ ✓

#### Ergebnis

**a)** $D(2 \mid 3 \mid 3)$
**b)** $S(3 \mid 2 \mid 2{,}5)$

<!-- pruefen: D1 = 2 -->
<!-- pruefen: D2 = 3 -->
<!-- pruefen: D3 = 3 -->
<!-- pruefen: S1 = 3 -->
<!-- pruefen: S2 = 2 -->
<!-- pruefen: S3 = 2,5 -->

### Dreieck untersuchen {#dreieck .mittel}

Gegeben ist das Dreieck mit $A(1 \mid 1 \mid 1)$, $B(3 \mid 2 \mid 3)$ und $C(5 \mid 1 \mid 1)$.

**a)** Berechne die drei Seitenlängen und den Umfang.

**b)** Entscheide, welche besondere Form das Dreieck hat.

#### Hinweis

Berechne $\left|\overrightarrow{AB}\right|$, $\left|\overrightarrow{BC}\right|$ und $\left|\overrightarrow{AC}\right|$.

#### Lösungsweg

**a)**

$$\overrightarrow{AB} = \begin{pmatrix} 2 \\ 1 \\ 2 \end{pmatrix}, \quad \overrightarrow{BC} = \begin{pmatrix} 2 \\ -1 \\ -2 \end{pmatrix}$$

$$\overrightarrow{AC} = \begin{pmatrix} 4 \\ 0 \\ 0 \end{pmatrix}$$

$\left|\overrightarrow{AB}\right| = \sqrt{4 + 1 + 4} = 3$, $\left|\overrightarrow{BC}\right| = 3$, $\left|\overrightarrow{AC}\right| = 4$. Umfang: $3 + 3 + 4 = 10$.

**b)** Zwei Seiten sind gleich lang: Das Dreieck ist **gleichschenklig** mit der Basis $\overline{AC}$.

#### Ergebnis

**a)** $\overline{AB} = 3$, $\overline{BC} = 3$, $\overline{AC} = 4$, Umfang $10$
**b)** gleichschenklig (Basis $\overline{AC}$)

<!-- pruefen: AB = 3 -->
<!-- pruefen: BC = 3 -->
<!-- pruefen: AC = 4 -->
<!-- pruefen: umfang = 10 -->
<!-- pruefen: gleichschenklig = ja -->

### Würfel im Koordinatensystem {#wuerfel .abi}

Ein Würfel $ABCDEFGH$ mit der Kantenlänge $4$ liegt so im Koordinatensystem, dass $A$ im Ursprung liegt, $B$ auf der $x_1$-Achse, $D$ auf der $x_2$-Achse und $E$ auf der $x_3$-Achse. Die Deckfläche ist $EFGH$, wobei $E$ über $A$, $F$ über $B$ usw. liegt.

**a)** Gib die Koordinaten von $C$ und $G$ an.

**b)** Berechne die Länge der Raumdiagonale $\overline{AG}$. Runde auf drei Nachkommastellen.

**c)** $M$ ist der Mittelpunkt der Deckfläche. Berechne den Abstand von $A$ zu $M$. Runde auf drei Nachkommastellen.

#### Hinweis

$B(4 \mid 0 \mid 0)$, $D(0 \mid 4 \mid 0)$, $E(0 \mid 0 \mid 4)$. $C$ liegt gegenüber von $A$ in der Grundfläche, $G$ direkt über $C$. $M$ ist der Mittelpunkt von $\overline{EG}$.

#### Lösungsweg

**a)** $C(4 \mid 4 \mid 0)$ und $G(4 \mid 4 \mid 4)$.

**b)** $\overrightarrow{AG} = \begin{pmatrix} 4 \\ 4 \\ 4 \end{pmatrix}$, also $\left|\overrightarrow{AG}\right| = \sqrt{48} = 4\sqrt{3} \approx 6{,}928$.

**c)** $M$ ist der Mittelpunkt von $E(0 \mid 0 \mid 4)$ und $G(4 \mid 4 \mid 4)$: $M(2 \mid 2 \mid 4)$.

$$\left|\overrightarrow{AM}\right| = \sqrt{4 + 4 + 16} = \sqrt{24} \approx 4{,}899$$

#### Ergebnis

**a)** $C(4 \mid 4 \mid 0)$, $G(4 \mid 4 \mid 4)$
**b)** $4\sqrt{3} \approx 6{,}928$
**c)** $M(2 \mid 2 \mid 4)$, Abstand $\sqrt{24} \approx 4{,}899$

<!-- pruefen: raumdiagonale = 6,928 -->
<!-- pruefen: M3 = 4 -->
<!-- pruefen: abstand_AM = 4,899 -->
