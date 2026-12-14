---
titel: Kombinatorik
untertitel: Zählprinzip, Fakultät, Binomialkoeffizient und Ziehen ohne Zurücklegen
stichworte: Kombinatorik, Zählprinzip, Produktregel, Fakultät, Anordnungen, Permutation, Variation, Kombination, Binomialkoeffizient, n über k, Ziehen mit Zurücklegen, Ziehen ohne Zurücklegen, Urne, Lotto, Lose, hypergeometrisch, Geburtstagsproblem, mindestens einer, Q3.1
---

## Worum geht's {#worum}

Für Laplace-Wahrscheinlichkeiten musst du **zählen**: Wie viele Ergebnisse gibt es insgesamt, wie viele davon sind günstig?

$$P(E) = \frac{\text{Anzahl günstiger Ergebnisse}}{\text{Anzahl aller Ergebnisse}}$$

Bei großen Zahlen hilft kein Baumdiagramm mehr. Die Kombinatorik liefert Formeln für typische Situationen. Die entscheidenden Fragen sind:

- **Kommt es auf die Reihenfolge an?** (Siegertreppchen: ja. Mannschaft auswählen: nein.)
- **Darf ein Element mehrfach vorkommen?** (Ziffern einer PIN: ja. Personen in einer Reihe: nein.)

> **Typischer Fehler:** Beim Ziehen ohne Reihenfolge trotzdem $n \cdot (n-1) \cdot \ldots$ rechnen. Dann zählst du jede Auswahl mehrfach – einmal für jede mögliche Reihenfolge.

## Definitionen und Formeln {#formeln .formeln}

**Zählprinzip (Produktregel):** Besteht ein Vorgang aus $k$ Stufen mit $n_1, n_2, \ldots, n_k$ Möglichkeiten, gibt es insgesamt

$$n_1 \cdot n_2 \cdot \ldots \cdot n_k$$

Möglichkeiten.

**Fakultät:** $n! = n \cdot (n-1) \cdot \ldots \cdot 2 \cdot 1$, außerdem $0! = 1$. So viele Möglichkeiten gibt es, $n$ verschiedene Dinge anzuordnen.

**$k$ aus $n$ auswählen:**

| | mit Reihenfolge | ohne Reihenfolge |
|---|---|---|
| mit Zurücklegen | $n^k$ | – |
| ohne Zurücklegen | $\frac{n!}{(n-k)!}$ | $\binom{n}{k}$ |

**Binomialkoeffizient** („$n$ über $k$“) – Anzahl der $k$-elementigen Teilmengen einer $n$-elementigen Menge:

$$\binom{n}{k} = \frac{n!}{k! \cdot (n-k)!}$$

Taschenrechner: Taste **nCr**.

**Anordnungen mit gleichen Elementen:** $n$ Dinge, davon $k_1$ gleiche, $k_2$ gleiche, …:

$$\frac{n!}{k_1! \cdot k_2! \cdot \ldots}$$

**Ziehen ohne Zurücklegen:** Eine Urne enthält $N$ Kugeln, davon $M$ rote. Es werden $n$ Kugeln ohne Zurücklegen gezogen.

$$P(\text{genau } k \text{ rote}) = \frac{\binom{M}{k} \cdot \binom{N-M}{n-k}}{\binom{N}{n}}$$

## Beispiel: Mit oder ohne Reihenfolge? {#beispiel .beispiel}

**Aufgabe:** In einem Kurs sind 10 Personen.

a) Für einen Wettbewerb werden ein erster, zweiter und dritter Platz vergeben. Wie viele Möglichkeiten gibt es?

b) Drei Personen sollen den Kurs bei einer Konferenz vertreten. Wie viele Möglichkeiten gibt es?

**a)** Die Reihenfolge zählt (Platz 1, 2, 3 sind verschieden):

$$10 \cdot 9 \cdot 8 = 720$$

**b)** Die Reihenfolge zählt nicht – jede Dreiergruppe wurde in a) $3! = 6$-mal gezählt:

$$\binom{10}{3} = \frac{720}{6} = 120$$

<!-- pruefen: geordnet = 720 -->
<!-- pruefen: ungeordnet = 120 -->

## Aufgaben {#aufgaben}

### Zählprinzip {#zaehlprinzip .basis}

**a)** Mia hat 4 T-Shirts, 3 Hosen und 2 Paar Schuhe. Wie viele verschiedene Outfits kann sie zusammenstellen?

**b)** Wie viele vierstellige PINs (Ziffern 0 bis 9) gibt es?

**c)** Wie viele vierstellige PINs gibt es, in denen keine Ziffer doppelt vorkommt?

