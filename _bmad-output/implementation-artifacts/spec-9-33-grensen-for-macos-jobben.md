---
title: 'Story 9.33: jobben for dobbeltklikket i CI tåler køen for macOS'
type: 'chore'
created: '2026-12-04'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '39f4c1d2'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/.github/workflows/tester.yml'
---

Skrevet 04.12 kl. 23:53 etter beskjedene 04.12 kl. 23:03 og 23:40 i dagsfila og
gruppens svar 04.12 kl. 23:02 og 23:40, som rådet anbefalte. Spesifikasjonen er
første commit på grenen. Storyen flettes etter brukertest 2.

## Storyen

Som **gruppe som leser CI for main** vil vi at jobben for dobbeltklikket på
macOS ikke blir avbrutt mens den står i kø for en maskin, så en rød kjøring
betyr at noe faktisk feilet.

## Det som er slått opp

Slått opp 04.12 kl. 22:35–23:55 med `gh run view`, `gh run list` og `gh api`,
bare med lesing (regel 3).

1. **Grensen i dag:** jobben `dobbeltklikk` i `.github/workflows/tester.yml`
   har `timeout-minutes: 15`, uendret siden jobben kom 24.10 (`afbc0af9`).
   Jobbene `pytest` og `docker` har også 15. Fire steg i `dobbeltklikk` har
   10, to har 5, og de to stegene som starter demoen, har ingen egen grense.
