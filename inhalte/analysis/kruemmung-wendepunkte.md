---
titel: Krümmung und Wendepunkte
untertitel: Die zweite Ableitung, Wendestellen und Wendetangenten
stichworte: Krümmung, Linkskrümmung, Rechtskrümmung, linksgekrümmt, rechtsgekrümmt, zweite Ableitung, f'', dritte Ableitung, Wendepunkt, Wendestelle, Sattelpunkt, Terrassenpunkt, Wendetangente, stärkste Zunahme, stärkste Abnahme, Grundlagen, E-Phase
---

## Worum geht's {#worum}

Stell dir vor, du fährst mit dem Fahrrad von links nach rechts über den Graphen.

- Musst du nach **links** lenken, ist der Graph **linksgekrümmt** (wie eine nach oben offene Schale ∪).
- Musst du nach **rechts** lenken, ist er **rechtsgekrümmt** (wie ein Hügel ∩).
- Ein **Wendepunkt** ist die Stelle, an der du das Lenkrad von links nach rechts umlegst (oder umgekehrt).

Die Krümmung erkennst du an der **zweiten Ableitung** $f''$: Sie beschreibt, wie sich die Steigung ändert. Nimmt die Steigung zu ($f'' > 0$), ist der Graph linksgekrümmt.

An einem Wendepunkt ist die Steigung **am größten oder am kleinsten** (lokal). Deshalb fragen Sachaufgaben danach: „Wann wächst die Pflanze am schnellsten?“ → Wendestelle.

> **Typischer Fehler:** $f''(x_0) = 0$ reicht **nicht** für einen Wendepunkt. Bei $f(x) = x^4$ ist $f''(0) = 0$, aber der Graph ist überall linksgekrümmt. Es muss ein **Vorzeichenwechsel** von $f''$ vorliegen.

## Definitionen und Formeln {#formeln .formeln}

**Krümmung:**

- $f''(x) > 0$ auf einem Intervall → Graph dort **linksgekrümmt** (Steigung nimmt zu)
- $f''(x) < 0$ auf einem Intervall → Graph dort **rechtsgekrümmt** (Steigung nimmt ab)

**Wendestelle $x_W$:** Stelle, an der sich die Krümmung ändert.

**Notwendige Bedingung:** $f''(x_W) = 0$

**Hinreichende Bedingung** (eine von beiden):

