---
title: 'Story 9.29: fem krav der dokumentene var uklare, og Docker i README-en'
type: 'docs'
created: '2026-12-02'
status: 'done'
route: 'dispatch'
baseline_commit: '24c52099'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd-sporing.md'
---

Skrevet 02.12 etter instruksjonen 01.12 kl. 22:14 i `docs/ai-prompts/2026-12-02.md`
og gruppens svar 01.12 kl. 22:14. Rådet anbefalte én dokumentrunde etter
brukertest 2, 04.12, og gruppen valgte å rette før testen. Spesifikasjonen er
første commit på grenen.

## Storyen

Som **sensor som holder appen opp mot kravene i PRD-en** vil jeg at kravet,
tabellen i §2 og sporingen sier det samme om hva som er bygget, og at README-en
viser kommandoen for demoen i Docker, så jeg ikke må lete eller gjette.

En dokumentstory: ingen kode i `src/` endres. Ingen migrasjon, ingen API-kall
og ingen modell.

## Det som er slått opp

Slått opp 02.12 på `24c52099`, før noe ble skrevet (regel 3).

1. **PRD-en, §2 og sporingen har de samme 61 funksjonelle kravene**, og
   statusen i sporingen følger tabellen i §2 for alle 61
   (`test_statusen_er_regnet_av_tabellen_i_2` i
   `tests/test_prd_sporing_9_20.py`).
2. **FR-414.** Kravet begynner med «*Ikke i v1. …*» og sier siden 01.12 at
   tabellen og kommandoen finnes i koden, men at ingen dato vises i appen før
   FR-207 er bygget. Raden i §2 er «senere» og «nei», låst av
   `tests/test_prd_9_11.py` etter gruppens svar 12.11. Sporingen sier «senere»,
   story 2.14 og «ingen» tester, men `tests/test_eksdato_2_14.py` finnes og
   nevner kravet. Story 2.14 er done i sprintstatusen.
3. **FR-108.** Kravet sier at oversikten ikke har noe filter, uten å si at
   filteret ble tatt bort. Raden i §2 er «Filter på signalet, tatt bort 11.11»,
   «ekstra» og «nei», og den er låst ordrett av `tests/test_prd_9_11.py`, som
   også bare godtar «kjerne», «ekstra» og «senere» i kolonnen. Sporingen sier
   «tatt bort». Filteret ble tatt bort 11.11 i story 8.26 (Rettet-linja under
   story 8.11 i `epics.md`). Ordene «tatt bort» står ellers ingen steder i
   `prd.md`, så PRD-en har ingen form for et krav som er tatt bort.
4. **FR-408.** Raden «KI-tekst for små hull, 1–3 kvelder» er «senere» og «nei»
   i §2, og avsnittet under tabellen og §8 sier det samme. Selve kravet i §4.4
   nevner ikke små hull. FR-209 har formen «… er ikke i v1, men kan komme
   senere (§2)» i kravet, og FR-608 «(§2, §8)».
5. **FR-204 og FR-702.** Sporingen sier «bygget», «levert før nedbrytingen» og
   testfiler, uten story. «FR Coverage Map» i `epics.md` sier at FR-204 kom med
   `aksjedetalj.py` i `076bb12` og `graf.py` i `b6ba9d8`, pluss `app.py` og
   `src/templates/`, uten commit for de to siste, og FR-702 med
   `signalberegning.py` i `01af1a5`. `6888012` står verken i kartet eller i
   `ARCHITECTURE-SPINE.md`; den er funnet i git. Slått opp i git: `076bb12` er fra
   2026-09-21 og har `src/aksjedetalj.py` og `tests/test_aksjedetalj.py`;
   `6888012` er fra 2026-09-21 og har ruta, malen `aksje.html` og
   `tests/test_app.py`; `01af1a5` er fra 2026-09-20 og har `NOYTRALSONE = 0.02`
   i `src/signalberegning.py`, med testene ved siden av koden.
   `ARCHITECTURE-SPINE.md` merker det som fantes før arkitekturen, slik:
   `[ADOPTED 2026-09-20/21]` i overskriften, og «Opphav: commit …» under.
6. **README-en har ingen Docker-kommando.** «Til faglærer» viser til
   dobbeltklikket og lenker til «Med Docker Desktop» i `docs/installasjon.md`.
   Kommandoene for demoen står der, i steg 5 og 7:
   `docker compose up --build demo` og `docker compose --profile demo down`.
   Installasjonen sier også at den ekte versjonen trenger en gratis nøkkel fra
   EODHD, og at Ollama i Docker trenger et grafikkort fra NVIDIA, eller en egen
   nøkkel til en KI-tjeneste.
