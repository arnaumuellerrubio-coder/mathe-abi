---
titel: Wirkstoff im Blut
untertitel: Eine Funktion der Form t·e^(−t) untersuchen – Maximum, stärkste Abnahme, Wirkdauer, Mittelwert und Dosis
sachgebiet: analysis
teil: B
hilfsmittel: WTR
be: 32
zeit: ca. 65 min
themen: e-funktion-untersuchen, produkt-kettenregel, e-funktion, e-funktion-integral, wachstum-zerfall, monotonie-extrempunkte, kruemmung-wendepunkte, funktionenscharen
stichworte: Abi, Abituraufgabe, Medikament, Konzentration, Produktregel, e-Funktion, Wendepunkt, Mittelwert, Integral, Dosis
---

## Material {#material}

Nach der Einnahme eines Medikaments wird die Konzentration des Wirkstoffs im Blut modellhaft beschrieben durch

$$c(t) = 20t \cdot e^{-0{,}5t}, \qquad t \ge 0$$

Dabei ist $t$ die Zeit in Stunden nach der Einnahme und $c(t)$ die Konzentration in Milligramm pro Liter (mg/l).

```graph
c(t) = 20t*e^(-0,5t) | [0; 14]
x: -0,5 .. 14
y: -1 .. 16
achsen: t, c
```

## Aufgaben

### a) Höchste Konzentration · 5 BE {#a .abi}

Bestimme den Zeitpunkt der höchsten Konzentration und gib diese an.

#### Hinweis

Produktregel: $c'(t) = 20e^{-0{,}5t} + 20t \cdot (-0{,}5)e^{-0{,}5t}$. Klammere $20e^{-0{,}5t}$ aus.

#### Lösungsweg

$$c'(t) = 20e^{-0{,}5t}\,(1 - 0{,}5t)$$

$e^{-0{,}5t} > 0$, also $c'(t) = 0 \iff t = 2$. Für $t < 2$ ist $c' > 0$, für $t > 2$ ist $c' < 0$: Maximum.

$$c(2) = 40e^{-1} = \frac{40}{e} \approx 14{,}72$$

#### Ergebnis

Nach $2$ Stunden ist die Konzentration mit $\tfrac{40}{e} \approx 14{,}72$ mg/l am höchsten.

<!-- pruefen: t_max = 2 -->
<!-- pruefen: c_max = 14,72 -->

### b) Stärkster Abbau · 5 BE {#b .abi}

Zeige, dass $c''(t) = 20e^{-0{,}5t}(0{,}25t - 1)$ gilt. Bestimme den Zeitpunkt, zu dem die Konzentration am stärksten abnimmt, und gib die Abnahmerate an.

#### Hinweis

Leite $c'(t) = 20e^{-0{,}5t}(1 - 0{,}5t)$ noch einmal mit der Produktregel ab. Gesucht ist das Minimum von $c'$.

#### Lösungsweg

$$\begin{aligned}
c''(t) &= 20e^{-0{,}5t}\big(-0{,}5(1 - 0{,}5t) - 0{,}5\big) \\
&= 20e^{-0{,}5t}(0{,}25t - 1)
\end{aligned}$$

$c''(t) = 0 \iff t = 4$; dort wechselt $c''$ von $-$ nach $+$, also hat $c'$ ein Minimum.

$$c'(4) = 20e^{-2}\,(1 - 2) = -20e^{-2} \approx -2{,}71$$

#### Ergebnis

Nach $4$ Stunden nimmt die Konzentration am stärksten ab, mit etwa $2{,}71$ mg/l pro Stunde.

<!-- pruefen: t_W = 4 -->
<!-- pruefen: c'(4) = -2,71 -->

### c) Wirkdauer · 4 BE {#c .abi}

Das Medikament wirkt, solange die Konzentration mindestens $5$ mg/l beträgt. Ermittle den Zeitraum der Wirkung.

#### Hinweis

Löse $20t\,e^{-0{,}5t} = 5$ mit dem Taschenrechner. Es gibt eine Lösung vor und eine nach dem Maximum.

#### Lösungsweg

