---
title: 'Story 2.24: et delvis svar erstatter ikke et helt år med kurser'
type: 'code'
created: '2026-11-30'
status: 'done'
route: 'dispatch'
baseline_commit: '90c9d3d9'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
  - '{project-root}/_bmad-output/implementation-artifacts/deferred-work.md'
---

Skrevet 30.11 etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`,
steg 5, og gruppens svar 24.11 kl. 21:47 og 26.11 kl. 22:22; rådet anbefalte
det. Worktreen er `G74-lund-osen-2-24`, på grenen
`2-24-delvis-svar-erstatter-ikke-aaret`, fra main (`90c9d3d9`).

## Storyen

Som **bruker** vil jeg at kursene som alt er lagret, blir stående når EODHD
svarer med bare en del av året, så signalet ikke regnes av for få børsdager.

**Oppfyller:** G6 i kodegjennomgangen av v1 (B-ECH1, svaret 24.11 kl. 21:47),
FR-406 · **Begrenses av:** AD-5, AD-6, AD-7, NFR-01, regel 3, 16, 19, 20, 22
og 23; ingen migrering

**Avhenger av:** 2.2, 2.5. **Én økt:** ja.

## Det som er slått opp

- **Skrivingen.** `skriv_til_basen` i `src/fetch_prices.py` er den ene veien
  til tabellen `kurs` for hentingen (`_henting`), et nytt forsøk
  (`nytt_forsoek`) og innlesingen (`les_inn`). For hvert symbol i svaret
  kaller den `SqliteKurslager.erstatt_serie`. Det eneste den sjekker først,
  er at fila ikke er eldre enn serien i basen (`sist_hentet`).
- **Erstatningen.** `SqliteKurslager.erstatt_serie` i `src/lagring_sqlite.py`
  kjører `DELETE FROM kurs WHERE symbol = ?`, setter inn radene i svaret og
  oppdaterer `kursserie`, i én transaksjon (AD-5). Det er ingen upsert og
  ingen `legg_til_rad`: hele serien byttes, uansett hvor mange rader svaret
  har.
- **Kontrollen.** `kontroller_skriving` i `src/kursdata.py` avviser et symbol
  utenfor lista, en feil radtype, en tom serie og en tid uten sone. Antallet
  rader sjekkes ikke. Kommentaren ved den tomme serien viser til AD-5 og de
  175 handelsdagene, men tallet er ikke i koden.
- **Tallet 175.** `grep 175` i `src/` gir bare den kommentaren.
  `MINST_HANDELSDAGER = 51` i `src/fetch_prices.py` brukes bare til merknaden
  «for kort for MA50» i linja for et symbol i `hent_universet`. Serien lagres
  uansett. Dette er E9 i `deferred-work.md` («AD-5 krever minst 175
  handelsdager per henting, men ingen story har et kontrollpunkt for det»).
- **Feilen.** Et svar med for eksempel fem rader, der den siste er dagens,
  går gjennom `serie_fra_eodhd`, skrives til råfila og så til basen, og
  serien i basen er etterpå de fem radene. Aksjen har dagens kurs, så
  `manglende_i_basen` regner den som ferdig, og ingen ny kjøring samme kveld
  henter den igjen. Vurderingen for kvelden blir en rad med grunn, fordi
  signalet trenger 51 børsdager (`MINST_HANDELSDAGER`, `docs/hjelp.md`:
  «Signalet trenger 51 børsdager med kurser, og har aksjen færre, kan det
  ikke regnes»), og den raden kan ikke skrives om (AD-7).
- **Kravene.** FR-406: «Hver henting dekker **minst 175 børsdager** per
  symbol», og «Etter en henting har basen for hvert symbol nøyaktig radene i
  siste svar». AD-5: serien skjøtes aldri på, fordi EODHD regner den justerte
  kursen om bakover ved hvert utbytte, og «Hver henting dekker minst 175
  handelsdager». AD-6: råfila skrives aldri om. AD-7 gjelder `vurdering` og
  `KILogg`, ikke `kurs`.
- **En aksje som ikke skrives.** Et symbol `skriv_til_basen` ikke skriver, er
  ikke med i mengden den gir tilbake. `_henting` ender da med kode 1
  (`skrevne != set(serier)`), `skriv_vurderinger` gir aksjen grunnen
  `SYMBOL_FEILET`, og fordi basen ikke har dagens kurs for den, prøver
  `nytt_forsoek` den i neste kjøring samme kveld med kallene som er igjen av
  dagens (2.3b). Slik er det i dag for et symbol porten avviser.
- **Intervallet.** `bygg_intervall` henter fra `DAGER_TILBAKE = 364` dager
  før dagen kjøringen starter (`_henting`, `nytt_forsoek`). Første henting
  (2.3c) regner fra forrige børsdag, altså litt tidligere.
- **Hvem som ikke går denne veien.** `src/demo.py` kaller `erstatt_serie`
  rett på lageret, ikke `skriv_til_basen`. `src/omsetning.py` (2.13) skriver
  bare tabellen `omsetning` og rører ikke `kurs`. Hovedindeksen går gjennom
  `skriv_indeksen_til_basen` og `SqliteIndekslager`, til tabellen `indeks`.
- **Testene i dag.** Hjelperen `serie_til` i `tests/test_fetch_prices.py` gir
  60 rader, og de fleste testene av hentingen lagrer serier på 60 rader kveld
  etter kveld. Et krav om 175 rader for alle ville stoppet dem, og en aksje
  som er notert for mindre enn 175 børsdager siden.

## Det som gjøres

1. **Regelen**, i `skriv_til_basen`, før `erstatt_serie`. Et svar for en
   aksje skrives ikke når begge deler gjelder:
   - svaret har færre enn 175 børsdager (`MINST_BOERSDAGER`, FR-406 og AD-5);
   - basen har flere børsdager for aksjen innenfor året svaret skulle dekke,
     enn svaret har. Året regnes fra norsk dato for `hentet` minus
     `DAGER_TILBAKE`, som i `bygg_intervall`.

   Da står serien i basen urørt, med tiden den hadde, og aksjen er ikke med
   blant de skrevne. Ellers skrives svaret som før.

   *Endret 2026-11-30 under byggingen:* det andre vilkåret er **under
   halvparten** av børsdagene basen har i året, ikke «færre enn». Med «færre
   enn» feilet to tester i `tests/test_etterfyllingen_2_4.py`
   (`test_eldre_rader_er_kildens_nye` og
   `test_hullet_i_hovedindeksen_fylles_ogsaa`): de lagrer 64 rader og henter
   så 63, fordi kilden ikke lenger har den eldste dagen. Regelen var for
   streng, og testene er ikke rørt. En kort serie som mister en rad hos
   kilden, ville dessuten låst seg: hvert senere svar ville hatt færre rader
   enn basen. Et svar som mangler noen dager, rettes av neste fulle svar,
   mens en serie som er låst, ikke retter seg selv. Punkt 3 og 4 under
   gjelder med «under halvparten».
2. **Hele svaret avvises for aksjen; dagens rad skrives ikke alene.** Lageret
   har bare `erstatt_serie`, og AD-5 sier at serien aldri skjøtes på: en rad
   fra et nytt svar ved siden av eldre rader blander to justeringsgrunnlag.
   En egen skriving av dagens rad ville vært en `legg_til_rad`, som AD-5 sier
   ikke finnes. Aksjen står derfor som en som mangler dagens kurs, slik andre
   feil gjør: kode 1, grunnen `SYMBOL_FEILET` i kveldens rad, og et nytt
   forsøk samme kveld henter den igjen. Kommer det et fullt svar da, byttes
   serien, og vurderingen skrives over grunnen slik 2.3b gjør det.
3. **Hvorfor ikke bare «under 175».** En aksje uten kurser fra før lagres med
   det svaret gir, som i dag: en egen aksje som nettopp er fulgt, en aksje
   notert for kort tid siden, og den første hentingen i en tom base. En aksje
   med en kort serie i basen lagres også, så lenge svaret ikke har færre
   børsdager enn basen har i samme år. Ingen aksje som hentes i dag, slutter
   å hentes.
4. **Hvorfor ikke bare «færre enn i basen».** Antallet børsdager i et år
   svinger med helligdagene, og en rad som er eldre enn året, faller ut av et
   fullt svar. Derfor telles bare radene i basen innenfor året svaret skulle
   dekke, og et svar med minst 175 børsdager skrives alltid, slik FR-406 sier
   («nøyaktig radene i siste svar»).
5. **Utskriften.** Linja for aksjen sier at svaret ikke er skrevet, hvor
   mange børsdager svaret har, kravet, hvor mange basen har i samme år, og at
   serien i basen står. Bare antall og datoer, som resten av utskriften
   (regel 16). `_henting` sier til slutt hvilke aksjer som ikke ble skrevet,
   og at samme kommando kan kjøres igjen, slik den sier det for aksjer som
   feilet. `nytt_forsoek` sier det alt («Mangler fortsatt kursen …»).
6. **Råfila** skrives som før, med svaret slik det kom (AD-6). Rettingen
   ligger etter at fila er skrevet.
7. **`--les-inn`** går gjennom `skriv_til_basen` og følger samme regel: en
   fil med et delvis svar erstatter ikke året i basen, og innlesingen ender
   med kode 1, som for en serie som avvises i dag. Samme fil lest inn to
   ganger, og en fil lest inn i en base uten kurser, går som før.
8. **Det som ikke endres.** Demobasen og målingen av omsetning går ikke
   gjennom `skriv_til_basen` og er urørt. Hovedindeksen er urørt (spørsmål
   til gruppen). `kontroller_skriving`, `SqliteKurslager` og `MinneKurslager`
   er urørt, så porten er den samme. `prd.md` og arkitekturdokumentet endres
   ikke.
9. **Tekstene.** `docs/hjelp.md` sier i svaret om hull i kursene at hver
   henting erstatter kursene som er lagret. Der legges det til at et svar med
   bare en del av året ikke erstatter dem. Modulteksten og docstringen i
   `src/fetch_prices.py` følger koden.
10. **Testene** står i `tests/test_delvis_svar_2_24.py`. Tilstandene lages av
    hentingen selv, med faste øyeblikk, og testene feiler før rettingen.

## Resultatet

- **Koden.** `MINST_BOERSDAGER = 175` og `_delvis_svar` i
  `src/fetch_prices.py`, brukt i `skriv_til_basen` før `erstatt_serie`. Et
  svar skrives ikke når det har færre enn 175 børsdager og under halvparten
  av børsdagene basen har for aksjen fra og med norsk dato for `hentet`
  minus 364 dager. Serien i basen leses bare når aksjen har en serie fra før
  og svaret er under 175, så en vanlig kveld gir ingen ekstra lesing.
  `_henting` sier til slutt hvilke aksjer som ikke ble skrevet til basen, med
  samme råd som for aksjer som feilet. Lagrene, porten og migrasjonene er
  ikke rørt.
- **Dagens rad skrives ikke alene** (AD-5). Aksjen får kode 1, grunnen
  `symbol_feilet` i kveldens rad, og et nytt forsøk samme kveld henter den.
  Et fullt svar i forsøket bytter serien og skriver vurderingen over grunnen.
- **Hjelpen.** `docs/hjelp.md` sier i svaret om hull i kursene at et svar med
  bare en del av året ikke erstatter kursene som er lagret. README-en og
  `docs/installasjon.md` er ikke endret: installasjonen sier alt at kode 1
  betyr at noe som skulle vært hentet, mangler eller feilet.
- **Testene.** `tests/test_delvis_svar_2_24.py` har 29 tester. Mot koden før
  rettingen (`8ff27c2d`, med `git stash push src/ docs/`) feilet 11: de tre
  om året, utskriften og koden i `TestDelvisSvar`, de to i `TestNyttForsoek`,
  `test_en_under_kravet_skrives_ikke_naar_det_er_under_halvparten`, de tre
  parametrene i `test_en_under_halvparten_skrives_ikke`, parameteren
  `60-30-False` i `test_foerste_dag_i_aaret_teller_og_dagen_foer_ikke`, og
  `test_les_inn_av_fila_med_det_delvise_svaret_erstatter_ikke_aaret`. De 18
  som besto, er vakter for det som skal virke som før: de andre aksjene,
  råfila, en aksje uten kurser, korte serier, et fullt svar, grensene som
  skrives, og innlesingen. Den første utgaven av fila, med regelen «færre
  enn», hadde 23 tester, og 9 feilet før rettingen.
- **Kjørt etter rettingen**, i én pytest: den nye fila og 24 testfiler for
  hentingen, lagrene, innlesingen, etterfyllingen, ettertiden, målingen,
  demoen, meldingene, README-en og ruff: 1111 bestått og 16 hoppet over.
  `--dokumentene` og hele settet er ikke kjørt lokalt.
- **To ting som feilet underveis og er rettet i koden, ikke i testene.**
  Lesingen av serien i basen sto først foran hvert svar, og
  `test_en_feil_for_en_aksje_stopper_ikke_de_andre` i
  `tests/test_ettertid_2_17.py` feilet; nå leses serien bare når det trengs.
  Regelen «færre enn» stoppet de to testene i
  `tests/test_etterfyllingen_2_4.py`; se endringen under punkt 1.
- **Bildene og avtrykkene.** De endrede filene er `src/fetch_prices.py`,
  `docs/hjelp.md` og den nye testfila. Ingen av dem står i fillistene bak
  avtrykkene i `tests/test_docker.py`, så bildene er ikke tatt på nytt, og
  avtrykkene står. Testene for avtrykk, bilder og hjelpen i
  `tests/test_docker.py` er kjørt: 32 bestått.

### Tillegget 30.11

Etter gruppens svar 30.11 kl. 20:34–20:40 på spørsmål 1 og 5. Rådet
anbefalte det.

- **Regelen nå.** Et svar med færre enn 175 børsdager skrives ikke når det
  har under halvparten av børsdagene basen har for aksjen i året, eller har
  under 51 børsdager (`MINST_HANDELSDAGER`) når basen har minst 51 i året.
  Året er det samme som før. En aksje uten kurser fra før, og en serie i
  basen med under 51 børsdager, følger bare regelen om halvparten.
- **Linja i utskriften.** Et svar under 175 børsdager som skrives og har
  færre børsdager enn basen har i året, gir linja «<symbol>: skrevet. Svaret
  har N børsdager, under kravet på 175 (FR-406), og erstatter M i basen fra
  og med <dato> (story 2.24).» Bare symbol, antall og datoen året begynner
  (regel 16). Linja kommer også for en kort serie som mister en dag, for
  eksempel 63 som erstatter 64.
- **Koden.** `_i_aaret` teller børsdagene i basen i året, og `_delvis_svar`
  gir grunnen som står i linja «ikke skrevet», eller ingenting. Begge i
  `src/fetch_prices.py`. Serien i basen leses fortsatt bare når aksjen har
  en serie fra før og svaret er under 175.
- **Hjelpen.** Setningen i `docs/hjelp.md` sier nå begge vilkårene.
- **Testene.** `tests/test_delvis_svar_2_24.py` har 50 tester, 21 flere enn
  før tillegget: `TestUnder51` (9), `TestLinjaNaarEtKortSvarErstatter` (7),
  `test_en_fil_med_60_rader_kan_leses_inn_to_ganger` (VG1) og fire nye
  parametre i de to testene om halvparten. Mot koden før tillegget
  (`ad649cdd`) feilet 6 av 50: de tre parametrene i
  `test_under_51_mot_minst_51_i_basen_skrives_ikke`,
  `test_et_nytt_forsoek_foelger_samme_regel`,
  `test_126_som_erstatter_250_nevnes` og
  `test_en_kort_serie_som_mister_en_dag_nevnes`. Etter rettingen: 50 bestått.
- **Tester i fila som er endret med tillegget.** Fire steder hadde et svar
  under 51 mot minst 51 i basen som noe som skrives, og det avvises nå:
  parametrene (100, 50) og (61, 31) i `test_akkurat_halvparten_skrives`
  (byttet med (102, 51), (101, 51), (40, 20) og (41, 21)),
  `test_rader_eldre_enn_aaret_teller_ikke` (nå 45 i året og 23 i svaret, var
  60 og 31) og `test_foerste_dag_i_aaret_teller_og_dagen_foer_ikke` (nå 41
  og 42 i året, var 61 og 62). Hver har en linje om svaret 30.11. Ingen test
  i andre filer er endret, og ingen eldre test med korte serier feilet.
- **Dokumentene (spørsmål 5).** `prd-endringslogg.md` har en linje under
  «Endringer etter 12.11», AD-5 i spinen har en merknad datert 30.11, og E9
  i `deferred-work.md` har `resolved`. `prd.md` er ikke endret, og
  `tests/test_prd_9_11.py` og `tests/test_prd_sporing_9_20.py` er grønne med
  `--dokumentene` uten det: 28 bestått.
- **Kjørt etter tillegget** 30.11 kl. 20:53–21:02, én pytest om gangen:
  `test_delvis_svar_2_24.py` 50 bestått; `test_etterfyllingen_2_4.py`,
  `test_les_inn_2_23.py`, `test_kode_4_2_22.py` og `test_tatt_inn_9_28.py`
  90 bestått; `test_fetch_prices.py` i fire deler, 317 bestått og 16 hoppet
  over; `test_ettertid_2_17.py`, `test_ruff.py`, `test_readme.py`,
  `test_raadordene_9_12.py` og `test_meldingene_9_15.py` 61 bestått; de to
  PRD-filene 28 bestått; filene som leser spinen, med `--dokumentene`, 80
  bestått; avtrykk, bilder og hjelpen i `tests/test_docker.py` 32 bestått.
  Hele settet er ikke kjørt lokalt. Ingen fil bak bildene er endret.
- **Ikke gjort.** Hovedindeksen (spørsmål 4) står åpent. De lave funnene
  utenom VG1 står som i tabellen.

## Gjennomgangen 30.11

Én leser, bare med lesing, i fire roller: Blind Hunter, Edge Case Hunter,
Acceptance Auditor og Verification Gap. Den kjørte ikke pytest. 14 funn:
ingen høye, 4 på middels og 10 lave. **Funnene på middels står åpne, og
storyen er stoppet her uten å flettes** (regel 25 og instruksjonen 30.11,
steg 5). PR #185 står åpen. Leseren fant ingen vei der lagrede kurser går
tapt, og ingen henting som virker i dag, stopper.

| Id | Grad | Funnet | Status |
|---|---|---|---|
| BH1 | middels | Regelen kjenner ikke grensen på 51 børsdager: 100 i basen og 50 i svaret skrives, og aksjen har da dagens rad, så ingen ny kjøring henter den. `test_akkurat_halvparten_skrives` låser det | Rettet 30.11 etter svaret: under 51 mot minst 51 i basen avvises (`TestUnder51`) |
| ECH1 | middels | Et svar på 50–100 % av basen og under 175 skrives uten en linje i utskriften, for eksempel 126 mot 250. Det er svakere enn kontrollpunktet i storyen | Rettet 30.11 etter svaret: linja «skrevet. Svaret har … og erstatter …» (`TestLinjaNaarEtKortSvarErstatter`) |
| BH2 | middels | En aksje som får et delvis svar kveld etter kveld, gir kode 1 hver kveld, grunnen «hentingen feilet» på siden, og nye forsøk kl. 22:45, 23:15 og 23:45 som bruker kall. En fast kode 1 kan skjule andre feil | Står etter svaret: la det stå |
| AA1 | middels | FR-406 sier «Etter en henting har basen for hvert symbol nøyaktig radene i siste svar», som ikke gjelder for et delvis svar. AD-5 har ingen merknad, og E9 i `deferred-work.md` ingen `resolved` | Rettet 30.11 etter svaret: linja i `prd-endringslogg.md`, merknaden under AD-5 og `resolved` for E9. `prd.md` er ikke endret |
| BH3 | lav | Spørsmål 3 sa at ingenting bytter serien uten en endring for hånd. Vinduet på 364 dager glir, så serien byttes når de lagrede radene har falt ut av året | Rettet i spørsmål 3 |
| BH4 | lav | Ved `--les-inn` får et symbol utenfor lista grunnen «under halvparten», ikke «ikke et symbol i lista» | Står: utfallet er det samme |
| BH5 | lav | Serien i basen leses utenfor den indre `try`, så en rad `Kursrad` avviser, gir et unntak etter at fila er skrevet | Står: `skriv_vurderinger` har samme svakhet fra før |
| BH6 | lav | Rådet i sluttlinja stemmer ikke en dag børsen er stengt | Står |
| ECH2 | lav | Hovedindeksen er ikke vernet | Står: spørsmål 4 |
| ECH3 | lav | «Børsdager» i utskriften er antall rader | Står |
| AA2 | lav | Punkt 1 og 3 i «Det som gjøres» har ordlyden «færre enn», rettet bare med en merknad | Står |
| AA3 | lav | Hjelpen sier ikke at aksjen vises med «hentingen feilet» den kvelden | Står |
| VG1 | lav | `test_samme_fil_kan_leses_inn_to_ganger_som_foer` har 250 rader og kan ikke felle regelen | Rettet 30.11: `test_en_fil_med_60_rader_kan_leses_inn_to_ganger` |
| VG2 | lav | Tre mutanter felles ikke: UTC-dato for norsk dato, rekkefølgen «eldre fil» før «delvis», og at neste kvelds fulle svar bytter serien | Står |

Uten funn: grensene i regelen, vanlig drift (helg, ferie, en aksje med få
rader, en aksje tatt ut lenge og inn igjen), at en avvist aksje gir kode 1 og
ikke 3 eller 4, at et nytt forsøk og `--les-inn` følger samme regel, at
utskriften bare har antall, datoer og symboler (regel 16), og de åtte
mutantene leseren prøvde ved lesing.

## Spørsmål til gruppen

1. **Regelen: under halvparten.** Et svar med 174 børsdager mot 250 i basen
   skrives, fordi det er over halvparten. Storyen sier «færre børsdager enn
   kravet erstatter ikke kursene som er lagret». *Forslag:* la «under
   halvparten» stå. Et svar som mangler noen dager, har nok til signalet (51
   børsdager) og rettes av neste fulle svar, mens en strengere regel kan låse
   en kort serie som mister en rad hos kilden. Vil gruppen ha en strengere
   regel, er alternativet «færre enn i basen, med noen dagers slingring», og
   da må de to testene i 2.4 vurderes. *Lagt til 30.11 (BH1 og ECH1,
   middels):* regelen kjenner ikke grensen på 51 børsdager, så 50 mot 100 i
   basen skrives, og et svar mellom halvparten og 175 skrives uten en linje i
   utskriften. *Forslag til tillegg:* avvis også et svar under 51 når basen
   har minst 51 i året, og skriv en linje når et svar under 175 erstatter en
   lengre serie.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått, «under halvparten» står, med
   tillegget: et svar med under 51 børsdager avvises også når basen har minst
   51 børsdager for aksjen i året, og utskriften får en linje når et svar
   under 175 børsdager erstatter en lengre serie. Rådet anbefalte det.
2. **Dagens rad.** Hele svaret avvises for aksjen, så kvelden får en rad med
   grunn hvis ikke et nytt forsøk lykkes. *Forslag:* la det stå; å skrive
   dagens rad alene bryter AD-5.
   *Svar 30.11 kl. 20:34–20:40:* la det stå. Rådet anbefalte det.
3. **En serie som blir stående.** Gir kilden under halvparten kveld etter
   kveld for en aksje, står serien i basen, og hver kveld ender med kode 1.
   *Rettet 30.11 (gjennomgangen, BH3):* her sto det at ingenting bytter den
   uten en endring for hånd. Vinduet på 364 dager glir, så serien byttes når
   de lagrede radene har falt ut av året. *Lagt til 30.11 (BH2, middels):*
   imens viser siden «hentingen feilet» for aksjen, og kveldsjobben gjør nye
   forsøk kl. 22:45, 23:15 og 23:45, som bruker kall. *Forslag:* la det stå
   til det skjer; utskriften sier hvorfor. *Alternativet:* en vei ut, for
   eksempel at svaret skrives etter noen kvelder på rad.
   *Svar 30.11 kl. 20:34–20:40:* la det stå. Rådet anbefalte det.
4. **Hovedindeksen.** `skriv_indeksen_til_basen` bytter også hele serien, og
   et delvis svar for indeksen erstatter den som før. G6 gjelder kursene for
   aksjene. *Forslag:* en egen liten story hvis gruppen vil ha samme regel
   der; indeksen lagres bare fra første år i børskalenderen, så tallene blir
   andre.
   *30.11 kl. 20:34–20:40:* står åpent.
5. **FR-406 og AD-5.** Begge sier at hver henting dekker minst 175
   børsdager, og FR-406 sier «Etter en henting har basen for hvert symbol
   nøyaktig radene i siste svar». Det siste gjelder ikke lenger for et delvis
   svar. Dokumentene er ikke endret. *Forslag:* en linje i
   `prd-endringslogg.md` og en datert merknad under AD-5: «Et svar med færre
   enn 175 børsdager og under halvparten av børsdagene som er lagret for
   samme år, erstatter ikke serien (story 2.24). En aksje uten kurser fra før
   lagres med det svaret gir.» E9 i `deferred-work.md` kan da få `resolved`.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått, med ordlyden utvidet med
   tillegget om 51 børsdager: linja i `prd-endringslogg.md`, merknaden under
   AD-5 og `resolved` for E9. `prd.md` endres ikke. Rådet anbefalte det.
6. **Linja til slutt i hentingen.** «N aksjer ble ikke skrevet til basen: …»
   kommer nå også for en aksje porten avviser av en annen grunn. Før endte
   den kjøringen med kode 1 uten en linje til slutt. *Forslag:* la det stå.
   *Svar 30.11 kl. 20:34–20:40:* la det stå. Rådet anbefalte det.

## Grenser

- Ingen API-kall. `data/`, `.env` og `_privat/` røres ikke, og den ekte
  versjonen startes ikke. Kveldsjobben på PC-en røres ikke.
- Ingen migrering. Bare testbaser og råfiler under `tmp_path` (regel 22).
- Aldri to pytest samtidig. Lokalt kjøres testfilene storyen rører. Hele
  settet kjøres i CI.
- Ingen push, ingen PR og ingen fletting i denne økta. `epics.md`,
  `sprint-status.yaml` og `docs/kvalitetssikring.md` føres etterpå.

## Kontroll

- [x] Et svar med dagens rad, færre børsdager enn kravet og under halvparten av det basen har i året, erstatter ikke kursene som er lagret: radene i basen er de samme som før
- [x] Utskriften sier hva som skjedde, uten kurser (regel 16)
- [x] Kjøringen ender med kode 1, og råfila har svaret slik det kom (AD-6)
- [x] Et nytt forsøk samme kveld henter aksjen igjen, og et fullt svar bytter serien
- [x] En ny aksje uten kurser fra før lagres med det svaret gir
- [x] Et fullt svar erstatter serien som i dag
- [x] Grensene: 175 børsdager skrives og 174 ikke når det er under halvparten; akkurat halvparten skrives og én under ikke; første dag i året teller og dagen før ikke (*endret 30.11 med regelen; var «174 skrives ikke når basen har flere i samme år, og et svar med like mange som basen skrives»*)
- [x] `--les-inn` av en fil med et delvis svar erstatter ikke året, og samme fil kan leses inn to ganger som før
- [x] Testene feilet før rettingen: 11 av 29 på `8ff27c2d`
- [x] Ingen migrering, og ingen fil bak bildene er endret
- [x] Testfilene storyen rører, er grønne lokalt, og ruff er kjørt (regel 23): 1111 bestått og 16 hoppet over (30.11 kl. 18:01–18:13)
- [x] Gjennomgangen er tatt. Fire funn på middels står åpne, så storyen er stoppet (regel 25): spørsmål 1, 3 og 5
- [x] Tillegget 30.11 (svaret kl. 20:34–20:40): under 51 mot minst 51 i basen avvises, og et svar under 175 som erstatter en lengre serie, nevnes i utskriften. De nye testene feilet før rettingen: 6 av 50 på `ad649cdd`
- [x] Endringsloggen for PRD-en, merknaden under AD-5 og E9 er ført, og de to PRD-testfilene er grønne med `--dokumentene`
- [ ] CI er grønn
- [ ] Flettet

## Flettet 30.11

PR #185 er squash-flettet i `67d4e798` 30.11 kl. 21:14, låst til head-en `acdba96e` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46502443082), med 6401 bestått og 101 hoppet over i jobben `pytest`. Tillegget etter svaret (under 51 børsdager, og linja når et kort svar erstatter en lengre serie) ble gjennomgått av en ny leser, bare med lesing: 4 lave funn og ingen på middels eller høy grad. Av de fire på middels fra første gjennomgang er BH1, ECH1 og AA1 rettet, og BH2 står etter svaret: la det stå. Spørsmål 4 (hovedindeksen) står åpent. Ingen migrering. Koden når kveldsjobben først 01.12.
