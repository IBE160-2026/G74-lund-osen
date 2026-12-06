---
title: 'Story 2.27: hentingen retter bransjen til en egen aksje også når ingen ønsker venter'
type: 'code'
created: '2026-12-06'
status: 'done'
route: 'dispatch'
baseline_commit: '1f587f28'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-22-foelg-en-aksje-og-min-liste.md'
  - '{project-root}/_bmad-output/planning-artifacts/bransjesjekk-2026-11-10.md'
---

Skrevet 06.12 kl. 19:13 etter instruksjonen kl. 19:10 i
`docs/ai-prompts/2026-12-06.md` og gruppens svar 06.12 kl. 19:10, som rådet
anbefalte. Spesifikasjonen er første commit på grenen
`story-2-27-bransjen-rettes-uten-oensker`, som står på `1f587f28`. Funnet bak
storyen står i samme dagsfil under «18:01, en beskjed: de tre egne aksjene har
to ulike bransjer»: de tre egne aksjene i den ekte versjonen står med én
bransje i tabellen «Aksjene» og en annen i «Dine egne aksjer».

## Storyen

Som **bruker som følger en egen aksje** vil jeg at aksjen står med samme
bransje på alle sidene, den gruppen har sjekket, så tabellen, børsometeret og
«Dine egne aksjer» ikke sier hver sin bransje.

## Det som er slått opp

Slått opp 06.12 på `1f587f28`, før noe ble skrevet (regel 3).

1. **Rettingen finnes alt, i `ta_i_bruk()` i `src/valg.py`.** Til slutt går
   den gjennom `egne_i_lista(tilkobling)`, og en egen aksje med en annen
   `sektor` i `aksje` enn `fast_bransje(symbol)` får den faste, med linja
   «{symbol} har fått bransjen {fast} fra kontrollsjekken (var {gammel}).» En
   aksje uten fast bransje røres ikke. `egne_i_lista()` gir bare aksjer med
   `ut IS NULL` og et ønske om å følge som er tatt i bruk, så de 15 og en
   aksje som er tatt ut, er ikke med (story 8.22, spørsmål 3).
2. **`ta_i_bruk_oenskene()` i `src/fetch_prices.py` kaller den ikke uten et
   ønske.** Den leser basen skrivebeskyttet (`_aapne_for_sjekken`: `mode=ro`,
   uten migrering, med `PRAGMA query_only`), teller ønsker som venter
   (`venter`) og egne aksjer uten kurser (`uten`), og gir `[]` når begge er
   null. Bare ellers åpnes basen for skriving med `aapne_base`, og
   `valg.uten_rader()` og `valg.ta_i_bruk()` kjøres. Har basen ikke tabellen
   `oenske`, gir den `[]` uten å skrive.
3. **Kallet står ett sted,** i `kjoer()` i `src/fetch_prices.py`: bare i en
   vanlig henting, ikke den første på dagtid, og bare på selve børsdagen
   (`dag == dato`). Linjene skrives med `skriv`, så de kommer i utskriften
   fra hentingen.
4. **`BRANSJE` og `fast_bransje()`** står i `src/ferdige_lister.py`.
   `ferdige_lister` importerer `valg`, så `valg` importerer `fast_bransje`
   inne i funksjonen.
5. **Hvorfor rettingen ikke har kjørt,** står i funnet kl. 18:01–18:02 i
   dagsfila: ingen ønsker er tatt i bruk siden 10.11, og loggene til
   kveldsjobben har ingen linje «har fått bransjen». Det er ikke slått opp på
   nytt her: grenen leser ikke den ekte basen.
6. **Kveldsjobben** (`start/kveldshenting.ps1`, steg 1) flytter arbeidskopien
   til commiten `origin/main` hadde ved midnatt
   (`rev-list -1 --first-parent --before=<midnatt> origin/main`), «så det som
   flettes en dag, ikke går samme kveld».
7. **Avtrykkene** i `tests/test_docker.py` regnes blant annet av
   `src/valg.py`. `src/fetch_prices.py` står ikke i listene.
8. **Hjelpen** (`docs/hjelp.md`, om de ferdige listene) sier «Bransjen er den
   gruppen har sjekket, også for en aksje du følger selv.» Det stemmer også
   etter storyen. README-en sier ingenting om når bransjen rettes.
9. **Neste ledige nummer i Epic 2** er 2.27: 2.26 er det høyeste i
   `epics.md` og sprintstatusen.

