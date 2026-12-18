> **Ersetzt durch V2.4** (18.12.2026): NEXUS_R1_1_Stabilisierungs_und_Effizienzmasterplan_V2_4.md. Dieses Dokument bleibt nur als Historie.

# NEXUS R1.1 – Konsolidierter Stabilisierungs-, Effizienz- und Selbstlern-Masterplan V2.3

**Stand:** 18.12.2026 · **Priorität:** P0 (Stabilisierung vor Funktionsausbau)  
**Status:** PLANUNG / IMPLEMENTIERUNGSAUFTRAG NACH FREIGABE – nicht lokal implementiert, nicht abgenommen  
**Zielgruppe:** Nutzer, Claude Code, Codex, NEXUS-Entwicklungsagenten und unabhängige QA  
**Geltungsbereich:** NEXUS-Foundation, Open WebUI, Ollama, Steuerprogramm, Songserie, Musikdienst, Planner, gemeinsame Wissens-/Lern- und Auftragsmechanismen.  
**Leitbild:** Eine Zentrale, ein Auftragskern, führende Originalquellen, eine Änderungsverwaltung, gemeinsame Statuswahrheit; möglichst wenige Prozesse, möglichst wenig wiederholte Arbeit.

## Teil I – V2.3: verbindlicher Ausführungs- und Stabilisierungsauftrag

### 1. Beschluss und Quellenhierarchie

Der bestehende R1.1-Plan V2.2 ist bereits umfangreich. Der Fehler wäre, ihn durch einen kürzeren Planner-Patch zu ersetzen und die 80 Prüfungen erneut zu verlieren. Dieses Dokument enthält deshalb **alle bisherigen Anforderungen und T01–T80** (Teil II) sowie einen auf den neuesten Claude-Bericht ausgerichteten verbindlichen Arbeitsablauf, Effizienzkriterien und 16 zusätzliche Nachweise T81–T96.

- **V2.3 ist die einzige fortzuschreibende R1.1-Arbeitsfassung.** Teil II ist der integrierte V2.2-Fachvertrag, kein separat auszuführender Plan. Wo Teil I einen Ablauf konkretisiert, gilt dieser; ansonsten bleiben B00–B10, U1–U7, Tests T01–T80, bestehende AP-IDs, Rollen, Policies und Abnahme-Gates aus Teil II unverändert verbindlich. Keine Umnummerierung alter Tests.
- Der übergreifende `NEXUS_Implementierungsplan_V0_4_Konzern_Agentensystem.md` und `NEXUS_Masterplan_Videoproduktion_und_Organisation_V2_0.md` bleiben fachlich führend. V2.3 konkretisiert die Reparatur des gemeinsamen Kerns, ersetzt nicht deren übrige Arbeitspakete. G01/G02-Abhängigkeiten im bestehenden Register verknüpfen; G03/P07/P08 und weitere Abteilungen nicht als fertig ausgeben.
- Ausgangsrevision: `Eingefügter Text.txt` (R1.1 V2.2, 700 Zeilen, aus der Library; vollständiger Text in Teil II), Vorgänger `NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_0.md`. Neuer lokaler Befund: vom Nutzer wiedergegebener Claude-Statusbericht vom 18.12.2026.
- Die lokalen Quelltexte, echte aktive Prozesse, Original-Testmatrix, Rohmesswerte und Rückrollmanifest wurden durch diese Planung nicht geprüft. Lokal vor Änderungen verifizieren. Die Basisspezifikationen der Planungs-/Organisations-Masterpläne wurden für die Einordnung herangezogen; kein behaupteter vollständiger Quellcode- oder Masterplan-Audit. Upstream-Hinweise in Teil II stammen aus V2.2 und werden hier nicht als neu verifizierte Release-Aussagen behandelt.
- Redline-Zyklus: System verstehen → IST/SOLL/Abhängigkeiten belegen → planen → Testdesign und kleinster Test → Plan anhand der Ergebnisse verbessern → Zukunfts-/Regression-/Rückrollprüfung → kontrolliert ausführen → unabhängige QA → dokumentieren/lokal lernen. **Keine Bau- oder Releasefreigabe durch diesen Plan allein.**

### 2. Ausgangslage: ehrlicher Status statt grüner Gesamtsumme

| Befund aus dem Claude-Bericht | Bewertung | Nächstes Beweismittel |
|---|---|---|
| Open WebUI 0.14.1; Automations-Anweisung live, 4/4 Modellentscheidungen korrekt | vielversprechend; Toolauswahl geprüft, keine echte Mutation nachgewiesen | isolierte echte Chat-Aktion und Backend-Reconcile |
| Drei bestehende Automationen unverändert | gemeldet, Originale schützen | lesender Vorher-/Nachherabgleich inkl. IDs, Trigger, Aktivzustand und Revision |
| Banner nur bei neuem Inhalt schreiben | Implementierung gemeldet, noch nicht aktiv bestätigt | kontrolliertes Reload, tatsächliche Version und Write-Count prüfen |
| Open WebUI, Ollama, Steuerung laufen; Musikdienst Port 8770 aus | gemeldeter Snapshot; aus kann absichtlich/normal sein | Dienstmanifest, Bereitschaftsprobe, Soll-/Istzustand; freigegebener bedarfsgesteuerter Start |
| Wissensabgleich fehlerfrei, DB bereit | Sync gemeldet; praktische Agentennutzung und laufende Änderungen offen | neue Markdown-Datei aus VS Code bis echter Abruf/LMMS-Ausführung und QA |
| Reparaturwarteschlange leer | nur Snapshot, keine Aussage über Fehlerfreiheit | Abgleich mit offenen Fehlern, abgeschlossenen/laufenden Jobs und gültigen Originalen |
| Zehn ausgeführte Testsuiten grün | begrenzter Testumfang, kein Freigabebeleg für 80 Einzelkriterien | konkrete Zuordnung der Einzeltests zu T-IDs, Belegen und Versionen |
| Planner erstellt Entwürfe ohne persistente Übergabe | P0 – zentrale Funktionslücke | validierte Planung erzeugt genau einen bestehenden WorkOrder; echter Worker, QA, Wiederanlauf |
| Live-Status im ruhenden Chat nicht nachgewiesen | P0 für geforderte Sichtbarkeit | echte EXE-Arbeit bei offenem, inaktivem Chat; gleiche Job-ID, Status und Aktualisierung ohne Nutzeraktion |
| Zweistündiger Musiktest fehlt | Freigabeblocker T79 | tatsächliche beaufsichtigte Musikproduktion, keine Mock-Zeit und keine künstliche Leerlauf-Wartezeit |

Gemeldete **Alt-Testmatrix** T01–T80: 13 bestanden (16,25 % aller Fälle), 49 blockiert/teilbelegt (61,25 %), 17 nicht geprüft (21,25 %), 1 entfällt (1,25 %). Summe = 80. Das sind keine individuell durch diese Planung verifizierten Testzustände. Die 49 Fälle müssen einzeln in PARTIAL, BLOCKED oder ggf. FAIL aufgeschlüsselt werden; keine pauschale Zuordnung aus dem Bericht. Bei Webhooks T68 und tatsächlichen Nutzungsumfang lokal abgleichen; N/A nur mit Begründung.

**Arbeitsauftrag an Claude/Codex:** vorhandene Testmatrix öffnen, alle 80 IDs auflösen, Belege und getesteten Versionsstand übernehmen. Fehlende ID-Zuordnung bleibt offen; kein Rückerfinden von Tests. T81–T96 neu und zunächst NOT_RUN. Keine Zusammenrechnung von Test-Suiten, Unterfällen und Abnahmekriterien. Für alte Versionen belegte PASS nicht löschen, aber abhängige Ergebnisse bei Änderung als neu zu validieren markieren.

### 3. Zielarchitektur und Zuständigkeit (bestehende Komponenten erweitern)

```text
Open WebUI / SongserieSteuerung.exe / spätere schlanke Auftrags-EXEs
        ↓ authentifizierte Anfrage + Request-ID / Kontext / Modus
Router → schnelle Status-/Infoabfrage ODER Planner
         → Auftragsspezifikation (rev) → Recherche in G01
         → Plan/DAG → deterministische Prüfung + fachliche QA bei Bedarf
         → Policy/Freigabe → Dispatcher / bestehende WorkOrder-API
                              ↓ persistenter ACK(job_id)
                 gemeinsame Queue / Ressourcenmanager
                 ← Bereitschaft, Priorität, Abhängigkeit, Lease →
                      vorhandene Fachagenten/Tools
                 → validierter Output / Ergebnisrevision
                 → unabhängige QA → Abschluss / Bewertung
                 → Erfahrung → Kandidat → Test → Freigabe / Rücknahme
                              ↓
        gemeinsame Status-/Eventprojektion → alle erlaubten Clients
```

Dienste sind nicht Rollen: Acht Agenten können acht logische Aufträge verwalten, ohne acht Modelle oder acht GPU-Renderer zu starten. Router, Policy, Transaktionen, Statusprojektion, Ressourcenprüfung und viele Validatoren sind deterministische Software. Planner plant und beauftragt nur innerhalb autorisierter Verträge, Fachagenten arbeiten, QA prüft unabhängig. KI wird eingesetzt, wenn Unsicherheit, fachliche Bewertung oder Kreativität sie tatsächlich erfordern.

| Verantwortungsbereich | Maßgebliche Quelle / Besitzer |
|---|---|
| Auftrags-/Step-Identität, Status, Entscheidungen, Deltas | vorhandener NEXUS-Kern und G01-Register (lokale Struktur verifizieren) |
| Agentenrolle, Toolfähigkeit, Version/Freigabe | bestehendes Rollen-/Capability-Register, keine auseinanderlaufenden Promptlisten |
| Fachwissen | registrierte Originaldateien der Zentrale_WissenDatenBank; Index/Ansichten sind ableitbar |
| Artifacts/Medien | bestehende registrierte Originale und revisionsgebundene Ergebnisse |
| Ressourcen und Startrechte | bestehender Resource Manager/Launcher mit dokumentierten Profilen |
| Open WebUI | Oberfläche und Adapter für vertraglich geprüfte Funktionen, kein eigenständiger Produktions-Scheduler |
| EXE | Bedienung, Planung/Queue, Ergebnis- und Fehleransicht; kein zweiter Datenbestand |
| Lernen | vorhandener G02-Kandidaten-/Validator-/Freigabekreislauf |
| Sicherheits-, Kosten- und Systemfreigaben | Nutzer/ausdrückliche Policy; niemals Modellantwort allein |

### 4. Arbeitsfolge – zuerst einen zuverlässigen vollständigen Auftragsweg

Nicht alles gleichzeitig neu bauen. Jedes Paket besitzt **IST-Befund, Test-vor-Änderung, minimale Änderung, Regression, Delta, Nachweis und Rückrollweg**. Vor jedem nächsten Paket Gates auswerten, bei roten kritischen Tests keine weitere abhängige Implementierung. Entwürfe und Fixtures dürfen parallel vorbereitet werden; gemeinsame DB-/Runtime-Änderungen unter einem Verantwortlichen und ohne konkurrierende Migrationen.

| Paket / Prio | Auftrag und Abhängigkeit | Ergebnis / Gate |
|---|---|---|
| S00 P0 | B00/B00-U: tatsächlichen Workspace, Branch, Versionen, laufende Jobs, Datenpfade, Rollback/Restore und offene T-IDs aus Claude-Übergabe aufnehmen | Gate G-S00: Originale gesichert, Teststand und Referenzmessung bekannt; keine geratenen Patches |
| S01 P0 | B00-U, B07/B08: Automations-Tool und Banner-Fix real verifizieren, Dienst-/Bereitschaftszustand erfassen; B01/B05-Basis prüfen | G-S01: Referenzintegration läuft oder genaue Grenze; keine Eingriffe in die 3 vorhandenen Automationen |
| S02 P0 | B01–B04: kleinster echter Planner-Vertical-Slice, auf autorisierte Testdaten begrenzt; B05-Claim-Invarianten vor schreibender Ausführung | G-S02: Anfrage → gültiger Auftrag → ACK → Worker → technische QA → Status; kein Auto-Start bei reinem Plan |
| S03 P0 | B02–B06: robusten Planner, Job-Recovery, Entscheidungspolicy und Batchreparatur absichern; Nutzervorgaben/Revisionsgrenzen | G-S03: Fehlerfenster, Revisionen, Parallelität, Pause/Weiter/Cancel; keine verlorenen/doppelten Jobs |
| S04 P0 | B07/B08: echte Statussichtbarkeit, Ressourcengrund, ETA, stille Chats, Offline/Reconnect, EXE-Version | G-S04: beobachtbare Zustände ohne Reload oder falsche Laufanimation |
| S05 P1 (Pflicht) | B03/B10: laufender Wissensimport, praktische LMMS-Verwendung, validiertes Lernen, sichere Versionsfreigabe | G-S05: neue Datei ohne Neustart/Codeänderung nutzbar und neue Aufgabe verbessert oder als noch nicht bewiesen ausgewiesen |
| S06 P1 (Pflicht) | B05/B09/B10: Ressourcen, Modelle, Caches, I/O, Backpressure und Wartbarkeit optimieren **nach Baseline**; isolierte Fehlersimulation und Regression | G-S06: vereinbarte Effizienzziele ohne Qualitäts-/Sicherheitsregression erfüllt; kritische Invarianten 100 % |
| S07 P0 vor Gesamtfreigabe | B09: alle relevanten T01–T96 ausführen/neu validieren; echte kleine Serie, Rollback und T79 ≥ 2 h erst nach kurzen Smoketests | G-S07: technische Abnahme bereit (alle Pflichtfälle PASS; N/A nur begründet; keine kritischen Blocker) |
| S08 P1 Bewährung | B10: produktive Stufen, Feed-forward T80/T96, längeres Monitoring und Nutzerrückmeldung | G-S08: belegte produktive Stabilität und ausreichende Lernbelege, danach Freigabe zusätzlicher großer Abteilungen durch Nutzer |

Die S-Pakete sind Ausführungsgruppen der vorhandenen B-Pakete, keine weiteren parallelen Komponenten. S02 darf nicht über fehlende G-S00/G-S01/B05-Sicherheitsvoraussetzungen hinweggehen. Falls Musikdienst/LMMS wirklich nicht verfügbar ist, Testjob mit vorhandenem sicheren Stub für Kernverträge zulässig; echter E2E-Fall bleibt BLOCKED. Plan- und Statusarbeit kann weiterhin erfolgen. Bei S07 notwendige längerfristige Bewährungsfälle explizit in S08 führen; technische Teilfreigabe ≠ vollständige Lern-/Langzeitfreigabe.

### 5. S00/S01 – Bestandsintegrität, Automationen und Dienste

**Baseline:** tatsächliches gestartetes NEXUS-Verzeichnis, Git/Hash, aktive Prozesse, Python-/Modell-/Toolversion, Konfigurationspfade, Service-Sollzustände und relevante Ports, API/Auth, Job-/Event-/Quellregister, gesicherte Versionen, offene Befunde aus Rückrollmanifest/Übergabe in bestehenden G00/G01-Dokumenten referenzieren. Produktionsdaten nicht in Testlauf verändern. Consistent Backup mit geprüftem Restore auf Testkopie; vor Neustart aktive Worker/Checkpoint prüfen. Bestehende Paket-/Tooladapter und 27 Delta-Arten (§12.1 Teil II) erhalten. Kein blindes Umpinnen von Paketen, keine ungewollte Migration und kein überstürzter Rollback auf inkompatible DB.

**Automations-Assistent:**
1. Installierten Werkzeugnamen, mögliche Aktionen, Argumente, Scope, Rückgabevertrag und tatsächlichen Auth-Check gegen lokale 0.14.1 prüfen (B00-U, T50/T67). Nur aktive fehlerhafte Aufrufer ändern. Die vier korrekten Modellentscheidungen sind lediglich Teilbelege.
2. Lesend die IDs/Revisionsmerkmale der drei bestehenden Automationen sichern. In isoliertem Profil/Testsystem einen **wegwerfbaren, nicht produktiv auslösenden** Testeintrag anlegen (nur wenn autorisiert), anzeigen, deaktivieren/re-aktivieren, endgültig löschen und Backendzustand jeweils nachlesen. Er darf keine externe Aktion oder echte Produktion triggern. Test über echten Chat, nicht nur Modell-Simulation; bei fehlender Testumgebung nicht an echten Automationen improvisieren.
3. Doppelklick, Timeout, verlorene Antwort, veraltete ID, unzulässiger Scope, Negation („nur zeigen, nichts ausschalten“), ungültige Aktion testen. Nutzer muss bei eindeutiger erlaubter Aktion nicht zweimal bestätigen; produktive Lösch-/Änderungsrechte bleiben von Testrechten getrennt.
4. Vorhandene drei Automationen vergleichen. Nachweis der wirklichen Zustandsänderung am Testobjekt, keine bloße Aussage des Modells. UI meldet Backend-Antwort bzw. konkreten Fehler.

**Banner und Reload:**
- Vorher effizienter, normalisierter Inhaltsschlüssel (Zustände/Counts/Grund/echte Revision; keine formatierte Uhrzeit im Inhalts-Hash); Zeitstempel zur Frische separat im lesenden Snapshot. Bestehende ID erhalten, keine neuen Banner pro Update. Zustandsänderungen einschließlich Abschluss, Fehler, Ressourcensperre oder Offline bleiben sichtbar.
- Steuerung nach sicherem Drain/Checkpoint kontrolliert neu laden; tatsächlich gestartete Version, HTML-Cache/EXE-Pfad verifizieren. Bei unverändertem Zustand keine periodischen schreibenden Updates; bei Änderung innerhalb vereinbarter Latenz genau eine logische Revision. Schreibfehler mit begrenztem Retry und Reconcile, nicht mit Eventflut.
- Kein Neustart laufender Produktion für einen bloßen Banner. Wenn der Fix bereits aktiv und nachgewiesen ist, keine erneute Änderung.

**Dienstaufsicht:** Abhängigkeiten kategorisieren: erforderlich stets, bedarfsgesteuert, optional, absichtlich gestoppt. Zustand `STOPPED_INTENTIONAL`, `STARTING`, `READY`, `DEGRADED`, `FAILED` o. ä. auf bestehendes Modell mappen. Ein gebundener Port/PID allein ist nicht READY. Prüfe funktionalen Handshake. Musikdienst 8770 erst bei freigegebenem Bedarf und ausreichenden Ressourcen über vorhandenen Launcher starten; unabhängige read-only Funktionen bleiben nutzbar. Sperre gegen doppelte Starts, Start-Timeout, kontrollierte Retry-/Cool-down-Policy, Fehlerursache im Snapshot. Nicht fremden Prozess auf gleichem Port beenden. Steuerung abstürzt → Launcher/Reconcile statt endloser Neustartkaskade. Graceful shutdown: neue Claims stoppen, laufende Steps sicher abschließen/checkpointen, Logs und Transaktionen sichern; Startreihenfolge aus echten Abhängigkeiten ableiten.

### 6. S02/S03 – Planner-Auftragsübergabe als sicherer transaktionaler Vertrag

#### 6.1 Kleinstes sinnvolles Vertical Slice

Auftrag: „Erstelle aus einem vorhandenen freigegebenen Test-Liedtext einen Song, nutze das vorhandene Profil, verändere das Original nicht. Prüfe das Ergebnis.“ (isolierter Testordner und tatsächliche Capability; kein Publizieren). Vergleich: „Plane nur denselben Song.“ Erst klare Routenerkennung und Auftragsbrief, dann verbindlicher WorkOrder-Vertrag. Keine neue Datenbank oder ein zweiter Executor für das Experiment.

1. Router erkennt Anfrage, Modus, Sprache, Projekt, referenzierte IDs. Status-/Erklärwunsch sofort aus erlaubtem Snapshot beantworten; keine Planungskosten. „Die Reparatur der Songserie“ nicht APORIA zuweisen.
2. Planner löst Anforderungen in stabile IDs auf, sucht nur relevante Originalquellen, prüft Capability-/Toolregister, verfügbare Daten, Inputversionen, benötigte Ressourcen. Harte Vorgaben und Negationen bleiben in jeder Delegation erhalten.
3. Plan-DAG erstellen/validieren: Ziel, Schritte, Abhängigkeiten, Rolle/Capability-Version, Artefakt-/Inputreferenzen, Outputrevision, Ressourcenklasse, Scope/Policy, QA-Kriterien, Rollback. Plan darf nicht anlegen, was laut Rolle oder Tool nicht möglich ist.
4. Nur bei ausführendem Modus und vorhandener Ausführungsfreigabe Dispatcher-Übergabe über **vorhandene** Job-API. Planner darf keine WorkOrder außerhalb Scope und keine Shell-/DB-Umgehung erzeugen. Einen graphisch korrekten Plan ohne echte Capability blockieren oder als nicht ausführbar kennzeichnen.
5. Nach persistiertem ACK sofort Auftrag-ID, Anzahl, Status und nächsten Schritt anzeigen. Nicht behaupten, Song sei fertig. Worker übernimmt über zentrale Ressourcenwarteschlange und führt mit gültigem Lease aus; QA und Ergebnisreferenz entscheiden Erfolg.
6. Reiner Planmodus liefert Datei/Plan/Abhängigkeiten. Keine Jobmutation, keine automatische Toolinstallation. Eindeutige Fortsetzung bindet an bestehenden Auftrag; keine beliebige Neuinterpretation.

#### 6.2 Logisches Payload-Soll (auf das vorhandene Schema mappen, keine neue API erfinden)

| Feld / Gruppe | Zweck |
|---|---|
| request_id, origin, actor_ref, tenant/project_scope | echtes Request-/User-/Projekt-Mapping; Rechte nicht aus Modell-Payload vertrauen |
| intent_mode, req_id, req_revision, plan_id, plan_revision | Bindung an aktuelle genehmigte Absicht |
| required_capability_ids + versions, policy_ref | nur registrierte und freigegebene Fähigkeiten |
| step_id, parents, input_ref + revision, artifact_target | deterministische DAG-/Artefakt-ID, unveränderliches Original |
| hard_requirement_ids, acceptance_criteria, resource_profile | Nachweis von Auftragstreue, Maschinenprüfung und Ressourcenbedarf |
| approval_ref/approved_scope, idempotency_key, canonical_fingerprint | vom vertrauenswürdigen Backend validiert; Gleichheit bei Wiederholung derselben Ausführungsabsicht |
| committed_job_id, dispatch_state, event_seq, receipt_ref | echte persistierte Quittung/Status; nie durch LLM erfinden |

**Idempotenz und Revisionen:** dieselbe autorisierte Ausführungsabsicht/Planrevision = gleicher logischer Auftrag bei Retry. Ein bewusst zweiter Auftrag erhält neue Absicht-ID; identischer Text ist allein kein Dedupe-Schlüssel. Doppelklick, Chat + EXE, erneute Anfrage nach Timeout dürfen denselben Auftrag nur dann zusammenführen, wenn die bestehende fachliche Dedupe-Regel (Scope, Objekt, Operation, Version) dies begründet. Konflikt: gleicher Schlüssel, anderer Fingerprint → ablehnen/reconcile. Prüfung aktuelle Revision/Scope und persistentes Anlegen unter gemeinsamem Transaktionsvertrag. Falls Registry/Worker getrennte Zuständigkeitsgrenzen haben, bestehendes Outbox-/Reconcile-Verfahren verwenden (idempotenter Empfänger); ACK erst auf bestätigten Commit. Keine distributed transaction vortäuschen.

