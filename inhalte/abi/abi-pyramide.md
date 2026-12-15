---
titel: Eine quadratische Pyramide
untertitel: Oberfläche, Symmetrie, Ebenengleichung, Winkel, Abstände und windschiefe Kanten
sachgebiet: geometrie
teil: B
hilfsmittel: WTR
be: 30
zeit: ca. 60 min
themen: vektoren-grundlagen, ebenen, skalarprodukt-winkel, abstaende, geraden, lage-geraden, linearkombinationen-lgs
vorlage: 2024MerhoehtBAGLAA2WTR1
stichworte: Abi, Abituraufgabe, Pyramide, Oberfläche, Volumen, Symmetrieebene, Koordinatenform, Neigungswinkel, Lotfußpunkt, windschief, Abstand
---

## Material {#material}

Gegeben ist die Pyramide $ABCDS$ mit

$$A(-4 \mid -4 \mid 0),\quad B(4 \mid -4 \mid 0)$$

$$C(4 \mid 4 \mid 0),\quad D(-4 \mid 4 \mid 0),\quad S(0 \mid 0 \mid 3)$$

sowie der Ursprung $O(0 \mid 0 \mid 0)$, der in der quadratischen Grundfläche liegt. Die Seitenfläche $CDS$ liegt in der Ebene $E$.

## Aufgaben

### a) Oberfläche · 4 BE {#a .abi}

Berechne den Inhalt der Oberfläche der Pyramide.

#### Hinweis

Die Grundfläche ist ein Quadrat mit Seitenlänge $8$. Für die Dreiecke brauchst du die Höhe einer Seitenfläche, z. B. den Abstand von $S$ zur Mitte $M(0 \mid 4 \mid 0)$ der Kante $CD$.

#### Lösungsweg

Grundfläche: $8 \cdot 8 = 64$.

$\overrightarrow{MS} = \begin{pmatrix} 0 \\ -4 \\ 3 \end{pmatrix}$, $|\overrightarrow{MS}| = \sqrt{16 + 9} = 5$.

Jede Seitenfläche: $\tfrac12 \cdot 8 \cdot 5 = 20$, vier Stück: $80$.

#### Ergebnis

Die Oberfläche beträgt $64 + 80 = 144$ Flächeneinheiten.

<!-- pruefen: O = 144 -->

### b) Volumen · 3 BE {#b .abi}

Berechne das Volumen der Pyramide.

#### Hinweis

$V = \tfrac13 \cdot G \cdot h$, die Höhe ist die $z$-Koordinate von $S$.

#### Lösungsweg

$V = \tfrac13 \cdot 64 \cdot 3 = 64$.

#### Ergebnis

Das Volumen beträgt $64$ Volumeneinheiten.

<!-- pruefen: V = 64 -->

### c) Symmetrieebene · 3 BE {#c .abi}

Genau eine der Gleichungen beschreibt eine Symmetrieebene der Pyramide:

- (1) $\;x - y = 0$
- (2) $\;x + z = 3$
- (3) $\;y - z = 0$

Gib diese Gleichung an und begründe für eine der anderen, dass sie keine Symmetrieebene beschreibt.

#### Hinweis

Eine Symmetrieebene muss die Spitze $S$ enthalten und Ecken auf Ecken abbilden.

#### Lösungsweg

(1) enthält $S$, $A$ und $C$ (Diagonalebene); die Spiegelung $(x, y, z) \mapsto (y, x, z)$ vertauscht $B$ und $D$. Also Symmetrieebene.

(3): $S(0 \mid 0 \mid 3)$ erfüllt $0 - 3 \neq 0$, liegt also nicht in der Ebene. Eine Symmetrieebene der Pyramide muss aber die Spitze enthalten.

#### Ergebnis

Gleichung (1) $x - y = 0$ beschreibt eine Symmetrieebene. (3) nicht, weil $S$ nicht in ihr liegt.

<!-- pruefen: Symmetrieebene = 1 -->

### d) Ebene E · 3 BE {#d .abi}

Bestimme eine Gleichung von $E$ in Koordinatenform. (Zur Kontrolle: $3y + 4z = 12$)

#### Hinweis

Normalenvektor über das Kreuzprodukt von $\overrightarrow{DC}$ und $\overrightarrow{DS}$.

#### Lösungsweg

$$\overrightarrow{DC} = \begin{pmatrix} 8 \\ 0 \\ 0 \end{pmatrix},\quad \overrightarrow{DS} = \begin{pmatrix} 4 \\ -4 \\ 3 \end{pmatrix}$$

