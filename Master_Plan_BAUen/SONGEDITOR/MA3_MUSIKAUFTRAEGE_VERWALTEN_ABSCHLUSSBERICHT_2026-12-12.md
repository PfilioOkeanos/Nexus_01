# MA3 Mehrere Musikaufträge – Abschlussbericht (12.12.2026)

**Nachweisstufe:** Getestet. Werkzeug, Pipes und Agenten sind in Open WebUI eingespielt.
**Nicht abgenommen:** Fenster und Chat hat der Nutzer noch nicht selbst geprüft.

## Nutzerwunsch (12.12.)
Aufträge sollen sich im Chat und im Fenster verwalten lassen:
- Anzeige mit Zustand: geplant, aktiv, abgebrochen.
- Anlegen, Bearbeiten und Löschen.
- Das alles in der Oberfläche von Open WebUI, beim Manager oder Planer.
- Gelöschte Ordner sollen bei neuen Aufträgen wieder entstehen.

## Umsetzung
| Datei | Änderung | Sicherung |
|---|---|---|
| `Agenten/musikauftraege.py` (neu) | Register `06_Ausgabe\_musikauftraege.json`; neue Aufträge liegen unter `06_Ausgabe\Musikauftraege\<Name>` mit eigener `serie.json`; der bestehende Ordner `APORIA_Songs` bleibt als Auftrag „APORIA Songserie“ erhalten. Funktionen: `liste` (mit Zustand), `anlegen` (frei: eigene Songtitel / aporia: ein Song je Spezies), `aktivieren`, `bearbeiten` (Text, Songs anhängen), `umbenennen` (mit Ordner), `loeschen` (Windows-Papierkorb über `Microsoft.VisualBasic.FileIO`, Pfad nur als Umgebungsvariable), `chat_befehl` | – |
| `Agenten/songserie.py` | `ablage_sync()`: Ablage = aktiver Auftrag. Ein Lauf bleibt fest in seinem Ordner (`_ABLAGE_FEST`). `SE05`: Ein freier Auftrag wird nie durch eine Spezies-Serie überschrieben. Ein freier Auftrag geht an die Kette im freien Modus (MA1) | `.vorMA3.bak` |
| `Agenten/songserie_steuerung.py` | `GET /api/auftraege`; Aktionen `auftrag_anlegen/aktivieren/bearbeiten/umbenennen/loeschen` (Löschen nur mit `bestaetigt: true`) | `.vorMA3.bak` |
| `Agenten/songserie_hud.html` | Neuer Reiter **Aufträge**: Liste mit Zustand, Knöpfe Aktivieren, Bearbeiten, Umbenennen, Löschen (mit Rückfrage), Formular „Neuer Auftrag“ | `.vorMA3.bak` |
| `Agenten/auto_modell_pipe.py` | Auftragsbefehle im Modus „Automatisch“ direkt ohne Modell | `.vorMA3.bak` |
| `Agenten/aporia_team_pipe.py` | Dasselbe für den **APORIA-Manager** (Team-Pipe) | `.vorMA2.bak` (Stand vor MA2 und MA3) |
| `Agenten/nexus_steuerung_tool.py` | Aktion `auftraege`; ein Auftragssatz greift bei jeder Aktion. Damit kann der **Planer** es über sein Werkzeug | `.vorMA3.bak` |
| `Assistenten/aporia-planer.md`, `aporia-manager.md` | Abschnitt mit den Befehlen; Hinweis, das Werkzeug wirklich aufzurufen | `.vorMA3.bak` |

### Chatbefehle
Gelten in Automatisch, beim Manager und beim Planer. Bis auf den Planer laufen alle ohne Modell.
- „Aufträge“ zeigt eine Tabelle: ▶ ausgewählt, Art, Zustand, Songs fertig.
- „Neuer Auftrag <Name>: <Text>“ und „Neuer APORIA-Auftrag <Name>“
- „Auftrag <Name> aktivieren“ und „wechsle zu Auftrag <Name>“
- „Auftrag <Name> bearbeiten: <Text>“ und „Auftrag <Name> Songs hinzufügen: A; B“
- „Auftrag <Name> umbenennen in <neu>“
- „Auftrag <Name> löschen“, danach **„Löschen bestätigen“** (gilt 10 Minuten)
- „Auftrag abbrechen“ (MA1)

Zustände:

| Zustand | Bedeutung |
|---|---|
| geplant | vorgeschlagen |
| aktiv | Prozess läuft |
| abgebrochen | gestoppt oder unterbrochener Lauf |
| wartet auf dich | wartet auf Entscheidung |
| fertig | alle Songs fertig |

