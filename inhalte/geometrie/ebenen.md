---
titel: Ebenen
untertitel: Parameter-, Normalen- und Koordinatenform, Umrechnen und Punktprobe
stichworte: Ebene, Ebenengleichung, Parameterform, Parametergleichung, Spannvektoren, Richtungsvektoren, Normalenform, Normalenvektor, Koordinatenform, Koordinatengleichung, Umrechnen, Vektorprodukt, Punktprobe, Spurpunkte, Spurgerade, Dachfläche, Q2.3
---

## Worum geht's {#worum}

Eine Ebene ist eine unendlich ausgedehnte, flache Fläche im Raum – wie eine Tischplatte ohne Rand. Es gibt drei Arten, sie aufzuschreiben:

- **Parameterform:** ein Punkt und zwei Richtungen, in die man „laufen“ darf. Gut, um Punkte zu erzeugen.
- **Normalenform:** ein Punkt und ein Vektor, der **senkrecht** auf der Ebene steht (der **Normalenvektor**).
- **Koordinatenform:** eine einzige Gleichung wie $x_1 - 2x_2 + 4x_3 = 9$. Am praktischsten für fast alles: Punktprobe, Schnittpunkte, Abstände.

Die wichtigste Fähigkeit ist das **Umrechnen** in die Koordinatenform. Der Schlüssel ist der Normalenvektor – und den liefert das Vektorprodukt.

> **Typischer Fehler:** Zwei kollineare Spannvektoren verwenden. Drei Punkte, die auf einer Geraden liegen, legen **keine** Ebene fest. Die Spannvektoren müssen in verschiedene Richtungen zeigen.

## Definitionen und Formeln {#formeln .formeln}

**Parameterform** einer Ebene durch $A$, $B$, $C$:

$$E\colon \vec{x} = \vec{a} + r \cdot \overrightarrow{AB} + s \cdot \overrightarrow{AC}$$

**Normalenform** mit Stützpunkt $A$ und Normalenvektor $\vec{n}$:

$$E\colon \left(\vec{x} - \vec{a}\right) \cdot \vec{n} = 0$$

**Koordinatenform** mit $\vec{n} = \begin{pmatrix} n_1 \\ n_2 \\ n_3 \end{pmatrix}$:

$$E\colon n_1 x_1 + n_2 x_2 + n_3 x_3 = d$$

Die Koeffizienten vor $x_1$, $x_2$, $x_3$ **sind** der Normalenvektor.

**Umrechnen Parameterform → Koordinatenform:**

1. $\vec{n} = \vec{u} \times \vec{v}$ (Vektorprodukt der Spannvektoren), wenn möglich kürzen
2. $d$ berechnen: Stützpunkt einsetzen, $d = \vec{n} \cdot \vec{a}$

**Umrechnen Koordinatenform → Parameterform:** drei Punkte der Ebene suchen (z. B. die Spurpunkte) und daraus die Parameterform bilden.

**Punktprobe** in Koordinatenform: Koordinaten einsetzen – stimmt die Gleichung, liegt der Punkt in der Ebene.

**Spurpunkte** (Schnittpunkte mit den Achsen): zwei Koordinaten null setzen.

## Beispiel: Ebene durch drei Punkte {#beispiel .beispiel}

**Aufgabe:** Bestimme eine Koordinatengleichung der Ebene durch $A(1 \mid 0 \mid 2)$, $B(3 \mid 1 \mid 2)$ und $C(1 \mid 2 \mid 3)$.

**Spannvektoren:**

$$\overrightarrow{AB} = \begin{pmatrix} 2 \\ 1 \\ 0 \end{pmatrix}, \quad \overrightarrow{AC} = \begin{pmatrix} 0 \\ 2 \\ 1 \end{pmatrix}$$

**Normalenvektor:**

$$\vec{n} = \begin{pmatrix} 1 \cdot 1 - 0 \cdot 2 \\ 0 \cdot 0 - 2 \cdot 1 \\ 2 \cdot 2 - 1 \cdot 0 \end{pmatrix} = \begin{pmatrix} 1 \\ -2 \\ 4 \end{pmatrix}$$

**Ansatz:** $x_1 - 2x_2 + 4x_3 = d$. Punkt $A$ einsetzen: $d = 1 - 0 + 8 = 9$.

$$E\colon x_1 - 2x_2 + 4x_3 = 9$$

**Probe** mit $B$: $3 - 2 + 8 = 9$ ✓, mit $C$: $1 - 4 + 12 = 9$ ✓

