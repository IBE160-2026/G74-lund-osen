---
title: 'Story 8.60: tre rettinger på Børsometeret'
type: 'bugfix'
created: '2026-12-28'
updated: '2026-12-29T22:43'
status: 'review'
route: 'dispatch'
baseline_commit: '3be9a348'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-2b-funnene-fra-ux-loggen.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-23-funnene-fra-brukertesten.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/src/boersometer.py'
  - '{project-root}/src/templates/boersometer.html'
---

Skrevet 28.12 kl. 19:14 etter gruppens melding kl. 19:03 i `docs/ai-prompts/2026-12-28.md`.
Grenen er `story-8-60-boersometeret`, fra `origin/main` (`3be9a348`).

*Rettet 2026-12-29:* kode og tester er bygget, se «Bygget 29.12» nederst. Bildene er ikke tatt.

**Status 28.12: draft.** Ingen tester og ingen kode er skrevet, og ingen bilder er tatt. Storyen bygges
sammen med neste bilderunde (D12 i spec-8-59, svaret 28.12 kl. 16:14).

## Hvor punktene står

De tre punktene står i `.logs/marian-osen/issues.md` på grenen `story-8-55-s1-s10` (linje 704–729),
og ikke på main ennå. De er fra 23.12 og ble ført der etter svaret 28.12 kl. 12:20. De lukkes når 8.60
er bygget, etter at 8.55 er flettet og grenen er rebaset. Alle er lave.

Linjenumrene under er slått opp på `origin/main` (`3be9a348`) og må slås opp på nytt etter rebasen.

