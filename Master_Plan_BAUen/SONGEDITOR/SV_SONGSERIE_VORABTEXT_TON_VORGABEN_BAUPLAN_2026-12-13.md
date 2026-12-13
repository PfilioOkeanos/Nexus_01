# Plan SV: Songserie & Open WebUI – Vorab-Liedtexte, zuverlässige Ton-Generierung bei Folgeaufträgen und Übernahme von „Eingreifen“-Vorgaben

Datum: 13.12.2026  
Zielpfad im Planungs-Repository: `Master_Plan_BAUen/SONGEDITOR/SV_SONGSERIE_VORABTEXT_TON_VORGABEN_BAUPLAN_2026-12-13.md`

---

## Context
Im laufenden Betrieb von **APORIA Songserie** (`SongserieSteuerung.exe` → `songserie_steuerung.py` / `songserie_hud.html` / `songserie.py`) in Verbindung mit **Open WebUI** (`auto_modell_pipe.py`, `aporia_team_pipe.py`, `musik_tool.py`, `musik_api.py`) sind drei zusammenhängende Probleme aufgetreten:

1. **Songtexte vor der Generierung einfügen und nutzen:** Eigene Songtexte lassen sich derzeit praktisch erst nach der Erstellung in der Nachbearbeitung („Songtext“-Reiter / Werkbank) komfortabel einfügen; ein verlässlicher, direkt sichtbarer Weg *vor* dem Produktionsstart (sowohl im Editor/Steuerfenster als auch im Open-WebUI-Chat) fehlt bzw. scheitert an engen Erkennungsgrenzen.
2. **Folgeaufträge häufig ohne Ton:** Sowohl bei Folgesongs innerhalb einer Serie als auch bei Folgeaufträgen im Open-WebUI-Chat bleibt die Audio-Generierung regelmäßig aus oder bricht ohne verwertbare Audiodatei ab.
3. **„Eingreifen“-Einstellungen bei mehreren Aufträgen:** Bei Serien-/Stapel- oder Mehrfachaufträgen werden unter „Eingreifen“ gesetzte Vorgaben nicht vollständig auf nachfolgende Lieder und Aufträge übernommen.

**Architektur-Hinweis (abgeglichen mit dem Stand vom 13.12.2026):**
- `Launcher/SongserieSteuerung.exe` (`hud_exe/songserie_fenster.py`, Stand 12.12.2026) ist ein reines WebView2-Fenster auf `http://127.0.0.1:8790/` und lädt `songserie_steuerung.py` beim Start automatisch neu, sobald sich Server-/UI-Dateien ändern. Ein Neubau der `.exe` ist nur bei Änderungen an `songserie_fenster.py` nötig.
- Die aktiven Pipe- und Tool-Dateien liegen unter `VERwaltungs_Zentrale/KI_Daten/Agenten/` und müssen nach Umsetzung auch wieder in die Open-WebUI-Datenbank eingespielt und am laufenden Steuerdienst (`8790`) neu geladen werden.

---

## Befunde (im Code und in Live-Logs vom 13.12.2026 nachgewiesen)

### 1. Vorab-Liedtexte vor der Generierung
| Nr. | Befund | Fundstelle |
|---|---|---|
| B1.1 | **Versteckte Vorab-Funktion im Steuerfenster:** `songserie.py` (`liedtext_vorab`), `songserie_steuerung.py` (`songtext`) und `songserie_hud.html` (`#st-vorab`) kennen zwar `liedtext_nutzer`, aber im Reiter „Songtext“ erscheint ohne laufenden Entwurf nur `SF09: Gerade entsteht kein Songtext – wähle eine Spezies`. Es gibt im Reiter „Songtext“ weder ein Song-/Auftrags-Auswahlfeld noch eine direkte Eingabe beim Anlegen eines Auftrags („Aufträge → Neuer Auftrag“). | `Agenten/songserie_steuerung.py` Z. 528–550; `Agenten/songserie_hud.html` Z. 333–404, 1210–1258 |
| B1.2 | **Einmalige Löschung beim Serienlauf:** In `songserie.py` (`ein_song`/`_lauf`, Z. 1786–1789) wird `s["liedtext_nutzer"]` nach erfolgreicher Vertonung gelöscht (`s.pop("liedtext_nutzer")`). Bei „Neu machen“ geht der Vorab-Text verloren; bei mehreren Liedern eines freien Auftrags gibt es beim Anlegen kein Feld pro Song/Vorabtext. | `Agenten/songserie.py` Z. 1786–1789; `Agenten/musikauftraege.py` Z. 418–479 |
| B1.3 | **Enge Erkennung im Open-WebUI-Chat:** `eigener_liedtext()` erfordert zwingend ein Vorsatzwort aus `LT_BENUTZE_RE` *vor* dem ersten Tag, mindestens zwei englische/feste `[abschnitt]`-Tags aus `LT_ABSCHNITT_RE` und ≥ 80 Zeichen. Fügt der Nutzer einen freien Liedtext ohne diese exakte Struktur ein (z. B. nur mit Überschriften, nur mit `[Refrain]`, ohne Tags oder nach einem Doppelpunkt/Zitat), greift `eigener_liedtext()` nicht – der Songwriter schreibt den Text neu. Bei `song_aufteilung` wird `eigener_liedtext()` außerdem nur bei `len(rest) == 1` geprüft. | `Agenten/auto_modell_pipe.py` Z. 965–1006, 2032–2037 |

