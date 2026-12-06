# NEXUS-Masterplan – Aktualisierung V1.2 (Planungsstand)

Stand 06.12.2026 · **Status: Planung, keine Implementierungsfreigabe.**
Bezieht sich auf: `Masterplanplan1.md` (V1.0.0), `masterplanergänzung.md` (V1.1.0), `MASTERNPLAN1.md`, `Pruefbericht_Masterplan_2026-12-05.md`, `NEXUS_IST_STAND_2026-12-06.md`, `NEXUS_SKILL_UND_WERKZEUGLISTE.md`, `KI_Daten\Agenten\Baustein10_Abschlussbericht.md`.

Regel für dieses Dokument: Jede Aussage zum Ist-Stand hat eine Prüfquelle (Befehl/Datei, Datum). Was nicht geprüft wurde, steht als **offen**. Nichts hier ist „abgenommen“, das vergibt nur der Nutzer.

---

## 1. Was sich seit V1.0/V1.1 und dem Prüfbericht geändert hat

| Thema | Alter Stand (Fundstelle) | Geprüfter Stand 06.12.2026 | Prüfquelle |
|---|---|---|---|
| Betriebssystem | Windows 11 Enterprise **Evaluation**, Ablauf 01.02.2027 (Prüfbericht Nr. 8) | **Windows 11 Home** (Core), 26H2, Build 26300.9457, neu installiert 05.12.2026 20:51, **dauerhaft aktiviert** (OEM) | `Win32_OperatingSystem`, `slmgr /xpr`, `SoftwareLicensingProduct` |
| Blocker Lizenz | „Blocker“ | **entfällt** | wie oben |
| Isolationsbasis | „kein Docker, kein WSL; Sandbox/Hyper-V ungeprüft“ | kein Docker. WSL **nicht installiert** (nur `wsl.exe`-Stub). **Windows Sandbox fehlt** (`WindowsSandbox.exe` nicht vorhanden). Home-Edition: Hyper-V und Sandbox sind auf Home nicht vorgesehen; Feature-Abfrage braucht Adminrechte → **offen, aber praktisch ausgeschlossen** | `Get-Command`, `Test-Path`, `wsl --status` |
| Benutzerkonten | – | Ein aktives Konto `OohnnoO` (Administratorgruppe, Sitzung ohne Erhöhung). Kein Worker-Konto | `Get-LocalUser`, `whoami /groups` |
| Hardware | „rund 32 GB“ | Ryzen 9 7950X3D, 31,1 GB RAM, RTX 4090 24 564 MiB (Treiber 621.47), frei: C 275 GB, D 410, E 296, F 758, G 409 | `Win32_*`, `nvidia-smi`, `Get-PSDrive` |
| Virenschutz | – | Surfshark aktiv, Defender **passiv** (Echtzeit aus) | `SecurityCenter2`, `Get-MpComputerStatus` |
| Antigravity CLI | „1.5.25, lesender Test bestanden“ (V1.0 §3.4); Ist-Stand 06.12.: „Datei fehlt“ | `agy.exe` war nach der Neuinstallation weg, **heute 08:44 neu installiert**, Version 1.5.25, im PATH; Testauftrag `agy -p … --mode plan` → „Antigravity bereit“ | `agy --version`, Testlauf |
| Open Terminal Port | 8000, Konflikt mit Unreal-MCP (Prüfbericht Nr. 13) | Starter und Open-WebUI-Verbindung „Lokaler PC“ auf **8001** (geändert 06.12. 09:04 durch eine parallele Sitzung, Sicherungen `*.before-open-terminal-8001`). Live-Start auf 8001 **nicht von mir geprüft** | `_start_open_terminal.bat`, `webui.db` (nur lesend) |
| ERR-005 Ursache | „`access_grants` leer“ | **Fehldiagnose.** `access_grants` regelt nur, *welche Open-WebUI-Benutzer* die Verbindung nutzen. Open Terminal 0.18.9 hat **keine Ordnerbegrenzung**; `file_browser_root` ist laut Doku nur Anzeige („does not restrict terminal commands or file APIs“). Es läuft mit allen Rechten des Benutzers `OohnnoO` | Context7: `/open-webui/open-terminal`, `/open-webui/docs`; `open-terminal run --help` |
| FreeLLMAPI | „geplant/zu prüfen“ (V1.0 §3.2) | seit Baustein 6 eingerichtet; **jetzt nicht laufend** (Port 3001 frei) | Baustein-6-Bericht, `Get-NetTCPConnection` |
| OmniRoute | „grundlegend eingerichtet“ (V1.0 §3.2) | nicht im PATH, kein Port → **unbelegt** | `Get-Command omniroute` |
| Dienste jetzt | – | Es lauscht nur Musik-API **8770**. Open WebUI 8080, Ollama 11434, FreeLLMAPI 3001, Open Terminal 8001, ComfyUI 8188, Executor 8791: **aus** | `Get-NetTCPConnection` |
| Musik-API | Ist-Stand: „kein aktiver Musikserver“ | `/status`: `musik_server: true`, Stimme/SFX nicht geladen (Zustand schwankt, beide Angaben waren zum jeweiligen Zeitpunkt richtig) | `GET /status` |
| Lokale Modelle | 4 Modelle | 5 Manifeste: llama3.2:3b, qwen2.5-coder:14b, qwen3:14b, qwen3:32b, bge-m3 (Ollama 0.31.1 Client, Server aus) | Manifestordner |
| Werkzeuge | uv fehlte | uv 0.13.13, Git 2.56.1, Node 26.14, FFmpeg 9.1, Claude Code 2.1.337, Codex 0.174.0, OpenCode 2.4.5, Open Terminal 0.18.9, Python 3.12.10 (KI-Zentrale), Open WebUI 0.13.5 | `--version` |
| Kreativprogramme | Blender/Resolve „nicht gefunden“ | Blender 5.3, UE 5.7 + 5.8 (`C:\Program Files`), DaVinci Resolve **21.2.0.6** unter `D:\MAX_RAW_VIDEOTHEK\DAVINCI\Programm`, Produktname ohne „Studio“ → **vermutlich Free-Edition** (externe Skriptsteuerung dann nicht verfügbar; endgültig offen) | Ordner, Verknüpfung, `VersionInfo` |
| Local Executor | – | `local_executor.py` enthält feste **A:**-Pfade (Z. 25, 118, 122); Laufwerk A: existiert nicht | `Select-String` |

