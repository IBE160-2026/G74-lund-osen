---
title: 'Story 2.20: lørdagsmålingen av de mest omsatte utenfor lista'
type: 'feature'
created: '2026-12-06'
status: 'done'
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

*Rettet 2026-12-06 etter gruppens svar kl. 20:40:* spørsmålene nederst er
besvart, og svarene står ved hvert spørsmål. Søndag er reserve: søndag måles
gruppa bare hvis lørdagsmålingen ikke ble fullført. Rådet anbefalte det, og
forslaget i spesifikasjonen var nei. Søndag gir de samme tallene som lørdag, så
ingen kall går til spille, og gruppen får to sjanser før innleveringen.
«Det som gjøres», akseptkriteriene, «Slik ser gruppen at den gikk» og «Det som
ikke gjøres» er skrevet om etter svaret. Innleveringsfristen er tirsdag 15.12,
som `docs/innlevering.md` sier, så første ekte lørdagsmåling, lørdag 12.12, er
tre dager før.

*Rettet 2026-12-06 etter gjennomgangen (L9):* første avsnitt sier «Ingenting
er bygget.». Det gjaldt da spesifikasjonen ble skrevet kl. 19:32.
Lørdagsmålingen er bygget på grenen etter svarene kl. 20:40, PR #196 står som
utkast, og statusen i frontmatteren er `in-review`. Gjennomgangen med fire
roller står i tabellen før spørsmålene.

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

Bare rekkefølgen i målingen endres, og bare lørdag og søndag. Kommandoen,
valget `--maal-omsetning`, jobben, tabellen, råfilene, vaktene mot kvoten og
sidene i appen er som før. Ingen migrasjon.

- **Helgen** er lørdag og søndag etter datoen i Oslo når målingen starter.
  Helgen begynner lørdag kl. 00:00 i Oslo. En rad i `omsetning` er **fra
  helgen** når `maalt` er på eller etter det tidspunktet, og **fra før
  helgen** ellers.
- **Hvilke aksjer.** Lørdag og søndag deles kandidatene fra punkt 2 i to.
  **Gruppa** er de `KVOTE` kandidatene med høyest median i sin siste rad fra
  før helgen. Tallet leses fra `KVOTE` i `src/valg.py` og står ikke som et
  eget tall i `src/omsetning.py`. En kandidat uten rad fra før helgen, eller
  der den siste raden fra før helgen har `feil`, og da ingen median, er ikke
  i gruppa. Ved lik median avgjør plassen i lista over Oslo Børs. Aksjene i
  appens liste er aldri kandidater, som før.
- **Gruppa er den samme lørdag og søndag,** fordi den bare velges av radene
  fra før helgen. Radene lørdagens og søndagens målinger skriver, er fra
  helgen og er aldri med i valget, så en ny median fra lørdag kan ikke bytte
  ut noen i gruppa. Gruppa lagres ikke noe sted: den regnes ut på nytt i hver
  kjøring, av de samme radene.
- **Lørdagsmålingen er fullført** når hver aksje i gruppa har en rad i
  `omsetning` fra helgen. En rad med `feil` teller: kallet er gjort, og
  kilden har svart at tickeren ikke finnes (404), eller radene kunne ikke
  regnes ut. Et kall som feilet på en annen måte, gir ingen rad (punkt 5), så
  den aksjen **mangler**, og målingen er ikke fullført. Koden ser altså bare
  på radene i `omsetning`, og trenger ingen egen markering av at lørdagen
  gikk.
- **Rekkefølgen lørdag og søndag.** Først de i gruppa som mangler en rad fra
  helgen, med høyest median først. Så resten som i dag: de som aldri er målt,
  og så eldste måling først. De i gruppa som alt er målt i helgen, står da
  sist, fordi målingen deres er nyest. En ny kjøring samme lørdag måler
  dermed ikke de samme på nytt.
- **Søndag som reserve** (svar 1). Ble lørdagsmålingen fullført, mangler
  ingen, og søndag måles de eldste først, som i dag. Gikk ikke jobben lørdag,
  mangler hele gruppa, og søndag måles den først. Gikk lørdagen delvis, måles
  søndag bare de i gruppa som mangler en rad fra lørdag eller søndag, og så
  resten som i dag. Det er samme kode som lørdag, ikke en egen vei.
