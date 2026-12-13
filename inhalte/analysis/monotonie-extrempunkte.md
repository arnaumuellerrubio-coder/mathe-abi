---
titel: Monotonie und Extrempunkte
untertitel: Wo ein Graph steigt, fällt und seine Hoch- und Tiefpunkte hat
stichworte: Monotonie, monoton steigend, monoton fallend, Extrempunkt, Extremstelle, Hochpunkt, Tiefpunkt, Maximum, Minimum, notwendige Bedingung, hinreichende Bedingung, Vorzeichenwechsel, Vorzeichentabelle, Sattelpunkt, Terrassenpunkt, Kurvendiskussion, Ableitung
---

## Worum geht's {#worum}

Die Ableitung $f'(x)$ gibt die **Steigung** des Graphen an der Stelle $x$ an. Daraus kann man ablesen, wie der Graph verläuft:

- Ist $f'(x) > 0$, **steigt** der Graph.
- Ist $f'(x) < 0$, **fällt** der Graph.
- Ist $f'(x) = 0$, hat der Graph dort eine **waagrechte Tangente**.

Ein **Hochpunkt** ist eine Stelle, an der der Graph erst steigt und dann fällt. Bei einem **Tiefpunkt** ist es umgekehrt. Genau dort wechselt $f'$ das Vorzeichen, und deshalb ist dort $f'(x) = 0$.

**Wann brauchst du das?**

- In jeder Kurvendiskussion: „Bestimme die Extrempunkte“, „Untersuche das Monotonieverhalten“.
- In Anwendungsaufgaben: „Wann ist die Temperatur am höchsten?“, „Wann ist der Gewinn maximal?“, „In welchem Zeitraum nimmt der Wasserstand ab?“
- Wenn nach der **stärksten Zunahme** gefragt ist: Dann suchst du den Hochpunkt von $f'$, also wendest du dasselbe Verfahren auf $f'$ an.

> **Typischer Fehler:** $f'(x_0) = 0$ heißt noch *nicht*, dass bei $x_0$ ein Extrempunkt liegt. Es kann auch ein **Sattelpunkt** sein (waagrechte Tangente, aber kein Vorzeichenwechsel von $f'$). Darum braucht man immer die hinreichende Bedingung.

**Extremstelle oder Extrempunkt?** Die *Extremstelle* ist nur der $x$-Wert, zum Beispiel $x = 1$. Der *Extrempunkt* hat beide Koordinaten, zum Beispiel $H(1 \mid 5)$. Den $y$-Wert bekommst du, indem du die Stelle in $f$ einsetzt, **nicht** in $f'$.

## Definitionen und Formeln {#formeln .formeln}

**Monotoniesatz:** Ist $f'(x) > 0$ für alle $x$ in einem Intervall, so ist $f$ dort *streng monoton steigend*. Ist $f'(x) < 0$, so ist $f$ dort *streng monoton fallend*.

**Notwendige Bedingung** für eine Extremstelle bei $x_0$:

$$f'(x_0) = 0$$

**Hinreichende Bedingung, Version 1 (Vorzeichenwechsel):** Es gilt $f'(x_0) = 0$, und

- $f'$ wechselt bei $x_0$ von $+$ nach $-$ $\;\Rightarrow\;$ **Hochpunkt**
- $f'$ wechselt bei $x_0$ von $-$ nach $+$ $\;\Rightarrow\;$ **Tiefpunkt**
- kein Vorzeichenwechsel $\;\Rightarrow\;$ kein Extrempunkt (Sattelpunkt)

**Hinreichende Bedingung, Version 2 (zweite Ableitung):** Es gilt $f'(x_0) = 0$, und

- $f''(x_0) < 0$ $\;\Rightarrow\;$ **Hochpunkt** (Graph ist rechtsgekrümmt)
- $f''(x_0) > 0$ $\;\Rightarrow\;$ **Tiefpunkt** (Graph ist linksgekrümmt)
- $f''(x_0) = 0$ $\;\Rightarrow\;$ keine Aussage möglich, dann Version 1 nehmen

**Vorgehen in vier Schritten:**

1. $f'(x)$ (und gegebenenfalls $f''(x)$) bestimmen.
2. $f'(x) = 0$ lösen: Das sind die Kandidaten.
3. Für jeden Kandidaten prüfen: Vorzeichenwechsel von $f'$ oder Vorzeichen von $f''$.
4. $y$-Wert berechnen: $x_0$ in $f$ einsetzen.

