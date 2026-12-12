---
title: 'Story 8.39: Kursgrafen, graftittelen og Børsometeret'
type: 'feature'
created: '2026-12-10'
updated: '2026-12-11T16:24'
status: 'done'
route: 'dispatch'
baseline_commit: '13408622'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-37c-omvisningen.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-38-de-smaa-tekstene.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md'
  - '{project-root}/_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/begrunnelser.md'
  - '{project-root}/docs/ai-prompts/2026-12-07.md'
  - '{project-root}/docs/ai-prompts/2026-12-08.md'
  - '{project-root}/docs/ai-prompts/2026-12-10.md'
---

Skrevet 10.12 kl. 19:14 (`date`) på grenen `story-8-39-kursgrafen`, som står på
`13408622` (`origin/main` da grenen ble laget, med 8.38 flettet). Spesifikasjonen
er første commit på grenen. **Ingenting er bygget:** ingen kode, ingen tester og
ingen dokumenter utenom denne fila. Steg 4 i beskjeden 10.12 kl. 19:10 sier
«Start 8.39 med spesifikasjonen (ikke bygg i kveld)». Storyen bygges når gruppen
har svart på spørsmålene på middels og høyt (regel 25). De lave bygges med
forslaget etter den stående regelen 08.12 kl. 21:43.

*Lagt til 2026-12-10 (gruppens svar kl. 20:00):* svarene står ved hvert
spørsmål, og storyen er bygget på grenen etter dem. Se «Det som ble gjort» og
«Til gruppen før flettingen» nederst, og spørsmål 19, som byggingen fant.

*Lagt til 2026-12-11 (gruppens svar kl. 14:25 på spørsmål 21):* steg 15 i
omvisningen er delt i to, «Linjene i grafen» (15) og «Merkene på kurslinja»
(16), og stegene etter har ett nummer til. Stegnumrene ellers i denne
spesifikasjonen er dem som gjaldt da de ble skrevet: steg 22 (Børsometer) er
steg 23 i appen nå, og radene om merkene på kurslinja, som justeringsdagen,
står i steg 16.

## Storyen

Som **bruker som ser på kursgrafen og Børsometeret** vil jeg at hvert merke i
grafen har et navn og en forklaring, at tittelen sier hvilken periode og dag
grafen viser, og at Børsometeret sier med én setning hvilke bransjer som steg og
falt mest, så jeg ikke må lete etter hva linjene og tallene betyr.

## Grunnlaget

Alt i tabellen er lest i denne økta. Teksten i «…» er ordrett fra kilden.

| Kilde | Hva den avgjør |
|---|---|
| Beskjeden 10.12 kl. 19:10, steg 4 (`docs/ai-prompts/2026-12-10.md` 279). **Gruppens siste ord om 8.39, og gjelder foran eldre ord** | Steg 15 i omvisningen, U for utbytte, den grå setningen, og at Børsometeret og graftittelen er med «som før» |
| Beskjeden 07.12 kl. 11:44, steg 6 (`2026-12-07.md` 349), gruppens svar kl. 11:41 | T, B og I i kursgrafen, båndet, «Vanlig volum», merkene grå uten tall, også den smale grafen |
| Beskjeden 07.12 kl. 11:44, innledningen (`2026-12-07.md` 324) | Kursgrafen er 8.39, «fordi den rører grafen og ikke tabellene» |
| Svaret 07.12 kl. 00:50 om Børsometeret (`2026-12-07.md` 137–141), funnet kl. 00:47 | Overskriften, linja under og omvisningens første steg på Børsometer |
| Refleksjonsloggen 07.12, faktalista (`2026-12-07.md` 443) | «T, B og I tydeligere i kursgrafen (8.38 og 8.39)» |
| Rekkefølgen (`2026-12-07.md` 493, 607 og 616; `2026-12-08.md` 378 og 432; `2026-12-09.md` 250) | 8.39 kommer etter 8.38 og README-storyen, og før 8.42. «Ingenting kuttes» (07.12 kl. 22:06) |
| Sjekken av vedtakene 05.–07.12, gruppe B (`2026-12-08.md` 400) | «B (graftittelen): «Kursutvikling, <periode> fram til <dag>» og dagslinja på alle periodevalg på aksjesiden.» |
| Svaret 08.12 kl. 17:44, steg 2 (`2026-12-08.md` 432) | «8.39 (kursgrafen og graftittelen, med funnet ført i ux-logg.md)» |
| Svaret 08.12 kl. 21:43, steg 1 (`2026-12-08.md` 523 og 532) | 8.39 og 8.40 er én story, 8.39, «med én spesifikasjon, én gjennomgang og én føring» |
| Svaret 09.12 kl. 21:20, steg 3 (`2026-12-09.md` 545) | PRD-sjekken kommer etter at 8.39 er flettet og før 8.42 |
| PRD-sjekken 10.12 kl. 13:15, steg 2 (`2026-12-10.md` 79), og rådets liste `prd-sjekk-runde-1-1012.md`, punkt 8 | «8 (kursgrafen) i 8.39». Punkt 8: «FR-202 og FR-206 (kursgrafen): etiketten «50-dagers snitt (sjekk 1)» og «hver retning har sin form». […] *Sjekk i 8.39:* PRD-en følger, og «form» eller «farge» stemmer med grafen.» |
| Beskjeden 10.12 kl. 19:10, steg 3 (`2026-12-10.md` 277) | Spørsmål 43 i 8.38 tas i 8.42, ikke her |
| Svaret 13.10 på spørsmål 6 i endringsforslaget (`sprint-change-proposal-2026-10-13.md` 820–822) | «merket står under kursen. Det sier «utbytte» når dataene fra EODHD har utbytte den dagen (N1, punkt 4.9), ellers «justeringsdag», og FR-407 rettes etter det.» Aldri bygget (se «Justeringsdagene») |

Steg 4 kl. 19:10, ordrett:

> «Start 8.39 med spesifikasjonen (ikke bygg i kveld). Ta med steg 15 i
> omvisningen: én rad per merke i kursgrafen, tegnet som i grafen: linjene
> (kurs, hovedindeks, T snitt 50 dager, B båndet, I gul strek i volumet, mørk
> linje i volumet - sjekk hva den viser) og merkene på kurslinja (prikker for
> positiv, negativ, blandet; gul ring 3 av 3; strek nederst = justeringsdag).
> Justeringsdager får bokstaven U i grafen når det er utbytte; er noen splitt
> eller annet, legg fram forslag. Raden: «U utbytte: kursen er justert den
> dagen». Den lange grå setningen om prikkene tas bort. Børsometeret (8.40) og
> graftittelen er med i 8.39 som før.»

Steg 6 kl. 11:44, ordrett:

> «Kursgrafen på aksjesiden (gruppen 07.12 kl. 11:41, rådet anbefalte det;
> funnet: T, B og I var vanskelige å finne, og båndet nesten usynlig). Båndet
> for vanlig sving gjøres tydeligere (sterkere fyll, fortsatt lyst). Ved navnene
> til høyre: et lite grått merke T foran «50-dagers snitt (Trend)»; under «Kurs
> (justert for utbytte)» en ny linje med grått merke B, en liten rute i båndets
> farge og «Lyst bånd: vanlig sving (Bevegelse)»; ved den gule streken i volumet
> grått merke I og «Grense (Interesse)», og ved den mørke streken «Vanlig
> volum». Merkene er grå uten tall, ikke røde eller grønne, fordi de forklarer
> linjene, ikke dagens utslag. Gjelder også den smale grafen. Omvisningens steg
> 16 står i del 4. Test som feiler først.»

Svaret kl. 00:50 om Børsometeret, ordrett (`2026-12-07.md` 137–140):

> «Gruppens funn 07.12 kl. 00:47: Børsometeret sier «Demo Børs · fredag 09.10 ·
> 15 aksjer i 8 bransjer», mens appen følger 16, og overskriften er bare
> «Børsometer». Gruppens svar kl. 00:50 (rådet anbefalte det):
> - En overskrift som sier noe, laget av appen fra tallene med faste setninger,
>   uten KI, for eksempel «Sjømat steg mest, energi falt mest fredag». For en
>   periode: «… i perioden». Bransjer med bare én aksje telles ikke med, som i
>   KI-teksten («minst to aksjer»). Er alle opp eller alle ned, sier den det.
> - Linja under følger oversikten: «[x] aksjer i [y] bransjer», og bare når
>   tallene er ulike, samme forklaring som på oversikten. Samme tall og ord, fra
>   samme funksjon. Med demoen på 18 (svaret kl. 01:12) står forklaringen ikke
>   der fra start.
> - Omvisningens første steg på Børsometer nevner overskriften: «Overskriften
>   sier hvilke bransjer som steg og falt mest.»»

Steg 6 kl. 11:44 sier «Omvisningens steg 16 står i del 4». Steg 4 kl. 19:10
sier steg 15, og i koden er kursgrafen steg 15 (`src/omvisning.py` 1300) og
«Signalet forklart» steg 16 (1303). Steg 4 kl. 19:10 gjelder foran, så
spesifikasjonen bruker steg 15. Spriket er ikke et spørsmål, fordi teksten i steg
16 ikke endres.

Funnet kl. 00:47 sa «15 aksjer i 8 bransjer». Etter 8.35 sier demoen «18 aksjer i
9 bransjer» (`tests/test_boersometer.py` 408–411). Tallene er ulike fordi demoen
er endret, ikke fordi kildene spriker.

## Det som er slått opp

Linjenumrene gjelder `13408622`.

### Kursgrafen i dag

- Grafen er en SVG laget i malen `src/templates/aksje.html` 194–317 av tallene
  fra `bygg_graf` i `src/graf.py` 608–726. Den smale grafen er samme mal med
  `smal=True` (`graf.py` 634–645, `aksje.html` 206). Ingen JS tegner grafen.
- **Linjene:** kursen (`polyline.kurslinje`, `aksje.html` 241; `stil.css` 814,
  `--kurs: #1F4E8C`, 2,5 px), 50-dagers snittet (`polyline.ma50linje`, 239;
  `stil.css` 815, `--snitt: #9A5A0E`, 1,75 px), hovedindeksen stiplet
  (`polyline.indekslinje`, 236; `stil.css` 818, `--dempet`, `6 4`).
- **Navnene** står ved enden av linjene i feltet til høyre (`graf.py` 461–484,
  `HOEYRE = 170` i 49), i 12 px og linjefargen (`stil.css` 821–825). Teksten er
  `linjenavn` i `aksje.html` 203: «Kurs (justert for utbytte)»,
  `ma_vindu ~ "-dagers snitt (sjekk 1)"` og «Hovedindeksen». På smal skjerm står
  de i en forklaring under datoene, med et stykke av linja (`aksje.html`
  277–280; `graf.py` 495–500, `FORKLARING = 52`, `FORKLARINGSLINJE = 16`).
  **Det finnes ingen T, B eller I i grafen i dag**, og ingen navn ved båndet
  eller strekene i volumet (søk etter «(Trend)», «Vanlig volum» og «Lyst bånd» i
  repoet ga ingen treff utenfor dagsfilene).
- **Båndet** (sjekk 2) er `polygon.baand` (`aksje.html` 233), regnet i
  `graf._baandet` (546–560): forrige dags kurs pluss og minus standardavviket.
  Fyllet er `--kurs` med `fill-opacity: 0.08` (`stil.css` 1288). Omvisningens
  lille rute for båndet er `color-mix(in srgb, var(--kurs) 12%, var(--hvit))`
  (`stil.css` 1720), altså ikke samme verdi.
- **Volumet:** søylene (`rect.volumsoeyle`, `stil.css` 1289), og to streker
  regnet i `graf._volumet` (563–605): `polyline.medianstrek` og
  `polyline.grensestrek` (`aksje.html` 292–293).
- **«Mørk linje i volumet» er medianvolumet**, det steg 4 ber om å sjekke:
  `medianstrek` tegnes ved `p.median` (`graf.py` 600), som er
  `medianvolum(...)` med `p.volum_vindu` (`aksjedetalj.py` 341–343), samme
  funksjon som sjekk 3. Streken er `stroke: var(--tekst)` (`#3C4048`), 1,5 px
  (`stil.css` 1290). Teksten under grafen sier: «Den mørke streken er
  medianvolumet de {{ parametre.volum_vindu }} dagene før, og den gule er grensen
  for sjekk 3, {{ parametre.volumfaktor }} × medianen.» (`aksje.html` 347), og
  `docs/hjelp.md` 194 sier det samme med 20 og 1,5. Den gule er
  `grensestrek`, `volumfaktor × median` (`graf.py` 601), `--gul-symbol`
  (`stil.css` 1292).
- **Prikkene** (FR-206) er `g.signaldager` (`graf.py` 665–678), lest fra de
  lagrede vurderingene. Formen settes i malen (`aksje.html` 263–265): firkant
  (`rect`) for Negativ, rute (`polygon`) for Blandet, og rund (`circle`) ellers,
  altså Positiv. Fargen settes i stilarket: `--opp`, `--ned` og `--blandet`
  (`#6A46A0`) (`stil.css` 1294–1296). **Retningen har både form og farge.**
- **Gul ring ved 3 av 3:** klassen `alle` når styrken er minst `alle`
  (`graf.py` 672–673, `app.py` 1788 gir `ANTALL_SJEKKER`), med
  `stroke: var(--gul-symbol); stroke-width: 2.5` (`stil.css` 1297), og 1 px
  større radius (`graf.py` 673). En dag regnet i ettertid har hvit midte og
  stiplet kant (`stil.css` 1301–1305).
- **Streken nederst** er `line.justeringsdag`, 10 px høy ved bunnen av
  tegneflaten (`aksje.html` 271; `stil.css` 1286, `--tekst`, 2 px), én per
  justeringsdag grafen har (`graf.py` 715–717, `app.py` 1781–1783).
- **Teksten under grafen:** den korte linja `p.graf-kort` (`aksje.html` 323), for
  eksempel «Prikkene er dager med signalstyrke 2 eller mer.» og «De korte
  strekene nederst er justeringsdager.», og detaljene bak «Mer om grafen»
  (324–355), blant dem «Rund prikk er positiv, firkant negativ og rute blandet.»
  (333). Etiketten for skjermleseren sier «… den tynne er 50-dagers snitt (sjekk
  1)» (208).
