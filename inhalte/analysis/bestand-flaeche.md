---
titel: Rekonstruktion von Beständen
untertitel: Aus der Änderungsrate den Bestand bestimmen – mit Flächen
stichworte: Rekonstruktion, Bestand, Änderungsrate, Zuflussrate, Abflussrate, Geschwindigkeit, Weg, Gesamtänderung, Flächenbilanz, orientierte Fläche, Obersumme, Untersumme, Streifenmethode, stückweise linear, Trapez, Q1.1, Integralrechnung
---

## Worum geht's {#worum}

Oft kennt man nicht den Bestand selbst, sondern nur, **wie schnell er sich ändert**:

- Zuflussrate in ein Becken (Liter pro Minute) → gesucht: Wassermenge
- Geschwindigkeit (Meter pro Sekunde) → gesucht: zurückgelegter Weg
- Wachstumsrate einer Pflanze (cm pro Tag) → gesucht: Höhe

Der Trick: Ist die Rate konstant, gilt **Änderung = Rate · Zeit**. Im Graphen der Rate ist das genau die **Fläche** eines Rechtecks. Und das gilt auch, wenn sich die Rate ändert:

**Die Fläche unter dem Graphen der Änderungsrate ist die Gesamtänderung des Bestands.**

Flächen *oberhalb* der Zeitachse bedeuten Zunahme, Flächen *unterhalb* bedeuten Abnahme. Man rechnet also eine **Flächenbilanz**.

> **Typischer Fehler:** Den Anfangsbestand vergessen. Die Fläche liefert nur die *Änderung*. Der Bestand am Ende ist **Anfangsbestand + Änderung**.

**Einheiten helfen:** $\frac{\text{Liter}}{\text{min}} \cdot \text{min} = \text{Liter}$. Die Fläche hat die Einheit „Einheit der $y$-Achse mal Einheit der $x$-Achse“.

## Definitionen und Formeln {#formeln .formeln}

**Bestand rekonstruieren:**

$$\begin{aligned} \text{Bestand am Ende} = {} & \text{Anfangsbestand} \\ & + \text{Flächenbilanz} \end{aligned}$$

Flächenbilanz = (Flächen über der Achse) $-$ (Flächen unter der Achse).

**Flächen bei stückweise linearen Graphen:**

- Rechteck: $A = \text{Breite} \cdot \text{Höhe}$
- Dreieck: $A = \frac{1}{2} \cdot \text{Breite} \cdot \text{Höhe}$
- Trapez (zwei parallele Seiten $h_1$, $h_2$): $A = \frac{h_1 + h_2}{2} \cdot \text{Breite}$

**Wann ist der Bestand am größten?** Der Bestand wächst, solange die Rate positiv ist. Er ist dort maximal, wo die Rate von $+$ nach $-$ wechselt.

**Ober- und Untersumme** (für gekrümmte Graphen): Teile $[a;b]$ in $n$ gleich breite Streifen der Breite

$$h = \frac{b - a}{n}$$

Ist $f$ auf $[a;b]$ **monoton steigend**, dann nimmt man für die Untersumme $U_n$ den Funktionswert am **linken** Rand jedes Streifens, für die Obersumme $O_n$ den am **rechten** Rand:

$$\begin{aligned} U_n &= h \cdot \big(f(x_0) + f(x_1) + \dots + f(x_{n-1})\big) \\ O_n &= h \cdot \big(f(x_1) + f(x_2) + \dots + f(x_n)\big) \end{aligned}$$

mit $x_i = a + i \cdot h$. Der wahre Flächeninhalt liegt dazwischen: $U_n \le A \le O_n$. Für $n \to \infty$ nähern sich beide dem Flächeninhalt an – genau das ist das **Integral**.

## Beispiel: Fahrt mit dem Fahrrad {#beispiel .beispiel}

**Aufgabe:** Eine Radfahrerin fährt los. Ihre Geschwindigkeit $v$ (in $\frac{\text{m}}{\text{s}}$) ist im Graphen dargestellt: In den ersten 10 Sekunden beschleunigt sie gleichmäßig auf $6\,\frac{\text{m}}{\text{s}}$, fährt dann 20 Sekunden konstant und bremst in den letzten 10 Sekunden gleichmäßig bis zum Stillstand. Wie lang ist die Strecke?

```graph
v(t) = 0,6t | [0; 10]
v(t) = 6 | [10; 30]
v(t) = 6 - 0,6(t - 30) | [30; 40]
x: 0 .. 42
y: 0 .. 8
flaeche: v, 0 .. 40
achsen: t, v
```

**Schritt 1: Fläche zerlegen.** Dreieck – Rechteck – Dreieck.

