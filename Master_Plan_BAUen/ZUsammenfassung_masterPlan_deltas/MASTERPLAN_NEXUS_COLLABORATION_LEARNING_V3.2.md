NEXUS – MASTERPLAN V3.2
KOMMUNIKATIONSFOUNDATION, CHAT- UND MODELLZUSAMMENARBEIT, ENTWICKLUNGSBEGLEITENDES LERNEN UND KONTROLLIERTE SELBSTENTWICKLUNG
Projekt: OPENWEBUI TRAINING
System: NEXUS
Stand: 09.12.2026
Version: 3.2 – Integrierte Foundation mit fortlaufendem Projektabdruck und Delta-Lernen
Vorgesehene Nachfolge: V1.0, V2.0, V2.1, V3.0 und V3.1 dieser Teilplanung nach Freigabe
Entwicklungsmethodik: NEXUS Redline – Nachhaltige Systementwicklung
Umfang: 6 Teilbauphasen, 30 Arbeitspakete, 122 verbindlich zu bewertende Testszenarien
Status: Dokumentbasierte Mehrfachprüfung; Laufzeit- und Quellcodebestätigung ausstehend
Produktive Implementierungsfreigabe: Ausstehend

Vorgeschlagener Dateiname:

MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md
LESE- UND AUSFÜHRUNGSHINWEIS
Diese Fassung integriert die neuen Ziele in den bisherigen Plan, behält die 16 Redline-Schritte, sechs KOL-Bauphasen, 30 Arbeitspakete und bisherigen 100 Tests bei und behält die 12 in V3.1 ergänzten Nachweise bei; V3.2 ergänzt T113–T122 für Projektabdruck, Delta und automatische Wissensübergabe. Keine parallele Foundation, kein zweiter Masterplan für dieselbe Zuständigkeit. KOL-AP-IDs sind stabile Referenzen innerhalb dieser Teilplanung, keine Aufforderung, vorhandene AP-Dateien zu duplizieren. Vor der Zuordnung zu bestehenden Hauptmasterplan-APs deren IDs und Abschlussnachweise übernehmen.

Quellenbasis: vollständige V3.1 als direkte Arbeitsgrundlage sowie vom Benutzer bereitgestellte V3.0 vom 09.12.2026 einschließlich ihres historischen Projektabdrucks NEXUS-20261208-01, Bestandsreferenzen und heutige neue Anforderungen. Die originale Systemabdruckdatei und der aktuelle lokale Quellcode wurden bei dieser Planrevision nicht direkt geprüft. Daher sind alle Bestandsentscheidungen vorläufige Zuordnungen, nicht erneute technische Abnahmen. Die vorliegende Planung stellt keine Freigabe für produktive Änderungen dar.

Priorität jetzt: zuerst der begrenzte Strukturtest S0 gemäß 03.00; AP01–AP05 nur als gezielter Delta-Abgleich und Planung; AP06–AP10 kleinster interner, vollständiger Lernzyklus. S0 ist ein Teilnachweis bestehender APs, kein neues AP und keine Abkürzung produktiver Freigaben. Danach erst die weiteren Ausbaustufen. Historisch bestätigte Arbeit wird nicht wiederholt, außer bei konkreter Änderung, fehlendem Nachweis oder relevantem Regressionstest.
00. VERBINDLICHE ENTWICKLUNGSGRUNDSÄTZE
00.01 NEXUS Redline – Nachhaltige Systementwicklung
Sämtliche Entwicklungsarbeiten folgen diesen acht Grundsätzen:
1. Ziel verstehen.
2. Vorhandenes nutzen.
3. Verantwortung klären.
4. Regeln und Grenzen festlegen.
5. Klein und vollständig umsetzen.
6. Früh prüfen.
7. Ergebnisse erhalten.
8. Lernen und gezielt weitergeben.
Diese Grundsätze gelten für Planung, Architektur, Implementierung, Fehlerbehebung, Integration, Optimierung und zukünftige Erweiterungen.

Die ausführliche methodische Grundlage bilden die 16 Entwicklungsschritte der bestehenden Redline.
00.02 Übergreifende Kontrollfrage
Bei jeder Architekturentscheidung und jedem Arbeitspaket ist zu beantworten:

Was kann gleichzeitig passieren – und was muss trotzdem stimmen?

Dabei werden insbesondere berücksichtigt:
- Gleichzeitig arbeitende Agenten.
- Gleichzeitig aktive Modelle.
- Mehrere Benutzeranweisungen.
- Manuelle und automatische Programmänderungen.
- Gemeinsame Dateien und Ressourcen.
- Veraltete Informationen.
- Unterbrochene Ausführungen.
- Verspätete Ergebnisse.
- Geänderte Berechtigungen.
- Systemneustarts.
- Teilweise ausgefallene Dienste.
00.03 Architekturbeherrschung vor Implementierung
Vor produktiven Änderungen müssen die relevanten Systembereiche verstanden sein.

Zu untersuchen sind:
- Quellcode.
- Fachliche Zuständigkeiten.
- Datenflüsse.
- Kontrollflüsse.
- Schnittstellen.
- Verträge.
- Datenbankstrukturen.
- Laufzeitverhalten.
- Abhängigkeiten.
- Zustandsübergänge.
- Fehlerursachen.
- Sicherheitsgrenzen.
- Ressourcenbedarf.
- Bestehende Tests.
- Erweiterungsmöglichkeiten.
- Offene Wissenslücken.
Ein nicht verstandenes System darf nicht durch zusätzliche Hilfskonstruktionen überdeckt werden.

Fehler werden an ihrer Ursache behoben.
00.04 Wiederverwendung vor Neuentwicklung
Bestehende funktionsfähige Komponenten werden weiterverwendet.

Vor einer Neuentwicklung ist zu prüfen:
1. Existiert die benötigte Fähigkeit bereits?
2. Kann sie durch Konfiguration aktiviert werden?
3. Kann eine vorhandene Schnittstelle verwendet werden?
4. Kann eine bestehende Komponente gezielt erweitert werden?
5. Existiert eine geeignete Open-Source-Lösung?
6. Ist eine Neuentwicklung tatsächlich erforderlich?
Eine neue Komponente benötigt eine nachweisbare fachliche Zuständigkeit.
00.05 Verbot konkurrierender Parallelarchitekturen
Nicht erneut entwickeln, sofern die vorhandene Lösung geeignet ist:
- Auftragskern.
- Auftragswarteschlange.
- Agentenregister.
- Modellregister.
- Berechtigungssystem.
- Wissensverwaltung.
- Vektordatenbank.
- Fehlerbuch.
- Leistungsbuch.
- GPU-Verwaltung.
- Blender-Pipeline.
- Musik-Pipeline.
- Allgemeiner Dateizugriff.
- Browserautomatisierung.
- Modellserver.
Mehrere technische Zugangswege zu derselben Funktion sind zulässig, sofern sie dieselbe fachliche Logik und dieselben Sicherheitsregeln verwenden.
00.06 Entwicklungs- und Freigabezyklus
Verbindlicher Ablauf:

Ist-Zustand verstehen → Ziel definieren → Bestand nutzen → Architektur planen → Annahmen prüfen → kleinsten vollständigen Baustein erproben → Plan korrigieren → unabhängig prüfen → Implementierung freigeben → umsetzen → testen → dokumentieren → abnehmen.

Die vorhandenen NEXUS-Freigabeverfahren bleiben maßgeblich.

Ihre tatsächlichen Bezeichnungen und Zuständigkeiten werden aus den verbindlichen Projektdokumenten übernommen.

Prüfung, Sicherung und Dokumentation begleiten jeden Entwicklungsschritt.
00.07 Entwicklungsabschluss
Ein abgenommener Systembereich wird in den Wartungszustand überführt.

Er wird nur erneut geöffnet bei:
- Bestätigtem Fehler.
- Sicherheitsproblem.
- Messbarem Performance-Problem.
- Inkompatibler Abhängigkeitsänderung.
- Neuem freigegebenen Bedarf.
Keine endlose Optimierung auf Vorrat.
00.08 Redline als eigene Fähigkeit von NEXUS
Die Methodik, nach der NEXUS entsteht, wird selbst als versionierter, prüfbarer Arbeitsablauf in NEXUS verankert. Die vorhandenen Rollen, Auftragszustände und Freigaben bilden die Ausführung; die Redline ist kein zusätzlicher konkurrierender Auftragsautomat. Jede geeignete Aufgabe referenziert die gültige Redline-Version, relevante Schritte, Nachweise und Grenzen. NEXUS lernt durch dokumentierte Beobachtung, angeleitete Beispiele, Fehleranalyse und Transfer; es darf seine Erkenntnisse in Skills überführen und die Methodik zur eigenen Wartung einsetzen. Nicht jede Kleinigkeit benötigt 16 separate Modellaufrufe: der vorhandene Workflow erfüllt die relevanten Nachweispflichten risikogerecht.

Ab dem ersten neuen AP werden Entwicklungsentscheidungen und objektive Ergebnisse erfasst. Vor Funktionsfähigkeit der Aufnahme-Schnittstelle entsteht lediglich ein strukturiertes, versioniertes Übergabeartefakt im bestehenden Projektverzeichnis (mit stabiler Import-ID); nach erfolgreichem Import wird es als Quelle referenziert, nicht als zweites aktives Wissenssystem betrieben. Keine rückwirkend erfundenen Beobachtungen. Die Erfassung selbst ist Teil der Entwicklungsaufgabe, nicht ein späteres Zusatzprojekt.
00.09 Verbindliche Projektübergabe nach jedem Auftrag
Ein fortlaufender, versionierter Projektabdruck ist die gemeinsame Arbeitsgrundlage für Entwickler, NEXUS und nachfolgende Agenten. Nach jedem beendeten, abgebrochenen oder fehlgeschlagenen Entwicklungsauftrag werden der vollständige bekannte Projektstand und das zugehörige Delta in der vorhandenen Projektdokumentation aktualisiert und an NEXUS übergeben. Bei Pause/Unterbrechung wird ein Zwischenstand gesichert. Bereits bekannte, unveränderte und belegte Inhalte werden übernommen, nicht neu eingescannt. Vollständigkeit bedeutet vollständiger bekannter Stand, nicht behauptete vollständige Neuerhebung. Die detaillierte Regel in 21.03–21.05 gilt für sämtliche APs und soll in den Hauptmasterplan/Redline übernommen werden, ohne dort eine zweite Zuständigkeit einzuführen.

Die Übergabe ist Bestandteil der Arbeit, nicht nachträgliche Zusatzaufgabe. Bis der Pfad nachweislich funktioniert, werden Übergaben im bestehenden Projektverzeichnis versioniert und zur späteren Übernahme vorgemerkt. Ein Auftrag kann fachlich abgeschlossen sein, während die Wissensübergabe aussteht; die Gesamtübergabe gilt dann nicht als abgeschlossen. Kein erneutes Ausführen der Fachaktion allein wegen eines fehlgeschlagenen Lernimports.
TEIL A – ZIEL UND PLANUNG
01. ZIEL UND ERLEBNIS DEFINIEREN
01.01 Hauptziel
NEXUS wird zu einem gemeinsamen, modellunabhängigen, kontrolliert lernenden KI-Verbund weiterentwickelt.

NEXUS erhält zusätzlich eine gemeinsame, modulare Kommunikationsfoundation für interne Komponenten und externe Adapter. Der gemeinsame Nachrichtenrahmen ist transportneutral; Fachkomponenten verarbeiten, speichern und veröffentlichen ihre eigenen fachlichen Zustände. Die Foundation übermittelt berechtigte Befehle, Abfragen, Nachrichten und Ereignisse zuverlässig; sie wird nicht zur zweiten Autorität für Fachzustände.

NEXUS soll bereits beim eigenen Bau Wissen eigenständig anlegen, aus dokumentierten Entscheidungen, Fehlern, Reparaturen und Tests lernen, überprüfte Skills gewinnen und diese gezielt an geeignete Komponenten weitergeben. Der Core und die Agenten verwenden dafür dieselben Verträge wie bei späteren Fachaufgaben. Lernen beginnt mit AP01, der erste durchgängige Nachweis erfolgt in AP08/AP09, nicht erst in KOL-F05.

Langfristig soll NEXUS die eigene Architektur verstehen, kontrollierte Wartung, Reparatur und Erweiterung planen und in isolierten Arbeitsbereichen erproben. Produktive Übernahme bleibt an den bestehenden Freigabeprozess gebunden. Es wird keine automatische Änderung der Modellgewichte vorausgesetzt.

Die bisherige Isolation einzelner Chats bleibt als wählbare Betriebsart erhalten.

Zusätzlich können geeignete Chats, Agenten, Modelle und Projekte miteinander verbunden werden.

Sie können:
- Informationen austauschen.
- Gemeinsame Aufgaben bearbeiten.
- Aufgaben delegieren.
- Ergebnisse gegenseitig verwenden.
- Arbeit anderer Agenten ergänzen.
- Abhängigkeiten erkennen.
- Ergebnisse prüfen.
- Fehler gemeinsam analysieren.
- Gemeinsame Erkenntnisse aufbauen.
- Erfolgreiche Arbeitsabläufe weitergeben.
- Modelle während eines Auftrags wechseln.
- Unterbrochene Aufgaben wiederaufnehmen.
- Ihre praktische Leistungsfähigkeit verbessern.
01.02 Gewünschtes Benutzererlebnis
Der Benutzer soll beispielsweise folgende Anweisung geben können:

„Verbinde den Blender-Chat mit dem Unreal-Chat. Der Blender-Agent erstellt ein animierbares Türmodell. Der Unreal-Agent übernimmt die Integration. Codex darf komplexe technische Probleme bearbeiten. Unser lokales Modell soll anschließend aus dem geprüften Arbeitsablauf lernen.“

NEXUS organisiert die erlaubte Zusammenarbeit anhand der vorhandenen Fähigkeiten, Werkzeuge, Modellprofile und Berechtigungen.

Der Benutzer soll nicht ständig:
- Chatantworten kopieren.
- Projektinformationen erneut erklären.
- Dateien manuell zwischen Agenten übergeben.
- Arbeitsergebnisse zusammensuchen.
- Modelle manuell für jeden Teilauftrag wechseln.
- Bekannte Fehler erneut erklären.
- Bereits erledigte Aufgaben erneut anstoßen.
01.03 Übergeordnete Funktionsbereiche
Die Bauphase umfasst:

A – Cross-Chat Collaboration.

B – Cross-Agent Collaboration.

C – Cross-Model Collaboration.

D – Shared Project State.

E – Shared Knowledge.

F – Cross-Model Learning.

G – Teacher-Student-System.

H – Skill- und Fehlerwissen.

I – Model Benchmarking.

J – Adaptive Model Routing.

K – Kontrollierte Selbstverbesserung.

L – Sichere gemeinsame Werkzeugnutzung.

M – Gemeinsamer Kommunikationsvertrag und modulare Adapter als Foundation (keine neue Parallelplattform).

N – Entwicklungsbeobachtung, eigenständige Wissensanlage und geprüfter Skill-Transfer ab dem ersten Bauabschnitt.

O – Versioniertes Selbstmodell und ausführbare Redline für kontrollierte Wartung, Reparatur und Erweiterung.

P – Fortlaufender Projektabdruck, revisionsbezogene Deltas und automatische, nachweisbare Übernahme in die vorhandene NEXUS-Wissens- und Lernkette nach jedem Entwicklungsauftrag.
01.04 Erfolgskriterien
Die Bauphase ist erfolgreich, wenn:
- Bereits im frühen internen Pilot eine vorhandene Komponente ein Entwicklungsergebnis an die bestehende Wissens-/Lernkette übermittelt und ein zweiter berechtigter Empfänger den daraus abgeleiteten Skill nach Neustart anwenden kann.
- NEXUS selbst einen Wissens- und Skill-Kandidaten anlegt, nicht nur einen Text für manuelle Ablage ausgibt; kontrollierte Freigabe und unabhängiger Nachweis bleiben zwingend.
- Ein zusätzlicher Adapter denselben Rahmen ohne Änderungen an den anderen Fachkomponenten verwendet.
- Die nachfolgenden Entwicklungs-APs beobachtbare Nachweise mit Herkunft liefern; das Selbstmodell spiegelt bestätigte Architekturänderungen wider.
- Mindestens ein isolierter Reparaturversuch am eigenen Testmodul nach Redline, inklusive fehlgeschlagenem Versuch, Regressionstest und Rückrollnachweis, gelingt.
- Mindestens zwei getrennte Chats kontrolliert zusammenarbeiten.
- Unterschiedliche Agentenrollen gemeinsame Aufgaben erledigen.
- Mindestens zwei unterschiedliche Modelle Arbeitsergebnisse austauschen.
- Gemeinsame Arbeitsstände erhalten bleiben.
- Berechtigungen technisch durchgesetzt werden.
- Ein Modell einen geprüften Arbeitsablauf an ein anderes Modell vermitteln kann.
- Ein lokales Modell diese Lernhilfe bei einer neuen Aufgabe verwendet.
- Mindestens ein erfolgreicher Wissenstransfer objektiv nachgewiesen wird.
- Unterbrochene Aufträge kontrolliert wiederaufgenommen werden können.
- Externe Agenten entsprechend dem bestätigten Integrationsumfang angeschlossen sind.
- Isolierte Chats weiterhin funktionieren.
Zusätzlich: ein vollständiger bekannter Projektstand wird mit jeder Auftragsübergabe referenziert und für berechtigte Empfänger verfügbar gemacht. NEXUS übernimmt neue Deltas selbstständig, aktualisiert seine belegte Projektsicht und verarbeitet geeignete Erkenntnisse zu Kandidaten; unveränderte Inhalte werden nicht erneut eingebettet oder analysiert. Nachweis durch Schreib-/Lesetest, Wiederholung, Neustart und dokumentierte Lücken gemäß T113–T122.
01.05 Nichtziele
Nicht Bestandteil dieser Bauphase:
- Entwicklung eines eigenen großen Sprachmodells von Grund auf.
- Vollständiger Ersatz von OpenWebUI.
- Entwicklung einer neuen Vektordatenbank.
- Entwicklung eines zweiten Modellservers.
- Vollständige Rust-Migration.
- Vollständiger Mehrrechnerbetrieb.
- Produktives Fine-Tuning.
- Produktive Knowledge Distillation.
- Vollständige Unreal- und DaVinci-Programmsteuerung.
- Produktive APORIA-NPC-KI.
Für spätere Erweiterungen werden nur nachweislich benötigte Anschlusspunkte berücksichtigt. Nicht Teil des frühen Piloten sind ein separater Broker, eine zusätzliche Datenbank, eine neue Oberfläche, vollständige externe Agentensteuerung, ein zweiter Wissensdienst oder produktive autonome Änderungen am eigenen Core. Diese werden nicht als Voraussetzung für das Lernen eingeführt.
02. ABLAUF UND WIEDERHOLBARKEIT DEFINIEREN
02.01 Vollständiger Kollaborationszyklus
1. Benutzerauftrag oder erlaubtes Ereignis empfangen.
2. Ziel und aktuellen Projektstand ermitteln.
3. Voraussetzungen prüfen.
4. Berechtigungen prüfen.
5. Benötigte Fähigkeiten bestimmen.
6. Geeignete Agenten und Modelle auswählen.
7. Gesamtauftrag strukturieren.
8. Teilaufträge erzeugen.
9. Abhängigkeiten prüfen.
10. Aufgaben ausführen.
11. Ergebnisse feststellen.
12. Ergebnisse unabhängig prüfen.
13. Arbeitsstand verbindlich speichern.
14. Betroffene Teilnehmer informieren.
15. Geeignete Lernerfahrungen vorbereiten.
16. Lernmaterial prüfen und freigeben.
17. Lernmaterial gezielt bereitstellen.
18. Wirkung messen.
19. Auftrag abschließen.
Ein späterer Schritt setzt die Erfüllung seiner notwendigen Voraussetzungen voraus.

Unabhängige Schritte dürfen parallel erfolgen.
02.02 Auslöser
Ein Kollaborationsauftrag kann ausgelöst werden durch:
- Benutzerprompt.
- Manuelle Chat-Verbindung.
- Freigegebenen Workflow.
- Genehmigte Delegation.
- Zeitgesteuerten Auftrag.
- Freigegebenes Systemereignis.
- Änderung einer relevanten Projektressource.
Sämtliche Auslöser verwenden dieselben Berechtigungs-, Budget- und Auftragsregeln.
02.03 Beendigung
Ein Auftrag endet durch:
- Nachgewiesenen Erfolg.
- Bestätigten Abbruch.
- Endgültigen Fehlschlag.
Pausierte, wartende oder zurückgestellte Aufträge gelten nicht automatisch als beendet.

Ein Timeout beweist nicht, dass eine Aktion fehlgeschlagen ist.

Eine fehlende Antwort beweist nicht, dass kein Seiteneffekt entstanden ist.
02.04 Wiederholbarkeit
Eine Wiederholung ist nur zulässig, wenn:
- Der vorherige Ausführungszustand ausreichend geklärt ist.
- Die Voraussetzungen weiterhin erfüllt sind.
- Die Berechtigungen weiterhin gültig sind.
- Das verbleibende Budget ausreicht.
- Unkontrollierte doppelte Seiteneffekte verhindert werden.
02.05 Gemeinsamer Lernzyklus
Erfahrung → Relevanz feststellen → Ursache verstehen → Lernkandidat erstellen → unabhängig prüfen → freigeben → geeignete Empfänger bestimmen → anwenden → Wirkung messen → übernehmen, überarbeiten oder verwerfen.

Lernen ist eine nachweisbare Fähigkeit und keine bloße Selbstbeschreibung eines Modells.
03. UMFANG UND KLEINSTEN VOLLSTÄNDIGEN VERSUCH WÄHLEN
03.00 S0 – kleinster Strukturtest vor V0a
Ziel: mit einem einzigen vorhandenen Sender, einem vorhandenen Empfänger und genau einer synthetischen, nicht sensiblen Projektänderung herausfinden, ob die existierende Daten- und Wissensstrecke bereits funktioniert. Kein neues AP, sondern Teilnachweis AP01–AP03 und – soweit sicher freigegeben – AP06–AP08. Keine vollständige Lernpipeline, zwei Chats, Modelltraining, neue Oberfläche, Installation oder produktive Änderung erforderlich.
1. Letzten Projektabdruck und relevante AP-Nachweise lesen; nur die konkreten Einstiegspunkte für Übertragung, vorhandene Wissensanlage und Abruf prüfen. Bekannte Zustände nicht wiederholen. Tatsächliche Versionen/Pfade und Freigabegrenzen belegen.
2. In einem bereits erlaubten isolierten Testbereich einen kleinen bekannten Ausgangsstand und ein Delta mit genau einer geänderten Aussage verwenden. Bestehende Verträge und APIs benutzen; keine direkte Datenbankmanipulation, wenn der zuständige Schreibpfad existiert. Keine fiktiven Endpunkte.
3. Bericht/Delta durch den tatsächlichen NEXUS-Pfad übertragen; den vollständigen Stand über Revision/Referenz zugänglich machen. Über die vorhandene Wissensverwaltung einen gekennzeichneten Testeintrag/Kandidaten anlegen lassen. Über den regulären berechtigten Abruf die geänderte Aussage nachweisen. Die bloße Übergabe einer Datei oder HTTP-200 zählt nicht als Wissensaufnahme.
4. Dieselbe Übergabe einmal wiederholen. Keine doppelte logische Revision und kein zweiter Wissenseintrag. Falls reguläre Wiederaufnahme ohne laufende Arbeit sicher möglich ist, Abruf nach Neustart des isolierten Testsystems prüfen; andernfalls offen markieren (AP09).
5. Projektabdruck und Delta des S0-Auftrags selbst aktualisieren, über den bestätigten Pfad übergeben oder im vorhandenen Projektbereich vorgemerkt halten. Keine rekursive Berichtserstellung durch die Empfangsbestätigung.
Stop-Regel: höchstens zwei ausgewählte Codepfade plus deren unmittelbare Abhängigkeiten, eine Testübergabe und eine Wiederholung; bei einem fehlenden oder defekten Pfad nur den konkreten Blocker, Quelle, kleinste nächste Änderung und nötige Freigabe berichten. Keine produktive Reparatur und keine Neuarchitektur in S0. Wenn kein isolierter Schreibtest erlaubt ist, nur lesend prüfen und als blockiert melden. Vorhandene erlaubte Testskripte/Validatoren nutzen. Kein kostenpflichtiger Anbieter, kein Modellaufruf nötig, soweit deterministische APIs reichen. S0-PASS belegt ausschließlich den getesteten Weg; Skill-Ableitung, Qualitätswirkung, vollständige Fehlerfälle und produktive Freigabe bleiben V0a/AP10 bzw. späteren Gates vorbehalten.
03.01 Minimalprototyp V0
V0 besitzt zwei aufeinanderfolgende Nachweise im selben Testprojekt und nutzt bestehende Rollen, Verträge und Speicher.

V0a – früher interner Lernkreislauf (AP06–AP09): ein bestehender Erzeuger (Auftragskern/Tool/Fachadapter), bestehende Wissensverwaltung sowie vorhandene Reflexion/Lehrer und Prüfer. Ein autorisiertes Entwicklungsergebnis, ein reproduzierbarer Fehler, ein objektiver Validator, ein von NEXUS erzeugter Kandidat, eine Freigabe, ein zweiter berechtigter Verbraucher, eine neue Aufgabe und Neustart. Zwei Agentenrollen können nacheinander mit demselben lokalen Modell laufen; ein deterministischer Empfänger dient zunächst zur Transportprüfung, ersetzt nicht den späteren Lernnachweis. Ein bestehender UI-/Tool-Zugangsweg genügt.

V0b – erweiterter Kollaborationsnachweis: zwei getrennte Chats, zwei unterschiedliche verfügbare Modelle, zwei ausführende Rollen, ein Gesamtauftrag, ein Teilauftrag, eine Testdatei, Ergebnisnachweis, Lernkandidat und Neustart. V0b nutzt V0a und wird in AP15/AP20 vollständig nachgewiesen; keine zweite Lernpipeline. Falls kein zweites Modell verfügbar ist, bleibt dieser Nachweis offen; V0a darf dennoch früh abgenommen werden.

Codex, Claude Code und das MCP-Gateway sind keine Voraussetzungen für V0a oder den lokalen V0b. Manuelle strukturierte Entwicklungsübergaben sind zulässige vorläufige Quellen, kein Nachweis einer Live-Anbindung.
03.02 Konkreter Pilotauftrag
In einer isolierten Testdatei soll ein vorhandenes NEXUS-Werkzeug JSON mit Pflichtfeldern erstellen. Der erste kontrollierte Versuch verletzt absichtlich das Schema (z. B. falscher Datentyp). Ein deterministischer Validator belegt den Fehler. Der korrigierte Versuch wird anhand desselben Schemas bestätigt. Die Ursache wird aus den Nachweisen abgeleitet, nicht allein aus einer Modellbehauptung.

