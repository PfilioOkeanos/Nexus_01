# MA2 Wissen aus VS Code in Open WebUI – Abschlussbericht (12.12.2026)

**Nachweisstufe:** Getestet. Sammlung und Router sind in Open WebUI eingespielt; Ergebnis des Einlesens siehe unten.

## Umsetzung
| Datei | Änderung | Sicherung |
|---|---|---|
| `Wissen/_Werkzeuge/Themen_Wissen_kopieren.ps1` | Neuer Teil Musik-Pipeline: der **ganze** Ordner `E:\AI Programms\VSCODE PLANUNG\OPENWEBUI TRAINING`, rekursiv, nur .md und .txt, Ziel `Wissen\Musik_Pipeline`. Ausgeschlossen werden `.git`, `*.bak*`, Namen mit key/secret/token/passw/.env, leere Dateien, Dateien über 2 MB und **Inhalte, die wie ein Schlüssel aussehen** (WM02). Der Dateiname ist der relative Pfad mit `__`; ab 70 Zeichen nur die letzten zwei Teile plus eine 6-stellige MD5-Prüfsumme | `.vorMA2.bak` |
| `Wissen/_Werkzeuge/openwebui_wissen_einspielen.py` | Thema `MUSIK`: Sammlung „Musik-Pipeline“, Standdatei `wissen_stand_musik.json` | `.vorMA2.bak` |
| `Wissen/_Werkzeuge/wissen_abgleich_auto.bat` | Der automatische Abgleich beim Start spielt MUSIK mit ein. Damit landet alles, was du in VS Code einträgst, beim nächsten Start in Open WebUI | `.vorMA2.bak` |
| `Agenten/themen_router_filter.py` | Thema MUSIK mit Stichworten (Song, Lied, Komponist, Genre, BPM, Refrain, Klangbaustein …) und Steuerwort `thema: musik`; Valve `SAMMLUNG_MUSIK`; Songwriter und Komponist stehen in der Modellliste. Die Cloud-Sperre bleibt | `.vorMA2.bak` |
| `Agenten/router_installieren.py` | Trägt die Sammlungs-ID ein und ergänzt eine gespeicherte Modellliste | `.vorMA2.bak` |
| `Agenten/aporia_team_pipe.py` | Der **Komponist** bekommt immer das Musikwissen, der **Songwriter** nur bei freien Aufträgen. APORIA-Songs bleiben bei „nur Dossierdaten“, der Prüfer bekommt nie Musikwissen | `.vorMA2.bak` |

## Tests
`NEXUS/tests/ma2_musikwissen_test.py`: **20/20**.
- Kopierregeln laufen in einer Sandbox: rekursiv, .txt wird zu .md, ohne bak, key, .git, png und leere Dateien. WM02 erkennt Inhalte wie `sk-…` und `api_key = …`. Alte Kopien werden entfernt, Handdateien `00_*` bleiben, WM01 bei fehlender Quelle.
- Einspielskript und automatischer Abgleich.
- Router: Teamvorgabe, Musikfrage, Steuerwort, Cloud-Sperre, nicht gelistetes Modell, fehlende ID.
- Agentenkette: Komponist, Songwriter (APORIA und frei), Prüfer.

Die echte Kopie umfasste 393 Dateien und 0 Ausnahmen. Die Kopie wurde gegen `sk-…`-Muster gegengeprüft: 0 Treffer.

## Fixbericht
| Nr. | Fehler | Behebung |
|---|---|---|
| F1 | Testfehler K3: Die Testdatei `Token.md` fiel schon unter die Namensregel, die Inhaltsprüfung wurde gar nicht getestet | Die Testdatei heißt jetzt `Einstellungen.md` |
| F2 | Beim ersten Einlesen kamen **122 Dateien neu und 55 schlugen fehl**, alle mit „No such file or directory“ und alle mit sehr langen Pfadnamen aus der Rezeptsammlung. Open WebUI legt Uploads als `<uuid>_<name>` ab und stieß wahrscheinlich an die Windows-Pfadgrenze | Namen ab 70 Zeichen werden gekürzt (letzte zwei Pfadteile plus Prüfsumme). Danach wurde neu kopiert und neu eingelesen; Ergebnis im Nachtrag |

## Nachtrag N1 (12.12.2026): Ergebnis des Einlesens
- **Zweiter Lauf** (nach F2): 348 Dateien neu, 81 alte entfernt, 0 Upload-Fehler. Gemeldet wurden trotzdem 75 Altfehler, siehe F3.
- **Dritter Lauf:** 395 unverändert, **0 Fehler**. Der Selbsttest „Suche in Musik-Pipeline liefert Treffer“ lief mit **ok**.
- Der Router ist eingespielt (`SAMMLUNG_MUSIK` gesetzt). Songwriter und Komponist sind über die Standardliste im Code dabei, weil keine eigene Liste gespeichert ist.

| Nr. | Fehler | Behebung |
|---|---|---|
| F3 | Das Einspielskript meldete nie hochgeladene Einträge unter alten Namen bei jedem Lauf als Fehler | Solche Einträge (Phase `upload_offen`, Quelle entfernt) werden verworfen und mit „VERW“ protokolliert. Andere Fehler bleiben sichtbar |

Offen: In der Sammlung „KI-Zentrale“ meldet eine Datei einen Fehler (siehe UE1, Befund 3).
