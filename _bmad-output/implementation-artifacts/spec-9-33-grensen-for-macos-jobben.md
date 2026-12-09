---
title: 'Story 9.33: jobben for dobbeltklikket i CI tåler køen for macOS'
type: 'chore'
created: '2026-12-04'
status: 'done'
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

Slått opp 04.12 kl. 22:35–23:53 og 05.12 kl. 00:10–00:25 med `gh run view`, `gh run list` og `gh api`,
bare med lesing (regel 3).

1. **Grensen i dag:** jobben `dobbeltklikk` i `.github/workflows/tester.yml`
   har `timeout-minutes: 15`, uendret siden jobben kom 24.10 (`afbc0af9`).
   Jobbene `pytest` og `docker` har også 15. Fire steg i `dobbeltklikk` har
   10, to har 5, og de to stegene som starter demoen, har ingen egen grense.
2. **28 kjøringer på main** fra 28.10 til 04.12 har jobben
   `dobbeltklikk (macos-latest)` avbrutt uten at et steg startet, i første
   forsøk. Lista står under. Den er laget 05.12 ved å gå gjennom alle 730
   kjøringene på main siden jobben kom 24.10: hver kjøring som er rød, eller
   som har mer enn ett forsøk, er åpnet. I alle 28:
   - ble jobben avbrutt 900–909 sekunder etter at den ble opprettet
     (25 av dem etter 900–902 sekunder, og tre fra 02.11 etter 901, 904 og 909);
   - fikk jobben aldri en maskin (`runner_name` er tom), har 0 steg og ingen
     logg, så faulthandler skrev ingen stakk;
   - var jobbene `pytest`, `docker` og `dobbeltklikk (windows-latest)` grønne;
   - sier merknaden på jobben, der den er lest (de to fra 04.12 og PR #188
     01.12): «The job was not acquired by Runner of type hosted even after
     multiple attempts», og «Due to capacity constraints, jobs targeting
     macOS arm64 runners may experience longer queue times.»
   24 av de 28 står røde. Fire ble grønne da de ble kjørt på nytt: to fra
   03.11 og 10.11, og de to fra 04.12.
   *Rettet 2026-12-05 (gjennomgangen, TH1):* her sto 22 kjøringer fra 03.11,
   og 900–902 sekunder. Lista manglet fire røde fra 28.10 og 02.11 og to som
   var kjørt på nytt til grønt.
3. **De to kjøringene 04.12** (`b4b07318` og `1ec2b1b4`) ble kjørt på nytt én
   gang hver etter gruppens svar, og ble grønne. For `1ec2b1b4` sto jobben i
   kø i 10 minutter og 3 sekunder og kjørte så på 33 sekunder. De 24 eldre
   røde kjøringene kjøres ikke på nytt (gruppens svar 04.12 kl. 23:40).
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

- **For at grensen stopper jobben:** 28 av 28 stopper på eller like etter
  grensen, 900 sekunder, og utfallet er «cancelled». Hva utfallet er når en
  tidsgrense slår til, er ikke slått opp.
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
- De to stegene som starter demoen, får `timeout-minutes: 10`, og steget som
  henter koden, får 5, så hvert steg i jobben har sin egen grense på høyst 10
  minutter, og en start som henger, fortsatt stoppes raskt. Dette er utover
  bestillingen, som bare nevner grensen for jobben. På macOS kjører høyst fire steg,
  altså høyst 30 minutter, så minst 15 minutter er igjen til køen.
- `pytest` og `docker` står med 15.
- En ny testfil, `tests/test_grensen_for_macos_jobben_9_33.py`, som feiler før
  rettingen.

## Det som ikke gjøres

- De eldre røde kjøringene kjøres ikke på nytt.
- **Ulempen med 45 minutter:** teller grensen køen, kan en PR vente opptil 45
  minutter på et rødt utfall fra macOS-jobben, mot 15 før.
- Ingen kode i `src/`. Ingen annen jobb endres.

## De 28 kjøringene

«Kjøringen nå» er utfallet 05.12 kl. 00:20. Tidene er UTC, én time bak norsk tid.

