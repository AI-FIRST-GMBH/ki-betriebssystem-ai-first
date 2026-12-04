"""Tor für den Aufbau des Repositorys (Entscheidung 24.11.2026).

Vier Regeln, damit die Ordnung nicht wieder zerfällt:
1. Jeder Baustein-Ordner (1- bis 7-) hat eine README.md mit denselben vier Abschnitten.
2. Jede andere Datei im Baustein beginnt mit vorlage-, prompt- oder skill-. Der Name sagt, was man mit ihr macht.
3. Jede Datei im Baustein ist in seiner README verlinkt. Nichts liegt unerklärt herum.
4. Ein Prompt, der eine Vorlage ausfüllt, enthält diese Vorlage wortgleich. So laufen die zwei Fassungen nie auseinander.
"""
import os
import re
import unittest
import zipfile

REPOSITORY = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ABSCHNITTE = ["## Das Prinzip", "## Die Vorlage", "## Auf deiner Plattform", "## Was du anders machen kannst"]
ROLLEN = ("vorlage-", "prompt-", "skill-")
# Prompt -> Vorlage, die er wortgleich enthalten muss.
PAARE = {
    "1-agent/prompt-anweisungen-ausfuellen.md": "1-agent/vorlage-anweisungen.md",
    "1-agent/prompt-profil-interview.md": "1-agent/vorlage-profil.md",
    "2-skills/prompt-skill-bauen.md": "2-skills/vorlage-skill.md",
    "4-konnektoren/prompt-konnektoren-planen.md": "4-konnektoren/vorlage-konnektoren.md",
    "5-governance/prompt-governance-ausfuellen.md": "5-governance/vorlage-governance-handbuch.md",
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
        self.assertEqual(befunde_aufbau(REPOSITORY), [])

    def test_sieben_bausteine_wie_in_der_akademie(self):
        # Entscheidung 02.12.2026: Akademie und Repository haben dieselben sieben Bausteine in derselben
        # Reihenfolge. Der Prüfer gehört zu den Skills, das Logbuch zur Governance, Konnektoren sind ein Baustein.
        self.assertEqual(bausteine(REPOSITORY), ["1-agent", "2-skills", "3-wissensbasis", "4-konnektoren",
                                                 "5-governance", "6-lernschleife", "7-automatisierungen"])
        skills = lies(REPOSITORY, "2-skills/README.md")
        governance = lies(REPOSITORY, "5-governance/README.md")
        self.assertIn("### Der Prüfer: Stimmt das Ergebnis?", skills)
        self.assertIn("### Das Logbuch: Was hat er getan?", governance)
        self.assertTrue(lies(REPOSITORY, "4-konnektoren/README.md").startswith("# 4 · Konnektoren: Wo arbeitet er?"))

    def test_readme_nennt_jeden_baustein(self):
        # Kommt ein Baustein dazu, steht er auch in der Übersicht der README und in Schritt 0.
        # Ausnahme in Schritt 0: die Automatisierungen, sie kommen erst nach dem Aufbau.
        readme = lies(REPOSITORY, "README.md")
        start = lies(REPOSITORY, "0-START-HIER.md")
        fehlt = [o for o in bausteine(REPOSITORY) if f"]({o}/README.md)" not in readme]
        fehlt += [f"Schritt 0: {o}" for o in bausteine(REPOSITORY)
                  if not o.endswith("-automatisierungen") and f"]({o}/README.md)" not in start]
        self.assertEqual(fehlt, [])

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

    def test_schritt_0_nennt_die_dateien_die_es_gibt(self):
        text = lies(REPOSITORY, "0-START-HIER.md")
        for ziel in ("SKILL.md", "ablauf-fuer-die-ki.md", "VORGEHEN.md"):
            self.assertIn(f"]({ziel})", text)
            self.assertTrue(os.path.exists(os.path.join(REPOSITORY, ziel)), ziel)
        # Der Start-Prompt nennt den Ablauf beim Dateinamen; der muss zur Datei passen.
        self.assertIn("ablauf-fuer-die-ki.md ist der Ablauf", text)

    def test_schritt_0_empfiehlt_ein_frontier_modell(self):
        # Entscheidung 30.11.2026: Für die Einrichtung ein Spitzenmodell, mit Grund. Ohne Versionsnummer, die veraltet.
        text = " ".join(lies(REPOSITORY, "0-START-HIER.md").split())
        self.assertIn("das stärkste Modell, das bei euch freigeschaltet ist, ein sogenanntes Frontier-Modell", text)
        self.assertNotRegex(text, r"Opus \d")

    def test_readme_verweist_auf_schritt_0(self):
        self.assertIn("](0-START-HIER.md)", lies(REPOSITORY, "README.md"))


class VorlagenTest(unittest.TestCase):
    """Befund aus dem Testlauf vom 24.11.2026, damit er nicht zurückkommt."""

    def test_einpflegen_verlangt_keine_identitaetspruefung(self):
        # Selbsttest 26.11.2026: Der Agent stoppte, weil er die Berechtigung des Besitzers "verlässlich" prüfen
        # wollte. Das kann kein Agent. Die Antwort des Nutzers genügt, die Ablage entscheidet über das Schreiben.
        text = lies(REPOSITORY, "3-wissensbasis/skill-kontext-einpflegen.md")
        for teil in ("Seine Antwort genügt, eine weitere Identitätsprüfung gibt es nicht",
                     "Ob er schreiben darf, entscheidet die Ablage", "gilt für jede Datei \"Nur Vorschlag\""):
            self.assertIn(teil, text)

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
    """Ablauf und SKILL.md sind die Dateien für die KI (Entscheidung 24.11.2026, seit 26.11.2026 mit SKILL.md):
    Sie sprechen sie an, SKILL.md trägt ihre Regeln, und der Ablauf nennt je Abschnitt die Zeile der
    Übersetzungstabelle, die die KI für die Plattform des Menschen selbst ausfüllt."""

    ABLAUF = "ablauf-fuer-die-ki.md"

    def abschnitte(self, pfad):
        return [z[3:] for z in lies(REPOSITORY, pfad).splitlines() if z.startswith("## ")]

    def ki_texte(self):
        # Der Ablauf ganz, von SKILL.md nur der Text nach dem YAML-Kopf (die Beschreibung darf Beispiele nennen).
        skill = lies(REPOSITORY, "SKILL.md")
        return lies(REPOSITORY, self.ABLAUF) + "\n" + skill[skill.index("\n---\n", 4) + 5:]

    def test_ablauf_richtet_sich_an_die_ki(self):
        skill = lies(REPOSITORY, "SKILL.md")
        for teil in ("an dich gerichtet, die KI", "## So startest du", "## Die Modi", "## So führst du"):
            self.assertIn(teil, skill)
        self.assertIn("an dich gerichtet, die KI", lies(REPOSITORY, self.ABLAUF))
        self.assertIn("](SKILL.md)", lies(REPOSITORY, self.ABLAUF))
        # Der Start-Prompt wiederholt die Regeln nicht, er verweist auf sie.
        self.assertIn("„So führst du“", lies(REPOSITORY, "0-START-HIER.md"))

    def test_ablauf_nennt_keine_plattform(self):
        # Der Ablauf gilt für jede Plattform. Wie es dort geht, übersetzt die KI selbst.
        self.assertNotRegex(self.ki_texte(), r"Langdock|Copilot|Claude")

    def test_ablauf_nennt_nur_zeilen_die_der_projektplan_hat(self):
        # Jede Stelle „Zeile „X“ der Übersetzungstabelle“ im Ablauf braucht die Zeile „| X |“ in der Vorlage
        # des Projektplans in SKILL.md, sonst sucht die KI eine Zeile, die es nicht gibt.
        text = " ".join(lies(REPOSITORY, self.ABLAUF).split())
        genannt = set(re.findall(r"Zeile „([^“]+)“ der Übersetzungstabelle", text))
        self.assertGreaterEqual(len(genannt), 6, genannt)
        plan = lies(REPOSITORY, "SKILL.md")
        tabelle = plan[plan.index("## Übersetzung auf die Plattform"):plan.index("## Schritte")]
        self.assertEqual(sorted(g for g in genannt if f"| {g} |" not in tabelle), [])

    def test_konnektoren_mit_schreibtest_bestaetigung_und_ausschluss(self):
        # Entscheidung 02.12.2026: Der frühere Schritt 1.4 (Integrationen und Aktionen) geht im Baustein
        # Konnektoren auf. Drei Regeln daraus bleiben. Ein Copilot-Agent las das Feedback-Log fehlerfrei und konnte
        # trotzdem nicht hineinschreiben: Ein Lesetest allein zeigt nicht, ob Schreiben klappt.
        ablauf = lies(REPOSITORY, self.ABLAUF)
        abschnitt = " ".join(ablauf[ablauf.index("### 1.7 · Konnektoren anbinden"):ablauf.index("### 1.8 · ")].split())
        for muss in ("Schreibtest", "„nur mit Bestätigung“", "Was nicht in der Liste steht, ist aus."):
            self.assertIn(muss, abschnitt)
        for pfad in ("4-konnektoren/vorlage-konnektoren.md", "4-konnektoren/prompt-konnektoren-planen.md",
                     "4-konnektoren/README.md"):
            text = " ".join(lies(REPOSITORY, pfad).split())
            self.assertIn("Was nicht in der Liste steht, ist aus.", text, pfad)
            self.assertIn("nur mit Bestätigung", text, pfad)
            self.assertIn("Schreibtest", text, pfad)
        for pfad in ("4-konnektoren/vorlage-konnektoren.md", "4-konnektoren/prompt-konnektoren-planen.md"):
            self.assertIn("| Recht des Agenten | Abgeschaltet | Lesetest | Schreibtest |", lies(REPOSITORY, pfad), pfad)


class WiderspruchTest(unittest.TestCase):
    """Widersprüche aus der Prüfung vom 24.11.2026 (vier unabhängige Prüfer). Jeder Eintrag stand so im Repository
    und widersprach einer anderen Stelle. Die Liste ist der benannte Bestand: Neue Funde kommen hier dazu."""

    # Datei, Wortlaut, der nicht zurückkommen darf, und warum.
    BEHOBEN = [
        ("3-wissensbasis/prompt-index-einrichten.md", "Der Index ist noch leer",
         "Tab Orte und Tab Aufgaben sind laut Ablauf schon gefüllt, wenn der Prompt läuft"),
        ("ablauf-fuer-die-ki.md", "Erst danach bekommen",
         "Ein Skill wird nach drei Testfragen aktiv, nicht erst nach dem Navigations-Test"),
        ("SKILL.md", "Jeder Abschnitt nennt eine Prüfung", "1.5 hat keine Prüfung"),
        ("SKILL.md", "Drei Dinge bleiben immer", "Das Kürzel im Skill-Namen muss auch bleiben"),
        ("README.md", "drei Werte eintragen", "Die Skills haben vier Stellen, das Datum zählt mit"),
        ("README.md", "einmal in einen normalen Chat kopieren", "Der Index-Prompt läuft im Agenten"),
        ("1-agent/README.md", "8.001", "Die Vorlage hat leer 8.000 Zeichen"),
        ("README.md", "Die Tools im Bild sind kein Baustein", "Seit 02.12.2026 sind die Konnektoren ein Baustein"),
        ("README.md", "Acht Bausteine", "Seit 02.12.2026 sind es sieben Bausteine"),
        ("SKILL.md", "acht Bausteinen", "Seit 02.12.2026 sind es sieben Bausteine"),
        # Audit vom 03.12.2026, Block A.
        ("ablauf-fuer-die-ki.md", "laut Governance-Handbuch 🔴",
         "Abgeschaltet werden Werkzeuge, die das Handbuch verbietet. 🔴 gilt einer Aufgabe, nicht einem Werkzeug"),
        ("4-konnektoren/vorlage-konnektoren.md", "laut Governance-Handbuch 🔴", "wie oben"),
        ("4-konnektoren/README.md", "die die Ampel verbietet", "Senden ist ein Verbot, keine Ampelfarbe"),
        ("7-automatisierungen/README.md", "arbeitet freigegebene Einträge aus dem Feedback-Log selbst ein",
         "Skills ändert nur ein Mensch, nie der Agent"),
        ("1-agent/vorlage-anweisungen.md", "solange kein Eintrag im Feedback-Log bestätigt ist",
         "Dauerhaft wird es erst mit der Übernahme durch den Owner, nicht schon mit dem Eintrag"),
        ("1-agent/prompt-anweisungen-ausfuellen.md", "solange kein Eintrag im Feedback-Log bestätigt ist", "wie oben"),
        # Audit vom 03.12.2026, Block B.
        ("1-agent/prompt-anweisungen-ausfuellen.md", "Ändere sonst kein Wort und stell keine Fragen.",
         "Kürzen und Anpassen sind erlaubt, nur nicht beim Einsetzen der fünf Angaben"),
        # Audit vom 03.12.2026, Block C: Die Anweisungen nennen Regeln, keine Mechanik einer Plattform.
        # Die Kopie im Prompt prüft StrukturTest.test_prompts_enthalten_ihre_vorlage mit.
        ("1-agent/vorlage-anweisungen.md", "liefert bei Textdateien oft nur passende Abschnitte",
         "Wie viel ein Wissensordner liefert, hängt von der Plattform ab"),
        ("1-agent/vorlage-anweisungen.md", "beim nächsten Abgleich", "Nicht jede Plattform gleicht einen Ordner ab"),
        ("1-agent/vorlage-anweisungen.md", "(PDF, DOCX, PPTX, XLSX)", "Welche Datei-Skills eingebaut sind, ist je Plattform anders"),
        # Zweites Audit vom 04.12.2026, A: Das Handbuch erlaubt Vertrauliches nach außen mit Freigabe.
        ("1-agent/vorlage-anweisungen.md", "Keine vertraulichen oder personenbezogenen Daten in Ergebnisse",
         "Vertrauliches nach außen geht mit Freigabe eines Menschen, wie im Governance-Handbuch"),
        # D: Das Logbuch gehört zu "Was immer bleibt"; bis es steht, bleibt der Platzhalter.
        ("1-agent/vorlage-anweisungen.md", "streicht den Abschnitt „Logbuch“",
         "Der Abschnitt bleibt, bis zum Logbuch steht dort der Platzhalter"),
        # Seit die Actions abgeschaltet sind, läuft die Prüfung nur noch von Hand.
        (".github/pruefung/README.md", "läuft bei jedem Push automatisch", "Die Actions sind abgeschaltet"),
    ]

    def test_behobene_widersprueche_kommen_nicht_zurueck(self):
        funde = [f"{pfad}: „{wortlaut}“ ({warum})" for pfad, wortlaut, warum in self.BEHOBEN
                 if wortlaut in lies(REPOSITORY, pfad)]
        self.assertEqual(funde, [])

    def test_audit_block_a_bleibt_behoben(self):
        # Audit vom 03.12.2026, Block A: die Stellen, die die Behebung tragen.
        ablauf = " ".join(lies(REPOSITORY, "ablauf-fuer-die-ki.md").split())
        governance = ablauf[ablauf.index("### 1.3 · "):ablauf.index("### 1.4 · ")]
        lernschleife = ablauf[ablauf.index("### 1.4 · "):ablauf.index("### 1.5 · ")]
        # Abschalten kommt mit dem ersten Konnektor, nicht erst in 1.7.
        self.assertIn("sobald der erste Konnektor am Agenten hängt, also spätestens in 1.4.", governance)
        self.assertIn("Das ist der erste Konnektor am Agenten", lernschleife)
        self.assertIn("Was das Handbuch verbietet, zum Beispiel Senden, tut der Agent bei keiner Farbe.", governance)
        # Ein fehlender Zugang löst keine Nachbesser-Runden aus.
        pruefer = lies(REPOSITORY, "2-skills/skill-pruefer.md")
        self.assertIn('"Urteil: offen für den Menschen"', pruefer)
        self.assertIn("Nachbessern hilft dann nicht.", pruefer)
        for pfad in ("1-agent/vorlage-anweisungen.md", "1-agent/prompt-anweisungen-ausfuellen.md"):
            self.assertIn('Urteil "offen für den Menschen": nicht nachbessern.', lies(REPOSITORY, pfad), pfad)
        # Der Prüffall läuft, bevor ein Eintrag als übernommen gilt.
        self.assertIn("stellt er dem Agenten in einem neuen Chat den Prüffall",
                      lies(REPOSITORY, "6-lernschleife/skill-feedback.md"))
        self.assertIn("Übernehmen tut der Besitzer des Skills",
                      " ".join(lies(REPOSITORY, "7-automatisierungen/README.md").split()))
        # Die Baustein-Seite nennt das dritte Urteil auch.
        self.assertIn("lautet sein Urteil „offen für den Menschen“, und nachgebessert wird nicht.",
                      " ".join(lies(REPOSITORY, "2-skills/README.md").split()))

    def test_audit_block_b_bleibt_behoben(self):
        # Audit vom 03.12.2026, Block B: Der kleinste Stand sagt, welche festen Regeln dort noch nicht gelten,
        # und der Prompt der Anweisungen verbietet das Anpassen nicht mehr.
        ablauf = " ".join(lies(REPOSITORY, "ablauf-fuer-die-ki.md").split())
        start = ablauf[ablauf.index("## Schritt 1 · "):ablauf.index("### 1.1 · ")]
        self.assertIn("gelten die Sätze zu Prüfer und Logbuch aus „Was immer bleibt“ (SKILL.md) noch nicht", start)
        self.assertIn("Prüfer und Logbuch. Bis dahin prüft der Agent seine Ergebnisse selbst.",
                      " ".join(lies(REPOSITORY, "0-START-HIER.md").split()))
        self.assertIn("Kürzen oder Anpassen ist ein eigener Schritt danach.",
                      lies(REPOSITORY, "1-agent/prompt-anweisungen-ausfuellen.md"))

    def test_audit_block_c_regeln_statt_plattform(self):
        # Audit vom 03.12.2026, Block C: Wo eine Plattform weniger kann, sagt der Agent es, statt still zu raten.
        text = lies(REPOSITORY, "1-agent/vorlage-anweisungen.md")
        self.assertIn("Bist du nicht sicher, dass du alle Zeilen gelesen hast, sag das, bevor du ihn nutzt.", text)
        self.assertIn("Kannst du sie nicht ganz lesen, sag das und nenn die Fundstelle, statt aus einem Ausschnitt zu "
                      "antworten.", text)

    def test_zweites_audit_widersprueche(self):
        # Zweites Audit vom 04.12.2026: die Stellen, die die vier Widersprüche A bis D auflösen.
        # A: Vertrauliches nach außen nur mit Freigabe; der Prüfer meldet es als offen für den Menschen.
        self.assertIn("die die Abteilung verlassen, nur nach Freigabe eines Menschen.",
                      lies(REPOSITORY, "1-agent/vorlage-anweisungen.md"))
        self.assertIn('Nenn sie unter "Offen für den Menschen": Sie brauchen seine Freigabe.',
                      lies(REPOSITORY, "2-skills/skill-pruefer.md"))
        # B: Die Präfix-Regel steht auch in "Skill-Auswahl", die beim Kürzen nie wegfällt.
        anweisungen = lies(REPOSITORY, "1-agent/vorlage-anweisungen.md")
        auswahl = anweisungen[anweisungen.index("## Skill-Auswahl"):anweisungen.index("## Dateien und konkurrierende Skills")]
        self.assertIn('Du nutzt nur Skills mit dem Präfix "[✏️ kürzel]-os-".', auswahl)
        # C: Im Modus "Einen Baustein" sagt der Ablauf, was gilt, wenn ein früherer Abschnitt fehlt.
        self.assertIn("| Lernschleife | Agent und Governance-Handbuch stehen. | 1.4 |", lies(REPOSITORY, "SKILL.md"))
        ablauf = " ".join(lies(REPOSITORY, "ablauf-fuer-die-ki.md").split())
        for muss in ("kennt er aus 1.4. Sonst zeigst du es ihm hier.",
                     "wo das Feedback-Log liegt, sonst dort, wo seine Tabellen liegen",
                     "ergänzt die Konnektoren-Liste aus 1.7, falls es sie schon gibt.",
                     "Gibt es den Feedback-Skill noch nicht, nimm das Ergebnis eines anderen Skills"):
            self.assertIn(muss, ablauf)
        # Die Prüf-Doku sagt Besuchern auf GitHub, dass der Ordner nur für die Pflege ist.
        self.assertIn("Nur für die Pflege dieses Repositorys. Für die Einrichtung brauchst du diesen Ordner nicht.",
                      lies(REPOSITORY, ".github/pruefung/README.md"))
        # D: Platzhalter stehen lassen statt den Abschnitt zu streichen.
        self.assertIn("bis dahin bleibt der Platzhalter stehen, und der Agent schreibt nichts.",
                      lies(REPOSITORY, "1-agent/vorlage-anweisungen.md"))

    def test_excel_vorlagen_haben_je_blatt_eine_tabelle(self):
        # Audit vom 03.12.2026: Manche Konnektoren schreiben nur in eine als Tabelle formatierte Zeile
        # (Excel Online: „Add a row into a table“). Jedes Blatt einer Vorlage ist deshalb eine Tabelle.
        funde = []
        for ordner in bausteine(REPOSITORY):
            for datei in sorted(os.listdir(os.path.join(REPOSITORY, ordner))):
                if not datei.endswith(".xlsx"):
                    continue
                with zipfile.ZipFile(os.path.join(REPOSITORY, ordner, datei)) as mappe:
                    namen = mappe.namelist()
                blaetter = [n for n in namen if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)]
                tabellen = [n for n in namen if re.fullmatch(r"xl/tables/table\d+\.xml", n)]
                if not blaetter or len(blaetter) != len(tabellen):
                    funde.append(f"{ordner}/{datei}: {len(blaetter)} Blätter, {len(tabellen)} Tabellen")
        self.assertEqual(funde, [])
        # Eine leere Tabelle hat in Excel eine leere erste Zeile. Die Vorlage sagt, dass dort die erste Zeile hinkommt.
        self.assertIn("Die leere Zeile unter der Kopfzeile gehört zur Tabelle: Dort steht die erste Zeile.",
                      lies(REPOSITORY, "3-wissensbasis/vorlage-tabellen.md"))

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


