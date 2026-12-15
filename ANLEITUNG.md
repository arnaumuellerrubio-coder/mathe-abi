# Neuen Themenblock anlegen

Jeder Themenblock ist **eine Textdatei** im Ordner `inhalte/`. Programmieren musst du dafür nicht. Am einfachsten kopierst du die Musterdatei `inhalte/stochastik/bedingte-wahrscheinlichkeit.md` und änderst sie.

## 1. Datei anlegen

Lege die Datei im passenden Ordner an, zum Beispiel:

```
inhalte/analysis/ableitungsregeln.md
inhalte/stochastik/binomialverteilung.md
inhalte/geometrie/geraden-im-raum.md
```

Der Dateiname wird Teil des Links. Verwende deshalb nur Kleinbuchstaben, Zahlen und Bindestriche und keine Umlaute (`ae` statt `ä`). Jeder Dateiname darf nur einmal vorkommen.

## 2. In der Themenliste eintragen

Öffne `inhalte/index.json` und trage den Pfad im richtigen Bereich ein. Die Reihenfolge hier ist die Reihenfolge auf der Startseite.

```json
{
  "id": "stochastik",
  "titel": "Stochastik",
  "bloecke": [
    "stochastik/bedingte-wahrscheinlichkeit.md",
    "stochastik/binomialverteilung.md"
  ]
}
```

Achte auf die Kommas zwischen den Einträgen. Nach dem letzten Eintrag steht kein Komma.

## 3. Aufbau der Datei

````markdown
---
titel: Binomialverteilung
untertitel: Bernoulli-Ketten, Formel von Bernoulli, kumulierte Wahrscheinlichkeiten
stichworte: Bernoulli, Trefferwahrscheinlichkeit, binomialverteilt
---

## Worum geht's {#worum}
Kurze Erklärung: worum es geht und wann man es braucht.

## Definitionen und Formeln {#formeln .formeln}
Formeln, sauber gesetzt …

## Beispiel: Glücksrad {#beispiel .beispiel}
Eine durchgerechnete Aufgabe mit kommentierten Schritten …

## Aufgaben

### Titel der ersten Aufgabe {#kurzer-name .basis}
Aufgabentext …

#### Hinweis
Ein Tipp, der weiterhilft, ohne alles zu verraten.

#### Lösungsweg
Die ausführliche Rechnung.

#### Ergebnis
Nur die Ergebnisse.
<!-- pruefen: P(X=3) = 0,2503 -->

### Titel der zweiten Aufgabe {#anderer-name .mittel}
…
````

**Die Regeln dazu:**

- **Kopf** (zwischen den `---`): `titel` ist Pflicht. `untertitel` und `stichworte` helfen bei der Suche.
- **`##` Überschriften** sind die Abschnitte der Seite. Die Reihenfolge ist: Erklärung → Formeln → Beispiel → Aufgaben.
  - `.formeln` bekommt einen blauen Kasten.
  - `.beispiel` bekommt einen hellgelben Kasten.
- **`## Aufgaben`** muss genau so heißen. Darunter ist jede `###`-Überschrift eine Aufgabe.
- **Jede Aufgabe braucht in den geschweiften Klammern:**
  - eine **ID** wie `{#spamfilter …}`: kurz und eindeutig, nur Kleinbuchstaben und Bindestriche. Ändere sie später nicht mehr, sonst verlieren alle ihren „erledigt“-Haken.
  - eine **Schwierigkeit**: `.basis`, `.mittel` oder `.abi`. Sortiere die Aufgaben von leicht nach schwer, 5–8 Aufgaben pro Block.
  - optional `.unsicher`, wenn du dir bei der Lösung nicht sicher bist. Die Aufgabe bekommt dann den Hinweis „Lösung ungeprüft“.
- **`####` Teile einer Aufgabe:** `Hinweis`, `Lösungsweg`, `Ergebnis`. In dieser Reihenfolge werden sie auch aufgedeckt. Du kannst mehrere `#### Hinweis` hintereinander schreiben.
- **Teilaufgaben** schreibst du als eigene Absätze: `**a)** …`, dann eine Leerzeile, dann `**b)** …`.