- **Hjelpen bak «?» ved grafen** er `hjelpevindu("hjelp-graf", …)`
  (`aksje.html` 585) med tekstene `grafen`, `grafen_uten_snitt`, `indekslinja`,
  `streken` og `perioden` i `src/hjelpetekster.py` 749–845. `grafen` har kilden
  `(AKSJE_MAL, '"Kurs (justert for utbytte)"')` (754), så navnet må stå i malen
  også etter byggingen, ellers feiler kildetesten i `tests/test_hjelpetekster.py`.

### Graftittelen

- `aksje.html` 184: `Kursutvikling, {{ overskrift }}`, og bare når `dagen` finnes,
  `<span class="grafdato"> {{ ukedag }} {{ dato }}</span>`. Med kort serie:
  «Kursutvikling fra … til …».
- `overskrift` er `OVERSKRIFT[valg.periode]` (`app.py` 1837) fra `src/perioder.py`
  103–112: «6 måneder fram til» for siste børsdag og «Vis dagen», og «1 uke»,
  «1 måned», «3 måneder», «6 måneder», «i år» og «1 år» uten dag.
- `dagen` finnes bare ved den første knappen og en valgt dag (`app.py` 1740–1741
  og 1786). `.grafdato` er `display: block` (`stil.css` 1890), så dagen står på
  en egen linje under tittelen.
- Linja over grafen med endringen og signalet for dagen (`p.dagen`,
  `aksje.html` 188–193) står bare ved den første knappen
  (`dagen_i_linja=valg.periode == SISTE`, `app.py` 1833).
- Sjekken 08.12 kl. 16:56 fant at «graftittelen «Kursutvikling, <periode> fram
  til <dag>»» og «graftittelen som funn i `docs/ux-logg.md`» mangler
  (`2026-12-08.md` 415). Siste rad i ux-loggen er U156 (`docs/ux-logg.md` 839).

### Justeringsdagene: kan appen skille utbytte fra splitt?

**Nei, ikke med dataene appen har i dag.**

1. `src/justeringsdager.py` 39–44 sammenligner bare endringen i `slutt` og i
   `justert_slutt` fra forrige rad, med terskelen 0,1 prosentpoeng (20). Modulen
   sier selv: «Metoden ser justeringer, ikke hva som ble justert, så sidene sier
   «justeringsdag».» (6–7).
2. `/api/eod` har ikke noe utbyttefelt: `begrunnelser.md` §11 (531–533) og
   forbehold 1: «Metoden ser justeringer, ikke utbytter. En aksjesplitt gir samme
   utslag. […] Skal merkingen si *utbytte* med ord, må kilden si det.» (591–594).
3. FR-407 sier: «Metoden ser justeringer, ikke utbytter, og en splitt gir samme
   utslag. Derfor sier appen «justeringsdag», ikke «utbytte».» og «Ordet
   «utbytte» står ikke ved merket.» (`prd.md` 1113–1114 og 1125). Tre tester
   krever det: `tests/test_justeringsdager_2_6_8_14.py` 172–174, 184 og 214–219.
4. Tabellen `eksdato` (`src/migrasjoner/0016_eksdato.sql`) har **én rad per
   symbol** med den **kommende** eks.datoen, og «en flyttet dato erstatter den
   gamle» (5–8). Den har ingen historikk over tidligere utbytter. Den skrives bare
   av `src/eksdato.py`, og **ingen annen fil i `src/` leser den** (søk etter
   «eksdato» og «eks_dato»: bare migrasjonen og `eksdato.py`). FR-207 og FR-414
   er «senere» (`prd.md` 248, 267, 899–908 og 1333–1345). Om tabellen i basen har
   rader, er ikke slått opp (`data/` leses ikke).
5. **Demoen har ingen justeringsdager:** `src/demo.py` 314 og 334 setter
   `justert_slutt=slutt` for hver rad, og `docs/skjermene.md` 556 sier «Ikke
   synlig i demoen: demoen har ingen justeringsdager». Streken, en U og raden i
   steg 15 kan altså ikke sees i demoen uten nye demodata.
6. Gruppen svarte 13.10 på spørsmål 6 at merket skal si «utbytte» når dataene
   fra EODHD har utbytte den dagen (`sprint-change-proposal-2026-10-13.md` 822),
   med story 2.15 «Utbytte fra EODHD» og `/api/div` (665–696). `/api/div` ble
   prøvd 13.10 med to kall og svarte 200 på gratisnivået, med feltene `date`,
   `value`, `unadjustedValue` og `currency` (`docs/kilder-og-rettigheter.md`
   650–671), men «Vilkår ikke lest» (34). 2.15 er ikke skrevet inn som story i
   `epics.md` (bare nevnt som reservert nummer, 2189) og har ingen linje i
   `sprint-status.yaml`, og FR-407 er ikke rettet. Med 18 aksjer er det ingen
   kall igjen om kvelden (`sprint-change-proposal-2026-10-13.md` 705–709), så
   utbyttet måtte hentes en dag uten henting (svaret 13.10 på spørsmål 21, 869).
7. `designregler.md` §4 har fortsatt «U ved kursen: aksjen har betalt utbytte i
   perioden.» (140), uten Rettet-linje, mens FR-407 sier det motsatte.

Forslaget står i spørsmål 1.

### Børsometeret i dag

- Overskriften er `<h1 class="overskrift">Børsometer {{ hjelpeknapp(…) }}</h1>`
  (`src/templates/boersometer.html` 25).
- Linja under: `{{ "Demo Børs" if eksempeltall else "Oslo Børs" }} · {{ dagen|ukedag }}
  {{ dagen|dato }} · {{ antall_aksjer }} aksjer i {{ bransjer|length }} bransjer`
  (27). `antall_aksjer=len(ruter)` (`app.py` 1176): én rute per aksje i lista,
  **også de uten kurs den dagen** («Ingen kurs», `boersometer.py` 307–318),
  men **ikke** aksjene som venter på hentingen, som ikke er i `poster`
  (`app.py` 1072–1073). Det er spriket gruppen fant 07.12.
- Oversikten bruker `markedsoversikt.maalte_aksjer` (`markedsoversikt.py`
  528–556) for tallet i overskriften og linja under, og forklaringen
  «Tabellen har {foelger} aksjer. {n} har ikke tall {ukedag}: …» (554). Linja på
  oversikten er `{{ boers }} · {{ dato }} · {{ antall_maalt }} aksjer`, uten
  bransjer (`index.html` 266–269). Med «Vis dagen» viser oversikten ingen
  forklaringslinje (`tallforklaring=None if annen_dag`, `app.py` 1503).
- Børsometerets tabell har aksjene i lista, ikke dem som venter
  (`boersometer.html` 150–173), så «Tabellen har N aksjer», med N som også teller
  dem som venter, stemmer ikke der (spørsmål 6).
- Snittet per bransje er `boersometer.snitt` (286–291), for rutene med endring.
  KI-teksten om dagen tar bare med bransjer med minst to aksjer i lista, og minst
  to av dem med endring (`src/dagene.py` 23–30 og `MINST_I_BRANSJEN = 2`, 63).
- Omvisningens første steg på Børsometer er steg 22 i koden (`omvisning.py`
  950–968 og 1330–1336), det 21. i den ekte versjonen, fordi bare steg 19 er
  bare i demoen (`omvisning.py` 1426–1427 og 1441). Avsnittet er «Hele lista på
  ett blikk. Hvilke bransjer steg, og hvilke falt? Det står over hver bransje.»
  (953). Det kom av gruppens svar 09.12 kl. 01:35 på G16 (`spec-8-37c-omvisningen.md`
  1258–1261), fordi del 2 sa «Det står i overskriften» og overskriften ikke sa
  det. `tests/test_omvisningen_8_37c_svarene.py` 212 krever «Det står over hver
  bransje.» og at ordet «overskriften» ikke står i steget (spørsmål 7).

### Omvisningen, steg 15

- `omvisning.py` 766–791. Rader i dag: kurslinja – «kursen»; stiplet –
  «hovedindeksen»; grått T + snittlinje – «Trend: snittet siste 50 dager. Kursen
  langt over eller under gir utslag»; grått B + bånd – «Bevegelse: lyst bånd,
  vanlig sving. Kursen utenfor båndet gir utslag»; grått I + gul strek –
  «Interesse: gul strek i volumet. Søyle over streken gir utslag». Merkene er
  `brikke(…, None)`, grå uten tall (84–94).
- **Den lange grå setningen om prikkene** er `graatt(…)` i 786–789: «Prikkene på
  kurslinja er dagene som skilte seg ut, i fargen for retningen, med gul ring ved
  3 av 3. Før musa over grafen for å se tallene hver dag.» Den låses av
  `tests/test_omvisningen_8_37c.py` 262–264 og
  `tests/test_omvisningen_8_37c_svarene.py` 97 (svaret på G7 om «Før musa»).
- Det mangler rader for den mørke streken, prikkene, den gule ringen og streken
  nederst.
- En rad kan ha `krever`: «finnes det ikke, tar skriptet bort raden»
  (`omvisning.py` 126–135).
- Ringen er `anker=["main figure"]` (1300), hele figuren med teksten under.
- **Spriket i kildene om hvem som skrev tekstene** (regel 12):
  `spec-8-37c-omvisningen.md` 209 har steg 15 som gruppens låste tekst fra del 4
  («grå T + brun linje – «Trend: snittet siste 50 dager …»» og den grå
  setningen), mens «Til gruppen før flettingen» i
  `spec-8-38-de-smaa-tekstene.md` 1611–1617 merker de samme radene og den grå
  setningen som «byggeagentens egne». Spørsmål 15.

### PRD-en

- FR-202 (`prd.md` 781–801): «Grafen tegner kursen og 50-dagers glidende snitt
  («50-dagers snitt (sjekk 1)»).» og to streker i volumet, uten navn.
- FR-206 (884–897): «Hver retning har sin form, og 3 av 3 har en gul ring.» Koden
  har både form og farge (over), så «form» stemmer, men fargen står ikke.
- FR-407 (1103–1126): se «Justeringsdagene».
- `prd.md` er levende (regel 19, tillegget 12.11): teksten rettes der den står, og
  endringen føres som en datert linje under «Endringer etter 12.11» i
  `prd-endringslogg.md` (1607).

## Det som gjøres

### Fil for fil

| Fil | Endring |
|---|---|
| `src/graf.py` | Plass og koordinater for de nye navnene og merkene: B-raden under kursnavnet, I og «Vanlig volum» ved enden av strekene i volumfeltet, T foran snittnavnet; den smale grafens forklaring får radene, og `SMAL_HOYDE`/`FORKLARING` følger. Ingen ny regning av kursene |
| `src/templates/aksje.html` | Navnene og de grå merkene i SVG-en (som `brikke graa`), den lille ruta i båndets farge, tittelen over grafen, dagslinja (spørsmål 4), etiketten og teksten under grafen (spørsmål 11) |
| `src/static/stil.css` | Sterkere bånd (spørsmål 10), ett token for båndet som også omvisningen bruker, stil for de grå merkene i SVG-en, og radene i steg 15 tegnet med de samme fargene som grafen |
| `src/perioder.py` | `OVERSKRIFT` får «fram til» for alle periodene (spørsmål 4) |
| `src/app.py` | Dagen til tittelen for alle periodene; Børsometeret får tallene fra `maalte_aksjer` og overskriften |
| `src/boersometer.py` | Én ren funksjon som lager overskriften av bransjene, uten KI (spørsmål 5) |
| `src/markedsoversikt.py` | `maalte_aksjer` gir grunnene for seg, så Børsometeret kan bruke dem (spørsmål 6) |
| `src/templates/boersometer.html` | Overskriften, linja under og forklaringslinja |
| `src/omvisning.py` | Steg 15: én rad per merke (spørsmål 8), uten den grå setningen om prikkene (spørsmål 9); steg 22 nevner overskriften (spørsmål 7) |
| `src/hjelpetekster.py`, `docs/hjelp.md` | Navnene, merkene og Børsometerets overskrift (spørsmål 14) |
| `src/demo.py` | Bare etter ja på spørsmål 2 |
| PRD, `designregler.md`, `docs/skjermene.md`, `docs/ux-logg.md` | Se AK21–AK24 |
| `tests/test_docker.py` | Avtrykkene regnes på nytt (AK25) |

### Akseptkriteriene

Hvert kriterium har en test som feiler før byggingen, i demoen og i den ekte
versjonen der det gjelder (en testbase under `tmp_path`, regel 22). Der et
spørsmål står åpent, gjelder forslaget når gruppen har sagt ja. Teksten i «…» er
gruppens der kilden er nevnt, ellers et forslag.

**A. Kursgrafen (steg 6 kl. 11:44 og steg 4 kl. 19:10)**

- **AK1 Båndet er tydeligere.** Fyllet er sterkere enn `fill-opacity: 0.08`
  (`stil.css` 1288) og fortsatt lyst (forslag 0,16, spørsmål 10). Ruta i
  omvisningen og ruta ved B-raden bruker samme verdi fra ett token.
- **AK2 T ved snittet.** Et lite grått merke T uten tall står foran
  «{ma_vindu}-dagers snitt (Trend)», med 50 fra `parametre.ma_vindu`. «(sjekk 1)»
  står ikke lenger i navnet.
- **AK3 B under kursen.** Under «Kurs (justert for utbytte)» står en ny linje med
  grått merke B, en liten rute i båndets farge og «Lyst bånd: vanlig sving
  (Bevegelse)», bare når grafen har båndet (spørsmål 3 om plassen).
- **AK4 I og «Vanlig volum».** Ved den gule streken i volumet står grått merke I og
  «Grense (Interesse)», og ved den mørke streken «Vanlig volum», bare når
  strekene finnes (median 0 og for få dager gir ingen strek, FR-202).
- **AK5 Merkene er grå.** T, B og I i grafen har samme grå stil som `brikke graa`
  i omvisningen, aldri `--opp` eller `--ned`, og ingen tall.
- **AK6 Den smale grafen** har de samme navnene og merkene i forklaringen under
  datoene, én linje per navn, og høyden følger med, så ingen linje i
  forklaringen havner utenfor SVG-en.