Der Taschenrechner liefert $t_1 \approx 0{,}29$ und $t_2 \approx 6{,}52$. Dazwischen ist $c(t) \ge 5$, weil $c$ bis $t = 2$ steigt und danach fällt.

Dauer: $6{,}52 - 0{,}29 \approx 6{,}23$ Stunden.

#### Ergebnis

Das Medikament wirkt etwa von $0{,}29$ h (rund 17 Minuten) bis $6{,}52$ h nach der Einnahme, also gut $6$ Stunden lang.

<!-- pruefen: t1 = 0,29 -->
<!-- pruefen: t2 = 6,52 -->

### d) Mittlere Konzentration · 6 BE {#d .abi}

Zeige, dass $C(t) = (-40t - 80)\,e^{-0{,}5t}$ eine Stammfunktion von $c$ ist. Berechne die mittlere Konzentration in den ersten $8$ Stunden.

#### Hinweis

Mittelwert einer Funktion: $\dfrac{1}{8 - 0}\displaystyle\int_0^8 c(t)\,dt$.

#### Lösungsweg

$$\begin{aligned}
C'(t) &= -40e^{-0{,}5t} \\
&\quad + (-40t - 80)(-0{,}5)e^{-0{,}5t} \\
&= e^{-0{,}5t}(-40 + 20t + 40) \\
&= 20t\,e^{-0{,}5t}
\end{aligned}$$

$$\begin{aligned}
\int_0^8 c(t)\,dt &= C(8) - C(0) \\
&= -400e^{-4} + 80 \approx 72{,}67
\end{aligned}$$

Mittelwert: $\dfrac{72{,}67}{8} \approx 9{,}08$.

#### Ergebnis

$C' = c$. Die mittlere Konzentration in den ersten $8$ Stunden beträgt $10 - 50e^{-4} \approx 9{,}08$ mg/l.

<!-- pruefen: Mittelwert = 9,08 -->

### e) Langfristiges Verhalten · 4 BE {#e .abi}

Gib $\lim\limits_{t \to \infty} c(t)$ an und deute den Wert. Ermittle, ab wann die Konzentration unter $1$ mg/l liegt.

#### Hinweis

Die e-Funktion $e^{-0{,}5t}$ geht schneller gegen null, als $20t$ wächst. Für die Zeit wieder den Taschenrechner nutzen.

#### Lösungsweg

$\lim\limits_{t\to\infty} 20t\,e^{-0{,}5t} = 0$: Der Wirkstoff wird langfristig vollständig abgebaut.

$c(t) = 1$ hat nach dem Maximum die Lösung $t \approx 10{,}74$. Danach fällt $c$ weiter.

#### Ergebnis

$\lim\limits_{t\to\infty} c(t) = 0$, der Wirkstoff wird vollständig abgebaut. Nach etwa $10{,}74$ Stunden liegt die Konzentration unter $1$ mg/l.

<!-- pruefen: lim = 0 -->
<!-- pruefen: t_1mg = 10,74 -->

### f) Andere Dosis · 8 BE {#f .abi}

Bei anderer Dosis gilt $c_k(t) = k\,t\,e^{-0{,}5t}$ mit $k > 0$.

1. Begründe, dass das Maximum für jedes $k$ nach $2$ Stunden erreicht wird.
2. Bestimme $k$ so, dass die höchste Konzentration $20$ mg/l beträgt.

#### Hinweis

$c_k = \tfrac{k}{20}\,c$: Ein positiver Faktor verschiebt die Stelle des Maximums nicht.

#### Lösungsweg

1. $c_k'(t) = k\,e^{-0{,}5t}(1 - 0{,}5t)$ ist null genau für $t = 2$ mit Vorzeichenwechsel von $+$ nach $-$, unabhängig von $k$.
2. $c_k(2) = 2k\,e^{-1} = 20 \Rightarrow k = 10e \approx 27{,}18$.

#### Ergebnis

Das Maximum liegt immer bei $t = 2$. Für $k = 10e \approx 27{,}18$ beträgt die höchste Konzentration $20$ mg/l.

<!-- pruefen: t_max_k = 2 -->
<!-- pruefen: k = 27,18 -->
