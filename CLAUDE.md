# Mathe-Abi (Aufgabensammlung)
- Lerntool fürs Mathe-Abi (Hessen), aufgebaut wie ein Mathebuch; später erweiterbar fürs Studium
- Wird als Web-App per Link an Mitschüler geteilt: muss auf Handy, iPad und Laptop gut funktionieren
- Oberfläche auf Deutsch, Formeln mit KaTeX
- Neue Themen nur als neue Inhaltsdatei (`inhalte/…/*.md`) hinzufügen, nicht den Code ändern
- Kein Login, keine personenbezogenen Daten; Fortschritt nur in `localStorage`
- Technisch einfach halten: kein Framework, kein Build-Schritt. Bibliotheken nur per CDN: KaTeX, marked

## Aufbau
- `inhalte/index.json`: Bereiche (Analysis, Stochastik, Geometrie/LA) und Reihenfolge der Themenblöcke
- `inhalte/<bereich>/<id>.md`: ein Themenblock. Format siehe `ANLEITUNG.md` (für Mitschüler geschrieben, bei Formatänderungen mitpflegen)
  - Pro Block: Erklärung → Formeln (`.formeln`) → Beispiel (`.beispiel`) → `## Aufgaben`
  - Pro Aufgabe: `### Titel {#id .basis|.mittel|.abi [.unsicher]}` mit `#### Hinweis` / `#### Lösungsweg` / `#### Ergebnis`
- `js/inhalt.js`: Markdown/Front-Matter-Parser, Formel-Schutz vor marked, Warnungen für Autoren, Register für Zeichner und Aufgaben-Erweiterungen
- `inhalte/abi/*.md`: Abi-Training. Abgewandelte Abi-Aufgaben (eigene Texte und Zahlen, Aufbau wie IQB-Poolaufgaben), Kopf mit `sachgebiet`, `teil`, `hilfsmittel`, `be`, `themen` (Block-IDs → Knopf „Abi-Aufgabe starten“ auf diesen Themenseiten), optional `vorlage` (IQB-Code). Liste in `index.json` unter `abitraining`. Jedes Thema soll mindestens eine Abi-Aufgabe haben
- `inhalte/altklausuren.json`: Liste der IQB-Originalaufgaben (LK) für die Seite `#/altklausuren`. Die PDFs werden nur verlinkt, nicht mitveröffentlicht (Lizenz unklar). Der lokale Ordner `altklausuren/` steht in `.gitignore`
- `js/zeichnen.js`: ```` ```baum ```` und ```` ```vierfeldertafel ```` als SVG/HTML im Browser
- `js/graph.js`: ```` ```graph ```` für Funktionsgraphen (eigener Term-Parser, kein `eval`)
- `THEMENPLAN.md`: alle geplanten Blöcke nach Erlass Q1.1–Q4.1, Inhalte aus den bettermarks-Übungstiteln; Status dort pflegen
- `js/app.js`: Startseite, Themenseite, Suche, Fortschritt, Hash-Routing (`#/thema/<id>[/<anker>]`, `#/abi[/<sachgebiet>]`, `#/altklausuren[/<gebiet>/<teil>]`, `#/suche/<q>`, `#/trainer/…`); Menü: Kopfleiste (Laptop), Tab-Leiste unten (Handy), Seitenleiste/Schublade mit allen Themen
- `js/kern.js`, `js/trainer.js`, `themen/`: Zufallstrainer (Generatoren) aus der ersten Version, als Zusatz auf der Startseite

## Regeln
- Jede Lösung muss stimmen. Jede Aufgabe bekommt `<!-- pruefen: name = wert -->`-Zeilen. Für jeden Block gehört eine unabhängige Rechnung in `tests/nachrechnen.py` (exakt mit `Fraction`, ausgehend von den Aufgabenangaben, nicht vom Lösungsweg). Vor dem Abschluss laufen lassen. Für Analysis gibt es Polynom-Helfer (`poly`, `abl`, `extrema`); Extrema dort per Vorzeichenwechsel bestimmen, nicht per $f''$.
- Bei unsicheren Lösungen `.unsicher` setzen und dem Nutzer sagen.
- Lange Formelketten mit `\begin{aligned}` umbrechen; auf 375 px Breite prüfen, dass nichts seitlich scrollt. Vorzeichentabellen hochkant (Zeile pro Intervall), nicht quer. Spaltenvektoren (`pmatrix`): höchstens zwei Vektoren bzw. eine Vektorgleichung pro Formelzeile.
- Aufgaben-IDs nie umbenennen: Sie sind die Schlüssel für den gespeicherten Fortschritt.
- Apple-Pencil-Schreibfläche ist geplant: als Aufgaben-Erweiterung (`MatheBuch.registriereAufgabenErweiterung`) in eigener Datei, vor `app.js` eingebunden, Zeichnungen lokal unter `<block>/<aufgabe>` speichern.
- Keine Aufgabentexte aus bettermarks, Schulbüchern oder Original-Abis übernehmen; nur eigene Aufgaben. Abi-Training darf Aufbau und Anforderungen einer Poolaufgabe nachbilden, aber mit neuem Kontext, neuen Zahlen und eigenem Wortlaut.

## Starten und prüfen
- Lokal: `python3 -m http.server 8123` → http://localhost:8123 (auch in `.claude/launch.json`); per `file://` laden die Inhalte nicht
- Nachrechnen: `python3 tests/nachrechnen.py`
- Fertigen Block eintragen (index.json + Haken im Themenplan): `python3 tests/eintragen.py analysis/<datei>.md`
- Handy-Check aller Blöcke: im Browser bei 375 px `tests/browsercheck.js` ausführen (meldet seitliches Scrollen, *in sich* scrollende Formeln/Tabellen, KaTeX- und Zeichenfehler)
- Generatoren des Zufallstrainers: http://localhost:8123/tests/pruefung.html
- Der Browser cached JS/CSS hartnäckig: nach Änderungen mit `fetch(datei, {cache:'reload'})` oder Cmd+Shift+R neu laden
- Node ist auf diesem Mac nicht installiert

## Veröffentlichen
- Online: https://arnaumuellerrubio-coder.github.io/mathe-abi/ (GitHub Pages, Repo `arnaumuellerrubio-coder/mathe-abi`, öffentlich, Branch `main`)
- Update hochladen: nach Nachrechnen + Handy-Check `git add -A && git commit -m "…" && git push` – nur wenn der Nutzer es möchte
- GitHub-CLI liegt (ohne Installation) unter `~/.local/share/gh-cli/gh_2.107.0_macOS_arm64/bin/gh`; Git nutzt es nur in diesem Repo als Credential-Helper
- Commits laufen über die noreply-Adresse von GitHub (lokal gesetzt), nicht über die private Mail
- `.nojekyll` nicht löschen: Sonst wandelt Pages die `.md`-Dateien mit Front-Matter in HTML um und die App findet ihre Inhalte nicht
