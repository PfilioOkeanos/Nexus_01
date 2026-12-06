# NEXUS AP01 – Bestand, gemeinsamer Start und Modellwahl

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** lokaler Zugriff auf die KI-Zentrale und ihre bestehenden Startdateien.

**Ergebnis:** Ein Startknopf öffnet Open WebUI mit den benötigten Diensten. Das Standardprofil „Automatisch“ hält das Null-Kosten-Ziel ein und zeigt nachvollziehbar, welches Modell geantwortet hat.

## Die sechs Arbeitspakete

| Paket | Ergebnis | Abhängigkeit |
| --- | --- | --- |
| [AP01](Bauplan.md) | Inventar, ein Startpunkt und Gratis-Modellumschaltung | — |
| [AP02](../AP02/Bauplan.md) | Begrenzter Werkzeugzugriff, Aufträge und Wiederherstellung | AP01-Basisstart für den Chat-Test. Lokale Vorarbeiten laufen unabhängig. |
| [AP03](../AP03/Bauplan.md) | Agenten, Wissen, Sprache und Qualitätsprüfung | AP02-Auftragsvertrag und Sicherheitsfreigabe für ausführende Agenten. |
| [AP04](../AP04/Bauplan.md) | WAV, Blender-Export, Unreal-Import und Build | AP02. AP03 für Coding-Delegation. |
| [AP05](../AP05/Bauplan.md) | ComfyUI-Medien und geprüfter Schnitt | AP02. AP04 für Medien mit Audio- oder 3D-Zulieferung. |
| [AP06](../AP06/Bauplan.md) | Pakete und Entwürfe, Handelssimulation, Freigaben und Gesamtabnahme | AP01–AP05 für die Kernabnahme. Externe Fachbereiche haben eigene Abnahmen. |

## Bau-Reihenfolge: zuerst der Unterbau

Entscheidung des Nutzers vom 06.12.2026: Erst wird der Unterbau so weit wie möglich fertiggestellt, danach folgen die Fachpakete. Neue Funktionen werden in den zuständigen Bauplan AP01–AP06 eingetragen. Getrennte Parallelpläne gibt es nicht. Die Reihenfolge ist zyklenfrei geprüft ([Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md), Abschnitt 5).

| Schritt | Unterarbeitspakete | Ergebnis |
| --- | --- | --- |
| 0 | B11-Abschluss (Ein-Klick-Test mit Nutzerbrowser, Abschlussbericht) | Lebenszyklus abgenommen |
| 1 | AP01.02 Rest (T01/T02) | HTTP-Bereitschaft, Doppelstart, fehlender Dienst |
| 2 | AP02.01b | Filter für persönliche Daten, Voraussetzung der neuen Datenregel |
| 3 | AP02.03 (T08) und AP02.03b | Bestätigung überall, auftragsgebundene Vorabfreigaben |
| 4 | AP01.03a, AP01.03e | Bootstrap-Router: alle Modelle, D-Stufe, sichtbare Entscheidung |
| 5 | AP03.09a | Auftragsprofil aus dem Kontext ersetzt Stichwortentscheidungen |
| 6 | AP01.03d | Werkzeuge und Bestätigungen unter „Automatisch“ |
| 7 | AP03.01 (Container-Agenten) und AP03.01b | Claude Code und Codex im Chat, Agentenregister |
| 8 | AP03.10 (Smoke-Satz, Baseline) | erste echte Leistungsdaten |
| 9 | AP01.03b, AP01.04a, AP01.04b | Register, persistente Kontingente, Eskalation |
| 10 | AP02.05, AP02.06 | Auftragskern und Warteschlange |
| 11 | AP03.06a–c, danach AP01.03c | Lernen, Leistungsbuch, Router auf Messwerten |
| 12 | AP03.03b, AP03.04b, AP03.09b | Skills, Wissen, Gedächtnis nach Bedarf |
| 13 | AP04.06, AP05.07, AP06.04/AP06.05 | Fachprofile, Betriebsansicht, kontrollierte Verbesserung |

Die Ordner heißen wie vereinbart AP01–AP06. In Router, Wissenssammlungen und Auftragsprotokoll bezeichnet `NEXUS-AP01` dieses Paket eindeutig. Damit bleiben gleich nummerierte APORIA-Aufgaben unterscheidbar. Jedes Paket führt Bauplan, Abschlussbericht und Fixbericht. Die Berichte trennen vorhandene Nachweise von der späteren Projektabnahme.

## Zuständigkeiten für gemeinsam genutzte Bausteine

Ein gemeinsamer Baustein wird in seinem zuständigen Paket gebaut und korrigiert. Nachfolgende Pakete verlinken seinen Nachweis und testen nur die Nutzung für ihren eigenen Auftrag.

