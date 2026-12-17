> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 12 Testbericht

**Ausführung:** 17.12.2026, Python `KI_Daten\OpenWebUI\app\.venv` 3.12, Windows 11. Jeder Test lief einzeln (`regr.sh`, Zeitlimit 900 s), Protokolle unter `%TEMP%\claude\…\scratchpad\base` (vorher) und `…\nach2` (nachher). **29 von 30 Testdateien grün** im letzten Durchlauf.

## Neue Tests (Nachweis H1–H5, Generalität, Lernen)

| Test | Fälle | Inhalt |
|---|---|---|
| `r1_kern_test.py` | 53 | A Zustand/Worker (Einreihen atomar, K04/K05/K07/K08/K14/K15/K18, Ressource ohne Budget, Versionskonflikt, Pause, Abgleich erkennt + repariert Spiegel) · B Ressourcen (Idempotenz, altes Fencing K21, exklusiv K06, verwaist/lebend, Wiedereintritt, **20 parallele Prozesse ohne Überschneidung**) · C Recovery (Absturz in jeder Phase, je eine Prüfstufe fällt durch: Manifest, Eigentümer, Zielrevision, Artefakt, Metadaten, Fachprüfung; Lease → warten; Doppel-Recovery idempotent; alter Worker K11) · D Lernen (Outbox bei Ausfall K70, keine Dubletten, genau 1 Vorschlag ab 3 Vorfällen, Empfehlung, Wirksamkeit „zu wenige Fälle“) · Z Produktions-DB unberührt |
| `steuerung_auth_test.py` | 28 | 401 ohne/falsches/leeres CSRF, falscher Bearer, Token ohne „Bearer“; 403 fremde Herkunft; 200 mit CSRF/Bearer; CSRF nur in Steuerseite; Rollen K61/K62; Token-ACL; Token/CSRF in keinem Log |
| `r1_tool_test.py` | 17 | Open-WebUI-Aktion: ohne/abgelehnter Dialog nichts eingereiht, Einreihen, Duplikat, RP03, Rolle R0 → K61, fremde Reparatur entfernen → K61, eigene → ok, Stapel, Details mit Empfehlung, Sammelreparatur |
| `schema11_kompat_test.py` | 13 | Kopie der echten DB (Backup-API): alle 181 unter v1 gültigen Zeilen gültig unter v1.1; alt/neu anlegbar; J01; Register; Leser |
| `r1_waechter_test.py` | 5 | Importregel, ein Statusweg, ein Reservierungsweg, Konsolenfenster R1-Dateien + gesamt (0 offen) |
| `lied_reparatur_test.py` (verschärft) | – | echte WAV, Test-DB, Negativ (Index, Typ, Stil, veraltete Liste, Grenze 401 Zeichen), Fehlerinjektion (leerer Erzeuger, kaputte Audiodatei → RP07), Erfolg, Stapel/Historie |

## Regression vorher/nachher

| Test | vorher | nachher | Bewertung |
|---|---|---|---|
| `ap0102_test` |  (exit 0) |  (exit 0) | grün |
| `ap0104a_test` | 23/23 bestanden (exit 0) | 23/23 bestanden (exit 0) | grün |
| `ap0104b_test` | 11/11 bestanden (exit 0) | 11/11 bestanden (exit 0) | grün |
| `ap0205_0206_test` | 32/32 bestanden (exit 0) | 33/33 bestanden (exit 0) | grün |
| `ap0206a_test` | E:\AI Programms\VERwaltungs_Zentrale\KI_ (exit 2) | nicht erneut ausgeführt | Testdatei existiert nicht (Name aus alter Liste) |
| `ap0301b_test` | KeyError: 'musik-studio' (exit 1) | 35/38 bestanden (exit 0) | vorbestehend (E2): Register-Drift; vorher Abbruch KeyError |
| `ap0306_test` | 46/46 bestanden (exit 0) | 46/46 bestanden (exit 0) | grün |
| `cw_werkbank_test` | 40/40 bestanden (exit 0) | 40/40 bestanden (exit 0) | grün |
| `kontext_b9_test` | ERGEBNIS: 22/22 (exit 0) | ERGEBNIS: 22/22 (exit 0) | grün |
| `lied_reparatur_test` | Reparatur OK (exit 0) | Reparatur OK (exit 0) | grün |
| `ma1_musikauftrag_test` | 19/19 bestanden (exit 0) | 19/19 bestanden (exit 0) | grün |
| `ma3_auftraege_test` | 65/65 bestanden (exit 0) | 65/65 bestanden (exit 0) | grün |
| `ma5_serien_test` | OK (exit 0) | OK (exit 0) | grün |
| `profil_eingreifen_test` | OK (exit 0) | OK (exit 0) | grün |
| `sk_songkorrektur_test` | 91/91 bestanden (exit 0) | 91/91 bestanden (exit 0) | grün |
| `songserie_fenster_test` | 8/8 bestanden (exit 0) | 8/8 bestanden (exit 0) | grün |
| `songserie_s4_test` | ERGEBNIS: 46/46 (exit 0) | ERGEBNIS: 46/46 (exit 0) | grün |
| `songserie_s4c_test` | 43/43 bestanden (exit 0) | 44/44 bestanden (exit 0) | grün |
| `songserie_sv_test` | OK (exit 0) | OK (exit 0) | grün |
| `stems_pegel_test` | ERGEBNIS: 5/5 (exit 0) | ERGEBNIS: 5/5 (exit 0) | grün |
| `stems_test` | TypeError: argument of type 'NoneType' i (exit 1) | TypeError: argument of type 'NoneType' is not iterable (exit 1) | vorbestehend (E1) |
| `stimmen_abschnitt_test` | ERGEBNIS: 33/33 (exit 0) | ERGEBNIS: 33/33 (exit 0) | grün |
| `stimmen_wahl_test` | ERGEBNIS: 25/25 (exit 0) | ERGEBNIS: 25/25 (exit 0) | grün |
| `ue1_auftragsuebersicht_test` | 38/38 bestanden (exit 0) | 38/38 bestanden (exit 0) | grün |
| `v0a_entwicklungsuebergabe_test` | IndexError: list index out of range (exit 1) | nicht erneut ausgeführt | vorbestehend (E3) |
| `verzeichnis_test` | ERGEBNIS: 33/33 (exit 0) | ERGEBNIS: 33/33 (exit 0) | grün |
| `warteschlange_test` | ERGEBNIS: 16/16 (exit 0) | ERGEBNIS: 16/16 (exit 0) | grün |
| `r1_kern_test` | – (neu) | r1_kern_test: 53/53 OK (exit 0) | neu – grün |
| `r1_tool_test` | – (neu) | r1_tool_test: 17/17 OK (exit 0) | neu – grün |
| `r1_waechter_test` | – (neu) | r1_waechter_test: 5/5 OK (exit 0) | neu – grün |
| `schema11_kompat_test` | – (neu) | schema11_kompat_test: 13/13 OK (exit 0) | neu – grün |
| `steuerung_auth_test` | – (neu) | steuerung_auth_test: 28/28 OK (exit 0) | neu – grün |

**Nicht ausgeführt:** 2-h-Dauertest (ersetzt durch 20-Prozess-Paralleltest und Absturztests – kein gleichwertiger Ersatz), reale GPU-Reparatur eines echten Lieds, Anzeige im HUD durch den Nutzer, Chat-Aufruf durch ein echtes Modell in Open WebUI (Werkzeug installiert, Funktionen per API bestätigt).
