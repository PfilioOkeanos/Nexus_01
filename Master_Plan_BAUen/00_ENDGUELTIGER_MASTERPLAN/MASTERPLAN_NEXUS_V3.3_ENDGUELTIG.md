# NEXUS – ENDGÜLTIGER MASTERPLAN V3.3

**Stand:** 18.12.2026 · **Status:** Verbindliche Gesamtfassung (Planungsdokument, keine Abnahme)
**Diese Datei ist der eine gültige Masterplan.** Sie enthält alle geltenden Pläne vollständig und unverändert (Teile 0–III) und davor einen Leitteil mit Rangfolge, Gesamtstand und Widersprüchen. Neue Stände werden **hier** unten im Abschnitt „Fortschreibung“ angehängt, nicht mehr in den Quelldateien.

> Hinweis: Plan R1.1 V2.1 und V2.2 verweisen auf einen „Kommunikations-/Lern-Masterplan V3.3“. Bis heute gab es ihn nicht als Datei. Diese Datei ist dieser V3.3.

## L1. Was diese Datei enthält

| Teil | Inhalt | Quelle (bleibt als Historie liegen) | SHA-256 der Quelle |
|---|---|---|---|
| 0 | Ziele des Nutzers | `Master_Plan_BAUen/Ziele/Ziele.md` | `8debbc0dc0b5947a…` |
| I | Hauptmasterplan V3.2: Grundsätze, Teil A–…, 30 APs, 122 Testszenarien, Stände bis R1.1-A | `Master_Plan_BAUen/ZUsammenfassung_masterPlan_deltas/MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md` | `18b164dfd0a63cfa…` |
| II | R1.1 V2.2: Reparatur- und Planner-Plan (B00–B10, T01–T80), Open WebUI 0.14.1 | `G01_verbindliche-kistruktur-dynamische-gedächnis_deltaverwaltung/masterPlan_g01/masterPlan_g01.md` (Dateiname irreführend: Inhalt ist R1.1 V2.2, nicht ein eigener G01-Plan) | `1b4a9d0b0ef9f2b8…` |
| III | R1 V3.2: generischer Produktionskern + Musikreparatur (umgesetzt) | `Master_Plan_BAUen/SONGEDITOR/R1_V32_Reparatur_2026-12-17/NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md` | `2a7a6f3c58e01e62…` |

**Nicht aufgenommen, weil vollständig ersetzt:** R1.1 V2.1 (`ReperaturPläne/NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_1_OpenWebUI_0_14_1.md`). V2.2 nennt V2.1 als Vorlage mit SHA-256 `920ddd11…41dd9`; die Prüfsumme der Datei stimmt damit überein (geprüft 18.12.2026). V2.2 behält laut eigener Aussage B00–B10, U1–U7 und T01–T64 und ergänzt T65–T80.