## Det som gjøres

- **Én regel for avviket, i `src/valg.py`:** en hjelpefunksjon gir de egne
  aksjene i lista som har en fast bransje og en annen `sektor` i `aksje`.
  Den leser bare, så den går også med den skrivebeskyttede tilkoblingen.
  `ta_i_bruk()` bruker den for rettingen, med samme linje som i dag.
- **`ta_i_bruk_oenskene()`** teller dem i samme skrivebeskyttede lesing som
  `venter` og `uten`, og åpner basen for skriving også når det finnes en.
  Uten ønsker, uten egne aksjer uten kurser og uten avvik åpnes den ikke, som
  før.
- **Avtrykkene** i `tests/test_docker.py` regnes på nytt, fordi `valg.py`
  er med i dem. Bildene tas ikke på nytt: ingen side endres.
- **`bransjesjekk-2026-11-10.md`** får en datert linje: forslaget for SOMA,
  merket usikker, er bekreftet av gruppen 06.12 kl. 19:10.

### Akseptkriteriene

- **AK1** En testbase med en egen aksje i lista med en annen bransje enn den
  faste, og ingen ønsker som venter: etter `ta_i_bruk_oenskene()` er
  `sektor` den faste, og linjene har «har fått bransjen».
- **AK2** Linja kommer i utskriften fra en vanlig henting.
- **AK3** Med riktig bransje og ingen ønsker åpnes basen ikke for skriving.
- **AK4** De 15 og en egen aksje som er tatt ut, røres ikke, og gir ikke
  skriving, også når `BRANSJE` sier noe annet enn `aksje`.
- **AK5** En egen aksje som ikke står i `BRANSJE`, gir ikke skriving.
- **AK6** Rettingen endrer bare `sektor` for aksjen: hver annen rad i basen,
  også `vurdering` og `ki_logg`, er som før.
- **AK7** Andre gang, når bransjen er rettet, åpnes basen ikke for skriving.

## Testene

`tests/test_bransjen_rettes_uten_oensker_2_27.py`, hver med en docstring som
begynner «Ville feilet hvis …». Hver test lager sin egen base under
`tmp_path` (regel 22). Antallet som feilet før rettingen, føres under når
testene er kjørt.

## Det som ble gjort (06.12)

**Testene først** (`dc42ebbf`). Fila har 7 tester, og 4 av 7 feilet før
rettingen (kjørt kl. 19:14): de fire under `TestRettingen` (AK1, AK2, AK6 og
AK7). De tre som besto, under `TestBasenAapnesIkke`, vokter at basen ikke
åpnes for skriving når ingenting skal rettes (AK3, AK4 og AK5). Etter
rettingen består alle 7. Tilstanden lages med hentingen selv: to egne aksjer
tas inn og får kurser, og så byttes den faste bransjen i `BRANSJE`, som i
testen fra 8.22. At basen ikke åpnes for skriving, prøves med en spion på
`aapne_base` i `fetch_prices` (bare den skrivebeskyttede åpningen er lov) og
med sha256 av basen før og etter.

**Rettingen** (`99b3440c`):

- `src/valg.py`: den nye `egne_med_annen_bransje(tilkobling)` gir
  `(symbol, den faste, den i aksje)` for de egne aksjene i lista som har en
  fast bransje og en annen `sektor` i `aksje`. Den leser bare. `ta_i_bruk()`
  bruker den for rettingen, med samme linje som før.
- `src/fetch_prices.py`: `ta_i_bruk_oenskene()` teller dem med den samme
  funksjonen, i den skrivebeskyttede lesingen der `venter` og `uten` telles,
  og åpner basen for skriving når ett av de tre tallene er over null.
- **Regelen for avviket står ett sted,** i `valg.py`, så tellingen og
  rettingen ikke kan bli uenige om hva et avvik er.
- `tests/test_docker.py`: avtrykkene som følger `valg.py`, er regnet på nytt
  (18 linjer, åtte ulike verdier; de to for investorsiden er uendret).
  Bildene er ikke tatt på nytt: ingen side, mal eller stil er endret.

**Bransjesjekken** (`6a71f889`): en datert linje i
`bransjesjekk-2026-11-10.md` om at forslaget for SOMA er bekreftet. Tabellen
og `BRANSJE` er ikke endret.

