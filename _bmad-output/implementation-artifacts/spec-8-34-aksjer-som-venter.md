---
title: 'Story 8.34: en aksje som venter på henting, får en aksjeside, og tallene teller bare det som er målt'
type: 'feature'
created: '2026-12-06'
status: 'done'
route: 'dispatch'
baseline_commit: 'fc11d6fa'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-33-angre-ved-hver-som-fjernes.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-28-tatt-inn-uten-kurser.md'
  - '{project-root}/docs/ai-prompts/2026-12-06.md'
---

Skrevet 06.12 kl. 22:18 (`date`) etter tre bestillinger fra gruppen, som bygges
i én story med én spesifikasjon, én gjennomgang og én fletting (gruppens svar
05.12 kl. 15:10):

- **Aksjesiden for en aksje som venter:** gruppens funn 05.12 kl. 13:56 og svar
  kl. 14:16, som rådet anbefalte.
- **Overskriften på oversikten:** gruppens funn 05.12 kl. 15:03 og svar kl.
  15:10, som rådet anbefalte. *Lagt til 2026-12-06 kl. 23:04:* gruppens svar
  06.12 kl. 22:52, som rådet anbefalte, endrer denne delen: overskriften
  teller aksjene som ble målt, som hovedindeksen, og en egen linje sier
  hvorfor tallene er ulike. Det erstatter linja «… · 18 aksjer · 6 venter på
  henting». Svaret står ordrett i bestillingen til bygget og føres i dagsfila
  av økta som bestilte det.
- **Tallet «appen følger N av 18»:** funnet 06.12 kl. 13:35 (instruksjonen kl.
  13:37 i `docs/ai-prompts/2026-12-06.md`, steg 2 i Utført-linja) og gruppens
  svar 06.12 kl. 18:00, som rådet anbefalte.

Spesifikasjonen er første commit på grenen `story-8-34-aksjer-som-venter`, som
står på `fc11d6fa`. Storyen kommer etter 8.33 (flettet) og bygges i en egen
worktree.

## Storyen

Som **bruker som har trykket «Følg» på en aksje** vil jeg kunne åpne siden for
aksjen mens den venter på hentingen, og se tall øverst som bare teller aksjene
som faktisk ble målt, så jeg ikke møter «Not Found» eller tall som spriker.

## Det som er slått opp

Slått opp 06.12 på `fc11d6fa`, før noe ble skrevet (regel 3).

1. **Ruten `/aksje/<symbol>`** (`aksjedetalj` i `src/app.py`) slår symbolet opp
   i tabellen `aksje` med `oversiktsleser.post()`, og gir 404 når det ikke står
   der. En aksje som venter etter «Følg», står bare i `oenske`, ikke i `aksje`,
   så siden svarer 404.
2. **Siden for en aksje i lista uten kurser finnes** (gruppens svar 23.10 kl.
   09:24, og story 9.28): `src/templates/aksje_uten_kurser.html` viser
   tickeren og bransjen som merker, navnet som overskrift, børsen, én setning
   om hvorfor siden ikke har kursgraf og sjekker, og investorboblen. Er aksjen
   bare tatt inn, står «… er tatt inn i lista, men kursene er ikke hentet ennå.
   De kommer ved hentingen …».
3. **Radene for aksjene som venter,** lages i `rader_som_venter()` i
   `src/markedsoversikt.py`, med `venter=True` og kommentaren «har ingen
   aksjeside ennå, så navnet er ikke en lenke». Makroen `tabellrad` i
   `src/templates/index.html` skriver navnet uten lenke når `rad.venter`.
   Makroen brukes av oversikten, oversikten med «Min liste» (`/?vis=min`) og
   Min liste (`/min-liste`).
4. **«Dine egne aksjer»** (`src/templates/_egne.html`, tabellen på oversikten)
   skriver navnet uten lenke for alle radene, ikke bare den som venter.
5. **Kortene per bransje i Min liste** («Følg flere aksjer») lages av
   `egne.grupper`, som bare har aksjene i lista. En aksje som venter, står ikke
   der.
6. **«Følg en aksje»** (`src/templates/folg.html`) lister bare aksjene som kan
   følges; `folg_side()` tar bort dem som er i lista eller venter. Navnet på
   en aksje som venter, står der bare i setningen «Appen følger alt …, eller
   den venter på hentingen.», uten lenke.
7. **Notatpanelet** (`_notatpanel.html`) har et valg blant aksjene i lista med
   kurser, og ellers aksjen siden viser. En aksje som venter, står ikke i
   valget. På siden for en aksje uten kurser sier panelet «… har ingen kurser
   ennå, så et notat kan ikke skrives for den før kursene er hentet.»
8. **Børsometeret, de ferdige listene og meldingen øverst** («N endringer i
   lista tas i bruk …») nevner ingen aksje som venter, med navn.
9. **Tiden for hentingen** kommer fra `_oensket_hentes()` i `src/app.py`:
   `oensket_hentes_tekst(naa())`, som «i kveld etter kl. 22», og i demoen fast
   «i kveld etter kl. 22». Statusen i «Dine egne aksjer» er «Venter på henting
   …», og «Følg en aksje» sier «Aksjen hentes ved neste henting, tidligst …».
   Demoen har boksen «Demoen henter ingenting, så et valg står som «Venter på
   henting». I den ekte versjonen hentes aksjen ved neste henting etter kl.
   22.»
10. **Overskriften på oversikten** bruker `antall_aksjer`, som
    `markedsoversikt()` i `src/app.py` regner som radene med kurser pluss
    `alle_uten_data`. `alle_uten_data` er aksjene i lista uten kurser
    (`rader_uten_data(poster)`) og aksjene som venter (ikke med «Velg dag»).
    Det samme tallet står seks steder i `index.html`: overskriften («N av M
    aksjer skilte seg ut …»), linja under («Oslo Børs · dato · M aksjer»),
    «Aksjene M» over tabellen, «Alle M» i valget over tabellen (to steder,
    oversikten og Min liste), overskriften i Min liste med «Alle», og
    setningen «N av M aksjer ble vurdert.».
11. **Aksjer i lista uten kurser telles i M** etter beslutningen 14.10 (story
    8.0d, PR 2b) og 8.2a (U23): M er alle aksjene i lista, og hver har en rad.
    At også de som venter, telles, kom med 8.26 (tillegg 3, gjennomgangen
    ECH3), og `tests/test_vis_meg_rundt_8_26.py` låser det.
12. **«Appen følger N av 18»** står to steder, begge i `_egne.html`: linje 12
    («N egne · appen følger N av 18») og linje 139 («Appen følger N av 18, M
    plasser ledige.» eller «…, som er taket.»). Begge viser `egne.antall` fra
    `_egne_regnet()`: aksjene i lista, pluss ønskene om å følge, minus ønskene
    om å fjerne. Det er altså lista etter neste henting, ikke lista nå.
    Streken med én rute per plass bruker samme tall, og steg 3 sier «Start med
    dagens N» med samme tall.
13. **Demoen har ingen ønsker som venter** (`src/demo.py` skriver ikke i
    `oenske`) og ingen egne aksjer, så «Dine egne aksjer» har ingen rader i
    bildene i `docs/appen/`.
14. **Neste ledige nummer i Epic 8** er 8.34: 8.33 er det høyeste i `epics.md`
    og sprintstatusen.

## Det som gjøres

### A. Aksjesiden for en aksje som venter

- **Ruten:** står symbolet ikke i `aksje`, men i et ønske om å følge som
  venter, svarer `/aksje/<symbol>` 200 med malen `aksje_uten_kurser.html`:
  tickeren og bransjen som merker, navnet som overskrift, børsen, og setningen
  «**Venter på henting:** <navn> er ikke hentet ennå. Kursene kommer ved neste
  henting, tidligst <tiden>. Siden har derfor ingen kursgraf og ingen sjekker
  for <navn>.» Bransjen er den faste (`ferdige_lister.fast_bransje`), ellers
  den i ønsket. Tiden er den statusen i «Dine egne aksjer» viser.
- **Demoen:** i stedet for når kursene kommer, sier siden det boksen i demoen
  sier: «Demoen henter ingenting, så aksjen blir stående som «Venter på
  henting». I den ekte versjonen hentes aksjen ved neste henting etter kl.
  22.»
- **404 som før** for et symbol som verken står i `aksje` eller venter, i
  demoen og i den ekte versjonen. Et ønske som er angret, avvist eller tatt i
  bruk uten at aksjen står i `aksje`, gir 404.
- **Lenken på navnet** der en aksje som venter, står: raden i tabellen på
  oversikten, på oversikten med «Min liste» og i Min liste (makroen
  `tabellrad`), raden i «Dine egne aksjer», og setningen «Appen følger alt …»
  på «Følg en aksje». I «Dine egne aksjer» får alle radene lenken, fordi alle
  nå har en side (spørsmål 4).
- **Notatpanelet** på siden sier det samme som for en aksje uten kurser.
- Siden har ikke «Angre» (spørsmål 3).

### B. Overskriften teller bare aksjene som ble målt

*Skrevet om 2026-12-06 kl. 23:04, etter gruppens svar kl. 22:52.* Første
utkast, fra svaret 05.12 kl. 15:10, lot M være aksjene i lista og la «· K
venter på henting» til i linja under. Det ble aldri committet som kode.

