# Story 4.4: ferdige setninger og reservetekst

## 2026-12-18 kl. 23:53 — Marian Osen

### Oppgave
Gruppens svar 18.12 kl. 22:45 og 22:47, med nattillegget: story 4.4 i Epic 4. Setningene med tall skal gis ferdige under opplysningene, bare når feltet finnes. Når kontrollen stopper KI-teksten, skal siden vise en reservetekst etter faste regler. Spec, test først, kode, gjennomgang med fire roller, og én PR som står åpen. Tillegget kl. 23:22: slå opp hvilken base kveldsjobben bruker, og skriv «Før fletting og innhenting» i PR-en.

### Plan
- Spec: `_bmad-output/implementation-artifacts/spec-4-4-ferdige-setninger-naar-feltet-finnes.md`, godkjent i økta etter nattillegget.
- Testene først, så del A (promptversjon 8 og dag-4), del B (migrasjon 0018, porten, hentingen, visningen) og dokumentene.
- Gjennomgang med én agent på Opus i fire roller (BL, ECH, TH, AKF), avgjort etter regel 25 i økta.

### Resultat
- Worktree `G74-lund-osen-4-4`, gren `story-4-4-ferdige-setninger`, PR #252, åpen.
- Commits:
  - `8ab444af`: spec
  - `011d8217`: testene først
  - `ca34b8dd`: del A
  - `54cddacb`: del B
  - `b4a6a301`: dokumentene
  - `976ac8ec`, `aeb2a480` og `37125acd`: rettingene etter gjennomgangen
  - `b7e38b47`: spec-en med gjennomgangen
  - `84e040d5` og `8acae7b4`: dagsfila
- Gjennomgangen: 2 høye og 12 lave funn. 10 er rettet, 2 er delvis rettet, og 2 står.
- Testene er kjørt lokalt, én fil-gruppe om gangen: 1 584, 789, 114 og 155 tester, og alle besto. Hele pakken ble stoppet ved 15 % og kjøres i CI.
- Kveldsjobben bruker basen i hovedmappa (`data` er en junction). Den sjekker ut `origin/main` fra før midnatt, så en flettet 0018 kommer i jobben kvelden etter flettingen.
- Ingen kurser, ingen API-kall, ingen modell kjørt. Hovedmappa, `ose.db`, `G74-lund-osen-jobb` (bare lest) og kopiene er ikke rørt.

### Åpne punkter
- BL3: setningen om regelforklaringen ved reserveteksten, gruppen avgjør.
- ECH1: en reservetekst som ikke ble lagret, lages ikke senere.
- TH5 og TH7: første henting og hele veien fra hentingen til siden er ikke testet.
- PR #252 flettes av gruppen. Hovedmappa hentes inn dagen etter flettingen, før kl. 23:45 (regel 26 og svaret om kveldsjobben).
