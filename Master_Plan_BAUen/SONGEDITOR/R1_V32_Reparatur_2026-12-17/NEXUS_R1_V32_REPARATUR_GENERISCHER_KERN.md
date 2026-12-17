# NEXUS R1 V3.2 – Generischer Produktionskern + Musikreparatur als erste Abteilung

**Stand:** 17.12.2026 · **Ersetzt:** R1 V3.1 · **Umsetzungsstand:** Stufe 1 + H1–H5 umgesetzt und GETESTET – NICHT ABGENOMMEN (siehe README.md / Abschlussbericht)

Dieses Dokument ist der verbindliche, überarbeitete Plan. Er wurde vor der Umsetzung gegen den echten Code geprüft (Teil A) und um die Anforderung des Nutzers ergänzt: *Implementierungen müssen auch für andere Systeme nutzbar sein – Ziel: selbstlernende Agenten.* Teil C enthält die fünf Hochrisiken des Nutzers mit der gebauten Lösung.

---

## Context

Der Nutzer hat R1 V3.1 (Musikreparatur auf dem NEXUS-Auftragskern) vorgelegt und möchte ihn prüfen und verbessern lassen. Wichtigster Punkt: Was in R1 gebaut wird, soll auch in **anderen Systemen** nutzbar sein (DaVinci, Blender, Software, Veröffentlichung, später andere Projekte als APORIA). Das langfristige Ziel sind **selbstlernende Agenten**.

V3.1 ist fachlich sehr gründlich (Fencing, Crash-Matrix, Outbox, Pfadsicherheit). Der Abgleich mit dem echten Code in `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\NEXUS` zeigt aber drei grundsätzliche Schwächen:

1. **Er ist musikzentriert gebaut und erst am Ende (R1.13) verallgemeinert.** Die Verträge kommen nach der Implementierung. Dadurch landet Generisches in `musik_reparatur.py` und muss später wieder herausgelöst werden.
2. **Mehrere Annahmen widersprechen dem Code** (siehe Befund). Ohne Korrektur entstehen genau die verbotenen „zweiten Wahrheiten“.
3. **Der Lernkreislauf ist nur halb geplant.** Erfahrungen werden gesammelt, aber es fehlt der Weg zurück zum Agenten (Feed-forward) und die Messung, ob eine Verbesserung wirkt. Ohne das ist es ein Protokollsystem, kein selbstlernendes System.

Ergebnis dieser Arbeit: ein überarbeiteter, verbindlicher Plan **R1 V3.2** als Markdown-Datei (ersetzt V3.1). Noch keine Code-Änderung.

---

## Teil A – Prüfbefund (am Code belegt, 17.12.2026)

