---
title: 'Story 10.13: «Børsdagen kort fortalt» på en valgt dag bruker lista den dagen, og stjernen på en aksje som er tatt ut'
type: 'code'
created: '2026-11-30'
status: 'done'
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

   *Rettet 30.11:* siste børsdag er ikke endret. Uten «Vis dagen» viser
   tabellen lista i dag, og teksten vises bare når grunnlaget stemmer med
   det siden viser (FR-607). Rettingen gjelder bare en valgt dag, der
   tabellen alt viser lista den dagen (2.11).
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

## Resultatet

- **G3.** `_tabellsiden` i `src/app.py` sender aksjene i lista den valgte
  dagen (`oversiktsleser.oversikt(valg.dag)`, som radene fra 2.11) og
  seriene for dem til `_boersdagen`, som regner grunnlaget av dem. Serien
  for en aksje som er tatt ut, leses én gang, til raden og til grunnlaget.
  Linja om Min liste skrives som før av lista i dag (`poster_naa`). Siste
  børsdag og periodene er som før.
- **G4.** Raden for en aksje som er tatt ut og ikke er merket, har en tom
  plass med ankeret (`stjerneplass` i `index.html` og `stil.css`) i stedet
  for knappen. En merket aksje beholder knappen, så stjernen kan tas bort.
  Det gjelder også en aksje som går ut fra i morgen og fortsatt står i
  oversikten i dag: den ga 400 på samme måte. Ruten `merk` sender tilbake
  med 303 uten å skrive når symbolet er en aksje i basen som er tatt ut
  (`_tatt_ut_av_lista`), og svarer 400 som før for et symbol som ikke står
  i `aksje`, og for et ukjent «til».
- **Hjelpen.** `docs/hjelp.md`, «Hva betyr «ikke i lista»?», sier at
  aksjen står i tabellen med «Vis dagen» uten stjerne, og at «Børsdagen
  kort fortalt» for en valgt dag gjelder lista den dagen. README-en nevner
  ikke dette og er ikke endret.
- **Testene.** `tests/test_valgt_dag_10_13.py` har 12 tester. Mot koden
  før rettingen (`fe7d525a`, med `src/` lagt til side) feilet 6:
  `test_en_valgt_dag_foer_byttet_viser_teksten`,
  `test_linja_om_min_liste_er_av_lista_i_dag`,
  `test_stjernen_paa_en_aksje_som_er_tatt_ut_gir_ikke_400`,
  `test_knappen_vises_ikke_for_en_aksje_som_er_tatt_ut`,
  `test_en_stjerne_som_alt_staar_kan_tas_bort` og
  `test_en_aksje_som_gaar_ut_i_morgen_har_ikke_knappen`. De 6 som besto, er
  vakter: dagen etter byttet, en dag uten rad, KI av, 400 for et ukjent
  symbol, stjernen på en aksje i lista, og knappen på hver rad i dag.
  To første målinger, med 7 og 1 feil, hadde feil i testfila og teller
  ikke: «Følg» gir NYA stjerne (8.26), og lenken til en aksje står også
  utenfor tabellen. Testfila ble rettet før tallet ble tatt.
- **Etter rettingen:** 12 bestått i den nye fila. Med `test_ki_dagen.py`,
  `test_rikere_ki_tekster.py`, `test_mest_av_bransjene.py`,
  `test_min_liste.py` og `test_valg.py`: 281 bestått. `test_app.py`,
  `test_hjelpetekster.py`, `test_hjelpefeltet.py`, `test_readme.py`,
  `test_ruff.py` og `test_utseende.py`: 447 bestått.
- **Bildene.** De 20 bildene av demoen er tatt på nytt to ganger 30.11.
  Første gang var `investorsiden-brfe-demo.png` ulik, andre gang
  (kl. 16:50–16:51) var alle 20 byte for byte like. Storyen rører ikke
  investorsiden utover `stil.css`, og demoen har ingen aksje som er tatt
  ut. 8 avtrykk i `tests/test_docker.py` er regnet på nytt (20 steder), og
  testene for avtrykk og bilder er grønne (25 bestått).
- Ikke kjørt lokalt: hele settet og `--dokumentene`.

## Gjennomgangen 30.11

Én leser, bare med lesing, i fire roller: Blind Hunter, Edge Case Hunter,
Acceptance Auditor og Verification Gap. Den kjørte ikke pytest. 7 funn: ingen
høye, 1 på middels og 6 lave. **Funnet på middels står åpent, og storyen er
stoppet her uten å flettes** (regel 25 og instruksjonen 30.11, steg 5). PR
#183 står åpen.

| Id | Grad | Funnet | Status |
|---|---|---|---|
| ECH1 | middels | En aksje som tas ut og inn igjen, gir fortsatt G3 for dagene imellom. `ta_i_bruk` setter `ut` til NULL og beholder `inn` når aksjen har kurser, så lista for dagene den var ute, har den med, mens hentingen laget teksten uten den. En aksje uten kurser får `inn` flyttet (2.21), og faller ut av lista for de eldre dagene den var med. Det var slik før også | Åpent: spørsmål 5. Kan ikke rettes uten å lagre lista eller periodene, altså en migrering |
| ECH2 | lav | Fjernes en aksje i en ny kjøring samme børsdag etter at kursene er hentet, kan forsiden dagen etter mangle teksten for siste børsdag, mens «Vis dagen» for samme dag viser den | Åpent: spørsmål 2 |
| VG1 | lav | Vurderingene før dagen (`tidligere`) for lista den dagen er ikke låst av en test: testbasen har for få dager | Står |
| VG2 | lav | Reserven for en aksje i lista i dag uten kveldsrad den dagen har ingen test | Står |
| VG3 | lav | Docstringen i `test_dagen_etter_byttet_viser_sin_tekst` lover mer enn testen holder | Står |
| AA1 | lav | Hjelpen dekker ikke aksjen som går ut fra i morgen og står i oversikten uten stjerne | Står: tilfellet varer én kveld |
| BH1 | lav | Kommentaren «Symbolet er godtatt av porten» stemmer ikke for grenen som svarer 303 | Står |