**Faktorisieren hilft:** Steht $f'$ als Produkt da, zum Beispiel $f'(x) = 3(x-1)(x-3)$, liest du die Nullstellen direkt ab. Das Vorzeichen in jedem Bereich bekommst du, indem du die Vorzeichen der Faktoren multiplizierst.

**Globales Maximum:** Ist $f$ nur auf einem Intervall $[a;b]$ definiert, kann der größte Wert auch am **Rand** liegen. Vergleiche dann die Hochpunkte mit $f(a)$ und $f(b)$.

## Beispiel: eine Funktion dritten Grades {#beispiel .beispiel}

**Aufgabe:** Untersuche $f(x) = x^3 - 6x^2 + 9x + 1$ auf Monotonie und Extrempunkte.

**Schritt 1: Ableitungen.** Leite Summand für Summand mit der Potenzregel ab:

$$\begin{aligned} f'(x) &= 3x^2 - 12x + 9 \\ f''(x) &= 6x - 12 \end{aligned}$$

**Schritt 2: Notwendige Bedingung.** Klammere zuerst 3 aus, dann bleibt eine quadratische Gleichung:

$$\begin{aligned} 3x^2 - 12x + 9 &= 0 \quad \mid :3 \\ x^2 - 4x + 3 &= 0 \end{aligned}$$

Mit der $pq$-Formel (oder weil $1 \cdot 3 = 3$ und $1 + 3 = 4$):

$$x_1 = 1 \qquad x_2 = 3$$

Also ist $f'(x) = 3(x-1)(x-3)$.

**Schritt 3: Hinreichende Bedingung.** In einer Vorzeichentabelle setzt du Testwerte zwischen den Nullstellen ein, zum Beispiel $f'(0) = 9$, $f'(2) = -3$ und $f'(4) = 9$:

| $x$ | $f'(x)$ | $f$ |
|---|---|---|
| $x < 1$ | $+$ | steigt ↗ |
| $1$ | $0$ | Hochpunkt |
| $1 < x < 3$ | $-$ | fällt ↘ |
| $3$ | $0$ | Tiefpunkt |
| $x > 3$ | $+$ | steigt ↗ |

Mit der zweiten Ableitung geht es genauso: $f''(1) = -6 < 0$ ergibt einen Hochpunkt, $f''(3) = 6 > 0$ einen Tiefpunkt.

**Schritt 4: $y$-Werte.** Setze die Stellen in $f$ ein:

$$\begin{aligned} f(1) &= 1 - 6 + 9 + 1 = 5 \\ f(3) &= 27 - 54 + 27 + 1 = 1 \end{aligned}$$

**Ergebnis:** Hochpunkt $H(1 \mid 5)$, Tiefpunkt $T(3 \mid 1)$. Der Graph ist streng monoton steigend für $x \le 1$, streng monoton fallend für $1 \le x \le 3$ und wieder steigend für $x \ge 3$.

Im Bild siehst du: Genau dort, wo der Graph von $f'$ (gestrichelt) die $x$-Achse schneidet, hat $f$ seine Extrempunkte.

```graph
f(x) = x^3 - 6x^2 + 9x + 1
f'(x) = 3x^2 - 12x + 9 | gestrichelt
x: -0,5 .. 4,5
y: -4 .. 7
punkte: H(1|5); T(3|1)
```

<!-- pruefen: x_H = 1 -->
<!-- pruefen: y_H = 5 -->
<!-- pruefen: x_T = 3 -->
<!-- pruefen: y_T = 1 -->

## Aufgaben {#aufgaben}

### Scheitelpunkt einer Parabel {#parabel .basis}

Gegeben ist $f(x) = 2x^2 - 8x + 3$.

**a)** Bestimme den Extrempunkt von $f$ mithilfe der Ableitung und entscheide, ob es ein Hoch- oder Tiefpunkt ist.

**b)** Gib an, in welchem Bereich $f$ streng monoton fallend ist.

#### Hinweis

Leite ab und setze $f'(x) = 0$. Ob Hoch- oder Tiefpunkt, siehst du an $f''$ oder einfach daran, dass die Parabel nach oben geöffnet ist.

#### Lösungsweg

**a)** $f'(x) = 4x - 8$ und $f''(x) = 4$.

$$4x - 8 = 0 \quad\Rightarrow\quad x = 2$$