| # | Plan V3.1 sagt | Code zeigt | Folge |
|---|---|---|---|
| A1 | Vertrag v1 mit `auftragstyp`, `abteilung`, `ziel_ref`, `art` verwenden (§4.6) | `vertraege/auftrag.schema.json` kennt diese Felder nicht; `auftraege.pruefen()` meldet „Feld unbekannt“ → **J01**. `projekt_id` ist fest auf `APORIA/HANDEL/KIZ/keins` begrenzt. `wiederholungsbudget` hat max. 3, Standard 3 (Plan: 2) | Eine Schemamigration v1→v1.1 ist **Pflicht**, keine Option. `projekt_id`-Enum blockiert andere Systeme → Projekte in Register auslagern |
| A2 | Anlegen + Einreihen in einer Transaktion (§4.5) | `auftraege.anlegen()` und `warteschlange.einreihen()` öffnen je eine eigene Verbindung; zwei Tabellen (`auftraege`, `warteschlange`) mit **doppeltem Status** | Es gibt bereits zwei Zustandsspalten. Zuerst festlegen: `auftraege.status` ist die Wahrheit, `warteschlange.status` wird abgeleitet oder in einer gemeinsamen Funktion `auftrag_einreihen()` in einer Transaktion geschrieben |
| A3 | J04-Idempotenz nutzen; fehlgeschlagen → erneut erlauben (§4.4) | `schluessel` ist `UNIQUE` in `auftraege` → ein erledigter **oder fehlgeschlagener** Auftrag mit gleichem Schlüssel blockiert für immer; `einreihen` prüft J04 nur per ID | Wiederholung = Übergang `fehlgeschlagen→wartend` am **selben** Auftrag mit neuem `versuch_id` (Übergang existiert bereits in `UEBERGAENGE`), kein neuer Auftrag. Neuer Auftrag nur bei neuer Zielrevision |
| A4 | Neue GPU-Sperre `.gpu.lock` (§6.1) | `warteschlange.py` hat schon `PROFILE` (inkl. `gpu_exklusiv`), Tabelle `reservierungen` und `sperren_arbeitsbereich`. `musiklauf_sperre.py` ist eine Dateisperre **pro Ablage** (`.musiklauf.lock`), nicht pro GPU | `.gpu.lock` wäre die zweite Ressourcenwahrheit. Wahrheit = `reservierungen` in `nexus.db`. Die Dateisperre bleibt nur als prozessübergreifender Schutz für Wege, die (noch) nicht über die Warteschlange laufen, und wird **innerhalb** einer Ressourcen-API gesetzt |
| A5 | `wiederaufnahme()` wiederverwenden (§9.1) | `wiederaufnahme()` setzt bei `ergebnis_vorhanden` direkt `fertig(ok=True)` – **ohne Validierung**, ohne Manifest-Prüfung | Widerspricht §8.6 („keine Vorwärtsübernahme allein aufgrund…“). Muss um einen Validierungs-Hook des Handlers erweitert werden |
| A6 | Lease/Fencing neu (§7) | Kein Lease, kein Heartbeat, keine Generation im Kern. `songserie_steuerung.py` hat eigene Laufverwaltung | Bestätigt: neu im **Kern**, nicht im Musikadapter |
| A7 | Statusrevision persistent (§10.3) | Kein Revisionsfeld; Checkpoints als JSON-Liste in `daten` (wächst unbegrenzt) | Eigene Tabelle `ereignisse` (append-only, `seq INTEGER PRIMARY KEY`) = Revision + Historie + Outbox in einem |
| A8 | Konsolenfenster an 4 Stellen (§3.1) | 128 `subprocess`-Aufrufe (ohne Tests/Sicherungen), nur 17 mit `CREATE_NO_WINDOW` | Umfang größer als geplant; Wächtertest zuerst schreiben, dann Liste abarbeiten |
| A9 | Lernsystem = `fehlerbuch` + `lernbuch` + B8 (§14) | Es gibt zusätzlich `leistungsbuch.py` (Wilson-Rangfolge, A/B-Vorzeichentest), `training/regelkandidaten.py`, `training/messlauf.py` (Kandidat vs. Basis), `training/gedaechtnis.py` (Embeddings), `training/bewertung.py` (B8), `skills_register.py`, `lehrbuch.py`, `schule.py`, `arbeitsgedaechtnis.py`, `lernbuch.korrekturen_fuer()` | Großer Teil des Lernkreislaufs **existiert schon**, aber verstreut. R1 muss sie anbinden, nicht neu bauen. Gefahr: §14 baut sonst parallel nach |
| A10 | `fehlerbuch`-Deduplizierung (§14.3) | Standardschlüssel = `sha256(quelle|auftrag_id|modell|beleg)` – kein `versuch_id`; zwei gleiche Fehler in zwei Versuchen desselben Auftrags werden zu **einem** | Schlüssel muss `ereignis_id` (Job+Versuch+seq) sein; `muster` getrennt (Feld existiert bereits) |
| A11 | Reparatur ist neu | `*.vorReparatur.bak` für `songserie_steuerung.py`, `musikauftraege.py`, `chat_werkbank.py`, HUD existiert → es gibt bereits eine Reparaturfunktion (R1 V2) | R1.0 muss den vorhandenen Reparaturweg kartieren und **migrieren**, nicht daneben bauen |

---

## Teil B – Verbesserungen für V3.2

### B1. Architektur umdrehen: Kern zuerst, Musik als Adapter („Contract-first“)

Drei Schichten mit harter Importregel (Test prüft das per AST):

```text
NEXUS/kern/        generisch, kennt keine Abteilung
  auftrag, warteschlange, arbeiter, prozess, ressourcen,
  uebernahme (Artefakt-Transaktion), ereignisse (Revision/Outbox),
  erfahrung (Lern-Andockpunkt), recovery
NEXUS/vertraege/   auftrag 1.1, abteilung 1, handler 1, ereignis 1, erfahrung 1, artefakt 1
NEXUS/abteilungen/<abteilung>.json   + Adapter-Modul (z. B. Agenten/musik_reparatur.py)
```

