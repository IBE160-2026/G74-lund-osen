---
title: 'Story 8.43: Tre nivåer for omsetning på «Følg en aksje»'
type: 'feature'
created: '2026-12-11'
updated: '2026-12-12T16:27'
status: 'done'
route: 'dispatch'
baseline_commit: '7857aa06'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-10.md'
  - '{project-root}/docs/ai-prompts/2026-12-11.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-38-de-smaa-tekstene.md'
  - '{project-root}/_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/malinger.md'
  - '{project-root}/docs/ux-logg.md'
---

Skrevet 11.12 kl. 11:25 (`date`) på grenen `story-8-43-tre-nivaaer`, som står
på `7857aa06` (`origin/main`). **Ingenting er bygget:** ingen kode, ingen
tester, ingen pytest og ingen dokumenter utenom denne spesifikasjonen. Basen,
DB-kopiene og `data/` er ikke lest, og ingen API-kall eller modell er brukt.
Storyen bygges lørdag oppå main etter at 8.42 er flettet (svaret 10.12 kl.
21:35, steg 2), når gruppen har valgt grensene (spørsmål 1) og svart på
spørsmålene på middels (regel 25). De lave bygges med forslaget etter den
stående regelen 08.12 kl. 21:43.

## Storyen

Som **bruker som velger en aksje å følge** vil jeg se aksjene på «Følg en
aksje» delt i nivåer etter hvor mye de omsettes, så jeg ser hvor skillet går
mellom aksjene grensene i sjekkene er satt for, og dem som handles mindre, uten
at appen sier noe om hvor sikkert signalet er.

## Grunnlaget

Alt i tabellen er lest ordrett i denne økta.