7. **Grunnen til Docker i README-en:** innleveringen er «kildekode og docker
   fil», sagt av faglærer 21.09 (`docs/reflection-log.md`, «Hva faglærer sa»,
   punkt 2, og `docs/innlevering.md`). Det er sagt i samtale og ikke bekreftet
   på emnesiden (`docs/innlevering.md`, §1).
8. **«Til faglærer» er låst av tester etter to svar.** Gruppens svar 29.10
   kl. 19:36: fire korte punkter (`tests/test_docker.py`). Gruppens svar 08.11
   kl. 11:24 (story 3.5i): README-en har ingen kodebokser for Docker; de står i
   installasjonen. Lista leses til første tomme linje, så en blokk med
   kodebokser bryter fem tester.

## Det som gjøres

PRD-en har bare gjeldende tekst (regel 19), så teksten endres der den står, og
den gamle teksten føres ordrett i `prd-endringslogg.md`, med én Endret-linje
per krav.

- **FR-414:** raden i sporingen viser `tests/test_eksdato_2_14.py`, med at den
  tester tabellen og kommandoen fra 2.14, og at visningen i appen er senere til
  FR-207 er bygget. Kravet og raden i §2 var alt riktige og står.
- **FR-108:** kravet får en første linje i kursiv, som kravene som ikke er i
  v1 har: «*Tatt bort etter gruppens ønske 11.11.2026 (§2). Kravet sier hva
  oversikten har i stedet.*» Avsnittene under tabellen i §2 får én setning om
  at filteret var ekstra og ble tatt bort, så raden står som «ekstra» og «nei».
  Raden i §2 og sporingen var alt riktige og står. **Formen er valgt fordi
  PRD-en ikke har noen annen:** en linje i kursiv øverst er det de fem kravene
  som ikke er i v1, alt har, og en ny status i §2 ville endret testen som låser
  raden. Storynummeret står i endringsloggen, ikke i `prd.md`, som ikke har
  storynumre (4.4 i tilbakemeldingen fra faglærer).
- **FR-408:** kravet får én setning etter avsnittet om signalet i ettertid:
  «KI-tekst for små hull, 1–3 kvelder uten henting, er ikke i v1, men kan komme
  senere (§2, §8).»
- **FR-204 og FR-702:** cellen for storyene i sporingen sier «levert før
  nedbrytingen `[ADOPTED <dato>]`, commit …», og «Slik leses kolonnene» sier hva
  merket betyr. Ingen ny story.
- **README-en:** et underpunkt «Med Docker» under «Prøv appen» i «Til
  faglærer», med de to kommandoene for demoen ordrett fra installasjonen i
  kodeformat på linja, adressen, og én setning om nøkkelen fra EODHD og om
  KI-teksten i Docker. Dobbeltklikket står som før. **Det er et underpunkt og
  ikke en blokk med kodebokser,** fordi «Til faglærer» er fire korte punkter
  uten kodebokser etter svarene 29.10 og 08.11 (punkt 8 over). Se spørsmål 1.
- **En ny testfil,** `tests/test_uklare_krav_9_29.py`, med seks tester som
  holder rettingene sanne. Alle seks feilet på `24c52099`, før rettingen.
  *Lagt til 2026-12-02 (gruppens svar kl. 01:19, rådet anbefalte det):* testfila beholdes. «Ingen
  kodeendring» i bestillingen gjaldt appen, og en test som feiler før rettingen, følger arbeidsmåten.
- Storyen føres i `epics.md`, sprintstatusen, `docs/skjermene.md` og
  `docs/vurderingsmatrise.md`.

## Det som ikke gjøres

- Ingen kode i `src/`, og ingen test som fantes, er endret. Den nye testfila
  leser bare dokumentene.
  *Lagt til 2026-12-02 (gruppens svar kl. 01:19):* én test som fantes, er endret etter svaret:
  `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` i `tests/test_docker.py`.
- Docker bygges og startes ikke. README-prøven tas 05.–07.12 på en PC som
  aldri har hatt repoet.
- SM-1 og linja om brukertesten i README-en tas etter brukertest 2.
- De ti andre kravene som er «levert før nedbrytingen», har storyer i
  sporingen og får ikke merket.
- Ingen test holder datoene og commitene i `[ADOPTED …]` sanne mot git (TH4):
  CI henter ikke hele historikken.

## Gjennomgangen med fire roller (02.12)

