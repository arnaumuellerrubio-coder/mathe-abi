---
titel: Kurvendiskussion komplett
untertitel: Ganzrationale Funktionen Schritt für Schritt untersuchen
stichworte: Kurvendiskussion, Funktionsuntersuchung, ganzrationale Funktion, Polynom, Symmetrie, achsensymmetrisch, punktsymmetrisch, Verhalten im Unendlichen, Nullstellen, doppelte Nullstelle, Berührpunkt, Vielfachheit, faktorisierte Form, Linearfaktoren, Extrempunkte, Wendepunkte, Graph skizzieren, Q2.1
---

## Worum geht's {#worum}

Bei einer **Kurvendiskussion** untersuchst du eine Funktion so vollständig, dass du ihren Graphen ohne Wertetabelle skizzieren kannst. Du kennst alle Einzelteile schon – hier kommt es auf die **Reihenfolge** und den **Überblick** an.

Bei ganzrationalen Funktionen hilft die **faktorisierte Form** enorm: Aus $f(x) = x^2(x - 3)$ liest du die Nullstellen direkt ab und siehst sogar, wie der Graph sie durchläuft.

> **Typischer Fehler:** Beim Verhalten im Unendlichen nur auf den Grad schauen und das **Vorzeichen** des Leitkoeffizienten vergessen. $-x^3$ geht für $x \to \infty$ gegen $-\infty$, nicht gegen $+\infty$.

## Definitionen und Formeln {#formeln .formeln}

**Ablauf einer Kurvendiskussion:**

1. Symmetrie
2. Verhalten im Unendlichen
3. Nullstellen und Schnittpunkt mit der $y$-Achse
4. Extrempunkte
5. Wendepunkte
6. Graph skizzieren

**Symmetrie** bei ganzrationalen Funktionen:

- nur **gerade** Exponenten (auch $x^0$) → **achsensymmetrisch** zur $y$-Achse: $f(-x) = f(x)$
- nur **ungerade** Exponenten → **punktsymmetrisch** zum Ursprung: $f(-x) = -f(x)$
- gemischt → keine dieser Symmetrien

**Verhalten im Unendlichen:** Entscheidend ist nur der Summand mit der **höchsten Potenz** $a_n x^n$.

| Grad $n$ | $a_n$ | $x \to -\infty$ | $x \to +\infty$ |
|---|---|---|---|
| gerade | $> 0$ | $+\infty$ | $+\infty$ |
| gerade | $< 0$ | $-\infty$ | $-\infty$ |
| ungerade | $> 0$ | $-\infty$ | $+\infty$ |
| ungerade | $< 0$ | $+\infty$ | $-\infty$ |

**Vielfachheit einer Nullstelle** (aus der faktorisierten Form):

- **einfach** $(x - a)$: Der Graph **schneidet** die $x$-Achse (Vorzeichenwechsel).
- **doppelt** $(x - a)^2$: Der Graph **berührt** die $x$-Achse – dort liegt ein Extrempunkt.
- **dreifach** $(x - a)^3$: Der Graph schneidet die $x$-Achse waagrecht – ein Sattelpunkt.

## Beispiel: f(x) = x³ − 3x² {#beispiel .beispiel}

**1. Symmetrie:** Exponenten $3$ und $2$ gemischt – keine Symmetrie.

**2. Unendlich:** Grad $3$, Leitkoeffizient $1 > 0$: für $x \to -\infty$ geht $f(x) \to -\infty$, für $x \to \infty$ geht $f(x) \to \infty$.

**3. Nullstellen:** $f(x) = x^2(x - 3)$. Doppelte Nullstelle $x = 0$ (Berührpunkt), einfache Nullstelle $x = 3$. $y$-Achse: $f(0) = 0$.

**4. Extrempunkte:** $f'(x) = 3x^2 - 6x = 3x(x - 2)$.

| Bereich | $f'(x)$ | $f$ |
|---|---|---|
| $x < 0$ | $+$ | steigt |
| $0 < x < 2$ | $-$ | fällt |
| $x > 2$ | $+$ | steigt |

