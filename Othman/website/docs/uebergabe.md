# Übergabe – Website-Workflow

## Ergebnis dieses Auftrags

Ein projektlokaler Ablauf ist eingerichtet. Zusätzlich sind ein projektübergreifender Agent `website`, ein Einstiegsskill und fünf Arbeits-Skills als vollständiges Paket vorbereitet. Die globale Installation benötigt wegen der Schreibgrenzen dieser Sitzung einen Aufruf im eigenen Terminal. Eine neue Website wurde damit noch nicht umgesetzt oder veröffentlicht.

## Einstieg

- Ablauf und Dateizugriffe: `docs/ablauf.md`.
- Projektregeln und Phasenauswahl: `AGENTS.md`.
- Aktueller Stand / nächster Schritt: `docs/status.md`.
- Ziele und Abnahme: `docs/briefing.md`.
- Design: `docs/design/README.md`.
- Start, Vorschau, Deployment und Rückkehr zur Vorversion: `docs/betrieb.md`.
- Tatsächliche Prüfungen: `docs/pruefung.md`, `docs/pruefbericht.json`.
- Website-Quellcode: `public/`.
- Gemeinsamer Agent und Skills mit Pfaden/Aufrufen: `website-agent-kit/README.md`.
- Einrichtung: `install-website-agent.command` oder `python3 scripts/install_website_agent.py` aus dem Websiteordner.

## Fortsetzen

Beispielauftrag: „Lies AGENTS.md und docs/status.md. Setze die nächste konkrete Aufgabe aus dem Briefing um und prüfe das Ergebnis.“

Bei einem anderen Projekt die Projektwerte, Quelldateipfade und technischen Befehle anpassen. Die fünf Phasenanleitungen können übernommen werden. Für den Dateicheck einen abweichenden Webordner über `--public` und die Domain über `--base-url` angeben.

## Offene Punkte

- Globale Skills sind noch nicht installiert. Die vollständigen Quellen werden hier über `AGENTS.md` ausgewählt. Nach Ausführen des Installers Zielbestand mit `python3 scripts/install_website_agent.py --check` verifizieren und die Erkennung im Client kontrollieren.
- Ein neues Design und ein konkreter Websiteauftrag stehen noch aus.
- Browser-/Live-Prüfung und Formularzustelltest wurden bei der Workflow-Einrichtung nicht durchgeführt.
- Zuständigkeiten für Hosting, Domain, Formular und Pflege vor einer Kundenübergabe ergänzen.
