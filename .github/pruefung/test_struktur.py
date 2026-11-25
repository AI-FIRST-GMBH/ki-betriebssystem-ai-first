"""Tor für den Aufbau des Repositorys (Entscheidung 24.11.2026).

Vier Regeln, damit die Ordnung nicht wieder zerfällt:
1. Jeder Baustein-Ordner (1- bis 6-) hat eine README.md mit denselben vier Abschnitten.
2. Jede andere Datei im Baustein beginnt mit vorlage-, prompt- oder skill-. Der Name sagt, was man mit ihr macht.
3. Jede Datei im Baustein ist in seiner README verlinkt. Nichts liegt unerklärt herum.
4. Ein Prompt, der eine Vorlage ausfüllt, enthält diese Vorlage wortgleich. So laufen die zwei Fassungen nie auseinander.
"""
import os
import re
import unittest

REPOSITORY = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ABSCHNITTE = ["## Das Prinzip", "## Die Vorlage", "## Auf deiner Plattform", "## Was du anders machen kannst"]
ROLLEN = ("vorlage-", "prompt-", "skill-")
# Prompt -> Vorlage, die er wortgleich enthalten muss.
PAARE = {
    "1-agent/prompt-anweisungen-ausfuellen.md": "1-agent/vorlage-anweisungen.md",
    "1-agent/prompt-profil-interview.md": "1-agent/vorlage-profil.md",
    "2-skills/prompt-skill-bauen.md": "2-skills/vorlage-skill.md",
    "4-governance/prompt-governance-ausfuellen.md": "4-governance/vorlage-governance-handbuch.md",
}
BLOCK = re.compile(r"```(?:txt)?\n(.*?)```", re.S)


def lies(wurzel, pfad):
    with open(os.path.join(wurzel, pfad), encoding="utf-8") as f:
        return f.read()


def plattform_seiten(wurzel):
    """Alle Seiten im Ordner plattformen außer der Übersicht. Kommt eine Plattform dazu, gelten die Tore auch für sie."""
    ordner = os.path.join(wurzel, "plattformen")
    return sorted("plattformen/" + d for d in os.listdir(ordner) if d.endswith(".md") and d != "README.md")


def bausteine(wurzel):
    return sorted(o for o in os.listdir(wurzel) if re.match(r"^[1-9]-", o) and os.path.isdir(os.path.join(wurzel, o)))


def befunde_aufbau(wurzel):
    funde = []
    for ordner in bausteine(wurzel):
        dateien = sorted(os.listdir(os.path.join(wurzel, ordner)))
        if "README.md" not in dateien:
            funde.append(f"{ordner}: README.md fehlt")
            continue
        readme = lies(wurzel, os.path.join(ordner, "README.md"))
        if not readme.startswith(f"# {ordner[0]} · "):
            funde.append(f"{ordner}/README.md: Titel beginnt nicht mit „# {ordner[0]} · “")
        ueberschriften = [z for z in readme.splitlines() if z.startswith("## ")]
        if ueberschriften != ABSCHNITTE:
            funde.append(f"{ordner}/README.md: Abschnitte sind {ueberschriften}, erwartet {ABSCHNITTE}")
        for datei in dateien:
            if datei == "README.md":
                continue
            if os.path.isdir(os.path.join(wurzel, ordner, datei)):
                funde.append(f"{ordner}/{datei}: Unterordner sind nicht vorgesehen")
            elif not datei.startswith(ROLLEN):
                funde.append(f"{ordner}/{datei}: Name beginnt nicht mit vorlage-, prompt- oder skill-")
            elif f"]({datei})" not in readme:
                funde.append(f"{ordner}/{datei}: in der README des Bausteins nicht verlinkt")
    return funde


def befunde_paare(wurzel, paare=PAARE):
    funde = []
    for prompt, vorlage in paare.items():
        prompt_text = lies(wurzel, prompt)
        for nummer, block in enumerate(BLOCK.findall(lies(wurzel, vorlage)), 1):
            if block.strip() not in prompt_text:
                funde.append(f"{prompt}: enthält Block {nummer} aus {vorlage} nicht wortgleich")
    return funde