### 2. Folgeaufträge ohne Ton (Live-Befunde vom 13.12.2026)
| Nr. | Befund | Fundstelle / Beleg |
|---|---|---|
| B2.1 | **Hauptursache: `M5 kein gültiges JSON` verwirft valide Kompositionen (0 % Ton):** Im Live-Lauf `aporia spezies digitaliden variationen` scheiterte das Folgelied `Digitaliden 02` (`serie.json` → `SE09 Vertonung fehlgeschlagen: Komposition fehlt – Klangstil ergänzen`, `komposition.json` nur 2 Bytes). Im Auftragsbuch (`2026-12-13_093126.md`) lieferte `aporia-komponist` in Versuch 1 und Versuch 2 valides JSON mit `"rezept": "KR-046"`, `"genre": "industrial_techno+symphonic_metal"`, `"bpm": 140`, `"sekunden": 180` – aber **`"stil"` war ein JSON-Array `["industrial", "synthwave", ...]` statt eines Strings**. `_komposition()` prüft strikt `isinstance(k.get("stil"), str)` (Z. 172) und verwirft alles. Weitere Live-Ausfälle heute (`2026-12-13_002918.md`, `054609.md`, `055548.md`) zeigten JSON mit `"genre"`/`"rezept"`/`"tempo"` ohne Top-Level-`"stil"` oder verschachtelte Strukturen. | `Agenten/aporia_team_pipe.py` Z. 162–191, 1765–1786; `Auftragsbuch/2026-12-13_093126.md`, `002918.md`, `054609.md`, `055548.md` |
| B2.2 | **Kein Modell- oder Code-Fallback bei `M5`:** Schlägt das JSON-Parsing (`M5`) in beiden Versuchen fehl, wird weder `ERSATZMODELLE` (`qwen2.5-coder:14b`) aufgerufen (da kein HTTP-Fehler geworfen wird) noch greift ein deterministischer Rückfall aus `serie["vorgaben"]`, erkannten Klangwünschen oder `komponist_wissen.serien_vorschlag()`. Schritt 5 (`musik_erzeugen`) wird komplett übersprungen. Zudem sendet Versuch 2 („Reparatur M5“) weiterhin den vollen, langen `k_auftrag` vor der kurzen JSON-Anweisung. | `Agenten/aporia_team_pipe.py` Z. 799–808, 1004–1031, 1766–1881 |
| B2.3 | **Chat-Folgeaufträge (`_song_fortsetzen`) entladen Ollama nicht:** Anders als `_song()` (Z. 1848) ruft `_song_fortsetzen()` (Z. 1906–1962) vor `musik_erzeugen()` **kein `_ollama_entladen()`** auf. Bleiben 14B/32B-Modelle im VRAM, schlägt ACE-Step mit Speichermangel fehl (`SF04`, kein Ton). War der vorherige Entwurf im Chat durch `M5` ohne Komposition, scheitert „vertone den song“ mit `SF01`. | `Agenten/aporia_team_pipe.py` Z. 95–117, 1847–1849, 1906–1946 |
| B2.4 | **Kein technischer Retry & fehlende Stille-Prüfung bei Direktaufrufen:** In `musik_tool._erzeugen` führt ein einzelner `RuntimeError` (z. B. Verbindungsabbruch nach 9-Minuten-Leerlauf oder Kaltstart-Timeout) sofort zum Abbruch ohne Wiederholung; `musik_tool._ruf` hat `timeout=900`, während `ACE.erzeugen` bis `3600 s` wartet. `songserie._musik_api_erzeugen()` (Neu-Vertonung) ruft `/musik` direkt auf, ohne `/studio/erfassen` (Audio-QC auf Stille/Clipping) zu prüfen; `songserie.py` wiederholt fehlerhafte Songs nur im Nachtbetrieb, nicht bei einem einmaligen technischen API-Ausfall tagsüber. | `Agenten/musik_tool.py` Z. 126, 421–442; `Agenten/songserie.py` Z. 1440–1460, 1734–1742; `Musik_Pipeline/04_Skripte/studio.py` Z. 934–947 |