- **Mandag til fredag** er rekkefølgen den fra punkt 2, uendret.
- **`--med-bonuskvoten`** (2.13b) er uendret, også lørdag og søndag.
- **Hvor mange kall.** Som før: det `/api/user` sier er igjen av dagens i GMT,
  aldri flere. En lørdag der fredagens henting er ferdig, er det `KVOTE`
  kall, og hele gruppa måles i første kjøring. Har nye forsøk for fredagen
  brukt kall, er det færre igjen: `KVOTE - (TAK + INDEKSKALL)` når de har
  hentet en full liste og indeksen. Da måles de øverste i gruppa så langt
  kallene rekker, og resten av gruppa mangler til en ny kjøring eller til
  søndag, som har sin egen dagskvote. Vaktene i punkt 5 står:
  kall nummer `dailyRateLimit + 1` gjøres aldri, og bonuskvoten brukes aldri.
- **Hentingen og de nye forsøkene først,** som før (punkt 6). Mangler en kurs
  for fredagen, venter målingen til kl. 23:45, også lørdag og søndag.
- **Loggen.** Lørdag og søndag skriver målingen én linje til, etter at
  kvoten er lest og før «Måler omsetningen for …» eller «Ingen kall igjen …»:
  hvor mange som er i gruppa, hvor mange av dem som alt er målt i helgen, og
  hvor mange som måles i denne kjøringen. Linja har ingen medianer, kurser
  eller volumer (regel 16). Ordlyden, med `<g>`, `<m>`, `<k>` og `<v>` som
  antall:
  - lørdag: «Lørdagsmålingen: `<g>` aksjer i gruppa, `<m>` er alt målt i
    helgen, og `<k>` måles i denne kjøringen.»
  - søndag begynner linja med «Søndag som reserve for lørdagsmålingen:», og
    resten er likt.
  - Mangler ingen, slutter linja med « Alle i gruppa er målt i helgen.».
    Mangler det flere enn kjøringen rekker, slutter den med « `<v>` venter
    på en ny kjøring.».
  - Har ingen kandidat en median fra før helgen, er gruppa tom, og linja er
    «Lørdagsmålingen: ingen aksje utenfor lista har en måling med omsetning
    fra før helgen, så gruppa er tom.» (søndag med søndagens begynnelse).
  Linja skrives ikke når målingen venter på hentingen, og ikke med
  `--med-bonuskvoten`.
- **Når et kall feiler, eller kvoten er brukt:** som før (punkt 5). En annen
  feil enn 404 gir ingen rad, så aksjen mangler fortsatt og står først i en
  ny kjøring samme helg, hvis det er kall igjen. Feiler den hver gang, går
  ett kall per kjøring til den, og de neste i gruppa måles likevel. Etter 404
  har aksjen en rad med `feil` fra helgen: den regnes som målt i helgen, og
  neste helg er den ikke i gruppa. Er kvoten brukt, gjøres 0 kall.
- **En lørdag jobben ikke kjører,** eller ikke rekker hele gruppa: de som
  mangler, måles søndag (svar 1). Går heller ikke søndag, tas det ikke igjen
  mandag, og gruppa måles neste lørdag.
- **Hvor resultatet lagres og vises:** som før, i `omsetning` og i råfila
  (punkt 7), og på sidene i punkt 8, med «målt» og datoen. Ingen mal endres.
- **Det dette koster resten:** lørdagens kall går til gruppa og ikke til de
  eldste, så runden over de andre utenfor lista tar lengre tid enn i dag. En
  søndag etter en lørdag som ikke ble fullført, går også søndagens kall til
  gruppa først.
- **`docs/installasjon.md`** får setningen om lørdagen (regel 19). README-en
  og `docs/hjelp.md` leses ved byggingen og rettes hvis de sier noe annet.

### Akseptkriteriene

*Rettet 2026-12-06 etter svaret kl. 20:40:* AK1, AK4, AK6, AK7, AK8, AK9 og
AK11 er skrevet om for helgen, og AK12 til AK15 er nye.

- **AK1** En lørdag, med alle målt og `KVOTE` kall igjen, måles de `KVOTE`
  kandidatene med høyest median i sin siste rad fra før helgen, med høyest
  først. *Ville feilet hvis* lørdagen fortsatt målte de eldste først, eller
  gruppa ble valgt etter en eldre rad enn den siste fra før helgen.
- **AK2** Antallet i gruppa følger `KVOTE` i `src/valg.py`: settes den til et
  annet tall i testen, endres gruppa med den. *Ville feilet hvis* tallet 20
  sto fast i `src/omsetning.py`.
