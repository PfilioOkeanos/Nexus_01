# Bauplan – APORIA-Songproduktion: Serie, Lernen durch Bewertung, LMMS + KI gemeinsam

**Stand:** 11.12.2026 · **Grundlage:** `MUSIKKETTE_CHATGEDAECHTNIS_BERICHT_2026-12-11.md` (Commit 430298b) · **Rahmen:** Masterplan NEXUS V3.2 (AP16/AP17/AP27) und Planungsentwurf „Masterplan LMMS-Steuerung 2.0“ (07.12., 8 Phasen, 40 AP).

Dieser Plan setzt **Ausschnitte** aus LMMS 2.0 um, mit dessen AP-Nummern, und baut keine zweite Pipeline.

## Nutzerentscheidungen (11.12.2026, Dialog)

| Frage | Entscheidung |
|---|---|
| Ablauf | Hintergrundauftrag. Stopp, Fortsetzen und Stand per Chat; die Serie läuft auch bei geschlossenem Browser. |
| Ablage | `E:\AI Programms\Musik_Pipeline\06_Ausgabe\APORIA_Songs\<Gruppe>\<Spezies> – <Titel>\`. Der Titel kommt aus der Überschrift des Liedtexts. |
| Mängel | Nachbessern, dann einen zweiten Durchlauf. Scheitert auch der, wird daraus gelernt. Das System **fragt den Nutzer** und **schlägt Lösungen vor**. Die Serie wartet so lange. |
| Lernen | Der Nutzer bewertet. **Was er gut findet, wird automatisch dauerhaft gespeichert. Was er schlecht findet, wird überarbeitet oder ersetzt.** |
| Klang | LMMS, ACE-Step, Applio, Qwen-TTS und MOSS arbeiten **an einem gemeinsamen Stück**, nicht mehr entweder/oder. Der Agent bekommt mehr LMMS-Wissen und eine genauere Steuerung, auch für starke Klangveränderungen. |

## Ist-Stand (geprüft 11.12.)

- Die Song-Kette Rechercheur → Songwriter → Prüfer + Code-Prüfung → Komponist → `musik_erzeugen` ist getestet (47/47).
- Musik-API 8770:
  - `/musik` (ACE-Step 1.5), `/sfx` (MOSS-SFX v2), `/stimme` (Qwen3-TTS)
  - `/trennen` (Demucs), `/analyse`, `/anpassen` (Rubber Band), `/bearbeiten`
  - `/studio/*`: Mehrspurprojekt, LMMS-Komposition, Veredeln, Bewertungen und Lernstand.
  - Applio über das Werkzeug `applio_stimme_umwandeln`.
- **LMMS 1.2.2:** 14 native Instrumente, 182 Presets (TripleOscillator 72, ZynAddSubFX 29, OpulenZ 15, BitInvader 14, Kicker 10 …) und 118 LADSPA-Bibliotheken (calf, caps, swh u. a.).
- **Engpass:** `lmms_project.midi_import` setzt **jede** Spur auf `sf2player` mit GeneralUser GS. Daraus entstehen die immer gleichen Standardtöne. Native Synthesizer und Effekte werden nicht genutzt.
- Lernbuch (`NEXUS\lernbuch.py`): `vorschlagen`, `freigeben(bestaetigt_um)`, `korrekturen_fuer`. Fehlerbuch: `erfassen`.

## Bausteine

### S1 – Songserie (Hintergrundauftrag)

- **Ablaufsteuerung `Agenten\songserie.py`.** Sie läuft mit der Python aus `OpenWebUI\app\.venv` als eigener Prozess und benutzt **die vorhandene Song-Kette** (`Pipe().pipe` mit `netz.serie`). Sie kennt die Befehle `starten`, `fortsetzen`, `stoppen` und `stand`.
- **Zustand:** `APORIA_Songs\serie.json`. Darin stehen Auftrag, Spezies mit Status, Register der produzierten Songs, Serienhinweise und eine offene Entscheidung. Dazu kommen die Sperrdatei `serie.lock` (ein Lauf zur Zeit) und die Stoppdatei `STOP`. Ein Stopp wirkt nach dem laufenden Schritt.
- **Spezies:** die Ordner unter `Info_material\Alle_spezies_daten\<Gruppe>\<Spezies>` (68). Sie werden nur gelesen; `Spezies_hauptgruppen` ist ausgenommen.
- **Je Spezies:**
  - Kette mit bis zu **2 Nachbesserungen**.
  - Hinweise an Songwriter, Komponist und Prüfer: das Register schon produzierter Songs (Titel, Stil, Refrainzeile, BPM) zur Abgrenzung, die Serienhinweise und die freigegebenen Lernbuch-Korrekturen.
- **Ordnerinhalt:** `liedtext.md` (mit Titel), `musikprompt_de.md` (deutscher Generierungsprompt + englische Tags), `komposition.json`, `pruefbericht.md`, `dossier.md` und `<Titel>.wav`.
- **Bei MÄNGEL nach 2 Nachbesserungen:**
  - Ordnerzusatz `_nicht_vertont`.
  - Eintrag ins Fehlerbuch.
  - Status `wartet_auf_entscheidung` mit **Lösungsvorschlägen**. Der Code leitet sie aus den Mängelarten ab: dritter Versuch mit Zeilenliste, Vorgabe für diese Spezies lockern, Rechercheur mit anderem Thema, überspringen.
  - Die Serie pausiert.
- **Chat:** Ein neues Werkzeug `songserie` in `nexus_steuerung` mit den Aktionen `starten`, `stand`, `stoppen`, `fortsetzen`, `entscheiden` und `bewerten`.
  - „Automatisch“ erkennt einen Songauftrag für „eine Spezies“ **ohne** genannte Spezies als Serienauftrag. Es zeigt den Plan (Anzahl, Ablage, Dauer) und startet erst nach dem „ja“ des Nutzers.
- **Bewertung = Lernen:**
  - `bewerten` wird nur angenommen, wenn die **letzte Nutzernachricht** selbst Spezies und Urteil enthält. So kann kein Modell eine Bewertung simulieren.
  - **gut:** Lernbuch L2 „gelungen“ (Stil, Refrainidee, Aufbau) → `freigeben(bestaetigt_um=Zeit der Nutzernachricht)`. Ab dann gilt es dauerhaft.
  - **schlecht:** Die Begründung des Nutzers wird L1 (ebenfalls vom Nutzer bestätigt). Die Spezies wird neu eingereiht und **überarbeitet**; die alte Fassung kommt nach `_ersetzt`.
- **Fehlercodes:** SE01 Serie läuft schon, SE02 keine Serie, SE03 Auftrag fehlt, SE04 Bewertung ohne Nutzerbeleg, SE05 unbekannte Spezies, SE06 Entscheidung ungültig, SE07 Pipe-Fehler (die Spezies wird als Fehler markiert, die Serie läuft weiter), SE08 Ablage nicht schreibbar.

### S2 – LMMS-Klangsteuerung (LMMS 2.0: AP02, AP04, AP11/AP12-Ausschnitt, AP18-Ausschnitt, AP19-Ausschnitt)

- **AP02 Inventar** `lmms_inventar.py`: Instrumente, Presets, Effekte (native und LADSPA) als JSON. Die **Parameter werden aus den Preset-Dateien gelesen**, mit Name und beobachtetem Wertebereich. Es gibt keine erfundenen Parameter (Regel 08).
- **AP04 Registry:** Wertevalidierung. Nicht belegte Parameter bleiben gesperrt.
- **AP11/AP12:** Spuren können statt `sf2player` einen nativen Synthesizer bekommen, also Preset + Parameteränderungen (TripleOscillator, ZynAddSubFX, Monstro, Kicker, BitInvader, Organic, LB302), dazu eine **Effektkette** je Spur (z. B. Bitcrush, Waveshaper, Dual-Filter, Flanger, Delay, ReverbSC, LADSPA-Pitchshift oder Verzerrung).
- **Nachweis „starke Veränderung“:** rendern, dann den Spektralabstand zum Ausgangsklang messen. Liegt er unter dem Schwellwert, ist der Test nicht bestanden.
- **AP19 Wissen:** Aus der Registry wird eine Wissensdatei „LMMS-Wissen“ erzeugt (was jedes Instrument und jeder Effekt klanglich tut, Parameter, Presets, Rezepte). Sie geht in den Systemtext des Produzenten und ins Wissen KI-Zentrale. Die Werkzeugbeschreibung von `musik_sound` wird erweitert.

### S3 – Gemeinsame Produktion (ein Stück aus allen Engines)

- **Neuer Agent `aporia-produzent`** (Klangdesigner, Rolle `team.produzent`). Er setzt Komposition und Dossier in einen **Produktionsplan** (JSON) um: Signaturinstrument der Spezies (LMMS-Synth + Effekte aus der Registry), Bass-Drops und Impacts, MOSS-SFX an Übergängen, gesprochene oder geflüsterte Passagen (Qwen-TTS, optional Applio-Charakterstimme) und Mischanweisungen.
- **Studio-Endpunkt `/studio/produzieren`** (erweitert das vorhandene Studio):
  1. ACE-Step erzeugt den Song mit Gesang.
  2. `/analyse` liefert BPM und Taktraster, `/trennen` die Stems.
  3. LMMS-Schichten werden im BPM des Songs erzeugt und gerendert.
  4. MOSS-SFX und TTS-Spuren kommen dazu.
  5. Alles landet als Spuren in **einem** Studio-Projekt; Mischung mit Ducking, dann Mastering (`studio_klang`).
  6. Ergebnis: Mix-WAV, editierbares LMMS-Projekt, Stems und Plan.
- **Prüfung:** Jede Engine meldet einen Nachweis (Datei vorhanden, nicht still, Länge). Fällt eine Engine aus, wird sie ehrlich als ausgelassen ausgewiesen, und das Stück entsteht ohne diese Schicht.
- Die Serie (S1) nutzt S3 statt nur `musik_erzeugen`, sobald S3 getestet ist.

## Testtabelle (Auszug, je Baustein vollständig im Test)

| Nr. | Fall | Erwartung |
|---|---|---|
| T1 | Serie starten, 2 Spezies (nachgebildete Kette) | 2 Ordner `<Spezies> – <Titel>`, Register mit 2 Einträgen |
| T2 | Zweiter Start, während eine Serie läuft | SE01 |
| T3 | STOP-Datei während Spezies 1 | Spezies 1 wird fertig, Status `gestoppt`, `fortsetzen` macht mit Spezies 2 weiter |
| T4 | MÄNGEL nach 2 Nachbesserungen | `_nicht_vertont`, Status `wartet_auf_entscheidung`, Vorschläge ≥ 2, Fehlerbuch-Eintrag |
| T5 | `bewerten gut`, ohne dass die Nutzernachricht es enthält | SE04, kein Lernbuch-Eintrag |
| T6 | `bewerten gut` mit Beleg | L2 freigegeben; `korrekturen_fuer` liefert den Eintrag beim nächsten Songwriter-Auftrag |
| T7 | `bewerten schlecht` mit Grund | L1 freigegeben, Spezies `ueberarbeiten`, alte Fassung nach `_ersetzt` |
| T8 | Titel mit `\ / : * ? " < > \|` oder leer | gültiger Ordnername bzw. Spezies als Titel |
| T9 | Pipe wirft eine Ausnahme | SE07, Spezies `fehler`, Serie läuft weiter |
| T10 | Geheimnis im Bewertungsgrund | E03, nichts gespeichert |
| T11 | LMMS-Spur mit TripleOscillator + Bitcrush rendern | nicht still; Spektralabstand zu sf2 über dem Schwellwert |
| T12 | Unbekannter Parameter oder Wert außerhalb des Bereichs | abgelehnt (Registry) |
| T13 | Produktion: eine Engine fällt aus | Stück ohne diese Schicht, im Bericht ausgewiesen |

## Reihenfolge

S1 → Bericht → S2 → Bericht → S3 → Bericht → Serie mit S3. Nach jedem Baustein: Abschlussbericht und Push nach Nexus_01.
