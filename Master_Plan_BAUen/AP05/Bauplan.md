# NEXUS AP05 – Bild, Video und Schnitt

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP02 für Executor und Artefaktstatus. AP04 für Aufträge mit Audio- oder 3D-Zulieferung.

**Ergebnis:** Ein Bild und ein kurzer Clip werden in ComfyUI erzeugt, geprüft und bei Bedarf mit FFmpeg geschnitten. Die fertigen Dateien sind in Open WebUI zuordenbar.

## Ausgangslage

Die ComfyUI-Installation und Gewichte für Wan 2.1, Wan 2.2, LTX 2.3 und Hunyuan 3D wurden auf dem PC gefunden. Die Bridge enthält nur einen `CLIPTextEncode`-Platzhalter. Executor-Pfade auf A: werden in AP02 korrigiert. FFmpeg 9.1 und DaVinci Resolve 21.2.0.6 sind vorhanden. Resolve-Edition und externe Skriptsteuerung sind noch offen.

## Aufgaben

1. **AP05.01 · Vollständige ComfyUI-Workflows erstellen.** Einen gültigen Bild-Workflow im API-Format exportieren und den reparierten Executor aus AP02.04 nutzen. ComfyUI über das AP01-Medienprofil starten. Version, Modell, Nodes, Seed, Größe, Lizenz und VRAM-Bedarf dokumentieren. Zuerst ein kleines APORIA-Referenzbild prüfen. Optionale 3D-Generierung liefert eine Datei an die Modellprüfung aus AP04.
2. **AP05.02 · ComfyUI-Aufträge und Ausgaben abbilden.** Den geprüften Dry-Run aus AP02.04 zur Vorprüfung verwenden. Der fachliche Adapter meldet beim echten Submit die ComfyUI-ID an AP02.05. Bei Abfragen und Wiederanlauf liefert der Adapter den tatsächlichen ComfyUI-Status. Auftragszustand, Wiederholungen und externe IDs verwaltet der gemeinsame Auftragskern. Erst eine vollständige, zugeordnete und technisch geprüfte Datei gilt als Ergebnis.
3. **AP05.03 · Videogenerierung in Stufen abnehmen.** Zuerst einen kurzen Standardclip mit kleinem Ressourcenbudget erzeugen. Danach optional den Alpha-Pilot mit sieben Sekunden bei 24 FPS und 168 Frames prüfen, sofern der Workflow dies unterstützt. Alphakanal, Framezahl und Import ins Zielprogramm nachweisen. Unterstützte Ausgabeformate im Werkzeugprofil erfassen.
4. **AP05.04 · FFmpeg und optional Resolve zum Schnitt anbinden.** Feste Schnitte und Export in FFmpeg ausführen. Die WAV-Datei aus AP04 anhand ihrer Artefakt-ID übernehmen. Eingabe-ID, Schnittmarken, Format, Dauer, Bildrate, Streams und Dateipfad zurückmelden. Resolve-Edition und Skriptsteuerung belegen, bevor eine Timeline mit Testmedien automatisiert wird. Für weitere Fälle ist die manuelle Übergabe vorgesehen.
5. **AP05.05 · Medienübergabe und Ressourcenprofil vervollständigen.** Bild, Clip, Ton und Schnittfassung über die Artefakt-IDs aus AP02 verknüpfen. Medienprüfung und gemessenen VRAM-Bedarf an die vorhandene Warteschlange zurückmelden. Optionale Medienwerkzeuge wie Krita oder Canva nur bei belegtem Bedarf und geklärter Lizenz ergänzen. Grafische Automation erst bei überprüfbarem App-Zustand und stoppbarer Aktion einsetzen.

## Übergabe

AP06 erhält geprüfte Bilder und Videos mit Artefakt-ID, Prüfdaten und Nutzungsstatus. Für Entwürfe verwendet AP06 diese Dateien und die jeweiligen Adapter. AP05 verantwortet ihre Erzeugung und technische Medienprüfung.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP05-T01 · Referenzbild | Ein Bild aus einem vollständigen Workflow entsteht. Modell, Seed und Dateipfad sind zuordenbar. |
| AP05-T02 · ComfyUI-Wiederanlauf | Mit dem nachgewiesenen Dry-Run aus AP02 als Voraussetzung wird ein echter unterbrochener ComfyUI-Auftrag über seine externe ID wiedergefunden. |
| AP05-T03 · Videogenerierung und Alpha | Standardclip lässt sich abspielen. Beim optionalen Alpha-Pilot sind Framezahl, Transparenz und Import technisch nachgewiesen. |
| AP05-T04 · Schnitt und Export | Ein kurzer Schnitt liefert ein abspielbares MP4 mit passender Dauer und korrekten Streams. |
| AP05-T05 · Fehler, Grenze und Abbruch | Fehlender Workflow, VRAM-Engpass oder gestoppter Job werden sichtbar. Der Chat meldet keine fertige Datei ohne Prüfnachweis. |

**Herkunft:** ComfyUI, Medien und Resolve aus F09 sowie §§33, 36 und 37. Zugeordnet sind AC-023, PILOT-04 und PILOT-05. Die Nachweise für die gemeinsamen Integrationskriterien werden in AP06 zusammengeführt.