- **AK3** Med færre kall igjen enn gruppa er stor, måles de øverste i gruppa,
  og antall kall er aldri over det `/api/user` sier er igjen. Er alt brukt,
  gjøres 0 kall. *Ville feilet hvis* lørdagen gjorde et kall til, eller et
  kall gikk fra bonuskvoten.
- **AK4** En aksje i appens liste er aldri i gruppa, selv med høyest median.
  En kandidat uten rad fra før helgen, eller med `feil` i den siste raden fra
  før helgen, er ikke i gruppa, men måles som før i resten. *Ville feilet
  hvis* en aksje i lista ble målt, eller en rad med `feil` ble regnet som 0
  og rangert.
- **AK5** Lik median: plassen i lista over Oslo Børs avgjør, likt i hver
  kjøring. *Ville feilet hvis* rekkefølgen fulgte rekkefølgen radene kom i
  fra basen.
- **AK6** En ny kjøring samme lørdag måler ikke en i gruppa som alt har en
  rad fra helgen. Er det kall igjen, går de til dem i gruppa som mangler, og
  så til de eldste. *Ville feilet hvis* de samme ble målt to ganger samme
  lørdag.
- **AK7** Et kall som feiler uten 404, gir ingen rad, aksjen er først igjen i
  neste kjøring, og de neste i gruppa måles likevel. Et kall som feiler med
  404, gir en rad med `feil`, og aksjen måles ikke på nytt i helgen. *Ville
  feilet hvis* én feil stoppet resten av gruppa, eller en ticker som ikke
  finnes, fikk et kall i hver kjøring.
- **AK8** Mandag til fredag gir samme rekkefølge som `rekkefoelge()` gir i
  dag, og testene for 2.13 og 2.13b består uendret, med ett unntak (under).
  `--med-bonuskvoten` en lørdag og en søndag måler som før. *Ville feilet
  hvis* endringen slo inn på en ukedag, eller endret 2.13b.
  *Rettet 2026-12-06 ved byggingen:* her sto at testene for 2.13 består
  uendret. Én av dem gjør det ikke:
  `test_vinduet_staar_ved_hvert_tall` i `tests/test_omsetning.py` måler en
  lørdag med ett kall, der fire kandidater er målt tidligere i uka og to
  aldri er målt, og ventet raden for den første som aldri var målt. Etter
  «Rekkefølgen lørdag og søndag» over kommer gruppa før dem som aldri er
  målt, så raden er nå for den første i gruppa. Testen ser på vinduet, som
  er uendret, og bare symbolet i den ventede raden er byttet. De 51 andre
  testene i fila og de 24 for 2.13b er ikke rørt. Om de som aldri er målt,
  heller skal komme før gruppa også i helgen, er spørsmål 5 nederst.
- **AK9** Mangler en aksje i lista kursen for fredagen, venter målingen
  lørdag og søndag med 0 kall til kl. 23:45. *Ville feilet hvis*
  lørdagsmålingen tok kall før de nye forsøkene.
- **AK10** Med en demobase stopper målingen med 0 kall, også en lørdag, og
  ingen kode under webserveren kaller målingen. *Ville feilet hvis* demoen
  kunne hente.
- **AK11** Loggen lørdag og søndag har linja om gruppa, med antallene, og
  ingen linje har en median, en kurs eller et volum. Mandag til fredag finnes
  ikke linja. *Ville feilet hvis* gruppen ikke kunne se i loggen at
  lørdagsmålingen gikk, eller et tall fra kilden sto i utskriften.
- **AK12** En søndag etter en lørdag som ble fullført, måler ingen i gruppa:
  kallene går til de eldste, som i dag, og linja sier at alle i gruppa er
  målt i helgen. *Ville feilet hvis* søndag målte gruppa en gang til.
- **AK13** En søndag etter en lørdag jobben ikke gikk, måler hele gruppa
  først, med høyest median først. *Ville feilet hvis* reserven ikke fantes.
- **AK14** En søndag etter en lørdag som gikk delvis, måler først bare de i
  gruppa som mangler en rad fra helgen, og så de eldste. En ny kjøring samme
  søndag måler ikke de samme på nytt. *Ville feilet hvis* søndag målte hele
  gruppa på nytt, eller hoppet over dem som manglet.