<!-- pruefen: n1 = 1 -->
<!-- pruefen: n2 = -2 -->
<!-- pruefen: n3 = 4 -->
<!-- pruefen: d = 9 -->

## Aufgaben {#aufgaben}

### Punktprobe {#punktprobe .basis}

Gegeben ist $E\colon 2x_1 + x_2 - x_3 = 4$. Prüfe, ob die Punkte $P(1 \mid 3 \mid 1)$, $Q(0 \mid 0 \mid -4)$ und $R(2 \mid 1 \mid 0)$ in $E$ liegen.

#### Hinweis

Einsetzen und ausrechnen.

#### Lösungsweg

$P$: $2 + 3 - 1 = 4$ ✓ – liegt in $E$.

$Q$: $0 + 0 + 4 = 4$ ✓ – liegt in $E$.

$R$: $4 + 1 - 0 = 5 \neq 4$ – liegt nicht in $E$.

#### Ergebnis

$P$ und $Q$ liegen in $E$, $R$ nicht.

<!-- pruefen: p_in_E = ja -->
<!-- pruefen: q_in_E = ja -->
<!-- pruefen: r_in_E = nein -->

### Aus der Normalenform {#normalenform .basis}

Eine Ebene geht durch $P(1 \mid 2 \mid 3)$ und hat den Normalenvektor $\vec{n} = \begin{pmatrix} 2 \\ -1 \\ 1 \end{pmatrix}$.

**a)** Gib die Normalenform an.

**b)** Bestimme die Koordinatenform.

#### Hinweis

Für b) die Koeffizienten aus $\vec{n}$ ablesen und $P$ einsetzen.

#### Lösungsweg

**a)**

$$E\colon \left(\vec{x} - \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}\right) \cdot \begin{pmatrix} 2 \\ -1 \\ 1 \end{pmatrix} = 0$$

**b)** $2x_1 - x_2 + x_3 = d$ mit $d = 2 - 2 + 3 = 3$:

$$E\colon 2x_1 - x_2 + x_3 = 3$$

#### Ergebnis

**b)** $E\colon 2x_1 - x_2 + x_3 = 3$

<!-- pruefen: d = 3 -->

### Spurpunkte {#spurpunkte .basis}

Bestimme die Spurpunkte der Ebene $E\colon 2x_1 + 3x_2 + 6x_3 = 12$.

#### Hinweis

Für den Spurpunkt auf der $x_1$-Achse: $x_2 = x_3 = 0$ setzen.

#### Lösungsweg

$x_1$-Achse: $2x_1 = 12$, also $S_1(6 \mid 0 \mid 0)$.

$x_2$-Achse: $3x_2 = 12$, also $S_2(0 \mid 4 \mid 0)$.

$x_3$-Achse: $6x_3 = 12$, also $S_3(0 \mid 0 \mid 2)$.

Die drei Spurpunkte bilden ein Dreieck, das man gut zeichnen kann – so stellt man Ebenen im Schrägbild dar.

#### Ergebnis

$S_1(6 \mid 0 \mid 0)$, $S_2(0 \mid 4 \mid 0)$, $S_3(0 \mid 0 \mid 2)$

<!-- pruefen: s1 = 6 -->
<!-- pruefen: s2 = 4 -->
<!-- pruefen: s3 = 2 -->

### Parameterform in Koordinatenform {#umrechnen .mittel}

Bestimme eine Koordinatengleichung der Ebene

$$E\colon \vec{x} = \begin{pmatrix} 2 \\ 1 \\ 0 \end{pmatrix} + r \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} + s \begin{pmatrix} 0 \\ 2 \\ 1 \end{pmatrix}$$

#### Hinweis

Vektorprodukt der beiden Spannvektoren, dann den Stützpunkt einsetzen.

#### Lösungsweg

$$\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} \times \begin{pmatrix} 0 \\ 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 - 2 \\ 0 - 1 \\ 2 - 0 \end{pmatrix} = \begin{pmatrix} -2 \\ -1 \\ 2 \end{pmatrix}$$

Mit $-1$ multipliziert (schöner): $\vec{n} = \begin{pmatrix} 2 \\ 1 \\ -2 \end{pmatrix}$.

$d = 2 \cdot 2 + 1 - 0 = 5$:

$$E\colon 2x_1 + x_2 - 2x_3 = 5$$

Probe mit $r = s = 1$, also $(3 \mid 3 \mid 2)$: $6 + 3 - 4 = 5$ ✓

#### Ergebnis

$E\colon 2x_1 + x_2 - 2x_3 = 5$

