# NEXUS AP02 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Open Terminal und Unreal-MCP waren beide auf 8000 vorgesehen | Portkorrektur geprüft | Open Terminal auf 8001 und „Lokaler PC“ auf dieselbe URL gestellt. Unreal-MCP ist im APORIA-Projekt auf 8000 konfiguriert. Chat-Gesamttest offen. |
| ERR-005 · Nativer Open-Terminal-Zugriff auf das Windows-Benutzerprofil | Im Containerpfad behoben und laut B11 geprüft | Der Negativtest auf das Windows-Benutzerprofil liefert im Container HTTP 404. Ordnerfreigaben im Chat sowie die eingeschränkten Windows-Rechte für native Adapter separat abnehmen. |
| ERR-009 · Executor und Comfy-Bridge erwarten A: | Offen | Gemeinsame Projektwurzel konfigurieren. Positiver Lauf auf E: und Ablehnung von Zielen außerhalb der Projektfreigabe. |
| Wiederholung nach unklarem Auftragsstatus | Prüfpunkt | Externe ID und Ergebnis zuerst abgleichen. Neustarttest mit exakt einer Ausführung belegen. |

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| W5 Nachtbetrieb gegen Bestätigung ab R2 | AP02.03, AP06.06 | Bestätigung je Aktion ab R2, Nachtbetrieb mit vorab erlaubten R0–R2 | Auftragsgebundene Vorabfreigabe durch den Nutzer (AP02.03b), nur R0–R2, begrenzt, widerrufbar | Widerspruch auflösen ohne Abschwächung | AP06.06 nutzt nur Vorabfreigaben |
| Auftragsvertrag ohne Felder für Rolle, Modell, Skills, Prüfung | AP02.05 | allgemeine Feldliste | Vertrag v1 mit Mindestfeldern (AP02.05a) | Agenten- und Modellarchitektur braucht sie | AP03.06, AP06.04 lesen daraus |
| Parallelität pauschal | AP02.06 | Reserven aus Messwerten, ohne Messverfahren | Messung mit Lastprofilen, exklusiver GPU-Platz, DAG, Schreibsperren (AP02.06a) | Überlastung vermeiden | AP04/AP05 melden Ressourcenprofile |

## Umsetzung 06.12.2026 · AP02.01b Datenfilter

Dateien:
- neu `KI_Daten/NEXUS/datenfilter.py`
- geändert `KI_Daten/Agenten/auto_modell_pipe.py` (Funktion `datenfilter_anwenden`, Valve `FILTER_DATEI`, Aufruf vor jedem Cloud-Versand, auch bei `#cloud`)
- geändert `KI_Daten/Agenten/modellkatalog.json` (eine Zeile `"datenregel_v2": false`)
- geändert Skill `ki-zentrale-pflege`

Sicherungen: `*.vorAP0201b.bak`. Rückweg: Schalter `false` (M05 gilt), notfalls die Sicherungen zurückkopieren und `auto_einrichten.py --kein-standard` ausführen.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Telefonnummer am Satzende („030/12345678.“) nicht erkannt | Behoben, getestet | Der abschließende Punkt sperrte die Erkennung. Jetzt sperrt ein Punkt nur noch, wenn eine Ziffer folgt (Versionen bleiben ausgenommen). Nachtest 22/22, Falsch-positiv weiterhin 0/20. |
| Erster Katalog-Schreibversuch formatierte die ganze Datei neu (645 Zeilen Diff) | Behoben | Aus der Sicherung wiederhergestellt und nur die eine Zeile eingefügt (Diff: 1 Zeile). |
| Pipe-Testfälle 1, 2 und 7 schlugen zuerst fehl | Testaufbau korrigiert | Die Stichwortregeln wählten bei APORIA-Fragen lokal (`planer`/`coder`), bevor Cloud überhaupt in Frage kam. Die Cloud-Rolle wird jetzt mit `@cloud-denken` erzwungen. Ergebnis 9/9. |
| Bilder werden vom Filter nicht geprüft | Offen (Einschränkung) | Nur Text und Textanhänge werden geprüft. Ein Bild mit persönlichen Daten ginge bei aktivem Schalter in die Cloud-Bildrolle. Entscheidung des Nutzers nötig: Bilder ohne Prüfung zulassen oder nur lokal verarbeiten. |