*Endret 2026-12-07 etter gruppens svar kl. 08:45:* punktene under står slik
de ble bygget før svaret. Fire ting er endret, og gjeldende ordlyd står under
«Etter svarene 07.12 kl. 08:45»: forklaringslinja sier «Tabellen har A
aksjer.», ikke «Appen følger A.»; dagen i overskriften og linja under er
tabellens siste; med «Vis dagen» teller hovedindeksen lista den dagen, som
overskriften; og den vanlige aksjesiden sier at aksjen venter.

- **Overskriften** på oversikten er «N av M aksjer skilte seg ut <dag>», der M
  er aksjene i lista med kurs for dagen tabellen viser. Tellingen er den
  hovedindeksen bruker i «N av M gikk bedre enn indeksen» (`har_kurs()` i
  `src/markedsoversikt.py`, som `sammenlign()` i `src/hovedindeks.py` nå også
  bruker), så de to tallene er like for siste børsdag. N teller bare dem av
  de målte som skilte seg ut (gjennomgangen 07.12, BL1). I demoen: «7 av 14 aksjer skilte seg ut fredag». Entall:
  «1 aksje».
- **Linja under** er som før «Oslo Børs · dato · M aksjer», med samme M som
  overskriften (spørsmål 11).
- **Forklaringslinja** står under den, bare når appen følger flere enn M:
  «Appen følger A. K har ikke tall <dag>: V venter på henting, U mangler
  kurs.» A er radene i tabellen (aksjene i lista og dem som venter), det
  samme tallet som «Alle A» over tabellen. V er aksjene som venter på
  hentingen, U aksjene i lista uten kurs for dagen, og K summen. En grunn med
  0 står ikke. Dagen er tabellens dag, som hovedindeksen bruker. I demoen uten
  ønsker: «Appen følger 15. 1 har ikke tall fredag: 1 mangler kurs.» Etter
  «Følg» i demoen: «Appen følger 16. 2 har ikke tall fredag: 1 venter på
  henting, 1 mangler kurs.»
- **Overskriften i Min liste** er «N av M i Min liste skilte seg ut <dag>»,
  med uthevingen på «N av M i Min liste», også med «Alle» valgt (gruppens
  ønske 07.12 kl. 00:50). M er de merkede aksjene med kurs for siste børsdag,
  og N dem av de som skilte seg ut. Uten en merket aksje som er målt og
  vurdert, står bare «Min liste», som før, også med «Alle» (spørsmål 23).
- **Tellingen og forklaringslinja står i én funksjon,** `maalte_aksjer()` i
  `src/markedsoversikt.py`, utenfor ruten og malen, med egne tester, så
  børsometeret kan bruke den samme i storyen etter. `src/boersometer.py` og
  malen for børsometeret er ikke rørt.
- **«N av M aksjer ble vurdert.»** teller aksjene i lista, som etter
  beslutningen 14.10, og ikke lenger dem som venter.
- **«Aksjene»** over tabellen på oversikten står uten antallet (gruppens svar
  06.12 kl. 23:56), og regelen i stilarket for tallet er tatt bort. **«Alle
  A» og «Min liste N»** på knappene ved siden av teller radene som før. Min
  liste har ikke overskriften «Aksjene», bare knappene, så der er ingenting
  å fjerne (`index.html` har overskriften ett sted, i delen for oversikten).
  *Lagt til 2026-12-06 kl. 23:57.*
- **Med «Vis dagen»** er M radene den dagen med kurs for dagen, og
  forklaringslinja står ikke (spørsmål 12).
- **Demoen** har de samme 15 aksjene i lista som før, og «+ Følg en aksje»
  virker som før. Demouniverset er ikke endret.

### C. «Følger 18 nå, 14 etter neste henting»

- `_egne_regnet()` gir også `antall_naa`, aksjene i lista nå. `antall` er som
  før lista etter neste henting.
- **«Dine egne aksjer»:** er tallene ulike, står «N egne · appen følger X nå,
  Y etter neste henting». Er de like, står «N egne · appen følger X av 18» som
  før. *Endret 2026-12-07 etter svaret kl. 08:45 (BL4):* med én egen står «1
  egen».
- **«Følg flere aksjer»:** er tallene ulike, står «Appen følger X nå, Y etter
  neste henting. Da er Z av 18 plasser ledige.», eller «…, Y etter neste
  henting, som er taket.» Er de like, står teksten som før (spørsmål 6).
- **«Start med dagens N»** i steg 3 bruker lista nå.
- Streken med plassene og taket regnes som før av lista etter neste henting.

### Dokumentene

- `docs/hjelp.md` (levende, regel 19) sier at navnet har lenke, hva siden
  viser, og hvordan tallene står når de er ulike.
- Storyen føres i `epics.md` etter 8.33, i sprintstatusen som `review`, i
  `docs/skjermene.md` og i `docs/vurderingsmatrise.md`.
- Avtrykkene i `tests/test_docker.py` regnes på nytt når testen krever det.
  Bildene i `docs/appen/`: se «Det som ble gjort».

### Akseptkriteriene

- **AK1** `/aksje/<symbol>` for en aksje som venter, svarer 200 med navnet,
  tickeren, bransjen, at aksjen venter, og tiden for hentingen.
- **AK2** Siden har ingen kursgraf og ingen sjekker.
- **AK3** Et symbol som verken er i lista eller venter, gir 404, også etter
  «Angre», og også i demoen.
- **AK4** Navnet er en lenke til siden i raden på oversikten, på oversikten
  med «Min liste», i Min liste, i «Dine egne aksjer» og i setningen på «Følg
  en aksje», og hver lenke svarer 200.
- **AK5** Overskriften teller aksjene som ble målt den dagen, med samme tall
  som hovedindeksen, også i demoen («7 av 14»), og overskriften i Min liste
  med «Alle» bruker samme tall. Følger appen flere, sier forklaringslinja
  hvor mange, og hvorfor: hvor mange som venter på henting, og hvor mange som
  mangler kurs, uten en grunn med 0. *(Skrevet om etter svaret 06.12 kl.
  22:52.)*
- **AK6** Når alt er målt, står ingen forklaringslinje, og overskriften og
  linja under er som før.
- **AK7** Er lista nå og lista etter neste henting ulike, står «følger X nå, Y
  etter neste henting» både i «Dine egne aksjer» og i «Følg flere aksjer», med
  samme X og Y. Er de like, står «X av 18» som før.
- **AK8** Demoen: siden svarer 200 for en aksje som venter, sier at demoen
  ikke henter, og gir 404 for et ukjent symbol. Uten ønsker er «Dine egne
  aksjer» og Min liste i demoen som før, og oversikten har den nye
  overskriften og forklaringslinja.
- **AK9** Siden skriver ingenting: ingen rad i `aksje`, `kurs`, `vurdering`
  eller `oenske` endres av å åpne den (AD-3, AD-10).
- **AK10** Overskriften «Aksjene» over tabellen har ikke antallet, og
  knappene «Alle» og «Min liste» har tallene sine, på oversikten og i Min
  liste. *(Lagt til etter svaret 06.12 kl. 23:56.)*
- **AK11** Overskriften i Min liste er «N av M i Min liste skilte seg ut
  <dag>», med og uten «Alle», og teller bare de merkede som ble målt: en
  merket aksje som venter eller mangler kurs, er ikke med. *(Lagt til etter
  gruppens ønske 07.12 kl. 00:50.)*
- **AK12** Teksten om full liste sier hvor en aksje fjernes, i begge
  versjonene, med tallet fra `TAK`. *(Lagt til etter svarene 07.12 kl. 01:25
  og 01:35.)* *Endret etter svaret 07.12 kl. 08:45:* den nevner også «Bytt
  ut» i Min liste.
- **AK13** Overskriften, linja under og forklaringslinja bruker samme dag,
  tabellens siste, på oversikten og i Min liste, og en aksje som henger
  etter, telles som «mangler kurs». *(Lagt til etter svaret 07.12 kl. 08:45,
  GT2.)*
- **AK14** Med «Vis dagen» teller overskriften og «gikk bedre enn indeksen»
  samme mengde, også når lista er endret siden. *(Lagt til etter svaret
  07.12 kl. 08:45, GT3.)*
- **AK15** Forklaringslinja sier «Tabellen har A aksjer.», «1 aksje» i
  entall. *(Lagt til etter svaret 07.12 kl. 08:45, GT4 og BL2.)*
- **AK16** Den vanlige aksjesiden for en aksje som er tatt ut med kurser og
  følges på nytt, sier med én setning øverst at aksjen venter, også i
  demoen, og bare da. *(Lagt til etter svaret 07.12 kl. 08:45, GT5.)*

## Testene

`tests/test_aksjer_som_venter_8_34.py`, hver med en docstring som begynner
«Ville feilet hvis …». Hver test lager sin egen base under `tmp_path` (regel
22). Antallet som feilet før rettingen, føres under «Det som ble gjort».

## Det som ikke gjøres

- «Alle M» og «Min liste N» på knappene endres ikke (spørsmål 1).
- Demouniverset endres ikke.
- Siden får ikke «Angre» (spørsmål 3).
- Ingen migrering, ingen ny tabell, ingen API-kall og ingen modell.
- «Angre alle» er en egen story (gruppens svar 05.12 kl. 21:55).

## Spørsmål til gruppen

### Åpne etter gjennomgangen 07.12 (regel 25)

Funnene under står åpne til gruppen har svart. Graden er ikke satt ned, og
ingen av dem er rettet.

*Lagt til 2026-12-07 kl. 09:05:* gruppen svarte 07.12 kl. 08:45 på de seks
på middels og på fire av de lave, og rådet anbefalte alle forslagene. Svaret
står under hvert funn, med det som ble bygget, og samlet under «Etter
svarene 07.12 kl. 08:45». Svaret nevner ikke GT7 og GT6, som står som før.

