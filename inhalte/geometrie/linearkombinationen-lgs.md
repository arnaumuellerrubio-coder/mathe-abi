---
titel: Linearkombinationen und LGS
untertitel: Gauß-Verfahren, Lösbarkeit und lineare Abhängigkeit
stichworte: lineares Gleichungssystem, LGS, Gauß-Verfahren, Gaußalgorithmus, Stufenform, Dreiecksform, Additionsverfahren, Lösungsmenge, eindeutig lösbar, unlösbar, unendlich viele Lösungen, Linearkombination, linear abhängig, linear unabhängig, komplanar, Parameter, Q2.2
---

## Worum geht's {#worum}

In der Geometrie führen fast alle Fragen auf ein **lineares Gleichungssystem (LGS)**: Schneiden sich zwei Geraden? Liegt ein Punkt in einer Ebene? Mit dem **Gauß-Verfahren** löst du jedes LGS nach demselben Schema.

Die Idee: Du erzeugst durch geschicktes Addieren von Gleichungen **Nullen**, bis das System eine **Stufenform** hat. Dann liest du die Lösung von unten nach oben ab.

Eng damit verwandt ist die **Linearkombination**: Lässt sich ein Vektor aus anderen „zusammenbauen“, also als $r \cdot \vec{a} + s \cdot \vec{b}$ schreiben? Auch das ist ein LGS.

> **Typischer Fehler:** Beim Umformen nur die linke Seite verändern. Jede Rechnung betrifft die **ganze Gleichung** – auch die rechte Seite. Und: Nicht vergessen, das Ergebnis in die **ursprünglichen** Gleichungen einzusetzen (Probe).

## Definitionen und Formeln {#formeln .formeln}

**Erlaubte Umformungen** (die Lösungsmenge bleibt gleich):

1. zwei Gleichungen vertauschen
2. eine Gleichung mit einer Zahl $\neq 0$ multiplizieren
3. ein Vielfaches einer Gleichung zu einer anderen addieren

**Gauß-Verfahren** für drei Unbekannte:

1. Mit Gleichung I das $x$ aus II und III entfernen.
2. Mit der neuen II das $y$ aus III entfernen.
3. III nach $z$ auflösen, dann rückwärts einsetzen.

**Lösbarkeit** – an der letzten Zeile der Stufenform erkennbar:

| letzte Zeile | Lösungen |
|---|---|
| $c \cdot z = d$ mit $c \neq 0$ | genau eine |
| $0 = d$ mit $d \neq 0$ | keine (Widerspruch) |
| $0 = 0$ | unendlich viele |

**Linearkombination:** $\vec{c}$ ist eine Linearkombination von $\vec{a}$ und $\vec{b}$, wenn $\vec{c} = r\vec{a} + s\vec{b}$ für Zahlen $r$, $s$ gilt.

**Lineare Abhängigkeit:** Drei Vektoren sind **linear abhängig** (komplanar, liegen in einer Ebene), wenn sich einer als Linearkombination der anderen schreiben lässt. Gleichwertig: $r\vec{a} + s\vec{b} + t\vec{c} = \vec{0}$ hat eine Lösung außer $r = s = t = 0$.

## Beispiel: Gauß-Verfahren {#beispiel .beispiel}

**Aufgabe:** Löse das LGS.

$$\begin{aligned} \text{I:}\quad x + y + z &= 6 \\ \text{II:}\quad 2x - y + z &= 3 \\ \text{III:}\quad x + 2y - z &= 2 \end{aligned}$$

**Schritt 1:** $x$ aus II und III entfernen.

$$\begin{aligned} \text{II} - 2 \cdot \text{I:}\quad -3y - z &= -9 \\ \text{III} - \text{I:}\quad y - 2z &= -4 \end{aligned}$$

**Schritt 2:** $y$ aus der letzten Gleichung entfernen. Neue III $\cdot\, 3$ plus neue II:

$$-7z = -21$$

**Schritt 3:** Rückwärts einsetzen. $z = 3$. Aus $y - 2z = -4$: $y = 2$. Aus I: $x = 6 - 2 - 3 = 1$.

**Probe:** II: $2 - 2 + 3 = 3$ ✓, III: $1 + 4 - 3 = 2$ ✓

Lösung: $x = 1$, $y = 2$, $z = 3$.

<!-- pruefen: x = 1 -->
<!-- pruefen: y = 2 -->
<!-- pruefen: z = 3 -->

## Aufgaben {#aufgaben}

### Gauß-Verfahren {#gauss .basis}

Löse das LGS mit dem Gauß-Verfahren.

$$\begin{aligned} \text{I:}\quad x + 2y - z &= 1 \\ \text{II:}\quad 2x + y + z &= 5 \\ \text{III:}\quad -x + y + 2z &= 4 \end{aligned}$$

#### Hinweis

Rechne $\text{II} - 2 \cdot \text{I}$ und $\text{III} + \text{I}$.

