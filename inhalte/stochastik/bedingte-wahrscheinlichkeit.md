---
titel: Bedingte Wahrscheinlichkeit
untertitel: Vierfeldertafel, Baumdiagramm und Satz von Bayes
stichworte: bedingte Wahrscheinlichkeit, Vierfeldertafel, Baumdiagramm, umgekehrter Baum, inverser Baum, Pfadregel, totale Wahrscheinlichkeit, Satz von Bayes, stochastische Unabhängigkeit, falsch positiv, Test
---

## Worum geht's {#worum}

Oft weiß man schon etwas über den Ausgang eines Zufallsexperiments – zum Beispiel, dass ein Test positiv war. Die **bedingte Wahrscheinlichkeit** beantwortet dann die Frage:

*Wie wahrscheinlich ist das Ereignis $A$, wenn man schon weiß, dass $B$ eingetreten ist?*

Man betrachtet also nicht mehr alle Fälle, sondern nur noch die Fälle, in denen $B$ eingetreten ist. $B$ wird zur neuen „Grundgesamtheit“.

**Wann brauchst du das?**

- Zwei Merkmale werden gleichzeitig betrachtet: krank/gesund und Test positiv/negativ, Werk A/Werk B und defekt/in Ordnung, …
- In der Aufgabe stehen Formulierungen wie „**unter der Bedingung**“, „**falls**“, „**von den …**“, „**unter den …**“ oder „**wenn bekannt ist, dass …**“.
- Du kennst eine Wahrscheinlichkeit „in die eine Richtung“ (z. B. $P_K(T)$: Kranke werden erkannt), brauchst sie aber „in die andere Richtung“ (z. B. $P_T(K)$: Eine positiv getestete Person ist krank). Dafür gibt es den **Satz von Bayes** bzw. den **umgekehrten Baum**.

> **Typischer Fehler:** $P_B(A)$ und $P_A(B)$ verwechseln. „Von den Kranken sind 95 % positiv getestet“ ist etwas völlig anderes als „Von den positiv Getesteten sind 95 % krank“.

**Schreibweise:** In Hessen schreibt man meist $P_B(A)$, gelesen „Wahrscheinlichkeit von $A$ unter der Bedingung $B$“. In vielen Büchern steht dafür $P(A \mid B)$. Das Gegenereignis von $A$ heißt $\overline{A}$.

## Definitionen und Formeln {#formeln .formeln}

**Bedingte Wahrscheinlichkeit** (für $P(B) > 0$):

$$P_B(A) = \frac{P(A \cap B)}{P(B)}$$

**Multiplikationssatz** – im Baumdiagramm die *1. Pfadregel*: entlang eines Pfades multiplizieren.

$$\begin{aligned} P(A \cap B) &= P(A) \cdot P_A(B) \\ &= P(B) \cdot P_B(A) \end{aligned}$$

**Satz von der totalen Wahrscheinlichkeit** – die *2. Pfadregel*: Pfade, die zum selben Ereignis führen, addieren.

$$P(B) = P(A) \cdot P_A(B) + P(\overline{A}) \cdot P_{\overline{A}}(B)$$

**Satz von Bayes** – die Bedingung „umdrehen“:

$$P_B(A) = \frac{P(A) \cdot P_A(B)}{P(A) \cdot P_A(B) + P(\overline{A}) \cdot P_{\overline{A}}(B)}$$

**Gegenereignis unter derselben Bedingung:**

$$P_B(\overline{A}) = 1 - P_B(A)$$

**Stochastische Unabhängigkeit:** $A$ und $B$ heißen *stochastisch unabhängig*, wenn

$$P(A \cap B) = P(A) \cdot P(B)$$

Gleichwertig (für $P(B) > 0$): $P_B(A) = P(A)$ – das Wissen über $B$ ändert die Wahrscheinlichkeit von $A$ nicht.

