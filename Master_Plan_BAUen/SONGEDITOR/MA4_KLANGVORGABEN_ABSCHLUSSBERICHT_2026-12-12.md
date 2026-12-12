# MA4 Klangrezept, Genre und Klangbausteine gezielt wählen – Abschlussbericht (12.12.2026)

**Nachweisstufe:** Getestet, eingespielt.
**Nicht abgenommen:** Die Nutzerprobe mit einem echten Song steht aus.

**Grundlage:** `MA_MUSIKAUFTRAEGE_BAUPLAN_2026-12-12.md`, Abschnitt MA4; Berichte MA1–MA3 und UE1.

## Ziel (aus dem Bauplan)
- Im Fenster für den nächsten Song oder für alle Songs wählbar:
  - Klangrezept (164),
  - Klangbausteine je Abschnitt (111, gruppiert, mit Suche),
  - optional ein Genre.
- Die Auswahl gilt als feste Vorgabe. Der Komponist muss sie übernehmen, die Code-Prüfung kontrolliert das.
- Im Chat gibt es dasselbe als Befehl.

## Umsetzung
| Datei | Änderung | Sicherung |
|---|---|---|
| `Agenten/songserie.py` | `_vorgabe_werte` prüft drei neue Felder: `rezept` muss es geben (KV01), `genre` als ID, ID+ID oder Anzeigename (KV04), `bausteine` als Liste {abschnitt, baustein} mit höchstens 8 Einträgen, bekanntem Abschnitt (SF02) und bekanntem Baustein (KV02); Namen werden kanonisch geschrieben, doppelte entfernt. `feste_vorgaben` und die Übergabe „nur nächster Song“ reichen `genre` und `bausteine` weiter. Neu: `klang_chat_frage`, `klang_chat`, `klang_text` mit den Befehlen „nimm Rezept KR-012 und Riser vor dem Refrain“ (nächster Song), „… für alle Songs“, „Klangvorgaben anzeigen“ und „Klangvorgaben zurücksetzen“. Die Änderung geht wie beim Fenster über den Eingang (`aenderung_anwenden` prüft vorher, `aenderung_einreichen` reicht ein) | `.vorMA4.bak` |
| `Agenten/aporia_team_pipe.py` | `_komposition` liest `klangbausteine`. `_klang_vorgaben_block` stellt dem Komponisten die Pflichtvorgaben in den Auftrag. Bei festem Genre gibt es in der Serie keine Abgrenzung von genau diesem Genre. **Code-Prüfung** `_klang_vorgaben_pruefen` vergleicht die Wahl des Komponisten (vor den Korrekturen) mit der Vorgabe: Fehlendes wird nachgezogen und als KV03 gemeldet. Die Bausteine der Vorgabe kommen zuerst, eigene Bausteine des Komponisten bleiben. Die Bausteine werden als Stil-Tags ergänzt (immer innerhalb von 400 Zeichen) und im Arrangement beim passenden Abschnitt eingetragen („[Chorus 1]“ zählt als „chorus“). Ein nicht anwendbares Rezept ergibt KV01, ein nicht anwendbares Genre KV04. Ergebnis: Arbeitsbuchzeile „Code-Prüfung“ und `vorgabe_pruefung` in `komposition.json` | `.vorMA4.bak` |
| `Agenten/songserie_steuerung.py` | `GET /api/bausteine` liefert die Bausteine nach Gruppe; KV-Codes gehen ans Fenster durch | `.vorMA4.bak` |
| `Agenten/songserie_hud.html` | Reiter „Eingreifen“: Genre-Chips (15; die Wahl ist jetzt eine feste Vorgabe, vorher füllte sie nur das Stilfeld und war nicht eingebunden). Klangbausteine: Abschnitt wählen, suchen, Baustein anklicken; gewählte Bausteine erscheinen als Chips „Riser → vor dem Refrain ×“. „Vorgaben übernehmen“ sendet `genre` und `bausteine` mit | `.vorMA4.bak` |
| `Agenten/musikauftraege.py` | Gemeinsamer Chat-Einstieg für „Automatisch“, APORIA-Manager und das Werkzeug: Klangbefehle gehen an `songserie.klang_chat` (Fehler KV05, falls das Modul nicht ladbar ist) | `.vorMA4.bak` |

**Abschnitte:**
| Schlüssel | Bedeutung |
|---|---|
| alle | ganzer Song |
| intro | Intro |
| verse | Strophe |
| pre-chorus | vor dem Refrain |
| chorus | Refrain |
| bridge | Bridge |
| breakdown | Breakdown |
| drop | Drop |
| outro | Outro |

**Chat:**
- Der Abschnitt steht im Satz hinter dem Baustein. Ohne Abschnitt gilt der Baustein für den ganzen Song.
- Sätze mit „raus / weg / ohne / entfernen / kein“ sind kein Setzbefehl.
- Ein Bausteinname allein ohne Abschnitt und ohne „Baustein“ wird nicht als Befehl gelesen. Beispiel: „nimm den Drop raus“.

