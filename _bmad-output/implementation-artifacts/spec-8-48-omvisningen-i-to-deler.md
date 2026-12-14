---
title: 'Story 8.48: Omvisningen i to deler'
type: 'feature'
created: '2026-12-14'
updated: '2026-12-14T12:50'
status: 'done'
route: 'dispatch'
baseline_commit: '9b587a72'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-13.md'
  - '{project-root}/docs/ai-prompts/2026-12-14.md'
  - '{project-root}/docs/brukertest.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-37c-omvisningen.md'
---

Skrevet 14.12 kl. 00:26 (`date`) på grenen `story-8-48-omvisningen-i-to-deler`
i worktreen `G74-lund-osen-8-48`, laget fra `origin/main` (`9b587a72`). Funnet
står i `docs/brukertest.md` (`d84a3f42`). Basen, DB-kopiene og `data/` er ikke
lest, og ingen API-kall er gjort. 8.44 er ikke flettet, så 8.48 bygges fra main
og legges oppå 8.44 når den er flettet (se «Kollisjoner med 8.44»).

## Storyen

Som **ny bruker** vil jeg ha en kort omvisning som svarer på «hvilke aksjer
skilte seg ut – og hvorfor?», og så velge selv om jeg vil se resten, uten at
et trykk på siden tar meg ut av omvisningen.

## Grunnlaget

Alt i tabellen er lest ordrett i denne økta.

| Kilde | Hva den avgjør |
|---|---|
| Instruksjonen kl. 23:47 13.12 (`docs/ai-prompts/2026-12-13.md`, «Kl. 23:47: 8.48, omvisningen i to deler»), med stegene 0–4 og sluttmarkøren | Hele oppdraget: rekkefølgen i to deler, valgsteget, knappene, valget under «Omvisning», laget over siden, tekstene, de tre gangene og arbeidsmåten |
| Statusen kl. 00:14 14.12 (`docs/ai-prompts/2026-12-14.md`, linje 84–93) | 8.48 bygges fra `origin/main` i egen worktree, ikke fra 8.44, og legges oppå main når 8.44 er flettet |
| Brukertest 3, 13.12 (`docs/brukertest.md`, «Resultatet 13.12») | Funnet, med gruppens ord |
| Tabellen over stegene i `spec-8-37c-omvisningen.md` (linje 133–163) | Numrene gruppen bruker i instruksjonen (se under) |

## Det som er slått opp

Linjenumrene gjelder `9b587a72`.

- **Stegene** står i `src/omvisning.py`: tekstene i `_innhold()` (436–1298),
  sidene, titlene og ringene i `_alle_stegene()` (1301–1496), og
  `omvisningen()` (1510–1546) gir dem i nummerrekkefølge 1–30, uten steg 20 i
  den ekte versjonen (`BARE_I_DEMOEN`) og uten 21 og 27 med «Notater» av
  (`OM_NOTATENE`). Hvert steg er en ordbok (`_steg()`, 408–433) som rammen
  skriver som JSON (`_ramme.html` 106).
- **Skriptet** er `OMVISNING` i `src/static/hjelp.js` (207–406) og delen som
  tegner boksen (500–1222). Telleren er `teller()` (290–294): «Steg 3 av 21».
  Knappene lages i `vis()` (1157–1169): «Lukk» til venstre, «Tilbake» og
  «Neste» til høyre; i det siste steget er «Lukk» skjult og «Ferdig» står der
  «Neste» sto. «Omvisning» øverst kaller `start()` (1178–1192) direkte.
- **Første gang:** `skalAapneSelv()` (347–349) og `oppstart()` (1199–1211):
  omvisningen åpner seg selv på oversikten uten valg når
  `localStorage["ose-omvisning-vist"]` er tom, og `start()` skriver «ja».
- **Ingen lag over siden:** boksen er `position: fixed` med `z-index: 50`, og
  ringene har `pointer-events: none` (`stil.css` 1751, 1873). Alt på siden kan
  trykkes, og en lenke tar brukeren til en annen side, der omvisningen lukkes
  stille (`oppstart()`, 1207–1208). Det er det testpersonen opplevde.
- **«Trykk» i stegene:** steg 2 (515), 3 (523, 529 og tittelen 1314), 5 (576),
  6 (592 og tittelen 1331), 8 (624, 633), 11 (697), 18 (912), 22 (1023), 24
  (1107), 25 (1129) og 26 (1142, 1147). «Etter et trykk på «Følg»» i steg 29
  (1261) og «med ett trykk» i tittelen til steg 29 beskriver, og ber ikke om
  noe.
- **Lenken tilbake** på aksjesiden sier «‹ Min liste» når adressen har
  `fra=/min-liste?vis=alle` (`app.les_fra()`, 3046–3067, `FRA_SIDENE` 3018–3022,
  `tilbake_etter_merking()` 2953–2967 og `side_adresse()` 2991–3005).
- **Panelet «Mine notater»** har knappen `#notatknapp` i stripa på alle sidene
  (`_ramme.html` 68), så steg 27 kan stå på aksjesiden.

### Gruppens numre mot koden

Instruksjonen sier «stegnumrene er dagens». Titlene gruppen gir, viser at
numrene er de i tabellen i `spec-8-37c-omvisningen.md`, før 8.39 delte
«Kursgrafen» i «Linjene i grafen» (15) og «Merkene på kurslinja» (16). Fra
«Signalet forklart» er koden ett nummer høyere:

| Gruppen | Tittelen i instruksjonen | Koden (`nr`) |
|---|---|---|
| 1–14 | Velkommen … Hvorfor [navn] fikk [x av 3] | 1–14, samme nummer |
| 15 | Kursgrafen | 15 og 16 |
| 16 | Signalet forklart, med og uten KI | 17 |
| 17 | Hva skjedde dag for dag | 18 |
| 18, 19 (bare demoen) | lenken til investorsiden, investorsiden | 19, 20 |
| 20 | (notatene) | 21 |
| 21 | Veien tilbake | 22 |
| 22, 23, 24 | Børsometeret, Bransjene: én rute per aksje, tabellen | 23, 24, 25 |
| 25 | Min liste | 26 |
| 26 | Mine notater | 27 |
| 27, 28 | Følg | 28, 29 |
| 29 | Innstillinger | 30 |

Med begge stegene om kursgrafen har del 1 **13 steg**, ikke 12. Det står som
spørsmål 1 under «Til gruppen».

## Løsningen

### Rekkefølgen (steg 2 i instruksjonen)

Én liste i `src/omvisning.py` bestemmer rekkefølgen, og en annen har den
gamle:

```python
GAMMEL_REKKEFOELGE = tuple(range(1, SISTE_STEG + 1))
DEL_1 = (1, 2, 6, 13, 14, 15, 16, 17, 18, 5, 12, 24, 3)
DEL_2 = (4, 7, 8, 10, 11, 9, 23, 25, 26, 19, 20, 21, 27, 22, 28, 29, 30)
TO_DELER = (*DEL_1, VALGSTEGET, *DEL_2)
REKKEFOELGE = TO_DELER  # den gamle: REKKEFOELGE = GAMMEL_REKKEFOELGE
```

Den gamle settes tilbake ved å endre den siste linja. Stegene beholder
numrene fra koden, så ingen annen kode eller test som slår opp et steg på
nummeret, må endres. `VALGSTEGET` er nummer 0.

