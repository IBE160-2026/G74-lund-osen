---
title: 'Story 2.20: lørdagsmålingen av de mest omsatte utenfor lista'
type: 'feature'
created: '2026-12-06'
status: 'in-progress'
route: 'dispatch'
baseline_commit: 'ec279406'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-13-maalingen-av-omsetning.md'
  - '{project-root}/.logs/marian-osen/905-2026-11-22-00-00-22-kveldsjobben-og-kallene-til-overs.md'
---

Skrevet 06.12 kl. 19:32 etter instruksjonen kl. 19:26 i
`docs/ai-prompts/2026-12-06.md` og gruppens svar 06.12 kl. 11:22.
Spesifikasjonen er første commit på grenen `story-2-20-loerdagsmaalingen`, som
står på `ec279406`. **Ingenting er bygget.** Spørsmålene nederst må gruppen
svare på først, og er svaret ikke kommet mandag 07.12 kl. 12:00, sies det fra,
så gruppen kan droppe storyen i tide. Storyen må være flettet senest tirsdag
08.12.

Av story 2.20 i `epics.md` bygges bare én del: lørdagsmålingen. Rådet anbefalte
å droppe hele 2.20 i v1, fordi den endrer kveldsjobben like før fristen.
Gruppen valgte lørdagsmålingen. Gruppen spurte også om søndag, og rådet svarte
at søndag gir de samme tallene som lørdag, fordi børsen er stengt begge dagene.
Målingen gjøres derfor én gang, på lørdag.

## Storyen

Som **bruker som vurderer å følge en aksje utenfor lista** vil jeg at
omsetningen for de mest omsatte av dem er høyst en uke gammel, så tallet jeg
ser før jeg velger, er ferskt.

## Det som er slått opp

Slått opp 06.12 på `ec279406`, før noe ble skrevet (regel 3).

1. **Målingen går alt i helgene.** `start/kveldshenting.ps1` kjører
   `uv run python src/fetch_prices.py --maal-omsetning` etter hentingen i hver
   kjøring, uten å se på ukedagen. Avgjørelsen 28.10 kl. 22:17 (b) under story
   2.13 i `epics.md` sier at jobben kjører målingen med alle kallene som er
   igjen den dagen i GMT, også på dager børsen er stengt, at hentingen og nye
   forsøk får kallene først, og at bonuskvoten aldri brukes. Loggen fra
   lørdag 05.12 ligger under `data/` og er ikke lest her.
2. **Rekkefølgen i dag** (`rekkefoelge()` i `src/omsetning.py`): kandidatene er
   kodene med typen «Common Stock» i lista over Oslo Børs (`LISTEFIL`), uten
   aksjene i appens liste for børsdagen. Først de som aldri er målt, i
   rekkefølgen i fila. Så de som er målt, eldste måling først, og ved lik dato
   plassen i fila (avgjørelsen kl. 22:17, c). Rekkefølgen ser ikke på
   omsetningen og ikke på ukedagen.
3. **Antall kall kommer fra `/api/user`, ikke fra en konstant.**
   `maal_omsetning()` leser `apiRequests`, `dailyRateLimit`, `extraLimit` og
   `apiRequestsDate` før første kall, regner `igjen = max(grense - brukt, 0)`
   og kutter planen med `plan[:igjen]`. Står datoen på en tidligere dag, er 0
   brukt i dag (regel 15). «De 20» en lørdag følger altså av at hentingen ikke
   har brukt noe den dagen, ikke av et tall i koden. `src/omsetning.py` bruker
   verken `TAK` eller `KVOTE` i dag.
4. **`src/valg.py`** har `TAK = 18`, `KVOTE = 20`, `INDEKSKALL = 1` og
   `KALL_PER_AKSJE = 1`. `kallene()` regner det som er igjen etter hentingen
   som `KVOTE` minus aksjene i lista og indekskallet. Med full liste er det
   `KVOTE - (TAK + INDEKSKALL)`, altså 1 kall på en børsdag. En dag uten
   henting er det `KVOTE`. Modulen importerer bare `kursdata` og `tallformat`
   av prosjektets egne moduler.