class VersprechenTest(unittest.TestCase):
    """Entscheidung 25.11.2026, seit 26.11.2026 ohne Klickwege: Fest ist das Konzept. Wie es auf einer Plattform geht,
    übersetzt die KI des Kunden. Das steht überall, wo jemand es lesen muss."""

    def test_ablauf_nennt_dasselbe_feste_wie_die_baustein_seiten(self):
        # „Was fest ist“ stand an drei Stellen verschieden. Jetzt gilt: Jede Baustein-Seite sagt es unter „Bleiben muss“,
        # und der Ablauf trägt dieselben Sätze wortgleich. Sätze mit Link (reine Verweise) zählen nicht mit.
        ablauf = " ".join(lies(REPOSITORY, "SKILL.md").split())
        self.assertIn("## Was immer bleibt", lies(REPOSITORY, "SKILL.md"))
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

    def test_readme_und_skill_sagen_dass_es_keine_klickwege_gibt(self):
        for pfad in ("README.md", "SKILL.md"):
            text = " ".join(lies(REPOSITORY, pfad).split())
            self.assertIn("Dieses Repository enthält bewusst keine Klickwege", text, pfad)


class SchnittTest(unittest.TestCase):
    """Nach dem Audit vom 24.11.2026: Was Nutzer lesen, trägt keine Arbeitsspuren, und jede Zählung gibt es einmal."""

    SPUR = re.compile(r"geprüft am \d|\(geprüft|In unserem Test|git-Historie|Commit [0-9a-f]{7}")

    def nutzer_dateien(self):
        for ordner, unter, dateien in os.walk(REPOSITORY):
            unter[:] = [u for u in unter if u not in (".git", ".github")]
            for datei in dateien:
                if datei.endswith(".md"):
                    yield os.path.relpath(os.path.join(ordner, datei), REPOSITORY)

    def test_keine_arbeitsspuren_im_nutzertext(self):
        # Wann und wie wir etwas geprüft haben, steht in den Commit-Nachrichten, nicht im Text für Nutzer.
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

