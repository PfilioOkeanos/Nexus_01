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

## Nachtrag F2 – SE10 bei der Neu-Vertonung (Floranoiden)
- **Befund:** „SE10 Neu-Vertonung fehlgeschlagen: URLError … WinError 10061“.
- **Ursache:** `songserie._musik_api_erzeugen` schickte den Auftrag direkt an `127.0.0.1:8770`, ohne die Musik-API zu starten. Die API beendet sich nach 9 Minuten Leerlauf. Chat-Werkzeug und Agentenkette starten sie selbst, die Neu-Vertonung nicht.
- **Behebung** in `Agenten/songserie.py` (Sicherung `.vorMusikStart.bak`): Neue Funktion `_musik_api_bereit()`. Sie nutzt denselben Startweg wie das Werkzeug (`musik_tool._api_starten`), es gibt keinen zweiten Startweg. Ein Startfehler meldet sich als „M1 …“ statt als Verbindungsfehler. Bei abweichender `SONGSERIE_MUSIK_API` (Tests) wird nichts gestartet.
- **Test** `NEXUS/tests/songserie_musikstart_test.py`: 6/6.
  - Start, Startfehler, fehlende Werkzeugdatei.
  - Vertonung bricht mit M1 ab.
  - Testmodus, echter Startweg vorhanden.
- **Regression:**

| Test | Ergebnis |
|---|---|
| songserie | 48/48 |
| songserie_s1b | 80/80 |
| songserie_s4 | 46/46 |
| songserie_s4c | 43/43 |
| nachtbetrieb | 14/14 |
| songserie_fenster | 8/8 |

- **Floranoiden:** Über „Song ändern“ mit der gespeicherten Änderung (Text unverändert) wieder eingereiht, Status `neu_vertonen`, Vorrang 1. Die Vertonung startet erst, wenn der Nutzer „Fortsetzen“ drückt.
- **Hinweis:** Bei Tag versucht die Serie einen Fehler nicht von selbst erneut, nur im Nachtbetrieb (bis zu 2 Versuche).
