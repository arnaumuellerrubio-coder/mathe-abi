---
titel: Hypothesentests
untertitel: Nullhypothese, Ablehnungsbereich, Signifikanzniveau, Fehler 1. und 2. Art
stichworte: Hypothesentest, Signifikanztest, Nullhypothese, Gegenhypothese, Alternative, H0, H1, Ablehnungsbereich, Annahmebereich, kritischer Wert, Signifikanzniveau, Irrtumswahrscheinlichkeit, einseitiger Test, linksseitig, rechtsseitig, zweiseitiger Test, Fehler 1. Art, Fehler 2. Art, alpha, beta, Entscheidungsregel, Leistungskurs, LK, Q3.2
---

## Worum geht's {#worum}

Jemand behauptet etwas über eine Wahrscheinlichkeit – „Höchstens 10 % unserer Teile sind defekt“ oder „Die Münze ist fair“. Mit einem **Hypothesentest** entscheidest du anhand einer Stichprobe, ob du diese Behauptung **ablehnst**.

Der Ablauf ist immer gleich:

1. **Nullhypothese** $H_0$ festlegen – das ist die Annahme, die man ablehnen möchte oder an der man zweifelt.
2. Vor der Stichprobe eine **Entscheidungsregel** festlegen: Bei welchen Ergebnissen wird $H_0$ abgelehnt? Diese Ergebnisse bilden den **Ablehnungsbereich**.
3. Der Ablehnungsbereich wird so gewählt, dass er – falls $H_0$ stimmt – nur mit kleiner Wahrscheinlichkeit erreicht wird (höchstens $\alpha$, das **Signifikanzniveau**, meist 5 %).
4. Stichprobe ziehen und entscheiden.

Ein Test liefert **keinen Beweis**. Man kann sich auf zwei Arten irren – das sind die Fehler 1. und 2. Art.

> **Typischer Fehler:** Beim rechtsseitigen Test $P(X \ge k)$ als $1 - P(X \le k)$ rechnen. Richtig ist $P(X \ge k) = 1 - P(X \le k - 1)$.

## Definitionen und Formeln {#formeln .formeln}

$X$ ist die Anzahl der Treffer in der Stichprobe, binomialverteilt mit $n$ und $p$.

**Welche Testart?** Sie richtet sich nach der Gegenhypothese $H_1$ – also danach, welche Ergebnisse **gegen** $H_0$ sprechen:

- **rechtsseitig:** $H_0\colon p \le p_0$ gegen $H_1\colon p > p_0$. Ablehnungsbereich $\{k, \ldots, n\}$.
- **linksseitig:** $H_0\colon p \ge p_0$ gegen $H_1\colon p < p_0$. Ablehnungsbereich $\{0, \ldots, k\}$.
- **zweiseitig:** $H_0\colon p = p_0$ gegen $H_1\colon p \neq p_0$. Ablehnungsbereich an beiden Rändern.

**Ablehnungsbereich bestimmen** (gerechnet wird immer mit $p = p_0$):

- rechtsseitig: **kleinstes** $k$ mit $P(X \ge k) \le \alpha$
- linksseitig: **größtes** $k$ mit $P(X \le k) \le \alpha$
- zweiseitig: an jedem Rand höchstens $\frac{\alpha}{2}$

Mit dem Taschenrechner: Tabelle der kumulierten Wahrscheinlichkeiten anzeigen lassen und die Grenze suchen.

**Die beiden Fehler:**

| | $H_0$ ist wahr | $H_0$ ist falsch |
|---|---|---|
| $H_0$ wird abgelehnt | **Fehler 1. Art** | richtig |
| $H_0$ wird nicht abgelehnt | richtig | **Fehler 2. Art** |

- Fehler 1. Art: Wahrscheinlichkeit höchstens $\alpha$. Genau: $P(X \text{ im Ablehnungsbereich})$ mit $p = p_0$.
- Fehler 2. Art: Wahrscheinlichkeit $\beta$, berechnet mit einem **anderen**, tatsächlich angenommenen $p$: $P(X \text{ im Annahmebereich})$.

Wird $\alpha$ kleiner, wird $\beta$ größer – man kann nicht beide Fehler gleichzeitig klein machen, außer man vergrößert $n$.

## Beispiel: Rechtsseitiger Test {#beispiel .beispiel}

**Aufgabe:** Ein Lieferant behauptet, höchstens 10 % seiner Bauteile seien defekt. Ein Kunde zweifelt und prüft 100 Teile. Bestimme eine Entscheidungsregel auf dem Signifikanzniveau 5 %.

**Hypothesen:** $H_0\colon p \le 0{,}1$ gegen $H_1\colon p > 0{,}1$. Viele defekte Teile sprechen gegen $H_0$: **rechtsseitiger Test**.

**Ablehnungsbereich:** $X$ ist binomialverteilt mit $n = 100$ und $p = 0{,}1$. Gesucht ist das kleinste $k$ mit $P(X \ge k) \le 0{,}05$.

