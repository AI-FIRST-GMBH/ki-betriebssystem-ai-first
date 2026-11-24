"""Prüft die Datei, die Einsteiger herunterladen und als Einrichtungs-Skill hochladen: das Repository als ZIP.

GitHub baut diese ZIP („Code“ › „Download ZIP“) mit git archive. Darin liegt ein einziger Ordner obenauf, in ihm alles, was
nicht in .gitattributes mit export-ignore ausgenommen ist. Die SKILL.md im Hauptordner macht die ZIP zum Skill.

Langdock nimmt eine Skill-ZIP nur an, wenn (https://docs.langdock.com/en/using-langdock/skills/creating-skills, Stand
24.11.2026): SKILL.md oben im Archiv oder in einem einzigen Ordner obenauf, nur erlaubte Dateitypen, höchstens 200 Dateien,
ZIP höchstens 25 MB, entpackt höchstens 20 MB, je Datei höchstens 5 MB; Name höchstens 64, Beschreibung höchstens 1.024
Zeichen. Dateien ohne Endung (LICENSE, .gitignore) stehen nicht in der Liste der erlaubten Typen.

Aufruf aus dem Hauptordner:
  python3 .github/pruefung/pruefe_download.py               baut die ZIP aus dem aktuellen Stand und prüft sie
  python3 .github/pruefung/pruefe_download.py --zip <pfad>  prüft eine fertige ZIP, z. B. die von GitHub heruntergeladene

Der aktuelle Stand umfasst auch noch nicht committete Änderungen an Dateien, die git kennt; neue Dateien vorher mit
git add aufnehmen. Exit-Code 0 ohne Befund, 1 mit Befunden.
"""
import argparse
import os
import subprocess
import sys
import tempfile
import zipfile

PREFIX = "ki-betriebssystem-ai-first-main/"
ERLAUBT = {
    ".md", ".mdx", ".txt", ".py", ".sh", ".js", ".ts", ".json", ".yaml", ".yml", ".toml", ".csv", ".sql", ".xml", ".xsd",
    ".html", ".css", ".svg", ".pdf", ".docx", ".xlsx", ".pptx", ".png", ".jpg", ".jpeg", ".gif", ".webp",
}
MAX_DATEIEN = 200
MAX_ZIP = 25 * 1024 * 1024
MAX_ENTPACKT = 20 * 1024 * 1024
MAX_DATEI = 5 * 1024 * 1024
MAX_NAME = 64
MAX_BESCHREIBUNG = 1024
NIE_IM_DOWNLOAD = ("_pruef-faelle/",)


def archiv_bauen(wurzel, ziel):
    """Baut die ZIP wie GitHub (git archive, .gitattributes gilt), aus dem aktuellen Stand der bekannten Dateien."""
    stand = subprocess.run(["git", "stash", "create"], cwd=wurzel, capture_output=True, text=True, check=True).stdout.strip()
    subprocess.run(
        ["git", "archive", "--format=zip", "--prefix=" + PREFIX, "-o", ziel, stand or "HEAD"],
        cwd=wurzel, check=True,
    )


def kopf(text):
    """Liest name und description aus dem YAML-Kopf (zwischen den ersten beiden Zeilen ---)."""
    zeilen = text.splitlines()
    if not zeilen or zeilen[0].strip() != "---":
        return {}
    werte = {}
    for zeile in zeilen[1:]:
        if zeile.strip() == "---":
            break
        if ":" in zeile and not zeile.startswith(" "):
            schluessel, wert = zeile.split(":", 1)
            werte[schluessel.strip()] = wert.strip().strip('"')
    return werte


def befunde(zip_pfad):
    funde = []
    if os.path.getsize(zip_pfad) > MAX_ZIP:
        funde.append(f"ZIP größer als {MAX_ZIP} Bytes")
    with zipfile.ZipFile(zip_pfad) as z:
        dateien = [i for i in z.infolist() if not i.filename.endswith("/")]
        oben = {i.filename.split("/")[0] for i in dateien}
        if len(oben) != 1 or any("/" not in i.filename for i in dateien):
            funde.append(f"nicht genau ein Ordner obenauf: {sorted(oben)}")
        ordner = sorted(oben)[0] + "/" if oben else ""
        if ordner + "SKILL.md" not in z.namelist():
            funde.append("SKILL.md fehlt im Ordner obenauf")
        else:
            werte = kopf(z.read(ordner + "SKILL.md").decode("utf-8"))
            if not werte.get("name"):
                funde.append("SKILL.md: name fehlt im Kopf")
            elif len(werte["name"]) > MAX_NAME:
                funde.append(f"SKILL.md: name länger als {MAX_NAME} Zeichen")
            if not werte.get("description"):
                funde.append("SKILL.md: description fehlt im Kopf")
            elif len(werte["description"]) > MAX_BESCHREIBUNG:
                funde.append(f"SKILL.md: description hat {len(werte['description'])} Zeichen, erlaubt {MAX_BESCHREIBUNG}")
        if len(dateien) > MAX_DATEIEN:
            funde.append(f"{len(dateien)} Dateien, erlaubt {MAX_DATEIEN}")
        if sum(i.file_size for i in dateien) > MAX_ENTPACKT:
            funde.append(f"entpackt größer als {MAX_ENTPACKT} Bytes")
        for i in dateien:
            name = i.filename
            if os.path.splitext(name)[1].lower() not in ERLAUBT:
                funde.append(f"Dateityp nicht erlaubt: {name}")
            if i.file_size > MAX_DATEI:
                funde.append(f"Datei größer als {MAX_DATEI} Bytes: {name}")
            for teil in NIE_IM_DOWNLOAD:
                if teil in name:
                    funde.append(f"gehört nicht in den Download: {name}")
    return funde


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prüft das Repository als ZIP zum Herunterladen und Hochladen.")
    parser.add_argument("--zip", help="fertige ZIP prüfen statt sie aus dem aktuellen Stand zu bauen")
    args = parser.parse_args(argv)
    if args.zip:
        funde = befunde(args.zip)
        dateien = len([n for n in zipfile.ZipFile(args.zip).namelist() if not n.endswith("/")])
    else:
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "download.zip")
            archiv_bauen(os.getcwd(), ziel)
            funde = befunde(ziel)
            dateien = len([n for n in zipfile.ZipFile(ziel).namelist() if not n.endswith("/")])
    for fund in funde:
        print(fund)
    if funde:
        print(f"{len(funde)} Befunde. Langdock würde diese ZIP so nicht als Skill annehmen.")
        return 1
    print(f"Download-ZIP passt ({dateien} Dateien).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