- **Hvert steg** får `del` (1 eller 2, og 0 i den gamle rekkefølgen), `valg`
  (sann bare for valgsteget) og `fra`.
- **Aksjesiden åpnet fra Min liste:** i to deler står steg 19, 21, 27 og 22
  på aksjesiden med `fra = "/min-liste?vis=alle"`, så adressen blir
  `/aksje/<symbol>?fra=%2Fmin-liste%3Fvis%3Dalle` og lenken øverst sier
  «‹ Min liste». Steg 27 («Mine notater: alltid for hånden») flyttes fra Min
  liste til aksjesiden, med panelet åpnet der som før. Steg 20 er
  investorsiden for samme aksje. I den gamle rekkefølgen er alt som før.
- **Telleren** er «Del 1: 1 av 13» og «Del 2: 1 av N», der N teller stegene i
  del 2 som vises i versjonen: 17 i demoen og 16 i den ekte, færre med
  «Notater» av eller uten investorside. Valgsteget telles ikke, og har ingen
  teller. I den gamle rekkefølgen er telleren «Steg 3 av 30» som før.
- **Valgsteget** står etter steg 3, på oversikten, med tittelen
  «Omvisning del 1 er ferdig», avsnittet «Vil du utforske appen selv, eller
  fortsette til del 2, «Slik bruker du resten av appen»? Den forteller om
  sortering, dagen med ord fra KI, hovedindeksen, notatene, Min liste, hele
  Børsometeret og innstillingene.» og det grå «Omvisningen finner du igjen
  under «Omvisning» øverst.», alt ordrett fra instruksjonen. «Fortsett til del
  2» står på Nestes plass, «Tilbake» på sin vanlige, og «Utforsk selv» på
  Lukks plass og avslutter.
- **Knappene** står på samme sted i alle steg: avslutt til høyre, rett foran
  «Tilbake» («Lukk», «Utforsk selv» i valgsteget og «Ferdig» i det siste
  steget), og «Tilbake» og «Neste» til høyre for den. *Rettet 14.12 (gruppens
  svar kl. 10:50, spørsmål 11):* sa «avslutt til venstre». I det siste steget står «Neste» der, men kan ikke
  trykkes. Fra 640 px er knappen på Nestes plass like bred i alle steg
  (12,5em), så «Tilbake» ikke flytter seg når den heter «Fortsett til del 2».
  Under 640 px har knappene sin egen bredde, som før (spørsmål 5).
- **«Omvisning» øverst** åpner et lite valg i boksen, på boksens vanlige
  plass: tittelen «Omvisning», tre knapper under hverandre, «Del 1: Hvilke
  aksjer skilte seg ut – og hvorfor?», «Del 2: Slik bruker du resten av
  appen» og «Hele omvisningen», og «Lukk» på sin plass. Del 1 går til
  valgsteget, og videre til del 2 med «Fortsett til del 2». Del 2 starter på
  steg 4 på oversikten, og «Tilbake» i det første steget kan ikke trykkes.
  «Hele omvisningen» går gjennom del 1 og rett videre til del 2, uten
  valgsteget (spørsmål 4). Valget huskes i `sessionStorage`
  (`ose-omvisning-delen`). I den gamle rekkefølgen starter knappen
  omvisningen direkte, som før.

### Ingen veier ut (steg 3 i instruksjonen)

- **Trykk på siden stoppes:** mens boksen står, stopper lyttere på `window`
  i fangstfasen `pointerdown`, `mousedown`, `click`, `auxclick`, `submit` og
  Enter eller mellomrom utenfor boksen, før siden ser dem. Et trykk på siden
  gjør ingenting; boksen får fokus. Ingenting ligger over siden, så den kan
  rulles, også tabellen sidelengs ved 390 px, og musa når grafen (steg 16).
  Bare det brukeren gjør, stoppes (`isTrusted`), og omvisningens egne trykk
  på «?» og panelet går gjennom (`trykkSelv`); `window.omvisningSomBrukeren`
  lar nettlesertestene prøve det. Fokus som går ut av boksen, settes tilbake
  på den første knappen etter Tab og på den siste etter Shift+Tab. Unntaket
  er hjelpen omvisningen selv åpner i steg 3: der virker trykk og fokus, og
  boksen har `aria-modal="false"`. Lytterne tas bort når omvisningen lukkes.
  *Rettet 14.12 (gjennomgangen, M2 med valg b, L1 og L4):* var et
  gjennomsiktig lag over siden (`div.omvisning-lag`, `z-index: 45`), som også
  tok rulling, dragning sidelengs og musa over grafen.
- **Omvisningen gjør selv det steget viser:** den åpner hjelpen (steg 3),
  sorterer (steg 8), åpner tabellen (25) og panelet (27), og går til
  aksjesiden og de andre sidene med «Neste», som i dag.
- **Tekstene** (ordrett fra instruksjonen der den gir dem, ellers under «Til
  gruppen»):
  - Steg 2: «Trykk på [navn] i tabellen …» blir «Neste steg viser hvor du går
    inn på aksjesiden for [navn].» Setningen står bare når steget etter er
    steg 6, så i den gamle rekkefølgen står ingen setning der.
  - Steg 3, 6 og 11: «trykk på …» blir «Når omvisningen er ferdig, kan du
    trykke på …».
  - De andre stegene med «trykk» som oppfordring, og titlene til steg 3 og 6,
    får nye ord (forslagene under «Til gruppen»).
  - Steg 23: «Neste steg viser dem på kartet.» står bare når steget etter er
    steg 24, fordi steg 24 står i del 1. Del 2 står da alene.
- **Åpner seg selv** på del 1, på oversikten uten valg, de 3 første gangene
  appen åpnes, og ikke etter at del 1 er gått gjennom: «Utforsk selv» eller
  «Fortsett til del 2». «Neste» fra steg 3 til del 2 i «Hele omvisningen»
  stopper den ikke (svaret 14.12 kl. 01:08, spørsmål 3). *Rettet 14.12
  (gjennomgangen, L2):* sa at også den «Neste» stoppet den. Én gang er én fane: omvisningen åpner seg høyst én gang per
  fane (`sessionStorage["ose-omvisning-i-fanen"]`, samme navn som i 8.44).
  Gangene står i `localStorage["ose-omvisning-vist"]` som før: «1», «2» eller
  «3», og «del1» når del 1 er gått gjennom. «ja» fra før, og alt annet som
  ikke er et tall, regnes som at den ikke skal åpne seg igjen (som
  `gangene()` i 8.44), så en bruker som alt har sett den, ikke får den igjen.
  «Lukk» stopper den ikke (spørsmål 3).
  *Rettet 14.12 (gruppens svar kl. 10:50, spørsmål 10):* gangene og «del1»
  står i `localStorage["ose-omvisning-demo"]` og `["ose-omvisning-ekte"]`
  (`vistNoekkel`), og flagget for fanen i `sessionStorage["ose-omvisning-i-fanen-demo"]`
  og `["ose-omvisning-i-fanen-ekte"]` (`iFanenNoekkel`), med navnene fra 8.44.
  Den gamle nøkkelen `ose-omvisning-vist` leses ikke, så en som har sett
  omvisningen før, får del 1 opptil tre ganger. «ja» i den nye nøkkelen er
  ikke et tall og stopper den fortsatt.

