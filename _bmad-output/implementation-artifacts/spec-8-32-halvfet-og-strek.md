---
title: 'Story 8.32: halvfet skrift og strek forklares, og de to tabellene merker likt'
type: 'feature'
created: '2026-12-04'
status: 'done'
route: 'dispatch'
baseline_commit: 'f5e2acdc'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-31-readme-ryddes.md'
---

Skrevet 04.12 etter instruksjonen 03.12 kl. 22:42 i `docs/ai-prompts/2026-12-04.md`
og gruppens svar 03.12 kl. 22:40, som rådet anbefalte. Spesifikasjonen er
første commit på grenen. **Grenen står oppå grenen for 9.31,** fordi 9.31
venter på gruppen og arbeidet går i natt (beskjeden 03.12 kl. 22:50). Ingenting
flettes før 9.31 er flettet.

## Storyen

Som **bruker som ser på tabellen** vil jeg vite hva halvfet skrift og streken
til venstre betyr, og se det samme merket i tabellen i børsometeret, så jeg
ikke må gjette hvorfor noen rader ser annerledes ut.

## Det som er slått opp

Slått opp 04.12 på `f5e2acdc`, før noe ble skrevet (regel 3).

1. **Oversikten og Min liste, siste børsdag** (`src/templates/index.html`,
   `tabellrad`): en rad som skilte seg ut, har klassen `utslag`, og med alle
   sjekkene også `alle`. Stilen (`src/static/stil.css`) gir `tr.utslag td`
   halvfet skrift (600) og høyden 66 px, lys oransje strek på 4 px til venstre,
   og sterk oransje strek ved `tr.utslag.alle`. Det følger designreglene §3,
   linjene 13.10 og 14.10.
2. **Oversikten, en dag valgt med «Velg dag»** (`rad.annen_dag`): raden har
   klassen `gul` når aksjen fikk alle sjekkene siste børsdag. Den gir sterk
   oransje strek, uten halvfet skrift, og 2 av 3 merkes ikke (story 8.17a,
   designreglene §3).
3. **Tabellen i børsometeret** (`src/templates/boersometer.html`): raden har
   klassen `gul` når `rute.ramme == "gul"`, altså alle sjekkene siste børsdag,
   også når en annen dag vises. 2 av 3 gir ingen klasse, og ingen rad er
   halvfet. Kommentaren i malen sier «streken i --oransje ved 3 av 3 siste
   børsdag» (story 8.20b).
4. **«Slik leser du tabellen»** på oversikten har tre punkter: «Signalstyrke»,
   «Retning» og «Selskapsnavnet». Ingen av dem nevner halvfet eller streken, og
   ordet «halvfet» står ikke i `docs/hjelp.md` om tabellen.
5. **«Slik leser du børsometeret»** har punktet «Rammen», som sier at rammen er
   mørk ved 2 av 3 og gul ved 3 av 3 siste børsdag, og at ringen viser det
   samme som i tabellen på oversikten.
6. **Terskelen og antallet sjekker** står i koden: `TERSKEL = 2` i
   `src/signalberegning.py` (`Parametre.terskel`), og malene har
   `parametre.terskel` og `antall_sjekker`.
7. **Neste ledige nummer i Epic 8** er 8.32: 8.31 er det høyeste i `epics.md`
   og sprintstatusen.

## Det som gjøres

- **En ny linje i «Slik leser du tabellen»** på oversikten, rett etter
  «Signalstyrke»: «**Halvfet og strek** Aksjen skilte seg ut, med 2 eller 3 av
  3. Raden står slik også når du sorterer tabellen.» Tallene kommer fra
  `parametre.terskel` og `antall_sjekker`, så linja følger terskelen. Symbolet
  er en liten rad med strek og halvfet skrift, pynt for synet
  (`aria-hidden`), som de andre symbolene i kortet.
- **Tabellen i børsometeret** merker radene som tabellen på oversikten:
  - Siste børsdag, også i en periode som slutter der: `utslag` ved 2 av 3
    (halvfet og lys strek), og `utslag alle` ved 3 av 3 (halvfet og sterk
    oransje strek).
  - En annen dag: som oversikten for en annen dag, altså `gul` ved 3 av 3
    siste børsdag, uten halvfet, og 2 av 3 merkes ikke. Det er som i dag.
  - Høyden på radene endres ikke: `height: 66px` fra `tr.utslag td` gjelder
    ikke tabellen i børsometeret.
