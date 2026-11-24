"""Baut die Datei zum Hochladen in Langdock: einrichtung-langdock.zip.

Die ZIP liegt nicht im Repository, damit es dort nur Originale gibt und keine Kopie. Sie wird bei jedem veröffentlichten
Stand von .github/workflows/release.yml gebaut und an den Release gehängt (Download unter „Releases“).

Inhalt genau wie in 2-werkzeuge/langdock.md, Abschnitt „Einrichtungs-Skill bereitstellen“: im Archiv genau ein Ordner
betriebssystem-einrichten/ (so heißt der Skill). Darin die SKILL.md des Skills und daneben, was er liest: 1-konzept/,
2-werkzeuge/langdock.md, 3-skills/ (die übrigen Skills und Vorlagen, ohne _pruef-faelle/) und 4-vorlagen/.
Langdock verlangt die SKILL.md oben im Archiv oder in einem einzigen Ordner obenauf
(https://docs.langdock.com/en/using-langdock/skills/creating-skills, Abschnitt „ZIP bundle“).

Aufruf aus dem Hauptordner:
  python3 .github/pruefung/baue_zip.py                 baut dist/einrichtung-langdock.zip (dist/ ist von git ausgenommen)
  python3 .github/pruefung/baue_zip.py --ziel <pfad>   baut die ZIP an einen anderen Ort

Die ZIP ist bei gleichem Inhalt Byte für Byte gleich (feste Zeitstempel, feste Reihenfolge).
"""
import argparse
import os
import sys
import zipfile

NAME = "einrichtung-langdock.zip"
ZIEL = os.path.join("dist", NAME)
SKILL = "betriebssystem-einrichten"
ORDNER = ("1-konzept", "3-skills", "4-vorlagen")
AUSGELASSEN = {"_pruef-faelle", ".DS_Store"}
# Der Skill selbst liegt im Archiv schon als SKILL.md im Ordner obenauf; unter 3-skills/ wäre er doppelt.
DOPPELT = os.path.join("3-skills", SKILL)
ZEIT = (2026, 1, 1, 0, 0, 0)


def inhalt(wurzel):
    """Liste von (Name im Archiv, Pfad der Quelle), sortiert."""
    eintraege = [
        (SKILL + "/SKILL.md", os.path.join(wurzel, "3-skills", SKILL, "SKILL.md")),
        (SKILL + "/2-werkzeuge/langdock.md", os.path.join(wurzel, "2-werkzeuge", "langdock.md")),
    ]
    for ordner in ORDNER:
        for verzeichnis, unter, dateien in os.walk(os.path.join(wurzel, ordner)):
            rel = os.path.relpath(verzeichnis, wurzel)
            unter[:] = sorted(
                u for u in unter if u not in AUSGELASSEN and os.path.join(rel, u) != DOPPELT
            )
            for datei in sorted(dateien):
                if datei in AUSGELASSEN:
                    continue
                pfad = os.path.join(verzeichnis, datei)
                eintraege.append((SKILL + "/" + os.path.relpath(pfad, wurzel).replace(os.sep, "/"), pfad))
    return eintraege


def bauen(wurzel, ziel):
    os.makedirs(os.path.dirname(os.path.abspath(ziel)), exist_ok=True)
    with zipfile.ZipFile(ziel, "w") as z:
        for name, quelle in inhalt(wurzel):
            info = zipfile.ZipInfo(name, date_time=ZEIT)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(quelle, "rb") as f:
                z.writestr(info, f.read())


def zips_im_repository(wurzel):
    """Alle ZIP-Dateien im Repository außer in .git/ und dist/. Soll leer sein: Gebaute Dateien gehören in den Release."""
    funde = []
    for verzeichnis, unter, dateien in os.walk(wurzel):
        if verzeichnis == wurzel:
            unter[:] = [u for u in unter if u not in {".git", "dist"}]
        for datei in dateien:
            if datei.lower().endswith(".zip"):
                funde.append(os.path.relpath(os.path.join(verzeichnis, datei), wurzel))
    return sorted(funde)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Baut die Datei zum Hochladen in Langdock.")
    parser.add_argument("--ziel", default=ZIEL, help="Pfad der ZIP (Standard: dist/einrichtung-langdock.zip)")
    args = parser.parse_args(argv)
    wurzel = os.getcwd()
    bauen(wurzel, os.path.join(wurzel, args.ziel))
    print(f"{args.ziel} gebaut ({len(inhalt(wurzel))} Dateien).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