### 3. „Eingreifen“-Einstellungen bei mehreren Aufträgen / Liedern
| Nr. | Befund | Fundstelle |
|---|---|---|
| B3.1 | **Auftragswechsel im Stapel löscht fast alle „Alle folgenden Songs“-Vorgaben:** In `songserie.lauf()` werden beim Wechsel zum nächsten Auftrag (`folge`) ausschließlich `vorgaben_alle.zufall` und `vorgaben_alle.stimme` übertragen. Alle anderen Felder aus „Eingreifen“ (`stil`, `rezept`, `genre`, `bausteine`, `sekunden`, `bpm`, `textplan`, `wechsel`), `vorgaben_alle.regeln` sowie `nachtbetrieb`, `text_halt` und `text_halt_minuten` werden **nicht** in den Folgeauftrag übernommen. | `Agenten/songserie.py` Z. 1689–1700 |
| B3.2 | **Kein stapel-/auswahlweites „Eingreifen“ und veralteter HUD-Formularstand:** „Eingreifen“ schreibt über `songserie_steuerung.aendern()` nur in die `serie.json` des aktuell aktiven Auftrags (`ss.AUSGABE`). Bereits angelegte Folgeaufträge oder eine markierte Warteschlange erhalten laufende Änderungen nicht. Im HUD (`songserie_hud.html`) wird `vorgabenInsFormular()` nur bei `ersterStand` aufgerufen – wechselt der aktive Auftrag automatisch im Hintergrund, bleiben alte Formularwerte stehen. | `Agenten/songserie_steuerung.py` Z. 436–451; `Agenten/songserie_hud.html` Z. 596, 709–723, 755–763, 816 |
| B3.3 | **Überschreibungsfehler zwischen `vorgaben_naechster`, `vorgaben_alle` und `zufallsplan`:** (1) `feste_vorgaben()` nutzt für `textplan`/`wechsel` `eigen.get(feld, alle.get(feld))` statt `or`, sodass ein leerer String in `vorgaben_naechster` eine gültige `vorgaben_alle`-Vorgabe blockiert. (2) Bei aktivem `zufall >= 0` überschreibt `dict(eigen, **plan)` in `_lauf()` (Z. 1777) auch manuell in `vorgaben_alle` festgelegte `genre`/`rezept`/`bausteine`/`textplan`/`wechsel`, da `eigen` vorher nur aus `vorgaben_naechster` befüllt wurde. (3) `_vorgaben_anwenden()` verwirft bei gesetztem `vorgaben["stil"]` ohne `klang_quelle` den Komponisten-Stil (`rest = []`) statt ihn zu ergänzen. | `Agenten/songserie.py` Z. 1310–1328, 1761–1778; `Agenten/aporia_team_pipe.py` Z. 339–362 |

---

## Bausteine zur Umsetzung

### Baustein SV1: Songtexte vor der Generierung (Steuerfenster + Open WebUI)
**Ziel:** Eigene Liedtexte lassen sich jederzeit **vor** Produktionsbeginn (bei Auftragsanlage, im Songtext-Reiter für beliebige offene Songs/Aufträge und direkt im Chat) einfügen, prüfen und zuverlässig übernehmen.

1. **Steuerfenster – Reiter „Aufträge → Neuer Auftrag“ (`songserie_hud.html`, `songserie_steuerung.py`, `musikauftraege.py`):**
   - Optionales aufklappbares Feld **„Eigener Liedtext (vorab, optional)“** beim Anlegen neuer Aufträge (für Einzel- oder Seriensongs; bei mehreren Titeln Zuordnung auf Song 1 oder je Titel bzw. Vorab-Speicherung direkt in `serie.json` unter `liedtext_nutzer` + `titel_nutzer`).
   - Im Tab „Songtext“ ein **Auswahlfeld (Auftrag + offener/fertiger Song)** direkt neben „Laufender Song“, sodass jeder offene Song jedes angelegten Auftrags ohne Umweg über den Reiter „Spezies“ ausgewählt und vorab mit einem Text versehen werden kann.
   - Option / Kennzeichnung, ob bei „Neu machen“ ein vorhandener Nutzertext erhalten bleiben soll (`liedtext_nutzer_behalten`), statt ihn still zu verwerfen.
