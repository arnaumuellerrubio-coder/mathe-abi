---
titel: Teil A Analysis – ohne Hilfsmittel
untertitel: Vier kurze Aufgaben wie im hilfsmittelfreien Prüfungsteil
sachgebiet: analysis
teil: A
be: 20
zeit: ca. 35 min
themen: funktionenscharen, produkt-kettenregel, e-funktion, stammfunktionen, bestimmtes-integral, monotonie-extrempunkte, ableitungsregeln-grundlagen
vorlage: 2025MerhoehtAAnalysis11
stichworte: Abi, Teil A, hilfsmittelfrei, ohne Taschenrechner, Schar, Symmetrie, Integral, Ableitungsgraph, Tangente
---

## So gehst du vor {#vorgehen}

Im Teil A gibt es weder Taschenrechner noch Formelsammlung. Die Zahlen sind deshalb so gewählt, dass sie im Kopf oder mit kurzer Rechnung aufgehen. Nimm dir pro Aufgabe etwa $8$ bis $10$ Minuten.

## Aufgaben

### 1) Eine Schar durch den Ursprung · 5 BE {#schar .abi}

Gegeben ist die Schar $f_a(x) = 2x \cdot e^{-ax^2}$ mit $a > 0$.

**a)** Zeige, dass alle Graphen der Schar im Ursprung dieselbe Steigung haben.

**b)** Zeige, dass alle Graphen punktsymmetrisch zum Ursprung sind.

#### Hinweis

a) Produkt- und Kettenregel, dann $x = 0$ einsetzen. b) Prüfe $f_a(-x) = -f_a(x)$.

#### Lösungsweg

**a)** $f_a'(x) = 2e^{-ax^2} + 2x \cdot (-2ax)\,e^{-ax^2} = e^{-ax^2}(2 - 4ax^2)$, also $f_a'(0) = 2$ für jedes $a$.

**b)** $f_a(-x) = 2(-x)\,e^{-a(-x)^2} = -2x\,e^{-ax^2} = -f_a(x)$.

#### Ergebnis

a) Alle Graphen haben im Ursprung die Steigung $2$. b) $f_a(-x) = -f_a(x)$, also punktsymmetrisch zum Ursprung.

<!-- pruefen: f'(0) = 2 -->
<!-- pruefen: punktsymmetrisch = ja -->

### 2) Integrale · 5 BE {#integral .abi}

**a)** Berechne $\displaystyle\int_0^2 \big(3x^2 - 2x + 1\big)\,dx$.

**b)** Bestimme $b > 0$ so, dass $\displaystyle\int_0^b 2x\,dx = 9$ gilt.

#### Hinweis

Stammfunktionen: $x^3 - x^2 + x$ und $x^2$.

#### Lösungsweg

**a)** $\Big[x^3 - x^2 + x\Big]_0^2 = 8 - 4 + 2 = 6$.

**b)** $\Big[x^2\Big]_0^b = b^2 = 9$, mit $b > 0$ also $b = 3$.

#### Ergebnis

a) $6$ b) $b = 3$

<!-- pruefen: I = 6 -->
<!-- pruefen: b = 3 -->

### 3) Vom Ableitungsterm zum Graphen · 5 BE {#ableitung .abi}

Für die Ableitung einer Funktion $f$ gilt $f'(x) = (x - 1)^2(x + 2)$.

Gib an, an welchen Stellen der Graph von $f$ waagerechte Tangenten hat, und entscheide jeweils, ob dort ein Hochpunkt, ein Tiefpunkt oder ein Sattelpunkt vorliegt.

#### Hinweis

Achte auf den Vorzeichenwechsel von $f'$. Ein Quadrat ändert sein Vorzeichen nicht.

#### Lösungsweg

$f'(x) = 0$ für $x = -2$ und $x = 1$.

- Bei $x = -2$: Für $x < -2$ ist $x + 2 < 0$, also $f' < 0$; für $x > -2$ (nahe $-2$) ist $f' > 0$. Vorzeichenwechsel von $-$ nach $+$: **Tiefpunkt**.
- Bei $x = 1$: $(x - 1)^2 \ge 0$ und $x + 2 > 0$, also ist $f' \ge 0$ links und rechts von $1$. Kein Vorzeichenwechsel: **Sattelpunkt**.

#### Ergebnis

Waagerechte Tangenten bei $x = -2$ (Tiefpunkt) und $x = 1$ (Sattelpunkt).

<!-- pruefen: x_T = -2 -->
<!-- pruefen: x_S = 1 -->

### 4) Tangente an eine e-Funktion · 5 BE {#tangente .abi}

Gegeben ist $g(x) = e^{2x - 2}$. Bestimme eine Gleichung der Tangente an den Graphen von $g$ im Punkt $(1 \mid g(1))$ und berechne, wo sie die $x$-Achse schneidet.

#### Hinweis

Kettenregel: $g'(x) = 2e^{2x - 2}$. $e^0 = 1$.

#### Lösungsweg

$g(1) = e^0 = 1$, $g'(1) = 2e^0 = 2$.

$t(x) = 2(x - 1) + 1 = 2x - 1$. Nullstelle: $2x - 1 = 0 \Rightarrow x = \tfrac12$.

#### Ergebnis

Tangente $t(x) = 2x - 1$, sie schneidet die $x$-Achse bei $x = \tfrac12$.

<!-- pruefen: m = 2 -->
<!-- pruefen: n = -1 -->
<!-- pruefen: x_0 = 1/2 -->
