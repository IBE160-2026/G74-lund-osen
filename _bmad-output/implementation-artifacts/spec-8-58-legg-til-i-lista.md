---
title: 'Story 8.58: «Legg til i lista» for bransjelistene'
type: 'feature'
created: '2026-12-28'
updated: '2026-12-29T19:46'
status: 'done'
route: 'dispatch'
baseline_commit: 'c57fdf08'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-11-ferdige-lister.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-54-smaa-rettinger.md'
  - '{project-root}/src/app.py'
  - '{project-root}/src/valg.py'
  - '{project-root}/src/ferdige_lister.py'
  - '{project-root}/src/templates/ferdig_liste.html'
---

Skrevet 28.12 kl. 15:00 etter gruppens melding kl. 14:55 i
`docs/ai-prompts/2026-12-28.md`. Grenen er `story-8-58-legg-til-i-lista`, fra
`origin/main` (`c57fdf08`). Forslaget kommer fra S10 i
`spec-8-55-slett-linja-og-bunnteksten.md`, lest på grenen `story-8-55-s1-s10`. Den er
ikke flettet, så fila står ikke på main ennå.

**Status: draft.** Ingen tester og ingen kode før gruppen har svart på spørsmålene
nederst. Basen, `data/` og `.env` er ikke lest, og ingen kall er gjort.

*Lagt til 2026-12-28 (gruppens svar kl. 15:17):* svarene er 1a og ja til H1 og H2, og står
ved hvert spørsmål. Alt utenom H2 bygges nå, og status er in-progress. H2 tas etter en
rebase på main når 8.55 er flettet.

*Lagt til 2026-12-29 (gruppens melding kl. 00:58):* 8.58 er flettet 28.12 i PR #266 (`d36c9742`), og status er done.

## Storyen

Som **bruker som vil følge flere aksjer i en bransje** vil jeg kunne legge
bransjens aksjer til lista jeg har, så jeg slipper å bytte ut alle de andre.

I dag er «Bytt hele lista» det eneste valget. En bransje med få aksjer, som Telekom,
gjør da en liste på 15 om til 2.

## Det som er slått opp

Slått opp 28.12 på `c57fdf08` (regel 3).

1. **Siden.** `/ferdig-liste` viser «Er du sikker?» (`ferdig_liste_side` i `app.py` og
   `ferdig_liste.html`). Den leser bare. Knappene er «Avbryt» og «Bytt hele lista».
2. **Skrivingen.** `POST /ferdig-liste` regner lista på nytt og kaller
   `Valglager.bruk_liste` (`valg.py`). Den sletter ønskene som venter, og lager nye.
   Ønskene skrives i `oenske` og tas i bruk av hentingen (AD-3).
3. **Taket.** `Valglager.antall()` er lista med ønskene som venter: lista nå, pluss
   dem som skal følges, minus dem som skal fjernes. `TAK` er 18. Hentingen tar
   ønskene om å fjerne først, så en plass som blir ledig, kan brukes samme kveld.
4. **Bransjelista** har opptil `TAK` aksjer med en måling, mest omsatt først
   (`ferdige_lister.begge`). «Alle i bransjelista» er altså høyst 18, ikke hele bransjen.
5. **Stjernen.** «Følg» setter en stjerne i Min liste. «Bytt hele lista» gjør det ikke.
6. **Demoen** følger 18 av 18, så lista er full og knappen vises ikke der. Den vises
   når et ønske om å fjerne en aksje venter.
7. **8.55** bygges nå på en egen gren og endrer blant annet `app.py`, `_egne.html`,
   `stil.css` og `docs/hjelp.md`. De fire stegene bak «?» (S8) kommer der, og steg 3
   nevner ikke «Legg til i lista».

## Kravene

- **L1 (hvor):** «Er du sikker?» for en bransjeliste får knappen «Legg til i lista»
  mellom «Avbryt» og «Bytt hele lista». «De 18 mest omsatte» får den ikke, og et skjema
  som ber om det, gir 400.
- **L2 (hvilke):** aksjene i bransjelista som verken er i lista eller venter på å
  følges, legges til, mest omsatt først, til `antall()` er `TAK`.
- **L3 (det som står):** ingen aksje fjernes, og ingen ønsker som venter, endres. En
  aksje i bransjen som venter på å fjernes, fjernes fortsatt, og legges ikke til på nytt.
- **L4 (når knappen vises):** bare når minst én aksje kan legges til. Den og teksten
  om den er borte når lista er full, og når alle i bransjelista er i lista eller venter.
