# Betrieb: Musik-API und Werkzeug nicht erreichbar – Fixbericht (12.12.2026)

## Befund des Nutzers
„Die Musik-API ist nicht erreichbar, die Generierung funktioniert nicht, es gibt anscheinend kein Werkzeug dafür.“

## Ursache (aus `KI_Daten/Logs/Lebenszyklus.log` und `Musik_Pipeline/99_Logs/musik_api_autostart.log`)
1. Die Musik-API beendet sich absichtlich nach 9 Minuten ohne Anfrage („Start bei Bedarf über das Werkzeug“). Das ist kein Fehler.
2. Um **11:08:22 wurde der Python-Prozess von Open WebUI beendet** („Open WebUI beendet → beende alles“). Der Wächter hat daraufhin wie vorgesehen Docker und WSL heruntergefahren. Ohne Open WebUI gibt es im Chat keine Werkzeuge, und die Musik-API kann nicht nachgestartet werden.
3. Ein Absturzprotokoll von Open WebUI gibt es nicht, die Ausgabe ging nur in sein Konsolenfenster. Vermutung, **nicht belegt**: Statt des alten Steuerdienstes `songserie_steuerung.py serve` wurde im Task-Manager versehentlich der Python-Prozess von Open WebUI beendet. Dafür spricht, dass der alte Steuerdienst (PID 23948, seit 09:23) danach weiterlief.
4. Ein Zusammenhang mit dem Einspielen um etwa 10:58 ist unwahrscheinlich: Open WebUI lief danach weiter, die Fenster-Probe des Nutzers gelang.

## Behebung
- KI-Zentrale über `Launcher/START_KI_ZENTRALE_SAFE.bat` neu gestartet. Open WebUI war nach 21 s bereit, Ollama läuft.
- Werkzeuge in Open WebUI vorhanden, darunter `musik_sound`. Funktionen aktiv.
- Echter Werkzeugweg geprüft: `musik_tool.musik_erzeugen` hat die Musik-API selbst gestartet und in 103 s ein 10-s-Stück erzeugt (`06_Ausgabe/Musik_Loops/20261212_122629_…wav`).

## Offen
- Den alten Steuerdienst gezielt beenden (PID 23948, Befehlszeile `songserie_steuerung.py serve` geprüft), damit niemand im Task-Manager raten muss. Wartet auf die Zustimmung des Nutzers.
- Vorschlag für später: Das Steuerfenster bekommt einen Knopf „Steuerprogramm neu starten“, damit der Task-Manager gar nicht nötig ist.
