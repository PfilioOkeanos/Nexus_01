# APORIA-Universum: direkter Zugriff für Open WebUI (11.12.2026)

**Auftrag:** Open WebUI soll das APORIA-Wissen aus dem Git-Repo (mit allen Unterordnern) auf der Festplatte finden und lesen können. GitHub soll verbunden werden, nicht neu angelegt.
**Nachweisstufe:** Implementiert und getestet (Kern- und Modellebene). Die Browserabnahme durch den Nutzer ist offen.

## 1. Ursache: Warum nichts gefunden wurde

| # | Befund | Beleg |
|---|---|---|
| U1 | Die RAG-Sammlung „APORIA Projekt“ enthält nur Planungsdokumente (AP-Baupläne und Berichte aus G:\...\Save_and_load_system), keine Universumsinhalte | `APORIA_Wissen_aktualisieren.ps1` Zeile 6; Retrieval „Doran“ liefert FOUNDATION_VISION.md |
| U2 | Die Lesewerkzeuge der lokalen Modelle kannten D:\ nicht | `diagnose.py` QUELLEN: nur E:\-Pfade |
| U3 | Die Suche brach nach 5000 Ordnern ohne Meldung ab. Das Repo hat ~43 000 Ordner, D:\Aporia_BauListe ~66 000 | `_dateien`: `if ordner_n > 5000: return` |
| U4 | HTML-Seiten (22 520 im Weltenarchiv) gingen als Quelltext mit CSS/JS an das Modell; die Suche unterschied Groß- und Kleinschreibung und verbot Leerzeichen | `datei_lesen`, `quellcode_suchen` |
| U5 | `git_untersuchen` lehnte das Repo ab (DG08), weil die Konfiguration harmlose LFS- und Puffer-Einträge enthält | http.postbuffer, lfs.*, submodule.active |
| U6 | `aporia-rechercheur` hat keine Werkzeuge, nur die Planungssammlung | Modell-Meta toolIds = None |

## 2. Umsetzung (keine Kopie, nur lesend)

Ein erster Ansatz, das Repo in eine RAG-Sammlung aufzubereiten, wurde auf Nutzerwunsch („nicht neu erstellen, eher verbinden“) **vollständig zurückgenommen**:
- Sicherungen zurückgespielt.
- `Wissen\APORIA_Universum` gelöscht.
- Das Skript liegt inaktiv unter `Wissen\_archiv\aporia_universum_aufbereiten.py.nicht_aktiv`.

| Datei | Änderung | Sicherung |
|---|---|---|
| `KI_Daten\NEXUS\diagnose.py` | QUELLEN + `D:\Aporia_BauListe`; HTML als sichtbarer Text (`html_zeilen`); Suche Groß/Klein egal, Leerzeichen erlaubt, Vorfilter, höchstens 3 Stellen je Datei; MAX_SUCHORDNER 100 000 / MAX_SUCHDATEIEN 40 000, Grenze wird gemeldet; Zeit 90 s; `.playwright-mcp` gesperrt; Wurzelname als Pfadanfang; Git-Positivliste um LFS/Puffer; **neu `github_lesen`** | `diagnose.py.vorUniversum.bak` |
| `KI_Daten\Agenten\ordnerfreigaben_tool.py` (1.6.0) | neue Funktion `github_lesen`, Beschreibungen nennen das APORIA-Universum | `.vorUniversum.bak` |
| `KI_Daten\Agenten\ordnerfreigaben_installieren.py` | erwartete Funktionsliste + github_lesen | `.vorUniversum.bak` |
| `KI_Daten\Agenten\auto_modell_pipe.py` | Gruppe „diagnose“ + github_lesen | `.vorUniversum.bak` |

`github_lesen`:
- Liest das vorhandene öffentliche Repo PfilioOkeanos/Aporia per GitHub-API, ohne Schlüssel (60 Abrufe pro Stunde).
- Aktionen: `stand` (lokale Kopie gegen GitHub), `ordner`, `datei` (HTML als Text) und `commits`.
- Kein clone, fetch oder pull, kein Schreiben.
- Fehlercodes: GH01 unbekanntes Repo, GH02 nicht erreichbar oder Limit, GH03 nicht gefunden, GH04 ungültige Eingabe, GH05 unerwartete Antwort.
- Gesperrte Namen und Ordner (`.git`, `.claude`, Schlüssel) bleiben gesperrt.