| $k$ | $P(X \ge k) = 1 - P(X \le k - 1)$ |
|---|---|
| 15 | $\approx 0{,}0726$ |
| 16 | $\approx 0{,}0399$ |

**Entscheidungsregel:** Sind unter den 100 Teilen **mindestens 16** defekt, wird die Behauptung des Lieferanten abgelehnt.

Die Wahrscheinlichkeit für einen Fehler 1. Art beträgt dann etwa $3{,}99\,\%$.

<!-- pruefen: k = 16 -->
<!-- pruefen: alpha_echt = 0,0399 -->

## Aufgaben {#aufgaben}

### Hypothesen aufstellen {#hypothesen .basis}

Gib jeweils Nullhypothese, Gegenhypothese und die Art des Tests an.

**a)** Eine Partei hatte bei der letzten Wahl 30 % der Stimmen. Die Parteispitze befürchtet, dass der Anteil gesunken ist.

**b)** Ein Spieler vermutet, dass ein Würfel die Sechs zu oft zeigt.

**c)** Eine Firma will prüfen, ob eine Münze, die sie für ein Gewinnspiel benutzt, fair ist.

#### Hinweis

$H_1$ ist die Vermutung, die man „nachweisen“ möchte. $H_0$ ist das Gegenteil davon – mit dem Gleichheitszeichen.

#### Lösungsweg

**a)** $H_0\colon p \ge 0{,}3$, $H_1\colon p < 0{,}3$. Wenige Stimmen sprechen gegen $H_0$: **linksseitig**.

**b)** $H_0\colon p \le \frac{1}{6}$, $H_1\colon p > \frac{1}{6}$: **rechtsseitig**.

**c)** $H_0\colon p = 0{,}5$, $H_1\colon p \neq 0{,}5$. Zu viele **und** zu wenige Wappen sprechen dagegen: **zweiseitig**.

#### Ergebnis

**a)** linksseitig, $H_0\colon p \ge 0{,}3$ **b)** rechtsseitig, $H_0\colon p \le \frac{1}{6}$ **c)** zweiseitig, $H_0\colon p = 0{,}5$

<!-- pruefen: p0_a = 0,3 -->
<!-- pruefen: p0_b = 1/6 -->
<!-- pruefen: p0_c = 0,5 -->

### Linksseitiger Test {#linksseitig .basis}

Ein Fahrradhändler sagt: „Mindestens 60 % unserer Kundschaft sind zufrieden.“ Eine Verbraucherzentrale befragt 50 Kundinnen und Kunden und testet auf dem Signifikanzniveau 5 %.

**a)** Stelle die Hypothesen auf und bestimme den Ablehnungsbereich.

**b)** In der Befragung sind 24 Personen zufrieden. Wie wird entschieden?

#### Hinweis

Gesucht ist das **größte** $k$ mit $P(X \le k) \le 0{,}05$ bei $n = 50$, $p = 0{,}6$.

#### Lösungsweg

**a)** $H_0\colon p \ge 0{,}6$, $H_1\colon p < 0{,}6$ – linksseitig.

| $k$ | $P(X \le k)$ |
|---|---|
| 23 | $\approx 0{,}0314$ |
| 24 | $\approx 0{,}0573$ |

Ablehnungsbereich: $\{0, 1, \ldots, 23\}$.

**b)** 24 liegt **nicht** im Ablehnungsbereich. Die Aussage des Händlers kann nicht abgelehnt werden. (Das heißt nicht, dass sie bewiesen ist!)

#### Ergebnis

**a)** Ablehnungsbereich $\{0, \ldots, 23\}$ **b)** $H_0$ wird nicht abgelehnt.

<!-- pruefen: k = 23 -->
<!-- pruefen: abgelehnt = nein -->

### Rechtsseitiger Test und Fehler 2. Art {#rechtsseitig .mittel}

Bei einem Online-Quiz rät man laut Anbieter bei jeder Frage mit der Wahrscheinlichkeit $0{,}25$ richtig (vier Antworten). Lena glaubt, dass sie mehr weiß als nur zu raten. Sie beantwortet 80 Fragen. Getestet wird $H_0\colon p \le 0{,}25$ auf dem Niveau 5 %.

**a)** Bestimme die Entscheidungsregel.

**b)** Berechne die Wahrscheinlichkeit für einen Fehler 2. Art, wenn Lena in Wahrheit mit $p = 0{,}35$ richtig antwortet. Runde auf vier Nachkommastellen.

**c)** Beschreibe den Fehler 2. Art in Worten.

#### Hinweis

b) Fehler 2. Art: $H_0$ wird **nicht** abgelehnt, also $X$ im Annahmebereich – aber gerechnet mit $p = 0{,}35$.

#### Lösungsweg

**a)** Kleinstes $k$ mit $P(X \ge k) \le 0{,}05$ bei $n = 80$, $p = 0{,}25$:

| $k$ | $P(X \ge k)$ |
|---|---|
| 26 | $\approx 0{,}0805$ |
| 27 | $\approx 0{,}0499$ |

Bei **mindestens 27** richtigen Antworten wird $H_0$ abgelehnt – dann glaubt man Lena, dass sie nicht nur rät.

