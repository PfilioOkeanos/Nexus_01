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
