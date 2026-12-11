# Vorlagen für Bauplan und Abschlussbericht

Beide Vorlagen gelten für APORIA und KI-Zentrale. Abschnitte, die nicht passen, mit „entfällt (Grund)“ stehen lassen statt löschen. So sieht der nächste Leser, dass daran gedacht wurde.

## Bauplan

```markdown
# <Baustein> – <Titel> · Bauplan

Datum: TT.MM.JJJJ · Grundlage: <letzter Abschlussbericht> · Freigabe: <Wortlaut des Nutzers>

## Ziel
<1–3 Sätze: was danach geht, wofür es die Grundlage ist>

## Ausgangslage (geprüft)
- <was existiert, mit Datei/Pfad; was fehlt>

## Bausteine
1. <Teil> – <Datei> – <Inhalt>

## Prüfung des Plans
- Wiederverwendung: …
- Datenhoheit / Schnittstellen: …
- Fehlerfälle: … (mit Fehlercodes)
- Leistung: …
- Sicherheit: …
- Offene Entscheidungen: <keine | Liste – dann anhalten>

## Tests
| Nr | Test | Erwartung |
|---|---|---|
| T1 | Positiv … | … |
| T2 | **Negativ** … | … |
| T3 | **Fehlerinjektion** … | … |
| T4 | **Grenze** … | … |
| T5 | **Sicherheit** … | … |
| T6 | Regression … | … |
```

## Abschlussbericht

```markdown
# <Baustein> – <Titel> · Abschlussbericht

Datum: TT.MM.JJJJ · Grundlage: <Bauplan> · Freigabe: <Wortlaut>
Nachweisstufe: **<Getestet | …>** (<welche Tests>; offen: <was der Nutzer noch bestätigen muss>)

## Was jetzt existiert
| Teil | Datei / Ort (Sicherung) | Inhalt |
|---|---|---|

## Testergebnisse
| Nr | Test | Ergebnis (mit Zahlen) |
|---|---|---|

### Verlauf von Fehlern und Behebungen
1. <Fehler> – Ursache – Behebung – Nachweis

## Gefundene Widersprüche (dokumentiert, nicht behoben)
- <Datei A sagt …> / <Datei B sagt …>

## Einschränkungen
- <ehrlich, auch Befunde gegen die eigene Arbeit>

## Empfehlung nächster Baustein
- <Optionen; der Nutzer entscheidet>
```

Für APORIA zusätzlich: SHA-256-Liste der geänderten Dateien und die Einträge für CHANGELOG/STATUS/TESTS/DECISIONS/OPEN_TASKS.

## Torprotokoll (Pflicht seit baustein-zyklus 2.0)

Je Redline-Phase eine Zeile nach `nexus-redline/references/phasenprotokoll.md`: Phase · Nachweise · offene Blocker · Verbessern · Lernen · Entscheidung (BESTANDEN / NACHBESSERUNG / ZURUECK zu Phase N / ERNEUTE_PRUEFUNG / ABLEHNUNG / MENSCHLICHE_FREIGABE). Rücksprünge mit Befund → Ursache → Zielphase.