**Vierfeldertafel:** In den inneren Feldern stehen die Schnitt-Wahrscheinlichkeiten, am Rand die Summen. Jede Zeile und jede Spalte geht auf.

```vierfeldertafel
| $B$ | $\overline{B}$ | Summe
$A$ | $P(A \cap B)$ | $P(A \cap \overline{B})$ | $P(A)$
$\overline{A}$ | $P(\overline{A} \cap B)$ | $P(\overline{A} \cap \overline{B})$ | $P(\overline{A})$
Summe | $P(B)$ | $P(\overline{B})$ | $1$
```

**Baumdiagramm:** Auf der ersten Stufe stehen $P(A)$ und $P(\overline{A})$, auf der zweiten Stufe die **bedingten** Wahrscheinlichkeiten. Multipliziert man entlang eines Pfades, erhält man die Schnitt-Wahrscheinlichkeit am Pfadende.

```baum
$A$: $P(A)$
  $B$: $P_A(B)$
  $\overline{B}$: $P_A(\overline{B})$
$\overline{A}$: $P(\overline{A})$
  $B$: $P_{\overline{A}}(B)$
  $\overline{B}$: $P_{\overline{A}}(\overline{B})$
```

## Beispiel: Ein medizinischer Test {#beispiel .beispiel}

**Aufgabe:** Eine Krankheit tritt bei 2 % der Bevölkerung auf. Ein Test erkennt eine Erkrankung mit einer Wahrscheinlichkeit von 95 %. Bei gesunden Personen zeigt er mit einer Wahrscheinlichkeit von 90 % korrekt „negativ“ an. Eine zufällig ausgewählte Person wird positiv getestet. Mit welcher Wahrscheinlichkeit ist sie tatsächlich krank?

**Schritt 1 – Ereignisse festlegen und Angaben übersetzen.**
$K$: Die Person ist krank. $T$: Der Test ist positiv.

- $P(K) = 0{,}02$
- $P_K(T) = 0{,}95$
- $P_{\overline{K}}(\overline{T}) = 0{,}9$, also $P_{\overline{K}}(T) = 1 - 0{,}9 = 0{,}1$

*Kommentar:* „Der Test erkennt eine Erkrankung mit 95 %“ heißt: *Unter den Kranken* ist der Test zu 95 % positiv. Die Bedingung ist also $K$, nicht $T$.

**Schritt 2 – Baumdiagramm zeichnen.** Erste Stufe: krank oder nicht. Zweite Stufe: Testergebnis. Am Ende jedes Pfades steht das Produkt der Wahrscheinlichkeiten auf dem Pfad (1. Pfadregel):

```baum
@pfade
$K$: 0,02
  $T$: 0,95
  $\overline{T}$: 0,05
$\overline{K}$: 0,98
  $T$: 0,1
  $\overline{T}$: 0,9
```

**Schritt 3 – Wahrscheinlichkeit für einen positiven Test** (2. Pfadregel: alle Pfade, die bei $T$ enden, addieren):

$$\begin{aligned} P(T) &= 0{,}02 \cdot 0{,}95 + 0{,}98 \cdot 0{,}1 \\ &= 0{,}019 + 0{,}098 = 0{,}117 \end{aligned}$$

**Schritt 4 – Gesuchte Wahrscheinlichkeit** mit der Definition (das ist genau der Satz von Bayes):

$$\begin{aligned} P_T(K) &= \frac{P(K \cap T)}{P(T)} = \frac{0{,}019}{0{,}117} \\ &= \frac{19}{117} \approx 0{,}1624 \end{aligned}$$

**Schritt 5 – Kontrolle mit der Vierfeldertafel.** Die Pfadwahrscheinlichkeiten aus dem Baum sind genau die inneren Felder:

```vierfeldertafel
| $T$ | $\overline{T}$ | Summe
$K$ | 0,019 | 0,001 | 0,02
$\overline{K}$ | 0,098 | 0,882 | 0,98
Summe | 0,117 | 0,883 | 1
```

