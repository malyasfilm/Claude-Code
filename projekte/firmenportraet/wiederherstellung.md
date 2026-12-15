# Wiederherstellung der Dateien aus den alten Chats

Stand: 15.12.2026. Die Originaldateien lagen auf dem Rechner des Nutzers
(`C:\Users\crimi\Documents\Claude\projekte\firmenportraet`) und sind im Repo
nie gelandet. Wiederhergestellt wurde, was in den Transkripten der Sitzungen
steht: Schreib- und Änderungsaufrufe der Hauptsitzung sowie Dateiinhalte, die
die Hauptsitzung gelesen hat. Dateien, die nur die Fachrollen (Lena, Anna,
Karim, Viktor) angelegt haben, stehen im Transkript nur als Bericht.

**Quellen**

| Kürzel | Sitzung | Zeitraum |
|---|---|---|
| S1 | "Firmenliste für Video-Content" (`session_01Wspbg…`) | 08.–13.10.2026 |
| S2 | "Firmenprojekt mit Video-Content" (`session_01LXbDZ…`) | 21.–23.10.2026 |
| S3 | "Firmenliste für Video-Content" (`session_01BDac3845…`) | ab 08.12.2026, enthält nur Übergaben und Klonen des Repos, keine Dateiinhalte |

Nichts wurde ergänzt oder geschätzt. Alle wiederhergestellten Dateien tragen oben einen Kasten mit Herkunft und den Entscheidungen vom 15.12.2026, die im Text noch nicht eingearbeitet sind.

## Pro Datei

| Datei | Quelle | Stand | Vollständigkeit | Lücken |
|---|---|---|---|---|
| `zielkunden.csv` | S2, gelesen 21.10. | 53 Zeilen, 12 Spalten: die 52er Liste plus Kräuter Kühne (Status "ERST KLÄREN") | vollständig | Keine Spalten Telefon und Ansprechpartner. Sie wurden am 22.10. nur in der lokalen Datei ergänzt (72er Stand), nicht im Transkript. |
| `akquise-sequenz.md` | S2, gelesen 23.10. | Auszug mit Telefon-Ende, Einwandtabelle, Beginn LinkedIn | Teil | Der Rest fehlt: Telefonskript, LinkedIn, E-Mail-Folge, Vor-Ort-Skripte, Hooks, Checkliste. Die Zeile "Was kostet das?" ist geändert. |
| `zielkunden`-Kontakte | nur Berichte | Berichte von Lena zu Teil 1 und 2 | nur Zusammenfassung | Die Telefonnummern und Namen selbst stehen nicht im Transkript. |
| `angebot-kraeuter-mian-pilot.md` | S2, gelesen 21.10. | Paket A, 0 €, Entwurf | vollständig | Lieferzeit und Preis nicht auf dem Stand vom 22.10. und 15.12. |
| `angebot-kraeuter-mian-paket-s.md` | S2, gelesen 21.10. | Paket S, 1.500 € netto | vollständig | Lieferzeit "2–3 Werktage" überholt. |
| `drehplan-kraeuter-mian.md` | S2, gelesen 21.10. | Drehplan von Karim | vollständig | Verweist auf "10 Werktage" in der Vorlage, siehe Widersprüche. |
| `fragenkatalog-kraeuter-mian.md` | S2, geschrieben 21.10. | 7 Teile | vollständig | |
| `email-czerr.md` | S2, geschrieben 22.10., geändert 11:40 | 3 Versionen und Follow-up nach 5 Tagen | vollständig | Betreff "kostenlos" überholt. |
| `anfrage-czerr-zimmermann.md` | S2, gelesen 23.10. | Gesprächsleitfäden und Mailvorlagen | vollständig | |
| `anrufblatt-zimmermann.md` | S2, geschrieben 23.10. | 4 Seiten | vollständig | |
| `status-log.md` (war `STATUS.md`) | S2, geschrieben 21.10., geändert bis 22.10. 11:40 | Hauptprotokoll | Teil | Einige Änderungen aus dem Transkript ließen sich nicht anwenden, weil der Text dafür fehlt. Ältere Abschnitte können abweichen. |
| `BRIEFING.md` | S2, gelesen 21.10. | Ausgangsbriefing, Analyse des Vorbildformats | vollständig | |
| `berichte-fachrollen.md` | S1 und S2 | 13 Berichte von Lena, Anna, Karim, Viktor | nur Berichte | Ersetzt die fehlenden Originale nicht. |

