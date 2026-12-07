# Übergabe an Codex: AP04.02 Blender (07.12.2026)

`KD` = `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten`

## Was der Nutzer will
- Blender 5.3 unter `E:\programme2\Blender\Blender5.3` nutzen. **Nicht** das auf C: (die Codex-Korrektur von 05:30 hatte C: eingetragen; ist zurückgestellt).
- Alle Modelle in Open WebUI steuern Blender, mit Sicherheitsvorkehrungen.
- **Ganz wichtig:** Der Nutzer arbeitet gleichzeitig im selben offenen Projekt und wird nicht gestört. Meist Cloud-Modelle, wenig Last, RAM zuerst.
- Schnell bauen und platzieren, kostenlose Modelle nach Thema laden, Städte, Massenbearbeitung, häufige Geometry Nodes, Shader, Assets anlegen und einsortieren, Export vorbereiten, Texturen backen, Atlas, ORM.
- Kurze deutsche Antworten; nichts „fertig“ nennen ohne Beweis.

## Stand: geschrieben und im Hintergrund getestet, NICHT eingespielt, NICHT live getestet
| Datei | Inhalt |
|---|---|
| `KD\BlenderStudio\bruecke.py` | Brücke in Blender (Port 8195). Neu: Warteschlange, wartet bei Bearbeitungsmodus/Ziehen/Rendern/Eingabe (bis 300 s); Auswahl bleibt unberührt; Vorschau per `draw_view3d` statt 45-s-Rendern; `verknuepfen`, `kopie`, `bibliothek`, `geo`, `material`; `zurueck` nimmt nur NEXUS-Änderungen zurück |
| `KD\BlenderStudio\werkstatt.py`, `knoten.json`, `kartenart.py` | Geometry Nodes und Shader aus JSON, nur erlaubte Knoten |
| `KD\BlenderStudio\arbeiter.py` | Schwere Arbeit im unsichtbaren zweiten Blender: Modelle, Asset, Export, Backen/Atlas, ORM |
| `KD\Agenten\blender_tool.py` 2.0.0 | Chat-Werkzeug, 15 Funktionen; Codex-Korrekturen 1.0.1 sind enthalten |
| `KD\Agenten\blender_installieren.py` | Funktionsliste angepasst |
| `%APPDATA%\Blender Foundation\Blender\5.3\scripts\startup\nexus_live.py` | lädt die Brücke, übernimmt neue Fassungen ohne Neustart |

Sicherungen: `*.vorMitarbeit.bak` (Codex-Fassung 1.0.1).
Tests: `ap0402b_werkstatt_test.py` 44/44, `ap0402_blender_test.py` 34/34 (Hintergrund, ohne Modelldateien).

## Vorfall, der sich nicht wiederholen darf
`--factory-startup` zusammen mit `read_factory_settings` räumte die ausgepackten Pakete der Nutzer-Erweiterungen in `5.3\extensions\.local` weg. Durch einen normalen Start im Hintergrund wiederhergestellt: `molecular_core` lädt, `userpref.blend` unverändert; die übrigen Erweiterungen sind nicht einzeln geprüft. Seitdem: jeder Hintergrund-Blender nur mit `BLENDER_USER_RESOURCES=KD\BlenderStudio\blender_profil`. `arbeiter.py` verweigert sonst den Start (H05). Tests ebenso starten:
```bash
BLENDER_USER_RESOURCES='E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\BlenderStudio\blender_profil' "/e/programme2/Blender/Blender5.3/blender.exe" -b --factory-startup --python NEXUS/tests/ap0402b_werkstatt_test.py 2>&1 | grep "^T "
```

## Nächste Schritte
1. Einspielen: `KD\Python\Python312\python.exe KD\Agenten\blender_installieren.py`.
2. Das offene Blender (zuletzt PID 16772, ungespeicherte Teststadt) läuft noch mit der alten Brücke. Das neue Werkzeug passt nicht dazu: Der **Nutzer** speichert und startet Blender einmal neu. Nicht selbst beenden.
3. Live messen: Blockierzeit von `stand`, `bild`, `stadt`, `verknuepfen`; Auswahl, Modus und Ansicht vorher/nachher; Warten im Bearbeitungsmodus und beim Ziehen; `zurueck` nach eigener Nutzerarbeit. Vorschaubild ansehen. Dafür geht eine eigene Instanz mit `NEXUS_BLENDER_PORT=8196`.
4. Noch nie gelaufen: `_hintergrund` im Werkzeug, `modelle_holen` über den neuen Weg, Vorschaubilder im Asset-Browser, `_textursaetze`, alle 7 neuen Chat-Funktionen, Import der FBX/LOD/UCX in Unreal.
5. Beweis im Chat mit einem Cloud-Modell und mit qwen3:14b (`NEXUS\tests\ap0501_auto_live.py`).
6. Wissenssammlung „Blender“ über `wissen_tool.recherche`.
7. Aufräumen, nur Testreste: `BlenderStudio\temp`, Testordner in `ausgabe`, leere Testordner in `Asset_Bibliothek` („Test NX“ in `blender_assets.cats.txt`), Test-Chats `45dc1b69-dcd7-4792-824c-007ad1ff0873`, `bf40c61e-5c05-4303-94ad-b4932071bc8c`.
8. Abschluss- und Fixbericht AP04 ergänzen.

## Schule für lokale Modelle (offen)
`KD\NEXUS\schule.py` hat mehr Denkraum (16k Kontext; leere Antwort → zweiter Versuch ohne Denken). Prüflauf bei 7 von 13 Aufgaben abgebrochen, um die Grafikkarte freizugeben: 4 richtig (roemisch, dauer, rechnung, abhaengig), 3 falsch (rechner, version, csvzeile). Ausgangswert war 7/13, ein Vergleich ist damit noch nicht möglich. „Gelöste Beispiele statt Regeln“ ist nicht gebaut.

## Regeln des Nutzers, die weiter gelten
Schlüssel nie in Chat oder Log; keine Passwörter eingeben; vor jeder Änderung `.bak`; keine fremden Prozesse beenden; Originale und die offene .blend nie überschreiben; höchstens 2 lokale Modelle, 32b nie automatisch; Ollama nicht aktualisieren; `Ziele.md` nie committen; „Abgenommen“ vergibt nur der Nutzer.
