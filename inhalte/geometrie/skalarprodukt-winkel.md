---
titel: Skalarprodukt und Winkel
untertitel: Orthogonalität, Winkel zwischen Vektoren und Geraden, Vektorprodukt
stichworte: Skalarprodukt, orthogonal, senkrecht, rechtwinklig, Winkel zwischen Vektoren, Schnittwinkel, Winkel zwischen Geraden, Kosinus, Innenwinkel, Dreieck, Vektorprodukt, Kreuzprodukt, Normalenvektor, Flächeninhalt Dreieck, Flächeninhalt Parallelogramm, Q2.3
---

## Worum geht's {#worum}

Das **Skalarprodukt** verknüpft zwei Vektoren zu einer **Zahl**. Diese Zahl verrät etwas über den Winkel zwischen ihnen:

- Skalarprodukt $= 0$ → die Vektoren stehen **senkrecht** (orthogonal) aufeinander.
- Skalarprodukt $> 0$ → spitzer Winkel, $< 0$ → stumpfer Winkel.

Damit kannst du Winkel im Raum berechnen: zwischen Vektoren, zwischen Geraden und – im nächsten Block – zwischen Geraden und Ebenen.

Das **Vektorprodukt** (Kreuzprodukt) liefert dagegen einen **Vektor**, der auf beiden Ausgangsvektoren senkrecht steht. Das brauchst du für Normalenvektoren von Ebenen und für Flächeninhalte.

> **Typischer Fehler:** Beim **Schnittwinkel zweier Geraden** einen stumpfen Winkel angeben. Geraden schneiden sich immer unter einem Winkel von höchstens $90°$. Deshalb nimmt man den **Betrag** des Skalarprodukts.

## Definitionen und Formeln {#formeln .formeln}

**Skalarprodukt:**

$$\vec{a} \cdot \vec{b} = a_1 b_1 + a_2 b_2 + a_3 b_3$$

**Orthogonalität:**

$$\vec{a} \perp \vec{b} \quad\Leftrightarrow\quad \vec{a} \cdot \vec{b} = 0$$

**Winkel zwischen zwei Vektoren** ($0° \le \alpha \le 180°$):

$$\cos(\alpha) = \frac{\vec{a} \cdot \vec{b}}{|\vec{a}| \cdot |\vec{b}|}$$

**Schnittwinkel zweier Geraden** mit Richtungsvektoren $\vec{u}$, $\vec{v}$ ($0° \le \alpha \le 90°$):

$$\cos(\alpha) = \frac{|\vec{u} \cdot \vec{v}|}{|\vec{u}| \cdot |\vec{v}|}$$

**Vektorprodukt:**

$$\vec{a} \times \vec{b} = \begin{pmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{pmatrix}$$

- $\vec{a} \times \vec{b}$ steht senkrecht auf $\vec{a}$ und auf $\vec{b}$.
- $|\vec{a} \times \vec{b}|$ ist der Flächeninhalt des Parallelogramms aus $\vec{a}$ und $\vec{b}$.
- Dreiecksfläche: $A = \frac{1}{2}\left|\overrightarrow{AB} \times \overrightarrow{AC}\right|$

## Beispiel: Winkel zwischen zwei Vektoren {#beispiel .beispiel}

**Aufgabe:** Berechne den Winkel zwischen $\vec{a} = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix}$ und $\vec{b} = \begin{pmatrix} 2 \\ -1 \\ 2 \end{pmatrix}$.

**Skalarprodukt:** $\vec{a} \cdot \vec{b} = 2 - 2 + 4 = 4$

**Beträge:** $|\vec{a}| = \sqrt{1 + 4 + 4} = 3$ und $|\vec{b}| = \sqrt{4 + 1 + 4} = 3$

**Winkel:**

$$\begin{aligned} &\cos(\alpha) = \frac{4}{3 \cdot 3} = \frac{4}{9} \\ &\Rightarrow\; \alpha \approx 63{,}61° \end{aligned}$$

