---
titel: Prognose- und Konfidenzintervalle
untertitel: Sigma-Regeln, Prognoseintervall, Verträglichkeit und Konfidenzintervall
stichworte: Sigma-Regeln, Sigma-Umgebung, Laplace-Bedingung, Prognoseintervall, Vorhersage, relative Häufigkeit, Stichprobe, verträglich, Verträglichkeit, Konfidenzintervall, Vertrauensintervall, Umfrage, Wahlumfrage, Stichprobenumfang, Sicherheitswahrscheinlichkeit, 95 %, 1,96, Q3.2
---

## Worum geht's {#worum}

Bei einer binomialverteilten Zufallsgröße landen die meisten Ergebnisse in der Nähe des Erwartungswerts $\mu$. Die **Sigma-Regeln** sagen, wie viel Prozent in einer Umgebung von $\mu$ liegen.

Damit kann man in **zwei Richtungen** schließen:

- **Prognoseintervall** (von der Wahrscheinlichkeit zur Stichprobe): Du kennst $p$ und sagst voraus, in welchem Bereich das Stichprobenergebnis mit 95 % Wahrscheinlichkeit liegt.
- **Konfidenzintervall** (von der Stichprobe zur Wahrscheinlichkeit): Du kennst nur das Stichprobenergebnis $h$ und schätzt, in welchem Bereich das unbekannte $p$ liegt.

Liegt ein Stichprobenergebnis außerhalb des Prognoseintervalls, sagt man: Es ist mit der Annahme über $p$ **nicht verträglich**.

> **Typischer Fehler:** Das Intervall für die **Anzahl** und das für die **relative Häufigkeit** verwechseln. Für die Anzahl nimmst du $\mu$ und $\sigma$, für den Anteil teilst du beides durch $n$.

## Definitionen und Formeln {#formeln .formeln}

**Sigma-Regeln** – gelten gut, wenn die **Laplace-Bedingung** $\sigma > 3$ erfüllt ist:

| Umgebung | Wahrscheinlichkeit |
|---|---|
| $[\mu - \sigma;\ \mu + \sigma]$ | $\approx 68{,}3\,\%$ |
| $[\mu - 2\sigma;\ \mu + 2\sigma]$ | $\approx 95{,}4\,\%$ |
| $[\mu - 3\sigma;\ \mu + 3\sigma]$ | $\approx 99{,}7\,\%$ |
| $[\mu - 1{,}64\sigma;\ \mu + 1{,}64\sigma]$ | $\approx 90\,\%$ |
| $[\mu - 1{,}96\sigma;\ \mu + 1{,}96\sigma]$ | $\approx 95\,\%$ |
| $[\mu - 2{,}58\sigma;\ \mu + 2{,}58\sigma]$ | $\approx 99\,\%$ |

Dabei ist $\mu = np$ und $\sigma = \sqrt{np(1 - p)}$.

**95 %-Prognoseintervall für die Anzahl:** $[\mu - 1{,}96\sigma;\ \mu + 1{,}96\sigma]$. Weil die Anzahl ganzzahlig ist, nach **innen** runden.

**95 %-Prognoseintervall für die relative Häufigkeit:**

$$\left[p - 1{,}96\sqrt{\tfrac{p(1-p)}{n}};\ p + 1{,}96\sqrt{\tfrac{p(1-p)}{n}}\right]$$

**95 %-Konfidenzintervall** bei einem Stichprobenanteil $h$ (Näherung: $p$ unter der Wurzel durch $h$ ersetzen):

$$\left[h - 1{,}96\sqrt{\tfrac{h(1-h)}{n}};\ h + 1{,}96\sqrt{\tfrac{h(1-h)}{n}}\right]$$

Genauer: alle $p$, für die $|h - p| \le 1{,}96\sqrt{\frac{p(1-p)}{n}}$ gilt (quadratische Ungleichung). Frag deine Lehrkraft, welche Version ihr benutzt.

**Faustregel:** Für ein halb so breites Intervall braucht man den **vierfachen** Stichprobenumfang.

## Beispiel: Münzwurf {#beispiel .beispiel}

**Aufgabe:** Eine Münze wird 100-mal geworfen. Bestimme das 95 %-Prognoseintervall für die Anzahl der Wappen.

**Kennwerte:** $\mu = 100 \cdot 0{,}5 = 50$ und $\sigma = \sqrt{100 \cdot 0{,}5 \cdot 0{,}5} = 5$. Laplace-Bedingung: $5 > 3$ ✓

**Intervall:**

$$\begin{aligned} 50 - 1{,}96 \cdot 5 &= 40{,}2 \\ 50 + 1{,}96 \cdot 5 &= 59{,}8 \end{aligned}$$

Nach innen gerundet: **41 bis 59 Wappen**. Mit etwa 95 % Wahrscheinlichkeit liegt die Anzahl in diesem Bereich. (Mit der Binomialverteilung genau gerechnet: $P(41 \le X \le 59) \approx 0{,}9431$.)

