---
titel: Normalverteilung
untertitel: Glockenkurve als Dichte, Kennwerte ablesen, Wahrscheinlichkeiten berechnen
stichworte: Normalverteilung, Gauß, Glockenkurve, Dichtefunktion, Dichte, stetige Zufallsgröße, Erwartungswert, Standardabweichung, Wendestellen, Fläche, Integral, normalcdf, invNorm, Quantil, Abfüllmaschine, Körpergröße, Q3.2
---

## Worum geht's {#worum}

Viele Größen, die **gemessen** werden – Körpergröße, Füllmenge, Akkulaufzeit – können jeden Wert in einem Bereich annehmen, nicht nur ganze Zahlen. Solche Zufallsgrößen heißen **stetig**.

Bei vielen von ihnen sieht das Histogramm aus wie eine **Glocke**: Die meisten Werte liegen in der Nähe des Mittelwerts, nach außen werden sie seltener. Dann ist die Größe **normalverteilt**.

Die Glockenkurve ist eine **Dichtefunktion**. Wahrscheinlichkeiten sind hier **Flächen** unter der Kurve:

$$P(a \le X \le b) = \int_a^b \varphi(x)\,\mathrm{d}x$$

Die Fläche berechnest du mit dem Taschenrechner (normalcdf oder ähnlich).

> **Typischer Fehler:** Den Funktionswert $\varphi(a)$ für die Wahrscheinlichkeit $P(X = a)$ halten. Bei stetigen Größen ist $P(X = a) = 0$ – nur Intervalle haben eine Wahrscheinlichkeit. Deshalb ist es auch egal, ob man $<$ oder $\le$ schreibt.

## Definitionen und Formeln {#formeln .formeln}

**Dichtefunktion** der Normalverteilung mit Erwartungswert $\mu$ und Standardabweichung $\sigma$:

$$\varphi_{\mu;\sigma}(x) = \frac{1}{\sigma\sqrt{2\pi}} \cdot e^{-\frac{(x - \mu)^2}{2\sigma^2}}$$

**Eigenschaften der Glockenkurve:**

- symmetrisch zur Geraden $x = \mu$
- **Hochpunkt** bei $x = \mu$, Höhe $\frac{1}{\sigma\sqrt{2\pi}}$
- **Wendestellen** bei $x = \mu - \sigma$ und $x = \mu + \sigma$
- Gesamtfläche unter der Kurve: $1$
- Großes $\sigma$: flach und breit. Kleines $\sigma$: schmal und hoch.

**Wahrscheinlichkeiten** (Taschenrechner):

| gesucht | Eingabe |
|---|---|
| $P(a \le X \le b)$ | normalcdf$(a, b, \mu, \sigma)$ |
| $P(X \le b)$ | untere Grenze sehr klein, z. B. $-10^{99}$ |
| $P(X \ge a)$ | obere Grenze sehr groß, z. B. $10^{99}$ |
| $x$ mit $P(X \le x) = q$ | invNorm$(q, \mu, \sigma)$ |

**Sigma-Regeln** gelten hier exakt: $P(\mu - \sigma \le X \le \mu + \sigma) \approx 0{,}6827$, für $2\sigma$ etwa $0{,}9545$.

## Beispiel: Füllmenge {#beispiel .beispiel}

**Aufgabe:** Eine Maschine füllt Saftflaschen ab. Die Füllmenge ist normalverteilt mit $\mu = 500\,\text{ml}$ und $\sigma = 4\,\text{ml}$. Wie viel Prozent der Flaschen enthalten weniger als $495\,\text{ml}$?

**Skizze:** Gesucht ist die Fläche links von 495.

```graph
f(x) = 1/(4*sqrt(2*pi))*e^(-(x-500)^2/32)
x: 484 .. 516
y: -0,02 .. 0,11
flaeche: f, 484 .. 495
```

**Rechnung:**

$$\begin{aligned} &P(X < 495) \\ &= \text{normalcdf}(-10^{99},\ 495,\ 500,\ 4) \\ &\approx 0{,}1056 \end{aligned}$$

Etwa $10{,}6\,\%$ der Flaschen enthalten weniger als $495\,\text{ml}$.

