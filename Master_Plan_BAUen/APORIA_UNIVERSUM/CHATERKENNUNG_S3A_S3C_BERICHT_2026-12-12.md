# Abschlussbericht 12.12.2026: Chat-Erkennung, M2-Portfehler, S3a Verständlichkeit, S3c ganzer Song in eigener Stimme

Stand: **Getestet** (offline und per API). **Abgenommen** ist nichts davon, bis der Nutzer es in seinem Browser bestätigt.
Grundlage: `S3_HYBRIDPRODUKTION_BAUPLAN_2026-12-12.md`, Bericht `SONGSERIE_LMMS_GENRE_STIMME_BERICHT_2026-12-11.md`.

## 1. Nutzerbefund (Chat „Song Creation“, 57bf9b56)

„Bisher erkennt er den Chat nicht, was ich vorher geschrieben habe, und ich bekomme diese Meldung.“
Der Chat-Verlauf und die Pipe-Entscheidungen wurden nachgespielt (über die API gelesen, offline mit den echten Nachrichten):

| Nachricht | Was passierte | Ursache |
|---|---|---|
| Song für die Kryonoiden (3 Runden) | Team, Liedtext und Komposition fertig, Vertonung **M2 409 „ACE-Step-Port 8771 ist bereits belegt“** | Beim Neustart der Musik-API blieb der ACE-Server als Waise zurück (durch Claudes Neustarts verursacht) |
| „setze meine stimme als basis für die gesangspartien ein“ | Team (Folgefrage) im Standardablauf, **leere Antwort**, kein Auftragsbuch | Ohne Songauftrag lief der allgemeine Ablauf. Die genaue Ursache der leeren Antwort ist **nicht ermittelt**; der Weg wird jetzt nicht mehr benutzt (siehe 2) |
| „erstelle jetzt das lied mit meienr stimme und den song text …“ | Werkzeugregel → **`cloud.auto:smart`**, Antwort: kein Liedtext vorhanden | (a) „erstelle …“ zählt als neuer Auftrag, der Verlauf wurde auf die aktuelle Runde gekürzt. (b) Der Projektschutz kannte die Spezies nicht (Router: APORIA = 0 für „Kryonoiden“). (c) Cloud-Modelle bekommen ohnehin nur Nutzernachrichten, keine lokalen Antworten |

**Ehrliche Offenlegung, was in die Cloud ging:** `cloud.auto:smart` bekam die Nutzernachrichten dieses Chats (mit dem Wort „Kryonoiden“ und den Songwünschen) und die Ergebnisse der Werkzeuge, die es aufrief: den Studio-Projektnamen „KEIN HIMMEL HÄLT MICH FEST“ und die Liste der Applio-Modelle. **Nicht** gesendet wurden der Liedtext, die Komposition, das Dossier und die Agentenantworten. `datenregel_v2` steht weiter auf `false`. Nach dieser Regel hätte die Nachricht lokal bleiben müssen; das war ein Fehler des Projektschutzes und ist behoben.

## 2. Behebung

### 2.1 M2 Portfehler (`Musik_Pipeline\04_Skripte\musik_api.py`, Sicherung `.vorAceUebernahme.bak`)
- `port_besitzer(port)` liest netstat unabhängig von der Sprache (Gegenadresse `0.0.0.0:0` statt „ABHÖREN/LISTENING“) und die Befehlszeile per CIM.
- Ein eigener ACE-Server (Befehlszeile mit acestep und ACE_ROOT, antwortet auf /health) wird **übernommen** statt 409. Ein fremder Prozess bekommt weiter 409 mit PID.
- `musik_api_neustart.ps1` (neu, ASCII): beendet den Prozessbaum von 8770 (mit `-MitAce` auch 8771) und startet neu. Gilt ab jetzt für jeden Neustart.
- Live: `/musik` über den übernommenen ACE-Server lieferte eine Datei.

