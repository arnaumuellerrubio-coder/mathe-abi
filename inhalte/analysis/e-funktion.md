---
titel: Die e-Funktion
untertitel: Ableiten, Gleichungen lösen, Tangenten und Schnittpunkte
stichworte: e-Funktion, natürliche Exponentialfunktion, Eulersche Zahl, e hoch x, ln, natürlicher Logarithmus, Exponentialgleichung, Logarithmus, Kettenregel, Produktregel, Tangente, Schnittpunkt, Satz vom Nullprodukt, Substitution, Q1.3
---

## Worum geht's {#worum}

Die **natürliche Exponentialfunktion** $f(x) = e^x$ mit der Eulerschen Zahl $e \approx 2{,}718$ hat eine besondere Eigenschaft:

$$\left(e^x\right)' = e^x$$

Sie ist ihre eigene Ableitung. Das heißt: Die Steigung des Graphen an jeder Stelle ist genauso groß wie der Funktionswert. Deshalb beschreibt sie natürliches Wachstum und Zerfall so gut – und deshalb kommt sie in fast jeder Abi-Analysis-Aufgabe vor.

**Die Umkehrung** ist der **natürliche Logarithmus** $\ln$: $\ln(a)$ ist die Zahl, für die $e^{\ln(a)} = a$ gilt. Mit $\ln$ löst du Gleichungen, in denen $x$ im Exponenten steht.

**Wichtige Eigenschaften von $e^x$:**

- $e^x > 0$ für alle $x$ – der Graph liegt immer **oberhalb** der $x$-Achse, es gibt **keine Nullstelle**.
- $e^0 = 1$ – der Graph geht durch $(0 \mid 1)$.
- Für $x \to -\infty$ geht $e^x \to 0$, für $x \to \infty$ geht $e^x \to \infty$.

> **Typischer Fehler:** Bei $e^{3x}$ die innere Ableitung vergessen: $\left(e^{3x}\right)' = 3e^{3x}$, nicht $e^{3x}$. Und: $e^x = 0$ hat **keine** Lösung – das brauchst du ständig beim Satz vom Nullprodukt.

## Definitionen und Formeln {#formeln .formeln}

**Ableitungen:**

| $f(x)$ | $f'(x)$ |
|---|---|
| $e^x$ | $e^x$ |
| $e^{kx}$ | $k \cdot e^{kx}$ |
| $a \cdot e^{kx + b}$ | $a \cdot k \cdot e^{kx + b}$ |
| $e^{v(x)}$ | $v'(x) \cdot e^{v(x)}$ |

**Logarithmus – Umkehrung von $e^x$:**

$$e^x = a \quad\Leftrightarrow\quad x = \ln(a) \qquad (a > 0)$$

Insbesondere: $\ln(1) = 0$, $\ln(e) = 1$, $e^{\ln(a)} = a$, $\ln\left(e^x\right) = x$.

**Rechenregeln für $\ln$** (für $a, b > 0$):

$$\begin{aligned} \ln(a \cdot b) &= \ln(a) + \ln(b) \\ \ln\left(\tfrac{a}{b}\right) &= \ln(a) - \ln(b) \\ \ln\left(a^r\right) &= r \cdot \ln(a) \end{aligned}$$

**Exponentialgleichungen – drei Typen:**

1. **Isolieren, dann $\ln$:** $2e^{3x} = 10 \Rightarrow e^{3x} = 5 \Rightarrow 3x = \ln 5$
2. **Ausklammern (Satz vom Nullprodukt):** $e^{2x} - 3e^x = 0 \Rightarrow e^x(e^x - 3) = 0$. Da $e^x \neq 0$, bleibt $e^x = 3$.
3. **Produkt mit $e$-Faktor:** $(x - 2) \cdot e^x = 0 \Rightarrow x - 2 = 0$, weil $e^x$ nie null ist.

## Beispiel: Ableiten und eine Gleichung lösen {#beispiel .beispiel}

**Aufgabe:** Gegeben ist $f(x) = 3e^{-0{,}5x}$.

a) Bestimme die Steigung des Graphen an der Stelle $x = 0$.
b) Bestimme die Stelle, an der $f(x) = 1{,}5$ ist.

**a) Ableiten mit der Kettenregel.** Innere Funktion $-0{,}5x$, innere Ableitung $-0{,}5$:

$$f'(x) = 3 \cdot (-0{,}5) \cdot e^{-0{,}5x} = -1{,}5e^{-0{,}5x}$$

Wegen $e^0 = 1$ ist $f'(0) = -1{,}5$. Der Graph fällt dort.

**b) Gleichung lösen.** Erst den $e$-Term isolieren, dann $\ln$ anwenden:

$$\begin{aligned} 3e^{-0{,}5x} &= 1{,}5 \quad \mid :3 \\ e^{-0{,}5x} &= 0{,}5 \quad \mid \ln \\ -0{,}5x &= \ln(0{,}5) \quad \mid :(-0{,}5) \\ x &= -2\ln(0{,}5) = 2\ln(2) \approx 1{,}386 \end{aligned}$$

Dabei wurde $\ln(0{,}5) = \ln\left(\frac{1}{2}\right) = -\ln(2)$ benutzt. Nach etwa $1{,}386$ Einheiten hat sich der Funktionswert halbiert.

```graph
f(x) = 3e^(-0,5x)
h(x) = 1,5 | gestrichelt
x: -1 .. 6
y: 0 .. 4,5
punkte: P(1,386|1,5)
```

<!-- pruefen: f'(0) = -1,5 -->
<!-- pruefen: x = 1,386 -->

## Aufgaben {#aufgaben}

### e-Funktionen ableiten {#ableiten .basis}

Bestimme die Ableitung und den angegebenen Wert.

**a)** $f(x) = 4e^x$, berechne $f'(0)$.
**b)** $g(x) = e^{3x}$, berechne $g'(0)$.
**c)** $h(x) = 5e^{-2x} + x^2$, berechne $h'(0)$.
**d)** $k(x) = e^{x^2}$, berechne $k'(1)$ auf drei Nachkommastellen.

#### Hinweis

Bei b), c), d): Kettenregel – die innere Ableitung kommt als Faktor davor. Und $e^0 = 1$.

#### Lösungsweg

**a)** $f'(x) = 4e^x$, $f'(0) = 4$.

**b)** $g'(x) = 3e^{3x}$, $g'(0) = 3$.

**c)** $h'(x) = -10e^{-2x} + 2x$, $h'(0) = -10$.

**d)** Innere Funktion $x^2$, innere Ableitung $2x$:

$$k'(x) = 2x \cdot e^{x^2}$$

$k'(1) = 2e \approx 5{,}437$.

#### Ergebnis

**a)** $f'(0) = 4$
**b)** $g'(0) = 3$
**c)** $h'(0) = -10$
**d)** $k'(1) = 2e \approx 5{,}437$

<!-- pruefen: f'(0) = 4 -->
<!-- pruefen: g'(0) = 3 -->
<!-- pruefen: h'(0) = -10 -->
<!-- pruefen: k'(1) = 5,437 -->

### Exponentialgleichungen {#gleichungen .basis}

Löse die Gleichungen. Gib die Lösung exakt und auf drei Nachkommastellen an.

**a)** $e^x = 7$
**b)** $2e^{3x} = 10$
**c)** $e^{2x - 4} = 1$
**d)** $e^{2x} - 3e^x = 0$

#### Hinweis

Erst den Term $e^{\ldots}$ allein auf eine Seite bringen, dann $\ln$ anwenden. Bei c): Welche Zahl hat $\ln(1)$? Bei d): $e^x$ ausklammern.

#### Lösungsweg

**a)** $x = \ln(7) \approx 1{,}946$

**b)** $e^{3x} = 5$, also $3x = \ln(5)$ und $x = \frac{\ln(5)}{3} \approx 0{,}536$.

**c)** $2x - 4 = \ln(1) = 0$, also $x = 2$.

**d)** $e^x(e^x - 3) = 0$. Da $e^x$ nie null ist, muss $e^x = 3$ sein, also $x = \ln(3) \approx 1{,}099$.

#### Ergebnis

**a)** $x = \ln(7) \approx 1{,}946$
**b)** $x = \frac{\ln(5)}{3} \approx 0{,}536$
**c)** $x = 2$
**d)** $x = \ln(3) \approx 1{,}099$

<!-- pruefen: a = 1,946 -->
<!-- pruefen: b = 0,536 -->
<!-- pruefen: c = 2 -->
<!-- pruefen: d = 1,099 -->

### Tiefpunkt mit Produktregel {#tiefpunkt .mittel}

