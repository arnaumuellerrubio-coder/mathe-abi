---
titel: Biber an der Lahn
untertitel: Logistisches Wachstum – e-Funktion, Symmetrie, Stammfunktion und Parameter bestimmen
sachgebiet: analysis
teil: B
hilfsmittel: WTR
be: 40
zeit: ca. 80 min
themen: e-funktion, produkt-kettenregel, e-funktion-untersuchen, aenderungsrate-ableitung, e-funktion-integral, bestimmtes-integral, wachstum-zerfall, funktionenscharen, rekonstruktion
vorlage: 2024MerhoehtBAnalysisWTR1
stichworte: Abi, Abituraufgabe, logistisches Wachstum, Sättigung, e-Funktion, Symmetrie, Wendepunkt, Stammfunktion, Schar, Biber
---

## Material {#material}

Gegeben ist die in $\mathbb{R}$ definierte Funktion

$$f(x) = \frac{6}{1 + e^{-x}}$$

Ihr Graph ist punktsymmetrisch zu seinem Wendepunkt $W(0 \mid 3)$.

```graph
f(x) = 6/(1+e^(-x))
x: -6 .. 6
y: -1 .. 7
punkte: W(0|3)
```

## Aufgaben

### 1a) Nullstellen und Verhalten im Unendlichen · 3 BE {#1a .abi}

Begründe anhand des Funktionsterms, dass $f$ keine Nullstelle hat. Gib $\lim\limits_{x \to -\infty} f(x)$ und $\lim\limits_{x \to +\infty} f(x)$ an.

#### Hinweis

Ein Bruch ist nur null, wenn sein Zähler null ist. Was macht $e^{-x}$ für $x \to +\infty$ und für $x \to -\infty$?

#### Lösungsweg

Der Zähler ist $6 \neq 0$, der Nenner $1 + e^{-x}$ ist immer größer als $1$. Also ist $f(x) > 0$ für alle $x$, und es gibt keine Nullstelle.

- $x \to +\infty$: $e^{-x} \to 0$, also $f(x) \to \dfrac{6}{1} = 6$.
- $x \to -\infty$: $e^{-x} \to +\infty$, der Nenner wird beliebig groß, also $f(x) \to 0$.

#### Ergebnis

Keine Nullstelle, da der Zähler $6$ nie null wird. $\lim\limits_{x \to -\infty} f(x) = 0$ und $\lim\limits_{x \to +\infty} f(x) = 6$.

<!-- pruefen: lim_minus = 0 -->
<!-- pruefen: lim_plus = 6 -->

### 1b) Mittlere und lokale Steigung · 4 BE {#1b .abi}

Berechne die mittlere Steigung des Graphen von $f$ im Bereich $-1 \le x \le 1$ auf Hundertstel genau. Bestimme die Steigung des Graphen im Wendepunkt.

Verwende dafür $f'(x) = \dfrac{6e^{-x}}{(1 + e^{-x})^2}$.

#### Hinweis

Mittlere Steigung = Differenzenquotient $\dfrac{f(1) - f(-1)}{1 - (-1)}$. Die Steigung im Wendepunkt ist $f'(0)$.

#### Lösungsweg

$$\begin{aligned}
f(1) &= \frac{6}{1 + e^{-1}} \approx 4{,}3864 \\
f(-1) &= \frac{6}{1 + e} \approx 1{,}6136 \\
m &= \frac{4{,}3864 - 1{,}6136}{2} \approx 1{,}39
\end{aligned}$$

Im Wendepunkt:

$$f'(0) = \frac{6 \cdot 1}{(1 + 1)^2} = \frac{6}{4} = 1{,}5$$

#### Ergebnis

Mittlere Steigung $m \approx 1{,}39$. Steigung im Wendepunkt $f'(0) = 1{,}5$ – das ist die größte Steigung des Graphen.

<!-- pruefen: m = 1,39 -->
<!-- pruefen: f'(0) = 3/2 -->

### 1c) Symmetrie des Ableitungsgraphen · 4 BE {#1c .abi}

Zeige, dass $f'(-x) = f'(x)$ für alle $x \in \mathbb{R}$ gilt. Gib an, was das für den Graphen von $f'$ bedeutet, und beschreibe seinen Verlauf.

#### Hinweis

Setze $-x$ in $f'$ ein und erweitere den Bruch mit $e^{-2x}$.

#### Lösungsweg

$$\begin{aligned}
f'(-x) &= \frac{6e^{x}}{(1 + e^{x})^2} \cdot \frac{e^{-2x}}{e^{-2x}} \\
&= \frac{6e^{-x}}{\big(e^{-x}(1 + e^{x})\big)^2} \\
&= \frac{6e^{-x}}{(e^{-x} + 1)^2} = f'(x)
\end{aligned}$$