#### Hinweis

Für jede Stufe die Anzahl der Möglichkeiten notieren und multiplizieren. In c) bleiben für jede weitere Stelle eine Ziffer weniger übrig.

#### Lösungsweg

**a)** $4 \cdot 3 \cdot 2 = 24$

**b)** $10 \cdot 10 \cdot 10 \cdot 10 = 10^4 = 10\,000$

**c)** $10 \cdot 9 \cdot 8 \cdot 7 = 5040$

#### Ergebnis

**a)** $24$ **b)** $10\,000$ **c)** $5040$

<!-- pruefen: outfits = 24 -->
<!-- pruefen: pins_verschieden = 5040 -->

### Anordnungen {#anordnungen .basis}

**a)** Auf wie viele Arten können sich 6 Personen in eine Reihe stellen?

**b)** Bei einem Lauf mit 6 Teilnehmenden werden Gold, Silber und Bronze vergeben. Wie viele Möglichkeiten gibt es?

**c)** Wie viele verschiedene „Wörter“ (auch sinnlose) kann man aus den Buchstaben von ANANAS bilden?

#### Hinweis

c) Vertauschst du zwei gleiche Buchstaben, entsteht dasselbe Wort. Teile durch die Anzahl der Anordnungen der gleichen Buchstaben.

#### Lösungsweg

**a)** $6! = 720$

**b)** $6 \cdot 5 \cdot 4 = 120$

**c)** 6 Buchstaben, davon 3-mal A und 2-mal N:

$$\frac{6!}{3! \cdot 2!} = \frac{720}{6 \cdot 2} = 60$$

#### Ergebnis

**a)** $720$ **b)** $120$ **c)** $60$

<!-- pruefen: reihe = 720 -->
<!-- pruefen: medaillen = 120 -->
<!-- pruefen: ananas = 60 -->

### Binomialkoeffizient {#binomialkoeffizient .basis}

**a)** Berechne $\binom{8}{3}$ und $\binom{20}{2}$.

**b)** Ein Trainer wählt aus 12 Spielerinnen 5 für die Startaufstellung aus. Wie viele Möglichkeiten hat er?

**c)** Begründe ohne Rechnung, warum $\binom{12}{5} = \binom{12}{7}$ gilt.

#### Hinweis

c) Wer 5 auswählt, legt gleichzeitig fest, welche 7 nicht ausgewählt werden.

#### Lösungsweg

**a)**

$$\binom{8}{3} = \frac{8 \cdot 7 \cdot 6}{3 \cdot 2 \cdot 1} = 56$$

$$\binom{20}{2} = \frac{20 \cdot 19}{2} = 190$$

**b)**

$$\binom{12}{5} = \frac{12 \cdot 11 \cdot 10 \cdot 9 \cdot 8}{5!} = 792$$

**c)** Jede Auswahl von 5 Spielerinnen für das Feld entspricht genau einer Auswahl von 7 für die Bank. Es gibt also gleich viele.

#### Ergebnis

**a)** $56$ und $190$ **b)** $792$ **c)** Jede 5er-Auswahl legt genau eine 7er-Restgruppe fest.

<!-- pruefen: b83 = 56 -->
<!-- pruefen: b202 = 190 -->
<!-- pruefen: aufstellung = 792 -->

### Ziehen ohne Zurücklegen {#urne .mittel}

In einer Urne liegen 5 rote und 7 blaue Kugeln. Es werden 4 Kugeln ohne Zurücklegen gezogen.

Berechne die Wahrscheinlichkeit, dass

**a)** genau 2 rote Kugeln,

**b)** keine rote Kugel,

**c)** mindestens eine rote Kugel

dabei ist. Gib die Ergebnisse als Bruch und auf vier Nachkommastellen gerundet an.

#### Hinweis

Alle Möglichkeiten: $\binom{12}{4}$. Für a) 2 der 5 roten **und** 2 der 7 blauen auswählen. c) über das Gegenereignis.

#### Lösungsweg

Alle Möglichkeiten: $\binom{12}{4} = 495$.

**a)**

$$P = \frac{\binom{5}{2} \cdot \binom{7}{2}}{495} = \frac{10 \cdot 21}{495} = \frac{14}{33} \approx 0{,}4242$$

**b)**

$$P = \frac{\binom{7}{4}}{495} = \frac{35}{495} = \frac{7}{99} \approx 0{,}0707$$

**c)**

$$P = 1 - \frac{7}{99} = \frac{92}{99} \approx 0{,}9293$$

#### Ergebnis

