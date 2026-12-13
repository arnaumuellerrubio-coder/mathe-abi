---
titel: Extremwertprobleme
untertitel: Optimieren mit Haupt- und Nebenbedingung
stichworte: Extremwertproblem, Extremwertaufgabe, Optimierung, optimieren, Hauptbedingung, Nebenbedingung, Zielfunktion, Definitionsbereich, Randwerte, maximaler Flächeninhalt, maximales Volumen, minimale Oberfläche, kürzester Abstand, Schachtel, Dose, Rechteck unter Parabel, Q2.1
---

## Worum geht's {#worum}

„Wie muss man … wählen, damit … möglichst groß (oder klein) wird?“ – das ist ein **Extremwertproblem**. Die Mathematik dahinter kennst du: Extremstellen über $f'(x) = 0$. Die eigentliche Arbeit ist, aus dem Text eine **Funktion mit nur einer Variablen** zu machen.

Dafür gibt es ein festes Rezept mit **Hauptbedingung** (was optimiert werden soll) und **Nebenbedingung** (was vorgegeben ist). Mit der Nebenbedingung eliminierst du eine der Variablen – danach bleibt die **Zielfunktion**.

> **Typischer Fehler:** Den **Definitionsbereich** und die **Randwerte** vergessen. Ein lokales Maximum ist nicht automatisch das größte. Und eine Länge kann nicht negativ sein – Lösungen außerhalb des sinnvollen Bereichs fallen weg.

## Definitionen und Formeln {#formeln .formeln}

**Rezept für Extremwertprobleme:**

1. **Skizze** anfertigen und Variablen benennen.
2. **Hauptbedingung:** Formel für die Größe, die extremal werden soll (oft mit zwei Variablen).
3. **Nebenbedingung:** Gleichung, die die Variablen verbindet. Nach einer Variablen auflösen.
4. **Zielfunktion:** Nebenbedingung in die Hauptbedingung einsetzen – jetzt nur noch eine Variable.
5. **Definitionsbereich** angeben: Welche Werte sind sinnvoll?
6. **Extremstellen** bestimmen: $Z'(x) = 0$ und Vorzeichenwechsel prüfen.
7. **Randwerte** vergleichen und **Antwortsatz** mit allen gesuchten Größen.

**Häufige Formeln:**

| Größe | Formel |
|---|---|
| Rechteck | $A = a \cdot b$, $U = 2a + 2b$ |
| Quader | $V = a \cdot b \cdot c$ |
| Zylinder | $V = \pi r^2 h$, $O = 2\pi r^2 + 2\pi r h$ |
| Abstand zweier Punkte | $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$ |

**Trick beim Abstand:** $d$ ist genau dann minimal, wenn $d^2$ minimal ist. Mit $d^2$ rechnet es sich ohne Wurzel viel leichter.

## Beispiel: Gehege an einer Mauer {#beispiel .beispiel}

**Aufgabe:** Mit $40\,\text{m}$ Zaun soll an einer langen Mauer ein rechteckiges Gehege eingezäunt werden. Die Mauer bildet eine Seite. Wie groß muss das Gehege sein, damit die Fläche maximal wird?

**1. Skizze:** Die zwei Seiten senkrecht zur Mauer heißen $x$, die Seite parallel zur Mauer heißt $y$.

**2. Hauptbedingung:** $A = x \cdot y$

**3. Nebenbedingung:** Zaun nur an drei Seiten: $2x + y = 40$, also $y = 40 - 2x$.

**4. Zielfunktion:** $A(x) = x(40 - 2x) = 40x - 2x^2$

**5. Definitionsbereich:** $0 < x < 20$ (sonst wäre $y \le 0$).

**6. Extremstelle:** $A'(x) = 40 - 4x = 0$ ergibt $x = 10$. $A'$ wechselt dort von $+$ nach $-$: Maximum.

**7. Ränder und Antwort:** An den Rändern geht $A(x) \to 0$. Also ist $x = 10$ das globale Maximum mit $y = 20$ und $A = 200$.

Das Gehege ist $10\,\text{m}$ tief und $20\,\text{m}$ breit, die Fläche beträgt $200\,\text{m}^2$.

```graph
A(x) = 40x - 2x^2
x: 0 .. 21
y: 0 .. 230
punkte: H(10|200)
```

<!-- pruefen: x = 10 -->
<!-- pruefen: y = 20 -->
<!-- pruefen: A = 200 -->

## Aufgaben {#aufgaben}

### Zahlenrätsel {#zahlen .basis}

Zwei positive Zahlen haben die Summe $20$.

**a)** Bestimme die Zahlen so, dass ihr Produkt maximal wird.

**b)** Bestimme die Zahlen so, dass die Summe ihrer Quadrate minimal wird.

