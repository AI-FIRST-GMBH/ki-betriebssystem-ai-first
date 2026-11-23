"""Baut die fertige Datei zum Hochladen in Langdock: 0-start-hier/einrichtung-langdock.zip.

Inhalt genau wie in 2-werkzeuge/langdock.md, Abschnitt „Einrichtungs-Skill bereitstellen“: oben im Archiv die SKILL.md des
Einrichtungs-Skills, daneben 1-konzept/, 2-werkzeuge/langdock.md, 3-skills/ ohne _pruef-faelle/ und 4-vorlagen/.

Aufruf aus dem Hauptordner:
  python3 .github/pruefung/baue_zip.py            baut die ZIP neu
  python3 .github/pruefung/baue_zip.py --pruefen  prüft nur, ob die ZIP zum Stand der Dateien passt (Exit-Code 1, wenn nicht)

Die ZIP ist bei gleichem Inhalt Byte für Byte gleich (feste Zeitstempel, feste Reihenfolge), damit ein Neubau ohne
Änderung keinen Unterschied in git erzeugt.
"""
import os
import sys
import zipfile

ZIEL = os.path.join("0-start-hier", "einrichtung-langdock.zip")
ORDNER = ("1-konzept", "3-skills", "4-vorlagen")
AUSGELASSEN = {"_pruef-faelle", ".DS_Store"}
ZEIT = (2026, 1, 1, 0, 0, 0)


def inhalt(wurzel):
    """Liste von (Name im Archiv, Pfad der Quelle), sortiert."""
    eintraege = [
        ("SKILL.md", os.path.join(wurzel, "3-skills", "betriebssystem-einrichten", "SKILL.md")),
        ("2-werkzeuge/langdock.md", os.path.join(wurzel, "2-werkzeuge", "langdock.md")),
    ]
    for ordner in ORDNER:
        for verzeichnis, unter, dateien in os.walk(os.path.join(wurzel, ordner)):
            unter[:] = sorted(u for u in unter if u not in AUSGELASSEN)
            for datei in sorted(dateien):
                if datei in AUSGELASSEN:
                    continue
                pfad = os.path.join(verzeichnis, datei)
                eintraege.append((os.path.relpath(pfad, wurzel).replace(os.sep, "/"), pfad))
    return eintraege


def bauen(wurzel, ziel):
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    with zipfile.ZipFile(ziel, "w") as z:
        for name, quelle in inhalt(wurzel):
            info = zipfile.ZipInfo(name, date_time=ZEIT)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(quelle, "rb") as f:
                z.writestr(info, f.read())


def unterschiede(wurzel, ziel):
    """Leere Liste, wenn die ZIP genau den aktuellen Stand enthält; sonst je Abweichung eine Zeile."""
    if not os.path.exists(ziel):
        return [f"{ziel} fehlt"]
    soll = {}
    for name, quelle in inhalt(wurzel):
        with open(quelle, "rb") as f:
            soll[name] = f.read()
    with zipfile.ZipFile(ziel) as z:
        ist = {n: z.read(n) for n in z.namelist()}
    funde = []
    for name in sorted(set(soll) | set(ist)):
        if name not in ist:
            funde.append(f"fehlt in der ZIP: {name}")
        elif name not in soll:
            funde.append(f"in der ZIP, aber nicht mehr im Repository: {name}")
        elif soll[name] != ist[name]:
            funde.append(f"veraltet in der ZIP: {name}")
    return funde


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    wurzel = os.getcwd()
    ziel = os.path.join(wurzel, ZIEL)
    if "--pruefen" in argv:
        funde = unterschiede(wurzel, ziel)
        for fund in funde:
            print(fund)
        if funde:
            print("Die ZIP passt nicht zum Stand. Neu bauen: python3 .github/pruefung/baue_zip.py")
            return 1
        print(f"{ZIEL} passt zum Stand ({len(inhalt(wurzel))} Dateien).")
        return 0
    bauen(wurzel, ziel)
    print(f"{ZIEL} gebaut ({len(inhalt(wurzel))} Dateien).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
