---
titel: Teil A Stochastik – ohne Hilfsmittel
untertitel: Vier kurze Aufgaben zu Urnen, Erwartungswert, Binomialverteilung und Unabhängigkeit
sachgebiet: stochastik
teil: A
be: 20
zeit: ca. 35 min
themen: kombinatorik, zufallsgroessen, binomialverteilung, bedingte-wahrscheinlichkeit
stichworte: Abi, Teil A, hilfsmittelfrei, Urne, ohne Zurücklegen, Glücksrad, faires Spiel, Bernoulli, Unabhängigkeit
---

## So gehst du vor {#vorgehen}

Ohne Taschenrechner: Rechne mit Brüchen, nicht mit Dezimalzahlen. Ein kleines Baumdiagramm auf dem Schmierzettel hilft fast immer.

## Aufgaben

### 1) Urne · 5 BE {#urne .abi}

In einer Urne liegen $3$ rote und $2$ blaue Kugeln. Es werden zwei Kugeln ohne Zurücklegen gezogen.

Berechne die Wahrscheinlichkeit, dass **a)** beide rot sind, **b)** die Kugeln verschiedene Farben haben.

#### Hinweis

b) Zwei Pfade: rot–blau und blau–rot.

#### Lösungsweg

**a)** $\tfrac35 \cdot \tfrac24 = \tfrac{6}{20} = \tfrac{3}{10}$

**b)** $\tfrac35 \cdot \tfrac24 + \tfrac25 \cdot \tfrac34 = \tfrac{6}{20} + \tfrac{6}{20} = \tfrac35$

#### Ergebnis

a) $\tfrac{3}{10}$ b) $\tfrac35$

<!-- pruefen: P(rr) = 3/10 -->
<!-- pruefen: P(verschieden) = 3/5 -->

### 2) Glücksrad · 5 BE {#gluecksrad .abi}

Ein Glücksrad zeigt mit Wahrscheinlichkeit $0{,}5$ „nichts“, mit $0{,}4$ „2 €“ und mit $0{,}1$ „10 €“. Ein Spiel kostet $2$ € Einsatz.

Berechne den Erwartungswert der Auszahlung und entscheide, ob das Spiel fair ist.

#### Hinweis

Fair heißt: erwartete Auszahlung = Einsatz.

#### Lösungsweg

$$\begin{aligned}
E &= 0 \cdot 0{,}5 + 2 \cdot 0{,}4 + 10 \cdot 0{,}1 \\
&= 0{,}8 + 1 = 1{,}8
\end{aligned}$$

Erwarteter Gewinn: $1{,}8 - 2 = -0{,}2$ € pro Spiel.

#### Ergebnis

Die erwartete Auszahlung ist $1{,}80$ €, also weniger als der Einsatz. Das Spiel ist nicht fair, man verliert im Mittel $0{,}20$ € pro Spiel.

<!-- pruefen: E = 1,8 -->
<!-- pruefen: fair = nein -->

### 3) Viermal Münzwurf · 5 BE {#bernoulli .abi}

Eine faire Münze wird viermal geworfen. Berechne die Wahrscheinlichkeit für **a)** genau zweimal Kopf, **b)** mindestens einmal Kopf.

#### Hinweis

a) Bernoulli-Formel mit $\binom42 = 6$. b) Gegenereignis „keinmal Kopf“.

#### Lösungsweg

**a)** $\binom42 \cdot \left(\tfrac12\right)^4 = \tfrac{6}{16} = \tfrac38$

**b)** $1 - \left(\tfrac12\right)^4 = 1 - \tfrac{1}{16} = \tfrac{15}{16}$

#### Ergebnis

a) $\tfrac38$ b) $\tfrac{15}{16}$

<!-- pruefen: P_genau2 = 3/8 -->
<!-- pruefen: P_mind1 = 15/16 -->

### 4) Unabhängig? · 5 BE {#unabhaengig .abi}

Für zwei Ereignisse gilt $P(A) = 0{,}4$, $P(B) = 0{,}5$ und $P(A \cap B) = 0{,}2$.

Untersuche, ob $A$ und $B$ stochastisch unabhängig sind, und berechne $P(A \cup B)$.

#### Hinweis

Unabhängig heißt $P(A \cap B) = P(A) \cdot P(B)$. Für die Vereinigung: $P(A) + P(B) - P(A \cap B)$.

#### Lösungsweg

$P(A) \cdot P(B) = 0{,}4 \cdot 0{,}5 = 0{,}2 = P(A \cap B)$, also unabhängig.

$P(A \cup B) = 0{,}4 + 0{,}5 - 0{,}2 = 0{,}7$.

#### Ergebnis

$A$ und $B$ sind unabhängig. $P(A \cup B) = 0{,}7$.

<!-- pruefen: unabhängig = ja -->
<!-- pruefen: P(AuB) = 0,7 -->