#### Hinweis

Nenne die Zahlen $x$ und $20 - x$.

#### Lösungsweg

**a)** $P(x) = x(20 - x) = 20x - x^2$, $P'(x) = 20 - 2x = 0$ ergibt $x = 10$ (Vorzeichenwechsel $+$ nach $-$: Maximum). Beide Zahlen sind $10$, das Produkt ist $100$.

**b)** $Q(x) = x^2 + (20 - x)^2 = 2x^2 - 40x + 400$, $Q'(x) = 4x - 40 = 0$ ergibt $x = 10$ (Vorzeichenwechsel $-$ nach $+$: Minimum). $Q(10) = 200$.

#### Ergebnis

**a)** $10$ und $10$, Produkt $100$
**b)** $10$ und $10$, Quadratsumme $200$

<!-- pruefen: x_a = 10 -->
<!-- pruefen: P_max = 100 -->
<!-- pruefen: x_b = 10 -->
<!-- pruefen: Q_min = 200 -->

### Offene Schachtel {#schachtel .basis}

Aus einem quadratischen Karton mit $30\,\text{cm}$ Seitenlänge wird eine oben offene Schachtel gefaltet. Dazu schneidet man an den Ecken Quadrate mit der Seitenlänge $x$ aus.

Bestimme $x$ so, dass das Volumen maximal wird, und gib das Volumen an.

#### Hinweis

Die Grundfläche ist ein Quadrat mit Seitenlänge $30 - 2x$, die Höhe ist $x$. Sinnvoll ist $0 < x < 15$.

#### Lösungsweg

**Zielfunktion:** $V(x) = x(30 - 2x)^2 = 4x^3 - 120x^2 + 900x$

**Ableitung:**

$$\begin{aligned} V'(x) &= 12x^2 - 240x + 900 \\ &= 12(x - 5)(x - 15) \end{aligned}$$

Im Definitionsbereich bleibt $x = 5$. Dort wechselt $V'$ von $+$ nach $-$: Maximum. An den Rändern ist $V = 0$.

$$V(5) = 5 \cdot 20^2 = 2000$$

#### Ergebnis

$x = 5\,\text{cm}$, $V = 2000\,\text{cm}^3$ (also 2 Liter)

<!-- pruefen: x = 5 -->
<!-- pruefen: V = 2000 -->

### Rechteck unter einer Parabel {#rechteck .mittel}

Unter dem Graphen von $f(x) = 9 - x^2$ liegt ein Rechteck mit zwei Ecken auf der $x$-Achse und zwei Ecken auf dem Graphen, symmetrisch zur $y$-Achse.

Bestimme die Maße des Rechtecks mit dem größten Flächeninhalt. Runde auf drei Nachkommastellen.

```graph
f(x) = 9 - x^2
x: -3,5 .. 3,5
y: -1 .. 10
punkte: (-1,732|6); (1,732|6); (-1,732|0); (1,732|0)
```

#### Hinweis

Die rechte obere Ecke ist $(u \mid 9 - u^2)$ mit $0 < u < 3$. Breite $2u$, Höhe $9 - u^2$.

#### Lösungsweg

**Zielfunktion:** $A(u) = 2u(9 - u^2) = 18u - 2u^3$

$A'(u) = 18 - 6u^2 = 0$ ergibt $u^2 = 3$, also $u = \sqrt{3} \approx 1{,}732$ (nur die positive Lösung). $A'$ wechselt von $+$ nach $-$: Maximum. An den Rändern ist $A = 0$.

Breite: $2\sqrt{3} \approx 3{,}464$, Höhe: $9 - 3 = 6$.

$$A = 2\sqrt{3} \cdot 6 = 12\sqrt{3} \approx 20{,}785$$

#### Ergebnis

Breite $2\sqrt{3} \approx 3{,}464$, Höhe $6$, Fläche $12\sqrt{3} \approx 20{,}785$

<!-- pruefen: breite = 3,464 -->
<!-- pruefen: hoehe = 6 -->
<!-- pruefen: A = 20,785 -->

### Getränkedose {#dose .mittel}

Eine zylinderförmige Dose soll $1$ Liter ($1000\,\text{cm}^3$) fassen. Bestimme Radius und Höhe so, dass möglichst wenig Blech verbraucht wird (minimale Oberfläche). Runde auf zwei Nachkommastellen.

#### Hinweis

Aus $\pi r^2 h = 1000$ folgt $h = \frac{1000}{\pi r^2}$. Einsetzen in $O = 2\pi r^2 + 2\pi r h$.

#### Lösungsweg

**Zielfunktion:**

$$\begin{aligned} O(r) &= 2\pi r^2 + 2\pi r \cdot \frac{1000}{\pi r^2} \\ &= 2\pi r^2 + \frac{2000}{r}, \quad r > 0 \end{aligned}$$