Das Skalarprodukt ist positiv, der Winkel also spitz – passt.

<!-- pruefen: skalarprodukt = 4 -->
<!-- pruefen: cos = 4/9 -->
<!-- pruefen: winkel = 63,61 -->

## Aufgaben {#aufgaben}

### Orthogonal oder nicht? {#orthogonal .basis}

Berechne jeweils das Skalarprodukt und entscheide, ob die Vektoren orthogonal sind.

**a)** $\begin{pmatrix} 3 \\ -1 \\ 2 \end{pmatrix}$ und $\begin{pmatrix} 1 \\ 4 \\ 0{,}5 \end{pmatrix}$

**b)** $\begin{pmatrix} 2 \\ 1 \\ -2 \end{pmatrix}$ und $\begin{pmatrix} 1 \\ 3 \\ 2 \end{pmatrix}$

#### Hinweis

Zeilenweise multiplizieren, dann addieren.

#### Lösungsweg

**a)** $3 \cdot 1 + (-1) \cdot 4 + 2 \cdot 0{,}5 = 3 - 4 + 1 = 0$: orthogonal.

**b)** $2 + 3 - 4 = 1 \neq 0$: nicht orthogonal (aber fast – der Winkel ist knapp unter $90°$).

#### Ergebnis

**a)** Skalarprodukt $0$: orthogonal
**b)** Skalarprodukt $1$: nicht orthogonal

<!-- pruefen: a_sp = 0 -->
<!-- pruefen: a_orthogonal = ja -->
<!-- pruefen: b_sp = 1 -->
<!-- pruefen: b_orthogonal = nein -->

### Winkel berechnen {#winkel .basis}

Berechne den Winkel zwischen den Vektoren. Runde auf zwei Nachkommastellen.

**a)** $\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}$ und $\begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix}$

**b)** $\begin{pmatrix} 2 \\ 2 \\ 1 \end{pmatrix}$ und $\begin{pmatrix} 4 \\ 0 \\ -3 \end{pmatrix}$

#### Hinweis

Erst Skalarprodukt, dann beide Beträge, dann $\cos^{-1}$ mit dem Taschenrechner (auf Grad-Modus achten).

#### Lösungsweg

**a)** Skalarprodukt $1$, Beträge je $\sqrt{2}$:

$$\begin{aligned} &\cos(\alpha) = \frac{1}{\sqrt{2} \cdot \sqrt{2}} = \frac{1}{2} \\ &\Rightarrow\; \alpha = 60° \end{aligned}$$

**b)** Skalarprodukt $8 + 0 - 3 = 5$, Beträge $3$ und $5$:

$$\begin{aligned} &\cos(\alpha) = \frac{5}{15} = \frac{1}{3} \\ &\Rightarrow\; \alpha \approx 70{,}53° \end{aligned}$$

#### Ergebnis

**a)** $60°$
**b)** $\approx 70{,}53°$

<!-- pruefen: a_winkel = 60 -->
<!-- pruefen: b_winkel = 70,53 -->

### Senkrechte Vektoren finden {#senkrecht .mittel}

**a)** Bestimme $a$ so, dass $\begin{pmatrix} 2 \\ a \\ 3 \end{pmatrix}$ und $\begin{pmatrix} 1 \\ 4 \\ -2 \end{pmatrix}$ orthogonal sind.

**b)** Bestimme mit dem Vektorprodukt einen Vektor, der auf $\vec{u} = \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}$ und $\vec{v} = \begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix}$ senkrecht steht. Mache die Probe.

#### Hinweis

a) Skalarprodukt gleich null setzen. b) Formel für $\vec{u} \times \vec{v}$ zeilenweise anwenden – oder die ersten beiden Zeilen „unten anhängen“ und über Kreuz rechnen.

#### Lösungsweg

**a)** $2 + 4a - 6 = 0$ ergibt $a = 1$.

**b)**

