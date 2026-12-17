# NEXUS – Architektur, Fehler und Performance

## Methode und Befundgrenzen

Basiscommit und SHA-256 der normalisierten Python-Quellen stehen im [JSON-Abdruck](NEXUS_SYSTEMABDRUCK_2026-12-08.json). Operative Pfade sind relativ zu den installierten Komponenten angegeben. SQLite wurde mit mode=ro geöffnet. Die Modellprofile enthalten Fingerabdrücke der Systemprompts, Modellzuordnung, Parameter, Tool-IDs und Anzahl zugewiesener Wissensquellen. Private Prompts, Chats und Dateiinhalte gehören nicht in die öffentliche Dokumentation. Aktivierungen belegen Konfiguration. Schnittstellen und Aufrufpfade aus Quellcode belegen Implementierung. Nur als solche ausgewiesene Funktionsprüfungen belegen Verhalten.

## Kontroll- und Datenflüsse

```mermaid
flowchart TD
 Browser --> WebUI[OpenWebUI]
 WebUI --> Filter[Themen-Router und Automatisch]
 Filter --> Lokal[Ollama]
 Filter --> Provider[FreeLLMAPI und externe Anbieter]
 WebUI --> Team[Team-Pipe]
 Team --> Worker[Arbeiter und Prüfer]
 Worker --> Bericht[Auswertung und Auftragsbuch]
 Timer[OpenWebUI-Zeitpläne] --> Hintergrund[Wächter oder Reflexion]
 Quellen[Projektdateien] --> Abgleich[SHA-256 und Standdatei]
 Abgleich --> Upload[OpenWebUI-Datei und Sammlungszuordnung]
 Upload --> Embedding[bge-m3]
 Embedding --> Chroma
 Chroma --> Kontext[Fundstellen im Modellkontext]
 WebUI --> Tools[Python-Tools und OpenAPI]
 Tools --> Rechte[NEXUS-Richtlinie und Freigaben]
 Tools --> Fach[Musik, Blender und Bild]
 WebUI --> Terminal[Open Terminal Machine]
```

Der Pfeil zur Richtlinie bezeichnet die vorhandenen Prüfpfade. Eine globale Durchsetzung auf allen alternativen HTTP-, Terminal- und Editorzugängen ist UNBEKANNT. Implementierungsbelege sind Agenten/auto_modell_pipe.py, aporia_team_pipe.py, wissen_tool.py, NEXUS/richtlinie.py sowie die Tool- und Funktionsregister von OpenWebUI. Personenbezogene Freigaben bleiben lokal.

**Start und Zustände.** Der Windows-Starter koordiniert Docker/WSL2, Terminal, Ollama, FreeLLMAPI und OpenWebUI. Der Prozesswächter beobachtet die Browseranbindung. Das Lebenszyklusprotokoll vom 8. Dezember zeigt um 11:30:55 den Verlust der Browserverbindung, um 11:33:56 den Leerlaufstopp und um 11:34:13 den Abschluss. Das erklärt den späteren Verbindungsfehler 10061. Auftragszustand und GPU-Reservierung liegen in NEXUS/auftraege.py und warteschlange.py. Der Auftragsschlüssel ist eindeutig. Der Quellcode sieht Abhängigkeiten, RAM-/VRAM-Profile, Sperren, Retrybudget und Wiederaufnahme vor. Im untersuchten nexus.db standen 0 Aufträge. Die Tabellen der Warteschlange waren dort nicht angelegt. Produktivnutzung dieser Wiederaufnahme bleibt NICHT GETESTET.

**Agenten und Berichte.** Die registrierten Rollen umfassen Dialog-, Team- und Hintergrundrollen. Die Modell-ID kann sich von der Rollen-ID unterscheiden. Der Themenfilter ist global, die vier Pipes sind registriert und aktiv. Das Team setzt einen Prüfprompt aus Auftrag und textlichem Arbeitsergebnis zusammen, parst das Urteil und veranlasst bei Bedarf eine begrenzte Nachbesserung (aporia_team_pipe.py, etwa Zeilen 153–180). Für diesen Übergang ist keine Pflicht zur unabhängigen Ausführung eines Artefakttests nachgewiesen. Ein gut formulierter Arbeitsbericht kann damit die Prüfung beeinflussen. Eine konkret falsche Bewertung einzelner privater Chats lässt sich daraus nicht ableiten.