5. **Vaktene før og etter hvert kall** står i `maal_omsetning()`: den stopper
   når `extraLimit` er endret, når `apiRequestsDate` ikke er dagens dato i GMT
   etter et kall, når datoen i GMT skifter, og før et kall som ville blitt
   nummer `dailyRateLimit + 1`. Et kall som feiler med «HTTP 404», gir en rad
   med `feil`. En annen feil gir ingen rad, så aksjen måles først neste gang.
   Kallet er uansett brukt.
6. **Hentingen først.** Mangler en aksje i lista kursen for børsdagen, eller
   bare hovedindeksen, venter målingen med 0 kall til kl. 23:45 i Oslo. En
   lørdag er børsdagen fredagen (`innevaerende_boersdag`).
7. **Resultatet lagres** som én rad per måling i tabellen `omsetning`
   (`src/migrasjoner/0008_omsetning.sql`), med primærnøkkelen `(symbol,
   maalt)`, og svaret uendret i `data/raa/omsetning<n>-raa-<børsdag>.json`
   (`AD-6`). Ingen kurser går til `kurs`.
8. **Hvor tallet vises** (`src/ferdige_lister.py` og
   `src/templates/folg.html`): «Følg en aksje» viser medianen fra den siste
   målingen med «målt» og datoen. De ferdige listene per bransje, «De 15 mest
   omsatte» og merket «Utenfor målingen» bruker den samme siste målingen. For
   en aksje appen har kurser for, regnes medianen av kursene i stedet (8.11b).
   En aksje der den siste målingen har `feil`, står som ikke målt.
9. **Demoen.** `maal_omsetning()` begynner med `nekt_demobase()`, som stopper
   med kode 1 og 0 kall når basen er en demobase. Webserveren starter aldri
   målingen (kontrollen i 2.13).
10. **Jobben og koden.** `start/kveldshenting.ps1` flytter jobbens arbeidskopi
    til siste commit på `origin/main` fra før midnatt samme dag
    (`rev-list -1 --first-parent --before=$midnatt origin/main`), og kjører en
    ny versjon av skriptet selv hvis utsjekken endret det. Jobben i
    Oppgaveplanlegging (`start/legg-inn-kveldshentingen.ps1`) peker på
    skriptet i arbeidskopien, ikke på en bestemt commit.
11. **`docs/installasjon.md`** beskriver målingen og sier at de eldste måles
    på nytt først når alle er målt. Den er et levende dokument (regel 19).
12. **Funnene 21.11** (`.logs/marian-osen/905-…-kveldsjobben-og-kallene-til-overs.md`):
    alle de 280 utenfor lista har hatt en måling siden 2.13b, og utkastet
    foreslo at de 20 mest omsatte utenfor lista måles hver lørdag og resten
    som i dag. Loggen sa også fra om at en lørdag der hentingen bruker et
    kall, får færre enn 20 en måling den dagen.
13. **ECH3 i 2.12** (ønskene tas bare i bruk på selve børsdagen) gjelder de to
    delene som ikke bygges. Lørdagsmålingen rører ikke ønskene eller lista.

## Det som gjøres

Bare rekkefølgen i målingen endres, og bare på lørdager. Kommandoen, valget
`--maal-omsetning`, jobben, tabellen, råfilene, vaktene mot kvoten og sidene i
appen er som før. Ingen migrasjon.

- **Hvilke aksjer.** En lørdag (datoen i Oslo når målingen starter) deles
  kandidatene fra punkt 2 i to. **Gruppa** er de `KVOTE` kandidatene med
  høyest median i sin siste rad i `omsetning`. Tallet leses fra `KVOTE` i
  `src/valg.py` og står ikke som et eget tall i `src/omsetning.py`. En
  kandidat uten rad i `omsetning`, eller der den siste raden har `feil`, er
  ikke i gruppa. Ved lik median avgjør plassen i lista over Oslo Børs.
  Aksjene i appens liste er aldri kandidater, som før.