| Opprettet (UTC) | Commit | Run | Avbrutt etter | Kjøringen nå |
|---|---|---|---|---|
| 28.10. kl. 21:15 | `8d3399c4` | 40770456862 | 901 s | rød |
| 02.11. kl. 16:45 | `7b65f514` | 41484523094 | 909 s | rød |
| 02.11. kl. 20:42 | `6748dc18` | 41521734925 | 904 s | rød |
| 02.11. kl. 21:21 | `3a08a419` | 41527682565 | 901 s | rød |
| 03.11. kl. 15:26 | `d8524821` | 41663954267 | 901 s | rød |
| 03.11. kl. 18:36 | `978bd1ab` | 41695429612 | 901 s | grønn etter forsøk 2 |
| 03.11. kl. 21:21 | `dc027575` | 41721045399 | 901 s | rød |
| 03.11. kl. 21:39 | `e440ef51` | 41723824787 | 901 s | rød |
| 05.11. kl. 20:07 | `5790b7c4` | 42100385641 | 901 s | rød |
| 05.11. kl. 20:08 | `5c44bc62` | 42100641724 | 901 s | rød |
| 06.11. kl. 16:04 | `01061e70` | 42249007483 | 900 s | rød |
| 06.11. kl. 19:05 | `bf63527c` | 42276594778 | 901 s | rød |
| 10.11. kl. 17:09 | `71a9d262` | 42862061350 | 901 s | grønn etter forsøk 2 |
| 11.11. kl. 19:28 | `e5268b30` | 43087489643 | 901 s | rød |
| 16.11. kl. 15:22 | `c2adf7f5` | 43895649397 | 901 s | rød |
| 17.11. kl. 16:20 | `9bf8769e` | 44124625237 | 902 s | rød |
| 17.11. kl. 21:09 | `e5673cbb` | 44176806683 | 901 s | rød |
| 24.11. kl. 14:03 | `609f555b` | 45409917296 | 901 s | rød |
| 30.11. kl. 16:27 | `77e2d3c7` | 46462154884 | 901 s | rød |
| 30.11. kl. 20:03 | `8e7cf187` | 46501940477 | 902 s | rød |
| 30.11. kl. 20:43 | `d67519f0` | 46509179183 | 901 s | rød |
| 01.12. kl. 17:09 | `93b265d1` | 46699731631 | 901 s | rød |
| 01.12. kl. 19:37 | `38aba09e` | 46728421236 | 900 s | rød |
| 01.12. kl. 20:03 | `4a9866b2` | 46733273445 | 902 s | rød |
| 01.12. kl. 20:13 | `0e46bed0` | 46735278491 | 901 s | rød |
| 01.12. kl. 20:40 | `1575db4c` | 46740438666 | 901 s | rød |
| 04.12. kl. 19:41 | `b4b07318` | 47410949338 | 900 s | grønn etter forsøk 2 |
| 04.12. kl. 20:19 | `1ec2b1b4` | 47417445516 | 900 s | grønn etter forsøk 2 |

## Gjennomgangen med fire roller (05.12)

En egen leser, bare med lesing og med oppslag hos GitHub, gikk gjennom `39f4c1d2..8a9b2d6d`: 0 høye, 1 på
middels og 9 lave. Leseren etterprøvde åtte av kjøringene, alle tallene i punkt 3–5, og punkt 6 om dokumentene,
som holder.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| TH1 | middels | Lista hadde 22 kjøringer og manglet seks: fire røde fra 28.10 og 02.11, og to som var kjørt på nytt til grønt | Rettet: alle 730 kjøringene på main siden 24.10 er gått gjennom, og lista har 28, med utfallet nå |
| TH2 | lav | «cancelled» som «det en tidsgrense gir» var ikke slått opp | Rettet: står som ikke slått opp |
| TH3 | lav | Beskjedene kl. 23:03 og 23:40 sto ikke i en dagsfil | Føres i dagsfila 05.12 på main før flettingen |
| TH4 | lav | Klokkeslettet for oppslagene gikk forbi første commit | Rettet |
| GT1 | lav | Steget som henter koden, hadde ingen egen grense, så en henging der ville vart 45 minutter | Rettet: 5 minutter, og testen krever grense på hvert steg. En eldre test i `tests/test_dobbeltklikk.py` talte to steg med 5 minutter og teller nå tre; den feilet da rettingen ble pushet i `0d38d245`, fordi commiten gikk selv om testen var rød, og ble rettet i commiten etter |
| GT2 | lav | En PR kan vente opptil 45 minutter på rødt | Står, ført under «Det som ikke gjøres» |
| GT3 | lav | Én test feilet før rettingen med en feil i testen, ikke en påstand, og én lovet mer enn den holdt | Rettet |
| BL1 | lav | `docs/skjermene.md` sa «tidsgrensen for én jobb» | Rettet: «tidsgrensene i én jobb» |
| BL2 | lav | Tittelen lover mer enn det som er bevist | Står: «Ikke bevist» står i spesifikasjonen, kommentaren og `epics.md` |
| AK1 | lav | Stegene fikk egen grense, som ikke er bestilt | Står, sagt under «Det som gjøres» og i Utført-linja |