*Lagt til 2026-12-28 kl. 19:18:* 8.55 ble flettet i `1407fee6` (#264) mens spesifikasjonen ble skrevet, så
punktene står nå på main, i de samme linjene. Linjenumrene er sjekket mot `1407fee6`: `stil.css` 1110–1111 er
nå 1112–1113, og `tests/test_docker.py` 2412 og 2440 er 2416 og 2444. De andre filene og linjene i de tre
punktene er de samme. Grenen er ikke rebaset, og 8.55 er ute av ventelista i E7.

## Storyen

Som **bruker som leser Børsometeret** vil jeg se signalstyrken også i de lave rutene, og forstå ordet
ved volumet og hva rammen gjelder, så kartet sier det samme som tabellen under.

## Punkt 1: «N av 3» mangler i lave ruter

**Hva det er.** En lav rute viser bare tickeren og endringen, mens tabellen under viser styrken.
Gruppen så det 23.12 med «I går» valgt. «I går» er dagknappen når siste børsdag var i går, så det
gjelder siste børsdag og ikke en eldre dag. Høyden på ruta avgjør, ikke knappen.

**Hvor det er:**

| Fil og linje | Hva som skjer |
|---|---|
| `src/boersometer.py` 828–842, `tekstnivaa` | Under 40 px høyde er nivå 0. Under 80 px bredde eller 65 px høyde er nivå 1. Under 126 × 106 px er nivå 2 |
| `src/boersometer.py` 690, `_nivaa_ved` | Styrken kan bare stå på nivå 2 og oppover |
| `src/boersometer.py` 699 og 845–849, `STYRKE` | På nivå 2 kreves 81 × 75 px, regnet for ringen og rammen, også når ruta ikke har dem |
| `src/boersometer.py` 704 og 852–855 | «ikke vurdert» krever 104 × 69 px |
| `src/static/stil.css` 1110–1111, og de samme reglene i de tre andre breddene | Skjuler styrken på nivå 1, og på nivå 2 uten klassen `styrke-N` |

**Regnet ut.** Plassen «N av 3» trenger ved siden av endringen, med tallene fra stilen (0,5 em per
tegn, 14 px styrke, 6 px mellomrom og en endring på åtte tegn). Det er regnet, ikke målt i Edge:

| Ruta | Endringen i 11 px (nivå 1) | Endringen i 14 px (nivå 2) |
|---|---|---|
| 0 eller 1 av 3, uten ramme | 104 × 43 px | 116 × 43 px |
| 2 eller 3 av 3, med ring og ramme | 131 × 57 px | 143 × 57 px |
| «ikke vurdert» | 146 × 43 px | 158 × 43 px |

Demoen har 18 ruter, og kartet har fire bredder. Regnet for siste børsdag og for 1 uke:

| Kartets bredde | Uten styrke, siste børsdag | Får plass ved siden av endringen |
|---|---|---|
| 1008 px (vindu fra 1080 px) | SGNT | SGNT |
| 712 px | TROY, HAVR, BLGT, FJSB, MTFJ, VRDS, SGNT | BLGT, MTFJ, VRDS («ikke vurdert»), SGNT |
| 328 px | ingen | – |
| 288 px | JGRD, TROY, HVLK, MTFJ | MTFJ |

For 1 uke mangler styrken i seks tilfeller i de fire breddene, og alle seks får plass.

De som ikke får plass siste børsdag, er av to slag:
- FJSB og JGRD er høye og smale, 76–77 px, med 1 av 3 uten ramme. De har plass til styrken *under*
  endringen, men grensen på 81 px er regnet for en rute med ring og ramme.
- TROY, HAVR og HVLK har 2 av 3 og mørk ramme, så rammen sier det samme.

**Forslag til retting:**
1. Plassen regnes for hver rute, med rammen og ringen bare når ruta har dem, slik `storplass` alt gjør
   for de store rutene.
2. Styrken står under endringen når høyden holder, og ellers på linja med endringen når bredden holder.
3. Får den ikke plass noen av stedene, er det som i dag: styrken står i lappen ved musa, for
   skjermleseren og i tabellen.
4. «ikke vurdert» følger samme regel (E2).
5. En gul rute en annen dag er som før: styrken står bare sammen med merket «3 av 3 siste børsdag»
   (svaret 04.11 kl. 20:53 og 20:56).

Styrken er fortsatt 14 px i alle rutene, fordi hjelpen sier «like store i alle rutene». Endringen er i
`boersometer.py`, en ny klasse i `boersometer.html` 113 og reglene i `stil.css`.

**Testene som skal feile først**, i en ny fil `tests/test_boersometeret_8_60.py`:
- **T1** `test_styrken_staar_ved_siden_av_endringen_i_en_lav_rute`: 176 × 58 px med 1 av 3 har styrken,
  og 90 × 50 px har den ikke, fordi den verken får plass ved siden av
  eller under. Feiler i dag, fordi ruta på 176 × 58 px er på nivå 1.
- **T2** `test_styrken_under_endringen_regnes_for_ruta_selv`: 76 × 120 px med 1 av 3 har styrken, og med
  2 av 3 og ring har den ikke.
- **T3** `test_sgnt_viser_1_av_3_ved_1280_px`: på siden i demoen, som testen for TROY i
  `tests/test_funnene_8_2b.py` 811.
- **T4** `test_plassen_er_regnet_fra_stilen`: grensene følger tallene i `stil.css`.
- **T5**, vokter: en gul rute en annen dag er uendret.

Disse låser dagens regel og rettes sammen med koden: `tests/test_boersometer.py` 1779–1848 og 1850,
`tests/test_funnene_8_23.py` 205–206 og `tests/test_funnene_8_2b.py` 886–924. T1–T4 måles også i Edge
i bilderunden.

## Punkt 2: «lavt» blir «under vanlig»

**Hva det er.** Et volumforhold rett under 1, for eksempel 0,95, står som «(lavt)», men leses som
vanlig. Gruppen valgte 23.12 (a) at bare ordet byttes. Trinnene og størrelsen på rutene er som før.

**Hvor det er, og forslaget:**

| Fil og linje | I dag | Forslag |
|---|---|---|
| `src/boersometer.py` 73, `VOLUMORD` | «lavt» | «under vanlig» |
| `src/templates/boersometer.html` 182, tabellen | «0,95 (lavt)» | «0,95 (under vanlig)», følger `VOLUMORD` |
| `src/templates/boersometer.html` 133, skjermleseren | «, volum lavt» | «, volum under vanlig», følger `VOLUMORD` |
| `src/hjelpetekster.py` 412–413, «?» ved «Volum mot vanlig» | «Lavt er under 1, vanlig fra 1 til og med 1,5, og høyt over 1,5, som gir utslag på interesse.» | «Under vanlig er under 1, vanlig er fra 1 til og med 1,5, og høyt er over 1,5, som gir utslag på interesse.» |
| `src/omvisning.py` 1195 | «volum mot vanlig: lavt, vanlig eller høyt.» | «volum mot vanlig: under vanlig, vanlig eller høyt.» |
| `docs/hjelp.md` 178 | «lavt under 1, vanlig fra 1 til og med 1,5 og høyt over 1,5» | «under vanlig når det er under 1, vanlig fra 1 til og med 1,5 og høyt over 1,5» |

**Rettet mot `issues.md`:** punktet der sier at `src/hjelpetekster.py` ikke har ordet. Det har det, i
linje 412, og `tests/test_funnene_8_23.py` 247 låser teksten. Begge er med her.

**Testene som skal feile først:**
- **T6** `test_volumordet_under_1_er_under_vanlig`: `VOLUMORD`, tabellen og teksten for skjermleseren, og
  at «lavt» ikke står på siden.
- **T7** `tests/test_funnene_8_23.py` 247 med den nye hjelpeteksten.
- **T8** `tests/test_omvisningen_8_37c.py` 357 med den nye teksten i steg 25.
- **T9** `docs/hjelp.md` har den nye formuleringen (regel 19).

Docstringen i `tests/test_boersometer.py` 243 nevner «1,00 (lavt)» og rettes samtidig.

## Punkt 3: forklaringen «Rammen»

**Hva det er.** Kortet «Slik leser du børsometeret» sier: «Den tykke rammen rundt ruta er mørk ved
2 av 3 på siste børsdag og gul ved 3 av 3 på siste børsdag, også en annen dag.» Det er uklart hva
«også en annen dag» viser til.

**Slik er koden** (`src/boersometer.py` 168–174 og 277–284):
- Rammen viser alltid signalet siste børsdag, også i en periode.
- Med en annen dag valgt står bare den gule, ved aksjene som hadde 3 av 3 siste børsdag.

**Hvor det er:** `src/templates/boersometer.html` 67. `docs/hjelp.md` 178 forklarer rammen med andre
ord. Radene bak «?» øverst (`src/hjelpetekster.py` 379–394) sier «siste børsdag: gul ramme» og
«siste børsdag: mørk ramme». De stemmer og står som før.

**Teksten som er foreslått i `issues.md`** (a):

> Mørk ramme: 2 av 3. Gul ramme: 3 av 3. Rammen viser signalet siste børsdag, også i en periode. Velger
> du en annen dag, står bare den gule, ved aksjene med 3 av 3 siste børsdag.

**Samme tekst med «tykk»** (b, anbefalt):

> Tykk, mørk ramme rundt ruta: 2 av 3. Tykk, gul ramme: 3 av 3. Rammen viser signalet siste børsdag,
> også i en periode. Velger du en annen dag, står bare den gule, ved aksjene med 3 av 3 siste børsdag.

«Tykk» kom med i 8.23 (A4) etter brukertesten 10.11 og skiller rammen fra den tynne rundt hver bransje.
Setningene etterpå om ringen og tabellen står som før.

**Følgen for «Uten ramme»:** kortet slutter med «Uten ramme: 0 av 3 eller 1 av 3.» En annen dag stemmer
ikke det, fordi en aksje med 2 av 3 siste børsdag heller ikke har ramme da (E5).

**Testene som skal feile først:**
- **T10** `tests/test_boersometer.py` 1410–1415, `test_slik_leser_du_boersometeret`, med den nye teksten.
- **T11** `tests/test_funnene_8_23.py` 215, som krever «tykke rammen rundt ruta».
- **T12** `test_rammen_sier_det_samme_en_annen_dag`: teksten er den samme siste børsdag, i en periode og
  en annen dag, og «Uten ramme» følger svaret på E5.
- **T13** `docs/hjelp.md` har ikke lenger «også når du velger en annen dag» om rammen uten å si at bare
  den gule står.

`designregler.md` §3 trenger ingen endring: regelen er den samme, og linja 10.12 der siterer bare
setningene om tabellen, som står som før.

## Bildene som må tas på nytt

Ingen er tatt nå. Fem bilder viser det storyen endrer:

| Bildet | 1: styrken | 2: volumordet | 3: «Rammen» |
|---|---|---|---|
| `docs/appen/boersometeret-demo.png` (1280 px) | ja, SGNT | ja | ja |
| `docs/appen/mobil/boersometeret-390-demo.png` (390 px) | nei, ingen mangler ved 328 px | ja | ja |
| `docs/skjermene/8-6-kartet.png` | ja, SGNT | nei | nei |
| `docs/skjermene/8-6-maal-mot-boersen.png` | nei | nei | ja |
| `docs/skjermene/8-23-boersometeret-tabellen.png` | nei | ja | nei |

- Alle fem er eldre enn demoen med 18 aksjer (8.35) og må tas på nytt også av den grunnen. I fire av
  dem står Matfjord Merkevarer uten kurser.
- Høydene for de to i `docs/appen/` (3114 og 5142 px, `tests/test_docker.py` 2412 og 2440) måles på nytt.
- Avtrykkene i `tests/test_docker.py` regnes på nytt med Rettet-linjer. De andre bildene i `docs/appen/`
  viser andre sider, etter bildetekstene i `bilder.md`.
- Bildetekstene i `docs/appen/bilder.md` og `docs/skjermene.md` leses mot de nye bildene.
- `docs/skisser/2026-11-06/` er skisser fra den dagen og tas ikke på nytt.

## Spørsmålene til gruppen

| | Gjelder | Spørsmålet | Anbefalt svar |
|---|---|---|---|
| E1 | Punkt 1 | Hvor skal styrken stå? a) bare ved siden av endringen i lave ruter, b) også under endringen i smale ruter, med plassen regnet for hver rute | **b.** Da mangler styrken bare i ruter der den mørke rammen sier det samme, i demoen siste børsdag |
| E2 | Punkt 1 | Skal «ikke vurdert» følge samme regel? | **Ja.** Ellers ser en rute uten vurdering ut som en rute uten plass |
| E3 | Punkt 2, tekster | Godkjennes de tre tekstene i tabellen under punkt 2: «?»-teksten, omvisningen og hjelpen? Ordet «under vanlig» er alt valgt | **Ja** |
| E4 | Punkt 3, tekst | Hvilken tekst skal «Rammen» ha, a eller b? | **b**, med «tykk» |
| E5 | Punkt 3, tekst | Skal «Uten ramme: 0 av 3 eller 1 av 3.» stå når en annen dag er valgt? | **Nei, bare siste børsdag og i en periode.** En annen dag stemmer den ikke |
| E6 | Hjelpen, tekster | Godkjennes setningene til `docs/hjelp.md` under? | **Ja** |
| E7 | Rekkefølgen | Når skal 8.60 bygges? | **Etter at 8.55, 8.57, 8.58 og 8.59 er flettet**, med én rebase. 8.55 endrer `stil.css`, `hjelpetekster.py` og `docs/hjelp.md`. Bildene tas til slutt, i samme PR |

