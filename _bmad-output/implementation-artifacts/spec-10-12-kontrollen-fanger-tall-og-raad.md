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
   mønster 2, ved «dager» eller «børsdager» med ordet for det som måles foran,
   eller i «MA50»; og tre og styrken ved sjekkene («to av de tre sjekkene»,
   «tre sjekker») eller etter «styrken». Terskelen 2 har ingen plass (etter
   gjennomgangen). Ellers stoppes tallet
   med «står ikke der regelen bruker det». `_ENHETER` får «doblet»,
   «halvert», «øre», «million», «milliard», «mrd» og «mill».
2. **Ordene teksten kan bruke (G2).** `ORDENE` i `src/ordvakt.py` er en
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
- `ORDENE` har 244 ord: ordene fra tekstene som har bestått og fra formene,
  ordene kontrollen leser i punkt 1, vanlige ord de eldre testene bruker i
  tekster som skal bestå, som «men», «gjelder», «andre», «måles» og
  «grunnlaget», og etter gjennomgangen vanlige ord i varianter av formene,
  som «bare», «når», «gjennomsnittet» og «resultatet». `ALDRI` har 25 ord som
  ikke skal inn, som «kan», «gå», «inn», «blir», «peker», «nå» og «gir».
  Navn som «MOWI» er ikke i lista. Et sha256-avtrykk i testfila låser lista.
- `tests/test_kontrollen_10_12.py` feilet før rettingen: 65 av 158 i den
  første versjonen av fila, kjørt
  30.11 mot `ki_kontroll.py` og `ki_visning.py` fra main. Alle sju
  setningene besto den gamle kontrollen. Etter rettingen består alle.
- 12 eldre tester er tilpasset, i `tests/test_ki_modell.py`,
  `tests/test_ki_visning.py`, `tests/test_ki_tekst.py` og `tests/test_demo_ki.py`.
  De prøver noe annet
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

## Gjennomgangen 30.11

Én leser, bare med lesing, i fire roller: Blind Hunter, Edge Case Hunter,
Acceptance Auditor og Verification Gap. Den kjørte ikke pytest, men kalte
`kontroller`, `ukjente_ord` og `raad_i` direkte. 31 funn: 2 høye, 11 på
middels og 18 lave. Begge de høye og alle 11 på middels er rettet, 12 lave er
rettet, og 6 lave står med grunn.

