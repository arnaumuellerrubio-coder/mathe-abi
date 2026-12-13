---
titel: Stammfunktionen
untertitel: Ableiten rückwärts – von f zu F
stichworte: Stammfunktion, Aufleiten, unbestimmtes Integral, Integrationskonstante, Potenzregel, Faktorregel, Summenregel, Stammfunktion durch einen Punkt, Bestandsfunktion, Zuflussrate, Graph der Stammfunktion, Q1.1, Integralrechnung
---

## Worum geht's {#worum}

Beim Ableiten fragst du: *Wie schnell ändert sich etwas?* Bei der Stammfunktion stellst du die umgekehrte Frage: *Du kennst die Änderung – wie sieht die Funktion selbst aus?*

Eine **Stammfunktion** $F$ von $f$ ist eine Funktion, deren Ableitung $f$ ist:

$$F'(x) = f(x)$$

Beispiel: $F(x) = x^3$ ist eine Stammfunktion von $f(x) = 3x^2$, denn $(x^3)' = 3x^2$.

**Wann brauchst du das?**

- Für **bestimmte Integrale und Flächen** (nächste Blöcke): Ohne Stammfunktion kein Hauptsatz.
- Wenn eine **Änderungsrate** gegeben ist (Zufluss, Geschwindigkeit, Wachstumsrate) und der **Bestand** gesucht ist (Wassermenge, Weg, Größe).
- Wenn du aus dem Graphen von $f$ auf den Verlauf von $F$ schließen sollst.

> **Typischer Fehler:** Die Konstante vergessen. Zu jeder Funktion gibt es *unendlich viele* Stammfunktionen: $x^3$, $x^3 + 5$, $x^3 - 2$ … Sie unterscheiden sich nur um eine Zahl $C$, denn Konstanten fallen beim Ableiten weg. Darum schreibt man $F(x) = x^3 + C$.

**Immer möglich: die Probe.** Ob deine Stammfunktion stimmt, prüfst du in Sekunden, indem du sie ableitest. Kommt $f$ heraus, ist sie richtig.

## Definitionen und Formeln {#formeln .formeln}

**Stammfunktion:** $F$ heißt Stammfunktion von $f$, wenn $F'(x) = f(x)$ für alle $x$ gilt. Ist $F$ eine Stammfunktion, dann sind alle Stammfunktionen von der Form

$$F(x) + C, \qquad C \in \mathbb{R}$$

**Potenzregel rückwärts** (für $n \neq -1$): Exponent um 1 erhöhen, durch den neuen Exponenten teilen.

$$f(x) = x^n \quad\Rightarrow\quad F(x) = \frac{1}{n+1}\,x^{n+1}$$

**Faktorregel:** Ein konstanter Faktor bleibt stehen.

$$\begin{aligned} f(x) &= k \cdot g(x) \\ \Rightarrow\quad F(x) &= k \cdot G(x) \end{aligned}$$

**Summenregel:** Summanden einzeln behandeln.

$$\begin{aligned} f(x) &= g(x) + h(x) \\ \Rightarrow\quad F(x) &= G(x) + H(x) \end{aligned}$$

**Häufige Stammfunktionen** (jeweils $+\,C$):

| $f(x)$ | $F(x)$ |
|---|---|
| $k$ (Zahl) | $kx$ |
| $x$ | $\frac{1}{2}x^2$ |
| $x^2$ | $\frac{1}{3}x^3$ |
| $\frac{1}{x^2} = x^{-2}$ | $-x^{-1} = -\frac{1}{x}$ |
| $\sqrt{x} = x^{\frac{1}{2}}$ | $\frac{2}{3}x^{\frac{3}{2}}$ |

Für $f(x) = \frac{1}{x}$ (also $n = -1$) funktioniert die Potenzregel nicht. Die Stammfunktion ist $\ln|x|$; sie kommt mit der e-Funktion in Q1.3.

**Graph von $f$ und Graph von $F$** – wegen $F' = f$ gilt alles, was du von $f'$ und $f$ kennst, eine Stufe höher:

| am Graphen von $f$ | am Graphen von $F$ |
|---|---|
| $f(x) > 0$ | $F$ steigt |
| $f(x) < 0$ | $F$ fällt |
| Nullstelle mit Vorzeichenwechsel | Extremstelle |
| Extremstelle | Wendestelle |

