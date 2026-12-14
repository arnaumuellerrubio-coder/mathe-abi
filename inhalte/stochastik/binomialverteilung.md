---
titel: Binomialverteilung
untertitel: Bernoulli-Formel, kumulierte Wahrscheinlichkeiten, Erwartungswert und Standardabweichung
stichworte: Binomialverteilung, Bernoulli-Kette, Bernoulli-Experiment, Bernoulli-Formel, Treffer, Trefferwahrscheinlichkeit, kumuliert, höchstens, mindestens, genau, mehr als, weniger als, Erwartungswert, Standardabweichung, n p, dreimal mindestens, Qualitätskontrolle, Ausschuss, Q3.2
---

## Worum geht's {#worum}

Viele Zufallsexperimente bestehen aus **gleichen, unabhängigen Wiederholungen** mit nur zwei interessanten Ausgängen: **Treffer** oder **Niete**. Beispiele: zehn Freiwürfe (Treffer oder nicht), 50 Bauteile prüfen (defekt oder nicht), fünfmal würfeln (Sechs oder keine Sechs).

So ein Experiment heißt **Bernoulli-Kette** der Länge $n$ mit Trefferwahrscheinlichkeit $p$. Die Anzahl $X$ der Treffer ist dann **binomialverteilt**.

Im Abi rechnest du die Wahrscheinlichkeiten fast immer mit dem **Taschenrechner** (binompdf / binomcdf oder ähnlich). Wichtig ist, dass du die Frage richtig übersetzt: „höchstens“, „mindestens“, „mehr als“, „zwischen“.

> **Typischer Fehler:** $P(X \ge 10)$ als $1 - P(X \le 10)$ rechnen. Richtig ist $1 - P(X \le 9)$ – die 10 gehört ja dazu.

## Definitionen und Formeln {#formeln .formeln}

**Bernoulli-Formel** – Wahrscheinlichkeit für genau $k$ Treffer:

$$P(X = k) = \binom{n}{k} \cdot p^k \cdot (1 - p)^{n - k}$$

- $\binom{n}{k}$: Anzahl der Pfade mit $k$ Treffern
- $p^k \cdot (1 - p)^{n - k}$: Wahrscheinlichkeit eines solchen Pfades

**Kumulierte Wahrscheinlichkeit** (Taschenrechner: binomcdf):

$$\begin{aligned} P(X \le k) = \;&P(X = 0) + P(X = 1) \\ &+ \ldots + P(X = k) \end{aligned}$$

**Übersetzen:**

| Formulierung | Rechnung |
|---|---|
| höchstens $k$ | $P(X \le k)$ |
| weniger als $k$ | $P(X \le k - 1)$ |
| mindestens $k$ | $1 - P(X \le k - 1)$ |
| mehr als $k$ | $1 - P(X \le k)$ |
| zwischen $a$ und $b$ (beide einschließlich) | $P(X \le b) - P(X \le a - 1)$ |

**Erwartungswert und Standardabweichung:**

$$\mu = n \cdot p, \qquad \sigma = \sqrt{n \cdot p \cdot (1 - p)}$$

**Mindestens ein Treffer:** $P(X \ge 1) = 1 - (1 - p)^n$

## Beispiel: Freiwürfe {#beispiel .beispiel}

**Aufgabe:** Eine Basketballspielerin trifft einen Freiwurf mit der Wahrscheinlichkeit $0{,}7$. Sie wirft 10-mal. Wie wahrscheinlich sind genau 7 Treffer?

**Bernoulli-Kette:** $n = 10$, $p = 0{,}7$. Man nimmt an, dass die Würfe unabhängig voneinander sind.

$$\begin{aligned} P(X = 7) &= \binom{10}{7} \cdot 0{,}7^7 \cdot 0{,}3^3 \\ &= 120 \cdot 0{,}0823543 \cdot 0{,}027 \\ &\approx 0{,}2668 \end{aligned}$$

Obwohl 7 der Erwartungswert ist ($10 \cdot 0{,}7$), passiert „genau 7“ nur in gut einem Viertel der Fälle.

<!-- pruefen: P7 = 0,2668 -->

## Aufgaben {#aufgaben}

### Bernoulli-Formel {#bernoulli .basis}

Ein Würfel wird 5-mal geworfen. $X$ ist die Anzahl der Sechsen.

Berechne $P(X = 2)$, $P(X = 0)$ und $P(X \ge 1)$. Runde auf vier Nachkommastellen.

#### Hinweis

$n = 5$, $p = \frac{1}{6}$. Für $P(X \ge 1)$ das Gegenereignis „keine Sechs“ nutzen.

#### Lösungsweg