### Widersprüche zwischen den Dokumenten (nicht still behoben)

1. V1.0 §3.4 „Antigravity CLI 1.5.25, Test bestanden“ ↔ Ist-Stand 06.12. „Datei fehlt“ ↔ jetzt wieder vorhanden. Ursache: Windows-Neuinstallation/App-Update am 05.12. abends.
2. Prüfbericht Nr. 13 nennt `access_grants` als Ursache von ERR-005 ↔ Dokumentation: steuert nur Benutzerzugriff. Korrigiert in §3 unten.
3. Zwei Sitzungen arbeiten parallel an denselben Dateien (Launcher, `webui.db`, Plan-Ordner). **Risiko von Überschreibungen.** Vorschlag: eine Sitzung führt, die andere nur lesend (Entscheidung E-0).

---

## 2. Korrekturen am Masterplan (V1.0 → V1.2)

| Stelle | Änderung |
|---|---|
| §0 | Version 1.2.0, Status weiterhin „Architekturentwurf“; Betriebssystem „Windows 11 Home 26H2 (aktiviert)“ |
| §0, §17, §41 | **Präfix `NX-`** für Foundations, AP und Gates (`NX-F00`, `NX-AP00.01`, `NX-G01`), um Verwechslung mit APORIA F01/AP09 im Router und RAG zu vermeiden |
| §2.1 | `NEXUS_START.bat` = Weiterentwicklung von `START_KI_ZENTRALE_SAFE.bat`, kein Neubau. OmniRoute aus der Startliste streichen, bis belegt |
| §3 | durch Tabelle §1 dieses Dokuments ersetzen; neue Zeile „Vorhandene KI-Zentrale“: Themen-Router, Pipe „Automatisch“ v2.0 (Ketten, Sperren, Positivliste), Agententeam, Wächter, Reflexion, Auftragsbuch, Skills-Abgleich, 11 Wissenssammlungen |
| §4 ERR-005 | Ursache neu: „Open Terminal läuft mit Benutzerrechten, keine eingebaute Ordnergrenze.“ Abhilfe nur über Windows-Rechte (eigenes Konto) oder Abschalten |
| §4 ERR-003 | Ergänzung: Verdacht Kaltstart qwen3:14b (Klassifikator-Zeitlimit 40 s), nicht nachgestellt |
| §4 neu ERR-009 | Feste A:-Pfade in Local Executor und ComfyUI-Bridge |
| §4 neu ERR-010 | `agy.exe` wird bei App-Update/Neuinstallation entfernt; Neuinstallation `irm https://antigravity.google/cli/install.ps1 \| iex` |
| §7.8 | Container/VM/Sandbox auf diesem PC **nicht verfügbar**. Primäres Isolationsverfahren: **eigenes Windows-Standardkonto** mit NTFS-Rechten nur auf freigegebene Ordner. WSL2 nur als spätere Option (Installation = Systemänderung, eigene Entscheidung) |
| §10.1 | FreeLLMAPI als vorhanden; OmniRoute „unbelegt“ |
| §13.5 / §36 | Resolve: vermutlich Free → Plan geht von **FFmpeg als Schnittweg** aus (§36.4), Resolve-Skripting erst nach Editionsnachweis |
| §23 | Entscheidungen neu sortiert (siehe §4 dieses Dokuments) |
| §45 | F13 und F14 nach hinten, F15/F16 als **Phase 2** außerhalb G12 (wie in §45 schon für F15/F16 angelegt) |

