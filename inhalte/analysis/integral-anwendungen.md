---
titel: Integral im Sachzusammenhang
untertitel: Bilanzen, Mittelwerte und Flächen in Anwendungsaufgaben
stichworte: Integral Anwendung, Sachzusammenhang, Modellierung, Änderungsrate, Bestand, Bilanz, Gesamtänderung, mittlerer Funktionswert, Mittelwert, Durchschnitt, Energie, Leistung, Bremsweg, Querschnitt, Volumen, Parameter anpassen, Q1.2, Integralrechnung
---

## Worum geht's {#worum}

In Abi-Aufgaben steht das Integral fast immer in einem **Sachzusammenhang**. Dann musst du drei Dinge können:

1. **Erkennen**, dass eine **Änderungsrate** gegeben ist (Liter pro Minute, Meter pro Sekunde, Kilowatt, Zentimeter pro Tag …) und eine **Gesamtänderung** gesucht ist.
2. **Rechnen**: Integral mit dem Hauptsatz.
3. **Deuten**: Was bedeutet die Zahl? Welche Einheit hat sie? Bestand oder Änderung?

Außerdem kommt oft der **Mittelwert** einer Funktion vor: „Wie hoch war die Temperatur *im Durchschnitt*?“ Das ist die Höhe eines Rechtecks, das dieselbe Fläche hat wie die Fläche unter dem Graphen.

> **Typischer Fehler:** Bestand und Änderung verwechseln. $\int_0^6 r(t)\,\mathrm{d}t$ ist die Wassermenge, die in 6 Stunden **dazukommt** – nicht die Wassermenge im Becken. Für den Bestand brauchst du noch den Anfangsbestand.

## Definitionen und Formeln {#formeln .formeln}

**Gesamtänderung:** Ist $r$ die Änderungsrate einer Größe $B$, dann ist

$$B(b) - B(a) = \int_a^b r(t)\,\mathrm{d}t$$

**Bestand zum Zeitpunkt $b$:**

$$B(b) = B(a) + \int_a^b r(t)\,\mathrm{d}t$$

**Mittelwert einer Funktion** auf $[a;b]$:

$$\bar{f} = \frac{1}{b - a}\int_a^b f(x)\,\mathrm{d}x$$

**Einheit des Integrals:** Einheit von $f$ mal Einheit von $x$.

| Rate | mal | ergibt |
|---|---|---|
| Geschwindigkeit in $\frac{\text{m}}{\text{s}}$ | Zeit in s | Weg in m |
| Zuflussrate in $\frac{\text{L}}{\text{min}}$ | Zeit in min | Volumen in L |
| Leistung in kW | Zeit in h | Energie in kWh |
| Wachstumsrate in $\frac{\text{cm}}{\text{Tag}}$ | Zeit in Tagen | Länge in cm |

**Aufgabentypen und was gesucht ist:**

- „Wie viel … insgesamt / im Zeitraum …?“ → Integral der Rate
- „Wie viel ist zum Zeitpunkt … vorhanden?“ → Anfangsbestand + Integral
- „Wann ist am meisten vorhanden?“ → Rate wechselt von $+$ nach $-$
- „Wann ändert sich der Bestand am stärksten?“ → Extremum der **Rate**
- „Durchschnittlich …?“ → Mittelwert

## Beispiel: Solaranlage {#beispiel .beispiel}

**Aufgabe:** Eine Solaranlage liefert an einem sonnigen Tag die Leistung

$$P(t) = -0{,}1t^2 + 1{,}2t$$

für $0 \le t \le 12$. Dabei ist $t$ die Zeit in Stunden nach 6 Uhr und $P(t)$ die Leistung in Kilowatt (kW). Berechne die an diesem Tag erzeugte Energie und die mittlere Leistung.

**Schritt 1: Was ist gesucht?** Leistung ist eine Rate (Energie pro Zeit). Die Energie ist also das Integral der Leistung über die Zeit. Einheit: $\text{kW} \cdot \text{h} = \text{kWh}$.

**Schritt 2: Integral.**

$$\begin{aligned} E &= \int_0^{12} (-0{,}1t^2 + 1{,}2t)\,\mathrm{d}t \\ &= \Big[-\tfrac{1}{30}t^3 + 0{,}6t^2\Big]_0^{12} \\ &= -57{,}6 + 86{,}4 = 28{,}8 \end{aligned}$$

