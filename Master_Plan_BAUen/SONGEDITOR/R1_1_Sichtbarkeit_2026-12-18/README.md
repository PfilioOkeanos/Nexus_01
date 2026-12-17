# Baustein R1.1-A – Reparatur sichtbar und erreichbar · Abschlussbericht

> **Status: R1.1-A GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer) · R1.1-B (Planner) OFFEN**  
> Datum 18.12.2026 · Auftrag: NEXUS R1.1 V2.1 (konsolidiert) · Vorgänger: Baustein_R1_V32_Reparatur_Abschlussbericht.md

## Ergebnis in Kürze

- Chatfrage „wie lange dauert die reperatur des songserien editors?“ geht jetzt an die NEXUS-Steuerung; das Modell ruft `musik_reparatur(aktion="stand")` und bekommt Warteschlange, Restzeit (Median aus echten Läufen) und „zuletzt repariert“.
- Steuerfenster: globaler Knopf „Alle Fehler reparieren (n)“, Auftragsknopf schon ab 1 Fehler, Reaktor-Ring zeigt Reparatur (läuft / wartet / eingereiht), Uhr zeigt Restzeit, Statuszeile unter dem Ring.
- Auftragsliste: jüngste Reparatur bzw. Fertigstellung ist markiert (★ zuletzt repariert/fertig, grüner Rahmen).
- Worker: keine Ressourcen-Schleife mehr (RAM-Vorprüfung, 0 Versuche, 1 Ereignis, Wartestufen); Worker startet nach `neu_laden` wieder (Fehler seit R1).
- Open WebUI: Banner `nexus-reparatur` eigenständig, Statuszeile je Chatantwort. **Kein Live-Status ohne Neuladen** (BLOCKED, Entscheidung nötig).
- **Open WebUI 0.14.1 ist installiert, läuft aber nicht** – der Server läuft weiter mit 0.13.5 aus der .venv.

## 03 Bestandsaufnahme (vor der Änderung, 18.12.2026 00:05–00:30)

| ID | Befund (lesend belegt) | Fundstelle |
|---|---|---|
| U1 | `SERIE_RE` kennt nur `\bsongserie\b`; „songserien“, „reparatur/reperatur“ ohne Regel → APORIA-Planer. Route `songserie` erlaubt nur `{"songserie"}` | `Agenten\auto_modell_pipe.py` |
| U1b | Zusätzlich (bei der Umsetzung gefunden): Frage mit Songbezug + Fragewort gilt als „Songgespräch“ → Werkzeugmodus wird vor der Route auf None gesetzt | `pipe()`: `songbezug/gespraech` |
| U2 | Knopf nur bei `offen.length>1 && !a.laeuft`, nur je Auftrag; EXE lädt die Seite live (Port 8790, `no-store`) | `Agenten\songserie_hud.html` |
| U3 | Banner korrekt gesetzt, aber nur am Serientext; Open WebUI liest Banner nur beim Laden | `songserie_steuerung.py: banner()` |
| U4 | Ring hängt nur am Serienzustand (Serie „fertig“ → ruht) | `zustandText()` |
| U5 | `_beanspruchen` prüfte RAM nicht → Beanspruchen, 15 s warten, zurückgeben; ~26 Versuche „K06 RAM fehlt (≈2 GB frei, braucht 2 + 6)“ von 23:58–00:04, je 5 Ereignisse | `NEXUS\kern\arbeiter.py` |
| U6 | Planer-Katalogeintrag nur APORIA; RAG-Vorlage ohne `{{QUERY}}` war schon im Original (`NEXUS\rag_vorlage.vorAP0304b.txt`) → nicht geändert | Modellkatalog |
| B00-U | `Python\Python312`: open-webui **0.14.1**; `.venv`: **0.13.5**; Server `/api/version` = **0.13.5** (Start über `__PYVENV_LAUNCHER__` lädt die venv-Pakete) | `Launcher\_start_openwebui.bat` |
| Live | Warteschlange 8 Aufträge (Thalassoiden 19–26); während der Arbeit liefen 19–24 erfolgreich durch; danach vom Nutzer pausiert (25, 26 warten) | `/api/reparatur` |

## 04 Implementierungsdelta