$$\vec{u} \times \vec{v} = \begin{pmatrix} 0 \cdot (-1) - 2 \cdot 1 \\ 2 \cdot 0 - 1 \cdot (-1) \\ 1 \cdot 1 - 0 \cdot 0 \end{pmatrix} = \begin{pmatrix} -2 \\ 1 \\ 1 \end{pmatrix}$$

Probe: $-2 + 0 + 2 = 0$ ✓ und $0 + 1 - 1 = 0$ ✓

#### Ergebnis

**a)** $a = 1$
**b)** $\vec{n} = \begin{pmatrix} -2 \\ 1 \\ 1 \end{pmatrix}$ (oder ein Vielfaches davon)

<!-- pruefen: a = 1 -->
<!-- pruefen: n1 = -2 -->
<!-- pruefen: n2 = 1 -->
<!-- pruefen: n3 = 1 -->

### Innenwinkel eines Dreiecks {#dreieck .mittel}

Gegeben ist das Dreieck mit $A(1 \mid 0 \mid 0)$, $B(3 \mid 2 \mid 1)$ und $C(1 \mid 3 \mid 4)$.

Berechne die drei Innenwinkel. Runde auf zwei Nachkommastellen.

#### Hinweis

Für den Winkel bei $A$ brauchst du die Vektoren, die **von $A$ weg** zeigen: $\overrightarrow{AB}$ und $\overrightarrow{AC}$. Für den Winkel bei $B$ entsprechend $\overrightarrow{BA}$ und $\overrightarrow{BC}$. Der dritte Winkel ergibt sich aus der Winkelsumme.

#### Lösungsweg

**Winkel bei $A$:**

$$\overrightarrow{AB} = \begin{pmatrix} 2 \\ 2 \\ 1 \end{pmatrix}, \quad \overrightarrow{AC} = \begin{pmatrix} 0 \\ 3 \\ 4 \end{pmatrix}$$

$$\begin{aligned} &\cos(\alpha) = \frac{0 + 6 + 4}{3 \cdot 5} = \frac{2}{3} \\ &\Rightarrow\; \alpha \approx 48{,}19° \end{aligned}$$

**Winkel bei $B$:**

$$\overrightarrow{BA} = \begin{pmatrix} -2 \\ -2 \\ -1 \end{pmatrix}, \quad \overrightarrow{BC} = \begin{pmatrix} -2 \\ 1 \\ 3 \end{pmatrix}$$

$$\begin{aligned} &\cos(\beta) = \frac{4 - 2 - 3}{3 \cdot \sqrt{14}} = \frac{-1}{3\sqrt{14}} \\ &\Rightarrow\; \beta \approx 95{,}11° \end{aligned}$$

**Winkel bei $C$:** $\gamma = 180° - \alpha - \beta \approx 36{,}70°$.

Das Dreieck ist stumpfwinklig (bei $B$).

#### Ergebnis

$\alpha \approx 48{,}19°$, $\beta \approx 95{,}11°$, $\gamma \approx 36{,}70°$

<!-- pruefen: alpha = 48,19 -->
<!-- pruefen: beta = 95,11 -->
<!-- pruefen: gamma = 36,70 -->

### Schnittwinkel zweier Geraden {#schnittwinkel .abi}

Die Geraden

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix} + r \begin{pmatrix} 1 \\ -1 \\ 2 \end{pmatrix}$$

$$h\colon \vec{x} = \begin{pmatrix} 2 \\ -3 \\ 3 \end{pmatrix} + s \begin{pmatrix} 1 \\ 2 \\ 1 \end{pmatrix}$$

schneiden sich im Punkt $S(3 \mid -1 \mid 4)$ (siehe Block „Lage von Geraden“).

**a)** Berechne den Schnittwinkel. Runde auf zwei Nachkommastellen.

**b)** Die Gerade $k$ geht durch $S$ und steht senkrecht auf $g$ und $h$. Gib eine Gleichung von $k$ an.

#### Hinweis