- **AK7 Ingenting står oppå noe annet.** Målt i Edge uten hode ved 1280 og 390 px:
  ingen av navnene eller merkene overlapper hverandre, og alle står innenfor
  SVG-en.
- **AK8 Teksten under grafen og etiketten** bruker de samme navnene som grafen
  (spørsmål 11).
- **AK9 Justeringsdagene** følger svaret på spørsmål 1. Med forslaget: streken
  nederst står som i dag, ordet «utbytte» står fortsatt ikke ved merket, og de tre
  testene i `test_justeringsdager_2_6_8_14.py` står.
- **AK10 Demoen har en justeringsdag** bare etter ja på spørsmål 2.

**B. Graftittelen (gruppe B i sjekken 08.12, svaret kl. 17:44)**

- **AK11 Tittelen** er «Kursutvikling, <periode> fram til <ukedag dato>» ved alle
  knappene i periodevalget og med «Vis dagen» (spørsmål 4). Med kort serie står
  «Kursutvikling fra … til …» som i dag.
- **AK12 Dagslinja** står ved alle periodevalgene, slik svaret på spørsmål 4 sier.
- **AK13 Funnet i ux-loggen.** `docs/ux-logg.md` får U157 om graftittelen, med
  kilden (sjekken 08.12, gruppe B) og at det er bygget i 8.39.

**C. Omvisningen, steg 15 (steg 4 kl. 19:10)**

- **AK14 Én rad per merke, tegnet som i grafen.** Steg 15 har rader for kursen,
  hovedindeksen, T med snittet, B med båndet, I med den gule streken, den mørke
  streken, prikken for positiv, firkanten for negativ, ruta for blandet, den gule
  ringen og streken nederst, i den rekkefølgen. Hvert merke har samme farge,
  form og strek som i grafen, fra de samme tokenene i `stil.css`. Teksten i hver
  rad er svaret på spørsmål 8, og raden for justeringsdagen svaret på spørsmål 1.
- **AK15 Den lange grå setningen om prikkene er borte**, i begge versjonene
  (spørsmål 9 om setningen om musa).

**D. Børsometeret (svaret 07.12 kl. 00:50)**

- **AK16 Overskriften sier noe.** `h1.overskrift` er en fast setning laget av
  appen fra snittet per bransje, for eksempel «Sjømat steg mest, energi falt mest
  fredag», og «… i perioden» ved en periode. Bare bransjer med minst to aksjer
  med endring telles, med `MINST_I_BRANSJEN` fra `dagene.py`. Er alle opp eller
  alle ned, sier den det. Setningene og kanttilfellene er spørsmål 5 og 18.
- **AK17 Uten KI.** Overskriften lages av en ren funksjon i `boersometer.py`, som
  ikke importerer noe fra KI-laget, og den er lik med KI av og på.
- **AK18 Linja under** er «<x> aksjer i <y> bransjer», med x fra `maalte_aksjer`,
  samme funksjon som oversikten (spørsmål 12 om y). I demoen: «18 aksjer i 9
  bransjer», uten forklaringslinje.
- **AK19 Forklaringslinja** står bare når x er færre enn aksjene appen følger, med
  grunnene fra samme funksjon som oversikten (spørsmål 6). Ingen linje med «Vis
  dagen», som på oversikten.
  *Rettet 2026-12-11 (gruppens svar kl. 12:15, T5):* med «Vis dagen» står
  grunnene for dagen fra samme funksjon, uten venter-tallet, for eksempel «1
  har ikke tall mandag: 1 mangler kurs.».
- **AK20 Omvisningen, steg 22,** nevner overskriften (spørsmål 7).

**E. Dokumentene**

- **AK21 PRD-en.** FR-202 har navnene i grafen: «50-dagers snitt (Trend)», B-raden
  og de to navnene i volumet. FR-206 sier at retningen har både form og farge:
  rund grønn for positiv, rød firkant for negativ og lilla rute for blandet, og
  gul ring ved 3 av 3. FR-407 følger svaret på spørsmål 1. Teksten rettes der den
  står, med en datert linje i `prd-endringslogg.md` under «Endringer etter
  12.11» med den gamle teksten (regel 19).
- **AK22 Hjelpen.** `docs/hjelp.md` («Hva er prikkene på kurslinja?», «Hva er en
  justeringsdag?», «Hva er båndet og søylene i kursgrafen?», «Hva viser
  børsometeret?» og avsnittet om kursgrafen i «Hva gjør knappene over
  hovedindeksen?») og `hjelpetekster.py` sier det samme som sidene (spørsmål 14).
- **AK23 `docs/skjermene.md`** får «8.39 Kursgrafen, graftittelen og
  Børsometeret» med «Ingen ny skjerm ennå» og lenke hit, som 8.38. Teksten under
  8.14 rettes hvis demoen får en justeringsdag (spørsmål 2).
- **AK24 `designregler.md`** får en datert linje under «U ved kursen» i §4 (140)
  etter svaret på spørsmål 16, og §5 nevner de grå merkene i grafen.
- **AK25 Avtrykkene** i `tests/test_docker.py` regnes på nytt i samme commit som
  endringen, uten nye bilder: `AVTRYKK_BAK_AKSJESIDEN` (2084), alle i
  `AVTRYKK_BAK_DE_NYE_BILDENE` (2567–2588), fordi hver `FILENE_BAK_*` bygger på
  `FILENE_BAK_AKSJESIDEN` (1520–1577) med `app.py`, `graf.py`, `perioder.py`,
  `hjelpetekster.py`, `omvisning.py`, `markedsoversikt.py`, `dagene.py` og
  `aksje.html`, og `boersometer.py` og `boersometer.html` for bildene av
  Børsometeret (2106); og `AVTRYKK_BAK_BILDET` (1500), fordi `MALENE_BAK_BILDET`
  (1008–1044) har `omvisning.py`, `hjelpetekster.py` og `markedsoversikt.py`.
  `demo.py` er med i begge lister, så et ja på spørsmål 2 endrer dem også.
  Bildene i `docs/appen/` tas samlet senere, som før.

## Testene

Tre nye testfiler, hver test med en docstring som begynner «Ville feilet hvis
…». Testene bruker demoen og en testbase under `tmp_path` (regel 22) og gjør
ingen nettkall (AD-8). Nettlesertestene bruker Edge eller Chrome uten hode, som
`tests/test_hjelpefeltet.py`. Testene skrives og kjøres før byggingen, og
antallet som feilet, føres under «Det som ble gjort».

| AK | Testfil | Feiler før byggingen fordi | Demo | Ekte |
|---|---|---|---|---|
| 1 | `test_kursgrafen_8_39.py` | `fill-opacity` er 0,08, og omvisningens rute er 12 % (ulike verdier) | stilarket | – |
| 2 | `test_kursgrafen_8_39.py` | navnet er «50-dagers snitt (sjekk 1)», og det finnes ingen T i SVG-en; testen bytter `ma_vindu` og ser tallet følge | `/aksje/BRFE` | testbase |
| 3, 4 | `test_kursgrafen_8_39.py` | ingen B-rad, ingen «Grense (Interesse)» og ingen «Vanlig volum»; testbase med median 0 viser at «Vanlig volum» faller bort med streken | `/aksje/BRFE` | testbase |
| 5 | `test_kursgrafen_8_39.py` | merkene finnes ikke; testen krever klassen for grå og ingen tall | `/aksje/BRFE` | testbase |
| 6 | `test_kursgrafen_8_39.py` og `tests/test_graf.py` | forklaringen har bare tre linjer (`graf.py` 644) | `graf_smal` | testbase |
| 7 | `test_kursgrafen_8_39_nettleser.py` | rektanglene til navnene finnes ikke ennå; etter byggingen fanger den et navn som går ut over SVG-en eller ligger oppå et annet | 1280 og 390 px | – |
| 8 | `test_kursgrafen_8_39.py` | etiketten sier «(sjekk 1)» (`aksje.html` 208) | ja | testbase |
| 9 | `tests/test_justeringsdager_2_6_8_14.py` (står) og storyfila | med forslaget: feiler ikke, fordi ingenting endres; storyfila krever at raden i steg 15 ikke sier «utbytte» | ja | testbase med en justeringsdag |
| 10 | `test_kursgrafen_8_39.py` | `justeringsdager()` er tom for hver aksje i demoen | ja | – |
| 11 | `test_kursgrafen_8_39.py`, og `tests/test_app.py` 3611, 3667, 3821–3824 endres | «Kursutvikling, 1 uke» uten dag | alle knappene | testbase |
| 12 | `test_kursgrafen_8_39.py` | dagslinja står bare ved den første knappen (`app.py` 1833) | alle knappene | testbase |
| 13 | `tests/dokumenttestene.py` eller storyfila | U157 finnes ikke | – | – |
| 14 | `test_kursgrafen_8_39.py` og `tests/test_omvisningen_8_37c.py` (`ORDRETT[15]`, 258–264) | steg 15 har fem rader; testen sammenligner klassen og fargen i hver rad med elementet i grafen | `omvisningen(demo=True, side="aksje")` | `demo=False` |
| 15 | `tests/test_omvisningen_8_37c.py` 262–264 og `…_svarene.py` 97 | setningen står | ja | ja |
| 16 | `test_boersometeret_8_39.py` | h1 er «Børsometer»; testbaser med blandet, alle opp, alle ned, bare én aksje per bransje, og en periode | `/boersometer` | testbaser |
| 17 | `test_boersometeret_8_39.py` | funksjonen finnes ikke; testen ser at modulen ikke importerer KI-laget, og at h1 er lik med KI av og på | ja | testbase |
| 18 | `test_boersometeret_8_39.py`, og `tests/test_boersometer.py` 408–411, 714 og 795 sjekkes | x er `len(ruter)` og teller en aksje uten kurs (`app.py` 1176) | «18 aksjer i 9 bransjer» | testbase med en aksje uten kurs |
| 19 | `test_boersometeret_8_39.py` | ingen forklaringslinje på Børsometer | ingen linje | testbase med én som venter og én som mangler kurs |
| 20 | `tests/test_omvisningen_8_37c.py` 306 og `…_svarene.py` 212 | steget sier ikke «overskriften» | ja | ja |
| 21 | `tests/dokumenttestene.py` | FR-202 sier «(sjekk 1)», FR-206 sier ikke farge | – | – |
| 22 | `tests/test_hjelpetekster.py` 426 og 648–653, og storyfila | hjelpen sier «(sjekk 1)» og nevner ikke T, B og I eller overskriften | ja | testbase |
| 23, 24 | `tests/dokumenttestene.py` | avsnittet for 8.39 og linjene finnes ikke | – | – |
| 25 | `tests/test_docker.py` | avtrykkene er de gamle så snart en fil i listene er endret | – | – |

### Eldre tester som må endres

Talt med søk, ikke lest én for én:

- `tests/test_omvisningen_8_37c.py` 258–264 (steg 15) og 306 (steg 22);
  `tests/test_omvisningen_8_37c_svarene.py` 97 (G7) og 212 (G16), med en
  «Lagt til»-linje om svaret.
- `tests/test_hjelpetekster.py` 426 (tittelen) og 648–653 («(sjekk 1)»).
- `tests/test_app.py` 3611, 3667, 3821 og 3824, og `tests/test_funnene_8_2b.py`
  288 (tittelen).
- `tests/test_graf.py` 423 (bredden på navnet i den smale grafen).
- `tests/test_boersometer.py` 408–411, 714 og 795, og
  `tests/test_aksjer_som_venter_8_34.py` der `maalte_aksjer` endres.
- `tests/test_signaldager.py` 83 og `tests/test_justeringsdager_2_6_8_14.py`
  196, hvis teksten under grafen endres (spørsmål 11).
- `tests/test_aksjesiden_8_20a.py` 281 («Kurs (justert for utbytte)») står.
- `tests/test_docker.py`, avtrykkene (AK25).

## Det som ikke gjøres

- Spørsmål 43 i 8.38 («I demoen er noen av tekstene skrevet for hånd, og merket
  slik.») tas i 8.42 (beskjeden kl. 19:10, steg 3).
- «Eksempeltall» i `docs/skjermene.md` rettes når bildene tas på nytt (samme
  steg 3).
- Bildene i `docs/appen/` tas ikke på nytt.
- Ingen API-kall og ingen modell (regel 6). `/api/div` brukes ikke uten et
  eget ja (spørsmål 1).
- Ingen migrasjon, så lenge svaret på spørsmål 1 ikke krever en.
- Signalet, sjekkene og grensene endres ikke. Grafen regner ingenting nytt.
- Den ekte versjonen, kveldsjobben, `data/`, `.env` og `_privat/` røres ikke.

## Spørsmål til gruppen

Hvert spørsmål har en grad, et forslag og et alternativ. Middels og høyt står
åpne til gruppen har svart (regel 25). De lave bygges med forslaget etter den
stående regelen 08.12 kl. 21:43. Der det var usikkert om et spørsmål var lavt,
står det som middels.

1. **U for utbytte: appen kan ikke se forskjell på utbytte og splitt (høy; AK9,
   AK14, AK21).** Steg 4 sier «Justeringsdager får bokstaven U i grafen når det
   er utbytte; er noen splitt eller annet, legg fram forslag. Raden: «U utbytte:
   kursen er justert den dagen».» Appen ser bare at kursen ble regnet om, ikke
   hvorfor (se «Justeringsdagene», punkt 1–5), og FR-407 og tre tester sier at
   ordet «utbytte» ikke står ved merket. En U ved hver justeringsdag ville sagt
   noe appen ikke vet. *Forslag (A):* ingen U nå. Streken nederst står som i dag,
   og raden i steg 15 er streken med «justeringsdag: kursen er justert den dagen».
   U for utbytte føres i `docs/ux-logg.md` som videre arbeid, sammen med
   svaret 13.10 på spørsmål 6 og story 2.15, som aldri ble bygget. *Alternativ
   (C):* bygg 2.15 nå: les vilkårene for `/api/div` først, hent utbyttet en dag
   uten henting (om lag ett kall per aksje, 18 med full liste, etter svaret 13.10
   på spørsmål 21), lagre det i en ny tabell med migrasjon, og sett U når
   utbyttedatoen er justeringsdagen; ellers streken uten bokstav. Det er
   migrasjon, kall og vilkår fire dager før 14.12. *Alternativ (B):* gjett av
   kursserien: et lite fall i forholdet mellom de to kursene gir U, et stort
   (som 1:2) ingen bokstav. Ikke målt på våre data, og kan kalle en emisjon et
   utbytte. *Alternativ (D):* bruk `eksdato`-tabellen: den har bare den kommende
   datoen per aksje, ingen historikk, og webserveren leser den ikke. B og D
   anbefales ikke.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «8.39 bygges uten U.
   Streken står, og raden i steg 15 blir «justeringsdag: kursen er justert den
   dagen». FR-407 og testene står.» Undersøkelsen av U for utbytte (steg 3 i
   samme instruksjon) er ikke en del av 8.39.