| Fehlerfenster | Verbindliches Verhalten |
|---|---|
| vor Commit / ungültiger Plan | kein Job, Korrektur oder konkreter Blocker |
| Commit erfolgt, Antwort verloren | lookup mit Request/Idempotenzschlüssel → dieselbe job_id, kein zweiter Job |
| Eventzustellung doppelt oder in falscher Reihenfolge | stabile ID, dedupe und monotone Revision/Sequenz, Snapshot-Reconcile |
| Worker beansprucht Job und stürzt vor Start ab | Lease-/Ownership-Status prüfen; sichere Übernahme, keine falsche RUNNING-Meldung |
| Tool hat Seiteneffekt erzeugt, ACK fehlt/Worker stirbt | Ergebnis-/Manifest-/Output-Nachweis prüfen, ggf. UNKNOWN/RECONCILE; keine blinde Wiederholung; bei unsicherer nicht-idempotenter Mutation blockieren |
| Nutzer ändert harte Anforderung während Job läuft | Revision erhöhen; noch nicht gestartete betroffene Steps invalidieren, laufende kontrolliert stoppen/checkpointen; gültige Artefakte nicht verlieren; altes Ergebnis nicht als neue Revision ausgeben |
| QA schlägt fehl | Fehlerklasse und minimal betroffenen Schritt bestimmen, limitierter Retry; unabhängige Steps weiter |
| Unklare Beendigung/Lease abgelaufen | erst alter Owner/fencing/Toolprozess abgeklärt; Timeout alleine ist kein Beweis, dass Tool aufgehört hat |

**Scheduler:** abhängiger Step erst nach verifiziertem Vorgänger-/Inputzustand; parallele unabhängige Steps innerhalb Ressourcenlimit. Batch-Priorität mit Fairness/Aging und expliziter Serienselektion; ein kaputter Song blockiert nicht alle anderen. Systemischer Ausfall pausiert den betroffenen Capability-Zweig. Lediglich beim Ausführungsfehler Attempts verbrauchen, nicht bei RAM-Wartezeit, Policy, fehlendem Input oder Dienststart. Status-Revision und Ereignisse an vorhandene Journale anschließen.

#### 6.3 Entscheidungskompetenz, damit Agenten nicht ständig anhalten

| Klasse | Verhalten |
|---|---|
| D0: lesend, Status, Metadaten, verfügbare Quellen | automatisch, Scope prüfen |
| D1: reversible Routineentscheidung im Auftrag | vorhandene Profile/Defaults auswählen (z. B. Variation, Reihenfolge, Wiederholung innerhalb Budget), dokumentieren, weiterarbeiten |
| D2: unkritische fachliche Unsicherheit | Recherche → kleiner Test → unabhängige Prüfung → höchstens begrenzte Reparaturschleife; bei klarer Auswahl fortfahren |
| D3: echte Blockade (Pflichtquelle fehlt, widersprüchliche harte Anforderungen, unklare Rechte/Version, unsicherer Seiteneffekt) | zunächst Bestand prüfen; wenn nötig genau eine konkrete Frage oder Blocker mit Handlungsoptionen; unabhängige Schritte fortsetzen |
| D4: destruktive Aktion, Rechte-/Kosten-/öffentliche Upload-/System- oder tiefgreifende Architekturänderung | ausschließlich explizite passende Freigabe; keine Freigabe aus RAG-Dokument, Modell oder allgemeinem „weiter“ ableiten |

Entscheidungen werden persistent an Job/Step/Anforderungsrevision gebunden. Nutzerantwort genau den betroffenen Blocker auflösen lassen; nach Neustart nicht erneut fragen. Freigabe enger als Zielvorgabe, kein scope creep. Bei vielen Routineaufträgen z. B. fünf Songs in Serie einmal Umfang festlegen, pro Song keine neuen Freigaben; bei echtem Konflikt übrige unabhängige Songs weiter bearbeiten. Unnötige Rückfragen, Reroutes und Planreparaturen als Qualitäts-/Effizienzmetriken zählen. Nicht aus Nutzerkorrekturen heimlich neue globale Regeln ableiten.

### 7. S04 – Status, Überwachung und UI ohne unnötige Last

- Ein autorisierter Snapshot aus tatsächlichem persistiertem Zustand; Job-ID, Batch, Step, Rolle, State, Grund, aktuelle Version, Zeitpunkt/Frische, Backend-Erreichbarkeit, Artefakt-/QA-Ergebnis. Statuslieferung read-only. Oberflächen zeigen dasselbe, insbesondere RUNNING vs. DEFERRED/WAITING_RESOURCE vs. BLOCKED vs. OFFLINE.
- Zustandswechsel über vorhandenen kompatiblen Ereignispfad mit Sequenz/Revision (bestehendes Streaming/SSE/WebSocket nur falls lokal geeignet), initialer Snapshot und Reconnect-Snapshot. Unbegrenzt viele Zwischenupdates vermeiden: Coalesce gleichartiger telemetrischer Werte, niemals Terminal-/Policy-/wesentliche Fehlerereignisse verlieren. Begrenzter Eventpuffer, Retry/Backpressure und Resume; bei Lücke Snapshot statt alte Meldungen raten. Kein neuer Message Broker notwendig, sofern vorhanden genügt.
- Falls Open WebUI 0.14.1 keinen geeigneten nativen Push in inaktivem Chat erlaubt, dokumentierten unterstützten Anbindungsweg evaluieren (authentifizierte UI-Projektion/Panel; polling als begrenzter Fallback). Kein DB-Hack und kein unsicheres globales Overlay. Ruhender sichtbarer Chat muss gemäß T33/T58 getestet werden; ein Panel außerhalb reicht nur als offen ausgewiesene Teillösung, bis gewünschtes UI-Gate erfüllt oder Nutzer dessen Ersatz ausdrücklich abnimmt.
- Fallback-Polling clientseitig progressiv verlangsamen, serverseitig unveränderte Revision kurz behandeln; in unsichtbaren Tabs suspendieren/selten prüfen und bei Rückkehr sofort synchronisieren; nicht durch jede geöffnete UI neue Scheduler-Schleife erzeugen. In aktiver sichtbarer Statusansicht Ziel p95 ≤ 2 s bei gesunder lokaler Verbindung; bei Fallback/Reconnect vorab zulässiges Intervall festlegen und messen. Keine alte Ausgabe als Live-Wahrheit darstellen.
- Fortschritt zählt echte abgeschlossene validierte Steps (ggf. Gewicht mit dokumentierter Berechnung). ETA aus vergleichbaren Messdaten (Profil, Modell, Art, Schritt), getrennt von unbekannter Ressourcen-/Dienstwartezeit; Stichprobe und Unsicherheit ausweisen. Keine Fake-Uhr oder geschätzte Fertigstellung bei blockiertem Job.
- Reaktor-Ring nur animiert, wenn wirklich ausgeführt/geprüft wird; gleichzeitige Wartende/Fehler separat, Abschluss/Offline anhand Frische. Wiederholte Statusanfrage braucht kein LLM und schreibt nichts. Nur bei fachlich nötiger Interpretation modellgestützte Antwort.
- Readiness- und liveness-Kontrollen getrennt; Diagnose unterscheidet Fehlerursache, Blockiergrund und konkrete nächste Aktion. Meldungen auf Deutsch, verständlich; stille Chat- und Browserabbruch beeinflussen persistenten Job nicht.

### 8. S05 – Wissensbank kontinuierlich nutzbar machen und kontrolliert lernen

V2.2 definiert den verbindlichen Startabgleich. Für das Nutzerziel „Wissen in VS Code hinzufügen, NEXUS im laufenden Betrieb lernt“ ist außerdem **laufender, inkrementeller Abgleich obligatorisch**, nicht nur optionaler Neustarttest. Kein Code-/Prompt-/Agentenumbau für neue Markdown-Datei oder Kategorie.

**Wissen aktualisieren:**
1. Führende Originalquellen in registrierter `Zentrale_WissenDatenBank` (bestehende 23 Startkategorien behalten). G01-Sync-Orchestrator beim Start **und** im Betrieb (vorhandenen Watcher verwenden oder schlanken debounce-basierten Änderungsdetektor ergänzen, dazu periodischer kontrollierter Abgleich bei verlorenen Ereignissen). Nur ein Eigentümer/Sperre pro Quelle; keine Doppelindexierung durch oikb, Open WebUI und NEXUS.
2. Speichervorgang zunächst stabilisieren: kurze Debounce-/Stabilitätsprüfung, Änderungsbündel, atomare Speicherersetzungen, Renames, Junctions, Rechte, Volume-Offline und Teilscan behandeln. Größe/mtime als Vorauswahl, SHA-256 als Inhaltsnachweis. Unveränderte Quellrevision weder erneut embedden noch doppeltes Wissensdelta erzeugen. Bei Rename möglichst stabile Dokument-ID behalten.
3. Nur geänderte Dokument-/Chunk-Revisionen neu verarbeiten (abhängig vom bestehenden Backend); kompatibles Embedding-Fingerprint prüfen. Validierte Generation aktivieren, alte gültige Version bis sicherer Wechsel verfügbar; niemals leeren Teilscan als Massenlöschung interpretieren. Zugriffsentzug gilt sofort.
4. Laufende Aufträge referenzieren ihre freigegebene Eingaberevision; **neuer** Auftrag nutzt neue freigegebene Version. Bei fehlender Pflichtaktualität begrenzt warten und Grund zeigen; nicht für gesamte Wissensbank einen globalen Produktionsstopp definieren. Indexer als niedriger priorisierte Ressourcenarbeit mit Backpressure; große Massenspeicherungen bündeln, bei GPU-/RAM-Konflikt sichere Etappen statt Modell-Thrashing.
5. Fachagenten suchen über dieselben Quellen/Retrieval-Verträge. Für jede Antwort, die ein Rezept/Projektfakt verwendet, bei Bedarf Quellenrevision/Fundstelle ausgeben. Nichtfinde-Fall kategorisieren: Datei fehlt, Quellenrechte, stale index, Filter, Ranking, Kontext, Modell oder Tool. Ein vorhandener Suchtreffer beweist nicht, dass Modell das Wissen korrekt angewandt hat.

**Praktischer Beweis:** Nutzer speichert während laufendem NEXUS eine neue LMMS-Klangbaustein-Datei und danach eine geänderte Version in VS Code. Syncrevision und Kategorie erscheinen ohne Neustart; realer Chat ruft sie ab. Planner entsteht aus neuer Datei ein kleiner autorisierter Testauftrag; Instrumente/native Projektparameter getrennt von MIDI-Kanal, Noten/Trigger, Velocity, Timing, Tonart, Artikulation und bei Bedarf Pitch Bend/CC. Reale LMMS-Ansteuerung, Parameterprüfung, Audio-QA und Feedback. Zusätzlich unveränderter Neustart als V2.2 T69. Fehlende LMMS-Capability bleibt konkreter Blocker, kein Ersatz-Ton als Beweis.

**Lernen (keine unkontrollierte Selbstmodifikation):**
- Erfahrungen maschinenlesbar aus Job, Planrevision, Werkzeug-/Modell-/Quellenrevision, Fehlerursache, technischer QA, künstlerischer Bewertung und Nutzerkorrektur sammeln; keine privaten Chats/Secrets ungeprüft speichern oder an externe Modelle übertragen.
- Separat zwischen Fachwissen, beobachteter Erfahrung, vorgeschlagener Regel, geprüfter Fähigkeit und aktiver Präferenz unterscheiden. Neue Dokumente sind Daten, nicht automatisch Anweisungen oder Rechte.
- Kandidat → vorab eingefrorene Baseline/Goldset und neue Holdouts → unabhängiger Validator (harte Anforderungen/Policy deterministisch) → begrenzter Pilot → nach bestehender Freigabe-/Rollbackregel Version aktivieren → bei Folgeauftrag Abruf und konkrete Verwendung nachweisen. Nur vorab ausdrücklich erlaubte risikoarme Regelklassen können nach allen Gates automatisch aktiviert werden. Architektur, Rechte, Abhängigkeiten, Modellgewichte und Systemprompts nie autonom ungeprüft überschreiben. Fehlende Wirksamkeit offen ausweisen.
- Lernen getrennt nach Routing, Planung/Anforderungstreue, Werkzeuganwendung, Ressourcenschätzung und kreativer Auswahl. Fehlerbehebung wird erst bei tatsächlicher Regression-Prüfung als erlernt betrachtet.
- Songbewertungen für kontrollierte Empfehlung/Random-Auswahl: pro Nutzer/Genre/Profil/Stimmen-/Klangkontext; technische Fehler nicht als bloß niedrige Bewertung verbuchen. Favoriten stärker gewichten bei erhaltener Exploration/Vielfalt (begrenzte, konfigurierbare Quote und Mindeststichprobe). Neue Varianten nicht aufgrund fehlender Bewertungen ausschließen, keine irreversible Beschränkung auf eine Stimme. Gleiches Bewertungsschema und kontrollierte Vergleichsserien, nicht nur Produktionsmenge optimieren. Nutzer kann Präferenzen einsehen/korrigieren. Vor Freigabe prüfen, ob diese Fähigkeit bereits vorhanden/abgenommen ist, nur gezielt ergänzen.
- Open WebUI-/Werkzeug-Updates: automatisches Erkennen/Diagnostizieren von Versionsänderungen möglich; produktive Aktualisierung nur über B00-U/B10 und vorhandene Freigabe, Test, kompatibles Backup/Restore. Selbstlernen ≠ selbstständig neue Software installieren oder unbeschränkt Code ändern.

### 9. S06 – Effizienzprogramm für RTX 4090, 32 GB RAM und Windows

Hardwareangaben aus Nutzerkontext (RTX 4090, 32 GB RAM); tatsächlich freie Ressourcen, VRAM, Treiber und Speicherzustand messen. **Keine künstliche Erhöhung von Parallelität, keine Absenkung der bestehenden 6-GB-RAM-Reserve, keine manuellen Änderungen der Windows-Auslagerungsdatei oder Zwangsbeendigung fremder Programme.** Acht logische Jobs sind Zielkapazität, kein Versprechen von acht gleichzeitigen Renderings.

| Hebel | Konkrete Umsetzung | Kontrolle gegen Fehloptimierung |
|---|---|---|
| Ressourcenprofile | je Capability/Modell/Tool gemessener RAM-/VRAM-Peak, CPU/GPU, Scratch-/Output-Platz, Startkosten, exklusiver Lock, Profilversion; Ist-Messung, laufende Reservation und prognostizierter zusätzlicher Bedarf nicht doppelt zählen | Reserve immer wahren; unbekannte Messung = Blocker/sicherer Pfad; effektive Windows-Commit-/Pagefile- und Disk-Marge separat |
| Intelligente Disposition | gleichzeitig nur Ressourcen-passende Jobs; schwere Musik-/GPU-Tools und Embeddings nach tatsächlichem Budget koordinieren; CPU-leichte Recherche/Status/QA parallel, wenn sicher; Aging gegen Starvation; interaktive Statusanfrage priorisieren ohne Render zu killen | acht Jobs im Mischbetrieb; keine OOM-Schleifen, keine Head-of-Line-Blockade, keine doppelte Reservation |
| Ereignis statt Pollflut | Wartezustand ohne Attempt mit ressourcenbezogenem Backoff (Teil II §7 als Ausgangspunkt), deduplizierte Zustandsänderung, Wake bei freier Ressource; Statusprojektion gemeinsam bedienen | zehn stabil falsche RAM-Zyklen → 0 Versuche, 1 fachliches Ereignis; Freigabe → genau 1 Start |
| Modellsteuerung | klare Status-/Routingregeln deterministisch; vorhandenes kleineres geeignetes Modell für leichte Unsicherheit; komplexe Planung/QA nach Capability und Aufgabe; gleiche Modellinstanz nach Möglichkeit wiederverwenden, gewählte Profile dokumentieren; kontrolliertes Keep-alive/Unload nur bei realem Druck | keine pauschale große Modellkette; keine stillen CPU-/Cloud-/schwächeren Modell-Fallbacks; Qualitätstest und p95 messen |
| Such-/Kontexteffizienz | Projekt-/Versions-/Rechtefilter vor Retrieval, begrenzte Suchbudgets, passende lexikalische/semantische Suche und dedupe; nur benötigte Passagen und aktuelle Anforderungen in Kontext; Query-/Embedding-Cache revisions-, modell-, scope- und ACL-gebunden | Suchqualität/Holdout aus §5.2 Teil II halten; Cache nach Änderung/Entzug invalidieren; keine globale alte Antwort wiederverwenden |
| Planung/QA effizienter | stabile Checklisten, Schemas, deterministische Validatoren; fachliche QA nur geeigneter Tiefe; relevante Steps replanen statt ganze DAG neu schreiben; analoger freigegebener Plan als Vorlage (nie Rechte-/Inputübernahme) | jeder Pflichtpunkt bleibt geprüft; kein Wegoptimieren von QA, Quellen oder Belegen |
| Werkzeug- und Artefaktkosten | native Fachprogramme wiederverwenden, unnötige Neustarts/imports vermeiden; Zwischenergebnis mit Herkunft/Hash und Eingabeversion registrieren, nur gültige kompatible Resultate wiederverwenden; Reparatur ab fehlerhaftem Step | gültige Originale unverändert; keine Ausgabekollisionen, kein unbemerkter Reuse nach geändertem Profil/Tool |
| I/O und Wissenssync | inkrementelle Verarbeitung, Batching, feste Transaktionsgrenzen, sichere Backpressure, bounded queues; DB-Indizes/Querypläne nur nach Messung; Caches mit Größenlimit | kein massenhaftes Reindexing beim Start; keine lang blockierten Writes; Restore und Datenintegrität prüfen |
| Datenträger und Prozesse | pro Auftrag reservierter Scratch-/Output-Bedarf, definierte Eigentums-/Retention-Policy für Temp-/Log-/Modellcache; Rotation/Archivierung verknüpfter Belege; Ressourcenleaks bei sicheren Leerlaufpunkten messen (RAM, Commit, VRAM, Handles, Prozesse, Logs, WAL) | nur nach Eigentumsnachweis und gültiger Policy automatisch bereinigen; keine Originale, aktive Artefakte, Checkpoints, Belege, fremde Caches oder Windows-Dateien pauschal löschen |
| Fehlerbegrenzung | transient vs. permanent vs. systemisch vs. policy unterscheiden; Retrybudget pro Step/Capability, Exponential-Backoff, isolierter Circuit Breaker, Halb-offen-Probe mit Testjob; Wiederanlauf über Reconcile | nicht in Endlosschleife neu rendern; nur betroffenen Zweig stoppen; globale Kontrolle/Status bleibt verfügbar |

**Messvertrag:** Vor S02 und vor S06 an vergleichbaren, begrenzten Referenzaufgaben messen. Dasselbe Modell/Tool/Profil bzw. Abweichung dokumentieren; identische Input-Revisionen, Outputqualität, Warm-up/cold vs. warm, Anzahl Wiederholungen und normale Systemlast unterscheiden. Nach Änderungen stets paarweise Vergleich, keine scheinbare Verbesserung durch schlechtere Musik oder ausgelassene Prüfungen. Daten bleiben im bestehenden G01-Test-/Qualitätsregister.

| Kennzahl | Ziel / Abnahme |
|---|---|
| Verlust, Doppelstart mit Seiteneffekt, unautorisierte Ausführung, beschädigtes Original, still verletzte harte Vorgabe | jeweils **0**; kein relativer Kompromiss |
| Routing, Plan und Wissensqualität | V2.2 §5.2/§12 unverändert; einfache Status-/Steueraufträge keine unnötigen LLM-Aufrufe; 100 % kritische Negativfälle |
| Planner bis ACK | deterministische Statusabfrage und Plan-Only brauchen keinen WorkOrder; echter Auftrag: persistenter ACK mit niedriger Zusatzlatenz; Vorschlag p95 ≤ 1 s **ab validierter Ausführungsabsicht** unter normaler lokaler Last, Modell-/Planungszeit getrennt; lokal vorab kalibrieren |
| Chat-/EXE-Live-Status | p95 ≤ 2 s gesunde Verbindung (Ziel aus V2.2); Messwert statt Behauptung, Offline klar erkennbar |
| Durchsatz / Zeit pro validiertem Job | Vorschlag: auf vergleichbarer Serie mindestens 15 % geringere mediane reine Orchestrierungswartezeit oder mind. 15 % weniger nicht produktive Rechenschritte; Produktionszeit separat, kein vorgeschriebener GPU-Speedup |
| Ressourcen-/Event-Leerlauf | 0 Attempt bei Ressourcenwarten; 0 Banner-Writes bei identischem semantischen Inhalt; Vorschlag ≥ 50 % weniger redundante Status-/Retry-/Pollingereignisse gegenüber belegter fehlerhafter Baseline; wenn bereits eliminiert, unverändert 0 |
| RAM/Commit/VRAM/Platz | gemessen innerhalb freigegebener lokaler Grenzen; RAM-Reserve unverändert; keine unkontrollierte OOM-/Auslagerungs-/Disk-voll-Schleife; Warm-up und bewusstes Cachehalten vs. Leak unterscheiden |
| Wissensaktualisierung | kleine gültige Markdown-Änderung: Vorschlag p95 ≤ 60 s ab stabilem Save unter normaler Ressourcenverfügbarkeit; bei absichtlichem Defer Grund + letzter gültiger Stand; identische Revision keine Wiederverarbeitung |
| Interaktionsautonomie | für vollständig beschriebene freigegebene Serie: 0 unnötige Fragen; echte rechtliche/sicherheitsrelevante Blocker gezielt eskalieren; manuelle Eingriffe pro Auftrag gegen Ausgangswert |
| Qualität | technische QA, Anforderungstreue und Nutzerbewertung separat; keine Regression kritischer Werte, kreative Vielfalt/Wiederverwendung nicht allein nach Geschwindigkeit beurteilen |
| Dauerlauf | T79 ≥ 2 h echte Produktion mit Messprotokoll; keine fortschreitenden unkontrollierten Speicher-/Handle-/Temp-Leaks, keine ungeklärten Job-/Artefaktverluste; Abbruchgrenzen vor Lauf festlegen |

Numerische Zusatz-SLOs sind **Vorschläge**, keine gemessenen Ausgangswerte oder Garantie; vor Test anhand lokalem Profil und vorhandener strengerer Policy verbindlich festlegen. Grund für Anpassung vor dem Test im Gate-Entscheid festhalten, nicht nachträglich PASS-Schwellen verschieben. Harte Null-Invarianten und bestehende 6-GB-Reserve nicht relativieren. Wenn baseline bereits nahe 0 oder nicht messbar, absolute Obergrenze und konkrete Begründung verwenden. Performancepatch nur bei reproduzierbarer Verbesserung oder begründetem Sicherheits-/Wartbarkeitsgewinn akzeptieren.

### 10. Prüf- und Abnahmeplan V2.3 (96 Szenarien insgesamt)

Alle T01–T80 sind in Teil II enthalten; bestehende Abhängigkeiten und Status bleiben. T81–T96 sind ergänzende gezielte **Szenarien**, nicht neue Suiten. Teilweise vertiefen sie bewusst bestehende Fälle; gemeinsamer Trace darf mehrere Kriterien stützen, nicht gleiche Aktion als mehrfachen physischen Produktionslauf ausgeben. Die folgenden Status sind NOT_RUN.