Installiert sind 8 Funktionen im Werkzeug „Ordnerfreigaben“ und die Pipe „Automatisch“.

## 3. Tests

| Test | Ergebnis |
|---|---|
| `NEXUS\tests\universum_zugriff_test.py` (neu): U01–U14 lokal, G01–G08 GitHub, inkl. Negativtests, Fehlerinjektion (GH02 bei unerreichbarer API), Grenzwert (Ordnergrenze gemeldet), Sicherheit (.git, Schlüsseldatei, Pfad mit ..) | **22/22** |
| Regression diagnose_test | 58/58 |
| Regression b1_diagnoseweg_test | 79/79 |
| Regression dateiwerkzeuge_test | 19/19 |
| Suche „Doran“ im echten Repo | 60 Treffer, 14 108 Dateien, 25 s |
| Live (`universum_modell_live.py`): qwen3:32b mit den installierten Werkzeugbeschreibungen und dem DIAGNOSE_HINWEIS, Ausführung über den echten Kern | 2 Werkzeugaufrufe; **System Kelira, Spezies Megakolonien, Temperatur −25 °C mit Quellpfaden richtig**; die Schwerkraft (0,9 g, steht auf der Planetenseite) meldete das Modell ehrlich als „nicht gefunden“, weil es die Planetenseite nicht las; Dauer 591 s |

## 4. Ehrliche Einschränkungen und Befunde

- **Kein Browser-Nachweis.** Über die API gibt die Pipe nur die Kopfzeile aus. Die Werkzeugschleife läuft nur im Browser-Chat (gleicher offener Punkt wie bei AP26/B1). Nachgewiesen ist der Weg Modell → Werkzeug → Kern ohne Open-WebUI-Oberfläche.
- **Die lokale Kopie ist älter als GitHub.** Branch `weltenarchiv-heimatwelten-und-himmelskoerper` liegt 13 Commits hinter GitHub (bis 04.12.2026). Lokal gibt es dazu 2124 nicht committete Änderungen. Holen darf nur der Nutzer, das Repo bleibt schreibgeschützt.
- **Langsame Antwort.** Mit großen Suchergebnissen (23 000 Zeichen) braucht das 32b-Modell fast 10 Minuten.
- **Werkzeuge nur in bestimmten Modellen.** Die Werkzeuge haben nur Modelle mit „Ordnerfreigaben“ (Automatisch, projekt-assistent, aporia-planer). `aporia-rechercheur` hat keine.
- **Rate-Limit:** 60 GitHub-Abrufe pro Stunde ohne Anmeldung.

## 5. Nächste Schritte (Nutzerentscheidung)

1. Browsertest in „Automatisch“, z. B.: *„Such in D:/Aporia_BauListe/Github/Aporia/Aporia nach dem Planeten Doran …“*
2. Soll `aporia-rechercheur` das Werkzeug „Ordnerfreigaben“ bekommen?
3. Optional: Suchtreffer nach Seitentyp ordnen (Planeten-Hauptseite vor Infotexten), damit Messwerte wie die Schwerkraft gefunden werden.

Messwerte: `messwerte/universum_live_test.jsonl`.

---

# Nachtrag: Vermittler → Rechercheur (11.12.2026, nach Nutzerbefund „Aerothanen nicht gefunden“)

## Befund aus dem Nutzerchat
Die Fragen „was kannst du mir über die spezies aerothanen sagen“ und „suchen mir die infos über aerothanen heraus aus dem aporia universum“ wurden nicht richtig weitergeleitet:
- Die Pipe „Automatisch“ leitete sie an `lokal-denken` oder `planer` weiter. Dort war nur die Planungssammlung angehängt, Werkzeuge gab es nicht.
- Im Leseweg riet das Modell den Pfad `/home/user/Aporia`, weil es den Ort des Universums nicht kannte.
- **Es gab keinen Weg zum Rechercheur.**