**Setningene til `docs/hjelp.md` 178 (E6):**
- Styrken: «Mindre ruter har tickeren og endringen i liten skrift, og styrken under endringen eller ved
  siden av den, der den får plass.» Resten av setningen, om lappen ved musa, står som før.
- Rammen: «Rammen er tykk med en hvit linje innenfor og viser signalet siste børsdag: gul ved 3 av 3 og
  mørk ved 2 av 3. Velger du en annen dag, står bare den gule.»
- Kortet: «Forklaringen «Rammen» sier det samme, og at ringen rundt styrken gjelder siste børsdag.»

## Svarene (gruppens svar 28.12 kl. 19:24)

Alle sju er som anbefalt. Tekstene i E3, E4 b og E6 er godkjent slik de står.

- **E1: b.** Styrken står også under endringen i smale ruter, med plassen regnet for hver rute.
- **E2: a, ja.** «ikke vurdert» følger samme regel.
- **E3: a, ja.** Tekstene med «under vanlig» er godkjent.
- **E4: b.** «Rammen» får teksten med «tykk».
- **E5: b, nei.** «Uten ramme: 0 av 3 eller 1 av 3.» står bare siste børsdag og i en periode.
- **E6: a, ja.** Setningene til `docs/hjelp.md` er godkjent.
- **E7: a.** 8.60 bygges etter at 8.57, 8.58 og 8.59 er flettet, med én rebase og bildene sist i samme PR.