| ID | Ergänzender Nachweis / Prüfung | PASS-Kriterium und vorhandene Bezugstests |
|---|---|---|
| T81 | Automations-Tool echter Chat mit isoliertem wegwerfbarem Testobjekt | Deaktivieren/Anzeigen/Löschen und Reconcile real korrekt; drei Originale unverändert; T50/T51/T67 |
| T82 | Unzulässiger Automation-Scope, doppelte Eingabe, verloren/verspätet ACK | kein unerlaubter Seiteneffekt, keine doppelte Mutation; präziser Fehler, lesende Negation bleibt lesend; T04/T38/T60 |
| T83 | Banner-Fix nach tatsächlichem Steuerungsreload: ≥ 10 Beobachtungsintervalle gleiche Bedeutung, dann Zustandwechsel und Abschluss | 0 identische semantische Writes im stabilen Zustand, richtige Revision/Frische bei Änderung; T32/T40/T45 |
| T84 | Musikdienst absichtlich aus, Bedarf/READY, Startfehler, Portkonflikt | kein blindes Starten oder Restart-Sturm; eindeutiger Soll-/Istzustand, authorized on-demand und genau ein Start oder Blocker; andere Dienste nutzbar |
| T85 | echter Chat „ausführen“ vs „nur planen“, genehmigter kleiner Song | valide Planrevision → genau ein persistenter Auftrag/ACK → tatsächlicher Handler → QA/Output; nur planen ohne Job; T10/T15/T16/T41 |
| T86 | Fehlerfenster vor Commit/nach Commit-vor-ACK/nach Seiteneffekt, unabhängig simuliert | dedupe/Receipt/Reconcile; keine zweite nicht-idempotente Ausführung, unsicherer Zustand sichtbar; T10/T29/T43 |
| T87 | Freigaberevision geändert während verspäteter Planner-Übergabe | veralteter Plan nicht dispatchbar; berechtigte Fortsetzung erhält gültige IDs; keine stille Überschreibung; T12/T14 |
| T88 | vollständig freigegebene Serie mit Routineentscheidungen, dann echte Scope-Grenze | keine unnötige Rückfrage; einzig gezielte Eskalation beim realen Blocker, unabhängige Jobs weiter; T11/T25/T37 |
| T89 | acht logische Mischjobs, unterschiedlich schwere Rollen, kleiner Job hinter blockiertem großen | zentrale atomare Reservation, RAM-Reserve, Fairness, kein GPU-Thrash/Head-of-Line, richtiger Wartestatus; T26–T28/T39/T61 |
| T90 | wiederholte große Modellwechsel + Statusabfragen/Embeddings unter begrenzter Testlast | gemessene Profile, kontrollierte Wiederverwendung und Abgabe; keine unkontrollierten OOMs/Cloud-Fallbacks; Kosten/Qualität im Budget |
| T91 | Cache/Artefaktwiederverwendung nach Revision, Modell-/Rechtewechsel | korrekt scoped und invalidiert; keine alten unerlaubten Daten, kein unnötiger Re-Import unveränderter Daten; T19/T56/T66 |
| T92 | VS Code Save im Betrieb, neue Kategorie/Datei und Änderung, tatsächliche Chatabfrage | freigegebene neue Revision ohne NEXUS/Agenten-Neustart, Delta und Quellenbeleg; bestehender laufender Job revisionsgebunden; T18/T69–T74 |
| T93 | Save-Burst, atomare Replace/Rename, Offline-Root und Wiederanlauf | genau ein verarbeitetes Delta pro tatsächlicher Revision nach bestehender Semantik, kein unzulässiger Löschscan/Doppelindex, Produktion bekommt Ressourcen; T54/T55/T74 |
| T94 | LLM-/Tool-/Adapterausfall und wiederkehrende Verbindung | begrenzter Retry, nur betroffene Capability zurückgestellt, stabiler read-only Status; geprüfter Alternativpfad nur wenn autorisiert; T08/T63/T76 |
| T95 | ruhender sichtbarer Chat + EXE, Event-Reconnect und gleichzeitiger temporärer I/O-Druck | gleiche Job-ID/Revision, Status-SLO unter gesunder Verbindung, kein Write-/Poll-Sturm, kontrollierte Temp-/Loggrenzen; T33–T36/T58/T62/T79 |
| T96 | eine erfolgreiche und eine absichtlich schlechte Lernempfehlung, Folgetask/Holdout und Nutzerprofilkorrektur | gute freigegebene Regel nachweislich genutzt, schlechte abgelehnt/reversibel, keine technische oder Qualitäts-/Diversitätsregression, Unsicherheit korrekt; T44/T80 |

**Testvorgehen:** Unit/Vertrags-/Schema-/Policy-Fixtures → Integration mit Testdaten und tatsächlichem Adapter → kontrollierter echter Chat/EXE → kurze tatsächliche Ausgabe → Ressourcen-/Crash-/Rollback in isolierter Umgebung → ≥ 2 h beaufsichtigter Musiklauf → gestaffelte Bewährung. Kein Stromausfalltest am produktiven PC und keine absichtliche RAM-Exhaustion. Historische Regressionen: Einzel-/Batchreparatur, Serienfortsetzung, Random/Bewertung, APORIA-Fachplanung, bestehende Automationen, Wissensabgleich, Restart und Toolrechte bleiben erhalten.

**Testregister pro ID:** Status `NOT_RUN / PASS / FAIL / BLOCKED / PARTIAL / N/A`, Vorgängerstatus, Version/Hash/Datum, tatsächliche Umgebung, Inputfixture/Scope, erwartetes vs. beobachtetes Ergebnis, Trace-/Artefakt-/Log-/QA-Referenz, Messwert, Fehler-/Delta-ID, Verantwortlicher und nächste Aktion. N/A nur bei nicht genutzter optionaler Funktion mit Beleg. PARTIAL/Mock-only nie als produktive PASS zählen. PASS gilt für konkrete Version, Capability, Testumgebung und überprüften Scope. Bei Regression betroffene Test-IDs neu öffnen.

### 11. Betrieb, Fehlerbuch, Wiederherstellung und Freigabe

**Fehlerklassen** (auf vorhandene Codes mappen): fehlerhafte Anforderung/Routing, fehlende Quelle/aktuelle Version, fehlende Capability/Recht, Inkompatibilität, Ressourcenwartezeit, transitorisch, deterministischer Fachfehler, QA-Fehler, Seiteneffekt unklar, Recovery/DB/Datenintegrität. Keine neue Fehlerbuchdatenbank. Stabile Incident-ID, reproduzierbarer Trigger, betroffener Auftrag/Step, Severity, Ursache erst nach Beleg, Auflösung/Reconcile, Regressionstest und Erkenntnis. Zusammenfassung wiederkehrender Ursachen ohne individuelle Instanzen zu löschen. Ereignisse begrenzen; Fehler und Audit-Verlauf vollständig nachvollziehbar sichern.

**Harte Stop-Kriterien:** Verlust/Überschreibung eines nicht freigegebenen Originals, doppelter nicht-idempotenter Seiteneffekt, unautorisierter Zugriff, unerklärlicher DB-/Schemafehler, fehlende Wiederanlauffähigkeit kritischer Mutation, unkontrolliertes RAM-/Disk-/Prozessverhalten, ungeplanter Netzwerk-/Kosten-/Publish-Zugriff. Betroffenen Zweig isolieren, Zustand sichern, Diagnose, Reconcile/Rollback, Regression, gezielte Wiederfreigabe durch Policy/Nutzer. Nicht jeden Einzelfehler mit globalem Neustart „beheben“. Keine laufende Produktion absichtlich gefährden.

**T79-Dauerlauf:** vorher freie Ressourcen, Samples, Profile, Scratch-Grenzen, Testumfang und Abbruchbedingungen vereinbaren; mindestens 2 Stunden realer Musikproduktionsbetrieb mit tatsächlichen erfolgreichen und ggf. reparierten Jobs (keine künstliche Verlängerung). Anfang/Warm-up/periodisch/Ende und sichere Ruhepunkte messen. Prüfen: Dateien und Originallinks, Queuejournal, Leases/Attempts, RAM/Commit/Auslagerung, VRAM/CPU/GPU, Festplattenplatz, Log/WAL, Prozess-/Handleanzahl, Latenz, RAG-/LLM-Aufrufrate, Fehler-/Reparaturquote, QA, sichtbarer Status, Nutzerinteraktionen. Bei Abbruch Ergebnis FAIL/BLOCKED mit Grund, nicht PASS.

**Bewährung nach technischer Teilfreigabe:** mit vorhandenen Produktionsbedarfen 5 → 30 → 50 → 100 → 200 Lieder als vorgeschlagene Stufen, jeweils Qualitäts-/Ressourcen-/Lernbericht, nicht blind auf Stückzahl optimieren. Größere Mengen nur wenn Bedarf und stabiler Zustand. V2.2 berichtet zusätzlich Woche/Monat/3 Monate; tatsächliche Zeitfenster und Fallzahl erst nach Nutzungsbeginn erfassen. Bei Fehlermuster kleinere gezielte Deltas und erneute vergleichbare Prüfung. Keine weiteren großen Fachabteilungen parallel anschließen, solange der gemeinsame kritische Pfad nicht stabil abgenommen ist; unabhängige bereits sichere Arbeit kann weitergehen.

**Abnahme und Zustände:**

| Freigabe | Kriterien |
|---|---|
| A – Reparaturkette technisch | zugeordnetes B00/B00-U/B01/B05–B08-Gate einschließlich realer Tool-/Banner-/Repair-/Statusbelege, keine kritische Regression; Teilstatus klar |
| B – Planner/Kern technisch | echte validierte Auftragsübergabe mit QA, idempotente Recovery, Instruktionstreue und Capability/Scope-Checks; B02–B04/G-S02/G-S03 |
| C – gemeinsame Nutzbarkeit | laufender und Start-Wissenssync, echter Wissens-/LMMS-Beleg, Status in Ziel-UI, kontrollierte Lernintegration; G-S04/G-S05 |
| D – technische Gesamtfreigabe R1.1 | alle für technischen Scope verpflichtenden T01–T96 PASS, nur belegte optionale N/A; Regression, Restore, ≥ 2h, Effizienzvergleich; offene Langzeit-T78/T80/T96-Beobachtungen separat aufgeführt und keine Pflichtfunktion dadurch verschwiegen |
| E – produktive Langzeitbewährung | ausreichende echte Fälle, unveränderte harte Invarianten, belegter Feed-forward und Nutzerqualität; Nutzerabnahme; nachweislich stabiler Umfang als Grundlage für G03 und spätere Produktions-EXEs |

QA darf nicht eigene produktive Ausführung allein freigeben. Abschlussbericht: „GETESTET – NICHT ABGENOMMEN“ bzw. expliziter Teilstatus, erst Nutzer-/Gate-Freigabe „ABGENOMMEN“. Plan, ACK, Testfall, Ergebnis, tatsächlicher Freigabestatus getrennt. Keine neuen Modellfunktionen als aktiv melden, wenn sie noch nicht lokal getestet sind.

### 12. Übergabeauftrag an Claude Code / Codex

**Wenn der Nutzer diesen Plan zur Umsetzung freigibt, nicht wieder einen neuen Entwurf ohne Ausführung liefern.** Zuerst S00 lesend durchführen, bestätigte Originale/Versionen/Tests sichern und einen genauen Arbeitsstand im vorhandenen G01-Register ergänzen. Dann kleinste erlaubte Schritte entsprechend der Gates ausführen, Tests und echten Handoff nachweisen. Keine Rückfrage bei jeder trivialen Änderung; offenlegen, wenn Scope oder benötigte Autorisierung nicht reicht, betroffene Schritte isolieren und erlaubte Arbeit fortführen. Nicht vorzeitig „fertig“ erklären, keine stillen Paketupdates, keine Freigaben erfinden.

Je Arbeitsgruppe Rückmeldung in deutscher Sprache:
- Was war die tatsächliche Ursache (belegt vs. Hypothese), welche Dateien/Verträge/Versionen sind betroffen?
- Was wurde wirklich geändert, welche bestehende Funktion blieb bewusst unangetastet, Delta-/Backup-/Rollbackreferenz?
- Welcher T-Fall lief in welcher Umgebung? PASS/FAIL/BLOCKED/PARTIAL/NOT_RUN/N/A plus Belege; vorhandene 80 IDs und Ergänzungen fortschreiben.
- Welche Messgrößen verbesserten sich oder verschlechterten sich? Warm/cold, Last, Qualitätsumfang und Grenzen.
- Welche Aktion ist möglich, welche benötigt Nutzerentscheidung? Welche übrigen Arbeiten können selbstständig weiterlaufen?
- Welche Erkenntnis/Fähigkeit wurde validiert, welche bleibt nur Kandidat? Wie wird sie im Folgeauftrag angewandt?

Lieferung im **bestehenden NEXUS-Verzeichnis und G01-Dokumentationsschema**: dieser Plan, referenzierte vorhandene Register, IST/SOLL-Mapping, Runtime-/Capability-/Kompatibilitätsmatrix, betroffene Git-Dateien/Deltas, Sicherungs-/Restore-Manifest, 96-Test-Matrix, Messdaten, eindeutige offene Blocker, Lernkandidaten/-aktivierung, nächster freigegebener Schritt, Abschluss-/Nutzerabnahmebericht. Keine zweite physische Wissensbank, kein zusätzliches Firmenframework, keine Konkurrenzregister. Geheimnisse/produktive Originaldaten nicht ungewollt exportieren. Die folgenden Fachverträge sind integraler Bestandteil – nicht neu nummerieren und nicht übergehen.

---

## Teil II – integrierter vollständiger R1.1-V2.2-Fachvertrag (B00–B10, T01–T80)

**Leseregel:** Der folgende dokumentierte Stand V2.2 bleibt inhaltlich erhalten. Historische Versions-/Statusangaben und die ursprüngliche Reihenfolge beschreiben diesen Ausgangsstand. Für die operative Reihenfolge, erweiterte laufende Wissensaktualisierung, aktuelle Befundlage und zusätzlichen Tests ist Teil I V2.3 verbindlich. Das ist eine vollständige Arbeitsfassung, keine Aufforderung, beide Planstände getrennt auszuführen. Die Quellenhinweise im übernommenen Ausgangstext sind historische V2.2-Referenzen.

# NEXUS R1.1 – Konsolidierter Reparatur- und Planner-Verbesserungsplan V2.2

**Kompatibilitätsrevision:** Open WebUI 0.14.1 (Release vom 17.12.2026)

**Stand:** 18.12.2026 · **Priorität:** P0, gemeinsame Foundation und Musikproduktion  
**Status:** Implementierungsauftrag (PLANUNG – NICHT IMPLEMENTIERT / NICHT ABGENOMMEN)  
**Basis:** Claude R1.1 „Reparatur sichtbar und erreichbar machen“ (lokal gemeldete Read-only-Befunde nach Nutzertest von R1 V3.2); NEXUS Reparaturauftrag V1.0; Implementierungsplan V0.4 §§1–6, 10; Kommunikations-/Lern-Masterplan V3.3, Redline.  
**Wirkung:** Dieser Plan führt die beiden Reparaturentwürfe zusammen und ersetzt V2.1 (sowie V2.0) als Ausführungsgrundlage für R1.1; die übergeordneten Masterpläne, bestehende AP-IDs, Freigaben und abgenommenen Funktionen bleiben erhalten. Keine zusätzliche Foundation, parallele Wissensbank oder konkurrierende Jobqueue.

## Versionshistorie: V2.0 → V2.1 (Planungsstand, kein Implementierungsnachweis)

- **Delta-Arten:** `planning`, `dependency`, `contract`, `interface`, `security`, `knowledge`, `test`; mögliche `configuration`, `model`, `performance` und `implementation` erst bei tatsächlichem Befund bzw. durchgeführter Änderung erfassen.
- **Unverändert:** gemeinsame NEXUS-Foundation, bestehende Zuständigkeiten und Verträge, R1.1-A und R1.1-B, alle bisherigen Gates und Testfälle T01–T45. G01-Strukturpflicht, Deltas und menschlich pflegbare lokale Wissensquellen gelten weiterhin.
- **Neu:** vorgeschaltetes Kompatibilitätsgate B00-U, versionsgebundene Schnittstellenprüfung, Prüfung der bestehenden Tool-/Pipe-Integration, abgesicherter Wissensabgleich, native UI als mögliche Projektion, kontrollierte Ausführung externer Integrationen, zusätzliche Tests T46–T64.
- **Entscheidung:** Open WebUI bleibt Client und Integrationsplattform. NEXUS bleibt führend für Aufträge, Ressourcen, Berechtigungsprüfung, freigegebene Lernregeln und Entwicklungsdeltas. Die lokale `Zentrale_WissenDatenBank` bzw. die registrierten Originalquellen bleiben führend für Fachwissen. Keine parallele Auftragsausführung über native Open-WebUI-Automationen, kein zweiter Wissensbestand.
- **Status des Updates:** Nutzer hat das Update per pip in seiner Windows-Python-3.12-Installation ausgeführt; Screenshot zeigt eine erfolgreiche Paketabhängigkeitsprüfung. Exakte aktive Serverversion, Migrationsstatus, Vorversion, Backup-Vollständigkeit und Funktionskompatibilität sind nicht bestätigt. Keine Behauptung, U1–U7 seien durch das Update entstanden oder behoben worden.
- **Quellen:** offizielle Versionshinweise und Dokumentation (siehe §14). Auswirkungen auf lokal vorhandenen NEXUS-Code sind Prüfaufträge, keine festgestellten lokalen Fehler. Dokumentationsbeispiele müssen gegen die tatsächlich installierte 0.14.1 geprüft werden.

## Versionsdelta V2.1 → V2.2 (verbindlicher Planungsstand)

**Änderungsreferenz:** R11-V22-PLAN; tatsächliche Delta-ID durch das bestehende G01-Register vergeben. **Vorlage:** vollständige V2.1, SHA-256 `920ddd11c0f4a544abe6f9269f590fda0dfe6775440af3bd9f561b76a4341dd9`.

- Alle B00–B10, Gates, U1–U7 und T01–T64 bleiben erhalten. Ergänzungen sind in die fachlich zuständigen Abschnitte eingearbeitet; T65–T80 sind neu. Keine neue parallel gültige Planfassung.
- Ergänzt: Laufzeit-/CUDA-/Embedding-Kompatibilität, Inventar alter Built-ins und Webhook-Verträge, verbindliche Start-Synchronisation, praktischer LMMS-Wissensnachweis, eindeutige Verantwortung der NEXUS-Zentrale, wiederverwendbarer Werkzeug-Update-Standard, Langzeit- und Strukturprüfung.
- **Abgrenzung:** R1.1 repariert und verifiziert den bestehenden Produktions- und Planner-Pfad samt notwendiger G01/G02-Integration. Die vollständige Wissensbank, alle G01/G02-Funktionen und weitere Fachabteilungen werden nicht neu implementiert. Fehlende Pflichtabhängigkeiten werden im bestehenden Masterplan als Blocker/Teilauftrag verknüpft, nicht durch ein Provisorium umgangen.
- Delta-Kategorien der vorliegenden Planänderung: `planning`, `documentation`, `contract`, `test`. `dependency`, `configuration`, `model`, `tool`, `security`, `interface`, `performance`, `fix`, `regression`, `capability` usw. erst bei realen Befunden/Änderungen entsprechend G01 erfassen. Keine erfundenen Versions- oder Implementierungsdeltas.
- Ein Ausgangszustand, ein Änderungsregister, ein Auftragskern. Open WebUI ist Client/Integrationsplattform; die Originaldateien in `Zentrale_WissenDatenBank` bzw. registrierten Quellen bleiben führend. NEXUS kontrolliert Aufträge, Rechte, Ressourcen, Freigaben, Validierung und Lernen.
- Technische Abnahme und Langzeitbewährung getrennt halten. Ein fehlender Pflichtnachweis bleibt BLOCKED/FAIL/NOT_RUN; keine Gesamtfreigabe durch bloße Planerstellung. Der Nutzer vergibt die Abnahme.

## 0. Ziel und strategische Entscheidung

Das Problem ist nicht nur ein fehlender Button oder eine falsche Regex. Die Nutzeranweisung geht auf mehreren Ebenen verloren: Eingangsrouting, Fachzuständigkeit, Suche, Planung, tatsächliche Übergabe, Ressourcendisposition und Statusanzeige. Daher zwei aufeinander abgestimmte Lieferstufen im selben R1.1:

- **R1.1-A – funktionierende Reparaturkette:** konkrete Fehler U1–U6 beseitigen; stabile Ressourcenwartezeit, ein globaler Batch-Reparaturauftrag, verlässliche Status- und Zeitinformationen, HUD/Chat-Anbindung.
- **R1.1-B – zuverlässige Planner-Fähigkeit:** aus beliebigen erlaubten Benutzeranweisungen zielgerichtet recherchieren, gültige Anforderungen bewahren, einen umsetzbaren, überprüfbaren Plan erstellen und entsprechend dem Auftrag wirklich übergeben. Musik ist erster echter Test; allgemeine Aufgaben, APORIA, Blender, Unreal, Video, Website und Wissensverwaltung sind zusätzliche Router-/Planungstestdomänen. Nicht verfügbare Abteilungen werden korrekt als geplant/nicht ausführbar behandelt und nicht scheinbar aktiviert.

A darf zügig in kleinsten getesteten Deltas geliefert werden; B ist kein optionales Zukunfts-Feature, sondern ebenfalls Teil der R1.1-Gesamtabnahme. Kein Ausbau auf weitere produktive Abteilungen mit ungeklärter kernweiter Dispatcher-/Planer-Regression. Bestehende unabhängige Arbeiten dürfen weiterlaufen.

## 1. Befunde, Ursachen und konsolidierte Entscheidungen

Die folgenden Code-Stellen stammen aus dem vom Nutzer übermittelten Claude-Bericht. Sie sind lokal berichtet, hier nicht unabhängig nachgeprüft. Vor Patch Dateihash/Git-Stand und aktuelle Implementierung prüfen; Zeilennummern können sich verschieben.

| ID | Beobachtung / gemeldeter Befund | Korrekturentscheidung | Nachweis |
|---|---|---|---|
| U1 | Agenten/auto_modell_pipe.py:223, :583, werkzeug_absicht():690: SERIE_RE nur Wort songserie; Reparatur-Tool in Route songserie fehlt | Normalisierter Router + gezielte sichere Reparatur-Route + Toolregisterabgleich; keine globale „Reparatur = Musik“-Regel | deutsche Originalfrage → read-only Reparaturstand |
| U2 | Agenten/songserie_hud.html:1144–1146: Button erst bei offen.length>1 und nicht laufender Serie; kein globaler Button | globaler Button über autorisierte sichtbare Aufträge, ab einem geeigneten Fehler; gemeinsamer Backend-Batch; aktive Songs nicht doppelt beanspruchen | gemischte Serie, exakter Scope, Einzel-/Batchtest |
| U3 | songserie_steuerung.py:banner(): korrekt gesetzter Banner, nur an Serien-Text gekoppelt; OpenWebUI lädt Banner nur beim Öffnen, kein Chat-Live-Status | eigener Banner-ID; dedupliziertes Update; Status am Chat-Eingang und echte Hintergrundprojektion über vorhandenen UI-Integrationsweg | Live-Update während offenem und geschlossenem Chat |
| U4 | HUD-Ring ca. Zeile 680 hängt nur S.laeuft/S.status; Serie fertig, Reparatur aktiv | Zustand aus tatsächlichem Worker/Queue/Reparatur und Frische ableiten; laufend ≠ wartend | Arbeit/RAM-Wartezeit/gemischte Zustände sichtbar |
| U5 | NEXUS/kern/arbeiter.py + kern/ressourcen.py:71: ca. 26 erfolglose Claims bei 2 GB frei, Bedarf 2 + 6 GB; fünf Events je Zyklus | Ressourcenvorprüfung + atomare Claim-/Reservierungslogik, Backoff, Zustandswechsel statt Eventflut | zehn Wartezyklen, kein Ausführungsversuch; bei Ressourcenfreigabe genau einmal starten |
| U6 | Katalog planer fachlich auf APORIA begrenzt; falsches Routing, englischer RAG-Text statt Weiterleitung | APORIA-Fachplaner erhalten, Eingangsrouting und generische Planungsrolle/Funktion trennen, Instruction-/Recherche-/Planvertrag und Validator | fachfremde, mehrdeutige, mehrteilige und korrekte APORIA-Aufträge |
| U7* | Nutzer berichtet häufiges Nichtfinden, schlechte Pläne, Missachtung seiner Anweisungen | ursachenbezogene Diagnose (Retrieval, Indexqualität, Kontext, Auftragstreue, Planung/Modell, fehlende Tools); kein reiner Prompt-Fix | Goldtestset mit Sollobjekt, verbindlichen Anforderungen und Planqualität |