- **GT2 (middels).** Ukedagen og datoen i overskriften og linja under er den
  eldste dagen blant radene, mens M og forklaringslinja gjelder den nyeste.
  Siden kan si «… av 14 aksjer skilte seg ut mandag», «Oslo Børs · 21.09 · 14
  aksjer» og rett under «1 har ikke tall tirsdag». *Forslag:* alle tre bruker
  samme dag, tabellens siste dag, og en aksje som henger etter, telles som
  «mangler kurs». **Skal overskriften, linja under og forklaringslinja bruke
  samme dag, tabellens siste?**
  *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja. Overskriften, linja under og forklaringslinja bruker samme dag,
  tabellens siste, og en aksje som henger etter, telles som «mangler kurs».
  Bygget (`35380a94`), også for overskriften i Min liste, som teller de
  merkede med kurs den samme dagen. Det erstatter svar 5 i story 8.0 (den
  eldste dagen) for overskriften og linja under; tidspunktet i stripa er
  fortsatt det eldste.
- **GT3 (middels).** Med «Vis dagen» teller nevneren i overskriften aksjene i
  lista den dagen, og «gikk bedre enn indeksen» aksjene i lista i dag med kurs
  den dagen. De kan sprike når lista er endret siden, og forklaringslinja står
  aldri da. FR-101, kommentarene og epics sier nå at tallene er like for siste
  børsdag, ikke mer. *Forslag:* begge teller samme mengde med «Vis dagen».
  **Skal overskriften og hovedindeksen telle samme mengde også med «Vis
  dagen», og hvilken?**
  *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* overskriften og hovedindeksen teller samme mengde, også med «Vis
  dagen». Bygget (`a8ec1795`): begge teller aksjene tabellen viser, lista
  den dagen, som teksten om dagen alt bruker (10.13). Søylene under
  hovedindeksen viser da også lista den dagen. **Svaret sier ikke hvilken
  mengde.** Lista den dagen er valgt fordi tabellen, overskriften og teksten
  om dagen alt bruker den, så bare hovedindeksen måtte endres. Mente gruppen
  lista i dag, må tabellen med «Vis dagen» også endres: si fra.
- **GT4 (middels).** Samme side sier «Appen følger 16.» øverst og «appen
  følger 15 nå, 16 etter neste henting» under tabellen når én venter. Svaret
  06.12 kl. 18:00 sier at samme tall brukes overalt der det står, og begge
  formene er gruppens egne eksempler. *Forslag:* forklaringslinja sier
  «Tabellen har 16 aksjer. 1 har ikke tall …», eller teller lista nå. **Hva
  skal forklaringslinja si?**
  *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* forklaringslinja sier «Tabellen har 16 aksjer.», ikke «Appen følger
  16.» Bygget (`b6b01b99`): «Tabellen har 16 aksjer. 2 har ikke tall fredag:
  1 venter på henting, 1 mangler kurs.», og «Tabellen har 1 aksje.» i
  entall.
- **GT5 (middels).** En aksje som er tatt ut med kurser og følges på nytt,
  står med «venter på henting» og lenke, men siden viser grafen for de gamle
  kursene og sier ikke at aksjen venter. *Forslag:* en setning øverst på den
  vanlige aksjesiden når aksjen venter. **Skal den vanlige aksjesiden si at
  aksjen venter?**
  *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja, med én setning øverst, når aksjen er tatt ut og fulgt på nytt.
  Bygget (`5167d934`): «**Venter på henting**: <navn> følges på nytt, og
  siden viser kursene som ble hentet sist, til nye kommer ved neste henting,
  tidligst <tiden>.» I demoen slutter setningen «…, fordi demoen ikke henter
  nye.» Setningen står over merkene, i samme stil som merket for «Velg dag».
  Ordlyden er byggets, ikke gruppens.
- **AK1 (middels).** Bildene i `docs/appen/` viser nå noe synlig annet enn
  demoen («7 av 15», «Aksjene 15»), og tre tester som finnes for å feile da,
  holdes grønne ved at avtrykkene er regnet om (spørsmål 25). Gruppens svar
  07.12 kl. 01:13 sier at bildene tas til slutt. **Bekrefter gruppen at det
  står slik til bildene tas, og at README-en viser gamle bilder imens?**
  *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja: bildene i `docs/appen/` og README-en viser gamle tall til
  bildene tas helt til slutt. Ingen bilder er tatt, og avtrykkene er regnet
  på nytt etter rettingene.
- **AK2 (middels).** 8.34 flettes i en tilstand svaret 07.12 kl. 01:12 vil
  bort fra: demoen viser forklaringslinja fra start, til 8.35 er bygget.
  **Kan 8.34 flettes før 8.35?**
  *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja: 8.34 flettes før 8.35, med forklaringslinja synlig i demoen til
  8.35 er bygget.
- **Lave, som trenger en kort bekreftelse:**
  - **AK4.** «Allerede» er tatt ut av `FULL_ANGRE` fra 8.33, så den begynner
    som teksten om full liste. *Forslag:* la det stå.
    *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja. Ingenting er endret.
  - **AK5.** Teksten om full liste peker bare på «Dine egne aksjer»
    (spørsmål 21). *Forslag:* la den stå, eller legg til «eller bytt ut en i
    Min liste».
    *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* teksten om full liste nevner også «Bytt ut» i Min liste. Bygget
    (`8430d619`): «Appen følger 18 aksjer, som er taket. Fjern en under
    «Dine egne aksjer», eller bytt ut en i Min liste, for å følge en annen.»
  - **BL2.** «Appen følger 15. 1 har ikke tall» kan leses som «15.1».
    *Forslag:* «Appen følger 15 aksjer. 1 har ikke tall …».
    *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja. Bygget med svaret på GT4 (`b6b01b99`): tallet står med
    «aksjer» etter seg, «Tabellen har 15 aksjer. 1 har ikke tall …».
  - **BL4.** «1 egne» er en entallsfeil fra før. *Forslag:* «1 egen». Ikke
    rettet uten svar, fordi ordlyden står i hjelpen og testene.
    *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja, «1 egen». Bygget (`fd529c7c`): «1 egen · appen følger …», og
    «0 egne» og «2 egne» som før.
  - **GT7.** Nevneren i overskriften i Min liste kan være mindre enn tallet
    på knappen «Min liste» (spørsmål 24). *Forslag:* forklaringslinja også i
    Min liste, i storyen om børsometeret.
  - **GT6.** `?feil=` på «Følg en aksje» viser hvilken som helst tekst fra
    adressen, fra før storyen. *Forslag:* en egen story.

### Spørsmålene fra byggingen

1. **Gjelder tellingen også «Aksjene M» og «Alle M» over tabellen?** I dag
   teller de radene i tabellen, også dem som venter, og «Min liste N» teller
   på samme måte. Med seks som venter, står det da «18 aksjer · 6 venter på
   henting» øverst og «Aksjene 24» over en tabell med 24 rader. *Forslag:* la
   dem telle radene, som i dag. Tallet står rett over tabellen og stemmer med
   den, og båndet «Øvrige aksjer» sier «6 venter på henting». **Stopper den
   delen:** ikke endret før gruppen har svart.
   *Svar 2026-12-06 kl. 22:52 (gruppens svar, rådet anbefalte det):* svaret
   nevner «Aksjene 16» i eksempelet uten å endre det, og forklaringslinja
   sier «Appen følger 16», som er det samme tallet. «Aksjene» og «Alle» er
   derfor ikke endret. Svaret sier det ikke uttrykkelig, så spørsmålet står
   hvis gruppen mente noe annet.
   *Svar 2026-12-06 kl. 23:56 (gruppens svar, rådet anbefalte det):* tallet
   ved overskriften «Aksjene» over tabellen fjernes, på oversikten og i Min
   liste, fordi tallene alt står på knappene «Alle» og «Min liste». Bygget:
   overskriften på oversikten står uten tallet. Min liste har ikke
   overskriften, så der var det ingenting å fjerne. Knappene teller radene
   som før.
2. **Teller en aksje i lista som er hentet uten kurser, som «målt»?** I dag
   telles den i M (beslutningen 14.10: M er alle aksjene i lista, også de uten
   kurser, og hver har en rad). Hovedindeksen teller bare aksjene med kurs for dagen
   i «N av M gikk bedre enn indeksen» (`sammenlign()` i `src/hovedindeks.py`),
   så de to tallene spriker når en aksje i lista mangler kurs. *Forslag:*
   la M være aksjene i lista, som 14.10, så regelen er én: de som venter, er
   ikke i lista ennå, og alt i lista telles. Vil gruppen ha dem ut av M, kan
   linja under si «17 aksjer · 1 uten kurser · 6 venter på henting». **Stopper
   den delen:** ikke endret før gruppen har svart.
   *Svar 2026-12-06 kl. 22:52 (gruppens svar, rådet anbefalte det):* nei, den
   teller ikke som målt. Overskriften teller aksjene som ble målt den dagen,
   samme tall som hovedindeksen, og en aksje i lista uten kurs telles i
   forklaringslinja som «mangler kurs». Bygget. Beslutningen 14.10 (M er alle
   aksjene i lista) gjelder ikke lenger for overskriften; den gjelder fortsatt
   for «N av M aksjer ble vurdert.».
3. **Skal siden for en aksje som venter, ha «Angre»?** Bestillingen sier ikke
   det. `/angre` sender brukeren til oversikten eller Min liste, og etter
   «Angre» gir siden 404, så brukeren kan ikke bli stående. *Forslag:* ingen
   knapp på siden nå. Legg heller til setningen «Du kan angre under «Dine egne
   aksjer» på oversikten.» med lenke, i storyen om «Angre alle». Ikke bygget.
