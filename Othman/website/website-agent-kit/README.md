# Gemeinsamer Website-Agent für Codex

Ein nativer Agent `website`, ein Einstiegsskill `website-agent` und fünf Arbeits-Skills. Gültig für unterschiedliche Websiteprojekte; Kundendaten, Design und Deploymentwerte bleiben im jeweiligen Projekt. Das Paket ist für lokale Codex-Installationen vorbereitet und erstellt keine Hintergrundautomation oder zusätzliche KI-Instanz.

## Einrichtung und tatsächlicher Stand

Der aktuelle Arbeitsbereich darf nicht direkt in `/Users/ozanel/.agents/` oder `/Users/ozanel/.codex/agents/` schreiben. Die Quelldateien sind deshalb hier vollständig vorbereitet. **Global installiert sind sie erst nach erfolgreichem Ausführen des Installers im eigenen Terminal.**

Im Finder im Ordner `Othman/website/` die Datei `install-website-agent.command` öffnen. Alternativ im Terminal aus diesem Projektordner:

```sh
python3 scripts/install_website_agent.py
```

Es sind keine Administratorrechte und keine Downloads erforderlich. Der Installer kopiert Dateien, prüft ihre Hashwerte und verändert keine bestehende Codex-Konfiguration. Identische Dateien werden übersprungen. Abweichende vorhandene Dateien stoppen die Einrichtung; mit `--update` werden sie vorher gesichert. Bei einem Schreibfehler werden nur die in diesem Durchlauf geänderten Dateien zurückgesetzt.

Nur Vorschau, ohne Schreiben:

```sh
python3 scripts/install_website_agent.py --dry-run
```

Installation am Dateibestand kontrollieren:

```sh
python3 scripts/install_website_agent.py --check
```

Das bestätigt vorhandene Dateien, nicht die Erkennung in jedem Client. Ist eine Rolle oder ein Skill im aktuellen Gespräch nicht sichtbar, die Auswahl neu öffnen oder ein neues Gespräch im Projekt verwenden. Eine Datei kann außerdem gezielt per vollständigem Pfad gelesen werden. Es wird kein automatischer Import in persönliche ChatGPT-Web-Skills behauptet.

## Wo liegen die Dateien nach der Einrichtung?

| Zweck | Globaler Pfad auf Ozans Mac |
| --- | --- |
| Nativer Website-Agent | `/Users/ozanel/.codex/agents/website.toml` |
| Einstieg / aktueller Agent übernimmt Website-Arbeitsmodus | `/Users/ozanel/.agents/skills/website-agent/SKILL.md` |
| Projektstart | `/Users/ozanel/.agents/skills/website-start/SKILL.md` |
| Umsetzung | `/Users/ozanel/.agents/skills/website-build/SKILL.md` |
| Prüfung | `/Users/ozanel/.agents/skills/website-check/SKILL.md` |
| Deployment | `/Users/ozanel/.agents/skills/website-deploy/SKILL.md` |
| Übergabe | `/Users/ozanel/.agents/skills/website-handover/SKILL.md` |
| Wiederverwendbarer Dateicheck | `/Users/ozanel/.agents/skills/website-check/scripts/check_site.py` |
| Projektvorlagen | `/Users/ozanel/.agents/skills/website-start/assets/project-docs/` |

Auf einem anderen Mac verwendet der Installer dessen Benutzerordner statt `/Users/ozanel/`. Die Quelldateien dieses Pakets liegen unter `website-agent-kit/agents/` und `website-agent-kit/skills/` im Othman-Projekt. Nach der Einrichtung sind die globalen Kopien unabhängig vom Othman-Ordner verwendbar; Änderungen an den Quellen erfordern ein bewusstes erneutes Installieren mit `--update`.

`agents/openai.yaml` innerhalb eines Skillordners enthält nur Name und Beispielaufruf für die Skill-Oberfläche. Es ist kein zusätzlicher Agent. Die native Agentenrolle wird durch `website.toml` beschrieben.

## Wie funktioniert der Aufruf?

Für den gewöhnlichen Ablauf im geöffneten Websiteprojekt:

> Nutze $website-agent. Setze das Design aus docs/design/ um, prüfe das Ergebnis und bereite die Übergabe vor. Erstelle zunächst nur eine lokale Vorschau.

