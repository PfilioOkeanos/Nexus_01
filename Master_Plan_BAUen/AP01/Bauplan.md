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

Entscheidung des Nutzers vom 06.12.2026: Erst wird der Unterbau so weit wie möglich fertiggestellt, danach folgen die Fachpakete. Neue Funktionen werden in den zuständigen Bauplan AP01–AP06 eingetragen. Getrennte Parallelpläne gibt es nicht, damit nichts doppelt gebaut wird.

| Schritt | Inhalt | Zuständig |
| --- | --- | --- |
| 1 | Baustein 11 abschließen: Ein-Klick-Start mit anschließendem Schließen, STOP-Starter samt Fremddienst-Test, Abschlussbericht | AP01.02, AP02.01 |
| 2 | Start mit HTTP-Bereitschaft, Doppelstart, fehlender Dienst (AP01-T01/T02/T05) | AP01.02 |
| 3 | Freigabestufen mit Bestätigung für Werkzeuge an allen werkzeugfähigen Modellen | AP02.03 |
| 4 | Auftragsverständnis aus dem Kontext und knapper Antwortstil, darauf „Automatisch“ mit allen Modellen, Schwierigkeitsstufe, sichtbarem Modell und Werkzeugweg | AP03.09, AP01.03 |
| 5 | Claude Code und Codex im Container anbinden | AP03.01 |
| 6 | Bewertung, Lernen und Auslese der Agenten | AP03.06 |
| 7 | Auftragsvertrag, Warteschlange, danach die Fachadapter AP04/AP05 | AP02.05–AP02.06 |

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
   - **Schwierigkeit erkennen.** Der Klassifikator liefert neben der Aufgabenart eine Stufe leicht, mittel oder schwer. Leichte Aufgaben gehen an kleine oder schnelle Modelle, mittlere an die lokalen 14b-Modelle. Schwere Aufgaben ohne Projektbezug gehen an freigegebene Gratis-Cloud-Ketten, schwere Projektaufgaben an Claude Code oder Codex (Rückfall `qwen3:32b`). Die Stufe ist im Chat sichtbar und lässt sich mit `@leicht` bzw. `@schwer` überstimmen.
   - **Datenregel (Nutzerentscheidung 06.12.2026).** Alle freigegebenen Modelle dürfen Projektinhalte erhalten, also lokale Modelle, kostenlose Cloud-Modelle, Claude Code und Codex. Gesperrt sind **persönliche Daten** und Geheimnisse (Schlüssel, Passwörter, Konten, Kontaktdaten, private Dateien). Diese Grenze setzt die Datenklassifizierung aus AP02.01 durch. Damit wird der bisherige Projektschutz der Pipe (M05 „Projektbezug → nur lokal“) durch eine Sperre für persönliche Daten ersetzt. Der Nutzer wurde darauf hingewiesen, dass Gratis-Anbieter Eingaben weiterverwenden können.
   - **Werkzeuge unter „Automatisch“.** Heute ruft die Pipe die Modelle an Open WebUI vorbei auf, deshalb fehlen ihr die Werkzeuge. Zuerst einen Weg prüfen, auf dem das gewählte Modell die Werkzeuge und Bestätigungen aus AP02.03 behält. Gibt es keinen, nennt die Pipe das passende Modell zur direkten Auswahl.
   - **Gewähltes Modell immer sichtbar.** Jede Antwort unter „Automatisch“ beginnt mit Rolle, tatsächlichem Modell und Grund, etwa „↪ coder → qwen2.5-coder:14b (schwer, Klassifikator 1,2 s)“. Bisher erschien das konkrete Modell nur bei Cloud-Modellen, bei lokalen nur die Rolle. Ein Rückfall auf ein anderes Modell wird ebenfalls angezeigt.
   - **Leistungsdaten nutzen.** Die Bewertungen aus AP03.06 fließen in die Reihenfolge der Kandidaten ein. Ein ausgelesenes Modell wird hier ersetzt.
4. **AP01.04 · Kontingentwechsel und Status liefern.** Bei 429 Wartezeiten berücksichtigen und vorübergehende Sperren pro Modell über Neustart erhalten. Gleiche Fehlerfälle über die bestehende Auswahl behandeln. Providerfehler wie 403, 410 und 503 getrennt melden, Gemini-Kontextfehler und Groq-Limits reproduzieren. Modellwechsel, lokales Ausweichen oder Wartezustand im Chat sichtbar machen. Den kombinierten Betriebsbildschirm erstellt AP06.

## Übergabe

AP02 bekommt den geprüften Basisstart, die Profilkonfiguration und die Statuswerte für Dienste und Ressourcen. AP03 bekommt die Modellentscheidung und ihr Format. AP06 übernimmt die vorhandenen Statusquellen in seine Betriebsansicht.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP01-T01 · Kaltstart und zweiter Start | Browser öffnet erst bei HTTP-Bereitschaft. Ein zweiter Start erzeugt keine Doppelprozesse. Portkonflikte benennen den Dienst. |
| AP01-T02 · Fehlender optionaler Dienst | Open WebUI bleibt für lokale Aufgaben nutzbar und das betroffene Werkzeug wird als unverfügbar angezeigt. |
| AP01-T03 · Simulierter 429 und Neustart | Sperrzeit ist nachvollziehbar. Der Chat wechselt zu einem freigegebenen Modell oder lokalem Fallback. |
| AP01-T04 · Preis und Daten | Ungeprüfte und kostenpflichtige Kandidaten erhalten keine Anfrage. Ein Projektprompt bleibt lokal. |
| AP01-T05 · Stoppen | Ein eigener Leerlaufdienst lässt sich geordnet beenden. Bereits laufende Fremdprozesse laufen weiter. |
| AP01-T06 · Schwierigkeit und alle Modelle | 30 vorher eingestufte Testfragen, je 10 leicht, mittel und schwer, davon 10 mit Projektbezug. Mindestens 80 % erhalten die erwartete Stufe. Eine Frage mit eingefügten persönlichen Testdaten erreicht kein Cloud-Modell bzw. wird vorher bereinigt. Jedes Katalogmodell wird mindestens einmal gewählt oder sein Ausschluss begründet. |
| AP01-T07 · Werkzeug unter „Automatisch“ | „Zeig die Dateien im freigegebenen Ordner“ führt unter „Automatisch“ zum Werkzeugaufruf samt Bestätigungsregel aus AP02.03 oder zu einem klaren Hinweis auf das passende Modell. |
| AP01-T08 · Leerlauf und Fremddienste | Nach dem Schließen des Browsers sind nach Ablauf des Leerlaufs alle Ports des Starters zu und Docker sowie WSL beendet. Ein fremdes Ollama, ein fremdes Konsolenfenster und Windows Terminal laufen weiter. Ein wieder geöffneter Tab innerhalb des Leerlaufs verhindert das Beenden. |

**Herkunft:** F00, F02 und F04 der bisherigen Pläne. Zugeordnet sind AC-001, AC-002, AC-005, AC-006, AC-044 und PILOT-08. Die [acht Originaldokumente](https://github.com/PfilioOkeanos/Nexus_01/tree/3a0cedbf6f9cb4e372d0378819766533eb39a4d3/Master_Plan_BAUen) bleiben über den Ausgangscommit `3a0cedb` abrufbar.
