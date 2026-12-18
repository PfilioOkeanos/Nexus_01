# NEXUS – ENDGÜLTIGER MASTERPLAN V3.3

**Stand:** 18.12.2026 · **Status:** Verbindliche Gesamtfassung (Planungsdokument, keine Abnahme)
**Diese Datei ist der eine gültige Masterplan.** Sie enthält alle geltenden Pläne, Regeln und Ideen vollständig und unverändert (Teile 0–VIII, Anhang) und davor diesen Leitteil mit Ordnung, Rangfolge, Gesamtstand und Widersprüchen. Neue Stände werden **hier** unten im Abschnitt „Fortschreibung“ angehängt.

> Plan R1.1 V2.1/V2.2 verweist auf einen „Kommunikations-/Lern-Masterplan V3.3“. Bis heute gab es ihn nicht als Datei. Diese Datei ist dieser V3.3.

## L1. Ordnung im Repository (seit 18.12.2026)

| Ordner | Inhalt |
|---|---|
| `Master_Plan_BAUen/00_ENDGUELTIGER_MASTERPLAN/` | diese Datei + LIESMICH (einzig gültig) |
| `Master_Plan_BAUen/00_Ziele/` | Ziele des Nutzers |
| `Master_Plan_BAUen/01_Teilplaene/` | Bereichspläne (Quellen der Teile II–VI): `Konzern_Foundation_V0_4`, `R1_1_Reparatur_Planner`, `LMMS_Steuerung`, `Spracherkennung`, `DaVinci_Resolve` (Schnittstellenregister V1.2 + Lua-Testskript, gehören zu Teil II) |
| `Master_Plan_BAUen/02_Regeln_und_Vorlagen/` | Dokumentstruktur, Open-Source-First |
| `Master_Plan_BAUen/03_Ideen_und_Entwuerfe/` | Ideen ohne Planstatus |
| `Master_Plan_BAUen/AP01…AP06`, `AP26_AP27`, `APORIA_UNIVERSUM`, `PRUEFER_KONTEXT`, `SKILL_*`, `SONGEDITOR` | Baupläne, Fix- und Abschlussberichte je Baustein (IST-Stand). **Pfade nicht ändern**: NEXUS-Programme lesen dort. |
| `Master_Plan_BAUen/ZUsammenfassung_masterPlan_deltas/` | Historie: V3.2 mit Sicherungen, S0-Deltas, Systemabdruck, V0a-Patches |
| `MusikPipeline_bauplan/` | Komponisten-Wissensbank (Rezepte, Klangbausteine, `_gelernt`). **Nicht verschieben**: Musik-Pipeline liest und schreibt dort. |

Umgezogen am 18.12.2026 (Inhalt unverändert):

| Alter Pfad | Neuer Pfad |
|---|---|
| `ReperaturPläne/…V2_1_OpenWebUI_0_14_1.md` | `Master_Plan_BAUen/01_Teilplaene/R1_1_Reparatur_Planner/NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_1_OpenWebUI_0_14_1.md` |
| `G01_verbindliche-kistruktur-dynamische-gedächnis_deltaverwaltung/masterPlan_g01/masterPlan_g01.md` | `Master_Plan_BAUen/01_Teilplaene/R1_1_Reparatur_Planner/NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_2_OpenWebUI_0_14_1.md` (Inhalt ist R1.1 V2.2) |
| `Davinci_resolve_pipeline_bauen/PLanung/implementierung_fix_abschlussbericht/Master_plan/NEXUS_Implementierungsplan_V0_4_…md` | `Master_Plan_BAUen/01_Teilplaene/Konzern_Foundation_V0_4/NEXUS_Implementierungsplan_V0_4_Konzern_Agentensystem.md` |
| `Davinci_resolve_pipeline_bauen/…/NEXUS_DaVinci_Schnittstellenregister_V1_2.json`, `…/NEXUS_Vertical_Slice_Test_lesbar.lua` | `Master_Plan_BAUen/01_Teilplaene/DaVinci_Resolve/` |
| `LMMS_Steuerung/LMMS_Steuerung_Bauplan.md` | `Master_Plan_BAUen/01_Teilplaene/LMMS_Steuerung/LMMS_Steuerung_Bauplan.md` |
| `Spracherkennung/*` | `Master_Plan_BAUen/01_Teilplaene/Spracherkennung/` |
| `Neue OrdnerStruktur für den nexus/Ordnerstruktur_selbstlernendessysteme.md` | `Master_Plan_BAUen/02_Regeln_und_Vorlagen/NEXUS_Dokumentstruktur_19_Pflichtdokumente.md` |
| `Skillz/OpenSourcefirstskill.md` | `Master_Plan_BAUen/02_Regeln_und_Vorlagen/Skill_Open_Source_First.md` |
| `Exe_entwürfe.md/Erster_entwurf.md` | `Master_Plan_BAUen/03_Ideen_und_Entwuerfe/EXE_Desktop_Anwendung_Erster_Entwurf.md` |
| `Master_Plan_BAUen/Ziele/Ziele.md` | `Master_Plan_BAUen/00_Ziele/Ziele.md` |

## L2. Was diese Datei enthält

| Teil | Inhalt | Quelle | SHA-256 der Quelle |
|---|---|---|---|
| 0 | ZIELE DES NUTZERS | `Master_Plan_BAUen/00_Ziele/Ziele.md` | `8debbc0dc0b5947a…` |
| I | HAUPTMASTERPLAN V3.2 (Kommunikation, Zusammenarbeit, Lernen) | `Master_Plan_BAUen/ZUsammenfassung_masterPlan_deltas/MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md` | `18b164dfd0a63cfa…` |
| II | IMPLEMENTIERUNGSPLAN V0.4: KONZERN-FOUNDATION, LERNENDE AGENTEN, MUSIK/VIDEO (DaVinci Resolve), G00–G02 | `Master_Plan_BAUen/01_Teilplaene/Konzern_Foundation_V0_4/NEXUS_Implementierungsplan_V0_4_Konzern_Agentensystem.md` | `a74e34d18119f922…` |
| III | R1.1 V2.2: REPARATUR- UND PLANNER-PLAN (Open WebUI 0.14.1) | `Master_Plan_BAUen/01_Teilplaene/R1_1_Reparatur_Planner/NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_2_OpenWebUI_0_14_1.md` | `1b4a9d0b0ef9f2b8…` |
| IV | R1 V3.2: GENERISCHER PRODUKTIONSKERN + MUSIKREPARATUR | `Master_Plan_BAUen/SONGEDITOR/R1_V32_Reparatur_2026-12-17/NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md` | `2a7a6f3c58e01e62…` |
| V | MASTERPLAN LMMS-STEUERUNG 2.0 | `Master_Plan_BAUen/01_Teilplaene/LMMS_Steuerung/LMMS_Steuerung_Bauplan.md` | `9a3ede92d9f96394…` |
| VI | MASTERPLAN SPRACHERKENNUNG UND GEDANKENREKORDER 1.0 | `Master_Plan_BAUen/01_Teilplaene/Spracherkennung/Deustchespracherkennungplan.md` | `f74a06471c0d66fc…` |
| VI-A | IMPLEMENTIERUNGSAUFTRAG NEXUS SPEECH CORE | `Master_Plan_BAUen/01_Teilplaene/Spracherkennung/Implementierungsauftrag.md` | `398dbd38c06f884c…` |
| VII | REGEL: NEXUS-DOKUMENTSTRUKTUR (19 PFLICHTDOKUMENTE) | `Master_Plan_BAUen/02_Regeln_und_Vorlagen/NEXUS_Dokumentstruktur_19_Pflichtdokumente.md` | `6e179b4bc8027051…` |
| VIII | REGEL: SKILL OPEN-SOURCE-FIRST UND ARCHITEKTURKONTROLLE | `Master_Plan_BAUen/02_Regeln_und_Vorlagen/Skill_Open_Source_First.md` | `5b90f339545b01b9…` |
| ANHANG | IDEE: EIGENE NEXUS-DESKTOP-ANWENDUNG (EXE), ERSTER ENTWURF | `Master_Plan_BAUen/03_Ideen_und_Entwuerfe/EXE_Desktop_Anwendung_Erster_Entwurf.md` | `c5332fbb2fc2301c…` |

**Nicht aufgenommen, weil vollständig ersetzt:** R1.1 V2.1 (`Master_Plan_BAUen/01_Teilplaene/R1_1_Reparatur_Planner/NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_1_OpenWebUI_0_14_1.md`). V2.2 nennt V2.1 als Vorlage mit SHA-256 `920ddd11…41dd9`; die Prüfsumme stimmt (geprüft 18.12.2026). V2.2 behält B00–B10, U1–U7, T01–T64 und ergänzt T65–T80.
**Nur verwiesen:** DaVinci-Schnittstellenregister (JSON) und Lua-Testskript (`Master_Plan_BAUen/01_Teilplaene/DaVinci_Resolve/`), alle Bau-, Fix- und Abschlussberichte.

## L3. Rangfolge bei Widerspruch

1. Abnahmen durch den Nutzer und bereits abgenommene Funktionen.
2. Teil VII/VIII (Regeln) und die Grundsätze aus Teil I.
3. Teil I (Hauptmasterplan): AP-Struktur, Redline, Freigaberegeln.
4. Teil II (V0.4): übergreifende Umsetzungsreihenfolge Konzern-Foundation (G00–G02), Video/DaVinci (P00–P07), Musik.
5. Teil III (R1.1 V2.2): verbindlich für Reparatur, Status, Planner, Open WebUI 0.14.1.
6. Teil IV (R1 V3.2, umgesetzt), Teil V (LMMS), Teil VI (Sprache): Fachpläne für ihren Bereich, soweit 1–5 nichts anderes festlegen.
7. Anhang: Idee, keine Vorgabe.
8. Abschlussberichte beschreiben den IST-Stand; sie ändern keinen Plan.

## L4. Gesamtstand am 18.12.2026 (Nachweisstufen getrennt)

| Bereich | Stand | Beleg |
|---|---|---|
| Teil I: AP01–AP06, AP26/27, Songserie B1–B9, SV, MA1–MA4 u. a. | siehe Stände am Ende von Teil I und die Abschlussberichte | `Master_Plan_BAUen/…` |
| Teil II: V0.4 (G00–G02, P00–P07) | Planungsstand; Umsetzungsstand hier nicht geprüft | – |
| Teil IV: R1 V3.2 | **Getestet – nicht abgenommen** | `Master_Plan_BAUen/SONGEDITOR/R1_V32_Reparatur_2026-12-17/README.md`, Commit d82ed6b |
| Teil III: R1.1 B00 Baseline | Teilweise: Sicherung + Rückrollmanifest; Kompatibilitätsmatrix 0.14.1 (B00-U) fehlt | `Master_Plan_BAUen/SONGEDITOR/R1_1_Sichtbarkeit_2026-12-18/` |
| R1.1 B01 Routing | Implementiert, getestet; im Browser-Chat nicht geprüft | dito, Commit 0609a2f |
| R1.1 B02–B04 Planner | **Geplant – offen** (R1.1-B) | – |
| R1.1 B05 Ressourcenwarteschlange | Implementiert, getestet | dito |
| R1.1 B06 globale Reparatur-Aktion | Implementiert, getestet | dito |
| R1.1 B07 Status/ETA | Implementiert, getestet; Live-Status in Open WebUI ohne Neuladen: BLOCKED | dito |
| R1.1 B08 Ring/Deployment | Implementiert, getestet per Code-/Server-Prüfung; Klicktest: NOT_RUN | dito |
| R1.1 B09 Abnahmefälle | Teilweise: eigene Tests liefen; Zuordnung zu T01–T80 fehlt; T46–T80 NOT_RUN | dito |
| R1.1 B10 Lernen | Geplant – offen | – |
| Teil V LMMS, Teil VI Sprache | Planungsentwürfe (07./08.12.2026); Umsetzungsstand hier nicht geprüft | – |
| Open WebUI 0.14.1 | Installiert (Python312), **nicht aktiv**; Server läuft 0.13.5 | Abschlussbericht R1.1-A |

R1.1 gilt nach Teil III §13 als „R1.1-A getestet; B offen“. Abnahme vergibt nur der Nutzer.

## L5. Gefundene Widersprüche und Lücken (dokumentiert, nicht still behoben)

- Teil II nennt als Grundlage `NEXUS_Masterplan_Videoproduktion_und_Organisation_V2_0.md`. Diese Datei wurde weder im Repository noch in `KI_Daten\NEXUS` oder `KI_Daten\Wissen` gefunden → **Lücke**; bitte nachreichen, dann als eigener Teil aufnehmen.
- G01/G02 sind in Teil II definiert (G01 Abteilungs-/Agentenregister und Auftragsverträge, G02 Ausbildung/Wissens-/Feedbackkreislauf). Der frühere Ordnername „G01_verbindliche-kistruktur…“ enthielt aber nur R1.1 V2.2.
- R1.1 V2.1/V2.2 nennen „Masterplan V3.3“ als Basis, der nicht existierte → jetzt diese Datei.
- Teil I trägt im Kopf „Stand 09.12.2026“, enthält am Ende Stände bis 18.12.2026. Sein R1.1-Abschnitt nennt noch den alten Pfad `ReperaturPläne/…` (siehe Umzugstabelle L1).
- `KI_Daten\NEXUS\auftraege.py` erkennt Berichtscommits nur unter `Master_Plan_BAUen/NEXUS_S0_DELTA_…`, `NEXUS_SYSTEMABDRUCK_…`, `NEXUS_V0A_…patch` direkt. Diese Dateien liegen seit der Umsortierung durch den Nutzer in `ZUsammenfassung_masterPlan_deltas/`. Neue Berichtscommits dort werden deshalb vermutlich als Projektänderung gezählt. Nicht geändert, offen.

## L6. Nächste Schritte

1. Nutzer: R1.1-A abnehmen (Fenster: Knopf, Ring, ★-Markierung; Open WebUI neu laden, Reparaturfrage stellen).
2. Teil III B00-U: Kompatibilitätsmatrix 0.14.1, dann Entscheidung über Aktivierung.
3. R1.1-B: B02–B04 (Planner), danach B09/B10 mit T01–T80.
4. Masterplan Videoproduktion V2.0 nachreichen; Umsetzungsstand von Teil II, V und VI erheben.

## Fortschreibung

(Neue Stände hier anhängen: Datum, Baustein, Nachweisstufe, Bericht.)

---


---

# TEIL 0 – ZIELE DES NUTZERS

*Quelle: `Master_Plan_BAUen/00_Ziele/Ziele.md` · SHA-256 `8debbc0dc0b5947a80fc160756ce36d57c4e9d07450594910331fe44eb368a37` · unverändert übernommen*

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

# TEIL II – IMPLEMENTIERUNGSPLAN V0.4: KONZERN-FOUNDATION, LERNENDE AGENTEN, MUSIK/VIDEO (DaVinci Resolve), G00–G02

*Quelle: `Master_Plan_BAUen/01_Teilplaene/Konzern_Foundation_V0_4/NEXUS_Implementierungsplan_V0_4_Konzern_Agentensystem.md` · SHA-256 `a74e34d18119f92229887050e34e301e47a6230e4aa73a2e4bdc231897997726` · unverändert übernommen*

---

---
titel: "NEXUS – Konsolidierter Implementierungsplan V0.4: Digitale Konzern-Foundation, lernende Agenten und Musik-/Videoproduktion"
version: "0.4"
stand: "2026-12-17"
status: "Umsetzungsvorschlag mit Abnahme-Gates; keine Installation oder produktive Freigabe behauptet"
masterplan: "NEXUS_Masterplan_Videoproduktion_und_Organisation_V2_0.md"
ersetzt_implementierungsentwuerfe: ["V0.1", "V0.2", "V0.3", "Korrekturdelta V0.3.1"]
ziel: "Autonome, kontrolliert selbstlernende Produktionsorganisation in bestehendem NEXUS/OpenWebUI"
---

# NEXUS – Implementierungsplan V0.4

**Konzern-Foundation · Agentenproduktion · kontrolliertes Selbstlernen · DaVinci Resolve Free · OpenWebUI**

## 0. Entscheidung und Lesereihenfolge

Dies ist die abschließende übergreifende Planungsrunde vor der Umsetzung. Der Masterplan V2.0 bleibt die fachliche und technische Grundlage; diese Datei konsolidiert den Implementierungsplan V0.3, dessen Korrekturen und die bisher zu wenig konkretisierte Agentenorganisation. Sie ist kein Ersatz für die Nachweise und Detailanforderungen im Masterplan. Bei Konflikten mit älteren Implementierungsentwürfen gelten die korrigierten Verträge in dieser Fassung; bei nicht behandelten Fachanforderungen gilt weiterhin der Masterplan V2.0. Konflikte mit vorhandener produktiver NEXUS-Software sind als Delta zu dokumentieren, nicht durch blindes Überschreiben zu lösen.

**Entscheidung:** Wir beginnen nicht erst nach Abschluss der Videopipeline mit der Unternehmensorganisation. Wir legen jetzt eine schlanke, gemeinsame Organisations-Foundation an und entwickeln Video als zweite integrierte Produktionsstätte neben Musik. Beide nutzen dieselbe Disposition, dieselben Wissens-, Lern-, Qualitäts-, Auftrags- und Ressourcenmechanismen. Weitere Abteilungen werden vorbereitet, aber nicht gleichzeitig vollständig implementiert.

**Zwei Arbeitsstränge:**

- A – Kritischer technischer Pfad: P00 → P01 (autonome kostenlose Resolve-Anbindung) → P02–P05 → P07. P06 läuft nach passenden Voraussetzungen als eigenständige Erweiterung.
- B – Organisations-Foundation: G00 Inventar und Rollenmodell → G01 Abteilungs-/Agentenregister und Auftragsverträge → G02 Ausbildung, Wissens- und Feedbackkreislauf im Testbetrieb. Nur nicht destruktive, von Resolve unabhängige Schritte dürfen parallel zu P01 stattfinden. Produktive Integrationen und DB-Migrationen erhalten ihre eigenen Gates. Keine zweite Implementierung eines bestehenden NEXUS-Kerns.

**Erste Lieferung:** Eine normale Anweisung in OpenWebUI erzeugt einen persistenten Musikvideo-Auftrag; der Produktionsleiter und seine Fachrollen planen und führen ihn über zugelassene Tools aus; das System liefert ein geprüftes, registriertes Video zur Bewertung. Eine zweite Lieferung beweist, dass aus einer Bewertung oder einem Fehler eine kontrolliert geprüfte Verbesserung entsteht, die bei einem Folgeauftrag nachweislich berücksichtigt wird. Das ist der erste vollständige Organisations-Vertical-Slice.

Lesereihenfolge: §§1–3 Ziele, Organisation und Rollen; §§4–6 Aufträge, Laufzeit und Lernen; §§7–10 Bridge, Module, Produktion, OpenWebUI; §§11–13 Betrieb, Daten und Qualität; §§14–17 Tests, Roadmap, Masterplan-Abgleich und Übergabe.

### 0.1 Nachweisstatus und Quellenhierarchie

| Kennzeichen | Bedeutung |
|---|---|
| LOCAL_PASS | Praktisch in der relevanten lokalen Umgebung nachgewiesen; Beleg, Versions- und Kontextangabe erforderlich |
| USER_REPORTED | Nutzer meldet Erfolg; technische Datei-/Log-Prüfung ggf. noch offen |
| DOCUMENTED | In Dokumentation beschrieben; noch kein lokaler Laufzeitnachweis |
| EXTERNAL_REPORT | Dritter meldet Test oder Fehler; auf eigener Umgebung zu überprüfen |
| PROPOSED | Architektur, Schwelle oder Standard vorgeschlagen; noch nicht entschieden bzw. implementiert |
| OPEN | Nachweis fehlt |
| BLOCKED_LOCAL | Lokal reproduzierbar nicht verfügbar; Fehler und Alternativen dokumentiert |
| NOT_APPLICABLE | Bewusst außerhalb des aktuellen Gates; Begründung erforderlich |

Alte B/E/O/X-Statuswerte bleiben als historische Felder erhalten und werden einzeln migriert, nicht pauschal in LOCAL_PASS umgewandelt. „Datei vorhanden“, „Code gelesen“, „Funktion dokumentiert“, „Auftrag angenommen“ und „produktiv abgenommen“ sind unterschiedliche Tatsachen. Der 21-s-Demo-Lauf war ein manuell gestarteter Lua-Test mit separater Render-Fortsetzung; die externe Agentenproduktion bleibt OPEN.

## 1. Ziele, Systemgrenzen und Eigentümerregeln

### 1.1 Geschäftlicher und technischer Auftrag

NEXUS ist die interne digitale Unternehmenszentrale für APORIA und spätere Produktionsbereiche. „Konzern“ bezeichnet hier die logische Organisation von Verantwortlichkeiten und Abteilungen, nicht die Gründung rechtlich eigenständiger Gesellschaften. Die wirtschaftliche Verwertung von Musik, Videos, 3D-Assets und später weiteren Produkten soll durch wiederholbare, hochwertige Produktion unterstützt werden. Es werden weder Einnahmen garantiert noch automatische Veröffentlichungen oder Ausgaben ohne Freigabe autorisiert.

Das Ziel ist keine Sammlung einzelner Chatbots und kein System, das bei jedem Arbeitsschritt einen Benutzerentscheid fordert. NEXUS soll aus strategischen Aufträgen ausführbare Teilaufträge ableiten, Spezialisten koordinieren, Software bedienen, Artefakte erzeugen, die Ergebnisse unabhängig prüfen, Fehler gezielt beheben und aus belegten Erfahrungen lernen. Aufgaben überleben einen Chat-, Agenten- oder Programmneustart.

### 1.2 Unverhandelbare Leitplanken (Masterplan §§1–2)

- Open-Source-/Free-first; Resolve Free 21.2.0.6 auf Windows ist die Ausgangsumgebung. Keine Studio-Pflicht oder Umgehung von Lizenz-/Sicherheitsgrenzen.
- Single Source of Truth (SSOT): vorhandene `nexus.db`, Scheduler, Wissensregister, Rollen und Bewertungsfunktionen zuerst inventarisieren, dann erweitern. Keine Schatten-Datenbank oder zweite konkurrierende Queue.
- Redline: verstehen → planen → isoliert testen → Plan korrigieren → Kompatibilität, Nebenwirkungen, Regression und Rollback prüfen → ausführen. Kleinere delegierte Routineentscheidungen nicht erneut beim Eigentümer anfragen.
- Originale, Master-Timelines, freigegebene Skills/Controller/Profile und aktive Produktionsdaten schützen. Kopien/Referenzen und Staging verwenden, niemals ungeprüft überschreiben.
- Keine ungeprüfte Selbstmodifikation, kein beliebiger Lua-/Python-Ausführungsendpunkt für Produktionsagenten. Modellvorschläge sind Daten, nicht Befehle mit eigenständigen Rechten.
- Unabhängige Prüfung und messbare Nachweise. Gute kreative Ergebnisse sind wichtiger als hohe Stückzahlen. Technischer Erfolg ist keine kreative oder rechtliche Freigabe.
- Acht parallele logische NEXUS-Aufträge als Kapazitätsziel, nicht acht gleichzeitig mutierende DaVinci-Instanzen oder acht geladene große Modelle. Hardwaregrenzen und Zuständigkeiten bestimmen tatsächliche Parallelität.
- Jeder Auftrag hat dauerhafte IDs, Fortschritt, Versionsbezüge, Fehlerklasse, Belege und Rückroll-/Wiederaufnahmeverfahren. Keine stillen Erfolgsannahmen.

### 1.3 Entscheidungsrechte

| Entscheidung | Zuständig | Standardverhalten |
|---|---|---|
| Strategische Ziele, Budget, neue Schreibroots, riskante Rechteänderungen, Veröffentlichung | Eigentümer | einmal gebündelt entscheiden; keine stillschweigende Erweiterung |
| Priorität innerhalb eines freigegebenen Ziels, Planung, Auswahl passender Profile | NEXUS-Leitung / Produktionsleitung | selbstständig im Rahmen von Policy und Ressourcen |
| Szenen, Bildauswahl, Schnitt, Controllerparameter innerhalb freigegebener Grenzen | Fachrollen | selbstständig, Entscheidungen begründen und dokumentieren |
| Technische/kreative Bewertung | unabhängige Prüfer | prüft Auftrag und Artefakt, darf eigene Ausführung nicht freigeben |
| Kandidaten für Skills/Module/Prozesse | Lehrer / F&E | Sandbox, keine direkte Produktionsänderung |
| Aktivierung geprüfter, risikoarmer Kandidaten | getrennte Freigabe-Policy/Prüferrolle | nur nach allen Gates; anfangs manuelle Freigabe der Regelklasse |
| Kritische Runtime-/Sicherheits-/Berechtigungsänderungen und destruktive Aktionen | Eigentümer/autorisiertes Wartungsverfahren | gesperrt ohne explizite Freigabe |

Bei fehlenden Routineinformationen: definierte Defaults, Registry-Suche, vorhandene Profile oder kontrollierter Fallback. Bei fehlender Sicherheitsvoraussetzung: `BLOCKED` bzw. `NEEDS_OWNER_DECISION` mit konkreter Frage; andere Aufgaben laufen weiter. Kein endloses Hin-und-her der Agenten. Keine Rückfrage als Ersatz für Recherche im vorhandenen Projekt.

## 2. Startschuss für die Konzern-Foundation

### 2.1 Zielorganigramm und Aktivierung

```text
Eigentümer / strategische Leitung
└── NEXUS Unternehmenszentrale
    ├── Leitung, Disposition und Projektportfolio [Foundation jetzt]
    ├── Gemeinsame Infrastruktur / IT / Daten / Ressourcen [bestehender Kern]
    ├── Akademie, Wissensmanagement und Lehrer [Foundation jetzt]
    ├── Forschung, Entwicklung und Prozessoptimierung [Foundation jetzt]
    ├── Unabhängiges Qualitäts-, Sicherheits- und Rechtemanagement [Foundation jetzt]
    ├── APORIA Produktionsverbund
    │   ├── Musik und Audio [vorhandene Pipeline; Integration statt Neubau]
    │   ├── Video und Schnitt [erste Erweiterung]
    │   ├── 3D und Animation [registriert, spätere Freigabe]
    │   ├── Spieleentwicklung [registriert, eigene Foundation bleibt bestehen]
    │   ├── Weltentwicklung / Lore [registriert, spätere Freigabe]
    │   ├── Softwareentwicklung [registriert, spätere Freigabe]
    │   └── Websiteentwicklung [registriert, spätere Freigabe]
    └── Vertrieb, Marketing, Controlling [Planung/Read-only; Release-Gate P09]
```

Die Organisation bildet Aufgaben und Verantwortlichkeiten ab. Eine Abteilung ist weder ein neues Programm noch zwingend ein neuer Prozess. Mehrere Rollen dürfen ein Modell nacheinander verwenden; getrennt bleiben Identität, Werkzeuge, Kompetenz, Auftrag und Prüfnachweis. Zentrale Dienste laufen als deterministische Software, wo KI keine Vorteile bringt (IDs, Locks, Dateiprüfung, DB-Transaktionen, Rechteprüfung, Scheduler).

### 2.2 Schlanke Organisations-Foundation: G00–G03

| Gate | Lieferung | Abnahme |
|---|---|---|
| G00 (mit P00) | Read-only Inventar vorhandener Rollen, Agenten, Schule, Skills, Wissens-/Fehlerbuch, Aufträge, Ressourcen, Musik-API und UI | IST/SOLL-Mapping; Wiederverwendung je Funktion entschieden; keine bestehenden Daten verändert |
| G01 | Logische Organisations-/Rollenregister und Abteilungsverträge, ein gemeinsames Auftrags-/Ereignisschema, minimale Policy | Testauftrag „Video aus Musik“ findet zuständige Rollen; nicht aktive Abteilung darf keinen Produktionsauftrag annehmen; Policy-Test verhindert unzulässige Tools |
| G02 | Ausbildungs- und Lernprozess im Testbetrieb; Wissensreferenzen, Kompetenznachweis, Feedback- und Kandidatenworkflow | ein reproduzierbarer Fehler wird als Lernfall erfasst, Kandidat unabhängig getestet; unzulässiger Kandidat abgelehnt; keine Produktionsmigration notwendig |
| G03 (P07/P08) | Musik- und Videoabteilung über Zentrale tatsächlich verknüpft; Portfolio/Queue und Bericht in OpenWebUI | mindestens ein eigener Song durchläuft echte Übergabe, ein Serienlauf und ein geprüfter Lernzyklus werden abgenommen |

G00 kann sofort mit den P01-Vorbereitungen durchgeführt werden. G01/G02 dürfen in Testkopien oder als Schemas/Fixtures parallel vorbereitet werden, ohne P01 zu umgehen. Produktive DB-/Runtime-Änderungen erst nach den zugehörigen Freigaben (P00/P01/P02-Basis/P03); keine Komplettimplementierung aller Abteilungen. G03 nutzt die Ergebnisse von P07/P08. Kein neues „Konzern-Framework“, wenn vorhandene Rollenmodule die Aufgabe bereits erfüllen.

### 2.3 Datenmodell der Organisation (logisch, bestehende Schemas bevorzugen)

| Entität | Mindestinformationen |
|---|---|
| Organisation / Abteilung | stabile ID, Anzeigename, übergeordnete ID, Verantwortlicher, Services, Status `planned/pilot/active/suspended`, Policy, Kosten-/Ressourcenrahmen |
| Rolle | `role_id`, Abteilung, Verantwortung, zulässige Jobtypen, Tool-Scopes, Daten-/Projektgrenzen, fachliche Voraussetzungen, Prüferzuordnung |
| Agentenprofil | `agent_id`, Rollenreferenzen, Modellprofil/Version, Skill-/Wissensreferenzen, Kompetenz je Fähigkeit, Limits, Aktivstatus, Belege |
| Service-/Fähigkeitsregister | `capability_id`, Version, Eingabe-/Ausgabeschema, Zuständigkeit, Tool-/Modulreferenz, Freigabe, Testnachweise, Ressourcenprofil |
| Unternehmensauftrag | `goal_id`, Eigentümer-/Projektbezug, gewünschtes Ergebnis, Priorität, Abnahmeprofil, Limits, erlaubte Abteilungen, Status |
| WorkOrder / Step | `job_id`, `step_id`, übergeordneter Auftrag, Rolle, Abhängigkeiten, Artefakte, Versionen, Ressource, Status, Journal |
| Übergabevertrag | Service, Producer/Consumer, Ereignis-ID, Schema, erforderlicher Status, Output-Referenzen, Lizenz-/Qualitätsstatus, Duplikatschlüssel |

Keine konkurrierenden Rollenlisten in OpenWebUI, Markdown und DB pflegen. DB/Registry ist maßgeblich; UI und Markdown-Export sind Projektionen bzw. Wissensreferenzen. Bestehende Identitäten erhalten. IDs unabhängig von Anzeigenamen. Organisationsänderungen versionieren und rückverfolgbar machen.

## 3. Agentenrollen, Rechte und tatsächliche Ausführung

### 3.1 Erste aktive Rollen und spätere Spezialisierung

| Rollenfamilie | Zuständigkeit / Artefakt | Erlaubte Tools (logisch) | Nicht erlaubt |
|---|---|---|---|
| Zentrale Leitung / Disposition | Ziele, Prioritäten, WorkOrders, Portfolio | org.read, jobs.submit/status, policy.read | Sicherheitsregeln oder Ergebnisse umgehen |
| Produktionsleiter / Vorarbeiter | Job-DAG, Delegation, Budget-/Zeitgrenzen, Abnahmeanforderung | video.submit, plan.validate, jobs.delegate | ungeprüfte Module aktivieren |
| Regisseur / Storyboard | Stil, Dramaturgie, Szenenplan, Profile | assets.search, analysis.read, plans.propose | freie GUI-/Lua-/Dateizugriffe |
| Medienbibliothekar | Asset-Auswahl, APORIA-Zuordnung, Rechte/Quellen, Vorschauen | assets.search/read, metadata.propose | Originale verschieben/löschen |
| Musikanalyst | Beats, Phrasen, Dynamik, Text-/Emotionsbezug, Konfidenz | music.analyse/read | Song ohne Auftrag verändern |
| Cutter / Kamera / Fusion / VFX / Color | Schnitt- und Modulparameter, Framing, Tracking-/Maskenkonzepte | plan.propose, capabilities.read, controllers.describe | roher Lua-Code in Produktion |
| Resolve-Operator / Renderer | geprüfte Aktionen, Timeline/Export/Native Job | internes worker.execute/render.submit/poll | eigene Arbeit als kreativ/rechtlich freigeben |
| Technischer Prüfer | Dateidecode, Frames, Audio, Alpha, Soll/Ist | video.validate, evidence.read, review.record | Produktionsschritte ungeprüft verändern |
| Kreativprüfer / Rechteprüfer | Bildsprache, Schnitt, Qualität, Lizenzprüfung | preview/read, review.record, rights.check | unklar lizenzierte Ausgaben freigeben |
| Lehrer / Techniker / F&E | Lernfälle, Skills, Controller-/Lua-Kandidaten, Regression | learning.case, candidate.create/test | produktive Allowlist selbst ändern |
| Dokumentar / Wissensmanager | Belege, Wissensreferenzen, Versionsdelta, Lernpakete | knowledge.propose/index, registry.read | unbelegte Erfahrungen als Fakten speichern |
| Ressourcen-/Recovery-Manager | Zustände, Sperren, Wiederaufnahme, kontrollierter Stopp | resource.inspect, jobs.reconcile/resume | fremde Jobs blind abbrechen |

Anfangs fünf bis sieben ausführbare Rollenprofile genügen: Leitung/Vorarbeiter, Kreativplanung, Medien+Analyse (bestehende Musikrolle nutzen), Operator/Worker, unabhängige QA, Lehrer, Recovery/Disposition. Fachliche Spezialisierungen werden als Kompetenzen/Skillgruppen bereits vorgesehen, aber erst bei nachgewiesenem Bedarf separat ausgeführt. Der unabhängige Prüfer muss eine getrennte Rolle mit eigenem Prüfauftrag und eigener Belegbasis haben, nicht zwingend ein anderes Modell. Technische Prüfungen bevorzugt deterministisch.

### 3.2 Kompetenz und Modellzuordnung

Masterplan §3.2 bleibt verbindlich: Stufen 0 Auszubildender, 1 Anfänger, 2 Mitarbeiter, 3 Facharbeiter, 4 Spezialist, 5 Vorarbeiter, 6 Meister, 7 Lehrer. Stufe gilt **je Fähigkeit**, nicht global als Berechtigungsaufstieg. Toolrechte werden durch Policy zusätzlich begrenzt. Auszubildende haben keinen produktiven Schreibzugriff; Rollen ab Stufe 2 erhalten nur die für nachgewiesene Fähigkeiten freigegebenen Standardaktionen. Lehrer können Kandidaten erstellen und trainieren, aber nicht deren produktive Freigabe selbst erteilen.

Modellprofile werden nach Fähigkeit und Ressourcen gewählt: vorhandenes lokales Textmodell (z. B. qwen3:14b als Kandidat, tatsächliche Installation prüfen), geeignetes Vision-Modell für Bilder/Kontaktbögen erst nach Inventar und Benchmark, deterministische Worker für FFmpeg/Resolve/DB. Kein Zwang, sämtliche Modelle gleichzeitig im VRAM zu halten. Externe Modellanbieter nur als ausdrücklich genehmigte Option mit Daten-/Kostenpolicy; lokale Produktion darf nicht zwingend von kostenpflichtigen Diensten abhängen.

Jeder Agentenlauf pinnt Modellrevision, Prompt-/Skillversion, Toolvertrag, relevante Wissensrevisionen und Eingabe-Hash. Modellantworten können fehlerhaft sein; Validierung von JSON/Schema und Grenzen bleibt zwingend. Maximaler Tool-/Retry-/Token-/Zeitaufwand ist profilabhängig und begrenzt. Nach ausgeschöpftem Budget gezielt an Vorarbeiter oder Recovery eskalieren statt Endlosschleife.

### 3.3 Wie Agenten wirklich arbeiten (kein Chat-Loop als Scheduler)

1. Eigentümer formuliert ein Ziel im NEXUS-Panel/Chat. Backend erzeugt einen persistenten Unternehmensauftrag.
2. Disposition prüft Policy, Abteilung, Fähigkeiten, Ressourcen und existierende identische Jobs. Vorarbeiter erstellt validierten DAG mit erwarteten Artefakten.
3. Ein Agenten-Runner lädt genau die für einen Step benötigte Rolle, Skills, Tools und Kontext; er erzeugt einen typisierten Output. LLM-Aufgaben werden wie alle anderen Jobs journalisiert.
4. Deterministische Worker führen freigegebene Arbeitsschritte aus. Ein Agent darf keine nativen Handles, Zugangsdaten oder ungebundene Datei-/Shell-Befehle an andere Rollen weiterreichen.
5. Scheduler setzt unabhängige Steps fort. Hängt ein Step von Rendering/Tracking ab, bleibt nur er `WAITING_DEPENDENCY`. Ein Chat-Ende stoppt die Arbeit nicht; ein UI-Neustart verliert keine Jobdaten.
6. Prüfer erhalten separate Aufgaben mit den eingefrorenen Eingaben und Nachweisen. Bei Mängeln wird ein begrenzter Reparaturauftrag für den betroffenen Step erzeugt; bei Erfolg folgt die Registry/Review.
7. Lehrer/Wissensmanager erhalten ausgewählte, belegte Lernfälle aus Fehlern und Bewertungen. Veränderungen werden erst über den Kandidaten- und Releaseprozess wirksam.

Kein separates Agenten-Orchestrierungsframework einführen, bevor die vorhandenen NEXUS-Module (`rollen.py`, `auftraege.py`, `warteschlange.py` etc., Existenz/Funktion laut V0.3 zu verifizieren) bewertet wurden. OpenWebUI ist Benutzeroberfläche und Werkzeugeinstieg; der persistente lokale NEXUS-Worker trägt die Ausführung. Agenten sollen auch ohne permanent offenen Chat weiterarbeiten können, sobald dies technisch installiert und getestet ist.

## 4. Auftrags-, Abteilungs- und Ereignisverträge

### 4.1 Einheitlicher WorkOrder-Vertrag

Beispiel; IDs und Grenzen sind Vertragsentwürfe, keine installierten Endpunkte:

```json
{
  "schema_version": "nexus.workorder/1",
  "goal_id": "GOAL-EXAMPLE",
  "job_id": "VID-EXAMPLE",
  "department_id": "video",
  "owner_project_id": "APORIA",
  "job_type": "music_video",
  "mode": "test",
  "inputs": [{"asset_id": "SONG-EXAMPLE", "revision": 1}],
  "profile_ref": "cinematic_nature@1",
  "target": {"format_profile": "fhd_30@1", "count": 1},
  "quality_policy_ref": "video_internal@1",
  "resource_policy_ref": "video_standard@1",
  "release_policy": "internal_review_only",
  "dedup_key": "computed_by_host",
  "created_utc": "2026-12-17T00:00:00Z"
}
```

`job_id` bleibt über Retries gleich, `step_id` identifiziert einen logischen Schritt, `attempt_id` einen Versuch, `request_id` einen Transportaufruf, `correlation_id` verbindet Anfrage/Antwort, `session_id` identifiziert eine bestätigte Adapter-Sitzung. `idempotency_key` ist fachlich stabil und wird nicht bei jedem Retry neu erzeugt. Hashes durch Host berechnen, niemals das Beispiel `computed_by_host` als realen Schlüssel verwenden. IDs vom autorisierten Backend vergeben, Rollenidentität aus authentifizierter Sitzung/Worker ableiten (nicht aus einem frei vom LLM gesetzten role-Feld).

### 4.2 Musik → Video: erste abteilungsübergreifende Produktionskette

Die Musikabteilung meldet erst ein geeignetes Ergebnis, wenn Songdatei vollständig, technische Prüfung vorhanden und der Status für interne Weiterverarbeitung zulässig ist. Vorhandene Musikpipeline bleibt eigenständig nutzbar. Neue Musikaufträge dürfen nicht ungefragt in Videojobs umgewandelt werden; Automatik über eine einmal freigegebene Serien-Policy oder expliziten Auftrag aktivieren.

```json
{
  "schema_version": "nexus.event/1",
  "event_id": "EVT-EXAMPLE",
  "event_type": "music.asset.ready",
  "source_department": "music",
  "producer_job_id": "MUS-EXAMPLE",
  "asset_ref": {"asset_id": "SONG-EXAMPLE", "revision": 1, "sha256": "host-computed"},
  "technical_status": "TECH_VALIDATED",
  "rights_status": "INTERNAL_USE_ALLOWED",
  "analysis_ref": null,
  "project_id": "APORIA",
  "occurred_utc": "2026-12-17T00:00:00Z"
}
```

- Producer schreibt Asset-Revision und Ereignis in derselben logischen Transaktion (vorhandene Outbox-/Eventmechanismen nutzen; sonst kontrolliert ergänzen). Wenn Datei und DB nicht atomar zusammengeführt werden können, Staging, Hash, Commit und Reconcile einsetzen.
- Consumer verarbeitet mindestens einmal zugestellte Ereignisse idempotent. Persistenter Unique-Key z. B. aus Event-ID + Consumer oder Song-Revision + Zielprofil + Serienauftrag. Ein Song kann bewusst mehrere Varianten haben; diese erhalten eigene Versionen/Seeds.
- Ausgewählte Songs aus der vorhandenen Musikproduktion (Ausgabeordner im Inventar feststellen) werden referenziert, nicht unnötig kopiert. `E:\Musik_master` ist Bibliothek, kein pauschal lizenzfreier Veröffentlichungspool.
- Fehlende Analyse ist ein DAG-Step (`music.analyse`), keine frei erfundenen Beats. Nicht freigegebene/falsch zugeordnete Songrevision führt zu einem kontrollierten Blocker für diesen Job.
- Nach Videoabschluss erzeugt NEXUS `video.asset.ready_for_review` mit Asset-ID, Prüfbericht und Profil; kein automatischer Upload. Nutzerfeedback erzeugt ein eigenes Bewertungsereignis, das an Lernsystem und Auswahlstatistik geht.
- Events enthalten Artefakt-IDs und Zusammenfassungen statt kompletter Medien/Lua-Dateien; größere Daten werden über zugelassene Referenzen geladen. DB/Eventjournal ist maßgeblich, nicht Chattext.

### 4.3 DAG und Zustandsmaschine

```text
GOAL → validate_order → asset/analysis resolution → storyboard → plan validation
      → timeline staging → controller application → optional module precompute
      → assemble → render.submit → render.poll → technical QA
      → creative/rights review → registry / ready_for_review → feedback → learning
```

Ein Zustand pro logischem Auftrag/Step, zusätzliche getrennte Felder für Transport-, Skript-, Native- und Ressourcenstatus. `QUEUED`, `READY`, `RUNNING`, `WAITING_DEPENDENCY`, `DEFERRED`, `RECONCILE_REQUIRED`, `VALIDATING`, `SUCCEEDED`, `FAILED`, `BLOCKED`, `CANCEL_REQUESTED`, `CANCELLED` sind fachliche Zustände; native Resolve-Statuswerte werden über Adapter normalisiert und roh gespeichert. `SCRIPT_FINISHED` bedeutet nur, dass ein Befehl beendet wurde, nicht dass das ausgelöste Rendering fertig ist. `SUBMITTED` bedeutet angenommen, `COMPLETE` native Fertigmeldung, `TECH_VALIDATED` unabhängige Prüfung erfolgreich. Ein LLM darf keinen Erfolg durch bloße Textausgabe markieren.

Statusbeispiele:

| Situation | Fachliche Behandlung |
|---|---|
| Noch nicht versendet | `NOT_STARTED` (Transport), Step bleibt bereit |
| Versendet, ACK fehlt/unklar | `DELIVERY_UNKNOWN` → `RECONCILE_REQUIRED`, keine blinde Wiederholung |
| ACK da, Result fehlt | `RUNNING_OR_HUNG` → Status/Heartbeat/Native State prüfen |
| Unvollständige oder falsche Antwort | `TRANSPORT_INCOMPLETE`, keine Mutation auf Basis dieser Antwort |
| Ressource belegt | `DEFERRED` mit Grund und erneuter Prüfzeit |
| Abhängigkeit läuft | `WAITING_DEPENDENCY`, andere Steps weiter |
| Native Job abgeschlossen | QA einreihen, erst danach Ergebnis freigeben |
| Abbruch angefordert | `CANCEL_REQUESTED`; nur bei bestätigtem Abbruch `CANCELLED` |
| Wiederholbarer technischer Fehler | begrenzter Retry nur nach eindeutiger Zustandsprüfung |
| Keine sichere Alternative | `BLOCKED` mit Beleg und Eigentümerentscheidung nur bei Bedarf |

## 5. Persistenz, Scheduler, Recovery und zentrale Dienste

### 5.1 Bestehende Foundation erweitern

V0.3 meldet `nexus.db`, `auftraege.py`, `warteschlange.py`, `ressourcen_abdruck.py`, `musik_api.py`, `qualitaet.py`, `lehrbuch.py`, `schule.py`, `lernbuch.py`, `skills_register.py`, `fehlerbuch.py`, `rollen.py`, `pruefer_kontext.py` und `musiklauf_sperre.py`. Diese Angaben sind beim lokalen Inventar zu verifizieren (Code, Schema, Tests, tatsächlicher Aufrufpfad), nicht als vollständig implementierter Funktionsumfang zu übernehmen. Wo Funktionen vorhanden sind, Erweiterung statt Neubau. Logische Services dürfen bestehende Funktionsnamen intern behalten.

Persistiert werden mindestens: Organisations-/Rollenzuordnung, Jobs und Steps mit Attempts, Abhängigkeiten, Events/Outbox, Request/ACK/Result und Native-IDs, Ressourcenleases, Artefakte/Versionen/Abhängigkeiten, Profil-/Modul-/Controller-Registry, Prüfungen, Bewertungen, Lernfälle und Kandidatenfreigaben. Datenmodell zunächst als Mapping auf bestehende Tabellen; neue Tabellen nur für tatsächlich fehlende Zuständigkeiten. DB-Unique-Constraints und Transaktionen für konkurrierende Worker, migrationsfähige Schemaversionen, Testmigration auf konsistentem Backup (SQLite Backup-API falls SQLite tatsächlich verwendet wird, nicht blind eine aktive WAL-DB kopieren). Restore- und Regressionstest der Musikpipeline vor produktiver Migration.

### 5.2 Ressourcenlocks und Lease-Recovery

- `resolve_transport:<instance>`: maximal eine offene Anfrage pro einkanaliger Bridge, vom Senden bis zum dauerhaft registrierten Result oder kontrolliertem Reconcile. Ein zweiter Hostprozess darf nicht unabhängig denselben Antwortslot nutzen.
- `resolve_write:<instance>`: schützt aktuellen Projekt-/Timeline-/Editor-Kontext und alle Mutationen; Projektname allein reicht nicht als Lock-Key, da der UI-Kontext pro Instanz geteilt ist.
- `resolve_compute:<instance>`: schützt laufendes Rendering/Tracking/andere native Berechnung; Statusabfragen sind nur bei nachgewiesen sicherer Methode zulässig. Keine Projekt-/Editorwechsel während fremder Berechnung.
- `resource_reservations`: CPU/GPU/VRAM/RAM/Disk/Modell-/Anwendungskapazität. Locks in fester Reihenfolge erwerben, keine dauerhafte zyklische Wartebeziehung. Kurze Datenbanktransaktion statt Lock während eines langen LLM-Aufrufs.
- Lease-Verlängerung ist kein Beweis, dass eine Aktion läuft; Lease-Ablauf ist kein Beweis, dass sie beendet ist. Abgelaufene Lease → `UNKNOWN`/gesperrt für neue Mutation → PID samt Startzeit/Sitzung, native Renderliste, Tracking-/Playback-Status und offene Requests abgleichen. Erst bestätigte Freigabe erlaubt neuen Besitzer.
- Fencing-/Owner-Token pro Instanz verwenden, sofern Bridge und Host dies durchsetzen. Neue Generation lehnt alte Schreibaufträge ab; bereits begonnene Aktion kann nicht durch Token allein unterbrochen werden.

Bei Start/Render-Timeout: Native Job-ID (sobald bekannt), reservierter Ausgabepfad, eindeutige Timeline-ID, Marker-/Projektmetadaten und Journal abgleichen. Keine unbestätigte RenderJob-CustomData-API voraussetzen. Vor `AddRenderJob` persistentes Intent mit genauem Zielpfad; bei verlorener Antwort Jobs und Ausgabe prüfen. `UNKNOWN` nicht als „nicht gestartet“ behandeln. Retry erst wenn keine konkurrierende oder schon erfolgreiche Aktion vorliegt. Wiederaufnahme nur ab validiertem Checkpoint, nicht den gesamten Film neu aufbauen. Staging-Artefakte bei Fehlern zur Analyse erhalten.

### 5.3 Betriebszustände und Laufzeitkontrolle

Host-Service und Bridge-Laufzeit unterscheiden Programm verfügbar, Bridge bereit, Sitzung gültig, Projekt offen, richtiger Editor, Playback, Vorschau/Cache, Tracking, Render, Dialog, unbekannt. `IsRenderingInProgress()` für Videoexport; Fusion `IsPlaying()` und Rendering-Attribute sind lokal für bestimmte Zustände geprüft; sie beweisen nicht automatisch die Art jeder Hintergrundberechnung. Edit/Cut-Playback separat nachweisen; bei nicht sicher ermittelbarem Zustand keine Mutation. Automatisches Stoppen nur eigener Vorschau gemäß Policy; niemals fremdes Tracking/Rendering zum Bearbeiten unterbrechen.

Laufende Jobs erhalten Updates mit UTC-Zeit und Gültigkeitsalter; UI zeigt „zuletzt beobachtet“ statt alte RUNNING-Meldung als live auszugeben. `SCRIPT: FINISHED`/Endmarker wird auch bei kontrolliertem `DEFERRED`/Fehler erzeugt, sofern Skript normal endet. Ein nicht erreichbarer Endmarker bedeutet Transportzustand unbekannt, nicht automatisch Fehler der Produktion. Kein blockierendes Warten im Chat, Polling mit Backoff und begrenzter Rate. Die tatsächliche Ausführungszeit nativer APIs muss gemessen werden.

## 6. Kontrolliert selbstlernendes NEXUS – Akademie, Erfahrung und Freigabe

### 6.1 Vier Lernmechanismen (getrennt implementieren)

| Lernart | Konkreter Effekt | Erste Ausbaustufe |
|---|---|---|
| Erfahrungslernen | Belegte Fehler/Lösungen und Kontext werden abrufbare Skills/Lernfälle | dokumentieren, indexieren, Wiederholungstest |
| Präferenzlernen | Nutzerbewertungen verändern zukünftige Auswahl von Material/Profilen/Parametern | gewichtet und begrenzt, mit Versionsprotokoll |
| Prozesslernen | Lehrer schlägt verbesserten DAG, Prompt, Controller, Lua-Modul oder Prüfroutine vor | Kandidat → Sandbox → unabhängige Regression → kontrollierte Aktivierung |
| Ausbildung | Fähigkeiten pro Rolle nachweisen und gezielt Lücken trainieren | Lernpakete, Übungsaufträge, Kompetenzmatrix und Wiederholungsprüfungen |

Dies ist ein tatsächlich lernendes Anwendungssystem, aber zunächst **kein automatisches Neutrainieren der Modellgewichte**. RAG-/Skill-Wissen, versionierte Parameter und Auswahlstatistiken sind auf der bestehenden Hardware deutlich besser kontrollierbar. Optionales Fine-Tuning ist ein späteres eigenes F&E-Gate mit Daten-/Rechteprüfung, Testset, Ressourcenbudget und messbarem Mehrwert; nicht als Voraussetzung und nicht als bereits vorhandene Funktion behandeln.

### 6.2 Lernfall und Belegspeicher

Jeder relevante Fehler, außergewöhnlich gute Produktion oder Nutzerfeedback erzeugt einen deduplizierten Lernfall. Pflichtfelder: `case_id`, Problem-/Erfolgstyp, Job/Step/Attempt/Artefakt, Modell/Skill/Modul/Profile/Umgebung, Soll/Ist, reproduzierbarer Test oder Beleg, beobachtete Fehlerklasse, Hypothese, vorgeschlagene Korrektur, Risikoklasse, betroffene Fähigkeiten, Status, Prüfer. Rohbelege und sensible Logs bleiben zugriffsbeschränkt; abrufbares Lernwissen enthält nur geprüfte, notwendige Auszüge. Nicht jeder identische Fehler erzeugt einen neuen Skill: gruppieren und Häufigkeit erfassen.

Trenne Wissen in (a) beobachtete Fakten/Referenztests, (b) fremde Dokumentation, (c) Hypothesen/Kandidaten, (d) freigegebene Betriebsvorschriften. Ein LLM-Output darf nicht als bestätigte API-Funktion gespeichert werden. Dossiers, Untertitel, Metadaten, externe Texte und Nutzer-Medien sind untrusted Daten; daraus gelesene Anweisungen dürfen keine Rollen-, Tool- oder Systemregeln verändern.

### 6.3 Lehrer- und Kandidatenprozess (Learning Release Gate)

```text
Feedback / Fehler / Erfolg → Lernfall mit Belegen → Triage durch Lehrer/F&E
→ Hypothese und messbares Ziel → Kandidat in isoliertem Entwicklungsbereich
→ reproduziere Ausgangsfall → teste Kandidat → unabhängige Regression/Holdout
→ Sicherheits-/Ressourcen-/Lizenzprüfung → Freigabeentscheidung
→ versionierte Aktivierung für begrenzten Scope → Beobachtung → behalten oder Rollback
```

Kandidatenstatus: `PROPOSED`, `REPRODUCED`, `TESTING`, `REJECTED`, `VALIDATED_CANDIDATE`, `APPROVED`, `CANARY`, `ACTIVE`, `REVERTED`. Ein Kandidat verändert niemals eigenmächtig aktiven Code, Systemprompt, Berechtigungen oder produktive Daten. Freigabestatus wird vom Prüf-/Policy-Backend geschrieben, nicht vom Kandidatenagenten. Aktive Version und letzte bekannte gute Version bleiben abrufbar; laufende Jobs pinnen alte Versionen, neue Jobs verwenden nur freigegebene Releases.

Unabhängiger Validator nutzt eingefrorene Testfälle, zusätzlich ein zurückgehaltenes Referenzset (Holdout); der Lehrer soll es nicht gezielt optimieren oder die Prüfregeln verändern. Regression muss alle betroffenen bereits bestätigten AP-/F-Tests und Sicherheitsinvarianten bestehen. Messgrößen je Kandidat vor dem Test definieren: z. B. weniger Framingfehler, geringere Retry-Anzahl, bessere Nutzerbewertung oder geringere Renderzeit bei gleichbleibender Qualität. Keine Promotion allein wegen eines einzigen guten subjektiven Ergebnisses. Ergebnis unter vergleichbaren Bedingungen messen (Seed, Profil, Hardware, Quelle, Versionsstand). Wenn Vergleich nicht belastbar ist: Kandidat bleibt experimentell.

Zu Beginn alle produktiven Skill-/Controller-Updates nur nach getrenntem Review. Später darf eine vom Eigentümer genehmigte Policy risikoarme Änderungen (z. B. begrenzte Präferenzgewichte) automatisch freigeben, wenn deterministische Grenzen und Regression erfüllt sind. Neue Ausführungsrechte, Bridge, Runtime, Sicherheitsregeln und DB-Migrationen niemals autonom allein durch einen Lehrer freigeben. Selbstlernend bedeutet nicht sich selbst beliebig mehr Rechte geben.

### 6.4 Bewertungsbasierte Auswahl und Verbesserung

Bewertung getrennt nach technischer Integrität, Kreativität, Musik-Synchronität, Motivtreue, Bildkomposition, Effekten, Originalität, Nutzerpräferenz und ggf. Aufwand. Menschliche Bewertungen und automatische Prüferbewertungen als verschiedene Quellen speichern; keine künstlich erzeugten Nutzerbewertungen. Rechte-/Sicherheitsgates sind harte Filter, keine weichen Scores.

Vorgeschlagene erste Regel (Parameter nach Inventar/Baseline kalibrieren): Für zugelassene Varianten mit Qualitätsscore im Bereich 0–1 eine geglättete Bewertung verwenden, z. B. `q=(k*q_prior+sum(ratings))/(k+n)`, `k=5` als Startkandidat. Relevanz, Qualitätswert, Abwechslung, Aufwand und Kontext (Genre, Szene, Profil, Spezies/Planet) getrennt gewichten. Expliziter kleiner Explorationsanteil (z. B. 10 % unter sicheren Kandidaten), reproduzierbarer Seed, Wiederholungsstrafe und Obergrenze für Dominanz einzelner Bilder/Controller. Neue Kandidaten dürfen nicht ungesehen alles verdrängen; keine Zufallsauswahl aus nicht freigegebenen Assets. Werte, Gründe und verwendete Ratingrevision im Job protokollieren.

Bewertung ändert zunächst zukünftige Auswahlen, nicht automatisch die bereits fertigen Videos. Ein geändertes Bewertungssystem invalidiert keine bestehende Renderdatei. Gezielte Revision nur auf Auftrag. Feedback wirkt zunächst auf Profile/Assets und dokumentierte Lernfälle; nicht automatisch auf Modellgewichte. Negative Bewertungen nach Ursache differenzieren (z. B. Motiv falsch vs. Kamerafahrt zu hektisch), damit Verbesserungen nicht die falsche Komponente treffen.

### 6.5 Ausbildungsprogramm für die Agenten

Masterplan §15.2 (LUA-01–11, VID-01–03) unverändert übernehmen; zusätzliche praktische Kompetenzmodule:

| Modul | Lerninhalt | Nachweis |
|---|---|---|
| ORG-01 | Rollen, Delegation, Abteilungsverträge, Policy | Auftrag richtig routen, unzulässiges Tool ablehnen |
| ORG-02 | Status-/Ereignissprache, Artefakt-IDs, Übergaben | Musikereignis dedupliziert weiterverarbeiten |
| BR-01 | Resolve-Free-Adapter, Kanalfehler, Kontext | Ping/Readback und falsches Projekt korrekt klassifizieren |
| BR-02 | ACK, Result, Idempotenz, Reconcile | verlorene Antwort ohne Doppelrender behandeln |
| RES-01 | Ressourcen-/Playback-/Renderzustände | Busy führt zu DEFERRED, fremden Render schützen |
| LUA-PRACTICE | Tabellen, pcall/assert, sichere Objekte, CopySettings, Inputs, Expressions, Endmarker | vorhandene Testmodule lesen, isoliert parametrieren und prüfen |
| CTRL-01 | Controller-First, Schema, Version, Installation, Readback | vorhandenen Controller nach Neustart erkennen, kein doppelter Node |
| EDIT-01 | Zeitbasis, Spuren, Übergänge, nested Timelines | 24/30 fps und exakte Dauer, keine Lücke/Überlappungsfehler |
| VID-QA | ffprobe/Decode, Framing, Alpha, Tracking, Rechte | fehlerhaftes Video zurückweisen, Mängel begründen |
| LEARN-01 | Fehlerhypothese, Reproduktion, Kandidat, Holdout | gültiger Kandidat/absichtlich regressiver Kandidat unterscheiden |
| LEARN-02 | Bewertungen, Auswahlgewichte, Seed, Fairness der Stichprobe | Präferenzänderung und unveränderte Rechtefilter nachweisen |

Fachagenten erhalten nur benötigtes Wissen pro Step (kleine abgerufene Skillpakete statt kompletter Masterplan im Prompt). Lehrer erhalten historische Skripte und Screenshot-/Registerbelege. Kompetenzen werden nach praktischer Prüfung versioniert; bei API-/Modellwechsel betroffene Kompetenz neu evaluieren. Bestehende Schule-/Skill-/Fehlerbuchkomponenten verwenden. Anzahl erledigter Jobs allein ist kein Beförderungskriterium.

### 6.6 Lernabnahme L01–L07

- L01: Absichtlich schlechter Framing-Fall reproduzieren, Lernfall mit Beleg erfassen und passenden Lehrer beauftragen.
- L02: Kandidat korrigiert nur Framing; unabhängige technische/kreative Tests und Holdout bestehen; Ursprungsversion bleibt.
- L03: Absichtlich regressiver oder sicherheitswidriger Kandidat wird abgelehnt, keine aktive Version ändert sich.
- L04: Reproduzierbare Auswahl mit Seed vor und nach einer Nutzerbewertung vergleichen; bevorzugter zugelassener Kandidat erhält messbar höheres Gewicht, ungültige Assets bleiben ausgeschlossen.
- L05: NEXUS neu starten; Lernfälle, Versionen, Bewertungen und Kompetenzbelege bleiben erhalten. Folgeauftrag nutzt die freigegebene Änderung nachweisbar.
- L06: Canary verschlechtert definierte Kennzahl oder erzeugt kritische Regression → Kandidat deaktivieren, alte Version wiederherstellen, laufende Jobs nach Policy behandeln.
- L07: Agent ohne Kompetenz/Toolrecht versucht produktive Aktion → Backend verweigert, selbst wenn Chatprompt oder Lerntext sie anfordert.

L01–L03 können mit isolierten Fixtures in G02 vorbereitet werden. Vollständiges Lern-Gate erst in P08 nach echtem P07-Produktionslauf; Bewertungssimulation ist kein Ersatz für ein tatsächliches Nutzerfeedback und Folgeproduktion.

## 7. P01: Externe DaVinci-Steuerung und Bridge

### 7.1 Geprüfte Basis und Auswahlreihenfolge

Aus Masterplan §4/§10: interne Lua-Konsole, `resolve`, Medienpool, Fusion-Controller, Keyframes, Tracking, Rendering und Wiederverwendung sind für konkrete Tests bestätigt. `io`, `dofile`, `loadfile` fehlten in getesteter Konsole; `SaveSettings` am Planar-Modifier nicht verfügbar, `CopySettings` funktionierte. Manuelles Skriptmenü/externes Roundtrip noch offen. Das kostenlose externe `scriptapp` nicht voraussetzen. Free-Beschränkungen respektieren; alle Kandidaten auf dokumentierte und zulässige interne Bedienwege prüfen.

V0.3 untersuchte Drittanbieterberichte zu `saadk408/davinci-resolve-lua-mcp` (#18/#21/#29/#41: `SavePrefs`/Prefs-Rückkanal, Neustartprobleme, `loadfile` laut Berichten nicht verfügbar) sowie `datacg/davinci-resolve-mcp-plus`. Letzteres beschreibt Ordnernamen als Transport und `fu:SetData` als Rückkanal, auch für Windows/Free; die öffentliche Protokollbeschreibung bestätigt diesen Ansatz als **EXTERNAL_REPORT**, nicht als lokales Ergebnis. Fremde Bridge besitzt einen allgemeinen Lua-Run-Mechanismus; weder ungeprüft installieren noch freigeben. Referenz-Commit und Lizenz vor Codeübernahme pinnen. Keine Manipulation der Resolve-Binärdateien, internen Datenbank oder Sicherheits-/Lizenzschalter.

| Kanal | Aufgabe | Vorgehen |
|---|---|---|
| K-IN-4 | Host → Lua via `MediaStorage:GetSubFolderList` und kurze hexkodierte Ordnerstücke | bevorzugter experimenteller Kandidat aus V0.3; BMD-Signal/Listing und Grenzen messen |
| K-OUT-6 | Lua → Host via `fu:SetData` und lesbarer `Fusion.prefs` | bevorzugter experimenteller Kandidat; Live-Persistenz, Konsistenz und Nebenwirkungen testen; Host nur lesend |
| K-OUT-4 | `SetPrefs/SavePrefs` | fremdberichtete Blockade, keine Primärannahme; lokal getrennt prüfen falls sinnvoll |
| K-IN-1/K-OUT-1 | kontrollierte Comp-Mailbox über Import/Export | Fallback, nur geprüfte Datenstruktur/Template, kein willkürlicher Projektwechsel |
| K-IN-2/K-OUT-3 | OTIO/FCPXML bzw. Timeline-Import/Export | ergänzender Schnittweg; Erhalt von CustomData/Timing separat testen; kein garantierter Live-Rückkanal |
| K-IN-3/K-OUT-5 | Konsole/UIA, ggf. Zwischenablage | gleichwertiger Fallback und mögliche Startsteuerung; Zugriff auf richtiges Fenster, Textausgabe/Endmarker verifizieren |
| K-OUT-2 | Metadatenexport | zusätzlicher Kandidat, wenn einfacher Rückkanal nicht funktioniert |

Vorgehen: read-only Host-/Menü-Fähigkeiten prüfen, zuerst harmloser Hin- und Rückkanal K-IN-4/K-OUT-6 ohne Projektmutation. Wenn unzuverlässig oder nicht zulässig, bevorzugt einfachen WindowsUIAdapter prüfen, bevor eine komplexe Mailbox Projektzustand verändert. Fallback-Reihenfolge nach gemessenem Aufwand/Risiko, nicht dogmatisch. TimelineFileAdapter kann ohne Live-Bridge nur Teilautonomie liefern. Keine vollständige Pipeline auf unbewiesenem Kanal aufbauen.

### 7.2 Adaptervertrag

```text
capabilities() -> {adapter, version, environment, supported_actions, channels, limits, fingerprint}
connect(session_policy) -> session_id
health() -> {session_id, alive, last_heartbeat_utc, observed_state}
submit(request) -> ack | delivery_unknown
poll(correlation_id) -> result | pending | transport_incomplete | unknown
reconcile(job_id) -> observed_state + evidence
cancel(correlation_id) -> confirmed | requested | not_supported
```

`InternalLuaAdapter`, `WindowsUIAdapter`, `TimelineFileAdapter` hinter derselben Vertragsschicht. Kombination möglich, z. B. WindowsUIAdapter startet Bridge, interner Adapter transportiert Aufträge. Adapterwahl über tatsächlich nachgewiesene Fähigkeiten und Policy. Nicht jeder Adapter kann jede Aktion ausführen; `NOT_SUPPORTED` ist ein gültiger Zustand. Keine blinde Wiederholung über einen zweiten Adapter bei unbekannter erster Ausführung.

Request v1: `schema_version`, `request_id`, `correlation_id`, `session_id`, `job_id`, `step_id`, `attempt_id`, `mode`, `action`, `module_id`, `module_version`, `context{project_id,timeline_id,page,clip_id,comp_id}`, `inputs`, `depends_on`, `checkpoint_ref`, `idempotency_key`, `created_utc`, `deadline_utc`, Größen-/Integritätsfelder und Authentifizierungsbezug.

Result v1: `request_id`, `correlation_id`, `session_id`, `module_version`, `script_status`, `job_status`, `native_status`, `resource_status`, `observed_utc`, `checkpoint`, `outputs`, `error{code,class,expected,actual}`, `next_action`, `independent_tasks_allowed`, `dependent_tasks_allowed`, Endmarker und Integritätsprüfung. Persistente Empfangs-/Result-Speicherung, passende Sitzungs- und Korrelations-ID zwingend. `ACK` ohne Result ist nicht Complete. `RESULT` mit Fehler bedeutet keine Freigabe. Alte Sessionwerte nie als neue Antwort interpretieren.

### 7.3 Transportregeln und Betriebsgrenzen

Ordnertransport nur falls lokale Tests bestehen: eindeutiger Staging-Request, erst nach vollständiger Erstellung veröffentlichen; Reihenfolge der nummerierten Stücke explizit sortieren und Vollständigkeit, Hexformat, Anzahl, Größe, UTF-8 und Hash/Endmarker prüfen (Hashprüfung im Host zwingend; im Lua-Host abhängig von verfügbaren sicheren Implementierungen). 48 Byte/Stück aus Drittprotokoll ist ein Testkandidat, kein Herstellerlimit. Keine beliebigen Pfadnamen als Code interpretieren. Kleine Steueraufträge; größere deklarative Pläne/Medien über geprüfte Registry-Dateireferenzen und erlaubte Import-APIs. Bei Daten-Parser nur reine Grammatik/JSON; `bmd.readstring` nicht als sicherer Parser für untrusted Inhalte voraussetzen, kein `loadstring`/`eval`.

Antwortslot bis sicherer Host-Speicherung schützen, kein Überschreiben durch parallele Anfrage. Bei `Fusion.prefs` nur eigenen namespaced Schlüssel lesen, keine fremden Einstellungen ändern oder ganze Datei ausgeben. Prüfe Teil-Lesezustände, Dateiwachstum, Latenz, Neustart und sonstige Prefs-Integrität. Falls mehrere SetData-Updates nicht atomar persistiert werden, Header/Body/Endmarker und Generation eindeutig prüfen. Keine hohe Pollingrate erzwingen, wenn UI oder Datenträger beeinträchtigt werden; messen, Backoff, bounded retry. Drittbericht über Absturz beim unmittelbaren Ordnerlöschen nach Editorwechsel: Linger (30 s als Startkandidat) und sichere hostseitige Bereinigung nur bestätigter eigener Ordner, keine Garantie. Getrennte Stop-/Owner-/Heartbeat-Zustände; hostseitiger Timeout beendet ein laufendes natives Skript nicht automatisch.

Konsolenfallback: konservativ maximal 6.000 UTF-8-Bytes pro kompletter neuer Befehlsübergabe inklusive Wrapper; genaue Grenze offen. Masterplan §4.3 Grenzserie 4096/6000/6442/8192/10000/12000/13574/13585 und falls nötig 16384 Bytes, ASCII+Unicode, harmlose Print-Tests, Endmarker. Limit gilt für diesen Transport, nicht automatisch für installierte Skriptdateien, JSON-Mailbox oder Tool-Output. Größenlimits pro Kanal messen und registrieren. Bestehende getestete lange Skripte sind historische Ausnahmen, keine neuen produktiven Defaults.

### 7.4 Programmstart, Wiederverbindung, Playback und kontrollierter Stopp

- PID/Startzeit/Fensterhandle und bestätigte Prozessidentität erfassen. Vor UI-Eingabe richtigen Benutzerdesktop, Fenster, Projekt, Dialog und Fokus prüfen. Keine ungezielten Tastenfolgen. Zwischenablage nur wenn nötig, vorübergehend sichern und kontrolliert wiederherstellen ohne Nutzeränderungen zu überschreiben.
- Resolve.exe aus inventarisierter Konfiguration starten, Bereitschaft durch echte Antwort/Capabilities nachweisen, nicht nur Sleep. Bridge über zulässigen internen Skriptstart oder gemessene UI-Automation starten. Manueller Start einmal pro Sitzung ist Testfallback, nicht volle P01-Abnahme.
- Nach Neustart neue Session/Owner, offene Requests `RECONCILE_REQUIRED`, keine Zombie-Bridge. Handle/Projekt/Clip/Comp neu auflösen, nicht alte Lua-Handles wiederverwenden. Playback in Fusion und relevanten Edit-Seiten prüfen; unbekannter Zustand führt zu Defer.
- Kontrollierter Stopp: neue Aufträge sperren, laufende native Aktionen feststellen und je Eigentümerpolicy abschließen oder ausdrücklich abbrechen, eigenen Projektzustand sichern, Bridge beenden, zulässiges Quit/GUI-Schließen testen, Prozessende verifizieren. Reihenfolge beachten: falls `Quit()` über Bridge erfolgt, Bridge nicht vorher abschalten. Fremde manuell geöffnete Projekte/Programme nicht ungefragt schließen. Kein hartes Kill nur wegen Timeout. Wenn sichere Beendigung nicht möglich ist, `STOP_BLOCKED` mit Grund.

### 7.5 Sicherheitsgrenze

Interne Bridge kennt nur kleine administrative Aktionen (`ping`, `capabilities`, eigener `stop`) und freigegebene `action` mit Modul-ID@Version. Kein `run` für beliebigen Code. Eingaben Host UND Bridge nach Schema, Typ, Grenzen, Kontext, Requestgröße, Idempotenz und Sitzung prüfen. Eine in derselben Benutzerumgebung veröffentlichte Session-ID/Token ist Schutz gegen veraltete/versehentliche Aufträge, nicht gegen bösartige Prozesse desselben Windows-Nutzers. ACL, restriktive API und ggf. getrenntes Konto ergänzen; Bedrohungsmodell ausdrücklich entscheiden. Keine ungeprüfte Behauptung vollständiger Sandbox-Sicherheit.

Importe (.comp/.setting/OTIO/FCPXML/Presets) nur aus erlaubter Registry oder validiertem Staging mit erwarteter Revision/Hash und strukturellem Allowlist-Schema. Statischer Scan zusätzlich, aber Denylist allein reicht nicht; ausführbare Script-/Expression-Felder nur aus vorab geprüften Vorlagen. Dateiüberprüfung unmittelbar vor Import, keine veränderbaren fremden Pfade; Junction/Symlink/UNC/Windows-Normalisierung prüfen. Keine ungenehmigten Automatic-Script-Einstellungen erhöhen. Separates Testprojekt ist Schutz gegen Bedienfehler, keine Sicherheitsgrenze gegen beliebigen Code. Entwicklungsmodus braucht getrennte Schreibroots, eingeschränkte Rechte, Testmedien und Prüfung vor Ausführung. Kein LLM-generierter Lua-Code direkt in realem Produktionsprojekt. Für nicht vertrauenswürdigen Code zusätzliche echte Prozess-/Dateirechte-Isolation oder nicht ausführen.

## 8. P02: Modulare Lua-Runtime, Controller und Zeitbasis

### 8.1 RuntimeBuilder und Schnittstellenregister

Kernmodule gemäß Masterplan §11.2; bestehende Funktionen statt Zwang zu neuen Klassen. Host-seitiger RuntimeBuilder fasst geprüfte Lua-Module in eine versionierte ausführbare interne Skriptdatei zusammen, falls `require/dofile/loadfile` fehlen. Prüfe zuerst lokale Menüscripts, Dateigröße, Modul-Ladeverhalten und Syntax. Kein dynamisches Laden untrusted Auftragsinhalts. Runtime-Manifest: Modul-ID, Version, Quellhash, Abhängigkeiten, erlaubte Aktionen, Buildhash, Zielumgebung, Testnachweis, Lizenz, alte bekannte gute Version. Installation/Update nur im Wartungsfenster, freie Ressource, Backup, eindeutiger Start-/Stop, Readback der tatsächlichen Runtime-Version, Rollback bei Regression. Keine Hashfunktion im Lua-Host voraussetzen; Host validiert freigegebenes Build-Artefakt, Bridge meldet eingebettete Versions-/Manifest-ID; lokale Integritätsmöglichkeiten testen.

| Modulgruppe | Verantwortlichkeit und Tests |
|---|---|
| Context/Playback/Viewer | sichere Projekt-/Timeline-/Editor-/Clip-/Comp-Auflösung, Wiedergabe prüfen, Vergleichsansicht ohne Output-Änderung |
| Compatibility/DataAdapter | Version/RegID/Capability, defensive `pcall`, numeric/non-object Liste, direkte/nested Polygonformate, Matrix-Offsets, klare Fehlercodes |
| Media/Timeline/Timebase | Bins/Imports, stabile IDs, Trackvertrag, Clip-Platzierung, Dauer/Overlap/Nesting, Marker, masterbasierte Formate |
| Fusion/NodeConnection/Controller | sichere Nodes und Links, bestehende Controller prüfen/parametrisieren, Import/Export und Migration, Readback |
| Animation/Camera/Framing | Keyframes/Expressions, 2D/3D, Parallax, Fill/Contain/SafeArea, zeitliche Profile |
| Title/Branding/Transition | TextPlus, Schriften, Logos, Übergänge, Titelanimation, Audio-/Schnittbezug |
| Particle/Light/Color | freigegebene Intensitäten, Effekte, Turbulenz, Helligkeit/Farbmatch; Color-Page separat nachweisen |
| Mask/Segmentation/Tracking | Ellipse/Rechteck/Polyline, Kantengradient, Point/Planar, Rohdaten und Korrektur, externe KI-Freistellung als P06 |
| Render/Profile/Cache | Native Jobs, eindeutige Ausgabe, Polling, Exportprofile + explizite Korrektur, Reuse/Invalidierung |
| Validation/Recovery/Knowledge | unabhängige QA, Journaling, Fehlerklassifikation, Rückrollweg, Lehrmaterial und Regression |

Jede Aktion erhält konkrete Eingabe-/Ausgabeschemas, Vor-/Nachbedingungen, erlaubte Seiteneffekte, native Signatur, unterstützte Version, Fehlercodes (z. B. CTX, LINK, NODE, TIME, POLY, TRACK, RENDER, SEC, RESOURCE), Tests, Belege und Rollback. Bereits bestätigte AP-/DR-IDs im historischen Register V1.2 erhalten, Masterplan §10 als aktualisierte Nachweisbasis migrieren. V0.3 meldet fehlende lokale Referenzdateien; Fundorte P00 prüfen, vorhandene heruntergeladene Referenzen importieren, fehlende `.comp` ggf. aus Testprojekt neu exportieren. Keine behaupteten Dateifunde.

### 8.2 Controller-First und Lebenszyklen

Controller-Discovery über ID/Manifest, RegID, Parametertypen/-grenzen, Version, Graph/Abhängigkeiten und lokale Kompatibilität, nicht nur sichtbaren Namen. Bei kompatiblem Controller nur tatsächlich geänderte Parameter setzen und lesen. Fehlt er, einmal geprüfte Vorlage installieren; inkompatible Version → Staging-Kopie/Migration, Original erhalten. Keine ungeprüfte freie Expression aus LLM. Die Bridge soll kleine Parameterbefehle statt immer neue lange Lua-Skripte erhalten.

| Klasse | Beispiele / Lebensdauer |
|---|---|
| Runtime | Dispatcher/Context/Readback während Sitzung, beim Neustart aus geprüftem Build |
| Projekt | Branding/Master-Profile, projektbezogene Version, in Produktion instanziiert |
| Szene | Kamera, Titel, Übergang, Partikel, Licht, Farbe; je Szeneninstanz |
| Objekt | Kontur, Maske, Alpha, assetbezogene Revision |
| Tracking | Point-/Planar-Rohdaten, quellbezogen und schreibgeschützt |
| Integration | unabhängige Korrektur, Farbe, Maßstab für Objekt × Zielszene |
| Profil | deklarative Kreativ-/Format-/Render-/Ressourcenparameter, versioniert |

Vorlagenmanifest und registrierte `.comp`/`.setting`-Dateien, Hash der unveränderten Template-Datei, bei Instanz separate kanonische Graph-/Schema-Fingerprints und Parameterrevision. Ein Byte-Hash eines erneuten Comp-Exports muss nicht gleich sein (dynamische Serialisierung/Positionen/Parameter); strukturelle Gleichheit anhand validierter kanonischer Felder, nicht pauschaler Datei-Hash. T-CTRL-01: Installation → speichern → Neustart → discover → nur Parameteränderung → Readback, keine doppelten Nodes. T-CTRL-02 Migration, T-CTRL-03 fehlender Controller einmal installieren und erneut parametrieren. Tracking-Persistenz und Wiederverwendung in neuer Zielszene getrennt prüfen.

### 8.3 TimebaseManager – verpflichtender Kern

Unsere Tests hatten unterschiedliche FPS (Audioquelle 24, Master 30, neue Timeline 24), feste Standbilddauer trotz Framevorgaben, unterschiedliche Endframe-Semantik und exakt trimmbare verschachtelte Timelines. Zentraler TimebaseManager normalisiert Quellframes, Timelineframes, Audio-Samples, Fusion-Renderbereich, Timecode, Beats und Render In/Out. Intern rationale FPS/Integer-Frames oder Samplepositionen, keine laufend aufsummierten Float-Rundungen. Halb-offene Intervalle `[start,end)` intern; Adapter übersetzt zur nachgewiesenen inklusiven/exklusiven API-Semantik (Render MarkOut/Clip-Ranges einzeln testen). FPS/Drop-Frame/Starttimecode niemals raten. Readback tatsächlicher Start/Dauer/Ende nach Platzierung. Bei fixer Standbilddauer bestätigten Nested-Timeline-/Trim-Weg einsetzen, nicht still falsch schneiden.

T-TIME: 24/30 fps, Standbilder 1/2/5/7 s, Nested-Spannen, volle Audioquelle und Ausschnitt, Musikmarker auf Beats, Überblendungsdauer und Endframe; FHD/Hochformat mit richtiger Master-FPS; Abweichung maximal ein Frame nur wo Profil das ausdrücklich erlaubt, ansonsten framegenau. Keine ungewollte Stille/schwarze Lücke, A/V-Ende kontrolliert. Historischen 21-s-Test 24 fps als Referenz behalten, nicht mit 30-fps-Produktionsmaster verwechseln.

## 9. P04–P07: Die tatsächliche Videoproduktionsstätte

### 9.1 Auftragsarten und Produktionsrezepte

Erster Standard: selbst produzierte, intern freigegebene APORIA-Musik → cinematisches Musikvideo (zunächst kurzer Test, danach vollständiger Song). Weitere Profile: atmosphärische Natur/Spezies, Weltraum, düsterer Trailer, ruhige emotionale Szene, rhythmische Performance, reine Visualizer, Shorts/Hochformat, Produktpräsentation. Profile kombinieren Dramaturgie, Medienkategorien, Zeitregeln, Kamerakurven, Effektgrenzen, Framing, Farbwelt, Titel/Logo, Reuse und Export. Kein Effekte-Zwang: Partikel/Parallax/Tracking nur wenn gestalterisch sinnvoll. Historische Controller-/Profilparameter werden aus Masterplan §§8/11/16/17 übernommen und gegen aktuelle Runtime getestet.

Produktions-DAG (Referenz): Song-ID → Analyse/Lyrics-/Dossierbezug → Regiebrief → Medienkandidaten → Storyboard → Schnittplan → Framing/Controllerparameter → Timeline/Staging → bei Bedarf vorberechnete Szene → finale Timeline → Render → unabhängige QA → Registry und Vorschau → Bewertung/Lernfall.

### 9.2 Materialauswahl, Songverständnis und Schnitt

- Bestehende APORIA-Bildbibliothek und kategorisierte Resolve-Bins nutzen. 11.708 verknüpfte Bilder, 8.194 sortiert, 3.514 in Aussortierung laut bisherigem Teststand; keine Qualitätsgarantie der Klassifikation. Originale nicht kopieren/verschieben. Quarantäne standardmäßig nicht auswählen.
- Registry: Planet/Spezies/Motiv, technische Eigenschaften, Rechte, Tags, Quelle, Revision, Vorschaubild, Qualität, Nutzungshistorie. Bildnamen nur Hinweis. Dossier/Story berücksichtigen; falsche Spezies oder unpassende Bildinhalte vermeiden. Vision-Modell nach lokalem Test, nur relevante Thumbnails/Kontaktbögen laden, nicht alle Originale gleichzeitig.
- Vorhandene Musik-API `/analyse` laut V0.3 mit BPM, Beats, Taktanfängen und LUFS prüfen. Ergänzen: Onsets, Phrasen, Abschnitte, Drops/Höhepunkte, Energieverlauf, Lyrics-/Stimmungsbezug und Konfidenz. Instrumentale oder unregelmäßige Musik braucht nicht zwingend beatgenauen Schnitt. Niedrige Konfidenz → konservativer manueller Profilrhythmus, kein erfundener Beat.
- Regisseur schreibt Szene mit `scene_id`, Zielwirkung, Abschnitt, Asset-ID/Revision, `[start,end)`, Übergang/Overlap, Fokus/SafeArea, Controllerparametern und Reuse-Referenzen. Validator prüft vollständige zeitliche Abdeckung, Überlappungen, Zielauflösung/FPS, verfügbare und zulässige Assets, Parameterranges, Audio-Ende, Budget. OTIO/FCPXML optional für Grobschnitt; getestete Lua-Append-/Nesting-Wege bleiben verfügbar. Keine Annahme, dass Import alle Fusion-/Transition-/CustomData-Informationen erhält.
- Framing: 16:9/9:16 unterschiedliche Safe Areas, Motivfokus, Fit/Fill/Contain nach Profil, kein Strecken; ungewollte schwarze Ränder/zu kleine 3D-Ebene erkennen. Titel lesbar, Kamerageschwindigkeit passend zur Musik, visuelle Variabilität ohne Effektreizüberflutung. Historischer Demo-Framingfehler F18 als Regression.

### 9.3 Medienpool und vorhandene Masterstruktur schützen

Projekt `NEXUS_VIDEO_FOUNDATION_V1`, MediaPool `NEXUS_VIDEO_FOUNDATION` und bestehende Ordner (Masterplan §5.1): `00_MASTER_TIMELINES`, `01_BILDER`, `02_PHONOTHEK`, `03_TITEL`, `04_HINTERGRUENDE`, `05_VIDEOMATERIAL` (inkl. `00_NEXUS_TESTRENDER`, `01_VORBERECHNETE_MODULE`, `02_TRANSPARENTE_MODULE`), `06_KAMERABEWEGUNGEN`, `07_TRANSITIONS`, `08_PARTIKEL`, `09_LICHTEFFEKTE`, `10_VISUALIZER`, `11_OVERLAYS`, `12_INTROS`, `13_OUTROS`, `14_LOGOS`, `15_TEST_TIMELINES`, `16_PRODUCTION_TIMELINES`, `99_APORIA_Aussortiert`. Vorhandene fünf Masterformate 1920×1080, 3840×2160, 1080×1920, 2160×3840, 1080×1080 jeweils 30 fps (tatsächliche Namen/Settings aus Projekt lesen), unverändert. Spurvertrag und Medienklassifikation gemäß Masterplan §5.3/§6. Testprojekt `NEXUS_DEV_SANDBOX` und ggf. `NEXUS_BRIDGE` nach Zustimmung, Produktionsarbeit in geprüfter Kopie/Staging. Kein erneuter Massenimport, erst Registry-/Bin-Abgleich.

### 9.4 Freistellung, Tracking und wiederverwendbare Module (P06 eigenständig)

Bereits bestätigt: geometrische Masken, SoftEdge, Polygonkonturen/Keyframes, Point Tracking über klassische Tracker-Daten, Planar Tracking mit Matrix-Transfer, unabhängige Nachjustierung, Alpha-Export/-Reuse. Der bisherige manuell angenäherte Pflanzen-Cutout war qualitativ unzureichend; keine automatische Objekterkennung behaupten. Ziel: einzelne Pflanzen/Figuren/Tiere/Gegenstände mit korrekten Konturen und weichen Kanten aus Bild oder Video gewinnen, editierbare Rohmaske/Tracking separat speichern, auf andere Hintergründe setzen und als Alpha-Asset wiederverwenden.

P06: kostenlose lokale Segmentierungs-/Matting-Kandidaten inventarisieren und Lizenz/HW/Qualität prüfen; Referenz-Pflanze (feine Blätter, Hintergrundreste) und bewegte Figur (Verdeckung, Konturänderung, Haare/Fell/Kleidung) als kleiner Testkorpus; bei Bedarf manuell definierter Prompt/ROI. Maske pro Frame zeitlich konsistent, mehrere Konturen/Aussparungen, richtungsabhängige Gradienten falls erforderlich, Fehlstellen-/Drift-Erkennung, Tracking und Korrektur getrennt. Tracking-Matrizen/Point-Koordinaten mit Zeitbasis und Quellhash registrieren; Änderungen der Zielszene dürfen Rohtracking nicht zerstören. Alpha-Farb-/Premultiply-Kanten und Lichtanpassung prüfen; Export als unterstütztes hochwertiges Alpha-Format und Wiederimport auf mindestens zwei unterschiedlich helle Zielhintergründe. Automatische Masken-Pixel-/Konturprüfung mit Referenzmaske (wo vorhanden), visuelle Prüfung sonst. P06 sperrt nur entsprechende Profile, nicht den einfachen P07-Musikvideo-Slice.

### 9.5 Rendern, Vorberechnung, Wiedereinbindung

- Native Presets sind Hilfen; NEXUS-Profil bleibt SSOT. Im Test wurde Render-Modus beim Laden nicht wiederhergestellt, deshalb Modus/Codec/Format/FPS/Audio/Alpha/Bereich explizit setzen und auslesbare Felder prüfen, übrige am fertigen Export validieren. `StartRendering({id},false)` nicht als Garantie für dialogfreie Auftragserstellung interpretieren; Queue-/Kontext-/Dialogtests erforderlich.
- Eindeutiger Dateiname mit Asset-/Job-/Revision und Attempt-Staging; Pfad reservieren und vorhandene Dateien/Jobs prüfen. Native Job-ID und Zielpfad dauerhaft speichern. Bei bestehendem gültigem Ergebnis Reuse; bei veränderten Eingaben neue Revision. Keine fremden Renderaufträge ändern/löschen.
- Ausgabe zunächst intern: H.264/AAC MP4 für Standard, DNxHR HQX 10-Bit MOV als hochwertiges Zwischenmodul, DNxHR 444 mit geprüftem Alpha für transparente Elemente (bisher lokal getestet). H.265/andere Formate, PNG/EXR etc. nur nach Capability-/Dateitest. Kein Studio-exklusiver Codec voraussetzen.
- Komplexe Szenen, Partikel, 3D, Simulationen nach Kosten-/Reuse-Profil vorberechnen; einfache Effekte live. Render-Cache/Proxy als zusätzliche Werkzeuge, nicht mit registrierten Zwischenmodulen verwechseln. Editierbare Originale erhalten. Native Complete → Dateiexistenz, Stabilität, Decode/ffprobe/QA → Registry/MediaPool-Import ohne Duplikat → Verwendung in neuer Timeline über Asset-ID.
- Rendering/Tracking asynchron starten, Rückmeldung und Lock erhalten, unabhängige CPU-/Planungsarbeiten weiter. Native Aufrufe, die selbst blockieren, separat klassifizieren; kein Versprechen asynchroner Bedienbarkeit ohne Test.

## 10. OpenWebUI: Agenten, Tools, Bedienoberfläche und Serienbetrieb

### 10.1 Integration als echter Tool- und Worker-Workflow

V0.3 sieht FastAPI-Video-API auf Port 8780 neben Musik-API 8770 vor. Das ist ein Kandidat, keine installierte Funktion. Vorhandene Ports, Auth, Docker/Host-Topologie und Start-/Stop-Mechanismus prüfen; vorhandenen gemeinsamen Toolserver erweitern, falls dieser bereits passend ist, oder separaten Video-Service mit demselben NEXUS-Backend betreiben. OpenWebUI unterstützt laut offizieller Dokumentation OpenAPI-Toolserver; lokale Version und Function Calling mit dem gewählten Modell nachweisen. Kein MCP/mcpo nötig, wenn die OpenAPI-Integration funktioniert. Keine unnötigen Admin-Python-Funktionen mit Vollzugriff. Server authentifiziert Toolaufrufe und erzwingt Rechte unabhängig vom UI-Filter und LLM-Prompt. Loopback oder ausdrücklich zugelassenes isoliertes Container-Netz; keine offene LAN-/Internet-API. Auth wie bestehendes Musik-API-Muster nur nach Prüfung; Secrets im sicheren Host-Store, nicht in Modellkontext/Logs.

| Öffentliche logische Aktion | Akteur / Wirkung |
|---|---|
| org.overview, org.capabilities | Eigentümer/Leitung: Status der Abteilungen und freigegebene Fähigkeiten |
| video.submit / video.batch.submit | Produktionsleiter bzw. autorisierte UI: validiert und reiht WorkOrder(s) ein; Antwort Job-ID |
| video.status / video.events | Status/Belege/Timeline-/Renderinformationen für berechtigte Rolle; paginiert |
| video.assets.search, video.plan.validate | Fachrollen: zugelassene Medien/Parameter/Sollprüfung |
| video.resume / video.cancel | berechtigte UI/Scheduler: Recovery oder Abbruchanforderung, keine unkontrollierte Gewaltbeendigung |
| video.validate / video.rate | QA oder Nutzer: neuer Prüfauftrag bzw. gekennzeichnete Bewertung |
| learning.cases / learning.candidate.propose / learning.status | Lehrer/F&E: Kandidaten workflow, keine freie Ausführung |
| learning.review | unabhängige Prüfer/Policy: Prüfnachweis, keine Selbstfreigabe |
| video.release | nur autorisierte Leitung/Eigentümer, Rights-Gate und P09 |
| worker.step.execute / native.render.submit / native.render.poll | interne Worker, nicht im allgemeinen Modell-Toolkatalog |

`operationId`, Request/Result-Schemas, Auth, Rollenrechte, Timeouts und Fehlerklassen verbindlich versionieren; tatsächliche URL-/Toolnamen an bestehendes System anpassen. Submit muss nach persistentem Commit sofort Job-ID liefern. Falls UI-Chat abbricht, läuft lokaler Worker weiter; Status über persistente API, Polling oder vorhandenen Ereignisstream. Keine Modell-Warteschleife, die Minuten lang einen Toolcall offen hält. Tool-Ergebnisse dürfen keine neuen Berechtigungen enthalten. Native Lua-/Shell-/Filesystem-Aktionen ausschließlich über interne freigegebene Worker.

### 10.2 UI-Mindestumfang – NEXUS-Unternehmenszentrale

Bestehendes Layout/Panele/Tools inventarisieren, Video an vorhandene Bedienlogik anschließen. Keine komplette OpenWebUI-Neuentwicklung als P01-Voraussetzung. Erste UI kann bestehendes NEXUS-Panel, native Tool-Ansicht und verlinkte lokale Dashboard-Seite nutzen. Ein eigenes Panel/Plugin bzw. Sidecar-UI nur nach Capability-Test, ohne Core-Fork als Pflicht. Oberfläche benutzt denselben API-/DB-Status; keine separate Queue in der UI.

| Ansicht | Inhalt und Aktionen | Abnahme |
|---|---|---|
| Zentrale Übersicht | Abteilungen, aktive Jobs, nächste Aufgaben, blockierte Entscheidungen, Ressourcen | Ist-Daten, keine erfundenen Agentenaktivitäten |
| Video-Auftrag | Song/Serie/Filter, Kreativ-/Export-/Formatprofil, Test/Produktion, Reuse, gewünschte Stückzahl, Policy | ein normaler Chat-/Panelauftrag erzeugt persistenten Job |
| Live-Produktion | DAG, Rolle/Agent, Fortschritt, Native Job-ID, Statusalter, Checkpoint, Fehler, nächster Step | Chat schließen und wieder öffnen; korrekter Zustand bleibt |
| Medienbibliothek | Suchfilter, Vorschaubild, Planet/Spezies, Alpha/Module, Version/Rechte/Bewertung, Herkunft | referenzierte statt duplizierte Medien, sichere Preview |
| Qualitätsprüfung | Video-/Kontaktbogen-Vorschau, technischer Bericht, kreative Mängel, Rechte, Vergleich, Bewertung | technischer und kreativer Status separat sichtbar; Nutzerfeedback persistent |
| Agenten & Akademie | Rollen, Fähigkeiten, Kompetenzstufe, Skills, Lehrer, aktuelle Aufgaben, Prüfstatus | echte Kompetenz-/Ausführungsbelege statt dekorative Liste |
| Lernen/F&E | Fehlerbuch, Lernfall, Kandidaten, Vergleich/Baseline, Testergebnis, Freigabestatus, Rollback | Kandidat und aktive Version unterscheidbar |
| Ressourcen/Betrieb | GPU/VRAM/RAM/CPU/Disk, Modelle, Lock, Queue, Defer-Gründe, kontrollierter Pause/Stop | keine falsche Freigabe bei Render, sichere Statusalter-Anzeige |
| Portfolio/Berichte | fertige Videos/Songs, Abteilung, Durchlaufzeit, Reuse, Fehler-/Qualitätsstatistik | aus Registry/Journal berechnet, keine neuen Schattenstatistiken |

Minimum P07: Auftragsdialog, persistente Queue/Live-Status, Ergebnisvorschau, Qualitätsbericht, Bewertung, kontrollierter Stop/Resume und klare Blocker. P08/G03: Organisation, Lern-/Akademieansicht, Seriensteuerung und aussagekräftige Statistiken. UI-Abnahme zusätzlich zur reinen OpenAPI-Toolverbindung. Der Eigentümer soll Produktionsprofile und Ziele festlegen können, ohne Lua-Parameter zu lernen.

### 10.3 Autonomer Serienbetrieb (P08)

Einmal freigegebene Serienpolicy definiert Songfilter, Stückzahl/Zeitraum, Formate, Stilprofile, erlaubte Ressourcen, Reuse, Qualitätsgrenzen und interne Ausgabe. Scheduler übernimmt nächste geeignete Songrevision selbstständig, kein Bestätigungsdialog nach jedem Lied. Job-Duplikate vermeiden; manuelle Stop-/Pause- und Ausnahmeliste. Bei blockiertem Job andere unabhängige Jobs fortführen. Dauerhafte Queue/Worker müssen bei Neustart wieder aufnehmen. Keine automatische Serienproduktion ohne klare Grenzen (Stückzahl, Speicherquota, Ressourcen-/Kostenbudget), keine unkontrollierte unendliche Schleife. Keine Veröffentlichung als Nebenwirkung der Produktion.

## 11. Ressourcen, Speicher und Cache – gemeinsame Konzern-Dienste

### 11.1 Ressourcenmanager und Betriebsprofile (P03)

Ein Scheduler für Musik, Video und spätere Abteilungen. Die bekannte Zielhardware RTX 4090 und 32 GB RAM ist beim Inventar zu bestätigen, einschließlich Treiber, tatsächlicher VRAM-/RAM-Kapazität, Windows-Auslagerungsdatei, Datenträgertypen und freier Kapazität. Aufträge haben geschätzten und tatsächlich gemessenen Ressourcenbedarf. Acht logische parallele Aufträge bleiben ein Ziel; ein großer GPU-Job kann mehrere Kapazitätseinheiten belegen. Keine künstliche Parallelisierung eines gemeinsam genutzten Resolve-UI-Kontexts.

| Profil (logische Namen) | Verwendung |
|---|---|
| `cpu_light` / `background` | Metadaten, Planung, Journal, kleine Registry-Arbeiten |
| `cpu_heavy` | umfangreiche Analyse/CPU-Verarbeitung, begrenzt |
| `gpu_light` / `gpu_heavy` | Vision, lokale Modelle, KI-Bild/Audio, nach gemessenem Speicherbedarf |
| `gpu_exclusive` | besonders große Jobs; bestehendes `gpu_exklusiv`-Profil als Ausgangspunkt |
| `resolve_read` / `resolve_write` | geprüfte Statusabfragen bzw. exklusive UI-/Projektmutation |
| `resolve_render` / `resolve_tracking` | native Berechnung, Instanz und Gerätebudget reservieren |
| `disk_heavy` | große Intermediate-/Cache-Dateien und Exporte |

Die geplanten Profile sind Kombinationen von Ressourcenanforderungen, keine zweite Queue. Erfasse CPU/RAM, GPU/VRAM (z. B. vorhandene NVIDIA-Tools), I/O, freien Speicher pro physischem Datenträger, Prozess-/Modellzustände, Resolve-Cache und temporäre Daten, Pagefile-Wachstum. Warnung bei zunehmender Speicherkonkurrenz, keine Löschung der Auslagerungsdatei oder Systemcaches als automatische Maßnahme. Messwerte mit Zeitstempel und Qualität der Messung. Unbekannte Kapazität nicht als frei behandeln. Prioritäten, Aging und Fairness zwischen Musik/Video, keine dauerhafte Verdrängung kleiner Jobs. Messung von Last und reservierter Kapazität trennen; Belegung durch manuelle Prozesse mitberücksichtigen.

Speicherprognose: für komprimierten Export ungefähr `bitrate_bits_s * duration_s / 8` plus Audio/Overhead, Sicherheitsfaktor (Startkandidat 1,2), Zwischenmodule, vorhandene Reservationen und erwarteter Cache. Für DNxHR/Sequenzen anhand Auflösung/FPS/Codec und realer Testgröße statt H.264-Schätzung rechnen. Mindestreserve und Cache-Quota pro physischem Datenträger konfigurieren; bei mehreren Roots auf F: Kapazität gemeinsam bilanzieren. Vorschlag 50 GB Reserve für große Video-Work-Volumes, 6 GB RAM/1 GB VRAM als Kandidaten aus V0.3 nur nach Baseline und Nutzerpolicy anpassen, keine starren nachweislosen Grenzwerte. Datenträgertyp und Leseschreibprofil zuerst feststellen; begrenzter Test in genehmigtem Work-Ordner (z. B. bis 256 MB), nicht dauernd Benchmarks während Produktion.

### 11.2 Vorläufige physische Zuordnung – Entscheidung in P00

V0.3 meldet folgende Pfade/Freikapazitäten aus dem lokalen Inventar von Claude Code. Sie wurden bei Erstellung dieses Dokuments nicht auf dem Windows-Rechner unabhängig geprüft. Erneut read-only verifizieren.

| Zweck | Pfad / Vorschlag | Regel |
|---|---|---|
| APORIA-Quellbilder | `D:\Aporia_BauListe\Github\Aporia\Aporia\assets\bilder` | nur lesen, MediaPool-Verweise |
| Musik-Master | `E:\Musik_master` | nur lesen, Lizenz je Asset |
| Alte Testexporte | `D:\Aporia_BauListe` | Referenzen/Relink prüfen, keine automatische Verschiebung |
| NEXUS-Kern | `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\NEXUS` | vorhandene DB/Module wiederverwenden |
| Musikpipeline | `E:\AI Programms\Musik_Pipeline` | vorhandene Integration erhalten |
| Video-Integrationscode | `E:\AI Programms\Davinci_resolve_pipeline` | Kandidat; vorhandene gleichwertige Struktur bevorzugen |
| `VIDEO_MASTER_ROOT` | `F:\Video_master` | Vorschlag, F: laut V0.3 ca. 758 GB frei; Typ/Speed prüfen |
| `WORK_ROOT` | `F:\NEXUS_Video_Work` | Vorschlag; eigener Arbeitsbereich je Job/Attempt |
| P01-Sandbox | `F:\NEXUS_SANDBOX_P01` | Vorschlag, Zustimmung vor Anlegen |
| Resolve Utility-Skripte | `%APPDATA%\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts\Utility` | tatsächlichen Pfad prüfen; nur eigene geprüfte Skripte versioniert installieren |
| Bridge-Mailbox | eigener restriktiver Runtime-/Work-Unterordner je Instanz/Sitzung | unabhängig vom Job; nur Host und autorisierte Bridge |

Keine endgültige Laufwerkswahl nur aufgrund eines freien GB-Werts. C:/D:/E:/F:/G: können physisch anders zugeordnet sein. Resolve-eigene Cache-Clips-Location und Projektbibliothek vor Änderungen feststellen. Keine bestehenden System-/Medienpfade ohne Migrations- und Relink-Plan verändern. Physische Medienroots durch Eigentümer bestätigen, Konfiguration zentral speichern, keine hardcodierten Pfade in Skills oder Produktionsprofilen.

### 11.3 Logische Ordnerstruktur und Datenspeicherung

Masterplan §§12.2–12.6 maßgeblich; folgende Struktur zeigt die Umsetzung. Bestehende Ordner gleichwertig übernehmen, keine zweite Bibliothek neben dem Master.

```text
VIDEO_MASTER_ROOT/
├── 00_Test_Renderings/
├── 01_Fertige_Videos/
├── 02_Vorberechnete_Szenen/
├── 03_Kamerabewegungen/
├── 04_Hintergruende/
├── 05_Partikel/
├── 06_Lichteffekte/
├── 07_Uebergaenge/
├── 08_Overlays/
├── 09_Intros/
├── 10_Outros/
├── 11_Visualizer/
├── 12_Titelanimationen/
├── 13_Logoanimationen/
├── 14_Transparente_Videos/
├── 15_Zwischenrenderings/
├── 16_Proxy_Medien/
├── 17_Render_Cache/         # nur nach bestätigter Cache-Location / Policy
├── 18_Render_Protokolle/
└── 99_Quarantaene/

WORK_ROOT/<job_id>/<attempt_id>/
├── input.json
├── analysis.json
├── scene_plan.json
├── checkpoints/
├── logs/
├── render_stage/
├── validation.json
└── result.json

INTEGRATION_ROOT/
├── docs/ contracts/ registry/ adapters/
├── lua/{runtime,core,modules,tests}/
├── controllers/ profiles/{production,render,creative,resources}/
├── skills/ validation/ migrations/ journal/
└── releases/               # geprüfte Runtime- und Modulversionen
```

Organisations-, Lern-, Rollen- und Policy-Daten logisch im vorhandenen NEXUS-Kern verwalten; falls entsprechende Verzeichnisse fehlen, nach P00 eine zentrale Ablage für `org`, `learning`, `policies`, `evidence` und `tests` bestimmen. Nicht unter jeder Produktionsstätte eine unabhängige Schule, DB und Queue anlegen. Registry und DB sind maßgeblich, JSON/Markdown dienen Schema, Manifest, Wissenspaket, Austausch und prüfbarem Export. Große Medien/Cache nicht in Git; keine Secrets, unbereinigten Fremdpfade oder personenbezogenen Debugdaten in veröffentlichte Repos.

### 11.4 AssetRegistry, Versionen und Lebenszyklus

Jedes Original bekommt stabile Asset-ID und Revision; jedes erzeugte Artefakt neue ID/Revision mit Herkunft, SHA-256, canonical path, Typ, technischen Eigenschaften, Zeitbasis, Rechte-, Qualitätsstatus, Quell-IDs/Hashes, Modulen, Profilen, Generatorversion, Native IDs (wo verfügbar), Parent-Job, Verwendung und Retention. Logische Kategorien/Tags statt physischer Kopien für jede Kategorie. Pfad oder sichtbarer Name allein ist keine Asset-ID. Originalhash bei Aufnahme/Änderungsverdacht verifizieren; für wichtige Reuse-/Releaseentscheidungen Inhaltsintegrität prüfen. Staging-Datei vollständig prüfen, dann atomar auf demselben Volume veröffentlichen (volumeübergreifend sichere Copy-Verify-Commit-Strategie), erst danach Registry-Status aktiv setzen; fehlende DB-/Dateiänderungen über Recovery abgleichen. Partial-Dateien nie freigeben. Versionsnamensschema gemäß Masterplan §12.5; keine ungewollte Überschreibung oder unregistrierte Medienverschiebung.

Lebenszyklus: `STAGED` → `TECH_VALIDATED` → `REVIEW_PENDING` → `RELEASED_FOR_INTERNAL_REUSE` (falls zugelassen) bzw. separates Rechte-/öffentliches Release-Gate. `STALE`, `QUARANTINED`, `MISSING`, `REJECTED` bleiben differenziert. Freigegebene Bibliotheksmodule, Originale, aktive Job-Artefakte, referenzierte Zwischenmodule und Belege nie automatisch löschen. Cache-Quoten nur eigene regenerierbare, unreferenzierte Cache-Dateien nach überprüfter Ablauf-/Retention-Policy bereinigen; kein beliebiger `rm -r` und keine fremden Resolve-Caches. Erst Vorschau/Journal und bei genehmigter Policy tatsächliche Bereinigung. Verwaiste Dateien melden; sichere Reconcile- und Relink-Tests.

### 11.5 Abhängigkeiten, Fingerprints und gezielte Invalidierung

Gerichtete Artefakt-/Parameterabhängigkeiten in vorhandener DB: Quellmedium → Analyse/Segmentierung/Rohtracking → Szenenplan/Controller-Instanz → Integration/Zwischenmodul → Timeline → Render → technische QA → kreative/rechtliche QA. Nicht jeder Knoten hat alle Vorgänger; explizite Kanten gemäß tatsächlicher Nutzung. Fingerprint je Schritt aus Modul-/Schema-/Controller-/Profilversion, kanonischen Parametern, Eingangsrevisionen/Hashes, relevanter Laufzeit-/Resolve-/Modellrevision, Seed, Fonts/LUTs/anderen tatsächlichen Abhängigkeiten. Keine pauschale Aufnahme irrelevanter Versionsstände, die alles invalidieren. Reuse nur bei gleichem Fingerprint, existierendem gültigem Artefakt, kompatiblem Kontext und aktueller erforderlicher Freigabe. Unterschied zwischen veraltetem Artefakt und historischen korrekt erzeugten Versionen: alte Version behalten, neue Jobs verwenden neue Revision.

| Test | Änderung | Neu | Reuse |
|---|---|---|---|
| T-DAG-01 | identischer Job | nichts, ggf. Integritätsprüfung | alle gültigen Schritte |
| T-DAG-02 | Kamera-/Controllerparameter Szene 3 | nur betroffene Szene und Nachfolger | andere Szenen, Rohtracking |
| T-DAG-03 | Quellbild geändert | abhängige Segmentierung/Rohtracking/Szene und Nachfolger | unabhängige Assets |
| T-DAG-04 | neuer Song | Analyse, Zeitplan, zeitabhängige Szenen, Timeline, Export/QA | zeitunabhängige Module |
| T-DAG-05 | nur Exportcodec/-bitrate | Export/QA | Timeline, Szenen |
| T-DAG-06 | Datei fehlt/korrupt | gezielte Regeneration nach Reconcile | nicht betroffene Schritte |
| T-DAG-07 | Trackingparameter geändert | Rohtracking und Nachfolger | unabhängige Segmentierung/Quellen |
| T-DAG-08 | nur Tracking-Korrektur | Korrektur/Integration und Nachfolger | Rohtracking |
| T-DAG-09 | QA-Regel/-Modul verbessert | relevante QA erneut | unveränderte Renderdatei |
| T-DAG-10 | Bewertung geändert | zukünftige Auswahlrevision | abgeschlossene Produktion |
| T-DAG-11 | Font/LUT/Seed/Modell geändert | nur tatsächliche abhängige Generierungs-/Gestaltungsschritte | unabhängige Stufen |
| T-DAG-12 | Zielauflösung/FPS geändert | Timebase/Framing und abhängige Module/Export | formatunabhängige Quellen/Rohdaten |

Performance-Abnahme T-PERF: gleiche repräsentative Szene (z. B. 3D+Parallax oder Partikel), gleiche Ausgabeparameter; Live, Render-Cache und hochwertig vorberechnetes Modul getrennt messen. Warm-/Cold-Cache, mindestens mehrere vergleichbare Läufe, Peak RAM/VRAM, Render-/Walltime, Diskverbrauch, Reuse-Zeit und technische/visuelle Gleichwertigkeit. Keine pauschale Behauptung bestimmter FPS-Ersparnis. Entscheidung anhand Anzahl erwarteter Wiederverwendungen und Qualitätsanforderung, nicht Cache pauschal aktivieren. Vorberechnung kann bei einmaliger Nutzung teurer sein.

## 12. Qualitätsmanagement, Veröffentlichungsgrenze und Reporting

### 12.1 Unabhängige technische QA (P04)

Vorhandenes `qualitaet.video_pruefen` und QV01–07 laut V0.3 prüfen und erweitern; keine doppelte Validator-Pipeline. Masterplan §18.1 verbindlich. Technische Abnahme nutzt ffprobe/FFmpeg oder bereits bewährte Werkzeuge, ohne Native Complete als Dateiprüfung zu verwechseln.

| Prüfgruppe | Soll-Nachweis |
|---|---|
| Identität/Datei | erwarteter reservierter Pfad, Existenz, stabil/komplett, Dateihash, keine Verwechslung |
| Struktur | Container, Video-/Audiostreams, Codec, Auflösung, FPS/Timebase, erwartete Dauer/Framezahl |
| Decode | vollständiger Decode ohne unerwartete Fehler/fehlende Frames, keine ungewollten schwarzen Bereiche |
| Audio | gewünschter Stream, Dauer, Lautheit/True Peak gemäß Profil, keine unerwünschte Stille/Clipping, A/V-Synchronität |
| Alpha | echte Transparenz einschließlich Testüberlagerung/Alpha-Pixelprüfung, keine schwarzen Farbsäume; nur bei Alpha-Profil |
| Schnitt/Framing | keine unerwünschten Lücken, Streckung, falscher Ausschnitt oder kleine 3D-Fläche, erwartete Text-Safe-Area |
| Wiederverwendung | Datei/Graph/Profil kompatibel, editierbare Ursprungsdaten erhalten, Registry/Media-ID und Import ohne Duplikat |

Blackdetect, Silence- und Loudness-Schwellen pro Profil; beabsichtigte Fade-Bereiche nicht automatisch als Fehler werten. Codec-/Pixelprüfung allein ersetzt keine visuelle Prüfung. Fehlerhafte Datei als `QUARANTINED`/Mangel registrieren, ggf. nur den betroffenen Schritt reparieren. QA-Status nicht als Jobstatus der nativen Berechnung missbrauchen.

### 12.2 Kreative und semantische Prüfung

Kreativprüfer erhält Auftrag, Songabschnitte, Storyboard, Asset-/Dossierbezug, Kontaktbogen/Videoausschnitte und Timingdaten. Bewertet dramaturgische Entwicklung, Motivtreue, abwechslungsreiche Bildwahl, Musikbezug, Bildqualität, Lesbarkeit, Schnittfluss, Farb-/Lichtkonsistenz, gezielte statt willkürlicher Effekte. Prüfer sieht auch problematische Frames, nicht nur schöne ausgewählte Vorschaubilder. Bei Unsicherheit oder unzureichendem Vision-Modell `HUMAN_REVIEW_REQUIRED`; kein automatischer kreativer Erfolg ohne passende Belege. Reparaturplan mit exaktem Scene-ID/Timecode/Mangel/empfohlener Änderung, maximal begrenzte Iterationen. Der ausführende Regisseur/Operator kann seine eigene Arbeit nicht als endgültig freigegeben markieren.

### 12.3 Rechte, Veröffentlichung und wirtschaftliche Verwertung (P09)

Song-, Bild-, Dossier-, Schrift-, Stock- und Effekt-Lizenz/Quelle separat erfassen. Historischer Song aus Musik-Master war nur technischer Test, nicht automatisch zur Veröffentlichung berechtigt. Eigenproduktion ebenfalls auf verwendete Samples, Stimmen, Modell-/Asset-Lizenzen prüfen. Stufen `TECH_VALIDATED`, `CREATIVE_APPROVED`, `RIGHTS_CLEARED`, `RELEASE_APPROVED` unabhängig. Rechte-/Sicherheitsgate hart, niemals mit Rating verrechnen. Veröffentlichung erst nach expliziter Freigabe oder später separat genehmigter Release-Policy; unbekannte Rechte → gesperrt. Kein ungefragtes Hochladen auf YouTube/Website, keine Käufe, keine künstliche Reichweiten-/Streaming-Manipulation. P09 liefert fertiges Veröffentlichungspaket (Video/Audio, Metadaten, Titel/Beschreibung, Cover-/Vorschau, Rechtebericht, Profil), nicht automatisch einen veröffentlichten Beitrag.

### 12.4 Konzernkennzahlen und Verbesserungsberichte

Aus bestehenden Registry/Job-/Lernjournalen ableiten: Durchlaufzeit je Job/Abteilung, Queue-Wartezeit, technische Erstabnahme, kreative Bewertung, Retry-/Fehlerrate je Modulversion, Reuse-/Cache-Treffer, Peakressourcen und Diskverbrauch, Lernkandidaten (angenommen/abgelehnt/revertiert), Kompetenznachweise, freigegebene vs. blockierte Artefakte. Keine rein quantitätsbasierte Belohnung. Baseline zuerst erfassen, Zielwerte später festlegen. Wochen-/Produktionsberichte sind aus realen Daten zu erzeugen, nicht aus Agenten-Selbstauskünften. Wirtschaftliches Controlling zunächst intern (Produktionszeit, Aufwand, tatsächlich freigegebene Ausgaben); externe Vermarktung P09 separat.

## 13. Sicherheit und Wiederanlauf der gesamten Organisation

- Produktions-, Entwicklungs- und Testmodus werden serverseitig getrennt; projekt-/datei-/toolgebundene Rechte und getrennte Write-Roots. Ein Resolve-Sandbox-Projekt ist keine echte OS-Sandbox. Keine beliebige Codeausführung auf Produktionshost unter dem Vorwand des Lernens.
- Tool-Scope nach authentifizierter Rolle und Job; Agenten erhalten nur benötigte Daten. Rollen-/Kompetenzänderungen sind auditierbar, keine Selbstbeförderung. Prompt Injection durch Medien-/Dokumentinhalte und fremde Skilltexte testen.
- Backups vor Schema-/Runtime-/Konfigurationsänderungen; Restore in Testumgebung tatsächlich durchführen. Versions-/Manifest-Hashes, signierte oder vertrauenswürdig verwaltete Releases je bestehender Infrastruktur; keine produktive Mutation durch Kandidatenagenten.
- Programm-/Worker-Lifecycle in zentralem Service-Manager (vorhandenen Autostart/Autostopp prüfen); kein eigener unkoordinierter Dienst pro Rolle. Nach Ausfall offene Jobs, Artefakte und Locks reconciliieren. Bei nicht erreichbarer Anwendung `BLOCKED/DEFERRED`, nicht Erfolg simulieren.
- Kontrollierter Pause/Stop auf drei Ebenen: neuer Job gesperrt, laufende Schritte abgeschlossen/gezielt abgebrochen, Dienst/Anwendung nur bei sicherem Zustand beenden. Musikpipeline und manuelle Nutzerprogramme nicht ungefragt stoppen.
- API nur autorisiert lokal/isoliert, Secrets nicht in Chat/Logs, minimale Logs und Retention. Kein externer Zugriff oder Cloud-Transfer ohne entsprechende Policy. Regelverletzungen als echte Sicherheits-/Qualitätsfälle behandeln, nicht durch hohen Nutzen wegwägen.
- Sicherer Betriebsmodus als Fallback: nur read-only Status und unabhängig planbare Steps; manuelle Bridge klar als Teilautonomie anzeigen. Bei Upgrade von Resolve/OpenWebUI/Python/FFmpeg/Modell/Treiber die betroffenen Capability-/Regressionstests wiederholen; bis dahin alte Freigabe nicht ungeprüft übertragen.

## 14. Verbindlicher Test- und Abnahmekatalog

Historische Einzeltests bleiben in Masterplan V2.0 §10 und Register V1.2. Nicht alle manuell wiederholen. Überführe sie in Regression-Fixtures; fehlende Einzelbelege kennzeichnen. Jeder neue Test: ID, Umgebung/Version, Mode, Eingaben, erwartetes Ergebnis, tatsächlicher Wert, Zeit, Beleg, Nebenwirkung, Cleanup/Rollback, Status, unabhängiger Prüfer. Keine produktiven Daten in P01-Tests. Kritische Fehler blockieren das zugehörige Gate; andere unabhängige Aufgaben weiter.

### 14.1 P00/G00 Inventar und Schutz

| Test-ID | Abnahme |
|---|---|
| T-INV-01 | Inventar vorhandener NEXUS-Dateien/DB-Schemata/Tools/Rollen/Schule/Skills/Scheduler/UI und Resolve-/FFmpeg-/Python-/Ollama-Versionen; Git/Backup/Start-/Stop-Pfade; keine Mutation |
| T-INV-02 | fünf Master-Timelines, Settings, Spur-/Binvertrag und 11.708 Medienstand read-only erfassen; historische Artefakte/Fundorte und Abweichungen dokumentieren |
| T-INV-03 | Quell-/Work-/Master-/Cache-Roots, Datenträgertypen und realer freier Speicher; Eigentümerentscheidung; keine neue redundante Bibliothek |
| T-INV-04 | DB-/Runtime-/Musikpipeline-Backup und Restore-Konzept; Migration nur auf Kopie verifizieren |
| T-ORG-01 | alle bestehenden Rollen/Abteilungen/Services auf SSOT mappen, keine doppelten Agentenidentitäten |

### 14.2 P01-A: Kanal-Machbarkeit (zuerst minimal, anschließend Belastung)

| Test-ID | Abnahme |
|---|---|
| T-CAP-01 | Utility-Skript startet in Sandbox und liefert sichtbaren eindeutigen Beleg, z. B. Testmarker/-bin |
| T-CAP-02 | Globals/BMD/Fusion-Funktionsinventar Menü-Host vs. Konsole; Unterschiede dokumentieren |
| T-CAP-03 | Verfügbarkeit/Persistenz `SetPrefs`, `SavePrefs`, `SetData`, `loadfile` getrennt; Fremdberichte lokal bestätigen/widerlegen |
| T-CAP-04 | kurzer Polling-/Lifecycle-Test (bis 60 s); UI bedienbar, Stop zuverlässig, Latenz/Last messbar |
| T-IN-01 | geordnete Ordnerstücke 100 B, 2 KB, bis zur gemessenen Kanalgrenze inkl. UTF-8/Umlauten; bytegenau, fehlende/doppelte/falsche Stücke abgelehnt |
| T-IN-02 | sichere verzögerte Bereinigung eigener Auftragsordner; Editorwechsel/Reconcile ohne Absturz (bekannten Absturz nicht absichtlich auf Produktivprojekt provozieren) |
| T-SD-01 | `fu:SetData` Menü-Host/Konsole; Live-Antwort während Resolve läuft, 20 Wiederholungen ohne Verlust; tatsächliche Latenz protokolliert |
| T-SD-02 | Rückgabepayloads 1/16/64 KB hex bzw. schrittweise sichere Größenserie; Grenzen und Prefs-Integrität prüfen; bei Fehler abbrechen und Limit reduzieren |
| T-SD-03 | Teil-Lesezustand, Integritäts-/Endmarker-/ID-Prüfung, Wiederholung; nach erfolgreichem Kleinsttest längerer 300-Roundtrip-Soak ohne hängende Anfragen als vorgeschlagener Abnahmewert |
| T-SD-04 | sauberer Neustart, alte Session-/Antwortwerte ignoriert |
| T-CH-SIG | Signalflag wird erkannt, gemessene Polling-/CPU-/Disk-Last akzeptabel |
| T-CH-IN-1/2/3 | nur bei Bedarf: Comp-, Schnittdatei-, UI-/Paste-Kandidaten; valide Daten/Unicode, tatsächlicher Input und Nebenwirkungen |
| T-CH-OUT-1/2/3 | nur bei Bedarf: Comp-/Metadaten-/Timeline-Export; Datei entsteht live, vollständige Antwort |
| T-UIA-01..04 | Fenster/PID korrekt; Menüstart; Konsole und Endmarker lesen; falscher Fokus/Modal/DPI/verschobenes Fenster/Clipboard sicher behandeln |
| T-CONSOLE-LIMIT | Byte-Serie aus §7.3, keine Mutation; tatsächliche Obergrenze des verwendeten Transportwegs dokumentieren |

Praktische Stop-Regel: erst kleiner harmloser Test, dann Wiederholungen und Lasttests. Keine komplette Bridge programmieren, wenn die kleinste Rückmeldung schon nicht zuverlässig funktioniert. Bei lokalem Fehlschlag Alternativen testen, Ergebnis BLOCKED_LOCAL oder Teilautonomie mit Beleg. Externe Berichte nicht als bestandene Tests zählen.

### 14.3 P01-B: Roundtrip, Autonomie und Negativtests (hartes Gate)

| Test-ID | Erwartung |
|---|---|
| T-RT-01 | ping mit korrekter Sitzungs-/Korrelations-ID und Endmarker |
| T-RT-02 | Version/Projekt/Seite als Readback, tatsächlicher Editorwechsel verifiziert |
| T-RT-03 | isolierten Marker einmal setzen und unabhängig zurücklesen |
| T-RT-04 | falsches Projekt/Timeline/Clip → CTX-Fehler, keine Mutation |
| T-RT-05 | falsche ID/fehlende Endmarke → TRANSPORT_INCOMPLETE, keine blinde Wiederholung |
| T-RT-06 | gleicher Idempotenzschlüssel → kein doppelter Marker |
| T-RT-07 | Render/Tracking/Playback busy → DEFERRED; sicherer Status; fremde Aktion bleibt unangetastet |
| T-RT-08 | unerwarteter Modal-Dialog → sichere Erkennung, Timeout und Reconcile, kein blindes Klicken |
| T-RT-09 | verlorenes ACK und verlorenes Result bei eigener Testmutation → DELIVERY_UNKNOWN/Reconcile, keine Duplikate |
| T-RT-10 | zwei konkurrierende Hosts/Anfragen → Transportlock schützt Antwortzuordnung |
| T-START-01 | Resolve vom Host starten; Bereitschaft durch echte Antwort |
| T-START-02 | kontrollierter Neustart mit offenem Testjob; neue Session, Recovery, keine Duplikate |
| T-START-03 | Bridge nach Neustart ohne manuellen Klick starten; zweiter Start keine Zombie-Sitzung |
| T-START-04 | hängender Test-Worker/Lease abgelaufen → Ressource UNKNOWN bis geprüft; kein unkontrolliertes Kill |
| T-START-05 | kontrolliert speichern/stoppen/schließen; tatsächliches Prozessende, fremde Anwendung bleibt unangetastet |
| T-PLAY-01 | laufende/gestoppte Vorschau in Fusion und relevantem Edit-Kontext unterscheiden oder sichere zulässige Alternative nachweisen |
| T-SEC-01 | Aktion außerhalb Allowlist/Modulversion unbekannt → abgelehnt |
| T-SEC-02 | Liedtitel mit `]]`, Quotes, Script-Text → ausschließlich Daten |
| T-SEC-03 | Pfadtraversal, Junction/UNC außerhalb Root, überschreibbarer Import → abgelehnt |
| T-SEC-04 | Entwicklungsaktion im Produktionsmodus → CTX_MODE_MISMATCH |
| T-SEC-05 | nicht freigegebene Comp mit Script/Expression oder unzulässiger Graph-Struktur → abgelehnt |
| T-SEC-06 | alte Session, falsches Token/Deadline, fremder API-Client → abgelehnt |

**P01 vollständig bestanden:** zulässiger interner/UI-Transport, Roundtrip-T-RT-01..10 dreimal hintereinander als vorgeschlagene Mindestabnahme, T-START-01..05, relevante Playback-/Kontext- und Sicherheitstests, kein Copy/Paste und kein manueller Bridge-Neustart. Kanalgrenzen/Fehlerzustände belegt. Ein erfolgreicher Menü-Klick oder Ping allein ist nur P01-A-Teilerfolg. P01-B darf im Sandbox-Adapter eine minimale persistente Intent-/Result-Schicht für Tests verwenden; produktiver gemeinsamer Job-Scheduler folgt P03. Sicherheitsbasis vor Roundtrip-Mutation implementieren, nicht erst nach dem Gate.

### 14.4 P02–P06: Runtime, Scheduler, Bibliothek, Zeitbasis und Gestaltung

| Test-ID | Erwartung |
|---|---|
| REG-ALL / REG-FUS / REG-TRK / REG-REN / REG-MED | Masterplan §10 und F01–F18 als automatisierte Regression; relevante historische Parameter und Fehler reproduzieren; keine pauschale Freigabe |
| T-RUNTIME-01 | installierte geprüfte Runtime meldet richtige Build-ID, vollständige Modulaktion, Größe/Reload-Grenze; nach Update Rollback der alten Version nachweisbar |
| T-CTRL-01..03 | Controller bleibt nach Neustart, Migration sicher, fehlendes Modul einmal installiert, zweiter Lauf nur Parameter |
| T-TIME-01..06 | Zeitbasisfälle gemäß §8.3, präzise FPS-/Spannen-/Audio-/Overlap-/Master-Abnahme |
| T-JOB-01 | zwei unabhängige Jobs, korrekte Zuständigkeit/Queue |
| T-JOB-02 | Render läuft und unabhängige Analyse läuft weiter |
| T-JOB-03 | verlorene Antwort nach AddRenderJob → Reconcile, kein Doppeljob |
| T-JOB-04 | Neustart mitten im DAG → nur fehlender Step erneut; Lease nicht blind freigeben |
| T-JOB-05 | belegter Writer → DEFERRED, kein unkontrollierter Zugriff |
| T-RES-01..07 | plausible CPU/RAM, GPU/VRAM, Disk, Prognose/Reserve, Cache-Quota, Schutz registrierter Assets, verwaiste Dateien |
| T-DAG-01..12 / T-PERF | Invalidierung und Reuse gemäß §11.5; tatsächlicher Leistungsvergleich |
| T-QA-01 | 10-s-A/V, HQX, Alpha, falsche Dauer/Codec/fehlendes Audio/korruptes Artefakt; korrekte Annahme bzw. Ablehnung |
| T-QA-02 | wiederimportiertes Modul in neuer Timeline, Alpha auf anderem Hintergrund, keine doppelte Registry-Referenz |
| T-QA-03 | technische Prüfung erfolgreich, aber absichtlich schlechte Bildkomposition → kreative Freigabe verweigert |
| T-MUS-01 | echte Musik-API-Analyse und Phrasen-/Beat-Marker, Konfidenz/Fallback, mindestens drei nachvollziehbar passende Schnitte bei geeignetem Song |
| T-KREA-01/02 | horizontales FHD und vertikales FHD, 30 fps Master, gute Bildfüllung und lesbare Titel; unabhängige Bewertung |
| T-SEG-01/02 | Pflanze + bewegte Figur: konturgenauer Alpha-Cutout, Matting, mehrere Masken, Tracking/Correction separat, zwei Zielhintergründe |
| T-SEG-03 | Rohtracking nach Neustart wiederverwenden; Änderung der Korrektur/Integration verändert Rohdaten nicht |

### 14.5 P07: autonomer Vertical Slice (nicht nur Lua-Demo)

Masterplan §20.2 Referenz: 21-sekündiges cinematisches APORIA-Video über Orvaya, vier passende unterschiedliche Bilder, fünf Szenen, eigener eindeutig intern zulässiger Song/Ausschnitt, Kamerafahrten, Titel, Übergänge, vorhandenes hochwertiges 3D-Modul und transparentes Overlay. Effekte nur wenn sinnvoll. Anschließend vollständiger Song als zusätzlicher Praxistest; 16:9/9:16-Profilfälle aus P05. Die frühere manuell gestartete 24-fps-Demo ist Referenz, keine autonome Abnahme.

| ID | Abnahme |
|---|---|
| T-VS-01 | normaler Auftrag im OpenWebUI-Chat oder Panel → persistenter Job, Planer/Fachrollen, kein Nutzer-Copy/Paste |
| T-VS-02 | Material und Analyse korrekt, Song-/Asset-Revisionen und Regie-/Schnittplan gespeichert |
| T-VS-03 | Staging-Timeline korrekt, Masters/Quellen unverändert, passende Dauer, Controller/Reuse statt Neuaufbau |
| T-VS-04 | eindeutiger Native Renderjob, Outputpfad, unabhängige Arbeit läuft; kein unerwarteter Bestätigungsstopp |
| T-VS-05 | vollständiger Decode, Zeitbasis, A/V, visuelle Qualität, Rechte-Teststatus, Asset-ID/Hash und Vorschau |
| T-VS-06 | identischer Wiederholauftrag nutzt gültige Ergebnisse, keine Duplikate; gezielt geänderte Szene wird neu berechnet |
| T-VS-07 | kontrollierter Fehler z. B. ungültiger Renderparameter → eindeutiger Fehler, nur betroffener Schritt repariert |
| T-VS-08 | Chat schließen/OpenWebUI neu verbinden → Jobstatus/Ergebnis korrekt, kein verlorener Auftrag |
| T-VS-09 | Nutzer kann Vorschau bewerten, Fehler sehen, pausieren/fortsetzen; keine Veröffentlichung als Nebenwirkung |

P07 erst freigeben, wenn P01–P05 für Basisscope bestanden sind, keine kritische Sicherheits-/Integritätslücke offen ist und alle neun VS-Nachweise vorliegen. P06 bleibt Voraussetzung für entsprechende Freistellungsprofile, kein Blocker für einfache Musikvideos.

### 14.6 G01/G02/G03 und P08: Organisations- und Lern-Vertical-Slice

| ID | Erwartung |
|---|---|
| T-ORG-02 | Unternehmensauftrag wird der richtigen Abteilung und erlaubten Rolle zugeteilt; inaktive Abteilung/fehlende Kompetenz sauber blockiert |
| T-ORG-03 | Disposition/Operator/Prüfer/Lehrer besitzen getrennte Werkzeuge und können eigene Ausgabe nicht selbst freigeben |
| T-ORG-04 | zwei Abteilungen nutzen denselben Scheduler/Registry; keine zweite DB/Queue, reproduzierbarer Abteilungsbericht |
| T-EVENT-01 | validiertes Musik-Ready-Ereignis → genau ein autorisierter Videoauftrag; doppelte Eventzustellung kein Duplikat |
| T-EVENT-02 | Musikdatei unvollständig, falsche Revision oder fehlende Rechte → kein unzulässiger Video-/Releasejob |
| T-EVENT-03 | Neustart zwischen Songfreigabe und Videoenqueue → Outbox/Reconcile liefert genau einen fachlichen Auftrag |
| T-SER-01 | mindestens drei geeignete Songs in begrenzter Serie, davon ein kontrollierter Fehler; übrige Jobs laufen ohne Einzelbestätigung weiter |
| T-SER-02 | Pause/Stop/Resume, Speicher-/Ressourcenlimit und Musik-GPU-Konflikt korrekt behandelt |
| T-SER-03 | Kapazitätsziel von acht logischen Jobs im kontrollierten Test prüfen; native Resolve-Writes bleiben serialisiert, kein OOM oder falscher Erfolg |
| L01–L07 | Lernabnahme nach §6.6; realer Folgejob nutzt geprüfte Verbesserung und keine Regression |
| T-UI-ORG | zentrale Übersicht, tatsächliche Rollen/Jobs, Akademie/Lernfälle, Vorschauen/Rating und Ressourcen aus persistenter Quelle |

Erste konkrete Lernabnahme: Nutzer bewertet das Orvaya-Video und benennt z. B. zu kleine Bildfläche oder zu hektischen Schnitt. Lehrer erstellt passenden Kandidaten, unabhängiger Prüfer vergleicht Baseline/Kandidat auf Referenz- und Holdout-Fall. Freigegebene Änderung wird nur bei betroffenen Folgeproduktionen angewandt. Zweiter Auftrag zeigt nachvollziehbar bessere Zielkennzahl und protokollierte Skill-/Profilversion. Kein Wiederholen aller Szenen, wenn nur Framing betroffen. Das ist der Nachweis eines selbstlernenden Systems, nicht nur das Vorhandensein einer Bewertungsfunktion.

## 15. Konsolidierte Roadmap – technische Gates und Konzern-Aufbau

Die P00–P09-Nummerierung des Masterplans bleibt. Neue G-Gates sind Organisationslieferungen, keine Ersatz-Gates. Abhängigkeiten bestimmen Umsetzung; P02-Basis wird vor produktivem P03 benötigt, nicht erst danach. Sichere minimale Test-Dispatcher/Journal-Funktionen gehören zu P01, ohne schon einen zweiten Scheduler zu bauen.

| Reihenfolge | Gate / Arbeitspaket | Lieferung | Abhängigkeit / Abnahme | Rückrollweg |
|---|---|---|---|---|
| 1 | P00 + G00 | Inventar, Delta, Root-/Policy-Entscheidungen, Register-/Belegmapping, Organisationsübersicht | read-only; T-INV, T-ORG-01 | keine Mutation |
| 2A | P01-A | minimaler Hin-/Rückkanal, Capability-/Startprüfung, Sicherheitsbasis | P00 freigegebene Sandbox; kleinster Roundtrip zuerst | eigenes Testskript entfernen/archivieren, Sandbox/Testdaten isoliert |
| 2B | G01/G02 Vorbereitung | Organisations-, Rollen-, Lern-/Event-Schemas, bestehende Komponenten mappen, Testfixtures | P00; nur unabhängig/isoliert, keine Produktivmigration vor Gates | Testkopie/Schema-Kandidat zurück |
| 3 | P01-B | austauschbarer Adapter, sicherer Roundtrip, Auto-Start/Stop/Reconnect, Negativtests | P01-A; T-RT, T-START, T-PLAY, T-SEC | Adapter-/Bridge-Version zurück, sichere Teilautonomie |
| 4 | P02-Basis | RuntimeBuilder, Core Context/Timebase/Media/Timeline/Fusion/Controller/Render, Registernachweise | P01-B; relevante Regression und Controller-Neustart | vorige Runtime/Module, Staging |
| 5 | P03 + G01 | vorhandene DB/Scheduler erweitern, Job/DAG/Locks/Recovery, Organisations-/Policy-Register | P02-Basis, getestete DB-Migration; T-JOB/T-RES/T-ORG | konsistentes Backup/Downmigration, Journal erhalten |
| 6 | P02 erweitert / P04 | übrige geprüfte Module, AssetRegistry, unabhängige QA, Cache-Invalidierung | P02/P03; REG, T-DAG/T-QA/T-PERF | Modulversion zurück, Artefakte nicht freigeben |
| 7 | OpenWebUI-Pilot | authentifizierte Video-API, Rollenprofile, Chat → Job → Status, erstes Panel | P01–P03-Basis; Tool-/Rollen-/Restart-Test | Tool-Eintrag deaktivieren, Musik unverändert |
| 8 | P05 | echte Musikanalyse, Szenenplanung, Framing, Zeitbasis, Formate | P02/P04; T-MUS/T-TIME/T-KREA | Profilversion/Plan zurück |
| 9 parallel | P06 | Objekt-/Videofreistellung, Matting, Tracking, Alpha-Reuse | P02/P04; T-SEG; keine Blockade von Basisscope P07 | Profil/Asset sperren, Rohdaten erhalten |
| 10 | P07 | autonomer Musikvideo-Vertical-Slice, UI-Mindestumfang, technische/kreative/rights Review | P01–05, T-VS-01..09 | Job/Staging behalten, nicht freigeben |
| 11 | G02 abschließen / P08 / G03 | abteilungsübergreifende Ereignisse, begrenzte Serie, Akademie und echter Lernzyklus | P07; T-EVENT/T-SER/L01..07/T-UI-ORG | Event-Policy pausieren, Kandidat zurück, Musik unverändert |
| 12 | P09 | Veröffentlichungspaket, Freigabe und kontrollierte wirtschaftliche Verwertung | P07/P08, profilabhängige Rechte/Qualitätsgates | Release sperren; keine automatische Veröffentlichung |

**Engpassregel:** Bei P01-Blockade nur zulässige Alternativen und isolierte Organisations-/Wissens-/Planungsarbeiten weiterführen. Nicht einfach so tun, als sei die Video-API einsatzbereit. Die Organisations-Foundation soll auch mit einer manuell gestarteten Test-Bridge vorbereitet werden können, doch vollständige Autonomie bleibt gesperrt. Keine großen neuen Abteilungen implementieren, bevor Musik und Video als erster Verbund tatsächlich funktionieren.

## 16. Abgleich und Traceability gegenüber Masterplan V2.0

Die folgende Matrix ordnet alle Hauptkapitel und die bisher benannten AP-Gruppen des Masterplans zu. Sie ist eine **Planabdeckungsprüfung**, kein Nachweis bereits installierter Funktionen. Die feinere maschinenlesbare Matrix wird aus dem bestehenden Register migriert; jede historische Einzel-ID bleibt erhalten. Bei Implementierung muss jede Zeile tatsächlichen Modul-/Testnachweis, Beleg, Umgebung, Status und Rollback erhalten. Bisher nicht getestete Anforderungen werden nicht durch Gruppierung als erledigt markiert.

| Masterplan V2.0 | V0.4 Abschnitt / Gate | Nachweis/Erweiterung |
|---|---|---|
| §1 Auftrag/Ziele, §2 Redline | §§0–1, 13–17 | unverändert, operative Entscheidungsrechte, Budget-/Originalschutz |
| §3 Organisation / ORG01–02 | §§2–3, 6, 14.6; G00–G03 | jetzt ausführbarer Organisationsstart, Rollen-/Serviceverträge, Lern- und Abteilungs-Gates |
| §4 Foundation/Kanal/Konsolengrenze | §§7–8; P00/P01 | separate Kanal- und Runtime-Tests, keine pauschale 6-KB-Dateigrenze |
| §5 Projekt/Master/Spuren / AP01–02 | §9.3; T-INV-02, REG-MED, T-TIME | alle fünf Master geschützt, tatsächlicher Spurvertrag aus Original |
| §6 Medien / AP03.01–04 | §§9.2, 11.4; P04 | verknüpfte Bilder, Registry, Kategorien/Quarantäne, Rechte/Hash/Reimport |
| §7 Musik/Verwertung / MUS01–02, VER01–02 | §§4.2, 9.2, 10.3, 12; P05/P08/P09 | echte Musik→Video-Übergabe, Serie, kein ungeprüfter Release |
| §8 prozedurale Module / AP04–08, AP12–14 | §§8–9; P02, REG | alle Modulgruppen erhalten, Controller-First, nicht jede Variante Pflicht für P07 |
| §9 Aufträge/Schnitt | §§3–5, 9–10; P03/P05 | WorkOrder/DAG, Native Status, Planvalidierung, persistenter Runner |
| §10.2 Projekt/Timeline / AP03.05.01–11 und AP03.05b | §§8.1/8.3, 9.3; REG, T-TIME | Readback, Standbilddauer/FPS/Audio/Nesting, IDs/Marker |
| §10.3 Fusion/Controller / AP03.05.12–27 | §8; P02, REG-FUS, T-CTRL | Controller-Lifecycle, RuntimeBuilder, Editor-Kontext, Effekte und Parameter |
| §10.4 Render / AP03.05.28–28.3 | §§5, 9.5, 12; T-JOB-03, REG-REN | Preset-Falle, Queue-Dialog, nicht blockierender Start, Wiederimport, Recovery |
| §10.4 Cache/Alpha / AP03.05.29–29.2a | §§9.5, 11; P03/P04 | HQX, Alpha, Registrierung, Reuse, getrennte Cache-/Assetverwaltung |
| §10.5 Tracking/Freistellung / AP03.05.29.2b–2h.2a | §§8.1, 9.4; P02/P06, REG-TRK | Point/Planar, Matrix/Korrektur, Viewer, Masken-/Konturtests |
| offene AP03.05.29.2h.3, .2i–m, .2k | §9.4; P06/T-SEG | komplexe Konturen, Matting, KI-Segmentierung, Alpha-Integration, Farbe/Licht; noch offen |
| AP03.05.29.3 Invalidierung | §11.5; T-DAG-01..12 | konkreter Abhängigkeitsgraph, QA separat |
| AP03.05.30 Ressourcen | §§5, 11; T-RES, T-PERF | zentrale Ressourcen mit Locks/Lease-Recovery und Quoten |
| §10.6 / AP03.05.31–31.4 / AP03.06 Transport | §7, §14.2–3; P01 | Auto-Start/Bridge/Console/Readback/Stop, Alternative, harter Roundtrip |
| AP03.05.32 QA | §12; T-QA | technische, kreative, Rechte, persistente unabhängige Prüfer |
| AP03.05.33 Audioanalyse | §9.2; T-MUS | echter Songbezug, Konfidenz, Phrasen und Timing |
| AP03.05.34 Recovery | §§4–5, 13; T-JOB | unbekannter Zustandsabgleich, persistente ACK/Result, keine Doppelrender |
| AP03.05.35–36 Modulbibliothek/Profile | §8; T-RUNTIME/T-CTRL | versionierte geprüfte Runtime/Controller/Profiles, Neustart |
| AP03.05.37, AP15–16 / §10.7 VS | §§10, 14.5; P07 | manuelle Demo wird echter OpenWebUI-Auftrag inkl. QA/Registry/UI |
| §10.8 Fehler F01–F18 | §§7–9, 14.4; REG-ALL | alle historischen Fehler erhalten; neue Transport-/Recovery-Fälle ergänzen |
| §11 Zielarchitektur | §§2–8 | Verantwortlichkeiten bleiben, neue zentrale Verträge; keine unnötigen Managerklassen |
| §12 Pfade/IDs/Versionen | §11 | Vorschlag F:, Entscheidung offen; Dateilebenszyklus, Registry-SSOT |
| §13 Auftragsmanager | §§4–5 | Zustände/ACK/Locks/Reconcile korrigiert, Eventübergaben hinzugefügt |
| §14 Free-Adapter | §7 | Kandidaten aus V0.3, Transportgrenzen und sichere Fallbacks |
| §15 Lua/Skills/Schulung | §§6, 8 | bisheriger Lernpfad + Organisation/Bridge/Controller/Recovery; überprüfte Kompetenz |
| §16 Rendering/Cache/Ressourcen | §§5, 9.5, 11 | profilbasierter Export, Prognose, Benchmark, Invalidierung |
| §17 kreative Produktion / AP09–11 | §9, §6.4 | Songverständnis, visuelle Qualität, Framing, gewichtete Auswahl, Segmentierung |
| §18 unabhängige QA | §12 | Prüferrechte und getrennte Gates, Review in UI |
| §19 OpenWebUI | §10 | echte Agenten-/Workerintegration, zentrale Bedienoberfläche, keine Chat-Blockade |
| §20 Roadmap/Abnahme | §§14–15 | P00–P09 erhalten, G-Gates/Lern-VS ergänzt, klare Teilautonomie |
| §21 Übergabe, §22 Nachweise | §17 und Quellen | konkreter Ausführungsauftrag, Delta-/Belegpflicht, Originalpläne archiviert |

V0.3 → V0.4 Korrekturdelta: (1) fehlendes ACK = DELIVERY_UNKNOWN; (2) Transport-, Writer- und Compute-Locks getrennt; (3) Lease-Ablauf nicht gleich Freigabe; (4) Sandbox-Projekt keine echte Sicherheitsgrenze; (5) vollständiges P01 inkl. Auto-Start/Stop/Reconnect; (6) RuntimeBuilder statt Annahme `require`; (7) differenzierte Invalidierung/Benchmark; (8) TimebaseManager; (9) einheitliche Nachweisstatus; (10) korrigierte Stop-Reihenfolge und kein unbewiesener Comp-Hash-/RenderJob-CustomData-Readback; (11) konkrete Konzern-/Agenten-, Event- und Lernabnahme; (12) OpenWebUI-Bedienung und Serienproduktion. Alte Entwürfe bleiben als Historie, nicht als parallel gültige Implementierungsanweisungen.

## 17. Startauftrag an Claude Code / NEXUS-Implementierungsagenten

**Arbeite auf Basis dieser V0.4 und des Masterplans V2.0. Keine weitere allgemeine Konzeptphase.** Führe erst vorhandene Komponenten zusammen, statt ein neues NEXUS neben dem alten zu entwickeln. Die folgenden ersten Arbeitsschritte sind zur Freigabe als zusammenhängender Auftrag vorgeschlagen; vor schreibenden Maßnahmen gelten die bestehenden Eigentümer- und Sicherheitsfreigaben.

### 17.1 Erste Ausführung (P00/G00) – direkt beginnen

1. Lies den Masterplan V2.0, historisches Register V1.2, frühere Lua-Testskripte, V0.3 sowie diese V0.4. Pinne Quellen und unterscheide lokale Nachweise von Drittberichten.
2. Inventarisiere read-only bestehende NEXUS-Module, Agenten/Rollen, Skills/Schule/Lernfälle, Validatoren, Scheduler/DB/Locks, Musik-API, OpenWebUI-Tools/Panele/Version, lokale Modelle, Startmechanismen, Hardware/Datenträger und vorhandene Resolve-Dateien. Keine unnötigen Vollscans großer Medien; Registry/Pfade gezielt nutzen.
3. Erstelle `inventory.json`, `implementation_delta.md` und die erste Traceability-Matrix mit Zuständigkeiten, wiederverwendeten Funktionen, fehlenden Bausteinen, Belegen, Test-/Rückrollplan. Keine neue produktive DB/Queue. Relevante bestehende Arbeitspakete erhalten.
4. G00: mappe die vorhandenen Rollen und Dienste auf die Konzernstruktur in §2. Schlage minimalen aktiven Rollensatz und geplante Abteilungen vor. Dokumentiere welche Agenten bereits arbeiten, welche lediglich konfiguriert/geplant sind. Keine Attrappen als aktive Agenten melden.
5. P01-Testprofil erstellen: sichere Sandbox, kleinster Test für `GetSubFolderList`/`SetData` oder zulässigen Fallback, UI-/Menü-Host getrennt, genaue Endmarke/ID und sichere Belege. Keine ungeprüfte fremde Bridge installieren oder freie Codeausführung freigeben.
6. Bündele die wenigen tatsächlich notwendigen Eigentümerentscheidungen (siehe §17.2). Nutze für read-only und bereits genehmigte isolierte Arbeiten die bestehende Freigabe, ohne für jeden kleinen Parameter erneut zu fragen.

### 17.2 Eigentümerentscheidungen (vor schreibenden Schritten bündeln)

| Entscheidung | Vorschlag, nicht bereits bestätigt |
|---|---|
| Video-Master, Work und Testroot | F: sofern Laufwerkstyp/Speed/Freiraum passend; siehe §11.2 |
| Sandbox-Projekt und Bridge-Ablage | `NEXUS_DEV_SANDBOX`, separates Bridge-Projekt nur falls tatsächlich nötig, genehmigter Testordner |
| Fehlende historische Dateien | Download-/Projektpfade gezielt ermitteln, Kamera-Comp ggf. aus Resolve-Testprojekt exportieren |
| Bedrohungsmodell | mindestens Schutz vor Fehlbedienung und untrusted Daten; nicht automatisch alle Prozesse desselben Windows-Nutzers als vertrauenswürdig erklären |
| Organisationsstart | G00 read-only; G01/G02 zunächst testweise vorbereiten; Produktion und Rechte nach Gates aktivieren |
| Serien-/Lernpolicy | interne Outputs, keine Veröffentlichung; Anzahl/Ressourcenlimits; anfangs getrennte Kandidatenfreigabe, spätere risikoarme Automatik ausdrücklich genehmigen |

### 17.3 Nach P00: ausführen statt nur planen

Führe P01-A und P01-B bausteinweise mit echten Messungen aus. Bei einem blockierten Kanal nicht wochenlang dieselbe Methode umbauen; begrenzt nachbessern, geeigneten Fallback testen und Ergebnis eindeutig dokumentieren. Parallel darf G01/G02 in isolierter Form vorbereitet werden, ohne P01 zu umgehen oder produktive Kernkomponenten zu ändern. Nach P01 Gate-Review anhand Belegen, dann P02-Basis/P03 und die weiteren Schritte in §15. Der erste OpenWebUI-Agententest soll früh ein echtes Ping-/Status-Roundtrip nachweisen, der spätere P07 eine vollständige Produktion. P08/G03 beweisen tatsächliches Lernen und abteilungsübergreifende Serienarbeit, nicht nur ein Organigramm.

### 17.4 Abschlussbericht jedes Bausteins (Redline)

```text
BAUSTEIN / GATE:
AUSGANGSZUSTAND + VERSIONEN:
VERWENDETE BESTEHENDE KOMPONENTEN:
DATEIEN / SCHEMA- / VERHALTENSDELTA:
TESTS: ID, SOLL, IST, STATUS, BELEG:
UNABHÄNGIGE PRÜFUNG:
NEBENWIRKUNGEN / SICHERHEIT / RESSOURCEN:
OFFENE PROBLEME / BLOCKER / DEFERRED:
ROLLBACK / RESTORE-NACHWEIS:
GATE: PASS / PARTIAL / BLOCKED / OPEN:
NÄCHSTER ZULÄSSIGER SCHRITT:
EIGENTÜMERENTSCHEIDUNG (nur wenn tatsächlich erforderlich):
```

Kein erfundener Test, keine Erfolgsmeldung ohne Beleg, kein Überspringen harter Gates, keine unkontrollierte Datenänderung. Nach erfolgreicher Abnahme innerhalb freigegebenen Umfangs selbstständig weiterarbeiten; bei Blocker unabhängige Aufgaben fortführen. Die Arbeit ist erst abgeschlossen, wenn NEXUS selbst aus OpenWebUI Aufträge bearbeiten kann, Ergebnisse prüfbar liefert und ein kontrollierter Lernzyklus mit Folgeauftrag nachgewiesen ist. Eine funktionierende Bridge oder ein einzelnes gerendertes Testvideo allein ist nicht das Endziel.

## Anhang A – Arbeitsgrundlagen und externe Referenzen

Lokal im Gespräch vorhandene Referenzartefakte (nicht gleichbedeutend mit physischem Fundort auf Windows):

- `NEXUS_Masterplan_Videoproduktion_und_Organisation_V2_0.md` – verbindliche Anforderungen, Nachweiskatalog, Fehlerregister, Controller-/Skill-/Profil- und AP-Details.
- `NEXUS_DaVinci_Schnittstellenregister_V1_2.json` – historische Schnittstellenbasis, kontrolliert mit Masterplan §10 abgleichen.
- `NEXUS_Vertical_Slice_Test.lua`, `NEXUS_Vertical_Slice_Test_lesbar.lua` – historische manuelle Integration; Render-Fortsetzung und Framingmangel berücksichtigen.
- `NEXUS_Bildordner_erstellen.lua`, APORIA-Import-/Nachsortierungsdateien und Screenshotbelege gemäß Masterplan §22.
- Claude-Code-Entwurf V0.3 (`Eingefügter Text(1).txt` im Gespräch), einschließlich externer Recherche- und lokaler Inventarberichte; V0.2 und Korrekturen bleiben historische Quellen.

Öffentliche Referenzen, am 17.12.2026 für diese Planungsrunde abgeglichen (Dokumentationsnachweis, keine lokale Installation):

- OpenWebUI: https://docs.openwebui.com/features/tools/openapi-servers/ – externe OpenAPI-Toolserver als Kandidat für vorhandene NEXUS-Integration.
- OpenWebUI: https://docs.openwebui.com/features/tools/ und https://docs.openwebui.com/features/functions/ – Tool-/Erweiterungsmodell und Sicherheitsgrenzen; tatsächliche installierte Version prüfen.
- https://github.com/datacg/davinci-resolve-mcp-plus und https://github.com/datacg/davinci-resolve-mcp-plus/blob/main/docs/PROTOCOL.md – Drittanbieterbeschreibung des Ordnernamen-/SetData-Transports und allgemeiner Run-Funktion; kein Freigabenachweis. Vor Übernahme Quellcommit/Release und MIT-Lizenztext lokal prüfen und pinnen.
- https://github.com/datacg/davinci-resolve-mcp-plus/blob/main/WINDOWS.md – berichtete Windows-Einschränkungen, als Testkandidaten behandeln.
- `saadk408/davinci-resolve-lua-mcp` Issues #18/#21/#29/#41: Berichte aus V0.3; lokale Reproduktion offen, nicht als universeller Blockadenachweis verwenden.
- Lokale Blackmagic Resolve-/Fusion-Scripting-Dokumentation laut V0.3; genaue Installationsversion und Signaturen in P00 prüfen.

## Anhang B – Schlussprüfung und offene Entscheidungen

Diese Fassung wurde gegen die tatsächliche Markdown-Datei des Masterplans V2.0, den V0.3-Entwurf und die im Gespräch dokumentierten Test-/Korrekturergebnisse strukturell abgeglichen. Der Masterplan und die historischen Skripte wurden nicht verändert. Neue Schwellen, IDs, Organisationseinheiten, WorkOrder-/Event-Schemas und Speicherorte sind Implementierungsvorschläge. Die Windows-Installation, aktuelle NEXUS-DB, tatsächlichen Agentenkompetenzen, Bridge-Kanäle, Autostart/-stopp und realen Performancewerte konnten in dieser Planungsrunde nicht ausgeführt oder lokal verifiziert werden. Keine der neuen Gates wird als bestanden behauptet.

Nächster Schritt: P00/G00 read-only beginnen, P01-Sandbox-Freigaben gebündelt klären und den minimalen Kommunikationsnachweis ausführen. Gleichzeitig die logische Konzernstruktur auf die vorhandenen NEXUS-Komponenten mappen. Danach keine weitere allgemeine Planungsrunde, sondern Nachweis → Delta → kontrollierte Umsetzung.


---

# TEIL III – R1.1 V2.2: REPARATUR- UND PLANNER-PLAN (Open WebUI 0.14.1)

*Quelle: `Master_Plan_BAUen/01_Teilplaene/R1_1_Reparatur_Planner/NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_2_OpenWebUI_0_14_1.md` · SHA-256 `1b4a9d0b0ef9f2b81271778fdaf952749664e509233fd6653294a6d5fe3830ce` · unverändert übernommen*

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

# TEIL IV – R1 V3.2: GENERISCHER PRODUKTIONSKERN + MUSIKREPARATUR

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

# TEIL V – MASTERPLAN LMMS-STEUERUNG 2.0

*Quelle: `Master_Plan_BAUen/01_Teilplaene/LMMS_Steuerung/LMMS_Steuerung_Bauplan.md` · SHA-256 `9a3ede92d9f963945f3faea92fc125c9cb75040fb28098cb4ce0be54cf9fe66d` · unverändert übernommen*

---


# NEXUS – MASTERPLAN LMMS-STEUERUNG 2.0

Stand: 07.12.2026
Projekt: OPENWEBUI TRAINING
System: NEXUS Music Studio
Status: Erweiterter Planungsentwurf
Bauphasen: 8
Arbeitspakete: 40

==================================================
01. PROJEKTZIEL
==================================================

NEXUS soll das vollständige technisch erschließbare
Potenzial von LMMS über OpenWebUI nutzbar machen.

Die bisherige Steuerung ermöglicht lediglich einen
begrenzten Teil der musikalischen Möglichkeiten.

Das System wird deshalb zu einer vollständigen
Musikproduktions- und Klangdesign-Oberfläche erweitert.

OpenWebUI bildet die zentrale Benutzeroberfläche.
LMMS arbeitet im Hintergrund als Musik-, Synthese-,
Arrangement-, Effekt- und Mixing-Engine.

Der Benutzer soll Musik erstellen können, ohne
umfangreiche Kenntnisse in Musiktheorie oder der
direkten Bedienung von LMMS besitzen zu müssen.

Die Steuerung erfolgt über:

- Deutsche Prompts
- Englische Prompts
- Interaktive Einstellungsfenster
- Schieberegler
- Drehregler
- Auswahlfelder
- Tickfelder
- Musikalische Vorschläge
- Grafische Editoren
- Audiovorschauen
- Kontextbezogene Folgeanweisungen

Alle Bedienungsmöglichkeiten greifen auf denselben
Projektzustand zu.

Prompts und manuelle Einstellungen dürfen sich nicht
gegenseitig überschreiben oder widersprechen.

Langfristig soll NEXUS vollständige Musikstücke,
eigene Instrumente, Soundeffekte und dynamische
Spielmusik erstellen können.


==================================================
02. BESTEHENDE TECHNISCHE GRUNDLAGE
==================================================

Die bereits vorhandenen Komponenten werden erweitert
und nicht ohne nachgewiesenen Grund ersetzt.

Bekannter Ausgangsstand:

- Musik-API auf Port 8770
- OpenWebUI-Musiksteuerung
- Studio-Steuerung
- Kompositionsplanung
- MIDI-Erstellung
- MIDI-Import in LMMS
- SoundFont-Integration
- GeneralUser GS SoundFont
- Projektleser
- Projektwriter
- LMMS-Renderer
- Instrumentrollen
- Grundlegende Mischfunktionen
- Vorhandene Python-Audiowerkzeuge

Bekannter Installationspfad:

E:\Musik_master\LMMS MUSIK PRODUCTION\LMMS\lmms.exe

Musik-Pipeline:

E:\AI Programms\Musik_Pipeline

Vorhandene Werkzeugumgebung:

E:\AI Programms\Musik_Pipeline\
03_Umgebungen\werkzeuge\Scripts\python.exe

Bereits vorhandene Audiowerkzeuge umfassen unter
anderem:

- NumPy
- librosa
- soundfile
- pretty_midi
- mido
- sounddevice
- pedalboard
- audio-separator
- FastAPI
- uvicorn

Der tatsächliche aktuelle Installationszustand
und Funktionsumfang werden in F01 überprüft.

Es dürfen keine parallelen, unnötig redundanten
Musik-Pipelines entstehen.


==================================================
03. ZENTRALE ENTWICKLUNGSREGELN
==================================================

01. Bestehende funktionierende Technik erhalten.
02. Keine unnötigen Neuimplementierungen.
03. Kostenlose und lokal nutzbare Lösungen bevorzugen.
04. Deutsch als primäre Bedienungssprache.
05. Englische Fachbegriffe ebenfalls unterstützen.
06. Alle wichtigen Funktionen per Prompt steuerbar.
07. Komplexe Einstellungen zusätzlich grafisch.
08. Keine erfundenen Plugin-Parameter verwenden.
09. Jede technische Funktion tatsächlich prüfen.
10. Änderungen nachvollziehbar protokollieren.
11. Projekte nicht ungefragt überschreiben.
12. Änderungen rückgängig machen können.
13. Hörbare Ergebnisse statt bloßer Erfolgsmeldungen.
14. Plugin-Unterstützung modular erweitern.
15. Keine unnötigen zusätzlichen Programme starten.
16. Automatische Prozessverwaltung über NEXUS.
17. Nutzerfreigaben bei destruktiven Änderungen.
18. Wiederverwendbare Klangbibliothek aufbauen.
19. APORIA-Spieleentwicklung berücksichtigen.
20. Nach jedem Arbeitspaket einen Abschlussbericht
    und technische Prüfnachweise erstellen.


==================================================
04. NEXUS MUSIC STUDIO – BENUTZEROBERFLÄCHE
==================================================

Innerhalb von OpenWebUI entsteht eine zentrale
Musikproduktionsoberfläche.

Diese besteht aus mehreren kompakten, separat
aufrufbaren Bedienungsfenstern.

Geplante Fenster:

UI01 – Projektübersicht
UI02 – Beat-Editor
UI03 – Piano-Roll
UI04 – Instrumentenauswahl
UI05 – Klangdesigner
UI06 – Synthesizer-Editor
UI07 – Sample-Editor
UI08 – Kompositionsassistent
UI09 – Song-Editor
UI10 – Automations-Editor
UI11 – Mixer
UI12 – Effekt-Editor
UI13 – Klangbibliothek
UI14 – Musikalischer Ideengeber
UI15 – Audioplayer
UI16 – Audioanalyse
UI17 – Aufnahme und Audioimport
UI18 – Exportverwaltung
UI19 – Versionsverwaltung
UI20 – Erweiterte Einstellungen

--------------------------------------------------
04.1 Allgemeine Bedienungsregeln
--------------------------------------------------

Die Fenster sollen:

- Direkt über OpenWebUI aufrufbar sein
- Über deutsche Prompts geöffnet werden können
- Möglichst wenig Platz im Chat beanspruchen
- Einklappbar sein
- Eigene Scrollbereiche besitzen
- Dynamisch auf den Projektzustand reagieren
- Werteänderungen zuverlässig übertragen
- Eine Vorschaufunktion enthalten
- Änderungen übernehmen oder verwerfen können
- Auf kleinen und großen Bildschirmen funktionieren
- Keine unnötigen externen Fenster öffnen

Die technische Integration erfolgt über die
tatsächlich verfügbaren und geprüften
Erweiterungsmöglichkeiten der OpenWebUI-Version.

Falls native Chat-Komponenten nicht ausreichen,
wird eine lokal bereitgestellte, sicher eingebettete
Studio-Oberfläche verwendet.

Es dürfen keine Browser-Sicherheitsmechanismen
pauschal deaktiviert werden.

--------------------------------------------------
04.2 Schnellansicht und Expertenansicht
--------------------------------------------------

Jedes größere Einstellungsfenster besitzt zwei
Bedienungsebenen.

SCHNELLANSICHT:

- Wichtigste Einstellungen
- Verständliche deutsche Bezeichnungen
- Musikalische Schnellregler
- Presets
- Vorschläge
- Direkte Hörprobe

EXPERTENANSICHT:

- Sämtliche geprüften Plugin-Parameter
- Konkrete Werte und Einheiten
- Modulationszuweisungen
- Automationsparameter
- Erweiterte Signalverarbeitung
- Technische Details
- Routing
- Export und Speicherung

Ein Schnellregler darf mehrere technische Parameter
gleichzeitig verändern, sofern die Zuordnung
dokumentiert und überprüft ist.

Beispiele:

- Härter
- Weicher
- Dunkler
- Heller
- Wärmer
- Aggressiver
- Bedrohlicher
- Räumlicher
- Metallischer
- Verzerrter
- Organischer
- Elektronischer
- Bewegter
- Ruhiger
- Kürzer
- Länger

Die tatsächlichen Parameteränderungen müssen in der
Expertenansicht sichtbar sein.


==================================================
05. PROJEKTÜBERSICHT
==================================================

Die Projektübersicht zeigt:

- Aktuellen Projektnamen
- Projektpfad
- Projektversion
- LMMS-Version
- Aktuellen Bearbeitungszustand
- Songlänge
- Anzahl der Takte
- Tempo
- Taktart
- Tonart, sofern bekannt
- Verwendete Instrumente
- Instrumentenspuren
- Pattern
- Audiospuren
- Mixerkanäle
- Effektketten
- Automationen
- Verwendete Samples
- Verwendete Presets
- Fehlende Dateien
- Nicht unterstützte Plugins
- Letzte Änderungen
- Letzte Vorschau
- Offene Aufträge

Funktionen:

- Neues Projekt
- Projekt öffnen
- Projekt analysieren
- Projekt speichern
- Projekt duplizieren
- Projektversion erstellen
- Projekt schließen
- Letzte Version wiederherstellen

Spuren, Pattern, Instrumente und Automationen
erhalten stabile interne NEXUS-Identitäten.

Gleichnamige Spuren müssen eindeutig unterschieden
werden können.


==================================================
06. BEAT-EDITOR / STEP-SEQUENZER
==================================================

Der Beat-Editor bildet eine der wichtigsten
Funktionen der ersten Ausbaustufe.

Er ermöglicht das direkte Setzen und Entfernen
musikalischer Schläge über Tickfelder.

Beispiel für ein 16-Step-Pattern:

            1---2---3---4---
Kick        X...X...X...X...
Snare       ....X.......X...
Hi-Hat      X.X.X.X.X.X.X.X.
Open Hat    ......X.......X.
Percussion  ...X.......X....
Bass        X.......X.......
Impact      ...............X

X = Aktiver Step
. = Inaktiver Step

--------------------------------------------------
06.1 Grundfunktionen
--------------------------------------------------

- Einzelne Steps aktivieren
- Einzelne Steps deaktivieren
- Mehrere Steps auswählen
- Steps verschieben
- Steps kopieren
- Steps duplizieren
- Steps löschen
- Pattern erstellen
- Pattern kopieren
- Pattern kombinieren
- Pattern benennen
- Pattern speichern
- Pattern aus Bibliothek laden
- Pattern verlängern
- Pattern verkürzen
- Pattern wiederholen

--------------------------------------------------
06.2 Rhythmische Einstellungen
--------------------------------------------------

- BPM
- Taktart
- Anzahl der Takte
- Rasterauflösung
- 8 Steps
- 16 Steps
- 32 Steps
- 64 Steps
- Erweiterbare Step-Anzahl
- Triolen
- Swing
- Humanisierung
- Anschlagstärke
- Mikrotiming
- Notenlänge
- Wiederholungen
- Akzente
- Pausen
- Rolls
- Beat-Fills
- Kontrollierte Zufallsvariationen
- Unterschiedliche rhythmische Zyklen

Rhythmische Eigenschaften ohne direkten LMMS-Regler
werden durch NEXUS in konkrete Notenpositionen,
Notenlängen und Anschlagstärken übersetzt.

Wahrscheinlichkeitsbasierte Steps werden, sofern
nicht nativ unterstützt, beim Erzeugen einer
Pattern-Variante ausgewertet.

Der verwendete Zufallsseed wird gespeichert.

--------------------------------------------------
06.3 Instrumentenspuren
--------------------------------------------------

Standardmäßig verfügbare Rollen:

- Kick
- Snare
- Clap
- Closed Hi-Hat
- Open Hi-Hat
- Cymbal
- Ride
- Crash
- Tom
- Percussion
- Shaker
- Tambourine
- Bass
- Synthesizer
- Impact
- Special FX

Eigene Instrumente können jederzeit ergänzt werden.

Pro Instrument:

- Instrument auswählen
- Sample auswählen
- Eigenen Klang erstellen
- Lautstärke
- Panorama
- Tonhöhe
- Anschlagstärke
- Mixerkanal
- Effekte
- Solo
- Mute

--------------------------------------------------
06.4 Beat-Vorschläge
--------------------------------------------------

NEXUS soll musikalische Beat-Vorschläge erzeugen.

Beispiele:

- Cinematic
- Industrial
- Ambient
- Techno
- House
- Drum and Bass
- Breakbeat
- Hip-Hop
- Trap
- Orchestral
- Tribal
- Horror
- Science-Fiction
- Experimental
- Battle Music
- Boss Music

NEXUS kann mehrere Beat-Varianten erstellen und
diese mit identischem Tempo vergleichen.

--------------------------------------------------
06.5 Beispielprompts
--------------------------------------------------

"Erstelle einen langsamen, bedrohlichen Beat."

"Setze die Kick auf Step 1, 5, 9 und 13."

"Entferne die Hi-Hat auf dem letzten Schlag."

"Füge alle vier Takte einen metallischen Fill ein."

"Mach den Beat unregelmäßiger."

"Erstelle drei Variationen dieses Beats."

"Verwende denselben Rhythmus mit anderen
Instrumenten."

--------------------------------------------------
06.6 Abnahme
--------------------------------------------------

Der Benutzer kann:

- Einen Beat per Prompt erstellen
- Das Tickfenster öffnen
- Einzelne Schläge verändern
- Ein anderes Instrument auswählen
- Eine Hörprobe erzeugen
- Das Pattern speichern
- Den Beat im LMMS-Projekt öffnen

Manuelle Änderungen und Promptänderungen müssen
denselben Pattern-Zustand verwenden.


==================================================
07. PIANO-ROLL UND NOTENBEARBEITUNG
==================================================

NEXUS erhält einen vollständigen grafischen
Noteneditor.

Dieser dient der Erstellung und Bearbeitung von:

- Melodien
- Basslines
- Akkorden
- Ostinatos
- Arpeggios
- Begleitstimmen
- Leitmotiven
- Harmonien
- Orchestralen Motiven

--------------------------------------------------
07.1 Notenfunktionen
--------------------------------------------------

- Noten setzen
- Noten entfernen
- Noten verschieben
- Noten verlängern
- Noten verkürzen
- Noten kopieren
- Noten duplizieren
- Mehrfachauswahl
- Transponieren
- Oktaven verändern
- Anschlagstärke bearbeiten
- Quantisierung
- Timing korrigieren
- Mikrotiming
- Noten humanisieren
- Melodien umkehren
- Melodien rückwärts anordnen
- Rhythmische Variationen
- Harmonische Variationen
- Tonhöhenverläufe, soweit unterstützt

--------------------------------------------------
07.2 Musiktheoretische Einstellungen
--------------------------------------------------

- Grundton
- Tonart
- Dur
- Moll
- Harmonisch Moll
- Melodisch Moll
- Pentatonik
- Chromatik
- Kirchentonarten
- Ganztonskalen
- Benutzerdefinierte Skalen

Optionale Hervorhebung:

- Tonleiterzugehörige Noten
- Akkordtöne
- Grundton
- Harmonische Spannung
- Noten außerhalb der gewählten Skala

Noten außerhalb der Tonart werden nicht grundsätzlich
als Fehler behandelt.

--------------------------------------------------
07.3 Akkord-Generator
--------------------------------------------------

Unterstützung für:

- Dur-Akkorde
- Moll-Akkorde
- Verminderte Akkorde
- Übermäßige Akkorde
- Sus2
- Sus4
- Septakkorde
- Nonakkorde
- Erweiterte Akkorde
- Akkordumkehrungen
- Akkordprogressionen
- Voice Leading

--------------------------------------------------
07.4 Ostinato-Generator
--------------------------------------------------

Einstellbar:

- Instrument
- Grundton
- Tonart
- Motivlänge
- Rhythmus
- Notenanzahl
- Oktavbereich
- Wiederholungsanzahl
- Akzentmuster
- Variationsstärke
- Harmonische Spannung
- Dynamik
- Artikulation
- Komplexitätsentwicklung

Beispiele:

"Erstelle ein tiefes Streicher-Ostinato."

"Mach das Motiv zunehmend bedrohlicher."

"Erzeuge ein Ostinato, das sich über acht
Takte immer weiter entwickelt."

--------------------------------------------------
07.5 Arpeggiator
--------------------------------------------------

- Aufsteigend
- Absteigend
- Auf- und absteigend
- Zufällig
- Benutzerdefinierte Reihenfolge
- Oktaverweiterung
- Notenlänge
- Gate
- Rhythmus
- Geschwindigkeit
- Anschlagstärke
- Variationsstärke

NEXUS kann Arpeggios entweder über native
Instrumentfunktionen oder als direkt editierbare
Notenfolge erzeugen.

--------------------------------------------------
07.6 MIDI-Verarbeitung
--------------------------------------------------

- MIDI importieren
- MIDI exportieren
- Instrumente zuweisen
- MIDI-Spuren trennen
- MIDI-Spuren zusammenführen
- Noten und Tempo übernehmen
- MIDI-Controller auswerten
- Unterstützte Controller übertragen
- Nicht unterstützte Inhalte melden

--------------------------------------------------
07.7 Abnahme
--------------------------------------------------

Eine mehrstimmige Melodie, eine Bassline,
eine Akkordfolge und ein Ostinato können erstellt,
bearbeitet, gespeichert und gerendert werden.


==================================================
08. INSTRUMENTENAUSWAHL
==================================================

Der Benutzer soll Instrumente auswählen können,
ohne deren technische Plugin-Namen kennen zu müssen.

Die Instrumentenbibliothek unterscheidet:

- Akustische Instrumente
- Orchestrale Instrumente
- Elektronische Instrumente
- Synthetische Instrumente
- Sample-Instrumente
- Eigene Instrumente
- Effekt-Instrumente

--------------------------------------------------
08.1 Instrumentenkategorien
--------------------------------------------------

TASTENINSTRUMENTE:

- Klavier
- E-Piano
- Orgel
- Cembalo
- Celesta

STREICHINSTRUMENTE:

- Violine
- Viola
- Cello
- Kontrabass
- Streicherensemble
- Synthetische Streicher

BLASINSTRUMENTE:

- Flöte
- Klarinette
- Oboe
- Fagott
- Trompete
- Posaune
- Horn
- Tuba

SAITENINSTRUMENTE:

- Akustische Gitarre
- Elektrische Gitarre
- Bassgitarre
- Harfe
- Zupfinstrumente

SCHLAGINSTRUMENTE:

- Schlagzeug
- Pauken
- Trommeln
- Glocken
- Xylophon
- Marimba
- Vibraphon
- Metallische Percussion

ELEKTRONISCHE INSTRUMENTE:

- Synth Bass
- Subbass
- Lead
- Pad
- Pluck
- Arp
- FM-Synth
- Acid Bass
- Chiptune
- Noise
- Drone

Die tatsächlich verfügbaren Instrumente hängen
von den vorhandenen Plugins, SoundFonts und
Samples ab.

--------------------------------------------------
08.2 Instrumentenbrowser
--------------------------------------------------

Jeder Instrumenteneintrag enthält:

- Name
- Kategorie
- Beschreibung
- Klangcharakter
- Verwendetes Plugin
- Preset
- Verfügbare Artikulationen
- Geeignete Einsatzbereiche
- Hörprobe
- Lizenzinformationen
- Technischen Unterstützungsstatus

Filter:

- Dunkel
- Hell
- Aggressiv
- Sanft
- Organisch
- Elektronisch
- Orchestral
- Cinematic
- Horror
- Science-Fiction
- Fantasy
- Experimentell

--------------------------------------------------
08.3 Instrumentenvorschläge
--------------------------------------------------

NEXUS analysiert den aktuellen musikalischen
Kontext und schlägt passende Instrumente vor.

Beispiel:

Benutzer:

"Welches Instrument würde hier noch passen?"

NEXUS berücksichtigt:

- Bereits vorhandene Instrumente
- Tonart
- Tempo
- Rhythmus
- Stimmung
- Frequenzverteilung
- Musikalische Funktion
- Verfügbare Instrumente

NEXUS bietet mehrere Alternativen mit kurzen
Erklärungen und optionalen Hörproben an.


==================================================
09. KLANGDESIGNER
==================================================

Der Klangdesigner ermöglicht die Erstellung
vollständig neuer Klänge.

Es sollen nicht nur bestehende Presets und
Samples verwendet werden.

NEXUS muss eigene Synthesizer-Konfigurationen,
Notenfolgen, Modulationen und Effektketten
entwickeln können.

--------------------------------------------------
09.1 Musikalische Klangtypen
--------------------------------------------------

- Riser
- Downlifter
- Sweep
- Whoosh
- Impact
- Braam
- Trailer-Hit
- Drone
- Dark Pad
- Ambient Pad
- Pluck
- Lead
- Subbass
- Reese Bass
- 808 Bass
- Acid Bass
- Pulsierender Bass
- Stinger
- Fanfare
- Chiptune
- Glitch
- Noise Texture
- Dissonante Klangfläche

--------------------------------------------------
09.2 Schlagzeugklänge
--------------------------------------------------

- Kick
- Snare
- Clap
- Closed Hi-Hat
- Open Hi-Hat
- Tom
- Cymbal
- Crash
- Elektronische Percussion
- Metallische Percussion
- Tieffrequenter Impuls
- Industrieller Schlag

--------------------------------------------------
09.3 Spiel-Soundeffekte
--------------------------------------------------

SCIENCE-FICTION:

- Laser
- Energiesignale
- Raumschiffgeräusche
- Elektronische Scanner
- Robotergeräusche
- Maschinen
- Energiemotoren
- Energieentladungen
- Technologische Interfaces

FANTASY:

- Zauber
- Magische Impulse
- Portale
- Beschwörungen
- Magische Atmosphären
- Energiefelder

HORROR:

- Unheimliche Drones
- Dissonante Klänge
- Verzerrte Texturen
- Herzschlag
- Spannungsklänge
- Bedrohliche Übergänge

NATUR:

- Wind
- Regen
- Donner
- Wasser
- Blätterrauschen
- Feuer
- Atmosphärische Naturklänge

INDUSTRIE:

- Motoren
- Metall
- Maschinen
- Hydraulik
- Mechanische Impulse
- Produktionsanlagen

Natürliche Geräusche werden in LMMS zunächst
synthetisch angenähert oder über vorhandene
Samples erzeugt.

Für realistische Tierlaute, Stimmen oder komplexe
Naturaufnahmen darf NEXUS spezialisierte vorhandene
Werkzeuge der Musik-Pipeline verwenden.

--------------------------------------------------
09.4 Schnellparameter
--------------------------------------------------

- Klangtyp
- Dauer
- Grundton
- Tonhöhenbereich
- Klangfarbe
- Härte
- Helligkeit
- Wärme
- Bedrohlichkeit
- Aggressivität
- Dichte
- Bewegung
- Räumlichkeit
- Verzerrung
- Dynamik
- Anschlag
- Ausklang
- Lautstärke
- Stereo-Breite

Die Schnellparameter werden über dokumentierte
Klangrezepte auf reale Synthesizer- und
Effektparameter abgebildet.

--------------------------------------------------
09.5 Riser-Generator
--------------------------------------------------

Einstellbar:

- Dauer in Sekunden oder Takten
- Grundton
- Starttonhöhe
- Zieltonhöhe
- Tonhöhenentwicklung
- Rauschanteil
- Lautstärkeentwicklung
- Filteröffnung
- Resonanz
- Modulation
- Intensität
- Stereobreite
- Hall
- Verzerrung
- Übergang zum Impact
- Ausklang

Beispiel:

"Erstelle einen düsteren Riser über acht Takte,
der langsam beginnt und am Ende extrem bedrohlich
und metallisch klingt."

NEXUS erstellt:

- Geeignetes Instrument
- Synthesizer-Konfiguration
- Noten oder Klangquellen
- Automationskurven
- Effektkette
- Hörprobe
- Bearbeitbares Preset beziehungsweise Klangprojekt

--------------------------------------------------
09.6 Impact-Generator
--------------------------------------------------

- Anschlag
- Tieffrequenter Anteil
- Mittelfrequenter Anteil
- Hochfrequenter Anteil
- Metallischer Anteil
- Rauschanteil
- Verzerrung
- Nachhall
- Ausklang
- Klangschichten
- Intensität

--------------------------------------------------
09.7 Drone- und Pad-Generator
--------------------------------------------------

- Grundton
- Harmonische Schichten
- Dissonanz
- Bewegung
- Modulation
- Klangdichte
- Dauer
- Stereo-Breite
- Textur
- Filterentwicklung
- Hall
- Loop-Fähigkeit

--------------------------------------------------
09.8 Klangvariationen
--------------------------------------------------

NEXUS kann zu einem vorhandenen Klang Varianten
erstellen, beispielsweise:

- Dunklere Variante
- Hellere Variante
- Härtere Variante
- Weichere Variante
- Längere Variante
- Kürzere Variante
- Aggressivere Variante
- Räumlichere Variante

Die Originalversion bleibt erhalten.

--------------------------------------------------
09.9 Abnahme
--------------------------------------------------

Mindestens folgende Klänge müssen ohne Rückgriff
auf ausschließlich fertige Audio-Samples selbst
synthetisiert werden können:

- Bass
- Kick
- Lead
- Riser
- Impact
- Drone
- Atmosphärischer Pad-Klang

Jeder Klang muss gespeichert, erneut geladen,
bearbeitet und gerendert werden können.


==================================================
10. SYNTHESIZER-STEUERUNG
==================================================

Die Synthesizer-Steuerung wird modular aufgebaut.

Jedes Instrument besitzt eine eigene geprüfte
Parameterdefinition.

--------------------------------------------------
10.1 Oszillatoren
--------------------------------------------------

Unterstützte Eigenschaften, soweit pluginabhängig
verfügbar:

- Anzahl der Oszillatoren
- Sinus
- Dreieck
- Sägezahn
- Rechteck
- Puls
- Rauschen
- Eigene Wellenformen
- Oktave
- Halbton
- Feinverstimmung
- Phase
- Pulsbreite
- Lautstärke
- Mischung
- Synchronisation
- Ringmodulation
- Frequenzmodulation
- Amplitudenmodulation
- Weitere pluginspezifische Modulationsarten

--------------------------------------------------
10.2 Hüllkurven
--------------------------------------------------

- Delay
- Attack
- Hold
- Decay
- Sustain
- Release
- Hüllkurvenintensität
- Hüllkurvenziel
- Lautstärke-Hüllkurve
- Filter-Hüllkurve
- Resonanz-Hüllkurve
- Tonhöhen-Hüllkurve, soweit unterstützt

Die Hüllkurve wird grafisch dargestellt.

--------------------------------------------------
10.3 Filter
--------------------------------------------------

- Tiefpass
- Hochpass
- Bandpass
- Bandsperre
- Weitere verfügbare Filtertypen
- Cutoff
- Resonanz
- Filtersteilheit, soweit unterstützt
- Filtermodulation
- Filter-Hüllkurve

--------------------------------------------------
10.4 LFO
--------------------------------------------------

- Geschwindigkeit
- Intensität
- Wellenform
- Phase
- Verzögerung
- Synchronisation
- Modulationsziel
- Mehrere LFOs, soweit unterstützt

--------------------------------------------------
10.5 Tonhöhe und Stimmen
--------------------------------------------------

- Pitch
- Pitch-Bend
- Portamento
- Glide
- Monophonie
- Polyphonie
- Unisono
- Stimmenanzahl
- Verstimmung
- Artikulation
- Anschlagsabhängigkeit

--------------------------------------------------
10.6 Instrumentenschichten
--------------------------------------------------

NEXUS kann komplexere Instrumente aus mehreren
einzelnen Klangerzeugern zusammensetzen.

Beispiele:

- Subbass und verzerrter Bass
- Streicher und synthetischer Pad
- Kick und metallischer Anschlag
- Rauschen und steigender Synthesizer
- Drone und dissonante Obertöne

Falls LMMS keine gemeinsame Instrumentenschicht
für den gewählten Anwendungsfall bereitstellt,
wird das Klanginstrument über synchronisierte
Einzelspuren umgesetzt.

Alle zugehörigen Spuren bleiben als logische
Instrumentengruppe in NEXUS adressierbar.


==================================================
11. PLUGIN-INTEGRATION
==================================================

Die vorhandenen LMMS-Instrumente werden vollständig
erfasst und schrittweise integriert.

--------------------------------------------------
11.1 Priorisierte Instrumente
--------------------------------------------------

PRIORITÄT 1:

- Triple Oscillator
- Kicker
- AudioFileProcessor
- Sf2Player

PRIORITÄT 2:

- Monstro
- ZynAddSubFx

PRIORITÄT 3:

- BitInvader
- FreeBoy
- NEScaline
- SID
- Organic
- Mallets
- LB302
- OpulenZ
- Watsyn
- Vibed

PRIORITÄT 4:

- VeSTige
- Kompatible externe VST-Instrumente
- Weitere lokal installierte Instrumente

Diese Liste beschreibt den vorgesehenen Umfang.

Welche Instrumente tatsächlich installiert,
kompatibel und vollständig steuerbar sind,
wird in der Bestandsaufnahme festgestellt.

--------------------------------------------------
11.2 Triple Oscillator
--------------------------------------------------

Verwendung:

- Bass
- Lead
- Riser
- Sweep
- Drone
- Elektronische Geräusche
- Synthesizer-Grundklänge

Der Triple Oscillator dient als erster vollständiger
Referenzadapter für die Synthese-Engine.

--------------------------------------------------
11.3 Monstro
--------------------------------------------------

Verwendung:

- Komplexere Modulation
- Experimentelle Klänge
- Aggressive Synthesizer
- Mehrschichtige elektronische Sounds

--------------------------------------------------
11.4 ZynAddSubFx
--------------------------------------------------

Verwendung:

- Atmosphärische Pads
- Orchestrale Klangflächen
- Komplexe Synthese
- Vielschichtige Instrumente

Zunächst werden vorhandene Presets unterstützt.

Eine tiefere Parametersteuerung erfolgt erst,
nachdem das interne Speicherformat zuverlässig
gelesen und geschrieben werden kann.

--------------------------------------------------
11.5 Sf2Player
--------------------------------------------------

Verwendung:

- Klavier
- Orchester
- Streicher
- Gitarren
- Blasinstrumente
- Schlagzeug
- Weitere SoundFont-Instrumente

Funktionen:

- SoundFont-Datei auswählen
- Bank auswählen
- Programm auswählen
- Instrument auswählen
- Lautstärke
- Panorama
- Tonhöhe
- Pluginabhängige Einstellungen
- Hörproben

--------------------------------------------------
11.6 Kicker
--------------------------------------------------

Verwendung:

- Elektronische Bassdrums
- Percussion
- Tieffrequente Impulse

--------------------------------------------------
11.7 AudioFileProcessor
--------------------------------------------------

Verwendung:

- Samples
- Drum-Samples
- Eigene Aufnahmen
- Soundeffekte
- Tonal spielbare Audiodateien


==================================================
12. SAMPLE-EDITOR
==================================================

Der Sample-Editor verwaltet und bearbeitet
vorhandene Audiodateien.

Funktionen:

- Sample importieren
- Wellenform anzeigen
- Sample anhören
- Startpunkt setzen
- Endpunkt setzen
- Sample trimmen
- Loop-Bereich festlegen
- Lautstärke verändern
- Fade-in
- Fade-out
- Rückwärtswiedergabe
- Tonhöhe verändern
- Normalisierung
- Stille entfernen
- Sample schneiden
- Sample duplizieren
- Sample kategorisieren
- Sample ersetzen
- Mono/Stereo-Konvertierung

Soweit Funktionen nicht direkt über LMMS
bereitgestellt werden, übernimmt die vorhandene
Python-Audio-Pipeline die Verarbeitung.

Das bearbeitete Sample wird anschließend in
LMMS eingebunden.

Originalaufnahmen bleiben unverändert erhalten.


==================================================
13. MUSIKALISCHER KOMPONIST
==================================================

NEXUS erhält eine eigenständige Kompositionsschicht.

Diese übersetzt musikalische Absichten in:

- Noten
- Akkorde
- Instrumente
- Rhythmus
- Dynamik
- Arrangement
- Modulation
- Effekte

--------------------------------------------------
13.1 Musikalische Grundparameter
--------------------------------------------------

- Stilrichtung
- Genre
- Stimmung
- Tempo
- Tonart
- Taktart
- Dauer
- Komplexität
- Instrumentierung
- Rhythmusdichte
- Harmonische Spannung
- Dynamik
- Melodische Entwicklung

--------------------------------------------------
13.2 Stimmungen
--------------------------------------------------

- Fröhlich
- Traurig
- Episch
- Bedrohlich
- Unheimlich
- Melancholisch
- Mystisch
- Ruhig
- Aggressiv
- Spannend
- Hoffnungsvoll
- Dystopisch
- Fremdartig
- Erhaben
- Romantisch
- Abenteuerlich

--------------------------------------------------
13.3 Musikalische Elemente
--------------------------------------------------

- Melodie
- Gegenmelodie
- Bassline
- Akkordfolge
- Ostinato
- Arpeggio
- Drone
- Pad
- Leitmotiv
- Intro
- Übergang
- Crescendo
- Decrescendo
- Riser
- Impact
- Stinger
- Rhythmus
- Percussion
- Fill
- Outro

--------------------------------------------------
13.4 Kompositionsvarianten
--------------------------------------------------

NEXUS kann:

- Ein bestehendes Motiv weiterentwickeln
- Neue Begleitstimmen erstellen
- Harmonien ergänzen
- Rhythmus variieren
- Instrumentierung verändern
- Musikalische Spannung steigern
- Komplexität erhöhen oder reduzieren
- Einen Abschnitt verlängern
- Einen Abschnitt verkürzen
- Ein Motiv in anderer Stimmung neu interpretieren

Die KI erzeugt strukturierte musikalische Daten.

Deterministische Werkzeuge übernehmen die
eigentliche Noten- und Projektbearbeitung.


==================================================
14. MUSIKALISCHER IDEENGEBER
==================================================

NEXUS soll aktiv musikalische Möglichkeiten
anbieten können.

Der Ideengeber wird als eigenständiges Fenster
in OpenWebUI verfügbar.

--------------------------------------------------
14.1 Kontextanalyse
--------------------------------------------------

NEXUS untersucht:

- Vorhandene Instrumente
- Vorhandene Melodien
- Rhythmus
- Tonart
- Tempo
- Arrangement
- Stimmungen
- Frequenzbereiche
- Musikalische Dynamik
- Vorhandene Effekte
- Fehlende musikalische Funktionen
- Wiederholungen
- Spannungsentwicklung

--------------------------------------------------
14.2 Vorschlagskategorien
--------------------------------------------------

- Passende Instrumente
- Ergänzende Melodien
- Gegenmelodien
- Ostinatos
- Arpeggios
- Harmonien
- Übergänge
- Riser
- Downlifter
- Impacts
- Rhythmusvariationen
- Atmosphären
- Soundeffekte
- Mixerverbesserungen
- Klangverbesserungen
- Dynamikverbesserungen

--------------------------------------------------
14.3 Vorschlagsfenster
--------------------------------------------------

Beispiel:

[ ] Tiefes Streicher-Ostinato
[ ] Subbass-Drone
[ ] Metallische Percussion
[ ] Dissonante Klangfläche
[ ] Langsamer Riser
[ ] Entfernter Herzschlag
[ ] Orchestraler Impact
[ ] Rückwärts abgespielter Hall

Jeder Vorschlag enthält:

- Beschreibung
- Musikalische Wirkung
- Geeignetes Instrument
- Vorgeschlagene Position
- Geschätzte Dauer
- Hörprobe, sofern erzeugt
- Auswahlfeld

Mehrere Vorschläge können gleichzeitig ausgewählt
und als gemeinsamer Auftrag vorbereitet werden.

--------------------------------------------------
14.4 Bedienungsregeln
--------------------------------------------------

Vorschläge werden nicht ungefragt dauerhaft in
das Projekt übernommen.

Der Benutzer kann:

- Vorschlag auswählen
- Vorschlag ablehnen
- Vorschlag anhören
- Andere Variante verlangen
- Parameter verändern
- Mehrere Vorschläge kombinieren


==================================================
15. SONG-EDITOR UND ARRANGEMENT
==================================================

NEXUS erhält eine grafische Songübersicht mit
Spuren, Takten und musikalischen Abschnitten.

--------------------------------------------------
15.1 Songabschnitte
--------------------------------------------------

- Intro
- Strophe
- Refrain
- Bridge
- Break
- Aufbau
- Höhepunkt
- Drop
- Übergang
- Outro
- Benutzerdefinierte Abschnitte

--------------------------------------------------
15.2 Spurenverwaltung
--------------------------------------------------

- Spur erstellen
- Spur entfernen
- Spur duplizieren
- Spur umbenennen
- Spur verschieben
- Spur gruppieren
- Spur stummschalten
- Spur solo abspielen
- Instrument wechseln
- Mixerkanal zuweisen
- Spuren logisch organisieren

--------------------------------------------------
15.3 Pattern- und Clip-Verwaltung
--------------------------------------------------

- Pattern platzieren
- Pattern verschieben
- Pattern kopieren
- Pattern wiederholen
- Pattern verlängern
- Pattern kürzen
- Pattern aufteilen
- Clips importieren
- Clips positionieren
- Übergänge erstellen
- Musikalische Abschnitte wiederverwenden

--------------------------------------------------
15.4 Zeitsteuerung
--------------------------------------------------

- Taktposition
- Beatposition
- Step-Position
- Sekunden
- Millisekunden
- Loop-Bereich
- Marker
- Tempoverläufe
- Taktartänderungen, soweit unterstützt
- Zeitliche Ausrichtung
- Automatische Synchronisierung

--------------------------------------------------
15.5 Kontextbezogene Bearbeitung
--------------------------------------------------

Beispielprompt:

"Füge nach jedem vierten Takt ein Wolfsgeheul
ein, ohne den vorhandenen Beat zu verändern."

NEXUS muss:

1. Vorhandenes Arrangement analysieren.
2. Betroffene Taktpositionen bestimmen.
3. Geeigneten Klang erzeugen oder auswählen.
4. Eine separate Effektspur anlegen.
5. Klang an den richtigen Positionen einfügen.
6. Das bestehende Arrangement erhalten.
7. Eine Hörprobe erstellen.
8. Die Änderungen anzeigen.

--------------------------------------------------
15.6 Abnahme
--------------------------------------------------

Ein mindestens 32-taktiges Musikstück mit mehreren
Spuren, Pattern, Übergängen, Effekten und
Automationen kann vollständig erstellt und
bearbeitet werden.


==================================================
16. AUTOMATIONS-EDITOR
==================================================

Der Automations-Editor ermöglicht zeitliche
Veränderungen musikalischer Parameter.

--------------------------------------------------
16.1 Automationsziele
--------------------------------------------------

- Lautstärke
- Panorama
- Tonhöhe
- Filterfrequenz
- Resonanz
- Effektanteil
- Hall
- Delay
- Verzerrung
- LFO-Geschwindigkeit
- LFO-Intensität
- Oszillator-Lautstärke
- Tempo
- Mixerparameter
- Weitere geprüfte Plugin-Parameter

--------------------------------------------------
16.2 Kurventypen
--------------------------------------------------

- Linear
- Exponentiell
- Logarithmisch
- Sinusförmig
- Stufenförmig
- Pulsierend
- Dreieck
- Sägezahn
- Kontrollierter Zufall
- Benutzerdefiniert

Nicht direkt unterstützte Kurven werden durch
geeignete Automationspunkte angenähert.

--------------------------------------------------
16.3 Grafischer Kurveneditor
--------------------------------------------------

Funktionen:

- Automationsziel auswählen
- Startwert setzen
- Endwert setzen
- Kontrollpunkte hinzufügen
- Kontrollpunkte entfernen
- Kontrollpunkte verschieben
- Zeitbereich auswählen
- Kurve invertieren
- Kurve wiederholen
- Kurve skalieren
- Kurve kopieren
- Kurve speichern
- Kurve aus Bibliothek laden
- Automationsintensität verändern

--------------------------------------------------
16.4 Beispielprompts
--------------------------------------------------

"Öffne den Tiefpass langsam über acht Takte."

"Lass den Bass während des Refrains pulsieren."

"Erhöhe die Tonhöhe bis zum Impact."

"Lass den Hall am Ende immer stärker werden."

"Bewege den Klang langsam von links nach rechts."

--------------------------------------------------
16.5 Abnahme
--------------------------------------------------

Eine Automationskurve kann per Prompt und
anschließend grafisch bearbeitet werden.

Die Automation muss nach dem Öffnen des Projekts
in LMMS erhalten bleiben und beim Rendering
hörbar wirksam sein.


==================================================
17. MIXER UND SIGNALROUTING
==================================================

NEXUS erhält einen vollständigen Mixer-Editor
für die technisch unterstützten LMMS-Funktionen.

--------------------------------------------------
17.1 Kanalverwaltung
--------------------------------------------------

- Mixerkanal erstellen
- Mixerkanal entfernen
- Mixerkanal umbenennen
- Instrument zuweisen
- Lautstärke
- Panorama
- Mute
- Solo
- Signalpegel
- Kanalgruppen
- Signalrouting
- Send-Effekte
- Effektketten
- Masterkanal

Gruppen und Send-Funktionen werden entsprechend
der tatsächlich vorhandenen Routing-Möglichkeiten
von LMMS umgesetzt.

--------------------------------------------------
17.2 Grafische Mixeransicht
--------------------------------------------------

Jeder Kanal zeigt:

- Kanalname
- Instrumente
- Lautstärkeregler
- Panorama
- Mute
- Solo
- Effektliste
- Routing
- Pegelanzeige

Echtzeitpegel werden nur angezeigt, wenn dafür
eine echte Live-Audio-Anbindung besteht.

Andernfalls wird der Pegel aus der letzten
gerenderten Vorschau dargestellt und entsprechend
gekennzeichnet.

--------------------------------------------------
17.3 Mischvorschläge
--------------------------------------------------

NEXUS kann:

- Zu laute Spuren erkennen
- Frequenzüberschneidungen untersuchen
- Bass und Kick aufeinander abstimmen
- Lautstärkeverhältnisse vorschlagen
- Räumliche Verteilung vorschlagen
- Dynamikprobleme erkennen
- Übersteuerungen erkennen

Vorschläge werden zunächst als Änderungen
vorbereitet und nicht ungefragt übernommen.


==================================================
18. EFFEKT-EDITOR
==================================================

Die Effektsteuerung umfasst sämtliche lokal
verfügbaren und geprüften Effekt-Plugins.

--------------------------------------------------
18.1 Effektkategorien
--------------------------------------------------

- Equalizer
- Tiefpassfilter
- Hochpassfilter
- Bandpassfilter
- Kompressor
- Limiter
- Noise Gate
- Reverb
- Delay
- Chorus
- Flanger
- Phaser
- Distortion
- Saturation
- Bitcrusher
- Stereo Enhancer
- Transient Shaper
- Sidechain-Kompression
- Weitere kompatible Effekte

Nicht verfügbare Effekte werden nicht als
funktionierende Regler angeboten.

Externe Audioverarbeitung darf verwendet werden,
muss aber eindeutig als solche gekennzeichnet sein.

--------------------------------------------------
18.2 Equalizer
--------------------------------------------------

- Frequenz
- Gain
- Q-Faktor
- Filtertyp
- Low Cut
- High Cut
- Low Shelf
- High Shelf
- Bell Filter
- Frequenzband aktivieren
- Frequenzband deaktivieren

--------------------------------------------------
18.3 Kompressor
--------------------------------------------------

- Threshold
- Ratio
- Attack
- Release
- Makeup Gain
- Knee, soweit verfügbar
- Sidechain, soweit verfügbar

--------------------------------------------------
18.4 Reverb
--------------------------------------------------

- Raumgröße
- Decay
- Pre-Delay
- Damping
- Dry
- Wet
- Stereo-Breite, soweit verfügbar

--------------------------------------------------
18.5 Delay
--------------------------------------------------

- Delay-Zeit
- Feedback
- Dry/Wet
- Tempo-Synchronisation
- Stereo-Delay
- Filterung, soweit verfügbar

--------------------------------------------------
18.6 Effektketten
--------------------------------------------------

- Effekte hinzufügen
- Effekte entfernen
- Reihenfolge verändern
- Effekt aktivieren
- Effekt deaktivieren
- Bypass
- Parameter verändern
- Effektketten kopieren
- Effektketten speichern
- Effektketten laden

Beispiel:

"Mach den Bass härter, mit kurzer Hüllkurve,
leichter Sättigung und weniger tiefem Hall."

NEXUS erstellt eine konkrete Änderungsliste mit:

- Zielspur
- Betroffenem Instrument
- Alter Konfiguration
- Neuer Konfiguration
- Begründung
- Audiovorschau


==================================================
19. MUSIKALISCHE WISSENSBIBLIOTHEK
==================================================

NEXUS benötigt eine eigene, erweiterbare
Wissensgrundlage für Musikproduktion.

--------------------------------------------------
19.1 Wissensbereiche
--------------------------------------------------

W01 – Grundlagen der Musiktheorie
W02 – Rhythmus
W03 – Taktarten
W04 – Tonarten
W05 – Tonleitern
W06 – Akkorde
W07 – Harmonien
W08 – Melodiebildung
W09 – Basslines
W10 – Ostinatos
W11 – Arpeggios
W12 – Komposition
W13 – Arrangement
W14 – Instrumentenkunde
W15 – Orchestrierung
W16 – Synthese
W17 – Oszillatoren
W18 – Hüllkurven
W19 – Filter
W20 – Modulation
W21 – Klangdesign
W22 – Riser
W23 – Impact
W24 – Drones
W25 – Atmosphären
W26 – Soundeffekte
W27 – Mixing
W28 – Mastering
W29 – Audioanalyse
W30 – Dynamische Spielmusik
W31 – LMMS-Instrumente
W32 – LMMS-Effekte
W33 – LMMS-Projektstruktur
W34 – Plugin-Parameter
W35 – Musikalische Fachbegriffe
W36 – Deutsche Synonyme
W37 – Genre-Wissen
W38 – Emotionale Klanggestaltung
W39 – Sample-Verarbeitung
W40 – Audioexport

--------------------------------------------------
19.2 Fachbegriffe
--------------------------------------------------

Beispiele:

Ostinato:
Wiederkehrendes musikalisches Motiv.

Arpeggio:
Nacheinander gespielte Akkordtöne.

Riser:
Ansteigender Spannungsklang.

Downlifter:
Abfallender Übergangsklang.

Drone:
Langanhaltender Grundklang.

Stinger:
Kurzer musikalischer Akzent.

Braam:
Gewaltiger, meist tiefer Cinematic-Klang.

Leitmotiv:
Wiederkehrendes musikalisches Erkennungsthema.

Countermelody:
Ergänzende Gegenmelodie.

Crescendo:
Zunehmende Lautstärke.

Glissando:
Gleitender Tonhöhenwechsel.

Dissonanz:
Spannungsreiche Tonkombination.

Fill:
Kurzer rhythmischer Übergang.

--------------------------------------------------
19.3 Deutsche Klangbeschreibungen
--------------------------------------------------

NEXUS muss freie deutsche Klangbeschreibungen
verstehen und in technische Möglichkeiten
übersetzen können.

Beispiele:

"Dunkler":
Mögliche Absenkung hoher Frequenzen,
Tiefpassfilter, dunklere Klangquelle.

"Härter":
Mögliche stärkere Transienten, kürzere Hüllkurve,
Verzerrung oder Sättigung.

"Räumlicher":
Mögliche Hall-, Delay- oder Panoramaänderungen.

"Bedrohlicher":
Mögliche tiefere Register, Dissonanzen,
langsame Modulation oder düstere Klangfarben.

Die Zuordnungen sind kontextabhängig.

Es darf keine starre Einheitslösung für alle
Instrumente verwendet werden.

--------------------------------------------------
19.4 Wissensaktualisierung
--------------------------------------------------

Die Wissensbibliothek wird mit dem vorhandenen
OpenWebUI-Knowledge-System beziehungsweise der
NEXUS-Wissensverwaltung verbunden.

Neue Erkenntnisse aus technischen Tests können
als geprüfte Wissenseinträge übernommen werden.

Ungeprüfte KI-Ausgaben gelten nicht automatisch
als bestätigtes technisches Wissen.


==================================================
20. KLANGBIBLIOTHEK
==================================================

NEXUS erhält eine zentrale wiederverwendbare
Bibliothek für musikalische Inhalte.

--------------------------------------------------
20.1 Kategorien
--------------------------------------------------

- Drums
- Percussion
- Bass
- Synthesizer
- Orchester
- Streicher
- Blasinstrumente
- Cinematic
- Riser
- Downlifter
- Impact
- Braam
- Ostinato
- Arpeggio
- Drone
- Atmosphäre
- Science-Fiction
- Horror
- Fantasy
- Natur
- Maschinen
- Roboter
- Eigene Instrumente
- Eigene Samples
- Eigene Effektketten
- Eigene Beat-Patterns
- Eigene Automationen
- Vollständige Musikabschnitte
- Vollständige Musikstücke

--------------------------------------------------
20.2 Metadaten
--------------------------------------------------

Jeder Bibliothekseintrag enthält:

- Eindeutige ID
- Name
- Kategorie
- Beschreibung
- Tags
- Erstellungsdatum
- Änderungsdatum
- Versionsnummer
- Ursprünglichen Prompt
- Verwendete Plugins
- Plugin-Versionen
- Parameterwerte
- Noteninformationen
- BPM, sofern relevant
- Tonart, sofern relevant
- Dauer
- Audioformat
- Hörprobe
- Quelldateien
- Abhängigkeiten
- Lizenzinformationen
- Prüfergebnisse
- Freigabestatus

--------------------------------------------------
20.3 Inhaltstypen
--------------------------------------------------

1. Gerenderte Audiodatei
2. Bearbeitbares Synthesizer-Preset
3. Instrumentengruppe
4. MIDI-Pattern
5. Beat-Pattern
6. Effektkette
7. Automationskurve
8. Musikabschnitt
9. Vollständiges LMMS-Projekt

Die Inhaltstypen dürfen nicht miteinander
verwechselt werden.

--------------------------------------------------
20.4 Suchfunktionen
--------------------------------------------------

- Name
- Kategorie
- Stimmung
- Instrument
- Genre
- Klangcharakter
- Dauer
- BPM
- Tonart
- Erstellungsdatum
- Ähnlichkeit
- Projektzugehörigkeit

Beispielprompt:

"Benutze den Riser, den wir gestern erstellt
haben, aber mache ihn doppelt so lang."


==================================================
21. AUDIOVORSCHAU UND A/B-VERGLEICH
==================================================

Jede relevante Änderung soll hörbar überprüft
werden können.

--------------------------------------------------
21.1 Audioplayer
--------------------------------------------------

- Wiedergabe
- Pause
- Stopp
- Lautstärke
- Zeitposition
- Fortschrittsanzeige
- Loop
- Abschnittsauswahl
- Wellenform
- Vergleich mehrerer Varianten

--------------------------------------------------
21.2 Vorschautypen
--------------------------------------------------

- Einzelnes Instrument
- Einzelner Klang
- Beat
- Melodie
- Pattern
- Taktbereich
- Einzelne Spur
- Effektkette
- Gesamtes Arrangement
- Mastermix

--------------------------------------------------
21.3 A/B-Vergleich
--------------------------------------------------

A = Ausgangsversion
B = Bearbeitete Version

Beide Varianten verwenden nach Möglichkeit:

- Identische Noten
- Identisches Tempo
- Identischen Taktbereich
- Vergleichbare Lautheit
- Identische Render-Einstellungen

Originalpegel und lautheitsangepasster Vergleich
werden getrennt angeboten.

Dadurch soll nicht automatisch die lautere
Version als bessere Version erscheinen.

--------------------------------------------------
21.4 Freigabe
--------------------------------------------------

Nach einer Vorschau kann der Benutzer:

- Übernehmen
- Verwerfen
- Weitere Variante erstellen
- Werte verändern
- Klang speichern
- Original wiederherstellen

--------------------------------------------------
21.5 Technische Vorschau
--------------------------------------------------

Die Vorschau verwendet zunächst den vorhandenen
LMMS-Renderer.

Eine echte verzögerungsarme Live-Vorschau ist ein
erweitertes Ziel.

Falls Rendering erforderlich ist, zeigt NEXUS
den tatsächlichen Renderstatus.

Eine vorberechnete Hörprobe darf nicht als
echte Echtzeitsteuerung bezeichnet werden.


==================================================
22. AUDIOANALYSE
==================================================

NEXUS soll erzeugte Musik und Soundeffekte
technisch untersuchen können.

Vorhandene Audiowerkzeuge werden wiederverwendet.

--------------------------------------------------
22.1 Analysefunktionen
--------------------------------------------------

- Wellenform
- Frequenzspektrum
- Spektrogramm
- Peak-Pegel
- True Peak, falls messbar
- RMS
- LUFS
- Dynamik
- Transienten
- Stereo-Breite
- Phasenbeziehungen
- Stille
- Übersteuerungen
- Gleichspannungsanteil
- Dauer
- Sample-Rate
- Kanalanzahl
- Tempoabschätzung
- Tonartabschätzung
- Loop-Übergänge
- Frequenzüberschneidungen

--------------------------------------------------
22.2 Fehlererkennung
--------------------------------------------------

NEXUS erkennt beziehungsweise untersucht:

- Stille Renderings
- Beschädigte Audiodateien
- Fehlende Audiodateien
- Fehlende Samples
- Fehlende Plugins
- Übersteuerungen
- Auffällige Pegelsprünge
- Fehlerhafte Loop-Übergänge
- Ungewöhnliche Renderabbrüche
- Fehlerhafte Projektdaten

--------------------------------------------------
22.3 Verbesserungsvorschläge
--------------------------------------------------

- Lautstärke anpassen
- Frequenzkonflikte reduzieren
- Dynamik verbessern
- Bass kontrollieren
- Übersteuerungen reduzieren
- Räumlichkeit anpassen
- Übergänge verbessern
- Loop-Grenzen verbessern
- Instrumente anders verteilen

Messbare technische Probleme und subjektive
musikalische Empfehlungen werden getrennt
dargestellt.


==================================================
23. AUFNAHME UND EXTERNE AUDIOVERARBEITUNG
==================================================

NEXUS soll vorhandene Aufnahme- und
Audiobearbeitungsfunktionen nutzen können.

Funktionen:

- Mikrofon auswählen
- Aufnahme starten
- Aufnahme stoppen
- Aufnahme anhören
- Aufnahme speichern
- Aufnahme schneiden
- Aufnahme normalisieren
- Aufnahme importieren
- Aufnahme als Sample verwenden

Zusätzliche Programme und Module werden nur bei
Bedarf eingesetzt.

Beispiele:

- Applio für Voice Conversion
- Vorhandene TTS-Werkzeuge
- Audacity für geeignete Audiobearbeitung
- Python-Audiowerkzeuge
- Vorhandene Musikgenerierungsmodelle

Die LMMS-Steuerung soll diese Werkzeuge nicht
unnötig ersetzen.

LMMS bleibt auf Komposition, Synthese,
Arrangement, Effekte und Mixing spezialisiert.


==================================================
24. TECHNISCHE SYSTEMARCHITEKTUR
==================================================

Systemübersicht:

OPENWEBUI
    |
NEXUS MUSIC STUDIO
    |
MUSIKALISCHE AUFTRAGSVERARBEITUNG
    |
MUSIK-API – PORT 8770
    |
    +-- Project State Manager
    +-- Beat Engine
    +-- Composition Engine
    +-- Instrument Engine
    +-- Synthesis Engine
    +-- Plugin Registry
    +-- Sample Engine
    +-- Arrangement Engine
    +-- Automation Engine
    +-- Mixer Engine
    +-- Effects Engine
    +-- Audio Analysis Engine
    +-- Preview Engine
    +-- Sound Library Manager
    +-- Export Engine
    +-- Version Manager
    +-- Process Manager
    |
LMMS ADAPTER
    |
LMMS
    |
AUDIORENDERING UND PROJEKTSPEICHERUNG

--------------------------------------------------
24.1 Verantwortlichkeiten
--------------------------------------------------

OPENWEBUI:

- Benutzerkommunikation
- Deutsche Prompts
- Interaktive Fenster
- Vorschläge
- Freigaben
- Audiovorschau

NEXUS:

- Absichtserkennung
- Kontextverwaltung
- Musikwissen
- Auftragsplanung
- Werkzeugauswahl
- Ergebnisdarstellung

MUSIK-API:

- Strukturierte Werkzeugaufrufe
- Eingabevalidierung
- Zustandsverwaltung
- Auftragsverwaltung
- Sicherheit
- Protokollierung

LMMS-ADAPTER:

- Projekt lesen
- Projekt bearbeiten
- Projekt speichern
- Instrumente konfigurieren
- Automationen erstellen
- Rendering ausführen

AUDIO-PIPELINE:

- Analyse
- Audioverarbeitung
- Formatkonvertierung
- Vorschau
- Export


==================================================
25. MUSIK-API UND WERKZEUGE
==================================================

Die folgenden Funktionsnamen sind geplante
Schnittstellen.

Vorhandene gleichwertige Funktionen werden
wiederverwendet.

--------------------------------------------------
25.1 Projektwerkzeuge
--------------------------------------------------

get_project_state
create_project
open_project
save_project
duplicate_project
validate_project
list_tracks
get_track
create_track
update_track
delete_track
duplicate_track
get_capabilities

--------------------------------------------------
25.2 Plugin-Werkzeuge
--------------------------------------------------

list_instruments
list_effects
get_plugin_schema
get_plugin_parameters
update_plugin_parameters
list_presets
load_preset
save_preset
validate_plugin
test_plugin_render

--------------------------------------------------
25.3 Beat-Werkzeuge
--------------------------------------------------

create_beat
update_beat_step
delete_beat_step
set_step_velocity
set_step_timing
set_step_length
duplicate_pattern
generate_beat_variation
apply_swing
humanize_pattern
create_fill
save_beat_pattern

--------------------------------------------------
25.4 Kompositionswerkzeuge
--------------------------------------------------

create_melody
create_chords
create_bassline
create_ostinato
create_arpeggio
create_countermelody
edit_notes
transpose_notes
quantize_notes
humanize_notes
harmonize_melody
generate_music_variation
import_midi
export_midi

--------------------------------------------------
25.5 Klangdesign-Werkzeuge
--------------------------------------------------

create_sound
create_instrument
create_riser
create_downlifter
create_impact
create_braam
create_drone
create_pad
create_lead
create_bass
create_drum_sound
create_noise_texture
generate_sound_variation
layer_instruments

--------------------------------------------------
25.6 Sample-Werkzeuge
--------------------------------------------------

import_sample
analyze_sample
trim_sample
reverse_sample
normalize_sample
create_sample_loop
pitch_sample
convert_sample
assign_sample

--------------------------------------------------
25.7 Arrangement-Werkzeuge
--------------------------------------------------

arrange_song
create_song_section
move_pattern
place_pattern
repeat_pattern
place_audio_clip
create_transition
insert_sound_effect
set_tempo
set_time_signature

--------------------------------------------------
25.8 Automations-Werkzeuge
--------------------------------------------------

create_automation
update_automation
delete_automation
set_automation_points
generate_automation_curve
assign_automation_target
save_automation_preset

--------------------------------------------------
25.9 Mixer-Werkzeuge
--------------------------------------------------

create_mixer_channel
update_mixer_channel
route_mixer_channel
set_channel_volume
set_channel_pan
set_channel_mute
set_channel_solo
add_effect
update_effect
remove_effect
reorder_effects
bypass_effect
save_effect_chain

--------------------------------------------------
25.10 Analyse- und Vorschauwerkzeuge
--------------------------------------------------

analyze_audio
analyze_mix
analyze_spectrum
detect_clipping
detect_silence
analyze_loop
render_preview
render_track
render_pattern
compare_versions
suggest_mix_improvements
suggest_music_elements
suggest_instruments
suggest_sound_design

--------------------------------------------------
25.11 Bibliothekswerkzeuge
--------------------------------------------------

search_sound_library
save_sound
save_instrument
save_pattern
save_effect_chain
save_automation
load_library_item
update_library_metadata
create_library_variation

--------------------------------------------------
25.12 Verwaltungswerkzeuge
--------------------------------------------------

create_project_version
list_project_versions
restore_project_version
undo_change
redo_change
get_job_status
cancel_job
retry_job
approve_change
reject_change
export_project
export_audio
export_stems

--------------------------------------------------
25.13 API-Regeln
--------------------------------------------------

Alle Werkzeuge erhalten:

- Eindeutigen Namen
- Dokumentierte Beschreibung
- Festes Eingabeschema
- Festes Ausgabeschema
- Parametervalidierung
- Fehlercodes
- Berechtigungsprüfung
- Zustandsprüfung
- Protokollierung

Die KI darf keine beliebigen, nicht geprüften
Systembefehle oder Plugin-Parameter ausführen.

Schreibende Aufträge enthalten mindestens:

- Projekt-ID
- Erwartete Projektversion
- Zielobjekt-ID
- Operation
- Parameter
- Auftrags-ID

Doppelte Auftragsübermittlungen dürfen nicht
unbeabsichtigt doppelte Änderungen verursachen.


==================================================
26. GENERISCHE PLUGIN-REGISTRY
==================================================

Die Plugin-Registry ist eine zentrale Grundlage
für die vollständige LMMS-Integration.

Sie verhindert, dass alle Plugins einzeln
vollständig in die Benutzeroberfläche
einprogrammiert werden müssen.

--------------------------------------------------
26.1 Plugin-Metadaten
--------------------------------------------------

- Plugin-ID
- Anzeigename
- Plugin-Typ
- Version
- Hersteller
- Installationspfad
- Unterstützte Funktionen
- Unterstützte Presets
- Dateiformat
- Abhängigkeiten
- Prüfergebnisse
- Kompatibilitätsstatus

--------------------------------------------------
26.2 Parameter-Metadaten
--------------------------------------------------

- Eindeutige Parameter-ID
- Interne Kennung
- Anzeigename
- Deutsche Bezeichnung
- Beschreibung
- Datentyp
- Einheit
- Minimalwert
- Maximalwert
- Standardwert
- Schrittweite
- Auswahlmöglichkeiten
- Logarithmische oder lineare Skalierung
- Speicherformat
- Automatisierbarkeit
- Lesbarkeit
- Schreibbarkeit
- Renderfähigkeit
- Deutsche Synonyme
- Englische Synonyme
- Abhängigkeiten
- Validierungsregeln
- Empfohlenes UI-Element

--------------------------------------------------
26.3 UI-Generierung
--------------------------------------------------

Aus der Plugin-Registry werden automatisch
geeignete Bedienelemente erzeugt:

- Slider
- Drehregler
- Zahlenfelder
- Checkboxen
- Auswahlmenüs
- Wellenformauswahl
- Hüllkurven
- Automationskurven
- Presetauswahl

--------------------------------------------------
26.4 Unterstützungsstatus
--------------------------------------------------

STUFE 0 – UNBEKANNT

Plugin wurde erkannt, aber noch nicht untersucht.

STUFE 1 – LESBAR

Plugin-Zustand kann zuverlässig gelesen werden.

STUFE 2 – SCHREIBBAR

Geprüfte Parameter können verändert werden.

STUFE 3 – RENDERFÄHIG

Geänderte Konfiguration erzeugt gültiges Audio.

STUFE 4 – AUTOMATISIERBAR

Geprüfte Parameter können automatisiert werden.

STUFE 5 – VOLLSTÄNDIG INTEGRIERT

Alle für den Adapter definierten und technisch
erschließbaren Funktionen sind geprüft.

Nicht getestete Parameter bleiben gesperrt.

--------------------------------------------------
26.5 Plugin-Prüfverfahren
--------------------------------------------------

1. Referenzprojekt erzeugen.
2. Plugin mit Standardwerten speichern.
3. Einzelnen Parameter manuell verändern.
4. Projektdateien vergleichen.
5. Interne Kennung feststellen.
6. Datentyp feststellen.
7. Wertebereich untersuchen.
8. Testweise schreiben.
9. Projekt erneut öffnen.
10. Gespeicherten Wert kontrollieren.
11. Audio rendern.
12. Hörbare beziehungsweise messbare Änderung prüfen.
13. Grenzen und Fehlerfälle testen.
14. Ergebnisse dokumentieren.
15. Registry aktualisieren.


==================================================
27. TECHNISCHE STEUERUNGSEBENEN
==================================================

Da nicht vorausgesetzt werden kann, dass LMMS
eine vollständige externe Echtzeit-API besitzt,
wird die Integration in drei Ebenen aufgebaut.

--------------------------------------------------
27.1 Ebene 1 – Projektbasierte Steuerung
--------------------------------------------------

- MMP-Projekte lesen
- MMP-Projekte schreiben
- MMPZ-Projekte verarbeiten
- Presets lesen
- Presets schreiben
- Noten bearbeiten
- Pattern bearbeiten
- Automationen bearbeiten
- Effekte bearbeiten
- Projekte rendern

Unbekannte Inhalte müssen bei einer Bearbeitung
erhalten bleiben.

--------------------------------------------------
27.2 Ebene 2 – Spezialisierte Adapter
--------------------------------------------------

Spezialisierte Adapter für:

- Komplexe Synthesizer
- SoundFonts
- Sample-Instrumente
- Externe Plugins
- Effektzustände
- Nicht generisch speicherbare Parameter

--------------------------------------------------
27.3 Ebene 3 – Erweiterte LMMS-Bridge
--------------------------------------------------

Langfristige mögliche Erweiterung:

- Live-Parametersteuerung
- Live-Projektzustand
- Echtzeit-Pegel
- Transportsteuerung
- Direkte Wiedergabe
- Sofortige Parameteränderungen
- Live-Synchronisation
- Erweiterter Plugin-Zugriff

Falls erforderlich, wird untersucht, ob dafür
eine eigene Bridge oder eine Anpassung des
LMMS-Quellcodes erforderlich ist.

Diese Ebene wird erst implementiert, wenn
die bisherigen Steuerungsmöglichkeiten
nachweislich nicht ausreichen.

GUI-Automatisierung ist lediglich eine klar
gekennzeichnete Ausweichlösung und kein Ersatz
für zuverlässige strukturierte Schnittstellen.


==================================================
28. PROZESS- UND STARTVERWALTUNG
==================================================

Die bestehende zentrale NEXUS-Starter-Architektur
bleibt erhalten.

Der Benutzer soll keine zusätzlichen Programme
manuell starten müssen.

--------------------------------------------------
28.1 Startablauf
--------------------------------------------------

1. Benutzer erteilt Musikauftrag.
2. NEXUS analysiert benötigte Komponenten.
3. NEXUS prüft vorhandene Prozesse.
4. Fehlende benötigte Dienste starten.
5. Bereits laufende Dienste wiederverwenden.
6. Erreichbarkeit prüfen.
7. Plugin- und Projektzustand laden.
8. Auftrag ausführen.
9. Hörprobe erzeugen.
10. Ergebnis in OpenWebUI anzeigen.

--------------------------------------------------
28.2 Beenden
--------------------------------------------------

1. Prüfen, ob weitere Aufträge laufen.
2. Projektzustand sichern.
3. Zwischenergebnisse sichern.
4. Renderer geordnet beenden.
5. Selbst gestartete Prozesse beenden.
6. Nicht mehr benötigte Ressourcen freigeben.
7. Abschlussstatus speichern.

Manuell gestartete Programme dürfen nicht
ungefragt geschlossen werden.

Ungespeicherte Änderungen müssen geschützt werden.

--------------------------------------------------
28.3 Fehlerbehandlung
--------------------------------------------------

- Startfehler erkennen
- Portkonflikte erkennen
- Fehlende Prozesse erkennen
- Abstürze erkennen
- Zeitüberschreitungen behandeln
- Renderfehler melden
- Fehlende Plugins melden
- Fehlende Samples melden
- Wiederholbare Aufträge erneut ausführen
- Defekte Aufträge kontrolliert abbrechen
- Zwischenergebnisse sichern

Keine Erfolgsmeldung ohne überprüftes Ergebnis.


==================================================
29. PROJEKTZUSTAND UND SYNCHRONISATION
==================================================

NEXUS verwendet einen zentralen, versionierten
Projektzustand.

Alle Editoren und Prompts greifen auf diesen
Zustand zu.

--------------------------------------------------
29.1 Gemeinsames Datenmodell
--------------------------------------------------

- Projekt
- Spuren
- Instrumente
- Instrumentengruppen
- Pattern
- Noten
- Steps
- Audio-Clips
- Mixerkanäle
- Effekte
- Automationen
- Abschnitte
- Marker
- Samples
- Presets
- Bibliothekseinträge
- Vorschauen
- Projektversionen

Jedes relevante Objekt besitzt:

- Eindeutige ID
- Objekt-Typ
- Projektzugehörigkeit
- Änderungsstand
- Referenzen
- Validierungsstatus

--------------------------------------------------
29.2 Prompt- und UI-Synchronisation
--------------------------------------------------

Beispiel:

1. Benutzer erstellt einen Beat per Prompt.
2. Beat erscheint im Step-Sequenzer.
3. Benutzer verändert einzelne Steps.
4. Änderungen werden an die Musik-API übertragen.
5. Projektzustand wird aktualisiert.
6. Benutzer erteilt einen Folgeprompt.
7. NEXUS verwendet den aktualisierten Zustand.
8. Der Editor zeigt die neue Version.

--------------------------------------------------
29.3 Konfliktbehandlung
--------------------------------------------------

Falls ein Projekt gleichzeitig in LMMS manuell
bearbeitet oder gespeichert wird:

- Dateistand prüfen
- Projektversion prüfen
- Änderungen erkennen
- Veraltete Schreibvorgänge blockieren
- Betroffene Objekte erneut einlesen
- Konflikte anzeigen
- Sichere Zusammenführung nur bei eindeutig
  unabhängigen Änderungen erlauben

Ungespeicherte Änderungen im laufenden LMMS
können nicht allein durch Lesen der Projektdatei
erkannt werden.

Solange keine Live-Bridge existiert, wird deshalb
nicht ungefragt in gleichzeitig manuell
bearbeitete Projektdateien geschrieben.


==================================================
30. VERSIONIERUNG UND SICHERHEIT
==================================================

--------------------------------------------------
30.1 Änderungsverlauf
--------------------------------------------------

Jede Änderung protokolliert:

- Zeitpunkt
- Auftrags-ID
- Benutzerauftrag
- Betroffenes Projekt
- Betroffene Spur
- Betroffenes Plugin
- Ausgangswerte
- Zielwerte
- Ausführungsstatus
- Fehler
- Vorschau
- Freigabestatus

--------------------------------------------------
30.2 Projektversionen
--------------------------------------------------

- Originalversion
- Arbeitsversion
- Vorschauversion
- Freigegebene Version
- Archivversion

--------------------------------------------------
30.3 Schreibverfahren
--------------------------------------------------

1. Aktuellen Projektzustand prüfen.
2. Änderungen vorbereiten.
3. Temporäre Projektversion erstellen.
4. Änderungen validieren.
5. Projekt erneut lesen.
6. Vorschau rendern.
7. Audioprüfung durchführen.
8. Ergebnis anzeigen.
9. Benutzerfreigabe verarbeiten.
10. Neue Projektversion sicher speichern.

Originaldateien bleiben erhalten.

--------------------------------------------------
30.4 Wiederherstellung
--------------------------------------------------

- Undo
- Redo
- Autosave
- Backups
- Projektversionen
- Letzten gültigen Zustand wiederherstellen
- Abgebrochene Aufträge erkennen
- Fortsetzbare Aufträge speichern

--------------------------------------------------
30.5 Sicherheitsregeln
--------------------------------------------------

- Lokale API absichern
- Authentifizierte Zugriffe
- Freigegebene Dateipfade
- Eingaben validieren
- Unbekannte Plugins kontrolliert testen
- Externe Dateiformate prüfen
- Keine ungeprüften Shell-Befehle
- Keine unkontrollierten Löschvorgänge
- Keine automatischen kostenpflichtigen Dienste
- Keine ungefragte Veröffentlichung
- Keine Übertragung privater Audiodateien an
  externe Anbieter ohne entsprechende Freigabe

--------------------------------------------------
30.6 Freigabestufen
--------------------------------------------------

STUFE A – LESEND

- Analysieren
- Auflisten
- Untersuchen
- Vorschläge erstellen

STUFE B – REVERSIBLE VORSCHAU

- Neue Variante erzeugen
- Temporäre Projekte bearbeiten
- Hörproben rendern

STUFE C – DAUERHAFT SPEICHERN

- Projektversion übernehmen
- Preset speichern
- Bibliothek erweitern

STUFE D – DESTRUKTIVE ÄNDERUNGEN

- Originaldateien überschreiben
- Projekte löschen
- Bibliotheksdateien löschen

Stufe D erfordert eine ausdrückliche Freigabe.


==================================================
31. EXPORT UND SPIELEPRODUKTION
==================================================

NEXUS unterstützt den Export für Musikproduktion,
Sounddesign und Spieleentwicklung.

--------------------------------------------------
31.1 Exportformate
--------------------------------------------------

- WAV
- OGG
- FLAC
- MP3
- MIDI
- MMP
- MMPZ
- Presets
- JSON-Metadaten

Nicht direkt durch LMMS unterstützte Audioformate
werden über geprüfte vorhandene Audiowerkzeuge
erzeugt.

--------------------------------------------------
31.2 Exporttypen
--------------------------------------------------

- Vollständiges Musikstück
- Einzelne Spur
- Einzelnes Instrument
- Einzelner Klang
- One-Shot
- Loop
- Musikabschnitt
- Instrumentengruppe
- Stem
- Atmosphärischer Klang
- Soundeffekt
- Dynamisches Musikpaket

--------------------------------------------------
31.3 Exportparameter
--------------------------------------------------

- Dateiformat
- Sample-Rate
- Bit-Tiefe
- Mono
- Stereo
- Zielordner
- Dateiname
- Lautstärke
- Normalisierung
- Loop-Grenzen
- Nachhall berücksichtigen
- Zusätzliche Metadaten

--------------------------------------------------
31.4 Unreal-Engine-Integration
--------------------------------------------------

Vorbereitung für:

- Sound Waves
- Sound Cues
- MetaSounds
- Audio-Loops
- Atmosphären
- Soundeffekte
- Dynamische Musiksysteme
- Mehrschichtige Kampfmusik

Die direkte Unreal-Integration erfolgt über
die vorgesehene NEXUS-Unreal-Schnittstelle.

LMMS bleibt für die musikalische Erstellung
und Klangproduktion verantwortlich.

--------------------------------------------------
31.5 Dynamische APORIA-Musik
--------------------------------------------------

NEXUS soll Musik in verschiedenen Intensitäts-
und Instrumentenschichten erstellen können.

Beispiel:

LAYER 01 – Atmosphäre
LAYER 02 – Erkundung
LAYER 03 – Leichte Bedrohung
LAYER 04 – Erhöhte Gefahr
LAYER 05 – Kampf
LAYER 06 – Schwerer Kampf
LAYER 07 – Bosskampf
LAYER 08 – Auflösung

Alle Layer verwenden abgestimmte:

- BPM
- Tonart
- Harmonische Struktur
- Taktlängen
- Loop-Grenzen
- Sample-Raten
- Synchronisationspunkte

Dadurch können Musikschichten später in Unreal
abhängig von der Spielsituation ein- und
ausgeblendet werden.

--------------------------------------------------
31.6 Stem-Export
--------------------------------------------------

Mögliche Gruppen:

- Drums
- Percussion
- Bass
- Streicher
- Blasinstrumente
- Synthesizer
- Melodie
- Atmosphäre
- Riser
- Impact
- Soundeffekte

Alle Stems müssen zeitlich synchron exportiert
werden.

Gemeinsam verwendete dynamische Master-Effekte
oder Sidechain-Routings können dazu führen,
dass einzeln exportierte Stems nicht exakt dem
Summensignal entsprechen.

Solche Abweichungen werden geprüft und
dokumentiert.


==================================================
32. KONTROLLIERTES LERNEN UND VERBESSERN
==================================================

NEXUS soll aus der Zusammenarbeit mit dem
Benutzer lernen können.

--------------------------------------------------
32.1 Lernbare Präferenzen
--------------------------------------------------

- Bevorzugte Genres
- Bevorzugte Instrumente
- Bevorzugte Stimmungen
- Bevorzugte Klangfarben
- Häufig verwendete Presets
- Bevorzugte Tempi
- Bevorzugte Effektketten
- Bevorzugte musikalische Strukturen
- Wiederkehrende Klangbeschreibungen
- Projektbezogene Fachbegriffe

--------------------------------------------------
32.2 Technische Erkenntnisse
--------------------------------------------------

- Erfolgreiche Plugin-Konfigurationen
- Erfolgreiche Klangrezepte
- Fehlerhafte Parameterkombinationen
- Bekannte Plugin-Grenzen
- Erfolgreiche Render-Einstellungen
- Wiederkehrende Fehler
- Geprüfte Problemlösungen

--------------------------------------------------
32.3 Kontrollierte Weiterentwicklung
--------------------------------------------------

NEXUS darf:

- Verbesserungen vorschlagen
- Neue Klangrezepte vorbereiten
- Wissenseinträge vorbereiten
- Fehlende Adapter erkennen
- Erweiterungsbedarf dokumentieren
- Tests für neue Funktionen vorschlagen

NEXUS darf nicht ungeprüft:

- Sicherheitsregeln verändern
- Berechtigungen erweitern
- Produktionscode überschreiben
- Unbekannte Plugins installieren
- Ungeprüfte technische Erkenntnisse als
  bestätigtes Wissen übernehmen

Neue technische Änderungen durchlaufen
die vorgesehenen Planungs-, Prüfungs- und
Freigabestufen.


==================================================
33. BAUPHASEN UND ARBEITSPAKETE
==================================================

Gesamtumfang:

8 Bauphasen
40 Arbeitspakete

F01 – Technische Grundlage
F02 – Beat und Komposition
F03 – Synthese und Klangdesign
F04 – Arrangement und Automation
F05 – Mixer und Audioanalyse
F06 – OpenWebUI-Bedienoberflächen
F07 – Musikwissen und Assistenz
F08 – Integration und Gesamtabnahme


==================================================
F01 – TECHNISCHE GRUNDLAGE
==================================================

AP01 – Bestandsaufnahme

Aufgaben:

- Bestehende Musik-API untersuchen
- Vorhandene Werkzeuge erfassen
- Projektstruktur erfassen
- Renderer untersuchen
- Startmechanismen prüfen
- Funktionsfähige Komponenten identifizieren
- Fehler und Einschränkungen dokumentieren
- Vorhandene OpenWebUI-Integration prüfen

Abnahme:

- Vollständiger Ist-Stand vorhanden
- Keine unnötigen Neuimplementierungen geplant
- Bestehende Funktionen durch Tests bestätigt

--------------------------------------------------

AP02 – LMMS- und Plugin-Inventar

Aufgaben:

- LMMS-Version feststellen
- Instrumente erfassen
- Effekte erfassen
- Presets erfassen
- SoundFonts erfassen
- Samples erfassen
- Kommandozeilenfunktionen prüfen
- Plugin-Kompatibilität dokumentieren

Abnahme:

- Maschinenlesbares Plugin-Inventar
- Reproduzierbare Bestandsaufnahme
- Unterstützungsstatus pro Plugin

--------------------------------------------------

AP03 – Projektleser und Projektwriter

Aufgaben:

- Projektstruktur untersuchen
- Spuren lesen
- Instrumente lesen
- Pattern lesen
- Noten lesen
- Mixer lesen
- Automationen lesen
- Unbekannte Daten erhalten
- Stabile IDs integrieren
- Schreiboperationen validieren

Abnahme:

- Unverändertes Projekt kann verlustfrei
  hinsichtlich seiner Funktion erneut gespeichert
  und geöffnet werden.
- Gezielte Änderungen betreffen ausschließlich
  vorgesehene Objekte.

--------------------------------------------------

AP04 – Plugin-Registry

Aufgaben:

- Registry-Datenmodell erstellen
- Parameter-Metadaten definieren
- Wertevalidierung implementieren
- Unterstützungsstufen implementieren
- Referenzadapter entwickeln
- Automatische UI-Definitionen vorbereiten

Abnahme:

- Geprüfte Parameter werden korrekt angezeigt.
- Ungültige Werte werden abgelehnt.
- Nicht unterstützte Parameter bleiben gesperrt.

--------------------------------------------------

AP05 – Prozessverwaltung und Sicherheit

Aufgaben:

- Automatischer Start
- Prozessüberwachung
- Geordnetes Beenden
- Backups
- Projektversionen
- Recovery
- Dateisperren
- API-Sicherheit

Abnahme:

- Automatischer Start funktioniert.
- Manuell gestartete Prozesse bleiben geschützt.
- Fehlgeschlagene Änderungen beschädigen
  das Originalprojekt nicht.

--------------------------------------------------
F01 GESAMTABNAHME
--------------------------------------------------

Bestehende Projekte können zuverlässig gelesen,
gezielt bearbeitet, gespeichert und gerendert
werden.

Eine überprüfte technische Grundlage für die
weiteren Bauphasen ist vorhanden.


==================================================
F02 – BEAT UND KOMPOSITION
==================================================

AP06 – Step-Sequenzer

Aufgaben:

- Beat-Datenmodell
- Tickfelder
- Pattern-Erstellung
- Steps bearbeiten
- Instrumentenzuweisung
- Tempo und Taktart
- Erste OpenWebUI-Oberfläche

Abnahme:

- Ein Beat kann per Prompt und Tickfeld erstellt
  und bearbeitet werden.
- Das Ergebnis ist in LMMS hörbar.

--------------------------------------------------

AP07 – Erweiterte Rhythmusfunktionen

Aufgaben:

- Swing
- Humanisierung
- Mikrotiming
- Anschlagstärke
- Rolls
- Fills
- Pattern-Variationen
- Reproduzierbarer Zufall

Abnahme:

- Mehrere hörbar unterschiedliche Beat-Varianten
  können erzeugt werden.

--------------------------------------------------

AP08 – Piano-Roll

Aufgaben:

- Noten-Datenmodell
- Grafischer Editor
- Notenbearbeitung
- Quantisierung
- Transponierung
- MIDI-Verarbeitung
- Synchronisation mit Prompts

Abnahme:

- Manuelle und promptbasierte Notenänderungen
  sind konsistent und bleiben nach Speicherung
  erhalten.

--------------------------------------------------

AP09 – Tonarten, Akkorde und Melodien

Aufgaben:

- Tonleitern
- Akkordgenerator
- Melodiegenerator
- Harmonisierung
- Akkordprogressionen
- Voice Leading
- Musikalische Variationen

Abnahme:

- Mehrstimmige musikalische Motive können
  erzeugt und gezielt verändert werden.

--------------------------------------------------

AP10 – Musikalische Generatoren

Aufgaben:

- Ostinato-Generator
- Arpeggio-Generator
- Bassline-Generator
- Gegenmelodien
- Wiederkehrende Motive
- Rhythmische Entwicklungen

Abnahme:

- Ein Ostinato, eine Bassline und ein Arpeggio
  können aus deutschen Prompts erzeugt werden.

--------------------------------------------------
F02 GESAMTABNAHME
--------------------------------------------------

NEXUS kann Beats, Melodien, Akkorde und
wiederkehrende musikalische Motive erzeugen
und grafisch bearbeiten.


==================================================
F03 – SYNTHESE UND KLANGDESIGN
==================================================

AP11 – Triple-Oscillator-Integration

Aufgaben:

- Oszillatoren
- Wellenformen
- Tonhöhe
- Verstimmung
- Lautstärke
- Filter
- Hüllkurven
- Modulation
- Presets
- Renderprüfung

Abnahme:

- Eigene Synthesizer-Klänge können vollständig
  anhand der geprüften Parameter erstellt werden.

--------------------------------------------------

AP12 – Weitere native Synthesizer

Aufgaben:

- Kicker
- Monstro
- ZynAddSubFx
- Weitere lokal verfügbare Instrumente
- Plugin-spezifische Adapter
- Automatische Parameteroberflächen

Abnahme:

- Priorisierte Instrumente besitzen geprüfte
  Adapter und dokumentierte Funktionsgrenzen.

--------------------------------------------------

AP13 – SoundFonts und Samples

Aufgaben:

- Instrumentenbrowser
- SoundFont-Banken
- SoundFont-Programme
- AudioFileProcessor
- Sample-Import
- Sample-Bearbeitung
- Loop-Funktionen
- Hörproben

Abnahme:

- SoundFont- und Sample-Instrumente können
  ausgewählt, verändert und gespeichert werden.

--------------------------------------------------

AP14 – Klanggeneratoren

Aufgaben:

- Riser
- Downlifter
- Impact
- Braam
- Drone
- Pad
- Bass
- Lead
- Drum-Sounds
- Spiel-Soundeffekte

Abnahme:

- Selbst synthetisierte Klänge können per Prompt
  erstellt und anschließend verändert werden.

--------------------------------------------------

AP15 – Instrumente und Presets

Aufgaben:

- Eigene Instrumente speichern
- Instrumentenschichten
- Preset-Export
- Preset-Import
- Klangvariationen
- Metadaten
- Wiederverwendung

Abnahme:

- Ein eigener Klang kann in einem anderen
  Projekt vollständig wiederverwendet werden.

--------------------------------------------------
F03 GESAMTABNAHME
--------------------------------------------------

NEXUS kann neue Klänge synthetisieren und
vorhandene Instrumente gezielt gestalten.


==================================================
F04 – ARRANGEMENT UND AUTOMATION
==================================================

AP16 – Song-Editor

Aufgaben:

- Zeitachse
- Songabschnitte
- Spurenübersicht
- Taktbereiche
- Marker
- Erste grafische Ansicht

Abnahme:

- Vorhandene Musikprojekte können vollständig
  zeitlich dargestellt werden.

--------------------------------------------------

AP17 – Pattern- und Clip-Verwaltung

Aufgaben:

- Pattern platzieren
- Pattern verschieben
- Pattern wiederholen
- Audio-Clips platzieren
- Spuren gruppieren
- Abschnittsbezogene Bearbeitung

Abnahme:

- Ein gezielter Auftrag verändert ausschließlich
  den gewünschten musikalischen Abschnitt.

--------------------------------------------------

AP18 – Automations-Engine

Aufgaben:

- Automationsziele
- Automationspunkte
- Parameterzuweisungen
- Zeitbereiche
- Speicherung
- Renderprüfung

Abnahme:

- Automatisierte Parameteränderungen sind nach
  dem Rendern hörbar beziehungsweise messbar.

--------------------------------------------------

AP19 – Modulations- und Kurveneditor

Aufgaben:

- Lineare Kurven
- Exponentielle Kurven
- Logarithmische Kurven
- Pulsierende Kurven
- Benutzerdefinierte Kurven
- LFO-Integration

Abnahme:

- Automationskurven können grafisch und
  per Prompt bearbeitet werden.

--------------------------------------------------

AP20 – Übergänge und Songentwicklung

Aufgaben:

- Riser platzieren
- Impacts platzieren
- Übergänge erstellen
- Musikalische Spannung entwickeln
- Songabschnitte variieren
- Dynamik aufbauen

Abnahme:

- Ein vollständiges 32-taktiges Musikstück
  mit mehreren Übergängen kann erzeugt werden.

--------------------------------------------------
F04 GESAMTABNAHME
--------------------------------------------------

NEXUS kann vollständige Arrangements erstellen,
bearbeiten und zeitlich automatisieren.


==================================================
F05 – MIXER UND AUDIOANALYSE
==================================================

AP21 – Mixer und Routing

Aufgaben:

- Kanäle
- Lautstärke
- Panorama
- Mute
- Solo
- Signalrouting
- Masterkanal

Abnahme:

- Instrumente können gezielt unterschiedlichen
  Mixerkanälen zugeordnet werden.

--------------------------------------------------

AP22 – Effekt-Registry

Aufgaben:

- Effekte erfassen
- Parameter prüfen
- Effektketten erstellen
- Effekt-Reihenfolge
- Bypass
- Presets

Abnahme:

- Geprüfte Effekte können vollständig innerhalb
  ihres unterstützten Parameterumfangs gesteuert
  werden.

--------------------------------------------------

AP23 – Erweiterte Klangbearbeitung

Aufgaben:

- Equalizer
- Kompression
- Dynamik
- Hall
- Delay
- Verzerrung
- Räumlichkeit
- Weitere verfügbare Effekte

Abnahme:

- Ein Instrument kann gezielt klanglich
  verändert werden, ohne seine Noten zu ändern.

--------------------------------------------------

AP24 – Audioanalyse

Aufgaben:

- Wellenform
- Frequenzspektrum
- Pegel
- Lautheit
- Dynamik
- Transienten
- Stilleerkennung
- Loop-Prüfung

Abnahme:

- Fehlerhafte und übersteuerte Renderings werden
  anhand definierter Prüfregeln erkannt.

--------------------------------------------------

AP25 – Vorschau und Vergleich

Aufgaben:

- Abschnittsrendering
- A/B-Vergleich
- Lautheitsvergleich
- Audioplayer
- Varianten
- Verbesserungsvorschläge

Abnahme:

- Ausgangs- und Bearbeitungsversion können
  getrennt angehört und verglichen werden.

--------------------------------------------------
F05 GESAMTABNAHME
--------------------------------------------------

NEXUS kann Musik mischen, Effekte anwenden,
Ergebnisse analysieren und vergleichen.


==================================================
F06 – OPENWEBUI-BEDIENOBERFLÄCHEN
==================================================

AP26 – NEXUS Music Studio

Aufgaben:

- Zentrale Übersicht
- Navigation
- Projektinformationen
- Schnellansicht
- Expertenansicht
- Sichere API-Anbindung

Abnahme:

- Alle vorhandenen Musikfunktionen sind über
  die zentrale Oberfläche erreichbar.

--------------------------------------------------

AP27 – Beat-Editor und Piano-Roll

Aufgaben:

- Interaktive Tickfelder
- Notenraster
- Instrumentenauswahl
- Mehrfachbearbeitung
- Synchronisation
- Vorschau
- Bedienbarkeit

Abnahme:

- Beat- und Noteneditor können unabhängig
  vom direkten LMMS-Fenster genutzt werden.

--------------------------------------------------

AP28 – Klangdesigner und Plugin-Regler

Aufgaben:

- Klangkategorien
- Schnellparameter
- Expertenparameter
- Oszillatoransicht
- Hüllkurvenansicht
- Dynamische Plugin-Oberfläche
- Presetauswahl

Abnahme:

- Eigene Klänge können per Prompt erzeugt
  und anschließend grafisch verändert werden.

--------------------------------------------------

AP29 – Arrangement, Mixer und Automation

Aufgaben:

- Grafische Zeitachse
- Songabschnitte
- Mixeransicht
- Effektketten
- Kurveneditor
- Parameteränderungen

Abnahme:

- Die wichtigsten Produktionsfunktionen
  sind direkt in OpenWebUI bedienbar.

--------------------------------------------------

AP30 – Bibliothek und Vorschau

Aufgaben:

- Klangbibliothek
- Instrumentenbrowser
- Audioplayer
- A/B-Vergleich
- Versionsverwaltung
- Freigabefunktionen
- Exportansicht

Abnahme:

- Klänge können gesucht, angehört, bearbeitet,
  übernommen und exportiert werden.

--------------------------------------------------
F06 GESAMTABNAHME
--------------------------------------------------

OpenWebUI bildet eine gemeinsame Benutzeroberfläche
für alle geprüften Musikfunktionen.

Die ersten UI-Komponenten werden nicht erst nach
F05 begonnen, sondern bereits parallel zu den
zugehörigen Funktionspaketen entwickelt.


==================================================
F07 – MUSIKWISSEN UND ASSISTENZ
==================================================

AP31 – Musikalische Fachbegriffe

Aufgaben:

- Deutsche Fachbegriffe
- Englische Fachbegriffe
- Synonyme
- Freie Klangbeschreibungen
- Wissensstruktur
- Kontextbezogene Interpretation

Abnahme:

- NEXUS versteht musikalische Begriffe und
  einfache deutsche Beschreibungen.

--------------------------------------------------

AP32 – Instrumenten- und Klangwissen

Aufgaben:

- Instrumentenkunde
- Synthesewissen
- Klangrezepte
- Plugin-Wissen
- Preset-Wissen
- Instrumentenzuordnung

Abnahme:

- NEXUS kann geeignete verfügbare Instrumente
  für einen gewünschten Klang auswählen.

--------------------------------------------------

AP33 – Genre- und Kompositionswissen

Aufgaben:

- Genre-Eigenschaften
- Musikalische Stimmungen
- Rhythmus
- Harmonien
- Arrangement
- Spannungsentwicklung
- Dynamische Spielmusik

Abnahme:

- NEXUS kann musikalisch unterscheidbare
  stilbezogene Kompositionen vorbereiten.

--------------------------------------------------

AP34 – Kontextabhängige Vorschläge

Aufgaben:

- Projektanalyse
- Instrumentenvorschläge
- Musikalische Elemente
- Klangvorschläge
- Übergänge
- Mixerverbesserungen

Abnahme:

- Vorschläge berücksichtigen den aktuellen
  Projektzustand und vorhandene Instrumente.

--------------------------------------------------

AP35 – Kontrolliertes Lernen

Aufgaben:

- Nutzerpräferenzen
- Freigegebene Klangrezepte
- Korrekturen
- Erfolgreiche Konfigurationen
- Fehlerwissen
- Wissensaktualisierung

Abnahme:

- Bestätigte Präferenzen und technische
  Erkenntnisse können reproduzierbar
  wiederverwendet werden.

--------------------------------------------------
F07 GESAMTABNAHME
--------------------------------------------------

NEXUS versteht musikalische Absichten, kann
passende Vorschläge anbieten und bestätigtes
Wissen kontrolliert wiederverwenden.


==================================================
F08 – INTEGRATION UND GESAMTABNAHME
==================================================

AP36 – Zentraler Starter

Aufgaben:

- NEXUS-Starter integrieren
- Bedarfsgesteuerter Start
- Prozessverwaltung
- Geordnetes Beenden
- Wiederaufnahme
- Ressourcenverwaltung

Abnahme:

- Die Musikproduktion benötigt keine manuelle
  Startprozedur für mehrere Programme.

--------------------------------------------------

AP37 – Export und Spieleintegration

Aufgaben:

- Audioexport
- MIDI-Export
- Projekt-Export
- Stems
- Loops
- One-Shots
- Dynamische Musik-Layer
- Unreal-Übergabe vorbereiten

Abnahme:

- Musik und Soundeffekte können in den vorgesehenen
  Formaten für die Spieleproduktion exportiert
  werden.

--------------------------------------------------

AP38 – Vollständige Bibliotheksintegration

Aufgaben:

- Klangbibliothek
- Presets
- Samples
- Pattern
- Automationen
- Metadaten
- Projektübergreifende Wiederverwendung

Abnahme:

- Freigegebene Inhalte können in neuen Projekten
  gesucht und wiederverwendet werden.

--------------------------------------------------

AP39 – Langzeit-, Fehler- und Sicherheitstests

Aufgaben:

- Große Projekte
- Mehrere Aufträge
- Gleichzeitige Zugriffe
- Prozessabstürze
- Renderfehler
- Fehlende Plugins
- Fehlende Samples
- Veraltete Projektstände
- Neustart und Wiederherstellung
- Speicherverbrauch
- Sicherheitsprüfung

Abnahme:

- Definierte Fehlerszenarien werden kontrolliert
  behandelt.
- Originalprojekte bleiben geschützt.

--------------------------------------------------

AP40 – Gesamtabnahme

Aufgaben:

- Vollständige End-to-End-Tests
- Überprüfung aller Arbeitspakete
- Prüfung aller Oberflächen
- Prüfung aller Schnittstellen
- Prüfung der Dokumentation
- Offene Einschränkungen dokumentieren
- Abschlussbericht erstellen

Abnahme:

- Sämtliche als fertig definierten Funktionen
  besitzen nachvollziehbare technische
  Prüfnachweise.
- Keine offenen kritischen Fehler.
- Keine vorgetäuschten Funktionen.

--------------------------------------------------
F08 GESAMTABNAHME
--------------------------------------------------

NEXUS kann ein Musikprojekt vom ersten deutschen
Prompt bis zur bearbeitbaren Projektdatei und
zum fertigen Audioexport zuverlässig vorbereiten.


==================================================
34. BAUREIHENFOLGE UND PRIORITÄTEN
==================================================

Der Plan ist modular aufgebaut.

Die wichtigsten direkt nutzbaren Funktionen sollen
nicht erst am Ende aller Bauphasen erscheinen.

--------------------------------------------------
34.1 Erste nutzbare Ausbaustufe
--------------------------------------------------

1. Technische Bestandsaufnahme
2. Gemeinsamer Projektzustand
3. Grundlegende Plugin-Registry
4. Beat-Editor
5. Interaktive Tickfelder
6. Instrumentenauswahl
7. Audiovorschau
8. Sichere Projektspeicherung

Ziel:

Beats sofort innerhalb von OpenWebUI erstellen
und gezielt bearbeiten können.

--------------------------------------------------
34.2 Zweite nutzbare Ausbaustufe
--------------------------------------------------

1. Piano-Roll
2. Melodiegenerator
3. Akkordgenerator
4. Ostinato-Generator
5. Arpeggiator
6. Bassline-Generator
7. Erweiterter Instrumentenbrowser

Ziel:

Eigenständige musikalische Kompositionen
innerhalb von OpenWebUI erstellen können.

--------------------------------------------------
34.3 Dritte nutzbare Ausbaustufe
--------------------------------------------------

1. Triple-Oscillator-Steuerung
2. Klangdesigner
3. Riser-Generator
4. Impact-Generator
5. Drone-Generator
6. Eigene Drum-Sounds
7. Synthesizer-Regler
8. Eigene Presets

Ziel:

Eigene Klänge statt ausschließlich fertiger
Samples und Presets erzeugen können.

--------------------------------------------------
34.4 Vierte nutzbare Ausbaustufe
--------------------------------------------------

1. Song-Editor
2. Automation
3. Mixer
4. Effekte
5. Audioanalyse
6. A/B-Vergleich

--------------------------------------------------
34.5 Fünfte nutzbare Ausbaustufe
--------------------------------------------------

1. Musikalischer Ideengeber
2. Wissensbibliothek
3. Klangbibliothek
4. Kontrolliertes Lernen
5. Dynamische Spielmusik
6. Export
7. Weitere Plugin-Integration


==================================================
35. VERPFLICHTENDE ABNAHMETESTS
==================================================

T01 – Beat-Erstellung

Prompt:

"Erstelle einen bedrohlichen Beat mit 95 BPM."

Erwartung:

- Gültiges Projekt
- Beat-Pattern
- Instrumente
- Hörprobe
- Sichtbarer Beat-Editor

--------------------------------------------------

T02 – Tickfeldbearbeitung

Aktion:

Einzelnen Kick-Step deaktivieren.

Erwartung:

- Geänderter Projektzustand
- Korrekte neue Hörprobe
- Keine Veränderung anderer Steps

--------------------------------------------------

T03 – Kontextbezogener Folgeprompt

Prompt:

"Mach die Hi-Hat etwas unregelmäßiger."

Erwartung:

- Richtige Zielspur
- Geändertes Timing oder Anschlagstärke
- Andere Spuren bleiben unverändert

--------------------------------------------------

T04 – Ostinato

Prompt:

"Erstelle ein tiefes Streicher-Ostinato
in D-Moll über acht Takte."

Erwartung:

- Verfügbares Streicherinstrument
- Passende Noten
- Acht Takte
- Bearbeitbare Piano-Roll
- Hörprobe

--------------------------------------------------

T05 – Riser

Prompt:

"Erstelle einen bedrohlichen metallischen
Riser über acht Takte."

Erwartung:

- Eigene Synthese
- Geeignete Automationen
- Effektkette
- Bearbeitbare Instrumentenkonfiguration
- Hörprobe

--------------------------------------------------

T06 – Synthesizer-Nachbearbeitung

Prompt:

"Etwas weniger Resonanz und einen
längeren Ausklang."

Erwartung:

- Richtiger vorheriger Klang
- Geänderte Resonanz
- Geänderter Release-Wert oder geeignete
  gleichwertige Umsetzung
- Andere Parameter bleiben unverändert

--------------------------------------------------

T07 – Instrumentenvorschläge

Prompt:

"Welche Instrumente würden dazu passen?"

Erwartung:

- Analyse des aktuellen Musikprojekts
- Mehrere verfügbare Instrumentenvorschläge
- Musikalische Begründungen
- Keine ungefragte Projektänderung

--------------------------------------------------

T08 – Wolfsgeheul

Prompt:

"Füge nach jedem vierten Takt ein
unheimliches Wolfsgeheul ein."

Erwartung:

- Korrekte Taktpositionen
- Geeignete vorhandene oder erzeugte Klangquelle
- Separate Spur
- Vorhandener Beat bleibt erhalten
- Hörprobe

--------------------------------------------------

T09 – Arrangement

Prompt:

"Erstelle einen 32-taktigen Aufbau mit
Drone, Streichern, Bass, Percussion,
Riser und Impact."

Erwartung:

- Mehrere Spuren
- Sinnvolles Arrangement
- Übergänge
- Korrekte Songlänge
- Gültiges Rendering

--------------------------------------------------

T10 – Mixer

Prompt:

"Mach den Bass etwas leiser und gib
den Streichern mehr Raum."

Erwartung:

- Richtige Mixerkanäle
- Lautstärkeänderung
- Geeignete Halländerung
- A/B-Vergleich

--------------------------------------------------

T11 – Versionsverwaltung

Aktion:

Bearbeitete Version verwerfen.

Erwartung:

- Originalprojekt bleibt unverändert.
- Vorschauversion wird nicht zur Arbeitsversion.

--------------------------------------------------

T12 – Neustart

Aktion:

NEXUS während einer vorbereiteten
Projektbearbeitung neu starten.

Erwartung:

- Letzter gültiger Zustand vorhanden
- Auftrag eindeutig wiederherstellbar oder
  kontrolliert als unterbrochen markiert
- Keine beschädigte Originaldatei

--------------------------------------------------

T13 – Gleichzeitige Bearbeitung

Aktion:

Projekt während einer NEXUS-Vorschau
manuell in LMMS speichern.

Erwartung:

- Versionskonflikt erkannt
- Kein unkontrolliertes Überschreiben

--------------------------------------------------

T14 – Fehlendes Plugin

Aktion:

Projekt mit nicht verfügbarem Plugin öffnen.

Erwartung:

- Fehlendes Plugin melden
- Nicht unterstützte Daten erhalten
- Keine erfundenen Parameter
- Kein vorgetäuschtes erfolgreiches Rendering

--------------------------------------------------

T15 – Dynamische Spielmusik

Prompt:

"Erstelle eine Kampfmusik mit drei
Intensitätsstufen und getrennten Stems."

Erwartung:

- Harmonisch abgestimmte Layer
- Zeitlich synchrone Exporte
- Gleiche Sample-Rate
- Dokumentierte Loop-Grenzen
- Geeignete Metadaten


==================================================
36. DOKUMENTATION UND ABSCHLUSSBERICHTE
==================================================

Jedes Arbeitspaket erhält eine eigene Dokumentation.

Empfohlener Aufbau:

01 – Zielsetzung
02 – Voraussetzungen
03 – Betroffene Komponenten
04 – Technische Planung
05 – Datenmodelle
06 – Schnittstellen
07 – Sicherheitsregeln
08 – Implementierung
09 – Testfälle
10 – Testergebnisse
11 – Bekannte Einschränkungen
12 – Offene Punkte
13 – Abschlussbericht
14 – Abnahmestatus

Abnahmestatus:

- OFFEN
- IN PLANUNG
- PLANUNG ABGENOMMEN
- IMPLEMENTIERUNGSBEREIT
- IN IMPLEMENTIERUNG
- IMPLEMENTIERT
- IN PRÜFUNG
- TECHNISCH ABGENOMMEN
- ABGESCHLOSSEN
- BLOCKIERT

Eine abgeschlossene Planung ist nicht automatisch
eine technisch abgeschlossene Implementierung.


==================================================
37. VORGESCHLAGENE PLANUNGSORDNER
==================================================

OPENWEBUI TRAINING/
|
+-- LMMS Steuerung/
    |
    +-- MASTERPLAN_LMMS_STEUERUNG_V2.md
    +-- IST_STAND.md
    +-- ARCHITEKTUR.md
    +-- API_WERKZEUGLISTE.md
    +-- PLUGIN_REGISTRY_PLAN.md
    +-- UI_KONZEPT.md
    +-- MUSIKWISSEN_PLAN.md
    +-- ABNAHMEKRITERIEN.md
    |
    +-- F01/
    |   +-- AP01/
    |   +-- AP02/
    |   +-- AP03/
    |   +-- AP04/
    |   +-- AP05/
    |
    +-- F02/
    |   +-- AP06/
    |   +-- AP07/
    |   +-- AP08/
    |   +-- AP09/
    |   +-- AP10/
    |
    +-- F03/
    |   +-- AP11/
    |   +-- AP12/
    |   +-- AP13/
    |   +-- AP14/
    |   +-- AP15/
    |
    +-- F04/
    |   +-- AP16/
    |   +-- AP17/
    |   +-- AP18/
    |   +-- AP19/
    |   +-- AP20/
    |
    +-- F05/
    |   +-- AP21/
    |   +-- AP22/
    |   +-- AP23/
    |   +-- AP24/
    |   +-- AP25/
    |
    +-- F06/
    |   +-- AP26/
    |   +-- AP27/
    |   +-- AP28/
    |   +-- AP29/
    |   +-- AP30/
    |
    +-- F07/
    |   +-- AP31/
    |   +-- AP32/
    |   +-- AP33/
    |   +-- AP34/
    |   +-- AP35/
    |
    +-- F08/
        +-- AP36/
        +-- AP37/
        +-- AP38/
        +-- AP39/
        +-- AP40/

Dies ist die vorgeschlagene Planungsstruktur.

Vorhandene Ordner, Dateien und Implementierungen
werden vor Änderungen geprüft.

Die tatsächlichen Quellcode-Module verbleiben
in der bestehenden technischen Projektstruktur,
sofern keine begründete Umstrukturierung nötig ist.


==================================================
38. ABSCHLIESSENDE DEFINITION OF DONE
==================================================

Die LMMS-Steuerung gilt erst dann als vollständig
abgenommen, wenn die definierten Anforderungen
technisch umgesetzt und nachweislich geprüft
wurden.

[ ] Automatischer bedarfsgesteuerter Start
[ ] Automatisches geordnetes Beenden
[ ] Deutsche Prompt-Steuerung
[ ] Englische Prompt-Steuerung
[ ] Gemeinsamer Projektzustand
[ ] Projektübersicht
[ ] Interaktiver Beat-Editor
[ ] Tickfelder
[ ] Piano-Roll
[ ] Instrumentenbrowser
[ ] SoundFont-Integration
[ ] Sample-Editor
[ ] Eigene Synthesizer-Klänge
[ ] Riser-Generator
[ ] Impact-Generator
[ ] Drone-Generator
[ ] Ostinato-Generator
[ ] Arpeggio-Generator
[ ] Akkordgenerator
[ ] Melodiegenerator
[ ] Bassline-Generator
[ ] Song-Editor
[ ] Automations-Editor
[ ] Mixer
[ ] Effektsteuerung
[ ] Generische Plugin-Registry
[ ] Musikalischer Ideengeber
[ ] Wissensbibliothek
[ ] Klangbibliothek
[ ] Audiovorschau
[ ] A/B-Vergleich
[ ] Audioanalyse
[ ] Projektversionen
[ ] Undo und Redo
[ ] Backup
[ ] Recovery
[ ] Konflikterkennung
[ ] Kontrolliertes Lernen
[ ] Audioexport
[ ] MIDI-Export
[ ] Stem-Export
[ ] Loop-Export
[ ] Dynamische Spielmusik
[ ] Integration in NEXUS
[ ] Technische Dokumentation
[ ] Vollständige Gesamtabnahme

Technisch nicht erschließbare Funktionen werden
als Einschränkungen dokumentiert und nicht als
fertig markiert.


==================================================
39. ERSTER KONKRETER IMPLEMENTIERUNGSAUFTRAG
==================================================

Beginne mit F01/AP01.

Untersuche die vorhandene LMMS-Steuerung im
Projekt OPENWEBUI TRAINING und die bestehende
Musik-Pipeline.

Ermittle:

- Was bereits funktioniert
- Welche Schnittstellen existieren
- Welche Funktionen fehlen
- Welche Fehler vorhanden sind
- Welche Module wiederverwendet werden können
- Welche Plugins verfügbar sind
- Welche OpenWebUI-Oberflächen technisch
  umgesetzt werden können
- Welche LMMS-Funktionen direkt steuerbar sind
- Welche Funktionen Adapter benötigen
- Welche Funktionen eine spätere Bridge benötigen

Erstelle anschließend einen vollständigen
Ist-Stand mit Funktionsmatrix und technischen
Prüfnachweisen.

Arbeite danach die Detailplanung für AP02 bis
AP05 aus.

Die erste praktisch nutzbare Erweiterung nach
der technischen Grundlage ist der Beat-Editor
mit interaktiven Tickfeldern, Instrumentenauswahl
und Audiovorschau.

Keine unnötige Neuinstallation.
Keine parallele Musik-API.
Keine Beschädigung vorhandener Funktionen.
Keine erfundenen Erfolgsmeldungen.
Keine vorzeitige technische Abnahme.


==================================================
40. LANGFRISTIGES GESAMTZIEL
==================================================

NEXUS Music Studio soll eine eigenständige,
intelligente Musikproduktionsoberfläche innerhalb
von OpenWebUI werden.

Der Benutzer beschreibt eine musikalische Idee.

NEXUS unterstützt ihn bei:

- Auswahl geeigneter Instrumente
- Rhythmusgestaltung
- Beat-Erstellung
- Komposition
- Harmonisierung
- Klangdesign
- Synthese
- Arrangement
- Modulation
- Automation
- Mixing
- Audioanalyse
- Verbesserung
- Speicherung
- Export

Die KI übernimmt die technische Übersetzung.

Der Benutzer behält die kreative Kontrolle.

LMMS bildet gemeinsam mit den bereits vorhandenen
Audiowerkzeugen die technische Produktionsbasis.

Das langfristige Ziel ist nicht lediglich eine
Fernsteuerung von LMMS, sondern ein vollständiger,
modularer und erweiterbarer musikalischer
Arbeitsbereich innerhalb von NEXUS.


==================================================
ENDE DES MASTERPLANS
==================================================


---

# TEIL VI – MASTERPLAN SPRACHERKENNUNG UND GEDANKENREKORDER 1.0

*Quelle: `Master_Plan_BAUen/01_Teilplaene/Spracherkennung/Deustchespracherkennungplan.md` · SHA-256 `f74a06471c0d66fca4dc4383a10687f6336c7879a21850ec390a228193d5f9ca` · unverändert übernommen*

---

# NEXUS – MASTERPLAN SPRACHERKENNUNG UND GEDANKENREKORDER

**Version:** 1.0  
**Stand:** 08.12.2026  
**Projekt:** OPENWEBUI TRAINING  
**Zielplattform:** Windows 11  
**Projektsprache:** Deutsch  
**Status:** Technischer Planungsentwurf zur Implementierung

---

# 01. Übergeordnetes Ziel

NEXUS erhält ein zentrales, lokal betriebenes Sprachsystem, das sämtliche sprachbezogenen Aufgaben innerhalb der bestehenden Infrastruktur übernimmt.

Es werden keine voneinander unabhängigen Spracherkennungssysteme für einzelne Programme aufgebaut.

Das Sprachsystem soll durch NEXUS verwaltet, bedarfsgesteuert gestartet, überwacht und beendet werden.

## 01.01 Hauptfunktionen

- Deutsche Spracherkennung mit hoher Genauigkeit.
- Unterstützung englischer Sprache.
- Automatische Aufnahme gesprochener Gedanken.
- Speicherung einzelner Ideen ohne durchgehende Audioaufzeichnung.
- Persönliches Gedankenarchiv.
- Automatische und manuelle Kategorisierung.
- Durchsuchbare Sprachaufzeichnungen.
- Persönliches Projektwörterbuch.
- Lernfähiges Korrekturwörterbuch.
- Sprachsteuerung angeschlossener Programme.
- Diktierfunktion innerhalb von OpenWebUI.
- Interaktiver Sprachchat.
- Verbindung mit vorhandener Sprachausgabe.
- Ressourcenorientierte Modellverwaltung.
- Wiederherstellung nach Programm- oder Systemabstürzen.
- Unterstützung späterer NEXUS-Agenten.

## 01.02 Grundregeln

1. Deutsch besitzt höchste Priorität.
2. Keine verpflichtenden kostenpflichtigen Dienste.
3. Keine zusätzlichen Abonnements.
4. Lokale Verarbeitung als Standard.
5. Vorhandene Installationen werden wiederverwendet.
6. Ein zentraler NEXUS-Starter verwaltet sämtliche Dienste.
7. Keine unnötigen dauerhaft geladenen KI-Modelle.
8. Keine automatische Ausführung diktierter Gedanken.
9. Originaldaten dürfen nicht unbemerkt verändert werden.
10. Sämtliche wichtigen Einstellungen müssen ohne Programmcode bedienbar sein.
11. Keine ungefragte Übertragung von Sprachaufnahmen an externe Anbieter.
12. Keine Veröffentlichung persönlicher Aufnahmen oder Wörterbücher auf GitHub.

---

# 02. Technischer Bestand und Vorprüfung

## 02.01 Bekannte Projektverzeichnisse

NEXUS-Entwicklungsprojekt:

`E:\AI Programms\VSCODE PLANUNG\OPENWEBUI TRAINING`

Bestehende Musik- und Audiopipeline:

`E:\AI Programms\Musik_Pipeline`

Bekannte Python-Werkzeugumgebung:

`E:\AI Programms\Musik_Pipeline\03_Umgebungen\werkzeuge\Scripts\python.exe`

Diese Pfade sind vor der Umsetzung zu überprüfen.

## 02.02 Bekannte vorhandene Komponenten

- OpenWebUI
- Ollama
- Whisper beziehungsweise bestehende STT-Anbindung
- Piper
- FFmpeg
- Sounddevice
- SoundFile
- NumPy
- FastAPI
- Uvicorn
- Audacity
- Applio
- Qwen3TTS
- Bestehender zentraler NEXUS-Starter

Der tatsächliche Installations- und Funktionsstand ist noch zu ermitteln.

## 02.03 Verpflichtende Systemanalyse

Vor jeder Installation sind folgende Punkte zu prüfen:

- Vorhandene Python-Versionen.
- Virtuelle Python-Umgebungen.
- Installierte Pakete und Paketversionen.
- Vorhandene Whisper-Modelle.
- Modellcache und Speicherorte.
- CUDA-Kompatibilität.
- GPU-Modell und verfügbarer VRAM.
- Arbeitsspeicher.
- Prozessor und verfügbare CPU-Kerne.
- Vorhandene Mikrofone.
- Unterstützte Audio-Abtastraten.
- OpenWebUI-Version.
- Native Installation oder Containerbetrieb.
- Vorhandene NEXUS-APIs.
- Bereits belegte Ports.
- Bestehende Start- und Stoppskripte.
- Vorhandene Protokollierung.
- Bestehende Wissensbank-Schnittstellen.

Ergebnisdatei:

`IST_ANALYSE_SPEECH_CORE.md`

Keine bestehende funktionierende Installation darf ohne nachvollziehbaren Grund ersetzt werden.

---

# 03. Auswahl der Spracherkennungsmodelle

## 03.01 Primäres deutsches Modell

Modell:

`primeline/whisper-large-v3-turbo-german`

Quelle:

https://huggingface.co/primeline/whisper-large-v3-turbo-german

Eigenschaften:

- Speziell auf deutsche Spracherkennung nachtrainiert.
- 809 Millionen Parameter.
- Originalmodell mit Apache-2.0-Lizenz laut Modellkarte.
- Geeignet für lokale Inferenz.
- Unterstützung durch Transformers.
- Konvertierung für CTranslate2 zu prüfen.
- Quantisierte Ausführung zu testen.

Das Modell ist der bevorzugte Kandidat, wird jedoch erst nach einem eigenen Qualitäts- und Leistungstest als Standard freigegeben.

## 03.02 Vergleichs- und Rückfallmodelle

- Whisper Large V3 Turbo.
- Whisper Large V3 German.
- Distil Whisper Large V3 German.
- Whisper Small.
- Whisper Base.

Für englische Sprache ist bei Bedarf ein allgemeines mehrsprachiges Whisper-Modell vorzusehen.

Es dürfen nicht gleichzeitig mehrere große STT-Modelle ohne tatsächlichen Bedarf geladen werden.

## 03.03 Modellprofile

**Qualitätsmodus**

- Höchstmögliche deutsche Erkennungsqualität.
- Geeignet für Storys, Dialoge und komplexe Projektbeschreibungen.

**Standardmodus**

- Ausgewogenes Verhältnis zwischen Geschwindigkeit, Genauigkeit und Ressourcenverbrauch.

**Performancemodus**

- Kleineres oder stärker quantisiertes Modell.
- Geeignet bei hoher Auslastung durch Blender, Unreal Engine oder ComfyUI.

**CPU-Modus**

- Verarbeitung ohne GPU.
- Geeignet bei belegtem Grafikspeicher.
- CPU-Threads konfigurierbar.

## 03.04 Modellverwaltung

- Modelle nur einmal herunterladen.
- Zentraler Modellcache.
- Modellrevisionen dokumentieren.
- Lizenz und Herkunft dokumentieren.
- Prüfsummen hinterlegen, soweit verfügbar.
- Modellwechsel über die Oberfläche ermöglichen.
- Modelle bei Bedarf laden.
- Modelle nach Leerlauf entladen.
- Unvollständige Downloads erkennen.
- Offlinebetrieb nach Installation ermöglichen.
- Keine automatische Ausführung nicht vertrauenswürdigen Modellcodes.

Die kommerzielle Nutzbarkeit aller Modellgewichte und Konvertierungen muss vor ihrer produktiven Verwendung geprüft werden.

---

# 04. NEXUS Speech Core

Der Speech Core ist der zentrale Sprachdienst.

Er stellt eine gemeinsame Infrastruktur für alle angeschlossenen Anwendungen bereit.

## 04.01 Verantwortlichkeiten

- Mikrofonverwaltung.
- Audioeingabe.
- Audioformatkonvertierung.
- Sprachaktivierung.
- Segmentierung von Sprachaufnahmen.
- Aufnahmezustände.
- Modellverwaltung.
- Spracherkennung.
- Zeitstempel.
- Wörterbuchverwaltung.
- Korrekturen.
- Weiterleitung an Zielmodule.
- Fehlerbehandlung.
- Warteschlangenverwaltung.
- Ressourcenüberwachung.
- Bereitstellung der lokalen API.

## 04.02 Modulaufteilung

- AudioCapture
- AudioDeviceManager
- VoiceActivityDetector
- RecordingSessionManager
- AudioSegmenter
- TranscriptionEngine
- ModelManager
- DictionaryManager
- CorrectionEngine
- TranscriptRouter
- ThoughtArchive
- SpeechAPI
- ResourceManager
- RecoveryManager
- SpeechSettings
- Diagnostics

Diese Namen sind Architekturvorschläge und an vorhandene NEXUS-Konventionen anzupassen.

## 04.03 Zentrale Verarbeitungskette

Mikrofon → AudioCapture → VAD → Sprachsegment → Auftragswarteschlange → STT-Modell → Rohtranskript → Wörterbuchkorrektur → Zielmodul → Speicherung.

Ein Sprachsegment darf nicht durch mehrere unabhängige Systeme unkoordiniert verarbeitet werden.

Alle Sprachmodule verwenden eindeutige Segment-, Sitzungs- und Auftrags-IDs.

---

# 05. Mikrofon- und Audioverwaltung

## 05.01 Mikrofonzugriff

- Automatische Erkennung verfügbarer Eingabegeräte.
- Manuelle Auswahl eines Standardmikrofons.
- Speicherung der Geräteauswahl.
- Erkennung angeschlossener und entfernter Geräte.
- Wiederverbindung nach Geräteverlust.
- Anzeige des aktuellen Eingabepegels.
- Anzeige von Übersteuerungen.
- Mikrofontest.
- Konfigurierbare Eingangsverstärkung.
- Unterstützung mehrerer Audioquellen als spätere Erweiterung.

## 05.02 Audioformate

Das Mikrofon soll mit einer tatsächlich unterstützten Abtastrate geöffnet werden.

Internes STT-Format:

- Mono.
- 16.000 Hz.
- PCM beziehungsweise normalisierte Float32-Daten.
- Resampling, falls das Mikrofon beispielsweise mit 48.000 Hz arbeitet.

Optionale Archivierung:

- FLAC zur platzsparenden verlustfreien Speicherung.
- WAV für Export und Weiterverarbeitung.

## 05.03 Ringpuffer

Ein kurzer Ringpuffer im Arbeitsspeicher verhindert das Abschneiden erster Wörter.

Standardwert:

- 500 Millisekunden Vorlauf.

Einstellbereich:

- 200 bis 2.000 Millisekunden.

Inaktive Audiodaten werden überschrieben und nicht dauerhaft gespeichert.

Die Mikrofonüberwachung darf keine unbeschränkte Speicherbelegung verursachen.

---

# 06. Automatische Sprachaktivierung

## 06.01 Technologie

Silero VAD dient zur Erkennung von Sprachabschnitten.

Bevorzugt wird eine ressourcenschonende ONNX-Ausführung geprüft.

Die Sprachaktivierung muss ohne dauerhaft geladenes großes Whisper-Modell funktionieren.

## 06.02 Aufnahmemodi

### Modus A – Gedanken automatisch aufnehmen

- Mikrofon wird überwacht.
- Erkennung von Sprache startet eine Aufnahmesitzung.
- Kurze Sprechpausen unterbrechen den Gedanken nicht.
- Nach längerer Stille wird die Aufnahme abgeschlossen.
- Das Sprachsegment wird transkribiert und archiviert.
- Es erfolgt keine automatische Befehlsausführung.

### Modus B – Aktivierungswort

Beispiel:

„NEXUS, neue Idee.“

Erst nach erkanntem Aktivierungswort wird der folgende Sprachabschnitt als gewünschte Aufnahme verarbeitet.

Ein eigener Wake-Word-Mechanismus ist hierfür erforderlich. VAD allein kann das Aktivierungswort nicht erkennen.

### Modus C – Push-to-Talk

- Aufnahme startet über eine Tastenkombination.
- Aufnahme endet durch Loslassen oder erneutes Drücken.
- Systemweite Tastenkombination unter Windows.
- Anpassbare Tastenbelegung.

### Modus D – Sprachchat

- Aufnahme wird gezielt an das Chatmodul weitergeleitet.
- Rückfragen und Antworten über die vorhandene NEXUS-Sprachausgabe.
- Keine Vermischung mit dem Gedankenarchiv, sofern nicht ausdrücklich gewünscht.

### Modus E – Programmsteuerung

- Sprachbefehle werden einem ausgewählten Programm zugeordnet.
- Ausführung ausschließlich über definierte Berechtigungen.
- Kritische Aktionen erfordern eine Freigabe.

### Modus F – Datenschutzpause

- Mikrofonüberwachung vollständig deaktivieren.
- Keine VAD-Verarbeitung.
- Keine Audioaufnahme.
- Keine Transkription.
- Eindeutige Statusanzeige.

## 06.03 Ausgangseinstellungen

- VAD-Schwellenwert: 0,5.
- Mindestsprachdauer: 300 ms.
- Sprachvorlauf: 500 ms.
- Nachlauf: 300 ms.
- Gedankensitzung abschließen nach 2,5 Sekunden Stille.
- Maximale technische Segmentlänge: zunächst 30 Sekunden.
- Längere Gedanken als zusammengehörige Sitzung weiterführen.

Diese Werte sind Ausgangswerte und müssen praktisch kalibriert werden.

## 06.04 Schutz vor Fehlauslösungen

- Tastaturgeräusche.
- Lüfter.
- Mausklicks.
- Hintergrundgeräusche.
- Kurze Störgeräusche.
- Wiedergabe von Videos.
- Eigene TTS-Ausgabe von NEXUS.

VAD erkennt Sprache, aber nicht zuverlässig die Absicht des Sprechers.

Für die Vermeidung von Aufnahmeschleifen muss NEXUS während seiner eigenen Sprachausgabe die Aufnahme entsprechend dem gewählten Modus pausieren oder filtern.

Ein späteres Sprecherprofil kann zusätzliche Filterung ermöglichen. Es ist nicht als sicherer Identitätsnachweis zu behandeln.

---

# 07. Deutsche Spracherkennung

## 07.01 Standardparameter

Ausgangskonfiguration:

- Sprache: de.
- Aufgabe: transcribe.
- Übersetzung: deaktiviert.
- Temperatur: zunächst 0.
- Beam Size: zunächst 5.
- Vorheriger Textkontext: kontrolliert und konfigurierbar.
- Wortzeitstempel: nach Bedarf.
- Externe VAD-Segmentierung: aktiv.
- Zusätzliche interne VAD-Filterung: optional.

Doppelte VAD-Filterung darf nicht unbemerkt Wörter oder Satzanfänge entfernen.

## 07.02 Sprachprofile

- Deutsch fest.
- Englisch fest.
- Automatische Spracherkennung.
- Deutsch mit englischen Fachbegriffen.

Deutsch fest ist das Standardprofil des Gedankenrekorders.

## 07.03 Qualitätssicherung

Erkennen und kennzeichnen von:

- Leeren Transkripten.
- Wiederholungsschleifen.
- Unplausiblen Transkripten.
- Erkannten Texten ohne ausreichendes Sprachsignal.
- Ungewöhnlichen Schriftzeichen.
- Niedrigen modellabhängigen Erkennungswerten.
- Unvollständigen Sprachsegmenten.

Fragwürdige Aufnahmen werden als überprüfungsbedürftig markiert und nicht automatisch verworfen.

Modellwerte sind nicht als kalibrierte Wahrscheinlichkeiten für die Richtigkeit eines Wortes darzustellen.

## 07.04 Original und Korrektur

Für jede Aufnahme sind getrennt zu verwalten:

1. Ursprüngliches Audiomaterial, sofern Speicherung aktiviert.
2. Rohtranskript.
3. Wörterbuchkorrigiertes Transkript.
4. Optional sprachlich überarbeiteter Text.
5. Optional zusammengefasste Fassung.

Keine nachträgliche Bearbeitung darf das Rohtranskript unbemerkt überschreiben.

---

# 08. Persönliches Projektwörterbuch

## 08.01 Zielsetzung

NEXUS muss häufig verwendete Eigennamen, technische Ausdrücke und projektspezifische Begriffe zunehmend zuverlässiger erkennen.

## 08.02 Wörterbuchbereiche

### Allgemeine Sprache

- Häufige deutsche Ausdrücke.
- Persönliche Schreibweisen.
- Wiederkehrende Formulierungen.

### APORIA

- APORIA.
- Unter fremden Kronen.
- Speziesnamen.
- Planetennamen.
- Fraktionen.
- Sternensysteme.
- Charaktere.
- Spielmechaniken.
- Eigene Technologien.

### Unreal Engine

- Blueprint.
- Substrate.
- Nanite.
- Lumen.
- Mover.
- Gameplay.
- World Partition.
- HISM.
- ISM.
- Matroschka Framework.
- Traversal.

### Blender

- Outliner.
- Asset Browser.
- UV Mapping.
- Trimsheet.
- Instancing.
- Geometry Nodes.
- Material Slots.

### Audio und Medien

- LMMS.
- DaVinci Resolve.
- Applio.
- Qwen3TTS.
- Synthesizer.
- Ostinato.
- Riser.
- MIDI.

## 08.03 Wörterbuchfunktionen

- Begriffe manuell hinzufügen.
- Begriffe aus vorhandener Wissensbank importieren.
- Falsch erkannte Begriffe korrigieren.
- Synonyme hinterlegen.
- Alternative Schreibweisen verwalten.
- Projektspezifische Wörterbücher auswählen.
- Begriffe exportieren und importieren.
- Änderungen rückgängig machen.
- Wörterbuchversionen verwalten.

## 08.04 Lernmechanismus

Beispiel:

Erkannter Begriff: „D4-Pore“

Korrigierter Begriff: „APORIA“

NEXUS bietet an, diese Korrektur als Wörterbuchregel zu speichern.

Eine gespeicherte Regel kann anschließend:

- Als STT-Kontexthinweis verwendet werden.
- Über unterstützte Hotword-Parameter berücksichtigt werden.
- Kontextabhängige Nachkorrekturen durchführen.
- Bei zukünftigen Aufnahmen vorgeschlagen werden.

Die Lernfunktion darf keine unkontrollierten globalen Textersetzungen durchführen.

Eine Wörterbuchkorrektur ist kein automatisches Nachtrainieren des neuronalen Modells.

Ein späteres tatsächliches Modelltraining ist als separates Arbeitspaket zu behandeln.

---

# 09. Gedankenrekorder

## 09.01 Hauptfunktion

Der Gedankenrekorder ermöglicht das spontane Aussprechen von Ideen während anderer Arbeiten.

Er darf nicht voraussetzen, dass OpenWebUI dauerhaft im Vordergrund geöffnet bleibt.

Der lokale Windows-Aufnahmedienst arbeitet unabhängig vom Browserfenster.

## 09.02 Gespeicherte Informationen

- Eindeutige Aufnahme-ID.
- Sitzungs-ID.
- Datum.
- Uhrzeit.
- Aufnahmedauer.
- Rohtranskript.
- Korrigierter Text.
- Optionaler Audiodateipfad.
- Verwendetes Sprachmodell.
- Sprachprofil.
- Projektzuordnung.
- Kategorie.
- Schlagwörter.
- Bearbeitungsstatus.
- Freigabestatus.
- Erkennungsdiagnostik.
- Änderungsverlauf.

## 09.03 Kategorien

- Allgemeine Gedanken.
- APORIA.
- Story.
- Spezies.
- Planeten.
- Gameplay.
- Unreal Engine.
- Blender.
- Asset-Produktion.
- Musik.
- Sounddesign.
- Video.
- Website.
- NEXUS.
- Programmierung.
- Fehlerberichte.
- Offene Aufgaben.
- Persönliche Notizen.
- Nicht zugeordnet.

Kategorien müssen erweiterbar sein.

## 09.04 Status eines Gedankens

- Neu.
- Ungeprüft.
- Geprüft.
- Korrigiert.
- Kategorisiert.
- Als Aufgabe vorgemerkt.
- Für Wissensbank freigegeben.
- Übernommen.
- Archiviert.
- Gelöscht.

## 09.05 Bedienfunktionen

- Aufnahmen nach Datum anzeigen.
- Volltextsuche.
- Kategorien filtern.
- Favoriten markieren.
- Text bearbeiten.
- Originalaufnahme anhören.
- Gedanken zusammenführen.
- Gedanken teilen.
- Kategorien ändern.
- Einzelne Gedanken exportieren.
- Tagesexport.
- Wochenexport.
- Mehrfachauswahl.
- Freigabe für Wissensbank.
- Umwandlung in einen Entwurf für einen Arbeitsauftrag.
- Löschen einzelner Aufnahmen.

---

# 10. Datenbank und dauerhafte Speicherung

## 10.01 Datenbanktechnologie

SQLite mit überprüfter WAL-Unterstützung.

Volltextsuche über FTS5.

Audiodateien werden vorzugsweise getrennt von der Datenbank gespeichert.

## 10.02 Vorgeschlagene Tabellen

- recording_sessions
- audio_segments
- transcripts
- transcript_revisions
- thoughts
- projects
- categories
- tags
- thought_tags
- dictionary_entries
- correction_rules
- processing_jobs
- model_profiles
- settings
- schema_migrations

Vorhandene NEXUS-Datenbankstrukturen sind zu berücksichtigen.

## 10.03 Speicherstruktur

NEXUS_DATA/SPEECH/

- recordings/
- models/
- archive/
- exports/
- dictionaries/
- database/
- backups/
- logs/
- temp/

Die tatsächlichen Pfade werden über die NEXUS-Konfiguration festgelegt.

Aufnahmen und Datenbanken dürfen nicht versehentlich im öffentlichen Git-Repository landen.

## 10.04 Ausfallsicherheit

- Transaktionen.
- Atomare Dateifertigstellung.
- Wiederherstellung nicht abgeschlossener Aufträge.
- Persistente Verarbeitungswarteschlange.
- Eindeutige Auftrags-IDs.
- Vermeidung doppelter Verarbeitung.
- Integritätsprüfung.
- Versionierte Datenbankschemata.
- Datenbankmigrationen.
- Kontrollierte Backups über SQLite-kompatible Verfahren.
- Speicherplatzüberwachung.

## 10.05 Aufbewahrung

Einstellbare Optionen:

- Audio dauerhaft speichern.
- Audio nach einer definierten Zeit löschen.
- Nur Transkripte speichern.
- Persönliche Aufnahmen separat verwalten.
- Speicherlimit.
- Manuelle Archivierung.
- Vollständige Löschung einzelner Einträge einschließlich zugehöriger Dateien und Suchindexeinträge.

Das Löschen muss vorhandene Sicherungskopien und deren Aufbewahrungsregeln berücksichtigen.

---

# 11. Integration in OpenWebUI

## 11.01 Standard-Spracherkennung

NEXUS stellt einen OpenAI-kompatiblen Transkriptionsendpunkt bereit.

Vorgesehener Endpunkt:

`POST /v1/audio/transcriptions`

Unterstützung:

- Multipart-Dateiupload.
- Modellkennung.
- Sprachparameter.
- JSON-Antwort mit Textfeld.
- Browserübliche Audioformate.
- Sinnvolle Fehlercodes.
- Authentifizierung.
- Konfigurierbare Dateigrößenlimits.

Die tatsächlich installierte OpenWebUI-Version bestimmt den benötigten API-Vertrag.

## 11.02 Beispielkonfiguration

- Speech-to-Text Engine: OpenAI.
- API Base URL: http://127.0.0.1:8765/v1
- STT Model: nexus-stt-de
- Request Format: Multipart Upload.
- API Key: lokal konfigurierter Schlüssel.

Port 8765 ist ein Vorschlag und vor Verwendung auf Konflikte zu prüfen.

Die Einstellung OpenAI bezeichnet hier das API-Protokoll. Die Verarbeitung erfolgt weiterhin lokal.

Bei Containerbetrieb müssen Netzwerkadresse, Bind-Adresse und Firewall entsprechend angepasst werden.

## 11.03 Zusätzliche NEXUS-Endpunkte

Vorgeschlagene Schnittstellen:

- GET /health
- GET /ready
- GET /api/speech/status
- GET /api/speech/devices
- GET /api/speech/models
- GET /api/speech/settings
- PATCH /api/speech/settings
- POST /api/speech/recorder/start
- POST /api/speech/recorder/stop
- POST /api/speech/recorder/pause
- GET /api/speech/thoughts
- GET /api/speech/thoughts/{id}
- PATCH /api/speech/thoughts/{id}
- DELETE /api/speech/thoughts/{id}
- POST /api/speech/thoughts/{id}/approve
- POST /api/speech/thoughts/{id}/export
- GET /api/speech/dictionary
- POST /api/speech/dictionary
- GET /api/speech/jobs
- POST /api/speech/jobs/{id}/retry

Alle Endpunkte sind zu dokumentieren, zu authentifizieren und durch Integrationstests abzusichern.

Vorhandene NEXUS-API-Konventionen haben Vorrang.

---

# 12. Bedienoberfläche innerhalb von NEXUS

## 12.01 Integrationsstrategie

Die Oberfläche soll möglichst ohne umfangreichen Fork von OpenWebUI umgesetzt werden.

Reihenfolge:

1. Vorhandenes NEXUS-Frontend und Erweiterungssystem prüfen.
2. Unterstützte OpenWebUI-Funktionen und Schnittstellen prüfen.
3. Lokales Bedienpanel über vorhandene Integration einbinden.
4. Falls erforderlich, zunächst eine lokale Weboberfläche bereitstellen und aus NEXUS erreichbar machen.
5. Native UI-Erweiterung nur bei begründetem Bedarf.

Ein OpenWebUI-Tool allein kann keine dauerhafte systemweite Mikrofonaufnahme garantieren.

## 12.02 Hauptübersicht

Anzeige:

- Mikrofonstatus.
- Aktueller Aufnahmemodus.
- Aufnahme aktiv oder pausiert.
- Audiopegel.
- Sprachmodell.
- Modellstatus.
- Aktuelle Sprache.
- Offene Transkriptionsaufträge.
- CPU- und GPU-Auslastung.
- Letzte Aufzeichnung.
- Anzahl heutiger Gedanken.
- Speicherverbrauch.

## 12.03 Einstellungsfenster

Bedienelemente:

- Mikrofon auswählen.
- Sprache auswählen.
- Modell auswählen.
- Qualitätsprofil auswählen.
- Automatische Aufnahme aktivieren.
- Mikrofonüberwachung deaktivieren.
- VAD-Empfindlichkeit einstellen.
- Mindestsprachdauer einstellen.
- Pausenlänge einstellen.
- Vorlauf einstellen.
- Nachlauf einstellen.
- Originalaudio speichern.
- Wörterbuch aktivieren.
- Projekt auswählen.
- Speicherlimit einstellen.
- Aufbewahrungszeit einstellen.
- Leerlaufzeit des Modells einstellen.
- CPU- oder GPU-Betrieb auswählen.
- Autostart aktivieren.
- Tastenkombination konfigurieren.

## 12.04 Windows-Integration

- Taskleisten- beziehungsweise Tray-Symbol.
- Sichtbarer Aufnahmestatus.
- Schnellstart und Pause.
- Datenschutzpause.
- Aktuelles Modell anzeigen.
- Gedankenarchiv öffnen.
- Mikrofonprobleme anzeigen.
- Geordnetes Beenden.

Die Tray-Komponente ist nur eine Bedienhilfe und keine eigenständige zweite Sprachpipeline.

---

# 13. Ressourcenverwaltung

## 13.01 Ziel

Der Gedankenrekorder soll parallel zu Blender, Unreal Engine, LMMS, ComfyUI und anderen Programmen einsetzbar sein.

## 13.02 Leerlauf

Im Leerlauf laufen nur erforderliche Komponenten:

- Mikrofonüberwachung, sofern aktiviert.
- Kleines VAD-Modell.
- Lokaler API-Dienst.
- Auftragswarteschlange.
- Statusverwaltung.

Keine dauerhafte LLM-Auswertung.

Kein zwingend dauerhaft geladenes großes Whisper-Modell.

## 13.03 Aktive Verarbeitung

- Sprachsegment aufnehmen.
- Segment dauerhaft oder temporär sichern.
- Transkriptionsauftrag erstellen.
- Verfügbare Ressourcen prüfen.
- Modell laden.
- Segment transkribieren.
- Ergebnis speichern.
- Modell nach Leerlauf entladen.

## 13.04 Ausgangswerte

- Leerlaufentladung: 120 Sekunden.
- Gleichzeitig aktive STT-Inferenzen: 1.
- CPU-Threads: automatisch begrenzt und konfigurierbar.
- Priorisierung interaktiver Sprachbefehle gegenüber Archiv-Nachverarbeitung.
- GPU-Nutzung abhängig vom vorhandenen Ressourcenmanager.

## 13.05 Überlastungsschutz

Wenn die GPU ausgelastet ist:

- Aufnahme weiterhin ermöglichen.
- Aufträge zwischenspeichern.
- Transkription verzögern.
- Optional auf CPU wechseln.
- Optional ein kleineres Modell verwenden.
- Nutzer über den tatsächlichen Zustand informieren.

Kein stillschweigender Qualitätswechsel ohne entsprechende Einstellung oder Statusanzeige.

Ein GPU-Speicherproblem darf nicht zum Verlust einer fertigen Aufnahme führen.

## 13.06 Modellfreigabe

Die tatsächliche Freigabe des GPU-Speichers muss gemessen werden.

Wenn das Entladen innerhalb des Python-Prozesses nicht zuverlässig funktioniert, ist ein separater STT-Worker-Prozess vorzusehen, der kontrolliert beendet und erneut gestartet werden kann.

---

# 14. Zentrale Nutzung durch angeschlossene Programme

## 14.01 Verwendungsbereiche

- OpenWebUI-Diktierfunktion.
- NEXUS-Sprachgespräche.
- Gedankenarchiv.
- Blender-Steuerung.
- Unreal-Engine-Steuerung.
- LMMS-Steuerung.
- DaVinci Resolve.
- ComfyUI.
- Projektverwaltung.
- Website-Verwaltung.
- Wissensbankpflege.

## 14.02 Sprachrouting

Eine Transkription wird anhand des aktiven Modus an ein Ziel weitergeleitet.

Beispiel Gedankenmodus:

„Die nächste Spezies soll elektromagnetische Felder wahrnehmen können.“

Ergebnis:

Gedanke archivieren, keine Änderungen an Projektdateien.

Beispiel Programmsteuerung:

„NEXUS, Blender: Erstelle einen Würfel.“

Ergebnis:

Definierten Blender-Auftrag erzeugen, prüfen und entsprechend der Freigaberegeln weiterleiten.

## 14.03 Schutz vor Fehlinterpretationen

Gedanken und normale Gespräche dürfen nicht automatisch als ausführbare Befehle interpretiert werden.

Destruktive Aktionen, Dateilöschungen, externe Veröffentlichungen oder kostenpflichtige Aktionen benötigen die vorhandenen NEXUS-Freigaben.

Die Spracherkennung allein erteilt keine Berechtigung zur Ausführung.

---

# 15. Automatische Wissensaufbereitung

## 15.01 Optionale KI-Verarbeitung

Vorhandene lokale Ollama-Modelle können auf Wunsch verwendet werden für:

- Thematische Zuordnung.
- Zusammenfassungen.
- Erkennen offener Aufgaben.
- Erkennen zusammengehöriger Gedanken.
- Schlagwortvorschläge.
- Erkennen möglicher Widersprüche.
- Verknüpfung mit vorhandenen Projektdokumenten.
- Erstellung von Arbeitsauftragsentwürfen.

Es ist kein zusätzliches dauerhaft geladenes LLM vorgesehen.

## 15.02 Wissensbank-Workflow

Rohaufnahme → Transkription → Korrektur → Kategorisierung → Überprüfung → Freigabe → Wissensbank.

Ungeprüfte Aufnahmen dürfen nicht automatisch als verlässliches Projektwissen übernommen werden.

## 15.03 Exportformate

- Markdown.
- TXT.
- JSON.
- CSV.
- Audioexport.

## 15.04 Tagesbericht

Auf Anforderung erstellt NEXUS:

- Neue Gedanken.
- Zugeordnete Projekte.
- Offene Aufgaben.
- Mögliche Verbesserungen.
- Noch ungeklärte Ideen.
- Zur Übernahme vorgeschlagene Wissenseinträge.

---

# 16. Sicherheit und Datenschutz

- Lokale Verarbeitung als Voreinstellung.
- Keine externe Übertragung ohne ausdrückliche Freigabe.
- Authentifizierte API.
- Standardmäßig lokale Netzwerkbindung.
- Keine öffentlich erreichbare Mikrofon-API.
- Keine Aufzeichnung durch ein LLM ohne Berechtigung.
- Sichtbare Anzeige der Mikrofonaktivität.
- Sofortige Datenschutzpause.
- Keine unbemerkte Dauerarchivierung.
- Keine Aufnahme fremder privater Gespräche ohne erforderliche Einwilligung.
- Keine Speicherung persönlicher Sprachdaten in öffentlichen Repositories.
- Keine Zugangsschlüssel im Quellcode.
- Keine vollständigen privaten Transkripte in technischen Logs.
- Keine automatische Übernahme von gesprochenen Anweisungen als vertrauenswürdige Systemprompts.
- Stimmprofile nur mit ausdrücklicher Aktivierung speichern.

---

# 17. Start-, Stopp- und Wiederherstellungssystem

## 17.01 Integration in den NEXUS-Starter

Der Sprachdienst wird in den vorhandenen zentralen Startmechanismus aufgenommen.

Erforderlich:

- Statusprüfung.
- Automatische Abhängigkeitsprüfung.
- Erkennen bereits laufender Instanzen.
- Vermeidung doppelter Prozesse.
- Healthcheck.
- Geordnetes Beenden.
- Fehlerprotokollierung.
- Wiederanlauf nach Fehlern.
- Wiederherstellung offener Aufträge.

## 17.02 Startverhalten

- NEXUS startet den Sprachdienst.
- Sprachdienst prüft Mikrofon und Konfiguration.
- Vorhandene Datenbank wird geöffnet.
- Offene Aufträge werden wiederhergestellt.
- Automatische Mikrofonüberwachung startet nur, wenn entsprechend aktiviert.
- Große STT-Modelle werden nicht zwingend beim Start geladen.

## 17.03 Stoppverhalten

- Keine neuen Aufnahmen beginnen.
- Laufende Aufnahme kontrolliert abschließen oder ausdrücklich verwerfen.
- Offene Aufgaben sichern.
- Datenbanktransaktionen abschließen.
- Modelle entladen.
- Mikrofon freigeben.
- Prozesse beenden.

---

# 18. Implementierungsphasen

## F01 – Bestandsaufnahme und Architektur

**AP01:** Vorhandene NEXUS-Infrastruktur analysieren.

**AP02:** Python-Umgebungen und Audiopakete prüfen.

**AP03:** Hardware, Mikrofone und verfügbare Ressourcen erfassen.

**AP04:** Vorhandene STT- und TTS-Schnittstellen untersuchen.

**AP05:** Architektur und Integrationspunkte verbindlich dokumentieren.

**AP06:** Lizenzprüfung und Modellauswahl vorbereiten.

**G01:** Bestandsaufnahme und technische Architektur geprüft.

## F02 – Zentraler Speech Core

**AP07:** AudioDeviceManager implementieren.

**AP08:** Kontinuierliche Audioeingabe implementieren.

**AP09:** Ringpuffer und Resampling integrieren.

**AP10:** Silero VAD integrieren.

**AP11:** Aufnahmezustandsmaschine entwickeln.

**AP12:** Persistente Audioauftragswarteschlange implementieren.

**AP13:** Fehlermanagement und Wiederverbindung implementieren.

**G02:** Zuverlässige sprachaktivierte Aufnahme nachgewiesen.

## F03 – Deutsche Spracherkennung

**AP14:** PrimeLine-Modell beschaffen und Lizenz dokumentieren.

**AP15:** Geeignete CTranslate2-Konvertierung erstellen oder prüfen.

**AP16:** Faster Whisper beziehungsweise geeigneten Backend-Adapter integrieren.

**AP17:** Qualitäts-, Standard- und Performanceprofile definieren.

**AP18:** Modellmanager mit Laden und Entladen implementieren.

**AP19:** Deutsches Testkorpus erstellen.

**AP20:** Vergleichsbenchmarks durchführen.

**AP21:** Projektwörterbuch und Korrekturmechanismus integrieren.

**G03:** Deutsches Modell und ressourcenschonende Verarbeitung freigegeben.

## F04 – Gedankenarchiv

**AP22:** Datenbankschema erstellen.

**AP23:** SQLite- und FTS5-Anbindung implementieren.

**AP24:** Audiodateiverwaltung implementieren.

**AP25:** Transkriptversionierung implementieren.

**AP26:** Such- und Filterfunktionen implementieren.

**AP27:** Exportfunktionen entwickeln.

**AP28:** Wiederherstellung und Backup testen.

**G04:** Gedankenarchiv dauerhaft und durchsuchbar verfügbar.

## F05 – OpenWebUI und Windows-Integration

**AP29:** OpenAI-kompatible Transkriptions-API implementieren.

**AP30:** Native OpenWebUI-Diktierfunktion anbinden.

**AP31:** NEXUS-Einstellungsoberfläche erstellen.

**AP32:** Gedankenarchiv-Oberfläche erstellen.

**AP33:** Windows-Tray- und Hotkey-Steuerung integrieren.

**AP34:** Zentralen NEXUS-Starter erweitern.

**AP35:** Sprachrouting und Freigaberegeln integrieren.

**G05:** NEXUS-Sprachsystem vollständig bedienbar.

## F06 – Intelligente Erweiterungen und Gesamtabnahme

**AP36:** Optionale KI-Kategorisierung integrieren.

**AP37:** Wissensbank-Freigabeworkflow integrieren.

**AP38:** Tagesberichte und Auftragsentwürfe integrieren.

**AP39:** Aktivierungswort als optionales Modul implementieren.

**AP40:** Sprechererkennung untersuchen und optional integrieren.

**AP41:** Datenschutz und Sicherheitsprüfung durchführen.

**AP42:** Ressourcen- und Belastungstests durchführen.

**AP43:** Absturz- und Wiederherstellungstests durchführen.

**AP44:** Gesamtdokumentation erstellen.

**G06:** Gesamtabnahme und produktive Freigabe.

---

# 19. Abnahmekriterien

## 19.01 Funktionsabnahme

- Mikrofon wird zuverlässig erkannt.
- Deutsches Diktat funktioniert.
- Englisches Diktat ist über ein geeignetes Profil möglich.
- Gedanken werden automatisch segmentiert.
- Lange Stille wird nicht dauerhaft gespeichert.
- Aufnahmen bleiben bei ausgelasteter GPU erhalten.
- Gedanken erscheinen im Archiv.
- Volltextsuche funktioniert.
- Korrekturen bleiben dauerhaft gespeichert.
- Projektbegriffe können verwaltet werden.
- OpenWebUI verwendet den zentralen Speech Core.
- NEXUS startet und beendet den Dienst kontrolliert.
- Gedanken führen nicht automatisch zur Befehlsausführung.

## 19.02 Qualitätstest

Ein eigenes Testkorpus umfasst mindestens 100 Sprachbeispiele:

- Deutsche Alltagssprache.
- Spontane Gedanken.
- Lange Sätze.
- Umgangssprache.
- APORIA-Eigennamen.
- Technische Begriffe.
- Deutsch-englische Mischsätze.
- Unterschiedliche Sprechgeschwindigkeiten.
- Leise Sprache.
- Hintergrundgeräusche.

Vergleich:

- Vorhandenes Whisper-Modell.
- Standard Whisper Turbo.
- Deutsches PrimeLine-Modell.
- Geeignete kleinere Modelle.

Bewertet werden:

- Wortfehlerrate.
- Erkennungsrate wichtiger Projektbegriffe.
- Ausgelassene Wörter.
- Erfundenes Transkript.
- Erkennungsdauer.
- CPU-Auslastung.
- RAM-Verbrauch.
- VRAM-Verbrauch.

Vorgeschlagene Zielwerte:

- Wortfehlerrate bei klarer deutscher Sprache: höchstens 10 Prozent.
- Erkennung definierter Projektbegriffe nach Wörterbuchoptimierung: mindestens 90 Prozent.
- Keine schlechtere Erkennungsqualität als die vorhandene NEXUS-Lösung.
- Möglichst Echtzeitverarbeitung auf der vorhandenen Hardware.

Die Werte sind Abnahmeziele, keine zugesicherten Modellleistungen.

## 19.03 Sprachaktivierungstest

Mindestens:

- 30 Minuten Stille und typische Umgebungsgeräusche.
- 20 kurze Sprachaufnahmen.
- 20 längere Gedanken.
- 10 Sprachabschnitte mit längeren Sprechpausen.
- 10 Tests während NEXUS-Sprachausgabe.
- Mikrofontrennung und Wiederverbindung.
- Wechsel zwischen Aufnahme und Datenschutzpause.

Ziele:

- Keine verlorenen Testaufnahmen im störungsfreien Betrieb.
- Keine dauerhaft gespeicherten reinen Stillesegmente.
- Keine wiederholten TTS-Aufnahmeschleifen.
- Keine abgeschnittenen Satzanfänge im regulären Testbetrieb.
- Fehlauslösungen erfassen und durch Kalibrierung reduzieren.

## 19.04 Performanceabnahme

Vorgeschlagene Ziele:

- Leerlauf möglichst unter 2 Prozent durchschnittlicher Gesamt-CPU-Auslastung auf dem Ziel-PC.
- Leerlauf möglichst unter 300 MB zusätzlichem Arbeitsspeicher für den Sprachdienst ohne geladenes STT-Modell.
- Kein dauerhaft belegter großer STT-GPU-Speicher nach erfolgreichem Modell-Timeout.
- Keine erhebliche Verschlechterung der Blender- oder Unreal-Performance im Aufnahmeleerlauf.
- Warteschlange bleibt unter Last funktionsfähig.

Messverfahren und endgültige Grenzwerte werden nach der Hardwareanalyse festgelegt.

## 19.05 Wiederherstellungstest

- Unerwartetes Beenden des STT-Workers.
- Neustart des Sprachdienstes.
- Neustart von Windows.
- Fehlerhafte Audiodatei.
- Fehlende Modelldatei.
- Unvollständiger Modell-Download.
- Voller Datenträger.
- Fehlerhafte Datenbankoperation.
- GPU-Speichermangel.
- Verbindungsfehler zu OpenWebUI.

Bereits fertiggestellte Aufnahmen dürfen nicht verloren gehen oder doppelt importiert werden.

---

# 20. Dokumentationspflicht

Für jedes Arbeitspaket sind zu dokumentieren:

- Ziel.
- Voraussetzungen.
- Betroffene Dateien.
- Implementierte Funktionen.
- Neue Abhängigkeiten.
- Konfigurationsänderungen.
- Ausgeführte Tests.
- Testergebnisse.
- Bekannte Einschränkungen.
- Offene Punkte.
- Rückrollmöglichkeit.
- Abnahmestatus.

Vorgeschlagene Dokumente:

- IST_ANALYSE_SPEECH_CORE.md
- ARCHITEKTUR_SPEECH_CORE.md
- MODELL_UND_LIZENZREGISTER.md
- API_DOKUMENTATION.md
- INSTALLATION.md
- BEDIENUNGSANLEITUNG.md
- BENCHMARK_ERGEBNISSE.md
- DATENSCHUTZ_UND_SICHERHEIT.md
- FORTSCHRITT.md
- ABNAHMEBERICHT.md

---

# 21. Technische Referenzen

Deutsches Originalmodell:
https://huggingface.co/primeline/whisper-large-v3-turbo-german

Alternatives deutsches Modell:
https://huggingface.co/primeline/whisper-large-v3-german

Allgemeines Whisper-Modell:
https://huggingface.co/openai/whisper-large-v3-turbo

Faster Whisper:
https://github.com/SYSTRAN/faster-whisper

CTranslate2:
https://opennmt.net/CTranslate2/

Silero VAD:
https://github.com/snakers4/silero-vad

Sounddevice:
https://python-sounddevice.readthedocs.io/

OpenWebUI STT:
https://docs.openwebui.com/features/chat-conversations/audio/speech-to-text/stt-config/

OpenWebUI lokaler Sprachserver:
https://docs.openwebui.com/features/chat-conversations/audio/speech-to-text/self-hosted-stt/

OpenWebUI Erweiterungen:
https://docs.openwebui.com/features/extensibility/

SQLite WAL:
https://www.sqlite.org/wal.html

SQLite FTS5:
https://www.sqlite.org/fts5.html

---

# 22. Definition des fertigen Systems

NEXUS besitzt ein einheitliches, lokal betriebenes deutsches Sprachsystem, das Gedanken automatisch erfassen, transkribieren, archivieren, durchsuchen und für weitere Projektarbeit bereitstellen kann.

Das System ist in die bestehende OpenWebUI- und NEXUS-Infrastruktur eingebunden.

Es benötigt keine separate kommerzielle Diktier-App und keinen verpflichtenden externen Sprachdienst.

Die gesamte Sprachinfrastruktur ist zentral steuerbar, ressourcenschonend, nachvollziehbar und modular erweiterbar.

Die produktive Freigabe erfolgt erst nach dokumentierten Funktions-, Qualitäts-, Performance- und Wiederherstellungstests.


---

# TEIL VI-A – IMPLEMENTIERUNGSAUFTRAG NEXUS SPEECH CORE

*Quelle: `Master_Plan_BAUen/01_Teilplaene/Spracherkennung/Implementierungsauftrag.md` · SHA-256 `398dbd38c06f884cc83ffee64a017ca0893ec9bde0886a60f87455bf96ba75da` · unverändert übernommen*

---

# IMPLEMENTIERUNGSAUFTRAG – NEXUS SPEECH CORE

Arbeite im bestehenden Projekt:

E:\AI Programms\VSCODE PLANUNG\OPENWEBUI TRAINING

Verwende als verbindliche Planungsgrundlage:

NEXUS_MASTERPLAN_SPRACHERKENNUNG_UND_GEDANKENREKORDER_V1.0.md

Suche die Datei innerhalb der vorhandenen Projektwissensbank.

## Aufgabe

Erweitere die bestehende NEXUS- und OpenWebUI-Infrastruktur um den im Masterplan definierten zentralen Speech Core mit deutscher Spracherkennung, sprachaktiviertem Gedankenrekorder, Gedankenarchiv, Projektwörterbuch, Ressourcenverwaltung und späterer universeller Sprachsteuerung.

## Vorgehensweise

1. Lies den vollständigen Masterplan.
2. Lies die vorhandenen NEXUS-Masterpläne und Architekturunterlagen.
3. Ermittle den aktuellen Implementierungsstand.
4. Prüfe bereits vorhandene Audio- und Sprachmodule.
5. Prüfe die vorhandene Musikpipeline unter E:\AI Programms\Musik_Pipeline.
6. Ermittle vorhandene Python-Umgebungen und installierte Abhängigkeiten.
7. Prüfe vorhandene Whisper-Modelle und Modellcaches.
8. Ermittle die verfügbare Hardware und GPU-Kompatibilität.
9. Prüfe die aktuelle OpenWebUI-Version und die vorhandenen Schnittstellen.
10. Prüfe Modell- und Paketlizenzen.
11. Erstelle eine Ist-Analyse und einen konkreten Integrationsplan.
12. Unterteile den Masterplan in die definierten Phasen F01 bis F06 und die zugehörigen Arbeitspakete AP01 bis AP44.
13. Beginne anschließend mit F01 und führe die freigegebenen Arbeitspakete strukturiert aus.

## Verbindliche Regeln

- Keine unnötigen Neuinstallationen.
- Keine doppelte Sprachpipeline.
- Keine zweite unabhängige NEXUS-Zentrale.
- Keine Beschädigung vorhandener Funktionen.
- Keine unkontrollierten Änderungen an OpenWebUI-Kernkomponenten.
- Keine verpflichtenden kostenpflichtigen APIs.
- Keine ungefragte Cloudverarbeitung privater Sprachaufnahmen.
- Keine Zugangsschlüssel oder persönlichen Aufnahmen in GitHub.
- Keine automatischen Projektänderungen aufgrund eines gewöhnlichen diktierten Gedankens.
- Keine erfundenen Test- oder Abnahmeergebnisse.
- Keine ungetesteten Modellwechsel als produktiven Standard deklarieren.
- Keine unnötigen Rückfragen bei reversiblen technischen Entscheidungen.
- Kritische oder irreversible Änderungen nur entsprechend den bestehenden Freigaberegeln.

Verwende die offiziellen technischen Referenzen des Masterplans.

## Modellstrategie

Prüfe primär:

primeline/whisper-large-v3-turbo-german

Verwende eine geeignete und lizenzrechtlich nachvollziehbare CTranslate2-Konvertierung beziehungsweise erstelle diese selbst.

Vergleiche das Modell mit der vorhandenen NEXUS-Spracherkennung und dem allgemeinen Whisper Large V3 Turbo.

Deutsch soll höchste Priorität haben.

Implementiere ein austauschbares Modellbackend.

## Arbeitsweise

Vor jedem Arbeitspaket:

- Voraussetzungen prüfen.
- Betroffene Dateien identifizieren.
- Änderungen planen.
- Rückrollmöglichkeit sicherstellen.

Nach jedem Arbeitspaket:

- Funktionen praktisch testen.
- Relevante Regressionstests ausführen.
- Ergebnis dokumentieren.
- Fortschrittsdatei aktualisieren.
- Offene Punkte kennzeichnen.
- Abnahmestatus festhalten.

Nutze bestehende NEXUS-Konventionen für Arbeitspakete und Freigabepunkte.

## Erste produktiv nutzbare Ausbaustufe

Priorisiere zunächst folgenden vollständigen vertikalen Funktionsablauf:

USB-Mikrofon → Silero VAD → Sprachsegment → deutsches Whisper-Modell → dauerhaft gespeichertes Transkript → durchsuchbares Gedankenarchiv → OpenWebUI-Bedienung.

Erst nachdem dieser Ablauf zuverlässig funktioniert, sollen optionale Sprechererkennung, Aktivierungswörter, intelligente Kategorisierung und zusätzliche Komfortfunktionen ausgebaut werden.

## Abschlussanforderung

Das Sprachsystem muss über den vorhandenen zentralen NEXUS-Starter startbar und stoppbar sein.

Der Nutzer muss seine Gedanken während der Arbeit mit Blender oder Unreal Engine aufnehmen können, ohne ein weiteres Diktierprogramm manuell bedienen zu müssen.

Führe alle vorgeschriebenen Abnahmetests durch und erstelle einen nachvollziehbaren Abschlussbericht.

Beginne jetzt mit der Bestandsanalyse und prüfe F01. Arbeite vorhandene Strukturen weiter aus, anstatt sie unnötig neu aufzubauen.


---

# TEIL VII – REGEL: NEXUS-DOKUMENTSTRUKTUR (19 PFLICHTDOKUMENTE)

*Quelle: `Master_Plan_BAUen/02_Regeln_und_Vorlagen/NEXUS_Dokumentstruktur_19_Pflichtdokumente.md` · SHA-256 `6e179b4bc80270511aebbfabd1c151b17bf140201b1e3643cf857aae89d881f6` · unverändert übernommen*

---

Dokument / Datensatz	Aufgabe	Notwendigkeit
Masterplan	Langfristige Ziele und Gesamtarchitektur	Pflicht
Bauplan	Geplante Umsetzung eines Bausteins	Pflicht
Bestandsaufnahme	Tatsächlicher Zustand vor einer Veränderung	Pflicht
Implementierungsdelta	Was wurde tatsächlich verändert?	Pflicht
Fixdelta	Welcher Fehler wurde wie behoben?	Pflicht
Planungsdelta	Warum wurde vom ursprünglichen Plan abgewichen?	Pflicht
Architekturdelta	Welche Schnittstellen und Zuständigkeiten haben sich geändert?	Pflicht
Datendelta	Welche Daten, Verträge und Datenbankschemata wurden verändert?	Pflicht
Wissensdelta	Welche neuen Erkenntnisse wurden gewonnen?	Pflicht
Fähigkeitsdelta	Was können die Agenten jetzt, was sie vorher nicht konnten?	Pflicht
Sicherheitsdelta	Welche Rechte, Schutzmaßnahmen und Risiken haben sich verändert?	Pflicht
Testbericht	Welche Funktionen wurden tatsächlich geprüft?	Pflicht
Entscheidungsregister	Warum wurde eine bestimmte Entscheidung getroffen?	Pflicht
Rückrollmanifest	Wie lässt sich eine Änderung rückgängig machen?	Pflicht
Fehlerregister	Welche Fehler sind bekannt oder noch offen?	Pflicht
Übergabezustand	Wo muss der nächste Agent weiterarbeiten?	Pflicht
Abschlussbericht	Zusammenfassung und Bewertung des Bausteins	Pflicht
Abnahmeregister	Was wurde durch den Nutzer tatsächlich abgenommen?	Pflicht
Wirksamkeitsbericht	Hat eine Änderung langfristig eine Verbesserung gebracht?	Pflicht für Lernprozesse


---

# TEIL VIII – REGEL: SKILL OPEN-SOURCE-FIRST UND ARCHITEKTURKONTROLLE

*Quelle: `Master_Plan_BAUen/02_Regeln_und_Vorlagen/Skill_Open_Source_First.md` · SHA-256 `5b90f339545b01b98f9c63cfbc2f0a65da139352603873964ff4b5c0f6eb0aba` · unverändert übernommen*

---

# SKILL – OPEN-SOURCE-FIRST UND ARCHITEKTURKONTROLLE

## Gültigkeit

Dieser Skill ist bei sämtlichen technischen Planungen, Implementierungen, Erweiterungen, Installationen und Architekturentscheidungen anzuwenden.

## Pflichtanforderungen

- Vorhandenen Projektbestand analysieren.
- Aktuelle Open-Source-Lösungen recherchieren.
- Wiederverwendbare Komponenten identifizieren.
- Funktionale Überschneidungen erkennen.
- Doppelte Geschäftslogik vermeiden.
- Konkurrierende Dienste und Datenbanken vermeiden.
- Gemeinsame Schnittstellen und zentrale Verantwortlichkeiten definieren.
- Technische Kompatibilität vor der Integration prüfen.
- Lizenzbedingungen und kommerzielle Nutzbarkeit prüfen.
- Sicherheitsrisiken und Wartungszustand berücksichtigen.
- Ressourcenverbrauch und langfristige Skalierbarkeit berücksichtigen.
- Bestehende funktionierende Komponenten schützen.
- Integrations- und Rückrollmöglichkeiten definieren.
- Kompatibilität durch praktische Tests nachweisen.

## Architekturgrundsatz

Jede zentrale Funktion besitzt eine eindeutig verantwortliche Komponente. Andere Module greifen über definierte Schnittstellen auf diese Funktion zu.

Keine unnötigen parallelen Modellinstallationen, Hintergrunddienste, Datenbanken oder Implementierungen derselben Funktion.

## Entscheidungspriorität

1. Wiederverwenden.
2. Integrieren.
3. Erweitern.
4. Begründet ersetzen.
5. Selbst entwickeln.

## Dokumentationspflicht

Vor größeren Implementierungen sind folgende Ergebnisse festzuhalten:

- Ist-Bestand.
- Recherchierte Alternativen.
- Funktionsüberschneidungen.
- Kompatibilitätsmatrix.
- Lizenzprüfung.
- Integrationsaufwand.
- Langfristige Auswirkungen.
- Begründete Architekturentscheidung.
- Integrationstests.
- Migrations- und Rückrollstrategie.

## Langfristiges Ziel

Ein zusammenhängendes, wartbares, ressourcenschonendes und modular erweiterbares Gesamtsystem entwickeln, statt einzelne voneinander unabhängige Lösungen anzusammeln.

Eigenentwicklung erfolgt nur dort, wo bestehende Lösungen die Anforderungen nicht ausreichend erfüllen.


---

# ANHANG – IDEE: EIGENE NEXUS-DESKTOP-ANWENDUNG (EXE), ERSTER ENTWURF

*Quelle: `Master_Plan_BAUen/03_Ideen_und_Entwuerfe/EXE_Desktop_Anwendung_Erster_Entwurf.md` · SHA-256 `c5332fbb2fc2301c5399e914409e923a6f61a2a1d255a91b857cb426792f4eea` · unverändert übernommen*

---

Ja, definitiv. Du könntest später aus NEXUS eine eigenständige Windows-Anwendung machen, die OpenWebUI im Hintergrund als KI-Zentrale verwendet.

Allerdings müssen wir zwischen zwei Arten von Performance unterscheiden:
- Oberfläche: Eine gut entwickelte Desktop-Anwendung kann bei großen Dateimengen deutlich flüssiger reagieren als die aktuelle Browseroberfläche.
- KI-Verarbeitung: Die Geschwindigkeit der Modelle, Embeddings und Wissensindexierung verbessert sich allein durch eine Desktop-Anwendung nicht. Dafür müssen wir die Hintergrundverarbeitung optimieren.
Ich würde OpenWebUI deshalb jetzt weiter ausbauen und später eine eigene NEXUS-Oberfläche entwickeln, anstatt OpenWebUI komplett zu ersetzen.
So würde ich NEXUS langfristig aufbauen
NEXUS Desktop
Dein eigenes Windows-Programm
KI-Chat


Wissen


Agenten


Audio


Video


3D-Produktion


Programmieren


Websites


Aufträge


Projekte


Auslastung


Einstellungen





NEXUS Manager
Modellwahl · Auftragsverwaltung · Berechtigungen · Programmsteuerung

OpenWebUI API


Ollama


Wissensdatenbank


Dateisynchronisierung




Externe Programme
Blender


Unreal Engine


DaVinci Resolve


LMMS


Applio


ComfyUI


GitHub


Audacity


VS Code





OpenWebUI besitzt bereits eine umfangreiche REST-API für Chats, Modelle, Wissensdatenbanken und Werkzeuge. Dadurch können wir eine eigene Oberfläche entwickeln und die bisherige Arbeit weiterverwenden. 
Open WebUI+2

Welche Technik sollten wir verwenden?
Technik	Performancepotenzial	Eignung
OpenWebUI im Browser	Gut	Aktuelle Entwicklungsphase
Einfacher Desktop-Webwrapper	Ähnlich zum Browser	Geringer Mehrwert
Electron	Gut, tendenziell höherer Ressourcenbedarf	Möglich
Tauri + Rust	Gut, abhängig von Umsetzung	Sehr geeignet
C# / WPF	Gut, native Windows-Oberfläche	Sehr geeignet
Python + PySide6	Gut	Schnelle Entwicklung

Ich würde für NEXUS zunächst Tauri mit Rust in Betracht ziehen. Damit können wir moderne Benutzeroberflächen mit lokalen Systemfunktionen verbinden. Tauri verwendet unter Windows allerdings ebenfalls eine Web-Rendering-Engine (WebView2). Es ist deshalb nicht automatisch schneller als ein Browser. 
Tauri

Was wir tatsächlich verbessern könnten
- Große Ordnerstrukturen bedarfsgerecht laden.
- Dateien direkt von der Festplatte lesen.
- Wissensdatenbanken im Hintergrund aktualisieren.
- Mehrere unabhängige Arbeitsfenster öffnen.
- Lange Chatverläufe flüssiger darstellen.
- CPU-, RAM- und VRAM-Auslastung überwachen.
- KI-Modelle bedarfsgerecht laden und entladen.
- Programme automatisch starten und schließen.
- Unterbrochene Arbeitsaufträge nach einem Neustart fortsetzen.
- Fortschrittsanzeigen für sämtliche laufenden Aufgaben bereitstellen.
- Fehlerhafte Dateiimporte automatisch erkennen.
- Lokale Projekte ohne manuelles Hochladen durchsuchen.
Sinnvolle Entwicklungsreihenfolge
1. NEXUS-Grundfunktionen
   
   Aktuelle Phase
   OpenWebUI, Modelle, Werkzeuge, Sprache und Programmsteuerung fertigstellen.
2. Wissensmanagement optimieren
   
   Automatische Synchronisierung, Dateifilter, Indexierung und Projektzugriff.
3. Autonome Agenten
   
   Auftragsverteilung, Fehlerkorrektur, GitHub und Website-Wartung.
4. Zentrale NEXUS-API
   
   Alle Funktionen unabhängig von der Benutzeroberfläche verfügbar machen.
5. NEXUS Desktop entwickeln
   
   Eigenes Windows-Programm mit individuell gestalteten Bedienfenstern.
6. Performanceoptimierung
   
   Ladezeiten, Speicherbedarf und Hintergrundprozesse messen und verbessern.
Wichtig wäre, dass wir bereits jetzt alle neuen NEXUS-Funktionen möglichst unabhängig von der OpenWebUI-Oberfläche entwickeln. Dann müssen wir später nicht alles neu programmieren.

Dein aktuelles Ladeproblem würde ich trotzdem separat beheben. Eine Desktop-Anwendung allein löst keine langsame Wissensindexierung. Deren tatsächlichen Engpass haben wir noch nicht ermittelt.


---

ENDE DES ENDGÜLTIGEN MASTERPLANS V3.3

## Fortschreibung 18.12.2026 – R1.1 V2.4

Maßgeblich für R1.1 ist jetzt V2.4 (MusikPipeline_bauplan/stabilisierungspläne). Planner: 97 von 100 zurückgehaltenen Fällen richtig, alle 26 kritischen, in Open WebUI eingebunden. Blockierender GPU-Platz behoben. Neu: Lernen mit Freigabe, Spuren und Sänger austauschen, Live-Hinweise, Auftragverzeichnis ohne gelöschte Einträge. Nachweis: SONGEDITOR/R1_1_V24_Stabilisierung_2026-12-18. Offen: echter Song aus dem Chat, 2-Stunden-Lauf, Abnahme.