**a)** $\frac{14}{33} \approx 0{,}4242$ **b)** $\frac{7}{99} \approx 0{,}0707$ **c)** $\frac{92}{99} \approx 0{,}9293$

<!-- pruefen: genau2 = 14/33 -->
<!-- pruefen: keine = 7/99 -->
<!-- pruefen: mind1 = 92/99 -->

### Losbude {#lose .mittel}

In einer Losbude liegen noch 20 Lose, davon sind 4 Gewinne. Du kaufst Lose, ohne sie zurückzulegen.

**a)** Du kaufst 3 Lose. Berechne die Wahrscheinlichkeit für genau einen Gewinn und für mindestens einen Gewinn.

**b)** Wie viele Lose musst du mindestens kaufen, damit du mit einer Wahrscheinlichkeit von mehr als 90 % mindestens einen Gewinn hast?

Runde auf vier Nachkommastellen.

#### Hinweis

b) Gegenereignis „nur Nieten“: $\frac{\binom{16}{n}}{\binom{20}{n}}$ muss kleiner als $0{,}1$ werden. Probiere $n = 7, 8, 9, \ldots$ mit dem Taschenrechner (Tabellenfunktion).

#### Lösungsweg

**a)** Alle Möglichkeiten: $\binom{20}{3} = 1140$.

$$\begin{aligned} P(\text{genau 1}) &= \frac{\binom{4}{1} \cdot \binom{16}{2}}{1140} = \frac{4 \cdot 120}{1140} \\ &= \frac{8}{19} \approx 0{,}4211 \end{aligned}$$

$$\begin{aligned} P(\text{mind. 1}) &= 1 - \frac{\binom{16}{3}}{1140} = 1 - \frac{560}{1140} \\ &= \frac{29}{57} \approx 0{,}5088 \end{aligned}$$

**b)** Wahrscheinlichkeit für „nur Nieten“ bei $n$ Losen:

| $n$ | $P(\text{nur Nieten})$ |
|---|---|
| 7 | $\approx 0{,}1476$ |
| 8 | $\approx 0{,}1022$ |
| 9 | $\approx 0{,}0681$ |

Erst bei $n = 9$ liegt sie unter $0{,}1$. Man braucht also mindestens **9 Lose**.

#### Ergebnis

**a)** genau einer: $\frac{8}{19} \approx 0{,}4211$, mindestens einer: $\frac{29}{57} \approx 0{,}5088$
**b)** mindestens 9 Lose

<!-- pruefen: genau1 = 8/19 -->
<!-- pruefen: mind1 = 29/57 -->
<!-- pruefen: n_min = 9 -->

### Gleicher Geburtstag {#geburtstag .abi}

In einem Kurs sind 25 Personen. Vereinfacht wird angenommen, dass jedes Jahr 365 Tage hat und jeder Tag als Geburtstag gleich wahrscheinlich ist.

**a)** Berechne die Wahrscheinlichkeit, dass alle 25 Personen an verschiedenen Tagen Geburtstag haben.

**b)** Berechne die Wahrscheinlichkeit, dass mindestens zwei Personen am selben Tag Geburtstag haben.

**c)** Ab wie vielen Personen ist die Wahrscheinlichkeit in b) größer als 50 %?

Runde auf vier Nachkommastellen.

#### Hinweis

a) Geordnet ohne Wiederholung: Die erste Person hat 365 mögliche Tage, die zweite noch 364 „freie“ Tage, … Alle Möglichkeiten: $365^{25}$.

#### Lösungsweg

**a)**

$$\begin{aligned} &P(\text{alle verschieden}) \\ &= \frac{365 \cdot 364 \cdot \ldots \cdot 341}{365^{25}} \\ &\approx 0{,}4313 \end{aligned}$$

(Im Zähler stehen 25 Faktoren, der letzte ist $365 - 24 = 341$.)

**b)** Gegenereignis:

$$P = 1 - 0{,}4313 \approx 0{,}5687$$

**c)** Mit dem Taschenrechner für verschiedene Personenzahlen:

| Personen | $P(\text{mind. zwei gleich})$ |
|---|---|
| 22 | $\approx 0{,}4757$ |
| 23 | $\approx 0{,}5073$ |

Schon ab **23 Personen** ist es wahrscheinlicher als nicht, dass zwei am selben Tag Geburtstag haben – viel weniger, als die meisten schätzen.

#### Ergebnis

**a)** $\approx 0{,}4313$ **b)** $\approx 0{,}5687$ **c)** ab 23 Personen

<!-- pruefen: verschieden = 0,4313 -->
<!-- pruefen: gleich = 0,5687 -->
<!-- pruefen: n_min = 23 -->