- **AK15** Gruppa er den samme søndag som lørdag, også når lørdagens målinger
  ga andre medianer: en kandidat som fikk høy median lørdag, kommer ikke inn
  i gruppa søndag, og en i gruppa som fikk lav median lørdag, regnes fortsatt
  som målt. *Ville feilet hvis* gruppa ble valgt av den siste raden, og ikke
  av den siste fra før helgen.

## Testene

En ny testfil for 2.20 under `tests/`, hver test med en docstring som begynner
«Ville feilet hvis …». Alle svar fra EODHD og `/api/user` er falske (`AD-8`),
klokka gis inn, og hver test lager sin egen base under `tmp_path` (regel 22).
Testene skrives først og skal feile før rettingen. Antallet føres her ved
byggingen.

*Ført 2026-12-06 ved byggingen:* testene står i
`tests/test_loerdagsmaalingen_2_20.py`, og er 36 når parametrene telles.
**Før rettingen feilet 28 av de 36** (kjørt 06.12 kl. 20:48–20:51: «28 failed,
8 passed»). De 8 som besto, vokter det som skal være uendret: fredag og
mandag, `--med-bonuskvoten` lørdag og søndag, at målingen venter på
hentingen i helgen, demoen lørdag og søndag, og at `valg.py` ikke importerer
målingen. Etter rettingen består alle 36. Av de 76 testene for 2.13 og 2.13b
består 75 uendret, og én har fått et annet symbol i den ventede raden (AK8).
Ingen test gjør nettverkskall: `/api/user` og kursene er klassen `Kvote` fra
`tests/test_omsetning.py`, som teller som EODHD.

*Lagt til 2026-12-06 etter gjennomgangen (L6 og L7):* to tester til, så fila
har 38: ukedagen er datoen i Oslo når målingen starter, og neste helg er
radene fra forrige helg fra før helgen. De er skrevet etter rettingen og har
derfor ikke feilet før den.

## Slik ser gruppen at den gikk

Første ekte lørdagsmåling blir **lørdag 12.12**, den siste lørdagen før
innleveringen tirsdag 15.12, tre dager før. **Søndag 13.12 er reserven.**
**Ingen av dem er prøvd på ekte før da:** testene bruker falske svar, og ingen
kall gjøres fra byggingen.

1. **Loggen lørdag.** `data/logg/kveldshenting-2026-12-12.log` i hovedkopien,
   etter kjøringen kl. 22:15. Etter linja «uv run python src/fetch_prices.py
   --maal-omsetning» skal det stå «Lørdagsmålingen: 20 aksjer i gruppa, 0 er
   alt målt i helgen, og 20 måles i denne kjøringen.», så «Måler omsetningen
   for …», én linje per aksje, «API-kall brukt: …», «Kvoten etter: …» og
   «Målingen avsluttet med kode 0.». Kjøringene kl. 22:45, 23:15 og 23:45
   skal si «Lørdagsmålingen: 20 aksjer i gruppa, 20 er alt målt i helgen, og
   0 måles i denne kjøringen. Alle i gruppa er målt i helgen.» og at ingen
   kall er igjen. Har nye forsøk for fredagen brukt kall, er tallene lavere,
   og linja slutter med hvor mange som venter.
2. **Loggen søndag.** `data/logg/kveldshenting-2026-12-13.log`. Ble lørdagen
   fullført, står «Søndag som reserve for lørdagsmålingen: 20 aksjer i
   gruppa, 20 er alt målt i helgen, og 0 måles i denne kjøringen. Alle i
   gruppa er målt i helgen.», og målingen går så som en vanlig søndag. Gikk
   ikke lørdagen, eller bare delvis, sier linja hvor mange som måles søndag,
   og kjøringene etter skal si at alle i gruppa er målt i helgen.
3. **Kvoten.** `/api/user` (gratis) skal vise at ingen kall er over dagens
   grense, og `extraLimit` som før kjøringen.
4. **Appen.** «Følg en aksje», sortert «Mest omsatt først»: de øverste som
   ikke er i lista, skal stå med «målt» og datoen 12.12, eller 13.12 for dem
   som ble målt søndag.
5. **Går det galt:** står «STOPP», eller mangler linja, er rekkefølgen
   mandag til fredag uendret. Rettingen er å flette en revert på main før
   midnatt. Da går jobben neste kveld med den gamle rekkefølgen. En revert
   flettet før midnatt lørdag 12.12 tar også bort reserven søndag.

