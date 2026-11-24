# 6 · Automatisierungen: Was läuft von selbst?

Eine Automatisierung startet zu einer festen Zeit oder bei einem Ereignis. Ein Skill dagegen wird immer von einem
Menschen angestoßen. Für den Start brauchst du keine Automatisierung.

## Das Prinzip

- **Erst von Hand, dann von selbst.** Automatisiert wird nur, was von Hand viele Male zuverlässig gelaufen ist.
- **In drei Stufen:**
  1. Der Agent schlägt Änderungen am Wissen vor, und ein Mensch bestätigt sie.
  2. Der Agent arbeitet freigegebene Einträge aus dem Feedback-Log selbst ein.
  3. Abläufe starten zu einer festen Zeit oder bei einem Ereignis von selbst, am Anfang nur als Entwurf.
- **Die Ampel gilt weiter.** Auch ein Ablauf, der von selbst startet, hält an den Freigaben an.

## Die Vorlage

Für Automatisierungen gibt es hier noch keine Vorlage. Die Grundlage sind eure Skills: Automatisiert wird ein Skill, der
sich bewährt hat.

## Auf deiner Plattform

| | Langdock | Microsoft Copilot |
| --- | --- | --- |
| Zeitplan oder Ereignis | Workflow mit Auslöser „Scheduled“ oder „Integration“ und einem Schritt „Agent“. Einfacher Fall: „Scheduled“ › „New task“ | Agent Builder: nur ein geplanter Prompt im Chat. Copilot Studio: Auslöser, die mit dem Konto des Erstellers laufen |
| Freigabe im Ablauf | Schritt „User input“ mit Typ „Approval“ oder „Human in the loop“ an einer Aktion | siehe [Copilot](../plattformen/copilot.md), Abschnitt Automatisierungen |
| Testen | „Test run“ im Entwurf. Echte Auslöser greifen erst nach „Deploy“ | siehe [Copilot](../plattformen/copilot.md) |

Klickwege und Belege: [Langdock](../plattformen/langdock.md), [Copilot](../plattformen/copilot.md).

## Was du anders machen kannst

- **Die Reihenfolge der Stufen** ist ein Vorschlag. Ihr könnt auch nur Stufe 1 nutzen.
- **Bleiben muss:** Von selbst läuft nur, was von Hand zuverlässig lief. Wann das im Team dran ist, steht im
  [Vorgehen](../VORGEHEN.md), Abschnitt „Schrittweise automatisieren“.
