---
titel: "NEXUS – Konsolidierter Implementierungsplan V0.4: Digitale Konzern-Foundation, lernende Agenten und Musik-/Videoproduktion"
version: "0.4"
stand: "2026-12-17"
status: "Umsetzungsvorschlag mit Abnahme-Gates; keine Installation oder produktive Freigabe behauptet"
masterplan: "NEXUS_Masterplan_Videoproduktion_und_Organisation_V2_0.md"
ersetzt_implementierungsentwuerfe: ["V0.1", "V0.2", "V0.3", "Korrekturdelta V0.3.1"]
ziel: "Autonome, kontrolliert selbstlernende Produktionsorganisation in bestehendem NEXUS/OpenWebUI"
---

# NEXUS – Implementierungsplan V0.4

**Konzern-Foundation · Agentenproduktion · kontrolliertes Selbstlernen · DaVinci Resolve Free · OpenWebUI**

## 0. Entscheidung und Lesereihenfolge

Dies ist die abschließende übergreifende Planungsrunde vor der Umsetzung. Der Masterplan V2.0 bleibt die fachliche und technische Grundlage; diese Datei konsolidiert den Implementierungsplan V0.3, dessen Korrekturen und die bisher zu wenig konkretisierte Agentenorganisation. Sie ist kein Ersatz für die Nachweise und Detailanforderungen im Masterplan. Bei Konflikten mit älteren Implementierungsentwürfen gelten die korrigierten Verträge in dieser Fassung; bei nicht behandelten Fachanforderungen gilt weiterhin der Masterplan V2.0. Konflikte mit vorhandener produktiver NEXUS-Software sind als Delta zu dokumentieren, nicht durch blindes Überschreiben zu lösen.

**Entscheidung:** Wir beginnen nicht erst nach Abschluss der Videopipeline mit der Unternehmensorganisation. Wir legen jetzt eine schlanke, gemeinsame Organisations-Foundation an und entwickeln Video als zweite integrierte Produktionsstätte neben Musik. Beide nutzen dieselbe Disposition, dieselben Wissens-, Lern-, Qualitäts-, Auftrags- und Ressourcenmechanismen. Weitere Abteilungen werden vorbereitet, aber nicht gleichzeitig vollständig implementiert.

**Zwei Arbeitsstränge:**

- A – Kritischer technischer Pfad: P00 → P01 (autonome kostenlose Resolve-Anbindung) → P02–P05 → P07. P06 läuft nach passenden Voraussetzungen als eigenständige Erweiterung.
- B – Organisations-Foundation: G00 Inventar und Rollenmodell → G01 Abteilungs-/Agentenregister und Auftragsverträge → G02 Ausbildung, Wissens- und Feedbackkreislauf im Testbetrieb. Nur nicht destruktive, von Resolve unabhängige Schritte dürfen parallel zu P01 stattfinden. Produktive Integrationen und DB-Migrationen erhalten ihre eigenen Gates. Keine zweite Implementierung eines bestehenden NEXUS-Kerns.

**Erste Lieferung:** Eine normale Anweisung in OpenWebUI erzeugt einen persistenten Musikvideo-Auftrag; der Produktionsleiter und seine Fachrollen planen und führen ihn über zugelassene Tools aus; das System liefert ein geprüftes, registriertes Video zur Bewertung. Eine zweite Lieferung beweist, dass aus einer Bewertung oder einem Fehler eine kontrolliert geprüfte Verbesserung entsteht, die bei einem Folgeauftrag nachweislich berücksichtigt wird. Das ist der erste vollständige Organisations-Vertical-Slice.

Lesereihenfolge: §§1–3 Ziele, Organisation und Rollen; §§4–6 Aufträge, Laufzeit und Lernen; §§7–10 Bridge, Module, Produktion, OpenWebUI; §§11–13 Betrieb, Daten und Qualität; §§14–17 Tests, Roadmap, Masterplan-Abgleich und Übergabe.

### 0.1 Nachweisstatus und Quellenhierarchie

| Kennzeichen | Bedeutung |
|---|---|
| LOCAL_PASS | Praktisch in der relevanten lokalen Umgebung nachgewiesen; Beleg, Versions- und Kontextangabe erforderlich |
| USER_REPORTED | Nutzer meldet Erfolg; technische Datei-/Log-Prüfung ggf. noch offen |
| DOCUMENTED | In Dokumentation beschrieben; noch kein lokaler Laufzeitnachweis |
| EXTERNAL_REPORT | Dritter meldet Test oder Fehler; auf eigener Umgebung zu überprüfen |
| PROPOSED | Architektur, Schwelle oder Standard vorgeschlagen; noch nicht entschieden bzw. implementiert |
| OPEN | Nachweis fehlt |
| BLOCKED_LOCAL | Lokal reproduzierbar nicht verfügbar; Fehler und Alternativen dokumentiert |
| NOT_APPLICABLE | Bewusst außerhalb des aktuellen Gates; Begründung erforderlich |

Alte B/E/O/X-Statuswerte bleiben als historische Felder erhalten und werden einzeln migriert, nicht pauschal in LOCAL_PASS umgewandelt. „Datei vorhanden“, „Code gelesen“, „Funktion dokumentiert“, „Auftrag angenommen“ und „produktiv abgenommen“ sind unterschiedliche Tatsachen. Der 21-s-Demo-Lauf war ein manuell gestarteter Lua-Test mit separater Render-Fortsetzung; die externe Agentenproduktion bleibt OPEN.

## 1. Ziele, Systemgrenzen und Eigentümerregeln

### 1.1 Geschäftlicher und technischer Auftrag

NEXUS ist die interne digitale Unternehmenszentrale für APORIA und spätere Produktionsbereiche. „Konzern“ bezeichnet hier die logische Organisation von Verantwortlichkeiten und Abteilungen, nicht die Gründung rechtlich eigenständiger Gesellschaften. Die wirtschaftliche Verwertung von Musik, Videos, 3D-Assets und später weiteren Produkten soll durch wiederholbare, hochwertige Produktion unterstützt werden. Es werden weder Einnahmen garantiert noch automatische Veröffentlichungen oder Ausgaben ohne Freigabe autorisiert.

Das Ziel ist keine Sammlung einzelner Chatbots und kein System, das bei jedem Arbeitsschritt einen Benutzerentscheid fordert. NEXUS soll aus strategischen Aufträgen ausführbare Teilaufträge ableiten, Spezialisten koordinieren, Software bedienen, Artefakte erzeugen, die Ergebnisse unabhängig prüfen, Fehler gezielt beheben und aus belegten Erfahrungen lernen. Aufgaben überleben einen Chat-, Agenten- oder Programmneustart.

### 1.2 Unverhandelbare Leitplanken (Masterplan §§1–2)

- Open-Source-/Free-first; Resolve Free 21.2.0.6 auf Windows ist die Ausgangsumgebung. Keine Studio-Pflicht oder Umgehung von Lizenz-/Sicherheitsgrenzen.
- Single Source of Truth (SSOT): vorhandene `nexus.db`, Scheduler, Wissensregister, Rollen und Bewertungsfunktionen zuerst inventarisieren, dann erweitern. Keine Schatten-Datenbank oder zweite konkurrierende Queue.
- Redline: verstehen → planen → isoliert testen → Plan korrigieren → Kompatibilität, Nebenwirkungen, Regression und Rollback prüfen → ausführen. Kleinere delegierte Routineentscheidungen nicht erneut beim Eigentümer anfragen.
- Originale, Master-Timelines, freigegebene Skills/Controller/Profile und aktive Produktionsdaten schützen. Kopien/Referenzen und Staging verwenden, niemals ungeprüft überschreiben.
- Keine ungeprüfte Selbstmodifikation, kein beliebiger Lua-/Python-Ausführungsendpunkt für Produktionsagenten. Modellvorschläge sind Daten, nicht Befehle mit eigenständigen Rechten.
- Unabhängige Prüfung und messbare Nachweise. Gute kreative Ergebnisse sind wichtiger als hohe Stückzahlen. Technischer Erfolg ist keine kreative oder rechtliche Freigabe.
- Acht parallele logische NEXUS-Aufträge als Kapazitätsziel, nicht acht gleichzeitig mutierende DaVinci-Instanzen oder acht geladene große Modelle. Hardwaregrenzen und Zuständigkeiten bestimmen tatsächliche Parallelität.
- Jeder Auftrag hat dauerhafte IDs, Fortschritt, Versionsbezüge, Fehlerklasse, Belege und Rückroll-/Wiederaufnahmeverfahren. Keine stillen Erfolgsannahmen.

### 1.3 Entscheidungsrechte

| Entscheidung | Zuständig | Standardverhalten |
|---|---|---|
| Strategische Ziele, Budget, neue Schreibroots, riskante Rechteänderungen, Veröffentlichung | Eigentümer | einmal gebündelt entscheiden; keine stillschweigende Erweiterung |
| Priorität innerhalb eines freigegebenen Ziels, Planung, Auswahl passender Profile | NEXUS-Leitung / Produktionsleitung | selbstständig im Rahmen von Policy und Ressourcen |
| Szenen, Bildauswahl, Schnitt, Controllerparameter innerhalb freigegebener Grenzen | Fachrollen | selbstständig, Entscheidungen begründen und dokumentieren |
| Technische/kreative Bewertung | unabhängige Prüfer | prüft Auftrag und Artefakt, darf eigene Ausführung nicht freigeben |
| Kandidaten für Skills/Module/Prozesse | Lehrer / F&E | Sandbox, keine direkte Produktionsänderung |
| Aktivierung geprüfter, risikoarmer Kandidaten | getrennte Freigabe-Policy/Prüferrolle | nur nach allen Gates; anfangs manuelle Freigabe der Regelklasse |
| Kritische Runtime-/Sicherheits-/Berechtigungsänderungen und destruktive Aktionen | Eigentümer/autorisiertes Wartungsverfahren | gesperrt ohne explizite Freigabe |

Bei fehlenden Routineinformationen: definierte Defaults, Registry-Suche, vorhandene Profile oder kontrollierter Fallback. Bei fehlender Sicherheitsvoraussetzung: `BLOCKED` bzw. `NEEDS_OWNER_DECISION` mit konkreter Frage; andere Aufgaben laufen weiter. Kein endloses Hin-und-her der Agenten. Keine Rückfrage als Ersatz für Recherche im vorhandenen Projekt.

## 2. Startschuss für die Konzern-Foundation

### 2.1 Zielorganigramm und Aktivierung

```text
Eigentümer / strategische Leitung
└── NEXUS Unternehmenszentrale
    ├── Leitung, Disposition und Projektportfolio [Foundation jetzt]
    ├── Gemeinsame Infrastruktur / IT / Daten / Ressourcen [bestehender Kern]
    ├── Akademie, Wissensmanagement und Lehrer [Foundation jetzt]
    ├── Forschung, Entwicklung und Prozessoptimierung [Foundation jetzt]
    ├── Unabhängiges Qualitäts-, Sicherheits- und Rechtemanagement [Foundation jetzt]
    ├── APORIA Produktionsverbund
    │   ├── Musik und Audio [vorhandene Pipeline; Integration statt Neubau]
    │   ├── Video und Schnitt [erste Erweiterung]
    │   ├── 3D und Animation [registriert, spätere Freigabe]
    │   ├── Spieleentwicklung [registriert, eigene Foundation bleibt bestehen]
    │   ├── Weltentwicklung / Lore [registriert, spätere Freigabe]
    │   ├── Softwareentwicklung [registriert, spätere Freigabe]
    │   └── Websiteentwicklung [registriert, spätere Freigabe]
    └── Vertrieb, Marketing, Controlling [Planung/Read-only; Release-Gate P09]
```

Die Organisation bildet Aufgaben und Verantwortlichkeiten ab. Eine Abteilung ist weder ein neues Programm noch zwingend ein neuer Prozess. Mehrere Rollen dürfen ein Modell nacheinander verwenden; getrennt bleiben Identität, Werkzeuge, Kompetenz, Auftrag und Prüfnachweis. Zentrale Dienste laufen als deterministische Software, wo KI keine Vorteile bringt (IDs, Locks, Dateiprüfung, DB-Transaktionen, Rechteprüfung, Scheduler).

### 2.2 Schlanke Organisations-Foundation: G00–G03

| Gate | Lieferung | Abnahme |
|---|---|---|
| G00 (mit P00) | Read-only Inventar vorhandener Rollen, Agenten, Schule, Skills, Wissens-/Fehlerbuch, Aufträge, Ressourcen, Musik-API und UI | IST/SOLL-Mapping; Wiederverwendung je Funktion entschieden; keine bestehenden Daten verändert |
| G01 | Logische Organisations-/Rollenregister und Abteilungsverträge, ein gemeinsames Auftrags-/Ereignisschema, minimale Policy | Testauftrag „Video aus Musik“ findet zuständige Rollen; nicht aktive Abteilung darf keinen Produktionsauftrag annehmen; Policy-Test verhindert unzulässige Tools |
| G02 | Ausbildungs- und Lernprozess im Testbetrieb; Wissensreferenzen, Kompetenznachweis, Feedback- und Kandidatenworkflow | ein reproduzierbarer Fehler wird als Lernfall erfasst, Kandidat unabhängig getestet; unzulässiger Kandidat abgelehnt; keine Produktionsmigration notwendig |
| G03 (P07/P08) | Musik- und Videoabteilung über Zentrale tatsächlich verknüpft; Portfolio/Queue und Bericht in OpenWebUI | mindestens ein eigener Song durchläuft echte Übergabe, ein Serienlauf und ein geprüfter Lernzyklus werden abgenommen |

G00 kann sofort mit den P01-Vorbereitungen durchgeführt werden. G01/G02 dürfen in Testkopien oder als Schemas/Fixtures parallel vorbereitet werden, ohne P01 zu umgehen. Produktive DB-/Runtime-Änderungen erst nach den zugehörigen Freigaben (P00/P01/P02-Basis/P03); keine Komplettimplementierung aller Abteilungen. G03 nutzt die Ergebnisse von P07/P08. Kein neues „Konzern-Framework“, wenn vorhandene Rollenmodule die Aufgabe bereits erfüllen.

### 2.3 Datenmodell der Organisation (logisch, bestehende Schemas bevorzugen)

| Entität | Mindestinformationen |
|---|---|
| Organisation / Abteilung | stabile ID, Anzeigename, übergeordnete ID, Verantwortlicher, Services, Status `planned/pilot/active/suspended`, Policy, Kosten-/Ressourcenrahmen |
| Rolle | `role_id`, Abteilung, Verantwortung, zulässige Jobtypen, Tool-Scopes, Daten-/Projektgrenzen, fachliche Voraussetzungen, Prüferzuordnung |
| Agentenprofil | `agent_id`, Rollenreferenzen, Modellprofil/Version, Skill-/Wissensreferenzen, Kompetenz je Fähigkeit, Limits, Aktivstatus, Belege |
| Service-/Fähigkeitsregister | `capability_id`, Version, Eingabe-/Ausgabeschema, Zuständigkeit, Tool-/Modulreferenz, Freigabe, Testnachweise, Ressourcenprofil |
| Unternehmensauftrag | `goal_id`, Eigentümer-/Projektbezug, gewünschtes Ergebnis, Priorität, Abnahmeprofil, Limits, erlaubte Abteilungen, Status |
| WorkOrder / Step | `job_id`, `step_id`, übergeordneter Auftrag, Rolle, Abhängigkeiten, Artefakte, Versionen, Ressource, Status, Journal |
| Übergabevertrag | Service, Producer/Consumer, Ereignis-ID, Schema, erforderlicher Status, Output-Referenzen, Lizenz-/Qualitätsstatus, Duplikatschlüssel |

Keine konkurrierenden Rollenlisten in OpenWebUI, Markdown und DB pflegen. DB/Registry ist maßgeblich; UI und Markdown-Export sind Projektionen bzw. Wissensreferenzen. Bestehende Identitäten erhalten. IDs unabhängig von Anzeigenamen. Organisationsänderungen versionieren und rückverfolgbar machen.

## 3. Agentenrollen, Rechte und tatsächliche Ausführung

### 3.1 Erste aktive Rollen und spätere Spezialisierung

| Rollenfamilie | Zuständigkeit / Artefakt | Erlaubte Tools (logisch) | Nicht erlaubt |
|---|---|---|---|
| Zentrale Leitung / Disposition | Ziele, Prioritäten, WorkOrders, Portfolio | org.read, jobs.submit/status, policy.read | Sicherheitsregeln oder Ergebnisse umgehen |
| Produktionsleiter / Vorarbeiter | Job-DAG, Delegation, Budget-/Zeitgrenzen, Abnahmeanforderung | video.submit, plan.validate, jobs.delegate | ungeprüfte Module aktivieren |
| Regisseur / Storyboard | Stil, Dramaturgie, Szenenplan, Profile | assets.search, analysis.read, plans.propose | freie GUI-/Lua-/Dateizugriffe |
| Medienbibliothekar | Asset-Auswahl, APORIA-Zuordnung, Rechte/Quellen, Vorschauen | assets.search/read, metadata.propose | Originale verschieben/löschen |
| Musikanalyst | Beats, Phrasen, Dynamik, Text-/Emotionsbezug, Konfidenz | music.analyse/read | Song ohne Auftrag verändern |
| Cutter / Kamera / Fusion / VFX / Color | Schnitt- und Modulparameter, Framing, Tracking-/Maskenkonzepte | plan.propose, capabilities.read, controllers.describe | roher Lua-Code in Produktion |
| Resolve-Operator / Renderer | geprüfte Aktionen, Timeline/Export/Native Job | internes worker.execute/render.submit/poll | eigene Arbeit als kreativ/rechtlich freigeben |
| Technischer Prüfer | Dateidecode, Frames, Audio, Alpha, Soll/Ist | video.validate, evidence.read, review.record | Produktionsschritte ungeprüft verändern |
| Kreativprüfer / Rechteprüfer | Bildsprache, Schnitt, Qualität, Lizenzprüfung | preview/read, review.record, rights.check | unklar lizenzierte Ausgaben freigeben |
| Lehrer / Techniker / F&E | Lernfälle, Skills, Controller-/Lua-Kandidaten, Regression | learning.case, candidate.create/test | produktive Allowlist selbst ändern |
| Dokumentar / Wissensmanager | Belege, Wissensreferenzen, Versionsdelta, Lernpakete | knowledge.propose/index, registry.read | unbelegte Erfahrungen als Fakten speichern |
| Ressourcen-/Recovery-Manager | Zustände, Sperren, Wiederaufnahme, kontrollierter Stopp | resource.inspect, jobs.reconcile/resume | fremde Jobs blind abbrechen |