Der Wächter läuft laut gespeicherter RRULE täglich um 08:00 und montags zusätzlich um 08:30. Reflexion läuft täglich um 07:30. Die Tabelle automation_run enthält 4, 1 und 4 Einträge mit Status success. Diese Markierung ist ein Ausführungsstatus. Für die fachliche Richtigkeit bedarf es anderer Kriterien. reflexion_pipe.py prüft Vorschläge anhand von Kennzahlen und Belegen, begrenzt Nachbesserungen und schreibt Bericht sowie Fortschrittsstand. lernbuch.py unterscheidet vorschlagen, freigeben, ablehnen und zuruecknehmen. Die Datenbank enthält einen Lerneintrag und zwei Schule-Läufe. Ob alternative Schreibpfade dieselbe Freigabe erzwingen, ist offen.

## Wissenslebenszyklus und Fehlerregister

**F01 · P1 · FEHLERHAFT, Ursache BESTÄTIGT.** In Wissen/_Werkzeuge/openwebui_wissen_einspielen.py führt main nach einer Ausnahme bei file/remove trotzdem die Entfernung aus dem lokalen Manifest durch und erhöht den Erfolgszähler. Reproduktion mit isoliertem Quellordner, genau einer synthetischen Datei-ID im Manifest und einem absichtlich fehlschlagenden Remove-Adapter. Ergebnis: „1 entfernt, 0 Fehler“, Exitcode 0, Manifest leer. Erwartet waren ein Fehlerstatus und eine für den nächsten Lauf verfügbare ID. Dadurch kann altes Wissen abrufbar bleiben. Die Reproduktion belegt die fehlerhafte Quittierung. Die Häufigkeit produktiv verbliebener Vektoren ist unbekannt. Bei Änderung entfernt der Abgleich die alte Version vor dem Hinzufügen der neuen. Auch dieser Übergang benötigt eine prüfbare Wiederaufnahme.

**F02 · P1 · TEILWEISE BESTÄTIGT.** Am 7. Dezember stand ein rund 681 MB großes binäres 3D-Asset nach über 20 Minuten auf processing. Parallel liefen authentifizierte Chat-/Taskabfragen mehrfach in 7–9-Sekunden-Timeouts. Gesundheitschecks antworteten, Ollama meldete keine geladenen Modelle. Die zeitliche Überlappung und der große extrahierte Datenbankinhalt sind belegt. Ein alleiniger Kausalnachweis fehlt. Eine Wiederholung dieser Belastung auf der produktiven Instanz wäre unverhältnismäßig. Aktuell ist rag.file.max_size leer. Folgeschäden wären blockierte interaktive Anfragen und hoher Datenbank-/Speicherbedarf. Einen kontrollierten Grenzwerttest mit kleinen synthetischen Binärdaten separat planen.

**F03 · P1 · FEHLERHAFT auf Ebene einzelner Nachrichten.** Unter 608 gespeicherten Nachrichten hatten 15 ein belegtes Fehlerfeld. Darunter drei Meldungen „Rate limit“, zwei mit „unavailable“ und eine mit HTTP 400. Neun Meldungen enthalten keines dieser drei Muster, darunter drei aus der Auto-Pipe. Betroffen sind unter anderem externe Modellprofile und die Auto-Pipe. Ein Providerlimit erklärt die jeweilige Meldung. Die Fehler der Auto-Pipe können andere Ursachen haben. Keine pauschale Behauptung über defekte Systemprompts oder veraltete Modell-IDs. Abnahme durch einen lokalen Erfolgstest, absichtlich nicht verfügbaren Testprovider, erwartete Fehlerklasse und genau einen nachvollziehbaren Fallback.

