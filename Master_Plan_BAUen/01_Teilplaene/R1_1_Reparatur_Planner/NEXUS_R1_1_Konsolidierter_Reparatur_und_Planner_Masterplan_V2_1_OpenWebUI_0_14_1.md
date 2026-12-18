# NEXUS R1.1 – Konsolidierter Reparatur- und Planner-Verbesserungsplan V2.1

**Kompatibilitätsrevision:** Open WebUI 0.14.1 (Release vom 17.12.2026)

**Stand:** 18.12.2026 · **Priorität:** P0, gemeinsame Foundation und Musikproduktion  
**Status:** Implementierungsauftrag (PLANUNG – NICHT IMPLEMENTIERT / NICHT ABGENOMMEN)  
**Basis:** Claude R1.1 „Reparatur sichtbar und erreichbar machen“ (lokal gemeldete Read-only-Befunde nach Nutzertest von R1 V3.2); NEXUS Reparaturauftrag V1.0; Implementierungsplan V0.4 §§1–6, 10; Kommunikations-/Lern-Masterplan V3.3, Redline.  
**Wirkung:** Dieser Plan führt die beiden Reparaturentwürfe zusammen und ersetzt V2.0 als Ausführungsgrundlage für R1.1; die übergeordneten Masterpläne, bestehende AP-IDs, Freigaben und abgenommenen Funktionen bleiben erhalten. Keine zusätzliche Foundation, parallele Wissensbank oder konkurrierende Jobqueue.

## Versionsdelta V2.0 → V2.1 (Planungsstand, kein Implementierungsnachweis)

- **Delta-Arten:** `planning`, `dependency`, `contract`, `interface`, `security`, `knowledge`, `test`; mögliche `configuration`, `model`, `performance` und `implementation` erst bei tatsächlichem Befund bzw. durchgeführter Änderung erfassen.
- **Unverändert:** gemeinsame NEXUS-Foundation, bestehende Zuständigkeiten und Verträge, R1.1-A und R1.1-B, alle bisherigen Gates und Testfälle T01–T45. G01-Strukturpflicht, Deltas und menschlich pflegbare lokale Wissensquellen gelten weiterhin.
- **Neu:** vorgeschaltetes Kompatibilitätsgate B00-U, versionsgebundene Schnittstellenprüfung, Prüfung der bestehenden Tool-/Pipe-Integration, abgesicherter Wissensabgleich, native UI als mögliche Projektion, kontrollierte Ausführung externer Integrationen, zusätzliche Tests T46–T64.
- **Entscheidung:** Open WebUI bleibt Client und Integrationsplattform. NEXUS bleibt führend für Aufträge, Ressourcen, Berechtigungsprüfung, freigegebene Lernregeln und Entwicklungsdeltas. Die lokale `Zentrale_WissenDatenBank` bzw. die registrierten Originalquellen bleiben führend für Fachwissen. Keine parallele Auftragsausführung über native Open-WebUI-Automationen, kein zweiter Wissensbestand.
- **Status des Updates:** Nutzer hat das Update per pip in seiner Windows-Python-3.12-Installation ausgeführt; Screenshot zeigt eine erfolgreiche Paketabhängigkeitsprüfung. Exakte aktive Serverversion, Migrationsstatus, Vorversion, Backup-Vollständigkeit und Funktionskompatibilität sind nicht bestätigt. Keine Behauptung, U1–U7 seien durch das Update entstanden oder behoben worden.
- **Quellen:** offizielle Versionshinweise und Dokumentation (siehe §14). Auswirkungen auf lokal vorhandenen NEXUS-Code sind Prüfaufträge, keine festgestellten lokalen Fehler. Dokumentationsbeispiele müssen gegen die tatsächlich installierte 0.14.1 geprüft werden.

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

## 13. Reihenfolge, Freigaben und Übergabe

| Reihenfolge | Paket | Voraussetzung / Ergebnis |
|---|---|---|
| 1 | B00 + B00-U | Baseline, Sicherung, konkreter Update-/Kompatibilitätsbefund und Delta-Abgleich; produktive Open-WebUI-Patches erst nach jeweiligem Vertragsgate |
| 2 | B01 Sofortdelta + B05 | Originalfrage korrekt geroutet, Tool erreichbar, Ressourcen-Claims sicher; in isolierten Tests gegen gemeinsamen Worker verifizieren |
| 3 | B06 + B07/B08 | Globaler Repair-Batch und beide Statusprojektionen, kleine echte Serie als A-Vertical-Slice |
| 4 | B02 + B03 | Anforderungsrevision/Instruktionsvalidator, vorhandenen Wissensweg verifizieren, oikb/Viewer nur nach Bedarf, belegter Abruf neuer lokaler Markdown-Dateien |
| 5 | B04 | Machbare validierte Pläne, Fachdelegation, Rückgabe und Handoff; auf vorigen Verträgen |
| 6 | B09 + B10 | Gesamtregression T01–T64, Holdout, echte Musikaufgabe, Lernfall, Update-/Release-/Rollback-Nachweise |