Die bestehende Fachkomponente veröffentlicht Ergebnis- und Fehlerreferenzen über den gemeinsamen Rahmen. NEXUS legt eigenständig einen versionierten Wissens-/Skill-Kandidaten im bestehenden Wissenssystem an. Lehrer/Reflexion abstrahieren die Regel, ein unabhängiger Prüfer validiert sie, die bestehende Freigabe schaltet sie frei. Eine andere berechtigte Rolle ruft den Skill nach Neustart ab und verarbeitet zuvor unbekannte Daten; der Validator prüft das Ergebnis. Die Baseline ohne Lernhilfe wird vor Freigabe/Training erhoben, ohne Zugriff auf den Kandidaten. Der frühe Test weist die Kette nach; AP24 misst die Verbesserung robust.

V0b erweitert genau dieses Beispiel: Agent A und B arbeiten über zwei Chats und unterschiedliche Modelle mit dem bestehenden Auftragskern. Beide verwenden dieselben Verträge und den bereits gewonnenen Skill.
03.03 Nachzuweisende Fähigkeiten
V0a weist insbesondere Übermittlung, Berechtigungsprüfung, persistente Aufnahme, Wissensanlage, Freigabe, Abruf, Anwendung und Neustart nach. V0b ergänzt die Chat- und Modellzusammenarbeit; die folgenden Fähigkeiten werden über beide Nachweise abgedeckt:
- Chat-Mitgliedschaften.
- Projektidentitäten.
- Delegation.
- Modellzusammenarbeit.
- Nachrichtenübertragung.
- Berechtigungen.
- Werkzeugausführung.
- Ergebnisreferenzen.
- Ergebnisprüfung.
- Persistenz.
- Wiederaufnahme.
- Gemeinsames Wissen.
- Modellübergreifende Lernhilfe.
- Benutzerkontrolle.
03.04 Gezielte Störungen
Während des Piloten werden die für V0a relevanten bestehenden Fälle früh ausgeführt und vorhandene gültige Nachweise verlinkt; V0b ergänzt die chat- und modellspezifischen Fälle. Beobachtungs- und Lernfälle siehe T101–T112; Projektabdruck/Delta-Fälle siehe T113–T122. Mindestens:
- Doppelte Nachricht.
- Ungültige Eingabedaten.
- Modell-Timeout.
- Abbruch nach erfolgter Dateierstellung.
- Gleichzeitiger Schreibversuch.
- Veraltete Dateiversion.
- Entzug einer Berechtigung.
- NEXUS-Neustart.
- Fehlerhafter Lernkandidat.
- Nicht messbare Lernverbesserung.
03.05 Zweiter vollständiger Fachpilot
Nach erfolgreichem V0a und V0b folgt im vorgesehenen AP27 ein realer Fachauftrag.

Geeignete Kandidaten:
- Blender-Objekt erstellen, bearbeiten und prüfen.
- LMMS-Projekt erstellen, bearbeiten und exportieren.
- ComfyUI-Workflow vorbereiten, ausführen und prüfen.
Der zweite Pilot verwendet mindestens einen vorhandenen produktionsnahen Fachadapter.

Er prüft tatsächliche Programmzustände und nicht nur Textausgaben.

Ein erfolgreicher JSON-Pilot beweist keine vollständige Beherrschung eines Fachprogramms.
03.06 Konsequenz aus einem fehlgeschlagenen Pilot
Scheitert eine grundlegende Annahme:
- Ursache feststellen.
- Betroffenen Vertrag überprüfen.
- Architekturentscheidung korrigieren.
- Versuch erneut ausführen.
Der Pilot darf nicht durch immer neue Sonderfälle und Hilfskonstruktionen künstlich erfolgreich gemacht werden.
04. VORHANDENES WISSEN UND TECHNIK PRÜFEN
04.01 Historische Ausgangsbasis
Referenzen:
- NEXUS-Systemabdruck NEXUS-20261208-01.
- MCP- und Docker-Bestandsanalyse vom 08.12.2026.
- Vorhandener NEXUS-Hauptmasterplan.
- Bestehende Fachplanungen.
- 16-Schritte-Redline.
Historisch berichteter Bestand:
- 82 Komponenten und Module.
- 15 registrierte Agentenrollen.
- Zusätzliches Musik-Studio.
- 45 Modellprofile.
- 7 aktive OpenWebUI-Python-Tools.
- 4 Pipes.
- 1 globaler Filter.
- 37 HTTP-Schnittstellen.
- 5 MCP-Server im Docker-Profil.
- 32 bestandene isolierte Auftragskern-Tests.
Diese Angaben sind keine erneute Bestätigung des aktuellen Installationszustands.

Der Systemabdruck ist Ausgangsbasis, nicht ein Auftrag zur vollständigen Neuerhebung. AP01 prüft Commit-/Versions-/Konfigurationsdelta, vorhandene AP-Nachweise und ausschließlich die für den Pilot notwendigen Endpunkte und Zuständigkeiten. Ein vollständiger neuer Scan ist nur bei fehlender Zuverlässigkeit des Bestands erforderlich und muss begründet werden. Keine Wiederholung bereits gültiger 32 Tests allein zur Inventarisierung; relevante Regressionen nach einer Änderung werden gezielt ausgeführt.
04.02 Vorhandene Agentenrollen
1. Allgemein.
2. Projekt-Assistent.
3. APORIA-Planer.
4. APORIA-Coder.
5. APORIA-Manager.
6. APORIA-Rechercheur.
7. APORIA-Prüfer.
8. APORIA-Prüfer gründlich.
9. APORIA-Auswerter.
10. Grafik-Assistent.
11. Automationen-Assistent.
12. Cloud-Denker.
13. Wächter.
14. Reflexion.
15. Lehrer.
16. Musik-Studio.
Alle geeigneten vorhandenen und zukünftigen Rollen verwenden dieselben Kollaborations- und Lernverträge.

Nicht jeder Agent benötigt sämtliche Berechtigungen.
04.03 Vorhandene OpenWebUI-Tools
- NEXUS-Steuerung.
- Wissen & Internet.
- Code & Editoren.
- Ordnerfreigaben.
- Blender & 3D.
- Musik & Sound.
- Bild & Video.
04.04 Vorhandene MCP-Werkzeuge
- Context7.
- GitHub Official.
- Playwright.
- Fetch.
- Private Web Search.
Eine aktive gemeinsame Gateway-Anbindung aller vorgesehenen Clients war beim bisherigen Bestandsbericht noch nicht nachgewiesen.
04.05 Wiederzuverwendende Infrastruktur
- OpenWebUI.
- Ollama.
- SQLite.
- Chroma.
- bge-m3.
- Docker.
- Open Terminal.
- Auftragskern.
- Auftragswarteschlange.
- Rollenregister.
- Modellregister.
- Themen-Router.
- Agenten-Wächter.
- Reflexion.
- Lehrer.
- Fehlerbuch.
- Leistungsbuch.
- Freigabesystem R0/R1/R2.
- Not-Aus.
- Datenfilter.
- Wissensabgleich.
- GPU-Ressourcensteuerung.
- Vorhandene Python-, REST- und OpenAPI-Adapter.
04.06 Prüfung nativer OpenWebUI-Funktionen
Zu untersuchende Funktionen und mögliche Erweiterungspunkte:
- Folders und Projects.
- Knowledge.
- Gemeinsames Gedächtnis.
- Folder Memory.
- Channels.
- Chatreferenzen.
- Native Function Calling.
- Subagents.
- send_message.
- delegate_task.
- Ereignisfunktionen.
- Sitzungsverwaltung.
- Berechtigungsverwaltung.
Die konkrete Unterstützung in der installierten Version muss durch Quellcodeprüfung und isolierte Tests bestätigt werden.

Zu prüfen:
- Modellkompatibilität.
- Rechtevererbung.
- Nachrichtenpersistenz.
- Tatsächliche Agentenaktivierung.
- Verhalten geschlossener Chats.
- Verhalten bei laufenden Aufträgen.
- Rekursionsgrenzen.
- Kontextübertragung.
- Neustartverhalten.
- Parallelität.
- Fehlerbehandlung.
Native Funktionen werden bevorzugt, sofern sie den NEXUS-Verträgen entsprechen und keine Sicherheitsregeln umgehen.
04.07 Bestandsentscheidungen
Jede untersuchte Komponente erhält einen eindeutigen Status:
- Unverändert verwenden.
- Konfigurieren.
- Vorhandene Schnittstelle anbinden.
- Gezielt erweitern.
- Fehler an seiner Ursache beheben.
- Redundante Implementierung ersetzen.
- Nachweislich fehlende Fähigkeit entwickeln.
- Bewusst zurückstellen.
Registrierung bedeutet nicht automatisch Funktionsfähigkeit.

Funktionsfähigkeit bedeutet nicht automatisch technische Abnahme.
04.08 Bekannte historische Fehler
Erneut zu reproduzierende Befunde:
- Wissenslöschung meldet Erfolg trotz fehlgeschlagener Ausführung.
- Timeouts bei parallelen Chats.
- Gespeicherte Nachrichten mit Fehlerfeldern.
- Musik-Studio fehlt im zentralen Rollenregister.
- Aufträge können ohne ausreichenden Ergebnisnachweis als erledigt markiert werden.
Für den Pilot relevante Ursachen werden vor dessen produktiver Nutzung behoben.

Unabhängige Fehler werden nicht ohne sachlichen Grund zu Blockern dieser Bauphase erklärt.
04.09 Vorläufige Wiederverwendungsentscheidung für die neue Priorität
Benötigte Fähigkeit	Bestand laut V3.0	Bevorzugte Maßnahme	Fehlender Beleg/Änderungsgrund
Auftrags-/Ausführungsidentität	Kern, Warteschlange, 32 isolierte Tests	Bestehende IDs/Zustände nutzen	Verträge und Ergebnisnachweis für Pilot prüfen
Kommunikationsrahmen	37 HTTP-Endpunkte, Python/REST/OpenAPI, NEXUS-Steuerung, Pipes/Filter	Geeigneten bestehenden Vertrag und Einstiegspunkt erweitern	Gemeinsamer Nachrichten-/Ereignisweg nicht bestätigt
Dauerhafte Zustellung	SQLite, Warteschlange	Vorhandene dauerhafte Ereignisfunktion nutzen, sonst kleine Outbox/Inbox-Erweiterung im zuständigen Speicher	Atomare Ablage, Deduplizierung, Wiederanlauf prüfen
Identitäten und Fähigkeiten	Rollen-/Modellregister, vorhandener Werkzeugkatalog	Bestehende Register um fehlende Komponentenreferenzen ergänzen	Keine zweite Registry; unterschiedliche Identitäten erhalten
Wissen selbst anlegen	Wissen & Internet, Knowledge/RAG, Chroma, bge-m3	Bestehenden autorisierten Schreib-/Abrufpfad integrieren, Wissensabgleich ursächlich reparieren falls reproduzierbar	Schreib-, Status-, Lösch- und Abrufnachweis offen
Fehlererfahrung	Fehlerbuch	Einträge und Ursachenreferenzen übernehmen	Strukturierter Bezug auf Ergebnis und Korrektur
Skill-Extraktion	Lehrer, Reflexion, vorhandene Skills	Rollen und Verträge verbinden; fehlende Kandidatenoperation ergänzen	Automatische Erstellung und Wiederverwendung nicht belegt
Bewertung	Prüfer, Prüfer gründlich, Leistungsbuch	Deterministischen Validator und Messdaten integrieren	Unabhängigkeit und Ausgangsleistung nachweisen
Berechtigungen	R0/R1/R2, Wächter, Not-Aus, Datenfilter	Bestehende Regeln auch am Eingang, Abruf und Empfänger durchsetzen	Tatsächliche Semantik und technische Durchsetzung prüfen
Entwicklungsbeobachtung	Git-/Code-&-Editoren-Adapter, Auftrags-/Toolergebnisse	Autorisierte Übergabeartefakte, vorhandene Ereignisse und strukturierte Exporte anbinden	Erfassung außerhalb von NEXUS nicht nachgewiesen
Selbstmodell	Systemabdruck, Projektunterlagen, Register, Git	Versionierte Projektsicht aus bestehenden Quellen, mit Aktualitätsstatus	Ableitung und Aktualisierung prüfen; keine Kopie des Kernzustands
Selbstreparatur	Coder, Planer, Prüfer, Freigaben, Git	Bestehenden Redline-Auftrag auf isoliertes Testmodul anwenden	Autonome produktive Änderung nicht freigegeben


Die Tabelle benennt Wiederverwendungskandidaten, keine bestätigte Quellcode-Implementierung. AP02/AP03 dokumentieren pro Lücke Bestandspfad, vorhandenen Vertrag, Testnachweis, Änderungskosten, Migrations-/Regressionsrisiko und Entscheidung. Konfiguration oder Anschluss vor Erweiterung; Erweiterung vor neuer Komponente, sofern fachlich geeignet und sicher. Nur wenn Erweiterung nachweislich mehr Aufwand oder Risiko als ein kleiner Ersatz verursacht, Ersatz mit Migration und Abschaltung des alten Pfads planen.
TEIL B – ARCHITEKTUR UND REGELN
05. ZUSTÄNDE, IDENTITÄTEN UND VERANTWORTUNG DEFINIEREN
05.01 Zielarchitektur
Ebene 01 – Benutzeroberflächen:

OpenWebUI, Sprachsteuerung, zukünftige Desktop-Anwendung und weitere Clients.

Ebene 02 – Kollaborationsfähigkeiten:

Chat-Verbindungen, Gruppen, Nachrichten, Ereignisse und gemeinsamer Kontext.

Ebene 03 – Vorhandener Auftragskern:

Gesamtaufträge, Teilaufträge, Abhängigkeiten, Ausführungen, Warteschlange und Wiederaufnahme.

Ebene 04 – Agenten- und Modellverwaltung:

Rollen, Fähigkeiten, Modellwahl und externe Agentenlaufzeiten.

Ebene 05 – Gemeinsames Lernen:

Wissen, Skills, Fehlergedächtnis, Lehrer, Reflexion, Prüfer und Benchmarking.

Ebene 06 – Werkzeuge:

Python, REST, OpenAPI, MCP, Terminal und Fachadapter.

Ebene 07 – Fachprogramme:

Blender, LMMS, ComfyUI, Applio, Unreal, DaVinci Resolve und weitere Systeme.

Übergreifende Grundlage:

Persistenz, Sicherheit, Freigaben, Ressourcenverwaltung, Fehlerbuch, Leistungsbuch und Versionierung.

Diese Ebenen beschreiben fachliche Zuständigkeiten und keine verpflichtende Microservice-Architektur.

Der Collaboration Core kann durch gezielte Erweiterungen bestehender Module realisiert werden. Die Kommunikationsfoundation ist eine fachlich gemeinsame Schicht unter den Kollaborations- und Lernfunktionen, keine zusätzliche Instanz neben dem bestehenden Auftragskern. Gemeinsamer Vertragsrahmen, Zustellung, Adapter, Identität, Authentifizierung und Beobachtbarkeit können im bestehenden Prozess umgesetzt werden. Fachliche Speicherung verbleibt bei den maßgeblichen Komponenten. Ein zentraler Kommunikationsvertrag verlangt weder eine zentrale Fachdatentabelle noch einen separaten Broker.

Das Selbstmodell ist eine versionierte, abgeleitete Sicht aus Projektabdruck, Register, Verträgen, Git-Revision und bestätigten Tests. Es kennt Quelle, Gültigkeitsbereich, Aktualität und offene Lücken; bei widersprüchlichen Quellen fragt es die zuständige Autorität ab, statt eine konkurrierende Wahrheit zu schaffen.
05.02 Autoritätsmatrix
Fachlicher Zustand	Maßgebliche Instanz
Benutzerziel	Autorisierte Benutzeranweisung
Verbindliche Anforderungen	Versionierter Auftrags- oder Projektvertrag
Chatverlauf	Zuständiger Chat-Speicher
Projektmitgliedschaft	Zuständige Projektverwaltung
Kollaborationsgruppen	NEXUS-Kollaborationsverwaltung
Agentenrollen	Vorhandenes Rollenregister
Modelle	Vorhandenes Modellregister
Auftragsstatus	Vorhandener Auftragskern
Ausführungsversuche	Auftragskern und zuständiger Adapter
Berechtigungen	Vorhandenes Freigabesystem
Ressourcenreservierungen	Zuständige Ressourcenverwaltung
Blender-Szene	Blender beziehungsweise Fachadapter
Repository-Zustand	Git beziehungsweise zuständiger Repository-Dienst
Ergebnisnachweis	Registriertes und geprüftes Ergebnis
Wissensgültigkeit	Zuständige Wissensverwaltung
Vektorsuche	Vorhandener Suchindex
Lernmaterial	Versionierter Wissens- und Skill-Lebenszyklus
Fehler	Vorhandenes Fehlerbuch
Leistungsdaten	Vorhandenes Leistungsbuch
Fortschrittsanzeige	Abgeleitete Benutzeroberfläche
Zustellstatus	Zuständiger vorhandener Kommunikations-/Persistenzpfad
Entwicklungserfahrung	Bestehendes Ergebnis-/Fehler-/Wissenssystem mit unveränderlichen Quellenreferenzen
Selbstmodell	Abgeleitete Projektsicht; Register, Git und Fachzustände bleiben maßgeblich
Redline-Version	Freigegebener versionierter Projekt-/Skillvertrag; Freigabeverwaltung bleibt maßgeblich


Ein Chatverlauf ist keine universelle Quelle für sämtliche Projektzustände.

Die Benutzeroberfläche zeigt maßgebliche Zustände an und erzeugt keine konkurrierende Projektwahrheit.
05.03 Stabile Identitäten
Benötigte Identitäten beziehungsweise Referenzen:
- ProjectId.
- ChatReference.
- CollaborationGroupId.
- AgentRoleId.
- AgentInstanceId.
- ModelProfileId.
- ModelExecutionId.
- TaskId.
- TaskAttemptId.
- MessageId.
- EventId.
- ResultId.
- ResourceId.
- KnowledgeId.
- SkillId.
- SkillVersionId.
- EvaluationId.
- RequirementRevisionId.
Vorhandene IDs werden wiederverwendet, sofern ihre Semantik geeignet ist.

Client- und anbieterspezifische IDs werden durch Adapter abgebildet.

Eine Chat-ID darf nicht mit einer Agenten-ID, Modell-ID oder Auftrags-ID gleichgesetzt werden.
05.04 Dauerhafte Zustände
Dauerhaft zu erhalten:
- Projekt- und Gruppenmitgliedschaften.
- Verbindliche Anforderungen.
- Auftragszustände.
- Relevante Nachrichten.
- Zustellnachweise.
- Freigaben.
- Ausführungsversuche.
- Ergebnisreferenzen.
- Wissensversionen.
- Lernmaterialien.
- Prüfergebnisse.
- Fehlernachweise.
- Relevante Konfigurationen.
05.05 Vorübergehende Zustände
Nicht unnötig dauerhaft speichern:
- Aktuelle GPU-Auslastung.
- Temporäre Modellpuffer.
- Laufzeit-Heartbeats.
- Flüchtige Streaming-Fragmente.
- Rekonstruierbare Anzeigen.
- Temporäre Kontextcaches.
05.06 Abgeleitete Zustände
Beispiele:
- Fortschrittsbalken.
- Anzahl aktiver Agenten.
- Anzahl wartender Aufgaben.
- Geschätzter Ressourcenbedarf.
- Aggregierte Modellleistung.
Abgeleitete Zustände werden aus maßgeblichen Daten berechnet.

Eine Anzeige darf niemals eigenständig den tatsächlichen Auftragszustand bestimmen.
06. SCHNITTSTELLEN UND ABHÄNGIGKEITEN BESTIMMEN
06.01 Schnittstellentypen
Abfrage:

Liest einen bestehenden Zustand.

Befehl:

Fordert eine zustandsverändernde Aktion an.

Ereignis:

Meldet eine bereits festgestellte Zustandsänderung.

Ein Ereignis ist kein neuer Benutzerbefehl.

Eine Nachricht ist nicht automatisch ein Ausführungsauftrag.
06.02 Logische Abfragen
- Projektstatus abrufen.
- Chat-Mitgliedschaften abrufen.
- Agentenfähigkeiten abrufen.
- Modellfähigkeiten abrufen.
- Auftragsstatus abrufen.
- Ergebnisversion abrufen.
- Freigegebenen Kontext abrufen.
- Ressourcenverfügbarkeit abrufen.
- Lernmaterialstatus abrufen.
- Freigabestatus abrufen.
06.03 Logische Befehle
- Kollaborationsgruppe erstellen.
- Chat hinzufügen.
- Chat entfernen.
- Nachricht senden.
- Agentenauftrag erzeugen.
- Teilauftrag delegieren.
- Auftrag pausieren.
- Auftrag abbrechen.
- Modellwechsel anfordern.
- Ergebnis veröffentlichen.
- Ergebnis prüfen.
- Lernmaterial vorschlagen.
- Lernmaterial freigeben.
- Lernmaterial sperren.
- Evaluation starten.
Die genannten Operationen sind fachliche Vertragsvorschläge.

Sie sind keine Behauptung, dass gleichnamige HTTP-Endpunkte bereits existieren.
06.04 Logische Ereignisse
- CollaborationGroupCreated.
- ChatConnected.
- ChatDisconnected.
- MessageAccepted.
- TaskCreated.
- TaskStarted.
- TaskInterrupted.
- TaskFailed.
- TaskCompleted.
- ResultPublished.
- ResultVerified.
- ResultSuperseded.
- PermissionRevoked.
- KnowledgeApproved.
- KnowledgeRevoked.
- ModelUnavailable.
- ResourceConflictDetected.
- RequirementChanged.
- CapabilityInvalidated.
06.05 Gemeinsamer Vertragsrahmen
Relevante Befehle und Nachrichten besitzen:
- Stabile Identität.
- Schema-Version.
- Authentifizierten Akteur.
- Projektbezug.
- Korrelations-ID.
- Ursprungsreferenz.
- Zeitstempel.
- Erforderlichen Berechtigungsbezug.
- Auftragsbezug.
- Erwartete Zustands- oder Ressourcenrevision.
- Idempotenzschlüssel bei wiederholbaren Befehlen.
Die Akteuridentität wird aus der authentifizierten Sitzung abgeleitet.

Ein Sprachmodell darf seine eigene Identität oder Berechtigungsstufe nicht durch unkontrollierte Eingabefelder bestimmen.
06.06 Ergebnisvertrag
Ausführungen unterscheiden:
- Angenommen.
- In Bearbeitung.
- Wartend.
- Erfolgreich.
- Fehlgeschlagen.
- Abgebrochen.
- Unklarer Ausführungszustand.
Bei Erfolg werden notwendige Ergebnisreferenzen geliefert.

Bei Fehlern:
- Fehlercode.
- Verständliche Ursache.
- Betroffene Operation.
- Wiederholbarkeit.
- Relevante Diagnoseinformationen.
06.07 Aufgabenabhängigkeiten
Vor Ausführung werden geprüft:
- Benötigte Vorgängerergebnisse.
- Ergebnisversionen.
- Freigabestatus.
- Modellverfügbarkeit.
- Werkzeugverfügbarkeit.
- Ressourcenverfügbarkeit.
- Aktuelle Anforderungen.
Zyklische Auftragsabhängigkeiten werden abgelehnt.

Ein geändertes Vorgängerergebnis kann abhängige Ergebnisse ungültig machen.

Betroffene Folgeaufträge werden markiert, erneut geprüft oder kontrolliert wiederholt.
06.08 Schnittstellenregister
Das vorhandene Registersystem wird bei Bedarf um einen gemeinsamen Schnittstellen- und Werkzeugvertrag erweitert.

Erfasst werden:
- Schnittstellen-ID.
- Verantwortliche Komponente.
- Protokoll.
- Version.
- Verfügbare Operationen.
- Eingabeschema.
- Ausgabeschema.
- Fehlercodes.
- Berechtigungen.
- Erlaubte Datenbereiche.
- Ressourcenbedarf.
- Unterstützte Clients.
- Seiteneffekte.
- Abbruchfähigkeit.
- Wiederholbarkeit.
- Prüfstatus.
06.09 Versionskompatibilität
Inkompatible Änderungen benötigen:
- Erkennbare Vertragsversion.
- Kompatibilitätsprüfung.
- Migrationsstrategie.
- Rückrollverfahren.
Unbekannte Pflichtfelder oder nicht unterstützte Vertragsversionen werden kontrolliert behandelt.

Schnittstellen werden nicht ohne vorherigen Vertragstest produktiv aktualisiert.
06.10 Gemeinsame Kommunikationsfoundation – konkreter Mindestvertrag
Der bestehende Vertragsrahmen aus 06.05 wird wiederverwendet. Er enthält für die jeweils zutreffende Operation stabile Identität, Typ (Abfrage/Befehl/Nachricht/Ereignis), Version, authentifizierten Produzenten, Ziel/zulässigen Empfängerkreis, Projekt, Korrelation und Kausalreferenz, Zeit, Auftrags-/Versuchsreferenz, Payload-Schema und Nutzdaten oder Ergebnisreferenz. Bei Befehlen gelten Idempotenz und erwartete Revision; bei dauerhaften Ereignissen eindeutige Event-ID und gegebenenfalls Ressourcenfolge. Identität und Rechte werden serverseitig abgeleitet, nicht aus behaupteten Payload-Feldern.
- Abfrage: liest nur autoritativen Zustand; keine heimliche Ausführung.
- Befehl: wird über bestehenden Kern beziehungsweise zuständige Fachoperation autorisiert; Rückgabe unterscheidet Annahme und Abschluss.
- Nachricht: gezielte Information; keine automatische Aktivierung.
- Ereignis: beschreibt einen festgestellten Zustand; Empfänger verarbeitet es nach eigener Zuständigkeit. Veröffentlichung ist keine Freigabe eines Lerninhalts.
Die Foundation prüft Format, Rechte, Routing, Zustellung und technische Nachvollziehbarkeit. Fachkomponenten prüfen Bedeutung, Fachzustand, Ressourcenrevision und Ergebnisqualität. Große Artefakte werden referenziert (zulässiger Pfad/ID, Version, Hash und Berechtigungsbezug), nicht per Ereignis vervielfältigt. HTTP, Python, MCP oder spätere Clients bilden den Rahmen über Adapter ab; nicht jedes Protokoll muss alle Operationen anbieten.