## Umsetzung 06.12.2026 · AP02.03 und AP02.03b (Bau-Reihenfolge Schritt 3)

Dateien:
- neu `KI_Daten/NEXUS/richtlinie.py` (eine Richtlinie, Ablage `NEXUS/nexus.db`, Tabellen `betrieb`, `vorabfreigaben`, `freigabe_log`)
- neu `KI_Daten/Agenten/nexus_steuerung_tool.py` mit Installer `nexus_steuerung_installieren.py`
- geändert `ordnerfreigaben_tool.py` (v1.1.0, Prüfung als R3 über die Richtlinie)
- geändert `Assistenten/assistenten_einrichten.py` (Werkzeuge an die lokalen Chat-Modelle, `function_calling: legacy` für Grundmodelle mit Werkzeugen)

Sicherungen: `*.vorAP0203.bak`. Rückweg: Sicherungen zurückkopieren, beide Installer und `assistenten_einrichten.py` erneut ausführen.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Grundmodelle ohne `function_calling`: `qwen2.5-coder:14b` gab den Werkzeugaufruf als Text aus, `qwen3:14b` antwortete leer | Behoben, getestet | Für Grundmodelle mit Werkzeugen wird `legacy` gesetzt (wie bei den Assistenten). Nachtest: Alle drei Modelle rufen das Werkzeug auf. |
| Plan AP02.03 sah Werkzeuge an „allen“ Modellen vor, B11 erlaubte sie nur lokal | Plan präzisiert | Cloud-Modelle bekommen Werkzeuge erst nach der Abnahme von `datenregel_v2`, weil Werkzeugausgaben (Dateilisten, Inhalte) sonst Projektdaten am Projektschutz vorbei in die Cloud brächten. `llama3.2:3b` und Hintergrund-Agenten ohne Dialog bleiben ausgenommen. |
| Bei abgelaufener und zugleich aufgebrauchter Vorabfreigabe meldet die Richtlinie F03 statt F01 | Hinweis | Der Status „bestätigen“ ist richtig, der Code nennt den letzten geprüften Grund. |

## Umsetzung 06.12.2026 · AP02.05a und AP02.06a (Bau-Reihenfolge Schritt 10)

Dateien:
- neu `KI_Daten/NEXUS/vertraege/auftrag.schema.json`, `KI_Daten/NEXUS/auftraege.py` (Tabelle `auftraege`)
- neu `KI_Daten/NEXUS/warteschlange.py` (Tabellen `warteschlange`, `abhaengigkeiten`, `reservierungen`, `sperren_arbeitsbereich`)
- geändert `KI_Daten/Agenten/aporia_team_pipe.py`: jeder Teamlauf legt einen Auftrag v1 an, reiht ihn ein, startet ihn und meldet Erfolg/Abbruch. NEXUS-Fehler blockieren den Teamlauf nie (try/except, Test T6).
- neu Tests `NEXUS/tests/ap0205_0206_test.py`, `NEXUS/tests/ap0205_team_test.py`

Sicherung: `aporia_team_pipe.py.vorAP0205.bak`. Rückweg: Sicherung zurückkopieren, `python Agenten\pipe_installieren.py`.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Plan AP02.05a: „Router schreibt Aufträge v1“ | Plan präzisiert | Die Pipe „Automatisch“ beantwortet einzelne Chatnachrichten; ein Auftrag je Nachricht würde die Tabelle mit Einzelfragen füllen. Aufträge v1 schreiben Team-Pipe (jetzt) und Adapter (AP03.06). Der Router bleibt beim Sperr-/Verbrauchsbuch (AP01.04a). |
| Teamlauf hat keinen Wiederholungsweg | Festgelegt | Team-Aufträge mit `wiederholungsbudget` 0: Abbruch → `fehlgeschlagen` statt erneutem Start ohne Nutzer. |
| Ressourcenprofile sind Startwerte | Offen | Schritt 5 (gemessene Parallelität) folgt mit dem ersten Adapter (AP03.06); bis dahin konservativ: 6 GB RAM-Reserve, 32b und GPU-Aufträge exklusiv. |