$$\begin{aligned} A_1 &= \tfrac{1}{2} \cdot 10 \cdot 6 = 30 \\ A_2 &= 20 \cdot 6 = 120 \\ A_3 &= \tfrac{1}{2} \cdot 10 \cdot 6 = 30 \end{aligned}$$

**Schritt 2: Addieren.** Alle Flächen liegen über der Achse:

$$s = 30 + 120 + 30 = 180$$

**Schritt 3: Einheit.** $\frac{\text{m}}{\text{s}} \cdot \text{s} = \text{m}$. Die Strecke ist also $180\,\text{m}$ lang.

Alternativ ist das ganze ein Trapez mit den parallelen Seiten $40$ (unten) und $20$ (oben) und der Höhe $6$: $\frac{40 + 20}{2} \cdot 6 = 180$. ✓

<!-- pruefen: s = 180 -->

## Aufgaben {#aufgaben}

### Zulauf und Ablauf {#zulauf-ablauf .basis}

In einem Tank sind zu Beginn $100$ Liter Wasser. In den ersten 5 Minuten fließen $20$ Liter pro Minute zu. Danach wird umgeschaltet: Es fließen $10$ Liter pro Minute ab.

```graph
r(t) = 20 | [0; 5]
r(t) = -10 | [5; 8]
x: 0 .. 9
y: -15 .. 25
flaeche: r, 0 .. 8 | vorzeichen
achsen: t, r
```

**a)** Berechne die Wassermenge nach 5 Minuten.

**b)** Berechne die Wassermenge nach 8 Minuten.

**c)** Der Abfluss läuft nach 8 Minuten weiter. Bestimme, nach wie vielen Minuten (ab Beginn) wieder genau $100$ Liter im Tank sind.

#### Hinweis

Jede Fläche ist hier ein Rechteck: Rate mal Zeit. Die Fläche unter der Achse zählt als Abnahme.

#### Lösungsweg

**a)** Zunahme in 5 Minuten: $20 \cdot 5 = 100$. Bestand: $100 + 100 = 200$ Liter.

**b)** Abnahme von Minute 5 bis 8: $10 \cdot 3 = 30$. Bestand: $200 - 30 = 170$ Liter.

**c)** Ab Minute 5 müssen $100$ Liter abfließen, bei $10$ Litern pro Minute dauert das $10$ Minuten. Also nach $5 + 10 = 15$ Minuten.

#### Ergebnis

**a)** $200$ Liter
**b)** $170$ Liter
**c)** nach $15$ Minuten

<!-- pruefen: V(5) = 200 -->
<!-- pruefen: V(8) = 170 -->
<!-- pruefen: t = 15 -->

### Weg aus dem Geschwindigkeitsgraphen {#weg .basis}

Ein Auto fährt an einer Ampel los. Sein Geschwindigkeitsverlauf (in $\frac{\text{m}}{\text{s}}$) ist abschnittsweise linear:

```graph
v(t) = 5t | [0; 4]
v(t) = 20 | [4; 10]
v(t) = 20 - 4(t - 10) | [10; 15]
x: 0 .. 16
y: 0 .. 24
flaeche: v, 0 .. 15
achsen: t, v
```

**a)** Berechne den Weg, den das Auto in den 15 Sekunden zurücklegt.

**b)** Berechne die mittlere Geschwindigkeit auf der gesamten Fahrt.

#### Hinweis

Zerlege in Dreieck, Rechteck, Dreieck. Mittlere Geschwindigkeit = Gesamtweg durch Gesamtzeit.

#### Lösungsweg

**a)**

$$\begin{aligned} A_1 &= \tfrac{1}{2} \cdot 4 \cdot 20 = 40 \\ A_2 &= 6 \cdot 20 = 120 \\ A_3 &= \tfrac{1}{2} \cdot 5 \cdot 20 = 50 \end{aligned}$$

Gesamtweg: $40 + 120 + 50 = 210\,\text{m}$.

**b)** $\bar{v} = \frac{210\,\text{m}}{15\,\text{s}} = 14\,\frac{\text{m}}{\text{s}}$

Das ist die Höhe eines Rechtecks über $[0;15]$, das dieselbe Fläche hat wie die Fläche unter dem Graphen.

#### Ergebnis

**a)** $210\,\text{m}$
**b)** $14\,\frac{\text{m}}{\text{s}}$

<!-- pruefen: s = 210 -->
<!-- pruefen: v_mittel = 14 -->

### Flächenbilanz mit Abnahme {#bilanz .mittel}

Die Zuflussrate $r$ eines Wasserbeckens (in $\frac{\text{m}^3}{\text{h}}$) verläuft wie im Graphen. Zu Beginn sind $10\,\text{m}^3$ im Becken.