**F04 · P1 · FEHLERHAFT, Registerabweichung BESTÄTIGT.** Der Vergleich der aktiven Rollen-IDs und der Assistentenprofile mit Basismodell ergibt 14 gemeinsame IDs. Nur in OpenWebUI steht musik-studio. Nur im Rollenregister steht lehrer, laut Test AP03.01b ausdrücklich eine externe Rolle. Das Einrichtungsskript weist musik-studio zwei Werkzeuge zu. Der vorhandene Registertest E2 verlangt für jeden eingerichteten Assistenten eine Rolle. Damit ist die Sollbedingung für musik-studio verletzt. Ob eine konkrete Benutzeraktion dadurch zusätzliche Rechte erhält, ist offen. Abnahmevorschlag: für jedes berechtigte Profil die effektive Rolle und die Entscheidung für Lesen, Schreiben und Freigabe prüfen.

**F05 · P1 · FEHLERHAFT, Abschlussverhalten reproduziert.** Eine unabhängige Gegenprobe verwendete die in OpenWebUI gespeicherte Team-Pipe und den echten Abschlusscode der Warteschlange. Die Agentenantworten waren synthetisch, die SQLite-Datenbank lag im Arbeitsspeicher. Ein laufender Auftrag erhielt das Prüfurteil MAENGEL und keine Ergebnisreferenz. Die Oberfläche zeigte den Vorbehalt an. Warteschlange und Auftrag wechselten auf erledigt, der Checkpoint lautete erledigt und die Referenz blieb leer. Belege: Agenten/aporia_team_pipe.py, Aufruf von _nexus_ende nach _speichern, und NEXUS/warteschlange.py, fertig. Das Urteil bleibt im Warteschlangengrund erhalten. Ein Bericht, der allein den Abschlussstatus zählt, kann daher fachlich offene Arbeit als erledigt darstellen. Wie häufig das produktiv geschieht, ist unbekannt. Für die spätere Abnahme die drei Fälle bestanden mit Artefakt, Mängel und fehlendes Artefakt separat prüfen.

**Aufnahme.** Das Abgleichskript kennt drei konfigurierte Quellordner, prüft direkte Dateien über SHA-256 und führt eine Standdatei je Sammlung. Umbenennen erscheint als Entfernen plus Anlegen. Änderungen in Unterordnern werden von diesem iterdir-Pfad nicht rekursiv erfasst. Der Browserupload durchläuft einen anderen Eingang. Die Selbstprüfung sucht nach dem Sammlungsnamen und akzeptiert irgendeinen Treffer. Bei leerem Bestand liefert sie ebenfalls Erfolg. Bei fehlendem Treffer kann main_mit_selbsttest einen kompletten Neuaufbau anstoßen. Dieser Pfad wurde im Audit nicht ausgeführt. Die Schleife wartet nach jedem Lauf 1.800 Sekunden. Eingespielte Modelltexte und Quelldateien können deshalb zeitweise unterschiedlichen Stand haben.

**Index.** 14 Wissenssammlungen, 350 Dateidatensätze, 121 Sammlungszuordnungen. Chunk-Größe 1.500, Überlappung 200, Batch 8, Ollama/bge-m3. Beim isolierten Test erzeugte das Modell 1.024 Dimensionen. Abweichende Mengen von Dateien und Zuordnungen sind kein Beweis für verwaiste Uploads. Retrieval-Ranking, Quellenpriorisierung und Widerspruchsauflösung benötigen getrennte Qualitätsproben.

**Ende-zu-Ende-Grenze.** Der API-Test auf der produktiven Adresse scheiterte bereits vor Anlegen der Testsammlung mit Windows 10061. Als kontrollierter Teiltest dienten Chroma 1.5.9 im Arbeitsspeicher, lokales bge-m3, ein zufälliger Prüfwert, eine beständige Dokument-ID und zwei Revisionen. Erstwert und Neuwert waren jeweils abrufbar, die neue Fundstelle enthielt den alten Wert nicht. Nach delete blieben null Dokumente. Die Fundstelle wurde tatsächlich an qwen3:14b übergeben. Mit dem gespeicherten Prompt „allgemein“ enthielt die Antwort den Prüfwert. Das produktive Basismodell dieser Rolle ist llama3.2:3b. Mit dem Prüferprompt und seinem konfigurierten qwen3:14b fehlte der Prüfwert. Ein fachlicher Prüfer ist kein allgemeiner Frage-Antwort-Assistent. Dieser Einzelfall belegt weder eine Halluzination noch einen kaputten Index. Der vollständige Weg über produktiven Sync, OpenWebUI-Filter, Modellrouter und Benutzerrechte bleibt offen.

