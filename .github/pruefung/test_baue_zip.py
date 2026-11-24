import os
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import baue_zip  # noqa: E402

REPOSITORY = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def schreibe(pfad, text):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(text)


class BaueZipTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        w = self.w = self.tmp.name
        schreibe(os.path.join(w, "3-skills", "betriebssystem-einrichten", "SKILL.md"), "skill")
        schreibe(os.path.join(w, "3-skills", "_pruef-faelle", "fall.md"), "geheim")
        schreibe(os.path.join(w, "3-skills", "skill-bauen", "SKILL.md"), "anderer skill")
        schreibe(os.path.join(w, "2-werkzeuge", "langdock.md"), "langdock")
        schreibe(os.path.join(w, "2-werkzeuge", "claude.md"), "claude")
        schreibe(os.path.join(w, "1-konzept", "README.md"), "konzept")
        schreibe(os.path.join(w, "4-vorlagen", "AGENTS.md"), "kern")
        self.ziel = os.path.join(w, baue_zip.ZIEL)

    def tearDown(self):
        self.tmp.cleanup()

    def namen(self):
        with zipfile.ZipFile(self.ziel) as z:
            return z.namelist()

    def test_ein_skill_ordner_obenauf_ohne_doppel_und_pruef_faelle(self):
        baue_zip.bauen(self.w, self.ziel)
        n = self.namen()
        self.assertEqual(n[0], "betriebssystem-einrichten/SKILL.md")
        self.assertEqual({x.split("/")[0] for x in n}, {"betriebssystem-einrichten"})
        self.assertNotIn("SKILL.md", n)
        self.assertNotIn("betriebssystem-einrichten/3-skills/betriebssystem-einrichten/SKILL.md", n)
        self.assertIn("betriebssystem-einrichten/3-skills/skill-bauen/SKILL.md", n)
        self.assertIn("betriebssystem-einrichten/2-werkzeuge/langdock.md", n)
        self.assertNotIn("betriebssystem-einrichten/2-werkzeuge/claude.md", n)
        self.assertFalse(any("_pruef-faelle" in x for x in n))

    def test_gleicher_inhalt_gleiche_bytes(self):
        baue_zip.bauen(self.w, self.ziel)
        with open(self.ziel, "rb") as f:
            erst = f.read()
        baue_zip.bauen(self.w, self.ziel)
        with open(self.ziel, "rb") as f:
            self.assertEqual(erst, f.read())

    def test_zip_im_repository_wird_gefunden(self):
        schreibe(os.path.join(self.w, "0-start-hier", "alt.zip"), "x")
        schreibe(os.path.join(self.w, "dist", "neu.zip"), "x")
        self.assertEqual(baue_zip.zips_im_repository(self.w), [os.path.join("0-start-hier", "alt.zip")])

    def test_echter_bau_passt_zu_langdock(self):
        # Grenzen laut 2-werkzeuge/langdock.md (Langdock-Doku „ZIP bundle“): 200 Dateien, ZIP 25 MB, entpackt 20 MB, je Datei 5 MB.
        baue_zip.bauen(REPOSITORY, self.ziel)
        with zipfile.ZipFile(self.ziel) as z:
            infos = z.infolist()
        namen = [i.filename for i in infos]
        self.assertEqual(namen[0], "betriebssystem-einrichten/SKILL.md")
        self.assertEqual({x.split("/")[0] for x in namen}, {"betriebssystem-einrichten"})
        self.assertLessEqual(len(infos), 200)
        self.assertLessEqual(os.path.getsize(self.ziel), 25 * 1024 * 1024)
        self.assertLessEqual(sum(i.file_size for i in infos), 20 * 1024 * 1024)
        self.assertLessEqual(max(i.file_size for i in infos), 5 * 1024 * 1024)

    def test_keine_zip_im_echten_repository(self):
        # Gebaute Dateien gehören in den Release, nicht ins Repository (Entscheidung 24.11.2026).
        self.assertEqual(baue_zip.zips_im_repository(REPOSITORY), [])


if __name__ == "__main__":
    unittest.main()
