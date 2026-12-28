---
title: 'Story 2.30: målingen av omsetning på helligdager'
type: 'feature'
created: '2026-12-28'
updated: '2026-12-28T12:38'
status: 'review'
route: 'dispatch'
baseline_commit: 'c57fdf08'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-13-maalingen-av-omsetning.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-20-loerdagsmaalingen.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28-siste-boersdag-naar-appen-aapnes.md'
  - '{project-root}/src/omsetning.py'
  - '{project-root}/src/boersdag.py'
---

Skrevet 28.12 kl. 12:13 etter gruppens melding kl. 12:10 i
`docs/ai-prompts/2026-12-28.md` og ønsket 26.12 kl. 22:05 i
`.logs/marian-osen/issues.md`. Grenen er `story-2-30-maalingen-paa-helligdager`,
fra `origin/main` (`c57fdf08`).

**Status: draft.** Ingen tester og ingen kode før gruppen har svart på spørsmålene
nederst. Basen, `data/` og `.env` er ikke lest, og ingen kall er gjort.

*Lagt til 2026-12-28 (gruppens svar kl. 12:18):* svarene er 1a, 2a og 3c, og står ved
hvert spørsmål. Status var da in-progress. H4 og testene T8–T11 er rettet etter 3c.

*Lagt til 2026-12-28 (AK3 i gjennomgangen):* storyen er bygget på grenen, og status er
review. «Status: draft» over gjaldt da spesifikasjonen ble skrevet.

## Storyen

Som **bruker som vurderer å følge en aksje utenfor lista** vil jeg at de mest
omsatte måles først også når børsen er stengt på en hverdag, så tallet jeg ser
før jeg velger, er ferskt etter jul, nyttår og påske.

## Det som er slått opp

Slått opp 28.12 på `c57fdf08` (regel 3).

1. **Kallene brukes alt på helligdager.** Kveldsjobben kjører
   `--maal-omsetning` etter hentingen i hver kjøring, og verken
   `start/kveldshenting.ps1` eller `maal_omsetning()` hopper over en dag børsen
   er stengt. Planen er `plan[:igjen]`, altså alle kallene `/api/user` sier er
   igjen. Det er avgjørelsen 28.10 kl. 22:17 (b) under 2.13 i `epics.md`, og
   FR-413 sier det samme. Ønsket 26.12 sier at målingen «skal også bruke
   kallene» disse dagene, og det gjør koden fra før. Om jobben faktisk gikk
   24.–26.12, står i loggen under `data/` og er ikke lest.
2. **Det som mangler, er rekkefølgen.** Gruppa fra 2.20, de `KVOTE` mest omsatte
   utenfor lista, måles først bare lørdag og søndag: `helgestart()` ser på
   ukedagen og ikke på børskalenderen. En helligdag på en hverdag måles de som
   aldri er målt, og så de eldste, som på en børsdag.
3. **Følgen i jula 2026:** torsdag 24.12 og fredag 25.12 går kallene til de
   eldste, og gruppa kommer først lørdag 26.12.
4. **Kalenderen.** `innevaerende_boersdag()` gir siste børsdag på eller før dagen.
   Er den tidligere enn dagen, er børsen stengt. Periodene med minst én stengt
   hverdag til og med nyttår 2027/2028, regnet med `er_boersdag()`:

   | Fra | Til | Dager |
   |---|---|---|
   | tor 24.12.2026 | søn 27.12.2026 | 4 |
   | tor 31.12.2026 | søn 03.01.2027 | 4 |
   | tor 25.03.2027 | man 29.03.2027 | 5 |
   | tor 06.05.2027 | tor 06.05.2027 | 1 |
   | lør 15.05.2027 | man 17.05.2027 | 3 |
   | fre 24.12.2027 | søn 26.12.2027 | 3 |
   | fre 31.12.2027 | søn 02.01.2028 | 3 |

5. **Tallet er det samme hele perioden.** Vinduet er tre måneder bakover fra
   inneværende børsdag, så en ny måling av samme aksje i samme periode gir ikke
   noe nytt. Gruppa bør derfor måles én gang per periode, som i 2.20.
