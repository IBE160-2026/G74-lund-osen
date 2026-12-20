---
title: 'Story 4.4: ferdige setninger når feltet finnes, og en reservetekst når kontrollen stopper KI-teksten'
type: 'feature'
created: '2026-12-18'
updated: '2026-12-20T21:07'
status: 'review'
route: 'dispatch'
baseline_commit: 'df7842b3'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-18.md'
  - '{project-root}/src/ki_prompt.py'
  - '{project-root}/src/ki_formene.py'
  - '{project-root}/src/ki_dagen.py'
  - '{project-root}/src/ki_eksempel.py'
  - '{project-root}/src/ki_visning.py'
---

Skrevet 18.12 kl. 22:53 (`date`) på grenen `story-4-4-ferdige-setninger` i worktreen
`G74-lund-osen-4-4`, som står på `df7842b3` (`origin/main`). Storyen kommer fra
gruppens svar 18.12 kl. 22:45 og tillegget kl. 22:47 i `docs/ai-prompts/2026-12-18.md`,
med nattillegget: gruppen er ikke til stede, spec-en godkjennes i økta hvis den følger
målet i steg 2, og PR-en står åpen til gruppen fletter. Basen, kopiene og `data/` er ikke
lest, ingen API-kall er gjort, og ingen modell er kjørt.

Gruppen la storyen i Epic 4. Tekststoriene har til nå stått i Epic 10. Nummeret følger
beskjeden: 4.4, etter 4.3.

## Storyen

Som **bruker som leser KI-teksten** vil jeg få en tekst som stemmer med tallene på siden,
også i en ny installasjon, i stedet for «stoppet av kontrollen». Og som **gruppen** vil vi
at modellen bare får setninger den kan gjengi ordrett, så kontrollen ikke stopper tekster
fordi prompten viste en form for et felt som mangler, eller med feil bøyning.

## Funnene, slått opp i koden (steg 1)

Linjenumrene gjelder `df7842b3`.

- **a) Skift.** `src/ki_prompt.py` 277 bygger formen i reglene med
  `SKIFT.format(minst="", skift="‹siste_måned_skift›", ganger=GANGER)`, altså alltid
  «ganger». Linje 295 sier i tillegg «Er tallet 1, skriver du «1 gang»», men formen
  modellen skal gjengi ordrett, viser «ganger». `setning_om_skift` i
  `src/ki_formene.py` 127–136 gir «1 gang» (linje 135), og regel 5 (`_stemmer`, samme
  fil) sammenligner setningen med den, så «1 ganger» stoppes. **Stemmer.**
- **b) Antallet mot vanlig.** `REGLER_DAGEN` i `src/ki_dagen.py` 99 viser formen
  «Det var flere enn vanlig: snittet de siste 20 børsdagene er ‹skilte_seg_ut_vanlig›.»
  i hver prompt. Reglene er faste, og bare `{bransjeformen}` byttes ut (`reglene`,
  143–146). Feltet er borte når færre enn 10 av de 20 børsdagene før har vurderinger fra
  kvelden (`MINST_VANLIG` i `src/dagsgrunnlag.py`, og `kveldsradene` i
  `src/vurderingsdata.py`), så en ny installasjon mangler det de første ukene. Regel 1 i
  `kontroller_dagen` stopper setningen når feltet mangler. **Stemmer.**
- **c) Bransjen mest opp.** Formene «I snitt steg ‹bransje_mest_opp› mest …» og
  «I snitt falt ‹bransje_mest_ned› mest …» står fast i `REGLER_DAGEN` 101, også når
  feltene mangler. **Stemmer for koden.**
- **Ikke slått opp:** tallene fra KI-loggene (201 tekster uten skift 1 i hovedbasen, 3
  dagstekster med `bransje_mest_opp`, og rådets 13 021 aksjegrunnlag og 10 485
  dagsgrunnlag). Basen og kopiene skulle ikke røres. De står her som rådets og gruppens.

Appen gir alt tre setninger ferdig under opplysningene, bare når de finnes:
ordlyden om hovedindeksen (`ORDLYDEN`, `src/ki_prompt.py`), setningen om de siste 20
børsdagene (`SETNINGEN_20`) og navnene om dagen (`SETNINGEN_NAVN`, `src/ki_dagen.py`).
Storyen gjør det samme for resten av setningene med tall.

## Del A: ferdige setninger under opplysningene