## Beispiel: Stammfunktion durch einen Punkt {#beispiel .beispiel}

**Aufgabe:** Bestimme alle Stammfunktionen von $f(x) = x^2 - 1$ und dann diejenige, deren Graph durch $P(3 \mid 7)$ geht.

**Schritt 1: Summand für Summand.** Bei $x^2$ wird der Exponent zu 3, dann durch 3 teilen. Die Zahl $-1$ wird zu $-x$.

$$F(x) = \frac{1}{3}x^3 - x + C$$

**Schritt 2: Probe.** $F'(x) = \frac{1}{3} \cdot 3x^2 - 1 = x^2 - 1 = f(x)$ ✓

**Schritt 3: Punkt einsetzen.** „Der Graph geht durch $P(3 \mid 7)$“ heißt $F(3) = 7$:

$$\begin{aligned} \tfrac{1}{3} \cdot 27 - 3 + C &= 7 \\ 9 - 3 + C &= 7 \\ C &= 1 \end{aligned}$$

**Ergebnis:** $F(x) = \frac{1}{3}x^3 - x + 1$.

Im Bild siehst du drei Stammfunktionen (für $C = -1$, $0$ und $1$): Sie sind nur nach oben bzw. unten verschoben. Die Bedingung $F(3) = 7$ wählt genau eine davon aus. Gestrichelt ist $f$: Wo $f$ die $x$-Achse schneidet ($x = \pm 1$), haben alle Stammfunktionen ihre Hoch- und Tiefpunkte.

```graph
F(x) = x^3/3 - x + 1
G(x) = x^3/3 - x
H(x) = x^3/3 - x - 1
f(x) = x^2 - 1 | gestrichelt
x: -3 .. 3,5
y: -4 .. 8
punkte: P(3|7)
```

<!-- pruefen: C = 1 -->

## Aufgaben {#aufgaben}

### Potenzregel rückwärts {#potenzregel .basis}

Bestimme jeweils alle Stammfunktionen.

**a)** $f(x) = 6x^2$
**b)** $f(x) = x^4$
**c)** $f(x) = 4x^3 - 6x + 5$

#### Hinweis

Exponent um 1 erhöhen, dann durch den neuen Exponenten teilen. Bei c) jeden Summanden einzeln; $5$ ist $5x^0$ und wird zu $5x$.

#### Lösungsweg

**a)** $6 \cdot \frac{1}{3}x^3 = 2x^3$
**b)** $\frac{1}{5}x^5$
**c)** $4 \cdot \frac{1}{4}x^4 - 6 \cdot \frac{1}{2}x^2 + 5x = x^4 - 3x^2 + 5x$

Probe für c): $(x^4 - 3x^2 + 5x)' = 4x^3 - 6x + 5$ ✓

#### Ergebnis

**a)** $F(x) = 2x^3 + C$
**b)** $F(x) = \frac{1}{5}x^5 + C$
**c)** $F(x) = x^4 - 3x^2 + 5x + C$

<!-- pruefen: a_x3 = 2 -->
<!-- pruefen: b_x5 = 1/5 -->
<!-- pruefen: c_x4 = 1 -->
<!-- pruefen: c_x2 = -3 -->
<!-- pruefen: c_x1 = 5 -->

### Stammfunktion oder nicht? {#probe .basis}

Gegeben ist $f(x) = 3x^2 - 4x$. Entscheide für jede Funktion, ob sie eine Stammfunktion von $f$ ist.

$$\begin{aligned} F_1(x) &= x^3 - 2x^2 + 7 \\ F_2(x) &= x^3 - 4x^2 \\ F_3(x) &= x^3 - 2x^2 - 1 \\ F_4(x) &= 6x - 4 \end{aligned}$$

#### Hinweis

Leite jede Funktion ab und vergleiche mit $f$. Du musst gar nicht selbst „aufleiten“.

#### Lösungsweg

$$\begin{aligned} F_1'(x) &= 3x^2 - 4x \quad \text{passt} \\ F_2'(x) &= 3x^2 - 8x \quad \text{passt nicht} \\ F_3'(x) &= 3x^2 - 4x \quad \text{passt} \\ F_4'(x) &= 6 \quad \text{passt nicht} \end{aligned}$$

