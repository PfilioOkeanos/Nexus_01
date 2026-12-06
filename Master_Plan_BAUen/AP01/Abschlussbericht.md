# NEXUS AP01 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

| Nachweis | Belegter Stand |
| --- | --- |
| Installation | Windows und Hardware inventarisiert. Open WebUI, Ollama, FreeLLMAPI, Entwicklerwerkzeuge und Startdateien gefunden. |
| Modellumschaltung | Baustein 10 dokumentiert getestete Fallbacks und Positivliste. Die aktuelle Oberfläche und die Provider-Verfügbarkeit müssen erneut geprüft werden. |
| Kaltstart | Im Zwischenstand zu Baustein 11 ist L1 bestanden: Docker nach rund 4 s, Open Terminal nach rund 8 s, Open WebUI nach rund 44 s erreichbar. AP01-T01 bleibt bis zum HTTP-gesteuerten Browserstart und zum Doppelstart-Test offen. |
| Stopp | Der erste L2-Lauf scheiterte. Nach der Korrektur des Wächters ist der zweite, isolierte L2-Lauf im Baustein-11-Zwischenstand als bestanden dokumentiert. Das Log zeigt um 11:14:29 den Stopp von Container, Docker Desktop und WSL. Der kombinierte Lauf aus Ein-Klick-Start und anschließendem Schließen sowie L3 über den STOP-Starter und AP01-T05 für fremde Dienste bleiben offen. |
| Ressourcen | Die WSL-Konfiguration setzt 8 GB RAM, 8 Prozessoren und 4 GB Swap an. Die geprüfte Container-Instanz hatte ein 4-GiB-RAM- und ein 4-CPU-Limit. Das Lastprofil für parallele Aufträge steht noch aus. |

## Aktueller Stand AP01–AP06

| Paket | Bereits belegt | Nächster offener Nachweis |
| --- | --- | --- |
| AP01 | B11-L1 und der isolierte Wiederholungslauf von B11-L2 bestanden. Die Modellwahl ist vorhanden. | Kombinierter Start/Stopp, STOP-Starter, HTTP-Bereitschaft, Doppelstart und Gratis-Fallback in der Oberfläche. |
| [AP02](../AP02/Abschlussbericht.md) | „Lokaler PC“ lief im isolierten Container und antwortete auf 8001. B11 dokumentiert den bestandenen Profil-Negativtest. | Chat-Freigaben, lesender Musikstatus im Chat, Executor von A: auf E:, Auftragsablage und Lastgrenzen. |
| [AP03](../AP03/Bauplan.md) | Coding-Werkzeuge und vorhandene Wissensfunktionen sind inventarisiert. | Claude Code und Codex über die eingebaute Anbindung im Container (AP03.01), danach Bewertung, Lernen und Auslese (AP03.06). |
| [AP04](../AP04/Abschlussbericht.md) | Musik-Status früher direkt geprüft. Blender hat GLB erzeugt und wieder importiert. Unreal-MCP ist als Verbindung eingerichtet. | Audio- und 3D-Auftrag aus dem Chat, Audacity-Bearbeitung sowie Unreal-Szenen- und Build-Nachweis. |
| [AP05](../AP05/Bauplan.md) | ComfyUI-Dateien und Modellgewichte sowie FFmpeg und Resolve gefunden. Krita ist in den geprüften Installationslisten nicht nachgewiesen. | ComfyUI-Render und Medienauftrag aus dem Chat, Resolve-Steuerung und Krita-Verfügbarkeit. |
| [AP06](../AP06/Abschlussbericht.md) | Die zwölf Ziele sind allen Bauplänen und Abnahmetests zugeordnet. | Integrierter Systemlauf sowie eigene Nachweise für Auslieferung, Social Media, Handelssimulation und Updates. |

Die direkte Stichprobe um 11:14 zeigte FreeLLMAPI mit HTTP 200. Open WebUI, Ollama, Musik-API, Local Executor und ComfyUI lauschten zum Prüfzeitpunkt nicht auf ihren vorgesehenen Ports. Open Terminal antwortete in der vorangehenden Stichprobe mit HTTP 200 und wurde während der parallelen Stoppprüfung beendet. Die Zeitpunkte dokumentieren beobachtete Betriebszustände.

Lokale Referenzen: `KI_Daten/Agenten/Baustein11_Zwischenstand.md` und `KI_Daten/Logs/Lebenszyklus.log`. Der laufende Prüfentwurf zur Planung liegt in `Pruefung_AP01-AP06_2026-12-06.md`.

