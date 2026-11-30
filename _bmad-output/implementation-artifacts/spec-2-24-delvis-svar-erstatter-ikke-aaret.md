---
title: 'Story 2.24: et delvis svar erstatter ikke et helt år med kurser'
type: 'code'
created: '2026-11-30'
status: 'in-progress'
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

## Grenser

- Ingen API-kall. `data/`, `.env` og `_privat/` røres ikke, og den ekte
  versjonen startes ikke. Kveldsjobben på PC-en røres ikke.
- Ingen migrering. Bare testbaser og råfiler under `tmp_path` (regel 22).
- Aldri to pytest samtidig. Lokalt kjøres testfilene storyen rører. Hele
  settet kjøres i CI.
- Ingen push, ingen PR og ingen fletting i denne økta. `epics.md`,
  `sprint-status.yaml` og `docs/kvalitetssikring.md` føres etterpå.

## Kontroll

- [ ] Et svar med dagens rad og færre børsdager enn kravet erstatter ikke kursene som er lagret: radene i basen er de samme som før
- [ ] Utskriften sier hva som skjedde, uten kurser (regel 16)
- [ ] Kjøringen ender med kode 1, og råfila har svaret slik det kom (AD-6)
- [ ] Et nytt forsøk samme kveld henter aksjen igjen, og et fullt svar bytter serien
- [ ] En ny aksje uten kurser fra før lagres med det svaret gir
- [ ] Et fullt svar erstatter serien som i dag
- [ ] Grensene: 175 børsdager skrives, 174 skrives ikke når basen har flere i samme år, og et svar med like mange som basen skrives
- [ ] `--les-inn` av en fil med et delvis svar erstatter ikke året, og samme fil kan leses inn to ganger som før
- [ ] Testene feilet før rettingen
- [ ] Ingen migrering, og ingen fil bak bildene er endret
- [ ] Testfilene storyen rører, er grønne lokalt, og ruff er kjørt (regel 23)
- [ ] Gjennomgangen er tatt
- [ ] CI er grønn
- [ ] Flettet
