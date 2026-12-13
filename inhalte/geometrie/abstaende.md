---
titel: Abstände
untertitel: Punkt–Ebene, Punkt–Gerade, Lotfußpunkt und Volumen
stichworte: Abstand, Abstand Punkt Ebene, Hessesche Normalform, HNF, Abstandsformel, Lotfußpunkt, Lotgerade, Lotfußpunktverfahren, Abstand Punkt Gerade, Abstand paralleler Ebenen, Abstand windschiefer Geraden, Pyramide, Pyramidenhöhe, Volumen, Spiegelpunkt, Q2.3
---

## Worum geht's {#worum}

Der **Abstand** eines Punktes von einer Ebene oder Geraden ist immer die **kürzeste** Entfernung – also senkrecht gemessen. Den Punkt auf der Ebene (oder Geraden), an dem dieser kürzeste Weg ankommt, nennt man **Lotfußpunkt**.

Für den Abstand Punkt–Ebene gibt es eine fertige Formel: die **Hessesche Normalform (HNF)**. Für den Abstand Punkt–Gerade nutzt man, dass die Verbindung zum Lotfußpunkt senkrecht auf der Geraden steht.

Typische Abi-Anwendung: die **Höhe einer Pyramide** als Abstand der Spitze von der Grundfläche – und daraus das Volumen.

> **Typischer Fehler:** In der Abstandsformel die **Betragsstriche** vergessen oder nicht durch $|\vec{n}|$ teilen. Ein Abstand ist nie negativ, und ohne die Division misst du in „Normalenvektor-Einheiten“ statt in echten Längen.

## Definitionen und Formeln {#formeln .formeln}

**Abstand Punkt $P$ – Ebene $E\colon n_1 x_1 + n_2 x_2 + n_3 x_3 = d$:**

$$d(P, E) = \frac{|n_1 p_1 + n_2 p_2 + n_3 p_3 - d|}{|\vec{n}|}$$

**Lotfußpunkt auf der Ebene:** Lotgerade $\vec{x} = \vec{p} + t\vec{n}$ mit $E$ schneiden.

**Abstand Punkt $P$ – Gerade $g\colon \vec{x} = \vec{a} + t\vec{u}$:**

1. Allgemeiner Geradenpunkt $F_t = \vec{a} + t\vec{u}$.
2. Bedingung: $\overrightarrow{F_t P} \cdot \vec{u} = 0$ liefert $t$ und damit den Lotfußpunkt $F$.
3. Abstand $= \left|\overrightarrow{FP}\right|$.

**Parallele Ebenen:** Abstand eines beliebigen Punktes der einen Ebene zur anderen.

**Windschiefe Geraden** mit $\vec{n} = \vec{u} \times \vec{v}$:

$$d(g, h) = \frac{\left|\left(\vec{b} - \vec{a}\right) \cdot \vec{n}\right|}{|\vec{n}|}$$

**Pyramidenvolumen:** $V = \frac{1}{3} \cdot G \cdot h$

## Beispiel: Hessesche Normalform {#beispiel .beispiel}

**Aufgabe:** Berechne den Abstand von $P(3 \mid 1 \mid 5)$ zur Ebene $E\colon 2x_1 + x_2 + 2x_3 = 4$.

**Länge des Normalenvektors:** $|\vec{n}| = \sqrt{4 + 1 + 4} = 3$

**Einsetzen:**

$$d(P, E) = \frac{|6 + 1 + 10 - 4|}{3} = \frac{13}{3} \approx 4{,}333$$

<!-- pruefen: abstand = 13/3 -->

## Aufgaben {#aufgaben}

### Abstand Punkt–Ebene {#punkt-ebene .basis}

Gegeben ist $E\colon x_1 - 2x_2 + 2x_3 = 1$. Berechne den Abstand der Punkte $P(4 \mid 1 \mid 5)$ und $Q(1 \mid 0 \mid 0)$ zu $E$.

#### Hinweis

$|\vec{n}| = \sqrt{1 + 4 + 4} = 3$.