**Schritt 3: Mittelwert.** Teilen durch die Länge des Zeitraums:

$$\bar{P} = \frac{28{,}8}{12} = 2{,}4$$

**Antwort:** Die Anlage erzeugt $28{,}8\,\text{kWh}$, die mittlere Leistung beträgt $2{,}4\,\text{kW}$. Zum Vergleich: Die höchste Leistung ist $P(6) = 3{,}6\,\text{kW}$ um 12 Uhr.

```graph
P(t) = -0,1t^2 + 1,2t
m(t) = 2,4 | gestrichelt
x: 0 .. 12,5
y: 0 .. 4,2
flaeche: P, 0 .. 12
achsen: t, P
```

Die gestrichelte Linie zeigt die mittlere Leistung: Das Rechteck darunter hat dieselbe Fläche wie die Fläche unter dem Graphen.

<!-- pruefen: E = 28,8 -->
<!-- pruefen: P_mittel = 2,4 -->
<!-- pruefen: P_max = 3,6 -->

## Aufgaben {#aufgaben}

### Wachstum einer Sonnenblume {#sonnenblume .basis}

Die Wachstumsgeschwindigkeit einer Sonnenblume wird in den ersten 20 Tagen nach dem Einpflanzen beschrieben durch

$$w(t) = -0{,}03t^2 + 0{,}6t$$

($t$ in Tagen, $w(t)$ in Zentimetern pro Tag). Beim Einpflanzen ist die Pflanze $10\,\text{cm}$ hoch.

**a)** Berechne, um wie viel die Pflanze in den ersten 10 Tagen wächst.

**b)** Berechne die Höhe der Pflanze nach 20 Tagen.

#### Hinweis

Das Integral der Wachstumsgeschwindigkeit ist der **Zuwachs**. Für die Höhe musst du die Anfangshöhe addieren.

#### Lösungsweg

Stammfunktion: $W(t) = -0{,}01t^3 + 0{,}3t^2$.

**a)** $W(10) - W(0) = -10 + 30 = 20$. Die Pflanze wächst um $20\,\text{cm}$.

**b)** Zuwachs in 20 Tagen: $W(20) - W(0) = -80 + 120 = 40$. Höhe: $10 + 40 = 50\,\text{cm}$.

#### Ergebnis

**a)** $20\,\text{cm}$
**b)** $50\,\text{cm}$

<!-- pruefen: zuwachs_10 = 20 -->
<!-- pruefen: hoehe_20 = 50 -->

### Durchschnittstemperatur {#temperatur .basis}

Die Temperatur an einem Sommertag wird modelliert durch

$$T(t) = -0{,}25t^2 + 3t + 10$$

($t$ in Stunden nach 6 Uhr, $0 \le t \le 12$, $T$ in °C).

**a)** Bestimme die höchste Temperatur und die Uhrzeit, zu der sie erreicht wird.

**b)** Berechne die Durchschnittstemperatur zwischen 6 und 18 Uhr.

#### Hinweis

Für b): Mittelwert $\bar{T} = \frac{1}{12}\int_0^{12} T(t)\,\mathrm{d}t$.

#### Lösungsweg

**a)** $T'(t) = -0{,}5t + 3 = 0$ ergibt $t = 6$, und $T''(t) = -0{,}5 < 0$. $T(6) = -9 + 18 + 10 = 19$. Höchsttemperatur $19\,°\text{C}$ um 12 Uhr.

**b)**

$$\begin{aligned} \int_0^{12} T(t)\,\mathrm{d}t &= \Big[-\tfrac{1}{12}t^3 + 1{,}5t^2 + 10t\Big]_0^{12} \\ &= -144 + 216 + 120 = 192 \\ \bar{T} &= \tfrac{192}{12} = 16 \end{aligned}$$

#### Ergebnis

**a)** $19\,°\text{C}$ um 12 Uhr
**b)** $16\,°\text{C}$

<!-- pruefen: T_max = 19 -->
<!-- pruefen: t_max = 6 -->
<!-- pruefen: T_mittel = 16 -->

### Bremsweg {#bremsweg .mittel}

