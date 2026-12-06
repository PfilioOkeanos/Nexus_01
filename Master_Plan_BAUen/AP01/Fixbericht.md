# NEXUS AP01 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Alter Hinweis auf auslaufende Windows-Evaluation | Überholt | Windows 11 Home und Aktivierung belegt. Im Inventar den aktuell geprüften Stand führen. |
| ERR-001 und ERR-002 · Gemini-Verlauf und Groq-Fehler | Offen | Modell-, Verlauf- und Eingabelimits getrennt prüfen. Simulierte und reale Fehler unterscheiden. |
| ERR-003 · Modellwahl beim ersten Versuch | Offen | Möglichen Kaltstart des Klassifikators messen und Wiederholbarkeit dokumentieren. |
| ERR-006 · Feste Wartezeit und Startabfolge | Offen | Bereitschaft je Dienst prüfen. Kaltstart, zweiter Start und fehlende Abhängigkeit gemäß AP01-T01/T02 testen. |
| Kontingentsperren derzeit nur im Speicher | Offen | Dauerhafte Sperren und Wartezeiten mit Neustart gemäß AP01-T03 prüfen. |

Je Korrektur werden betroffene Version, Änderung, Test und gegebenenfalls Rückweg ergänzt.

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| W1 Datenregel widersprach AP01-T04 | AP01-T04 | Projektprompt bleibt lokal | Projektprompt an freigegebene Modelle, persönliche Daten nie in die Cloud | Nutzerentscheidung 06.12. | AP02.01b ist Voraussetzung, Schalter erst danach |
| Schwierigkeit zu grob | AP01.03 | leicht/mittel/schwer | D0–D4 plus Fähigkeitsprüfung | Auftrag verlangt mehrdimensionales Profil | AP03.09a liefert D, AP03.10 misst je D |
| Kein Bootstrap vor Messwerten | AP01.03 | Router setzte implizit Messwerte voraus | AP01.03a Bootstrap, AP01.03c erst mit Messwerten | Zyklus AP01↔AP03 vermeiden | Bau-Reihenfolge Schritte 4 und 11 |
| Ungeprüfte Modelle könnten nach Score gewählt werden | AP01.03 | nicht geregelt | Status `kandidat` ist harter Ausschluss | Keine erfundenen Leistungswerte | AP01.03b, AP01-T04/T09 |
| Mehrere Vertragsbeschreibungen drohten | gesamter Plan | Verträge in mehreren Paketen erwähnt | Vertragsverzeichnis mit genau einem Eigentümer | Doppelte Schnittstellen vermeiden | alle AP verweisen statt beschreiben |

## Umsetzung 06.12.2026 · B11-Abschluss und AP01.02

Betroffene Dateien liegen in `KI_Daten/Launcher`. Sicherungen: `START_KI_ZENTRALE_SAFE.bat.vorAP0102.bak`, `kiz_open_terminal.py.vorAP0102.bak`, `kiz_dienste.py.vorRessourcen.bak`. Rückweg: Sicherung zurückkopieren.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| ERR-006 · Feste Wartezeit (`timeout 8` und `timeout 45`) und Doppelstart möglich | Behoben, getestet | Neu `kiz_dienste.py` (`pruefen`/`warten`). Der Launcher startet jeden Dienst nur, wenn er nicht läuft (Exit 10). Bei fremd belegtem Port meldet er S01 mit Prozessname und startet den Dienst nicht. Der Browser öffnet erst bei `/health` true, sonst S02. Nachtest AP01-T01/T02 bestanden (siehe Abschlussbericht). |
| Launcher: Python-Pfad mit Leerzeichen ohne Anführungszeichen in `DIENST` | Behoben vor dem ersten Lauf | `set DIENST="%PY%" "%~dp0kiz_dienste.py"`. |
| B11 · Beenden per Fenstertitel schloss alle Windows-Terminal-Fenster des Nutzers | Behoben (B11), Nachtest bestanden | Eigene Dienste werden nur an der Befehlszeile ihrer Startdatei erkannt. Fremdes Ollama, Lockvogel-Fenster und Windows Terminal überlebten den Stopp. |
| B11 · Speichergrenze 4 GiB wirkungslos (Docker setzt Swap auf 8 GiB) | Behoben (B11), Nachtest bestanden | `--memory-swap 4g`. Eine 5-GB-Anforderung endet mit rc 137, 1 GB läuft. |
| B11 · Wissenskopie scheiterte (Laufwerk H: entfallen) | Behoben | Pfad H: → G: in beiden Kopierskripten. Voller Abgleich lief: APORIA 40, HANDEL 9, KIZ 4, Selbsttests ok. |
| Wächter beendete 4 min später als der eingestellte Leerlauf (12:47 → 12:54 bei 180 s) | Teilweise: Diagnose ergänzt, Ursache unbelegt | Verzögerung in sicherer Richtung. Unlesbares netstat wird jetzt protokolliert, bei unbekannter Verbindungszahl beginnt die Leerlaufzählung neu. Beim nächsten Auftreten Log auswerten. |
| Wächter zählt jede Verbindung zu 8080 als Nutzung (auch Skripte und API-Clients) | Bewusst so belassen | Code-Editoren und Agenten, die Open WebUI über die API nutzen, halten die Zentrale damit ebenfalls am Laufen. |
| FreeLLMAPI aus: Modellauswahl zeigt `cloud.auto:*` aus dem Zwischenspeicher weiter an | Offen (Anzeige) | Die Pipe überspringt das Glied und zeigt „Rückfall nach: cloud.auto:smart: HTTP 500“. Open WebUI hat zusätzlich direkte Anbieterverbindungen, Cloud-Antworten bleiben daher möglich. Eine vorausschauende Kennzeichnung ist offen (Kandidat für AP06.04). |
| Eigene Testfehler | Behoben | PowerShell-Warteschleife brach bei fehlender Logdatei sofort ab, und eine cmd-Umleitung war falsch gequotet. Beide Tests wurden in Python wiederholt, die Ergebnisse im Abschlussbericht stammen aus den Wiederholungen. |

