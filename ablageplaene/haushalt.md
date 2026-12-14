# Ablageplan für den Haushalt

Aus Kapitel 10 „Dein Ablageplan“. Der Plan passt für Familien, Paare und Einzelpersonen. Übernimm ihn als Startpunkt und streiche, was du nicht brauchst. Kapitel 24 baut daraus ein komplettes Familienarchiv.

Dieselben Angaben liegen als CSV-Dateien daneben (Trennzeichen Semikolon, UTF-8), damit du sie in einer Tabellenkalkulation weiterbearbeiten kannst: `haushalt-dokumenttypen.csv`, `haushalt-tags.csv`, `haushalt-zusatzfelder.csv`, `haushalt-ansichten.csv`.

## Dokumenttypen

| Typ | Typische Beispiele |
|---|---|
| Rechnung | Strom, Handwerker, Arzt, Internet |
| Vertrag | Miete, Handy, Versicherungspolice |
| Bescheid | Steuer, Krankenkasse, Behörde |
| Kontoauszug | Bank, Kreditkarte |
| Lohnabrechnung | Gehalt, Lohnsteuerbescheinigung |
| Kaufbeleg | Kassenbon, Garantiebeleg |
| Urkunde | Geburt, Heirat, Zeugnis |
| Bestätigung | Spende, Termin, Kündigung |
| Brief | alles andere mit Absender |

## Tags

| Tag | Wofür |
|---|---|
| Posteingang | Posteingangs-Tag, Arbeitsliste |
| Haus & Wohnung | Miete, Nebenkosten, Handwerker, Strom |
| Auto | Werkstatt, Versicherung, Kfz-Steuer |
| Gesundheit | Arzt, Krankenkasse, Apotheke |
| Versicherung | alle Policen und Beitragsrechnungen |
| Steuer | was in die Steuererklärung gehört |
| Kinder | Schule, Kita, Kindergeld |
| Arbeit | Arbeitsvertrag, Zeugnisse, Weiterbildung |

Beim Tag „Posteingang“ setzt du den Haken `Posteingangs-Tag` und stellst den `Zuweisungsalgorithmus` auf `Keiner`.

## Zusatzfelder

| Feld | Datentyp |
|---|---|
| Betrag | Währung |
| Garantie bis | Datum |
| Vertragsende | Datum |
| Aufbewahren bis | Datum |

Den Datentyp eines Zusatzfelds kannst du nach dem Anlegen nicht mehr ändern.

## Gespeicherte Ansichten

| Ansicht | Filter |
|---|---|
| Posteingang | Tag ist Posteingang |
| Steuer im laufenden Jahr | Tag Steuer plus Datumsfilter |
| Garantie läuft ab | Zusatzfeld Garantie bis |
| Verträge | Dokumenttyp Vertrag |
