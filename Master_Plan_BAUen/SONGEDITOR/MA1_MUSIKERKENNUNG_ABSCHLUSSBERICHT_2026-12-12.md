# MA1 Musikerkennung, freier Song, Abbrechen – Abschlussbericht (12.12.2026)
Nachweisstufe: **Getestet** und in Open WebUI eingespielt. Abgenommen ist MA1 nicht, die Nutzerprobe im Chat steht aus.

## Umsetzung
| Datei | Änderung | Sicherung |
|---|---|---|
| `Agenten/auto_modell_pipe.py` | `musik_auftrag()` erkennt Songaufträge (Song, Lied, Hymne, Ballade, Soundtrack, Kinder- und Schlaflied, „vertone …“, auch „ich möchte einen Song …“), auch **ohne APORIA-Bezug**. Ziel ist die Musik-Agentenkette (Team, `netz={"art":"musik","formen":["song"],"serie":{"frei":True}}`), nie zuerst die Cloud. Ohne Agentennetz geht der Auftrag an das lokale Werkzeug Musik & Sound. Ausgenommen sind Fragen („wie/was/erkläre …“, Satz mit „?“), Hören und Abspielen, Soundeffekte, Applio und `@Steuerwort`. Beat, Instrumental und Loop ohne Song bleiben beim lokalen Werkzeug Musik & Sound. „Song/Auftrag/Serie abbrechen“ wird **direkt ohne Modell** ausgeführt | `.vorMA1.bak` |
| `Agenten/aporia_team_pipe.py` | Freier Modus `serie.frei`: Recherche entfällt (Buch: „übersprungen“). Der Songwriter bekommt `FREI_DATEN` (keine Dossierpflicht, keine APORIA-Begriffe erfinden), der Prüfer `FREI_PRUEFREGEL` (Mangel = Widerspruch zum Auftrag). Der APORIA-Weg ist unverändert, ohne Dossier bleibt er gesperrt | `.vorMA1.bak` |
| `Agenten/songserie.py` | `ABBRUCH_RE`, `abbruch_frage()`, `chat_abbrechen()` mit demselben Sofort-Abbruch wie das Fenster. Läuft nichts, kommt SF04 mit Hinweis auf die Stopp-Taste von Open WebUI. Außerdem: Nach erfolgreicher Neu-Vertonung wird eine alte Fehlermeldung gelöscht | Zustand vor MA1: `.vorMusikStart.bak` plus Fix „Musik-API-Start“ (eine eigene `.vorMA1`-Sicherung wurde versäumt) |
| `Agenten/nexus_steuerung_tool.py` | Aktion `abbrechen`. Ein Abbruch-Satz greift auch, wenn das Modell eine andere Aktion wählt | `.vorFensterOeffnen.bak` (eine eigene `.vorMA1`-Sicherung wurde versäumt) |
| `NEXUS/tests/songserie_s4_test.py` | T1e liest den Original-Floranoidentext jetzt auch aus `_ersetzt`. Grund: Die Floranoiden wurden um 12:47 mit dem Nutzertext neu vertont | `.vorMA1.bak` |

Eingespielt: Werkzeug NEXUS-Steuerung, Pipe Automatisch (Standardmodell unverändert), Pipe APORIA-Team.

## Fehlercodes
- SF04: Es läuft kein Serienprozess, mit Hinweis auf die Stopp-Taste.

MR01 und MR02 (Abbruch während eines Chat-Songs) wurden nicht gebaut. Ein Song im Chat lässt sich mit der Stopp-Taste von Open WebUI anhalten. Ein schon gestarteter ACE-Step-Lauf in der Musik-API läuft dabei zu Ende (Einschränkung).

## Tests
`NEXUS/tests/ma1_musikauftrag_test.py`: **19/19**.
- Erkennung: 13 Aufträge positiv, 15 Sätze negativ.
- Beat und Instrumental bleiben bei `audio`.
- Pipe-Weg: Ziel Team mit freiem Song, nicht Cloud.
- Freier Modus: kein Dossier, Songwriter- und Prüferregel, Urteil BESTANDEN.
- APORIA-Weg ohne Dossier bleibt gesperrt.
- Abbrechen: Sätze, SF04, ohne Modell, Werkzeug.

Regression:

| Test | Ergebnis |
|---|---|
| agentennetz | 47/47 |
| ap0103a | 26/26 |
| ap0103b | 11/11 |
| ap0103c | 5/5 |
| ap0104a | 23/23 |
| ap0104b | 11/11 |
| ap0201b | 11/11 |
| ap0309a | 11/11 |
| ap0309b | 4/4 |
| b1_diagnoseweg | 79/79 |
| chatfolge | 32/32 |
| universum_route | 0 Fehler |
| v0a_ram_schutz | 6/6 |
| songserie | 48/48 |
| songserie_s1b | 80/80 |
| songserie_s4 | 46/46 |
| songserie_s4c | 43/43 |
| ersatzmodelle | 19/19 |
| musikstart | 6/6 |
| nachtbetrieb | 14/14 |
| songserie_fenster | 8/8 |
| Training | 61/61 |

## Fixbericht
| Nr. | Fehler | Behebung |
|---|---|---|
| F1 | „Ich möchte einen Song …“ und „vertone dieses Gedicht“ wurden nicht erkannt | Wunschverben ergänzt, „vertonen“ gilt allein |
| F2 | „will“ hätte „Ich will ein Lied hören“ erfasst | Hören und Abspielen ausgeschlossen |
| F3 | Beat und Instrumental gingen an die Kette, die immer einen Liedtext schreibt. Das brach die Regression B03 und S17 | Beat, Instrumental und Loop bleiben beim lokalen Werkzeug |
| F4 | s4 T1e hing an echten Daten, die sich durch die Neu-Vertonung der Floranoiden änderten | Der Test sucht das Original auch in `_ersetzt` |
| F5 | Nach erfolgreicher Neu-Vertonung blieb die alte SE10-Meldung stehen | `fehler` wird bei Erfolg gelöscht, der Eintrag der Floranoiden ist bereinigt |

## Nebenbefund
Die Floranoiden wurden um 12:47 erfolgreich neu vertont. Damit ist der Fix „Neu-Vertonung startet die Musik-API“ live belegt.

## Nächster Baustein
MA2: Wissen aus VS Code (ganzer Ordner OPENWEBUI TRAINING) als Sammlung in Open WebUI.
