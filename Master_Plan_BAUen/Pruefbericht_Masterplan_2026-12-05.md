# Prüfbericht NEXUS-Masterplan (V1.0.0 + Ergänzung V1.1.0)

Stand 05.12.2026 · Geprüft:
- `Masterplanplan1.md` (V1.0.0: 4090 Zeilen, F00–F12, 78 AP)
- `masterplanergänzung.md` (V1.1.0: 3031 Zeilen, F13–F16, 117 AP gesamt)
- `MASTERNPLAN1.md` (Wissensaktualisierung, 11 Sammlungen)

Abgleich mit dem tatsächlichen Stand der KI-Zentrale (Baustein 1–10) und des PCs.

## Ergebnis in einem Satz

Der Plan ist als Zielbild schlüssig und sicherheitlich sehr gut durchdacht. Er ist aber **nicht implementierungsbereit**. Erreichbar ist er nur in Teilen und nur über einen langen Zeitraum; einige Ziele hängen an Dingen, die heute fehlen oder außerhalb unserer Kontrolle liegen.

## 1. Stärken (beibehalten)

- **Sicherheit zuerst:** Risikoklassen R0–R5, Freigaben an die konkrete Aktion gebunden, Not-Aus unabhängig vom Modell, „Sprachbefehl autorisiert nichts Kritisches“.
- **„Nachweis statt Behauptung“ (§2.6) und Qualitätsstufen Q0–Q5:** passen genau zum Baustein-Zyklus mit seinen Nachweisstufen.
- **Reihenfolge:** zuerst Bestandsaufnahme (F00) und Sicherheit (F01), Gate G01 vor jedem autonomen Hostzugriff.
- **Null-Kosten-Regel mit „Unbekannter Preis = keine Nutzung“:** in Baustein 10 bereits so umgesetzt (Positivliste `kostenlos`, M08).
- **Reuse First (§27):** verlangt ausdrücklich, Vorhandenes zuerst zu prüfen.
- **Finanzen:** Live-Handel ist ausgeschlossen. Das stimmt mit den Leitplanken des Handelssystems überein.

## 2. Warum nicht implementierungsbereit

