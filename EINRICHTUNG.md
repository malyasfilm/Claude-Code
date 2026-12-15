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

## Weg 3 — Dein PC (laut früherem Chat bereits eingerichtet)

Der frühere Chat nennt eine globale Einrichtung auf deinem Windows-PC:

| Was | Wo |
|---|---|
| Teamregeln | `C:\Users\crimi\.claude\CLAUDE.md` |
| Neun Mitarbeiter | `C:\Users\crimi\.claude\agents\` |
| 51 Skills | `C:\Users\crimi\.claude\skills\` |
| Firmenwissen, Projekte | `C:\Users\crimi\Documents\Claude\` |

Dateien in `~/.claude` gelten in jeder Claude-Code-Sitzung auf diesem PC,
unabhängig vom Ordner. Damit ist "in jedem Chat" für Claude Code am PC schon
erfüllt. Auf claude.ai und in Cloud-Sitzungen greift das nicht, dafür sind
Weg 1 und Weg 2 da.

**Wichtig: Nichts auf dem PC mit den Repo-Dateien überschreiben.** Die
Repo-Fassung der Rollen und des Firmenwissens ist aus Zusammenfassungen neu
gebaut. Die PC-Fassung ist die Originalarbeit, mit zugeteilten Skills,
12 Regeln und 28 Dateien zum Firmenporträt. Der Weg läuft vom PC ins Repo,
nicht umgekehrt. Bis dahin ist der PC die führende Quelle für alles, was dort
liegt.

### Originale ins Repo holen

Dieser Cloud-Sitzung ist der PC nicht zugänglich (die Ordner `Claude` und
`Documents` sind für Cloud-Sitzungen nicht freigegeben). Deshalb:

1. Auf dem Desktop einen neuen Ordner `pc-original` anlegen.
2. Hineinkopieren (kopieren, nicht verschieben):
   - den Ordner `C:\Users\crimi\.claude\agents`
   - aus `C:\Users\crimi\Documents\Claude` die Ordner `firma`, `projekte`
     und `.agents` sowie die Datei `CLAUDE.md`
3. Auf GitHub das Repository `Claude-Code` öffnen, **Add file** →
   **Upload files**, den Ordner `pc-original` hineinziehen, committen.
   Pro Upload sind höchstens 100 Dateien erlaubt. Bei mehr den Ordner in zwei
   Teile aufteilen (`pc-original-1`, `pc-original-2`).
4. In einer neuen Sitzung mit diesem Repository sagen: "Gleiche pc-original
   mit dem Repo ab." Ich übernehme, was fehlt oder besser ist, und lösche den
   Ordner danach.

Der Ordner heißt absichtlich `pc-original`. Direkt in `firma` oder
`projekte` hochgeladen würde er neuere Dateien im Repo überschreiben.

Die Skills (`marketingskills-main`, `andrej-karpathy-skills-main`) liegen in
deinem Download-Ordner. Wenn Cloud-Sitzungen sie nutzen sollen, kommen sie
ebenfalls ins Repo, unter `.claude/skills/`. Sag Bescheid, dann baue ich das
ein.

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
