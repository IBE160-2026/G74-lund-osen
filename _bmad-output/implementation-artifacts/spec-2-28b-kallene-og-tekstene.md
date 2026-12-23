---
title: 'Story 2.28, del 2: Kallene som er igjen, og tekstene om neste henting'
type: 'feature'
created: '2026-12-23'
updated: '2026-12-23T23:56'
status: 'in-progress'
route: 'dispatch'
baseline_commit: 'df0290c0'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28-siste-boersdag-naar-appen-aapnes.md'
  - '{project-root}/src/boersdag.py'
  - '{project-root}/src/markedsoversikt.py'
  - '{project-root}/src/fetch_prices.py'
  - '{project-root}/src/omsetning.py'
  - '{project-root}/src/app.py'
  - '{project-root}/start/legg-inn-kveldshentingen.ps1'
  - '{project-root}/docs/hjelp.md'
---

Skrevet 23.12 (`date`, se `updated`) på grenen `story-2-28-del-2` i worktreen
`G74-lund-osen-2-28-del2`, fra `origin/story-2-28-siste-boersdag` (`df0290c0`). PR #258
(del 1) var åpen da grenen ble laget. Del 2 kan ikke flettes før del 1 er flettet.

**Status: ready-for-dev.** Alle fire spørsmålene er besvart: 1b (gruppens svar 23.12
kl. 22:48), og 2a, 3a og 4a (kl. 21:42). Testene ble skrevet først.
*Lagt til 2026-12-23 (`date`, se `updated`):* status er in-progress. Koden og `docs/hjelp.md` er
skrevet. De andre dokumentene, hele settet og gjennomgangen gjenstår.
*Lagt til 2026-12-23, senere samme kveld (gruppens svar kl. 23:52):* PRD-en med endringsloggen, `epics.md`,
`sprint-status.yaml`, `EXPERIENCE.md` og hjelpen ved «Oppdatert» er oppdatert. Hele settet og
gjennomgangen gjenstår. Basen, `data/` og `.env` er ikke lest, og ingen API-kall er gjort.

Denne fila gjelder AK5, AK6, AK12 og AK14 i
[spesifikasjonen for 2.28](spec-2-28-siste-boersdag-naar-appen-aapnes.md), som står urørt.
Akseptkriteriene her heter B1–B9, så de ikke blandes med AK1–AK14 der. Filnavnet har
`2-28b` fordi `tests/test_kvalitetssikring.py` krever at to spesifikasjoner ikke har samme
merkelapp. Det har ikke noe med navnet på worktreen `G74-lund-osen-2-28b` å gjøre, som er del 1.

## Storyen

Som **bruker** vil jeg se hvor mange kall som er brukt i dag, og når nye kurser og
endringene i lista mi tidligst kommer, så siden ikke lover en henting som ikke kan skje.

## Slik virker det i dag (slått opp på `df0290c0`)

- **Tre tekster sier når noe kommer**, og de regnes hver for seg:

  | Tekst | Hvor | Funksjonen |
  |---|---|---|
  | **Stripa**: «nye kurser fra kl. 22 i kveld» | bak «Oppdatert …» (`_ramme.html` 87) | `boersdag.neste_henting`, `neste_henting_tekst` |
  | **Banneret og statusene**: «1 endring i lista venter på hentingen i kveld etter kl. 22.» | `index.html` 166, `_egne.html`, `aksje.html`, `folg.html` | `boersdag.neste_henting_av_oensket`, `oensket_hentes_tekst` |
  | **«Tatt inn. Kursene kommer ved hentingen …»** | `_egne.html` 41, `aksje_uten_kurser.html` 35 | `kursene_kommer_tekst` |

- **Banneret** sier «i kveld» til midnatt på en børsdag (`src/boersdag.py` 205–).
- **Ønskene tas før kvoten sjekkes.** `ta_i_bruk_oenskene` (`src/fetch_prices.py` 2119) går
  før kvotesjekken (2324). En kveldshenting med for få kall endrer altså lista, men henter
  ingen kurser. Banneret stemmer derfor uansett kvoten, og AK14 trenger ikke kvotefila.
