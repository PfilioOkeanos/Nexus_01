# NEXUS – Skill-, Wissens- und Manager-Foundation: Ist-Stand und Architekturplan (11.12.2026)

Aufträge vom 11.12.2026:
- „NEXUS – Skill- und Wissensfoundation“ (Teile A–J)
- „Erweiterung: Zentrale Manager-, Prüf- und Lernarchitektur“ (Punkte 1–14), eingearbeitet in Abschnitt 3
Methode: Dieses Dokument ist Phase 1 und Phase 2 der Redline. Jede Phase endet mit einem Abschnitt „Prüfen – Verbessern – Lernen“.
Nachweisstufe: **Geplant.** Installiert wird erst nach unabhängiger Prüfung und deiner Freigabe (Teil J).

---

## Phase 1 – Ist-Zustand (Teil A und Teil D, gemessen am 11.12.2026)

### 1.1 Skills

| Skill | Quelle (Claude Code) | Open WebUI | Zugeordnet (Assistent → Skill) | Einordnung |
|---|---|---|---|---|
| `baustein-zyklus` | `~/.claude/skills`, mit references/vorlagen.md | aktiv, `claude-sync`, Hash = Stand | aporia-planer, aporia-coder, projekt-assistent | **produktiv** |
| `aporia-sitzungsstart` | mit scripts/ | aktiv, synchron | aporia-planer, projekt-assistent | produktiv |
| `ki-zentrale-pflege` | mit references und scripts, `.vorAP0201b.bak` | aktiv, synchron | projekt-assistent | produktiv |
| `baustein-zuerst` | – | aktiv, synchron | aporia-coder, grafik-assistent | produktiv |
| `context7-mcp` | – | aktiv, synchron | keinem Assistenten | **in Open WebUI ungenutzt**; in Claude Code aktiv |
| `Skillz/OpenSourcefirstskill.md` (Planungsordner) | kein Skill-Ordner, kein Frontmatter | nicht registriert | – | **Entwurf/Experiment**; Inhalt überschneidet sich mit `baustein-zuerst` und Redline-Schritt 04 |
| `Skills/_Import/ChatGPT` | leer | – | – | ungenutzt |
| `~/.claude/skills/.trash` (2 Ordner) und `synced/` | vom App-System verwaltet | – | – | nicht anfassen |

Befunde:
- **Ein Skill-Register existiert bereits.** `NEXUS/skills_register.py` (AP03.03b) mit der Tabelle `skills` in nexus.db: Version (heute nur ein Hash), Bereich, Kompaktfassung und Auswahl nach Auftrag. Zuletzt eingelesen wurde es am 06.12., der Stand ist also veraltet.
- **Ein Adapter existiert bereits.** `Agenten/skills_abgleich.py` (Baustein 8) spiegelt Claude → Open WebUI mit Hash-Stand, Konflikterkennung (S03), Geheimnisprüfung (S02) und Deaktivieren statt Löschen (S05). Der Trockenlauf vom 11.12. ergibt 5/5 geprüft und 0 Fehler. Abweichende Kopien gibt es nicht.
- **Lücken gegenüber Teil B:**
  - keine Felder für Version, Fachgebiet, Abhängigkeiten, Berechtigungen, Prüfkriterien und Änderungsverlauf;
  - keine Versionsablage und kein Rückrollbefehl, nur einzelne `.bak`-Dateien von Hand;
  - kein Register „welcher Skill bei welchem Modell“.
- **Doppelung und Widerspruch:**
  - `baustein-zyklus` (7 Schritte) und die Masterplan-Redline (8 Grundsätze und 16 Schritte, Kapitel 01–16 in V3.2) beschreiben denselben Gegenstand verschieden fein.
  - Die neue 4-Phasen-Redline kommt als dritte Fassung dazu.
  - Wird sie einfach zusätzlich angelegt, gelten danach drei konkurrierende Methodiken. Das verbietet Teil J.

### 1.2 APORIA-Quellen (Teil D)