2. **22 kjøringer på main** fra 03.11 til 04.12 har jobben
   `dobbeltklikk (macos-latest)` avbrutt uten at et steg startet. Lista står
   under. I alle 22:
   - ble jobben avbrutt 900–902 sekunder etter at den ble opprettet;
   - fikk jobben aldri en maskin (`runner_name` er tom), har 0 steg og ingen
     logg, så faulthandler skrev ingen stakk;
   - var jobbene `pytest`, `docker` og `dobbeltklikk (windows-latest)` grønne;
   - sier merknaden på jobben, der den er lest (04.12 og PR #188 01.12): «The
     job was not acquired by Runner of type hosted even after multiple
     attempts», og «Due to capacity constraints, jobs targeting macOS arm64
     runners may experience longer queue times».
3. **De to kjøringene 04.12** (`b4b07318` og `1ec2b1b4`) ble kjørt på nytt én
   gang hver etter gruppens svar, og ble grønne. For `1ec2b1b4` sto jobben i
   kø i 10 minutter og 3 sekunder og kjørte så på 33 sekunder. De eldre
   kjøringene er ikke kjørt på nytt (gruppens svar 04.12 kl. 23:40) og står
   røde.
4. **Det samme på en gren:** PR #188 (run 46653628697, 01.12) hadde macOS-jobben
   avbrutt på samme måte, og besto da den ble kjørt på nytt.
5. **Andre røde kjøringer på main** blant de siste 500, som ikke er dette: seks
   der `pytest` feilet (07.11–13.11) og én der `dobbeltklikk (windows-latest)`
   feilet (03.11). De er ikke en del av storyen.
6. **Dokumentene:** søkt 04.12 i README-en, `docs/kvalitetssikring.md`,
   `docs/vurderingsmatrise.md`, `docs/innlevering.md`, `docs/reflection-log.md`
   og `epics.md` etter påstander om at CI var grønn for hver commit på main.
   Ingen slik påstand er funnet. README-en sier at CI kjører ved hver push, og
   det stemmer. Der dagsfilene, spesifikasjonene og `epics.md` sier «CI var
   grønn» sammen med en av commitene i lista, gjelder det kjøringen på
   head-en til PR-en før flettingen, med run-id, ikke kjøringen på main
   etterpå. Sesjonsloggen 03.11 (`.logs/marian-osen/980-…`) sier alt at
   macOS-jobben på `dc027575` ble avbrutt etter 901 s med 0 steg.

## Vurderingen: ikke bevist

- **For at grensen stopper jobben:** 22 av 22 stopper på grensen, 900
  sekunder, og utfallet er «cancelled», som er det en tidsgrense gir.
- **Mot:** merknaden er GitHubs melding om at ingen maskin tok jobben, ikke
  meldingen om at tidsgrensen er brukt opp, og grensen har aldri hatt en annen
  verdi, så historikken har ingen kjøring som skiller de to forklaringene.
- **Det som vil vise det:** etter endringen er en macOS-jobb som står i kø
  lenger enn 15 minutter og så kjører, et bevis for at grensen var grunnen.
  Blir en jobb fortsatt avbrutt uten steg etter om lag 15 minutter, er det
  GitHub som gir opp, og endringen hjelper ikke. Blir den avbrutt uten steg
  etter den nye grensen, teller grensen køen, men køen var lengre.

## Det som gjøres

- `timeout-minutes` for jobben `dobbeltklikk` heves fra 15 til 45, med en
  kommentar om hvorfor.
- De to stegene som starter demoen, får `timeout-minutes: 10`, så hvert steg
  som kjører noe i jobben, har sin egen grense på høyst 10 minutter, og en
  start som henger, fortsatt stoppes raskt. På macOS kjører høyst tre slike
  steg, altså høyst 25 minutter, så minst 20 minutter er igjen til køen.
- `pytest` og `docker` står med 15.
- En ny testfil, `tests/test_grensen_for_macos_jobben_9_33.py`, som feiler før
  rettingen.

## Det som ikke gjøres

- De eldre røde kjøringene kjøres ikke på nytt.
- Ingen kode i `src/`. Ingen annen jobb endres.

## De 22 kjøringene

| Opprettet (UTC) | Commit | Run | Avbrutt etter |
|---|---|---|---|
| 03.11. kl. 15:26 | `d8524821` | 41663954267 | 901 s |
| 03.11. kl. 21:21 | `dc027575` | 41721045399 | 901 s |
| 03.11. kl. 21:39 | `e440ef51` | 41723824787 | 901 s |
| 05.11. kl. 20:07 | `5790b7c4` | 42100385641 | 901 s |
| 05.11. kl. 20:08 | `5c44bc62` | 42100641724 | 901 s |
| 06.11. kl. 16:04 | `01061e70` | 42249007483 | 900 s |
| 06.11. kl. 19:05 | `bf63527c` | 42276594778 | 901 s |
| 11.11. kl. 19:28 | `e5268b30` | 43087489643 | 901 s |
| 16.11. kl. 15:22 | `c2adf7f5` | 43895649397 | 901 s |
| 17.11. kl. 16:20 | `9bf8769e` | 44124625237 | 902 s |
| 17.11. kl. 21:09 | `e5673cbb` | 44176806683 | 901 s |
| 24.11. kl. 14:03 | `609f555b` | 45409917296 | 901 s |
| 30.11. kl. 16:27 | `77e2d3c7` | 46462154884 | 901 s |
| 30.11. kl. 20:03 | `8e7cf187` | 46501940477 | 902 s |
| 30.11. kl. 20:43 | `d67519f0` | 46509179183 | 901 s |
| 01.12. kl. 17:09 | `93b265d1` | 46699731631 | 901 s |
| 01.12. kl. 19:37 | `38aba09e` | 46728421236 | 900 s |
| 01.12. kl. 20:03 | `4a9866b2` | 46733273445 | 902 s |
| 01.12. kl. 20:13 | `0e46bed0` | 46735278491 | 901 s |
| 01.12. kl. 20:40 | `1575db4c` | 46740438666 | 901 s |
| 04.12. kl. 19:41 | `b4b07318` | 47410949338 | 900 s |
| 04.12. kl. 20:19 | `1ec2b1b4` | 47417445516 | 900 s |

## Spørsmål til gruppen

Ingen før gjennomgangen.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testfila feilet før rettingen: 4 av 5 (den femte holder at `pytest` og `docker` står med 15)
- [x] Jobben har 45 minutter, og hvert steg som kjører noe, har høyst 10 (`tests/test_dobbeltklikk.py` og den nye fila: 86 bestått og 7 hoppet over)
- [ ] Gjennomgangen med fire roller er tatt
- [ ] CI er grønn, og PR-en er flettet låst til head-en, etter brukertest 2
- [ ] Etter flettingen: første macOS-jobb som står i kø over 15 minutter, er ført her med utfallet