```graph
r(t) = 4 - 2t | [0; 2]
r(t) = -0,5(t - 2) | [2; 6]
r(t) = -2 | [6; 8]
x: 0 .. 8,5
y: -3 .. 5
flaeche: r, 0 .. 8 | vorzeichen
achsen: t, r
```

Ablesehilfe: $r(0) = 4$, $r(2) = 0$, $r(6) = -2$, danach bleibt die Rate konstant bei $-2$.

**a)** Bestimme, wann am meisten Wasser im Becken ist, und berechne diese Menge.

**b)** Berechne die Wassermenge nach 8 Stunden.

**c)** Bestimme den Zeitpunkt, zu dem wieder genau $10\,\text{m}^3$ im Becken sind.

#### Hinweis

Das Becken füllt sich, solange $r > 0$ ist. Danach zieht jede Fläche unter der Achse etwas ab.

#### Hinweis

Für c): Die Abnahme ab $t = 2$ muss genau so groß sein wie die Zunahme vorher. Von $t = 2$ bis $t = 6$ ist die Fläche unter der Achse ein Dreieck – wie groß ist es?

#### Lösungsweg

**a)** $r$ wechselt bei $t = 2$ von $+$ nach $-$, dort ist der Bestand maximal. Zunahme: Dreieck mit Breite $2$ und Höhe $4$:

$$\tfrac{1}{2} \cdot 2 \cdot 4 = 4 \quad\Rightarrow\quad 10 + 4 = 14$$

**b)** Abnahme von $2$ bis $6$: Dreieck $\frac{1}{2} \cdot 4 \cdot 2 = 4$. Abnahme von $6$ bis $8$: Rechteck $2 \cdot 2 = 4$.

$$14 - 4 - 4 = 6$$

**c)** Die Zunahme bis $t = 2$ war $4$. Das Dreieck von $2$ bis $6$ hat genau die Fläche $4$. Also ist der Bestand bei $t = 6$ wieder bei $10\,\text{m}^3$.

#### Ergebnis

**a)** Nach $2$ Stunden, dann sind $14\,\text{m}^3$ im Becken.
**b)** $6\,\text{m}^3$
**c)** bei $t = 6$, also nach $6$ Stunden

<!-- pruefen: t_max = 2 -->
<!-- pruefen: V_max = 14 -->
<!-- pruefen: V(8) = 6 -->
<!-- pruefen: t_wieder = 6 -->

### Ober- und Untersumme {#streifen .mittel}

Die Fläche unter $f(x) = x^2$ über dem Intervall $[0;2]$ soll mit $n = 4$ Streifen abgeschätzt werden.

```graph
f(x) = x^2
x: -0,2 .. 2,3
y: -0,3 .. 4,5
flaeche: f, 0 .. 2
```

**a)** Berechne die Untersumme $U_4$ und die Obersumme $O_4$.

**b)** Der exakte Flächeninhalt ist $\frac{8}{3}$. Zeige, dass er zwischen $U_4$ und $O_4$ liegt.

#### Hinweis

Streifenbreite $h = \frac{2 - 0}{4} = 0{,}5$. Die Stellen sind $0$; $0{,}5$; $1$; $1{,}5$; $2$. Da $f$ auf $[0;2]$ steigt, nimmt die Untersumme die linken, die Obersumme die rechten Ränder.

#### Lösungsweg

**a)** Funktionswerte: $f(0) = 0$, $f(0{,}5) = 0{,}25$, $f(1) = 1$, $f(1{,}5) = 2{,}25$, $f(2) = 4$.

$$\begin{aligned} U_4 &= 0{,}5 \cdot (0 + 0{,}25 + 1 + 2{,}25) \\ &= 0{,}5 \cdot 3{,}5 = 1{,}75 \\ O_4 &= 0{,}5 \cdot (0{,}25 + 1 + 2{,}25 + 4) \\ &= 0{,}5 \cdot 7{,}5 = 3{,}75 \end{aligned}$$

**b)** $\frac{8}{3} \approx 2{,}67$ und $1{,}75 \le 2{,}67 \le 3{,}75$ ✓

#### Ergebnis

**a)** $U_4 = 1{,}75$ und $O_4 = 3{,}75$
**b)** $1{,}75 \le \frac{8}{3} \approx 2{,}67 \le 3{,}75$

<!-- pruefen: U4 = 1,75 -->
<!-- pruefen: O4 = 3,75 -->
<!-- pruefen: zwischen = ja -->

### Wie viele Streifen braucht man? {#genauigkeit .abi}

Für eine monoton steigende Funktion $f$ auf $[a;b]$ gilt für den Unterschied zwischen Ober- und Untersumme mit $n$ Streifen:

$$O_n - U_n = \frac{b - a}{n} \cdot \big(f(b) - f(a)\big)$$

**a)** Begründe diese Formel.

