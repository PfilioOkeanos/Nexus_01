# Baustein R1.1 V2.4 – Musikpipeline, Planner, Lernen, Liedbearbeitung

> **Status: GETESTET – NICHT ABGENOMMEN** · 18.12.2026 · Vorgänger: `R1_1_Sichtbarkeit_2026-12-18`

## Ergebnis

- **Pipeline:** Verwaiste GPU-Reservierungen werden nach Absturz oder Neustart erkannt und gelöst.
- **Planner:** 97 von 100 zurückgehaltenen Testaufträgen richtig, alle 26 kritischen Fälle richtig.
- **Übergabe:** Eindeutige Musikaufträge aus dem Chat werden zu echten Aufträgen, bis 10 Songs ohne Rückfrage.
- **Lernen:** Regeln werden vorgeschlagen und wirken erst nach Freigabe.
- **Liedbearbeitung:** Spuren und Sänger einzeln austauschen, Text ändern, LMMS-Änderungen übernehmen, Lied löschen oder neu vertonen.
- **Anzeige:** Hinweise in Open WebUI aktualisieren sich auf der offenen Seite; gelöschte Lieder und leer gelöschte Aufträge verschwinden aus den Listen.

## Offen

- Echter Song aus dem Chat bis zur Audioprüfung und 2-Stunden-Lauf (testet der Nutzer).
- Live-Hinweis in der angemeldeten Oberfläche noch nicht bestätigt.
- Spurbearbeitung ist nicht über den Chat erreichbar.

## Inhalt

- `R1_1_V24_AENDERUNGEN.patch`: alle Codeänderungen gegenüber dem Stand vor V2.4. Pfade ab `E:\AI Programms`.
- `Dokumentation/`: 19 Bausteindokumente. Testergebnisse in `12_Testbericht.md`, Rückweg in `14_Rueckrollmanifest.md`.
- Plan: `MusikPipeline_bauplan/stabilisierungspläne/`, gültig ist V2.4.

Die Testaufträge des Planners liegen nur lokal, weil sie auf privaten Chats beruhen.

## Dateien

| Datei | Art | + | − |
|---|---|---|---|
| `Musik_Pipeline/04_Skripte/lied_analyse.py` | neu | 90 | 0 |
| `Musik_Pipeline/04_Skripte/musik_api.py` | geändert | 128 | 14 |
| `Musik_Pipeline/04_Skripte/stem_trennung.py` | geändert | 15 | 0 |
| `Musik_Pipeline/04_Skripte/studio.py` | geändert | 14 | 2 |
| `Musik_Pipeline/04_Skripte/studio_komposition.py` | geändert | 14 | 3 |
| `Musik_Pipeline/04_Skripte/studio_lied.py` | neu | 384 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/aporia_team_pipe.py` | geändert | 25 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/auto_modell_pipe.py` | geändert | 10 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/chat_werkbank.py` | geändert | 49 | 17 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/instrumentierung.py` | neu | 150 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/musik_auftrag.py` | neu | 149 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/musik_reparatur.py` | geändert | 2 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/musikauftraege.py` | geändert | 36 | 2 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/songserie_hud.html` | geändert | 227 | 11 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/songserie_steuerung.py` | geändert | 479 | 16 |
| `VERwaltungs_Zentrale/KI_Daten/Agenten/spur_bausteine.py` | neu | 115 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/Launcher/_start_openwebui.bat` | geändert | 3 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/abteilungen/musik.json` | geändert | 10 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/auftragsuebersicht.py` | geändert | 1 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/benchmark/planner_bench.py` | neu | 150 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/betriebsansicht.py` | geändert | 1 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/chat_planner.py` | neu | 219 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/entwicklungsausfuehrung.py` | geändert | 1 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/fehlerbuch.py` | geändert | 23 | 3 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/kern/arbeiter.py` | geändert | 42 | 3 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/kern/erfahrung.py` | geändert | 12 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/kern/handler.py` | geändert | 2 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/kern/prozess.py` | geändert | 13 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/kern/ressourcen.py` | geändert | 29 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/planner.py` | neu | 296 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/codex_auftragsliste_test.py` | neu | 49 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/instrumentierung_test.py` | neu | 50 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/lied_aktionen_test.py` | neu | 164 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/lied_studio_test.py` | neu | 110 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/r1_2_auftrag_test.py` | neu | 130 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/r1_2_chat_test.py` | neu | 64 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/r1_kern_test.py` | geändert | 43 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/songserie_s1b_test.py` | geändert | 6 | 3 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/verzeichnis_geloescht_test.py` | neu | 76 | 0 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/tests/warteschlange_test.py` | geändert | 1 | 1 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/warteschlange.py` | geändert | 6 | 3 |
| `VERwaltungs_Zentrale/KI_Daten/NEXUS/webui_live/loader.js` | neu | 75 | 0 |