### Teksten om én aksje, promptversjon 8

- `lag_prompt` legger to linjer til etter setningen om de siste 20, bare når setningen
  finnes:
  - «Setningen om de siste 5 børsdagene: ‹setning_om_samme_vei›»
  - «Setningen om den siste måneden: ‹setning_om_skift›», med «minst» og «1 gang» fra
    `ki_formene.py`.
- Reglene viser ikke lenger formene med ‹ › for de to. Linja «Til slutt …» sier at
  teksten for mønstrene bare bruker de tre setningene under opplysningene, ordrett, når
  de står der. Linjene om «minst» og «1 gang» går ut, fordi appen skriver dem.
- Linja i forbudene om tall som er 0 går ut av samme grunn. Linja om tallene sier at de
  eneste tallene er de i setningene. `_INNLEDNING` sier ikke lenger «setter inn tallene».
- Opplysningene modellen får, er de samme.

### Teksten om dagen, promptversjon dag-4

- `ki_dagen.py` får fire funksjoner som gir setningen eller `None` når feltet mangler:
  `setning_om_uka`, `setning_om_vanlig`, `setning_om_mest_opp` og
  `setning_om_mest_ned`. Ordlyden er den samme som i dag-3 og i `tekst_om_dagen` i
  `ki_eksempel.py`, som bruker de nye funksjonene, så formene står på ett sted.
- `lag_dagsprompt` legger dem under opplysningene i rekkefølgen reglene gir dem, med
  navnene der de står i dag:
  - «Setningen om hovedindeksen de siste fem børsdagene: …»
  - «Setningen om antallet mot vanlig: …»
  - «Formen for navnene denne dagen er «…»» (uendret)
  - «Setningen om bransjen som steg mest: …»
  - «Setningen om bransjen som falt mest: …»
- `REGLER_DAGEN` viser ikke formene for de fire feltene. Hvert punkt i lista sier at
  teksten bruker setningen under opplysningene, ordrett og som én setning, når den står
  der. Formen med antallet i én bransje (`BRANSJEFORMEN`) og formene for hovedindeksen,
  «bedre enn indeksen» og de som skilte seg ut står som i dag. De er utenfor
  oppdraget.

### Kontrollen blir ikke løsere

`ki_kontroll.py`, `ki_formene.py` (`_stemmer`) og `kontroller_dagen` endres ikke.
«1 ganger» stoppes av regel 5, og en setning om antallet mot vanlig uten feltet stoppes
av regel 1, som i dag. Testene i del C viser begge.

### Versjonene, eksemplene, demoen og avtrykkene

- `PROMPTVERSJON = "8"` og `DAGSPROMPTVERSJON = "dag-4"`, fordi ose.db har tekster
  med 7 og dag-3. Versjonsteksten øverst i hver fil får et avsnitt om endringen.
- **Avtrykkene:** `AVTRYKK["8"]` i `tests/test_ki_modell.py` og `AVTRYKK["dag-4"]` i
  `tests/test_ki_dagen.py`. De gamle står.
- **Eksemplene:** `ki_eksempel.py` skriver de samme setningene som før. For dagen tar
  den dem fra de nye funksjonene. `EksempelModell` virker med begge versjonene.
- **Demoen:** tekstene i `src/demo_ki_tekster.json` og `src/demo_ki_dagen.json` er laget
  med versjon 7 og dag-3, og de står. Ingen modell kjøres i natt, og demoen skal se ut som
  før. Testene som leser demoradene, sammenligner med avtrykket for 7 og dag-3, ikke med
  avtrykket for prompten nå. Kontrollen er den samme, så tekstene består fortsatt.
  `les_radene(prompt=…)` og `les_dagsraden(prompt=…)` endres ikke. `bygg_dagsvisning`
  godtar dag-4 som dag-3, fordi `for_promptversjon` bare skiller ut dag-1.

## Del B: reserveteksten

### Begrunnelse

Gruppen mener at reserveteksten er riktigere og lettere å kontrollere enn ingen tekst.
Den bygger på de samme tallene og kan testes uten modell.

### Hva som skjer

1. Hentingen (`lag_ki_tekster` i `src/ki_tekst.py`) skriver KI-raden som i dag. Står
   raden med `besto = 0` og en tekst, altså når kontrollen stoppet teksten og modellen
   ikke feilet, lager hentingen reserveteksten med det samme:
   - for én aksje `tekst_om_aksjen(grunnlag, ordlyd_om_hovedindeksen(grunnlag))`
   - for dagen `tekst_om_dagen(grunnlag)`

   Begge er fra `ki_eksempel.py`.
