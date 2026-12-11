# Bauplan S3 – Hybridproduktion: ein Song aus allen Engines, verständlich, in der eigenen Stimme

**Stand:** 12.12.2026 (Planung) · **Grundlage:** `SONGSERIE_LMMS_GENRE_STIMME_BERICHT_2026-12-11.md` (Commits 28923f9 … ced791d) und `Baustein_Songproduktion_Bauplan.md` (Abschnitt S3)
**Rahmen:** Masterplan NEXUS V3.2 (AP16/AP17/AP27), LMMS-Steuerung 2.0. Der Nutzerplan „Spracherkennung“ (`OPENWEBUI TRAINING\Spracherkennung`) wird **mitgenutzt, nicht doppelt gebaut**.
**Nachweisstufe:** geplant, Nutzerentscheidungen getroffen (12.12., Abschnitt 6a).

## 1. Ziel (aus Nutzerurteilen 11.12.)

| Nutzerurteil | S3-Antwort |
|---|---|
| Übergänge zu abrupt, Themen wechseln zu schnell | Abschnittsplan mit vorbereiteten Übergängen (Riser, Fills, SFX an Abschnittsgrenzen), höchstens zwei Hauptthemen (Komponistenregel 8 wird im Mix umgesetzt, nicht nur im Prompt) |
| Stimmen generisch, synthetisch, kratzig, Kopfschmerzen | eigene Stimme (Applio `Eigene_Stimme_v1`, Variante A) über den ganzen Song, Gesang gleich in Nutzertonlage erzeugen |
| Wörter schlecht verständlich, „lallt“ (stammt aus der KI-Vorlage) | Verständlichkeit **messen** (Spracherkennung gegen den Liedtext, je Zeile) und unverständliche Zeilen gezielt neu erzeugen (ACE-Step `repaint`) |
| Hänger bei Tonsprung/Lücke | Tonhöhen-Ausreißer und Lücken im Gesang erkennen → dieselbe Neu-Erzeugung |
| alles klingt ähnlich, keine Überraschungen, keine Details | LMMS-Schichten im Genre-Klang (S2b) + 1–2 geplante Überraschungen (Break, Drop, Stimmeffekt, SFX) |

## 2. Ist-Stand (geprüft 12.12.)

- Musik-API 8770:
  - ACE-Step 1.5: **nur Turbo-Modell** installiert, also `text2music`, `repaint`, `cover`.
  - `lego`, `extract` und `complete` brauchen das Basismodell (nicht installiert).
  - Außerdem `/trennen` (Demucs), `/analyse` (BPM, Beats, Takte), `/sfx` (MOSS), `/stimme` (Qwen3-TTS: Sprechen, kein Singen) und `/anpassen`.
- Studio: Mehrspurprojekt, `/hinzufuegen`, `/spur` (Lautstärke, Panorama, Blenden, Effekt), `/klang` (LMMS-Rezepte, Genre-Rollen), `/applio/auto` (Standard A).
- Komponist: liefert JSON mit stil, bpm, genre, lmms_rollen und rezept. Kennt Regel 8 (Übergänge, Überraschungen, natürliche Stimmen).
- Spracherkennung: **nicht installiert** (kein whisper/faster-whisper). `transformers` ist in den Musik-Umgebungen vorhanden.
- Eigene Stimme: `Eigene_Stimme_v1` (166 Hz Gesang, Spanne 112–208 Hz). Die Applio-Probe deckt bisher nur 12 s ab, den ganzen Song noch nicht.

## 3. Ablauf `POST /studio/produzieren` (ein Auftrag = ein fertiges Stück)