---

## 3. Machbarkeit je Foundation (neu bewertet)

| Foundation | Einschätzung | Begründung / was es schon gibt |
|---|---|---|
| NX-F00 Bestandsaufnahme | **machbar, sofort** | rein lesend; dieses Dokument ist eine Vorstufe. Ergebnisdateien `hardware_inventory.json` usw. per Skript reproduzierbar machen |
| NX-F01 Sicherheit | **machbar, Kernpunkt** | Ohne VM/Sandbox bleibt das eigene Windows-Konto als echte Grenze. Policy, Risikoklassen, Freigaben sind Software. AP01.04 hängt an E-2 |
| NX-F02 Start/Dienste | machbar | Starter, `CHECK_KI_ZENTRALE.bat`, `kiz_status.py` vorhanden; fehlt: Bereitschaftsprüfung statt fester 45 s, Doppelstart-Erkennung für alle Dienste |
| NX-F03 Persistenz | machbar | SQLite-WAL; vorhandenes Auftragsbuch prüfen (Reuse) |
| NX-F04 Modelle/Kontingente | **teilweise vorhanden** | Pipe `auto` v2.0. Fehlt: Sperren dauerhaft, 429-Wartezeit, Tokenschätzung, ERR-001. Oberflächenabnahme N-T12 offen |
| NX-F05 Agenten | machbar | Claude Code, Codex, OpenCode, Antigravity haben nicht-interaktive Modi (`agy -p`, geprüft). AP05.02 (Open Terminal) = Sicherheitsbaustein zuerst |
| NX-F06 Orchestrierung | schwer | lokale 14b-Modelle als Planer unzuverlässig (Baustein 8). Realistisch: Coding-Agenten führen aus, NEXUS verwaltet Aufträge |
| NX-F07 Sprache | teilweise | hängt an Open-WebUI-Sprachmodus; ERR-004 offen |
| NX-F08 Wissen | großteils vorhanden | Abgleich, Sammlungen; `MASTERNPLAN1.md` Schritt 1 umsetzbar |
| NX-F09 Programme | gemischt | Musik-API läuft (bester Pilot). Blender 5.3 Hintergrundmodus gut. UE 5.7/5.8 teilweise. ComfyUI: Workflow für Render fehlt. Resolve Free: nur FFmpeg-Weg |
| NX-F10/F11 | machbar | Dashboards in Open WebUI begrenzt |
| NX-F13 Selbstentwicklung | höchstes Risiko | DEV/TEST/PROD auf einem PC ohne VM sehr aufwendig → zuletzt, verkleinert |
| NX-F14 SDK | machbar, später | erst wenn 2–3 Adapter existieren (sonst Abstraktion ohne Vorbild) |
| NX-F15 Social Media | eingeschränkt | Veröffentlichen per API verlangt App-Prüfungen bzw. kostet (X). Ziel: Entwürfe |
| NX-F16 Finanzen | bis Paper-Trading | Anbindung des bestehenden Handelssystems; Live-Handel ausgeschlossen |

Zeitbedarf unverändert grob: 117 AP im Baustein-Zyklus ≈ mehrere Monate.

---

## 4. Entscheidungen, die vor dem Bau fallen müssen

Reihenfolge nach Dringlichkeit. Vorschläge sind Empfehlungen, keine Festlegung.