## Akseptkriteriene

- **AK1** Rekkefølgen er `TO_DELER`: 1, 2, 6, 13, 14, 15, 16, 17, 18, 5, 12,
  24, 3, valgsteget, 4, 7, 8, 10, 11, 9, 23, 25, 26, 19, 20, 21, 27, 22, 28, 29,
  30 i demoen, og uten 20 i den ekte.
- **AK2** `REKKEFOELGE = GAMMEL_REKKEFOELGE` gir 1–30 som før, uten valgsteg,
  uten `del`, med steg 27 på Min liste og telleren «Steg n av N». Linja
  `REKKEFOELGE = …` står én gang i fila. Linja setter bare rekkefølgen
  tilbake: tekstene, titlene, knappene og trykkene som stoppes, er de nye fra
  8.48, og steg 2 har ingen grå setning om neste steg (gjennomgangen, L5).
- **AK3** Telleren er «Del 1: n av 13» i del 1 og «Del 2: n av 17» (demoen) og
  «Del 2: n av 16» (den ekte) i del 2, og valgsteget har ingen teller.
- **AK4** Valgsteget har tittelen, avsnittet, det grå og de tre knappene
  ordrett, med «Fortsett til del 2» på Nestes plass, «Tilbake» på sin plass og
  «Utforsk selv» på Lukks plass.
- **AK5** «Tilbake» og knappen på Nestes plass står på samme sted i alle steg,
  også i valgsteget og det siste steget, og avslutt står på en egen plass som
  ikke overlapper dem: til høyre, rett foran «Tilbake», med høyre kant på
  samme sted i alle steg. *Rettet 14.12 (gruppens svar kl. 10:50, spørsmål
  11):* plassen til høyre er lagt til.
- **AK6** «Omvisning» øverst viser de tre valgene ordrett, og hvert valg
  starter riktig del.
- **AK7** Mens boksen står, når et trykk, pointerdown, mousedown, et skjema
  som sendes eller Enter på siden ikke siden, heller ikke panelet «Mine
  notater» i steg 27, og et trykk i boksen og i hjelpen i steg 3 når
  knappen. Ingenting ligger over siden, så tabellen kan rulles sidelengs ved
  390 px og musa når grafen i steg 16. Etter «Lukk» når trykkene siden
  igjen. *Rettet 14.12 (M2):* var «treffer et trykk på siden laget».
- **AK8** Steg 19, 21, 27 og 22 står på aksjesiden med `fra`, og lenken øverst
  heter «‹ Min liste».
- **AK9** Ingen tekst eller tittel i noe steg har «trykk» som oppfordring:
  «trykk» står bare som substantiv («et trykk», «ett trykk», «To trykk»), og
  «trykke» bare etter «kan du».
- **AK10** Omvisningen åpner seg selv på del 1 de 3 første gangene, høyst én
  gang per fane, og ikke etter «Utforsk selv» eller «Fortsett til del 2».
  Gangene telles hver for seg i demoen og i den ekte versjonen, og «ja» i den
  gamle nøkkelen `ose-omvisning-vist` leses ikke. «Lukk» og Esc midt i del 1
  stopper bare den gangen, og hele omvisningen stopper ikke selvåpningen
  (svaret 14.12 kl. 01:08). *Rettet 14.12 (gruppens svar kl. 10:50, spørsmål
  10):* sa «og ikke etter … «ja» fra før».
- **AK11** README-en, `docs/hjelp.md` og FR-109 i `prd.md` sier det samme som
  appen, med en datert linje i `prd-endringslogg.md`.

## Testene

Tester som feiler først, i egne commiter før koden:

- `tests/test_omvisningen_i_to_deler_8_48.py` (uten nettleser): rekkefølgen i
  demoen og den ekte (AK1), den gamle med én linje og `monkeypatch` (AK2),
  `del`, `valg` og `fra` (AK8), valgsteget ordrett (AK4), ingen «trykk» som
  oppfordring i alle stegene på alle sidene, demo og ekte (AK9), og med Node:
  telleren, knappene, hoppene for delen og de tre gangene (AK3, AK10).
- `tests/test_omvisningen_i_to_deler_8_48_nettleser.py` (Edge eller Chrome
  uten hode, som 8.37c): knappene på samme sted i hver del av omvisningen og i
  valgsteget og det siste steget (AK5), valgsteget med knappene (AK4), valget
  under «Omvisning» (AK6), trykkene som stoppes, og at ingenting ligger
  over tabellen og grafen (`elementFromPoint`, AK7),
  telleren i begge deler (AK3) og de tre gangene (AK10), ved 1366 × 768 og
  1920 × 1080.
- Testene fra 8.37c og 8.38 som går gjennom stegene i nummerrekkefølge, får
  den gamle rekkefølgen med `monkeypatch` (det er testen for den gamle), og
  testene for knappene i det siste steget, «Første gang» og tekstene som er
  endret, rettes til det nye.

pytest kjøres ikke før vinduet sier fra (8.44, 8.45 og 8.46 går først).

## Avtrykkene og bildene

`src/omvisning.py`, `src/static/hjelp.js` og `src/static/stil.css` er med i
avtrykkene i `tests/test_docker.py`. De regnes ut på nytt i samme commit som
endringen. Bildene av omvisningen tas etter flettingen (instruksjonen, steg 4).

## Kollisjoner med 8.44

8.44 (`origin/story-8-44-funnene-i-den-ekte-versjonen`) er ikke flettet.
Lest med `git diff origin/main origin/story-8-44-funnene-i-den-ekte-versjonen
-- src/static/hjelp.js src/omvisning.py` og stilarket.

