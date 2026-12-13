---
titel: Funktionen rekonstruieren
untertitel: Steckbriefaufgaben – vom Text zur Funktionsgleichung
stichworte: Steckbriefaufgabe, Rekonstruktion, Funktion bestimmen, ganzrationale Funktion bestimmen, Bedingungen aufstellen, lineares Gleichungssystem, LGS, Gauß-Verfahren, Einsetzungsverfahren, Symmetrie, Hochpunkt, Tiefpunkt, Wendepunkt, Wendetangente, Übergang, knickfrei, Trassierung, Q2.1
---

## Worum geht's {#worum}

Normalerweise ist die Funktion gegeben und du suchst Eigenschaften wie Nullstellen oder Extrempunkte. Bei der **Rekonstruktion** ist es umgekehrt: Du kennst Eigenschaften des Graphen und suchst die **Funktionsgleichung**.

Der Ablauf ist immer gleich:

1. **Ansatz** mit unbekannten Koeffizienten, z. B. $f(x) = ax^3 + bx^2 + cx + d$.
2. Jede Eigenschaft aus dem Text in eine **Gleichung** übersetzen.
3. Das **lineare Gleichungssystem** lösen.
4. **Probe**: Hat die gefundene Funktion wirklich alle Eigenschaften?

Für eine Funktion vom Grad $n$ brauchst du $n + 1$ Bedingungen – so viele, wie es Unbekannte gibt.

