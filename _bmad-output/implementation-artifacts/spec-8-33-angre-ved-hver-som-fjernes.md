---
title: 'Story 8.33: «Angre» ved hver aksje som står som «Fjernes ved hentingen»'
type: 'feature'
created: '2026-12-05'
status: 'done'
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
`tmp_path`. Antallet som feilet før rettingen, står under.

## Det som ble gjort (05.12)

**Testene først** (`399c0c26`). `tests/test_angre_ved_hver_som_fjernes_8_33.py`
har 14 tester, og 10 av 14 feilet før rettingen (kjørt kl. 20:15 på
`399c0c26`). De fire som besto, vokter det som ikke skal endres: en aksje som
ikke fjernes, har ikke knappen, raden for en aksje som venter, er som før, et
ukjent `tilbake` går til oversikten, og en annen side kan ikke angre. Etter
rettingen består alle 14.

**Rettingen** (`3132d98f`):

- `src/templates/_egne.html`: i kortene per bransje i Min liste står skjemaet
  med «Angre» rett etter statusen «Fjernes ved hentingen …», for hver aksje i
  `egne.fjernes`, egen eller ikke. Id-en er `egne.fjernes[aksje.symbol]`, og
  knappen er `<button type="submit" class="knapp liten" aria-label="Angre at
  <navn> fjernes">Angre</button>`.
- `src/app.py`: `VALG_TILBAKE` har det tredje stedet `folg_flere`,
  `/min-liste#folg-flere`. Ruten `/angre` og `_egne_regnet()` er ikke endret.
  Ruten `/fjern` slår opp i samme ordbok, så den godtar også `folg_flere`;
  ingen mal sender det dit.
- `src/static/stil.css`: `.bransjekortet .bytt-lista form { margin-left: auto; }`,
  så skjemaet står til høyre i raden som «Bytt ut».
- `docs/hjelp.md`, «Hvordan følger jeg andre aksjer?»: en aksje som skal
  fjernes, står i kortene med «Fjernes ved hentingen …» og knappen «Angre»,
  også når den ikke er en av dine egne, og «Angre» angrer hele byttet når
  aksjen ble byttet ut med en annen. `src/hjelpetekster.py` er ikke endret:
  ingen tekst der sier hvem som har «Angre».
- `src/valg.py` er ikke endret.

**Stedene som fikk knappen:** ett, kortene per bransje under «Følg flere
aksjer» i Min liste. Det er det eneste stedet «Fjernes ved hentingen» sto uten
«Angre» (punkt 1 og 2 under «Det som er slått opp»). Tabellen «Dine egne
aksjer» på oversikten hadde knappen fra før og er ikke endret. Aksjesiden og
notatpanelet har en annen setning og er ikke endret (spørsmål 4).

**Avtrykkene og bildene.** De 20 avtrykkene i `tests/test_docker.py` (åtte
ulike verdier) er regnet på nytt, fordi `_egne.html`, `app.py` og `stil.css`
står bak bildene. **Bildene i `docs/appen/` er ikke tatt på nytt.** I stedet
er HTML-en demoen gir, sammenlignet før (`399c0c26`) og etter rettingen for de
åtte adressene bak bildene og for `/folg` og `/ferdig-liste?bransje=Kraft`:
hver side er lik på alt unntatt versjonen i lenken til `stil.css`, og ingen av
sidene har skjemaet. Den nye regelen i stilarket treffer bare et skjema i
kortene, som ikke står i demoen uten et ønske. Det er et resonnement, ikke en
sammenligning av bildene byte for byte, som storyene før har gjort (spørsmål
6). Knappen er heller ikke sett i en nettleser: plasseringen er prøvd som
stilregel og som HTML, ikke målt.

**Føringen** (`873ddc3b`): storyen står i `epics.md` etter 8.32, i
sprintstatusen som `review`, i `docs/skjermene.md` med én linje (165 storyer)
og i `docs/vurderingsmatrise.md` (de 123 andre).

**Det hjelpen sa før** (punkt 8 under «Det som er slått opp»): at aksjene
står i ett kort per bransje «med navnet som lenke til aksjesiden og «Bytt ut»
ved hver». Det stemte ikke for en aksje som fjernes, heller ikke før storyen.

**Testene etter rettingen.** De nære testfilene, kl. 20:17–20:20 med
rettingen i arbeidsmappa, før `3132d98f`: 583 bestått (den nye fila,
`test_docker.py`, `test_valg.py`, `test_din_egen_liste_8_22.py`,
`test_foelg_en_aksje_8_22.py`, `test_vis_meg_rundt_8_26.py`,
`test_statusene_9_27.py`, `test_tatt_inn_9_28.py`, `test_funnene_8_23.py`,
`test_de_15_mest_omsatte_8_28.py`, `test_ruff.py` og
`test_skjermene_9_26.py`). `uv run pytest --dokumentene`, én gang, kl.
20:21–20:38 på `873ddc3b`: 3396 bestått og 20 hoppet over. Hele settet uten
`--dokumentene` er ikke kjørt lokalt; det kjøres i CI på head-en.

