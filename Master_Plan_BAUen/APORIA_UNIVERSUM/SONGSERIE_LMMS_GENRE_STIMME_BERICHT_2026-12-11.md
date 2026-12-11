# NEXUS – Songserie, LMMS-Klang, Genre-Bibliothek, Komponisten-Wissensbank, erweiterte Bewertung, Applio, eigene Stimme

**Datum:** 11.12.2026 · **Bauplan:** `KI_Daten\Agenten\Baustein_Songproduktion_Bauplan.md` (Kopie hier: `SONGPRODUKTION_BAUPLAN_2026-12-11.md`)
**Nachweisstufe gesamt:** implementiert, getestet – **Abnahme offen** (vergibt nur der Nutzer). Eigenes Stimmmodell: **trainiert (200 Epochen), Hörurteil des Nutzers offen**.

## 1. Nutzeraufträge dieses Abschnitts

1. Songserie: Branding-Auftrag → je Spezies ein Song, eigener Ordner, Titel aus dem Liedtext, nächster Auftrag automatisch bis Abbruch/alle Spezies; Selbstverbesserung über Nutzerbewertung (gut = dauerhaft, schlecht = überarbeiten).
2. LMMS und Generierung zusammen; LMMS besser übersetzen, Töne stark verändern können.
3. Alle Engines zusammen (LMMS, ACE-Step, MOSS, Qwen, Applio) für den bestmöglichen Song.
4. Genre-Bibliothek: 15 Richtungen + 8 Kombinationen (Nutzervorgabe).
5. Klangrezepte des Nutzers (`MusikPipeline_bauplan\Koponist_agent_wissenBank`) für den Komponisten; Agent erweitert sie in eigenen Dateien, wenn er lernt.
6. Bewertungsmöglichkeiten erweitern.
7. Applio für neue Stimmen nutzen, selbstständig einstellen, testen; eigene Stimme des Nutzers.

## 2. Nutzerbewertung der Live-Songs (wörtlich zusammengefasst, verbindlich umgesetzt)

- „Wind der Ewigkeit“: Übergänge zu abrupt, zu schneller Themenwechsel; Stimmen zu allgemein, ohne Gefühl, „zu generiert“; keine Überraschungen; gestreckt, keine Details.
- „Schmelzpunkt der Ewigkeit“: Stimmen sehr synthetisch, verursachen Kopfschmerzen – natürliche Stimmen sind besser.
- Applio-Proben (Leonard-Modell): „alle schrecklich kratzig“ → Entscheidung: **eigene Stimme** trainieren.

Umsetzung: Komponist Regel 8 (vorbereitete Übergänge, höchstens zwei Hauptthemen, 1–2 geplante Überraschungen, Details, natürliche ausdrucksstarke Stimmen, keine schrillen Stimmeffekte); das frühere Beispiel „tempo changes, abrupt stops“ wurde entfernt (es hatte die abrupten Wechsel begünstigt – Befund gegen die eigene frühere Arbeit).

## 3. Umsetzung

