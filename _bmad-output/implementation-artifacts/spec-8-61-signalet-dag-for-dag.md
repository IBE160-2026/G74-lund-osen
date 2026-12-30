---
title: 'Story 8.61: toppen av «Signalet dag for dag»'
type: 'feature'
created: '2026-12-30'
updated: '2026-12-30T17:44'
status: 'review'
route: 'dispatch'
baseline_commit: '2e1e627f'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-42-dag-for-dag-og-ordlista.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/src/templates/aksje.html'
  - '{project-root}/src/historikk.py'
  - '{project-root}/src/hjelpetekster.py'
---

Skrevet 30.12 etter gruppens melding kl. 13:18 i `docs/ai-prompts/2026-12-30.md`. Grenen er
`story-8-61-signalet-dag-for-dag`, fra `origin/main` (`2e1e627f`).

**Status 30.12: in-progress.** Gruppens melding kl. 17:00: hele storyen bygges i dag, i én PR. S1–S4 var ikke
besvart da. Storyen bygges med det anbefalte svaret på alle fire, og gruppen ser det i demoen før flettingen.
Linjenumrene er slått opp på `2e1e627f`, før byggingen.

## Storyen

Som **bruker som leser «Signalet dag for dag» på aksjesiden** vil jeg se merkene forklart i korte kort over
kalenderen, så jeg kommer raskt til dagene uten å lese lange setninger først.

## Slik er det i dag

| Hva | Hvor |
|---|---|
| Overskriften med «?» | `src/templates/aksje.html` 534 |
| Innledningen «Det appen skrev om … Trykk på en dag …» | `aksje.html` 538 |
| Sammendraget, «3 av 3» i pillen og setningen etter | `aksje.html` 545–546 |
| Forklaringen, `ul.dagforklaring`, med én rad for hvert merke | `aksje.html` 551–562 |
| Tekstene etter «–» med forklaring | `src/historikk.py` 319–332, og `Maaned.tekstene_etter_streken` 151–163, som velger dem måneden har |
| Teksten bak «?» | `src/hjelpetekster.py` 488–505, «historikken» |
| Stilen for forklaringen og prøvene | `src/static/stil.css` 312–320 og 979–992 |
| Kortene for Trend, Bevegelse og Interesse | `aksje.html` 131–165 og `stil.css` 740–764, `.sjekkort` |

Pilene for måneden, kalenderen, summene og alt under forklaringen er som før.

## Gruppens valg 30.12

### 1. Innledningen står bare bak «?»

- Avsnittet i `aksje.html` 538 tas bort. Det gruppen valgte å beholde av innledningen, står bak «?».
- «?» sier ikke det samme som siden. I dag forklarer «?» både «i ettertid» og ringen ved 3 av 3, som siden
  også forklarer. De to tas ut av «?».

Forslaget til teksten bak «?» (S3), innenfor de 50 ordene fra 8.26 og de tre setningene fra 8.0c:

> Signalet dag for dag: det appen skrev om aksjen hver børsdag, eller hvorfor det mangler; det som er
> lagret samme kveld, regnes aldri på nytt. Trykk på en dag med kurs for å se hele siden for dagen. Uka og
> måneden teller dagene med signalstyrke 2 eller mer.

Tallet 2 er terskelen fra parametrene, som i dag. Med «Vis hjelp» av i Innstillinger står ikke «?», og da
står heller ikke innledningen noe sted på siden. Det følger av valget.

### 2. Sammendraget er én linje

- Pillen «3 av 3» og så «13 ganger siden 02.02, sist 06.11.». Tallene er gruppens eksempel på formen. Antallet
  og datoene regnes av appen som før (`historikk.AlleSjekkene`).
- Linja slutter i dag med «, N i ettertid» når noen av dagene er det. Gruppens linje har det ikke (S1).
- De andre utfallene står som før: «aldri», «én gang», «det siste året» når serien er lang nok, og «Signalet
  er ikke regnet ennå: …» for en aksje uten en eneste vurdering.

### 3. Fire runde kort på rad

Samme stil som kortene for Trend, Bevegelse og Interesse: kortbakgrunn, runde hjørner på 16 px, merkene øverst,
tittelen med serif (Newsreader) og én kort linje under. Merkene lages av makroene i `_brikker.html`, som i
kalenderen, og skrives aldri som tekst.

| | Merkene øverst | Tittelen | Linja |
|---|---|---|---|
| 1 | 3 av 3, 2 av 3 og 1 av 3, slik de ser ut i appen: mørk pille med gul ring, hvit pille, og tekst uten pille | Styrke | Hvor mange av de 3 sjekkene som slo ut |
| 2 | T +1, B 0, I -1 | Sjekkene | Trend, Bevegelse, Interesse |
| 3 | ↑ Positiv, ↓ Negativ, ↔ Blandet og – Ingen | Retning | Positiv, negativ, blandet eller ingen |
| 4 | Prøven med gul strek i kanten | Gul strek | 3 av 3 den dagen |