$f''(2) = 4 > 0$, also liegt ein **Tiefpunkt** vor. Der $y$-Wert:

$$f(2) = 2 \cdot 4 - 16 + 3 = -5$$

**b)** Für $x < 2$ ist $f'(x) = 4x - 8 < 0$. Also fällt $f$ für $x \le 2$ und steigt für $x \ge 2$.

#### Ergebnis

**a)** Tiefpunkt $T(2 \mid -5)$
**b)** $f$ ist streng monoton fallend für $x \le 2$.

<!-- pruefen: x_T = 2 -->
<!-- pruefen: y_T = -5 -->

### Monotonie am Graphen der Ableitung ablesen {#graph-ableitung .basis}

Das Bild zeigt den Graphen der **Ableitung** $f'$ einer Funktion $f$, nicht den Graphen von $f$ selbst.

```graph
f'(x) = 0,5(x+2)(x-1)(x-3)
x: -3 .. 4
y: -6 .. 6
```

**a)** Gib die Intervalle an, in denen $f$ streng monoton steigend bzw. fallend ist.

**b)** Gib die Extremstellen von $f$ an und entscheide jeweils, ob ein Hoch- oder Tiefpunkt vorliegt.

#### Hinweis

Wo der Graph von $f'$ **oberhalb** der $x$-Achse liegt, ist $f' > 0$ und $f$ steigt. Wo er **unterhalb** liegt, fällt $f$. Die Extremstellen von $f$ sind die Nullstellen von $f'$ *mit* Vorzeichenwechsel.

#### Lösungsweg

Der Graph von $f'$ schneidet die $x$-Achse bei $x = -2$, $x = 1$ und $x = 3$, jeweils mit Vorzeichenwechsel.

| $x$ | $f'(x)$ | $f$ |
|---|---|---|
| $x < -2$ | $-$ | fällt |
| $-2$ | $0$ | Tiefpunkt |
| $-2 < x < 1$ | $+$ | steigt |
| $1$ | $0$ | Hochpunkt |
| $1 < x < 3$ | $-$ | fällt |
| $3$ | $0$ | Tiefpunkt |
| $x > 3$ | $+$ | steigt |

Bei $x = -2$ wechselt $f'$ von $-$ nach $+$, also liegt dort ein Tiefpunkt. Bei $x = 1$ wechselt $f'$ von $+$ nach $-$: Hochpunkt. Bei $x = 3$ wieder von $-$ nach $+$: Tiefpunkt.

> Achtung: Der Hochpunkt von $f'$ (bei etwa $x \approx -0{,}8$) ist **kein** Extrempunkt von $f$. Dort steigt $f$ nur am stärksten.

#### Ergebnis

**a)** $f$ fällt für $x \le -2$ und für $1 \le x \le 3$. $f$ steigt für $-2 \le x \le 1$ und für $x \ge 3$.
**b)** Tiefstellen bei $x = -2$ und $x = 3$, Hochstelle bei $x = 1$.

<!-- pruefen: x_T1 = -2 -->
<!-- pruefen: x_H = 1 -->
<!-- pruefen: x_T2 = 3 -->

### Funktion dritten Grades {#dritter-grad .mittel}

Gegeben ist $f(x) = -x^3 + 3x$.

**a)** Bestimme die Extrempunkte des Graphen von $f$.

**b)** Untersuche $f$ auf Monotonie.

**c)** Begründe ohne Rechnung, warum die beiden Extrempunkte symmetrisch zum Ursprung liegen.

#### Hinweis

$f'(x) = -3x^2 + 3$. Klammere $-3$ aus und nutze die dritte binomische Formel: $x^2 - 1 = (x-1)(x+1)$.

#### Hinweis

Für c): Im Funktionsterm kommen nur **ungerade** Potenzen von $x$ vor.

#### Lösungsweg

**a)** Ableitungen: $f'(x) = -3x^2 + 3 = -3(x-1)(x+1)$ und $f''(x) = -6x$.

$f'(x) = 0$ ergibt $x_1 = -1$ und $x_2 = 1$.

- $f''(-1) = 6 > 0$: Tiefpunkt, $f(-1) = -(-1) + 3 \cdot (-1) = 1 - 3 = -2$
- $f''(1) = -6 < 0$: Hochpunkt, $f(1) = -1 + 3 = 2$

**b)** Testwerte: $f'(-2) = -9$, $f'(0) = 3$, $f'(2) = -9$.