| Ort | Inhalt | Einordnung |
|---|---|---|
| `D:\Aporia_BauListe\Github\Aporia\Aporia\Info_material` | Git-Repository (HEAD `008c8647a`), **1 417 Markdown-Dossiers, 10,7 MB** | **Single Source of Truth (Vorschlag E1)** |
| … `\Alle_spezies_daten\{Biologische, Gigantische, Kosmische, Technologische, Mentale}` | 816 Dateien; je Spezies 01_Speziesdaten (Anatomie) · 02_Geschichte_Entwicklung · 03_Gesellschaft_Kultur · 04_Politik_Fraktionsbeziehungen · 05_Heimatwelt · Forschung · Gameplay · technologien | Spezies, Anatomie, Entwicklung, Kultur, Politik, Heimatwelt, Forschung, Technologie, Gameplay |
| … `\Himmels_körper\GesteinsPlaneten` | 366 | Heimatwelten und Planeten |
| … `\Flora & Fauna\Planeten` | 105 | Flora und Fauna je Planet |
| … `\Alle_rohstoff-daten` | 130 | Rohstoffe und Elemente |
| `…\Aporia\inhalte` | 53 md und erzeugte Webseiten | Websitetexte (Vorschlag: zweite Stufe) |
| `D:\Aporia_BauListe\<Kategorie>` (Spezies, Forschung …) | Bilder, `.gitkeep`, 541 kleine Platzhalter | keine Wissenstexte |
| `G:\VS_code_ordner\Aporia` | 5 Dateien (Waldfeen-Vorlagen, Nov.) | alter Entwurfsstand, nicht SSOT |
| `E:\Benutzerdaten\APORIA-*` | ZIP-Transfers, zurückgelegte Dossierdateien | Arbeitskopien, nicht SSOT |
| OWUI-Sammlung „APORIA Projekt“ | 41 Dateien Foundation-/Entwicklungsdoku aus `G:\…\Save_and_load_system` | Entwicklungswissen, **kein Weltwissen**, bleibt unverändert |

Befunde:
- Die Dateien tragen **keine Status-Kennzeichnung**. Nur 11 Dateien haben eine Zeile „Version:“ oder „Status:“. „Entwurf“, „geprüft“ und „Kanon“ lassen sich heute nicht unterscheiden.
- Im Repository sind **~2 800 Änderungen nicht eingecheckt** (ermittelt mit `git status`; künftig nur noch `git --no-optional-locks status`, damit der Index nicht neu geschrieben wird): 1 079 hinzugefügt, 748 geändert, 695 unverfolgt, 16 gelöscht. Es wird nur gelesen; Git-Befehle, die schreiben, sind ausgeschlossen.
- 141 Dossiers sind kleiner als 500 Byte, also Gerüste.

### 1.3 Wissenssynchronisierer (Teil E)

`Wissen/_Werkzeuge/openwebui_wissen_einspielen.py` erfüllt bereits:
- E1 Änderungen per SHA erkennen.
- E3 Prüfsumme.
- E4 nur Geändertes hochladen.
- E5 ersetzen.
- E6 Duplikate verhindern: Schlüssel je Datei.
- E7 Wiederaufnahme: Phasen `upload_offen` → `datei_gespeichert` → `add_offen`, verlorene Antwort per Referenzname wiederfinden und per SHA prüfen.
- E8 entfernen.
- E9 Stand atomar mit Sperre.
- E10 Abrufnachweis.

NEXUS nutzt die Funktion `_abgleichen(einzeldateien, ziel, manifest)` bereits wieder (`entwicklungsimport.py`).

Es fehlen:
- Projekt- und Dossierzuordnung (E2) und eine Revisionsnummer;
- die Metadaten je Eintrag;
- Status Entwurf, geprüft, Kanon und widerrufen;
- Quellen mit Unterordnern; heute nur flache Ordner, Dateiname als Schlüssel, `speziesdaten.md` gibt es 63-mal und `Wissensdaten.md` 366-mal (vom Prüfer nachgezählt);
- ein Vollständigkeitsabgleich ohne Upload (Teil F).