| Datei | Änderung |
|---|---|
| `NEXUS\kern\arbeiter.py` | `_beanspruchen`: Messung vor der Transaktion, `_konflikt(..., gemessen)`, `continue` statt Abbruch (leichtere Aufträge laufen), `_warten_merken` (ein Ereignis `ressourcen_warten` je Auftrag+Ursache), `WARTEN_STUFEN_S=(20,40,80,120)`, `wecken()` setzt zurück, `stand()["wartet"]` |
| `Agenten\musik_reparatur.py` | `zuletzt_repariert()`, `dauer_statistik()` (Median laeufe ok), `restzeit()` (keine Endzeit bei Warten), `stand()` + `dauer/restzeit/zuletzt/zaehler`, `offene_fehler()`, `alle_einreihen_global()` |
| `Agenten\songserie_steuerung.py` | `reparatur_text()`, `_zuletzt_fertig()`, `auftraege()` + `zuletzt`/`reparatur_stand`, `reparatur_stand()` + Wartegrund/`status_text`/`offen`, globales `reparatur_alle` ohne Name, Banner `nexus-reparatur` getrennt + ohne Wiederhol-POST, `_beenden_fuer_neustart()` (Lease frei), `arbeiter_starten_mit_wiederholung()` |
| `Agenten\songserie_hud.html` | Knopf `#b-rp-alle`, `#rp-zeile`, `RP`-Stand alle 2 s (`reparaturRing`), Ring-Zustände Reparatur, Uhr = Restzeit, Auftragsknopf ab 1, Kennzeichnung `li.zuletzt` + `★ zuletzt repariert/fertig` |
| `Agenten\auto_modell_pipe.py` | `SERIE_RE` `songserie\w*`, `REPARATUR_RE`, `REPARATUR_MUSIK_RE`, `REPARATUR_FREMD_RE`, `WARTESCHLANGE_RE`, `reparatur_absicht()`, Route `{"songserie","musik_reparatur"}` + deutsche Anweisung, `songbezug` ohne Reparaturfragen, `_reparatur_status()` (eine Statuszeile, 1 s Timeout) |
| `Agenten\nexus_steuerung_tool.py` | 1.9.1: `musik_reparatur(aktion="stand")` über `/api/reparatur` (Rückfall DB), `alle` ohne Auftrag = globaler Batch |
| `NEXUS\tests\r1_kern_test.py` | Z01 inhaltlich (keine Probe-Aufträge in Produktion) statt Zeit/Größe – der Live-Worker schreibt alle 10 s |
| neu `NEXUS\tests\r1_1_sichtbar_test.py` | 38 Prüfungen (R/W/E/B/Z/H) |

Eingespielt: Pipe `auto` (`auto_einrichten.py --kein-standard`, Standardmodell unverändert), Werkzeug `nexus_steuerung` 1.9.1; Steuerprogramm 3× neu geladen (nichts lief, Pause des Nutzers blieb erhalten).

## 05 Fixdelta (während R1.1 behoben)

| # | Fehler | Behebung |
|---|---|---|
| F1 | Test: verschachtelte Transaktion → K01 „database is locked“ | Test korrigiert (Einreihen vor eigener Transaktion) |
| F2 | Live: nach `neu_laden` kein Worker (K10, alte Lease von PID 24532) – Fehler bestand seit R1 V3.2 | `_beenden_fuer_neustart` gibt Lease frei; Start mit Wiederholung alle 15 s bis 10 Min. Live: K10 → nach 15 s „Worker gestartet“ |
| F3 | Live-E2E: Frage landete trotz Router-Fix beim Planer (Songgespräch-Schranke) | `songbezug` schließt `reparatur_absicht()` aus |
| F4 | r1_kern Z01 rot durch Heartbeat des Live-Workers | Prüfung inhaltlich (Probe-Aufträge in Produktion = vorher) |

## 10 Fähigkeitsdelta

| Fähigkeit | vorher | nachher (Nachweisstufe) |
|---|---|---|
| Chat „wie lange dauert die Reparatur …“ | Planer, englischer RAG-Text | Route NEXUS-Steuerung → Modell ruft `musik_reparatur(aktion="stand")` (Live-Stream belegt); Werkzeugergebnis deutsch mit Warteschlange, Restzeit, zuletzt repariert (direkt ausgeführt). **Getestet**; Anzeige im Browser-Chat: Nutzerabnahme |
| Alle Fehler reparieren | nur je Auftrag ab 2 | global im Reaktor + je Auftrag ab 1, Chat `alle` ohne Auftrag. **Getestet** (Code/Daten), Klick: Nutzerabnahme |
| Ring zeigt Reparatur | nein | läuft/wartet/eingereiht + Restzeit. **Getestet** (Quelltext/Logik), Anzeige: Nutzerabnahme |
| Kennzeichnung zuletzt | nein | `thalassoiden aporia 24` live markiert („★ zuletzt repariert · Thalassoiden 24 · 00:29“). **Getestet** (API live) |
| Ressourcenwarten | Schleife mit Versuchen | still wartend, ein Ereignis, Wartestufen. **Getestet** |