- Kort 4 har gul ramme (`--oransje`, fargen streken har i kalenderen). De tre andre har den tynne, nøytrale
  kanten. Den tykke kanten i rødt, grønt og grått fra sjekkortene brukes ikke, fordi den viser et resultat.
- **Ingenting kan trykkes på.** Kortene har ingen lenke, knapp, «?», `tabindex` eller `onclick`, og pekeren og
  utseendet endres ikke når musa er over dem.
- Tallet 3 hentes fra antallet sjekker og 2 fra terskelen, som i dag.

### 4. Ett langt kort under

Tre linjer med teksten som står i appen i dag, ordrett:

| Merket | Teksten |
|---|---|
| Stiplet prøve og «i ettertid» | Stiplet ramme og «i ettertid»: signalet for dagen ble regnet ut senere fra kursene, ikke samme kveld. Slike dager har ingen KI-tekst. |
| – ikke vurdert | En børsdag uten lagret vurdering. |
| – ikke børsdag | Børsen var stengt. |

«– ikke vurdert» og «– ikke børsdag» står alltid. De fem andre tekstene etter «–» kommer i tillegg, bare når
måneden har dem (S2, gruppens svar kl. 17:36). Merkene står i en fast kolonne til venstre, så forklaringene
begynner rett under hverandre, med om lag 6 px mellom linjene (samme svar).

**Endret etter gruppens svar kl. 17:16:** kortene er kompakte. Titlene er 17 px, og merkene står i én rad ved 1280
px. Toppen er høyst 60 px høyere enn på main ved 1280 px, så steg 18 i omvisningen får plass uten at testen løsnes.

### 5. På mobil

De fire kortene står to og to, med det lange kortet under i full bredde. Siden rulles ikke sidelengs. I kortet for
retningen går merkene over flere linjer. Bredden der fire på rad blir to og to, er S4.

## Akseptkriterier

- **AK1** Innledningen står ikke på siden. Teksten bak «?» har den, og ingen setning fra kortene.
- **AK2** Sammendraget er én linje over kortene, med riktig antall og riktige datoer.
- **AK3** De fire kortene står i rekkefølgen Styrke, Sjekkene, Retning og Gul strek, med merkene, tittelen og
  linja i tabellen over, og kort 4 har gul ramme.
- **AK4** Ingenting i de fem kortene kan trykkes på eller nås med Tab.
- **AK5** Det lange kortet har de tre linjene ordrett, også i en måned uten en slik dag, og en linje til for hver
  annen tekst etter «–» måneden har. Forklaringene begynner ved samme venstre kant.
- **AK6** Ved 1280 px står de fire på én rad. Ved 390 px står de to og to med det lange kortet under, og siden
  rulles ikke sidelengs ved 1280, 390 og 320 px.
- **AK7** Hvert merke i kalenderen er fortsatt forklart over den (AK1 i 8.42).
- **AK8** Steg 18 i omvisningen, «Hva skjedde dag for dag?», ringer inn det samme som før, og «‹Måned› samlet» er
  synlig ved 1366 × 768.

## Kontroll: hva testene skal se etter

En ny fil, `tests/test_signalet_dag_for_dag_8_61.py`, i demoen og den ekte versjonen. Testene skrives først og
skal feile på koden i dag, unntatt vokterne.