## Performance und Modellverwaltung

AMD Ryzen 9 7950X3D, 16 Kerne/32 Threads, rund 31,1 GiB vom System gemeldeter RAM, RTX 4090 mit 24.564 MiB, Treiber 621.47. Betriebssystem, Volume-Kapazitäten und ausgewählte Prozesszähler im Snapshot. Die GPU-Reihe erfasst das gesamte Gerät im ungefähren Sekundentakt. Windows-Prozesswerte, VRAM, WSL und Docker messen verschiedene Ebenen. Eine frühere aktive Open-Terminal-Messung am selben Tag ergab rund 293 MiB bei einer Containergrenze von 4 GiB und 4 CPUs.

| Szenario | Messung und Aussage |
|---|---|
| A · Windows ohne NEXUS-Inferenz | 18 GPU-Stichproben inklusive Start des isolierten Modellservers vor Modellaufruf. 986–1.329 MiB, Spitze 20 % GPU. Der Desktop erzeugt Grundlast. |
| B/C · Zentrale im Leerlauf / mit Browser | Historische Betriebsmessung mit OpenWebUI, Ollama und Terminal verfügbar. Kein zeitgleiches kontrolliertes Vergleichspaar. |
| D · Chat ohne Wissen | Lokaler Direktaufruf qwen3:14b, 4.096 Kontext, Temperatur 0, maximal 64 Ausgabetokens. 6,19 s einschließlich Modellladung. Sechs GPU-Proben, Spitze 10.598 MiB. |
| E · Chat mit Wissen | Bereits geladenes Modell mit synthetischer Fundstelle und gespeichertem Prompt, 0,36 s. Kürzer als das GPU-Abtastintervall. Kalt-/Warmunterschied verhindert einen kausalen Vergleich mit D. |
| F · Indexierung | Zwei Revisionen und lokale Embeddings. Zwei GPU-Proben, 10.940–11.618 MiB einschließlich des bereits geladenen Textmodells. |
| G · Agent | Prüferprompt und Retrievalkontext im lokalen Modell, 0,53 s. Eine Probe bei 11.634 MiB und 98 % GPU. Keine Messung einer vollständigen Team-Pipe. |
| H/I · Parallelteam und normaler Hintergrund | 9 historische Zeitplanläufe. Zuordnung von GPU-Zeit je Lauf und Vergleich paralleler Modellaufrufe NICHT GETESTET. |
| J · Kreativprogramm parallel | NICHT GETESTET. Eine repräsentative Szene und Zeitkorrelation von Inferenz und Renderer fehlen. |
| K · Freigabe | Nach keep_alive=0 meldete der Testserver zunächst ein verbleibendes Modell. Drei Proben bei 10.620 MiB. Nach Beendigung des eigenen Testservers war sein Offline-Runner noch vorhanden. Eine separate Konsolenablesung nach der gezielten Bereinigung ergab 1.005 MiB. Die gespeicherte Messreihe endet vorher bei 10.620 MiB. Kein Nachweis eines Lecks beim regulären produktiven Stopp. |
| L · Langzeit-Leerlauf | NICHT GETESTET. Der produktive Wächter hatte den Stack bereits planmäßig beendet. Für Speicherwachstum fehlen vergleichbare Vorher-/Nachher-Reihen über mehrere Betriebsstunden. |