#### Lösungsweg

$$\begin{aligned} \text{II} - 2 \cdot \text{I:}\quad -3y + 3z &= 3 \\ \text{III} + \text{I:}\quad 3y + z &= 5 \end{aligned}$$

Die beiden neuen Gleichungen addieren: $4z = 8$, also $z = 2$.

Aus $3y + z = 5$: $y = 1$. Aus I: $x = 1 - 2 + 2 = 1$.

Probe: II: $2 + 1 + 2 = 5$ ✓, III: $-1 + 1 + 4 = 4$ ✓

#### Ergebnis

$x = 1$, $y = 1$, $z = 2$

<!-- pruefen: x = 1 -->
<!-- pruefen: y = 1 -->
<!-- pruefen: z = 2 -->

### Linearkombination {#linearkombination .basis}

Gegeben sind $\vec{a} = \begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix}$ und $\vec{b} = \begin{pmatrix} 2 \\ -1 \\ 1 \end{pmatrix}$.

**a)** Stelle $\vec{c} = \begin{pmatrix} 5 \\ -1 \\ 4 \end{pmatrix}$ als Linearkombination von $\vec{a}$ und $\vec{b}$ dar.

**b)** Zeige, dass $\vec{d} = \begin{pmatrix} 1 \\ 2 \\ 4 \end{pmatrix}$ keine Linearkombination von $\vec{a}$ und $\vec{b}$ ist.

#### Hinweis

Zeilenweise aufschreiben: drei Gleichungen, zwei Unbekannte. Löse mit zwei Gleichungen und prüfe die dritte.

#### Lösungsweg

**a)**

$$\begin{aligned} r + 2s &= 5 \\ r - s &= -1 \\ 2r + s &= 4 \end{aligned}$$

Erste minus zweite: $3s = 6$, also $s = 2$ und $r = 1$. Dritte: $2 + 2 = 4$ ✓. Also $\vec{c} = \vec{a} + 2\vec{b}$.

**b)**

$$\begin{aligned} r + 2s &= 1 \\ r - s &= 2 \\ 2r + s &= 4 \end{aligned}$$

Aus den ersten beiden: $3s = -1$, also $s = -\frac{1}{3}$ und $r = \frac{5}{3}$. Dritte: $\frac{10}{3} - \frac{1}{3} = 3 \neq 4$. Widerspruch – keine Linearkombination.

#### Ergebnis

**a)** $\vec{c} = 1 \cdot \vec{a} + 2 \cdot \vec{b}$, also $r = 1$, $s = 2$
**b)** Die dritte Gleichung liefert $3 \neq 4$ – nicht darstellbar.

<!-- pruefen: r = 1 -->
<!-- pruefen: s = 2 -->
<!-- pruefen: d_darstellbar = nein -->

### Wie viele Lösungen? {#loesbarkeit .mittel}

Untersuche die Lösbarkeit und gib gegebenenfalls die Lösungsmenge an.

**a)**

$$\begin{aligned} x + y + z &= 2 \\ x - y + 2z &= 1 \\ 2x + 3z &= 4 \end{aligned}$$

**b)** dasselbe LGS, aber mit der rechten Seite $3$ statt $4$ in der dritten Gleichung.

#### Hinweis

Addiere die ersten beiden Gleichungen und vergleiche mit der dritten.

#### Lösungsweg

**a)** I + II ergibt $2x + 3z = 3$. Die dritte Gleichung sagt $2x + 3z = 4$. Widerspruch $3 = 4$: **keine Lösung**.

**b)** Jetzt sagt die dritte Gleichung dasselbe wie I + II – sie fällt weg ($0 = 0$). Es bleiben zwei Gleichungen für drei Unbekannte: **unendlich viele Lösungen**.

Setze $z = t$. Aus $2x + 3t = 3$: $x = 1{,}5 - 1{,}5t$. Aus I: $y = 2 - x - t = 0{,}5 + 0{,}5t$.

$$L = \left\{(1{,}5 - 1{,}5t \mid 0{,}5 + 0{,}5t \mid t) \;\middle|\; t \in \mathbb{R}\right\}$$

Probe mit $t = 1$: $(0 \mid 1 \mid 1)$ erfüllt alle drei Gleichungen ✓

#### Ergebnis

**a)** keine Lösung ($3 = 4$ ist falsch)
**b)** unendlich viele: $x = 1{,}5 - 1{,}5t$, $y = 0{,}5 + 0{,}5t$, $z = t$

<!-- pruefen: a_loesbar = nein -->
<!-- pruefen: b_unendlich = ja -->

### Linear abhängig? {#abhaengig .mittel}

Gegeben sind $\vec{a} = \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}$ und $\vec{b} = \begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix}$.

**a)** Untersuche, ob $\vec{a}$, $\vec{b}$ und $\vec{c} = \begin{pmatrix} 2 \\ 3 \\ 7 \end{pmatrix}$ linear abhängig sind.