| Schritt | Engine | Inhalt | Nachweis |
|---|---|---|---|
| P1 Plan | Komponist (D3) | Abschnitte mit Zeiten (Intro, Strophe, Refrain, Break, Drop, Outro), Übergangsart je Grenze, Überraschungen (1–2), Stimmlage aus dem Stimmprofil (z. B. „male baritone vocals“ bei < 180 Hz), Genre-Rollen | Plan-JSON gültig, Summe der Abschnitte = Länge |
| P2 Grundsong | ACE-Step `text2music` | 2 Varianten mit Liedtext, Tempo und Tonart, Gesang tief angesetzt | Datei, nicht still, Länge ± 5 % |
| P3 Trennen | Demucs | Gesang, Drums, Bass, Rest | 4 Stems, Gesang nicht still |
| P4 Verständlichkeit | Spracherkennung (D1) | Gesangsstem transkribieren, Zeitstempel je Wort, je Liedzeile die Wortfehlerrate (WER) gegen den Text. Variante mit geringerer Gesamt-WER gewinnt | WER je Zeile im Bericht |
| P5 Reparatur | ACE-Step `repaint` | Zeilen mit WER > Schwelle sowie Tonsprünge > 7 Halbtöne unter 0,3 s und Lücken unter 0,2 s mitten im Wort werden neu erzeugt, je Fenster höchstens 2 Runden. Danach P3/P4 für das Fenster wiederholen | WER vorher/nachher; nicht reparierbare Zeilen werden ausgewiesen |
| P6 Eigene Stimme | Applio (Standard A) | ganzer Gesangsstem in Abschnitten von ≤ 30 s mit Überblendung, Verschiebung automatisch (Grenze 15) | keine Übersteuerung, WER danach ≤ WER vorher + Toleranz |
| P7 LMMS-Schichten | LMMS (S2/S2b) | Genre-Rollen (Bass, Lead, Drums, Fläche) im Song-BPM, auf die Takte aus `/analyse` gelegt, je Abschnitt an/aus laut Plan (D4) | gerendert, ohne Übersteuerung, taktgenau (Versatz < 20 ms) |
| P8 Übergänge/Überraschungen | MOSS-SFX + LMMS + `/anpassen` | Riser/Impact/Whoosh an den Grenzen, Break oder Drop nach Plan, Ein- und Ausblendungen statt harter Schnitte | jede Grenze hat eine Übergangsmaßnahme |
| P9 Mix/Master | Studio | Spuren in **einem** Studio-Projekt, Ducking der Instrumente unter dem Gesang, Lautheit −14 LUFS, Limiter | QC: keine Übersteuerung, Lautheit ± 1 LU |
| P10 Ablage | – | Songordner nach 6b (feste Unterordner, `00_Uebersicht.md`, fertiger Song oben) | vollständig (T13) |

- **Ausfall einer Engine:** Die Schicht entfällt und wird ehrlich ausgewiesen (`ausgelassen` mit Grund). Das Stück entsteht trotzdem.
- **Abbruch:** Ausnahmen sind P2 und P3. Ohne Grundsong gibt es kein Stück.
- **Lange Läufe:** Die Produktion läuft als Hintergrundauftrag (wie die Serie) mit `produktion.json` als Stand. Ein abgebrochener Lauf setzt mit `fortsetzen` beim letzten fertigen Schritt wieder an (Lehre aus dem Applio-Training).
- **Applio und ACE-Step teilen sich die GPU:** Jeweils wird nur eine Engine geladen, danach `/entladen` (Grafikspeicher).

## 4. Bausteine (je mit Test und Bericht)

| Baustein | Inhalt | Dateien |
|---|---|---|
| S3a Verständlichkeit | Spracherkennung laden und entladen, Transkript mit Wortzeiten, Zeilen-Abgleich (WER), Tonsprung- und Lückensuche | `04_Skripte\verstaendlichkeit.py` (neu), `/studio/verstaendlichkeit` |
| S3b Reparatur | Fenster aus S3a → ACE `repaint` → Neumessung, höchstens 2 Runden | `musik_api.py` (repaint-Aufruf), `produktion.py` |
| S3c Stimme ganzer Song | Applio in Abschnitten mit Überblendung, Standard A | `applio_auto.py`, `studio.py` |
| S3d Produktion | P1–P10, Hintergrundlauf, fortsetzen | `04_Skripte\produktion.py` (neu), `/studio/produzieren`, Werkzeug `song_produzieren` in „Musik & Sound“ |
| S3e Serie | Serie nutzt `produzieren` statt `musik_erzeugen`. Bewertung „nur Musik schlecht“ = Text behalten, ab P2 neu | `songserie.py`, Pipe |

## 5. Fehlercodes und Tests

**Fehlercodes:**
- P01 Plan ungültig
- P02 Grundsong fehlgeschlagen (Abbruch)
- P03 Trennen fehlgeschlagen (Abbruch)
- P04 Spracherkennung nicht verfügbar (Schicht ausgelassen, ohne Reparatur)
- P05 Reparatur ohne Besserung (Zeile ausgewiesen)
- P06 Applio fehlgeschlagen (KI-Gesang bleibt, ausgewiesen)
- P07 LMMS-Schicht fehlgeschlagen
- P08 SFX fehlgeschlagen
- P09 Mix-QC nicht bestanden
- P10 Ablage nicht schreibbar
- P11 GPU belegt

