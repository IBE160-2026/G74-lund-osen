---
title: 'Story 8.45: Stjernen lar siden stå'
type: 'feature'
created: '2026-12-13'
updated: 2026-12-14T23:02
status: 'draft'
route: 'dispatch'
baseline_commit: '36a72fdf'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-13.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-44-funnene-i-den-ekte-versjonen.md'
---

Skrevet 13.12 kl. 14:01 (`date`) på grenen `story-8-45-stjernen`, i en egen
worktree fra `36a72fdf` (`origin/main`). Spesifikasjonen for 8.44 står på
grenen `story-8-44-funnene-i-den-ekte-versjonen`, som ikke er flettet. Basen,
`data/`, `.env` og `_privat/` er ikke rørt. Ingen API-kall og ingenting fra
nettet i testene (AD-8). Sidene i testene er fra demoen i en testbase i
`tmp_path` (regel 22).

## Bakgrunn

AK35 i story 8.44 (beskjeden 11.12 kl. 21:16) skulle gjøre at et trykk på
stjernen lar siden stå der den sto. Stjernen er et skjema med POST til
`/min-liste/merk`, og svaret er 303 til samme side med ankeret `#rad-…`, eller
`#aksjetoppen` når raden blir borte. Nettlesertesten
`test_stjernen_lar_siden_staa` feilet i 1–3 av 8 kjøringer, i CI og lokalt.
Gruppen tok AK35 ut av 8.44 (svar 13.12 kl. 11:30), gjorde det til en egen
story 8.45 (svar kl. 11:40) og ba om at den bygges nå, fra main, og flettes
først etter 8.44 (ønsket kl. 13:55). Rådet anbefalte det.

## Årsaken (analysen 13.12 kl. 11:42)

Lest i koden på `c11b55ce`, ikke prøvd. Skriptet for stjernen nederst i
`src/static/hjelp.js` leser og sletter den lagrede plassen først i et
skjermbilde etter «load» (`requestAnimationFrame(tilbake)`). Testen sender
skjemaet på side 1 før det skjermbildet. Da kan skriptet på side 1 ta plassen
som var ment for side 2, og side 2 blir stående ved ankeret eller øverst.
Virtuell tid i nettleseren uten hode (`--virtual-time-budget=10000`) gjør det
tilfeldig. Det samme kan skje for en bruker som trykker på stjernen før
siden er ferdig lastet.

## Det som ble prøvd i 8.44

Fra «Videre arbeid» og steg 15 i spesifikasjonen for 8.44:

- `ca5e2cc1`: skriptet husker i sessionStorage hvor raden sto, og ruller
  tilbake etter svaret. `e69fe99f`: raden under når raden er øverst.
- `3e266eeb`: plassen rettes igjen etter 50, 150, 300 og 500 ms, til brukeren
  selv ruller eller trykker. CI ga fortsatt 2 av 8 feil.
- `c3ed9664`: testen venter på «load» og så 700 ms. Lokalt 2 av 8 feil. Tatt
  tilbake i `befdb07f`.
- `ad212ffb`: skriptet legger `plass=lagret` i skjemaet, og svaret kommer uten
  ankeret. Tre kjøringer ga 2, 3 og 1 av 8 feil, med siden øverst. Tatt
  tilbake i `87987f84`.
- Uten commit, 13.12 kl. 01:26–01:28: testen venter på «load» før skjemaet
  sendes. 1 av 8 feil, med raden ved ankeret.
- `6599548e`: AK35 tatt ut av 8.44, og stjernen er som på main.

Ingen av forsøkene flyttet lesingen av plassen bort fra skjermbildet etter
«load», og testen ventet på faste tider.

## Akseptkriterier

- **AK1 Siden står (AK35 fra 8.44).** Et trykk på stjernen, inn i eller ut av
  Min liste, på oversikten og i Min liste, lar siden stå der den sto. Raden,
  eller raden over når raden blir borte (raden under når den er øverst), står
  på samme sted i vinduet før og etter trykket (±1 px), og raden står i
  vinduet. Ved 390 og 1280 px, i demoen. *Rader som flytter seg* fordi lista
  sorteres på nytt, står som før. «Lagre og følg med» på aksjesiden lander
  som før (spørsmål 25 i 8.44).