> **Typischer Fehler:** Aus „Hochpunkt $H(2 \mid 5)$“ nur **eine** Gleichung machen. Darin stecken **zwei** Informationen: Der Punkt liegt auf dem Graphen ($f(2) = 5$), **und** dort ist eine waagrechte Tangente ($f'(2) = 0$).

## Definitionen und Formeln {#formeln .formeln}

**Übersetzungstabelle:**

| Eigenschaft im Text | Gleichung |
|---|---|
| Punkt $P(x_0 \mid y_0)$ auf dem Graphen | $f(x_0) = y_0$ |
| schneidet die $y$-Achse bei $c$ | $f(0) = c$ |
| Nullstelle bei $x_0$ | $f(x_0) = 0$ |
| Extremstelle bei $x_0$ | $f'(x_0) = 0$ |
| Wendestelle bei $x_0$ | $f''(x_0) = 0$ |
| Steigung $m$ bei $x_0$ | $f'(x_0) = m$ |
| berührt die $x$-Achse bei $x_0$ | $f(x_0) = 0$ und $f'(x_0) = 0$ |
| Sattelpunkt bei $x_0$ | $f'(x_0) = 0$ und $f''(x_0) = 0$ |

**Symmetrie spart Unbekannte:**

- achsensymmetrisch zur $y$-Achse → nur gerade Potenzen: $f(x) = ax^4 + bx^2 + c$
- punktsymmetrisch zum Ursprung → nur ungerade Potenzen: $f(x) = ax^3 + cx$

**Ableitungen des allgemeinen Ansatzes 3. Grades:**

$$\begin{aligned} f(x) &= ax^3 + bx^2 + cx + d \\ f'(x) &= 3ax^2 + 2bx + c \\ f''(x) &= 6ax + 2b \end{aligned}$$

## Beispiel: Funktion dritten Grades {#beispiel .beispiel}

**Aufgabe:** Der Graph einer ganzrationalen Funktion 3. Grades hat im Ursprung einen Wendepunkt und den Hochpunkt $H(-1 \mid 2)$. Bestimme die Funktionsgleichung.

**1. Ansatz:** $f(x) = ax^3 + bx^2 + cx + d$

**2. Bedingungen:**

| Eigenschaft | Gleichung |
|---|---|
| $W$ im Ursprung: Punkt | $f(0) = 0 \Rightarrow d = 0$ |
| $W$ im Ursprung: Wendestelle | $f''(0) = 0 \Rightarrow 2b = 0$ |
| $H(-1 \mid 2)$: Punkt | $-a + b - c + d = 2$ |
| $H(-1 \mid 2)$: waagrecht | $3a - 2b + c = 0$ |

**3. Lösen:** Mit $b = d = 0$ bleibt

$$\begin{aligned} \text{I:}\quad -a - c &= 2 \\ \text{II:}\quad 3a + c &= 0 \end{aligned}$$

I + II: $2a = 2$, also $a = 1$ und $c = -3$.

$$f(x) = x^3 - 3x$$

**4. Probe:** $f(-1) = -1 + 3 = 2$ ✓. $f'(x) = 3x^2 - 3$, $f'(-1) = 0$ ✓, und $f'$ wechselt bei $-1$ von $+$ nach $-$: wirklich ein Hochpunkt ✓. $f''(x) = 6x$ wechselt bei $0$ das Vorzeichen ✓.

```graph
f(x) = x^3 - 3x
x: -2,5 .. 2,5
y: -3 .. 3
punkte: H(-1|2); W(0|0)
```

<!-- pruefen: a = 1 -->
<!-- pruefen: b = 0 -->
<!-- pruefen: c = -3 -->
<!-- pruefen: d = 0 -->

## Aufgaben {#aufgaben}

### Parabel durch drei Punkte {#parabel .basis}

Bestimme die Parabel $f(x) = ax^2 + bx + c$ durch die Punkte $A(0 \mid 1)$, $B(1 \mid 0)$ und $C(3 \mid 4)$.

#### Hinweis

Setze jeden Punkt ein. Aus $A$ bekommst du $c$ sofort.

#### Lösungsweg

$A$: $c = 1$.

$$\begin{aligned} B:\quad a + b + 1 &= 0 \\ C:\quad 9a + 3b + 1 &= 4 \end{aligned}$$

Aus $B$: $b = -1 - a$. In $C$: $9a - 3 - 3a + 1 = 4$, also $6a = 6$ und $a = 1$, $b = -2$.

$f(x) = x^2 - 2x + 1 = (x - 1)^2$

Probe: $f(3) = 9 - 6 + 1 = 4$ ✓

#### Ergebnis

$f(x) = x^2 - 2x + 1$, also $a = 1$, $b = -2$, $c = 1$

<!-- pruefen: a = 1 -->
<!-- pruefen: b = -2 -->
<!-- pruefen: c = 1 -->

### Parabel aus dem Scheitel {#scheitel .basis}

Eine Parabel hat den Scheitel $S(2 \mid -3)$ und geht durch $P(0 \mid 1)$. Bestimme ihre Gleichung in der Form $f(x) = ax^2 + bx + c$.

#### Hinweis

Scheitelform: $f(x) = a(x - 2)^2 - 3$. Dann nur noch $a$ bestimmen.

#### Lösungsweg

$f(0) = 4a - 3 = 1$ ergibt $a = 1$.

$$\begin{aligned} f(x) &= (x - 2)^2 - 3 \\ &= x^2 - 4x + 1 \end{aligned}$$

#### Ergebnis

$f(x) = x^2 - 4x + 1$, also $a = 1$, $b = -4$, $c = 1$

<!-- pruefen: a = 1 -->
<!-- pruefen: b = -4 -->
<!-- pruefen: c = 1 -->

### Punktsymmetrische Funktion {#punktsymmetrisch .mittel}

Der Graph einer ganzrationalen Funktion 3. Grades ist punktsymmetrisch zum Ursprung und hat den Tiefpunkt $T(2 \mid -4)$. Bestimme die Funktionsgleichung.

#### Hinweis

Punktsymmetrie: Ansatz $f(x) = ax^3 + cx$. Der Tiefpunkt liefert zwei Gleichungen.

#### Lösungsweg

$f'(x) = 3ax^2 + c$.

$$\begin{aligned} f(2) = -4:\quad 8a + 2c &= -4 \\ f'(2) = 0:\quad 12a + c &= 0 \end{aligned}$$

Aus der zweiten Gleichung: $c = -12a$. Eingesetzt: $8a - 24a = -4$, also $a = \frac{1}{4}$ und $c = -3$.

$f(x) = \frac{1}{4}x^3 - 3x$

Probe: $f'(x) = \frac{3}{4}x^2 - 3$ wechselt bei $2$ von $-$ nach $+$: Tiefpunkt ✓

```graph
f(x) = 0,25x^3 - 3x
x: -4,5 .. 4,5
y: -6 .. 6
punkte: H(-2|4); T(2|-4)
```

#### Ergebnis

$f(x) = \frac{1}{4}x^3 - 3x$

<!-- pruefen: a = 1/4 -->
<!-- pruefen: c = -3 -->

### Achsensymmetrische Funktion vierten Grades {#vierter-grad .mittel}

Der Graph einer ganzrationalen Funktion 4. Grades ist achsensymmetrisch zur $y$-Achse, schneidet die $y$-Achse bei $2$ und hat den Wendepunkt $W(1 \mid -3)$. Bestimme die Funktionsgleichung.

#### Hinweis

Ansatz $f(x) = ax^4 + bx^2 + c$. Drei Unbekannte, drei Bedingungen: $f(0) = 2$, $f(1) = -3$, $f''(1) = 0$.

#### Lösungsweg

$f''(x) = 12ax^2 + 2b$.

$$\begin{aligned} f(0) = 2:\quad c &= 2 \\ f(1) = -3:\quad a + b + 2 &= -3 \\ f''(1) = 0:\quad 12a + 2b &= 0 \end{aligned}$$

Aus der dritten Gleichung: $b = -6a$. Eingesetzt: $a - 6a = -5$, also $a = 1$, $b = -6$.

$f(x) = x^4 - 6x^2 + 2$

Probe: $f''(x) = 12x^2 - 12$ wechselt bei $1$ das Vorzeichen ✓

#### Ergebnis

$f(x) = x^4 - 6x^2 + 2$

<!-- pruefen: a = 1 -->
<!-- pruefen: b = -6 -->
<!-- pruefen: c = 2 -->

### Skaterampe {#rampe .abi}

Eine Skaterampe soll vom Boden im Punkt $(0 \mid 0)$ zu einer Plattform im Punkt $(4 \mid 2)$ führen (Angaben in Metern). Boden und Plattform sind waagrecht. Damit man nicht hängenbleibt, soll der Übergang an beiden Stellen **knickfrei** sein.

**a)** Bestimme eine ganzrationale Funktion 3. Grades für das Profil der Rampe.