| Nr. | Fall | Erwartung |
|---|---|---|
| T1 | WER-Rechnung mit bekanntem Text und Transkript (nachgerechnet) | exakte Werte |
| T2 | Gesang mit gezielt eingefügter Lücke und gezieltem Tonsprung | beide Fenster gefunden, Zeiten ± 50 ms |
| T3 | Spracherkennung fehlt (Fehlerinjektion) | P04, Stück ohne Reparatur, ausgewiesen |
| T4 | repaint bringt keine Besserung (vorgetäuschtes Ergebnis) | nach 2 Runden P05, keine Endlosschleife |
| T5 | Applio ganzer Song: Abschnittsgrenzen | keine Klicks (Sprung < Schwelle), Länge gleich |
| T6 | LMMS-Schicht taktgenau | Versatz zum Downbeat < 20 ms |
| T7 | Engine fällt aus (MOSS, LMMS, Applio einzeln) | Stück entsteht, `produktion.json` nennt den Ausfall |
| T8 | Abbruch mitten im Lauf, dann `fortsetzen` | setzt am letzten fertigen Schritt an, nichts doppelt |
| T9 | Mix-QC | keine Übersteuerung, −14 LUFS ± 1 |
| T10 | Nutzerordner und Wissensbank | unverändert (bitgleich) |
| T11 | Live: „Wind der Ewigkeit“ neu produzieren | WER vorher/nachher im Bericht; **Hörurteil beim Nutzer** |
| T12 | Regression aller Suiten | unverändert grün |

## 6. Entscheidungen des Nutzers (vor der Umsetzung)

| Nr. | Frage | Empfehlung |
|---|---|---|
| D1 | Spracherkennung für die Verständlichkeitsmessung: `primeline/whisper-large-v3-turbo-german` aus deinem Spracherkennungsplan, kostenloser Download ca. 1,6 GB, läuft lokal und wird nur für die Messung geladen | ja, damit „verständlich“ messbar wird |
| D2 | ACE-Step-Basismodell (für `lego` = Instrumente passend zum Song hinzufügen, `complete`), kostenloser Download mehrerer GB | **später**; LMMS deckt die Schichten ab |
| D3 | Wer plant die Produktion? Den Komponisten um den Abschnittsplan erweitern **oder** einen neuen Agenten „Produzent“ bauen | Komponist erweitern (keine doppelte Logik) |
| D4 | LMMS-Schichten: zusätzlich zu den ACE-Instrumenten **oder** ACE-Instrumente teilweise ersetzen | zusätzlich, je Abschnitt an/aus |
| D5 | Stimme: immer die eigene **oder** beim Serienstart fragen | beim Start fragen, Vorschlag: eigene Stimme |

## 6a. Nutzerentscheidungen (12.12.2026, Dialog)

