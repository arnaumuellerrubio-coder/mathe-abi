---
titel: Änderungsrate und Ableitung
untertitel: Mittlere und lokale Änderungsrate, Differenzenquotient, Tangente und Ableitungsgraph
stichworte: Änderungsrate, mittlere Änderungsrate, lokale Änderungsrate, momentane Änderungsrate, Differenzenquotient, Differentialquotient, h-Methode, Sekante, Sekantensteigung, Tangente, Tangentengleichung, Tangentensteigung, Ableitung, Ableitungsgraph, grafisch ableiten, Geschwindigkeit, Grundlagen, E-Phase
---

## Worum geht's {#worum}

Wie schnell ändert sich eine Größe? Diese Frage steckt hinter fast allen Analysis-Aufgaben.

- Die **mittlere Änderungsrate** beschreibt die durchschnittliche Änderung auf einem **Intervall** – zum Beispiel die Durchschnittsgeschwindigkeit auf einer Fahrt. Geometrisch ist sie die Steigung der **Sekante** durch zwei Punkte des Graphen.
- Die **lokale (momentane) Änderungsrate** beschreibt die Änderung **in einem Punkt** – wie der Tacho im Auto. Geometrisch ist sie die Steigung der **Tangente**. Man nennt sie die **Ableitung** $f'(x_0)$.

Man erhält die lokale Änderungsrate, indem man das Intervall immer kleiner macht: Die Sekante dreht sich dabei in die Tangente.

> **Typischer Fehler:** Bei der mittleren Änderungsrate die Funktionswerte durch die $x$-Werte teilen statt durch den **Abstand** der $x$-Werte. Es heißt $\frac{f(b) - f(a)}{b - a}$ – oben **und** unten eine Differenz.

## Definitionen und Formeln {#formeln .formeln}

**Mittlere Änderungsrate** (Differenzenquotient, Sekantensteigung) auf $[a;\ b]$:

$$m = \frac{f(b) - f(a)}{b - a}$$

**Lokale Änderungsrate** (Differentialquotient, Tangentensteigung) bei $x_0$:

$$f'(x_0) = \lim_{h \to 0} \frac{f(x_0 + h) - f(x_0)}{h}$$

**h-Methode:** Differenzenquotient mit $h$ aufstellen, vereinfachen, $h$ kürzen, dann $h \to 0$.

**Tangente** an den Graphen von $f$ im Punkt $P(x_0 \mid f(x_0))$:

$$t(x) = f'(x_0) \cdot (x - x_0) + f(x_0)$$

**Graphisch ableiten** – was der Graph von $f$ über $f'$ verrät:

| Graph von $f$ | Graph von $f'$ |
|---|---|
| steigt | liegt über der $x$-Achse |
| fällt | liegt unter der $x$-Achse |
| waagrechte Tangente (Hoch-/Tiefpunkt) | Nullstelle |
| steilste Stelle (Wendepunkt) | Hoch- oder Tiefpunkt |

## Beispiel: Von der Sekante zur Tangente {#beispiel .beispiel}

**Aufgabe:** Gegeben ist $f(x) = x^2$.

a) Berechne die mittlere Änderungsrate auf $[1;\ 3]$.

b) Bestimme mit der h-Methode die lokale Änderungsrate bei $x_0 = 2$ und die Tangente.

**a)**

$$m = \frac{f(3) - f(1)}{3 - 1} = \frac{9 - 1}{2} = 4$$

**b)**

$$\begin{aligned} \frac{f(2 + h) - f(2)}{h} &= \frac{4 + 4h + h^2 - 4}{h} \\ &= \frac{4h + h^2}{h} = 4 + h \end{aligned}$$

Für $h \to 0$: $f'(2) = 4$.

**Tangente:** $f(2) = 4$, also

$$t(x) = 4(x - 2) + 4 = 4x - 4$$

```graph
f(x) = x^2
s(x) = 4x - 3 | gestrichelt
t(x) = 4x - 4
x: -0,5 .. 3,5
y: -1 .. 10
punkte: (1|1); (3|9); P(2|4)
```

Gestrichelt: die Sekante durch $(1 \mid 1)$ und $(3 \mid 9)$. Sie ist hier zufällig parallel zur Tangente in $P$.

<!-- pruefen: m = 4 -->
<!-- pruefen: f_strich_2 = 4 -->
<!-- pruefen: b = -4 -->

## Aufgaben {#aufgaben}

