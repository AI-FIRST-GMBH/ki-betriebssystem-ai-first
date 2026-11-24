import os
import re
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import pruefe_download  # noqa: E402

REPOSITORY = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
# Der Link, auf den Einsteiger mit Zugang zu GitHub klicken: die ZIP, die GitHub selbst aus dem Hauptzweig baut. Eine eigens
# gebaute Datei (früher 0-start-hier/einrichtung-langdock.zip, davor ein Release) gibt es nicht mehr; am 24.11.2026 lief
# der Link auf einen Release, den es nie gab, ins Leere.
DOWNLOAD = "https://github.com/AI-FIRST-GMBH/ki-betriebssystem-ai-first/archive/refs/heads/main.zip"
SKILL = '---\nname: betriebssystem-einrichten\ndescription: "Richtet ein."\n---\n# Skill\n'


def baue_zip(pfad, dateien):
    with zipfile.ZipFile(pfad, "w") as z:
        for name, inhalt in dateien.items():
            z.writestr(name, inhalt)


class BefundeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.zip = os.path.join(self.tmp.name, "x.zip")
        self.gut = {
            "repo-main/SKILL.md": SKILL,
            "repo-main/README.md": "x",
            "repo-main/4-vorlagen/AGENTS.md": "x",
        }

    def tearDown(self):
        self.tmp.cleanup()

    def funde(self, dateien):
        baue_zip(self.zip, dateien)
        return pruefe_download.befunde(self.zip)

    def test_gute_zip_hat_keine_befunde(self):
        self.assertEqual(self.funde(self.gut), [])

    def test_datei_ohne_endung_wird_rot(self):
        self.assertEqual(self.funde({**self.gut, "repo-main/LICENSE": "x"}), ["Dateityp nicht erlaubt: repo-main/LICENSE"])

    def test_pruef_faelle_werden_rot(self):
        funde = self.funde({**self.gut, "repo-main/3-skills/_pruef-faelle/a.md": "x"})
        self.assertEqual(funde, ["gehört nicht in den Download: repo-main/3-skills/_pruef-faelle/a.md"])

    def test_fehlende_skill_md_wird_rot(self):
        dateien = dict(self.gut)
        del dateien["repo-main/SKILL.md"]
        self.assertEqual(self.funde(dateien), ["SKILL.md fehlt im Ordner obenauf"])

    def test_zwei_ordner_obenauf_werden_rot(self):
        self.assertTrue(any("nicht genau ein Ordner" in f for f in self.funde({**self.gut, "anders/a.md": "x"})))

    def test_zu_lange_beschreibung_wird_rot(self):
        lang = '---\nname: a\ndescription: "' + "x" * 1025 + '"\n---\n'
        self.assertEqual(self.funde({**self.gut, "repo-main/SKILL.md": lang}),
                         ["SKILL.md: description hat 1025 Zeichen, erlaubt 1024"])

    def test_zu_viele_dateien_werden_rot(self):
        viele = {f"repo-main/d{n}.md": "x" for n in range(201)}
        self.assertIn("202 Dateien, erlaubt 200", self.funde({**viele, "repo-main/SKILL.md": SKILL}))


class EchterDownloadTest(unittest.TestCase):
    """Die ZIP, die GitHub aus diesem Stand baut, muss Langdock als Skill annehmen."""

    def test_echte_download_zip_passt(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = os.path.join(tmp, "download.zip")
            pruefe_download.archiv_bauen(REPOSITORY, ziel)
            self.assertEqual(pruefe_download.befunde(ziel), [])

    def test_anleitung_verlinkt_den_github_download(self):
        with open(os.path.join(REPOSITORY, "0-start-hier", "langdock.md"), encoding="utf-8") as f:
            self.assertIn("](" + DOWNLOAD + ")", f.read())

    def test_kein_link_auf_eine_eigens_gebaute_zip(self):
        alt = re.compile(r"einrichtung-langdock\.zip|releases/latest")
        funde = []
        for ordner, unter, dateien in os.walk(REPOSITORY):
            unter[:] = [u for u in unter if u != ".git"]
            for datei in dateien:
                if datei.endswith(".md"):
                    pfad = os.path.join(ordner, datei)
                    with open(pfad, encoding="utf-8") as f:
                        if alt.search(f.read()):
                            funde.append(os.path.relpath(pfad, REPOSITORY))
        self.assertEqual(funde, [])


if __name__ == "__main__":
    unittest.main()