**b)** Annahmebereich $\{0, \ldots, 26\}$, mit $p = 0{,}35$:

$$\beta = P(X \le 26) \approx 0{,}3666$$

**c)** Lena weiß tatsächlich mehr ($p = 0{,}35$), erreicht aber weniger als 27 richtige Antworten – und der Test hält sie fälschlich für eine Raterin. Das passiert in etwa 37 % der Fälle.

#### Ergebnis

**a)** ablehnen bei mindestens 27 richtigen Antworten **b)** $\beta \approx 0{,}3666$

<!-- pruefen: k = 27 -->
<!-- pruefen: beta = 0,3666 -->

### Zweiseitiger Test {#zweiseitig .mittel}

Eine Münze soll auf Fairness getestet werden. Sie wird 200-mal geworfen. Signifikanzniveau: 5 %.

**a)** Bestimme den Ablehnungsbereich.

**b)** Berechne die tatsächliche Wahrscheinlichkeit für einen Fehler 1. Art. Runde auf vier Nachkommastellen.

#### Hinweis

Zweiseitig: An jedem Rand höchstens $2{,}5\,\%$. Wegen der Symmetrie bei $p = 0{,}5$ liegen die Grenzen gleich weit von 100 entfernt.

#### Lösungsweg

**a)** Linker Rand: größtes $k$ mit $P(X \le k) \le 0{,}025$.

| $k$ | $P(X \le k)$ |
|---|---|
| 85 | $\approx 0{,}0200$ |
| 86 | $\approx 0{,}0280$ |

Linke Grenze 85. Wegen der Symmetrie ist die rechte Grenze $200 - 85 = 115$.

Ablehnungsbereich: $\{0, \ldots, 85\} \cup \{115, \ldots, 200\}$.

**b)**

$$\begin{aligned} \alpha_{\text{echt}} &= P(X \le 85) + P(X \ge 115) \\ &\approx 0{,}0400 \end{aligned}$$

#### Ergebnis

**a)** $\{0, \ldots, 85\} \cup \{115, \ldots, 200\}$ **b)** $\approx 0{,}0400$

<!-- pruefen: links = 85 -->
<!-- pruefen: rechts = 115 -->
<!-- pruefen: alpha_echt = 0,0400 -->

### Neues Medikament {#medikament .abi}

Ein bewährtes Medikament heilt eine Krankheit in 60 % der Fälle. Ein Hersteller behauptet, sein neues Medikament wirke besser. In einer Studie wird es an 100 Personen getestet.

**a)** Begründe, warum man als Nullhypothese $H_0\colon p \le 0{,}6$ wählt und nicht $p > 0{,}6$.

**b)** Bestimme die Entscheidungsregel auf dem Signifikanzniveau 1 %.

**c)** Das neue Medikament heilt in Wahrheit 75 % der Fälle. Berechne die Wahrscheinlichkeit, dass der Test das nicht erkennt. Runde auf vier Nachkommastellen.

**d)** Wie ändern sich Entscheidungsregel und die Wahrscheinlichkeit aus c), wenn man stattdessen auf dem Niveau 5 % testet? Was ist besser?

#### Hinweis

a) Der Fehler 1. Art ist der, den man kontrolliert (höchstens $\alpha$). Welcher Irrtum wäre für die Patienten schlimmer?

#### Lösungsweg

**a)** Wird $H_0$ abgelehnt, glaubt man dem Hersteller. Der schlimmere Irrtum wäre, ein **nicht besseres** Medikament für besser zu halten. Genau dieser Fehler soll höchstens mit 1 % Wahrscheinlichkeit passieren – deshalb gehört „nicht besser“ in $H_0$.

**b)** Kleinstes $k$ mit $P(X \ge k) \le 0{,}01$ bei $n = 100$, $p = 0{,}6$: $k = 72$, denn $P(X \ge 72) \approx 0{,}0084$ und $P(X \ge 71) > 0{,}01$.

Bei mindestens 72 Heilungen wird das neue Medikament als besser angesehen.

**c)** Fehler 2. Art mit $p = 0{,}75$:

$$\beta = P(X \le 71) \approx 0{,}2075$$

**d)** Bei 5 %: kleinstes $k$ ist $69$ (mit $P(X \ge 69) \approx 0{,}0398$). Dann ist

$$\beta = P(X \le 68) \approx 0{,}0693$$

Ein größeres $\alpha$ verkleinert $\beta$ – aber auf Kosten eines höheren Risikos, ein unwirksames Medikament zuzulassen. Was „besser“ ist, hängt davon ab, welcher Fehler schwerer wiegt. Bei Medikamenten wählt man meist das kleinere $\alpha$.

#### Ergebnis

**b)** ablehnen ab 72 Heilungen **c)** $\beta \approx 0{,}2075$ **d)** ab 69 Heilungen, $\beta \approx 0{,}0693$

<!-- pruefen: k_1 = 72 -->
<!-- pruefen: beta_1 = 0,2075 -->
<!-- pruefen: k_5 = 69 -->
<!-- pruefen: beta_5 = 0,0693 -->