### Prüfen – Verbessern – Lernen (Phase 1)

- Ein neuer Synchronisierer wäre eine Parallelarchitektur. Verbesserung: Der vorhandene Kern wird über `einzeldateien` wiederverwendet, eine Kopie gibt es nicht.
- Eine neue Skill-Verwaltung wäre ebenfalls parallel. Verbesserung: `skills_abgleich.py` wird erweitert.
- Lernen: Der Kanonstatus lässt sich nicht aus den Daten ableiten. Er ist eine Entscheidung des Nutzers (E2) und wird nicht automatisch vergeben.

---

## Phase 2 – Zielarchitektur und Struktur (Teil B, C, E, F, G)

### 2.1 Skill-Foundation: eine Quelle, zwei Adapter

```
~/.claude/skills/<id>/SKILL.md        fachlicher Text (Claude Code liest ihn nativ)  ← einzige Quelle
~/.claude/skills/<id>/skill.json      Registereintrag (Teil B)                       ← neu
~/.claude/skills/<id>/references/*.md
        │  skills_abgleich.py (erweitert)
        ├──► Open WebUI /api/v1/skills  (Kopf mit Version + Text + references)   – vorhanden
        ├──► KI_Daten\Skills\_versionen\<id>\<version>\   Abzug je Version           – neu
        └──► NEXUS skills_register (nexus.db `skills`, + Spalte `meta`)   – vorhanden, erweitert
              freigegebene_version(id) → Version + Metadaten für Manager und Aufträge
```

`skill.json`:
- Pflichtfelder: `id`, `name`, `beschreibung`, `fachgebiet`, `version` (SemVer), `anwendung`, `regeln` (Verweis auf die Abschnitte in SKILL.md), `abhaengigkeiten`, `berechtigungen` (darf ausführen, lesen, schreiben), `pruefkriterien`, `herkunft`, `verlauf` (Liste aus Version, Datum, Änderung).
- Die Regeln stehen nur in SKILL.md, damit es keine zweite Wahrheit gibt.

Neue Fehlercodes:

| Code | Bedeutung |
|---|---|
| S09 | Inhalt geändert, aber Version nicht erhöht → nicht übertragen |
| S10 | `skill.json` ungültig. Fehlt die Datei (Altskill), gibt es nur einen Hinweis |
| S11 | Rückrollziel-Version unbekannt |

S06 und S07 sind im Register schon vergeben. Bei der Kreislaufprüfung habe ich das korrigiert; der erste Entwurf hatte sie doppelt belegt.

Rückrollen: `skills_abgleich.py --zurueck <id> <version>` holt den Abzug in die Quelle zurück und überträgt ihn.

### 2.2 Redline-Skill `nexus-redline` (Teil C)

- 4 Phasen und **alle 16 Schritte als Pflichttabelle** mit Nachweis je Schritt. Nach jeder Phase steht ein Pflichttor „Prüfen – Verbessern – Lernen“.
- **Sechs Tor-Entscheidungen**, übernommen aus Punkt 6 der Manager-Erweiterung: BESTANDEN, NACHBESSERUNG, ZURUECK zu Phase N, ERNEUTE_PRUEFUNG, ABLEHNUNG, MENSCHLICHE_FREIGABE. Ein fehlgeschlagener Test ist nie BESTANDEN.
- Rücksprungregeln mit Begründung. Bei einem offenen Blocker gibt es keinen Phasenabschluss.
- `references/redline_16_schritte.md` ordnet die 16 Masterplan-Kapitel den 4 Phasen zu (1: 01–04, 2: 05–10, 3: 11–13 und 15, 4: 14 und 16).
- `references/phasenprotokoll.md` ist die Vorlage für das Protokoll.

**Auflösung der Doppelung (Vorschlag E3):**
- `nexus-redline` wird die eine Methodik.
- `baustein-zyklus` wird auf Version 2.0 umgeschrieben und behält nur noch, was projektspezifisch ist: Ablage APORIA und KIZ, Nachweisstufen, Fehlercode-Präfixe, Berichtsvorlage. Für die Methodik verweist es auf `nexus-redline`.
- Erst damit gibt es keine konkurrierenden Abläufe mehr. Das ist ein Austausch eines produktiven Skills und braucht deine Freigabe.

