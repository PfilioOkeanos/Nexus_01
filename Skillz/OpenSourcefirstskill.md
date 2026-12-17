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