**Schritt 6 – Umgekehrter Baum.** Wer zuerst nach dem Testergebnis fragt, dreht den Baum um. Auf der ersten Stufe stehen jetzt $P(T)$ und $P(\overline{T})$, auf der zweiten die gesuchten bedingten Wahrscheinlichkeiten:

```baum
$T$: 0,117
  $K$: $\approx 0{,}1624$
  $\overline{K}$: $\approx 0{,}8376$
$\overline{T}$: 0,883
  $K$: $\approx 0{,}0011$
  $\overline{K}$: $\approx 0{,}9989$
```

**Deutung:** Nur etwa **16 %** der positiv Getesteten sind wirklich krank. Das liegt daran, dass die Krankheit selten ist: Die wenigen richtig positiven Fälle ($0{,}019$) gehen unter den vielen falsch positiven Fällen bei Gesunden ($0{,}098$) unter. Ein negatives Ergebnis ist dagegen sehr verlässlich: $P_{\overline{T}}(\overline{K}) \approx 0{,}9989$.

<!-- pruefen: P(T) = 0,117 -->
<!-- pruefen: P_T(K) = 19/117 -->
<!-- pruefen: P_Tq(K) = 0,0011 -->
<!-- pruefen: P_Tq(Kq) = 0,9989 -->

## Aufgaben

### Vierfeldertafel ergänzen {#vft-ergaenzen .basis}

In einer Jahrgangsstufe fahren 40 % der Schülerinnen und Schüler mit dem Bus zur Schule ($B$). 55 % sind in einem Sportverein ($S$). 25 % fahren mit dem Bus **und** sind im Sportverein.

Ergänze die Vierfeldertafel.

```vierfeldertafel
| $S$ | $\overline{S}$ | Summe
$B$ | 0,25 | ? | 0,4
$\overline{B}$ | ? | ? | ?
Summe | 0,55 | ? | 1
```

#### Hinweis

Jede Zeile und jede Spalte muss aufgehen: Die beiden inneren Felder ergeben zusammen das Randfeld. Fang mit einer Zeile oder Spalte an, in der nur ein Wert fehlt.

#### Lösungsweg

1. Zeile $B$: $P(B \cap \overline{S}) = 0{,}4 - 0{,}25 = 0{,}15$
2. Spalte $S$: $P(\overline{B} \cap S) = 0{,}55 - 0{,}25 = 0{,}3$
3. Randfelder: $P(\overline{B}) = 1 - 0{,}4 = 0{,}6$ und $P(\overline{S}) = 1 - 0{,}55 = 0{,}45$
4. Letztes Feld über die Zeile $\overline{B}$: $P(\overline{B} \cap \overline{S}) = 0{,}6 - 0{,}3 = 0{,}3$
5. Kontrolle über die Spalte $\overline{S}$: $0{,}15 + 0{,}3 = 0{,}45$ ✓

#### Ergebnis

```vierfeldertafel
| $S$ | $\overline{S}$ | Summe
$B$ | 0,25 | 0,15 | 0,4
$\overline{B}$ | 0,3 | 0,3 | 0,6
Summe | 0,55 | 0,45 | 1
```

<!-- pruefen: P(B∩Sq) = 0,15 -->
<!-- pruefen: P(Bq∩S) = 0,3 -->
<!-- pruefen: P(Bq∩Sq) = 0,3 -->
<!-- pruefen: P(Bq) = 0,6 -->
<!-- pruefen: P(Sq) = 0,45 -->

### Bedingte Wahrscheinlichkeiten aus einer Tabelle {#tabelle-bedingt .basis}

Bei einer Umfrage unter 400 Jugendlichen wurde erfasst, ob sie jünger als 16 Jahre sind ($U$) und ob sie ein eigenes Streaming-Abo haben ($S$):

```vierfeldertafel
| $S$ | $\overline{S}$ | Summe
$U$ | 48 | 112 | 160
$\overline{U}$ | 102 | 138 | 240
Summe | 150 | 250 | 400
```