class StrukturTest(unittest.TestCase):
    def test_bausteine_haben_denselben_aufbau(self):
        self.assertEqual(len(bausteine(REPOSITORY)), 6)
        self.assertEqual(befunde_aufbau(REPOSITORY), [])

    def test_prompts_enthalten_ihre_vorlage(self):
        self.assertEqual(befunde_paare(REPOSITORY), [])

    def test_keine_bilddateien(self):
        # Schaubilder stehen als Mermaid im Text. Folien-Screenshots veralten und tragen fremde Titel.
        bilder = []
        for ordner, unter, dateien in os.walk(REPOSITORY):
            unter[:] = [u for u in unter if u != ".git"]
            bilder += [os.path.join(ordner, d) for d in dateien if d.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))]
        self.assertEqual(bilder, [])


class EinstiegTest(unittest.TestCase):
    """Der Start steht an genau einer Stelle: 0-START-HIER.md. Alle anderen Seiten verweisen dorthin."""

    ANFANG = "Ich baue einen Agenten für meine Abteilung."

    def md_dateien(self):
        for ordner, unter, dateien in os.walk(REPOSITORY):
            unter[:] = [u for u in unter if u != ".git"]
            for datei in dateien:
                if datei.endswith(".md"):
                    yield os.path.relpath(os.path.join(ordner, datei), REPOSITORY)

    def test_start_prompt_steht_nur_in_schritt_0(self):
        fundorte = sorted(p for p in self.md_dateien() if self.ANFANG in lies(REPOSITORY, p))
        self.assertEqual(fundorte, ["0-START-HIER.md"])

    def test_schritt_0_nennt_die_zwei_dateien_die_es_gibt(self):
        text = lies(REPOSITORY, "0-START-HIER.md")
        for ziel in ("ablauf-fuer-die-ki.md", "plattformen/langdock.md", "VORGEHEN.md"):
            self.assertIn(f"]({ziel})", text)
            self.assertTrue(os.path.exists(os.path.join(REPOSITORY, ziel)), ziel)
        # Der Start-Prompt nennt den Ablauf beim Dateinamen; der muss zur Datei passen.
        self.assertIn("ablauf-fuer-die-ki.md ist der Ablauf", text)

    def test_readme_und_plattformen_verweisen_auf_schritt_0(self):
        self.assertIn("](0-START-HIER.md)", lies(REPOSITORY, "README.md"))
        for seite in plattform_seiten(REPOSITORY):
            self.assertIn("](../0-START-HIER.md)", lies(REPOSITORY, seite))


class LangdockTest(unittest.TestCase):
    """Befunde aus dem Testlauf in Langdock am 24.11.2026, damit sie nicht zurückkommen."""

    # Jede Stelle, die den Weg zum neuen Skill beschreibt, nennt denselben Weg.
    SKILL_WEG = re.compile(r"„Plugins“.{0,40}„Erstellen“.{0,10}„Skill“")
    SKILL_STELLEN = ("plattformen/langdock.md", "2-skills/README.md")
    # So stand es falsch im Repo: In der Seitenleiste gibt es keinen Punkt „Skills“.
    FALSCHER_WEG = re.compile(r"Seitenleiste Skills|„Skills“ in der Seitenleiste|Skills › „Add Skill“")

    def test_skill_weg_ist_ueberall_derselbe(self):
        for pfad in self.SKILL_STELLEN:
            text = lies(REPOSITORY, pfad)
            self.assertRegex(text, self.SKILL_WEG, pfad)
            self.assertNotRegex(text, self.FALSCHER_WEG, pfad)

    def test_modellwahl_steht_im_einstieg_und_auf_der_plattform_seite(self):
        self.assertIn("stärkste Modell", lies(REPOSITORY, "0-START-HIER.md"))
        self.assertIn("Knopf „Auto“", lies(REPOSITORY, "0-START-HIER.md"))
        self.assertIn("Knopf „Auto“", lies(REPOSITORY, "plattformen/langdock.md"))

    def test_kein_festes_datum_im_kopf_einer_vorlage(self):
        # „Stand“ im Kopf eines Skills trägt die Person ein, die ihn anlegt.
        funde = []
        for ordner in bausteine(REPOSITORY):
            for datei in sorted(os.listdir(os.path.join(REPOSITORY, ordner))):
                if datei.startswith(ROLLEN) and datei.endswith(".md"):
                    for nummer, zeile in enumerate(lies(REPOSITORY, os.path.join(ordner, datei)).splitlines(), 1):
                        if re.search(r"\*\*Stand:\*\* *\d", zeile):
                            funde.append(f"{ordner}/{datei}:{nummer}")
        self.assertEqual(funde, [])