<!-- pruefen: n1 = 2 -->
<!-- pruefen: n2 = 1 -->
<!-- pruefen: n3 = -2 -->
<!-- pruefen: d = 5 -->

### Koordinatenform in Parameterform {#zurueck .mittel}

Bestimme eine Parameterform der Ebene $E\colon x_1 + 2x_2 + 2x_3 = 6$.

#### Hinweis

Bestimme drei Punkte der Ebene – am einfachsten die Spurpunkte.

#### Lösungsweg

Spurpunkte: $S_1(6 \mid 0 \mid 0)$, $S_2(0 \mid 3 \mid 0)$, $S_3(0 \mid 0 \mid 3)$.

$$\overrightarrow{S_1 S_2} = \begin{pmatrix} -6 \\ 3 \\ 0 \end{pmatrix}, \quad \overrightarrow{S_1 S_3} = \begin{pmatrix} -6 \\ 0 \\ 3 \end{pmatrix}$$

$$E\colon \vec{x} = \begin{pmatrix} 6 \\ 0 \\ 0 \end{pmatrix} + r \begin{pmatrix} -6 \\ 3 \\ 0 \end{pmatrix} + s \begin{pmatrix} -6 \\ 0 \\ 3 \end{pmatrix}$$

Probe: Beide Spannvektoren sind orthogonal zu $\vec{n} = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix}$: $-6 + 6 + 0 = 0$ ✓ und $-6 + 0 + 6 = 0$ ✓

#### Ergebnis

zum Beispiel $\vec{x} = \begin{pmatrix} 6 \\ 0 \\ 0 \end{pmatrix} + r \begin{pmatrix} -6 \\ 3 \\ 0 \end{pmatrix} + s \begin{pmatrix} -6 \\ 0 \\ 3 \end{pmatrix}$ (andere Darstellungen sind auch richtig)

<!-- pruefen: s1 = 6 -->
<!-- pruefen: s2 = 3 -->
<!-- pruefen: s3 = 3 -->

### Dachfläche {#dach .abi}

Eine ebene Dachfläche eines Hauses enthält die Punkte $A(0 \mid 0 \mid 4)$, $B(10 \mid 0 \mid 4)$ und $F(10 \mid 3 \mid 6)$ (Angaben in m; $x_3$ ist die Höhe).

**a)** Bestimme eine Koordinatengleichung der Ebene $D$, in der die Dachfläche liegt.

**b)** Prüfe, ob der Punkt $P(5 \mid 1{,}5 \mid 5)$ auf der Dachebene liegt.

**c)** Ein Schornstein durchstößt das Dach senkrecht an der Stelle $x_1 = 2$, $x_2 = 1$. Bestimme die Höhe des Daches an dieser Stelle. Runde auf drei Nachkommastellen.

#### Hinweis

c) Setze $x_1 = 2$ und $x_2 = 1$ in die Koordinatengleichung ein und löse nach $x_3$ auf.

#### Lösungsweg

**a)**

$$\overrightarrow{AB} = \begin{pmatrix} 10 \\ 0 \\ 0 \end{pmatrix}, \quad \overrightarrow{AF} = \begin{pmatrix} 10 \\ 3 \\ 2 \end{pmatrix}$$

$$\overrightarrow{AB} \times \overrightarrow{AF} = \begin{pmatrix} 0 \\ -20 \\ 30 \end{pmatrix}$$

Gekürzt: $\vec{n} = \begin{pmatrix} 0 \\ -2 \\ 3 \end{pmatrix}$. Mit $A$: $d = 0 + 0 + 12 = 12$.

$$D\colon -2x_2 + 3x_3 = 12$$

$x_1$ kommt nicht vor: Das Dach ist entlang der $x_1$-Richtung überall gleich geneigt.

**b)** $-3 + 15 = 12$ ✓ – $P$ liegt auf der Dachebene.

**c)** $-2 + 3x_3 = 12$ ergibt $x_3 = \frac{14}{3} \approx 4{,}667$. Das Dach ist dort etwa $4{,}667\,\text{m}$ hoch.

#### Ergebnis

**a)** $D\colon -2x_2 + 3x_3 = 12$
**b)** ja
**c)** $\frac{14}{3} \approx 4{,}667\,\text{m}$

<!-- pruefen: n2 = -2 -->
<!-- pruefen: n3 = 3 -->
<!-- pruefen: d = 12 -->
<!-- pruefen: p_auf = ja -->
<!-- pruefen: hoehe = 14/3 -->