| Sted | 8.44 | 8.48 | Når 8.48 legges oppå |
|---|---|---|---|
| `OMVISNING`-konstantene i `hjelp.js` | `VIST` erstattet av `I_FANEN`, `PROEVE`, `GANGER` og `LUKKET`, og én nøkkel per versjon (`vistNoekkel`) | `GANGER`, `DEL1`, `I_FANEN` og `DELEN`, og `VIST` beholdt | Ta 8.44s nøkler og `vistNoekkel`, og la bare «del 1 gått gjennom» stoppe selvåpningen. Svaret 14.12 kl. 01:08: 8.44s `LUKKET` fra «Lukk», Esc og «Ferdig» stopper den ikke |
| `skalAapneSelv`, `gangene`, `etterAapning` | Nye | De samme navnene og den samme regelen | Ta 8.44s; de er like |
| `oppstart()` | Åpner seg selv med `I_FANEN` og `kanLagre()` | Åpner seg selv med `I_FANEN`, på del 1 | Ta 8.44s betingelse, og kall `start("1")` |
| `vis()`, knappene | «Lukk» og Esc skriver `LUKKET` (`lukket()`, 8.44 linje 1387–1401), og `vis()` skriver `LUKKET` når det siste steget vises (linje 1515), ikke på «Ferdig». «Ferdig» står på Nestes plass, og «Lukk» er skjult i det siste steget. *Rettet 14.12 (gjennomgangen, M5):* sa at «Ferdig» skriver `LUKKET` | Avslutt-plassen har «Lukk», «Utforsk selv» eller «Ferdig», og «Neste» står i det siste steget | Bygg knappene som i 8.48. Svaret 14.12 kl. 01:08 (spørsmål 3): «Lukk», Esc og «Ferdig» stopper ikke selvåpningen, så 8.44s `lukket()` står ikke bak dem |
| `gaaTil()` | Skriver `I_FANEN` først | Hopper over stegene utenfor delen | Begge |
| `start()` | Skriver ikke `VIST` | Tar delen, viser valget | 8.48 |
| `stil.css`, `.omvisning-knapper` | AK43 c: «Lukk» til høyre sammen med de to andre, og `min-width: 84px` på «Neste» | Knappen på Nestes plass er 12,5em fra 640 px, og «Ferdig» står på Lukks plass | Avslutt-knappen til venstre eller høyre er spørsmål 11. 12,5em på Nestes plass. *Rettet 14.12 (M5):* sa «Behold 8.44s plassering», mens `docs/hjelp.md` på 8.48 sier «til venstre» |
| `_steg()` i `omvisning.py` | Nøkkelen `synlig` | Nøklene `del`, `valg` og `fra` | Begge |
| `_innhold()` | Steg 10, 15, 16, 19 og 21 | Steg 2, 3, 5, 6, 8, 11, 18, 22, 23, 24, 25, 26 og valgsteget | Ulike steg; ingen konflikt i teksten |
| `_alle_stegene()` | Steg 9, 10, 15, 16 og 20 | Titlene til steg 3 og 6 | Ulike linjer |
| `tests/test_omvisningen_8_37c*.py`, `test_omvisningen_8_38_nettleser.py`, `test_vis_meg_rundt_8_26.py` | Rettet for AK38, AK43 og AK44 | Den gamle rekkefølgen med `monkeypatch`, og knappene | Begge; slå sammen for hånd |
| `vis()` på 8.44, linje 1515: `if (lov.ferdig) skriv("localStorage", vist, O.LUKKET)` | Det siste steget stopper selvåpningen | Bare «Utforsk selv» og «Fortsett til del 2» stopper den (svaret 14.12 kl. 01:08) | Ta bort linja og `lukket()`; «Lukk» og Esc i `tast()` kaller `avslutt()` som i 8.48 |
| `tests/test_omvisningen_8_37c_nettleser_svarene.py` på 8.44: `test_m4_lukk_og_esc_skriver_lukket` (linje 756) og `test_m4_ferdig_paa_siste_steg_skriver_lukket` (776) | Krever `lukket` etter «Lukk», Esc og det siste steget (svaret 13.12 kl. 13:02, M4) | Svaret 14.12 kl. 01:08: «Lukk» stopper bare denne gangen | Snu testene: etter «Lukk» og Esc står gangen («2» når den åpnet seg med «1» fra før), og det siste steget og «Ferdig» skriver ingenting. `test_lukk_i_del_1_stopper_bare_denne_gangen` i 8.48 prøver det samme med 8.44s nøkler |
| `test_m4_knappen_omvisning_teller_ikke` (8.44, linje 799) | «Omvisning» gir boksen, og gangene står («3» og `lukket`) | «Omvisning» gir valget i boksen | Står: boksen står med valget, og gangene er urørt |
| `test_th5_knappen_omvisning_skriver_flagget_i_fanen` (8.44, `test_omvisningen_8_37c_nettleser_svarene.py`) | «Omvisning» skriver `ose-omvisning-i-fanen-demo` med en gang, fordi `gaaTil()` skriver det | «Omvisning» viser valget, og `gaaTil()` kalles først når et valg er trykket | Forslag: testen trykker «Del 1» i valget før den leser flagget. Alternativet er at `visValget()` skriver flagget |
| `prd.md`, FR-109 (8.44 linje 681–684 og 699) | «til brukeren trykker «Lukk» eller Esc eller kommer til siste steg», «Gangene telles hver for seg i demoen og i den ekte versjonen», og «ikke etter «Lukk», Esc eller siste steg» | FR-109 fra `97d6f5ca` og `c8e1e231`: tre ganger, ikke etter at del 1 er gått gjennom | Ta 8.48s FR-109, med setningen om at gangene telles hver for seg fra 8.44, og én datert linje i `prd-endringslogg.md` |
| `docs/hjelp.md`, «Hva er «Omvisning»?» (8.44 linje 222) | «til du lukker den eller går til siste steg», «Demoen og den ekte versjonen teller hver for seg.», «Lukk», «Tilbake» og «Neste» på samme sted, og Esc i et «?» du har åpnet selv | 8.48s avsnitt, med L3 | Ta 8.48s avsnitt, med «Demoen og den ekte versjonen teller hver for seg.» fra 8.44, og plassen til avslutt-knappen etter spørsmål 11 |
| `tests/test_funnene_8_44_omvisning_nettleser.py::test_ak43_knappene_paa_samme_sted_i_alle_steg` (8.44, linje 424) | Krever at `.omvisning-lukk` har samme venstre og høyre kant, målt fra høyre, i alle steg | Avslutt-plassen har «Lukk», «Utforsk selv» og «Ferdig», som er ulikt brede | Mål «Tilbake» og «Neste» som før, og for avslutt bare kanten mot de to andre (høyre kant med 8.44s plassering, venstre kant med 8.48s) |
| Nøklene i nettlesertestene for 8.48 (`_foer`) | Leser `ose-omvisning-demo`/`-ekte` og `ose-omvisning-i-fanen-demo`/`-ekte`, ikke `ose-omvisning-vist` | `_foer` setter `ose-omvisning-vist` og `ose-omvisning-i-fanen` | Testene for 8.48 bruker 8.44s nøkler for demoen. Hva «ja» i den gamle nøkkelen betyr, er spørsmål 10 |
| `OEVERST = {15, 16}` i `test_omvisningen_i_to_deler_8_48_nettleser.py` (L9) | AK38: boksen står nede også i steg 15 og 16 (`boks="grafen"`) | Steg 15 og 16 er unntatt fra «samme sted», fordi boksen står øverst | Tøm `OEVERST`, så 15 og 16 måles som de andre, og `test_musa_naar_grafen_i_steg_16` regner med boksen nede |
| Lytterne som stopper trykk (M2) | Ingen lag og ingen lyttere; testene for G4 og ECH7 trykker på «?» og panelet med `click()` fra skriptet | `stoppUtenfor()` stopper bare det brukeren gjør (`isTrusted`) | Ingen konflikt i koden; testene på 8.44 som trykker med `click()`, går gjennom som før |
| Avtrykkene i `tests/test_docker.py` | Nye | Nye | Regnes ut på nytt etter sammenslåingen |

*Rettet 14.12 (gruppens svar kl. 10:50):* nøklene og `vistNoekkel`,
`iFanenNoekkel`, `data-versjon` i rammen, `"versjon"` i `_omvisningen()`
og `dataene()` i `test_omvisningen_8_37c.py` er bygget i 8.48 med teksten
fra 8.44, så de radene slås sammen uten konflikt i innholdet. Avslutt står
til høyre som i 8.44 (spørsmål 11). Resten av radene gjøres ved
sammenslåingen, etter forslagene i tabellen.

**Ulik regel:** i 8.44 stopper «Lukk», Esc og det siste steget at omvisningen
åpner seg selv (AK44, svaret 12.12 kl. 17:55, og svaret 13.12 kl. 13:02 for
M4). Instruksjonen for 8.48 sier bare at
den ikke åpner seg etter at del 1 er gått gjennom. Spørsmål 3.

