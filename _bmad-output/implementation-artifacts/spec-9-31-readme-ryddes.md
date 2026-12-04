---
title: 'Story 9.31: README-en ryddes, så «Til faglærer» står øverst'
type: 'docs'
created: '2026-12-04'
status: 'done'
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

- **«Til faglærer»** står rett under beskrivelsen og innholdslinja, med de fire
  punktene fra svaret 29.10 og underpunktene, ordrett som før.
- **Tabellen «Demoen og den ekte versjonen»** står bak knappen «Vis tabellen
  med forskjellene», med samme innhold. Ankeret og linja «**Demoen og den ekte
  versjonen:**» står synlig over knappen, så lenken fra installasjonen virker,
  og svaret 29.10 om at pila og tabellen har hvert sitt navn, står.
- **De 14 bildene** står uendret, med bildetekstene, på `docs/appen/bilder.md`,
  med «Tilbake til README» øverst og nederst. Stiene der regnes fra
  `docs/appen/`. README-en har bildet av toppen av oversikten og linja «Flere
  bilder: 14 bilder av appen i demoen».
- **«Mappestruktur»:** punktet for `docs/appen/` sier «i rekkefølgen på
  bildesiden» og lenker til den, der det før sto «i rekkefølgen i README-en».
- **Ingen annen tekst er fjernet eller skrevet om.** Diffen (regel 13) står
  under «Prøvene».

Testene, endret bare for flyttingene, hver med en kommentar om svaret:

- `tests/test_docker.py`: hjelperne som leser bildene og tabellen; testene som
  leser bildene i README-en; rekkefølgen rett under beskrivelsen og før «Kom i
  gang»; at bildene bare står ett sted; at `docs/appen/` bare har bilder, video
  og bildesiden; lenkene fra før 3.3h; lenkene og antallet i «Mappestruktur»;
  og avtrykket av «Mappestruktur».
- `tests/test_vis_meg_rundt_8_26.py`: hjelperen som leser en rad i tabellen.
- `tests/test_notater.py`: testen som krevde tekstene under de to bildene av
  notatene i README-en, leser dem på bildesiden, og krever lenken dit og raden
  «Notatene» i tabellen i README-en. *Lagt til 2026-12-04:* testen ble funnet
  av `uv run pytest --dokumentene` (1 feilet, 3385 bestått og 7 hoppet over på
  `f5e2acdc`) og av CI, ikke av gjennomgangen.
- **Tre eldre svar er berørt,** og testene og `epics.md` sier det, med en
  datert linje der hvert svar er ført:
  - 18.10 kl. 23:03 (3.3f): bildene bak en knapp rett under beskrivelsen. De
    står nå på en egen side. Bestillingen sier det.
  - 28.10 kl. 11:19 og 11:23, punkt e: tabellen uten pil før «Til faglærer».
    Den står nå bak en knapp etter «Til faglærer». Bestillingen sier det.
  - 05.11 kl. 12:14 og 12:20: toppen av oversikten synlig under beskrivelsen.
    Bestillingen nevner ikke svaret. Se spørsmål 1.
  *Rettet 2026-12-04 (gjennomgangen, TH1):* her sto «To eldre svar er
  erstattet», uten svaret 05.11.
- **`docs/appen/` har nå én tekstfil.** Testen etter regel 16 krevde bare
  bilder og video der, og godtar nå akkurat `bilder.md`.

Storyen er ført i `epics.md`, sprintstatusen, `docs/skjermene.md` og
`docs/vurderingsmatrise.md`.

## Prøvene

Kjørt 04.12 kl. 00:56–01:10 uten å committe, mot de fem nærmeste testfilene:

- Diff etter flyttingen (regel 13): 2 linjer fra README-en på `001726e0` står verken i README-en eller på bildesiden nå: «<summary>Bilder av appen (demoen)</summary>»; «- [`docs/appen/`](docs/appen/) — bilder og senere video av appen, bare»
- Nye linjer i README-en: 3: «Flere bilder: [14 bilder av appen i demoen, side for side](d»; «<summary>Vis tabellen med forskjellene</summary>»; «- [`docs/appen/`](docs/appen/) — bilder og senere video av a»
- Før rettingen (README-en fra `001726e0`, uten bildesiden): 18 failed, 346 passed in 56.46s
- Et bilde mangler på bildesiden: 2 failed, 362 passed in 55.42s; slo til på `tests/test_docker.py:2576`, `tests/test_docker.py:886`
- Et bilde har feil tekst under (uten «i demoen»): 1 failed, 363 passed in 61.44s (0:01:01); slo til på `tests/test_docker.py:2587`
- En alt-tekst sier ikke «Eksempeltall»: 1 failed, 363 passed in 59.69s; slo til på `tests/test_docker.py:2585`
- To bilder har byttet plass: 1 failed, 363 passed in 57.51s; slo til på `tests/test_docker.py:2576`
- «Tilbake til README» mangler nederst: 7 failed, 357 passed in 57.79s; slo til på `tests/test_docker.py:2500`, `tests/test_docker.py:2558`
- Et bilde står igjen i README-en: 5 failed, 359 passed in 59.97s; slo til på `tests/test_docker.py:2447`, `tests/test_docker.py:2550`, `tests/test_docker.py:2607`, `tests/test_docker.py:3805` …
- Linja med lenken sier 13 bilder: 4 failed, 360 passed in 55.99s; slo til på `tests/test_docker.py:2448`, `tests/test_docker.py:2550`, `tests/test_docker.py:2604`, `tests/test_docker.py:3804`
- Linja med lenken til bildesiden mangler: 4 failed, 360 passed in 54.41s; slo til på `tests/test_docker.py:2448`, `tests/test_docker.py:2550`, `tests/test_docker.py:2604`, `tests/test_docker.py:3804`
- «Til faglærer» står etter tabellen, som før: 4 failed, 360 passed in 57.15s; slo til på `tests/test_docker.py:2448`, `tests/test_docker.py:2543`, `tests/test_docker.py:3800`, `tests/test_docker.py:5313`
- Tabellen står åpent, uten knapp: 7 failed, 357 passed in 58.39s; slo til på `tests/test_docker.py:2550`, `tests/test_docker.py:2902`, `tests/test_docker.py:3800`
- Ankeret til tabellen mangler: 10 failed, 354 passed in 56.71s; slo til på `tests/test_docker.py:2550`, `tests/test_docker.py:2900`, `tests/test_docker.py:3426`, `tests/test_docker.py:3802` …
- En rad mangler i tabellen (Notatene): 2 failed, 362 passed in 57.52s; slo til på `tests/test_docker.py:5285`, `tests/test_vis_meg_rundt_8_26.py:1872`
- Et femte punkt under «Til faglærer»: 4 failed, 360 passed in 56.68s; slo til på `tests/test_docker.py:4251`, `tests/test_docker.py:4276`, `tests/test_uklare_krav_9_29.py:40`
- En tekstfil til i `docs/appen/`: 1 failed, 363 passed in 54.43s; slo til på `tests/test_docker.py:2626`
- README-en og bildesiden satt tilbake: 364 passed in 56.15s

## Det som ikke gjøres

- Bildene i `docs/appen/mobil/` og `docs/skjermene.md` røres ikke.
- Linja om brukertesten venter til etter testen lørdag 05.12, og lenken til
  refleksjonsrapporten til gruppen vet hvor den leveres.
- Ingen bilder tas på nytt: ingen side i appen endres.

## Gjennomgangen med fire roller (04.12)

En egen leser, bare med lesing, gikk gjennom `001726e0..42c03908` og
spesifikasjonen: 0 høye, 1 på middels og 5 lave. Leseren sammenlignet
README-en før med README-en og bildesiden etter: de 14 bildene med tekstene,
«Til faglærer» og tabellen er like linje for linje, og ingen test så ut til å
feile eller være svekket.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| TH1 | middels | Svaret 05.11 kl. 12:14 og 12:20, toppen av oversikten synlig under beskrivelsen, er berørt uten at bestillingen eller spesifikasjonen sa det, og ingen eldre svar hadde en datert linje | Daterte linjer er ført ved de tre svarene i `epics.md`, og spesifikasjonen og testen nevner svaret. Gruppen svarte 04.12 kl. 18:21: a, som på grenen |
| BL1 | lav | `docs/installasjon.md` sier «Tabellen … øverst i README-en», og tabellen står nå lenger ned, bak en knapp | Står: setningen er låst av en test etter svaret 08.11 kl. 11:24. Spørsmål 2 |
| BL2 | lav | «side for side» i lenkelinja kan leses som «ved siden av hverandre» | Rettet: «14 bilder av appen i demoen» |
| AK1 | lav | Innledningen på bildesiden er ny tekst som ikke er bestilt | Står: én setning om hvor bildene sto, og sies i Utført-linja |
| GT1 | lav | Ingen test holdt «flyttet uendret» byte for byte | Rettet: et avtrykk av bildeblokka |
| GT2 | lav | To docstringer var utdaterte, og to tester har de gamle navnene | Docstringene er rettet. Navnene står, så historikken i testene henger sammen |

## Spørsmål til gruppen

1. **Hvor skal bildet av toppen av oversikten stå? (TH1, middels, åpent.)**
   Gruppens svar 05.11 kl. 12:14 og 12:20 sier at toppen av oversikten står
   synlig under beskrivelsen. Bestillingen sier at «Til faglærer» flyttes rett
   under beskrivelsen og innholdslinja, og at README-en beholder bildet. Begge
   kan ikke stå rett under beskrivelsen. På grenen står bildet rett etter «Til
   faglærer», synlig, uten knapp.
   - **a)** Som på grenen: beskrivelsen, «Innhold», «Til faglærer», bildet.
   - **b)** Bildet mellom beskrivelsen og «Innhold», og «Til faglærer» under
     bildet. Da må man bla forbi bildet for å se «Til faglærer».

   *Forslag:* a, fordi bestillingen sier «rett under beskrivelsen og
   innholdslinja». Til gruppen har svart, flettes ikke storyen (regel 25).

   *Svar 04.12 kl. 18:21 (rådet anbefalte det):* a. Beskrivelsen, «Innhold», «Til faglærer», og så bildet av toppen, som på grenen. Svaret 05.11 kl. 12:14 og 12:20 erstattes bare for plasseringen av bildet. Funnet er lukket.