Hochpunkt $H(0 \mid 0)$, Tiefpunkt $T(2 \mid -4)$, denn $f(2) = 8 - 12 = -4$.

**5. Wendepunkt:** $f''(x) = 6x - 6$, Nullstelle $x = 1$ mit Vorzeichenwechsel. $f(1) = -2$, also $W(1 \mid -2)$.

**6. Graph:**

```graph
f(x) = x^3 - 3x^2
x: -1,5 .. 4
y: -5 .. 3
punkte: H(0|0); W(1|-2); T(2|-4); N(3|0)
```

<!-- pruefen: x_H = 0 -->
<!-- pruefen: y_H = 0 -->
<!-- pruefen: x_T = 2 -->
<!-- pruefen: y_T = -4 -->
<!-- pruefen: x_W = 1 -->
<!-- pruefen: y_W = -2 -->

## Aufgaben {#aufgaben}

### Symmetrie und Verhalten im Unendlichen {#symmetrie .basis}

Untersuche jeweils die Symmetrie und das Verhalten für $x \to \pm\infty$.

**a)** $f(x) = x^4 - 2x^2 + 1$
**b)** $g(x) = -2x^3 + 4x$
**c)** $h(x) = x^3 + x^2$

#### Hinweis

Schau nur auf die Exponenten (Symmetrie) und auf den Summand mit der höchsten Potenz (Unendlich).

#### Lösungsweg

**a)** Nur gerade Exponenten ($4$, $2$, $0$): achsensymmetrisch. Grad $4$, Leitkoeffizient $1 > 0$: für $x \to \pm\infty$ geht $f(x) \to +\infty$.

**b)** Nur ungerade Exponenten ($3$, $1$): punktsymmetrisch zum Ursprung. Grad $3$, Leitkoeffizient $-2 < 0$: für $x \to -\infty$ geht $g(x) \to +\infty$, für $x \to +\infty$ geht $g(x) \to -\infty$.

**c)** Exponenten $3$ und $2$ gemischt: keine Symmetrie. Grad $3$, Leitkoeffizient $1 > 0$: $x \to -\infty$: $-\infty$; $x \to +\infty$: $+\infty$.

#### Ergebnis

**a)** achsensymmetrisch; $\to +\infty$ auf beiden Seiten
**b)** punktsymmetrisch; links $+\infty$, rechts $-\infty$
**c)** keine Symmetrie; links $-\infty$, rechts $+\infty$

<!-- pruefen: a_achsensymmetrisch = ja -->
<!-- pruefen: b_punktsymmetrisch = ja -->
<!-- pruefen: c_symmetrisch = nein -->

### Nullstellen aus der faktorisierten Form {#faktorisiert .basis}

Gegeben ist $f(x) = -(x + 1)(x - 2)^2$.

**a)** Gib die Nullstellen mit ihrer Vielfachheit an und beschreibe, wie der Graph dort verläuft.

**b)** Bestimme den Schnittpunkt mit der $y$-Achse.

**c)** Gib das Verhalten im Unendlichen an.

#### Hinweis

Ausmultipliziert beginnt $f$ mit $-x^3$.

#### Lösungsweg

**a)** $x = -1$ ist einfach: Der Graph schneidet die $x$-Achse. $x = 2$ ist doppelt: Der Graph berührt die $x$-Achse, dort liegt ein Extrempunkt.

**b)** $f(0) = -(1) \cdot (-2)^2 = -4$, also $S_y(0 \mid -4)$.

**c)** Leitterm $-x^3$: für $x \to -\infty$ geht $f(x) \to +\infty$, für $x \to +\infty$ geht $f(x) \to -\infty$.

```graph
f(x) = -(x + 1)(x - 2)^2
x: -2 .. 3,5
y: -6 .. 6
punkte: (-1|0); (2|0); (0|-4)
```

#### Ergebnis

**a)** $x = -1$ einfach (Schnittpunkt), $x = 2$ doppelt (Berührpunkt)
**b)** $S_y(0 \mid -4)$
**c)** links $+\infty$, rechts $-\infty$

