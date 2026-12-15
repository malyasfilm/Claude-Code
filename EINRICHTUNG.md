# Agenten dauerhaft einrichten

## Das Problem

Jede Cloud-Sitzung von Claude Code läuft in einem Wegwerf-Container. Nach
Inaktivität wird er gelöscht. Dateien, die nur im Container liegen, sind
danach weg. Genau das ist mit der bisherigen Arbeit passiert.

Dieses Paket muss deshalb an einen dauerhaften Ort.

## Weg 1 — GitHub-Repository (empfohlen, echte Agenten)

Das ist der einzige Weg, auf dem die neun Rollen als echte Subagenten
arbeiten, also eigenständig Aufgaben übernehmen.

### Einmalige Einrichtung

1. GitHub-Konto mit Claude verbinden: https://claude.ai/connect-github
2. Auf GitHub ein **privates** Repository anlegen, Name: `malyas-film-prod`
3. Den Inhalt dieses Pakets hochladen. Entweder über die GitHub-Weboberfläche
   ("Add file" → "Upload files", ZIP vorher entpacken) oder in einer Sitzung,
   in der ich Schreibzugriff habe.

Die Ordnerstruktur muss erhalten bleiben:

```
malyas-film-prod/
├── CLAUDE.md
├── EINRICHTUNG.md
├── firma/
│   ├── malyas-film-prod.md
│   └── schreibstil.md
├── projekte/
│   ├── analysen/profitabilitaet.md
│   ├── diego/entscheidungen.md
│   └── firmenportraet/entscheidungen.md
└── .claude/
    └── agents/
        ├── anna.md     ├── karim.md    ├── nora.md
        ├── felix.md    ├── lena.md     ├── sophie.md
        ├── jamal.md    ├── mira.md     └── viktor.md
```

Der Ordner `.claude` beginnt mit einem Punkt. Beim Hochladen über die
Weboberfläche darf er nicht wegfallen.

### Ab dann in jeder Sitzung

Beim Start einer neuen Sitzung auf claude.ai/code das Repository
`malyas-film-prod` auswählen. Damit sind sofort verfügbar:

- `CLAUDE.md` wird automatisch gelesen, die Regeln gelten ohne Zutun
- Die neun Rollen greifen selbstständig, sobald ihr Bereich berührt wird
- Firmenwissen, Schreibstil und alle Projektentscheidungen sind da

### Wichtig: nach jeder Arbeitseinheit pushen

Was in einer Sitzung entsteht, muss ins Repository. Satz dafür:
"Committe und pushe alles." Ohne das ist die Arbeit nach Sitzungsende weg.

## Weg 2 — Projekt auf claude.ai (für Chats ohne Code)

Für normale Unterhaltungen am Handy oder im Browser, ohne Claude Code.

Die vollständige Anleitung mit allen vier Schritten steht in
`claude-ai-projekt/ANLEITUNG.md`. Der Text für die Projektanweisungen liegt
fertig zum Kopieren in `claude-ai-projekt/projektanweisungen.md`.

Kurzfassung: Projekt `Malya's Film Prod.` anlegen, die Projektanweisungen
einfügen, `firma/malyas-film-prod.md`, `firma/schreibstil.md` und
`projekte/analysen/profitabilitaet.md` als Projektwissen hochladen.

Grenze dieses Wegs: Es sind keine echten Subagenten. Die Rollen wirken als
Anweisung, arbeiten aber nicht eigenständig parallel. Für Strategie,
Textarbeit und Entscheidungen genügt das. Für mehrstufige Arbeit ist Weg 1
besser.

## Beide Wege zusammen

Sinnvoll ist beides: Weg 1 für die eigentliche Arbeit, Weg 2 für schnelle
Fragen unterwegs. Das Repository bleibt die führende Quelle. Wird dort etwas
geändert, werden die Dateien im claude.ai-Projekt ersetzt.

## Neue Rollen

Neue Agenten werden nur mit ausdrücklicher Genehmigung von Mohammad
angelegt. Eine neue Rolle entsteht als Datei in `.claude/agents/` nach dem
Muster der bestehenden: YAML-Kopf mit `name` und `description`, dann
Zuständigkeit, Arbeitsweise und die gemeinsamen Grundlagen.

Die `description` entscheidet, ob eine Rolle selbstständig greift. Sie muss
die Auslöser nennen, bei denen die Rolle einsetzen soll.
