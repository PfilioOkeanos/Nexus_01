# NEXUS Sound-Pipeline – Fixbericht (06.12.2026)

- **F1 LMMS-Export defekt:** LMMS 1.2.2 schreibt beim automatischen Export Speichermüll in die ersten 128 Samples. Codex' Wiederholung scheiterte bei fünf Spuren dreimal. Behebung in `lmms_render.py`: ein Takt Vorlauf, danach exakt abgeschnitten. Grenze: Bei Tempowechsel im Vorlauf-Takt stimmt der Schnitt nicht.
- **F2 Falsches Tempo:** LMMS schneidet Tempo 91,99998 auf 91 ab, das Stück wurde dadurch 1 % länger. Behebung in `lmms_project.py`: ganze BPM.
- **F3 Audiolinks:** Codex hat `/datei` auf `06_Ausgabe` begrenzt. Das Studio legt den Gesamtmix deshalb dort als Kopie ab.
- **F4 Test angepasst:** `ap0401_musik_tool_test.py` versteht das neue Ergebnis (Grafik und Text).
