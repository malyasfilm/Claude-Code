# MATERIAL – Clip-Katalog

> **Status 2026-12-11:** Die Clips lagen nur im Container der Vorsitzung und waren dort verloren
> (OpenArt-Projekt „Diego“: 0 Creations, ElevenLabs-Flows: keine Video-Nodes).
> Alle 11 geprüften Clips wurden vom Nutzer neu hochgeladen (siehe Katalog unten). Audio steht noch aus.

## Ablage-Regel (neu)
Renders -> OpenArt-Projekt „Diego“. Repo enthält nur Metadaten/Prompts. Nie `clips/` committen.

## Bestand laut Übergabe
- 10 Clips für Post 1 (12 Quellen, ~2,9 Nutzungen/Clip, unter Wiedererkennungsschwelle)
- 25+ weitere: Orange-Bühne, RGB-Club, Fan-Gespräche, Straße Nacht, Konzert Tag, Fenster-Drama, Auto
- 11 geprüfte Clips: 5 Straße Nacht · 6 Konzert/Fenster/Auto Tag

## Auftragslage (bei Neugenerierung)
1. 6 Clips Profi-Kamera: 3× Oldtimer-Fahrt/Rap (Hood-Mount, Tracking, Innen), 3× Halle (Orbit, Dolly, Top-Down)
2. 5 Clips Rückansicht: 2× Nachtlauf mit Freundin (Strickschal), 3× allein, identische Straße
3. 6 Clips: 3× Straßenkonzert auf G-Klasse (Tag), 3× Paar am Fenster weint

## QA-Checkliste
- [ ] Gesicht nirgends sichtbar (Nacht-Straße)
- [ ] Straße über 5 Videos identisch
- [ ] Fahrzeug über Konzert-Clips identisch
- [ ] Weinen glaubwürdig (Fenster-Trio)
- [ ] 30 fps

## Clip-Katalog (nur Metadaten, Stand 2026-12-11, 11 Clips wieder vorhanden)
Technik bei allen: H.264, 1080x1920 (9:16), 30 fps, ohne Tonspur.

| Datei | Länge | Inhalt | QA |
|---|---|---|---|
| S1_Strasse_Nacht_folgend | 7 s | Verfolger-Kamera hinter Diego, geht die Lampen-Flucht entlang, beleuchteter Kiosk | ok, Gesicht nie sichtbar, Straße passt zu S2/S4/S5 |
| S2_Strasse_Nacht_stehend | 7 s | Diego von hinten, steht, geht dann weg, lange Lampen-Flucht | ok, Gesicht nie sichtbar |
| S3_Strasse_Nacht_Aufsicht | 6 s | Vogelperspektive, Diego geht auf Kamera zu, verlässt rechts das Bild | Gesicht prüfen bei ca. 4–5,5 s; Straße weicht ab (Gebäude schließt die Straße) |
| S4_Paar_Nacht_gehend | 8 s | Paar von hinten, geht, cremefarbener Schal | ok, Straße passt zu S2/S5 |
| S5_Paar_Nacht_Laterne | 8 s | Paar bleibt unter Laterne stehen, Nähe | Gesicht der Freundin sichtbar; Diego nur Rücken |
| K1_Konzert_vonunten | 8 s | Konzert Tag, G-Klasse, Menge mit Handys, Push-in auf Diego mit Häkelmaske | Augen sichtbar (Maske auf, gewollt) |
| K2_Konzert_Aufsicht | 8 s | Vogelperspektive, Diego steht auf Fahrzeugdach, dichte Menge mit Handys | Kopf wirkt aus der Höhe hell/kahl, Häkelstruktur nicht erkennbar; Fahrzeug = G-Klasse (Sternmerkmale, Haubenlüfter) |
| K3_Konzert_ueberSchulter | 8 s | Rücken Diego mit Häkelmaske, Arme offen, Menge singt/filmt | stark; Fahrzeug im Hintergrund wirkt wie Defender (runde Scheinwerfer, kein Stern) |
| P1_Paar_Fenster_vonunten | 8 s | Außenaufnahme Fassade, Paar am Fenster, ab ca. 3 s Weinen, Umarmung | Paar wirkt eher 65–75 als 50–60 |
| P2_Paar_Fenster_innen | 7 s | Innen, beide von hinten am offenen Fenster, Hand-in-Hand | kein sichtbares Weinen, ruhig; sehr dunkel |
| P3_Paar_Fenster_nah | 8 s | Nahaufnahme, Frau weint deutlich, Mann gefasst | Weinen überzeugend, Gesichter stabil, kein Morphing sichtbar; Alter wie P1 |

**Konsistenz Konzert-Fahrzeug: nicht gegeben.** K1 trägt Dachscheinwerfer, K2 ist eine G-Klasse ohne Dachlichter, K3 zeigt im Hintergrund einen Defender-artigen Wagen. Vorschlag: im Schnitt nie K1/K2/K3 in direkter Folge zeigen oder K3 neu rendern.

Alle 11 geprüften Clips liegen wieder vor. Die 6 Auto-/Hallen-Clips und die übrigen der 25+ sind ein eigener Satz und liegen nicht vor.
Original-Dateien liegen auf dem Rechner des Nutzers (`…\Claude\projekte\diego\clips`, `…\audio`).
