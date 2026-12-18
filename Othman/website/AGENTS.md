# Othman – Website-Workflow

## Einstieg

- Arbeite mit einem verantwortlichen Agenten. Nutze zusätzliche Agenten nur nach ausdrücklichem Auftrag.
- Lies zuerst `docs/status.md`. Lies danach nur den benötigten Skill aus der Tabelle unten. Die Quellen liegen unter `website-agent-kit/skills/`; nach globaler Installation sind dieselben Skills unter `~/.agents/skills/` verfügbar.
- Lies `docs/briefing.md` für Ziele und Inhalte, `docs/design/README.md` für Gestaltung und `docs/betrieb.md` für Vorschau oder Deployment; lade diese Dateien nur bei Bedarf.
- Führe klare, autorisierte Arbeiten bis zum prüfbaren Ergebnis aus. Frage gebündelt nach tatsächlich fehlenden Informationen; wiederhole bereits erteilte Freigaben nicht.

| Auftrag | Anleitung |
| --- | --- |
| Mehrere Phasen / Website-Agent starten | `website-agent-kit/skills/website-agent/SKILL.md` |
| Neues Projekt, Briefing oder Anforderungen klären | `website-agent-kit/skills/website-start/SKILL.md` |
| Website erstellen oder anpassen | `website-agent-kit/skills/website-build/SKILL.md` |
| Website prüfen oder Fehler beheben | `website-agent-kit/skills/website-check/SKILL.md` |
| Vorschau oder Veröffentlichung | `website-agent-kit/skills/website-deploy/SKILL.md` |
| Dokumentation oder Übergabe | `website-agent-kit/skills/website-handover/SKILL.md` |

Die älteren Dateien in `docs/workflows/` bleiben als Erklärung erhalten; sie nicht zusätzlich zu den gleichartigen Skills einlesen.

## Projektregeln

- Die bestehende Website verwendet statisches HTML/CSS in `public/` und Firebase Hosting. Bewahre diesen Aufbau, solange der Auftrag keine Umstellung verlangt.
- Verwende das bereitgestellte Design. Erfinde keine verbindlichen Kontaktdaten, Kundenreferenzen, Rechtstexte oder Leistungsversprechen.
- Halte interne Dokumentation und Skripte außerhalb von `public/`. Hinterlege keine Passwörter oder privaten Schlüssel in Dateien.
- Verwende vor einem Deployment ein explizites Firebase-Projekt aus `docs/betrieb.md`. Das Einrichten dieses Workflows ist kein Auftrag zur Veröffentlichung der Website.
- Erstelle Prüfungen passend zur Änderung. Für statische Dateien: `python3 scripts/check_site.py --base-url https://othman-gebaeudereinigung.de --json docs/pruefbericht.json`.
- Ein erfolgreicher Dateicheck belegt weder Browserdarstellung noch echte Formularzustellung. Kennzeichne nicht ausgeführte Prüfungen entsprechend.
- Aktualisiere nach einem abgeschlossenen Arbeitsschritt `docs/status.md`: Ergebnis, betroffene Dateien, Prüfungen, offene Punkte und nächster Schritt. Halte den aktuellen Stand knapp; Git enthält die Änderungshistorie.

## Zugriff und Fortsetzung

Die Umgebung berücksichtigt `AGENTS.md` bei Aufgaben in diesem Projekt. Die verlinkten Dateien werden erst durch den Agenten mit den Dateilesewerkzeugen geöffnet; Links laden ihren Inhalt nicht automatisch. Das Paket mit einem Agentenprofil und sechs Skills liegt in `website-agent-kit/`. Global installiert ist es erst nach erfolgreichem Ausführen von `install-website-agent.command` im eigenen Terminal; diese Sitzung darf die globalen Zielordner nicht beschreiben. Ein neuer Agent muss den tatsächlichen Arbeitsstand und Änderungen erneut verifizieren.

Visuelle Erklärung und Beispielaufträge: `docs/ablauf.md`. Einrichtung, vollständige Zielpfade und Aufrufe: `website-agent-kit/README.md`.