## Umsetzung (Ablauf wie vom Nutzer gewünscht: Vermittler → Rechercheur → Chat)
| Datei | Änderung | Sicherung |
|---|---|---|
| `NEXUS\diagnose.py` | `aporia_index` (Namensverzeichnis aus ~56 000 Ordnern, 2039 Namen, davon 1488 Eigennamen von Spezies, Himmelskörpern, Sternen und Fraktionen für die Weiterleitung; reale Namen wie Europa/Titan und Themenwörter ausgeschlossen; Datei `NEXUS\aporia_universum_index.json`, 6 h gültig); `aporia_suchen(begriff)` liefert passende Ordner mit allen Textdateien und den Anfang der ergiebigsten Datei (Allgemein › Biologie › Speziesdaten …); `_site` (Build-Kopie) ausgeschlossen | `.vorUniversum.bak` |
| `Agenten\ordnerfreigaben_tool.py` 1.7.0 | neue Funktion `aporia_suchen` | `.vorUniversum.bak` |
| `Agenten\auto_modell_pipe.py` | `universum_signal` (Eigenname aus dem Verzeichnis oder „APORIA“ + Universumsthema oder Folgefrage nach dem Rechercheur) → modus `universum` → Ziel `rechercheur` mit den Werkzeugen aporia_suchen/datei_lesen/ordner_anzeigen/quellcode_suchen/github_lesen, `UNIVERSUM_HINWEIS`, ohne Planungssammlung (thema_fest UNIVERSUM), kein Cloud-Wechsel | `.vorUniversum.bak` |
| `Agenten\modellkatalog.json` | neuer Eintrag `rechercheur` → `aporia-rechercheur` (lokal, direkt, werkzeuge) | `.vorUniversum.bak` |
| `Assistenten\assistenten_einrichten.py` + `aporia-rechercheur.md` | Rechercheur: Werkzeug „Ordnerfreigaben“, ctx 16384, keine fest zugeordnete Planungssammlung (der Router hängt sie bei Projektfragen an), Systemtext mit dem Ort des Universums | `.vorUniversum.bak` |

## Tests
| Test | Ergebnis |
|---|---|
| `universum_route_test.py` (neu): 13 Fälle, z. B. Aerothanen/Waldfeen/Doran/Megakolonien/Protektorat → Rechercheur; AP09-Stand, „Gold“, „Europa“ → nicht; Bildauftrag mit Aerothanen → Bildwerkzeug; Architekturbericht → Diagnose; Folgefrage → Rechercheur | 13/13 |
| `universum_zugriff_test.py --ohne-netz` | 17/17 |
| Regression diagnose 58/58 · b1_diagnoseweg 79/79 · dateiwerkzeuge 19/19 · Pipe-Tests ap0103b 11/11, ap0103c 5/5, ap0201b 11/11, ap0309b 4/4 | grün |
| Live (Werkzeugschleife mit Rechercheur-Systemtext + UNIVERSUM_HINWEIS, qwen3:14b): „was kannst du mir über die spezies aerothanen sagen ?“ | aporia_suchen → datei_lesen, **22 s**, Antwort mit Größe 500 m–3 km, Lebensraum Gasplaneten-Atmosphären, Nervensystem/Kommunikation, je mit Pfad |

## Offen und ehrlich
- **Browsernachweis fehlt.** Über die API zeigt die Pipe nur die Kopfzeile, die Werkzeugschleife läuft im Browser.
- **Erste Datei bei Planeten:** Bei Doran wird zuerst `Flora & Fauna/.../fauna.md` mitgeliefert, nicht die Planeten-Hauptseite. Die Hauptseite muss das Modell selbst nachlesen.
- **Nicht umgesetzt: „alle Skills an Automatisch“.** Die 7 Skills haben zusammen ~52 600 Zeichen (~15 000 Token). Das würde das 16K-Fenster der lokalen Modelle füllen. Nutzerentscheidung offen.
- **Nicht umgesetzt: `nexus_entwicklungspruefung` an Automatisch.** Das Werkzeug ist nach V0a dem Prüfer vorbehalten („Ein Modell darf nicht seine eigene Verbesserung allein bestätigen“). Die übrigen 7 Werkzeuge hat Automatisch bereits.

---

## Nachtrag 2 (11.12.2026): Nutzerbefunde „Technologien“ und „Grundform“