| Nr | Befund | Fundstelle | Folge |
|---|---|---|---|
| 1 | Der Plan erklärt sich selbst zum „Architekturentwurf zur Planabnahme“ ohne Implementierungsfreigabe. | §0, §23 | Formale Freigabe fehlt. |
| 2 | **20 offene Architekturentscheidungen**, darunter Isolationsverfahren, Open-WebUI-Integrationsmethode, Installations- und Laufzeitverzeichnis, Cloud-Datenfreigaben und Hardwaregrenzen. | §23 | Ohne sie ist schon F01 nicht planbar. |
| 3 | Die meisten AP bestehen aus 1–3 Zeilen: keine Ein- und Ausgaben, keine Testtabelle, keine Fehlercodes, keine Dateien. Nur F00 ist fast konkret. | §17 ff., §41 | Jedes AP braucht vor der Umsetzung einen eigenen Bauplan (Baustein-Zyklus). |
| 4 | **Die bestehende KI-Zentrale fehlt.** Themen-Router, Agententeam mit Prüfer, Wächter, Reflexion, Auftragsbuch, Skills-Abgleich und die Pipe „Automatisch“ mit Ausweichketten und Sperren kommen nicht vor. Sie decken Teile von F04 (Model/Quota Manager), F08 (Wissen) und F10 (Prüfung) bereits ab. | §3, §6 | Verstoß gegen das eigene Reuse First, Gefahr der Doppelentwicklung. |
| 5 | Veralteter Systemstand: FreeLLMAPI steht als „geplant/zu prüfen“, läuft aber seit Baustein 6 (Port 3001). ERR-003 (Modellwahl) betrifft die Pipe `auto`, die heute in Baustein 10 überarbeitet wurde. | §3.2, §4 | Der Plan startet von einem falschen Ist-Stand. |
| 6 | **OmniRoute** ist als Routing-Basis vorgesehen, auf dem PC aber nicht nachweisbar: kein Befehl im Suchpfad, kein lauschender Port, kein Ordner gefunden. | §3.2, §10.3 | Die Routing-Grundlage ist unbelegt. |
| 7 | **Keine Isolationsbasis:** kein Docker, kein WSL. Windows Sandbox, Hyper-V und ein eigenes Worker-Benutzerkonto sind ungeprüft. | §7.8, AP01.04 | G01 und damit alles Autonome hängt an dieser Entscheidung. |
| 8 | **Windows 11 Enterprise _Evaluation_ läuft am 01.02.2027 ab** (`slmgr /xpr`). | – | Ein 117-AP-Projekt auf einem System, das in rund 8 Wochen ausläuft, ist ein Blocker. Eine Neuinstallation würde die Einrichtung gefährden. |
| 9 | **Namenskollision:** F01–F06, G01–G07 und AP09.xx gibt es schon bei APORIA (Foundation F01, AP09.05/06). | §17, §41 | Verwechslungen im Gedächtnis, im RAG und im Themen-Router (Stichwörter `ap ?\d{2}`, `f0[1-6]`, `foundation`). Ein Präfix wie `NX-F00` / `NX-AP00.01` ist nötig. |
| 10 | Die Sicherheitsarchitektur verlangt ein Gateway vor jeder Ausführung. Die eingebauten Werkzeuge von Open WebUI (Open Terminal, Code Interpreter, Automationen) laufen aber an jedem externen Gateway vorbei. | §5.1 D, §7.8 | Es fehlt die Entscheidung, wie NEXUS in Open WebUI hängt: Pipe/Tool-Server oder Ablösung der eingebauten Werkzeuge. |
| 11 | Die Ergänzung V1.1 vergrößert den Umfang um 50 % (F13–F16, +39 AP), bevor F00 existiert. F16 überschneidet sich mit dem eigenständigen Handelssystem-Projekt. | §41–45 | Scope Creep. F16 muss sich auf das Handelssystem beziehen, statt es neu zu planen. |
| 12 | Einige Abnahmen sind nicht messbar, z. B. „natürliche Gespräche“, „zuverlässig“, „vollständig automatisiert“. | AC-017, AP09.03, G07 | Messgrößen und Schwellen nötig. |
| 13 | **Akute Befunde, die nicht auf den Plan warten sollten:** Open Terminal kann das Benutzerverzeichnis lesen (ERR-005, `access_grants` leer). Port 8000 belegen Open Terminal und der Unreal-MCP-Server gemeinsam. | §4 ERR-005 | Sofort absichern; entspricht AP05.02. |

## 3. Erreichbarkeit je Bereich

| Bereich | Einschätzung | Begründung |
|---|---|---|
| F00 Bestandsaufnahme | gut erreichbar | rein lesend, klar definiert |
| F01 Sicherheit | erreichbar, aber hart | Pfadprüfung und Freigaben sind machbar. Echte Isolation braucht Sandbox, VM oder ein eigenes Konto (Entscheidung offen, Nr. 7). |
| F02 Start / Dienste | gut erreichbar | `START_KI_ZENTRALE_SAFE.bat` und `kiz_status.py` sind Vorstufen |
| F03 Persistenz | erreichbar | SQLite-WAL, Standardtechnik |
| F04 Modelle / Kontingente | teilweise vorhanden | Pipe `auto` v2.0 hat Ketten, Sperren, Grenzen und Positivliste. Es fehlen Tokenschätzung, 429-Kontingentlogik und Gemini Thought Signature (ERR-001). Kostenlose Kontingente schwanken: am 05.12. fiel die Hälfte der Kandidaten aus. |
| F05 Agentenadapter | erreichbar | Claude Code, Codex und OpenCode haben CLI-Modi ohne Oberfläche. Antigravity-CLI liegt unter `%LOCALAPPDATA%\agy\bin`, steht aber nicht im Suchpfad. |
| F06 Orchestrierung | schwer | Planen, Delegieren und Abschließen komplexer Aufträge mit lokalen 14b-Modellen ist unzuverlässig (Erfahrung Baustein 8: Skills nur teilweise befolgt). Realistisch nur mit Coding-Agenten als Ausführende. |
| F07 Sprache | teilweise | STT/TTS machbar. „Natürliches Gespräch“ und Unterbrechen hängen an Open WebUI und am Browser. |
| F08 Wissen | großteils vorhanden | Wissensabgleich alle 30 Min., 11 Sammlungen, SELBSTTEST. `MASTERNPLAN1.md` konkretisiert den nächsten Schritt. |
| F09 Programme | gemischt | ComfyUI-API und Blender-Hintergrundmodus: gut. Unreal: teilweise, da Editor-Python, Remote Control und UBT vorhanden, aber nicht alles automatisierbar. **DaVinci Resolve: externe Skriptsteuerung gibt es nur in der Studio-Version.** Blender und Resolve wurden in den Standardpfaden nicht gefunden (F00 klären). |
| F10/F11 Qualität / Oberfläche | erreichbar | Dashboards in Open WebUI begrenzt; ggf. eigene Seite |
| F13 Selbstentwicklung | **höchstes Risiko** | Autonome Discovery, Implementierung und Rollout sind mit der vorgesehenen Trennung DEV/TEST/STAGING/PROD auf einem einzelnen PC sehr aufwendig. Zuletzt umsetzen oder stark verkleinern. |
| F15 Social Media | eingeschränkt | Veröffentlichen über TikTok-, Instagram- und X-APIs verlangt App-Prüfungen bzw. kostet bei X Geld. Realistisch sind Entwürfe (SM1). |
| F16 Finanzen | erreichbar bis FIN2 | als Anbindung des bestehenden Handelssystems |
| 8 parallele Aufträge | nur logisch | Eine RTX 4090 mit 24 GB trägt 1–2 große lokale Modelle. Parallel geht es nur über Cloud oder Agenten. |