Eine der befragten Personen wird zufällig ausgewählt.

**a)** Sie ist jünger als 16. Mit welcher Wahrscheinlichkeit hat sie ein Streaming-Abo?

**b)** Sie hat ein Streaming-Abo. Mit welcher Wahrscheinlichkeit ist sie jünger als 16?

**c)** Berechne $P_{\overline{U}}(S)$ und deute den Wert im Sachzusammenhang.

**d)** Erkläre, warum sich die Ergebnisse von a) und b) unterscheiden, obwohl beide Male dieselben 48 Personen gezählt werden.

#### Hinweis

Die Bedingung legt fest, durch welche Summe du teilst. Bei „Sie ist jünger als 16“ betrachtest du nur noch die Zeile $U$ – also 160 Personen.

#### Lösungsweg

**a)** Bedingung $U$ → nur die Zeile $U$ (160 Personen):
$$P_U(S) = \frac{48}{160} = 0{,}3$$

**b)** Bedingung $S$ → nur die Spalte $S$ (150 Personen):
$$P_S(U) = \frac{48}{150} = 0{,}32$$

**c)** Bedingung $\overline{U}$ → nur die Zeile $\overline{U}$ (240 Personen):
$$P_{\overline{U}}(S) = \frac{102}{240} = 0{,}425$$
Von den Jugendlichen, die 16 oder älter sind, haben 42,5 % ein eigenes Streaming-Abo.

**d)** Im Zähler steht beide Male die Schnittmenge $U \cap S$ (48 Personen). Im Nenner steht aber jeweils eine andere Bezugsgruppe: in a) alle unter 16-Jährigen (160), in b) alle mit Abo (150).

#### Ergebnis

**a)** $P_U(S) = 0{,}3$ **b)** $P_S(U) = 0{,}32$ **c)** $P_{\overline{U}}(S) = 0{,}425$ **d)** Gleicher Zähler, aber verschiedene Bezugsgruppen im Nenner.

<!-- pruefen: P_U(S) = 0,3 -->
<!-- pruefen: P_S(U) = 0,32 -->
<!-- pruefen: P_Uq(S) = 0,425 -->

### Baumdiagramm: Bauteile aus zwei Werken {#zwei-werke .mittel}

Ein Händler bezieht ein Bauteil aus zwei Werken: 70 % kommen aus Werk $A$, 30 % aus Werk $B$. Bei Werk $A$ sind 2 % der Bauteile defekt, bei Werk $B$ sind es 5 %.

**a)** Zeichne ein Baumdiagramm (erste Stufe: Werk, zweite Stufe: defekt $D$ oder nicht defekt $\overline{D}$).

**b)** Berechne die Wahrscheinlichkeit, dass ein zufällig ausgewähltes Bauteil aus Werk $B$ stammt und defekt ist.

**c)** Berechne die Wahrscheinlichkeit, dass ein zufällig ausgewähltes Bauteil defekt ist.

**d)** Ein Bauteil ist defekt. Mit welcher Wahrscheinlichkeit stammt es aus Werk $B$?

#### Hinweis

„Bei Werk $A$ sind 2 % defekt“ ist eine bedingte Wahrscheinlichkeit: $P_A(D) = 0{,}02$. Sie gehört auf die zweite Stufe des Baums.

#### Hinweis

Bei d) ist die Bedingung „defekt“: gesucht ist $P_D(B)$. Teile die Wahrscheinlichkeit aus b) durch die aus c).

#### Lösungsweg

**a)** Baumdiagramm mit den Pfadwahrscheinlichkeiten am Ende:

```baum
@pfade
$A$: 0,7
  $D$: 0,02
  $\overline{D}$: 0,98
$B$: 0,3
  $D$: 0,05
  $\overline{D}$: 0,95
```

**b)** 1. Pfadregel:
$$P(B \cap D) = 0{,}3 \cdot 0{,}05 = 0{,}015$$

