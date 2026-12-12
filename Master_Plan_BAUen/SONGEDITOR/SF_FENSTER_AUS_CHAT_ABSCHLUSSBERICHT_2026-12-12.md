# Songserie-Fenster aus dem Chat öffnen – Abschluss- und Fixbericht (12.12.2026)
Nachweisstufe: **Getestet** und in Open WebUI eingespielt. Abgenommen ist es nicht: Der Nutzer probiert es im Chat aus.

## Befund des Nutzers
Im Chat „aporia songserie öffnen“ (Automatisch, Modellwahl) gab qwen3:14b nur `{"name": "songserie", "arguments": {"aktion": "starten"}}` als Text aus. Es öffnete sich kein Fenster.

## Ursachen
1. Das Werkzeug `songserie` hatte keine Aktion zum Öffnen des Fensters, deshalb wählte das Modell „starten“.
2. Das Modell schrieb den Werkzeugaufruf als Text, statt ihn auszuführen. Das hängt vom Modell ab und ist unzuverlässig.

## Behebung
| Datei | Änderung | Sicherung |
|---|---|---|
| `Agenten/songserie.py` | `FENSTER_RE`, `fenster_frage()`, `fenster_oeffnen()` starten `hud_exe/dist/SongserieSteuerung.exe`. Fehler: SF10 exe fehlt, SF11 Start fehlgeschlagen. Testschalter `SONGSERIE_FENSTER_AUS` | `.vorFensterOeffnen.bak` |
| `Agenten/auto_modell_pipe.py` | „Songserie öffnen“ wird **direkt ohne Modell** ausgeführt, noch vor der Modellwahl | `.vorFensterOeffnen.bak` |
| `Agenten/nexus_steuerung_tool.py` | Neue Aktion `oeffnen`. Ein Öffnen-Satz öffnet nur das Fenster, auch wenn das Modell fälschlich „starten“ wählt | `.vorFensterOeffnen.bak` |

Erkannt werden zum Beispiel:
- „aporia songserie öffnen“
- „öffne die Songserie“
- „Songserie-Fenster öffnen“
- „Steuerfenster öffnen“
- „Songserie anzeigen“

**Nicht** als Öffnen erkannt werden:
- „Songserie starten“, „starte die Songserie“, „Serienstand“
- Sätze mit weiterem Auftrag
- das bloße Wort „serie“

Eingespielt mit `nexus_steuerung_installieren.py`, `auto_einrichten.py --kein-standard` (Standardmodell unverändert) und `pipe_installieren.py`. Damit sind auch die Ersatzmodelle (EM) und die Chat-Aktion texthalt (S4c) live. Alle Ersatzmodelle stehen in `/api/models`: qwen3:14b, qwen2.5-coder:14b, aporia-pruefer.

## Tests
`NEXUS/tests/songserie_fenster_test.py`: **8/8**.
- Erkennung: positive und negative Sätze.
- exe vorhanden; exe fehlt → SF10; Start schlägt fehl → SF11.
- Werkzeug mit falscher Aktion und mit `oeffnen`.
- Automatische Modellwahl öffnet ohne Modell.

Regression:

| Gruppe | Ergebnis |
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
| ap0103f live | BESTANDEN |
| songserie_s4c | 43/43 |
| songserie_s1b | 80/80 |
| songserie | 48/48 |
| ersatzmodelle | 19/19 |

## Vorhandener Fehler (nicht durch diese Änderung)
`ap0103d_test.py` bricht beim Zusammenzählen ab (`TypeError: int + NoneType`, ein Ergebnis ist `None`). Mit der Sicherung `auto_modell_pipe.py.vorFensterOeffnen.bak` tritt der Fehler genauso auf, er liegt also im Test. Behoben ist er noch nicht.

## Offen
- **Nutzerprobe:** Im Chat „Songserie öffnen“ schreiben, das Fenster muss erscheinen.
- **Alter Steuerdienst:** Auf Port 8790 läuft noch der alte Dienst. Das Fenster öffnet sich, zeigt aber erst nach dessen Neustart die neuen Tabs Songtext und Training.

## Nachtrag N1 (12.12.2026)
Der Nutzer hat bestätigt: „Songserie öffnen“ im Chat öffnet das Fenster. Nachweisstufe: **vom Nutzer bestätigt (Abgenommen)**.