## Til gruppen

### Nye tekster som ikke står ordrett i instruksjonen

Hver tekst er ordrett slik den står i appen etter 8.48. [navn] og [symbol]
fylles inn fra eksempelet.

| Steg | Før | Etter |
|---|---|---|
| 3, tittel | «Lurer du på noe? Trykk på ?» | «Lurer du på noe? Se etter ?» |
| 3 | «Trykk på ? ved en overskrift for å få en forklaring. Her er hjelpen for Signalstyrke åpnet til venstre.» | «Når omvisningen er ferdig, kan du trykke på ? ved en overskrift for å få en forklaring. Her er hjelpen for Signalstyrke åpnet til venstre.» (mønsteret fra instruksjonen) |
| 3 | «Lukk: trykk på ? igjen, eller på [Lukk].» | «Den lukkes med ? igjen, eller med [Lukk].» |
| 5 | «tom stjerne: ikke i Min liste. Trykk for å legge den til» | «tom stjerne: ikke i Min liste. Et trykk legger den til» |
| 6, tittel | «Trykk på et selskap» | «Her går du inn på aksjesiden» |
| 6 | «Trykk på et selskap for å gå rett til aksjesiden. Det virker overalt der et selskap står.» | «Når omvisningen er ferdig, kan du trykke på et selskap for å gå rett til aksjesiden. Det virker overalt der et selskap står.» (mønsteret) |
| 8 | «Trykk på en overskrift for å sortere. Her er tabellen sortert på Endring.» | «Når omvisningen er ferdig, kan du trykke på en overskrift for å sortere. Her er tabellen sortert på Endring.» |
| 8, grått | «Trykk to ganger for motsatt vei. «Standard rekkefølge» tar deg tilbake: …» | «To trykk gir motsatt vei. «Standard rekkefølge» tar deg tilbake: de som skilte seg ut, øverst.» |
| 11 | «trykk på merket over en søyle for å gå rett til aksjen» | «når omvisningen er ferdig, kan du trykke på merket over en søyle for å gå rett til aksjen» (mønsteret, liten forbokstav som de andre radene) |
| 18 | «… Trykk på en dag for hele siden den dagen.» | «hver børsdag: retningen, de tre merkene og signalstyrken. Et trykk på en dag viser hele siden den dagen.» |
| 22 | «… Trykk der for å gå tilbake.» | «Øverst står siden du kom fra, for eksempel ‹ Min liste, ‹ Markedsoversikt eller ‹ Børsometer. Når omvisningen er ferdig, kan du trykke der for å gå tilbake.» (*Rettet 14.12, L6:* «‹ Min liste,» er lagt til) |
| 23 | «Slik leser du børsometeret: fargene, rammene og størrelsen. Neste steg viser dem på kartet.» | I to deler: «Slik leser du børsometeret: fargene, rammene og størrelsen.» (står alene i del 2) |
| 24, grått | «Trykk på en rute, for eksempel [symbol], for å gå rett til aksjesiden.» | «Når omvisningen er ferdig, kan du trykke på en rute, for eksempel [symbol], for å gå rett til aksjesiden.» |
| 25 | «trykk igjen for å lukke» | «et nytt trykk lukker tabellen» |
| 26 | «i Min liste: trykk for å ta den ut» | «i Min liste: et trykk tar den ut» |
| 26 | «ikke i Min liste: trykk for å ta den inn» | «ikke i Min liste: et trykk tar den inn» |
| Valget under «Omvisning» | – | Tittelen «Omvisning», og «Lukk» på plassen til «Lukk» |
| Det siste steget | «Ferdig» der «Neste» sto, uten «Lukk» | «Ferdig» på plassen til «Lukk», og «Neste» som ikke kan trykkes |

Tekstene i dokumentene er også nye, med de samme ordene som over:
avsnittet «Hva er «Omvisning»?» i `docs/hjelp.md` og FR-109 i `prd.md`, med
en datert linje i `prd-endringslogg.md`. I `docs/hjelp.md` er setningen om at
omvisningen lukkes «også når du trykker «Følg» eller «Bytt inn» på en rad»
tatt bort, fordi laget over siden tar imot trykket nå. Koden som lukker
omvisningen da, står (`sammeAdresse`).

Del 2 har ingen andre steg som forutsetter del 1: steg 9 («Hvordan KI holdes
i sjakk, ser du på aksjesiden.») og 25 («Tallene bak kartet …», etter steg 23
om kartet) står alene. Steg 13 og 14 viser til «steg 2», som er steg 2 også i
del 1.

### Etter gjennomgangen 14.12

Rettet etter gjennomgangen 14.12 (fire roller, TRIAGE.md), med de lave som
foreslått (stående regel 08.12 kl. 21:43). Spørsmål 10 og 11 under er
middels og står åpne til gruppen har svart (regel 25).

**M2 og M1.** Laget over siden er byttet med lyttere i fangstfasen (valg b).
Instruksjonen sier «Mens omvisningen er åpen, kan man ikke trykke på siden
bak, bare på knappene i boksen (et lag over siden).» Trykkene stoppes som
før, men ingenting ligger over siden, så siden og tabellen kan rulles og
musa når grafen. Teksten i steg 16, «Før musa over grafen for å se tallene
hver dag.», kan da stå (M1). Var «et lag» ment bokstavelig, er valg (a) det
andre: laget står, og `rull()` ruller tabellen sidelengs til det ringede, og
steg 16 får «Når omvisningen er ferdig, kan du føre musa over grafen for å se
tallene hver dag.». Lenker og knapper på siden viser fortsatt hånden når
musa står over dem, selv om et trykk ikke gjør noe.

**Nye tekster, ordrett:**

- Steg 22 (L6): «Øverst står siden du kom fra, for eksempel ‹ Min liste,
  ‹ Markedsoversikt eller ‹ Børsometer. Når omvisningen er ferdig, kan du
  trykke der for å gå tilbake.»
- `docs/hjelp.md` (L3): «Mens boksen er åpen, virker bare knappene i boksen og
  i hjelpen den åpner: et trykk på siden gjør ingenting, og omvisningen viser
  selv det stegene forklarer.» og «Esc lukker også.» Var «… virker bare
  knappene i den: …» og «Esc lukker også, men har du åpnet et «?» selv,
  lukker Esc bare det.»
- README-en, «Ekstra, ferdig» (L10): ««Omvisning», som går gjennom oversikten
  og de andre sidene, og starter av seg selv de tre første gangene». Var «…
  og starter av seg selv første gang».
- FR-109 (M2): «Mens omvisningen er åpen, når et trykk på siden ikke siden,
  men siden kan rulles, og ingen tekst i den ber brukeren trykke på noe på
  siden.» Linja i `prd-endringslogg.md`: «*Endret 2026-12-14 (FR-109, story
  8.48, gjennomgangen 14.12, M2):* mens omvisningen er åpen, når et trykk på
  siden ikke siden, men siden kan rulles. Det var et lag over siden som tok
  imot trykkene, og det tok også rulling og musa. Kravet om at man ikke kan
  trykke på siden bak, er uendret.»
- `EXPERIENCE.md` (L10): en Rettet-linje under tabellen med «Omvisning», om
  de to delene, tellerne, knappene, valget, de tre gangene og trykkene som
  stoppes.

