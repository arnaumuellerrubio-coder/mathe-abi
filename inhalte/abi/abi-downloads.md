---
titel: Downloads einer neuen App
untertitel: Änderungsrate modellieren – Extrem- und Wendestellen, Bestand über das Integral, Steckbrief
sachgebiet: analysis
teil: B
hilfsmittel: WTR
be: 30
zeit: ca. 60 min
themen: aenderungsrate-ableitung, monotonie-extrempunkte, kruemmung-wendepunkte, bestand-flaeche, stammfunktionen, integral-anwendungen, rekonstruktion, ableitungsregeln-grundlagen
vorlage: 2024MerhoehtBAnalysisWTR2
stichworte: Abi, Abituraufgabe, Änderungsrate, Downloads, Bestand, Integral, Wendestelle, Steckbrief, Modellierung
---

## Material {#material}

Eine Lern-App erscheint um 9:00 Uhr. Die **Downloadrate** am Erscheinungstag wird modellhaft beschrieben durch

$$k(t) = -4t^3 + 36t^2 = 4t^2(9 - t), \qquad 0 \le t \le 9$$

Dabei ist $t$ die Zeit in Stunden nach 9:00 Uhr und $k(t)$ die momentane Änderungsrate der Anzahl der Downloads in Downloads pro Stunde.

```graph
k(t) = -4t^3 + 36t^2 | [0; 9]
x: -0,5 .. 9,5
y: -40 .. 480
achsen: t, k
```

## Aufgaben

### a) Mittlere Änderung der Rate · 3 BE {#a .abi}

Berechne die mittlere Änderungsrate von $k$ im Zeitraum von 10:00 Uhr bis 12:00 Uhr und deute das Ergebnis.

#### Hinweis

10:00 Uhr ist $t = 1$, 12:00 Uhr ist $t = 3$.

#### Lösungsweg

$k(1) = -4 + 36 = 32$, $k(3) = -108 + 324 = 216$.

$$\frac{k(3) - k(1)}{3 - 1} = \frac{216 - 32}{2} = 92$$

#### Ergebnis

Die mittlere Änderungsrate ist $92$: Zwischen 10 und 12 Uhr steigt die Downloadrate im Mittel um $92$ Downloads pro Stunde je Stunde.

<!-- pruefen: m = 92 -->

### b) Größte Downloadrate · 4 BE {#b .abi}

Bestimme den Zeitpunkt, zu dem die Downloadrate am größten ist, und gib die größte Rate an.

#### Hinweis

$k'(t) = -12t^2 + 72t = -12t(t - 6)$. Prüfe auch die Ränder $t = 0$ und $t = 9$.

#### Lösungsweg

$k'(t) = 0$ für $t = 0$ oder $t = 6$. Zwischen $0$ und $6$ ist $k' > 0$, danach $k' < 0$: Hochpunkt bei $t = 6$.

$k(6) = -864 + 1296 = 432$. An den Rändern ist $k(0) = k(9) = 0$.

#### Ergebnis

Um 15:00 Uhr ($t = 6$) ist die Downloadrate mit $432$ Downloads pro Stunde am größten.

<!-- pruefen: t_max = 6 -->
<!-- pruefen: k_max = 432 -->

### c) Stärkste Zunahme der Rate · 4 BE {#c .abi}

Ermittle, wann die Downloadrate am stärksten zunimmt, und gib diese Zunahme an.

#### Hinweis

Gesucht ist das Maximum von $k'$, also die Wendestelle von $k$.

#### Lösungsweg

$k''(t) = -24t + 72 = 0 \Rightarrow t = 3$. $k''$ wechselt dort von $+$ nach $-$, also hat $k'$ bei $t = 3$ ein Maximum.

$k'(3) = -108 + 216 = 108$.

#### Ergebnis

Um 12:00 Uhr ($t = 3$) nimmt die Rate am stärksten zu, nämlich um $108$ Downloads pro Stunde je Stunde.

<!-- pruefen: t_W = 3 -->
<!-- pruefen: k'(3) = 108 -->

### d) Downloads am ganzen Tag · 5 BE {#d .abi}

Berechne, wie viele Downloads es von 9:00 bis 18:00 Uhr insgesamt gibt, und bestimme die mittlere Downloadrate in diesem Zeitraum.

#### Hinweis

Die Gesamtzahl ist das Integral der Rate. Eine Stammfunktion ist $K(t) = -t^4 + 12t^3$.

