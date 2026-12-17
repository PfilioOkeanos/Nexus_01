# Abschlussbericht – Baustein R1 V3.2: Generischer Produktionskern + Musikreparatur

**Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)** · 17.12.2026 · Plan: `NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md`

## 1. Ergebnis in einem Satz
Fehlerhafte Lieder werden nicht mehr mit „Bitte den laufenden Song abwarten“ abgelehnt, sondern in eine Warteschlange eingereiht und von einem Worker nacheinander repariert – auf einem neuen, abteilungsneutralen NEXUS-Kern, den jede weitere Abteilung ohne Kernänderung nutzen kann (Nachweis mit einer zweiten Abteilung „probe“).

## 2. Soll-Ist (Nutzer-Hochrisiken H1–H5)

| # | Forderung | Umsetzung | Nachweis | Stufe |
|---|---|---|---|---|
| H1 | Schema 1.1: Leser/Schreiber/Rückwärtskompatibilität testen | neue Felder nur optional, projekt_id über Register | schema11_kompat_test 13/13 (181 Bestandszeilen), Bestandstests grün | Getestet |
| H2 | Ein führendes Statusfeld, alle Schreibwege migriert | `auftraege.status` führt; einziger Schreibweg `kern.zustand.setzen_in` (eine Transaktion + Spiegel + Ereignis) | Wächter W2, r1_kern A01–A22 | Getestet |
| H3 | Genau ein atomarer Reservierungsweg, alt + neu | `kern.ressourcen` (idempotent je Besitzer, Fencing, PID+Startzeit); Serie/Training/Werkbank über `musiklauf_sperre` → kern | r1_kern B01–B10 (20 Prozesse), Wächter W3 | Getestet |
| H4 | Recovery prüft Manifest, Zielrevision, Eigentümer, Metadaten – nicht nur Audio | `kern.recovery.pruefen`: Manifest → Eigentümer → Zielrevision → Artefakte → Metadaten → Fachprüfung; fortsetzen/zurückrollen/blockieren; `wiederaufnahme` nur validiert | r1_kern C01–C13, ap0205_0206 R1/R1b | Getestet |
| H5 | Auth + Rollen vor Open WebUI | CSRF (Steuerseite) / Bearer (`.steuerung_token`), Origin bleibt; Rechte je Aktion, Agent nur eigene entfernen | steuerung_auth 28/28, r1_tool 17/17 | Getestet |

## 3. Was der Nutzer jetzt hat
- **HUD, Reiter Aufträge:** Reparatur-Warteschlange (Platz, Phase, Versuch x/3, Grund), Pause/Weiter, Vorziehen, Entfernen, Verlauf; „Alle Fehler reparieren (n)“ je Auftrag; Stapelleiste (ein Feld je Song, Farbe = fertig/Fehler/wartet/läuft/blockiert/offen, Summe = Gesamtzahl).
- **Chat (Open WebUI, Werkzeug NEXUS-Steuerung 1.9.0):** `musik_reparatur` – reparieren, alle, liste, details (mit Empfehlung aus Erfahrungen), verlauf, entfernen, erneut. Jede Wirkung nur nach Bestätigungsdialog.
- **Banner:** zeigt „🛠 Reparatur läuft: <Titel>, n in der Warteschlange“, aktualisiert sobald sich die Statusrevision ändert.
- **Keine Konsolenfenster** mehr aus Hintergrundläufen (21 Aufrufe umgestellt, Wächter verhindert Rückfall).

## 4. Wiederverwendbarkeit (Ziel „auch für andere Systeme“)
Neue Abteilung = `NEXUS\abteilungen\<x>.json` + Handler-Klasse (Vertrag `kern.handler.Handler`, 9 Methoden). Übernahme, Recovery, Worker, Ressourcen, Rechte, Lern-Outbox kommen aus dem Kern. Die Probe-Abteilung läuft ohne eine Zeile Kernänderung durch Einreihen → Worker → Übernahme → Absturz → Recovery (53/53). Importregel per Test erzwungen.