<!-- pruefen: unten = 41 -->
<!-- pruefen: oben = 59 -->
<!-- pruefen: exakt = 0,9431 -->

## Aufgaben {#aufgaben}

### Sigma-Umgebung {#sigma .basis}

Ein Würfel mit vier Seiten (Tetraeder) wird 400-mal geworfen. $X$ ist die Anzahl der Würfe mit der Augenzahl 1, also $p = 0{,}25$.

**a)** Berechne $\mu$ und $\sigma$ und prüfe die Laplace-Bedingung. Runde $\sigma$ auf vier Nachkommastellen.

**b)** Gib die $2\sigma$-Umgebung von $\mu$ als Bereich ganzer Zahlen an.

**c)** Mit welcher Wahrscheinlichkeit liegt $X$ nach der Sigma-Regel in diesem Bereich? Vergleiche mit dem exakten Wert $P(83 \le X \le 117)$ aus dem Taschenrechner (auf vier Nachkommastellen).

#### Hinweis

b) $\mu \pm 2\sigma$ berechnen und nach innen runden.

#### Lösungsweg

**a)** $\mu = 400 \cdot 0{,}25 = 100$

$$\sigma = \sqrt{400 \cdot 0{,}25 \cdot 0{,}75} = \sqrt{75} \approx 8{,}6603$$

$8{,}66 > 3$: Laplace-Bedingung erfüllt.

**b)** $100 \pm 2 \cdot 8{,}6603$ ergibt $[82{,}68;\ 117{,}32]$, also **83 bis 117**.

**c)** Sigma-Regel: etwa $95{,}4\,\%$. Exakt: $P(83 \le X \le 117) \approx 0{,}9569$. Die Regel ist eine gute Näherung.

#### Ergebnis

**a)** $\mu = 100$, $\sigma \approx 8{,}6603$ **b)** 83 bis 117 **c)** etwa $95{,}4\,\%$, exakt $\approx 0{,}9569$

<!-- pruefen: sigma = 8,6603 -->
<!-- pruefen: unten = 83 -->
<!-- pruefen: oben = 117 -->
<!-- pruefen: exakt = 0,9569 -->

### Prognoseintervall für einen Anteil {#prognose .basis}

60 % aller Kundinnen und Kunden eines Online-Shops bezahlen per App. Es werden 500 zufällig ausgewählte Bestellungen untersucht.

Bestimme das 95 %-Prognoseintervall für den Anteil der App-Zahlungen. Runde auf vier Nachkommastellen.

#### Hinweis

$p = 0{,}6$, $n = 500$. Radius: $1{,}96\sqrt{\frac{p(1-p)}{n}}$.

#### Lösungsweg

$$\begin{aligned} r &= 1{,}96 \cdot \sqrt{\tfrac{0{,}6 \cdot 0{,}4}{500}} \\ &\approx 1{,}96 \cdot 0{,}021909 \approx 0{,}0429 \end{aligned}$$

Intervall: $[0{,}6 - 0{,}0429;\ 0{,}6 + 0{,}0429] = [0{,}5571;\ 0{,}6429]$.

Zwischen etwa 55,7 % und 64,3 % der untersuchten Bestellungen werden mit 95 % Wahrscheinlichkeit per App bezahlt.

#### Ergebnis

$[0{,}5571;\ 0{,}6429]$

<!-- pruefen: unten = 0,5571 -->
<!-- pruefen: oben = 0,6429 -->

### Verträglichkeit {#vertraeglich .mittel}

Ein Fitnessstudio wirbt: „90 % unserer Mitglieder sind zufrieden.“ Bei einer Befragung von 200 zufällig ausgewählten Mitgliedern sind 170 zufrieden.

Untersuche, ob dieses Ergebnis mit der Werbeaussage verträglich ist (Sicherheit 95 %).

#### Hinweis

Prognoseintervall für den Anteil mit $p = 0{,}9$ bestimmen und prüfen, ob $h = \frac{170}{200}$ darin liegt.

#### Lösungsweg

$h = \frac{170}{200} = 0{,}85$.

$$\begin{aligned} r &= 1{,}96 \cdot \sqrt{\tfrac{0{,}9 \cdot 0{,}1}{200}} \approx 0{,}0416 \end{aligned}$$

Prognoseintervall: $[0{,}8584;\ 0{,}9416]$.

$0{,}85$ liegt **links außerhalb**. Das Ergebnis ist mit der Werbeaussage **nicht verträglich** – der tatsächliche Anteil ist vermutlich kleiner als 90 %.

#### Ergebnis

Prognoseintervall $[0{,}8584;\ 0{,}9416]$; $0{,}85$ liegt außerhalb, also nicht verträglich.

<!-- pruefen: unten = 0,8584 -->
<!-- pruefen: vertraeglich = nein -->

### Wie viele befragen? {#umfang .mittel}

Ein Meinungsforschungsinstitut erwartet, dass etwa die Hälfte der Befragten einer Aussage zustimmt ($p = 0{,}5$). Das 95 %-Prognoseintervall für den Anteil soll höchstens $\pm 3$ Prozentpunkte breit sein.