| Arbeit | Zuständiges Paket | Übergabe an andere Pakete |
| --- | --- | --- |
| Inventar, Starter, Dienste, Ressourcenmessung und Prozessbesitz | AP01.01–AP01.02 | AP02 plant Jobs nach gemessener Kapazität. Fachadapter melden Bedarf an den vorhandenen Starter. AP06 zeigt den Betriebsstatus. |
| Pipe „Automatisch“, Modellkatalog, Gratis-Kontingente und Fallback | AP01.03–AP01.04 | AP02 liefert die Datenklassifizierung für den Cloud-Schutz. AP03 nutzt die Modellentscheidung bei der Agentenzuweisung. |
| Projektregister, Zugriffsgrenzen, Freigaben, Not-Aus und OpenAPI-Gateway | AP02.01–AP02.03 | Agenten, Fachadapter und Freigabeoberfläche verwenden dieselbe Richtlinie und Schnittstelle. |
| Lesender Musikstatus und Pfadreparatur des bestehenden Executors | AP02.04 | AP04 verwendet den Musikstatus. AP05 verwendet den reparierten Executor. |
| Jobstatus, Warteschlange, Wiederanlauf und gemeinsamer Artefaktvertrag | AP02.05–AP02.06 | AP03 meldet Test und Korrekturentscheidung. AP04/AP05 ergänzen fachliche Prüfwerte. AP06 liest daraus Status und Nachweise. |
| Agentendelegation, Themen-Router, Skills, Wissensabgleich, Sprachdialog und Auftragsverständnis aus dem Kontext | AP03.01–AP03.05, AP03.09 | AP01 startet die vorhandene Wissensschleife. AP04 kann Spieleaufträge an die registrierten Agenten delegieren. |
| Unabhängige Prüfung und Entscheidung über einen Korrekturversuch | AP03.02 und AP03.06 | AP02 zählt und speichert Versuche. AP06 übernimmt Prüfberichte für die Gesamtfreigabe. |
| Website-Aufträge mit GitHub-Fortschritt und defensive Sicherheitskorrekturen | AP03.07–AP03.08 | AP06 übernimmt die Versions- und Freigabenachweise. |
| Audioerzeugung, Audacity, Blender-Export, Unreal-Szenen und Builds | AP04.01–AP04.05 | AP05 übernimmt WAV- und 3D-Artefakte. AP06 bündelt geprüfte Modelle und Vorschaubilder. |
| ComfyUI-Workflows und Nodes, Bild-/Videogenerierung, Krita und FFmpeg-/Resolve-Schnitt | AP05.01–AP05.06 | AP06 verwendet die erzeugten Medien. |
| Verkaufspakete, Social Media, Handel, visuelle Berichte, Releases und Gesamtabnahme | AP06.01–AP06.06 | AP06 verbindet vorhandene Funktionen und nimmt die übergreifenden Abläufe ab. |
| Marktanalyse und Geschäftsideen | AP06.07 | Nutzt geprüfte Quellen aus AP03 und erstellt Chancenberichte über AP06.04. |

## Gemeinsame Verträge (je genau ein Eigentümer)

