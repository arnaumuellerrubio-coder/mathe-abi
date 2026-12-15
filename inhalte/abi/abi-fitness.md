---
titel: Mitglieder eines Fitnessstudios
untertitel: Baumdiagramm, Bayes, Mindestanzahl, Erwartungswert und ein rechtsseitiger Hypothesentest
sachgebiet: stochastik
teil: B
hilfsmittel: WTR
be: 30
zeit: ca. 60 min
themen: bedingte-wahrscheinlichkeit, zufallsgroessen, binomialverteilung, hypothesentests
vorlage: 2024MerhoehtBStochastikWTR1
stichworte: Abi, Abituraufgabe, Baumdiagramm, bedingte Wahrscheinlichkeit, Bayes, mindestens, Binomialverteilung, Erwartungswert, Hypothesentest, Fehler 2. Art
---

## Material {#material}

Ein Fitnessstudio bietet zwei Tarife an: **Basis** (30 € im Monat) und **Premium** (45 € im Monat, mit Kursen und Sauna).

$60\,\%$ der Mitglieder sind höchstens 30 Jahre alt. Von diesen haben $75\,\%$ den Premium-Tarif. Von den Mitgliedern über 30 Jahre haben $40\,\%$ den Premium-Tarif.

## Aufgaben

### 1a) Baumdiagramm · 3 BE {#1a .abi}

Stelle den Sachverhalt in einem beschrifteten Baumdiagramm dar und berechne die Wahrscheinlichkeit, dass ein zufällig ausgewähltes Mitglied Premium hat.

#### Hinweis

Erste Stufe: Alter ($J$: höchstens 30, $\overline J$: über 30). Zweite Stufe: Tarif ($P$: Premium).

#### Lösungsweg

```baum
$J$: 0,6
  $P$: 0,75
  $\overline{P}$: 0,25
$\overline{J}$: 0,4
  $P$: 0,4
  $\overline{P}$: 0,6
```

$$\begin{aligned}
P(P) &= 0{,}6 \cdot 0{,}75 + 0{,}4 \cdot 0{,}4 \\
&= 0{,}45 + 0{,}16 = 0{,}61
\end{aligned}$$

#### Ergebnis

$P(P) = 0{,}61$: $61\,\%$ der Mitglieder haben Premium.

<!-- pruefen: P(P) = 0,61 -->

### 1b) Rückwärts gefragt · 3 BE {#1b .abi}

Ein zufällig ausgewähltes Mitglied hat Premium. Bestimme die Wahrscheinlichkeit, dass es höchstens 30 Jahre alt ist.

#### Hinweis

Gesucht ist $P_P(J) = \dfrac{P(J \cap P)}{P(P)}$.

#### Lösungsweg

$$P_P(J) = \frac{0{,}45}{0{,}61} = \frac{45}{61} \approx 0{,}7377$$

#### Ergebnis

$P_P(J) = \tfrac{45}{61} \approx 73{,}8\,\%$.

<!-- pruefen: P_P(J) = 45/61 -->

### 1c) Einnahmen pro Mitglied · 4 BE {#1c .abi}

Die Zufallsgröße $X$ beschreibt den Monatsbeitrag eines zufällig ausgewählten Mitglieds. Berechne $E(X)$ und deute den Wert.

#### Hinweis

$X$ nimmt die Werte $30$ und $45$ an.

#### Lösungsweg

$$\begin{aligned}
E(X) &= 30 \cdot 0{,}39 + 45 \cdot 0{,}61 \\
&= 11{,}70 + 27{,}45 = 39{,}15
\end{aligned}$$

#### Ergebnis

$E(X) = 39{,}15$ €. Im Mittel nimmt das Studio pro Mitglied und Monat $39{,}15$ € ein.

<!-- pruefen: E(X) = 39,15 -->

### 1d) Mindestanzahl · 5 BE {#1d .abi}

Bestimme, wie viele Mitglieder man mindestens zufällig auswählen muss, damit mit einer Wahrscheinlichkeit von mindestens $99\,\%$ mehr als vier von ihnen über 30 Jahre alt sind.

