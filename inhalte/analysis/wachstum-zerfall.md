---
titel: Wachstum und Zerfall
untertitel: Exponentielles und beschränktes Wachstum mit der e-Funktion
stichworte: exponentielles Wachstum, exponentielle Abnahme, Zerfall, Wachstumskonstante, Wachstumsfaktor, Verdopplungszeit, Halbwertszeit, radioaktiver Zerfall, beschränktes Wachstum, Sättigung, Schranke, Abkühlung, Prognose, ln, Integration im Kontext, Q2.1
---

## Worum geht's {#worum}

Bei **exponentiellem Wachstum** wächst eine Größe in gleichen Zeitabständen immer um den **gleichen Faktor** – etwa Bakterien, die sich alle 3 Stunden verdoppeln. Beim **exponentiellen Zerfall** schrumpft sie um den gleichen Faktor, z. B. radioaktives Material, das alle 8 Tage zur Hälfte zerfällt.

Im Abi schreibt man solche Prozesse fast immer mit der e-Funktion:

$$f(t) = a \cdot e^{kt}$$

Das Vorzeichen von $k$ entscheidet: $k > 0$ heißt Wachstum, $k < 0$ heißt Zerfall. Der Vorteil der e-Form: Die Ableitung ist besonders einfach, $f'(t) = k \cdot f(t)$. Die **Änderungsrate ist proportional zum Bestand** – genau das macht exponentielles Wachstum aus.

Viele echte Prozesse wachsen aber nicht unbegrenzt: Ein heißer Tee kühlt nur bis auf Raumtemperatur ab. Das beschreibt das **beschränkte Wachstum**.

> **Typischer Fehler:** Die Wachstumskonstante $k$ mit der prozentualen Zunahme verwechseln. $k = 0{,}08$ bedeutet **nicht** 8 % pro Jahr, sondern einen Faktor $e^{0{,}08} \approx 1{,}0833$, also etwa 8,33 %.

## Definitionen und Formeln {#formeln .formeln}

**Exponentielles Wachstum bzw. Zerfall:**

$$f(t) = a \cdot e^{kt}$$

- $a = f(0)$: Anfangsbestand
- $k$: Wachstumskonstante ($k > 0$ Wachstum, $k < 0$ Zerfall)

**Verdopplungszeit** ($k > 0$) und **Halbwertszeit** ($k < 0$):

$$T_2 = \frac{\ln 2}{k} \qquad\qquad T_{1/2} = \frac{\ln 2}{|k|}$$

**Umrechnen** zwischen $b^t$ und $e^{kt}$:

$$b^t = e^{kt} \quad\Leftrightarrow\quad k = \ln(b), \quad b = e^k$$

**Beschränktes Wachstum** mit Schranke $S$:

$$f(t) = S - (S - f(0)) \cdot e^{-kt}, \qquad k > 0$$

Für $t \to \infty$ geht $f(t) \to S$. Hier ist die Änderungsrate proportional zum **Abstand zur Schranke**: $f'(t) = k\,(S - f(t))$.

**Gesamtmenge** aus einer exponentiellen Rate $r(t) = c \cdot e^{kt}$:

$$\int_0^T c \cdot e^{kt}\,\mathrm{d}t = \frac{c}{k}\left(e^{kT} - 1\right)$$

## Beispiel: Bakterienkultur {#beispiel .beispiel}

**Aufgabe:** Eine Bakterienkultur wird beschrieben durch $N(t) = 500 \cdot e^{0{,}2t}$ ($t$ in Stunden). Berechne den Bestand nach 5 Stunden, die Verdopplungszeit und den Zeitpunkt, zu dem $10\,000$ Bakterien vorhanden sind.

**Bestand nach 5 Stunden:**

$$N(5) = 500 \cdot e^{1} \approx 1359{,}14$$

Also etwa $1359$ Bakterien.

**Verdopplungszeit:**

$$T_2 = \frac{\ln 2}{0{,}2} \approx 3{,}466 \text{ Stunden}$$

**Wann 10 000?**

$$\begin{aligned} 500 \cdot e^{0{,}2t} &= 10\,000 \\ e^{0{,}2t} &= 20 \\ t &= \frac{\ln 20}{0{,}2} \approx 14{,}979 \end{aligned}$$

