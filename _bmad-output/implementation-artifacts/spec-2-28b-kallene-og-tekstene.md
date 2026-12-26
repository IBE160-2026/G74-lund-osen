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

## Testene (planlagt, skrevet 23.12 i `992a0a6a` og `203cf9dc`)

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

## Gjennomgangen av del 2

*Gjort 24.12, ferdig kl. 23:10:* gjennomgangen hadde fire roller, som for del 1, alle i én agent som bare leste: blind leser BL, kanttilfeller ECH, testene TH og spesifikasjonen AK. Den leste diffene mot `df0290c0` på `12dc4417`, denne spesifikasjonen og koden, uten git, pytest, nett eller `data/`. Resultatet ble ingen funn på høy, tre på middels og 18 lave. De tre på middels er slått opp i koden av økta (kl. 23:11), men ikke kjørt:
- BL1: `docs/hjelp.md` 250 sier både «på en børsdag står «i kveld etter kl. 22» til kl. 23:45» og «selv om statusen sier «i kveld» til midnatt».
- TH1: `tests/test_kallene_og_tekstene_2_28b.py` har ingen ønsker som venter, og `src/markedsoversikt.py` 795 og 799 bruker `behov_foer_kvelden` og `behov`.
- TH2: alle verdiene i `test_uten_en_fil_som_kan_leses` stopper før sjekken i `src/kvotefil.py` 68.

Stiene er relative til worktreen, og linjene gjelder `12dc4417`. Ingenting er rettet før gruppen har svart (regel 25).

*Svaret 24.12 kl. 23:20 (regel 25):* BL1, TH1 og TH2 rettes med testene først, BL2, BL3, AK1, AK3 og BL5 rettes, TH3 (vintertid), TH5 og TH7 får tester, BL4, BL6, ECH1–ECH4, TH4, TH6 og TH8 føres i `issues.md`, og AK2 godtas og nevnes i PR-teksten. Rettingene er gjort 26.12, og utfallet står i tabellen. Avtrykkene i `tests/test_docker.py` regnes på nytt etter rebase på main (svaret 26.12 kl. 08:32).

| Funn | Grad | Hva | Utfall |
|---|---|---|---|