## Det som ikke gjøres

- **«Angre alle» bygges ikke.** Se spørsmål 1.
- `angre()` i `src/valg.py` endres ikke, og teksten i `FULL_ANGRE` endres
  ikke. Se spørsmål 2 og 3.
- Aksjesiden og notatpanelet får ikke «Angre». Se spørsmål 4.
- Knappen på oversikten får ikke `aria-label`. Se spørsmål 5.
- Ingen migrering, ingen ny tabell, ingen API-kall og ingen modell.
- Siden «Er du sikker?» for de ferdige listene endres ikke. Forslaget i U144
  om navnet «Bytt hele lista» er ikke besluttet.

*Rettet 2026-12-05 (gjennomgangen, AK2):* testene ble kjørt to ganger før
rettingen, begge med 10 av 14 feilet. Første gang viste klokka 20:14, før
commiten, og det er tallet i commit-meldingen til `399c0c26`. Andre gang, på
den committede fila, viste klokka 20:15 før og etter, og det er tallet over.

## Gjennomgangen med fire roller (05.12)

En egen leser, bare med lesing, gikk gjennom `52ef40c8..7f5daba5` med de fire
rollene: 0 høye funn, 1 på middels og 10 lave. **GT1 står åpent til gruppen
har svart (regel 25), og graden er ikke satt ned.** *Lagt til 2026-12-05:*
gruppen svarte kl. 21:55, se «Svarene 05.12 kl. 21:55» under.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| GT1 | middels | Etter en ferdig liste har ingen ønsker `par`, så taket sjekkes for hvert «Angre» (`angre()` i `src/valg.py` og ruten `/angre`). Er lista på 15 etter «De 15 mest omsatte», går de tre første, og det fjerde sendes til «Følg en aksje» med «Fjern en for å angre dette.». De nye som venter, må angres først, og de har bare knapp på oversikten | Var åpent til gruppen svarte 05.12 kl. 21:55: c, begge. Teksten i avvisningen er rettet (`7dbc13b1`), og «Angre alle» blir en egen story. Taket for hvert «Angre» er som før til da |
| TH2 | lav | Ingen test gikk veien i bestillingen: en ferdig liste, og så «Angre» fra kortene til taket | Rettet: `test_etter_en_ferdig_liste_stopper_angre_ved_taket` låser dagens oppførsel og endres når gruppen har svart på GT1 (`40837fb6`) |
| GT2 | lav | Et dobbelt trykk på «Angre» gir en naken 400, fordi ønsket alt er slettet | Åpent, kan vente (spørsmål 8) |
| GT3 | lav | Ved et bytte sier knappen «Angre at X fjernes», men trykket sletter også ønsket om den nye aksjen | Åpent (spørsmål 9) |
| GT4 | lav | Brukeren kommer tilbake til overskriften over kortene, ikke til kortet | Står: følger av spørsmål 1 |
| GT5 | lav | `/fjern` godtar nå `tilbake=folg_flere` | Rettet: `test_fjern_med_stedet_fra_kortene_gaar_til_den_faste_adressen` låser at målet er den faste adressen, og at en adresse utenfra går til oversikten (`40837fb6`) |
| AK1 | lav | Meldingen «N endringer i lista …» på oversikten har ingen lenke til kortene | Åpent, utenfor bestillingen (spørsmål 10) |
| AK2 | lav | Spesifikasjonen sa kl. 20:15 for testene før rettingen, og commit-meldingen 20:14 | Rettet: linja over sier hva klokka viste de to gangene |
| BL1 | lav | Ingen hadde sett knappen i et smalt kort | Rettet: tre bilder er tatt av demoen med en midlertidig base, se spørsmål 7. Bildene ligger ikke i repoet |
| BL2 | lav | Kommentaren i `_egne.html` sa «samme rute og knapp» | Rettet: «samme rute og skjema …, her med aria-label» (`ddf9e718`). Avtrykkene er regnet på nytt, fordi delmalen er med i dem |
| TH1 | lav | Testen for stilregelen leser bare teksten i stilarket | Står, sagt i docstringen: en svak vakt (`40837fb6`) |

Leseren mener resonnementet om avtrykkene uten nye bilder holder teknisk, men
at gruppen bør si ja til spørsmål 6 uttrykkelig.

Etter rettingene har den nye testfila 16 tester. De nære testfilene, de samme
tolv som over, kl. 20:46–20:48 på `ddf9e718`: 585 bestått.
`uv run pytest --dokumentene` er ikke kjørt på nytt etter gjennomgangen.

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