## Hva gruppen må gjøre for å ta den i bruk

- **Flette PR-en til main senest tirsdag 08.12.** Jobben bruker commiten
  `origin/main` hadde ved midnatt, så det som er flettet før midnatt en dag,
  går fra kvelden etter. Det som er flettet før midnatt fredag 11.12, går
  lørdag 12.12.
- **Oppgaven i Oppgaveplanlegging endres ikke,** og `start/kveldshenting.ps1`
  endres ikke. Endringen er bare kode i `src/omsetning.py`, som jobben sjekker
  ut selv.
- **Ingen migrasjon,** så basen og databasekopiene røres ikke av flettingen.
- Lese loggen søndag 13.12 for lørdagen, og mandag 14.12 for søndagen
  (punktene over).

## Det som ikke gjøres

- **«Hele året per kall»:** målingen henter tre måneder som før, og kursene
  fra den lagres ikke. Står igjen under FR-416 som «senere».
- **Hentingen samme kveld av en aksje som følges i helgen:** bygges ikke.
  Ønskene tas i bruk på børsdagen som før (ECH3 i 2.12). Står igjen under
  FR-416 som «senere».
- Ingen måling av gruppa søndag når lørdagsmålingen ble fullført (svaret kl.
  20:40). *Rettet 2026-12-06:* her sto «Ingen måling søndag av gruppa (svaret
  kl. 11:22)».
- Ingen måling av gruppa mandag til fredag, heller ikke når både lørdag og
  søndag falt ut.
- Ingen endring i `start/kveldshenting.ps1`, i jobben på maskinen, i
  `--med-bonuskvoten`, i vaktene mot kvoten eller i hvor mange kall som brukes.
- Ingen ny tabell, ingen migrasjon og ingen endring i malene eller i hvordan
  sidene leser `omsetning`.
- Ingen ekte kall og ingen prøvekjøring mot EODHD fra byggingen.
- Ukas § i `malinger.md` (svaret 28.10 kl. 23:36, g) endres ikke av storyen.

## Gjennomgangen med fire roller (06.12)

Tatt 06.12 av en egen leser, bare lesing, på head-en `4e92f836`: 0 høye, 2 på
middels og 10 lave. Leseren fant at kvoten er trygg: den nye koden flytter
bare dem i gruppa som mangler, fremst i planen, og alt som bestemmer antall
kall, står etter og er urørt.

| Id | Grad | Hva | Utfall |
|---|---|---|---|
| M1 | middels | CI hadde aldri kjørt på `4e92f836`, fordi PR-en var i konflikt med main (`sprint-status.yaml` og `epics.md`). `tests/test_fetch_prices.py` og `tests/test_docker.py` var kjørt verken lokalt eller i CI. | Rettet: main er flettet inn på nytt (`fa89e5de`), og de to filene kjøres lokalt. |
| M2 | middels | `prd-sporing.md` fulgte ikke `prd.md` for FR-413. | Rettet: raden for FR-413 har 2.13 og 2.20 og den nye testfila. FR-416 står som «senere». Ført i endringsloggen. |
| L1 | lav | Den endrede testen for 2.13 følger av gruppens svar: «gruppa først» går i helgen foran «de som aldri er målt, først» (avgjørelsen 28.10 kl. 22:17, c). En aksje som aldri er målt, kan vente til søndag eller mandag. | Sto åpent til gruppen hadde svart (regel 25): spørsmål 5, som en bekreftelse. Svar 06.12 kl. 22:57 (gruppens svar, rådet anbefalte det): la det stå som bygget. Funnet står som lavt. Ikke bygget om. |
| L2 | lav | Spørsmål 5 sa at ingen i dag er uten måling, som bygger på loggen fra 21.11. | Rettet: «per 21.11», og at det ikke er slått opp nå. |
| L3 | lav | Den nye koden kan gi `TypeError` før første kall, og en ugyldig `maalt` i en eldre rad stopper hele helgemålingen, begge med 0 kall. | Står: skjemaet gjør det usannsynlig. Spørsmål 6. |
| L4 | lav | En aksje i gruppa som feiler uten 404, tar første kall i hver kjøring i helgen. | Står, som spesifikasjonen sier. |
| L5 | lav | En aksje med `feil` i den siste raden faller ut av gruppa. | Står, som spesifikasjonen sier. |
| L6 | lav | Ukedagen i Oslo for selve kjøringen var ikke testet. | Rettet: én test, fredag og søndag kl. 23:30 GMT. |
| L7 | lav | Ikke dekket: neste helg, der radene fra forrige helg er fra før helgen. Heller ikke feil uten 404 to ganger, ugyldig `maalt` og sommertid. | Rettet for neste helg: én test. De tre andre står. |
| L8 | lav | `kandidatene()` gjentar utvalget i `rekkefoelge()`. | Står til etter innleveringen. |
| L9 | lav | Frontmatteren sa `in-progress`, innledningen «Ingenting er bygget.», og kommentaren i `sprint-status.yaml` det samme. | Rettet: Rettet-linje i innledningen, `in-review`, og kommentaren. |
| L10 | lav | I `epics.md` sto «uten reserve» om kallene og rett under «Søndag er reserve». | Rettet: «reserve for lørdagen». |

