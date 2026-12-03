---
title: 'Story 9.30: historien om designen kan finnes fra README-en'
type: 'docs'
created: '2026-12-03'
status: 'done'
route: 'dispatch'
baseline_commit: '73cbd4ef'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-29-uklare-krav-og-docker-i-readme.md'
---

Skrevet 03.12 etter instruksjonen kl. 21:03 i `docs/ai-prompts/2026-12-03.md`
og gruppens ønske 03.12: en leser skal finne historien om designen fra
README-en. Rådet anbefalte å bygge den 04.12 på dagtid, og gruppen valgte
kvelden 03.12. Storyen flettes først etter brukertest 2. Spesifikasjonen er
første commit på grenen.

*Rettet 2026-12-03 (gruppens svar kl. 21:04 og 21:26):* brukertest 2 tas lørdag 05.12, så storyen kan flettes natt til
fredag 04.12, etter kl. 23:58, når CI er grønn og ingen funn på middels eller høy grad står åpne.

## Storyen

Som **leser som vil se hvordan designen ble til** vil jeg finne fra README-en
hva KI foreslo, og hva gruppen valgte, endret eller avviste, så jeg ikke må
sette det sammen fra seks filer selv.

En dokumentstory: ingen kode i `src/` endres. Ingen migrasjon, ingen API-kall
og ingen modell.

## Det som er slått opp

Slått opp 02.12 og 03.12, før noe ble skrevet (regel 3).

1. **01.10:** `designregler.md` §1 sier «*Avgjort 2026-10-01 … etter tre
   forslag i designtavla (i Claude, ikke i repoet).*», og nevner de to
   forslagene til skrift som ble valgt bort.
2. **12.10:** `docs/reflection-log.md`, «12.10.2026 – Briefen øverst, og
   designforslaget utenfor repoet», sier at hjelpen ikke var lik
   designforslaget, at tavla ligger i Claude og ikke i repoet, og at teksten i
   designforslaget ikke var helt kontrollert mot koden.
3. **13.10:** `designutdrag-2026-10-13.md` sier at det er laget av rådet fra
   designtavla «OSE Signal – designforslag» i Claude, versjon 117, og §13 har
   elleve avvik planen måtte avgjøre. `designregler.md` §5 er avgjort 13.10
   kl. 23:39 og sier at der tavla ikke holder WCAG, eller strider mot §3 og §4,
   går reglene foran tavla. Planen i `spec-8-0d-utseendet-fra-designforslaget.md`
   har avvikene, blant annet «2 av 3» uten fyll og uten gult, snittet i
   `#9A5A0E` og det grå feltet i `#8A847A`. *Rettet 2026-12-03 (TH2):* «2 av 3»
   ble endret 14.10 (`designregler.md` §3) og er ikke brukt som eksempel. Ringen rundt «3 av 3» er ikke brukt
   som eksempel, fordi den ble endret igjen 14.10 og 22.11 (D5 i `DESIGN.md`).
4. **04.11:** `DESIGN.md`, «Avgjort å stå», sier at kolonneraden, linjene i
   kursgrafen og KI-bryteren utenfor stripa står som bygget etter svaret 04.11
   kl. 09:58.
5. **06.11:** `docs/skisser/2026-11-06/LESMEG.md` sier at skissene er laget av
   rådet i chatten kl. 21:15–23:55 etter gruppens gjennomgang, har gruppens
   svar med klokkeslett, og sier at skissene ble bygget 07.11.
6. **22.11:** `DESIGN.md` er laget 22.11 fra det som er bygget, og «Åpne
   spørsmål til gruppen» har D1–D13 med gruppens svar kl. 18:23: appen gjelder,
   D7 står som avvik til etter brukertest 2, og D10, mørk modus, er ikke i v1.
7. **«Rådet»** er forklart som «KI-assistenten i økten» i toppen av
   `docs/ux-logg.md`. `designregler.md` og de to utdragene bruker ordet uten å
   forklare det (0 treff på «KI-assistent» i de tre filene).