B02–B04 können als Vertrag/Test-Fixtures parallel zu A vorbereitet werden, ohne konkurrierende Laufzeitmigrationen. Gemeinsame Änderungen in auto_modell_pipe.py und auftrags-/rollen-/wissensnahen Komponenten koordinieren. Phase A testbar separat ausliefern; als R1.1-Gesamtauftrag bleibt B verpflichtend. Keine pauschalen Angaben „G01 fertig“ oder „selbstlernendes System vollständig“ aus diesem Reparaturdelta ableiten.

### Verifikation am realen Rechner

1. B00-U-Gate und Paket-/Serverversion prüfen. Kontrolliert Steuerung neu laden, nur wenn keine ungesicherte laufende Aktion. Produktionsumfang und aktuelle Version dokumentieren.
2. Songserie-EXE über bisherigen Shortcut öffnen; globalen Button und Scope/Anzahl prüfen. Bei echter Reparatur und bei RAM-Mangel Ring und Counts beobachten. Nicht künstlich RAM auslasten; Ressourcen-Fehler primär mit Test-Fixtures nachweisen.
3. OpenWebUI während echter begrenzter EXE-Reparatur geöffnet lassen, ohne Chataktivität/Reload. Live-Status und Zustandsfrische beobachten. Chatfrage exakt wie Nutzertest wiederholen, Trace und deutsche Antwort mit wirklichen Zahlen/Quellen.
4. /api/reparatur, DB und Logs abgleichen: keine K06-Versuchsschleife, kein doppelter Job; QA-Prüfnachweis und Ergebnisrevision. Keine eigenmächtige Reparatur anderer Serien.
5. Planner mit unbenutzten Beispielen über allgemeine Planung, verbliebene Musik-, APORIA-, Wissens- und geplante Abteilungsfälle testen. Ausgabe soll Ziel und Anforderungen tatsächlich treffen. Freigegebener Testauftrag muss real übergeben werden; reiner Planauftrag darf nicht ausgeführt werden.
6. In VS Code einen eindeutig identifizierbaren Markdown-Klangbaustein in der registrierten `Zentrale_WissenDatenBank` hinzufügen, beim nächsten NEXUS-Start erkennen lassen und im realen Agenten mit Quellen-/Versionsnachweis abrufen. Aktualisierung, Rechte und tatsächliche Wissensnutzung prüfen. Kein produktiver G01/G02-Vollausbau ohne gesonderte Abnahme daraus ableiten.
7. UI-/Log-/DB-/Artefakt-Belege unabhängigen QA-Prüfer zuordnen; Nutzerabnahme getrennt. Auch T46–T64 und die eigene Kompatibilitätsmatrix abzeichnen.

### Lieferumfang an den Nutzer

V2.1 zusätzlich: ausgefüllte Open-WebUI-Kompatibilitätsmatrix je genutztem Vertrag (vorher, aktuell, lokale Aufrufstelle, Patch/kein Patch, Test, Restrisiko); Paket-/Server-/Pluginversionen, Migrations- und Backup-Lage, Entscheidung zum Wissenssync und zur tatsächlichen Live-UI. G01-Deltas in der verbindlichen Dokumentationsstruktur erfassen, nicht als lose zusätzliche Dokumentfamilie. Bei nicht belegter Vorversion oder fehlendem Vor-Update-Backup explizit `unbekannt` bzw. `BLOCKED`; keine rückwirkend erfundenen Nachweise.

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

**V2.1-Prüfgrenze:** Vollständiger V2.0-Plan wurde erhalten und gezielt um Update-Gates, Integrationsanforderungen und Tests erweitert. Es wurden weder lokale NEXUS-Quelldateien noch Produktionsdatenbanken oder installierte Plugins untersucht oder verändert. Alle neuen Testfälle sind `NOT_RUN`. Der endgültige Implementierungsumfang der optionalen Upstream-Funktionen wird erst aus dem lokalen Befund abgeleitet.