- **Rekkefølgen en lørdag.** Først de i gruppa som ikke alt har en rad fra
  samme dato i Oslo, med høyest median først. Så resten som i dag: de som
  aldri er målt, og så eldste måling først. De i gruppa som alt er målt i
  dag, havner da sist, fordi målingen deres er nyest. En ny kjøring samme
  lørdag måler dermed ikke de samme på nytt.
- **De andre dagene** er rekkefølgen den fra punkt 2, uendret. Søndag måles
  de eldste først, og de fra lørdag er da de nyeste.
- **`--med-bonuskvoten`** (2.13b) er uendret, også på en lørdag.
- **Hvor mange kall.** Som før: det `/api/user` sier er igjen av dagens i GMT,
  aldri flere. En lørdag der fredagens henting er ferdig, er det `KVOTE`
  kall, og hele gruppa måles i første kjøring. Har nye forsøk for fredagen
  brukt kall, er det færre igjen: `KVOTE - (TAK + INDEKSKALL)` når de har
  hentet en full liste og indeksen. Da måles de øverste i gruppa så langt
  kallene rekker. Vaktene i punkt 5 står:
  kall nummer `dailyRateLimit + 1` gjøres aldri, og bonuskvoten brukes aldri.
- **Hentingen og de nye forsøkene først,** som før (punkt 6). Mangler en kurs
  for fredagen, venter målingen til kl. 23:45, også en lørdag.
- **Loggen.** En lørdag skriver målingen én linje til før den vanlige
  «Måler omsetningen for …»: hvor mange som er i gruppa, hvor mange av dem
  som måles i denne kjøringen, og hvor mange som alt er målt i dag. Linja har
  ingen medianer, kurser eller volumer (regel 16).
- **Når et kall feiler, eller kvoten er brukt:** som før (punkt 5). En annen
  feil enn 404 gir ingen rad, så aksjen er fortsatt først i en ny kjøring
  samme lørdag, hvis det er kall igjen. Etter 404 har den siste raden `feil`,
  og aksjen er ikke lenger i gruppa. Er kvoten brukt, gjøres 0 kall.
- **En lørdag jobben ikke kjører,** eller ikke rekker hele gruppa: det tas
  ikke igjen. Søndag går som før, og gruppa måles neste lørdag (spørsmål 1).
- **Hvor resultatet lagres og vises:** som før, i `omsetning` og i råfila
  (punkt 7), og på sidene i punkt 8, med «målt» og datoen. Ingen mal endres.
- **Det dette koster resten:** lørdagens kall går til gruppa og ikke til de
  eldste, så runden over de andre utenfor lista tar lengre tid enn i dag.
- **`docs/installasjon.md`** får setningen om lørdagen (regel 19). README-en
  og `docs/hjelp.md` leses ved byggingen og rettes hvis de sier noe annet.

### Akseptkriteriene

- **AK1** En lørdag, med alle målt og `KVOTE` kall igjen, måles de `KVOTE`
  kandidatene med høyest median i sin siste rad, med høyest først.
  *Ville feilet hvis* lørdagen fortsatt målte de eldste først, eller gruppa
  ble valgt etter en eldre rad enn den siste.
- **AK2** Antallet i gruppa følger `KVOTE` i `src/valg.py`: settes den til et
  annet tall i testen, endres gruppa med den. *Ville feilet hvis* tallet 20
  sto fast i `src/omsetning.py`.
- **AK3** Med færre kall igjen enn gruppa er stor, måles de øverste i gruppa,
  og antall kall er aldri over det `/api/user` sier er igjen. Er alt brukt,
  gjøres 0 kall. *Ville feilet hvis* lørdagen gjorde et kall til, eller et
  kall gikk fra bonuskvoten.
- **AK4** En aksje i appens liste er aldri i gruppa, selv med høyest median.
  En kandidat uten rad, eller med `feil` i den siste raden, er ikke i gruppa,
  men måles som før i resten. *Ville feilet hvis* en aksje i lista ble målt,
  eller en rad med `feil` ble regnet som 0 og rangert.