6. **Hentingen først, til kl. 23:45.** Mangler en aksje i lista, eller bare
   hovedindeksen, kursen for inneværende børsdag, venter målingen med 0 kall.
   Fra kl. 23:45 (`SISTE_KJOERING`) går den likevel med alle kallene som er igjen
   (avgjørelsene 28.10 kl. 23:19, d, og 29.10 kl. 09:20, a). På en stengt dag kan
   den da ta kall som hentingen av forrige børsdag trenger, hvis en henting
   starter etterpå, før kvoten nullstilles kl. 01 (kl. 02 om sommeren).
7. **Nattkjøringen (2.28 del 3)** kl. 02:15 har det nye døgnets kvote og kjører også
   målingen etter hentingen. Er den lagt inn, går kallene en stengt dag da om
   natta. Mangler en kurs, venter målingen, fordi klokka er før 23:45.
8. **Bonuskvoten.** Uten `--med-bonuskvoten` stopper målingen når `extraLimit`
   endrer seg, og før kallet etter dagsgrensen. Jobben bruker aldri valget.

## Kravene

- **H1 (gruppa på stengte dager):** en dag børsen er stengt, også en hverdag,
  måles først de i gruppa som mangler en rad fra den stengte perioden, med høyest
  median først. Så kommer resten som i 2.13.
- **H2 (perioden):** den stengte perioden begynner kl. 00:00 i Oslo dagen etter
  inneværende børsdag. Gruppa velges av den siste raden fra før perioden, så den er
  den samme alle dagene. En vanlig helg begynner lørdag kl. 00:00, som i dag.
- **H3 (én gang per periode):** en aksje i gruppa som har en rad fra perioden, også
  med `feil`, måles ikke på nytt foran de andre. Dagene etter tar det som mangler,
  og så de eldste. Søndag som reserve i 2.20 blir et tilfelle av dette.
- **H4 (kallene til hentingen):** mangler en aksje i lista, eller bare hovedindeksen,
  kursen for inneværende børsdag, venter målingen på en stengt dag med 0 kall til
  kl. 23:45, så hentingen får kallene først. Fra kl. 23:45 går den med alle kallene
  som er igjen, som i dag (svar 3c). *Rettet 2026-12-28:* utkastet lot kallene
  hentingen trenger, stå også fra kl. 23:45.
- **H5 (bonuskvoten):** målingen bruker aldri bonuskvoten. Alle vaktene i
  `maal_omsetning()` står urørt.
- **H6 (kalenderen):** stengte dager leses fra `src/boersdag.py`. Ingen egen liste
  over helligdager, og ingen sjekk av ukedagen for å velge gruppa. Dekker ikke
  kalenderen dagen, gjøres 0 kall, som i dag (NFR-08).
- **H7 (det som er uendret):** børsdager, også den siste kjøringen kl. 23:45, en
  vanlig helg, og `--med-bonuskvoten` alle dager.
- **H8 (loggen):** en vanlig helg har de samme linjene som i dag. En periode med en
  stengt hverdag får linja «Målingen i den stengte perioden fra `<dato>`:
  `<g>` aksjer i gruppa, `<m>` er alt målt i perioden, og `<k>` måles i denne
  kjøringen.», med de samme tilleggene som i 2.20. Bare antall, aldri kurser,
  volumer eller medianer (regel 16).
- **H9 (dokumentene):** FR-413 i `prd.md` og en datert linje i
  `prd-endringslogg.md`, avsnittet om målingen i `docs/installasjon.md`, og
  `epics.md` og `sprint-status.yaml`. README-en og `docs/hjelp.md` leses og rettes
  bare hvis de sier noe annet.

Kodeendringen er bare i `src/omsetning.py`: `helgestart()` byttes ut med starten på
den stengte perioden, regnet av inneværende børsdag, som målingen alt har slått opp.
Ingen migrasjon, og ingen endring i `start/`, jobbene, hentingen eller malene.

## Testene, skrevet først

Ny fil `tests/test_maalingen_paa_helligdager_2_30.py`, med falsk kvote og falske svar
(`Kvote` fra `tests/test_omsetning.py`), egen base i `tmp_path`, oppdiktede medianer
og klokka gitt inn. Hver docstring begynner «Ville feilet hvis …».