**Nicht hineinkopiert, nur verwiesen:** Abschlussberichte und Fixberichte (IST-Stand). Sie liegen unter `Master_Plan_BAUen/SONGEDITOR/`, `Master_Plan_BAUen/AP01…AP06`, `AP26_AP27` usw. und im NEXUS unter `KI_Daten\NEXUS\Dokumentation\`.

## L2. Rangfolge bei Widerspruch

1. Abnahmen durch den Nutzer und bereits abgenommene Funktionen.
2. Teil I (Hauptmasterplan): Grundsätze, AP-Struktur, Redline, Freigaberegeln.
3. Teil II (R1.1 V2.2): verbindliche Ausführungsgrundlage für alles rund um Reparatur, Status, Planner, Open WebUI 0.14.1.
4. Teil III (R1 V3.2): umgesetzter Kern; gilt, soweit Teil II nichts anderes festlegt.
5. Abschlussberichte beschreiben den IST-Stand. Sie ändern keinen Plan, sondern zeigen, was davon erreicht ist.

## L3. Gesamtstand am 18.12.2026 (Nachweisstufen getrennt)

| Bereich | Stand | Beleg |
|---|---|---|
| Hauptmasterplan V3.2, AP01–AP06, AP26/27, Songserie B1–B9, SV, MA1–MA4 u. a. | siehe Stände am Ende von Teil I und die jeweiligen Abschlussberichte | `Master_Plan_BAUen/…` |
| R1 V3.2 (Teil III) | **Getestet – nicht abgenommen** | `SONGEDITOR/R1_V32_Reparatur_2026-12-17/README.md`, Commit d82ed6b |
| R1.1 B00 Baseline | Teilweise: Sicherung + Rückrollmanifest vorhanden; Kompatibilitätsmatrix 0.14.1 (B00-U) fehlt | `SONGEDITOR/R1_1_Sichtbarkeit_2026-12-18/` |
| R1.1 B01 Routing | Implementiert, getestet (Router-Tests); im Browser-Chat nicht geprüft | dito, Commit 0609a2f |
| R1.1 B02–B04 Planner | **Geplant – offen** (R1.1-B) | – |
| R1.1 B05 Ressourcenwarteschlange | Implementiert, getestet | dito |
| R1.1 B06 globale Reparatur-Aktion | Implementiert, getestet | dito |
| R1.1 B07 Status/ETA | Implementiert, getestet; Live-Status in Open WebUI ohne Neuladen: BLOCKED (Banner erst nach Neuladen) | dito |
| R1.1 B08 Ring/Deployment | Implementiert, getestet per Code-/Server-Prüfung; Klicktest im Fenster: NOT_RUN | dito |
| R1.1 B09 Abnahmefälle | Teilweise: eigene Tests (38 + Regression) liefen; Zuordnung zu T01–T80 noch nicht gemacht; T46–T80 NOT_RUN | dito |
| R1.1 B10 Lernen | Geplant – offen | – |
| Open WebUI 0.14.1 | Installiert (Python312), **nicht aktiv**; Server läuft 0.13.5 (venv) | Abschlussbericht R1.1-A |

R1.1 gilt nach Teil II §13 als „R1.1-A getestet; B offen“, nicht als fertig. Abnahme vergibt nur der Nutzer.

## L4. Gefundene Widersprüche (dokumentiert, nicht still behoben)

- Dateiname `masterPlan_g01.md` im Ordner „G01 …“ enthält R1.1 V2.2, keinen eigenständigen G01-Plan. Ein eigener G01-Plan (verbindliche KI-Struktur, dynamisches Gedächtnis, Deltaverwaltung) liegt nicht als Datei vor; G01 wird in Teil II nur als Abhängigkeit/Register genannt.
- V2.1/V2.2 nennen „Masterplan V3.3“ als Basis, der nicht existierte → jetzt diese Datei.
- Teil I trägt im Kopf noch „Stand 09.12.2026“, enthält am Ende aber Stände bis 18.12.2026.

## L5. Nächste Schritte (Reihenfolge nach Teil II §13)

1. Nutzer: R1.1-A abnehmen (Fenster: Knopf, Ring, ★-Markierung; Open WebUI neu laden, Reparaturfrage stellen).
2. B00-U: Kompatibilitätsmatrix 0.14.1 erstellen, dann über Aktivierung von 0.14.1 entscheiden.
3. R1.1-B: B02–B04 (Planner), danach B09/B10 mit T01–T80.

## Fortschreibung

(Neue Stände hier anhängen: Datum, Baustein, Nachweisstufe, Bericht.)

---


---

# TEIL 0 – ZIELE DES NUTZERS

*Quelle: `Master_Plan_BAUen/Ziele/Ziele.md` · SHA-256 `8debbc0dc0b5947a80fc160756ce36d57c4e9d07450594910331fe44eb368a37` · unverändert übernommen*

---

Agenten die Parallel an aufgaben arbeiten können wie 3d modelle erstellen unreal szenen bearbeiten code schreiben videos schneiden social media bedienen 
open web ui soll die zentrale sein ziel ist per prompts code schrieben integrieren sounds erstellen und die werkzeuge bedienen videos generierne bilde generieren 
ziel handels system bedienen aktien analysieren und micro tranaktionen ausführen ein und verkaufen können 
youtube tiktok instagramm face book pflegen können mit neue videos 
ziel auf die performace achten des pc damit es nicht zu abstürze kommt nicht gleichzeitig videso generieren komplexe szenen bearbeiten und soudns erstellend as wäre zuviel 
sprachsteurung ausbauen damit ich ganz natürlich mit meiner zentrale reden kann 
sich selbst updaten und verbessern können dazu lernen 
sicherheits lücken herausfinden und selbstständig schlißene können 
vorschläge amchen können wie man geld verdienen kann und den markt analysieren 
eine visuelle oberfläche selbst ständig für jeden komplexen bericht ausarbeiten 
website erstellen können und ihre entwicklungsstand festhalten niederschreiben über sagenw ir github 
davinci resolve blender unreal krita audacity  comfy steuern können per prompt und selbst ständig nodes einbauen verbinden testen prüfen auf richtig keit und verbessern 
Agenten Solle sich selbst verbesser agenten die nichts dazu lernen oder fehler ausgeben werden durch ein schlaueres zuverlässigeres modell ersetzt 
weitere aufgaben die im chat reingeschrieben werden sollte für das training verwendet werden für die agenten und modelle die lokal laufen


---

# TEIL I – HAUPTMASTERPLAN V3.2 (Kommunikation, Zusammenarbeit, Lernen)

*Quelle: `Master_Plan_BAUen/ZUsammenfassung_masterPlan_deltas/MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md` · SHA-256 `18b164dfd0a63cfacc6948bb7ee3351612a6e029a6269c649b9e376d417d44ad` · unverändert übernommen*

---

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


---

# TEIL II – R1.1 V2.2: REPARATUR- UND PLANNER-PLAN (Open WebUI 0.14.1)

*Quelle: `G01_verbindliche-kistruktur-dynamische-gedächnis_deltaverwaltung/masterPlan_g01/masterPlan_g01.md` · SHA-256 `1b4a9d0b0ef9f2b81271778fdaf952749664e509233fd6653294a6d5fe3830ce` · unverändert übernommen*

---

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


---

# TEIL III – R1 V3.2: GENERISCHER PRODUKTIONSKERN + MUSIKREPARATUR

*Quelle: `Master_Plan_BAUen/SONGEDITOR/R1_V32_Reparatur_2026-12-17/NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md` · SHA-256 `2a7a6f3c58e01e6216636f44084f9f7402f4d281e624806a809046796cbf13b7` · unverändert übernommen*

---

# NEXUS R1 V3.2 – Generischer Produktionskern + Musikreparatur als erste Abteilung

**Stand:** 17.12.2026 · **Ersetzt:** R1 V3.1 · **Umsetzungsstand:** Stufe 1 + H1–H5 umgesetzt und GETESTET – NICHT ABGENOMMEN (siehe README.md / Abschlussbericht)

Dieses Dokument ist der verbindliche, überarbeitete Plan. Er wurde vor der Umsetzung gegen den echten Code geprüft (Teil A) und um die Anforderung des Nutzers ergänzt: *Implementierungen müssen auch für andere Systeme nutzbar sein – Ziel: selbstlernende Agenten.* Teil C enthält die fünf Hochrisiken des Nutzers mit der gebauten Lösung.

---

## Context

Der Nutzer hat R1 V3.1 (Musikreparatur auf dem NEXUS-Auftragskern) vorgelegt und möchte ihn prüfen und verbessern lassen. Wichtigster Punkt: Was in R1 gebaut wird, soll auch in **anderen Systemen** nutzbar sein (DaVinci, Blender, Software, Veröffentlichung, später andere Projekte als APORIA). Das langfristige Ziel sind **selbstlernende Agenten**.

V3.1 ist fachlich sehr gründlich (Fencing, Crash-Matrix, Outbox, Pfadsicherheit). Der Abgleich mit dem echten Code in `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\NEXUS` zeigt aber drei grundsätzliche Schwächen:

1. **Er ist musikzentriert gebaut und erst am Ende (R1.13) verallgemeinert.** Die Verträge kommen nach der Implementierung. Dadurch landet Generisches in `musik_reparatur.py` und muss später wieder herausgelöst werden.
2. **Mehrere Annahmen widersprechen dem Code** (siehe Befund). Ohne Korrektur entstehen genau die verbotenen „zweiten Wahrheiten“.
3. **Der Lernkreislauf ist nur halb geplant.** Erfahrungen werden gesammelt, aber es fehlt der Weg zurück zum Agenten (Feed-forward) und die Messung, ob eine Verbesserung wirkt. Ohne das ist es ein Protokollsystem, kein selbstlernendes System.

Ergebnis dieser Arbeit: ein überarbeiteter, verbindlicher Plan **R1 V3.2** als Markdown-Datei (ersetzt V3.1). Noch keine Code-Änderung.

---

## Teil A – Prüfbefund (am Code belegt, 17.12.2026)

| # | Plan V3.1 sagt | Code zeigt | Folge |
|---|---|---|---|
| A1 | Vertrag v1 mit `auftragstyp`, `abteilung`, `ziel_ref`, `art` verwenden (§4.6) | `vertraege/auftrag.schema.json` kennt diese Felder nicht; `auftraege.pruefen()` meldet „Feld unbekannt“ → **J01**. `projekt_id` ist fest auf `APORIA/HANDEL/KIZ/keins` begrenzt. `wiederholungsbudget` hat max. 3, Standard 3 (Plan: 2) | Eine Schemamigration v1→v1.1 ist **Pflicht**, keine Option. `projekt_id`-Enum blockiert andere Systeme → Projekte in Register auslagern |
| A2 | Anlegen + Einreihen in einer Transaktion (§4.5) | `auftraege.anlegen()` und `warteschlange.einreihen()` öffnen je eine eigene Verbindung; zwei Tabellen (`auftraege`, `warteschlange`) mit **doppeltem Status** | Es gibt bereits zwei Zustandsspalten. Zuerst festlegen: `auftraege.status` ist die Wahrheit, `warteschlange.status` wird abgeleitet oder in einer gemeinsamen Funktion `auftrag_einreihen()` in einer Transaktion geschrieben |
| A3 | J04-Idempotenz nutzen; fehlgeschlagen → erneut erlauben (§4.4) | `schluessel` ist `UNIQUE` in `auftraege` → ein erledigter **oder fehlgeschlagener** Auftrag mit gleichem Schlüssel blockiert für immer; `einreihen` prüft J04 nur per ID | Wiederholung = Übergang `fehlgeschlagen→wartend` am **selben** Auftrag mit neuem `versuch_id` (Übergang existiert bereits in `UEBERGAENGE`), kein neuer Auftrag. Neuer Auftrag nur bei neuer Zielrevision |
| A4 | Neue GPU-Sperre `.gpu.lock` (§6.1) | `warteschlange.py` hat schon `PROFILE` (inkl. `gpu_exklusiv`), Tabelle `reservierungen` und `sperren_arbeitsbereich`. `musiklauf_sperre.py` ist eine Dateisperre **pro Ablage** (`.musiklauf.lock`), nicht pro GPU | `.gpu.lock` wäre die zweite Ressourcenwahrheit. Wahrheit = `reservierungen` in `nexus.db`. Die Dateisperre bleibt nur als prozessübergreifender Schutz für Wege, die (noch) nicht über die Warteschlange laufen, und wird **innerhalb** einer Ressourcen-API gesetzt |
| A5 | `wiederaufnahme()` wiederverwenden (§9.1) | `wiederaufnahme()` setzt bei `ergebnis_vorhanden` direkt `fertig(ok=True)` – **ohne Validierung**, ohne Manifest-Prüfung | Widerspricht §8.6 („keine Vorwärtsübernahme allein aufgrund…“). Muss um einen Validierungs-Hook des Handlers erweitert werden |
| A6 | Lease/Fencing neu (§7) | Kein Lease, kein Heartbeat, keine Generation im Kern. `songserie_steuerung.py` hat eigene Laufverwaltung | Bestätigt: neu im **Kern**, nicht im Musikadapter |
| A7 | Statusrevision persistent (§10.3) | Kein Revisionsfeld; Checkpoints als JSON-Liste in `daten` (wächst unbegrenzt) | Eigene Tabelle `ereignisse` (append-only, `seq INTEGER PRIMARY KEY`) = Revision + Historie + Outbox in einem |
| A8 | Konsolenfenster an 4 Stellen (§3.1) | 128 `subprocess`-Aufrufe (ohne Tests/Sicherungen), nur 17 mit `CREATE_NO_WINDOW` | Umfang größer als geplant; Wächtertest zuerst schreiben, dann Liste abarbeiten |
| A9 | Lernsystem = `fehlerbuch` + `lernbuch` + B8 (§14) | Es gibt zusätzlich `leistungsbuch.py` (Wilson-Rangfolge, A/B-Vorzeichentest), `training/regelkandidaten.py`, `training/messlauf.py` (Kandidat vs. Basis), `training/gedaechtnis.py` (Embeddings), `training/bewertung.py` (B8), `skills_register.py`, `lehrbuch.py`, `schule.py`, `arbeitsgedaechtnis.py`, `lernbuch.korrekturen_fuer()` | Großer Teil des Lernkreislaufs **existiert schon**, aber verstreut. R1 muss sie anbinden, nicht neu bauen. Gefahr: §14 baut sonst parallel nach |
| A10 | `fehlerbuch`-Deduplizierung (§14.3) | Standardschlüssel = `sha256(quelle|auftrag_id|modell|beleg)` – kein `versuch_id`; zwei gleiche Fehler in zwei Versuchen desselben Auftrags werden zu **einem** | Schlüssel muss `ereignis_id` (Job+Versuch+seq) sein; `muster` getrennt (Feld existiert bereits) |
| A11 | Reparatur ist neu | `*.vorReparatur.bak` für `songserie_steuerung.py`, `musikauftraege.py`, `chat_werkbank.py`, HUD existiert → es gibt bereits eine Reparaturfunktion (R1 V2) | R1.0 muss den vorhandenen Reparaturweg kartieren und **migrieren**, nicht daneben bauen |

---

## Teil B – Verbesserungen für V3.2

### B1. Architektur umdrehen: Kern zuerst, Musik als Adapter („Contract-first“)

Drei Schichten mit harter Importregel (Test prüft das per AST):

```text
NEXUS/kern/        generisch, kennt keine Abteilung
  auftrag, warteschlange, arbeiter, prozess, ressourcen,
  uebernahme (Artefakt-Transaktion), ereignisse (Revision/Outbox),
  erfahrung (Lern-Andockpunkt), recovery
