# NEXUS – Planprüfung und Einordnung AP26 / AP27 (11.12.2026)

Grundlage:
- `MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md` (V3.2)
- Nutzeraufträge AP26 „Leistungsoptimierung, Kapazitätserweiterung, Modellweiterentwicklung“ und AP27 „Broker- und Trading-Intelligence“ (beide 11.12.2026)
- Nutzerentscheidung 11.12.2026: Modellwahl und Werkzeugrunden für die Diagnose regelt „Automatisch“, beides zusammen.

## 1. Kreislaufprüfung: Wo würden wir uns im Kreis drehen?

| # | Gefahr | Befund im Bestand | Auflösung |
|---|---|---|---|
| K1 | Zweites Benchmarksystem | `NEXUS\benchmark\benchmark.py` (AP03.10, 40 Fälle, Tabellen `bench_lauf`/`bench_fall`) und `leistungsbuch.py` (Wilson-Grenze, Vorzeichentest) existieren. V3.2 sieht den Benchmark erst in AP24 (15.06) vor. | AP26.02 erweitert **diesen** Läufer um Fallsätze. AP24 nutzt später denselben Läufer. Kein neuer Benchmark. |
| K2 | Zweite Modellwahl | Die Pipe „Automatisch“ mit Router v2 (Messwerte aus dem Leistungsbuch, n < 10 = Bootstrap) existiert. | AP26.07 liefert nur Messwerte ins Leistungsbuch. Der Router v2 bleibt die einzige Modellwahl. |
| K3 | Zweite Ressourcenüberwachung | `Launcher\kiz_dienste.py ressourcen`, RAM-Schutz der Pipe (M02/M13). | AP26.01 erzeugt einen versionierten **Abdruck** (Messung). Die laufende Überwachung bleibt in kiz_dienste und Pipe. |
| K4 | Fine-Tuning gegen V3.2 | V3.2: „L6 bleibt ein späterer eigenständiger Entwicklungszyklus“, „L0–L5 verändern keine Gewichte“. | AP26.05 = L6, nur als **isolierter Forschungsversuch** mit eigenem Abschlussbericht. Keine produktiven Gewichte, Basismodell bleibt. Vorher wird gemessen, ob Training auf der Hardware überhaupt läuft (AP26.01). |
| K5 | AP27-Nummer doppelt | V3.2-AP27 = „zweiter vollständiger Fachpilot“ (Blender/LMMS/ComfyUI). | AP27 wird der Fachbereich Broker/Trading. Die Abnahmekriterien des alten AP27 (mehrere Agenten, verschiedene Modelle, echte Ergebnisse, unabhängige Prüfung, Wissenstransfer) gelten für den **Simulationspiloten FIN2**. Blender/LMMS bleiben mögliche weitere Piloten. |
| K6 | Selbstverbesserung vor dem Lernsystem | AP26.06/.10 und AP27.06 hängen am Lernkreislauf KOL-F05. KOL-F03 startet erst nach der V0a-Abnahme durch den Nutzer; T122 ist offen. | Diese Punkte bleiben **gesperrt**, bis KOL-F05 abgenommen ist. Bis dahin werden nur Messung, Benchmark, Kontext/Inferenz-Versuche und FIN0-Recherche gebaut. Sie hängen nicht an F03–F05. |
| K7 | Diagnose-Modellfrage ewig offen | „qwen3:32b oder Werkzeugrunden?“ würde ohne Messung immer wieder gestellt. | Entscheidungsregel **vor** der Messung festgelegt (Abschnitt 3). Der Benchmark entscheidet, „Automatisch“ setzt das Ergebnis um. |
| K8 | Diagnosewerkzeuge unter „Automatisch“ tot | Unter „auto“ meldet das Werkzeug `__model__ = auto` und lehnt mit DG10 ab. „Automatisch“ kennt keine Werkzeugfamilie „diagnose“. | Block B1 (Abschnitt 3). Ohne ihn wäre jeder Qwen-Lauf über „Automatisch“ wirkungslos. |

**Reihenfolge-Regel:** Nichts in AP26/AP27 verändert Freigabeinstanz, Prüfautorität, Schutzregeln oder `datenregel_v2`. Messung und Forschung laufen neben KOL-F02/F03, ohne deren Abnahme vorwegzunehmen.

## 2. Gesamtreihenfolge