$$\overrightarrow{DC} \times \overrightarrow{DS} = \begin{pmatrix} 0 \\ -24 \\ -32 \end{pmatrix} = -8\begin{pmatrix} 0 \\ 3 \\ 4 \end{pmatrix}$$

Mit $C$: $3 \cdot 4 + 4 \cdot 0 = 12$.

#### Ergebnis

$E\colon 3y + 4z = 12$.

<!-- pruefen: d = 12 -->

### e) Neigung der Seitenfläche · 3 BE {#e .abi}

Berechne den Winkel zwischen der Seitenfläche $CDS$ und der Grundfläche.

#### Hinweis

Winkel zwischen zwei Ebenen über ihre Normalenvektoren; die Grundfläche hat den Normalenvektor $\vec e_3 = (0 \mid 0 \mid 1)$.

#### Lösungsweg

$$\cos\alpha = \frac{\left|\begin{pmatrix} 0 \\ 3 \\ 4 \end{pmatrix} \cdot \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}\right|}{5 \cdot 1} = \frac45$$

$\alpha \approx 36{,}87^\circ$.

#### Ergebnis

Die Seitenfläche ist um etwa $36{,}87^\circ$ gegen die Grundfläche geneigt.

<!-- pruefen: alpha = 36,87 -->

### f) Abstand und Lotfußpunkt · 5 BE {#f .abi}

Berechne den Abstand von $O$ zur Ebene $E$ und bestimme den Punkt $F$ in $E$, der $O$ am nächsten liegt.

#### Hinweis

Lotgerade durch $O$ mit Richtung $\vec n = (0 \mid 3 \mid 4)$ mit $E$ schneiden.

#### Lösungsweg

Lot: $X = r\,(0 \mid 3 \mid 4)$. Einsetzen: $9r + 16r = 12 \Rightarrow r = \tfrac{12}{25}$.

$$F\left(0 \;\middle|\; \tfrac{36}{25} \;\middle|\; \tfrac{48}{25}\right) = F(0 \mid 1{,}44 \mid 1{,}92)$$

Abstand: $|\overrightarrow{OF}| = \tfrac{12}{25} \cdot 5 = \tfrac{12}{5}$, zur Kontrolle mit der Hesseschen Normalform $\tfrac{|0 + 0 - 12|}{5}$.

#### Ergebnis

$d(O, E) = 2{,}4$, Lotfußpunkt $F(0 \mid 1{,}44 \mid 1{,}92)$.

<!-- pruefen: d = 2,4 -->
<!-- pruefen: F_y = 1,44 -->
<!-- pruefen: F_z = 1,92 -->

### g) Windschiefe Strecken · 9 BE {#g .abi}

Betrachtet werden die Gerade $g$ durch $A$ und $S$ und die Gerade $h$ durch $B$ und $D$ (Diagonale der Grundfläche).

Zeige, dass $g$ und $h$ windschief sind, und berechne ihren Abstand.

#### Hinweis

Richtungen nicht parallel und kein Schnittpunkt ⇒ windschief. Abstand: $\vec n = \vec u \times \vec v$, dann $d = \dfrac{|\overrightarrow{AB} \cdot \vec n|}{|\vec n|}$.

#### Lösungsweg

$$g\colon \vec x = \begin{pmatrix} -4 \\ -4 \\ 0 \end{pmatrix} + t\begin{pmatrix} 4 \\ 4 \\ 3 \end{pmatrix}$$

$$h\colon \vec x = \begin{pmatrix} 4 \\ -4 \\ 0 \end{pmatrix} + s\begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix}$$

Die Richtungen sind nicht parallel. Gleichsetzen: Aus der $z$-Zeile folgt $3t = 0$, also $t = 0$ und der Punkt $A$. $A$ liegt nicht auf $h$ (auf $h$ gilt $x + y = 0$, bei $A$ ist $x + y = -8$). Also windschief.

$$\vec n = \begin{pmatrix} 4 \\ 4 \\ 3 \end{pmatrix} \times \begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix}$$

$$\vec n = \begin{pmatrix} -3 \\ -3 \\ 8 \end{pmatrix},\quad |\vec n| = \sqrt{82}$$

$$d = \frac{\left|\begin{pmatrix} 8 \\ 0 \\ 0 \end{pmatrix} \cdot \begin{pmatrix} -3 \\ -3 \\ 8 \end{pmatrix}\right|}{\sqrt{82}} = \frac{24}{\sqrt{82}} \approx 2{,}65$$

#### Ergebnis

$g$ und $h$ sind windschief, ihr Abstand beträgt $\tfrac{24}{\sqrt{82}} \approx 2{,}65$.

<!-- pruefen: windschief = ja -->
<!-- pruefen: d = 2,65 -->