- **Stripa kjenner ikke kvoten.** Den sier «nye kurser kan hentes nå» etter kl. 22 også når
  kallene er brukt. Den kjenner heller ikke del 1: før kl. 22 sier den «fra kl. 22 i
  kveld», selv om forrige børsdag mangler og kan hentes nå.
- **Kvoten leses fire steder** med `/api/user` (gratis) i `fetch_prices.py`: hentingen (2303),
  nytt forsøk (2671), hovedindeksen alene (2870) og lista over Oslo Børs (1271). I tillegg
  leser målingen den i `omsetning.py` (510). Ingenting lagres. Hentingen leser bare **før**
  kallene, så det tallet er utdatert når hentingen er ferdig.
- **Kl. 23:45** står i dag som `KL_23_45` i `src/omsetning.py` 94, og som utregnet tid i
  `start/legg-inn-kveldshentingen.ps1`: første start 22:15, hvert 30. minutt i 1 time og 35
  minutter. `_tidene()` i `tests/test_kveldshenting.py` regner ut tidene av skriptet.
- **Docker:** `app` i `compose.yaml` monterer bare `data/db`. En fil rett i `data/` kan verken
  skrives av `hent` (skrivebeskyttet rot) eller leses av `app`.

## Løsningen

### 1. Kvotefila

- Fila er `data/db/kvote.json`, ved siden av basen, fordi Docker bare deler den mappa.
  Stien regnes av basens sti (`base_sti.parent / "kvote.json"`). En test med basen under
  `tmp_path` får dermed fila samme sted, og ingen test kan treffe `data/` ved et uhell.
- Innholdet er fire felt: `sjekket` (UTC), `dato_gmt`, `brukt` og `grense`. Navn, e-post,
  nøkkel og bonuskvoten lagres ikke.
- Hentingen og målingen skriver den etter hver vellykket lesing av `/api/user`. Etter
  kallene leser hentingen `/api/user` én gang til (gratis), så tallet er det etter
  hentingen. Feiler den lesingen, lagres tallet fra før pluss kallene kjøringen brukte.
- Fila skrives til en midlertidig fil og byttes inn med `os.replace`, så siden aldri leser en
  halv fil. En feil i skrivingen gir én linje i utskriften og endrer verken hentingen eller
  koden den slutter med.
- Webserveren leser bare fila og gjør ingen nettkall (AD-10). Mangler den, er den ødelagt
  eller har den feil typer, vises siden som i dag, uten tall.
- Demoen henter aldri og viser ikke kvoten.

### 2. Kallene på siden (AK5)

- **Innstillinger**, alltid i den ekte versjonen, under en egen overskrift «Kall til EODHD».
- **Stripa**, bare når kallene er brukt opp (svar 3c).
- Nye kall kommer ved midnatt GMT, vist i norsk tid: kl. 01 om vinteren og kl. 02 om
  sommeren. Klokkeslettet regnes, det skrives ikke fast.
- En lesing fra et tidligere døgn i GMT vises aldri som dagens.

### 3. Banneret og statusene (AK14)

- `SISTE_KJOERING = time(23, 45)` i `src/boersdag.py`. `omsetning.py` bruker den i stedet
  for sin egen `KL_23_45`, så klokkeslettet står ett sted i Python-koden.
- På en børsdag fra og med kl. 23:45 gir `neste_henting_av_oensket` neste børsdag.
- Teksten nevner aldri nattkjøringen, fordi appen ikke vet om den er installert, og fordi
  en henting om natta ikke tar ønskene (svar 2a).

### 4. Stripa og utskriften (AK6 og AK12)

- Stripa sier bare «kan hentes nå» når en henting nå faktisk ville hentet noe.
- Etter en henting om morgenen sier stripa og utskriften at kveldens henting ikke har nok
  kall, og når dagens kurser tidligst kommer.

## Akseptkriteriene

- **B1 (kvotefila):** etter en henting, et nytt forsøk, en henting av bare indeksen, en
  henting av lista over Oslo Børs og en måling har `kvote.json` ved siden av basen tallene
  etter siste kall. Fila har bare de fire feltene. En kjøring som ikke leser kvoten, rører
  ikke fila.