Grundsatz: Agentenrolle, Modell, Anbieter, Wissen, Skills, Werkzeugrechte, Auftragskontext, Gedächtnis, Prüfung, Ressourcen und Lernen sind getrennte Bausteine. Eine Rolle ist nicht an ein Modell gebunden. Ein Modell kann mehrere Rollen übernehmen, ohne dass mehrere Modelle gleichzeitig geladen sein müssen. Jeder Vertrag wird nur an der unten genannten Stelle beschrieben, alle anderen verweisen darauf. Datenablage geplant als eine SQLite-Datei `KI_Daten\NEXUS\nexus.db` mit getrennten Tabellen je Eigentümer (offene Entscheidung O6) plus versionierte JSON-Schemas unter `KI_Daten\NEXUS\vertraege\`.

| Vertrag | Eigentümer | Nutzer |
| --- | --- | --- |
| Modell- und Anbieterregister | AP01.03b | AP02, AP03, AP06 |
| Kontingent- und Sperrbuch | AP01.04a | AP01.03, AP06 |
| Entscheidungsprotokoll der Modellwahl | AP01.03e | AP03.06, AP06 |
| Datenklassen und Filter für persönliche Daten | AP02.01b | AP01.03, AP03 |
| Freigabe- und Vorabfreigabeobjekt | AP02.03b | alle Werkzeuge |
| Auftrag, Artefakt, Warteschlange | AP02.05, AP02.06 | AP03–AP06 |
| Agentenregister (Rollen) | AP03.01b | AP01.03, AP02.05 |
| Skill-Register | AP03.03b | AP03.01b, AP02.05 |
| Wissensarten und Abruf | AP03.04b | AP03.09 |
| Auftragsprofil | AP03.09a | AP01.03, AP02.05, Themen-Router |
| Gedächtnis | AP03.09b | AP03.06, AP03.09a |
| Fehlerursachen, Leistungsbuch, Lernstufen | AP03.06a–c | AP01.03c, AP06 |
| Benchmark-Fälle und Ergebnisse | AP03.10 | AP01.03c, AP03.06, AP06 |

## Abgleich mit den zwölf Projektzielen

| Ziel aus der Zieldatei | Paket und Nachweis |
| --- | --- |
| Parallele Agenten für 3D, Unreal, Code, Videoschnitt und Social Media | AP02-T07 prüft die Ressourcenfreigabe. AP03-T01 prüft die Delegation. AP04–AP06 liefern Fachnachweise. |
| Open WebUI als Zentrale für Code, Integration, Sounds, Bilder, Videos und Werkzeuge per Prompt | AP01-T01, AP02-T03, AP03-T01, AP04-T01, AP05-T01 und AP05-T03. AP06-T01 verbindet die Ergebnisse vom Chat bis zur geprüften Datei. |
| Aktien analysieren und kleine Kauf-/Verkaufsorders | AP06-T03 für Analyse und Simulation. AP06-T09 für die getrennte, spätere Freigabe echter Kleinorders. |
| Neue Videos für YouTube, TikTok, Instagram und Facebook | AP06-T07 prüft Plattformprofile, Vorschau, Freigabe und dokumentierten Veröffentlichungsstatus. |
| PC-Last begrenzen, damit schwere Video-, Szenen- und Audioaufträge sich nicht überlasten | AP01.02 liefert die Messwerte. AP02-T07 prüft die Sperre und das sichere Nachrücken. |
| Natürliche Sprachsteuerung | AP03-T04 prüft einen zusammenhängenden Dialog mit Rückfragen und unterbrechbarer Ausgabe. |
| Lernen, Verbesserungen vorschlagen und Updates kontrolliert übernehmen | AP03.06 hält bestätigte Korrekturen fest, lässt Claude Code und Codex lokale Ergebnisse bewerten und tauscht dauerhaft schwache Agenten nach einem Vergleichstest aus (AP03-T08). AP06-T05 und AP06-T10 prüfen Update, Rückweg und Wiederverwendung des Gelernten. |
| Sicherheitslücken erkennen und in eigenen Projekten korrigieren | AP03-T07 prüft einen defensiven, automatisch vorbereiteten Fix mit Regressionstest. AP06.05 verantwortet die Produktivfreigabe. |
| Markt analysieren und mögliche Einnahmequellen vorschlagen | AP06-T11 prüft eine belegte Marktanalyse und priorisierte Geschäftsideen. |
| Für komplexe Berichte selbst eine visuelle Ansicht erstellen | AP06-T08 prüft eine automatisch erzeugte, auftragsbezogene Ansicht mit Datenbezug. |
| Website erstellen und Entwicklungsstand in GitHub festhalten | AP03-T06 prüft Website, Vorschau, Tests und nachvollziehbaren GitHub-Stand. |
| DaVinci Resolve, Blender, Unreal, Krita, Audacity und ComfyUI per Prompt bedienen und ComfyUI-Nodes bearbeiten | AP04-T03, AP04-T04, AP04-T06, AP05-T04, AP05-T06 und AP05-T07 prüfen die Werkzeuge und einen versionierten Node-Umbau. |

## Ausgangslage

Die KI-Zentrale liegt unter `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten`. Windows 11 Home ist aktiviert. Die RTX 4090 hat rund 24 GiB VRAM, verfügbar sind rund 31 GiB RAM. VS Code, Visual Studio Community, Git, Python 3.12, Node.js und uv sind vorhanden. Open WebUI 0.13.5, Ollama 0.31.1 und FreeLLMAPI sind eingerichtet. Baustein 11 hat den vorhandenen `START_KI_ZENTRALE_SAFE.bat` um den bedarfsgesteuerten Container ergänzt und einen STOP-Starter samt Wächter eingeführt. Ein Kaltstart mit Open WebUI nach rund 44 Sekunden ist dokumentiert. Die feste Wartezeit von 45 Sekunden im Hauptstarter ersetzt weiterhin keine HTTP-Bereitschaftsprüfung.

| Dienst | Lokaler Port | Rolle |
| --- | --- | --- |
| Open WebUI | 8080 | Einziger regulärer Einstieg |
| Ollama | 11434 | Lokale Modelle und Fallback |
| FreeLLMAPI | 3001 | Vorhandenes Gateway für freigegebene Cloud-Modelle |
| Musik-API | 8770 | Werkzeugprofil Musik, Statuspilot in AP02 |
| Local Executor | 8791 | Feste Aktionen, Pfadkorrektur in AP02 |
| Open Terminal „Lokaler PC“ | 8001 | Vorhandener lokaler Docker-Anschluss aus Baustein 11, Ordnerfreigaben und Chat-Abnahme in AP02 |
| Unreal-MCP | 8000 | Editor-Anbindung für APORIA, optional in AP04 |
| ComfyUI | 8188 | Medienprofil in AP05 |

Der Port ist eine Konfigurationsangabe. Einen laufenden Dienst belegt seine jeweilige Statusabfrage.

## Aufgaben

1. **AP01.01 · Inventar wiederholbar machen.** Hardware, Programme und Pfade, Dienste und Schnittstellen, Modelle und Provider sowie Projekt- und Wissensbestand erfassen. Belege enthalten Datum und Prüfmethode. Installations- und Laufzeitordner, Protokollaufbewahrung, verfügbare Ressourcen und Providerliste dokumentieren. Geänderte Werte beim Folgelauf begründen. OmniRoute bleibt eine offene Bestandsfrage. Routingbasis ist die vorhandene Pipe.
2. **AP01.02 · Bestehenden Starter erweitern.** Open WebUI und Ollama bilden die unabhängig testbare Basis. FreeLLMAPI gehört zum Gratis-Cloud-Profil. Den Musikstatus-Adapter nach AP02.04 und weitere Dienste über ihre Profile aufnehmen. Wissensschleife, Container-Start und Wächter aus Baustein 11 wiederverwenden. HTTP-Bereitschaft vor Browseröffnung prüfen und vorhandene Instanzen erkennen. CPU-, GPU-, RAM- und VRAM-Auslastung, freien Speicher und Dienstzustand an AP02 weitergeben. WSL und Container bei der RAM-/CPU-Budgetierung berücksichtigen. Beim Stoppen belegen, dass ausschließlich zugehörige Dienste beendet werden und fremde Docker-Arbeitslasten sowie separat gestartete Dienste weiterlaufen. **Leistung nur bei Nutzung** (Nutzerentscheidung 06.12.2026): Der Ein-Klick-Starter startet alle Dienste mit. Wird der Browser mit Open WebUI geschlossen (nach einstellbarem Leerlauf, Standard 180 s) oder das Serverfenster beendet, enden alle vom Starter geöffneten Dienste samt Container, Docker Desktop und WSL. Erkannt werden die eigenen Dienste an der Befehlszeile ihrer Startdatei, nie am Fenstertitel: Unter Windows Terminal schloss das Beenden per Fenstertitel alle Terminalfenster des Nutzers (Befund und Korrektur Baustein 11). Folge: Automationen in Open WebUI laufen nur, solange Open WebUI läuft.
3. **AP01.03 · „Automatisch“ im Chat einrichten.** Bestehenden Modellkatalog und die Pipe aus Baustein 10 übernehmen. Geeignete lokale und freigegebene Gratis-Modelle nach Fähigkeiten, Kontext- und Ausgabelimit sortieren. Die Pipe verwendet die vorhandenen Themensignale und die Datenklassifizierung aus AP02, sobald sie bereitsteht. Fehlende oder unklare Einstufung führt zur lokalen Auswahl. Unklarer Preis sperrt den Kandidaten. Ergänzungen vom 06.12.2026:
   - **Alle Modelle einbinden.** Der Katalog führt jedes installierte und freigegebene Modell. Am 06.12. fehlten die installierten `qwen3:32b` und `qwen2.5-coder:14b` sowie die Agenten Claude Code und Codex aus AP03.01. Ein Abgleich mit Ollama und FreeLLMAPI meldet neue Modelle. Er übernimmt sie nicht ungeprüft.
   - **Absicht aus dem Kontext.** Die Modellwahl stützt sich auf das Auftragsverständnis aus AP03.09 (Gesprächsverlauf, Projektstand), nicht auf Stichwörter.
   - **Schwierigkeit und Fähigkeiten.** Die Stufen leicht/mittel/schwer werden durch D0–D4 ersetzt: D0 deterministisches Werkzeug ohne Sprachmodell, D1 einfache Fragen, Übersetzung, Klassifizierung, D2 normale Fachfragen und Zusammenfassungen, D3 anspruchsvolle Fachaufgaben, Programmierung, Fehlerdiagnose, D4 Architektur, umfangreiche Implementierung, mehrstufige Planung. Die Stufe ersetzt nicht die Fähigkeitsprüfung: Eine kleine Bildaufgabe braucht trotzdem ein multimodales Modell. Die Stufe ist im Chat sichtbar und lässt sich mit `@leicht` bzw. `@schwer` überstimmen. Details in AP01.03a–c.
   - **Datenregel (Nutzerentscheidung 06.12.2026).** Alle freigegebenen Modelle dürfen Projektinhalte erhalten, also lokale Modelle, kostenlose Cloud-Modelle, Claude Code und Codex. Gesperrt sind **persönliche Daten** und Geheimnisse (Schlüssel, Passwörter, Konten, Kontaktdaten, private Dateien). Diese Grenze setzt die Datenklassifizierung aus AP02.01 durch. Damit wird der bisherige Projektschutz der Pipe (M05 „Projektbezug → nur lokal“) durch eine Sperre für persönliche Daten ersetzt. Der Nutzer wurde darauf hingewiesen, dass Gratis-Anbieter Eingaben weiterverwenden können.
   - **Werkzeuge unter „Automatisch“.** Heute ruft die Pipe die Modelle an Open WebUI vorbei auf, deshalb fehlen ihr die Werkzeuge. Zuerst einen Weg prüfen, auf dem das gewählte Modell die Werkzeuge und Bestätigungen aus AP02.03 behält. Gibt es keinen, nennt die Pipe das passende Modell zur direkten Auswahl.
   - **Gewähltes Modell immer sichtbar.** Jede Antwort unter „Automatisch“ beginnt mit Rolle, tatsächlichem Modell und Grund, etwa „↪ coder → qwen2.5-coder:14b (schwer, Klassifikator 1,2 s)“. Bisher erschien das konkrete Modell nur bei Cloud-Modellen, bei lokalen nur die Rolle. Ein Rückfall auf ein anderes Modell wird ebenfalls angezeigt.
   - **Leistungsdaten nutzen.** Die Bewertungen aus AP03.06 fließen in die Reihenfolge der Kandidaten ein. Ein ausgelesenes Modell wird hier ersetzt.
4. **AP01.04 · Kontingentwechsel und Status liefern.** Bei 429 Wartezeiten berücksichtigen und vorübergehende Sperren pro Modell über Neustart erhalten. Gleiche Fehlerfälle über die bestehende Auswahl behandeln. Providerfehler wie 403, 410 und 503 getrennt melden, Gemini-Kontextfehler und Groq-Limits reproduzieren. Modellwechsel, lokales Ausweichen oder Wartezustand im Chat sichtbar machen. Den kombinierten Betriebsbildschirm erstellt AP06.

## Unterarbeitspakete (Implementierungsplanung 06.12.2026)

Planstand, nicht gebaut. Fehlercodes setzen die vorhandenen M01–M09 der Pipe fort.

#### AP01.03a · Bootstrap-Router

| Feld | Inhalt |
| --- | --- |
| Ziel | Sofort nutzbare, verbesserte Modellwahl, bevor Register und Messwerte existieren. |
| Abgrenzung | Kein neues Register, keine Bewertungsformel. Nur Erweiterung der vorhandenen Pipe. |
| Ist-Stand | Pipe `auto` v2.0 (B9/B10, getestet): Steuerwörter, Stichwortregeln (`regel_wahl`), Klassifikator qwen3:14b auf der letzten Nachricht, Cloud-Ketten, Sperren nur im Speicher. Im Katalog fehlen `qwen3:32b`, `qwen2.5-coder:14b`. |
| Wiederverwendung | `auto_modell_pipe.py`, `modellkatalog.json`, `auto_einrichten.py`, Einheitstests aus B9/B10. |
| Abhängigkeiten | Datenregel erst nach AP02.01b scharf schalten. Sonst keine. |
| Dateien | `KI_Daten\Agenten\auto_modell_pipe.py`, `modellkatalog.json` (Sicherungen `.vorAP0103a.bak`). |
| Schnittstellen und Daten | Klassifikator liefert JSON `{art, d, projekt}` (Profil v0) statt nur Kurzname. Gleiche Form wie das spätere Auftragsprofil (AP03.09a), damit der Austausch ohne Pipe-Umbau möglich ist. |
| Schritte | 1. Fehlende lokale Modelle in den Katalog. 2. Klassifikator um D-Stufe und die letzten 3 Nutzernachrichten erweitern. 3. Zuordnung D-Stufe → Kandidatenliste je Aufgabenart. 4. Projektschutz M05 hinter Schalter `datenregel_v2` (aus, bis AP02.01b abgenommen). |
| Fehlerfälle | M02 Klassifikator unklar → Rückfall `projekt`. M12 Profil-JSON ungültig → Rückfall auf Kurzname-Logik. |
| Sicherheit | Automationen-Sperre aus B9 bleibt. Kein Cloud-Versand persönlicher Daten (Schalter). |
| Tests | Einheitstests B9/B10 unverändert grün. 30 Fragen aus AP01-T06 (Smoke). M12 per gefälschter Klassifikatorantwort. |
| Abnahme | AP01-T06 mindestens 80 % richtige Stufe. Keine Regression in B10-Tests. |
| Definition of Done | Eingespielt, Tests protokolliert, Abschnitt im AP01-Abschlussbericht. |
| Rollback | Sicherungen zurückspielen, `auto_einrichten.py --kein-standard`. |
| Übergabe | Profil v0 an AP03.09a, Entscheidungsdaten an AP01.03e. |
#### AP01.03b · Modell- und Anbieterregister

| Feld | Inhalt |
| --- | --- |
| Ziel | Ein Register für alle vorhandenen und zugelassenen Modelle und Agentendienste mit gemessenen statt behaupteten Werten. |
| Abgrenzung | Ersetzt `modellkatalog.json` schrittweise (Migration), kein zweites Register. Agentenrollen stehen im Agentenregister (AP03.01b). |
| Ist-Stand | Katalog mit 15 Einträgen (Rollen, Ketten, `kostenlos`-Liste). Ollama: llama3.2:3b, qwen3:14b, qwen3:32b, qwen2.5-coder:14b, bge-m3. FreeLLMAPI mit NVIDIA, OpenRouter `:free`, Gemini, Groq (B10). Antigravity 1.5.25 lesend geprüft, OpenCode gefunden, Claude Code und Codex noch nicht im Chat. STT/TTS-Engine und Medienmodelle (ComfyUI: Wan 2.1/2.2, LTX 2.3, Hunyuan 3D; Musik-API) noch nicht inventarisiert. |
| Wiederverwendung | Katalogfelder `kette`, `kostenlos`, `grenzen`, `sperre_sekunden`. Inventar aus AP01.01. |
| Abhängigkeiten | AP01.01 (Inventar). AP03.10 liefert Messwerte, bis dahin Felder leer. |
| Dateien | neu `KI_Daten\NEXUS\vertraege\modell.schema.json`, Tabelle `modelle` in `nexus.db`, Abgleichskript `KI_Daten\NEXUS\register_abgleich.py`. |
| Schnittstellen und Daten | Je Eintrag: id, name, version, anbieter, typ (llm, coding_agent, embedding, multimodal, stt, tts, media_gen), umgebung (ollama, freellmapi, container, windows), verfuegbar, eingaben, ausgaben, kontext, max_ausgabe, werkzeuge, json_ausgabe, faehigkeiten[], erfolg/fehler je Aufgabenklasse mit n, latenz, token_verbrauch, kontingent_ref, kosten (0 €/Abo/kostenpflichtig), ram/vram, datenfreigabe, status (kandidat, geprueft, produktiv, gesperrt, ausgelesen), letzte_pruefung, benchmark_version. Fehlende Werte bleiben leer und gelten als unbekannt. |
| Schritte | 1. Schema. 2. Migration aus dem Katalog. 3. Abgleich mit Ollama `/api/tags` und FreeLLMAPI meldet neue Modelle als `kandidat`. 4. Pipe liest Register mit Rückfall auf Katalog. |
| Fehlerfälle | M10 kein Kandidat nach harten Filtern. M11 Modell mit Status `kandidat` angefragt → abgelehnt und gemeldet. |
| Sicherheit | Keine Schlüssel im Register. Kostenpflichtige Einträge sperren den Versand (wie M08). |
| Tests | Migration vollständig (15/15). Neues Testmodell erscheint nur als Kandidat. Leistungsfelder ohne Messung bleiben leer. |
| Abnahme | Register deckt jedes installierte bzw. freigegebene Modell ab oder begründet den Ausschluss. |
| Definition of Done | Pipe läuft auf dem Register, Katalog nur noch Rückfall. |
| Rollback | Schalter zurück auf Katalog. |
| Übergabe | Kandidatenliste an AP01.03c, Statusänderungen an AP06.04. |
#### AP01.03c · Mehrstufiger Router auf Messwerten

| Feld | Inhalt |
| --- | --- |
| Ziel | Nachvollziehbare Wahl des ressourcenschonendsten Kandidaten, der die nötige Qualität nachweislich erreicht. |
| Abgrenzung | Nutzt Profil (AP03.09a) und Leistungsbuch (AP03.06c), baut beides nicht. |
| Ist-Stand | Nur Aufgabenart und feste Ketten. |
| Wiederverwendung | Ketten und Sperren der Pipe, Bootstrap-Logik aus AP01.03a als Rückfall. |
| Abhängigkeiten | AP01.03b, AP01.04a/b, AP03.09a, AP03.06c, AP03.10. |
| Dateien | `auto_modell_pipe.py` (Modul `router_v2`), Gewichte in `KI_Daten\NEXUS\router_gewichte.json`. |
| Schnittstellen und Daten | Eingabe Auftragsprofil, Register, Kontingentbuch, Ressourcenwerte (AP01.02). Ausgabe Entscheidung `{modell, rolle, grund, ausgeschlossen[], qualitaetsziel}` an AP01.03e. |
| Schritte | Zwölf Stufen: Absicht → D0-Prüfung (deterministisches Werkzeug genügt?) → Rolle → harte Filter H1–H8 → Datenschutz → Kontingent/Kosten → Ressourcen → Mindestqualität Q_min(D, Fehlerauswirkung) → Bewertung der verbleibenden Kandidaten → geringster Aufwand unter allen, die Q_min erreichen → Ergebnisprüfung → kontrollierte Eskalation (AP01.04b). Formel und Startwerte in der Planprüfung, Abschnitt 4. |
| Fehlerfälle | M10 kein zulässiger Kandidat → lokaler Rückfall mit Hinweis. M13 Eskalationsgrenze erreicht. |
| Sicherheit | Harte Filter (Fähigkeit, Datenschutz, Kosten, Status, Kontext, Werkzeug, Kontingent, Ressourcen) sind durch keinen Score aufhebbar. Ungeprüfte Modelle nie produktiv. |
| Tests | Simulationsfälle 1–25 als Einheitstests mit festgelegter Erwartung. Gefälschtes Leistungsbuch mit hohem Wert für ein Kandidatenmodell → nicht gewählt. |
| Abnahme | AP01-T09. Jede Entscheidung ist aus dem Protokoll reproduzierbar. |
| Definition of Done | Router v2 ersetzt Bootstrap bei vorhandenen Messwerten. Bei n < 10 je Klasse gilt der Bootstrap-Rang. |
| Rollback | Schalter `router_v2` aus. |
| Übergabe | Entscheidungsprotokoll an AP03.06 und AP06.04. |
#### AP01.03d · Werkzeuge und Bestätigungen unter „Automatisch“

| Feld | Inhalt |
| --- | --- |
| Ziel | Das gewählte Modell behält Werkzeuge und Bestätigungsdialoge von Open WebUI. |
| Abgrenzung | Keine eigene Werkzeugausführung in der Pipe. Bestätigungslogik gehört AP02.03. |
| Ist-Stand | Pipe ruft Modelle per HTTP an Open WebUI vorbei auf. Einträge mit `direkt` verweisen auf die Handauswahl. |
| Wiederverwendung | `ordnerfreigaben_tool.py` (Bestätigungsmuster), `toolIds` an Modelleinträgen (B11). |
| Abhängigkeiten | AP02.03 (Bestätigung überall), AP01.03a. |
| Dateien | `auto_modell_pipe.py` oder neuer Filter, Ergebnis des Prototyps in `KI_Daten\Agenten\AP0103d_Spike.md`. |
| Schnittstellen und Daten | Wege: (a) Pipe ruft die interne Chat-Funktion von Open WebUI mit Zielmodell und `tool_ids` auf, (b) Filter-Inlet setzt das Zielmodell vor der Ausführung, (c) Hinweis auf direkte Auswahl. Die Open-WebUI-Doku belegt, dass ein Inlet Werkzeuge anhängen und das Modell-Dict je Anfrage ändern kann. Ein Modellwechsel per Filter ist nicht dokumentiert und wird im Prototyp geprüft. |
| Schritte | 1. Prototyp a, dann b. 2. Erster funktionierender Weg mit Bestätigungstest. 3. Sonst c beibehalten. **Planänderung 06.12.2026 (Spike):** a und b scheiden nach Quelltextprüfung aus. Gewählt ist Weg (d): ein natives Router-Modell von Open WebUI 0.13.5 („Automatisch · Werkzeuge“, nur lokale Ziele, `toolIds` am Router). Es löst das Ziel vor Werkzeugen, Parametern und Wissen auf. „Automatisch“ verweist bei Werkzeugaufträgen mit M14 dorthin (Weg c). |
| Fehlerfälle | M14 Werkzeugweg nicht verfügbar → klarer Hinweis auf das passende Modell. |
| Sicherheit | Bestätigung darf auf keinem Weg verloren gehen. Test mit Ablehnung ist Pflicht. |
| Tests | AP01-T07, AP02-T08 über „Automatisch“. |
| Abnahme | Werkzeugaufruf mit Bestätigung unter „Automatisch“ oder dokumentierter Weg c. |
| Definition of Done | Spike-Bericht, gewählter Weg eingespielt. |
| Rollback | Weg c (heutiger Stand): `auto_werkzeuge_einrichten.py --aus`. |
| Übergabe | Werkzeugfähigkeit je Modell an AP01.03b. Offene Architekturfrage für AP01.03b: ganzes „Automatisch“ als Router-Modell mit eigenem lokalem Decisions-Dienst (Zeitgrenze 5 s). |
#### AP01.03e · Transparenz und Entscheidungsprotokoll

| Feld | Inhalt |
| --- | --- |
| Ziel | Jeder Auftrag zeigt erkannte Aufgabe, Agent, konkretes Modell, Grund, wichtige Ausschlüsse, Modellwechsel, Qualitätsstufe und ob geprüft wurde. |
| Abgrenzung | Anzeige und Protokoll. Die Betriebsansicht baut AP06.04. |
| Ist-Stand | Erste Zeile „↪ `rolle`“. Konkretes Modell nur bei Cloud-Modellen. |
| Wiederverwendung | `_status`-Ereignisse und die Kopfzeile der Pipe. |
| Abhängigkeiten | AP01.03a. |
| Dateien | `auto_modell_pipe.py`, Tabelle `entscheidungen` in `nexus.db`. |
| Schnittstellen und Daten | Kopfzeile kurz: „↪ Code · D3 → Coding · qwen2.5-coder:14b (Grund)“. Details (Ausschlüsse, Wechsel, Prüfung, Q-Stufe) einklappbar, sofern Open WebUI das darstellt (prüfen), sonst als Statuszeilen. Protokoll: auftrag_id, zeit, profil, kandidaten, ausgeschlossen mit Grund, wahl, wechsel, pruefung, q_stufe. |
| Schritte | 1. Kopfzeile für alle Modelle. 2. Protokolltabelle. 3. Details. |
| Fehlerfälle | M15 Protokoll nicht schreibbar → Antwort läuft, Warnung im Log. |
| Sicherheit | Protokoll enthält keine Nachrichteninhalte, nur Profil und IDs. |
| Tests | Lokale, Cloud- und Rückfallantwort zeigen jeweils das tatsächliche Modell. |
| Abnahme | Nutzer sieht in der Oberfläche bei jeder Antwort das konkrete Modell (Sichtprüfung durch den Nutzer). |
| Definition of Done | Eingespielt, Sichtprüfung bestätigt. |
| Rollback | Sicherung der Pipe. |
| Übergabe | Protokoll an AP03.06a und AP06.04. |
#### AP01.04a · Persistentes Kontingent- und Sperrbuch

| Feld | Inhalt |
| --- | --- |
| Ziel | Limits je Anbieter, Modell und gemeinsamem Kontingent über Neustarts hinweg einhalten und Verbrauch messen. |
| Abgrenzung | Keine Umgehung von Anbieterlimits. Zusätzliche API-Kosten bleiben 0 €. |
| Ist-Stand | `SPERREN` nur im Speicher (600 s, bei 410 24 h). ERR-001/002 offen. |
| Wiederverwendung | Sperrlogik `sperren()`/`gesperrt()` der Pipe, Fehlertexte aus B10. |
| Abhängigkeiten | AP01.03b (Register-Referenzen). |
| Dateien | Tabelle `kontingente` und `verbrauch` in `nexus.db`, Pipe. |
| Schnittstellen und Daten | Je Kontingent: anbieter, modelle[], art (anfragen/min, token/min, ausgabe, tag, abo), grenze, quelle (Anbieterangabe, Header, Schätzung), verbraucht, sperre_bis, grund, reserve_d3d4. Schätzungen sind als solche gekennzeichnet. Claude Code und Codex: Abo-Limits sind nicht abfragbar, daher Tagesbudget als Schätzung und Erkennung der Limitmeldung. |
| Schritte | 1. Tabelle und Migration der Sperren. 2. `Retry-After` bei 429 auswerten. 3. Verbrauch je Antwort erfassen (`usage`). 4. Reserve für D3/D4. 5. Kontrollierte Wiederfreigabe nach Ablauf mit einem Probeaufruf. |
| Fehlerfälle | K01 429 mit Wartezeit, K02 erschöpft (persistente Sperre), K03 Reserve geschützt, K04 Wert nur geschätzt, K05 Sperrbuch defekt → Speicherbetrieb plus Warnung. |
| Sicherheit | Kein Schlüssel im Buch. Kostenpflichtiges bleibt gesperrt. |
| Tests | AP01-T03 (simulierter 429 und Neustart). Gemeinsames Kontingent zweier Modelle. Reserve greift bei D1-Flut. |
| Abnahme | Sperre überlebt Neustart, Wartezeit sichtbar, Wiederfreigabe protokolliert. |
| Definition of Done | ERR-001/002 reproduziert und zugeordnet. |
| Rollback | Speicherbetrieb wie bisher. |
| Übergabe | Kontingentstatus an AP01.03c und AP06.04. |
#### AP01.04b · Fehlerklassen und begrenzte Eskalation

| Feld | Inhalt |
| --- | --- |
| Ziel | Nur bei nachgewiesenem Qualitätsproblem eskalieren, sonst passend reagieren. |
| Abgrenzung | Wiederholungsbudget speichert AP02.06, fachliche Korrekturentscheidung trifft AP03.02. |
| Ist-Stand | Jeder Fehler vor Antwortbeginn führt zum nächsten Kettenglied. |
| Wiederverwendung | Ausweichketten, Codes M03/M04/M09. |
| Abhängigkeiten | AP01.04a, später AP02.06. |
| Dateien | Pipe, Entscheidungsprotokoll. |
| Schnittstellen und Daten | Klassen und Reaktion: schlechte Antwort → höherer Kandidat; unvollständig → 1 Fortsetzung, dann höher; ungültige Werkzeugparameter → 1 Korrektur mit Schemafehler am selben Modell; fehlender Kontext → Wissen nachladen oder Rückfrage, kein Wechsel; fehlendes Fachwissen → Wissen/Skill nachladen; Providerfehler → gleichwertiger Kandidat; Kontingent → gleichwertiger Kandidat oder Warten; Ressourcenmangel → Warten. Grenzen: höchstens 3 Versuche und 2 Modellwechsel je Auftrag. Sicherheitskritische und D4-Aufgaben starten direkt beim ausreichend qualifizierten Kandidaten. |
| Schritte | 1. Klassifikation der Fehler. 2. Reaktionstabelle. 3. Budgets. 4. Abbruch mit letztem gültigem Stand. |
| Fehlerfälle | M13 Grenze erreicht → Bericht mit letztem Stand und Grund. |
| Sicherheit | Kein Wechsel in ein Modell ohne Datenfreigabe. |
| Tests | Fehlerinjektion je Klasse, Erwartung laut Tabelle. |
| Abnahme | Jede Klasse löst genau die geplante Reaktion aus, keine Endlosschleife. |
| Definition of Done | Tabelle umgesetzt und getestet. |
| Rollback | Bisherige Kettenlogik. |
| Übergabe | Fehlerklassen an AP03.06a (Ursachenbewertung). |

## Übergabe

AP02 bekommt den geprüften Basisstart, die Profilkonfiguration und die Statuswerte für Dienste und Ressourcen. AP03 bekommt die Modellentscheidung und ihr Format. AP06 übernimmt die vorhandenen Statusquellen in seine Betriebsansicht.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP01-T01 · Kaltstart und zweiter Start | Browser öffnet erst bei HTTP-Bereitschaft. Ein zweiter Start erzeugt keine Doppelprozesse. Portkonflikte benennen den Dienst. |
| AP01-T02 · Fehlender optionaler Dienst | Open WebUI bleibt für lokale Aufgaben nutzbar und das betroffene Werkzeug wird als unverfügbar angezeigt. |
| AP01-T03 · Simulierter 429 und Neustart | Sperrzeit ist nachvollziehbar. Der Chat wechselt zu einem freigegebenen Modell oder lokalem Fallback. |
| AP01-T04 · Preis und Daten | Ungeprüfte und kostenpflichtige Kandidaten erhalten keine Anfrage. Ein Projektprompt darf an freigegebene Modelle gehen. Ein Prompt mit persönlichen Testdaten erreicht kein Cloud-Modell (Filter AP02.01b). Ein ungeprüftes Modell wird trotz höherem theoretischem Wert nicht produktiv gewählt. |
| AP01-T05 · Stoppen | Ein eigener Leerlaufdienst lässt sich geordnet beenden. Bereits laufende Fremdprozesse laufen weiter. |
| AP01-T06 · Schwierigkeit und alle Modelle | 30 vorher eingestufte Testfragen, je 10 leicht, mittel und schwer, davon 10 mit Projektbezug. Mindestens 80 % erhalten die erwartete Stufe. Eine Frage mit eingefügten persönlichen Testdaten erreicht kein Cloud-Modell bzw. wird vorher bereinigt. Jedes Katalogmodell wird mindestens einmal gewählt oder sein Ausschluss begründet. |
| AP01-T07 · Werkzeug unter „Automatisch“ | „Zeig die Dateien im freigegebenen Ordner“ führt unter „Automatisch“ zum Werkzeugaufruf samt Bestätigungsregel aus AP02.03 oder zu einem klaren Hinweis auf das passende Modell. |
| AP01-T08 · Leerlauf und Fremddienste | Nach dem Schließen des Browsers sind nach Ablauf des Leerlaufs alle Ports des Starters zu und Docker sowie WSL beendet. Ein fremdes Ollama, ein fremdes Konsolenfenster und Windows Terminal laufen weiter. Ein wieder geöffneter Tab innerhalb des Leerlaufs verhindert das Beenden. |
| AP01-T09 · Router auf Messwerten und Eskalation | Die 25 Simulationsfälle aus der Planprüfung ergeben die festgelegte Entscheidung. Ein ungeprüftes Modell mit hohem Wert wird nicht gewählt. Jede Fehlerklasse aus AP01.04b löst die geplante Reaktion aus, höchstens 3 Versuche und 2 Wechsel. |

**Herkunft:** F00, F02 und F04 der bisherigen Pläne. Zugeordnet sind AC-001, AC-002, AC-005, AC-006, AC-044 und PILOT-08. Die [acht Originaldokumente](https://github.com/PfilioOkeanos/Nexus_01/tree/3a0cedbf6f9cb4e372d0378819766533eb39a4d3/Master_Plan_BAUen) bleiben über den Ausgangscommit `3a0cedb` abrufbar.