| Test | Krav | Ville feilet hvis |
|---|---|---|
| T1: torsdag 24.12 måles gruppa først | H1 | en stengt hverdag fortsatt målte de eldste først |
| T2: hver stengte hverdag i 2027 gir gruppa først | H1, H6 | koden hadde en egen liste for jula, eller så på ukedagen |
| T3: gruppa målt 24.12 måles ikke på nytt 25.–27.12, og kallene går til de eldste | H3 | lørdag 26.12 startet en ny gruppe |
| T4: delvis 24.12, eller jobben gikk ikke: resten av gruppa måles først 25.12 | H3 | de som manglet, måtte vente |
| T5: gruppa er den samme hele perioden, også når 24.12 ga nye medianer | H2 | gruppa ble valgt av rader fra perioden |
| T6: torsdag 06.05.2027 og helgen 08.–09.05 er to perioder | H2 | børsdagen mellom ikke skilte dem |
| T7: natt til 24.12 kl. 00:30 i Oslo er stengt dag, natt til mandag 28.12 er ikke det | H2 | dagen ble regnet i GMT |
| T8: stengt dag før kl. 23:45 med en kurs, eller bare indeksen, som mangler: 0 kall | H4 | målingen tok kall før hentingen |
| T9: stengt dag kl. 23:45 med en kurs som mangler: alle kallene brukes, med gruppa først | H4 | kall ble spart fra kl. 23:45 (svar 3c) |
| T10: det samme når bare hovedindeksen mangler | H4 | indeksen fikk en egen regel |
| T11: en børsdag, også kl. 23:45 med en kurs som mangler, måler de eldste først | H7 | gruppa kom først på en børsdag |
| T12: med 0, 1, 3 og 20 kall igjen på en helligdag er `extraLimit` urørt, og vakten stopper når den endrer seg | H5 | et kall gikk fra bonuskvoten |
| T13: `--med-bonuskvoten` 24.12 gir rekkefølgen fra 2.13b, uten linja om gruppa | H7 | endringen nådde 2.13b |
| T14: loggen 24.12 og 26.12 har den nye linja, og helgen 12.–13.12 har de gamle | H8 | linja sa «Lørdagsmålingen» en torsdag, eller hadde et tall fra kilden |

T1–T7, T9, T10, T12 og T14 skal feile før koden, helt eller delvis. T8, T11 og T13
vokter det som er uendret, og skal bestå også før. Hva som faktisk feilet, føres her ved
byggingen.

*Ført 2026-12-28:* med parametrene er det 43 tester. Før koden, på `c57fdf08`, feilet 32,
og 11 besto: ventingen før kl. 23:45, 0 kall igjen, børsdagene, `--med-bonuskvoten` og
den vanlige helgen. Etter koden består alle, og de 120 andre i filene for 2.13, 2.13b og
2.20 og i `tests/test_ruff.py` er ikke endret.

Testene for 2.13, 2.13b og 2.20 skal bestå uendret: testene deres for
kl. 23:45 gjelder onsdag 28.10, som er børsdag, og helgen i 2.20 er en vanlig helg.

Lokalt kjøres den nye fila, de tre filene for 2.13, 2.13b og 2.20, og
`tests/test_docker.py`. Hele settet kjøres av CI.

## Det som ikke gjøres

- Ingen flere og ingen færre kall enn i dag. Storyen endrer bare hvilke aksjer som
  måles først.
- Ingen henting på stengte dager når inneværende børsdag finnes (AK4 i 2.28).
- Resten av FR-416 (hele året per kall, og kurser som lagres) står som «senere».
- Hentingen av lista over Oslo Børs på en stengt dag (2.29) tar fortsatt sitt ene
  kall før målingen.

## Når den kan brukes første gang

Neste stengte periode er torsdag 31.12 til søndag 03.01. Kveldsjobben bruker commiten
`origin/main` hadde ved midnatt, så storyen må være flettet før midnatt onsdag 30.12
for å gå torsdag kveld. Nattkjøringen bruker commiten fra midnatt dagen før. Er den
lagt inn, og storyen flettes før midnatt tirsdag 29.12, måles gruppa natt til 31.12.
Flettes den først 30.12, går den natta med den gamle rekkefølgen og kan ha brukt kallene,
og gruppa måles i så fall 01.01. Om nattkjøringen er lagt inn, er ikke slått opp.