class KlickwegTest(unittest.TestCase):
    """Entscheidung 26.11.2026: Im Repository stehen keine Klickwege, sie veralten in Wochen. Die KI des Kunden
    übersetzt den Blueprint auf seine Plattform, hält das in der Übersetzungstabelle fest und führt einen Projektplan."""

    def nutzer_dateien(self):
        for ordner, unter, dateien in os.walk(REPOSITORY):
            unter[:] = [u for u in unter if u not in (".git", ".github")]
            for datei in dateien:
                if datei.endswith(".md"):
                    yield os.path.relpath(os.path.join(ordner, datei), REPOSITORY)

    def test_keine_plattform_seiten_und_keine_klickwege(self):
        self.assertFalse(os.path.exists(os.path.join(REPOSITORY, "plattformen")))
        funde = []
        for pfad in self.nutzer_dateien():
            for nummer, zeile in enumerate(lies(REPOSITORY, pfad).splitlines(), 1):
                # „›“ trennt Menüpunkte eines Klickwegs. „Plattform-Seite“ war der Verweis auf die alten Seiten.
                if "›" in zeile or "Plattform-Seite" in zeile or "plattformen/" in zeile:
                    funde.append(f"{pfad}:{nummer}")
        self.assertEqual(funde, [])

    def test_skill_uebersetzt_und_fuehrt_einen_projektplan(self):
        skill = lies(REPOSITORY, "SKILL.md")
        # Seit 26.11.2026 nachmittags: Der Plan liegt dort, wo die KI selbst lesen und schreiben kann, und die KI klärt,
        # wie Agent, Skills und Integrationen zusammenhängen (etwa ob ein Skill am Agenten angehängt werden muss).
        for teil in ("## Die Plattform übersetzen", "## Der Projektplan", "## Übersetzung auf die Plattform",
                     "### Wo der Plan liegt", "**Zugriff prüfen.**", "- Projektplan liegt in:",
                     "**Verbindungen klären.**", "am Agenten\n     angehängt werden",
                     # Zweiter Testlauf: Ohne Zugriff sprang die KI sofort zur Datei und hängte 1.1 gleich an.
                     "Zur Rückfallebene gehst du erst, wenn er sagt",
                     "Stand: [Datum als TT.MM.JJJJ]",
                     # Selbsttest: Ein Agent nimmt Änderungen an sich manchmal nur im Baumodus an.
                     "nur in einem Bau- oder Bearbeitungsmodus an",
                     # Test mit Copilot: Viele Plattformen haben einen Bau-Assistenten in der Konfiguration.
                     "in der Konfiguration des Agenten einen Assistenten",
                     # Test mit Copilot: Der Plan wurde nicht nach jedem Schritt aktualisiert.
                     "**Projektplan nach jedem Schritt.** Aktualisier den Plan und lies ihn zurück",
                     # Test mit Copilot: Die KI meldete "kein Zugriff", obwohl er bestand.
                     "**Kein Zugriff nur mit Beleg.**", "Melde es nur mit der Fehlermeldung",
                     # Test mit Copilot: Im Agent Builder braucht jeder Agent eine eigene Kopie des Skills.
                     "braucht jeder Agent eine eigene Kopie",
                     # Test mit Copilot: Die KI legte den Plan nicht als Erstes an. Jetzt steht es an drei Stellen.
                     "**Das Erste, was entsteht, ist der Projektplan:**", "**Den Projektplan anlegen, bevor gebaut wird.**",
                     # Testlauf 03.12.2026: Ein Testnutzer wollte den Plan in GitHub, die KI schlug beharrlich Google Drive
                     # vor. Die Orte sind Beispiele, und ein Ort, den der Mensch nennt, gilt, sobald er den Konnektor
                     # dorthin bestätigt hat.
                     "Nennt der Mensch einen Ort, nimmst du ihn, sobald er bestätigt, dass der Konnektor dorthin",
                     "GitHub-Repository", "Das sind nur Beispiele.",
                     "| Projektplan an seinem Ort angelegt, Zugriff geprüft | offen | |",
                     "legt als Erstes einen Projektplan in einer bearbeitbaren Datei an"):
            self.assertIn(teil, skill)

    def test_projektplan_hat_jeden_schritt_des_ablaufs(self):
        # Der Plan ist die Liste, die die KI abhakt. Fehlt ein Abschnitt, geht er beim Weitermachen verloren.
        # Der Status steht als Wort in einer Tabelle: Langdock-Dokumente zeigen „- [ ]“ als normale Liste (Test 26.11.2026).
        ablauf = lies(REPOSITORY, "ablauf-fuer-die-ki.md")
        skill = lies(REPOSITORY, "SKILL.md")
        self.assertNotIn("- [ ]", skill)
        plan = skill[skill.index("## Schritte\n"):skill.index("## Offen\n")]
        erwartet = [f"| {n} " for n in re.findall(r"^### (1\.\d) · ", ablauf, re.M)]
        erwartet += [f"| Schritt {n}: {titel} | offen |" for n, titel in re.findall(r"^## Schritt ([2-9]) · (.+)$", ablauf, re.M)]
        self.assertGreaterEqual(len(erwartet), 11)
        self.assertIn("Liegt der Projektplan an seinem Ort", ablauf)
        self.assertIn("**Nach jeder bestandenen Prüfung** aktualisierst du den Projektplan und liest ihn zurück", ablauf)
        self.assertEqual([e for e in erwartet if e not in plan], [])

    def test_baustein_seiten_sagen_was_die_ki_klaert(self):
        funde = []
        for ordner in bausteine(REPOSITORY):
            text = lies(REPOSITORY, os.path.join(ordner, "README.md"))
            teil = text[text.index("## Auf deiner Plattform"):text.index("## Was du anders machen kannst")]
            for muss in ("Übersetzungstabelle", "**Rückfallebene:**"):
                if muss not in teil:
                    funde.append(f"{ordner}: {muss}")
        self.assertEqual(funde, [])