**Føringen** (`ad1e8427`): storyen står i `epics.md` etter 2.26, i
sprintstatusen som `review`, i `docs/skjermene.md` med én linje (166 storyer)
og i `docs/vurderingsmatrise.md` (de 124 andre). `docs/hjelp.md` og README-en
er ikke endret: det de sier, stemmer fortsatt (punkt 8 over).

**Underveis:** første kjøring av de nære testfilene, kl. 19:16–19:21, hadde 1
feilet, 645 bestått og 16 hoppet over: `test_webserveren_henter_aldri` i
`tests/test_valg.py` leser kilden til `valg.py` og tåler ikke ordet
`fetch_prices`, som sto i docstringen til den nye funksjonen. Docstringen sier
nå «hentingen», og avtrykkene ble regnet på nytt etter det. Neste kjøring, kl.
19:23–19:28 på `6a71f889` med føringen i arbeidsmappa: 662 bestått og 16
hoppet over.

**Det som ikke er prøvd:** rettingen er ikke prøvd mot den ekte basen (regel 22).

## Gjennomgangen med fire roller (06.12)

En egen leser, bare med lesing, gikk gjennom grenen på head-en `b9ae6df8` med
de fire rollene: 0 høye funn, 1 på middels og 11 lave. Leseren fant ingen
feil i koden som skriver til basen. `src/` er ikke endret etter gjennomgangen.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| AK-1 | middels | Kveldsjobben bruker commiten `origin/main` hadde ved midnatt (`start/kveldshenting.ps1`, linje 133–134). Flettes PR-en mandag 07.12, går rettingen først tirsdag 08.12 | Storyen flettes 06.12 før midnatt, se «Flettet». Det er innenfor fristen i bestillingen (senest mandag 07.12 kl. 20:00) og hensikten der: før kveldsjobben mandag. Graden er ikke satt ned (regel 25) |
| GT-1 | lav | Med et avvik åpnes basen med migrering før sjekkene før første kall, som med et ønske som venter. Det gjelder én kveld | Står, spørsmål 1 |
| GT-2 | lav | Feiler tellingen eller rettingen uten at et ønske venter, sier linja «Ønskene fra siden kunne ikke tas i bruk …», som er misvisende | Står, spørsmål 3 |
| GT-3 | lav | `except` fanger `BASEFEIL` og `ValueError`. Den lokale importen av `ferdige_lister` kjøres nå hver børskveld, og en `ImportError` eller `AssertionError` derfra ville stoppet hentingen | Står: webserveren og testene importerer samme modul |
| GT-4 | lav | `fast_bransje` faller tilbake på `DEMOBRANSJE`, så en ekte ticker lik en demokode ville fått demobransjen. Det gjaldt også før 2.27 | Står, notert |
| GT-5 | lav | Docstringen i `ta_i_bruk_oenskene` sier «bare naar den er paa siste versjon», men koden sjekker bare at `oenske` finnes. Den sto slik før | Står, rettes ved anledning |
| TH-1 | lav | Feilveien var ikke prøvd | Rettet: `test_en_feil_i_tellingen_stopper_ikke_hentingen` (`2f8e05c8`) |
| TH-2 | lav | Testene hadde bare ett avvik om gangen | Rettet: `test_to_egne_aksjer_med_gal_bransje_rettes_begge` (`2f8e05c8`) |
| TH-3 | lav | Spionen ser bare åpninger gjennom `fp.aapne_base` | Står: med sha256 av basen før og etter er det nok |
| TH-4 | lav | Ingen test for at en henting utenom selve børsdagen ikke retter. Betingelsen rundt kallet er uendret | Rettet for helgen: `test_en_henting_i_helgen_retter_ikke` (`2f8e05c8`). Første henting på dagtid har ingen egen test her: den gjelder en tom base, som ikke har egne aksjer. Det er ikke slått opp om testene for 2.12 alt dekker betingelsen |
| AK-2 | lav | AK6 kunne sammenligne to tomme lister for `ki_logg` | Rettet: `test_en_rad_i_ki_loggen_staar_som_foer` legger en rad i `ki_logg` for aksjen (`2f8e05c8`) |
| BL-1 | lav | Setningen i `epics.md` om «kvelden etter at storyen er flettet før midnatt» var tung | Rettet: det som er flettet før midnatt, går i hentingen neste kveld |