- **«Rammen» i «Slik leser du børsometeret»** får én setning: tabellen under
  viser de samme aksjene med halvfet skrift og strek.
- **Samme tekst i demoen og i den ekte versjonen.** Ingenting annet i
  utseendet endres.
- `docs/hjelp.md` og hjelpetekstene sier det samme der de beskriver tabellen.
  `designregler.md` §3 får en datert linje, og `docs/designen.md` en datert
  linje om svaret.
- **Bildene og avtrykkene** tas på nytt der oversikten eller børsometeret
  vises: `docs/appen/`, `docs/appen/mobil/`, `docs/skjermene/`, bildet øverst i
  README-en og bildesiden fra 9.31.
- FR-101 og FR-106 i `prd.md` får det kravet trenger som gjeldende tekst, med
  en Endret-linje i endringsloggen, og sporingen følger.

## Testene

Tester som feiler før rettingen:

- Linja står i «Slik leser du tabellen», rett etter «Signalstyrke», og tallene
  følger terskelen: med en annen terskel sier linja det tallet.
- Symbolet i linja har strek og halvfet skrift, og er skjult for skjermlesere.
- De to tabellene merker de samme radene: for hver aksje i demoen har raden i
  børsometeret samme klasse som raden på oversikten, siste børsdag og en annen
  dag.
- Høyden på radene i tabellen i børsometeret er som før.
- «Rammen» har setningen om tabellen.

## Det som ble gjort (04.12)

**Testene først.** `tests/test_halvfet_og_strek_8_32.py` har 13 tester, og
13 av 13 feilet før rettingen (kjørt kl. 01:59 på `fc53fba6`). Etter rettingen
består alle.

**Koden** (`6d2a73e1`):

- `src/templates/index.html`: linja «Halvfet og strek» rett etter
  «Signalstyrke». Tallene er styrkene fra `parametre.terskel` til
  `antall_sjekker`: «2 eller 3 av 3» med terskel 2, «3 av 3» med terskel 3 og
  «1, 2 eller 3 av 3» med terskel 1. Symbolet er `<span class="radproeve">Aa</span>`
  i et `symbolfelt` med `aria-hidden`.
- `src/templates/boersometer.html`: siste børsdag, også i en periode, har
  raden `utslag` når styrken er på terskelen eller over, og `utslag alle` med
  alle sjekkene, med samme betingelse som oversikten (`parametre.terskel`).
  En annen dag har raden `gul` som før. «Rammen» sier «Tabellen under viser de
  samme aksjene med halvfet skrift og strek.»
- `src/static/stil.css`: `.symbolfelt .radproeve` (halvfet 600 og strek på
  4 px i `--oransje`), og `table.boersometertabell tr.utslag td { height: auto; }`,
  så de 66 px fra `tr.utslag td` ikke gjelder tabellen i børsometeret.

**Seks eldre tester følger endringen:** `_tabellrader` i `test_boersometer.py`
og `test_som_paa_forsiden` i `test_boersometeret_8_20b.py` (klassen på raden),
`test_hver_setning_i_slik_leser_staar_paa_egen_linje` i `test_funnene_8_2b.py`
(fire punkter), to tester i `test_utseende.py` (fire symboler, og fire
`inset 4px` i stilarket) og `test_slik_leser_du_tabellen_har_3_punkter` i
`test_app.py` (`967d9f63`), som hele settet fant.

**Bildene.** Alle de 20 bildene i `docs/appen/` ble tatt på nytt av demoen på
port 8927. 13 var like byte for byte, og sju er byttet: `oversikten-topp-demo.png`,
`oversikten-demo.png`, `boersometeret-demo.png`, `notatpanelet-demo.png`,
`vis-meg-rundt-demo.png`, `mobil/oversikten-390-demo.png` og
`mobil/boersometeret-390-demo.png`. Kortet «Slik leser du tabellen» ble 75 px
høyere, så tabellen på oversikten står 75 px lenger ned ved 1280 px. Høydene i
`tests/test_docker.py` følger: toppen av oversikten 615 → 690,
`HOEYDE_PAA_BILDET` 1864 → 1939, børsometeret 3095 → 3114, oversikten ved
390 px 4773 → 4867 og børsometeret ved 390 px 5103 → 5142. De åtte avtrykkene
er regnet på nytt (20 steder), fordi `stil.css` står bak alle bildene.

