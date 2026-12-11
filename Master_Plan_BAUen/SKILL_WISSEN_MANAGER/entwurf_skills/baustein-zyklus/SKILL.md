---
name: baustein-zyklus
description: "Projektregeln des Nutzers für jeden Baustein in APORIA und der KI-Zentrale – Ablage, Nachweisstufen, Sicherungen, Fehlercodes, Abschlussbericht – als Ergänzung zur Methode nexus-redline. Immer verwenden, wenn ein Arbeitspaket, Baustein, AP (z. B. AP09.06) oder ein Ausbauschritt der KI-Zentrale geplant, umgesetzt, getestet, abgeschlossen oder fortgesetzt wird, auch wenn der Nutzer nur „bau das“, „mach weiter“, „nächster Schritt“, „Ja, X bauen“ oder „Abschlussbericht“ sagt."
---

# Baustein-Zyklus

Der Nutzer baut zwei große Systeme Schritt für Schritt: die APORIA-Foundation (Unreal 5.8, C++) und die lokale KI-Zentrale (Ollama + Open WebUI). Jeder Schritt baut auf dem Abschlussbericht des vorigen auf. Fehlt ein Bericht oder ist er ungenau, plant der nächste Schritt auf Sand. Deshalb ist der Zyklus verbindlich und nicht verhandelbar. Methode: `nexus-redline`; hier stehen die projektspezifischen Regeln.

## Methode: NEXUS Redline (verbindlich)

Den Ablauf regelt der Skill **`nexus-redline`**: vier Phasen, 16 Schritte, ein Pflichttor nach jeder Phase, sechs Tor-Entscheidungen und begründete Rücksprünge. Dieser Skill ergänzt ihn nur um das, was in den Projekten des Nutzers zusätzlich gilt:

| Redline | Projektregel des Nutzers |
|---|---|
| Phase 1 | **Planen nur aus dem letzten Abschlussbericht.** Was dort als abgenommen steht, nicht neu prüfen. Bei offenen Architekturentscheidungen anhalten (`MENSCHLICHE_FREIGABE`). |
| Phase 2 | Bauplan als Datei ablegen (Ablage unten), mit Testtabelle. Jeder Fehlerfall hat einen **eindeutigen Fehlercode**: APORIA über `AporiaDiagnostics`, KI-Zentrale mit Präfix je Baustein (z. B. W01–W05, R01–R05). |
| Phase 3 | Ein überschaubarer Baustein pro Durchgang. Vor jeder Änderung an einer bestehenden Datei eine Sicherung `<datei>.vor<Baustein>.bak` anlegen. Tests immer mit Positivfällen mit nachgerechneter Erwartung, **Negativtests**, **Fehlerinjektion**, **Grenzwerten**, **Sicherheitstests**, danach Regression. |
| Phase 4 | **Abschlussbericht** nach `references/vorlagen.md`, so aufgebaut, dass der nächste Baustein **nur** daraus geplant werden kann: jede geänderte Datei, jede Sicherung, jedes Testergebnis mit Zahlen, jeder Fehler samt Behebung, ehrliche Einschränkungen, Torprotokoll. Den nächsten Baustein empfehlen; der Nutzer entscheidet. Ohne Abschlussbericht beginnt kein neuer Baustein. |

## Nachweisstufen – strikt trennen

Geplant · Teilweise implementiert · Implementiert · Kompiliert · Getestet · Abgenommen · Fehlerhaft · Nicht überprüfbar.

- Eine vorhandene Datei ist kein Funktionsnachweis.
- „Getestet“ heißt: Test lief, Ergebnis steht im Bericht. „Abgenommen“ vergibt **nur der Nutzer**.
- Was nur simuliert oder per API geprüft wurde, steht so im Bericht. Was der Nutzer selbst bestätigen muss (z. B. Anzeige in seiner Oberfläche), bleibt offen, bis er es bestätigt.

## Ablage

**APORIA** (Planungsordner `G:\VS_code_ordner\Planung\Save_and_load_system`, bis 05.12.2026 H:, Code in `D:\Foundation_project\FoundationModul`):
- Pro AP ein Ordner mit genau drei Dateien `APxx_Bauplan.md`, `APxx_Fixbericht.md`, `APxx_Abschlussbericht.md`.
- Je Baustein `APxx/ArbeitsordnerapXX/apXX.planN/`: Bauplan sofort, Fixbericht **nur** bei tatsächlichen Korrekturen, Abschlussbericht erst nach Fertigstellung.
- Fixberichte nur unten anhängen, alte Einträge nie verändern.
- Nach der Arbeit das Projektgedächtnis fortschreiben: `FOUNDATION_CHANGELOG` (nur anhängen), `FOUNDATION_STATUS` + `Projektstand.md` (Nachweisstufe!), `FOUNDATION_TESTS` (Datum, Konfiguration, Ergebnis, Logquelle), `FOUNDATION_DECISIONS`, `FOUNDATION_OPEN_TASKS`.
- AP01–08-Dateien sind geschützt. Code-Dateien in `<UE>` nur mit Edit ändern, nie mit `sed -i`/`perl -i`.
- Build/Test: Befehle aus `FOUNDATION_TESTS.md`; Editor vor dem CLI-Build schließen (der Nutzer). Regression `Aporia.*` zweimal in einer Sitzung.

**KI-Zentrale** (`E:\AI Programms\VERwaltungs_Zentrale\KI_Daten`):
- `Agenten\BausteinN_Bauplan.md` und `Agenten\BausteinN_Abschlussbericht.md`.
- Danach: Abschnitt in `Wissen\LIESMICH.txt` ergänzen, Wissen „KI-Zentrale“ abgleichen (siehe Skill `ki-zentrale-pflege`), Gedächtnisnotiz `reference-ki-zentrale-lokal` nachtragen.

## Haltung

- **Widersprüche dokumentieren, nicht still beheben.** Widersprechen sich Plan, Code und Gedächtnis, steht das im Bericht mit beiden Fundstellen.
- **Ehrlich berichten:** Ein fehlgeschlagener Test wird mit Ausgabe gemeldet, eine übersprungene Prüfung als übersprungen. Befunde, die gegen die eigene Arbeit sprechen, gehören ausdrücklich in den Bericht.
- **Keine Commits/Pushes ohne Auftrag.** Keine Passwörter eingeben, Schlüssel nie in den Chat.
- **Antworten an den Nutzer:** Deutsch, knapp, Ergebnis zuerst; am Ende höchstens eine Entscheidungsfrage.