| BL1 | middels | `docs/hjelp.md` 250 sier nå både «i kveld etter kl. 22» til kl. 23:45 og «selv om statusen sier «i kveld» til midnatt». Koden (`src/boersdag.py` 225) bytter dag kl. 23:45, og testen `tests/test_smaa_rettinger_8_54.py` 339 fanger ikke den siste setningen (B9, regel 19) | Rettet i `1356a611`, testen først i `a0691253` (svar 24.12 kl. 23:20) |
| TH1 | middels | Ingen test har ønsker som venter, så `behov` og `behov_foer_kvelden` (`src/app.py` 929–934) er alltid begge 16. Byttes feltene i `src/markedsoversikt.py` 795, 799 eller 809, består alle testene. ECH1 er en slik feil | Rettet i `5d9730cc` (svar 23:20) |
| TH2 | middels | Typesjekken i `src/kvotefil.py` 68 (tall som ikke er heltall, negative tall, tidspunkt uten sone) prøves ikke. Alle verdiene i `tests/test_kallene_og_tekstene_2_28b.py` 312 feiler før den linja nås. §1 og B2 sier «feil typer». Med `"brukt": "20"` uten linja ville stripa og «Oppdatert» forsvinne på alle sidene | Rettet i `dc7a9f4f` (svar 23:20) |
| BL2 | lav | `docs/hjelp.md` 250 sier fortsatt «fra dagen etter «i kveld etter kl. 22»» om «Tatt inn …». Etter svar 3a sier koden «i morgen» fra kl. 23:45 (`kursene_kommer_tekst` i `src/markedsoversikt.py`) | Rettet i `e112b79a` |
| BL3 | lav | `src/hjelpetekster.py` 573 og `docs/hjelp.md` 274 sier at det står «kan hentes nå» når forrige børsdag mangler før kl. 22. Uten kvotefil sier stripa fortsatt «fra kl. 22 i kveld» (B7), og vilkåret er egentlig «ingen vurdering for dagen» | Rettet i `2ee399cd` |
| BL4 | lav | `ctrl_c` i `src/fetch_prices.py` 1271–1275 er sann ved enhver feil fra `_hent_lista_med_kvoten`, ikke bare Ctrl+C. Navnet lover mer enn det betyr | Føres i `issues.md` (svar 23:20) |
| BL5 | lav | Følger av svar 3c og 2a. Før kl. 22 med 0 igjen står både «0 kall igjen i dag …» og «· alle 20 kall er brukt, nye fra kl. 01» i stripa (`src/templates/_ramme.html` 87–89), altså det samme to ganger | Rettet i `e1a00b1d` |
| BL6 | lav | Etter en måling med `--med-bonuskvoten` lagres `brukt` over grensen (`src/omsetning.py` 684), og Innstillinger viser da for eksempel «25 av 20 kall brukt i dag» (`src/markedsoversikt.py` 831). Agenten er usikker på om EODHD teller forbi grensen; testmodellen i `tests/test_omsetning.py` 66–72 gjør det | Føres i `issues.md` (svar 23:20) |
| ECH1 | lav | En dag børsen er stengt bruker stripa `kall.behov`, med ønskene som venter (`src/markedsoversikt.py` 809), men hentingen tar bare ønskene på en børsdag (`src/fetch_prices.py` 2205). Torsdag 24.12, 23.12 mangler, 15 aksjer, 3 Følg venter og 18 igjen: stripa sier «tidligst etter kl. 01», men en henting nå trenger bare 16 | Føres i `issues.md` (svar 23:20) |
| ECH2 | lav | Den midlertidige fila `kvote.json.<pid>.ny` (`src/kvotefil.py` 43): i Docker har to `docker compose run hent` begge pid 1 (`compose.yaml` 61) og deler `ose-db`, så de kan skrive til samme midlertidige fil samtidig | Føres i `issues.md` (svar 23:20) |
| ECH3 | lav | På Windows kan `os.replace` (`src/kvotefil.py` 52) feile mens webserveren leser fila. `_meldt` (`src/fetch_prices.py` 479) gjør at bare én linje skrives ut. Feiler den siste skrivingen, står tallet fra før hentingen | Føres i `issues.md` (svar 23:20) |
| ECH4 | lav | `dato_gmt` tas fra den lokale klokka sist kvoten ble lest (`src/fetch_prices.py` 449–455 og 1925–1932), ikke fra `apiRequestsDate`. En manuell henting kl. 00:58 om vinteren som leser kvoten på nytt etter midnatt GMT, lagrer det nye døgnets tall under gårsdagens dato, og fra kl. 01 regnes alle 20 som ledige | Føres i `issues.md` (svar 23:20) |
| TH3 | lav | Testene for stripa og utskriften (`tests/test_kallene_og_tekstene_2_28b.py` 338–409) gjelder bare september («kl. 02»). Spesifikasjonen krever både vinter og sommer | Test i `2c0ff13c` (vintertid) |
| TH4 | lav | Ingen test har 18 aksjer og 19 kall, som er tabellen for B7 og B8 | Føres i `issues.md` (svar 23:20) |
| TH5 | lav | Raden «ons 24.03.2027 kl. 23:45 → tirsdag 30.03» i eksemplene for B5 er ikke testet | Test i `dd362446` |
| TH6 | lav | Ingen test sjekker at kvoten ikke leses på nytt etter Ctrl+C (`les_paa_nytt=False`, `src/fetch_prices.py` 1289 og 1957). `tests/test_boerslista_8_46.py` 490–493 sjekker bare kallene til lista | Føres i `issues.md` (svar 23:20) |
| TH7 | lav | Grenen «Den kan gjøres etter kl. 22.» i `_kvelden` (`src/fetch_prices.py` 714–715) er ikke testet, bare tilfellet der kallene ikke rekker | Test i `7b712565` |
| TH8 | lav | Vernet i `tests/conftest.py` 322–335 ser bare på `data/db/ose.db`. Nå skriver hver `kjoer` en `kvote.json` ved siden av basen, og en ekte `data/db/kvote.json` ville ikke blitt oppdaget (B9) | Føres i `issues.md` (svar 23:20) |
| AK1 | lav | Regel 21: `kallene_tekst` og `kallene_er_brukt_tekst` (`src/markedsoversikt.py` 818 og 831) skriver tallene uten tusenskille fra `tallformat`. Med en betalt grense står det for eksempel «100000» | Rettet i `0ba81666` |
| AK2 | lav | Regel 8, ikke sjekket med git: ifølge sesjonsloggen samler `d28c7014` banneret, datoen og konstanten (B5, B6 og 1b), og `92892769` Innstillinger, stripa og `docs/hjelp.md` (B3, B4, B7, B8) | Godtatt, og nevnes i PR-teksten (svar 23:20) |
| AK3 | lav | To tekster stemmer ikke lenger: overskriften «Testene (planlagt, ikke skrevet)» (spesifikasjonen 195), og `epics.md` 2479 sier at del 2 «er ikke pushet», som slutter å stemme ved PR-en | Rettet i `af810d10` |