- `kern` importiert **nie** `abteilungen` oder `Agenten`. Adapter importieren nur `kern`.
- Bestehende Dateien bleiben am Ort; `kern/` darf zunächst dünne Fassaden über `auftraege.py`/`warteschlange.py` sein (kein Großumzug, entspricht §15.1).
- Der Abteilungsvertrag (alt R1.13) wird zu **R1.2** vorgezogen.

### B2. Handler-Vertrag (das zentrale Wiederverwendungsstück)

Jede Abteilung liefert einen Handler mit festem Lebenszyklus; der Kern ruft nur diese Methoden:

| Methode | Zweck | Musik | DaVinci (später) |
|---|---|---|---|
| `zielrevision(ziel)` | Hash der Eingaben | Liedtext+Stil+Stimme | Timeline+Assets |
| `ressourcenbedarf(auftrag)` | Profil, Speicher, Timeout je Phase | `gpu_exklusiv` | `gpu_exklusiv` |
| `vorbereiten(ctx)` | Arbeitsordner, Eingaben | `.neu_*` | Projektkopie |
| `ausfuehren(ctx)` | erzeugt nur Arbeitsfassung, meldet Ereignisse über `ctx.melden()` | Voice Library | Render |
| `validieren(ctx)` | technische Prüfung → strukturiertes Ergebnis | `qualitaet.audio_pruefen` | ffprobe |
| `artefakte(ctx)` | Liste (Quelle→Ziel, Prüfsumme) für die generische Übernahme | Songordner | Exportdatei |
| `metadaten_uebernehmen(ctx)` | fachliche Wahrheit atomar aktualisieren | `serie.json` | Projektdatei |
| `fehler_klassifizieren(exc)` | → Fehlerklasse aus §5.5 | | |
| `erfahrungsmerkmale(ctx)` | Merkmale für das Lernsystem | Modell, Stimme, Strategie | Codec, Preset |

`ctx` liefert Job-ID, Versuch-ID, Fencing-Token, Logger, `melden()`, `abbruch_angefordert()`. Die **Übernahme (§8) wird generisch im Kern** (`kern/uebernahme.py`) gebaut: Manifest, Phasen, Sicherung, Recovery-Matrix gelten dann für jede Abteilung – Musik liefert nur `artefakte()` und `metadaten_uebernehmen()`.

Handler werden nur über eine **feste Registrierungstabelle im Code** aufgelöst (Abteilungs-JSON nennt den Namen, nicht einen Dateipfad) – erfüllt §15.3.

### B3. Generalitätsnachweis als Abnahmekriterium

Neues Kriterium: Der Kern läuft mit **zwei** Abteilungen ohne eine Zeile Kernänderung:
1. `musik` (echt),
2. `probe` – ein Ersatz-Handler (erzeugt Testdatei, kann gezielt hängen/abstürzen/falsch validieren). Dient zugleich als Werkzeug für alle Fehlerinjektions- und Dauertests (§17, §18), statt Musik dafür zu missbrauchen.

Optional als dritter Nachweis: den bestehenden Entwicklungsauftrag (`aporia-coder`, `nexus.auftragsvertrag/1`) lesend über dieselbe Ereignis-/Erfahrungsschicht laufen lassen.

### B4. Schemamigration Auftrag 1.1 (statt „falls nötig“)

- Additive Felder: `auftragstyp`, `abteilung`, `ziel_ref` (object), `versuch_id`, `prioritaet`, `vertrag_version`.
- `projekt_id`: Enum → Prüfung gegen ein Projektregister (`vertraege/projekte.json`), damit neue Systeme ohne Schemaänderung dazukommen.
- `wiederholungsbudget`: Bedeutung festlegen = **zusätzliche** Versuche nach dem ersten; Musik setzt 2.
- `pruefen()` bleibt streng; alte Aufträge ohne neue Felder bleiben gültig (Test mit Bestandsdaten aus `nexus.db`-Kopie).

### B5. Eine Ereignistabelle statt drei Mechanismen

`ereignisse(seq INTEGER PRIMARY KEY AUTOINCREMENT, db_generation, job_id, versuch_id, fencing, art, daten, zeit, uebertragen_an)`

