---
title: 'Story 8.33: «Angre» ved hver aksje som står som «Fjernes ved hentingen»'
type: 'feature'
created: '2026-12-05'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '52ef40c8'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-12-velge-og-bytte-aksjer.md'
  - '{project-root}/docs/ux-logg.md'
---

Skrevet 05.12 kl. 20:13 etter instruksjonen kl. 20:09 i
`docs/ai-prompts/2026-12-05.md` og gruppens svar 05.12 kl. 15:40, som rådet
anbefalte. Spesifikasjonen er første commit på grenen
`story-8-33-angre-ved-hver-som-fjernes`, som står på `52ef40c8`. Storyen går
foran storyen om aksjene som venter (svaret kl. 15:40). Bakgrunnen er U144 i
`docs/ux-logg.md`: i brukertest 2 ble «De 15 mest omsatte» tatt i bruk, sju
aksjer sto som «Fjernes», og bare de egne kunne angres ved raden.

## Storyen

Som **bruker som har satt en aksje til å fjernes** vil jeg kunne angre det ved
aksjen der den står som «Fjernes ved hentingen», også når aksjen ikke er en
jeg har lagt til selv, så jeg ikke mister en aksje fordi knappen mangler.

## Det som er slått opp

Slått opp 05.12 på `52ef40c8`, før noe ble skrevet (regel 3).

1. **«Fjernes ved hentingen» står to steder i malene,** begge i
   `src/templates/_egne.html`, og ingen andre steder under `src/templates/`:
   - Linje 36, tabellen «Dine egne aksjer» på oversikten: bare for egne
     aksjer. Raden har alt «Angre» (linje 39): et skjema med POST til
     `/angre`, `id` lik `rad.oenske` og `tilbake` lik `oversikten`, og knappen
     `<button type="submit" class="knapp liten">Angre</button>`, uten
     `aria-label`.
   - Linje 154, kortene per bransje under «Følg flere aksjer» i Min liste
     (`ul.bytt-lista` i `section.bransjekortet`): alle aksjene appen følger,
     egne og andre. En aksje som fjernes, har bare
     `<span class="status">Fjernes ved hentingen ….</span>`, uten knapp. De
     andre har lenken «Bytt ut».
2. **En aksje som ikke er egen og fjernes, står ikke i «Dine egne aksjer».**
   `_egne_regnet()` i `src/app.py` lager radene bare for aksjene i
   `lager.egne()` og for ønskene om å følge. Den eneste plassen en slik aksje
   står med statusen, er kortene i Min liste. En egen aksje som fjernes, har
   «Angre» på oversikten, men ikke i kortet i Min liste.
3. **Id-en finnes alt i malen.** `_egne_regnet()` gir
   `fjernes = {symbol: ønske-id}` for de ventende ønskene om å fjerne, og malen
   bruker i dag bare nøklene (`aksje.symbol in egne.fjernes`).
4. **Ruten `/angre`** (`src/app.py`) kaller `lager.angre(id)` og sender
   brukeren til `VALG_TILBAKE[tilbake]`, med oversikten når `tilbake` er
   ukjent. `VALG_TILBAKE` har to steder: `oversikten` (`/#dine-egne-aksjer`) og
   `min_liste` (`/min-liste#din-egen-liste`). Kortene står under overskriften
   med id-en `folg-flere`, lenger ned enn `din-egen-liste`.
5. **`angre()` i `src/valg.py`** sletter ønsket og den andre halvdelen av et
   bytte (`par`). Et ønske om å fjerne uten par avvises med
   `ListaErFull(FULL_ANGRE)` når lista med ønskene da ville gått over taket på
   18. Ruten viser avvisningen ved å sende brukeren til `/folg?feil=…`, altså
   siden «Følg en aksje», der teksten står i `<p class="feil" role="alert">`.
   Teksten er «Appen følger allerede 18 aksjer, som er taket. Fjern en for å
   angre dette.» Det er likt for knappen på oversikten i dag.