| Nr | Entscheidung | Vorschlag | Warum jetzt |
|---|---|---|---|
| E-0 | Welche Sitzung führt (Claude Code / Codex)? | eine führt, die andere prüft nur lesend | parallele Änderungen heute 09:04 |
| E-1 | Open Terminal bis zur Absicherung | Verbindung „Lokaler PC“ **ausschalten** (`enabled: false`), Browser/Desktop/Notebooks deaktivieren | ERR-005 ist ein heute bestehendes Risiko |
| E-2 | Isolationsverfahren | **eigenes Windows-Standardkonto** `nx-worker`, Rechte nur auf freigegebene Ordner; Open Terminal und Agenten-Adapter laufen darunter | einzige echte Grenze auf Windows Home |
| E-3 | Freigegebene Projektordner | Liste festlegen (z. B. `E:\AI Programms\VERwaltungs_Zentrale\KI_Projekte`, Musik-Ausgabe, ein Test-Repo) | Voraussetzung für E-2 |
| E-4 | Open-WebUI-Integrationsmethode | serverseitige OpenAPI-Tools bzw. Pipes zu einem NEXUS-Dienst; eingebaute Werkzeuge mit Hostzugriff bleiben aus | Gateway-Pflicht §5.1 D |
| E-5 | Installations-/Laufzeitordner | Vorschlag `E:\AI Programms\VERwaltungs_Zentrale\NEXUS` | für Bauplan F00/F02 |
| E-6 | Cloud-Datenfreigaben | bestehende Regel aus Baustein 10 übernehmen (Projektinhalte bleiben lokal) | Reuse |
| E-7 | WSL2 installieren? | **vorerst nein** | Systemänderung, nicht nötig für E-2 |
| E-8 | OmniRoute | aus dem Plan streichen, bis belegt; Routing bleibt Pipe `auto` | unbelegt |

Die übrigen Punkte aus V1.0 §23 (STT/TTS-Modell, Aufbewahrungsfristen, Medienlizenzen, …) bleiben offen und werden in der jeweiligen Foundation entschieden.

---

## 5. Aktualisierte Reihenfolge der nächsten Bausteine

| Schritt | Baustein | Art | Fertig, wenn (Nachweis) |
|---|---|---|---|
| 1 | **Open Terminal vorläufig abschalten** (nach E-1) | Sicherheit, klein | `webui.db` zeigt `enabled: false`; Werkzeug im Chat nicht mehr wählbar (Nutzer bestätigt); Starter startet Open Terminal nicht mehr automatisch |
| 2 | **NX-F00 Bestandsaufnahme als Skript** | lesend | Skript erzeugt die vier Inventar-JSONs; zweiter Lauf ergibt dieselben Werte; Abweichungen zu diesem Dokument sind begründet |
| 3 | **NX-AP01.04 / AP05.02 Worker-Konto** (nach E-2, E-3) | Sicherheit | Negativtests: `nx-worker` kann `C:\Users\OohnnoO` nicht lesen, keine Datei außerhalb der Freigaben schreiben; Positivtest in Freigabeordner klappt; Open Terminal läuft unter `nx-worker` |
| 4 | Gemeinsamer Start + „Automatisch“ abnehmen (NX-F02/F04-Teil) | Reuse | Start aus ausgeschaltetem Zustand, zweiter Aufruf ohne Doppelprozesse, simulierter 429 löst Kette aus, Nutzer bestätigt N-T12 |
| 5 | Erster Werkzeugpilot `musik_status` (OpenAPI-Tool) | lesend | Chat zeigt denselben Status wie `GET /status`, Aufruf im Dienstprotokoll |
| 6 | Local Executor auf E: (ERR-009) | Reparatur | `/status` auf 8791, Pfad außerhalb der Wurzel abgewiesen |
| 7 | Antigravity/Codex-Adapter (NX-AP05.03–05) | erst nach Schritt 3 | delegierter Testauftrag im Testrepo unter `nx-worker`, Diff + Testergebnis zurück |

Parallel möglich (rein lesend): `MASTERNPLAN1.md` Schritt 1.

---

## 6. Prüfgrenzen dieses Dokuments

- Nicht geprüft: Live-Start von Open Terminal auf 8001, Open WebUI/Ollama/FreeLLMAPI im Betrieb (alle aus), Cloud-Anbieter-Verfügbarkeit, Resolve-Edition endgültig, Windows-Features mit Adminrechten (Hyper-V-Status).
- Nur gelesen, nichts verändert: `webui.db`, Launcher, Pläne. Einzige Änderung am System heute durch mich: keine; `agy.exe` hat der Nutzer selbst installiert, ich habe nur geprüft.
- Masterplan-Dateien V1.0/V1.1 selbst sind **nicht** geändert. Die Korrekturen aus §2 werden erst nach Freigabe durch den Nutzer eingearbeitet.