a) Nur die Richtungsvektoren zählen. b) Ein Vektor, der auf beiden Richtungen senkrecht steht: Vektorprodukt.

#### Lösungsweg

**a)** Skalarprodukt $1 - 2 + 2 = 1$, Beträge je $\sqrt{6}$:

$$\begin{aligned} &\cos(\alpha) = \frac{|1|}{\sqrt{6} \cdot \sqrt{6}} = \frac{1}{6} \\ &\Rightarrow\; \alpha \approx 80{,}41° \end{aligned}$$

**b)**

$$\begin{pmatrix} 1 \\ -1 \\ 2 \end{pmatrix} \times \begin{pmatrix} 1 \\ 2 \\ 1 \end{pmatrix} = \begin{pmatrix} -1 - 4 \\ 2 - 1 \\ 2 + 1 \end{pmatrix} = \begin{pmatrix} -5 \\ 1 \\ 3 \end{pmatrix}$$

$$k\colon \vec{x} = \begin{pmatrix} 3 \\ -1 \\ 4 \end{pmatrix} + t \begin{pmatrix} -5 \\ 1 \\ 3 \end{pmatrix}$$

Probe: $-5 - 1 + 6 = 0$ ✓, $-5 + 2 + 3 = 0$ ✓

#### Ergebnis

**a)** $\alpha \approx 80{,}41°$
**b)** $k\colon \vec{x} = \begin{pmatrix} 3 \\ -1 \\ 4 \end{pmatrix} + t \begin{pmatrix} -5 \\ 1 \\ 3 \end{pmatrix}$

<!-- pruefen: winkel = 80,41 -->
<!-- pruefen: w1 = -5 -->
<!-- pruefen: w2 = 1 -->
<!-- pruefen: w3 = 3 -->

### Flächeninhalt mit dem Vektorprodukt {#flaeche .abi}

Berechne den Flächeninhalt des Dreiecks mit $A(1 \mid 0 \mid 0)$, $B(3 \mid 2 \mid 1)$ und $C(1 \mid 3 \mid 4)$ auf zwei Arten:

**a)** mit dem Vektorprodukt,

**b)** mit $A = \frac{1}{2} \cdot \left|\overrightarrow{AB}\right| \cdot \left|\overrightarrow{AC}\right| \cdot \sin(\alpha)$ und $\cos(\alpha) = \frac{2}{3}$ aus der Aufgabe „Innenwinkel eines Dreiecks“.

Runde auf drei Nachkommastellen.

#### Hinweis

b) Aus $\cos(\alpha) = \frac{2}{3}$ folgt mit $\sin^2 + \cos^2 = 1$ exakt $\sin(\alpha) = \frac{\sqrt{5}}{3}$.

#### Lösungsweg

**a)**

$$\overrightarrow{AB} \times \overrightarrow{AC} = \begin{pmatrix} 2 \cdot 4 - 1 \cdot 3 \\ 1 \cdot 0 - 2 \cdot 4 \\ 2 \cdot 3 - 2 \cdot 0 \end{pmatrix} = \begin{pmatrix} 5 \\ -8 \\ 6 \end{pmatrix}$$

$$A = \tfrac{1}{2}\sqrt{25 + 64 + 36} = \tfrac{1}{2}\sqrt{125} \approx 5{,}590$$

**b)** $\sin(\alpha) = \sqrt{1 - \frac{4}{9}} = \frac{\sqrt{5}}{3}$:

$$A = \tfrac{1}{2} \cdot 3 \cdot 5 \cdot \tfrac{\sqrt{5}}{3} = \tfrac{5\sqrt{5}}{2} \approx 5{,}590$$

Beide Wege liefern dasselbe ✓ (und $\frac{1}{2}\sqrt{125} = \frac{5\sqrt{5}}{2}$).

#### Ergebnis

$A = \frac{5\sqrt{5}}{2} \approx 5{,}590$

<!-- pruefen: A = 5,590 -->