Nach knapp 15 Stunden sind es $10\,000$ Bakterien.

```graph
N(t) = 500e^(0,2t)
x: 0 .. 16
y: 0 .. 12000
punkte: (5|1359,14); (14,979|10000)
achsen: t, N
```

<!-- pruefen: N(5) = 1359,14 -->
<!-- pruefen: T2 = 3,466 -->
<!-- pruefen: t = 14,979 -->

## Aufgaben {#aufgaben}

### Algenteppich {#algen .basis}

Die Fläche eines Algenteppichs auf einem Teich wächst nach $A(t) = 2 \cdot e^{0{,}35t}$ ($t$ in Tagen, $A$ in $\text{m}^2$).

**a)** Gib die Anfangsfläche an und berechne die Fläche nach 4 Tagen.

**b)** Berechne die Verdopplungszeit.

**c)** Bestimme, wann die Algen $50\,\text{m}^2$ bedecken.

#### Hinweis

Für c): Erst durch $2$ teilen, dann $\ln$ anwenden.

#### Lösungsweg

**a)** $A(0) = 2\,\text{m}^2$. $A(4) = 2e^{1{,}4} \approx 8{,}110\,\text{m}^2$.

**b)** $T_2 = \frac{\ln 2}{0{,}35} \approx 1{,}980$ Tage.

**c)**

$$\begin{aligned} 2e^{0{,}35t} &= 50 \\ e^{0{,}35t} &= 25 \\ t &= \tfrac{\ln 25}{0{,}35} \approx 9{,}197 \end{aligned}$$

#### Ergebnis

**a)** $2\,\text{m}^2$; $A(4) \approx 8{,}110\,\text{m}^2$
**b)** $T_2 \approx 1{,}980$ Tage
**c)** nach etwa $9{,}197$ Tagen

<!-- pruefen: A(4) = 8,110 -->
<!-- pruefen: T2 = 1,980 -->
<!-- pruefen: t = 9,197 -->

### Radioaktives Iod {#iod .basis}

Iod-131 hat eine Halbwertszeit von 8 Tagen. Zu Beginn sind $100\,\text{mg}$ vorhanden.

**a)** Bestimme $k$ in $m(t) = 100 \cdot e^{-kt}$ ($t$ in Tagen). Runde auf vier Nachkommastellen.

**b)** Berechne, wie viel nach 20 Tagen noch vorhanden ist.

**c)** Bestimme, wann weniger als $1\,\text{mg}$ übrig ist.

#### Hinweis

Halbwertszeit: $m(8) = 50$, also $e^{-8k} = \frac{1}{2}$. Für b) geht es auch ohne $k$: 20 Tage sind $2{,}5$ Halbwertszeiten.

#### Lösungsweg

**a)** $e^{-8k} = \frac{1}{2}$ ergibt $-8k = -\ln 2$, also $k = \frac{\ln 2}{8} \approx 0{,}0866$.

**b)** $m(20) = 100 \cdot \left(\frac{1}{2}\right)^{2{,}5} \approx 17{,}678\,\text{mg}$.

**c)**

$$\begin{aligned} 100e^{-kt} &= 1 \\ -kt &= \ln(0{,}01) \\ t &= \tfrac{\ln 100}{k} = \tfrac{8\ln 100}{\ln 2} \approx 53{,}15 \end{aligned}$$

Nach etwa 53,15 Tagen, also ab dem 54. Tag.

#### Ergebnis

**a)** $k = \frac{\ln 2}{8} \approx 0{,}0866$
**b)** $\approx 17{,}678\,\text{mg}$
**c)** nach etwa $53{,}15$ Tagen

<!-- pruefen: k = 0,0866 -->
<!-- pruefen: m(20) = 17,678 -->
<!-- pruefen: t = 53,15 -->

### Modell aus zwei Messwerten {#zwei-werte .mittel}

Eine Tierpopulation umfasste im Jahr 2020 genau $1200$ Tiere, im Jahr 2025 waren es $1800$. Das Wachstum wird als exponentiell angenommen ($t$ in Jahren seit 2020).