- **AK2 Plassen leses med en gang.** Skriptet leser og sletter plassen i
  sessionStorage med en gang det kjører, ikke etter «load». Det ser bort fra
  en plass som er lagret etter at siden selv ble åpnet
  (`tid >= performance.timeOrigin`), og fra en som er eldre enn 30 s, som før.
- **AK3 Svaret uten anker med skriptet.** Når skriptet har lagret plassen,
  legger det `plass=lagret` i skjemaet, og `/min-liste/merk` sender tilbake
  uten ankeret. Uten skript står ankeret som før: `#rad-…`, eller
  `#aksjetoppen` når raden blir borte.
- **AK4 Plassen rettes på faste tidspunkter.** Plassen rettes når skriptet
  kjører, når skriftene er lastet (`document.fonts.ready`) og ved «load», til
  brukeren selv ruller, trykker eller bruker tastaturet. Ventetidene på
  50–500 ms tas bort.
- **AK5 En test som feiler først.** Ved «load» sender testen stjerneskjemaet
  straks, venter to skjermbilder og sjekker at plassen fortsatt står i
  sessionStorage. Den feiler med AK35-koden fra 8.44 lagt på main.
- **AK6 Stjernetesten venter på skjermbilder.** `test_stjernen_lar_siden_staa`
  fra 8.44 venter på skjermbilder (`requestAnimationFrame` to ganger) i stedet
  for faste tider. Kravet er det samme: ±1 px, og raden står i vinduet.
  *Bygget annerledes, se «Avvik»:* to skjermbilder kommer ikke pålitelig i
  nettleseren uten hode. Begge testene måler neste side ved «load», etter
  skriftene, og igjen 400 ms etter. AK5 sjekker at neste side står riktig,
  som instruksjonen også åpnet for, i stedet for sessionStorage.
- **AK7 24 av 24.** Stjernetestene kjøres 3 × 8 ganger, og alle 24 må bestå.
  Består ikke alle, stopper 8.45, det som er prøvd, føres her, og grenen
  står. Testen gjøres aldri mildere.
- **AK8 Hjelpen stemmer.** `docs/hjelp.md` sier det samme om stjernen som
  appen gjør (regel 19).

## Begrensninger

Regel 8, 16, 21, 22 og 23. Ingen migrering, ingen API-kall, ingen modell og
ingenting fra nettet i testene. Grenen flettes ikke før 8.44 er flettet. Den
legges da oppå main, med hele testsettet og en gjennomgang med fire roller
(ønsket kl. 13:55, steg 3).

*Rettet 2026-12-14 (gjennomgangen, AKF1):* rekkefølgen mellom 8.44 og 8.45 er
fri. Gruppens svar 13.12 kl. 14:00: «Rekkefølgen mellom 8.44 og 8.45 er fri:
den som er grønn først, flettes først etter vilkårene for nattflett, og den
andre legges oppå.» Svaret kl. 18:52 sier det samme: «etter 8.44 eller før,
den som er grønn først». «Grenen flettes ikke før 8.44 er flettet» over, og
«flettes først etter 8.44» under «Bakgrunn», gjaldt før svaret kl. 14:00.
Grenen er lagt oppå main som `story-8-45-stjernen-paa-main`.

## Filene

- `src/static/hjelp.js`: skriptet for stjernen, fra `c11b55ce`, nederst.
- `src/app.py`: `merk()` sender tilbake uten ankeret med `plass=lagret`.
- `tests/test_stjernen_8_45.py`: svaret med og uten `plass=lagret`, og
  nettlesertestene.
- `tests/test_notatpanel_8_27.py`: unntaket for stjernens del, fra `c11b55ce`.
- `tests/test_docker.py`: avtrykkene, regnet ut på nytt, uten nye bilder.
- `docs/hjelp.md`: setningen om stjernen, hvis den ikke stemmer etter
  rettingen.
- *Lagt til 2026-12-14 (gjennomgangen):* `tests/test_hjelpefeltet.py`:
  tiden og stderr i `_kjoer` (TH4).

## Det som er bygget

- `5cd11b62`: skriptet for stjernen fra `c11b55ce` lagt på main, hentet med
  `git show`, ikke flettet, med unntaket i `test_notatpanel_8_27.py`.
- `20a220cb`: testene i `tests/test_stjernen_8_45.py`, som feiler mot
  `5cd11b62`.