- **AK5** Lik median: plassen i lista over Oslo Børs avgjør, likt i hver
  kjøring. *Ville feilet hvis* rekkefølgen fulgte rekkefølgen radene kom i
  fra basen.
- **AK6** En ny kjøring samme lørdag måler ikke en i gruppa som alt har en
  rad fra i dag. Er det kall igjen, går de til dem i gruppa som mangler en
  rad fra i dag, og så til de eldste. *Ville feilet hvis* de samme ble målt
  to ganger samme lørdag.
- **AK7** Et kall som feiler uten 404, gir ingen rad, aksjen er først igjen i
  neste kjøring, og de neste i gruppa måles likevel. *Ville feilet hvis* én
  feil stoppet resten av gruppa.
- **AK8** Fredag, søndag og en børsdag gir samme rekkefølge som `rekkefoelge()`
  gir i dag, og testene for 2.13 og 2.13b består uendret. `--med-bonuskvoten`
  en lørdag måler som før. *Ville feilet hvis* endringen slo inn en annen
  dag, eller endret 2.13b.
- **AK9** Mangler en aksje i lista kursen for fredagen, venter målingen en
  lørdag med 0 kall til kl. 23:45. *Ville feilet hvis* lørdagsmålingen tok
  kall før de nye forsøkene.
- **AK10** Med en demobase stopper målingen med 0 kall, også en lørdag, og
  ingen kode under webserveren kaller målingen. *Ville feilet hvis* demoen
  kunne hente.
- **AK11** Loggen en lørdag har linja om gruppa, med antallene, og ingen linje
  har en median, en kurs eller et volum. De andre dagene finnes ikke linja.
  *Ville feilet hvis* gruppen ikke kunne se i loggen at lørdagsmålingen gikk,
  eller et tall fra kilden sto i utskriften.

## Testene

En ny testfil for 2.20 under `tests/`, hver test med en docstring som begynner
«Ville feilet hvis …». Alle svar fra EODHD og `/api/user` er falske (`AD-8`),
klokka gis inn, og hver test lager sin egen base under `tmp_path` (regel 22).
Testene skrives først og skal feile før rettingen. Antallet føres her ved
byggingen.

## Slik ser gruppen at den gikk

Første ekte lørdagsmåling blir **lørdag 12.12**, den siste lørdagen før
innleveringen. **Den er ikke prøvd på ekte før da:** testene bruker falske
svar, og ingen kall gjøres fra byggingen.

1. **Loggen.** `data/logg/kveldshenting-2026-12-12.log` i hovedkopien, etter
   kjøringen kl. 22:15. Etter linja «uv run python src/fetch_prices.py
   --maal-omsetning» skal det stå en linje om lørdagen og gruppa, så «Måler
   omsetningen for …», én linje per aksje, «API-kall brukt: …», «Kvoten
   etter: …» og «Målingen avsluttet med kode 0.». Ordlyden i den nye linja
   føres her når den er bygget. Kjøringene kl. 22:45, 23:15 og 23:45 skal si
   at ingen kall er igjen.
2. **Kvoten.** `/api/user` (gratis) skal vise at ingen kall er over dagens
   grense, og `extraLimit` som før kjøringen.
3. **Appen.** «Følg en aksje», sortert «Mest omsatt først»: de øverste som
   ikke er i lista, skal stå med «målt» og datoen 12.12.
4. **Går det galt:** står «STOPP», eller mangler linja, er rekkefølgen de
   andre dagene uendret. Rettingen er å flette en revert på main før midnatt.
   Da går jobben neste kveld med den gamle rekkefølgen.

## Hva gruppen må gjøre for å ta den i bruk

- **Flette PR-en til main senest tirsdag 08.12.** Jobben bruker commiten
  `origin/main` hadde ved midnatt, så det som er flettet før midnatt en dag,
  går fra kvelden etter. Det som er flettet før midnatt fredag 11.12, går
  lørdag 12.12.