## Zur späteren Abnahme

- [ ] AP01-T01 bis AP01-T05 mit Datum, Version, Beobachtung und Nachweis eintragen.
- [ ] Übrige Laufzeitentscheidungen und offene Abweichungen erfassen.
- [ ] Freigabe und Übergabe an AP02 festhalten.

Nachweise und Protokollpfade werden beim jeweiligen Test ergänzt.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- Unterarbeitspakete AP01.03a–e und AP01.04a–b geplant, Vertragsverzeichnis und zyklenfreie Bau-Reihenfolge ergänzt.
- AP01-T04 an die neue Datenregel angepasst, AP01-T09 ergänzt.
- Zusätzlich technisch belegt (Baustein-11-Zwischenstand): Leerlauf-Abschaltung und STOP-Starter mit fremden Prozessen bestanden. Der Ein-Klick-Test mit dem Browser des Nutzers steht aus.

## Umsetzungsstand 06.12.2026 · B11 abgeschlossen, AP01.02 getestet

Nachweisstufe **Getestet**. Die Abnahme durch den Nutzer steht aus.

**B11** (Lokaler PC im Container, Leistung nur bei Nutzung) ist abgeschlossen: Bericht `KI_Daten/Agenten/Baustein11_Abschlussbericht.md`. Der Nutzer hat Start und Beenden mit dem eigenen Browser am 06.12. bestätigt (11:50–12:05). Docker Desktop startet nicht mehr mit Windows (Sicherung `Launcher/HKCU_Run_DockerDesktop.vorB11.reg`); die Prüfung nach dem nächsten Neustart steht aus. Nicht gelaufen: G4, FR7, R3 (Musik-API aus), R4.

**AP01.02 · Starter erweitert.** Neu `KI_Daten/Launcher/kiz_dienste.py`:
- `pruefen DIENST`: Exit 0 frei, 10 läuft bereits, 20 Port fremd belegt (S01).
- `warten DIENST SEK`: Exit 0 bereit, 1 nicht bereit (S02).
- `ressourcen`: JSON für AP02 mit CPU, RAM, GPU/VRAM, WSL-Speicher, freiem Speicher C:/E: und Dienstzustand; eine fehlende Messquelle ergibt null und S03.

`START_KI_ZENTRALE_SAFE.bat` nutzt diese Prüfungen vor jedem Start und vor dem Öffnen des Browsers.

| Test | Datum | Beobachtung | Ergebnis |
| --- | --- | --- | --- |
| AP01-T01 Kaltstart | 06.12. 12:40 | Alles aus, Start über eine Testkopie des Launchers (nur Browserbefehl und `pause` ersetzt). Browser-Schritt erst nach `/health` = true. Wiederholung 13:26 aus dem Kaltzustand: 66 s bis zum Browser-Schritt. | bestanden |
| AP01-T01 Zweiter Start | 06.12. 12:43 | Starterkonsolen vorher = nachher (je 1), alle Dienste melden „läuft bereits“, zweiter Wächter beendet sich, Dauer 1 s | bestanden |
| AP01-T01 Portkonflikt | 06.12. 12:44 | Fremder HTTP-Server auf 3001: `S01 Port 3001 … python.exe (PID 16936)`, FreeLLMAPI nicht gestartet, übrige Dienste unberührt | bestanden |
| AP01-T01 Teil-Nachstart | 06.12. 12:51 | Der erneute Start startet nur das fehlende FreeLLMAPI | bestanden |
| AP01-T02 Optionaler Dienst fehlt | 06.12. 12:48 | FreeLLMAPI aus: Projektfrage lokal über `planer`; die Cloud-Rolle zeigt „Rückfall nach: cloud.auto:smart: HTTP 500“ und antwortet über die direkte NVIDIA-Verbindung | bestanden (Einschränkung: Modellliste zeigt das Glied weiter an) |
| Ressourcenwerte | 06.12. 12:56 / 13:27 | RAM und Platten stimmen mit Windows überein. Bei laufendem Stack: RAM frei 10,9 GB, VRAM frei 18,4 GB, WSL 1,5 GB. Ausfall von nvidia-smi bzw. PowerShell simuliert: null und S03, übrige Werte gültig. Falsche Eingabe: Exit 2. | bestanden |

Offen in AP01: Ein-Klick-Lauf mit dem echten Launcher und dem Browser des Nutzers nach dem AP01.02-Umbau, AP01-T03 (dauerhafte Kontingentsperren), AP01.03a ff. laut Bau-Reihenfolge. Testskripte lagen im Sitzungs-Scratchpad und sind nicht dauerhaft gesichert. Übergabe an AP02: `kiz_dienste.py ressourcen` ist die Messquelle für AP02.06a.