| Id | Grad | Funnet | Gjort |
|---|---|---|---|
| BH1, VG1 | høy, middels | Et tall ved «standardavvik» eller «terskelen» besto uansett setning, som «Kursen falt 2 standardavvik.» | Rettet: terskelen har ingen plass, og ordene står i `ALDRI`. Setningene står i testfila |
| BH2, VG4 | høy, middels | «tre» var lov etter «alle», «av» og «de» hvor som helst, og «2 av 3» uten «sjekk», som «Kursen steg 2 av 3.» og «Aksjen er opp 3 sjekker.» | Rettet: tre og styrken bare ved «sjekkene» eller etter «styrken», og ikke i et ledd med et ord om en måling foran. Setningene står i testfila |
| BH3, VG7 | middels, lav | En understrek ved tallet slapp det gjennom, som «_3_» | Rettet: bare et tall inne i et feltnavn hoppes over, og feltnavnet stoppes under punkt 1 |
| BH4 | middels | Et vindu ved «dager» besto i påstander regelen ikke gir, som «Kursen ligger 50 dager over snittet.» | Rettet: ordet for det som måles, må stå foran («snittet for», «sammenlignet med», «måles over»). «Kursen er MA50 høyere.» består fortsatt, og står som spørsmål 3 |
| BH5 | middels | Spådom og råd med bare ord fra lista besto, som «Kursen blir høyere.», «Signalet peker opp.» og «Ut av aksjen nå.» | Rettet: «blir», «peker», «nå» og «gir» er ute av lista, og «til handel», «ut av aksjen», «inn i aksjen» og «betyr opp» står i `RAAD` og `GJETNING`. «Se på denne aksjen, ikke de andre.» består fortsatt: spørsmål 3 |
| BH6 | middels | Naturlige varianter av formene falt på ett ord, som «gjennomsnittet», «bare» og «når» | Rettet: 16 vanlige ord er lagt til. Målt 30.11: de 20 tekstene som alt var stoppet i loggen, stoppes fortsatt av eldre grunner, og har ett ukjent ord til sammen |
| ECH1, ECH2, VG3 | middels, lav, middels | Emoji, sifre utenom 0–9 og andre skriftsystemer besto, eller var ikke prøvd | Rettet: `andre_tegn` stopper tegn utenom bokstaver, 0–9 og vanlig tegnsetting, i kontrollen og visningen, med tester |
| AA1 | middels | Visningen prøvde ikke tallene, så en eldre rad med et oppdiktet tall ville vist det med prikket strek | Rettet: `tall_utenfor_plassen` i visningen. Formene for mønstrene tas ut først. Ingen av de 454 tekstene treffes |
| AA2 | middels | «resultat» ble stoppet som ukjent ord, mot avgjørelsen 05.10 i FR-603 | Rettet: «resultat» og «resultatet» står i lista |
| VG2 | middels | Et ord kunne legges i lista uten at en test feilet | Rettet: avtrykket av lista og `ALDRI` i testfila |
| BH7 | lav | Fet skrift rundt et tall, «Styrke: 2» og «2/3» ble stoppet | Rettet |
| BH8 | lav | Kontrollen leste hele teksten foran for hvert tall, 3 s for 4000 tall | Rettet: bare 80 tegn på hver side, med test |
| ECH3, ECH4 | lav | «opp-signal» besto, og «Trendsjekken» ble stoppet | Rettet: et ord med bindestrek er ett ord, og sjekknavnene står i lista |
| AA3, AA4, AA5 | lav | Tallene 28 og ti, og fila lista står i, var feil i spesifikasjonen | Rettet her: 244 ord i `src/ordvakt.py`, og 12 tilpassede eldre tester |
| AA6 | lav | Noen ord kontrollen leser i punkt 1, sto ikke i lista | Rettet for «rundt», «langt», «kursens» og «sjekkens». «godt», «veldig», «svært» og «særlig» er utelatt med vilje (`ALDRI`) |
| VG5, VG8 | lav | «MA20» og mønstersetningene var ikke prøvd | Rettet, med tester |
| BH9 | lav | `tredobl` og `firedobl` nås ikke lenger, og `_RAAD` importeres som privat navn | Står: ingen virkning |
| ECH5 | lav | Teksten om dagen prøves bare mot rådlista i visningen | Står: utenfor storyen, som gjelder teksten om én aksje. Spørsmål 2 |
| ECH6 | lav | Siden sier «kunne leses som et råd» også når grunnen er et ukjent ord | Står: ingen rad som finnes, treffes |
| AA7 | lav | Tre av de tilpassede testene er litt videre enn før | Står: det de låste, er låst i den nye testfila |
| AA8 | lav | Sprintstatusen sier backlog | Står: tas i føringen |
| VG6 | lav | `raad_i` i visningen av teksten om én aksje er dekket av ordlista | Står: dobbel sikring |

Uten funn: de 486 tekstene leseren laget med `tekst_om_aksjen` består alle,
25 engelske og norske råd med ord utenfor lista stoppes, webserveren
importerer bare `ki_visning` og `ordvakt` av KI-modulene (AD-10), og raden i
loggen endres ikke (AD-7).

## Andre gjennomgang 30.11, av rettingene

En ny leser, bare med lesing, prøvde 259 setninger mot `kontroller` og
visningen etter rettingene. 13 funn: 2 høye, 6 på middels og 5 lave. **De
står åpne, og storyen er stoppet her uten å flettes (regel 25).** PR #182 står
åpen.

| Id | Grad | Funnet | Status |
|---|---|---|---|
| A1 | høy | Feil styrke består uten verb mellom «styrke» og tallet: «Signalet har styrke 3.» med styrke 2 i grunnlaget. Det består også på main | Åpent |
| A2 | høy | Råd med «ut» består: «Ut av denne aksjen.», «Aksjen: ut.», «Signalet betyr ut.» | Åpent |
| A3 | middels | Spådom med «på vei»: «Kursen er på vei opp.» | Åpent |
| A4 | middels | Spådom med «om en dag» og «betyr»: «Kursen ligger høyere om en dag.», «Det betyr mer opp for aksjen.» | Åpent |
| A5 | middels | Svake råd med «handel», «se» og «mer av»: «Aksjen er en positiv handel i dag.», «Mer av aksjen i dag.» | Åpent |
| A6 | middels | Regelens vindu på feil sjekk: «… over snittet for de siste 20 børsdagene.» | Åpent |
| A7 | middels | Oppdiktet varighet med et vindu: «Kursen lå over snittet alle 50 dagene.» | Åpent |
| B1 | middels | Riktige setninger utenfor formene stoppes: «To sjekker ga utslag.» med styrke 2 | Åpent |
| A8 | lav | Mengder uten tall: «Kursen falt mye i dag.» | Åpent |
| A9 | lav | «Kursen steg 20 dagers snitt.» består | Åpent |
| C1 | lav | Innledende nuller godtas: «de siste 050 børsdagene» | Åpent |
| C2 | lav | Visningen tar ut formene for mønstrene hvor som helst, med tall opp til tre sifre | Åpent |
| C3 | lav | «glidende» står i en regex, men ikke i lista | Åpent |

