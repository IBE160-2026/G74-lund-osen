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

## 2026-12-30 kl. 12:35 — Marian Osen

### Oppgave
Gruppens melding 30.12 kl. 12:25, opprydding del 2: slett mappene i gruppe A (de 66 som har alt på main), unntatt dem i Steg 0. Grenene beholdes.

### Plan
- Hver mappe kontrolleres på nytt rett før den slettes med `git worktree remove` uten `--force`, én om gangen: status, innholdet mot origin/main (`5566da6c`) og reparse points. I tillegg ses det etter ignorerte filer, fordi git sletter dem uten å si fra.

### Resultat
- **Gruppe A utenfor Steg 0:** 62 mapper. De fire andre av de 66 er under jobben `0b90c8ad` (tre) og inne i hovedmappa (`fortsett-1349`), og er ikke rørt.
- **55 slettet:** 10-13 til 10-16, 2-10, 2-14, 2-19, 2-20b, 2-21 til 2-25, 2-27, 8-33, 8-34, 8-37a, 8-37b, 8-37c, 8-38, 8-38-pr2 til pr5, 8-39, 8-41, 8-42, 8-43, 8-46, 8-48, 8-51, 8-55, 8-59, 9-16 til 9-28, 9-32 til 9-34, brief, egen, prd-sjekk, smaa, steg12 og u140. Bare `.venv` og cacher var ignorert i dem.
- **7 hoppet over.** Status er ikke tom: 2-28-del2, 2-28b og 4-5 (en endret dagsfil der alt utenom `updated` står på main) og 8-58 (logg 849 er ikke i git der). Ignorerte filer som ikke er cache: 8-35 og 8-36 (`data/db/demo.db`) og lave (`.claude/settings.local.json`).
- 8-59 har en commit etter PR #267 (`4b5cba86`). Linjene i den står på main.
- Ingen reparse points ble funnet i de 62. Git nektet ingen. `git worktree prune` fant ingenting.
- 41 worktrees er igjen: 21 fra Steg 0 (hovedmappa, `fortsett-1349`, jobb, 8-60 og 17 under jobben), 13 i gruppe B og de 7. Ingen grener er slettet.
- PR #270 er laget mot main og ikke flettet.

### Åpne punkter
- Gruppen avgjør de 7 som ble hoppet over, og gruppe B.

## 2026-12-30 kl. 12:41 — Marian Osen

### Oppgave
Gruppens melding 30.12 kl. 12:40, opprydding del 3: slett de sju fra del 2 unntatt 8-58, og gruppe B utenfor jobben `0b90c8ad` unntatt 8-44-gjennomgang. Grenene beholdes.

### Plan
- Samme kontroller som i del 2 rett før hver sletting, med `git worktree remove` uten `--force`. For gruppe B kontrolleres det at grenen finnes, ikke at innholdet er på main.

### Resultat
- **18 slettet:** 8-35, 8-36 og lave; 2-28-del2, 2-28b og 4-5; og 2-28, 8-19-bilder, 8-37, 8-44, 8-44-demo, 8-44-en-dag, 8-44-omvisning, 8-45, 8-50, 10-12, bilder og readme.
- Dagsfilene i 2-28-del2, 2-28b og 4-5 hadde bare nye linjer, og alle står på main. De er satt tilbake med `git checkout -- <fil>` før slettingen.
- Med 8-35, 8-36 og lave forsvant to `demo.db` og en `settings.local.json`, som gruppen hadde sagt ja til.
- **8-44-gjennomgang står:** `c11b55ce` ligger på `story-8-44-funnene-i-den-ekte-versjonen` og `story-8-44-omv-ech`, begge også på origin, og status er tom.
- **8-58 står.** Ingen reparse points ble funnet, og git nektet ingen. Ingen grener er slettet.
- 23 worktrees er igjen: 21 fra Steg 0, 8-58 og 8-44-gjennomgang.

### Åpne punkter
- `a89c115a` på `story-8-37-ombyggingen-av-notatene` finnes bare på den lokale grenen, ikke på origin.