En egen leser, bare med lesing, gikk gjennom `24c52099..06de3dc8` og
spesifikasjonen som blind leser, på grensetilfeller, på akseptanse og på
påstander og testhull: 2 høye, 4 på middels og 8 lave.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| GT1 | høy | «(story 8.26)» i FR-108 brøt testen som holder storynumre ute av `prd.md` | Rettet: storynummeret står bare i endringsloggen |
| GT2 | høy | Blokken «Med Docker» var et femte punkt med tomme linjer og kodebokser, og brøt fem tester i `tests/test_docker.py` | Rettet: et underpunkt på én linje, uten kodebokser og uten nye lenker |
| AK1 | middels | Et femte punkt og kodebokser stred mot gruppens svar 29.10 og 08.11, og spesifikasjonen sa at ingen test endres | Delvis rettet: de fire punktene står, og ingen test som fantes, er endret. Står åpent som spørsmål 1 |
| TH1 | middels | «Ikke endret av en story siden» stemte ikke for FR-204, som story 8.6 endret | Rettet: «ingen story har dem under «Oppfyller»», og 8.6 er nevnt i endringsloggen |
| TH2 | middels | «Tatt bort 11.11.2026» sa ikke hva datoen var dato for; på main kom det 12.11 | Rettet: «etter gruppens ønske 11.11.2026», og endringsloggen har begge datoene |
| TH3 | middels | Ingen test holdt kommandoene i README-en like dem i installasjonen | Rettet: `test_med_docker_har_kommandoene_fra_installasjonen` |
| TH4 | lav | Ingen test holder datoene og commitene i `[ADOPTED …]` sanne | Står, med grunn under «Det som ikke gjøres» |
| AK2 | lav | To setninger der bestillingen sa én | Rettet: «Demoen har ferdig KI-tekst.» er tatt ut |
| AK3 | lav | Kravet sa story 8.26, sporingen 8.11 | Rettet med GT1 |
| BL1 | lav | To adresser i én setning, uten advarselen | Rettet: «som bare betyr at demoen kjører» |
| BL2 | lav | «(§2)» sto ved feil ledd | Rettet |
| BL3 | lav | Fet skrift, gjentakelse av steg 1–4, og `[ADOPTED]` er engelsk | Fet skrift og gjentakelsen er rettet med GT2. `[ADOPTED]` står, fordi bestillingen ber om formen fra `ARCHITECTURE-SPINE.md`, og «Slik leses kolonnene» forklarer den |
| TH5 | lav | FR-608 har «(§2, §8)», og `6888012` står ikke i kartet | Rettet her og i endringsloggen |
| TH6 | lav | Forbeholdet om «kildekode og docker fil» manglet | Rettet i punkt 7 |

## Den smale gjennomgangen av rettingene (02.12)

Den samme leseren, bare med lesing, gikk gjennom `06de3dc8..1f909be8`: 0 høye,
1 på middels og 6 lave står etter rettingene.

- **GT1 og GT2 (høye)** er rettet. Leseren fant ingen eldre test som så ut til
  å feile; `uv run pytest --dokumentene` fant likevel én, se spørsmål 1.
- **AK1 (middels)** er delvis rettet og står åpent som spørsmål 1. Tabellen
  over sa «Rettet med GT2», og det var for sterkt.
- **TH1, TH2 og TH3 (middels)** er rettet.
- **R-1 (lav):** storyen i `epics.md` sa «uten kodeendring», men en testfil er
  ny. Rettet: «uten kode i `src/`, med én ny testfil». Avviket fra steg 5 i
  bestillingen står i Utført-linja.
  *Lagt til 2026-12-02 (gruppens svar kl. 01:19):* testfila beholdes; «ingen kodeendring» gjaldt appen,
  og en test som feiler før rettingen, følger arbeidsmåten.
- **R-2 (lav):** testen av setningen om nøkkelen og grafikkortet holdt mindre
  enn den sa. Rettet: den krever også at installasjonen sier «Lag en gratis
  bruker hos [EODHD]» og «Uten det starter ikke Ollama i Docker».
- **R-3 (lav):** setningen i §2 sa ikke at filteret faktisk ble tatt bort.
  Rettet. Kursivlinja i FR-108 har en dato, som raden i §2 hadde fra før; det
  står.
- **R-4 (lav):** underpunktet lener seg på lenkene i linja over og står etter
  «Brukertesten». Står til spørsmål 1 er svart på.
- **TH4 og resten av BL3 (lave)** står med grunn.

## Spørsmål til gruppen