- **L5 (teksten):** over knappene står ««Legg til i lista» tar med aksjene du har, og
  legger til 3: ‹navn›, ‹navn› og ‹navn›.» Får ikke alle plass, kommer også «4 får ikke
  plass, fordi appen følger høyst 18.» Tallene er eksempler. 18 regnes av `valg.TAK`,
  og navnene bindes med `med_og`.
  *Lagt til 2026-12-28 (ECH1 i gjennomgangen, gruppens svar kl. 16:56, 1a):* når en aksje
  venter på å fjernes, står også «Aksjer som venter på å fjernes, fjernes fortsatt.»
  *Rettet 2026-12-29 (gruppens meldinger 28.12 kl. 22:10 og 29.12 kl. 00:58):* «tar med», ikke
  «beholder», som siden alt sier (`3dbd04d4`).
- **L6 (svaret først):** siden skriver ingenting før skjemaet sendes, som i dag.
- **L7 (skrivingen):** en ny `Valglager`-metode lager ønskene i én transaksjon med
  skrivelås, og regner taket inne i låsen. Siden og metoden bruker den samme funksjonen
  for hvilke aksjer som får plass. Er ingenting å legge til når skjemaet sendes, fordi
  lista ble full i en annen fane, skrives ingenting, og brukeren kommer tilbake til «Er
  du sikker?», der knappen da er borte.
  *Rettet 2026-12-28 (ECH2 og ECH3 i gjennomgangen, gruppens svar kl. 16:56, 2a):* brukeren
  kommer alltid til Min liste etterpå, også når ingenting ble lagt til, for eksempel etter et
  dobbeltklikk. Endres lista i en annen fane, kan færre enn siden viste bli lagt til, uten
  egen beskjed. Det er godtatt.
- **L8 (etterpå):** brukeren kommer til Min liste, som etter «Bytt hele lista». Hver ny
  aksje står som ventende med sin egen «Angre». Ingen får stjerne.
  *Rettet 2026-12-28 (ved byggingen):* de nye og «Angre» står under «Dine egne aksjer» i
  Markedsoversikt, ikke i Min liste, fordi Min liste bare viser aksjer med stjerne. Det er
  likt etter «Bytt hele lista» i dag, så koden for det er ikke endret.
- **L9 (dokumentene):** FR-412 med en linje i endringsloggen, `docs/hjelp.md`,
  `epics.md`, `sprint-status.yaml`, `skjermene.md`, `vurderingsmatrise.md` og
  `kvalitetssikring.md`. README-en og EXPERIENCE.md rettes hvis de sier noe annet.

## Det som ikke endres

- «Bytt hele lista»: hva den gjør, teksten på knappen og stilen. Den er fortsatt
  hovedknappen, og «Legg til i lista» er en vanlig knapp.
- «De 18 mest omsatte», rekkefølgen i listene, taket på 18 og lista med «kommer inn»,
  «blir stående» og «fjernes», som viser hva «Bytt hele lista» gjør.
- Hentingen, kvoten og `ta_i_bruk`. Ingen migrasjon, og ingen kall (AD-10).
- Ingen nye bilder. Bildene er fra demoen, der knappen ikke vises. Avtrykkene i
  `tests/test_docker.py` regnes på nytt, fordi `app.py`, `valg.py` og malen er med.

## Testene, skrevet først

Ny fil `tests/test_legg_til_i_lista_8_58.py`, med egen base i `tmp_path` og oppdiktede
aksjer og medianer. Hver docstring begynner «Ville feilet hvis …».

| Test | Krav | Ville feilet hvis |
|---|---|---|
| T1: knappen står på en bransjeliste, og ikke på «De 18 mest omsatte» | L1 | den manglet, eller sto på begge |
| T2: skjemaet med «De 18 mest omsatte» og «Legg til i lista» gir 400, og et ukjent valg også | L1 | børslista kunne legges til utenom siden |
| T3: 15 i lista og 5 i bransjen: de 3 mest omsatte legges til | L2 | alfabetet eller plassen i basen avgjorde |
| T4: ønskene som venter, teller med i plassene, både å følge og å fjerne | L2 | bare lista nå ble talt, så hentingen avviste noen |
| T5: lista og alle ønsker fra før er de samme etterpå, også et bytte | L3 | ønskene ble slettet, som i «Bytt hele lista» |
| T6: en aksje i bransjen som venter på å fjernes, legges ikke til | L3 | den ble både fjernet og fulgt |
| T7: knappen og teksten er borte med full liste, og når alle følges eller venter | L4 | en knapp uten virkning sto igjen |
| T8: teksten ordrett med 1, 2 og 3 navn, og med og uten «får ikke plass» | L5 | tallet eller navnene var feil |
| T9: med `TAK` byttet i testen følger teksten og antallet med | L5 | 18 sto skrevet inn |
| T10: å åpne siden endrer ikke basen | L6 | et ønske ble skrevet før svaret |
| T11: navnene på siden er de som får et ønske når skjemaet sendes | L7 | siden og skrivingen regnet ulikt |
| T12: lista blir full før skjemaet sendes: ingen skriving, og til Min liste (rettet 28.12, svar 2a) | L7 | lista fikk 19, eller brukeren fikk en feilside |
| T13: en feil midtveis gir ingen ønsker | L7 | halve lista ble lagt til |
| T14: Min liste viser hver ny med «Angre», uten stjerne, og «Angre» tar bare den ene | L8 | de måtte angres samlet |
| T15: hentingen tar ønskene i bruk, og lista har høyst 18 | L2, L3 | en aksje ble avvist eller en gammel tatt ut |
| T16: i demoen er knappen borte, og kommer når en aksje venter på å fjernes | L4 | bildene ble feil |
| T17: innledningen med og uten «Legg til i lista» | spørsmål 1 | siden sa at lista blir byttet uansett |