#### Lösungsweg

$$\begin{aligned}
\int_0^9 k(t)\,dt &= \Big[-t^4 + 12t^3\Big]_0^9 \\
&= -6561 + 8748 = 2187
\end{aligned}$$

Mittlere Rate: $\dfrac{2187}{9} = 243$.

#### Ergebnis

Insgesamt gibt es $2187$ Downloads, im Mittel $243$ Downloads pro Stunde.

<!-- pruefen: N = 2187 -->
<!-- pruefen: mittel = 243 -->

### e) Die Hälfte erreicht · 4 BE {#e .abi}

Ermittle, zu welcher Uhrzeit die Hälfte aller Downloads des Tages erreicht ist.

#### Hinweis

Löse $K(t) - K(0) = \tfrac{2187}{2}$ mit dem Taschenrechner (Gleichungslöser oder Tabelle).

#### Lösungsweg

$$-t^4 + 12t^3 = 1093{,}5$$

Der Taschenrechner liefert im Bereich $0 \le t \le 9$ die Lösung $t \approx 5{,}53$. $0{,}53\,\text{h} \approx 32$ Minuten.

#### Ergebnis

Nach etwa $5{,}53$ Stunden, also gegen 14:32 Uhr, ist die Hälfte der Downloads erreicht.

<!-- pruefen: t_halb = 5,53 -->

### f) Hohe Downloadrate · 4 BE {#f .abi}

Der Server muss verstärkt werden, solange die Rate über $300$ Downloads pro Stunde liegt. Bestimme diesen Zeitraum und seine Dauer.

#### Hinweis

Löse $-4t^3 + 36t^2 = 300$ mit dem Taschenrechner und wähle die Lösungen in $[0; 9]$.

#### Lösungsweg

Die Gleichung $-4t^3 + 36t^2 - 300 = 0$ hat im Intervall $[0; 9]$ die Lösungen $t_1 \approx 3{,}80$ und $t_2 \approx 7{,}75$. Dazwischen ist $k(t) > 300$ (zum Beispiel $k(6) = 432$).

Dauer: $7{,}75 - 3{,}80 \approx 3{,}96$ Stunden (mit ungerundeten Werten).

#### Ergebnis

Von etwa $t = 3{,}80$ bis $t = 7{,}75$, also ungefähr von 12:48 Uhr bis 16:45 Uhr, das sind rund $3{,}96$ Stunden.

<!-- pruefen: t1 = 3,80 -->
<!-- pruefen: t2 = 7,75 -->
<!-- pruefen: Dauer = 3,96 -->

### g) Modell für den zweiten Tag · 6 BE {#g .abi}

Am zweiten Tag beginnt die Rate um 9:00 Uhr wieder bei null. Sie soll durch $m(t) = at^3 + bt^2$ beschrieben werden. Die größte Rate von $250$ Downloads pro Stunde wird um 14:00 Uhr erreicht.

Bestimme $a$ und $b$ und berechne die Zahl der Downloads am zweiten Tag bis zu dem Zeitpunkt, an dem die Rate wieder null ist.

#### Hinweis

Bedingungen: $m'(5) = 0$ und $m(5) = 250$. Danach die Nullstelle von $m$ suchen und integrieren.

#### Lösungsweg

$$\begin{aligned}
m'(5) = 75a + 10b &= 0 \;\Rightarrow\; b = -7{,}5a \\
m(5) = 125a + 25b &= 250 \\
125a - 187{,}5a &= 250 \;\Rightarrow\; a = -4
\end{aligned}$$

Also $b = 30$ und $m(t) = -4t^3 + 30t^2 = 2t^2(15 - 2t)$, Nullstelle bei $t = 7{,}5$.

$$\begin{aligned}
\int_0^{7{,}5} m(t)\,dt &= \Big[-t^4 + 10t^3\Big]_0^{7{,}5} \\
&= -3164{,}0625 + 4218{,}75 \\
&\approx 1054{,}69
\end{aligned}$$

#### Ergebnis

$a = -4$, $b = 30$. Bis 16:30 Uhr ($t = 7{,}5$) gibt es am zweiten Tag rund $1055$ Downloads (genau $1054{,}6875$).

<!-- pruefen: a = -4 -->
<!-- pruefen: b = 30 -->
<!-- pruefen: N2 = 1054,6875 -->
