# Samme forfatter i alle worktrees

## 2026-12-01 kl. 10:35 — Marian Osen

### Oppgave
Beskjeden 01.12 kl. 10:34 i `docs/ai-prompts/2026-12-01.md`: commits fra 30.11 har en annen forfatter enn før. Samme forfatter skal brukes i alle worktrees og hos agentene, uten å skrive om det som er pushet.

### Plan
- Slå opp forfatterne i `git log` før noe føres (regel 3).
- Sette `user.name` og `user.email` i repoets egen config, som alle worktrees deler, og sjekke hver worktree.

### Resultat
- Oppslaget i `git log` viser **sju** commits 30.11 med et annet forfatternavn, ikke ti: squash-flettingene `c1337a6c`, `7aae61e3`, `77e2d3c7`, `7e1e2c5a`, `67d4e798`, `37a725af` og `5eb7c701`. De har navnet fra GitHub-kontoen, samme e-post som ellers og GitHub som committer, fordi GitHub lager squash-commiten. Det samme navnet står på alle de 180 squash-flettingene på main, også før 30.11 (for eksempel `e80d9227` 24.11). De 83 andre commitene fra 30.11 og 01.12, på main og grenene, også agentenes, har samme forfatter som før.
- `user.name` og `user.email` er satt i `.git/config`, som de 31 worktreene deler. Alle 31 gir nå samme forfatter som før, også uten den globale configen. Ingen commit er skrevet om.
- Rettet i dagsfila 30.11: kvotesjekken kl. 20:45 sto i dagsfila (0 av 20, bonuskvoten 296). Sesjonsloggen 897 og Utført-linja sa at den ikke ble funnet igjen.
- Ingen kode er endret, ingen pytest er kjørt, og ingen API-kall er gjort.

### Åpne punkter
- Navnet på squash-flettingene kommer fra GitHub-kontoen, ikke fra git på maskinen. Skal de få samme navn som de andre commitene, må gruppen sette navnet i GitHub-profilen, eller be om at storyene flettes lokalt i stedet for med squash på GitHub.