- **Oppgaven i Oppgaveplanlegging endres ikke,** og `start/kveldshenting.ps1`
  endres ikke. Endringen er bare kode i `src/omsetning.py`, som jobben sjekker
  ut selv.
- **Ingen migrasjon,** så basen og databasekopiene røres ikke av flettingen.
- Lese loggen søndag 13.12 (punktene over).

## Det som ikke gjøres

- **«Hele året per kall»:** målingen henter tre måneder som før, og kursene
  fra den lagres ikke. Står igjen under FR-416 som «senere».
- **Hentingen samme kveld av en aksje som følges i helgen:** bygges ikke.
  Ønskene tas i bruk på børsdagen som før (ECH3 i 2.12). Står igjen under
  FR-416 som «senere».
- Ingen måling søndag av gruppa (svaret kl. 11:22).
- Ingen endring i `start/kveldshenting.ps1`, i jobben på maskinen, i
  `--med-bonuskvoten`, i vaktene mot kvoten eller i hvor mange kall som brukes.
- Ingen ny tabell, ingen migrasjon og ingen endring i malene eller i hvordan
  sidene leser `omsetning`.
- Ingen ekte kall og ingen prøvekjøring mot EODHD fra byggingen.
- Ukas § i `malinger.md` (svaret 28.10 kl. 23:36, g) endres ikke av storyen.

## Spørsmål til gruppen

Spørsmål 1 og 2 stopper byggingen. 3 og 4 bygges etter forslaget hvis gruppen
ikke sier noe annet.

1. **En lørdag jobben ikke kjører, eller ikke rekker hele gruppa: skal det tas
   igjen søndag?** *Stopper byggingen.* *Forslag:* nei, bare lørdag, slik
   svaret kl. 11:22 sier. Da er koden én gren på ukedagen. Følgen: går ikke
   jobben lørdag 12.12, finnes det ingen lørdagsmåling før innleveringen, og
   gruppa er da så gammel som den var. Alternativet: søndag måler de i gruppa
   som ikke har en rad fra lørdag eller søndag. Går alt som det skal lørdag,
   gjør søndag da det samme som i dag. Det gir en vei til som heller ikke er
   prøvd på ekte.
2. **Hva skal PRD-en si?** *Stopper flettingen, ikke kodingen.* FR-413 sier i
   dag at aksjene med den eldste målingen måles etter dem som aldri er målt,
   og FR-416 står som «senere» med lørdagsmålingen i teksten. *Forslag:* ved
   byggingen får FR-413 én setning om lørdagen, FR-416 får én setning om at
   lørdagsmålingen er bygget i 2.20 og resten er senere, statusen for FR-416
   står som «senere», og begge føres i `prd-endringslogg.md`. Alternativet:
   `prd.md` står urørt, og bare endringsloggen og `epics.md` sier det. Da
   sier FR-413 noe koden ikke gjør på lørdager. `prd.md` er ikke rørt nå.
3. **Er gruppa `KVOTE` aksjer, altså 20?** *Stopper ikke.* *Forslag:* ja.
   Story 2.20 sa «de 20 mest omsatte», og med `KVOTE` rekker en lørdag uten
   nye forsøk hele gruppa i én kjøring. En større gruppe ville aldri blitt
   målt ferdig på én lørdag.
4. **MULTI og SCOIN** kan aldri følges (`UTE` i `src/ferdige_lister.py`), men
   er kandidater i målingen i dag. *Stopper ikke.* *Forslag:* ingen unntak:
   gruppa velges av de samme kandidatene som målingen bruker ellers. Følgen:
   er en av dem blant de mest omsatte, går ett av lørdagens kall til en aksje
   ingen kan følge. Om de er det, er ikke slått opp, fordi tallene står i
   basen.

## Grenser

Ingen API-kall utover kvotesjekken (regel 6 og 15), og ingen modell. Bygges i
en egen worktree, og `data/db/ose.db`, jobben på maskinen og databasekopiene
røres ikke (regel 22). `data/` og `.env` committes aldri (regel 10), og ingen
rå enkeltverdier fra kildene står i sporede filer (regel 16).
