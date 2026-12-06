# NEXUS AP02 – Sicheres Werkzeug-Gateway und Auftragskern

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP01-Startprofil für die Chat-Abnahme.

**Ergebnis:** Ein lesender Werkzeugaufruf dient als erster Nachweis aus Open WebUI. Alle späteren Adapter verwenden dieselbe Projektfreigabe, denselben Auftragsstatus und denselben Artefaktvertrag.

## Ausgangslage

Local Executor, ComfyUI-Bridge, `comfy_dry_run.py` und Auftragsbuch existieren. Im Executor stehen weiterhin feste A:-Pfade, obwohl die Dateien auf E: liegen. Baustein 11 betreibt „Lokaler PC“ über WSL 2 und Docker auf dem lokalen Port 8001. Im geprüften Container war der freigegebene Projektordner eingebunden. Der Baustein-11-Zwischenstand dokumentiert den bestandenen Negativtest für das Windows-Benutzerprofil. Die vorhandene Freigabeverwaltung bildet die Grundlage für AP02. Die abschließenden Chat-Tests und die Freigabe für native Windows-Programme sind gesondert nachzuweisen. Das Container-Ergebnis gilt für den getesteten Containerpfad.

## Aufgaben

1. **AP02.01 · Vorhandene Arbeitsgrenzen weiterverwenden.** Die B11-Freigaben wiederverwenden und für das Projektregister um `project_id`, Rollen, Datenklasse, Netz- und Anbieterliste sowie Ressourcenbudget ergänzen. Datenklassifizierung an Modellwahl und Gateway weitergeben. Linux-basierte Werkzeuge verwenden den nachgewiesenen Containerpfad. Für schreibende Windows-Adapter wie Blender, Unreal oder Resolve separat eine eingeschränkte Windows-Identität und ihre NTFS-Grenzen festlegen und prüfen. Freigegebene Wurzeln bleiben eine konkrete Betriebsentscheidung.
2. **AP02.02 · Gateway durchsetzen.** Die vorhandene Freigabe- und Pfadprüfung aus B11 nutzen, soweit sich ihre Garantien für den konkreten Werkzeugpfad nachweisen lassen. Serverseitige OpenAPI-Operationen mit Typprüfung und Authentifizierung ergänzen. Erlaubte und gesperrte Pfade einschließlich Junctions, Symlinks, UNC-Pfaden und Laufwerksgrenzen für den jeweiligen Adapter prüfen. Nutzer-, Tool- und Dokumentdaten getrennt behandeln. Zugangsdaten anhand von Referenzen auflösen und Protokolle bereinigen. Fachadapter an dieselbe Schnittstelle hängen.
3. **AP02.03 · Freigaben und Stopp umsetzen.** R0/R1 stehen für Information und autorisiertes Lesen, R2 für reversible Arbeiten innerhalb freigegebener Grenzen. R3/R4 verlangen eine auf Umfang, Aktion und Gültigkeit gebundene Freigabe. R5 bleibt für autonome Ausführung gesperrt. Die Freigabeschnittstelle liefert betroffene Daten, Seiteneffekte, Kosten und Rückweg. SAFE, WORK, NIGHT und LOCKDOWN werden über dieselbe Richtlinie durchgesetzt. Der Not-Aus blockiert neue Aktionen unabhängig vom Modell. AP06 nutzt diese Regeln für seine Freigabeansicht und den Auslieferungsprozess. Nutzerentscheidung vom 06.12.2026: Werkzeuge sollen an **allen** werkzeugfähigen Modellen und Agenten verfügbar sein. Ab R2 fragt jede Aktion mit Wirkung (Schreiben, Ausführen, Freigeben, Senden) den Nutzer im Chat und läuft erst nach seiner Bestätigung. Nur R0/R1 innerhalb der Freigaben laufen ohne Rückfrage. Vorbild ist das Werkzeug „Ordnerfreigaben“ aus Baustein 11 (Bestätigungsdialog, Abbruch ohne Änderung bei Ablehnung oder fehlendem Dialog). Für „Lokaler PC“ und die Agenten aus AP03.01 prüfen, ob die eingebaute Abfrage jede Wirkung erfasst. Wo das fehlt, bleibt der Zugang lesend oder läuft über ein Werkzeug mit eigener Bestätigung. Automationen bleiben beim dafür vorgesehenen Assistenten.
4. **AP02.04 · Lesenden Musikstatus anbinden und Executor reparieren.** Zuerst `GET /status` der Musik-API auf 8770 als `musik_status` serverseitig verfügbar machen. Executor und bestehende Comfy-Bridge aus einer konfigurierten Projektwurzel starten und alte A:-Pfade ersetzen. `GET /status` auf 8791 und `POST /comfy/dry-run` mit einem Testfall prüfen. Audioerzeugung folgt in AP04. Vollständige ComfyUI-Workflows und echte Renderaufträge folgen in AP05.
5. **AP02.05 · Auftrags- und Artefaktvertrag umsetzen.** Vorhandenes Auftragsbuch prüfen und bei Bedarf um einen lokalen SQLite-Speicher ergänzen. Einen gemeinsamen Vertrag für ID, Projekt, Aktion, Daten- und Risikoklasse, Freigabe, Abhängigkeiten, Budget, Zeitgrenze, Ereignisse und Ergebnis bereitstellen. Artefakt-ID, Projektpfad, Version, Herkunft, Lizenz und Prüfergebnis als gemeinsame Felder definieren. Wiederanlauf und Idempotenz hier implementieren. Adapter melden ihre externe ID und den Dienststatus, damit eine unklare Ausführung vor einem neuen Versuch abgeglichen werden kann.
6. **AP02.06 · Eine Auftragswarteschlange mit Lastgrenzen betreiben.** Unabhängige Agentenaufträge parallel zulassen, wenn die Messwerte aus AP01 und ihre Ressourcenprofile genug Reserven zeigen. Schwere Videoerzeugung, komplexe Szenenbearbeitung oder Renderings und rechenintensive Sounderzeugung erhalten zunächst denselben exklusiven Ausführungsplatz. Leichte Coding- und Entwurfsjobs können innerhalb ihres Budgets weiterlaufen. Abhängige Jobs warten auf geprüfte Eingaben. Bei knappen oder fehlenden Ressourcenwerten wartet der schwere Auftrag, und der Chat zeigt den Grund. Bei Überschreitung laufende Arbeit an einem sicheren Punkt pausieren oder abbrechen, sofern der Adapter das unterstützt. Gleichzeitige Schreibzugriffe auf denselben Arbeitsbereich verhindern. Checkpoints, Pause, Abbruch und Wiederholungsbudget an einer Stelle speichern und durchsetzen. AP03 entscheidet, ob ein fachlich korrigierter Versuch sinnvoll ist.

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

**Herkunft:** F01, F03, F06 und Gateway-Anteile F05/F09. Zugeordnet sind AC-007–AC-013, AC-016, AC-025, AC-041, AC-049, AC-050 sowie PILOT-09–PILOT-11. Die integrierte Abnahme von Nachtbetrieb und Gesamtfreigabe gehört zu AP06.