8. **README-en** lenker til designreglene, utdragene, UX-spesifikasjonen,
   UX-loggen og skissene under «Dokumentene» og «Mappestruktur», ikke under
   «Til faglærer».
9. **`tests/test_docker.py`** har to kommentarer med «README-en har ingen».
   Den i `_kommandoene` sier at README-en ikke har kommandoer, og det stemmer
   ikke etter 9.29. Den i `test_ingen_kommentar_paa_kommandolinjene` sier at
   README-en ikke har bokser, og det stemmer fortsatt.

## Det som gjøres

- **`docs/designen.md`:** seks daterte linjer i rekkefølge, hver med lenke til
  fila der det står, og bare det filene sier.
  *Rettet 2026-12-03 (gjennomgangen, TH1–TH5):* linjene 12.10 og 13.10 og innledningen er skrevet om, så de
  ikke sier mer enn filene.
- **README-en:** underpunktet «Designen» under «Prosessen og KI-bruken» i «Til
  faglærer», med lenke til `docs/designen.md`, og en linje under
  «Dokumentene» (regel 19). De fire punktene fra svaret 29.10 står.
  `TIL_FAGLAERER_LENKENE` i `tests/test_docker.py` får den nye lenken.
- **«Rådet»:** én datert setning i `designregler.md` og i de to utdragene:
  «rådet» er KI-assistenten i Claude-appen.
- **Vurderingsmatrisen:** én datert setning i raden «Design og
  brukeropplevelse» om hvem som foreslo, og hvem som valgte.
- **Kommentaren i `_kommandoene`** i `tests/test_docker.py` skrives om til det
  som gjelder etter 9.29. Den andre kommentaren står, fordi den stemmer.
- **En ny testfil,** `tests/test_designen_9_30.py`, som feiler før rettingen.
- Storyen føres i `epics.md`, sprintstatusen, `docs/skjermene.md` og
  `docs/vurderingsmatrise.md`.

## Det som ikke gjøres

- Bilder av tavla fra oktober kommer senere og er ikke med.
- Ingen kode i `src/`. Ingen regel i `designregler.md` endres.
- Storyen flettes ikke 03.12. Den flettes etter at brukertest 2 er tatt.

## Gjennomgangen med fire roller (03.12)

En egen leser, bare med lesing, gikk gjennom `73cbd4ef..d24103e4` og
spesifikasjonen som blind leser, på grensetilfeller, på akseptanse og på
påstandene: 1 høy, 4 på middels og 4 lave.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| GT1 | høy | Avtrykket av «Dokumentene» i README-en var ikke satt på nytt, så `test_innholdet_i_pilene_er_det_samme_som_foer` feilet | Rettet: nytt avtrykk, med kommentar |
| TH1 | middels | «KI tegnet forslaget» og «designforslaget kom fra KI-assistenten» står ikke i noen fil: filene sier at tavla ligger i Claude, og at rådet laget utdragene og skissene, ikke hvem som tegnet tavla | Rettet: gruppen svarte 03.12 kl. 21:30 at rådet tegnet tavla etter gruppens bestilling, og teksten sier det med svaret som kilde |
| TH2 | middels | Eksempelet «2 av 3 uten fyll og uten gult» ble endret 14.10 | Rettet: eksemplene er snittet i grafen og det grå feltet, som gjelder i stilarket i dag |
| TH3 | middels | Linja 12.10 sa «sidene» der innlegget sier hjelpen, og at 8.0d kom da; UX-loggen daterer 8.0d til 11.10 | Rettet: hjelpen, og samlelista innlegget nevner; 8.0d er tatt ut av linja |
| TH4 | middels | «Elleve steder der tavla ikke holdt»: flere av de elleve gjelder ikke tavla | Rettet: «elleve avvik planen måtte avgjøre» |
| TH5 | lav | Fire små unøyaktigheter, og «Claude-appen» mot «økten» i UX-loggen | De fire er rettet. «Claude-appen» står, fordi ordlyden er gruppens, i bestillingen |
| BL1 | lav | Lenken til refleksjonsloggen har ikke anker | Står: ankeret er ikke prøvd på GitHub. Linja sier hvilket innlegg |
| AK1 | lav | Fila har to innledende avsnitt og delen «Mer» i tillegg til de seks linjene | Står: innledningen sier hvor tavla ligger, og «Mer» lenker til bildene |
| GT2 | lav | Ingen test kan holde «bare det filene sier», og testene var ikke kjørt | Testene er kjørt, se «Kontroll». Resten står |