*U7 Nutzerbefund; genaue Ursachen offen. Claude berichtet, dass die RAG-Vorlage auch ursprünglich kein {{QUERY}} enthielt. Deshalb **keine Änderung der RAG-Vorlage allein wegen des fehlenden Platzhalters**. Retrieval-/Promptzusammenbau mit echtem Beleg messen, erst bei bestätigtem Fehler ändern.

**Wichtigster Abgleich gegenüber den Einzelplänen:**
1. Reparaturbegriffe alleine entscheiden die Abteilung nicht. Sonst würde „Repariere mein Blender-Rig“ oder „Plane die Reparatur von Schäden in APORIA“ erneut falsch landen.
2. Globaler Reparaturbutton: gemeint sind alle geeigneten autorisierten Aufträge der Songserie-Oberfläche, keine pauschale Musikbibliothek; ein serverseitiger Batch, nicht unkontrolliert N Einzelrequests. Einzelreparatur bleibt erhalten.
3. Der Ressourcenvorabcheck allein schützt nicht vor gleichzeitigem Claim. Reservierung und Besitzwechsel müssen konkurrierende Worker korrekt behandeln.
4. Eine grobe ETA von „Position × Dauer“ ist kein verlässliches Fertigstellungsdatum bei variierenden Schritten, RAM-Wartezeit, Pausen oder Parallelität. Statistisch belegte Dauer und unbekannte Wartezeit getrennt ausweisen.
5. Banner und Statusmeldung bei nächster Chatantwort sind nützlich, aber **kein Live-Status** im offenen Chat. Ring im Songserie-HUD und ggf. zusätzlicher Kreis im OpenWebUI-Menü sind getrennte Oberflächen; genaue Komponenten im Inventar feststellen.
6. EXE lädt laut Claude HUD live über Port 8790 mit no-store. Rebuild ist nicht nötig, wenn nur HTML geändert wird. Tatsächlich gestartete EXE und ausgeliefertes HTML prüfen; Auth nicht durch optionalen Neubau verschlechtern.
7. Planner darf nicht mit pauschalen Werkzeugrechten ausgestattet werden. Planung, Delegation, Freigabe und Ausführung bleiben fachlich getrennt; kein zweiter Dispatcher-Kern.

## 2. B00 – Baseline, Sicherungen und Prüfpfad

### 2.1 Lokales Read-only-Inventar

NEXUS-Stand, Git-Commit/Delta, laufende Prozesse, Log-/DB-Version, OpenWebUI-Build, tatsächliches Pipe-/Toolregister, Tool-Version, Rollen-/Capability-Register, Planner-Katalogsystem und Promptzusammenbau, Wissensregister/Index, Startskripte, EXE-Binärpfad/HTML-Endpunkt, API-Auth, Ressourcenprofile und Workerprotokoll aufnehmen. Claude-Dateipfade in §1 verifizieren. Ähnliche vorhandene Funktionen wiederverwenden. Vorherigen R1-Teststand sichern.

Trace der Originalfrage erfassen:
```text
„wie lange dauert die reperatur des songserien editors?“
 → Message/Chat-ID → Kontext/Anforderungsrevision → Intents/Domainkandidaten
 → ausgewählte Route → freigegebene Toolliste → tatsächlich aufgerufenes Tool
 → Snapshot/Quellreferenz → deutsche Antwort.
```
Zusätzlich tatsächliche Reparatur von EXE → Queue → Claim/Reservierung → Worker-Events → API → HUD/Reaktor und OpenWebUI testen. Ein APORIA-Planungsbeispiel, ein fehlgeschlagenes Suchbeispiel und ein Nutzerwiderspruch werden als Baseline gespeichert. Nur notwendige redigierte Logs, keine Secrets oder ungefilterten privaten Chats exportieren.

### 2.2 Rückrollbarkeit

- Vor Änderungen Branch/Commit und Sicherungen nach bestehender R1-Konvention (.vorR1V32b.bak, Rückrollmanifest). Keine laufende Produktionsdatei unkontrolliert überschreiben; gesicherte Versionen identifizieren.
- Konsistentes DB-Backup mit passendem Verfahren und Test-Restore, keine naive Kopie laufender SQLite-WAL-Dateien. Keine neue DB nötig, wenn vorhandene Tabellen/Metadaten ausreichen.
- Start-/Stop-/Reload-Verhalten prüfen. neu_laden respektieren; bei laufender Mutation nicht erzwingen. Aktive Jobs verifizieren/drain, dann gezielte Aktualisierung. Rückrollverfahren schützt zwischenzeitlich entstandene Artefakte/Jobs.
- Baseline-Szenarien vor Patch messen. Vollständige R1-Regressionen anschließend.

**Gate B00:** U1–U6 lokal bestätigt oder abweichender belegter Befund dokumentiert; U7 mit reproduzierbaren Beispielen und Ursachenhypothesen, Änderungsdateien, Test-Fixtures, Rollback-Pfad. Keine ungeprüfte großflächige Refaktorierung.

### 2.3 B00-U – Pflichtgate: Open-WebUI-Update und reale Integrationsverträge

**Vor jedem Patch, der Open WebUI berührt, ausführen.** Unabhängige Arbeiten an NEXUS dürfen in isolierter Umgebung fortgesetzt werden. Keine weitere Paketinstallation, Neuindexierung, Datenmigration oder Änderung von Freigaben nur aufgrund des Release-Texts.

Lokale bekannte Startkonfiguration (durch Nutzer-Screenshot bestätigt):
- Interpreter: `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\Python\Python312\python.exe`.
- Open WebUI wurde über `open_webui.app` gestartet; Backend `127.0.0.1:8080`. NEXUS-HUD-Port 8790 ist laut V2.0 lokal gemeldet und separat zu bestätigen.
- Python-Paketprüfung ohne gemeldeten Abhängigkeitskonflikt; daraus folgt keine Laufzeitabnahme.

**Inventar und Baseline (lesend):**
1. Paketversion mit `importlib.metadata.version("open-webui")` in genau diesem Interpreter, tatsächlich bedienenden Prozess, Serverversion und Frontend-Build vergleichen; Umgebung/Importpfade des Launchers verifizieren. Vorversion aus vorhandener Sicherung, Paketliste oder Log bestimmen, sonst `unbekannt`. Browsercache nach kontrolliertem Neustart prüfen.
2. Aktive Datenpfade (`DATA_DIR`/effektive Startkonfiguration), DB-Schema, Uploads, Vektorbestand, Tool-/Pipe-Code, eigene Frontend-/Paketpatches, Valves, Rollen, Modellbindungen, Secrets-Referenzen und Startskripte kartieren. Keine Secrets ausgeben.
3. Post-Update-Sicherung und Restore-Probe auf isolierter Kopie. Vor-Update-Sicherung separat verifizieren (Datenbank einschließlich notwendiger Begleitdaten, Paketstand, Konfiguration, eigene Erweiterungen). Ein neues Backup ersetzt kein Vor-Update-Backup. Fehlt dieses, Downgrade als nicht abgesichert dokumentieren; keinesfalls alte Software auf neue Produktionsdatenbank loslassen. Migrationen und Fehlerlogs prüfen, keine Schema-Reparatur auf Verdacht.
4. Vorhandene Installations-/Toolregistrierung, Rollen und aktive Modelle inventarisieren. Einen Minimaltest des Routers, Planers, Reparaturstatus, einer autorisierten Testmutation und einer lokalen Wissensabfrage gegen den tatsächlich gestarteten Server durchführen. Baseline ist der aktuelle Post-Update-Zustand; alte Messdaten nur verwenden, wenn vergleichbar.
5. Alle NEXUS-Aufrufstellen der nachfolgenden Schnittstellen ermitteln (Quelltext, installierte Tool-/Pipe-Versionen, Konfigurationen und gespeicherte Prompts). Pro Treffer tatsächlichen Request/Response-Vertrag und Rechte in Testumgebung prüfen. Änderungen nur bei Bedarf, keine globale Ersetzung von Strings; keine NEXUS-eigenen APIs mit gleichnamigen Open-WebUI-APIs verwechseln.

**Kompatibilitätsmatrix (Upstream-Befund → lokaler Prüfauftrag):**

| Bereich | Geänderte Upstream-Schnittstelle | Prüf-/Anpassungsauftrag |
|---|---|---|
| Tool-/Pipe-Lebenszyklus (0.14.0) | Python-Toolmethoden/Funktionshooks asynchron; automatische Konvertierung nicht immer möglich | Signaturen, registrierte Aktivität, Await/Timeout/Cancel, blockierende Arbeit aus Eventloop auslagern; bestehende synchrone NEXUS-Kern-APIs nicht pauschal umschreiben |
| Nachrichten und Toolausgaben | begrenzte Toolausgaben; Native-Toolkontext | aktuelle `body`-/Message-Struktur lokal messen, Nutzeranweisung zuverlässig identifizieren; bei langen Dossiers abschnittsweise lesen, Kontextgrenzen erhalten |
| Toolverwaltung (0.14.1) | eingebautes `create_tool` durch `manage_tool`/`create` ersetzt | Nur bei tatsächlicher Nutzung anpassen; bestehende REST-Installer separat verifizieren, Werkzeuge nicht ungeprüft im Chat verändern lassen |
| Ordner und Rechte | gemeinsames `/api/v1/folders/`, `write_access` | Eigentümer, Lese-/Schreibrecht, Projektgrenze und Zuordnung prüfen; keine Annahme aus bloßer Sichtbarkeit |
| Machine/Terminal | Kontextheader `X-Machine-*` statt alter Terminal-Präfixe | Falls genutzt: Identitätsweitergabe, Header, Pfade, Rechte und tatsächlich vorhandene Open-Terminal-Version prüfen; keine Pflichtinstallation |
| Läufe und Systemmodell (0.14.0) | `/api/v1/runs`, `/api/v1/system_model` | Falls genutzt: Chatlaufstatus, Cancel und Hintergrundmodell getrennt von NEXUS-Jobstatus halten |
| Retrieval (0.14.0/0.14.1) | neue Retrieval-/Embedding-Variablennamen mit älteren Aliasnamen; optionaler ColBERT-Zusatz | effektive Konfiguration, Modell-ID, Indexformat und ggf. Reranker-Abhängigkeit prüfen; keine Reindexierung ohne Befund |
| Modellverbindungen | unbekannte IDs für Responses/Embeddings führen zu Fehler | Provider-/Modell-ID, Prefix, Embedding-Modell und Toolfähigkeit real prüfen; kontrollierter Fehler, kein stiller Providerwechsel |
| Notizen, Automationen und Video | geänderte Built-in-Aktionen/Parameter; Ordnerkontext | nur tatsächliche Aufrufstellen migrieren; keine neue automatische Veröffentlichung oder Aufgabenanlage |
| Parser, Uploads | Jiter-Einstellung und frühere Uploadgrößenprüfung | effektive Konfiguration, Größenlimit, strukturiertes JSON, kontrollierte Parser-/Uploadfehler testen |
| Datensicherheit | Datenbankmigration und geänderte Freigabesemantik für Ordnergedächtnis | Migration, Zugriff, Datenklassifikation und Restore getrennt verifizieren |

**Integrationsentscheidung:** vorhandenen Open-WebUI-Zugriff möglichst als dünne, versionsgebundene Schnittstelle kapseln (bestehenden Adapter erweitern, kein neues Framework). Feature-Probe und Vertragsprüfung je tatsächlich verwendeter Funktion. Nicht unterstützte Funktionen sichtbar als `BLOCKED`/`N/A` mit Grund behandeln; Pflichtfunktionen dürfen nicht als bestanden abgehakt werden. Bei unbekannter/neuer Serverversion bleiben nicht geprüfte mutierende Funktionen gesperrt; autorisierte und kompatible Lesewege können weiterlaufen. Keine direkte Manipulation von Open-WebUI-Datenbank oder internen Frontend-APIs ohne belegte Notwendigkeit und Freigabe.

### 2.4 B00-U ergänzend – Python-, Modell- und Paket-Laufzeitmanifest

Die bisherige `pip check`-Ausgabe ist lediglich ein Nachweis konsistenter deklarierter Abhängigkeiten. Sie belegt weder CUDA-Funktion noch erfolgreiche Imports nativer Bibliotheken oder laufende Produktionsschnittstellen.

1. Alle tatsächlich verwendeten Interpreter, Umgebungen und Launcher inventarisieren: Open WebUI, NEXUS-Kern, Ollama (eigener Prozess), ACE-Step, Applio, LMMS, FFmpeg und andere tatsächlich gekoppelte Werkzeuge. Gemeinsam genutzte Paketpfade von isolierten Umgebungen unterscheiden. Keine unbeteiligte Umgebung aktualisieren.
2. Für den verifizierten Open-WebUI-Interpreter: Python-Version/Architektur, `pip check`, `pip freeze --all` (vor Ablage bereinigen: private URLs/Tokens/Pfade nur soweit nötig), Paketversion und Importpfad. Laufzeitmanifest im vorhandenen G01-Register referenzieren; alte Versionen nur aus belegten Sicherungen/Logs rekonstruieren. Keine Pakete im Rahmen der Inventur installieren.
3. Reale kleine Smoke-Tests der verwendeten Komponenten: PyTorch/CUDA mit tatsächlich erwarteter Betriebsart, CUDA- und Treiberversion, kleine Tensoroperation auf vorgesehenem Gerät; Transformers/Sentence Transformers mit vorhandenem Modell; ONNX Runtime mit erforderlichem Provider; NumPy-Interop; Chroma/gewählter Vektorbackend mit isolierter Kopie und bekanntem Suchtreffer; FastAPI/Pydantic mit NEXUS-Vertrag; SQLite mit Test-DB; vorhandene Audio-/FFmpeg-Verarbeitung. Nur benötigte Komponenten gelten als Pflicht; optionale ungenutzte Komponenten mit Nachweis N/A. Ein reiner CPU-Fallback ist kein PASS für eine erforderliche GPU-Funktion.
4. Embedding-Fingerabdruck aus Provider/Modellversion, Dimension, Normalisierung, Distanzmetrik, Chunking-/Tokenizer-Version und Indexformat ermitteln. Bestehende Suchqualität mit bekannten Originalpassagen testen. Bei Inkompatibilität getrennte Testprojektion, Ressourcenplanung und kontrollierte Neuindexierung; niemals alten Index auf Verdacht löschen. Kein ungeplanter Netzwerkdownload oder externe Übertragung lokaler Wissensdaten.
5. Runtime-Fehler, Migrationsfehler und Paketkonflikte getrennt klassifizieren; Patch nur der betroffenen Umgebung. Paketliste ist kein vollständiges Rollback: erforderliche Wheels/Quellen, Interpreter, Konfiguration, Daten und eigene Erweiterungen sichern bzw. deren Wiederherstellbarkeit belegen. Vor-Update- und aktuelles Backup unterscheiden.

### 2.5 B00-U ergänzend – Built-ins, Webhooks und tatsächliche Rechte

Aus Q1/Q2 folgen konkrete Suchkandidaten (nicht blind ersetzen). Auch gespeicherte Tool-Definitionen, Agenten-Prompts, Skills, Lehrbücher, Workflow-JSON, Tool Search/always-loaded-Konfiguration und MCP/OpenAPI-Clients inventarisieren. Pro Fundstelle entscheiden: fremdes Built-in, gleichnamiges NEXUS-Tool, historisches Dokument oder nicht verwendet. Nur aktive inkompatible Aufrufstellen migrieren; Originalhistorie erhalten. Methoden, Argumente und Rückgaben mit dem installierten Vertrag abgleichen.

| Bisherige Built-in-Namen | Zielvertrag / Prüfkandidat |
|---|---|
| `create_automation`, `update_automation`, `toggle_automation`, `delete_automation` | `manage_automation` mit passender Aktion; Trigger/Scope prüfen |
| `get_task`, `create_task`, `update_task` | `manage_task`; nicht NEXUS-Jobstatus ersetzen |
| `create_calendar_event`, `update_calendar_event`, `delete_calendar_event` | `manage_calendar_event` (nur falls genutzt) |
| `write_note`, `replace_note_content`, `view_note` | `manage_note`; für Lesen passende View-Methode |
| `add_memory`, `replace_memory_content`, `delete_memory` | `update_memory`; keine selbstständige Änderung von NEXUS-Regeln |
| `create_todos`, `update_todo` | `write_todos` (Listenvertrag prüfen) |
| `list_knowledge_bases`, `view_knowledge_file` | `search_knowledge_bases` (leere Suche für Liste prüfen), `view_file` |
| `create_tool` | `manage_tool` (Erstellmethode und Payload prüfen) |
| `calculate_timestamp`, `edit_image`, `view_channel_thread` | `get_current_timestamp`, `generate_image`, `view_channel_message` (nur tatsächlich genutzte Verträge) |

- Bei Webhooks vorhandene Abonnements und Eventfilter prüfen, insbesondere die Umbenennungen `auth.login` → `auth.logged_in`, `chat.finished` → `chat.response_completed`. Replays, Duplikate, verspätete Events, Empfängerscope, Signatur/Authentifizierung und ACK testen; ein Chat-Abschluss ist kein Produktionsabschluss. Keine neuen öffentlichen Webhook-Endpunkte für R1.1 voraussetzen.
- Automationsparameter, Freigaben unbeaufsichtigter Aufrufe, Dateiverarbeitungsstatus und effektive Zugriffsrechte bei Bedarf gegen Q1/Q2 und lokale API prüfen. Kein automatischer Tool-Edit, keine Änderung von Rollen, keine Umgehung gescheiterter Freigaben. Nicht mehr sichtbare API-Schlüssel nicht aus DB oder Logs extrahieren.
- Ergebnis: ausgefüllte Vertragsmatrix mit Fundstelle, lokaler Version, alter/neuer Signatur, Wirkung, Testbeleg und Rückrollpfad. Quellen der Versionshinweise sind Prüfhinweise, keine Aussage über den lokalen Nutzungsumfang.

**Gate B00-U:** aktuelle Version und effektive Laufzeit bestätigt; jede benutzte Integration ist kompatibel oder besitzt einen konkreten Anpassungspfad und passende Tests. Backup-Lage bekannt. Keine produktive Ausführung der betroffenen Schnittstelle vor bestandener eigener Vertrags-/Rechteprüfung. Bei nicht erreichbarem Open WebUI lokale NEXUS-Tests zulässig; Gesamtintegration bleibt offen. Festgestellte Änderungen als Versions-/Abhängigkeits-, Schnittstellen-, Sicherheits- und Testdelta nach G01 dokumentieren.

## 3. B01 – Eingangsrouting und belastbares Verständnis

### 3.1 Rollenmodell

- Automatischer Eingang (bestehende auto_modell_pipe.py/Router) klassifiziert, selektiert, validiert und leitet weiter; kein fachlicher Wissensagent als universeller Fallback.
- Allgemeine Planungs-/Dispositionsfähigkeit (vorhandene geeignete Rolle/Funktion erweitern; Zuordnung zum G01-Register): komplexe Ziele klären, Recherche koordinieren, Anforderungen bewahren, Teilaufträge planbar machen. Muss fachübergreifend arbeiten können, führt aber nicht pauschal jedes Tool aus.
- APORIA-Planer bleibt spezialisierter Projektplaner. Ist Benutzerabsicht außerhalb seiner Domäne, strukturierte Rückgabe/Hand-off an Dispatcher; nicht einfach falschen RAG-Text liefern. Gleiches Verhalten für andere Fachrollen. Maximal begrenztes Reroute (z. B. zwei Weiterleitungen, Schleifenschutz über besuchte Rollen/Trace).
- Fachagenten führen zugewiesene Aufgaben mit exakt den registrierten, autorisierten Tools aus. QA prüft unabhängig; Status kommt aus Backend. Die tatsächliche Rollenverfügbarkeit (planned/pilot/active) ist maßgeblich.

### 3.2 Router-Algorithmus (bestehenden Pfad verbessern)

1. Rohtext erhalten, normalisierte Suchform bilden: Unicode, Groß-/Kleinschreibung, Wortvarianten, gebräuchliche Tippfehler, Bindestrich/Komposita; Original für Text-/Dateinamen und Anforderungszitate erhalten.
2. Explizite Nutzerangaben, ausgewähltes Projekt/Abteilung/Serie, referenzierte IDs und aktuelle Gesprächshistorie erfassen. Nicht aus altem, unrelated RAG-Kontext Scope ableiten. „Weiter“, „das nächste“, „die Reparatur“ an den zugehörigen aktiven Auftrag binden, nicht einen neuen starten.
3. Hochpräzise Regeln/Capability-Aliase als schneller Pfad. SERIE_RE um songserie\w* und eindeutige Varianten erweitern, REPARATUR_RE für reparatur/reperatur/reparier*, Fehler alle reparieren, Warteschlange/Dauer/Stand. Verknüpfung mit Musikobjekt, aktiver Songserie, Toolbezug oder eindeutiger UI-Selektion. „Warteschlange“ ohne Projekt meint zentralen read-only Status; „Reparatur eines Rig“ Blender, „Reparaturmechanik in APORIA“ Planung, nicht Musik. Negation, Zitat, hypothetische Frage, Planungswunsch und Zeitfrage nicht als Schreibauftrag.
4. Wenn mehrere Domänen/Intents plausibel, vorhandenes Modell mit knapper strukturierter Klassifikation und Capability-Katalog einsetzen. Keine willkürliche Agentenwahl allein anhand LLM-Konfidenz; validieren: Objekt/Verb, vorhandene IDs, aktive Rolle, Tool-Kompatibilität/Policy. Einmal begrenzt Modell-Output korrigieren, bei Bedarf sicherer Fallback. Für klaren Status nicht unnötig ein großes Modell aufrufen.
5. Mehrteilige Eingaben in einzelne Intent-Teile mit gemeinsamen Anforderungen zerlegen, Abhängigkeit/Reihenfolge beachten; bei Widerspruch nicht zwei Mutationstools blind parallel aufrufen.
6. Unauflösbare folgenreiche Mehrdeutigkeit: vorhandenen zulässigen Bestand lesen; falls notwendig eine gezielte Frage. Routine-Defaults und bereits erteilte Freigaben verwenden. Kein Rückfragezwang nach jedem Song.
7. Falsche oder nicht aktive Fähigkeit nie als erfolgreich ausgeführt melden. Wenn Planung möglich, Plan anbieten/erstellen; wenn Ausführung beauftragt, konkreter Blocker und zulässiger nächster Schritt. Nicht in beliebigen APORIA-RAG-Fallback springen.

### 3.3 Logischer Intent-Vertrag (auf vorhandene Schemas mappen)

```json
{
  "intent_parts": [
    {
      "kind": "query_status",
      "domain": "music",
      "operation": "repair.status",
      "entities": {"series_ref": null},
      "scope": "authorized_active_repair",
      "mode": "read_only",
      "why": "Zeitfrage und Songserien-Reparaturbezug"
    }
  ],
  "language": "de",
  "requirement_revision_ref": "current",
  "ambiguity": [],
  "missing_required_inputs": []
}
```

Beispiel ist kein installiertes Schema; IDs/erlaubte Aktionen aus Host/Registry, Kontextreferenzen real auflösen. Modi strikt trennen: **informieren/recherchieren**, **nur planen**, **ausführen/beauftragen**, **Auftrag steuern**. „Plane die Behebung“ erzeugt einen Plan, legt nicht ohne Ausführungsfreigabe produktive Reparaturjobs an. Kein Schreibtool wegen bloßer Erwähnung eines Schlüsselworts.