**c)** 2. Pfadregel – beide Pfade, die bei $D$ enden:
$$\begin{aligned} P(D) &= 0{,}7 \cdot 0{,}02 + 0{,}3 \cdot 0{,}05 \\ &= 0{,}014 + 0{,}015 = 0{,}029 \end{aligned}$$

**d)** Definition der bedingten Wahrscheinlichkeit:
$$\begin{aligned} P_D(B) &= \frac{P(B \cap D)}{P(D)} = \frac{0{,}015}{0{,}029} \\ &= \frac{15}{29} \approx 0{,}5172 \end{aligned}$$
Obwohl nur 30 % der Bauteile aus Werk $B$ kommen, stammt mehr als die Hälfte der defekten Bauteile von dort.

#### Ergebnis

**a)** siehe Baum im Lösungsweg **b)** $P(B \cap D) = 0{,}015$ **c)** $P(D) = 0{,}029$ **d)** $P_D(B) = \frac{15}{29} \approx 0{,}5172$, also etwa 51,7 %.

<!-- pruefen: P(B∩D) = 0,015 -->
<!-- pruefen: P(D) = 0,029 -->
<!-- pruefen: P_D(B) = 15/29 -->

### Umgekehrter Baum {#baum-umkehren .mittel}

Gegeben ist das folgende Baumdiagramm:

```baum
$A$: 0,6
  $B$: 0,3
  $\overline{B}$: 0,7
$\overline{A}$: 0,4
  $B$: 0,5
  $\overline{B}$: 0,5
```

**a)** Berechne $P(B)$.

**b)** Zeichne den umgekehrten Baum – mit $B$ und $\overline{B}$ auf der ersten Stufe – und beschrifte alle Äste.

**c)** Gib $P_B(A)$ und $P_{\overline{B}}(A)$ an.

#### Hinweis

Die Pfadwahrscheinlichkeiten (Schnitt-Wahrscheinlichkeiten wie $P(A \cap B)$) bleiben beim Umkehren gleich, sie stehen nur an anderen Pfaden. Am einfachsten trägst du sie zuerst in eine Vierfeldertafel ein.

#### Lösungsweg

**1. Schnitt-Wahrscheinlichkeiten** mit der 1. Pfadregel:

- $P(A \cap B) = 0{,}6 \cdot 0{,}3 = 0{,}18$
- $P(A \cap \overline{B}) = 0{,}6 \cdot 0{,}7 = 0{,}42$
- $P(\overline{A} \cap B) = 0{,}4 \cdot 0{,}5 = 0{,}2$
- $P(\overline{A} \cap \overline{B}) = 0{,}4 \cdot 0{,}5 = 0{,}2$

**2. Vierfeldertafel:**

```vierfeldertafel
| $B$ | $\overline{B}$ | Summe
$A$ | 0,18 | 0,42 | 0,6
$\overline{A}$ | 0,2 | 0,2 | 0,4
Summe | 0,38 | 0,62 | 1
```

**3. a)** Aus der Tafel: $P(B) = 0{,}18 + 0{,}2 = 0{,}38$, also $P(\overline{B}) = 0{,}62$.

**4. Bedingte Wahrscheinlichkeiten für die zweite Stufe:**

$$P_B(A) = \frac{0{,}18}{0{,}38} = \frac{9}{19} \approx 0{,}4737$$

$$P_B(\overline{A}) = \frac{0{,}2}{0{,}38} = \frac{10}{19} \approx 0{,}5263$$

$$P_{\overline{B}}(A) = \frac{0{,}42}{0{,}62} = \frac{21}{31} \approx 0{,}6774$$

$$P_{\overline{B}}(\overline{A}) = \frac{0{,}2}{0{,}62} = \frac{10}{31} \approx 0{,}3226$$

**5. b) Umgekehrter Baum.** Zur Kontrolle stehen am Ende der Pfade wieder die Schnitt-Wahrscheinlichkeiten aus Schritt 1:

```baum
@pfade
$B$: 0,38
  $A$: $\frac{9}{19}$
  $\overline{A}$: $\frac{10}{19}$
$\overline{B}$: 0,62
  $A$: $\frac{21}{31}$
  $\overline{A}$: $\frac{10}{31}$
```

#### Ergebnis

**a)** $P(B) = 0{,}38$ **b)** siehe Baum im Lösungsweg **c)** $P_B(A) = \frac{9}{19} \approx 0{,}4737$ und $P_{\overline{B}}(A) = \frac{21}{31} \approx 0{,}6774$

<!-- pruefen: P(B) = 0,38 -->
<!-- pruefen: P_B(A) = 9/19 -->
<!-- pruefen: P_Bq(A) = 21/31 -->

### Stochastische Unabhängigkeit prüfen {#unabhaengigkeit .mittel}

**a)** Bei einem Sportfest an Schule X starten 30 % der Teilnehmenden im Sprint ($S$), 40 % im Weitsprung ($W$) und 12 % in beiden Disziplinen. Prüfe, ob $S$ und $W$ stochastisch unabhängig sind.

**b)** An Schule Y starten 50 % im Sprint, 20 % im Weitsprung und 15 % in beiden. Prüfe auch hier auf Unabhängigkeit, berechne $P_S(W)$ und deute das Ergebnis.

#### Hinweis

Vergleiche $P(S \cap W)$ mit dem Produkt $P(S) \cdot P(W)$. Sind beide gleich, sind die Ereignisse unabhängig.

#### Lösungsweg

**a)** $P(S) \cdot P(W) = 0{,}3 \cdot 0{,}4 = 0{,}12 = P(S \cap W)$. Die Ereignisse sind **unabhängig**.
Bedeutung: Ob jemand im Sprint startet, ändert nichts an der Wahrscheinlichkeit, auch im Weitsprung zu starten:
$$P_S(W) = \frac{0{,}12}{0{,}3} = 0{,}4 = P(W)$$

**b)** $P(S) \cdot P(W) = 0{,}5 \cdot 0{,}2 = 0{,}1 \neq 0{,}15 = P(S \cap W)$. Die Ereignisse sind **abhängig**.
$$P_S(W) = \frac{0{,}15}{0{,}5} = 0{,}3 > 0{,}2 = P(W)$$
Unter den Sprinterinnen und Sprintern starten anteilig mehr im Weitsprung (30 %) als unter allen Teilnehmenden (20 %).

#### Ergebnis

**a)** unabhängig, da $0{,}3 \cdot 0{,}4 = 0{,}12 = P(S \cap W)$
**b)** abhängig, da $0{,}5 \cdot 0{,}2 = 0{,}1 \neq 0{,}15$; $P_S(W) = 0{,}3$

<!-- pruefen: a P(S)·P(W) = 0,12 -->
<!-- pruefen: a unabhängig = ja -->
<!-- pruefen: b P(S)·P(W) = 0,1 -->
<!-- pruefen: b unabhängig = nein -->
<!-- pruefen: b P_S(W) = 0,3 -->

### Satz von Bayes: Spamfilter {#spamfilter .abi}

30 % aller E-Mails, die bei einem Unternehmen eingehen, sind Spam ($S$). Ein Filter markiert 98 % der Spam-Mails als Spam ($M$). Von den erwünschten E-Mails markiert er fälschlicherweise 3 % als Spam.

**a)** Berechne die Wahrscheinlichkeit, dass eine zufällig ausgewählte E-Mail markiert wird.

**b)** Eine E-Mail wurde markiert. Mit welcher Wahrscheinlichkeit ist sie tatsächlich Spam?

**c)** Eine E-Mail wurde *nicht* markiert. Mit welcher Wahrscheinlichkeit ist sie trotzdem Spam?