Ein Auto fährt mit $20\,\frac{\text{m}}{\text{s}}$ (das sind $72\,\frac{\text{km}}{\text{h}}$). Ab dem Zeitpunkt $t = 0$ bremst es; seine Geschwindigkeit ist dann

$$v(t) = 20 - 4t$$

($t$ in Sekunden, $v$ in $\frac{\text{m}}{\text{s}}$).

**a)** Bestimme, nach wie vielen Sekunden das Auto steht.

**b)** Berechne den Bremsweg.

**c)** Bevor der Fahrer bremst, vergeht eine Reaktionszeit von $1\,\text{s}$, in der das Auto noch mit $20\,\frac{\text{m}}{\text{s}}$ weiterfährt. Berechne den gesamten Anhalteweg.

#### Hinweis

Das Auto steht, wenn $v(t) = 0$ ist. Der Bremsweg ist das Integral der Geschwindigkeit bis dahin.

#### Lösungsweg

**a)** $20 - 4t = 0$ ergibt $t = 5$.

**b)**

$$\begin{aligned} \int_0^5 (20 - 4t)\,\mathrm{d}t &= \Big[20t - 2t^2\Big]_0^5 \\ &= 100 - 50 = 50 \end{aligned}$$

Der Bremsweg ist $50\,\text{m}$. (Das ist auch ein Dreieck: $\frac{1}{2} \cdot 5 \cdot 20 = 50$.)

**c)** Reaktionsweg: $20 \cdot 1 = 20\,\text{m}$. Anhalteweg: $20 + 50 = 70\,\text{m}$.

#### Ergebnis

**a)** nach $5\,\text{s}$
**b)** $50\,\text{m}$
**c)** $70\,\text{m}$

<!-- pruefen: t_stopp = 5 -->
<!-- pruefen: bremsweg = 50 -->
<!-- pruefen: anhalteweg = 70 -->

### Wasserstand im Stausee {#stausee .mittel}

Die Änderungsrate des Wasserstands eines Stausees wird für $0 \le t \le 6$ beschrieben durch

$$h(t) = 0{,}5t^2 - 3t + 4$$

($t$ in Tagen, $h(t)$ in Zentimetern pro Tag).

**a)** Berechne, um wie viel sich der Wasserstand in den 6 Tagen insgesamt ändert.

**b)** Gib an, in welchem Zeitraum der Wasserstand sinkt.

**c)** Berechne, um wie viel der Wasserstand in diesem Zeitraum sinkt.

```graph
h(t) = 0,5t^2 - 3t + 4
x: 0 .. 6,5
y: -1 .. 4,5
flaeche: h, 0 .. 6 | vorzeichen
achsen: t, h
```

#### Hinweis

Der Wasserstand sinkt, solange die Rate negativ ist: $h(t) < 0$. Faktorisiere $0{,}5t^2 - 3t + 4 = 0{,}5(t^2 - 6t + 8)$.

#### Lösungsweg

Stammfunktion: $H(t) = \frac{1}{6}t^3 - 1{,}5t^2 + 4t$.

**a)** $H(6) - H(0) = 36 - 54 + 24 = 6$. Der Wasserstand steigt insgesamt um $6\,\text{cm}$.

**b)** $h(t) = 0{,}5(t - 2)(t - 4)$ ist zwischen $2$ und $4$ negativ. Der Wasserstand sinkt also vom 2. bis zum 4. Tag.

**c)**

$$\begin{aligned} H(2) &= \tfrac{8}{6} - 6 + 8 = \tfrac{10}{3} \\ H(4) &= \tfrac{64}{6} - 24 + 16 = \tfrac{8}{3} \\ H(4) - H(2) &= -\tfrac{2}{3} \end{aligned}$$

Der Wasserstand sinkt um $\frac{2}{3}\,\text{cm} \approx 0{,}67\,\text{cm}$.

#### Ergebnis

**a)** Er steigt um $6\,\text{cm}$.
**b)** vom 2. bis zum 4. Tag ($2 < t < 4$)
**c)** um $\frac{2}{3}\,\text{cm} \approx 0{,}67\,\text{cm}$

<!-- pruefen: aenderung = 6 -->
<!-- pruefen: sinkt_ab = 2 -->
<!-- pruefen: sinkt_bis = 4 -->
<!-- pruefen: absenkung = 2/3 -->