## Den smale gjennomgangen av rettingene (03.12)

Den samme leseren, bare med lesing, gikk gjennom `d24103e4..8d4edef0`: de ni
funnene er rettet eller står med grunn, avtrykket stemmer, og ingen test så ut
til å feile. Ett nytt funn på middels grad og tre lave:

- **R-1 (middels):** siden sa «sist endret 13.10», men `designregler.md` har
  versjonen `1791623938-3408`, lest 13.10, og utdraget 08.11 har
  `1792655075-9a81`. Leseren satte spørsmål 3 til middels. **Lukket av
  gruppens svar,** se spørsmål 3.
- **R-2 (lav):** README-linja og matrisen sa «etter gruppens bestilling» også
  om skissene. Rettet: skissene «etter gruppens gjennomgang», som `LESMEG.md`
  sier.
- **R-3 (lav):** siden nevnte ikke tilleggene som kilde, og sa at hver linje
  bare sier det fila sier, også om innledningen. Rettet.
- **R-4 (lav):** spesifikasjonen sa «Tillegg kl. 21:36», og kommentaren i
  sprintstatusen sa at spørsmål 1 sto åpent. Rettet: tillegget er ført kl.
  21:32 i dagsfila.

**Siste kontroll 03.12, etter gruppens svar om lagringene** (`8d4edef0..53778883`, den samme leseren, bare med
lesing): ingenting på middels eller høy grad står åpent. R-1 er lukket av svaret, og R-2 og R-3 er rettet. Tre
lave: resten av R-4 (et klokkeslett), S-1 (`updated` i utdraget 08.11 ble endret av 9.30 selv) og S-2 (en lang
kildesetning i `docs/designen.md`). Alle tre er rettet.

## Spørsmål til gruppen

1. **Hvem tegnet designtavla? (TH1, middels, åpent.)** Bestillingen sier «hva
   KI foreslo», men ingen fil i repoet sier hvem som tegnet tavla «OSE Signal –
   designforslag». Filene sier at den ligger i Claude, at rådet laget
   utdragene 13.10 og 08.11 og skissene 06.11, og at gruppen valgte.
   `docs/designen.md`, README-linja og raden i matrisen sier derfor bare det.
   *Forslag:* svarer gruppen at KI-assistenten tegnet tavla etter gruppens
   bestilling, skrives det inn i `docs/designen.md` og README-linja med svaret
   som kilde. Til gruppen har svart, flettes ikke storyen (regel 25); den
   skal uansett ikke flettes før brukertest 2 er tatt.

   *Svar 03.12 kl. 21:30 (rådet anbefalte det):* KI-assistenten i Claude-appen (rådet) tegnet designtavla «OSE
   Signal – designforslag» etter gruppens bestilling. Den ble laget 29.09 og sist endret 13.10. Gruppen valgte og
   endret gjennom svarene sine, som står med dato på tavla og i filene. Det er skrevet inn i `docs/designen.md`,
   README-linja og raden i matrisen, med svaret som kilde. Funnet er lukket.
   *Tillegg kl. 21:32:* tavla ble ikke endret etter 13.10, men designarbeidet fortsatte: skissene 06.11, som rådet
   tegnet på en egen tavle, den heuristiske evalueringen, UX-dokumentene 22.11 og rettingene i appen gjennom
   storyene. `docs/designen.md` sier det i innledningen, og den heuristiske evalueringen står under «Mer».
2. **«Claude-appen» eller «økten»? (TH5, lav.)** De nye setningene sier at
   rådet er KI-assistenten i Claude-appen, som bestillingen. `docs/ux-logg.md`
   sier «KI-assistenten i økten». *Forslag:* la begge stå.