#### Hinweis

$Y$: Anzahl der über 30-Jährigen, $Y \sim B(n;\,0{,}4)$. Gesucht ist das kleinste $n$ mit $P(Y \ge 5) = 1 - P(Y \le 4) \ge 0{,}99$. Mit dem WTR für einige $n$ ausprobieren.

#### Lösungsweg

| $n$ | $P(Y \ge 5)$ |
|---|---|
| 24 | $\approx 0{,}9866$ |
| 25 | $\approx 0{,}9905$ |

Die Wahrscheinlichkeit wächst mit $n$, also ist $n = 25$ das kleinste passende $n$.

#### Ergebnis

Man muss mindestens $25$ Mitglieder auswählen.

<!-- pruefen: n = 25 -->

### 2a) Hypothesen aufstellen · 4 BE {#2a .abi}

Bisher sind $70\,\%$ der Mitglieder zufrieden. Mit einem neuen Kursprogramm soll dieser Anteil steigen. Die Studioleitung will das neue Programm nur dann dauerhaft einführen, wenn eine Befragung von $200$ zufällig ausgewählten Mitgliedern dafür spricht. Der Fehler, das Programm einzuführen, obwohl es nichts bringt, soll höchstens $5\,\%$ betragen.

Gib die Nullhypothese an und begründe die Wahl.

#### Hinweis

Der Fehler, der klein gehalten werden soll, ist der Fehler 1. Art: $H_0$ ablehnen, obwohl sie stimmt.

#### Lösungsweg

$H_0\colon p \le 0{,}7$ (das Programm bringt nichts), $H_1\colon p > 0{,}7$.

Wird $H_0$ fälschlich abgelehnt, wird das Programm eingeführt, obwohl es nichts bringt. Genau dieser Fehler soll höchstens $5\,\%$ betragen – das ist das Signifikanzniveau.

#### Ergebnis

$H_0\colon p \le 0{,}7$ gegen $H_1\colon p > 0{,}7$, rechtsseitiger Test mit $\alpha = 5\,\%$.

<!-- pruefen: p_0 = 0,7 -->

### 2b) Entscheidungsregel · 6 BE {#2b .abi}

Ermittle die Entscheidungsregel des Tests.

#### Hinweis

$Z \sim B(200;\,0{,}7)$. Gesucht ist das kleinste $k$ mit $P(Z \ge k) \le 0{,}05$.

#### Lösungsweg

$\mu = 140$. Mit dem WTR:

| $k$ | $P(Z \ge k)$ |
|---|---|
| 151 | $\approx 0{,}0506$ |
| 152 | $\approx 0{,}0359$ |

Bei $k = 151$ ist die Grenze knapp überschritten, also $k = 152$.

#### Ergebnis

Sind mindestens $152$ der $200$ Befragten zufrieden, wird $H_0$ abgelehnt und das Programm eingeführt. Die Irrtumswahrscheinlichkeit beträgt dann etwa $3{,}6\,\%$.

<!-- pruefen: k = 152 -->
<!-- pruefen: alpha_echt = 0,036 -->

### 2c) Fehler 2. Art · 5 BE {#2c .abi}

Tatsächlich sind mit dem neuen Programm $80\,\%$ zufrieden. Berechne die Wahrscheinlichkeit, dass der Test das nicht erkennt, und beschreibe die Folge.

#### Hinweis

Fehler 2. Art: $H_0$ wird beibehalten, obwohl $p = 0{,}8$. Berechne $P(Z \le 151)$ mit $Z \sim B(200;\,0{,}8)$.

#### Lösungsweg

$$P(Z \le 151) \approx 0{,}0690$$

Mit knapp $7\,\%$ Wahrscheinlichkeit sind weniger als $152$ Befragte zufrieden, obwohl das Programm wirkt.

#### Ergebnis

$\beta \approx 0{,}069$. In diesem Fall würde das wirksame Programm nicht eingeführt.

<!-- pruefen: beta = 0,069 -->