**a)** Bestimme die Funktionsgleichung $P(t) = a \cdot e^{kt}$. Runde $k$ auf vier Nachkommastellen.

**b)** Erstelle eine Prognose für das Jahr 2035.

**c)** Berechne die Verdopplungszeit.

#### Hinweis

$a = 1200$. Aus $P(5) = 1800$ folgt $e^{5k} = 1{,}5$. Für b) ist $e^{15k} = \left(e^{5k}\right)^3$ – damit geht es exakt.

#### Lösungsweg

**a)** $1200 \cdot e^{5k} = 1800$ ergibt $e^{5k} = 1{,}5$, also $k = \frac{\ln 1{,}5}{5} \approx 0{,}0811$.

$P(t) = 1200 \cdot e^{0{,}0811t}$

**b)** 2035 ist $t = 15$:

$$\begin{aligned} P(15) &= 1200 \cdot \left(e^{5k}\right)^3 \\ &= 1200 \cdot 1{,}5^3 = 4050 \end{aligned}$$

**c)** $T_2 = \frac{\ln 2}{k} = \frac{5\ln 2}{\ln 1{,}5} \approx 8{,}548$ Jahre.

#### Ergebnis

**a)** $P(t) = 1200 \cdot e^{0{,}0811t}$, $k \approx 0{,}0811$
**b)** $4050$ Tiere
**c)** $T_2 \approx 8{,}548$ Jahre

<!-- pruefen: k = 0,0811 -->
<!-- pruefen: P(15) = 4050 -->
<!-- pruefen: T2 = 8,548 -->

### Zwischen b^t und e^(kt) umrechnen {#umrechnen .mittel}

**a)** Ein Kapital wächst nach $K(t) = 3000 \cdot 1{,}08^t$. Schreibe $K$ in der Form $K(t) = 3000 \cdot e^{kt}$. Runde $k$ auf vier Nachkommastellen.

**b)** Ein Bestand nimmt nach $B(t) = 5 \cdot e^{-0{,}3t}$ ab. Bestimme den Abnahmefaktor pro Zeiteinheit und gib an, um wie viel Prozent der Bestand pro Zeiteinheit abnimmt.

#### Hinweis

$b = e^k$ und $k = \ln b$.

#### Lösungsweg

**a)** $k = \ln(1{,}08) \approx 0{,}0770$, also $K(t) = 3000 \cdot e^{0{,}0770t}$.

**b)** $b = e^{-0{,}3} \approx 0{,}7408$. Pro Zeiteinheit bleiben etwa $74{,}08\,\%$ übrig, der Bestand nimmt also um etwa $25{,}92\,\%$ ab.

#### Ergebnis

**a)** $k = \ln(1{,}08) \approx 0{,}0770$
**b)** Faktor $e^{-0{,}3} \approx 0{,}7408$, Abnahme um etwa $25{,}92\,\%$

<!-- pruefen: k = 0,0770 -->
<!-- pruefen: b = 0,7408 -->
<!-- pruefen: abnahme = 25,92 -->

### Tee kühlt ab {#tee .abi}

Ein Tee wird mit $90\,°\text{C}$ in einem Raum mit $20\,°\text{C}$ abgestellt. Seine Temperatur wird beschrieben durch

$$T(t) = 20 + 70 \cdot e^{-0{,}1t}$$

($t$ in Minuten, $T$ in °C).

**a)** Begründe, dass das Modell zur Situation passt: Anfangstemperatur und langfristiges Verhalten.

**b)** Bestimme, wann der Tee auf $50\,°\text{C}$ abgekühlt ist.

**c)** Berechne die Abkühlrate zu Beginn.

**d)** Berechne die mittlere Temperatur in den ersten 10 Minuten. Runde auf zwei Nachkommastellen.

#### Hinweis

d) Mittelwert: $\frac{1}{10}\int_0^{10} T(t)\,\mathrm{d}t$. Stammfunktion von $70e^{-0{,}1t}$ ist $-700e^{-0{,}1t}$.

#### Lösungsweg