- `877a4354`, rettingen: skriptet leser og sletter plassen med en gang det kjører, legger
  `plass=lagret` i skjemaet og retter plassen når det kjører, når skriftene er
  lastet og ved «load». `merk()` i `src/app.py` sender tilbake uten ankeret
  med `plass=lagret`. Ventetidene på 50–500 ms og `requestAnimationFrame` er
  borte fra skriptet. Setningen om stjernen i `docs/hjelp.md` er rettet
  (regel 19, se «Til gruppen»).

*Rettet 2026-12-14 (gjennomgangen, BL5):* hashene over er fra grenen
`story-8-45-stjernen`. Oppå main, på grenen `story-8-45-stjernen-paa-main`,
er de `53d3b2b7` (var `5cd11b62`), `45cfbc3f` (var `20a220cb`) og `ebb5bac7`
(var `877a4354`). `git diff` mellom de gamle og de nye viser ingen forskjell
i `src/static/hjelp.js`, `src/app.py`, `tests/test_stjernen_8_45.py`,
`tests/test_notatpanel_8_27.py` og `docs/hjelp.md`. Kjøringene under ble
gjort på de gamle hashene.

## Den røde kjøringen

13.12 kl. 14:11 (`date`), `tests/test_stjernen_8_45.py` mot `5cd11b62`, med
rettingen lagt til side: 18 feilet og 1 besto (`test_med_ankeret_uten_skriptet`).
I den nye testen (AK5, skjemaet sendt straks ved «load») sto neste side i
alle 8 tilfellene feil: 6 ved ankeret (raden øverst, -1 til -5 px fra
toppen av vinduet, i stedet for 400–417 px) og 2 ved «Aksjene» (212 px i
stedet for 484–499 px). Stjernetesten feilet i alle 8 fordi skriptet ikke la
`plass=lagret` i skjemaet. I 3 av dem sto raden også feil, ved ankeret.

## Kjøringene 3 × 8

13.12 kl. 16:10–16:32 (`date`), på `877a4354`: `tests/test_stjernen_8_45.py`
kjørt 24 ganger etter hverandre, hver med låsen og bare denne fila. Hver
kjøring har 19 tester, 16 av dem i nettleseren. **Alle 24 besto**, 19 av 19
hver gang. 23 kjøringer tok 35–47 s. Den andre i første runde tok 292 s og
besto. Grunnen til at den tok lengre tid, er ikke slått opp.

Før det besto `test_docker.py` (avtrykkene), `test_notatpanel_8_27.py` og
`test_readme.py` med `-k "avtrykk or paa_nytt or skriptet_og_stilen or
readme"`: 88 besto. Hele testsettet og `--dokumentene` er ikke kjørt, fordi
instruksjonen sa bare stjernetestene. Det gjøres når grenen legges oppå main
etter 8.44.

*Rettet 2026-12-14 (gjennomgangen, AKF1):* «etter 8.44» gjaldt før svaret
13.12 kl. 14:00, se «Begrensninger». Hele testsettet kjøres før grenen
flettes, uansett rekkefølge.

## Avvik

- **Testen venter ikke på `requestAnimationFrame` to ganger.** Det ble prøvd
  først. I nettleseren uten hode med `--virtual-time-budget=10000` (som
  `test_hjelpefeltet.py` bruker) kom det første skjermbildet etter 0–860 ms
  virtuell tid, og det andre sjelden. Målt 13.12 kl. 14:05–14:09 med 1, 2,
  3 og 5 skjermbilder etter hverandre: 12 forsøk ga aldri mer enn ett, 12
  forsøk med en prikk som ble endret i hvert skjermbilde ga høyst to, og med
  `--run-all-compositor-stages-before-draw` kom ingen av 6 til tre. En test
  som venter på to
  skjermbilder, blir da hengende til tiden er ute. Det er trolig også grunnen
  til at testen i 8.44 var ustabil: skriptet rettet plassen i et skjermbilde
  etter «load», og det kom når det kom. Testen måler i stedet neste side i
  testskriptets lytter på «load», etter skriftene. Skriptets lyttere er lagt
  til før og går først, så plassen er rettet da. Testen måler også 400 ms
  etter, som i 8.44, så et hopp etterpå blir fanget. Kravet er det samme som
  i 8.44 (±1 px, og raden står i vinduet), nå på to tidspunkter.
  *Rettet 2026-12-14 (gjennomgangen, BL2 og TH3):* «Skriptets lyttere er lagt
  til før og går først» stemmer ikke. Testskriptet står nederst på siden og
  legger til lytteren sin på «load» mens siden leses, før `hjelp.js`, som
  lastes med `defer`, så testens lytter går først. Målingen venter nå én
  `setTimeout`, så den kommer etter skriptets lytter. Kravet er det samme.