<!-- pruefen: P = 0,1056 -->

## Aufgaben {#aufgaben}

### Kennwerte ablesen {#ablesen .basis}

Die Abbildung zeigt die Dichtefunktion einer normalverteilten Zufallsgröße $X$. Der Hochpunkt liegt bei $x = 20$, die Wendepunkte bei $x = 17$ und $x = 23$.

```graph
f(x) = 1/(3*sqrt(2*pi))*e^(-(x-20)^2/18)
x: 8 .. 32
y: -0,03 .. 0,16
punkte: (20|0,133); (17|0,081); (23|0,081)
```

**a)** Gib $\mu$ und $\sigma$ an.

**b)** Berechne die Höhe des Hochpunkts. Runde auf vier Nachkommastellen.

**c)** Wie groß ist die Fläche unter dem Graphen zwischen $x = 17$ und $x = 23$ ungefähr?

#### Hinweis

Hochpunkt bei $\mu$, Wendestellen bei $\mu \pm \sigma$.

#### Lösungsweg

**a)** $\mu = 20$. Abstand der Wendestellen zur Mitte: $\sigma = 3$.

**b)**

$$\varphi(20) = \frac{1}{3\sqrt{2\pi}} \approx 0{,}1330$$

**c)** Das ist die $1\sigma$-Umgebung: etwa $0{,}6827$.

#### Ergebnis

**a)** $\mu = 20$, $\sigma = 3$ **b)** $\approx 0{,}1330$ **c)** $\approx 0{,}6827$

<!-- pruefen: mu = 20 -->
<!-- pruefen: sigma = 3 -->
<!-- pruefen: hoehe = 0,1330 -->
<!-- pruefen: flaeche = 0,6827 -->

### Wahrscheinlichkeiten berechnen {#berechnen .basis}

Die Ergebnisse eines Tests sind normalverteilt mit $\mu = 100$ und $\sigma = 15$ Punkten. Berechne den Anteil der Testpersonen mit

**a)** höchstens 115 Punkten,

**b)** 85 bis 115 Punkten,

**c)** mehr als 130 Punkten.

Runde auf vier Nachkommastellen.

#### Hinweis

115 ist $\mu + \sigma$, 130 ist $\mu + 2\sigma$.

#### Lösungsweg

**a)** $P(X \le 115) \approx 0{,}8413$

**b)** $P(85 \le X \le 115) \approx 0{,}6827$ – die $1\sigma$-Umgebung.

**c)** $P(X > 130) \approx 0{,}0228$. Probe: Außerhalb der $2\sigma$-Umgebung liegen etwa $4{,}55\,\%$, wegen der Symmetrie die Hälfte davon rechts ✓

#### Ergebnis

**a)** $\approx 0{,}8413$ **b)** $\approx 0{,}6827$ **c)** $\approx 0{,}0228$

<!-- pruefen: a = 0,8413 -->
<!-- pruefen: b = 0,6827 -->
<!-- pruefen: c = 0,0228 -->

### Akkulaufzeit {#akku .mittel}

Die Akkulaufzeit eines Kopfhörers ist normalverteilt mit $\mu = 12\,\text{h}$ und $\sigma = 1{,}5\,\text{h}$.

**a)** Mit welcher Wahrscheinlichkeit hält ein Akku zwischen 10 und 14 Stunden?

**b)** Mit welcher Wahrscheinlichkeit hält er mindestens 15 Stunden?

**c)** Der Hersteller nennt die 10 % Akkus mit der kürzesten Laufzeit „schwach“. Bis zu welcher Laufzeit gilt ein Akku als schwach?

Runde Wahrscheinlichkeiten auf vier, Zeiten auf zwei Nachkommastellen.

#### Hinweis

c) Gesucht ist $x$ mit $P(X \le x) = 0{,}1$: invNorm.

#### Lösungsweg

**a)** $P(10 \le X \le 14) \approx 0{,}8176$

**b)** $P(X \ge 15) \approx 0{,}0228$ (15 ist $\mu + 2\sigma$)

**c)** $x = \text{invNorm}(0{,}1;\ 12;\ 1{,}5) \approx 10{,}08\,\text{h}$