**Dokumentene.** `docs/hjelp.md` (`6c911e9b`): linja i kortet, merkingen i
tabellen i børsometeret, som ikke lenger bare har en oransje strek ved 3 av 3,
og setningen i «Rammen». `designregler.md` §3 og `docs/designen.md` har hver
sin daterte linje (`dc4ddbd0`). I `docs/designen.md` står linja etter de seks
daterte punktene, fordi `tests/test_designen_9_30.py` tillater fem eller seks.
Storyen er ført i `epics.md`, sprintstatusen, `docs/skjermene.md` og
`docs/vurderingsmatrise.md` (`9a60ade5`). `src/hjelpetekster.py` er ikke
endret: ingen tekst der ble usann.

*Rettet 2026-12-04:* to punkter under «Det som gjøres» er ikke gjort som de
står, se spørsmål 1 og 2 under: bildene i `docs/skjermene/` er ikke tatt på
nytt, og FR-101 og FR-106 i `prd.md` er ikke endret.

**Hele settet,** én gang, kl. 02:07–02:49 på `9a60ade5`: 7043 bestått, 24
hoppet over og 2 feilet. Den ene var `test_slik_leser_du_tabellen_har_3_punkter`,
som er rettet i `967d9f63` og består (`tests/test_app.py` alene etterpå: 326
bestått sammen med den nye testfila og `test_ruff.py`). Den andre er
`tests/test_notater.py::TestDokumentene::test_readme_og_hjelpen_nevner_notatene`,
som feiler på `f5e2acdc` også, fordi bildetekstene ble flyttet i 9.31. Den er
kjent og rettet på grenen for 9.31, og er ikke rørt her. Hele settet er ikke
kjørt på nytt etter `967d9f63`.

## Det som ikke gjøres

- Rutene, rammene og ringene i selve børsometeret endres ikke.
- Ingen ny migrasjon, ingen API-kall og ingen modell.
- *Lagt til 2026-12-04 (gruppens svar kl. 18:26, spørsmål 6):* en aksje uten
  kurs siste børsdag merkes ikke likt i de to tabellene. Det er et kjent
  unntak, og en test låser det.

## Gjennomgangen med fire roller (04.12)