| Kilde | Hva den avgjør |
|---|---|
| Beskjeden 10.12 kl. 15:36, steg 1–2 (`docs/ai-prompts/2026-12-10.md` 224–242) | Oppdraget: «Bare visning. Sjekkene, grensene i dem og «Over 32 MNOK» som nivået grensene er satt for (U141) endres ikke. Filteret får tre nivåer pluss «Alle», tegnet som valgene i appen i dag. Teksten ved «Utenfor målingen» står som vedtatt 15:36.» Steg 2: forslag til «de to nedre grensene i MNOK», hva som er målt og ikke, hva en måling ville kreve, «Appen skal ikke påstå noe om hvor sikkert signalet er som ikke er målt (spørsmål 46). Gruppen velger grensene.» |
| Svaret 10.12 kl. 15:36 på merknaden i 8.38 (`2026-12-10.md` 204–220) | «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.», «Samme setning overalt der forklaringen står» |
| Svaret 10.12 kl. 21:35 (`2026-12-10.md` 429–445) | Spesifikasjonen fredag på egen gren, uten pytest og bygging; bygging lørdag oppå main etter 8.42 |
| Statusen 11.12 kl. 11:17 og svaret kl. 11:20 (`docs/ai-prompts/2026-12-11.md` 10–36) | 8.42 er under bygging (#215); vakten for «handl» rettes så bare «handles mer» og «handles lite» slipper gjennom |
| Spørsmål 46 og AK7–AK10 i `spec-8-38-de-smaa-tekstene.md` (373–395, 1309–1325, 1822–1830) | Linja under «Målt omsetning», merket forklart, «Under 32 MNOK (kan følges)», tallene og de grå knappene; «mindre sikkert» er tatt bort |
| `docs/ux-logg.md` 807 (U141) | Testpersonen leste «Utenfor målingen» som at aksjen ikke kan velges |

## Det som er slått opp

Linjenumrene gjelder `7857aa06`, utenom der en annen gren er nevnt.

### Følg-siden og filteret i dag

- **Filteret** er `<fieldset class="omsetningsfilter">` med overskriften «Målt
  omsetning» (`src/templates/folg.html` 123–127): radioknapper i `label.valgbrikke`,
  tall på hver knapp som bransjene, en knapp med 0 grå (`tom`) og `disabled`,
  og linja `valg.omsetningslinje()` under (126).
- **Knappene** kommer fra `ferdige_lister.omsetningsfilter()` (357–378):
  «Alle», «Over 32 MNOK», «Under 32 MNOK (kan følges)» og «Ikke målt ennå», med
  nøklene `""`, `over`, `under` og `ikke`. 32 er `f"{GRENSE_MNOK:.0f}"`, regnet
  når siden vises (8.38, AK9).
- **Gruppen for en rad:** `omsetningsgruppe()` (381–386), `filtrer()` (505–525)
  uten skript, og `FOLGLISTA.passer()` i `src/static/hjelp.js` (405–410) med
  `data-omsetning` fra raden (`folg.html` 91). Skriptet filtrerer med en gang
  (`hjelp.js` 1244–1267), og «Vis» virker uten skript (`folg.html` 108, 134).
- **Tallene på knappene** teller alle som kan følges, ikke bare det som er
  filtrert (`app.py` 3382–3384). En tom liste etter en knapp med 0 har sin egen
  grunn (`tomme_grunner()`, `app.py` 3297–3309). Et ukjent valg i adressen blir
  «Alle» (3365–3367).
- **Merket «Utenfor målingen»** står i raden når `Foelgbar.utenfor` er sann
  (`ferdige_lister.py` 439–444, `folg.html` 93), med forklaringen
  `valg.UTENFOR_FORKLART` (`valg.py` 113), som er setningen vedtatt 10.12 kl. 15:36.
  En aksje som ikke er målt, har «ikke målt ennå» og ikke merket i lista.
- **Grensen** er `GRENSE_MNOK = 32.0` (`valg.py` 55–57), og
  `utenfor_maalingen()` (104–106) sier under 32 MNOK eller ikke målt. Den samme
  regelen gir merket hentingen sender til modellen (`ferdige_lister.egne_utenfor`,
  723–737; `ki_grunnlag.py` 13–14 og 120–150; `docs/hjelp.md` 200).
- **«Dine egne aksjer»** (`_egne.html`) har ikke filteret; hjelpen der,
  `dine_egne_aksjer`, nevner 32 MNOK (`hjelpetekster.py` 907–919).
- **Medianen** står på hver rad som «ca. … MNOK» med én desimal
  (`tall(…, 'mnok')`, `tallformat.py` 33) og datoen, «målt …» eller «regnet av
  kursene til …» (`folg.html` 93). Den er den siste målingen i `omsetning`, eller
  regnet av kursene for aksjer appen følger eller har fulgt
  (`ferdige_lister.foelgbare`, 447–493; `medianene`, 672–704). Aksjene appen
  følger nå, står ikke på siden (`app.py` 3373).

### Hvordan omsetningen måles og lagres

- **Utregningen:** `volume × close` per handelsdag, medianen over tre måneder
  bakover fra børsdagen, og en dag med volum 0 er med som 0
  (`omsetningsregning.py` 14, 30–35, 51–80). Tabellen `omsetning` har også
  `handelsdager`, `dager_uten_volum` og `rader_uten_tall`
  (`src/migrasjoner/0008_omsetning.sql` 17–24), men ingen side viser dem.
- **Målingen:** `fetch_prices.py --maal-omsetning` (2293, 2316), kjørt av
  kveldsjobben etter hentingen med kallene som er igjen, aldri bonuskvoten, den
  eldste målingen først, og de 20 mest omsatte utenfor lista lørdag
  (`omsetning.py` 1–49, `prd.md` FR-413 1306–1331). Ett kall henter bare
  vinduet på tre måneder (`omsetning.py` 722), ikke et år.
- **Lista over Oslo Børs:** fila `data/proever/symbolliste-OL-2026-10-22.json`
  (`boerslista.py` 14–16), som ikke spores. Den har feltene `Code`, `Country`,
  `Currency`, `Exchange`, `Isin`, `Name` og `Type`, 297 «Common Stock», og
  **ingen tall om omsetning** (`malinger.md` §40, 4270–4271). Appen leser bare
  koden og navnet (`valg.les_boerslista`, `valg.py` 482–498).

### Hva som er målt, og hva som ikke er det

- **Grensene i sjekkene er satt for de 15.** Parametrene (terskel,
  volumfaktor, nøytralsone) ble låst 21.09 mot 199 handelsdager for de 15,
  2 985 aksjedager, med 15 kall (`malinger.md` §7.4, 673–720), og vinduene
  22.09 mot de samme 2 985 aksjedagene (`signalberegning.py` 31–41,
  `malinger.md` §9). Hver måling fra §50 til §53 slutter med «Parametrene i
  signalet er låst og målt på de 15 (AD-13).» (5552–5553, 5865–5866).
- **Det som ble målt, er hvordan sjekkene oppfører seg,** ikke om signalet
  treffer: hvor mange aksjer som slår ut per dag, hvor mange dager som er uten
  utslag, og fordelingen på styrke og retning (§7.4, tabellene 695–718). Ingen
  måling i `malinger.md` sier noe om hvor sikkert signalet er, heller ikke for
  de 15.
- **Den laveste av de 15 var MPCC, 32,3 MNOK** i målingen 20.09 (`malinger.md`
  §1, 86; `prd.md` §3, 357). Derfra kommer 32 (`valg.py` 55–56). Kriteriet i
  `prd.md` §3 er «over 25 MNOK» (324). De to tallene spriker ikke om det de er
  enige om: grensene er målt på de 15, og den laveste av dem lå over 32
  (`prd.md` 359–365). Regel 12: 25 er kriteriet for universet, 32 er grensen
  for merket, og 8.43 endrer ingen av dem.
- **Under 32 MNOK er sjekkene ikke prøvd ut.** Ingen måling har regnet
  signalet for en aksje under 32 MNOK.
- **Det eneste koden viser om et skille,** er Interesse når medianvolumet de
  20 dagene før er 0: da finnes ikke forholdstallet, sjekken gir 0, og kortet
  sier «–, medianvolumet de 20 dagene før er 0» (`signalberegning.py` 162–174,
  231–253). Det skjer per dag og per aksje, ikke ved et tall i MNOK, og bare når
  over halvparten av de 20 dagene er uten volum. I tabellene som har kolonnen
  «Dager uten volum» (§50, 5290–5309; §51, 5597–5600; §52, 5676–5679; §53,
  5791–5838, til sammen 76 aksjer), har alle med minst én dag uten volum en
  median på 0,1 MNOK eller lavere; HYN ble ikke omsatt i hele perioden (5796).
  For de andre 186 er dagene uten volum ikke lest.
- **Testdataene viser ikke noe skille.** Tallene i testene er valgt for å ligge
  over eller under 32: 50, 40, 10 og 90 MNOK på «Følg en aksje»
  (`tests/test_foelg_en_aksje_8_22.py` 43–243), og 0,1, 31,9, 32,1 og 500 MNOK
  for merket (`tests/test_utenfor_maalingen_10_14.py` 41). Demoen har
  oppdiktede tall (`demo.py` 194–203, se under).

## Forslaget til de to nedre grensene

### Tallene som finnes

Det eneste stedet med median omsetning for hele børsen er rangeringene i
`malinger.md`, regnet av oss (regel 16 tillater dem). **De er fra oktober:**
214 aksjer i vinduet 2026-07-02–2026-10-02 (§50–§52) og 48 i vinduer som
slutter 29.–30.10 (§53, 5782–5787). Målingene etter 01.11 står bare i basen,
som ikke er lest. Tallene under er telt i denne økta av tabellene i §50
(5345–5550), §51 (5597–5600), §52 (5676–5679) og §53 (5791–5838), 262 aksjer,
med et skript i scratchpad som bare leste `malinger.md`. Medianene er avrundet
til én desimal i tabellene, så et tall rett på en grense kan telles én feil.

| Plass av 262 | Aksje | Median (MNOK) | Kilde |
|---:|---|---:|---|
| 37 | SCATC, den siste over 32 | 33,2 | §50, 5381 |
| 38 | SB1NO, den første under 32 | 31,7 | §50, 5382 |
| 50 | PEN | 17,5 | §50, 5394 |
| 60 | NSKOG | 10,9 | §50, 5404 |
| 65 | VEI | 10,0 | §50, 5409 |
| 100 | – | 3,6 | telt av de 262 |
| 140 | – | 1,0 | telt av de 262 |

37 av 262 var over 32 MNOK og 41 over 25 (§53, 5857–5858). 43 av 262 har
0,0 MNOK avrundet. De 48 i §53 er alle 9,2 MNOK eller lavere (5855–5856), så
plass 1–69 er de samme som i §50.

| Grenser | Over 32 | Nivå 2 | Nivå 3 | Under nivå 3 |
|---|---:|---:|---:|---:|
| **10** (forslaget) | 37 | 28 (10–32) | 197 (under 10) | – |
| 15 | 37 | 18 (15–32) | 207 (under 15) | – |
| 20 | 37 | 9 (20–32) | 216 (under 20) | – |
| 10 og 1 (fire nivåer) | 37 | 28 (10–32) | 75 (1–10) | 122 (under 1) |
| 15 og 3 (fire nivåer) | 37 | 18 (15–32) | 53 (3–15) | 154 (under 3) |
| 5 og 1 (fire nivåer) | 37 | 54 (5–32) | 49 (1–5) | 122 (under 1) |

Tallene gjelder hele børsen, også de 15 og aksjene appen følger, som ikke står
på «Følg en aksje». Hvor mange som står på siden i dag, er ikke kjent.

### Forslaget

**Tre nivåer med 32 fast har bare én ny grense.** «De to nedre grensene» leses
her som grensene for de to nedre nivåene: **«10–32 MNOK» og «Under 10 MNOK»**,
etter «Over 32 MNOK», som står. Grunnen:

- 10 er et rundt tall, og nivå 2 hadde 28 aksjer i oktober, plass 38–65, flere
  enn de 18 appen kan følge, så en hel liste kan velges fra nivået.
- Den 50. mest omsatte (PEN, 17,5 MNOK) står inne i nivå 2.
- Ingenting i koden eller målingene gjør 10 bedre enn 15 eller 5. Grensen er
  et valg om visning, ikke et resultat.

Mente gruppen to nye tall, blir det fire nivåer; da er forslaget **10 og 1**
(«10–32», «1–10», «Under 1»), fordi aksjene under 1 MNOK var nesten halvparten
av børsen (122 av 262), og de eneste med dager uten volum i tabellene som har
kolonnen, lå på 0,1 MNOK eller lavere. Det er spørsmål 1.

### Hvor gruppen leser tallene i appen

1. Åpne «+ Følg en aksje» i den ekte versjonen. Velg «Alle» under «Målt
   omsetning» og «Mest omsatt først» under «Sorter». Kolonnen «Omsetning»
   viser «ca. … MNOK om dagen» med datoen for hver aksje (`folg.html` 93,
   137–141).
2. **Rad 50 er ikke den 50. mest omsatte på børsen.** Aksjene appen følger,
   opptil 18, står ikke på siden (`app.py` 3373), og medianen for dem vises
   ikke noe sted i appen (slått opp: `mnok` står bare i `folg.html`). Plassen
   på børsen er radnummeret pluss antallet aksjer i lista som omsettes mer.
   For de 15 var alle over 32 MNOK i oktober (§50: plass 1–36).
3. Tallene på knappene sier hvor mange av dem som kan følges, som er over og
   under 32 MNOK, og hvor mange som ikke er målt (`folg.html` 125).
4. **Datoene er ulike.** Målingen tar den eldste først (FR-413), så tallene på
   siden er fra ulike uker; datoen står ved hvert tall.

Tallene i `omsetning` kan også leses fra basen med `mode=ro` (regel 22), som
§53 ble skrevet (5730–5731). Det er ikke gjort her.

### Hva en måling ville kreve

En måling som §7.4 for aksjene under 32 MNOK ville vise hvordan sjekkene
oppfører seg der (utslag per dag, tomme dager, dager med Interesse «–»), ikke
om signalet treffer. Anslag, ikke prøvd:

- **Kall:** ett `/api/eod`-kall per aksje med ett år (§40, 4265–4266 og 4279:
  250 rader for ett kall). 15 aksjer per nivå gir 30 kall for to nivåer.
- **Kvoten:** 20 kall i døgnet; kveldsjobben bruker 16 på en børsdag (§53,
  5753–5758), så 4 er igjen. Lørdag og søndag har 20, men lørdagsmålingen (2.20)
  bruker dem etter kl. 22:15. 30 kall er altså to helgedager før kveldsjobben,
  eller bonuskvoten etter avtale (regel 6, NFR-01; `extraLimit` var 463 28.10,
  §52, 5669, og er ikke lest nå).
- **Tid:** et skript utenfor repoet som i §50 og §7.4, signalet regnet med
  `signalberegning.py` uendret, og en ny § i `malinger.md`: anslått 3–5 timer.
- **Uten kall:** råfilene fra §42–§53 i `data/raa/` har tre måneder, 63–67
  handelsdager, og snittet spiser de første 50 (`malinger.md` §5, 244–246), så
  de gir bare 13–17 dager med signal per aksje. De er ikke lest.

Forslaget er ingen måling før innleveringen (spørsmål 13).

## Akseptkriteriene

Hvert kriterium har en test som feiler før byggingen, i demoen og i den ekte
versjonen (en testbase under `tmp_path`, regel 22) der det gjelder. Tekst i «…»
som er merket «vedtatt», er gruppens og står ordrett. Grensene og navnene står
som forslaget til gruppen har svart på spørsmål 1–3.

**A. Filteret (beskjeden kl. 15:36, steg 1)**

- **AK1 Tre nivåer, «Ikke målt ennå» og «Alle».** Under «Målt omsetning» står,
  i denne rekkefølgen: «Alle», «Over 32 MNOK», «10–32 MNOK (kan følges)»,
  «Under 10 MNOK (kan følges)» og «Ikke målt ennå» (spørsmål 1–3), tegnet som
  i dag: `label.valgbrikke` med radioknapp, tall, grå og `disabled` med 0,
  oransje med hakemerke når den er valgt. 32 kommer fra `valg.GRENSE_MNOK` og
  10 fra én ny konstant i `valg.py` (navnet bestemmes i byggingen). Testen
  bytter begge og ser knappene og grunnene endre seg.
- **AK2 Hver aksje i ett nivå.** En aksje med median på grensen hører til
  nivået over: 32,0 MNOK er «Over 32», 10,0 er «10–32», 9,99 er «Under 10»,
  som `utenfor_maalingen()` i dag (`median < grense`). Tallene på knappene er
  til sammen antallet rader. `filtrer()` og `FOLGLISTA.passer()` gir de samme
  radene for hvert nivå. NYB med 10 MNOK i testene står i «10–32».
- **AK3 Den tomme lista.** Et nivå med 0 har sin egen grunn, som
  `tomme_grunner()`, for eksempel «Ingen av aksjene er målt mellom 10 og 32
  MNOK, så ingen står under «10–32 MNOK (kan følges)».», uten skript og med
  skript, og «Vis alle» virker som før.
- **AK4 Adressen.** `?omsetning=` godtar de nye nøklene; et ukjent valg,
  også `under` fra før, er «Alle» (spørsmål 6). Søket, bransjene, sorteringen,
  et bytte og hvor man kom fra står som før.

**B. Bare visning (steg 1)**

- **AK5 Sjekkene og merket er uendret.** `GRENSE_MNOK`, `utenfor_maalingen()`,
  `Foelgbar.utenfor`, `egne_utenfor()` og parametrene i `signalberegning.py`
  er uendret. Merket «Utenfor målingen» står på alle radene i begge de nedre
  nivåene og ikke i «Over 32», med `UTENFOR_FORKLART` ordrett (vedtatt 10.12
  kl. 15:36). Testen bytter den nye grensen og ser at merket, `egne_utenfor()`
  og grunnlaget til modellen for en egen aksje er det samme.
- **AK6 Ingenting i KI og hentingen.** `ki_*.py`, `signalberegning.py`,
  `omsetning.py`, `omsetningsregning.py`, `fetch_prices.py` og
  `src/migrasjoner/` er ikke i diffen, og `AVTRYKK` i `tests/test_ki_dagen.py` og
  `tests/test_ki_modell.py` er uendret.
- **AK7 Ingen påstand om sikkerhet (spørsmål 46 i 8.38).** Knappene, linja,
  hjelpen og omvisningen sier ikke noe om hvor sikkert signalet er, og nivåene
  har ikke navn som «høy», «middels», «lav», «sikker», «pålitelig» eller
  «stole på». Testen leser tekstene på siden og hjelpetekstene. Ordlista får
  ordene under «Ikke bruk» (spørsmål 16).

**C. Tekstene**

- **AK8 Linja under «Målt omsetning»** som svaret på spørsmål 4, med 32 fra
  `GRENSE_MNOK`.
- **AK9 Hjelpen.** `foelg_en_aksje` (`hjelpetekster.py` 924–940) får én
  setning om nivåene (spørsmål 11), høyst 50 ord i alt (8.26, tillegg 18), uten
  ordene i `RAADSORD` (`tests/test_hjelpetekster.py`), med kilde i koden.
  `docs/hjelp.md` 246 nevner de nye knappene i stedet for «Under 32 MNOK (kan
  følges)».
- **AK10 Omvisningen** som svaret på spørsmål 10. Med forslaget er steg 27 og
  28 uendret: `.omsetningsfilter label.valgbrikke:nth-of-type(2)` er fortsatt
  «Over 32 MNOK» (`omvisning.py` 1099–1114), og testen sjekker teksten i den
  knappen, ikke bare plassen.

**D. Demoen, PRD-en og bildene**

- **AK11 Demoen** som svaret på spørsmål 7. Med forslaget har demoen aksjer i
  alle tre nivåene og i «Ikke målt ennå», så ingen knapp er grå.
- **AK12 PRD-en og dokumentene** som under «Dokumentene», i samme commit som
  endringen de beskriver (regel 19). Dokumenttesten leser FR-415.
- **AK13 Avtrykkene og bildene** som under «Avtrykkene og bildene».

## Testene

Ny testfil `tests/test_tre_nivaaer_8_43.py`, hver test med en docstring som
begynner «Ville feilet hvis …». Demoen og en testbase under `tmp_path` (regel
22), ingen nettkall (AD-8). Testene skrives og kjøres før byggingen, og
antallet som feilet, føres i spesifikasjonen.

| AK | Ville fanget |
|---|---|
| 1 | fire knapper som før, feil rekkefølge, 10 eller 32 skrevet inn, en knapp uten tall, eller en knapp med 0 som kan trykkes |
| 2 | en aksje på 10,0 i «Under 10», en aksje i to nivåer, tall som ikke summerer til radene, eller skriptet og serveren som gir ulike rader |
| 3 | en tom liste uten grunn for et av de nye nivåene |
| 4 | en feilside for `?omsetning=under`, eller et filter som mister bransjene eller byttet |
| 5 | merket som følger den nye grensen, eller `egne_utenfor()` eller KI-grunnlaget som endres når den nye grensen byttes |
| 6 | en fil i KI eller hentingen i diffen, eller et nytt `AVTRYKK` |
| 7 | et ord om sikkerhet på siden, i hjelpen eller i omvisningen |
| 8, 9 | den gamle linja eller hjelpen, over 50 ord, eller et rådsord |
| 10 | at «Over 32 MNOK» ikke lenger er knapp nummer to i omvisningen |
| 11 | en grå knapp i demoen |
| 12 | FR-415 uten nivåene, eller ingen datert linje i endringsloggen |

### Eldre tester som må endres

Talt med søk på `7857aa06`, ikke lest én for én:

- `tests/test_de_smaa_tekstene_8_38.py` 341 og 349 («Under 32 MNOK (kan
  følges)»), 353 (`len(tallene) == 3`, blir 4) og 735–748 (bruker `over`, står).
- `tests/test_foelg_en_aksje_8_22.py` 159 og 206 (`omsetning=under` gir NYB, som
  har 10 MNOK), 201–207 (docstringen), 396–397 (demoen: `under` gir STRM og
  NRDE, og «ikke» fire aksjer, som endres med spørsmål 7).
- `tests/test_vis_meg_rundt_8_26.py` 943 (`data-omsetning="(over|under|ikke)"`)
  og 971–976 (løkka over `over`, `under`, `ikke`).
- `tests/test_tilbake_lenken_8_41.py` 976 (`data-omsetning == "under"` for å
  finne en aksje utenfor målingen).
- `tests/test_omvisningen_8_38.py` 202, 244–247 og 488–491, og
  `tests/test_omvisningen_8_38_nettleser.py` 109–114: står med forslaget i
  spørsmål 10, fordi rekkefølgen holder «Over 32 MNOK» på plass 2.

## Avtrykkene og bildene

`valg.py`, `ferdige_lister.py`, `hjelpetekster.py`, `omvisning.py` og `demo.py`
står i `MALENE_BAK_BILDET` (`tests/test_docker.py` 1008–1045), og `hjelp.js` og
`stil.css` tas med i alle avtrykkene (`_avtrykk_bak_bildet`, 2613–2630). 8.43
endrer derfor, regnet ut på nytt i samme commit som filene:

- `AVTRYKK_BAK_BILDET` (1500)
- `AVTRYKK_BAK_AKSJESIDEN` (2084)
- alle 18 i `AVTRYKK_BAK_DE_NYE_BILDENE` (2567–2588)

Uendret: `AVTRYKK_AV_BILDENE` (2753, bare hvis `docs/appen/bilder.md` endres),
og `AVTRYKK` i `tests/test_ki_dagen.py` og `tests/test_ki_modell.py` (AK6).

**Bildene som tas på nytt,** fra demoen, med `SLIK_TAS_DE_NYE_BILDENE`:

| Bilde | Hvorfor |
|---|---|
| `docs/appen/folg-en-aksje-demo.png` (`/folg?bransje=Kraft`, 1280 × 1251, `tests/test_docker.py` 2208) | knappene under «Målt omsetning» og linja; høyden kan endre seg |
| `docs/appen/mobil/folg-en-aksje-390-demo.png` (390 × 1722, 2181) | det samme ved 390 px, der knappene kan gå over flere linjer |

De andre 16 bildene i `AVTRYKK_BAK_DE_NYE_BILDENE` viser ikke filteret. De tas
bare på nytt hvis de endres; avtrykket regnes uansett. Med forslaget i
spørsmål 7 (VKVF i Forbruk) er radene for Kraft i bildet de samme.

## Dokumentene

- **`prd.md`** (levende, regel 19): FR-415 (1358–1362) får nivåene: «filter …
  på målt omsetning i tre nivåer, Over 32 MNOK, 10–32 MNOK og under 10 MNOK,
  og Ikke målt ennå. Nivåene er bare visning og endrer ikke sjekkene eller
  merket», med en konsekvens: «En aksje på 10 MNOK står i 10–32 MNOK og er
  merket «Utenfor målingen».» FR-412 (1285–1288, 1302), §3 (363–365), FR-413 og
  FR-401 står, fordi grensen, merket, målingen og hentingen ikke endres.
  **`prd-endringslogg.md`:** datert linje under «Endringer etter 12.11».
- **`docs/hjelp.md`** (levende): 246, knappene under «Målt omsetning». 224
  («Over 32 MNOK» er tegnet valgt) og 200 (merket til modellen) står.
- **Omvisningen:** ingen endring med forslaget i spørsmål 10.
- **`docs/ordlista.md`** (fra 8.42, levende): en rad for nivåene (spørsmål 16).
- **`docs/ux-logg.md`:** en datert linje under U141 om at filteret har tre
  nivåer, med lenke til denne spesifikasjonen.
- **`designregler.md`** §4 (125): datert linje om at nivåene under 32 MNOK er
  visning, og at merket står som før.
- **`docs/skjermene.md`:** ny del «### 8.43 Tre nivåer for omsetning» med de
  to bildene.
- **`epics.md`** og **`sprint-status.yaml`:** 8.43 har verken blokk eller linje
  (søkt på «8.43» og «8-43»). De føres når storyen bygges.
- **`docs/kvalitetssikring.md`:** radene når storyen er done.

## Kollisjoner med 8.42

8.42 er bygget oppå 8.39 på `story-8-42-dag-for-dag-og-ordlista`, head
`feda9483` (#215, ikke flettet), og en byggeagent retter den etter svaret 11.12
kl. 11:20. Det som står under, er lest i `git diff origin/main...` mot den
grenen ved skrivingen; det agenten endrer nå, er ikke sett. Ingenting på den
grenen er rørt. 8.43 bygges oppå main etter at 8.42 er flettet.

1. **`folg.html`.** 8.42 setter `knapp hoved` på «Følg» i raden og en synlig
   overskrift `<th class="valg">` (U142), og bytter teksten i 54 til
   `{{ utenfor_forklart }}`. Svaret kl. 11:20 på spørsmål 25 endrer også 53
   («Det er under de 32 MNOK signalet er målt på …»). 8.43 endrer
   `data-omsetning` i 91 og filteret i 123–127. Samme fil, andre linjer; 91 er
   den samme raden som U142 endrer (94).
2. **`hjelp.js`.** 8.42 legger en ny del nederst med «Story 8.42», og
   `tests/test_foelg_en_aksje_8_22.py` deler fila på den strengen. 8.43 endrer
   `FOLGLISTA.passer()` (405–410) og filteret (1244–1267), som står før.
3. **`hjelpetekster.py`.** 8.42 skriver `dine_egne_aksjer` om med
   `UTENFOR_FORKLART` og `GRENSE_MNOK`. 8.43 endrer `foelg_en_aksje` ved siden
   av. Vakten `RAADSORD` stopper `\bhandl` i alle hjelpetekstene
   (`tests/test_hjelpetekster.py` 237–266 på 8.42), og rettes nå så bare
   «handles mer» og «handles lite» slipper gjennom: den nye setningen i 8.43
   må ikke bruke andre former av «handle».
4. **`docs/ordlista.md`** finnes bare på 8.42. Raden for «Utenfor målingen»
   sier «omsettes for under 32 MNOK om dagen, eller ikke målt», og «Ikke bruk»
   har «mindre sikkert» og «Signalet er målt på». `tests/test_ordlista_8_42.py`
   leser kolonnen, så tekstene i 8.43 sjekkes mot den.
5. **`docs/hjelp.md` 246** er én lang linje. 8.42 endrer den («1 egen aksje»),
   og 8.43 endrer den samme linja (knappene). Konflikten løses for hånd.
6. **`tests/test_foelg_en_aksje_8_22.py`, `tests/test_valg.py` og
   `tests/test_docker.py`:** 8.42 endrer dem, og 8.43 endrer andre linjer i de
   to første. Avtrykkene regnes ut på nytt etter at 8.42 er flettet.
7. **Felles filer som begge legger til i:** `prd-endringslogg.md`, `docs/ux-logg.md`,
   `docs/skjermene.md`, `designregler.md`, `epics.md` og `sprint-status.yaml`.
   8.42 endrer ikke FR-412 eller FR-415.

## Lagt oppå main etter 8.42

Skrevet 12.12 kl. 11:34 (`date`). 8.42 er flettet på main i `73181944` (#215),
og main er flettet inn i grenen i `f0dce53f`. Linjenumrene under gjelder
`f0dce53f`, lest i denne økta. Det som har endret seg siden kollisjonene over
ble skrevet mot `feda9483`:

1. **Ordene fra ordlista.** «Median omsetning» heter nå «Vanlig omsetning» på
   siden for én aksje (`folg.html` 52 og 57), kolonnen sier «vanlig per dag, 3
   mnd.» (`folg.html` 147), og linja ved «Mest omsatt først» sier «Ordnet etter
   vanlig omsetning de 3 siste månedene» (143). `docs/ordlista.md` har
   «median» og «medianen» under «Ikke bruk» i raden «det vanlige», og
   `tests/test_ordlista_8_42.py` leser kolonnen. Tekstene i 8.43 bruker
   derfor ikke «median»; nivåene sier «hvor mye aksjen omsettes».
2. **Forklaringen ved merket** er `valg.UTENFOR_FORKLART` (`valg.py` 113) på
   rad, popover og siden for én aksje (`folg.html` 57, 99, 157), og
   `utenfor_tekst()` bruker den også for en aksje som ikke er målt (`valg.py`
   130–132). 8.43 endrer ingen av dem (AK5).
3. **Siden for én aksje** (spørsmål 12) sier nå «Det er under 32 MNOK, så den
   merkes «Utenfor målingen».» eller «Det er over 32 MNOK, så den merkes ikke
   «Utenfor målingen».» (`folg.html` 56), uten «signalet er målt på». 8.43
   endrer den ikke, som svaret på spørsmål 12.
4. **Filteret og raden** har flyttet seg: `data-omsetning` står i
   `folg.html` 97, filteret i 129–133 og linja i 132. `FOLGLISTA.passer()`
   står i `hjelp.js` 414–419, og grunnen for en tom liste i 1273–1280. Begge
   sammenligner bare nøkkelen i `data-omsetning` med den valgte
   (`rad.omsetning !== omsetning`) og lager navnet på grunnen av nøkkelen
   (`"grunn" + …`), så nye nøkler virker uten at skriptet endres.
   `tomme_grunner()` står i `app.py` 3396–3402, og et ukjent valg i adressen
   blir «Alle» i 3465–3466.
5. **Hjelpen.** `foelg_en_aksje` står i `hjelpetekster.py` 959–973 og har alt
   tre setninger, som er taket i `test_hoeyst_tre_setninger_per_tekst`
   (`tests/test_hjelpetekster.py` 749–757, story 8.0c). Setningen fra svaret på
   spørsmål 11 får derfor sin egen tekst etter `foelg_en_aksje` i vinduet, som
   `ikke_maalt_folg` (979–983) fikk i 8.38. `dine_egne_aksjer` (939–953) er
   skrevet om av 8.42 og endres ikke. `RAADSORD` slipper nå bare gjennom
   «handles mer» og «handles lite» (`tests/test_hjelpetekster.py` 254).
6. **Omvisningen.** 8.39 delte steg 15, så stegene etter har ett nummer til:
   filteret står nå i **steg 28** (`omvisning.py` 1174–1203), og «ikke målt
   ennå» i steg 29. Steg 27 og 28 i spørsmål 10 og AK10 er altså steg 28 og
   29 nå. Rekkefølgen med «Over 32 MNOK» på plass 2 holder fortsatt.
7. **Ordlista vil stoppe nivåordene overalt.** «høy», «lav» og «sikker» står
   i `docs/hjelp.md` om andre ting («høy» i 1 setning, «sikker» i 2, og «Er du
   sikker?» er en side), og vakten leser hvert ord i «Ikke bruk» der det
   begynner (`_moenster`). Raden fra spørsmål 16 får derfor ordene med «om
   nivåene», som «opp» om retningen, og en regel i `OM_REGLENE` i
   `tests/test_ordlista_8_42.py` sjekker dem bare i setninger med «MNOK» eller
   «nivå». AK7 har sin egen test for knappene, linja, hjelpen og omvisningen.
8. **Avtrykkene** er de fra 8.42: `AVTRYKK_BAK_BILDET` står i
   `tests/test_docker.py` 1538, `AVTRYKK_BAK_AKSJESIDEN` i 2173 og
   `AVTRYKK_BAK_DE_NYE_BILDENE` i 2706–2727.
9. **Demoen.** `DEMOMAALT` står i `demo.py` 200–209, uendret av 8.42, med
   NRDE 12,4 og STRM 21,5 som de to under 32.

## Spørsmål til gruppen

Hvert spørsmål har en grad, et forslag og et alternativ. Middels står åpne til
gruppen har svart (regel 25). De lave bygges med forslaget etter den stående
regelen 08.12 kl. 21:43.

1. **Grensene (middels; gruppen velger; AK1, AK2).** Tre nivåer med «Over 32
   MNOK» fast har én ny grense. «De to nedre grensene» leses som grensene for
   de to nedre nivåene. *Forslag:* **10 MNOK**, så nivåene er «Over 32 MNOK»,
   «10–32 MNOK» og «Under 10 MNOK». I oktober var det 37, 28 og 197 av 262 (se
   «Tallene som finnes»), og den 50. mest omsatte, 17,5 MNOK, står i 10–32.
   *Alternativ a:* 15 eller 20 MNOK (18 eller 9 i nivå 2). *Alternativ b:* to
   nye grenser og fire nivåer, **10 og 1 MNOK** («10–32», «1–10», «Under 1»;
   28, 75 og 122). Gruppen kan lese tallene i appen først (se «Hvor gruppen
   leser tallene i appen»).
   *Svar 11.12 kl. 12:15 (gruppen, rådet anbefalte det):* grensen er 10 MNOK, med nivåene «Over 32 MNOK», «10-32 MNOK» og «Under 10 MNOK».
2. **«Ikke målt ennå» (middels; AK1).** Beskjeden sier «tre nivåer pluss
   «Alle»». *Forslag:* «Ikke målt ennå» står som egen knapp etter nivåene, fordi
   en aksje uten måling ikke har et nivå, og 8.38 (AK10) og omvisningen steg 28
   viser den. *Alternativ:* knappen tas bort, og aksjene uten måling står bare
   under «Alle».
   *Svar 11.12 kl. 12:15 (gruppen, rådet anbefalte det):* som foreslått: «Ikke målt ennå» er en egen knapp. (Gruppens nummer 2.)
3. **Navnene på knappene (lav; AK1, AK7).** *Forslag:* «Over 32 MNOK», «10–32
   MNOK (kan følges)» og «Under 10 MNOK (kan følges)», med «(kan følges)» fra
   8.38 (AK9, U141) på begge nivåene under 32, og bare tall, ingen ord om
   nivået. *Alternativ:* uten «(kan følges)», som linja under sier alt.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
4. **Linja under «Målt omsetning» (middels; AK8).** I dag: «Alle aksjene kan
   følges. Grensene i sjekkene er målt på aksjer som omsettes for over 32 MNOK
   om dagen. Aksjer under det får merket «Utenfor målingen».» (`valg.py`
   120–123, 8.38 AK7). *Forslag:* én setning til: «Nivåene under 32 MNOK sier
   bare hvor mye aksjen omsettes. Grensene i sjekkene er ikke prøvd ut på dem.»
   Begge leddene er det som er slått opp, og ingen av dem sier noe om hvor
   sikkert signalet er. *Alternativ:* linja står som nå.
   *Svar 11.12 kl. 12:15 (gruppen, rådet anbefalte det):* som foreslått: setningen kommer under «Målt omsetning». (Gruppens nummer 3, rettet kl. 12:18.)
5. **Merket i nivåene (lav; AK5).** *Forslag:* som nå: merket står på alle
   under 32 MNOK, i begge de nedre nivåene, med setningen vedtatt 15:36.
   *Alternativ:* ingen; steg 1 sier at merket står.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
6. **Adressen (lav; AK4).** *Forslag:* nye nøkler, `over`, `mellom`, `lav` og
   `ikke`, og `under` fra en gammel adresse er ukjent og gir «Alle», som et
   ukjent valg i dag (`app.py` 3365–3367). *Alternativ:* `under` gir begge
   nivåene under 32, som før.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
7. **Demoen (middels; AK11).** På «Følg en aksje» i demoen er NRDE (12,4) og
   STRM (21,5) under 32 (`demo.py` 194–203), så «Under 10» ville hatt 0 og vært
   grå. *Forslag:* VKVF (Vikvåg Forbruk), som ikke er målt i dag, får en
   oppdiktet måling på 4,0 MNOK i `DEMOMAALT`. Tre er fortsatt ikke målt (LYSV,
   SKRH og TNDT), og radene for Kraft i bildet er de samme. *Alternativ:*
   demoen som nå, med «Under 10 MNOK» grå med 0.
   *Svar 11.12 kl. 12:18 (gruppen, rådet anbefalte det):* ja, som foreslått: Vikvåg Forbruk får en oppdiktet måling på 4,0 MNOK, så «Under 10 MNOK» ikke står tom i demoen. Svaret kl. 12:15 mente dette med «spørsmål 4» (gruppens nummer).
8. **Tallet i knappene (lav; regel 21).** *Forslag:* grensene er hele MNOK og
   vises med `tall(…, 'heltall')` (`tallformat.py` 29), og en test sier at en
   grense med desimaler avvises. *Alternativ:* `tall(…, 'mnok')`, med én
   desimal når grensen har det.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
9. **Avrundingen ved grensen (lav; AK2).** En aksje på 9,96 MNOK står som «ca.
   10,0 MNOK» i raden, men i «Under 10», som en på 31,96 i dag står som «ca.
   32,0» med merket. *Forslag:* som i dag: nivået regnes av den uavrundede
   medianen, som merket. *Alternativ:* raden viser to desimaler nær en grense.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
10. **Omvisningen (lav; AK10).** *Forslag:* steg 27 og 28 står. Raden i steg 27
    viser «Over 32 MNOK» valgt og «viser bare aksjene grensene i sjekkene er
    satt for», som fortsatt stemmer, og rekkefølgen holder knappen på plass 2.
    *Alternativ:* en rad til i steg 27: de nye knappene, «viser hvor mye aksjen
    omsettes».
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
11. **Hjelpen (lav; AK9).** `foelg_en_aksje` sier i dag «Under 32 MNOK om dagen
    merkes «Utenfor målingen».» *Forslag:* etter den: «Nivåene under sier bare
    hvor mye aksjen omsettes.» *Alternativ:* hjelpen står, og bare linja på
    siden sier det.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
12. **Siden for én aksje (lav).** «Følge … ?» sier om aksjen er over eller
    under 32 (`folg.html` 52–54), og 8.42 retter den samme linja (svaret kl.
    11:20 på spørsmål 25). *Forslag:* ingen endring i 8.43. *Alternativ:* linja
    nevner nivået.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
13. **En måling under 32 MNOK (lav).** *Forslag:* ingen måling før
    innleveringen. Én linje i `prd-endringslogg.md` og i `docs/ux-logg.md`
    fører den som videre arbeid, med det som står under «Hva en måling ville
    kreve». *Alternativ:* målingen med 30 kall en helg, etter avtale (regel 6).
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
14. **Bransjelistene og «De 15 mest omsatte» (lav).** De ferdige listene viser
    ikke medianen og har ikke filteret (`ferdig_liste.html`). *Forslag:* ingen
    endring. *Alternativ:* nivået ved hver aksje i «Er du sikker?».
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
15. **Delingen (lav).** *Forslag:* én PR, fordi endringen er ett filter med
    tekstene sine. *Alternativ:* to PR-er, filteret og så tekstene.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
16. **Ordlista (lav; AK7).** *Forslag:* en rad «Over 32 MNOK, 10–32 MNOK, Under
    10 MNOK | nivåene i filteret på «Følg en aksje»: bare hvor mye aksjen
    omsettes | brikkene under «Målt omsetning» | «høy», «middels», «lav»,
    «sikker», «pålitelig»», så vakten i `tests/test_ordlista_8_42.py` sjekker
    ordene. *Alternativ:* ingen ny rad, bare testen i AK7.
   *Svar 11.12 kl. 12:15 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).

## Det som ikke er slått opp

- **Basen og DB-kopiene** er ikke lest. Medianene etter 01.11, hvor mange
  aksjer som står i hvert nivå i dag, og hvor mange som ikke er målt, er ikke
  kjent. Tallene over er fra oktober.
- **Råfilene i `data/`** og lista over Oslo Børs er ikke lest; feltene i lista
  står som `malinger.md` §40 sier.
- **Dager uten volum for de 186** som er rangert før §50, er ikke lest i
  tabellene deres (§15–§42), og ingen 20-dagers vindu er regnet for ENERG,
  GYL, NISB eller de andre med mange dager uten volum.
- **Hva 8.42 endrer etter svaret 11.12 kl. 11:20** er ikke sett; kollisjonene
  gjelder `feda9483`.
- **Om en måling under 32 MNOK** ville gitt et skille, er ikke prøvd; kall og
  tid er anslag.
- **`extraLimit`** og kvoten i dag er ikke lest (ingen kall).
- **Appen er ikke kjørt,** og ingen tester er kjørt. Antall ord i de nye
  tekstene er ikke telt, og hvordan knappene bryter ved 390 px, er ikke sett.

## Det som ble gjort

Bygget 12.12 fra kl. 11:31 til 12:42 (`date`) i worktreen for grenen
`story-8-43-tre-nivaaer`, oppå main med 8.42 (`73181944`, flettet inn i
`f0dce53f`). Ingen migrasjon, ingen API-kall, ingen modell og ingen nettkall i
testene. Basen, DB-kopiene og `data/` er ikke lest. Ingen nye bilder.

**Testene først.** `tests/test_tre_nivaaer_8_43.py` ble skrevet før koden og
kjørt mot `a89f34a1` kl. 11:37: **25 feilet og 8 besto.** De 8 som besto, er
vaktene for det som ikke skal endres: tallene summerer til radene (demo og
ekte), merket i «Over 32» og ikke under, KI og hentingen leser ikke den nye
grensen, ingen ord om sikkerhet i knappene og linja (demo og ekte), og
«Over 32 MNOK» som knapp nummer to (demo og ekte). Hvert kriterium som endrer
oppførsel, feilet: AK1 (rekkefølgen, konstantene, desimalene, den grå knappen),
AK2, AK3, AK4, AK5 (den nye grensen endrer ikke merket: `NIVAAGRENSE_MNOK`
fantes ikke), AK7 (hjelpen og ordlista), AK8, AK9, AK11 og AK12.

Kjøringen kl. 11:37 hadde 33 tester; fila har 34 i `207da9e9`. Den ene som kom
til etterpå, kl. 11:41, er `TestAK8Linja::test_hjelp_md_siterer_linja`
(`docs/hjelp.md` siterer linja under «Målt omsetning»). Den er ikke kjørt mot
den gamle koden.

| Commit | Sak | AK | Tester kjørt lokalt |
|---|---|---|---|
| `a89f34a1` | «Lagt oppå main etter 8.42» i spesifikasjonen | – | – |
| `1ddfc10f` | filteret i tre nivåer, FR-415, endringsloggen, `docs/hjelp.md`, ux-loggen, designreglene og avtrykkene | AK1–AK5, AK10, AK12, AK13 | 13 berørte filer: 727 besto, 7 hoppet over |
| `02ce4951` | linja under «Målt omsetning» og hjelpen om nivåene | AK8, AK9 | 144 besto |
| `98844615` | Vikvåg Forbruk med 4,0 MNOK i demoen | AK11 | 316: 2 feilet (tolv ferdige lister i demoen, se avvik 2), rettet i samme commit, 37 besto på nytt |
| `207da9e9` | ordlista og vakten for nivåordene | AK7 | 34 besto i den nye fila; `test_ordlista_8_42.py` besto |
| `5b5aca88` | `epics.md` og `sprint-status.yaml` | – | – |

**AK6** endrer ikke oppførsel. Testen
`TestAK5SjekkeneOgMerket::test_ki_og_sjekkene_leser_ikke_den_nye_grensen`
dekker AK5 og AK6: etter gjennomgangen 12.12 (L4) leser den alle `ki_*.py`,
`signalberegning.py`, `omsetning.py`, `omsetningsregning.py` og
`fetch_prices.py`, krever at hver fil finnes, og søker etter
`NIVAAGRENSE`, `omsetningsgruppe`, `MELLOM` og `LAV`. I tillegg har `git diff
origin/main...HEAD` ingen av `ki_*.py`, `signalberegning.py`,
`omsetning.py`, `omsetningsregning.py`, `fetch_prices.py` eller
`src/migrasjoner/`, og `AVTRYKK` i `tests/test_ki_dagen.py` og
`tests/test_ki_modell.py` er uendret. `hjelp.js` er heller ikke endret:
skriptet sammenligner bare nøkkelen i `data-omsetning`.

**AK13:** `AVTRYKK_BAK_BILDET`, `AVTRYKK_BAK_AKSJESIDEN` og de 18 i
`AVTRYKK_BAK_DE_NYE_BILDENE` er regnet ut på nytt i hver commit som endret
filene bak dem, med en «Var …»-linje, uten nye bilder. Bildene tas i én runde
søndag etter 8.44 (gruppens svar 12.12 kl. 00:45).

### Avvik fra spesifikasjonen

1. **Hjelpen (AK9, spørsmål 11):** setningen står som egen tekst,
   `omsetningsnivaa_folg`, rett etter `foelg_en_aksje` i vinduet, ikke i
   `foelg_en_aksje`, fordi den teksten alt har tre setninger, som er taket
   (8.0c). Ordlyden er forslaget ordrett.
2. **Demoen (AK11, spørsmål 7):** med en måling har Forbruk en ferdig liste i
   demoen, så demoen har ferdige lister for alle de 13 bransjene, ikke tolv.
   Det var ikke forutsett i spørsmål 7. `docs/hjelp.md` og to tester i 8.22
   er rettet, og bildene av Min liste får en knapp til når de tas søndag.
3. **Ordlista (spørsmål 16):** ordene står med «om nivåene», og vakten
   sjekker dem bare i setninger med «MNOK» eller «nivå» (se punkt 7 under
   «Lagt oppå main etter 8.42»). Uten det ville «høy», «lav» og «sikker»
   stoppet tekster om andre ting.
4. **Steg 28, ikke 27 (AK10):** 8.39 flyttet stegene ett nummer, så filteret
   står i steg 28 og «ikke målt ennå» i steg 29. Ingen endring i omvisningen.
5. **Tankestrek:** knappen heter «10–32 MNOK (kan følges)» med tankestrek som
   i forslaget og i «A–Å». Svaret kl. 12:15 er skrevet med bindestrek
   («10-32 MNOK»).
6. **`docs/skjermene.md`** har delen «### 8.43 Tre nivåer for omsetning på
   «Følg en aksje»» med linja «Ingen ny skjerm ennå», som 8.42, og 178
   storyer i tallene øverst, fordi `tests/test_skjermene_9_26.py` krever en
   del for hver story i `epics.md`. Bildene kommer søndag (se AK13). Delen kom
   til etter at pytest i CI feilet på `618b973c`.
7. **`docs/kvalitetssikring.md`** får radene når storyen er done.

### Gjennomgangen 12.12 med fire roller

PR #217 ble gjennomgått 12.12 av fire roller (BL, ECH, TH og AKF i
funn-ID-ene). De lave funnene ble bygget som foreslått, én sak per commit,
fra kl. 12:52 (`date`). Testene i klassen `TestGjennomgangen` og de andre
nye testene ble kjørt mot koden før hver retting.

| Funn | Retting | Commit | Testen først |
|---|---|---|---|
| L3 (ECH1) | `OMSETNINGSFILTER` er tatt bort: den ble ikke brukt og ble regnet ved import, så en grense med desimaler ville stoppet hentingen og KI-laget | `1a451b83` | `test_l3_ingen_knapper_regnes_ved_import` feilet (import med `GRENSE_MNOK = 32.5` ga `ValueError`) |
| L1 (BL2, TH5, AKF3) | `hel_mnok()` er flyttet til `valg.py`; linja under «Målt omsetning», `_grense_mnok()` og «Dine egne aksjer» bruker den i stedet for `:.0f` | `cb1af2c2` | `test_l1_linja_og_hjelpen_avviser_en_grense_med_desimaler` feilet |
| L2 (BL3, ECH2) | `nivaagrensene()` avviser en nedre grense som ikke ligger strengt mellom 0 og `GRENSE_MNOK` | `4680e920` | `test_l2_den_nedre_grensen_ligger_mellom_0_og_32` feilet for 40, 32, 0 og -5 |
| L6 (TH2, TH3, TH4, TH7) | fire nye tester: nedre grense 15, grunnen for «Over» ordrett og med 40, rekkefølgen i hjelpen, «under» fra før filtrerer ikke | `c7b16c89` | besto (ingen endring i appen) |
| L4 (BL7, TH6, AKF2) | testen for AK5 og AK6 leser alle filene i KI og hentingen og krever at de finnes; `egne_utenfor()` sammenlignes med oppdiktede medianer, så settet ikke er tomt | `ec8b530e`, `3bbdc9e4` | besto; `3bbdc9e4` retter et kontrolltegn i mønsteret der `\b` skulle stå |
| L5 (BL9, ECH3) | `docs/hjelp.md` 246 og en ny konsekvens i FR-415: nivået regnes av det uavrundede tallet, så «ca. 10,0 MNOK» kan stå under «Under 10 MNOK»; datert linje i `prd-endringslogg.md` | `cd7c398b` | `TestAK12Prd::test_l5_det_uavrundede_tallet` feilet |
| L7 (TH8, BL5) | «stole på» i raden i `docs/ordlista.md` 45; testen for AK7 fanger stammene med `\w*`, med to forklarte unntak («Høyst» i steg 28, «Til høyre på hver rad» i steg 29) | `5beb93b3` | `test_ordlista_har_nivaaene` feilet |
| L8 (BL8, AKF4) | TestAK3 kjører linja i `hjelp.js` som lager nøkkelen for grunnen, i Node for mellom og lav; TestAK4 ser at sorteringen er valgt; docstring og kommentarer i 8.22 og 8.38 sier det testene sjekker | `255b00ad` | `test_skriptet_finner_grunnen` feilet mot en tenkt feil (`"grunn" + omsetning`); skriptet satt tilbake |
| L9 (AKF1) | linja i `docs/ux-logg.md` har anslaget fra «Hva en måling ville kreve» | `dafd354f` | – |
| L10 (ECH4, tilfelle 1) | kommentaren over `DEMOBOERSEN` sier at HVLK, NRDE og VKVF har en måling | `62ec80da` | – (bare kommentaren) |
| L11 (BL10, AKF6) | denne spesifikasjonen: testen som kom etter kjøringen kl. 11:37, AK6 som L4, og HYN uten tall per dag | denne commiten | – |
| L12 (AKF5) | bildene som tas på nytt søndag, under «Til gruppen før flettingen» | denne commiten | – |

**Avvist, ikke bygget:** BL1, BL4, BL6 og ECH4, tilfelle 2.

**Spørsmål til gruppen, besvart 12.12 kl. 12:55 (rådet anbefalte det):**

- **TH1:** en test for at `data-antall` på hver av de fire knappene er likt
  antallet rader med samme `data-omsetning`, i testbasen med en aksje på
  nøyaktig 10 MNOK og en på 9,99, i demoen og med
  `?bransje=Kraft&omsetning=mellom`. Bygget i `150fc685`. Mot en tenkt feil,
  `>` i stedet for `>=` ved 10 MNOK i `omsetningsgruppe()`, feilet testen i
  testbasen; koden ble satt tilbake. Ingen endring i appen.
- **BL11:** hjelpen bak «?» sier «Nivåene under 32 MNOK sier bare hvor mye
  aksjen omsettes.», med tallet fra `GRENSE_MNOK` gjennom `hel_mnok()`, som
  linja på siden. Bygget i `8b27acbf`; testene for ordlyden og for en annen
  grense feilet først. `docs/hjelp.md` og raden under «Til gruppen før
  flettingen» er rettet.

Avtrykkene er regnet ut på nytt i hver commit som endret filene bak dem, med en
«Var …»-linje, uten nye bilder.

## Til gruppen før flettingen

Alle nye eller endrede tekster i appen, ordrett. Linjenumrene gjelder
`62ec80da`, etter gjennomgangen 12.12.

| Tekst | Fil og linje | Hvem |
|---|---|---|
| «Over 32 MNOK» (uendret) | `src/ferdige_lister.py` 390 | fra før |
| «10–32 MNOK (kan følges)» | `src/ferdige_lister.py` 391 | gruppens (spørsmål 1 og 3; tankestrek, se avvik 5) |
| «Under 10 MNOK (kan følges)» | `src/ferdige_lister.py` 392 | gruppens (spørsmål 1 og 3) |
| «Nivåene under 32 MNOK sier bare hvor mye aksjen omsettes. Grensene i sjekkene er ikke prøvd ut på dem.» (etter linja fra før) | `src/valg.py` 140 | gruppens (spørsmål 4) |
| «Nivåene under 32 MNOK sier bare hvor mye aksjen omsettes.» (hjelpen bak «?»), med 32 fra `GRENSE_MNOK` | `src/hjelpetekster.py` 982 | gruppens (spørsmål 11, og svaret 12.12 kl. 12:55 på BL11), som egen tekst (avvik 1) |
| «Ingen av aksjene er målt mellom 10 og 32 MNOK, så ingen står under «10–32 MNOK (kan følges)».» | `src/app.py` 3405 | forslag (AK3) |
| «Ingen av aksjene er målt under 10 MNOK, så ingen står under «Under 10 MNOK (kan følges)».» | `src/app.py` 3407 | forslag (AK3), som grunnen fra før |
| «Ingen av aksjene er målt over 32 MNOK, så ingen står under «Over 32 MNOK».» (uendret) | `src/app.py` 3403 | fra før |
| Vikvåg Forbruk: «ca. 4,0 MNOK» i demoen | `src/demo.py` 214 | gruppens (spørsmål 7) |
| `docs/hjelp.md` 246: knappene, «en aksje på 10 MNOK står i «10–32 MNOK», nivået regnes av det uavrundede tallet, så en aksje som vises som «ca. 10,0 MNOK», kan stå under «Under 10 MNOK», og nivåene endrer ikke merket «Utenfor målingen»», hjelpen bak «?» og linja under «Målt omsetning» | `docs/hjelp.md` 246 | egne, etter gruppens tekster |
| `docs/hjelp.md` 250: «ferdige lister for alle de 13 bransjene» | `docs/hjelp.md` 250 | egen (avvik 2) |
| Raden for nivåene i ordlista | `docs/ordlista.md` 45 | forslaget i spørsmål 16, med «om nivåene» (avvik 3), og «stole på» fra gjennomgangen (L7) |

Grensene vises som hele MNOK med `tall(…, 'heltall')` (spørsmål 8), og nivået
regnes av den uavrundede medianen (spørsmål 9). `?omsetning=under` fra en
gammel adresse gir «Alle» (spørsmål 6).

**Bildene som tas på nytt søndag** (gjennomgangen 12.12, L12): «Følg en
aksje», med de nye knappene, og Min liste, der Forbruk får en ferdig liste
(avvik 2). Bildene legges da inn i delen for 8.43 i `docs/skjermene.md`, som
nå har linja «Ingen ny skjerm ennå» (avvik 6).

*Ferdig 2026-12-12:* flettet i `e04ff903` (#217) etter gruppens svar kl. 16:30, låst til head-en `bd11f5c4`, med CI grønn i alle fire jobbene (run 48981978927). Avvikene er godtatt: 13 ferdige lister, tankestrek i «10–32», og nivået regnes av det uavrundede tallet. Ingen ny migrering. Radene står i `docs/kvalitetssikring.md`.