- `seq` = globale Statusrevision (ersetzt §10.3-Konstrukt), monoton, in derselben Transaktion wie die Statusänderung.
- Historie (§10.5), Ergebnismeldungen fürs HUD (§12.7), Banner-Trigger (§13.4) und **Lern-Outbox** (§14.9) lesen dieselbe Tabelle per Cursor (`seit=seq`). Kein zweites Journal, keine JSONL-Alternative nötig.
- Checkpoints wandern aus der wachsenden `daten`-JSON in diese Tabelle (Größenproblem gelöst); `daten.checkpoints` enthält nur noch den letzten Stand.
- `db_generation` (zufällige ID, neu nach Restore) löst §10.4.
- Aufbewahrung: alte Fortschrittsereignisse verdichten, Abschluss-/Fehler-/Erfahrungsereignisse nie.

### B6. Ressourcen: eine Wahrheit

- Wahrheit = `warteschlange.reservierungen` + `PROFILE`. Neue Profile statt neuer Sperren (z. B. `musik_render`, `training`).
- `kern/ressourcen.reservieren(profil, besitzer, fencing)` als Kontextmanager: (1) DB-Reservierung in kurzer Transaktion, (2) danach Dateisperre `musiklauf_sperre` für Altwege, (3) Freigabe in umgekehrter Reihenfolge. Diese Reihenfolge ist die verbindliche Sperrreihenfolge aus §6.3; Song-/Commit-Sperren kommen immer danach.
- Serie, Werkbank, Stimmen-Training laufen in R1 zumindest durch diese API (auch wenn sie noch keine Aufträge sind) – sonst bleibt die Konkurrenz ungeschützt.
- Ollama/Fremd-GPU: gemessener freier VRAM (bereits Parameter von `naechster()`) bleibt der Schutz; Einschränkung dokumentieren.

### B7. Lernkreislauf schließen (Kern des Ziels „selbstlernende Agenten“)

Der Plan sammelt Erfahrung; V3.2 ergänzt die drei fehlenden Glieder und bindet **vorhandene** Module an:

```text
Ereignis (kern/ereignisse)                      neu: einheitlicher Erfahrungsvertrag
  → fehlerbuch.erfassen(schluessel=ereignis_id, muster=…)   vorhanden, Schlüssel korrigieren (A10)
  → leistungsbuch (Strategie-/Modell-Erfolgsquote, Wilson)   vorhanden, um Dimension „strategie“ erweitern
  → Kandidat: lernbuch.vorschlagen / training.regelkandidaten   vorhanden, Schwelle ≥3 Vorfälle
  → Prüfung: training.messlauf (Kandidat vs. Basis) bzw. probe-Abteilung   vorhanden
  → Freigabe: lernbuch.freigeben (Nutzer/Rolle)   vorhanden
  → FEED-FORWARD: Handler/Agent fragt vor Ausführung      NEU
        kern/erfahrung.empfehlung(abteilung, auftragstyp, merkmale)
        → freigegebene Regeln + beste Strategie + bekannte Fallen
        (nutzt lernbuch.korrekturen_fuer, leistungsbuch.fuer_router, training.gedaechtnis.kontexte)
  → WIRKSAMKEIT: nach N Anwendungen automatischer Vorher/Nachher-Vergleich  NEU
        (leistungsbuch.vergleich / vorzeichentest); unwirksam → Rücknahme vorschlagen
```

Regeln dazu:
- Erfahrungsvertrag `vertraege/erfahrung.schema.json` ist **abteilungsneutral** (Merkmale als Schlüssel-Wert-Paare, Abteilung liefert sie über `erfahrungsmerkmale()`).
- Jede angewendete Empfehlung wird im Auftrag vermerkt (`angewendete_regeln`) – sonst ist Wirksamkeit nicht messbar.
- Autonomiestufen aus `lernbuch.STUFEN` (L0–L5) nutzen: R1 erlaubt automatisch nur L0–L1 (Strategiewahl innerhalb freigegebener Rezepte, z. B. „bei VOICE_MODEL_NOT_AVAILABLE zuerst Ersatzstimme“); alles darüber braucht Freigabe. Erfüllt §14.10.
- Bewertungen (B8) an `(song_id, fassung_hash)` binden – bestehendes `training/bewertung.py` prüft das bereits teilweise (`_fassung`); nur verifizieren.

