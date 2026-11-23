import os
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import baue_zip  # noqa: E402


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

    def test_skill_oben_und_ohne_pruef_faelle(self):
        baue_zip.bauen(self.w, self.ziel)
        n = self.namen()
        self.assertEqual(n[0], "SKILL.md")
        self.assertIn("2-werkzeuge/langdock.md", n)
        self.assertNotIn("2-werkzeuge/claude.md", n)
        self.assertFalse(any("_pruef-faelle" in x for x in n))
        self.assertEqual(baue_zip.unterschiede(self.w, self.ziel), [])

    def test_gleicher_inhalt_gleiche_bytes(self):
        baue_zip.bauen(self.w, self.ziel)
        with open(self.ziel, "rb") as f:
            erst = f.read()
        baue_zip.bauen(self.w, self.ziel)
        with open(self.ziel, "rb") as f:
            self.assertEqual(erst, f.read())

    def test_geaenderte_datei_wird_rot(self):
        baue_zip.bauen(self.w, self.ziel)
        schreibe(os.path.join(self.w, "4-vorlagen", "AGENTS.md"), "kern neu")
        self.assertEqual(baue_zip.unterschiede(self.w, self.ziel), ["veraltet in der ZIP: 4-vorlagen/AGENTS.md"])

    def test_neue_und_geloeschte_datei_werden_rot(self):
        baue_zip.bauen(self.w, self.ziel)
        schreibe(os.path.join(self.w, "1-konzept", "neu.md"), "neu")
        os.remove(os.path.join(self.w, "4-vorlagen", "AGENTS.md"))
        funde = baue_zip.unterschiede(self.w, self.ziel)
        self.assertIn("fehlt in der ZIP: 1-konzept/neu.md", funde)
        self.assertIn("in der ZIP, aber nicht mehr im Repository: 4-vorlagen/AGENTS.md", funde)

    def test_fehlende_zip_wird_rot(self):
        self.assertEqual(len(baue_zip.unterschiede(self.w, self.ziel)), 1)


if __name__ == "__main__":
    unittest.main()