| Baustein | Dateien (Sicherungen `.vor<Baustein>.bak`) | Inhalt |
|---|---|---|
| S1 Songserie | `Agenten\songserie.py` (neu), `aporia_team_pipe.py`, `nexus_steuerung_tool.py` 1.8.0, `auto_modell_pipe.py` (Weg „songserie“), Agententexte Songwriter/Komponist | Hintergrundlauf, Ordner `<Gruppe>\<Spezies> – <Titel>`, 2 Nachbesserungen, danach Entscheidung mit Vorschlägen; Register gegen Wiederholung |
| S2 LMMS-Klang | `Musik_Pipeline\04_Skripte\lmms_inventar.py`, `lmms_klang.py` (neu), `studio.py` (`/studio/klang`, `/studio/lmms_wissen`), `musik_tool.py` (`klang_gestalten`, `klang_wissen`) | Inventar aus echten LMMS-Dateien (15 Instrumente, 209 Effekte, 116 Presets), 7 Klangrezepte, Registry K01–K07, Pegelstufen gegen Übersteuerung |
| S2b Genre-Bibliothek | `02_Modelle\genre_rezepte.json`, `04_Skripte\genre_bibliothek.py` (neu), `/studio/genres` | 15 Richtungen mit Tempo, ACE-Step-Tags, Gesang, Struktur, 4 LMMS-Rollen; 8 Kombinationen (Bass/Drums aus Genre 1, Lead/Fläche aus Genre 2); G01–G04 |
| S2c Komponisten-Wissensbank | `04_Skripte\komponist_wissen.py` (neu), Pipe, Komponist Regel 7b, Feld `rezept` | liest alle *.md der Nutzer-Wissensbank (18 Rezepte KR-001…KR-018, wird NUR gelesen); passende Rezepte in den Prompt; gelernt wird in `_gelernt\` (KR-Lnnn bei gut, `vermeiden.md` bei schlecht) – nur aus Nutzerbewertung; KW01–KW04 |
| Bewertung erweitert | `songserie.py` (`aspekte_lesen`, `ist_bewertung`, `bewerten`), Werkzeug-Ausgabe, Weiterleitung | 10 Aspekte (Text, Refrain, Stimmen, Übergänge, Überraschung, Genre, Klang, Details, Dramaturgie, Tempo) + Note 1–5 + Songtitel statt Spezies; je Aspekt Lernbuch-Eintrag bei der zuständigen Rolle (Songwriter/Komponist); musikalische Mängel als Serienhinweis für alle folgenden Songs |
| Applio-Selbsteinstellung | `04_Skripte\applio_auto.py` (neu), `/studio/applio/auto`, Werkzeug `applio_auto_einstellen` | Tonhöhe Modell (Trainingsdaten) vs. Quelle (pyin), Verschiebung begrenzt ±12, neueste Epoche, 3 Profile als Hörproben mit Messwerten; Entscheidung beim Nutzer |
| Fehlerbehebung Applio | `applio_stimme.py` | Feld 14 („Schwellenwert vorgeschlagene Tonhöhe“, Minimum 50) wurde fest mit 0 belegt → jede Umwandlung über die Oberfläche scheiterte (AppError). Jetzt 155 bzw. Modell-Tonhöhe |
| Eigene Stimme | `05_Eingang\Eigene_Stimme\` (Anleitung, Lesetext), `04_Skripte\stimme_pruefen.py`, `stimme_trainieren.py` (neu) | Aufnahmeprüfung ST01–ST06 (inkl. doppelt exportierter Aufnahme), wiederverwendbares Training (v1, v2 …) HiFi-GAN 48 kHz, 200 Epochen, Übertrainings-Erkennung; TR01–TR03 |

Agententexte, Pipe, Automatisch, NEXUS-Steuerung (22 Funktionen) und „Musik & Sound“ (25 Funktionen) sind eingespielt; Musik-API neu gestartet.

## 4. Tests (Ausgaben in `messwerte\`)

| Test | Ergebnis | Inhalt |
|---|---|---|
| `songserie_test.py` | **48/48** | Serie T0–T10, SE01–SE08, P1–P6, B1–B8 (Aspekte nur aus Nutzertext, Titel, Rollen, Wissensbank im Testordner) |
| `lmms_klang_test.py` | **15/15** | echte LMMS-Renderings; jedes Rezept hörbar, ohne Übersteuerung, Klangabstand über 5 × Messrauschen (Kontrolle 0,043; Rezepte 0,24–0,50) |
| `genre_bibliothek_test.py` | **19/19** | 60 LMMS-Rollen belegt; Kombinationen; Fehlercodes; Pipe-Anbindung; alle 15 Lead-Klänge rendern sauber und unterscheiden sich paarweise (ähnlichstes Paar 0,222 > 0,213) |
| `komponist_wissen_test.py` | **16/16** | Rezepte lesen/auswählen/lernen; W0: echte Wissensbank nach dem Test bitgleich |
| `agentennetz_test.py` | 47/47 | Regression |
| universum_route / universum_zugriff / bedeutungen | 0 Fehler / 32/32 / 21/21 | Regression |
| ap0103a / b / c | 26/26 / 11/11 / 5/5 | Regression Automatisch |
| `ap0103d_test.py` | 7 Fehlschläge | **älter als diese Arbeit**: identisch mit der Pipe-Version vor dem Baustein (Gegenlauf mit `.vorSongserie.bak`) – Erwartungen des Tests veraltet (z. B. toolIds inkl. musik_sound) |
| Live-Serie (Claudes Test, Testordner `APORIA_Songs_TEST`) | 2/2 vertont, 944 s | Aeromorphen „Wind der Ewigkeit“ (275 s), Pyrokariden „Schmelzpunkt der Ewigkeit“ (669 s); Prüfer beide BESTANDEN; WAV je 180 s |
| Live `/studio/klang` | ok | zerrbass (Pegelstufe 8,74), deathcore-Bass, dark_electro+darksynth-Fläche; unbekanntes Genre → 422 G02 |
| Live `/studio/applio/auto` | ok nach Fehlerbehebung | Modell 130 Hz, Quelle 593 Hz → −12 (rechnerisch −26, begrenzt); 3 Proben ohne Übersteuerung; Rauschboden der Proben −45 dB (Ursache „kratzig“: abgetrennter KI-Gesang + Oktavsprung) |
| Aufnahmeprüfung eigene Stimme | ok | Gesang 4,9 Min. (166 Hz, −70 dB Rauschen), Sprache 11,3 Min. (102 Hz, −78 dB), keine Übersteuerung |

## 5. Fehler und Behebungen

1. Automatisch-Patch: Wortgrenzen `\b` beim Heredoc verloren, `os`/`KATALOG` fehlten → Block mit Edit neu gesetzt.
2. Klangrezepte übersteuerten (Test prüfte QC zunächst nicht) → Test verlangt jetzt QC; Verstärker am Kettenende mit gestuftem Pegel (50/20/8,74), Controller-Verweise aus Demo-Projekten entfernt; „pulsierend“ mit anderem Preset.
3. Genre-Leads zu ähnlich (gleiches Preset bei Symphonic/Cinematic; Trap Metal nah an drei anderen) → Presets getauscht, bis jedes Paar die Schwelle überschreitet.
4. Rückfall-Genre griff auch außerhalb der Serie und hätte Nutzerstile überschrieben (Regression S03) → nur noch in der Serie.
5. **Vorfall:** Ein Testlauf schrieb zwei Testrezepte in den echten Ordner `_gelernt` der Nutzer-Wissensbank → sofort entfernt (in den Arbeitsordner verschoben), Test leitet jetzt um, W0 prüft Bitgleichheit.
6. Rezeptauswahl traf „Street Rebellion“ statt „Tribal Uprising“ → Volltext mitgewichtet, Wortstämme.
7. Applio Feld 14 = 0 (siehe oben).
8. Aufnahmeprüfung erkannte keine doppelt exportierten Dateien → ST06 ergänzt (Selbsttest 99,9 %, verschiedene Aufnahmen 7,6 %).
9. Training brach bei `extract` ab (diese Applio-Version verlangt `--include_mutes`) → ergänzt; `--fortsetzen` führt ein abgebrochenes Training ab dem fehlgeschlagenen Schritt weiter (TR04 ohne Vorstand).

## 5a. Eigenes Stimmmodell – Ergebnis

| Schritt | Dauer | Ergebnis |
|---|---|---|
| Aufnahmen | – | Gesang 4,9 Min. (166 Hz), Sprache 11,3 Min. (102 Hz), 19:36 Min. Audio gesamt, Rauschboden −70/−78 dB |
| preprocess / extract | 21 s / 58 s | 469 Abschnitte, rmvpe + contentvec |
| train | 3116 s (52 Min.) | 200 Epochen, ca. 15 s/Epoche (RTX 4090); niedrigster Generator-Verlust 21,341 bei Epoche 115; Übertrainings-Erkennung löste nicht aus |
| index | 9 s | `Eigene_Stimme_v1.index` |
| Probe `/studio/applio/auto` | 25 s | Modell 116 Hz, Quelle (KI-Gesang „Wind der Ewigkeit“) 593 Hz → −12 (rechnerisch −28, begrenzt); 3 Proben ohne Übersteuerung, Schärfe 0,0042–0,0051 |

Einschränkung: Die Quelle ist ein sehr hoher KI-Gesang; die Umwandlung um eine Oktave bleibt ein Kompromiss. Bessere Quellen in S3: tiefer generierter Gesang (Tags „male vocals, baritone“) oder Qwen-TTS in Nutzertonlage, dann Applio mit kleiner Verschiebung.

### 5a-2. Nutzerurteil und Nachbesserung (23:05–23:35)

- Urteil: 3–8 s gut; Anfang unverständlich; ab 8 s „lallt wie besoffen“ und kratzt – bei jeder Variante. Nutzer bestätigt nach Vergleich: **die KI-Vorlage lallt bereits**.
- Messung: Anfang der alten Probe nur 10–16 % echter Gesang (Ausschnitt nach Lautstärke gewählt = eigener Auswahlfehler).
- Behebung 1: `applio_auto.gesang_stelle` – Fenster mit meistem echtem Gesang (stimmhaft UND laut UND f0 < 950 Hz, Ränder doppelt gewichtet). Erster Versuch ohne Lautstärke-Schwelle wählte eine fast stille Rauschstelle (1000 Hz, rms 0,0009) → Schwelle ergänzt; neues Fenster ab 48 s, 77–85 % Gesang.
- Behebung 2: Ziel-Tonlage aus der Gesangsaufnahme (`stimmprofil.json`, 166 Hz statt 116 Hz Mischwert); `stimme_trainieren` schreibt das Profil künftig automatisch.
- Verschiebung: -12 → 187–235 Hz (über Nutzerbereich 112–207), -18 → 132–165 Hz; Nutzerwahl „Mitte“ → Standardgrenze ±15 (`max_halbtoene`), `zusatz` übersteuert einzelne Applio-Werte (AA04 bei unbekanntem Schlüssel).
- Hänger bei ~6,7 s: in der Vorlage Tonsprung auf 550–900 Hz + 0,1 s Lücke → Modell setzt aus. Ursache Vorlage, Variante D (Tonhöhen-Glättung) als Versuch.
- Eigener Fehler: Ein Prüfskript überschrieb eine Probe mit der Vorlage (Pfadtrenner); neu erzeugt, Ordner gekennzeichnet.
- 4 Vergleichsproben (-15): A Standard 200e, B Epoche 125, C protect/index 0,5, D f0-Glättung 0,4 – Einstellungen je Auftrag nachgeprüft. **Nutzerentscheidung: A Standard** (neueste Epoche, -15, „natürlich“) – als Standard eingetragen (nur noch eine Probe je Lauf).
- Einschätzung Verständlichkeit: Mehr Epochen helfen kaum (niedrigster Verlust bei Epoche 115 von 200); mehr klar gesungene Aufnahmen (v2) und eine saubere Gesangsvorlage (S3) sind die Hebel.

## 5b. Neue Klangrezepte automatisch (Nutzerwunsch 11.12.)

Die Wissensbank wird bei jedem Komponisten-Aufruf neu gelesen (alle `*.md`, auch Unterordner), ohne Neustart. Nachweis: Die vom Nutzer neu abgelegte Datei „HIP-HOP, RAP UND URBAN MUSIC.md“ wurde ohne Änderung erkannt (39 Rezepte, gesamt 62). Neu: `komponist_wissen.ueberblick()` meldet Dateien ohne erkanntes Rezept (Überschrift muss `## KR-123 – NAME` lauten) und doppelte Nummern; Stand: keine. komponist_wissen_test 16/16 danach.