$F_1$ und $F_3$ unterscheiden sich nur in der Konstanten – beide sind richtig. Bei $F_2$ wurde beim $x^2$-Summanden vergessen, durch den neuen Exponenten zu teilen. $F_4$ ist die **Ableitung** von $f$, also genau die falsche Richtung.

#### Ergebnis

$F_1$ und $F_3$ sind Stammfunktionen von $f$, $F_2$ und $F_4$ nicht.

<!-- pruefen: F1 = ja -->
<!-- pruefen: F2 = nein -->
<!-- pruefen: F3 = ja -->
<!-- pruefen: F4 = nein -->

### Brüche und Wurzeln {#potenzen .mittel}

Schreibe zuerst als Potenz von $x$ und bestimme dann eine Stammfunktion.

**a)** $f(x) = \dfrac{1}{x^2}$
**b)** $f(x) = \sqrt{x}$
**c)** $f(x) = \dfrac{3}{x^4}$

#### Hinweis

$\frac{1}{x^2} = x^{-2}$ und $\sqrt{x} = x^{\frac{1}{2}}$. Die Potenzregel gilt auch für negative und gebrochene Exponenten: Exponent $+1$, durch den neuen Exponenten teilen.

#### Hinweis

Bei negativen Exponenten aufpassen: $-2 + 1 = -1$, nicht $-3$.

#### Lösungsweg

**a)** $f(x) = x^{-2}$. Neuer Exponent $-1$:

$$F(x) = \frac{1}{-1}x^{-1} = -x^{-1} = -\frac{1}{x}$$

**b)** $f(x) = x^{\frac{1}{2}}$. Neuer Exponent $\frac{3}{2}$, und durch $\frac{3}{2}$ teilen heißt mit $\frac{2}{3}$ malnehmen:

$$F(x) = \frac{2}{3}x^{\frac{3}{2}} = \frac{2}{3}\sqrt{x^3}$$

**c)** $f(x) = 3x^{-4}$. Neuer Exponent $-3$:

$$F(x) = 3 \cdot \frac{1}{-3}x^{-3} = -x^{-3} = -\frac{1}{x^3}$$

Probe für c): $(-x^{-3})' = -(-3)x^{-4} = 3x^{-4}$ ✓

#### Ergebnis

**a)** $F(x) = -x^{-1} = -\frac{1}{x}$
**b)** $F(x) = \frac{2}{3}x^{\frac{3}{2}}$
**c)** $F(x) = -x^{-3} = -\frac{1}{x^3}$

<!-- pruefen: a_exp = -1 -->
<!-- pruefen: b_koeff = 2/3 -->
<!-- pruefen: b_exp = 3/2 -->
<!-- pruefen: c_exp = -3 -->

### Erst umformen, dann aufleiten {#vereinfachen .mittel}

Bestimme jeweils eine Stammfunktion.

**a)** $f(x) = (x + 2)^2$
**b)** $f(x) = \dfrac{x^3 - 2x}{x}$ für $x \neq 0$
**c)** $f(x) = x(x - 1)(x + 1)$

#### Hinweis

Für Produkte und Quotienten gibt es keine einfache „Rückwärtsregel“. Multipliziere aus bzw. kürze, bis eine Summe von Potenzen dasteht.

#### Lösungsweg

**a)** Binomische Formel: $f(x) = x^2 + 4x + 4$, also

$$F(x) = \frac{1}{3}x^3 + 2x^2 + 4x$$

**b)** Jeden Summanden durch $x$ teilen: $f(x) = x^2 - 2$, also

$$F(x) = \frac{1}{3}x^3 - 2x$$

**c)** $(x-1)(x+1) = x^2 - 1$, also $f(x) = x^3 - x$ und

$$F(x) = \frac{1}{4}x^4 - \frac{1}{2}x^2$$

> **Achtung:** Bei a) klappt zufällig auch $\frac{1}{3}(x+2)^3$ (das unterscheidet sich von der Lösung oben nur um eine Konstante), weil die innere Ableitung von $x + 2$ gleich 1 ist. Bei $(2x+1)^2$ ginge der Trick so schon schief. Sicherer ist: erst ausmultiplizieren.

