# Website-Erstellung – Ablauf und Dateizugriff

## Wie die Arbeit läuft

Ein verantwortlicher Agent wählt anhand deines Auftrags die benötigte Phase. Die fünf Anleitungen sind Dateien im Projekt und werden erst bei Bedarf gelesen. Es startet dadurch kein zusätzlicher Agent und keine Hintergrundautomation.

```mermaid
flowchart TD
    U["Du: Auftrag und Design"] --> E["Agent liest AGENTS.md und docs/status.md"]
    E --> S["Projektstart: Briefing und Design klären"]
    S --> M["Umsetzung: Website erstellen oder anpassen"]
    M --> P{"Prüfung bestanden?"}
    P -->|"Fehler oder Feedback"| M
    P -->|"Ja; Veröffentlichung beauftragt"| D["Deployment und Live-Prüfung"]
    D -->|"Live-Fehler"| M
    D -->|"Erfolgreich"| H["Übergabe und aktuellen Stand speichern"]
    P -->|"Ja; lokale Arbeit beauftragt"| H
```

Bei kleinen Änderungen direkt bei der Umsetzung einsteigen. Schon erledigte, unveränderte Phasen nicht erneut durcharbeiten. Ein vollständiger Auftrag kann mehrere Phasen ohne neue Rückfragen durchlaufen; vorhandene Freigaben gelten weiter.

## Wo liegen die Dateien?

Alle folgenden Pfade beziehen sich auf den geöffneten Ordner `Othman/website/`.

| Pfad | Wer liest ihn wann? | Wer schreibt ihn? |
| --- | --- | --- |
| `AGENTS.md` | Codex berücksichtigt die Projektregeln bei der Arbeit in diesem Ordner | Bei Änderungen am Arbeitsablauf |
| `docs/status.md` | Agent bei Einstieg und Wiederaufnahme | Agent nach erledigten Arbeitsschritten |
| `docs/briefing.md` | Agent bei Projektstart oder neuen Anforderungen | Agent aus deinem Auftrag und bestätigten Entscheidungen |
| `docs/design/README.md` und Referenzen | Agent vor relevanten Gestaltungsänderungen | Du lieferst das Konzept; Agent hält Referenzen und Entscheidungen fest |
| `docs/workflows/01-projektstart.md` | Agent bei Briefing und Einrichtung | Nur bei Verbesserungen des wiederverwendbaren Ablaufs |
| `docs/workflows/02-umsetzung.md` | Agent beim Erstellen oder Anpassen | Nur bei Ablaufänderungen |
| `docs/workflows/03-pruefung.md` | Agent beim Prüfen | Nur bei Ablaufänderungen |
| `docs/workflows/04-deployment.md` | Agent bei Vorschau oder Veröffentlichung | Nur bei Ablaufänderungen |
| `docs/workflows/05-uebergabe.md` | Agent bei Dokumentation oder Übergabe | Nur bei Ablaufänderungen |
| `docs/betrieb.md` | Agent vor Vorschau, Deployment und Betriebsänderungen | Agent bei Änderungen der technischen Einrichtung |
| `public/` | Agent gezielt während Umsetzung und Prüfung; Firebase beim Deployment | Agent bei beauftragten Websiteänderungen |
| `scripts/check_site.py` | Python führt den Prüfbefehl aus; Agent liest den Code nur bei Bedarf | Bei Änderungen an der Prüflogik |
| `docs/pruefbericht.json` | Agent nach dem Dateicheck | Prüfskript auf ausdrücklichen `--json`-Aufruf |
| `docs/pruefung.md` | Agent vor Deployment und Übergabe | Agent aus tatsächlichen Prüfergebnissen |
| `docs/uebergabe.md` | Du, späterer Bearbeiter oder Empfänger | Agent am Ende des Auftrags |

## Wie wird auf die Dateien zugegriffen?

