# NEXUS AP01 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Alter Hinweis auf auslaufende Windows-Evaluation | Überholt | Windows 11 Home und Aktivierung belegt. Im Inventar den aktuell geprüften Stand führen. |
| ERR-001 und ERR-002 · Gemini-Verlauf und Groq-Fehler | Offen | Modell-, Verlauf- und Eingabelimits getrennt prüfen. Simulierte und reale Fehler unterscheiden. |
| ERR-003 · Modellwahl beim ersten Versuch | Offen | Möglichen Kaltstart des Klassifikators messen und Wiederholbarkeit dokumentieren. |
| ERR-006 · Feste Wartezeit und Startabfolge | Offen | Bereitschaft je Dienst prüfen. Kaltstart, zweiter Start und fehlende Abhängigkeit gemäß AP01-T01/T02 testen. |
| Kontingentsperren derzeit nur im Speicher | Offen | Dauerhafte Sperren und Wartezeiten mit Neustart gemäß AP01-T03 prüfen. |

Je Korrektur werden betroffene Version, Änderung, Test und gegebenenfalls Rückweg ergänzt.

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| W1 Datenregel widersprach AP01-T04 | AP01-T04 | Projektprompt bleibt lokal | Projektprompt an freigegebene Modelle, persönliche Daten nie in die Cloud | Nutzerentscheidung 06.12. | AP02.01b ist Voraussetzung, Schalter erst danach |
| Schwierigkeit zu grob | AP01.03 | leicht/mittel/schwer | D0–D4 plus Fähigkeitsprüfung | Auftrag verlangt mehrdimensionales Profil | AP03.09a liefert D, AP03.10 misst je D |
| Kein Bootstrap vor Messwerten | AP01.03 | Router setzte implizit Messwerte voraus | AP01.03a Bootstrap, AP01.03c erst mit Messwerten | Zyklus AP01↔AP03 vermeiden | Bau-Reihenfolge Schritte 4 und 11 |
| Ungeprüfte Modelle könnten nach Score gewählt werden | AP01.03 | nicht geregelt | Status `kandidat` ist harter Ausschluss | Keine erfundenen Leistungswerte | AP01.03b, AP01-T04/T09 |
| Mehrere Vertragsbeschreibungen drohten | gesamter Plan | Verträge in mehreren Paketen erwähnt | Vertragsverzeichnis mit genau einem Eigentümer | Doppelte Schnittstellen vermeiden | alle AP verweisen statt beschreiben |