- **B2 (feil i fila):** kan fila ikke skrives, går hentingen som før, med samme kode. Kan
  den ikke leses, svarer alle sidene 200 uten tall.
- **B3 (Innstillinger):** siden viser kallene som er brukt, grensen, når det sist ble
  sjekket, og når nye kall kommer. Er lesingen fra et tidligere døgn i GMT, står det bare
  når den sist ble sjekket.
- **B4 (stripa, kallene):** tallet står i stripa bare når kallene er brukt opp i dette
  døgnet i GMT.
- **B5 (banneret):** på en børsdag fra kl. 23:45 til midnatt sier banneret og statusene
  neste børsdag. Før kl. 23:45 er teksten som i dag.
  *Rettet 2026-12-23 (gruppens svar kl. 22:48, 1b):* er dagen mer enn tre dager fram, står datoen bak ukedagen, i
  banneret, statusene og stripa, også på dager børsen er stengt. Her sto «og på dager
  børsen er stengt er teksten som i dag».
- **B6 (konstanten):** `SISTE_KJOERING` er lik den siste tiden `_tidene()` regner ut av
  `legg-inn-kveldshentingen.ps1`. Testen feiler når bare ett av stedene endres.
- **B7 (stripa, ærlig status):** stripa sier «kan hentes nå» bare når dagen mangler, klokka
  tillater det, og kallene rekker etter siste lesing. Før kl. 22 gjelder det forrige
  børsdag, og bare når den dagen ikke har noen vurdering, som i del 1. Er kvoten ukjent,
  sier stripa det samme som i dag.
- **B8 (etter en morgenhenting):** stripa og utskriften sier hvor mange kall som er igjen,
  hvor mange kveldens henting trenger, og at dagens kurser tidligst kommer ved neste
  henting etter kl. 01 (kl. 02 om sommeren).
- **B9 (rammene):** ingen test går på nett eller skriver utenfor `tmp_path`. Webserveren
  importerer ikke `fetch_prices` og skriver ikke kvotefila. Ingen migrasjon.
  `docs/hjelp.md` sier det samme som koden, og ingen av tekstene nevner nattkjøringen.

## Eksemplene

### Banneret (B5)

Dagene er slått opp med `neste_boersdag` i `src/boersdag.py`.

| Når (norsk tid) | I dag | Etter del 2 |
|---|---|---|
| Man 21.12 kl. 23:44 | «i kveld etter kl. 22» | «i kveld etter kl. 22» |
| Man 21.12 kl. 23:45 | «i kveld etter kl. 22» | «i morgen etter kl. 22» |
| Tir 22.12 kl. 00:01 | «i kveld etter kl. 22» | «i kveld etter kl. 22» (den nye dagen) |
| Fre 18.12 kl. 23:45 | «i kveld etter kl. 22» | «mandag etter kl. 22» |
| **Ons 23.12 kl. 23:45** | «i kveld etter kl. 22» | **«mandag 28.12 etter kl. 22»** |
| Tor 24.12 kl. 12:00 (stengt, fire dager fram) | «mandag etter kl. 22» | «mandag 28.12 etter kl. 22» |
| Fre 25.12 kl. 12:00 (stengt, tre dager fram) | «mandag etter kl. 22» | «mandag etter kl. 22» |
| Ons 30.12 kl. 23:45 | «i kveld etter kl. 22» | «mandag 04.01.2027 etter kl. 22» |
| Ons 24.03.2027 kl. 23:45 (før påske) | «i kveld etter kl. 22» | «tirsdag 30.03 etter kl. 22» |
| Lør og søn | neste børsdag | uendret |

*Rettet 2026-12-23 (gruppens svar kl. 22:48, 1b):* raden for 24.12 sa «uendret, se spørsmål 1», og raden for 25.12
er lagt til. Stripa følger samme regel: ons 23.12 kl. 23:00, når dagen er hentet, sier den
«nye kurser fra mandag 28.12 kl. 22», der den i dag sier «mandag kl. 22».