## Umsetzungsstand 06.12.2026 · AP01.03a und AP01.03e

Nachweisstufe: **Getestet**. Offen sind die Sichtprüfung der Kopfzeile in der Oberfläche durch den Nutzer und die Abnahme.

**AP01.03a Bootstrap-Router.**
- Neue Katalogeinträge: `lokal-schwer` (`qwen3:32b`, nur per Steuerwort) und `lokal-code` (`qwen2.5-coder:14b`).
- Der Klassifikator liefert das Profil v0 `{art, d, projekt}` (gleiche Form wie das spätere Auftragsprofil AP03.09a) und sieht die letzten drei Nutzernachrichten.
- D-Regeln im Katalog: leichte Cloud-Denk- oder Code-Aufgabe → `cloud-schnell`; schwere Alltagsfrage → `cloud-denken`; schwere Frage an `schnell` → `lokal-denken`.
- `@leicht`/`@schwer` überstimmen die Stufe. M12 bei ungültigem Profil.

**AP01.03e Transparenz.**
- Jede Antwort beginnt mit Rolle, Stufe, **konkretem Modell** und Grund, auch bei lokalen Modellen. Beispiele:
  - „↪ `planer` → qwen3:14b (Regel)“
  - „↪ `cloud-schnell` · D0 → nvidia/nemotron-3.5-lightning-30b-a3b (Klassifikator, 0.9 s)“
- Das Protokoll in der Tabelle `entscheidungen` (`NEXUS/nexus.db`) enthält Zeit, Chat-ID, Profil, Rolle, Kandidaten, Ausschlüsse, Wahl, Modell und Wechsel, aber keine Nachrichteninhalte. M15 bei Schreibfehler.

| Test | Ergebnis |
| --- | --- |
| Einheit `NEXUS/tests/ap0103a_unit.py` | 26/26 (Profil gültig/ungültig, D-Regeln, Kontext, `@leicht`/`@schwer`, M12, M02, Steuerwort ohne Klassifikator, Folgefrage mit neuer Kopfzeile) |
| Regression AP02.01b `ap0201b_pipe_test.py` | 11/11 (inklusive neuer Fälle: Filter auch mit Schalter aus) |
| **AP01-T06** `ap01_t06_stufen.py` (30 eingestufte Fragen, 10 mit Projektbezug, echter Klassifikator) | **27/30 = 90 % richtige Stufe** (Abnahme ≥ 80 %). 1 × M12 sauber abgefangen. Projektbezug 27/29 richtig. Klassifikator Ø 0,74 s. |
| T06 Abdeckung der Katalogmodelle | Der Klassifikator wählte 6 Rollen. Die übrigen sind begründet nicht klassifikatorwählbar: Bild/Lang über Bedingung, direkte Werkzeugmodelle, `cloud` nur über `#cloud`, lokale Rückfälle und `lokal-*` über Ketten bzw. Steuerwort. |
| T06 persönliche Testdaten | über T09-Pipe10/11 belegt (bereinigt bzw. lokal) |
| Live Kopfzeile und Protokoll (4 Fragen) | Lokales (qwen3:14b, qwen2.5-coder:14b) und Cloud-Modell sichtbar; Protokolleinträge vorhanden |

Befunde für AP03.09a:
- „Unterschied RAM und VRAM“ ging per Themen-Stichwort an `projekt`.
- `aporia-coder` lehnt allgemeine Codefragen ab, weil er nur Projektwissen nutzt.

Beides belegt, dass die Stichwortentscheidung ersetzt werden muss (nächster Schritt).

## Umsetzungsstand 06.12.2026 · AP01.03d

Nachweisstufe: **Implementiert, offline getestet**. Live-Abnahme (AP01-T07 und AP02-T08 über „Automatisch · Werkzeuge“, mit Bestätigung **und Ablehnung**) steht aus. Dafür braucht es Ollama, das Codex gerade für Audio-Tests nutzt, und den Browser des Nutzers.

