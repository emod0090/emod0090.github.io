---
name: website-start
description: "Website-Projekt aus Briefing und geliefertem Design vorbereiten. Bei neuen Websites, fehlenden Projektangaben oder wesentlichen Anforderungsänderungen verwenden; kleine bestehende Änderungen direkt umsetzen."
---

# Website-Projektstart

1. Aktiven Projektordner, Projektanweisungen, vorhandenen Arbeitsstand und Technik ermitteln. Vorhandene Inhalte und Konfiguration gezielt lesen; keine vollständigen Verzeichnisbäume als Modellkontext laden.
2. Ziel, Seiten, Funktionen, Inhalte, Designreferenzen und Abnahmekriterien aus dem Auftrag erfassen. Fehlende blockierende Angaben gebündelt klären und unabhängige Arbeit fortsetzen. Reversible Annahmen kenntlich machen.
3. Das gelieferte Design als maßgeblich behandeln. Kundendaten, Rechtstexte, Referenzen und Leistungsversprechen nicht erfinden. Bestehende Technik beibehalten, solange keine Umstellung beauftragt oder technisch erforderlich ist.
4. Projektwerte lokal dokumentieren: Anforderungen in `docs/briefing.md`, Designreferenzen in `docs/design/README.md`, technische Befehle und Hostingziel in `docs/betrieb.md`, aktuellen Stand in `docs/status.md`. Bestehende Konventionen dürfen diese Pfade ersetzen, wenn die tatsächlichen Pfade verlinkt werden.
5. Bei fehlenden Unterlagen die benötigten Vorlagen aus [assets/project-docs](assets/project-docs/) übernehmen und konkretisieren. Bestehende Dateien ergänzen statt überschreiben. Die Vorlagen enthalten absichtlich offene Angaben, keine Konfiguration für einen bestimmten Kunden.
6. Tatsächliches Web-/Build-Ausgabeverzeichnis feststellen. Interne Unterlagen dürfen nicht im öffentlich ausgelieferten Verzeichnis landen. Build-, Prüf- und Deployment-Befehle aus dem Projekt ableiten statt vorsorglich ein Framework oder einen Dienst einzuführen.

Ergebnis: umsetzbares Briefing, verlinktes Design, bekannte technische Ausgangslage und ein konkreter nächster Schritt. Noch nicht bestätigte Daten als offen kennzeichnen.