Der Graph von $f'$ ist also **achsensymmetrisch zur $y$-Achse**. Er ist überall positiv (Zähler und Nenner positiv), hat bei $x = 0$ seinen Hochpunkt $(0 \mid 1{,}5)$ – dort liegt der Wendepunkt von $f$ – und nähert sich für $x \to \pm\infty$ der $x$-Achse.

#### Ergebnis

$f'(-x) = f'(x)$, der Graph von $f'$ ist achsensymmetrisch zur $y$-Achse: eine Glockenkurve mit Hochpunkt $(0 \mid 1{,}5)$, die sich für $x \to \pm\infty$ der $x$-Achse nähert.

<!-- pruefen: achsensymmetrisch = ja -->
<!-- pruefen: y_H = 1,5 -->

### 1d) Stammfunktion nachweisen · 3 BE {#1d .abi}

Gegeben ist $F(x) = 6x + 6\ln\!\left(1 + e^{-x}\right)$. Zeige, dass $F$ eine Stammfunktion von $f$ ist.

#### Hinweis

Leite $F$ ab (Kettenregel beim $\ln$) und bringe das Ergebnis auf einen Bruch.

#### Lösungsweg

$$\begin{aligned}
F'(x) &= 6 + 6 \cdot \frac{-e^{-x}}{1 + e^{-x}} \\
&= \frac{6(1 + e^{-x}) - 6e^{-x}}{1 + e^{-x}} \\
&= \frac{6}{1 + e^{-x}} = f(x)
\end{aligned}$$

#### Ergebnis

$F'(x) = f(x)$, also ist $F$ eine Stammfunktion von $f$. Zur Kontrolle: $F(0) = 6\ln 2 \approx 4{,}16$.

<!-- pruefen: F(0) = 4,16 -->

### 1e) Aussage beurteilen · 3 BE {#1e .abi}

Beurteile die Aussage: „Der Graph von $F$ schneidet die $x$-Achse.“

#### Hinweis

Schreibe $6x = 6\ln(e^x)$ und fasse mit dem Logarithmusgesetz zusammen.

#### Lösungsweg

$$\begin{aligned}
F(x) &= 6\ln(e^x) + 6\ln(1 + e^{-x}) \\
&= 6\ln\!\big(e^x + 1\big)
\end{aligned}$$

Weil $e^x + 1 > 1$ ist, gilt $\ln(e^x + 1) > 0$ und damit $F(x) > 0$ für alle $x$.

#### Ergebnis

Die Aussage ist **falsch**: $F(x) = 6\ln(e^x + 1) > 0$, der Graph von $F$ verläuft vollständig oberhalb der $x$-Achse.

<!-- pruefen: schneidet = nein -->

### 1f) Integral ohne Stammfunktion · 3 BE {#1f .abi}

Begründe, dass sich $\displaystyle\int_{-k}^{k} f(x)\,dx$ für jedes $k > 0$ ohne Stammfunktion exakt angeben lässt, und gib den Wert an.

#### Hinweis

Nutze die Punktsymmetrie zu $W(0 \mid 3)$: Was über der Geraden $y = 3$ zu viel ist, fehlt auf der anderen Seite.

#### Lösungsweg

Wegen der Punktsymmetrie zu $W(0 \mid 3)$ ist die Fläche zwischen Graph und der Geraden $y = 3$ rechts von $0$ genauso groß wie links von $0$ – einmal oberhalb, einmal unterhalb. Diese Teile heben sich auf. Es bleibt das Rechteck mit Breite $2k$ und Höhe $3$:

$$\int_{-k}^{k} f(x)\,dx = 3 \cdot 2k = 6k$$

#### Ergebnis

$\displaystyle\int_{-k}^{k} f(x)\,dx = 6k$. Zum Beispiel für $k = 2$: $12$.

<!-- pruefen: I(2) = 12 -->

### 2a) Einstieg ins Modell · 4 BE {#2a .abi}

Betrachtet wird die Schar $w_{a;b;c}(x) = \dfrac{a}{1 + b\,e^{-cx}}$ mit $a, b, c > 0$. Die Funktion $f$ aus Aufgabe 1 gehört zu dieser Schar.

An der Lahn wurden Biber wieder angesiedelt. Die Anzahl der Biber $x$ Jahre nach der Ansiedlung wird modellhaft durch

$$w(x) = \frac{50}{1 + 4e^{-0{,}3x}}$$

beschrieben. Gib an, wie viele Biber angesiedelt wurden, und berechne, nach wie vielen Jahren es $40$ Biber sind. Gib außerdem die Werte $a$, $b$, $c$ an, die zu $f$ gehören.

#### Hinweis

Angesiedelt: $w(0)$. Für $40$ Biber die Gleichung $w(x) = 40$ nach $e^{-0{,}3x}$ umstellen und logarithmieren.