Fünf Modellmanifeste und 45 Modellprofile sind unterschiedliche Größen. Bei früherer produktiver Messung waren qwen3:14b und bge-m3 gleichzeitig geladen. Die kurzen Einzelmessungen erlauben keine Schätzung von Tageskosten oder garantierten Einsparprozenten. Browser-Framezeiten, WebSocket-Verkehr pro Auftrag, prozessbezogene GPU-Messwerte unter WDDM und vollständige Korrelation von I/O mit einzelnen Agenten sind offen.

## Architektur, Redundanz und Sicherheit

| Überschneidung | Zuständigkeit und Vorschlag | Risiko einer Zusammenlegung |
|---|---|---|
| Modellrouter, Themenfilter, Auto-Pipe | Modellwahl auf Basis eines gemeinsamen Katalogs, Themenzuordnung als eigener Vertrag | Verlust des lokalen Fallbacks oder der Cloud-Datengrenze |
| Auftrag, OpenWebUI-Task, Scheduler | Fachauftrag als dauerhafte ID, Lauf-ID des Clients als Referenz | Falsche Deduplizierung von Wiederholungen |
| Wissensdatei, Manifest, OpenWebUI und Chroma | Versions-/Löschbestätigung über den gesamten Weg | Löschung einer noch aktiven Revision |
| Modellmanager von Ollama und Kreativdiensten | Gemeinsame Ressourcenmessung und Priorität für interaktive Arbeit | Abbruch aktiver GPU-Jobs |
| Native Dateizugriffe, Open Terminal, Editor | Gemeinsame Hostfreigaben, begrenzte Workspace-Mounts | Verlust der Trennung zwischen Host- und Containerrechten |
| Externe Suche, Fetch und Browser | Öffentlichen Abruf gemeinsam nutzen, lokale Projektquellen eigens behandeln | Ungewollte Übertragung von Projektwissen |

Vier belegte Kopplungspunkte: absolute Installationsorte in Python-Tools und Tests, feste lokale Ports, doppelte Modellreferenzen in Pipe-Valves und Modellprofilen sowie separater Zustand zwischen RAG-Manifest und Wissensdatenbank. Schema-Verträge für Modell, Rolle und Auftrag liegen unter NEXUS/vertraege. OpenAPI der Musikpipeline ist ein vorhandener Erweiterungspunkt. Für neue Modelle/Provider müssen Katalog, Basisprofil und Fallback gemeinsam validiert werden. Für spezialisierte Agenten sind Rollenregister, Promptversion, Werkzeugumfang und Kontextquellen relevant. Für weitere Oberflächen oder eine Desktop-App eignen sich die bestehenden HTTP-Verträge. Für autonome Aufträge braucht es prüfbare Artefakte, Checkpoints, Abbruch und Wiederaufnahme.

Blender und Musik besitzen eigene Fachadapter. Mehr Blender-/Unreal-Funktionen brauchen Versionstests der Hostprogramme und ressourcenbegrenzte Hintergrundjobs. DaVinci-Übergabe, Website/GitHub und automatisierte Medienproduktion benötigen artefaktbezogene Abnahme vor externen Änderungen. Für STT, TTS, deutsche Gedankenaufnahme und Audioaufnahme sind Latenz, Einwilligung und Speichergrenzen zu prüfen. Für größere Datenbestände sind inkrementelle Verarbeitung und bestätigte Löschungen wichtiger als weitere Suchanbieter. Neue MCP-Server haben aktuell P4.

Open Terminal verwendete im früheren Betriebszustand einen begrenzten, schreibbaren Projektmount, einen read-only eingebundenen Schlüssel und Loopback-Port 8001. Im gleichen Zustand war FreeLLMAPI auf einer IPv6-Wildcard sichtbar. Netzwerkreichweite und Firewallwirkung bleiben offen. Authentifizierung von OpenAPI ersetzt die NEXUS-Fachfreigabe nicht. Insbesondere direkte REST-Zugänge und externe Inhalte vor einer Freigabeänderung auf tatsächliche Rollenbindung testen. Ein praktisch bestätigter Freigabe-Bypass liegt nicht vor. Für Berichte über Sicherheit sind defensive Codeprüfung und erlaubte Negativtests Voraussetzung.