## Nicht gefunden

Diese Dateien stehen im Transkript nur als Bericht der Rollen, nicht als Text:

- `angebot-vorlage.md` (Pakete A, S, B, C, Kostenaufstellung, Rechte), Bericht Anna 13.10.
- `pilot-vereinbarung.md` (13 Paragrafen), Bericht Anna 13.10.
- `einverstaendnis-mitarbeiter.md`, Bericht Anna 13.10.
- `drehgenehmigung-checkliste.md`, Bericht Anna 13.10.
- `reichweite-moeglichkeiten.md`, Bericht Viktor 13.10.
- Czerr: `angebot-czerr-pilot.md`, `angebot-czerr-paket-s.md`, Fragebögen (Voll- und Kurzfassung), Anrufblatt, Bericht Anna 21.10. und Karim 22.10.
- Mian: Kurz-Fragenkatalog, PDF-Fassungen.
- interne Kostentabelle (413–451 € je Personentag).
- zielkunden mit Telefon und Ansprechpartner (72er Stand), `kontakte-teil1.csv`, `kontakte-teil2.csv`, die 19 zusätzlichen Firmen aus Gesundheit, Bauhandwerk und Gastro.
- `akquise-sequenz.md` außer dem Auszug.
- Alle PDFs.
- Für `einverstaendnis-mitarbeiter.md` und die Vorlagen gilt: Die Datei `einverstaendnis-kunden-passanten.md` liegt bereits im Repo, stammt aber nicht aus diesen Chats.

Diese Dateien lassen sich nur aus dem Original auf dem Rechner des Nutzers übernehmen oder neu schreiben.

## Widersprüche in den wiederhergestellten Dateien

| Thema | Wo | Stand der Datei | Gilt |
|---|---|---|---|
| Lieferzeit | Mian-Angebote, Drehplan | 2–3 Werktage, Pilot-Hauptfilm bis 7 Werktage, Drehplan nennt 10 Werktage in der Vorlage | Werktage. Shorts und Paket S 4–5, Hauptfilm bis 10 (Entscheid 22.10.) |
| Pilot gratis | Angebot Mian Pilot ("0 €"), `email-czerr.md`, `anrufblatt-zimmermann.md`, `anfrage-czerr-zimmermann.md` | Pilot kostenlos | Pilot oder bezahltes Paket, Preise auf Nachfrage (15.12.) |
| Google-Bewertung | `akquise-sequenz.md`, `email-czerr.md`, `anrufblatt-zimmermann.md` | Teil der Gegenleistung | Freiwillige Bitte nach der Lieferung, keine Gegenleistung |
| Pilotlänge | `status-log.md`, Mian-Angebote | Frage "8–12 oder 3–5 min" offen, Paket S 3–5 min | Pilot immer 8–12 min, bei Bedarf länger (15.12.). Paket S bleibt 3–5 min. |
| Wochenend-Aufschlag | `status-log.md` | offen | Keiner (15.12.) |
| Listenumfang | Chat 1 meldet 72, Chat 2 meldet 52 | | 52er Liste gilt (15.12.). Die CSV hat 52 Firmen plus Kräuter Kühne. |
| Firmenstatus | `zielkunden.csv` | EWG Eberswalder Wurst als Pilot A | EWG geschlossen (Bericht Lena 22.10.), streichen. Steinecke, Lüdke, Wedding-Apotheke: Hinweise in `berichte-fachrollen.md`. |
| Studio | `anrufblatt-zimmermann.md` Zeile 82 | "Das Studio nicht erwähnen" | gilt, steht dort als interne Regel |
