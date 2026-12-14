# Changelog

Alle Änderungen an dieser Ablage seit dem Druck des Buches, die neuesten oben, jeweils mit der betroffenen Buchstelle. Das Format lehnt sich an [Keep a Changelog](https://keepachangelog.com/de/) an.

> **Bei Abweichungen zwischen Buch und Ablage gilt die Ablage als aktueller.**

## [1.0.0] 2026-12-14

### Erstausgabe, Stand Paperless-ngx 3.6.0

- `kapitel-05-installation/`: `docker-compose.yml`, `docker-compose.env` und `.env` aus den offiziellen Compose-Vorlagen (Variante mit PostgreSQL, Tika und Gotenberg), mit Port 8010 wie im Buch und den Einstellungen aus Kapitel 5, 8, 11, 13, 15 und 21. Der geheime Schlüssel ist ein Platzhalter.
- `kapitel-13-workflows/webhook_empfaenger.py`: der kleine Empfänger, mit dem der Webhook im Test geprüft wurde. Das Buch beschreibt ihn, druckt ihn aber nicht ab.
- `kapitel-22-api/api_beispiel.py`: das ganze getestete Skript. Das Buch zeigt es leicht gekürzt.
- `kapitel-25-projekt-selbststaendig/belege_export.py`: Zeichen für Zeichen wie im Buch.
- `ablageplaene/`: die Pläne für Haushalt und Selbstständige aus Kapitel 10 und die Bereiche für das Büro aus Kapitel 26, als Markdown und CSV.
- Getestet mit Paperless-ngx 3.6.0 (API-Version 10) unter Docker Desktop mit WSL2 auf Windows 11.

<!--
Vorlage für spätere Einträge:

## [1.0.1] JJJJ-MM-TT

### Geändert
- Kapitel 5, `docker-compose.yml`: neue Image-Version von Gotenberg.

### Hinweis
- Getestet mit Paperless-ngx X.Y.Z.
-->