## Spørsmål til gruppen

Spørsmål 1 og 2 stopper byggingen. 3 og 4 bygges etter forslaget hvis gruppen
ikke sier noe annet. Alle fire er besvart 06.12 kl. 20:40, og svaret står
under hvert spørsmål.

1. **En lørdag jobben ikke kjører, eller ikke rekker hele gruppa: skal det tas
   igjen søndag?** *Stopper byggingen.* *Forslag:* nei, bare lørdag, slik
   svaret kl. 11:22 sier. Da er koden én gren på ukedagen. Følgen: går ikke
   jobben lørdag 12.12, finnes det ingen lørdagsmåling før innleveringen, og
   gruppa er da så gammel som den var. Alternativet: søndag måler de i gruppa
   som ikke har en rad fra lørdag eller søndag. Går alt som det skal lørdag,
   gjør søndag da det samme som i dag. Det gir en vei til som heller ikke er
   prøvd på ekte.
   *Svar 2026-12-06 kl. 20:40 (gruppens svar):* søndag som reserve. Søndag
   måles gruppa bare hvis lørdagsmålingen ikke ble fullført. Rådet anbefalte
   det, og forslaget i spesifikasjonen var nei. Søndag gir de samme tallene,
   så ingen kall går til spille, og gruppen får to sjanser før innleveringen.
   En test viser at søndag ikke måler gruppa når lørdag ble fullført (AK12).
2. **Hva skal PRD-en si?** *Stopper flettingen, ikke kodingen.* FR-413 sier i
   dag at aksjene med den eldste målingen måles etter dem som aldri er målt,
   og FR-416 står som «senere» med lørdagsmålingen i teksten. *Forslag:* ved
   byggingen får FR-413 én setning om lørdagen, FR-416 får én setning om at
   lørdagsmålingen er bygget i 2.20 og resten er senere, statusen for FR-416
   står som «senere», og begge føres i `prd-endringslogg.md`. Alternativet:
   `prd.md` står urørt, og bare endringsloggen og `epics.md` sier det. Da
   sier FR-413 noe koden ikke gjør på lørdager. `prd.md` er ikke rørt nå.
   *Svar 2026-12-06 kl. 20:40 (gruppens svar):* etter forslaget, og rådet
   anbefalte det: én setning i FR-413 og én i FR-416 ved byggingen, ført i
   endringsloggen. FR-416 står ellers som «senere».
3. **Er gruppa `KVOTE` aksjer, altså 20?** *Stopper ikke.* *Forslag:* ja.
   Story 2.20 sa «de 20 mest omsatte», og med `KVOTE` rekker en lørdag uten
   nye forsøk hele gruppa i én kjøring. En større gruppe ville aldri blitt
   målt ferdig på én lørdag.
   *Svar 2026-12-06 kl. 20:40 (gruppens svar):* etter forslaget. Gruppa er
   `KVOTE` aksjer.
4. **MULTI og SCOIN** kan aldri følges (`UTE` i `src/ferdige_lister.py`), men
   er kandidater i målingen i dag. *Stopper ikke.* *Forslag:* ingen unntak:
   gruppa velges av de samme kandidatene som målingen bruker ellers. Følgen:
   er en av dem blant de mest omsatte, går ett av lørdagens kall til en aksje
   ingen kan følge. Om de er det, er ikke slått opp, fordi tallene står i
   basen.
   *Svar 2026-12-06 kl. 20:40 (gruppens svar):* etter forslaget. MULTI og
   SCOIN får ingen unntak.

