# S4c Songtext-Fenster – Abschlussbericht (12.12.2026)
Nachweisstufe: **Getestet** (automatisch). Die Live-Prüfung im Fenster ist offen, abgenommen ist S4c nicht.

## Umfang
- Songtext-Tab im Steuerfenster: Text Wort für Wort ändern, „Freigeben“, „Speichern“, Vorab-Text für offene Spezies, Bewerten jederzeit erreichbar.
- Warten vor der Vertonung, einstellbar im Fenster (Schalter und Minuten), im Chat-Werkzeug (`songserie aktion=texthalt`, z. B. „an 15“ oder „aus“) und über `/api/texthalt`. Der Nachtbetrieb wartet nie.
- Eigener Liedtext vorab: Songwriter, Songtext-Prüfer und Fakten-Prüfer entfallen. Das Urteil lautet „BESTANDEN (Nutzertext)“, der Komponist bekommt den Text ohne Regie.
- Der Serienstand im Chat zeigt „Warten vor der Vertonung: an/aus“ und meldet, wenn ein Songtext auf Freigabe wartet.

## Dateien
| Datei | Sicherung |
|---|---|
| `Agenten/aporia_team_pipe.py` (`_entwurf_halt`, Nutzertext-Pfad) | `.vorS4c.bak` |
| `Agenten/songserie.py` (Einstellung, `liedtext_vorab`, `text_halt_setzen`, `_entwurf_kurz`, `stand`) | `.vorS4c.bak`, `.vorS4cFix.bak` |
| `Agenten/songserie_steuerung.py` (`songtext`, `freigeben`, `liedtext_vorab`, `texthalt`, `/api/songtext`) | `.vorS4c.bak` |
| `Agenten/songserie_hud.html` (Tab Songtext, Schalter) | `.vorS4c.bak` |
| `Agenten/nexus_steuerung_tool.py` (Aktion texthalt, Stand) | `.vorS4cTool.bak` |
| neu: `NEXUS/tests/songserie_s4c_test.py` | – |

Die Änderungen an den Agenten-Dateien sind mit T1 von Codex verträglich. Alle S4c-Stellen sind nach dessen Änderungen vorhanden.

## Fehlercodes
- TX01: Wartezeit abgelaufen, der Agententext wird vertont.
- TX02: Der Entwurf lässt sich nicht schreiben, die Kette läuft weiter.
- TX03: Der Entwurf ist unlesbar, der Agententext bleibt.
- SF09: Kein passender Entwurf.
- SF02: Eingabe leer, zu lang oder ungültige Minuten.
- SF03: Spezies unbekannt oder schon vertont.

## Tests
`songserie_s4c_test`: **43/43**. Die Fälle im Einzelnen:
- H1–H9: Freigabe, abgelaufene Frist, Halt aus, Nachtbetrieb, gespeicherte Änderung, kaputter Entwurf, fehlende Ablage, ungültige Minuten. Ein fremder Entwurf wird nicht übernommen.
- F1–F2: Freigabe zu spät, leer, zu lang, falsche Spezies, Grenze genau erreicht. Ohne Origin und bei fremder Herkunft antwortet der Server mit 403. Eine andere Spezies sieht den Entwurf nicht.
- V1–V3: Vorab-Text in Pipe und Serie, mit Grenzen.
- E1–E2: Einstellung über Fenster, Chat-Text und Werkzeug, mit den Grenzen 0, 120, 121 und „abc“.
- U1: Die Seite enthält Tab und Schalter.

Regression:

| Test | Ergebnis |
|---|---|
| songserie_s4 | 46/46 |
| songserie_s1b | 80/80 |
| songserie | 48/48 |
| agentennetz | 47/47 |
| komponist_wissen | 21/21 |
| genre_bibliothek | 19/19 |
| nachtbetrieb | 14/14 |
| ap0205 | 32/32 |
| Training T1 (Codex) | 61/61 |

## Offen
1. **Live-Prüfung:** Auf Port 8790 läuft noch der alte HUD-Prozess, den Claude nicht gestartet hat und deshalb nicht beendet. Der Nutzer beendet den Hintergrundprozess `songserie_steuerung.py serve` im Task-Manager und öffnet „APORIA Songserie“ neu. Danach prüft Claude im Browser Tab Songtext, Freigabe und Schalter.
2. **Open-WebUI-Werkzeug neu einspielen**, damit die Aktion texthalt im Chat ankommt.
3. **Nächster Baustein: Ersatzmodelle (Fallback) je Agent.**
   - Die 32b-Agenten weichen auf qwen3:14b aus, der Komponist auf qwen2.5-coder:14b. Jeder Wechsel kommt ins Protokoll, Cloud-Modelle sind tabu.
   - Dazu die Speicherprüfung von Codex auf freien Grafikspeicher (VRAM) umstellen, nicht freien Arbeitsspeicher. Die Korrektur ist im Chat als Block für Codex formuliert.

## Nachtrag N1 – Live-Prüfung (12.12.2026, 12:34)
Den alten Steuerdienst (PID 23948, Befehlszeile geprüft) hat Claude auf Wunsch des Nutzers beendet und den Dienst mit neuem Code gestartet.
- `/api/stand` liefert `text_halt` und `text_halt_minuten`. `/api/songtext` antwortet.
- Im Browser geprüft: Tab „Songtext“ mit nummeriertem Textfeld, Hinweis „wähle eine Spezies“ und Knopf „Laufender Song“. „Bewerten“ ist im Player erreichbar, die Einstellung „Warten vor Vertonung“ ist vorhanden.
- Nicht live geprüft, weil gerade kein Song lief: das tatsächliche Warten und Freigeben eines laufenden Songs. Das ist nur durch H1–H9 automatisch belegt.
Nachweisstufe: **Getestet + live angezeigt**. Abgenommen ist S4c erst nach der Probe des Nutzers mit einem echten Song.