Einstiegspunkt bei Sitzungsabbruch: `Musik_Pipeline\FORTSETZUNG.md`.

## 6. Ehrliche Einschränkungen

- Klangabstand misst Veränderung, nicht Qualität; ob es gut klingt, entscheidet nur der Nutzer.
- Die neuen Komponistenregeln (Übergänge, Überraschungen, natürliche Stimmen) sind noch **nicht live gehört**; ACE-Step setzt Tags nur teilweise um.
- Bei „schlecht“ wird der ganze Song neu gemacht; ein „nur Musik neu, Text behalten“ fehlt noch (S3).
- Wird eine umgestaltete LMMS-Spur später mit `instrument_aendern` neu gespielt, fällt sie auf den SoundFont zurück.
- Applio: Für Frauenstimmen ist kein weibliches Modell vorhanden; große Tonhöhensprünge klingen künstlich.
- Die Live-Serie lief im Testordner; eine Nutzerbewertung wurde dort bewusst nicht gespeichert.

## 7. Nächste Schritte (Entscheidung beim Nutzer)

1. Eigenes Stimmmodell fertig trainieren → Probe „Wind der Ewigkeit“ in eigener Stimme → Nutzer hört.
2. S3 Hybridproduktion: ACE-Step → Trennen → LMMS-Schichten im Genre-Klang → MOSS-SFX → Stimme (Qwen-TTS/eigenes Applio-Modell) → Mix/Master; Stimmenauswahl im Ablauf fragen; „Text behalten, Musik neu“.
3. Später: weitere Aufnahmen des Nutzers (Mundeffekte, Schreie, Kehlgesang, besondere Töne) → Stimmmodell v2 und eigene SFX-Bibliothek.
4. Browserabnahme durch den Nutzer: Briefing → „Serie starten“ → „Serienstand“ → Bewertung mit Aspekten.