#### Ergebnis

**a)** $F(x) = \frac{1}{3}x^3 + 2x^2 + 4x + C$
**b)** $F(x) = \frac{1}{3}x^3 - 2x + C$
**c)** $F(x) = \frac{1}{4}x^4 - \frac{1}{2}x^2 + C$

<!-- pruefen: a_x3 = 1/3 -->
<!-- pruefen: a_x2 = 2 -->
<!-- pruefen: a_x1 = 4 -->
<!-- pruefen: b_x3 = 1/3 -->
<!-- pruefen: b_x1 = -2 -->
<!-- pruefen: c_x4 = 1/4 -->
<!-- pruefen: c_x2 = -1/2 -->

### Stammfunktion durch einen Punkt {#punkt .mittel}

Gegeben ist $f(x) = 3x^2 - 2x + 1$.

**a)** Bestimme die Stammfunktion $F$ von $f$, deren Graph durch $P(1 \mid 4)$ geht.

**b)** Berechne $F(2)$.

**c)** Begründe ohne Rechnung, warum $F$ keine Extremstellen hat.

#### Hinweis

Erst alle Stammfunktionen mit $+\,C$ aufschreiben, dann $F(1) = 4$ einsetzen und nach $C$ auflösen.

#### Hinweis

Für c): Extremstellen von $F$ liegen dort, wo $F' = f$ das Vorzeichen wechselt. Hat $f$ überhaupt Nullstellen?

#### Lösungsweg

**a)** $F(x) = x^3 - x^2 + x + C$. Mit $F(1) = 4$:

$$1 - 1 + 1 + C = 4 \quad\Rightarrow\quad C = 3$$

Also $F(x) = x^3 - x^2 + x + 3$.

**b)** $F(2) = 8 - 4 + 2 + 3 = 9$

**c)** $F'(x) = f(x) = 3x^2 - 2x + 1$. Die Diskriminante von $3x^2 - 2x + 1 = 0$ ist $(-2)^2 - 4 \cdot 3 \cdot 1 = -8 < 0$, also hat $f$ keine Nullstelle. Wegen $f(0) = 1 > 0$ ist $f$ überall positiv – $F$ steigt überall und hat keine Extremstellen.

#### Ergebnis

**a)** $F(x) = x^3 - x^2 + x + 3$, also $C = 3$
**b)** $F(2) = 9$
**c)** $f = F'$ hat keine Nullstelle und ist überall positiv, also steigt $F$ streng monoton.

<!-- pruefen: C = 3 -->
<!-- pruefen: F(2) = 9 -->
<!-- pruefen: extremstellen = nein -->

### Vom Graphen von f auf F schließen {#graph-stammfunktion .mittel}

Das Bild zeigt den Graphen einer Funktion $f$. $F$ ist eine Stammfunktion von $f$.

```graph
f(x) = 0,5x^2 - 2
x: -3,5 .. 3,5
y: -3 .. 4
```

**a)** Gib an, wo $F$ steigt und wo $F$ fällt.

**b)** Gib die Extremstellen von $F$ an und entscheide, ob Hoch- oder Tiefpunkt.

**c)** Gib die Wendestelle von $F$ an.

**d)** Der Funktionsterm ist $f(x) = 0{,}5x^2 - 2$. Bestimme die Stammfunktion $F$ mit $F(0) = 0$ und überprüfe b) und c) damit.

#### Hinweis

Lies am Graphen von $f$ ab, wo er über bzw. unter der $x$-Achse liegt. Die Tabelle aus den Formeln hilft: Nullstelle von $f$ mit Vorzeichenwechsel → Extremstelle von $F$; Extremstelle von $f$ → Wendestelle von $F$.

#### Lösungsweg

**a)** $f$ hat die Nullstellen $x = -2$ und $x = 2$. Für $x < -2$ und $x > 2$ ist $f > 0$, dort **steigt** $F$. Für $-2 < x < 2$ ist $f < 0$, dort **fällt** $F$.

**b)** Bei $x = -2$ wechselt $f$ von $+$ nach $-$: $F$ hat einen **Hochpunkt**. Bei $x = 2$ von $-$ nach $+$: **Tiefpunkt**.

