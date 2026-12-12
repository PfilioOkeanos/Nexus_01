# Abschlussbericht T1g – Training im Steuerfenster und Chat

Stand 12.12.2026 · Lokal umgesetzt und getestet

- Der Tab Training zeigt Tagesmittel je Agent und Aspekt, Regelvorschläge, A/B-Aufgaben sowie den letzten Messlauf. Der Nutzer kann einen Vorschlag bearbeiten, bestätigen oder ablehnen. Der Trainingsstart ist während einer aktiven Serie oder eines anderen Trainingslaufs gesperrt. Eine Messabnahme verlangt eine eigene Nutzerbestätigung.
- Der Nutzerbefehl Trainingsstand ist im installierten Open-WebUI-Werkzeug NEXUS-Steuerung eingerichtet. Er zeigt denselben Stand. Ein gleichlautender Assistententext löst den Befehl nicht aus. Die in T1f vorgesehenen A/B-Aufgaben sind schon in der Statusansicht berücksichtigt.
- Der Trainingsstart prüft die Speicherreserve vor der Ausführung. Beim Öffnen des Tabs wird lediglich der Regelvorschlag-Stand geprüft und noch kein Messlauf gestartet.

## Nachweise

- `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/tests/training_t1g_test.py` lief mit 7/7. Geprüft wurden leere und gefüllte Ansichten, Mittelwerte, der echte Nutzerbefehl, fremde Herkunft, doppelter Startversuch, Speicher-Stopp und Abnahmebestätigung.
- Regression 281/281. songserie 48/48, songserie_s1b 80/80, songserie_s4 46/46, agentennetz 47/47, komponist_wissen 21/21, nachtbetrieb 14/14, ap0205_team 6/6, genre_bibliothek 19/19.
- Der installierte Open-WebUI-Werkzeugcode wurde zurückgelesen und beantwortete den Trainingsstand im lokalen Funktionstest. Python- und JavaScript-Syntax waren gültig. HTTP-Aktionen wurden an einem isolierten lokalen Server geprüft. Die Wissensbank blieb laut Rezeptwissen-Test während der Regression bitgleich.

## Offen

Der laufende HUD-Dienst auf Port 8790 meldet für den neuen Endpunkt noch HTTP 404. Die Ausführungsprüfung hatte das Beenden dieses Prozesses blockiert. Im laufenden älteren Dienst bleibt die bisherige Gesamtnote als Rückfall verfügbar. Der neue Tab und die strukturierten Bewertungen brauchen einen Neustart des HUD-Dienstes.