### Sjekkes før PR-en flettes

*Sjekket 29.12:* gruppen leste i demoen og svarte «lest».

- [x] (1) E1 b er regnet ut, ikke målt: se på de smale rutene i appen etter bilderunden, og gå over til a
  hvis det blir trangt.
- [x] (2) E3: bekreft at «under vanlig» er ordet gruppen valgte 23.12.
- [x] (3) E4 b og E6: gruppen leser tekstene i appen og bildene før fletting.

## Det som ikke gjøres

- Trinnene for volumet, størrelsen på rutene, fargene og reglene for rammen er som før.
- Punkt 466 i `issues.md` (rammen bruker antallet sjekker minus én, tabellene terskelen) er ikke med.
- Ingen migrasjon, ingen kall til EODHD, ingen endring i signalet eller KI-tekstene.

## Planen etter svarene

1. Rebase etter E7. Linjenumrene slås opp på nytt.
2. Ett punkt om gangen, med testene først og én commit per punkt: 2, 3 og så 1.
3. Dokumentene: `docs/hjelp.md`, `epics.md`, `sprint-status.yaml` og `docs/skjermene.md`.
4. Gjennomgangen med fire roller. Funn på middels eller høy venter på gruppen (regel 25).
5. Bilderunden, med avtrykkene og høydene til slutt.