**d)** Der Hersteller will erreichen, dass mindestens 99 % der markierten E-Mails tatsächlich Spam sind. Der Spam-Anteil von 30 % und die Erkennungsrate von 98 % bleiben gleich. Wie groß darf die Fehlerquote $q$ bei erwünschten E-Mails höchstens sein?

#### Hinweis

Zeichne einen Baum: erste Stufe $S$ / $\overline{S}$, zweite Stufe $M$ / $\overline{M}$. Die 98 % sind $P_S(M)$, die 3 % sind $P_{\overline{S}}(M)$.

#### Hinweis

Für d): Stelle $P_M(S)$ wie in b) auf, aber mit $q$ statt $0{,}03$. Dann löse die Ungleichung $P_M(S) \geq 0{,}99$ nach $q$ auf.

#### Lösungsweg

Baumdiagramm mit Pfadwahrscheinlichkeiten:

```baum
@pfade
$S$: 0,3
  $M$: 0,98
  $\overline{M}$: 0,02
$\overline{S}$: 0,7
  $M$: 0,03
  $\overline{M}$: 0,97
```

**a)** 2. Pfadregel:
$$\begin{aligned} P(M) &= 0{,}3 \cdot 0{,}98 + 0{,}7 \cdot 0{,}03 \\ &= 0{,}294 + 0{,}021 = 0{,}315 \end{aligned}$$

**b)** Satz von Bayes:
$$P_M(S) = \frac{0{,}294}{0{,}315} = \frac{14}{15} \approx 0{,}9333$$

**c)** $P(\overline{M}) = 1 - 0{,}315 = 0{,}685$ und $P(S \cap \overline{M}) = 0{,}3 \cdot 0{,}02 = 0{,}006$:
$$P_{\overline{M}}(S) = \frac{0{,}006}{0{,}685} = \frac{6}{685} \approx 0{,}0088$$

**d)** Mit der Fehlerquote $q$ gilt $P(S \cap M) = 0{,}294$ und $P(\overline{S} \cap M) = 0{,}7q$. Die Bedingung lautet:
$$\frac{0{,}294}{0{,}294 + 0{,}7q} \geq 0{,}99$$
Der Nenner ist positiv, also darf man mit ihm multiplizieren:
$$\begin{aligned} 0{,}294 &\geq 0{,}99 \cdot (0{,}294 + 0{,}7q) \\ &= 0{,}29106 + 0{,}693q \end{aligned}$$
$$0{,}00294 \geq 0{,}693q$$
$$\Rightarrow\quad q \leq \frac{0{,}00294}{0{,}693} = \frac{49}{11550} \approx 0{,}0042$$
Die Fehlerquote dürfte also höchstens etwa 0,42 % betragen statt 3 %.

#### Ergebnis

**a)** $P(M) = 0{,}315$ **b)** $P_M(S) = \frac{14}{15} \approx 0{,}9333$ **c)** $P_{\overline{M}}(S) = \frac{6}{685} \approx 0{,}0088$ **d)** $q \leq \frac{49}{11550} \approx 0{,}0042$, also höchstens etwa 0,42 %.

<!-- pruefen: P(M) = 0,315 -->
<!-- pruefen: P_M(S) = 14/15 -->
<!-- pruefen: P_Mq(S) = 6/685 -->
<!-- pruefen: q_max = 49/11550 -->

### Vierfeldertafel mit Parameter {#parameter .abi}

In einer Stadt fahren 35 % der Berufstätigen mit dem Fahrrad zur Arbeit ($F$). Von den Fahrradfahrenden sind 60 % jünger als 40 Jahre ($J$). Insgesamt sind 45 % der Berufstätigen jünger als 40.

**a)** Erstelle eine vollständige Vierfeldertafel.

**b)** Eine zufällig ausgewählte berufstätige Person ist jünger als 40. Berechne die Wahrscheinlichkeit, dass sie mit dem Fahrrad zur Arbeit fährt.