2. **Open WebUI – Robustere Erkennung eigener Vorab-Texte (`auto_modell_pipe.py`, `aporia_team_pipe.py`):**
   - `eigener_liedtext(text)` erweitern:
     - Erkennung auch bei nur **einem** Abschnitts-Tag (z. B. `[Refrain]` / `[Strophe 1]`) oder bei klar mehrzeiligen Strophen/Versen nach eindeutiger Nutzer-Einleitung (`hier ist mein songtext:`, `vertone diesen text:`, `nutze folgenden text`, Code-/Zitatblock nach Songtext-Bitte), ohne strikte Pflicht auf englische Tag-Namen.
     - Bei `song_aufteilung` auch für mehrere Rest-Spezies oder gezielte Zuordnung per Spezies-Abschnitt unterstützen.
   - In `aporia_team_pipe._song()`: Wenn `liedtext_nutzer` vorhanden ist, bleibt Songwriter + Text-Prüfer wie bisher übersprungen (`BESTANDEN (Nutzertext)`), der Text wird sauber normalisiert (Abschnittsmarken erhalten, nur Regieklammern bereinigt) und direkt an Komponist + Vertonung übergeben.
- **Fehlercodes:** `SV10` Vorab-Text zu lang (> `LIEDTEXT_MAX`) · `SV11` Song/Auftrag für Vorab-Text nicht gefunden · `SV12` Vorab-Text enthält nach Regie-Entfernung keinen singbaren Text.

### Baustein SV2: Dauerhaft zuverlässige Ton-Generierung bei Folgeaufträgen
**Ziel:** Kein Song und kein Folgeauftrag fällt mehr still oder wegen JSON-/VRAM-/Timeout-Problemen ohne Ton aus.

1. **Tolerantes JSON-Parsing + Reparatur-Prompt in `aporia_team_pipe.py` (`_komposition`, `_song`):**
   - `_komposition(roh)` akzeptiert und normalisiert abwärtskompatibel alle realen Komponist-Ausgaben:
     - `stil` als `str` **oder** `list[str]` (wird per `", ".join(...)` normalisiert).
     - Aliase wie `tempo` → `bpm`, `laenge` / `länge` / `duration` (inkl. `"3:30"` → `210` s) → `sekunden`, `title` → `titel`, sowie flache oder leicht verschachtelte Objekte (`song`/`music` + `genres`/`rezept`), sofern verwertbare Musikdaten (`stil`, `rezept`, `genre` oder `klangbausteine`) vorliegen.
     - Fehlt `stil`, sind aber `rezept` oder `genre` gültig vorhanden, wird `stil` deterministisch aus `komponist_wissen.rezept()` / `genre_bibliothek` aufgebaut statt `None` zurückzugeben.
   - **Versuch 2 („Reparatur M5“) verkürzen:** Statt den gesamten langen `k_auftrag` zu wiederholen, erhält der Komponist nur den knappen Reparatur-Auftrag (Auftragskurzform + feste Vorgaben + Schema-Beispiel + `temperature=0.1` / `format="json"` soweit unterstützt).
   - **Ersatzmodell + deterministischer Letzt-Rückfall (Garantie auf Vertonbarkeit):**
     - Scheitert der Haupt-Komponist (`aporia-komponist`) mit `M5`, wird automatisch `qwen2.5-coder:14b` (aus `ERSATZMODELLE`) für die reine JSON-Erstellung aufgerufen und im Auftragsbuch/Herkunft protokolliert.
     - Schlägt auch das fehl, erzeugt `_komposition_rueckfall(vorgaben, klang_wuensche, text, genutzt)` eine vollständige, gültige Komposition deterministisch aus Nutzer-Vorgaben, erkannten Klangwünschen oder `komponist_wissen.serien_vorschlag()` (inkl. Vermerk im Auftragsbuch), sodass ein geprüfter Song **immer** eine gültige Komposition und damit Ton erhält.
