# SOUND – Diego

*Rekonstruiert. Songtext (korrigierte Fassung) ist verloren: [OFFEN]. Rekonstruktionsquelle: ElevenLabs-Flow „Diego – Track 01 „Zwei Uhr“ (Stimmtest)“, ID `oyPUwksuNOjzbW4UxO6j`.*

## Track 01 – „Zwei Uhr“
- Länge 2:45, Vollversion mit korrigiertem Text
- **Variante 2** = Referenzvocal
- Stimme in ElevenLabs fixiert (Voice-Lock)

## Track 02 / 03
Noch nicht generiert. Track 02 ist der Test, ob die fixierte Stimme tatsächlich konsistent bleibt. Blockiert Phase 1 nicht.

## Credits (Stand Übergabe)
ElevenLabs Starter, ca. 22.650 / 30.000 verbraucht. Aktuell nicht prüfbar: Connector verweigert `account_get_usage` (Berechtigung neu verbinden).

## Schnitt-relevant
- Hook-Downbeat: muss gemessen werden [OFFEN]
- Rhythmus 1-Min-Video: Intro 4 s/Cut, Strophe 2 s/Cut, Hook 1,2 s/Cut

## Audio-Bestand (Stand 2026-12-11, vom Nutzer hochgeladen)
| Datei | Länge | Befund |
|---|---|---|
| Diego_Track01_ZweiUhr_VOLL_Variante2.mp3 | 2:45,02 | Vollversion. Identisch (MD5) mit `Diego_STIMMREFERENZ_AKTUELL.mp3` |
| Diego_Track01_ZweiUhr_Variante1 / 2 / 3 / 4_STIMMREFERENZ | je 40,03 s | vier alternative Takes, **keine Ausschnitte** der Vollversion (Wellenform-Korrelation ca. 0) |
| Intro_Diego_Take1 / Take2 | 11,81 s / 11,73 s | Mono, 44,1 kHz; Länge ≈ 4 Takte (12,0 s) |

**Zu klären:** Es gibt zwei „Stimmreferenzen“: die Vollversion (= Variante 2, laut Übergabe fixiert) und den 40-s-Take `Variante4_STIMMREFERENZ`. Welche in ElevenLabs gesperrt ist, geht aus den Dateien nicht hervor.
Alle Dateien: 48 kHz Stereo, 192 kbit/s (Intros 44,1 kHz Mono, 128 kbit/s).

## Raster der Vollversion (gemessen, nicht nach Gehör)
- **80,00 BPM, 4/4.** Ein Takt = **3,000 s**, ein Schlag = 0,750 s, ein 16tel = 0,1875 s.
- Über 36 Takte gemessen: 2,9999 s pro Takt, praktisch kein Drift.
- **Taktanfang 1 bei 0,02 s.** Downbeats: `t = 0,02 + 3,0 × n` (12,02 · 24,02 · 48,02 · 72,02 · 105,02 · 132,02 s).
- Die automatische Beat-Erkennung (librosa) liefert fälschlich 107,7 BPM (= 3 16tel). Nicht verwenden.
- Kick-Muster pro Takt: 16tel-Positionen 0 / 7 / 10 (zählt man ab 0).
- Bei 30 fps: Takt = 90 Frames, 2 Schläge = 45 Frames, 1 Schlag = 22,5 Frames. Schnitte auf Schlag 1 und 3 sind frame-genau, Schläge 2 und 4 landen auf halben Frames.
- Die 40-s-Takes liegen auf demselben Raster (erster Kick bei 12,016 s = Takt 5).

## Struktur der Vollversion (aus Energie, Takt-Nr.)
| Takte | Zeit (s) | Befund |
|---|---|---|
| 1–4 | 0,0–12,0 | sehr leise, ohne Bass (Intro; Länge passt zu den Intro-Takes) |
| 5–8 | 12,0–24,0 | dünn, ohne durchgehenden Kick, baut auf |
| 9–15 (+16 Break) | 24,0–48,0 | volle Spur, Takt 16 (45–48 s) Break |
| 17–23 (+24 Break) | 48,0–72,0 | volle Spur, Takt 24 (69–72 s) Break |
| 25–32 | 72,0–96,0 | volle Spur, 8 Takte |
| 33–35 | 96,0–105,0 | Zwischenteil, leise |
| 36–51 | 105,0–153,0 | volle Spur, 16 Takte |
| 52–55 | 153,0–165,0 | Ausklang |


## Transkript der Vollversion (Whisper small, automatisch, fehlerhaft)
Grundlage: faster-whisper `small`, Deutsch. **Einzelne Wörter sind falsch gehört** (z. B. „an die Spray“, „halte dich da, fühle dich wach“). Den Originaltext des Nutzers ersetzt das nicht, Zeiten sind aber brauchbar.

| Takt | Zeit (s) | Text (roh) |
|---|---|---|
| 9–14 | 24,3–41,7 | Strophe 1: „Der Regen zieht die Lichter an …“ bis „… ob das wirklich alles war“ |
| **16–19** | **45,5–54,6** | **HOOK 1 (vom Nutzer bestätigt):** „Ich hab gesagt, ich komm auch ohne dich klar / Und jede Nacht beweist mir, was das war“ |
| 20–23 | 57,8–66,4 | Titelzeile 1: „Zwei Uhr und ich halte (die Stadt für) dich wach / Du schläfst schon lang, ich lieg noch wach“ |
| 24–32 | 70,2–92,9 | Strophe 2: „Ich lauf die Straßen ab …“ bis „… es hat kein Zweck“ |
| 35–38 | 101,9–111,3 | HOOK 2 (Wiederholung der Hook-Zeilen) |
| 39–43 | 112,8–123,2 | Titelzeile 2: „Was das war, Zwei Uhr und ich halte die Stadt für dich wach … für dich wach … Du schläfst schon lange, ich lieg noch wach“ |
| 43–45 | 127,4–135,2 | Bridge: „Ich war zu laut, du warst zu nah …“ |
| 49–51 | 144,6–150,2 | Schluss: „Zwei Uhr, die Stadt gehört nur mir“ |

Kontrolle des Rasters: Der Hook-Einsatz „Zwei“ liegt beide Male exakt auf **Schlag 2** eines Takts (57,02 + 0,75 = 57,77 s und 114,02 + 0,75 = 114,77 s; gemessen 57,84 und 114,72 s).

## Hook-Loop (bestätigt: erste Hook, „Ich hab gesagt, ich komm auch ohne dich klar“)
- **Takte 16–19: 45,02 s bis 57,02 s** = 4 Takte = 12,000 s = **360 Frames bei 30 fps**.
- Frame-Marken in der Audiodatei (0-basiert): Start **1351**, Ende **1711** (exklusiv), Abweichung zur Takt-Grenze unter 0,02 s.
- Gesang liegt sauber innerhalb: „Ich“ bei +0,52 s, „klar“ endet bei +3,2 s; zweite Zeile „Und“ bei +6,5 s, „war“ endet bei +9,6 s. Vor dem Start (Strophe endet 41,7 s) und nach dem Ende („Zwei“ bei 57,8 s) ist kein Gesang.
- Musikalisch: Takt 16 ist ein dünner Takt (Drop-out), ab Takt 17 (+3,0 s) setzt die volle Spur ein.
- Zweites Auftreten der Hook: 102,02–114,02 s (Takte 35–38).
