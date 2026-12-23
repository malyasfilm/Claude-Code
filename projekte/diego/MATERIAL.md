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

## Zweiter Schwung (2026-12-12): 5 weitere Clips, Dateinamen nur „metadata_…“
Alle: H.264, 1080x1920, 30 fps, 8 s, ohne Ton. Vorschlag für Umbenennung in der letzten Spalte (Kennung = Ende des Originalnamens).

| Kennung | Inhalt | QA | Vorschlag Name |
|---|---|---|---|
| a3GNEKmo_08ebb926be37 | Weißes Studio, Diego mit Häkelmaske singt, Push-in, Gestik | stark; Augen sichtbar (Maske auf) | W1_Studio_Weiss_Gesang |
| B7mYkFea_84b70bdfeca8 | Orange Arena im Nebel, Diego mit Maske von hinten Richtung Menge, Handylichter | stark; Rücken, Gesicht nie sichtbar | B1_Buehne_Orange_Ruecken |
| rRgpP6Ft_e7084dc69a24 | Weiße Halle, Oldtimer, Diego lehnt mit verschränkten Armen, Kamera fährt seitlich um den Wagen | Wagen wirkt kleiner/anders als in der Front-Einstellung | H1_Halle_Orbit_Lehnen |
| Ji01dEYV_5e02798d5a12 | Halle von oben, Diego sitzt mit Mikro auf der Tür, Kran zieht weg | Wagen passt zu H1; Diego am Anfang gut zu sehen | H2_Halle_Kran_Overhead |
| Bq293Xnb_097706ac2beb | Halle, Wagen von weit zur Front, Diego taucht hinter der Haube auf | Frontpartie (Doppelscheinwerfer, geteilter Kühlergrill, Schriftzug mit unleserlichen Buchstaben) weicht von H1 ab | H3_Halle_Dolly_Front |

**Konsistenz Halle-Auto: fraglich.** H3 zeigt eine größere Front als H1/H2 (anderer Grill, Bumper). Vor dem Schnitt H1/H3 nebeneinander legen.
Noch nicht geliefert: die 3 Fahr-Clips (Oldtimer auf der Straße, Rap, Hood-Mount/Tracking/Innen).

## Dritter Schwung (2026-12-12): 5 weitere Clips
Alle: H.264, 1080x1920, 30 fps, ohne Ton. Namensvorschläge mit Präfix D/F/W/B, bewusst nicht „M“ (M1–M3 sind im Postingplan belegt).

| Kennung | Länge | Inhalt | QA | Vorschlag Name |
|---|---|---|---|---|
| Wz6q2DsI_bef8989e0eb8 | 8 s | Weißes Studio, Diego geht von weit auf die Kamera zu, singt am Ende | gut; Auftritt mit Mikro | W2_Studio_Weiss_Anlauf |
| HXJN7ED2_2f6c7bfe6115 | 7 s | Nacht, Regen, Hochhaus-Straße, Kamera auf der Motorhaube, Diego im Wagen, Geste | Look = US-Großstadt, nicht Berliner Altbau; Haube mit Querlamellen-Grill | F1_Fahrt_Haube_Regen |
| 2NkUowq4_8ee5904a6ef5 | 7 s | Innenraum seitlich, Diego fährt nachts, schaut zeitweise zur Kamera | Leder-Interieur, Kulisse niedrige Geschäftsstraße | F2_Fahrt_Innen_Seite |
| mfKoZUdU_67b0473c650a | 8 s | Orange Bühne im Nebel, Diego frontal, Handys im Vordergrund unscharf | gut | B2_Buehne_Orange_Front |
| rGaTj2iO_97e1418ce673 | 6 s | Makro: Häkelmaske, Augen, Haut sichtbar durch das Netz | Maske stabil über alle Frames; Augen und Haut klar erkennbar | D1_Detail_Maske_Augen |

Fahr-Set: Haube (F1) und Innen (F2) vorhanden, **äußere Tracking-Fahrt fehlt**.
Auto-Konsistenz Straße/Halle/Fahrt nicht belegt: F1 zeigt nur Grill und Haube, ein Abgleich mit den Hallen-Clips ist aus den Standbildern nicht möglich.
Stand gesamt: 21 Clips katalogisiert.

