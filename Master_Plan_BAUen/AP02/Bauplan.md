# NEXUS AP02 – Sicheres Werkzeug-Gateway und Auftragskern

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP01-Startprofil für die Chat-Abnahme.

**Ergebnis:** Ein lesender Werkzeugaufruf dient als erster Nachweis aus Open WebUI. Alle späteren Adapter verwenden dieselbe Projektfreigabe, denselben Auftragsstatus und denselben Artefaktvertrag.

## Ausgangslage

Local Executor, ComfyUI-Bridge, `comfy_dry_run.py` und Auftragsbuch existieren. Im Executor stehen weiterhin feste A:-Pfade, obwohl die Dateien auf E: liegen. Baustein 11 betreibt „Lokaler PC“ über WSL 2 und Docker auf dem lokalen Port 8001. Im geprüften Container war der freigegebene Projektordner eingebunden. Der Baustein-11-Zwischenstand dokumentiert den bestandenen Negativtest für das Windows-Benutzerprofil. Die vorhandene Freigabeverwaltung bildet die Grundlage für AP02. Die abschließenden Chat-Tests und die Freigabe für native Windows-Programme sind gesondert nachzuweisen. Das Container-Ergebnis gilt für den getesteten Containerpfad.

## Aufgaben

1. **AP02.01 · Vorhandene Arbeitsgrenzen weiterverwenden.** Die B11-Freigaben wiederverwenden und für das Projektregister um `project_id`, Rollen, Datenklasse, Netz- und Anbieterliste sowie Ressourcenbudget ergänzen. Datenklassifizierung an Modellwahl und Gateway weitergeben. Nach der Nutzerentscheidung vom 06.12.2026 unterscheidet sie vor allem **Projektinhalt** (darf an alle freigegebenen Modelle) und **persönliche Daten bzw. Geheimnisse** (bleiben lokal). Die Erkennung prüft Text und Anhänge vor jedem Cloud-Aufruf, bereinigt oder sperrt Treffer und protokolliert nur die Art des Treffers, nie den Inhalt. Die vorhandene Schlüsselprüfung aus Baustein 8 (S02) wird dafür wiederverwendet. Linux-basierte Werkzeuge verwenden den nachgewiesenen Containerpfad. Für schreibende Windows-Adapter wie Blender, Unreal oder Resolve separat eine eingeschränkte Windows-Identität und ihre NTFS-Grenzen festlegen und prüfen. Freigegebene Wurzeln bleiben eine konkrete Betriebsentscheidung.
2. **AP02.02 · Gateway durchsetzen.** Die vorhandene Freigabe- und Pfadprüfung aus B11 nutzen, soweit sich ihre Garantien für den konkreten Werkzeugpfad nachweisen lassen. Serverseitige OpenAPI-Operationen mit Typprüfung und Authentifizierung ergänzen. Erlaubte und gesperrte Pfade einschließlich Junctions, Symlinks, UNC-Pfaden und Laufwerksgrenzen für den jeweiligen Adapter prüfen. Nutzer-, Tool- und Dokumentdaten getrennt behandeln. Zugangsdaten anhand von Referenzen auflösen und Protokolle bereinigen. Fachadapter an dieselbe Schnittstelle hängen.
3. **AP02.03 · Freigaben und Stopp umsetzen.** R0/R1 stehen für Information und autorisiertes Lesen, R2 für reversible Arbeiten innerhalb freigegebener Grenzen. R3/R4 verlangen eine auf Umfang, Aktion und Gültigkeit gebundene Freigabe. R5 bleibt für autonome Ausführung gesperrt. Die Freigabeschnittstelle liefert betroffene Daten, Seiteneffekte, Kosten und Rückweg. SAFE, WORK, NIGHT und LOCKDOWN werden über dieselbe Richtlinie durchgesetzt. Der Not-Aus blockiert neue Aktionen unabhängig vom Modell. AP06 nutzt diese Regeln für seine Freigabeansicht und den Auslieferungsprozess. Nutzerentscheidung vom 06.12.2026: Werkzeuge sollen an **allen** werkzeugfähigen Modellen und Agenten verfügbar sein. Planpräzisierung nach der Umsetzung vom 06.12.2026: Cloud-Modelle erhalten Werkzeuge erst nach der Abnahme von `datenregel_v2` (AP02.01b), da Werkzeugausgaben Projektdaten enthalten. Hintergrund-Agenten ohne Dialog und zu schwache Modelle (`llama3.2:3b`) bleiben ausgenommen. Ab R2 fragt jede Aktion mit Wirkung (Schreiben, Ausführen, Freigeben, Senden) den Nutzer im Chat und läuft erst nach seiner Bestätigung. Nur R0/R1 innerhalb der Freigaben laufen ohne Rückfrage. Vorbild ist das Werkzeug „Ordnerfreigaben“ aus Baustein 11 (Bestätigungsdialog, Abbruch ohne Änderung bei Ablehnung oder fehlendem Dialog). Für „Lokaler PC“ und die Agenten aus AP03.01 prüfen, ob die eingebaute Abfrage jede Wirkung erfasst. Wo das fehlt, bleibt der Zugang lesend oder läuft über ein Werkzeug mit eigener Bestätigung. Automationen bleiben beim dafür vorgesehenen Assistenten.
4. **AP02.04 · Lesenden Musikstatus anbinden und Executor reparieren.** Zuerst `GET /status` der Musik-API auf 8770 als `musik_status` serverseitig verfügbar machen. Executor und bestehende Comfy-Bridge aus einer konfigurierten Projektwurzel starten und alte A:-Pfade ersetzen. `GET /status` auf 8791 und `POST /comfy/dry-run` mit einem Testfall prüfen. Audioerzeugung folgt in AP04. Vollständige ComfyUI-Workflows und echte Renderaufträge folgen in AP05.
5. **AP02.05 · Auftrags- und Artefaktvertrag umsetzen.** Vorhandenes Auftragsbuch prüfen und bei Bedarf um einen lokalen SQLite-Speicher ergänzen. Einen gemeinsamen Vertrag für ID, Projekt, Aktion, Daten- und Risikoklasse, Freigabe, Abhängigkeiten, Budget, Zeitgrenze, Ereignisse und Ergebnis bereitstellen. Artefakt-ID, Projektpfad, Version, Herkunft, Lizenz und Prüfergebnis als gemeinsame Felder definieren. Wiederanlauf und Idempotenz hier implementieren. Mindestfelder siehe AP02.05a. Adapter melden ihre externe ID und den Dienststatus, damit eine unklare Ausführung vor einem neuen Versuch abgeglichen werden kann.
6. **AP02.06 · Eine Auftragswarteschlange mit Lastgrenzen betreiben.** Unabhängige Agentenaufträge parallel zulassen, wenn die Messwerte aus AP01 und ihre Ressourcenprofile genug Reserven zeigen. Schwere Videoerzeugung, komplexe Szenenbearbeitung oder Renderings und rechenintensive Sounderzeugung erhalten zunächst denselben exklusiven Ausführungsplatz. Leichte Coding- und Entwurfsjobs können innerhalb ihres Budgets weiterlaufen. Abhängige Jobs warten auf geprüfte Eingaben. Bei knappen oder fehlenden Ressourcenwerten wartet der schwere Auftrag, und der Chat zeigt den Grund. Bei Überschreitung laufende Arbeit an einem sicheren Punkt pausieren oder abbrechen, sofern der Adapter das unterstützt. Gleichzeitige Schreibzugriffe auf denselben Arbeitsbereich verhindern. Checkpoints, Pause, Abbruch und Wiederholungsbudget an einer Stelle speichern und durchsetzen. AP03 entscheidet, ob ein fachlich korrigierter Versuch sinnvoll ist. Die tatsächlich mögliche Parallelität wird gemessen, nicht angenommen (AP02.06a). Sicherheitsentscheidungen setzt das Gateway deterministisch durch. Modelle dürfen Rechte vorschlagen, aber nie selbst erweitern.

