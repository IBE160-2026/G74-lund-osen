---
title: 'Story 8.53: «De 18 mest omsatte», og linja om Min liste med setningen før lista'
type: 'feature'
created: '2026-12-20'
updated: '2026-12-20T23:54'
status: 'review'
route: 'dispatch'
baseline_commit: '515c0be4'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-20.md'
  - '{project-root}/src/ferdige_lister.py'
  - '{project-root}/src/valg.py'
  - '{project-root}/src/dagsgrunnlag.py'
  - '{project-root}/src/ki_oppsett.py'
---

Gruppens svar 20.12 kl. 21:20 og tillegget kl. 21:23 i `docs/ai-prompts/2026-12-20.md`.
Spec-en ble skrevet som utkast i økta, lagt fram i chatten og godkjent av gruppen 20.12
kl. 21:33 «som den står, med ordlyden i del B». Den bygges på grenen
`story-8-53-de-18-mest-omsatte` i worktreen `G74-lund-osen-topp-18`, fra `515c0be4`
(main etter at #252 ble flettet). Basen er ikke lest, og ingen API-kall er gjort.

## Nummeret

«De 15 mest omsatte» er story 8.28 i epic 8. Epic 8 har numre til og med 8.52. 8.40 er
brukt sammen med 8.39, og 8.44, 8.45 og 8.50 står i backlog. Neste ledige nummer er
**8.53**.

## Del A: «De 18 mest omsatte»

**Før:** `MEST_OMSATTE = "De 15 mest omsatte"` og `MEST_OMSATTE_ANTALL = 15` i
`src/ferdige_lister.py`. `begge()` tar de `MEST_OMSATTE_ANTALL` første målte aksjene med en
bransje. Taket i appen er `TAK = 18` (`src/valg.py` 34), og en bransjeliste har opptil
`TAK` aksjer.

**Endringen:**
- `MEST_OMSATTE_ANTALL = TAK` (18), importert fra `valg.py`, så taket og lista ikke kan gli
  fra hverandre. `MEST_OMSATTE = f"De {MEST_OMSATTE_ANTALL} mest omsatte"`.
  *Rettet 2026-12-20 (gjennomgangen, TH1, gruppens svar kl. 23:34 og 23:40):* konstantene
  er byttet ut med funksjonene `mest_omsatte_antall()` og `mest_omsatte_navn()`, som
  leser `valg.TAK` når de brukes. En konstant regnet av en kopi av `TAK` ved oppstart
  fulgte ikke taket i testen med `TAK` satt til 12. Bransjelistene leser også `valg.TAK`,
  og importen av `TAK` i `ferdige_lister.py` er fjernet.
- Regelen er ellers uendret: bare målte aksjer med en bransje, høyest median omsetning
  først, uten kravet om åtte bransjer.
- Knappen, «Er du sikker?» og tittelen får navnet fra `mest_omsatte_navn()`, som leser
  `valg.TAK` når siden vises. Ingen tekst på sidene har tallet skrevet inn for hånd:
  tittelen og knappen bruker `egne.mest_omsatte_navn`, og antallene regnes av lista.
  *Rettet 2026-12-20 (gruppens svar kl. 23:51):* sto «får navnet fra konstanten, som før»,
  som ikke stemte etter TH1.
- Teksten sier «De 18 mest omsatte» i `docs/hjelp.md`, README («Ekstra, ferdig») og
  kommentarene i `src/`. Kommentarene har «(8.53: var 15)».
- PRD-en er levende (regel 19): FR-412 sier 18, og endringen føres som en datert linje i
  `prd-endringslogg.md`.
- «De 15 vi valgte» og «de 15 i §3» er appens standardliste, ikke denne lista, og
  endres ikke.

**Småspørsmål, avgjort i spec-en:**
1. Antallet hentes fra `TAK`, ikke et eget tall 18: lista skal være like stor som taket.
2. Adressen `?liste=mest-omsatte` er den samme, så lenker og tester som bruker nøkkelen,
   står.
3. Har basen eller demoen færre enn 18 målte aksjer med bransje, står de som finnes,
   som før med 15. Antallet på knappen viser hvor mange. Demoen har 18.
   *Rettet 2026-12-20 (gjennomgangen, AK-a):* demoen har minst 18 målte aksjer med
   bransje, så lista der har 18.
4. Testfila `test_de_15_mest_omsatte_8_28.py` beholder navnet (historikk) og får
   Rettet-linjer. De nye testene står i `test_de_18_mest_omsatte_8_53.py`.
5. Bildene (`din-egen-liste-demo.png` og andre med knappen) tas ikke på nytt. Avtrykkene
   regnes ut på nytt, og bildene føres i `issues.md` til neste bilderunde.
6. Eldre dokumenter (dagsfiler, refleksjonsloggen, brukertesten, UX-loggen,
   kvalitetssikringen, avsnittene for 8.11, 8.28 og 8.42 i `docs/skjermene.md`) er
   historikk og endres ikke.
7. *Avgjort under byggingen 20.12:* bildeteksten i `docs/appen/bilder.md` (linje 42–43)
   beskriver bildet `din-egen-liste-demo.png`, og bildet viser fortsatt «De 15 mest
   omsatte». Teksten rettes derfor sammen med bildet i neste bilderunde, og punktet i
   `issues.md` nevner begge. Spec-utkastet sa at bildeteksten skulle rettes nå.

## Del B: linja om Min liste under «Børsdagen kort fortalt»

**Før:** `min_liste_linje()` i `src/dagsgrunnlag.py` ga «I Min liste skilte A (3 av 3,
positiv), B (2 av 3, negativ) og 2 andre seg ut.». `min_liste_oppsett()` i
`src/ki_oppsett.py` delte den i `Linje(tekst="I Min liste skilte", aksjer=…, slutt=" seg
ut.")`. Når navnene sto én per linje, havnet «seg ut.» etter siste navn. Linja regnes ut
når siden vises, i demoen og i den ekte versjonen, og lagres ikke, så ingenting i basen
eller i demoens KI-tekster endres.

**Ordlyden (godkjent 20.12 kl. 21:33):**
- Én aksje: «Denne aksjen i Min liste skilte seg ut: Equinor (3 av 3, positiv).»
- Flere: «Disse aksjene i Min liste skilte seg ut: A (3 av 3, positiv), B (2 av 3,
  negativ) og 2 andre.»
- Ingen: «Ingen av aksjene i Min liste skilte seg ut.» (uendret).
- Delt opp, med navnene én per linje: setningen («Disse aksjene i Min liste skilte seg
  ut:» eller «Denne aksjen …»), så lista med merkene, og «og 2 andre» på siste linje.
  Ingen tekst etter lista.

**Endringen:** `MIN_LISTE_EN` og `MIN_LISTE_FLERE` står i `dagsgrunnlag.py`.
`min_liste_linje()` skriver den nye ordlyden, `_MIN_LISTE` og `min_liste_oppsett()` i
`ki_oppsett.py` leser de samme konstantene, og `Linje` får tom `slutt`. Malen
`_ki_oppsett.html` er uendret bortsett fra kommentaren. Punktet i
`.logs/marian-osen/issues.md` fra 20.12 (tillegget d) lukkes.

**Småspørsmål, avgjort i spec-en:**
8. «Denne aksjen» for én og «Disse aksjene» for flere, så setningen er riktig i begge
   tilfellene. Når lista har «og N andre», er det alltid flere.
9. Kolon før lista, og punktum etter siste ledd når linja står som én tekst.

## Akseptkriteriene

- AK1: lista har `TAK` aksjer når flere er målt, og knappen, tittelen og «Er du sikker?»
  sier «De 18 mest omsatte».
- AK2: regelen for hvilke aksjer som er med, er uendret (samme rekkefølge som før for de
  15 første).
- AK3: linja om Min liste er en hel setning før lista, med én og med flere aksjer, og
  delt opp står ingen tekst etter siste navn. Teksten for ingen er uendret.
- AK4: demoen og den ekte versjonen viser det samme.
- AK5: hjelpen, README, PRD-en og avtrykkene stemmer. Ingen nye bilder.

## Testene (skrevet først, feilet på main)

`tests/test_de_18_mest_omsatte_8_53.py`, 18 tester. Mot koden på main (`515c0be4`, med
endringene i `src/` lagt til side) feilet 14 av dem: antallet, lista med 20 målte,
knappen, tittelen, demoen og alle i del B utenom teksten for ingen. De fire som besto, er
teksten for ingen, at ingen settes opp, at færre målte gir dem som finnes, og at det
appen skriver, kan leses. Etter koden består alle 18.

- `MEST_OMSATTE_ANTALL == TAK == 18` og `MEST_OMSATTE == "De 18 mest omsatte"`; med 20
  målte aksjer har lista de 18 første; med 3 målte står de 3. *Rettet 2026-12-20 (TH1):*
  `mest_omsatte_antall() == TAK == 18` og `mest_omsatte_navn() == "De 18 mest omsatte"`.
- Knappen i Min liste og tittelen på «Er du sikker?» viser «De 18 mest omsatte», også i
  demoen, med høyst `TAK` aksjer.
- `min_liste_linje()` med én, to og sju aksjer gir den nye ordlyden, og ingen aksje gir
  den gamle teksten for ingen.
- `min_liste_oppsett()` leser det `min_liste_linje()` skriver, gir `slutt == ""` og
  setningen som tekst, og det siste punktet i lista har ingen «seg ut» og ikke punktum.
- Forsiden i den ekte versjonen og demoen har ikke «I Min liste skilte».
- Eldre tester som låste 15 eller den gamle ordlyden, er rettet med en Rettet-linje:
  `test_de_15_mest_omsatte_8_28.py` (4), `test_ki_oppsettet_8_38.py` (3),
  `test_valgt_dag_10_13.py` (1), `test_rikere_ki_tekster_tillegg.py` (2) og
  `test_ki_dagen.py` (1).

## Gjennomgangen

Fire roller, én agent som bare leser, og funn etter regel 25. Føres her når den er
gjort.

*Gjort 20.12 kl. 23:20–23:30:* fire roller (blind leser BL, kanttilfeller ECH, testene TH,
mot spec-en AK) i én agent som bare leste, uten pytest. Ett funn på middels (TH1), elleve
lave. Gruppen svarte kl. 23:34 og la til rettinger kl. 23:40 (og samme melding kl. 23:42).

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| TH1 | middels | `epics.md` sa at testen ville feilet med tallet skrevet inn for hånd, men ingen test så etter det | Rettet etter gruppens svar kl. 23:34: a) ingen fil i `src/` har «N mest omsatte» utenom kommentarene, og lista kuttes ikke med et tall; b) med `valg.TAK` satt til 12 sier knappen, tittelen og lista «De 12 mest omsatte» med 12 aksjer. For at b skulle virke, ble konstantene byttet ut med funksjoner som leser `valg.TAK` (se del A). Graden er ikke satt ned (regel 25) |
| Nytt | – | Gruppens tillegg kl. 23:34 | Test: «Bytt hele lista» med «De 18 mest omsatte» og to egne aksjer gir 18 fulgte etter neste henting, ikke 20, og notatkortene ligger |
| BL1 | lav | Konstantene i `dagsgrunnlag.py` uten tom linje før kommentaren for 10.10 | Rettet |
| BL2 | lav | Kommentaren i `_ki_oppsett.html` sa at linja om Min liste sender `slutt` | Rettet: ingen linje sender `slutt` etter 8.53, og parameteren står for formen i U171 |
| BL3 | lav | `issues.md` nevnte bilder som bare fikk nytt avtrykk | Rettet: punktet nevner bildene som viser noe nytt |
| ECH1 | lav | To eldre tester bygde den gamle formen for hånd, og én sjekk kunne ikke feile | Rettet med Rettet-linjer i `test_min_liste_dobbel_u171.py` og `test_ki_oppsettet_8_38.py` |
| ECH2 | lav | Regexen godtar entall og flertall om hverandre | Ingen endring: appen skriver aldri den formen |
| TH2 | lav | Et kutt før filteret på bransje ble ikke fanget | Rettet: ny test der M05 mangler bransje og M19 kommer med |
| TH3 | lav | Docstringene i testen for 8.28 sa 15 | Rettet; testnavnet står, fordi matrisen lenker til det |
| TH4 | lav | Demotesten godtok teksten for ingen, og knappen ble ikke prøvd i demomodus | Rettet: demoen krever formen for flere, og knappen prøves i demomodus |
| AK-a | lav | «Demoen har 18» | Rettet: minst 18 |
| AK-b | lav | Lenken i `issues.md` til en loggfil som ikke fantes ennå | Rettet ved at sesjonsloggen får det navnet |
| AK-c | lav | Hjelpen sa «de 18 aksjene» | Rettet etter gruppens svar kl. 23:34: «de opptil 18 aksjene» |

*Svaret kl. 23:40:* punkt 2: `app.py` og malene leser `valg.TAK` fra før, og den eneste
kopien var i `ferdige_lister.py`. Punkt 5: `prd.md` har ikke den gamle formen; FR-607
nevner bare linja om Min liste (linje 1727), så verken `prd.md` eller endringsloggen er
endret for FR-607.

## Spørsmål til gruppen

Ingen.
