# APORIA Songserie · Abschlussbericht Ausbau B1–B9 vom 17. Dezember 2026

[Implementierung und Tests](Songserie_B1-B9.patch) · Vorgänger: [SV_2026-12-13](../SV_2026-12-13/README.md)

Anlass: 19 Thalassoiden-Songs brachen nach fertiger Musik mit `SE09 … ValueError: Abschnitt fehlt: bridge / build-up` ab. Dazu kamen die Wünsche des Nutzers:
- Stems immer ablegen
- Profile für Eingreifen und Regeln
- eigene Stimme öfter wählen
- geänderte Spezies-Daten beachten
- Aufträge nacheinander abarbeiten
- Auftragverzeichnis mit Bewertungen
- Bearbeiten ausbauen und mehr Kontext für den Songwriter
- Klangbausteine hörbar umsetzen

Gearbeitet wurde nach dem Baustein-Zyklus. Jeder Baustein hat einen eigenen Abschlussbericht in der lokalen Installation (`KI_Daten\Agenten\Baustein_B*_Abschlussbericht.md`).

## Stand auf einen Blick

| Baustein | Inhalt | Nachweis | Tests |
|---|---|---|---|
| B1 Abschnittsfehler | Abschnitte werden auch an Klartext-Überschriften („Bridge – …“) und deutschen Aliassen erkannt; `[THA-…]`-Codes und Regiezeilen werden nicht mehr gesungen. Fehlt ein Abschnitt, springt ein Ersatzabschnitt ein (build-up → pre-chorus → breakdown …). Passt keiner, wird nur die eine Spur mit Warnung übersprungen, der Song wird fertig. | Getestet | 33/33 |
| B2 Stems | Nach jeder Vertonung liegen im Songordner unter `Stems\` die Dateien `<Titel>_Gesang.wav` und `<Titel>_Instrumental.wav` sowie Drums, Bass und Rest (Demucs über `/trennen`). Pegelprüfung Gesang+Instrumental ≈ Mix, auch bei 48 ↔ 44,1 kHz. Mit `stems_nachholen.py` wurden 68 Altsongs nachgezogen, ohne Fehler. | Getestet | 29/29 + 5/5 |
| B3 Profile | Profile auch für **Eingreifen** (Genre, Rezept, Stil, Länge, Tempo, Klangbausteine je Abschnitt, Stimmen je Abschnitt) und **Regeln** (im Reiter Regeln wählbar). Ein gemeinsamer Abschnittskatalog mit 13 Abschnitten. Der Textplan wird um Pflichtabschnitte ergänzt. | Getestet | 16/16 |
| B5 Stimmen | Regler „Eigene Stimme (Anteil %)“, Standard 60, und „Begleitstimmen wechseln (%)“. Stimmen ohne `fix` werden je Song neu gelost. | Getestet | 25/25 |
| B6 Spezies-Daten | Der Universumsindex merkt sich die Änderungszeit der Elternordner und baut bei Änderung sofort neu auf. Neue oder geänderte Dossier-Abschnitte gelten als „frisch“ und werden zuerst gelesen. | Getestet | 21/21 |
| B7 Nacheinander | Ist ein Stapel fertig, startet der nächste wartende Auftrag in Listenreihenfolge. Übersprungene Aufträge zeigen den Grund. | Getestet | 16/16 |
| B8 Auftragverzeichnis | Reiter „Spezies“ heißt jetzt „Auftragverzeichnis“. Baum Auftrag → Spezies → alle Fassungen (auch ersetzte), mit Abspielen, Note und Kommentar je Song, Ordner und „Stems nachholen“. | Getestet, Oberfläche nicht im Browser geprüft | 33/33 |
| B9 Bearbeiten + Kontext | Ändern-Dialog mit Profil, Genre, Prüfung der Abschnittsmarken, Vorher-Vergleich, „Text neu schreiben lassen“ und „Nur neu vertonen“. Der Songwriter sieht Noten und Kommentare der Serie sowie schon vergebene Titel. | Getestet, Oberfläche nicht im Browser geprüft | 22/22 |
| **B4 Klangbausteine hörbar (LMMS)** | – | **Offen** | – |

„Abgenommen“ vergibt nur der Nutzer. Keiner der Bausteine ist bisher abgenommen.

## Bedienung

1. **Steuerung neu laden** (EXE). `/api/version` meldet bis dahin „veraltet“, und die neuen Reiter und Knöpfe erscheinen erst danach.
2. **Eingreifen → Profile:** Ein Eingreifen-Profil übernimmt die Felder ins Formular. Danach mit **Vorgaben übernehmen** auf den nächsten oder alle folgenden Songs anwenden.
3. **Regeln → Profile:** Ein Regelprofil ersetzt nach Rückfrage die Serienregeln.
4. **Auftragverzeichnis:** Songs anhören und bewerten (Note 1–5 mit Kommentar). Fehlende Stems im Hintergrund nachholen.
5. **Ändern-Dialog eines Songs:** Profil oder Genre wählen. Die Markenprüfung meldet fehlende Abschnitte. Danach **Nur neu vertonen** (die alte Fassung wandert nach `_ersetzt`) oder **Text neu schreiben lassen**.
6. **Voice Library:** Die Regler für den Anteil der eigenen Stimme und für den Wechsel der Begleitstimmen stehen in jedem Modus außer „Locked“.

## Abnahme und Tests

- Neue Testdateien:
  - stimmen_abschnitt (33/33)
  - stimmen_wahl (25/25)
  - stems (29/29)
  - stems_pegel (5/5)
  - warteschlange (16/16)
  - profil_eingreifen (16/16)
  - verzeichnis (33/33)
  - spezies_frische (21/21)
  - kontext_b9 (22/22)
- Angepasste Alttests, jeweils im Einzelbericht begründet:
  - `songprofile_test` (Duettstimme `fix=True`)
  - `ma5_serien_test` (Folgeauftrag)
  - `cw_werkbank_test` (Stems)
  - `sk_songkorrektur_test` (91/91; D6 verlangt jetzt `frisch=False`, neuer Fall D6b)
- Die Regression lief über 56 Testdateien (Songserie, Werkbank, Pipe, Stimmenbibliothek, Musikaufträge, Komponistenwissen, Dossier). Sie fand einen Verstoß gegen die HUD-Hausregel „kein statisches `<details>`“ im neuen Vorher-Bereich (s4 E5b, 45/46). Er ist behoben, danach 46/46. Drei Auffälligkeiten liegen außerhalb dieses Ausbaus:
  - `skillbereinigung_test` meldet 38/50. Der Test prüft die Skilltexte der Assistenten und hängt nicht von der Songserie ab.
  - `ap0301b_test` fällt mit `KeyError 'musik-studio'` im Rollenregister. Die Ursache liegt in `assistenten_einrichten.py` (zuletzt geändert am 12.12.) und `rollen.py` (06.12.), beide vor diesem Ausbau.
  - `kontext_messung.py` ist ein Live-Messskript, das Argumente erwartet, und gehört nicht in die Regression.
- Echte Daten, nur gelesen:
  - Abschnittserkennung an den 19 betroffenen `auftrag.json`; Hash vorher und nachher gleich
  - Stems-Pegel über 69 Songs: Abweichung zum Mix min. 0,058, Mittel 0,10, max. 0,19; kein ST05
  - Auftragverzeichnis mit 96 Aufträgen und 88 Fassungen in 0,26 s
  - Universumsindex: 2044 Namen, Neuaufbau 1,76 s, Frischeprüfung 0,015 s
- Die Team-Pipe ist in Open WebUI neu eingespielt und aktiv.
- Nicht geprüft:
  - Klicktest im Browser bzw. in der EXE (B3, B8, B9)
  - Live-Lauf mit echtem Songwriter nach B9
  - erneute Vertonung der 19 Thalassoiden-Songs

## Weitere Vorschläge

1. **B4 – Klangbausteine hörbar umsetzen (nächster Baustein, der größte):**
   - Die ausführlichen Rezepte (73 von 149, bis ~95 KB) als Index einlesen: Instrumente, Effekte, Automation, je Programm.
   - Den LMMS-Startvorschlag aus Rezept und LMMS-Inventar ableiten, statt ihn von Hand zu pflegen.
   - Nach ACE-Step je Abschnitt rendern und per Abschnittszeitplan ins Instrumental-Stem mischen. Das baut auf B2 auf.
   - Renderprüfung und `klangbausteine.json` je Song mit dem Status „umgesetzt“, „nur Stil“ oder „fehlgeschlagen“.
2. **Die 19 Thalassoiden-Songs** per „Nur Vertonung wiederholen“ nachziehen. Das ist der Live-Nachweis für B1 und B2.
3. **Klicktest** der neuen Oberflächen (Eingreifen- und Regelprofile, Auftragverzeichnis, Ändern-Dialog) durch den Nutzer.
4. **Rollenregister:** `musik-studio` ins zentrale Register aufnehmen (ap0301b, siehe Masterplan-Befund).
5. Die Markenprüfung im Ändern-Dialog soll auch deutsche Aliasse wie `[Strophe]` als vorhanden erkennen. Die Voice Library versteht sie bereits.
6. Serienkontext auch für Einzelaufträge ohne Stapel, zum Beispiel über eine gemeinsame Serienkennung.
7. Bewertungen aus dem Auftragverzeichnis auswerten: welche Genres, Bausteine und Stimmen gut ankommen, als Vorschlag für Profile.

## Umfang des veröffentlichten Patches

- **Inhalt:** Der Patch enthält 24 Dateien gegenüber den frühesten lokalen Sicherungen dieses Ausbaus (`*.vorB1Abschnitt`, `*.vorB2Stems`, `*.vorB5Stimmen`, `*.vorB6Frische`, `*.vorB7Folge`):
  - 10 Betriebsdateien in `VERwaltungs_Zentrale` und `Musik_Pipeline`
  - das neue Skript `stems_nachholen.py`
  - 4 angepasste und 9 neue Testdateien
- **Geprüft:**
  - mit `git apply --check`
  - durch Anwendung auf Testkopien: alle 24 Dateien stimmen nach Normalisierung der Zeilenenden mit dem Endstand überein
  - Suche nach Schlüsseln und Passwörtern ohne Treffer
- **Installation:** Auf der aktualisierten Installation muss der Patch nicht noch einmal angewendet werden.
- **Nicht veröffentlicht:** Die Sicherungen bleiben lokal. Private Aufträge, Liedtexte aus Nutzeraufträgen, Audio, Stems, Modelle und Zugangsdaten sind nicht Bestandteil der Veröffentlichung. Einige Tests lesen echte Aufträge zur Laufzeit von der lokalen Platte; deren Inhalt steht nicht im Patch.