#### Lösungsweg

$w(0) = \dfrac{50}{1 + 4} = 10$.

$$\begin{aligned}
\frac{50}{1 + 4e^{-0{,}3x}} &= 40 \\
1 + 4e^{-0{,}3x} &= 1{,}25 \\
e^{-0{,}3x} &= 0{,}0625 \\
x &= \frac{\ln 16}{0{,}3} \approx 9{,}24
\end{aligned}$$

$f$ gehört zu $a = 6$, $b = 1$, $c = 1$.

#### Ergebnis

Angesiedelt wurden $10$ Biber. Nach etwa $9{,}24$ Jahren sind es $40$ Biber. $f = w_{6;1;1}$.

<!-- pruefen: w(0) = 10 -->
<!-- pruefen: x_40 = 9,24 -->

### 2b) Tangente als Näherung · 5 BE {#2b .abi}

Die Tangente an den Graphen von $w$ im Punkt $(0 \mid w(0))$ wird als einfaches lineares Modell verwendet. Untersuche, wie stark die Anzahl nach $5$ Jahren nach diesem Modell von der Anzahl nach $w$ abweicht.

#### Hinweis

$w'(x) = \dfrac{50 \cdot 4 \cdot 0{,}3\, e^{-0{,}3x}}{(1 + 4e^{-0{,}3x})^2}$ (Kettenregel). Tangente: $t(x) = w(0) + w'(0)\cdot x$.

#### Lösungsweg

$$w'(0) = \frac{60}{5^2} = 2{,}4$$

Tangente: $t(x) = 10 + 2{,}4x$, also $t(5) = 22$.

Modell: $w(5) = \dfrac{50}{1 + 4e^{-1{,}5}} \approx 26{,}42$.

Unterschied: $26{,}42 - 22 = 4{,}42$, das sind etwa $4$ Biber.

#### Ergebnis

$w'(0) = 2{,}4$. Die Tangente liefert nach $5$ Jahren $22$ Biber, das Modell $w$ etwa $26{,}42$. Die Tangente unterschätzt um gut $4$ Biber.

<!-- pruefen: w'(0) = 2,4 -->
<!-- pruefen: t(5) = 22 -->
<!-- pruefen: w(5) = 26,42 -->

### 2c) Gleichungen deuten · 4 BE {#2c .abi}

An einem anderen Fluss soll die Entwicklung durch eine andere Funktion der Schar beschrieben werden. Ihre Parameter erfüllen:

$$\text{(1)}\;\; \frac{a}{1 + b} = 20 \qquad \text{(2)}\;\; \lim_{x \to \infty} w_{a;b;c}(x) = 60$$

$$\text{(3)}\;\; \frac{a}{1 + b\,e^{-10c}} = 45$$

Deute jede der drei Gleichungen im Sachzusammenhang.

#### Hinweis

Was bedeutet $x = 0$, was bedeutet $x \to \infty$, was bedeutet $x = 10$?

#### Lösungsweg

- (1) ist $w(0) = 20$: Es werden $20$ Biber angesiedelt.
- (2) Langfristig nähert sich die Anzahl $60$ Bibern an (Sättigungsgrenze, Kapazität des Lebensraums).
- (3) ist $w(10) = 45$: Zehn Jahre nach der Ansiedlung leben dort $45$ Biber.

#### Ergebnis

(1) $20$ Biber werden angesiedelt. (2) Die Anzahl strebt langfristig gegen $60$. (3) Nach $10$ Jahren sind es $45$ Biber.

<!-- pruefen: Startwert = 20 -->
<!-- pruefen: Grenze = 60 -->

### 2d) Parameter bestimmen · 7 BE {#2d .abi}

Ermittle die Werte von $a$, $b$ und $c$ aus den Gleichungen (1) bis (3).

#### Hinweis

Für $x \to \infty$ geht $b\,e^{-cx} \to 0$. Damit liefert (2) sofort $a$.

#### Lösungsweg

Aus (2): $\lim\limits_{x\to\infty} \dfrac{a}{1 + b e^{-cx}} = a$, also $a = 60$.

Aus (1): $\dfrac{60}{1 + b} = 20 \Rightarrow 1 + b = 3 \Rightarrow b = 2$.

Aus (3):

$$\begin{aligned}
\frac{60}{1 + 2e^{-10c}} &= 45 \\
1 + 2e^{-10c} &= \tfrac{4}{3} \\
e^{-10c} &= \tfrac{1}{6} \\
c &= \frac{\ln 6}{10} \approx 0{,}179
\end{aligned}$$

#### Ergebnis

$a = 60$, $b = 2$, $c = \dfrac{\ln 6}{10} \approx 0{,}179$.

<!-- pruefen: a = 60 -->
<!-- pruefen: b = 2 -->
<!-- pruefen: c = 0,179 -->