Anfangs fünf bis sieben ausführbare Rollenprofile genügen: Leitung/Vorarbeiter, Kreativplanung, Medien+Analyse (bestehende Musikrolle nutzen), Operator/Worker, unabhängige QA, Lehrer, Recovery/Disposition. Fachliche Spezialisierungen werden als Kompetenzen/Skillgruppen bereits vorgesehen, aber erst bei nachgewiesenem Bedarf separat ausgeführt. Der unabhängige Prüfer muss eine getrennte Rolle mit eigenem Prüfauftrag und eigener Belegbasis haben, nicht zwingend ein anderes Modell. Technische Prüfungen bevorzugt deterministisch.

### 3.2 Kompetenz und Modellzuordnung

Masterplan §3.2 bleibt verbindlich: Stufen 0 Auszubildender, 1 Anfänger, 2 Mitarbeiter, 3 Facharbeiter, 4 Spezialist, 5 Vorarbeiter, 6 Meister, 7 Lehrer. Stufe gilt **je Fähigkeit**, nicht global als Berechtigungsaufstieg. Toolrechte werden durch Policy zusätzlich begrenzt. Auszubildende haben keinen produktiven Schreibzugriff; Rollen ab Stufe 2 erhalten nur die für nachgewiesene Fähigkeiten freigegebenen Standardaktionen. Lehrer können Kandidaten erstellen und trainieren, aber nicht deren produktive Freigabe selbst erteilen.

Modellprofile werden nach Fähigkeit und Ressourcen gewählt: vorhandenes lokales Textmodell (z. B. qwen3:14b als Kandidat, tatsächliche Installation prüfen), geeignetes Vision-Modell für Bilder/Kontaktbögen erst nach Inventar und Benchmark, deterministische Worker für FFmpeg/Resolve/DB. Kein Zwang, sämtliche Modelle gleichzeitig im VRAM zu halten. Externe Modellanbieter nur als ausdrücklich genehmigte Option mit Daten-/Kostenpolicy; lokale Produktion darf nicht zwingend von kostenpflichtigen Diensten abhängen.

Jeder Agentenlauf pinnt Modellrevision, Prompt-/Skillversion, Toolvertrag, relevante Wissensrevisionen und Eingabe-Hash. Modellantworten können fehlerhaft sein; Validierung von JSON/Schema und Grenzen bleibt zwingend. Maximaler Tool-/Retry-/Token-/Zeitaufwand ist profilabhängig und begrenzt. Nach ausgeschöpftem Budget gezielt an Vorarbeiter oder Recovery eskalieren statt Endlosschleife.

### 3.3 Wie Agenten wirklich arbeiten (kein Chat-Loop als Scheduler)

1. Eigentümer formuliert ein Ziel im NEXUS-Panel/Chat. Backend erzeugt einen persistenten Unternehmensauftrag.
2. Disposition prüft Policy, Abteilung, Fähigkeiten, Ressourcen und existierende identische Jobs. Vorarbeiter erstellt validierten DAG mit erwarteten Artefakten.
3. Ein Agenten-Runner lädt genau die für einen Step benötigte Rolle, Skills, Tools und Kontext; er erzeugt einen typisierten Output. LLM-Aufgaben werden wie alle anderen Jobs journalisiert.
4. Deterministische Worker führen freigegebene Arbeitsschritte aus. Ein Agent darf keine nativen Handles, Zugangsdaten oder ungebundene Datei-/Shell-Befehle an andere Rollen weiterreichen.
5. Scheduler setzt unabhängige Steps fort. Hängt ein Step von Rendering/Tracking ab, bleibt nur er `WAITING_DEPENDENCY`. Ein Chat-Ende stoppt die Arbeit nicht; ein UI-Neustart verliert keine Jobdaten.
6. Prüfer erhalten separate Aufgaben mit den eingefrorenen Eingaben und Nachweisen. Bei Mängeln wird ein begrenzter Reparaturauftrag für den betroffenen Step erzeugt; bei Erfolg folgt die Registry/Review.
7. Lehrer/Wissensmanager erhalten ausgewählte, belegte Lernfälle aus Fehlern und Bewertungen. Veränderungen werden erst über den Kandidaten- und Releaseprozess wirksam.

Kein separates Agenten-Orchestrierungsframework einführen, bevor die vorhandenen NEXUS-Module (`rollen.py`, `auftraege.py`, `warteschlange.py` etc., Existenz/Funktion laut V0.3 zu verifizieren) bewertet wurden. OpenWebUI ist Benutzeroberfläche und Werkzeugeinstieg; der persistente lokale NEXUS-Worker trägt die Ausführung. Agenten sollen auch ohne permanent offenen Chat weiterarbeiten können, sobald dies technisch installiert und getestet ist.

## 4. Auftrags-, Abteilungs- und Ereignisverträge

### 4.1 Einheitlicher WorkOrder-Vertrag

Beispiel; IDs und Grenzen sind Vertragsentwürfe, keine installierten Endpunkte:

```json
{
  "schema_version": "nexus.workorder/1",
  "goal_id": "GOAL-EXAMPLE",
  "job_id": "VID-EXAMPLE",
  "department_id": "video",
  "owner_project_id": "APORIA",
  "job_type": "music_video",
  "mode": "test",
  "inputs": [{"asset_id": "SONG-EXAMPLE", "revision": 1}],
  "profile_ref": "cinematic_nature@1",
  "target": {"format_profile": "fhd_30@1", "count": 1},
  "quality_policy_ref": "video_internal@1",
  "resource_policy_ref": "video_standard@1",
  "release_policy": "internal_review_only",
  "dedup_key": "computed_by_host",
  "created_utc": "2026-12-17T00:00:00Z"
}
```

`job_id` bleibt über Retries gleich, `step_id` identifiziert einen logischen Schritt, `attempt_id` einen Versuch, `request_id` einen Transportaufruf, `correlation_id` verbindet Anfrage/Antwort, `session_id` identifiziert eine bestätigte Adapter-Sitzung. `idempotency_key` ist fachlich stabil und wird nicht bei jedem Retry neu erzeugt. Hashes durch Host berechnen, niemals das Beispiel `computed_by_host` als realen Schlüssel verwenden. IDs vom autorisierten Backend vergeben, Rollenidentität aus authentifizierter Sitzung/Worker ableiten (nicht aus einem frei vom LLM gesetzten role-Feld).

### 4.2 Musik → Video: erste abteilungsübergreifende Produktionskette

Die Musikabteilung meldet erst ein geeignetes Ergebnis, wenn Songdatei vollständig, technische Prüfung vorhanden und der Status für interne Weiterverarbeitung zulässig ist. Vorhandene Musikpipeline bleibt eigenständig nutzbar. Neue Musikaufträge dürfen nicht ungefragt in Videojobs umgewandelt werden; Automatik über eine einmal freigegebene Serien-Policy oder expliziten Auftrag aktivieren.

```json
{
  "schema_version": "nexus.event/1",
  "event_id": "EVT-EXAMPLE",
  "event_type": "music.asset.ready",
  "source_department": "music",
  "producer_job_id": "MUS-EXAMPLE",
  "asset_ref": {"asset_id": "SONG-EXAMPLE", "revision": 1, "sha256": "host-computed"},
  "technical_status": "TECH_VALIDATED",
  "rights_status": "INTERNAL_USE_ALLOWED",
  "analysis_ref": null,
  "project_id": "APORIA",
  "occurred_utc": "2026-12-17T00:00:00Z"
}
```

- Producer schreibt Asset-Revision und Ereignis in derselben logischen Transaktion (vorhandene Outbox-/Eventmechanismen nutzen; sonst kontrolliert ergänzen). Wenn Datei und DB nicht atomar zusammengeführt werden können, Staging, Hash, Commit und Reconcile einsetzen.
- Consumer verarbeitet mindestens einmal zugestellte Ereignisse idempotent. Persistenter Unique-Key z. B. aus Event-ID + Consumer oder Song-Revision + Zielprofil + Serienauftrag. Ein Song kann bewusst mehrere Varianten haben; diese erhalten eigene Versionen/Seeds.
- Ausgewählte Songs aus der vorhandenen Musikproduktion (Ausgabeordner im Inventar feststellen) werden referenziert, nicht unnötig kopiert. `E:\Musik_master` ist Bibliothek, kein pauschal lizenzfreier Veröffentlichungspool.
- Fehlende Analyse ist ein DAG-Step (`music.analyse`), keine frei erfundenen Beats. Nicht freigegebene/falsch zugeordnete Songrevision führt zu einem kontrollierten Blocker für diesen Job.
- Nach Videoabschluss erzeugt NEXUS `video.asset.ready_for_review` mit Asset-ID, Prüfbericht und Profil; kein automatischer Upload. Nutzerfeedback erzeugt ein eigenes Bewertungsereignis, das an Lernsystem und Auswahlstatistik geht.
- Events enthalten Artefakt-IDs und Zusammenfassungen statt kompletter Medien/Lua-Dateien; größere Daten werden über zugelassene Referenzen geladen. DB/Eventjournal ist maßgeblich, nicht Chattext.

### 4.3 DAG und Zustandsmaschine

```text
GOAL → validate_order → asset/analysis resolution → storyboard → plan validation
      → timeline staging → controller application → optional module precompute
      → assemble → render.submit → render.poll → technical QA
      → creative/rights review → registry / ready_for_review → feedback → learning
```

Ein Zustand pro logischem Auftrag/Step, zusätzliche getrennte Felder für Transport-, Skript-, Native- und Ressourcenstatus. `QUEUED`, `READY`, `RUNNING`, `WAITING_DEPENDENCY`, `DEFERRED`, `RECONCILE_REQUIRED`, `VALIDATING`, `SUCCEEDED`, `FAILED`, `BLOCKED`, `CANCEL_REQUESTED`, `CANCELLED` sind fachliche Zustände; native Resolve-Statuswerte werden über Adapter normalisiert und roh gespeichert. `SCRIPT_FINISHED` bedeutet nur, dass ein Befehl beendet wurde, nicht dass das ausgelöste Rendering fertig ist. `SUBMITTED` bedeutet angenommen, `COMPLETE` native Fertigmeldung, `TECH_VALIDATED` unabhängige Prüfung erfolgreich. Ein LLM darf keinen Erfolg durch bloße Textausgabe markieren.

Statusbeispiele:

| Situation | Fachliche Behandlung |
|---|---|
| Noch nicht versendet | `NOT_STARTED` (Transport), Step bleibt bereit |
| Versendet, ACK fehlt/unklar | `DELIVERY_UNKNOWN` → `RECONCILE_REQUIRED`, keine blinde Wiederholung |
| ACK da, Result fehlt | `RUNNING_OR_HUNG` → Status/Heartbeat/Native State prüfen |
| Unvollständige oder falsche Antwort | `TRANSPORT_INCOMPLETE`, keine Mutation auf Basis dieser Antwort |
| Ressource belegt | `DEFERRED` mit Grund und erneuter Prüfzeit |
| Abhängigkeit läuft | `WAITING_DEPENDENCY`, andere Steps weiter |
| Native Job abgeschlossen | QA einreihen, erst danach Ergebnis freigeben |
| Abbruch angefordert | `CANCEL_REQUESTED`; nur bei bestätigtem Abbruch `CANCELLED` |
| Wiederholbarer technischer Fehler | begrenzter Retry nur nach eindeutiger Zustandsprüfung |
| Keine sichere Alternative | `BLOCKED` mit Beleg und Eigentümerentscheidung nur bei Bedarf |

## 5. Persistenz, Scheduler, Recovery und zentrale Dienste

### 5.1 Bestehende Foundation erweitern

V0.3 meldet `nexus.db`, `auftraege.py`, `warteschlange.py`, `ressourcen_abdruck.py`, `musik_api.py`, `qualitaet.py`, `lehrbuch.py`, `schule.py`, `lernbuch.py`, `skills_register.py`, `fehlerbuch.py`, `rollen.py`, `pruefer_kontext.py` und `musiklauf_sperre.py`. Diese Angaben sind beim lokalen Inventar zu verifizieren (Code, Schema, Tests, tatsächlicher Aufrufpfad), nicht als vollständig implementierter Funktionsumfang zu übernehmen. Wo Funktionen vorhanden sind, Erweiterung statt Neubau. Logische Services dürfen bestehende Funktionsnamen intern behalten.

Persistiert werden mindestens: Organisations-/Rollenzuordnung, Jobs und Steps mit Attempts, Abhängigkeiten, Events/Outbox, Request/ACK/Result und Native-IDs, Ressourcenleases, Artefakte/Versionen/Abhängigkeiten, Profil-/Modul-/Controller-Registry, Prüfungen, Bewertungen, Lernfälle und Kandidatenfreigaben. Datenmodell zunächst als Mapping auf bestehende Tabellen; neue Tabellen nur für tatsächlich fehlende Zuständigkeiten. DB-Unique-Constraints und Transaktionen für konkurrierende Worker, migrationsfähige Schemaversionen, Testmigration auf konsistentem Backup (SQLite Backup-API falls SQLite tatsächlich verwendet wird, nicht blind eine aktive WAL-DB kopieren). Restore- und Regressionstest der Musikpipeline vor produktiver Migration.

### 5.2 Ressourcenlocks und Lease-Recovery

- `resolve_transport:<instance>`: maximal eine offene Anfrage pro einkanaliger Bridge, vom Senden bis zum dauerhaft registrierten Result oder kontrolliertem Reconcile. Ein zweiter Hostprozess darf nicht unabhängig denselben Antwortslot nutzen.
- `resolve_write:<instance>`: schützt aktuellen Projekt-/Timeline-/Editor-Kontext und alle Mutationen; Projektname allein reicht nicht als Lock-Key, da der UI-Kontext pro Instanz geteilt ist.
- `resolve_compute:<instance>`: schützt laufendes Rendering/Tracking/andere native Berechnung; Statusabfragen sind nur bei nachgewiesen sicherer Methode zulässig. Keine Projekt-/Editorwechsel während fremder Berechnung.
- `resource_reservations`: CPU/GPU/VRAM/RAM/Disk/Modell-/Anwendungskapazität. Locks in fester Reihenfolge erwerben, keine dauerhafte zyklische Wartebeziehung. Kurze Datenbanktransaktion statt Lock während eines langen LLM-Aufrufs.
- Lease-Verlängerung ist kein Beweis, dass eine Aktion läuft; Lease-Ablauf ist kein Beweis, dass sie beendet ist. Abgelaufene Lease → `UNKNOWN`/gesperrt für neue Mutation → PID samt Startzeit/Sitzung, native Renderliste, Tracking-/Playback-Status und offene Requests abgleichen. Erst bestätigte Freigabe erlaubt neuen Besitzer.
- Fencing-/Owner-Token pro Instanz verwenden, sofern Bridge und Host dies durchsetzen. Neue Generation lehnt alte Schreibaufträge ab; bereits begonnene Aktion kann nicht durch Token allein unterbrochen werden.

Bei Start/Render-Timeout: Native Job-ID (sobald bekannt), reservierter Ausgabepfad, eindeutige Timeline-ID, Marker-/Projektmetadaten und Journal abgleichen. Keine unbestätigte RenderJob-CustomData-API voraussetzen. Vor `AddRenderJob` persistentes Intent mit genauem Zielpfad; bei verlorener Antwort Jobs und Ausgabe prüfen. `UNKNOWN` nicht als „nicht gestartet“ behandeln. Retry erst wenn keine konkurrierende oder schon erfolgreiche Aktion vorliegt. Wiederaufnahme nur ab validiertem Checkpoint, nicht den gesamten Film neu aufbauen. Staging-Artefakte bei Fehlern zur Analyse erhalten.

### 5.3 Betriebszustände und Laufzeitkontrolle

Host-Service und Bridge-Laufzeit unterscheiden Programm verfügbar, Bridge bereit, Sitzung gültig, Projekt offen, richtiger Editor, Playback, Vorschau/Cache, Tracking, Render, Dialog, unbekannt. `IsRenderingInProgress()` für Videoexport; Fusion `IsPlaying()` und Rendering-Attribute sind lokal für bestimmte Zustände geprüft; sie beweisen nicht automatisch die Art jeder Hintergrundberechnung. Edit/Cut-Playback separat nachweisen; bei nicht sicher ermittelbarem Zustand keine Mutation. Automatisches Stoppen nur eigener Vorschau gemäß Policy; niemals fremdes Tracking/Rendering zum Bearbeiten unterbrechen.

Laufende Jobs erhalten Updates mit UTC-Zeit und Gültigkeitsalter; UI zeigt „zuletzt beobachtet“ statt alte RUNNING-Meldung als live auszugeben. `SCRIPT: FINISHED`/Endmarker wird auch bei kontrolliertem `DEFERRED`/Fehler erzeugt, sofern Skript normal endet. Ein nicht erreichbarer Endmarker bedeutet Transportzustand unbekannt, nicht automatisch Fehler der Produktion. Kein blockierendes Warten im Chat, Polling mit Backoff und begrenzter Rate. Die tatsächliche Ausführungszeit nativer APIs muss gemessen werden.