Der aktuelle Codex-Agent liest den Einstiegsskill und öffnet die benötigten Geschwister-Skills. Es wird dafür keine neue Agenteninstanz gestartet. Das ist die sparsame Standardvariante.

Für die echte benannte Agentenrolle in einem Client, der benutzerdefinierte Agenten anbietet:

> Beauftrage den Agenten website mit der Umsetzung dieses Websiteprojekts anhand des gelieferten Designs.

Dabei beauftragt Codex die Rolle `website` als eigenen Arbeitsagenten. Dieser verwendet dieselben Skills und erbt Modell und Berechtigungen. Das ist eine Alternative zum Einstiegsskill; nicht beides unnötig parallel starten.

Einzelne Skills lassen sich ausdrücklich nennen:

| Beispielauftrag | Wirkung |
| --- | --- |
| `Nutze $website-start und bereite dieses Projekt vor.` | Briefing, Designreferenzen und Technik erfassen |
| `Nutze $website-build und ändere den Kontaktbereich gemäß meiner Vorlage.` | Gezielte Umsetzung plus passende Prüfung |
| `Nutze $website-check und prüfe die geänderten Funktionen.` | Prüfumfang wählen und tatsächliche Nachweise liefern |
| `Nutze $website-deploy und veröffentliche auf dem in docs/betrieb.md dokumentierten Ziel.` | Autorisiertes Deployment und Live-Prüfung |
| `Nutze $website-handover und dokumentiere den Stand für einen anderen Bearbeiter.` | Betriebsunterlagen, Grenzen und Fortsetzung festhalten |

Das `$...` gehört in die Nachricht an Codex, nicht ins Terminal. Codex CLI/IDE kann Skills über `$` beziehungsweise `/skills` auswählen; andere Oberflächen können eine abweichende Auswahl anbieten. Bei fehlender Auswahl: „Lies `/Users/ozanel/.agents/skills/website-check/SKILL.md` und führe den Check im geöffneten Projekt aus.“

## Datenzugriff und Tokenverbrauch

```mermaid
flowchart TD
    U["Dein Auftrag im geöffneten Projekt"] --> R["website-agent wählt die benötigte Phase"]
    R --> S["Globale SKILL.md lesen"]
    R --> P["Lokalen Status, Briefing oder Design lesen"]
    S --> A["Umsetzen oder prüfen"]
    P --> A
    A --> C{"Ergebnis korrekt?"}
    C -->|"Nein"| A
    C -->|"Ja"| D["Beauftragtes Deployment oder Übergabe"]
    D --> H["Projektstatus für spätere Fortsetzung speichern"]
    H -->|"Neuer Auftrag"| U
```

Die globale Anleitung beschreibt das Vorgehen. Projektdaten bleiben im jeweiligen Websiteordner: `AGENTS.md`, `docs/briefing.md`, `docs/design/`, `docs/status.md` und `docs/betrieb.md`. Globale Skills enthalten keine festgelegte Kundendomain oder Hostingkennung.

Nur benötigte Anleitungen lesen; Skripte liefern kompakte Ergebnisse. Bereits eingelesener Kontext verschwindet nicht automatisch. Ein frisches Gespräch kann aus dem kurzen Projektstatus fortsetzen. Lokale Skilldateien bedeuten nicht, dass das KI-Modell lokal rechnet.

## Prüfung und Grenzen

Die Paketdateien und das Agenten-TOML werden vor Bereitstellung validiert. Der Installer wird in einem isolierten Benutzerordner getestet, einschließlich Wiederholung, Konflikterkennung und Aktualisierung mit Sicherung. Eine globale Installation kann erst anschließend am tatsächlichen Benutzerordner nachgewiesen werden.

Der statische Dateicheck verwendet keine Netzwerkzugriffe. Browserdarstellung, JavaScript, dynamische Serverrouten und echte Formularzustellung benötigen passende zusätzliche Prüfungen. Veröffentlichung erfolgt nur im Umfang des konkreten Auftrags.

## Offizielle Referenzen

- [Lokale Skills und Aufruf](https://learn.chatgpt.com/docs/build-skills)
- [Benutzerdefinierte Codex-Agenten](https://learn.chatgpt.com/docs/agent-configuration/subagents)
