# CW Chat-Werkbank – Abschlussbericht (12.12.2026)

## Auftrag (Nutzer, wörtlich gekürzt)
„bewerten im Chat Open WebUI den Text und den Song … anhören im Chat … gezielt den Text verändern und etwas einfügen … am besten läuft der generierte Text in ein extra Fenster, wo ich schreiben kann“.

## Ergebnis
**Unter jeder Chat-Song-Antwort** (neuer Song, Korrektur, Fortsetzung) bettet die Team-Pipe ein Fenster ein. Technisch ist das ein Open-WebUI-„embeds“-Ereignis mit einer URL auf das Steuerprogramm `127.0.0.1:8790/chat?a=<Auftrag>&t=<Token>`.

**Was das Fenster bietet:**
- **Player:** Audio aus dem Songordner, mit Range-Streaming, damit Vor- und Zurückspulen geht.
- **Text-Editor:** der Liedtext in einem großen Schreibfeld.
  - Einfüge-Knöpfe für Intro, Strophe, Pre-Chorus, Refrain, Bridge, Breakdown und Outro, jeweils an der Cursorstelle.
  - „Text speichern“ legt `liedtext_nutzer.md` im Songordner ab; das Original bleibt erhalten.
- **„Mit diesem Text neu vertonen“:** nutzt `songserie.neu_vertonen` im Ordner des Chat-Auftrags.
  - Die alte Fassung kommt nach `_ersetzt`.
  - Danach werden die Stems neu getrennt und die Bewertungen übernommen.
  - Den Fortschritt zeigt das Fenster live (Abfrage alle 4 s).
- **Bewertung:** **getrennt für Text und Song**, Note 1–5 mit Begründung (bei 1–2 Pflicht).
  - Ablage in `bewertungen.jsonl` im Songordner.
  - Eine Song-Note 4–5 bzw. 1–2 wird über `komponist_wissen.lernen` gelernt (Regel „nur aus Nutzerbewertungen“). Note 3 wird nur abgelegt.
- **„In eigenem Fenster öffnen“** und ein Link unter der Antwort als Ausweg, falls der Chat das eingebettete Fenster einschränkt.
- Ist das Steuerprogramm aus, startet die Pipe es unsichtbar (pythonw).

## Geänderte / neue Dateien (alle unter KI_Daten)
| Datei | Änderung | Sicherung |
|---|---|---|
| `Agenten/chat_werkbank.py` | **neu**: Daten und Aktionen (song, audio, bewerten, text_speichern, vertonen, stems_trennen, token_neu) | – |
| `Agenten/chat_werkbank.html` | **neu**: Fensterseite (Farben wie das Steuerfenster, Tastaturfokus sichtbar, aria-live-Meldungen, meldet die Höhe an den Chat) | – |
| `Agenten/songserie_steuerung.py` | Routen `/chat`, `/api/chat/song|audio|bewerten|text|vertonen`; eigene Herkunftsprüfung `_werkbank_ok` (Host 127.0.0.1/localhost:8790, Origin `null`/eigene); CORS nur für diese Routen; das Modul wird je Aufruf frisch geladen | `.vorCW.bak` |
| `Agenten/musikauftraege.py` | `chat_song_melden(..., token, spezies)` speichert das Song-Token | `.vorCW.bak` |
| `Agenten/aporia_team_pipe.py` | `_chat_ablegen`: Token, Embed, Link; `_werkbank_starten`; `_stems` nutzt jetzt `chat_werkbank.stems_trennen` (eine Stelle statt zwei) | `.vorCW.bak` |
| `NEXUS/tests/cw_werkbank_test.py` | **neu**, 30 Prüfungen | – |
| `NEXUS/tests/agentennetz_test.py` | S17 auf das Beat-Verhalten vom 12.12. angepasst (im Beat-Lauf übersehen) | `.vorBeat.bak` |

## Sicherheit
- **Token je Song:** `secrets.token_urlsafe(18)`, Vergleich mit `hmac.compare_digest`. Ohne passendes Token gibt es weder Daten noch Aktionen (CW01).
- **Pfade:** Der Songordner muss unter der Musikausgabe liegen (realpath). Andere Dateien sind nicht erreichbar.
- **Origin `null` (sandboxed iframe)** ist **nur** für `/api/chat/*` zugelassen. Die Steuerfenster-API (`/api/stand`, `/api/pause` …) bleibt für `null` gesperrt (getestet).
- **POST** braucht immer eine Origin. Fremde Seiten bekommen 403, ebenso ein falscher Host.
- Der Server lauscht weiter nur auf 127.0.0.1.

