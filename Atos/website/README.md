# Athos · HTML/CSS-Template

Öffne diesen Ordner (`Atos/website`) in VS Code. Die Schreibweise des vorhandenen Ordners „Atos“ bleibt erhalten; der Barbershop heißt „Athos“.

## Vorschau

`public/index.html` direkt im Browser öffnen oder in diesem Ordner ausführen:

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Danach http://127.0.0.1:8080 öffnen. In VS Code steht außerdem die Aufgabe **Athos: lokale Vorschau** bereit.

## Bearbeitung

- Seiten: `public/index.html`, `public/ueber-uns.html`, `public/kontakt.html`, `public/impressum.html`, `public/datenschutz.html`.
- Dunkles Hauptthema; helle Schrift, rote Aktionen und goldene Akzente.
- Gestaltung: `public/styles.css`; Farben und Schriften am Dateianfang.
- Medien: `public/assets/` (noch leer; Logo und Fotos folgen).
- Keine Installation, kein Build, kein JavaScript erforderlich.
- Header und Footer sind bewusst einfaches HTML und müssen auf allen fünf Seiten gemeinsam angepasst werden.
- Die Reservierungsansicht zeigt den geplanten Ablauf: Barber wählen, Tag und Uhrzeit wählen, anzahlen oder vollständig bezahlen. `#booking-platform` in `public/kontakt.html` ist der Platzhalter für den offiziellen Embed-Code des Anbieters SimplyBook.me. Aktuell keine Buchung oder Zahlung.

## Interne Dokumentation

[Briefing](docs/briefing.md) · [Design](docs/design/README.md) · [Betrieb](docs/betrieb.md) · [SimplyBook.me](docs/reservierung.md) · [Status](docs/status.md) · [Prüfung](docs/pruefung.md)

`docs/` bleibt lokal und wird durch die projektlokale `.gitignore` vom Commit ausgeschlossen. Nur `public/` ist als späterer Webordner vorgesehen. Die aktiven GitHub-Pages-Einstellungen sind unbekannt; kein Push und kein Deployment durchgeführt. Interne Unterlagen nicht in ein Webpaket aufnehmen. Alle Seiten tragen vorläufig `noindex, nofollow`; das ist kein Zugriffsschutz.