### 2.3 APORIA-Weltwissen (Teil D, E, F)

```
D:\…\Info_material (SSOT, nur lesen)
   │ aporia_welt.py  (neu, schmal)
   │   1. Quellenmanifest: rglob *.md, Ausschlüsse; Dossier-ID aus relativem Pfad; Kategorie aus Ordner
   │   2. Index aporia_welt_index.json: Dossier-ID → sha, revision, status, git, mtime, sync
   │   3. Fassung nur bei neuem SHA: Metadatenkopf + Originaltext → Wissen\_Welt_Fassungen\<dossier-id>.md
   │   4. Geheimnisprüfung über NEXUS-datenfilter (P02 → „gesperrt“, kein Upload)
   │   5. openwebui_wissen_einspielen._abgleichen(einzeldateien=Fassungen, ziel=Sammlung, manifest=…)   ← vorhandener Kern
   │   6. Entfernen gelöschter und widerrufener Dossiers (ebenfalls mit Stand)
   │   7. --pruefen: Vollständigkeitsbericht ohne Upload (existiert / importiert / Revision / fehlt / veraltet / doppelt / fehlgeschlagen)
   ▼
Open WebUI Sammlung „APORIA Welt“ (neu, eigenständig, nur lokal; Cloud-Regel M05 unverändert)
```

Metadatenkopf je Eintrag (Teil E):
- `Dossier-ID`, `Projekt: APORIA`, `Kategorie`, `Revision`, `Quelle`, `SHA-256`, `Geändert`, `Wissensstatus`, `Git`.
- `Synchronisationsstatus` steht im Index und nicht im Kopf. Sonst würde jede Statusänderung einen neuen Upload auslösen.

Wissensstatus:
- Er kommt aus der Datei `aporia_wissensstatus.json`, die du pflegst (Muster → Status; Liste „widerrufen“).
- Ohne Eintrag gilt der Standard aus E2.

Revision:
- Sie zählt hoch, sobald sich der SHA ändert.
- Eine neue Änderungszeit mit gleichem Inhalt ergibt keine neue Revision und keinen Upload.

Automatischer Lauf:
- Der Aufruf `aporia_welt.py` wird in die vorhandene 30-Minuten-Schleife `wissen_abgleich_auto.bat` aufgenommen.
- Kein Dateiwächterdienst, also keine neue Dauerkomponente. Das ist eine Änderung am produktiven Betrieb und braucht deine Freigabe.

### 2.4 Abruf durch Agenten (Teil G) – Folgeblock

- Vorhanden ist der Themen-Router (`themen_router_filter.py`), der Sammlungen nach Thema zuschaltet.
- Plan: Eine Kategorie-Zuordnung je Agentenrolle (Spezies → speziesdaten und heimatwelt …) filtert die Abfrage der Sammlung nach `Kategorie`. Herkunft und Revision kommen aus dem Kopf jedes Treffers.
- Umsetzung erst, wenn die Sammlung befüllt und abgenommen ist (Block W3). Vorher gäbe es nichts zu messen.

### 2.5 Blöcke

| Block | Inhalt | Freigabe nötig |
|---|---|---|
| **W1** | `skills_abgleich` 2.0 (Register, Versionen, Rückrollen), `nexus-redline` 1.0, `baustein-zyklus` 2.0 als Entwurf, Verhaltenstests Rücksprung 3→2 und 4→1 mit qwen3 | Installation und Austausch: **ja** |
| **W2** | `aporia_welt.py`, Test gegen eine Test-Sammlung mit Neustart, verlorener Antwort, Löschung, Widerruf und unveränderter Datei; anschließend Erstbefüllung „APORIA Welt“ (~1 300 Dateien, lokal, geschätzt 1–2 h) | Erstbefüllung und Aufnahme in die Schleife: **ja** |
| W3 | Kategorie-Abruf je Agent, Router-Erweiterung, Abruf in frischem Chat | ja |