Uten funn: ingen av promptens former stoppes. Leseren prøvde 4320 tekster
laget av formene (27 kombinasjoner, med og uten merke, ordlyd og ti sett med
mønstre), og alle besto kontrollen og de tre prøvene i visningen.

**Det de to rundene viser.** En liste over ord og en regel for tallenes plass
lukker setningene den er prøvd mot, og neste leser finner nye med de samme
ordene. A1–A9 er ikke nye hull: en setning fra hvert av dem ble prøvd mot
koden på main 30.11, og alle besto der også. B1 er ny med grenen: «To sjekker
ga utslag.» består på main og stoppes på grenen.

**Tekstene som finnes.** De 181 tekstene med promptversjon 6 som har bestått i
loggen (lest 26.11), består av 24 ulike setninger når tallene tas ut. Alle er
formene prompten gir, og «Signalet har en positiv retning.» med de tre andre
retningene.

## Spørsmål til gruppen

4. **Hvordan skal kontrollen lukkes? (A1–A7 og B1, høy og middels, åpne.)**
   *Forslag:* en story til, 10.16, der teksten om én aksje bare består når
   hver setning er en av formene prompten gir, slik kontrollen for teksten om
   dagen alt virker: formene for de tre sjekkene med riktig fortegn, merket,
   ordlyden om hovedindeksen, setningen om retningen og setningene om
   mønstrene. Da kan ingen setning utenfor formene bestå, og målingen over
   viser at dagens tekster alt følger dem. Det den koster: en modell som
   skriver friere, gir dager uten KI-tekst, og de mange eldre testene med
   frie setninger som skal bestå, må skrives om. *Alternativet:* flett grenen
   som den står, fordi den er strengere enn main, og ta A1–A7 som en ny runde
   med ord og regler. Da står funnene på høy grad åpne ved flettingen, og det
   krever gruppens ja (regel 25).
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: story 10.16, der teksten om én aksje bare består når hver setning er en av formene prompten gir. PR #182 lukkes uten fletting, og 10.12 er erstattet av 10.16. Rådet anbefalte det.
1. **En lukket ordliste.** Teksten om én aksje kan bare bruke 244 ord, og et
   ord utenfor stopper teksten for den aksjen d
   *Svar 30.11 kl. 20:34–20:40:* vurderes på nytt i story 10.16, som erstatter 10.12. Rådet anbefalte det.
en dagen. Ingen tekst som
   finnes, treffes, men en modell som skriver friere enn formene, får flere
   dager uten KI-tekst. *Forslag:* behold lista, og les `grunn` i KI-loggen
   etter en uke for å se hvilke or
   *Svar 30.11 kl. 20:34–20:40:* vurderes på nytt i story 10.16. Rådet anbefalte det.
d som stoppes.
2. **Teksten om dagen (ECH5, lav).** Visningen prøver den bare mot rådlista,
   fordi den har navn. Kontrollen for dagen har sine egne former.
   *Forslag:* la det stå, og ta det som egen story hvis gruppen vil.
3. **Det som fortsatt består (BH4 og BH5, lave rester).** «Kursen er MA50
   høyere.» og «Se på denne aksjen, ikke de andre.» består. Kontrollen er
   fortsatt grov (FR-603). *Forslag:* la det stå, og før nye setninger i
   testfila når de dukker opp.
   *Svar 30.11 kl. 20:34–20:40:* vurderes på nytt i story 10.16. Rådet anbefalte det.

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
- [x] Gjennomgangen med fire roller er tatt, og funnene fra den er rettet. Andre gjennomgang, av rettingene, har 2 høye og 6 på middels som står åpne: storyen er stoppet (regel 25), spørsmål 4
- [ ] CI er grønn, og PR-en er flettet låst til head-en
