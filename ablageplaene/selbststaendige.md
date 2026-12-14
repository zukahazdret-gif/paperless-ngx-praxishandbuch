# Ablageplan für Selbstständige

Aus Kapitel 10 „Dein Ablageplan“. Der Plan trennt Eingang und Ausgang sauber und setzt auf Zusatzfelder für Beträge und Zahlungen. Kapitel 25 zeigt ihn zusammen mit E-Mail-Abruf und Export für die Steuerberatung.

Dieselben Angaben liegen als CSV-Dateien daneben (Trennzeichen Semikolon, UTF-8): `selbststaendige-dokumenttypen.csv`, `selbststaendige-tags.csv`, `selbststaendige-zusatzfelder.csv`, `selbststaendige-ansichten.csv`.

## Dokumenttypen

| Typ | Typische Beispiele |
|---|---|
| Eingangsrechnung | Lieferanten, Software, Telefon |
| Ausgangsrechnung | eigene Rechnungen an Kunden |
| Gutschrift | Erstattungen, Stornos |
| Angebot | eigene und fremde Angebote |
| Vertrag | Kunden, Miete, Leasing |
| Bescheid | Finanzamt, Sozialversicherung |
| Kontoauszug | Geschäftskonto |
| Beleg | Quittung, Tankbeleg, Bewirtung |
| Korrespondenz | Briefe ohne Zahlungsbezug |

## Tags

Posteingang, Betrieb, Privat, Fahrzeug, Büro, Reise, Steuerberatung.

Die beiden Tags „Betrieb“ und „Privat“ brauchst du nur, wenn du beides im selben Archiv führst. Weitere Kostenarten gehören nicht hierher, die bucht deine Buchhaltung.

## Zusatzfelder

| Feld | Datentyp | Zweck |
|---|---|---|
| Betrag | Währung | Bruttobetrag mit Währung |
| Fällig am | Datum | Zahlungsfrist |
| Zahlungsstatus | Auswählen | offen, bezahlt, strittig |
| Rechnungsnummer | Text | Abgleich mit der Buchhaltung |

## Gespeicherte Ansichten

| Ansicht | Filter |
|---|---|
| Posteingang | Tag ist Posteingang |
| Offene Eingangsrechnungen | Dokumenttyp Eingangsrechnung plus Zahlungsstatus offen |
| Belege des laufenden Monats | für die Steuerberatung |
| Ausgangsrechnungen offen | Dokumenttyp Ausgangsrechnung plus Zahlungsstatus offen |

Im Test gab ein Arbeitsablauf jeder neuen Rechnung automatisch den Zahlungsstatus „offen“ und den Speicherpfad „Rechnungen“ (Kapitel 13).
