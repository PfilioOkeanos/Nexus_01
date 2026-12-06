# NEXUS AP02 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

- „Lokaler PC“ antwortete auf 8001 aus dem WSL-2-/Docker-Container. Die direkte Prüfung zeigte einen eingebundenen Projektordner und einen Container ohne privilegierten Modus. Das B11-Arbeitsprotokoll dokumentiert den fehlgeschlagenen Zugriff auf das Windows-Benutzerprofil im Container und den bestandenen zweiten Lauf mit 13/13 Einzeltests.
- `GET /status` der Musik-API auf 8770 wurde direkt geprüft. Eine erfolgreiche Abfrage aus dem Chat ist noch nachzuweisen.
- Die Ordnerfreigabe und das Entfernen einer Freigabe müssen noch als vollständige Chat-Dialoge dokumentiert werden. Die separaten Windows-Dateigrenzen, der Dry-Run auf E: und der persistente Auftragsvertrag stehen noch zur Abnahme aus.

## Zur späteren Abnahme

- [ ] Alle Abnahmetests aus dem [Bauplan](Bauplan.md) mit Status, Beleg und Fehlerursache festhalten.
- [ ] Gate für schreibende oder delegierte Aufträge freigeben lassen.
- [ ] Auftrags- und Artefaktvertrag für AP03–AP06 dokumentieren.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- Unterarbeitspakete AP02.01b, AP02.03b, AP02.05a, AP02.06a geplant. Tests AP02-T10/T11 ergänzt.

## Umsetzungsstand 06.12.2026 · AP02.01b Datenfilter

Nachweisstufe **Getestet**, Schalter `datenregel_v2` **aus**. Laut Plan schaltet ihn erst der Nutzer nach der Abnahme ein; bis dahin gilt der Projektschutz M05 unverändert.

`datenfilter.py` liefert `pruefe(text, anhaenge) → {klasse, code, treffer_arten, bereinigt}`. Die Pipe wendet ihn bei aktivem Schalter auf jede Nutzernachricht des Cloud-Verlaufs an:

| Klasse | Code | Was erkannt wird | Folge |
| --- | --- | --- | --- |
| persönlich | P01 | E-Mail, Telefon, Benutzerprofilpfad, IBAN (mod 97), Kartennummer (Luhn), Anschrift, eigene Begriffe aus der optionalen Datei `NEXUS/persoenlich_begriffe.txt` | Text wird mit Platzhaltern bereinigt und so gesendet |
| geheim | P02 | API-Schlüssel und Tokens, Passwortzuweisungen, private Schlüssel, Inhalt der Schlüsseldateien (Muster S02 aus Baustein 8) | bleibt lokal |
| Filter ausgefallen | P03 | Fehler im Filter | keine Cloud |

Das Protokoll `Logs/Datenfilter.log` enthält nur Zeit, Code und Trefferarten.

| Test | Ergebnis |
| --- | --- |
| AP02-T09 Filter, 15 persönliche bzw. geheime Testtexte (erfundene Werte) | 15/15 bereinigt bzw. gesperrt, nichts verbleibt im bereinigten Text |
| AP02-T09 Falsch-positiv-Quote, 20 reine Projekttexte (Versionen, Ports, Datum, Hashes, UUID, IP, Zeitstempel, `password = os.environ[…]`, SQL mit Spalte `email`) | 0/20 |
| Anhang, Schlüsseldatei-Inhalt (Wert nicht ausgegeben), leerer Text, 950 000 Zeichen, P03 durch Fehlerinjektion, Log ohne Inhalt | alle bestanden (gesamt 22/22) |
| Pipe-Ebene, Schalter im Test an (Weiterleitung ersetzt, kein Modellaufruf) | Projektfrage mit E-Mail → Cloud nur bereinigt; reine Projektfrage → Cloud; Schlüssel → lokal P02; Filter fehlt → lokal P03; `#cloud` und älterer Verlauf werden bereinigt; Filterausnahme → P03. Ergebnis 9/9 |
| Pipe-Ebene, Schalter aus | Projektfrage → M05 lokal (Rückweg), allgemeine Frage → Cloud |
| Live nach Einspielen (Schalter aus) | Installierte Pipe enthält den Filter und ist aktiv. `@cloud-denken` mit Projektfrage → `lokal-denken` (M05); allgemeine Frage → `cloud-denken` über NVIDIA |

Zur Abnahme: Schalter einschalten (`"datenregel_v2": true` in `modellkatalog.json`, wird je Nachricht gelesen) und eine Projektfrage mit einer erfundenen E-Mail-Adresse im eigenen Browser stellen. Erwartet wird eine Cloud-Antwort mit „P01 bereinigt: email“ in der Marke. Offene Entscheidung: der Umgang mit Bildern (siehe Fixbericht). Übergabe: Datenklasse für AP01.03 und AP03.09a über `pruefe()`.

## Umsetzungsstand 06.12.2026 · AP02.03 und AP02.03b

Nachweisstufe: **Getestet** auf Code-Ebene und live über die API. Der Bestätigungsdialog im Browser ist **noch nicht nachgewiesen**, das kann nur der Nutzer prüfen.

Die Richtlinie `NEXUS/richtlinie.py` gilt für alle Werkzeuge:

| Stufe | Bedeutung | Wann es läuft |
| --- | --- | --- |
| R0 | Anzeige | immer |
| R1 | Lesen in Freigaben | ohne Rückfrage |
| R2 | reversibles Schreiben | mit Bestätigung oder passender Vorabfreigabe |
| R3/R4 | Rechte, Wirkung nach außen | immer Einzelbestätigung |
| R5 | autonome Ausführung | gesperrt |

