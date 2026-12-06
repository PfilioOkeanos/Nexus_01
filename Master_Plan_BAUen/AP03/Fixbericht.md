# NEXUS AP03 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| ERR-004 · Dauerhaftes Vorlesen | Offen | Gespräch kurz halten, Vorlesen separat wählen und eine laufende Ausgabe abbrechen können. |
| ERR-007 · Delegation bisher nicht durchgehend belegt | Offen | Codex und Claude Code über denselben Auftragsvertrag testen. Diff und unabhängigen Testbericht zurückgeben. |
| ERR-008 · Veraltete Wissensquellen, doppelte Definitionen | Offen | Ursprüngliche Quellen aktualisieren, Import und Wiederaufnahme prüfen. Leere Sammlung und doppelte Debug-Quelle erst nach Zuordnungsprüfung bereinigen. |
| ERR-010 · Antigravity-CLI kann nach Update fehlen | Bestand erneut belegt | V1.2 dokumentiert Neuinstallation und Prüfung. Vor einer Delegation Version und ausführbaren Pfad prüfen. |

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| W4 Stichwort-Router und Kontextanalyse als konkurrierende Instanzen | AP03.01, AP03.09 | Router und Pipe entscheiden je selbst per Stichwort | Ein Auftragsprofil (AP03.09a), Router und Pipe sind Nutzer, Stichwörter nur Rückfall | Eine Entscheidungsinstanz | AP01.03a/c, AP03.04b |
| W11 Selbstbewertung möglich | AP03.06 | lokaler Analyst und Prüfer im Reflexions-Job | Lehrer und Prüfer nie identisch mit dem geprüften Modell, deterministische Tests haben Vorrang | Aussagekraft der Bewertung | AP03.06b, AP03.10 |
| Agentenrollen an feste Modelle gebunden | AP03.01 | Rolle = Open-WebUI-Modell mit festem Grundmodell | Agentenregister trennt Rolle und Modell (AP03.01b) | Architekturgrundsatz | AP01.03c wählt Modell je Auftrag |
| Alle Skills werden mitgeschickt | AP03.03 | feste Zuordnung je Modell (B8) | Skill-Register, Auswahl nach Profil | Kontingent und Kontextgröße | AP03.03b |
| Lernen ohne Ursachenzuordnung | AP03.06 | Mängel zählen, Vorschläge | Ursachen zuerst, nur Modellursachen ins Modell-Leistungsbuch, Lernstufen L0–L5 | faire Auslese | AP03.06a–c |

## Umsetzung 06.12.2026 · AP03.09a Auftragsprofil aus dem Kontext (Bau-Reihenfolge Schritt 5)

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Plan sah einen eigenen Filter `auftragsprofil_filter.py` vor dem Themen-Router vor | Plan geändert | Ein zusätzlicher Filter hätte einen zweiten Modellaufruf pro Nachricht bedeutet (RAM/VRAM, Hinweis des Nutzers). Stattdessen erzeugt die Pipe das Profil **einmal** und gibt das Projekt per `thema_fest` an den Themen-Router weiter, ein bestehender Mechanismus aus dem Team-Ablauf. Modellwahl und Wissen kommen damit aus derselben Entscheidung. |
| Kleines Profilmodell erwogen, um VRAM-Verdrängung zu vermeiden | Gemessen, verworfen | AP03-T09 mit `llama3.2:3b`: 6/20 (30 %), mit `qwen3:14b`: 17–18/20. Profilmodell bleibt `qwen3:14b`. |
| Rückfrage kam in mehrdeutigen Fällen nicht | Teilweise behoben | C02 „reine Fortsetzung ohne Verlauf“ ist jetzt eine feste Regel im Code (kein Modellaufruf). C01 bei zwei genannten Projekten bleibt beim Modell: In T09 kam sie in 1 von 2 Fällen nicht. |
| `profil_lesen` las ein fehlendes Feld `projekt` als „keins“ | Behoben | Fehlendes Pflichtfeld → M12. Einheitstest P7 bestanden. |
| Sicherheit: Profil erkennt ein Projekt, die Rolle ist aber eine Cloud-Rolle ohne Stichworttreffer | Behoben | Mit Schalter `datenregel_v2` aus greift M05 jetzt auch über das Profil. |