### B8. Weitere Korrekturen am Plan

- **Umfang staffeln** (20 Bausteine sind ein Risiko für den Sofortnutzen):
  - **Stufe 1 – Sofortnutzen:** R1.0, Konsolenfenster, Kern-Verträge+Schema 1.1, Ereignistabelle, Warteschlange/Batch, Worker (Lease ohne Fencing-Übernahme: bei Lease-Ablauf blockieren statt übernehmen), generische Übernahme, Musikadapter, HUD/Ring/Banner, Open-WebUI-Aktionen. → Nutzerprobleme aus §0.1 gelöst.
  - **Stufe 2 – Robustheit:** Fencing-Übernahme, vollständige Crash-Matrix, Job Objects, Dauertest.
  - **Stufe 3 – Lernen & Generalität:** Feed-forward, Wirksamkeit, Probe-Abteilung als 2. Abteilung, Konzern-Dokumentation.
  Jede Stufe hat eigene Abnahme; „Getestet“ ≠ „Abgenommen“ bleibt.
- Fehlercodes: `RP` nur für Musikadapter; Kern bekommt eigenen Präfix (`K…`), damit andere Abteilungen sie teilen. Bestehende `J…/G…` bleiben.
- §9.1: `wiederaufnahme()` um `handler.validieren` erweitern (A5).
- §3: Wächtertest **vor** der Umstellung schreiben (zeigt die 111 offenen Stellen), Ausnahmen per Kommentar-Marker.
- §17.2 „Zwei Steuerungsinstanzen“: Einzelinstanz über Port 8790 + Lease erzwingen, nicht nur testen.
- §20: Produktionsabnahme mit Thalassoiden bleibt, aber Fehlerinjektion ausschließlich mit `probe`-Abteilung und `NEXUS_DB`-Testkopie (Umgebungsvariable existiert bereits).
- §13.6: Zusätzlich prüfen, dass ein Agent die **Empfehlung** (`empfehlung()`) im Chat abrufen kann – Nachweis, dass Lernen beim Agenten ankommt.
- Neue Abnahmekriterien: (a) Importregel-Test grün, (b) Probe-Abteilung läuft ohne Kernänderung, (c) mindestens eine freigegebene Lernregel wurde per Feed-forward angewendet und ihre Wirkung gemessen (oder ehrlich als „noch zu wenige Fälle“ ausgewiesen).

---

## Teil C – Nutzer-Nachtrag: fünf Hochrisiken mit verbindlicher Lösung (vor Implementierung)