## Historische Pläne, Entscheidungen und Abnahmelücken

| Planfamilie | Nachgewiesener Fortschritt | Offene Abnahme |
|---|---|---|
| AP01 Bestand und Modellwahl | Inventar, fünf lokale Manifeste, Fallback- und Themenrouter im Code. Kontrollierter lokaler Modellaufruf | Produktive Doppelstart- und Fehlerpfade |
| AP02 Werkzeuge und Aufträge | Registrierte Tools, Freigaben und Auftragsschema. Warteschlangen-Code vorhanden | Konkurrenz, Restart, Deduplizierung und Durchsetzung je Zugang |
| AP03 Agenten, Wissen, Sprache | Rollen, Zeitpläne, Lernbuch und RAG-Teiltest. 14 Sammlungen gegenüber früher dokumentierten elf | E2E-Neuwissen im tatsächlichen Assistenten, Sprachunterbrechung |
| AP04 Musik, Blender, Unreal | Historischer Musik-Chat-Rendertest mit drei Bibliothekssamples, vier Takten und 0,9973 Kick-Korrelation. Damit ist der historische Vermerk „Chat-Nachweis offen“ für diesen Fall überholt | Unreal-Editor-Build, Import und umfassende Abnahme; Blender-Szenenzustand im aktuellen Lauf offen |
| AP05 Bild, Video, Schnitt | Bild-/Video-Tool registriert, Resolve-Übergabeskript im Register | Reproduzierbare Timeline, Ausgabe und unabhängige Prüfung |
| AP06 Auslieferung und Gesamtbetrieb | Prüfcode und Berichte vorhanden | Verkauf, Live-Publikation, Wiederherstellung und Systemabnahme |

## Stabilisierung und Prüfplan

1. **P1 Wissenskonsistenz.** Entfernen erst nach Bestätigung quittieren, bei Fehlern retryfähige IDs behalten. Messbasis: ein falsch positiver Erfolg bei einem absichtlich fehlschlagenden Entfernen. Geringer lokaler Änderungsumfang, erhöhte Anforderungen an Wiederaufnahme. Abnahme mit beiden Revisionen und Negativtreffer nach Löschung.
2. **P1 Agenten- und Providerfehler.** Prüfer erhalten eindeutige Artefakt-ID, Prüfkriterien und maschinelles Ergebnis. Berichte verlinken diese Nachweise. Providerfehler klassifizieren und Fallbackbudget nachweisen. Einfluss auf vorhandene Prompts und Auftragsbuch prüfen. Nutzen anhand falscher Erfolgsquoten messen, Ausgangsquote noch unbekannt.
3. **P2 Ressourcenfreigabe.** Zuerst einen regulären Stopp messen, dann einen kontrollierten Fehlerfall. Zwischen der letzten Geräteprobe und der separaten Ablesung nach Beenden des verbleibenden Testrunners lagen rund 9,4 GiB. Ein prozessgenauer VRAM-Zähler fehlt. Risiko bei ungezieltem Beenden ist der Verlust fremder Arbeit. Prozessbesitz und Auftragszuordnung sind Voraussetzung.
4. **P2 Hintergrundbetrieb und Index.** Drei aktivierte Zeitpläne und ein 30-Minuten-Abgleich sind belegt. Deterministische Statusprüfungen und Änderungsmarker vor Modellaufrufen verwenden. Reale Einsparung durch gezählte Überspringungen und gleiche Retrievalgüte prüfen. Vergleich unter Mehrbenutzerlast fehlt.
5. **P3 Verträge und Wartung.** Zunächst bestehende Schema-, SQLite-, Chroma- und OpenAPI-Funktionen wiederverwenden. Vor einer neuen Abhängigkeit Importpfad, Version, Lizenz und Sicherheitsupdates prüfen. Eine Migration oder neue Plattform hat hier keinen praktischen Nutzenbeleg.

## Fortsetzung am 8. Dezember und unabhängige Gegenprüfung