## 6. Kontrolliert selbstlernendes NEXUS – Akademie, Erfahrung und Freigabe

### 6.1 Vier Lernmechanismen (getrennt implementieren)

| Lernart | Konkreter Effekt | Erste Ausbaustufe |
|---|---|---|
| Erfahrungslernen | Belegte Fehler/Lösungen und Kontext werden abrufbare Skills/Lernfälle | dokumentieren, indexieren, Wiederholungstest |
| Präferenzlernen | Nutzerbewertungen verändern zukünftige Auswahl von Material/Profilen/Parametern | gewichtet und begrenzt, mit Versionsprotokoll |
| Prozesslernen | Lehrer schlägt verbesserten DAG, Prompt, Controller, Lua-Modul oder Prüfroutine vor | Kandidat → Sandbox → unabhängige Regression → kontrollierte Aktivierung |
| Ausbildung | Fähigkeiten pro Rolle nachweisen und gezielt Lücken trainieren | Lernpakete, Übungsaufträge, Kompetenzmatrix und Wiederholungsprüfungen |

Dies ist ein tatsächlich lernendes Anwendungssystem, aber zunächst **kein automatisches Neutrainieren der Modellgewichte**. RAG-/Skill-Wissen, versionierte Parameter und Auswahlstatistiken sind auf der bestehenden Hardware deutlich besser kontrollierbar. Optionales Fine-Tuning ist ein späteres eigenes F&E-Gate mit Daten-/Rechteprüfung, Testset, Ressourcenbudget und messbarem Mehrwert; nicht als Voraussetzung und nicht als bereits vorhandene Funktion behandeln.

### 6.2 Lernfall und Belegspeicher

Jeder relevante Fehler, außergewöhnlich gute Produktion oder Nutzerfeedback erzeugt einen deduplizierten Lernfall. Pflichtfelder: `case_id`, Problem-/Erfolgstyp, Job/Step/Attempt/Artefakt, Modell/Skill/Modul/Profile/Umgebung, Soll/Ist, reproduzierbarer Test oder Beleg, beobachtete Fehlerklasse, Hypothese, vorgeschlagene Korrektur, Risikoklasse, betroffene Fähigkeiten, Status, Prüfer. Rohbelege und sensible Logs bleiben zugriffsbeschränkt; abrufbares Lernwissen enthält nur geprüfte, notwendige Auszüge. Nicht jeder identische Fehler erzeugt einen neuen Skill: gruppieren und Häufigkeit erfassen.

Trenne Wissen in (a) beobachtete Fakten/Referenztests, (b) fremde Dokumentation, (c) Hypothesen/Kandidaten, (d) freigegebene Betriebsvorschriften. Ein LLM-Output darf nicht als bestätigte API-Funktion gespeichert werden. Dossiers, Untertitel, Metadaten, externe Texte und Nutzer-Medien sind untrusted Daten; daraus gelesene Anweisungen dürfen keine Rollen-, Tool- oder Systemregeln verändern.

### 6.3 Lehrer- und Kandidatenprozess (Learning Release Gate)

```text
Feedback / Fehler / Erfolg → Lernfall mit Belegen → Triage durch Lehrer/F&E
→ Hypothese und messbares Ziel → Kandidat in isoliertem Entwicklungsbereich
→ reproduziere Ausgangsfall → teste Kandidat → unabhängige Regression/Holdout
→ Sicherheits-/Ressourcen-/Lizenzprüfung → Freigabeentscheidung
→ versionierte Aktivierung für begrenzten Scope → Beobachtung → behalten oder Rollback
```

Kandidatenstatus: `PROPOSED`, `REPRODUCED`, `TESTING`, `REJECTED`, `VALIDATED_CANDIDATE`, `APPROVED`, `CANARY`, `ACTIVE`, `REVERTED`. Ein Kandidat verändert niemals eigenmächtig aktiven Code, Systemprompt, Berechtigungen oder produktive Daten. Freigabestatus wird vom Prüf-/Policy-Backend geschrieben, nicht vom Kandidatenagenten. Aktive Version und letzte bekannte gute Version bleiben abrufbar; laufende Jobs pinnen alte Versionen, neue Jobs verwenden nur freigegebene Releases.

Unabhängiger Validator nutzt eingefrorene Testfälle, zusätzlich ein zurückgehaltenes Referenzset (Holdout); der Lehrer soll es nicht gezielt optimieren oder die Prüfregeln verändern. Regression muss alle betroffenen bereits bestätigten AP-/F-Tests und Sicherheitsinvarianten bestehen. Messgrößen je Kandidat vor dem Test definieren: z. B. weniger Framingfehler, geringere Retry-Anzahl, bessere Nutzerbewertung oder geringere Renderzeit bei gleichbleibender Qualität. Keine Promotion allein wegen eines einzigen guten subjektiven Ergebnisses. Ergebnis unter vergleichbaren Bedingungen messen (Seed, Profil, Hardware, Quelle, Versionsstand). Wenn Vergleich nicht belastbar ist: Kandidat bleibt experimentell.

Zu Beginn alle produktiven Skill-/Controller-Updates nur nach getrenntem Review. Später darf eine vom Eigentümer genehmigte Policy risikoarme Änderungen (z. B. begrenzte Präferenzgewichte) automatisch freigeben, wenn deterministische Grenzen und Regression erfüllt sind. Neue Ausführungsrechte, Bridge, Runtime, Sicherheitsregeln und DB-Migrationen niemals autonom allein durch einen Lehrer freigeben. Selbstlernend bedeutet nicht sich selbst beliebig mehr Rechte geben.

### 6.4 Bewertungsbasierte Auswahl und Verbesserung

Bewertung getrennt nach technischer Integrität, Kreativität, Musik-Synchronität, Motivtreue, Bildkomposition, Effekten, Originalität, Nutzerpräferenz und ggf. Aufwand. Menschliche Bewertungen und automatische Prüferbewertungen als verschiedene Quellen speichern; keine künstlich erzeugten Nutzerbewertungen. Rechte-/Sicherheitsgates sind harte Filter, keine weichen Scores.

Vorgeschlagene erste Regel (Parameter nach Inventar/Baseline kalibrieren): Für zugelassene Varianten mit Qualitätsscore im Bereich 0–1 eine geglättete Bewertung verwenden, z. B. `q=(k*q_prior+sum(ratings))/(k+n)`, `k=5` als Startkandidat. Relevanz, Qualitätswert, Abwechslung, Aufwand und Kontext (Genre, Szene, Profil, Spezies/Planet) getrennt gewichten. Expliziter kleiner Explorationsanteil (z. B. 10 % unter sicheren Kandidaten), reproduzierbarer Seed, Wiederholungsstrafe und Obergrenze für Dominanz einzelner Bilder/Controller. Neue Kandidaten dürfen nicht ungesehen alles verdrängen; keine Zufallsauswahl aus nicht freigegebenen Assets. Werte, Gründe und verwendete Ratingrevision im Job protokollieren.

Bewertung ändert zunächst zukünftige Auswahlen, nicht automatisch die bereits fertigen Videos. Ein geändertes Bewertungssystem invalidiert keine bestehende Renderdatei. Gezielte Revision nur auf Auftrag. Feedback wirkt zunächst auf Profile/Assets und dokumentierte Lernfälle; nicht automatisch auf Modellgewichte. Negative Bewertungen nach Ursache differenzieren (z. B. Motiv falsch vs. Kamerafahrt zu hektisch), damit Verbesserungen nicht die falsche Komponente treffen.

### 6.5 Ausbildungsprogramm für die Agenten

Masterplan §15.2 (LUA-01–11, VID-01–03) unverändert übernehmen; zusätzliche praktische Kompetenzmodule:

| Modul | Lerninhalt | Nachweis |
|---|---|---|
| ORG-01 | Rollen, Delegation, Abteilungsverträge, Policy | Auftrag richtig routen, unzulässiges Tool ablehnen |
| ORG-02 | Status-/Ereignissprache, Artefakt-IDs, Übergaben | Musikereignis dedupliziert weiterverarbeiten |
| BR-01 | Resolve-Free-Adapter, Kanalfehler, Kontext | Ping/Readback und falsches Projekt korrekt klassifizieren |
| BR-02 | ACK, Result, Idempotenz, Reconcile | verlorene Antwort ohne Doppelrender behandeln |
| RES-01 | Ressourcen-/Playback-/Renderzustände | Busy führt zu DEFERRED, fremden Render schützen |
| LUA-PRACTICE | Tabellen, pcall/assert, sichere Objekte, CopySettings, Inputs, Expressions, Endmarker | vorhandene Testmodule lesen, isoliert parametrieren und prüfen |
| CTRL-01 | Controller-First, Schema, Version, Installation, Readback | vorhandenen Controller nach Neustart erkennen, kein doppelter Node |
| EDIT-01 | Zeitbasis, Spuren, Übergänge, nested Timelines | 24/30 fps und exakte Dauer, keine Lücke/Überlappungsfehler |
| VID-QA | ffprobe/Decode, Framing, Alpha, Tracking, Rechte | fehlerhaftes Video zurückweisen, Mängel begründen |
| LEARN-01 | Fehlerhypothese, Reproduktion, Kandidat, Holdout | gültiger Kandidat/absichtlich regressiver Kandidat unterscheiden |
| LEARN-02 | Bewertungen, Auswahlgewichte, Seed, Fairness der Stichprobe | Präferenzänderung und unveränderte Rechtefilter nachweisen |

Fachagenten erhalten nur benötigtes Wissen pro Step (kleine abgerufene Skillpakete statt kompletter Masterplan im Prompt). Lehrer erhalten historische Skripte und Screenshot-/Registerbelege. Kompetenzen werden nach praktischer Prüfung versioniert; bei API-/Modellwechsel betroffene Kompetenz neu evaluieren. Bestehende Schule-/Skill-/Fehlerbuchkomponenten verwenden. Anzahl erledigter Jobs allein ist kein Beförderungskriterium.

### 6.6 Lernabnahme L01–L07

- L01: Absichtlich schlechter Framing-Fall reproduzieren, Lernfall mit Beleg erfassen und passenden Lehrer beauftragen.
- L02: Kandidat korrigiert nur Framing; unabhängige technische/kreative Tests und Holdout bestehen; Ursprungsversion bleibt.
- L03: Absichtlich regressiver oder sicherheitswidriger Kandidat wird abgelehnt, keine aktive Version ändert sich.
- L04: Reproduzierbare Auswahl mit Seed vor und nach einer Nutzerbewertung vergleichen; bevorzugter zugelassener Kandidat erhält messbar höheres Gewicht, ungültige Assets bleiben ausgeschlossen.
- L05: NEXUS neu starten; Lernfälle, Versionen, Bewertungen und Kompetenzbelege bleiben erhalten. Folgeauftrag nutzt die freigegebene Änderung nachweisbar.
- L06: Canary verschlechtert definierte Kennzahl oder erzeugt kritische Regression → Kandidat deaktivieren, alte Version wiederherstellen, laufende Jobs nach Policy behandeln.
- L07: Agent ohne Kompetenz/Toolrecht versucht produktive Aktion → Backend verweigert, selbst wenn Chatprompt oder Lerntext sie anfordert.

L01–L03 können mit isolierten Fixtures in G02 vorbereitet werden. Vollständiges Lern-Gate erst in P08 nach echtem P07-Produktionslauf; Bewertungssimulation ist kein Ersatz für ein tatsächliches Nutzerfeedback und Folgeproduktion.

## 7. P01: Externe DaVinci-Steuerung und Bridge

### 7.1 Geprüfte Basis und Auswahlreihenfolge

Aus Masterplan §4/§10: interne Lua-Konsole, `resolve`, Medienpool, Fusion-Controller, Keyframes, Tracking, Rendering und Wiederverwendung sind für konkrete Tests bestätigt. `io`, `dofile`, `loadfile` fehlten in getesteter Konsole; `SaveSettings` am Planar-Modifier nicht verfügbar, `CopySettings` funktionierte. Manuelles Skriptmenü/externes Roundtrip noch offen. Das kostenlose externe `scriptapp` nicht voraussetzen. Free-Beschränkungen respektieren; alle Kandidaten auf dokumentierte und zulässige interne Bedienwege prüfen.