## Vierter Schwung (2026-12-12): 5 weitere Clips (gesamt 26)
Alle: H.264, 1080x1920, 30 fps, ohne Ton.

| Kennung | Länge | Inhalt | QA | Vorschlag Name |
|---|---|---|---|---|
| YFr66IVS_0237d610476d | 6 s | Orange Bühne, Diego frontal, hebt am Ende die Arme, Handys im Vordergrund | gut; gleiche Welt wie B2 | B3_Buehne_Orange_Arme |
| vyLxuhMI_9c667b438b4a | 7 s | Regennacht, Straße im US-Stil (Backstein, Neon, Dampf), Diego von hinten, dreht den Kopf | Kopf im Profil, Gesicht nie frontal; andere Welt als S1–S5 und gleiche wie F1 | N1_Nacht_US_Regen_Ruecken |
| TxN20AfZ_102299837100 | 6 s | Diego zieht die Häkelmaske über den Kopf, blickt am Ende in die Kamera | starker „Maske auf“-Clip; im ersten Frame Kopf gesenkt, Gesicht nicht lesbar | D2_Maske_Aufsetzen |
| kuo7iEMU_1a64ff9ee0d0 | 7 s | Diego geht von hinten durch dunklen Backstage-Gang auf helle Nebeltür zu | stark; Gesicht nie sichtbar | B4_Backstage_Gang_Licht |
| 5ZbD21mg_02711e0c2672 | 7 s | Leere Bühnenseite, rote Vorhänge, Lichtkegel, Kamera gleitet | ohne Person; Füller/Establishing | B5_Buehne_Vorhang_Leer |

Zwei Straßenwelten: Berlin-Altbau (S1–S5) und US-Stadt (F1, N1). Nicht im selben Abschnitt mischen.
Vorhandene Orange-Bühnenwelt: W-Reihe weiß, B1–B5 orange (B2/B3 gleiches Setup).

## Fünfter Schwung (2026-12-12): 5 weitere Clips (gesamt 31)
Alle: H.264, 1080x1920, 30 fps, ohne Ton.

| Kennung | Länge | Inhalt | QA | Vorschlag Name |
|---|---|---|---|---|
| 9qIkH3n1_413249cdacd0 | 7 s | Äußere Tracking-Fahrt, Oldtimer nachts, Diego lehnt aus dem Fenster, blickt in die Kamera | **schließt die Lücke im Fahr-Set**; Kulisse mit Palmen und Neon (dritte Stadtwelt); Wagen mattschwarzes Coupé, wirkt ähnlich wie H1/H2 (nicht belegt) | F3_Fahrt_Tracking_Fenster |
| lGqwIpQ4_0d4b717fe7f3 | 7 s | Diego sitzt am Holztisch in dunkler Küche, orange Lampe, blickt zur Kamera, senkt den Kopf | ruhige Stimmung, Maske auf | T1_Tisch_Kueche_Blick |
| fPzZ7JWe_0de7be48fa06 | 6 s | Häkelmaske liegt allein auf dunklem Holz, Licht gleitet über das Muster, keine Person | Kandidat für „nur Häkelstück, still“ (M1-Beschreibung); Zuordnung offen | D3_Maske_Liegend_Tisch |
| lmmdXcQK_53b574dd3b4b | 8 s | RGB-Club: Weitwinkel mit Security-Silhouetten, dann Diego nah vor Schlagzeug | Übergang zwischen Weit und Nah auf harten Schnitt prüfen; im Weitwinkel wirkt der Kopf ohne erkennbare Maske | R1_Club_RGB_Weit_zu_Nah |
| CK0k9oPg_9acede589088 | 8 s | Orange Arena, Diego von hinten, dreht den Kopf ins Profil zur Menge | stark; im Profil Auge und Stirn sichtbar | B6_Buehne_Profil_Menge |

Fahr-Set jetzt vollständig: F1 Haube, F2 Innen, F3 Tracking.
Städte: Berlin-Altbau (S1–S5), US-Backstein (F1, N1), Palmen/Neon (F3). Nicht mischen.