2. Reserveteksten kjøres gjennom den samme kontrollen: `kontroller` for én aksje og
   `kontroller_dagen` for dagen. Resultatet lagres i alle tilfeller, med `besto` og
   grunnen.
3. Siden viser reserveteksten bare når den besto, og når de samme vilkårene som for en
   KI-tekst holder: grunnlaget stemmer med vurderingen eller med dagen, og vakta (NFR-06)
   stopper den ikke. Ellers vises «stoppet av kontrollen» som i dag (`UTEN_KONTROLLEN`).
4. Modellen feilet, eller den ble ikke kalt: da lages ingen reservetekst, som i dag.

Webserveren lager aldri reserveteksten (AD-10). Den leser bare raden, og importerer
verken `ki_eksempel`, `ki_prompt` eller `ki_dagen`
(`test_webserveren_importerer_ingen_modell`).

### Lagringen: migrasjon 0018

KI-loggen har én rad per emne, og den kan verken endres eller slettes (0005, AD-7).
Reserveteksten får derfor sin egen tabell, `reservetekst`, i
`src/migrasjoner/0018_reservetekst.sql`:

- **Kolonnene:** `nr`, `slag` (`aksje` eller `dag`), `dato`, `symbol` (bare for
  `aksje`), `tekst`, `besto`, `grunn` og `promptversjon` (formene den er skrevet i,
  `8` eller `dag-4`).
- **CHECK-ene:** som i 0005 for slag og symbol, og `besto = 1` uten grunn eller
  `besto = 0` med grunn.
- **Én rad per emne:** den unike indeksen og en trigger med `RAISE(IGNORE)`, som i
  0005.
- **Triggerne:** en trigger avviser raden uten en rad i `ki_logg` for samme emne med
  `besto = 0` og en tekst. To triggere avviser UPDATE og DELETE (AD-7).

Porten `KILogg` (`src/kilogg.py`) får typen `Reservetekst` og to metoder:
`skriv_reserve` og `les_reserve`. `MinneKILogg` og `SqliteKILogg` gjør det samme, med
de samme testene. `skriv_reserve` godtar bare inneværende børsdag, som `skriv`.

### Slik viser KI-loggen at reserveteksten ble brukt

- **Basen:** den stoppede KI-teksten står i `ki_logg` med grunnen, som i dag. Ved siden
  av står en rad i `reservetekst` med samme emne, teksten, `besto` og grunnen.
  `les_reserve(emne)` gir den. Har emnet en rad der med `besto = 1`, var det
  reserveteksten siden viste.
- **Utskriften fra hentingen:** linja om KI-teksten sier hvor mange av de stoppede
  som fikk en reservetekst som besto, for eksempel «… 2 ble stoppet av kontrollen (2
  fikk reservetekst) …». For dagen står «ble stoppet av kontrollen, og reserveteksten
  besto». Feilet reserveteksten i kontrollen, sier linja det.

### Merket

Mønsteret fra demoen (story 8.35) er:
- `kilogg.SKREVET_FOR_HAAND`
- `KIVisning.for_haand` og `Dagsvisning.for_haand`
- `MERKE_FOR_HAAND` i `ki_visning.py`
- den globale `merke_for_haand` i `app.py`
- en egen gren i malen, uten «Laget av KI» og uten linja «Modell:»

Reserveteksten bruker det samme mønsteret:
- **`ki_visning.py`:** `MERKE_RESERVE = "Teksten er laget av appen etter faste regler,
  fordi KI-teksten for denne dagen ikke besto kontrollen."`, og feltet `reserve: bool`
  i begge visningene.
- **`app.py`:** den globale `merke_reserve`.
- **Malene:** i `aksje.html` og `index.html` står merket i en egen
  `<p class="merke-ki reserve">` rett under teksten. Det står aldri «Laget av KI» og
  aldri «Modell:» ved en reservetekst.

### KI av og demoen

- **«Vis KI-tekst Av»:** malene viser hele KI-delen bare med KI på (`ki_vises`), så
  reserveteksten skjules med resten.
- **Demoen:** demobasen får radene fra json-filene og aldri en reservetekst
  (`skriv_radene` i `demo_ki.py`). Tabellen er tom, og demoen ser ut som før.