3. **Versjonen av tavla i utdraget 08.11 (R-1, middels etter den smale gjennomgangen, regel 12).** Gruppens svar sier at tavla sist ble endret 13.10.
   Utdraget 13.10 er laget fra «versjon 117», og utdraget 08.11 fra «versjon 1792655075-9a81». De to er skrevet
   på ulik form, så det kan være samme tavle lest på to måter, men filene sier ikke det. `docs/designen.md`
   nevner derfor ingen versjon. *Forslag:* la det stå, eller si i utdraget 08.11 hva versjonen er.

   *Svar 03.12, tillegget ført kl. 21:54 i dagsfila (gruppen ba rådet finne det ut kl. 21:47):* tavla ble
   endret fram til 13.10. Den nyeste lappen på tavla er gruppens ønske 13.10 kl. 22:48 om årets spenn på
   aksjesiden, som står i dagsfila 13.10. Lagringen 08.11 kl. 12:39 kom samme minutt som rådet leste tavla til
   utdraget 08.11, som ble skrevet kl. 12:50 og oppgir versjonen fra 22.10. Ingen avgjørelse på tavla har
   datoen 08.11. Lagringen 22.10 kl. 09:44 kan ikke forklares fra filene; ingen lapp eller avgjørelse på tavla
   har den datoen. `docs/designen.md` sier, som svaret: «Tavla ble laget 29.09 og endret til 13.10. De senere
   lagringene, 22.10 og 08.11, har ingen nye avgjørelser på tavla.» Funnet er lukket. Slått opp: ønsket kl.
   22:48 står i `docs/ai-prompts/2026-10-13.md`, og utdraget 08.11 hadde `updated` kl. 12:50 før 9.30 (`73cbd4ef`) og har gruppens svar
   kl. 12:39. Svaret kl. 21:46 kom samlet med tillegget i dagsfila 03.12: versjonsmerkene er klokkeslett for når tavla ble lagret, `1791623938` er 10.10 kl. 11:18, `1792655075` er 22.10 kl. 09:44 og `1794137955-42fb` er 08.11 kl. 12:39, og «sist endret 13.10» i svaret kl. 21:30 var rådets feil og er erstattet.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] `tests/test_designen_9_30.py` feilet før rettingen: 7 av 7 på dokumentene fra `73cbd4ef`; etter: 7 bestått
- [x] Hver linje i `docs/designen.md` har en lenke til en fil som finnes, og sier bare det fila sier, etter rettingene
- [x] README-en har underpunktet, og de fire punktene står
- [x] Gjennomgangen med fire roller er tatt 03.12: 1 høy, 4 på middels og 4 lave
- [x] Spørsmål 1 (TH1, middels) er svart på 03.12 kl. 21:30, med tillegget kl. 21:32
- [x] Den smale gjennomgangen av rettingene er tatt 03.12: 1 på middels, som er lukket av gruppens svar, og 3 lave rettet
- [x] Spørsmål 3 (R-1, middels) er svart på 03.12
- [x] Dokumenttestene er grønne på `974c3720`: se «Flettet»
- [x] CI er grønn, og PR-en er flettet låst til head-en, natt til 04.12 etter gruppens svar 03.12 kl. 21:26

## Flettet 04.12

PR #190 er squash-flettet i `cf5a699e` 04.12 kl. 00:16, låst til head-en `974c3720` (main flettet inn i grenen), etter instruksjonen 03.12 kl. 21:03 og beskjedene samme kveld i `docs/ai-prompts/2026-12-03.md`. CI var grønn i alle fire jobbene (run 47202819050), med 6955 bestått og 101 hoppet over i jobben `pytest`. Etter gruppens svar 03.12 kl. 21:30 og 21:46 sier `docs/designen.md` at rådet tegnet designtavla etter gruppens bestilling, og at tavla ble laget 29.09 og endret til 13.10. Gjennomgangen med fire roller hadde 1 høy og 4 på middels, og den smale gjennomgangen 1 på middels; alle er rettet, to av dem etter gruppens svar. Ingen kode i `src/` og ingen migrering. Bilder av tavla kommer senere, i en egen liten story.