NEXUS/vertraege/   auftrag 1.1, abteilung 1, handler 1, ereignis 1, erfahrung 1, artefakt 1
NEXUS/abteilungen/<abteilung>.json   + Adapter-Modul (z. B. Agenten/musik_reparatur.py)
```

- `kern` importiert **nie** `abteilungen` oder `Agenten`. Adapter importieren nur `kern`.
- Bestehende Dateien bleiben am Ort; `kern/` darf zunächst dünne Fassaden über `auftraege.py`/`warteschlange.py` sein (kein Großumzug, entspricht §15.1).
- Der Abteilungsvertrag (alt R1.13) wird zu **R1.2** vorgezogen.

### B2. Handler-Vertrag (das zentrale Wiederverwendungsstück)

Jede Abteilung liefert einen Handler mit festem Lebenszyklus; der Kern ruft nur diese Methoden:

| Methode | Zweck | Musik | DaVinci (später) |
|---|---|---|---|
| `zielrevision(ziel)` | Hash der Eingaben | Liedtext+Stil+Stimme | Timeline+Assets |
| `ressourcenbedarf(auftrag)` | Profil, Speicher, Timeout je Phase | `gpu_exklusiv` | `gpu_exklusiv` |
| `vorbereiten(ctx)` | Arbeitsordner, Eingaben | `.neu_*` | Projektkopie |
| `ausfuehren(ctx)` | erzeugt nur Arbeitsfassung, meldet Ereignisse über `ctx.melden()` | Voice Library | Render |
| `validieren(ctx)` | technische Prüfung → strukturiertes Ergebnis | `qualitaet.audio_pruefen` | ffprobe |
| `artefakte(ctx)` | Liste (Quelle→Ziel, Prüfsumme) für die generische Übernahme | Songordner | Exportdatei |
| `metadaten_uebernehmen(ctx)` | fachliche Wahrheit atomar aktualisieren | `serie.json` | Projektdatei |
| `fehler_klassifizieren(exc)` | → Fehlerklasse aus §5.5 | | |
| `erfahrungsmerkmale(ctx)` | Merkmale für das Lernsystem | Modell, Stimme, Strategie | Codec, Preset |

`ctx` liefert Job-ID, Versuch-ID, Fencing-Token, Logger, `melden()`, `abbruch_angefordert()`. Die **Übernahme (§8) wird generisch im Kern** (`kern/uebernahme.py`) gebaut: Manifest, Phasen, Sicherung, Recovery-Matrix gelten dann für jede Abteilung – Musik liefert nur `artefakte()` und `metadaten_uebernehmen()`.

Handler werden nur über eine **feste Registrierungstabelle im Code** aufgelöst (Abteilungs-JSON nennt den Namen, nicht einen Dateipfad) – erfüllt §15.3.

### B3. Generalitätsnachweis als Abnahmekriterium

Neues Kriterium: Der Kern läuft mit **zwei** Abteilungen ohne eine Zeile Kernänderung:
1. `musik` (echt),
2. `probe` – ein Ersatz-Handler (erzeugt Testdatei, kann gezielt hängen/abstürzen/falsch validieren). Dient zugleich als Werkzeug für alle Fehlerinjektions- und Dauertests (§17, §18), statt Musik dafür zu missbrauchen.

Optional als dritter Nachweis: den bestehenden Entwicklungsauftrag (`aporia-coder`, `nexus.auftragsvertrag/1`) lesend über dieselbe Ereignis-/Erfahrungsschicht laufen lassen.

### B4. Schemamigration Auftrag 1.1 (statt „falls nötig“)

- Additive Felder: `auftragstyp`, `abteilung`, `ziel_ref` (object), `versuch_id`, `prioritaet`, `vertrag_version`.
- `projekt_id`: Enum → Prüfung gegen ein Projektregister (`vertraege/projekte.json`), damit neue Systeme ohne Schemaänderung dazukommen.
- `wiederholungsbudget`: Bedeutung festlegen = **zusätzliche** Versuche nach dem ersten; Musik setzt 2.
- `pruefen()` bleibt streng; alte Aufträge ohne neue Felder bleiben gültig (Test mit Bestandsdaten aus `nexus.db`-Kopie).

### B5. Eine Ereignistabelle statt drei Mechanismen

`ereignisse(seq INTEGER PRIMARY KEY AUTOINCREMENT, db_generation, job_id, versuch_id, fencing, art, daten, zeit, uebertragen_an)`

- `seq` = globale Statusrevision (ersetzt §10.3-Konstrukt), monoton, in derselben Transaktion wie die Statusänderung.
- Historie (§10.5), Ergebnismeldungen fürs HUD (§12.7), Banner-Trigger (§13.4) und **Lern-Outbox** (§14.9) lesen dieselbe Tabelle per Cursor (`seit=seq`). Kein zweites Journal, keine JSONL-Alternative nötig.
- Checkpoints wandern aus der wachsenden `daten`-JSON in diese Tabelle (Größenproblem gelöst); `daten.checkpoints` enthält nur noch den letzten Stand.
- `db_generation` (zufällige ID, neu nach Restore) löst §10.4.
- Aufbewahrung: alte Fortschrittsereignisse verdichten, Abschluss-/Fehler-/Erfahrungsereignisse nie.

### B6. Ressourcen: eine Wahrheit

- Wahrheit = `warteschlange.reservierungen` + `PROFILE`. Neue Profile statt neuer Sperren (z. B. `musik_render`, `training`).
- `kern/ressourcen.reservieren(profil, besitzer, fencing)` als Kontextmanager: (1) DB-Reservierung in kurzer Transaktion, (2) danach Dateisperre `musiklauf_sperre` für Altwege, (3) Freigabe in umgekehrter Reihenfolge. Diese Reihenfolge ist die verbindliche Sperrreihenfolge aus §6.3; Song-/Commit-Sperren kommen immer danach.
- Serie, Werkbank, Stimmen-Training laufen in R1 zumindest durch diese API (auch wenn sie noch keine Aufträge sind) – sonst bleibt die Konkurrenz ungeschützt.
- Ollama/Fremd-GPU: gemessener freier VRAM (bereits Parameter von `naechster()`) bleibt der Schutz; Einschränkung dokumentieren.

### B7. Lernkreislauf schließen (Kern des Ziels „selbstlernende Agenten“)

Der Plan sammelt Erfahrung; V3.2 ergänzt die drei fehlenden Glieder und bindet **vorhandene** Module an:

```text
Ereignis (kern/ereignisse)                      neu: einheitlicher Erfahrungsvertrag
  → fehlerbuch.erfassen(schluessel=ereignis_id, muster=…)   vorhanden, Schlüssel korrigieren (A10)
  → leistungsbuch (Strategie-/Modell-Erfolgsquote, Wilson)   vorhanden, um Dimension „strategie“ erweitern
  → Kandidat: lernbuch.vorschlagen / training.regelkandidaten   vorhanden, Schwelle ≥3 Vorfälle
  → Prüfung: training.messlauf (Kandidat vs. Basis) bzw. probe-Abteilung   vorhanden
  → Freigabe: lernbuch.freigeben (Nutzer/Rolle)   vorhanden
  → FEED-FORWARD: Handler/Agent fragt vor Ausführung      NEU
        kern/erfahrung.empfehlung(abteilung, auftragstyp, merkmale)
        → freigegebene Regeln + beste Strategie + bekannte Fallen
        (nutzt lernbuch.korrekturen_fuer, leistungsbuch.fuer_router, training.gedaechtnis.kontexte)
  → WIRKSAMKEIT: nach N Anwendungen automatischer Vorher/Nachher-Vergleich  NEU
        (leistungsbuch.vergleich / vorzeichentest); unwirksam → Rücknahme vorschlagen