- **Tiden for plassen sammenlignes som `aapnet < performance.timeOrigin`,
  ikke `tid >= performance.timeOrigin`.** Med `tid` fra `Date.now()` eller
  `performance.timeOrigin + performance.now()` ble plassen brukt bare
  noen ganger i testen (2 av 16 nettlesertester feilet kl. 14:12, med siden øverst). Med virtuell
  tid går klokka på siden fortere enn `performance.timeOrigin` på neste side,
  så en plass lagret før neste side ble åpnet, så ut som den var lagret
  etter. Skriptet lagrer derfor også når siden der stjernen ble trykket, ble
  åpnet (`aapnet: performance.timeOrigin`), og ser bort fra plassen når den
  ikke er eldre enn siden selv. Det er samme regel: en plass siden har lagret
  selv, er ment for neste side og blir liggende. Grensen på 30 s bruker
  `Date.now()` som før.
- **Feilen kl. 14:18.** Én kjøring av hele fila tok 165 s, og
  `test_stjernen_lar_siden_staa[/-BRFE-1280]` feilet, trolig fordi
  nettleseren ble stående til grensen på 120 s. Utskriften ble ikke tatt
  vare på, så grunnen er ikke slått opp. Den er før de 24 kjøringene og
  telles ikke med i dem.

*Godtatt 13.12 kl. 18:52 (gruppens svar, rådet anbefalte det):* de tre avvikene
over er godtatt.

## Gjennomgangen med fire roller (14.12)

*Lagt til 2026-12-14.* Gjennomgangen av `origin/main..d0a1ef7b` med fire
roller (BL, ECH, TH og AKF), og triagen 14.12 kl. 00:35, avgjorde hva som
bygges. Grenen `story-8-45-stjernen-paa-main` står oppå main. Den flettes ikke
før gruppen har svart på funnene som står åpne (regel 25).

### Funnene som står åpne, som middels

- **ECH1 (= BL1 og AKF2, lav):** når den siste raden i Min liste tas ut, på
  `/min-liste` eller `/?vis=min`, la skriptet `plass=lagret` i skjemaet uten
  en rad å holde fast i, så svaret kom uten anker og siden sto øverst. Det er
  en tilbakegang mot main. Rettingen er bygget (under), og funnet står åpent
  som middels til gruppen har svart.
- **ECH2:** tastaturet og skjermleseren mister plassen. Ikke bygget, se
  forslaget under «Til gruppen».
- **TH1:** tidsvakta, slettingen og grensen på 30 s var bare sjekket med et
  søk i teksten. Testene er bygget, uten endring i koden. Funnet står åpent.
- **TH2 (= AKF3, lav):** at raden over brukes når raden blir borte, og
  `/?vis=min`, var aldri prøvd. Testene er bygget, uten endring i koden.
  Funnet står åpent.

*Besvart 2026-12-14 (gruppens svar kl. 10:50, steg 3, ført kl. 23:03):* «Alle andre åpne spørsmål i 8.44, 8.45, 8.46, 8.47 og 8.48 avgjøres etter forslagene dine.» Forslagene var: ECH1 rettes (bygget), TH1 og TH2 får testene (bygget), og ECH2, tastaturfokuset, bygges ikke og står som forslag under «Til gruppen», som videre arbeid. Setningen i `docs/hjelp.md` står som godkjent 13.12 kl. 18:52. Ingen funn på middels eller høyt står åpne (regel 25). Gruppens svar kl. 22:26 sier at 8.45 flettes bare med main flettet inn og CI grønn i alle fire jobbene.

### Det som er bygget

- `db2e1b68`: testen for den siste raden (ECH1), som feiler mot `d0a1ef7b`.
- `f96f1de8`: uten en rad over eller under lagrer skriptet ingen plass og
  legger ikke `plass=lagret` i skjemaet, så appen sender tilbake med
  `#aksjetoppen` som før 8.45 (ECH1).
