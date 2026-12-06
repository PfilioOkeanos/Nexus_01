# NEXUS AP05 – Bild, Video und Schnitt

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP02 für Executor und Artefaktstatus. AP04 für Aufträge mit Audio- oder 3D-Zulieferung.

**Ergebnis:** Ein Bild und ein kurzer Clip werden in ComfyUI erzeugt, geprüft und bei Bedarf mit FFmpeg geschnitten. Die fertigen Dateien sind in Open WebUI zuordenbar.

## Ausgangslage

Die ComfyUI-Installation und Gewichte für Wan 2.1, Wan 2.2, LTX 2.3 und Hunyuan 3D wurden auf dem PC gefunden. Die Bridge enthält nur einen `CLIPTextEncode`-Platzhalter. Executor-Pfade auf A: werden in AP02 korrigiert. FFmpeg 9.1 und DaVinci Resolve 21.2.0.6 sind vorhanden. Resolve-Edition und externe Skriptsteuerung sind noch offen.

## Aufgaben

1. **ComfyUI mit vollständigem Workflow anbinden.** Einen gültigen Bild-Workflow im API-Format exportieren. Version, Modell, Nodes, Seed, Größe, Lizenz und benötigten VRAM dokumentieren. Eine kleine Ausgabe zuerst validieren. Die App bei Bedarf starten und Bereitschaft auf 8188 prüfen. Für ein Bild die APORIA-Referenz als Projektprofil nutzen. Optionale 3D-Generierung liefert ein Ergebnis zur Validierung in AP04.
2. **Reale Aufträge vom Dry-Run unterscheiden.** Dry-Run prüft Eingaben, Workflow, Pfade und Format. Erst der reale Submit erzeugt eine ComfyUI-ID. Queue und Status über API oder Ereignisse verfolgen. Bei Verbindungsverlust bestehende ID abgleichen. Nur wenn die erwartete Datei vollständig vorhanden und dem Auftrag zugeordnet ist, darf NEXUS Erfolg melden. Fehler und Nutzerabbruch mit verwertbarem Status zurückgeben.
3. **Video in Stufen abnehmen.** Zuerst kurzen Standardclip mit kleinem Ressourcenbudget erzeugen. Danach optional den Alpha-Pilot mit sieben Sekunden bei 24 FPS und 168 Frames prüfen, sofern der Workflow dies unterstützt. Einen tatsächlichen Alphakanal nachweisen und Import ins Zielprogramm testen. Unterstützte Ausgabeformate und bekannte Einschränkungen im Werkzeugprofil dokumentieren.
4. **Schnittadapter bauen.** FFmpeg für feste Schnitte, Tonübergabe und Export nutzen. Abnahme per Medienanalyse und Wiedergabe. Eingabe-ID, Schnittmarken, Ausgabeformat, Dauer, Bildrate, Streams und Dateipfad zurückgeben. Resolve zuerst auf Edition und belegte Skriptsteuerung prüfen. Falls die passende Schnittstelle verfügbar ist, eine Timeline mit Testmedien und einen Export nachweisen. Ein manueller Übergabeweg bleibt für weitere Fälle verfügbar.
5. **Medienkette nachvollziehbar halten.** Bilder, Clips und Audio über AP02-Artefakt-IDs verknüpfen. GPU-intensive Jobs zunächst einzeln ausführen und Verbrauch messen. Optionale Werkzeuge wie Krita, Audacity oder Canva nur für belegte Arbeitsabläufe und mit geklärter Lizenz ergänzen. Direkte Schnittstellen haben Vorrang. Grafische Automation bleibt eine Option mit geprüftem Anwendungszustand, App-Fokus und stoppbarer Aktion.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP05-T01 · Referenzbild | Ein Bild aus einem vollständigen Workflow entsteht. Modell, Seed und Dateipfad sind zuordenbar. |
| AP05-T02 · Dry-Run und Wiederanlauf | Dry-Run erzeugt keinen Render. Ein unterbrochener echter Auftrag wird anhand seiner ID wiedergefunden. |
| AP05-T03 · Videogenerierung und Alpha | Standardclip lässt sich abspielen. Beim optionalen Alpha-Pilot sind Framezahl, Transparenz und Import technisch nachgewiesen. |
| AP05-T04 · Schnitt und Export | Ein kurzer Schnitt liefert ein abspielbares MP4 mit passender Dauer und korrekten Streams. |
| AP05-T05 · Fehler, Grenze und Abbruch | Fehlender Workflow, VRAM-Engpass oder gestoppter Job werden sichtbar. Der Chat meldet keine fertige Datei ohne Prüfnachweis. |

**Herkunft:** ComfyUI, Medien und Resolve aus F09 sowie §§33, 36 und 37. Zuordnung Teile AC-022, AC-023, AC-034 und AC-035 sowie PILOT-04 und PILOT-05.
