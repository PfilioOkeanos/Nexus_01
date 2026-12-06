# NEXUS – Skill- und Werkzeugliste

**Stand 06.12.2026 · Ergänzung zum [Ist-Stand](NEXUS_IST_STAND_2026-12-06.md)**

**Erstes Ziel:** Ein gemeinsamer Start öffnet Open WebUI und startet seine aktivierten Abhängigkeiten. In der Oberfläche ist „Automatisch“ die Modellwahl für neue Chats und wechselt bei Bedarf auf ein anderes freigegebenes Gratis-Modell. Der erste Werkzeugtest zeigt den echten Musikstatus im Chat. Darauf folgt ein Audioauftrag bis zur abspielbaren Datei.

## Wie die Teile zusammenspielen

| Teil | Aufgabe |
| --- | --- |
| ChatGPT/Codex und Claude Code | Beide können dieselben Projekt-Skills für Implementierung, Prüfung und Übergaben verwenden. Für die lokale Umsetzung ist **Codex** hier die ChatGPT-Seite. Claude Code kann denselben Auftrag bearbeiten oder die Änderung des anderen anhand des Diffs und der Abnahmekriterien prüfen. |
| Skill | Eine Arbeitsanleitung mit Auslöser, passenden Werkzeugen, Projektgrenzen, Ergebnisformat und Abnahmekriterien. |
| Open WebUI | Oberfläche für die Aufträge und deren Rückmeldung. Für den ersten Test ruft der Chat ein begrenztes serverseitiges OpenAPI-Tool auf. [Open-WebUI-Dokumentation](https://github.com/open-webui/docs/blob/main/docs/features/extensibility/plugin/tools/openapi-servers/open-webui.mdx) |
| NEXUS-Dienst und Adapter | Prüfen die Eingaben, starten freigegebene Aktionen und melden den tatsächlichen Status zurück. Blender, ComfyUI, Unreal und die Musik-API erledigen die jeweilige Arbeit. |

## Vorhandene Skills weiterverwenden

Gefunden in `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\Skills`. Die fünf Namen wurden auch im persönlichen Skillordner von Claude Code gefunden. Im geprüften persönlichen Codex-Pfad `.agents/skills` lag `context7-mcp`. Eine gemeinsame NEXUS-spezifische Skillablage im Projekt steht noch aus.

| Skill | Verwendung für NEXUS |
| --- | --- |
| `baustein-zyklus` | Umsetzung je Arbeitspaket planen, testen und nachvollziehbar abschließen. Für Codex aus der geeigneten Fassung übernehmen, sofern er dort für das Projekt noch fehlt. |
| `ki-zentrale-pflege` | Dienste, Open-WebUI-Pflege, Wissensabgleich und Diagnose. Für lokale Agenten die lokale Fassung verwenden. Die geprüfte Kopie in `KI_Daten\Skills` ist für den Open-WebUI-Kontext formuliert und beschreibt dort einen Betrieb ohne Shell-Zugriff. |
| `context7-mcp` | Aktuelle Dokumentation der jeweiligen Schnittstelle vor einer Integration prüfen. Die lokale Ablage ist belegt, die Nutzung hängt von der verfügbaren MCP-Verbindung der jeweiligen Sitzung ab. |
| `aporia-sitzungsstart` | Bei einem Auftrag im bestehenden APORIA-Spielprojekt einsetzen. NEXUS-Aufträge anhand des NEXUS-Ist-Stands starten. |
| `baustein-zuerst` | Bei Arbeit an einer Weboberfläche einsetzen, etwa wenn NEXUS später eine eigene Auftragsansicht erhält. |

## Neue Skills für Codex und Claude Code

Die Namen sind Vorschläge für wiederverwendbare `SKILL.md`-Dateien. Die Abnahmespalte beschreibt jeweils, woran die Umsetzung überprüfbar ist.

| Reihenfolge | Skill | Was der Skill anleitet | Abnahme |
| --- | --- | --- | --- |
| 0 · Start und Routing | `nexus-start-und-modellwahl` | Den vorhandenen Launcher und die Pipe „Automatisch“ erweitern. Registrierte Abhängigkeiten starten und prüfen, bestehende Prozesse wiederverwenden und das verfügbare Gratis-Kontingent über die Positivliste und Ausweichkette nutzen. | Ein Start öffnet Open WebUI mit den aktivierten Diensten. Ein zweiter Start erzeugt keine Doppelprozesse. Bei simuliertem `429` wird ein freigegebenes Gratis-Modell versucht oder lokal geantwortet. |
| 1 · Zuerst | `nexus-openwebui-tools` | Vorhandene Dienste prüfen, einen einzelnen OpenAPI-Vorgang anbinden und einen echten Tool-Aufruf im Chat nachweisen. Beim Musikpilot nur die lesende Statusfunktion bereitstellen. | Open WebUI zeigt denselben Status wie die Musik-API, und der Dienst protokolliert den Abruf. Ein gestoppter Dienst ergibt eine Fehlermeldung. |
| 2 · Zuerst | `nexus-auftraege` | Auftrag mit Projekt, Aktion, Eingaben und erwartetem Ergebnis anlegen. Auftrags-ID und Status erfassen, Fehler anzeigen und bei Wiederholung dieselbe Anfrage erkennen. Die Ausgabe anhand des gespeicherten Ergebnisses prüfen. | Ein Testauftrag ist per ID auffindbar, eine Wiederholung startet keinen zweiten Lauf, und Erfolg verweist auf eine vorhandene Ausgabedatei. |
| 3 · Lokal | `nexus-windows-executor` | Vorhandenen Local Executor und Comfy-Bridge auf die konfigurierten Projektordner umstellen. Nur registrierte Aktionen mit typisierten Eingaben zulassen und Pfade vor der Ausführung prüfen. | Executor-Status und Dry-Run laufen auf E:. Ein nicht freigegebener Pfad wird abgelehnt. |
| 4 · Erste Datei | `nexus-musikproduktion` | Musik-API für kurze Loops, Stimmen, SFX und Analyse verwenden. Ausgabeformat, Länge und Dateipfad prüfen. Später Spuren und Mixdown in eigenen Schritten erstellen. | Ein per Chat erzeugter kurzer WAV-Loop lässt sich öffnen. Auftrag, Dauer und Datei sind verknüpft. |
| 5 · Programmieraufträge | `nexus-agenten-delegation` | Einen konkreten Projektauftrag an Codex oder Claude Code übergeben. Projektordner, Aufgabe, erlaubte Änderungen und Tests mitgeben. Diff und Testergebnis an den Auftragsstatus hängen. | Ein Agent bearbeitet ein Testprojekt. Der Aufrufer erhält Diff, Testresultat und verständlichen Fehlerstatus bei einem Abbruch. |
| 6 · 3D und Spiele | `nexus-blender-assets` und `nexus-unreal-projekt` | Blender-Szenen erstellen, GLB und Vorschau exportieren. In Unreal Ressourcen importieren, ein Projekt prüfen und einen Build protokollieren. | GLB lässt sich erneut öffnen. Unreal-Testprojekt importiert das Asset und liefert ein Build-Protokoll. |
| 7 · Video | `nexus-comfy-video` und `nexus-videoschnitt` | Einen vollständigen ComfyUI-Workflow für einen kurzen Clip einreichen und die Job-ID verfolgen. Schnitt und Export über FFmpeg abnehmen. Resolve bei passender Edition und geprüfter Schnittstelle anbinden. | Ein kurzer Clip entsteht. Ein zweiter Auftrag schneidet ihn und gibt ein abspielbares MP4 mit geprüfter Laufzeit aus. |
| 8 · Verkauf und Social Media | `nexus-asset-paket` und `nexus-content-entwurf` | Drei eigene 3D-Modelle mit Vorschauen, Dateiliste, Nutzungsbedingungen und ZIP bündeln. Für eigene Kanäle Texte und Medien als prüfbare Entwürfe vorbereiten. | ZIP enthält die drei Modelle und ihre Vorschauen. Inserat und Beitrag liegen zur Freigabe vor. |
| 9 · Handelssystem | `nexus-broker-simulation` | Das separate Handelssystem in seiner Testumgebung aufrufen, einen Paper-Trade protokollieren und den simulierten Status anzeigen. | Der Bericht zeigt die ID und das Ergebnis eines simulierten Auftrags. Der Pilot verwendet ausschließlich die Testumgebung. |

## Werkzeugliste für Open WebUI und NEXUS

Die Bezeichnungen in der ersten Spalte sind geplante NEXUS-Werkzeuge. Bereits gefundene Dienste, Programme und Routen stehen in der zweiten Spalte.

| Geplantes Werkzeug | Vorhandene Grundlage | Was anzubinden ist |
| --- | --- | --- |
| `NEXUS starten` und Dienststatus | `START_KI_ZENTRALE_SAFE.bat`, `CHECK_KI_ZENTRALE.bat`, Einzelstarter der Dienste. Open Terminal ist mit **8001** eingerichtet und der Einzelstarter geprüft. Unreal-MCP ist im APORIA-Projekt separat auf **8000** konfiguriert. | Einen Windows-Startpunkt für Open WebUI bereitstellen. Abhängigkeiten und Bereitschaft je Dienst prüfen und vorhandene Instanzen wiederverwenden. Der Browser öffnet sich, sobald Open WebUI antwortet. |
| Modell **„Automatisch“** in Open WebUI | `Agenten\auto_modell_pipe.py` und `Agenten\modellkatalog.json`. Laut Baustein 10 enthält die Kette Kandidaten von NVIDIA, OpenRouter, Gemini, Groq und FreeLLMAPI. | Alle aktuell freigegebenen Gratis-Kandidaten nach Aufgabenart in einer Positivliste pflegen. Limits und Ausfälle automatisch behandeln und den Wechsel kenntlich machen. Kostenpflichtige oder nicht bestätigte Angebote bleiben außerhalb der Kette. Die Gratis-Regel gilt für WebUI-Modellanfragen. Aufruf und Kontingent der Programmieragenten werden als eigener Auftrag geprüft. |
| `musik_status` | Musik-Pipeline auf `127.0.0.1:8770`, vorhandenes `GET /status` | Ein lesender OpenAPI-Aufruf für den ersten Chat-Test. |
| `auftrag_starten`, `auftrag_status` | Vorhandenes Auftragsbuch in `KI_Daten\Agenten` | Prüfen, ob sich das Auftragsbuch für Maschinenstatus und eindeutige IDs nutzen lässt. Falls nötig eine kleine persistente Auftragsablage ergänzen. |
| `executor_status`, `comfy_dry_run` | `Local_Executor` auf **8791** mit vorgesehenem `GET /status` und `POST /comfy/dry-run`, bestehende Open-WebUI-Funktion `comfy_dry_run.py` | Projektpfade für E: reparieren, danach den vorhandenen Testpfad abnehmen. |
| `musik_loop_erzeugen`, `audio_analysieren` | Musik-API mit `POST /musik` und `POST /analyse`, FFmpeg | NEXUS erlaubt geprüfte Eingaben und gibt Dateiname, Dauer und Auftragsstatus zurück. Ein separater Auftrag kann später Stimme oder SFX erzeugen. |
| `coding_auftrag_starten` | VS Code und Visual Studio Community vorhanden. Codex, Claude Code und OpenCode im Suchpfad, Antigravity-Desktop-Ordner vorhanden. Git ist vorhanden. | Die vorhandenen Editoren und Agenten wiederverwenden. Zuerst ein registriertes Projekt mit einem Agenten testen, danach weitere Agenten über denselben Auftragsvertrag anbinden. Einen Editor beim Start nur öffnen, wenn der konkrete Auftrag ihn braucht. |
| `blender_asset_exportieren`, `unreal_build_starten` | Blender 5.3.0 mit lokal geprüftem GLB-Export und -Wiederimport, vorhandener Unreal Engine Assets Exporter, Unreal 5.7/5.8 | Zuerst Blender-Hintergrundjobs für freigegebene Projekte anbinden. NEXUS gibt Exportdatei, Auftrags-ID und Protokoll zurück. Für Live-Eingriffe in eine geöffnete Szene ist Blender-MCP eine spätere Option. Pro Spielprojekt die benötigte Unreal-Version konfigurieren. |
| `comfy_clip_erzeugen`, `video_schneiden` | ComfyUI und lokale Videomodelle, FFmpeg, DaVinci Resolve | Freigegebenen API-Workflow und feste Schnittparameter hinterlegen. Die Engine liefert Clip, Auftrags-ID und Ausgabepfad. GPU-intensive Jobs in eine Warteschlange aufnehmen. |
| `asset_paket_erstellen`, `inserat_entwerfen`, `beitrag_entwerfen` | Blender-Ausgaben, lokale ZIP- und Medienwerkzeuge | Paket und Entwürfe lokal erzeugen. Der Upload oder das Veröffentlichen ist ein eigener, bestätigter Schritt. |
| `paper_trade_simulieren`, `paper_trade_status` | Separates Handelssystem, bisher als Dokumentations-Snapshot nachgewiesen | Zuerst die vorhandene Testumgebung des Handelssystems finden und prüfen. Später einen Adapter an ihre dokumentierte Schnittstelle hängen. |

Für jeden ausführbaren Auftrag gibt NEXUS mindestens `job_id`, `status` und bei Abschluss ein Ergebnis oder einen Fehler zurück. Bei Dateien gehört der überprüfte Projektpfad dazu. Der Dienst erzwingt die Auswahl der erlaubten Aktionen und Projektordner. Die Skills halten fest, wie Codex und Claude Code diese Funktionen nutzen und prüfen.

## Gemeinsame Ablage und nächste Umsetzung

Den Inhalt jedes neuen Skills einmal pflegen. Für den gemeinsamen Einstieg reichen `name` und `description` im YAML-Kopf und ein kurzer Markdown-Ablauf in `SKILL.md`. Projektpfade und Tool-Verträge gehören in eine gemeinsame Referenz, damit spätere Änderungen für beide Agenten an derselben Stelle nachvollziehbar sind. Codex lädt die Projekt-Skills aus `.agents/skills/<name>/SKILL.md`, Claude Code aus `.claude/skills/<name>/SKILL.md`. [OpenAI-Anleitung zu Skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills), [Claude-Code-Anleitung zur Skillablage](https://code.claude.com/docs/en/skills#choose-where-skills-load)

1. `nexus-start-und-modellwahl` zuerst formulieren. Den vorhandenen Starter als gemeinsamen Einstieg für Open WebUI, Ollama, FreeLLMAPI und die aktivierten Werkzeugdienste verwenden.
2. „Automatisch“ im Chat abnehmen. Einen simulierten Kontingentfehler auslösen und prüfen, ob der Modellwechsel sichtbar ist und die Gratis-Positivliste eingehalten wird.
3. Mit `nexus-openwebui-tools` den Musikstatus anbinden und mit einem direkten API-Abruf vergleichen. Anschließend den ersten Audioauftrag mit `nexus-auftraege` bis zur WAV-Datei abnehmen.
4. Den Local Executor für E: reparieren und per Comfy-Dry-Run abnehmen. Danach folgen Blender, Unreal und Video über denselben Auftragsvertrag.

Die Liste beschreibt den geplanten Ausbau. Welche Teile bereits lokal geprüft wurden, steht im [Ist-Stand](NEXUS_IST_STAND_2026-12-06.md).