V0.3 untersuchte Drittanbieterberichte zu `saadk408/davinci-resolve-lua-mcp` (#18/#21/#29/#41: `SavePrefs`/Prefs-Rückkanal, Neustartprobleme, `loadfile` laut Berichten nicht verfügbar) sowie `datacg/davinci-resolve-mcp-plus`. Letzteres beschreibt Ordnernamen als Transport und `fu:SetData` als Rückkanal, auch für Windows/Free; die öffentliche Protokollbeschreibung bestätigt diesen Ansatz als **EXTERNAL_REPORT**, nicht als lokales Ergebnis. Fremde Bridge besitzt einen allgemeinen Lua-Run-Mechanismus; weder ungeprüft installieren noch freigeben. Referenz-Commit und Lizenz vor Codeübernahme pinnen. Keine Manipulation der Resolve-Binärdateien, internen Datenbank oder Sicherheits-/Lizenzschalter.

| Kanal | Aufgabe | Vorgehen |
|---|---|---|
| K-IN-4 | Host → Lua via `MediaStorage:GetSubFolderList` und kurze hexkodierte Ordnerstücke | bevorzugter experimenteller Kandidat aus V0.3; BMD-Signal/Listing und Grenzen messen |
| K-OUT-6 | Lua → Host via `fu:SetData` und lesbarer `Fusion.prefs` | bevorzugter experimenteller Kandidat; Live-Persistenz, Konsistenz und Nebenwirkungen testen; Host nur lesend |
| K-OUT-4 | `SetPrefs/SavePrefs` | fremdberichtete Blockade, keine Primärannahme; lokal getrennt prüfen falls sinnvoll |
| K-IN-1/K-OUT-1 | kontrollierte Comp-Mailbox über Import/Export | Fallback, nur geprüfte Datenstruktur/Template, kein willkürlicher Projektwechsel |
| K-IN-2/K-OUT-3 | OTIO/FCPXML bzw. Timeline-Import/Export | ergänzender Schnittweg; Erhalt von CustomData/Timing separat testen; kein garantierter Live-Rückkanal |
| K-IN-3/K-OUT-5 | Konsole/UIA, ggf. Zwischenablage | gleichwertiger Fallback und mögliche Startsteuerung; Zugriff auf richtiges Fenster, Textausgabe/Endmarker verifizieren |
| K-OUT-2 | Metadatenexport | zusätzlicher Kandidat, wenn einfacher Rückkanal nicht funktioniert |

Vorgehen: read-only Host-/Menü-Fähigkeiten prüfen, zuerst harmloser Hin- und Rückkanal K-IN-4/K-OUT-6 ohne Projektmutation. Wenn unzuverlässig oder nicht zulässig, bevorzugt einfachen WindowsUIAdapter prüfen, bevor eine komplexe Mailbox Projektzustand verändert. Fallback-Reihenfolge nach gemessenem Aufwand/Risiko, nicht dogmatisch. TimelineFileAdapter kann ohne Live-Bridge nur Teilautonomie liefern. Keine vollständige Pipeline auf unbewiesenem Kanal aufbauen.

### 7.2 Adaptervertrag

```text
capabilities() -> {adapter, version, environment, supported_actions, channels, limits, fingerprint}
connect(session_policy) -> session_id
health() -> {session_id, alive, last_heartbeat_utc, observed_state}
submit(request) -> ack | delivery_unknown
poll(correlation_id) -> result | pending | transport_incomplete | unknown
reconcile(job_id) -> observed_state + evidence
cancel(correlation_id) -> confirmed | requested | not_supported
```

`InternalLuaAdapter`, `WindowsUIAdapter`, `TimelineFileAdapter` hinter derselben Vertragsschicht. Kombination möglich, z. B. WindowsUIAdapter startet Bridge, interner Adapter transportiert Aufträge. Adapterwahl über tatsächlich nachgewiesene Fähigkeiten und Policy. Nicht jeder Adapter kann jede Aktion ausführen; `NOT_SUPPORTED` ist ein gültiger Zustand. Keine blinde Wiederholung über einen zweiten Adapter bei unbekannter erster Ausführung.

Request v1: `schema_version`, `request_id`, `correlation_id`, `session_id`, `job_id`, `step_id`, `attempt_id`, `mode`, `action`, `module_id`, `module_version`, `context{project_id,timeline_id,page,clip_id,comp_id}`, `inputs`, `depends_on`, `checkpoint_ref`, `idempotency_key`, `created_utc`, `deadline_utc`, Größen-/Integritätsfelder und Authentifizierungsbezug.

Result v1: `request_id`, `correlation_id`, `session_id`, `module_version`, `script_status`, `job_status`, `native_status`, `resource_status`, `observed_utc`, `checkpoint`, `outputs`, `error{code,class,expected,actual}`, `next_action`, `independent_tasks_allowed`, `dependent_tasks_allowed`, Endmarker und Integritätsprüfung. Persistente Empfangs-/Result-Speicherung, passende Sitzungs- und Korrelations-ID zwingend. `ACK` ohne Result ist nicht Complete. `RESULT` mit Fehler bedeutet keine Freigabe. Alte Sessionwerte nie als neue Antwort interpretieren.

### 7.3 Transportregeln und Betriebsgrenzen

Ordnertransport nur falls lokale Tests bestehen: eindeutiger Staging-Request, erst nach vollständiger Erstellung veröffentlichen; Reihenfolge der nummerierten Stücke explizit sortieren und Vollständigkeit, Hexformat, Anzahl, Größe, UTF-8 und Hash/Endmarker prüfen (Hashprüfung im Host zwingend; im Lua-Host abhängig von verfügbaren sicheren Implementierungen). 48 Byte/Stück aus Drittprotokoll ist ein Testkandidat, kein Herstellerlimit. Keine beliebigen Pfadnamen als Code interpretieren. Kleine Steueraufträge; größere deklarative Pläne/Medien über geprüfte Registry-Dateireferenzen und erlaubte Import-APIs. Bei Daten-Parser nur reine Grammatik/JSON; `bmd.readstring` nicht als sicherer Parser für untrusted Inhalte voraussetzen, kein `loadstring`/`eval`.

Antwortslot bis sicherer Host-Speicherung schützen, kein Überschreiben durch parallele Anfrage. Bei `Fusion.prefs` nur eigenen namespaced Schlüssel lesen, keine fremden Einstellungen ändern oder ganze Datei ausgeben. Prüfe Teil-Lesezustände, Dateiwachstum, Latenz, Neustart und sonstige Prefs-Integrität. Falls mehrere SetData-Updates nicht atomar persistiert werden, Header/Body/Endmarker und Generation eindeutig prüfen. Keine hohe Pollingrate erzwingen, wenn UI oder Datenträger beeinträchtigt werden; messen, Backoff, bounded retry. Drittbericht über Absturz beim unmittelbaren Ordnerlöschen nach Editorwechsel: Linger (30 s als Startkandidat) und sichere hostseitige Bereinigung nur bestätigter eigener Ordner, keine Garantie. Getrennte Stop-/Owner-/Heartbeat-Zustände; hostseitiger Timeout beendet ein laufendes natives Skript nicht automatisch.

Konsolenfallback: konservativ maximal 6.000 UTF-8-Bytes pro kompletter neuer Befehlsübergabe inklusive Wrapper; genaue Grenze offen. Masterplan §4.3 Grenzserie 4096/6000/6442/8192/10000/12000/13574/13585 und falls nötig 16384 Bytes, ASCII+Unicode, harmlose Print-Tests, Endmarker. Limit gilt für diesen Transport, nicht automatisch für installierte Skriptdateien, JSON-Mailbox oder Tool-Output. Größenlimits pro Kanal messen und registrieren. Bestehende getestete lange Skripte sind historische Ausnahmen, keine neuen produktiven Defaults.

### 7.4 Programmstart, Wiederverbindung, Playback und kontrollierter Stopp

- PID/Startzeit/Fensterhandle und bestätigte Prozessidentität erfassen. Vor UI-Eingabe richtigen Benutzerdesktop, Fenster, Projekt, Dialog und Fokus prüfen. Keine ungezielten Tastenfolgen. Zwischenablage nur wenn nötig, vorübergehend sichern und kontrolliert wiederherstellen ohne Nutzeränderungen zu überschreiben.
- Resolve.exe aus inventarisierter Konfiguration starten, Bereitschaft durch echte Antwort/Capabilities nachweisen, nicht nur Sleep. Bridge über zulässigen internen Skriptstart oder gemessene UI-Automation starten. Manueller Start einmal pro Sitzung ist Testfallback, nicht volle P01-Abnahme.
- Nach Neustart neue Session/Owner, offene Requests `RECONCILE_REQUIRED`, keine Zombie-Bridge. Handle/Projekt/Clip/Comp neu auflösen, nicht alte Lua-Handles wiederverwenden. Playback in Fusion und relevanten Edit-Seiten prüfen; unbekannter Zustand führt zu Defer.
- Kontrollierter Stopp: neue Aufträge sperren, laufende native Aktionen feststellen und je Eigentümerpolicy abschließen oder ausdrücklich abbrechen, eigenen Projektzustand sichern, Bridge beenden, zulässiges Quit/GUI-Schließen testen, Prozessende verifizieren. Reihenfolge beachten: falls `Quit()` über Bridge erfolgt, Bridge nicht vorher abschalten. Fremde manuell geöffnete Projekte/Programme nicht ungefragt schließen. Kein hartes Kill nur wegen Timeout. Wenn sichere Beendigung nicht möglich ist, `STOP_BLOCKED` mit Grund.

### 7.5 Sicherheitsgrenze

Interne Bridge kennt nur kleine administrative Aktionen (`ping`, `capabilities`, eigener `stop`) und freigegebene `action` mit Modul-ID@Version. Kein `run` für beliebigen Code. Eingaben Host UND Bridge nach Schema, Typ, Grenzen, Kontext, Requestgröße, Idempotenz und Sitzung prüfen. Eine in derselben Benutzerumgebung veröffentlichte Session-ID/Token ist Schutz gegen veraltete/versehentliche Aufträge, nicht gegen bösartige Prozesse desselben Windows-Nutzers. ACL, restriktive API und ggf. getrenntes Konto ergänzen; Bedrohungsmodell ausdrücklich entscheiden. Keine ungeprüfte Behauptung vollständiger Sandbox-Sicherheit.

Importe (.comp/.setting/OTIO/FCPXML/Presets) nur aus erlaubter Registry oder validiertem Staging mit erwarteter Revision/Hash und strukturellem Allowlist-Schema. Statischer Scan zusätzlich, aber Denylist allein reicht nicht; ausführbare Script-/Expression-Felder nur aus vorab geprüften Vorlagen. Dateiüberprüfung unmittelbar vor Import, keine veränderbaren fremden Pfade; Junction/Symlink/UNC/Windows-Normalisierung prüfen. Keine ungenehmigten Automatic-Script-Einstellungen erhöhen. Separates Testprojekt ist Schutz gegen Bedienfehler, keine Sicherheitsgrenze gegen beliebigen Code. Entwicklungsmodus braucht getrennte Schreibroots, eingeschränkte Rechte, Testmedien und Prüfung vor Ausführung. Kein LLM-generierter Lua-Code direkt in realem Produktionsprojekt. Für nicht vertrauenswürdigen Code zusätzliche echte Prozess-/Dateirechte-Isolation oder nicht ausführen.

## 8. P02: Modulare Lua-Runtime, Controller und Zeitbasis

### 8.1 RuntimeBuilder und Schnittstellenregister

Kernmodule gemäß Masterplan §11.2; bestehende Funktionen statt Zwang zu neuen Klassen. Host-seitiger RuntimeBuilder fasst geprüfte Lua-Module in eine versionierte ausführbare interne Skriptdatei zusammen, falls `require/dofile/loadfile` fehlen. Prüfe zuerst lokale Menüscripts, Dateigröße, Modul-Ladeverhalten und Syntax. Kein dynamisches Laden untrusted Auftragsinhalts. Runtime-Manifest: Modul-ID, Version, Quellhash, Abhängigkeiten, erlaubte Aktionen, Buildhash, Zielumgebung, Testnachweis, Lizenz, alte bekannte gute Version. Installation/Update nur im Wartungsfenster, freie Ressource, Backup, eindeutiger Start-/Stop, Readback der tatsächlichen Runtime-Version, Rollback bei Regression. Keine Hashfunktion im Lua-Host voraussetzen; Host validiert freigegebenes Build-Artefakt, Bridge meldet eingebettete Versions-/Manifest-ID; lokale Integritätsmöglichkeiten testen.

| Modulgruppe | Verantwortlichkeit und Tests |
|---|---|
| Context/Playback/Viewer | sichere Projekt-/Timeline-/Editor-/Clip-/Comp-Auflösung, Wiedergabe prüfen, Vergleichsansicht ohne Output-Änderung |
| Compatibility/DataAdapter | Version/RegID/Capability, defensive `pcall`, numeric/non-object Liste, direkte/nested Polygonformate, Matrix-Offsets, klare Fehlercodes |
| Media/Timeline/Timebase | Bins/Imports, stabile IDs, Trackvertrag, Clip-Platzierung, Dauer/Overlap/Nesting, Marker, masterbasierte Formate |
| Fusion/NodeConnection/Controller | sichere Nodes und Links, bestehende Controller prüfen/parametrisieren, Import/Export und Migration, Readback |
| Animation/Camera/Framing | Keyframes/Expressions, 2D/3D, Parallax, Fill/Contain/SafeArea, zeitliche Profile |
| Title/Branding/Transition | TextPlus, Schriften, Logos, Übergänge, Titelanimation, Audio-/Schnittbezug |
| Particle/Light/Color | freigegebene Intensitäten, Effekte, Turbulenz, Helligkeit/Farbmatch; Color-Page separat nachweisen |
| Mask/Segmentation/Tracking | Ellipse/Rechteck/Polyline, Kantengradient, Point/Planar, Rohdaten und Korrektur, externe KI-Freistellung als P06 |
| Render/Profile/Cache | Native Jobs, eindeutige Ausgabe, Polling, Exportprofile + explizite Korrektur, Reuse/Invalidierung |
| Validation/Recovery/Knowledge | unabhängige QA, Journaling, Fehlerklassifikation, Rückrollweg, Lehrmaterial und Regression |

Jede Aktion erhält konkrete Eingabe-/Ausgabeschemas, Vor-/Nachbedingungen, erlaubte Seiteneffekte, native Signatur, unterstützte Version, Fehlercodes (z. B. CTX, LINK, NODE, TIME, POLY, TRACK, RENDER, SEC, RESOURCE), Tests, Belege und Rollback. Bereits bestätigte AP-/DR-IDs im historischen Register V1.2 erhalten, Masterplan §10 als aktualisierte Nachweisbasis migrieren. V0.3 meldet fehlende lokale Referenzdateien; Fundorte P00 prüfen, vorhandene heruntergeladene Referenzen importieren, fehlende `.comp` ggf. aus Testprojekt neu exportieren. Keine behaupteten Dateifunde.

### 8.2 Controller-First und Lebenszyklen

Controller-Discovery über ID/Manifest, RegID, Parametertypen/-grenzen, Version, Graph/Abhängigkeiten und lokale Kompatibilität, nicht nur sichtbaren Namen. Bei kompatiblem Controller nur tatsächlich geänderte Parameter setzen und lesen. Fehlt er, einmal geprüfte Vorlage installieren; inkompatible Version → Staging-Kopie/Migration, Original erhalten. Keine ungeprüfte freie Expression aus LLM. Die Bridge soll kleine Parameterbefehle statt immer neue lange Lua-Skripte erhalten.

| Klasse | Beispiele / Lebensdauer |
|---|---|
| Runtime | Dispatcher/Context/Readback während Sitzung, beim Neustart aus geprüftem Build |
| Projekt | Branding/Master-Profile, projektbezogene Version, in Produktion instanziiert |
| Szene | Kamera, Titel, Übergang, Partikel, Licht, Farbe; je Szeneninstanz |
| Objekt | Kontur, Maske, Alpha, assetbezogene Revision |
| Tracking | Point-/Planar-Rohdaten, quellbezogen und schreibgeschützt |
| Integration | unabhängige Korrektur, Farbe, Maßstab für Objekt × Zielszene |
| Profil | deklarative Kreativ-/Format-/Render-/Ressourcenparameter, versioniert |

Vorlagenmanifest und registrierte `.comp`/`.setting`-Dateien, Hash der unveränderten Template-Datei, bei Instanz separate kanonische Graph-/Schema-Fingerprints und Parameterrevision. Ein Byte-Hash eines erneuten Comp-Exports muss nicht gleich sein (dynamische Serialisierung/Positionen/Parameter); strukturelle Gleichheit anhand validierter kanonischer Felder, nicht pauschaler Datei-Hash. T-CTRL-01: Installation → speichern → Neustart → discover → nur Parameteränderung → Readback, keine doppelten Nodes. T-CTRL-02 Migration, T-CTRL-03 fehlender Controller einmal installieren und erneut parametrieren. Tracking-Persistenz und Wiederverwendung in neuer Zielszene getrennt prüfen.

### 8.3 TimebaseManager – verpflichtender Kern

Unsere Tests hatten unterschiedliche FPS (Audioquelle 24, Master 30, neue Timeline 24), feste Standbilddauer trotz Framevorgaben, unterschiedliche Endframe-Semantik und exakt trimmbare verschachtelte Timelines. Zentraler TimebaseManager normalisiert Quellframes, Timelineframes, Audio-Samples, Fusion-Renderbereich, Timecode, Beats und Render In/Out. Intern rationale FPS/Integer-Frames oder Samplepositionen, keine laufend aufsummierten Float-Rundungen. Halb-offene Intervalle `[start,end)` intern; Adapter übersetzt zur nachgewiesenen inklusiven/exklusiven API-Semantik (Render MarkOut/Clip-Ranges einzeln testen). FPS/Drop-Frame/Starttimecode niemals raten. Readback tatsächlicher Start/Dauer/Ende nach Platzierung. Bei fixer Standbilddauer bestätigten Nested-Timeline-/Trim-Weg einsetzen, nicht still falsch schneiden.

T-TIME: 24/30 fps, Standbilder 1/2/5/7 s, Nested-Spannen, volle Audioquelle und Ausschnitt, Musikmarker auf Beats, Überblendungsdauer und Endframe; FHD/Hochformat mit richtiger Master-FPS; Abweichung maximal ein Frame nur wo Profil das ausdrücklich erlaubt, ansonsten framegenau. Keine ungewollte Stille/schwarze Lücke, A/V-Ende kontrolliert. Historischen 21-s-Test 24 fps als Referenz behalten, nicht mit 30-fps-Produktionsmaster verwechseln.

## 9. P04–P07: Die tatsächliche Videoproduktionsstätte

### 9.1 Auftragsarten und Produktionsrezepte

Erster Standard: selbst produzierte, intern freigegebene APORIA-Musik → cinematisches Musikvideo (zunächst kurzer Test, danach vollständiger Song). Weitere Profile: atmosphärische Natur/Spezies, Weltraum, düsterer Trailer, ruhige emotionale Szene, rhythmische Performance, reine Visualizer, Shorts/Hochformat, Produktpräsentation. Profile kombinieren Dramaturgie, Medienkategorien, Zeitregeln, Kamerakurven, Effektgrenzen, Framing, Farbwelt, Titel/Logo, Reuse und Export. Kein Effekte-Zwang: Partikel/Parallax/Tracking nur wenn gestalterisch sinnvoll. Historische Controller-/Profilparameter werden aus Masterplan §§8/11/16/17 übernommen und gegen aktuelle Runtime getestet.

Produktions-DAG (Referenz): Song-ID → Analyse/Lyrics-/Dossierbezug → Regiebrief → Medienkandidaten → Storyboard → Schnittplan → Framing/Controllerparameter → Timeline/Staging → bei Bedarf vorberechnete Szene → finale Timeline → Render → unabhängige QA → Registry und Vorschau → Bewertung/Lernfall.

### 9.2 Materialauswahl, Songverständnis und Schnitt

- Bestehende APORIA-Bildbibliothek und kategorisierte Resolve-Bins nutzen. 11.708 verknüpfte Bilder, 8.194 sortiert, 3.514 in Aussortierung laut bisherigem Teststand; keine Qualitätsgarantie der Klassifikation. Originale nicht kopieren/verschieben. Quarantäne standardmäßig nicht auswählen.
- Registry: Planet/Spezies/Motiv, technische Eigenschaften, Rechte, Tags, Quelle, Revision, Vorschaubild, Qualität, Nutzungshistorie. Bildnamen nur Hinweis. Dossier/Story berücksichtigen; falsche Spezies oder unpassende Bildinhalte vermeiden. Vision-Modell nach lokalem Test, nur relevante Thumbnails/Kontaktbögen laden, nicht alle Originale gleichzeitig.
- Vorhandene Musik-API `/analyse` laut V0.3 mit BPM, Beats, Taktanfängen und LUFS prüfen. Ergänzen: Onsets, Phrasen, Abschnitte, Drops/Höhepunkte, Energieverlauf, Lyrics-/Stimmungsbezug und Konfidenz. Instrumentale oder unregelmäßige Musik braucht nicht zwingend beatgenauen Schnitt. Niedrige Konfidenz → konservativer manueller Profilrhythmus, kein erfundener Beat.
- Regisseur schreibt Szene mit `scene_id`, Zielwirkung, Abschnitt, Asset-ID/Revision, `[start,end)`, Übergang/Overlap, Fokus/SafeArea, Controllerparametern und Reuse-Referenzen. Validator prüft vollständige zeitliche Abdeckung, Überlappungen, Zielauflösung/FPS, verfügbare und zulässige Assets, Parameterranges, Audio-Ende, Budget. OTIO/FCPXML optional für Grobschnitt; getestete Lua-Append-/Nesting-Wege bleiben verfügbar. Keine Annahme, dass Import alle Fusion-/Transition-/CustomData-Informationen erhält.
- Framing: 16:9/9:16 unterschiedliche Safe Areas, Motivfokus, Fit/Fill/Contain nach Profil, kein Strecken; ungewollte schwarze Ränder/zu kleine 3D-Ebene erkennen. Titel lesbar, Kamerageschwindigkeit passend zur Musik, visuelle Variabilität ohne Effektreizüberflutung. Historischer Demo-Framingfehler F18 als Regression.

### 9.3 Medienpool und vorhandene Masterstruktur schützen

Projekt `NEXUS_VIDEO_FOUNDATION_V1`, MediaPool `NEXUS_VIDEO_FOUNDATION` und bestehende Ordner (Masterplan §5.1): `00_MASTER_TIMELINES`, `01_BILDER`, `02_PHONOTHEK`, `03_TITEL`, `04_HINTERGRUENDE`, `05_VIDEOMATERIAL` (inkl. `00_NEXUS_TESTRENDER`, `01_VORBERECHNETE_MODULE`, `02_TRANSPARENTE_MODULE`), `06_KAMERABEWEGUNGEN`, `07_TRANSITIONS`, `08_PARTIKEL`, `09_LICHTEFFEKTE`, `10_VISUALIZER`, `11_OVERLAYS`, `12_INTROS`, `13_OUTROS`, `14_LOGOS`, `15_TEST_TIMELINES`, `16_PRODUCTION_TIMELINES`, `99_APORIA_Aussortiert`. Vorhandene fünf Masterformate 1920×1080, 3840×2160, 1080×1920, 2160×3840, 1080×1080 jeweils 30 fps (tatsächliche Namen/Settings aus Projekt lesen), unverändert. Spurvertrag und Medienklassifikation gemäß Masterplan §5.3/§6. Testprojekt `NEXUS_DEV_SANDBOX` und ggf. `NEXUS_BRIDGE` nach Zustimmung, Produktionsarbeit in geprüfter Kopie/Staging. Kein erneuter Massenimport, erst Registry-/Bin-Abgleich.

### 9.4 Freistellung, Tracking und wiederverwendbare Module (P06 eigenständig)

Bereits bestätigt: geometrische Masken, SoftEdge, Polygonkonturen/Keyframes, Point Tracking über klassische Tracker-Daten, Planar Tracking mit Matrix-Transfer, unabhängige Nachjustierung, Alpha-Export/-Reuse. Der bisherige manuell angenäherte Pflanzen-Cutout war qualitativ unzureichend; keine automatische Objekterkennung behaupten. Ziel: einzelne Pflanzen/Figuren/Tiere/Gegenstände mit korrekten Konturen und weichen Kanten aus Bild oder Video gewinnen, editierbare Rohmaske/Tracking separat speichern, auf andere Hintergründe setzen und als Alpha-Asset wiederverwenden.

P06: kostenlose lokale Segmentierungs-/Matting-Kandidaten inventarisieren und Lizenz/HW/Qualität prüfen; Referenz-Pflanze (feine Blätter, Hintergrundreste) und bewegte Figur (Verdeckung, Konturänderung, Haare/Fell/Kleidung) als kleiner Testkorpus; bei Bedarf manuell definierter Prompt/ROI. Maske pro Frame zeitlich konsistent, mehrere Konturen/Aussparungen, richtungsabhängige Gradienten falls erforderlich, Fehlstellen-/Drift-Erkennung, Tracking und Korrektur getrennt. Tracking-Matrizen/Point-Koordinaten mit Zeitbasis und Quellhash registrieren; Änderungen der Zielszene dürfen Rohtracking nicht zerstören. Alpha-Farb-/Premultiply-Kanten und Lichtanpassung prüfen; Export als unterstütztes hochwertiges Alpha-Format und Wiederimport auf mindestens zwei unterschiedlich helle Zielhintergründe. Automatische Masken-Pixel-/Konturprüfung mit Referenzmaske (wo vorhanden), visuelle Prüfung sonst. P06 sperrt nur entsprechende Profile, nicht den einfachen P07-Musikvideo-Slice.

### 9.5 Rendern, Vorberechnung, Wiedereinbindung

- Native Presets sind Hilfen; NEXUS-Profil bleibt SSOT. Im Test wurde Render-Modus beim Laden nicht wiederhergestellt, deshalb Modus/Codec/Format/FPS/Audio/Alpha/Bereich explizit setzen und auslesbare Felder prüfen, übrige am fertigen Export validieren. `StartRendering({id},false)` nicht als Garantie für dialogfreie Auftragserstellung interpretieren; Queue-/Kontext-/Dialogtests erforderlich.
- Eindeutiger Dateiname mit Asset-/Job-/Revision und Attempt-Staging; Pfad reservieren und vorhandene Dateien/Jobs prüfen. Native Job-ID und Zielpfad dauerhaft speichern. Bei bestehendem gültigem Ergebnis Reuse; bei veränderten Eingaben neue Revision. Keine fremden Renderaufträge ändern/löschen.
- Ausgabe zunächst intern: H.264/AAC MP4 für Standard, DNxHR HQX 10-Bit MOV als hochwertiges Zwischenmodul, DNxHR 444 mit geprüftem Alpha für transparente Elemente (bisher lokal getestet). H.265/andere Formate, PNG/EXR etc. nur nach Capability-/Dateitest. Kein Studio-exklusiver Codec voraussetzen.
- Komplexe Szenen, Partikel, 3D, Simulationen nach Kosten-/Reuse-Profil vorberechnen; einfache Effekte live. Render-Cache/Proxy als zusätzliche Werkzeuge, nicht mit registrierten Zwischenmodulen verwechseln. Editierbare Originale erhalten. Native Complete → Dateiexistenz, Stabilität, Decode/ffprobe/QA → Registry/MediaPool-Import ohne Duplikat → Verwendung in neuer Timeline über Asset-ID.
- Rendering/Tracking asynchron starten, Rückmeldung und Lock erhalten, unabhängige CPU-/Planungsarbeiten weiter. Native Aufrufe, die selbst blockieren, separat klassifizieren; kein Versprechen asynchroner Bedienbarkeit ohne Test.

## 10. OpenWebUI: Agenten, Tools, Bedienoberfläche und Serienbetrieb

### 10.1 Integration als echter Tool- und Worker-Workflow

V0.3 sieht FastAPI-Video-API auf Port 8780 neben Musik-API 8770 vor. Das ist ein Kandidat, keine installierte Funktion. Vorhandene Ports, Auth, Docker/Host-Topologie und Start-/Stop-Mechanismus prüfen; vorhandenen gemeinsamen Toolserver erweitern, falls dieser bereits passend ist, oder separaten Video-Service mit demselben NEXUS-Backend betreiben. OpenWebUI unterstützt laut offizieller Dokumentation OpenAPI-Toolserver; lokale Version und Function Calling mit dem gewählten Modell nachweisen. Kein MCP/mcpo nötig, wenn die OpenAPI-Integration funktioniert. Keine unnötigen Admin-Python-Funktionen mit Vollzugriff. Server authentifiziert Toolaufrufe und erzwingt Rechte unabhängig vom UI-Filter und LLM-Prompt. Loopback oder ausdrücklich zugelassenes isoliertes Container-Netz; keine offene LAN-/Internet-API. Auth wie bestehendes Musik-API-Muster nur nach Prüfung; Secrets im sicheren Host-Store, nicht in Modellkontext/Logs.

| Öffentliche logische Aktion | Akteur / Wirkung |
|---|---|
| org.overview, org.capabilities | Eigentümer/Leitung: Status der Abteilungen und freigegebene Fähigkeiten |
| video.submit / video.batch.submit | Produktionsleiter bzw. autorisierte UI: validiert und reiht WorkOrder(s) ein; Antwort Job-ID |
| video.status / video.events | Status/Belege/Timeline-/Renderinformationen für berechtigte Rolle; paginiert |
| video.assets.search, video.plan.validate | Fachrollen: zugelassene Medien/Parameter/Sollprüfung |
| video.resume / video.cancel | berechtigte UI/Scheduler: Recovery oder Abbruchanforderung, keine unkontrollierte Gewaltbeendigung |
| video.validate / video.rate | QA oder Nutzer: neuer Prüfauftrag bzw. gekennzeichnete Bewertung |
| learning.cases / learning.candidate.propose / learning.status | Lehrer/F&E: Kandidaten workflow, keine freie Ausführung |
| learning.review | unabhängige Prüfer/Policy: Prüfnachweis, keine Selbstfreigabe |
| video.release | nur autorisierte Leitung/Eigentümer, Rights-Gate und P09 |
| worker.step.execute / native.render.submit / native.render.poll | interne Worker, nicht im allgemeinen Modell-Toolkatalog |

`operationId`, Request/Result-Schemas, Auth, Rollenrechte, Timeouts und Fehlerklassen verbindlich versionieren; tatsächliche URL-/Toolnamen an bestehendes System anpassen. Submit muss nach persistentem Commit sofort Job-ID liefern. Falls UI-Chat abbricht, läuft lokaler Worker weiter; Status über persistente API, Polling oder vorhandenen Ereignisstream. Keine Modell-Warteschleife, die Minuten lang einen Toolcall offen hält. Tool-Ergebnisse dürfen keine neuen Berechtigungen enthalten. Native Lua-/Shell-/Filesystem-Aktionen ausschließlich über interne freigegebene Worker.

### 10.2 UI-Mindestumfang – NEXUS-Unternehmenszentrale

Bestehendes Layout/Panele/Tools inventarisieren, Video an vorhandene Bedienlogik anschließen. Keine komplette OpenWebUI-Neuentwicklung als P01-Voraussetzung. Erste UI kann bestehendes NEXUS-Panel, native Tool-Ansicht und verlinkte lokale Dashboard-Seite nutzen. Ein eigenes Panel/Plugin bzw. Sidecar-UI nur nach Capability-Test, ohne Core-Fork als Pflicht. Oberfläche benutzt denselben API-/DB-Status; keine separate Queue in der UI.

| Ansicht | Inhalt und Aktionen | Abnahme |
|---|---|---|
| Zentrale Übersicht | Abteilungen, aktive Jobs, nächste Aufgaben, blockierte Entscheidungen, Ressourcen | Ist-Daten, keine erfundenen Agentenaktivitäten |
| Video-Auftrag | Song/Serie/Filter, Kreativ-/Export-/Formatprofil, Test/Produktion, Reuse, gewünschte Stückzahl, Policy | ein normaler Chat-/Panelauftrag erzeugt persistenten Job |
| Live-Produktion | DAG, Rolle/Agent, Fortschritt, Native Job-ID, Statusalter, Checkpoint, Fehler, nächster Step | Chat schließen und wieder öffnen; korrekter Zustand bleibt |
| Medienbibliothek | Suchfilter, Vorschaubild, Planet/Spezies, Alpha/Module, Version/Rechte/Bewertung, Herkunft | referenzierte statt duplizierte Medien, sichere Preview |
| Qualitätsprüfung | Video-/Kontaktbogen-Vorschau, technischer Bericht, kreative Mängel, Rechte, Vergleich, Bewertung | technischer und kreativer Status separat sichtbar; Nutzerfeedback persistent |
| Agenten & Akademie | Rollen, Fähigkeiten, Kompetenzstufe, Skills, Lehrer, aktuelle Aufgaben, Prüfstatus | echte Kompetenz-/Ausführungsbelege statt dekorative Liste |
| Lernen/F&E | Fehlerbuch, Lernfall, Kandidaten, Vergleich/Baseline, Testergebnis, Freigabestatus, Rollback | Kandidat und aktive Version unterscheidbar |
| Ressourcen/Betrieb | GPU/VRAM/RAM/CPU/Disk, Modelle, Lock, Queue, Defer-Gründe, kontrollierter Pause/Stop | keine falsche Freigabe bei Render, sichere Statusalter-Anzeige |
| Portfolio/Berichte | fertige Videos/Songs, Abteilung, Durchlaufzeit, Reuse, Fehler-/Qualitätsstatistik | aus Registry/Journal berechnet, keine neuen Schattenstatistiken |

Minimum P07: Auftragsdialog, persistente Queue/Live-Status, Ergebnisvorschau, Qualitätsbericht, Bewertung, kontrollierter Stop/Resume und klare Blocker. P08/G03: Organisation, Lern-/Akademieansicht, Seriensteuerung und aussagekräftige Statistiken. UI-Abnahme zusätzlich zur reinen OpenAPI-Toolverbindung. Der Eigentümer soll Produktionsprofile und Ziele festlegen können, ohne Lua-Parameter zu lernen.

### 10.3 Autonomer Serienbetrieb (P08)

Einmal freigegebene Serienpolicy definiert Songfilter, Stückzahl/Zeitraum, Formate, Stilprofile, erlaubte Ressourcen, Reuse, Qualitätsgrenzen und interne Ausgabe. Scheduler übernimmt nächste geeignete Songrevision selbstständig, kein Bestätigungsdialog nach jedem Lied. Job-Duplikate vermeiden; manuelle Stop-/Pause- und Ausnahmeliste. Bei blockiertem Job andere unabhängige Jobs fortführen. Dauerhafte Queue/Worker müssen bei Neustart wieder aufnehmen. Keine automatische Serienproduktion ohne klare Grenzen (Stückzahl, Speicherquota, Ressourcen-/Kostenbudget), keine unkontrollierte unendliche Schleife. Keine Veröffentlichung als Nebenwirkung der Produktion.

## 11. Ressourcen, Speicher und Cache – gemeinsame Konzern-Dienste

### 11.1 Ressourcenmanager und Betriebsprofile (P03)

Ein Scheduler für Musik, Video und spätere Abteilungen. Die bekannte Zielhardware RTX 4090 und 32 GB RAM ist beim Inventar zu bestätigen, einschließlich Treiber, tatsächlicher VRAM-/RAM-Kapazität, Windows-Auslagerungsdatei, Datenträgertypen und freier Kapazität. Aufträge haben geschätzten und tatsächlich gemessenen Ressourcenbedarf. Acht logische parallele Aufträge bleiben ein Ziel; ein großer GPU-Job kann mehrere Kapazitätseinheiten belegen. Keine künstliche Parallelisierung eines gemeinsam genutzten Resolve-UI-Kontexts.

| Profil (logische Namen) | Verwendung |
|---|---|
| `cpu_light` / `background` | Metadaten, Planung, Journal, kleine Registry-Arbeiten |
| `cpu_heavy` | umfangreiche Analyse/CPU-Verarbeitung, begrenzt |
| `gpu_light` / `gpu_heavy` | Vision, lokale Modelle, KI-Bild/Audio, nach gemessenem Speicherbedarf |
| `gpu_exclusive` | besonders große Jobs; bestehendes `gpu_exklusiv`-Profil als Ausgangspunkt |
| `resolve_read` / `resolve_write` | geprüfte Statusabfragen bzw. exklusive UI-/Projektmutation |
| `resolve_render` / `resolve_tracking` | native Berechnung, Instanz und Gerätebudget reservieren |
| `disk_heavy` | große Intermediate-/Cache-Dateien und Exporte |

Die geplanten Profile sind Kombinationen von Ressourcenanforderungen, keine zweite Queue. Erfasse CPU/RAM, GPU/VRAM (z. B. vorhandene NVIDIA-Tools), I/O, freien Speicher pro physischem Datenträger, Prozess-/Modellzustände, Resolve-Cache und temporäre Daten, Pagefile-Wachstum. Warnung bei zunehmender Speicherkonkurrenz, keine Löschung der Auslagerungsdatei oder Systemcaches als automatische Maßnahme. Messwerte mit Zeitstempel und Qualität der Messung. Unbekannte Kapazität nicht als frei behandeln. Prioritäten, Aging und Fairness zwischen Musik/Video, keine dauerhafte Verdrängung kleiner Jobs. Messung von Last und reservierter Kapazität trennen; Belegung durch manuelle Prozesse mitberücksichtigen.

Speicherprognose: für komprimierten Export ungefähr `bitrate_bits_s * duration_s / 8` plus Audio/Overhead, Sicherheitsfaktor (Startkandidat 1,2), Zwischenmodule, vorhandene Reservationen und erwarteter Cache. Für DNxHR/Sequenzen anhand Auflösung/FPS/Codec und realer Testgröße statt H.264-Schätzung rechnen. Mindestreserve und Cache-Quota pro physischem Datenträger konfigurieren; bei mehreren Roots auf F: Kapazität gemeinsam bilanzieren. Vorschlag 50 GB Reserve für große Video-Work-Volumes, 6 GB RAM/1 GB VRAM als Kandidaten aus V0.3 nur nach Baseline und Nutzerpolicy anpassen, keine starren nachweislosen Grenzwerte. Datenträgertyp und Leseschreibprofil zuerst feststellen; begrenzter Test in genehmigtem Work-Ordner (z. B. bis 256 MB), nicht dauernd Benchmarks während Produktion.

### 11.2 Vorläufige physische Zuordnung – Entscheidung in P00

V0.3 meldet folgende Pfade/Freikapazitäten aus dem lokalen Inventar von Claude Code. Sie wurden bei Erstellung dieses Dokuments nicht auf dem Windows-Rechner unabhängig geprüft. Erneut read-only verifizieren.

| Zweck | Pfad / Vorschlag | Regel |
|---|---|---|
| APORIA-Quellbilder | `D:\Aporia_BauListe\Github\Aporia\Aporia\assets\bilder` | nur lesen, MediaPool-Verweise |
| Musik-Master | `E:\Musik_master` | nur lesen, Lizenz je Asset |
| Alte Testexporte | `D:\Aporia_BauListe` | Referenzen/Relink prüfen, keine automatische Verschiebung |
| NEXUS-Kern | `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\NEXUS` | vorhandene DB/Module wiederverwenden |
| Musikpipeline | `E:\AI Programms\Musik_Pipeline` | vorhandene Integration erhalten |
| Video-Integrationscode | `E:\AI Programms\Davinci_resolve_pipeline` | Kandidat; vorhandene gleichwertige Struktur bevorzugen |
| `VIDEO_MASTER_ROOT` | `F:\Video_master` | Vorschlag, F: laut V0.3 ca. 758 GB frei; Typ/Speed prüfen |
| `WORK_ROOT` | `F:\NEXUS_Video_Work` | Vorschlag; eigener Arbeitsbereich je Job/Attempt |
| P01-Sandbox | `F:\NEXUS_SANDBOX_P01` | Vorschlag, Zustimmung vor Anlegen |
| Resolve Utility-Skripte | `%APPDATA%\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts\Utility` | tatsächlichen Pfad prüfen; nur eigene geprüfte Skripte versioniert installieren |
| Bridge-Mailbox | eigener restriktiver Runtime-/Work-Unterordner je Instanz/Sitzung | unabhängig vom Job; nur Host und autorisierte Bridge |

Keine endgültige Laufwerkswahl nur aufgrund eines freien GB-Werts. C:/D:/E:/F:/G: können physisch anders zugeordnet sein. Resolve-eigene Cache-Clips-Location und Projektbibliothek vor Änderungen feststellen. Keine bestehenden System-/Medienpfade ohne Migrations- und Relink-Plan verändern. Physische Medienroots durch Eigentümer bestätigen, Konfiguration zentral speichern, keine hardcodierten Pfade in Skills oder Produktionsprofilen.

### 11.3 Logische Ordnerstruktur und Datenspeicherung

Masterplan §§12.2–12.6 maßgeblich; folgende Struktur zeigt die Umsetzung. Bestehende Ordner gleichwertig übernehmen, keine zweite Bibliothek neben dem Master.

```text
VIDEO_MASTER_ROOT/
├── 00_Test_Renderings/
├── 01_Fertige_Videos/
├── 02_Vorberechnete_Szenen/
├── 03_Kamerabewegungen/
├── 04_Hintergruende/
├── 05_Partikel/
├── 06_Lichteffekte/
├── 07_Uebergaenge/
├── 08_Overlays/
├── 09_Intros/
├── 10_Outros/
├── 11_Visualizer/
├── 12_Titelanimationen/
├── 13_Logoanimationen/
├── 14_Transparente_Videos/
├── 15_Zwischenrenderings/
├── 16_Proxy_Medien/
├── 17_Render_Cache/         # nur nach bestätigter Cache-Location / Policy
├── 18_Render_Protokolle/
└── 99_Quarantaene/

WORK_ROOT/<job_id>/<attempt_id>/
├── input.json
├── analysis.json
├── scene_plan.json
├── checkpoints/
├── logs/
├── render_stage/
├── validation.json
└── result.json

INTEGRATION_ROOT/
├── docs/ contracts/ registry/ adapters/
├── lua/{runtime,core,modules,tests}/
├── controllers/ profiles/{production,render,creative,resources}/
├── skills/ validation/ migrations/ journal/
└── releases/               # geprüfte Runtime- und Modulversionen
```

Organisations-, Lern-, Rollen- und Policy-Daten logisch im vorhandenen NEXUS-Kern verwalten; falls entsprechende Verzeichnisse fehlen, nach P00 eine zentrale Ablage für `org`, `learning`, `policies`, `evidence` und `tests` bestimmen. Nicht unter jeder Produktionsstätte eine unabhängige Schule, DB und Queue anlegen. Registry und DB sind maßgeblich, JSON/Markdown dienen Schema, Manifest, Wissenspaket, Austausch und prüfbarem Export. Große Medien/Cache nicht in Git; keine Secrets, unbereinigten Fremdpfade oder personenbezogenen Debugdaten in veröffentlichte Repos.

### 11.4 AssetRegistry, Versionen und Lebenszyklus

Jedes Original bekommt stabile Asset-ID und Revision; jedes erzeugte Artefakt neue ID/Revision mit Herkunft, SHA-256, canonical path, Typ, technischen Eigenschaften, Zeitbasis, Rechte-, Qualitätsstatus, Quell-IDs/Hashes, Modulen, Profilen, Generatorversion, Native IDs (wo verfügbar), Parent-Job, Verwendung und Retention. Logische Kategorien/Tags statt physischer Kopien für jede Kategorie. Pfad oder sichtbarer Name allein ist keine Asset-ID. Originalhash bei Aufnahme/Änderungsverdacht verifizieren; für wichtige Reuse-/Releaseentscheidungen Inhaltsintegrität prüfen. Staging-Datei vollständig prüfen, dann atomar auf demselben Volume veröffentlichen (volumeübergreifend sichere Copy-Verify-Commit-Strategie), erst danach Registry-Status aktiv setzen; fehlende DB-/Dateiänderungen über Recovery abgleichen. Partial-Dateien nie freigeben. Versionsnamensschema gemäß Masterplan §12.5; keine ungewollte Überschreibung oder unregistrierte Medienverschiebung.

Lebenszyklus: `STAGED` → `TECH_VALIDATED` → `REVIEW_PENDING` → `RELEASED_FOR_INTERNAL_REUSE` (falls zugelassen) bzw. separates Rechte-/öffentliches Release-Gate. `STALE`, `QUARANTINED`, `MISSING`, `REJECTED` bleiben differenziert. Freigegebene Bibliotheksmodule, Originale, aktive Job-Artefakte, referenzierte Zwischenmodule und Belege nie automatisch löschen. Cache-Quoten nur eigene regenerierbare, unreferenzierte Cache-Dateien nach überprüfter Ablauf-/Retention-Policy bereinigen; kein beliebiger `rm -r` und keine fremden Resolve-Caches. Erst Vorschau/Journal und bei genehmigter Policy tatsächliche Bereinigung. Verwaiste Dateien melden; sichere Reconcile- und Relink-Tests.

### 11.5 Abhängigkeiten, Fingerprints und gezielte Invalidierung

Gerichtete Artefakt-/Parameterabhängigkeiten in vorhandener DB: Quellmedium → Analyse/Segmentierung/Rohtracking → Szenenplan/Controller-Instanz → Integration/Zwischenmodul → Timeline → Render → technische QA → kreative/rechtliche QA. Nicht jeder Knoten hat alle Vorgänger; explizite Kanten gemäß tatsächlicher Nutzung. Fingerprint je Schritt aus Modul-/Schema-/Controller-/Profilversion, kanonischen Parametern, Eingangsrevisionen/Hashes, relevanter Laufzeit-/Resolve-/Modellrevision, Seed, Fonts/LUTs/anderen tatsächlichen Abhängigkeiten. Keine pauschale Aufnahme irrelevanter Versionsstände, die alles invalidieren. Reuse nur bei gleichem Fingerprint, existierendem gültigem Artefakt, kompatiblem Kontext und aktueller erforderlicher Freigabe. Unterschied zwischen veraltetem Artefakt und historischen korrekt erzeugten Versionen: alte Version behalten, neue Jobs verwenden neue Revision.

| Test | Änderung | Neu | Reuse |
|---|---|---|---|
| T-DAG-01 | identischer Job | nichts, ggf. Integritätsprüfung | alle gültigen Schritte |
| T-DAG-02 | Kamera-/Controllerparameter Szene 3 | nur betroffene Szene und Nachfolger | andere Szenen, Rohtracking |
| T-DAG-03 | Quellbild geändert | abhängige Segmentierung/Rohtracking/Szene und Nachfolger | unabhängige Assets |
| T-DAG-04 | neuer Song | Analyse, Zeitplan, zeitabhängige Szenen, Timeline, Export/QA | zeitunabhängige Module |
| T-DAG-05 | nur Exportcodec/-bitrate | Export/QA | Timeline, Szenen |
| T-DAG-06 | Datei fehlt/korrupt | gezielte Regeneration nach Reconcile | nicht betroffene Schritte |
| T-DAG-07 | Trackingparameter geändert | Rohtracking und Nachfolger | unabhängige Segmentierung/Quellen |
| T-DAG-08 | nur Tracking-Korrektur | Korrektur/Integration und Nachfolger | Rohtracking |
| T-DAG-09 | QA-Regel/-Modul verbessert | relevante QA erneut | unveränderte Renderdatei |
| T-DAG-10 | Bewertung geändert | zukünftige Auswahlrevision | abgeschlossene Produktion |
| T-DAG-11 | Font/LUT/Seed/Modell geändert | nur tatsächliche abhängige Generierungs-/Gestaltungsschritte | unabhängige Stufen |
| T-DAG-12 | Zielauflösung/FPS geändert | Timebase/Framing und abhängige Module/Export | formatunabhängige Quellen/Rohdaten |

Performance-Abnahme T-PERF: gleiche repräsentative Szene (z. B. 3D+Parallax oder Partikel), gleiche Ausgabeparameter; Live, Render-Cache und hochwertig vorberechnetes Modul getrennt messen. Warm-/Cold-Cache, mindestens mehrere vergleichbare Läufe, Peak RAM/VRAM, Render-/Walltime, Diskverbrauch, Reuse-Zeit und technische/visuelle Gleichwertigkeit. Keine pauschale Behauptung bestimmter FPS-Ersparnis. Entscheidung anhand Anzahl erwarteter Wiederverwendungen und Qualitätsanforderung, nicht Cache pauschal aktivieren. Vorberechnung kann bei einmaliger Nutzung teurer sein.

## 12. Qualitätsmanagement, Veröffentlichungsgrenze und Reporting

### 12.1 Unabhängige technische QA (P04)

Vorhandenes `qualitaet.video_pruefen` und QV01–07 laut V0.3 prüfen und erweitern; keine doppelte Validator-Pipeline. Masterplan §18.1 verbindlich. Technische Abnahme nutzt ffprobe/FFmpeg oder bereits bewährte Werkzeuge, ohne Native Complete als Dateiprüfung zu verwechseln.

| Prüfgruppe | Soll-Nachweis |
|---|---|
| Identität/Datei | erwarteter reservierter Pfad, Existenz, stabil/komplett, Dateihash, keine Verwechslung |
| Struktur | Container, Video-/Audiostreams, Codec, Auflösung, FPS/Timebase, erwartete Dauer/Framezahl |
| Decode | vollständiger Decode ohne unerwartete Fehler/fehlende Frames, keine ungewollten schwarzen Bereiche |
| Audio | gewünschter Stream, Dauer, Lautheit/True Peak gemäß Profil, keine unerwünschte Stille/Clipping, A/V-Synchronität |
| Alpha | echte Transparenz einschließlich Testüberlagerung/Alpha-Pixelprüfung, keine schwarzen Farbsäume; nur bei Alpha-Profil |
| Schnitt/Framing | keine unerwünschten Lücken, Streckung, falscher Ausschnitt oder kleine 3D-Fläche, erwartete Text-Safe-Area |
| Wiederverwendung | Datei/Graph/Profil kompatibel, editierbare Ursprungsdaten erhalten, Registry/Media-ID und Import ohne Duplikat |

Blackdetect, Silence- und Loudness-Schwellen pro Profil; beabsichtigte Fade-Bereiche nicht automatisch als Fehler werten. Codec-/Pixelprüfung allein ersetzt keine visuelle Prüfung. Fehlerhafte Datei als `QUARANTINED`/Mangel registrieren, ggf. nur den betroffenen Schritt reparieren. QA-Status nicht als Jobstatus der nativen Berechnung missbrauchen.

### 12.2 Kreative und semantische Prüfung

Kreativprüfer erhält Auftrag, Songabschnitte, Storyboard, Asset-/Dossierbezug, Kontaktbogen/Videoausschnitte und Timingdaten. Bewertet dramaturgische Entwicklung, Motivtreue, abwechslungsreiche Bildwahl, Musikbezug, Bildqualität, Lesbarkeit, Schnittfluss, Farb-/Lichtkonsistenz, gezielte statt willkürlicher Effekte. Prüfer sieht auch problematische Frames, nicht nur schöne ausgewählte Vorschaubilder. Bei Unsicherheit oder unzureichendem Vision-Modell `HUMAN_REVIEW_REQUIRED`; kein automatischer kreativer Erfolg ohne passende Belege. Reparaturplan mit exaktem Scene-ID/Timecode/Mangel/empfohlener Änderung, maximal begrenzte Iterationen. Der ausführende Regisseur/Operator kann seine eigene Arbeit nicht als endgültig freigegeben markieren.

### 12.3 Rechte, Veröffentlichung und wirtschaftliche Verwertung (P09)

Song-, Bild-, Dossier-, Schrift-, Stock- und Effekt-Lizenz/Quelle separat erfassen. Historischer Song aus Musik-Master war nur technischer Test, nicht automatisch zur Veröffentlichung berechtigt. Eigenproduktion ebenfalls auf verwendete Samples, Stimmen, Modell-/Asset-Lizenzen prüfen. Stufen `TECH_VALIDATED`, `CREATIVE_APPROVED`, `RIGHTS_CLEARED`, `RELEASE_APPROVED` unabhängig. Rechte-/Sicherheitsgate hart, niemals mit Rating verrechnen. Veröffentlichung erst nach expliziter Freigabe oder später separat genehmigter Release-Policy; unbekannte Rechte → gesperrt. Kein ungefragtes Hochladen auf YouTube/Website, keine Käufe, keine künstliche Reichweiten-/Streaming-Manipulation. P09 liefert fertiges Veröffentlichungspaket (Video/Audio, Metadaten, Titel/Beschreibung, Cover-/Vorschau, Rechtebericht, Profil), nicht automatisch einen veröffentlichten Beitrag.

### 12.4 Konzernkennzahlen und Verbesserungsberichte

Aus bestehenden Registry/Job-/Lernjournalen ableiten: Durchlaufzeit je Job/Abteilung, Queue-Wartezeit, technische Erstabnahme, kreative Bewertung, Retry-/Fehlerrate je Modulversion, Reuse-/Cache-Treffer, Peakressourcen und Diskverbrauch, Lernkandidaten (angenommen/abgelehnt/revertiert), Kompetenznachweise, freigegebene vs. blockierte Artefakte. Keine rein quantitätsbasierte Belohnung. Baseline zuerst erfassen, Zielwerte später festlegen. Wochen-/Produktionsberichte sind aus realen Daten zu erzeugen, nicht aus Agenten-Selbstauskünften. Wirtschaftliches Controlling zunächst intern (Produktionszeit, Aufwand, tatsächlich freigegebene Ausgaben); externe Vermarktung P09 separat.

## 13. Sicherheit und Wiederanlauf der gesamten Organisation

- Produktions-, Entwicklungs- und Testmodus werden serverseitig getrennt; projekt-/datei-/toolgebundene Rechte und getrennte Write-Roots. Ein Resolve-Sandbox-Projekt ist keine echte OS-Sandbox. Keine beliebige Codeausführung auf Produktionshost unter dem Vorwand des Lernens.
- Tool-Scope nach authentifizierter Rolle und Job; Agenten erhalten nur benötigte Daten. Rollen-/Kompetenzänderungen sind auditierbar, keine Selbstbeförderung. Prompt Injection durch Medien-/Dokumentinhalte und fremde Skilltexte testen.
- Backups vor Schema-/Runtime-/Konfigurationsänderungen; Restore in Testumgebung tatsächlich durchführen. Versions-/Manifest-Hashes, signierte oder vertrauenswürdig verwaltete Releases je bestehender Infrastruktur; keine produktive Mutation durch Kandidatenagenten.
- Programm-/Worker-Lifecycle in zentralem Service-Manager (vorhandenen Autostart/Autostopp prüfen); kein eigener unkoordinierter Dienst pro Rolle. Nach Ausfall offene Jobs, Artefakte und Locks reconciliieren. Bei nicht erreichbarer Anwendung `BLOCKED/DEFERRED`, nicht Erfolg simulieren.
- Kontrollierter Pause/Stop auf drei Ebenen: neuer Job gesperrt, laufende Schritte abgeschlossen/gezielt abgebrochen, Dienst/Anwendung nur bei sicherem Zustand beenden. Musikpipeline und manuelle Nutzerprogramme nicht ungefragt stoppen.
- API nur autorisiert lokal/isoliert, Secrets nicht in Chat/Logs, minimale Logs und Retention. Kein externer Zugriff oder Cloud-Transfer ohne entsprechende Policy. Regelverletzungen als echte Sicherheits-/Qualitätsfälle behandeln, nicht durch hohen Nutzen wegwägen.
- Sicherer Betriebsmodus als Fallback: nur read-only Status und unabhängig planbare Steps; manuelle Bridge klar als Teilautonomie anzeigen. Bei Upgrade von Resolve/OpenWebUI/Python/FFmpeg/Modell/Treiber die betroffenen Capability-/Regressionstests wiederholen; bis dahin alte Freigabe nicht ungeprüft übertragen.

## 14. Verbindlicher Test- und Abnahmekatalog

Historische Einzeltests bleiben in Masterplan V2.0 §10 und Register V1.2. Nicht alle manuell wiederholen. Überführe sie in Regression-Fixtures; fehlende Einzelbelege kennzeichnen. Jeder neue Test: ID, Umgebung/Version, Mode, Eingaben, erwartetes Ergebnis, tatsächlicher Wert, Zeit, Beleg, Nebenwirkung, Cleanup/Rollback, Status, unabhängiger Prüfer. Keine produktiven Daten in P01-Tests. Kritische Fehler blockieren das zugehörige Gate; andere unabhängige Aufgaben weiter.

### 14.1 P00/G00 Inventar und Schutz

| Test-ID | Abnahme |
|---|---|
| T-INV-01 | Inventar vorhandener NEXUS-Dateien/DB-Schemata/Tools/Rollen/Schule/Skills/Scheduler/UI und Resolve-/FFmpeg-/Python-/Ollama-Versionen; Git/Backup/Start-/Stop-Pfade; keine Mutation |
| T-INV-02 | fünf Master-Timelines, Settings, Spur-/Binvertrag und 11.708 Medienstand read-only erfassen; historische Artefakte/Fundorte und Abweichungen dokumentieren |
| T-INV-03 | Quell-/Work-/Master-/Cache-Roots, Datenträgertypen und realer freier Speicher; Eigentümerentscheidung; keine neue redundante Bibliothek |
| T-INV-04 | DB-/Runtime-/Musikpipeline-Backup und Restore-Konzept; Migration nur auf Kopie verifizieren |
| T-ORG-01 | alle bestehenden Rollen/Abteilungen/Services auf SSOT mappen, keine doppelten Agentenidentitäten |

### 14.2 P01-A: Kanal-Machbarkeit (zuerst minimal, anschließend Belastung)

| Test-ID | Abnahme |
|---|---|
| T-CAP-01 | Utility-Skript startet in Sandbox und liefert sichtbaren eindeutigen Beleg, z. B. Testmarker/-bin |
| T-CAP-02 | Globals/BMD/Fusion-Funktionsinventar Menü-Host vs. Konsole; Unterschiede dokumentieren |
| T-CAP-03 | Verfügbarkeit/Persistenz `SetPrefs`, `SavePrefs`, `SetData`, `loadfile` getrennt; Fremdberichte lokal bestätigen/widerlegen |
| T-CAP-04 | kurzer Polling-/Lifecycle-Test (bis 60 s); UI bedienbar, Stop zuverlässig, Latenz/Last messbar |
| T-IN-01 | geordnete Ordnerstücke 100 B, 2 KB, bis zur gemessenen Kanalgrenze inkl. UTF-8/Umlauten; bytegenau, fehlende/doppelte/falsche Stücke abgelehnt |
| T-IN-02 | sichere verzögerte Bereinigung eigener Auftragsordner; Editorwechsel/Reconcile ohne Absturz (bekannten Absturz nicht absichtlich auf Produktivprojekt provozieren) |
| T-SD-01 | `fu:SetData` Menü-Host/Konsole; Live-Antwort während Resolve läuft, 20 Wiederholungen ohne Verlust; tatsächliche Latenz protokolliert |
| T-SD-02 | Rückgabepayloads 1/16/64 KB hex bzw. schrittweise sichere Größenserie; Grenzen und Prefs-Integrität prüfen; bei Fehler abbrechen und Limit reduzieren |
| T-SD-03 | Teil-Lesezustand, Integritäts-/Endmarker-/ID-Prüfung, Wiederholung; nach erfolgreichem Kleinsttest längerer 300-Roundtrip-Soak ohne hängende Anfragen als vorgeschlagener Abnahmewert |
| T-SD-04 | sauberer Neustart, alte Session-/Antwortwerte ignoriert |
| T-CH-SIG | Signalflag wird erkannt, gemessene Polling-/CPU-/Disk-Last akzeptabel |
| T-CH-IN-1/2/3 | nur bei Bedarf: Comp-, Schnittdatei-, UI-/Paste-Kandidaten; valide Daten/Unicode, tatsächlicher Input und Nebenwirkungen |
| T-CH-OUT-1/2/3 | nur bei Bedarf: Comp-/Metadaten-/Timeline-Export; Datei entsteht live, vollständige Antwort |
| T-UIA-01..04 | Fenster/PID korrekt; Menüstart; Konsole und Endmarker lesen; falscher Fokus/Modal/DPI/verschobenes Fenster/Clipboard sicher behandeln |
| T-CONSOLE-LIMIT | Byte-Serie aus §7.3, keine Mutation; tatsächliche Obergrenze des verwendeten Transportwegs dokumentieren |

Praktische Stop-Regel: erst kleiner harmloser Test, dann Wiederholungen und Lasttests. Keine komplette Bridge programmieren, wenn die kleinste Rückmeldung schon nicht zuverlässig funktioniert. Bei lokalem Fehlschlag Alternativen testen, Ergebnis BLOCKED_LOCAL oder Teilautonomie mit Beleg. Externe Berichte nicht als bestandene Tests zählen.

### 14.3 P01-B: Roundtrip, Autonomie und Negativtests (hartes Gate)

| Test-ID | Erwartung |
|---|---|
| T-RT-01 | ping mit korrekter Sitzungs-/Korrelations-ID und Endmarker |
| T-RT-02 | Version/Projekt/Seite als Readback, tatsächlicher Editorwechsel verifiziert |
| T-RT-03 | isolierten Marker einmal setzen und unabhängig zurücklesen |
| T-RT-04 | falsches Projekt/Timeline/Clip → CTX-Fehler, keine Mutation |
| T-RT-05 | falsche ID/fehlende Endmarke → TRANSPORT_INCOMPLETE, keine blinde Wiederholung |
| T-RT-06 | gleicher Idempotenzschlüssel → kein doppelter Marker |
| T-RT-07 | Render/Tracking/Playback busy → DEFERRED; sicherer Status; fremde Aktion bleibt unangetastet |
| T-RT-08 | unerwarteter Modal-Dialog → sichere Erkennung, Timeout und Reconcile, kein blindes Klicken |
| T-RT-09 | verlorenes ACK und verlorenes Result bei eigener Testmutation → DELIVERY_UNKNOWN/Reconcile, keine Duplikate |
| T-RT-10 | zwei konkurrierende Hosts/Anfragen → Transportlock schützt Antwortzuordnung |
| T-START-01 | Resolve vom Host starten; Bereitschaft durch echte Antwort |
| T-START-02 | kontrollierter Neustart mit offenem Testjob; neue Session, Recovery, keine Duplikate |
| T-START-03 | Bridge nach Neustart ohne manuellen Klick starten; zweiter Start keine Zombie-Sitzung |
| T-START-04 | hängender Test-Worker/Lease abgelaufen → Ressource UNKNOWN bis geprüft; kein unkontrolliertes Kill |
| T-START-05 | kontrolliert speichern/stoppen/schließen; tatsächliches Prozessende, fremde Anwendung bleibt unangetastet |
| T-PLAY-01 | laufende/gestoppte Vorschau in Fusion und relevantem Edit-Kontext unterscheiden oder sichere zulässige Alternative nachweisen |
| T-SEC-01 | Aktion außerhalb Allowlist/Modulversion unbekannt → abgelehnt |
| T-SEC-02 | Liedtitel mit `]]`, Quotes, Script-Text → ausschließlich Daten |
| T-SEC-03 | Pfadtraversal, Junction/UNC außerhalb Root, überschreibbarer Import → abgelehnt |
| T-SEC-04 | Entwicklungsaktion im Produktionsmodus → CTX_MODE_MISMATCH |
| T-SEC-05 | nicht freigegebene Comp mit Script/Expression oder unzulässiger Graph-Struktur → abgelehnt |
| T-SEC-06 | alte Session, falsches Token/Deadline, fremder API-Client → abgelehnt |

**P01 vollständig bestanden:** zulässiger interner/UI-Transport, Roundtrip-T-RT-01..10 dreimal hintereinander als vorgeschlagene Mindestabnahme, T-START-01..05, relevante Playback-/Kontext- und Sicherheitstests, kein Copy/Paste und kein manueller Bridge-Neustart. Kanalgrenzen/Fehlerzustände belegt. Ein erfolgreicher Menü-Klick oder Ping allein ist nur P01-A-Teilerfolg. P01-B darf im Sandbox-Adapter eine minimale persistente Intent-/Result-Schicht für Tests verwenden; produktiver gemeinsamer Job-Scheduler folgt P03. Sicherheitsbasis vor Roundtrip-Mutation implementieren, nicht erst nach dem Gate.

### 14.4 P02–P06: Runtime, Scheduler, Bibliothek, Zeitbasis und Gestaltung

| Test-ID | Erwartung |
|---|---|
| REG-ALL / REG-FUS / REG-TRK / REG-REN / REG-MED | Masterplan §10 und F01–F18 als automatisierte Regression; relevante historische Parameter und Fehler reproduzieren; keine pauschale Freigabe |
| T-RUNTIME-01 | installierte geprüfte Runtime meldet richtige Build-ID, vollständige Modulaktion, Größe/Reload-Grenze; nach Update Rollback der alten Version nachweisbar |
| T-CTRL-01..03 | Controller bleibt nach Neustart, Migration sicher, fehlendes Modul einmal installiert, zweiter Lauf nur Parameter |
| T-TIME-01..06 | Zeitbasisfälle gemäß §8.3, präzise FPS-/Spannen-/Audio-/Overlap-/Master-Abnahme |
| T-JOB-01 | zwei unabhängige Jobs, korrekte Zuständigkeit/Queue |
| T-JOB-02 | Render läuft und unabhängige Analyse läuft weiter |
| T-JOB-03 | verlorene Antwort nach AddRenderJob → Reconcile, kein Doppeljob |
| T-JOB-04 | Neustart mitten im DAG → nur fehlender Step erneut; Lease nicht blind freigeben |
| T-JOB-05 | belegter Writer → DEFERRED, kein unkontrollierter Zugriff |
| T-RES-01..07 | plausible CPU/RAM, GPU/VRAM, Disk, Prognose/Reserve, Cache-Quota, Schutz registrierter Assets, verwaiste Dateien |
| T-DAG-01..12 / T-PERF | Invalidierung und Reuse gemäß §11.5; tatsächlicher Leistungsvergleich |
| T-QA-01 | 10-s-A/V, HQX, Alpha, falsche Dauer/Codec/fehlendes Audio/korruptes Artefakt; korrekte Annahme bzw. Ablehnung |
| T-QA-02 | wiederimportiertes Modul in neuer Timeline, Alpha auf anderem Hintergrund, keine doppelte Registry-Referenz |
| T-QA-03 | technische Prüfung erfolgreich, aber absichtlich schlechte Bildkomposition → kreative Freigabe verweigert |
| T-MUS-01 | echte Musik-API-Analyse und Phrasen-/Beat-Marker, Konfidenz/Fallback, mindestens drei nachvollziehbar passende Schnitte bei geeignetem Song |
| T-KREA-01/02 | horizontales FHD und vertikales FHD, 30 fps Master, gute Bildfüllung und lesbare Titel; unabhängige Bewertung |
| T-SEG-01/02 | Pflanze + bewegte Figur: konturgenauer Alpha-Cutout, Matting, mehrere Masken, Tracking/Correction separat, zwei Zielhintergründe |
| T-SEG-03 | Rohtracking nach Neustart wiederverwenden; Änderung der Korrektur/Integration verändert Rohdaten nicht |

### 14.5 P07: autonomer Vertical Slice (nicht nur Lua-Demo)

Masterplan §20.2 Referenz: 21-sekündiges cinematisches APORIA-Video über Orvaya, vier passende unterschiedliche Bilder, fünf Szenen, eigener eindeutig intern zulässiger Song/Ausschnitt, Kamerafahrten, Titel, Übergänge, vorhandenes hochwertiges 3D-Modul und transparentes Overlay. Effekte nur wenn sinnvoll. Anschließend vollständiger Song als zusätzlicher Praxistest; 16:9/9:16-Profilfälle aus P05. Die frühere manuell gestartete 24-fps-Demo ist Referenz, keine autonome Abnahme.

| ID | Abnahme |
|---|---|
| T-VS-01 | normaler Auftrag im OpenWebUI-Chat oder Panel → persistenter Job, Planer/Fachrollen, kein Nutzer-Copy/Paste |
| T-VS-02 | Material und Analyse korrekt, Song-/Asset-Revisionen und Regie-/Schnittplan gespeichert |
| T-VS-03 | Staging-Timeline korrekt, Masters/Quellen unverändert, passende Dauer, Controller/Reuse statt Neuaufbau |
| T-VS-04 | eindeutiger Native Renderjob, Outputpfad, unabhängige Arbeit läuft; kein unerwarteter Bestätigungsstopp |
| T-VS-05 | vollständiger Decode, Zeitbasis, A/V, visuelle Qualität, Rechte-Teststatus, Asset-ID/Hash und Vorschau |
| T-VS-06 | identischer Wiederholauftrag nutzt gültige Ergebnisse, keine Duplikate; gezielt geänderte Szene wird neu berechnet |
| T-VS-07 | kontrollierter Fehler z. B. ungültiger Renderparameter → eindeutiger Fehler, nur betroffener Schritt repariert |
| T-VS-08 | Chat schließen/OpenWebUI neu verbinden → Jobstatus/Ergebnis korrekt, kein verlorener Auftrag |
| T-VS-09 | Nutzer kann Vorschau bewerten, Fehler sehen, pausieren/fortsetzen; keine Veröffentlichung als Nebenwirkung |

P07 erst freigeben, wenn P01–P05 für Basisscope bestanden sind, keine kritische Sicherheits-/Integritätslücke offen ist und alle neun VS-Nachweise vorliegen. P06 bleibt Voraussetzung für entsprechende Freistellungsprofile, kein Blocker für einfache Musikvideos.

### 14.6 G01/G02/G03 und P08: Organisations- und Lern-Vertical-Slice

| ID | Erwartung |
|---|---|
| T-ORG-02 | Unternehmensauftrag wird der richtigen Abteilung und erlaubten Rolle zugeteilt; inaktive Abteilung/fehlende Kompetenz sauber blockiert |
| T-ORG-03 | Disposition/Operator/Prüfer/Lehrer besitzen getrennte Werkzeuge und können eigene Ausgabe nicht selbst freigeben |
| T-ORG-04 | zwei Abteilungen nutzen denselben Scheduler/Registry; keine zweite DB/Queue, reproduzierbarer Abteilungsbericht |
| T-EVENT-01 | validiertes Musik-Ready-Ereignis → genau ein autorisierter Videoauftrag; doppelte Eventzustellung kein Duplikat |
| T-EVENT-02 | Musikdatei unvollständig, falsche Revision oder fehlende Rechte → kein unzulässiger Video-/Releasejob |
| T-EVENT-03 | Neustart zwischen Songfreigabe und Videoenqueue → Outbox/Reconcile liefert genau einen fachlichen Auftrag |
| T-SER-01 | mindestens drei geeignete Songs in begrenzter Serie, davon ein kontrollierter Fehler; übrige Jobs laufen ohne Einzelbestätigung weiter |
| T-SER-02 | Pause/Stop/Resume, Speicher-/Ressourcenlimit und Musik-GPU-Konflikt korrekt behandelt |
| T-SER-03 | Kapazitätsziel von acht logischen Jobs im kontrollierten Test prüfen; native Resolve-Writes bleiben serialisiert, kein OOM oder falscher Erfolg |
| L01–L07 | Lernabnahme nach §6.6; realer Folgejob nutzt geprüfte Verbesserung und keine Regression |
| T-UI-ORG | zentrale Übersicht, tatsächliche Rollen/Jobs, Akademie/Lernfälle, Vorschauen/Rating und Ressourcen aus persistenter Quelle |

Erste konkrete Lernabnahme: Nutzer bewertet das Orvaya-Video und benennt z. B. zu kleine Bildfläche oder zu hektischen Schnitt. Lehrer erstellt passenden Kandidaten, unabhängiger Prüfer vergleicht Baseline/Kandidat auf Referenz- und Holdout-Fall. Freigegebene Änderung wird nur bei betroffenen Folgeproduktionen angewandt. Zweiter Auftrag zeigt nachvollziehbar bessere Zielkennzahl und protokollierte Skill-/Profilversion. Kein Wiederholen aller Szenen, wenn nur Framing betroffen. Das ist der Nachweis eines selbstlernenden Systems, nicht nur das Vorhandensein einer Bewertungsfunktion.

## 15. Konsolidierte Roadmap – technische Gates und Konzern-Aufbau

Die P00–P09-Nummerierung des Masterplans bleibt. Neue G-Gates sind Organisationslieferungen, keine Ersatz-Gates. Abhängigkeiten bestimmen Umsetzung; P02-Basis wird vor produktivem P03 benötigt, nicht erst danach. Sichere minimale Test-Dispatcher/Journal-Funktionen gehören zu P01, ohne schon einen zweiten Scheduler zu bauen.

| Reihenfolge | Gate / Arbeitspaket | Lieferung | Abhängigkeit / Abnahme | Rückrollweg |
|---|---|---|---|---|
| 1 | P00 + G00 | Inventar, Delta, Root-/Policy-Entscheidungen, Register-/Belegmapping, Organisationsübersicht | read-only; T-INV, T-ORG-01 | keine Mutation |
| 2A | P01-A | minimaler Hin-/Rückkanal, Capability-/Startprüfung, Sicherheitsbasis | P00 freigegebene Sandbox; kleinster Roundtrip zuerst | eigenes Testskript entfernen/archivieren, Sandbox/Testdaten isoliert |
| 2B | G01/G02 Vorbereitung | Organisations-, Rollen-, Lern-/Event-Schemas, bestehende Komponenten mappen, Testfixtures | P00; nur unabhängig/isoliert, keine Produktivmigration vor Gates | Testkopie/Schema-Kandidat zurück |
| 3 | P01-B | austauschbarer Adapter, sicherer Roundtrip, Auto-Start/Stop/Reconnect, Negativtests | P01-A; T-RT, T-START, T-PLAY, T-SEC | Adapter-/Bridge-Version zurück, sichere Teilautonomie |
| 4 | P02-Basis | RuntimeBuilder, Core Context/Timebase/Media/Timeline/Fusion/Controller/Render, Registernachweise | P01-B; relevante Regression und Controller-Neustart | vorige Runtime/Module, Staging |
| 5 | P03 + G01 | vorhandene DB/Scheduler erweitern, Job/DAG/Locks/Recovery, Organisations-/Policy-Register | P02-Basis, getestete DB-Migration; T-JOB/T-RES/T-ORG | konsistentes Backup/Downmigration, Journal erhalten |
| 6 | P02 erweitert / P04 | übrige geprüfte Module, AssetRegistry, unabhängige QA, Cache-Invalidierung | P02/P03; REG, T-DAG/T-QA/T-PERF | Modulversion zurück, Artefakte nicht freigeben |
| 7 | OpenWebUI-Pilot | authentifizierte Video-API, Rollenprofile, Chat → Job → Status, erstes Panel | P01–P03-Basis; Tool-/Rollen-/Restart-Test | Tool-Eintrag deaktivieren, Musik unverändert |
| 8 | P05 | echte Musikanalyse, Szenenplanung, Framing, Zeitbasis, Formate | P02/P04; T-MUS/T-TIME/T-KREA | Profilversion/Plan zurück |
| 9 parallel | P06 | Objekt-/Videofreistellung, Matting, Tracking, Alpha-Reuse | P02/P04; T-SEG; keine Blockade von Basisscope P07 | Profil/Asset sperren, Rohdaten erhalten |
| 10 | P07 | autonomer Musikvideo-Vertical-Slice, UI-Mindestumfang, technische/kreative/rights Review | P01–05, T-VS-01..09 | Job/Staging behalten, nicht freigeben |
| 11 | G02 abschließen / P08 / G03 | abteilungsübergreifende Ereignisse, begrenzte Serie, Akademie und echter Lernzyklus | P07; T-EVENT/T-SER/L01..07/T-UI-ORG | Event-Policy pausieren, Kandidat zurück, Musik unverändert |
| 12 | P09 | Veröffentlichungspaket, Freigabe und kontrollierte wirtschaftliche Verwertung | P07/P08, profilabhängige Rechte/Qualitätsgates | Release sperren; keine automatische Veröffentlichung |

**Engpassregel:** Bei P01-Blockade nur zulässige Alternativen und isolierte Organisations-/Wissens-/Planungsarbeiten weiterführen. Nicht einfach so tun, als sei die Video-API einsatzbereit. Die Organisations-Foundation soll auch mit einer manuell gestarteten Test-Bridge vorbereitet werden können, doch vollständige Autonomie bleibt gesperrt. Keine großen neuen Abteilungen implementieren, bevor Musik und Video als erster Verbund tatsächlich funktionieren.

## 16. Abgleich und Traceability gegenüber Masterplan V2.0

Die folgende Matrix ordnet alle Hauptkapitel und die bisher benannten AP-Gruppen des Masterplans zu. Sie ist eine **Planabdeckungsprüfung**, kein Nachweis bereits installierter Funktionen. Die feinere maschinenlesbare Matrix wird aus dem bestehenden Register migriert; jede historische Einzel-ID bleibt erhalten. Bei Implementierung muss jede Zeile tatsächlichen Modul-/Testnachweis, Beleg, Umgebung, Status und Rollback erhalten. Bisher nicht getestete Anforderungen werden nicht durch Gruppierung als erledigt markiert.

| Masterplan V2.0 | V0.4 Abschnitt / Gate | Nachweis/Erweiterung |
|---|---|---|
| §1 Auftrag/Ziele, §2 Redline | §§0–1, 13–17 | unverändert, operative Entscheidungsrechte, Budget-/Originalschutz |
| §3 Organisation / ORG01–02 | §§2–3, 6, 14.6; G00–G03 | jetzt ausführbarer Organisationsstart, Rollen-/Serviceverträge, Lern- und Abteilungs-Gates |
| §4 Foundation/Kanal/Konsolengrenze | §§7–8; P00/P01 | separate Kanal- und Runtime-Tests, keine pauschale 6-KB-Dateigrenze |
| §5 Projekt/Master/Spuren / AP01–02 | §9.3; T-INV-02, REG-MED, T-TIME | alle fünf Master geschützt, tatsächlicher Spurvertrag aus Original |
| §6 Medien / AP03.01–04 | §§9.2, 11.4; P04 | verknüpfte Bilder, Registry, Kategorien/Quarantäne, Rechte/Hash/Reimport |
| §7 Musik/Verwertung / MUS01–02, VER01–02 | §§4.2, 9.2, 10.3, 12; P05/P08/P09 | echte Musik→Video-Übergabe, Serie, kein ungeprüfter Release |
| §8 prozedurale Module / AP04–08, AP12–14 | §§8–9; P02, REG | alle Modulgruppen erhalten, Controller-First, nicht jede Variante Pflicht für P07 |
| §9 Aufträge/Schnitt | §§3–5, 9–10; P03/P05 | WorkOrder/DAG, Native Status, Planvalidierung, persistenter Runner |
| §10.2 Projekt/Timeline / AP03.05.01–11 und AP03.05b | §§8.1/8.3, 9.3; REG, T-TIME | Readback, Standbilddauer/FPS/Audio/Nesting, IDs/Marker |
| §10.3 Fusion/Controller / AP03.05.12–27 | §8; P02, REG-FUS, T-CTRL | Controller-Lifecycle, RuntimeBuilder, Editor-Kontext, Effekte und Parameter |
| §10.4 Render / AP03.05.28–28.3 | §§5, 9.5, 12; T-JOB-03, REG-REN | Preset-Falle, Queue-Dialog, nicht blockierender Start, Wiederimport, Recovery |
| §10.4 Cache/Alpha / AP03.05.29–29.2a | §§9.5, 11; P03/P04 | HQX, Alpha, Registrierung, Reuse, getrennte Cache-/Assetverwaltung |
| §10.5 Tracking/Freistellung / AP03.05.29.2b–2h.2a | §§8.1, 9.4; P02/P06, REG-TRK | Point/Planar, Matrix/Korrektur, Viewer, Masken-/Konturtests |
| offene AP03.05.29.2h.3, .2i–m, .2k | §9.4; P06/T-SEG | komplexe Konturen, Matting, KI-Segmentierung, Alpha-Integration, Farbe/Licht; noch offen |
| AP03.05.29.3 Invalidierung | §11.5; T-DAG-01..12 | konkreter Abhängigkeitsgraph, QA separat |
| AP03.05.30 Ressourcen | §§5, 11; T-RES, T-PERF | zentrale Ressourcen mit Locks/Lease-Recovery und Quoten |
| §10.6 / AP03.05.31–31.4 / AP03.06 Transport | §7, §14.2–3; P01 | Auto-Start/Bridge/Console/Readback/Stop, Alternative, harter Roundtrip |
| AP03.05.32 QA | §12; T-QA | technische, kreative, Rechte, persistente unabhängige Prüfer |
| AP03.05.33 Audioanalyse | §9.2; T-MUS | echter Songbezug, Konfidenz, Phrasen und Timing |
| AP03.05.34 Recovery | §§4–5, 13; T-JOB | unbekannter Zustandsabgleich, persistente ACK/Result, keine Doppelrender |
| AP03.05.35–36 Modulbibliothek/Profile | §8; T-RUNTIME/T-CTRL | versionierte geprüfte Runtime/Controller/Profiles, Neustart |
| AP03.05.37, AP15–16 / §10.7 VS | §§10, 14.5; P07 | manuelle Demo wird echter OpenWebUI-Auftrag inkl. QA/Registry/UI |
| §10.8 Fehler F01–F18 | §§7–9, 14.4; REG-ALL | alle historischen Fehler erhalten; neue Transport-/Recovery-Fälle ergänzen |
| §11 Zielarchitektur | §§2–8 | Verantwortlichkeiten bleiben, neue zentrale Verträge; keine unnötigen Managerklassen |
| §12 Pfade/IDs/Versionen | §11 | Vorschlag F:, Entscheidung offen; Dateilebenszyklus, Registry-SSOT |
| §13 Auftragsmanager | §§4–5 | Zustände/ACK/Locks/Reconcile korrigiert, Eventübergaben hinzugefügt |
| §14 Free-Adapter | §7 | Kandidaten aus V0.3, Transportgrenzen und sichere Fallbacks |
| §15 Lua/Skills/Schulung | §§6, 8 | bisheriger Lernpfad + Organisation/Bridge/Controller/Recovery; überprüfte Kompetenz |
| §16 Rendering/Cache/Ressourcen | §§5, 9.5, 11 | profilbasierter Export, Prognose, Benchmark, Invalidierung |
| §17 kreative Produktion / AP09–11 | §9, §6.4 | Songverständnis, visuelle Qualität, Framing, gewichtete Auswahl, Segmentierung |
| §18 unabhängige QA | §12 | Prüferrechte und getrennte Gates, Review in UI |
| §19 OpenWebUI | §10 | echte Agenten-/Workerintegration, zentrale Bedienoberfläche, keine Chat-Blockade |
| §20 Roadmap/Abnahme | §§14–15 | P00–P09 erhalten, G-Gates/Lern-VS ergänzt, klare Teilautonomie |
| §21 Übergabe, §22 Nachweise | §17 und Quellen | konkreter Ausführungsauftrag, Delta-/Belegpflicht, Originalpläne archiviert |

V0.3 → V0.4 Korrekturdelta: (1) fehlendes ACK = DELIVERY_UNKNOWN; (2) Transport-, Writer- und Compute-Locks getrennt; (3) Lease-Ablauf nicht gleich Freigabe; (4) Sandbox-Projekt keine echte Sicherheitsgrenze; (5) vollständiges P01 inkl. Auto-Start/Stop/Reconnect; (6) RuntimeBuilder statt Annahme `require`; (7) differenzierte Invalidierung/Benchmark; (8) TimebaseManager; (9) einheitliche Nachweisstatus; (10) korrigierte Stop-Reihenfolge und kein unbewiesener Comp-Hash-/RenderJob-CustomData-Readback; (11) konkrete Konzern-/Agenten-, Event- und Lernabnahme; (12) OpenWebUI-Bedienung und Serienproduktion. Alte Entwürfe bleiben als Historie, nicht als parallel gültige Implementierungsanweisungen.

## 17. Startauftrag an Claude Code / NEXUS-Implementierungsagenten

**Arbeite auf Basis dieser V0.4 und des Masterplans V2.0. Keine weitere allgemeine Konzeptphase.** Führe erst vorhandene Komponenten zusammen, statt ein neues NEXUS neben dem alten zu entwickeln. Die folgenden ersten Arbeitsschritte sind zur Freigabe als zusammenhängender Auftrag vorgeschlagen; vor schreibenden Maßnahmen gelten die bestehenden Eigentümer- und Sicherheitsfreigaben.

### 17.1 Erste Ausführung (P00/G00) – direkt beginnen

1. Lies den Masterplan V2.0, historisches Register V1.2, frühere Lua-Testskripte, V0.3 sowie diese V0.4. Pinne Quellen und unterscheide lokale Nachweise von Drittberichten.
2. Inventarisiere read-only bestehende NEXUS-Module, Agenten/Rollen, Skills/Schule/Lernfälle, Validatoren, Scheduler/DB/Locks, Musik-API, OpenWebUI-Tools/Panele/Version, lokale Modelle, Startmechanismen, Hardware/Datenträger und vorhandene Resolve-Dateien. Keine unnötigen Vollscans großer Medien; Registry/Pfade gezielt nutzen.
3. Erstelle `inventory.json`, `implementation_delta.md` und die erste Traceability-Matrix mit Zuständigkeiten, wiederverwendeten Funktionen, fehlenden Bausteinen, Belegen, Test-/Rückrollplan. Keine neue produktive DB/Queue. Relevante bestehende Arbeitspakete erhalten.
4. G00: mappe die vorhandenen Rollen und Dienste auf die Konzernstruktur in §2. Schlage minimalen aktiven Rollensatz und geplante Abteilungen vor. Dokumentiere welche Agenten bereits arbeiten, welche lediglich konfiguriert/geplant sind. Keine Attrappen als aktive Agenten melden.
5. P01-Testprofil erstellen: sichere Sandbox, kleinster Test für `GetSubFolderList`/`SetData` oder zulässigen Fallback, UI-/Menü-Host getrennt, genaue Endmarke/ID und sichere Belege. Keine ungeprüfte fremde Bridge installieren oder freie Codeausführung freigeben.
6. Bündele die wenigen tatsächlich notwendigen Eigentümerentscheidungen (siehe §17.2). Nutze für read-only und bereits genehmigte isolierte Arbeiten die bestehende Freigabe, ohne für jeden kleinen Parameter erneut zu fragen.

### 17.2 Eigentümerentscheidungen (vor schreibenden Schritten bündeln)

| Entscheidung | Vorschlag, nicht bereits bestätigt |
|---|---|
| Video-Master, Work und Testroot | F: sofern Laufwerkstyp/Speed/Freiraum passend; siehe §11.2 |
| Sandbox-Projekt und Bridge-Ablage | `NEXUS_DEV_SANDBOX`, separates Bridge-Projekt nur falls tatsächlich nötig, genehmigter Testordner |
| Fehlende historische Dateien | Download-/Projektpfade gezielt ermitteln, Kamera-Comp ggf. aus Resolve-Testprojekt exportieren |
| Bedrohungsmodell | mindestens Schutz vor Fehlbedienung und untrusted Daten; nicht automatisch alle Prozesse desselben Windows-Nutzers als vertrauenswürdig erklären |
| Organisationsstart | G00 read-only; G01/G02 zunächst testweise vorbereiten; Produktion und Rechte nach Gates aktivieren |
| Serien-/Lernpolicy | interne Outputs, keine Veröffentlichung; Anzahl/Ressourcenlimits; anfangs getrennte Kandidatenfreigabe, spätere risikoarme Automatik ausdrücklich genehmigen |

### 17.3 Nach P00: ausführen statt nur planen

Führe P01-A und P01-B bausteinweise mit echten Messungen aus. Bei einem blockierten Kanal nicht wochenlang dieselbe Methode umbauen; begrenzt nachbessern, geeigneten Fallback testen und Ergebnis eindeutig dokumentieren. Parallel darf G01/G02 in isolierter Form vorbereitet werden, ohne P01 zu umgehen oder produktive Kernkomponenten zu ändern. Nach P01 Gate-Review anhand Belegen, dann P02-Basis/P03 und die weiteren Schritte in §15. Der erste OpenWebUI-Agententest soll früh ein echtes Ping-/Status-Roundtrip nachweisen, der spätere P07 eine vollständige Produktion. P08/G03 beweisen tatsächliches Lernen und abteilungsübergreifende Serienarbeit, nicht nur ein Organigramm.

### 17.4 Abschlussbericht jedes Bausteins (Redline)

```text
BAUSTEIN / GATE:
AUSGANGSZUSTAND + VERSIONEN:
VERWENDETE BESTEHENDE KOMPONENTEN:
DATEIEN / SCHEMA- / VERHALTENSDELTA:
TESTS: ID, SOLL, IST, STATUS, BELEG:
UNABHÄNGIGE PRÜFUNG:
NEBENWIRKUNGEN / SICHERHEIT / RESSOURCEN:
OFFENE PROBLEME / BLOCKER / DEFERRED:
ROLLBACK / RESTORE-NACHWEIS:
GATE: PASS / PARTIAL / BLOCKED / OPEN:
NÄCHSTER ZULÄSSIGER SCHRITT:
EIGENTÜMERENTSCHEIDUNG (nur wenn tatsächlich erforderlich):
```

Kein erfundener Test, keine Erfolgsmeldung ohne Beleg, kein Überspringen harter Gates, keine unkontrollierte Datenänderung. Nach erfolgreicher Abnahme innerhalb freigegebenen Umfangs selbstständig weiterarbeiten; bei Blocker unabhängige Aufgaben fortführen. Die Arbeit ist erst abgeschlossen, wenn NEXUS selbst aus OpenWebUI Aufträge bearbeiten kann, Ergebnisse prüfbar liefert und ein kontrollierter Lernzyklus mit Folgeauftrag nachgewiesen ist. Eine funktionierende Bridge oder ein einzelnes gerendertes Testvideo allein ist nicht das Endziel.

## Anhang A – Arbeitsgrundlagen und externe Referenzen

Lokal im Gespräch vorhandene Referenzartefakte (nicht gleichbedeutend mit physischem Fundort auf Windows):

- `NEXUS_Masterplan_Videoproduktion_und_Organisation_V2_0.md` – verbindliche Anforderungen, Nachweiskatalog, Fehlerregister, Controller-/Skill-/Profil- und AP-Details.
- `NEXUS_DaVinci_Schnittstellenregister_V1_2.json` – historische Schnittstellenbasis, kontrolliert mit Masterplan §10 abgleichen.
- `NEXUS_Vertical_Slice_Test.lua`, `NEXUS_Vertical_Slice_Test_lesbar.lua` – historische manuelle Integration; Render-Fortsetzung und Framingmangel berücksichtigen.
- `NEXUS_Bildordner_erstellen.lua`, APORIA-Import-/Nachsortierungsdateien und Screenshotbelege gemäß Masterplan §22.
- Claude-Code-Entwurf V0.3 (`Eingefügter Text(1).txt` im Gespräch), einschließlich externer Recherche- und lokaler Inventarberichte; V0.2 und Korrekturen bleiben historische Quellen.

Öffentliche Referenzen, am 17.12.2026 für diese Planungsrunde abgeglichen (Dokumentationsnachweis, keine lokale Installation):

- OpenWebUI: https://docs.openwebui.com/features/tools/openapi-servers/ – externe OpenAPI-Toolserver als Kandidat für vorhandene NEXUS-Integration.
- OpenWebUI: https://docs.openwebui.com/features/tools/ und https://docs.openwebui.com/features/functions/ – Tool-/Erweiterungsmodell und Sicherheitsgrenzen; tatsächliche installierte Version prüfen.
- https://github.com/datacg/davinci-resolve-mcp-plus und https://github.com/datacg/davinci-resolve-mcp-plus/blob/main/docs/PROTOCOL.md – Drittanbieterbeschreibung des Ordnernamen-/SetData-Transports und allgemeiner Run-Funktion; kein Freigabenachweis. Vor Übernahme Quellcommit/Release und MIT-Lizenztext lokal prüfen und pinnen.
- https://github.com/datacg/davinci-resolve-mcp-plus/blob/main/WINDOWS.md – berichtete Windows-Einschränkungen, als Testkandidaten behandeln.
- `saadk408/davinci-resolve-lua-mcp` Issues #18/#21/#29/#41: Berichte aus V0.3; lokale Reproduktion offen, nicht als universeller Blockadenachweis verwenden.
- Lokale Blackmagic Resolve-/Fusion-Scripting-Dokumentation laut V0.3; genaue Installationsversion und Signaturen in P00 prüfen.

## Anhang B – Schlussprüfung und offene Entscheidungen

Diese Fassung wurde gegen die tatsächliche Markdown-Datei des Masterplans V2.0, den V0.3-Entwurf und die im Gespräch dokumentierten Test-/Korrekturergebnisse strukturell abgeglichen. Der Masterplan und die historischen Skripte wurden nicht verändert. Neue Schwellen, IDs, Organisationseinheiten, WorkOrder-/Event-Schemas und Speicherorte sind Implementierungsvorschläge. Die Windows-Installation, aktuelle NEXUS-DB, tatsächlichen Agentenkompetenzen, Bridge-Kanäle, Autostart/-stopp und realen Performancewerte konnten in dieser Planungsrunde nicht ausgeführt oder lokal verifiziert werden. Keine der neuen Gates wird als bestanden behauptet.

Nächster Schritt: P00/G00 read-only beginnen, P01-Sandbox-Freigaben gebündelt klären und den minimalen Kommunikationsnachweis ausführen. Gleichzeitig die logische Konzernstruktur auf die vorhandenen NEXUS-Komponenten mappen. Danach keine weitere allgemeine Planungsrunde, sondern Nachweis → Delta → kontrollierte Umsetzung.