1. **«Med Docker» i README-en strider mot to eldre svar, og en test låser det
   (AK1, middels, åpent).** Bestillingen sier «en kort blokk «Med Docker» med
   kommandoene for demoen». Tre ting står i veien:
   - Gruppens svar 29.10 kl. 19:36: «Til faglærer» er fire korte punkter.
   - Gruppens svar 08.11 kl. 11:24 (story 3.5i): Docker er flyttet til
     installasjonen, og `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` i
     `tests/test_docker.py` krever at «docker compose» ikke står noe sted i
     README-en.
   - Steg 5 i bestillingen sier ingen kodeendring.

   På grenen er «Med Docker» et underpunkt på én linje under «Prøv appen», med
   de to kommandoene ordrett i kodeformat. Da står de fire punktene, men testen
   over feiler (1 feilet, 3378 bestått og 7 hoppet over i
   `uv run pytest --dokumentene` på `1f909be8`). Den er ikke endret, fordi den
   låser et svar fra gruppen. Leseren satte avviket fra bestillingen til
   middels: kommandoene står midt i et underpunkt, uten egen overskrift og uten
   kopiknappen en kodeboks får, og det nyeste svaret har veket for to eldre
   uten at gruppen har valgt det.
   - **a)** Underpunktet som på grenen, og «docker compose» tas ut av lista i
     den ene testen, med svaret som grunn. De fire punktene står.
   - **b)** En blokk med kodebokser. Da endres den testen og fem til, og
     svarene 29.10 og 08.11 erstattes for Docker.
   - **c)** Ingen kommando i README-en: underpunktet viser bare til stegene i
     installasjonen. Ingen test endres, men steg 3 i bestillingen oppfylles
     ikke.

   *Forslag:* a. Til gruppen har svart, flettes ikke storyen (regel 25).

   *Svar 02.12 kl. 01:19:* vei a. Underpunktet «Med Docker» under «Prøv appen» står som på grenen, og de fire
   punktene fra svaret 29.10 står. «docker compose» er tatt ut av lista i
   `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil`, med en kommentar om svaret, og resten av testen står.
   Svaret 08.11 kl. 11:24 erstattes bare for de to kommandoene i underpunktet. Rådet anbefalte det.
2. **Kravene kan flettes for seg.** De fem kravene i `prd.md` og sporingen har
   ingen åpne funn på middels eller høy grad, og dokumenttestene for dem er
   grønne. *Forslag:* vil gruppen ha dem inn før brukertest 2 uansett svaret på
   spørsmål 1, tas README-linja ut av grenen og legges i en egen PR.

   *Svar 02.12 kl. 01:19:* spørsmålet faller bort, og hele PR-en flettes samlet. Rådet anbefalte det.

## Etter gruppens svar 02.12 kl. 01:19

Etter instruksjonen kl. 01:21 i `docs/ai-prompts/2026-12-02.md`.

- **Testen.** «docker compose» er tatt ut av lista over det som ikke står
  igjen i README-en, i `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil`.
  I stedet krever testen at «docker compose» bare står på linja «Med Docker»,
  at kommandoene der er de to for demoen, og at «Kom i gang» ikke har den.
  Slik erstattes svaret 08.11 bare for de to kommandoene. Resten av testen
  står.
- **Testen feiler fortsatt når dobbeltklikket flyttes bak Docker.** Prøvd uten
  å committe: med en overskrift «Med Docker» og en kommando lagt foran
  dobbeltklikket under «Kom i gang» feilet testen, og README-en ble satt
  tilbake. Utfallet står under «Kontroll».
- **Der svaret 08.11 kl. 11:24 er ført,** har en datert linje: to steder i
  `epics.md` og i spesifikasjonen for 3.5i. At Docker ble flyttet til
  installasjonen, står i svaret 07.11 kl. 23:26, som svaret 08.11 bygger på.

## Gjennomgangen av testendringen (02.12)

Den samme leseren, bare med lesing, gikk gjennom `9e739b18..6e3f9c8e` med de fire rollene: 0 høye, 0 på
middels og 6 lave. Leseren rettet også sin forrige rapport: den hadde oversett testen i spørsmål 1.

- **T-AK1 (lav):** testen har fått nye assert-linjer i stedet for bare å miste én linje i lista. Det er mer
  enn bestillingen sier, men det strammer inn: linjene holder at svaret 08.11 bare er erstattet for de to
  kommandoene. Står, og sies i Utført-linja.
- **T-GT1 (lav):** en tredje kommando uten kodeformat kunne stått på linja. Rettet: «docker compose» står
  nøyaktig to ganger på linja.
- **T-GT2 (lav):** ingen test holdt at underpunktet står under «Prøv appen». Rettet i
  `tests/test_uklare_krav_9_29.py`: linja står mellom «Prøv appen» og «Testene».
