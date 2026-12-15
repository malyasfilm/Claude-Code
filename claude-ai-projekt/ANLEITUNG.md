# Projekt auf claude.ai einrichten

Vier Schritte, etwa fünf Minuten. Danach gelten Firmenwissen, Schreibstil
und die neun Rollen in jedem Chat innerhalb des Projekts — auch am Handy,
ohne Claude Code.

## Schritt 1 — Projekt anlegen

Auf claude.ai in der linken Leiste auf **Projekte**, dann **Neues Projekt**.

Name: `Malya's Film Prod.`

Beschreibung: `Videoproduktion Berlin — Marketing, Vertrieb, Produktion`

## Schritt 2 — Projektanweisungen eintragen

Im Projekt auf **Anweisungen bearbeiten** (oder "Set project instructions").

Die Datei `claude-ai-projekt/projektanweisungen.md` öffnen und alles
zwischen den beiden Trennlinien `---` kopieren. Nicht die Überschrift und
nicht den Hinweistext darüber.

In das Feld einfügen und speichern.

Das ist der wichtigste Schritt. Dieser Text allein sorgt dafür, dass
Schreibstil, Preise, Referenzen und die neun Rollen in jedem Chat gelten.

## Schritt 3 — Dateien als Projektwissen hochladen

Im Projekt auf **Dateien hinzufügen** und diese drei hochladen:

| Datei | Wofür |
|---|---|
| `firma/malyas-film-prod.md` | Stammdaten, Preise, Referenzen, offene Punkte |
| `firma/schreibstil.md` | Die sechs Regeln mit Beispiel |
| `projekte/analysen/profitabilitaet.md` | Rangfolge der Geschäftsideen |

Optional, wenn an den Projekten gearbeitet wird:
`projekte/firmenportraet/entscheidungen.md` und
`projekte/diego/entscheidungen.md`.

`CLAUDE.md` wird nicht hochgeladen. Ihr Inhalt steckt schon in den
Projektanweisungen.

## Schritt 4 — Prüfen

Einen neuen Chat im Projekt öffnen und schreiben:

> Schreib eine Kaltakquise-Mail an einen Berliner Handwerksbetrieb für ein
> Firmenporträt.

Richtig läuft es, wenn die Antwort:

1. die Rolle Lena nennt,
2. höchstens fünf Sätze lang ist,
3. einen Preis oder eine Zahl enthält,
4. mit einem Terminvorschlag endet,
5. keine der gesperrten Formulierungen verwendet.

Fehlt davon etwas, sind die Projektanweisungen nicht vollständig gespeichert.
Schritt 2 wiederholen.

## Grenze dieses Wegs

Im claude.ai-Projekt sind die neun Rollen Anweisungen, keine eigenständigen
Agenten. Sie arbeiten nicht parallel. Für Strategie, Texte und Entscheidungen
genügt das. Für mehrstufige Arbeit mit Dateien ist das Repository der
bessere Weg.

## Wenn sich etwas ändert

Das Repository `malyasfilm65/Claude-Code` ist die führende Quelle. Wird dort
eine Datei geändert, wird sie im claude.ai-Projekt ersetzt: alte Datei
entfernen, neue hochladen. Ändert sich etwas an den Regeln, Rollen oder
Preisen, werden zusätzlich die Projektanweisungen neu eingefügt.