Gegeben ist $f(x) = x \cdot e^x$.

**a)** Zeige: $f'(x) = (1 + x)e^x$.

**b)** Bestimme den Extrempunkt des Graphen von $f$.

**c)** Bestimme die Nullstelle von $f$.

#### Hinweis

Produktregel mit $u = x$ und $v = e^x$. Für b): $e^x$ ist immer positiv – das Vorzeichen von $f'$ bestimmt also allein $1 + x$.

#### Lösungsweg

**a)** $f'(x) = 1 \cdot e^x + x \cdot e^x = (1 + x)e^x$

**b)** $f'(x) = 0 \Leftrightarrow 1 + x = 0 \Leftrightarrow x = -1$. Für $x < -1$ ist $1 + x < 0$, für $x > -1$ ist $1 + x > 0$: Vorzeichenwechsel von $-$ nach $+$, also Tiefpunkt.

$$f(-1) = -e^{-1} = -\frac{1}{e} \approx -0{,}368$$

**c)** $x \cdot e^x = 0$ und $e^x \neq 0$, also $x = 0$.

```graph
f(x) = x e^x
x: -5 .. 1,3
y: -0,8 .. 2,5
punkte: T(-1|-0,368)
```

#### Ergebnis

**a)** siehe Lösungsweg
**b)** Tiefpunkt $T\left(-1 \mid -\frac{1}{e}\right) \approx T(-1 \mid -0{,}368)$
**c)** $x = 0$

<!-- pruefen: x_T = -1 -->
<!-- pruefen: y_T = -0,368 -->
<!-- pruefen: nullstelle = 0 -->

### Tangenten an e-Funktionen {#tangenten .mittel}

**a)** Bestimme die Gleichung der Tangente an den Graphen von $f(x) = e^{2x}$ an der Stelle $x = 0$ und ihre Nullstelle.

**b)** Die Tangente an den Graphen von $g(x) = e^x$ an der Stelle $u$ soll durch den Ursprung gehen. Bestimme $u$ und die Tangentengleichung.

#### Hinweis

Tangente an der Stelle $u$: $t(x) = g'(u)(x - u) + g(u)$. Für b): Setze den Ursprung ein, also $t(0) = 0$, und löse nach $u$ auf.

#### Lösungsweg

**a)** $f(0) = 1$, $f'(x) = 2e^{2x}$, $f'(0) = 2$. Also $t(x) = 2x + 1$. Nullstelle: $2x + 1 = 0$, $x = -\frac{1}{2}$.

**b)** $t(x) = e^u(x - u) + e^u$. Ursprung einsetzen:

$$\begin{aligned} 0 &= e^u(0 - u) + e^u \\ 0 &= e^u(1 - u) \end{aligned}$$

Da $e^u \neq 0$, ist $u = 1$. Tangente: $t(x) = e(x - 1) + e = e \cdot x \approx 2{,}718x$.

```graph
g(x) = e^x
t(x) = e x | gestrichelt
x: -2 .. 2
y: -1 .. 6
punkte: B(1|2,718)
```

#### Ergebnis

**a)** $t(x) = 2x + 1$, Nullstelle $x = -\frac{1}{2}$
**b)** $u = 1$, $t(x) = e \cdot x \approx 2{,}718x$

<!-- pruefen: m = 2 -->
<!-- pruefen: b = 1 -->
<!-- pruefen: nullstelle = -1/2 -->
<!-- pruefen: u = 1 -->
<!-- pruefen: steigung = 2,718 -->

### Schnittpunkt zweier e-Funktionen {#schnittpunkt .mittel}

Bestimme den Schnittpunkt der Graphen von $f(x) = e^x$ und $g(x) = 4e^{-x}$.

#### Hinweis

Gleichsetzen und mit $e^x$ multiplizieren: $e^x \cdot e^x = e^{2x}$ und $e^{-x} \cdot e^x = 1$.

#### Lösungsweg

$$\begin{aligned} e^x &= 4e^{-x} \quad \mid \cdot e^x \\ e^{2x} &= 4 \quad \mid \ln \\ 2x &= \ln(4) \\ x &= \tfrac{1}{2}\ln(4) = \ln(2) \approx 0{,}693 \end{aligned}$$

$y$-Wert: $f(\ln 2) = e^{\ln 2} = 2$.

