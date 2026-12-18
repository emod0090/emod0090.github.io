# Phase 3 – Prüfung und Korrektur

1. Aus Auftrag und Änderungen den Prüfumfang ableiten. Bei kleinen Änderungen betroffene Bereiche prüfen; vor vollständiger Übergabe die vereinbarten Abnahmekriterien abdecken.
2. Für statische Websites den vorhandenen Dateicheck verwenden. Im Othman-Projekt: `python3 scripts/check_site.py --base-url https://othman-gebaeudereinigung.de --json docs/pruefbericht.json`. Nur Bericht und Fehlerdetails lesen, statt alle Dateien erneut einzulesen.
3. Bei Darstellungs- oder Interaktionsänderungen Browserprüfung durchführen: relevante Smartphone- und Desktopbreiten, Überläufe, Navigation, Fokus, Pflichtfelder und Rückmeldungen. Mit dem gelieferten Design vergleichen.
4. Externe Dienste getrennt bewerten. Formularzustellung benötigt einen zulässigen Testempfänger und tatsächlichen Zustellnachweis; eine vorhandene Danke-Seite reicht nicht aus. Keine unaufgeforderten Kundenanfragen senden.
5. Fehler beheben und betroffene Prüfungen wiederholen. Warnungen bewerten. Nicht ausführbare Prüfungen mit konkretem Grund dokumentieren; weder bestanden noch fehlgeschlagen vortäuschen.
6. In `docs/pruefung.md` Prüfung, Ergebnis, Nachweis und Grenzen festhalten. Aktuellen Stand in `docs/status.md` aktualisieren.

**Fertig, wenn:** Keine ungeklärten kritischen Fehler bestehen und der Umfang der tatsächlich ausgeführten Prüfungen nachvollziehbar ist. Nicht erfüllte Abnahmekriterien offen markieren.

**Grenzen des Skripts:** Kein vollständiger HTML/CSS-Validator, kein Browser, kein Sicherheits- oder Rechtsaudit, kein Test externer Dienste. Dynamische Routen und serverseitige Weiterleitungen müssen gesondert geprüft werden.