## Bygget 29.12 (gruppens meldinger kl. 19:53 og 20:00)

8.59 var ikke flettet, så grenen er rebaset på `d36c9742` og rebases en gang til etter 8.59.
Kode og tester er ferdige for E1–E6, én commit for hvert svar: E3 `c5fa5589`, E4 `2a68e6d3`,
E5 `d39d8523`, E1 `440229fb`, E2 `87e4c9be` og E6 `78f51fd4`.

**Avvik fra det som er regnet ut over:**
- Endringen er halvfet med like brede sifre og er målt til opptil 0,57 em per tegn i Edge, ikke 0,5. Den
  regnes derfor med 0,62 em, som koden alt bruker for halvfet skrift. Plassen ved siden av endringen er
  om lag 10 px bredere enn i tabellen, for eksempel 115 px og ikke 104 for 1 av 3 uten ramme på nivå 1.
- Styrken står under endringen når høyden holder, og på nivå 1 er det nok med 57 px uten ramme. BLGT,
  MTFJ og FJSB (712 px) og SGNT (1008 px) har den derfor under, og SGNT og VRDS ved 712 px ved siden av.
- HAVR får plass ved 712 px: ruta er 81 px bred og trenger 80,4.
- Siste børsdag mangler styrken bare hos TROY (712 og 288 px) og HVLK (288 px), som har den mørke rammen.
- `tests/test_de_smaa_tekstene_8_38.py` låste også setningen om rammen og er rettet med E4.
- Fotnoten om «ikke vurdert» av en annen grunn følger ruta, så den står nå også der VRDS viser det på nivå 1.

**Målt i Edge 29.12:** styrken er inne i ruta, ligger ikke oppå endringen og klemmer den ikke, ved vinduer på
1280, 761, 390 og 320 px, siste børsdag, 1 uke og 05.10 (`test_styrken_er_inne_i_ruta_i_nettleseren`).
Om de smale rutene ser trange ut, må gruppen fortsatt se på (punkt 1 under «Sjekkes før PR-en flettes»).

### Gjennomgangen 29.12 (gruppens melding kl. 20:38)

Fire roller, lest av samme økt som bygget storyen, ikke av egne agenter: kode (K), tester (T),
tilgjengelighet (A) og tekst (X).

