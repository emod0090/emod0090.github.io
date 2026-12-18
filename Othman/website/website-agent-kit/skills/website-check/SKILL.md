---
name: website-check
description: "Websiteänderungen auf Funktionen, responsive Darstellung und relevante technische Fehler prüfen. Nach Änderungen, vor Veröffentlichung oder bei einem ausdrücklichen Websitecheck verwenden; statische Skriptprüfungen von Browser- und Live-Nachweisen unterscheiden."
---

# Website prüfen

1. Prüfumfang aus Auftrag und Änderungen ableiten. Vorhandene Prüfwerkzeuge und Projektbefehle verwenden. Bei kleinen Änderungen betroffene Funktionen prüfen; bei vollständiger Übergabe die vereinbarten Abnahmekriterien abdecken.
2. Für statisches HTML/CSS bei Bedarf das mitgelieferte Skript ausführen: `python3 <dieser-skillordner>/scripts/check_site.py --public <webordner> --base-url <website-ursprung> --json <interner-bericht.json>`. Relative Web- und Berichtspfade beziehen sich auf das Arbeitsverzeichnis; die Basis-URL aus dem Projekt lesen. Das Skript verwendet die Python-Standardbibliothek und führt keine Netzwerkzugriffe aus.
3. Nur für ein nachgewiesenes statisches Ausgabeverzeichnis dieses Skript einsetzen. Bei Framework-Routen, SSR, Backend-Logik und serverseitigen Weiterleitungen die projektspezifischen Build-, Laufzeit- und Integrationstests verwenden. Statische Fehlermeldungen nicht als Beweis für defekte dynamische Routen behandeln.
4. Bei Darstellungs- und Interaktionsänderungen im verfügbaren Browser relevante Smartphone-/Desktopbreiten, Navigation, Überläufe, Fokus, Pflichtfelder und Rückmeldungen prüfen. Das Ergebnis mit den gelieferten Designreferenzen vergleichen. Fehlenden Browserzugriff ausdrücklich als Prüflücke benennen.
5. Externe Dienste und Formularzustellung gesondert testen, sofern vom Auftrag umfasst und mit geeignetem Testziel. Eine Danke-Seite beweist keine Zustellung. Keine unaufgeforderten Nachrichten an Kunden erzeugen.
6. Fehler beheben, relevante Prüfungen wiederholen und Warnungen bewerten. `docs/pruefung.md` oder vorhandenen Prüfbericht mit Prüfung, Ergebnis, Nachweis und Grenzen aktualisieren; Status knapp halten.

Das Skript findet lokale Verweise, fehlende Anker und einige Metadatenprobleme. Exitcodes: 0 ohne gefundene Fehler (Warnungen möglich), 1 bei Prüffehlern, 2 bei unbrauchbarem Aufruf. Es ersetzt weder Browser-/JavaScript-Tests noch Sicherheits- oder Rechtsprüfungen.