2. **Demoen har ingen justeringsdag (middels; AK10, AK14, AK23).** `demo.py` 314
   og 334 setter `justert_slutt=slutt`, så streken, raden i steg 15 og «Hva er en
   justeringsdag?» kan ikke sees i demoen. *Forslag:* én oppdiktet justeringsdag
   for én aksje i demoen, laget ved å sette **sluttkursen** dagene før høyere
   enn den justerte kursen. Den justerte kursen, som signalet, grafen og
   endringen bruker, endres ikke, så vurderingene og eksempeltekstene står. Det
   som endres, er sluttkursen de eldre dagene og merket «justeringsdag» den dagen.
   Raden i steg 15 står da i begge versjonene, med `krever` på streken.
   *Alternativ:* demoen står uten, og raden har `krever`, så den bare står når
   grafen har en strek, altså ikke i demoen.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «én oppdiktet
   justeringsdag for én demoaksje, som foreslått.»
3. **Navnet «Lyst bånd: vanlig sving (Bevegelse)» får ikke plass (middels; AK3,
   AK7).** Feltet til høyre er 170 px (`graf.py` 49), laget for «50-dagers snitt
   (sjekk 1)». Navnet med merket B og ruta er om lag 35 tegn, med
   `TEGNBREDDE = 7` anslått om lag 245 px, pluss merket. *Forslag:* gruppens ord
   på to linjer i feltet: «Lyst bånd: vanlig sving» og under «(Bevegelse)»,
   målt i nettleseren (AK7). *Alternativ:* feltet gjøres bredere, så grafen blir
   om lag 90 px smalere ved 720 px; eller B-raden står under grafen i stedet for
   ved navnene.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «som foreslått.
   Tekstene vises gruppen før flettingen.»
4. **Graftittelen og «dagslinja» (middels; AK11, AK12).** Den fulle teksten for
   vedtaket om graftittelen står ikke i dagsfilene (sjekken 08.12 kl. 16:56:
   ordene fra gruppe A–F er ikke limt inn), bare linja «B (graftittelen):
   «Kursutvikling, <periode> fram til <dag>» og dagslinja på alle periodevalg på
   aksjesiden.» «Dagslinja» kan være datoen under tittelen (`span.grafdato`) eller
   linja over grafen med endringen og signalet (`p.dagen`); begge står i dag bare
   ved den første knappen. *Forslag:* tittelen «Kursutvikling, 3 måneder fram
   til fredag 09.10» på én linje ved alle knappene, og `p.dagen` med siste
   børsdag ved alle knappene unntatt «Vis dagen», der kortene øverst alt har
   dagen. *Alternativ:* bare tittelen, og `p.dagen` som i dag.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «som foreslått.
   Tekstene vises gruppen før flettingen.»
5. **Setningene i overskriften på Børsometeret (middels; AK16).** Svaret kl. 00:50
   gir eksempelet, men ikke alle setningene. *Forslag:*
   «Sjømat steg mest, energi falt mest fredag»; «Alle bransjene steg fredag,
   sjømat mest»; «Alle bransjene falt fredag, energi mest»; ved en periode «i
   perioden» i stedet for ukedagen. Første ord med stor bokstav, bransjenavnet
   ellers med liten. «Alle bransjene» gjelder bransjene som telles (minst to
   aksjer med endring), som i KI-teksten. Ingen bransje med to aksjer: «Børsometer»
   som i dag. *Alternativ:* «Alle bransjene med minst to aksjer steg …», som
   sier regelen rett ut, men er lengre.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «som foreslått.
   Tekstene vises gruppen før flettingen.»
   *Svar 11.12 kl. 12:15 (T4):* «Alle bransjene med minst to aksjer steg ...»
   (og «falt»), altså alternativet for disse to setningene.
6. **Forklaringslinja på Børsometeret sier «Tabellen har N aksjer» (middels;
   AK19).** Svaret sier «samme forklaring som på oversikten», men tabellen på
   Børsometeret har ikke aksjene som venter, så «Tabellen har 16 aksjer.» stemmer
   ikke der når én venter. *Forslag:* samme funksjon gir grunnene, og
   Børsometeret viser bare andre setning: «2 har ikke tall fredag: 1 venter på
   henting, 1 mangler kurs.» *Alternativ:* hele linja som på oversikten, med
   «Tabellen har …».
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «som foreslått.
   Tekstene vises gruppen før flettingen.»
7. **Steg 22: to svar som møtes (middels; AK20).** Svaret 07.12 kl. 00:50 sier at
   steget nevner overskriften: «Overskriften sier hvilke bransjer som steg og
   falt mest.» Svaret 09.12 kl. 01:35 på G16 byttet «Det står i overskriften» med
   «Det står over hver bransje.», fordi overskriften ikke sa det da, og en test
   krever at ordet «overskriften» ikke står i steget. *Forslag:* «Hele lista på
   ett blikk. Overskriften sier hvilke bransjer som steg og falt mest. Snittet
   for hver bransje står over den.», og testen fra G16 endres med en
   «Lagt til»-linje. *Alternativ:* bare gruppens setning i stedet for de to siste.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «som foreslått.
   Tekstene vises gruppen før flettingen.»
8. **Tekstene i de nye radene i steg 15 (middels; AK14).** Bare raden for U er gitt.
   *Forslag*, i rekkefølgen i AK14, med tallene fra parametrene: [mørk strek]
   «Vanlig volum: medianen de 20 børsdagene før»; [grønn rund prikk] «positiv: en
   dag som skilte seg ut, 2 eller 3 av 3»; [rød firkant] «negativ»; [lilla rute]
   «blandet»; [gul ring] «3 av 3: alle tre slo ut» (unntaket i `designregler.md`
   117); [strek nederst] etter spørsmål 1. Kursen, hovedindeksen, T, B og I står
   som i dag. Tekstene vises gruppen før flettingen. *Alternativ:* gruppen gir
   tekstene.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «radene som foreslått,
   men uten «median»: «Mørk strek: vanlig volum de 20 børsdagene før» (ordlista
   i 8.42 tar bort «median»).»
9. **Setningen om musa (lav; AK15).** Den grå setningen har to setninger.
   *Forslag:* «Prikkene på kurslinja er …» tas bort, og «Før musa over grafen for
   å se tallene hver dag.» (svaret på G7) står som grå linje. *Alternativ:* begge
   tas bort.
   *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
10. **Hvor sterkt båndet blir (lav; AK1).** *Forslag:* `fill-opacity` 0,16 av
    `--kurs`, i ett token som også ruta i steg 15 og ved B-raden bruker, så de er
    like. *Alternativ:* 0,12, som ruta i omvisningen har i dag.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
11. **«(sjekk 1)» i etiketten og teksten under grafen (lav; AK8).** *Forslag:*
    etiketten for skjermleseren følger navnet («50-dagers snitt (Trend)»), og den
    korte linja under grafen sier «Båndet og søylene viser Bevegelse og
    Interesse» i stedet for «sjekk 2 og 3». «Mer om grafen» står, med navnene i
    parentes der sjekken nevnes. *Alternativ:* bare etiketten.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
12. **Hva x og y teller på Børsometeret (lav; AK18).** *Forslag:* x er de målte
    aksjene (`maalte_aksjer`), og y bransjene med minst én målt aksje, så x og y
    gjelder samme aksjer, og forklaringslinja sier resten. Med «Vis dagen» står
    ingen forklaringslinje, som på oversikten. *Alternativ:* y er alle bransjene i
    kartet.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
    *Svar 11.12 kl. 12:15 (T5):* med «Vis dagen» viser Børsometer grunnene
    for dagen fra samme funksjon, uten venter-tallet, fordi kartet der er
    lista i dag og ikke lista den dagen. Oversikten står som før.
13. **Boksen i steg 15 ved 390 px (lav; AK14).** Steget får elleve rader, og boksen
    vokser oppover. Det er ikke målt om ringen rundt figuren da havner under
    boksen. *Forslag:* målt i byggingen; havner ringen under boksen, legges det
    fram som et nytt spørsmål før noe annet endres.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
    *Svar 11.12 kl. 12:15 (T1):* tallene legges fram som spørsmål 20 med de to
    rettingene, og flettingen venter på svaret.
14. **Hjelpen (lav; AK22).** *Forslag:* `docs/hjelp.md` følger navnene, merkene og
    overskriften der teksten står; hjelpen bak «?» ved grafen får én setning om de
    grå merkene T, B og I innenfor grensen på 60 ord, og hjelpen bak «?» på
    Børsometeret én setning om overskriften. *Alternativ:* bare `docs/hjelp.md`.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
15. **Hvem som skrev tekstene i steg 15 (lav).** `spec-8-37c-omvisningen.md` 209
    har dem som gruppens tekst fra del 4, og `spec-8-38-de-smaa-tekstene.md`
    1611–1617 som byggeagentens egne. *Forslag:* del 4 er kilden, så radene som
    står, er gruppens; en Rettet-linje i spesifikasjonen for 8.38 når 8.39 føres.
    *Alternativ:* la spriket stå.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
16. **«U ved kursen» i `designregler.md` §4 (lav; AK24).** Linja 140 sier at U er
    utbytte, mens FR-407 sier at appen ikke sier utbytte. *Forslag:* en datert
    linje under: merket heter «justeringsdag», og U for utbytte venter på data
    fra kilden (spørsmål 1). *Alternativ:* etter svaret på spørsmål 1, hvis det
    blir C.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
17. **Én PR (lav).** *Forslag:* én PR, fordi storyen er én gjennomgang og én
    føring (svaret 08.12 kl. 21:43). Blir den for stor til én gjennomgang, deles
    den i kursgrafen med omvisningen og Børsometeret med tittelen, og det sies fra.
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»
18. **Kanttilfellene i overskriften (lav; AK16).** *Forslag:* to bransjer med likt
    snitt slik det vises: begge nevnes («Sjømat og kraft steg mest …»); bare én
    bransje telles: «Sjømat steg fredag» eller «… falt …»; et snitt på 0,00 %
    slik det vises, regnes verken som opp eller ned, og ingen opp gir bare
    «Energi falt mest fredag». Rekkefølgen regnes på snittet med full presisjon,
    og «steg» og «falt» etter tallet slik det vises (regel 21).
    *Svar 10.12 kl. 20:00 (gruppen, rådet anbefalte det):* «Spørsmål 9-18 som foreslått.»

### Nye spørsmål fra byggingen 10.12

Funnet under byggingen. Middels og høyt står åpne til gruppen har svart (regel
25), og det som ville endret gruppens ord utover svarene, er ikke bygget.

19. **Graftittelen på én linje mot U147 (middels; AK11).** Forslaget i spørsmål
    4, som gruppen sa ja til, sier «Kursutvikling, 3 måneder fram til fredag
    09.10» *på én linje*. I 8.38 ble datoen satt på en egen linje
    (`span.grafdato`, `display: block`, `stil.css`) for U147 i brukertest 2:
    testpersonen fant teksten med «6 mnd» og dato forvirrende, og forslaget i
    ux-loggen var «del perioden og datoen i to linjer eller kort den ned»
    (`docs/ux-logg.md`, U147; `spec-8-38-de-smaa-tekstene.md`, spørsmål 27 og
    «Særskilt»). Spesifikasjonen for 8.39 nevnte ikke U147, så svaret 10.12 kl.
    20:00 tok ikke stilling til den. *Bygget:* «fram til» og dagen ved alle
    knappene, med datoen på egen linje som etter U147. Det er ingen endring i
    stilarket for `.grafdato`. *Forslag:* slik det er bygget, to linjer.
    *Alternativ:* én linje, som svaret på spørsmål 4 sa; da endres bare
    `.grafdato` til `display: inline` og testene for tittelen, og U147 får en
    linje i ux-loggen om at gruppen valgte én linje.
    *Svar 10.12 kl. 22:35 (gruppen, rådet anbefalte det):* «Graftittelen står
    som bygget: «fram til» med datoen på egen linje, etter U147 fra brukertest
    2. Det lave avviket (setningen om T, B og I bare i docs/hjelp.md) står.»
    (`docs/ai-prompts/2026-12-10.md` 460.) BL2 og BL3 i gjennomgangen 11.12 er
    dermed besvart.

### Nytt spørsmål fra gjennomgangen 11.12