## 4. Formeln

Formeln stehen zwischen Dollarzeichen und werden in LaTeX geschrieben.

| Du schreibst | Ergebnis |
|---|---|
| `$P_B(A)$` | Formel im Text |
| `$$P_B(A) = \frac{P(A \cap B)}{P(B)}$$` | Formel in eigener Zeile, zentriert |
| `$\overline{A}$` | Gegenereignis A quer |
| `$0{,}25$` | Dezimalkomma ohne Lücke. Wichtig: immer `{,}` schreiben, nicht `,` |
| `$P(A \cap B)$`, `$\cup$`, `$\cdot$`, `$\neq$`, `$\approx$`, `$\geq$` | ∩ ∪ · ≠ ≈ ≥ |
| `$12\,\%$` | Prozent in einer Formel (`\%` mit Backslash) |
| `\$` | ein echtes Dollarzeichen |

**Lange Rechnungen** brichst du um, damit sie auf dem Handy passen. `&` markiert, woran die Zeilen ausgerichtet werden, `\\` ist der Zeilenumbruch:

```
$$\begin{aligned} P(T) &= 0{,}02 \cdot 0{,}95 + 0{,}98 \cdot 0{,}1 \\ &= 0{,}019 + 0{,}098 = 0{,}117 \end{aligned}$$
```

## 5. Baumdiagramm

Jede Zeile ist ein Knoten im Format `Beschriftung: Wahrscheinlichkeit am Ast`. Mit Einrückung (zwei Leerzeichen) legst du fest, wo ein Knoten hängt:

````
```baum
$K$: 0,02
  $T$: 0,95
  $\overline{T}$: 0,05
$\overline{K}$: 0,98
  $T$: 0,1
  $\overline{T}$: 0,9
```
````

- Steht `@pfade` in der ersten Zeile, rechnet die Seite am Ende jedes Pfades das Produkt aus. Verwende das nur in Lösungen und Beispielen, sonst verrät es die Antwort.
- Wahrscheinlichkeiten dürfen Zahlen (`0,95`), Brüche (`$\frac{9}{19}$`), Formeln (`$P_A(B)$`) oder leer sein.
- Mehr als zwei Stufen gehen auch, du rückst einfach weiter ein.

## 6. Vierfeldertafel

Die Spalten werden mit `|` getrennt, die erste Zeile ist der Kopf. Eine Zeile, die mit `|` beginnt, lässt die Ecke oben links leer. `?` markiert ein gesuchtes Feld.

````
```vierfeldertafel
| $S$ | $\overline{S}$ | Summe
$B$ | 0,25 | ? | 0,4
$\overline{B}$ | ? | ? | ?
Summe | 0,55 | ? | 1
```
````

Zeilen und Spalten mit dem Namen „Summe“ werden automatisch hervorgehoben.

## 7. Funktionsgraph

Pro Zeile eine Funktion. Mit `| gestrichelt` wird sie gestrichelt gezeichnet, zum Beispiel für die Ableitung. Alle weiteren Angaben sind freiwillig:

````
```graph
f(x) = x^3 - 6x^2 + 9x + 1
f'(x) = 3x^2 - 12x + 9 | gestrichelt
x: -0,5 .. 4,5
y: -4 .. 7
punkte: H(1|5); T(3|1)
achsen: x, y
```
````