- **Spike:** `KI_Daten\Agenten\AP0103d_Spike.md`. Weg a und b verworfen (Quelltext), Weg d gewählt (natives Router-Modell), Weg c bleibt Rückweg.
- **Neu:** `Agenten\auto_werkzeuge_einrichten.py [--aus] [--trocken]` legt das Router-Modell `auto-werkzeuge` an.
  - Code-Muster → `qwen2.5-coder:14b`, sonst `qwen3:14b`.
  - `toolIds` `nexus_steuerung`, `ordnerfreigaben`.
  - Ohne Decisions-API, also kein zusätzlicher Modellaufruf.
  - Sicherung der vorherigen Router-Konfiguration: `router_models.vorAP0103d.json` (leer).
- **Geändert:**
  - `modellkatalog.json` (Sicherung `.vorAP0103d.bak`): Eintrag `werkzeuge` (`direkt`) mit Regeln für Not-Aus, Modus, Vorabfreigabe und Dateien in Freigaben.
  - `auto_modell_pipe.py` (Sicherung `.vorAP0103d.bak`): Werkzeughinweis trägt Code M14. Eingespielt.
- **Tests:**
  - `NEXUS\tests\ap0103d_test.py --rueckweg` 23/23.
  - Regression `ap0103a_unit` 26/26, `ap0201b_pipe_test` 11/11, `ap0309a_unit` 11/11.
- **Leistung:** Keine zusätzlichen Modellaufrufe. RAM frei 18,2 GB, VRAM 1,8 GB belegt (nur `bge-m3` aus dem Wissensabgleich geladen).
- **Grenzen:**
  - Muster gelten für den ganzen Verlauf: nach Code bleibt der Chat beim Coder.
  - Profil-, D- und Datenregeln der Pipe gelten im Router-Modell nicht, daher nur lokale Ziele.
- **Übergabe an AP01.03b:**
  - Werkzeugfähigkeit: `qwen3:14b`, `qwen3:32b`, `qwen2.5-coder:14b` (legacy).
  - Architekturfrage für den Nutzer: ganzes „Automatisch“ als Router-Modell mit eigenem lokalem Decisions-Dienst?

## Nachtrag 06.12.2026 (14:30) · AP01.03d live

| Test | Ergebnis |
| --- | --- |
| Live-Befund | Über das Router-Modell kamen zuerst leere Antworten ohne Werkzeugaufruf. Ursache (`main.py`): `function_calling` wird aus der Modellzeile der **Router-ID** gelesen, bevor das Ziel gewählt ist, also galt `native`. Korrektur: `auto_werkzeuge_einrichten.py` legt eine Router-Zeile mit `legacy` an. Offline-Test R7. |
| `ap0103d_live.py` (API) | **2/2**. L1 lesend: Router → `qwen3:14b`, `dateien_anzeigen` R1 erlaubt, Liste korrekt. L2 schreibend ohne Dialog: Richtlinie `bestaetigen`/F01 → nicht geschrieben, Datei nicht vorhanden. |
| Offen | AP02-T08 im Browser des Nutzers (Dialog „Zustimmen“ und „Ablehnen“ unter „Automatisch · Werkzeuge“). |

## Umsetzungsstand 06.12.2026 · AP01.03b (Modell- und Anbieterregister), vorgezogen

Nachweisstufe: **Implementiert, getestet (Schritte 1–3)**. Schritt 4, die Pipe liest das Register (Schalter `register_v1`), ist vorbereitet (`sperre_fuer_pipe`), aber noch nicht in die Pipe eingebaut.

- **Neu:**
  - `NEXUS/vertraege/modell.schema.json`
  - `NEXUS/register_abgleich.py` (migrieren, abgleich, liste, status)
  - Tabelle `modelle` in `nexus.db`
- **Stand:** 444 Einträge.
  - 22 aus der Migration: 15 Cloud-IDs des Katalogs, kostenlos und produktiv bzw. geprüft; 5 Ollama-Modelle mit RAM-Wert; Codex und Claude Code als Kandidaten mit Abo.
  - 422 neue Kandidaten aus Open WebUI, vor allem OpenRouter.
  - Leistungsfelder bleiben leer, bis AP03.10 misst.
- **Planänderung:** Abgleichsquelle für die Cloud ist die Modellliste von Open WebUI (alle 5 Verbindungen, so ruft die Pipe auf), nicht nur FreeLLMAPI. FreeLLMAPI listet 326 eigene Alias-IDs, die nicht den IDs in Open WebUI entsprechen.
- **Befund:** Die OpenRouter-Verbindung (Index 4) hat keinen Modellfilter. Dadurch stehen rund 420 OpenRouter-Modelle in der Auswahl, auch kostenpflichtige. Die Pipe nutzt nur die `kostenlos`-Liste (M08), bei Handauswahl ist das aber möglich. Entscheidung des Nutzers, vorgeschlagen für AP02.05/AP06.
- **Test:** `NEXUS/tests/ap0103b_test.py` 21/21. Geprüft:
  - Migration vollständig, Ollama mit RAM-Wert, Leistungsfelder leer, keine Schlüssel;
  - Agenten nur Kandidat;
  - Abgleich nur als Kandidat, ohne Statusänderung, beim zweiten Lauf nichts Neues;
  - Statusregeln (Kandidat → produktiv abgelehnt);
  - Pipe-Sperre M11/M08;
  - 2 Negativtests.