### Prüfen – Verbessern – Lernen (Phase 2)

- Gleichzeitigkeit („was kann gleichzeitig passieren“):
  - Wissensschleife und Handlauf: Sperrdatei je Stand, wie bisher.
  - Der Nutzer ändert Dossiers während des Laufs: Der SHA wird bei der Fassungsbildung bestimmt. Eine Änderung danach fällt beim nächsten Lauf auf.
  - Git-Checkout im Repository: nur lesen; gelöschte Dateien werden zu „geloescht“ und nicht stillschweigend weggelassen.
- Ressourcen: Die Embeddings laufen über bge-m3 auf der GPU. Die Erstbefüllung läuft nachts oder in einem freigegebenen Fenster, nicht parallel zum Benchmark.
- Lernen: Die Schreibrechte des Skills (`berechtigungen`) beschreiben nur. Durchgesetzt wird weiter über Richtlinie und Werkzeuge. Ein Skill vergibt keine Rechte (Teil H, Sicherheit).

---

---

## 3. Manager-, Prüf- und Lernarchitektur (Erweiterung vom 11.12.2026)

### 3.1 Bestand: Was es schon gibt (keine Parallelarchitektur)

| Aufgabe aus der Erweiterung | Vorhandene Komponente | Lücke |
|---|---|---|
| Aufträge verstehen, Auftrags-ID, Ziel, Projekt | `auftraege.py` (Auftragsvertrag v1, Checkpoints, Status), `warteschlange.py` (Abhängigkeiten, Sperren) | Pflichtfelder Skill-Version, Wissensrevisionen, Prüf- und Abnahmekriterien, Agentenrolle fehlen |
| Berechtigungen bestimmen und serverseitig durchsetzen | `richtlinie.py` (R0–R5, Modi, Not-Aus, Freigabeprotokoll) | – (wird genutzt, nicht ersetzt) |
| Redline-Skill bereitstellen | `skills_register.auswahl` / neu `freigegebene_version` | Bindung der Version an den Auftrag |
| Projektwissen und bestätigte Lernerfahrungen abrufen | `gedaechtnis.py`, `wissen_pruefen.py`, `lernbuch.korrekturen_fuer`, Wissenssammlungen | – |
| Modell nach Leistungsdaten wählen, mit Begründung | `router_v2.py`, `leistungsbuch.py` (Wilson, Vorzeichentest), `register_abgleich.py`, Pipe „Automatisch“ | Profil je **Fachgebiet**; Messwerte aus `bench_diagnose` fließen noch nicht ein (= AP26 B2) |
| Agentenrollen | `rollen.py` (Agentenregister, 15 Rollen) | Prüferrollen P1/P2 |
| Prüfen | `entwicklungspruefung.py` (objektiv), `qualitaet.py` (deterministisch), `lernbuch.lehrer_bewerten` (Lehrer-Schüler) | **zweistufige Prüferkette**, Unabhängigkeitsregel, Entscheidungsautomat |
| Fehler- und Erfahrungsarchiv | `fehlerbuch.py` (Ursache, Muster, Modell, Rolle), `lernbuch.py` (Stufen, Freigabe, Rückweg), `aenderungen.py` (Journal) | Felder fehlgeschlagene Versuche, erstellte Tests, Prüfer und Prüfergebnis, Skill-Version |
| Lernübernahme mit Freigabe | `lernbuch` vorschlagen → freigeben → zurücknehmen; Ebenen A–D aus AP26; **`schule.py`** (Regel gilt erst, wenn die Wiederholung mehr Aufgaben löst und keine verliert = Wirksamkeitsprüfung); `lehrbuch.py` (bestätigte Werkzeugläufe als Beispiele) | keine eigene Wirksamkeitsprüfung bauen: `schule.py` wird für M3 genutzt (Hinweis des Prüfers) |

### 3.2 Ziel: ein schmaler Manager über dem Bestand