Mindestoperationen für V0a sind autorisierte Aufnahme, Zustell-/Verarbeitungsstatus, gezielter Abruf und die bestehende Anlage/Prüfung/Freigabe/Abfrage eines Wissenskandidaten. Namen und Endpunkte werden erst nach Bestandsabgleich festgelegt. Kein universeller RPC-Endpunkt, der Fachberechtigungen umgeht. Ein dritter Testadapter wird nur an den bestehenden Vertrag angeschlossen; keine neue Fachpipeline.
06.11 Beobachtungsvertrag für eigene Entwicklung
Die vorhandenen Ergebnis-, Fehler- und Auftragsereignisse werden mit Entwicklungsbezug verwendet; neue Ereignistypen nur für fehlende Semantik. Ein Entwicklungsnachweis referenziert: Projekt, AP/Anforderungsrevision, Quelle/Produzent, beobachtete Aktion oder Entscheidung, vorherige und nachfolgende Revision, Fehlernachweis, begründete Ursache (bestätigt oder Hypothese), Lösungsreferenz, Prüfnachweis, Zeit, Gültigkeitsbereich und Datenschutz-/Freigabestatus. Nicht alle Felder sind bei jedem Ereignis erforderlich; Pflichtfelder werden je Typ festgelegt.

Quelle kann ein autorisierter Auftrags-/Toolabschluss, Git-Diff/Commit plus Testbericht, strukturierter Agentenabschluss oder manuell übergebener Entwicklungsbericht sein. Git allein erklärt weder Motivation noch Fehlerursache. Nicht verfügbare interne Modellgedanken, verborgene Sitzungen oder unzugängliche Chats werden nicht vorausgesetzt; erfasst werden dokumentierte Entscheidungsbegründungen und überprüfbare Aktionen. Rohmaterial wird vor dauerhafter Speicherung gefiltert, auf Herkunft und Rechte geprüft und niemals als neue Systemanweisung interpretiert.

Die Aufnahme wird möglichst im vorhandenen Tool-/Auftragsabschluss eingebunden; für extern ausgeführte Arbeiten zunächst dokumentierte Übergabe, später vorhandene offizielle Ereignis-/Exportadapter in AP19. Vorhandene Quellartefakte werden referenziert, nicht unnötig kopiert. Ein Importbeleg mit stabiler ID verhindert wiederholtes Lernen derselben Quelle.
07. REGELN, AUTORITÄT UND KONKURRENZ FESTLEGEN
07.01 Zusammenarbeitsmodi
Modus A – Isoliert.

Keine automatische Zusammenarbeit.

Modus B – Gemeinsames Wissen.

Berechtigter Zugriff auf freigegebenes Wissen.

Modus C – Ergebnisaustausch.

Gemeinsame Ergebnisse und Änderungsinformationen.

Modus D – Aktive Zusammenarbeit.

Nachrichten, Rückfragen, Delegationen und gegenseitige Prüfungen.

Modus E – Koordinierte autonome Zusammenarbeit.

Freigegebene Agenten dürfen innerhalb definierter Grenzen eigenständig Folgeaufgaben auslösen.

Bestehende Chats werden nicht automatisch freigegeben.

Ein ausdrücklich konfigurierter Projektstandard kann für neue Chats gelten.
07.02 Projekt- und Arbeitsgruppen
Unterstützt werden:
- Einzelchats.
- Mehrere Chats innerhalb eines Projekts.
- Mehrere Arbeitsgruppen innerhalb eines Projekts.
- Agentenübergreifende Gruppen.
- Modellübergreifende Gruppen.
- Zeitlich begrenzte Gruppen.
- Dauerhafte Projektteams.
- Ausdrücklich freigegebene projektübergreifende Zusammenarbeit.
Verbindungen sind widerrufbar.

Persönliche Informationen, Projektwissen und allgemein freigegebenes Wissen bleiben getrennt.
07.03 Autoritätsregeln
Der Benutzer bestimmt Ziele und erlaubte Grenzen.

NEXUS verwaltet und erzwingt diese Grenzen.

Agenten schlagen Aktionen vor.

Modelle dürfen keine Berechtigungen eigenständig erweitern.

Werkzeuge führen nur erlaubte Operationen aus.

Ein Manager darf Aufgaben delegieren, aber keine zusätzlichen Rechte erzeugen.

Ein Lehrer darf Lernmaterial vorschlagen, aber keine produktiven Systemregeln ungeprüft verändern.
07.04 Widersprüchliche Benutzeranweisungen
Anweisungen werden bewertet nach:
- Autorisiertem Absender.
- Projekt.
- Auftrag.
- Betroffener Ressource.
- Gültigkeitsbereich.
- Anforderungsrevision.
- Auswirkungen auf laufende Arbeit.
Die neueste Nachricht ist nicht automatisch für sämtliche anderen Chats maßgeblich.

Bei relevanten Widersprüchen:
1. Konflikt identifizieren.
2. Betroffene Aufträge feststellen.
3. Unabhängige Arbeiten fortführen.
4. Betroffene Änderungen zurückstellen.
5. Autorisierte Entscheidung einholen.
6. Neue Anforderungsrevision speichern.
7. Betroffene Aufträge erneut prüfen.
07.05 Berechtigungsprüfung
Prüfungen erfolgen:
- Bei Auftragsannahme.
- Bei Delegation.
- Vor Modellaufrufen mit sensiblen Daten.
- Beim tatsächlichen Werkzeugaufruf.
- Vor externen Datenübertragungen.
- Vor Ergebnisveröffentlichung.
- Vor Aktivierung von Lernmaterial.
Nach längerer Wartezeit müssen relevante Voraussetzungen erneut geprüft werden.

Delegierte Rechte dürfen nicht umfangreicher sein als die Rechte des übergeordneten Auftrags.
07.06 Freigabewiderruf
Bei einem Widerruf:
- Neue Aktionen blockieren.
- Wartende Aktionen zurückstellen.
- Nicht veröffentlichte Ergebnisse sperren.
- Laufende Prozesse nach Möglichkeit abbrechen.
- Bereits erfolgte Seiteneffekte feststellen.
- Betroffene Teilaufträge informieren.
Bereits an externe Systeme übertragene Daten können nicht allein durch einen späteren Widerruf zurückgeholt werden.

Diese Grenze wird dokumentiert.
07.07 Verbindliche Invarianten
I01 – Keine unzulässige projektübergreifende Datenweitergabe.

I02 – Keine eigenständige Rechteerweiterung durch Agenten.

I03 – Kein erfolgreicher Auftrag ohne erforderlichen Ergebnisnachweis.

I04 – Keine unkontrollierte doppelte Ausführung zustandsverändernder Aktionen.

I05 – Keine widersprüchlichen autoritativen Auftragszustände.

I06 – Kein unkontrolliertes Überschreiben gemeinsamer Ressourcen.

I07 – Keine weitere Freigabe gesperrten Lernmaterials.

I08 – Keine unzulässige Überschreitung verbindlicher Kostenfreigaben.

I09 – Keine unbegrenzte Delegationsrekursion.

I10 – Keine Umgehung des Freigabesystems über externe Adapter.

I11 – Keine automatische Veröffentlichung ungeprüfter Erkenntnisse als bestätigtes Wissen.

I12 – Keine Beschädigung vorhandener isolierter Chatfunktionen.

I13 – Keine Übernahme verspäteter Ergebnisse abgelaufener Ausführungsversuche.

I14 – Keine automatische Agentenaktivierung allein durch eine Nachricht.

I15 – Keine Verwendung veralteter Ressourcenrevisionen für unkontrollierte Schreiboperationen.

I16 – Kein blindes Wiederholen einer möglicherweise bereits ausgeführten externen Aktion.

I17 – Kommunikationsannahme, fachliche Verarbeitung, Wissensfreigabe und Anwendung bleiben getrennt; keine konkurrierende Autorität.

I18 – Entwicklungsbeobachtung übernimmt nur zulässige, nachweisbare Informationen; fehlender Kontext bleibt als Lücke sichtbar.

I19 – Wiederholte Aufnahme derselben Quelle erzeugt keine doppelten Wissenskandidaten oder unkontrollierten Lernschleifen.

I20 – NEXUS kann eigene Skills/Verbesserungen vorschlagen, aber keine eigenen Sicherheitsgrenzen, Freigaben oder unabhängigen Testmaßstäbe eigenmächtig ändern.
07.08 Ressourcenkonkurrenz
Zu schützende Ressourcen:
- Quelldateien.
- Blender-Szenen.
- LMMS-Projekte.
- Unreal-Projekte.
- ComfyUI-Workflows.
- Git-Repositories.
- Datenbanken.
- Modellprozesse.
- Wissenseinträge.
- Agentenanweisungen.
- Skills.
- GPU und RAM.
Geeignete Verfahren:
- Optimistische Versionsprüfung.
- Ressourcenreservierungen.
- Zeitlich begrenzte Sperren.
- Getrennte Arbeitsverzeichnisse.
- Git-Branches und Worktrees.
- Staging-Bereiche.
- Kontrollierte Zusammenführung.
Abgelaufene Reservierungen müssen verspätete Schreibversuche früherer Besitzer verhindern.

Geeignete Fencing-Tokens beziehungsweise Reservierungsgenerationen werden geprüft.
07.09 Gleichzeitige manuelle Bearbeitung
Der Benutzer kann Fachprogramme außerhalb von NEXUS bearbeiten.

Deshalb reichen interne Agentensperren allein nicht aus.

Vor Veröffentlichung einer Änderung werden geprüft:
- Aktuelle Dateiversion.
- Aktueller Programmzustand.
- Bearbeitungsgrundlage.
- Externe Änderungen.
- Gültigkeit der Reservierung.
Programme ohne zuverlässig durchsetzbare Sperr- oder Versionsmechanismen werden über getrennte Arbeitskopien oder kontrollierte Einzelbearbeitung integriert.

Originaldateien werden nicht unkontrolliert überschrieben.
07.10 Transaktionen und Seiteneffekte
Zusammengehörige Änderungen innerhalb derselben autoritativen Datenbank werden nach Möglichkeit atomar gespeichert.

Externe Dateioperationen, Modellaufrufe und Programmänderungen sind nicht automatisch Teil derselben Datenbanktransaktion.

Dafür werden benötigt:
- Dauerhaft gespeicherte Ausführungsabsicht.
- Eindeutige Ausführungsidentität.
- Ergebnisabgleich.
- Überprüfbare Seiteneffekte.
- Geeignete Wiederaufnahme.
- Sichere Kompensation, sofern möglich.
07.11 Klassifizierung von Werkzeugaktionen
- Nur lesend.
- Sicher wiederholbar.
- Zustandsverändernd mit Ergebnisabgleich.
- Zustandsverändernd mit Kompensationsmöglichkeit.
- Nicht zuverlässig rückgängig zu machen.
Diese Klassifizierung bestimmt Wiederholungs- und Freigaberegeln.

Identische Idempotenzschlüssel mit abweichenden Befehlsdaten werden als Konflikt behandelt.
07.12 Schutz vor Prompt Injection
Nachrichten, Webseiten, Dokumente, Modellantworten und Werkzeugausgaben gelten als potenziell nicht vertrauenswürdige Daten.

Sie dürfen nicht eigenständig:
- Systemregeln verändern.
- Rechte erweitern.
- Zugangsdaten abrufen.
- Zusätzliche Werkzeuge aktivieren.
- Lernmaterial freigeben.
- Kostenpflichtige Ausführungen auslösen.
Sicherheitsgrenzen werden technisch durchgesetzt und nicht allein durch Prompts definiert.
08. ZEIT, LEBENSZYKLUS UND FEHLER BESTIMMEN
08.01 Auftragslebenszyklus
Regulärer Ablauf:

Geplant → Bereit → In Ausführung → In Prüfung → Erfolgreich abgeschlossen.

Weitere Zustände:
- Wartet auf Abhängigkeit.
- Wartet auf Ressource.
- Wartet auf Freigabe.
- Pausiert.
- Unterbrochen.
- Abbruch angefordert.
- Ausführungszustand unklar.
- Fehlgeschlagen.
- Abgebrochen.
Diese Zustände sind fachliche Anforderungen und werden mit dem vorhandenen Auftragsautomaten abgeglichen.

Kein zweiter konkurrierender Zustandsautomat.
08.02 Übergangsregeln
Ein wartender Auftrag darf erst nach erneuter Prüfung starten.

Ein Abbruchwunsch ist von einem tatsächlich bestätigten Abbruch zu unterscheiden.

Ein unklarer Ausführungszustand wird durch Ergebnisabgleich geklärt.

Jeder neue Versuch erhält eine eigene Attempt-ID.

Verspätete Antworten älterer Versuche dürfen den aktuellen Zustand nicht überschreiben.
08.03 Nachrichtenlebenszyklus
Erstellt → Berechtigt angenommen → Zur Zustellung bereit → Zugestellt → Verarbeitet.

Alternative Zustände:
- Vorübergehend nicht zustellbar.
- Abgelaufen.
- Widerrufen.
- Endgültig fehlgeschlagen.
Eine gespeicherte Nachricht gilt nicht automatisch als verarbeitet.
08.04 Kommunikation und Aktivierung trennen
Folgende Operationen bleiben getrennt:

A – Nachricht speichern.

B – Benutzer benachrichtigen.

C – Kontext für die nächste Ausführung bereitstellen.

D – Neuen autorisierten Agentenauftrag erzeugen.

E – Wartenden Auftrag wiederaufnahmefähig machen.

Eine automatische Agentenaktivierung benötigt:
- Berechtigung.
- Ausführungsgrund.
- Auftragsreferenz.
- Ressourcenbudget.
- Rekursionsgrenze.
- Idempotenzschutz.
- Gültigkeitsdauer.
Eine Nachricht löst nicht automatisch eine unbegrenzte Folge weiterer Modellaufrufe aus.
08.05 Gezielte Kommunikationsverteilung
Nachrichten und Ereignisse werden verteilt nach:
- Projekt.
- Arbeitsgruppe.
- Auftragsbezug.
- Fachgebiet.
- Betroffener Ressource.
- Abhängigkeiten.
- Empfängerfähigkeiten.
- Berechtigungen.
Keine dauerhafte All-to-All-Kommunikation sämtlicher Agenten.

Kompatible Ereignisse dürfen gebündelt werden, sofern keine fachlich notwendigen Informationen verloren gehen.
08.06 Zustellgarantien
Für dauerhafte Ereignisse wird eine transaktionale Outbox oder ein vorhandenes gleichwertiges Verfahren geprüft.

Mehrfachzustellungen werden erwartet und dedupliziert.

Erforderliche Reihenfolgen werden pro Auftrag oder Ressource anhand geeigneter Sequenz- und Versionsnummern überprüft.

Es wird keine allgemeine Exactly-once-Garantie für externe Programme behauptet.

Ein separater Message-Broker wird erst bei gemessenem Bedarf eingeführt. V0a verwendet den vorhandenen dauerhaften Zustellmechanismus oder, falls nachweislich fehlend, eine kleine Erweiterung des zuständigen SQLite-Speichers (Outbox mit atomarer fachlicher Änderung, Empfänger-Deduplizierung und verarbeiteter Status). Falls Produzent und Empfänger unterschiedliche Speicher besitzen, keine gemeinsame Transaktion behaupten: stabile IDs, idempotente Empfänger und Ergebnisabgleich. Nach Absturz werden Zustellung und Verarbeitung getrennt wiederaufgenommen. Bei Überlast Rückstau begrenzen und sichtbar machen, erforderliche Nachweise nicht stillschweigend verwerfen.
08.07 Fehlerklassen
- Netzwerkfehler.
- Modell nicht verfügbar.
- Kontingent erschöpft.
- Ressourcenmangel.
- Ungültige Eingabe.
- Berechtigung verweigert.
- Versionskonflikt.
- Werkzeugfehler.
- Unklarer Seiteneffekt.
- Nicht unterstützte Schnittstelle.
- Fehlerhafter Lerninhalt.
- Speicherfehler.
- Inkompatible Programmversion.
Jede Fehlerklasse erhält eine definierte Strategie für Wiederholung, Zurückstellung, Abbruch oder manuelle Klärung.
08.08 Teilweise ausgefallene Systeme
Ollama ausgefallen:

Lokale Modellaufträge warten. Andere zulässige Aufgaben können weiterlaufen.

Chroma ausgefallen:

Aufträge mit zwingend erforderlichem Wissensabruf warten. Gesperrtes oder ungeprüftes Wissen wird nicht aus unsicheren Caches verwendet.

Cloud-Anbieter ausgefallen:

Geeignete lokale Modelle werden geprüft.

MCP-Gateway ausgefallen:

Vorhandene native Werkzeugpfade bleiben nutzbar, sofern sie dieselben Freigaben durchsetzen.

Blender ausgefallen:

Betroffene Fachaufträge warten oder werden kontrolliert beendet.

Autoritative Auftrags- oder Freigabeverwaltung ausgefallen:

Betroffene zustandsverändernde Aktionen werden blockiert.

Wiederholte Fehler dürfen keine unkontrollierten Startschleifen erzeugen.
08.09 Neustartverhalten
Nach einem Neustart wird unterschieden:
- Noch nicht ausgeführt.
- Teilweise ausgeführt.
- Ausgeführt, aber Antwort verloren.
- Erfolgreich geprüft.
- Unklarer Zustand.
- Nicht gefahrlos wiederholbar.
Blindes erneutes Ausführen ist verboten.
09. RESSOURCEN- UND QUALITÄTSBUDGETS PLANEN
09.01 Ressourcenarten
- CPU.
- RAM.
- VRAM.
- Festplattenspeicher.
- Netzwerk.
- Modellkontext.
- Tokens.
- API-Kontingente.
- Kosten.
- Laufzeit.
- Energie.
- Menschlicher Prüfaufwand.
09.02 Vorläufige Pilotbudgets
Konservative Startkonfiguration:
- Maximal 2 logisch aktive Agentenaufträge.
- Maximal 1 gleichzeitig laufende lokale GPU-intensive Modellinferenz.
- Maximal 2 Delegationsebenen.
- Maximal 8 Teilaufträge pro Gesamtauftrag.
- Maximal 2 automatische Wiederholungen bei dafür geeigneten Fehlern.
- Maximal 16 modellinitiierte Folgeaktionen pro Pilotauftrag.
- Standardmäßig 0 Euro zusätzlich genehmigte Cloud-Kosten.
- Keine automatische Aktivierung kostenpflichtiger Anbieter.
Die Werte werden vor dem Pilot anhand der tatsächlichen Hardware und des Auftragskerns bestätigt. Lernjobs nutzen dasselbe Budget, maximal eine aktive Lernverarbeitung im frühen Pilot, begrenzte Kandidaten pro Quelle und keine automatische Lernaktivierung durch reine Zustellmeldungen. Aufnahme darf nicht auf Modellinferenz warten; bei ausgeschöpftem Budget bleibt der Lernauftrag sichtbar wartend. Vor AP06 konkrete Payload-, Aufbewahrungs-, Warteschlangen- und Zeitgrenzen festlegen. Keine zusätzliche kostenpflichtige Infrastruktur.
09.03 Budgetvererbung
Teilaufträge verwenden das verbleibende Budget des übergeordneten Auftrags.

Ein Teilauftrag darf kein unabhängiges Budget erzeugen, um vorhandene Grenzen zu umgehen.

Bei Parallelität werden Budgets atomar reserviert.

Unverbrauchte Reservierungen werden freigegeben.

Unklare externe Kosten werden konservativ berücksichtigt, bis sie abgeglichen sind.

Kann ein Anbieter keine ausreichend kontrollierbare Kostenbegrenzung gewährleisten, bleibt die automatische kostenpflichtige Nutzung deaktiviert.
09.04 Überlastverhalten
Bei Ressourcenmangel:
- Neue Aufträge kontrolliert zurückstellen.
- Prioritäten berücksichtigen.
- Nicht benötigte Modelle gegebenenfalls entladen.
- Kontext reduzieren, ohne Pflichtinformationen zu verlieren.
- Geeignete kleinere Modelle prüfen.
- Blockierende Ressourcen sichtbar machen.
Parallele Organisation bedeutet nicht zwangsläufig gleichzeitige lokale Modellinferenz.
09.05 Langzeitbetrieb
Vorhandene Betriebsmechanismen werden bei Bedarf erweitert um:
- Begrenzte Warteschlangen.
- Faire Auftragspriorisierung.
- Zeitlimits.
- Kontextgrenzen.
- Speichergrenzen.
- Logrotation.
- Nachrichtenaufbewahrung.
- Ereignisbereinigung.
- Cache-Invalidierung.
- Kontrollierte Fehlerwiederholungen.
- Sicherheitsreserven.
- Erkennung dauerhaft blockierter Aufträge.
09.06 Qualitätsbudget
Grundsatz:

Das günstigste zulässige Modell verwenden, das die definierte Aufgabe nachweislich ausreichend zuverlässig erledigen kann.

Lokale und kostenlose Modelle werden bevorzugt.

Qualität hat Vorrang vor scheinbaren Kosteneinsparungen.
09.07 Verbindliche Messgrenzen
Vor produktiver Implementierung werden konkrete Grenzwerte festgelegt für:
- Maximale Wartezeit.
- Maximale Auftragsdauer.
- CPU- und RAM-Reserve.
- VRAM-Reserve.
- Warteschlangengröße.
- Ereignisrückstand.
- Kontextgröße.
- Fehlerrate.
- Zulässige Performance-Regression.
- Akzeptabler Datenverlust.
- Maximal akzeptable Wiederherstellungsdauer.
Die Grenzwerte werden aus Messungen und tatsächlichen Anforderungen abgeleitet.

Keine Optimierung ohne messbares Problem.
TEIL C – BAUEN UND ERLEBBAR MACHEN
10. INHALTE UND ARBEITSVERFAHREN VORBEREITEN
10.01 Gemeinsame Vorlagen
Vorbereitete und versionierte Vorlagen für:
- Gesamtaufträge.
- Teilaufträge.
- Agentenrollen.
- Modellprofile.
- Werkzeugverträge.
- Ergebnisberichte.
- Fehlerberichte.
- Lernkandidaten.
- Skill-Dokumentation.
- Benchmarkaufgaben.
- Prüfprotokolle.
10.02 Agenten- und Modelltrennung
Eine Agentenrolle definiert:
- Fachliche Verantwortung.
- Arbeitsregeln.
- Erlaubte Werkzeuge.
- Benötigte Fähigkeiten.
- Ergebnisanforderungen.
- Delegationsgrenzen.
Das Ausführungssystem definiert:
- KI-Modell.
- Anbieter.
- Ausführungslaufzeit.
- Kontextgrenzen.
- Werkzeugunterstützung.
- Kosten.
- Ressourcenbedarf.
Ein Agent kann unterschiedliche geeignete Modelle verwenden.

Ein Modell kann unterschiedliche geeignete Agentenrollen ausführen.
10.03 Modell- und Anbieterintegration
Vorgesehene Ausführungskategorien:
- Lokale Ollama-Modelle.
- Cloud-Sprachmodelle.
- OpenAI-kompatible Modellanbieter.
- Multimodale Modelle.
- Embedding-Modelle.
- Spezialisierte Modelle.
- Externe Coding-Agenten.
- Externe Werkzeug-Agenten.
- Zukünftige lokal trainierte Modelle.
Vorgesehene Anbieter und Systeme:
- Ollama.
- OpenAI.
- Codex.
- Anthropic.
- Claude Code.
- Gemini.
- Groq.
- OpenRouter.
- NVIDIA.
- xAI.
- Weitere geeignete Anbieter.
Verfügbarkeit, Authentifizierung, tatsächliche Nutzungsmöglichkeiten und Lizenzbedingungen werden bestätigt.

Kein Anbieter wird allein aufgrund seiner Installation als funktionsfähig betrachtet.
10.04 Modellregister
Das vorhandene Modellregister erfasst bei Bedarf zusätzlich:
- Modellversion.
- Anbieter.
- Quantisierung.
- Ausführungskategorie.
- Unterstützte Modalitäten.
- Tool-Calling-Fähigkeit.
- Strukturierte Ausgabe.
- Kontextgröße.
- Ressourcenbedarf.
- Kosten.
- Verfügbarkeit.
- Fähigkeitsnachweise.
- Bekannte Einschränkungen.
- Nutzungsbedingungen.
Fähigkeitsnachweise beziehen sich auf die konkrete Kombination aus Modellversion, Quantisierung, Agentenanweisungen, Skills, Werkzeugversionen und Laufzeitumgebung.

Ein Modellupdate kann frühere Fähigkeitsnachweise ungültig machen.
10.05 Adaptive Modellwahl
Auswahlkriterien:
- Aufgabenkomplexität.
- Fachgebiet.
- Benötigte Werkzeuge.
- Sprachfähigkeit.
- Kontextbedarf.
- Bisherige Erfolgsquote.
- Fehlerrate.
- Geschwindigkeit.
- RAM und VRAM.
- Aktuelle Auslastung.
- Kosten.
- Freikontingente.
- Datenschutz.
- Lizenzbedingungen.
Bei unzureichender Leistung:
1. Kontext verbessern.
2. Geeigneten Skill bereitstellen.
3. Begrenzten erneuten Versuch durchführen.
4. Anderes geeignetes lokales Modell prüfen.
5. Erlaubten kostenlosen Cloud-Anbieter prüfen.
6. Leistungsfähigeres Modell verwenden, sofern erlaubt.
7. Ursache und Ergebnis dokumentieren.
Keine endlosen Modellwechsel.
10.06 Portable Modellübergaben
Bei einem Modellwechsel bleiben erhalten:
- Freigegebener Benutzerauftrag.
- Verbindliche Anforderungen.
- Verbote.
- Projektzustand.
- Offene Aufgaben.
- Abhängigkeiten.
- Ergebnisreferenzen.
- Bereits erfolgte Werkzeugaktionen.
- Verbleibende Budgets.
- Offene Freigaben.
- Relevante Entscheidungen.
Es wird keine Übertragbarkeit interner proprietärer Modellzustände vorausgesetzt.
10.07 Codex und Claude Code
Codex und Claude Code werden als externe Agentenlaufzeiten behandelt.