| | Testen ser etter | Ville feilet hvis |
|---|---|---|
| T1 | Delen har ikke «Det appen skrev om» eller «Trykk på en dag» utenfor hjelpevinduet, og hjelpevinduet har begge | innledningen sto igjen på siden, eller var borte også bak «?» |
| T2 | Ingen setning i kortene står også bak «?», og «?» nevner ikke «i ettertid» eller ringen | «?» gjentok det siden sier |
| T3 | Teksten bak «?» har høyst 50 ord | teksten vokste da innledningen flyttet inn |
| T4 | Sammendraget mot antallet og datoene lest fra demobasen, for «aldri», «én gang», «N ganger», «siden» og «det siste året» | tallet eller datoen var feil, eller linja var delt i to avsnitt |
| T5 | Fire kort i riktig rekkefølge, med tittel og linje ordrett | et kort manglet, byttet plass eller hadde en annen tekst |
| T6 | Merkene i kortene har samme klasser som merkene i kalenderen: tre styrker, tre brikker og fire retninger | et merke var skrevet som tekst, eller én av de fire retningene manglet |
| T7 | Ingen `a`, `button`, `summary`, `tabindex` eller `onclick` i kortene | et kort kunne trykkes på eller nås med Tab |
| T8 | Det lange kortet har de tre linjene ordrett, i en måned med og en måned uten «– ikke børsdag» | en tekst var skrevet om, eller linja falt bort i en måned uten en slik dag |
| T9 | Måles i nettleseren: fire kort med samme topp ved 1280 px, to og to ved 390 px, og det lange kortet under begge radene | kortene sto i én kolonne på mobil, eller fire på rad ble klemt |
| T10 | Måles ved 1280, 390 og 320 px: `scrollWidth` er ikke større enn vinduet, og ingen merker går ut av kortet sitt | siden måtte rulles sidelengs, eller «↔ Blandet» stakk ut av kortet |
| T11 | Kort 4 har gul ramme, og de tre andre har den ikke. Tittelen har Newsreader | rammen manglet, eller sto på feil kort |
| T12, vokter | Hvert merke og hver tekst etter «–» i kalenderen er forklart over den, også i en måned med en av de fem andre tekstene | en dag viste et merke uten forklaring |
| T13, vokter | Steg 18 i omvisningen ved 1366 × 768 og 1920 × 1080 | toppen ble så høy at «‹Måned› samlet» falt ut av vinduet |

**Testene som låser det som er der i dag,** og som rettes sammen med koden:
- `tests/test_dag_for_dag_8_42.py` 84–188: forklaringen er en `ul.dagforklaring`, og setningen «Gul strek i kanten:
  3 av 3 den dagen.»
- `tests/test_dag_for_dag_8_42_nettleser.py` 124–143: forklaringen står som rader under hverandre. Det er det
  motsatte av kortene.
- `tests/test_merkene_i_boksene_8_42_nettleser.py` 29 og 83–93: høyden på merkene i `ul.dagforklaring`.
- `tests/test_hjelpetekster.py` 897–901, `tests/test_historikken.py` 238 og `tests/test_app.py` 2810–2825:
  de leser samme liste eller stilen for den.
- `tests/test_funnene_8_23.py` 456: linja slutter med «, N i ettertid.», etter svaret på S1.

`tests/test_vis_meg_rundt_8_26.py` 1057–1070 og `tests/test_omvisningen_8_38.py` 320 bruker klassen
`alle-sjekkene-aaret`. Den beholdes, så de skal være grønne uten endring.

## Bildene

Alle PNG-filene i `docs/` er gått gjennom med navn og mål. De som kan vise delen, er åpnet. Fire bilder fra demoen
viser «Signalet dag for dag»:

| Bildet | Målene i dag | Hva det viser | Avtrykk og høyde i testene |
|---|---|---|---|
| `docs/appen/signalet-dag-for-dag-demo.png` | 1280 × 977 | Hele delen, BRFE i september | Ja, `tests/test_docker.py` 2517 og 3141 |
| `docs/skjermene/2-7-signalet-dag-for-dag.png` | 1280 × 683 | Hele delen, BRFE i oktober | Nei |
| `docs/skjermene/2-17-i-ettertid.png` | 1280 × 977 | Hele delen, BRFE i september | Nei |
| `docs/skjermene/9-18-lenken-tilbake.png` | 1280 × 90 | Bare pilene for måneden, med kanten av det som står over | Nei |

- De tas på nytt i demoen når 8.61 bygges. Høyden og avtrykket i `tests/test_docker.py` regnes på nytt med en
  Rettet-linje. *Rettet 2026-12-30:* bildene er tatt på nytt i samme PR, så de er ikke ført som «venter på
  bilderunden». Høydene er 1096, 814, 1096 og 78 px, i rekkefølgen i tabellen.
- De tre første er eldre enn forklaringen fra 8.42 og har den gamle innledningen, «Velg en dag med kurs …». De
  viser altså ikke siden slik den er i dag heller.
- `docs/appen/aksjesiden-brfe-demo.png` slutter før delen, så det trenger bare nytt avtrykk. Avtrykkene for de
  andre bildene med `aksje.html`, `stil.css` eller `hjelpetekster.py` bak seg regnes også på nytt.
- Ingen av bildene i `docs/appen/mobil/` viser delen.
- `docs/skisser/2026-11-06/aksjesiden-ki-paa.png` viser den, men er en skisse fra den dagen og tas ikke på nytt.
- Bildetekstene i `docs/appen/bilder.md` 24–25 og `docs/skjermene.md` leses mot de nye bildene.

## Spørsmålene til gruppen

