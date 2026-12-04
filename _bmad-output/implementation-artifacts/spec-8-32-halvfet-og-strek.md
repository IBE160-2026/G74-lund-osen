---
title: 'Story 8.32: halvfet skrift og strek forklares, og de to tabellene merker likt'
type: 'feature'
created: '2026-12-04'
status: 'in-progress'
route: 'dispatch'
baseline_commit: 'f5e2acdc'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-31-readme-ryddes.md'
---

Skrevet 04.12 etter instruksjonen 03.12 kl. 22:42 i `docs/ai-prompts/2026-12-04.md`
og gruppens svar 03.12 kl. 22:40, som rådet anbefalte. Spesifikasjonen er
første commit på grenen. **Grenen står oppå grenen for 9.31,** fordi 9.31
venter på gruppen og arbeidet går i natt (beskjeden 03.12 kl. 22:50). Ingenting
flettes før 9.31 er flettet.

## Storyen

Som **bruker som ser på tabellen** vil jeg vite hva halvfet skrift og streken
til venstre betyr, og se det samme merket i tabellen i børsometeret, så jeg
ikke må gjette hvorfor noen rader ser annerledes ut.

## Det som er slått opp

Slått opp 04.12 på `f5e2acdc`, før noe ble skrevet (regel 3).

1. **Oversikten og Min liste, siste børsdag** (`src/templates/index.html`,
   `tabellrad`): en rad som skilte seg ut, har klassen `utslag`, og med alle
   sjekkene også `alle`. Stilen (`src/static/stil.css`) gir `tr.utslag td`
   halvfet skrift (600) og høyden 66 px, lys oransje strek på 4 px til venstre,
   og sterk oransje strek ved `tr.utslag.alle`. Det følger designreglene §3,
   linjene 13.10 og 14.10.
2. **Oversikten, en dag valgt med «Velg dag»** (`rad.annen_dag`): raden har
   klassen `gul` når aksjen fikk alle sjekkene siste børsdag. Den gir sterk
   oransje strek, uten halvfet skrift, og 2 av 3 merkes ikke (story 8.17a,
   designreglene §3).
3. **Tabellen i børsometeret** (`src/templates/boersometer.html`): raden har
   klassen `gul` når `rute.ramme == "gul"`, altså alle sjekkene siste børsdag,
   også når en annen dag vises. 2 av 3 gir ingen klasse, og ingen rad er
   halvfet. Kommentaren i malen sier «streken i --oransje ved 3 av 3 siste
   børsdag» (story 8.20b).
4. **«Slik leser du tabellen»** på oversikten har tre punkter: «Signalstyrke»,
   «Retning» og «Selskapsnavnet». Ingen av dem nevner halvfet eller streken, og
   ordet «halvfet» står ikke i `docs/hjelp.md` om tabellen.
5. **«Slik leser du børsometeret»** har punktet «Rammen», som sier at rammen er
   mørk ved 2 av 3 og gul ved 3 av 3 siste børsdag, og at ringen viser det
   samme som i tabellen på oversikten.
6. **Terskelen og antallet sjekker** står i koden: `TERSKEL = 2` i
   `src/signalberegning.py` (`Parametre.terskel`), og malene har
   `parametre.terskel` og `antall_sjekker`.
7. **Neste ledige nummer i Epic 8** er 8.32: 8.31 er det høyeste i `epics.md`
   og sprintstatusen.

## Det som gjøres

- **En ny linje i «Slik leser du tabellen»** på oversikten, rett etter
  «Signalstyrke»: «**Halvfet og strek** Aksjen skilte seg ut, med 2 eller 3 av
  3. Raden står slik også når du sorterer tabellen.» Tallene kommer fra
  `parametre.terskel` og `antall_sjekker`, så linja følger terskelen. Symbolet
  er en liten rad med strek og halvfet skrift, pynt for synet
  (`aria-hidden`), som de andre symbolene i kortet.
- **Tabellen i børsometeret** merker radene som tabellen på oversikten:
  - Siste børsdag, også i en periode som slutter der: `utslag` ved 2 av 3
    (halvfet og lys strek), og `utslag alle` ved 3 av 3 (halvfet og sterk
    oransje strek).
  - En annen dag: som oversikten for en annen dag, altså `gul` ved 3 av 3
    siste børsdag, uten halvfet, og 2 av 3 merkes ikke. Det er som i dag.
  - Høyden på radene endres ikke: `height: 66px` fra `tr.utslag td` gjelder
    ikke tabellen i børsometeret.
- **«Rammen» i «Slik leser du børsometeret»** får én setning: tabellen under
  viser de samme aksjene med halvfet skrift og strek.
- **Samme tekst i demoen og i den ekte versjonen.** Ingenting annet i
  utseendet endres.
- `docs/hjelp.md` og hjelpetekstene sier det samme der de beskriver tabellen.
  `designregler.md` §3 får en datert linje, og `docs/designen.md` en datert
  linje om svaret.
- **Bildene og avtrykkene** tas på nytt der oversikten eller børsometeret
  vises: `docs/appen/`, `docs/appen/mobil/`, `docs/skjermene/`, bildet øverst i
  README-en og bildesiden fra 9.31.
- FR-101 og FR-106 i `prd.md` får det kravet trenger som gjeldende tekst, med
  en Endret-linje i endringsloggen, og sporingen følger.

## Testene

Tester som feiler før rettingen:

- Linja står i «Slik leser du tabellen», rett etter «Signalstyrke», og tallene
  følger terskelen: med en annen terskel sier linja det tallet.
- Symbolet i linja har strek og halvfet skrift, og er skjult for skjermlesere.
- De to tabellene merker de samme radene: for hver aksje i demoen har raden i
  børsometeret samme klasse som raden på oversikten, siste børsdag og en annen
  dag.
- Høyden på radene i tabellen i børsometeret er som før.
- «Rammen» har setningen om tabellen.

## Det som ikke gjøres

- Rutene, rammene og ringene i selve børsometeret endres ikke.
- Ingen ny migrasjon, ingen API-kall og ingen modell.

## Spørsmål til gruppen

Ingen før byggingen.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22).
- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] Testene feiler før rettingen
- [ ] Linja i «Slik leser du tabellen» følger terskelen
- [ ] De to tabellene merker de samme radene
- [ ] Bildene er tatt på nytt, og avtrykkene er regnet ut
- [ ] `ruff check` og `ruff format --check` er grønne
- [ ] Gjennomgangen med fire roller er tatt
- [ ] CI er grønn, og PR-en er flettet låst til head-en, etter 9.31