## Akseptkriteriene

- **AK1 Skift.** Med `siste_måned_skift` 1 har prompten «Setningen om den siste måneden:
  Den siste måneden skiftet retningen 1 gang.», med «minst» når grunnlaget har merket.
  Ingen prompt viser «‹siste_måned_skift›» eller en form med «ganger» for 1.
- **AK2 Felt som mangler.** For skift, de siste 5, antallet mot vanlig, hovedindeksen
  siste uke og bransjen mest opp og ned står setningen i prompten bare når feltet finnes,
  ferdig og med tallet. Uten feltet står verken setningen eller en form for den.
- **AK3 Kontrollen.** Kontrollen er uendret. «1 ganger» og et snitt som ikke står i
  grunnlaget, stoppes fortsatt.
- **AK4 Reserveteksten lages av hentingen.** Når kontrollen stopper KI-teksten for en
  aksje eller for dagen, lagrer hentingen reserveteksten med resultatet av den samme
  kontrollen. Den stoppede teksten står i `ki_logg` med grunnen.
- **AK5 Siden.** Når reserveteksten besto, viser siden den i stedet for «stoppet av
  kontrollen», med merket rett under og uten «Laget av KI» og «Modell:». Besto den
  ikke, eller finnes den ikke, vises «stoppet av kontrollen» som i dag.
- **AK6 KI av.** Med «Vis KI-tekst Av» vises verken KI-teksten eller reserveteksten.
- **AK7 Demoen.** Demoen ser ut som før, og demotekstene fra versjon 7 og dag-3 står.
- **AK8 Lagringen.** 0018 lager tabellen. En rad uten en stoppet KI-rad for samme emne
  avvises, og en rad kan verken endres eller slettes.

## Testene (først, på main skal de feile)

1. **For hver form en test som feiler på main** (`tests/test_ferdige_setninger_4_4.py`):
   - skift 1 gir «1 gang» ferdig i prompten. På main viser prompten formen med
     «‹siste_måned_skift› ganger».
   - uten `siste_måned_skift` og uten `siste_5_samme_vei` står ingen form for dem. Med
     feltene står setningen ferdig.
   - for dagen, uten `skilte_seg_ut_vanlig`, `hovedindeksen_uka`, `bransje_mest_opp` og
     `bransje_mest_ned`, står ingen form for dem. Med feltene står setningen ferdig.
2. **Egenskapstesten.** Den lager 2 000 aksjegrunnlag og 2 000 dagsgrunnlag fra en
   `random.Random` med fast frø, uten nye avhengigheter. Grunnlagene har felt som
   mangler, skift 0, 1 og flere, med og uten «minst», og med og uten merket og ordlyden.
   For hvert grunnlag:
   - en tekst laget av setningene i prompten består kontrollen: formene for sjekkene og
     retningen etter grunnlaget, og hver ferdig linje under opplysningene ordrett
   - reserveteksten (`tekst_om_aksjen` med ordlyden og `tekst_om_dagen`) består
     kontrollen
   - «1 gang» byttet til «1 ganger» stoppes
   - en setning om antallet mot vanlig lagt til uten feltet stoppes
3. **Siden** (`tests/test_reservetekst_4_4.py`), med en falsk modell som skriver en tekst
   kontrollen stopper, med `lag_ki_tekster` mot en testbase:
   - aksjesiden og «Børsdagen kort fortalt» viser reserveteksten, ikke «stoppet av
     kontrollen». På main feiler testen.
   - merket står rett under reserveteksten, og «Laget av KI» og «Modell:» står ikke der
   - med KI av står verken teksten eller merket
   - en reservetekst som ikke besto, gir «stoppet av kontrollen»
   - modellen feilet: ingen reservetekst
4. **Lagringen:** 0018 og porten. Raden avvises uten en stoppet KI-rad, og UPDATE og
   DELETE avvises. Testene kjøres for både `MinneKILogg` og `SqliteKILogg`.

Ingen nettkall og ingen modell i testene (AD-8). Testbasene er midlertidige (regel 22).

## Dokumentene

- **`docs/hjelp.md`:** spørsmålet om «Det står at KI-teksten lages …» og svaret om
  kontrollen sier at siden viser en tekst appen har laget etter faste regler, merket.
- **`prd-endringslogg.md`:** en datert linje under «Endringer etter 12.11» om
  reserveteksten (FR-603, FR-607) og promptversjon 8 og dag-4.
