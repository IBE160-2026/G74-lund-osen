---
title: 'Story 10.12: kontrollen av KI-teksten for én aksje fanger tall og råd utenfor ordlistene'
type: 'code'
created: '2026-11-30'
status: 'in-progress'
route: 'dispatch'
baseline_commit: 'e7dfe353'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
---

Skrevet 30.11 etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`,
steg 3, og gruppens svar 24.11 kl. 21:47 og 26.11 kl. 22:22: storyene fra
kodegjennomgangen av v1 flettes før brukertest 2. Rådet anbefalte det.
Worktreen er `G74-lund-osen-10-12`, på grenen
`10-12-kontrollen-fanger-tall-og-raad`, fra main (`e7dfe353`).

## Storyen

Som **bruker som leser KI-teksten** vil jeg at en tekst med et oppdiktet tall
eller et råd om å kjøpe eller selge ikke vises, så det jeg leser, bare
forklarer det siden viser.

**Oppfyller:** G1 og G2 i kodegjennomgangen av v1 (D-BH1, D-BH2, D-AA3 og
D-VG1), NFR-06, FR-603 · **Begrenses av:** FR-601, FR-602, FR-604, AD-7,
AD-8, AD-10, regel 3, 16, 22 og 23; ingen migrering, og ingen tekst i den
ekte basen lages på nytt

**Avhenger av:** 10.2, 10.3, 10.9 og 10.10.

## Det som er slått opp

- **De sju setningene.** Gjennomgangen la sju setninger til en tekst som
  består, og prøvde dem mot `ki_kontroll.kontroller` 24.11. Alle sju besto:
  «Kursen steg med 3 i dag.», «Kursen steg 2 øre.», «Kursen ligger 20 over
  snittet.», «Omsetningen er doblet.», «Dette er et godt tidspunkt å gå inn i
  aksjen.», «Investorer kan vurdere å øke posisjonen.» og «Now is a great
  time to get in.»
- **G1.** Punkt 2 i `kontroller` godtar et tall når det er styrken eller et
  av regelens faste tall (`FASTE_TALL`: 2, 3, 20 og 50), uansett hvor i
  teksten det står. `_ENHETER` har «dobbel» og «halvpart», men ikke «doblet»,
  «øre» eller «million».
- **G2.** Punkt 3 er lista `RAAD`: ord som stoppes. Et råd uten ord fra lista
  består, også på engelsk. Vakta i `src/ki_visning.py` (`_VAKT`) har bare
  «kjøp», «selg», «salg», «anbefal» og «tilråd», så en rad som besto før
  «verdt» og «følg med» kom i `RAAD` 11.11 (story 10.10), vises fortsatt.
- **Tekstene som finnes.** KI-loggen i den ekte basen ble lest 26.11 med
  `mode=ro`, med samme sha256 før og etter (regel 22). Den hadde 454 tekster
  for én aksje som har bestått, med promptversjon 2, 3, 5 og 6. De bruker 94
  ulike ord til sammen, og tekstene med versjon 5 og 6 bruker 68.
  Demotekstene (`src/demo_ki_tekster.json`) bruker ingen andre ord. Tallene i
  tekstene står bare i formene prompten gir: «de siste 50 børsdagene», «de
  siste 20 dagene», «to av de tre sjekkene» og setningene om mønstrene.
- **Grunnlaget har ingen navn.** `ki_grunnlag` gir fortegnene, styrken,
  retningen, merket, dagen og mønstrene, ikke symbolet eller selskapsnavnet.

## Det som gjøres

1. **Tallet der regelen bruker det (G1).** I punkt 2 er et lovlig tall lov
   bare på plassen sin (`_tallet_staar_riktig`): vinduene 20 og 50, og 5 med
   mønster 2, ved «dager» eller «børsdager» eller i «MA50»; tre og styrken ved
   sjekkene («to av de tre sjekkene», «tre sjekker») eller etter «styrken»; og
   terskelen 2 ved «terskelen» eller «standardavvik». Ellers stoppes tallet
   med «står ikke der regelen bruker det». `_ENHETER` får «doblet»,
   «halvert», «øre», «million», «milliard», «mrd» og «mill».
2. **Ordene teksten kan bruke (G2).** `ORDENE` i `src/ki_kontroll.py` er en
   lukket liste: ordene i formene prompten gir, ordene kontrollen alt leser i
   punkt 1, og ordene i tekstene som har bestått. Et ord utenfor lista stoppes
   under punkt 3, «ordet «…» er ikke blant ordene teksten kan bruke». `RAAD`
   står som før, så grunnen fortsatt nevner ordet der det er kjent.
3. **Visningen (D-AA3).** `bygg_ki_visning` stopper også en tekst med et ord
   fra `RAAD` eller utenfor `ORDENE`, og `bygg_dagsvisning` en tekst med et
   ord fra `RAAD`. Teksten om dagen har navn på aksjer og bransjer, så
   `ORDENE` gjelder ikke der. Raden i loggen endres ikke (AD-7).
4. **Hvert ord i listene har en test (D-VG1).** Testfila har et eksempel for
   hvert mønster i `RAAD`, `GJETNING` og `AARSAKER`, og en test som feiler når
   et mønster mangler eksempel.

## Resultatet

- `src/ordvakt.py` er ny: `ORDENE`, `RAAD`, `TALLORD`, `ukjente_ord` og
  `raad_i`. Kontrollen og visningen leser de samme listene. Fila importerer
  ingen av KI-modulene, fordi `tests/test_ki_visning.py` krever at
  webserveren ikke importerer `ki_kontroll` eller `ki_prompt` (AD-10).
- `ORDENE` har ordene fra tekstene som har bestått og fra formene, ordene
  kontrollen leser i punkt 1, og 28 vanlige ord de eldre testene bruker i
  tekster som skal bestå, som «men», «gjelder», «andre», «måles» og
  «grunnlaget». «kan», «bli», «tid» og navn som «MOWI» er ikke tatt inn.
- `tests/test_kontrollen_10_12.py` feilet før rettingen: 65 av 158, kjørt
  30.11 mot `ki_kontroll.py` og `ki_visning.py` fra main. Alle sju
  setningene besto den gamle kontrollen. Etter rettingen består alle.
- Ti eldre tester er tilpasset, i `tests/test_ki_modell.py`,
  `tests/test_ki_visning.py` og `tests/test_demo_ki.py`. De prøver noe annet
  enn ordene, med tekster som har ord utenfor lista, og sjekker nå bare sitt
  eget punkt. Hver har en linje om 10.12.
- De 454 tekstene som har bestått i den ekte basen, består fortsatt punkt 2
  og 3 med den nye kontrollen, og ingen av dem, og ingen av de 14
  demotekstene, stoppes av vakta i visningen (prøvd 30.11 på radene lest
  26.11). 21 av de 48 med promptversjon 5 stoppes av regelen om tall som er
  0 fra 10.10, som før denne storyen.
- FR-602 og FR-603 i `prd.md` sier det kontrollen og visningen gjør nå, med
  en linje i endringsloggen og 10.12 i sporingen.
- De 20 bildene er tatt på nytt i demoen på port 8927. Første runde ga to
  ulike bilder av oversikten med et panel åpent, andre runde ga 20 like, og
  koden på main ga 20 like: avviket var når bildet ble tatt, ikke rettingen.
  `src/ordvakt.py` står i fillista bak aksjesidebildet, og avtrykkene er
  regnet ut.

## Det som ikke gjøres

- Ingen tekst lages på nytt, og ingen rad i KI-loggen endres.
- Prompten endres ikke, så promptversjonen står som 6.
- Visningen prøver ikke tallene i en rad som alt har bestått: grunnlaget i
  eldre rader har andre felt, og ingen av de 454 tekstene har et tall
  utenfor formene. Det står som spørsmål 2.

## Grenser

- Testene kaller ingen modell og gjør ingen nettkall (AD-8). Basen leses
  bare med `mode=ro` i en prøvekjøring (regel 22), og ingen tekst eller tall
  fra den står i en sporet fil utenom antallene over (regel 16).
- `data/`, `.env` og `_privat/` røres ikke. Bildene og avtrykkene tas som i
  9.27, i demoen på port 8927.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testfila feiler før rettingen, med de sju setningene
- [x] De 454 tekstene som har bestått, består fortsatt punkt 2 og 3, og ingen mister visningen
- [x] Bildene er tatt på nytt, og avtrykkene er regnet ut
- [x] `ruff check` og `ruff format --check` er grønne
- [ ] Gjennomgangen med fire roller er tatt, og regel 25 er fulgt
- [ ] CI er grønn, og PR-en er flettet låst til head-en