$$\begin{aligned} P(X = 2) &= \binom{5}{2} \cdot \left(\tfrac{1}{6}\right)^2 \cdot \left(\tfrac{5}{6}\right)^3 \\ &= 10 \cdot \tfrac{1}{36} \cdot \tfrac{125}{216} \approx 0{,}1608 \end{aligned}$$

$$P(X = 0) = \left(\tfrac{5}{6}\right)^5 \approx 0{,}4019$$

$$P(X \ge 1) = 1 - 0{,}4019 = 0{,}5981$$

#### Ergebnis

$P(X = 2) \approx 0{,}1608$, $P(X = 0) \approx 0{,}4019$, $P(X \ge 1) \approx 0{,}5981$

<!-- pruefen: P2 = 0,1608 -->
<!-- pruefen: P0 = 0,4019 -->
<!-- pruefen: Pmind1 = 0,5981 -->

### Kumulierte Wahrscheinlichkeiten {#kumuliert .basis}

$X$ ist binomialverteilt mit $n = 20$ und $p = 0{,}4$. Berechne mit dem Taschenrechner und runde auf vier Nachkommastellen:

**a)** $P(X \le 5)$ **b)** $P(X \ge 10)$ **c)** $P(6 \le X \le 10)$

#### Hinweis

b) und c) zuerst mit der Tabelle in „$P(X \le \ldots)$“ übersetzen.

#### Lösungsweg

**a)** $P(X \le 5) \approx 0{,}1256$

**b)** $P(X \ge 10) = 1 - P(X \le 9) \approx 1 - 0{,}7553 = 0{,}2447$

**c)**

$$\begin{aligned} &P(6 \le X \le 10) \\ &= P(X \le 10) - P(X \le 5) \\ &\approx 0{,}8725 - 0{,}1256 \\ &= 0{,}7469 \end{aligned}$$

#### Ergebnis

**a)** $\approx 0{,}1256$ **b)** $\approx 0{,}2447$ **c)** $\approx 0{,}7469$

<!-- pruefen: a = 0,1256 -->
<!-- pruefen: b = 0,2447 -->
<!-- pruefen: c = 0,7469 -->

### Erwartungswert und Standardabweichung {#kennwerte .basis}

In einer Großstadt fahren 20 % der Jugendlichen mit dem Rad zur Schule. Es werden 50 Jugendliche zufällig befragt. $X$ ist die Anzahl der Radfahrenden.

**a)** Berechne Erwartungswert und Standardabweichung. Runde auf vier Nachkommastellen.

**b)** Bei der Befragung geben 18 Jugendliche an, mit dem Rad zu fahren. Liegt dieser Wert mehr als zwei Standardabweichungen vom Erwartungswert entfernt?

#### Hinweis

$\mu = n \cdot p$ und $\sigma = \sqrt{n \cdot p \cdot (1 - p)}$.

#### Lösungsweg

**a)** $\mu = 50 \cdot 0{,}2 = 10$

$$\sigma = \sqrt{50 \cdot 0{,}2 \cdot 0{,}8} = \sqrt{8} \approx 2{,}8284$$

**b)** Zwei Standardabweichungen: $10 + 2 \cdot 2{,}8284 \approx 15{,}66$. Der Wert 18 liegt darüber – also mehr als $2\sigma$ vom Erwartungswert entfernt. Das ist ungewöhnlich und könnte ein Hinweis sein, dass der Anteil in dieser Gruppe größer als 20 % ist.

#### Ergebnis

**a)** $\mu = 10$, $\sigma = \sqrt{8} \approx 2{,}8284$ **b)** ja, denn $18 > 15{,}66$

<!-- pruefen: mu = 10 -->
<!-- pruefen: sigma = 2,8284 -->
<!-- pruefen: ausserhalb = ja -->

### Wie oft würfeln? {#mindestens .mittel}

Wie oft muss man einen Würfel mindestens werfen, damit man mit einer Wahrscheinlichkeit von mindestens 95 % mindestens eine Sechs erhält?

#### Hinweis

$P(X \ge 1) = 1 - \left(\frac{5}{6}\right)^n \ge 0{,}95$. Nach $n$ auflösen mit dem Logarithmus. Achtung: Teilen durch $\ln\left(\frac{5}{6}\right) < 0$ dreht das Ungleichheitszeichen um.

#### Lösungsweg

$$\begin{aligned} 1 - \left(\tfrac{5}{6}\right)^n &\ge 0{,}95 \\ \left(\tfrac{5}{6}\right)^n &\le 0{,}05 \\ n \cdot \ln\left(\tfrac{5}{6}\right) &\le \ln(0{,}05) \\ n &\ge \frac{\ln(0{,}05)}{\ln\left(\frac{5}{6}\right)} \approx 16{,}43 \end{aligned}$$