**De nye setningene i `docs/hjelp.md` fra 8.48, ordrett (L11).** Avsnittet
«Hva er «Omvisning»?» har disse setningene som ikke sto der på `9b587a72`:

- «De tre første gangene appen åpnes, starter del 1 av omvisningen av seg selv på oversikten, men ikke etter at du har gått gjennom del 1 og valgt «Utforsk selv» eller «Fortsett til del 2».»
- «Lukker du den før, starter den igjen neste gang, til den har startet tre ganger i alt.»
- «Hvor mange ganger den har startet, og om del 1 er gått gjennom, huskes i nettleseren, ikke i appen; er lagringen i nettleseren slått av, starter den igjen neste gang.»
- ««Omvisning» øverst åpner et lite valg: «Del 1: Hvilke aksjer skilte seg ut – og hvorfor?», «Del 2: Slik bruker du resten av appen» og «Hele omvisningen».»
- «Boksen vokser oppover, og «Tilbake» og «Neste» står på samme sted i alle stegene.»
- «Knappen som avslutter, har sin egen plass til venstre: «Lukk», «Utforsk selv» etter del 1 og «Ferdig» i det siste steget, der «Neste» ikke kan trykkes.» *Rettet 14.12 (svaret kl. 10:50, spørsmål 11):* står nå med «til høyre, rett foran «Tilbake»» (se «Gruppens svar 14.12 kl. 10:50»).
- «Mens boksen er åpen, virker bare knappene i boksen og i hjelpen den åpner: et trykk på siden gjør ingenting, og omvisningen viser selv det stegene forklarer.»
- «Esc lukker også.»
- «Omvisningen har 30 steg i demoen og 29 i den ekte versjonen, i to deler.»
- «Del 1, «Hvilke aksjer skilte seg ut – og hvorfor?», har 13 steg.»
- «Først oversikten: hva appen sjekker, et eksempel med den øverste aksjen i tabellen og tallene bak de tre sjekkene, og navnene, der du går inn på aksjesiden.»
- «Så aksjesiden for den samme aksjen: toppen, tallene bak hver sjekk, kursgrafen, «Signalet forklart» og «Signalet dag for dag».»
- «Så tilbake til oversikten: tabellen med stjernene og «Dine egne aksjer», kartet i børsometeret, der ruta til den samme aksjen er ringet inn, og til slutt spørsmålstegnene, der hjelpen for Signalstyrke åpnes, til venstre fra 1056 px og ellers under «?», og lukkes igjen når du går videre, uten at valget ditt for hvor hjelpen står, endres; har du «Mine notater» åpent, står panelet til venstre under hjelpen i det steget.»
- «Etter del 1 spør omvisningen om du vil utforske appen selv eller fortsette til del 2, «Slik bruker du resten av appen», som har 17 steg i demoen og 16 i den ekte versjonen.»
- «Først oversikten: overskriften, signalstyrken og retningen, sorteringen, der tabellen er sortert på Endring til du går videre, knappene for dagen og perioden, hovedindeksen og «Børsdagen kort fortalt».»
- «Så børsometeret: overskriften og de to kortene, og tabellen under, som åpnes hvis du har lukket den, og lukkes igjen etterpå.»
- «Så Min liste med stjernene og «Alle» og «Min liste», og aksjesiden åpnet derfra, med «‹ Min liste» øverst: lenken til investorsiden, notatene, panelet «Mine notater», som åpnes til venstre fra 1056 px og lukkes igjen når du går videre, uten at valgene dine for panelet endres; har du panelet åpent fra før, står det til venstre i steget og åpent etterpå, og smalere ringes bare knappen, og lenken tilbake øverst.»
- «Telleren teller hver del for seg, for eksempel «Del 1: 3 av 13», og bare stegene som vises.»
- «Går du tilbake i nettleseren, eller til en annen adresse selv, lukkes omvisningen.»

### Spørsmål

Svarene 14.12 kl. 01:08: spørsmål 1 og 3 er svart under hvert. De lave
(2 og 4–9) er som foreslått (stående regel 08.12 kl. 21:43). Setningen som er
tatt bort i `docs/hjelp.md`, kan stå bort. Ingen står åpne på middels.

1. **Del 1 har 13 steg, ikke 12 (middels).** «15 Kursgrafen» er to steg i
   dag (15 «Linjene i grafen» og 16 «Merkene på kurslinja», delt av 8.39).
   Forslag: begge i del 1, så telleren viser «Del 1: 1 av 13». Alternativet
   er å flytte steg 16 til del 2 etter steg 19, så del 1 har 12, med én linje
   (`DEL_1` og `DEL_2`).

   *Svar 14.12 kl. 01:08 (gruppen, rådet anbefalte det):* «Del 1 får 13 steg,
   fordi kursgrafen er to steg i appen; telleren viser «Del 1: 1 av 13».»
   Som bygget.
2. **«Fortsett til del 2» og «Neste» like brede (lav).** For at «Tilbake»
   ikke skal flytte seg, er knappen på Nestes plass 12,5em bred i alle steg fra
   640 px, også når den heter «Neste». Forslag: som bygget.
3. **«Lukk» og de tre gangene (middels, bare når 8.44 også er flettet).** 8.44
   lar «Lukk», Esc og «Ferdig» stoppe at omvisningen åpner seg selv. 8.48 lar
   bare del 1 gjennomgått stoppe det. Forslag: begge stopper det når 8.44 er
   flettet, fordi svaret 12.12 kl. 17:55 ikke er trukket tilbake.

   *Svar 14.12 kl. 01:08 (gruppen, rådet anbefalte det):* «Lukk» midt i del 1
   stopper bare denne gangen: omvisningen åpner seg igjen neste gang, høyst 3
   ganger i alt, og slutter først etter «Utforsk selv» eller «Fortsett til
   del 2». Det gjelder også etter at 8.44 er flettet. Bygget i `b00255d1`:
   «Neste» fra del 1 til del 2 i hele omvisningen skriver heller ikke lenger
   at del 1 er gått gjennom, og `docs/hjelp.md` sier at den starter igjen til
   den har startet tre ganger. Ny tekst der: «Lukker du den før, starter den
   igjen neste gang, til den har startet tre ganger i alt.»
4. **«Hele omvisningen» uten valgsteget (lav).** Forslag: del 1 og del 2 rett
   etter hverandre, fordi valget alt er gjort.
5. **Under 640 px (lav).** Knappene har sin egen bredde, fordi tre knapper og
   en bred «Fortsett til del 2» ikke får plass på 390 px. «Tilbake» kan da
   flytte seg litt i valgsteget. Forslag: som bygget.
6. **«notatene» i valgsteget med «Notater» av (lav).** Teksten er ordrett og
   nevner notatene også når stegene om dem ikke står. Forslag: som den er.
7. **README-en (lav).** «Første gang åpner omvisningen seg selv» (linje 15)
   og «Første gang starter omvisningen av seg selv på oversikten, og
   «Omvisning» øverst starter den igjen» (linje 79) stemmer fortsatt, men
   sier ikke at den åpner seg tre ganger, på del 1, og at «Omvisning» gir et
   valg. Begge setningene er låst av tester (`test_vis_meg_rundt_8_26.py` og
   avtrykket i `test_readme_runden_9_32.py`). Forslag: som de er; rettes de,
   rettes testene i samme commit.
