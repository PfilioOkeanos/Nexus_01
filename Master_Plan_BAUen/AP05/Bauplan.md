# NEXUS AP05 – Bild, Video und Schnitt

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP02 für Executor und Artefaktstatus. AP04 für Aufträge mit Audio- oder 3D-Zulieferung.

**Ergebnis:** Ein Bild und ein kurzer Clip werden in ComfyUI erzeugt, geprüft und bei Bedarf mit FFmpeg geschnitten. Die fertigen Dateien sind in Open WebUI zuordenbar.

## Ausgangslage

Die ComfyUI-Installation und Gewichte für Wan 2.1, Wan 2.2, LTX 2.3 und Hunyuan 3D wurden auf dem PC gefunden. Die Bridge enthält nur einen `CLIPTextEncode`-Platzhalter. Executor-Pfade auf A: werden in AP02 korrigiert. FFmpeg 9.1 und DaVinci Resolve 21.2.0.6 sind vorhanden. Resolve-Edition und externe Skriptsteuerung sind noch offen.

## Aufgaben

1. **AP05.01 · ComfyUI-Workflows per Prompt erstellen und verbessern.** Einen gültigen Bild-Workflow im API-Format als Ausgangspunkt verwenden und den reparierten Executor aus AP02.04 nutzen. Ein Agent soll in einer versionierten Workflow-Kopie erlaubte Nodes ergänzen, Ports anhand ihrer Typen verbinden und Parameter ändern können. Fehlende Pflichtverbindungen oder nicht freigegebene Nodes vor der Ausführung melden. Änderungen zuerst als Dry-Run und dann mit kleiner Auflösung testen. Zwei Fassungen mit festem Seed nach Ergebnisqualität, Laufzeit und VRAM vergleichen. ComfyUI über das AP01-Medienprofil starten. Version, Modell und Lizenz dokumentieren. Ein kleines APORIA-Referenzbild ist der erste Pilot. Optionale 3D-Generierung übergibt die Datei an AP04.
2. **AP05.02 · ComfyUI-Aufträge und Ausgaben abbilden.** Den geprüften Dry-Run aus AP02.04 zur Vorprüfung verwenden. Der fachliche Adapter meldet beim echten Submit die ComfyUI-ID an AP02.05. Bei Abfragen und Wiederanlauf liefert der Adapter den tatsächlichen ComfyUI-Status. Auftragszustand, Wiederholungen und externe IDs verwaltet der gemeinsame Auftragskern. Erst eine vollständige, zugeordnete und technisch geprüfte Datei gilt als Ergebnis.
3. **AP05.03 · Videogenerierung in Stufen abnehmen.** Zuerst einen kurzen Standardclip mit kleinem Ressourcenbudget erzeugen. Danach optional den Alpha-Pilot mit sieben Sekunden bei 24 FPS und 168 Frames prüfen, sofern der Workflow dies unterstützt. Alphakanal, Framezahl und Import ins Zielprogramm nachweisen. Unterstützte Ausgabeformate im Werkzeugprofil erfassen.
4. **AP05.04 · FFmpeg-Schnitt und Bedienung von DaVinci Resolve per Prompt abnehmen.** Feste Schnitte und Export in FFmpeg ausführen. Die WAV-Datei aus AP04 anhand ihrer Artefakt-ID übernehmen. Eingabe-ID, Schnittmarken, Format, Dauer, Bildrate, Streams und Dateipfad zurückmelden. In Resolve Edition und verfügbare Schnittstelle prüfen. Einen Prompt für Clipimport, einen einfachen Schnitt in einer Test-Timeline und Export umsetzen. Falls externe Skriptsteuerung fehlt, eine begrenzte Editoranbindung separat prüfen. Bis dahin steht ein getesteter FFmpeg- und manueller Übergabeweg zur Verfügung.
5. **AP05.05 · Medienübergabe und Ressourcenprofil vervollständigen.** Bild, Clip, Ton und Schnittfassung über die Artefakt-IDs aus AP02 verknüpfen. Medienprüfung und gemessenen VRAM-Bedarf an die vorhandene Warteschlange zurückmelden. Optionale weitere Medienwerkzeuge nur bei belegtem Bedarf und geklärter Lizenz ergänzen. Grafische Automation erst bei überprüfbarem App-Zustand und stoppbarer Aktion einsetzen.
6. **AP05.06 · Krita per Prompt für Bildbearbeitung anbinden.** In den geprüften Windows-Installationslisten und Startmenü-Einträgen wurde Krita nicht gefunden. Zuerst eine vorhandene portable Installation finden oder die Installation separat einplanen. Dann einen begrenzten Auftrag über die verfügbare Schnittstelle ausführen: Bild-Arbeitskopie öffnen, eine Ebene ändern und bearbeitbares Projekt sowie Vorschau exportieren. AP05.01 bis AP05.05 können unabhängig davon umgesetzt werden.