4. **Alle radene i «Dine egne aksjer» har fått lenke på navnet,** ikke bare
   den som venter, fordi en tabell med lenke på ett navn og ikke på de andre
   ser ut som en feil. Bestillingen sier «lenke som de andre». *Forslag:* la
   det stå. Alternativet er lenke bare på raden som venter. Bygget.
5. **Overskriften i Min liste med «Alle» og «N av M aksjer ble vurdert.»
   følger samme M som overskriften på oversikten.** Bestillingen nevner bare
   oversikten. *Forslag:* la det stå, ellers sier to sider ulike tall om samme
   dag. Bygget.
6. **Ordlyden i «Følg flere aksjer» når tallene er ulike.** Gruppens eksempel
   gjelder oversikten. I Min liste står også de ledige plassene, og de gjelder
   lista etter neste henting. *Forslag:* «Appen følger 18 nå, 14 etter neste
   henting. Da er 4 av 18 plasser ledige.» Bygget slik.
7. **Demoen sier også «etter neste henting»,** selv om demoen aldri henter.
   Boksen under sier at demoen ikke henter. *Forslag:* la det stå, så demoen
   viser det samme som den ekte versjonen. Bygget.
8. **En aksje som er tatt ut og følges på nytt,** står alt i `aksje` med de
   gamle kursene. Siden for den svarte 200 også før storyen, med grafen for de
   gamle kursene, og sier ikke at aksjen venter. *Forslag:* la det stå, eller
   ta en setning om det med de små tekstene fra testen. Ikke bygget.

9. **Overskriften i Min liste, «N av M i Min liste skilte seg ut …», teller en
   stjernemerket aksje som venter.** Etter «Følg» får aksjen stjerne, og M er
   de merkede med en rad, også den som venter og ikke ble målt. Det er samme
   slags feil som i funnet 05.12 kl. 15:03, men bestillingen nevner bare
   oversikten, og «Min liste M» i valget ved siden av teller de samme radene.
   *Forslag:* M i overskriften teller bare de merkede i lista, og «Min liste
   M» i valget teller radene, som «Alle M» (spørsmål 1). **Stopper den
   delen:** ikke endret før gruppen har svart.
   *Lagt til 2026-12-07 (gruppens ønske kl. 00:50):* overskriften på Min
   liste handler om Min liste, også når «Alle» er valgt: «3 av 6 i Min liste
   skilte seg ut fredag», med uthevingen på «3 av 6 i Min liste», og tallene
   fra samme funksjon som oversikten, bare målte aksjer. Bygget: N og M teller
   de merkede med kurs for siste børsdag (`maalte_aksjer()`), så en merket
   aksje som venter eller mangler kurs, ikke er med. Før sto, med «Alle», «7
   av 15 skilte seg ut fredag, 3 av dem i Min liste» (story 8.23, tillegg 1).
   Knappen «Min liste M» teller radene som før.
10. **Investorboblen står ikke på siden for en aksje som venter, i demoen.**
    Demoen har bare investorsider for de 15 oppdiktede selskapene i lista, så
    lenken ville gitt 404. I den ekte versjonen står boblen når appen har en
    adresse for selskapet. *Forslag:* la det stå. Bygget.

11. **Linja «Oslo Børs · dato · M aksjer» er beholdt, med samme M som
    overskriften.** Svaret 22:52 sier at forklaringslinja erstatter «… · 18
    aksjer · 6 venter på henting», ikke hva linja skal si nå. I demoen står
    «Demo Børs · 09.10 · 14 aksjer» og under «Appen følger 15. 1 har ikke
    tall fredag: 1 mangler kurs.» *Forslag:* la den stå slik. Alternativet er
    «Demo Børs · 09.10» uten tall. Bygget.
12. **Med «Vis dagen» står ingen forklaringslinje.** «Appen følger» gjelder
    lista nå, ikke en tidligere dag, og hovedindeksen teller da aksjene i
    lista nå med kurs den dagen, mens tabellen viser aksjene appen fulgte den
    dagen. M er radene den dagen med kurs for dagen. *Forslag:* la det stå.
    Bygget.
13. **Forklaringslinja sier «Appen følger 16» mens «Dine egne aksjer» sier
    «appen følger 15 nå, 16 etter neste henting»** når én aksje venter.
    Begge formene er gruppens egne eksempler (svarene kl. 18:00 og 22:52).
    *Forslag:* la forklaringslinja telle som «Aksjene», slik eksempelet gjør,
    eller skriv «Lista har 16» i forklaringslinja. Bygget som eksempelet.
14. **Ukedagen i overskriften er den eldste dagen blant radene** (story 8.0,
    svar 5), mens M og forklaringslinja gjelder tabellens dag, den nyeste, som
    hovedindeksen. Henger én aksje etter, sier overskriften den eldre dagen og
    teller den nyeste. Slik var det for hovedindeksen også før storyen.
    *Forslag:* la det stå, eller la overskriften bruke tabellens dag i en egen
    story. Ikke endret.

15. **Skal demoen med 18 aksjer være en egen story, 8.35? (stopper den
    delen)** Se «Demoen med 18 aksjer» over. *Forslag:* ja, rett etter 8.34,
    med egen spesifikasjon og egne bilder. 8.34 flettes da med demoen på 15
    aksjer og forklaringslinja synlig fra start.
    *Svar 2026-12-07 kl. 01:25 (gruppens svar, rådet anbefalte det):* det blir
    i 8.34, ikke en egen story, så lenge byggeagenten ikke ser en god grunn
    til å dele den. **Byggeagenten ser tre grunner til å stoppe delen, og de
    står under «Hvorfor demoen med 18 ikke er bygget ennå».** Delen kan bygges
    på samme gren når de er avgjort, eller som 8.35.
16. **Hvilken er den tredje egne aksjen? (stopper)** Demoen har ingen egne i
    dag. Matfjord og Havrand er to. *Forslag:* Havlys Kraft, som alt har en
    måling over grensen i `DEMOMAALT`. Matfjord står i `DEMOUNIVERS` som en av
    de 15, så «de 15 og 3 egne» må enten telle Matfjord som egen og ta inn en
    ny fast, eller ha tre nye egne og 16 faste: gruppen må si hvilke 18.
    *Svar 2026-12-07 kl. 01:25 (gruppens svar, rådet anbefalte det):* de tre
    egne er Havrand Shipping, Matfjord Merkevarer og Havlys Kraft, alle med
    kurser og signal. **Det gir 17, ikke 18:** Matfjord er alt en av de 15 i
    `DEMOUNIVERS`, så de 15 pluss Havrand og Havlys er 17. Står åpent, og
    stopper delen (grunn 1 under).
    *Svar 07.12 kl. 08:45 (gruppens svar om 8.35, rådet anbefalte det):* Breivik Kraft er den 18., fordi Matfjord alt er blant de 15.
    Demoen i 8.35 har altså de 15, Havrand Shipping, Havlys Kraft og Breivik
    Kraft. Ikke bygget her; 8.35 bygges etter at 8.34 er flettet.
17. **KI-tekstene (stopper).** Teksten om dagen kan ikke lages på nytt uten
    en modell, og den gamle sier 15 aksjer og 14 med kurs. *Forslag:* demoen
    viser appens egen setning om dagen uten KI-tekst (slik den gjør når fila
    ikke kan leses), og de nye aksjene står uten KI-tekst, til gruppen selv
    har kjørt `demo_ki.py` med Gemma. Alternativet er en tekst skrevet for
    hånd og merket som eksempel, som ikke er «Laget av KI».
    *Svar 2026-12-07 kl. 01:25 (gruppens svar, rådet anbefalte det):*
    KI-eksempeltekstene for de nye skrives for hånd i de faste setningsformene
    fra 10.16, og må bestå den strenge kontrollen som de andre eksemplene.
    Ingen modell kjøres. Ikke bygget: se grunn 2 og 3 under.
    *Svar 07.12 kl. 08:45 (gruppens svar om 8.35, rådet anbefalte det):* håndskrevne eksempeltekster merkes «Eksempeltekst skrevet for
    hånd i de faste setningsformene, ikke laget av KI.», ikke «Laget av KI».
    Demoindeksen regnes fra de 15, så de 13 eksempeltekstene som finnes,
    står. Ikke bygget her.
18. **Skal demoen fortsatt ha en aksje uten kurser?** Matfjord er eksempelet
    på «ingen kurser ennå» i tabellen, på aksjesiden og i børsometeret, og
    har et bilde under 8.26 i `docs/skjermene.md`. *Forslag:* nei, som svaret
    sier, og teksten `DEMO_UTEN_KURSER` og bildet tas bort i 8.35.