2. **Chat-Folgeaufträge & VRAM-Schutz (`aporia_team_pipe._song_fortsetzen`):**
   - Vor `musik_erzeugen()` in `_song_fortsetzen()` zwingend `await asyncio.to_thread(_ollama_entladen)` ausführen (genau wie in `_song()`).
   - Falls im Chat vorher nur ein Text ohne gültige Komposition vorlag (`M5`), bei „vertone den song“ über `_komposition_rueckfall(...)` aus den vorhandenen Chat-Vorgaben/Klangwünschen trotzdem eine gültige Komposition bauen, statt `SF01` zu werfen.
3. **Robuste Musik-API-Aufrufe, Audio-QC & automatische Wiederholung (`musik_tool.py`, `songserie.py`, `musik_api.py`):**
   - In `musik_tool._erzeugen()`: Bei vorübergehendem `RuntimeError` (z. B. Verbindungsabbruch, `WinError 10061`, Port-/Start-Race nach 9-Minuten-Leerlauf, kurzes HTTP 500/503/504) einmalig kontrolliert neu versuchen (inkl. `_api_starten()`-Check und `ACE`-Neustart bei hängendem Worker), Timeout für `/musik` an ACE-Step angleichen (z. B. `1800 s`).
   - In `songserie._musik_api_erzeugen()`: Nach `/musik` ebenfalls `/studio/erfassen` (Audio-QC auf leere/stille/defekte WAV) ausführen; bei stiller oder defekter Datei genau 1× neu erzeugen.
   - In `songserie._lauf()`: Bei rein technischem Vertonungsfehler (`SE09`/`SE10`) auch tagsüber bis zu 1 automatischen Wiederholungsversuch nach VRAM-Entladung + API-Neustartprüfung zulassen, bevor der Song als `fehler` markiert wird.
- **Fehlercodes:** `SV20` JSON-Normalisierung aktiv (Protokollhinweis) · `SV21` Komponist-Ersatzmodell (`M5`-Fallback) · `SV22` deterministische Rückfall-Komposition genutzt · `SV23` Audio-QC Stille/Fehler bei Wiederholung behoben.

### Baustein SV3: Vollständige Übernahme von „Eingreifen“-Einstellungen über mehrere Lieder & Aufträge
**Ziel:** Alle unter „Eingreifen“, „Regeln“ und „Einstellungen“ gesetzten Vorgaben wirken zuverlässig auf alle folgenden Lieder und über alle folgenden Aufträge eines Stapels/einer Auswahl hinweg.

1. **Vollständige Übergabe beim Auftragswechsel (`songserie.py`, `musikauftraege.py`):**
   - In `songserie.lauf()` (Z. 1690–1700) beim Wechsel auf den nächsten Auftrag `folge` **alle** relevanten `vorgaben_alle`-Felder übertragen (`stil`, `rezept`, `genre`, `bausteine`, `sekunden`, `bpm`, `textplan`, `wechsel`, `zufall`, `stimme`, `regeln`) sowie `nachtbetrieb`, `text_halt`, `text_halt_minuten` – jeweils ohne bereits explizit am Folgeauftrag gesetzte Vorgaben zu überschreiben (`setdefault` / gezielte Zusammenführung bei `regeln`).
   - Zusätzlich beim Bestätigen einer **Auswahl / eines Stapels** (`songserie_steuerung.auftrag_starten()` und `aendern()`): Optionaler/klar sichtbarer Geltungsbereich im UI oder automatische Synchronisation von `vorgaben_alle` / `regeln` / Betriebseinstellungen in alle noch `vorgeschlagen` wartenden Aufträge der aktuellen `warteschlange` bzw. desselben `stapel`, wenn der Nutzer „Alle folgenden Songs“ wählt!
2. **Korrekte Vorrang- und Zufallslogik (`songserie.py`, `aporia_team_pipe.py`):**
   - In `feste_vorgaben(z, s)`: Leere Strings in `vorgaben_naechster` (`""`) dürfen gesetzte Werte aus `vorgaben_alle` nicht verdecken (`eigen.get(feld) or alle.get(feld)` für alle Felder inkl. `textplan` und `wechsel`).
   - In `songserie._lauf()` (Z. 1761–1778): Wenn `zufall >= 0` („Für jedes Lied neu würfeln“) aktiv ist, bleiben explizit vom Nutzer unter `vorgaben_alle` oder `vorgaben_naechster` fest gesetzte Felder (`genre`, `rezept`, `bausteine`, `stimme`, `sekunden`, `bpm`, `stil`, `textplan`, `wechsel`) erhalten; `zufallsplan()` füllt **nur** die noch freien („frei“ / leeren) Felder aus statt feste Nutzervorgaben zu überschreiben!
   - In `aporia_team_pipe._vorgaben_anwenden()` (Z. 343–346): Wenn `vorgaben["stil"]` gesetzt ist, bleiben sinnvolle Komponisten-/Rezept-Tags als Ergänzung erhalten (auch ohne `klang_quelle`), sofern kein direkter Widerspruch (z. B. Stimmangabe) besteht.