## Nachtrag 06.12.2026 · AP01.03b Schritt 4 (Pipe liest das Register), eingeschaltet

- `auto_modell_pipe.py` (Sicherung `.vorAP0103b.bak`): `register_laden` (nur lesend, Fehler → keine Cloud), `register_sperre` (M11 Status, M08 Kosten). Die Kette überspringt nicht freigegebene Modelle, der lokale Rückfall bleibt.
- Katalog `register_v1: true` (Sicherung `.vorAP0103b.bak`), Rückweg `false`.
- **Tests:**
  - `ap0103b_pipe_test.py` 11/11 (inkl. „echtes Register erlaubt alle Katalog-Cloudmodelle“ → Einschalten ändert den Betrieb nicht).
  - Regression 26/26, 11/11, 11/11, 23/23.
  - Live `ap0309a_live.py` 5/5 nach dem Einschalten, RAM 16,0 GB frei.
- Definition of Done erreicht: Die Pipe läuft auf dem Register, der Katalog liefert Rollen und Ketten.

## Umsetzungsstand 06.12.2026 · AP01.04a Persistentes Kontingent- und Sperrbuch

Nachweisstufe: **Implementiert, getestet, live geprüft**.

- `auto_modell_pipe.py` (Sicherung `.vorAP0104a.bak`), neue Tabellen in `nexus.db`:
  - `sperren` (überleben Neustarts);
  - `sperr_log` (gesperrt/frei; nach Ablauf ist der nächste echte Aufruf der Probeaufruf);
  - `verbrauch` (je Cloud-Antwort mit `usage`-Token).
- **Fehlerklassen:** K01 429 mit Wartezeit (Retry-After-Kopf oder „try again in …“), K02 erschöpft, 410 oder Zugang verweigert (24 h), K03 Reserve für D3/D4, K04 geschätzt, K05 Sperrbuch defekt (Speicherbetrieb plus Hinweis in der Kopfzeile).
- **Kontingente** im Katalog unter `kontingente` (auch gemeinsam für mehrere Modelle). Noch keine Werte eingetragen: Die Grenzen der Gratis-Anbieter sind unbelegt, Schätzungen erst nach Messung.
- **Tests:** `ap0104a_test.py` 23/23 (AP01-T03 Neustart, Wiederfreigabe, K05, Verbrauch, gemeinsames Kontingent, Reserve, ERR-001/002).
- **Live:** Groq-Sperre in der Datenbank (24 h), zweite Anfrage überspringt sie, Verbrauch mit Token gebucht.

## Umsetzungsstand 06.12.2026 · AP01.04b Fehlerklassen und begrenzte Eskalation

Nachweisstufe: **Implementiert, getestet (Fehlerinjektion)**.

| Klasse | Reaktion |
| --- | --- |
| Anbieter (5xx), Zeit, leer | nächster Kandidat |
| Kontingent (429/403/410) | Sperre plus nächster Kandidat |
| Ressource lokal (Speicher) | **warten**, kein Wechsel auf ein weiteres großes Modell (M13-Meldung) |

- Höchstens 3 Versuche je Auftrag. Danach M13 mit letztem Stand, aber genau ein lokaler Rückfall bleibt erreichbar.
- Kein Wechsel in ein Modell ohne Datenfreigabe: Lokale Rollen haben keine Cloud-Glieder, Cloud nur über Register und Filter.
- **Test:** `ap0104b_test.py` 11/11, mit Schein-Server und einer Injektion je Klasse.
- **Regression:** 26/26, 11/11, 11/11, 23/23, 11/11.
- **Sicherung:** `.vorAP0104b.bak`.

## AP01.03c · Router v2 auf Messwerten (06.12.2026, Nachweisstufe: getestet, live eingeschaltet)