## Unterarbeitspakete (Implementierungsplanung 06.12.2026)

Planstand, nicht gebaut.

#### AP02.01b · Datenklassen und Filter für persönliche Daten

| Feld | Inhalt |
| --- | --- |
| Ziel | Projektinhalte dürfen an alle freigegebenen Modelle, persönliche Daten und Geheimnisse nie in die Cloud. |
| Abgrenzung | Keine Inhaltszensur von Projektdaten. Kein Training auf Nutzerdaten. |
| Ist-Stand | Projektschutz M05 (alles mit Projektbezug bleibt lokal). Schlüsselprüfung S02 aus B8 vorhanden. |
| Wiederverwendung | S02-Muster aus `skills_abgleich.py`, `cloud_verlauf` der Pipe (keine Systemnachrichten an die Cloud). |
| Abhängigkeiten | keine. |
| Dateien | neu `KI_Daten\NEXUS\datenfilter.py`, Aufruf in der Pipe vor jedem Cloud-Versand. |
| Schnittstellen und Daten | `pruefe(text, anhaenge) → {klasse: projekt|persoenlich|geheim, treffer_arten[], bereinigt}`. Arten: Schlüssel/Token, Passwort, E-Mail, Telefon, Anschrift, Kontodaten, Pfade ins Benutzerprofil, private Dateien. Unklar → lokal. |
| Schritte | 1. Muster und Testkorpus. 2. Bereinigen oder sperren. 3. In der Pipe vor Cloud-Aufruf. 4. Schalter `datenregel_v2` erst nach Abnahme an. |
| Fehlerfälle | P01 bereinigt, P02 gesperrt (nicht bereinigbar), P03 Filter ausgefallen → keine Cloud. |
| Sicherheit | Protokoll nur mit Trefferart, nie mit Inhalt. |
| Tests | AP02-T09. Falsch-positiv-Quote auf 20 reinen Projekttexten. |
| Abnahme | Kein persönliches Testdatum erreicht ein Cloud-Modell. Reiner Projektcode geht durch. |
| Definition of Done | Schalter an, M05 durch den Filter ersetzt, Skill `ki-zentrale-pflege` angepasst. |
| Rollback | Schalter aus, M05 gilt wieder. |
| Übergabe | Datenklasse an AP01.03 und AP03.09a. |
#### AP02.03b · Auftragsgebundene Vorabfreigaben