**b)** Für $f(x) = x^2$ auf $[0;2]$ soll $O_n - U_n < 0{,}1$ sein. Bestimme die kleinste Anzahl $n$ von Streifen.

#### Hinweis

Schreib $O_n$ und $U_n$ als Summen untereinander. Welche Summanden kommen in beiden vor?

#### Lösungsweg

**a)** $O_n = h\big(f(x_1) + \dots + f(x_n)\big)$ und $U_n = h\big(f(x_0) + \dots + f(x_{n-1})\big)$. Die Werte $f(x_1)$ bis $f(x_{n-1})$ kommen in beiden vor und fallen beim Abziehen weg. Übrig bleibt

$$\begin{aligned} O_n - U_n &= h\big(f(x_n) - f(x_0)\big) \\ &= \frac{b - a}{n}\big(f(b) - f(a)\big) \end{aligned}$$

**b)** Hier ist $b - a = 2$ und $f(2) - f(0) = 4$:

$$\frac{2}{n} \cdot 4 = \frac{8}{n} < 0{,}1 \quad\Rightarrow\quad n > 80$$

Bei $n = 80$ wäre der Unterschied genau $0{,}1$, also nicht kleiner. Die kleinste Anzahl ist $n = 81$.

#### Ergebnis

**a)** Alle mittleren Summanden heben sich weg, übrig bleibt $h\big(f(b) - f(a)\big)$.
**b)** $n = 81$

<!-- pruefen: n = 81 -->

### Zufluss und Abfluss gleichzeitig {#zwei-raten .abi}

In einen Teich fließt ein Bach mit der konstanten Rate $z(t) = 3$ (in $\frac{\text{m}^3}{\text{h}}$). Gleichzeitig wird Wasser abgepumpt, die Pumpe wird immer stärker: $a(t) = 0{,}5t$. Betrachtet werden die ersten 10 Stunden. Zu Beginn sind $20\,\text{m}^3$ im Teich.

```graph
z(t) = 3
a(t) = 0,5t
x: 0 .. 10,5
y: 0 .. 6
flaeche: z, a, 0 .. 10 | vorzeichen
achsen: t, Rate
```

**a)** Erkläre, was die beiden eingefärbten Flächen bedeuten.

**b)** Bestimme, wann am meisten Wasser im Teich ist, und berechne diese Menge.

**c)** Berechne die Wassermenge nach 10 Stunden.

**d)** Untersuche, ob innerhalb der 10 Stunden wieder genau $20\,\text{m}^3$ im Teich sind.

#### Hinweis

Entscheidend ist die **Netto-Rate** $z(t) - a(t)$: Solange mehr zu- als abfließt, steigt der Wasserstand. Die Fläche **zwischen** den beiden Graphen ist die Netto-Änderung.

#### Hinweis

Für d): Ab dem Maximum muss so viel Wasser abfließen, wie vorher dazugekommen ist. Bis $t = 10$ fließt aber nur ein Teil davon ab.

#### Lösungsweg

**a)** Links vom Schnittpunkt liegt $z$ über $a$: Diese Fläche ist das Wasser, um das der Teich **zunimmt**. Rechts liegt $a$ über $z$: Diese Fläche ist die **Abnahme**.

**b)** $z(t) = a(t)$ bei $3 = 0{,}5t$, also $t = 6$. Bis dahin ist die Netto-Rate positiv, danach negativ – bei $t = 6$ ist der Bestand maximal. Zunahme: Dreieck mit Breite $6$ und Höhe $z(0) - a(0) = 3$:

$$\tfrac{1}{2} \cdot 6 \cdot 3 = 9 \quad\Rightarrow\quad 20 + 9 = 29$$

**c)** Von $6$ bis $10$: Dreieck mit Breite $4$ und Höhe $a(10) - z(10) = 5 - 3 = 2$, also Abnahme $\frac{1}{2} \cdot 4 \cdot 2 = 4$.

$$29 - 4 = 25$$

**d)** Bis $t = 10$ sind nur $4$ der $9\,\text{m}^3$ wieder abgeflossen, der Bestand ist bei $25\,\text{m}^3$. Innerhalb der 10 Stunden sind also **nicht** wieder $20\,\text{m}^3$ im Teich.

#### Ergebnis

**a)** Linke Fläche: Zunahme, rechte Fläche: Abnahme des Wassers.
**b)** Nach $6$ Stunden mit $29\,\text{m}^3$.
**c)** $25\,\text{m}^3$
**d)** Nein, nach 10 Stunden sind noch $25\,\text{m}^3$ im Teich.

<!-- pruefen: t_max = 6 -->
<!-- pruefen: V_max = 29 -->
<!-- pruefen: V(10) = 25 -->
<!-- pruefen: wieder_20 = nein -->
