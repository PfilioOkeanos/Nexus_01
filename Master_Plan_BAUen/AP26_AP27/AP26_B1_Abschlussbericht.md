# AP26/AP27 Block B1 – Abschlussbericht (11.12.2026)

Grundlage: `Master_Plan_BAUen/NEXUS_PLAN_AP26_AP27_2026-12-11.md` (Kreislaufprüfung K1–K8, Blöcke B1–B7, Entscheidungsregel vor der Messung).
Nachweisstufe: **Installiert und getestet.** Die Abnahme vergibt der Nutzer.

## 1. Ergebnis in einem Satz
Diagnoseaufträge über „Automatisch“ landen jetzt deterministisch beim lokalen Weg `diagnose`. Dort arbeitet qwen3:32b mit Pflichtrunden, gewählt nach Messung, mit qwen3:14b als Rückfall. Die Werkzeuge lesen unter `auto` nur mit einem serverseitigen Wegbeleg, und Diagnoseinhalte erreichen auf keinem geprüften Weg ein Cloud-Modell.

## 2. B1.1 Diagnoseweg über „Automatisch“
| Teil | Umsetzung |
|---|---|
| Erkennung | `diagnose_signal()`. Ein Diagnose-Werkzeugname oder „Architekturbericht“ wird immer erkannt. Sonst nur, wenn keine andere Werkzeugfamilie erkannt ist: lokaler Pfad (`X:\`, `X:/`, `/projekte/`) plus Leseverb, oder Repository/Quellcode/Projektordner plus Untersuchungsverb. Schreib- und Ausführungsabsicht wird nur im Text ohne Pfade und Dateinamen gesucht. Folgefragen nach einer Diagnose bleiben bei Diagnose. |
| Katalog | Eintrag `diagnose`: lokal, `werkzeuge: true` (Regeltreffer fest, kein Umlenken durch Klassifikator oder AP01.03f), `id = qwen3:32b`, Rückfall `projekt` (qwen3:14b). |
| Pflichtrunden | `DIAGNOSE_HINWEIS` im Systemtext: lesen → gezielt suchen (auch Synonyme) → Fundstellen lesen → Bericht mit Datei:Zeile, sonst „offen“. Git-Status wörtlich lesen. |
| Wegbeleg | Tabelle `wegbeleg` in nexus.db (message_id, ziel, grundmodell, lokal, zeit; kein Inhalt). Vor **jedem** Versuch wird `lokal=0` gesetzt; misslingt das bei einem Cloud-Ziel, gehen keine Werkzeuge mit. Beim Start eines lokalen Modells wird `lokal=1` gesetzt. |
| Werkzeug 1.4.0 | Reicht `__metadata__.message_id` durch. Der Diagnosekern liest unter `auto` den Beleg (nur lesend), ≤ 30 min alt, Grundmodell ein lokaler Ollama-Tag, nicht cloudartig. Sonst DG10. |
| Cloudschutz | (1) Ergebnisse der Diagnosewerkzeuge werden in jedem Cloud-Werkzeugverlauf durch einen Platzhalter ersetzt. (2) Fortsetzung nach Diagnoseergebnissen nur mit lokalen Kandidaten, sonst M09 ohne Senden. (3) Normalpfad mit Diagnoseergebnissen (z. B. nach Neuladen der Pipe) nur lokal. (4) Siegel „🔒 lokal-diagnose“ vor lokalem Inhalt; `cloud_verlauf` übernimmt keine gesiegelte Antwort und keine Antwort, deren Ziel hinter „→“ lokal ist. Alles gilt, solange `datenregel_v2 = false`. |

## 3. B1.2 Ressourcenabdruck (AP26.01)
`NEXUS\ressourcen_abdruck.py` → `NEXUS\benchmark\abdruck\ressourcen_20261211_0905.json` (gültig). `ressourcen_20261211_0901_gestoert.json` ist verfälscht, weil während der Messung parallel Pipe-Tests Modelle geladen haben. Er ist so benannt und wird nicht verwendet.

| Gemessen | Wert |
|---|---|
| CPU / RAM | Ryzen 9 7950X3D 16C/32T · 31,1 GB (16,1 frei) |
| GPU | RTX 4090, 24 564 MiB, Treiber 621.47 |
| Datenträger E: | Schreiben 1 445 MB/s; E: 210 GB frei von 2 TB |
| Software | Windows 11 26300, WSL 3.0.5, Docker 29.10.1, Ollama 0.31.1, Open WebUI 0.13.5 |

| Modell | VRAM 4k | Gen. tok/s (warm, 4k) | TTFT warm | 16k-Kontext |
|---|---|---|---|---|
| qwen3:32b | 21,0 GB (100 % GPU) | 42,4 | 2,4 s | 22,8 GB, **8 % CPU**, Gen. **16,5 tok/s**, Neuladen 15 s |
| qwen3:14b | 9,7 GB | 89,8 | 2,5 s | 11,8 GB, 100 % GPU, 67,4 tok/s |
| qwen2.5-coder:14b | 9,5 GB | 87,8 | 2,6 s | 12,0 GB, 100 % GPU, 72,2 tok/s |
| llama3.2:3b | 2,6 GB | 212 | 2,3 s | 100 % GPU |

Beobachtung im Betrieb: Open WebUI lädt qwen3:32b mit 32k-Kontext. Dann belegt das Modell 29,2 GB, davon 6,3 GB auf der CPU. **Optimierungskandidat für B3:** KV-Cache-Quantisierung (q8_0) und Flash Attention, damit 32b mit großem Kontext in der GPU bleibt. Messung gegen diesen Abdruck.

## 4. B1.3 Diagnose-Fallsatz und Entscheidung (AP26.02)
`NEXUS\benchmark\diagnose_bench.py`, Fallsatz `diagnose_v0` (6 Fälle).
- Die Pflichtfakten berechnet der Benchmark zur Laufzeit aus Dateien und Git: SHA-256, Größen, Zeilennummern, Commit, Schema-Enum, Fehlercode J04.
- Je Modell 2 Wiederholungen. Ablage: Tabelle `bench_diagnose` und `benchmark\ergebnisse\diagnose_D20261211_090709.json`.
- Der Rauchtest `D20261211_090646` (1 Fall) gehört nicht zum Ausgangsstand.

| Modell | bestanden | Faktenanteil | Median je Fall | Fehlschläge |
|---|---|---|---|---|
| qwen3:14b | 9/12 (75 %) | 0,85 | 13 s | F5 ×2 (Standardwerte/J04 nicht nachgelesen), F6 ×1 (Projektkennungen nicht gefunden) |
| qwen3:32b | **12/12 (100 %)** | 1,00 | 139 s (max. 329 s) | – |

**Regel angewendet:**
- +25 Prozentpunkte (verlangt waren ≥ 10).
- Median 139 s (Grenze ≤ 300 s).
- Kein RAM-Schutz ausgelöst; der Lauf ging direkt über die Modelle, nicht über die Pipe.
- Ergebnis: **qwen3:32b zuerst.**

Einschränkungen:
- n = 12 ist klein.
- qwen3:14b scheitert genau an den Fällen, die mehrere Suchrunden brauchen. 32b macht dort 3–4 Runden.

## 5. B1.4 AP27
- `Agenten\AP27_Trading_Architekturplan.md`: Bestand, FIN0–FIN3 auf der vorhandenen Richtlinie (Echtgeld = R5 gesperrt), Verträge für Kostenmodell, Kapitalverwaltung, Broker-Abstraktion, Simulator und Recherche, Reihenfolge B4 → B5 → B6, 4 offene Nutzerentscheidungen.
- Handelssystem-Gedächtnis (G:) fortgeschrieben: Changelog und offene Aufgaben, Sicherungen `.vorAP27.bak`.
- Kein Code, keine Konten, kein Netz zu Brokern.

## 6. Tests
| Test | Ergebnis |
|---|---|
| `NEXUS\tests\b1_diagnoseweg_test.py` (neu) | **79/79** auf der installierten Fassung |
| `diagnose_test.py` | 58/58 (D17 schließt jetzt `nexus.db-wal/-shm` aus, weil das Freigabeprotokoll der Richtlinie absichtlich schreibt; Sicherung `.vorAP26B1.bak`) |
| Pipe-Regression ap0103a/b/c/f, ap0104a/b, ap0201b, ap0309a/b, v0a_ram_schutz | alle grün, vor und nach der Installation |
| ap0103d | **Altfehler**, schon vor B1 (`TypeError int + None`), unverändert |
| Live über `auto` (API) | Kopfzeile `diagnose → qwen3:32b`, Qwen fordert `git_untersuchen` an, Wegbeleg lokal=1. Das registrierte Werkzeug liest unter `auto` mit diesem Beleg; mit fremder message_id kommt DG10. |

Abgedeckte Fälle des B1-Tests:
- Erkennung von Lese- und Folgeaufträgen.
- Keine Kaperung anderer Familien (Vergleich gegen die alte Pipe).
- Wegbeleg: frisch, alt, Cloud, fremde Nachricht, Cloudname, fehlende Datenbank, Überschreiben.
- Werkzeugebene unter `auto`.
- Cloud-Verlauf: Platzhalter, Siegel, Marke mit lokalem Ziel.
- Fortsetzung nur lokal; Pipe neu geladen.
- Beleg-DB kaputt → keine Werkzeuge für Cloud.
- Pipe-Ebene mit Klassifikator „cloud-denken/werkzeuge/projekt“.

## 7. Unabhängige Prüfung (3 Runden, nur lesend)
1. Runde 1: **BLOCKER**: lokale Diagnose plus Cloud-Rückfall in derselben Nachricht → Abfluss. Außerdem HOCH H1 (Klassifikator lenkt in die Cloud um), H2 (lokale Antwort unter Cloud-Marke), H3 (Erkennung kapert andere Familien und Allgemeinwissen) sowie MITTEL M1 (Beleg-Schreibfehler) und M2 (Neuladen der Pipe).
2. Runde 2: B1, H1 und M1 geschlossen. H2 offen (Kopfzeile nur in Runde 1), H3 neu (zu eng bzw. Pfad kapert), M2 teilweise.
3. Runde 3: **H2, M2 und H3 geschlossen, keine neuen BLOCKER oder HOCH.** Den MITTEL-Befund (Folgefragen zu großzügig) habe ich danach behoben und mit Test B01d/e belegt.

**Nebenbefund behoben:** In der installierten Pipe (`eskalation_klasse`) standen zwei echte Rückschritt-Steuerzeichen statt `\b`, dadurch wurden 429/403/410 nie erkannt. Laut Prüfung ist die Korrektur unbedenklich: Nur die Bezeichnung ändert sich, die Reaktion bleibt gleich.

## 8. Dateien und Sicherungen
| Datei | Änderung | Sicherung |
|---|---|---|
| `Agenten\auto_modell_pipe.py` | Diagnoseweg, Wegbeleg, Cloudschutz | `.vorAP26B1.bak` |
| `Agenten\modellkatalog.json` | Eintrag `diagnose` (qwen3:32b) | `.vorAP26B1.bak` |
| `Agenten\ordnerfreigaben_tool.py` | 1.3.0 → 1.4.0 (`__metadata__`) | `.vorAP26B1.bak` |
| `NEXUS\diagnose.py` | `wegbeleg_lokal`, `modell_freigabe(…, message_id)` | `.vorAP26B1.bak` |
| `NEXUS\ressourcen_abdruck.py`, `NEXUS\benchmark\diagnose_bench.py`, `NEXUS\tests\b1_diagnoseweg_test.py` | neu | – |
| `NEXUS\tests\diagnose_test.py` | D17 schließt WAL-Dateien aus | `.vorAP26B1.bak` |

**Rückweg (nachgewiesen 11.12.):**
1. Die vier `.vorAP26B1.bak` zurückkopieren.
2. `python Agenten\auto_einrichten.py --kein-standard`
3. `python Agenten\ordnerfreigaben_installieren.py`

Ergebnis des Nachweises: Pipe ohne Diagnoseweg, Werkzeug 1.3.0, Katalog ohne `diagnose`, alle Hashes gleich der Sicherung.

## 9. Offene Punkte und Einschränkungen
- Die Prüfung im Browser durch den Nutzer steht aus: neuer Chat mit „Automatisch“, Architekturauftrag zu `echte_aenderung`. Über die API führt Open WebUI Werkzeuge ohne Chat nicht aus.
- Router v2 meldet für qwen3:32b „M10 kein zulässiger Kandidat – lokaler Rückfall mit Hinweis – Kette unverändert“, weil das Agentenregister für 32b keine Messwerte hat. Die Funktion ist nicht beeinträchtigt; die Kopfzeile ist unschön. → AP26.07 (Messwerte ins Leistungsbuch).
- `bench_diagnose` liegt noch nicht im Leistungsbuch. Zusammenführung in B2.
- Ein Rest bleibt außerhalb von „Automatisch“: Wählt der Nutzer im selben Chat von Hand ein Cloud-Modell, schickt Open WebUI den vollen Verlauf.
- Der Lehrbuch-Zwischenspeicher `_grundmodell` aktualisiert sich erst beim Neuladen der Pipe.

## 10. Nächster Block (Empfehlung)
- **B2:** den Benchmark auf 10 Bereiche mit je ≥ 10 Fällen ausbauen und die Ergebnisse ins Leistungsbuch übernehmen.
- **B3:** KV-Cache-Quantisierung und Flash Attention für qwen3:32b gegen den Abdruck messen.
- **B4 parallel:** AP27 Kostenmodell und Kapitalverwaltung (lokal, ohne Netz). Dafür braucht es die vier Nutzerentscheidungen aus dem AP27-Plan, Abschnitt 6.
