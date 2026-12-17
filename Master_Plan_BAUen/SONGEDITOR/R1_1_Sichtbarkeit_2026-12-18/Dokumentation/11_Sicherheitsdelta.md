> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 11 Sicherheitsdelta

- Globaler Batch nur über die bestehende Rechteprüfung `berechtigung.darf(rolle, "einreihen", kanal)`; im Chat weiterhin Bestätigungsdialog `frage_nutzer`.
- Werkzeug `stand` ist lesend (GET ohne Token, wie bisher `/api/reparatur`); POST bleibt CSRF/Bearer-geschützt (steuerung_auth 28/28).
- Router: Fremddomänen (Blender, Unreal, DaVinci, Code, Pipe, Laptop …) werden nicht zur Musik-Reparatur geleitet; Reparaturwort allein entscheidet nicht.
- Kein Secret in Logs/HTML; Testbanner nur gegen Fake-Server.