## 12 Testbericht (18.12.2026, Python 3.12 venv, Open WebUI 0.13.5)

| Test | Ergebnis |
|---|---|
| r1_1_sichtbar_test (neu) | **38/38** – R01–R07 Router, W00–W12 Worker, E01–E06 Dauer/Restzeit, B01–B05 Banner/Status, Z01–Z02 Kennzeichnung, H01–H05 HUD-Quelltext |
| r1_kern_test | 53/53 (Z01 jetzt inhaltlich, vorher 52/53 wegen Live-Heartbeat) |
| steuerung_auth / r1_tool / schema11 / r1_waechter | 28/28 · 17/17 · 13/13 · 5/5 |
| lied_reparatur / songserie_s4c / ue1 / ap0205_0206 / cw_werkbank | OK · 44/44 · 38/38 · 33/33 · 40/40 |
| universum_route / agentennetz / b1_diagnoseweg / beat / ma1 | 0 Fehler · 50/50 · 79/79 · 31/31 · 19/19 |
| ap0301b | 35/38 (vorbestehender Register-Drift, unverändert) |
| HUD-JavaScript | `node --check` ohne Fehler |

**Live (Produktion, nur lesend bzw. vom Auftrag gedeckt):**
- `/api/reparatur`: `status_text` „Reparatur pausiert, 2 warten · reine Reparaturzeit geschätzt ca. 8 Min. (Median 4.2 Min. aus 7 Reparaturen) · zuletzt repariert: Thalassoiden 24 (00:29)“, `offen` 4 Lieder in 4 Aufträgen.
- `/api/auftraege`: `zuletzt` = thalassoiden aporia 24 (repariert 00:29:45), genau dieser Eintrag markiert.
- Ausgeliefertes HUD enthält Knopf, Marke, Ring-Abfrage.
- Chat-E2E (Stream, Originalfrage): Modell ruft `musik_reparatur {"aktion":"stand"}`. Über die API führt Open WebUI 0.13.5 Werkzeuge nicht aus → Werkzeugfunktion direkt ausgeführt: deutsche Antwort mit Platz 1/2, Restzeit, zuletzt repariert.
- Kopfzeile der Chat-Antwort zeigt weiter „lokal-denken … M05 Projektbezug (Themen-Router → planer)“: das ist die Bezeichnung des lokalen Rückfallmodells (Cloud gesperrt wegen Projektbezug), nicht mehr der Planer-Weg.

**NOT_RUN:** DOM-/Klicktest im Fenster, Browser-Chat mit Werkzeugausführung, T33/T45/T58 Live in Open WebUI, alle R1.1-B-Tests, T46–T64.

## 13 Entscheidungsregister

| # | Entscheidung | Grund |
|---|---|---|
| E1 | Open WebUI 0.14.1 **nicht** aktiviert, gegen laufende 0.13.5 gebaut | V2.1 B00-U: keine Migration ohne Prüfung/Freigabe; Server läuft nachweislich 0.13.5 |
| E2 | Reparaturwort nur mit Musikbezug → Musik-Route | V2.1 §1 Abgleich 1 |
| E3 | Restzeit nur aus gemessenen Läufen (n ≥ 3), sonst „keine belastbare Schätzung“; bei Ressourcenwarten „Endzeit offen“ | V2.1 §9.2 |
| E4 | 6-GB-Reserve unverändert | V2.1 §7 |
| E5 | Kein EXE-Neubau | EXE lädt live; Bearer im EXE-Code bleibt für späteren Neubau |
| E6 | Kennzeichnung „zuletzt“: jüngste erfolgreiche Reparatur **oder** jüngster fertiger Song (Ordnerzeit); derselbe Song bleibt „repariert“ | Nutzerwunsch 18.12. |
| E7 | Pause des Workers (vom Nutzer) beim Neuladen beibehalten | keine fremden Zustände ändern |