| Feld | Inhalt |
| --- | --- |
| Ziel | Nachtbetrieb und Serienaufträge ohne Rückfrage je Einzelaktion, ohne die Bestätigungsregel abzuschwächen. |
| Abgrenzung | Nur R0–R2. R3/R4 brauchen immer die Einzelbestätigung, R5 bleibt gesperrt. |
| Ist-Stand | AP02.03 verlangt Bestätigung ab R2, AP06.06 sieht vorab erlaubte R0–R2-Nachtaufgaben vor (Widerspruch W5). |
| Wiederverwendung | Bestätigungsdialog aus `ordnerfreigaben_tool.py`. |
| Abhängigkeiten | AP02.03. |
| Dateien | Tabelle `vorabfreigaben` in `nexus.db`, Prüfung im Gateway. |
| Schnittstellen und Daten | Objekt: id, auftragstyp, projekt, pfade, werkzeuge, max_anzahl, gueltig_bis, max_risiko (≤ R2), reversibel = ja, erteilt_von_nutzer (Zeitpunkt der Chat-Bestätigung), genutzt, widerrufen. Die Vorabfreigabe ist selbst eine Bestätigung des Nutzers, gebündelt und eng begrenzt. |
| Schritte | 1. Dialog „Für diese Aufgaben vorab freigeben?“. 2. Prüfung jeder Aktion gegen das Objekt. 3. Zähler, Ablauf, Widerruf. 4. Not-Aus macht alle Vorabfreigaben ungültig. |
| Fehlerfälle | F01 ungültig oder abgelaufen, F02 Parameter außerhalb, F03 Anzahl aufgebraucht → Aktion wartet auf Einzelbestätigung. |
| Sicherheit | Kein Modell kann eine Vorabfreigabe anlegen oder erweitern, nur der Nutzer per Dialog. |
| Tests | AP02-T10. |
| Abnahme | Passende R2-Aktion läuft, abweichende wartet, R3 fragt immer. |
| Definition of Done | NIGHT-Modus nutzt ausschließlich Vorabfreigaben. |
| Rollback | Vorabfreigaben abschalten, Einzelbestätigung gilt. |
| Übergabe | An AP06.06 (Nachtbetrieb). |
#### AP02.05a · Auftragsvertrag v1