- **`epics.md` og `sprint-status.yaml`:** Story 4.4 under Epic 4, og Epic 4 tilbake til
  in-progress.
- **README:** endres ikke. Storyen står der når den er flettet og gruppen ber om det.

## Valg som ble tatt i økta (nattillegget)

1. Reserveteksten lagres i en egen tabell, fordi `ki_logg` ikke kan endres (AD-7). Det
   er den første nye migrasjonen siden 0017. Hovedmappa henter den inn en annen dag
   (regel 26).
2. Reserveteksten lagres også når den ikke besto, med grunnen, så KI-loggen viser
   forsøket.
3. Demotekstene står med versjon 7 og dag-3, og testene binder dem til de avtrykkene.
4. Merket har samme ordlyd for én aksje og for dagen, som eksempelet i beskjeden.

## Det som ble gjort

Commitene på grenen, i rekkefølge:
- `011d8217`: testene først, `tests/test_ferdige_setninger_4_4.py` og
  `tests/test_reservetekst_4_4.py`. Alle 32 feilet på `df7842b3`, unntatt de to i
  `TestKontrollenErIkkeLoesere`, som skal bestå også der (AK3).
- `ca34b8dd`: del A, promptversjon 8 og dag-4. Avtrykkene for 8 og dag-4 dekker også
  de nye linjene og funksjonene som lager setningene, i testene og i `demo_ki.py`.
- `54cddacb`: del B, med 0018, porten, adapterne, hentingen, visningen, malene og
  stilen.
- `b4a6a301`: hjelpen, endringsloggen, `epics.md` og sprintstatusen.
- `976ac8ec`, `aeb2a480` og `37125acd`: rettingene etter gjennomgangen, og avtrykkene
  bak bildene regnet ut på nytt, uten nye bilder.

To valg kom til under byggingen:
- Utskriften sier for eksempel «(2 fikk en reservetekst som besto)» (BL1 under), ikke
  «(2 fikk reservetekst)», som spec-en foreslo.
- `demo.gammel_demobase` er ikke endret (ECH3 under).

Testene som er kjørt lokalt, med én pytest om gangen:
- filene nærmest endringen, 1 584 tester
- filene med versjonsnummeret, dokumenttestene, README-testene og `test_ruff.py`,
  789 tester, med én retting etterpå
- `tests/test_notatkortet_8_37b.py`, 114 tester
- `tests/test_docker.py`, 155 tester

Alle besto. Hele pakken ble stoppet ved 15 %, fordi den gikk for sakte og testet koden
fra før rettingene. CI kjører hele pakken.

## Gjennomgangen 18.12

Én agent på Opus tok de fire rollene etter hverandre, bare med lesing, på `b4a6a301`:
blind leser (BL), grensetilfeller (ECH), testhull (TH) og akseptkriteriene (AKF). Den
fant 14 funn: 2 høye og 12 lave, talt fra tabellen. AKF fant ingen egne funn. Den sa
at AK1–AK8 er oppfylt, med forbeholdene i ECH1, ECH3, TH3, TH4 og TH7.

Gruppen var ikke til stede. Funnene er avgjort i økta etter nattillegget. TH1 og TH2
er høye, men de var tester som feilet, ikke funn som følger av et svar (regel 25).
Begge er rettet. PR-en står åpen til gruppen har lest dem.