| Block | Inhalt | Abhängigkeit | Meilenstein (messbar) |
|---|---|---|---|
| **B1** (jetzt) | Diagnoseweg über „Automatisch“, AP26.01 Ressourcenabdruck, AP26.02 Diagnose-Fallsatz + Ausgangsmessung, AP27 Bestandsaufnahme + Architekturplan (FIN0) | – | Diagnose über „auto“ liefert echte Inhalte; Abdruck-JSON; Messwerte 14b/32b; AP27-Plan |
| B2 | AP26.02 vollständig: 10 Bereiche (Denken, Code, Architektur, Fehlerdiagnose, Werkzeug, JSON, Retrieval, langer Kontext, mehrstufig, Zusammenarbeit), je ≥ 10 Fälle, 2 Wiederholungen | B1 | gespeicherter Ausgangsstand je Modell |
| B3 | AP26.03/.04: Flash Attention, KV-Cache-Quantisierung, num_ctx, Keep-Alive, Parallelität, Kontextpakete | B2 | jede Änderung gegen B2 gemessen, Rückweg |
| B4 | AP27.04 Kostenmodell + AP27.07 Kapitalverwaltung (rein rechnerisch, Tests) + AP27.02 Broker-Abstraktion mit Simulationsadapter (FIN0/FIN2) | B1-Plan | Tests grün, keine Netzverbindung zum Broker |
| B5 | AP27.01/.03 Recherche (Broker, Strategien, EAs), FIN1 nur lesend mit kostenlosen Daten | B4 | Recherchedossier mit Quellen und Trennung Anbieter/unabhängig |
| B6 | AP26.05 L6-Forschungsversuch (QLoRA-Machbarkeit isoliert) | B2, AP26.01 | Machbarkeitsbericht mit gemessenem VRAM |
| B7 | AP26.06/.07/.08/.10, AP27.06 | KOL-F05 abgenommen | – |

FIN3 (Sandbox) und Echtgeld sind nicht Teil der automatischen Freigabe. Echtgeld bleibt außerhalb dieses Auftrags.

## 3. Block B1 im Detail

### B1.1 Diagnose über „Automatisch“
1. **Werkzeugfamilie „diagnose“** in der Pipe: `datei_lesen git_untersuchen quellcode_suchen freigaben_anzeigen`. Die Signale sind Architektur, Quellcode, Repository/Git, Datei lesen/analysieren.
2. **Katalogeintrag `diagnose`:** nur lokal, Kette nach Messung (B1.3). Werkzeughinweis: Pflichtrunden – erst lesen, dann gezielt nachsuchen, erst danach berichten; jede Aussage mit Datei:Zeile oder Werkzeugergebnis.
3. **Wegbeleg:** Leitet die Pipe einen Lauf an ein lokales Modell weiter, schreibt sie serverseitig einen Beleg (`message_id → Zielmodell, Zeit`). Unter `auto` prüft das Werkzeug den Beleg: frisch (≤ 30 min), Zielmodell lokal nach der bisherigen Prüfung. Das Modell kann den Beleg nicht schreiben.
4. **Cloudsperre im Verlauf:** Enthält ein Chatverlauf Ergebnisse der Diagnosewerkzeuge, wählt „Automatisch“ für diesen Chat kein Cloud-Modell, solange `datenregel_v2 = false`. Das schließt den Architekturbefund „Modellwechsel im selben Chat“ für den Weg über „Automatisch“.

### B1.2 AP26.01 Ressourcenabdruck
`NEXUS\ressourcen_abdruck.py` misst:
- CPU, RAM, GPU/VRAM (`nvidia-smi`), Datenträger, Windows/WSL/Docker/Ollama/Open-WebUI-Versionen.
- Je lokalem Modell: Größe, Quantisierung, Kontextgrenze, Ladezeit (kalt), Zeit bis zum ersten Token, Prompt- und Generierungsrate bei kurzem und langem Kontext, VRAM-Anteil (`/api/ps`).

Ergebnis: `NEXUS\benchmark\abdruck\ressourcen_<datum>.json`, versioniert.

### B1.3 AP26.02 Diagnose-Fallsatz und Entscheidungsregel
- Fallsatz `faelle\diagnose_v0.jsonl`, ≥ 6 Fälle mit **objektiv prüfbaren** Fakten (Prüfsummen, Zeilennummern, Fehlercodes, Commit-Kennungen, Funktionsnamen).
- Bewertung deterministisch: Werkzeug aufgerufen, Pflichtfakten genannt, keine erfundenen Fakten.
- Je Modell 2 Wiederholungen.

**Entscheidungsregel (vor der Messung festgelegt, nicht nachträglich änderbar):**
1. `qwen3:32b` wird erstes Glied der Kette `diagnose`, wenn seine Erfolgsquote mindestens 10 Prozentpunkte über `qwen3:14b` liegt, der Median der Laufzeit je Fall ≤ 300 s ist und kein RAM-Schutz (M02/M13) ausgelöst wurde.
2. Sonst ist `qwen3:14b` das erste Glied und `qwen3:32b` das zweite.
3. Die Pflichtrunden im Werkzeughinweis gelten für beide.

### B1.4 AP27 Bestandsaufnahme und Architekturplan
`Agenten\AP27_Trading_Architekturplan.md`. Inhalt:
- Bestand (Handelssystem-Gedächtnis seit 04.12., keine Architekturentscheidung, kein Code).
- Einordnung in die NEXUS-Foundation (Auftragsverwaltung, Richtlinie mit Stufen FIN0–FIN3, Lernbuch, Wissen „Handelssystem“).
- Komponenten, Schnittstellenverträge (Broker-Abstraktion, Kostenmodell, Kapitalverwaltung), Prioritäten, offene Nutzerentscheidungen.

Es werden keine Konten verbunden und kein Handel aktiviert.

## 4. Abnahme B1
- Alle neuen Tests grün, Regression der Pipe-Tests und der Diagnosetests.
- Unabhängige Prüfung ohne Blocker.
- Sicherungen und Rückweg nachgewiesen.
- Bericht auf GitHub.
- Die Abnahme vergibt der Nutzer.