19. **Omvisningen og «Følg en aksje» med full liste.** Med 18 viser siden
    bare at lista er full, og omvisningen der starter ikke. *Forslag:* teksten
    `FULL` brukes som den er, med en setning til i demoen: «Trykk «Fjern» ved
    en av dine egne under «Dine egne aksjer», så kan du følge en annen.»
    Omvisningens steg om Følg viser den teksten og peker på «Fjern».
    Statusen «Venter på henting» vises da først etter at brukeren har fjernet
    og fulgt en.
    *Svar 2026-12-07 kl. 01:25 (gruppens svar, rådet anbefalte det):* steget
    «Dine egne aksjer» (stjerne, Følg og statusen slått sammen) forklarer
    statusene som tekst, og demoen viser «Hentet» fra start. Full liste i
    demoen sier «Appen følger 18 aksjer, som er taket. Fjern en under «Dine
    egne aksjer» for å følge en annen.» Slått opp: omvisningen har ikke noe
    steg «Dine egne aksjer» i dag (`omvisningen()` i `src/hjelpetekster.py`
    har stegene «Følg en aksje» og «Søk» for siden «Følg en aksje», og ingen
    steg om stjernen eller statusen på oversikten), og `FULL` i `src/valg.py`
    brukes av begge versjonene, i avvisningen og på sidene.
    *Svar 2026-12-07 kl. 01:35 (gruppens svar, rådet anbefalte det):*
    sammenslåingen av stegene er ikke bygget og hører til den nye
    omvisningen, som kommer senere. I 8.34 endres bare det som trengs for at
    stegene som finnes, stemmer med en demo der ingen venter. Ingen steg er
    endret: ingen av stegene i dag nevner en aksje som venter, og stegene på
    «Følg en aksje» vises bare når søket står, altså ikke med full liste. Det
    siste gjelder først når demoen har 18.
    *Svar 2026-12-07 kl. 01:35 (gruppens svar, rådet anbefalte det):* teksten
    om full liste gjelder begge versjonene, med tallet fra `TAK`. Bygget:
    `FULL` er «Appen følger 18 aksjer, som er taket. Fjern en under «Dine
    egne aksjer» for å følge en annen.» `FULL_ANGRE` fra 8.33 begynner nå
    likt, uten «allerede», så de to leses sammen; resten av den er som før.
    Under «Dine egne aksjer» står bare de egne med «Fjern»; en av de andre
    byttes ut i Min liste, og teksten sier ikke det (spørsmål 21).
20. **Bildene i `docs/skjermene/`** (53, av demoen med 15) følger ikke hver
    endring. *Forslag:* de står, med en linje øverst om at demoen har 18 fra
    8.35, eller tas på nytt samlet i 8.35.

21. **Teksten om full liste nevner bare «Dine egne aksjer».** Har brukeren
    ingen egne, står ingen aksje med «Fjern» der, og veien er «Bytt ut» i
    kortene i Min liste. Ordlyden er gruppens (svaret 07.12 kl. 01:25 og
    01:35). *Forslag:* la den stå, eller legg til «eller bytt ut en i Min
    liste». Bygget som svaret.
22. **Ringen i omvisningen er ikke bygget (stopper den delen).** Gruppens
    ønske 07.12 kl. 00:50: i stegene «Tabellen» og «Min liste» får stjernen
    ved én aksje og knappen «Min liste» en liten gul ring i tillegg til
    ringen som står. Slått opp: et steg (`Steg` i `src/hjelpetekster.py`) har
    ett anker og høyst én id til (`ogsaa`), som `hjelp.js` merker med samme
    klasse og samme ring (`omvisning-merket`) og regner med når boksen
    plasseres. To små ringer til, i en annen størrelse, krever et nytt felt i
    `Steg`, ny kode i omvisningsskriptet og ny stil, og omvisningen skrives
    ikke om i 8.34 (svaret 07.12 kl. 01:35). *Forslag:* ta ringen i den første
    av de fem delene av den nye omvisningen, med et felt `smaa_ringer` med
    velgere, som merkes med en egen klasse og ikke flytter boksen.
23. **Min liste med «Alle» når ingen merket aksje er målt og vurdert.** Da
    står bare «Min liste» som overskrift, som uten «Alle». Før sto «N av M
    skilte seg ut …, 0 av dem i Min liste». *Forslag:* la det stå: siden
    handler om Min liste, og tabellen under viser alle. Bygget.
24. **Skal forklaringslinja fra oversikten også stå i Min liste?** Ønsket
    sier ikke det. I Min liste kan nevneren være mindre enn antallet på
    knappen «Min liste» når en merket aksje venter eller mangler kurs, uten
    at siden sier hvorfor. *Forslag:* ja, i storyen om børsometeret, som
    bruker samme funksjon: «Min liste har 6. 1 har ikke tall fredag: 1 venter
    på henting.» Ikke bygget.
25. **Bildene i `docs/appen/` er gamle til de tas på nytt.** Tre tester
    finnes for å feile når filene bak bildene endres uten at bildene tas på
    nytt: `test_bildet_tas_paa_nytt_naar_oversikten_endres`,
    `test_bildet_tas_paa_nytt_naar_aksjesiden_endres` og
    `test_de_nye_bildene_tas_paa_nytt_naar_siden_endres` i
    `tests/test_docker.py`. De ville feilet nå, og avtrykkene er regnet om for
    å holde dem grønne til bildene tas. Ingen test er skrudd av, men vakten
    er dermed satt ut for denne endringen. Se AK1 øverst.
    *Svar 2026-12-07 kl. 01:35 (gruppens svar, rådet anbefalte det):* bilder
    som er gamle til slutt, og tester som feiler på dem, stilles som spørsmål
    med forslag, og ingen test skrus av i stillhet.

## Delingen (07.12 kl. 02:41)

*Lagt til 2026-12-07:* gruppen svarte 07.12 kl. 01:25 at demoen med 18 aksjer
blir i 8.34 så lenge byggeagenten ikke ser en god grunn til å dele den.
Grunnene står under «Hvorfor demoen med 18 ikke er bygget ennå», og storyen
er delt slik:

- **Med i 8.34:** aksjesiden for en aksje som venter, og lenken på navnet;
  overskriften på oversikten som teller de målte, med forklaringslinja;
  «Aksjene» uten tallet; overskriften i Min liste om Min liste, også med
  «Alle»; «følger X nå, Y etter neste henting»; teksten om full liste; og
  funksjonen `maalte_aksjer()`. AK1–AK12 gjelder dette, og alle er oppfylt.
- **Flyttet til en egen story, 8.35:** demoen med 18 aksjer (svarene 07.12
  kl. 01:12 og 01:25), når gruppen har svart på de tre spørsmålene som stopper
  den: hvilke 18, hva siden sier om en tekst som ikke er laget av KI, og om
  demoindeksen kan holdes utenfor de tre egne. Ingen av AK1–AK12 gjelder
  demoen med 18; kravene i svarene står som krav til 8.35, ikke som oppfylt
  her.
- **Flyttet til den nye omvisningen:** den lille gule ringen ved stjernen og
  knappen «Min liste» (ønsket 07.12 kl. 00:50, spørsmål 22), og sammenslåingen
  av stegene (svaret 07.12 kl. 01:35). Ingen AK her gjelder dem.
- **Til 8.35 er bygget, viser demoen forklaringslinja fra start:** «Appen
  følger 15. 1 har ikke tall fredag: 1 mangler kurs.», fordi Matfjord
  Merkevarer mangler kurs. Bildene i `docs/appen/` tas til slutt (svaret
  07.12 kl. 01:13). *Endret 2026-12-07 etter svaret kl. 08:45:* linja er nå
  «Tabellen har 15 aksjer. 1 har ikke tall fredag: 1 mangler kurs.», og
  gruppen har svart ja til at 8.34 flettes slik (AK2).

## Demoen med 18 aksjer (svaret 07.12 kl. 01:12): vurdert, ikke bygget her

*Svar 2026-12-07 kl. 01:12 (gruppens svar, rådet anbefalte det; erstatter
«Demoen beholder 16 aksjer» i svaret 06.12 kl. 22:52):* demoen starter med 18
aksjer, alle med kurser og signal: de 15 og 3 egne. Første side sier da «x av
18», og samme tall står overalt. Matfjord og Havrand får kurser og blir to av
de 18, så ingen aksje er uten kurs og ingen venter fra start. Forklaringslinja
vises bare når tallene er ulike, og demoen viser den først når brukeren selv
endrer lista. «+ Følg en aksje» sier i demoen at lista er full, og hvordan man
fjerner en for å følge en annen, og omvisningens steg om Følg og statusen sier
det samme. Eksempeldataene i demoen og bildene i `docs/appen/` oppdateres.

Skrevet 07.12 kl. 01:15. **Svaret er ikke bygget i 8.34. Forslaget er en egen
story, 8.35, rett etter denne** (spørsmål 15). Grunnen er det som er slått opp
under: endringen går gjennom eksempeldataene, KI-tekstene i demoen, omvisningen
og over 70 bilder, og én del kan ikke lages uten en modell. Det som følger av
svarene før, er bygget og står.

### Det som er slått opp om demoen (07.12, på arbeidsmappa over `fc11d6fa`)

1. **Demoen har 15 aksjer i lista, ikke 16.** `DEMOUNIVERS` i `src/demo.py`
   har 15. Matfjord Merkevarer (`UTEN_KURSER`) er med vilje uten kurser, og
   Varde Systemer (`NYLIG_NOTERT`) har bare de siste 30 dagene. Havrand
   Shipping står ikke i lista: den er en av de tolv i `DEMOBOERSEN`, som kan
   følges. `demo.py` skriver ingenting i `oenske`, så demoen starter med 0
   egne, og ingen venter. «16», «én venter» og «én mangler kurs» i eksempelet
   fra 22:52 er demoen etter ett trykk på «Følg» (Havrand er den første på
   «Følg en aksje»).
2. **Kursene** lages i `serie()` med et frø per nummer i `DEMOUNIVERS` og
   startkurs og volumnivå fra `START` i samme rekkefølge. Nye aksjer sist i
   lista endrer ikke seriene til de 15.