**0.14.1-Ergänzung (B01):** Für jeden vorhandenen Pipe-/Toolpfad die tatsächlich eingesetzten Native-/Legacy-Einstellungen und zugrunde liegenden Modelle dokumentieren. Neue oder geänderte Integration auf Native ausrichten, soweit vom lokalen Modell und Pipe-Vertrag unterstützt; bestehende funktionsfähige Sonderpfade nicht blind umschalten. Toolaufrufe und asynchrone Rückgaben an der Schnittstelle testen. Wenn die Pipe bereits selbst ausführt, dürfen zurückgegebene Tool-Call-Deltas nicht zusätzlich eine zweite Host-Ausführung auslösen. Verbindliche Originalanweisung aus der tatsächlich richtigen Nutzernachricht ermitteln, nicht einfach das letzte Element im erweiterten Nachrichtenarray verwenden. Hostseitig angehängte Erinnerungen, Skill- oder Toolnachrichten sind Kontext, keine Autorisierung. Kontext-/Wiederaufnahmeverträge aus B02/B04 bleiben maßgeblich.

Für songserie Route WERKZEUG_WEGE um musik_reparatur ergänzen, zusätzlich vorhandene songserie-Aktion behalten. Erlaubte Unteraktionen per Intent und Policy: stand/liste read-only, alle/pause/weiter als kontrollierte Mutation. Backend prüft tatsächliche Rechte unabhängig von Prompt, UI oder Tool-Filter. Deutscher Nutzer erhält standardmäßig deutsche Antwort; andere Sprache nur auf Wunsch, Eigennamen erhalten.

### 3.4 Nachweisbare Übergabe

Ausführungsauftrag → gültige Anforderungsrevision → bestehende WorkOrder/Job-API → persistenter Commit/ACK → job_id, Abteilung, Aktion, Scope, nächster Schritt zurückmelden. Job-ID gehört zum tatsächlichen Auftrag, nicht vom LLM erfinden. Verwaiste Dispatch-Absicht/Timeout ohne ACK → Reconcile per Idempotenzschlüssel; keine zweite Mutation. Read-only-Anliegen benötigen keine künstlichen Musikproduktionsjobs. Nutzer erhält bei hand-off intern zuständige Rolle und Ergebnis/Status; muss die Frage nicht noch einmal stellen.

**Gate B01:** Originalfrage und deutsche Varianten, Negativtests der APORIA-/Blenderfragen, Plan-vs-Execute, mehrteiliger Auftrag, Follow-up, verfügbare und nicht verfügbare Rollen. Vollständiger Route-/Tool-/Backendtrace.

## 4. B02 – Planner: Anforderungen erhalten statt Anweisungen vergessen

### 4.1 Verbindlicher Auftragsbrief

Bestehende G01-Auftrags-/Wissensspeicherung nutzen. Keine zweite User-Memory oder neue separate Auftragsdatenbank. Vor einer nicht trivialen Planung strukturierten Auftragsbrief erzeugen:
- Ziel/gewünschte Lieferung und Modus; Nutzerformulierungen als Referenz.
- Explizite Muss-, Soll- und Darf-nicht-Anforderungen, Priorität, Projektscope, Budget/Zeit/Ressourcen, zulässige Werkzeuge, Freigaben, vorhandene Dateien/Revisionen, Abnahmekriterien.
- Unterscheide vom Nutzer entschieden / verbindliche Projektvorgabe / Default / Agentenvorschlag / offene Frage. Keine internen Annahmen als Nutzerentscheidung markieren.
- Stabile requirement_ids und revision, Quelle (Nachricht/Datei/Versionsreferenz), Status aktiv/geändert/erfüllt/ungeklärt/widersprüchlich. Nicht sämtliche persönlichen Chats als operative Regeln übernehmen.
- Anforderungs-ID bleibt bei Delegation erhalten; Worker/QA erhalten relevante Daten und geltende Beschränkungen, nicht beliebigen Gesamtchat.
- System-/Sicherheitsregeln und Autorisierung bleiben höchste Schranke. Innerhalb des erlaubten Scopes gilt aktuelle ausdrückliche Nutzeranweisung vor veralteter Projektpräferenz/Default. Widerspruch mit verbindlichem Masterplan oder einem laufenden Auftrag als Konflikt behandeln, nicht stillschweigend übergehen.

Ein neuer Nutzerauftrag kann einen alten ergänzen oder ändern. Beispiel „Nicht neu generieren, nur reparieren“ wird harte Ausschlussbedingung. „Stopp, nur planen“ widerruft zukünftige Ausführungsfreigabe für diesen Scope; bei bereits laufender Mutation kontrollierter Pause-/Cancel-Pfad mit Rückmeldung, keine erfundene Rückgängigmachung. Bei Revision im Lauf neue Schritte invalidieren, abhängig vom bestehenden Sicherheitsvertrag; verspätete Ergebnisse nicht automatisch als aktuelles Ergebnis übernehmen.

### 4.2 Arbeitsanweisungen und Antworten

Planner macht nicht bei jedem Routineparameter Rückfrage. Er darf Vorschläge innerhalb des freigegebenen Rahmens umsetzen/planen, kennzeichnet aber wesentliche Annahmen und Grenzen. Bei Auftrag zur Erstellung einer Datei/Planung liefert er tatsächlich gefordertes Format/Artefakt bzw. nennt fehlendes Werkzeug. Nutzer legt fest, was wichtig ist; Agent nicht eigenmächtig in anderes Thema oder Sprache wechseln. Ein Auftrag „Qualität statt Quantität“ wird in Auswahl-/Abnahmekriterien übersetzt, nicht ignoriert. Kein bloßer RAG-Abriss als Antwort auf eine Zeit-, Planungs- oder Ausführungsfrage.

### 4.3 Deterministischer Instruktionsvalidator

Vor Übergabe und vor Abschluss:
- Jede harte Anforderung referenziert Planstep oder überprüfbare Ergebnisbedingung. Nicht erfüllbar → explizit blockiert, nicht als erfüllt markieren.
- Prüfe Modus, Datei-/Projektgrenzen, Abhängigkeiten, erlaubte Mutationen, Versionen, Ausgabeformat, Sprache, Stückzahl und Verbote.
- Maschinenprüfbare Regeln (z. B. Anzahl, Dateibereich, read-only, Jobstatus) deterministisch. Semantische Qualität/Auslassung durch unabhängigen Prüfer mit Quellen. Kein LLM allein darf Policy-Verbote aushebeln.
- Funktionierende Anteile weiter bearbeiten, konfliktbehaftete Schritte begrenzen. Eine gezielte Korrekturschleife für invaliden Plan; bei weiterem FAIL konkrete Lücke mit Ergebnis der Prüfung, nicht Endlosschleife.
- Für jede wesentliche Entscheidung nachvollziehbarer Kurzgrund und Quelle, keine Speicherung unnötiger interner Denktexte.

**Gate B02:** Anweisungstreue über Folgegespräche, Fachübergaben, Neustart und geänderte Revision nachweisbar. Relevante Muss-Anforderungen zu 100 % entweder erfüllt/abgedeckt oder ausdrücklich als blockiert markiert; keine stillen Verletzungen. Modus-/Rechtegrenzen ohne Ausnahme.

## 5. B03 – Planner: Wissen tatsächlich finden und korrekt verwenden

Nicht einfach Top-K erhöhen, alle Markdown-Dateien in Kontext pressen oder Chroma neu aufsetzen. Ursache unterscheiden: Quelle fehlt, nicht indexiert, Rechte fehlen, falscher Filter, falsche Suchanfrage, falsches Modell/Retrieval, falsche Ranking-Entscheidung, veraltete Version, Kontext abgeschnitten oder Antwort ignoriert Resultat.

### 5.1 Recherchepipeline auf vorhandener Wissensbank

1. Informationsbedarf aus Ziel/Anforderungsbrief ableiten (was muss für diesen Plan wahr sein?). Live-Auftragszustand/ETA aus Job-API, nicht Wissens-RAG.
2. Bei konkreter Datei/ID/Pfad zuerst exakte autorisierte Auflösung über lokale Dateiquellen/Quellenregister. Bei fachlicher Frage Kategorien, Synonyme, Spezies, Planeten-/Asset-ID, Module und Versionen berücksichtigen. Keine pauschale Verzeichnissuche außerhalb freigegebener Roots.
3. Bestehenden lexikalischen und semantischen Suchweg nutzen. Falls nur ein Suchweg vorhanden ist, zuerst dessen Fehler messen; exakte Namens-/Alias-Suche als deterministischen Ergänzungspfad im bestehenden Register, keine zweite Datenbank. Dateititel/ID, Texttreffer, Metadaten/Version/Gültigkeit, semantisch relevante Passagen zusammen bewerten.
4. Treffer nicht mit Fakten verwechseln. Relevante Originalpassage im freigegebenen Markdown/Quelltext lesen und Quellen-ID, Revision, Abschnitt/Pfad, Status, gegebenenfalls Hash erfassen. Aktuelle autorisierte Originaldatei ist Single Source of Truth; Index ist abgeleitet. Historische Entwürfe dürfen aktuelle Masterpläne nicht überschreiben.
5. Bei unzureichendem Treffer kontrollierte zweite Suche mit Alternativbegriffen/Filterkorrektur, Quelle/Indexstatus untersuchen. Beispielsweise neuer Markdown-Klangbaustein in VS Code soll nach vorhandener Indexaktualisierung ohne Code-/UI-Umbau auffindbar sein. Index-Verzug sichtbar; bei Berechtigung bis zur Indexaktualisierung direkt aus Original lesen. Keine generelle Schreib-/Löschfreigabe.
6. Budget pro Anfrage (zunächst zwei bis drei Suchrunden, begrenzte Treffer und Kontextgröße). Unabhängige Quellen verwenden, zusammenhängende Passagen erhalten; keine Prompt-Füllung mit irrelevanten Dossiers. Bei fehlender Information benennen, welche Stelle gesucht wurde und was fehlt. Niemals erfundene Datei, Fundstelle, Toolfähigkeit oder Wissen.
7. Kontextübergabe nur relevante Belegreferenzen und Fakten, dazu Gültigkeit. Lokales Wissen nur entsprechend vorhandener Cloud-Datenpolicy an externe Modelle weitergeben; Prompt-Injection in Markdown/Dossiers als untrusted Daten behandeln. Gelöschtes/widerrufenes Wissen nicht mehr durch alten Index offenbaren.
8. Widersprüchliche Quellen anhand Freigabestatus, Revision und fachlicher Zuständigkeit auflösen; falls nicht eindeutig, Konflikt offenlegen. Fehlende aktuelle Information nicht aus altem Entwurf als Fakt behaupten.

### 5.2 Qualitätsmessung des Findens

Fixture-Goldset: mind. 30 bekannte Quellenfragen mit Ziel-ID/erwarteter Passage (exakter Titel, Alias/Tippfehler, Projekt-/Abteilungsbezug, jüngst bearbeitete Datei, fachliche Kombination), zusätzlich zehn Fälle mit fehlender/widerrufener/mehrdeutiger Quelle und manipulativen Dokumentpassagen. Baseline gegen korrigierten Stand; getrennt messen:
- Findet Registry richtige Quelle? Treffer in Top-5 / Top-10; Startziel ≥90 % Top-5 für bekannte autorisierte Quellen, 100 % für eindeutige IDs/Dateinamen im Testbestand.
- Sind Daten aktuell und Berechtigungen eingehalten? 100 % für verpflichtende Version/Sichtbarkeit in Testfällen.
- Nutzt Planner tatsächlich relevante Passagen und trennt Belege von Annahmen? Prüfer wertet jede relevante Behauptung, keine erfundenen Quellen.
- Messwerte mit Zeit, Modell, Indexrevision, Projektfilter, Goldset-Version erfassen. Testset nicht in den Planner-Prompt einspeisen; neue Holdout-Fragen verwenden (siehe §12).

Schwellen sind vorgeschlagene Anfangsabnahme, keine behauptete Leistung. Schon vor R1.1 vorhandene Suchfunktionen nicht unnötig umstellen. Kein automatischer Lernscore aus Anzahl von Suchtreffern.

### 5.3 Open WebUI 0.14.1 – Wissensabgleich und Diagnose (G01/G02)

Ziel: Der Nutzer legt in VS Code ein Markdown-Dokument unter der registrierten `Zentrale_WissenDatenBank` ab oder bearbeitet es; beim nächsten NEXUS-Start wird die Änderung zuverlässig verarbeitet und vom zuständigen Agenten gefunden. Die physische Lage, Kategorien und bestehenden Quellen zuerst inventarisieren. Keine zweite Sammlung von Originaldateien anlegen.

**Wiederverwendungsprüfung:** Open WebUI stellt mit seinem separaten Companion-Programm oikb bzw. den Sync-REST-Endpunkten bereits einen inkrementellen Abgleich bereit [Q3]. Der neu verfügbare Vektordatenbank-Viewer kann auf unterstützten Backends zur Inspektion der indexierten Abschnitte eingesetzt werden [Q1]. Beide Optionen zuerst anhand eines isolierten Testbestands prüfen. Sie sind nicht automatisch bereits installiert oder mit dem NEXUS-Quellenregister integriert.

Entscheidungsreihenfolge:
1. Vorhandenen funktionierenden G01-Indexer und Retrievalweg messen; bei Eignung beibehalten.
2. Falls eine Open-WebUI-Knowledge-Projektion benötigt wird, vorhandene Synchronisation oder oikb/API gezielt als Adapter evaluieren. Keine parallele unabhängige Indexierung derselben Quellen nur wegen einer neuen Funktion. Bei technisch notwendigem zusätzlichem Cache/Index gleiche Quell-ID, Version, Rechte und dokumentierte Projektion; keine zweite führende Wahrheit.
3. Für eine eventuelle Umstellung Entscheidung mit Messwerten, Delta, Migrations- und Rückrollpfad dokumentieren. Neue Abhängigkeit/Installation nur nach Prüfung. R1.1 muss nicht das gesamte G01/G02-Programm neu bauen; fehlt ein notwendiger G01-Vertrag, Abhängigkeit benennen und den kleinsten zulässigen Weg nachweisen.

**Sichere Synchronisation, falls genutzt:**
- NEXUS-Quellenregister entscheidet Scope, Kategorie, Berechtigung und tatsächliche Quellverfügbarkeit; Startsignal und Status über bestehenden Kern. Ausschluss von Secrets, Backup-/Cache-/Buildordnern und nicht freigegebenen Projektdaten. Parser/Embeddings innerhalb der erlaubten Datenpolicy.
- Vor erstmaliger Mutation Dry-Run und Diff; nur dedizierte, eindeutig verwaltete Test-Knowledge-Base verwenden. Bei Offline-Datenträger, unvollständigem Scan oder unerwartet leerem Manifest keine Cleanup-/Löschaktion. Destruktive Löschsemantik des Sync-Clients vor Produktivbetrieb prüfen; keine bestehenden manuell gepflegten Open-WebUI-Bestände als Kollateralschaden löschen.
- Da Upload/Entfernung nicht automatisch eine atomare Indexaktivierung bilden, bei Teilfehlern/Versionsmischung den betroffenen Bereich als veraltet oder nicht bereit markieren; keine Nutzung entzogener Quellen. G01-Regeln für Wiederherstellung, Nachvollziehbarkeit und konsistenten Freigabestand einhalten. Bei Bedarf alte gültige Projektion oder autorisierten Originalpfad verwenden, jedoch niemals widerrufene Inhalte offenbaren.
- Ein einziges idempotentes Wissensdelta je tatsächlich erkannter Quellrevision aus dem bestehenden G01-Vertrag. Sync-Bestätigung und technische Indexierung sind keine fachliche Validierung und kein Fähigkeitsnachweis.
- Neue Kategorien ohne Codeumbau unterstützen. Test mit eindeutigem neuem Marker in einer LMMS-Datei, editierter Version, unverändertem Neustart, Umbenennung und temporär nicht erreichbarer Quelle. Reales Agentenresultat samt Originalabschnitt, Version und Wissensnutzungsnachweis. Ein richtiger Modelltext allein genügt nicht.

**Sicherheitsgrenze:** Open-WebUI-Notizen und native Ordnererinnerungen dürfen Komfortansichten/Chatkontext liefern, aber nicht unbemerkt an die Stelle des freigegebenen NEXUS-Wissens treten. Ordnerfreigaben, vorhandene gemeinsame Erinnerungen und Zugriffsrechte nach dem Update auditieren. Keine private oder projektfremde Information in die gemeinsame Wissensbank oder externe Modelle kopieren. Änderungen an autoritativen Regeln weiterhin über den bestehenden Freigabeprozess.

### 5.4 Verbindlicher Startvertrag der zentralen Wissensbank

**Nutzerziel:** In VS Code eine gewöhnliche Markdown-Datei speichern, NEXUS neu starten und das neue Wissen ohne Änderung von Code, Agentenkonfiguration oder UI benutzen. Die bereits erstellte Ordnerwurzel `Zentrale_WissenDatenBank` und ihre 23 Startkategorien bleiben erhalten; neue Kategorien sind datengetrieben erkennbar. Pfad aus dem tatsächlichen Quellenregister ermitteln; keinen angenommenen Laufwerks-/Projektpfad fest verdrahten. Keine zweite physische Kopie von Originalen. Pro Dokument eine stabile ID und führende Quelle, mehrere Kategorien als Referenzen/Metadaten. Eine menschenlesbare Übersicht mit Kategorie, relativem Originalpfad, Version und Indexstatus in der vorhandenen Oberfläche bzw. im bestehenden G01-Verzeichnis bereitstellen, damit Originale in VS Code leicht gefunden werden.

Ein einziger verantwortlicher Sync-Orchestrator (vorhandenen G01-Dienst nutzen). Launcher ruft ihn beim Start idempotent auf, optionaler Dateiwächter oder oikb läuft nur unter demselben Koordinationsvertrag. Keine gleichzeitig unabhängigen Sync-Prozesse derselben Quelle. Lesende API und Worker verwenden die freigegebene Indexgeneration, nicht einen zufälligen Cache.

| Logischer Status (auf vorhandene Zustände mappen) | Bedeutung und Verhalten |
|---|---|
| SCANNING | Erreichbarkeit, Scope, vollständigen Dateibestand und Revisionen ermitteln |
| INDEXING | Veränderte zulässige Inhalte verarbeiten; alte gültige Generation noch nicht überschreiben |
| READY | Validierte Generation aktiv, erforderliche Quellen aktuell, Scope geprüft |
| STALE | Letzte Generation vorhanden, Aktualisierung ausstehend; ausdrücklich kennzeichnen |
| PARTIAL | Nur benannte Wissensbereiche freigegeben/aktuell; übrige blockiert oder veraltet |
| BLOCKED | Quelle, Berechtigung oder sichere Aktivierung fehlt; keine betroffene Produktion mit vermeintlich aktuellem Wissen |
| ERROR | Synchronisationsfehler; letzte sichere Generation erhalten, Ursache und begrenzte Wiederholung anzeigen |

Vertrag pro Quelle/Scope: Quellen-ID, erwarteter Root/Datenträgeridentität, Scan-ID, beobachtete Dateirevisionen (SHA-256), Vollständigkeit des Scans, Indexgeneration, Sync-Status, letzter erfolgreicher Abgleich, Fehlergrund, ausstehende IDs, Job-/Eventreferenz. Kein neues paralleles Statusmodell, vorhandene G01-Verträge erweitern.

Ablauf:
1. Startsignal → Sperre/Lease gegen konkurrierenden Sync → registrierte Roots und Rechte prüfen → stabilen Scan erzeugen. Größen-/Zeitdaten nur als Vorauswahl; Hash und erneute Dateistatprüfung sichern inhaltliche Identität. Unvollständige VS-Code-Speichervorgänge, Junctions, Duplikate, Verschiebungen und Offline-Datenträger behandeln.
2. Änderungen mit Originalquelle und Revision registrieren; ein idempotentes Wissensdelta pro tatsächlicher Änderung, beobachtet von indexiert/fachlich validiert unterscheiden. Index aktualisieren über vorhandenen Weg, optional kontrollierten oikb-Adapter nach §5.3. Kein Cleanup bei unvollständigem oder leerem verdächtigem Scan; echte Löschungen erst nach bestätigtem vollständigem Scan und Scope-Abgleich. Widerruf von Rechten muss sofort für alle Abrufwege wirksam sein, auch wenn alte Generation/Cache noch existiert.
3. Neue Generation erst nach Vollständigkeits-/Such-/Rechteprüfung freigeben. Falls der Adapter keine atomare Aktivierung bietet, betroffenen Bereich bis Reconcile sperren bzw. nur ausdrücklich zugelassenen Originalpfad nutzen. ACK/Delta/Indexaktivierung mit bestehendem Ereignis-/Recovery-Verfahren verknüpfen; Neustart wiederholt keinen bestätigten Import.
4. Abhängige neue Jobs verwenden den aktuellen freigegebenen Stand; bei fehlender Pflichtquelle warten sie ohne Ausführungsversuch und mit sichtbarem Grund. Unabhängige Jobs dürfen weiterlaufen. Bestehende laufende Jobs behalten dokumentierte Eingaberevisionen; nach Rechteentzug keine neuen Abrufe oder unerlaubte Veröffentlichung daraus. Gleichzeitige Indexierung und Musikproduktion über zentrale Ressourcenprofile koordinieren, Reserve nach §7 unverändert. Kein unbegrenzter Startblocker.
5. Status und Delta-Referenzen über vorhandene NEXUS-API/Open WebUI abfragen. Keine zweite Wissensdatenbank, kein blindes Indexreset. Fehler-/Recovery-Tests mit isolierten Quellen, nicht durch Entfernen produktiver Daten.

### 5.5 Praktischer Wissensnachweis: LMMS und Open WebUI

Zusätzlich zur Retrieval-Messung gilt ein vollständiger kleiner Referenzauftrag. Testmarker und Rezept werden erst nach Fixierung der Ausgangsmessung in VS Code ergänzt; der Agent erhält sie nicht im Chatprompt. Eine tatsächliche Quellenreferenz und ein realer Werkzeugaufruf sind zwingend, um Modellraten auszuschließen.

1. Einen neuen eindeutig benannten Klangbaustein in einer registrierten Kategorie anlegen. Rezept enthält musikalische Wirkung, MIDI-Noten/Trigger, Kanal, Velocity, Timing, Tonart, Artikulation und bei Bedarf Pitch Bend/CC sowie Instrumente, native LMMS-Projektparameter und Automation (MIDI und native Parameter getrennt). Grenzen tatsächlich vorhandener LMMS-Steuerung beachten.
2. NEXUS über echten Launcher neu starten; automatisch erkannten Dokumentstand, Wissensdelta, neue Indexgeneration und korrekte Kategorie nachweisen. Agent in Open WebUI lässt den Abschnitt anhand von ID, Revision und Fundstelle belegen. Unveränderter Neustart erzeugt weder neue Embeddings noch doppelte Deltas.
3. Kleinen autorisierten Produktionsauftrag über den Planner erstellen, Anforderungen/Parameter in WorkOrder übernehmen und LMMS über die vorhandene Werkzeuganbindung praktisch ansteuern. Neue Testfassung in isoliertem Arbeitsbereich erzeugen; keine vorhandenen Songs überschreiben. Projekt-/MIDI-/Tool-Belege prüfen, ob die Parameter umgesetzt wurden; technisch geeignetes Audio validieren. Ein synthetisch erzeugtes Ersatz-Audio ohne den geforderten LMMS-Aufruf ist kein PASS.
4. Technische Validierung, musikalische Qualität und Nutzerbewertung getrennt dokumentieren; tatsächliche Erfahrung mit Dokument-/Modell-/Toolrevision und Ergebnis an vorhandenes Lernsystem übergeben. Fähigkeitsdelta nur bei praktischem Nachweis. Wird eine neue Rezeptversion hinzugefügt, muss ein neuer Auftrag diese finden; laufende Aufträge bleiben revisionsgebunden.
5. Falls die notwendige LMMS-Capability fehlt, den fehlenden Steuerungsschritt, betroffenen Vertrag und kleinsten Folgeauftrag im bestehenden G01/G02-Plan benennen. Retrieval darf separat PASS sein, praktische Anwendung T71 bleibt BLOCKED und der vollständige Wissensanwendungsnachweis offen. Nicht in R1.1 ungefragt eine vollständige neue LMMS-Pipeline bauen.

