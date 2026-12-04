"""Prüftor für das öffentliche Repository: findet sensible Daten und kaputte Verweise, bevor ein Stand veröffentlicht wird.

Aufruf (aus dem Hauptordner des Repositorys):
  python3 .github/pruefung/scan.py                      prüft allgemeine Muster und Verweise (so läuft es auch in der CI)
  python3 .github/pruefung/scan.py --liste <pfad>       prüft zusätzlich Begriffe aus einer privaten Liste
  python3 .github/pruefung/scan.py --wurzel <ordner>    prüft einen anderen Ordner (für Tests)

Was geprüft wird, in allen Textdateien außer .git/:
- Notion-IDs (32 Hex-Zeichen, UUID-Form, Datenquellen-Adressen), Notion-Adressen, Slack-Webhooks
- IDs von Routinen und Sitzungen (trig_, cse_), interne Werkzeug-Kennungen (mcp__ mit Hex)
- Mailadressen; erlaubt sind nur Domains auf .example (z. B. name@musterwerk.example)
- Geldbeträge, IBAN, Telefonnummern
- relative Markdown-Links, deren Ziel nicht existiert. Externe Links (http, https, mailto) und Platzhalter in Großbuchstaben
  (z. B. DATEI.md, LINK) werden nicht geprüft, ebenso Links in Codeblöcken (zwischen ```-Zeilen), weil dort Beispiele stehen.
- YAML-Kopf von Markdown-Dateien (zwischen den Zeilen ---): Werte ohne Anführungszeichen, die „: “ oder „ #“ enthalten.
  Solche Köpfe sind ungültig, und KI-Tools lehnen den Skill beim Hochladen ab (gefunden im Test mit Langdock, 18.11.2026).
- mit --liste: Begriffe (ohne Groß- und Kleinschreibung, an Wortgrenzen) und reguläre Ausdrücke aus einer JSON-Datei
  {"begriffe": ["..."], "muster": ["..."]}. Diese Liste liegt nie im öffentlichen Repository.

Eine Zeile mit dem Kommentar `scan: erlaubt` wird übersprungen. Nur nutzen, wenn ein Treffer nachweislich harmlos ist.

Exit-Code: 0 ohne Funde, 1 mit Funden, 2 bei falschem Aufruf oder unlesbarer Liste. Python 3.9, nur Standardbibliothek.
"""
import argparse
import json
import os
import re
import sys

TEXT_ENDUNGEN = {".md", ".py", ".yml", ".yaml", ".json", ".txt", ".toml", ".cfg", ".csv", ".html"}
TEXT_NAMEN = {"LICENSE", "CODEOWNERS"}
ERLAUBT = "scan: erlaubt"

MUSTER = [
    ("Notion-ID", re.compile(r"\b[0-9a-f]{32}\b")),
    ("UUID", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)),
    ("Notion-Datenquelle", re.compile("collection" + ":" + "//")),
    ("Notion-Adresse", re.compile(r"(?:app\.notion\.com|notion\.so)\b", re.I)),
    ("Slack-Webhook", re.compile(r"hooks\.slack\.com", re.I)),
    ("Routine-ID", re.compile(r"\b(?:trig|cse)_[A-Za-z0-9]{10,}")),
    ("Werkzeug-Kennung", re.compile(r"mcp__[0-9a-f]{8}-")),
    ("Geldbetrag", re.compile(r"\d[\d.,]*\s?(?:€|EUR\b)")),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b")),
    ("Telefonnummer", re.compile(r"(?:\+\d{2}[\s/-]?\d{2,5}|\(0\d{2,5}\)|\b0\d{2,5})[\s/-]\d{3,}(?:[\s-]?\d{2,})?")),
]
MAIL = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
URL = re.compile(r"https?://[^\s)>\]]+")
# IDs in öffentlichen Web-Adressen (z. B. Artikelnummern in Hilfeseiten) sind harmlos. Notion-Adressen fängt die eigene
# Regel „Notion-Adresse“, deshalb dürfen diese beiden Arten innerhalb einer Adresse übersprungen werden.
IN_URL_ERLAUBT = {"Notion-ID", "UUID"}
LINK = re.compile(r"\]\(([^)\s]+)\)")
PLATZHALTER = re.compile(r"[A-ZÄÖÜ][A-ZÄÖÜ0-9-]{2,}")
# Dateinamen, die wie Platzhalter aussehen, aber echt sind: Links darauf werden geprüft (Befund Prüfer, 23.11.2026).
ECHTE_NAMEN = {"README", "SKILL", "AGENTS", "LICENSE", "CHANGELOG", "VORGEHEN", "CODEOWNERS"}