**Zeitbedarf grob:** 117 AP im Baustein-Zyklus (Plan, Test, Bericht, Abnahme). Beim bisherigen Tempo von 1–3 Bausteinen pro Tag sind das 3–6 Monate reine Arbeitstage, eher mehr. Kein Ein-Wochen-Projekt.

## 4. `MASTERNPLAN1.md` (Wissensaktualisierung)

Er ist deutlich konkreter. Er hat Schritte mit „Fertig, wenn …“, einen Piloten (KI_Tools_Automation) und Chat-Abnahmefragen.
- **Schritt 1 (Quellen zuordnen) ist umsetzungsbereit**, weil er nur liest.
- Offen bleiben die alten Pfade auf A:, die leere Sammlung „Aporia“ und das Problem, dass hochgeladene Texte beim nächsten Abgleich überschrieben werden. Der Plan benennt das selbst.

## 5. Empfohlener Weg

1. **Sofort, unabhängig vom Plan:** Open Terminal absichern (ERR-005, Port 8000) und eine Lösung für die Windows-Lizenz finden (Ablauf 01.02.2027).
2. **Plan nachschärfen (V1.2):**
   - Präfix `NX-` einführen.
   - §3 auf den echten Stand bringen und die KI-Zentrale-Bausteine 1–10 als vorhandene Komponenten aufnehmen.
   - Den Status von OmniRoute klären.
   - F13–F16 als „Phase 2, nicht Teil von G12“ markieren.
3. **Entscheidungen aus §23 vorziehen,** mindestens: Isolationsverfahren, Open-WebUI-Integrationsmethode, Laufzeitverzeichnis, Cloud-Datenfreigaben.
4. **Danach F00 als ersten Baustein** mit eigenem Bauplan umsetzen. F00 ist rein lesend und klar umrissen.
5. Parallel möglich: `MASTERNPLAN1.md`, Schritt 1.

## 6. Geprüfte Fakten (05.12.2026)

- Kein Docker, kein WSL. Vorhanden: `open-terminal`, `claude`, `codex`, `opencode`, `node`. Antigravity unter `%LOCALAPPDATA%\agy\bin\agy.exe`. `uv` und `omniroute` stehen nicht im Suchpfad.
- Ports: 8000 Open Terminal (python), 8080 Open WebUI, 11434 Ollama, 3001 FreeLLMAPI.
- Windows: EnterpriseEval, Aktivierung läuft am 01.02.2027 ab.
- Open WebUI: 463 Modelle; Verbindungen Gemini, Groq, OpenRouter, NVIDIA und FreeLLMAPI; Open Terminal „Lokaler PC“ mit leeren `access_grants`.