| Nr. | Entscheidung |
|---|---|
| D1 | **Ja**: Spracherkennung `primeline/whisper-large-v3-turbo-german` herunterladen. Ablage zentral in `Musik_Pipeline_Modelle\Spracherkennung\` (der Spracherkennungsplan des Nutzers nennt keinen festen Ort, „zentraler Modellcache“). Dasselbe Modell kann der Spracherkennungsplan später mitnutzen |
| D2 | später (nicht gefragt, Empfehlung bleibt) |
| D3 | **Komponist erweitern** (Abschnittsplan, Übergänge, Überraschungen), kein neuer Agent |
| D4 | **LMMS zusätzlich**, je Abschnitt an/aus |
| D5 | **Stimme passend zum Lied, ohne Nachfrage** (Nutzer wörtlich: „wichtig ist das ich über nacht automatisiert arbeiten lassen kann, dort wäre meine Eingabe wenn ich schlafe störend“): männlicher Gesang → **immer die eigene Stimme**; weiblicher Gesang → eine andere (weibliche) Stimme; mehrere Stimmen → eigene Stimme **plus** weitere |

### Folgen aus D5 (verbindlich für S3)

- Der Komponist legt je Abschnitt die Stimmart fest: `maennlich`, `weiblich` oder `mehrstimmig`. Daraus folgt die Stimmenwahl automatisch, ohne Rückfrage.
- **Weibliche Stimme:** Ein weibliches Applio-Modell gibt es noch nicht. Bis dahin bleibt der ACE-Step-Frauengesang erhalten (natürlichste verfügbare Quelle) und wird über Verständlichkeitsmessung und Reparatur verbessert. Im Bericht steht das als Lücke. Ein fremdes Stimmmodell aus dem Internet wird **nicht** ohne Nutzerfreigabe geladen (Stimmrechte, Herkunft).
- **Mehrstimmig:** Die Hauptstimme ist die eigene Stimme. Weitere Stimmen kommen aus dem ACE-Gesang (z. B. Frauenstimme, Chor) und aus abgewandelten Dopplungen der eigenen Stimme (andere Verschiebung bzw. Formant, leicht versetzt).
- **Nachtbetrieb ohne Eingaben:** Produktion und Serie stellen **keine Rückfragen** während eines Laufs. Was sonst eine Frage wäre, wird nach festen Regeln entschieden und in `produktion.json` bzw. `serie.json` unter `entscheidungen_fuer_morgen` gesammelt. Das betrifft auch die Serie: Bei MÄNGEL nach 2 Nachbesserungen wartet sie nicht mehr, sondern versucht automatisch den ersten Lösungsvorschlag. Scheitert auch der, wird die Spezies übersprungen und vorgemerkt, und die Serie läuft weiter (Änderung S1, in S3e).
- Bewertungen (Lernen) bleiben **nur** Nutzereingaben. Automatische Entscheidungen werden nie als Nutzerurteil gespeichert.

## 6b. Songordner (Nutzerwunsch 12.12.: „für jedes Lied wird ein Ordner in der Musikpipeline erstellt, wo alle Daten drin liegen, mit Ordnerstruktur“)

Jedes Lied bekommt **einen** Ordner unter `E:\AI Programms\Musik_Pipeline_Ausgabe\`:
- in einer Serie: `APORIA_Songs\<Gruppe>\<Spezies> – <Titel>\` (wie bisher in S1),
- als Einzelsong: `Songs\<Titel>\`.

Kommt ein Titel doppelt vor, wird ` (2)` angehängt. Nichts wird überschrieben.

```
<Titel>  00_Uebersicht.md        Titel, Spezies, Genre, Stimme(n), Engines mit Nachweis/Ausfall, WER vorher/nachher,
                          „Entscheidungen für morgen“, Pfad zum fertigen Song
  <Titel>.wav             FERTIGER SONG (Kopie aus 08_Mix, gut auffindbar)
  01_Text\                liedtext.md, dossier.md, pruefbericht.md, musikprompt_de.md
  02_Plan\                komposition.json (inkl. Abschnittsplan), produktion.json (Stand jedes Schritts, fortsetzbar)
  03_Grundsong\           ACE-Step-Varianten (variante_1.wav …), reparierte Fassungen (repaint_<zeile>.wav)
  04_Stems\               gesang.wav, drums.wav, bass.wav, rest.wav (Demucs)
  05_Gesang\              verstaendlichkeit.md (WER je Zeile), transkript.json, ki_gesang.wav,
                          eigene_stimme.wav, weitere Stimmen/Dopplungen
  06_LMMS\                <Titel>.mmp (in LMMS öffnen und von Hand weiterbearbeiten), gerenderte Schichten je Rolle
  07_SFX\                 Übergänge und Überraschungen (MOSS)
  08_Mix\                 Studio-Projekt, Mix vor und nach dem Master, Messwerte (Lautheit, QC)
  99_Logs\                Logs aller Engines (ACE-Step, Applio, LMMS, Spracherkennung)
```

- Alle Engines schreiben **direkt** in diesen Ordner, nicht verstreut in `06_Ausgabe\Applio`, `Mixdown_Final` usw. Zwischenablagen werden nach Abschluss hierher übernommen und am alten Ort nicht gelöscht, bis der Test es nachweist.
- Die Bewertung (Lernen) kennt den Ordner. „schlecht“ verschiebt eine alte Fassung nach `_ersetzt\<Zeit>\` im selben Songordner, statt zu löschen.
- Die zwei Testsongs vom 11.12. (`APORIA_Songs_TEST`) bleiben, wie sie sind. Nur neue Songs bekommen die Struktur.
- Test T13: Nach einem Lauf existieren alle Unterordner, `00_Uebersicht.md` verweist auf vorhandene Dateien, und außerhalb des Songordners ist nichts Neues entstanden (außer Logs der Dienste).

## 7. Reihenfolge

S3a → S3b → S3c → S3d → Live-Test (T11) → Bericht → S3e. Nach jedem Baustein: Bericht nach Nexus_01, `FORTSETZUNG.md` fortschreiben.

## 8. Ehrliche Grenzen (schon jetzt bekannt)

- Die Spracherkennung misst, ob Wörter erkannt werden. Das ist nicht dasselbe wie „klingt gut“. Das Hörurteil bleibt beim Nutzer.
- Gesungenes Deutsch erkennt Whisper schlechter als gesprochenes. Die Schwelle muss am echten Song kalibriert werden (in T11).
- `repaint` kann die Melodie an der Stelle verändern. Übergänge an den Fenstergrenzen müssen geprüft werden.
- Qwen3-TTS kann nicht singen. Es kommt nur für gesprochene und geflüsterte Passagen in Frage.