Also mindestens **17 Würfe**.

Probe: $1 - \left(\frac{5}{6}\right)^{16} \approx 0{,}9459$ (zu wenig), $1 - \left(\frac{5}{6}\right)^{17} \approx 0{,}9549$ ✓

#### Ergebnis

mindestens 17 Würfe

<!-- pruefen: n = 17 -->

### Qualitätskontrolle {#qualitaet .abi}

Eine Maschine produziert Schrauben, von denen erfahrungsgemäß 5 % fehlerhaft sind. Die Schrauben werden in Packungen zu 50 Stück verkauft. $X$ ist die Anzahl fehlerhafter Schrauben in einer Packung.

**a)** Begründe, dass man $X$ näherungsweise als binomialverteilt ansehen kann.

**b)** Berechne die Wahrscheinlichkeit, dass eine Packung

- genau 2 fehlerhafte Schrauben,
- höchstens 3 fehlerhafte Schrauben,
- mehr als 5 fehlerhafte Schrauben

enthält. Runde auf vier Nachkommastellen.

**c)** Ein Kunde kauft 10 Packungen. Berechne die Wahrscheinlichkeit, dass mindestens eine davon ganz ohne fehlerhafte Schraube ist.

#### Hinweis

c) Zuerst $P(X = 0)$ für eine Packung berechnen. Dann ist die Anzahl einwandfreier Packungen unter 10 Packungen wieder binomialverteilt.

#### Lösungsweg

**a)** Jede Schraube ist fehlerhaft oder nicht (zwei Ausgänge). Bei einer großen Produktion ändert sich die Fehlerquote von Schraube zu Schraube praktisch nicht, und die Schrauben sind voneinander unabhängig. Also: Bernoulli-Kette mit $n = 50$, $p = 0{,}05$.

**b)**

$$\begin{aligned} P(X = 2) &= \binom{50}{2} \cdot 0{,}05^2 \cdot 0{,}95^{48} \\ &\approx 0{,}2611 \end{aligned}$$

$P(X \le 3) \approx 0{,}7604$

$P(X > 5) = 1 - P(X \le 5) \approx 0{,}0378$

**c)** Eine Packung ohne Fehler: $P(X = 0) = 0{,}95^{50} \approx 0{,}0769$.

Für 10 Packungen:

$$\begin{aligned} &P(\text{mind. eine fehlerfrei}) \\ &= 1 - \left(1 - 0{,}95^{50}\right)^{10} \approx 0{,}5510 \end{aligned}$$

Mit dem ungerundeten Wert weiterrechnen! Mit $0{,}0769$ käme $0{,}5508$ heraus.

#### Ergebnis

**b)** $\approx 0{,}2611$; $\approx 0{,}7604$; $\approx 0{,}0378$
**c)** $\approx 0{,}5510$

<!-- pruefen: genau2 = 0,2611 -->
<!-- pruefen: hoechstens3 = 0,7604 -->
<!-- pruefen: mehr5 = 0,0378 -->
<!-- pruefen: c = 0,5510 -->

### Trefferwahrscheinlichkeit gesucht {#p-gesucht .abi}

Ein Glücksrad hat einen roten Bereich. Dreht man es dreimal, erhält man mit der Wahrscheinlichkeit $0{,}784$ mindestens einmal Rot.

**a)** Bestimme die Wahrscheinlichkeit $p$, mit der bei einer Drehung Rot erscheint.

**b)** Das Rad wird 10-mal gedreht. Berechne die Wahrscheinlichkeit für genau 4-mal Rot und für höchstens 2-mal Rot. Runde auf vier Nachkommastellen.

#### Hinweis

a) Gegenereignis: dreimal nicht Rot. $(1 - p)^3 = 1 - 0{,}784$.

#### Lösungsweg

**a)**

$$\begin{aligned} 1 - (1 - p)^3 &= 0{,}784 \\ (1 - p)^3 &= 0{,}216 \\ 1 - p &= 0{,}6 \\ p &= 0{,}4 \end{aligned}$$

**b)**

$$P(X = 4) = \binom{10}{4} \cdot 0{,}4^4 \cdot 0{,}6^6 \approx 0{,}2508$$

$P(X \le 2) \approx 0{,}1673$

#### Ergebnis

**a)** $p = 0{,}4$ **b)** $P(X = 4) \approx 0{,}2508$, $P(X \le 2) \approx 0{,}1673$

<!-- pruefen: p = 0,4 -->
<!-- pruefen: P4 = 0,2508 -->
<!-- pruefen: hoechstens2 = 0,1673 -->