7. **AP05.07 · Fachliche Qualitätsprofile und Prüfschritte (Planung 06.12.2026).** Deterministische Prüfung zuerst, Testfälle in AP03.10.
   - **ComfyUI** (Rollen ComfyUI-/Bild-Agent): Gültigkeit des Workflow-Graphen, Node- und Modellkompatibilität, Porttypen, Parameter, Reproduzierbarkeit mit festem Seed, Ausgabequalität, VRAM-Verbrauch, Laufzeit. Prüfung vor Start über den Dry-Run aus AP02.04.
   - **Video** (Rolle Video-Agent): Format, Codec, Dauer, Auflösung, Bildrate, Synchronität, Transparenz, vorhandene Ergebnisdatei, Import ins Zielprogramm. Prüfung mit ffprobe.
   - GPU-Aufträge reservieren den exklusiven Platz aus AP02.06a.

## Übergabe

AP06 erhält geprüfte Bilder und Videos mit Artefakt-ID, Prüfdaten und Nutzungsstatus. Für Entwürfe verwendet AP06 diese Dateien und die jeweiligen Adapter. AP05 verantwortet ihre Erzeugung und technische Medienprüfung.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP05-T01 · Referenzbild | Ein Bild aus einem vollständigen Workflow entsteht. Modell, Seed und Dateipfad sind zuordenbar. |
| AP05-T02 · ComfyUI-Wiederanlauf | Mit dem nachgewiesenen Dry-Run aus AP02 als Voraussetzung wird ein echter unterbrochener ComfyUI-Auftrag über seine externe ID wiedergefunden. |
| AP05-T03 · Videogenerierung und Alpha | Standardclip lässt sich abspielen. Beim optionalen Alpha-Pilot sind Framezahl, Transparenz und Import technisch nachgewiesen. |
| AP05-T04 · Schnitt und Export | FFmpeg liefert ein abspielbares MP4 mit passender Dauer und korrekten Streams. Für die Resolve-Anbindung wird zusätzlich belegt, dass ein Prompt die Test-Timeline erstellt oder ändert und eine Datei exportiert. |
| AP05-T05 · Fehler, Grenze und Abbruch | Fehlender Workflow, VRAM-Engpass oder gestoppter Job werden sichtbar. Der Chat meldet keine fertige Datei ohne Prüfnachweis. |
| AP05-T06 · ComfyUI-Nodes und Verbesserung | Der Auftrag ergänzt einen freigegebenen Node, verbindet passende Ports und meldet eine ungültige Verbindung vor dem Start. Zwei versionierte Testläufe zeigen Bild, Seed, Laufzeit und Vergleichsergebnis. |
| AP05-T07 · Krita | Ein Prompt bearbeitet die Bild-Arbeitskopie. Das gespeicherte Projekt enthält die erwartete Ebene und der Vorschauexport zeigt die Änderung. |
| AP05-T08 · Qualitätsprofile | Ein ungültiger Workflow-Graph wird vor dem Start gemeldet. Zwei Läufe mit festem Seed sind reproduzierbar. Ein Video mit falscher Bildrate oder fehlendem Alphakanal wird von der Prüfung erkannt. |

**Herkunft:** ComfyUI, Medien und Resolve aus F09 sowie §§33, 36 und 37. Zugeordnet sind AC-023, PILOT-04 und PILOT-05. Die Nachweise für die gemeinsamen Integrationskriterien werden in AP06 zusammengeführt.