```mermaid
flowchart TD
    A["Auftrag im geöffneten Projekt"] --> B["AGENTS.md: Regeln und Pfad zur passenden Phase"]
    B --> C["Agent liest status.md und eine Phasenanleitung"]
    C --> D{"Was braucht die Phase?"}
    D -->|"Informationen"| I["Gezielt Briefing, Design oder Betrieb lesen"]
    D -->|"Prüfung"| T["Python-Skript ausführen"]
    D -->|"Umsetzung"| W["Betroffene Dateien in public bearbeiten"]
    I --> R["Agent bewertet Ergebnis und aktualisiert status.md"]
    T --> R
    W --> R
    R --> N["Nächster Schritt oder späterer Agent setzt hier fort"]
```

Die Umgebung stellt die Projektanweisung bereit. Die Referenzen werden anschließend durch Dateilesen oder Terminalbefehle geöffnet, etwa `cat docs/workflows/03-pruefung.md`. Ein Link in einer Markdown-Datei lädt seine Zieldatei nicht von selbst. Ein Skript kann ausgeführt werden, ohne seinen gesamten Quelltext an das Modell zu übergeben; nur die Ausgabe muss ausgewertet werden.

## Projektanleitung und persönlicher Skill

Das neue Paket unter `website-agent-kit/` enthält einen nativen Agenten `website`, den Einstiegsskill `website-agent` und fünf Arbeitsskills. `AGENTS.md` verweist auf die gezielt lesbaren Skillquellen. Die älteren Dateien in `docs/workflows/` dienen weiterhin als Erklärung und werden nicht zusätzlich benötigt.

Die globale Einrichtung ist in dieser Sitzung nicht erfolgt, weil die Zielordner schreibgeschützt sind. Der geprüfte Installer `install-website-agent.command` richtet im eigenen Terminal die Skills unter `~/.agents/skills/` und den nativen Agenten unter `~/.codex/agents/website.toml` ein. Vollständige Pfade, konkrete Aufrufe und die Unterscheidung zwischen Startskill und eigener Agentenrolle stehen in `website-agent-kit/README.md`.

Jeder Skill besteht aus einem eigenen Ordner mit `SKILL.md` (Name, Beschreibung, Anleitung), optionalen Skripten und Vorlagen. Projektwerte und Arbeitsstand bleiben hier in `docs/`; gemeinsame Skills enthalten keine Kundendomain oder Hostingkennung. Erst nach Einrichtung und Kontrolle der Erkennung im Client darf ein Skill-Auswahleintrag vorausgesetzt werden.

## Was wird veröffentlicht?

Firebase lädt laut `firebase.json` nur `public/` hoch. `docs/`, `scripts/` und `AGENTS.md` liegen außerhalb davon. Sie dürfen nicht versehentlich in den Webordner kopiert werden. Dieses Einrichten des Ablaufs startet weder Deployment noch Formularversand.

## Beispiele für deine Aufträge

**Neue Website:** „Arbeite nach AGENTS.md. Das Design liegt in docs/design/. Setze das Briefing um, erstelle eine Vorschau und prüfe die Website.“

**Anpassung:** „Ändere die Leistungen auf der Startseite gemäß diesem Text. Prüfe die betroffenen Bereiche und halte den Stand fest.“

**Veröffentlichung:** „Veröffentliche den geprüften Stand auf dem in docs/betrieb.md genannten Firebase-Projekt und kontrolliere die Live-Seite.“

**Weiterbearbeitung:** „Lies AGENTS.md und docs/status.md und fahre mit dem dort genannten nächsten Schritt fort.“

**Übergabe:** „Bereite die Übergabeunterlagen vor und liste offen gebliebene Prüfungen auf.“

## Was spart Tokens?

Kurze Einstiegsdateien, jeweils nur eine benötigte Anleitung, gezielte Quelldateizugriffe und kompakte Skriptausgaben vermeiden unnötigen Kontext. `status.md` enthält einen aktuellen Stand statt des ganzen Chats. Bereits gelesene Inhalte verschwinden nicht automatisch aus dem Kontext; ein frischer Durchlauf mit diesen Dateien kann später sinnvoll sein.

Eine zeitgesteuerte Ausführung oder lokale KI ist damit noch nicht eingerichtet. Der Dateicheck läuft bereits lokal ohne Modellaufruf. Für spätere automatische Abläufe müssen Auslöser, Laufumgebung und Berechtigungen zusätzlich eingerichtet werden.