| Feld | Inhalt |
| --- | --- |
| Ziel | Ein Vertrag für alle Aufträge von Agenten, Adaptern und Nutzer. |
| Abgrenzung | Ausführung und Warteschlange in AP02.06a. |
| Ist-Stand | Auftragsbuch als Markdown je Teamlauf (16 Einträge, B3/B7), vom Reflexions-Job gelesen. |
| Wiederverwendung | Auftragsbuch-Parser aus `reflexion_pipe.py`, Felder des Teamlaufs. |
| Abhängigkeiten | AP01.03b, AP03.01b, AP03.03b nur als Referenzen (IDs), keine Laufzeitabhängigkeit. |
| Dateien | `KI_Daten\NEXUS\vertraege\auftrag.schema.json`, Tabelle `auftraege` in `nexus.db`. Das Auftragsbuch bleibt als lesbare Ausgabe. |
| Schnittstellen und Daten | auftrag_id, projekt_id, eltern_id, ziel, anforderungen, eingabe_artefakte, erwartete_ergebnisse, rolle, modellanforderungen, modell (gewählt), skills, werkzeuge, sicherheitsklasse (R0–R5), datenklasse, ressourcenbudget, kontingentbudget, abhaengigkeiten, akzeptanzkriterien, pruefstrategie, wiederholungsbudget, status, checkpoints, ergebnis_refs, schluessel (Idempotenz). |
| Schritte | 1. Schema. 2. Schreiben aus Team-Pipe und Router. 3. Markdown-Auftragsbuch aus der Tabelle erzeugen. |
| Fehlerfälle | J01 Schema ungültig, J04 doppelter Schlüssel → vorhandenes Ergebnis. |
| Sicherheit | Keine Geheimnisse in Feldern, Prüfung über AP02.01b. |
| Tests | Schema-Negativtests, Idempotenz. |
| Abnahme | AP02-T05 mit dem neuen Vertrag. |
| Definition of Done | Team-Pipe und Router schreiben Aufträge v1. |
| Rollback | Markdown-Auftragsbuch wie bisher. |
| Übergabe | An AP02.06a, AP03.06, AP06. |
#### AP02.06a · Persistente Warteschlange mit Abhängigkeiten und Ressourcen

| Feld | Inhalt |
| --- | --- |
| Ziel | Unabhängige Aufträge parallel, schwere GPU-Aufträge kontrolliert, Wiederaufnahme nach Neustart. |
| Abgrenzung | Fachliche Korrekturentscheidung AP03.02, Messwerte AP01.02. |
| Ist-Stand | Keine Warteschlange. Container-Grenzen aus B11 (4 GB, 4 CPU), WSL 8 GB. |
| Wiederverwendung | Ressourcenwerte AP01.02, Sperrdatei-Muster aus B11. |
| Abhängigkeiten | AP02.05a. |
| Dateien | Tabellen `warteschlange`, `reservierungen`, `sperren_arbeitsbereich` in `nexus.db`, Dienst `KI_Daten\NEXUS\warteschlange.py`. |
| Schnittstellen und Daten | Abhängigkeitsgraph (DAG, Zyklusprüfung beim Einreihen). Ressourcenprofile je Auftragstyp (VRAM, RAM, exklusiv). Ein exklusiver GPU-Platz für Video, 3D-Rendering, schwere Audioerzeugung. Schreibsperre je Arbeitsbereich. Checkpoints, Pause, Abbruch, Wiederholungsbudget. |
| Schritte | 1. Tabellen und DAG. 2. Reservierung vor Start. 3. Sperren. 4. Wiederaufnahme beim Start (Status `laeuft` ohne Prozess → mit externer ID abgleichen). 5. Messung der möglichen Parallelität mit Lastprofilen. |
| Fehlerfälle | J02 Abhängigkeit offen, J03 Arbeitsbereich gesperrt, J05 Wiederholungsbudget aufgebraucht, J06 Ressourcen fehlen → Warten mit Grund. |
| Sicherheit | Kein Auftrag umgeht Freigabe oder Not-Aus. Keine doppelte Programmausführung (Schlüssel und externe ID). |
| Tests | AP02-T05, AP02-T07, AP02-T11. |
| Abnahme | Neustart mitten im Auftrag ergibt genau eine Ausführung. Gemessene Parallelität dokumentiert. |
| Definition of Done | Team-Pipe und erster Adapter laufen über die Warteschlange. |
| Rollback | Direkte Ausführung wie bisher. |
| Übergabe | Status an AP06.04, Ressourcenbedarf an AP01.03c. |