```
Auftrag ──► manager.py (neu, nur Steuerung, keine Fachlogik)
             1 vorpruefung(): fehlerbuch-Muster, bestätigte Lösungen (lernbuch), passender Skill, Regressionstest, Risiken
             2 vertrag(): auftraege v2 mit skill_version, wissensrevisionen, rolle, pruef- und abnahmekriterien
             3 modellwahl(): router_v2 + leistungsbuch je Fachgebiet → Wahl mit Begründung (nie nach Name oder Größe)
             4 ausfuehren(): Agent arbeitet nach nexus-redline, schreibt Torprotokoll-Checkpoints
             5 pruefkette(): P1 Fachprüfung → P2 Prüfung der Prüfung → Entscheidungsautomat
             6 lernen(): fehlerbuch/lernbuch, Prüferwertung ins leistungsbuch (rolle = pruefer:<id>)
```

Serverseitige Durchsetzung (Punkt 10). Das sind Validatoren im Code, nicht im Prompt:
- **Tor-Validator** in `auftraege.status_setzen`: Ohne Torprotokoll für jede Phase gibt es keinen Status „erledigt“. Ein Tor mit offenem Blocker kann nicht auf BESTANDEN stehen.
- **Unabhängigkeitsregel:** P1 ≠ ausführendes Modell. P2 ≠ P1 und ≠ ausführendes Modell. Nach Möglichkeit eine andere Modellfamilie. Ein Prüfer kann seine eigene Bewertung nicht erneut als Prüfung einreichen. Durchgesetzt wird das über die IDs im Auftrag.
- **Entscheidungsautomat:**
  - Deterministische Testergebnisse gehen vor Modellurteilen. Ein roter Test ergibt nie BESTANDEN.
  - Ein offener kritischer Befund ergibt nie eine Freigabe.
  - Eine produktive oder sicherheitskritische Änderung ergibt MENSCHLICHE_FREIGABE.
- **Freigaben** bleiben bei `richtlinie.py` und beim Nutzer. Der Manager kann keine Freigabe erteilen.

### 3.3 Blöcke

| Block | Inhalt | Wiederverwendung | Freigabe nötig |
|---|---|---|---|
| M1 | Auftragsvertrag v2 (additive Felder) und Tor-Validator | `auftraege`, `richtlinie` | ja |
| M2 | Prüferkette P1/P2, Unabhängigkeitsregel, Entscheidungsautomat mit den 6 Entscheidungen | `lernbuch.lehrer_bewerten`, `entwicklungspruefung`, `qualitaet` | ja |
| M3 | Vorprüfung (bekannter Fehler, bestätigte Lösung, Skill, Regressionstest) und Lernübernahme in 9 Schritten mit Wirksamkeitsprüfung | `fehlerbuch`, `lernbuch`, `gedaechtnis` | ja |
| M4 | Leistungsprofil je Modell, Agent und Fachgebiet; Prüferwertung (übersehen, falsch positiv, unbegründete Freigabe) | `leistungsbuch`, `bench_*`. **Das ist zugleich AP26 B2**, kein eigener Block | ja |
| M5 | Die 12 Abnahmetests aus Punkt 13 auf dem installierten System | alle | – |

Kreislaufprüfung:
- AP26 B2 (Benchmark → Leistungsbuch) und M4 sind dieselbe Arbeit und werden zusammengelegt.
- Der Manager ersetzt weder die Pipe „Automatisch“ noch Router v2. Die Pipe bleibt Chat-Einstieg und Modellwahl je Nachricht; der Manager steuert **Entwicklungsaufträge** über `auftraege`.
- Die Redline-Tor-Entscheidungen des Skills und des Entscheidungsautomaten sind dieselben sechs Werte, eine Definition.

---

## 4. Stand der Umsetzung (11.12.2026)