### 2.2 Projektschutz und Chat-Verlauf (`KI_Daten\Agenten\auto_modell_pipe.py`, Sicherung `.vorChatFolge.bak`)
- `aporia_spezies_namen()`: 68 Spezies-Namen aus `Info_material\Alle_spezies_daten` (nur lesen, zwischengespeichert). `spezies_im_text()` erkennt auch Einzahl und Kleinschreibung.
- `projekt_bezug()` sperrt die Cloud jetzt auch, wenn (a) eine Nutzernachricht des Chats eine Spezies nennt oder (b) eine frühere Antwort im Chat über einen lokalen Projektweg kam (Marke `team`, `planer`, `projekt`, `rechercheur`, `diagnose`, `universum` oder die Agentenketten-Marke). Eine Marke, die nur in einer Nutzernachricht steht, zählt nicht.
- Der Projektschutz prüft immer den **ganzen** Chat (`volle`), auch wenn der Auftrag auf die aktuelle Runde gekürzt wird.
- `song_folgeauftrag()`: Eine Folgenachricht zu einem Song im selben Chat („erstelle das Lied mit meiner Stimme“, „setze meine Stimme ein“, „vertone den Song“) geht lokal an das Team als `song_fortsetzen`, mit dem ganzen Verlauf. Sie wird nicht gekürzt und landet nicht auf dem Werkzeugweg. Erkennt „meine/eigene Stimme“ auch mit Tippfehler („meienr“). Kein Folgeauftrag sind: ein neues Lied, eine Serie, „für jede Spezies“, fremde Fragen, Texte über 600 Zeichen und ein Liedtext, den nur der Nutzer gepostet hat.

### 2.3 Song fortsetzen im Team (`KI_Daten\Agenten\aporia_team_pipe.py`, Sicherung `.vorChatFolge.bak`)
- `letzte_songantwort()` übernimmt Liedtext, Stil, Tempo und Länge aus der letzten eigenen Song-Antwort. Der Titel für den Songordner ist die erste Refrainzeile.
- `_song_fortsetzen()`: vertont mit `musik_erzeugen` (dasselbe Werkzeug wie bisher). Bei „meine Stimme“ wandelt es danach den ganzen Song mit `/studio/applio/song` um. Es stellt keine Rückfrage (Nachtbetrieb, D5).
- Codes: SF01 kein Song im Chat · SF02 unvollständig · SF03 Text hat die Prüfung nicht bestanden (nur mit „trotzdem“) · SF04 Vertonung fehlgeschlagen (Meldung wörtlich) · SF05 Umwandlung fehlgeschlagen (der Song mit KI-Stimme bleibt).

### 2.4 S3c ganzer Song in eigener Stimme (`Musik_Pipeline\04_Skripte\applio_song.py` neu; `studio.py` Sicherung `.vorApplioSong.bak`)
- Ablauf: Demucs-Stems → Gesang in 30-s-Abschnitten (1 s Überlappung) mit Variante A (neueste Epoche, natuerlich, **eine** Verschiebung für den ganzen Song, Grenze 15) → Überblendung mit gleicher Leistung → neu gemischt mit den Instrumenten auf den Pegel des KI-Gesangs, Spitze ≤ 0,97.
- Abschnitte mit stillem Kern werden nicht umgewandelt. Fällt ein Abschnitt aus, behält er den KI-Gesang und wird mit AS04 ausgewiesen.
- Ablage nach Bauplan 6b: `04_Stems`, `05_Gesang` (ki_gesang, eigene_stimme, abschnitte), `08_Mix`, `<Titel>.wav`, `99_Logs\applio_song.json`. Vorhandenes wird nie überschrieben (Zeitstempel-Ordner).
- Codes AS01–AS05. Endpunkt `POST /studio/applio/song`.

### 2.5 S3a Verständlichkeit (`04_Skripte\verstaendlichkeit.py`, neu, am 12.12. früh)
- Spracherkennung `primeline/whisper-large-v3-turbo-german` (Nutzerentscheidung D1), WER je Liedzeile, Tonsprünge (yin) und Lücken. Codes V01–V04.
- Live an „Wind der Ewigkeit“: WER 46 %, 12 von 28 Zeilen unverständlich. Das bestätigt den Nutzerbefund „die Vorlage lallt“. Die Tonsprung-Funde sind wahrscheinlich zu empfindlich und werden in T11 kalibriert.

## 3. Tests

