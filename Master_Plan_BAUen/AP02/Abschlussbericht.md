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