De fire nye testene besto uten endring i `src/`, så fila har 11 tester. Ingen
av dem er prøvd ved å ta regelen ut av koden og se at testen feiler.

**Testene før gjennomgangen:** de nære testfilene på `ad1e8427`, kl.
19:30–19:36: 662 bestått og 16 hoppet over. `uv run pytest --dokumentene` på
`b9ae6df8`, kl. 19:37–19:55: 3412 bestått og 7 hoppet over. Kjøringene etter
gjennomgangen står i PR-en.

## Det som ikke gjøres

- **Ingenting som alt er lagret, skrives om (AD-7).** Vurderingene og
  KI-tekstene til nå står med den gamle bransjen i grunnlaget. Bare `sektor`
  i `aksje` rettes, så sidene som leser den, viser den faste bransjen fra
  hentingen som retter den.
- **Ingen migrering og ingen ny skriver.** Det er kveldshentingen fra main
  som skriver, som før (regel 22).
- **Rettingen virker ikke samme kveld som den flettes.** Kveldsjobben bruker
  commiten `origin/main` hadde ved midnatt: det som er flettet før midnatt,
  går i hentingen neste kveld.
- De 15, aksjer som er tatt ut, og aksjer uten fast bransje røres ikke.
- `BRANSJE` endres ikke: SOMA står som Energi, som før.
- Ingen side, mal eller tekst i appen endres, og bildene i `docs/appen/`
  tas ikke på nytt.

## Spørsmål til gruppen

1. **Basen migreres nå også når bare et avvik finnes.** `aapne_base`
   migrerer basen når den åpnes for skriving. Før skjedde det her bare med et
   ønske eller en egen aksje uten kurser; nå også med et avvik i bransjen.
   Hentingen åpner basen for skriving like etter uansett, når kursene
   skrives. *Forslag:* la det stå.
2. **De eldre vurderingene og KI-tekstene står med den gamle bransjen.** Det
   følger av AD-7 og gruppens svar kl. 19:10. *Forslag:* ingen merking på
   sidene; sagt her og i `epics.md`.
3. **Linja ved en feil sier «Ønskene fra siden kunne ikke tas i bruk …» (GT-2,
   lav).** Feiler tellingen eller rettingen av bransjen uten at et ønske
   venter, er teksten misvisende. *Forslag:* en nøytral tekst i en senere
   story. Ikke endret her, fordi `src/` ikke endres etter gjennomgangen.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22),
  og arbeidet skjer i en egen worktree.
- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke. Ingen API-kall
  og ingen modell.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testene som er bestilt, feiler før rettingen (4 av 7; de tre andre vokter at basen ikke åpnes for skriving)
- [x] AK1–AK7 har hver minst én test, og testene består etter rettingen (7 av 7)
- [x] Regelen for avviket står ett sted, og tellingen og rettingen bruker den
- [x] Avtrykkene i `tests/test_docker.py` er regnet på nytt (bildene er ikke tatt på nytt)
- [x] `ruff check` og `ruff format --check` er grønne (`tests/test_ruff.py` besto)
- [x] `uv run pytest --dokumentene` er kjørt (3412 bestått, 7 hoppet over, før gjennomgangen); hele settet kjøres i CI
- [x] Gjennomgangen med fire roller er tatt (06.12): 0 høye, 1 på middels (AK-1) og 11 lave, og regel 25 gjelder
- [x] CI er grønn, og PR-en er flettet låst til head-en, senest mandag 07.12 kl. 20:00

## Flettet 06.12

PR #197 er squash-flettet i `0df673b9` søndag 06.12 kl. 20:29, låst til head-en `56d07982`, etter instruksjonen kl. 19:10 i `docs/ai-prompts/2026-12-06.md` (gruppens svar kl. 19:10). CI var grønn i alle fire jobbene (run 47688877528), med 7011 bestått og 101 hoppet over i jobben `pytest`. Flettingen er før midnatt, så kveldsjobben mandag 07.12 bruker den (AK-1 i gjennomgangen, middels): de tre egne aksjene får da den faste bransjen i hentingen mandag kveld, og basen leses etterpå med `mode=ro`. Gjennomgangen med fire roller fant ingen feil i koden som skriver til basen. Ingen migrering, og ingenting som alt er lagret, skrives om. Storyen ble bygget av en egen byggeagent etter spesifikasjonen. Rettingen er ikke prøvd mot den ekte basen før mandag kveld.