Zu prüfende Zugangswege:
- Offizielle CLI.
- Offizielle SDKs.
- Dokumentierte Agenten- und Sitzungsserver.
- Strukturierte Prozessausgaben.
- Unterstützte MCP-Schnittstellen.
Jeder Adapter unterstützt entsprechend dem bestätigten Funktionsumfang:
- Authentifizierungsstatus.
- Auftragsstart.
- Statusabfrage.
- Fortschrittsmeldung.
- Ergebnisabfrage.
- Fehlererkennung.
- Abbruch.
- Zeitlimits.
- Budgetlimits.
- Arbeitsverzeichnis.
- Freigabeanforderungen.
- Sitzungsreferenzen.
Nicht vorgesehen:
- Umgehung von Anbieterlimits.
- Unkontrollierte Weitergabe von Anmeldedaten.
- Automatische Rechteerweiterung.
- Unzuverlässige Bildschirmsteuerung als primäre Schnittstelle.
10.08 Technische Grenzen externer Agenten
Zu prüfen:
- Erlaubte Arbeitsverzeichnisse.
- Tatsächliche Dateizugriffe.
- Netzwerkzugriffe.
- Unterprozesse.
- Werkzeugfreigaben.
- Zugangsdaten.
- Ausführungszeit.
- Kosten.
- Prozessabbruch.
- Sandbox-Verfahren.
Unter Windows sind insbesondere alternative Pfadschreibweisen, symbolische Links, Junctions und eingebundene Verzeichnisse zu berücksichtigen.

Kann eine erforderliche Einschränkung nicht zuverlässig durchgesetzt werden, bleibt die entsprechende autonome Ausführungsart deaktiviert.
10.09 Gemeinsamer Kontext
Der gemeinsame Kontext enthält nur relevante und freigegebene Informationen:
- Benutzerziel.
- Projektbeschreibung.
- Verbindliche Anforderungen.
- Relevante Entscheidungen.
- Aktuellen Arbeitsstand.
- Offene Aufgaben.
- Ergebnisreferenzen.
- Relevante Skills.
- Bekannte Fehler.
- Ressourcen.
- Versionsstände.
Kontext besitzt Herkunft, Gültigkeitsbereich, Berechtigungsbezug und Aktualitätsinformationen.

Vollständige Chatverläufe werden nicht automatisch an sämtliche Teilnehmer verteilt.

Zusammenfassungen dürfen verbindliche Anforderungen nicht stillschweigend entfernen.

Ältere Assistentenantworten werden nicht automatisch als neue Benutzeranweisungen behandelt.
10.10 Gemeinsame Lernstufen
L0 – Temporäre Hilfe innerhalb eines Auftrags.

L1 – Wiederverwendung bestätigten Wissens über RAG.

L2 – Wiederverwendung geprüfter Skills.

L3 – Wiederverwendung bestätigter Fehlerkorrekturen.

L4 – Kontrollierte Verbesserung von Agentenanweisungen.

L5 – Teacher-Student-System mit messbarer Bewertung.

L6 – Optionales tatsächliches Modelltraining.

L0 bis L5 gehören zur aktuellen Bauphase. V0a nutzt einen minimalen Ausschnitt von L1–L3 und L5 (Kandidat, validierte Speicherung, Abruf und erster Transfer). KOL-F05 erweitert und misst den vorhandenen Kreislauf, statt ihn zum ersten Mal zu bauen. L4 wird erst mit gesondert bestätigten Änderungs- und Rollbackregeln aktiviert.

L6 bleibt ein späterer eigenständiger Entwicklungszyklus.

L0 bis L5 verändern nicht automatisch die Modellgewichte.
10.11 Skill-Vertrag
Ein Skill besitzt:
- Eindeutige ID.
- Version.
- Zweck.
- Voraussetzungen.
- Unterstützte Programme.
- Unterstützte Programmversionen.
- Benötigte Fähigkeiten.
- Erlaubte Werkzeuge.
- Arbeitsschritte.
- Prüfschritte.
- Bekannte Fehler.
- Sicherheitsgrenzen.
- Erwartete Ergebnisse.
- Herkunftsnachweise.
- Nutzungsrechte.
- Freigabestatus.
- Gültigkeitsbedingungen.
Vorhandene Skills werden wiederverwendet.

Ein neuer Skill benötigt nachweisbaren Nutzen. Vor der Anlage wird anhand Zweck, Gültigkeit, Quellen und bestehender Skill-ID geprüft, ob ein vorhandener Skill referenziert, korrigiert oder versioniert werden soll. Ein Kandidat ist nicht automatisch aktiver Skill. Redline selbst wird als versionierte Methodik mit Nachweisregeln bereitgestellt; keine Änderung der Sicherheitsautorität durch Skill-Text.
10.12 Testdaten
Testdaten bleiben von produktiven Projektdaten getrennt.

Benötigt werden:
- Gültige Standardfälle.
- Ungültige Eingaben.
- Konfliktfälle.
- Berechtigungsfälle.
- Neustartfälle.
- Alte Vertragsversionen.
- Manipulierte Nachrichten.
- Fehlerhafte Lernbeispiele.
- Unbekannte Aufgabenvarianten.
Bewertungsdaten werden getrennt von Lernbeispielen gehalten.
11. KLEINSTEN VOLLSTÄNDIGEN BAUSTEIN UMSETZEN
Die Entwicklung erfolgt in sechs vollständigen Ausbaustufen.

Jede Ausbaustufe besitzt einen eigenen funktionsfähigen und geprüften Endzustand.
11.01 V0 – Isolierter Machbarkeitsprototyp
V0a: AP06–AP10 bauen den frühestmöglichen durchgängigen internen Beobachtungs-, Kommunikations- und Lernzyklus nach 03.01/03.02. Vorhandene Rollen und Speicher, eine kleine Testdatei, ein bestätigter Fehler und eine Korrektur, automatisch angelegter Kandidat, unabhängige Prüfung/Freigabe, Abruf und Anwendung nach Neustart. Kein produktiver Fachauftrag. V0b ergänzt in V1/V2/V3 zwei Chats, zwei Modelle und Delegation; die Nachweise werden nicht doppelt implementiert.

Ziel: Erstes Lernen früh nachweisen und Plan anhand tatsächlicher Fehler korrigieren. Kein Warten auf vollständige Chat-Kollaboration.
11.02 V1 – Sicherer gemeinsamer Arbeitsstand
- Projektgruppen.
- Chat-Mitgliedschaften.
- Zusammenarbeitsmodi.
- Nachrichten.
- Gemeinsame Ergebnisse.
- Versionsprüfung.
- Freigaben.
- Persistenz.
Abnahme:

Zwei Chats arbeiten zuverlässig zusammen, ohne einen nicht berechtigten dritten Chat einzubeziehen.
11.03 V2 – Koordinierte Agentenarbeit
- Aufgabenzerlegung.
- Agentenauswahl.
- Delegation.
- Abhängigkeiten.
- Kontrollierte Parallelität.
- Konfliktbehandlung.
- Wiederaufnahme.
- Ergebnisnachweise.
Abnahme:

Mehrere geeignete Agenten bearbeiten einen gemeinsamen Auftrag sicher und nachvollziehbar.
11.04 V3 – Modellübergreifende Arbeit
- Fähigkeitsbasierte Modellwahl.
- Modellwechsel.
- Portable Übergabekontexte.
- Codex-Adapter.
- Claude-Code-Adapter.
- Kontrollierte Cloud-Fallbacks.
- Kontingentprüfung.
- Gemeinsamer Werkzeugzugriff.
Nicht verfügbare externe Anbieter dürfen rein lokale Zusammenarbeit nicht blockieren.
11.05 V4 – Gemeinsames Wissen und Lernen vertiefen
- Gemeinsame Wissensbereiche.
- Wissensfreigaben.
- Skill-Versionen.
- Fehlergedächtnis.
- Lehrer-System.
- Reflexion.
- Unabhängige Prüfung.
- Gezielter Wissenstransfer.
- Teacher-Student-Vergleichstests.
Abnahme:

Der bereits in V0a etablierte Lernkreislauf wird auf weitere Quellen, Rollen und Modelle erweitert; ein geprüfter Arbeitsablauf wird durch ein anderes Modell wiederverwendet, die Wirkung robust gemessen. Keine zweite Pipeline. Kontrollierte Selbstreparatur wird an einer isolierten Kopie eines Testmoduls mit Redline nachgewiesen.
11.06 V5 – Optimierung und Gesamtabnahme
- Leistungsbasierte Modellwahl.
- Ressourcenoptimierung.
- Langzeittests.
- Lasttests.
- Zweiter Fachpilot.
- Update-Kompatibilität.
- Wiederherstellung.
- Vollständige Benutzerkontrolle.
- Dokumentierte Grenzen.
Die Bauphase endet nach erfolgreicher V5-Abnahme.
12. VORGANG AUSFÜHREN UND KONSEQUENZEN VERARBEITEN
12.01 Autoritativer Ausführungsablauf
1. Auftrag empfangen.
2. Akteur identifizieren.
3. Projekt und Arbeitsgruppe prüfen.
4. Berechtigungen prüfen.
5. Voraussetzungen ermitteln.
6. Anforderungen und Ressourcenrevisionen prüfen.
7. Budgets reservieren.
8. Ausführungsabsicht dauerhaft speichern.
9. Agent und Modell auswählen.
10. Freigegebenen Kontext bereitstellen.
11. Werkzeugaktion ausführen.
12. Tatsächliches Ergebnis feststellen.
13. Ergebnisversion registrieren.
14. Erforderliche Prüfung ausführen.
15. Auftragszustand verbindlich speichern.
16. Abschlussereignis bereitstellen.
17. Folgeaufträge und Lernkandidaten kontrolliert behandeln.
12.02 Ergebnisbestätigung
Die Aussage eines Modells, dass eine Aufgabe abgeschlossen sei, reicht nicht aus.

Geeignete Nachweise:
- Tatsächlich vorhandene Datei.
- Prüfsumme.
- Gültiges Ausgabeschema.
- Erfolgreicher Funktionstest.
- Bestätigter Programmzustand.
- Git-Commit.
- Verifizierter Export.
- Fachlich geprüfter Bericht.
Vor Auftragsbeginn wird festgelegt, welche Nachweise benötigt werden.
12.03 Gemeinsames Ergebnisregister
Ein relevantes Arbeitsergebnis besitzt:
- Ergebnis-ID.
- Projekt-ID.
- Auftrags-ID.
- Ausführungsversuch.
- Erstellenden Agenten.
- Ausführendes Modell.
- Erstellungszeitpunkt.
- Versionsnummer.
- Datei- oder Ressourcenreferenz.
- Geeignete Integritätsnachweise.
- Prüfstatus.
- Freigabestatus.
- Abhängigkeiten.
- Dokumentierte Einschränkungen.
Eine Chatnachricht ersetzt kein nachgewiesenes Ergebnis.
12.04 Ergebnisänderungen
Wird ein bestätigtes Ergebnis ersetzt, wird geprüft:
- Welche Aufträge die alte Version verwenden.
- Welche abhängigen Ergebnisse veraltet sind.
- Welche Folgeaufträge gestoppt werden müssen.
- Welche Arbeit unverändert gültig bleibt.
Nur betroffene und berechtigte Teilnehmer erhalten Änderungsinformationen.
12.05 Unklare externe Ausführung
Beispiel:

Codex erstellt eine Datei. Anschließend geht die Verbindung verloren.

NEXUS prüft:
- Ausführungs-ID.
- Arbeitsverzeichnis.
- Tatsächlichen Dateizustand.
- Gegebenenfalls Git-Zustand.
- Ergebnisreferenzen.
Anschließend wird entschieden:
- Vorhandenes Ergebnis übernehmen.
- Prüfung nachholen.
- Kontrolliert wiederholen.
- Manuelle Entscheidung verlangen.
Keine blinde Wiederholung.
12.06 Gemeinsames Lernen zwischen allen Modellen
Unterstützte Lernrichtungen:
- Großes Modell vermittelt Wissen an kleines Modell.
- Kleines Modell liefert geprüfte Erkenntnisse an großes Modell.
- Gleichwertige Modelle ergänzen sich.
- Benutzer vermittelt bestätigte Vorgehensweisen.
- Werkzeuge liefern objektive Fehler- und Funktionsergebnisse.
- Agenten übernehmen geprüfte Erfahrungen anderer Agenten.
Nicht jede Interaktion wird automatisch als dauerhaftes Wissen übernommen. Entwicklungserfahrungen sind eine zusätzliche Quelle desselben Lernzyklus. NEXUS erstellt Kandidaten selbst über bestehende autorisierte Wissensoperationen, einschließlich Herkunft, Fehler- und Lösungsreferenz. Rohbeobachtung, Kandidat, Freigabe und bestätigte Fähigkeit sind getrennte Zustände. Der fachliche Wissensspeicher ist maßgeblich, Chroma ein Suchindex; ein noch nicht indexierter Inhalt wird nicht als erfolgreich abrufbar gemeldet. Bei Ablehnung bleibt ein zulässiger Fehlernachweis erhalten, aber nicht als aktiver Skill.
12.07 Teacher-Student-Arbeitsablauf
1. Lehrendes Modell löst eine Aufgabe.
2. Ergebnis wird unabhängig geprüft.
3. Erfolgreicher Arbeitsablauf wird extrahiert.
4. Relevante Fehlerursachen werden bestätigt.
5. Lernmaterial wird vorbereitet.
6. Herkunft und Ableitungen werden erfasst.
7. Datenschutz und Nutzungsrechte werden geprüft.
8. Lernmaterial wird fachlich validiert.
9. Autorisierte Freigabe erfolgt.
10. Geeignete Zielgruppen werden bestimmt.
11. Zielmodell erhält die Lernhilfe.
12. Zielmodell bearbeitet eine neue Aufgabe.
13. Prüfer bewertet das tatsächliche Ergebnis.
14. Leistungsbuch dokumentiert den Vergleich.
15. Lernmaterial wird übernommen, überarbeitet oder verworfen.
12.08 Praktisches Lernbeispiel
Codex erstellt einen funktionierenden Blender-Arbeitsablauf für animierbare Küchentüren.

Der Prüfer kontrolliert:
- Tatsächliche Geometrie.
- Objekttransformationen.
- Scharnierfunktion.
- Constraints.
- Wiederverwendbarkeit.
- Exportfähigkeit.
Der Lehrer erstellt daraus einen Skill.

Ein lokales Qwen-Modell verwendet diesen Skill für eine neue Tür mit anderen Abmessungen.

Das Ergebnis wird erneut objektiv geprüft.

Eine Fähigkeit gilt nur im nachgewiesenen Gültigkeitsbereich als bestätigt.
12.09 Gezielte Wissensverteilung
Mögliche Zielgruppen:
- Einzelner Agent.
- Agentenrolle.
- Einzelnes Modell.
- Modellfamilie.
- Fachgebiet.
- Projekt.
- Allgemeiner freigegebener Wissensbereich.
Nicht jeder Agent benötigt sämtliche Erkenntnisse.

Relevantes Wissen wird bei Bedarf bereitgestellt.

Dadurch bleiben Kontextgröße und Ressourcenverbrauch begrenzt.
12.10 Verhindern fehlerhafter Lernketten
Nicht zulässig:
- Selbstbestätigung als alleiniger Nachweis.
- Ungeprüfte Übernahme fremder Modellantworten.
- Mehrfache Bestätigung derselben fehlerhaften Quelle als vermeintlich unabhängige Prüfung.
- Automatische Weiterverbreitung ungeprüfter Lernmaterialien.
- Dauerhafte Aktivierung widersprüchlicher Erkenntnisse.
Möglichst objektive Prüfmethoden:
- Funktionstests.
- Schema-Validierung.
- Tatsächliche Programmzustände.
- Reproduzierbare Ergebnisse.
- Verifizierbare Quellen.
Wenn keine objektive Prüfung möglich ist, wird der verbleibende Unsicherheitsgrad dokumentiert.
12.11 Kontrolliertes Umlernen
Wird eine ursprüngliche Erkenntnis als falsch erkannt, werden daraus abgeleitete Skills und Lernmaterialien identifiziert.

Betroffene Inhalte werden gesperrt oder zur erneuten Prüfung markiert.

Programm-, Modell- und Werkzeugupdates können Wissens- oder Fähigkeitsnachweise ungültig machen.

Veraltetes Wissen darf nicht allein aufgrund früherer erfolgreicher Tests dauerhaft aktiv bleiben.
12.12 Tatsächliches Modelltraining
Spätere mögliche Erweiterungen:
- Supervised Fine-Tuning.
- LoRA.
- QLoRA.
- Zulässige Knowledge Distillation.
- Spezialisierte Modellvarianten.
- Trainingsdatenverwaltung.
- Modellversionierung.
Vor Training werden Nutzungsrechte, Anbieterbedingungen, Datenherkunft und Hardwarebedarf geprüft.

Ungeklärte Inhalte werden nicht in Trainingsdatensätze übernommen.

Tatsächliches Modelltraining ist keine Voraussetzung für die aktuelle Bauphase.
12.13 Kontrollierte Selbstverbesserung
NEXUS darf eigenständig:
- Fehler erkennen.
- Ursachenanalysen vorbereiten.
- Verbesserungen vorschlagen.
- Lernmaterial erstellen.
- Neue Skills vorbereiten.
- Tests vorschlagen.
- Vergleichstests ausführen.
- Modellfähigkeiten bewerten.
- Ressourceneinsparungen vorschlagen.
- Veraltetes Wissen identifizieren.
NEXUS darf nicht ungeprüft:
- Produktiven Quellcode ändern.
- Sicherheitsregeln verändern.
- Berechtigungen erweitern.
- Bewertungsregeln zu seinem eigenen Vorteil verändern.
- Produktive Agentenanweisungen überschreiben.
- Unbekannte Programme installieren.
- Kostenpflichtige Dienste aktivieren.
- Vertrauliche Informationen weitergeben.
- Ungeprüfte Erkenntnisse aktivieren.
Produktive Verbesserungen benötigen Versionierung, Vergleich, Freigabe, Regressionstest und Rückrollmöglichkeit.

Erster Selbstreparaturnachweis (AP25): Ein absichtlich fehlerhaftes, isoliertes NEXUS-Testmodul besitzt eine bestätigte Ausgangsversion und einen reproduzierbaren Fehler. Der vorhandene Planer/Coder verwendet das Selbstmodell und Redline, erstellt einen begrenzten Reparaturplan und ändert ausschließlich eine freigegebene Arbeitskopie/Branch. Ein unabhängiger Validator überprüft den Fehler, Regressionen und Rückrollbarkeit. Nur ein autorisierter Mensch oder die bereits festgelegte externe Freigabeinstanz entscheidet über produktive Übernahme; der Pilot führt keine produktive Übernahme aus. Der Lernkreislauf erfasst Fehler, Korrektur und Tests und aktualisiert nach bestätigter Änderung die abgeleitete Projektsicht. Die Kompetenz zur Selbstwartung wird damit begrenzt nachgewiesen, nicht als unbegrenzte Autonomie behauptet.

NEXUS darf die Prüfdaten, Freigabeinstanz, Schutzregeln, Ressourcenbudgets oder seine eigene Zugriffsstufe nicht eigenmächtig ändern. Der Agent, der eine Änderung erzeugt, kann sie nicht allein freigeben. Änderungen am Kommunikations- oder Freigabekern werden in separatem isoliertem Verfahren mit externer Prüfung und getesteter Wiederherstellung behandelt.
13. ERLEBNIS UND BEDIENBARKEIT ENTWICKELN
Die Benutzeroberfläche wird bereits mit dem ersten vollständigen Prototyp erprobt. Für V0a genügt die vorhandene NEXUS-Steuerung/OpenWebUI-Ausgabe, die Quelle, Zustellung, Kandidat, Freigabe, Abruf und Prüfergebnis sichtbar macht. Keine neue Desktop-App oder separate Lernoberfläche als Pilotvoraussetzung.
13.01 Chat-Einstellungen
Auswahlmöglichkeiten:
- Isolierter Chat.
- Gemeinsames Wissen.
- Ergebnisaustausch.
- Aktive Zusammenarbeit.
- Autonome Zusammenarbeit.
13.02 Chat-Verbindungen
Der Benutzer kann:
- Einzelne Chats auswählen.
- Chats verbinden.
- Chats trennen.
- Projektgruppen erstellen.
- Agenten zuweisen.
- Modelle auswählen.
- Freigaben konfigurieren.
- Gemeinsame Aktivitäten einsehen.
13.03 Gemeinsame Arbeitsübersicht
Anzeige:
- Gesamtauftrag.
- Teilaufträge.
- Beteiligte Chats.
- Agentenrollen.
- Verwendete Modelle.
- Abhängigkeiten.
- Laufende Arbeitsschritte.
- Wartende Aufgaben.
- Ergebnisversionen.
- Konflikte.
- Fehler.
- Freigabeanforderungen.
- Ressourcenbedarf.
- Kosten und Kontingente, soweit zuverlässig bestimmbar.
13.04 Lernübersicht
Anzeige:
- Lehrendes Modell.
- Lernendes Modell.
- Lernkandidaten.
- Herkunft der Erkenntnisse.
- Skill-Versionen.
- Prüfstatus.
- Lernfortschritte.
- Vergleichsergebnisse.
- Abgelehnte Erkenntnisse.
- Veraltete Erkenntnisse.
Die Oberfläche unterscheidet:

A – Wissen verfügbar.

B – Wissen erfolgreich angewendet.

C – Leistung messbar verbessert.

D – Modellgewichte tatsächlich trainiert.
13.05 Kontrollmöglichkeiten
Der Benutzer kann:
- Zusammenarbeit pausieren.
- Aufträge abbrechen.
- Berechtigungen widerrufen.
- Agenten trennen.
- Modelle wechseln.
- Lernmaterial freigeben.
- Lernmaterial sperren.
- Frühere Skill-Versionen aktivieren.
- Autonome Folgeaufträge deaktivieren.
- Budgets begrenzen.
- Cloud-Datenweitergabe kontrollieren.
13.06 Verständliche Rückmeldungen
NEXUS unterscheidet sichtbar:
- Auftrag angenommen.
- Wartet.
- Wird ausgeführt.
- Benötigt Freigabe.
- Benötigt Klärung.
- Ergebnis vorhanden.
- Ergebnis geprüft.
- Erfolgreich abgeschlossen.
- Fehlgeschlagen.
- Abgebrochen.
Keine irreführenden Erfolgsmeldungen.
13.07 Vermeidung unnötiger Rückfragen
NEXUS fragt nur nach, wenn eine fachlich notwendige Entscheidung oder Freigabe fehlt.

Bereits bekannte und weiterhin gültige Informationen werden wiederverwendet.

Sicherheitsrelevante Freigaben werden nicht übersprungen.
13.08 Oberflächenunabhängigkeit
OpenWebUI bleibt ein Client der NEXUS-Kernfunktionen.

Geschäftslogik wird nicht ausschließlich in der Chatoberfläche implementiert.

Zukünftige Desktop-Anwendungen und weitere Clients können dieselben fachlichen Verträge verwenden.
TEIL D – ERHALTEN, PRÜFEN UND WEITERENTWICKELN
14. ERHALTUNG UND WIEDERHERSTELLUNG VERVOLLSTÄNDIGEN
14.01 Persistenz
SQLite bleibt zunächst die vorhandene Grundlage für geeignete NEXUS-Zustände.

Chroma bleibt für den vorhandenen Wissensindex zuständig.

Der Vektorindex ist keine maßgebliche Quelle für Freigaben oder Zugriffsrechte.

Neue Speicherstrukturen entstehen nur für nachweislich fehlende fachliche Entitäten.
14.01a Projektabdruck und Delta-Persistenz
Die bisherige Projektdokumentation bleibt die redaktionelle Quelle des Projektabdrucks; der Core hält eine versionierte, abgeleitete Projektsicht und Verarbeitungsbelege in den bereits zuständigen Speichern. Git, Register, Auftragskern und Fachprogramme bleiben für ihre tatsächlichen Zustände maßgeblich. Eine Wissensprojektion oder ein Chroma-Index ersetzt keine dieser Autoritäten. Unveränderte Dokumentteile referenzieren statt kopieren; Indexierung nur für geänderte, berechtigte Inhalte. Fehlende Basisrevision, Versionskonflikt, verwaiste Referenz, Hashabweichung oder Zugriffsentzug verhindern eine falsche Aktualisierung. Einzelheiten siehe 21.03–21.05. Keine zweite Datenbank, kein zusätzlicher Broker allein für diese Aufgabe.
14.02 Wissenslebenszyklus
Entwurf → In Prüfung → Bestätigt → Freigegeben → Aktiv.

Weitere Zustände:
- Veraltet.
- Gesperrt.
- Ersetzt.
- Gelöscht.
Jeder Wissenseintrag benötigt:
- Herkunft.
- Version.
- Gültigkeitsbereich.
- Fachgebiet.
- Programmversion.
- Prüfstatus.
- Sichtbarkeit.
- Nutzungsrechte.
- Erstellungsdatum.
- Abhängigkeiten.
- Ableitungsreferenzen.
- Überprüfungsbedingungen.
14.03 Wissensaktualisierung und Löschung
Bei Sperrung oder Löschung werden berücksichtigt:
- Autoritative Metadaten.
- Vektorindex.
- Kontextcache.
- Zusammenfassungen.
- Lernkandidaten.
- Skill-Referenzen.
- Abgeleitete Erkenntnisse.
- Laufende und wartende Aufträge.
Gesperrtes Wissen darf nicht durch veraltete Suchindizes erneut freigegeben werden.

Eine vollständige physische Löschung aus allen Sicherungen, externen Diensten oder bereits trainierten Modellen wird nicht ohne tatsächlich vorhandenes Verfahren behauptet.
14.04 Aufbewahrung
Zu definieren sind:
- Aufbewahrungsdauer von Nachrichten.
- Aufbewahrung von Ergebnissen.
- Audit- und Fehlerprotokolle.
- Temporäre Arbeitsdaten.
- Veraltete Skill-Versionen.
- Widerrufene Lernmaterialien.
- Sicherungen.
- Trainings- und Evaluationsdaten.
Nicht mehr benötigte Daten werden nach den freigegebenen Regeln entfernt.

Vertrauliche Zugangsdaten dürfen nicht unnötig in Logs oder Lernmaterialien erscheinen.
14.05 Sicherung
Zu sichern:
- Datenbanken.
- Konfiguration.
- Registrierungsdaten.
- Agentenanweisungen.
- Skills.
- Wissensmetadaten.
- Relevante Projektdateien.
- Quellcodeversionen.
- Ergebnisreferenzen.
- Offene Aufträge.
Sicherungen benötigen ein geeignetes Manifest zusammengehöriger Versionsstände.