20. **Steg 15 ved 390 px: navnene T, B og I står under boksen (høy; T1, svar
    13).** Målt 11.12 (tabellen under «Spørsmål 13» i «Det som ble gjort»): ved
    390 × 844 er boksen i steg 15 på head 422 px høy, halve vinduet, mot 362,5
    px før 8.39. Ringen rundt `main figure` går 419,2 px under toppen av
    boksen, mot 248,3 før. Kurslinja står over boksen, men seks av de sju
    navnene i forklaringen under den smale grafen, med T, B og I, står helt
    under boksen, og det sjuende 5,1 px. Før 8.39 sto alle tre navnene over
    boksen. Innholdet i boksen er 51 px høyere enn feltet og må rulles.
    De to rettingene fra gjennomgangen:
    - **(a) Ankeret på `main figure svg.graf.smal` på smal skjerm.** Prøvd i den
      midlertidige worktreen på `5a595247`, uten commit: ringen blir 160,1–619,6
      og går 197,6 px under boksen. Siden ruller 21 px lenger, og navnene står
      på 388,1–513,1: «Kurs (justert for utbytte)» står over boksen og «Lyst
      bånd: vanlig sving» nesten (2,0 px under), men «(Bevegelse)», T,
      «Hovedindeksen», I og «Vanlig volum» står fortsatt under boksen.
    - **(b) Boksen øverst i steg 15.** Ikke målt, fordi omvisningen ikke har en
      boks øverst i dag og den måtte bygges i `hjelp.js`. Regnet av tallene
      over: med boksen øverst er det 422 px under den, og `svg.graf.smal` er
      443,5 px høy, så om lag 21 px av SVG-en, nederst i forklaringen, kommer
      under vinduet hvis grafen begynner rett under boksen.
    *Forslag:* (b), fordi (a) målt lar fem av navnene stå under boksen.
    *Alternativ:* (a). Ingen av dem er bygget, og flettingen venter på svaret
    (svaret 11.12 kl. 12:15).
    *Svar 11.12 kl. 13:45 (gruppen, rådet anbefalte det):* «Forslag (b): boksen
    står øverst i steg 15. En nettlesertest måler ved 390 x 844 i demoen
    (/aksje/BRFE) at hele grafen med navnene synes under boksen, og at ingen
    navn står under boksen; mål også ved 1280 og 1920 bredde. Faller noe
    utenfor ved 390, står radene i boksen i to kolonner på smal skjerm, og det
    måles på nytt. Test som feiler først. Legg fram tallene før og etter.»
    (`docs/ai-prompts/2026-12-11.md` 115.)
    *Bygget og målt 11.12:* `test_grafen_og_navnene_synes_i_steg_15` i
    `tests/test_rettingene_8_39_nettleser.py` (`ad7c2927`) krever at boksen i
    steg 15 ikke dekker `main figure svg.graf`, navnene (`text.linjenavn`),
    de grå merkene eller «Volum», eller ringen rundt figuren, at grafen og
    navnene står i vinduet, og ved 390 px at boksen står øverst med grafen
    under. Den feilet ved alle tre størrelsene kl. 13:47, på koden fra før
    (`8034185e` med `origin/main` flettet inn, bare dagsfila). (b) er bygget i
    `52ea4549`: steget har `boks="oeverst"` (`omvisning.py`), boksen får
    klassen `oeverst` (`hjelp.js`, `stil.css`), og siden rulles så ringen
    begynner 8 px under boksen. Ingen tekst er endret. Etter (b) står testen
    ved 1920 × 1080 og feiler ved 390 × 844 og 1280 × 800, fordi grafen går
    under vinduet. Radene i to kolonner på smal skjerm er prøvd og målt uten
    commit, og hjalp ikke. Se spørsmål 21. De berørte testfilene, med alle
    nettlesertestene for omvisningen, `test_docker.py` og `test_ruff.py`, ble
    kjørt kl. 14:02–14:16: 675 passerte, 8 ble hoppet over og 3 feilet, den nye
    testen ved 390 og 1280 og `test_ruff.py` på den midlertidige målefila, som
    er slettet etterpå.

    Målt i Edge uten hode på `/aksje/BRFE` i demoen, med omvisningen på steg
    15 og `_kjoer` og `_foer` som 12:16, kl. 13:47 (før), 13:49 (b) og 13:50
    (to kolonner). Tallene er px fra toppen av vinduet etter rullingen,
    avrundet til én desimal. «Dekket» er at boksen ligger over. Navnene er de
    sju navnene, de grå merkene T, B og I og «Volum», 11 i alt.

    | 390 × 844 | Før | (b), boksen øverst | (b) og to kolonner |
    |---|---|---|---|
    | Boksen, topp–bunn | 422,0–844,0 (422,0 høy) | 0,0–422,0 (422,0 høy, halve vinduet) | 0,0–422,0 (422,0 høy) |
    | Innholdet i boksen | 355 i et felt på 304 | 355 i et felt på 304 | 367 i et felt på 304; radene for T, B og I er 97 høye, mot 42 |
    | Ringen rundt `main figure`, topp–bunn | 160,1–841,2, dekket | 430,1–1111,2, 8,1 under boksen, ikke dekket | som (b) |
    | `svg.graf.smal`, topp–bunn | 189,1–632,6, dekket fra 422,0 | 459,1–902,6, 58,6 under vinduet | som (b) |
    | Kurslinja | 224,4–376,8, over boksen | 494,4–646,8, i vinduet | som (b) |
    | Navnene | 409,1–558,6, alle 11 dekket | 679,1–828,6, ingen dekket, alle i vinduet | som (b) |
    | Volumsøylene begynner | 563,5, dekket | 833,5; vinduet slutter ved 844,0 | som (b) |

    | 1280 × 800 | Før | (b), boksen øverst |
    |---|---|---|
    | Boksen, topp–bunn | 311,3–784,0 (472,7 høy), x 804–1264 | 16,0–488,7 (472,7 høy), x 804–1264 |
    | Innholdet i boksen | 355 i et felt på 355 | 355 i et felt på 355 |
    | Ringen rundt `main figure`, topp–bunn | 159,8–777,0, dekket | 496,8–1114,0, ikke dekket |
    | `svg.graf`, topp–bunn | 188,8–648,4, x 159–1121, dekket | 525,8–985,4, 185,4 under vinduet |
    | Kurslinja | 234,1–492,3 | 571,1–829,3, 29,3 under vinduet |
    | Navnene | 300,0–640,5, 10 av 11 dekket (alle utenom «Volum») | 637,0–977,5, ingen dekket; «Volum», I, «Grense (Interesse)» og «Vanlig volum» under vinduet |
    | Volumsøylene begynner | 565,5 | 902,5, under vinduet |

    | 1920 × 1080 | Før | (b), boksen øverst |
    |---|---|---|
    | Boksen, topp–bunn | 591,3–1064,0 (472,7 høy), x 1444–1904 | 16,0–488,7 (472,7 høy), x 1444–1904 |
    | Ringen rundt `main figure`, topp–bunn | 159,8–777,0, x 448–1472: 28 px inn under boksen | 496,8–1114,0, ikke dekket |
    | `svg.graf`, topp–bunn | 188,8–648,4, x 479–1441, ikke dekket | 525,8–985,4, ikke dekket, i vinduet |
    | Kurslinja | 234,1–492,3 | 571,1–829,3 |
    | Navnene | 300,0–640,5, ingen dekket | 637,0–977,5, ingen dekket, alle i vinduet |
    | Volumsøylene begynner | 565,5 | 902,5 |

    Testen før: feilet ved 390 og 1280 fordi boksen dekket grafen, og ved 1920
    fordi den dekket ringen. Etter (b): står ved 1920, feiler ved 390 og 1280
    («grafen utenfor vinduet»). To kolonner endrer ikke tallene ved 1280 og
    1920, fordi regelen bare gjelder under 640 px.

    Med boksen øverst står «Neste» nederst i boksen i steg 15, ikke nede til
    høyre som i de andre stegene. De tre eldre testene for plassen til
    knappene og boksen ved 390 px i `test_omvisningen_8_37c_nettleser.py` har
    steg 15 som unntak (`OEVERST`), med en linje om hvorfor.

### Nytt spørsmål fra byggingen 11.12

21. **Steg 15: grafen får ikke plass under boksen ved 390 × 844 og 1280 × 800
    (høy; følger av svaret på spørsmål 20, regel 25).** Målt (tabellene under
    spørsmål 20): med (b) dekker boksen ingenting, men grafen går 58,6 px under
    vinduet ved 390 og 185,4 px ved 1280 × 800. Ved 390 står kurslinja og alle
    navnene i vinduet, men volumsøylene med den gule og den mørke streken
    begynner 10,5 px over bunnen av vinduet. Ved 1280 står også «Volum», I,
    «Grense (Interesse)» og «Vanlig volum» under vinduet. To kolonner hjelper
    ikke ved 390: boksen er alt så høy den får være (halve vinduet), og i
    kolonner på 170 px blir radene for T, B og I fem linjer høye, så innholdet
    blir 367 px mot 355. Ved 1280 × 800 er boksen 472,7 px og grafen 459,6 px,
    og med plassen mellom dem slutter grafen ved 985,4 i et vindu på 800. To
    kolonner er ikke committet.
    - **(c) Boksen i steg 15 er høyst så høy at grafen får plass under den**,
      og resten av radene rulles i boksen. Regnet av tallene, ikke bygget eller
      målt: ved 390 høyst 363,4 px, med om lag 245 av 355 px synlige i feltet
      (110 rulles, mot 51 nå); ved 1280 × 800 høyst 287,3 px, med om lag 170
      av 355 synlige (185 rulles); ved 1920 som nå.
    - **(d) (b) som bygget.** Testen krever da ved 390 og 1280 bare at boksen
      ikke dekker noe; ved 390 står navnene i vinduet, men ved 1280 × 800 står
      fire navn og søylene under vinduet.
    - **(e) En bredere boks med radene i to kolonner fra 640 px**, bare i steg
      15. Ikke målt; ved 1280 × 800 trengs en boks på høyst 287,3 px.
    *Forslag:* (c), fordi det er det eneste som oppfyller testen ved alle tre
    størrelsene. Prisen er at radene i boksen må rulles, mest ved 1280.
    *Alternativ:* (d). Ingenting av (c) eller (e) er bygget, og flettingen
    venter på svaret.
    *Svar 11.12 kl. 14:25 (gruppen, rådet anbefalte det, ikke et av forslagene
    c–e):* «Bygg oppå den lokale head-en 661480eb, med boksen øverst som i (b):
    - Steg 15a «Linjene i grafen»: kursen, hovedindeksen, T (Trend), B
      (Bevegelse), I (Interesse, gul strek) og «Mørk strek: vanlig volum de 20
      børsdagene før». Ringen rundt hele grafen med volumet.
    - Steg 15b «Merkene på kurslinja»: positiv, negativ, blandet, 3 av 3 og
      justeringsdag (bare når grafen har en strek). Ringen rundt kurslinja. Den
      grå linja om musa står i 15b.
    - Tekstene i radene som vedtatt; bare overskriftene er nye og vises
      gruppen før flettingen.
    Steg 2. Nettlesertesten fra svaret kl. 13:45 gjelder begge stegene, ved 390
    x 844, 1280 x 800 og 1920 x 1080: det steget forklarer, synes helt under
    boksen. Steget etter får nytt nummer, og alle steder som viser til
    stegnummer eller antall steg (omvisningen, tester, docs, ux-logg) følger.
    Legg fram tallene før og etter.» (`docs/ai-prompts/2026-12-11.md` 143–149.)
    *Bygget og målt 11.12:* testene `test_linjene_i_grafen_synes_under_boksen`
    og `test_merkene_paa_kurslinja_synes_under_boksen` i
    `tests/test_rettingene_8_39_nettleser.py` (`8a71926f`) finner stegene på
    overskriften og krever at boksen står øverst, og at det steget forklarer,
    står helt under boksen og i vinduet: i steg 15 grafen med volumet, navnene,
    de grå merkene, «Volum» og ringen, som går rundt hele grafen; i steg 16
    kurslinja, prikkene for dagene, streken for justeringsdagen og ringen
    rundt kurslinja. Alle seks feilet kl. 14:25 på `661480eb` med main
    flettet inn, fordi stegene ikke fantes. Delingen er bygget i `647cf7a3`:
    steg 15 «Linjene i grafen» og steg 16 «Merkene på kurslinja», begge med
    boksen øverst, og stegene etter har ett nummer til (30 i demoen og 29 i
    den ekte versjonen). Ingen tekst i radene er endret.

    Første gang sto testene ved 390 og 1920, men steg 15 feilet ved 1280 ×
    800: boksen var 326,0 px høy (16,0–342,0), og grafen sluttet ved 817,4,
    17,4 under vinduet, fordi radene for T, B og I sto på to linjer. Boksen med
    `oeverst` er derfor høyst 600 px bred fra 640 px, mot 460 i de andre
    stegene, så de tre radene står på én linje (`stil.css`, egne). Da sto alle
    seks.

    De eldre testene med stegnummer følger de nye numrene. Testnavnene og
    docstringene som ikke ble endret, har numrene fra da de ble skrevet, som
    `test_steg_21_rutene` i `test_omvisningen_8_38.py` før. Kjørt 11.12, på
    koden i `647cf7a3`:
    - de berørte testfilene uten nettleser kl. 14:31–15:29, og de som feilet
      på gamle stegnumre, på nytt kl. 15:32 og 15:38. `test_ruff.py` feilet
      én gang med kode 3221225794 (lite minne) og sto ved neste kjøring.
    - alle nettlesertestene for omvisningen kl. 15:39–15:49: 227 passerte og
      8 ble hoppet over.
    - `test_docker.py` og dokumenttestene kl. 15:50–15:52: 332 passerte.

    Målt i Edge uten hode på `/aksje/BRFE` i demoen, som under spørsmål 20,
    kl. 13:49 (før, `661480eb`) og 14:30 (etter). Px fra toppen av vinduet
    etter rullingen, avrundet til én desimal. Navnene er de sju navnene, de
    grå merkene T, B og I og «Volum». Merkene er prikkene for dagene og
    streken for justeringsdagen, 47 på BRFE.

    | 390 × 844 | Før: steg 15, alle radene | Etter: steg 15, linjene | Etter: steg 16, merkene |
    |---|---|---|---|
    | Rader i boksen | 11 | 6 | 5 |
    | Boksen, topp–bunn | 0,0–422,0 (422,0 høy) | 0,0–326,0 (326,0 høy) | 0,0–272,7 (272,7 høy) |
    | Innholdet i boksen | 355 i et felt på 304 | 208 i et felt på 208 | 155 i et felt på 155 |
    | Ringen, topp–bunn | rundt `main figure`, 430,1–1111,2 | rundt grafen, 334,1–793,6 | rundt kurslinja, 280,3–448,8 |
    | `svg.graf.smal`, topp–bunn | 459,1–902,6, 58,6 under vinduet | 342,1–785,6, i vinduet | 253,1–696,6 |
    | Kurslinja | 494,4–646,8 | 377,4–529,8 | 288,4–440,8, under boksen |
    | Navnene | 679,1–828,6, i vinduet | 562,1–711,6, i vinduet | 473,1–622,6 |
    | Merkene på kurslinja | ikke målt | 383,3–538,3 | 294,3–449,3, under boksen |
    | Volumsøylene begynner | 833,5; vinduet slutter ved 844,0 | 716,5, i vinduet | 627,5 |

    | 1280 × 800 | Før: steg 15, alle radene | Etter: steg 15, linjene | Etter: steg 16, merkene |
    |---|---|---|---|
    | Rader i boksen | 11 | 6 | 5 |
    | Boksen, topp–bunn | 16,0–488,7 (472,7 høy), x 804–1264 | 16,0–304,7 (288,7 høy), x 664–1264 | 16,0–288,7 (272,7 høy), x 664–1264 |
    | Innholdet i boksen | 355 i et felt på 355 | 171 i et felt på 171 | 155 i et felt på 155 |
    | Ringen, topp–bunn | rundt `main figure`, 496,8–1114,0 | rundt grafen, 312,8–788,4 | rundt kurslinja, 297,0–571,3 |
    | `svg.graf`, topp–bunn | 525,8–985,4, 185,4 under vinduet | 320,8–780,4, i vinduet | 259,8–719,4 |
    | Kurslinja | 571,1–829,3, 29,3 under vinduet | 366,1–624,3 | 305,1–563,3, under boksen |
    | Navnene | 637,0–977,5; «Volum», I, «Grense (Interesse)» og «Vanlig volum» under vinduet | 432,0–772,5, i vinduet | 371,0–711,5 |
    | Merkene på kurslinja | ikke målt | 377,1–638,8 | 316,1–577,8, under boksen |
    | Volumsøylene begynner | 902,5, under vinduet | 697,5, i vinduet | 636,5 |

    | 1920 × 1080 | Før: steg 15, alle radene | Etter: steg 15, linjene | Etter: steg 16, merkene |
    |---|---|---|---|
    | Boksen, topp–bunn | 16,0–488,7 (472,7 høy), x 1444–1904 | 16,0–304,7 (288,7 høy), x 1304–1904 | 16,0–288,7 (272,7 høy), x 1304–1904 |
    | Ringen, topp–bunn | rundt `main figure`, 496,8–1114,0 | rundt grafen, 312,8–788,4 | rundt kurslinja, 297,0–571,3 |
    | `svg.graf`, topp–bunn | 525,8–985,4, i vinduet | 320,8–780,4, i vinduet | 259,8–719,4 |
    | Kurslinja | 571,1–829,3 | 366,1–624,3 | 305,1–563,3, under boksen |
    | Navnene | 637,0–977,5, i vinduet | 432,0–772,5, i vinduet | 371,0–711,5 |
    | Merkene på kurslinja | ikke målt | 377,1–638,8 | 316,1–577,8, under boksen |

    I steg 16 er bare det steget forklarer, kurslinja med merkene, krevd under
    boksen; toppen av grafen over kurslinja står bak boksen (253,1 ved 390 og
    259,8 ved 1280 og 1920).

