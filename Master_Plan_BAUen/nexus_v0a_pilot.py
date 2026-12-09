"""Run the V0a component pilot against an isolated copy of the NEXUS SQLite state."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def validate(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return set(data) == {"anzahl"} and type(data["anzahl"]) is int


def write(path, value):
    path.write_text(json.dumps({"anzahl": value}), encoding="utf-8")


def run(nexus, root, phase):
    os.environ["NEXUS_DB"] = str(root / "pilot.sqlite")
    sys.path.insert(0, str(nexus))
    import auftraege
    import fehlerbuch
    import lernbuch

    project = "KIZ"
    consumer = "aporia-coder"
    output = root / "ergebnis.json"
    if phase == "prepare":
        request = dict(ziel="JSON Anzahl als Ganzzahl schreiben", projekt_id=project,
                       rolle="aporia-planer", quelle="v0a-pilot", schluessel="v0a-json-01")
        job, error = auftraege.anlegen(request)
        assert job and not error, error
        duplicate, error = auftraege.anlegen(request)
        assert duplicate["auftrag_id"] == job["auftrag_id"] and error.startswith("J04")
        write(output, "12")
        assert not validate(output)
        failure, _ = fehlerbuch.erfassen("v0a-pilot", "Programmfehler",
                                          "anzahl has JSON type string; integer required",
                                          auftrag_id=job["auftrag_id"])
        assert failure
        write(output, 12)
        assert validate(output)
        rule = "anzahl muss als JSON-Ganzzahl geschrieben werden."
        candidate, error = lernbuch.vorschlagen(
            "L1", "JSON anzahl Ganzzahl", rule, "anzahl als String",
            "Validator: String abgelehnt, Ganzzahl akzeptiert",
            projekt=project, rolle=consumer, herkunft="fehlerbuch:" + str(failure))
        assert candidate and not error, error
        assert not lernbuch.korrekturen_fuer(project, consumer, "JSON anzahl")
        assert lernbuch.freigeben(candidate, "").startswith("F01")
        assert not lernbuch.freigeben(candidate, "simulierte Pilotfreigabe")
        print("Fehler, Korrektur, Kandidat und simulierte Freigabe belegt", flush=True)
    else:
        query = "JSON anzahl"
        assert not lernbuch.korrekturen_fuer("FREMDPROJEKT", consumer, query)
        assert not lernbuch.korrekturen_fuer(project, "aporia-auswerter", query)
        correction = lernbuch.korrekturen_fuer(project, consumer, query)
        assert "JSON-Ganzzahl" in correction
        write(output, "37")
        assert not validate(output)
        write(output, int("37") if "JSON-Ganzzahl" in correction else "37")
        assert validate(output)
        entries = lernbuch.liste("freigegeben")
        assert len(entries) == 1
        anonymous = bool(lernbuch.korrekturen_fuer(project, "", query))
        print("Neuer Prozess: Baseline fehlerhaft, deterministische Anwendung bestanden")
        print(f"Rollenloser Abruf an interner Lernbuchfunktion: {anonymous}")
        assert not lernbuch.zuruecknehmen(entries[0][0])
        assert not lernbuch.korrekturen_fuer(project, consumer, query)
        print("Widerruf wirksam")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nexus", type=Path)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--phase", choices=("prepare", "consume"))
    options = parser.parse_args()
    if options.phase:
        if not options.root or not (options.root / ".v0a-test").is_file():
            parser.error("isolated pilot directory required")
        run(options.nexus.resolve(), options.root, options.phase)
    else:
        with tempfile.TemporaryDirectory(prefix="nexus-v0a-") as directory:
            (Path(directory) / ".v0a-test").touch()
            for phase in ("prepare", "consume"):
                subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()),
                                str(options.nexus.resolve()), "--root", directory,
                                "--phase", phase], check=True, timeout=30)