6. **Aksjesiden** (`src/templates/aksje.html`, ved «Mine notater») har en annen
   setning for en aksje som fjernes: at den fjernes fra lista ved hentingen og
   får ingen nye kurser, så et tenkt kjøp eller salg ikke kan noteres. Den har
   ingen «Angre». Notatpanelet har samme setning som merknad (`src/app.py`).
7. **Meldingen øverst** på oversikten og Min liste (`index.html`,
   `venter-melding`) sier hvor mange endringer i lista som tas i bruk ved
   hentingen. Den har ingen knapp.
8. **`docs/hjelp.md`,** «Hvordan følger jeg andre aksjer?», sier at radene i
   «Dine egne aksjer» har «Angre» eller «Fjern». `src/hjelpetekster.py` har
   ikke ordet «Angre». Hva hjelpen sier om kortene i Min liste, leses ved
   rettingen.
9. **Demoen har ingen ønsker som venter** (`src/demo.py` skriver ikke i
   `oenske`), så ingen aksje står som «Fjernes» i bildene i `docs/appen/`.
   Avtrykkene i `tests/test_docker.py` regnes av alle delmalene (`_*.html`),
   `src/app.py` og stilarket, så de må regnes på nytt når `_egne.html` endres.
10. **Neste ledige nummer i Epic 8** er 8.33: 8.32 er det høyeste i `epics.md`
    og sprintstatusen.

## Det som gjøres

- **Kortene i Min liste** (`_egne.html`, linje 154): en aksje som står som
  «Fjernes ved hentingen», får knappen «Angre» etter statusen, uansett om den
  er egen. Skjemaet er som det på oversikten: POST til `/angre` med `id` lik
  ønsket for aksjen og knappen `class="knapp liten"` med ordet «Angre».
  Knappen har `aria-label="Angre at <navn> fjernes"`, så den sier hvilken
  aksje og begynner med det synlige ordet. Statusen står som før, og «Bytt ut»
  står som før ved aksjene som ikke fjernes.
- **Tilbake til stedet.** Skjemaet sender `tilbake` lik `folg_flere`, og
  `VALG_TILBAKE` får det tredje stedet `/min-liste#folg-flere`, overskriften
  rett over kortene. De to stedene som finnes, endres ikke.
- **Stilen:** skjemaet står til høyre i raden som «Bytt ut» gjør (én regel i
  `src/static/stil.css`).
- **`docs/hjelp.md`** sier at en aksje som fjernes, har «Angre» i Min liste,
  også når den ikke er egen (regel 19, hjelpen er levende).
- **Avtrykkene** i `tests/test_docker.py` regnes på nytt.

### Akseptkriteriene

- **AK1** En aksje i lista som ikke er egen og har et ventende ønske om å
  fjernes, har i kortet sitt i Min liste et skjema til `/angre` med id-en til
  det ønsket, og knappen «Angre» med `class="knapp liten"` og
  `aria-label="Angre at <navn> fjernes"`.
- **AK2** Et trykk sletter ønsket: aksjen står med «Bytt ut» som før, ingen
  rad i `aksje`, `kurs` eller `vurdering` endres, og brukeren kommer til
  `/min-liste#folg-flere`.
- **AK3** En aksje som ikke fjernes, har ikke knappen, og hver aksje som
  fjernes, har sin egen knapp med sitt eget ønske.
- **AK4** Avvisningen ved taket vises som i dag: trykket sender brukeren til
  «Følg en aksje» med teksten i `FULL_ANGRE`, ønsket står, og knappen står
  fortsatt i Min liste.
- **AK5** Radene i «Dine egne aksjer» på oversikten er som før, tegn for tegn
  i skjemaet. En egen aksje som fjernes, har knappen også i kortet i Min liste.
- **AK6** Fjernes en aksje som halvdelen av et bytte, angrer knappen hele
  byttet, som knappen på oversikten gjør.
- **AK7** Demoen virker likt, og uten et ønske har Min liste i demoen ikke
  skjemaet.

## Testene

`tests/test_angre_ved_hver_som_fjernes_8_33.py`, hver med en docstring som
begynner «Ville feilet hvis …». Hver test lager sin egen base under
`tmp_path`. Antallet som feiler før rettingen, føres under.

## Det som ikke gjøres