- **Terme:** `+ - * / ^` und Klammern. Den Malpunkt darfst du weglassen (`3x`, `2(x+1)`). Erlaubt sind außerdem `e`, `pi`, `sqrt`, `exp`, `ln`, `sin`, `cos`, `tan` und `abs`.
- **Variable:** Sie darf auch anders heißen, z. B. `B(t) = -10t^3 + 90t^2` mit `achsen: t, B`.
- **Stückweise Funktionen:** Mehrere Zeilen mit demselben Namen, jede mit Bereich, z. B. `v(t) = 0,6t | [0; 10]` und `v(t) = 6 | [10; 30]`.
- **`x:` und `y:`:** legen den sichtbaren Ausschnitt fest. Ohne `y:` wird er automatisch gewählt.
- **`punkte:`:** werden markiert und beschriftet. Mehrere Punkte trennst du mit `;`. `T_1(2|-4)` stellt die 1 tief. Ein Punkt ohne Namen, z. B. `(1|2)`, wird nur markiert – praktisch, wenn Beschriftungen sich überlappen.
- **`flaeche:`:** färbt eine Fläche ein. `flaeche: f, 0 .. 2` ist die Fläche zwischen $f$ und der $x$-Achse, `flaeche: f, g, -1 .. 2` die Fläche zwischen $f$ und $g$. Mit `| vorzeichen` am Ende werden Teile über und unter der Achse verschieden gefärbt.

Bei einem Tippfehler zeigt die Seite einen roten Hinweis statt des Graphen.

## 8. Ergebnisse prüfen lassen

Unter jedes Ergebnis kommt mindestens eine unsichtbare Kontrollzeile:

```
<!-- pruefen: P_D(B) = 15/29 -->
<!-- pruefen: P(M) = 0,315 -->
<!-- pruefen: unabhängig = nein -->
```

- Brüche werden exakt verglichen.
- Dezimalzahlen werden auf so viele Stellen verglichen, wie du hinschreibst.
- `ja` und `nein` sind für Ja/Nein-Fragen.

Das Prüfskript `tests/nachrechnen.py` rechnet jede Aufgabe noch einmal selbst aus. Die Rechnung für einen neuen Block muss jemand dort ergänzen; frag im Zweifel einfach nach. Dann:

```
python3 tests/nachrechnen.py
```

Das Skript meldet Abweichungen (✗) und fehlende Teile (⚠).

## 9. Abi-Aufgaben (Abi-Training)

Abi-Aufgaben liegen in `inhalte/abi/` und stehen in `inhalte/index.json` unter `"abitraining"` → `"aufgaben"`. Sie haben dasselbe Format wie ein Themenblock, mit ein paar Zusatzangaben im Kopf:

```
---
titel: Biber an der Lahn
untertitel: Logistisches Wachstum – e-Funktion, Symmetrie, Stammfunktion
sachgebiet: analysis
teil: B
hilfsmittel: WTR
be: 40
zeit: ca. 80 min
themen: e-funktion, wachstum-zerfall, funktionenscharen
vorlage: 2024MerhoehtBAnalysisWTR1
---
```

- **sachgebiet:** `analysis`, `geometrie`, `lineare-algebra` oder `stochastik`
- **teil:** `A` (ohne Hilfsmittel) oder `B` (mit Hilfsmitteln, dann `hilfsmittel: WTR` oder `CAS`)
- **themen:** Dateinamen der Themenblöcke ohne `.md`. Auf jeder dieser Themenseiten erscheint dann der Knopf „Abi-Aufgabe starten“.
- **vorlage:** optional, der Code einer IQB-Poolaufgabe, an der sich die Aufgabe orientiert. Die Seite verlinkt dann das Original. Texte und Zahlen müssen trotzdem selbst geschrieben sein.

Statt „Worum geht's“ gibt es meist nur einen Abschnitt `## Material` mit Sachkontext und Funktion. Die Teilaufgaben heißen z. B. `### 1a) Nullstellen · 3 BE {#1a .abi}` – alle mit `.abi`.

## 10. Ansehen und testen

Im Projektordner einen kleinen Webserver starten:

```
python3 -m http.server 8000
```

Dann `http://localhost:8000` im Browser öffnen. Ein Doppelklick auf `index.html` reicht nicht, weil die Seite die Textdateien nachladen muss.

Wenn in deiner Datei etwas nicht stimmt, zum Beispiel eine fehlende ID oder ein fehlendes Ergebnis, steht oben auf der Themenseite ein gelber Kasten „Hinweise zur Datei“. Schau dir die Seite außerdem einmal in schmalem Fenster oder auf dem Handy an.

Siehst du nach einer Änderung noch die alte Version, lade die Seite neu und leere den Cache (Mac: `Cmd` + `Shift` + `R`).