**b)** Dieselbe Frage für $\vec{e} = \begin{pmatrix} 2 \\ 3 \\ 6 \end{pmatrix}$.

#### Hinweis

Versuche, $\vec{c}$ als $r\vec{a} + s\vec{b}$ zu schreiben. Die ersten beiden Zeilen liefern $r$ und $s$ sofort.

#### Lösungsweg

**a)** Erste Zeile: $r = 2$. Zweite Zeile: $s = 3$. Dritte: $2 \cdot 2 + 3 \cdot 1 = 7$ ✓. Also $\vec{c} = 2\vec{a} + 3\vec{b}$: **linear abhängig**, die drei Vektoren liegen in einer Ebene.

**b)** Wieder $r = 2$, $s = 3$. Dritte Zeile: $7 \neq 6$. **Linear unabhängig**.

#### Ergebnis

**a)** linear abhängig, $\vec{c} = 2\vec{a} + 3\vec{b}$
**b)** linear unabhängig

<!-- pruefen: a_abhaengig = ja -->
<!-- pruefen: b_abhaengig = nein -->

### Preise am Kiosk {#kiosk .abi}

An einem Schulkiosk kosten Brezeln, Saft und Äpfel jeweils einen festen Preis. Drei Einkäufe:

- 3 Brezeln, 2 Säfte und 1 Apfel kosten zusammen $7{,}20\,€$.
- 1 Brezel, 3 Säfte und 2 Äpfel kosten zusammen $6{,}90\,€$.
- 2 Brezeln, 1 Saft und 4 Äpfel kosten zusammen $6{,}30\,€$.

Bestimme die drei Preise.

#### Hinweis

Brezel $x$, Saft $y$, Apfel $z$. Nimm die Gleichung mit „1 Brezel“ als Gleichung I – dann ist das Eliminieren am einfachsten.

#### Lösungsweg

$$\begin{aligned} \text{I:}\quad x + 3y + 2z &= 6{,}9 \\ \text{II:}\quad 3x + 2y + z &= 7{,}2 \\ \text{III:}\quad 2x + y + 4z &= 6{,}3 \end{aligned}$$

$$\begin{aligned} \text{II} - 3 \cdot \text{I:}\quad -7y - 5z &= -13{,}5 \\ \text{III} - 2 \cdot \text{I:}\quad -5y &= -7{,}5 \end{aligned}$$

Aus der letzten Gleichung: $y = 1{,}5$. Dann $-10{,}5 - 5z = -13{,}5$, also $z = 0{,}6$. Aus I: $x = 6{,}9 - 4{,}5 - 1{,}2 = 1{,}2$.

Probe: $3 \cdot 1{,}2 + 2 \cdot 1{,}5 + 0{,}6 = 7{,}2$ ✓, $2 \cdot 1{,}2 + 1{,}5 + 4 \cdot 0{,}6 = 6{,}3$ ✓

#### Ergebnis

Brezel $1{,}20\,€$, Saft $1{,}50\,€$, Apfel $0{,}60\,€$

<!-- pruefen: x = 1,2 -->
<!-- pruefen: y = 1,5 -->
<!-- pruefen: z = 0,6 -->

### LGS mit Parameter {#parameter .abi}

Gegeben ist das LGS

$$\begin{aligned} x + y + z &= 1 \\ x + 2y + 3z &= 2 \\ x + 3y + az &= 3 \end{aligned}$$

**a)** Bestimme, für welchen Wert von $a$ das LGS nicht eindeutig lösbar ist, und entscheide, ob es dann keine oder unendlich viele Lösungen hat.

**b)** Bestimme die Lösung für alle anderen Werte von $a$.

#### Hinweis

Bringe das LGS auf Stufenform. In der letzten Zeile steht dann $(a - \ldots) \cdot z = \ldots$.

#### Lösungsweg

$$\begin{aligned} \text{II} - \text{I:}\quad y + 2z &= 1 \\ \text{III} - \text{I:}\quad 2y + (a - 1)z &= 2 \end{aligned}$$

Zweite minus zweimal erste der neuen Gleichungen:

$$(a - 5) \cdot z = 0$$

**a)** Für $a = 5$ steht da $0 = 0$: **unendlich viele Lösungen**. (Keine Lösung kommt nie vor, denn rechts steht $0$.)

**b)** Für $a \neq 5$ darf man durch $a - 5$ teilen: $z = 0$. Dann $y = 1$ und $x = 1 - 1 - 0 = 0$.

#### Ergebnis

**a)** $a = 5$: unendlich viele Lösungen
**b)** $a \neq 5$: $x = 0$, $y = 1$, $z = 0$

<!-- pruefen: a_krit = 5 -->
<!-- pruefen: unendlich = ja -->
<!-- pruefen: x = 0 -->
<!-- pruefen: y = 1 -->
<!-- pruefen: z = 0 -->
