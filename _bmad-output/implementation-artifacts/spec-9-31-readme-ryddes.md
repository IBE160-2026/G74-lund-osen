---
title: 'Story 9.31: README-en ryddes, så «Til faglærer» står øverst'
type: 'docs'
created: '2026-12-04'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '001726e0'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-30-historien-om-designen.md'
---

Skrevet 04.12 etter instruksjonen 03.12 kl. 22:03 i `docs/ai-prompts/2026-12-04.md`
og gruppens svar 03.12 kl. 21:57 og 21:59. Rådet anbefalte å rydde etter
brukertest 2, så README-en bare endres én gang, og gruppen valgte nå. Bildene
på en egen side anbefalte rådet. Spesifikasjonen er første commit på grenen.

## Storyen

Som **faglærer eller sensor som åpner repoet** vil jeg se «Til faglærer» rett
under beskrivelsen, uten å bla forbi en lang tabell og fjorten bilder, så jeg
finner veien inn med en gang.

En dokumentstory: ingen kode i `src/` endres. Ingen migrasjon, ingen API-kall
og ingen modell.

## Det som er slått opp

Slått opp 04.12 på `001726e0`, før noe ble skrevet (regel 3).

1. **Rekkefølgen øverst i README-en i dag:** overskriften, merket for testene,
   gruppelinja, beskrivelsen, bildet av toppen av oversikten, knappen «Bilder
   av appen (demoen)» med 14 bilder, linja om bildene fra smal skjerm,
   innholdslinja, tabellen «Demoen og den ekte versjonen» med ankeret
   `demoen-og-den-ekte-versjonen`, «Til faglærer», og så «Kom i gang».
2. **De 14 bildene** står i `BILDENE_I_KNAPPEN` i `tests/test_docker.py`, i
   rekkefølgen fra knapperaden (story 3.3k, svaret 12.11 kl. 17:09), hvert med
   bildetekst. Filene ligger i `docs/appen/`.
3. **`tests/test_docker.py` låser** rekkefølgen på avsnittene øverst, at «Til
   faglærer» er siste avsnitt før «Kom i gang», tabellens plass mellom
   «Innhold» og «Til faglærer» (gruppens svar 28.10 kl. 11:19 og 11:23), bildene
   i knappen med tekst og rekkefølge, og avtrykk av bildene.
4. **Ankeret `demoen-og-den-ekte-versjonen`** brukes av én lenke, i «Velg
   versjon» i `docs/installasjon.md`.

## Det som gjøres

I README-en:

- **«Til faglærer»** flyttes rett under beskrivelsen og innholdslinja, med de
  fire punktene fra svaret 29.10 og underpunktene som før, ordrett.
- **Tabellen «Demoen og den ekte versjonen»** legges bak en knapp, som
  «Dokumentene», med samme innhold. Ankeret står rett foran knappen, så
  lenkene virker.
- **De 14 bildene** flyttes uendret, med bildetekstene, til
  `docs/appen/bilder.md`, med «Tilbake til README» øverst og nederst.
  README-en beholder bildet av toppen av oversikten og får én linje med lenke
  til siden, med antallet bilder.
- **Ingen tekst fjernes eller skrives om,** utenom det flyttingen krever:
  stiene til bildene på den nye siden, knappen rundt tabellen og linja med
  lenken.

Testene som låser rekkefølgen og bildene, endres bare for flyttingene, med en
kommentar om svaret, og hver prøves mot det den låste fra før. Storyen føres i
`epics.md`, sprintstatusen, `docs/skjermene.md` og `docs/vurderingsmatrise.md`.

## Det som ikke gjøres

- Bildene i `docs/appen/mobil/` og `docs/skjermene.md` røres ikke.
- Linja om brukertesten venter til etter testen lørdag 05.12, og lenken til
  refleksjonsrapporten til gruppen vet hvor den leveres.
- Ingen bilder tas på nytt: ingen side i appen endres.

## Spørsmål til gruppen

Ingen før gjennomgangen.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] «Til faglærer» står rett under beskrivelsen og innholdslinja, ordrett som før
- [ ] Tabellen står bak en knapp, med samme innhold, og ankeret virker
- [ ] De 14 bildene står på `docs/appen/bilder.md`, uendret og i samme rekkefølge
- [ ] Hver test som er endret, fanger fortsatt det den låste
- [ ] Gjennomgangen med fire roller er tatt
- [ ] Dokumenttestene er grønne
- [ ] CI er grønn, og PR-en er flettet låst til head-en