- `NEXUS/router_v2.py` (reine Funktion): D0 → harte Filter H1–H8 (durch keinen Score aufhebbar; H4 zuerst, ungeprüfte/unregistrierte nie) → Q_min(D) +0,05 bei hoher Auswirkung → nur gemessene Kandidaten (n ≥ 10) mit LCB ≥ Q_min → geringster Aufwand A = 0,5·RAM + 0,3·Kontingent + 0,2·Latenz, Gleichstand höhere LCB. Ohne Messwerte Bootstrap-Rang mit Prüfpflicht; kein Kandidat → M10 lokaler Rückfall.
- Pipe: `router_v2_anwenden` ordnet die Versuchsliste neu (RAM frei über psutil für H8), jeder Fehler → Kette unverändert („R2 aus“). Entscheidung steht im Entscheidungsprotokoll (`grund` … `R2 bootstrap|v2|M10`).

| Test | Ergebnis |
| --- | --- |
| `ap0103c_test.py` (Simulationsfälle 1, 2, 4–7, 14, 16, 17, 21, 23, 24, gefälschtes Leistungsbuch, Grenzwerte Q_min, n=9, Reproduzierbarkeit) | 26/26 |
| `ap0103c_pipe_test.py` (Einbindung, M10, fehlende Datei) | 5/5 |
| Regression ap0103a/b, ap0103d, ap0104a/b, ap0205_0206 | 26/26, 11/11, 21/21, 23/23, 23/23, 11/11, 32/32 |
| Live `ap0309a_live.py` | 5/5, Protokoll „R2 bootstrap“ |

Nicht-Router-Simulationsfälle (3, 8–13, 15, 18–20, 22, 25) sind ihren Paketen zugeordnet (siehe Testausgabe). Router v2 entscheidet erst nach mehr Benchmarkfällen (n ≥ 10 je Klasse) anders als der Bootstrap.

## Gesamtstand 06.12.2026, 15:30 · Bau-Reihenfolge 0–13 umgesetzt

| Schritt | Pakete | Stand |
| --- | --- | --- |
| 0–9 | AP01.01–04, AP02.01–03, AP03.01/01b, AP03.09a, AP03.10, AP01.03b/d | getestet (Berichte in AP01–AP03) |
| 10 | AP02.05a, AP02.06a | getestet, eingespielt |
| 11 | AP03.06a–c, AP01.03c | getestet, Router v2 live |
| 12 | AP03.03b, AP03.04b, AP03.09b | getestet, eingespielt |
| 13 | AP04.06, AP05.07, AP06.04, AP06.05 | getestet |

Der Code liegt in `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten` (nicht in diesem Repository); dieses Repository enthält Pläne und Berichte. Übergabe: `KI_Daten\Agenten\NEXUS_Uebergabe_2026-12-06.md`.

Offen beim Nutzer: Claude Code und Codex im Container `kiz-open-terminal` anmelden (Nachweis AP03.01, Lehrer AP03.06b), Dialogtest AP02-T08 im eigenen Browser, `datenregel_v2` schalten, alle Abnahmen.
Offen im Plan: Fachpakete AP04.01–05, AP05.01–06, AP06.01–03, AP06.06, AP06.07.

## AP01.03f · „Automatisch“ mit Werkzeugen, Modelle geordnet (06.12.2026, Nachweisstufe: getestet)

- „Automatisch“ reicht Werkzeuge und Skills an jedes gewählte Modell durch, wechselt bei Ausfall oder Limit und fällt zuletzt auf `qwen3:14b` (lokal) zurück. Auswahlliste: 457 → 14 Modelle in vier Gruppen (`Agenten/modelle_ordnen.py`, Rückweg `--zurueck`).
- Rückfrage vor jedem Werkzeugaufruf (Modus `ask`, `Agenten/rueckfragen_einrichten.py`, Rückweg `--aus`).
- Sicherheitsregeln sind fest. Abläufe, Beispiele und Wissen gelten für die Modelle nur als Empfehlung.

| Test | Ergebnis |
| --- | --- |
| `ap0103f_lokal_fallback.py`: alle Cloud-Modelle gesperrt (simuliert), lokale Antwort echt | bestanden, 8 s, Werkzeugaufruf durch `qwen3:14b` |
| Claude Code, Rückfrage ablehnen/erlauben | 1/1, 1/1 |
| Pipe-Regression `ap0103b`, `ap0103c`, `ap0309b` | 11/11, 5/5, 4/4 |

Offen: Codex-Rückfrage (Nutzungslimit am Testtag); Song über „Automatisch“; `ap0103d_test.py` erwartet noch den alten Katalogeintrag; `ask` fragt auch bei reinen Leseaufrufen.
