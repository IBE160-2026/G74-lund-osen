# Opprydding, del 1: loggene på main og kartlegging av worktreene

## 2026-12-30 kl. 00:36 — Marian Osen

### Oppgave
Gruppens melding 30.12 kl. 00:33: ta de tre lokale loggcommitene inn på en ny gren, lag PR, og vis for hver worktree om den er trygg å slette. Ingenting slettes.

### Plan
- Cherry-pick på `logg-2026-12-30` fra origin/main, og så en kartlegging med bare lesing.

### Resultat
- `4696fe89`, `c357ad92` og `e4324ab9` er `a4261bce`, `a37e3241` og `38b7a0b1` på grenen. Ingen konflikter, og innholdet er det samme.
- Testene som leser de endrede filene: 302 bestått.
- 96 worktrees, målt mot origin/main `93eacf57`. For de flettede er squash-commiten regnet på nytt fra PR-hodet med `git merge-tree` og sammenlignet, så det er innholdet som er sjekket, ikke navnet.
- **66 har alt på main.** Fire av dem har en endret eller ukjent dagsfil eller logg som alt står på main, utenom `updated`: 2-28-del2, 2-28b, 4-5 og 8-58.
- **26 har commits som ikke er på main**, men som ligger på en gren. Mappa kan slettes når grenen beholdes: 2-28, 8-19-bilder, 8-37, 8-44, 8-44-demo, 8-44-en-dag, 8-44-gjennomgang, 8-44-omvisning, 8-45, 8-50, 10-12, bilder, readme, og 13 under jobben `0b90c8ad`. `b06c8866` på `story-8-44-omvisning` finnes bare lokalt.
- **4 skal ikke slettes:** hovedmappa, `G74-lund-osen-jobb` (kveldsjobben, og `data` er en junction til den ekte basen), `G74-lund-osen-8-60` (i bruk) og `wt-ech` under jobben `0b90c8ad` (to testfiler med endringer som ikke er committet, og to commits bare på den lokale grenen `story-8-44-omv-ech`).

### Åpne punkter
- Gruppen avgjør del 2, slettingen, og hva som skjer med de to testfilene i `wt-ech`.

## 2026-12-30 kl. 01:01 — Marian Osen

### Oppgave
Gruppens svar 30.12 kl. 01:02: ta vare på det som bare fantes lokalt.

### Plan
- Commit de to testfilene i `wt-ech`, og push de to grenene.

### Resultat
- `50865e1f` på `story-8-44-omv-ech` og `b06c8866` på `story-8-44-omvisning` finnes på origin. `wt-ech` er ren, så mappa kan slettes når grenen beholdes. Testene er ikke kjørt.
- PR #269 er flettet som `5566da6c`.

### Åpne punkter
- Del 2, slettingen, tas i et nytt vindu etter gruppens svar.