| $x$ | $f'(x)$ | $f$ |
|---|---|---|
| $x < -1$ | $-$ | fällt |
| $-1 < x < 1$ | $+$ | steigt |
| $x > 1$ | $-$ | fällt |

**c)** Es kommen nur ungerade Potenzen vor, also ist $f(-x) = -f(x)$. Der Graph ist punktsymmetrisch zum Ursprung, und mit $H(1 \mid 2)$ liegt auch $(-1 \mid -2)$ auf dem Graphen, gespiegelt am Ursprung.

```graph
f(x) = -x^3 + 3x
x: -2,5 .. 2,5
y: -3 .. 3
punkte: T(-1|-2); H(1|2)
```

#### Ergebnis

**a)** Tiefpunkt $T(-1 \mid -2)$, Hochpunkt $H(1 \mid 2)$
**b)** $f$ fällt für $x \le -1$, steigt für $-1 \le x \le 1$ und fällt für $x \ge 1$.
**c)** $f(-x) = -f(x)$, der Graph ist punktsymmetrisch zum Ursprung.

<!-- pruefen: x_T = -1 -->
<!-- pruefen: y_T = -2 -->
<!-- pruefen: x_H = 1 -->
<!-- pruefen: y_H = 2 -->

### Funktion vierten Grades {#vierter-grad .mittel}

Gegeben ist $f(x) = x^4 - 2x^2$.

**a)** Bestimme alle Extrempunkte.

**b)** Gib den kleinsten Funktionswert an, den $f$ annimmt.

#### Hinweis

$f'(x) = 4x^3 - 4x$. Klammere $4x$ aus. Ein Produkt ist null, wenn einer der Faktoren null ist.

#### Lösungsweg

**a)** Ableitungen: $f'(x) = 4x^3 - 4x$ und $f''(x) = 12x^2 - 4$.

$$\begin{aligned} 4x^3 - 4x &= 0 \\ 4x(x^2 - 1) &= 0 \\ 4x(x-1)(x+1) &= 0 \end{aligned}$$

Kandidaten: $x_1 = -1$, $x_2 = 0$, $x_3 = 1$.

- $f''(-1) = 12 - 4 = 8 > 0$: Tiefpunkt, $f(-1) = 1 - 2 = -1$
- $f''(0) = -4 < 0$: Hochpunkt, $f(0) = 0$
- $f''(1) = 8 > 0$: Tiefpunkt, $f(1) = -1$

**b)** Für $x \to \pm\infty$ wächst $x^4$ über alle Grenzen, der Graph geht also an beiden Enden nach oben. Der kleinste Wert liegt deshalb an einem Tiefpunkt: $-1$.

```graph
f(x) = x^4 - 2x^2
x: -2 .. 2
y: -1,5 .. 2
punkte: T1(-1|-1); H(0|0); T2(1|-1)
```

#### Ergebnis

**a)** Tiefpunkte $T_1(-1 \mid -1)$ und $T_2(1 \mid -1)$, Hochpunkt $H(0 \mid 0)$
**b)** Der kleinste Funktionswert ist $-1$.

<!-- pruefen: x_T1 = -1 -->
<!-- pruefen: x_H = 0 -->
<!-- pruefen: y_H = 0 -->
<!-- pruefen: x_T2 = 1 -->
<!-- pruefen: y_T = -1 -->

### Waagrechte Tangente, aber kein Extrempunkt? {#sattelpunkt .mittel}

Gegeben sind $f(x) = x^3 - 3x^2 + 3x$ und $g(x) = x^4 - 4x^3 + 6x^2 - 4x$.

**a)** Zeige: Beide Graphen haben bei $x = 1$ eine waagrechte Tangente, und es gilt $f''(1) = g''(1) = 0$.

**b)** Untersuche für beide Funktionen, ob bei $x = 1$ ein Extrempunkt liegt. Gib gegebenenfalls seine Koordinaten an.

#### Hinweis

Wenn $f''(x_0) = 0$ ist, hilft die zweite Ableitung nicht weiter. Prüfe dann den **Vorzeichenwechsel** von $f'$ bzw. $g'$.

#### Hinweis

Es gilt $f'(x) = 3(x-1)^2$ und $g'(x) = 4(x-1)^3$. Was passiert mit dem Vorzeichen einer Quadratzahl, was mit dem einer dritten Potenz?