class AblaufTest(unittest.TestCase):
    """Der Ablauf ist die Datei für die KI (Entscheidung 24.11.2026): Er spricht sie an, trägt ihre Regeln
    und nennt je Abschnitt, wo auf der Plattform-Seite der Klickweg steht."""

    ABLAUF = "ablauf-fuer-die-ki.md"
    SEITEN = property(lambda self: plattform_seiten(REPOSITORY))
    # Diese Abschnitte hat jede Plattform-Seite, in dieser Reihenfolge. Eigene dürfen dazwischen stehen.
    GEMEINSAM = ["Vorher klären (Admin)", "Agent", "Integrationen", "Governance", "Skills", "Wissensbasis", "Testen",
                 "Automatisierungen", "Was hier nicht geht und was du stattdessen tust", "Noch offen"]

    def abschnitte(self, pfad):
        return [z[3:] for z in lies(REPOSITORY, pfad).splitlines() if z.startswith("## ")]

    def test_ablauf_richtet_sich_an_die_ki(self):
        text = lies(REPOSITORY, self.ABLAUF)
        self.assertIn("an dich gerichtet, die KI", text)
        self.assertIn("## So führst du", text)
        # Der Start-Prompt wiederholt die Regeln nicht, er verweist auf sie.
        self.assertIn("„So führst du“", lies(REPOSITORY, "0-START-HIER.md"))

    def test_ablauf_nennt_keine_plattform(self):
        # Klickwege stehen auf den Plattform-Seiten. Der Ablauf gilt für jede Plattform.
        self.assertNotRegex(lies(REPOSITORY, self.ABLAUF), r"Langdock|Copilot")

    def test_plattform_seiten_haben_dieselben_abschnitte(self):
        for pfad in self.SEITEN:
            eigene = [a for a in self.abschnitte(pfad) if a in self.GEMEINSAM]
            self.assertEqual(eigene, self.GEMEINSAM, pfad)

    def test_ablauf_verweist_nur_auf_abschnitte_die_es_gibt(self):
        text = " ".join(lies(REPOSITORY, self.ABLAUF).split())
        genannt = set()
        for stelle in re.findall(r"\*\*Plattform-Seite:\*\* ((?:„[^“]+“(?: und )?)+)", text):
            genannt.update(re.findall(r"„([^“]+)“", stelle))
        self.assertGreaterEqual(len(genannt), 6, genannt)
        for pfad in self.SEITEN:
            fehlt = sorted(genannt - set(self.abschnitte(pfad)))
            self.assertEqual(fehlt, [], pfad)


