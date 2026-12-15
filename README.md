# Begleit-Ablage zu „Paperless-ngx: Das Praxishandbuch“

Diese Ablage gehört zum Buch „Paperless-ngx: Das Praxishandbuch“ von Hazdret Zuka. Sie enthält die Vorlage für die Installation mit Docker Compose, die Python-Skripte aus dem Buch und die Ablagepläne zum Übernehmen. Du musst also nichts abtippen.

Das Buch gibt es als Taschenbuch und als Kindle-Ausgabe bei Amazon:

- Taschenbuch: https://www.amazon.de/dp/B0HW5SPT53
- Kindle: https://www.amazon.de/dp/B0HTK9WLRL

## Stand

Stand der Ablage ist der **14. Dezember 2026**. Geprüft wurde auf einem Windows-11-Rechner mit Docker Desktop und WSL2:

| Programm | Version | Kapitel |
|---|---|---|
| Paperless-ngx | 3.6.0 (API-Version 10) | alle |
| Docker Desktop | 4.101.0, Engine 29.10.1 | 4 und 5 |
| PostgreSQL | 18 | 5 |
| Valkey | 9 | 5 |
| Gotenberg | 8.38 | 5 |
| Apache Tika | 3.3.1.0 | 5 |

**Bei Abweichungen zwischen Buch und Ablage gilt die Ablage als aktueller.** Was sich seit dem Druck geändert hat, steht im [CHANGELOG.md](CHANGELOG.md).

## Aufbau

```text
README.md                           Einstieg und Wegweiser (diese Datei)
CHANGELOG.md                        Änderungen seit dem Druck
LICENSE                             MIT-Lizenz für die Dateien dieser Ablage
kapitel-05-installation/            docker-compose.yml, docker-compose.env, .env
kapitel-13-workflows/               webhook_empfaenger.py
kapitel-22-api/                     api_beispiel.py
kapitel-25-projekt-selbststaendig/  belege_export.py
ablageplaene/                       Pläne aus Kapitel 10 und 26, Markdown und CSV
```

## Wegweiser

| Kapitel | Ordner | Dateien |
|---|---|---|
| 5 Installation unter Windows | `kapitel-05-installation` | `docker-compose.yml`, `docker-compose.env`, `.env` |
| 10 Dein Ablageplan | `ablageplaene` | `haushalt.md`, `selbststaendige.md` und je vier CSV-Dateien |
| 13 Arbeitsabläufe | `kapitel-13-workflows` | `webhook_empfaenger.py` (Test-Empfänger für Webhooks) |
| 22 Die API | `kapitel-22-api` | `api_beispiel.py` |
| 25 Projekt Selbstständige | `kapitel-25-projekt-selbststaendig` | `belege_export.py` |
| 26 Projekt Verein und Büro | `ablageplaene` | `buero.md`, `buero-bereiche.csv` |

Die übrigen Kapitel arbeiten in der Oberfläche oder mit einzelnen Befehlen, die im Buch stehen. Eine Sammlung der Befehle und Variablen enthält Anhang A des Buches.

## Kapitel 5: Installation mit der Vorlage

Die drei Dateien in `kapitel-05-installation` sind die offiziellen Compose-Vorlagen von Paperless-ngx in der Variante mit PostgreSQL, Tika und Gotenberg (`docker-compose.postgres-tika.yml`, gespeichert als `docker-compose.yml`). Sie sind so angepasst wie im Buch:

- **Port 8010:** Paperless-ngx ist unter `http://localhost:8010` erreichbar.
- **`docker-compose.env`:** Zeitzone `Europe/Zurich`, OCR-Sprache `deu+eng`, Polling für den Importordner und die Einstellungen aus späteren Kapiteln. Ein Kommentar über jeder Zeile nennt das Kapitel. Die KI aus Kapitel 21 ist auskommentiert.
- **`.env`:** nur der Projektname `COMPOSE_PROJECT_NAME=paperless`. Die Datei enthält nichts Geheimes.

Unter Windows in PowerShell, im Ordner dieser Ablage:

```powershell
mkdir C:\paperless
Copy-Item kapitel-05-installation\docker-compose.*, `
  kapitel-05-installation\.env C:\paperless\