3. **Demoindeksen endres for alle dager.** `indeksserie()` er snittet av
   endringen for alle demoaksjene med kurs. Får Matfjord, Havrand og en tredje
   kurser, endres indeksen, «N av M gikk bedre enn indeksen», søylene, og
   tallene mot indeksen ved de tenkte kjøpene i `DEMONOTATER`.
4. **Teksten «Børsdagen kort fortalt» kan ikke lages på nytt uten en modell.**
   `src/demo_ki_dagen.json` har én tekst skrevet av Gemma, med grunnlaget
   lagret ved siden av: 15 aksjer, 14 med kurs og 7 bedre enn indeksen. Med 18
   aksjer og en ny indeks stemmer verken grunnlaget eller teksten.
   `src/demo_ki_tekster.json` har tekst for 13 aksjer, og de nye ville stått
   uten.
5. **Egne aksjer finnes ikke i demoen i dag.** Merket «Egen» og radene i «Dine
   egne aksjer» regnes av ønsker som er tatt i bruk. `demo.py` må skrive tre
   slike, og medianen for «Utenfor målingen» må finnes for dem.
6. **Med 18 aksjer er lista full.** «Følg en aksje» viser da bare teksten
   `FULL` i `src/valg.py` («Appen følger allerede 18 aksjer, som er taket.
   Fjern en for å følge en annen.»), uten søket, filteret og lista, og
   omvisningen på den siden starter ikke (`folg.html`: bare når søket står).
   De sju som er lagt i `DEMOBOERSEN` for at søket, filtrene og sorteringen
   skal kunne ses i demoen (story 8.22), synes da først etter at brukeren har
   fjernet en aksje.
7. **Testene.** Om lag 14 steder følger en test en aksje i demoen, i
   `tests/test_vis_meg_rundt_8_26.py` og i den nye testfila, og ville blitt
   avvist ved taket. Matfjord uten kurser står i 65 linjer i 10 testfiler, og
   teksten «I demoen er Matfjord Merkevarer med vilje uten kurser, så du ser
   hvordan det ser ut.» (`DEMO_UTEN_KURSER`) står på siden for aksjen.
8. **Bildene.** Alle de 20 i `docs/appen/` og de 53 i `docs/skjermene/` er av
   demoen med 15 aksjer, og `docs/hjelp.md` sier «15 oppdiktede selskaper».
9. **Til da viser demoen forklaringslinja fra start** («Appen følger 15. 1 har
   ikke tall fredag: 1 mangler kurs.»), fordi Matfjord mangler kurs. Det er
   det svaret 01:12 vil bort fra, og det følger av svaret 22:52.

### Hvorfor demoen med 18 ikke er bygget ennå (07.12 kl. 02:39)

Gruppen svarte 07.12 kl. 01:25 at delen blir i 8.34 så lenge byggeagenten
ikke ser en god grunn til å dele den. Tre ting må avgjøres først, og hver av
dem stopper delen:

1. **De tre egne gir 17 aksjer, ikke 18.** Se svaret ved spørsmål 16. Med 17
   er lista ikke full, «+ Følg en aksje» virker, og teksten om full liste
   vises aldri. *Forslag:* ta inn én til fra `DEMOBOERSEN` som fast aksje,
   Breivik Kraft, som alt har en måling over grensen, eller la Matfjord stå
   som en av de 15 og ta Skarvik Helse som den tredje egne. **Hvilke 18?**
   *Svar 07.12 kl. 08:45 (gruppens svar om 8.35, rådet anbefalte det):* Breivik Kraft som den 18. (Matfjord er alt blant de 15).
2. **En tekst skrevet for hånd ville stått som «Laget av KI», med modellens
   navn.** Radene i `src/demo_ki_tekster.json` har tjenesten, modellen
   (`gemma4:e4b`), modell-id-en, frøet og promptavtrykket, og aksjesiden viser
   «Laget av KI.» og «Modell: …» fra raden. En tekst vi skriver selv, kan ikke
   lagres med de feltene uten at siden sier noe som ikke er sant. *Forslag:*
   radene skrevet for hånd får en egen tjeneste og modell, for eksempel
   «eksempel, skrevet for hånd», og siden sier «Eksempeltekst skrevet for
   hånd i de faste setningsformene, ikke laget av KI.» der den ellers sier
   «Laget av KI». **Hva skal siden si om en tekst som ikke er laget av KI?**
   *Svar 07.12 kl. 08:45 (gruppens svar om 8.35, rådet anbefalte det):* håndskrevne eksempeltekster merkes «Eksempeltekst skrevet for hånd
   i de faste setningsformene, ikke laget av KI.», ikke «Laget av KI».
3. **De 13 tekstene som finnes, og teksten om dagen, kan slutte å stemme.**
   Demoindeksen er snittet av alle demoaksjene med kurs, så tre aksjer til
   endrer indeksen hver dag. Grunnlaget for hver aksjetekst har «hovedindeksen»
   og hvor mange av de siste 5 dagene aksjen gikk samme vei som indeksen, med
   et avtrykk av grunnlaget, og teksten om dagen har 15 aksjer, 14 med kurs og
   7 bedre enn indeksen. Endres grunnlaget, stopper kontrollen tekstene. Hvor
   mange av de 13 som rammes, er ikke regnet ut. *Forslag:* hold demoindeksen
   som snittet av de 15 første, så de 13 tekstene står, og skriv teksten om
   dagen på nytt for hånd etter svaret på punkt 2. **Er det greit at
   demoindeksen ikke regner med de tre egne?**
   *Svar 07.12 kl. 08:45 (gruppens svar om 8.35, rådet anbefalte det):* ja: demoindeksen regnes fra de 15, så de 13 eksempeltekstene står.

Bygges delen, endres også dette, som følger av svarene og ikke trenger nye
svar: `demo.py` skriver tre ønsker som er tatt i bruk, Matfjord får kurser og
teksten `DEMO_UTEN_KURSER` tas bort, testene som følger en aksje i demoen,
fjerner først en, og testene for forklaringslinja i demoen endrer lista
først.

### Bildene i `docs/appen/` (svaret 07.12 kl. 01:13)

*Svar 2026-12-07 kl. 01:13 (gruppens svar):* bildene i `docs/appen/` tas helt
til slutt, når gruppen har godkjent omvisningen endelig, ikke i 8.34. **Bildene
og tekstene under dem viser derfor demoen slik den var før storyen:**
overskriften «7 av 15 aksjer skilte seg ut fredag», «Aksjene 15» med tallet,
og ingen forklaringslinje. Demoen viser nå «7 av 14 aksjer skilte seg ut
fredag», «Appen følger 15. 1 har ikke tall fredag: 1 mangler kurs.» og
«Aksjene» uten tall. Bildene ble tatt to ganger under byggingen (06.12 kl.
23:01–23:05 og 07.12 kl. 00:33–00:34), og er tatt ut igjen etter svaret:
`docs/appen/` er som på `fc11d6fa`. Det som ble målt da: oversikten ved 1280 px
er like høy som før (3186 px), og ved 390 px 31 px høyere (4898 mot 4867),
med forklaringslinja. Høyden i `tests/test_docker.py` står
på 4867, som bildet som ligger der. Avtrykkene er regnet på nytt uten nye
bilder, som i 8.33 (`7dbc13b1`). Ingen test sammenligner innholdet i bildene
med demoen: `tests/test_docker.py` sjekker størrelsen på bildefilene og
avtrykkene av filene bak, og bildetekstene i `docs/appen/bilder.md` nevner
ikke tallene. Ingen test er skrudd av.

## Det som ble gjort (06.12 og 07.12)

**Testene først** (`0b3f85cf`). `tests/test_aksjer_som_venter_8_34.py` har 73
tester med parameterne. Mot koden før rettingen (`fc11d6fa`, i en egen
worktree) lar fila seg ikke samle i den siste versjonen, fordi den importerer
`maalte_aksjer`, som ikke finnes der: 1 feil ved samlingen og ingen test kjørt
(07.12 kl. 02:08). Versjonen før, uten testene for funksjonen, Min liste og
full liste, hadde 54 tester, og mot koden før rettingen feilet 40 og 14 besto
(07.12 kl. 01:05–01:06). De 14 vokter det som ikke skal endres: 404 for et
ukjent symbol, også i demoen og for et ønske som ikke venter, siden for en
aksje med kurser, at et ønske om å fjerne ikke endrer overskriften, at Min
liste ikke har tallet ved en overskrift, at ingen forklaring står når alt er
målt, at like tall står som før, streken med plassene, og «Dine egne aksjer»
og Min liste i demoen uten ønsker. Etter rettingen består alle 73 (kl.
02:08–02:09). En kjøring 07.12 kl. 00:16–00:20 ga 4 feil etter rettingen; de
fire var feil i testene (ord som også står i hjelpetekstene på siden, og en
regel i basen), og er rettet.

**Rettingen** (`4f95f1f9`):

- `src/app.py`: `_venter_paa_henting()` og ruten `/aksje/<symbol>`; til malen
  for oversikten `antall_maalt`, `antall_i_lista`, `tallforklaring`,
  `merket_maalt` og `merket_ut`; og `antall_naa` i `_egne_regnet()`.
- `src/markedsoversikt.py`: `har_kurs()` og `maalte_aksjer()`, som teller de
  målte og skriver forklaringslinja. `sammenlign()` i `src/hovedindeks.py`
  bruker samme `har_kurs()`.
- `src/templates/aksje_uten_kurser.html`, `index.html`, `_egne.html` og
  `folg.html`, og kommentaren i `src/markedsoversikt.py`. Regelen for tallet
  ved «Aksjene» er tatt ut av `src/static/stil.css`.
