---
title: 'Story 8.36: Hoppene lander ved «Aksjene» med knappene synlige'
type: 'bugfix'
created: '2026-12-07'
status: 'done'
route: 'dispatch'
baseline_commit: '947eaed5'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-26-vis-meg-rundt-spiller-av-siden.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
---

Skrevet 07.12 kl. 08:54–08:56 etter instruksjonen 06.12 kl. 22:16 i
`docs/ai-prompts/2026-12-06.md` («hoppene på siden, og «Alle / Min liste» rett
over tabellen på Min liste») og gruppens svar 07.12 kl. 08:45 om at hoppene
startes nå, side om side med rettingen av 8.34. Bakgrunnen er gruppens funn
05.12 kl. 15:28 og svar kl. 15:30, og funnet kl. 23:21 med svaret kl. 23:23,
slik instruksjonen gjengir dem. Rådet anbefalte begge. Spesifikasjonen er
første commit på grenen `story-8-36-hoppene`, som står på `947eaed5`
(`origin/main`). Nummeret 8.35 er demoen med 18 aksjer, og 8.37 er satt av til
notatene.

Story 8.34 (grenen `story-8-34-aksjer-som-venter`, PR #198) er ikke flettet og
endrer overskriftene og linja ved «Aksjene» i de samme malene. Denne storyen
holder seg derfor unna linjene 8.34 endrer, der det går, og 8.34 flettes
først.

## Storyen

Som **bruker som bytter mellom «Alle» og «Min liste», sorterer eller velger en
periode** vil jeg at siden blir stående slik at knappen jeg trykket på,
fortsatt synes, så jeg kan bytte tilbake uten å rulle opp.

## Det som er slått opp

Slått opp 07.12 på `947eaed5`, i malene, `src/app.py`, `src/historikk.py`,
`src/hjelpetekster.py`, `src/static/hjelp.js` og `src/static/stil.css`, før
noe ble skrevet (regel 3). Linjenumrene gjelder `947eaed5`.

### Hoppene på samme side

Et hopp er en lenke eller et skjema som laster siden på nytt med et anker
(`#…`), så siden står ved det samme stedet etterpå.

| Nr. | Side | Knappen | Ankeret | Der id-en står | Kilde |
|---|---|---|---|---|---|
| H1 | Oversikten | «Alle» og «Min liste» over tabellen | `#aksjene` | `div.tabellboks`, selve tabellen, under knappene | `index.html` 301–302, 319 |
| H2 | Oversikten og Min liste | Kolonnenavnene som sorterer (Selskap, Sluttkurs, Endring, Signalstyrke, Retning) | `#aksjene` | som H1 | `index.html` 30 (`sorterlenke`) |
| H3 | Oversikten og Min liste | «Standard rekkefølge» i linja «Sortert på …» | `#aksjene` | som H1 | `index.html` 317 |
| H4 | Oversikten og Min liste | Stjernen, når raden blir stående | `#rad-<symbol>` | skjemaet med stjernen i raden | `index.html` 56, `app.py` 2569 |
| H5 | Oversikten med «Min liste» og Min liste uten «Alle» | Stjernen, når raden forsvinner | `#aksjene` | som H1, eller avsnittet «Ingen aksjer i Min liste ennå» når tabellen ikke står | `app.py` 2569, `index.html` 216, 312 |
| H6 | Min liste | «Alle» og «Min liste» | `#visvalget` | `nav.visvalg` i `div.listetopp`, øverst ved overskriften | `index.html` 187–190 |
| H7 | Oversikten, Min liste og børsometeret | Periodeknappene, pilene for forrige og neste børsdag og «Vis dagen» | `#perioden` | `div.periodehode` rundt knappene | `_perioder.html` 35–62, `index.html` 207, 280, `boersometer.html` 72, `app.py` 2400 |
| H8 | Aksjesiden | Periodeknappene og «Vis dagen» | `#kursgrafen` | overskriften rett over knappene | `aksje.html` 173–174, `app.py` 2397 |
| H9 | Aksjesiden | Bryteren «Vis KI-tekst» | `#ki-teksten` | delen «Signalet forklart», med bryteren i | `aksje.html` 386–392, `app.py` 2432 |
| H10 | Oversikten | Bryteren «Vis KI-tekst» ved «Børsdagen kort fortalt» | `#boersdagen-kort-fortalt` | delen med bryteren i | `index.html` 433–441, `app.py` 2436 |
| H11 | Aksjesiden | Pilene for måned i «Signalet dag for dag», og «Til <måned>» | `#signalet-dag-for-dag` | delen med pilene i | `aksje.html` 429, 449–455, `historikk.py` 35, 187 |
| H12 | Innstillinger | De tre bryterne | `#hjelp-valget`, `#ki-valget`, `#notater-valget` | boksen rundt hver bryter | `innstillinger.html` 16, 29, 42, `app.py` 2401–2405, 3099 |
| H13 | Følg en aksje | Søket, bransjene, omsetningen og sorteringen | `#filteret` | skjemaet med filteret | `folg.html` 92, 105, `hjelp.js` 865 |
| H14 | Aksjesiden og Min liste | Skjemaene ved notatene (lagre, tenkt kjøp og salg, slett) | `#mine-notater` | delen «Mine notater» | `app.py` 1642, 1922, 1934, `aksje.html` 515, `index.html` 413 |
| H15 | Alle sidene | Skjemaene i panelet «Mine notater» | `#notatpanel` | panelet, som skriptet åpner | `app.py` 1657, 1919, `hjelp.js` 381, 1019 |

### Hoppene til en annen side

Her er knappen man trykket på, ikke på siden man kommer til, så kontrollen er
at ankeret finnes, og at det man kommer til, synes.

| Nr. | Fra | Til | Kilde |
|---|---|---|---|
| A1 | «Mine notater» i stripa øverst (uten skript) | `/min-liste#mine-notater` | `_ramme.html` 63 |
| A2 | «Tilbake» og «Avbryt» på «Følg en aksje» | `/#dine-egne-aksjer`, eller `/min-liste#din-egen-liste` ved et bytte | `folg.html` 36, 40, 63, 135 |
| A3 | «Tilbake til Min liste» på siden om EODHD i demoen | `/min-liste#din-egen-liste` | `eodhd_demo.html` 12 |
| A4 | «Avbryt» ved en ferdig liste | `/min-liste#ferdige-lister` | `ferdig_liste.html` 28 |
| A5 | «Fjern» og «Angre» i «Dine egne aksjer», «Angre» i kortene, og en ferdig liste som tas i bruk | `/#dine-egne-aksjer`, `/min-liste#din-egen-liste`, `/min-liste#folg-flere` | `app.py` 2742–2744 (`VALG_TILBAKE`) |

### Det skriptet ruller til

- **Omvisningen** («Vis meg rundt» og «Spill av omvisningen», `hjelp.js`
  584–613): delen steget peker på, merkes med en ring (`.omvisning-merket`)
  og rulles øverst når den ikke synes helt. Stegene står i
  `src/hjelpetekster.py`. På Min liste er første steg «Aksjene dine», med
  ankeret `aksjene`, altså bare tabellen. På oversikten peker steget
  «Tabellen» på det samme.
- **«Ferdig» på siste steg på oversikten** (`hjelp.js` 559–572) ruller til
  raden «Skilte seg ut», eller til tabellen.

### Det som holder luft over ankeret

`stil.css` linje 146 gir `#perioden`, `#filteret`, `#visvalget` og
innstillingsboksene 16 px luft over (`scroll-margin-top`). `#aksjene` har
ingen. Ingen del av siden står fast øverst (`position: sticky` finnes ikke i
`stil.css`), så ingenting dekker det man hopper til.

### Målt i demoen før rettingen

Hver knapp over er trykket på i demoen i Edge uten hode, på en egen port, i et
vindu på 1280 × 800 px og ett på 390 × 760 px, og stedet knappen står etter
hoppet, er målt. Demoen henter aldri fra nettet.

- **H1 feiler, som gruppen fant:** knappene står 21 px over kanten av vinduet
  etter hoppet, i begge breddene.
- **H3 og H5 lander på samme sted som H1,** så «Alle» og «Min liste» er ute av
  syne også etter «Standard rekkefølge» og etter at stjernen tar raden bort.
  I Min liste står knappene da 244 px (bred) og 353 px (smal) over kanten.
- **H2 holder loddrett:** kolonnenavnet man trykket på, står øverst i vinduet.
  Linja «Sortert på …» med «Standard rekkefølge» står rett over tabellen og er
  ute av syne etter hoppet. **På smal skjerm står Signalstyrke og Retning
  utenfor vinduet sidelengs etter hoppet,** fordi tabellen er bredere enn
  skjermen og står helt til venstre igjen når siden er lastet. Se spørsmål 1.
- **H6 holder,** men knappene står ved overskriften og ikke ved tabellen.
- **H4 og H7–H13 holder** i begge breddene: knappen synes etter hoppet.
- **Omvisningen i Min liste, steget «Aksjene dine», på smal skjerm:** ringen
  står rundt tabellen, og knappene «Alle» og «Min liste» står 329 px over
  kanten av vinduet.
- **H14 og H15 er ikke målt med trykk.** Notatene bygges om i 8.37, så de
  hoppene tas der. A1 er målt: ankeret finnes. *Rettet 07.12 etter
  gjennomgangen (AK2):* de er målt med trykk, se «Etter gjennomgangen» og
  spørsmål 6.

## Det som gjøres

- **Ett sted å lande ved tabellen: `#aksjetoppen`.** På oversikten står id-en
  på en del rundt overskriften «Aksjene» og knappene «Alle» og «Min liste»,
  rett over tabellen. Den sto først på en egen `div` rundt `div.aksjetopp`, så
  linjene 8.34 endret, sto urørt. Etter at 8.34 var flettet, står den på
  `div.aksjetopp` selv, som i Min liste (gjennomgangen, BL1). H1, H2, H3 og H5 går dit på begge sidene, så overskriften,
  knappene, linja «Sortert på …» og toppen av tabellen står i vinduet etter
  hoppet, likt hver gang. `#aksjetoppen` får 16 px luft over, som de andre
  ankrene. Id-en `aksjene` blir stående på tabellen, fordi stilen, skriptet og
  omvisningen bruker den.
- **Min liste:** «Alle / Min liste» flyttes fra `div.listetopp` ved
  overskriften ned rett over tabellen, etter «Sammenlign siste børsdag med» og
  linja under, i samme oppsett som på oversikten: overskriften «Aksjene» til
  venstre og knappene til høyre, under hverandre når det ikke er plass. H6 går
  til `#aksjetoppen`. Id-en `visvalget` tas bort, og med den plassen i regelen
  for luft over ankeret. Uten merkede aksjer står knappene over avsnittet
  «Ingen aksjer i Min liste ennå». Se spørsmål 2 om overskriften.
- **Omvisningen:** steget «Aksjene dine» i Min liste peker på en del som har
  både knappene og tabellen i seg (`#aksjene-dine`), så ringen går rundt
  begge. Teksten i steget er som før. Steget «Tabellen» på oversikten er som
  før (spørsmål 4).
- **Stjernen som tar raden bort** sender til `#aksjetoppen` (`app.py`).
- **`docs/hjelp.md`** sier i dag at valget i Min liste «står til høyre for
  tittelen». Det rettes til at det står rett over tabellen (regel 19, hjelpen
  er levende).
- **Avtrykkene** i `tests/test_docker.py` regnes på nytt.

### Akseptkriteriene

- **AK1** På oversikten går «Alle» og «Min liste» over tabellen til
  `#aksjetoppen`, med perioden og sorteringen som før. Delen med id-en har
  overskriften «Aksjene» og de to knappene i seg, og står før tabellen.
- **AK2** I nettleseren, ved 1280 og 390 px, i demoen og med basen til den
  ekte versjonen: etter hoppet til `#aksjetoppen` står overskriften «Aksjene»
  og begge knappene helt innenfor vinduet, med overskriften øverst, og toppen
  av tabellen står i vinduet under dem. Det gjelder oversikten og Min liste.
- **AK3** Kolonnenavnene som sorterer, «Standard rekkefølge» og stjernen som
  tar raden bort, går til `#aksjetoppen` på oversikten og i Min liste.
  Kolonnenavnene står loddrett i vinduet etter hoppet, i begge breddene.
- **AK4** I Min liste står «Alle / Min liste» ikke lenger i `div.listetopp`.
  De står etter periodevalget og rett over tabellen, og lenkene går til
  `#aksjetoppen` med perioden og sorteringen som før. Tallene på knappene er
  som før.
- **AK5** Min liste uten merkede aksjer har fortsatt knappene, over avsnittet
  «Ingen aksjer i Min liste ennå».
- **AK6** Omvisningens steg «Aksjene dine» peker på en del som har knappene
  «Alle / Min liste» og tabellen i seg. I nettleseren går ringen rundt begge,
  og knappene står i vinduet når steget vises, ved 1280 og 390 px.
- **AK7** Hvert anker i en lenke, et skjema eller en omdirigering på
  oversikten, Min liste, børsometeret, aksjesiden, innstillingene og «Følg en
  aksje» peker på en id som finnes på siden det går til, i demoen og med basen
  til den ekte versjonen.
- **AK8** Periodeknappene (H7 og H8), bryterne (H9, H10 og H12), månedspilene
  (H11) og stjernen (H4) står i vinduet etter hoppet ved 1280 og 390 px. De
  holdt før rettingen, og testene vokter at de holder.

## Testene

`tests/test_hoppene_8_36.py`, hver med en docstring som begynner «Ville feilet
hvis …». Testene i nettleseren bruker Edge eller Chrome uten hode, som
`tests/test_hjelpefeltet.py`, og bygger demoen og den ekte versjonen under
`tmp_path` (regel 22). Ingen test gjør nettkall (AD-8). Antallet som feilet
før rettingen, føres under «Det som ble gjort».

## Det som ble gjort (07.12)

- **Testene:** `tests/test_hoppene_8_36.py` har 65 tester. 56 feilet før
  rettingen (`187370d8`), og 9 vokter det som alt holdt: stjernen når raden
  står, tallene på knappene, at hvert anker finnes, og periodeknappene,
  bryterne, månedspilene og stjernen i nettleseren. Én av de 9 er hoppet fra
  «Alle» til «Min liste» på oversikten med basen til den ekte versjonen ved
  1280 px, der knappene alt sto i vinduet på 900 px som testene bruker. Etter
  rettingen (`86b0d523`) består alle 65.
- **Rettingen** (`86b0d523`): `src/templates/index.html`, `src/app.py`
  (konstanten `AKSJETOPPEN` og omdirigeringen etter stjernen),
  `src/static/stil.css` (`#aksjetoppen` i regelen for luft over ankeret, der
  `#visvalget` sto), `src/hjelpetekster.py` (steget «Aksjene dine» peker på
  `aksjene-dine`) og `docs/hjelp.md`. Ingen endring i `hjelp.js`.
- **Min liste:** `div#aksjene-dine` går rundt `div.aksjetopp#aksjetoppen`
  (overskriften «Aksjene» og knappene), linja «Sortert på …» og tabellen. Uten
  tabell lukkes delen etter avsnittet «Ingen aksjer i Min liste ennå».
  `div.listetopp` har bare overskriften igjen. Reglene i `stil.css` for
  `.listetopp nav.visvalg` sto først urørt uten å treffe noe, og er tatt bort
  etter gjennomgangen (BL3).
- **Testene som låste de gamle ankrene,** er rettet i samme commit:
  `test_app.py`, `test_funnene_8_23.py`, `test_funnene_8_2b.py`,
  `test_min_liste.py`, `test_periodevalget_min_liste_boersometer.py`,
  `test_periodevalget_oversikten.py`, `test_rettingene_9_18.py`,
  `test_utseende.py` og `test_vis_meg_rundt_8_26.py`. De sier nå
  `#aksjetoppen` der de sa `#aksjene` eller `#visvalget` i en lenke, og at
  valget i Min liste står over tabellen og ikke ved tittelen.
- **Avtrykkene** i `tests/test_docker.py` er regnet ut på nytt. Bildene i
  `docs/appen/` er ikke tatt på nytt, så bildene av Min liste viser knappene
  ved overskriften øverst til bildene tas helt til slutt.
- **Målt i demoen etter rettingen,** med de samme trykkene som før: etter
  «Alle», «Min liste», «Standard rekkefølge» og stjernen som tar raden bort,
  står begge knappene helt i vinduet, 17 px fra toppen ved 1280 px på begge
  sidene og ved 390 px i Min liste, og 69 px fra toppen ved 390 px på
  oversikten, der knappene står under overskriften med tallet. Etter en
  sortering står kolonnenavnet 119–198 px fra toppen. I omvisningen går ringen
  i «Aksjene dine» rundt overskriften, knappene og tabellen, og knappene står
  i vinduet ved 390 px. Sorteringen på Signalstyrke og Retning ved 390 px står
  fortsatt utenfor vinduet sidelengs (spørsmål 1).
- **Den ekte versjonen** er ikke startet. Testene bygger basen til den ekte
  versjonen under `tmp_path` og måler de samme sidene som i demoen.

### Det som møter 8.34 når main flettes inn

Prøvd med en treveis fletting av filene mot `story-8-34-aksjer-som-venter`
07.12: `index.html`, `app.py`, `stil.css` og `hjelpetekster.py` flettes uten
konflikt. Disse møtes, fordi begge storyene fører seg på samme sted:

- `docs/hjelp.md`: `updated`, og avsnittet om knappene øverst (én lang linje).
  Her er endringen bare at valget i Min liste «står rett over tabellen, ved
  overskriften «Aksjene», som på oversikten» i stedet for «til høyre for
  tittelen».
- `epics.md`, `sprint-status.yaml` og `docs/skjermene.md`: storyene står etter
  8.33 i begge grenene. Tallet øverst i `skjermene.md` og «De N andre» i
  `docs/vurderingsmatrise.md` må telles på nytt.
- `tests/test_docker.py`: avtrykkene må regnes ut på nytt etter flettingen.
- Etter 8.34 har overskriften «Aksjene» på oversikten ikke tallet, så
  knappene får plass ved siden av den også ved 390 px, som i Min liste nå.

### Main flettet inn 07.12 kl. 12:30–12:48

8.34 ble flettet til main i `bdb68971`, og main er flettet inn her i
`fc5e6c9b` (ingen rebase). `index.html`, `app.py`, `stil.css`, testfilene og
resten ble flettet uten konflikt. Seks filer møttes:

- `epics.md`, `sprint-status.yaml` og `docs/skjermene.md`: oppføringene står
  i rekkefølgen 8.34, 8.35, 8.36. `skjermene.md` sier 169 storyer.
- `docs/vurderingsmatrise.md`: linja fra main, og etter den «De 127 andre,
  etter at 8.36 kom til uten bilde».
- `docs/hjelp.md`: avsnittet fra 8.34, med setningen om at valget i Min
  liste står rett over tabellen, fra 8.36.
- `tests/test_docker.py`: kommentarene fra begge storyene, og avtrykkene
  regnet ut på nytt etter flettingen.
- `updated` og `last_updated` er satt fra klokka.

Én test fra 8.34 sa at Min liste ikke har overskriften «Aksjene»
(`test_min_liste_har_ikke_tallet_ved_en_overskrift`). Den sier nå at Min
liste har overskriften én gang, uten tallet (spørsmål 2). Med 8.34 står
«Aksjene» uten tall også på oversikten, så de to sidene er like over
tabellen.

## Bevis

Skjermbilder av demoen etter hvert hopp, i bredt (1280 × 800) og smalt
(390 × 760) vindu, før og etter rettingen: 76 bilder før og 76 etter, ett per
trykk og bredde, med målingen ved siden av. De ligger utenfor repoet til
gruppen har sett dem: bildene i `docs/appen/` tas helt til slutt (gruppens
svar 07.12 kl. 08:45 på spørsmål 5 i 8.34, i `docs/ai-prompts/2026-12-07.md`).

## Det som ikke gjøres

- Ingen endring i tallene, overskriftene eller linja om aksjene som venter:
  det er 8.34.
- Notatene og panelet «Mine notater» (H14, H15) rettes ikke her: de bygges om
  i 8.37. De er målt og låst med tester slik de står (spørsmål 6).
- Ingen ny migrasjon, ingen API-kall og ingen modell.
- Bildene i `docs/appen/` tas ikke på nytt her.

## Spørsmål til gruppen

1. **Sorteringen på smal skjerm (middels).** På en skjerm på 390 px er
   tabellen bredere enn skjermen. Trykker man på «Signalstyrke» eller
   «Retning», må man først dra tabellen sidelengs, og etter hoppet står
   tabellen helt til venstre igjen, så kolonnenavnet man trykket på, er
   utenfor skjermen. Det følger av gruppens krav om at knappen skal synes
   etter hoppet også på smal skjerm, og det er ikke rettet her (regel 25).
   **Forslag:** et lite skript drar tabellen sidelengs når siden er lastet, så
   den sorterte kolonnen synes. Da står navnene på selskapene utenfor skjermen
   til man drar tilbake. Uten skript er det som i dag. **Alternativ:** la det
   stå, fordi styrken og retningen alt står under navnet på smal skjerm
   (9.18), og si det i `docs/ux-logg.md`.
   *Svar 07.12 kl. 16:07 (gruppens svar, rådet anbefalte det):* la det stå, som en kjent begrensning. Styrken og retningen står
   under navnet på smal skjerm, og et skript som drar tabellen sidelengs,
   ville skjult selskapsnavnene. Ført som U152 i `docs/ux-logg.md`. Ikke
   bygget.
2. **Overskriften «Aksjene» i Min liste (lav).** Instruksjonen sier at
   knappene flyttes ned rett over tabellen, «likt med oversikten». Bygget med
   overskriften «Aksjene» til venstre for knappene, som på oversikten, uten
   tall (tallet ved overskriften tas bort i 8.34). **Alternativ:** bare
   knappene, uten overskrift.
   *Svar 07.12 kl. 16:07 (gruppens svar, rådet anbefalte det):* godtatt. Overskriften «Aksjene» står i Min liste, likt med
   oversikten, og testen fra 8.34 står slik den er nå.
3. **Sorteringen lander også ved «Aksjene» (lav).** Gruppens svar gjelder
   «Alle» og «Min liste». Bygget slik at kolonnenavnene, «Standard rekkefølge»
   og stjernen som tar raden bort, lander på samme sted, så siden ikke flytter
   seg mellom trykkene, og linja «Sortert på …» synes etter en sortering.
   **Alternativ:** sorteringen lander på tabellen som før.
   *Svar 07.12 kl. 16:07 (gruppens svar, rådet anbefalte det):* godtatt. Sorteringen lander ved «Aksjene».
4. **Steget «Tabellen» i omvisningen på oversikten (lav).** Instruksjonen
   nevner bare «Aksjene dine» i Min liste. Ringen på oversikten står rundt
   tabellen som før, uten knappene. **Forslag:** la det stå. **Alternativ:**
   ringen tar med overskriften og knappene der også.
5. **Stjernen når raden blir stående (lav).** Raden lander helt øverst i
   vinduet, uten luft over, og kolonnenavnene synes ikke. Stjernen man trykket
   på, synes. **Forslag:** la det stå.
6. **Knappene på et notat lenger ned i lista (middels; svart på 07.12 kl. 18:15).**
   Lagt til 07.12 etter gjennomgangen (AK2), da H14 og H15 ble målt med trykk
   i demoen. «Lagre notatet» holder: på aksjesiden står knappen og det nye
   notatet i vinduet etter hoppet til `#mine-notater`, og i panelet står
   panelet åpent med knappen og notatet i vinduet (1280 px). Men «Noter et
   tenkt kjøp», «Noter et tenkt salg» og «Slett» sender til toppen av «Mine
   notater», ikke til notatet man trykket på. I Min liste i demoen, med fire
   notater, sto notat nummer to delvis under kanten ved 390 × 760 px etter
   et trykk på knappen der (538–1035 px fra toppen), og nummer tre og fire
   helt under. Ved 1280 × 800 px sto nummer fire under kanten. Trykket på
   nummer tre og fire er ikke prøvd; det følger av hvor de står. I panelet er
   det samme ikke målt. **Forslag:** la det stå til 8.37, som tar bort tenkt
   kjøp og salg og bygger notatene om (instruksjonen 07.12 kl. 00:44), og ta
   med der at «Slett» og det som blir igjen, lander ved notatet eller ved
   plassen det sto. **Alternativ:** hvert notat får sitt eget anker nå, og
   skjemaene sender dit. Det rører `_notat.html`, de tre rutene og panelet,
   som 8.37 skriver om.
   *Svar 07.12 kl. 18:15 (gruppens svar, rådet anbefalte det):* la det stå til 8.37, som en kjent begrensning i 8.36. Ført som
   U153 i `docs/ux-logg.md`. Kravet legges i spesifikasjonen for 8.37b:
   «Slett» og «Legg til» på et notatkort lander ved kortet, på aksjesiden og
   i panelet, ved 1366 og 390 px bredde, med en test som feiler først. Ingen
   kode er endret her.
7. **Bevisene ligger utenfor repoet, og «den ekte versjonen» i testene er en
   testbase (lav).** Lagt til 07.12 etter gjennomgangen (AK6). Skjermbildene
   av demoen ligger utenfor repoet, så de kan ikke etterprøves fra repoet, og
   den ekte versjonen er ikke startet: testene bygger en base slik hentingen
   gjør, under `tmp_path`, og måler de samme sidene. **Forslag:** la det stå.
   Gruppen ser bildene, og bildene i `docs/appen/` tas helt til slutt. Vil
   gruppen ha hoppene sett i den ekte versjonen, gjør gruppen det selv i
   nettleseren, siden en gren aldri rører basen (regel 22).
   *Svar 07.12 kl. 16:07 (gruppens svar, rådet anbefalte det):* godtatt. Bevisbildene ligger utenfor repoet, og testene bruker en
   testbase.

## Gjennomgangen med fire roller (07.12)

En egen gjennomgang med de fire rollene gikk gjennom head-en `0eafe19c`:
**0 høye funn, 2 på middels og 13 lave.** Ført her 07.12 kl. 14:33, slik
funnene ble gitt videre til byggingen. Funnene som krever svar fra gruppen, er
ikke rettet og har graden sin (regel 25).

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| AK1 | middels | Sorteringen på smal skjerm: kolonnenavnet står utenfor skjermen sidelengs etter hoppet | Åpent til gruppen hadde svart (spørsmål 1). Svar 07.12 kl. 16:07: la det stå, som en kjent begrensning, ført som U152 i `docs/ux-logg.md`. Ikke bygget |
| AK2 | middels | H14 og H15, skjemaene ved notatene (`#mine-notater` og `#notatpanel`), var lagt til 8.37 uten at gruppen var spurt, mens instruksjonen sier alle hoppene | Målt med trykk i demoen og låst med to tester i nettleseren, i demoen og med testbasen. «Lagre notatet» holder på aksjesiden og i panelet. Knappene på et notat lenger ned i lista holder ikke: nytt spørsmål 6 på middels, åpent til gruppen har svart. Gruppens svar 07.12 kl. 16:07 sier at funnet lukkes med målingen hvis den holder, og at et valg skal komme som spørsmål med forslag: målingen holder ikke for knappene lenger ned, så spørsmål 6 sto åpent. Svar 07.12 kl. 18:15: kjent begrensning i 8.36, ført som U153 i `docs/ux-logg.md`, og tas i 8.37b |
| AK3 | lav | Overskriften «Aksjene» i Min liste, og at sorteringen lander ved «Aksjene», er valg gruppen ikke har tatt | Til gruppen: spørsmål 2 og 3, som alt sto. Svar 07.12 kl. 16:07: godtatt, begge står som bygget |
| AK4 | lav | `EXPERIENCE.md` sier at omdirigeringen går til `#aksjene` når raden er borte | Rettet: en Rettet-linje i `EXPERIENCE.md` |
| AK5 | lav | Spesifikasjonen manglet kjøringene og CI på head-en, og «69 px» var målt før 8.34 ble flettet | Rettet: ført under «Etter gjennomgangen», og målt på nytt i demoen etter flettingen: 17 px i begge breddene på begge sidene |
| AK6 | lav | Bildene ligger utenfor repoet, og «den ekte versjonen» i testene er en testbase | Til gruppen: spørsmål 7 (lav). Svar 07.12 kl. 16:07: godtatt |
| BL1 | lav | Id-en `aksjetoppen` sto på en ekstra `div` rundt `div.aksjetopp` på oversikten, og på `div.aksjetopp` i Min liste | Rettet: id-en står på `div.aksjetopp` begge steder, og testene som låser formen, følger med |
| BL2 | lav | `div#aksjene-dine` åpnes ett sted og lukkes to, uten at lukkingen peker på åpningen | Rettet: kommentarer ved begge lukkingene |
| BL3 | lav | Utdaterte kommentarer i `index.html` og `stil.css`, og døde regler for `.listetopp nav.visvalg` | Rettet: kommentarene sier det som er sant, og de to døde reglene er tatt bort. Ingen eldre test låste dem |
| BL4 | lav | Id-en står som tekst i malen og som konstant i `app.py` | Latt stå, med en kommentar i malen. Testene bruker konstanten, så de feiler hvis de to ikke er like |
| BL5 | lav | Docstringen i `_merk_tre`, en død gren i en påstand, og et uforklart `[7]` | Rettet |
| TH1 | lav | H10, pilene og «Vis dagen» (H7) og `#filteret` (H13) var ikke i nettlesertesten, og den gikk bare mot demoen | Rettet: lagt til, og testen går mot demoen og testbasen |
| TH2 | lav | Ingen test sjekket at `#aksjene-dine` er lukket riktig med tom Min liste | Rettet: ny test, tre adresser. Prøvd ved å ta bort hver av de to `</div>`: testen feilet begge ganger |
| TH3 | lav | Søstertestene i 8.34-fila sjekket ikke hvor tallene står | Rettet: `.antall` står bare inni de to knappene i `div.aksjetopp`, i begge testene |
| TH4 | lav | Grensene i nettlesertesten var romslige (300 px til tabellen) | Rettet: knappene høyst 40 px fra toppen, tabellen høyst 110 px uten linja «Sortert på …» og 170 px med, kolonnenavnet høyst 260 px, og overskriften og knappene på samme linje. Samme grenser i begge breddene, fordi sidene er like over tabellen etter 8.34. Luften er én tekstlinje, så en litt høyere skrift ikke velter testen |

### Etter gjennomgangen

- **Storyfila** har 76 tester etter gjennomgangen.
- **H14 og H15 målt med trykk i demoen** (1280 × 800 og 390 × 760 px):
  etter «Lagre notatet» på aksjesiden står knappen 233 px (bred) og 293 px
  (smal) fra toppen og det nye notatet rett under. Etter «Lagre notatet» i
  panelet står panelet åpent, med knappen 377 px fra toppen. Under 1056 px
  har siden ikke panelet, og knappen «Mine notater» går til Min liste.
  «Slett» på et notat med et tenkt kjøp går til spørsmålet «Slett notatet?»,
  som er en egen side. Resten står i spørsmål 6.
- **Målt på nytt i demoen etter at 8.34 var flettet inn:** etter «Alle»,
  «Min liste», «Standard rekkefølge» og stjernen som tar raden bort, står
  knappene 17 px fra toppen ved både 1280 og 390 px, på oversikten og i Min
  liste. Tallet «69 px» over er fra før 8.34, da overskriften på oversikten
  hadde tallet og knappene sto under den ved 390 px. Etter en sortering står
  kolonnenavnet 119–190 px fra toppen.
- **Kjøringene på `0eafe19c`** (main med 8.34 flettet inn), 07.12: hele
  `uv run pytest` kl. 12:48–13:25, 7286 bestått og 24 hoppet over, og
  `uv run pytest --dokumentene` kl. 13:25–13:48, 3610 bestått og 7 hoppet
  over. CI var grønn i alle fire jobbene (run 47823896826), med 7209 bestått
  og 101 hoppet over i jobben `pytest`. Kjøringene etter rettingene her står
  i PR-en.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel 22),
  og arbeidet skjer i en egen worktree.