2. **«Øverst i README-en» i installasjonen (BL1, lav).** «Velg versjon» i
   `docs/installasjon.md` sier at tabellen står øverst i README-en. Lenken
   virker, men tabellen står nå bak en knapp etter «Til faglærer» og bildet.
   Setningen er låst av en test etter svaret 08.11 kl. 11:24. *Forslag:* la
   den stå, eller ta den i en egen liten endring.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] «Til faglærer» står rett under beskrivelsen og innholdslinja, ordrett som før
- [x] Tabellen står bak en knapp, med samme innhold, og ankeret står synlig
- [x] De 14 bildene står på `docs/appen/bilder.md`, uendret og i samme rekkefølge
- [x] Hver test som er endret, fanger fortsatt det den låste: 16 av 16 prøver ble fanget, og 18 tester feilet før rettingen
- [x] Gjennomgangen med fire roller er tatt 04.12: 0 høye, 1 på middels og 5 lave
- [x] Spørsmål 1 (TH1, middels) er svart på 04.12 kl. 18:21: a
- [x] Dokumenttestene og hele settet i CI er grønne på `0f5b3de2`: se «Flettet»
- [x] CI er grønn, og PR-en er flettet låst til head-en

## Flettet 04.12

PR #191 er squash-flettet i `5308b827` 04.12 kl. 18:30, låst til head-en `0f5b3de2` (main flettet inn i grenen), etter instruksjonen 03.12 kl. 22:03 og beskjedene 04.12 kl. 18:21 og 18:26 i `docs/ai-prompts/2026-12-04.md`. CI var grønn i alle fire jobbene (run 47386466454), med 6955 bestått og 101 hoppet over i jobben `pytest`. Etter gruppens svar 04.12 kl. 18:21 står bildet av toppen av oversikten rett etter «Til faglærer» (a), og svaret 05.11 kl. 12:14 og 12:20 er erstattet bare for plasseringen av bildet. Gjennomgangen med fire roller hadde 1 på middels, som gruppen svarte på, og 5 lave. Ingen kode i `src/` og ingen migrering.