- **Stedene som fikk lenken:** raden i tabellen på oversikten, på oversikten
  med «Min liste» og i Min liste (samme makro), alle radene i «Dine egne
  aksjer», og setningen «Appen følger alt …» på «Følg en aksje». Kortene per
  bransje i Min liste og notatpanelet viser ikke aksjer som venter.
- `src/valg.py`: `FULL` sier hvor en aksje fjernes, og `FULL_ANGRE` begynner
  likt. Fem eldre testfiler som siterte tekstene, følger.
- `docs/hjelp.md` sier det samme.
- **Eldre tester som låste det gamle,** er rettet i samme commit:
  `test_app.py` (fem steder: M er de målte), `test_demo.py`,
  `test_demoproeven.py`, `test_funnene_8_23.py`, `test_funnene_8_2b.py`,
  `test_valg.py`, `test_angre_ved_hver_som_fjernes_8_33.py` og
  `test_vis_meg_rundt_8_26.py`.
- Avtrykkene i `tests/test_docker.py` er regnet på nytt (20 steder, åtte
  verdier).

**PRD-en** (`36c75e1a`): FR-101 og FR-204 er rettet der de står, med to linjer i
`prd-endringslogg.md`, og sporingen viser til den nye testfila.

**Føringen** (`0f1c6ca3`): `epics.md`, sprintstatusen (`review`),
`docs/skjermene.md` (167 storyer) og `docs/vurderingsmatrise.md` (de 125
andre).

**Sett i en nettleser.** Siden for en aksje som venter, oversikten og Min
liste er sett i Edge uten vindu, i demoen på port 8934 med en midlertidig base
og én aksje fulgt, ved 1280 og 390 px. Bildene ligger ikke i repoet.

**Testene etter rettingen.** De nære testfilene, 34 filer, 07.12 kl.
02:09–02:17 med rettingen i arbeidsmappa: 1988 bestått og 1 feilet,
`test_full_liste_sier_det` i `test_valg.py`, som siterte den gamle teksten om
full liste i adressen. `uv run pytest --dokumentene`, kl. 02:17–02:36: 3484
bestått, 7 hoppet over og 1 feilet, `test_testene_i_vedlegget_fra_17_10_finnes`,
fordi en test fra 8.23 som står i vedlegget i `docs/kvalitetssikring.md`,
hadde fått nytt navn. Begge er rettet: testen i `test_valg.py` siterer den nye
teksten, og testen fra 8.23 har navnet sitt tilbake. Etter det, kl.
02:37–02:38, før commitene: `test_valg.py`, `test_funnene_8_23.py`,
`test_kvalitetssikring.py`, `test_ruff.py` og den nye fila, 175 bestått. Hele
`--dokumentene` er ikke kjørt på nytt etter de to rettingene. En kjøring før,
kl. 01:20–01:47, fant `test_ingen_kode_i_src_kaller_adressene` i
`test_investorsiden.py`, som låser linjene i `app.py` som bruker
investorsiden; den er rettet. Hele settet er ikke kjørt lokalt; det kjøres i
CI på head-en.

*Lagt til 2026-12-07:* `origin/main` (`4c2264db`, med 2.20) er flettet inn.
På den flettede arbeidsmappa, før flettecommiten, 07.12: den nye fila kl.
02:41–02:42, 73 bestått; de nære testfilene med `test_ruff.py`, kl.
02:42–02:51, 1989 bestått; `uv run pytest --dokumentene`, én hel gang, kl.
02:51–03:11, 3523 bestått og 7 hoppet over. Avtrykkene bak bildene er de
samme etter flettingen. `docs/skjermene.md` har 167 storyer, og
`docs/vurderingsmatrise.md` «de 125 andre».

## Gjennomgangen med fire roller (07.12)

En egen leser, bare med lesing, gikk gjennom head-en `4a11ad21` med de fire
rollene: **1 høyt funn, 7 på middels og 13 lave.** Ført her 07.12 kl. 03:23.
Funnene som krever svar fra gruppen, er ikke rettet og har graden sin (regel
25); de står øverst i «Spørsmål til gruppen».

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| BL1, GT1 | høy | Telleren og nevneren i overskriften på oversikten ble talt av to mengder: N var alle radene som skilte seg ut, også en aksje som hang en dag etter, og M bare aksjene med kurs den nyeste dagen. Etter en henting som bare fikk noen av aksjene, kunne N bli større enn M | Rettet: N teller bare radene med dato lik sidens siste dag, som i Min liste. Testene kom først (`8df41071`): 2 av 4 feilet før rettingen, med «15 av 1» |
| TH1 | middels | Ingen test hadde en aksje som hang en dag etter med en vurdering over terskelen | Rettet: `TestTellerOgNevner`, fire tester, også to som treffer vakten på dagen i Min liste |
| GT2 | middels | Ukedagen og datoen i overskriften og linja under er den eldste dagen blant radene, mens M og forklaringslinja gjelder den nyeste | Åpent til gruppen har svart. Svar 07.12 kl. 08:45: rettet (`35380a94`) |
| GT3 | middels | Med «Vis dagen» kan nevneren og «gikk bedre enn indeksen» sprike når lista er endret siden, og påstanden «kan ikke sprike» sto i FR-101, koden og epics | Åpent til gruppen har svart. Påstanden er rettet til det som er sant: tallene er like for siste børsdag. Svar 07.12 kl. 08:45: rettet (`a8ec1795`) |
| GT4 | middels | «Appen følger 16.» øverst og «appen følger 15 nå, 16 etter neste henting» under tabellen | Åpent til gruppen har svart. Svar 07.12 kl. 08:45: rettet (`b6b01b99`) |
| GT5 | middels | En aksje som er tatt ut med kurser og følges på nytt, har siden med de gamle kursene og sier ikke at den venter | Åpent til gruppen har svart. Svar 07.12 kl. 08:45: rettet (`5167d934`) |
| AK1 | middels | Bildene i `docs/appen/` viser noe annet enn demoen, og tre tester som finnes for å feile da, holdes grønne av avtrykkene | Åpent til gruppen har svart. Spørsmål 25 er skrevet om og sier det rett ut. Svar 07.12 kl. 08:45: ja, det står slik til bildene tas til slutt |
| AK2 | middels | 8.34 flettes med forklaringslinja synlig fra start i demoen, som svaret 07.12 kl. 01:12 vil bort fra | Åpent til gruppen har svart. 8.35 er ført i `epics.md` og sprintstatusen som `backlog`. Svar 07.12 kl. 08:45: ja, 8.34 flettes før 8.35 |
| AK3 | lav | `docs/hjelp.md` sa «2 av 15 aksjer skilte seg ut tirsdag» om «Vis dagen» i demoen | Rettet: «2 av 14» |
| AK6 | lav | Epics nevnte ikke overskriften i Min liste | Rettet: én linje i «Oppfyller» og én i kontrollen |
| AK7 | lav | Spesifikasjonen sa at `har_kurs()` står i `hovedindeks.py`, at overskriften i Min liste uten «Alle» ikke endres, og at `antall_venter` og `mangler_kurs` sendes til malen; spørsmål 21–25 sto inne i delen om demoen | Rettet, og spørsmålene er flyttet. Kommentaren i `app.py` er rettet |
| AK8 | lav | `updated` i `docs/skjermene.md` og matrisen sto på 06.12 kl. 22:29 | Rettet: satt fra `date` |
| BL3 | lav | Rydding: listeuttrykket for grunnene, `antall_venter` ved subtraksjon, `sidens_siste(rader)` regnet flere ganger, `antall_ut` som ikke ble brukt, og kommentarer som beskrev det gamle | Rettet |
| TH2 | lav | Seks ting kunne endres uten at en test feilet | Rettet: `TestKantene`, seks tester |
| TH3 | lav | To testnavn sa det motsatte av innholdet, og et utledet tall var byttet med et fast | Rettet: `test_overskriften_teller_de_maalte_og_alle_teller_radene` og `test_aksjen_uten_kurser_telles_som_mangler_kurs`, og tallet utledes av radene. `test_med_alle_staar_begge_tallene` har navnet fra 8.23, og docstringen sier hva den nå prøver |
| AK4 | lav | «Allerede» tatt ut av `FULL_ANGRE` fra 8.33 | Åpent, trenger en bekreftelse. Svar 07.12 kl. 08:45: ja, det står |
| AK5 | lav | Teksten om full liste peker bare på «Dine egne aksjer» | Åpent, trenger en bekreftelse. Svar 07.12 kl. 08:45: teksten nevner også «Bytt ut» i Min liste (`8430d619`) |
| BL2 | lav | «Appen følger 15. 1 har ikke tall» kan leses som «15.1» | Åpent, trenger en bekreftelse. Svar 07.12 kl. 08:45: rettet med GT4, «Tabellen har 15 aksjer.» (`b6b01b99`) |
| BL4 | lav | «1 egne», entallsfeil fra før | Åpent, ikke rettet uten svar. Svar 07.12 kl. 08:45: rettet, «1 egen» (`fd529c7c`) |
| GT7 | lav | Nevneren i Min liste kan være mindre enn tallet på knappen | Åpent, trenger en bekreftelse |
| GT6 | lav | `?feil=` viser hvilken som helst tekst, fra før | Åpent: egen story |