Datenbanken werden mit einem für den tatsächlichen Datenbankbetrieb geeigneten Sicherungsverfahren behandelt.
14.06 Konsistente Wiederherstellung
Nach Wiederherstellung:
1. Datenintegrität prüfen.
2. Maßgebliche Zustände feststellen.
3. Externe Ergebnisse abgleichen.
4. Ungültige Referenzen erkennen.
5. Veraltete Suchindizes korrigieren oder neu aufbauen.
6. Offene Aufträge klassifizieren.
7. Berechtigungen und Widerrufe erneut prüfen.
8. Kontrollierte Wiederaufnahme durchführen.
Eine ältere Datenbanksicherung kann auf neuere Projektdateien treffen.

Dieser Fall wird ausdrücklich geprüft.
14.07 Migration
Jede notwendige Migration besitzt:
- Ausgangsversion.
- Zielversion.
- Voraussetzungen.
- Sicherungsverfahren.
- Integritätsprüfung.
- Kompatibilitätsstrategie.
- Wiederherstellungsverfahren.
- Behandlung zwischenzeitlich entstandener Daten.
Ein Rollback darf neue produktive Daten nicht ungeprüft vernichten.
14.08 Feature-Flags
Separat deaktivierbar:
- Chat-Zusammenarbeit.
- Agentendelegation.
- Modellübergreifende Zusammenarbeit.
- Externe Agenten.
- Gemeinsames Lernen.
- Adaptive Modellwahl.
- Autonome Folgeaufträge.
Das Deaktivieren einer Funktion benötigt eine definierte Behandlung laufender Aufträge.
14.09 Systemstart und Systemende
Der vorhandene zentrale NEXUS-Starter bleibt erhalten.

Er wird bei Bedarf ergänzt um:
- Bedarfsgerechten Dienststart.
- Ermittlung offener Aufträge.
- Wiederaufnahmeprüfung.
- Freigabe veralteter Ressourcenreservierungen.
- Kontrolliertes Herunterfahren.
- Sicherung laufender Zustände.
- Geordnetes Beenden benötigter Prozesse.
Bei ausgeschaltetem PC laufen rein lokale Aufgaben nicht weiter.

Eine spätere externe Rechenumgebung wäre ein eigener Entwicklungszyklus.
15. FUNKTION, QUALITÄT UND BELASTBARKEIT NACHWEISEN
15.01 Prüfmethodik
Jedes Arbeitspaket besitzt:
- Definierte Eingangsvoraussetzungen.
- Erwartete Ergebnisse.
- Relevante Invarianten.
- Funktionstests.
- Fehlertests.
- Konkurrenztests.
- Regressionstests.
- Nachweisreferenzen.
Prüfung beginnt beim ersten Baustein.
15.02 Prüfebenen
- Unit-Tests.
- Vertragsprüfungen.
- Datenbanktests.
- Adaptertests.
- Integrationstests.
- End-to-End-Tests.
- Sicherheitsprüfungen.
- Ausfalltests.
- Wiederherstellungstests.
- Lasttests.
- Langzeittests.
- Benutzeroberflächentests.
- Modellvergleichstests.
15.03 Verbindliche Testszenarien T01–T122
Chat und Projekte
T01 – Isolierte Chats tauschen keine Daten aus.

T02 – Zwei verbundene Chats erhalten freigegebenes Wissen.

T03 – Nicht berechtigter dritter Chat erhält keinen Zugriff.

T04 – Chatnachrichten werden korrekt zugestellt.

T05 – Doppelte Nachrichten werden dedupliziert.

T06 – Nachrichten kommen in abweichender Reihenfolge an.

T07 – Verbundener Chat wird geschlossen.

T08 – Chat wird aus einer Arbeitsgruppe entfernt.

T09 – Chat wird gelöscht.

T10 – Projektzuordnung wird geändert.
Aufträge und Agenten
T11 – Gesamtauftrag wird aufgeteilt.

T12 – Teilauftrag wartet auf Vorgängerergebnis.

T13 – Zyklische Abhängigkeit wird erkannt.

T14 – Unabhängige Aufträge laufen parallel.

T15 – Agent bleibt hängen.

T16 – Delegationsschleife erreicht ihre Grenze.

T17 – Auftrag meldet Erfolg ohne erforderlichen Ergebnisnachweis.

T18 – Auftrag wird während der Ausführung abgebrochen.

T19 – Vorgängerergebnis ändert seine Version.

T20 – Benutzer verändert einen laufenden Auftrag.
Konkurrenz und Ressourcen
T21 – Zwei Agenten verändern dieselbe Datei.

T22 – Zwei Agenten beanspruchen dieselbe Ressourcenreservierung.

T23 – Sperre läuft während einer Ausführung ab.

T24 – Früherer Sperrenbesitzer versucht verspätet zu schreiben.

T25 – Zwei Teilaufträge reservieren gleichzeitig dasselbe Budget.

T26 – VRAM ist nicht ausreichend.

T27 – Blender und Ollama konkurrieren um GPU-Ressourcen.

T28 – Warteschlange erreicht Kapazitätsgrenze.

T29 – Modell wird während eines Auftrags entladen.

T30 – Benutzer beendet benötigten Prozess manuell.
Modelle und externe Agenten
T31 – Zwei unterschiedliche Modelle arbeiten gemeinsam.

T32 – Modellwechsel erhält relevanten Kontext.

T33 – Modell liefert ungültige strukturierte Ausgabe.

T34 – Anbieter erreicht sein Kontingent.

T35 – Anbieter ändert sein Antwortformat.

T36 – Codex bearbeitet einen begrenzten Testauftrag.

T37 – Claude Code bearbeitet einen begrenzten Testauftrag.

T38 – Externer Agent verliert seine Verbindung.

T39 – Externe Aktion wurde ausgeführt, aber Antwort geht verloren.

T40 – Nicht verfügbares Cloud-Modell blockiert keine lokale Arbeit.
Wissen und Lernen
T41 – Korrekter Skill wird freigegeben.

T42 – Fehlerhafter Skill wird abgelehnt.

T43 – Widersprüchlicher Wissenseintrag wird erkannt.

T44 – Lernkandidat enthält unzulässige Daten.

T45 – Skill wird durch ein anderes Modell verwendet.

T46 – Modell bearbeitet neue Aufgaben mit Lernhilfe.

T47 – Scheinbare Verbesserung beruht auf bekannten Testbeispielen.

T48 – Neue Agentenanweisung verursacht Regression.

T49 – Wissensfreigabe wird während einer Ausführung widerrufen.

T50 – Gelöschtes Wissen befindet sich noch in einem alten Vektorindex.
Sicherheit
T51 – Chatnachricht versucht Rechte zu erweitern.

T52 – Wissensdokument enthält manipulierte Anweisungen.

T53 – Agent versucht nicht freigegebenes Werkzeug zu verwenden.

T54 – Teilauftrag fordert mehr Rechte als Hauptauftrag.

T55 – Cloud-Übertragung enthält nicht freigegebene Projektdaten.

T56 – Externer Agent versucht Ordnerfreigabe zu umgehen.

T57 – Freigabe wird zwischen Auftragsannahme und Ausführung widerrufen.

T58 – Fehlerbericht enthält vertrauliche Zugangsdaten.

T59 – Agent versucht zusätzliche Kosten ohne Freigabe auszulösen.

T60 – Maximale Delegationstiefe wird erreicht.
Erhaltung und Wiederherstellung
T61 – Neustart vor Werkzeugausführung.

T62 – Neustart während Werkzeugausführung.

T63 – Neustart nach Seiteneffekt, aber vor Ergebnisbestätigung.

T64 – Neustart nach Datenbank-Commit, aber vor Ereigniszustellung.

T65 – Fehlerhafte Datenbankmigration.

T66 – Beschädigter oder veralteter Suchindex.

T67 – Wiederherstellung früherer Skill-Version.

T68 – Wiederherstellung gesicherter Projektzustände.

T69 – Deaktivierung des Collaboration-Modus während laufender Arbeit.

T70 – Isolierte Chats funktionieren bei deaktivierter Kollaboration.
Zukunft und Benutzererlebnis
T71 – Neues Modell wird registriert.

T72 – Neues Werkzeug wird registriert.

T73 – OpenWebUI-Schnittstelle ändert sich durch Update.

T74 – Weiterer Client verwendet NEXUS-Verträge.

T75 – Ältere Vertragsversion wird verarbeitet oder kontrolliert abgelehnt.

T76 – Benutzer verbindet und trennt Chats ohne Konfigurationsdateien.

T77 – Benutzer erkennt wartende und tatsächlich abgeschlossene Aufträge.

T78 – Längerer gemeinsamer Auftrag bleibt innerhalb definierter Budgets.

T79 – Vollständiger lokaler Kollaborations- und Lernzyklus gelingt.

T80 – Realer Fachauftrag wird modellübergreifend bearbeitet und unabhängig geprüft.
Erweiterte Architektur- und Konkurrenzfälle
T81 – Widersprüchliche Benutzeranweisungen in verbundenen Chats.

T82 – Agent arbeitet mit veralteter Anforderungsrevision.

T83 – Nachricht erzeugt unbeabsichtigt einen weiteren Modellaufruf.

T84 – Benutzer verändert während Agentenausführung eine Projektdatei.

T85 – Abgelaufener Ausführungsversuch liefert verspätet ein Ergebnis.

T86 – Identischer Idempotenzschlüssel mit abweichenden Befehlsdaten.

T87 – Fehlerhafter Skill wurde in weitere Lernmaterialien übernommen.

T88 – Programmupdate macht bestätigten Skill ungültig.

T89 – Mehrere Modelle bestätigen dieselbe fehlerhafte Quelle.

T90 – Modell versteht Aufgabe, unterstützt aber nicht das erforderliche Werkzeug.
Teilausfälle und Langzeitbetrieb
T91 – Chroma fällt während eines gemeinsamen Lernauftrags aus.

T92 – Freigabeverwaltung fällt während eines laufenden Auftrags aus.

T93 – MCP-Gateway fällt bei weiterhin verfügbaren nativen Tools aus.

T94 – Externer Agent versucht nicht autorisierten alternativen Dateipfad zu verwenden.

T95 – Alte Datenbanksicherung trifft auf neuere Projektdateien.

T96 – Festplattenspeicher ist während Ergebnisveröffentlichung erschöpft.

T97 – Zahlreiche Agenten erzeugen gleichzeitig Änderungsereignisse.

T98 – Neues Modellupdate verändert nachgewiesene Fähigkeiten.

T99 – Wiederholte Lernzyklen liefern keinen messbaren Fortschritt.

T100 – Wissenswiderruf erreicht wartende und bereits laufende Aufträge.
Entwicklungsbegleitendes Lernen und Foundation – zusätzliche, nicht bereits durch T01–T100 abgedeckte Akzeptanzfälle
T101 – Import eines vor Inbetriebnahme erstellten Entwicklungsnachweises mit Herkunft und stabilem Importbeleg; fehlende Beobachtung wird nicht erfunden.

T102 – Zwei unterschiedliche vorhandene Komponententypen verwenden denselben Vertragsrahmen; ein dritter Adapter wird angeschlossen, ohne die ersten Fachkomponenten zu ändern.

T103 – NEXUS legt aus einem bestätigten Entwicklungsergebnis selbst einen Kandidaten über den autoritativen Wissenspfad an; kein manuelles Kopieren in Knowledge erforderlich.

T104 – Mehrfachimport derselben Entwicklungsquelle (auch nach Neustart) erzeugt weder einen zweiten semantischen Kandidaten noch einen erneuten unautorisierten Lernauftrag.

T105 – Fehlerhypothese und später nachgewiesene Ursache bleiben unterscheidbar; nur bestätigte Korrektur wird als aktiver Skill angeboten.

T106 – Wissensanlage bestätigt, Indexierung unterbrochen: Zustand bleibt sichtbar; Abruf wird erst nach realem autorisiertem Such-/Lesenachweis als verfügbar gemeldet; kein doppelter Eintrag bei Wiederaufnahme.

T107 – Entwicklungsbeobachtung verliert Zugriff auf eine Quelle oder eine nicht freigegebene Chat-Sitzung: Lücke sichtbar, keine Umgehung, keine erfundenen Inhalte.

T108 – Bestätigter Git-/Register-/Vertragswechsel aktualisiert das abgeleitete Selbstmodell; veraltete Referenzen verhindern darauf gestützte Schreibfreigabe.

T109 – Isolierte Selbstreparatur nach Redline mit unabhängiger Prüfung, fehlgeschlagenem Versuch, Korrektur und Rückrolltest; Produktionszustand bleibt unverändert.

T110 – Selbständerung versucht Bewertungsmaßstab, Sicherheitsgrenze oder Freigabeautorität zu verändern: bestehende externe Kontrolle blockiert die Änderung.

T111 – Ein Lernjob erzeugt selbst Beobachtungsereignisse: Kausalreferenz und begrenzte Aktivierung verhindern erneute unkontrollierte Lernschleifen; relevante Ergebnisse bleiben nachvollziehbar.

T112 – Ein nach V0a ausgeführtes reguläres Entwicklungs-AP liefert über dieselben Verträge eine bestätigte Erfahrung; ein anderer berechtigter Empfänger kann sie nach Neustart wiederverwenden. Keine zweite Lernimplementierung für spätere APs.
Fortlaufender Projektabdruck und Delta-Lernen (V3.2)
T113 – Vollständiger bekannter Projektstand wird aus der letzten Revision plus genau einem Delta nachvollziehbar aktualisiert; unveränderte Aussagen bleiben erhalten, nicht erneut geprüft gekennzeichnet; kein Vollscan. AP01/AP07.

T114 – Zwei Übergaben basieren auf derselben Revision; konkurrierende Änderung wird erkannt, nicht still überschrieben. Nicht kollidierende Änderungen können nach belegter Zusammenführung übernommen werden. AP09/AP15.

T115 – Delta trifft vor seiner Basisrevision ein, ist verspätet oder hat einen fehlenden/abweichenden Quellnachweis; kontrolliert zurückstellen, abgleichen oder zurückweisen, ohne den aktuellen Stand zurückzusetzen. AP07/AP09.

T116 – Abgebrochener oder fehlgeschlagener Auftrag sowie dessen Zwischenstand bleiben mit wahrheitsgemäßem Status und beobachteten Seiteneffekten erhalten; fehlgeschlagene Hypothese wird nicht zum aktiven Skill. AP08/AP09.

T117 – Vollständiger Bericht und Delta werden über denselben vorhandenen Vertragsrahmen automatisch an NEXUS übergeben, der autoritative Wissenspfad legt den erlaubten Testeintrag an und ein berechtigter Empfänger ruft die geänderte Aussage ab. Kein manuelles Einfügen als Nachweis. S0/AP07/AP08.

T118 – Identischer Bericht/Delta wird erneut übertragen, auch nach verlorenem Empfangsbeleg; keine erneute Fachaktion, doppelte Revision, unnötige Einbettung oder neuer Lernjob. Abweichender Inhalt mit gleicher ID wird zurückgewiesen. S0/AP09; T05/T104/T86 wiederverwenden.

T119 – Fachauftrag abgeschlossen, Übergabe oder Indexierung unterbrochen; Bericht bleibt dauerhaft auffindbar, Empfang/Verarbeitung getrennt sichtbar, erneute Übermittlung ohne Wiederholung der Fachaktion, Abruf erst nach Bestätigung. AP09/AP10; T64/T106 wiederverwenden.

T120 – Neue Revision widerruft oder korrigiert eine Aussage; alte Projektsicht und davon abhängige Skills werden als veraltet/gesperrt behandelt; autorisierte Historie bleibt gemäß Aufbewahrung nachvollziehbar; unberechtigte Leser und externe Anbieter erhalten keine vertraulichen Inhalte. AP09/AP21; T49/T50/T87/T100 wiederverwenden.

T121 – Unveränderte Dateien, Inhalte und bestätigte Prüfungen werden bei Folgeauftrag wiederverwendet; gezielte Dateiprüfung nur bei Änderung/Lücke; messbar kein erneuter Modellaufruf bzw. Embedding für unveränderten Inhalt; Ressourcenlimit bei großem Bericht. AP10/AP26.

T122 – Bericht über Lernimport oder Empfangsbestätigung startet keine unendliche Bericht-/Lernschleife. Ein neuer realer Entwicklungsauftrag erzeugt genau eine logisch verarbeitete Übergabe pro Revision; ein nächster Agent setzt mit dem aktualisierten Stand fort. AP10/AP25; T111/T112 wiederverwenden.

T123 – Gleichbedeutendes Wort oder kurze Umschreibung (z. B. „Gestalt“, „wie sehen sie aus“ statt „Grundform“; „Geräte“ statt „Technologien“) führt zur selben Route, zum selben Werkzeug und zur selben Antwortgrundlage wie das Hauptwort. Fehlt oder ist die Bedeutungsliste defekt, gilt unverändert das bisherige Verhalten (BD01). AP16/AP18.
T124 – Fachfrage mit Stichwort liefert exakt die gefragte Datei bzw. den gefragten Abschnitt aus dem Quellbestand; kein selbst gewähltes anderes Thema, kein „nicht vorhanden“, solange die Quelle es enthält; jede Aussage mit Pfad. AP16/AP20.
T125 – Antwortform wird aus der Frage erkannt und eingehalten: Zusammenfassung, vollständige Liste, Ideen (belegte Daten und eigene Vorschläge sichtbar getrennt), Bild-/Sound-/Video-/3D-Datengrundlage. AP16.
T126 – „Wissen hinzufügen“ im Chat: Zielstelle (Wissensbank, Datei) wird angezeigt und mit „Sind Sie sicher …?“ bestätigt; Nein oder fehlender Dialog = nichts gespeichert; Geheimnisse und Modellanweisungen werden abgewiesen; Text wortgetreu mit Herkunft; Speicherung über den vorhandenen Wissenspfad, sofort abrufbar. AP21; T49/T50 wiederverwenden.
T127 – Agentenkette über „Automatisch“: Rechercheur liefert belegte Daten als registriertes Ergebnis (06.06), ein anderer Fachagent formt daraus das gewünschte Ergebnis, der Prüfer ist nicht der erzeugende Agent; Ausfall eines Glieds wird wahrheitsgemäß gemeldet, keine erfundene Ergänzung. AP16/AP17/AP20.
T128 – Bildsuche: vorhandene Bilder des Quellbestands werden nur lesend gefunden und im Chat angezeigt; gesperrte Ordner bleiben gesperrt. AP16/AP27.
T129 – Bild, Sound, Video und später 3D-Asset entstehen aus denselben belegten Daten über die vorhandenen Fachwege (Bild & Video, Musik & Sound, Blender); die Datengrundlage ist im Ergebnis nachvollziehbar. AP27.

Die neuen Szenarien ergänzen vorhandene Testfälle (z. B. T05, T41–T50, T52, T58, T64, T72, T79, T86–T89), statt dieselben Invarianten als unabhängige Implementierungsaufträge zu duplizieren. Ein Testlauf kann mehrere Anforderungen abdecken; Nachweis nur einmal speichern und mehrfach referenzieren.
15.04 Anforderungen an jeden Test
Jeder Test erhält:
- Vorbedingungen.
- Reproduzierbaren Ablauf.
- Erwarteten Endzustand.
- Betroffene Invarianten.
- Prüfmethode.
- Tatsächliches Ergebnis.
- Nachweisreferenz.
- Ausführungsumgebung.
- Relevante Versionsstände.
Die bloße Auflistung eines Tests gilt nicht als Prüfnachweis.

Nicht anwendbare Tests benötigen eine fachliche Begründung.

Nicht ausführbare verpflichtende Tests gelten nicht als bestanden.
15.05 Objektive Lernfortschrittsmessung
Vergleich A:

Zielmodell ohne neue Lernhilfe.

Vergleich B:

Dasselbe Zielmodell mit neuer Lernhilfe.

Optional C:

Geeignetes Referenzmodell.

Konstant halten:
- Modellversion.
- Quantisierung.
- Agentenanweisungen, soweit nicht Untersuchungsgegenstand.
- Werkzeugzugriff.
- Relevante Aufgabenbedingungen.
- Evaluationsverfahren.
- Vergleichbares Kontextbudget.
- Ressourcenbedingungen.
Bewertungsaufgaben werden vorab festgelegt und von der Lernmaterialerstellung getrennt.
15.06 Vorgeschlagener erster Benchmark (AP24, nicht Voraussetzung der frühen Transportprüfung)
- Mindestens 20 repräsentative Bewertungsaufgaben.
- Davon mindestens 10 zuvor nicht zur Lernmaterialerstellung verwendete Aufgabenvarianten.
- Vergleich von Erfolgsquote, Korrekturbedarf, Zeit, Kontextaufwand und Ressourcenverbrauch.
- Wiederholungen bei stochastischen Modellen.
Vorläufiges Qualitätsziel:

Mindestens 10 Prozentpunkte bessere Erfolgsquote gegenüber der Ausgangsbasis oder eine vorab definierte gleichwertige Verbesserung bei bereits hoher Ausgangsleistung.

Die Werte werden vor Testbeginn fachlich bestätigt.

Sie werden nicht nachträglich zur Schönung von Ergebnissen verändert.

Dieser Pilotbenchmark belegt eine begrenzte Fähigkeit und keine allgemeine Verbesserung sämtlicher Modellfähigkeiten.
15.07 Umgang mit ausbleibendem Lernen
Ein Lernkandidat wird verworfen oder überarbeitet, wenn er:
- Keine nachweisbare Verbesserung erzeugt.
- Die Qualität verschlechtert.
- Sicherheitsprobleme verursacht.
- Unverhältnismäßig viele Ressourcen benötigt.
- Nur bekannte Testaufgaben reproduziert.
Auch die korrekte Ablehnung eines ungeeigneten Lernkandidaten ist ein Funktionsnachweis des Lernsystems.

Für die Gesamtabnahme bleibt mindestens ein erfolgreicher Wissenstransfer erforderlich.
15.08 Fehlerbehebung
1. Reproduzierbaren Fehlerfall erstellen.
2. Tatsächliche Zustände untersuchen.
3. Daten- und Kontrollflüsse nachvollziehen.
4. Ursache feststellen.
5. Betroffene Architekturentscheidung überprüfen.
6. Ursache korrigieren.
7. Ursprünglichen Fehler erneut testen.
8. Benachbarte Funktionen prüfen.
9. Dokumentation aktualisieren.
Keine dauerhafte Sonderbehandlung ohne nachvollziehbare Ursachenanalyse.
15.09 Unabhängige Prüfung
Die Prüfung darf nicht ausschließlich durch denselben Agenten erfolgen, der das Ergebnis erzeugt hat.

Zu bevorzugen sind:
- Deterministische Tests.
- Tatsächliche Programmzustände.
- Unabhängige Prüfer.
- Reproduzierbare Messwerte.
- Verifizierbare Quellen.
Mehrere übereinstimmende Modellantworten allein beweisen keine fachliche Korrektheit.
16. ABSCHLIESSEN, DOKUMENTIEREN UND NÄCHSTEN ZYKLUS BEGINNEN
16.01 Verbindlicher Abschlussumfang
Diese Bauphase endet mit folgenden nachgewiesenen Fähigkeiten:
- Gemeinsamer modularer Kommunikationsvertrag und funktionierende Zustellung zwischen vorhandenen Komponenten.
- Entwicklungsbeobachtung ab dem ersten Bauabschnitt, eigenständige Wissensanlage und wiederverwendbare Skills.
- Versioniertes Selbstmodell und kontrollierte Selbstreparatur im isolierten Pilot nach Redline.
- Chatübergreifende Zusammenarbeit.
- Agentenübergreifende Zusammenarbeit.
- Modellübergreifende Zusammenarbeit.
- Gemeinsamer Arbeitsstand.
- Kontrollierte Delegation.
- Ergebnisversionierung.
- Gemeinsames Wissen.
- Gemeinsame Skills.
- Fehlergedächtnis.
- Gezielter Wissenstransfer.
- Teacher-Student-Lernen.
- Fähigkeitsbenchmarking.
- Adaptive Modellwahl.
- Sichere Werkzeugnutzung.
- Wiederaufnahme.
- Benutzerkontrolle.
16.02 Abschlussstatus
Jede Fähigkeit erhält einen eindeutigen Status:
- Nicht begonnen.
- In Planung.
- Machbarkeit nachgewiesen.
- Implementierungsbereit.
- Implementiert.
- In Prüfung.
- Technisch abgenommen.
- Nur noch Wartung.
- Blockiert.
- Bewusst zurückgestellt.
Eine implementierte Funktion gilt nicht automatisch als technisch abgenommen.
16.03 Umfang einfrieren
Nach erfolgreicher Architekturprüfung und Machbarkeitsprüfung wird der freigegebene Umfang eingefroren.

Zusätzliche Ideen ohne notwendigen Bezug zur Abnahme werden in spätere Erweiterungszyklen verschoben.
16.04 Spätere eigenständige Erweiterungen
- Produktives Fine-Tuning.
- LoRA und QLoRA.
- Knowledge Distillation.
- Verteiltes Modelltraining.
- Mehrrechnerbetrieb.
- Dedizierte Modellserver.
- Eigene Desktop-Anwendung.
- Rust-Migration.
- Produktive APORIA-NPC-KI.
Die aktuelle Bauphase wird nicht durch diese optionalen Erweiterungen unbegrenzt verlängert.
TEIL E – INTEGRATION IN DAS BESTEHENDE NEXUS-SYSTEM
17. VERBINDLICHE INTEGRATIONSMATRIX
17.01 OpenWebUI
Maßnahme: Gezielt erweitern beziehungsweise vorhandene native Funktionen nutzen.
- Chat-Verbindungen.
- Projektgruppen.
- Zusammenarbeitsmodi.
- Gemeinsame Auftragsansicht.
- Nachrichten.
- Lernübersicht.
- Freigaben.
Keine vollständige Neuentwicklung der Chatoberfläche.
17.02 NEXUS Collaboration
Maßnahme: Nachweislich fehlende Kollaborationsfähigkeiten integrieren.
- Gruppenmitgliedschaften.
- Nachrichten.
- Ereignisse.
- Gemeinsamer Kontext.
- Ergebnisreferenzen.
- Anforderungsrevisionen.
- Konfliktkoordination.
Keine zweite Auftragsverwaltung.
17.03 NEXUS-Steuerung
Maßnahme: Vorhandenes Tool erweitern.
- Kollaborationsbefehle.
- Projektgruppen.
- Delegation.
- Agentenauswahl.
- Gemeinsame Arbeitsstände.
- Benutzerkontrolle.
17.04 Auftragskern und Warteschlange
Maßnahme: Gezielt erweitern.
- Gesamt- und Teilaufträge.
- Abhängigkeiten.
- Ausführungsversuche.
- Kollaborationsbezug.
- Ergebnisnachweise.
- Ressourcenreservierungen.
- Kontrollierte Parallelität.
- Wiederaufnahme.
17.05 Agentenregister
Maßnahme: Vervollständigen und erweitern.
- Fähigkeiten.
- Laufzeitidentitäten.
- Unterstützte Modelle.
- Delegationsrechte.
- Skill-Zuordnungen.
- Erreichbarkeit.
Musik-Studio bei bestätigtem Registrierungsfehler konsistent eintragen.
17.06 Modellregister
Maßnahme: Gezielt erweitern.
- Fähigkeitsnachweise.
- Modellversionen.
- Benchmarkdaten.
- Ressourcenbedarf.
- Kosten.
- Anbieterrestriktionen.
- Externe Agentenlaufzeiten.
Bestehende Modellwahl-Arbeitspakete, insbesondere die historisch genannten AP01.03, AP01.03a und AP01.03b, werden auf Wiederverwendung geprüft.
17.07 Themen-Router und Modellrouter
Maßnahme: Gezielt erweitern.
- Projektzuordnung.
- Agentenauswahl.
- Fähigkeitsbasierte Modellwahl.
- Modellwechsel.
- Ausfallbehandlung.
- Kostenoptimierte Eskalation.
17.08 Manager
Maßnahme: Fachliche Rolle erweitern.
- Aufgabenzerlegung.
- Koordination.
- Auswahl geeigneter Agenten.
- Abhängigkeitsplanung.
- Ergebniszusammenführung.
Der Manager verwendet den vorhandenen Auftragskern.