6. **Skal bildene i `docs/appen/` tas på nytt?** Avtrykkene er regnet på
   nytt, men bildene er ikke tatt på nytt, slik feilmeldingen i
   `tests/test_docker.py` ber om og storyene før har gjort. Grunnen står under
   «Det som ble gjort»: HTML-en demoen gir, er lik før og etter på alt unntatt
   versjonen i lenken til stilarket, og den nye stilregelen treffer ingenting
   i demoen. *Forslag:* la bildene stå. Vil gruppen ha dem tatt på nytt for å
   se at de er like byte for byte, gjøres det før fletting.
7. **Knappen er ikke sett i en nettleser.** Raden i kortet har navnet,
   merkene, statusen og nå knappen, i et kort som kan være 260 px bredt, så
   raden brytes trolig over to linjer. *Forslag:* gruppen ser på Min liste i
   den ekte versjonen når den startes på nytt etter flettingen, eller ber om
   et bilde fra demoen med en aksje satt til å fjernes, før fletting.

*Lagt til 2026-12-05, etter gjennomgangen:*

- **Spørsmål 1 (GT1, middels, åpent etter regel 25).** Veien i bestillingen
  stopper ved taket: etter «De 15 mest omsatte» med 15 i lista går tre «Angre»
  fra kortene, og det fjerde sendes til «Følg en aksje» med «Fjern en for å
  angre dette.». De nye som venter, må angres først, og de har bare knapp i
  «Dine egne aksjer» på oversikten. En test låser det som skjer i dag. **Hva
  velger gruppen?**
  - **a.** Rett teksten i `FULL_ANGRE` nå, i 8.33, så den sier at en aksje som
    venter, kan angres (leserens forslag). Én tekst i `src/valg.py`.
    Testene her bruker konstanten, og `docs/hjelp.md` siterer den ikke.
  - **b.** «Angre alle» som neste story, som i forslaget over, og teksten står
    til da.
  - **c.** Begge: teksten nå og «Angre alle» som neste story.

  Spørsmål 2 og 3 følger av svaret.
- **Spørsmål 6.** Leseren i gjennomgangen mener resonnementet holder teknisk,
  men at gruppen bør si ja uttrykkelig: **står bildene i `docs/appen/` uten å
  være tatt på nytt, ja eller nei?**
- **Spørsmål 7.** Knappen er nå sett i Edge uten vindu, i demoen med en
  midlertidig base og to aksjer satt til å fjernes, ved 1280, 860 og 390 px.
  Ved 1280 og 860 px står navnet og tickeren først, statusen under over to
  linjer («Fjernes ved hentingen i kveld etter kl. / 22.»), og «Angre» på en
  egen linje til høyre. Ved 390 px står statusen på én linje og «Angre» på
  linja under til høyre. Raden er altså tre til fire linjer høy mot én for
  aksjene med «Bytt ut», og ingenting overlapper eller går ut av kortet.
  **Er det godt nok, eller skal statusen kortes eller knappen stå på samme
  linje?** *Forslag:* la det stå. Bildene er ikke lagt i repoet.
8. **Et dobbelt trykk gir en side med bare 400 (GT2, lav).** Andre trykk
   finner ikke ønsket, og `/angre` svarer 400 uten tekst, som på oversikten i
   dag. *Forslag:* send brukeren tilbake til stedet uten feil når ønsket alt
   er borte, i storyen om «Angre alle». Kan vente.
9. **Knappen ved et bytte (GT3, lav).** `aria-label` sier «Angre at X
   fjernes», men trykket angrer hele byttet, så også ønsket om den nye aksjen
   slettes. *Forslag:* «Angre byttet av X» når ønsket har `par`. Det krever at
   `_egne_regnet()` gir malen `par`.
10. **Meldingen øverst har ingen lenke til kortene (AK1, lav, utenfor
    bestillingen).** «N endringer i lista tas i bruk ved hentingen …» sier
    ikke hvor endringene kan angres. *Forslag:* en lenke til
    `/min-liste#folg-flere`, eller ta det med «Angre alle».

### Svarene 05.12 kl. 21:55

Gruppens svar står ordrett i instruksjonen kl. 21:53 i
`docs/ai-prompts/2026-12-05.md`. Én linje per spørsmål:

- **Spørsmål 1.** *Svar 2026-12-05 kl. 21:55 (gruppens svar; rådet anbefalte
  bare a, for å spare kreditt, og gruppen valgte c):* c, begge. Teksten i
  avvisningen rettes nå i 8.33, og «Angre alle» blir en egen story etterpå.
  Rettet i `7dbc13b1`: `FULL_ANGRE` er nå «Appen følger allerede 18 aksjer, som
  er taket. Dette kan angres når du har fjernet en aksje, eller angret en som
  venter. De som venter, står under «Dine egne aksjer» på oversikten.» Teksten
  sier hvor, fordi «Følg en aksje», der den vises, ikke har «Angre».