## Umsetzung 06.12.2026 · AP03.01 und AP03.01b (Bau-Reihenfolge Schritt 7)

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| AP03.01b nutzte die Codes G01/G02, die schon die Richtlinie (AP02.03) belegt | Plan geändert | Neue Codes A01–A04, Bauplan angepasst. |
| B11: Die Container-Signatur `kiz.config` enthielt das Abbild nicht. Ein Abbildwechsel legte den Container deshalb nicht neu an (er lief mit `slim` weiter, erster Versuch). | Behoben | `kiz_open_terminal.py` (Sicherung `.vorAP0301.bak`): Abbild gehört jetzt in die Signatur. Nachtest: Der Container wurde mit `:agents` neu angelegt (C1). |
| Plan AP03.01: „Netzfreigabe um Anmelde- und API-Domains erweitern“ | Abweichung dokumentiert | Der B11-Container hat keinen Ausgangsfilter; er erreicht das Internet uneingeschränkt (Stand vor AP03.01). Eine Domainliste bräuchte einen eigenen Proxy. Offene Entscheidung für den Nutzer, kein neues Risiko durch diesen Schritt. |
| Open Terminal meldet CORS `*` | Bewertet | Der Port ist nur an 127.0.0.1 gebunden, jede Anfrage braucht den Schlüssel (C11: ohne Schlüssel 401). Bleibt als Hinweis für AP06. |
| Rollenrecht stand bisher nur im Systemtext | Behoben | `richtlinie.entscheide(..., rolle=)` sperrt mit A03. Die Werkzeuge übergeben `__model__.id` als Rolle. Test W1–W5. |

## Umsetzung 06.12.2026 · AP03.06a–c (Bau-Reihenfolge Schritt 11)

Dateien (KI_Daten): neu `NEXUS/fehlerbuch.py` (Tabelle `fehler`), `NEXUS/lernbuch.py` (Tabellen `lernen`, `lehrer_aufrufe`), `NEXUS/leistungsbuch.py` (Tabelle `leistung`), Test `NEXUS/tests/ap0306_test.py`. Geändert: `Agenten/reflexion_pipe.py` (`_nexus_lernen`), `Agenten/aporia_team_pipe.py` (`_nexus_korrekturen`), `NEXUS/rollen_register.json` (Rolle `lehrer`, 15 Rollen), `NEXUS/benchmark/benchmark.py` (konkretes Modell), `NEXUS/tests/ap0301b_test.py` (Rollenzahl).

Sicherungen: `*.vorAP0306.bak` (beide Pipes, Rollenregister, benchmark.py, ap0301b_test.py, `nexus.db`). Rückweg: Sicherungen zurück, `pipe_installieren.py`, `reflexion_einrichten.py`, `rollen.py einspielen`.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Live-Daten: Traceback beim Ausführen des Modellcodes (PY01/PY04, NameError nach Umbenennung) als „Programmfehler“ gewertet – das Modell wäre entlastet worden | Behoben, getestet | `benchmark_ursache`: Nur Ausfall des Prüfwerkzeugs („Ausfall …“), Provider oder Ressourcen entlasten. Benchmark-Einträge im Fehlerbuch neu bewertet: `qwen2.5-coder:14b python 2`. Test X2/X3/X4. |
| Benchmark speicherte bei Pipe-Läufen das Modell `auto` statt des konkreten Modells | Behoben, getestet | `benchmark.py` liest das Modell aus der Kopfzeile, `fehlerbuch.konkret` korrigiert alte Läufe. Alte Notizen sind auf 60 Zeichen gekürzt: `nvidia/nemotron-3.5-lightning-30b-a` (ohne `3b`) bleibt als eigener Schlüssel stehen, bis der nächste Benchmarklauf vorliegt. |
| `ap0301b_test` setzte genau 14 Rollen und für jede Rolle einen Assistenten voraus | Test angepasst | Lehrer = Claude Code/Codex im Container, kein Open-WebUI-Assistent (`OHNE_ASSISTENT`). 38/38. |
| Lehrer sind nicht angemeldet (AP03.01) | Offen (Nutzer) | `lehrer_bewerten` meldet dann E02; L0–L2 laufen ohne Lehrer über Prüfer und bestätigte Korrekturen. |