## 14 Rückrollmanifest

`KI_Daten\Agenten\R1_1_Sicherung_20261218_002955\rueckrollmanifest.json` (Baustein `R1V32b`, `pruefen()` = []):
8 Dateien als `<datei>.vorR1V32b.bak` (auto_modell_pipe.py, songserie_steuerung.py, songserie_hud.html, musik_reparatur.py, nexus_steuerung_tool.py, kern\arbeiter.py, kern\ressourcen.py [unverändert], tests\r1_kern_test.py) + `nexus.db.vorR1V32b.sqlite` (SQLite-Backup-API).
Neu (Rückrollen = löschen): `NEXUS\tests\r1_1_sichtbar_test.py`.

Rückrollen: `kern.sicherung.programm_zurueckrollen(<manifest>)`, danach Steuerprogramm `neu_laden`, `auto_einrichten.py --kein-standard`, `nexus_steuerung_installieren.py`. Die Datenbank nur bei Bedarf zurückspielen (spätere Reparaturen gingen sonst verloren).

## 15 Fehlerregister (offen)

| # | Fehler/Grenze | Stand |
|---|---|---|
| E1 | Open WebUI zeigt neue Banner erst nach Neuladen der Seite; kein Live-Status ohne Chatnachricht | BLOCKED – Lösung (NEXUS-Panel/Widget) braucht Freigabe |
| E2 | Open WebUI 0.14.1 installiert, aber nicht aktiv (venv 0.13.5); Vor-Update-Sicherung nicht geprüft | Entscheidung Nutzer |
| E3 | Nach `neu_laden` bis zu 15 s ohne Worker (Wiederholung) | hinnehmbar, dokumentiert |
| E4 | „alle reparieren“ ohne Musikwort im Chat wird als Musik-Reparatur verstanden, wenn „alle fehler“ vorkommt | bewusst; Bestätigungsdialog schützt |
| E5 | DOM-/Klicktest des Fensters fehlt (nur Quelltext + Live-API) | Nutzerabnahme |
| E6 | Kopfzeile nennt „Themen-Router → planer“ als Grund des lokalen Rückfalls – missverständlich | R1.1-B |
| E7 | ap0301b 35/38, stems_test (vorbestehend) | unverändert |

## 16 Übergabezustand

**Stand 18.12.2026 ~00:50:** Steuerprogramm mit R1.1-Code läuft, Worker „musik“ gestartet (Generation 3), **pausiert durch Nutzer**, Warteschlange: Thalassoiden 25, 26. Pipe `auto` und Werkzeug 1.9.1 eingespielt. Open WebUI 0.13.5.

**Nächste Schritte:**
1. Nutzerabnahme R1.1-A (siehe 18).
2. Entscheidung Open WebUI 0.14.1 (aktivieren mit Prüfgate B00-U oder bei 0.13.5 bleiben).
3. Entscheidung Live-Anzeige in Open WebUI (E1).
4. R1.1-B: Auftragsbrief/Validator (B02), Recherche-Goldset (B03), Plan-DAG (B04), Lernfall (B10).

## 18 Abnahmeregister

| Datum | Gegenstand | Ergebnis | Durch |
|---|---|---|---|
| 18.12.2026 | R1.1-A | **nicht abgenommen** – getestet | – |
| 18.12.2026 | R1.1-B | nicht begonnen | – |

**Abnahmeschritte für dich:**
1. Steuerfenster öffnen: Unter dem Ring steht die Reparatur-Zeile; der Knopf „Alle Fehler reparieren (n)“ erscheint, sobald nicht eingereihte Fehler da sind.
2. Reparatur „Weiter“ (Aufträge → Reparaturen): Ring dreht sich, Mitte zeigt „🛠 Thalassoiden 25“, Uhr die Restzeit.
3. Aufträge-Liste: „thalassoiden aporia 24“ ist grün umrandet mit „★ zuletzt repariert“; nach der nächsten Reparatur wandert die Marke.
4. Open WebUI neu laden: Banner „🛠 NEXUS-Reparatur: …“. Im Chat (Automatisch, NEXUS-Steuerung aktiv): „wie lange dauert die reperatur des songserien editors?“ → deutsche Antwort mit Warteschlange und Restzeit.

Dokumentation (19 Pflichtdokumente): `KI_Daten\NEXUS\Dokumentation\Bausteine\R1_V32b_Sichtbarkeit\`