## Fehlercodes
| Code | Bedeutung |
|---|---|
| KV01 | Rezept unbekannt oder nicht anwendbar |
| KV02 | Baustein unbekannt oder Liste nicht lesbar |
| KV03 | Der Komponist hat die Vorgabe nicht übernommen; der Code hat sie nachgezogen |
| KV04 | Genre unbekannt oder nicht anwendbar (**neu**, im Bauplan nicht vorgesehen) |
| KV05 | Klangvorgabe im Chat nicht möglich (**neu**) |

Dazu bleiben SF02 (Form, Grenzen) und SE02 (kein Auftrag; mit Hinweis, wie man einen anlegt).

## Tests
`NEXUS/tests/ma4_klangvorgaben_test.py`: **43/43**, in einer eigenen Temp-Ablage.

| Gruppe | Geprüft |
|---|---|
| P | Prüfung der Vorgaben: Normalisierung, KV01, SF02, KV02, unbekannter Abschnitt, KV04, drei Genres, Grenze 8/9, falscher Typ, leer; Fehlerinjektion „Wissensbank fehlt“ |
| F | Fenster-Weg über `aendern`: speichern, KV02 sofort, `/api/bausteine` mit 111, **Auswahl nach Neustart erhalten**, Vorrang Song vor alle, Übergabe an den Song, HUD-Elemente |
| C | Chat: Erkennung (6 ja, 5 nein), Plan-Beispiel, „für alle Songs“ mit Reihenfolge, KV02, KV01, KV04, Anzeige, Zurücksetzen, gemeinsamer Chat-Einstieg, SE02 ohne Serie |
| K | Code-Prüfung: Parser, Block an den Komponisten, dreimal KV03, Reihenfolge der Bausteine, Stil-Tags, Arrangement je Abschnitt, „alles übernommen“, KV01, KV04, Grenze 400 Zeichen, ohne Vorgaben, Genre-Auflösung, Verdrahtung in der Pipe |

Weitere Prüfungen:
- **Regression grün:**
  - UE1 38, MA1 19, MA2 20, MA3 65, Agentennetz 47;
  - ap0103a/b/c 26/11/5, ap0104a/b 23/11, ap0201b 11, ap0309a/b 11/4, ap0205/0206 32, ap0304c 21;
  - b1 79, Chatfolge 32, Fenster 8, Universum 0 Fehler, V0a 6;
  - Songserie 48, s1b 80, s4 46, s4c 43;
  - Ersatzmodelle 19, Musikstart 6, Nachtbetrieb 14, Komponist-Wissen 21, Arbeitsgedächtnis 24, Wissen hinzufügen 14;
  - Training OK.
- **Eingespielt:** Team-Pipe (`pipe_installieren.py`). Das von Claude gestartete Fensterprogramm wurde neu gestartet, damit es die neue Schnittstelle ausliefert; vorher geprüft, dass keine Serie lief. `/api/bausteine` liefert 6 Gruppen mit 111 Bausteinen, `/api/genres` 15 Genres.
- **Browser:** Genre gewählt, Abschnitt „vor dem Refrain“, Suche „riser“, Baustein angeklickt; der Chip „Riser → vor dem Refrain ×“ erscheint. Nur die Oberfläche, nichts gespeichert.
- **Live-Chat über „Automatisch“:** „Klangvorgaben anzeigen“ funktioniert. Ein Setzbefehl ergibt SE02, weil es derzeit keinen Musikauftrag gibt (Register leer, `APORIA_Songs` vom Nutzer gelöscht).

## Fehler und Behebungen
| Nr. | Fehler | Behebung |
|---|---|---|
| F1 | Genre-Chips im Fenster waren nie eingebunden (`#genres` fehlte, `genresLaden` wurde nicht aufgerufen) und hätten nur das Stilfeld gefüllt | Jetzt eingebunden und als feste Vorgabe gespeichert |
| F2 | Der Komponist durfte `klangbausteine` liefern, `_komposition` hat das Feld aber verworfen | Wird jetzt gelesen und gespeichert |
| F3 | „Dark Ambient“ war als Genre nicht wählbar | Richtig so (KV04): Die Bibliothek hat 15 Genres. Anzeigenamen wie „Symphonic Metal“ sind jetzt erlaubt |

## Einschränkungen
- Kein echter Songlauf mit Vorgaben; dafür braucht es einen Musikauftrag. Die Kette ist in Einzelteilen getestet. Ob ACE-Step die Bausteine **hörbar** umsetzt, hängt vom Generator ab; der Code stellt nur sicher, dass sie in Stil, Arrangement und `komposition.json` stehen.
- Die Abschnitte sind eine feste Liste mit 9 Einträgen. Mehrere Refrains werden nicht einzeln unterschieden.
- Ein Bausteinbefehl ersetzt die Bausteinliste des Bereichs; Rezept und Genre bleiben dabei unverändert.
- K12 prüft die Ausnahme vom Genre-Abgleich in der Serie nur im Quelltext.

## Nächster Schritt (Vorschlag)
Nutzerprobe:
1. „Neuer Auftrag Test: …“ anlegen.
2. „nimm Rezept KR-012 und Riser vor dem Refrain“.
3. Serie starten.
4. Im Arbeitsbuch die Zeile „Code-Prüfung“ und in `komposition.json` den Eintrag `vorgabe_pruefung` ansehen.

Danach die offenen Punkte von früher: S4c-Live-Test, ap0103d.
