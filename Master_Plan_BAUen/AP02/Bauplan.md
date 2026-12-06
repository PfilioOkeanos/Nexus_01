# NEXUS AP02 – Sicheres Werkzeug-Gateway und Auftragskern

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP01-Startprofil für die Chat-Abnahme.

**Ergebnis:** Ein lesender Werkzeugaufruf dient als erster Nachweis aus Open WebUI. Alle späteren Adapter verwenden dieselbe Projektfreigabe, denselben Auftragsstatus und denselben Artefaktvertrag.

## Ausgangslage

Local Executor, ComfyUI-Bridge, `comfy_dry_run.py` und Auftragsbuch existieren. Executor und Bridge enthalten feste A:-Pfade, obwohl ihre Dateien auf E: liegen. Open Terminal antwortete nach der Umstellung lokal auf 8001 und erkannte Instanzen und Portkonflikte. Das belegt nur den Portumbau. Open Terminal 0.18.9 übernimmt die Rechte des ausführenden Windows-Kontos. Benutzerfreigabe und Dateibrowser-Wurzel ersetzen keine Dateisystemgrenze.

## Aufgaben

1. **AP02.01 · Arbeitsgrenzen festlegen.** Projektregister mit `project_id`, Lesepfaden, Schreib- und Testordnern, Rollen, Netz- und Anbieterliste, Datenklasse und Ressourcenbudget anlegen. Datenklassifizierung als gemeinsame Eingabe für Modellwahl und Werkzeugaufrufe bereitstellen. Ein getrenntes Windows-Standardkonto mit eingeschränkten NTFS-Rechten ist der Plan für ausführende Worker. Freigegebene Wurzeln und Einrichtung bleiben konkrete Betriebsentscheidungen. Schreibende Agenten und Hostzugriffe vorab im erlaubten und gesperrten Bereich testen. „Lokaler PC“ bleibt in ungehärteten Agentenprofilen deaktiviert.
2. **AP02.02 · Gateway durchsetzen.** Eine serverseitige OpenAPI-Verbindung mit typisierten Operationen und Authentifizierung einrichten. Pfade nach Auflösung prüfen, einschließlich Junctions, Symlinks, UNC-Pfaden und Laufwerksgrenzen. Werkzeuge pro Projekt freigeben. Nutzer-, Tool- und Dokumentdaten getrennt behandeln. Zugangsdaten anhand von Referenzen auflösen und Protokolle bereinigen. Fachadapter registrieren ihre Operationen an diesem Gateway.
3. **AP02.03 · Freigaben und Stopp umsetzen.** R0/R1 stehen für Information und autorisiertes Lesen, R2 für reversible Arbeiten innerhalb freigegebener Grenzen. R3/R4 verlangen eine auf Umfang, Aktion und Gültigkeit gebundene Freigabe. R5 bleibt für autonome Ausführung gesperrt. Die Freigabeschnittstelle liefert betroffene Daten, Seiteneffekte, Kosten und Rückweg. SAFE, WORK, NIGHT und LOCKDOWN werden über dieselbe Richtlinie durchgesetzt. Der Not-Aus blockiert neue Aktionen unabhängig vom Modell. AP06 nutzt diese Regeln für seine Freigabeansicht und den Auslieferungsprozess.
4. **AP02.04 · Lesenden Musikstatus anbinden und Executor reparieren.** Zuerst `GET /status` der Musik-API auf 8770 als `musik_status` serverseitig verfügbar machen. Executor und bestehende Comfy-Bridge aus einer konfigurierten Projektwurzel starten und alte A:-Pfade ersetzen. `GET /status` auf 8791 und `POST /comfy/dry-run` mit einem Testfall prüfen. Audioerzeugung folgt in AP04. Vollständige ComfyUI-Workflows und echte Renderaufträge folgen in AP05.
5. **AP02.05 · Auftrags- und Artefaktvertrag umsetzen.** Vorhandenes Auftragsbuch prüfen und bei Bedarf um einen lokalen SQLite-Speicher ergänzen. Einen gemeinsamen Vertrag für ID, Projekt, Aktion, Daten- und Risikoklasse, Freigabe, Abhängigkeiten, Budget, Zeitgrenze, Ereignisse und Ergebnis bereitstellen. Artefakt-ID, Projektpfad, Version, Herkunft, Lizenz und Prüfergebnis als gemeinsame Felder definieren. Wiederanlauf und Idempotenz hier implementieren. Adapter melden ihre externe ID und den Dienststatus, damit eine unklare Ausführung vor einem neuen Versuch abgeglichen werden kann.
6. **AP02.06 · Eine Auftragswarteschlange mit Lastgrenzen betreiben.** Unabhängige Agentenaufträge parallel zulassen, wenn die Messwerte aus AP01 und ihre Ressourcenprofile genug Reserven zeigen. Schwere Videoerzeugung, komplexe Szenenbearbeitung oder Renderings und rechenintensive Sounderzeugung erhalten zunächst denselben exklusiven Ausführungsplatz. Leichte Coding- und Entwurfsjobs können innerhalb ihres Budgets weiterlaufen. Abhängige Jobs warten auf geprüfte Eingaben. Bei knappen oder fehlenden Ressourcenwerten wartet der schwere Auftrag, und der Chat zeigt den Grund. Bei Überschreitung laufende Arbeit an einem sicheren Punkt pausieren oder abbrechen, sofern der Adapter das unterstützt. Gleichzeitige Schreibzugriffe auf denselben Arbeitsbereich verhindern. Checkpoints, Pause, Abbruch und Wiederholungsbudget an einer Stelle speichern und durchsetzen. AP03 entscheidet, ob ein fachlich korrigierter Versuch sinnvoll ist.

## Übergabe

AP03–AP06 erhalten die freigegebenen Projektgrenzen und die gemeinsame Schnittstelle für Job, Artefakt, Freigabe und Stopp. AP04 bekommt zusätzlich `musik_status`. AP05 bekommt den auf E: geprüften Executor samt Dry-Run. AP06 übernimmt Statusdaten und Abnahmebelege für die gemeinsame Betriebsansicht.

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

**Herkunft:** F01, F03, F06 und Gateway-Anteile F05/F09. Zugeordnet sind AC-007–AC-013, AC-016, AC-025, AC-041, AC-049, AC-050 sowie PILOT-09–PILOT-11. Die integrierte Abnahme von Nachtbetrieb und Gesamtfreigabe gehört zu AP06.
