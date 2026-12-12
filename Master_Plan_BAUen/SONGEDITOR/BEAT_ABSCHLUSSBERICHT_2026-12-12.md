# Abschlussbericht: Alte Musik-Stichwörter in die neue Songkette, Beat = Instrumental (12.12.2026)

**Nachweisstufe:** Implementiert · Getestet · Eingespielt (nach dem Ende des Gravanten-Laufs). **Nicht abgenommen.**

## Auftrag
Nutzer: „das ist die alte pipeline die kann aus und beat bauen und anderen wörter … sollten in der neuen pipeline eingebaut werden“. Live-Befund: „aporia beat bauen für thalassoiden tearoutdubstep genre bausteine riser downlifter theme countermelody“ lief zu qwen3 (M05/M10) und blieb ohne Antwort.

## Änderungen (Sicherungen `*.vorBeat.bak`)
| Datei | Änderung |
|---|---|
| `Agenten/auto_modell_pipe.py` | `_MUSIK_DING` + beat/instrumental/stück/track; `MUSIK_AUFTRAG_RE` + „mach/erzeug/bau … Musik“ (nicht „Text über Musik“); `song_auftrag` auch ohne Songwort, aber nie bei Frage (MUSIK_KEIN_RE); Universum-Zweig ergänzt Form `song`; neu `BEAT_RE`/`GESANG_RE`/`instrumental_auftrag` → `netz.serie.instrumental` |
| `Agenten/aporia_team_pipe.py` | `_genre_bausteine_aus_text` (Genre- und Klangbausteinnamen wörtlich im Auftrag, Schreibweise egal, kurze Namen nur mit „baustein“, ≤ 8) → feste Vorgaben `genre`/`bausteine` (MA4-Prüfung); Instrumental-Modus: kein Dossier (nur Spezies für Titel/Ordner), kein Songwriter/Lektor/Prüfer, Komponist mit „INSTRUMENTAL“, Vertonung mit leeren lyrics + „instrumental, no vocals“, Antwort „## Instrumental (Beat)“, Ordner + Stems wie beim Song |
| `Agenten/musik_tool.py` | `musik_erzeugen`, `stueck_komponieren`, `stueck_veredeln`, `bibliotheksbeat_rendern` antworten außerhalb der Team-Pipe mit **MK01** (Hinweis auf die Songkette). Soundeffekte, Stimmen, Applio, Mischen bleiben |
| `NEXUS/bedeutungen.json` | Antwortform/Song + beat, instrumental, soundtrack (+ Sätze); Bereich song + beat, instrumental |

## Tests
| Test | Ergebnis |
|---|---|
| `NEXUS/tests/beat_test.py` (neu, BT01–BT09: Erkennung, Gegenproben, Instrumental, Genre/Bausteine, Grenzfälle, MK01, ganze Kette mit Stub-Modellen) | 29/29 |
| Angepasst (bewusste Verhaltensänderung, Sicherung `.vorBeat.bak`): `b1_diagnoseweg_test` B03, `ma1_musikauftrag_test` R4b | 79/79, 19/19 |
| Regression u. a. sk 90, chatfolge 32, aufklappen 16, agentennetz, ma2–ma4, ue1, songserie*, s4c | bestanden |
| Nicht durch diese Änderung (auch mit der Vorfassung): `song_absicht_test` (Codex-Test vs. Codex-Code „erst später vertonen“), `ap0401/ap0402_studio` (`_erreichbar` fehlt), `ap0301b` (Register ohne musik-studio); fehlende Pakete: mido, librosa, bmesh, pyloudnorm; `pruefer_*`, `skillbereinigung` (Live/Skills) | offen, unverändert |

Eingespielt: auto, aporia_team, musik_sound; der Code in der DB entspricht den Dateien. Live-Lauf Gravanten (vor dem Einspielen gestartet): Ordner + 4 Stems.

## Offen
Live-Probe „aporia beat bauen für thalassoiden …“ durch den Nutzer.