Besvart 30.12 kl. 17:36: S1 ja, S3 ja og S4 ja. S2: «– ikke vurdert» og «– ikke børsdag» står alltid, og andre
tekster etter «–» kommer i tillegg bare når måneden har dem.

| | Gjelder | Spørsmålet | Anbefalt svar |
|---|---|---|---|
| S1 | Sammendraget | Skal «, N i ettertid» på slutten av linja bort, som i gruppens eksempel? | **Ja.** Antallet i ettertid står fortsatt for uka og måneden. Da rettes også `docs/hjelp.md` 186, som sier at antallet står i linja |
| S2 | Det lange kortet | Kalenderen kan også vise «– ikke i lista», tre grunner fra hentingen og en tekst for dager utenfor børskalenderen. Hvor skal de forklares? | **En ekstra linje i det lange kortet, bare i en måned som har en slik dag,** som i dag. Ellers står et merke uten forklaring (AK1 i 8.42) |
| S3 | «?» | Godkjennes teksten under punkt 1? | **Ja** |
| S4 | Bredden | Når går fire på rad over til to og to? | **Ved 860 px,** der sjekkortene også bytter. Måles i nettleseren når det bygges |

## Dokumentene når storyen bygges

- `docs/hjelp.md` 186 beskriver forklaringen over kalenderen og linja om 3 av 3. Teksten rettes der den står (regel 19).
- `epics.md`, `sprint-status.yaml`, `docs/skjermene.md` og `docs/kvalitetssikring.md`.
- `designregler.md` leses mot kortene. Må en regel endres, spørres gruppen først.

## Det som ikke gjøres

- Kalenderen, pilene, summene for uka og måneden, og siden for en dag er som før.
- Ingen migrering, ingen kall til EODHD og ingen endring i signalet eller KI-tekstene.
- Omvisningen får ingen ny tekst. Bare plassen i steg 18 kontrolleres (AK8).

## Gjennomgangen 30.12

Fire roller leste endringen etter kl. 17:10. Tre funn var på middels eller høyere, og gruppen svarte kl. 17:16.

| Id | Grad | Funnet | Utfallet |
|---|---|---|---|
| ECH1 | høy | Toppen ble så høy at steg 18 i omvisningen mistet to av tre små ringer ved 1366 × 768 (AK8). `test_ringene_og_knappene` feilet | Kortene er gjort kompakte, og testen er ikke løsnet (svaret kl. 17:16, punkt 1). Toppen måles mot main i `test_kortene_i_nettleseren` |
| TH1 | middels | Streken i prøven på «Gul strek» kunne forsvinne uten at en test feilet | Målt mot streken i kalenderen (svaret kl. 17:16, punkt 2) |
| TH2 | middels | Teksten «det siste året» vises aldri i demoen og var ikke prøvd i malen | `test_det_siste_aaret` og `test_det_siste_aaret_fra_basen` (samme svar) |
| BH1, BH4, TH3–TH8 | lav | En kommentar og hull i testene | Rettet i `60fff150` |
| BH2, ECH2 | lav | Titlene på linje ved andre bredder | Målt ved 861 og 1280 px. Ved 320 px går retningene over fire rader, og titlene står ikke på linje. Godtatt |
| AKF1, AKF2, AKF6 | lav | Bildene, `skjermene.md` og `kvalitetssikring.md` var ikke ført ennå | Ført i samme PR |
| BH3 | lav | Merkene leses før tittelen av en skjermleser | Åpent, i `issues.md`. Merket står først, som i 8.42 |
| ECH3 | lav, eldre enn 8.61 | Den gule streken er en skygge og forsvinner med høy kontrast i Windows, i kortet og i kalenderen | Åpent, i `issues.md` |
| AKF3 | lav | Luften og tittelen er mindre enn i `designregler.md` og på sjekkortene | Følger av svaret kl. 17:16 |
| AKF4 | lav | T, B og I har nettleserens eget verktøytips, som i kalenderen | Ingen endring |
| AKF5 | lav | En fjerde linje i noen måneder | S2, besvart kl. 17:36 |

**Mutantene:** seks, satt tilbake med `git checkout`. Den gule rammen borte, én kolonne på smal skjerm, streken i
prøven borte (TH1), feil tekst for «det siste året» (TH2), «– ikke børsdag» bare i måneder som har en, og «i
ettertid» tilbake i sammendraget. Alle ble fanget av `tests/test_signalet_dag_for_dag_8_61.py`. Testen for den
faste kolonnen feilet på stilen før rettingen.

**Avvik fra svarene:** det er 5 px mellom linjene i det lange kortet, ikke 6, og luften i kortene er 9 px oppe og
nede, ikke 10. Ellers gikk ringen rundt «‹Måned› samlet» utenfor vinduet i steg 18.