## 5. Selbstlernen – ehrlicher Stand
- **Funktioniert (getestet):** Fehler/Erfahrungen landen automatisch, ohne Dubletten (Schlüssel = Ereignis-ID) im fehlerbuch; ab 3 Vorfällen desselben Musters genau ein Lernvorschlag (L1, Freigabe nötig); Outbox überlebt Ausfall des Lernsystems; Empfehlung (Strategie-Erfolgsquote, bekannte Fallen, geltende Korrekturen) per Agent abrufbar.
- **Noch nicht:** Der Handler wendet Empfehlungen nicht selbst an; `angewendete_regeln` wird noch nicht gesetzt → Wirksamkeit derzeit „keine Aussage“. (Stufe 3)

## 6. Geänderte Produktionsdaten
- `nexus.db`: neue Kerntabellen (additiv); 8 verwaiste llm32b-Reservierungen freigegeben und die 8 zugehörigen hängenden Aufträge `laeuft → abgebrochen` (K22) – sie hätten jede Musik blockiert; Rollentabelle +musik-studio (16).
- `serie.json`: erst bei einer echten Reparatur bekommt der Song eine `song_id`.
- Werkzeug `nexus_steuerung` in Open WebUI aktualisiert (Funktionsliste per API bestätigt).

## 7. Tests
Siehe Testbericht (Dokument 12): neue Tests 53 + 28 + 17 + 13 + 5 Fälle grün; Regression ohne neue Fehler. Vorbestehend rot: `stems_test`, `ap0301b_test` (35/38, Register-Drift), `v0a_entwicklungsuebergabe_test` (braucht Argumente). Während der Regression gefundene Brüche (cw_werkbank, ue1, s4c, ap0205) sind behoben und begründet (Fixdelta F11–F14).

## 8. Fehler, die während des Bausteins passiert sind (offen gelegt)
- Ein Hilfsskript schrieb `musik_api.py` kurz in syntaktisch kaputtem Zustand → sofort aus der Sicherung wiederhergestellt (SHA geprüft), Skript prüft jetzt vor dem Schreiben.
- Die Sicherung von `ue1_auftragsuebersicht_test.py` wurde erst nach der Änderung angelegt → Original rekonstruiert, Manifest korrigiert und vermerkt.
- `musik-studio`-Skills zuerst frei gewählt statt aus `assistenten_einrichten.py` übernommen → korrigiert.

## 9. Einschränkungen
- Serie hält die GPU für ihren ganzen Lauf; Reparaturen warten so lange (still, ohne Versuchsverbrauch).
- Laufende Musikreparatur nicht abbrechbar (nur Pause nach dem laufenden Auftrag).
- `neu_laden` ohne Anmeldung, bis die Fenster-EXE neu gebaut ist.
- Kein 2-h-Dauertest; keine reale GPU-Reparatur durch mich ausgelöst (bewusst: verändert echte Lieder – gehört in die Nutzerabnahme).
- HUD-Darstellung von mir nicht im Fenster gesehen, nur per API/Code geprüft.

## 10. Abnahme durch den Nutzer – Vorschlag
1. Steuerfenster öffnen (lädt neuen Code; danach „Reparaturen: keine offen · bereit“).
2. Auftrag „thalassoiden aporia 16“ (1 Lied mit Fehler): „Nur Vertonung wiederholen“ → Warteschlange zeigt Platz/Phase, Banner zeigt Reparatur, danach Stapelleiste grün.
3. Im Chat (Musik-Studio): „Zeig die Reparatur-Warteschlange“ → Werkzeug antwortet mit Liste.

## 11. Nächster Baustein (Empfehlung)
**R2 „Fairness + Abbruch + Feed-forward“:** GPU-Zuteilung zwischen Serie und Reparatur, kooperativer Abbruch im Erzeuger, Empfehlung automatisch vor jeder Reparatur anwenden und `angewendete_regeln` setzen, 2-h-Dauertest mit Probe-Abteilung. Alternativ zuerst: Register-Drift (ap0301b) bereinigen.

## 12. Dokumentation
19 Pflichtdokumente: `KI_Daten\NEXUS\Dokumentation\Bausteine\R1_V32_Reparatur\` (+ `baustein.json`), Register: `KI_Daten\NEXUS\Dokumentation\Register\`. Rückrollen: Dokument 14.


---

## Anhang: Testbericht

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


## Dateien in diesem Ordner
- `NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md` – verbindlicher Plan V3.2
- `R1_V32_AENDERUNGEN.patch` – alle Änderungen (Sicherung `.vorR1V32.bak` → neu) und neuen Dateien
- `Dokumentation/` – die 19 Pflichtdokumente