- **Spørsmål 2.** *Svar 2026-12-05 kl. 21:55 (følger av svar 1):* avvisningen
  vises fortsatt på «Følg en aksje». Det står til storyen om «Angre alle».
- **Spørsmål 3.** *Svar 2026-12-05 kl. 21:55 (følger av svar 1):* teksten er
  rettet nå, se spørsmål 1. Ordlyden er en annen enn forslaget her, fordi
  «angre … for å angre dette» ble uklart, og fordi teksten måtte si hvor.
- **Spørsmål 4.** *Lagt til 2026-12-05 kl. 21:59:* svaret kl. 21:55 nevner
  ikke aksjesiden og notatpanelet. Det står som i forslaget, ikke endret, til
  gruppen sier noe annet.
- **Spørsmål 5.** *Lagt til 2026-12-05 kl. 21:59:* svaret kl. 21:55 nevner
  ikke `aria-label` på knappen på oversikten. Det står som i forslaget, ikke
  endret, til gruppen sier noe annet.
- **Spørsmål 6.** *Svar 2026-12-05 kl. 21:55 (gruppens svar, rådet anbefalte
  det):* bildene i `docs/appen/` kan stå uten å tas på nytt.
- **Spørsmål 7.** *Svar 2026-12-05 kl. 21:55 (gruppens svar, rådet anbefalte
  det):* utseendet i kortet er godt nok, og statusen kortes ikke.
- **Spørsmål 8, 9 og 10.** *Svar 2026-12-05 kl. 21:55 (gruppens svar):* de tre
  lave spørsmålene som kan vente, tas i storyen om «Angre alle». Den kommer
  etter storyen om aksjene som venter og hoppet, og før de små tekstene fra
  testen.

**Etter svarene.** Testen for teksten kom først (`a713600b`): 1 av 17 feilet
før rettingen, kjørt kl. 21:54. Testen fra TH2 er oppdatert i docstringen:
taket er som før, og avvisningen har den nye teksten. Avtrykkene i
`tests/test_docker.py` er regnet på nytt, fordi `src/valg.py` er med i dem.
Ingen andre tester eller dokumenter siterte den gamle teksten:
`docs/hjelp.md` og `src/hjelpetekster.py` har den ikke. De nære testfilene,
de samme tolv, kl. 21:54–21:58 med rettingen i arbeidsmappa, før `7dbc13b1`:
586 bestått. `origin/main` (tre commits i dagsfila) er flettet inn i
`88c6880a`.

*Lagt til 2026-12-06:* på head-en `bdff8357`, etter pausene for kveldsjobben:
de nære testfilene 05.12 kl. 23:51–23:55, 586 bestått, og
`uv run pytest --dokumentene` kl. 23:55–00:20, 3399 bestått og 20 hoppet over.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22),
  og arbeidet skjer i en egen worktree.
- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testene feiler før rettingen (10 av 14; de fire andre vokter det som ikke skal endres)
- [x] AK1–AK7 har hver minst én test, og testene består etter rettingen (14 av 14)
- [x] `docs/hjelp.md` sier hvem som har «Angre»
- [x] Avtrykkene i `tests/test_docker.py` er regnet på nytt (bildene er ikke tatt på nytt, spørsmål 6)
- [x] `ruff check` og `ruff format --check` er grønne (`tests/test_ruff.py` besto)
- [x] `uv run pytest --dokumentene` er kjørt én gang (3396 bestått, 20 hoppet over); hele settet kjøres i CI
- [x] Gjennomgangen med fire roller er tatt (05.12): 0 høye, 1 på middels og 10 lave
- [x] GT1 (middels) er svart på av gruppen 05.12 kl. 21:55 (c), og teksten er rettet (`7dbc13b1`)
- [x] CI er grønn, og PR-en er flettet låst til head-en, senest mandag 07.12 kl. 20:00

## Flettet 06.12

PR #195 er squash-flettet i `34fd1ce1` 06.12 kl. 00:31, låst til head-en `68992544`, etter instruksjonen 05.12 kl. 20:09 og gruppens svar kl. 21:55 i `docs/ai-prompts/2026-12-05.md`. CI var grønn i alle fire jobbene (run 47581973284), med 7000 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen med fire roller hadde 1 på middels (GT1), som gruppen svarte på: teksten i avvisningen ved taket er rettet her, og «Angre alle» blir en egen story, der GT2, GT3, GT4 og AK1 også tas. Bildene i `docs/appen/` står uten å være tatt på nytt, etter gruppens svar. Ingen migrering. Storyen ble bygget av en egen byggeagent etter spesifikasjonen.