<!-- pruefen: n1 = -1 -->
<!-- pruefen: n2 = 2 -->
<!-- pruefen: y0 = -4 -->

### Funktion dritten Grades {#dritter-grad .mittel}

Führe eine vollständige Kurvendiskussion für $f(x) = -x^3 + 3x + 2$ durch. Tipp: $f(x) = -(x + 1)^2(x - 2)$.

#### Hinweis

$f'(x) = -3x^2 + 3 = -3(x - 1)(x + 1)$ und $f''(x) = -6x$.

#### Lösungsweg

**Symmetrie:** Exponenten $3$, $1$, $0$ gemischt – keine Symmetrie zum Ursprung. (Der Graph ist aber punktsymmetrisch zu seinem Wendepunkt, das gilt für jede Funktion 3. Grades.)

**Unendlich:** Leitterm $-x^3$: links $+\infty$, rechts $-\infty$.

**Nullstellen:** $x = -1$ (doppelt, Berührpunkt) und $x = 2$ (einfach). $f(0) = 2$.

**Extrempunkte:** $f'(x) = -3(x - 1)(x + 1)$. Bei $-1$ wechselt $f'$ von $-$ nach $+$: Tiefpunkt $T(-1 \mid 0)$. Bei $1$ von $+$ nach $-$: Hochpunkt $H(1 \mid 4)$, denn $f(1) = -1 + 3 + 2 = 4$.

**Wendepunkt:** $f''(x) = -6x$ wechselt bei $0$ das Vorzeichen: $W(0 \mid 2)$.

```graph
f(x) = -x^3 + 3x + 2
x: -2,5 .. 3
y: -3 .. 6
punkte: T(-1|0); W(0|2); H(1|4); N(2|0)
```

#### Ergebnis

Keine Symmetrie zum Ursprung; links $+\infty$, rechts $-\infty$; Nullstellen $-1$ (doppelt) und $2$; $T(-1 \mid 0)$, $H(1 \mid 4)$, $W(0 \mid 2)$

<!-- pruefen: x_T = -1 -->
<!-- pruefen: y_T = 0 -->
<!-- pruefen: x_H = 1 -->
<!-- pruefen: y_H = 4 -->
<!-- pruefen: x_W = 0 -->
<!-- pruefen: y_W = 2 -->

### Funktion vierten Grades {#vierter-grad .mittel}

Führe eine vollständige Kurvendiskussion für $f(x) = \frac{1}{4}x^4 - 2x^2$ durch. Gib nicht ganzzahlige Werte auf drei Nachkommastellen an.

#### Hinweis

Achsensymmetrie spart Arbeit: Was rechts gilt, gilt gespiegelt auch links. Für die Nullstellen $x^2$ ausklammern.

#### Lösungsweg

**Symmetrie:** nur gerade Exponenten – achsensymmetrisch zur $y$-Achse.

**Unendlich:** Leitterm $\frac{1}{4}x^4$: auf beiden Seiten $+\infty$.

**Nullstellen:** $\frac{1}{4}x^2(x^2 - 8) = 0$ ergibt $x = 0$ (doppelt) und $x = \pm\sqrt{8} = \pm 2\sqrt{2} \approx \pm 2{,}828$.

**Extrempunkte:** $f'(x) = x^3 - 4x = x(x - 2)(x + 2)$.

| Bereich | $f'(x)$ |
|---|---|
| $x < -2$ | $-$ |
| $-2 < x < 0$ | $+$ |
| $0 < x < 2$ | $-$ |
| $x > 2$ | $+$ |

$T_1(-2 \mid -4)$, $H(0 \mid 0)$, $T_2(2 \mid -4)$, denn $f(2) = 4 - 8 = -4$.

**Wendepunkte:** $f''(x) = 3x^2 - 4 = 0$ ergibt $x = \pm\frac{2}{\sqrt{3}} \approx \pm 1{,}155$, beide mit Vorzeichenwechsel. Mit $x^2 = \frac{4}{3}$:

