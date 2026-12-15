---
titel: Teil A Geometrie – ohne Hilfsmittel
untertitel: Vier kurze Aufgaben zu Vektoren, Geraden und Skalarprodukt
sachgebiet: geometrie
teil: A
be: 20
zeit: ca. 35 min
themen: vektoren-grundlagen, linearkombinationen-lgs, geraden, skalarprodukt-winkel
stichworte: Abi, Teil A, hilfsmittelfrei, Parallelogramm, Linearkombination, linear abhängig, Punktprobe, orthogonal
---

## So gehst du vor {#vorgehen}

Ohne Taschenrechner: Alle Rechnungen gehen mit kleinen ganzen Zahlen auf. Schreib die Vektoren sauber untereinander, dann passieren kaum Vorzeichenfehler.

## Aufgaben

### 1) Parallelogramm · 5 BE {#parallelogramm .abi}

Gegeben sind $A(1 \mid 2 \mid 0)$, $B(3 \mid -1 \mid 2)$ und $C(0 \mid 4 \mid 1)$.

Bestimme $D$ so, dass $ABCD$ ein Parallelogramm ist, und berechne die Länge der Seite $AB$.

#### Hinweis

Im Parallelogramm gilt $\overrightarrow{AD} = \overrightarrow{BC}$.

#### Lösungsweg

$$\overrightarrow{BC} = \begin{pmatrix} -3 \\ 5 \\ -1 \end{pmatrix},\quad \vec d = \vec a + \overrightarrow{BC} = \begin{pmatrix} -2 \\ 7 \\ -1 \end{pmatrix}$$

$$|\overrightarrow{AB}| = \left|\begin{pmatrix} 2 \\ -3 \\ 2 \end{pmatrix}\right| = \sqrt{4 + 9 + 4} = \sqrt{17}$$

#### Ergebnis

$D(-2 \mid 7 \mid -1)$, $|AB| = \sqrt{17} \approx 4{,}12$.

<!-- pruefen: D_x = -2 -->
<!-- pruefen: D_y = 7 -->
<!-- pruefen: D_z = -1 -->
<!-- pruefen: AB^2 = 17 -->

### 2) Linear abhängig? · 5 BE {#linearkombination .abi}

Zeige, dass sich $\vec c$ als Linearkombination von $\vec a$ und $\vec b$ darstellen lässt:

$$\vec a = \begin{pmatrix} 1 \\ 2 \\ -1 \end{pmatrix},\quad \vec b = \begin{pmatrix} 2 \\ 0 \\ 1 \end{pmatrix},\quad \vec c = \begin{pmatrix} 4 \\ 4 \\ -1 \end{pmatrix}$$

#### Hinweis

Ansatz $r\vec a + s\vec b = \vec c$. Die zweite Zeile liefert $r$ sofort.

#### Lösungsweg

$$\begin{aligned}
r + 2s &= 4 \\
2r &= 4 \;\Rightarrow\; r = 2 \\
-r + s &= -1
\end{aligned}$$

Aus Zeile 1: $s = 1$. Probe in Zeile 3: $-2 + 1 = -1$ ✓.

#### Ergebnis

$\vec c = 2\vec a + 1\vec b$. Die drei Vektoren sind linear abhängig (sie liegen in einer Ebene).

<!-- pruefen: r = 2 -->
<!-- pruefen: s = 1 -->

### 3) Punktprobe · 5 BE {#punktprobe .abi}

Gegeben ist $g\colon \vec x = \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix} + t\begin{pmatrix} 2 \\ 1 \\ -2 \end{pmatrix}$.

Prüfe, ob $P(5 \mid 2 \mid -2)$ und $Q(3 \mid 1 \mid 1)$ auf $g$ liegen.

#### Hinweis

Aus einer Koordinate $t$ bestimmen und mit den anderen Koordinaten vergleichen.

#### Lösungsweg

$P$: $1 + 2t = 5 \Rightarrow t = 2$. Dann $y = 2$ ✓, $z = 2 - 4 = -2$ ✓. $P$ liegt auf $g$.

$Q$: $1 + 2t = 3 \Rightarrow t = 1$. Dann $y = 1$ ✓, aber $z = 2 - 2 = 0 \neq 1$. $Q$ liegt nicht auf $g$.

#### Ergebnis

$P$ liegt auf $g$ (für $t = 2$), $Q$ nicht.

<!-- pruefen: P_auf_g = ja -->
<!-- pruefen: Q_auf_g = nein -->

### 4) Orthogonal machen · 5 BE {#orthogonal .abi}

Bestimme $k$ so, dass die Vektoren $\vec u = \begin{pmatrix} k \\ 2 \\ -1 \end{pmatrix}$ und $\vec v = \begin{pmatrix} 3 \\ k \\ 4 \end{pmatrix}$ senkrecht zueinander sind.

#### Hinweis

Senkrecht heißt Skalarprodukt null.

#### Lösungsweg

$$\begin{aligned}
\vec u \cdot \vec v &= 3k + 2k - 4 = 5k - 4 \\
5k - 4 &= 0 \;\Rightarrow\; k = \tfrac45
\end{aligned}$$

#### Ergebnis

Für $k = \tfrac45$ stehen $\vec u$ und $\vec v$ senkrecht aufeinander.

<!-- pruefen: k = 4/5 -->