```graph
f(x) = e^x
g(x) = 4e^(-x)
x: -1,5 .. 2,5
y: 0 .. 7
punkte: S(0,693|2)
```

#### Ergebnis

$S(\ln 2 \mid 2) \approx S(0{,}693 \mid 2)$

<!-- pruefen: x_S = 0,693 -->
<!-- pruefen: y_S = 2 -->

### Parameter aus Bedingungen {#parameter .abi}

Gesucht ist eine Funktion $f(x) = a \cdot e^{bx}$, deren Graph durch $P(0 \mid 2)$ geht und dort die Steigung $-1$ hat.

**a)** Bestimme $a$ und $b$.

**b)** Berechne $f(2)$ auf drei Nachkommastellen.

**c)** Bestimme, wo der Funktionswert auf $0{,}5$ gesunken ist.

#### Hinweis

Zwei Bedingungen: $f(0) = 2$ und $f'(0) = -1$. Wegen $e^0 = 1$ werden beide Gleichungen sehr einfach.

#### Lösungsweg

**a)** $f(0) = a \cdot e^0 = a = 2$. $f'(x) = a \cdot b \cdot e^{bx}$, also $f'(0) = a \cdot b = 2b = -1$ und $b = -\frac{1}{2}$.

Also $f(x) = 2e^{-0{,}5x}$.

**b)** $f(2) = 2e^{-1} = \frac{2}{e} \approx 0{,}736$

**c)**

$$\begin{aligned} 2e^{-0{,}5x} &= 0{,}5 \\ e^{-0{,}5x} &= 0{,}25 \\ -0{,}5x &= \ln(0{,}25) \\ x &= -2\ln(0{,}25) = 4\ln(2) \approx 2{,}773 \end{aligned}$$

#### Ergebnis

**a)** $a = 2$, $b = -\frac{1}{2}$, also $f(x) = 2e^{-0{,}5x}$
**b)** $f(2) = \frac{2}{e} \approx 0{,}736$
**c)** bei $x = 4\ln(2) \approx 2{,}773$

<!-- pruefen: a = 2 -->
<!-- pruefen: b = -1/2 -->
<!-- pruefen: f(2) = 0,736 -->
<!-- pruefen: x = 2,773 -->

### e^x liegt über jeder Tangente {#ungleichung .abi}

Gegeben ist $d(x) = e^x - x - 1$.

**a)** Bestimme den Extrempunkt des Graphen von $d$.

**b)** Folgere: Für alle $x$ gilt $e^x \ge x + 1$.

**c)** Deute die Aussage aus b) am Graphen von $e^x$: Was ist $y = x + 1$ für eine Gerade?

#### Hinweis

$d'(x) = e^x - 1$. Wann ist $e^x = 1$? Für b): Wenn der Tiefpunkt der kleinste Wert ist und dieser $0$ ist, kann $d$ nie negativ werden.

#### Lösungsweg

**a)** $d'(x) = e^x - 1 = 0 \Leftrightarrow e^x = 1 \Leftrightarrow x = 0$. Für $x < 0$ ist $e^x < 1$, also $d' < 0$; für $x > 0$ ist $d' > 0$. Tiefpunkt mit $d(0) = 1 - 0 - 1 = 0$: $T(0 \mid 0)$.

**b)** Da $d$ links von $0$ fällt und rechts steigt, ist $d(0) = 0$ der kleinste Wert. Also ist $d(x) \ge 0$, d. h. $e^x - x - 1 \ge 0$ bzw. $e^x \ge x + 1$ für alle $x$.

**c)** $y = x + 1$ ist die **Tangente** an $e^x$ bei $x = 0$ (Steigung $e^0 = 1$, Punkt $(0 \mid 1)$). Der Graph von $e^x$ liegt also überall oberhalb dieser Tangente – er ist linksgekrümmt.

```graph
f(x) = e^x
t(x) = x + 1 | gestrichelt
x: -3 .. 2
y: -1 .. 5
punkte: (0|1)
```

#### Ergebnis

**a)** Tiefpunkt $T(0 \mid 0)$
**b)** $d(x) \ge d(0) = 0$, also $e^x \ge x + 1$
**c)** $y = x + 1$ ist die Tangente bei $x = 0$; der Graph liegt immer darüber.

<!-- pruefen: x_T = 0 -->
<!-- pruefen: y_T = 0 -->
<!-- pruefen: immer_groesser = ja -->
