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
        for ziel in ("ablauf-fuer-die-ki.md", "plattformen/langdock.md", "plattformen/copilot.md", "VORGEHEN.md"):
            self.assertIn(f"]({ziel})", text)
            self.assertTrue(os.path.exists(os.path.join(REPOSITORY, ziel)), ziel)
        # Der Start-Prompt nennt den Ablauf beim Dateinamen; der muss zur Datei passen.
        self.assertIn("ablauf-fuer-die-ki.md ist der Ablauf", text)

    def test_readme_und_plattformen_verweisen_auf_schritt_0(self):
        self.assertIn("](0-START-HIER.md)", lies(REPOSITORY, "README.md"))
        for seite in ("plattformen/langdock.md", "plattformen/copilot.md"):
            self.assertIn("](../0-START-HIER.md)", lies(REPOSITORY, seite))


class LangdockTest(unittest.TestCase):
    """Befunde aus dem Testlauf in Langdock am 24.11.2026, damit sie nicht zurückkommen."""

    # Jede Stelle, die den Weg zum neuen Skill beschreibt, nennt denselben Weg.
    SKILL_WEG = re.compile(r"„Plugins“.{0,40}„Erstellen“.{0,10}„Skill“")
    SKILL_STELLEN = ("ablauf-fuer-die-ki.md", "plattformen/langdock.md", "2-skills/README.md")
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


class DownloadTest(unittest.TestCase):
    """Im ZIP-Download liegt nur, was jemand zum Einrichten braucht: kein Prüfprogramm, keine Git-Dateien."""

    def test_download_enthaelt_keine_pflege_dateien(self):
        import io
        import subprocess
        import zipfile

        daten = subprocess.run(
            ["git", "archive", "--format=zip", "--worktree-attributes", "HEAD"],
            cwd=REPOSITORY, capture_output=True, check=True,
        ).stdout
        namen = zipfile.ZipFile(io.BytesIO(daten)).namelist()
        self.assertIn("0-START-HIER.md", namen)
        self.assertEqual([n for n in namen if n.startswith(".git")], [])


if __name__ == "__main__":
    unittest.main()
