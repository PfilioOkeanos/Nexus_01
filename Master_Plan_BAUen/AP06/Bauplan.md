# NEXUS AP06 – Auslieferung, Simulation und Gesamtabnahme

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP01–AP05 für die gemeinsame Kernabnahme. Externe Fachbereiche werden separat geprüft und freigegeben.

**Ergebnis:** Geprüfte Produktionsaufträge sind auslieferbar. NEXUS hat nachvollziehbare Freigaben, Betriebsstatus und einen getesteten Rückweg.

## Aufgaben

1. **AP06.01 · Geprüfte Modelle für den Verkauf bündeln.** Drei Modelle samt Vorschauen und Exportnachweisen aus AP04 übernehmen. Versions- und Dateiliste, Nutzungsbedingungen und Lizenznachweise im ZIP bündeln und ein Inserat entwerfen. Prüfen, ob die entpackten Dateien den geprüften Eingaben entsprechen. Die fachliche Modellprüfung bleibt bei AP04. Konto, Plattform, Dateien und Preis werden beim konkreten Veröffentlichungsschritt bestätigt.
2. **AP06.02 · YouTube, TikTok, Instagram und Facebook für eigene Kanäle anbinden.** Neue Videos aus AP05 übernehmen und Text, Beschreibung und plattformgerechte Vorschau zusammenstellen. Je Kanal die tatsächlich unterstützten Schritte für Entwurf, Upload, Veröffentlichung und Status dokumentieren. Eigene Accounts im AP02-Projektregister nutzen. Der Prompt kann einen Vorgang vorbereiten, die externe Veröffentlichung braucht eine konkrete Freigabe für Kanal, Medien und Text. Testbeiträge über den bestehenden Auftragsabbruch zurückziehen. Sicherheitsaufklärung kann mit fiktiven Beispielen als lokaler Entwurf entstehen.
3. **AP06.03 · Aktienanalyse und kleine Kauf-/Verkaufsorders stufenweise anbinden.** Vorhandenes Handelssystem nutzen. Zuerst Aktien anhand datierter und nachvollziehbarer Marktdaten lesend vergleichen. Datengrundlage, Annahmen und Unsicherheit in der Analyse zeigen. FIN0–FIN3 umfassen Offline-Daten, lesenden Zugriff, Paper-Trading und gegebenenfalls eine Broker-Sandbox. Eine spätere, getrennt freizugebende FIN4-Stufe hält echte Kleinorders als Projektziel fest. Dafür müssen Broker, mögliche Ordergrößen und Kosten geprüft sein. Test- und Echtkonten technisch trennen. Für jede reale Order sind konkrete Bestätigung von Konto, Wertpapier, Kauf oder Verkauf, Betrag oder Stückzahl und Limits sowie eine technische Risikoprüfung erforderlich. Sprachbefehle und Modellantworten lösen alleine keine Order aus. Bei unklarem Status, Teilfüllungen oder Timeout zuerst beim Broker abgleichen. Der AP02-Auftragskern speichert die externe ID und verhindert doppeltes Senden.
4. **AP06.04 · Betriebsansicht und visuelle Berichte erzeugen.** Dienste, Modelle und Ressourcen aus AP01, Aufträge und Freigaben aus AP02, Agenten- und Prüfnachweise aus AP03 sowie Artefakte aus AP04/AP05 zusammen anzeigen. Für jeden komplexen Bericht, etwa mit Vergleich, zeitlichem Verlauf oder mehreren Teilaufgaben, automatisch eine passende auftragsbezogene Ansicht erstellen. Je nach Inhalt eine Tabelle, ein Diagramm oder eine Zeitleiste mit Quellen, Einheiten und offenen Prüfpunkten erzeugen. Eine lesbare Textfassung mitliefern. Release- und Rollback-Entscheidungen im Änderungsjournal mit Git-Commit und Artefakt-IDs verknüpfen.
5. **AP06.05 · Eigene Verbesserungen und Updates kontrolliert übernehmen.** NEXUS erkennt verfügbare Updates und wiederkehrende Fehler, erstellt Vorschläge und lässt vorbereitete Änderungen automatisiert in isolierter Umgebung testen. AP03 liefert bestätigte Lernergebnisse und defensive Sicherheitsfixes. Ein gemeinsames SDK erst nach mehreren erprobten Adaptern aus dem AP02-Vertrag ableiten. Herkunft, Version, Kompatibilität, Rechte, Lizenz, Kosten und Rückweg im Manifest festhalten. Entwicklung, Test und Betrieb trennen. Vorab freigegebene risikoarme Updates erst nach erfolgreicher Prüfung und vorbereitetem Rollback einspielen. Änderungen an Systemrechten, Kosten, Sicherheitskern oder Produktionsfreigaben unterliegen einer gesonderten Freigabe. Ein fehlgeschlagenes Update stellt den letzten gültigen Stand wieder her und meldet die Ursache.
6. **AP06.06 · Den integrierten Kernbetrieb abnehmen.** Die gezielten Einzeltests und Prüfdateien aus AP01–AP05 referenzieren. Zusätzlich in einer frischen Open-WebUI-Sitzung den zusammenhängenden Weg vom Start bis zur geprüften Datei ausführen. Diesen Gesamtweg mit mehreren Aufträgen, einem Neustart, Kontingenterschöpfung und Not-Aus prüfen. Nachtbetrieb nutzt vorab erlaubte R0–R2-Aufgaben, das vorhandene Wiederholungsbudget und das Null-Kosten-Profil. Veröffentlichung, Handelssimulation und optionale Erweiterungen haben getrennte Freigaben.
7. **AP06.07 · Märkte und Einnahmemöglichkeiten untersuchen.** Für freigegebene Produktideen Nachfrage, vergleichbare Angebote, Aufwand, Kosten und mögliche Erlösmodelle anhand datierter Quellen untersuchen. Geschäftsideen wie eigene 3D-Pakete, Medienleistungen oder Websites priorisieren. Beobachtungen, Annahmen und offene Fragen trennen. Der Bericht enthält nächste kleine Tests, damit Ideen überprüfbar bleiben. Die visuelle Darstellung nutzt AP06.04.