cd C:\paperless
mkdir consume, export
python -c "import secrets; print(secrets.token_urlsafe(64))"
notepad docker-compose.env
docker compose pull
docker compose up -d
docker compose exec webserver createsuperuser
```

Unter macOS und Linux:

```bash
mkdir -p ~/paperless
cp kapitel-05-installation/docker-compose.* kapitel-05-installation/.env ~/paperless/
cd ~/paperless
mkdir consume export
python3 -c "import secrets; print(secrets.token_urlsafe(64))"
nano docker-compose.env
docker compose pull
docker compose up -d
docker compose exec webserver createsuperuser
```

**Wichtig:** Ersetze in `docker-compose.env` den Platzhalter `dein-zufallswert` hinter `PAPERLESS_SECRET_KEY=` durch die Zeichenkette, die der `python`-Befehl ausgibt. Ohne Python erzeugst du den Wert mit den PowerShell-Zeilen aus Kapitel 5. Unter Linux und auf einem NAS ergänzt du außerdem `USERMAP_UID` und `USERMAP_GID` wie in Kapitel 6 und brauchst die Polling-Zeile meist nicht.

Weitere Hinweise:

- **Der geheime Schlüssel** gehört nicht in E-Mails, Foren, Screenshots oder ein Repository. Sobald du ihn eingetragen hast, ist deine `docker-compose.env` ein Geheimnis. Lade sie nie hoch.
- **Das Kennwort der Datenbank** steht in der Vorlage wie im offiziellen Original auf `paperless`. Die Datenbank ist nur im internen Docker-Netz `backend` erreichbar, nicht von außen. Willst du es ändern, setze denselben neuen Wert bei `POSTGRES_PASSWORD` im Dienst `db` und als `PAPERLESS_DBPASS` im Dienst `webserver`, und zwar vor dem ersten Start. Diesen Weg haben wir nicht getestet.
- **Die Image-Version:** Das Image von Paperless-ngx steht in der Vorlage auf `latest`. Im Test war das Version 3.6.0. Holst du die Vorlage später, können neuere Images kommen.

## Die Skripte

Die Skripte brauchen Python 3 und das Paket `requests`:

```powershell
pip install requests
```

Das API-Token findest du in Paperless-ngx unter deinem Benutzernamen oben rechts, **Mein Profil**, Feld **API-Authentifizierungstoken**. Es gehört nur in eine Umgebungsvariable, nie in ein Skript. Läuft Paperless-ngx nicht unter `http://localhost:8010`, setzt du zusätzlich `PAPERLESS_URL`.

### Kapitel 22: api_beispiel.py

Lädt ein PDF hoch, wartet auf die Verarbeitung, setzt das Zusatzfeld „Betrag“ und lädt das Dokument wieder herunter. Das Zusatzfeld „Betrag“ vom Typ Währung muss es geben (Kapitel 10).

```powershell
cd kapitel-22-api
$env:PAPERLESS_TOKEN = "hier-dein-token"
python api_beispiel.py rechnung.pdf EUR177.31
```

```bash
cd kapitel-22-api
export PAPERLESS_TOKEN="hier-dein-token"
python3 api_beispiel.py rechnung.pdf EUR177.31
```

Das Buch druckt das Skript leicht gekürzt ab, hier liegt die ganze getestete Fassung.

### Kapitel 25: belege_export.py

Holt alle Belege eines Dokumenttyps aus einem Zeitraum als PDF und schreibt eine Liste `liste.csv` für die Steuerberatung. Die Nummer des Dokumenttyps (hier `1`) liest du wie in Kapitel 25 beschrieben aus der Adresszeile ab.

```powershell
cd kapitel-25-projekt-selbststaendig
$env:PAPERLESS_TOKEN = "hier-dein-token"
python -X utf8 belege_export.py 2026-11-01 2026-11-30 `
  1 Belege-2026-11