class WiderspruchTest(unittest.TestCase):
    """Widersprüche aus der Prüfung vom 24.11.2026 (vier unabhängige Prüfer). Jeder Eintrag stand so im Repository
    und widersprach einer anderen Stelle. Die Liste ist der benannte Bestand: Neue Funde kommen hier dazu."""

    # Datei, Wortlaut, der nicht zurückkommen darf, und warum.
    BEHOBEN = [
        ("3-wissensbasis/prompt-index-einrichten.md", "Der Index ist noch leer",
         "Tab Orte und Tab Aufgaben sind laut Ablauf schon gefüllt, wenn der Prompt läuft"),
        ("ablauf-fuer-die-ki.md", "Erst danach bekommen",
         "Ein Skill wird nach drei Testfragen aktiv, nicht erst nach dem Navigations-Test"),
        ("ablauf-fuer-die-ki.md", "Jeder Abschnitt nennt eine Prüfung", "1.5 hat keine Prüfung"),
        ("ablauf-fuer-die-ki.md", "Drei Dinge bleiben immer", "Das Kürzel im Skill-Namen muss auch bleiben"),
        ("README.md", "drei Werte eintragen", "Die Skills haben vier Stellen, das Datum zählt mit"),
        ("README.md", "einmal in einen normalen Chat kopieren", "Der Index-Prompt läuft im Agenten"),
        ("1-agent/README.md", "8.001", "Die Vorlage hat leer 8.000 Zeichen"),
    ]

    def test_behobene_widersprueche_kommen_nicht_zurueck(self):
        funde = [f"{pfad}: „{wortlaut}“ ({warum})" for pfad, wortlaut, warum in self.BEHOBEN
                 if wortlaut in lies(REPOSITORY, pfad)]
        self.assertEqual(funde, [])

    def test_skill_einleitung_nennt_das_datum(self):
        # Jeder Skill mit der Stelle [✏️ Datum] zählt sie in seiner ersten Zeile mit.
        funde = []
        for ordner in bausteine(REPOSITORY):
            for datei in sorted(os.listdir(os.path.join(REPOSITORY, ordner))):
                if not datei.startswith("skill-"):
                    continue
                text = lies(REPOSITORY, os.path.join(ordner, datei))
                einleitung = next((z for z in text.splitlines() if "Werte trägst du ein" in z), "")
                if "[✏️ Datum]" in text and "Datum" not in einleitung:
                    funde.append(f"{ordner}/{datei}")
        self.assertEqual(funde, [])

    def test_copilot_seite_ist_herausgenommen(self):
        # Entscheidung 25.11.2026: lieber weniger und sauber. Die Copilot-Seite war nie durchgespielt und hatte
        # bekannte Lücken. Sie kommt später als eigene, geprüfte Seite zurück; dann entfällt dieser Test.
        # Der letzte Stand liegt in der git-Historie: git show c019d70:plattformen/copilot.md
        self.assertFalse(os.path.exists(os.path.join(REPOSITORY, "plattformen", "copilot.md")))
        funde = []
        for ordner, unter, dateien in os.walk(REPOSITORY):
            unter[:] = [u for u in unter if u not in (".git", ".github")]
            for datei in dateien:
                if datei.endswith(".md") and "copilot.md" in lies(ordner, datei):
                    funde.append(os.path.relpath(os.path.join(ordner, datei), REPOSITORY))
        self.assertEqual(funde, [])


class VersprechenTest(unittest.TestCase):
    """Entscheidung 25.11.2026: Fest ist das Konzept. Die Plattform-Seiten sind eine Hilfe mit Datum, keine Garantie.
    Funde zu Klickwegen sind deshalb Verschleiß, kein Mangel am Repository. Das steht überall, wo jemand es lesen muss."""

    def test_plattform_seiten_sind_als_hilfe_gekennzeichnet(self):
        for pfad in plattform_seiten(REPOSITORY):
            kopf = "\n".join(lies(REPOSITORY, pfad).splitlines()[:8])
            self.assertIn("**Hilfe mit Datum:**", kopf, pfad)
            self.assertIn("gilt die Plattform", kopf, pfad)

    def test_ablauf_nennt_dasselbe_feste_wie_die_baustein_seiten(self):
        # „Was fest ist“ stand an drei Stellen verschieden. Jetzt gilt: Jede Baustein-Seite sagt es unter „Bleiben muss“,
        # und der Ablauf trägt dieselben Sätze wortgleich. Sätze mit Link (reine Verweise) zählen nicht mit.
        ablauf = " ".join(lies(REPOSITORY, "ablauf-fuer-die-ki.md").split())
        self.assertIn("## Was immer bleibt", lies(REPOSITORY, "ablauf-fuer-die-ki.md"))
        funde = []
        for ordner in bausteine(REPOSITORY):
            readme = lies(REPOSITORY, os.path.join(ordner, "README.md"))
            treffer = re.search(r"- \*\*Bleiben muss:\*\* (.*?)(?:\n\n|\n- |\Z)", readme, re.S)
            if not treffer:
                funde.append(f"{ordner}: kein „Bleiben muss“")
                continue
            saetze = re.split(r"(?<=[.!?])\s+", " ".join(treffer.group(1).split()))
            kern = " ".join(s for s in saetze if "](" not in s)
            if kern not in ablauf:
                funde.append(f"{ordner}: „{kern}“ steht nicht wortgleich im Ablauf")
        self.assertEqual(funde, [])

    def test_readme_und_ablauf_sagen_was_fest_ist(self):
        for pfad in ("README.md", "plattformen/README.md", "ablauf-fuer-die-ki.md"):
            text = " ".join(lies(REPOSITORY, pfad).split())
            self.assertIn("Hilfe mit Datum", text, pfad)
            self.assertIn("gilt die Plattform", text.replace("gilt, was die Plattform zeigt", "gilt die Plattform"), pfad)