### Gjennomgangen 11.12 og gruppens svar

Fire roller leste #214 på `5a595247` 11.12 (BL, ECH, TH og AKF). Like funn er
slått sammen til T1–T7 (høy og middels, regel 25). Svarene er ordrett fra
`docs/ai-prompts/2026-12-11.md` 49 (kl. 11:30) og 73 (kl. 12:15).

*Svar 11.12 kl. 11:30 (gruppen, rådet anbefalte det), retting før fletting:*
«Grense (Interesse)» i kursgrafen får en liten gul strek eller rute foran
ordene, i samme gul som streken i volumet, slik B-raden har en rute i båndets
farge. Teksten står i brunt så den kan leses. Test som feiler først.»

*Svar 11.12 kl. 12:15 (gruppen, rådet anbefalte det):* «8.39 (#214): T1, T2,
T3, T5, T6 og T7 som foreslått, også ja til «Børsometer» ved 0,00 % (T6). T4:
«Alle bransjene med minst to aksjer steg ...» (og «falt»). Bygg T2 sammen med
rettingen av «Grense (Interesse)». T1: legg fram tallene som spørsmål 20 med de
to rettingene; flettingen venter på svaret. Nye eller endrede tekster vises
gruppen før flettingen.»

- **T1 (høy; AKF1, BL4, TH8, ECH3): steg 15 ved 390 px er ikke målt (spørsmål
  13).** *Forslag:* mål toppen av boksen, bunnen av ringen og overlappet ved
  390 × 844 på `043bccee` og på head, og legg tallene fram som et nytt
  spørsmål med to rettinger. *Svar 12:15:* som foreslått; tallene står under
  spørsmål 13 og som spørsmål 20, og ingen av rettingene bygges før gruppen
  har svart. Flettingen venter på svaret.
- **T2 (høy; TH1): B-navnet arver båndets `fill-opacity` 0,16 og `stroke:
  none`.** *Forslag:* en egen klasse for B-navnet (`baandnavn`) med full
  dekning og hvit kant, og en nettlesertest som krever `fillOpacity` 1, hvit
  `stroke` og kontrast på minst 4,5 for hver `text.linjenavn` ved 1280 og 390
  px. *Svar 12:15:* som foreslått, bygget sammen med rettingen kl. 11:30.
- **T3 (høy; TH2): en aksje som venter, er ikke prøvd på Børsometer (AK19).**
  *Forslag:* en testbase med ett ønske om å følge en aksje som venter, og én
  aksje som mangler kurs, og et ønske for en aksje som alt er i lista, som
  ikke telles. *Svar 12:15:* som foreslått.
- **T4 (middels; BL1): «Alle bransjene steg» over en rød rute for en bransje
  med én aksje.** *Svar 12:15:* «Alle bransjene med minst to aksjer steg ...»
  (og «falt»). Det er alternativet i spørsmål 5, og det erstatter forslaget der
  for disse to setningene.
- **T5 (middels; ECH1): Børsometer med «Vis dagen» teller færre aksjer enn
  rutene, uten forklaring.** *Forslag:* med «Vis dagen» viser Børsometer
  grunnene for dagen fra samme funksjon, for eksempel «1 har ikke tall mandag:
  1 mangler kurs.», og venter-tallet regnes ikke med. *Svar 12:15:* som
  foreslått. Det endrer svaret på spørsmål 12 og AK19 for Børsometer; se dem.
- **T6 (middels; ECH2, TH3, BL9): overskriften er «Børsometer» i tilfeller
  som steg 22, hjelpen og FR-106 ikke tar med.** *Forslag:* FR-106 får
  setningen «Telles ingen bransje, eller står alle som telles på 0,00 %, står
  «Børsometer».»; midtsetningen i steg 22 står bare når overskriften er en
  setning (`avsnitt_som_krever`, h1 med egen klasse); hjelpen bak «?» får «når
  den har en» innenfor 60 ord; `docs/hjelp.md` tar med 0,00 %; en test der
  alle bransjene som telles, står på 0,00 %. *Svar 12:15:* som foreslått, og ja
  til «Børsometer» ved 0,00 %.
- **T7 (middels; TH4–TH7): fire testhull.** *Forslag:* fargen i steg 15 mot
  grafen med `getComputedStyle`, plassen til volumnavnene, kursnavnet på tre
  linjer, og 11 px ved 690 px. *Svar 12:15:* som foreslått.
- **De lave** bygges med forslaget i rollefilene etter den stående regelen
  08.12 kl. 21:43, unntatt dem som går mot et svar (se «Til gruppen før
  flettingen»).

## Det som ble gjort

Bygget 10.12 på grenen, med commitene kl. 19:59–20:35 (`git log`), etter at `origin/main`
var hentet inn (`a17602e1`). Commitene, i rekkefølge:

| Commit | Sak |
|---|---|
| `91fac84d` | Svarene 10.12 kl. 20:00 ved hvert spørsmål |
| `32986dee` | Testene, skrevet og kjørt før byggingen |
| `00892a00` | Kursgrafen: navnene, de grå merkene og båndet (AK1–AK8) |
| `a7b8bdcb` | Graftittelen og linja over grafen (AK11, AK12) |
| `e4b4c5ea` | Omvisningen, steg 15 og 22 (AK14, AK15, AK20) |
| `8eb4e19f` | Justeringsdagen i demoen (AK9, AK10) |
| `d05976b2` | Børsometer (AK16–AK19) |
| `0d10c33e` | Dokumentene (AK13, AK21–AK24) |

Avtrykkene i `tests/test_docker.py` er regnet ut på nytt i hver commit som
endret en fil bak dem, med en linje «Var xxxxxxxx....» (AK25). Bildene i
`docs/appen/` er ikke tatt på nytt.

**Testene før byggingen.** De tre nye testfilene ble kjørt mot koden fra før
(`32986dee` uten endringer i `src/`) kl. 20:07: **80 feilet og 14 sto.** De 14
er vokterne, merket «Vokter» i docstringen: tittelen ved den første knappen og
med «Vis dagen» (dagen sto der fra før), kort serie, ingen linje over grafen med
«Vis dagen», demoens «18 aksjer i 9 bransjer» uten forklaring, ingen
forklaring med «Vis dagen», og fanen «Børsometer – OSE Signal». Testen
`test_ingen_tall_i_merkene` sto først fordi den bare så etter tall i merker som
ikke fantes; den ble skjerpet til å kreve merkene, og feilet da (2 til, kjørt
før byggingen). Hver test som gjelder begge versjonene, er kjørt i demoen og i en
testbase med demoens kurser uten demomerket (`ekte`). Nettlesertesten (AK7)
feilet fordi merkene og rutene manglet (`merker: 0`).

**Etter byggingen.** De nye testene og de eldre som ble endret, står. Rettet i
testene etter den første kjøringen: raden for justeringsdagen ble delt på
`"<li"`, som også treffer `<line`, så den ble delt på `"<li class="`.

**Eldre tester som er endret**, med en linje om hvorfor: steg 15 og 22 i
`test_omvisningen_8_37c.py` og G16 i `…_svarene.py` (spørsmål 7–9); «(Trend)»
i `test_hjelpetekster.py`, `test_app.py` og `test_graf.py`; tittelen i
`test_hjelpetekster.py`; navnene i `test_funnene_8_2b.py` og
`test_kursgrafen_smal.py`, og høyden på den smale grafen (fire linjer til i
forklaringen); «17 aksjer i 8 bransjer» i `test_boersometer.py`, der basen har
Matfjord Merkevarer uten kurser (AK18); og avtrykkene av demokursene i
`test_demo.py` og `test_demoen_med_18_8_35.py`, som nå regnes uten den
oppdiktede justeringen og derfor er de samme som før.

**Funn underveis, rettet i byggingen (lave):**

- Bokstaven i de grå merkene var 10 px og gjorde teksten i den smale grafen
  ved 390 px mindre enn den minste teksten ellers på siden (11,1 mot 11,5 px,
  `test_kursgrafen_smal.py`). Den er 11 px.
- Hjelpetekstene ble for lange (se «Til gruppen før flettingen»).

**Spørsmål 13 (boksen i steg 15).** Ved 1366 × 768 og 1920 × 1080 står ingen
ring under boksen (`test_omvisningen_8_37c_nettleser.py`, 297 passerte). Ved
390 px er boksen høyst halve vinduet med «Neste» synlig. Ringen rundt hele
figuren er høyere enn plassen over boksen ved 390 px, før og etter, og kan da gå
under boksen nederst etter regelen i testen. Det er ikke målt med tall ved 390
px om ringen går lenger ned enn før.

*Lagt til 2026-12-11 (T1, målt kl. 12:16 og 12:17):* målt i Edge uten hode ved
390 × 844 på `/aksje/BRFE` i demoen, med omvisningen på steg 15, `_kjoer` og
`_foer` fra `tests/test_omvisningen_8_37c_nettleser.py` og et midlertidig
måleskript i to midlertidige worktreer, som er slettet etterpå. Tallene er px
fra toppen av vinduet etter rullingen, avrundet til én desimal.

| | `043bccee` (før 8.39) | `5a595247` (head) |
|---|---|---|
| Rader i steg 15 | 5 | 11 |
| Boksen, topp–bunn | 481,5–844,0 (362,5 høy) | 422,0–844,0 (422,0 høy, halve vinduet) |
| Innholdet i boksen | 244 i et felt på 244, ingen rulling | 355 i et felt på 304, 51 må rulles i boksen |
| Ringen rundt `main figure`, topp–bunn | 160,1–729,9 | 160,1–841,2 |
| Ringen under toppen av boksen | 248,3 | 419,2 |
| `svg.graf.smal`, topp–bunn | 189,1–561,3 | 189,1–632,6 |
| Kurslinja nederst, og plassen til boksen | 376,8, 104,8 over | 376,8, 45,2 over |
| Navnene i forklaringen | 3, 409,1–462,8, alle over boksen | 7, 409,1–534,1: «Kurs (justert for utbytte)» 5,1 under toppen av boksen, de seks andre helt under |
| Volumsøylene begynner | 536,6, under boksen | 607,9, under boksen |

Kurslinja står over boksen begge gangene. Navnene til T, B og I, som steg 15
forklarer, står under boksen på head, og den delen av ringen som er under
boksen, er 170,9 px høyere enn før. Det er spørsmål 20.

**Hele kodesettet** (`uv run pytest -q --no-header -p no:cacheprovider`, uten
`--dokumentene`), på `0d10c33e`: den første kjøringen kl. 20:35 ble stoppet for
lite minne ved 10 %, og ble startet igjen uten å spørre (svaret 14.11 kl. 05:18).
Den andre gikk fra kl. 20:39 til 21:25: **5 feilet, 8229 passerte og 32 ble
hoppet over.** CI på #214 (pytest) fant de samme fem; `docker` og de to
`dobbeltklikk`-jobbene var grønne. De fem, rettet etterpå:

- `test_aksjesiden_8_20a.py`, 60 ord i hvert vindu (to): vinduet ved grafen
  med streken hadde 67 ord. Setningen om T, B og I er tatt ut av hjelpen bak
  «?» og står bare i `docs/hjelp.md` (`cfee6665`). Spørsmål 14 sa «innenfor
  grensen på 60 ord», og det er ikke plass til den der.
- `test_skjermene_9_26.py` (tre): 8.39 sto ikke i `epics.md`, «De 133 andre» i
  `docs/vurderingsmatrise.md` og «175 storyer» fulgte ikke, og 2.6 hadde to
  avsnitt (Rettet-linja). Story 8.39 står nå i `epics.md` og i sprintstatusen
  som `review`, tallene er 176 og 134, og skjermene har ett avsnitt per story
  (`d46764c5`).

Testfilene for de fem og resten som ble berørt, ble kjørt på nytt kl. 21:26–21:38:
1483 passerte, 1 hoppet over.

**Tillegget kl. 21:30** (gruppens svar 10.12 kl. 21:30, `c7ad4965`): U for
utbytte og 2.15 er ført som videre arbeid i 8.39 med én linje i
`docs/ux-logg.md` og én i `prd-endringslogg.md`, med det undersøkelsen
(`1a752995`) fant. Raden i ux-loggen fra 12.10 om 15 og 16 kall har en datert
linje om at den er løst. `prd.md`, FR-407 og testene er ikke endret.

*Merknad 2026-12-11 (AKF10, regel 8):* `c7ad4965` har to saker fra beskjeden
kl. 21:30 (U og 2.15 som videre arbeid, og raden 12.10), og `d46764c5` har 8.39
i `epics.md` og sprintstatusen, tallene i skjermene og vurderingsmatrisen og
avsnittet for 2.6. Historikken skrives ikke om (regel 7). Rettingene under er
delt i én sak per commit.

### Rettingene 11.12 etter gjennomgangen

Bygget 11.12 kl. 12:14–13:10 (`git log`) på grenen, etter at `origin/main`
var hentet inn med merge (`ea4693a8`). Svarene står ved spørsmålene og under
«Gjennomgangen 11.12 og gruppens svar». Commitene, i rekkefølge:

| Commit | Sak |
|---|---|
| `048060dc` | Svarene kl. 22:35, 11:30 og 12:15 ved hvert spørsmål og T1–T7 |
| `95acdede` | `epics.md` og sprintstatusen: spørsmål 19 er besvart, spørsmål 20 venter (AKF2) |
| `22a1a2d3` | T1: steg 15 målt ved 390 px, og spørsmål 20 |
| `75ea338c` | `updated` i `docs/hjelp.md` (AKF5) |
| `a02f0d98` | Testene for rettingene, skrevet og kjørt før rettingene |
| `19d1d2b9` | Gul strek foran «Grense (Interesse)» (svaret kl. 11:30) og `baandnavn` (T2) |
| `c0d3fe6a` | «Alle bransjene med minst to aksjer …» (T4) |
| `ae635d7c` | Grunnene med «Vis dagen» på Børsometer, FR-106 og hjelpen (T5) |
| `c0839f48` | `UTEN_SETNING` og `med_og` (ECH9, BL14) |
| `913e44f4` | Steg 22, h1 med klassen `setning`, hjelpen bak «?», FR-106 og hjelpen ved 0,00 % (T6, BL8, BL9) |
| `a0cb0d10` | Merkebokstaven og datoen i lappen i 12 px (T7, TH7) |
| `80fab71a` | Avstandene i malen fra `graf.py` (ECH8, BL13, TH19, BL12) |
| `e840b480` | «mandag 17.08» i hjelpen (BL11) |
| `dfcc6a78` | `krever` på radene for T, B, I og den mørke streken i steg 15 (ECH5) |
| `3c8b3fb8` | `designregler.md` §4 (AKF7) |
| `67a7a72c` | `docs/ux-logg.md`, U42 delvis løst (AKF8) |
| `67a7db3a` | Tallene i raden for positiv gjennom `tall()` (ECH6, TH16) |
| `3503dbcc` | En demobase uten justeringsdagen er gammel (ECH4) |
| `e271a115` | FR-201 (AKF9) |
| `72f39d85` | Sluttkursen til BRFE før 17.08 i `test_demoen_med_18_8_35.py` (ECH7, TH18) |
| `59e9d35f` | Kommentaren i `perioder.py` og docstringen i `test_boersometer.py` (BL12) |
| `ce291128` | «Ville feilet hvis …» i docstringene (TH20) |
| `90763654` | FR-202 og `docs/hjelp.md` om den gule streken (svaret kl. 11:30) |

Avtrykkene i `tests/test_docker.py` er regnet ut på nytt i hver commit som
endret en fil bak dem, med én linje «Var xxxxxxxx....» per commit. Bildene i
`docs/appen/` er ikke tatt på nytt.

**Testene før rettingene.** `tests/test_rettingene_8_39.py` og
`tests/test_rettingene_8_39_nettleser.py` ble kjørt mot koden fra før (`a02f0d98`,
uten endringer i `src/`) kl. 12:27: **31 feilet og 24 sto.** Feilet:
gul strek foran «Grense (Interesse)» (demo og ekte), `baandnavn` (tre), T4,
h1 med `setning` (to), steg 22 (to), hjelpen bak «?», 0,00 % i hjelpen og
FR-106, T5 (fire, med FR-106), «I» rett foran «Grense» (to), skriften på 12 px,
ECH8 (to), ECH5, ECH6 og TH16, ECH9, ECH4, BL11, AKF9, og nettlesertesten for
navnene (fire: B-navnet hadde dekkevnen 0,16 og ingen kant, og den gule streken
manglet). I den første kjøringen kl. 12:26 feilet også TH9 og TH11, fordi
demoens overskrift ikke var fylt inn i testen; den ble fylt inn fra utfallet
(«Sjømat steg mest, finans falt mest fredag»), og i kjøringen kl. 12:27 sto
begge. Sto: T3 (en som venter og en som mangler kurs, også på `/`), TH4
(merkene i steg 15 mot grafen), TH5 (plassen til volumnavnene), TH6
(kursnavnet øverst, i midten og nederst), TH9, TH10, TH12–TH15, TH17 (11 rader
på BRFE og 10 på KVST), TH21–TH23, «Børsometer» ved 0,00 % i funksjonen, og
tre voktere (den smale grafen, brunt, ingen linje med «Vis dagen» når alle har
kurs). De som sto, tetter testhull der koden alt gjorde det riktige.
Testen for TH4 feilet først på en feil i testen: den sammenlignet prikken i
steg 15 med en prikk «i ettertid» i grafen, fordi velgeren også traff
elementer med flere klasser. Den ble rettet til samme klasse, og da sto den.
Testen for AKF9 sto først, fordi FR-201 alt hadde ordene «fram til» og «Vis
dagen» i en annen sammenheng; den ble skjerpet til setningen om tittelen og
linja over grafen, og feilet da.

**Funn underveis:**

- Hjelpen bak «?» på Børsometer fikk 65 ord og så 61 med «når overskriften er
  en setning» (`test_de_smaa_tekstene_8_38.py`, høyst 60). Teksten er kortet
  til 60: «samlet» og «og» er tatt ut, «en rute» er «ruta», og «når den kan»
  står for «når den har en» (ECH2). Den står under «Til gruppen».
- Med merkebokstaven på 12 px lå bokstaven B oppå linja over i forklaringen
  på smal skjerm ved 390 px (`test_kursgrafen_8_39_nettleser.py`, AK7).
  Bokstaven står nå på grunnlinja til navnet, ikke 0,5 px over, og da står
  ingenting oppå noe annet.
- Testene for FR-106 og FR-201 leser avsnittet uten linjeskift, fordi
  setningene brytes over to linjer i `prd.md`.

**Spørsmål 20** (høy, T1) venter på gruppen, og ingen av de to rettingene er
bygget. Flettingen venter på svaret.
*Lagt til 2026-12-11:* gruppen svarte kl. 13:45 (b). Den er bygget og målt
(`ad7c2927` og `52ea4549`), med tabellene under spørsmål 20, og spørsmål 21
venter på gruppen.

## Til gruppen før flettingen

Svar 3–7 sier at tekstene vises gruppen før flettingen. Hver ny eller endret
tekst står her ordrett, med fil og linje på grenen. Merket sier hvem sine ord
det er: **gruppens** (ordrett fra en beskjed eller et svar), **forslag** (fra et
spørsmål i denne spesifikasjonen, som gruppen sa ja til) eller **egne** (skrevet
av byggingen). `{n}` er tallet fra parametrene (50, 20, 2 og 3 i dag).

**Kursgrafen** (`src/templates/aksje.html`)

| Tekst | Hvor | Hvem |
|---|---|---|
| «{n}-dagers snitt (Trend)» med grått merke T foran | 216 og 288 | gruppens (steg 6 kl. 11:44) |
| «Lyst bånd: vanlig sving» / «(Bevegelse)», med grått merke B og en rute i båndets farge, under kursnavnet | 216 og 287 | gruppens ord, delt på to linjer etter forslaget i spørsmål 3 |
| «Grense (Interesse)» med grått merke I, ved den gule streken | 216 og 313 | gruppens |
| «Vanlig volum» ved den mørke streken | 216 og 314 | gruppens |
| Etiketten for skjermleseren: «… og den tynne er {n}-dagers snitt (Trend)» | 222 | forslag (spørsmål 11) |
| Den korte linja: «Båndet og søylene viser Bevegelse og Interesse.», «Båndet viser Bevegelse.», «Søylene viser Interesse.» | 344 | forslag (spørsmål 11) |
| «Mer om grafen»: «Det lyse båndet er sjekk 2 (Bevegelse): …» og «… grensen for sjekk 3 (Interesse), …» | 368 | forslag (spørsmål 11), navnene i parentes |
| Tittelen «Kursutvikling, 1 uke fram til» og «fredag 09.10» på linja under, ved alle knappene | 191, `src/perioder.py` 114–121 | forslag (spørsmål 4); to linjer, se spørsmål 19 |
| Linja over grafen «Fredag 09.10: endring … Signal: …» ved alle knappene unntatt «Vis dagen» | 197–202 (teksten er som før) | forslag (spørsmål 4) |
| Fargen på navnene: B-raden i kursens blå, «Grense (Interesse)» i `--brun`, «Vanlig volum» i tekstfargen | `src/static/stil.css`, reglene for `.linjenavn.baand`, `.grense` og `.median` | egne |

**Omvisningen, steg 15** (`src/omvisning.py`)

| Tekst | Hvor | Hvem |
|---|---|---|
| «kursen», «hovedindeksen», «Trend: snittet siste {n} dager. Kursen langt over eller under gir utslag», «Bevegelse: lyst bånd, vanlig sving. Kursen utenfor båndet gir utslag», «Interesse: gul strek i volumet. Søyle over streken gir utslag» | 801–814 | som før (gruppens, spørsmål 15) |
| «Mørk strek: vanlig volum de {n} børsdagene før» | 815 | gruppens (svar 8) |
| «positiv: en dag som skilte seg ut, {n} eller {n} av {n}» | 818 | forslag (spørsmål 8) |
| «negativ», «blandet» | 820–821 | forslag (spørsmål 8) |
| «{n} av {n}: alle tre slo ut» | 822 | forslag (spørsmål 8) |
| «justeringsdag: kursen er justert den dagen», bare når grafen har en strek | 823–827 | gruppens (svar 1) |
| Grå linje: «Før musa over grafen for å se tallene hver dag.» | 831 | som før (svaret på G7); setningen om prikkene er tatt bort (spørsmål 9) |
| Merkene tegnet med klassene fra grafen: grønn rund prikk, rød firkant, lilla rute, grønn prikk med gul ring, kort mørk strek | 97–118 | egne (formen og fargen er grafens) |

**Omvisningen, steg 22** (`src/omvisning.py` 999–1000): «Hele lista på ett
blikk. Overskriften sier hvilke bransjer som steg og falt mest. Snittet for hver
bransje står over den.» Gruppens setning i midten (svaret 07.12 kl. 00:50), og
resten forslag (spørsmål 7).

**Børsometer** (`src/boersometer.py` 362–405, `src/templates/boersometer.html`
24–34, `src/markedsoversikt.py` 556)

| Tekst | Hvem |
|---|---|
| «Sjømat steg mest, energi falt mest fredag», og «i perioden» ved en periode | gruppens eksempel (svaret 07.12 kl. 00:50) |
| «Alle bransjene steg fredag, sjømat mest», «Alle bransjene falt fredag, energi mest» | forslag (spørsmål 5) |
| «Sjømat steg fredag», «Energi falt fredag» (bare én bransje telles), «Sjømat og kraft steg mest …» (likt snitt), «Energi falt mest fredag» (ingen opp) | forslag (spørsmål 18) |
| «Sjømat steg mest fredag» (ingen ned, men en bransje på 0,00 %) | egne, speilet av forslaget «Energi falt mest fredag» |
| «Børsometer» når ingen bransje telles, og også når alle bransjene som telles står på 0,00 % | forslag (spørsmål 5) for det første; egne for det andre |
| Linja under: «Oslo Børs · fredag 09.10 · 17 aksjer i 8 bransjer», med de målte aksjene | gruppens (svaret 07.12 kl. 00:50), x og y etter forslaget i spørsmål 12 |
| Forklaringslinja: «1 har ikke tall fredag: 1 mangler kurs.», uten «Tabellen har …» | forslag (spørsmål 6), samme setning som på oversikten |

**Hjelpen bak «?»** (`src/hjelpetekster.py`)

- Ved grafen: ingen ny tekst. Vinduet har 60 ord med streken og perioden
  (`tests/test_aksjesiden_8_20a.py`), så setningen om de grå merkene står bare i
  `docs/hjelp.md` (se «Det som ble gjort»). Avvik fra forslaget i spørsmål 14,
  som gruppen kan se på.
  *Lagt til 2026-12-11:* gruppen svarte 10.12 kl. 22:35 at det lave avviket
  står (spørsmål 19).
- Børsometer (340–341): «én rute per aksje, samlet etter bransje, og
  overskriften sier hvilke bransjer steg og falt mest.» Egne (spørsmål 14).
  Teksten har høyst tre setninger (`TestStory80c` i `tests/test_hjelpetekster.py`),
  så overskriften står i den første setningen, ikke i en ny.

**Dokumentene** (egne, etter AK21–AK24)

- `docs/hjelp.md` 174 (overskriften og linja under på Børsometer), 178
  (tittelen og linja over grafen), 190 (justeringsdagen i demoen) og 194 (de
  grå merkene og navnene).
- PRD: FR-106 (`prd.md` 606–611), FR-202 (791 og 805–811) og FR-206 (904–906),
  med en linje i `prd-endringslogg.md`.
- `designregler.md` 141 (Rettet-linja under «U ved kursen») og 255 (de grå
  merkene i §5).
- `docs/ux-logg.md` 842 (U157) og 846 (U for utbytte, svaret kl. 21:30), og
  `docs/skjermene.md` 120, 556 og 712. *Rettet 2026-12-11 (AKF4):* sto «840
  (U157)» og «120, 558 og 714».

*Lagt til 2026-12-11:* linjenumrene i tabellene over gjelder `5a595247`. Det
som er endret etter gjennomgangen, står under med linjene på grenen nå.

### Nye og endrede tekster etter gjennomgangen 11.12

| Tekst, ordrett | Hvor | Hvem |
|---|---|---|
| En liten gul strek (`line.grensestrek`) mellom merket I og «Grense (Interesse)», teksten i brunt som før | `src/templates/aksje.html` 320 | gruppens (svaret kl. 11:30) |
| Navnet ved B har klassen `baandnavn`, med full dekning og hvit kant; ordene er de samme | `aksje.html` 288 og 301, `src/static/stil.css` 833 | forslag (T2) |
| «Alle bransjene med minst to aksjer steg fredag, sjømat mest», «Alle bransjene med minst to aksjer falt fredag, energi mest», og «i perioden» ved en periode | `src/boersometer.py` 398 og 400 | gruppens (svaret kl. 12:15, T4) |
| Med «Vis dagen»: forklaringslinja med grunnene for dagen, for eksempel «1 har ikke tall mandag: 1 mangler kurs.», uten dem som venter | `src/app.py` 1194 og 1205 (teksten fra `maalte_aksjer`, som før) | forslag (T5) |
| Steg 22 i tre avsnitt: «Hele lista på ett blikk.», «Overskriften sier hvilke bransjer som steg og falt mest.» (bare når h1 er en setning) og «Snittet for hver bransje står over den.» Ordene er de samme | `src/omvisning.py` 1015–1019, `src/templates/boersometer.html` 31 | gruppens og forslag som før; `krever` etter T6 |
| Hjelpen bak «?» på Børsometer: «én rute per aksje etter bransje; overskriften sier hvilke bransjer som steg og falt mest, når den kan. Fargen er endringen, i fem trinn. Klikk på ruta for å se aksjen.» Var: «én rute per aksje, samlet etter bransje, og overskriften sier hvilke bransjer steg og falt mest. Fargen er endringen, i fem trinn. Klikk på en rute for å se aksjen.» | `src/hjelpetekster.py` 343–344 | egne (T6 og BL8, kortet til 60 ord) |
| «positiv: en dag som skilte seg ut, 2 eller 3 av 3», og «positiv: en dag som skilte seg ut, 3 av 3» når terskelen er 3 | `omvisning.py` 831 | forslag (spørsmål 8), og egne for terskelen 3 (ECH6) |
| Radene for T, B, I og den mørke streken i steg 15 står bare når grafen har snittet, båndet eller strekene; ordene er de samme | `omvisning.py` 812, 817, 822 og 827 | egne (ECH5) |
| Merkebokstaven og datoen i lappen i 12 px (var 11 og 11,5), og bokstaven på grunnlinja til navnet | `stil.css` 841 og 858, `aksje.html` 13 | egne (T7, TH7) |
| `docs/hjelp.md` 174: «Er alle opp eller alle ned, sier den det: «Alle bransjene med minst to aksjer steg fredag, sjømat mest». Telles ingen bransje, eller står alle som telles på 0,00 %, står «Børsometer», og omvisningen sier da ikke noe om overskriften.» og «Med «Vis dagen» sier linja det samme for den dagen, uten aksjene som venter på henting, fordi rutene er lista i dag.» | `docs/hjelp.md` 174 | egne (T4, T5 og T6) |
| `docs/hjelp.md` 190: «Omvisningen forklarer streken i steget om kursgrafen når grafen har en. Det gjelder både demoen og den ekte versjonen. I demoen har Brattfjell Energi én oppdiktet justeringsdag, mandag 17.08.» | `docs/hjelp.md` 190 | egne (BL11) |
| `docs/hjelp.md` 194: «… og I ved den gule streken i volumet med en liten strek i samme gul og «Grense (Interesse)» i brunt.» | `docs/hjelp.md` 194 | egne (svaret kl. 11:30) |
| FR-106: «Telles ingen bransje, eller står alle som telles på 0,00 %, står «Børsometer».» og «Med «Vis dagen» står grunnene for dagen, uten aksjene som venter, fordi kartet viser lista i dag.» | `prd.md` 609–613 | forslag (T6) og egne (T5) |
| FR-201: «Overskriften over grafen sier perioden og dagen den går fram til ved alle knappene, for eksempel «Kursutvikling, 3 måneder fram til» med datoen på linja under (U147), og linja over grafen med endringen og signalet for siste børsdag står ved alle knappene unntatt «Vis dagen», der kortene øverst har dagen.» | `prd.md` 776–779 | egne (AKF9) |
| FR-202: «Ved den gule streken i volumet står et grått merke I, en liten strek i samme gul og «Grense (Interesse)» i brunt, og ved den mørke «Vanlig volum».» | `prd.md` 813–815 | egne (svaret kl. 11:30) |
| `designregler.md` §4: «merket heter «justeringsdag»: ordet under endringen i oversikten og Min liste, og en kort strek nederst i kursgrafen, uten U (FR-407). Linja over beskrev bare grafen.» | `designregler.md` 142 | forslag (AKF7) |
| `docs/ux-logg.md`: «U42 er delvis løst i 8.39 (svar 2 10.12 kl. 20:00): Brattfjell Energi har én oppdiktet justeringsdag i demoen, mandag 17.08, med streken i kursgrafen og raden i steg 15 i omvisningen. …» | `docs/ux-logg.md` 848 | forslag (AKF8) |

Endringsloggen for PRD-en har en datert linje for T5, T6, FR-201 og FR-202
(`prd-endringslogg.md`, nederst).

**De nye setningene i `docs/hjelp.md` fra byggingen 10.12** (AKF3), ordrett, egne:

- 174: «Overskriften sier hvilke bransjer som steg og falt mest, for eksempel
  «Sjømat steg mest, energi falt mest fredag», og «i perioden» ved en periode.
  Appen lager den av snittet per bransje med faste setninger, uten KI, og teller
  bare bransjer med minst to aksjer med endring.» og «Linja under sier hvor mange
  aksjer som ble målt den dagen, og i hvor mange bransjer, talt som på
  oversikten. Følger appen flere, sier en linje under hvorfor, for eksempel «1
  har ikke tall fredag: 1 mangler kurs.».»
- 178: «Overskriften over grafen sier perioden og dagen den går fram til, for
  eksempel «Kursutvikling, 3 måneder fram til» og «fredag 09.10» på linja under,
  ved alle knappene. Linja over grafen med endringen og signalet for siste
  børsdag står også ved alle knappene, men ikke med «Vis dagen», der kortene
  øverst har dagen.»
- 194: «Båndet og søylene viser sjekk 2 og 3 i grafen, Bevegelse og Interesse,
  som snittet viser sjekk 1, Trend. Ved navnene til høyre i grafen står de grå
  merkene T, B og I, uten tall, fordi de forklarer linjene og ikke dagens
  utslag: T foran «50-dagers snitt (Trend)», B under kursnavnet med en liten rute
  i båndets farge og «Lyst bånd: vanlig sving (Bevegelse)» på to linjer, og I ved
  den gule streken i volumet med en liten strek i samme gul og «Grense
  (Interesse)» i brunt. Ved den mørke streken står «Vanlig volum». Et navn står
  bare når linja, båndet eller streken finnes. På smal skjerm står de samme
  navnene og merkene i forklaringen under datoene.»

Avsnittene i FR-106, FR-202 og FR-206 fra 10.12 står i `prd.md` der kravene
står, og de gamle setningene i endringsloggen (linja 10.12 om FR-202, FR-206 og
FR-106).

*Lagt til 2026-12-11 (spørsmål 20):* ingen tekst er endret. I steg 15 står
boksen øverst i vinduet, med «Neste» nederst i boksen, ikke nede til høyre som
i de andre stegene (`52ea4549`). Grafen får likevel ikke plass under boksen ved
390 × 844 og 1280 × 800; det er spørsmål 21, og flettingen venter på svaret.

*Lagt til 2026-12-11 (spørsmål 21, svaret kl. 14:25):* steg 15 er delt i to,
med de to nye overskriftene, ordrett (`src/omvisning.py`, `_alle_stegene`):

| Tekst | Hvor | Hvem |
|---|---|---|
| «Linjene i grafen» (steg 15: kursen, hovedindeksen, T, B, I og den mørke streken) | `omvisning.py`, steg 15 | gruppens (svaret kl. 14:25) |
| «Merkene på kurslinja» (steg 16: positiv, negativ, blandet, 3 av 3, justeringsdag og den grå linja om musa) | `omvisning.py`, steg 16 | gruppens (svaret kl. 14:25) |

Tittelen «Kursgrafen: hva linjene betyr» er borte. Radene har de samme
ordene. Boksen står øverst i begge stegene og er høyst 600 px bred fra 640 px
(egne, se spørsmål 21). `docs/hjelp.md` sier «30 steg i demoen og 29 i den
ekte versjonen» (var 29 og 28), og stegene etter har ett nummer til.

### Merknader til gruppen: lave som ikke er bygget

De lave er bygget etter den stående regelen 08.12 kl. 21:43, unntatt disse,
fordi de går mot et svar eller trenger en ny tekst:

- **BL5:** raden «justeringsdag: kursen er justert den dagen» kan leses som at
  kursen den dagen ble endret. Forslaget er «justeringsdag: kilden regnet de
  eldre kursene om den dagen». Ikke bygget: teksten er gruppens (svar 1).
- **BL6:** raden «Mørk strek: vanlig volum de 20 børsdagene før» begynner med
  merket, ikke med det merket betyr, og grafen sier «Vanlig volum». Forslaget er
  «vanlig volum: de 20 børsdagene før». Ikke bygget: teksten er gruppens (svar 8).
- **BL7:** raden for 3 av 3 viser bare en grønn prikk med gul ring, mens en
  negativ eller blandet dag også får gul ring; «negativ» og «blandet» står uten
  et ord om prikken. Forslaget er en ring rundt en grå form, eller «3 av 3: alle
  tre slo ut, gul ring i alle retninger», og «negativ: samme, med kursen ned».
  Ikke bygget: tekstene er forslaget gruppen sa ja til (spørsmål 8).
- **BL10:** ved en periode kan «endring» i linja over grafen leses som endringen
  i perioden. Forslaget er «endring fra dagen før». Ikke bygget: linja står som
  før etter svar 4.
- **AKF6:** linjene i `docs/ux-logg.md` 846 og `prd-endringslogg.md` (10.12, FR-407)
  sier «gratiskontoen gir utbytte for 1 år». Dagsfila (`1a752995`) sier «Dividends
  & splits» uten «1 år», og «1 år» står i beskjeden kl. 21:30. Linja sier også
  at 2.15 er «aldri ført i `epics.md`», mens `epics.md` 2189 nevner nummeret.
  Forslaget er en ny datert linje om kilden. Ikke bygget: det gjelder ordene i
  svaret kl. 21:30.
- **ECH5, raden for «i ettertid»:** prikken med hvit midte og stiplet kant har
  ingen rad i steg 15. En ny rad er ny tekst, og den gjør boksen høyere ved
  390 px, som er spørsmål 20. Ikke bygget; `krever` på radene for T, B, I og
  den mørke streken er bygget.

## Det som ikke er slått opp

- Den fulle teksten for vedtaket om graftittelen fra 05.–07.12. Bare linja B i
  sjekken 08.12 er lest (spørsmål 4).
- Om `close` fra EODHD er justert for splitt. Er den det, gir en splitt ingen
  justeringsdag, og justeringsdagene er utbytter eller andre hendelser. Det er
  ikke slått opp i dag (ingen nett og ingen kall), og det endrer ikke forslaget i
  spørsmål 1.
- Om noen av de 38 hendelsene i målingen 21.09 (`begrunnelser.md` §11) var en
  splitt.
- Vilkårene for `/api/div`, og om EODHD har et eget endepunkt for splitt på
  gratisnivået.
- Om tabellen `eksdato` i basen har rader. `data/` og basen er ikke lest.
- Hvor mye plass navnene faktisk tar i nettleseren; bredden er regnet med
  `TEGNBREDDE = 7`, som er et anslag (`graf.py` 64–66).
- Høyden på boksen i steg 15 ved 390 px (spørsmål 13). *Lagt til 2026-12-11:*
  målt i T1; se «Spørsmål 13» i «Det som ble gjort» og spørsmål 20.
- Om avtrykket for aksjesiden også regnes av `stil.css`; funksjonen som regner
  det, er ikke lest. `AVTRYKK_I_PILENE` og `AVTRYKK_I_KOM_I_GANG` er ikke lest.
- Om svaret 13.10 på spørsmål 6 senere er trukket tilbake. Søk i dagsfilene,
  `epics.md` og spesifikasjonene etter «2.15», «Utbytte fra EODHD» og «api/div»
  fant ingen senere avgjørelse, men ikke alle dagsfilene er lest.
- De eldre testene er talt med søk, ikke lest én for én.
- Ingenting er kjørt: ingen pytest, ingen nettleser og ingen app.

## Grenser

- Arbeidet skjer i worktreen `G74-lund-osen-8-39`. Hovedmappa røres ikke.
- Testene gjør ingen nettkall (AD-8), og grenen bruker bare testbaser (regel
  22). `data/`, `.env` og `_privat/` røres ikke.
- Ingen pytest kl. 22:15–23:50, ingen git kl. 22:10–22:20, 22:43–22:48,
  23:13–23:18 og 23:43–23:48, og aldri to pytest samtidig.
- Én runde med fire roller, regel 25, og fletting låst til head-en når CI er
  grønn i alle fire jobbene, på dagtid. Main skal være ferdig og grønn mandag
  14.12 om kvelden (`2026-12-09.md` 541).

*Ferdig 2026-12-11:* flettet i `12030488` (#214), låst til head-en `50d2014f`, med CI grønn i alle fire jobbene (run 48807202651). Spørsmål 15: Rettet-linja står i `spec-8-38-de-smaa-tekstene.md`. Radene står i `docs/kvalitetssikring.md`.