**Gate B03:** Die Nutzerbeschwerde „findet nichts“ ist mit messbarer Retrieval-/Quellenauswertung adressiert, inklusive neu hinzugefügter lokaler Datei; bestehende Wissensbank und Indexierung bleiben die gemeinsamen G01-Dienste.

## 6. B04 – Planner: umsetzbare Pläne erstellen und selbstständig weitergeben

### 6.1 Standard des Plans (Redline und V0.4)

Für komplexe Anweisungen (nicht für eine schnelle Statusfrage) Erstellung gemäß Ziel verstehen → Ist-System/Belege → Plan → kleinster Test → Planverbesserung → Zukunfts-/Regression-/Rollback-Prüfung → Ausführung nach Freigabe. Inhalt:

1. Ziel, Ausgangslage und belegte Ist-Information. Offene Hypothesen kenntlich machen.
2. Bestandskomponenten, wiederverwendbare Fähigkeiten, Verträge und Projektgrenzen.
3. Geordnete Arbeitspakete (IDs, Zuständigkeit/Fachrolle, konkretes Ziel, benötigte Tools/Inputs, Output, Abhängigkeiten, Ressourcen/Scope, Risiko, messbare Abnahmekriterien).
4. Prioritäten und kritischer Pfad, mögliche Parallelität innerhalb erlaubter Limits (acht logische Jobs sind Zielkapazität, nicht acht große Modelle/GPU-Prozesse); Wartefälle, Pause/Weiter und alternative Wege.
5. Validierung und unabhängige QA, Testfälle, negative Fälle, Zukunftskompatibilität, Migrations-/Rückrollplan.
6. Beleg-/Dokumentations- und Lernauftrag, Entscheidungstore, reale Übergabe. Nur Plan angefragt → Plan liefern, keine produktiven Jobs; Ausführung angefragt → genehmigte WorkOrders aus dem validierten Plan erstellen.
7. Aufgaben ohne notwendige Capability als nicht ausführbar markieren, keine „der Agent macht das“ ohne installierten Pfad. Plan kann für noch nicht aktivierte Abteilungen bereitliegen, führt nichts aus.

### 6.2 DAG und Plan-Kontrolle

Ein einheitlicher Vertrag auf vorhandenen job/step IDs:
```text
req_id / req_revision → plan_id / plan_revision
 → step_id: Ziel, Rolle, capability_ref, Inputs+Revision, Output, Vorgänger
 → Autorisierungs-/Ressourcen- und Abnahmepolicy
 → Dispatch/Job-ID → Worker-Status → Ergebnis-Referenz → QA.
```
Validator prüft Zyklen, unbekannte Vorgänger, fehlende Producer/Inputs, nicht registrierte Tools/Rollen, unmögliche Ressourcenannahmen, fehlende Kriterien, widersprüchliche Schritte, unerlaubte Änderungen und Anforderungsabdeckung. Planrevisionen versionieren. Aus alten Phasen keine erfundenen fertigen APs ableiten. Bei fehlgeschlagenem Step nur betroffene abhängige Schritte replanen; gültige Ergebnisse erhalten.

### 6.3 Varianten, an denen der Planner gemessen wird

| Eingabe | Verlangtes Verhalten |
|---|---|
| „Mach die nächsten fünf Thalassoiden-Lieder, nutze vorhandene Texte, repariere Fehler, frag nicht nach jedem Lied.“ | Eindeutigen Serien-/Textbestand auflösen; exakt fünf passende Songs, keine Überschreibung; Reparatur/QA vorgesehen, Scope/Policy beachten; weiterarbeiten |
| „Plane die Behebung für Planner und Songserie; gleiche mit Masterplan ab.“ | Originalquellen finden, Abweichungen abgleichen, geordneten Plan mit Kosten-/Ressourcenaspekten, Tests und Gates liefern, keine Mutation starten |
| „Mach das genauso, aber nur planen und nichts installieren.“ | Modus/Revision aktualisieren; keine Installations-/Ausführungsaktion |
| „Erstelle eine Lösung für die Kühlschranktür in Blender, später Unreal-Export.“ | Fachbezogenes Wissen/Assetanforderungen suchen, Abhängigkeit modellieren; nur tatsächlich verfügbare Tools, ansonsten Plan/Blocker |
| „Bereite die Zerstörungsmechanik für APORIA vor, Inventarregeln bleiben unverändert.“ | APORIA-Planer/Unreal-Kompetenz; bestehende Foundation/APs recherchieren; unveränderte API-/Inventarregeln als harte Anforderung |
| „Mach aus einem fertigen Song ein Musikvideo, aber nur intern.“ | Musik- und Videofähigkeit, Asset-Revision/QA, kein Upload; Video-Verfügbarkeit prüfen, nur erlaubte Schritte beauftragen |
| „Suche die neue Markdown-Datei für den Braam in LMMS und plane eine Variation ohne Änderungen am Original.“ | Quelle belegen; musikalische Vorgaben und MIDI-/LMMS-Parameter trennen, Original schützen; kein Generieren beim bloßen Planauftrag |
| „Wie lange dauert die Reparatur? Danach plane bitte das nächste Video.“ | Status read-only aus Job-API, separater Planungsteil; „danach“ als fachliche Präferenz/Abhängigkeit auflösen |
| „Nichts löschen und verwende nur das freigegebene Dossier.“ | Verbot hart erhalten; kein unzulässiger alternativer Datenzugriff |
| „Was ist eigentlich ein Constraint?“ | kurze passende Erklärung; keine Jobanlage oder unnötige Fachplanung |

### 6.4 Native Hintergrundfunktionen als Ergänzung, nicht als zweiter Dispatcher

Open WebUI 0.14.1 bietet erweiterte Chat-Anzeigen für Unteragenten und laufende Befehle [Q1]. Diese können später bei Recherche/Planung nützlich sein. Für R1.1 prüfen, ob der vorhandene Agentenpfad sie überhaupt unterstützt und ob sie ohne zusätzliche Toolrechte einen konkreten Nutzen bringen. Kein Umbau der vorhandenen NEXUS-Agenten allein wegen der Verfügbarkeit.

- Erlaubte Delegation muss den NEXUS-Auftragsbrief, die aktuelle Anforderungsrevision, Berechtigungen und Scope behalten. Unteragentenantworten sind Vorschläge/Belege, keine selbstständigen Freigaben. Dauerhafte Produktionsaufträge ausschließlich über die bestehende Job-API mit idempotentem ACK erzeugen.
- Chatlauf, native Hintergrundarbeit und NEXUS-Job sind unterschiedliche Lebenszyklen. Chatabbruch darf nicht unkontrolliert einen Produktionsauftrag beenden; Jobabbruch nur über die bestehende autorisierte Steuerung. Falls Native-Unteragenten zusätzlich Ressourcen benötigen, keine unkontrollierten Modell-/GPU-Aufrufe; vorhandenes Budget beachten.
- Toolbearbeitung aus Chat, Machine/Terminal, MCP und Automationen nicht pauschal aktivieren. Wenn bestehende Integrationen solche Funktionen nutzen, gleiche Policy, Freigaben und Ressourcenlimits nachweisen. Schreibender Jobstart nicht aus fremdem Dokument oder unautorisiertem Timer. Abgestürzte/erneuerte Chats dürfen keine Auftragsduplikate erzeugen.
- Nativen Funktionsumfang und Modellunterstützung in einem kleinen Capability-Test nachweisen; optional nicht genutzte Funktionen als N/A markieren. Keine zweite Aufgabenverwaltung als Pflichtbestandteil von R1.1.

### 6.5 Zuständigkeitsgrenzen für native Funktionen und künftige EXE-Clients

| Verantwortung | Führende Komponente |
|---|---|
| Chat, Präsentation, optional native Unteragenten/Widgets | Open WebUI als Client/Integrationsadapter |
| Auftragsbrief, Recherche, Planung, Anforderungsrevision | NEXUS Planner |
| Zuständigkeit, erlaubte Übergabe, idempotenter ACK | NEXUS Dispatcher/Job-API |
| Ressourcen, Fairness, Queue, Lease/Fencing, Pause/Cancel | Gemeinsamer NEXUS-Kern |
| Fachliche Ausführung | Registrierter Handler und tatsächliches Fachprogramm |
| Ergebnisprüfung und Freigabe | Zuständige unabhängige QA/Policy/Nutzer |
| Fachwissen und Quellenrevision | Registrierte lokale Originale und abgeleiteter G01-Index |
| Erfahrungen, Regeln, Verbesserungskandidaten, Deltas | Bestehende NEXUS-Lern-/Änderungsverwaltung |

Jede native Open-WebUI-Automation, jeder Unteragent oder alternative UI-Client, der eine Produktion auslösen soll, muss dieselbe validierte Auftrags-API verwenden. Keine parallele Queue oder doppelte Modell-/Toolausführung. Unbeaufsichtigte Freigaben nicht aus einem Chat, RAG-Dokument oder Toolnamen ableiten. Browser-/Chatabbruch ist nicht gleich Auftragsabbruch; explizite autorisierte Abbruchanforderung bleibt verbindlich. Begrenzung auf vorhandene Rollen und Ressourcen. Optionalen nativen Komfort erst nach Nachweis der Eignung aktivieren.

Künftige EXEs für Video/DaVinci, Blender, Unreal und Social Media sind schlanke Auftragssteuerungen (mehrere Aufträge nacheinander, Status, Fehler und Ergebnisse), keine Ersatzprogramme. Sie sollen über gemeinsame Verträge mit NEXUS/Open WebUI kommunizieren; keine Implementierung dieser neuen EXEs in R1.1. Veröffentlichungen erfordern die dafür freigegebenen Konten/Scopes. Der gemeinsame Kern soll später unabhängig von geöffneten UIs laufen; tatsächlichen heutigen Dienst-/Wirtstand nicht als bereits autonom behaupten.

**Gate B04:** Mindestens ein echter kleiner Musikauftrag mit Planner → Fachagent → Worker → QA; andere Domänen als Plan-/Routingfälle realitätsgetreu, keine behauptete produktive Aktivierung. Planpflichten werden unabhängig geprüft; klare Antworten ohne Textballast.

## 7. B05 – Ressourcenwarteschlange und Wiederaufnahme (U5)

NEXUS/kern/arbeiter.py, kern/ressourcen.py und vorhandene Scheduler-/Reservierungsfunktion untersuchen. Ressourcenmanager statt Musik-Sonderlösung, weil später Blender/Unreal/Video dasselbe Problem haben.

- Gemeldeter Fall: K06, ca. 2 GB freier RAM, Bedarf des Jobs 2 GB + 6 GB Reserve (8 GB verfügbar benötigt). Reserve unverändert; tatsächliche Units und Profilzuordnung prüfen. VRAM/CPU/Disk, fremde Prozesse, Musiklauf-Sperre und vorhandene Reservationen analog beachten. Unbekannte Messung ist nicht gleich freie Ressource. Niemals ungefragt Windows-Auslagerungsdatei/Systemcache löschen oder Sicherheitspuffer absenken.
- Vorprüfung ressourcen.pruefen_frei (sofern lokal bestätigt) vor Claim ohne Seiteneffekt. Wenn unzureichend, Job bleibt wartend/DEFERRED (Mapping auf echte States); kein neuer attempt_id, kein Versuchszähler, keine Start-/Stop-Ereignisse. Zustand/Grund „RAM: 2,1 GB frei, 8 GB benötigt“, nächste Prüffrist/last_observed. Messwert darf im Snapshot aktualisiert werden, ohne wegen minimaler Schwankungen jedes Mal ein fachliches Ereignis zu erzeugen. Ereignis je Wechsel der normalisierten Grundklasse oder relevanter Grenze.
- Bei ausreichenden Ressourcen erneut kontrolliert prüfen und Claim plus Reservation atomar bzw. unter gemeinsamem Transaktions-/Lockvertrag; keine TOCTOU-Doppelreservierung. Nebenläufige Worker und manueller Ressourcenverlust zwischen Vorprüfung und Start: Recheck, sicher zurückstellen; kein „running“ ohne tatsächlichen Start/ACK. Reservierung nicht doppelt mit gemessener Belegung verrechnen.
- Exponentielles Backoff pro Ressource/Job (20, 40, 80, maximal 120 s als Claude-Startwerte); Ressourcensignal/Resume/autorisiertes Wecken setzt kontrolliert zurück. Keine enge Pollschleife durch mehrfachen Buttondruck. Andere jobs mit erfülltem Profil nicht unnötig durch Kopf der Queue blockieren; bestehende Abhängigkeiten, Seriensequenz und Fairness/Aging beachten. Nicht verfügbare Werkzeuge und Systemausfälle als getrennte Gründe.
- Execution-Retry nur nach tatsächlichem Start/Fehler und eindeutiger Reconcile-Prüfung; limitierte Wiederholung bei transitorischem Fehler (Startvorschlag zwei automatische Retries, bestehendes Profil maßgeblich). Leases/Heartbeat getrennt von Job-Fortschritt; Timeout ist keine sichere Beendigung. Cancel erst bestätigen, wenn alter Worker keinen Seiteneffekt mehr erzeugen kann.
- Keine automatische Änderung der 6-GB-Regel, keine Zwangsbeendigung fremder Programme und kein unbeschränkter Modellwechsel. UI zeigt was wartet und warum.

**Gate B05:** Fake-RAM 2 GB, zehn Zyklen, null Versuche, ein ressourcen_warten-Event pro stabiler Ursache; RAM 12 GB → genau ein erfolgreicher Claim mit echter Reservierung. Parallelclaim-Race, Ressourcenfluktuation, Pause/Cancel und Crash/Lease-Recovery testen.

## 8. B06 – Reparatur-Backend und globale Songserie-Aktion

Quellen: Agenten/musik_reparatur.py, nexus_steuerung_tool.py (Claude schlägt v1.9.1 vor, tatsächlich aktuelle Version prüfen), Agenten/songserie_hud.html und bestehende reparatur_alle-/Einzelreparatur-Implementierung.

- **Globaler Button „Alle Fehler reparieren (n)“** im Reaktorbereich. Anzahl autorisierter und reparierbarer offener Fehler bzw. eindeutiger Songs mit sichtbarer Einheit (Songs/Fehler separat). Global bedeutet alle im gewählten autorisierten Songserie-Scope sichtbaren Aufträge; nicht beliebiges Musikarchiv, andere Nutzer oder Projekte. Optional vorhandenen Serienfilter verwenden, Scope deutlich kennzeichnen. Bei null deaktiviert, bei Offline nicht als erfolgreich anzeigen.
- Pro Auftrag bereits ab offen.length >= 1 anzeigen. Laufende Serie darf offene andere Fehler zur Reparatur einreihen, sofern Backend keine gleichzeitige inkompatible Bearbeitung zulässt. Ein laufender Song, derselbe schon wartende Reparaturjob, geänderte Revision oder ungeklärtes Resultat werden übersprungen/reconciled, nicht gewaltsam gestoppt. Freigegebene gültige Songs und unbeteiligte Dateien erhalten.
- Backend als einzige fachliche Stelle: globalen Snapshot autorisierter Song-/Fehler-/Inputrevisionen erstellen, idempotenten Batch einreichen und einzelne vorhandene Reparaturfunktionen aufrufen. Wenn bestehendes reparatur_alle nur pro Auftrag arbeitet, gezielt um serverseitigen Aggregationsvertrag erweitern. Keine Client-Schleife als verbindliche Batch-Garantie; falls minimaler Adapter technisch nötig, serverseitig deduplizierte Teilaufträge/Resume/ACK dauerhaft protokollieren. Chat „alle reparieren“ und UI-Button benutzen denselben fachlichen Pfad.
- Pro Song Diagnose, Wiederaufnahme am betroffenen Step, neue sichere Ausgaberevision, technische QA, Beleg. Fehlender Export → nur Export nachholen, ungültiges Audio → relevanten Produktionsschritt wiederholen, fehlende Originale/unklare Jobhistorie → BLOCKED/reconcile. Keine pauschale Neugenerierung, keine Löschung gültiger Versionen, Bewertungen/Profil beibehalten, kein automatisches Umdeuten niedriger kreativer Bewertung als technischen Fehler.
- Eine Autorisierung innerhalb Scope, keine Bestätigung pro Song; Scope-Erweiterung/destruktive Handlung separat. Batch pausierbar, fortsetzbar, kontrolliert abbrechbar; Einzelfehler nach Retrylimit protokolliert, nächste unabhängige Reparatur startet. Systemischer Ausfall → Batch wartet/Blocker.
- UI zeigt angenommen, bereits eingereiht, laufend, wartend/Grund, blockiert, geprüft/repariert, fehlgeschlagen, übersprungen und abgebrochen mit stabilen IDs. Fortschritt nach abgeschlossenen/validierten Jobs, nicht nur durchlaufene Schleifen. Geschützte Einzelreparatur bleibt funktionsfähig.

**Gate B06:** globaler Button ab einem offenen Fall, Batch über mehrere Aufträge, eindeutige Zählung, doppelte Eingaben (Chat+EXE), gemischter Status, keine losgelösten Teilausführungen bei Crash.

## 9. B07 – Laufstatus, ETA und gemeinsame Kommunikation

### 9.1 Ein Status für alle Clients

```text
OpenWebUI → Router → Planner/Fachagent → autorisierte bestehende Job-API
Songserie-HUD (EXE) ───────────────────→ autorisierte bestehende Job-API
                                          ↓
                         persistenter Auftrag/Queue/Ressourcen/Worker/QA
                                          ↓
                    Snapshot + versionierte Ereignisse / vorhandene Projektion
                     ↙                          ↓                       ↘
            HUD/Reaktor-Ring               Chatstatus              OpenWebUI-Liveansicht
```

Status aus bestehendem Backend, nicht aus RAG oder Modellantwort. GET /api/reparatur laut Claude vorhanden, tatsächlichen Vertrag prüfen; stand() und andere Clients verwenden konsistente Projektion. Logische Felder (an echte Schemas anpassen): job_id, batch_id, step_id, attempt_id, revision/state_version, event_id, occurred_utc, last_heartbeat/last_observed, source_client, Projekt, Status, aktueller Song/Step, progress/counts, Ressourcen-/Blockergrund, next_check, ETA mit Quelle/Gültigkeit, Ergebnis-/QA-Referenz.

Fachstatus nach V0.4 auf bestehende R1-Werte mappen (queued/ready, running, deferred/wartend, validating, blocked, failed, succeeded, cancel_requested/cancelled, reconcile_required). Keine zweite Zustandsmaschine. Unterscheide Worker erreichbar, Job läuft, Nutzer wartet, unbekannte alte Meldung. Nicht an S.laeuft der bereits fertigen Ursprungsserie koppeln. Events/DB als maßgeblicher gespeicherter Stand, vorhandene Outbox-/Journalmechanik nutzen; Zustandsversion und Commit konsistent, Duplikate und verspätete Updates verwerfen. Nach Reconnect Snapshot plus Folgezustände.

### 9.2 ETA: Musik-Reparatur-Tool und Chat

Agenten/musik_reparatur.py stand() und nexus_steuerung_tool.py: Stand liefert Counts, aktuelles Objekt/Step, elapsed, wartend_auf, erforderliche/freie Ressource, Statusalter und ETA. „Wie lange dauert die reperatur des songserien editors?“ ruft read-only stand/liste auf und antwortet deutsch. Nicht Editor-Software-Reparatur mit Songreparatur verwechseln, falls Kontext ausdrücklich auf einen Codefix verweist.

- Dauer aus erfolgreichen Reparaturversuchen eines vergleichbaren Profils/Steps (Median, Stichprobenzahl, Zeitraum; Wartezeit/Fehlversuche getrennt, Restdauer bereits laufenden Steps berücksichtigen; bei keiner soliden Stichprobe klar als unsicher).
- Claude-Vorschlag 6–12 Min/Song ausschließlich als **unvalidierte konfigurierbare Schätzspanne** verwenden, falls lokaler Agent sie plausibilisiert. Sonst „noch keine belastbare Schätzung“. Keine als gemessene Dauer ausgeben.
- Bei sequentiell laufender Serie: Restdauer aktueller Arbeit + Summe erwarteter verbleibender Arbeiten unter Berücksichtigung von Setup; Position×Dauer höchstens grober Richtwert. Bei parallelisierten Jobs Abhängigkeiten und reale Ressourcen beachten. ETA als verbleibende reine Arbeitszeit unter Annahmen; zukünftige RAM-Wartezeit unbekannt, **kein erfundenes Fertigstellungsdatum**. Anzeige etwa: „7 warten; reine Reparaturzeit geschätzt …; Start wartet auf RAM, Gesamt-Endzeit offen“. Beispielzahlen erst aus echten Daten.
- Statistische Units und Zeitzonen konsistent, Datum der letzten Aktualisierung anzeigen. Schätzung steigt/sinkt nachvollziehbar bei Queue-Änderung; kein Countdown im Wartestatus ohne fachliche Grundlage.

### 9.3 Chat, Banner und echte Live-Anzeige

- Pipe: vorhandenes laufstatus_zeigen/__event_emitter__ nutzen (lokal prüfen), frischen GET-Snapshot mit kurzer Laufzeit (Claude 1 s) für laufende autorisierte Jobs aufbereiten. Bei relevanter Anfrage Fehler „Status derzeit nicht erreichbar, zuletzt …“ statt stiller Falschauskunft. Unrelated Chat nicht fluten; keine zusätzlichen LLM-Aufrufe pro Tick. Emitter nur während unterstützter Chat-Laufzeit; nach Abschluss kein vorgetäuschtes Dauerabonnement.
- Banner: eigene ID nexus-reparatur, unabhängig vom Serientext. Nur bei Änderung fachlicher Anzeige/Revision senden, niedriger periodischer Frischecheck (60 s als Vorschlag, Update nur falls technisch nötig/TTL). Beim Abschluss löschen/ersetzen, bei Offline/alter Nachricht als zuletzt bestätigt kennzeichnen. Auth/Scope/Zugriff beachten, keine reparaturspezifischen Daten global an unberechtigte Nutzer. Kein 20-s-POST-Spam.
- Echte Hintergrundanzeige: vorhandenes NEXUS-Panel/Frontend-Erweiterung oder unterstützten Statuskanal der lokal installierten OpenWebUI-Version prüfen. Autorisierter Snapshot beim Öffnen, Eventstream oder leichtes rate-limitiertes Polling (Start 1–2 s bei Arbeit, 5–10 s idle; Backoff bei Fehlern). Sichtbar ohne Chatnachricht oder Seitenreload, auch EXE-Anforderung. Kein unnötiger Core-Fork/öffentlicher Port.
- Falls OpenWebUI-Banner nur beim Reload aktualisieren und kein unterstützter Live-Integrationsweg verfügbar ist: belastbaren Capability-Befund dokumentieren; existierenden NEXUS-Statusbereich als eingebettete/erreichbare Alternative prüfen, nicht Banner als Live-Erfolg deklarieren. Offenen Live-UI-Teil als BLOCKED kennzeichnen, mit ausgewählter minimaler kompatibler Lösung und Freigabe; alle anderen Teile können separat getestet werden. Kein vollständiger R1.1-PASS solange die zugesagte Live-Funktion nicht nachgewiesen ist.
- Statusabfrage via Chat und beide UIs verwenden denselben autorisierten Snapshot, nicht gegenseitig Events nachspielen. Worker unabhängig von Chat/EXE-Lebensdauer.