- **T-AK2 (lav):** «ingen test som fantes, er endret» og «svarene 29.10 og 08.11 står» var blitt usanne.
  Rettet med daterte linjer her og under storyen i `epics.md`. Docstringen til `_blokkene`-testen i
  `tests/test_docker.py`, som sier at README-en ikke har kommandoer, ligger utenfor testen bestillingen
  nevner og er ikke endret.
- **T-BL1 (lav):** de daterte linjene sa at også svaret 07.11 kl. 23:26 erstattes, som om gruppen hadde
  sagt det. Rettet: linjene sier at svaret 08.11 erstattes for de to kommandoene, som et unntak, og at
  flyttingen står i svaret 07.11, lest i `epics.md`.
- **T-TH2 (lav):** prøvene sa ikke hvilken linje som slo til. Rettet: prøvene er kjørt på nytt, og utfallet
  står under.

**Prøvene, kjørt på nytt uten å committe:**

- Dobbeltklikket flyttet bak Docker: en overskrift «Med Docker» og en kommando foran dobbeltklikket under «Kom i gang»: 1 failed in 0.54s; slo til på `tests/test_docker.py:5129`
- En Docker-kommando til, under «Status»: 1 failed in 0.26s; slo til på `tests/test_docker.py:5158`
- En tredje kommando uten kodeformat på linja «Med Docker»: 1 failed in 0.25s; slo til på `tests/test_docker.py:5159`
- Underpunktet flyttet under «Testene»: 2 failed, 4 passed in 0.11s; slo til på `tests/test_uklare_krav_9_29.py:40`
- README-en satt tilbake: 7 passed in 0.43s

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.
- Testen som låser svaret 12.11 om FR-414 i §2, skal bestå uendret.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen (`7a4eba4d`)
- [x] Hver påstand over er slått opp mot filene, og leseren slo dem opp på nytt
- [x] FR-414, FR-108, FR-408, FR-204 og FR-702: kravet, §2 og sporingen sier det samme
- [x] Hver endring i `prd.md` har en Endret-linje i endringsloggen med den gamle teksten ordrett
- [x] README-en har underpunktet «Med Docker», med kommandoene ordrett fra installasjonen
- [x] `tests/test_uklare_krav_9_29.py` feilet før rettingen: 6 av 6 på `24c52099`
- [x] Testen som låser svaret 12.11, er ikke endret
- [x] Gjennomgangen med fire roller er tatt 02.12: 2 høye, 4 på middels og 8 lave
- [x] Den smale gjennomgangen av rettingene er tatt 02.12: 0 høye, 1 på middels og 6 lave står
- [x] Testen i spørsmål 1 feiler fortsatt når dobbeltklikket flyttes bak Docker (overskriftene under «Kom i gang» er ikke lenger bare dobbeltklikket), og når en Docker-kommando til legges under «Status»; prøvd 02.12 kl. 01:22 uten å committe
- [x] Dokumenttestene er grønne: 3379 bestått og 7 hoppet over på `276ffa14`, etter gruppens svar. Før svaret: 1 feilet, 3378 bestått og 7 hoppet over på `1f909be8`
- [x] Spørsmål 1 (AK1, middels) og 2 er svart på 02.12 kl. 01:19: vei a, og spørsmål 2 faller bort
- [x] CI er grønn, og PR-en er flettet låst til head-en

## Flettet 02.12

PR #189 er squash-flettet i `f157672e` 02.12 kl. 01:51, låst til head-en `276ffa14` (main flettet inn i grenen), etter instruksjonene 01.12 kl. 22:14 og 02.12 kl. 01:21 i `docs/ai-prompts/2026-12-02.md` og gruppens svar 01.12 kl. 22:14 og 02.12 kl. 01:19. CI var grønn i alle fire jobbene (run 46781342927), med 6948 bestått og 101 hoppet over i jobben `pytest`. Etter svarene: «Med Docker» er et underpunkt under «Prøv appen» med de to kommandoene for demoen (vei a), «docker compose» er tatt ut av lista i `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil`, som i stedet krever at den bare står på den linja, og testfila `tests/test_uklare_krav_9_29.py` beholdes. Gjennomgangen med fire roller hadde 2 høye og 4 på middels, som er rettet, det siste etter gruppens svar. Gjennomgangen av testendringen hadde ingen på middels eller høy grad. Ingen kode i `src/` og ingen migrering. Docker er ikke bygget eller startet; README-prøven tas 05.–07.12 på en PC som aldri har hatt repoet.