## Fehlercodes
| Code | Bedeutung |
|---|---|
| CW01 | Auftrag/Token unbekannt |
| CW02 | ungültige Eingabe (Note, Text leer/>8000, JSON) |
| CW03 | Note 1–2 ohne Begründung |
| CW04 | Serie läuft / Neu-Vertonung läuft schon |
| CW05 | kein Songordner |
| CW06 | Vertonung fehlgeschlagen |
| CW07 | Stems fehlgeschlagen |
| SF08 | Zugriff verweigert (bestehend) |

## Tests
- `cw_werkbank_test.py`: **30/30**. Abgedeckt sind:
  - Positivfälle: Token, Daten, Audio mit Range, Bewertung, Lernaufruf, Text, Neu-Vertonung im Auftragsordner, Stems, Übernahme der Bewertungen, Freigabe der Sperre.
  - Negativfälle: falsches, kurzes oder leeres Token, falsche Note, falsche Art, Text leer oder zu lang, kaputtes JSON.
  - Fehlerinjektion: Serie läuft (CW04).
  - Sicherheit über HTTP am echten Handler: ohne Origin, fremde Origin, falscher Host, Steuer-API für `null` gesperrt.
- **Regression (alle grün):**

  | Test | Ergebnis |
  |---|---|
  | sk | 90/90 |
  | beat | 29/29 |
  | aufklappen | 16/16 |
  | chatfolge | 32/32 |
  | agentennetz | 47/47 (nach S17-Anpassung) |
  | ma1 | 19 |
  | ma2 | 20 |
  | ma3 | 65 |
  | ma4 | 43 |
  | ue1 | 38 |
  | songserie | 48 |
  | s1b | 80 |
  | s4 | 46 |
  | s4c | 43 |
  | fenster | 8 |
  | musikstart | 6 |
  | kontextschutz | OK |
  | nachtbetrieb | 14 |
  | b1 | 79 |
  | universum_route | 0 Fehler |
  | ap0104a | 23 |
  | ap0201b | 22 |

## Einspielen
- **Wann:** erst geprüft, dass keine Serie und kein Chat-Lauf aktiv war.
- **Steuerprogramm:** neu gestartet; das ist der Prozess, den Claude früher gestartet hatte.
- **Team-Pipe:** eingespielt; DB-Code == Datei (True).
- Der fertige **Gravanten-Song** (Chat 1823) hat nachträglich ein Token bekommen, damit die Werkbank sofort ausprobiert werden kann.

## Nachweisstufen / ehrliche Einschränkungen
- **Getestet:** Logik, HTTP-Schutz, Seite als eigener Tab im eingebauten Browser (Player lädt den Gravanten-Song mit 4:00, Editor und Bewertung werden angezeigt).
- **Nicht überprüfbar hier:** die Einbettung **in Open WebUI selbst**.
  - Der eingebaute Browser des Claude-Panels blockiert eingebettete Fremdfenster grundsätzlich (`net::ERR_BLOCKED_BY_CLIENT`), und Claude meldet sich nicht in Open WebUI an.
  - Laut Open-WebUI-Doku werden URL-Embeds als iframe (Skripte und Formulare erlaubt, kein same-origin) gezeigt. Darauf ist die Seite ausgelegt (Origin `null`, einfache POSTs ohne Vorabprüfung, Höhenmeldung `iframe:height`).
  - Falls das Fenster im Chat leer bleibt: Link „🎧 Werkbank … im Browser öffnen“ unter der Antwort bzw. „In eigenem Fenster öffnen“ nutzen; dort funktioniert alles.
- **Ältere Chat-Songs** vor heute haben kein Token und damit kein Fenster (nur Gravanten wurde nachgetragen).
- **Abgenommen:** offen, die Abnahme macht der Nutzer.

## Nächster Schritt (Empfehlung)
Live-Probe durch den Nutzer: einen Song im Chat bestellen und prüfen, ob unter der Antwort das Fenster erscheint. Danach Text ändern, neu vertonen und bewerten.
