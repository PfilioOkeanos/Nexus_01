Für unsere Coding- und Programmsteuerungs-Metapipeline brauchen wir drei Ebenen:
- Programmierung: KI schreibt, verbessert und testet Code.
- Programmsteuerung: KI bedient Blender, Unreal, DaVinci Resolve und andere Anwendungen über Schnittstellen.
- Systemsteuerung: KI startet Programme, verwaltet Dateien und führt Aufträge aus.
Wir sollten möglichst dieselben Werkzeuge für alle drei Bereiche verwenden.
1. Grundausstattung für die Programmierung
Programm	Aufgabe
VS Code	Zentrale Entwicklungsumgebung
Visual Studio Community	C++-Entwicklung und Unreal-Kompilierung
Codex	KI-Programmierung, Tests und Fehlerbehebung
Claude Code	KI-Programmierung und Architekturplanung
Git	Versionsverwaltung und Wiederherstellung
GitHub	Projektverwaltung und Sicherung
Python	Automatisierung und Programmsteuerung
Node.js	Webentwicklung und Werkzeuge
UV	Python-Umgebungen und Paketverwaltung
Open Terminal	Rechnerzugriff und Befehlsausführung für Open WebUI
Context7	Aktuelle Programmdokumentationen für KI-Agenten

Open WebUI unterstützt inzwischen die direkte Anbindung von Codex und Claude Code über Open Terminal. Das passt sehr gut zu unserer geplanten Zentrale. 
docs.openwebui.com+1

2. Automatisierte Programmsteuerung
Diese Werkzeuge ermöglichen unseren KI-Agenten, Anwendungen selbstständig zu bedienen.
Werkzeug	Funktion	Priorität
Open Terminal	Dateien, Befehle und Programme steuern	Pflicht
MCP / MCPO	KI-Agenten mit Programmschnittstellen verbinden	Pflicht
Playwright	Browser und Webseiten bedienen	Pflicht
PyAutoGUI	Maus, Tastatur und Bildschirmaufnahmen	Ergänzung
pywinauto	Windows-Fenster und Bedienelemente steuern	Ergänzung
FFmpeg	Videos und Audiodateien automatisiert bearbeiten	Pflicht
OpenCV	Visuelle Erkennung und Bildanalyse	Ergänzung
PowerShell	Windows-Systemsteuerung und Startskripte	Pflicht

3. Schnittstellen für unsere Produktionsprogramme
Programm	Steuerung über
Blender	Python API (bpy), Blender MCP
Unreal Engine	Python API, C++, Editor Scripting Utilities, Unreal Automation Tool
DaVinci Resolve	Python, Lua, FFmpeg, Resolve MCP als Kandidat
ComfyUI	REST API, WebSocket
Krita	Python API, Plugins
Audacity	Macro-System, mod-script-pipe
Canva	Canva-Schnittstellen, abhängig vom verfügbaren Zugang
Firefox / Chrome	Playwright
Windows 11	PowerShell, Open Terminal, pywinauto

Blender kann sogar ohne sichtbare Benutzeroberfläche Python-Skripte ausführen. Unreal unterstützt automatisierte Asset-Importe, Editoraufgaben, Builds und Tests. Für tatsächliche Gameplay-Systeme verwenden wir weiterhin C++ und Blueprints. 
Blender Python API+2


Bei DaVinci Resolve müssen wir beachten, dass externe Skriptsteuerung in neueren Versionen der kostenlosen Edition eingeschränkt ist. Deshalb sollten wir interne Skripte und FFmpeg als Alternative einplanen. 
GitHub

4. Unsere Coding-Metapipeline
Open WebUI / Ollama
Zentrale Auftragssteuerung
Codex


Claude Code


Lokale KI-Modelle



Open Terminal · MCP · Python · PowerShell
Gemeinsame Steuerungsebene
Unreal
Spieleentwicklung

Blender
3D-Produktion

DaVinci
Videoschnitt

ComfyUI
Mediengenerierung

VS Code
Programmierung

Windows
Systemsteuerung


Automatische Tests und Fehlerkorrektur

GitHub · Projektspeicher · Abschlussbericht


5. Was wir noch selbst entwickeln müssen
Diese Komponenten bilden später das eigentliche Herzstück unseres Meta-Systems.
Komponente	Aufgabe
Orchestrator	Aufträge zerlegen und Agenten zuweisen
Model Router	Passendes KI-Modell auswählen
Service Manager	Programme starten, überwachen und beenden
Resource Manager	RAM, VRAM, CPU und GPU verwalten
Task Manager	Parallele Aufträge und Warteschlangen
Recovery Manager	Unterbrochene Aufträge fortsetzen
Quality Manager	Ergebnisse und Fehler überprüfen
Learning Manager	Aus bestätigten Fehlern und Korrekturen lernen
Permission Manager	Zugriffsrechte und Freigaben verwalten
Project Manager	Projektstand und Abhängigkeiten kennen

Das Ziel bleibt dabei dein einziger Starter, der alle benötigten Dienste automatisch aktiviert und nicht benötigte Programme wieder beendet.

Wir sollten grundsätzlich zuerst die direkten Programmschnittstellen nutzen und Maus- und Tastatursteuerung nur dort einsetzen, wo keine zuverlässige API existiert.

Die meisten Basiswerkzeuge sind kostenlos. Welche davon nach deiner Windows-Neuinstallation bereits vorhanden sind und welche Schnittstellen tatsächlich funktionieren, müssen wir noch prüfen.