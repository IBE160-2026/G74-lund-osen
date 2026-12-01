---
title: 'Story 10.16: teksten om én aksje består bare når hver setning er en av formene prompten gir'
type: 'code'
created: '2026-11-30'
status: 'done'
route: 'dispatch'
baseline_commit: 'd67519f0'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
---

Skrevet 30.11 etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md`,
steg 6, og gruppens svar kl. 20:34–20:40 på spørsmål 4 i spesifikasjonen for
10.12. Rådet anbefalte det. Storyen erstatter 10.12, som ble lukket uten
fletting. Worktreen er `G74-lund-osen-10-16`, på grenen
`10-16-teksten-bestaar-bare-med-formene`, fra main (`d67519f0`), etter at
10.15 og 10.14 er flettet og ført.

## Storyen

Som **bruker som leser KI-teksten** vil jeg at teksten om en aksje bare har
setninger appen kjenner, med tallene og ordene fra aksjens egne data den
dagen, så det jeg leser, ikke kan være et råd, en spådom eller et oppdiktet
tall.

**Oppfyller:** G1 og G2 i kodegjennomgangen av v1, de åpne funnene i 10.12
(A1–A7), NFR-06, FR-603 · **Begrenses av:** FR-601, FR-602, FR-604, AD-7,
AD-8, AD-10, regel 3, 16, 22 og 23; ingen migrering, og ingen tekst i den
ekte basen lages på nytt

**Avhenger av:** 10.2, 10.9, 10.10 og grenen for 10.12 (testsetningene og de
to gjennomgangene). **Én økt:** nei, trolig to.

## Det som er slått opp

- **Kontrollen i dag.** `kontroller` i `src/ki_kontroll.py` har fire punkter
  som leser ord og former de kjenner: retning og styrke, tallene, råd og
  gjetning. Det de ikke kjenner, slipper gjennom. Modulen sier det selv:
  «Kontrollen er grov: den fanger ord, ikke mening (FR-603).»
- **De sju setningene og 10.12.** Kodegjennomgangen av v1 fant sju setninger
  med oppdiktede tall eller råd som besto (G1 og G2). Story 10.12 la til en
  lukket ordliste (`src/ordvakt.py`) og en regel for tallenes plass, på
  grenen `10-12-kontrollen-fanger-tall-og-raad`. Første gjennomgang fant 2
  høye og 11 på middels, som ble rettet. Andre gjennomgang fant 2 høye (A1 og
  A2) og 6 på middels (A3–A7 og B1) i rettingene. Grenen er ikke flettet, og
  `src/ordvakt.py` finnes ikke på main.
- **Mønsteret finnes for teksten om dagen.** `kontroller_dagen` i
  `src/ki_dagen.py` tar ut formene prompten gir (`_F_*`), prøver tallene i
  dem mot feltene i grunnlaget, og stopper alt som står igjen utenom
  bindeordene.
- **Formene prompten gir for én aksje.** `REGLER` i `src/ki_prompt.py`
  (promptversjon 6) gir én form per sjekk og fortegn, og to former med felter
  i ‹ › for mønstrene. `lag_prompt` gir setningen om de siste 20 børsdagene
  (`setning_om_retningene`) og ordlyden om hovedindeksen
  (`ordlyd_om_hovedindeksen`) ferdige, og `UTENFOR` ber om merket når
  grunnlaget har `merke`. `src/ki_eksempel.py` har de samme formene som
  ferdige setninger (`SJEKKENE`, `MERKET`, `tekst_om_aksjen`). Prompten gir
  ingen form for styrken og ingen for retningen, bortsett fra linja «Når
  retningen er Ingen, skriv at signalet ikke har noen retning.»
- **Tekstene som finnes.** KI-loggen i den ekte basen ble lest 30.11 kl.
  21:44 med `mode=ro`, med samme sha256 før og etter (regel 22). Den har 198
  tekster for én aksje med promptversjon 6 som har bestått (181 da de ble
  lest 26.11), og 75, 150 og 48 med versjon 2, 3 og 5. De 198 består av 28
  ulike setninger når tallene tas ut: de 9 formene for sjekkene, de to
  ordlydene om hovedindeksen, 9 varianter av setningen om de siste 20
  børsdagene, setningen om de siste 5, setningen om den siste måneden med og
  uten «minst», og fem setninger om retningen: «Signalet har en positiv
  retning.» med negativ og blandet, «Signalet har en Positiv retning.» og
  «Signalet har ingen retning.» Setningene er skilt med linjeskift. Ingen
  tekst har fet skrift eller andre tegn enn bokstaver, tall, punktum, komma
  og hvitt rom. Alle 198 har de tre sjekkene først, i rekkefølgen trend,
  bevegelse og interesse, og 5 til 8 setninger. Merket står ikke i noen
  tekst ennå (story 10.14 er nettopp flettet).
- **Importene.** `ki_eksempel.py` importerer `ki_dagen.py`, som importerer
  `ki_kontroll.py`. Kontrollen kan derfor ikke hente `SJEKKENE` fra
  `ki_eksempel.py` uten at importene går i ring.
- **Visningen.** `bygg_ki_visning` i `src/ki_visning.py` viser en rad som har
  bestått, og `tests/test_ki_visning.py` krever at webserveren ikke
  importerer `ki_kontroll` eller `ki_prompt` (AD-10).

## Det som gjøres

1. **Formene på ett sted.** `src/ki_formene.py` er ny og ren: ingen modell,
   ingen nettkall og ingen base, og den importerer bare `ki_prompt.py`.
   `SJEKKENE` og `MERKET` flyttes dit fra `ki_eksempel.py`, som henter dem
   derfra, og de to setningene med tall lages av `setning_om_samme_vei` og
   `setning_om_skift`, som `tekst_om_aksjen` også bruker. Da kan prompten,
   eksempelteksten og kontrollen ikke si ulikt. `del_i_setninger` deler
   teksten på hvitt rom etter punktum, utropstegn eller spørsmålstegn, og
   `les_setning` gir formen en setning er, eller ingenting.
2. **Punkt 5 i kontrollen.** `kontroller` får et femte punkt etter de fire
   som står: hver setning skal være en av formene, ordrett fra stor
   forbokstav til punktum, og det som er fylt inn, skal stemme med
   grunnlaget. Punkt 1–4 står foran som før, så grunnene fortsatt sier hva
   som er galt i en setning utenfor formene.

| Form | Det som prøves mot grunnlaget |
|---|---|
| Én setning per sjekk: trend, bevegelse og interesse, hver med formen for +1, −1 og 0 (`SJEKKENE`) | Formen er den for fortegnet i `trend`, `bevegelse` eller `interesse` |
| «Signalet har en positiv retning.», med negativ eller blandet, også med stor forbokstav i retningen | Retningen er `retning` |
| «Signalet har ingen retning.» og «Signalet har ikke noen retning.» | `retning` er Ingen |
| «Aksjen gikk samme vei som hovedindeksen.» og «Aksjen gikk motsatt vei av hovedindeksen.» | Setningen er den `ordlyd_om_hovedindeksen` gir, og ingen når den gir ingenting |
| «Av de siste 20 børsdagene var signalet …» og «Av de N vurderte børsdagene av de siste 20 var signalet …» | Setningen er nøyaktig den `setning_om_retningene` gir |
| «Aksjen gikk samme vei som hovedindeksen N av de N dagene som kunne telles av de siste 5 børsdagene.» | Tallene er `siste_5_samme_vei` og `siste_5_kunne_telles`, og setningen står ikke når det første er 0 eller mangler |
| «Den siste måneden skiftet retningen N ganger.» og «… minst N ganger.» | Tallet er `siste_måned_skift`, «minst» står bare med `siste_måned_merke`, og da alltid |
| «Grensene er ikke målt på denne aksjen.» (`MERKET`) | Grunnlaget har `merke` |

3. **Valgene.** Hver form står høyst én gang. Rekkefølgen kreves ikke, og en
   tekst som mangler en setning, består: kontrollen stopper det som ikke
   stemmer, og krever ikke at alt er sagt. En tekst uten noen setning består
   ikke. Styrken har ingen form, så «Styrken er 2.» stoppes også når tallet
   er riktig. Fet skrift tåles ikke, fordi ingen tekst har det. Valgene står
   som spørsmål under.
4. **Det som tas fra 10.12.** Testsetningene: de sju, og setningene fra
   funnene i de to gjennomgangene. Ordlista (`ordvakt.py`), regelen for
   tallenes plass, de nye enhetene og prøven av andre tegn tas ikke med: med
   lukkede former kan ingen setning med et annet ord, tall eller tegn bestå.
   Vakta i visningen fra 10.12 tas heller ikke med (spørsmål 4).
5. **De eldre testene.** Tester med frie setninger som skal bestå, endres
   etter hva de låser: låser de et av punktene 1–4, sier de nå at grunnene
   ikke har det punktet. Trenger de bare en tekst som består, får de en tekst
   av formene for grunnlaget i testen. Ingen test slettes.
6. **Visningen endres ikke.** Rader som har bestått, vises som før (AD-7).
7. **Dokumentene.** Hjelpen, FR-603 i `prd.md` med en linje i endringsloggen,
   og raden for FR-603 i `prd-sporing.md`.

## Resultatet

- `src/ki_formene.py` er ny, med formene, `del_i_setninger`, `les_setning` og
  `grunner_fra_formene`. `kontroller` i `src/ki_kontroll.py` kaller den som
  punkt 5, etter punkt 1–4, og grunnene begynner med «5:». `src/ki_eksempel.py`
  henter `SJEKKENE`, `MERKET` og de to setningene med tall derfra. Prompten er
  ikke endret.
- `tests/test_formene_10_16.py` har 230 tester. Før rettingen feilet 197 av
  dem, kjørt 30.11 kl. 21:51 mot `ki_kontroll.py` og `ki_eksempel.py` fra main
  og uten `ki_formene.py`: 21 av 22 i `TestDeSjuSetningene`, 52 av 52 i
  `TestFunneneFra1012`, 68 av 69 i `TestFormeneMedOppdiktetInnhold`, 1 av 26 i
  `TestAltPromptenGirBestaar`, 39 av 44 i `TestSetningeneOgSkilletegnene` og
  16 av 17 i `TestFormenePaaEttSted`. Fila ble samlet uten rettingen, så alle
  197 feilet på en påstand, ikke på import. Mange av dem feilet fordi grunnen
  fra punkt 5 manglet, også der en eldre grunn alt stoppet teksten. Etter
  rettingen består alle 230.
- **Den ekte basen**, lest 30.11 kl. 21:46 med `mode=ro`, med samme sha256
  før og etter: alle 198 tekstene med promptversjon 6 som har bestått, består
  den nye kontrollen. Av tekstene med eldre promptversjoner består 0 av 75
  (versjon 2), 0 av 150 (versjon 3) og 0 av 48 (versjon 5). Alle stoppes av
  punkt 5, «setningen … er ikke en av formene», og 21 av de 48 med versjon 5
  også av regelen om tall som er 0 fra 10.10, som før denne storyen.
- **Prøven på nytt 01.12 kl. 00:10**, med skriptet i repoet
  (`proeve-10-16-formene-mot-basen.py`, §58 i `malinger.md`): 214 av 214 med
  promptversjon 6 består, alle skrevet av `lokal`, `gemma4:e4b`, og de består
  av 29 ulike setninger. De eldre versjonene er som 30.11.
- **Demotekstene:** alle 13 i `src/demo_ki_tekster.json` består med
  grunnlaget i raden. Fila er ikke rørt.
- **De eldre testene.** 138 tilfeller i 40 tester feilet med punkt 5, i fire
  filer (kjørt 30.11 kl. 21:51–21:57). De er tilpasset slik, og ingen test er
  slettet:

| Fil | Slag a: påstanden gjelder punkt 1–4 | Slag b: teksten er en form |
|---|---|---|
| `tests/test_ki_modell.py` | 30 tester (31 påstander), med `_eldre` og `_foer_formene` | `GOD_TEKST`, som 3 tester feilet på |
| `tests/test_ki_teksten_forklarer.py` | 3 tester | ingen |
| `tests/test_ki_tekst.py` | ingen | `GOD_TEKST`, som 3 tester feilet på; `tests/test_tomt_svar_10_15.py` og `tests/test_utenfor_maalingen_10_14.py` henter den derfra |
| `tests/test_ki_tjenestene.py` | ingen | `TEKST`, som 1 test feilet på |

- **Kjørt etter rettingen**, 30.11 kl. 21:55–22:11 og 23:51–23:59, i korte
  kjøringer, aldri hele settet. Alle er grønne: den nye fila og
  `test_ki_modell`, `test_ki_teksten_forklarer`, `test_ki_tekst`,
  `test_ki_tjenestene`, `test_ki_visning`, `test_ki_dagen`, `test_ki_grunnlag`,
  `test_ki_lokal`, `test_demo_ki`, `test_rikere_ki_tekster` med tillegget,
  `test_mest_av_bransjene`, `test_raadordene_9_12`, `test_tomt_svar_10_15`,
  `test_utenfor_maalingen_10_14`, `test_dagen_ferdig`, `test_valgt_dag_10_13`,
  `test_ettertid_2_17`, `test_snarveien_foer_nettleseren_3_7`,
  `test_de_lave_funnene_9_10`, `test_aksjesiden_8_20a`, `test_fetch_prices`
  (317 bestått og 16 hoppet over), `test_kveldshenting`, `test_funnene_8_2b`,
  `test_funnene_8_23`, `test_innstillinger_ki`, `test_ruff` og
  `test_docker` (158 bestått). Dokumenttestene `test_prd_9_11`,
  `test_prd_sporing_9_20`, `test_hjelpetekster` og `test_readme` med
  `--dokumentene` ga 85 bestått, og de samme med `test_designforslaget` uten
  flagget 123. Resten av settet er ikke kjørt lokalt; CI kjører det.
- **Bildene** er tatt på nytt i demoen på port 8927, to ganger. Første runde
  ga 18 like og 2 ulike (`notatpanelet-demo.png` og `vis-meg-rundt-demo.png`),
  andre runde ga 20 like og 0 ulike, som i 10.12: avviket var når bildet ble
  tatt. Ingen bilder er byttet. Avtrykkene er regnet ut: 0 av 8 er endret,
  fordi ingen av filene bak bildene er rørt. `src/ki_formene.py` står ikke i
  fillista bak aksjesidebildet, fordi visningen ikke bruker den.

## Gjennomgangen med fire roller (01.12)

Én gjennomgang i fire roller etter at grenen var pushet (PR #188). Funnene
er ført her slik de ble gitt videre: 0 høye, 4 på middels og 10 lave. To på
middels er rettet, og to står åpne som spørsmål 7 og 8. **Storyen er stoppet
for fletting til gruppen har svart på spørsmål 7 og 8 (regel 25).** Ingen grad
er satt ned.

| Id | Grad | Funnet | Gjort |
|---|---|---|---|
| TH1 | middels | `test_tekstene_fra_45_stoppes` i `tests/test_ki_modell.py` besto om `_dagene` ble tatt ut av punkt 1, fordi `all(...)` over en tom liste er sann etter tilpasningen | Rettet: testen krever at `_eldre(svar)` har en grunn. Med `_dagene` satt til å gi en tom liste feiler testen. De tre andre tilpassede linjene med `all(` eller `any(` er lest: den ene har en `any(...)` foran som krever grunnen, og de to i `test_riktige_tekster_bestaar` sier at ingen grunn om dagene står, som før |
| AK1 | middels | «198 av 198» var bare et tall: skriptet lå utenfor repoet, og kjøringen var ikke ført | Rettet: `proeve-10-16-formene-mot-basen.py` ligger ved siden av spesifikasjonen, og kjøringen 01.12 kl. 00:10 står som §58 i `malinger.md`: 214 av 214, alle fra `lokal`, `gemma4:e4b` |
| GT1 | middels | Merket kreves ordrett, men prompten gir det bare som en bisetning, ingen modell er prøvd, og ingen tekst i loggen har merket | Åpent: spørsmål 7 |
| GT2 | middels | Prompten er urørt og inviterer til setninger punkt 5 stopper, og gir ingen form for retningen. Prøven gjelder bare én tjeneste | Åpent: spørsmål 8. Spesifikasjonen, PRD-en, hjelpen og koden sier nå at setningene om retningen er målt, ikke gitt av prompten |
| TH2 | lav | Tekst limt rett etter punktum var bare prøvd for formen for trenden | Rettet: `test_en_form_limt_etter_punktum`, med retningen, de siste 5, måneden, de siste 20 og ordlyden |
| TH3 | lav | `True` i grunnlaget var ikke prøvd | Rettet: `test_et_fortegn_som_ikke_er_et_heltall` og `test_et_antall_som_er_true`. Koden stoppet dem alt |
| BL3 | lav | `setning_om_samme_vei` bruker `.get` for `siste_5_kunne_telles`, der `ki_eksempel.py` før brukte `[...]` | Står, med en kommentar og en test: med `[...]` ville kontrollen kastet `KeyError` for et grunnlag uten feltet. Nå stopper den setningen |
| BL1 | lav | Koden og grunnen i loggen sier punkt 5, FR-603 sier punkt 6 | Rettet: punkt 6 i FR-603 sier at grunnen i loggen har tallet 5, og docstringene i `ki_kontroll.py` og `ki_formene.py` sier det samme. Ført i endringsloggen |
| AK2 | lav | Setningene som har bestått, sto ikke som egen liste i testfila | Rettet: `DE_SOM_HAR_BESTAATT` med de 29 setningene, og fire tester over lista |
| BL2 | lav | Verdier i `Form` som ikke brukes, og `_RETNINGSORDENE` importert som privat navn fra `ki_prompt.py` | Åpent, lavt. *Forslag:* la stå til prompten endres (spørsmål 8), og gi da navnet uten understrek |
| BL4 | lav | Ingen grense for hvor mange grunner en lang tekst gir | Åpent, lavt. Hver grunn er klippet til 60 tegn av setningen. *Forslag:* en grense på antallet i en egen liten story hvis loggen viser lange grunner |
| GT3 | lav | «Signalet har Ingen retning.» med stor I stoppes, mens «Positiv» med stor P består | Åpent, lavt. Ingen tekst i loggen har den. *Forslag:* avgjøres med spørsmål 8, der prompten gir setningen ordrett |
| GT4 | lav | Hvitt rom fra Unicode, som hardt mellomrom, leses som mellomrom og kan nå siden | Åpent, lavt. *Forslag:* la kontrollen bare godta vanlig mellomrom og linjeskift, i en egen liten story |
| AK3 | lav | Storyen nevner styrken, men styrken har ingen form | Åpent: spørsmål 1 |

Mutasjonen for TH1 ble prøvd i arbeidsmappa 01.12 kl. 00:27 og tatt bort
igjen, og er ikke committet: med `grunner += _dagene(tekst)` byttet med en tom
liste feilet testen, og uten mutasjonen består den. Etter rettingene har
`tests/test_formene_10_16.py` 330 tester (230 før gjennomgangen). Kjørt 01.12
kl. 00:28–00:29, én om gangen: `test_formene_10_16` 330 bestått,
`test_ki_modell` 571, `test_ki_teksten_forklarer` og `test_ruff` 78,
dokumenttestene med `test_designforslaget` 123, `test_kvalitetssikring` og
`test_dokumenttestene` 30, og testen i `test_omsetning` som leser `malinger.md`.

## Svarene 01.12 og promptversjon 7

Gruppen svarte 01.12 kl. 10:07 på spørsmål 1–8 (instruksjonen kl. 12:48 i
`docs/ai-prompts/2026-12-01.md`, steg 2). Rådet anbefalte alle. Spørsmål 1–6
tas som foreslått. Spørsmål 7 og 8 gir en ny promptversjon, med gruppens ord:
«prompten sier at teksten bare kan ha formene; hver form gis ordrett, også
«Grensene er ikke målt på denne aksjen.» og en form for retningen; linjene som
ber om andre setninger, tas ut. Kontrollen og formene skal stemme med
prompten. Testen skal feile før rettingen. Hjelpen, bildene og avtrykkene
følger med.»

### Det som er slått opp

- **Versjonen i driften.** `PROMPTVERSJON` brukes tre steder: i raden
  `lag_ki_rad_med_slag` og `_uten_tekst` lager i `src/ki_modell.py`, og i
  `_rad_uten_kall` i `src/ki_tekst.py`. `lag_ki_tekster` lager bare raden for en
  aksje som mangler den (`logg.les(...) is not None` hoppes over), og bare for
  inneværende børsdag (`skrivbar() != dato` stopper steget). En ny versjon
  lager derfor ingen tekst på nytt for en dag som alt har en (AD-7): den
  første kveldshentingen etter at koden er på main, og etter at den ekte
  versjonen er startet på nytt, skriver radene sine med versjon 7. Eldre rader
  står med versjon 2, 3, 5 og 6.
- **Visningen** (`src/ki_visning.py`) leser ikke versjonen for teksten om én
  aksje. `for_promptversjon` gjelder bare teksten om dagen (`dag-1`).
  Innstillingene, hjelpetekstene og malene nevner ikke versjonen. Loggen
  lagrer den som tekst (`lagring_sqlite.py`), uten liste over lovlige verdier.
- **Demoen.** Hver rad i `src/demo_ki_tekster.json` har promptens avtrykk
  (`promptavtrykk` i `src/demo_ki.py`), og testene avviser en rad med et annet
  avtrykk. Radene må derfor lages på nytt når prompten endres. De som står nå,
  er skrevet av `gemma4:e4b`.
- **Dokumentene.** `prd.md` (FR-603 og FR-605) og `docs/hjelp.md` nevner ikke
  versjonsnummeret. «Hva som sendes» i `docs/kilder-og-rettigheter.md` gjelder
  grunnlaget, som ikke endres: modellen får de samme opplysningene som før.
- **Linjene som ber om andre setninger**, i `REGLER` i versjon 6: «Forklaringen
  skal være lett å forstå for en som ikke kjenner reglene.», «Si med vanlige ord
  hva sjekken måler og hva den ga», «Beskriv hver sjekk slik fortegnet står i
  opplysningene», «Når du sier noe om én sjekk, bruk navnet på sjekken», «Skriv
  «ingen sjekk» bare når styrken er 0», «Når du nevner flere sjekker, ta dem i
  rekkefølgen», «Når retningen er Ingen, skriv at signalet ikke har noen
  retning», «Du kan vise til dem, for eksempel «se endringen i tabellen»», «Du
  kan forklare regelen, for eksempel at en sjekk ikke ga utslag», «Når du
  forklarer regelen, bruk «fordi»» og «Etter «fordi» står «ikke» foran verbet».
- **Kontrollen krever ingenting utover formene.** Punkt 1–4 og `_moenstrene`
  stopper bare; ingen av dem krever at teksten har en bestemt setning. Punkt 5
  krever heller ikke fullstendighet (svaret på spørsmål 2).

### Det som gjøres

1. **Formene er kilden, og prompten bygges av dem.** `src/ki_formene.py` får
   også ordlydene om hovedindeksen og setningen om de siste 20 børsdagene, og
   importerer ingen andre moduler i appen. `src/ki_prompt.py` henter formene
   derfra og setter dem inn i reglene, så prompten og kontrollen ikke kan si
   ulikt. Navnene i `ki_prompt.py` står, så de som importerer dem, virker som
   før.
2. **Promptversjon 7.** Reglene sier at teksten bare kan ha setningene i
   lista, ordrett, hver høyst én gang, og ingen andre. Lista har de ni formene
   for sjekkene, én setning for hver retning («Signalet har en positiv
   retning.», negativ og blandet, og «Signalet har ingen retning.»), merket,
   ordlyden om hovedindeksen og setningene om de tre mønstrene. Merket gis
   ordrett i linja prompten får for en egen aksje utenfor målingen. Linjene over
   er tatt ut. Forbudene mot råd, spådommer, årsaker, bransjen og varigheten
   står, fordi de ikke ber om noen setning.
3. **Kontrollen følger prompten.** «Signalet har ikke noen retning.» er ikke
   lenger en form, fordi prompten ikke gir den og ingen tekst i loggen har den.
   **Ett unntak:** retningen med stor forbokstav, «Signalet har en Positiv
   retning.», består fortsatt, selv om prompten gir den med liten. Feltet i
   opplysningene heter «Positiv», modellen har kopiert det i tekster som har
   bestått, og setningen sier det samme. Uten unntaket ville tekster fra
   versjon 6 som har bestått, ikke lenger bestå i prøven i §58, og en riktig
   tekst ville bli stoppet for en stor bokstav. Det er et valg, ikke et
   spørsmål: gruppen kan ta det ut når versjon 7 har gått en stund.
4. **Eksempelskriveren** (`src/ki_eksempel.py`) skriver setningen om retningen
   etter sjekkene, som prompten ber om. Demotekstene lages på nytt.
5. **Testene** feiler før rettingen: prompten gir hver form ordrett, hver form
   prompten gir, består punkt 5 med et passende grunnlag, kontrollen godtar
   ingen form prompten ikke gir (utenom unntaket), og linjene over står ikke
   lenger i reglene.
6. **Dokumentene**, bildene og avtrykkene følger med.
7. **Prøvekjøringen (steg 3) forberedes, men kjøres ikke her:** et skript ved
   siden av `proeve-10-16-formene-mot-basen.py` som lager tekstene for de tre
   siste børsdagene i en kopi av basen med `gemma4:e4b`, uten å skrive i
   kopien.

### Resultatet 01.12

*Rettet 01.12 (gjennomgangen av promptversjon 7, BL3):* punktene under om
demotekstene, bildene og pushen gjaldt kl. 13:16. Etter det er demotekstene
laget med Gemma, bildene og avtrykkene tatt, grenen pushet, og prompten endret
én gang til etter gjennomgangen. Det som gjelder nå, står i «Prøvekjøringen
01.12» og «Gjennomgangen av promptversjon 7 (01.12)» under.

*Rettet 01.12 (AK2):* testene og koden ligger i samme commit, `08e5733f`, så
«28 av 49 feilet før rettingen» kan ikke leses av historikken. Tallet kan
gjentas slik: sjekk ut `9929a627` i en egen worktree, hent testfila med
`git show 08e5733f:tests/test_promptversjon_7_10_16.py`, og kjør den. Gjennomgangen
fant at én av de fem som feilet i `TestKontrollenOgPromptenStemmer`, feilet
med en TypeError, ikke på en påstand.

- **Promptversjon 7** står i `src/ki_prompt.py`. Reglene bygges av formene i
  `src/ki_formene.py` (`regler`), og `REGLER`, `UTENFOR`, `lag_prompt` og de
  andre navnene står som før. Ordlydene om hovedindeksen og
  `setning_om_retningene` er flyttet til `ki_formene.py`, som nå ikke
  importerer noen annen modul i appen. Linja for merket,
  `UTENFOR`, er «Setningen om grensene: Grensene er ikke målt på denne
  aksjen.», og står under opplysningene. Opplysningene modellen får, er de
  samme som i versjon 6. Avtrykket for versjon 7 står i `AVTRYKK` i
  `tests/test_ki_modell.py`.
- **Kontrollen:** «Signalet har ikke noen retning.» er tatt ut av formene.
  Ellers er `kontroller` ikke endret. Unntaket for stor forbokstav i
  retningen står, med en egen test.
- **`tests/test_promptversjon_7_10_16.py`** har 49 tester. Før rettingen
  feilet 28 av dem (kl. 12:54, mot koden på `9929a627`): 21 av 31 i
  `TestPromptenSierBareFormene`, 5 av 16 i `TestKontrollenOgPromptenStemmer`
  og 2 av 2 i `TestDemotekstene`. Etter rettingen består alle 49.
- **Eldre tester som låste linjene som er tatt ut**, er snudd: de sier nå at
  linja ikke står, og hva som står i stedet, med en linje om 10.16. Ingen er
  slettet. I `tests/test_ki_modell.py`: `test_regelen_forklares_med_fordi`,
  `test_versjon_6` (og ny `test_versjon_7`),
  `test_teksten_kan_vise_til_tallene_paa_siden`,
  `test_en_sjekk_med_navnet_og_ingen_sjekk_bare_ved_styrke_0`,
  `test_retningen_ingen_skrives_som_ingen_retning`,
  `test_ordstillingen_og_rekkefoelgen_staar_i_reglene` (to tilfeller) og
  `test_ordstillingen_og_rekkefoelgen_staar_der_spesifikasjonen_sier`. I
  `tests/test_ki_teksten_forklarer.py` to tester, i
  `tests/test_rikere_ki_tekster.py` to, og i `tests/test_formene_10_16.py`
  seks, der «ikke noen retning» sto som en form.
- **Kjørt 01.12 kl. 12:56–13:15**, én kjøring om gangen: 1094 bestått og 1
  feilet i `test_rikere_ki_tekster`, `test_promptversjon_7_10_16`,
  `test_formene_10_16`, `test_ki_modell`, `test_ki_teksten_forklarer` og
  `test_ruff`; 315 bestått i `test_ki_tekst`, `test_ki_tjenestene` og
  `test_utenfor_maalingen_10_14`; 64, 128 og 173 i testfilene for hentingen
  og sidene; 81 i `test_demo`; 56 i `test_demoproeven`,
  `test_kvalitetssikring` og `test_dokumenttestene`; 123 i dokumenttestene;
  317 bestått og 16 hoppet over i `test_fetch_prices`; og 155 bestått og 3
  feilet i `test_docker`. De fire som feiler, står under.
- **Demotekstene står åpne.** Gruppen avgjorde 11.11 kl. 16:05 at
  demotekstene skrives av Gemma, ikke av eksempelskriveren, og
  `test_demotekstene_er_fra_gemma_i_de_nye_formene` låser det. Radene må
  lages på nytt når prompten endres, og ingen modell kunne kalles her. Fila
  `src/demo_ki_tekster.json` er derfor laget midlertidig med
  `uv run python src/demo_ki.py --eksempel`, i en egen commit, så resten av
  testene kan kjøres: 13 av 13 består kontrollen. Fire tester er røde til
  tekstene er laget med Gemma: den nevnte, og tre i `tests/test_docker.py`
  som sier at aksjesidebildet og avtrykkene må tas på nytt. Det gjøres etter
  prøvekjøringen, når det er kjent om prompten står: `uv run python
  src/demo_ki.py`, så bildene og `avtrykk.py`. Grenen er ikke pushet med de
  røde testene.
- **Prøveskriptet** for steg 3 er
  `proeve-10-16-promptversjon-7-med-gemma.py`, ved siden av denne fila. Det
  er ikke kjørt mot en modell. Vaktene og tellingen er prøvd uten modell og
  uten nett, med en falsk modell og en liten base i en midlertidig mappe.
  Skriptet åpner kopien med `mode=ro` og skriver ingenting i den: radene for
  de tre dagene finnes alt med versjon 6, og de nye tekstene lages uten å
  lagres. Den ekte basen har 18 rader for aksjer på hver av de tre siste
  børsdagene (lest 01.12 kl. 13:04 med `mode=ro`, samme sha256 før og
  etter), altså 54 tekster, og ingen av radene har merket i grunnlaget.
  Prøven sier derfor ingenting om setningen om grensene uten `--med-merke N`,
  som lager N tekster til med merket lagt til i grunnlaget.
- **Bildene og avtrykkene** er ikke tatt på nytt: de venter på demotekstene.
- **Fra hvilken kveld:** den første kveldshentingen etter at grenen er
  flettet og den ekte versjonen er startet på nytt, skriver tekstene sine med
  versjon 7. Ingen eldre tekst lages på nytt.

### Prøvekjøringen 01.12

*Lagt til 01.12 (etter gjennomgangen av promptversjon 7):* kjøringen kl.
13:18 under gjaldt prompten før GT1–GT4 (avtrykket `ac461360…`) og står som
historikk. Kjøringen som gjelder prompten slik den er nå (`ed2105fe…`), er
den kl. 13:56, under «Prøvekjøringen på nytt».

Steg 3 i instruksjonen kl. 12:48, kjørt 01.12 kl. 13:18:17–13:19:56 på
`53ee3b24`, og ført som §59 i `malinger.md`. Kommandoen var
`uv run -q python _bmad-output/implementation-artifacts/proeve-10-16-promptversjon-7-med-gemma.py <kopi> --med-merke 5`,
med en kopi av basen i en midlertidig mappe utenfor repoet og utenfor
`ose-kopier`. Kopien ble slettet etterpå.

- Promptversjon 7, `lokal`, `gemma4:e4b`. Børsdagene 26.11, 27.11 og 30.11,
  54 rader for aksjer, alle med versjon 6 fra før.
- **Laget 54 av 54, besto 54, stoppet 0, og modellen feilet for 0:** 18 per
  dag. Ingen setning ble stoppet, så det er ingen setninger å føre som
  spørsmål.
- **Merket:** ingen av de 54 radene har merket «Utenfor målingen» i
  grunnlaget, og ingen tekst har setningen om grensene. `--med-merke 5` er
  vårt tillegg utover de tre dagene i instruksjonen: de fem første radene
  30.11 ble sendt én gang til med merket lagt til i grunnlaget, og telt for
  seg. Laget 5, besto 5, og alle 5 har setningen om grensene.
- 99,0 s i alt, median 1,40 s per tekst, og lengste kall 17,9 s (det første).
  Ollama slapp modellen etterpå.
- sha256 for den ekte basen var lik før og etter (`5d7cdc1b…f71b`), og
  kopien var lik den ekte og uendret. Ingen nøkkel til skytjenestene eller
  EODHD var satt i prosessen, EODHD ble ikke kalt, kveldsjobben sto som
  Ready, og ingen pytest gikk. Ollama kjørte i Docker: Docker Desktop og bare
  tjenesten `ollama` ble startet kl. 13:17 og stoppet kl. 13:21. Appen ble
  ikke startet.

**Det prøven ikke viser.** Den gjelder bare den lokale modellen. Gemini,
Anthropic og OpenAI er ikke prøvd med versjon 7, og en av dem kan skrive
setninger kontrollen stopper. Den gjelder tre børsdager og 54 grunnlag, ikke
alle kombinasjoner av fortegn og mønstre. Setningen om grensene er prøvd med
merket lagt til i fem grunnlag, ikke med en ekte egen aksje utenfor
målingen.

**Demotekstene** er laget på nytt 01.12 kl. 13:20 med
`uv run -q python src/demo_ki.py`, samme modell og uten nøkler i prosessen:
13 besto kontrollen, 0 ble stoppet, og modellen feilet for 0, på 30,8 s. Det
er et valg i denne økta, ikke gruppens avgjørelse, og gruppen får beskjed:
svaret 11.11 kl. 16:05 sier at demotekstene skrives av Gemma, prompten er
endret, og instruksjonen krever at bildene og avtrykkene følger med. Det var
samme modell som steg 3 tillater, og bare oppdiktede selskaper. De
midlertidige eksempeltekstene fra `1cfe3ad6` er erstattet i `caf8ceac`. Alle
13 tekstene er nøyaktig setningene prompten gir for grunnlaget i raden
(`test_demotekstene_er_det_prompten_gir`).

**Bildene** er tatt på nytt i demoen på port 8927, to ganger med samme
utfall: 18 like og 2 ulike. De to er byttet, med samme mål som før:
`docs/appen/aksjesiden-brfe-demo.png` og
`docs/appen/mobil/notatene-brfe-390-demo.png`, som begge viser KI-teksten for
BRFE, nå med setningen om retningen. Avtrykkene er regnet ut: 6 av 8 er
endret, 15 steder i `tests/test_docker.py`, og `test_docker` er grønn. De
fire testene som var røde, består.

### Gjennomgangen av promptversjon 7 (01.12)

Én gjennomgang i fire roller av `ebb15d6b..7b49b229`, promptversjon 7 og
prøvekjøringen kl. 13:18. Funnene er ført slik de ble gitt videre: 0 høye, 1
på middels og 15 lave. GT1 ligger innenfor gruppens bestilling («linjene som
ber om andre setninger, tas ut») og er rettet, ikke spurt om. Ingen grad er
satt ned. Prompten ble endret, så versjonen står som 7 med nytt avtrykk
(den er ikke flettet og ikke i bruk), og demotekstene og prøvekjøringen er
tatt på nytt.

| Id | Grad | Funnet | Gjort |
|---|---|---|---|
| GT1 | middels | To linjer fra versjon 6 kunne leses som lov til setninger utenfor formene: «Mangler feltet, skal du ikke si noe om hvordan aksjen gikk», og «andre tall enn antallene i opplysningene», der styrken er et antall uten form | Rettet i `3549c0e5`: feltet aksjen er bare med for ordlyden, tallene er bare de i formene, og teksten nevner ikke styrken. Ved ny lesing av hele prompten er også «Setningene om mønstrene kan likevel si …» og «da tar du ikke med den delen av formen» tatt ut |
| GT2 | lav | Rekkefølgen ble sagt på tre måter | Rettet i `3549c0e5`: «Til slutt» om mønstrene, og linjene under opplysningene kommer som lista i reglene: grensene, ordlyden om hovedindeksen og setningen om de siste 20. Den eldre testen låser at ordlyden kommer etter opplysningene, og trengte ikke snus |
| GT3 | lav | Tre forbud forsvant med linjene de sto i | Rettet i `3549c0e5`: «Ikke bruk «skyldes» eller «indikerer».» (beslutningen 16.10 kl. 22:33) og «Ikke si at en sjekk ga utslag når den ikke ga det, eller at den ga et annet utslag enn det som står i opplysningene.» står som rene forbud. «Ikke gjenta tallene» er dekket av linja om tallene og står ikke som egen linje |
| GT4 | lav | Ett skift ga «1 ganger» | Rettet i `3549c0e5`: «1 gang» i prompten og i kontrollen, og «ganger» for alle andre tall. De andre mønstersetningene har ikke feilen. Se «1 ganger» under |
| TH1 | lav | `test_kontrollen_godtar_ingen_fast_setning_prompten_ikke_gir` gjorde ikke det navnet sier | Rettet i `3549c0e5`: `les_setning` leser bare de 13 faste setningene (`faste_setninger`) og de 4 formene med noe fylt inn (`FORMENE_MED_INNHOLD`), testen låser antallene, og ordlydene legges ikke lenger inn for hånd |
| TH2 | lav | Formene i testen var hentet fra koden | Rettet i `3549c0e5`: de ni formene og den første regelen står skrevet for hånd i testfila |
| TH3 | lav | De gamle ordlydene fra GT1 sto ikke i `TATT_UT` | Rettet i `3549c0e5`: seks ordlyder er lagt til |
| BL1 | lav | Docstringene sa at demotekstene var laget med eksempelskriveren, og «promptversjon 6» i `ki_eksempel.py` | Rettet i `3549c0e5` |
| BL2 | lav | Snudde tester hadde navn og docstring som sa det motsatte av påstandene | Rettet i `3549c0e5`: én linje øverst i hver docstring om hva testen låser nå. Navnene står |
| BL3 | lav | «Resultatet 01.12» sa det motsatte av delen under | Rettet her: en datert linje øverst i «Resultatet 01.12» |
| BL4 | lav | `--med-merke` uten tall ga en traceback, og et punktum manglet i §59 | Rettet i `f482622c` og `814a2f88` |
| AK1 | lav, middels hvis gruppen mente at radene skulle skrives | Bestillingen sier «Lag KI-tekstene … i kopien», men skriptet åpner kopien med `mode=ro` og lagrer ingenting | Åpent: spørsmål 10 |
| AK2 | lav | «28 av 49 feilet før» kan ikke leses av historikken | Rettet her: den daterte linja øverst i «Resultatet 01.12», med kommandoen |
| AK3 | lav | sha256 for den ekte basen var tatt for hånd | Rettet i `f482622c`: `--ekte` |
| AK4 | lav | Prøven sa ikke hvilke former grunnlagene dekket | Rettet i `f482622c`: skriptet teller tekster per form, se tabellen under |
| AK5 | lav | Demotekstene ble laget med Gemma utenfor steg 3 | Åpent: spørsmål 9 |
| AK6 | lav | `docs/hjelp.md` nevnte ikke setningen om retningen, og sa at appen ber modellen si at grensene ikke er målt | Rettet: hjelpen sier at teksten har en setning om retningen, og at appen gir modellen setningen om grensene |

**Forbudene som står i reglene**, ordrett i `FORBUDENE` i
`tests/test_promptversjon_7_10_16.py`, ti linjer: tall som er 0; de eneste
tallene i teksten, og at styrken, kurser og prosenter ikke nevnes; ikke et
annet utslag enn opplysningene; «skyldes» og «indikerer»; hva mønstrene betyr,
og ordene «mønster», «tendens», «pleier», «gjentar seg» og «oftere»; bransjen,
børsen og antallet aksjer; at hovedindeksen og bransjen ikke forklarer
signalet; hvor lenge signalet har vart; råd, «bør», «verdt å følge», «følg
med» og hva som vil skje; og årsaker.

**«1 ganger».** Et valg i økta, ikke gruppens avgjørelse: «1 ganger» er ikke
et unntak, slik stor forbokstav i retningen er. 4 av de 214 tekstene med
promptversjon 6 som har bestått, har ett skift og «1 ganger» (lest 01.12 kl.
13:46 med `mode=ro`, samme sha256 før og etter). En ny måling med kontrollen
slik den er nå, ville gitt 210 av 214. Tallene i §58 gjaldt kontrollen slik
den var da. Radene og visningen berøres ikke.

**Før rettingen:** 13 av 62 i `tests/test_promptversjon_7_10_16.py` feilet
kl. 13:47 mot koden på `11c1edbc`: seks nye tilfeller i
`test_linjene_som_ba_om_andre_setninger_er_tatt_ut`, to i
`test_ett_skift_er_1_gang`, og én hver i de fem andre nye testene utenom
`test_de_ni_formene_og_foerste_regel_staar_ordrett`, som besto før også,
fordi formene ikke er endret. Testene og koden ligger i samme commit,
`3549c0e5`.

### Prøvekjøringen på nytt 01.12

Kjørt 01.12 kl. 13:56:12–13:57:48 på `814a2f88`, etter GT1–GT4, og ført i
§59 i `malinger.md`. Kommandoen var
`uv run -q python _bmad-output/implementation-artifacts/proeve-10-16-promptversjon-7-med-gemma.py <kopi> --ekte <den ekte basen> --med-merke 5`,
med kopien i en midlertidig mappe utenfor repoet og utenfor `ose-kopier`.
Kopien ble slettet etterpå.

- **Laget 54 av 54, besto 54, stoppet 0, og modellen feilet for 0:** 18 per
  dag, for 26.11, 27.11 og 30.11. Ingen setning ble stoppet.
- **Merket:** 0 av de 54 radene har merket i grunnlaget. Med merket lagt til
  i fem grunnlag (`--med-merke`): laget 5, besto 5, og alle 5 har setningen om
  grensene.
- 96,1 s i alt, median 1,34 s per tekst, og lengste kall 17,9 s (det første).
- sha256 for den ekte basen var lik før og etter, både fra skriptet
  (`--ekte`) og tatt for hånd (`5d7cdc1b…f71b`). Kopien var lik den ekte ved
  start, og uendret. Ingen nøkkel var satt i prosessen, kveldsjobben sto som
  Ready, og ingen pytest gikk. Docker Desktop og tjenesten `ollama` ble
  startet kl. 13:55:56 og stoppet kl. 13:58:35, og modellen ble sluppet.

Formene i de 59 tekstene som besto (de 54 og de 5 med merket lagt til):

| Form | Tekster |
|---|---:|
| trend +1, −1, 0 | 21, 28, 10 |
| bevegelse +1, −1, 0 | 9, 6, 44 |
| interesse +1, −1, 0 | 8, 14, 37 |
| retningen positiv, negativ, blandet, ingen | 17, 22, 14, 6 |
| merket | 5 |
| ordlyden om hovedindeksen, samme vei og motsatt vei | 37, 22 |
| setningen om de siste 20 børsdagene | 59 |
| setningen om de siste 5 børsdagene | 58 |
| setningen om den siste måneden, uten og med «minst» | 48, 11 |
| ett skift («1 gang») | 0 |

**Det prøven ikke viser.** Som for den første kjøringen: bare den lokale
modellen, tre børsdager og 54 grunnlag, og merket bare lagt til i fem
grunnlag. I tillegg: ingen av grunnlagene hadde ett skift, så formen «1 gang»
er ikke prøvd med modellen. Den er prøvd i testene, med eksempelskriveren.

**Demotekstene** ble laget på nytt kl. 13:57:48–13:58:17 med
`uv run -q python src/demo_ki.py`, samme modell: 13 besto kontrollen, 0 ble
stoppet, og modellen feilet for 0, på 27,1 s (`0f5e05cf`, commiten med
demotekstene etter GT1–GT4). Alle 13 har de samme setningene i samme
rekkefølge som tekstene fra kl. 13:20. Fire av dem har mellomrom der de før
hadde linjeskift mellom setningene. **Bildene** er tatt på nytt: 20 like og 0
ulike, så ingen bilder er byttet. Avtrykkene er regnet ut: 6 av 8 er endret,
15 steder. Testene som var røde mens demotekstene hadde det gamle avtrykket,
består.

### Den smale gjennomgangen av rettingene (01.12)

Én gjennomgang av `11c1edbc..2854ddc9`, altså rettingene etter gjennomgangen
av promptversjon 7. Funnene er ført slik de ble gitt videre: 0 høye, 0 på
middels og 5 lave nye. Alle funnene fra forrige runde er lukket eller ført
som spørsmål 9 og 10, og ingen grad er satt ned. Gjennomgangen bekreftet:

- GT1 er lukket.
- 2909 grunnlag ga 0 feil: hver setning prompten gir, sendt gjennom
  `kontroller`, også med 0, 1 og 11 skift, med og uten «minst».
- «1 gang» består og stoppes der den skal.
- De 13 demotekstene består og har avtrykket `ed2105fe…`.
- `tests/test_promptversjon_7_10_16.py` har 62 tester, og ingen eldre test er
  svekket.

De fem nye funnene er alle lave og står åpne, med forslag. Ingen av dem er
rettet nå, fordi prompten ikke skal få nytt avtrykk etter prøvekjøringen.

| Id | Grad | Funnet | Forslag |
|---|---|---|---|
| R-GT1 | lav | Linja om tallene i forbudene, «De eneste tallene i teksten er de som står i setningene over, og tallene du setter inn for feltene i ‹ ›.», dekker bokstavelig ikke setningen om de siste 20 børsdagene, som står under opplysningene. Gemma skrev setningen i 59 av 59 tekster | «… i setningene over og i setningene under opplysningene …» ved neste promptversjon. Det krever nytt avtrykk, nye demotekster og en ny prøve |
| R-GT2 | lav | Formen gis ordrett som «… ‹siste_måned_skift› ganger.», og unntaket «1 gang» kommer to setninger senere. Ingen modell er prøvd med ett skift | `--med-skift-1 N` i prøveskriptet ved neste kjøring |
| R-AK1 | lav | «1 ganger» i eldre tekster fikk ikke unntak, mens stor forbokstav i retningen fikk det, med begrunnelsen om §58 | Åpent: spørsmål 11 |
| R-AK2 | lav | «én hver i de fem andre nye testene» stemmer ikke: det var fire nye og én endret | Rettet her, i linja under |
| R-TH1 | lav | Ingen av de fem settene med mønstre i `_grunnlagene` har ett skift, så veien fra prompten gjennom `formene_i_prompten` og eksempelskriveren til `kontroller` er ikke prøvd med «1 gang» i testene, bare direkte | Et sjette sett med mønstre, i story 10.19 eller ved neste promptversjon |

*Rettet 01.12 (R-AK2):* de 13 som feilet før rettingen kl. 13:47, var 6 + 2 +
4 + 1: seks nye tilfeller i
`test_linjene_som_ba_om_andre_setninger_er_tatt_ut`, to i
`test_ett_skift_er_1_gang`, én i hver av de fire nye testene
`test_feltet_aksjen_er_bare_med_for_ordlyden`, `test_forbudene_som_staar`,
`test_formene_kontrollen_kjenner_er_talt` og
`test_rekkefoelgen_sies_paa_en_maate`, og én i den endrede testen
`test_kontrollen_godtar_ingen_fast_setning_prompten_ikke_gir`.

## Det som ikke gjøres

- Ingen tekst lages på nytt, og ingen rad i KI-loggen endres.
- Prompten endres ikke, så promptversjonen står som 6. *Rettet 01.12:* etter svarene på spørsmål 7 og 8
  er promptversjonen 7, se «Svarene 01.12 og promptversjon 7».
- Ingen modell kalles, og ingen migrasjon lages.
- Teksten om dagen har alt lukkede former (`kontroller_dagen`) og røres ikke.

## Spørsmål til gruppen

1. **Styrken har ingen form.** Storyen nevner styrken som eksempel på noe som
   fylles inn, men prompten gir ingen setning for den, og ingen av de 198
   tekstene sier den. «Styrken er 2.» stoppes derfor, og A1 («Signalet har
   styrke 3.») med den. *Forslag:* la det stå. En form for styrken krever en
   ny promptversjon, og siden viser styrken selv.
   *Svar 01.12 kl. 10:07:* som foreslått: styrken får ingen form, og en setning om styrken stoppes. Rådet anbefalte det.
2. **Rekkefølgen og fullstendigheten kreves ikke.** En tekst med bare to av
   sjekkene, eller med sjekkene i en annen rekkefølge, består. Alle de 198
   tekstene har de tre sjekkene først og i rekkefølge, så et krav ville ikke
   stoppet noen av dem. *Forslag:* la det stå: en tekst som sier mindre, sier
   ikke noe galt.
   *Svar 01.12 kl. 10:07:* som foreslått: rekkefølgen og fullstendigheten kreves ikke. Rådet anbefalte det.
3. **Hver form høyst én gang, og en tom tekst består ikke.** *Forslag:* la
   det stå.
   *Svar 01.12 kl. 10:07:* som foreslått: hver form står høyst én gang, og en tom tekst består ikke. Rådet anbefalte det.
4. **Eldre promptversjoner i visningen.** Ingen av de 75, 150 og 48 tekstene
   med versjon 2, 3 og 5 som har bestått, består den nye kontrollen, fordi de
   har friere setninger. *Forslag:* visningen endres ikke, og radene vises som
   før: de besto kontrollen som gjaldt da, og raden står (AD-7). Da er delen
   av G2 om at visningen stopper det samme som kontrollen, ikke lukket for
   eldre rader. *Alternativet:* visningen viser bare rader med dagens
   promptversjon, eller prøver formene selv. Da mister 273 rader teksten sin
   på eldre datoer.
   *Svar 01.12 kl. 10:07:* som foreslått: visningen endres ikke, og rader som har bestått, vises som før. Rådet anbefalte det.
5. **Eldre tester som bare sier at en fri tekst stoppes.** Noen eldre tester
   sier bare at en tekst ikke består, uten å se på grunnen: 9 linjer i
   `tests/test_ki_modell.py`, 8 i `tests/test_ki_teksten_forklarer.py` og 2 i
   `tests/test_rikere_ki_tekster.py` (talt med søk 30.11, ikke lest én for én).
   Med punkt 5 består de også om punktet de var skrevet for, ble tatt ut.
   *Forslag:* en egen liten story som lar dem se på grunnen fra punktet sitt,
   eller som tar ut det i punkt 1–4 som punkt 5 nå dekker. Ikke i denne
   storyen, fordi den ikke fjerner eldre kode.
   *Svar 01.12 kl. 10:07:* som foreslått, og de svakere eldre testene blir en liten story i backlog. Rådet anbefalte det.
6. **Hjelpeteksten bak «?».** `docs/hjelp.md` sier hva kontrollen gjør nå.
   Teksten bak «?» ved «Signalet forklart» (`src/hjelpetekster.py`) er ikke
   endret: den sier at tall med prikket strek er sjekket, ikke hvordan.
   *Forslag:* la den stå.
   *Svar 01.12 kl. 10:07:* som foreslått: teksten bak «?» står. Rådet anbefalte det.
7. **Merket kreves ordrett, men prompten gir det ikke ordrett (GT1, middels,
   åpent).** Kontrollen godtar bare «Grensene er ikke målt på denne aksjen.»
   Prompten sier, i `UTENFOR` i `src/ki_prompt.py`: «Si at grensene ikke er
   målt på denne aksjen.» Ingen modell er prøvd med det, og ingen av de 214
   tekstene har merket. Skriver modellen setningen med andre ord, stoppes
   teksten, og i verste fall får ingen egen aksje utenfor målingen KI-tekst.
   Da kommer heller ikke teksten story 10.18 venter på. *Forslag:* prompten gir
   setningen ordrett, som ordlyden om hovedindeksen. Det er en ny
   promptversjon, og ingen modell kan prøves i denne storyen, så det krever
   gruppens svar.
   *Svar 01.12 kl. 10:07:* en ny promptversjon i `src/ki_prompt.py`, der hver form gis ordrett, også «Grensene er ikke målt på denne aksjen.» Se «Svarene 01.12 og promptversjon 7». Rådet anbefalte det.
8. **Prompten er urørt og ber fortsatt om mer enn formene (GT2, middels,
   åpent).** Reglene i prompten sier blant annet «Du kan vise til dem, for
   eksempel «se endringen i tabellen»», «Skriv «ingen sjekk» bare når styrken
   er 0» og «Du kan forklare regelen, for eksempel at en sjekk ikke ga
   utslag». En tekst som følger dem, stoppes av punkt 5. Prompten gir heller
   ingen form for retningen: setningene kontrollen godtar, er dem tekstene i
   loggen har, og de er målt, ikke gitt. 214 av 214 gjelder bare `lokal`,
   `gemma4:e4b`, som har skrevet alle tekstene. For en annen tjeneste kan mange
   tekster bli stoppet, og omfanget er ikke målt. *Forslag:* en ny
   promptversjon som sier at teksten bare kan ha formene, gir setningen om
   retningen ordrett og tar ut linjene som inviterer til andre setninger. Til
   gruppen har svart, står kontrollen som den er.
   *Svar 01.12 kl. 10:07:* en ny promptversjon i `src/ki_prompt.py`: prompten sier at teksten bare kan ha formene, hver form gis ordrett, også en form for retningen, og linjene som ber om andre setninger, tas ut. Kontrollen og formene skal stemme med prompten. Se «Svarene 01.12 og promptversjon 7». Rådet anbefalte det.

9. **Demotekstene ble laget med Gemma utenfor steg 3 (AK5, lav).** Steg 3 i
   instruksjonen gjelder tekstene for de tre siste børsdagene i kopien.
   Demotekstene ble laget med samme modell to ganger 01.12, kl. 13:20 og kl.
   13:57, fordi gruppens svar 11.11 kl. 16:05 sier at de skrives av Gemma,
   prompten var endret, og bildene og avtrykkene skulle følge med. Det var et
   valg i økta, med bare oppdiktede selskaper. *Forslag:* la dem stå.
   *Svar 01.12 kl. 17:39:* som foreslått: demotekstene står. Rådet anbefalte det.
10. **Radene ble ikke skrevet i kopien (AK1, lav, middels hvis gruppen mente
    at radene skulle skrives).** Bestillingen sier «Lag KI-tekstene for de tre
    siste børsdagene i kopien». Skriptet åpner kopien med `mode=ro` og lager
    tekstene gjennom `lag_ki_rad` (prompten, modellen og kontrollen, som i
    hentingen) uten å lagre dem. Å skrive dem krever at radene som står,
    slettes, og `ki_logg` har triggere som avviser sletting, så skriptet måtte
    tatt dem bort i kopien, og `SqliteKILogg.skriv` godtar bare inneværende
    børsdag, så klokka måtte settes for hver dag. *Forslag:* la prøven stå.
    *Alternativet:* skrive de nye radene i en ny, tom base i samme midlertidige
    mappe, og lese dem tilbake.
    *Svar 01.12 kl. 17:39:* som foreslått: prøven står, og radene skrives ikke. Rådet anbefalte det.

11. **«1 ganger» i eldre tekster fikk ikke unntak (R-AK1, lav).** Ett skift
    skrives nå «1 gang», og «1 ganger» stoppes. 4 av de 214 tekstene med
    promptversjon 6 som har bestått, har «1 ganger», og ville ikke bestått en
    ny måling. Radene og visningen berøres ikke. Stor forbokstav i retningen
    fikk derimot et unntak, begrunnet med at tekstene i §58 ellers ikke ville
    bestått. *Forslag:* la det stå: «1 ganger» er en skrivefeil prompten ikke
    lenger gir, mens stor forbokstav følger feltet i opplysningene.
    *Alternativet:* et unntak for «1 ganger», som for stor forbokstav.
    *Svar 01.12 kl. 17:39:* som foreslått: det står, og «1 ganger» får ikke unntak. Rådet anbefalte det.

## Grenser

- Testene kaller ingen modell og gjør ingen nettkall (AD-8). Basen leses
  bare med `mode=ro` i en prøvekjøring (regel 22), og ingen tekst eller tall
  fra den står i en sporet fil utenom antallene over (regel 16).
- `data/`, `.env` og `_privat/` røres ikke. Bildene og avtrykkene tas som i
  10.12, i demoen på port 8927.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen (`b5b212d7`)
- [x] Testfila feiler før rettingen, med de sju setningene: 197 av 230
- [x] De høye funnene og funnene på middels fra begge gjennomgangene av 10.12 består ikke
- [x] Hver form med et oppdiktet tall eller ord består ikke, og grunnen sier hva
- [x] Alt `tekst_om_aksjen` kan lage, består, og demotekstene består
- [x] Tekstene med dagens promptversjon som har bestått i den ekte basen, består fortsatt: 198 av 198 (lest med `mode=ro`, samme sha256 før og etter). *Merknad 01.12 (R-AK1):* tallet gjaldt versjon 6 og kontrollen slik den var 30.11. En ny måling med kontrollen slik den er nå, gir 210 av 214, fordi «1 ganger» ikke lenger er en form (spørsmål 11)
- [x] De eldre testene er tilpasset, og ingen er slettet
- [x] Hjelpen, FR-603, endringsloggen og sporingen sier det kontrollen gjør
- [x] Bildene er tatt på nytt, og avtrykkene er regnet ut
- [x] Promptversjon 7: testfila feilet før rettingen (28 av 49), og hver form prompten gir, består kontrollen
- [x] Demotekstene er laget på nytt med Gemma, og bildene og avtrykkene er tatt etter det
- [x] Prøvekjøringen med `gemma4:e4b` er kjørt 01.12, og alle 54 tekstene besto
- [x] `ruff check` og `ruff format --check` er grønne
- [x] Gjennomgangen med fire roller er tatt 01.12: 0 høye, 4 på middels og 10 lave
- [x] GT1 og GT2 på middels: gruppen svarte 01.12 kl. 10:07, og promptversjon 7 er bygget
- [x] Gjennomgangen med fire roller av promptversjon 7 og prøvekjøringen er tatt 01.12: 0 høye, 1 på middels og 15 lave. GT1 på middels er rettet
- [x] Prøvekjøringen og demotekstene er tatt på nytt etter rettingene: 54 av 54 besto
- [x] Den smale gjennomgangen av rettingene er tatt 01.12: 0 høye, 0 på middels og 5 lave, som står åpne med forslag
- [x] Spørsmål 9, 10 og 11 er svart på (AK5 lav; AK1 lav, middels hvis gruppen mente at radene skulle skrives; R-AK1 lav): gruppen svarte 01.12 kl. 17:39, og alle tre står som foreslått
- [x] CI er grønn, og PR-en er flettet låst til head-en

## Flettet 01.12

PR #188 er squash-flettet i `7129a09d` 01.12 kl. 14:32, låst til head-en `ca1f33f7` (main flettet inn i grenen), etter instruksjonen kl. 12:46 i `docs/ai-prompts/2026-12-01.md` og gruppens svar 01.12 kl. 10:07. CI var grønn i alle fire jobbene (run 46653628697), med 6942 bestått og 101 hoppet over i jobben `pytest`. Jobben på macOS ble avbrutt første gang uten at et steg startet, og besto da den ble kjørt på nytt. Etter svarene: spørsmål 1–6 er tatt som foreslått, de svakere eldre testene er story 10.19 i backlog, og prompten har versjon 7, som bare gir formene. Prøvekjøringen 01.12 kl. 13:56 med `gemma4:e4b` på en kopi av basen: 54 av 54 tekster for de tre siste børsdagene besto, og 5 av 5 med merket lagt til i grunnlaget. Gjennomgangen av promptversjon 7 hadde ett funn på middels, som er rettet, og den smale gjennomgangen av rettingene hadde ingen på middels eller høy grad. Spørsmål 9, 10 og 11 står åpne, alle lave, og tre lave funn om prompten står til neste promptversjon. Ingen migrering. Kveldsjobben bruker promptversjon 7 første gang 02.12, fordi den kjører commiten main hadde ved midnatt.

*Lagt til 2026-12-01 (gruppens svar kl. 17:39, rådet anbefalte det):* spørsmål 9, 10 og 11 er svart på, og alle tre står som foreslått. Ingen kode er endret.