| Teil | Nachweisstufe | Beleg |
|---|---|---|
| `nexus-redline` 1.0.0 (SKILL.md, 2 references, skill.json) | Implementiert, getestet (Bühne) | Strukturtest `w1_skill_foundation_test.py` 26/26 |
| Verhalten: Rücksprung 3→2, 4→1, Nachbesserung, Blocker, roter Test trotz Lob | Getestet (Bühne, lokal) | `w1_redline_verhalten_test.py`: qwen3:14b 5/5, qwen3:32b 5/5. Im ersten Lauf 6/8: Der Fall „Fehler in der aktuellen Phase“ war im Skill nicht eindeutig. **Rücksprung nach Phase 2 der Skillentwicklung**: die sechs Tor-Entscheidungen eingeführt, danach 10/10 |
| `skills_abgleich.py` 2.0 (skill.json, S09–S11, Versionsabzug, `--zurueck`, Register) | Implementiert, getestet (Bühne, nachgebildetes Open WebUI) | 26/26, darunter Rückrollen 1.1.0 → 1.0.0 |
| `skills_register.py` (Version und Metadaten aus skill.json, `freigegebene_version`) | Implementiert, getestet (Bühne) | K09, Regression `ap0312_test` 29/29 gegen die Bühnenfassung |
| `baustein-zyklus` 2.0 (Entwurf) | Implementiert (Bühne) | Fassung baut fehlerfrei; Austausch braucht E3. Rückweg: Abzug 1.0.0 der heutigen Fassung vorab, Rückrollen getestet (K22/K23) |
| Zuordnung `nexus-redline` zu allen Assistenten mit `baustein-zyklus` | Implementiert (Bühne) | `assistenten_einrichten.py`: aporia-planer, aporia-coder, projekt-assistent. `modelle_ordnen.py` ordnet allen Gruppenmodellen ohnehin alle aktiven Skills zu |
| Teil B für die übrigen 4 Skills (aporia-sitzungsstart, ki-zentrale-pflege, baustein-zuerst, context7-mcp) | **Offen** | bleiben bis zu einer eigenen Version ohne `skill.json` (Hinweis im Abgleich). Nach W1 erfüllen 2 von 6 Skills Teil B |

### 4.1 Unabhängige Prüfung W1 (11.12.2026, nur lesend)

Ergebnis: keine BLOCKER, 4 HOCH, 10 MITTEL. Tor-Entscheidung des Prüfers: NACHBESSERUNG, bei H2 ZURUECK zu Phase 2.

| Befund | Behebung | Beleg |
|---|---|---|
| H1 baustein-zyklus hatte keinen Rückweg auf 1.0.0 | Installationsschritt: Abzug 1.0.0 der heutigen Fassung vor dem Austausch | K22, K23 |
| H2 Assistenten hätten nur noch einen Verweis bekommen, `nexus-redline` war keinem Modell zugeordnet (**Rücksprung Phase 2**) | Zuordnung zu allen drei Assistenten mit `baustein-zyklus` | Bühnenfassung `assistenten_einrichten.py` |
| H3 Tippfehler in skill.json → Skill als „Quelle entfernt“ deaktiviert, Stand gelöscht | jeder vorhandene Quellordner zählt als gesehen | K19 |
| H4 Abzug vor dem Upload, Versionsnummer wieder vergebbar | Abzug erst nach erfolgreicher Übertragung, atomar; S12 bei abweichendem Inhalt | K16, K17, K18 |
| M5 S09 per `--rueckroll` umgehbar, Version senkbar | interner Rückrollmerker statt Schalter; Senken → S09 | K14, K15 |
| M6 S09-Hash über die Adapterfassung | Signatur über die Quelle (SKILL.md, skill.json ohne version/verlauf, references, scripts) | K20, K21 |
| M8 scripts/ nicht versioniert, fehlender Ordner → Absturz, `..` im Pfad | scripts/ im Abzug und beim Rückrollen; fehlender Ordner wird angelegt; Name und Version werden geprüft | K24, K25, K26 |
| M11 Redline: kein Vorrang, keine Eskalation, Schlupfloch „Test fehlerhaft“, Freigabe nach Tor 2 | Vorrangfolge, Eskalation nach 3 Versuchen, Testfehler nur deterministisch und unabhängig bestätigt, Freigabe nach Tor 2 bei produktiven Änderungen | Verhaltenstest 20/20 (alle 6 Entscheidungen, R6–R10 neu) |
| M12 K10 lief mit dem echten Schlüssel oder wurde übersprungen | Dummy-Schlüssel im Temp-Ordner | K10 |
| M13 `schule.py` und `lehrbuch.py` übersehen | Bestand ergänzt, M3 nutzt `schule.py` | Abschnitt 3.1 |
| N baustein-zyklus 2.0: „eindeutiger Fehlercode“ abgeschwächt, Torprotokoll fehlt in der Vorlage | Wortlaut wiederhergestellt, Abschnitt in `vorlagen.md` ergänzt | – |