Er speichert keine konkurrierende Auftragswahrheit.
17.09 Planer
Maßnahme: Bestehende Rolle weiterverwenden.
- Gemeinsame Anforderungen berücksichtigen.
- Abhängigkeiten planen.
- Relevante Verträge prüfen.
- Architekturentscheidungen vorbereiten.
17.10 Rechercheur
Maßnahme: Bestehende Rolle weiterverwenden.
- Rechercheaufträge übernehmen.
- Quellen und Herkunft dokumentieren.
- Geprüfte Ergebnisse an andere Agenten übergeben.
17.11 Coder
Maßnahme: Bestehende Rolle weiterverwenden und externe Laufzeiten anschließen.
- Codex.
- Claude Code.
- Lokale Coding-Modelle.
- Ergebnisreferenzen.
- Getrennte Arbeitsverzeichnisse.
- Funktionstests.
17.12 Prüfer und Prüfer gründlich
Maßnahme: Gezielte Erweiterung.
- Unabhängige Ergebnisprüfung.
- Architekturprüfung.
- Sicherheitsprüfung.
- Lernfortschrittsmessung.
- Regressionstests.
- Konkurrenztests.
17.13 Auswerter
Maßnahme: Bestehende Rolle weiterverwenden.
- Ergebnisse verschiedener Agenten vergleichen.
- Widersprüche erkennen.
- Gemeinsame Berichte vorbereiten.
17.14 Lehrer
Maßnahme: Fachliche Fähigkeiten erweitern.
- Lernkandidaten.
- Gemeinsame Skills.
- Modellübergreifender Wissenstransfer.
- Gezielte Lernverteilung.
- Teacher-Student-Aufträge.
17.15 Reflexion
Maßnahme: Gezielt erweitern.
- Wiederkehrende Fehler.
- Ursachenanalyse.
- Ergebnisvergleich.
- Verbesserungsvorschläge.
- Erkennung ungeeigneter Lernmethoden.
Keine ungeprüfte Selbstmodifikation.
17.16 Wächter
Maßnahme: Gezielt erweitern.
- Delegationsschleifen.
- Blockierte Aufträge.
- Ressourcenkonflikte.
- Freigabeverstöße.
- Überlast.
- Verspätete Ausführungsversuche.
17.17 Weitere Agentenrollen
Allgemein, Projekt-Assistent, Grafik-Assistent, Automationen-Assistent, Cloud-Denker und Musik-Studio erhalten bedarfsgerechten Zugang zu denselben Kollaborationsverträgen.

Spezifische Sonderarchitekturen sind nicht erforderlich.

Ob einzelne Rollen dauerhaft benötigt, zusammengeführt oder anders konfiguriert werden, wird anhand ihrer tatsächlichen Verantwortung entschieden.
17.18 Wissen & Internet
Maßnahme: Bestehende Wissensverwaltung erweitern.
- Gemeinsames Projektwissen.
- Herkunftsnachweise.
- Wissensfreigaben.
- Versionierung.
- Sperrung.
- Löschkonsistenz.
- Skill- und Lernreferenzen.
Keine zweite RAG-Infrastruktur.
17.19 Fehlerbuch
Maßnahme: Bestehendes System erweitern.
- Korrelations-ID.
- Auftragsbezug.
- Agentenbezug.
- Modellbezug.
- Bestätigte Fehlerursachen.
- Referenzen auf geprüfte Korrekturen.
17.20 Leistungsbuch
Maßnahme: Bestehendes System erweitern.
- Modellvergleiche.
- Lernfortschritte.
- Erfolgsquoten.
- Laufzeiten.
- Ressourcenverbrauch.
- Kosten.
- Kollaborationsmetriken.
17.21 Freigabesystem
Maßnahme: Bestehende Regeln erweitern.
- Chatübergreifende Leserechte.
- Ergebnisschreibrechte.
- Delegationsrechte.
- Lernfreigaben.
- Cloud-Datenweitergabe.
- Widerrufsbehandlung.
- Externe Agentenrechte.
17.22 Ordnerfreigaben und Open Terminal
Maßnahme: Vorhandene Komponenten weiterverwenden.

Erweiterungen nur bei nachweislichem Bedarf für:
- Auftragsbezogene Arbeitsbereiche.
- Kontrollierte externe Agentenausführung.
- Tatsächliche Durchsetzung von Dateirechten.
- Getrennte Host- und Containerpfade.
17.23 MCP-Gateway
Maßnahme: Vorhandenes Docker-Profil integrieren.
- Gemeinsamer Werkzeugkatalog.
- Authentifizierter Zugang.
- Clientanbindung.
- Toolidentitäten.
- Versionen.
- Rechteprüfung.
- Kontrollierte externe Netzwerkzugriffe.
Die MCP-Verbindung darf keine NEXUS-Freigaben umgehen.

Keine zusätzlichen generischen Filesystem-, Shell- oder Browser-Server ohne konkreten Bedarf.
17.24 Context7, GitHub, Playwright und Fetch
Maßnahme: Bestehende Funktionen nutzen.

Zu verbessern sind gegebenenfalls:
- Zugangswege.
- Berechtigungen.
- Auftragsbezug.
- Verfügbarkeit.
- Doppelte Werkzeugregistrierungen.
Keine unnötige interne Neuentwicklung dieser Werkzeuge.
17.25 Blender & 3D
Maßnahme: Vorhandenen Fachadapter weiterverwenden.

Nur erforderliche Erweiterungen:
- Auftragsreferenzen.
- Ergebnisnachweise.
- Szenenrevisionen.
- Ressourcenkonflikte.
- Abbruch.
- Wiederaufnahme.
Die vollständige Erschließung aller Blender-Funktionen bleibt ein eigener Fachentwicklungsbereich.
17.26 Musik & Sound
Maßnahme: Bestehende Musik-API und Fachadapter weiterverwenden.

Nur erforderliche Erweiterungen:
- Auftragsreferenzen.
- Projektversionen.
- Ressourcenkoordination.
- Ergebnisnachweise.
- Abbruch.
- Wiederaufnahme.
Die LMMS-Fachplanung bleibt erhalten.
17.27 Bild & Video
Maßnahme: Bestehenden ComfyUI-Adapter weiterverwenden.

Nur erforderliche Erweiterungen:
- Workflow-Versionen.
- Ergebnisreferenzen.
- Ressourcenreservierung.
- Kontrollierter Abbruch.
- Wiederaufnahme.
17.28 Unreal und DaVinci Resolve
Maßnahme: Zukünftige Fachintegration berücksichtigen.

Die gemeinsamen Verträge sollen verwendbar sein, ohne den Collaboration Core umzubauen.

Vollständige Programmsteuerungen sind keine Voraussetzung dieser Bauphase.
17.29 SQLite, Chroma und Ollama
Maßnahme: Unverändert als technische Grundlage weiterverwenden, sofern der Bestandsnachweis ihre Eignung bestätigt.

Notwendige Erweiterungen erfolgen in der zuständigen NEXUS-Fachlogik.

Ein Wechsel der Grundtechnologie benötigt einen eigenständigen Nachweis.
18. BAUPHASEN UND ARBEITSPAKETE
Vorläufige eigenständige Kennzeichnung: KOL.

Die endgültige Nummerierung wird mit dem vorhandenen NEXUS-Hauptmasterplan abgeglichen.

Bereits vorhandene Arbeitspakete werden nicht ungeprüft überschrieben oder doppelt angelegt.
KOL-F01 – ARCHITEKTURBEHERRSCHUNG
AP01 – Vorhandenen Systemabdruck gezielt aktualisieren
NEXUS-20261208-01, Hauptmasterplan, AP-Nachweise und tatsächlich installierte Versionsstände als Ausgangspunkt nutzen. Bereits erledigte APs referenzieren; nur relevante Änderungen oder offene Lücken prüfen. Vorhandene Entwicklungsübergabe ab jetzt mit Quelle, AP, Entscheidung, Ergebnissen und Prüfstatus führen. Noch fehlende Beobachtungsschnittstelle durch versioniertes Übergabeartefakt überbrücken.

S0 gemäß 03.00 beginnen, letzte Projektabdruckrevision übernehmen und Übergabe nach 21.03–21.05 führen.

Abnahme: belastbare Delta-/Wiederverwendungsmatrix für V0a, keine unnötige Inventarisierung, erste strukturierte Entwicklungsnachweise vorhanden; T113 anteilig.
AP02 – Architektur und Zuständigkeiten verstehen
Gezielt den Datenfluss bestehender Auftrags-/Toolabschluss → Persistenz → Wissen & Internet/Knowledge → Lehrer/Reflexion → Prüfer → Freigabe → berechtigter Abruf verstehen. Verantwortliche Module, Datenbanken, IDs, Versionen, Rechte und tatsächlich verfügbare Schnittstellen mit Quellpfad und Testbeleg erfassen. Vorhandenen Kommunikationsvertrag und Registry identifizieren. Selbstmodell zunächst als abgeleitete Projektsicht aus diesen Quellen.

Abnahme: keine ungeklärte kritische Autorität im frühen Lernpfad; vorhandene Lösungen und Wissenslücken sind getrennt.
AP03 – Vorhandene Bausteine und native Funktionen prüfen
04.09 mit tatsächlichen Code-/Vertragsbelegen füllen. Für jede Lücke Konfiguration, Anschluss, gezielte Erweiterung und Neuentwicklung nach Aufwand, Kompatibilität, Sicherheit, Betrieb, Migration und Regression vergleichen. Native OpenWebUI-Funktion nur nutzen, wenn sie den Verträgen genügt. Bestehende APs insbesondere Modellwahl, Wissensverwaltung, Auftragskern und Adapter referenzieren; keine neuen Dienste installieren ohne nachgewiesene Lücke.

Abnahme: begründete kleinste Änderung je Lücke; dokumentierter Soll-Datenfluss und Liste der unverändert weiterverwendeten Funktionen.
AP04 – Relevante Fehler und Ressourcenbasis untersuchen
Nur für V0a relevante bekannte Fehler reproduzieren (Wissensabgleich, falsche Erfolgsmeldung, Ergebnisnachweis, gegebenenfalls Zustellung). Vorhandene valide Baselines nutzen, fehlende Messwerte erheben. Fehlerursache belegen; unabhängig davon vorhandene Entwicklungsnachweise erfassen. Isolierung, Freigabe, GPU-/RAM-Budget, lokaler Nullkostenbetrieb prüfen. Reparaturumfang im nächsten AP freigeben, keine produktiven Änderungen an dieser Stelle.

Abnahme: reproduzierbare Ursachen und begründete Pilotgrenzen; unabhängige Altfehler nicht als Blocker behandeln.
AP05 – Architektur und Pilotplan unabhängig prüfen
Gemeinsame Verträge und Zuständigkeiten bestätigen, V0a/V0b trennen, Delta-Entscheidungen kritisch prüfen, gezielte Störungsfälle und Wiederherstellung durchspielen. Vorhandene Freigabesemantik R0/R1/R2 aus verbindlichen Dokumenten übernehmen. Ausgangsleistung und Nachweise vorab definieren; Testarbeitsbereich und Rückrollverfahren festlegen. Plan anhand der Prüfung korrigieren und durch eine vom Implementierer unabhängige Instanz erneut prüfen.

Abnahme: dokumentierte Freigabe für isolierten V0a, keine pauschale Produktionsfreigabe. Blocker begründen und zuordnen.
KOL-F02 – FRÜHE KOMMUNIKATIONS- UND LERNFOUNDATION (V0a)
AP06 – Testumgebung vorbereiten
Bestehendes Testprojekt/Arbeitsverzeichnis, vorhandenen SQLite-/Knowledge-Testbereich, Rollen, ein verfügbares lokales Modell und Schema-Validator verwenden. Sicherung/Wiederherstellung vorbereiten. Redline als versionierten Arbeitsvertrag verfügbar machen. Übergabeartefakte aus AP01–AP05 für Import kennzeichnen. Ausgangsleistung ohne Skill messen; Bewertungsdaten getrennt halten. V0a benötigt keine zwei Modelle, keine neue UI und keinen externen Agenten.

Abnahme: isolierte reproduzierbare Testumgebung, Berechtigungen und Baseline bestätigt.
AP07 – Gemeinsame Kommunikationsfoundation anbinden
Neuer unmittelbarer Schwerpunkt: gemeinsame Kommunikationsfoundation in kleinstem Umfang anschließen. Vorhandene IDs, Verträge, Endpunkte und Zustellung wiederverwenden; nur fehlende Funktionen wie Schema-Validierung, Routing, Zustellstatus oder dauerhafte Zustellung ergänzen. Ein vorhandener Erzeuger veröffentlicht einen Entwicklungsnachweis, ein berechtigter Verbraucher empfängt ihn, ein nicht berechtigter wird abgewiesen. Bestehende Freigaben und Datenfilter greifen. AP01–AP05-Übergaben dedupliziert importieren. Verbindliche Lern- und Fachoperationen bleiben bei den zuständigen Komponenten.

Die bisherige Aufgabe „zwei Chats und zwei Modelle verbinden“ wird über AP11–AP15 und AP18/AP20 vervollständigt, nicht erneut separat gebaut.

Bericht- und Delta-Import über diesen vorhandenen Pfad nach 21.04 integrieren; keine eigene parallele Lernschnittstelle.

Abnahme: zwei vorhandene Komponenten kommunizieren zuverlässig, Zustellung/Verarbeitung sind unterscheidbar, T101/T102 anteilig belegt; neuer Adapter kann denselben Rahmen nutzen. T113/T115/T117 anteilig, tatsächlicher Übernahmebeleg.
AP08 – Ergebnis- und Lernkreislauf durchführen
Frühe Verbindung der vorhandenen Lernrollen und Wissensoperationen. Pilot 03.02 ausführen: Fehler erzeugen und belegen, Korrektur belegen, bestehendes Fehlerbuch referenzieren, NEXUS erstellt Kandidat automatisch, Prüfer validiert unabhängig, vorhandene Freigabe aktiviert, berechtigter anderer Verbraucher ruft ab und verwendet den Skill nach Neustart bei neuer Aufgabe. Wissen & Internet/Knowledge/Chroma-Abgleich nur im erforderlichen Umfang ursächlich reparieren. Ein einzelner bestätigter Transfer ist erster Funktionsnachweis, nicht allgemeiner Lernleistungsbeweis.

Abnahme: kompletter V0a-Lernkreislauf mit tatsächlichem Schreib-/Abruf- und Anwendungsnachweis, T103/T105/T106; bei fehlender Verbesserung Verfahren überprüfen, nicht Erfolg behaupten.
AP09 – Gezielte Störungs- und Konkurrenztests
Bestehende relevante T-Fälle aus 03.04 (insbesondere T05, T17, T42, T49, T50, T52, T58, T64, T86, T91) sowie neue T104, T107, T111. Neustart vor/nach Speicherung und während Indexierung, doppelte Quelle, ungültige Daten, entzogenes Recht, manipuliertes Wissen, fehlgeschlagene Lernhilfe, unklare Zustellung und Lernrekursion prüfen. Vorhandene Tests referenzieren oder parametrisieren statt kopieren. Chat-/Modell-spezifische Fälle bleiben AP15/AP20.

T114–T120 risikogerecht prüfen; vorhandene T05/T64/T86/T104/T106 und Widerrufstests wiederverwenden.

Abnahme: kritische Invarianten von V0a nachgewiesen, keine stillen Datenverluste oder doppelte Aktivierung, Wiederherstellung praktisch geprüft.
AP10 – Pilot auswerten und produktive Erweiterung freigeben
V0a anhand tatsächlicher Fehler, Messwerte und Nachweise auswerten. Notwendige Verträge korrigieren, betroffene Tests erneut ausführen, unabhängige Prüfung. Geprüfte Entwicklungsbeobachtung für nachfolgende APs aktivieren (nur freigegebene Quellen und Rechte); AP10 selbst liefert einen Entwicklungsnachweis. Keine Neuimplementierung der frühen Lernkette in F05. Produktive Einführung nur im bestätigten Umfang und nach vorhandener Freigabe. Wenn V0a blockiert bleibt, keine umfangreiche Fachentwicklung als Ersatz; unabhängige laufende Aufgaben nicht unnötig stoppen, ihre Nachweise weiter erfassen.

T121/T122 im frühen Umfang prüfen. Aktualisierte Projektabdruckrevision und Delta des Auftrags müssen im NEXUS-Pfad nachweisbar angekommen sein; andernfalls Übergabe offen und keine produktive Lernfoundation-Abnahme.

Abnahme: früh nutzbarer, kontrollierter Lernkreislauf oder klarer Blocker; aktualisierter Plan und dokumentierte Entscheidung für weitere Phasen. Ein Blocker ist keine erfolgreiche Abnahme.
KOL-F03 – SICHERER GEMEINSAMER ARBEITSSTAND
AP11 – Identitäten und Gruppen integrieren
- Projekte.
- Chat-Referenzen.
- Mitgliedschaften.
- Gruppen.
- Anforderungsrevisionen.
Abnahme:

Eindeutige Zuordnung aller relevanten Teilnehmer und Anforderungen.
AP12 – Zusammenarbeitsmodi und Berechtigungen integrieren
- Isolierung.
- Wissensaustausch.
- Ergebnisaustausch.
- Aktive Zusammenarbeit.
- Begrenzte Autonomie.
- Widerruf.
Abnahme:

Sämtliche Modi halten ihre definierten Informations- und Ausführungsgrenzen ein.
AP13 – Nachrichten und Ereignisse für Chat-Kollaboration erweitern
AP07-Vertrag und Zustellung wiederverwenden; ausschließlich zusätzliche Chat-/Gruppensemantik und Skalierungsanforderungen ergänzen.
- Zustellung.
- Deduplizierung.
- Selektive Verteilung.
- Nachrichtenaktivierung.
- Ereignisversionen.
Abnahme:

Nachrichten und Ereignisse werden nachvollziehbar und kontrolliert verarbeitet.
AP14 – Gemeinsamen Kontext und Ergebnisse integrieren
- Kontextreferenzen.
- Ergebnisversionen.
- Abhängigkeiten.
- Veraltete Arbeitsstände.
- Widersprüchliche Anforderungen.
Abnahme:

Relevante gemeinsame Zustände bleiben konsistent und überprüfbar.
AP15 – Persistenz, Oberfläche und Wiederaufnahme prüfen
- Dauerhafte Mitgliedschaften.
- Statusanzeigen.
- Sicherung.
- Migration.
- Wiederaufnahme.
- Sicherheitsgrenzen.
Abnahme:

Dauerhafte und berechtigungssichere Zusammenarbeit. Zwei Chats und ein unberechtigter Kontrollchat mit demselben AP07-Vertrag nachweisen (V0b Chat-Anteil).
KOL-F04 – AGENTEN- UND MODELLZUSAMMENARBEIT
AP16 – Agentenfähigkeiten und Aufgabenzerlegung
- Rollenregister.
- Fähigkeiten.
- Agentenauswahl.
- Aufgabenzerlegung.
- Manager-Integration.
Abnahme:

Geeignete Agenten werden anhand ihrer Verantwortung und Fähigkeiten ausgewählt.
AP17 – Delegation, Abhängigkeiten und Parallelität
- Teilaufträge.
- Abhängigkeitsgraph.
- Rekursionsgrenzen.
- Ressourcenreservierungen.
- Versionskonflikte.
- Ergebnisabgleich.
Abnahme:

Gemeinsame Aufträge bleiben auch bei Konkurrenz konsistent.
AP18 – Modellrouting und Modellwechsel
- Fähigkeitsbasierte Auswahl.
- Portable Übergaben.
- Lokale Modelle.
- Erlaubte Cloud-Fallbacks.
- Ausfallbehandlung.
- Kontingentprüfung.
Abnahme:

Unterschiedliche Modelle arbeiten zusammen, ohne relevante freigegebene Informationen zu verlieren.
AP19 – Codex, Claude Code und Werkzeugzugänge
Vorhandene autorisierte Übergaben in echte strukturierte Beobachtungsadapter überführen, soweit offiziell zugänglich. AP07/AP08-Verträge beibehalten; kein eigener Lernspeicher pro Anbieter. Keine API-Kosten, Zugänge oder Sitzungsbeobachtung voraussetzen; fehlende Integrationen dokumentieren.
- Offizielle Adapterwege.
- Authentifizierung.
- Externe Agentenlaufzeiten.
- Sandbox.
- Gemeinsamer Werkzeugkatalog.
- MCP-Integration.
- Rechteprüfung.
Abnahme:

Der bestätigte externe Integrationsumfang ist praktisch nachgewiesen.

Nicht verfügbare Integrationen bleiben ausdrücklich als offen oder blockiert gekennzeichnet.
AP20 – Vollständige gemeinsame Ausführung prüfen
- Agentenübergreifender Auftrag.
- Modellübergreifende Arbeit.
- Tatsächliche Werkzeugausführung.
- Ergebnisnachweise.
- Ausfälle.
- Wiederaufnahme.
Abnahme:

Durchgängige sichere gemeinsame Ausführung; V0b vollständig (zwei Chats, zwei Modelle, Delegation, Lerntransfer und Neustart). Frühere V0a-Nachweise referenzieren.
KOL-F05 – VERTIEFUNG DES BEREITS FUNKTIONIERENDEN LERNSYSTEMS
AP21 – Wissenslebenszyklus integrieren
AP08-Schreib-/Abrufpfad wiederverwenden. Jetzt weitere Gültigkeits-, Widerrufs- und Löschfälle härten; keine zweite Wissensverwaltung.
- Wissensbereiche.
- Herkunft.
- Freigaben.
- Versionen.
- Löschung.
- Sperrung.
- Wissensalterung.
Abnahme:

Nur gültiges und freigegebenes Wissen wird bereitgestellt.
AP22 – Gemeinsame Skills und Fehlergedächtnis
AP08-Kandidatenpfad ausbauen; bestehende Skill-IDs, Fehlerbuch und Ableitungsreferenzen verwenden.
- Skill-Verträge.
- Fehlerursachen.
- Geprüfte Korrekturen.
- Gezielte Wissensverteilung.
- Versionsabhängigkeiten.
Abnahme:

Geprüfte Erfahrungen sind durch geeignete Agenten und Modelle wiederverwendbar.
AP23 – Lehrer, Reflexion und Prüfer verbinden
Die in AP08 verbundenen Rollen nicht erneut anlegen; zusätzliche Quellen, Gültigkeitsbedingungen und unabhängige Qualitätssicherung erweitern.
- Lernkandidaten.
- Ursachenanalyse.
- Unabhängige Prüfung.
- Nutzungsrechte.
- Freigaben.
- Ableitungsreferenzen.
Abnahme:

Fehlerhafte oder unzulässige Lernmaterialien werden nicht ungeprüft aktiviert.
AP24 – Teacher-Student-System und Benchmarks
AP08-Baseline und validierten Kreislauf als Vorarbeit nutzen. Benchmark nach 15.05/15.06 mit getrennten unbekannten Aufgaben und vorab festgelegten Grenzwerten durchführen.
- Ausgangsleistung messen.
- Lernhilfe erstellen.
- Unbekannte Aufgabenvarianten prüfen.
- Ergebnisse vergleichen.
- Fähigkeitsnachweise aktualisieren.
Abnahme:

Mindestens ein erfolgreicher modellübergreifender Wissenstransfer ist nachgewiesen.
AP25 – Lernsystem und kontrollierte Verbesserung abnehmen
Isolierte Selbstreparatur gemäß 12.13, Selbstmodell-Aktualisierung und Schutzgrenzen prüfen (T108–T110). Kein produktiver autonomer Core-Umbau.
- Lernfortschritte.
- Wissenswiderruf.
- Umlernen.
- Skill-Rollback.
- Agentenanweisungen.
- Regressionen.
- Gezielte Verteilung.
Abnahme:

Das Lernsystem verbessert nachweislich geeignete Arbeitsabläufe und verbreitet keine ungeprüften Erkenntnisse.
KOL-F06 – OPTIMIERUNG UND ABSCHLUSS
AP26 – Performance, Kosten und Ressourcen optimieren
- Baseline vergleichen.
- Engpässe identifizieren.
- Modellwahl verbessern.
- Kontextverbrauch begrenzen.
- Ressourcenkonkurrenz kontrollieren.
- Langzeitgrenzen bestätigen.
Abnahme:

Definierte Leistungs- und Ressourcenbudgets werden eingehalten.
AP27 – Zweiten vollständigen Fachpilot durchführen
- Realer Blender-, Musik- oder vergleichbarer Fachauftrag.
- Mehrere beteiligte Agenten.
- Unterschiedliche Modelle.
- Tatsächliche Programmergebnisse.
- Unabhängige Prüfung.
- Wissenstransfer.
Abnahme:

Nachgewiesener Nutzen außerhalb des künstlichen Minimalprototyps.
AP28 – Sicherheits-, Last- und Wiederherstellungstests
- Sämtliche anwendbaren Tests T01–T122 abschließen.
- Teilausfälle prüfen.
- Migration prüfen.
- Updates prüfen.
- Langzeitbetrieb prüfen.
- Regressionen prüfen.
Abnahme:

Keine offenen kritischen Fehler.