```

Regeln dazu:
- Erfahrungsvertrag `vertraege/erfahrung.schema.json` ist **abteilungsneutral** (Merkmale als Schlüssel-Wert-Paare, Abteilung liefert sie über `erfahrungsmerkmale()`).
- Jede angewendete Empfehlung wird im Auftrag vermerkt (`angewendete_regeln`) – sonst ist Wirksamkeit nicht messbar.
- Autonomiestufen aus `lernbuch.STUFEN` (L0–L5) nutzen: R1 erlaubt automatisch nur L0–L1 (Strategiewahl innerhalb freigegebener Rezepte, z. B. „bei VOICE_MODEL_NOT_AVAILABLE zuerst Ersatzstimme“); alles darüber braucht Freigabe. Erfüllt §14.10.
- Bewertungen (B8) an `(song_id, fassung_hash)` binden – bestehendes `training/bewertung.py` prüft das bereits teilweise (`_fassung`); nur verifizieren.

### B8. Weitere Korrekturen am Plan

- **Umfang staffeln** (20 Bausteine sind ein Risiko für den Sofortnutzen):
  - **Stufe 1 – Sofortnutzen:** R1.0, Konsolenfenster, Kern-Verträge+Schema 1.1, Ereignistabelle, Warteschlange/Batch, Worker (Lease ohne Fencing-Übernahme: bei Lease-Ablauf blockieren statt übernehmen), generische Übernahme, Musikadapter, HUD/Ring/Banner, Open-WebUI-Aktionen. → Nutzerprobleme aus §0.1 gelöst.
  - **Stufe 2 – Robustheit:** Fencing-Übernahme, vollständige Crash-Matrix, Job Objects, Dauertest.
  - **Stufe 3 – Lernen & Generalität:** Feed-forward, Wirksamkeit, Probe-Abteilung als 2. Abteilung, Konzern-Dokumentation.
  Jede Stufe hat eigene Abnahme; „Getestet“ ≠ „Abgenommen“ bleibt.
- Fehlercodes: `RP` nur für Musikadapter; Kern bekommt eigenen Präfix (`K…`), damit andere Abteilungen sie teilen. Bestehende `J…/G…` bleiben.
- §9.1: `wiederaufnahme()` um `handler.validieren` erweitern (A5).
- §3: Wächtertest **vor** der Umstellung schreiben (zeigt die 111 offenen Stellen), Ausnahmen per Kommentar-Marker.
- §17.2 „Zwei Steuerungsinstanzen“: Einzelinstanz über Port 8790 + Lease erzwingen, nicht nur testen.
- §20: Produktionsabnahme mit Thalassoiden bleibt, aber Fehlerinjektion ausschließlich mit `probe`-Abteilung und `NEXUS_DB`-Testkopie (Umgebungsvariable existiert bereits).
- §13.6: Zusätzlich prüfen, dass ein Agent die **Empfehlung** (`empfehlung()`) im Chat abrufen kann – Nachweis, dass Lernen beim Agenten ankommt.
- Neue Abnahmekriterien: (a) Importregel-Test grün, (b) Probe-Abteilung läuft ohne Kernänderung, (c) mindestens eine freigegebene Lernregel wurde per Feed-forward angewendet und ihre Wirkung gemessen (oder ehrlich als „noch zu wenige Fälle“ ausgewiesen).

---

## Teil C – Nutzer-Nachtrag: fünf Hochrisiken mit verbindlicher Lösung (vor Implementierung)

| # | Schwachstelle | Lösung (wird so gebaut) | Nachweis-Test |
|---|---|---|---|
| H1 | Schema 1.1 | Vorher alle Leser/Schreiber inventarisieren (`grep` auf `auftraege.anlegen/lesen/liste/status_setzen/pruefen`, `auftrag.schema.json`, Tool/Pipe/HUD/`auftragsuebersicht`). Neue Felder nur **optional**; fehlendes `vertrag_version` = 1.0. `projekt_id` prüft gegen `vertraege/projekte.json`, die die alten vier Werte enthält. | `schema11_kompat_test.py`: (a) jede Zeile einer **Kopie** der echten `nexus.db` besteht `pruefen()`, (b) alter Auftrag ohne neue Felder anlegbar, (c) neuer Auftrag mit 1.1-Feldern anlegbar, (d) unbekanntes Feld weiter J01; dazu alle Bestandstests (`ap01*`, `ma3_auftraege`, `warteschlange`, `ue1_auftragsuebersicht`, `ap0306`) grün |
| H2 | Doppeltes Statusfeld | **`auftraege.status` ist führend.** `warteschlange.status` wird zum Spiegel, den nur `kern/zustand.setzen(aid, neu, fencing=…)` in **einer** `BEGIN IMMEDIATE`-Transaktion zusammen mit `auftraege` und dem Ereignis schreibt (gleiche `nexus.db` – in R1.0 bestätigen). Alle `UPDATE warteschlange SET status` in `warteschlange.py` (`starten`, `fertig`, `wiederaufnahme`, `_entwicklungsuebergabe`) laufen über diese Funktion. Einmalige Abgleich-Migration meldet und repariert Abweichungen (Bericht, keine stille Korrektur). | `zustand_einwege_test.py`: AST-Wächter – kein direkter Status-Schreibzugriff außerhalb `kern/zustand`; Abweichungs-Injektion wird erkannt; Absturz zwischen den zwei Updates unmöglich (eine Transaktion) |
| H3 | Doppelte Reservierungen | Genau ein Weg: `kern/ressourcen.reservieren(besitzer, profil, fencing)` als Kontextmanager. `reservierungen.id` = Besitzer-ID (PRIMARY KEY) → **idempotent**: gleicher Besitzer+gleiches Fencing gibt vorhandene zurück, gleicher Besitzer mit älterem Fencing wird abgelehnt. Kapazitätsprüfung + INSERT in einer `BEGIN IMMEDIATE`. Altwege (Serie, Werkbank, Stimmen-Training) erhalten Besitzer `lauf:<art>:<uuid>` und gehen ebenfalls hindurch; `musiklauf_sperre` wird nur noch **innerhalb** dieses Kontextmanagers gesetzt. `warteschlange.starten/_freigeben` werden darauf umgestellt. | `ressourcen_einweg_test.py`: Doppelaufruf gleicher Besitzer → 1 Zeile; 2 Besitzer bei exklusiv → zweiter blockiert; 20 parallele Prozesse → nie Überbuchung; altes Fencing kann nicht freigeben; Absturz → Recovery räumt verwaiste Reservierung nur ohne lebenden Besitzer |
| H4 | Recovery-Validierung | `kern/recovery.pruefen(manifest)` vor jeder Vorwärtsübernahme, in dieser Reihenfolge: Manifest-Schema+eigene Prüfsumme → Eigentümer (`job_id`, `versuch_id`, Fencing = aktuell gültig) → Zielrevision gegen aktuelle `serie.json` **unter Song-Sperre** → Artefakt-Prüfsummen (alt/Sicherung/neu) → Metadaten-Konsistenz → zuletzt `handler.validieren` (Audio). Ergebnis nur `fortsetzen` / `zurueckrollen` / `blockieren` gemäß Matrix §8.6. `warteschlange.wiederaufnahme()` setzt nicht mehr direkt `fertig(True)`, sondern ruft diese Prüfung. | `recovery_validierung_test.py` (Probe-Abteilung, Test-DB): je ein Fall pro Prüfstufe fällt durch → nie `erledigt`; Doppel-Recovery idempotent |
| H5 | Auth/Rollen vor Open WebUI | Eigener Baustein **vor** R1.11. Vorher prüfen, was `songserie_steuerung.py` heute hat (Origin/Host). Lösung: lokales Geheimnis `KI_Daten/NEXUS/.steuerung_token` (nur Benutzer-ACL, nie geloggt); Agent/Tool sendet `Authorization: Bearer` (Token in Tool-Valves); Browser-HUD erhält pro Sitzung ein CSRF-Token im same-origin ausgelieferten HTML, Pflicht bei POST; Origin/Host-Prüfung bleibt zusätzlich. Danach **einheitlich** `rollen.py`/`rollen_register.json`-Prüfung pro Aktion (Lesen / Einreihen / Abbrechen / Pause / Prio). Rolle `musik-studio` mit Minimalrechten wird angelegt – du hast mit diesem Auftrag die Umsetzung freigegeben; die genaue Rechteliste steht im Bericht. | `steuerung_auth_test.py`: ohne Token 401, falscher Token 401, fremder Origin 403, fehlende Rolle 403, gültig 200; Token erscheint in keinem Log; `ap0301b` danach grün |

---

## Teil D – Umsetzung (vom Nutzer beauftragt)

**Umfang dieses Durchgangs = Stufe 1 aus B8 plus H1–H5.** Stufe 2/3 (vollständige Fencing-Übernahme, Job Objects, 2-h-Dauertest, Feed-forward/Wirksamkeit) wird nur so weit gebaut, wie Zeit bleibt, und sonst im Bericht ehrlich als offen geführt.

Reihenfolge (jeweils nach Skill `baustein-zyklus`: sichern `.vorR1V32.bak`, bauen, Tests inkl. Negativtests, nächster Baustein erst bei Grün):
1. **R1.0** Bestandsaufnahme: Reparaturweg aus `*.vorReparatur.bak` kartieren, Leser/Schreiber-Inventar (H1), Status-Schreibstellen (H2), Auth-Ist (H5), Ausgangsmessung, SQLite-Backup-API-Sicherung von `nexus.db` + `serie.json` mit SHA-256-Manifest `Agenten/R1_Sicherung_<Zeit>.json`.
2. **R1.1** Wächtertest Konsolenfenster → offene Aufrufe auf `CREATE_NO_WINDOW` umstellen.
3. **R1.2** Verträge: `auftrag` 1.1 (H1), `projekte.json`, `abteilung`, `handler`, `ereignis`, `erfahrung`; `abteilungen/musik.json`, `abteilungen/probe.json`.
4. **R1.3** `kern/zustand` + Ereignistabelle (H2, B5), Warteschlange/Batch/Abbrechen/Pause/Prio.
5. **R1.4** `kern/ressourcen` (H3), Altwege anbinden.
6. **R1.5** `kern/arbeiter` (ein Thread, wecken, Heartbeat, Lease + Fencing-Zähler; bei Ablauf blockieren).
7. **R1.6/7** `kern/uebernahme` + `kern/recovery` (H4), Probe-Handler.
8. **R1.8/9** Musikadapter `Agenten/musik_reparatur.py` (Song-ID, Zielrevision, Handler) + `stapel_stand`, API additiv.
9. **R1.14a** Auth/Rollen (H5) – **vor** Open WebUI.
10. **R1.10/11** HUD/Ring/Verzeichnis/Banner, `nexus_steuerung_tool.songserie` erweitern, über vorhandenen Installationsweg einspielen.
11. **R1.12 (Basis)** Fehlerbuch-Schlüssel = Ereignis-ID, Outbox-Cursor → fehlerbuch/lernbuch; Feed-forward `kern/erfahrung.empfehlung()` sofern Zeit.
12. **R1.17** Vollregression (`regression.ps1` + Liste §19), bekannte Fremdfehler getrennt.
13. **R1.18** Reale Abnahme nur soweit ohne Risiko möglich (Thalassoiden einreihen, Fortschritt, Ring); gewaltsame Absturztests nur mit Probe-Abteilung/Test-DB.

Tests laufen mit `KI_Daten\OpenWebUI\app\.venv\Scripts\python.exe`, Fehlerinjektion mit `NEXUS_DB`=Testkopie.

## Teil E – Abschluss und GitHub

1. Plandokument V3.2 schreiben: `E:\AI Programms\VSCODE PLANUNG\OPENWEBUI TRAINING\Master_Plan_BAUen\NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md` (Teile A–D eingearbeitet, Struktur §0–§24 von V3.1).
2. Abschlussbericht `KI_Daten\Agenten\Baustein_R1_V32_Reparatur_Abschlussbericht.md` mit Inhalten aus §21.1, Kopfkennzeichnung **„Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)“**, Soll-Ist-Matrix inkl. H1–H5, offene Punkte ehrlich gekennzeichnet; anschließend in VS Code öffnen.
3. GitHub (Repo `OPENWEBUI TRAINING`, origin `PfilioOkeanos/Nexus_01`): Ordner `Master_Plan_BAUen/SONGEDITOR/R1_V32_Reparatur_2026-12-17/` mit README (= Bericht), Patch aus den `.vorR1V32.bak`-Sicherungen, Plan V3.2; Masterplan-Stand am Ende von `MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md` ergänzen. **Nur eigene Dateien stagen** (im Repo liegen fremde offene Änderungen), keine Geheimnisse/Token/DB. Commit mit Co-Authored-By-Zeile, Push auf den bisher genutzten Zweig `main` wie bei B1–B9.
4. Gedächtnisnotiz `reference-ki-zentrale-lokal.md` um R1-Stand ergänzen.

## Verifikation

- Alle neuen Tests (H1–H5, Wächter, Ressourcen, Recovery, Auth, Probe-Abteilung) + Vollregression mit tatsächlicher Ausgabe im Bericht; nicht ausgeführte Tests als „nicht ausgeführt“.
- Generalität: Probe-Abteilung durchläuft Einreihen→Worker→Übernahme→Recovery ohne Kernänderung; Importregel-Test grün.
- Real: Steuerung neu laden, `/api/version`, „Alle Fehler reparieren“ reiht ein, Ring/Banner zeigen echten Stand, kein Konsolenfenster.
- Rückrollweg: Wiederherstellung aus `.vorR1V32.bak` + DB-Sicherung einmal auf Testkopie geprüft.


---

ENDE DES ENDGÜLTIGEN MASTERPLANS V3.3
