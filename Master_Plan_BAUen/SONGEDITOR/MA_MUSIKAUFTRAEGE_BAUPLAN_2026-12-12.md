# MA Musikaufträge – Bauplan (12.12.2026)
Nachweisstufe: **Geplant**. Grundlage: Nutzerwunsch vom 12.12.2026 und Ist-Prüfung durch Claude.

## Nutzerwunsch (zusammengefasst)
1. Open WebUI erkennt Eingaben nicht richtig. Ein Musikauftrag soll **zuerst die Musik-Pipeline** ansteuern, nicht ein Cloud-Modell.
2. Aufträge in Open WebUI **abbrechen** können.
3. Die zu einem Auftrag erstellten **Dateien und Ordner löschen** können (z. B. in APORIA_Songs). Neue Aufträge legen ihre Ordner wieder an.
4. Die exe **APORIA Songserie** wird das allgemeine Programm für Musikaufträge: Aufträge **anlegen und löschen**, ebenso über Open WebUI.
5. **Musikstil und Klangbausteine gezielt auswählen** (im Programm).
6. Das **Wissen, das der Nutzer in VS Code einträgt**, steht in Open WebUI zur Verfügung.

## Ist-Stand (geprüft)
| Punkt | Befund | Fundstelle |
|---|---|---|
| 1 | Musik geht nur in die Agentenkette, wenn ein APORIA-Universumssignal vorliegt (`song_auftrag` = „song“ + `universum_signal`). Allgemeine Musikaufträge laufen in die normale Modellwahl, auch Cloud | `auto_modell_pipe.py` `song_auftrag`, `werkzeug_absicht` |
| 2 | Die Serie hat „Pause nach diesem Song“ und „Abbrechen“ (Fenster, Werkzeug `stoppen`). Einen laufenden Chat-Auftrag der Agentenkette (Team-Pipe) kann man nur über die Stopp-Taste von Open WebUI anhalten, aufräumen kann man nichts | `songserie.py`, `songserie_steuerung.py abbrechen` |
| 3/4 | **Ein** Auftrag je Serie (`serie.json`, `vorschlagen()`). Mehrere Aufträge gibt es nicht, ebenso kein Löschen | `songserie.py` |
| 5 | Das Fenster bietet Klangrezepte als Liste „Vorgaben für den nächsten Song“. Die 111 Klangbausteine kann man nicht wählen, sie kennt nur der Komponist | `songserie_hud.html`, `komponist_wissen.py` |
| 6 | Der Wissensabgleich kennt nur APORIA (G:\…\Save_and_load_system), HANDEL, KIZ und Skills. `VSCODE PLANUNG\OPENWEBUI TRAINING` (Komponisten-Wissensbank, Bauplan, Berichte) wird **nicht** übertragen | `Wissen/_Werkzeuge/openwebui_wissen_einspielen.py` THEMEN |

## Bausteine (Vorschlag, Reihenfolge nach Nutzen)
### MA1 Musikerkennung und Abbrechen im Chat
- Musikaufträge („Song“, „Lied“, „Musik“, „Track“, „Beat“, „vertone“, Stil- oder Genrenamen) gehen zuerst lokal an die Musik-Agentenkette, auch ohne APORIA-Bezug. Cloud wird nie automatisch gewählt.
- Ausnahmen bleiben: reine Fragen zur Musiktheorie, „erkläre …“.
- Chatbefehl „Auftrag abbrechen“ / „Song abbrechen“ setzt eine Abbruchmarke. Die Kette prüft sie vor jedem Schritt und hält an. Ein laufender ACE-Step-Lauf wird nicht hart beendet, sondern danach verworfen.
- Tests: Satzliste positiv und negativ (mindestens 40 Sätze), Abbruch vor, während und nach der Vertonung, die Cloud nie als Ziel.

### MA2 Wissen aus VS Code in Open WebUI
- Neues Thema `MUSIK` im Wissensabgleich: Sammlung „Musik-Pipeline“ aus `VSCODE PLANUNG\OPENWEBUI TRAINING` (Komponisten-Wissensbank, MusikPipeline_bauplan, Master_Plan_BAUen\SONGEDITOR). Nur .md/.txt, keine Sicherungen.
- Der automatische Abgleich läuft mit dem bestehenden Zeitplan. Die Modellwahl hängt die Sammlung bei Musikaufträgen an.
- Tests: neue, geänderte und gelöschte Datei kommen an; die Suche liefert einen Treffer; keine Schlüssel und keine .bak-Dateien in der Sammlung.

### MA3 Mehrere Musikaufträge: anlegen, wechseln, löschen
- Ein „Auftrag“ hat Name, Auftragstext, Liste (Spezies oder freie Titel) und **eigenen Ablageordner**. Es läuft immer nur einer, die anderen warten.
- Im Fenster und im Chat: neu anlegen, umbenennen, aktivieren, löschen.
- Löschen entfernt den Auftrag und auf Wunsch seine Song-Ordner. Ein neuer Auftrag legt seine Ordner neu an.
- Sicherheit:
  - Gelöscht wird nur unterhalb der Ablage (`06_Ausgabe\APORIA_Songs` bzw. Auftragsordner).
  - Jede Löschung braucht eine Bestätigung.
  - Kein Löschen, während der Auftrag läuft.
- Tests: anlegen und löschen, Pfad außerhalb der Ablage (verweigert), laufender Auftrag (verweigert), Ordner danach wieder anlegbar.

### MA4 Stil und Klangbausteine gezielt wählen
- Im Fenster für den nächsten Song oder für alle Songs:
  - Klangrezept wählen (164),
  - Klangbausteine je Abschnitt wählen (111, gruppiert, mit Suche),
  - optional Genre aus der Genre-Bibliothek.
- Die Auswahl gilt als feste Vorgabe. Der Komponist muss sie übernehmen, die Code-Prüfung kontrolliert das.
- Im Chat gibt es dasselbe als Befehl („nimm Rezept KR-012 und Riser vor dem Refrain“).
- Tests: Vorgabe wird übernommen, unbekannte ID ergibt einen Fehlercode, die Auswahl bleibt nach dem Neustart erhalten.

## Offene Entscheidungen (Nutzer)
1. Löschen: in den Windows-Papierkorb (wiederherstellbar) oder endgültig?
2. Aufträge: mehrere Aufträge, von denen einer läuft, wie in MA3?
3. Reihenfolge der Bausteine.
4. Umfang des Wissens aus VS Code (nur Musik-Ordner oder ganzer Ordner OPENWEBUI TRAINING).

## Fehlercodes (vorgesehen)
- MA1: MR01 Abbruch angefordert · MR02 Abbruch zu spät (Song fertig)
- MA2: WM01 Quelle fehlt · WM02 Datei abgelehnt (Schlüssel oder Sicherung)
- MA3: AU01 Auftrag unbekannt · AU02 läuft gerade · AU03 Pfad außerhalb der Ablage · AU04 nicht bestätigt
- MA4: KV01 Rezept unbekannt · KV02 Baustein unbekannt · KV03 Komponist hat die Vorgabe nicht übernommen

## Entscheidungen des Nutzers (12.12.2026)
1. Löschen: **Windows-Papierkorb** (wiederherstellbar).
2. Aufträge: **mehrere, einer läuft**.
3. Reihenfolge: **MA1 → MA2 → MA3 → MA4**.
4. Wissen: **ganzer Ordner OPENWEBUI TRAINING** (.md/.txt, ohne Sicherungen und Schlüssel).
