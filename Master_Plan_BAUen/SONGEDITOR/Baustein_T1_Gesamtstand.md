# Plan T1 – Gesamtstand

Stand 12.12.2026 · Umsetzung und lokale Testnachweise für T1a, T1b, T1c, T1e, T1d, T1g und T1f

| Baustein | Stand |
|---|---|
| T1a | Songzeilen und optionale Aspektnoten, zwei identische Bewertungsablagen, belegte Herkunft für neue Songs |
| T1b | Zuordnung zu den zuständigen Agenten mit Freitext-Rückfall |
| T1c | Gold- und Fehlerbeispiele, lokale Ähnlichkeit und Wortstamm-Rückfall |
| T1e | Fester Messsatz, numerischer Vergleich, Rücknahme und Produktionsfreigabe nach Nutzerabnahme |
| T1d | Vorschläge ab drei ähnlichen Kritiken, bestätigte Regeln und dauerhafte Ablehnung |
| T1g | Training im Steuerfenster und Trainingsstand im installierten Open-WebUI-Werkzeug |
| T1f | Text- und Audiovergleiche mit gespeicherter A/B-Präferenz |
| T1h | Datenminimum offen. 0 von 100 Gold-Texten und 0 von 200 Nutzer-Präferenzpaaren |

## Nachweis und Live-Status

61 Bausteintests und 281 Regressionstests bestanden. Beim abschließenden Hashvergleich blieben 284 Dateien der Nutzer-Wissensbank außerhalb von _gelernt bitgleich. Der kleine bge-m3-Test lief auf dem vorhandenen lokalen Modell. Anschließend war Ollama ohne geladenes Modell.

Der Live-Startcheck des Messlaufs stoppte mit TR06. Die gemessene freie RAM-/Speicherzusage-Reserve lag bei 13,9 GiB, die konservative Grenze für das größte installierte Modell bei 24,8 GiB. Ein echter Messvergleich und die Nutzerabnahme stehen daher aus. Die reguläre Serie verwendet bis dahin ihren bisherigen Prompt.

Der laufende HUD-Dienst auf 127.0.0.1:8790 hat noch den älteren Python-Code geladen. Die Ausführungsprüfung blockierte das Beenden dieses Prozesses. Nach Neustart des HUD-Dienstes stehen die neuen Endpunkte des Steuerfensters bereit. Der Chatbefehl Trainingsstand ist bereits im installierten Open-WebUI-Werkzeug geprüft.

## Messbefehle

Im Ordner KI_Daten mit der vorhandenen Open-WebUI-Python-Umgebung ausführen.

```powershell
$python = 'OpenWebUI/app/.venv/Scripts/python.exe'
& $python -X utf8 NEXUS/training/messlauf.py pruefen
& $python -X utf8 NEXUS/training/messlauf.py basis
$laufId = Read-Host 'Lauf-ID des geprüften Ausgangsstands'
& $python -X utf8 NEXUS/training/messlauf.py abnehmen $laufId
& $python -X utf8 NEXUS/training/messlauf.py vergleich
```

Der Befehl abnehmen ist eine ausdrückliche Nutzeraktion. Vor einem Vergleich muss die Baseline vom Nutzer abgenommen sein.

## Restarbeiten in Reihenfolge

1. **HUD-Dienst neu starten.** Das Schließen des Songfensters allein lässt den Dienst weiterlaufen. Den Prozess identifizieren, der auf Port 8790 hört und songserie_steuerung.py serve ausführt. Bei ruhender Serie diesen Hintergrundprozess im Task-Manager beenden und APORIA Songserie über den bisherigen Starter öffnen. Danach müssen der Tab Training und die strukturierte Bewertung geladen werden.
2. **Eine echte Bewertung erfassen.** Im HUD einen vorhandenen Song öffnen, einen Aspekt und eine Liedzeile bewerten und speichern. Die gleiche Zeile muss im Songordner und in NEXUS/training/bewertungen.jsonl stehen. Trainingsstand in Open WebUI aufrufen und den Tagesmittelwert prüfen. Für eine vorhandene alte und neue Vertonung einmal die Audio-A/B-Ansicht und ihre gespeicherte Präferenz prüfen.
3. **Speicherreserve prüfen.** messlauf.py pruefen ausführen, wenn die Serie ruht. Erst bei startbereit den Ausgangsstand messen. Das größte lokale Modell benötigt nach der konservativen Rechnung 24,8 GiB freie RAM-/Speicherzusage-Reserve. Beim letzten Startcheck standen 13,9 GiB zur Verfügung.
4. **Ausgangsstand und Kandidat messen.** Zuerst basis ausführen und die Messwerte prüfen. Anschließend den Ausgangsstand ausdrücklich abnehmen. Sobald echte Beispiele vorliegen, vergleich ausführen und die Texte im A/B-Dialog beurteilen. Nur nach einem bestandenen Vergleich und eigener Abnahme dürfen dessen Trainingsbeispiele in reguläre Serienaufträge.
5. **Feintuning später erneut prüfen.** Der Bestand liegt bei 0/100 geeigneten Gold-Texten und 0/200 Nutzer-Präferenzpaaren. Nach Erreichen beider Mindestmengen folgt die gesonderte Entscheidung über QLoRA und nötige Downloads.