#### Lösungsweg

**a)**

$$\begin{aligned} f'(x) &= 3x^2 - 6x + 3 \\ &= 3(x-1)^2 \\ f''(x) &= 6x - 6 \end{aligned}$$

$$\begin{aligned} g'(x) &= 4x^3 - 12x^2 + 12x - 4 \\ &= 4(x-1)^3 \\ g''(x) &= 12x^2 - 24x + 12 \\ &= 12(x-1)^2 \end{aligned}$$

Damit gilt $f'(1) = g'(1) = 0$ und $f''(1) = g''(1) = 0$.

**b)** Für $f$: $(x-1)^2$ ist nie negativ. Also ist $f'(x) \ge 0$ links **und** rechts von 1, es gibt **keinen Vorzeichenwechsel**. Bei $x = 1$ liegt kein Extrempunkt, sondern ein **Sattelpunkt** $S(1 \mid 1)$ mit $f(1) = 1 - 3 + 3 = 1$. Die Funktion $f$ steigt überall.

Für $g$: $(x-1)^3$ ist negativ für $x < 1$ und positiv für $x > 1$. $g'$ wechselt also von $-$ nach $+$, und es liegt ein **Tiefpunkt** vor:

$$g(1) = 1 - 4 + 6 - 4 = -1$$

**Merke:** Aus $f''(x_0) = 0$ folgt **weder** „Extrempunkt“ **noch** „kein Extrempunkt“. Es entscheidet der Vorzeichenwechsel von $f'$.

#### Ergebnis

**a)** $f'(1) = g'(1) = 0$ und $f''(1) = g''(1) = 0$
**b)** $f$: kein Extrempunkt, sondern Sattelpunkt $S(1 \mid 1)$. $g$: Tiefpunkt $T(1 \mid -1)$.

<!-- pruefen: f_extrem = nein -->
<!-- pruefen: f(1) = 1 -->
<!-- pruefen: g_extrem = ja -->
<!-- pruefen: g(1) = -1 -->

### Besucher im Freizeitpark {#freizeitpark .abi}

Ein Freizeitpark ist von 9 bis 18 Uhr geöffnet. Die Anzahl der Besucher im Park wird modelliert durch

$$B(t) = -10t^3 + 90t^2$$

für $0 \le t \le 9$.

Dabei ist $t$ die Zeit in Stunden nach 9 Uhr und $B(t)$ die Anzahl der Personen im Park.

**a)** Bestimme, um wie viel Uhr die meisten Besucher im Park sind, und gib ihre Anzahl an.

**b)** Gib an, in welchem Zeitraum die Besucherzahl abnimmt. Zeige, dass der Park bei Schließung leer ist.

**c)** Bestimme den Zeitpunkt, zu dem die Besucherzahl am stärksten zunimmt, und berechne die Zunahmerate zu diesem Zeitpunkt.

#### Hinweis

Für a) und b): Untersuche $B'(t)$ wie gewohnt. Vergiss bei a) nicht, die Ränder $t = 0$ und $t = 9$ mit dem Hochpunkt zu vergleichen.

#### Hinweis

Für c): „Am stärksten zunehmen“ heißt: $B'(t)$ ist **maximal**. Suche also den Hochpunkt der Funktion $B'$, das heißt, setze $B''(t) = 0$.

#### Lösungsweg

**a)** Ableitungen:

$$\begin{aligned} B'(t) &= -30t^2 + 180t = -30t(t - 6) \\ B''(t) &= -60t + 180 \end{aligned}$$

$B'(t) = 0$ ergibt $t = 0$ (Rand) und $t = 6$. Da $B''(6) = -180 < 0$, liegt bei $t = 6$ ein Hochpunkt:

$$\begin{aligned} B(6) &= -10 \cdot 216 + 90 \cdot 36 \\ &= -2160 + 3240 = 1080 \end{aligned}$$

Vergleich mit den Rändern: $B(0) = 0$ und $B(9) = 0$. Das Maximum liegt also bei $t = 6$, das heißt um **15 Uhr**.

**b)** Für $6 < t \le 9$ sind $-30t < 0$ und $t - 6 > 0$, also ist $B'(t) < 0$. Die Besucherzahl nimmt von 15 bis 18 Uhr ab. Außerdem:

$$\begin{aligned} B(9) &= -10 \cdot 729 + 90 \cdot 81 \\ &= -7290 + 7290 = 0 \end{aligned}$$