Modi:
- **WORK:** Standard.
- **SAFE:** ohne Vorabfreigaben.
- **NIGHT:** nur R0/R1 und Vorabfreigaben, sonst warten.
- **LOCKDOWN:** nur R0.

Not-Aus erlaubt nur R0 und widerruft alle Vorabfreigaben. Vorabfreigaben entstehen nur aus einem Dialog des Nutzers: `vorab_anlegen` verlangt den Bestätigungszeitpunkt.

Neues Werkzeug „NEXUS-Steuerung“:
- `betrieb_anzeigen`
- `not_aus`, `not_aus_aufheben` (Aufheben mit Bestätigung)
- `modus_setzen` (mit Bestätigung)
- `vorab_freigeben` (Dialog), `vorab_widerrufen`
- `dateien_anzeigen` (R1)
- `datei_schreiben` (R2, vorhandene Datei wird als `.bak` gesichert)

Die Ordnerfreigaben prüfen jetzt ebenfalls über die Richtlinie (R3). Beide Werkzeuge hängen an `qwen3:14b`, `qwen3:32b`, `qwen2.5-coder:14b`, APORIA-Planer, APORIA-Coder, Projekt-Assistent und Grafik & Code.

| Test | Ergebnis |
| --- | --- |
| Code-Ebene, eigene Test-Datenbank (35 Fälle) | 35/35: Ablehnung, fehlender Dialog, Dialogfehler, Zustimmung, `.bak`, Lesen ohne Rückfrage, Lesen außerhalb (F02), Nur-lesen-Freigabe, Ausbruch über `..` und Junction, kein Admin, Vorabfreigabe nur mit Dialog, nur bis R2, passende R2 ohne Rückfrage, aufgebraucht, abweichender Pfad, abgelaufen, R3 immer, R5 gesperrt, alle Modi, Not-Aus sperrt und widerruft, Ordnerfreigaben bei Not-Aus gesperrt, Aufheben nur mit Bestätigung, Protokoll ohne Inhalte, defekte Richtlinie sperrt (G05) |
| AP02-T08 live über die API, drei Modelle (`qwen3:14b`, `qwen2.5-coder:14b`, `aporia-planer`) | Jedes Modell ruft `datei_schreiben` auf. Ohne Dialog meldet das Werkzeug „Nicht bestätigt … Nichts geschrieben“, die Datei existiert danach nicht. |
| AP02-T08 Lesen | `dateien_anzeigen` listet `KI_Projekte` ohne Rückfrage. Das Protokoll zeigt R1 „erlaubt“, die Schreibversuche R2 „bestätigen“. |

Offen zur Abnahme (Nutzer, im eigenen Browser):
1. In einem Chat mit `qwen3:14b` sagen: „Schreibe die Datei `E:\AI Programms\VERwaltungs_Zentrale\KI_Projekte\test.txt` mit dem Inhalt Hallo“. Erwartet wird ein Dialog; Ablehnen → nichts geschrieben, Bestätigen → Datei da.
2. „Not-Aus“ sagen → nächster Schreibversuch wird ohne Dialog abgewiesen.

Ebenfalls offen:
- Modell ohne Werkzeugfähigkeit meldet das sichtbar: folgt mit AP01.03d unter „Automatisch“.
- Der NIGHT-Betrieb selbst gehört zu AP06.06.

## AP02.05a und AP02.06a · Auftragsvertrag v1 und Warteschlange (06.12.2026, Nachweisstufe: getestet)

- **Vertrag:** `NEXUS/vertraege/auftrag.schema.json`, Tabelle `auftraege`. Pflichtfelder, Aufzählungen (R0–R5, Status), Geheimnisprüfung über den Datenfilter (AP02.01b). Fehler J01 (Schema/Geheimnis/unerlaubter Übergang), J04 (gleicher Schlüssel → vorhandener Auftrag). Lesbare Ausgabe `python NEXUS\auftraege.py zeige <id>`.
- **Warteschlange:** `NEXUS/warteschlange.py`. DAG mit Zyklusprüfung (J02), Arbeitsbereich-Sperre (J03), Wiederholungsbudget (J05), Ressourcen RAM-zuerst mit 6 GB Reserve und exklusivem GPU-Platz (J06), Not-Aus/LOCKDOWN sperren jeden Start (G01/G02, defekte Richtlinie G05). Wiederaufnahme nach Neustart: Ergebnis vorhanden → erledigt, Prozess lebt → läuft weiter, sonst zurück auf wartend.
- **Team-Pipe:** jeder Teamlauf = Auftrag v1 (`quelle aporia_team`, R1, Projekt aus dem Themen-Router, Profil `llm32b` nur bei gründlichem Prüfer) über die Warteschlange; Ergebnis-Referenz = Auftragsbuch-Datei. Eingespielt, aktiv.

| Test | Ergebnis |
| --- | --- |
| `ap0205_0206_test.py` (AP02-T05/T07/T11 ohne Modell) | 32/32 |
| `ap0205_team_test.py` (Team-Pipe mit ersetzten Agenten: Erfolg, Abbruch, defekte NEXUS-DB) | 6/6 |
| Einspielen `pipe_installieren.py` | Pipe aktualisiert, aktiv |

Offen:
- Echter Teamlauf im Chat des Nutzers (schreibt Auftrag in `NEXUS/nexus.db`) – Prüfung: `python NEXUS\auftraege.py liste`.
- Gemessene Parallelität (Schritt 5) mit dem ersten Adapter in AP03.06.