Wie viele Personen müssen mindestens befragt werden?

#### Hinweis

$1{,}96\sqrt{\frac{0{,}25}{n}} \le 0{,}03$ nach $n$ auflösen.

#### Lösungsweg

$$\begin{aligned} 1{,}96 \cdot \frac{0{,}5}{\sqrt{n}} &\le 0{,}03 \\ \sqrt{n} &\ge \frac{1{,}96 \cdot 0{,}5}{0{,}03} \approx 32{,}67 \\ n &\ge 1067{,}1 \end{aligned}$$

Es müssen mindestens **1068 Personen** befragt werden. Deshalb haben viele Umfragen etwa 1000 Befragte.

#### Ergebnis

mindestens 1068 Personen

<!-- pruefen: n = 1068 -->

### Konfidenzintervall {#konfidenz .abi}

Bei einer Umfrage unter 800 zufällig ausgewählten Jugendlichen geben 280 an, täglich mehr als drei Stunden am Handy zu sein.

**a)** Bestimme ein 95 %-Konfidenzintervall für den Anteil $p$ aller Jugendlichen mit dieser Angabe. Verwende die Näherung mit $h$ unter der Wurzel. Runde auf vier Nachkommastellen.

**b)** Bestimme das Intervall genauer, indem du die Ungleichung $|h - p| \le 1{,}96\sqrt{\frac{p(1 - p)}{800}}$ nach $p$ löst. Runde auf vier Nachkommastellen.

#### Hinweis

b) Quadrieren: $(h - p)^2 = 1{,}96^2 \cdot \frac{p(1 - p)}{800}$. Das ist eine quadratische Gleichung in $p$ – die beiden Lösungen sind die Intervallgrenzen.

#### Lösungsweg

$h = \frac{280}{800} = 0{,}35$.

**a)**

$$r = 1{,}96 \cdot \sqrt{\tfrac{0{,}35 \cdot 0{,}65}{800}} \approx 0{,}0331$$

Intervall: $[0{,}3169;\ 0{,}3831]$.

**b)**

$$(0{,}35 - p)^2 = 0{,}0048020 \cdot p(1 - p)$$

Ausmultiplizieren und mit der $pq$-Formel bzw. dem Taschenrechner lösen:

$p_1 \approx 0{,}3177$ und $p_2 \approx 0{,}3837$.

Die Näherung aus a) ist also auf etwa eine Tausendstel genau.

#### Ergebnis

**a)** $[0{,}3169;\ 0{,}3831]$ **b)** $[0{,}3177;\ 0{,}3837]$

<!-- pruefen: a_unten = 0,3169 -->
<!-- pruefen: a_oben = 0,3831 -->
<!-- pruefen: b_unten = 0,3177 -->
<!-- pruefen: b_oben = 0,3837 -->

### Wahlumfrage {#wahl .abi}

Vor einer Bürgermeisterwahl mit zwei Kandidierenden werden 1000 Wahlberechtigte befragt. 520 wollen Kandidatin A wählen.

**a)** Bestimme ein 95 %-Konfidenzintervall für den Stimmenanteil von A (Näherung mit $h$). Runde auf vier Nachkommastellen.

**b)** Eine Zeitung titelt: „A gewinnt sicher!“ Beurteile diese Aussage.

**c)** Angenommen, der Stimmenanteil in der Umfrage bleibt bei 52 %. Wie viele Personen müsste man mindestens befragen, damit die linke Intervallgrenze über 50 % liegt?

#### Hinweis

c) Der Radius $1{,}96\sqrt{\frac{0{,}52 \cdot 0{,}48}{n}}$ muss kleiner als $0{,}02$ sein.

#### Lösungsweg

**a)**

$$r = 1{,}96 \cdot \sqrt{\tfrac{0{,}52 \cdot 0{,}48}{1000}} \approx 0{,}0310$$

Intervall: $[0{,}4890;\ 0{,}5510]$.

**b)** Das Intervall enthält auch Anteile unter 50 %. Mit der Umfrage ist ein Sieg von A also **nicht gesichert**.

**c)**

$$\begin{aligned} 1{,}96 \cdot \sqrt{\tfrac{0{,}2496}{n}} &< 0{,}02 \\ \tfrac{0{,}2496}{n} &< \left(\tfrac{0{,}02}{1{,}96}\right)^2 \\ n &> 0{,}2496 \cdot 98^2 \approx 2397{,}2 \end{aligned}$$

Man müsste mindestens **2398 Personen** befragen.

#### Ergebnis

**a)** $[0{,}4890;\ 0{,}5510]$ **b)** nicht gesichert, das Intervall reicht unter 50 % **c)** mindestens 2398

<!-- pruefen: unten = 0,4890 -->
<!-- pruefen: oben = 0,5510 -->
<!-- pruefen: sicher = nein -->
<!-- pruefen: n = 2398 -->