#### Lösungsweg

$P$: $\frac{|4 - 2 + 10 - 1|}{3} = \frac{11}{3} \approx 3{,}667$

$Q$: $\frac{|1 - 0 + 0 - 1|}{3} = 0$ – $Q$ liegt in der Ebene.

#### Ergebnis

$d(P, E) = \frac{11}{3} \approx 3{,}667$, $d(Q, E) = 0$

<!-- pruefen: d_P = 11/3 -->
<!-- pruefen: d_Q = 0 -->

### Parallele Ebenen {#parallele-ebenen .basis}

Zeige, dass $E_1\colon 2x_1 - x_2 + 2x_3 = 3$ und $E_2\colon 2x_1 - x_2 + 2x_3 = 12$ parallel sind, und berechne ihren Abstand.

#### Hinweis

Gleicher Normalenvektor, verschiedenes $d$. Suche einen einfachen Punkt in $E_1$.

#### Lösungsweg

Gleicher Normalenvektor, aber $3 \neq 12$: parallel und nicht identisch.

Punkt in $E_1$: $(0 \mid -3 \mid 0)$, denn $0 + 3 + 0 = 3$ ✓.

$$d = \frac{|0 + 3 + 0 - 12|}{3} = 3$$

#### Ergebnis

Abstand $3$

<!-- pruefen: abstand = 3 -->

### Lotfußpunkt auf einer Ebene {#lotfusspunkt .mittel}

Bestimme den Lotfußpunkt $F$ von $P(4 \mid 1 \mid 5)$ auf der Ebene $E\colon 2x_1 + x_2 + 2x_3 = 1$, den Abstand und den Spiegelpunkt $P'$ von $P$ an $E$.

#### Hinweis

Lotgerade: $\vec{x} = \vec{p} + t\vec{n}$. Mit $E$ schneiden. Den Spiegelpunkt erhältst du mit dem doppelten $t$.

#### Lösungsweg

Lotgerade: $x_1 = 4 + 2t$, $x_2 = 1 + t$, $x_3 = 5 + 2t$.

$$\begin{aligned} 2(4 + 2t) + (1 + t) + 2(5 + 2t) &= 1 \\ 19 + 9t &= 1 \\ t &= -2 \end{aligned}$$

Lotfußpunkt: $F(0 \mid -1 \mid 1)$. Probe: $0 - 1 + 2 = 1$ ✓

Abstand: $|t| \cdot |\vec{n}| = 2 \cdot 3 = 6$.

Spiegelpunkt mit $t = -4$: $P'(-4 \mid -3 \mid -3)$.

#### Ergebnis

$F(0 \mid -1 \mid 1)$, Abstand $6$, $P'(-4 \mid -3 \mid -3)$

<!-- pruefen: F1 = 0 -->
<!-- pruefen: F2 = -1 -->
<!-- pruefen: F3 = 1 -->
<!-- pruefen: abstand = 6 -->
<!-- pruefen: P1 = -4 -->

### Abstand Punkt–Gerade {#punkt-gerade .mittel}

Bestimme den Abstand von $P(3 \mid 4 \mid 2)$ zur Geraden

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} + t \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}$$

Runde auf drei Nachkommastellen.

#### Hinweis

$F_t = (1 + t \mid t \mid 0)$. Der Vektor $\overrightarrow{F_t P}$ muss senkrecht auf $\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}$ stehen.

#### Lösungsweg

$$\overrightarrow{F_t P} = \begin{pmatrix} 2 - t \\ 4 - t \\ 2 \end{pmatrix}$$

$$\begin{aligned} (2 - t) + (4 - t) + 0 &= 0 \\ t &= 3 \end{aligned}$$

Lotfußpunkt $F(4 \mid 3 \mid 0)$, $\overrightarrow{FP} = \begin{pmatrix} -1 \\ 1 \\ 2 \end{pmatrix}$.

Abstand: $\sqrt{1 + 1 + 4} = \sqrt{6} \approx 2{,}449$