## Sicherheit
- Gelöscht wird nur `06_Ausgabe\APORIA_Songs` oder ein Ordner direkt unter `06_Ausgabe\Musikauftraege`. Die Wurzel, `..` und fremde Ordner wie SFX ergeben **AU03**.
- Nichts ohne Bestätigung (**AU04**).
- Nichts, solange der Auftrag läuft (**AU02**): kein Wechsel, kein Bearbeiten, kein Umbenennen, kein Löschen.
- Gelöscht wird immer in den Papierkorb, also wiederherstellbar.

## Fehlercodes
| Code | Bedeutung |
|---|---|
| AU01 | Auftrag unbekannt |
| AU02 | Auftrag läuft gerade |
| AU03 | Pfad außerhalb der Ablage |
| AU04 | nicht bestätigt |
| AU05 | Name oder Eingabe ungültig bzw. doppelt |
| AU06 | Papierkorb fehlgeschlagen |
| SE05 | freier Auftrag würde überschrieben |

## Tests
`NEXUS/tests/ma3_auftraege_test.py`: **61/61**, in einer eigenen Temp-Wurzel.

| Bereich | Fälle |
|---|---|
| Bestand | APORIA_Songs wird zum Auftrag |
| Anlegen | doppelt, ungültig, CON, Pfadtrick `..\..\Windows`, falsche Art, 90 Zeichen |
| songserie | folgt dem aktiven Auftrag; SE05; freier Song an die Kette im freien Modus |
| Umbenennen | Name und Ordner |
| Lauf | AU02, tote PID |
| Löschen | ohne bzw. mit falscher Bestätigung, außerhalb der Ablage, Papierkorbfehler; alle löschen und danach neu anlegen |
| Papierkorb | **einmal echt** mit dem Ordner `MA3_Papierkorbprobe` (eine Textdatei, liegt jetzt im Papierkorb, darf weg) |
| Chat | 13 Fälle, darunter 10-Minuten-Ablauf der Bestätigung und Abgrenzung zu anderen Sätzen |
| Zustand und Bearbeiten | 8 Fälle |
| Automatisch, Werkzeug, Fenster | Funktionen und Reiter |

Zusätzlich lief eine Probe über die Team-Pipe (Manager): „Neuer Auftrag“ und „Aufträge“ antworten ohne Modell.

**Regression:** alle Tests aus MA1 plus `ma1` 19/19, `ma2` 20/20, `ap0205_0206` 32/32, `chat_arbeitsgedaechtnis` 24/24, `wissen_hinzufuegen` 14/14. Training 61/61 erst nach Fix F1.

## Fixbericht
| Nr. | Fehler | Behebung |
|---|---|---|
| F1 | Training t1g: Der Test ersetzt das Modulladen durch eine Attrappe; `ma.chat_frage` fehlte dort (AttributeError) | Das Werkzeug prüft `hasattr(ma, "chat_befehl")` |
| F2 | Die erste Fassung der Liste zeigte den rohen Status („vorgeschlagen“) | Nutzerwunsch: Zustände geplant, aktiv, abgebrochen, wartet, fertig |

## Einschränkungen und offene Punkte
- Das **Fensterprogramm** (PID 3476, gestartet 12:34) lädt neuen Code erst nach einem Neustart. Ob Claude es selbst gestartet hat, ist nicht belegt; es wurde nicht beendet. Bis zum Neustart fehlt im Fenster der Reiter „Aufträge“.
- Der **Planer** ist ein Modell mit Werkzeug. Er muss `songserie(aktion="auftraege")` aufrufen; früher schrieb qwen3 Werkzeugaufrufe manchmal nur als Text. Zuverlässig ohne Modell sind „Automatisch“ und „APORIA-Manager“.
- Mit „Serie starten“ startet der aktive Auftrag. Es läuft immer nur einer.
- Den Fenstertitel „APORIA Songserie“ der exe habe ich nicht umbenannt.

## Nächster Baustein
MA4: Klangrezept, Klangbausteine je Abschnitt und Genre gezielt wählen, im Fenster und im Chat.

## Nachtrag N1 (12.12.2026)
- Ich habe das Fensterprogramm mit Zustimmung des Nutzers neu gestartet (neue PID ab 13:33:45). Der Reiter „Aufträge“ war danach im Fenster zu sehen; im Browser geprüft.
- „zeige mir alle aktuellen aufträge an“ wurde nicht erkannt (Nutzerbefund). Die Erkennung lässt jetzt freie Sätze zu. „Aufträge“ führt seit UE1 zur Übersicht aller Agenten, „Musikaufträge“ zur Detailliste.
- Neu ist „lösche alle Song-Aufträge (und die Ordner dazu)“, in zwei Stufen mit „Löschen bestätigen“. Pfade außerhalb der Ablage bleiben bei AU03.
- Test **65/65**.
- Löschung von `APORIA_Songs` um 13:35 über die bestätigte Löschfunktion: Der Nutzer hat bestätigt, dass er es war. Der Ordner ist im Papierkorb wiederherstellbar.