| Test | Ergebnis |
|---|---|
| `NEXUS\tests\chatfolge_test.py` (Spezies, Projektbezug, Folgeauftrag, Übernahme, Fehlerinjektion, echter Chat, Ende-zu-Ende durch `Pipe.pipe` mit gefälschter Verbindung) | **43/43** |
| davon Ende-zu-Ende mit den echten Chat-Nachrichten 7 und 9 | beide → `aporia_team` (Folgeauftrag Song), `eigene_stimme: true`, Liedtext im Verlauf, **kein Cloud-Modell** |
| `NEXUS\tests\applio_song_test.py` (Abschnitte, Überblendung exakt, Pegel, Fehlerinjektion, gefälschtes Kurz-Ergebnis, AS01–AS03, Quelle unverändert) | **22/22** (zuerst 20/22: zwei falsche Testannahmen, dabei Stille-Prüfung auf den Kern verschärft) |
| `verstaendlichkeit_test.py` | 27/27 (12.12. früh) |
| Regression (30 Testdateien) | alle bestanden, z. B. ap0103a–c, ap0201b, ap0203, ap0306, agentennetz 47/47, songserie 48/48, b1 79/79, universum_zugriff 32/32, genre_bibliothek 19/19 (Musik-Python). `diagnose_test.py` braucht einen Quellpfad als Argument und ist kein Selbsttest |
| Installation | `auto` und `aporia_team` aktiv, neuer Code in Open WebUI nachgewiesen. `/studio/applio/song` in der Musik-API vorhanden |
| S3c live (Wind der Ewigkeit) | Lauf 1 fehlerhaft (InvalidPathError), behoben, Lauf 2: 6/6 umgewandelt (Abschnitt 4) |

## 4. S3c Live-Lauf

Quelle: `06_Ausgabe\APORIA_Songs_TEST\Biologische Spezies\Aeromorphen – Wind der Ewigkeit\Wind der Ewigkeit.wav` (180 s).

| Lauf | Ergebnis |
|---|---|
| 1 | **Fehlerhaft:** alle 6 Abschnitte AS04, Song behielt KI-Gesang (ehrlich ausgewiesen). Ursache im Applio-Log: `gradio.exceptions.InvalidPathError` – Applio schreibt nur nach `06_Ausgabe\Applio` (allowed_paths), nicht in den Songordner |
| Behebung | `studio.py`: Umwandlung im freigegebenen Arbeitsordner `06_Ausgabe\Applio\song_<id>`, danach Kopie in den Songordner. Applio-Start unverändert |
| 2 | **6/6 Abschnitte umgewandelt**, 35 s Laufzeit, Verschiebung −6 Halbtöne (Modell 166 Hz, KI-Gesang 233 Hz), Mix-Spitze 0,88, Dauer 180,0 s überall, Korrelation KI/eigener Gesang 0,0 (wirklich neue Spur), Ordner nach 6b vollständig |

Ergebnis: `06_Ausgabe\Songs\Wind der Ewigkeit S3c Test (20261212_000906)\Wind der Ewigkeit S3c Test.wav`. Der Ordner `Wind der Ewigkeit S3c Test` ohne Zeitstempel stammt aus Lauf 1 und enthält nur KI-Gesang.
**Klang ungeprüft:** Ob es gut klingt, entscheidet der Nutzer beim Anhören.
Hinweis: Die automatische Verschiebung (−6) weicht von der Hörprobe der Variante A (−15) ab. Dort war die Quelle eine andere Stelle; die Messung je Song ist gewollt. Der Nutzer entscheidet nach dem Hören, ob er einen festen Wert will.

## 5. Ehrliche Einschränkungen

- Die Oberfläche ist nicht geprüft: Der Nutzer muss im Browser bestätigen, dass die Folgenachricht im Chat jetzt lokal läuft und den Song mit seiner Stimme erzeugt.
- Die Ursache der leeren Team-Antwort auf „setze meine stimme …“ ist nicht gefunden. Der Weg ist umgangen, nicht repariert.
- Die eigene Stimme v1 wurde mit wenig Gesangsmaterial trainiert; die Verständlichkeit hängt vor allem an der lallenden ACE-Vorlage (S3b-Reparatur offen).
- Die Stimmenwahl nach D5 (männlich, weiblich, mehrstimmig) ist noch nicht automatisch. Bisher entscheidet nur „meine Stimme“ in der Nachricht.

## 6. Nächste Schritte (Entscheidung beim Nutzer)

1. Browserabnahme: Im Kryonoiden-Chat erneut „erstelle jetzt das Lied mit meiner Stimme“ senden.
2. S3b Reparatur unverständlicher Zeilen (ACE-repaint je Zeile, Messung mit S3a).
3. S3d `/studio/produzieren` mit Songordner, Nachtbetrieb und automatischer Stimmenwahl D5; danach S3e Serie.
