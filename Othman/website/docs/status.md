# Aktueller Arbeitsstand

Stand: 24.11.2026. Auftrag: gemeinsamen Website-Agenten mit projektübergreifenden Skills vorbereiten und die Einrichtung erklären.

## Erledigt

- Einstieg über `AGENTS.md`, fünf Phasenanleitungen und Projektunterlagen angelegt.
- Visuelle Ablauf- und Dateizugriffsübersicht in `docs/ablauf.md` erstellt.
- Lokalen Dateicheck in `scripts/check_site.py` ergänzt.
- `website-agent-kit/` mit nativem Agentenprofil `website`, Einstiegsskill `website-agent` und fünf projektunabhängigen Arbeits-Skills erstellt.
- Installer `scripts/install_website_agent.py` und Finder-Starter `install-website-agent.command` angelegt.
- Website-Dateien in `public/` und Firebase-Konfiguration bleiben unverändert.

## Prüfungen

- Lokaler Dateicheck: 4 HTML-Seiten, 1 CSS-Datei, 29 lokale Verweise; 0 Fehler und 1 Hinweis zur ungeprüften Formularzustellung.
- Acht Skript-Prüfszenarien einschließlich absichtlich defekter Verweise, Exitcodes und Berichtsschutz erfolgreich ausgeführt.
- Alle sechs Skills mit dem bereitgestellten Skill-Validator geprüft; Agentenprofil als TOML validiert.
- Installer in isoliertem Benutzerordner erfolgreich geprüft: Vorschau ohne Schreiben, Erstinstallation, Verifikation, Wiederholung, Konfliktschutz, Update/Sicherung, portabler Dateicheck und Symlinkschutz.
- Unabhängiger Test mit den Skillquellen abgeschlossen: fiktive Website umgesetzt, statischer Check ohne Fehler/Warnungen, Desktop/Mobil in Firefox kontrolliert und vollständiger Fortsetzungsstatus hinterlegt. Testartefakte temporär; keine Veröffentlichung.
- Einzelheiten: `docs/pruefbericht.json` und `docs/pruefung.md`.
- Browserdarstellung, externer Formularversand und Live-Version: in diesem Durchlauf nicht geprüft.
- Deployment: nicht ausgeführt; dieser Auftrag betrifft den Workflow.

## Verfügbarkeit der Anleitungen

Die vollständigen Skillquellen werden in diesem Projekt über `AGENTS.md` gefunden. Die globale Einrichtung ist wegen des Schreibschutzes auf `/Users/ozanel/.agents/` und `/Users/ozanel/.codex/agents/` nicht erfolgt. Der geprüfte Installer ist im eigenen Terminal auszuführen. Ziel: Agent in `~/.codex/agents/website.toml`, Skills in `~/.agents/skills/`. Quellen, Anleitung und Manifest: `website-agent-kit/`.

## Nächster Schritt

Für die globale Einrichtung `install-website-agent.command` im Finder öffnen oder aus dem Projektordner `python3 scripts/install_website_agent.py` ausführen. Danach mit `--check` den Dateibestand kontrollieren und im jeweiligen Codex-Client die Erkennung prüfen. Anschließend im gewünschten Websiteprojekt `$website-agent` oder einen einzelnen Skill angeben. Konkretes Design und Projektauftrag weiterhin im jeweiligen Projekt dokumentieren.