| Funn | Nivå | Hva | Utfall |
|---|---|---|---|
| X1 | middels | «?» øverst på Børsometeret (`ramme_moerk` og `ramme_uten` i `src/hjelpetekster.py`) viser «2 av 3 siste børsdag: mørk ramme» og «uten ramme: 0 av 3 eller 1 av 3» også når en annen dag er valgt. Da står bare den gule rammen, og forklaringen på samme side sier det. E5 tok bort den samme setningen der, fordi den ikke stemmer | Rettet etter gruppens svar 29.12 kl. 21:20: en annen dag står bare raden om den gule rammen. Test: `test_hjelpen_om_rammen_har_bare_den_gule_en_annen_dag` |
| T1 | lav | Demoen har ikke alle kombinasjonene av ring, ramme, plass og lang endring, så grensene var ikke målt i nettleseren | Rettet: `test_styrken_faar_plass_i_den_minste_ruta_som_godtas` (`331460c6`) |
| X2 | lav | Omvisningen viser rammene med 2 av 3 og 3 av 3, men sier ikke «siste børsdag» og har ikke «uten ramme». Den sier ikke noe annet enn «?» og hjelpen, bare mindre | Ført i `issues.md` |
| X3 | lav | En annen dag står prøven uten ramme fortsatt ved «Rammen», uten setningen om den | Ført i `issues.md` |
| K1 | lav | I ruter ned mot 50 px kuttes en endring med to sifre før komma med «…», og en med tre går ut i rammen ved 81 px. Det var slik før 8.60, og styrken gjør det ikke verre | Ført i `issues.md` |
| A1 | lav | Større avstand mellom bokstavene (WCAG 1.4.12) er ikke målt for styrken ved siden av endringen | Ført i `issues.md` |

**Det gruppen ba om å få sjekket:**
- **Oppå eller kuttet:** nei. I 420 tilfeller ved de minste størrelsene ruta godtar, var styrken aldri utenfor
  ruta eller oppå endringen (målt i Edge i klassen for det bredeste kartet). Sidene er målt ved fire bredder.
- **«lavt» om volumet:** står ikke igjen i `src/`, `docs/hjelp.md` eller README-en, bare i kommentarer i
  `boersometer.py` og `ki_prompt.py`. Demoens KI-tekster er ikke søkt i.
- **«Rammen» og «Uten ramme»:** forklaringen og hjelpen sier det samme. «?» gjør det også etter X1,
  og omvisningen sier mindre (X2).
- **Rådordene:** `tests/test_raadordene_9_12.py` er grønn (4 tester). Den leser malene, hjelpetekstene og
  omvisningen.
- **Skjermleseren:** rekkefølgen i ruta er symbolet, endringen og styrken, som for øyet.

**Mutantene**, én om gangen mot `tests/test_boersometeret_8_60.py`, alle fanget og satt tilbake med `git checkout`:

| Mutant | Svar | Tester som feilet |
|---|---|---|
| Endringen regnet med 0,4 em ved siden av styrken | E1 | 2 |
| Høyden av ringen teller ikke | E1 | 2 |
| «ikke vurdert» får aldri plass | E2 | 2 |
| «lavt» tilbake i `VOLUMORD` | E3 | 1 |
| «Rammen» sier at begge rammene står en annen dag | E4 | 3 |
| «Uten ramme» også en annen dag | E5 | 1 |
| Endringen klemt til 7 px høyde i det smale kartet | målingen | 3 |
| Styrken trukket 12 px inn over endringen i det bredeste kartet | målingen | 1, bare den nye testen (T1) |

Før gjennomgangen ble fire til prøvd: rammen regnet for alle rutene, bredden av endringen utelatt, styrken bare
på nivå 2, og linja uten rutenett. De ble fanget, men den siste først bare av testen som leser stilen. Derfor
ble målingen gjort strengere i `0d7eb09c`, og da ble den fanget i nettleseren også.

**Rebaset 29.12 på `67d0adbe`** (8.59 flettet), med tellingene 196 storyer og «De 154 andre». Commitene fikk nye
navn, og navnene over er byttet til de nye. Lista gammel → ny står i loggen 850.

**Lagt til 29.12 (gruppens ønske kl. 22:37):** i kolonnen «Volum mot vanlig» i tabellen står tallene under
hverandre, og ordet står venstrestilt rett etter, i samme celle (`fe1c8728`). Streken for en aksje uten tall står
også under tallene. `test_tallene_i_volumkolonnen_staar_under_hverandre` måler det i nettleseren ved 1280, 761 og
390 px. Den feilet på koden før endringen, der høyrekantene sto opptil 103 px fra hverandre.

**Bildene:** de fem er tatt på nytt 29.12, 3524 px høyt ved 1280 px og 5591 px ved 390 px. Bildene av oversikten og
aksjesiden trenger bare nye avtrykk, fordi HTML-en er lik main.

**Avtrykkene** i `tests/test_docker.py` er regnet på nytt på 20 steder. **Gjenstår:** hele settet i CI, og flettingen.