**c)** $f$ hat bei $x = 0$ einen Tiefpunkt, also hat $F$ dort eine **Wendestelle**.

**d)** $F(x) = \frac{1}{6}x^3 - 2x + C$, mit $F(0) = 0$ ist $C = 0$. Dann ist $F''(x) = f'(x) = x$, also $F''(-2) = -2 < 0$ (Hochpunkt), $F''(2) = 2 > 0$ (Tiefpunkt), und $F''(0) = 0$ mit Vorzeichenwechsel (Wendestelle). ✓

```graph
f(x) = 0,5x^2 - 2 | gestrichelt
F(x) = x^3/6 - 2x
x: -3,5 .. 3,5
y: -3,5 .. 4
punkte: H(-2|8/3); T(2|-8/3)
```

#### Ergebnis

**a)** $F$ steigt für $x \le -2$ und für $x \ge 2$, $F$ fällt für $-2 \le x \le 2$.
**b)** Hochstelle bei $x = -2$, Tiefstelle bei $x = 2$.
**c)** Wendestelle bei $x = 0$.
**d)** $F(x) = \frac{1}{6}x^3 - 2x$

<!-- pruefen: x_H = -2 -->
<!-- pruefen: x_T = 2 -->
<!-- pruefen: x_W = 0 -->
<!-- pruefen: koeff_x3 = 1/6 -->

### Wasser im Becken {#becken .abi}

In ein Becken fließt Wasser. Die Zuflussrate wird beschrieben durch

$$r(t) = -0{,}5t^2 + 3t$$

für $0 \le t \le 6$. Dabei ist $t$ die Zeit in Stunden und $r(t)$ die Zuflussrate in $\text{m}^3$ pro Stunde. Zu Beginn sind $10\,\text{m}^3$ Wasser im Becken.

**a)** Bestimme die Funktion $V$, die die Wassermenge im Becken (in $\text{m}^3$) zum Zeitpunkt $t$ angibt.

**b)** Berechne die Wassermenge nach 6 Stunden.

**c)** Berechne, wie viel Wasser zwischen $t = 2$ und $t = 4$ zufließt.

#### Hinweis

Die Wassermenge ändert sich mit der Rate $r(t)$, also ist $V'(t) = r(t)$: $V$ ist eine Stammfunktion von $r$. Die Konstante $C$ bekommst du aus dem Anfangsbestand $V(0) = 10$.

#### Hinweis

Für c): Was in diesem Zeitraum zufließt, ist der Unterschied der Wassermengen: $V(4) - V(2)$.

#### Lösungsweg

**a)** Stammfunktion von $r$:

$$V(t) = -\frac{1}{6}t^3 + \frac{3}{2}t^2 + C$$

Mit $V(0) = 10$ ist $C = 10$:

$$V(t) = -\frac{1}{6}t^3 + \frac{3}{2}t^2 + 10$$

**b)**

$$\begin{aligned} V(6) &= -\frac{216}{6} + \frac{3}{2} \cdot 36 + 10 \\ &= -36 + 54 + 10 = 28 \end{aligned}$$

**c)**

$$\begin{aligned} V(4) &= -\frac{64}{6} + 24 + 10 = \frac{70}{3} \\ V(2) &= -\frac{8}{6} + 6 + 10 = \frac{44}{3} \\ V(4) - V(2) &= \frac{26}{3} \approx 8{,}67 \end{aligned}$$

Die Konstante $C = 10$ fällt bei der Differenz weg – für die *zugeflossene* Menge ist der Anfangsbestand egal. Genau diese Idee führt im nächsten Block zum bestimmten Integral.

#### Ergebnis

**a)** $V(t) = -\frac{1}{6}t^3 + \frac{3}{2}t^2 + 10$
**b)** Nach 6 Stunden sind $28\,\text{m}^3$ im Becken.
**c)** Zwischen $t = 2$ und $t = 4$ fließen $\frac{26}{3} \approx 8{,}67\,\text{m}^3$ zu.

<!-- pruefen: V_t3 = -1/6 -->
<!-- pruefen: V_t2 = 3/2 -->
<!-- pruefen: V(6) = 28 -->
<!-- pruefen: zufluss = 26/3 -->
<!-- pruefen: zufluss = 8,67 -->
