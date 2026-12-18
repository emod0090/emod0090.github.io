# Prüfstand – Einrichtung des Website-Workflows

Stand: 24.11.2026. Diese Ergebnisse betreffen den lokalen Quellstand und das neue Prüfskript.

| Prüfung | Ergebnis | Nachweis / Grenze |
| --- | --- | --- |
| Lokale HTML-/CSS-Verweise | Bestanden: 4 HTML-Seiten, 1 CSS-Datei, 29 lokale Verweise, 0 Fehler | `docs/pruefbericht.json` |
| Formular im Quellcode | 1 Hinweis: externe Zustellung nicht geprüft | Der lokale Check führt keine Netzwerkaufrufe aus |
| Gültige relative/absolute Links, Anker und URL-kodierte Dateien | Bestanden | Temporäres Prüfszenario mit bekannter Dateistruktur |
| Absichtlich fehlendes Ziel, falscher Anker und doppelte ID | Alle drei Fehler erkannt | Temporäres Prüfszenario |
| CSS-Verweise und Kommentarfilter | Fehlendes Asset erkannt; Verweis in Kommentar ignoriert | Temporäres Prüfszenario |
| Externe Ziele und HTML-base-Pfad | Externe Domain als ungeprüft erfasst; relativer Basispfad korrekt aufgelöst | Temporäre Prüfszenarien |
| Kommandozeile und JSON-Bericht | Erfolgscode 0; Fehlercode 1; Bericht lesbar | Skript tatsächlich als Prozess ausgeführt |
| Bericht im Webordner / ungültige Basisdomain | Mit Fehlercode 2 zurückgewiesen | Keine interne Berichtsdatei im Webordner angelegt |
| Smartphone-/Desktopdarstellung | Nicht durchgeführt | Websitegestaltung in diesem Auftrag nicht verändert |
| Echte Formularzustellung | Nicht durchgeführt | Kein Testversand Teil dieses Auftrags |
| Firebase-Deployment und Live-Prüfung | Nicht durchgeführt | Nur Workflow eingerichtet |

Die acht Skript-Prüfszenarien wurden in einem temporären Verzeichnis ausgeführt. Die bestehende Website und ihre Konfiguration wurden nicht verändert. Der Dateicheck ist ein begrenzter statischer Test und kein Nachweis für vollständige Funktionsfähigkeit, Rechtskonformität oder Sicherheit.

## Gemeinsamer Website-Agent

| Prüfung | Ergebnis / Grenze |
| --- | --- |
| Sechs Skill-Dateien und UI-Metadaten | Skill-Validator erfolgreich; Namen, Beschreibungen und Beispielaufrufe geprüft |
| Nativer Agent `website` | TOML mit `name`, `description`, `developer_instructions` erfolgreich geparst; Modellwahl und Rechte nicht überschrieben |
| Paketintegrität | 18 Dateien gegen SHA-256-Manifest geprüft |
| Installer | Isolierte Erstinstallation und Verifikation erfolgreich; Wiederholung schreibt identische Dateien nicht erneut |
| Schutz bestehender Dateien | Abweichung stoppt vor der Installation; bewusste Aktualisierung sichert den vorherigen Inhalt |
| Portabilität | Installierter Dateicheck außerhalb des Quellprojekts erfolgreich ausgeführt |
| Finder-Starter | Shellsyntax und tatsächlicher Dry-run erfolgreich |
| Globale Installation | Noch nicht erfolgt; Schreibzugriff auf den Zielordner durch die Sandbox blockiert |
| Erkennung der nativen Rolle in Codex | Erst nach globaler Einrichtung im jeweiligen Client überprüfbar; TOML-Validierung allein ist kein Laufzeitnachweis |
| Unabhängiger Workflow-Durchlauf | Separater Agent nutzte die Skillquellen für eine fiktive Physiotherapieseite; Umsetzung, Projektunterlagen, Dateicheck (0 Fehler/Warnungen) und Fortsetzungsstatus erstellt |
| Browser im Testprojekt | Vorhandener Firefox: Desktop und 412 × 915 CSS-Pixel, Kontaktsprung kontrolliert; lokaler HTTP-Server durch Sandbox blockiert, direkter Dateiabruf verwendet |

Der Workflow-Test lief isoliert unter `/tmp/lindenhof-website-3KNF2v`; dessen Dateien sind temporäre Testartefakte. Die Quelle wurde vorgegeben, ohne erwartete Lösung oder Fehlerdiagnose. Prüfbericht, Status und Übergabe wurden anschließend gelesen. Dieser Test belegt die Nutzung der Skillquellen, nicht die noch ausstehende globale Registrierung oder eine Prüfung der Othman-Live-Seite.
