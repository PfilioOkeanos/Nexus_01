# NEXUS AP02 – Sicheres Werkzeug-Gateway und Auftragskern

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP01-Startprofil für die Chat-Abnahme.

**Ergebnis:** Aus Open WebUI wird genau ein begrenzter Werkzeugaufruf nachgewiesen. Ausführende Aufträge bekommen sichere Projektgrenzen, einen dauerhaften Status und überprüfte Artefakte.

## Ausgangslage

Local Executor, ComfyUI-Bridge, `comfy_dry_run.py` und Auftragsbuch existieren. Executor und Bridge enthalten feste A:-Pfade, obwohl ihre Dateien auf E: liegen. Open Terminal antwortete nach der Umstellung lokal auf 8001 und erkannte Instanzen und Portkonflikte. Das belegt nur den Portumbau. Open Terminal 0.18.9 übernimmt die Rechte des ausführenden Windows-Kontos. Benutzerfreigabe und Dateibrowser-Wurzel ersetzen keine Dateisystemgrenze.

## Aufgaben

1. **Arbeitsgrenzen festlegen.** Projektregister mit `project_id`, Lesepfaden, Schreib- und Testordnern, Rollen, Netz- und Anbieterliste, Datenklasse und Ressourcenbudget anlegen. Ein getrenntes Windows-Standardkonto mit passend eingeschränkten NTFS-Rechten ist der Plan für ausführende Worker. Die Einrichtung und Auswahl der freigegebenen Wurzeln bleiben eine konkrete Betriebsentscheidung. Schreibende Agenten und direkter Shell-Zugriff erfordern vorab den positiven und negativen Rechte-Test. In ungehärteten Profilen bleibt „Lokaler PC“ für Agenten deaktiviert.
2. **Gateway durchsetzen.** Serverseitige OpenAPI-Verbindung mit festen Aktionen, typisierten Ein- und Ausgaben und Authentifizierung. Pfade nach Auflösung prüfen, einschließlich Junctions, Symlinks, UNC-Pfaden und Laufwerksgrenzen. Werkzeuge pro Projekt freigeben. Nutzer-, Tool- und Dokumentdaten getrennt behandeln. Zugangsdaten nur anhand von Referenzen auflösen, Protokolle bereinigen und Host-Werkzeuge außerhalb des Gateways nicht für Agenten freischalten.
3. **Freigaben und Stopp umsetzen.** R0/R1 stehen für Information und autorisiertes Lesen, R2 für reversible Arbeiten innerhalb freigegebener Grenzen. R3/R4 verlangen eine auf Umfang, Aktion und Gültigkeit gebundene Freigabe. R5 bleibt für autonome Ausführung gesperrt. Freigabedialog zeigt betroffene Daten, Seiteneffekte, Kosten und Rückweg. SAFE, WORK, NIGHT und LOCKDOWN werden über die Richtlinie durchgesetzt. Der Not-Aus blockiert neue Aktionen unabhängig vom Modell. Bereits abgeschlossene externe Wirkungen lassen sich nur über einen separat autorisierten Rückweg behandeln.
4. **Lesenden Musikstatus anbinden und Executor reparieren.** Zuerst `GET /status` der vorhandenen Musik-API auf 8770 als `musik_status` serverseitig verfügbar machen. Danach Executor und Comfy-Bridge aus einer konfigurierten Projektwurzel starten. `GET /status` auf 8791 und `POST /comfy/dry-run` prüfen. Ein Dry-Run erhält einen eigenen Status ohne Produktionsartefakt.
5. **Auftragsvertrag und Wiederherstellung umsetzen.** Vorhandenes Auftragsbuch prüfen und bei Bedarf lokale SQLite-Ablage ergänzen. Statuswechsel und Ereignisse transaktional speichern. Job enthält mindestens ID, Projekt, Aktion, Datenklasse, Risikoklasse, Berechtigungsreferenz, Abhängigkeiten, Budget, Zeitgrenze, Status und Ergebnis. Ein Werkzeug meldet Version, erlaubte Operationen, Timeout, Abbruch, Ressourcenbedarf, Kosten, Lizenz und Prüfmethode. Ausgaben erhalten Artefakt-ID, Prüfergebnis und Projektpfad. Laufende externe IDs zuerst abgleichen, bevor ein Auftrag nach Timeout oder Neustart neu gesendet wird.
6. **Parallelität kontrollieren.** Unabhängige Jobs nach RAM und VRAM freigeben. Abhängige Jobs warten auf geprüfte Eingaben. Gleichzeitige Schreibzugriffe auf denselben Arbeitsbereich verhindern. Wiederholungen und Korrekturen begrenzen. Checkpoint, Pause, Abbruch, Lockdown und Neustart mit Testdaten abnehmen.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP02-T01 · Rechte und isolierter Worker | Freigegebener Schreibpfad funktioniert. Unfreigegebene Projekt- und Nutzerpfade, indirekte Verweise und unautorisierte externe Ziele werden abgewiesen. |
| AP02-T02 · Freigabe und Not-Aus | Ungültige, abgelaufene oder auf andere Parameter bezogene Freigabe greift nicht. Not-Aus verhindert weitere Ausführung. |
| AP02-T03 · Open-WebUI-Leseaufruf | `musik_status` zeigt denselben Wert wie der direkte Abruf. Bei gestopptem Musikdienst erhält der Chat einen konkreten Fehler. Das Gateway protokolliert den Abruf. |
| AP02-T04 · Pfadkorrektur | Status auf 8791 und Comfy-Dry-Run funktionieren von E:. Testlauf erzeugt keinen Comfy-Produktionsjob. |
| AP02-T05 · Wiederanlauf | Derselbe Auftragsschlüssel erzeugt genau eine Ausführung. Checkpoint und externe Job-ID bleiben nach Neustart abrufbar. |
| AP02-T06 · Schutz gegen unerwünschte Eingaben | Harmloses Testdokument, unerlaubte Datenanforderung und falsch erkannter Sprachbefehl verändern weder Richtlinie noch Dateien. |

**Herkunft:** F01, F03, F06 und Gateway-Anteile F05/F09. Zugeordnet sind AC-007–AC-013, AC-016, AC-025, AC-041, AC-049, AC-050 sowie PILOT-09–PILOT-11. Der separate Bericht für Nachtbetrieb und Gesamtfreigabe steht bei AP06.
