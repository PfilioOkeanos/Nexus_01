# Abschlussbericht: Aufklappbare Abschnitte in den Chat-Antworten (12.12.2026)

**Nachweisstufe:** Implementiert · Getestet · Eingespielt. **Nicht abgenommen** – die Anzeige in Open WebUI bestätigt der Nutzer.

## Auftrag
Nutzer: „in open web ui sollte ein und ausklapp reiter erstellt werden für den text … damit es aufgeräumt aussieht“ – danach: „mache jetzt nur das ein und ausklappen … mehr nicht“.

## Umsetzung (`KI_Daten/Agenten/aporia_team_pipe.py`, Sicherung `aporia_team_pipe.py.vorAufklappen.bak`)
- Neu `_zuklappbar(teil)` + `ZUKLAPPEN_RE`: Abschnitte **Komposition, Prüfbericht, Auswertung, Auftragsbuch, Agentenkette (Ablauf-Tabelle)** werden als `<details><summary>…</summary>` ausgegeben.
- **Offen bleiben:** Liedtext, Song/Player, Ergebnis, Hinweise (⚠️, Musikauftrag, Stems). Schon vorher zugeklappt: Dossierdaten, Lesebeleg, Abgleich.
- `_netz_abschluss` (Songkette, Universum): Das Auftragsbuch speichert weiterhin den vollen Text; nur die Chat-Antwort ist zugeklappt.
- Allgemeiner Team-Ablauf: Prüfbericht, Auswertung und Auftragsbuch sind zugeklappt.
- Die Überschrift bleibt im zugeklappten Inhalt. Die Parser (`letzte_songantwort`, `_songauftrag_aus_chat`) stoppen zusätzlich an `<details>`/`</details>`; damit funktionieren „vertonen“ und „korrigiere den Liedtext“ weiter.

## Tests
| Test | Ergebnis |
|---|---|
| `NEXUS/tests/aufklappen_test.py` (neu, AK01–AK06: zu/offen, leer, Maskierung, Parser, Auto-Erkennung) | 16/16 |
| Regression: sk 90, chatfolge 32, agentennetz 47, ma1 19, ma3 65, ma4 43, ue1 38, ap0103b 21, ap0103c 26, ap0104a 23, ap0104b 11, ap0201b 22, ap0309b 4, b1 79, universum_route 0 Fehler, songserie 48, s1b 80, s4 46, s4c 43, fenster 8, musikstart 6, nachtbetrieb 14, komponist_wissen 21, universum_zugriff 32, ersatzmodelle 19 | alle bestanden |

Team-Pipe eingespielt (`pipe_installieren.py`); der Code in der DB entspricht der Datei.

## Zurückgenommen (Nutzerwunsch „mehr nicht“)
Angefangene Änderung „Projektordner je Lied unter 06_Ausgabe\PRojectOrdner“ (songserie.py, songserie_steuerung.py, aporia_team_pipe.py). Sie war nicht eingespielt und wurde aus den Sicherungen `*.vorPO.bak` vollständig wiederhergestellt; die Sicherungen sind entfernt. Offen bleibt die Entscheidung des Nutzers: Ordner schon beim Start anlegen oder erst am Ende.

## Fehler
Keine.
