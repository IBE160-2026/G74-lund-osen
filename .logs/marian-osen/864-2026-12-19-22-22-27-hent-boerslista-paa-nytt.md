# Story 2.29: hent lista over Oslo Børs på nytt

## 2026-12-19 kl. 22:22 — Marian Osen

### Oppgave
Gruppens svar 19.12 kl. 19:40, 20:00 og 20:45: lista over Oslo Børs skal hentes på nytt, så en aksje som bytter ticker (2020 til AHTS fra 10.12.2026) kommer med. Spec først, tester før koden, dokumentene i samme commit, gjennomgang med fire roller, rettingene etter gruppens svar, hele pytest én gang, én PR og CI til alle fire jobbene er grønne. Gruppen fletter.

### Plan
- Worktree `G74-lund-osen-boerslista`, grenen `story-2-29-hent-boerslista-paa-nytt` fra `df7842b3`.
- Spesifikasjonen: `_bmad-output/implementation-artifacts/spec-2-29-hent-boerslista-paa-nytt.md`.
- Del a: kommandoen `--hent-boerslista`, med 1 kall, på en børsdag bare med minst 20 kall igjen.
- Del b: den ukentlige hentingen i `kjoer`, en dag børsen er stengt, når kurshentingen er ferdig og ikke avbrutt, og den lagrede lista er eldre enn 6 dager eller mangler.
- AHTS i `BRANSJE` som «Energi», under «Lagt til etter kontrollsjekken».

### Resultat
- Spec: `649d63f9`, `dd6ac67c`, `ae3281e3`. Testene først: `2112986e` (18 av 24 feilet før koden). Koden og dokumentene: `92c1922a`.
- Gjennomgangen med fire roller: fem middels funn (BH1/ECH1, VG1, VG2, VG3, AA1) og en rekke lave. Alle står med avgjørelsen i spec-en.
- Rettingene etter svaret kl. 20:45 i `c01f49d4`:
  - en ny liste med under halvparten så mange aksjer som tabellen leses ikke inn;
  - høyst ett forsøk med den ukentlige hentingen om dagen, med merket `siste-ukentlige-forsoek.txt`;
  - en lagret liste med dato fram i tid regnes som gammel;
  - feil i utskriften stopper ingenting;
  - testene fra VG og BH;
  - teksten i hjelpen, README-en, installasjonen og kontrollsjekken.
- Bransjen for AHTS: kontrollsjekken 10.11 brukte ikke ICB fra Euronext, så AHTS beholder «Energi».
- Hele pytest én gang etter rettingene ga 4 feilet, 9155 passert og 33 hoppet over på 1 t 15 min. Alle fire er rettet:
  - `40269b71`: `--les-boerslista` slutter med «0 kall brukt» igjen.
  - `dea06030`: README-raden i `test_readme_runden_9_32`.
  - `bc2696ee`: 2.29 står i `skjermene.md`, og matrisen sier «De 142 andre».
- Etter rettingene passerer testfilene rundt dem: 284 tester, og 155 i `test_docker`. ruff er rent.

### Åpne punkter
- Den nye tickeren foreslås ikke automatisk. En aksje som har byttet ticker, byttes ut for hånd (gruppens svar 19.12 kl. 19:40, videre arbeid).
- Bransjen til nye aksjer slås i dag opp for hånd. Den kan hentes automatisk hvis det finnes en kilde uten ekstra kall (gruppens svar 19.12 kl. 20:45, videre arbeid).