Uten funn: visningen regner grunnlaget av samme liste, serier, indeks og
vindu som hentingen, grensedagene er like begge steder, siste børsdag og
periodene er uendret, ruten skriver ingenting i grenen som svarer 303, og de
fem mutantene leseren prøvde ved lesing, felles alle av testene.

## Spørsmål til gruppen

1. **Stjernen på en aksje som er tatt ut (G4).** Skal den kunne settes,
   eller skal knappen ikke vises? *Forslag:* knappen vises ikke, som bygget
   her. En stjerne som alt står, kan tas bort.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: knappen vises ikke. Rådet anbefalte det.
2. **En kjøring senere samme kveld (rest av G3, lav).** Tas en aksje inn
   eller ut av en senere kjøring samme kveld, etter at raden for dagen er
   laget, er lista etter `inn` og `ut` for den dagen en annen enn den
   hentingen brukte, og teksten for den dagen vises ikke. Ingen test har
   tilfellet. *Forslag:* la det stå som et lavt funn. Det kan ikke rettes
   uten å lagre lista i raden, som krever en migrering.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: la det stå. Rådet anbefalte det.
3. **Trykk fra en side som sto åpen før byttet (lav).** Ruten sender
   tilbake til siden uten en beskjed, og ingenting er merket. *Forslag:* la
   det stå, fordi knappen ikke lenger vises når siden lastes på nytt.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: la det stå. Rådet anbefalte det.
4. **Lenkene utenfor tabellen med en valgt dag (lav).** I testen har
   oversikten for tirsdag en lenke med klassen `etikett` til NYA, som kom
   inn onsdag, utenfor tabellen. Den delen viser altså lista i dag også med
   «Vis dagen». Storyen rører det ikke. C-ECH3 i kodegjennomgangen sier det
   samme om børsometeret. *Forslag:* ta det sammen med C-ECH3 når gruppen
   har avgjort den.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: tas sammen med C-ECH3. Rådet anbefalte det.
5. **En aksje som tas ut og inn igjen (ECH1, middels, åpent).** Lista for en
   tidligere dag leses av `inn` og `ut`, og en aksje har bare én periode.
   Gruppen avgjorde 08.11 kl. 21:35 (spørsmål 6 i 2.11) at `ut` nullstilles
   og at en tabell med periodene venter til det trengs. Følgen her er at
   teksten om dagen fortsatt faller bort for dagene aksjen var ute, og etter
   2.21 for de eldre dagene en aksje uten kurser var med. *Forslag:* flett
   10.13 som den står, fordi den retter det vanlige tilfellet, et bytte i
   lista, og la resten stå til periodene får sin egen tabell. Det krever
   gruppens ja, fordi funnet er på middels grad. *Alternativet:* en story med
   en migrering for periodene, før 10.13 flettes.
   *Svar 30.11 kl. 20:34–20:40:* flett 10.13 som den står. ECH1 står til periodene får egen tabell, som svaret 08.11 kl. 21:35 sa. Rådet anbefalte det.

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

- [x] En valgt dag før et bytte i lista viser «Børsdagen kort fortalt» for lista den dagen
- [x] Dagen etter byttet viser sin tekst
- [x] Stjernen på en aksje som er tatt ut, gir ikke 400 eller en engelsk feilside
- [x] Knappen vises ikke for en aksje som er tatt ut og ikke er merket, og en stjerne som alt står, kan tas bort
- [x] Et symbol som ikke står i `aksje`, gir 400 som før, og ingenting skrives
- [x] Linja om Min liste og teksten for siste børsdag er som før
- [x] Ingen migrering
- [x] Testene feilet før rettingen: 6 av 12 på `fe7d525a`
- [x] Bildene er tatt på nytt og er like (andre gang; første gang var investorsiden ulik), og 8 avtrykk er regnet på nytt
- [x] Testfilene storyen rører, er grønne lokalt: 281 og 447 bestått (30.11), med koden som ble `2014eb6d`
- [x] Gjennomgangen med fire roller er tatt. ECH1 (middels) står åpent, så storyen er stoppet (regel 25): spørsmål 5
- [ ] CI er grønn i alle jobbene
- [ ] Flettet og ført

## Flettet 30.11

PR #183 er squash-flettet i `7e1e2c5a` 30.11 kl. 20:55, låst til head-en `7082fcef` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46499064373), med 6351 bestått og 101 hoppet over i jobben `pytest`. ECH1 (middels), en aksje som tas ut og inn igjen, står etter gruppens svar til periodene får egen tabell, som svaret 08.11 kl. 21:35 sa. Spørsmål 1–4 er tatt som foreslått. Ingen migrering. Koden når kveldsjobben først 01.12.