**a)** $T(0) = 20 + 70 = 90$ ✓. Für $t \to \infty$ geht $e^{-0{,}1t} \to 0$, also $T(t) \to 20$: Der Tee nähert sich der Raumtemperatur ✓.

**b)**

$$\begin{aligned} 20 + 70e^{-0{,}1t} &= 50 \\ e^{-0{,}1t} &= \tfrac{3}{7} \\ t &= 10\ln\left(\tfrac{7}{3}\right) \approx 8{,}473 \end{aligned}$$

**c)** $T'(t) = -7e^{-0{,}1t}$, also $T'(0) = -7$. Zu Beginn kühlt der Tee um $7\,°\text{C}$ pro Minute ab.

**d)**

$$\begin{aligned} &\int_0^{10} T(t)\,\mathrm{d}t \\ &= \Big[20t - 700e^{-0{,}1t}\Big]_0^{10} \\ &= 200 + 700\left(1 - e^{-1}\right) \approx 642{,}48 \end{aligned}$$

Mittelwert: $\frac{642{,}48}{10} \approx 64{,}25\,°\text{C}$.

```graph
T(t) = 20 + 70e^(-0,1t)
s(t) = 20 | gestrichelt
x: 0 .. 40
y: 0 .. 100
punkte: (8,473|50)
achsen: t, T
```

#### Ergebnis

**a)** $T(0) = 90$, $T(t) \to 20$ (Raumtemperatur)
**b)** nach etwa $8{,}473$ Minuten
**c)** $T'(0) = -7$: $7\,°\text{C}$ pro Minute
**d)** $\approx 64{,}25\,°\text{C}$

<!-- pruefen: T(0) = 90 -->
<!-- pruefen: grenze = 20 -->
<!-- pruefen: t = 8,473 -->
<!-- pruefen: T'(0) = -7 -->
<!-- pruefen: mittel = 64,25 -->

### Downloads einer App {#downloads .abi}

Die Zahl der Downloads pro Tag einer neuen App wird in den ersten Wochen modelliert durch

$$r(t) = 200 \cdot e^{0{,}05t}$$

($t$ in Tagen seit dem Start, $r$ in Downloads pro Tag).

**a)** Berechne die Gesamtzahl der Downloads in den ersten 30 Tagen.

**b)** Bestimme, nach wie vielen Tagen es insgesamt $10\,000$ Downloads gibt.

**c)** Beurteile, ob das Modell langfristig sinnvoll ist.

#### Hinweis

Gesamtzahl bis zum Tag $x$: $D(x) = \int_0^x r(t)\,\mathrm{d}t = 4000\left(e^{0{,}05x} - 1\right)$.

#### Lösungsweg

**a)** Stammfunktion von $200e^{0{,}05t}$ ist $\frac{200}{0{,}05}e^{0{,}05t} = 4000e^{0{,}05t}$.

$$\begin{aligned} D(30) &= 4000e^{1{,}5} - 4000 \\ &= 4000\left(e^{1{,}5} - 1\right) \approx 13\,926{,}76 \end{aligned}$$

Also etwa $13\,927$ Downloads.

**b)**

$$\begin{aligned} 4000\left(e^{0{,}05x} - 1\right) &= 10\,000 \\ e^{0{,}05x} &= 3{,}5 \\ x &= 20\ln(3{,}5) \approx 25{,}055 \end{aligned}$$

Am 26. Tag wird die Marke überschritten.

**c)** Nein: Die Rate würde unbegrenzt wachsen. Nach einem Jahr wären es $200e^{18{,}25} \approx 17$ Milliarden Downloads pro Tag. Realistischer wäre ein beschränktes Modell.

```graph
r(t) = 200e^(0,05t)
x: 0 .. 32
y: 0 .. 1000
flaeche: r, 0 .. 30
achsen: t, r
```

#### Ergebnis

**a)** $4000\left(e^{1{,}5} - 1\right) \approx 13\,926{,}76$, also etwa $13\,927$ Downloads
**b)** nach etwa $25{,}055$ Tagen
**c)** Nur kurzfristig sinnvoll; die Rate würde unbegrenzt wachsen.

<!-- pruefen: D(30) = 13926,76 -->
<!-- pruefen: x = 25,055 -->