## Übergabe

Der Abschlussbericht verweist auf die technischen Nachweise der zuständigen Pakete, benennt die zusätzlich geprüften Paket- und Gesamtabläufe und hält freigegebene Versionen fest.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP06-T01 · Gesamtaufträge und Nachtbetrieb | Chat, Werkzeug, Auftrag, Datei und Prüfbericht sind verbunden. Wiederanlauf, Kapazitätsgrenze und Not-Aus wurden mit Testdaten geprüft. |
| AP06-T02 · Asset-Paket und Social Media | Drei geprüfte Modelle samt Vorschau liegen im ZIP. Post bleibt Entwurf. Ein geplanter Testpost ist ohne externen Aufruf abbrechbar. |
| AP06-T03 · Aktienanalyse und Broker-Simulation | Eine Aktienanalyse weist Kursquelle, Datum und Annahmen aus. Ein reproduzierbarer Paper-Trade ergibt eine simulierte ID und einen belegten Status. Ein Echtkonto steht dem Testweg nicht zur Verfügung. |
| AP06-T04 · Erweiterung und Werkzeugwechsel | Sauberer Wechsel auf einen kompatiblen Adapter in TEST. Rechte, Lizenz, aktive Version und Prüfergebnis sind dokumentiert. |
| AP06-T05 · Fehlerhaftes Update und Rollback | Fehler wird in der Testumgebung erkannt. Der bisherige freigegebene Stand ist wiederherstellbar. |
| AP06-T06 · Freigabe und Stopp | Unvollständige Freigabe, impulsiver Sprachbefehl oder nicht autorisierte Accountänderung führen zu keiner externen Wirkung. Die Entscheidung ist nachvollziehbar. |
| AP06-T07 · Vier Social-Kanäle | Für YouTube, TikTok, Instagram und Facebook gibt es je eine passende Videovorschau und einen Status je unterstützter Aktion. Pro freigegebenem Kanal wird ein Test-Upload oder eine ausdrücklich genehmigte Testveröffentlichung nachgewiesen. Fehlende Berechtigungen bleiben als offener Punkt sichtbar. |
| AP06-T08 · Visueller Bericht | Ein komplexer Auftrag erzeugt ohne separate Layout-Anweisung eine eigene Ansicht mit einem nachvollziehbaren Vergleich oder Verlauf, Quellen und Textfassung. |
| AP06-T09 · Gate für kleine Echtgeld-Orders | Im Test wird ohne vollständige Bestätigung oder bei verletztem Limit keine Order gesendet. Kauf und Verkauf, Teilfüllung und Wiederanlauf werden zuerst in der Simulation belegt. Ein Echtbetrieb erfordert eine separate Freigabe. |
| AP06-T10 · Lernen und kontrollierte Updates | Eine bestätigte Korrektur wird in einem Folgeauftrag berücksichtigt. Ein isoliert getestetes, freigegebenes Update ist mit Version und Rückweg dokumentiert. |
| AP06-T11 · Marktanalyse und Geschäftsideen | Ein Bericht nennt datierte Vergleichsangebote, geschätzten Aufwand und Kosten sowie mehrere überprüfbare Einnahmeideen mit offenen Annahmen. |

**Herkunft:** F10–F16, Change Manager, externe Profile und Fortentwicklung aus V1.1/V1.2. Zuordnung AC-020, AC-022, AC-024, AC-026–AC-040, AC-042, AC-043, AC-045–AC-048 und PILOT-12–PILOT-20. Für die gemeinsame Integrationsabnahme führt AP06 die technischen Einzelbelege aus AP04 und AP05 zusammen.