| # | Schwachstelle | Lösung (wird so gebaut) | Nachweis-Test |
|---|---|---|---|
| H1 | Schema 1.1 | Vorher alle Leser/Schreiber inventarisieren (`grep` auf `auftraege.anlegen/lesen/liste/status_setzen/pruefen`, `auftrag.schema.json`, Tool/Pipe/HUD/`auftragsuebersicht`). Neue Felder nur **optional**; fehlendes `vertrag_version` = 1.0. `projekt_id` prüft gegen `vertraege/projekte.json`, die die alten vier Werte enthält. | `schema11_kompat_test.py`: (a) jede Zeile einer **Kopie** der echten `nexus.db` besteht `pruefen()`, (b) alter Auftrag ohne neue Felder anlegbar, (c) neuer Auftrag mit 1.1-Feldern anlegbar, (d) unbekanntes Feld weiter J01; dazu alle Bestandstests (`ap01*`, `ma3_auftraege`, `warteschlange`, `ue1_auftragsuebersicht`, `ap0306`) grün |
| H2 | Doppeltes Statusfeld | **`auftraege.status` ist führend.** `warteschlange.status` wird zum Spiegel, den nur `kern/zustand.setzen(aid, neu, fencing=…)` in **einer** `BEGIN IMMEDIATE`-Transaktion zusammen mit `auftraege` und dem Ereignis schreibt (gleiche `nexus.db` – in R1.0 bestätigen). Alle `UPDATE warteschlange SET status` in `warteschlange.py` (`starten`, `fertig`, `wiederaufnahme`, `_entwicklungsuebergabe`) laufen über diese Funktion. Einmalige Abgleich-Migration meldet und repariert Abweichungen (Bericht, keine stille Korrektur). | `zustand_einwege_test.py`: AST-Wächter – kein direkter Status-Schreibzugriff außerhalb `kern/zustand`; Abweichungs-Injektion wird erkannt; Absturz zwischen den zwei Updates unmöglich (eine Transaktion) |
| H3 | Doppelte Reservierungen | Genau ein Weg: `kern/ressourcen.reservieren(besitzer, profil, fencing)` als Kontextmanager. `reservierungen.id` = Besitzer-ID (PRIMARY KEY) → **idempotent**: gleicher Besitzer+gleiches Fencing gibt vorhandene zurück, gleicher Besitzer mit älterem Fencing wird abgelehnt. Kapazitätsprüfung + INSERT in einer `BEGIN IMMEDIATE`. Altwege (Serie, Werkbank, Stimmen-Training) erhalten Besitzer `lauf:<art>:<uuid>` und gehen ebenfalls hindurch; `musiklauf_sperre` wird nur noch **innerhalb** dieses Kontextmanagers gesetzt. `warteschlange.starten/_freigeben` werden darauf umgestellt. | `ressourcen_einweg_test.py`: Doppelaufruf gleicher Besitzer → 1 Zeile; 2 Besitzer bei exklusiv → zweiter blockiert; 20 parallele Prozesse → nie Überbuchung; altes Fencing kann nicht freigeben; Absturz → Recovery räumt verwaiste Reservierung nur ohne lebenden Besitzer |
| H4 | Recovery-Validierung | `kern/recovery.pruefen(manifest)` vor jeder Vorwärtsübernahme, in dieser Reihenfolge: Manifest-Schema+eigene Prüfsumme → Eigentümer (`job_id`, `versuch_id`, Fencing = aktuell gültig) → Zielrevision gegen aktuelle `serie.json` **unter Song-Sperre** → Artefakt-Prüfsummen (alt/Sicherung/neu) → Metadaten-Konsistenz → zuletzt `handler.validieren` (Audio). Ergebnis nur `fortsetzen` / `zurueckrollen` / `blockieren` gemäß Matrix §8.6. `warteschlange.wiederaufnahme()` setzt nicht mehr direkt `fertig(True)`, sondern ruft diese Prüfung. | `recovery_validierung_test.py` (Probe-Abteilung, Test-DB): je ein Fall pro Prüfstufe fällt durch → nie `erledigt`; Doppel-Recovery idempotent |
| H5 | Auth/Rollen vor Open WebUI | Eigener Baustein **vor** R1.11. Vorher prüfen, was `songserie_steuerung.py` heute hat (Origin/Host). Lösung: lokales Geheimnis `KI_Daten/NEXUS/.steuerung_token` (nur Benutzer-ACL, nie geloggt); Agent/Tool sendet `Authorization: Bearer` (Token in Tool-Valves); Browser-HUD erhält pro Sitzung ein CSRF-Token im same-origin ausgelieferten HTML, Pflicht bei POST; Origin/Host-Prüfung bleibt zusätzlich. Danach **einheitlich** `rollen.py`/`rollen_register.json`-Prüfung pro Aktion (Lesen / Einreihen / Abbrechen / Pause / Prio). Rolle `musik-studio` mit Minimalrechten wird angelegt – du hast mit diesem Auftrag die Umsetzung freigegeben; die genaue Rechteliste steht im Bericht. | `steuerung_auth_test.py`: ohne Token 401, falscher Token 401, fremder Origin 403, fehlende Rolle 403, gültig 200; Token erscheint in keinem Log; `ap0301b` danach grün |

---

## Teil D – Umsetzung (vom Nutzer beauftragt)

**Umfang dieses Durchgangs = Stufe 1 aus B8 plus H1–H5.** Stufe 2/3 (vollständige Fencing-Übernahme, Job Objects, 2-h-Dauertest, Feed-forward/Wirksamkeit) wird nur so weit gebaut, wie Zeit bleibt, und sonst im Bericht ehrlich als offen geführt.