**Restpunkte, bewusst offen:**
- **M7:** Das Register übernimmt die Quellfassung auch dann, wenn Open WebUI die Übertragung abgelehnt hat (S03/S09). `freigegebene_version` darf deshalb erst in M1 an Aufträge gebunden werden, und zwar mit Abgleich gegen den Abgleichstand (`owui_hash`, `version`). Bis dahin nutzt kein Aufrufer die Funktion.
- **M9:** Nach `ALTER TABLE` scheitert die **alte** `skills_register.py` beim Einlesen. Der Rückweg ist deshalb nur mit DB-Sicherung vollständig: Vor der Installation wird `nexus.db.vorW1.bak` angelegt, und der Rückweg stellt sie mit zurück.
- **M10:** Die Installation läuft, während die 30-Minuten-Schleife aktiv sein kann. Gelöst wird das durch atomares Umbenennen der Skillordner; ein halb kopierter Ordner wird nie gelesen.
- In der Pipe „Automatisch“ bekommen Modelle den Skilltext nur, wenn ein Assistent ihn zugeordnet hat. Die Grundmodelle bekommen ihn über `modelle_ordnen.py`, und zwar erst bei dessen nächstem Lauf.

### 4.2 Installationsablauf W1 (erst nach Freigabe)
1. Sicherungen `.vorW1.bak` anlegen: `skills_abgleich.py`, `skills_register.py`, `assistenten_einrichten.py`, `Skills/skills_stand.json`, `nexus.db`; den Ordner `~/.claude/skills/baustein-zyklus` vollständig kopieren und Abzug `_versionen/baustein-zyklus/1.0.0` anlegen.
2. Skripte kopieren und die Syntax prüfen.
3. `nexus-redline` und `baustein-zyklus` 2.0 als Punktordner bereitstellen und atomar umbenennen.
4. `python Agenten/skills_abgleich.py` ausführen, danach `python Assistenten/assistenten_einrichten.py`.
5. Auf der installierten Fassung prüfen: Tests W1 (Struktur und Verhalten), `ap0312_test`, Registrierung in Open WebUI (Version im Kopf, Zuordnung).
6. Rückweg nachweisen: zurück auf die Sicherungen, dann wieder installieren.
7. Claude Code: In einer neuen Sitzung muss `nexus-redline` in der Skill-Liste erscheinen. Das kann nur der Nutzer bestätigen.
| APORIA-Weltwissen W2 | Geplant | wartet auf E1 und E2 (offener Blocker nach Redline) |
| Manager M1–M5 | Geplant | Abschnitt 3 |

## Entscheidungen, die nur du triffst

| Nr. | Frage | Vorschlag |
|---|---|---|
| E1 | SSOT für Weltwissen | `D:\Aporia_BauListe\Github\Aporia\Aporia\Info_material`; `inhalte/` später |
| E2 | Standardstatus ohne Eintrag | **Entwurf**. „geprüft“ und „Kanon“ nur über deine Statusdatei. Eingecheckt ja/nein steht zusätzlich als Git-Feld im Kopf, wird aber nicht als Prüfung gewertet |
| E3 | `baustein-zyklus` ersetzen oder parallel? | ersetzen durch 2.0 (projektspezifisch) und auf `nexus-redline` verweisen |
| E4 | Gerüste < 500 Byte | importieren, Status „Entwurf“, im Bericht als Gerüst markiert |