En egen leser, bare med lesing, gikk gjennom `793e2985..b4616a84` med de fire
rollene: 0 høye funn, 3 på middels (AK1, AK3 og GT1, alle svart på av gruppen
04.12 kl. 18:26) og 18 lave etter id-ene; rapporten sa 13.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| AK1 | middels | Bildene i `docs/skjermene/` er ikke tatt på nytt, og svaret 23.11 kl. 14:49 som det ble vist til, avgjør ikke om bestillingen 03.12 er et ønske om det | Står etter gruppens svar (spørsmål 1): hele siden tas samlet senere. Åpent punkt i `issues.md` |
| AK3 | middels | «Rammen» har en egen setning for en annen dag, som ikke er bestilt | Står etter gruppens svar (spørsmål 3): begge setningene, ført i hjelpen og designreglene med rettet ordlyd (`7215fdb7`, `5b4b3b02`) |
| GT1 | middels | De to tabellene merker ikke likt for en aksje uten kurs siste børsdag | Står som kjent unntak etter gruppens svar (spørsmål 6), låst av en test (`7215fdb7`) |
| GT2 | lav | Volumordet, som «(høyt)», ble halvfett i merkede rader i tabellen i børsometeret | Rettet: `.volumord` har `font-weight: 400` der, og de to bildene av børsometeret er tatt på nytt (`7215fdb7`) |
| TH2 | lav | Radhøyden i tabellen i børsometeret er prøvd som stilregel og sett i bildet, ikke målt i nettleseren | Står: sagt her og i sjekklista |
| TH3 | lav | `test_merkingen_i_boersometeret_foelger_terskelen` prøvde bare terskel 3 | Rettet: terskel 1 prøves også (`7215fdb7`) |
| TH4 | lav | `_tabellrader` i `tests/test_boersometer.py` godtok en hvilken som helst klasse | Rettet: bare `gul`, `utslag` og `utslag alle` (`7215fdb7`) |
| TH6 | lav | Linja i designreglene §3 sa ikke at den endrer 8.20b sin «streken i --oransje ved 3 av 3 siste børsdag» | Rettet: en datert linje i §3 (`5b4b3b02`) |
| AK2 | lav | `epics.md` sa «Oppfyller: FR-101, FR-106», men PRD-en er urørt | Rettet: «Berører: FR-101 og FR-106, som ikke er endret» (`5b4b3b02`) |
| BL4 | lav | `docs/hjelp.md` hadde to «og at» etter hverandre i avsnittet om børsometeret | Rettet: setningen er delt (`5b4b3b02`) |
| AK4 | lav | Streken i symbolet er sterk oransje, og viser bare utseendet for 3 av 3; bestillingen sier ikke farge | Står (spørsmål 4) |
| AK5 | lav | Radene følger `parametre.terskel`, mens rammen og ringen i samme rad bruker antallet sjekker minus én; likt med terskel 2 | Står (spørsmål 5), ført som åpent punkt i `issues.md` |
| AK6 | lav | At radhøyden 66 px ikke gjelder tabellen i børsometeret, er byggerens valg | Står: følger «ingenting annet i utseendet endres», og står i designreglene §3 |
| AK7 | lav | Linja i `docs/designen.md` står som «Lagt til» etter de seks punktene, fordi testen tillater fem eller seks | Står |
| BL1 | lav | «Tabellen under viser aksjene med gul ramme med strek» hadde dobbelt «med» | Rettet (`7215fdb7`) |
| BL2 | lav | Selskapsnavnet er halvfett i alle rader og styrken fet fra før, så «halvfet» skiller bare kurs og endring, og endring og volum i børsometeret | Står: linja er sann, og utseendet endres ikke uten ønske |
| BL3 | lav | Kortet på oversikten er det samme ved «Velg dag», der ingen rad er halvfet | Står: raden har merket «3 av 3 siste børsdag» |
| BL5 | lav | `docs/skjermene.md` sier at bildene viser appen slik den er nå | Står med AK1 |
| GT3 | lav | Linja gir «1, 2 eller 3 av 3» ved terskel 1 og «3 av 3» ved terskel 3; ringen og «Rammen» følger ikke terskelen | Står med AK5 |
| TH1 | lav | Testene brukte bare demoen, som ikke har en aksje uten kurs siste børsdag | Rettet: testen for unntaket bruker en egen base (`7215fdb7`) |
| TH5 | lav | Hele settet var ikke kjørt etter den siste testrettingen og flettingen av 9.31 | Hele settet kjøres i CI på head-en før fletting |

Etter rettingene: den nye testfila har 14 tester. De nærmeste testfilene
er kjørt, ikke hele settet. De to bildene av børsometeret er tatt på nytt,
og de åtte avtrykkene er regnet på nytt, fordi `stil.css` er endret. Bildene
`notatpanelet-demo.png` og `vis-meg-rundt-demo.png` ble ulike byte for byte
da de ble tatt på nytt, selv om oversikten ikke er endret. I bildet av
notatpanelet var forskjellen fokusringen på knappen «Mine notater». De to er
derfor ikke byttet.

## Spørsmål til gruppen

Ingen før byggingen.

*Lagt til 2026-12-04, etter byggingen:*

1. **Skal bildene i `docs/skjermene/` tas på nytt?** Bestillingen og
   «Det som gjøres» sier at bildene tas på nytt der oversikten eller
   børsometeret vises, også i `docs/skjermene/`. Gruppens svar 23.11 kl. 14:49
   (spørsmål 2 i `spec-9-26-skjermene.md`) sier at siden er et bilde av appen
   på `c0192467`, uten avtrykk, og at den tas på nytt når gruppen vil. Bildene
   der er derfor ikke rørt, og 8.32 står på siden med én linje som viser til
   `docs/appen/bilder.md`. *Forslag:* la dem stå, og ta hele siden på nytt
   samlet når gruppen vil, så siden ikke blander bilder fra to commits.
   *Svar 04.12 kl. 18:26 (rådet anbefalte det):* a. Bildene i `docs/skjermene/` står, og hele
   siden tas samlet senere.
2. **Skal FR-101 og FR-106 si noe om halvfet skrift og strek?** Ingen av
   kravene nevner halvfet skrift eller streken i dag, og ingenting i dem ble
   usant: FR-106 sier at siden har «en tabell med de samme tallene».
   `prd.md`, endringsloggen og sporingen er derfor ikke endret. *Forslag:* la
   kravene stå, fordi merkingen er utseende og står i designreglene §3.
   *Lagt til 2026-12-04, etter gjennomgangen:* ikke et avvik fra bestillingen etter gjennomgangen (lav), står.
