---
title: 'Story 9.30: historien om designen kan finnes fra README-en'
type: 'docs'
created: '2026-12-03'
status: 'in-progress'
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
   `#9A5A0E` og det grå feltet i `#8A847A`. Ringen rundt «3 av 3» er ikke brukt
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

## Spørsmål til gruppen

Ingen før gjennomgangen.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] `tests/test_designen_9_30.py` feiler før rettingen
- [ ] Hver linje i `docs/designen.md` har en lenke til en fil som finnes, og sier bare det fila sier
- [ ] README-en har underpunktet, og de fire punktene står
- [ ] Gjennomgangen med fire roller er tatt
- [ ] Dokumenttestene er grønne
- [ ] CI er grønn, og PR-en er flettet låst til head-en, etter brukertest 2