| Id | Grad | Funnet | Utfall |
|---|---|---|---|
| BL1 | lav | utskriften sa «0 fikk reservetekst» når ingen reservetekst besto | rettet: `_om_reservene` i `src/ki_tekst.py` gir bare delene som ikke er 0, med test |
| BL2 | lav | `MinneKILogg` reiste `UgyldigKIRad`, `SqliteKILogg` `sqlite3.IntegrityError` | rettet: SQLite-adapteren reiser `UgyldigKIRad`, og testen krever den for begge |
| BL3 | lav | greina for reserveteksten på aksjesiden har ikke setningen om regelforklaringen | står: spec-en sier merket alene. Ført som videre arbeid, så gruppen kan avgjøre |
| BL4 | lav | konstanten `DEMOAVTRYKK` sto midt mellom importene | rettet |
| ECH1 | lav | en reservetekst som ikke ble lagret i samme kjøring, lages aldri senere | står: siden sier da «stoppet av kontrollen», som før. Ført som videre arbeid |
| ECH2 | lav | `_skriv_reserve` svelget `AssertionError` fra nettsperren | rettet |
| ECH3 | lav | en demobase fra før 0018 viste ingen KI-del, og siden ba ikke om ny base | ingen endring: slått opp 19.12, en slik base gir alt 503 med kommandoen på begge sidene. Rettingen ga 404 på aksjesiden, mot VG3, og er tatt ut i `b4841a96`. En test i `test_notater.py` låser svaret |
| TH1 | høy | versjon 17 sto fast i testene | rettet: 18, med en Rettet-linje ved hver, og `test_eksdato_2_14.py` tar bort 0018 i basen på 15 |
| TH2 | høy | porttesten godtok bare `skriv`, `les` og `les_alle` | rettet: også `skriv_reserve` og `les_reserve`, fortsatt uten slett og endre |
| TH3 | lav | en reservetekst som ikke besto, var ikke testet gjennom hentingen | rettet: `test_reserve_som_ikke_besto_lagres_med_grunnen` |
| TH4 | lav | dagen med en reservetekst som ikke besto, vakta og grunnlaget som ikke stemmer, var ikke testet | rettet: tre tilfeller for dagen, `STEMMER_IKKE` for aksjen, og tilstanden i vakttesten |
| TH5 | lav | NFR-04 og første henting var ikke testet for reserveteksten | NFR-04 rettet med `test_en_feil_i_reserveteksten_stopper_ikke_hentingen`. Første henting står som videre arbeid |
| TH6 | lav | dagen ved «modellen feilet», `tekst IS NOT NULL` og den unike indeksen for dagen var ikke testet | rettet |
| TH7 | lav | ingen test fra hentingen til siden, og ingen for en tom `reservetekst` i demoen | demoen rettet med `test_demobasen_har_ingen_reservetekst`. Hele veien står som videre arbeid, fordi hver del er testet for seg |

Talt: 9 rettet, 2 delvis rettet (TH5, TH7), 1 uten endring (ECH3) og 2 som står (BL3, ECH1).

CI på PR #252 fant 20 tester i filer som ikke var kjørt lokalt: de låste ordlyden i versjon 7 og dag-3, avtrykket av `ki_prompt.py` og `ki_dagen.py`, kallet til `bygg_dagsvisning`, antallet storyer i `docs/skjermene.md`, og 503 for en gammel demobase (ECH3 over). Rettet i `a2e650ef`, `b4841a96`, `44db6eaa` og `5eaa5925`.

## Funn fra gruppens prøve 19.12

Gruppens svar 19.12 kl. 16:45 og 16:50 (2) i `docs/ai-prompts/2026-12-19.md`. Gruppen
prøvde grenen med en kopi av basen og modellen lokalt. Aksjetekstene besto alle med
versjon 8, og reserveteksten for dagen ble vist med merket. Dagteksten med dag-4 ble
stoppet: modellen kopierte merkelappene («Setningen om hovedindeksen de siste fem
børsdagene:» og de andre) inn i teksten, og skrev om antallet mot vanlig uten feltet.

**Funnet, slått opp:** `REGLER_DAGEN` i `src/ki_dagen.py` nevnte alle fire merkelappene
(linje 105, 108 og 110 på `2a0b957a`), og `reglene()` byttet bare ut formen for én
bransje. Aksjeprompten gjorde det samme: `regler()` i `src/ki_prompt.py` var fast og
nevnte alle fem merkelappene. Det bryter AK2: prompten skal ikke vise en form for et
felt som mangler.

**Rettingen:**

- Dagen: `reglene(grunnlag)` tar ut linjene med en merkelapp eller et felt for en setning
  som ikke står under opplysningene, også navnene og `skilte_seg_ut_andre`. Linja om
  bransjene med «mest» er delt i to, så hver kan tas ut alene. Formen for navnene med ‹ ›
  er tatt ut av reglene, fordi den viste `‹skilte_seg_ut_andre›` også uten feltet.
  Setningen står ferdig under opplysningene, som før.
- Aksjen: `regler(grunnlag)` nevner bare merkelappene for grensene, ordlyden og mønstrene
  som står under opplysningene, og beskriver bare mønstrene som finnes. Uten ordlyd sier
  reglene «Teksten skal ikke si noe om hovedindeksen.». `REGLER` er reglene med alle
  setningene.
- Begge: når minst én merkelapp står, sier reglene «Under opplysningene står hver ferdig
  setning etter en merkelapp som slutter med kolon. Ta bare med setningen etter kolon,
  aldri merkelappen.»