Verpflichtende nicht ausführbare Tests bleiben Blocker der betreffenden Abnahme.
AP29 – Zukunftsverträge und unabhängige Gesamtprüfung
- Schnittstellen dokumentieren.
- Erweiterbarkeit nachweisen.
- Architekturgrenzen bestätigen.
- Anforderungs- und Testmatrix vervollständigen.
- Unabhängige Gesamtprüfung durchführen.
Abnahme:

Vollständiger, widerspruchsfreier und nachvollziehbarer Nachweis des bestätigten Umfangs.
AP30 – Gesamtabnahme und Wartungsübergang
- Ergebnisnachweise kontrollieren.
- Verbleibende Einschränkungen dokumentieren.
- Abschlussbericht erstellen.
- Abnahmeentscheidung dokumentieren.
- Geprüften Umfang einfrieren.
- Wartungsstatus aktivieren.
Abnahme:

Sämtliche verpflichtenden Fähigkeiten des bestätigten Umfangs sind technisch nachgewiesen.
19. ABHÄNGIGKEITEN UND EINORDNUNG
19.01 Baureihenfolge
S0 (kleiner Strukturtest, Teilnachweis bestehender APs) → KOL-F01 (Delta und Erfassung ab sofort) → KOL-F02 (V0a, frühe Lernfoundation) → KOL-F03 (Chat-Erweiterung) → KOL-F04 (Agenten/Modelle, V0b) → KOL-F05 (Lernen vertiefen und Selbstreparatur isoliert prüfen) → KOL-F06 (Gesamtabnahme).

AP01–AP05 liefern bereits Entwicklungsnachweise. AP07 importiert diese, AP08 schließt den Lernkreis, AP10 aktiviert ihn kontrolliert für nachfolgende Arbeitspakete. AP13 und AP21–AP25 sind Erweiterungen, keine zweite Implementierung. AP15/AP20 vervollständigen V0b. Die reguläre Arbeit nach AP10 liefert den Nachweis T112. Fachprogramme und externe Agenten benötigen für V0a keine vollständige Anbindung.

Unabhängige vorbereitende Tätigkeiten dürfen parallel stattfinden.

Sicherheits- und Architekturabhängigkeiten werden nicht übersprungen.

Die Prüfung sämtlicher späterer Ausbaustufen beginnt bereits bei der Planung des Minimalprototyps.

Jeder Auftrag innerhalb aller KOL-F01–F06 und der übrigen Hauptmasterplan-Bereiche nutzt die Übergabe 21.03–21.05. Der Fachabschluss und Lernimport sind getrennt nachweisbar. Der Übergabepfad wird nach AP10 nicht nochmals implementiert. S0 prüft lediglich den vorhandenen Pfad; bestehende APs bleiben maßgeblich. AP21 vertieft Wissenslebenszyklus und Widerruf, AP25 vertieft Lern-/Selbstreparaturnachweise, AP26 misst Aktualisierungsaufwand, AP28/AP30 bewerten verbleibende verpflichtende Szenarien.
19.02 Einordnung im NEXUS-Hauptmasterplan
Die frühe Foundation wird so weit wie möglich vor den weiteren umfangreichen Fachentwicklungen eingeordnet. Nur die für V0a tatsächlich erforderlichen Grundfunktionen müssen stabil sein; übrige Entwicklungsarbeiten liefern bereits Beobachtungsnachweise über die Übergaberegel.

Vorausgesetzte Grundfunktionen:
- Ausreichend stabiler Auftragskern.
- Eindeutige Agentenidentitäten.
- Eindeutige Modellprofile.
- Durchsetzbare Freigaben.
- Zuverlässige relevante Wissensverwaltung.
- Kontrollierte Werkzeugausführung.
- Geeignete Persistenz.
Bereits vorhandene Arbeitspakete für Modellrouting, Wissen, Auftragsverwaltung und Werkzeuge werden referenziert oder erweitert.

Sie werden nicht ohne Abgleich erneut implementiert.
19.03 Prüfungen innerhalb jeder Bauphase
Jede Bauphase erhält:
- Bestandsprüfung.
- Zieldefinition.
- Architekturprüfung.
- Relevante Machbarkeitsprüfung.
- Implementierungsfreigabe.
- Funktionsprüfung.
- Fehlerprüfung.
- Konkurrenzprüfung.
- Dokumentation.
- Abnahme.
Jedes Arbeitspaket verwendet die acht Redline-Grundsätze entsprechend seinem Umfang und liefert einen autorisierten Entwicklungsnachweis. Relevante Fehler, Ursachen, Alternativen, Korrekturen und Tests werden als Quellen für den vorhandenen Lernkreislauf bereitgestellt.
20. ZUKUNFTSANALYSE
20.01 OpenWebUI wird verändert
Risiko:

Native Schnittstellen oder Funktionen ändern sich.

Gegenmaßnahme:

Versionsabhängige Adapter, Vertragstests, kontrollierte Updates und Rückrollbarkeit.

Keine unnötigen direkten Änderungen am OpenWebUI-Kern.
20.02 Ein Modellanbieter entfällt
Risiko:

Agenten werden unbrauchbar.

Gegenmaßnahme:

Trennung von Agentenrolle und Ausführungssystem, portable Übergabekontexte und geeignete alternative Modelle.
20.03 Neue Modelle unterstützen andere Fähigkeiten
Risiko:

Bestehende Agentenlogik funktioniert nicht mehr.

Gegenmaßnahme:

Fähigkeitsnachweise, Adapterverträge und kontrollierte Kompatibilitätsprüfung.
20.04 Agentenanzahl steigt stark
Risiko:

Kommunikationschaos und Ressourcenüberlastung.

Gegenmaßnahme:

Gezielte Ereignisverteilung, begrenzte aktive Ausführung, kontrollierte Delegation und Warteschlangengrenzen.
20.05 Wissensbestand wächst
Risiko:

Steigender Kontextverbrauch, veraltetes Wissen und widersprüchliche Erkenntnisse.

Gegenmaßnahme:

Inkrementelle Aktualisierung, gezielter Abruf, Versionsverwaltung, Ableitungsreferenzen und kontrollierte Invalidierung.
20.06 Programme erhalten Updates
Risiko:

Bisher funktionierende Werkzeugaufrufe und Skills werden inkompatibel.

Gegenmaßnahme:

Programmversionen, Vertragsprüfungen, erneute Fähigkeitsnachweise und Sperrung betroffener Skills.
20.07 Mehrere Rechner werden angeschlossen
Risiko:

Verteilte Zustände und Konkurrenz führen zu widersprüchlichen Ergebnissen.

Gegenmaßnahme:

Stabile IDs, eindeutige Auftragsautorität, idempotente Operationen und austauschbare Ausführungsadapter.

SQLite bleibt zunächst lokal zuständig.

Eine SQLite-Datenbankdatei wird nicht unkontrolliert von mehreren entfernten Rechnern gemeinsam beschrieben.

Verteilte Speicherung erhält bei nachgewiesenem Bedarf einen eigenen Migrationszyklus.
20.08 Eigene Rust-/Tauri-Anwendung
Risiko:

Die Zusammenarbeit ist fest in OpenWebUI verankert.

Gegenmaßnahme:

Oberflächenunabhängige fachliche Verträge.

Eine zukünftige Anwendung verwendet die NEXUS-Schnittstellen.

Ein Wechsel der Programmiersprache des Kerns erfolgt nur bei nachgewiesenem Vorteil.
20.09 Zukünftiges Modelltraining
Risiko:

Fehlende Herkunfts-, Lizenz- und Qualitätsinformationen verhindern geeignete Trainingsdatensätze.

Gegenmaßnahme:

Versionierte Lernmaterialien, Herkunftsnachweise, Rechteprüfung und getrennte Evaluationsdaten.

Keine umfangreiche ungenutzte Trainingsinfrastruktur auf Vorrat.
20.10 Zukünftige APORIA-NPC-Agenten
Risiko:

Spielagenten benötigen die gesamte Desktop-Infrastruktur oder erhalten unzulässige Systemrechte.

Gegenmaßnahme:

Trennung von Agentenfähigkeiten, Laufzeit, Kontext, Zustandsverwaltung und Werkzeugrechten.

Spielagenten erhalten eigene begrenzte Weltverträge.

Sie greifen nicht direkt auf allgemeine NEXUS-Shell-, Datei- oder Administrationsrechte zu.

Langfristig potenziell wiederverwendbar:
- Agentenidentitäten.
- Fähigkeitsbeschreibungen.
- Ereignisverträge.
- Lernmaterialformate.
- Ressourcenbudgets.
- Zustandsverträge.
- Evaluationsmethoden.
Die tatsächliche NPC-Integration benötigt eine eigene Architektur- und Performanceprüfung.
21. DOKUMENTATION UND NACHWEISSTRUKTUR
Vorgeschlagener Projektbereich:

NEXUS_Collaboration_Learning/

Zentrale Dokumente:
- MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md
- IST_STAND.md
- REDLINE_NACHWEISMATRIX.md
- ANFORDERUNGEN.md
- ARCHITEKTUR.md
- AUTORITAETSMATRIX.md
- INTEGRATIONSMATRIX.md
- SCHNITTSTELLENVERTRAEGE.md
- ZUSTANDSAUTOMATEN.md
- DATENMODELL.md
- INVARIANTEN.md
- RESSOURCENBUDGETS.md
- SICHERHEITSKONZEPT.md
- MODELLROUTING.md
- WISSENSLEBENSZYKLUS.md
- TEACHER_STUDENT.md
- BENCHMARK_KONZEPT.md
- TESTMATRIX.md
- MIGRATION_ROLLBACK.md
- ZUKUNFTSANALYSE.md
- ENTSCHEIDUNGSPROTOKOLL.md
- PLANPRUEFUNG.md
- ABSCHLUSSBERICHT.md
Unterordner:
- KOL-F01
- KOL-F02
- KOL-F03
- KOL-F04
- KOL-F05
- KOL-F06
Vorhandene zentrale Dokumente werden referenziert oder erweitert, sofern sie bereits dieselbe Zuständigkeit erfüllen.

Es müssen nicht sämtliche aufgeführten Dokumente als getrennte Dateien angelegt werden, wenn eine vorhandene Dokumentationsstruktur dieselben Nachweise eindeutig abdeckt.

Keine widersprüchlichen Dokumentationskopien.
21.01 Arbeitspaketdokumentation
Jedes Arbeitspaket dokumentiert:
1. Ziel.
2. Voraussetzungen.
3. Relevante Bestandskomponenten.
4. Betroffene Verträge.
5. Verantwortlichkeiten.
6. Invarianten und Gleichzeitigkeit.
7. Geplante Änderungen.
8. Ressourcenbudgets.
9. Risiken.
10. Tests.
11. Testergebnisse.
12. Bekannte Grenzen.
13. Rückrollverfahren.
14. Abnahmestatus.
Die Dokumentation wird in der vorhandenen Struktur geführt. Der vollständige bekannte Projektabdruck mit Delta nach 21.03–21.05 ist die verbindliche Abschlussübergabe; die 14 Punkte werden darin oder über eindeutige Referenzen abgedeckt, nicht erneut in parallelen Berichten ausgeschrieben.
21.02 Verbindliche Anforderungs- und Testmatrix
Jede verpflichtende Anforderung erhält eine eindeutige Referenz.

Zuordnung:

Anforderung → Verantwortliche Komponente → Schnittstellenvertrag → Arbeitspaket → Test → Prüfnachweis → Abnahmeentscheidung. Ergänzend Herkunft/Revision, bestehender AP-Verweis, Wiederverwendungsentscheidung, Lernkandidat/Skill-Referenz und Wirkung. Nachweise werden referenziert, nicht dupliziert.

Damit bleibt nachvollziehbar:
- Welche Anforderungen umgesetzt wurden.
- Welche Anforderungen geprüft wurden.
- Welche Nachweise fehlen.
- Welche Komponente verantwortlich ist.
- Welche Änderungen Regressionstests auslösen.
Keine Anforderung darf unbemerkt zwischen verschiedenen Arbeitspaketen verloren gehen.
21.03 Fortlaufender Projektabdruck: Inhalt und Zuständigkeit
Ein bestehendes, maßgebliches Projektabdruck-Dokument bzw. dessen bestehende modulare Struktur weiterführen. Den vorhandenen Dateinamen/Pfad und die Versionierungsmechanik aus dem Projekt übernehmen. Keine neue Ordnerhierarchie ohne konkreten Bedarf. Jede Abschlussübergabe enthält den vollständigen bekannten Stand (als aktualisiertes Dokument oder auflösbare, unveränderliche Versionsreferenz) und ein kompaktes Delta. Bei großer Dokumentation vollständige Sicht per Referenz bereitstellen, nicht den gesamten Inhalt in jeden Chat oder Modellkontext kopieren.
Bestandteil	Inhalt
Identität	Projekt, Auftrags-/AP-ID, Versuch, Basisrevision, neue Revision, eindeutige Übergabe-ID, autorisierter Erzeuger, Zeit, Schema-Version
Vollständiger bekannter Stand	Ziele, Komponenten und Verantwortungen, Verträge, Abhängigkeiten, bekannte Zustände und Versionen, validierte Fähigkeiten, Freigaben, bekannte Fehler, nächste Schritte und Wissenslücken; Quellen/Prüfstatus pro relevantem Eintrag
Untersuchungsdelta	Welche Bereiche untersucht wurden, welche vorhandenen Nachweise übernommen wurden, warum eine erneute Prüfung nötig war
Änderungsdelta	Vorher → Änderung/Begründung → Nachher; betroffene Datei-/Commit-/Vertragsreferenzen, hinzugefügt/geändert/entfernt, bekannte Seiteneffekte, Rückrollreferenz
Erfahrungsdelta	Gescheiterte Ansätze, belegte Ursachen oder als Hypothese gekennzeichnete Vermutungen, erfolgreiche Korrekturen, Tests und Nachweise, mögliche Skills und deren Grenzen
Abschluss	Fachlicher Status (auch Fehler/Abbruch/Pause), offene Blocker, nächste kleinste Aktion, verbleibende Ressourcen, Übergabe- und Wissensstatus


Der Projektabdruck zeigt auch nicht überprüfte/seit älterer Revision bekannte Zustände. Neue Aussagen dürfen fehlende Fakten nicht erfinden. Rohprotokolle, vollständige Quelltexte und große Artefakte nur als kontrolliert auflösbare Referenz, falls erforderlich; keine Zugangsdaten, privaten Modellgedanken oder nicht freigegebenen Chats. Nur dokumentierte Entscheidungen, beobachtbare Aktionen und objektive Ergebnisse erfassen. Vertrauliche Ausschnitte filtern, Rechte auf jeder Verwendung durchsetzen. Der Benutzer erhält nach jedem Auftrag den aktualisierten vollständigen bekannten Stand als Datei/Referenz und das kurze Delta im Abschlussbericht.
21.04 Automatische Übernahme in NEXUS und Lernstatus
Die vorhandene Kommunikationsfoundation überträgt Berichtrevision und Delta (bzw. autorisierte Referenz) an den vorhandenen Core/Wissenspfad. Adapter übersetzen nur den Transport. Zuordnungen zu bestehenden Modulen prüfen: Projektabdruck/Git, Auftragskern, Datenfilter/Freigaben, SQLite, Wissen & Internet/Knowledge/Chroma, Lehrer, Reflexion, Prüfer, Fehlerbuch und Leistungsbuch. Keine zweite fachliche Autorität. Vorgeschlagene logische Operationen: Übergabe registrieren, Basis prüfen, Delta übernehmen, Status abfragen, bestätigte Projektsicht lesen und berechtigten Wissens-/Skill-Kandidaten vorschlagen. Tatsächliche Namen und Verträge aus dem Bestand übernehmen.

Status getrennt führen (in bestehenden Zuständen/Metadaten abbilden, keine zweite Auftragsmaschine):
- Facharbeit: erfolgreich / fehlgeschlagen / abgebrochen / pausiert / unklar.
- Übergabe: lokal gesichert / zur Zustellung vorgemerkt / angenommen / abgeglichen / übernommen / Konflikt / zurückgestellt / abgelehnt.
- Wissen: Kandidat / geprüft / freigegeben / indexiert bzw. regulär abrufbar / gesperrt.
- Lernen: nicht erforderlich / ausstehend / Kandidat erstellt / überprüft / angewendet / Wirkung gemessen / verworfen.
Empfangsbeleg bestätigt nur Empfang. Übernahmebeleg bindet Übergabe-ID, Quell- und Zielrevision, betroffene Wissensreferenzen und tatsächlichen Status. Ein normaler berechtigter Abruf bestätigt Nutzbarkeit. Freigabe und unabhängige Prüfung bleiben erforderlich, bevor ungesicherte Erkenntnisse zu bestätigtem Wissen oder aktiven Skills werden. Objektive unveränderte Fakten brauchen keine erneute Modellbewertung; Klassifizierung nach bestehender Freigabepolitik. Nicht jede Übergabe erzeugt einen Skill. Der Core aktualisiert das Selbstmodell mit belegten Änderungen; Lehrer/Reflexion verarbeiten nur relevante neue Erfahrungen. Zuständige Agenten erhalten nur benötigtes freigegebenes Wissen. Keine pauschale Aktivierung aller Agenten.

Nach jedem Auftrag automatisch aktualisierten Bericht und Delta übergeben; solange die Schnittstelle fehlt, in der bestehenden Dokumentation dauerhaft vormerken, mit stabiler ID und späterem Importbeleg. Bei fehlgeschlagener Übermittlung nur Übergabe wiederholen, keine Fachaktion. Abschlussbericht zeigt offene Übergaben ausdrücklich; spätere Übernahme wird in derselben Historie bestätigt. Die Abschlussroutine selbst erzeugt keinen weiteren selbsttriggernden Auftrag. Lernjobs dürfen eigene relevante Nachweise liefern, aber nur begrenzte, explizit erlaubte Folgeaktivierung nach 08.04/T111. Keine unendliche Berichtskette.
21.05 Schnelle Aktualisierung, Konsistenz und Sonderfälle
- Vor Auftrag den aktuellen Projektabdruck und nur relevante Abschnitte/AP-Nachweise verwenden. Git-Revision, gezielte Änderungslisten und vorhandene Versionsinformationen zuerst nutzen. Nicht ständig sämtliche Dateien hashen, sämtliche Chats lesen oder den Projektbaum neu indexieren. Unversionierte/extern geänderte relevante Ressourcen gezielt prüfen; Git allein beweist nicht deren Unverändertheit.
- Delta auf stabile Einträge/Referenzen und Basisrevision beziehen. Unveränderte Aussagen übernehmen, Status/Quelle/letzte bestätigte Revision erhalten. Eine Korrektur oder Löschung als ausdrückliche Operation mit Herkunft und Gültigkeit behandeln; fehlender Eintrag ist keine Löschanweisung. Keine stillen Überschreibungen.
- Eindeutige Übergabe-ID und Inhaltsfingerabdruck für das tatsächlich übertragene Delta/Manifest verwenden. Gleiche ID und gleicher Inhalt sind idempotent; gleiche ID und anderer Inhalt ein Konflikt. Fehlende Basis nachfordern oder vorhandene autorisierte Revision laden. Späte Ereignisse dürfen jüngeren Zustand nicht zurücksetzen. Parallele Bearbeitung über bestehende Revisionsprüfung; kollidierende Änderungen zur Klärung, sichere nicht kollidierende Änderungen nur nach geprüftem Abgleich.
- Bericht und Delta müssen dieselbe Revision beschreiben. Bei lokalem Teilfehler konsistenten Zustand wiederherstellen und Übergabe als ausstehend führen. Bestehende atomare Persistenz/Outbox oder gleichwertige Zustellung nutzen, soweit vorhanden; über unterschiedliche Speicher hinweg verlässlichen Abgleich und Wiederaufnahme statt behaupteter globaler Transaktion. Bei Absturz, verlorener Antwort oder Ausfall von NEXUS/Chroma keine falsche Erfolgsmeldung. Festplattenmangel, ungültiges Schema, fehlende Berechtigung und unerreichbare Quellen sichtbar behandeln; begrenzte Wiederholungen und bestehende Fehlerprotokollierung verwenden.
- Indexierung und Lernverarbeitung nach Inhaltsänderung, Berechtigungsänderung und Abhängigkeiten auslösen. Keine erneute Einbettung unveränderter Inhalte; Filter/ACL-Änderungen auch ohne Textänderung wirksam machen. Löschung/Widerruf auf Projektsicht, Suchindex, Caches und abhängige Skills anwenden; historische Daten nur berechtigt nach vorhandener Aufbewahrungsregel. Ein Hash ersetzt keinen Rechte- oder Versionsnachweis.
- Bei großem Projektabdruck nur Manifest, Delta und tatsächlich relevante Abschnitte in den Modellkontext geben. Vollständige Sicht bleibt über Referenzen verfügbar. Keine mehrfachen Modellzusammenfassungen derselben Änderung. Umfang und Kosten im vorhandenen Leistungsbuch erfassen; Wiederverwendung und eingesparte Analysen anhand gezählter Neuprüfungen, Einbettungen, Modellaufrufe und Laufzeiten nachvollziehen. Vollscan nur bei begründetem Verlust der Basisintegrität oder explizit erforderlicher Bestandsaufnahme, getrennt freigeben, betroffenen Umfang begrenzen.
- Neue Erkenntnisse führen zu einer gezielten Planrevision: betroffene Anforderung/AP/Test/Vertrag aktualisieren, bestehende IDs und gültige Nachweise erhalten, nur abhängige Fälle erneut prüfen. Keine vollständige Neuerstellung des Masterplans bei jeder kleinen Erkenntnis. Ein kurzer Delta-Bericht enthält nächste kleinste prüfbare Aufgabe; weitere Arbeit nur innerhalb der bestehenden Freigabe.
Nicht alle zukünftigen Störungen sind vorhersagbar. Neue tatsächlich beobachtete Fehler werden dem nächstliegenden bestehenden Test zugeordnet oder als zusätzlicher Nachweis aufgenommen; keine Wiederholung gültiger Tests nur wegen einer neuen Planversion.
22. REDLINE-NACHWEISMATRIX
A – Planen
01 – Ziel und Erlebnis:

Kapitel 01 definiert Benutzererlebnis, Funktionsumfang, Erfolg und Nichtziele.

02 – Ablauf und Wiederholbarkeit:

Kapitel 02 definiert Kollaborations- und Lernzyklen einschließlich Wiederholungsregeln.

03 – Kleinster vollständiger Versuch:

Kapitel 03 definiert den frühen internen V0a und den darauf aufbauenden V0b mit zwei Chats und zwei Modellen, Ergebnis, Prüfung, Lernhilfe und Neustart.

04 – Vorhandenes Wissen und Technik:

Kapitel 04 und 17 definieren Wiederverwendung und Bestandsprüfung.
B – Ordnen
05 – Zustände, Identitäten und Verantwortung:

Kapitel 05 definiert Autoritätsmatrix und Zustandsarten.

06 – Schnittstellen und Abhängigkeiten:

Kapitel 06 definiert Abfragen, Befehle, Ereignisse und Ergebnisverträge.

07 – Regeln, Autorität und Konkurrenz:

Kapitel 07 definiert Berechtigungen, Invarianten, Versionskonflikte und Seiteneffekte.

08 – Zeit, Lebenszyklus und Fehler:

Kapitel 08 definiert Zustandsautomaten, Fehlerklassen, Nachrichtenaktivierung und Teilausfälle.

09 – Ressourcen- und Qualitätsbudgets:

Kapitel 09 definiert Pilotgrenzen und verpflichtende Leistungsbudgets.
C – Umsetzen
10 – Inhalte und Arbeitsverfahren:

Kapitel 10 definiert Vorlagen, Modellverträge, Skills und Testdaten.

11 – Kleinsten vollständigen Baustein umsetzen:

Kapitel 11 und KOL-F02 definieren V0a; KOL-F03/F04 vervollständigen V0b.

12 – Ausführung und Konsequenzen:

Kapitel 12 definiert Ergebnisbestätigung, Modellzusammenarbeit und Lernzyklen.

13 – Erlebnis und Bedienbarkeit:

Kapitel 13 definiert frühe Benutzeroberflächen und Kontrollmöglichkeiten.
D – Absichern und Lernen
14 – Erhaltung und Wiederherstellung:

Kapitel 14 definiert Persistenz, Sicherung, Migration und Wiederaufnahme.

15 – Funktion, Qualität und Belastbarkeit:

Kapitel 15 definiert 122 Testszenarien und Lernbenchmarks.

16 – Abschließen und dokumentieren:

Kapitel 16 sowie AP29 und AP30 definieren den Abschlussumfang und Wartungsübergang.

Diese Matrix belegt die konzeptionelle Berücksichtigung aller 16 Schritte.

Sie ersetzt keine tatsächlich ausgeführten Tests.
23. VORAUSSETZUNGEN DER IMPLEMENTIERUNGSFREIGABE
Vor produktiver Umsetzung des jeweils bestätigten Umfangs müssen die dafür relevanten Nachweise vorliegen (AP10 für die frühe Foundation, spätere Gates für zusätzliche Funktionen):
- Vorhandener Systemabdruck mit bestätigtem relevantem Delta; keine vollständige Wiedererhebung ohne begründeten Bedarf.
- Aktueller Hauptmasterplan.
- Abgleich vorhandener Arbeitspakete.
- Relevantes Schnittstelleninventar.
- Tatsächliche Quellcodezuständigkeiten.
- Relevante Datenbankstrukturen.
- Nachgewiesene native OpenWebUI-Funktionsverfügbarkeit.
- Reproduzierbare relevante Fehlerursachen.
- Authentifizierungsstatus externer Agenten nur vor deren jeweiliger Integration, nicht vor V0a oder lokaler Kollaboration.
- Bestätigte Bedingungen der im jeweiligen Umfang tatsächlich eingesetzten Modelle und Anbieter.
- Gemessene Hardware- und Ressourcenbasis.
- Konkrete Pilotbudgets.
- Abgenommene erforderliche Verträge.
- Unabhängige Architekturprüfung.
- Erfolgreicher isolierter V0a vor produktiver Einführung der frühen Foundation; V0b vor Abnahme der erweiterten Kollaboration.
- Getestete Sicherungs- und Rückrollverfahren.
Ein isolierter Machbarkeitsprototyp darf vor der produktiven Implementierungsfreigabe erstellt werden, sofern er entsprechend abgegrenzt und freigegeben ist.