## Spørsmål til gruppen

Ingen før gjennomgangen.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testfila feilet før rettingen: 4 av 5 (den femte holder at `pytest` og `docker` står med 15)
- [x] Jobben har 45 minutter, og hvert steg som kjører noe, har høyst 10 (`tests/test_dobbeltklikk.py` og den nye fila: 86 bestått og 7 hoppet over)
- [x] Gjennomgangen med fire roller er tatt 05.12: 0 høye, 1 på middels, som er rettet, og 9 lave
- [x] CI er grønn, og PR-en er flettet låst til head-en, etter brukertest 2
- [x] Etter flettingen: første macOS-jobb som står i kø over 15 minutter, er ført her med utfallet

*Lagt til 2026-12-09 (`date`; tidene fra `gh run view` og GitHubs API, i norsk tid):* den første macOS-jobben etter flettingen som sto i kø over 15 minutter, var i run 47853197037 (PR #201, 8.35) 07.12. Den ble satt i kø kl. 16:22:10 og avbrutt kl. 16:37:11, etter 15 minutter og 1 sekund, uten at et steg startet. Fra 07.12 til 09.12 ble 21 macOS-jobber avbrutt slik, etter mellom 15 minutter og 1 sekund og 16 minutter og 8 sekunder i kø, alle uten steg. De fire som er slått opp, har GitHubs merknad «The job was not acquired by Runner of type hosted even after multiple attempts». Blant dem er fem forsøk på PR #206 (run 48343568988) 09.12, avbrutt kl. 17:15:54, 18:14:13, 18:30:04, 18:45:49 og 19:01:02; det sjette forsøket fikk maskin kl. 19:06:37 og var grønt kl. 19:06:59. Kjøringene på main etter flettingen av PR #205 (run 48343456021, kl. 17:00:20–17:15:21) og på `5ed12c52` (run 48371419575, kl. 19:14:38–19:29:40) ble avbrutt på samme måte. Ingen jobb ble avbrutt ved grensen på 45 minutter, og ingen av jobbene som fikk maskin, hadde stått i kø over 15 minutter (lengst 14 minutter og 2 sekunder). Utfallet er det «Vurderingen» kaller at GitHub gir opp: jobben avbrytes etter om lag 15 minutter i kø selv om `timeout-minutes` er 45, så grensen på 45 minutter hindret ikke avbruddet. Det som har hjulpet, er å kjøre jobben på nytt.

*Svar 2026-12-05 kl. 14:22 (gruppens svar, rådet anbefalte det; instruksjonen 06.12 kl. 22:14 i `docs/ai-prompts/2026-12-06.md`):* grensen på høyst 10 minutter for hvert steg i macOS-jobben blir. Den var ikke bestilt (AK1 i gjennomgangen), og står nå etter gruppens svar.

## Flettet 05.12

PR #194 er squash-flettet i `373a5697` 05.12 kl. 15:18, låst til head-en `db3e9221`, etter at brukertest 2 var tatt, som beskjeden 04.12 kl. 23:03 i `docs/ai-prompts/2026-12-05.md` sier. CI var grønn i alle fire jobbene (run 47446989826), med 6974 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen med fire roller hadde 1 på middels, som er rettet. Om grensen teller tiden i køen, er ikke bevist: punktet om den første macOS-jobben som står i kø over 15 minutter, står åpent i «Kontroll».