1. $f''$ hat bei $x_W$ einen **Vorzeichenwechsel**, oder
2. $f''(x_W) = 0$ **und** $f'''(x_W) \neq 0$

**Sattelpunkt (Terrassenpunkt):** ein Wendepunkt mit waagrechter Tangente, also zusätzlich $f'(x_W) = 0$.

**Wendetangente:** Tangente im Wendepunkt

$$t(x) = f'(x_W)\,(x - x_W) + f(x_W)$$

**Zusammenhang der Graphen:**

| am Graphen von $f$ | am Graphen von $f'$ |
|---|---|
| Extremstelle | Nullstelle mit VZW |
| Wendestelle | Extremstelle |
| linksgekrümmt | steigend |

## Beispiel: Wendepunkt und Wendetangente {#beispiel .beispiel}

**Aufgabe:** Bestimme den Wendepunkt von $f(x) = x^3 - 6x^2 + 9x + 1$ und die Gleichung der Wendetangente.

**Schritt 1: Ableitungen.**

$$\begin{aligned} f'(x) &= 3x^2 - 12x + 9 \\ f''(x) &= 6x - 12 \end{aligned}$$

**Schritt 2: Notwendige Bedingung.** $6x - 12 = 0$ ergibt $x = 2$.

**Schritt 3: Vorzeichenwechsel.** $f''$ ist eine steigende Gerade: links von $2$ negativ, rechts positiv. Der Graph wechselt von rechts- zu linksgekrümmt – Wendestelle.

**Schritt 4: Punkt.** $f(2) = 8 - 24 + 18 + 1 = 3$, also $W(2 \mid 3)$.

**Schritt 5: Wendetangente.** $f'(2) = 12 - 24 + 9 = -3$:

$$\begin{aligned} t(x) &= -3(x - 2) + 3 \\ &= -3x + 9 \end{aligned}$$

```graph
f(x) = x^3 - 6x^2 + 9x + 1
t(x) = -3x + 9 | gestrichelt
x: -0,8 .. 4,5
y: -1 .. 7
punkte: W(2|3)
```

Die Wendetangente durchsetzt den Graphen: Links liegt sie unter ihm, rechts darüber.

<!-- pruefen: x_W = 2 -->
<!-- pruefen: y_W = 3 -->
<!-- pruefen: m = -3 -->
<!-- pruefen: b = 9 -->

## Aufgaben {#aufgaben}

### Krümmungsverhalten {#kruemmung .basis}

Gegeben ist $f(x) = x^3 - 3x^2 + 4$.

**a)** Bestimme, wo der Graph links- und wo er rechtsgekrümmt ist.

**b)** Gib den Wendepunkt an.

#### Hinweis

Berechne $f''(x)$ und untersuche das Vorzeichen.

#### Lösungsweg

**a)** $f'(x) = 3x^2 - 6x$, $f''(x) = 6x - 6$.

| Bereich | $f''(x)$ | Krümmung |
|---|---|---|
| $x < 1$ | $-$ | rechts |
| $x > 1$ | $+$ | links |

**b)** Bei $x = 1$ wechselt $f''$ das Vorzeichen. $f(1) = 1 - 3 + 4 = 2$, also $W(1 \mid 2)$.

#### Ergebnis

**a)** rechtsgekrümmt für $x < 1$, linksgekrümmt für $x > 1$
**b)** $W(1 \mid 2)$

<!-- pruefen: x_W = 1 -->
<!-- pruefen: y_W = 2 -->

### Zwei Wendepunkte {#zwei .basis}

Bestimme die Wendepunkte des Graphen von $f(x) = x^4 - 6x^2$.

#### Hinweis

$f''(x) = 12x^2 - 12 = 12(x^2 - 1)$.

#### Lösungsweg

$f'(x) = 4x^3 - 12x$, $f''(x) = 12x^2 - 12$.

$12x^2 - 12 = 0$ ergibt $x = -1$ und $x = 1$. $f''$ ist eine nach oben offene Parabel: zwischen den Nullstellen negativ, außerhalb positiv. An beiden Stellen wechselt das Vorzeichen.

$f(-1) = 1 - 6 = -5$ und $f(1) = -5$.

```graph
f(x) = x^4 - 6x^2
x: -3 .. 3
y: -10 .. 4
punkte: W_1(-1|-5); W_2(1|-5)
```

#### Ergebnis

$W_1(-1 \mid -5)$ und $W_2(1 \mid -5)$

<!-- pruefen: x_W1 = -1 -->
<!-- pruefen: x_W2 = 1 -->
<!-- pruefen: y_W = -5 -->

### Sattelpunkt oder nicht? {#sattel .mittel}

**a)** Bestimme die Wendepunkte von $f(x) = x^4 - 4x^3$. Untersuche, ob einer davon ein Sattelpunkt ist.

**b)** Zeige, dass $g(x) = x^4$ keinen Wendepunkt hat, obwohl $g''(0) = 0$ ist.

#### Hinweis

a) $f''(x) = 12x^2 - 24x = 12x(x - 2)$. Für den Sattelpunkt: Ist an einer Wendestelle auch $f'(x) = 0$?

#### Lösungsweg

**a)** $f'(x) = 4x^3 - 12x^2$, $f''(x) = 12x(x - 2)$. Nullstellen $0$ und $2$, beide mit Vorzeichenwechsel (Parabel). $f(0) = 0$, $f(2) = 16 - 32 = -16$.

$f'(0) = 0$: Bei $W_1(0 \mid 0)$ ist die Tangente waagrecht – ein **Sattelpunkt**. $f'(2) = 32 - 48 = -16 \neq 0$: $W_2$ ist kein Sattelpunkt.

**b)** $g''(x) = 12x^2 \ge 0$ für alle $x$. Es gibt keinen Vorzeichenwechsel, der Graph ist überall linksgekrümmt. Bei $x = 0$ liegt ein Tiefpunkt, kein Wendepunkt.

```graph
f(x) = x^4 - 4x^3
x: -1,5 .. 4,5
y: -30 .. 10
punkte: W_1(0|0); W_2(2|-16)
```

#### Ergebnis

**a)** $W_1(0 \mid 0)$ ist ein Sattelpunkt, $W_2(2 \mid -16)$ ein Wendepunkt ohne waagrechte Tangente.
**b)** $g''(x) = 12x^2$ wechselt das Vorzeichen nicht – also kein Wendepunkt.

<!-- pruefen: x_W1 = 0 -->
<!-- pruefen: y_W1 = 0 -->
<!-- pruefen: x_W2 = 2 -->
<!-- pruefen: y_W2 = -16 -->
<!-- pruefen: sattel = ja -->
<!-- pruefen: wendepunkt_g = nein -->

### Wendetangente {#wendetangente .mittel}

Gegeben ist $f(x) = -x^3 + 3x^2 + 1$.

**a)** Bestimme den Wendepunkt.

**b)** Bestimme die Gleichung der Wendetangente.

**c)** Zeige, dass die Wendetangente durch den Ursprung geht.

#### Hinweis

$f''(x) = -6x + 6$.

#### Lösungsweg

**a)** $-6x + 6 = 0$ ergibt $x = 1$, mit Vorzeichenwechsel von $+$ nach $-$. $f(1) = -1 + 3 + 1 = 3$, also $W(1 \mid 3)$.

**b)** $f'(x) = -3x^2 + 6x$, $f'(1) = 3$:

$$t(x) = 3(x - 1) + 3 = 3x$$

**c)** $t(0) = 0$ ✓

#### Ergebnis

**a)** $W(1 \mid 3)$
**b)** $t(x) = 3x$
**c)** $t(0) = 0$

<!-- pruefen: x_W = 1 -->
<!-- pruefen: y_W = 3 -->
<!-- pruefen: m = 3 -->
<!-- pruefen: b = 0 -->

### Am Graphen von f' ablesen {#ableitungsgraph .mittel}

Abgebildet ist der Graph der **Ableitung** $f'$ einer Funktion $f$ mit $f'(x) = x^2 - 4x + 3$.

```graph
f'(x) = x^2 - 4x + 3
x: -0,5 .. 4,5
y: -1,5 .. 4
```

**a)** Gib die Extremstellen von $f$ an und entscheide, ob Hoch- oder Tiefpunkt.

**b)** Gib die Wendestelle von $f$ an und begründe am Graphen.

**c)** Gib an, wo der Graph von $f$ linksgekrümmt ist.

#### Hinweis

Extremstellen von $f$: Nullstellen von $f'$ mit Vorzeichenwechsel. Wendestellen von $f$: Extremstellen von $f'$. Linkskrümmung von $f$: Dort steigt $f'$.

#### Lösungsweg

**a)** $f'$ hat Nullstellen bei $x = 1$ und $x = 3$. Bei $1$ wechselt $f'$ von $+$ nach $-$: Hochpunkt. Bei $3$ von $-$ nach $+$: Tiefpunkt.

**b)** $f'$ hat bei $x = 2$ seinen Tiefpunkt (Scheitel). Dort hat $f$ eine Wendestelle.

**c)** $f'$ steigt für $x > 2$, also ist $f$ dort linksgekrümmt.

#### Ergebnis

**a)** Hochstelle $x = 1$, Tiefstelle $x = 3$
**b)** $x = 2$ (Tiefpunkt von $f'$)
**c)** für $x > 2$

<!-- pruefen: x_H = 1 -->
<!-- pruefen: x_T = 3 -->
<!-- pruefen: x_W = 2 -->

### Stärkster Zuwachs {#zuwachs .abi}

Die Zahl der Nutzer einer neuen App wird in den ersten 12 Wochen modelliert durch

$$N(t) = -t^3 + 12t^2$$

($t$ in Wochen, $N$ in Tausend).

**a)** Bestimme den Zeitpunkt, zu dem die Nutzerzahl am stärksten wächst, und die Wachstumsrate zu diesem Zeitpunkt.

**b)** Bestimme den Zeitpunkt der höchsten Nutzerzahl und diese Zahl.

**c)** Erkläre, warum der Zeitpunkt aus a) vor dem aus b) liegen muss.

#### Hinweis

Stärkstes Wachstum: Maximum von $N'$, also Wendestelle von $N$. Für b) auch die Ränder $t = 0$ und $t = 12$ prüfen.

#### Lösungsweg

**a)** $N'(t) = -3t^2 + 24t$, $N''(t) = -6t + 24$. $N''(t) = 0$ bei $t = 4$, Vorzeichenwechsel von $+$ nach $-$: $N'$ hat dort ein Maximum.

$N'(4) = -48 + 96 = 48$. Nach 4 Wochen wächst die Nutzerzahl am stärksten, um $48\,000$ pro Woche.

**b)** $N'(t) = -3t(t - 8) = 0$ bei $t = 0$ und $t = 8$. Bei $8$ wechselt $N'$ von $+$ nach $-$: Maximum.

$N(8) = -512 + 768 = 256$. Randwerte: $N(0) = 0$, $N(12) = 0$. Höchste Nutzerzahl: $256\,000$ nach 8 Wochen.

**c)** Bis zum Maximum wächst $N$. Das Wachstum ist erst stärker, dann schwächer, und bei $t = 8$ ist es null. Die Stelle des stärksten Wachstums liegt also davor.

```graph
N(t) = -t^3 + 12t^2
x: 0 .. 12,5
y: 0 .. 280
punkte: W(4|128); H(8|256)
achsen: t, N
```

#### Ergebnis

**a)** nach $4$ Wochen, Rate $48\,000$ Nutzer pro Woche
**b)** nach $8$ Wochen, $256\,000$ Nutzer
**c)** Das Wachstum nimmt nach $t = 4$ ab und ist bei $t = 8$ null.

<!-- pruefen: t_W = 4 -->
<!-- pruefen: rate = 48 -->
<!-- pruefen: t_max = 8 -->
<!-- pruefen: N_max = 256 -->

### Parameter aus dem Wendepunkt {#parameter .abi}

Der Graph von $f(x) = x^3 + ax^2 + bx$ hat den Wendepunkt $W(1 \mid -2)$.

**a)** Bestimme $a$ und $b$.

**b)** Bestimme die Steigung der Wendetangente.

#### Hinweis

Zwei Bedingungen: $f''(1) = 0$ und $f(1) = -2$.

#### Lösungsweg

**a)** $f''(x) = 6x + 2a$. $f''(1) = 6 + 2a = 0$ ergibt $a = -3$.

$f(1) = 1 - 3 + b = -2$ ergibt $b = 0$. Also $f(x) = x^3 - 3x^2$.

Probe: $f''(x) = 6x - 6$ wechselt bei $1$ das Vorzeichen ✓

**b)** $f'(x) = 3x^2 - 6x$, $f'(1) = -3$.

#### Ergebnis

**a)** $a = -3$, $b = 0$
**b)** $m = -3$

<!-- pruefen: a = -3 -->
<!-- pruefen: b = 0 -->
<!-- pruefen: m = -3 -->