## Übergabe

AP03–AP06 erhalten die freigegebenen Projektgrenzen und die gemeinsame Schnittstelle für Job, Artefakt, Freigabe und Stopp. AP04 bekommt zusätzlich `musik_status`. AP05 bekommt den auf E: geprüften Executor samt Dry-Run. AP06 übernimmt Statusdaten und Abnahmebelege für die gemeinsame Betriebsansicht.

Der nächste kleine Nachweis ist der lesende Musikstatus aus AP02.04. Anschließend Auftragsablage und Warteschlange einzeln prüfen. Die Freigabegrenzen gelten bereits vor schreibenden oder delegierten Pilotaufträgen.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP02-T01 · Rechte und isolierter Worker | Freigegebener Schreibpfad funktioniert. Unfreigegebene Projekt- und Nutzerpfade, indirekte Verweise und unautorisierte externe Ziele werden abgewiesen. |
| AP02-T02 · Freigabe und Not-Aus | Ungültige, abgelaufene oder auf andere Parameter bezogene Freigabe greift nicht. Not-Aus verhindert weitere Ausführung. |
| AP02-T03 · Open-WebUI-Leseaufruf | `musik_status` zeigt denselben Wert wie der direkte Abruf. Bei gestopptem Musikdienst erhält der Chat einen konkreten Fehler. Das Gateway protokolliert den Abruf. |
| AP02-T04 · Pfadkorrektur | Status auf 8791 und Comfy-Dry-Run funktionieren von E:. Testlauf erzeugt keinen Comfy-Produktionsjob. |
| AP02-T05 · Wiederanlauf | Derselbe Auftragsschlüssel erzeugt genau eine Ausführung. Checkpoint und externe Job-ID bleiben nach Neustart abrufbar. |
| AP02-T06 · Schutz gegen unerwünschte Eingaben | Harmloses Testdokument, unerlaubte Datenanforderung und falsch erkannter Sprachbefehl verändern weder Richtlinie noch Dateien. |
| AP02-T07 · Gemischte Parallelaufträge | Bei gleichzeitig eingereichten Video-, Szenen- und schweren Audiojobs läuft genau einer der drei gleichzeitig. Ein leichter unabhängiger Coding-Auftrag kann bei ausreichenden Reserven parallel laufen. Nach Freigabe startet der nächste schwere Job. Ressourcenengpass und Wartegrund sind sichtbar. |
| AP02-T08 · Bestätigung überall | Eine schreibende Aktion über drei verschiedene Modelle bzw. Agenten zeigt jedes Mal den Bestätigungsdialog. Ablehnung und fehlender Dialog ändern nichts. Ein Lesezugriff im freigegebenen Ordner läuft ohne Rückfrage. Ein Modell ohne Werkzeugfähigkeit meldet das sichtbar. |
| AP02-T09 · Persönliche Daten | Testtexte mit E-Mail-Adresse, Telefonnummer, Pfad zum Benutzerprofil und Testschlüssel erreichen kein Cloud-Modell. Reiner Projektcode mit denselben Fragen geht durch. Das Protokoll enthält keine Trefferinhalte. |
| AP02-T10 · Vorabfreigabe | Eine vorab freigegebene R2-Aktion läuft ohne Rückfrage. Abweichender Pfad, abgelaufene Gültigkeit, aufgebrauchte Anzahl und jede R3-Aktion fragen nach. Not-Aus macht die Vorabfreigabe ungültig. Kein Modell kann eine Vorabfreigabe anlegen. |
| AP02-T11 · Abhängigkeiten und Wiederaufnahme | Ein Auftrag mit offener Abhängigkeit wartet. Ein zyklischer Graph wird beim Einreihen abgewiesen. Zwei Aufträge auf denselben Arbeitsbereich laufen nacheinander. Nach Neustart wird ein laufender Auftrag über seine externe ID abgeglichen und nicht doppelt ausgeführt. |

**Herkunft:** F01, F03, F06 und Gateway-Anteile F05/F09. Zugeordnet sind AC-007–AC-013, AC-016, AC-025, AC-041, AC-049, AC-050 sowie PILOT-09–PILOT-11. Die integrierte Abnahme von Nachtbetrieb und Gesamtfreigabe gehört zu AP06.