def ist_platzhalter(ziel):
    """Platzhalter ist ein Pfadteil, der ohne Endung ganz in Großbuchstaben steht und kein echter Dateiname ist."""
    for teil in ziel.split("/"):
        stamm = os.path.splitext(teil)[0]
        if PLATZHALTER.fullmatch(stamm) and stamm not in ECHTE_NAMEN:
            return True
    return False


def textdateien(wurzel):
    for ordner, unterordner, dateien in os.walk(wurzel):
        unterordner[:] = [u for u in unterordner if u != ".git"]
        for name in sorted(dateien):
            endung = os.path.splitext(name)[1].lower()
            if endung in TEXT_ENDUNGEN or name in TEXT_NAMEN:
                yield os.path.join(ordner, name)


def lade_liste(pfad):
    with open(pfad, encoding="utf-8") as f:
        daten = json.load(f)
    regeln = []
    for begriff in daten.get("begriffe", []):
        regeln.append(("Begriff aus Liste", re.compile(r"(?<!\w)" + re.escape(begriff) + r"(?!\w)", re.I)))
    for muster in daten.get("muster", []):
        regeln.append(("Muster aus Liste", re.compile(muster)))
    return regeln


def link_kaputt(datei, ziel):
    ziel = ziel.split("#")[0].strip("<>")
    if not ziel or re.match(r"^(?:https?|mailto):", ziel):
        return False
    pfad = os.path.normpath(os.path.join(os.path.dirname(datei), ziel))
    if os.path.exists(pfad):
        return False
    return not ist_platzhalter(ziel)


KOPF_ZEILE = re.compile(r"^\s*[\w-]+:\s(.*)$")


def pruefe_kopf(zeilen, rel):
    """Meldet Werte im YAML-Kopf, die ohne Anführungszeichen einen Doppelpunkt mit Leerzeichen enthalten."""
    funde = []
    if not zeilen or zeilen[0].strip() != "---":
        return funde
    for nr, zeile in enumerate(zeilen[1:], 2):
        if zeile.strip() == "---":
            break
        treffer = KOPF_ZEILE.match(zeile)
        if not treffer:
            continue
        wert = treffer.group(1).strip()
        if not wert or wert[0] in "\"'[{|>":
            continue
        if ": " in wert or " #" in wert:
            funde.append((rel, nr, "YAML-Kopf ohne Anführungszeichen", zeile.strip()[:60]))
    return funde


def pruefe_datei(datei, wurzel, regeln):
    funde = []
    rel = os.path.relpath(datei, wurzel)
    try:
        with open(datei, encoding="utf-8") as f:
            zeilen = f.read().splitlines()
    except UnicodeDecodeError:
        return funde
    if datei.endswith(".md"):
        funde += pruefe_kopf(zeilen, rel)
    im_code = False
    for nr, zeile in enumerate(zeilen, 1):
        if zeile.lstrip().startswith("```"):
            im_code = not im_code
        if ERLAUBT in zeile:
            continue
        url_bereiche = [(u.start(), u.end()) for u in URL.finditer(zeile)]
        for art, muster in regeln:
            for treffer in muster.finditer(zeile):
                if art in IN_URL_ERLAUBT and any(a <= treffer.start() < e for a, e in url_bereiche):
                    continue
                funde.append((rel, nr, art, treffer.group(0)))
        for treffer in MAIL.finditer(zeile):
            if not treffer.group(1).lower().endswith(".example"):
                funde.append((rel, nr, "Mailadresse", treffer.group(0)))
        if datei.endswith(".md") and not im_code:
            for treffer in LINK.finditer(zeile):
                if link_kaputt(datei, treffer.group(1)):
                    funde.append((rel, nr, "Link ohne Ziel", treffer.group(1)))
    return funde


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prüftor für das öffentliche Repository")
    parser.add_argument("--liste", help="JSON-Datei mit privaten Begriffen und Mustern")
    parser.add_argument("--wurzel", default=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    try:
        args = parser.parse_args(argv)
    except SystemExit:
        return 2
    regeln = list(MUSTER)
    if args.liste:
        try:
            regeln += lade_liste(args.liste)
        except (OSError, ValueError, re.error) as fehler:
            print(f"Liste nicht lesbar: {args.liste}: {fehler}", file=sys.stderr)
            return 2
    funde = []
    dateien = 0
    for datei in textdateien(args.wurzel):
        dateien += 1
        funde += pruefe_datei(datei, args.wurzel, regeln)
    for rel, nr, art, ausschnitt in funde:
        print(f"{rel}:{nr}: {art}: {ausschnitt}")
    liste = " mit Liste" if args.liste else ""
    print(f"{dateien} Dateien geprüft{liste}, {len(funde)} Funde.")
    return 1 if funde else 0


if __name__ == "__main__":
    sys.exit(main())