class SchnittTest(unittest.TestCase):
    """Nach dem Audit vom 24.11.2026: Was Nutzer lesen, trägt keine Arbeitsspuren, und jede Zählung gibt es einmal."""

    SPUR = re.compile(r"geprüft am \d|\(geprüft|In unserem Test|git-Historie|Commit [0-9a-f]{7}")
    PLATTFORM_SEITEN = property(lambda self: plattform_seiten(REPOSITORY))

    def nutzer_dateien(self):
        for ordner, unter, dateien in os.walk(REPOSITORY):
            unter[:] = [u for u in unter if u not in (".git", ".github")]
            for datei in dateien:
                if datei.endswith(".md"):
                    yield os.path.relpath(os.path.join(ordner, datei), REPOSITORY)

    def test_keine_arbeitsspuren_im_nutzertext(self):
        # Wann und wie wir etwas geprüft haben, steht im Changelog unter .github, nicht im Text für Nutzer.
        funde = []
        for pfad in self.nutzer_dateien():
            for nummer, zeile in enumerate(lies(REPOSITORY, pfad).splitlines(), 1):
                if self.SPUR.search(zeile):
                    funde.append(f"{pfad}:{nummer}")
        self.assertEqual(funde, [])

    def test_nur_der_ablauf_zaehlt_schritte(self):
        # „Schritt 4“ hieß in vier Dateien etwas anderes. Nummerierte Schritte hat nur noch der Ablauf.
        funde = []
        for pfad in self.nutzer_dateien():
            if pfad == "ablauf-fuer-die-ki.md":
                continue
            for nummer, zeile in enumerate(lies(REPOSITORY, pfad).splitlines(), 1):
                if re.match(r"#+ Schritt [1-9]", zeile):
                    funde.append(f"{pfad}:{nummer}")
        self.assertEqual(funde, [])

    def test_plattform_seiten_sammeln_offenes_am_ende(self):
        # Offene Punkte stehen einmal, im letzten Abschnitt, nicht als Marke mitten im Text.
        for pfad in self.PLATTFORM_SEITEN:
            text = lies(REPOSITORY, pfad)
            self.assertNotIn("[OFFEN", text, pfad)
            abschnitte = [z for z in text.splitlines() if z.startswith("## ")]
            self.assertEqual(abschnitte[-1], "## Noch offen", pfad)
            self.assertEqual(len(abschnitte), len(set(abschnitte)), pfad)


class DownloadTest(unittest.TestCase):
    """Im ZIP-Download liegt nur, was jemand zum Einrichten braucht: kein Prüfprogramm, keine Git-Dateien."""

    def test_download_enthaelt_keine_pflege_dateien(self):
        import io
        import subprocess
        import zipfile

        # Der Stand im Index, nicht HEAD: So prüft der Test auch, was gerade zum Commit vorgemerkt ist.
        baum = subprocess.run(["git", "write-tree"], cwd=REPOSITORY, capture_output=True, check=True, text=True).stdout.strip()
        daten = subprocess.run(
            ["git", "archive", "--format=zip", "--worktree-attributes", baum],
            cwd=REPOSITORY, capture_output=True, check=True,
        ).stdout
        namen = zipfile.ZipFile(io.BytesIO(daten)).namelist()
        self.assertIn("0-START-HIER.md", namen)
        self.assertEqual([n for n in namen if n.startswith(".git")], [])
        # Das Changelog ist Pflege-Doku und liegt deshalb in .github.
        self.assertEqual([n for n in namen if "CHANGELOG" in n.upper()], [])


if __name__ == "__main__":
    unittest.main()