8. **Nettlesertestene bare i demoen (lav).** Rekkefølgen, tellerne og
   tekstene uten «trykk» er prøvd for demoen og den ekte uten nettleser.
   Knappene, laget, valgsteget, valget og de tre gangene er prøvd i
   nettleseren bare i demoen, fordi steg 19 og 20 hoppes over i den ekte når
   aksjen ikke har en lenke til investorsiden, så delene på sidene er ulike.
   Skriptet er det samme. Forslag: som bygget.
9. **De gamle testene kjører den gamle rekkefølgen (lav).** Testene fra 8.37c,
   8.38 og 8.39 som går gjennom stegene, kjører med
   `REKKEFOELGE = GAMMEL_REKKEFOELGE` (en `autouse`-fikstur i hver fil). Det
   er testen for den gamle rekkefølgen (AK2). Den nye prøves i de to nye
   filene: alle sidene, knappene på samme sted i hele omvisningen og
   tekstene, men ikke ringene og rullingen steg for steg. Forslag: som bygget.

### Spørsmål etter gjennomgangen 14.12

Svarene 14.12 kl. 10:50 står under «Gruppens svar 14.12 kl. 10:50».

10. **«ja» fra før med 8.44s nøkler (middels, M4).** På 8.44 (`983a2c16`) er
    gangene lagret i `ose-omvisning-demo` og `ose-omvisning-ekte`, og flagget
    for fanen i `ose-omvisning-i-fanen-demo` og `-ekte`. Den gamle nøkkelen
    `ose-omvisning-vist` leses ikke og regnes som ingen gang. AK10 sier at
    omvisningen ikke åpner seg selv etter «ja» fra før, og nettlesertestene
    for 8.48 setter de gamle nøklene. Med 8.44s nøkler får en bruker som så
    omvisningen før, del 1 opptil tre ganger. To veier: (a) 8.44s regel: den
    gamle nøkkelen leses ikke, AK10 rettes til det, og testene for 8.48
    bruker `ose-omvisning-demo` og `ose-omvisning-i-fanen-demo`; (b) den gamle
    nøkkelen leses én gang: står det «ja» der, skrives `del1` i nøkkelen for
    versjonen, så den ikke åpner seg selv. Den gamle nøkkelen er felles for
    demoen og den ekte versjonen, så (b) stopper begge. Forslag: (a), fordi
    del 1 er nytt innhold og «Utforsk selv» stopper den. Ikke bygget.
11. **Avslutt-knappen til venstre eller høyre (middels, M5).** 8.44 har «Lukk»
    til høyre sammen med «Tilbake» og «Neste» (AK43 c, svaret 12.12 kl.
    16:30). 8.48 har knappen som avslutter, til venstre, og `docs/hjelp.md`
    sier «har sin egen plass til venstre». Instruksjonen kl. 23:47 sier bare
    «avslutt (Lukk / Utforsk selv / Ferdig) står alltid på en egen plass».
    Begge gir en egen plass: til høyre står kanten mot «Tilbake» fast, til
    venstre den ytre kanten. Forslag: høyre, fordi svaret 12.12 kl. 16:30 ikke
    er trukket tilbake; da rettes stilarket og setningen i `docs/hjelp.md`.
    Velger gruppen venstre, rettes AK43-testen på 8.44 til det.
12. **Esc i valgsteget (lav, L12).** Esc i valgsteget lukker som «Lukk», og
    del 1 regnes ikke som gått gjennom, mens «Utforsk selv» på samme plass
    skriver `del1`. Forslag: som bygget, låst med en test etter svaret.
13. **«Ferdig» etter «Hele omvisningen» eller «Del 2» (lav, L13).** Det
    stopper ikke selvåpningen, ordrett etter svaret 14.12 kl. 01:08. Forslag:
    som bygget; spørsmålet er om «Ferdig» etter hele omvisningen skal telle
    som at del 1 er gått gjennom.
14. **Hjelpen i steg 3 sier «Lukk: trykk på samme ? igjen …» (lav, L14).**
    «?» kan ikke trykkes mens omvisningen står. Forslag: som den er, fordi
    hjelpeteksten gjelder utenfor omvisningen og «Lukk» i hjelpen virker.
15. **«Legg til aksjer …» (steg 12) og «Bla, eller velg en dag» (steg 10) (lav,
    L15).** Begge ber om noe på siden. Forslag: som de er, fordi de beskriver
    hva knappen gjør; alternativet er mønsteret «Når omvisningen er ferdig,
    kan du …».
16. **Aksjesiden «fra Min liste» med en aksje som ikke er i Min liste (lav,
    L16).** Del 2 viser eksempelaksjen med «‹ Min liste» også når den ikke er
    i lista. Forslag: som bygget.
17. **Uten lagring i nettleseren (lav, L17).** Omvisningen åpner seg selv ved
    hver lasting av oversikten, som før 8.48. Forslag: løses av 8.44s
    `kanLagre()` ved sammenslåingen.
18. **Demoen og den ekte deler nøkkelen (lav, L18).** Forslag: løses av 8.44s
    nøkler ved sammenslåingen (spørsmål 10).

### Gruppens svar 14.12 kl. 10:50

Rådet anbefalte alle. Ført 11:04 (`date`).

- **Spørsmål 11 (M5):** «Lukk» står til høyre, som AK43 c i 8.44 (svaret
  12.12 kl. 16:30). Bygget: `margin-right: auto` er tatt bort fra
  `.omvisning-lukk`, så knappen som avslutter, står rett foran «Tilbake»,
  med høyre kant på samme sted i alle steg. Ny tekst i `docs/hjelp.md`:
  «Knappen som avslutter, har sin egen plass til høyre, rett foran
  «Tilbake»: «Lukk», «Utforsk selv» etter del 1 og «Ferdig» i det siste
  steget, der «Neste» ikke kan trykkes.»
- **Spørsmål 10 (M4):** «ja» fra før følger regelen fra 8.44 (valg a): den
  gamle nøkkelen `ose-omvisning-vist` leses ikke, og en som har sett
  omvisningen før, får del 1 opptil tre ganger. AK10 er rettet. Valget:
  nøklene per versjon er bygget nå, med navnene, funksjonene
  (`vistNoekkel`, `iFanenNoekkel`) og kommentarene fra 8.44, og
  `data-versjon` i rammen og `"versjon"` i `_omvisningen()` med samme
  linje som på 8.44. Grunnen: når 8.44 legges oppå, er de samme linjene
  like på begge grenene, og bare `LUKKET`, `PROEVE` og `kanLagre()` er
  igjen å ta stilling til. Testene for 8.48 og 8.37c bruker 8.44s nøkler,
  med samme tekst som på 8.44 i `_foer` og `dataene()`. Nye tekster: i
  `docs/hjelp.md` «Demoen og den ekte versjonen teller hver for seg.» (fra
  8.44), i FR-109 «Gangene telles hver for seg i demoen og i den ekte
  versjonen.» (fra 8.44), og i `prd-endringslogg.md`: «*Endret 2026-12-14
  (FR-109, story 8.48, gruppens svar 14.12 kl. 10:50, spørsmål 10):* gangene
  omvisningen starter av seg selv, telles hver for seg i demoen og i den
  ekte versjonen, som i 8.44. Det som ble husket før 8.48, leses ikke, så en
  som har sett omvisningen før, kan få del 1 opptil tre ganger. Kravet er
  ellers uendret.»