**Etter gjennomgangen.** Testene for telleren kom først (`8df41071`): 2 av 4
feilet før rettingen, kjørt 07.12 kl. 03:19. Rettingen og ryddingen står i
`727b2059`. På det endelige innholdet, 07.12, før commitene: den nye fila, kl.
03:23–03:24, 83 bestått; de nære testfilene med `test_ruff.py`, kl.
03:24–03:33, 1999 bestått; `uv run pytest --dokumentene`, én hel gang, kl.
03:33–03:52, 3533 bestått og 7 hoppet over. Avtrykkene bak bildene er regnet
på nytt. `docs/skjermene.md` har 168 storyer, og matrisen «de 126 andre»,
med 8.35 i backlog.

## Etter svarene 07.12 kl. 08:45

Gruppen svarte 07.12 kl. 08:45 på de seks funnene på middels og på fire av
de lave, og rådet anbefalte alle forslagene. Svarene står ordrett i
`docs/ai-prompts/2026-12-07.md` og ved hvert spørsmål over. `origin/main`
(`947eaed5`, bare nye commits i dagsfila) ble flettet inn først (`8fcece6f`).

**Testene først** (`483bbb30`). `tests/test_aksjer_som_venter_8_34.py` fikk
klassen `TestSvarene0712` med 12 tester, og 13 forventede tekster i de eldre
testene i fila ble endret til den nye ordlyden. Mot koden før rettingene,
07.12 kl. 08:47–08:49: 95 tester, 28 feilet og 67 besto. Av de 12 nye feilet
11; den tolvte vokter at siste børsdag teller som før.

**Rettingene,** én commit per sak:

| Funn | Commit | Hva |
|---|---|---|
| GT2 | `35380a94` | `dato` til malen er tabellens siste dag (`sidens_siste`), ikke den eldste (`sidens_dato`), så overskriften og linja under på oversikten og overskriften i Min liste sier dagen tallene gjelder. To tester fra 8.0 i `test_app.py` låste den eldste dagen og følger |
| GT3 | `a8ec1795` | `_hovedindeks()` får aksjene og seriene tabellen viser (`poster_dagen`, `serier_dagen`), så «gikk bedre enn indeksen» og søylene gjelder lista den dagen med «Vis dagen». Uten «Vis dagen» er det lista i dag, som før |
| GT4, BL2 | `b6b01b99` | `maalte_aksjer()` skriver «Tabellen har A aksjer.», «1 aksje» i entall. `test_app.py`, `test_demo.py` og `test_demoproeven.py` følger |
| GT5 | `5167d934` | `aksje.html` har setningen øverst når aksjen venter, og ruten sender `venter_paa_henting` |
| AK5 | `8430d619` | `FULL` i `src/valg.py`. Fire eldre testfiler som siterer teksten, følger |
| BL4 | `fd529c7c` | `_egne.html`: «1 egen». `test_valg.py` følger |
| FR-101, FR-204 | `65e77473` | `prd.md` rettet der det står, med to linjer i `prd-endringslogg.md` |
| Avtrykkene | `1b962cdf` | Regnet på nytt i `tests/test_docker.py`, åtte verdier og 20 steder. Ingen bilder er tatt (svaret på AK1) |

`docs/hjelp.md` (levende) er rettet i hver commit som endret det hjelpen
sier. AK4 trengte ingen endring.

**Ordlyden på sidene etter rettingene:**

- Overskriften på oversikten: «N av M aksjer skilte seg ut <ukedagen for
  tabellens siste dag>», og linja under «Oslo Børs · <tabellens siste dag> ·
  M aksjer». I Min liste: «N av M i Min liste skilte seg ut <samme ukedag>».
- Forklaringslinja: «Tabellen har 16 aksjer. 2 har ikke tall fredag: 1
  venter på henting, 1 mangler kurs.» I demoen uten ønsker: «Tabellen har 15
  aksjer. 1 har ikke tall fredag: 1 mangler kurs.» Entall: «Tabellen har 1
  aksje.»
- Den vanlige aksjesiden, øverst, når aksjen er tatt ut med kurser og følges
  på nytt: «**Venter på henting**: <navn> følges på nytt, og siden viser
  kursene som ble hentet sist, til nye kommer ved neste henting, tidligst i
  kveld etter kl. 22.» Tiden er den statusen viser. I demoen: «**Venter på
  henting**: <navn> følges på nytt, og siden viser kursene som ble hentet
  sist, fordi demoen ikke henter nye.»
- Full liste: «Appen følger 18 aksjer, som er taket. Fjern en under «Dine
  egne aksjer», eller bytt ut en i Min liste, for å følge en annen.»
  `FULL_ANGRE` er ikke endret.
- «Dine egne aksjer»: «1 egen · appen følger 15 nå, 16 etter neste henting»
  og «1 egen · appen følger 16 av 18». «0 egne» og «2 egne» som før.

**Testene etter rettingene,** 07.12, én pytest om gangen. De nære
testfilene, 15 filer, kl. 09:22–09:30, på `79cba8be`, før avtrykkene var
regnet på nytt: 1240 bestått og 4 feilet, alle fire avtrykkene bak bildene i
`tests/test_docker.py`. Etter det, på `00648bc8`:
`tests/test_aksjer_som_venter_8_34.py`, kl. 09:53–09:56, 95 bestått; hele
`uv run pytest`, kl. 09:56–10:44, 7221 bestått og 24 hoppet over; `uv run
pytest --dokumentene`, kl. 10:44–11:14, 3545 bestått og 7 hoppet over. Dette
avsnittet er lagt til etter kjøringene, og er det eneste som er endret
siden.

**Det som følger av svarene og står til gruppen** (ingen av dem stopper
flettingen; hvert er bygget slik svaret eller forslaget sier):

1. **GT3: hvilken mengde?** Spørsmålet spurte «og hvilken?», og svaret sier
   bare at de to teller samme mengde. Bygget: lista den dagen, som tabellen
   og teksten om dagen alt bruker. *Forslag:* la det stå. Alternativet,
   lista i dag, krever at også tabellen med «Vis dagen» viser lista i dag,
   og det endrer story 2.11 og 10.13.
2. **GT5: ordlyden på setningen** er byggets. *Forslag:* la den stå, eller gi
   en annen ordlyd; setningen står ett sted i `aksje.html`.
3. **GT2 erstatter svar 5 i story 8.0** for overskriften og linja under:
   dagen var den eldste blant radene, så siden aldri så ferskere ut enn den
   er. Nå er det den nyeste, og raden som henger etter, viser datoen sin
   («siste kurs …») og telles som «mangler kurs». Tidspunktet i stripa
   («Oppdatert …») og «nye kurser fra …» bruker fortsatt det eldste.
   *Forslag:* la det stå; det er det svaret sier.
4. **GT7 og GT6** (lave) er ikke nevnt i svaret og står som før: GT7 til
   storyen om børsometeret, GT6 til en egen story.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22),
  og arbeidet skjer i en egen worktree.
- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes og stoppes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testene feiler før rettingen (40 av 54 i versjonen som lot seg samle; den siste lar seg ikke samle uten rettingen)
- [x] AK1–AK12 har hver minst én test, og testene består etter rettingen (73 av 73)
- [x] `docs/hjelp.md` sier hva siden viser, og hvordan tallene står
- [x] Avtrykkene i `tests/test_docker.py` er regnet på nytt (bildene tas til slutt, svaret 07.12 kl. 01:13)
- [x] `ruff check` og `ruff format --check` er grønne (`tests/test_ruff.py` besto)
- [x] `uv run pytest --dokumentene` er kjørt
- [x] Delingen er ført: demoen med 18 aksjer er flyttet til 8.35, og ringen til den nye omvisningen
- [x] Gjennomgangen med fire roller er tatt (07.12): 1 høy, 7 på middels og 13 lave; den høye er rettet
- [x] GT2, GT3, GT4, GT5, AK1 og AK2 (middels) er svart på av gruppen (regel 25): svaret 07.12 kl. 08:45, og GT2–GT5 er rettet
- [x] Svarene 07.12 kl. 08:45 er ført ved spørsmålene, og rettingene har tester som feilet før rettingen (28 av 95)
- [x] CI er grønn, og PR-en er flettet låst til head-en (`bdb68971`, 07.12 kl. 11:44)

## Flettet 07.12

PR #198 er squash-flettet i `bdb68971` mandag 07.12 kl. 11:44, låst til head-en `d188e29b` (main flettet inn i grenen), etter instruksjonene 06.12 kl. 22:14, 22:15 og 22:54 i `docs/ai-prompts/2026-12-06.md` og beskjedene og svarene 07.12 i `docs/ai-prompts/2026-12-07.md`, sist gruppens svar kl. 08:45 på de seks spørsmålene på middels. CI var grønn i alle fire jobbene (run 47801403209). En aksje som venter på henting, har en aksjeside og lenke på navnet. Overskriften på oversikten og i Min liste teller bare aksjene som ble målt tabellens siste dag, samme mengde som hovedindeksen, også med «Vis dagen», og en forklaringslinje («Tabellen har 16 aksjer. 2 har ikke tall fredag: …») står bare når tallene er ulike. «Aksjene» har ikke lenger et tall, og «Dine egne aksjer» sier «appen følger 15 nå, 16 etter neste henting» når lista endres ved hentingen. Gjennomgangen med fire roller hadde 1 høyt funn, 7 på middels og 13 lave: det høye og fem på middels er rettet, og AK1 og AK2 står etter gruppens svar. Ingen migrering. Bildene i `docs/appen/` er ikke tatt på nytt (gruppens svar 07.12 kl. 01:13 og 08:45), og de nye tekstene er prøvd gjennom testene, ikke sett i en nettleser. Demoen med 18 aksjer er story 8.35. Storyen ble bygget av egne byggeagenter etter spesifikasjonen.