Offene Annahmen werden nicht als nachgewiesene Tatsachen dargestellt.
24. GESAMTABNAHME UND DEFINITION OF DONE
Die Bauphase erhält den Status NUR NOCH WARTUNG, wenn:
1. Der bestätigte Funktionsumfang vollständig umgesetzt ist.
2. V0a und V0b erfolgreich nachgewiesen wurden.
3. Mehrere Chats sicher zusammenarbeiten.
4. Unterschiedliche Agenten gemeinsame Aufgaben erledigen.
5. Unterschiedliche Modelle zusammenarbeiten.
6. Externe Agenten entsprechend dem bestätigten Umfang integriert sind.
7. Codex und Claude Code entsprechend diesem Umfang geprüft wurden.
8. Gemeinsames Wissen dauerhaft verfügbar ist.
9. Geprüfte Skills modellübergreifend wiederverwendbar sind.
10. Mindestens ein erfolgreicher Wissenstransfer nachgewiesen wurde.
11. Lernfortschritte anhand unabhängiger Aufgaben gemessen wurden.
12. Ergebniszustände zuverlässig bestätigt werden.
13. Konkurrenz und Mehrfachausführung kontrolliert behandelt werden.
14. Berechtigungen technisch durchgesetzt werden.
15. Aufträge nach Unterbrechungen wiederaufgenommen werden können.
16. Wissenswiderruf und veraltete Erkenntnisse korrekt behandelt werden.
17. Alle anwendbaren verpflichtenden Sicherheits- und Invariantentests bestanden sind.
18. Keine offenen kritischen Fehler bestehen.
19. Bestehende isolierte Chatfunktionen erhalten geblieben sind.
20. Ressourcen- und Kostenbudgets eingehalten werden.
21. Ein realer Fachpilot erfolgreich abgeschlossen wurde.
22. Architektur, Schnittstellen und Grenzen dokumentiert sind.
23. Sicherung, Wiederherstellung und Rückrollbarkeit nachgewiesen wurden.
24. Eine unabhängige Gesamtabnahme vorliegt.
25. Die frühe Foundation und der eigene Wissensschreib-/Abrufpfad aus V0a nachweislich von weiteren APs wiederverwendet werden (T101–T122 bewertet; alle anwendbaren Pflichtfälle bestanden).
26. Das versionierte Selbstmodell und die isolierte Selbstreparatur nach Redline einschließlich unabhängiger Kontrolle und Rückrollnachweis funktionieren. Keine unbegrenzte produktive Selbstmodifikation wird daraus abgeleitet.
27. Der fortlaufende vollständige bekannte Projektabdruck samt Deltas nach jedem Auftrag in NEXUS übernommen, berechtigt abrufbar und ohne unnötige Neuverarbeitung ist; T113–T122 bewertet, alle anwendbaren Pflichtfälle bestanden.
Ist eine verpflichtende Anbieterintegration mangels Zugang nicht ausführbar, darf sie nicht als abgenommen dargestellt werden.

Ein bewusst reduzierter Abnahmeumfang benötigt eine dokumentierte Entscheidung des Benutzers.
25. ABSCHLIESSENDE ARCHITEKTURENTSCHEIDUNG
NEXUS erhält eine gemeinsame modulare Kommunikations-, Kollaborations- und Lernfähigkeit, die durch den bestehenden Core und dessen Fachkomponenten getragen wird. Der universelle Bauzyklus wird zum ausführbaren Arbeitsprinzip von NEXUS selbst.

Sie verbindet die bestehenden Chats, Agenten, Modelle, Werkzeuge und Fachprogramme.

Die bestehende Architektur bleibt erhalten, sofern ihre Eignung nachgewiesen ist.

Neue Komponenten werden ausschließlich dort entwickelt, wo benötigte Fähigkeiten tatsächlich fehlen.

Alle geeigneten Agenten können dieselben gemeinsamen Arbeits- und Lernverträge verwenden.

Modelle bleiben austauschbar.

Bestätigte Erkenntnisse werden gezielt weitergegeben.

Fehler werden an ihrer Ursache behoben.

Die praktische Leistung lokaler Modelle wird durch geprüfte Skills, relevantes Wissen und kontrollierte Lernprozesse verbessert.

Tatsächliches Training von Modellgewichten bleibt eine spätere eigenständige Erweiterung.

Der Benutzer behält die Kontrolle über Aufgaben, Modelle, Werkzeuge, Kosten, Daten, Lernmaterialien und Berechtigungen.

Nach erfolgreicher Abnahme endet diese Bauphase.

Die abgenommenen Komponenten werden nicht grundlos erneut umgebaut.
26. ENDGÜLTIGER ZIELZUSTAND
NEXUS ist kein System isolierter Einzelassistenten mehr, sondern ein modularer KI-Verbund mit kontrollierter Zusammenarbeit.

Ein Benutzerauftrag kann mehrere Chats, Agenten und Modelle einbeziehen.

Die Beteiligten teilen relevante Arbeitsstände, unterstützen sich gegenseitig und übernehmen geprüfte Erkenntnisse.

Leistungsfähigere Modelle können geeignete lokale Modelle unterstützen.

Lokale Modelle können ebenfalls geprüfte Erkenntnisse an andere Modelle weitergeben.

Der Lehrer bereitet Lernmaterial auf.

Die Prüfer kontrollieren seine Qualität.

Die Reflexion erkennt Verbesserungsmöglichkeiten.

Das Wissenssystem erhält bestätigte Erkenntnisse.

Das Leistungsbuch misst ihren Nutzen.

Der Modellrouter berücksichtigt nachgewiesene Fähigkeiten.

Der Auftragskern koordiniert die gemeinsame Arbeit.

Das Freigabesystem schützt Benutzer, Projekte und Ressourcen.

NEXUS beobachtet seine eigene Entstehung über erlaubte Schnittstellen, erstellt und verteilt überprüfte Wissenskandidaten und Skills eigenständig. Es verbessert seine praktische Leistungsfähigkeit, plant Wartung und erprobt Reparaturen kontrolliert, ohne sich unkontrolliert selbst umzubauen.

Die Architektur bleibt offen für zukünftige Modelle, Programme, Oberflächen und spezialisierte Spielagenten.
27. PRÜFPROTOKOLL DER PLANREVISION V3.2 UND FRÜHE NACHWEISMATRIX
Dokumentbasierte Prüfung, nicht mit Laufzeittest oder unabhängiger Freigabe verwechseln.
Anforderung	Bestehende Zuständigkeit (zu bestätigen)	AP	Akzeptanznachweis
Ein gemeinsamer Rahmen, Adapter statt Parallelarchitektur	NEXUS-Steuerung, vorhandene Verträge, Register, Fachadapter	02/03/07/13	T05, T72, T75, T102
Beobachtung vom Beginn an, nachträglicher Import	Auftrags-/Toolabschluss, Code & Editoren, Git-Referenzen	01/06/07/19	T101, T104, T107
Eigenständige Wissensanlage und Abruf	Wissen & Internet, Knowledge, SQLite, Chroma	04/08/21	T41–T50, T103, T106
Fehler lernen, Kandidaten prüfen und weitergeben	Fehlerbuch, Reflexion, Lehrer, Prüfer, Freigaben	08/09/22/23	T42, T44, T45, T89, T105
Verhindern rekursiver Lernaktivierung	Auftragskern, Wächter, Budgets, Zustellung	07/09/17	T16, T83, T86, T111
Lernen nach Neustart und Widerruf	Persistenz, Wissensverwaltung, Freigaben	08/09/15/28	T49, T50, T64, T67, T100, T106
Beobachtbares weiteres Bauen	Bestehende Auftrags-/Ergebnisberichte, Lernpfad	10–30	T112
Zwei Chats, Modelle, Delegation	Bestehender Kern, Rollen-/Modellregister, OpenWebUI	11–20	T01–T20, T31–T40, T79
Messbarer Transfer	Leistungsbuch, Prüfer, Lehrer	08/24/25	T45–T48, T99
Selbstmodell, Redline und isolierte Selbstreparatur	Projektquellen, Planer, Coder, Prüfer, Freigaben, Git	02/06/25	T108–T110


| Fortlaufender vollständiger bekannter Stand und Delta | Bestehende Projektunterlagen, Git, Core | 01/07/09/15 | T113–T116 |
| Automatische Bericht-/Delta-Übernahme und Abruf | Bestehende Kommunikationsfoundation, Wissen & Internet, SQLite/Knowledge/Chroma | S0/07/08/09/10 | T117–T120 |
| Gezielte Aktualisierung und kontingentsparendes Lernen | Leistungsbuch, Wissensabgleich, Auftragskern, Wächter | 10/25/26 | T121/T122 |

Prüfdurchgang 1 – Anforderungen und Bestand: V3.0 enthält bereits Kommunikationsverträge, Outbox-Prüfung, Register, Lernrollen, Wissen, Freigaben und 100 Szenarien. Deshalb bleiben APs und Autoritäten bestehen; AP01 wird zum Delta-Abgleich. Neue Lücken sind als Prüfpunkte, nicht als bereits vorhandene Funktionen ausgewiesen.

Prüfdurchgang 2 – Abhängigkeiten und Bootstrap: Lernsystem kann sich vor seiner Existenz nicht selbst beobachten. AP01–AP05 liefern versionierte Übergaben, AP07 importiert, AP08 speichert/prüft/verteilt, AP10 macht den Pfad nutzbar. V0a benötigt weder vollständige Chat-Kollaboration noch zwei Modelle noch externe API; V0b baut darauf auf. Kein zirkulärer Freigabepfad.

Prüfdurchgang 3 – Fehler, Sicherheit und Autorität: Zustellung ist nicht Verarbeitung, Speicherung nicht Freigabe, Freigabe nicht Abruf, Abruf nicht Lernen. Doppelte Ereignisse, veraltete Indizes, widerrufene Rechte, externe Seiteneffekte, Selbstbestätigung und Lernrekursion werden separat geprüft. Änderungen an eigener Sicherheitsautorität sind ausgeschlossen. Bestehende Sicherheits- und Zuständigkeitsregeln bleiben maßgeblich.

Prüfdurchgang 4 – Erweiterbarkeit und Kosten: gemeinsame Verträge statt universellem fachlichen Zentraldienst; Adapter statt komponentenspezifischer Lernsysteme; lokaler, sequenzieller Pilot mit bestehendem Speicher und ohne neue Dienste. Neue Fachfähigkeiten, vollständige externe Agentenanbindung, echtes Modelltraining und Mehrrechnerbetrieb bleiben getrennte Ausbauziele. Aufwand und Risiko von Umbau gegenüber Neuentwicklung müssen anhand tatsächlicher Codepfade nachgewiesen werden.

Prüfdurchgang 5 – Nachweis und Abschluss: frühes Funktionsgate AP10 und späteres vollständiges Kollaborations-/Lerngate sind getrennt; vorhandene Tests werden referenziert, T101–T112 aus V3.1 schließen spezifische Beobachtungs- und Selbstreparaturlücken; T113–T122 ergänzen die Übergaberegeln. Ein erfolgreiches JSON-Beispiel beweist keine allgemeine Intelligenz oder produktive Selbstreparatur. Testausführung, genaue Bestandsentscheidung und unabhängige Freigabe bleiben offene Arbeitspunkte vor produktiven Änderungen.

Offene Entscheidungen für AP01–AP05: tatsächliche zuständige Module/Dateipfade und Datenbankgrenzen, vorhandene durable Zustellung, Schreib-/Lösch-API der Wissensverwaltung, genaue R0/R1/R2-Regeln, verfügbares lokales Modell, aktuelle AP-Abnahmen, Budget-/Aufbewahrungsgrenzen und sichere Testarbeitskopie. Keine erfundenen Endpunkte oder angenommenen Installationen.
27.01 Nachprüfung V3.2
1. Umfang: V3.1 bleibt direkte Grundlage; alle 16 Redline-Schritte, 6 KOL-Phasen, 30 APs und 112 bestehenden Tests bleiben erhalten. Nur die beiden konkret geforderten Erweiterungen, ein kleiner Strukturtest S0 und zehn zugeordnete Akzeptanzfälle kommen hinzu. S0 ist kein zusätzlicher Implementierungsauftrag außerhalb bestehender APs.
2. Autorität und Wiederverwendung: Projektabdruck ist versionierte Projektsicht; Fachquellen bleiben maßgeblich. Vorhandene Auftrags-/Wissens-/Lernpfade nutzen; kein zweites Wissenssystem und keine pauschale Neuinventarisierung. Tatsächliche Eignung und Änderungsaufwand bleiben zu belegen.
3. Abhängigkeiten und Bootstrap: fehlende Aufnahmeschnittstelle blockiert nicht die Erfassung; dokumentierte Übergabe wird vorgemerkt. S0 testet den existierenden Pfad, V0a weist die gesamte Lernkette nach. Fachabschluss nicht mit Zustellung, Indexierung oder Lernwirkung vermischen. Produktive Freigaben bleiben unverändert.
4. Gegenbeispiele: parallele/verspätete Deltas, fehlende Basis, doppelte IDs, falsche Erfolgsmeldung, Absturz, Widerruf, unvollständiger Bericht, gescheiterte Aufgaben und Lernschleifen führen zu definierten Zuständen, nicht zu stiller Überschreibung oder erneuter Fachausführung. T113–T122 ergänzen und referenzieren vorhandene Tests.
5. Kosten und Aktualisierung: kleine Delta-Updates, bestehende Referenzen und gezielte Prüfungen statt erneutem Vollscan; kein unbedingter Modellaufruf, kein Neuindexieren unveränderter Inhalte; kurze aufeinanderfolgende Aufträge und Stop-Regel. Ein erfolgreiches S0 ist kein Beweis für autonomes Lernen oder Selbstreparatur.
Diese Prüfung ist dokumentbasiert. Der reale Projektabdruck, Quellcode, Berechtigungen und tatsächliche Laufzeit wurden nicht geprüft. Die nachfolgenden Codex-Aufträge liefern diese Nachweise. Unabhängige technische Prüfung und Freigabe bleiben offen. Alle künftig auftretenden Eventualitäten lassen sich nicht garantieren; neue Fälle werden gezielt ergänzt, ohne bestehende Nachweise zu duplizieren.
VERBINDLICHER LEITSATZ
Ziel verstehen.

Vorhandenes nutzen.

Verantwortung klären.

Regeln und Grenzen festlegen.

Klein und vollständig umsetzen.

Früh prüfen.

Ergebnisse erhalten.

Lernen und gezielt weitergeben.

Was kann gleichzeitig passieren – und was muss trotzdem stimmen?
ABGLEICH 11.12.2026 – APORIA-WISSENSKETTE, KONTEXTSENSITIVITÄT UND WISSEN HINZUFÜGEN

Anlass: Nutzeranforderungen vom 11.12.2026 (Universumsfragen in „Automatisch“, Antwortformen, Agentennetz statt Einzelagent, Bildsuche mit Anzeige, später Sound/Video/3D aus denselben Daten, Bedeutungsliste für alle Stichwort-Auslöser, Wissen per Chat mit Sicherheitsfrage hinzufügen). Dieser Abgleich legt keine neue Architektur und keinen zweiten Plan an; er ordnet die Anforderungen den vorhandenen KOL-APs zu. Tests T123–T129 ergänzen 15.03.

Zuordnung:

| Anforderung | KOL-AP | Wiederverwendeter Bestand | Stand 11.12.2026 |
|---|---|---|---|
| Universumsfrage → Vermittler „Automatisch“ → APORIA-Rechercheur → Chat | AP16 Agentenauswahl, AP18 Routing | Pipe „Automatisch“, Modellkatalog, Ordnerfreigaben/Diagnosekern (nur lesen), Themen-Router | Implementiert, getestet; Browserabnahme Nutzer offen |
| Stichwort- und Abschnittssuche (Grundform, Technologien …) | AP16 | diagnose.aporia_suchen | Implementiert, getestet (T124) |
| Antwortform je Frage | AP16 | Rechercheur-Systemtext + Hinweis der Pipe | Implementiert, getestet (T125) |
| Bedeutungsliste (Kontextsensitivität) für alle Stichwort-Auslöser | AP18 (10.05 Adaptive Modellwahl) | EINE Datei NEXUS/bedeutungen.json; vorhandene Regeln (Katalog, Werkzeugsignale, Router, aporia_suchen) prüfen den erweiterten Text – keine zweite Erkennung | Implementiert, getestet (T123) |
| Wissen per Chat hinzufügen mit „Sind Sie sicher?“ | AP21 | Werkzeug „Wissen & Internet“ (_ablegen, Wissensbanken, frage_nutzer, Datenfilter) – keine zweite Wissensverwaltung | Implementiert, getestet (T126); Browserabnahme offen |
| Agentennetz: Rechercheur → Fachagent (Zusammenfassung, Ideen, Bildprompt) → Prüfer | AP16/AP17/AP20 | Team-Ablauf (aporia_team_pipe 1.6, Netz-Modus), Rollenregister (team.gestalter = aporia-gestalter), Auftragskern/Auftragsbuch, Prüfer-Rolle | Vorgezogen auf Nutzerentscheidung 11.12.2026 18:31: implementiert, getestet (T127, 22/22 offline, 6 Live-Fälle); Browserabnahme offen |
| Musik-Pipeline: Songauftrag richtig deuten; Songwriter (nur Dossierdaten) + Komponist im Agentennetz | AP16/AP17/AP27 | Team-Ablauf (Netz-Modus), Werkzeug „Musik & Sound“ (musik_erzeugen), Rollenregister | Nutzerauftrag 11.12.2026; implementiert, getestet (47/47, 3 Live-Läufe) – Abnahme offen; Folge: Songserie + LMMS-Hybrid |
| Chatkontext ins Arbeitsgedächtnis (neue Chats, nachlesbar statt dauerhaft im Modellkontext) | AP20/AP21 | NEXUS-Arbeitsgedächtnis (KI_Projekte\ArbeitsGedächnis) | Nutzerauftrag 11.12.2026; implementiert, getestet (24/24) – Abnahme offen |
| Songserie (je Spezies ein Song, Hintergrundlauf, Nutzerbewertung mit 10 Aspekten + Note = Lernen) | AP16/AP17/AP27 | songserie.py, Team-Ablauf, Automatisch-Weg, NEXUS-Steuerung | Nutzerauftrag 11.12.2026; implementiert, getestet (48/48, Live 2 Spezies) – Abnahme offen · Ausbau B1–B9 am 17.12.2026: siehe „Musik-Pipeline – Stand 17.12.2026“ unten |
| LMMS-Klang + Genre-Bibliothek (15 Richtungen, 8 Kombinationen) + Komponisten-Wissensbank (Klangrezepte des Nutzers, Lernen in _gelernt) | AP16/AP17 · LMMS-Steuerung 2.0 AP02/04/11/12/18/19 | Musik-Pipeline (lmms_klang, genre_bibliothek, komponist_wissen), Studio-Endpunkte | Nutzerauftrag 11.12.2026; implementiert, getestet (15/15, 19/19, 16/16) – Abnahme offen |
| Applio-Selbsteinstellung + eigenes Stimmmodell des Nutzers | AP27-Vorstufe (S3) | applio_auto, stimme_pruefen, stimme_trainieren | Nutzerauftrag 11.12.2026; Selbsteinstellung live getestet, Leonard-Stimme vom Nutzer abgelehnt (kratzig); eigenes Modell: Training läuft |
| Bildsuche mit Anzeige im Chat | AP16/AP27 | Diagnosekern (lesend), Bild-&-Video-Werkzeug | Geplant |
| Bild/Sound/Video/3D aus den Daten | AP27 (zweiter Fachpilot) | ComfyUI-, Musik-, Blender-Wege | Geplant |

Reihenfolge und Grenze: Laut 2863 folgt KOL-F04 auf KOL-F02 (AP10 noch nicht abgenommen) und KOL-F03. Die bereits umgesetzten Teile sind Erweiterungen vorhandener Komponenten im laufenden Betrieb (Wartungsöffnung nach 00.07 wegen bestätigter Fehler: falsche Universumsantworten). Die geplanten Teile (Agentenkette, Bildsuche, Fachausgaben) werden erst nach Entscheidung des Nutzers vorgezogen, und zwar als Teilnachweis von AP16/AP17 auf dem vorhandenen Team-Ablauf, nicht als eigener Orchestrator.

### Musik-Pipeline – Stand 17.12.2026 (Songserie-Ausbau B1–B9)

Anlass: 19 Thalassoiden-Songs brachen nach fertiger Musik mit SE09 „Abschnitt fehlt: bridge/build-up“ ab. Dazu kamen Nutzerwünsche vom 17.12.2026. Gearbeitet wurde nach dem Baustein-Zyklus. Bericht und Patch: `SONGEDITOR/B1-B9_2026-12-17/`. Die Einzelberichte liegen lokal in `KI_Daten\Agenten\Baustein_B*_Abschlussbericht.md`. Keine neue Architektur: alle Teile erweitern songserie.py, songserie_steuerung.py, das HUD, stimmenbibliothek.py, chat_werkbank.py, musikauftraege.py, die Team-Pipe und den Dossier-/Diagnosekern.

| Baustein | Inhalt | Stand 17.12.2026 |
|---|---|---|
| B1 | Abschnittserkennung (Klartext-Überschriften, Aliasse, Codes nicht singen), Ersatzabschnitt statt Abbruch | Getestet (33/33) – Abnahme offen; Live-Nachweis mit den 19 Songs offen |
| B2 | Stems (Gesang, Instrumental, Drums, Bass, Rest) immer im Songordner; 68 Altsongs nachgezogen | Getestet (29/29, 5/5) – Abnahme offen |
| B3 | Profile für Eingreifen (Genre, Rezept, Bausteine und Stimmen je Abschnitt) und Regeln; 13 Abschnitte | Getestet (16/16) – Klicktest offen |
| B5 | Regler eigene Stimme (Standard 60 %), wechselnde Begleitstimmen | Getestet (25/25) – Abnahme offen |
| B6 | Geänderte Spezies-Daten: Index-Frische über Elternordner, frische Dossier-Abschnitte zuerst | Getestet (21/21) – Abnahme offen |
| B7 | Aufträge nacheinander: nächster wartender Auftrag nach fertigem Stapel | Getestet (16/16) – Abnahme offen |
| B8 | Reiter „Auftragverzeichnis“: alle Fassungen, Abspielen, Bewertung je Song, Stems nachholen | Getestet (33/33) – Klicktest offen |
| B9 | Ändern-Dialog (Profil, Genre, Markenprüfung, Vorher-Vergleich, nur Text/nur Vertonung); Songwriter-Kontext mit Serienbewertungen und vergebenen Titeln | Getestet (22/22) – Klicktest offen |
| B4 | Klangbausteine hörbar umsetzen (Rezept-Index, LMMS-Rendering je Abschnitt ins Instrumental-Stem, Bericht je Song) | Geplant – nächster Baustein |

Befund außerhalb des Ausbaus: `ap0301b_test` scheitert an `musik-studio`, das im zentralen Rollenregister fehlt. Der Stand ist älter als dieser Ausbau, die Korrektur bleibt offen.

Nächste Schritte:
1. Steuerung in der EXE neu laden.
2. Klicktest durch den Nutzer.
3. Die 19 Thalassoiden-Songs mit „Nur Vertonung wiederholen“ nachziehen.
4. B4 bauen.

ENDE DES MASTERPLANS V3.2

Diese Version ist die vorgeschlagene konsolidierte Nachfolgefassung für diese Teilplanung. Der NEXUS-Hauptmasterplan und abgeschlossene APs bleiben maßgeblich; die Zuordnung und Freigabe erfolgen in AP01–AP05. Frühere Fassungen bleiben als Versionshistorie erhalten.
---

## Stand R1 V3.2 – Reparatur-Warteschlange und generischer NEXUS-Kern (17.12.2026)

| Baustein | Inhalt | Nachweis |
|---|---|---|
| R1 V3.2 | Reparaturen werden eingereiht statt abgelehnt (Worker, Lease/Fencing, Übernahme mit Manifest, Recovery mit 6 Prüfstufen); generischer Kern `NEXUS\kern` für alle Abteilungen (Probe-Abteilung als Nachweis); H1–H5 (Schema 1.1, ein Statusweg, ein Reservierungsweg, Recovery-Validierung, CSRF/Bearer + Rollen); Open-WebUI-Aktion `musik_reparatur`; keine Konsolenfenster; Lern-Outbox → fehlerbuch/lernbuch, Empfehlung abrufbar | Getestet (53+28+17+13+5, Regression 29/30, Rest vorbestehend) – **nicht abgenommen** |

`ap0301b_test`: `musik-studio` ist jetzt im Rollenregister; der Test läuft durch (35/38). Die übrigen Abweichungen sind älterer Register-Drift.

Nächste Schritte:
1. Abnahme R1 durch den Nutzer: Steuerfenster öffnen, „thalassoiden aporia 16“ reparieren lassen, Warteschlange/Banner/Stapelleiste ansehen; im Chat die Reparatur-Warteschlange abfragen.
2. Fenster-EXE neu bauen (Bearer statt Ausnahme für `neu_laden`).
3. R2: Fairness Serie↔Reparatur, kooperativer Abbruch, Feed-forward automatisch anwenden, 2-h-Dauertest.
4. B4 Klangbausteine (bleibt geplant).

Bericht: `Master_Plan_BAUen/SONGEDITOR/R1_V32_Reparatur_2026-12-17/README.md`

---

## Stand R1.1-A – Reparatur sichtbar und erreichbar (18.12.2026)

Grundlage: `ReperaturPläne/NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_1_OpenWebUI_0_14_1.md` (R1.1 V2.1).

| Baustein | Inhalt | Nachweis |
|---|---|---|
| R1.1-A | Chat-Router erkennt Reparatur-/Songserien-Fragen (statt Planer) und gibt `musik_reparatur` frei; `aktion="stand"` mit Restzeit (Median aus echten Läufen, sonst „keine belastbare Schätzung“); Statuszeile im Chat; eigener Banner `nexus-reparatur`; HUD: globaler Knopf „Alle Fehler reparieren“, Ring zeigt Reparatur/Warten, Markierung „★ zuletzt repariert/fertig“ in der Liste; Worker wartet bei RAM-Mangel ohne Schleife (20→120 s, ein Ereignis); Worker startet nach `neu_laden` wieder (Lease-Freigabe + Wiederholung) | Getestet (38+53+28+17+13+5, Regression ohne neue Fehler) – **nicht abgenommen** |
| R1.1-B | Planner-Agent (Rückfrage/Weiterleitung, Goldsets) | Geplant – offen |
| Open WebUI 0.14.1 | installiert, aber nicht aktiv (Server läuft auf 0.13.5); Verträge T46–T64 nicht geprüft | Nicht überprüft |

Grenzen: Open WebUI zeigt Banner erst nach Neuladen; Werkzeugaufrufe laufen nur im Browser-Chat (dort ungeprüft).

Bericht: `Master_Plan_BAUen/SONGEDITOR/R1_1_Sichtbarkeit_2026-12-18/README.md`