#### Ergebnis

$F(4 \mid 3 \mid 0)$, Abstand $\sqrt{6} \approx 2{,}449$

<!-- pruefen: F1 = 4 -->
<!-- pruefen: F2 = 3 -->
<!-- pruefen: abstand = 2,449 -->

### Pyramide {#pyramide .abi}

Die Grundfläche einer Pyramide ist das Dreieck mit $A(4 \mid 0 \mid 0)$, $B(0 \mid 4 \mid 0)$ und $C(0 \mid 0 \mid 2)$. Die Spitze ist $S(4 \mid 4 \mid 4)$.

**a)** Zeige, dass die Grundfläche in der Ebene $E\colon x_1 + x_2 + 2x_3 = 4$ liegt.

**b)** Berechne die Höhe der Pyramide.

**c)** Berechne den Flächeninhalt der Grundfläche und das Volumen der Pyramide.

#### Hinweis

b) Höhe = Abstand von $S$ zu $E$. c) Grundfläche mit dem Vektorprodukt. Rechne möglichst exakt mit Wurzeln – dann wird das Volumen eine glatte Zahl.

#### Lösungsweg

**a)** $A$: $4 = 4$ ✓, $B$: $4 = 4$ ✓, $C$: $0 + 0 + 4 = 4$ ✓

**b)** $|\vec{n}| = \sqrt{1 + 1 + 4} = \sqrt{6}$:

$$\begin{aligned} h &= \frac{|4 + 4 + 8 - 4|}{\sqrt{6}} = \frac{12}{\sqrt{6}} \\ &= 2\sqrt{6} \approx 4{,}899 \end{aligned}$$

**c)**

$$\overrightarrow{AB} \times \overrightarrow{AC} = \begin{pmatrix} -4 \\ 4 \\ 0 \end{pmatrix} \times \begin{pmatrix} -4 \\ 0 \\ 2 \end{pmatrix} = \begin{pmatrix} 8 \\ 8 \\ 16 \end{pmatrix}$$

$$\begin{aligned} G &= \tfrac{1}{2}\sqrt{64 + 64 + 256} = \tfrac{1}{2}\sqrt{384} \\ &= 4\sqrt{6} \approx 9{,}798 \end{aligned}$$

$$V = \tfrac{1}{3} \cdot 4\sqrt{6} \cdot 2\sqrt{6} = \tfrac{1}{3} \cdot 48 = 16$$

#### Ergebnis

**b)** $h = 2\sqrt{6} \approx 4{,}899$
**c)** $G = 4\sqrt{6} \approx 9{,}798$, $V = 16$

<!-- pruefen: h = 4,899 -->
<!-- pruefen: G = 9,798 -->
<!-- pruefen: V = 16 -->

### Abstand windschiefer Geraden {#windschief .abi}

Die Geraden

$$g\colon \vec{x} = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} + r \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}$$

$$h\colon \vec{x} = \begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix} + s \begin{pmatrix} 1 \\ -1 \\ 1 \end{pmatrix}$$

sind windschief (siehe Block „Lage von Geraden“). Berechne ihren Abstand. Runde auf drei Nachkommastellen.

#### Hinweis

$\vec{n} = \vec{u} \times \vec{v}$ steht auf beiden Geraden senkrecht. Projiziere den Verbindungsvektor der Stützpunkte auf $\vec{n}$.

#### Lösungsweg

$$\vec{n} = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix} \times \begin{pmatrix} 1 \\ -1 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ -1 \\ -2 \end{pmatrix}$$

$$\vec{b} - \vec{a} = \begin{pmatrix} -1 \\ 1 \\ 1 \end{pmatrix}$$

$$d = \frac{|-1 - 1 - 2|}{\sqrt{6}} = \frac{4}{\sqrt{6}} \approx 1{,}633$$

#### Ergebnis

$d = \frac{4}{\sqrt{6}} \approx 1{,}633$

<!-- pruefen: abstand = 1,633 -->
