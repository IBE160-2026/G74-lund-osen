---
title: 'Story 8.34: en aksje som venter på henting, får en aksjeside, og tallene teller bare det som er målt'
type: 'feature'
created: '2026-12-06'
status: 'in-progress'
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
  15:10, som rådet anbefalte.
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

- **Overskriften** på oversikten er «N av M aksjer skilte seg ut <dag>», der M
  er aksjene i lista, uten dem som venter. **Linja under** er «Oslo Børs ·
  dato · M aksjer», og når noen venter: «… · M aksjer · K venter på henting».
  Uten aksjer som venter står ingenting om venting. Entall: «1 aksje».
- **Overskriften i Min liste med «Alle»** («N av M skilte seg ut …, X av dem i
  Min liste») og **«N av M aksjer ble vurdert.»** bruker samme M, så sidene
  ikke spriker (spørsmål 5).
- **«Aksjene M» og «Alle M»** over tabellen teller radene som før, også dem
  som venter (spørsmål 1). **Aksjene i lista uten kurser** telles i M som før
  (spørsmål 2).

### C. «Følger 18 nå, 14 etter neste henting»

- `_egne_regnet()` gir også `antall_naa`, aksjene i lista nå. `antall` er som
  før lista etter neste henting.
- **«Dine egne aksjer»:** er tallene ulike, står «N egne · appen følger X nå,
  Y etter neste henting». Er de like, står «N egne · appen følger X av 18» som
  før.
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
- **AK5** Overskriften og linja under teller bare aksjene i lista, og linja
  sier hvor mange som venter. «N av M aksjer ble vurdert.» og overskriften i
  Min liste med «Alle» bruker samme M.
- **AK6** Uten aksjer som venter, er overskriften og linja under som før, uten
  noe om venting.
- **AK7** Er lista nå og lista etter neste henting ulike, står «følger X nå, Y
  etter neste henting» både i «Dine egne aksjer» og i «Følg flere aksjer», med
  samme X og Y. Er de like, står «X av 18» som før.
- **AK8** Demoen: siden svarer 200 for en aksje som venter, sier at demoen
  ikke henter, og gir 404 for et ukjent symbol. Uten ønsker er oversikten og
  Min liste i demoen som før.
- **AK9** Siden skriver ingenting: ingen rad i `aksje`, `kurs`, `vurdering`
  eller `oenske` endres av å åpne den (AD-3, AD-10).

## Testene

`tests/test_aksjer_som_venter_8_34.py`, hver med en docstring som begynner
«Ville feilet hvis …». Hver test lager sin egen base under `tmp_path` (regel
22). Antallet som feilet før rettingen, føres under «Det som ble gjort».

## Det som ikke gjøres

- «Aksjene M» og «Alle M» endres ikke (spørsmål 1), og aksjene i lista uten
  kurser telles som før (spørsmål 2).
- Siden får ikke «Angre» (spørsmål 3).
- Ingen migrering, ingen ny tabell, ingen API-kall og ingen modell.
- «Angre alle» er en egen story (gruppens svar 05.12 kl. 21:55).

## Spørsmål til gruppen

1. **Gjelder tellingen også «Aksjene M» og «Alle M» over tabellen?** I dag
   teller de radene i tabellen, også dem som venter, og «Min liste N» teller
   på samme måte. Med seks som venter, står det da «18 aksjer · 6 venter på
   henting» øverst og «Aksjene 24» over en tabell med 24 rader. *Forslag:* la
   dem telle radene, som i dag. Tallet står rett over tabellen og stemmer med
   den, og båndet «Øvrige aksjer» sier «6 venter på henting». **Stopper den
   delen:** ikke endret før gruppen har svart.
2. **Teller en aksje i lista som er hentet uten kurser, som «målt»?** I dag
   telles den i M (beslutningen 14.10: M er alle aksjene i lista, også de uten
   kurser, og hver har en rad). Hovedindeksen teller bare aksjer med kurser i
   «N av M gikk bedre enn indeksen», så tallene kan sprike med én. *Forslag:*
   la M være aksjene i lista, som 14.10, så regelen er én: de som venter, er
   ikke i lista ennå, og alt i lista telles. Vil gruppen ha dem ut av M, kan
   linja under si «17 aksjer · 1 uten kurser · 6 venter på henting». **Stopper
   den delen:** ikke endret før gruppen har svart.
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

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22),
  og arbeidet skjer i en egen worktree.
- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes og stoppes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] Testene feiler før rettingen
- [ ] AK1–AK9 har hver minst én test, og testene består etter rettingen
- [ ] `docs/hjelp.md` sier hva siden viser, og hvordan tallene står
- [ ] Avtrykkene i `tests/test_docker.py` er regnet på nytt
- [ ] `ruff check` og `ruff format --check` er grønne
- [ ] `uv run pytest --dokumentene` er kjørt én gang
- [ ] Gjennomgangen med fire roller er tatt
- [ ] CI er grønn, og PR-en er flettet låst til head-en