**b)** Bestimme die Stelle, an der die Rampe am steilsten ist, und den Steigungswinkel dort.

#### Hinweis

Knickfrei heißt: Die Steigung der Rampe stimmt mit der Steigung von Boden bzw. Plattform überein, also $f'(0) = 0$ und $f'(4) = 0$. Zusammen mit den beiden Punkten sind das vier Bedingungen.

#### Lösungsweg

**a)** Ansatz $f(x) = ax^3 + bx^2 + cx + d$. Aus $f(0) = 0$ und $f'(0) = 0$ folgen $d = 0$ und $c = 0$.

$$\begin{aligned} f(4) = 2:\quad 64a + 16b &= 2 \\ f'(4) = 0:\quad 48a + 8b &= 0 \end{aligned}$$

Aus der zweiten Gleichung: $b = -6a$. Eingesetzt: $64a - 96a = 2$, also $a = -\frac{1}{16}$ und $b = \frac{3}{8}$.

$f(x) = -\frac{1}{16}x^3 + \frac{3}{8}x^2$

**b)** Steilste Stelle = Wendestelle: $f''(x) = -\frac{3}{8}x + \frac{3}{4} = 0$ ergibt $x = 2$.

$f'(2) = -\frac{3}{16} \cdot 4 + \frac{3}{4} \cdot 2 = \frac{3}{4}$, also $\tan(\alpha) = 0{,}75$ und $\alpha \approx 36{,}87°$.

```graph
f(x) = -0,0625x^3 + 0,375x^2 | [0; 4]
b(x) = 0 | [-1; 0]
p(x) = 2 | [4; 5]
x: -1 .. 5
y: -0,5 .. 3
punkte: W(2|1)
```

#### Ergebnis

**a)** $f(x) = -\frac{1}{16}x^3 + \frac{3}{8}x^2$
**b)** bei $x = 2$, Steigung $0{,}75$, Winkel $\alpha \approx 36{,}87°$

<!-- pruefen: a = -1/16 -->
<!-- pruefen: b = 3/8 -->
<!-- pruefen: x_steil = 2 -->
<!-- pruefen: m = 3/4 -->
<!-- pruefen: winkel = 36,87 -->

### Wendetangente vorgegeben {#wendetangente .abi}

Der Graph einer ganzrationalen Funktion 3. Grades schneidet die $y$-Achse bei $2$. Er hat bei $x = 1$ einen Wendepunkt mit der Wendetangente $t(x) = -2x + 3$.

**a)** Gib die vier Bedingungen an.

**b)** Bestimme die Funktionsgleichung.

#### Hinweis

Aus der Wendetangente folgen **zwei** Informationen: der Punkt $W(1 \mid t(1))$ und die Steigung $f'(1) = -2$. Dazu kommt $f''(1) = 0$.

#### Lösungsweg

**a)** $t(1) = 1$, also $W(1 \mid 1)$.

$$\begin{aligned} f(0) = 2:\quad d &= 2 \\ f(1) = 1:\quad a + b + c + d &= 1 \\ f'(1) = -2:\quad 3a + 2b + c &= -2 \\ f''(1) = 0:\quad 6a + 2b &= 0 \end{aligned}$$

**b)** Mit $d = 2$ und $b = -3a$:

$$\begin{aligned} a - 3a + c &= -1 \;\Rightarrow\; c = 2a - 1 \\ 3a - 6a + c &= -2 \;\Rightarrow\; c = 3a - 2 \end{aligned}$$

Gleichsetzen: $2a - 1 = 3a - 2$, also $a = 1$, $b = -3$, $c = 1$.

$f(x) = x^3 - 3x^2 + x + 2$

Probe: $f(1) = 1 - 3 + 1 + 2 = 1$ ✓, $f'(1) = 3 - 6 + 1 = -2$ ✓, $f''(x) = 6x - 6$ wechselt bei $1$ das Vorzeichen ✓

```graph
f(x) = x^3 - 3x^2 + x + 2
t(x) = -2x + 3 | gestrichelt
x: -1,5 .. 3,5
y: -3 .. 6
punkte: W(1|1)
```

#### Ergebnis

**a)** $f(0) = 2$, $f(1) = 1$, $f'(1) = -2$, $f''(1) = 0$
**b)** $f(x) = x^3 - 3x^2 + x + 2$

<!-- pruefen: a = 1 -->
<!-- pruefen: b = -3 -->
<!-- pruefen: c = 1 -->
<!-- pruefen: d = 2 -->
