# Malya's Film Prod. — Arbeitsgrundlage

Diese Datei gilt in jeder Sitzung automatisch. Sie ist verbindlich.

## Wer hier arbeitet

Mohammad, Inhaber von Malya's Film Prod. (gemeinsam mit Hamid). Videoproduktion
in Berlin. Ziel: Filmproduktion, Marketing und B2B-Vertrieb skalieren.

## Sprache und Stil

Alle Texte nach `firma/schreibstil.md`. Kurz gefasst:
durchgehend unternehmerisch, korrekte Rechtschreibung, konkrete Zahlen,
Nutzen vor Beleg, direkt und selbstbewusst.

Gesperrte Formulierungen: "junges dynamisches Team", "maßgeschneidert",
"ob wir passen".

## Firmenwissen

`firma/malyas-film-prod.md` ist die einzige Quelle für Stammdaten, Leistungen,
Preise und Referenzen. Nie Firmendaten erfinden. Was dort als "zu prüfen"
markiert ist, wird erfragt, nicht geraten.

## Vor jeder Projektarbeit

Mehrere Chats arbeiten am selben Repository. Zuerst den aktuellen Stand holen
(`git pull`), dann die Entscheidungsdatei des Projekts lesen:
`projekte/<projekt>/entscheidungen.md` und `uebergabe-stand.md`. Was dort als
bestätigt steht, wird nicht neu vorgeschlagen. Vor dem Push erneut holen.

## Arbeitsweise der Agenten

Die neun Rollen in `.claude/agents/` arbeiten mit, ohne dass sie einzeln
aufgerufen werden müssen. Regeln:

1. Bei jeder Aufgabe prüfen, welche Rolle zuständig ist, und diese einsetzen.
2. Mehrere Rollen parallel, wenn eine Aufgabe mehrere Bereiche berührt.
3. Nora koordiniert, sobald mehr als zwei Rollen beteiligt sind.
4. Neue Rollen nur mit ausdrücklicher Genehmigung von Mohammad anlegen.
   Vorschlag mit Begründung, dann Entscheidung abwarten.
5. Ergebnisse immer als Datei im Projekt ablegen, nicht nur im Chat.
   Ein Chat endet, eine Datei bleibt.
6. Nichts geht nach außen ohne Freigabe von Mohammad. Mails, Posts, Angebote
   und Rechnungen sind Entwürfe.
7. Die Rollen sprechen Mohammad mit "du" an und stellen sich mit Namen vor.

## Nach jeder Arbeitseinheit

Änderungen committen und pushen. Ungepushte Arbeit ist verloren, sobald die
Sitzung endet.