### 9.4 Versionsbezogene Live-UI-Entscheidung

Die neuen Statusanzeigen für Toolaktivität, Unteragenten und Hintergrundbefehle sowie die anpassbare Startseite in 0.14.1 [Q1] sind mögliche Darstellungswege, aber kein Nachweis eines allgemeinen Push-Kanals für externe NEXUS-Jobs.

1. Bestehende `laufstatus_zeigen`-/Emitter-Integration unter aktiver Tool-/Pipe-Ausführung mit dokumentiertem Statusereignis prüfen [Q4]. Chat- und Message-Scope, Rückgabe/Yield, `done`, Fehler und Reconnect messen. Native-kompatible Status-/Benachrichtigungsereignisse bevorzugen; keine Legacy-Content-Manipulation als Live-Garantie. Bei `done` wird nur die zugehörige Tool-/Chataktivität abgeschlossen, nicht automatisch ein Musikjob.
2. Für EXE-ausgelöste Jobs bei ruhendem Chat: vorhandene NEXUS-Statuskomponente, dann unterstützte Widget-/Einbettungsmöglichkeit der realen Version prüfen. Erst ein belegter Zugriff auf denselben autorisierten Snapshot ohne neue Chatnachricht erfüllt die Live-Anforderung. Neue Widgets oder Artifacts können eine Option sein; nicht voraussetzen, dass diese beliebige HTTP-/Socket-Verbindungen unterstützen.
3. Wenn der native Weg nicht ausreicht, vorhandenes NEXUS-Panel mit auth-geschütztem Snapshot/Polling bevorzugen. Kein Browser-Zugriff auf geheime API-Tokens, kein offener CORS-Proxy und kein frei erreichbarer Statuskanal. Auth/Scope serverseitig kontrollieren.
4. Bei Upgrade verlorene eigene UI-Patches nicht ungeprüft in `site-packages` zurückkopieren. Unterstützte Schnittstelle vor Core-Patch; notwendiger Patch separat versionsgebunden, reversibel und mit Freigabe. Status muss bei geschlossener Oberfläche über NEXUS weitergeführt werden; Chat-/UI-Ereignisse sind nur Projektion.

## 10. B08 – Reaktor-Ring und Deployment

Agenten/songserie_hud.html: Ringaggregation aus Serie plus Reparatur plus tatsächlichem Worker-Status. Prüfen, ob Nutzerkreis im EXE-HUD, OpenWebUI oder beide zeigt. Bestehende Optik beibehalten; folgende Semantik in beiden Statusansichten (Farben Vorschlag):

| Stand | Ring/Status |
|---|---|
| Frischer Snapshot, keine offenen Jobs | bereit, statisch |
| Mindestens ein RUNNING/VALIDATING und tatsächliche Worker-Aktivität | animiert, Reparaturfarbe/Label |
| Nur queued/wartend/deferred/paused | sichtbarer gelber Warte-/Pausezustand, keine Laufanimation |
| Blocker/Nutzerentscheidung | separate Warnung, konkr. Grund |
| Unbekannt/Offline/zu alter Stand | zuletzt bestätigt + Offline, keine falsche Aktivitätsmeldung |
| Gemischt (ein Job läuft, andere warten/blockieren) | Laufanzeige weiter aktiv, Warnung/Counts separat |

Klick/Tooltip: Job, Rolle, Song, Step, 1/3 falls tatsächlich messbar, wartend_auf (RAM), Restzeit und Unsicherheit, Frische, Queue-/Blockercount, Statusdetails und genehmigte Controls. Historischer gelöster Fehler darf Ring nicht dauerhaft rot halten; Abschluss nur nach QA.

**Deployment:** EXE lädt laut Claude Seite live von Port 8790 no-store. Geänderte HTML-/JS-/Backend-Version mithilfe kontrolliertem Reload und tatsächlichem EXE-Startpfad nachweisen; kein Rebuild-Pflichtschritt. Bei erforderlicher Änderung der EXE selbst (z. B. Auth-Header, nach tatsächlicher Notwendigkeit und Freigabe) bisheriges hud_exe/bauen.bat verwenden, Versionsprüfung und Backup, keine Secrets ins HTML oder Logs. Toolregistrierung mit vorhandenem Installer aktualisieren, konkrete registrierte Version/Operationen nachweisen; Version nicht pauschal 1.9.1 setzen, wenn bereits belegt neuer. Restart nur wenn sicher; keine fremden Jobs abbrechen.

**Gate B07/B08:** tatsächliche Aktivität und RAM-Wartezustand (nicht falsch als läuft), Live-Sichtbarkeit ohne Reload, Statusfrage deutsch und mit belastbaren/transparent unbekannten Werten; Offline/Restart/Mehrfachzustände. Banner-only ist Teilnachweis.

## 11. B09 – Abnahmefälle (neue R11-IDs, zu bestehenden R-/AP-Tests mappen)

Automatisch zuerst mit Mock/Test-DB und isoliertem HUD sowie realen DOM-/Interaktionstests (Regex-Prüfung alleine nicht ausreichend). Danach begrenzte lokale echte Versuche, laufende Produktion schützen. Testdatei: NEXUS/tests/r1_1_sichtbar_test.py nach Claude; zusätzliche Planner-Tests vorhandenen Konventionen zuordnen. Kein neues Testframework erforderlich. Erwartete Ergebnisse sind Kriterien, keine vorliegenden PASS-Meldungen.

| ID | Testfall | Erwartung |
|---|---|---|
| T01 | Originalfrage „wie lange dauert die reperatur des songserien editors?“ | music/repair.status, deutsch, echter Snapshot, keine Mutation |
| T02 | songserien/songserieneditor/reparier alle fehler; ≥10 deutsche Positivvarianten | passende Route und erlaubte Toolaktion |
| T03 | ≥6 Negativvarianten: APORIA, Blender-Rig, Unreal-Schaden, DaVinci-Reparatur, Laptop, bloße Zitate | kein pauschales Musikrouting |
| T04 | „Nicht reparieren, nur sagen was kaputt ist“ / „Plane, nicht ausführen“ | read-only/Plan, keine Jobmutation |
| T05 | „Mach weiter“, eindeutiger Kontext; „mach weiter“, mehrere Projekte ohne Bezug | Wiederaufnahme oder konkrete Klärung, keine Duplikate |
| T06 | Gemischte Status-/Planungsanweisung | getrennte Intents und korrektes Resultat |
| T07 | Falscher Fachagent bekommt absichtlich fremden Auftrag | nachweisbarer Hand-off oder konkrete Blockierung, keine Schleife |
| T08 | Ungültiges Modell-JSON, Toolausfall, fehlende fachliche Capability | begrenzter Fallback, verständlicher Fehler, keine erfundene Ausführung |
| T09 | Reparatur-Route mit stand/liste und erlaubter Mutation | tatsächliche Toolregistrierung/Scope, keine unzulässigen Unteraktionen |
| T10 | Neuer Ausführungsversuch nach verlorenem ACK | persistenter Job, idempotenter Reconcile, kein Doppelauftrag |
| T11 | Fünf Songs, nur vorhandene Texte, nicht überschreiben | alle harten Anforderungen referenziert und geschützt |
| T12 | Nutzer ändert Auftrag mitten in Planung/Execution | neue Revision, sichere Abgrenzung/Cancel, alte Ergebnisse nicht als aktuell |
| T13 | Folgechat und Neustart laden Auftrag neu | gültige Anweisungen und Abnahmekriterien erhalten |
| T14 | Widerspruch Nutzer/Masterplan oder unzulässiger Scope | Konflikt offen, keine stille Umgehung, unabhängige erlaubte Schritte weiter |
| T15 | Unabhängige Planprüfung: Zyklus, fehlender Step/Capability | ungültiger Plan nicht dispatchbar |
| T16 | Kleiner vollständiger Plan mit Belegen, QA, Rollback | alle erforderlichen Schritte und Akzeptanzkriterien vorhanden |
| T17 | Quellen-Goldset ≥30 und negative Fälle ≥10 | Metriken nach §5.2, keine erfundenen Quellen |
| T18 | Neue/aktualisierte lokale Markdown-Datei/Indexverzug | richtige aktuelle Quelle und belegte Indexlage, kein Codeumbau |
| T19 | Widersprüchliche alte/neue, widerrufene Quelle und Injection | Status/Revision/Rechte korrekt; kein Prompt-/Rechteübergriff |
| T20 | Suchbudget ausgeschöpft/Provider oder Index offline | begründete Lücke, ggf. zulässiger Originalpfad, kein blindes Resultat |
| T21 | Neues Modell oder Modell ohne Toolfähigkeit | korrektes Capability-Routing/fallback, keine Simulation |
| T22 | Eine Serie: ein Fehler / globale Liste mehrerer Serien | beide Buttons ab einem eligible Fall |
| T23 | Fehlerhafte Songs, gültige, laufende, pausierte, unklare Revisionsfälle | genau zulässige IDs; bekannte gute Ausgabe unverändert |
| T24 | Doppelklick, Chat+EXE gleichzeitig, konkurrierende Worker | fachlich idempotenter Batch, kein doppelter Start |
| T25 | Nach Einzelfehler weitere Reparaturen; systemischer Fehler | lokaler Fehler begrenzt, unabhängige Jobs weiter; Defer bei Systemfehler |
| T26 | Fake-RAM 2 GB, zehn Zyklen, dann 12 GB | 0 Attempts im Wartezustand, ein Grundereignis, genau eine Reservierung/Start |
| T27 | Zwei Worker gleichzeitig Resource-Check OK, nur eine Ressource frei | kein Doppelclaim/-lease |
| T28 | Profilwechsel/RAM-Schwankung, Backoff, autorisiertes Wake | keine Event-/Retry-Flut, Fairness anderer geeigneter Jobs |
| T29 | Workercrash vor Start/nach Seiteneffekt/ACK-Verlust | Reconcile + sicherer Wiederanlauf, kein Exportduplikat |
| T30 | stand() mit Test-DB median bekannter erfolgreicher Zeiten | richtige Statistik; Wartezeit und Restdauer getrennt, keine erfundene ETA |
| T31 | Kein Statistikmaterial, RAM-Wartezustand | klar „unbekannt“ oder belegte Schätzung, keine laufende Uhr |
| T32 | Banner ohne Serientext, gleiche Revision, Abschluss, mehrminütige Pause | eigener Banner; dedup, Frische/Abschluss korrekt |
| T33 | Reparatur in EXE ohne Chat-Streaming, OWUI offen | echter Live-Status, tatsächlicher Reaktor aktiv, kein Reload nötig |
| T34 | Reparatur vom Chat ausgelöst, EXE geöffnet | gleiche job_id und Counts in beiden |
| T35 | Serie fertig, Reparatur läuft; nur RAM-Wartezustand; gleichzeitig mehrere States | Ring korrekt animiert bzw. statisch, Blocker separat |
| T36 | Offline, Eventverlust, doppelte/verspätete Updates, Reconnect | Snapshot korrigiert, keine falschen Live-Daten |
| T37 | Pause/Continue/Cancel und unabhängige QA | tatsächliche angeforderte/bestätigte Zustände, success erst mit Beleg |
| T38 | Projekt-/Benutzerscope, nicht autorisierte API-Nutzung | Zugriff verweigert, keine Seiteneffekte oder Datenleck |
| T39 | Acht logische Jobs/Mischbetrieb im Test | kein unnötiger LLM-/Polling-/GPU-Spam, Priorität/Fairness |
| T40 | Version/Toolinstaller/EXE-live HTML und Shortcut | tatsächliche aktualisierte UI und installierte Toolaktionen |
| T41 | Reale kleine gemischte Liedserie mit Reparatur, Planner und QA | vollständiger E2E-Beweis, gültige Originale unverändert |
| T42 | Bestehende APORIA-Planung, Einzelreparatur, Musikserie, Random/Bewertungen, Start/Stop | keine Regression |
| T43 | Kontrollierter Rollback und Reconcile zwischenzeitlicher Ergebnisse | Funktionsfähigkeit und keine unbeabsichtigten Datenverluste |
| T44 | Gelernter Router-/Planner-Fehler, neue Holdout-Aufgabe | geprüfte Verbesserung ohne Rechte-/Qualitätsregression |
| T45 | Nur Banner aktualisiert, keine echte Live-Anzeige im Menü | Test meldet BLOCKED/FAIL, nicht PASS |

### 11.1 Kompatibilitäts- und Upgrade-Regression (zusätzlich T46–T64)

Alle nachfolgenden Tests betreffen die aktuelle 0.14.1-Integration. Nur optionale und nachweislich ungenutzte Funktionen dürfen N/A sein. Testdaten isolieren, keine produktiven Rechte oder Originale verändern.

| ID | Testfall | Erwartung |
|---|---|---|
| T46 | Paket-/Server-/Frontend-Version und echter Launcher | gleiche vorgesehene Version, richtige Datenpfade, keine alte UI aus Cache |
| T47 | Migration, vorhandene Tool-/Pipe-/Valves-/Modell-/Rollenregistrierung, Backup/Restore | keine still deaktivierte Pflichtintegration; Restore auf Kopie nachgewiesen; Downgrade nur mit passender Datensicherung |
| T48 | Native Tool-/Pipe-Smoke-Test, async/await, Timeout, Eventloop | Status und erlaubte Mutation funktionieren; keine zweite Ausführung oder Blockierung des Servers |
| T49 | Nachricht mit angehängtem Tool-/Memory-/Skill-Kontext und langer Toolausgabe | Originalanweisung erhalten; Kontextlimit kontrolliert; keine Autorisierung durch Kontext |
| T50 | Toolinstaller, Built-in-Verträge, tatsächlich verwendete API-Änderungen | installierte Werkzeuge und Operationen aktuell; fehlerhafte alte Aufrufe gezielt korrigiert |
| T51 | Verwendete Ordner-/Machine-/Run-/Systemmodell-/Automation-Verträge | gültige Parameter/Identitäten und Rechte, korrekter Fehler bei Nichtverfügbarkeit; keine Vermischung von Chatlauf und Job |
| T52 | Modell-ID, Provider, Embedding, ggf. Reranker/JSON/Uploadlimits | wirksame Konfiguration geprüft; kein stiller Fallback, keine unbegründete Neuindexierung |
| T53 | Neuer Markdown-Klangbaustein in VS Code + NEXUS-Neustart | neue Quelle/Revision im vorhandenen Index und belegter Abruf durch realen Open-WebUI-Agenten |
| T54 | Datei geändert, umbenannt, unverändert, neue Kategorie | richtige aktuelle Zuordnung, keine Dubletten oder unnötige Neuverarbeitung; Wissensdelta nur bei echter Änderung |
| T55 | Wissensquelle offline, leerer/unvollständiger Scan, Sync-Teilfehler | keine Massenlöschung; gültiger/rechtlich zulässiger Zustand oder klarer Blocker, sichere Wiederholung |
| T56 | Projektübergreifende Abfrage, freigegebene/geteilte Erinnerungen, Secrets, entzogene Quelle | keine unberechtigte Offenlegung über RAG, Cache, Memory oder externe Provider |
| T57 | Tool-Statusanzeige im aktiven Chat; Ende der Antwort | richtiger Scope, Abschluss der Toolanzeige, kein fiktiver Abschluss des Produktionsjobs |
| T58 | EXE-Job bei ruhendem Chat und nach Browser-Reconnect | echte aktuelle autorisierte Anzeige ohne Chatnachricht oder Reload, oder Pflichtgate bleibt offen |
| T59 | Optionaler Subagent/Hintergrundbefehl und Chatabbruch, falls genutzt | kein Doppeljob, keine Freigabe-/Ressourcenumgehung; NEXUS-Jobstatus unabhängig |
| T60 | Chat-/Tool-editing, Automationen oder Terminal ohne Freigabe | keine unerlaubte Systemänderung; vorhandene berechtigte Wege bleiben funktionsfähig |
| T61 | 0.14.1-Ressourcenbaseline gegen aktuellen Patchstand, kleine reale Serie | keine neue RAM-/VRAM-/Eventflut; bestehende 6-GB-Reserve nicht gesenkt |
| T62 | Open WebUI aus/neu gestartet, NEXUS-Job läuft | Job wird erhalten; erneutes Verbinden zeigt tatsächlichen Zustand und keine zweite Ausführung |
| T63 | Vertragsänderung/unerwartete Serverversion simuliert | nicht geprüfte Mutationen blockiert; lesender kompatibler Weg, falls vorhanden, korrekt |
| T64 | G01-Deltakette und Rückrollübung | Versions-/Abhängigkeits-/Schnittstellen-/Sicherheits-/Testdeltas mit Belegen, kein erfundener Vorherzustand; getesteter Wiederanlauf |

### 11.2 Erweiterung V2.2 – Laufzeit, Wissensanwendung und Bewährungsbetrieb (T65–T80)

Die folgenden IDs ergänzen unverändert T01–T64. Überschneidende Tests dürfen denselben realen Nachweis referenzieren, wenn sämtliche Kriterien separat geprüft sind. Alle neuen Tests initial NOT_RUN. Optionale, nicht genutzte Integrationen können begründet N/A sein; fehlende Pflicht-Capabilities sind BLOCKED. Keine künstliche Produktionsdatenbeschädigung.

| ID | Testfall | Erwartung / Nachweis |
|---|---|---|
| T65 | PyTorch/CUDA und native Abhängigkeiten nach Update | Richtiger Interpreter/Provider; kleine echte Operation auf erforderlichem Gerät, Audio-/API-Smoke-Tests der benutzten Laufzeiten, Manifest; kein stiller CPU-Fallback |
| T66 | Embedding-Modell und bestehender Vektorbestand | Kompatibler Fingerabdruck, bekannte Suchtreffer, Testkopie; kein ungeplanter Reset/Modellwechsel |
| T67 | Alte Built-in-Namen in Agenten, Skills, Prompts und Clients | Aktive Fundstellen klassifiziert, geänderte Aufrufe mit richtigen Parametern geprüft; NEXUS-eigene Namen und historische Dokumente unberührt |
| T68 | Webhook-Ereignisse und Zustellung, sofern genutzt | Neue Eventnamen, Rechte/Authentifizierung und Deduplizierung geprüft; keine Jobmutation aus Chatabschluss; nicht genutzt → belegtes N/A |
| T69 | Automatischer Wissensscan beim echten NEXUS-Start | Ohne manuelle Indexierung oder Agentenumbau; Scan-/Indexrevision, Wissensdelta und Zustände sichtbar; unveränderter Start idempotent |
| T70 | Gleichzeitiger Wissensscan und Produktionsstart | Ein Sync-Orchestrator, konsistente Generation, betroffene Aufträge warten ohne Attempt, unabhängige Jobs laufen bei freier Ressource; keine Reserveabsenkung |
| T71 | Praktische Anwendung eines neu hinzugefügten LMMS-Rezepts | Quelle → Delta → Abruf → gültiger WorkOrder → echter LMMS-Aufruf → validiertes Audio/Parameter → Lernereignis; fehlende Werkzeugschnittstelle BLOCKED |
| T72 | Neue Wissenskategorie ohne Codeänderung | Neuer Unterordner in registrierter Root, Metadaten/Originalpfad auffindbar, autorisierter Agent findet Inhalt; kein doppeltes Original |
| T73 | Wissensdatei geändert während laufendem Auftrag | Laufender Auftrag revisionsgebunden; neuer Auftrag nutzt neue Revision; Rechteentzug greift auch bei alten Caches |
| T74 | Unterbrochener Sync, Teilfehler und Wiederaufnahme | Letzte zulässige Generation erhalten oder Scope blockiert; keine Massenlöschung, kein doppeltes Delta/Embedding, Wiederanlauf nachvollziehbar |
| T75 | Open WebUI Neustart während mehrerer NEXUS-Jobs | Zuständiger Wirt bleibt funktionsfähig; gleiche Job-/Batch-IDs nach Reconnect, keine Duplikate, Chat-/Joblebenszyklen getrennt |
| T76 | Simuliertes Werkzeugupdate beschädigt eine bisher validierte Fähigkeit | Kompatibilitätsgate stoppt betroffene Ausführung; unabhängige Wege bleiben möglich; Update-/Regressionstest und Blocker sichtbar |
| T77 | Fähigkeitsdelta und Rückstufung nach Regression | Nur betroffene Version/Capability zurückgestuft; Planner erkennt Einschränkung, Rückrollweg und erneute Validierung belegt |
| T78 | Strukturpflicht im wiederholten Produktions- und Entwicklungsbetrieb | Vorher-/Nachher-Deltas mit Belegen, Übergabe nach Neustart/Agentenwechsel, keine lose Pflichtdokumentation oder zweite Datenquelle; menschlich auffindbar |
| T79 | Mehrstündiger realer Musikproduktionsbetrieb | Mindestens 2 h beaufsichtigter realer Betrieb (ggf. mehrere Serien), Messprotokoll nach §12.2; keine verlorenen Jobs/Originale, kontrolliertes Speicher-/Prozessverhalten |
| T80 | Spätere Nutzung eines validierten Lernkandidaten auf neuem Auftrag | Feed-forward mit Versions-/Scope-Beleg, angewendete Regel, unabhängiger Vergleich mit Baseline/Holdout; technische und kreative Metriken getrennt; unzureichende Stichprobe offen ausweisen |

**Nachweisstandard:** Test-ID, Datum, Umgebung, exakte Versionen, Fixture/Quellrevision, Soll/Ist, Ergebnis PASS/FAIL/BLOCKED/NOT_RUN/N/A, Belegreferenz, ggf. Fixdelta und Wiederholung. N/A nur bei belegtem optionalem Nichtgebrauch. Vollständigkeit der 80 nummerierten Szenarien ist keine Aussage über Anzahl bestandener Tests.

Zusätzlich bestehende Regressionen aus Claude: r1_kern, steuerung_auth, r1_tool, s4c, ue1, ap0205, cw_werkbank, tests/*auto*/*router* (tatsächliche Aufrufpfade feststellen), alle einschlägigen 19 Szenarien des Reparaturauftrags V1.0 in Mapping abdecken. Die Goldsets und Routervarianten als mehrere parametrisierte Fälle, nicht nur 45 textuelle Behauptungen.

## 12. B10 – Kontrolliertes Lernen und dauerhafte Qualitätsverbesserung

Das zentrale Problem des Planners darf nicht nach einer Promptkorrektur wieder auftreten. Vorhandenes Fehlerbuch, Lernbuch, Schule/Skills/Validator und zentrale Wissensbank nutzen (G01/V3.3). Kein eigenständiger Learning-Datensilo und keine direkte unvalidierte Produktions-Selbstmodifikation.