Akkus mit höchstens etwa 10,08 Stunden Laufzeit gelten als schwach.

#### Ergebnis

**a)** $\approx 0{,}8176$ **b)** $\approx 0{,}0228$ **c)** bis etwa $10{,}08\,\text{h}$

<!-- pruefen: a = 0,8176 -->
<!-- pruefen: b = 0,0228 -->
<!-- pruefen: grenze = 10,08 -->

### Maschine einstellen {#sigma-gesucht .abi}

Eine Abfüllmaschine füllt Müslipackungen mit im Mittel $500\,\text{g}$. Die Füllmenge ist normalverteilt. Höchstens 2 % der Packungen dürfen weniger als $490\,\text{g}$ enthalten.

**a)** Wie groß darf die Standardabweichung höchstens sein? Runde auf drei Nachkommastellen.

**b)** Die Maschine arbeitet mit $\sigma = 6\,\text{g}$. Auf welchen Mittelwert $\mu$ muss sie mindestens eingestellt werden, damit die Bedingung erfüllt ist? Runde auf zwei Nachkommastellen.

#### Hinweis

Für die Standardnormalverteilung gilt $P(Z \le z) = 0{,}02$ bei $z \approx -2{,}0537$ (invNorm$(0{,}02)$). Der Wert 490 muss mindestens $2{,}0537$ Standardabweichungen unter $\mu$ liegen.

#### Lösungsweg

**a)**

$$\begin{aligned} 500 - 2{,}0537\sigma &\ge 490 \\ \sigma &\le \frac{10}{2{,}0537} \approx 4{,}869 \end{aligned}$$

Die Standardabweichung darf höchstens etwa $4{,}869\,\text{g}$ betragen.

**b)**

$$\begin{aligned} \mu - 2{,}0537 \cdot 6 &\ge 490 \\ \mu &\ge 502{,}32 \end{aligned}$$

Die Maschine muss auf mindestens etwa $502{,}32\,\text{g}$ eingestellt werden.

#### Ergebnis

**a)** $\sigma \le 4{,}869\,\text{g}$ **b)** $\mu \ge 502{,}32\,\text{g}$

<!-- pruefen: sigma_max = 4,869 -->
<!-- pruefen: mu_min = 502,32 -->

### Körpergröße {#koerpergroesse .abi}

Die Körpergröße der 18-jährigen Männer in einer Region ist näherungsweise normalverteilt mit $\mu = 176\,\text{cm}$ und $\sigma = 7\,\text{cm}$.

**a)** Gib die Wendestellen der Dichtefunktion an und deute sie im Sachzusammenhang.

**b)** Berechne den Anteil der Männer, die größer als $190\,\text{cm}$ sind. Runde auf vier Nachkommastellen.

**c)** In einem Jahrgang sind 120 Männer. Wie viele davon sind im Mittel größer als $190\,\text{cm}$?

**d)** Begründe, warum die Normalverteilung hier nur ein Modell sein kann.

#### Hinweis

d) Was sagt das Modell über negative Körpergrößen?

#### Lösungsweg

**a)** Wendestellen bei $176 - 7 = 169$ und $176 + 7 = 183$. Zwischen 169 cm und 183 cm liegen etwa 68 % der Männer.

**b)** $P(X > 190) \approx 0{,}0228$ (190 ist $\mu + 2\sigma$)

**c)** $120 \cdot 0{,}0228 \approx 2{,}73$ – also etwa 3 Männer.

**d)** Im Modell hat jede Körpergröße – auch $-10\,\text{cm}$ oder $3\,\text{m}$ – eine (winzig kleine) positive Wahrscheinlichkeit. Außerdem sind echte Messwerte gerundet. Für Bereiche nahe am Mittelwert beschreibt das Modell die Daten aber sehr gut.

#### Ergebnis

**a)** 169 cm und 183 cm **b)** $\approx 0{,}0228$ **c)** etwa $2{,}73$, also rund 3 **d)** Das Modell lässt auch unmögliche Werte zu.

<!-- pruefen: w1 = 169 -->
<!-- pruefen: w2 = 183 -->
<!-- pruefen: anteil = 0,0228 -->
<!-- pruefen: anzahl = 2,73 -->
