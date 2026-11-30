---
title: 'Story 10.13: «Børsdagen kort fortalt» på en valgt dag bruker lista den dagen, og stjernen på en aksje som er tatt ut'
type: 'code'
created: '2026-11-30'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '9dc5930c'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-11-lista-leses-fra-basen.md'
---

Skrevet 30.11 etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`,
steg 5, og gruppens svar 24.11 kl. 21:47 og 26.11 kl. 22:22 på spørsmål 1 i
`kodegjennomgang-v1.md`. Rådet anbefalte det. Worktreen er
`G74-lund-osen-10-13`, på grenen
`10-13-boersdagen-kort-fortalt-paa-en-valgt-dag`, fra main (`9dc5930c`).

## Storyen

Som **bruker som ser på en tidligere dag** vil jeg at teksten om børsdagen og
stjernen virker for lista den dagen, så siden ikke mister teksten eller viser
en engelsk feilside etter et bytte i lista.

**Oppfyller:** G3 og G4 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47),
FR-607, FR-111 · **Begrenses av:** FR-409, FR-412, AD-7, AD-10, regel 3, 19,
20, 22 og 23; ingen migrering

**Avhenger av:** 10.6, 2.11, 8.3. **Én økt:** ja.

## Det som er slått opp

- **Hentingen lager grunnlaget av lista den dagen.** `kjoer` i
  `src/fetch_prices.py` tar ønskene i bruk og setter så
  `lista = lista_fra_basen(base_sti, dato)`, som kaller
  `lagring_sqlite.les_lista(tilkobling, dato, …)`. Lista går til
  `lag_ki_tekster`, og `_grunnlaget_for_dagen` i `src/ki_tekst.py` regner
  `dagsgrunnlag(dato, lista, radene, serier, indeksserie, tidligere=…)` av
  den, med kursene for aksjene i den lista (`_kursene`) og vurderingene lest
  med `SqliteVurderingslager(…, lista)`.
- **Regelen for lista en dag** står i `les_lista` i `src/lagring_sqlite.py`:
  en aksje er i lista når `inn` er NULL eller ikke etter dagen, og `ut` er
  NULL eller etter dagen, i rekkefølgen `rowid`.
  `SqliteOversiktsleser.oversikt(dag)` har samme regel og samme rekkefølge.
- **Forsiden regner av lista i dag (G3).** `_tabellsiden` i `src/app.py`
  leser `poster = oversiktsleser.oversikt(idag())` og sender dem til
  `_boersdagen`, som setter `lista = tuple(post.aksje for post in poster)`
  og regner `dagsgrunnlag(dag, lista, …)` også når `dag` er en valgt dag.
  `bygg_dagsvisning(rad, grunnlag)` viser teksten bare når grunnlaget i
  raden er det samme. Etter et bytte er lista i dag en annen enn lista den
  dagen, så grunnlagene er ulike og teksten faller bort.
- **Radene i tabellen bruker alt lista den dagen** (story 2.11, BH2):
  `poster_dagen = oversiktsleser.oversikt(valg.dag)` i `_tabellsiden`, og
  serien for en aksje som er tatt ut, leses med `leser.serie(symbol)`.
- **Linja om Min liste** under teksten skrives «av lista slik den er nå»
  (story 10.10, spørsmål 10, kommentaren i `_boersdagen`).
- **Stjernen (G4).** Raden i `tabellrad` i `src/templates/index.html` har
  alltid skjemaet til `/min-liste/merk`, også for en aksje i `poster_dagen`
  som er tatt ut. Ruten `merk` i `src/app.py` kaller
  `SqliteMinlistelager.merk`, og `_skriv` i `src/lagring_sqlite.py`
  kontrollerer symbolet mot `_symboler()`, som bare har aksjer med
  `ut IS NULL` og aksjene som venter etter «Følg» (story 2.11, VG7, og
  8.26). En aksje som er tatt ut, gir `UkjentAksje`, og ruten svarer
  `abort(400)`, som er Werkzeugs engelske side.
- **Triggerne** i `0007_min_liste.sql` og `0013_stjerne_ved_folg.sql`
  avviser bare et symbol som ikke står i `aksje` og ikke venter etter
  «Følg». En aksje som er tatt ut, står fortsatt i `aksje`, så det er
  porten, ikke triggeren, som avviser den.
- **En stjerne som alt står** på en aksje som er tatt ut, kan tas bort:
  `fjern` godtar også symbolene i `min_liste` (gjennomgangen av 8.3, ECH3,
  BH16), og `merkede()` gir dem, fordi den bare slår opp i `aksje`.
- `tests/test_min_liste.py::test_et_ukjent_symbol_eller_valg_gir_400` låser
  400 for et symbol som ikke står i `aksje`, og for et ukjent «til».

## Det som gjøres

1. **G3.** `_boersdagen` regner grunnlaget av aksjene i lista den dagen
   teksten gjelder, lest med `oversiktsleser.oversikt(dag)`, som radene i
   tabellen fra 2.11, og med samme regel som `les_lista` i hentingen.
   Serien for en aksje som ikke er i lista i dag, leses fra basen.
   Vurderingene før dagen leses for den samme lista. Det gjelder også siste
   børsdag: der er lista den samme som i dag, bortsett fra når en henting
   tok et bytte i bruk uten å få kurser for dagen, og da er lista den dagen
   den raden ble laget av.
2. **Linja om Min liste** skrives som før av lista slik den er nå.
3. **G4.** Planens valg: **knappen vises ikke** for en aksje som er tatt ut
   og ikke er merket. Raden får en tom plass like bred som stjernen, så
   navnene står under hverandre. Er aksjen alt merket, står stjernen, og et
   trykk tar den bort, som porten alt tillater. Ruten svarer i tillegg med
   303 tilbake til siden, uten å skrive, når symbolet er en aksje i `aksje`
   som er tatt ut, så en side som sto åpen før byttet, ikke gir en engelsk
   feilside. Et symbol som ikke står i `aksje`, og et ukjent «til», gir 400
   som før.

   Grunnen til valget: å la stjernen settes på en aksje som er tatt ut,
   ville snudd regelen fra 2.11 (VG7) i porten, og stjernen ville ikke
   syntes noe annet sted enn i «Vis dagen», fordi Min liste og oversikten
   viser lista i dag. Å ikke vise knappen endrer ingen regel og trenger
   ingen migrering. Valget føres som spørsmål til gruppen under.
4. **Hjelpen.** `docs/hjelp.md` («Hva betyr «ikke i lista»?») sier at en aksje som
   er tatt ut, står i tabellen med «Vis dagen» for en dag den var i lista,
   uten stjerne. README-en sjekkes (regel 19).
5. **Testene** i `tests/test_valgt_dag_10_13.py` lager tilstandene med
   hentingen og `valg.ta_i_bruk` selv: en henting tirsdag med en falsk
   modell, et bytte i lista, og en henting onsdag. Faste øyeblikk, bare
   testbaser under `tmp_path`, ingen nettkall.

## Spørsmål til gruppen

1. **Stjernen på en aksje som er tatt ut (G4).** Skal den kunne settes,
   eller skal knappen ikke vises? *Forslag:* knappen vises ikke, som bygget
   her. En stjerne som alt står, kan tas bort.

## Grenser

- Ingen API-kall og ingen nettkall. `data/`, `.env` og `_privat/` røres
  ikke, og den ekte versjonen startes ikke. Kveldsjobben røres ikke.
- Ingen migrering. Bare testbaser under `tmp_path` (regel 22).
- Webserveren leser bare for teksten om dagen (AD-10), og en vurdering
  regnes aldri på nytt (AD-7).
- Aldri to pytest samtidig. Lokalt kjøres testfilene storyen rører. Hele
  settet kjøres i CI, og `--dokumentene` etter føringen.
- `epics.md`, sprintstatusen, `docs/skjermene.md` og
  `docs/kvalitetssikring.md` føres på main etter flettingen.

## Kontroll

- [ ] En valgt dag før et bytte i lista viser «Børsdagen kort fortalt» for lista den dagen
- [ ] Dagen etter byttet viser sin tekst
- [ ] Stjernen på en aksje som er tatt ut, gir ikke 400 eller en engelsk feilside
- [ ] Knappen vises ikke for en aksje som er tatt ut og ikke er merket, og en stjerne som alt står, kan tas bort
- [ ] Et symbol som ikke står i `aksje`, gir 400 som før, og ingenting skrives
- [ ] Linja om Min liste og teksten for siste børsdag er som før
- [ ] Ingen migrering
- [ ] Testene feilet før rettingen
- [ ] Bildene er tatt på nytt og er like, og avtrykkene er regnet på nytt
- [ ] Testfilene storyen rører, er grønne lokalt
- [ ] Gjennomgangen med fire roller er tatt, og regel 25 holder
- [ ] CI er grønn i alle jobbene
- [ ] Flettet og ført
