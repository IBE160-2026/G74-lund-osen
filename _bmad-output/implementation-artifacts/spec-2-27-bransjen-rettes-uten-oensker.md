---
title: 'Story 2.27: hentingen retter bransjen til en egen aksje også når ingen ønsker venter'
type: 'code'
created: '2026-12-06'
status: 'in-review'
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

**Det som ikke er prøvd:** `ki_logg` er med i sammenligningen i AK6, men det
er ikke slått opp om tabellen har rader i testbasen; `vurdering` har det.
Rettingen er ikke prøvd mot den ekte basen (regel 22).

## Det som ikke gjøres

- **Ingenting som alt er lagret, skrives om (AD-7).** Vurderingene og
  KI-tekstene til nå står med den gamle bransjen i grunnlaget. Bare `sektor`
  i `aksje` rettes, så sidene som leser den, viser den faste bransjen fra
  hentingen som retter den.
- **Ingen migrering og ingen ny skriver.** Det er kveldshentingen fra main
  som skriver, som før (regel 22).
- **Rettingen virker ikke samme kveld som den flettes.** Kveldsjobben bruker
  commiten `origin/main` hadde ved midnatt, så rettingen først går i
  hentingen kvelden etter at storyen er flettet før midnatt.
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
- [ ] `uv run pytest --dokumentene` er kjørt én gang; hele settet kjøres i CI
- [ ] Gjennomgangen med fire roller er tatt, og regel 25 gjelder
- [ ] CI er grønn, og PR-en er flettet låst til head-en, senest mandag 07.12 kl. 20:00