$$\begin{aligned} f &= \tfrac{1}{4} \cdot \tfrac{16}{9} - 2 \cdot \tfrac{4}{3} \\ &= \tfrac{4}{9} - \tfrac{24}{9} = -\tfrac{20}{9} \approx -2{,}222 \end{aligned}$$

```graph
f(x) = 0,25x^4 - 2x^2
x: -3,5 .. 3,5
y: -5 .. 3
punkte: T_1(-2|-4); H(0|0); T_2(2|-4); (-1,155|-2,222); (1,155|-2,222)
```

#### Ergebnis

Achsensymmetrisch; beidseitig $+\infty$; Nullstellen $0$ (doppelt) und $\pm 2{,}828$; $T_{1,2}(\pm 2 \mid -4)$, $H(0 \mid 0)$; $W_{1,2}\left(\pm 1{,}155 \mid -\frac{20}{9}\right)$

<!-- pruefen: nullstelle = 2,828 -->
<!-- pruefen: x_T = 2 -->
<!-- pruefen: y_T = -4 -->
<!-- pruefen: x_W = 1,155 -->
<!-- pruefen: y_W = -20/9 -->

### Erdwall für eine Bike-Strecke {#erdwall .abi}

Das Profil eines Erdwalls vom Fuß bis zur Kuppe wird beschrieben durch

$$h(x) = -\frac{1}{1000}x^3 + \frac{3}{100}x^2, \qquad 0 \le x \le 20$$

($x$ und $h$ in Metern).

**a)** Zeige, dass die Kuppe bei $x = 20$ liegt, und berechne ihre Höhe.

**b)** Bestimme die Stelle, an der der Anstieg am steilsten ist, und die Steigung dort in Prozent.

**c)** Berechne den Steigungswinkel an dieser Stelle.

**d)** Für Anfänger soll die Steigung höchstens $25\,\%$ betragen. Beurteile, ob der Wall dafür geeignet ist.

#### Hinweis

Steilste Stelle: Maximum von $h'$, also Wendestelle von $h$. Winkel: $\tan(\alpha) = m$.

#### Lösungsweg

**a)**

$$\begin{aligned} h'(x) &= -\tfrac{3}{1000}x^2 + \tfrac{6}{100}x \\ &= \tfrac{3}{1000}x(20 - x) \end{aligned}$$

$h'(20) = 0$, und für $0 < x < 20$ ist $h'(x) > 0$: Der Wall steigt bis $x = 20$. $h(20) = -8 + 12 = 4$. Die Kuppe ist $4\,\text{m}$ hoch.

**b)** $h''(x) = -\frac{6}{1000}x + \frac{6}{100} = 0$ ergibt $x = 10$, mit Vorzeichenwechsel von $+$ nach $-$: Maximum von $h'$.

$h'(10) = -0{,}3 + 0{,}6 = 0{,}3$, also $30\,\%$. (An den Rändern ist $h'(0) = h'(20) = 0$.)

**c)** $\tan(\alpha) = 0{,}3$ ergibt $\alpha \approx 16{,}70°$.

**d)** Die größte Steigung ist $30\,\% > 25\,\%$. Der Wall ist für Anfänger **nicht** geeignet.

```graph
h(x) = -0,001x^3 + 0,03x^2
x: 0 .. 21
y: 0 .. 5
punkte: W(10|2); K(20|4)
```

#### Ergebnis

**a)** Kuppe bei $x = 20$, Höhe $4\,\text{m}$
**b)** bei $x = 10$, Steigung $0{,}3 = 30\,\%$
**c)** $\alpha \approx 16{,}70°$
**d)** Nein, die Steigung erreicht $30\,\%$.

<!-- pruefen: x_K = 20 -->
<!-- pruefen: h_K = 4 -->
<!-- pruefen: x_steil = 10 -->
<!-- pruefen: m = 0,3 -->
<!-- pruefen: winkel = 16,70 -->
<!-- pruefen: geeignet = nein -->