### Kallene i Innstillinger (B3) og stripa (B4)

| Siste lesing | Siden vises | Innstillinger | Stripa |
|---|---|---|---|
| 16 av 20, tir 22.12 kl. 22:20 | tir kl. 22:30 | «16 av 20 kall brukt i dag (sist sjekket kl. 22.20). Nye kall fra kl. 01.» | ingen tall |
| 20 av 20, tir 22.12 kl. 22:50 | tir kl. 23:00 | «20 av 20 kall brukt i dag (sist sjekket kl. 22.50). Nye kall fra kl. 01.» | «alle 20 kall er brukt, nye fra kl. 01» |
| den samme | ons 23.12 kl. 00:30 (fortsatt 22.12 i GMT) | som over | som over |
| den samme | ons 23.12 kl. 01:00 (nytt døgn i GMT) | «Kallene er ikke sjekket i dag. Sist sjekket tirsdag 22.12 kl. 22.50.» | ingen tall |
| 20 av 20, en dag i juli | samme kveld | «… Nye kall fra kl. 02.» | «… nye fra kl. 02» |
| ingen fil | når som helst | «Kallene er ikke sjekket ennå. De sjekkes ved neste henting.» | ingen tall |

*Merk:* målingen av omsetning bruker alle kallene som er igjen. Går kveldsjobben som den
skal, er kallene derfor brukt opp etter målingen, og tallet står i stripa til kl. 01 eller 02.
Det følger av svar 3c.

### Stripa (B7 og B8), med 18 aksjer, altså 19 kall

| Tilfellet | I dag | Etter del 2 |
|---|---|---|
| Tir kl. 10, mandag er hentet i går kveld, 0 av 20 brukt | «nye kurser fra kl. 22 i kveld» | uendret |
| Tir kl. 10, mandag mangler, 0 brukt | «nye kurser fra kl. 22 i kveld» | «nye kurser kan hentes nå» |
| Tir kl. 10, mandag ble hentet i dag, 19 brukt | «nye kurser fra kl. 22 i kveld» | «1 kall igjen i dag, og kveldens henting trenger 19. Dagens kurser kommer tidligst ved neste henting etter kl. 01.» |
| Tir kl. 22:30, tirsdag mangler, 0 brukt | «nye kurser kan hentes nå» | uendret |
| Tir kl. 22:30, tirsdag mangler, 19 brukt | «nye kurser kan hentes nå» | «nye kurser tidligst etter kl. 01, når det er nye kall» |

Utskriften etter en morgenhenting (`_kvelden` i `fetch_prices.py`) sier i dag «Er det ikke
nok igjen av dagens, bruker den 0 kall». Den får tallet som er igjen, og «kl. 01» eller
«kl. 02» i stedet for bare «ved midnatt GMT».

## Testene (planlagt, ikke skrevet)

- **Ny fil** `tests/test_kallene_og_tekstene_2_28b.py`: hver rad i tabellene over med klokka
  stilt, om vinteren og om sommeren, og kvotefila i hvert tilfelle i B1 og B2.
- **Grensene:** kl. 23:44 og 23:45, og midnatt GMT i begge tidene av året.
- **B6** gjenbruker `_tidene()` fra `tests/test_kveldshenting.py`.
- **Tester som må endres**, fordi de holder på dagens tekst:
  - `tests/test_statusene_9_27.py`: raden torsdag 12.11 kl. 23:59 venter «i kveld». Den blir
    fredag og «i morgen».
  - *Rettet 2026-12-23 (gruppens svar kl. 22:48, 1b):* «mandag» 24.12 i `tests/test_statusene_9_27.py`, og «mandag» 23.12 og
    24.12 i `tests/test_neste_henting.py`, blir «mandag 28.12».
  - `tests/test_smaa_rettinger_8_54.py`: krever «hele dagen til midnatt» i `docs/hjelp.md`.
- Bare de berørte testfilene kjøres mens kveldsjobben går. Hele settet kjøres før PR-en.

## Dokumentene (når det bygges)