5. **Skal de som aldri er målt, komme før gruppa også lørdag og søndag?**
   *Lagt til 2026-12-06 ved byggingen. Stopper ikke: bygget etter
   spesifikasjonen, med gruppa først.* FR-413 sier at aksjene som aldri er
   målt, måles først, og én test for 2.13 ventet det en lørdag (AK8). Alle
   kandidatene hadde en måling per 21.11 (punkt 12), og lista over Oslo Børs
   er en fast fil. Om det fortsatt er slik, er ikke slått opp nå, fordi
   tallene står i basen. Finnes ingen som aldri er målt, gir de to
   rekkefølgene de samme kallene. *Forslag:* la det stå som bygget,
   gruppa først, slik «Rekkefølgen lørdag og søndag» og FR-416 sier.
   Alternativet: de som aldri er målt, først alle dager, og så gruppa. Da
   står testen for 2.13 urørt, og setningen i FR-413 gjelder uten unntak, men
   en aksje som aldri er målt og feiler uten 404 hver gang, tar da første
   kall i hver kjøring foran gruppa.
   *Lagt til 2026-12-06 etter gjennomgangen (L1, regel 25):* spørsmålet er en
   bekreftelse. «Gruppa først» i helgen følger av gruppens svar og går foran
   «de som aldri er målt, først» fra avgjørelsen 28.10 kl. 22:17 (c). Følgen
   er at en aksje som aldri er målt, kan vente til søndag eller mandag.
   Kvoten er ikke berørt. Funnet står åpent til gruppen har bekreftet.
   *Svar 2026-12-06 kl. 22:57 (gruppens svar, rådet anbefalte det):* la det
   stå som bygget. I helgen går gruppa på 20 foran aksjer som aldri er målt;
   resten av uka gjelder «aldri målt først» som før. Funnet (L1) står som
   lavt.
6. **Skal en feil i de nye radoppslagene falle tilbake til rekkefølgen fra
   2.13?** *Lagt til 2026-12-06 etter gjennomgangen (L3). Stopper ikke.* Har
   en eldre rad i `omsetning` en `maalt` som ikke kan leses som et tidspunkt,
   stopper helgemålingen med «Basen kan ikke leses» og 0 kall, og en verdi av
   feil type kan gi `TypeError` før første kall, også med 0 kall brukt.
   Skjemaet og koden som skriver radene, gjør det usannsynlig, og mandag til
   fredag er ikke berørt. *Forslag:* la det stå. Alternativet: lørdag og
   søndag måler da som i 2.13, uten gruppa, og sier det i loggen.

## Grenser

Ingen API-kall utover kvotesjekken (regel 6 og 15), og ingen modell. Bygges i
en egen worktree, og `data/db/ose.db`, jobben på maskinen og databasekopiene
røres ikke (regel 22). `data/` og `.env` committes aldri (regel 10), og ingen
rå enkeltverdier fra kildene står i sporede filer (regel 16).

*Svar 2026-12-07 kl. 01:25 (gruppens svar, rådet anbefalte det; instruksjonen i `docs/ai-prompts/2026-12-07.md`):* spørsmål 6 (L3 i gjennomgangen, lavt): la det stå. En feil i de nye oppslagene faller ikke tilbake til rekkefølgen fra 2.13.

## Flettet 07.12

PR #196 er squash-flettet i `090d636a` mandag 07.12 kl. 01:15, låst til head-en `5bdae802` (main flettet inn i grenen tre ganger), etter instruksjonen 06.12 kl. 19:26 og gruppens svar kl. 11:22, 20:40 og 22:57 i `docs/ai-prompts/2026-12-06.md`. CI var grønn i alle fire jobbene (run 47720068649), med 7049 bestått og 101 hoppet over i jobben `pytest`. Bare rekkefølgen i `--maal-omsetning` er endret, og bare lørdag og søndag: gruppa på `KVOTE` aksjer med høyest omsetning utenfor lista måles først lørdag, og søndag er reserve for dem i gruppa som mangler en måling fra helgen. Antall kall styres som før av det `/api/user` sier er igjen, og vaktene mot bonuskvoten er urørt. Ingen migrering og ingen endring i `start/kveldshenting.ps1`. Gjennomgangen med fire roller hadde 2 på middels, som er rettet. Første ekte kjøring er lørdag 12.12, med søndag 13.12 som reserve; målingen er ikke prøvd på ekte før da. Storyen ble bygget av en egen byggeagent etter spesifikasjonen.