Reihenfolge (jeweils nach Skill `baustein-zyklus`: sichern `.vorR1V32.bak`, bauen, Tests inkl. Negativtests, nächster Baustein erst bei Grün):
1. **R1.0** Bestandsaufnahme: Reparaturweg aus `*.vorReparatur.bak` kartieren, Leser/Schreiber-Inventar (H1), Status-Schreibstellen (H2), Auth-Ist (H5), Ausgangsmessung, SQLite-Backup-API-Sicherung von `nexus.db` + `serie.json` mit SHA-256-Manifest `Agenten/R1_Sicherung_<Zeit>.json`.
2. **R1.1** Wächtertest Konsolenfenster → offene Aufrufe auf `CREATE_NO_WINDOW` umstellen.
3. **R1.2** Verträge: `auftrag` 1.1 (H1), `projekte.json`, `abteilung`, `handler`, `ereignis`, `erfahrung`; `abteilungen/musik.json`, `abteilungen/probe.json`.
4. **R1.3** `kern/zustand` + Ereignistabelle (H2, B5), Warteschlange/Batch/Abbrechen/Pause/Prio.
5. **R1.4** `kern/ressourcen` (H3), Altwege anbinden.
6. **R1.5** `kern/arbeiter` (ein Thread, wecken, Heartbeat, Lease + Fencing-Zähler; bei Ablauf blockieren).
7. **R1.6/7** `kern/uebernahme` + `kern/recovery` (H4), Probe-Handler.
8. **R1.8/9** Musikadapter `Agenten/musik_reparatur.py` (Song-ID, Zielrevision, Handler) + `stapel_stand`, API additiv.
9. **R1.14a** Auth/Rollen (H5) – **vor** Open WebUI.
10. **R1.10/11** HUD/Ring/Verzeichnis/Banner, `nexus_steuerung_tool.songserie` erweitern, über vorhandenen Installationsweg einspielen.
11. **R1.12 (Basis)** Fehlerbuch-Schlüssel = Ereignis-ID, Outbox-Cursor → fehlerbuch/lernbuch; Feed-forward `kern/erfahrung.empfehlung()` sofern Zeit.
12. **R1.17** Vollregression (`regression.ps1` + Liste §19), bekannte Fremdfehler getrennt.
13. **R1.18** Reale Abnahme nur soweit ohne Risiko möglich (Thalassoiden einreihen, Fortschritt, Ring); gewaltsame Absturztests nur mit Probe-Abteilung/Test-DB.

Tests laufen mit `KI_Daten\OpenWebUI\app\.venv\Scripts\python.exe`, Fehlerinjektion mit `NEXUS_DB`=Testkopie.

## Teil E – Abschluss und GitHub

1. Plandokument V3.2 schreiben: `E:\AI Programms\VSCODE PLANUNG\OPENWEBUI TRAINING\Master_Plan_BAUen\NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md` (Teile A–D eingearbeitet, Struktur §0–§24 von V3.1).
2. Abschlussbericht `KI_Daten\Agenten\Baustein_R1_V32_Reparatur_Abschlussbericht.md` mit Inhalten aus §21.1, Kopfkennzeichnung **„Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)“**, Soll-Ist-Matrix inkl. H1–H5, offene Punkte ehrlich gekennzeichnet; anschließend in VS Code öffnen.
3. GitHub (Repo `OPENWEBUI TRAINING`, origin `PfilioOkeanos/Nexus_01`): Ordner `Master_Plan_BAUen/SONGEDITOR/R1_V32_Reparatur_2026-12-17/` mit README (= Bericht), Patch aus den `.vorR1V32.bak`-Sicherungen, Plan V3.2; Masterplan-Stand am Ende von `MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md` ergänzen. **Nur eigene Dateien stagen** (im Repo liegen fremde offene Änderungen), keine Geheimnisse/Token/DB. Commit mit Co-Authored-By-Zeile, Push auf den bisher genutzten Zweig `main` wie bei B1–B9.
4. Gedächtnisnotiz `reference-ki-zentrale-lokal.md` um R1-Stand ergänzen.

## Verifikation

- Alle neuen Tests (H1–H5, Wächter, Ressourcen, Recovery, Auth, Probe-Abteilung) + Vollregression mit tatsächlicher Ausgabe im Bericht; nicht ausgeführte Tests als „nicht ausgeführt“.
- Generalität: Probe-Abteilung durchläuft Einreihen→Worker→Übernahme→Recovery ohne Kernänderung; Importregel-Test grün.
- Real: Steuerung neu laden, `/api/version`, „Alle Fehler reparieren“ reiht ein, Ring/Banner zeigen echten Stand, kein Konsolenfenster.
- Rückrollweg: Wiederherstellung aus `.vorR1V32.bak` + DB-Sicherung einmal auf Testkopie geprüft.