- `docs/hjelp.md`: banneret under «Hvordan følger jeg andre aksjer?» («hele dagen til midnatt»
  blir «til kl. 23:45», med eksempelet «mandag 28.12»), «Hva er «Innstillinger»?» og
  «Når kan jeg hente?». Den siste har også en setning om stripa.
- `src/hjelpetekster.py`: teksten «Neste henting:» ved «?».
- `prd.md`: FR-110 (kallene i Innstillinger) og NFR-01, med en datert linje i
  `prd-endringslogg.md` under «Endringer etter 12.11» (regel 19).
- `EXPERIENCE.md` og `epics.md` (2.28, del 2), `sprint-status.yaml`, `docs/skjermene.md` hvis
  det tas bilder, og README-en hvis noe den sier, endres.

## Det som ikke er med

- **ECH3** (to morgenstarter samtidig), AK2 og nattkjøringen hører til del 3.
- TH3 og TH4 fra gjennomgangen av del 1 står i `issues.md`.
- Når ønskene tas, endres ikke. Bare teksten om det endres.
- `TIDSGRENSE`, bonuskvoten, AD-7 og basen er som før.

## Spørsmålene

*Gruppens svar 23.12 kl. 21:42 og 22:48:* 1b, 2a, 3a og 4a.

**1. Når skal datoen stå bak ukedagen?**

I dag skriver `_dagen_som_tekst` bare ukedagen når dagen er under en uke fram. 23.12 til 28.12
er fem dager, så dagens regel gir «mandag», ikke «mandag 28.12». Tabellen under AK14 sier både
«mandag 28.12» og at ordlyden er som i dag, og de to går ikke sammen.

- **a)** Bare i banneret og statusene, på en børsdag fra kl. 23:45, når neste børsdag er mer
  enn tre dager fram. Fredag gir fortsatt «mandag». Alt annet er uendret, som tabellen sier.
- **b)** Overalt når dagen er mer enn tre dager fram, også i stripa og på stengte dager.
  Torsdag 24.12 får da også «mandag 28.12». Teksten blir lik 23.12 og 24.12, men radene
  «uendret» i tabellen under AK14 og flere tester endres.

*Anbefaling:* b. Med a står det «mandag 28.12» onsdag kveld og bare «mandag» torsdag.

**2. Når skal stripa si at kveldens henting ikke har nok kall?**

Svar 3c viser kallene i stripa bare når de er **brukt opp**. Etter en morgenhenting er de
sjelden det: 16 av 20 med 15 aksjer og 19 av 20 med 18. Kveldens henting får likevel 0 kall,
og AK12 sier at siden skal si det.

- **a)** Stripa sier det når kallene som er igjen, ikke rekker til neste henting og dagens
  kurser mangler (B8). Selve tallet «alle 20 kall er brukt» følger fortsatt 3c.
- **b)** Bare i Innstillinger og utskriften. Stripa følger 3c ordrett, og sier da «nye
  kurser fra kl. 22 i kveld» selv om det ikke stemmer.

*Anbefaling:* a.

**3. Skal «Tatt inn. Kursene kommer ved hentingen …» følge de samme reglene?**

Den teksten (story 9.28) sier også «i kveld etter kl. 22» til midnatt fra dagen etter at aksjen
ble tatt inn, og den kjenner ikke kvoten. AK14 nevner banneret og statusene, men ikke denne.

- **a)** Ja, bare klokka: fra kl. 23:45 sier den «i morgen etter kl. 22». Den gjelder også i
  helgen, fordi et nytt forsøk kan hente aksjen da.
- **b)** Nei, den tas i en egen sak og føres i `issues.md`.

*Anbefaling:* a. Det er samme feil og samme konstant.

**4. Kvotefila i `data/db/`, ikke rett i `data/`?**

Instruksjonen sier «en fil under data/». `data/db/kvote.json` er under `data/`, men i samme
mappe som basen. Rett i `data/` virker den ikke i Docker uten å endre `compose.yaml`.

- **a)** `data/db/kvote.json`.
- **b)** `data/kvote.json`, og ingen kall på siden i Docker.

*Anbefaling:* a. Fila er ikke basen, og `ose.db` røres ikke av den.