**c)** Gesucht ist das Maximum von $B'$:

$$B''(t) = -60t + 180 = 0 \quad\Rightarrow\quad t = 3$$

$B'''(t) = -60 < 0$, also ist $B'$ bei $t = 3$ maximal, das heißt um **12 Uhr**. Die Zunahmerate dort:

$$\begin{aligned} B'(3) &= -30 \cdot 9 + 180 \cdot 3 \\ &= -270 + 540 = 270 \end{aligned}$$

```graph
B(t) = -10t^3 + 90t^2
x: 0 .. 9
y: 0 .. 1200
punkte: H(6|1080)
achsen: t, B
```

#### Ergebnis

**a)** Um 15 Uhr ($t = 6$) sind mit $1080$ Personen die meisten Besucher im Park.
**b)** Die Besucherzahl nimmt von 15 bis 18 Uhr ab, und $B(9) = 0$.
**c)** Um 12 Uhr ($t = 3$) nimmt die Besucherzahl am stärksten zu, mit $270$ Personen pro Stunde.

<!-- pruefen: t_max = 6 -->
<!-- pruefen: B_max = 1080 -->
<!-- pruefen: B(9) = 0 -->
<!-- pruefen: t_zunahme = 3 -->
<!-- pruefen: B'(3) = 270 -->

### Funktionenschar mit Parameter {#schar .abi}

Für $a > 0$ ist die Funktionenschar $f_a(x) = x^3 - 3a^2x$ gegeben.

**a)** Bestimme die Extrempunkte von $f_a$ in Abhängigkeit von $a$.

**b)** Bestimme $a$ so, dass der Hochpunkt des Graphen den $y$-Wert $16$ hat. Gib für dieses $a$ beide Extrempunkte an.

**c)** Zeige: Alle Tiefpunkte der Schar liegen auf dem Graphen von $k(x) = -2x^3$.

#### Hinweis

Beim Ableiten ist $a$ eine feste Zahl, wie eine 5. Also ist $f_a'(x) = 3x^2 - 3a^2$.

#### Hinweis

Für c): Der Tiefpunkt hat die Form $T(a \mid y_T)$. Drücke $y_T$ durch die $x$-Koordinate $x = a$ aus.

#### Lösungsweg

**a)** Ableitungen: $f_a'(x) = 3x^2 - 3a^2$ und $f_a''(x) = 6x$.

$$\begin{aligned} 3x^2 - 3a^2 &= 0 \\ x^2 &= a^2 \\ x = -a \;\text{ oder }\; x &= a \end{aligned}$$

- $f_a''(-a) = -6a < 0$ (weil $a > 0$): Hochpunkt
- $f_a''(a) = 6a > 0$: Tiefpunkt

$y$-Werte:

$$\begin{aligned} f_a(-a) &= -a^3 + 3a^3 = 2a^3 \\ f_a(a) &= a^3 - 3a^3 = -2a^3 \end{aligned}$$

Also $H(-a \mid 2a^3)$ und $T(a \mid -2a^3)$.

**b)**

$$2a^3 = 16 \quad\Rightarrow\quad a^3 = 8 \quad\Rightarrow\quad a = 2$$

Für $a = 2$: $H(-2 \mid 16)$ und $T(2 \mid -16)$.

**c)** Der Tiefpunkt ist $T(a \mid -2a^3)$. Seine $x$-Koordinate ist $x = a$, also ist sein $y$-Wert $-2a^3 = -2x^3 = k(x)$. Jeder Tiefpunkt liegt damit auf dem Graphen von $k$.

```graph
f(x) = x^3 - 12x
k(x) = -2x^3 | gestrichelt
x: -4 .. 4
y: -20 .. 20
punkte: H(-2|16); T(2|-16)
```

#### Ergebnis

**a)** Hochpunkt $H(-a \mid 2a^3)$, Tiefpunkt $T(a \mid -2a^3)$
**b)** $a = 2$, also $H(-2 \mid 16)$ und $T(2 \mid -16)$
**c)** $y_T = -2a^3 = -2x^3$, also liegen alle Tiefpunkte auf $k(x) = -2x^3$.

<!-- pruefen: a = 2 -->
<!-- pruefen: x_H = -2 -->
<!-- pruefen: y_H = 16 -->
<!-- pruefen: y_T = -16 -->
<!-- pruefen: ortskurve = ja -->