- Kontrollen er ikke løsere. Begge kontrollene stoppet alt en tekst med en merkelapp.
  `kontroller_dagen` gir nå en egen grunn, «merkelappen «…» står i teksten», og tar
  merkelappen ut før resten leses. Kontrollen for aksjene (`ki_kontroll.py`,
  `ki_formene.py`) er uendret.
- Versjonene er fortsatt 8 og dag-4: main og kveldsjobben har 7 og dag-3
  (`git grep` på `origin/main`), så ingen tekst i ose.db kan ha de nye. Avtrykkene for
  prompten, filene og bildene er regnet ut på nytt. Bildene er ikke tatt på nytt, fordi
  demoen viser tekstene som er laget med versjon 7 og dag-3.

**Testene**, først i `16201049`: 28 nye i `tests/test_ferdige_setninger_4_4.py`. 23
feilet før rettingen. De fem som besto, sier at kontrollen for aksjene alt stopper en
merkelapp. Grunnlagene lages i testen, med egenskapstester for 2 000 grunnlag hver, og
ingen base. Testene som kjente igjen dagsprompten på starten av `REGLER_DAGEN`, og de
som låste ordlyden, er rettet med en Rettet-linje.

Ført 19.12 kl. 18:33 (`date`). Gruppen tar en ny prøve etterpå.

## Funn fra gruppens prøve 20.12 (prøve 2)

Gruppens svar 20.12 kl. 18:55, med tillegget d), og svaret kl. 19:06, i
`docs/ai-prompts/2026-12-20.md`. Prøve 2: aksjetekstene besto alle med versjon 8.
Dagteksten med dag-4 ble stoppet, fordi modellen kopierte de tre merkelappene
«Setningen om …:» foran de ferdige setningene, tross kolonregelen. Resten av teksten
var riktig, og reserveteksten ble vist.

**Rettingen:**

- a) De ferdige setningene står ikke lenger etter en merkelapp under opplysningene. De
  står i lista over formene i `REGLER_DAGEN`, på plassen sin i rekkefølgen, som
  `  - «…»` uten ‹ ›. Reglene sier at setningene uten ‹ › skrives ordrett og som én
  setning, uten anførselstegnene. Ingen «Setningen om» og ingen kolonregel står i
  prompten. Mangler et felt, står verken setningen eller forklaringen av feltet, som
  før. Formen for navnene står fortsatt under opplysningene (`SETNINGEN_NAVN`), med
  regelen «Om navnene …» i reglene. Den var ikke med i a).
- b) Tas ikke med (gruppens svar kl. 19:06, valg 4). `ki_logg` krever `grunn` NULL
  når teksten besto (CHECK i `0005` og `KIRad`), og har ingen kolonne for en merknad.
- c) `DAGSPROMPTVERSJON` er dag-5, så loggen skiller prøve 2 fra prøve 3. Avtrykket står
  i `AVTRYKK` i `tests/test_ki_dagen.py`. Demoens dagtekst står med dag-3 og lages
  ikke på nytt.
- d) Vinduet bak «?» ved «Børsdagen kort fortalt» og «Signalet forklart» har i den ekte
  versjonen et eget avsnitt, `RESERVE_I_HJELPEN`: «Står det under teksten at den er
  laget av appen, ble KI-teksten stoppet av kontrollen, og appen skrev den etter faste
  regler.» Det står utenfor grensen på ordene i hjelpetekstene, som setningen om
  demoen, og ikke i demoen, som aldri har en reservetekst. `docs/hjelp.md` sier det
  samme.
- Kontrollen er uendret: `kontroller_dagen` har samme avtrykk, og den stopper de samme
  merkelappene (`MERKELAPPENE` i `src/ki_dagen.py`).
- Avtrykkene for `ki_dagen.py`, `REGLER_DAGEN` og bildene er regnet ut på nytt. Bildene
  er ikke tatt på nytt.

**Testene**, først: `tests/test_ferdige_setninger_4_4.py` leser setningene i reglene, og
`TestHjelpen` i `tests/test_reservetekst_4_4.py` er ny. 9 feilet før koden. Testene som
låste merkelappene i reglene (`test_mest_av_bransjene.py`,
`test_rikere_ki_tekster.py`, `test_rikere_ki_tekster_tillegg.py`), grensen på ordene i
vinduet i den ekte versjonen (`test_demoen_med_18_8_35.py`) og avsnittene i
hjelpevinduene (`test_hjelpetekster.py`), er rettet med en Rettet-linje.