**Befund 1:** „suche alles über aerothanen … besonders technologien“ → Antwort „keine Technologien im Projektwissen“. Datei `Aerothanen\technologien\Technologien.md` (T01–T16, 15 KB) existiert.
**Ursache (aus Chatverlauf belegt):** (a) `aporia_suchen` lieferte nur Dateiliste + Anfang von `allgemein.md`; (b) der Rechercheur lief mit legacy function calling = genau **ein** Werkzeugaufruf, danach keine Möglichkeit `Technologien.md` zu lesen; (c) Themen-Router hängte 8 Planungsdokumente an, das Modell antwortete daraus.
**Behebung:** `aporia_suchen(begriff, thema)` – Themendatei wird vollständig mitgeliefert (mehrteilig gelesen, Dateilisten weiterer Ordner gekürzt); Rechercheur `fc: native` (mehrere Aufrufe), `max_token 6144`; Router: Rechercheur ohne Teamvorgabe ohne Planungssammlung; Katalog: `direkt` entfernt (M14-Hinweis entfällt, „Automatisch“ reicht Werkzeuge an den Rechercheur weiter).

**Befund 2:** „grundform von pyrokariden … stichpunktartig“ → Ausgabe der Technologien T01–T05.
**Ursache:** Das Modell setzte selbst `thema="Technologien"` (Prompt-Beispiel „Technologien“ als einziges Beispiel); „Grundform“ ist kein Dateiname, sondern eine Überschrift in `Biologie.md` Z. 406.
**Behebung:** Abschnittssuche – unbekannte Stichworte suchen Überschriften im Dossier und liefern den ganzen Abschnitt (sonst Textzeilen mit Umfeld, sonst ehrlich „steht nichts“); Prompts: `thema` = wörtlich das Stichwort der Frage, nie ein anderes. Antwortform nach Frage (alles / Zusammenfassung / Ideen getrennt als „Vorschlag“ / Bildprompt aus sichtbaren Merkmalen).

**Tests (getestet, nicht abgenommen):** universum_zugriff 28/28 (neu U15–U20), universum_route 0 Fehler, diagnose 58/58, b1 79/79, dateiwerkzeuge 19/19.
Live direkte Werkzeugschleife qwen3:14b: Technologien → `aporia_suchen(Aerothanen, Technologien)` + `datei_lesen`, 38 s, T01–T14 wiedergegeben (T15/T16 vom Modell ausgelassen – Einschränkung); Grundform → `aporia_suchen(Pyrokariden, Grundform)`, 7 s, alle 7 Punkte korrekt mit Pfad.
API „Automatisch“: beide Fragen → `↪ rechercheur → qwen3:14b (Regel)`, kein M14 mehr. Werkzeugschleife im Browser: **vom Nutzer zu prüfen**.

**Offen / Entscheidung Nutzer:** echtes Agentennetz in „Automatisch“ (Rechercheur liefert Daten → Fachagent formt: Zusammenfassung, Ideen, Bildprompt, Bildsuche mit Anzeige, später Sound/Video/3D).
Backups: `*.vorUniversum.bak` (diagnose.py, ordnerfreigaben_tool.py, auto_modell_pipe.py, modellkatalog.json, assistenten_einrichten.py, aporia-rechercheur.md, themen_router_filter.py).

---

## Nachtrag 3 (11.12.2026): Bedeutungsliste (Kontextsensitivität), Wissen hinzufügen, Masterplan-Abgleich

**Nutzerbefund:** „Grundform“ lieferte Technologien; Nutzer verlangt gleichbedeutende Wörter und Kurzsätze je Stichwort für alle Agenten, „Wissen hinzufügen“ per Chat mit Sicherheitsfrage, Agentennetz im Rahmen des Masterplans ohne zweite Architektur.