3. **Setningen i «Rammen» en annen dag.** En annen dag har radene strek uten
   halvfet skrift, så setningen fra bestillingen ville vært usann der. Da
   står «Tabellen under viser aksjene med gul ramme med strek, uten halvfet
   skrift.» *Forslag:* behold.
   *Svar 04.12 kl. 18:26 (rådet anbefalte det):* a. Begge setningene i «Rammen» står, og
   ordlyden en annen dag er rettet til «Tabellen under har strek ved aksjene
   med gul ramme, uten halvfet skrift.» Varianten er ført i `docs/hjelp.md`
   og i designreglene §3 (`7215fdb7` og `5b4b3b02`).
4. **Fargen på streken i symbolet.** Symbolet har streken i sterk oransje
   (`--oransje`), som raden med 3 av 3. Bestillingen sier ikke hvilken farge.
   *Forslag:* behold, fordi den lyse streken synes dårlig i et lite symbol.
   *Lagt til 2026-12-04, etter gjennomgangen:* ikke et avvik fra bestillingen etter gjennomgangen (lav), står.
5. **Rammen i rutene følger ikke terskelen.** `ramme()` i `src/boersometer.py`
   gir mørk ramme ved antallet sjekker minus én, mens radene i tabellen nå
   følger `parametre.terskel` som oversikten. Med terskel 2 er det det samme.
   Rutene og rammene skulle ikke endres i 8.32. *Forslag:* la det stå til
   terskelen eventuelt endres.
   *Lagt til 2026-12-04, etter gjennomgangen:* ikke et avvik fra bestillingen etter gjennomgangen (lav), står.
6. **En aksje uten kurs siste børsdag (GT1, middels).** De to tabellene
   merker ikke likt for en aksje uten kurs siste børsdag. Oversikten bygger
   raden av aksjens nyeste kursdag (`post.nyeste` i `src/markedsoversikt.py`),
   så raden kan ha `utslag`, mens børsometeret gir `uten_data` og ingen
   klasse. Funnet kom i gjennomgangen.
   *Svar 04.12 kl. 18:26 (rådet anbefalte det):* a, et kjent unntak. Det står under
   «Det som ikke gjøres» og i designreglene §3, og
   `test_unntaket_en_aksje_uten_kurs_siste_boersdag` låser det: en testbase
   der én aksje mangler kurs siste børsdag og hadde styrke på terskelen
   dagen før (`7215fdb7`).

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22).
- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testene feiler før rettingen (13 av 13)
- [x] Linja i «Slik leser du tabellen» følger terskelen
- [x] De to tabellene merker de samme radene, med ett kjent unntak: en aksje uten kurs siste børsdag (spørsmål 6)
- [x] Høyden på radene i tabellen i børsometeret er prøvd som stilregel og sett i bildet, ikke målt i nettleseren (TH2)
- [x] Bildene i `docs/appen/` er tatt på nytt, og avtrykkene er regnet ut (`docs/skjermene/` står, spørsmål 1)
- [x] `ruff check` og `ruff format --check` er grønne (`tests/test_ruff.py` besto etter siste commit)
- [x] Gjennomgangen med fire roller er tatt (04.12), og rettingene er gjort
- [x] CI er grønn, og PR-en er flettet låst til head-en, etter 9.31

## Flettet 04.12

PR #192 er squash-flettet i `cba8176d` 04.12 kl. 19:09, låst til head-en `459662f2` (main flettet inn i grenen etter at 9.31 var flettet), etter instruksjonen 03.12 kl. 22:42 og beskjedene 04.12 kl. 18:21 og 18:26 i `docs/ai-prompts/2026-12-04.md`. CI var grønn i alle fire jobbene (run 47392965535), med 6969 bestått og 101 hoppet over i jobben `pytest`. Etter gruppens svar 04.12 kl. 18:26 står bildene i `docs/skjermene/` til siden tas samlet, begge setningene i «Rammen» står, og en aksje uten kurs siste børsdag er et kjent unntak, låst av en test. Gjennomgangen med fire roller hadde 3 på middels, som gruppen svarte på. Ingen migrering. Storyen ble bygget av en egen byggeagent etter spesifikasjonen, på en gren oppå grenen for 9.31.