```

```bash
cd kapitel-25-projekt-selbststaendig
export PAPERLESS_TOKEN="hier-dein-token"
python3 belege_export.py 2026-11-01 2026-11-30 1 Belege-2026-11
```

### Kapitel 13: webhook_empfaenger.py

Ein kleiner Empfänger für Webhooks zum Ausprobieren. Er lauscht auf `127.0.0.1:8099`, zeigt jede Nachricht an und schreibt sie in `webhook_eingang.log`. Er braucht nur die Standardbibliothek.

```powershell
cd kapitel-13-workflows
python -I webhook_empfaenger.py
```

In der Webhook-Aktion des Arbeitsablaufs trägst du als Adresse `http://host.docker.internal:8099/paperless` ein. Aus dem Container heraus wäre `localhost` der Container selbst. Beende den Empfänger nach dem Test und schalte den Ablauf aus, sonst versucht Paperless-ngx bei jedem neuen Dokument erneut zuzustellen.

## Ablagepläne

Im Ordner `ablageplaene` liegen die beiden fertigen Pläne aus Kapitel 10, für den Haushalt und für Selbstständige, und die Bereiche mit Rechten für ein kleines Büro aus Kapitel 26. Jeder Plan steht als Markdown-Datei zum Lesen und als CSV-Dateien zum Weiterbearbeiten in einer Tabellenkalkulation bereit (Trennzeichen Semikolon, UTF-8). Es sind Startpunkte, keine Vorschrift. Die Merkmale legst du in Paperless-ngx unter `Verwaltung` und `Attribute` an, in der Reihenfolge aus Kapitel 10: Posteingangs-Tag, Dokumenttypen, Tags, Zusatzfelder. Korrespondenten entstehen mit den ersten Dokumenten.

## Geheimnisse

In dieser Ablage stehen keine Tokens, Kennwörter oder echten Schlüssel. Der geheime Schlüssel in `docker-compose.env` ist ein Platzhalter, die Skripte lesen das Token aus der Umgebungsvariablen `PAPERLESS_TOKEN`. Die `.gitignore` schließt Daten einer laufenden Installation, Ausgaben der Skripte und Logs aus.

## Keine Gewähr

Die Vorlagen und Skripte sind Beispiele aus dem Buch. Sie wurden auf einem Rechner mit Paperless-ngx 3.6.0 geprüft. Neuere Versionen können sich anders verhalten. Die Nutzung erfolgt auf eigenes Risiko, es gibt keine Gewähr für Richtigkeit, Vollständigkeit oder Eignung für einen bestimmten Zweck. Bewahre Originale auf, bis deine Sicherung erprobt ist (Kapitel 17). Die Hinweise zu Aufbewahrungsfristen und Recht im Buch sind keine Rechts- oder Steuerberatung.

## Fehler melden

Hast du einen Fehler gefunden oder läuft etwas mit einer neueren Version nicht mehr? Öffne bitte ein Issue in diesem Repository und nenne:

- **Wo:** Kapitel und Abschnitt oder den Pfad der Datei.
- **Was:** was du erwartet hast und was passiert ist, mit der Fehlermeldung.
- **Womit:** dein Betriebssystem, deine Version von Paperless-ngx und von Docker.

## Eine Bitte

Wenn dir das Buch geholfen hat, schreib ein paar Sätze als Bewertung bei Amazon. Das Buch erscheint im Selbstverlag, ob andere es finden, hängt vor allem an diesen Bewertungen.

- Bewertung zum Taschenbuch: https://www.amazon.de/review/create-review?asin=B0HW5SPT53
- Bewertung zur Kindle-Ausgabe: https://www.amazon.de/review/create-review?asin=B0HTK9WLRL

Fehler im Buch meldest du am besten als Issue, siehe oben. Dort werden sie korrigiert und im Changelog vermerkt.

## Lizenzen

Skripte und Ablagepläne in dieser Ablage stehen unter der [MIT-Lizenz](LICENSE). Die Texte des Buches sind davon nicht erfasst und bleiben urheberrechtlich geschützt.

Die Dateien in `kapitel-05-installation` sind aus den offiziellen Compose-Vorlagen im Repository `paperless-ngx/paperless-ngx` (Ordner `docker/compose`) abgeleitet. Für sie und für Paperless-ngx selbst gilt die Lizenz des Projekts, die GNU General Public License Version 3 (GPL-3.0). Für die Docker-Images von PostgreSQL, Valkey, Gotenberg und Apache Tika gelten deren eigene Lizenzen.
