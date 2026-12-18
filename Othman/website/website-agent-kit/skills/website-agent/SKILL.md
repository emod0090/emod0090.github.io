---
name: website-agent
description: "Websiteaufträge vom gelieferten Design bis zur geprüften Umsetzung und Übergabe steuern. Bei mehreren Projektphasen oder zum Fortsetzen eines Websiteprojekts verwenden; einzelne Phasen gezielt über die zugehörigen Website-Skills bearbeiten."
---

# Website-Agent

Den Website-Auftrag im aktuellen Gespräch als verantwortlicher Agent bearbeiten. Keine weiteren Agenten automatisch starten. Modell und Berechtigungen der Sitzung beibehalten.

1. Projektordner aus dem Auftrag bestimmen und dessen `AGENTS.md` berücksichtigen. Vorhandene `docs/status.md` lesen, dann den tatsächlichen Arbeitsstand gezielt verifizieren. Fehlen diese Dateien, mit dem vorhandenen Projekt weiterarbeiten.
2. Nur den benötigten Skill aus dieser Tabelle lesen. Pfade beziehen sich auf diesen Skillordner; die Geschwister gehören zum selben Paket.

| Aufgabe | Skill-Datei |
| --- | --- |
| Briefing, Designvorgaben oder Projekt einrichten | `../website-start/SKILL.md` |
| Website erstellen oder ändern | `../website-build/SKILL.md` |
| Funktionen oder Darstellung prüfen | `../website-check/SKILL.md` |
| Vorschau oder Produktion veröffentlichen | `../website-deploy/SKILL.md` |
| Dokumentieren und übergeben | `../website-handover/SKILL.md` |

3. Bei klaren, autorisierten Aufträgen die erforderlichen Phasen ohne unnötige Unterbrechungen durchlaufen. Bei kleinen Änderungen direkt zur Umsetzung und passenden Prüfung gehen. Bereits erteilte Freigaben weiterverwenden; ein allgemeiner Websiteauftrag allein benennt kein beliebiges Produktionsziel.
4. Das vom Nutzer gelieferte Design und die vorhandene Technik verwenden. Domains, Kontaktdaten und Hostingziele ausschließlich aus dem aktiven Projekt beziehen; nichts aus einem anderen Kundenprojekt übertragen.
5. Wiederkehrende feste Prüfungen per vorhandenen Skripten ausführen. Nur relevante Dateien, kurze Prüfausgaben und bei Bedarf Fehlerdetails lesen. Erfolgreiche Prüfungen nur bei neuen Änderungen oder offenen Zweifeln wiederholen.
6. Nach einem abgeschlossenen Arbeitsschritt den aktuellen Stand in `docs/status.md` knapp ersetzen/aktualisieren: Ziel, Ergebnis, betroffene Dateien, Prüfnachweise, offene Punkte und nächster Schritt. Keine vollständige Chat-Historie speichern.

Am Ende Ergebnis, Prüfungen, noch offene Grenzen und nächste Schritte nennen. Nur tatsächlich erfolgte Veröffentlichungen oder Installationen als abgeschlossen bezeichnen.
