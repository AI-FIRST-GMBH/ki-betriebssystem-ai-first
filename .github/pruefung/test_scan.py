"""Tests für .github/pruefung/scan.py. Aufruf: python3 -m unittest discover -s .github/pruefung

Alle Testdaten sind erfunden und werden zur Laufzeit zusammengesetzt, damit diese Datei selbst keinen Treffer erzeugt.
"""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan  # noqa: E402

HEX32 = "ab" * 16
UUID = "12345678-" + "abcd-" * 3 + "1234567890ab"
MAIL_ECHT = "anna" + "@" + "firma.de"
MAIL_BEISPIEL = "anna" + "@" + "musterwerk.example"


class ScanTest(unittest.TestCase):
    def lauf(self, dateien, liste=None):
        with tempfile.TemporaryDirectory() as ordner:
            for name, inhalt in dateien.items():
                pfad = os.path.join(ordner, name)
                os.makedirs(os.path.dirname(pfad), exist_ok=True)
                with open(pfad, "w", encoding="utf-8") as f:
                    f.write(inhalt)
            argv = ["--wurzel", ordner]
            if liste is not None:
                listenpfad = os.path.join(ordner, "..", os.path.basename(ordner) + "-liste.json")
                with open(listenpfad, "w", encoding="utf-8") as f:
                    json.dump(liste, f)
                argv += ["--liste", listenpfad]
            puffer = io.StringIO()
            with redirect_stdout(puffer):
                code = scan.main(argv)
            if liste is not None:
                os.remove(listenpfad)
            return code, puffer.getvalue()

    def test_sauber(self):
        code, ausgabe = self.lauf({"a.md": "Ein harmloser Text.\n"})
        self.assertEqual(code, 0, ausgabe)

    def test_muster_treffer(self):
        faelle = {
            "Notion-ID": "Seite " + HEX32,
            "UUID": "ID " + UUID,
            "Notion-Datenquelle": "collection" + "://abc",
            "Notion-Adresse": "https://app." + "notion.com/p/x",
            "Slack-Webhook": "https://hooks." + "slack.com/services/x",
            "Routine-ID": "trig" + "_ABCDEFGHIJKL",
            "Geldbetrag": "kostet 1.200 " + "€",
            "IBAN": " ".join(["DE89", "3704", "0044", "0532", "0130", "00"]),
            "Telefonnummer": "Ruf an: 040 " + "1234567",
            "Mailadresse": "schreib an " + MAIL_ECHT,
        }
        for art, zeile in faelle.items():
            with self.subTest(art=art):
                code, ausgabe = self.lauf({"a.md": zeile + "\n"})
                self.assertEqual(code, 1, ausgabe)
                self.assertIn(art, ausgabe)

    def test_beispiel_mail_erlaubt(self):
        code, ausgabe = self.lauf({"a.md": "Mail an " + MAIL_BEISPIEL + "\n"})
        self.assertEqual(code, 0, ausgabe)

    def test_datum_ist_keine_telefonnummer(self):
        code, ausgabe = self.lauf({"a.md": "Stand 03.11.2026, geprueft 2026-11-03\n"})
        self.assertEqual(code, 0, ausgabe)

    def test_links(self):
        code, ausgabe = self.lauf({"a.md": "[gut](b.md) [extern](https://example.com)\n", "b.md": "x\n"})
        self.assertEqual(code, 0, ausgabe)
        code, ausgabe = self.lauf({"a.md": "[kaputt](fehlt.md)\n"})
        self.assertEqual(code, 1, ausgabe)
        self.assertIn("Link ohne Ziel", ausgabe)

    def test_link_im_codeblock_nicht_geprueft(self):
        code, ausgabe = self.lauf({"a.md": "```text\n[Firma](firma/index.md)\n```\n"})
        self.assertEqual(code, 0, ausgabe)
        code, ausgabe = self.lauf({"a.md": "```text\nBeispiel\n```\n[kaputt](fehlt.md)\n"})
        self.assertEqual(code, 1, ausgabe)

    def test_muster_im_codeblock_weiter_geprueft(self):
        code, ausgabe = self.lauf({"a.md": "```text\nSeite " + HEX32 + "\n```\n"})
        self.assertEqual(code, 1, ausgabe)

    def test_platzhalter_link_erlaubt(self):
        code, ausgabe = self.lauf({"a.md": "[THEMA](../BEREICH/DATEI.md) [Ort](LINK)\n"})
        self.assertEqual(code, 0, ausgabe)

    def test_echte_dateinamen_in_grossbuchstaben_werden_geprueft(self):
        # README.md, SKILL.md, AGENTS.md sind echte Dateien, keine Platzhalter (Befund Prüfer, 23.11.2026)
        for ziel in ("../fehlt/README.md", "fehlt/SKILL.md", "AGENTS.md", "CHANGELOG.md"):
            with self.subTest(ziel=ziel):
                code, ausgabe = self.lauf({"a/b.md": "[x](" + ziel + ")\n"})
                self.assertEqual(code, 1, ausgabe)
                self.assertIn("Link ohne Ziel", ausgabe)
        code, ausgabe = self.lauf({"a.md": "[x](skills/README.md)\n", "skills/README.md": "x\n"})
        self.assertEqual(code, 0, ausgabe)

    def test_standard_wurzel_ist_das_ganze_repository(self):
        # Liegt scan.py in .github/pruefung/, muss ohne --wurzel der Hauptordner geprüft werden, nicht .github/.
        puffer = io.StringIO()
        with redirect_stdout(puffer):
            scan.main([])
        hier = os.path.dirname(os.path.abspath(__file__))
        dateien_gesamt = sum(
            1 for d in scan.textdateien(os.path.dirname(os.path.dirname(hier))))
        self.assertIn(f"{dateien_gesamt} Dateien geprüft", puffer.getvalue())
        self.assertTrue(os.path.exists(os.path.join(os.path.dirname(os.path.dirname(hier)), "README.md")))

    def test_id_in_oeffentlicher_adresse_erlaubt(self):
        code, ausgabe = self.lauf({"a.md": "[Hilfe](https://hilfe.example/artikel-" + UUID + ")\n"})
        self.assertEqual(code, 0, ausgabe)

    def test_id_in_notion_adresse_bleibt_rot(self):
        code, ausgabe = self.lauf({"a.md": "https://app." + "notion.com/p/" + HEX32 + "\n"})
        self.assertEqual(code, 1, ausgabe)
        self.assertIn("Notion-Adresse", ausgabe)

    def test_yaml_kopf_mit_doppelpunkt_rot(self):
        kopf = "---\nname: test\ndescription: Macht etwas. Nachbar: anderer-skill\n---\n# Titel\n"
        code, ausgabe = self.lauf({"SKILL.md": kopf})
        self.assertEqual(code, 1, ausgabe)
        self.assertIn("YAML-Kopf", ausgabe)

    def test_yaml_kopf_in_anfuehrungszeichen_gruen(self):
        kopf = '---\nname: test\ndescription: "Macht etwas. Nachbar: anderer-skill"\nmetadata:\n  besitzer: "Rolle"\n---\n'
        code, ausgabe = self.lauf({"SKILL.md": kopf})
        self.assertEqual(code, 0, ausgabe)

    def test_erlaubt_kommentar(self):
        code, ausgabe = self.lauf({"a.md": "Seite " + HEX32 + " <!-- scan: erlaubt -->\n"})
        self.assertEqual(code, 0, ausgabe)

    def test_liste(self):
        liste = {"begriffe": ["Beispielfirma Nord"], "muster": [r"#intern-\w+"]}
        code, ausgabe = self.lauf({"a.md": "Wir sind die beispielfirma nord.\n"}, liste)
        self.assertEqual(code, 1, ausgabe)
        self.assertIn("Begriff aus Liste", ausgabe)
        code, ausgabe = self.lauf({"a.md": "Kanal #intern-test\n"}, liste)
        self.assertEqual(code, 1, ausgabe)
        code, ausgabe = self.lauf({"a.md": "Beispielfirmanordost ist ein anderes Wort.\n"}, liste)
        self.assertEqual(code, 0, ausgabe)

    def test_liste_unlesbar(self):
        puffer = io.StringIO()
        with redirect_stdout(puffer):
            code = scan.main(["--wurzel", tempfile.gettempdir(), "--liste", "/gibt/es/nicht.json"])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