- `a4f0e9fd`: testene for plassen som er lagret. En plass fra siden før blir
  brukt og slettet, også når den er 20 s gammel. En som er 31 s gammel, blir
  slettet og ikke brukt. En som er lagret av siden selv, blir liggende.
  Plassen legges i sessionStorage fra et skript i `<head>`, som i
  STRAKS-testen (TH1). Docstringen til tekstsøket lovet mer enn søket
  sjekker, og er rettet (BL3).
- `26d8cb48`: testene for en plass som er lagret for en annen sti, og for en
  side som er åpnet med et anker. Stjernetestene sjekker at skriptet lagrer
  stien (BL4, ECH3). Testene feiler mot `f96f1de8`.
- `8d8da348`: skriptet lagrer stien (`location.pathname`). En plass for en
  annen sti, eller på en side med et anker, slettes og brukes ikke (BL4,
  ECH3).
- `4d94d4da`: stjernetestene og STRAKS-testene tar NLYS ut av Min liste, der
  raden over brukes, og BRFE og NLYS ut av `/?vis=min`. SEND fører hvilken
  nabo testen måler (TH2, AKF3).
- `5d5ad249`: målingen venter én `setTimeout`, til skriptets lytter på «load»
  har gått. En ny test med hjulet prøver AK4 (BL2, TH3).
- `afbeabef`: testen for at andre skjemaer ikke får plassen (TH6).
- `e3945fb7`: `_kjoer` skriver tiden, returkoden og stderr når nettleseren
  feiler eller ikke svarer, og advarer når den bruker over 60 s (TH4).
- `a35ea010`: testen for notatpanelet kutter skriptet ved den første
  overskriften «// Story » etter koden under 8.27, ikke ved stjernen (TH5).
- `655b317f`: Rettet-linjer i epics og sprint-status (AKF1).
- `85844b2b`: TH6 talte med «Lagre og følg med» i notatpanelet, som står i en
  `<template>`. Docstringen til testen med hjulet lovet mer enn testen
  sjekker (se mutantene).

Avtrykkene i `tests/test_docker.py` er regnet ut på nytt i `f96f1de8` og
`8d8da348`, uten nye bilder. Ingen tekst er endret på sidene, i
`docs/hjelp.md`, i README-en eller i PRD-en.

### De røde kjøringene

14.12 (`date`), med låsen. Testfila og skriptet ble hentet fra commiten med
`git show`, og etterpå satt tilbake til head:

- Kl. 01:03, `db2e1b68` (ECH1): 4 av 4 feilet. Skriptet la `plass=lagret` i
  skjemaet. Neste side kunne rulles til ankeret (390–564 px ned).
  Kl. 01:04, med skriptet fra `f96f1de8`: 4 besto.
- Kl. 01:04, `a4f0e9fd` (TH1, ingen endring i koden): 4 besto.
- Kl. 01:04–01:07, `26d8cb48` (BL4): 18 feilet og 11 besto. Tilfellene «en
  annen side» og «med et anker» feilet fordi plassen ble brukt. 15
  stjernetester feilet fordi skriptet ikke lagret stien.
  `test_stjernen_lar_siden_staa[/-BRFE-1280]` feilet fordi nettleseren ikke
  svarte innen 120 s. På stderr, som `_kjoer` nå tar med (TH4), sto: «Failed
  to claim pipe name plugin_browser_pipe_Default_; another process may already
  own it: Ingen tilgang. (0x5)». Det er samme test som feilet 13.12 kl.
  14:18. En annen agent kjørte hele testsettet for 8.44 før kl. 01:03. Om en
  nettleser fra den kjøringen fortsatt var i gang, er ikke slått opp.

### De grønne kjøringene

14.12 (`date`), med låsen:

- Kl. 01:07–01:16, på `655b317f`: `tests/test_stjernen_8_45.py` tre ganger.
  42 besto og 1 feilet hver gang, alltid
  `test_andre_skjemaer_faar_ikke_plassen`. Den feilet på tellingen, ikke på
  plassen: ingen av skjemaene fikk `plass=lagret`. Rettet i `85844b2b`.
- Kl. 01:09: `test_notatpanel_8_27.py`, `test_readme.py` og
  `test_hjelpefeltet.py`: 141 besto. Kl. 01:10: `test_docker.py -k "avtrykk
  or paa_nytt"`: 6 besto.