Die 59 einzeln überschriebenen oder nummerierten Planpositionen der sechs Baupläne sind im JSON mit Planzeile, Fundstellen im jeweiligen historischen Abschlussbericht und eigenem Abnahmestatus erfasst. Die Zeilen beziehen sich auf den Basiscommit. Ein Eintrag im Abschlussbericht ist ein Verweis und keine neue Funktionsprüfung. Für die Bedienung über OpenWebUI, die externen Programme und die Langzeitlast bleiben die in den Tabellen bezeichneten Abnahmen offen.

Der erneut ausgeführte Bestandstest NEXUS/tests/ap0205_0206_test.py bestand 32 von 32 Prüfungen. Er verwendet eine eigene temporäre SQLite-Datenbank und keinen Modelldienst. Abgedeckt sind Auftragsvalidierung, Deduplizierung, Abhängigkeiten, RAM-Reserve, Sperren, Not-Aus, begrenzte Wiederholungen und Wiederaufnahme mit simuliertem Prozess- und Artefaktzustand. Ein echter Betriebssystemneustart oder parallele produktive Worker wurden dabei nicht geprüft. Der Unterschied zu F05 liegt im Aufrufer: Die Warteschlange übernimmt die Erfolgsmeldung der Team-Pipe.

AP19 prüfte die ursprüngliche GPU-Messdatei gegen den Bericht und die Zahlen zusätzlich durch lesende Aggregationen in der operativen WebUI-Datenbank. 30 GPU-Proben verteilen sich auf A/D/F/G/K mit 18/6/2/1/3 Proben. Die Einzelzeiten stimmen mit dem Messartefakt überein. Die unabhängige Zählung bestätigte 45 Modellprofile, 15 mit Basis-ID, 7 Werkzeuge, 5 Funktionen, 3 aktivierte Automationen, 9 als erfolgreich gespeicherte Läufe, 14 Sammlungen und 121 Zuordnungen. F01 wurde im operativen Quelltext gegengeprüft, F05 zusätzlich im isolierten Adaptertest reproduziert.

Alle 82 Modulprüfsummen wurden unabhängig am operativen Quelltext bestätigt. Bei allen 12 aktiven WebUI-Implementierungen stimmten Datenbankfassung und Quelldatei überein. Alle 83 öffentlichen Tool-Methodennamen entsprachen den registrierten Spezifikationen. Die beiden HTTP-Module enthalten 18 bzw. 19 statisch deklarierte Routen. Diese Zählungen belegen die Oberfläche; ein tatsächlicher Aufruf jeder Route steht aus.

**Wiederholbare Kontrollen.** Im Snapshot zählt jede eindeutige Komponenten-ID ein Python-Modul. Die SHA-256-Werte im Feld sha256_dateibytes beziehen sich auf die tatsächlichen Dateibytes der Fortsetzungsprüfung. Ein Betriebssystemdienst, eine Rolle und ein Modellprofil haben jeweils ihre eigene Zählregel. In der produktiven SQLite-Datenbank ausschließlich lesend öffnen und die Tabellen model, tool, function, knowledge, file und knowledge_file mit COUNT(*) zählen. Für den Rollenvergleich die Profil-IDs mit gesetzter Basis-ID gegen die aktiven IDs der Tabelle rollen in nexus.db vergleichen. Für die Lastreihe nach Szenario gruppieren und Minimum und Maximum der dritten Spalte in MiB ermitteln. Eine neue Lastprüfung benötigt vergleichbare Modell-, Cache- und Browserzustände.

**Nächste Abnahme.** Zuerst F01 und F05 mit einem vollständigen Wissenstest und einem negativen Teamauftrag durch die laufende WebUI prüfen, dann F04 rollenbezogen abnehmen. Anschließend Chatfehler nach Provider und Aufrufpfad aufschlüsseln. Für die Leistungsabnahme fehlen vor allem Leerlauf mit und ohne Browser, parallele Agenten, reguläre Ressourcenfreigabe und ein mehrstündiger Verlauf. Der kontrollierte Teiltest erlaubt keine Aussage, dass der gesamte Stack bereits zuverlässig arbeitet.
