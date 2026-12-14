---
titel: Zufallsgrößen
untertitel: Wahrscheinlichkeitsverteilung, Erwartungswert, faire Spiele, Varianz und Standardabweichung
stichworte: Zufallsgröße, Zufallsvariable, Wahrscheinlichkeitsverteilung, Verteilung, Erwartungswert, faires Spiel, Einsatz, Gewinn, Auszahlung, Varianz, Standardabweichung, Streuung, Glücksrad, Versicherung, Q3.1
---

## Worum geht's {#worum}

Eine **Zufallsgröße** $X$ ordnet jedem Ergebnis eines Zufallsexperiments eine **Zahl** zu – zum Beispiel den Gewinn bei einem Spiel oder die Anzahl der Sechsen.

Die **Wahrscheinlichkeitsverteilung** ist eine Tabelle: Welche Werte kann $X$ annehmen, und mit welcher Wahrscheinlichkeit?

Der **Erwartungswert** $E(X)$ ist der Wert, den man **auf lange Sicht im Durchschnitt** erhält. Bei einem Spiel sagt er dir, ob du auf Dauer gewinnst oder verlierst.

Die **Standardabweichung** $\sigma$ misst, wie stark die Werte um den Erwartungswert **streuen**. Zwei Spiele können denselben Erwartungswert haben und trotzdem ganz verschieden riskant sein.

> **Typischer Fehler:** Auszahlung und Gewinn verwechseln. **Gewinn = Auszahlung − Einsatz.** Ein Spiel ist **fair**, wenn der erwartete **Gewinn** null ist – also wenn die erwartete Auszahlung gleich dem Einsatz ist.

## Definitionen und Formeln {#formeln .formeln}

$X$ nimmt die Werte $x_1, x_2, \ldots, x_n$ mit den Wahrscheinlichkeiten $p_1, p_2, \ldots, p_n$ an. Dabei gilt $p_1 + p_2 + \ldots + p_n = 1$.

**Erwartungswert:**

$$\mu = E(X) = x_1 p_1 + x_2 p_2 + \ldots + x_n p_n$$

**Varianz:**

$$V(X) = (x_1 - \mu)^2 p_1 + \ldots + (x_n - \mu)^2 p_n$$

**Standardabweichung:**

$$\sigma = \sqrt{V(X)}$$

**Faires Spiel:** Für den Gewinn $G$ gilt $E(G) = 0$.

**Gewinn bei vielen Spielen:** Bei $n$ Spielen erwartet man insgesamt den Gewinn $n \cdot E(G)$.

## Beispiel: Würfelspiel {#beispiel .beispiel}

**Aufgabe:** Ein Spiel kostet 1 € Einsatz. Ein Würfel wird geworfen. Bei einer Sechs bekommt man 4 € ausgezahlt, bei einer Fünf 1 €, sonst nichts. Ist das Spiel fair?

**Gewinn $G$ = Auszahlung − Einsatz:**

| Augenzahl | Gewinn $g$ | $P(G = g)$ |
|---|---|---|
| 6 | $3$ € | $\frac{1}{6}$ |
| 5 | $0$ € | $\frac{1}{6}$ |
| 1 bis 4 | $-1$ € | $\frac{4}{6}$ |

**Erwartungswert:**

$$\begin{aligned} E(G) &= 3 \cdot \tfrac{1}{6} + 0 \cdot \tfrac{1}{6} + (-1) \cdot \tfrac{4}{6} \\ &= -\tfrac{1}{6} \approx -0{,}17 \end{aligned}$$

Das Spiel ist **nicht fair**: Auf lange Sicht verliert man etwa 17 Cent pro Spiel.

<!-- pruefen: E = -1/6 -->

## Aufgaben {#aufgaben}

### Glücksrad {#gluecksrad .basis}

Ein Glücksrad hat 8 gleich große Felder. Auf einem Feld steht 10 €, auf zwei Feldern 2 €, auf den übrigen fünf 0 €. $X$ ist der ausgezahlte Betrag.

**a)** Gib die Wahrscheinlichkeitsverteilung von $X$ an.

**b)** Berechne $E(X)$.

**c)** Welchen Einsatz muss der Betreiber verlangen, damit das Spiel fair ist?

#### Hinweis

c) Fair heißt: Einsatz = erwartete Auszahlung.

#### Lösungsweg

**a)**

| $x$ | $10$ | $2$ | $0$ |
|---|---|---|---|
| $P(X = x)$ | $\frac{1}{8}$ | $\frac{2}{8}$ | $\frac{5}{8}$ |

**b)**

$$E(X) = 10 \cdot \tfrac{1}{8} + 2 \cdot \tfrac{2}{8} + 0 = \tfrac{14}{8} = 1{,}75$$

**c)** Der faire Einsatz ist $1{,}75$ €.

#### Ergebnis

