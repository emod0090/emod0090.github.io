# Betrieb und Deployment – Othman

## Verifizierte lokale Konfiguration

| Einstellung | Quelle / Wert |
| --- | --- |
| Webdateien | `firebase.json` → `hosting.public`: `public` |
| Firebase-Projekt | `.firebaserc` → `projects.default`: `othman-2596c` |
| Live-Domain im Quellcode | `https://othman-gebaeudereinigung.de/` |
| Build | Kein Build-Schritt; statische Dateien werden direkt bereitgestellt |
| Formular | Web3Forms; Konfiguration in `public/index.html` |
| Interne Unterlagen | `AGENTS.md`, `docs/`, `scripts/`; außerhalb des Hosting-Verzeichnisses |

Alle Befehle aus dem Website-Projektordner ausführen. Keine automatischen Installationen oder Frameworkwechsel voraussetzen.

## Lokale Prüfung

```sh
python3 scripts/check_site.py --base-url https://othman-gebaeudereinigung.de --json docs/pruefbericht.json
```

Der Check verwendet die Python-Standardbibliothek, liest lokale HTML/CSS-Dateien und schreibt auf Wunsch einen JSON-Bericht. Er sendet keine Anfragen. Exitcode 0 bedeutet keine gefundenen Fehler; Warnungen bleiben möglich. Exitcode 1 bedeutet Prüffehler, 2 einen ungültigen Aufruf oder eine unbrauchbare Eingabe.

## Lokale Vorschau

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

Vorschau: http://127.0.0.1:8000/. Mit Strg+C beenden. Dieser Server führt kein Deployment aus. Ein echtes Absenden des vorhandenen Formulars verwendet allerdings den externen Formulardienst; für einen Funktionstest Testziel und Umfang vorher aus dem Auftrag klären.

## Firebase-Vorschau bei entsprechendem Auftrag

```sh
firebase hosting:channel:deploy workflow-review --expires 7d --project othman-2596c
```

Das erstellt oder aktualisiert einen gehosteten Vorschaukanal. Voraussetzung: funktionierende Firebase-Anmeldung und Projektzugriff. Die von Firebase zurückgegebene Vorschau-URL prüfen; keine URL erfinden. Die bestehende absolute Formularweiterleitung führt weiterhin zur Live-Domain, deshalb Vorschautests entsprechend bewerten.

## Produktion bei beauftragter Veröffentlichung

```sh
firebase deploy --only hosting --project othman-2596c
```

Vorher lokalen Check und die zur Änderung passenden Browserprüfungen abschließen. Vorhandene Autorisierung berücksichtigen und nicht erneut erfragen. Dieser Dokumentationsschritt ist keine Veröffentlichungsfreigabe.

Anschließend Live-Seiten, ausgelieferte Assets, Navigation und geänderte Funktionen prüfen. Geprüfte URL, Zeitpunkt und Release-Kennung in `docs/status.md` festhalten. Ohne Live-Zugriff nur das bestätigte Deployment und die verbleibende Prüflücke berichten.

## Rückkehr zur vorherigen Version

Vor einer Veröffentlichung die letzte funktionierende Firebase-Hosting-Version und den zugehörigen Quellstand identifizieren. Bei einer fehlerhaften Veröffentlichung die passende vorherige Version in der Firebase-Hosting-Veröffentlichungshistorie wiederherstellen und erneut prüfen. Vorhandene, autorisierte Fehlerbehebung ausführen; keine fremden Änderungen überschreiben.

## Übergabe

Hosting-/Domaininhaber, DNS-Verwaltung, Formularziel und Pflegeverantwortung müssen für den Empfänger feststehen. Private Zugangsdaten über die vereinbarte sichere Verwaltung übergeben; in diesen Unterlagen nur Ablageort und Verantwortliche beschreiben.
