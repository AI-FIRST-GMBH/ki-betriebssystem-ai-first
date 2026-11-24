import os
import re
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import baue_zip  # noqa: E402

REPOSITORY = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
# Der Link, auf den Einsteiger klicken. Er zeigt auf die ZIP im Repository, nicht auf einen Release: Einen Release muss
# jemand von Hand veröffentlichen, und ohne ihn lief der Link am 24.11.2026 ins Leere (404).
DOWNLOAD = "https://github.com/AI-FIRST-GMBH/ki-betriebssystem-ai-first/raw/main/" + baue_zip.ZIEL.replace(os.sep, "/")
LINK = re.compile(r"\]\(([^)\s]*einrichtung-langdock\.zip)\)")


def schreibe(pfad, text):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(text)


def zip_links(wurzel):
    """Alle Markdown-Links auf die ZIP als (Datei, Ziel)."""
    funde = []
    for verzeichnis, unter, dateien in os.walk(wurzel):
        unter[:] = [u for u in unter if u != ".git"]
        for datei in dateien:
            if not datei.endswith(".md"):
                continue
            pfad = os.path.join(verzeichnis, datei)
            with open(pfad, encoding="utf-8") as f:
                for ziel in LINK.findall(f.read()):
                    funde.append((os.path.relpath(pfad, wurzel), ziel))
    return funde


def falsche_zip_links(wurzel):
    """Links auf die ZIP, die nicht auf die Datei im Repository zeigen (absolut über DOWNLOAD oder relativ)."""
    falsch = []
    for datei, ziel in zip_links(wurzel):
        if ziel == DOWNLOAD:
            continue
        if not ziel.startswith("http"):
            relativ = os.path.normpath(os.path.join(os.path.dirname(datei), ziel))
            if relativ == os.path.normpath(baue_zip.ZIEL):
                continue
        falsch.append(f"{datei}: {ziel}")
    return falsch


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
        self.assertEqual(baue_zip.unterschiede(self.w, self.ziel), ["veraltet in der ZIP: betriebssystem-einrichten/4-vorlagen/AGENTS.md"])

    def test_neue_und_geloeschte_datei_werden_rot(self):
        baue_zip.bauen(self.w, self.ziel)
        schreibe(os.path.join(self.w, "1-konzept", "neu.md"), "neu")
        os.remove(os.path.join(self.w, "4-vorlagen", "AGENTS.md"))
        funde = baue_zip.unterschiede(self.w, self.ziel)
        self.assertIn("fehlt in der ZIP: betriebssystem-einrichten/1-konzept/neu.md", funde)
        self.assertIn("in der ZIP, aber nicht mehr im Repository: betriebssystem-einrichten/4-vorlagen/AGENTS.md", funde)

    def test_fehlende_zip_wird_rot(self):
        self.assertEqual(len(baue_zip.unterschiede(self.w, self.ziel)), 1)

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


class DownloadLinkTest(unittest.TestCase):
    """Der Link in der Anleitung muss auf eine Datei zeigen, die im Repository liegt und zum Stand passt."""

    def test_zip_liegt_im_repository_und_passt_zum_stand(self):
        self.assertEqual(baue_zip.unterschiede(REPOSITORY, os.path.join(REPOSITORY, baue_zip.ZIEL)), [])

    def test_anleitung_verlinkt_die_zip(self):
        ziele = [ziel for datei, ziel in zip_links(REPOSITORY) if datei == os.path.join("0-start-hier", "langdock.md")]
        self.assertIn(DOWNLOAD, ziele)

    def test_jeder_zip_link_zeigt_auf_die_datei_im_repository(self):
        self.assertEqual(falsche_zip_links(REPOSITORY), [])

    def test_falscher_link_wird_rot(self):
        with tempfile.TemporaryDirectory() as w:
            schreibe(os.path.join(w, "0-start-hier", "langdock.md"),
                     "[a](https://github.com/x/y/releases/latest/download/einrichtung-langdock.zip) [b](" + DOWNLOAD + ")")
            self.assertEqual(falsche_zip_links(w),
                             [os.path.join("0-start-hier", "langdock.md") + ": https://github.com/x/y/releases/latest/download/einrichtung-langdock.zip"])


if __name__ == "__main__":
    unittest.main()
