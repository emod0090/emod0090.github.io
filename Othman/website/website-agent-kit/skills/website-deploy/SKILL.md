---
name: website-deploy
description: "Geprüfte Websites auf dem dokumentierten Vorschau- oder Produktionsziel veröffentlichen und live kontrollieren. Bei beauftragtem Deployment verwenden; Provider, Projekt und Befehle aus dem aktiven Projekt bestimmen."
---

# Website veröffentlichen

1. Auftrag, bestehende Autorisierung, Projektstatus, Prüfergebnisse und `docs/betrieb.md` oder die tatsächliche Betriebsdokumentation lesen. Zwischen lokaler Vorschau, gehosteter Vorschau, gespeichertem Stand und Produktion unterscheiden. Bereits erteilte Freigaben nicht wiederholen.
2. Zielprovider, Konto/Projekt, Ausgabeverzeichnis, Build- und Deployment-Befehle an der vorhandenen Konfiguration verifizieren. Keinen Kunden, Hostinganbieter oder Cloud-Account aus diesem Skill voraussetzen. Befehle nicht aus einem anderen Projekt übernehmen.
3. Für eine Veröffentlichung erforderliche Prüfungen und Build ausführen. Bei reinem HTML/CSS keinen unnötigen Build einführen. Letzten funktionierenden Release-/Quellstand und verfügbare Wiederherstellung vor einer Produktionsänderung feststellen.
4. Dokumentierten Deploymentweg mit eindeutigem Ziel verwenden. Zugangsdaten über die vorhandene sichere Verwaltung nutzen; nicht in Quellcode, Protokolle oder Übergabedateien schreiben. Bei unklarem Deploymentstatus zuerst diesen klären, bevor erneut veröffentlicht wird.
5. Bestätigtes Deployment und tatsächlich ausgelieferte URL prüfen: geänderte Seiten, Assets, Navigation und relevante Funktionen. Bei einem Defekt die vom Auftrag gedeckte Korrektur oder passende Wiederherstellung vornehmen. Fehlenden Live-Zugriff als Grenze festhalten.
6. URL, Zeitpunkt, Release-/Quellstand und Prüfnachweise im Projektstatus dokumentieren. Bei einer Blockade konkrete Ursache und vollständig vorbereiteten nächsten Schritt angeben.

Ergebnis: beauftragtes Ziel erreicht und im angegebenen Umfang nachweislich geprüft; kein pauschales „online und funktionsfähig“ allein aufgrund eines erfolgreichen Uploads.
