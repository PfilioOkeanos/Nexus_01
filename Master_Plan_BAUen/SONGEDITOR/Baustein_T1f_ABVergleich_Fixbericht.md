# Fixbericht T1f – A/B-Vergleich

## 12.12.2026

- Windows brach eine Testverbindung bei einem absichtlich fremden POST-Ursprung gelegentlich ab, bevor die 403-Antwort ankam. Der Steuerdienst verwirft bei gesperrten Anfragen kleine Restdaten mit kurzer Zeitgrenze, ohne sie auszuwerten. Die G- und F-HTTP-Tests liefen danach in wiederholter Ausführung durch.