**Ableitung:**

$$O'(r) = 4\pi r - \frac{2000}{r^2}$$

$O'(r) = 0$ ergibt $4\pi r^3 = 2000$, also $r^3 = \frac{500}{\pi}$ und $r \approx 5{,}42$.

Für kleinere $r$ ist $O' < 0$, für größere $O' > 0$: Minimum. (Für $r \to 0$ und $r \to \infty$ wird $O$ beliebig groß.)

$$h = \frac{1000}{\pi r^2} \approx 10{,}84$$

$O \approx 553{,}58\,\text{cm}^2$. Interessant: $h = 2r$ – die optimale Dose ist so hoch wie breit.

#### Ergebnis

$r \approx 5{,}42\,\text{cm}$, $h \approx 10{,}84\,\text{cm}$, $O \approx 553{,}58\,\text{cm}^2$

<!-- pruefen: r = 5,42 -->
<!-- pruefen: h = 10,84 -->
<!-- pruefen: O = 553,58 -->

### Kürzester Abstand zu einem Graphen {#abstand .abi}

Bestimme den Punkt auf dem Graphen von $f(x) = \sqrt{x}$, der dem Punkt $P(3 \mid 0)$ am nächsten liegt, und den kleinsten Abstand. Runde auf drei Nachkommastellen.

```graph
f(x) = sqrt(x)
x: -0,5 .. 5
y: -0,5 .. 2,5
punkte: P(3|0); Q(2,5|1,581)
```

#### Hinweis

Ein Punkt auf dem Graphen ist $(x \mid \sqrt{x})$. Minimiere $d^2 = (x - 3)^2 + (\sqrt{x})^2$ – das ist ein einfaches Polynom.

#### Lösungsweg

$$\begin{aligned} d^2(x) &= (x - 3)^2 + x \\ &= x^2 - 5x + 9, \quad x \ge 0 \end{aligned}$$

$(d^2)'(x) = 2x - 5 = 0$ ergibt $x = 2{,}5$, Vorzeichenwechsel von $-$ nach $+$: Minimum. Am Rand: $d^2(0) = 9 > d^2(2{,}5)$.

$d^2(2{,}5) = 6{,}25 - 12{,}5 + 9 = 2{,}75$, also $d = \sqrt{2{,}75} \approx 1{,}658$.

Punkt: $Q\left(2{,}5 \mid \sqrt{2{,}5}\right) \approx Q(2{,}5 \mid 1{,}581)$.

#### Ergebnis

$Q(2{,}5 \mid 1{,}581)$, kleinster Abstand $d = \sqrt{2{,}75} \approx 1{,}658$

<!-- pruefen: x = 2,5 -->
<!-- pruefen: y = 1,581 -->
<!-- pruefen: d = 1,658 -->

### Dreieck unter einer e-Funktion {#dreieck .abi}

Gegeben ist $f(x) = 4e^{-0{,}5x}$. Für $u > 0$ bilden die Punkte $O(0 \mid 0)$, $A(u \mid 0)$ und $B(u \mid f(u))$ ein rechtwinkliges Dreieck.

**a)** Zeige, dass der Flächeninhalt $D(u) = 2u \cdot e^{-0{,}5u}$ ist.

**b)** Bestimme $u$ so, dass der Flächeninhalt maximal wird, und gib ihn an.

#### Hinweis

Katheten: $u$ und $f(u)$. Für b): Produktregel, dann $e^{-0{,}5u}$ ausklammern. Untersuche auch das Verhalten für $u \to 0$ und $u \to \infty$.

#### Lösungsweg

**a)** $D(u) = \frac{1}{2} \cdot u \cdot 4e^{-0{,}5u} = 2u \cdot e^{-0{,}5u}$

**b)**

$$\begin{aligned} D'(u) &= 2e^{-0{,}5u} - u \cdot e^{-0{,}5u} \\ &= (2 - u)e^{-0{,}5u} \end{aligned}$$

$D'(u) = 0$ bei $u = 2$; $2 - u$ wechselt von $+$ nach $-$: Maximum.

$D(2) = 4e^{-1} = \frac{4}{e} \approx 1{,}472$.

Ränder: $D(u) \to 0$ für $u \to 0$ und (e dominiert) für $u \to \infty$. Also ist es das globale Maximum.

```graph
f(x) = 4e^(-0,5x)
x: -0,5 .. 6
y: -0,3 .. 4,5
punkte: B(2|1,472)
```

#### Ergebnis

**a)** siehe Lösungsweg
**b)** $u = 2$, $D_{\max} = \frac{4}{e} \approx 1{,}472$

<!-- pruefen: u = 2 -->
<!-- pruefen: D_max = 1,472 -->