## Spørsmål til gruppen

Alle tre stopper byggingen. Besvart 28.12 kl. 12:18.

**1. Kallene brukes alt på helligdager. Skal rekkefølgen endres?** (punkt 1 og 2)

- **a)** Ja: de mest omsatte utenfor lista måles først også på helligdager, som i
  helgen.
- **b)** Nei: ingen kode. Ønsket lukkes, med en test som viser at kallene brukes på
  en helligdag.

*Anbefaling:* a. Endringen er liten, og gruppa får ferske tall fra første stengte dag.

*Svar 28.12 kl. 12:18 (gruppens svar):* a.

**2. Skal en sammenhengende stengt periode telle som én?**

- **a)** Ja: 24.–27.12 er én periode. Gruppa måles én gang, og resten av kallene går
  til de eldste.
- **b)** Nei: helligdagene og helgen hver for seg. Gruppa måles 24.12 og på nytt
  lørdag 26.12, med de samme tallene.

*Anbefaling:* a. b bruker opptil 20 kall på tall appen alt har.

*Svar 28.12 kl. 12:18 (gruppens svar):* a.

**3. Skal kallene hentingen trenger, stå også fra kl. 23:45 på stengte dager?**
Meldingen sier at de skal stå. Avgjørelsene 28.10 og 29.10 sier at målingen går med
alt fra kl. 23:45, også i helgen.

- **a)** Ja, alle stengte dager, også vanlige lørdager og søndager. Børsdager er som
  før. Ulempen: starter ingen henting før kvoten nullstilles, går de kallene tapt, og
  en aksje som er suspendert og aldri får kursen, koster ett kall hver stengte dag.
- **b)** Bare på stengte hverdager. Vanlige helger er som før.
- **c)** Nei, som i dag.

*Anbefaling:* a. Det følger meldingen og gir én regel for alle stengte dager.

*Svar 28.12 kl. 12:18 (gruppens svar):* c. Fra kl. 23:45 starter ingen ny henting samme
kveld, og kvoten nullstilles kl. 01, så kall som spares da, går tapt. Avgjørelsene 28.10
og 29.10 står.

*Merk (ECH1 i gjennomgangen):* svaret gjelder kveldsjobben, som går siste gang kl. 23:45.
Åpnes den ekte versjonen etterpå en stengt dag, kan den starte en henting før kl. 01, og
den får da 0 kall, som i dag (punkt 6).

## Gjennomgangen med fire roller (28.12)

Tatt 28.12 av en egen leser som bare leste, på `ae050431`: blind leser BL, kanttilfeller
ECH, testhull TH og akseptanse AK. 0 høye, 0 middels og 9 lave. Leseren fant ingen feil i
`src/omsetning.py`.

| Id | Grad | Hva | Utfall |
|---|---|---|---|
| BL1 | lav | Avsnittet om nattkjøringen gjaldt bare en fletting 30.12 | Rettet |
| BL2 | lav | Et løst mellomrom og et delt avsnitt under «Testene» | Rettet |
| BL3 | lav | Tekstene i `tests/test_loerdagsmaalingen_2_20.py` sier at mandag til fredag er som før. Det gjelder nå børsdagene | Føres i `issues.md` |
| ECH1 | lav | «Ingen ny henting samme kveld» gjelder kveldsjobben, ikke en start av appen | Merknad under svar 3, og docstringen rettet |
| TH1 | lav | Ingen test viser at målingen gir 0 kall når kalenderen ikke dekker dagen (H6). Hullet er eldre enn storyen | Føres i `issues.md` |
| TH2 | lav | Ingen test har en rad fra kvelden før en periode med overgang til sommertid. Koden er riktig | Føres i `issues.md` |
| AK1 | lav | FR-416 sa «hver lørdag» og «søndag som reserve» | Rettet i `prd.md` og endringsloggen |
| AK2 | lav | `docs/hjelp.md` sa «også i helgene» om målingen | Rettet (H9) |
| AK3 | lav | Statusen i frontmatteren og punktet i `issues.md` | Rettet |