**Umsetzung (Implementiert, getestet – nicht abgenommen):**
- `NEXUS/bedeutungen.json` + `bedeutungen.py`: EINE Liste, 58 Bedeutungsfelder in 6 Bereichen (allgemein, universum, antwortform, rolle, werkzeug, projekt). Keine zweite Erkennung: `erweitern()` hängt Auslöserwörter an, die vorhandenen Regeln prüfen weiter. Wird bei jeder Nachricht über die Dateizeit neu gelesen; fehlt/defekt → bisheriges Verhalten (BD01).
- Angebunden: Pipe „Automatisch“ (`regel_wahl` = Rollen, `werkzeug_familien` = Werkzeuge, `universum_signal`, Antwortform-Zeile an den Rechercheur), Themen-Router `treffer()` (wirkt auch für die Pipe), `diagnose.aporia_suchen` (Stichwort → Hauptbegriff, Abschnittssuche mit allen verwandten Wörtern, Umlaute gleichgestellt).
- `Wissen & Internet` 1.1.0: neue Funktion `wissen_hinzufuegen(thema, inhalt, titel)` über den vorhandenen Speicherpfad `_ablegen` (Wissen_Themen + Sammlung „Wissen: …“). Dialog „Wissen hier hinzufuegen? – Sind Sie sicher, dass Sie dieses Wissen an dieser Stelle hinzufuegen wollen?“ mit Wissensbank (vorhanden/NEU), Ordner, Titel, Vorschau. Codes W01/W02/W05/W06/W07/W08. Pipe-Familie „wissen“ kennt die Funktion; Bedeutungsfeld `wissen_hinzufuegen` (31 Umschreibungen wie „füge Wissen hinzu“, „speichere das als Wissen“, „merk dir das dauerhaft“).
- Masterplan V3.2: Abschnitt „ABGLEICH 11.12.2026“ (Zuordnung zu AP16/17/18/20/21/27) und Tests T123–T129; Sicherung `.vorAbgleich20261211.bak`.

**Korrektur im Testlauf:** Die Regression fand zwei echte Rückschritte der Bedeutungsliste: (1) 'infos'/'informationen' als Wissens-Werkzeugwort lenkte 'suchen mir die infos über aerothanen' zum Wissenswerkzeug → entfernt; (2) Abschnittssuche verglich Wortteile ('Gestalt' traf 'Körpergestaltung', 'sehen' traf 'Vorgesehene') → jetzt ganze Wörter, Überschriften vor Textzeilen, Hauptbegriff der Umschreibung zuerst. Danach: 'Gestalt', 'Aussehen', 'wie sehen sie aus' → 'Anatomische Grundform'.

**Tests:** universum_zugriff 32/32 (neu U21/U22), bedeutungen_test 21/21 (inkl. Fehlerinjektion kaputte/fehlende Liste, Erweiterbarkeit ohne Neustart), wissen_hinzufuegen_test 14/14 (Ja/Nein/kein Dialog, Admin, Grenzen, Injection, Geheimnis, Bankgrenze, Open WebUI aus – ohne echte Schreibzugriffe), universum_route 0 Fehler, diagnose 58/58, b1 79/79, dateiwerkzeuge 19/19, ap0304c_wissen 21/21, ap0310_editor 18/18; weitere Ergebnisse siehe `messwerte/regression_2026-12-11.txt`.
Routingprobe: „füge wissen hinzu …“, „speichere das als wissen …“, „merk dir das dauerhaft …“ → Familie wissen; „male mir eine illustration“ → bild und video; „wie sehen die pyrokariden aus“ → universum.
**Vorbestehende Ausfälle (nicht durch diese Änderung, Gegenprobe mit Pipe-Stand vor dem 11.12.):** ap0103d 7 identische Fehler (alte AP01.03d-Erwartungen M14/legacy, überholt durch AP01.03f); ap0301b KeyError musik-studio (bekannter Befund Masterplan 04.08); ap0401/ap0402/ap0403 fehlende Module (bmesh, pyloudnorm, _erreichbar) in der Test-Python.

**Offen / Entscheidung Nutzer:** Agentenkette (T127), Bildsuche (T128), Fachausgaben (T129) sind laut Masterplan KOL-F04/AP27 nach AP10 (nicht abgenommen) und KOL-F03 eingeordnet – Vorziehen als Teilnachweis auf dem vorhandenen Team-Ablauf nur nach Entscheidung. Browserabnahme von Universumsweg und Wissen-hinzufügen durch den Nutzer.
Sicherungen: `*.vorBedeutungen.bak` (auto_modell_pipe.py, themen_router_filter.py, diagnose.py), `*.vorWissenHinzufuegen.bak` (wissen_tool.py, wissen_installieren.py, auto_modell_pipe.py).