- Kl. 01:17–01:19, med rettingen i `85844b2b`: TH6 og testen med hjulet
  besto. Deretter besto hele `tests/test_stjernen_8_45.py`, 43 av 43. Ingen
  nettleser brukte over 60 s.

Hele testsettet og `--dokumentene` er ikke kjørt. Instruksjonen sa at bare
de berørte testene skulle kjøres. Kjøringen 3 × 8 fra AK7 er ikke gjentatt
med de nye testene.

### Mutantene

Mutantene ble prøvd 14.12 kl. 01:10–01:13 og kl. 01:17. Hver mutant er én
endring i `src/static/hjelp.js`. Den ble kjørt mot testene på head og så
tatt bort med `git checkout`:

| Mutant | Testene | Utfallet |
|---|---|---|
| Tidsvakta borte (`if (false) lagret = null;`) | plassen som er lagret | 1 feilet: lagret av siden selv |
| Slettingen borte | plassen som er lagret | 5 av 6 feilet |
| Grensen 60 s | plassen som er lagret | 1 feilet: 31 s gammel |
| Grensen 15 s | plassen som er lagret | 1 feilet: 20 s gammel |
| Raden under før raden over | NLYS | 8 av 8 feilet |
| `juster()` med en gang borte | hjulet | **besto** |
| Lytteren på hjulet og de andre stopp-hendelsene borte | hjulet | feilet: siden ble flyttet 80 px tilbake |
| Sjekken av stien borte | plassen som er lagret | 1 feilet: en annen side |
| Sjekken av klassen «stjerne» borte | andre skjemaer | **besto** (kl. 01:17) |

Testen med hjulet skiller ikke mellom rettingen som skjer med en gang, og
rettingen etter skriftene. Trolig var `document.fonts.ready` allerede løst,
så rettingen etter skriftene skjedde før DOMContentLoaded. Docstringen er
rettet. At plassen rettes med en gang, er derfor bare sjekket med tekstsøket
og indirekte med STRAKS-testen. Ingen av de andre skjemaene står i en
tabellrad, så sjekken av klassen er ikke prøvd for seg. Det står i
docstringen.

## Til gruppen

- **`docs/hjelp.md`, avsnittet om Min liste.** Før: «Siden står etterpå ved
  raden, eller ved tabellen når aksjen ble tatt ut av Min liste og raden er
  borte.» Nå: «Siden står etterpå der den sto. Uten JavaScript står den ved
  raden, eller ved tabellen når aksjen ble tatt ut av Min liste og raden er
  borte.» Ingen tekst på sidene er endret.
  *Godkjent ordrett 13.12 kl. 18:52 (gruppens svar).* 8.45 kan flettes i natt
  etter vilkårene fra kl. 12:42, med hele testsettet og gjennomgangen med fire
  roller først.
- *Lagt til 2026-12-14 (gjennomgangen, ECH2, middels, ikke bygget):*
  **Tastaturfokus.** ECH fant at tastaturet og skjermleseren mister plassen:
  svaret kommer uten anker, og skriptet flytter ikke fokus, så neste Tab
  begynner øverst på siden. Det er ikke prøvd i nettleseren i denne økta.
  Forslaget fra ECH: skriptet
  husker om stjerneknappen hadde fokus fra tastaturet (`:focus-visible`) da
  skjemaet ble sendt. På neste side får samme knapp fokus med
  `focus({preventScroll: true})`. Når raden er borte, får knappen i raden over
  fokus, eller `#aksjetoppen`. Det er ikke bygget. Gruppen avgjør om det
  skal bygges i 8.45, senere, eller ikke i det hele tatt. Funnet står åpent som
  middels.
- *Lagt til 2026-12-14 (etter ECH1):* **Setningen i `docs/hjelp.md`.** «Siden
  står etterpå der den sto» stemmer ikke helt når den siste raden i Min liste
  tas ut. Da står siden ved tabellen (`#aksjetoppen`), også med JavaScript.
  Teksten er ikke endret, fordi instruksjonen var at det ikke skulle komme
  ny tekst. Gruppen avgjør om setningen skal få et tillegg.
- *Lagt til 2026-12-14:* **Et mulig blink ved 390 px** (ECH, «defer, ikke
  sett»). Triagen sa at det skulle sjekkes med øynene etter rettingen. Det
  er ikke gjort i denne økta.