- `data/` og `.env` røres ikke. Den ekte versjonen startes ikke og stoppes
  ikke, og kveldsjobben røres ikke. Demoen for bildene startes på en egen
  port, ikke 8000.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testene feiler før rettingen (56 av 65; de 9 andre vokter det som alt holdt)
- [x] AK1–AK8 har hver minst én test, og testene består etter rettingen (65 av 65)
- [x] Skjermbilder av demoen, bredt og smalt, før og etter (utenfor repoet)
- [x] Avtrykkene i `tests/test_docker.py` er regnet på nytt (bildene er ikke tatt på nytt)
- [x] `ruff check` og `ruff format --check` er grønne (`tests/test_ruff.py` besto)
- [x] `uv run pytest` og `uv run pytest --dokumentene` er grønne på `8173238f`, kjørt 07.12 kl. 11:16–12:02
      (7191 bestått og 24 hoppet over) og kl. 12:02–12:22 (3515 bestått og 7 hoppet over). Commiten etter
      endrer bare denne lista
- [x] Gjennomgangen med fire roller er tatt (07.12): 0 høye, 2 på middels og 13 lave. De lave som kan rettes, er rettet
- [x] Spørsmål 1 (middels) er svart på av gruppen (regel 25): svaret 07.12 kl. 16:07, la det stå, ført som U152 i `docs/ux-logg.md`
- [x] Spørsmål 6 (middels) er svart på av gruppen (regel 25): svaret 07.12 kl. 18:15, la det stå til 8.37b, ført som U153 i `docs/ux-logg.md`
- [x] CI er grønn, og PR-en er flettet låst til head-en (`688775b2`, 07.12 kl. 21:29)