### Tunnelquerschnitt {#tunnel .abi}

Der Querschnitt eines Tunnels wird durch die $x$-Achse (Fahrbahn) und die Parabel

$$f(x) = -0{,}25x^2 + 4$$

begrenzt (alle Angaben in Metern).

**a)** Berechne den Flächeninhalt des Querschnitts.

**b)** Der Tunnel ist $500\,\text{m}$ lang. Berechne, wie viel Erde beim Bau ausgehoben werden muss.

**c)** Ein Lkw ist $3\,\text{m}$ breit und $3{,}5\,\text{m}$ hoch. Untersuche, ob er mittig durch den Tunnel passt.

```graph
f(x) = -0,25x^2 + 4
x: -5 .. 5
y: -0,5 .. 5
flaeche: f, -4 .. 4
```

#### Hinweis

Die Grenzen sind die Nullstellen von $f$. Für b): Volumen = Querschnittsfläche mal Länge. Für c): Bei mittiger Fahrt reicht der Lkw von $x = -1{,}5$ bis $x = 1{,}5$ – wie hoch ist der Tunnel an den Kanten des Lkw?

#### Lösungsweg

**a)** Nullstellen: $0{,}25x^2 = 4$, also $x = \pm 4$. Mit Symmetrie:

$$\begin{aligned} A &= 2\int_0^4 (-0{,}25x^2 + 4)\,\mathrm{d}x \\ &= 2\Big[-\tfrac{1}{12}x^3 + 4x\Big]_0^4 \\ &= 2\left(-\tfrac{16}{3} + 16\right) = \tfrac{64}{3} \approx 21{,}33 \end{aligned}$$

**b)** $V = \frac{64}{3} \cdot 500 = \frac{32000}{3} \approx 10\,666{,}67\,\text{m}^3$

**c)** $f(1{,}5) = -0{,}25 \cdot 2{,}25 + 4 = 3{,}4375$. An den Kanten ist der Tunnel nur etwa $3{,}44\,\text{m}$ hoch, der Lkw aber $3{,}5\,\text{m}$. Er passt **nicht**.

#### Ergebnis

**a)** $A = \frac{64}{3} \approx 21{,}33\,\text{m}^2$
**b)** $\frac{32000}{3} \approx 10\,666{,}67\,\text{m}^3$
**c)** Nein: An den Kanten des Lkw ist der Tunnel nur $3{,}4375\,\text{m}$ hoch.

<!-- pruefen: A = 64/3 -->
<!-- pruefen: V = 32000/3 -->
<!-- pruefen: f(1,5) = 3,4375 -->
<!-- pruefen: passt = nein -->

### Zuflussrate anpassen {#anpassen .abi}

Ein Behälter wird 6 Minuten lang befüllt. Die Zuflussrate (in Litern pro Minute) soll den Verlauf

$$r(t) = a \cdot t \cdot (6 - t), \qquad a > 0$$

haben, also am Anfang und am Ende null sein.

**a)** Bestimme $a$ so, dass insgesamt genau $180$ Liter zufließen.

**b)** Berechne für dieses $a$ die größte Zuflussrate.

**c)** Berechne die mittlere Zuflussrate.

#### Hinweis

Ausmultiplizieren: $r(t) = a(6t - t^2)$. Den Faktor $a$ kannst du vor das Integral ziehen.

#### Lösungsweg

**a)**

$$\begin{aligned} \int_0^6 a(6t - t^2)\,\mathrm{d}t &= a\Big[3t^2 - \tfrac{1}{3}t^3\Big]_0^6 \\ &= a(108 - 72) = 36a \end{aligned}$$

$36a = 180$ ergibt $a = 5$.

**b)** $r(t) = 5(6t - t^2)$, $r'(t) = 5(6 - 2t) = 0$ bei $t = 3$. $r(3) = 5 \cdot 9 = 45$ Liter pro Minute.

**c)** $\bar{r} = \frac{180}{6} = 30$ Liter pro Minute.

#### Ergebnis

**a)** $a = 5$
**b)** $45$ Liter pro Minute (nach 3 Minuten)
**c)** $30$ Liter pro Minute

<!-- pruefen: a = 5 -->
<!-- pruefen: r_max = 45 -->
<!-- pruefen: r_mittel = 30 -->