## Umsetzung 06.12.2026 · AP01.03a und AP01.03e (Bau-Reihenfolge Schritt 4)

Dateien:
- `Agenten/auto_modell_pipe.py`, `Agenten/modellkatalog.json`, `Launcher/START_KI_ZENTRALE_SAFE.bat`; Sicherungen `*.vorAP0103a.bak`
- neue dauerhafte Testablage `KI_Daten/NEXUS/tests/`

Rückweg: Sicherungen zurückkopieren und `auto_einrichten.py --kein-standard` ausführen.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Pipe-Testskripte aus B9/B10 lagen nur im Sitzungs-Scratchpad und sind verloren | Behoben für neue Tests | Alle NEXUS-Tests liegen jetzt dauerhaft in `KI_Daten/NEXUS/tests/`. Die 77 B9-Routingsätze sind nicht wiederherstellbar; Regression über die neuen Tests (26 + 11 + 30 Fälle). |
| **Lücke im Datenschutz:** Mit `datenregel_v2` aus lief der Datenfilter nicht. Eine Frage ohne Projektbezug mit Telefonnummer wäre ungefiltert in die Cloud gegangen. | Behoben, getestet | Der Filter läuft jetzt bei jedem Cloud-Versand. Der Schalter regelt nur noch, ob Projektinhalt in die Cloud darf. Neue Tests T09-Pipe10/11 bestanden. |
| **Leistung (VRAM):** Der Klassifikator lief zunächst auch bei Regeltreffern. `qwen3:14b` und `qwen2.5-coder:14b` (32k Kontext, 15 GB) verdrängten sich gegenseitig aus dem VRAM; erste Antwort nach 110 s. | Behoben, getestet | Der Klassifikator läuft nur, wenn keine Regel entscheidet. Bei Regeltreffern bleibt die Stufe offen („D?“, Kopfzeile ohne Stufe), bis AP03.09a die Regeln ablöst. |
| **Leistung (RAM, Hinweis des Nutzers):** Jedes geladene Modell belegt neben dem VRAM etwa seine Größe an zugesagtem Arbeitsspeicher (`llama-server` 16,9 GB privat bei 100 % GPU); zugesagter Speicher gesamt ≈ 36 GB | Begrenzt | `OLLAMA_MAX_LOADED_MODELS=2` im Launcher (Standard 3, laut Ollama-Doku), Haltezeit des Klassifikators 30 → 10 min. Die D-Regel „D4 → `qwen3:32b`“ ist entfernt (≈ 20 GB), das Modell bleibt per `@lokal-schwer` wählbar. Nachmessung: 16,4 GB RAM frei, Antwortzeiten 3–26 s. |
| `nutzer_kontext` entfernte nur ein führendes Steuerwort | Behoben | Schleife über alle führenden `@wort`/`#cloud`, Test K1 bestanden. |
| Klassifikator erfindet Kategorien (z. B. „cloud-planen“) | Abgefangen | M12, dann Kurzname-Logik bzw. Rückfall (1 von 30 im T06-Lauf). |

