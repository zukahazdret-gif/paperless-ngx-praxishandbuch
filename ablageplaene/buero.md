# Bereiche und Rechte für Verein und kleines Büro

Aus Kapitel 26 „Projekt: Das Vereins- oder Büroarchiv“, am Beispiel einer Praxis mit Leitung, Empfang und Team. Im Büro bilden Tags die Bereiche ab. Wer welche Dokumente sieht, regeln aber Benutzer, Gruppen, Eigentümer und Arbeitsabläufe, nicht die Tags (Kapitel 16).

Dieselben Angaben liegen als `buero-bereiche.csv` daneben.

## Bereiche

| Bereich | Beispiele | Wer bearbeitet | Wer sieht |
|---|---|---|---|
| Verwaltung | Rechnungen, Verträge, Behörden | Empfang, Leitung | Empfang, Leitung |
| Praxis | Hygieneplan, Geräte, Schulungen | Empfang, Leitung | alle |
| Personal | Arbeitsverträge, Lohnabrechnungen | nur Leitung | nur Leitung |

## Arbeitsabläufe für die Rechte

Auslöser „Verarbeitung gestartet“ mit der Quelle Importordner, Aktion Zuordnung:

| Ablauf | Pfad filtern | Eigentümer | Weitere Rechte |
|---|---|---|---|
| Bereich Personal | `*/Personal/*` | dkeller | keine |
| Bereich Verwaltung | `*/Verwaltung/*` | dkeller | Bearbeiten: Empfang |
| Bereich Praxis | `*/Praxis/*` | dkeller | Bearbeiten: Empfang, Anzeigen: Team |

`dkeller` ist im Buch das Konto des Inhabers in der Gruppe Leitung. Setze dein eigenes Konto ein.