## Flettet 07.12

PR #200 er squash-flettet i `688775b2` mandag 07.12 kl. 21:29, låst til head-en `539de7d0` (main flettet inn i grenen), etter instruksjonen 06.12 kl. 22:16 i `docs/ai-prompts/2026-12-06.md` og gruppens svar 07.12 kl. 16:07 og 18:15 i `docs/ai-prompts/2026-12-07.md`. CI var grønn i alle fire jobbene (run 47910373460). «Alle», «Min liste», kolonnenavnene som sorterer, «Standard rekkefølge» og stjernen som tar raden bort, lander ved overskriften «Aksjene» med knappene synlige, i bredt og smalt vindu. I Min liste står «Alle» og «Min liste» rett over tabellen, ved en ny overskrift «Aksjene», og omvisningens steg «Aksjene dine» har én ring rundt overskriften, knappene og tabellen. Gjennomgangen med fire roller hadde ingen høye funn, 2 på middels og 13 lave. AK1 (sorteringen på smal skjerm) står som kjent begrensning, U152 i `docs/ux-logg.md`, og AK2 (knappene på et notat lenger ned) som U153, med et krav i 8.37b; begge etter gruppens svar. Ti lave er rettet. På grenen før flettingen: storyfila 76 bestått, dokumenttestene 3621 bestått og 7 hoppet over, og hele settet 7297 bestått og 24 hoppet over på `445ff987`, før de to siste commitene, som bare endret dokumenter. Bildene i `docs/appen/` er ikke tatt på nytt. Storyen ble bygget av en egen byggeagent.