**b)** $E(X) = 1{,}75$ € **c)** $1{,}75$ €

<!-- pruefen: E = 1,75 -->

### Maximum zweier Würfel {#maximum .mittel}

Zwei Würfel werden geworfen. $X$ ist die größere der beiden Augenzahlen (bei gleichen Augenzahlen diese Zahl).

**a)** Bestimme die Wahrscheinlichkeitsverteilung von $X$.

**b)** Berechne $E(X)$. Runde auf zwei Nachkommastellen.

#### Hinweis

Zähle in der $6 \times 6$-Tabelle aller Würfe, wie oft das Maximum $1, 2, \ldots, 6$ ist. Beim Maximum $k$ ist ein Würfel $k$ und der andere höchstens $k$.

#### Lösungsweg

**a)** Maximum $k$: Paare, bei denen beide höchstens $k$ zeigen ($k^2$), minus die, bei denen beide höchstens $k - 1$ zeigen. Das sind $k^2 - (k-1)^2 = 2k - 1$ Paare.

| $k$ | $P(X = k)$ |
|---|---|
| 1 | $\frac{1}{36}$ |
| 2 | $\frac{3}{36}$ |
| 3 | $\frac{5}{36}$ |
| 4 | $\frac{7}{36}$ |
| 5 | $\frac{9}{36}$ |
| 6 | $\frac{11}{36}$ |

Probe: $1 + 3 + 5 + 7 + 9 + 11 = 36$ ✓

**b)**

$$\begin{aligned} E(X) &= \tfrac{1 \cdot 1 + 2 \cdot 3 + 3 \cdot 5 + 4 \cdot 7 + 5 \cdot 9 + 6 \cdot 11}{36} \\ &= \tfrac{161}{36} \approx 4{,}47 \end{aligned}$$

#### Ergebnis

**a)** $P(X = k) = \frac{2k - 1}{36}$ **b)** $E(X) = \frac{161}{36} \approx 4{,}47$

<!-- pruefen: P6 = 11/36 -->
<!-- pruefen: E = 161/36 -->

### Faires Spiel {#fair .mittel}

In einer Urne liegen 3 rote und 2 weiße Kugeln. Man zieht 2 Kugeln ohne Zurücklegen. Sind beide rot, werden 5 € ausgezahlt, sonst nichts.

**a)** Berechne die Wahrscheinlichkeit, zwei rote Kugeln zu ziehen.

**b)** Bestimme den Einsatz, bei dem das Spiel fair ist.

**c)** Der Betreiber verlangt 2 € Einsatz. Wie viel Gewinn macht er bei 400 Spielen im Mittel?

#### Hinweis

a) Pfadregel: $\frac{3}{5} \cdot \frac{2}{4}$ – oder mit Binomialkoeffizienten.

#### Lösungsweg

**a)** $P(\text{zwei rote}) = \frac{3}{5} \cdot \frac{2}{4} = \frac{3}{10}$

**b)** Erwartete Auszahlung: $5 \cdot \frac{3}{10} = 1{,}50$ €. Das ist der faire Einsatz.

**c)** Der Spieler verliert pro Spiel im Mittel $2 - 1{,}50 = 0{,}50$ €. Der Betreiber gewinnt bei 400 Spielen etwa $400 \cdot 0{,}50 = 200$ €.

#### Ergebnis

**a)** $\frac{3}{10}$ **b)** $1{,}50$ € **c)** etwa $200$ €

<!-- pruefen: p = 3/10 -->
<!-- pruefen: einsatz = 1,50 -->
<!-- pruefen: gewinn400 = 200 -->

### Gleicher Erwartungswert, andere Streuung {#streuung .mittel}

Zwei Glücksräder zahlen folgende Beträge (in €) aus:

| Rad A: Auszahlung | $0$ | $4$ |
|---|---|---|
| Wahrscheinlichkeit | $\frac{1}{2}$ | $\frac{1}{2}$ |

| Rad B: Auszahlung | $1$ | $2$ | $3$ |
|---|---|---|---|
| Wahrscheinlichkeit | $\frac{1}{4}$ | $\frac{1}{2}$ | $\frac{1}{4}$ |

**a)** Zeige, dass beide Räder denselben Erwartungswert haben.

**b)** Berechne für beide die Standardabweichung. Runde auf vier Nachkommastellen.

**c)** Welches Rad würde eine risikofreudige Person wählen? Begründe.

#### Hinweis

Varianz: quadrierte Abstände zum Erwartungswert, mit den Wahrscheinlichkeiten gewichtet.

#### Lösungsweg

**a)** $E(A) = 0 \cdot \frac{1}{2} + 4 \cdot \frac{1}{2} = 2$ und $E(B) = \frac{1}{4} + 1 + \frac{3}{4} = 2$.

**b)** Rad A:

$$\begin{aligned} V(A) &= (0 - 2)^2 \cdot \tfrac{1}{2} + (4 - 2)^2 \cdot \tfrac{1}{2} = 4 \\ \sigma_A &= 2 \end{aligned}$$

Rad B:

$$\begin{aligned} V(B) &= 1 \cdot \tfrac{1}{4} + 0 \cdot \tfrac{1}{2} + 1 \cdot \tfrac{1}{4} = \tfrac{1}{2} \\ \sigma_B &= \sqrt{0{,}5} \approx 0{,}7071 \end{aligned}$$

**c)** Rad A: Es streut viel stärker. Man kann dort mehr gewinnen (4 €), geht aber auch öfter leer aus.

#### Ergebnis

**a)** beide $2$ € **b)** $\sigma_A = 2$, $\sigma_B \approx 0{,}7071$ **c)** Rad A, weil es stärker streut

<!-- pruefen: E = 2 -->
<!-- pruefen: sigma_A = 2 -->
<!-- pruefen: sigma_B = 0,7071 -->

### Verteilung mit Unbekannten {#parameter .abi}

Eine Zufallsgröße $X$ hat folgende Verteilung:

| $x$ | $0$ | $1$ | $4$ |
|---|---|---|---|
| $P(X = x)$ | $0{,}2$ | $a$ | $b$ |

Außerdem ist $E(X) = 2$ bekannt.

**a)** Bestimme $a$ und $b$.

**b)** Berechne die Standardabweichung von $X$. Runde auf vier Nachkommastellen.

#### Hinweis

Zwei Bedingungen: Die Wahrscheinlichkeiten ergeben zusammen 1, und der Erwartungswert ist 2.

#### Lösungsweg

**a)**

$$\begin{aligned} \text{I:}\quad 0{,}2 + a + b &= 1 \\ \text{II:}\quad a + 4b &= 2 \end{aligned}$$

Aus I: $a = 0{,}8 - b$. In II: $0{,}8 + 3b = 2$, also $b = 0{,}4$ und $a = 0{,}4$.

**b)**

$$\begin{aligned} V(X) &= 4 \cdot 0{,}2 + 1 \cdot 0{,}4 + 4 \cdot 0{,}4 \\ &= 2{,}8 \end{aligned}$$

$\sigma = \sqrt{2{,}8} \approx 1{,}6733$

#### Ergebnis

**a)** $a = 0{,}4$, $b = 0{,}4$ **b)** $\sigma \approx 1{,}6733$

<!-- pruefen: a = 0,4 -->
<!-- pruefen: b = 0,4 -->
<!-- pruefen: V = 2,8 -->
<!-- pruefen: sigma = 1,6733 -->

### Handyversicherung {#versicherung .abi}

Eine Versicherung verlangt für ein Handy 60 € pro Jahr. Aus Erfahrung weiß sie: In einem Jahr gibt es bei 3 % der Verträge einen Totalschaden (sie zahlt 600 €) und bei 10 % eine Reparatur (sie zahlt 150 €). Mehr als ein Schaden pro Jahr kommt nicht vor.

**a)** Berechne den erwarteten Gewinn der Versicherung pro Vertrag und Jahr.

**b)** Wie viel Gewinn erwartet sie bei 2000 Verträgen?

**c)** Die Versicherung will die Erstattung für Reparaturen erhöhen, aber pro Vertrag weiterhin mindestens 20 € Gewinn erwarten. Wie hoch darf die Erstattung für eine Reparatur höchstens sein?

#### Hinweis

Gewinn der Versicherung = Beitrag − Auszahlung. c) Die Reparaturerstattung $r$ als Unbekannte einsetzen.

#### Lösungsweg

**a)** Gewinn = Beitrag − Erstattung, also $60 - 600 = -540$ bzw. $60 - 150 = -90$.

| Fall | Gewinn | $P$ |
|---|---|---|
| Totalschaden | $-540$ | $0{,}03$ |
| Reparatur | $-90$ | $0{,}10$ |
| kein Schaden | $60$ | $0{,}87$ |

$$\begin{aligned} E &= -540 \cdot 0{,}03 - 90 \cdot 0{,}1 + 60 \cdot 0{,}87 \\ &= -16{,}2 - 9 + 52{,}2 = 27 \end{aligned}$$

**b)** $2000 \cdot 27 = 54\,000$ €

**c)** Erwartete Auszahlung: $600 \cdot 0{,}03 + r \cdot 0{,}1 = 18 + 0{,}1r$.

$$\begin{aligned} 60 - 18 - 0{,}1r &\ge 20 \\ 0{,}1r &\le 22 \\ r &\le 220 \end{aligned}$$

#### Ergebnis

**a)** $27$ € **b)** $54\,000$ € **c)** höchstens $220$ €

<!-- pruefen: E = 27 -->
<!-- pruefen: r_max = 220 -->