*Lagt til 2026-12-28 (ved byggingen):* på koden før feilet 25 av de 27 tilfellene i testfila
(`c8ef3ce7`). De to som besto, er T10 og skjemaet for en bransje uten liste, som ga 400 fra før.
I `test_ferdige_lister.py` er teksten endret i to tester, også
`test_ferdige_lister_i_min_liste`.

T10 vokter det som er uendret, og kan bestå før koden. Hva som faktisk feilet, føres her
ved byggingen. Testene for «Er du sikker?» i `test_ferdige_lister.py`,
`test_ferdig_liste_8_42.py` og `test_smaa_rettinger_8_54.py` kjøres også. Etter svar 1a
endres teksten i `test_en_aksje_og_ingen_som_venter`, med en Rettet-linje.

*Lagt til 2026-12-28 (gjennomgangen med fire roller, 0 høye, 3 middels og 9 lave):* nye tester
for ECH1, ECH2, ECH4, AK1 og TH1–TH3. AK1 (svar 3a): demoboksen sier «endres den» når «Legg
til i lista» vises, ellers «byttes den». Testfila har 34 tilfeller.

## Spørsmål til gruppen

**1. Hva skal innledningen si når siden har to valg?** I dag står det «Lista di blir de 4
mest omsatte aksjene i Konsum ved neste henting: …» og «Ønskene som venter, forsvinner.».
Det stemmer bare for «Bytt hele lista».

- **a)** Når «Legg til i lista» vises, begynner den slik: ««Bytt hele lista» gjør lista di
  til de 4 mest omsatte aksjene i Konsum ved neste henting: 3 kommer inn, 14 fjernes og 1
  blir stående. Ønskene som venter, forsvinner.» Har bransjelista én aksje, står «til den
  mest omsatte aksjen». Uten knappen står teksten som i dag.
- **b)** Teksten står som i dag også med to valg.

*Anbefaling:* a. Med b sier siden to ting som ikke kan stemme samtidig.

*Svar 28.12 kl. 15:17 (gruppens svar):* a.

**2. Godkjennes hjelpetekstene?**

- **H1** (`docs/hjelp.md`, «Hva er de ferdige listene?»). Gammel: «Ingenting byttes før «Bytt
  hele lista» der, som gjør den ferdige lista til hele lista di ved neste henting etter kl.
  22: …» Ny: «Ingenting endres før du velger der. «Bytt hele lista» gjør den ferdige lista
  til hele lista di ved neste henting etter kl. 22: …» Resten av setningen står. Etter
  «… og ønskene som venter, forsvinner.» kommer: «For en bransje kan du også velge «Legg til
  i lista». Den tar med aksjene du har og ønskene som venter, og legger til de mest omsatte
  i bransjelista som du ikke følger, til lista har 18. Siden sier hvilke som legges til, og
  hvor mange som ikke får plass. Knappen vises ikke når lista er full, eller når appen alt
  følger alle i bransjelista.»
- **H2** (steg 3 bak «?», fra S8 i 8.55): «Velg «Bytt hele lista», «Legg til i lista» eller
  «Avbryt».» For «De 18 mest omsatte» finnes ikke «Legg til i lista», så steget får også:
  ««Legg til i lista» gjelder bare bransjene.»

*Anbefaling:* ja til begge. H2 kan først bygges når 8.55 er flettet og denne grenen er
rebaset på den.

*Svar 28.12 kl. 15:17 (gruppens svar):* ja til H1 og H2. H2 tas etter rebasen.

*Rettet 2026-12-29 (gruppens meldinger 28.12 kl. 22:10 og 29.12 kl. 00:58):* i H1 og i
`docs/hjelp.md` står det nå «Den tar med aksjene du har», ikke «Den beholder aksjene du har».

*Lagt til 2026-12-28 (gruppens melding kl. 19:10):* H2 er bygget etter rebasen på main med
8.55 (`1407fee6`), med teksten over ordrett. Testen er `test_stegene_bak_spoersmaalstegnet` i
`tests/test_slett_linja_8_55.py`. Den feilet før koden.