- **FR-109** (`c8e1e231`) beholdes.
- **Spørsmål 12 (L12):** som bygget: Esc i valgsteget lukker som «Lukk», og
  del 1 regnes ikke som gått gjennom. Låst med
  `test_esc_i_valgsteget_stopper_bare_denne_gangen`.
- **Spørsmål 13 (L13):** som bygget: «Ferdig» etter «Hele omvisningen» eller
  «Del 2» stopper ikke selvåpningen.
- **Spørsmål 14 (L14):** hjelpeteksten i steg 3 står som den er.
- **Spørsmål 15 (L15):** steg 10 og 12 står som de er.
- **Spørsmål 16 (L16):** som bygget.
- **Spørsmål 17 (L17):** løses av 8.44s `kanLagre()` ved sammenslåingen;
  ikke bygget i 8.48.
- **Spørsmål 18 (L18):** løst nå, med nøklene for hver versjon (spørsmål 10).
- **M5-radene i «Kollisjoner med 8.44»:** etter forslagene, ved
  sammenslåingen: `test_th5_…` trykker «Del 1» i valget før den leser
  flagget; `test_ak43_…` måler «Tilbake», «Neste» og høyre kant av avslutt;
  `OEVERST` tømmes; linja i `vis()` på 8.44 som skriver `LUKKET`, og
  `lukket()` tas bort; `test_m4_…` snus.

Ingen spørsmål står åpne på middels eller over.

Underveis: `test_ingen_tekst_ber_om_et_trykk[ekte]` feilet fordi
investorsiden svarer 404 i den ekte versjonen og har ingen omvisning. Testen
hopper over den siden i den ekte versjonen og sjekker at den er uten
omvisning.

## Det som ble gjort

Ført 14.12 kl. 00:42 (`date`). pytest er ikke kjørt, etter
instruksjonen: vinduet sier fra når det er 8.48s tur.

| Commit | Hva |
|---|---|
| `d84a3f42` | Funnet i `docs/brukertest.md` |
| `a8d78554` | Denne spesifikasjonen |
| `d9914939` | 8.48 i `epics.md` og `sprint-status.yaml` |
| `9a78a6a1` | Testene uten nettleser, som feiler før koden |
| `75ed1b8c` | Nettlesertestene, som feiler før koden |
| `920f0f5b` | `omvisning.py`: rekkefølgen, delene, valgsteget, `fra` og tekstene uten «trykk»; de gamle testene med den gamle rekkefølgen og de nye tekstene; avtrykkene |
| `ec7ae266` | `hjelp.js` og `stil.css`: telleren per del, valgsteget, knappene, valget under «Omvisning», laget over siden, fokuset og de tre gangene; `docs/hjelp.md`; testen for knappene i det siste steget; avtrykkene |
| `97d6f5ca` | FR-109 i `prd.md` og linjen i `prd-endringslogg.md` |
| `35d81d2f` | Denne delen og spørsmål 7–9 |
| `f1e6e01e` | Testene for «Lukk» og Esc i del 1 og hele omvisningen etter svaret kl. 01:08 (den siste feiler før koden) |
| `b00255d1` | Selvåpningen slutter bare etter «Utforsk selv» eller «Fortsett til del 2»; `docs/hjelp.md`; avtrykkene |
| `ffd59872` | M2: testene for trykk som stoppes uten lag, tabellen ved 390 px, grafen i steg 16, panelet i steg 27 (L7) og valget (feiler før koden) |
| `71d3fa15` | M2: lyttere i fangstfasen i stedet for laget; avtrykkene |
| `65669249` | M3: testen for høyst én selvåpning i fanen (vakt) |
| `ef1340ee` | L1: testen for fokus etter Tab og Shift+Tab (feiler før koden) |
| `35c22d0b` | L1: fokus til den første eller siste knappen; avtrykkene |
| `68ba9557` | L8: testen for fokus og trykk i hjelpen i steg 3 (vakt) |
| `8e0ccd9f` | L4: testen for `aria-modal` i steg 3 (feiler før koden) |
| `32d2c70f` | L4: `aria-modal="false"` i steg 3; avtrykkene |
| `b0767bc2` | L6: teksten i steg 22 i 8.37c-testen (feiler før koden) |
| `fd615640` | L6: «‹ Min liste» i steg 22; avtrykkene |
| `435728b5` | L3: `docs/hjelp.md` |
| `586d9ecd` | L10: README-en med avtrykket i `test_readme_runden_9_32.py`, og `EXPERIENCE.md` |
| `14e81a0b`, `512b75ab`, `a76d4ec6` | M2, L2 og L5 i denne spesifikasjonen |
| `c8e1e231` | FR-109 og `prd-endringslogg.md` etter M2 |
| `477e12c4` | M5: kollisjonstabellen |
| `e500da1a` | M2: testen for grafen tar grafen som synes |
| `a54c1e9f` | `origin/main` flettet inn (konflikten i `docs/brukertest.md` var bare `updated`) |
| `4a2c382b` | Spørsmål 11: testene for avslutt til høyre (feiler før koden) |
| `040176ae` | Spørsmål 11: avslutt til høyre i `stil.css` og `docs/hjelp.md`; avtrykkene |
| `e5c0f6bd` | Spørsmål 10: testene for nøklene fra 8.44 (feiler før koden) |
| `1f283f3d` | Spørsmål 10: én nøkkel for hver versjon i `hjelp.js`, `data-versjon` i rammen; avtrykkene |
| `28553306` | Testen for «trykk» hopper over investorsiden i den ekte versjonen |
| `aad30ef2` | Spørsmål 12: testen for Esc i valgsteget (vakt) |
| `b5d3853b` | Spørsmål 10: FR-109, `prd-endringslogg.md` og `docs/hjelp.md` |

Testene som skal kjøres røde på commitene før koden: `9a78a6a1` og
`75ed1b8c` (de to nye filene, på `75ed1b8c`), og `f1e6e01e` for
`test_hele_omvisningen_stopper_ikke_selvaapningen`, og grønne på grenen etterpå,
med hele pakken.

Etter gjennomgangen, ført 14.12 kl. 06:23 (`date`): røde på `ffd59872` (de nye
testene for M2 i nettlesertestene, med fila fra `e500da1a`), `ef1340ee`
(`test_fokus_tilbake_til_knappen_etter_retningen`), `8e0ccd9f`
(`test_boksen_er_ikke_modal_for_skjermleseren_i_steg_3`) og `b0767bc2`
(tekstene i `test_omvisningen_8_37c.py`). `65669249` og `68ba9557` er vakter,
grønne også på forelderen.

Gjenstår: pytest (rødt og grønt), gjennomgangen, CI, PR-en, at gruppen
prøver del 1 mandag, sammenslåingen med
8.44 når den er flettet, og bildene etter flettingen.

*Ferdig 2026-12-14:* flettet i `5bbccd5e` (#221) etter gruppens svar kl. 10:50, låst til head-en `90d48d08`, med CI grønn i alle fire jobbene (run 49272752667). Ingen ny migrering. Radene i `docs/kvalitetssikring.md` er ført.
