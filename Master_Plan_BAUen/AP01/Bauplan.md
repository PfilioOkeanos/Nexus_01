# NEXUS AP01 – Bestand, gemeinsamer Start und Modellwahl

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** lokaler Zugriff auf die KI-Zentrale und ihre bestehenden Startdateien.

**Ergebnis:** Ein Startknopf öffnet Open WebUI mit den benötigten Diensten. Das Standardprofil „Automatisch“ hält das Null-Kosten-Ziel ein und zeigt nachvollziehbar, welches Modell geantwortet hat.

## Die sechs Arbeitspakete

| Paket | Ergebnis | Abhängigkeit |
| --- | --- | --- |
| [AP01](Bauplan.md) | Inventar, ein Startpunkt und Gratis-Modellumschaltung | — |
| [AP02](../AP02/Bauplan.md) | Begrenzter Werkzeugzugriff, Aufträge und Wiederherstellung | AP01 für den integrierten Test. Lesende Vorarbeiten sind vorher möglich. |
| [AP03](../AP03/Bauplan.md) | Agenten, Wissen, Sprache und Qualitätsprüfung | AP02 vor ausführenden Agenten |
| [AP04](../AP04/Bauplan.md) | WAV, Blender-Export, Unreal-Import und Build | AP02. AP03 für Coding-Delegation. |
| [AP05](../AP05/Bauplan.md) | ComfyUI-Medien und geprüfter Schnitt | AP02. AP04 für Medien mit Audio- oder 3D-Zulieferung. |
| [AP06](../AP06/Bauplan.md) | Pakete und Entwürfe, Handelssimulation, Freigaben und Gesamtabnahme | AP01–AP05 für die Kernabnahme. Externe Fachbereiche haben eigene Abnahmen. |

Die Ordner heißen wie vereinbart AP01–AP06. In Router, Wissenssammlungen und Auftragsprotokoll bezeichnet `NEXUS-AP01` dieses Paket eindeutig. Damit bleiben gleich nummerierte APORIA-Aufgaben unterscheidbar. Jedes Paket führt Bauplan, Abschlussbericht und Fixbericht. Die Berichte trennen vorhandene Nachweise von der späteren Projektabnahme.

## Ausgangslage

Die KI-Zentrale liegt unter `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten`. Windows 11 Home ist aktiviert. Die RTX 4090 hat rund 24 GiB VRAM, verfügbar sind rund 31 GiB RAM. VS Code, Visual Studio Community, Git, Python 3.12, Node.js und uv sind vorhanden. Open WebUI 0.13.5, Ollama 0.31.1 und FreeLLMAPI sind eingerichtet. `START_KI_ZENTRALE_SAFE.bat` und `CHECK_KI_ZENTRALE.bat` bilden den Ausgangspunkt. Die 45 Sekunden Wartezeit im Starter sind bisher kein Bereitschaftsnachweis.

| Dienst | Lokaler Port | Rolle |
| --- | --- | --- |
| Open WebUI | 8080 | Einziger regulärer Einstieg |
| Ollama | 11434 | Lokale Modelle und Fallback |
| FreeLLMAPI | 3001 | Vorhandenes Gateway für freigegebene Cloud-Modelle |
| Musik-API | 8770 | Werkzeugprofil Musik, Statuspilot in AP02 |
| Local Executor | 8791 | Feste Aktionen, Pfadkorrektur in AP02 |
| Open Terminal „Lokaler PC“ | 8001 | Nur in einem dafür freigegebenen Profil nach AP02 |
| Unreal-MCP | 8000 | Editor-Anbindung für APORIA, optional in AP04 |
| ComfyUI | 8188 | Medienprofil in AP05 |

Der Port ist eine Konfigurationsangabe. Einen laufenden Dienst belegt seine jeweilige Statusabfrage.

## Aufgaben

1. **Inventar wiederholbar machen.** Hardware, Programme und Pfade, Dienste und Schnittstellen, Modelle und Provider sowie Projekt- und Wissensstand erfassen. Belege enthalten Datum und Prüfmethode. Installations- und Laufzeitordner, Protokollaufbewahrung, verfügbare Ressourcen und Providerliste dokumentieren. Geänderte Werte beim Folgelauf begründen. OmniRoute bleibt eine offene Bestandsfrage. Routingbasis ist die vorhandene Pipe.
2. **Bestehenden Starter erweitern.** Profile registrieren und ihre Abhängigkeiten in Reihenfolge starten. Open WebUI und Ollama gehören zur Basis. FreeLLMAPI gehört zum aktiven Gratis-Cloud-Profil. Der lesende Musikpilot nutzt zusätzlich die Musik-API und später den AP02-Adapter. Editorfenster und schwere Renderprozesse starten über konkrete Aufträge. Dienste an Prozess und Statusantwort erkennen, bereits laufende Instanzen wiederverwenden und den Browser erst bei HTTP-Bereitschaft öffnen. Fremdprozesse bleiben in ihrer Verantwortung.
3. **„Automatisch“ im Chat abnehmen.** Bestehenden Modellkatalog, Themen-Router und Baustein 10 übernehmen. Geeignete lokale Modelle und freigegebene kostenlose Modelle nach Fähigkeiten, Kontext- und Ausgabelimit sortieren. Drei Ausgänge prüfen: nächstes passendes Gratis-Modell, lokales Modell und sichtbarer Wartezustand. Projektbezogene Inhalte lokal halten. Die Positivliste ist eine Pflichtprüfung vor jeder Cloud-Anfrage. Unklarer Preis sperrt den Kandidaten.
4. **Kontingente und Dienstzustände anzeigen.** Bei 429 die gemeldete Wartezeit berücksichtigen, vorübergehende Sperren über einen Neustart erhalten und den Wechsel kenntlich machen. Providerfehler wie 403, 410 und 503 getrennt melden. Gemini-Kontextfehler und Groq-Limits reproduzieren, bevor Adapter oder Grenzen geändert werden. Lokalvorhaltung, Leerlauf, VRAM, RAM und freie Kapazität begrenzen die Parallelität. Der Starter kontrolliert nur Prozesse, die er selbst gestartet hat.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP01-T01 · Kaltstart und zweiter Start | Browser öffnet erst bei HTTP-Bereitschaft. Ein zweiter Start erzeugt keine Doppelprozesse. Portkonflikte benennen den Dienst. |
| AP01-T02 · Fehlender optionaler Dienst | Open WebUI bleibt für lokale Aufgaben nutzbar und das betroffene Werkzeug wird als unverfügbar angezeigt. |
| AP01-T03 · Simulierter 429 und Neustart | Sperrzeit ist nachvollziehbar. Der Chat wechselt zu einem freigegebenen Modell oder lokalem Fallback. |
| AP01-T04 · Preis und Daten | Ungeprüfte und kostenpflichtige Kandidaten erhalten keine Anfrage. Ein Projektprompt bleibt lokal. |
| AP01-T05 · Stoppen | Ein eigener Leerlaufdienst lässt sich geordnet beenden. Bereits laufende Fremdprozesse laufen weiter. |

**Herkunft:** F00, F02 und F04 der bisherigen Pläne. Zugeordnet sind AC-001, AC-002, AC-005, AC-006, AC-044 und PILOT-08. Die [acht Originaldokumente](https://github.com/PfilioOkeanos/Nexus_01/tree/3a0cedbf6f9cb4e372d0378819766533eb39a4d3/Master_Plan_BAUen) bleiben über den Ausgangscommit `3a0cedb` abrufbar.