3. **Steuerfenster-Synchronisation (`songserie_hud.html`):**
   - Wechselt im Hintergrund `S.auftrag_id` (z. B. beim Sprung zum nächsten Auftrag im Stapel), setzt das HUD `ersterStand = true` und aktualisiert das Formular unter „Eingreifen“ sofort auf den neuen aktiven Auftrag; gleichzeitig zeigt ein klarer Hinweis im „Eingreifen“-Reiter an, ob Vorgaben für den aktiven Auftrag oder den gesamten gestarteten Stapel gelten.
- **Fehlercodes:** `SV30` Vorgaben auf Folgeauftrag im Stapel übertragen (Protokoll) · `SV31` Ungültiger Stapel-Vorgabenabgleich.

---

## Testplan & Abnahmekriterien

1. **Testsuite `NEXUS/tests/songserie_sv_test.py` (neu):**
   - **SV1 (Vorab-Liedtext):**
     - Positiv: Vorab-Text bei Auftragsanlage + Auswahl im Reiter „Songtext“ ohne laufenden Song + Chat-Prompt mit eigenem Text (1 Tag / ohne englische Tags / mit Doppelpunkt).
     - Negativ/Grenzwerte: leerer Text, `> LIEDTEXT_MAX`, nur Regieklammern (`SV12`), unbekannter Auftrag (`SV11`).
   - **SV2 (Ton-Garantie Folgeaufträge):**
     - Positiv: `_komposition` mit `"stil": [...]` (wie Live-Fall `Digitaliden 02`), deutsche Aliase (`tempo`, `länge`), fehlendes `stil` mit gültigem `rezept`/`genre`, `M5`-Fallback auf `qwen2.5-coder:14b` und deterministischen Rückfall (`SV22`), `_song_fortsetzen` ruft `_ollama_entladen()` auf.
     - Fehlerinjektion: Erster `/musik`-Aufruf bricht ab / liefert stille WAV → automatische Wiederholung liefert gültige Audiodatei; doppelter Ausfall liefert sauberen Fehlercode ohne Aufhänger.
   - **SV3 („Eingreifen“ über mehrere Aufträge):**
     - Positiv: `vorgaben_alle` (inkl. `stil`, `rezept`, `genre`, `bausteine`, `sekunden`, `bpm`, `textplan`, `wechsel`, `regeln`, `nachtbetrieb`, `text_halt`) wird komplett in den Folgeauftrag eines Stapels / einer Auswahl übernommen; „Für jedes Lied neu würfeln“ respektiert fest gewählte `genre`/`rezept`/`bausteine`.
     - Negativ/Grenzwerte: leere Strings in `vorgaben_naechster` überschreiben `vorgaben_alle` nicht; laufende Vorgaben überschreiben bereits explizit abweichend konfigurierte Aufträge nicht unbeabsichtigt.
2. **Bestehende Regression:** Alle betroffenen Suiten (`songserie`, `songserie_s1b`, `songserie_s4`, `songserie_s4c`, `ma3`, `ma4`, `ma5_serien`, `sk`, `chatfolge`, `agentennetz`, `cw_werkbank`, `em_ersatzmodelle`) müssen weiterhin 100 % grün laufen.
3. **Einspielen & Live-Abnahme (nach Umsetzung):**
   - `aporia_team_pipe.py`, `auto_modell_pipe.py` und `musik_tool.py` in Open WebUI einspielen (DB-Sync prüfen).
   - Steuerprogramm (`songserie_steuerung.py serve` auf Port `8790`) neu laden (automatisch beim Öffnen von `SongserieSteuerung.exe` oder per `/api/neu_laden`).
   - Kurzer Live-Test: (1) Auftrag mit Vorab-Text anlegen, (2) 2-Lieder-Folgeauftrag mit Vorgaben unter „Eingreifen“ starten, prüfen dass beide Lieder Ton erzeugen und die Vorgaben am Folgeauftrag ankommen.