### Mittlere Änderungsrate {#mittlere .basis}

**a)** Berechne die mittlere Änderungsrate von $f(x) = 0{,}5x^3 - x$ auf den Intervallen $[0;\ 2]$ und $[-2;\ 2]$.

**b)** Der Wasserstand eines Flusses wird gemessen:

| Uhrzeit | Wasserstand |
|---|---|
| 6 Uhr | 120 cm |
| 12 Uhr | 150 cm |
| 15 Uhr | 144 cm |

Berechne die mittlere Änderungsrate zwischen 6 und 12 Uhr und zwischen 12 und 15 Uhr. Gib die Einheit an.

#### Hinweis

Erst die beiden Funktionswerte berechnen, dann Differenz durch Differenz.

#### Lösungsweg

**a)** $f(0) = 0$, $f(2) = 4 - 2 = 2$, $f(-2) = -4 + 2 = -2$.

$$m_1 = \frac{2 - 0}{2 - 0} = 1, \qquad m_2 = \frac{2 - (-2)}{2 - (-2)} = 1$$

**b)** 6 bis 12 Uhr: $\frac{150 - 120}{6} = 5\,\frac{\text{cm}}{\text{h}}$.

12 bis 15 Uhr: $\frac{144 - 150}{3} = -2\,\frac{\text{cm}}{\text{h}}$. Das Minus bedeutet: Der Wasserstand sinkt.

#### Ergebnis

**a)** jeweils $1$ **b)** $5\,\frac{\text{cm}}{\text{h}}$ und $-2\,\frac{\text{cm}}{\text{h}}$

<!-- pruefen: m1 = 1 -->
<!-- pruefen: m2 = 1 -->
<!-- pruefen: wasser1 = 5 -->
<!-- pruefen: wasser2 = -2 -->

### h-Methode {#h-methode .basis}

Bestimme mit der h-Methode die Ableitung von $f(x) = 3x^2$ an der Stelle $x_0 = 1$.

#### Hinweis

$f(1 + h) = 3(1 + h)^2 = 3 + 6h + 3h^2$.

#### Lösungsweg

$$\begin{aligned} \frac{f(1 + h) - f(1)}{h} &= \frac{3 + 6h + 3h^2 - 3}{h} \\ &= \frac{6h + 3h^2}{h} = 6 + 3h \end{aligned}$$

Für $h \to 0$: $f'(1) = 6$.

#### Ergebnis

$f'(1) = 6$

<!-- pruefen: f_strich_1 = 6 -->

### Tangentengleichung {#tangente .basis}

Bestimme die Gleichung der Tangente an den Graphen von $f(x) = x^3 - 2x$ im Punkt $P(1 \mid f(1))$.

#### Hinweis

$f'(x) = 3x^2 - 2$. Dann $t(x) = f'(1)(x - 1) + f(1)$.

#### Lösungsweg

$f(1) = 1 - 2 = -1$ und $f'(1) = 3 - 2 = 1$.

$$t(x) = 1 \cdot (x - 1) - 1 = x - 2$$

#### Ergebnis

$t(x) = x - 2$

<!-- pruefen: m = 1 -->
<!-- pruefen: b = -2 -->

### Parallele Tangente {#parallel .mittel}

Gegeben ist $f(x) = x^2 - 4x + 3$.

**a)** An welcher Stelle hat der Graph die Steigung $2$?

**b)** Bestimme die Gleichung der Tangente, die parallel zur Geraden $y = 2x + 1$ verläuft.

**c)** Wo hat der Graph eine waagrechte Tangente?

#### Hinweis

Parallel heißt: gleiche Steigung. $f'(x) = 2x - 4$.

#### Lösungsweg

**a)** $2x - 4 = 2$ ergibt $x = 3$.

**b)** $f(3) = 9 - 12 + 3 = 0$:

$$t(x) = 2(x - 3) + 0 = 2x - 6$$

**c)** $2x - 4 = 0$ ergibt $x = 2$. $f(2) = -1$: waagrechte Tangente im Scheitelpunkt $(2 \mid -1)$.

#### Ergebnis

**a)** $x = 3$ **b)** $t(x) = 2x - 6$ **c)** bei $x = 2$, im Punkt $(2 \mid -1)$

<!-- pruefen: x_2 = 3 -->
<!-- pruefen: b = -6 -->
<!-- pruefen: x_waagrecht = 2 -->
<!-- pruefen: y_waagrecht = -1 -->