## Umsetzung 06.12.2026 · AP01.03d Werkzeuge unter „Automatisch“ (Bau-Reihenfolge Schritt 6)

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Plan-Weg (a) „Pipe ruft interne Chat-Funktion mit `tool_ids`“ trägt nicht | Plan geändert | `generate_chat_completion` umgeht `process_chat_payload`: keine Werkzeuge, keine Freigabe. Quelltextnachweis in `KI_Daten\Agenten\AP0103d_Spike.md`. |
| Plan-Weg (b) „Filter-Inlet setzt Zielmodell“ trägt nicht | Plan geändert | Modell-Dict, Parameter und Filterliste stehen vor dem Inlet fest, die Umschaltung bliebe halb. |
| Plan kannte die Router-Modelle von Open WebUI 0.13.5 nicht | Plan ergänzt (Weg d) | Router-Modell „Automatisch · Werkzeuge“ mit nur lokalen Zielen und `toolIds`. Das Ziel wird vor Werkzeugen und Parametern aufgelöst (Doku und Quelltext). Test 23/23. |
| `modellkatalog.json` wurde beim Einfügen auf CRLF umgestellt | Behoben | Auf LF zurückgesetzt. Der Unterschied zur Sicherung `.vorAP0103d.bak` ist nur der neue Eintrag (20 Zeilen). |

## Umsetzung 06.12.2026 · AP01.04a/b (Bau-Reihenfolge Schritt 9)

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| ERR-001 Gemini „Verlauf“ | Reproduziert, zugeordnet | `gemini-3.8-flash`: 60 s Zeitüberschreitung bzw. 503 „high demand“ bei **jeder** Verlaufslänge (3,9k/30,8k/115k Zeichen). Ursache ist Überlast beim Anbieter, nicht der Verlauf. Reaktion: kurze Sperre (M03, 600 s), nächster Kandidat. |
| ERR-002 Groq-Fehler | Reproduziert, zugeordnet, behoben | `openai/gpt-oss-120b/20b`: 403 „Access denied. Please check your network settings“ bei jeder Länge, also eine Netz- bzw. Regionssperre. Bisher wurde alle 600 s erneut versucht (jede Cloud-Code-Anfrage verlor 60 s). Jetzt K02 mit 24 h, persistent. Live: 1. Anfrage 60 s, 2. Anfrage 9 s (übersprungen). |
| Plan AP01.04b: Qualitätsklassen (schlechte oder unvollständige Antwort, Werkzeugparameter, fehlendes Wissen) | Plan präzisiert | Sie brauchen einen unabhängigen Prüfer und folgen mit AP03.02/AP03.06. Umgesetzt sind die technischen Klassen (Anbieter, Kontingent, leer, Zeit, Ressource). |
| Budget von 3 Versuchen hätte den lokalen Rückfall abgeschnitten | Behoben (eigener Befund) | Weitere Cloud-Glieder werden übersprungen, genau ein lokaler Rückfall bleibt erreichbar (Test E6b/E6c). |
| Wartezeit 7,66 s wurde auf 8 s abgeschnitten | Behoben | Aufrunden plus 1 s Puffer (Test K1). |

## Umsetzung 06.12.2026 · AP01.03c Router v2 (Bau-Reihenfolge Schritt 11)

Dateien: neu `NEXUS/router_v2.py`, `NEXUS/router_gewichte.json`, Tests `NEXUS/tests/ap0103c_test.py`, `ap0103c_pipe_test.py`. Geändert `Agenten/auto_modell_pipe.py` (`router_v2_anwenden`), `Agenten/modellkatalog.json` (Schalter `router_v2: true`). Sicherungen `*.vorAP0103c.bak`. Rückweg: Schalter `router_v2` auf false (wirkt ab der nächsten Nachricht).

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Aufwand-Normierung „auf 0–1“ über den Höchstwert der Kandidaten: ein einzelnes lokales Modell zählt immer 1,0, die Cloud gewinnt gegen die Simulationsfälle 1 und 6 | Plan präzisiert | Ressourcen auf feste Bezugsgröße `ram_bezug_gb` 24 normiert. |
| Startwert Kontingentanteil Gratis-Cloud 0,5: Cloud-Aufruf (0,15) billiger als lokales 14b (0,19) | Startwert geändert | 0,9, Beleg: knappe Gratis-Kontingente (ERR-001 503, ERR-002 403, K-Sperren). Ergebnis: kleine lokale Modelle vor Cloud, 32b verliert gegen gleich gute Gratis-Cloud (RAM zuerst). Tests S1, S6, S4c. |
| Testerwartung S17 (17 GB frei → 14b ausgeschlossen) war falsch: 9,3 + 6 = 15,3 GB passt | Test korrigiert | S17 mit 14 GB, neuer Grenzfall S17b mit 17 GB. |
| Assistenten-IDs (z. B. `aporia-coder`) stehen nicht im Register | Festgelegt | Router v2 ordnet nur registrierte Kandidaten; nicht registrierte bleiben unverändert hinten. Bei lokalen Assistentenwegen wirkt v2 daher noch nicht. |