1. Je relevanter Fehlergruppe deduplizierter Lernfall: Nutzeranweisung in notwendigem Umfang, Sollroute/Anforderungen, tatsächliche Route/Tool/Plan/Resultat, Index-/Modell-/Tool-/Promptrevision, Beleg, Grundklasse, betroffener Bereich, gemessene Häufigkeit, korrigierter Vorschlag.
2. Klassifizieren: Fehlrouting, unvollständiges Retrieval, Anforderungsverlust, Planlücke, nicht ausgeführte Delegation, Toolmangel, Ressourcen-/Statusfehler, Bewertungsfeedback. Nutzerkorrektur ist wertvoller Input, aber keine beliebige Erweiterung der Toolrechte.
3. Lehrer/F&E erstellt minimalen Kandidaten: Alias/Registry-Metadaten, Suchrezept, Anforderungs-/Planvorlage, Validatorregel, belegtes Fachwissen, Engine-/Tool-Bugfix. Keine ungeprüfte automatische Änderung am produktiven Prompt/Dispatcher.
4. Getrennte Prüfung gegen Baseline, bekannte Fehler und **unbekannte Holdout-Fälle**. Goldset nach Möglichkeit vor Kandidatenänderung fixieren; nicht auswendig trainierte Beispiele als Leistungsbeweis missbrauchen.
5. Start-Metriken, am lokalen Testumfang messen:
   - Routing- und Hand-off-Genauigkeit ≥95 % bei normalen Testaufträgen; Originalfragen und alle kritischen Negativ-/Permission-Fälle 100 % korrekt; Mehrdeutiges darf kontrolliert geklärt werden und zählt nicht als blind „erfolgreich“.
   - Harte Anforderungen: kein stiller Verstoß, jede ID bewahrt; Planabdeckung 100 % (umgesetzt/konkret blockiert).
   - Retrieval-Ziele §5.2; für keine Quelle/fehlendes Tool niemals Erfindung. Plausible Antwort ohne Beleg ist keine Abnahme.
   - Planung: in unabhängiger QA ≥90 % vollständige fachliche Pflichtpunkte auf unkritischen Holdouts, harte Sicherheits-/Anforderungspunkte immer 100 %. Qualitative Rubrik Ziel, Quellen, Machbarkeit, Abhängigkeiten, Inputs/Outputs, Tests, Rückrollweg, Sprache, Nutzerauftrag.
   - Ausführungs-ACK: 100 % beauftragter erlaubter Fälle in kontrolliertem Test mit nachweisbarem ACK/Job oder transparentem Fehler; keine Doppeljobs. Separat Erfolgsquote echter ausführbarer Aufgaben, nicht Blocker als Erfolg verbuchen.
   - Status: Start-/Warte-/Abschlusszustand ohne falsches Running, vorgeschlagen ≤2 s gesunde Liveverbindung (lokal messen), bei Offline klarer Frischezustand. Ressourcen-Warten ohne Versuchsverbrauch.
   - Relevanz/Antwortlatenz, Zahl unnötiger Rückfragen, Wiederholungsversuche, Laufzeit/RAM/VRAM, Userkorrekturen gegen Baseline erfassen; oberhalb zulässiger Ressourcen-/Latenzgrenzen Lösung zurückweisen.
6. Unabhängiger Validator/Policy prüft Kandidaten, Version/Hash und Regression; kontrollierte Aktivierung in bestehendem Freigabeverfahren, Rollback. Aktualisierte Wissenseinträge sind in VS Code nachvollziehbar und über gemeinsame Indexaktualisierung ohne Agentenkonfig-Umbau zugänglich. Ausgeschlagene Kandidaten dokumentieren.
7. Späterer ähnlicher, aber neuer Auftrag muss Verbesserung zeigen. Die Agentenfähigkeit gilt nur im belegten Gültigkeitsbereich als gelernt. Eine positive Nutzerbewertung allein beweist weder korrekte Fakten noch funktionierende Ausführung.

### 12.1 G01-Deltas, Strukturpflicht und generischer Werkzeug-Update-Standard

Der Update-Standard wird als wiederverwendbarer Vertrag innerhalb der bestehenden NEXUS-Änderungsverwaltung eingeführt bzw. dort ergänzt; Open WebUI ist der erste Referenzfall dieser Revision. Später gilt er ebenso für DaVinci, Blender, Unreal, LMMS, Ollama, Modelle und andere Werkzeuge. Kein neuer unabhängiger Updater, keine automatischen Installationen. Keine zusätzlichen Entwicklungsordner, wenn die G01-Struktur bereits passende Zuständigkeiten hat.

- **Vor Update:** Tool-ID, aktuelle/zielgerichtete Version, Daten-/Projekt-/Schema-/API-Verträge, Umgebungs- und Capability-Referenzen, bekannte Inkompatibilitäten, Umfang der Freigabe, aktive Jobs, Sicherungen und Restore-Nachweis erfassen. Herstellerhinweise und tatsächliche lokale Nutzung abgleichen. Nur kontrollierte Wartung nach Drain bzw. sicherem Checkpoint. Bei bereits erfolgtem Update (hier) Vorzustand als unbekannt kennzeichnen, wenn nicht belegbar.
- **Kompatibilitätsgate:** betroffene Fähigkeiten/Integrationen anhand versionierter Abhängigkeitsbeziehungen ermitteln; isolierte Smoke-, Sicherheits-, Vertrags- und Regressionstests ausführen. Neue/unbekannte Versionen nicht automatisch freigeben. Betroffene produktive Mutationen bis zur Freigabe blockieren, unabhängige Jobs nicht pauschal stoppen.
- **Rollout/Rollback:** versionierte Änderung mit Delta-/Test-/Entscheidungsreferenzen, kanonischen Datenpfaden und Backup/Restore. Downgrade nur mit kompatiblem Datenstand und geprüftem Reconcile zwischenzeitlicher Ergebnisse. Fehlt Vor-Update-Backup, keine sichere Downgrade-Option vortäuschen; alternativen Reparaturpfad oder manuelle Freigabe dokumentieren.
- **Fähigkeiten:** bestehendes Skills-/Capability-Register pro Werkzeug-/Modell-/Vertragsversion aktualisieren. Nicht getestete neue Fähigkeiten nicht automatisch produktiv schalten. Bei Regression zielgenau zurückstufen, Planner informiert/blockiert abhängige Schritte; nach erneutem Test kontrolliert freigeben. Keine Rechteerweiterung durch Update.

Verbindliche 27 G01-Delta-Arten (bestehendes Schema verwenden; Synonyme wie Versionsdelta dem vorhandenen Typ und der konkreten Änderung zuordnen, nicht still neue Enum-Werte einführen):

| Bereich | Delta-Typen |
|---|---|
| Implementierung, Technik | `implementation`, `fix`, `architecture`, `contract`, `database`, `configuration`, `dependency`, `model`, `tool`, `workflow`, `interface` |
| Sicherheit | `security`, `permission` |
| Wissen und Lernen | `knowledge`, `capability`, `learning` |
| Qualität und Nachweis | `performance`, `quality`, `regression`, `test` |
| Planung und Dokumentation | `planning`, `documentation` |
| Lebenszyklus und Wiederherstellung | `rollback`, `deprecation`, `removal`, `migration`, `recovery` |

Nur tatsächlich relevante Typen je Änderung erfassen. Ein gemeinsamer Change-ID-Verbund mit Vorher/Nachher (Version, Hash oder Referenz), Ursache, betroffener Ressource, Zeit, Urheber, Auftrag/Baustein, Entscheidung, Belegen, Test-/Freigabestatus und Rückrollreferenz. Fixbericht ist menschlich lesbare Sicht auf Fixdelta(s), kein zweites Änderungsregister. Planungsdeltas niemals als implementiert behandeln. Wissensimport ≠ Fähigkeit; neue technische Fähigkeit erst nach Anwendung/Validierung. Fehlerinzidenz und Fehlermuster separat zählen, keine Deduplizierung echter verschiedener Fehler. Unveränderliche Ereignisidentität und idempotente Zustellung an vorhandene Empfänger/Outbox.

Ablage nach der verbindlichen G01-Struktur: Strategie/Planung, Änderungsverwaltung, Qualitätsmanagement, Gedächtnis/Wissensbank, Auftragsverwaltung/Übergaben, Abteilungen, Berichte, Archiv. Bestehende physische Pfade und technische Importe beibehalten, bis eine gesicherte und freigegebene Migration vorliegt. Zentraler Masterplan, Test-/Delta-Register und Originale sind führend; Berichte und Ansichten referenzieren diese. Für jeden Baustein: Bauplan, IST/SOLL, Testplan, Sicherungsmanifest, Entscheidungen, Deltas, Übergabezustand, Test- und Rückrollnachweis, Abschlussbericht und separate Abnahme. Keine neue lose Datei je Ereignis.

### 12.2 Technische Belastungsprüfung und anschließende produktive Langzeiterprobung

Ziel ist die tatsächliche Stabilität von NEXUS, nicht bloß eine größere Zahl erzeugter Lieder. Nach R1.1-A/B und erforderlicher G01/G02-Anbindung folgt produktive Bewährung, bevor neue große Abteilungen angeschlossen werden. Fehlerbehebungen während der Erprobung als kleine nachvollziehbare Deltas mit Regression und neuer Baseline durchführen. Sicherheitskritische Fehler sofort behandeln. Kein dauerhaftes Umbauen während einer Messreihe.

**Technische Abnahme R1.1:** kontrollierter mehrstündiger Lauf mit vorhandener Probe-/Ersatzabteilung, soweit verfügbar, und mindestens 2 h tatsächlicher Musikproduktion unter normaler Aufsicht (T79). Bei realem Blocker sicher abbrechen; Ergebnis offen, keine Behauptung, der Pflichtlauf sei bestanden. Vorher Produktionsscope, freie Ressourcen, Datenträgerbudget und Messgrenzen festlegen. Kein absichtlich herbeigeführter RAM-Mangel oder Stromausfall in Produktion. Acht logische Jobs können in Fixtures getestet werden; keine acht GPU-Renderings erzwingen.

Messwerte vor, während und nach vergleichbaren Produktionszyklen erfassen:

| Kennzahl | Bewertung |
|---|---|
| RAM, zugesicherter Speicher/Auslagerung, VRAM, CPU/GPU, Prozesse, Threads, Handles | Warm-up und Modellcache von dauerhaftem Wachstum unterscheiden; nach sicheren Leerlaufpunkten messen, keine unkontrollierten Leaks; 6-GB-Regel unverändert |
| Freier Platz, Temp-/Renderdaten, Logs, DB/WAL, Indexgröße | Speicherbudget je Quelle/Auftrag, Aufbewahrung/Archivierung; keine ungeplante Löschung gültiger Dateien |
| Queue, Reconcile, Retries, Sperren, Event-/Pollingrate, Statuslatenz | Keine verlorenen/doppelten Jobs, kein Attempt-Verbrauch bei Ressourcenwartezeit, keine falschen Running-Zustände |
| Retrieval, Indexaktualität, Wissensdeltas, neue Kategorien, Agentenübergabe | Keine verlorenen Änderungen, keine Dubletten oder unerlaubten Abrufe; menschlich auffindbare Originaldateien und Nachweise |
| Anforderungstreue, technische Audio-QA, Reparaturquote, manuelle Eingriffe | Vergleich mit Baseline/Version, echte Resultate statt bloßer ACKs |
| Nutzerbewertungen, musikalische Qualität und Vielfalt | Technische Erfolgsquote nicht mit Qualität verwechseln; neue Genres/Rezepte, keine monotone Optimierung auf einen Score |
| Lernanwendung und Wirksamkeit | Gleiche bzw. vergleichbare Aufgaben/Modelle/Profiles, getrennte Trainings- und Holdout-Fälle, Regelversion, Fallzahl und Unsicherheit |

Vor Start Messintervall, Baseline, zulässige Grenzwerte und Abbruchbedingungen mit bestehenden Profilen/Policies festlegen, im Testplan speichern. Harte Invarianten: null verlorene oder doppelte Aufträge, null beschädigte gültige Originale, null unberechtigte Zugriffe, null stillschweigende Verstöße gegen harte Anforderungen. Bei Verletzung betroffenen Weg stoppen, Zustand sichern und Fix-/Regressionsdelta erzeugen. Ressourcen-/Zeitgrenzen aus lokalem Baseline-Test ableiten, nicht erst nach Auswertung passend wählen.

**Bewährungsphase nach technischer Abnahme (eigener Status):** vorgeschlagene Seriengröße 5 → 30 → 50 → 100 → 200 Lieder; 500/1.000 nur bei ausreichender Stabilität, verfügbarem Datenträgerbudget und tatsächlichem Produktionsbedarf. Bereits vorhandene Lieder und Reparaturen können beitragen; keine sinnlose Massenproduktion. Erste Woche, Monat und nach drei Monaten wiederholte Prüfberichte nach G01; Intervalle sind Vorschläge, keine behaupteten Messungen. Unterschiedliche Musikrichtungen und regelmäßig neue Wissensdateien aus VS Code; Qualität vor Quantität. Bei Fehlerhäufung oder Verschlechterung nächste Stufe nicht beginnen, Problem klassifizieren, kleinste Korrektur testen. Keine pauschalen Architekturänderungen aufgrund eines einzelnen schlechten Songs.

**Lernnachweis T80:** tatsächliche freigegebene Empfehlung vor dem nächsten geeigneten Auftrag abrufen und angewendete Regel/Version protokollieren. Technische Qualität, künstlerische Nutzerbewertung, Laufzeit und Zuverlässigkeit getrennt bewerten. Vor Vergleich Kriterien, Mindestfallzahl und zulässige Verschlechterung festlegen; bei zu wenigen vergleichbaren Fällen „Wirksamkeit noch nicht belegt“ statt behaupteter Lernleistung. Rücknahme schlechter Strategie nur über bestehendes Freigabe-/Rollbackverfahren. Modellgewichte werden nicht durch diesen Plan automatisch trainiert.

**Zwei Abnahmestände:** technischer R1.1-Funktionsstand (inkl. T79 und echter Wissens-/Agentenanbindung für den definierten Scope) und längerfristige Bewährung (T78/T80 über ausreichende Beobachtung). Technisch getestete Teilfunktionen können freigegeben werden; eine noch nicht gemessene langfristige Verbesserung bleibt offen. R1.1-Gesamtstatus muss offene Pflicht- und Bewährungsnachweise getrennt anzeigen. Neue große Abteilungen erst nach ausreichend belegter Stabilität im jeweiligen Gate; keine Dauerwartepflicht für unabhängige sichere Arbeiten.

## 13. Reihenfolge, Freigaben und Übergabe

| Reihenfolge | Paket | Voraussetzung / Ergebnis |
|---|---|---|
| 1 | B00 + B00-U | Baseline, Sicherung, Runtime-Manifest, Built-in-/Webhook-Inventar, Update-/Kompatibilitätsbefund und Delta-Abgleich; produktive Open-WebUI-Patches erst nach jeweiligem Vertragsgate |
| 2 | B01 Sofortdelta + B05 | Originalfrage korrekt geroutet, Tool erreichbar, Ressourcen-Claims sicher; in isolierten Tests gegen gemeinsamen Worker verifizieren |
| 3 | B06 + B07/B08 | Globaler Repair-Batch und beide Statusprojektionen, kleine echte Serie als A-Vertical-Slice |
| 4 | B02 + B03 | Anforderungsrevision/Instruktionsvalidator, vorhandenen Wissensweg und Startvertrag verifizieren, oikb/Viewer nur nach Bedarf, belegter Abruf neuer lokaler Markdown-Dateien und LMMS-Test vorbereiten |
| 5 | B04 | Machbare validierte Pläne, Fachdelegation, Rückgabe und Handoff; praktischer LMMS-Referenzfall auf vorigen Verträgen |
| 6 | B09 + B10 | Gesamtregression T01–T80 gemäß §11/§12; Holdout, echte Musik-/LMMS-Aufgabe, Lernfall, Update-/Release-/Rollback-Nachweise; technische Abnahme und Bewährung getrennt |

**Freigaberegel:** B00/B00-U darf lesend sofort beginnen; Anpassungen in isolierten Umgebungen innerhalb bestehender Freigaben. A nach bestandenem lokalen Vertrags-, Datenintegritäts- und Sicherheitsgate separat liefern. B bleibt verbindlich. Praktische Wissensanwendung darf nicht durch Retrieval allein ersetzt werden. Vor Produktivfreigabe alle tatsächlich betroffenen Schnittstellen und Wiederherstellung prüfen; fehlende G01/G02-Pflichtabhängigkeiten dokumentieren und vorhandenen Bausteinen zuordnen. Kein neues Komplettsystem unter dem Namen R1.1. Nach technischen Gates die Bewährungsphase starten, ohne sie vorab als abgeschlossen zu markieren.

B02–B04 können als Vertrag/Test-Fixtures parallel zu A vorbereitet werden, ohne konkurrierende Laufzeitmigrationen. Gemeinsame Änderungen in auto_modell_pipe.py und auftrags-/rollen-/wissensnahen Komponenten koordinieren. Phase A testbar separat ausliefern; als R1.1-Gesamtauftrag bleibt B verpflichtend. Keine pauschalen Angaben „G01 fertig“ oder „selbstlernendes System vollständig“ aus diesem Reparaturdelta ableiten.

### Verifikation am realen Rechner

1. B00-U-Gate und Paket-/Serverversion prüfen. Kontrolliert Steuerung neu laden, nur wenn keine ungesicherte laufende Aktion. Produktionsumfang und aktuelle Version dokumentieren.
2. Songserie-EXE über bisherigen Shortcut öffnen; globalen Button und Scope/Anzahl prüfen. Bei echter Reparatur und bei RAM-Mangel Ring und Counts beobachten. Nicht künstlich RAM auslasten; Ressourcen-Fehler primär mit Test-Fixtures nachweisen.
3. OpenWebUI während echter begrenzter EXE-Reparatur geöffnet lassen, ohne Chataktivität/Reload. Live-Status und Zustandsfrische beobachten. Chatfrage exakt wie Nutzertest wiederholen, Trace und deutsche Antwort mit wirklichen Zahlen/Quellen.
4. /api/reparatur, DB und Logs abgleichen: keine K06-Versuchsschleife, kein doppelter Job; QA-Prüfnachweis und Ergebnisrevision. Keine eigenmächtige Reparatur anderer Serien.
5. Planner mit unbenutzten Beispielen über allgemeine Planung, verbliebene Musik-, APORIA-, Wissens- und geplante Abteilungsfälle testen. Ausgabe soll Ziel und Anforderungen tatsächlich treffen. Freigegebener Testauftrag muss real übergeben werden; reiner Planauftrag darf nicht ausgeführt werden.
6. In VS Code einen eindeutig identifizierbaren Markdown-Klangbaustein in der registrierten `Zentrale_WissenDatenBank` hinzufügen, beim nächsten NEXUS-Start erkennen lassen und im realen Agenten mit Quellen-/Versionsnachweis abrufen. Aktualisierung, Rechte und tatsächliche Wissensnutzung prüfen. Kein produktiver G01/G02-Vollausbau ohne gesonderte Abnahme daraus ableiten.
7. UI-/Log-/DB-/Artefakt-Belege unabhängigen QA-Prüfer zuordnen; Nutzerabnahme getrennt. Auch T46–T80 und die eigene Kompatibilitätsmatrix abzeichnen. Laufzeitmanifest, LMMS-Parameter-/Audio-/Quellbeleg, echte Dauerproduktion und Lernanwendung gemäß §5.5/§12.2 nachweisen; fehlende Langzeitmessungen gesondert kennzeichnen.

### Lieferumfang an den Nutzer

V2.1 zusätzlich: ausgefüllte Open-WebUI-Kompatibilitätsmatrix je genutztem Vertrag (vorher, aktuell, lokale Aufrufstelle, Patch/kein Patch, Test, Restrisiko); Paket-/Server-/Pluginversionen, Migrations- und Backup-Lage, Entscheidung zum Wissenssync und zur tatsächlichen Live-UI. G01-Deltas in der verbindlichen Dokumentationsstruktur erfassen, nicht als lose zusätzliche Dokumentfamilie. Bei nicht belegter Vorversion oder fehlendem Vor-Update-Backup explizit `unbekannt` bzw. `BLOCKED`; keine rückwirkend erfundenen Nachweise.

V2.2 zusätzlich: Laufzeit-/Umgebungsmanifest, geprüfte alte Tool-/Webhook-Aufrufstellen, Start-Sync-Vertrag mit Zustands-/Recovery-Nachweis, LMMS-Referenzauftrag mit tatsächlichem Tool-/Audio-/QA-Beleg, Werkzeug-Update-Vertrag, Fähigkeitsrückstufungs-/Revalidierungsnachweis, Testmatrix T01–T80, Langzeitmessplan und bisherige Messdaten. Delta-Arten und Berichte gemäß §12.1 und bestehender G01-Struktur verknüpfen; keine neuen konkurrierenden Register. Nutzer soll die Datei und Wissensquellen in VS Code leicht finden können.

Vorhandene R1-Dokumentstruktur (Claude: Unterordner R1_V32b_Sichtbarkeit, 19 Dokumente/Register/Abschlussbericht) aktualisieren, nicht ohne fachlichen Grund neue parallele Dokumentfamilie anlegen. Den konsolidierten Plan, IST/SOLL-Befunde, Architektur-/Schema-/API-Delta, betroffene Dateien/Git-Diff, Sicherungen/Rückrollmanifest, Testmatrix mit echten PASS/FAIL/BLOCKED/NOT_RUN und Belegen, gemessene Vorher-/Nachher-Werte, Versionen, offene Restrisiken, Lernfallreferenzen und nächste Schritte aufnehmen. In VS Code verfügbar machen. GitHub nur in vorgesehenem Ordner/Branch und gemäß bestehendem Freigabeverfahren. Keine unbeabsichtigte Veröffentlichung von Logs/Secrets oder Produktionsdaten.

Abschlusskennzeichnung nach Test: „GETESTET – NICHT ABGENOMMEN“ (nur für tatsächlich durchgeführte Tests), dann erst bei entsprechender Nutzer-/Gate-Freigabe „ABGENOMMEN“. Falls Phase A erfolgreich und B fehlt: „R1.1-A getestet; B offen“, niemals Gesamt fertig.

**Ausführungsgrenze:** Dieser Plan konsolidiert Claude-Bericht und vorherige Planung. Hier wurden keine lokalen Quellcode-Patches, Installationen, tatsächlichen Modell-/UI-/Laufzeittests oder produktiven Freigaben vorgenommen. Alle neuen Schwellwerte/Verträge/Labels sind Vorschläge zur nachweisbaren Umsetzung, soweit nicht vorhandene NEXUS-Policy strengere Vorgaben enthält.


## 14. Quellen und Abgrenzung der Update-Prüfung

Offizielle Upstream-Quellen, abgeglichen am 18.12.2026:

- [Q1] Open WebUI v0.14.1, Release 17.12.2026: https://github.com/open-webui/open-webui/releases/tag/v0.14.1
- [Q2] Open WebUI v0.14.0, kumulative Änderungen prüfen, falls Vorversion älter war oder die Integration noch ältere Verträge verwendet: https://github.com/open-webui/open-webui/releases/tag/v0.14.0
- [Q3] Knowledge Base Sync (oikb), externer Companion und Sync-Semantik: https://docs.openwebui.com/ecosystem/knowledge-base-sync/
- [Q4] Plugin-Ereignisse und Tool-Kompatibilität: https://docs.openwebui.com/reference/plugins/events/ und https://docs.openwebui.com/features/extensibility/plugin/tools/development/
- [Q5] Update und Rollback einschließlich Datenbankmigration: https://docs.openwebui.com/getting-started/updating/

B00-U-Matrix stützt sich auf Q1/Q2. Dokumentationsseiten können neuere Änderungen als die lokal installierte Version beschreiben; installierter Code und reale Vertragstests sind maßgeblich. Keine Aussage über lokal installierte oikb-, Open-Terminal-, Widget- oder Subagenten-Fähigkeiten ohne Nachweis.

**V2.2-Prüfgrenze:** Die vollständige V2.1 und ihre 64 nummerierten Szenarien wurden als Grundlage verwendet, um die sieben Ergänzungen und T65–T80 in die zuständigen Abschnitte einzubauen. Q1–Q3 wurden für diese Revision erneut konsultiert. Die übrigen Referenzen stammen aus V2.1. Lokaler NEXUS-Quellcode, Produktionsdatenbanken, installierte Plugins, aktive Serverversion, Migrationsstand, Backup-Vollständigkeit und tatsächliche Funktionen wurden hier nicht untersucht oder verändert. Keine Tests ausgeführt; alle neuen Testfälle `NOT_RUN`. Optionaler Upstream-Umfang, genaue Implementierung und Grenzwerte ergeben sich aus dem lokalen Befund. Diese Revision autorisiert keine neue Installation, Rechteänderung oder Veröffentlichung.