class SkillTest(unittest.TestCase):
    """Entscheidung 26.11.2026: Das ganze Repository ist ein Skill im offenen Format Agent Skills
    (agentskills.io/specification). Der Kunde lädt die ZIP von GitHub hoch, seine KI liest SKILL.md und führt ihn."""

    def kopf_und_text(self):
        text = lies(REPOSITORY, "SKILL.md")
        self.assertTrue(text.startswith("---\n"), "SKILL.md beginnt nicht mit einem YAML-Kopf")
        ende = text.index("\n---\n", 4)
        kopf = dict(re.findall(r"^([a-z-]+):\s*(.*)$", text[4:ende], re.M))
        return kopf, text[ende + 5:]

    def test_name_folgt_dem_format(self):
        name = self.kopf_und_text()[0].get("name", "")
        self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertLessEqual(len(name), 64)

    def test_name_passt_zum_ordner_der_github_zip(self):
        # Das Format verlangt: name gleich Name des Ordners. In der ZIP von GitHub heißt er <Repository>-main.
        import subprocess
        try:
            url = subprocess.run(["git", "remote", "get-url", "origin"], cwd=REPOSITORY,
                                 capture_output=True, text=True, check=True).stdout.strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.skipTest("kein Remote origin")
        repo = re.sub(r"\.git$", "", url.rstrip("/")).rsplit("/", 1)[-1]
        self.assertEqual(self.kopf_und_text()[0].get("name"), f"{repo}-main")

    def test_beschreibung_und_laenge(self):
        kopf, text = self.kopf_und_text()
        beschreibung = kopf.get("description", "").strip().strip('"')
        self.assertTrue(beschreibung)
        self.assertLessEqual(len(beschreibung), 1024)
        # Copilot nimmt höchstens 20.000 Zeichen Anleitung, das Format empfiehlt unter 500 Zeilen.
        self.assertLessEqual(len(text), 20000)
        self.assertLessEqual(len(text.splitlines()), 500)

    def test_jeder_baustein_steht_in_beiden_modus_tabellen(self):
        # Je eine Zeile im Modus „Einen Baustein“ und im Modus „Bestehendes Setup prüfen“.
        text = self.kopf_und_text()[1]
        fehlt = []
        for ordner in bausteine(REPOSITORY):
            titel = lies(REPOSITORY, os.path.join(ordner, "README.md")).splitlines()[0]
            name = re.match(r"# \d · ([^:]+):", titel).group(1)
            if text.count(f"| {name} |") < 2:
                fehlt.append(name)
        self.assertEqual(fehlt, [])

    def test_modi_stehen_im_text_und_in_der_beschreibung(self):
        # Die Beschreibung entscheidet, wann eine Plattform den Skill lädt. Sie nennt deshalb jeden Modus.
        kopf, text = self.kopf_und_text()
        for titel, stichwort in (("Neu aufbauen", "neu aufbauen"), ("Einen Baustein", "einzelnen Baustein"),
                                 ("Bestehendes Setup prüfen", "bestehendes Setup")):
            self.assertIn(f"### {titel}", text)
            self.assertIn(stichwort, kopf.get("description", ""))

    def test_skill_verweist_auf_jede_datei_der_bausteine(self):
        # Entscheidung 26.11.2026: Der Einrichtungs-Skill verweist auf alles, was für den Bau gebraucht wird. Dann braucht kein
        # Baustein einen eigenen Skill. Kommt eine Vorlage dazu, muss sie hier mit vollem Pfad stehen.
        text = self.kopf_und_text()[1]
        fehlt = []
        for ordner in bausteine(REPOSITORY):
            for datei in sorted(os.listdir(os.path.join(REPOSITORY, ordner))):
                if f"`{ordner}/{datei}`" not in text:
                    fehlt.append(f"{ordner}/{datei}")
        self.assertEqual(fehlt, [])

    def test_pfade_in_der_skill_datei_gibt_es(self):
        text = self.kopf_und_text()[1]
        pfade = re.findall(r"`([^`\s]+/[^`\s]*)`", text)
        self.assertEqual([p for p in pfade if not os.path.exists(os.path.join(REPOSITORY, p.rstrip("/")))], [])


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
        self.assertIn("SKILL.md", namen)
        self.assertEqual([n for n in namen if n.startswith(".git")], [])
        # Ein Changelog ist Pflege-Doku und liegt seit 04.12.2026 gar nicht mehr im Repository.
        self.assertEqual([n for n in namen if "CHANGELOG" in n.upper()], [])
        changelogs = [os.path.join(o, d) for o, _, ds in os.walk(REPOSITORY) if ".git" + os.sep not in o + os.sep
                      for d in ds if "CHANGELOG" in d.upper()]
        self.assertEqual(changelogs, [])


if __name__ == "__main__":
    unittest.main()