### Ableitungsgraph skizzieren {#ableitungsgraph .mittel}

Die Abbildung zeigt den Graphen von $f(x) = x^3 - 3x$.

```graph
f(x) = x^3 - 3x
x: -2,5 .. 2,5
y: -4 .. 4
punkte: H(-1|2); T(1|-2)
```

**a)** Lies ab, wo der Graph von $f'$ Nullstellen hat und wo $f'$ negativ ist.

**b)** An welcher Stelle ist der Graph von $f$ am steilsten fallend? Was bedeutet das für $f'$?

**c)** Skizziere den Graphen von $f'$ und überprüfe mit $f'(x) = 3x^2 - 3$.

#### Hinweis

Hoch- und Tiefpunkt von $f$ werden zu Nullstellen von $f'$. Wo $f$ fällt, liegt $f'$ unter der $x$-Achse.

#### Lösungsweg

**a)** Waagrechte Tangenten bei $x = -1$ und $x = 1$: Dort hat $f'$ Nullstellen. Zwischen $-1$ und $1$ fällt $f$, also ist $f'$ dort negativ.

**b)** Am steilsten fällt $f$ bei $x = 0$ (Wendepunkt). Dort hat $f'$ seinen Tiefpunkt: $f'(0) = -3$.

**c)** Der Graph von $f'$ ist eine nach oben offene Parabel mit Nullstellen bei $\pm 1$ und Scheitel $(0 \mid -3)$:

```graph
f(x) = 3x^2 - 3
x: -2,5 .. 2,5
y: -4 .. 6
punkte: (-1|0); (1|0); (0|-3)
```

#### Ergebnis

**a)** Nullstellen bei $x = -1$ und $x = 1$, negativ für $-1 < x < 1$ **b)** bei $x = 0$; $f'$ hat dort den Tiefpunkt mit $f'(0) = -3$ **c)** Parabel mit Scheitel $(0 \mid -3)$

<!-- pruefen: null1 = -1 -->
<!-- pruefen: null2 = 1 -->
<!-- pruefen: min_fstrich = -3 -->

### Ballwurf {#ballwurf .abi}

Ein Ball wird senkrecht nach oben geworfen. Seine Höhe über dem Abwurfpunkt ist $h(t) = 20t - 5t^2$ ($t$ in Sekunden, $h$ in Metern).

**a)** Berechne die mittlere Geschwindigkeit in den ersten 2 Sekunden.

**b)** Bestimme die momentane Geschwindigkeit nach 1 Sekunde und nach 3 Sekunden. Deute das Vorzeichen.

**c)** Wann ist der Ball am höchsten Punkt? Wie hoch ist er dort?

**d)** Mit welcher Geschwindigkeit kommt der Ball wieder am Abwurfpunkt an?

#### Hinweis

Die Geschwindigkeit ist die Änderungsrate der Höhe: $v(t) = h'(t) = 20 - 10t$. Am höchsten Punkt ist $v = 0$.

#### Lösungsweg

**a)** $h(2) = 40 - 20 = 20$:

$$\bar{v} = \frac{20 - 0}{2 - 0} = 10\,\tfrac{\text{m}}{\text{s}}$$

**b)** $v(1) = 20 - 10 = 10\,\frac{\text{m}}{\text{s}}$ (der Ball steigt).

$v(3) = 20 - 30 = -10\,\frac{\text{m}}{\text{s}}$ (der Ball fällt).

**c)** $20 - 10t = 0$ ergibt $t = 2$. $h(2) = 20$ m.

**d)** $h(t) = 5t(4 - t) = 0$ ergibt $t = 4$. $v(4) = 20 - 40 = -20\,\frac{\text{m}}{\text{s}}$ – also mit $20\,\frac{\text{m}}{\text{s}}$ nach unten, genauso schnell wie beim Abwurf.

#### Ergebnis

**a)** $10\,\frac{\text{m}}{\text{s}}$ **b)** $10\,\frac{\text{m}}{\text{s}}$ (steigt) und $-10\,\frac{\text{m}}{\text{s}}$ (fällt) **c)** nach $2$ s in $20$ m Höhe **d)** $-20\,\frac{\text{m}}{\text{s}}$

<!-- pruefen: v_mittel = 10 -->
<!-- pruefen: v3 = -10 -->
<!-- pruefen: t_max = 2 -->
<!-- pruefen: h_max = 20 -->
<!-- pruefen: v_ende = -20 -->