- **«Angre alle» bygges ikke.** Se spørsmål 1.
- `angre()` i `src/valg.py` endres ikke, og teksten i `FULL_ANGRE` endres
  ikke. Se spørsmål 2 og 3.
- Aksjesiden og notatpanelet får ikke «Angre». Se spørsmål 4.
- Knappen på oversikten får ikke `aria-label`. Se spørsmål 5.
- Ingen migrering, ingen ny tabell, ingen API-kall og ingen modell.
- Siden «Er du sikker?» for de ferdige listene endres ikke. Forslaget i U144
  om navnet «Bytt hele lista» er ikke besluttet.

## Spørsmål til gruppen

1. **Trengs en «Angre alle»?** Etter «De 15 mest omsatte» i brukertest 2 sto
   sju aksjer som «Fjernes», og flere ventet. Med 8.33 er det ett trykk per
   aksje. Rekkefølgen betyr noe: et ønske om å fjerne kan bare angres når
   lista med ønskene da holder seg på 18 eller under (`FULL_ANGRE`), så de
   nye som venter, må angres først når lista er nær taket. En bruker som
   begynner med aksjene som fjernes, kan få avvisningen uten å forstå hvorfor.
   *Forslag:* bygg den som en egen liten story, ikke i 8.33. Knappen «Angre
   alle endringene» står ved meldingen øverst («N endringer i lista tas i bruk
   ved hentingen …») og sletter alle ønskene som venter, i én transaksjon. Da
   er lista den som står i dag, så taket kan ikke brytes og rekkefølgen
   spiller ingen rolle. Det som må endres: én metode i `src/valg.py` (samme
   `DELETE` som `bruk_liste()` alt begynner med, og `_rydd_stjernene()`), én
   rute i `src/app.py`, ett skjema i `index.html` og tester. Ingen migrering.
   Den bør spørre først på en egen side, som «Er du sikker?», fordi den også
   tar bort aksjer brukeren har valgt å følge.
2. **Avvisningen ved taket sender brukeren til «Følg en aksje».** Det er som
   knappen på oversikten gjør i dag, og 8.33 endrer det ikke. Fra kortene i
   Min liste havner brukeren da på en annen side enn den de sto på.
   *Forslag:* la det stå i 8.33. Bygges «Angre alle», kan avvisningen vises
   der brukeren sto i samme story.
3. **Teksten i avvisningen passer dårlig etter en ferdig liste.** «Fjern en
   for å angre dette.» sier ikke at brukeren kan angre en aksje som venter,
   som er det nærmeste etter «De 15 mest omsatte». *Forslag:* «Fjern en,
   eller angre en som venter, for å angre dette.», i storyen om «Angre alle»
   eller for seg. Ikke endret her.
4. **Aksjesiden og notatpanelet.** Setningen om at aksjen fjernes fra lista og
   ikke kan få et tenkt kjøp, har ingen «Angre». Det er en annen setning enn
   statusen «Fjernes ved hentingen», og `/angre` kan ikke sende brukeren
   tilbake til en aksjeside. *Forslag:* la det stå, eller legg til en lenke
   til kortene i Min liste (`/min-liste#folg-flere`) i en senere story.
5. **`aria-label` på knappen på oversikten.** Den nye knappen sier hvilken
   aksje. Knappen i «Dine egne aksjer» sier bare «Angre», og raden gir
   sammenhengen i en tabell. *Forslag:* la den stå, fordi storyen ikke skulle
   endre de egne radene.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22),
  og arbeidet skjer i en egen worktree.
- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] Testene feiler før rettingen (antallet føres)
- [ ] AK1–AK7 har hver minst én test, og testene består etter rettingen
- [ ] `docs/hjelp.md` sier hvem som har «Angre»
- [ ] Avtrykkene i `tests/test_docker.py` er regnet på nytt
- [ ] `ruff check` og `ruff format --check` er grønne
- [ ] Hele settet er kjørt én gang med `--dokumentene`
- [ ] Gjennomgangen med fire roller er tatt, og regel 25 gjelder
- [ ] CI er grønn, og PR-en er flettet låst til head-en, senest mandag 07.12 kl. 20:00