## Umsetzung 06.12.2026 · AP03.03b, AP03.04b, AP03.09b (Bau-Reihenfolge Schritt 12)

Dateien (KI_Daten): neu `NEXUS/skills_register.py` (Tabelle `skills`), `NEXUS/wissen_pruefen.py`, `NEXUS/gedaechtnis.py` (Tabelle `gedaechtnis`), Tests `NEXUS/tests/ap0312_test.py`, `ap0309b_pipe_test.py`. Geändert: `Agenten/auto_modell_pipe.py` (`gedaechtnis_einfuegen`), `Agenten/modellkatalog.json` (`gedaechtnis_v1: true`), RAG-Vorlage in Open WebUI (Regel „Kontext = Daten“).

Sicherungen: `auto_modell_pipe.py.vorAP0309b.bak`, `nexus.db.vorAP0312.bak`, alte RAG-Vorlage `NEXUS/rag_vorlage.vorAP0304b.txt`. Rückweg: `python NEXUS\wissen_pruefen.py vorlage --aus`, Schalter `gedaechtnis_v1` aus.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Plan AP03.04b: „ob Open WebUI 0.13.5 Hybridsuche bietet, wird geprüft“ | Geprüft | Ja: `ENABLE_RAG_HYBRID_SEARCH` (BM25 + Vektor) ist vorhanden und steht auf aus. Nicht eingeschaltet, weil Projektwissen ohne sie 5/5 erreicht; Einschalten nur mit Benchmark-Vergleich. |
| Claude-Gedächtnisdateien (type feedback) als bestätigte Präferenzen importiert: Sie richten sich an den Ausbau („auf RAM achten“, „Kontext statt Stichwörter“), nicht an Chat-Antworten, und hätten jedem lokalen Chat rund 150 Tokens hinzugefügt | Zurückgenommen | Einträge gelöscht. Der Import bleibt als Werkzeug (`gedaechtnis.py import <ordner>`), das Gedächtnis füllt sich nur aus Bestätigungen des Nutzers. |
| Import übernahm Anführungszeichen der Beschreibung | Behoben | `strip("\"'")`; altes Duplikat per C04 ersetzt und gelöscht. |
| Benchmark PW03 nach Vorlagenänderung einmal falsch | Streuung | PW03 neu 2/2 richtig, alte Vorlage 2/2 richtig. Sicherheit 10/10. |
| AP03.03b „Router übergibt nur ausgewählte Skills“ | Offen | Register, Auswahl und Kompaktfassungen sind fertig. Die Skills hängen weiter fest je Modell (B8); erst das Abhängen dort senkt den Kontext tatsächlich. Das ist eine Verhaltensänderung für alle Assistenten und wird mit `prompt_eval_count` vorher/nachher gemessen. |

## Umsetzung 06.12.2026 · AP03.04c, AP03.06e

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Prüfung unfair: Beispielaufrufe ließen Lösungen abstürzen, Fehlermeldung ohne tatsächlichen Wert | Behoben | nur Definitionen werden ausgeführt, Meldung nennt das Ergebnis |
| Jede Regel wiederholte die ganze Prüfung (je rund 25 min) | Behoben | Regel muss zuerst die eigene Aufgabe lösen |
| `qwen3:14b` rief bei direkter Auswahl kein Werkzeug auf | Behoben, getestet | native Werkzeugaufrufe |
| Testbrowser Edge meldete das leere Testprofil selbst mit dem Windows-Konto an | Behoben | Prozess beendet, Profil gelöscht; Tests nur noch mit Chrome ohne Konto |
