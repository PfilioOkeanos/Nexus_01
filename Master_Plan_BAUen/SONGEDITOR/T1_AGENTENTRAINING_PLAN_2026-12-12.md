# Plan T1 – Gezieltes Training der Musik-Agenten (Songwriter, Songtext-Prüfer, Komponist, Fakten-Prüfer)

Stand 12.12.2026 · Grundlage: Abschlussberichte S1b, S4a/S4b (Nachweis: Tests 46/46, Regression grün), Analyse der ersten 9 Seriensongs.
Nachweisstufe: **Geplant**. Umsetzung nach `baustein-zyklus` (Bauplan → Prüfung → Sicherungen `.vorT1x.bak` → Tests mit Fehlercodes → Abschlussbericht). Abnahme nur durch den Nutzer.

## 1. Ziel
Jede Bewertung des Nutzers soll **gezielt den Agenten verbessern, der für den bemängelten Teil zuständig ist**, und die Verbesserung muss **messbar** sein (vorher/nachher). Zuerst ohne Feintuning (Gedächtnis, Beispiele, bestätigte Regeln), Feintuning erst, wenn genug Daten da sind.

## 2. Was es schon gibt (nicht neu bauen)
| Baustein | Fundstelle | Was er tut |
|---|---|---|
| Aspekte aus Freitext | `Agenten\songserie.py` `ASPEKTE`, `aspekte_lesen()` | erkennt text/refrain → songwriter, stimmen/übergänge/überraschung/genre/klang/details/dramaturgie/tempo → komponist; Note 1–5 |
| Lernbuch (Korrekturen) | `NEXUS\lernbuch.py`, `korrekturen_fuer(projekt, rolle, text, n=5)` | gibt Songwriter/Komponist die 5 passendsten Korrekturen mit |
| Komponisten-Wissen | `Musik_Pipeline\04_Skripte\komponist_wissen.py`, Wissensbank `…\Koponist_agent_wissenBank\_gelernt\` | gut → Rezept KR-Lnnn (mit ACE-Tags), schlecht → `vermeiden.md` |
| Bewerten im Fenster | `songserie_steuerung.py` `bewerten()`, HUD-Dialog | Note + Text → `_bewerten_auf` (Lernbuch, Wissen, bei 1–2 Neuproduktion) |
| Songtext-Prüfer | `aporia-textlektor` (qwen3:32b), Pipe `_lektorieren()` | überarbeitet Text nach Bild/Reim/Rhythmus/Regie |
| Code-Prüfungen | Pipe `gesangstext()`, `_stimme_angleichen()`, `_vermeide_treffer()` | Regie raus, Stimme stimmig, Vermeide-Liste |

## 3. Befunde aus der Analyse (Grund für die Trainingsziele)
1. Regie/Kommentare im Gesang (behoben in S4a – bleibt Messgröße).
2. Stimm-Tags widersprachen dem Text (behoben in S4a – Messgröße).
3. Klang monoton (Metal/Industrial): Rezepte steuern jetzt den Klang (S4b) – Messgröße Rezept-/Stimmungsvielfalt.
4. Texte einfach, Floskeln („im Licht“, „Herz schlägt“, „wir sind …“), Refrain = Spezies-Name + Floskel.
5. Bewertung ist heute **eine** Gesamtnote + Freitext; Zuordnung zum Agenten nur über Schlagwörter, keine Zeilenmarkierung, keine Vorher/Nachher-Messung.
6. Gelerntes wirkt nur als „5 Korrekturen im Prompt“; es gibt keine guten Beispiele (Gold), keine bestätigten Dauerregeln je Agent, keine Prüfung, ob eine Änderung wirklich besser macht.

## 4. Bausteine
| Nr. | Inhalt | Dateien |
|---|---|---|
| **T1a Bewertung je Aspekt und Zeile** | Bewerten-Dialog (Fenster + Chat): Sterne 1–5 je Aspekt **Text, Refrain, Stimme/Gesang, Klang/Stil, Übergänge/Aufbau, Verständlichkeit** (jeder optional) + Freitext + **Zeilen markieren** (im Songtext-Fenster Zeile anklicken → gut/schlecht + kurzer Grund). Speicherung zusätzlich in `<Songordner>\bewertungen.jsonl` und zentral `KI_Daten\NEXUS\training\bewertungen.jsonl`: `{zeit, quelle:"nutzer", spezies, titel, ordner, rezept, stimme, agenten:{songwriter, textlektor, komponist, pruefer}, prompt_hash je Agent, gesamt, aspekte{…}, zeilen[{nr, text, urteil, grund}], freitext}`. Automatische Urteile werden **nie** mit `quelle:"nutzer"` gespeichert. | songserie.py, songserie_steuerung.py, songserie_hud.html, neu `NEXUS\training\bewertung.py` |
| **T1b Zuordnung Aspekt → Agent** | feste Tabelle: Text/Refrain/markierte Zeilen → Songwriter **und** Songtext-Prüfer; Stimme → Komponist (Feld stimme) + später Applio; Klang/Stil → Komponist + Rezept; Übergänge/Aufbau → Komponist (arrangement); Fakten → Fakten-Prüfer; Verständlichkeit → Vertonung (S3a/S3b). Freitext-Erkennung (`ASPEKTE`) bleibt Rückfall. | bewertung.py |
| **T1c Trainingsgedächtnis je Agent** | Ordner `KI_Daten\NEXUS\training\<agent>\`: `gold.jsonl` (Zeilen/Abschnitte mit Note ≥ 4 bzw. Zeile „gut“), `fehler.jsonl` (Zeile „schlecht“ + Grund, Aspekt ≤ 2), `regeln.md` (nur vom Nutzer bestätigt). Die Pipe hängt je Agent **3 Gold- und 5 Fehlerbeispiele** an (Auswahl nach Ähnlichkeit: Rezept-Kategorie, Stimmung, Spezies-Gruppe; Embedding `bge-m3` lokal, Rückfall Wortstämme), Grenze 2500 Zeichen je Agent. Ersetzt nicht das Lernbuch, ergänzt es. | Pipe (`_kontext_training()`), bewertung.py |
| **T1d Regelkandidaten** | Wiederholt sich dieselbe Kritik ≥ 3× (gleicher Aspekt + ähnlicher Grund, Clustering per bge-m3, Schwelle 0,80), entsteht ein **Regelvorschlag** („Refrain nie mit dem Spezies-Namen beginnen“). Anzeige im Fenster (Tab „Training“) und im Chat-Befehl „Trainingsstand“; erst nach **Nutzerbestätigung** wird die Regel in `training\<agent>\regeln.md` geschrieben und als Abschnitt „GELERNTE REGELN (vom Nutzer bestätigt)“ in den Auftrag des Agenten gesetzt. Ablehnen merkt sich den Vorschlag (kein erneutes Vorschlagen). | bewertung.py, Steuerung, HUD |
| **T1e Messsatz und Messung** | Fester Satz von 10 Testaufträgen (verschiedene Spezies-Gruppen und Stimmungs-Kategorien) in `training\messsatz.json`. „Trainingslauf“ = nur Text und Komposition, **ohne** Vertonung (schnell, nachts möglich). Kennzahlen je Lauf: Regie im Gesang (Soll 0), Stimm-Tag-Konflikte (0), Floskel-Treffer (Liste in `training\floskeln.txt`, vom Nutzer erweiterbar), Reimdichte je Abschnitt, Silbenstreuung entsprechender Zeilen, Refrain-Wiedererkennung (Wiederholung der Hook-Zeile), Ähnlichkeit zu früheren Songs (Titel/Refrain), Rezept- und Stimmungsvielfalt, Urteil des Songtext-Prüfers, Anteil Fakten-MÄNGEL. Ergebnis `training\laeufe\<zeit>.json` + Vergleich mit dem letzten angenommenen Stand. **Eine Prompt-/Regeländerung gilt nur als übernommen, wenn keine Kennzahl schlechter wird** (sonst Rücknahme aus `.bak`). | neu `NEXUS\training\messung.py`, `training\messlauf.py` |
| **T1f A/B-Vergleich** | Im Fenster zwei Fassungen nebeneinander (Text alt/neu oder zwei Vertonungen) – Nutzer wählt die bessere oder „beide schlecht“ + Grund. Ergebnis als Präferenzpaar `training\praeferenzen.jsonl` (Grundlage für späteres DPO). Quelle der Fassungen: Messlauf alt vs. neu, oder Neu-Vertonung alt vs. neu. | HUD, Steuerung, bewertung.py |
| **T1g Trainings-Tab & Chat** | Tab „Training“: Durchschnitt je Agent und Aspekt über Zeit (kleine Verlaufslinie), offene Regelvorschläge (bestätigen/ablehnen), offene A/B-Aufgaben, Knopf „Trainingslauf starten“ (nur wenn keine Serie läuft oder Serie pausiert), Ergebnis des letzten Messlaufs. Chat-Befehl „Trainingsstand“ in Open WebUI (Werkzeug `nexus_steuerung`). | HUD, Steuerung, Werkzeug |
| **T1h Feintuning (später, optional)** | Erst ab ≥ 100 Nutzer-Gold-Texten **und** ≥ 200 Präferenzpaaren: QLoRA für den Songwriter (qwen3:14b) in eigener Umgebung, Export GGUF, Ollama-Modell `aporia-songwriter-ft`, Vergleich über T1e gegen das Basismodell; übernommen nur wenn besser. Paket-/Modelldownload **nur nach Nutzerfreigabe**. Keine Nutzung fremder Stimmmodelle ohne Freigabe. | eigene Umgebung `Agenten\training_ft\` |

Reihenfolge: **T1a → T1b → T1c → T1e → T1d → T1g → T1f → (T1h)**. T1a/T1b/T1c bringen sofort Wirkung, T1e macht sie messbar.

## 5. Datenregeln
- Lernen **nur** aus Nutzerurteilen (Fenster, Chat). Automatische Entscheidungen (Nachtbetrieb, Code-Prüfungen, Prüfer) werden als `quelle:"automatisch"` gespeichert und nie als Gold/Fehler verwendet.
- Die Wissensbank des Nutzers (`Koponist_agent_wissenBank`) wird nicht verändert; Agenten schreiben nur nach `_gelernt\`.
- Keine Schlüssel/Passwörter in Trainingsdaten. API-Schlüssel nur von Skripten lesen (`Wissen\_Werkzeuge\openwebui_api_key.txt`), nie ausgeben.
- Jede Prompt-Änderung durch Training: Sicherung `<datei>.vorTraining_<zeit>.bak`, Eintrag in `training\aenderungen.md` (wer bestätigt, wann, Messlauf vorher/nachher).

## 6. Fehlercodes
TR01 Bewertung ungültig (Note außerhalb 1–5, Text zu lang) · TR02 Song/Ordner unbekannt · TR03 Trainingsdatei nicht schreibbar · TR04 Embedding nicht verfügbar (Rückfall Wortstämme) · TR05 Regelvorschlag abgelehnt/schon vorhanden · TR06 Messlauf abgebrochen (Agent aus) · TR07 Kennzahl verschlechtert → Änderung zurückgenommen · TR08 Serie läuft – Trainingslauf nicht gestartet.

## 7. Tests (je Baustein, Auszug)
| Nr. | Fall | Erwartung |
|---|---|---|
| A1 | Aspekt-Bewertung Text 2, Klang 5, Zeile 7 „schlecht: Floskel“ | `bewertungen.jsonl` zentral + Songordner, Zeile 7 in `songwriter\fehler.jsonl` und `textlektor\fehler.jsonl`, Klang in `komponist\gold.jsonl` |
| A2 | Note 0/6, 1001 Zeichen, unbekannter Song | TR01/TR02, nichts geschrieben |
| A3 | Automatisches Urteil | nie in gold/fehler |
| C1 | Pipe-Auftrag des Songwriters | enthält ≤ 3 Gold + ≤ 5 Fehler, ≤ 2500 Zeichen, passend zur Kategorie |
| C2 | bge-m3 aus | Rückfall Wortstämme, TR04 notiert, Kette läuft |
| D1 | 3× ähnliche Kritik „Refrain beginnt mit Spezies-Namen“ | genau 1 Regelvorschlag; nach Bestätigung in `regeln.md` und im Auftrag; Ablehnen → kein erneuter Vorschlag |
| E1 | Messlauf mit Fake-Agenten (bekannte Texte) | Kennzahlen exakt nachgerechnet (Regie 0, Floskeln n, Reimdichte x) |
| E2 | Änderung verschlechtert eine Kennzahl | TR07, `.bak` zurückgespielt |
| E3 | Serie läuft | TR08, kein Messlauf |
| F1 | A/B-Wahl | Präferenzpaar mit beiden Fassungen, Grund, quelle nutzer |
| S | Sicherheit | Wissensbank bitgleich; kein Schlüssel in Trainingsdateien (Suche nach Schlüsselmuster) |
| R | Regression | songserie 48/48, s1b 80/80, s4 46/46, agentennetz 47/47, komponist_wissen 16/16, genre 19/19, nachtbetrieb 14/14 |

## 8. Ehrliche Grenzen
- Ohne Feintuning lernen die Modelle nicht „im Gewicht“, sondern über Beispiele und bestätigte Regeln im Auftrag – das wirkt sofort, ist aber durch die Kontextlänge begrenzt (daher Auswahl nach Ähnlichkeit).
- Kennzahlen wie Reimdichte messen Handwerk, nicht Geschmack; das letzte Wort bleibt die Nutzerbewertung und der A/B-Vergleich.
- Feintuning braucht viele eigene Bewertungen; vorher ist es nicht sinnvoll.