**c)** Untersuche, ob die Ereignisse $F$ und $J$ stochastisch unabhängig sind.

**d)** Die Stadt möchte den Fahrradanteil auf $p$ erhöhen. Nimm an, dass $P_F(J) = 0{,}6$ und $P_{\overline{F}}(J)$ dabei unverändert bleiben. Bestimme $p$ so, dass unter den Berufstätigen unter 40 genau die Hälfte mit dem Fahrrad fährt.

#### Hinweis

„Von den Fahrradfahrenden sind 60 % jünger als 40“ bedeutet $P_F(J) = 0{,}6$. Damit bekommst du das erste innere Feld: $P(F \cap J) = P(F) \cdot P_F(J)$.

#### Hinweis

Für d): Bestimme zuerst $P_{\overline{F}}(J)$ aus der Tafel von a). „Genau die Hälfte der unter 40-Jährigen fährt Rad“ heißt $P_J(F) = 0{,}5$ – also gleich viele Radfahrende wie Nicht-Radfahrende unter den Jungen: $P(F \cap J) = P(\overline{F} \cap J)$.

#### Lösungsweg

**a)** $P(F \cap J) = 0{,}35 \cdot 0{,}6 = 0{,}21$. Die übrigen Felder ergeben sich über die Summen:

```vierfeldertafel
| $J$ | $\overline{J}$ | Summe
$F$ | 0,21 | 0,14 | 0,35
$\overline{F}$ | 0,24 | 0,41 | 0,65
Summe | 0,45 | 0,55 | 1
```

**b)**
$$\begin{aligned} P_J(F) &= \frac{P(F \cap J)}{P(J)} = \frac{0{,}21}{0{,}45} \\ &= \frac{7}{15} \approx 0{,}4667 \end{aligned}$$

**c)** $P(F) \cdot P(J) = 0{,}35 \cdot 0{,}45 = 0{,}1575 \neq 0{,}21 = P(F \cap J)$. Die Ereignisse sind **abhängig**: Unter den Jüngeren fahren anteilig mehr Menschen Rad ($\approx 46{,}7\,\%$) als insgesamt ($35\,\%$).

**d)** Aus der Tafel: $P_{\overline{F}}(J) = \frac{0{,}24}{0{,}65} = \frac{24}{65}$.

Mit $P(F) = p$ gilt $P(F \cap J) = 0{,}6p$ und $P(\overline{F} \cap J) = \frac{24}{65}(1-p)$. Die Bedingung $P_J(F) = 0{,}5$ bedeutet, dass beide gleich groß sind:
$$0{,}6p = \frac{24}{65}(1 - p)$$
Mit $0{,}6 = \frac{39}{65}$ und Multiplikation mit 65:
$$39p = 24 - 24p \quad\Rightarrow\quad 63p = 24$$
$$\Rightarrow\quad p = \frac{24}{63} = \frac{8}{21} \approx 0{,}381$$
Der Fahrradanteil müsste also auf etwa 38,1 % steigen.

#### Ergebnis

**a)** siehe Tafel im Lösungsweg ($P(F \cap J) = 0{,}21$, $P(\overline{F} \cap J) = 0{,}24$, $P(\overline{F} \cap \overline{J}) = 0{,}41$)
**b)** $P_J(F) = \frac{7}{15} \approx 0{,}4667$
**c)** abhängig, da $0{,}35 \cdot 0{,}45 = 0{,}1575 \neq 0{,}21$
**d)** $p = \frac{8}{21} \approx 0{,}381$, also etwa 38,1 %

<!-- pruefen: P(F∩J) = 0,21 -->
<!-- pruefen: P(Fq∩J) = 0,24 -->
<!-- pruefen: P(Fq∩Jq) = 0,41 -->
<!-- pruefen: P_J(F) = 7/15 -->
<!-- pruefen: P(F)·P(J) = 0,1575 -->
<!-- pruefen: unabhängig = nein -->
<!-- pruefen: p = 8/21 -->