**Steg 1: å lage KI-tekstene for én dato på nytt.** Det går ikke med koden som den er,
heller ikke på en kopi. `lag_ki_tekster` hopper over et emne som har en rad i `ki_logg`,
og triggerne i `0005` stopper UPDATE og DELETE. `reservetekst` (`0018`) har én rad per
emne og ignorerer en ny. Tekstene skrives bare for børsdagen klokka sier, og
`fetch_prices.py` har ikke noe valg for bare KI eller for en dato. Det som går, er en
kopi av basen tatt før KI-steget samme børsdag, i en egen mappe, og hentingen kjørt der
før midnatt uten kall. Det er ikke prøvd. Det som mangler, er en kommando som leser en
kopi med `mode=ro`, lager grunnlaget og prompten for en valgt dato, spør modellen,
kjører kontrollen og skriver ut svaret uten å lagre. Den bygges ikke uten at gruppen
sier fra (regel 9).

Ført 20.12 kl. 20:42 (`date`). Prøve 3 kjøres før kl. 22:15.

## Gjennomgangen 20.12

Én agent på Opus tok de fire rollene, bare med lesing, på `dc0a1c28..29c6684b`: blind
leser (BL), grensetilfeller (ECH), testhull (TH) og akseptkriteriene (AKF). Den fant 9
funn, alle lave, og sa at a), c) og d) er oppfylt og at kontrollen er uendret. AKF fant
ingen egne funn. Ingen funn er middels eller over, så regel 25 holder ingen åpen. Bare
BL1 er rettet, fordi det er dokumentasjon. De andre står til etter prøve 3, så koden og
avtrykkene ikke endres mens gruppen prøver grenen.

| Id | Grad | Funnet | Utfall |
|---|---|---|---|
| BL1 | lav | den nye setningen i `docs/hjelp.md` sto foran «Ellers sier linja hvorfor», så «Ellers» viste til hjelpen | rettet: setningen står etter «Dagen er uten KI-tekst.» |
| BL2 | lav | to nye kommentarer i `src/ki_dagen.py` har æ, ø og å, der fila ellers skriver uten | står til etter prøve 3, fordi avtrykket av fila endres |
| BL3 | lav | testen for dagen uten noen merkelapp har navn fra dag-4 og er alltid sann | står til etter prøve 3 |
| ECH1 | lav | formen for navnene står fortsatt under opplysningene, etter en innledning | står: holdt utenfor a). Følges i prøve 3, og kontrollen stopper innledningen |
| ECH2 | lav | `reglene()` filtrerer etter at setningene er satt inn, så et bransjenavn med en feltstreng ville ødelagt prompten | står: bransjenavnene er bokstaver (`_F_MEST`). Om de kan ha « », er ikke slått opp |
| TH1 | lav | egenskapstesten sjekker ikke at ingen `{…}` eller tom linje står igjen i reglene | står til etter prøve 3 |
| TH2 | lav | ingen test sier rett ut at setningen om reserveteksten mangler i demoen | står til etter prøve 3 |
| TH3 | lav | ingen test binder sitatet i `docs/hjelp.md` til `RESERVE_I_HJELPEN` | står til etter prøve 3 |
| TH4 | lav | `"ordrett" in reglene` var sann også på dag-4, fordi ordet står i regelen om navnene | står til etter prøve 3 |

Talt: 1 rettet og 8 som står, alle lave.

## Funn fra gruppens prøve 20.12 (prøve 3)

Gruppens svar 20.12 kl. 21:00 i `docs/ai-prompts/2026-12-20.md`. Prøve 3 på `29c6684b`,
med dag-5 og Ollama 0.40.22, besto: aksjetekstene 18 av 18 med versjon 8, og dagteksten
1 av 1 med dag-5, uten merkelapp. Hjelpen viser setningen om reserveteksten i begge
vinduene.

Nytt lavt UX-funn, ført i issues.md: dagteksten fra modellen vises som én tekst, ikke
delt i «Børsen», «Skilte seg ut» og «Bransjene». Kontrollen godtok teksten. Gruppen tror
grunnen er at modellen skrev «0 negativ», der regelen bare sier retninger med minst én
aksje, eller bransjene med stor forbokstav. Grunnen er ikke slått opp i koden.
