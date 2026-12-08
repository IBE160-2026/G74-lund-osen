---
title: 'Story 8.41: Tilbake-lenken sier hvor man kom fra'
type: 'feature'
created: '2026-12-08'
updated: '2026-12-08T20:48'
status: 'done'
route: 'dispatch'
baseline_commit: '57adcfa4'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-36-hoppene.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-15-sortering-ved-klikk-i-kolonneraden.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/docs/ai-prompts/2026-12-08.md'
---

Skrevet 08.12 kl. 16:57 etter gruppens svar 08.12 kl. 16:55, steg 2, i
`docs/ai-prompts/2026-12-08.md` (overskriften «limt inn: svar på de tre åpne
spørsmålene i 8.37c, og en liten story før den»). Rådet anbefalte storyen.
Spesifikasjonen er første commit på grenen `story-8-41-tilbake-lenken`, som
står på `57adcfa4` (`origin/main` da grenen ble laget). Numrene 8.38, 8.39 og
8.40 er lovet bort i dagsfilene, så dette er 8.41.

**Ingenting er bygget. Storyen venter på gruppen:** to av punktene i svaret
kolliderer med noe gruppen har svart før (spørsmål 1 og 2), og svaret sier at
da skrives det som spørsmål med forslag, og arbeidet stopper der.

*Rettet 08.12 (gjennomgangen, AKF6):* avsnittet over gjaldt før gruppens svar
kl. 17:44. Storyen er bygget; se «Det som ble gjort».

*Lagt til 08.12 etter gruppens svar kl. 17:44:* spørsmål 1–10 er svart på, alle som foreslått, og storyen bygges. Instruksjonen fra 03.12 kl. 22:44 om «hvor man kom fra» er lest av den som styrer byggingen: den sier det samme som svaret 08.12, og at hjelpen (`docs/hjelp.md` og hjelpeteksten om knappene) og «Vis meg rundt» følger med. Omvisningen bygges om i 8.37c, så omvisningstekstene røres bare der en test ellers ryker.

## Storyen

Som **bruker som åpner en aksje fra Børsometer, Min liste eller notatene** vil
jeg at lenken øverst på aksjesiden sier hvor jeg kom fra og tar meg tilbake
dit, med perioden og sorteringen jeg hadde, så jeg ikke havner på
Markedsoversikt og må finne veien tilbake selv.

## Problemet

Lenken øverst på aksjesiden er alltid «Markedsoversikt» til `/`, og knappen
«Markedsoversikt» i stripa har alltid den oransje kanten, også når man kom fra
Børsometer, Min liste eller notatene. På «Følg en aksje» heter lenken nederst
«Tilbake», og den går til Markedsoversikt også når man kom fra Min liste.

## Det som er slått opp

Slått opp 08.12 på `57adcfa4`, i malene, `src/app.py`, `src/historikk.py`,
`src/static/hjelp.js`, `src/static/stil.css` og testene, før noe ble skrevet
(regel 3). Linjenumrene gjelder `57adcfa4`.

### Lenken øverst og kanten

- `aksje.html` 18 og `aksje_uten_kurser.html` 15: `<a class="tilbake"
  href="/">Markedsoversikt</a>`. Ingen av dem leser noe om hvor man kom fra.
- `_ramme.html` 60: knappen «Markedsoversikt» får `aria-current="true"` når
  `aktiv == "aksje"`. Knappene «Børsometer» (62) og «Min liste» (63) har bare
  `aria-current="page"` for sin egen side.
- `stil.css` 167: `header.stripe a.sideknapp[aria-current="true"]` gir kanten,
  2 px i `--oransje`. Linje 165 gir fyllet for `aria-current="page"`.
- `app.py` 1552, 1583 og 1669: de tre svarene fra `aksjedetalj` setter
  `aktiv="aksje"`. Investorsiden i demoen gjør det samme (2356).

### Lenkene til aksjesiden

| Nr. | Fra | Lenken | Kilde |
|---|---|---|---|
| L1 | Oversikten og Min liste, tabellen | navnet i raden, `/aksje/<symbol>` | `index.html` 58 (`tabellrad`) |
| L2 | Oversikten, søylene under hovedindeksen | bransjesymbolet og tickeren | `_hovedindeks.html` 63, tatt inn i `index.html` 312 |
| L3 | Oversikten, «Dine egne aksjer» | navnet i raden | `_egne.html` 34 |
| L4 | Min liste, kortene under «Følg flere aksjer» | navnet i kortet | `_egne.html` 163 |
| L5 | Børsometer, rutene og tabellen | makroen `aksjeadresse`, som alt tar med `?dag=` når siden viser en annen dag enn siste | `boersometer.html` 19, 101, 166 |
| L6 | Notatkortet i Min liste («Mine notater») og i panelet | navnet i kortet | `_notat.html` 44; `index.html` 453; `_notatpanel.html` 75 |
| L7 | «Følg en aksje», «Appen følger alt …» | navnet | `folg.html` 45 |
| L8 | Investorsiden i demoen | «Tilbake til ‹navn›» | `investorside.html` 19 |

Ingen av lenkene sier hvor de kom fra. Panelet «Mine notater» settes inn på
sidene som leser basen (`_notatpanelet`, `app.py` 1830–1872, og
`_RUTER_MED_BASE`, 395), så L6 kan stå blant annet på oversikten, Børsometer,
Min liste, aksjesiden, «Følg en aksje» og Innstillinger.

### Perioden og sorteringen i adressene

- Oversikten og Min liste: `vis` (`alle` i Min liste, `min` på oversikten),
  `periode`, `dag`, `sorter` og `orden`. `side_adresse` (`app.py` 2706–2720)
  bygger adressen av kjente verdier, og malen har den alt som `tilbake`
  (`app.py` 1401), som stjernen sender med.
- `tilbake_etter_merking` (`app.py` 2671–2685) tar en slik adresse fra et
  skjema, godtar bare tegnene i `_TILBAKE_TEGN` (høyst 100 tegn), bare stiene
  `/` og `/min-liste`, og bygger adressen på nytt av kjente koder. Alt annet
  gir `/`.
- Børsometer: `periode`, eller `dag` (`app.py` 976 og 1006).
- Min liste er en egen rute, `/min-liste` (`app.py` 909–913), med samme mal
  som oversikten. «Min liste» over tabellen på oversikten er et filter,
  `/?vis=min`.

### Det man velger på aksjesiden

| Nr. | Valget | Hvordan adressen bygges | Kilde |
|---|---|---|---|
| V1 | Periodeknappene, pilene for forrige og neste børsdag og «Vis dagen» | `periodevalg`, som har `ekstra` for ledd som skal følge med | `aksje.html` 183, `_perioder.html` 29–64 |
| V2 | «Tilbake til siste børsdag» | fast `/aksje/<symbol>` | `aksje.html` 23 |
| V3 | En dag i «Signalet dag for dag» | `/aksje/<symbol>?dag=…` | `aksje.html` 491 |
| V4 | Månedspilene og «Til ‹måned›» | `historikk.adresse` gjennom `pil` | `aksje.html` 464–471, `app.py` 1635–1636, `historikk.py` 180–187 |
| V5 | Bryteren «Vis KI-tekst» | skjemaet sender `tilbake`, og `_TILBAKE` godtar bare `/aksje/<symbol>` med eller uten `?dag=` | `aksje.html` 398–402, `app.py` 1626–1628, 2591, 2638 |
| V6 | Notatskjemaene nederst (nytt notat, «Legg til», «Slett») | skjemaet sender `vis`, og `_tilbake_til_notatene` bygger `/aksje/<symbol>` med dagen eller perioden | `aksje.html` 545–547, `_notat.html` 77–90, `app.py` 2146–2170 |
| V7 | Skjemaene i panelet | skjemaet sender `tilbake` med hele adressen til siden (`_her`), og `_panelsiden` godtar bare en sti i appen | `app.py` 1791–1807, 2155–2158 |

V1–V6 mister i dag alt de ikke kjenner. V7 tar med hele spørsmålet i
adressen, så et nytt ledd følger med der uten endring.

### «Følg en aksje»

- `folg.html` 46, 50 og 145: tre lenker «Tilbake», og «Avbryt» (73). Alle går
  til `/min-liste#din-egen-liste` ved et bytte (`gammel`), ellers til
  `/#dine-egne-aksjer`.
- Veiene inn: «+ Følg en aksje» på oversikten (`_egne.html` 55) og i Min liste
  (`_egne.html` 128 og 155), og «Bytt ut» i Min liste (`_egne.html` 165, med
  `?bytt=`). Alle er `/folg` uten noe om hvor de kom fra, så «+ Følg en aksje»
  fra Min liste gir «Tilbake» til Markedsoversikt.
- `app.py` 3052: knappen i stripa er fylt for Min liste ved et bytte, ellers
  for Markedsoversikt. `app.py` 3112: etter «Følg aksjen» går svaret til
  `VALG_TILBAKE["min_liste" if bytt else "oversikten"]` (2957–2961).
- Filteret på siden laster siden på nytt: skjemaet (`folg.html` 102), «Alle»
  (`alle_bransjer`, `app.py` 3022–3024, som bare tar med `q`, `omsetning`,
  `sorter` og `bytt`), «Følg» i raden (95) og «Velg en annen» (74).

### Omvisningen

`hjelp.js` 472–478 leser adressen i den første lenken til en aksje i tabellen
på oversikten (`a[href^="/aksje/"]`) og går dit, og 259–272 fortsetter bare
når adressen er den omvisningen selv gikk til. Et ledd i lenken følger med
begge steder, så omvisningen kommer til aksjesiden fra oversikten og ser
«‹ Markedsoversikt». Det passer med teksten gruppen har gitt for steg 21 i
8.37c (`docs/ai-prompts/2026-12-08.md` 251): «Øverst står siden du kom fra,
for eksempel ‹ Markedsoversikt eller ‹ Børsometer. Trykk der for å gå
tilbake.»

## Tidligere svar som møter svaret 08.12

Søkt 08.12 i `epics.md`, spesifikasjonene, `designregler.md`,
`designutdrag-2026-10-13.md`, `docs/ux-logg.md`, `docs/hjelp.md` og
dagsfilene `docs/ai-prompts/2026-12-0*.md`, på «tilbake», «kom fra»,
«oransje», «knapperaden», «pil» og «vinkel». Sitatene er lest i filene i denne
økta (regel 11).

| Nr. | Tidligere svar | Kilde | Mot svaret 08.12 |
|---|---|---|---|
| K1 | «Tilbakelenken på aksjesiden har tekst uten pil. Pilene er bare for retning (FR-103)» | `epics.md` 4277 (lagt til 13.10 under 8.0d). Også `designutdrag-2026-10-13.md` 231: «Tavla har en liten vinkel (›) etter selskapsnavnet. Pilene er bare for retning (FR-103), og tilbakelenken skal ha tekst uten pil.», og `designregler.md` 104: «Pilene brukes ikke til noe annet.» | **Kolliderer:** svaret sier «‹ Børsometer», «‹ Min liste» og «‹ Markedsoversikt», med en vinkel foran. Spørsmål 1 |
| K2 | «Lenken «Markedsoversikt» går til standarden (FR-102). Tilbakeknappen i nettleseren beholder sorteringen.» | `spec-8-15-sortering-ved-klikk-i-kolonneraden.md` 41 (svar 3, 15.10) | **Kolliderer:** svaret sier at lenken går tilbake «med perioden og sorteringen man hadde». Spørsmål 2 |
| K3 | «U2: på aksjesiden er «Markedsoversikt» i stripa merket som delen siden hører til: kant, ikke fyll, og `aria-current="true"`, ikke `"page"`.» | `spec-8-2b-funnene-fra-ux-loggen.md` 63. `docs/hjelp.md` 168 sier det samme til brukeren: «På aksjesiden har «Markedsoversikt» en oransje kant uten fyll, fordi aksjesiden hører til oversikten.» | Endres med vilje: svaret nevner selv at knappen har kanten i dag, og sier at knappen for siden man kom fra, får den. Ikke et spørsmål, men teksten i hjelpen må skrives om (spørsmål 9) |
| K4 | «Aksjesiden beholder veien tilbake.» | `spec-8-3-min-liste.md` 27 | Holder: lenken står fortsatt |
| K5 | «Se på hvor «Følg» står i raden for et treff, sammen med byggingen av «hvor man kom fra».» | `docs/ux-logg.md` 808 (U142, brukertest 2) | Svaret 08.12 nevner ikke U142. Spørsmål 10 |

Storyen «hvor man kom fra» var planlagt før: `docs/ai-prompts/2026-12-03.md`
153 og 162 og `2026-12-04.md` 106, 137 og 139 sier at en instruksjon om den
kom 03.12 kl. 22:03–22:46, ble lagret i scratchpad og ikke startet.
Instruksjonen selv står ikke i dagsfilene som er lest, og ingen spesifikasjon
finnes. Se «Det som ikke er slått opp».

## Det som gjøres

### Hvordan «hvor man kom fra» bæres

**Ett ledd i adressen, `fra`,** på aksjesiden og «Følg en aksje». Verdien er
adressen til siden man sto på, uten vert og uten anker, for eksempel
`/aksje/KOG?fra=%2Fmin-liste%3Fvis%3Dalle%26periode%3D1-uke`.

- **Verdien brukes aldri som den er.** Én funksjon i `app.py` leser den slik
  `tilbake_etter_merking` gjør i dag: bare tegnene og lengden i
  `_TILBAKE_TEGN`, bare stiene i en lukket liste, og adressen bygges på nytt av
  kjente koder (`side_adresse` for oversikten og Min liste, og perioden eller
  dagen for Børsometer). Alt annet, også en annen vert, `//`, linjeskift, et
  ukjent ledd, for lang tekst eller `fra` to ganger, gir det samme som ingen
  `fra`: «‹ Markedsoversikt» til `/`.
- **Den lukkede lista:** `/` gir «Markedsoversikt», `/boersometer` gir
  «Børsometer», og `/min-liste` gir «Min liste». Navnet på lenken og knappen
  som får kanten, kommer bare fra denne lista, aldri fra verdien.
- **Ingen videresending til en adresse utenfra.** Der et skjema sender
  brukeren tilbake til aksjesiden (V5 og V6), settes `fra` på igjen etter at
  den er lest og bygget på nytt.
- **Én funksjon og én makro bygger lenkene,** så ingen mal setter sammen
  `fra=` selv, og verdien kodes på ett sted.

*Vurdert og ikke foreslått:* en kode (`fra=boersometer`) og egne ledd for
perioden og sorteringen. Aksjesiden har selv `periode` og `dag`, så leddene
måtte fått egne navn, og fem ledd måtte følge med gjennom hvert valg på
siden. Ett ledd som leses med funksjonene som finnes, er mindre.

### Fil for fil

- **`src/app.py`:** funksjonen som leser `fra` og gir siden, navnet og
  adressen, og funksjonen som gir adressen til siden man står på, til lenkene.
  `aksjedetalj` (alle tre svarene) gir malen lenken og hvilken knapp som får
  kanten. `tilbake` til KI-bryteren, `_TILBAKE`, `pil`, `_visningen` og
  `_tilbake_til_notatene` tar med `fra`. `folg_side` og `folg` leser `fra`.
  Børsometer og tabellsiden gir malene adressen sin.
- **`src/historikk.py`:** `adresse` får et valgfritt ledd som følger med.
- **`src/templates/aksje.html` og `aksje_uten_kurser.html`:** lenken øverst,
  med klassen `tilbake` som før. V1–V4 og skjemaene i V5 og V6 tar med `fra`.
- **`src/templates/_ramme.html`:** kanten (`aria-current="true"`) står på
  knappen for siden man kom fra, når `aktiv` er `aksje`.
- **`src/templates/index.html`, `_hovedindeks.html`, `_egne.html`,
  `boersometer.html` og `_notat.html`:** L1–L6 bygges med makroen. «+ Følg en
  aksje» og «Bytt ut» i `_egne.html` sier hvor de kom fra.
- **`src/templates/folg.html`:** lenkene «Tilbake» heter der de går, og
  filteret, «Alle», «Følg» i raden og «Velg en annen» tar med `fra`.
- **`src/templates/bekreft_slett_notat.html`:** «Slett» og «Avbryt» tar med
  `fra` når spørsmålet kom fra aksjesiden.
- **`src/static/stil.css`:** bare hvis vinkelen trenger luft. Kanten og fyllet
  har reglene de trenger.
- **`src/static/hjelp.js`:** ingen endring ventet. Sjekkes med test: filteret
  på «Følg en aksje» og ryddingen av `lagret=` beholder `fra`.
- **`docs/hjelp.md`** (levende, regel 19): avsnittet om knappene øverst.
  **`designregler.md`**, **`epics.md`** under 8.0d og **`docs/ux-logg.md`**:
  daterte linjer etter svarene på spørsmål 1 og 2.
- **`tests/test_docker.py`:** avtrykkene regnes på nytt.

### Akseptkriteriene

- **AK1 Markedsoversikt.** Hver lenke til en aksje på oversikten (L1–L3) sier
  hvor den kom fra, med «Min liste»-filteret, perioden eller dagen og
  sorteringen siden har. Aksjesiden har da «‹ Markedsoversikt», lenken går til
  oversikten med de samme valgene, og «Markedsoversikt» har kanten.
- **AK2 Børsometer.** Rutene og tabellen (L5) sier hvor de kom fra, med
  perioden eller dagen. Aksjesiden har «‹ Børsometer», lenken går til
  Børsometer med samme periode eller dag, og «Børsometer» har kanten. Dagen
  følger fortsatt med til aksjesiden som `?dag=`, som i dag.
- **AK3 Min liste.** Tabellen og kortene (L1 og L4), med og uten «Alle», med
  perioden og sorteringen. Aksjesiden har «‹ Min liste», lenken går til Min
  liste med de samme valgene, og «Min liste» har kanten.
- **AK4 Notatene.** Etter forslaget i spørsmål 3: navnet i et notatkort sier
  siden kortet står på. I Min liste gir det «‹ Min liste». I panelet gir det
  siden panelet er åpent på, når den er oversikten, Børsometer eller Min
  liste, og på aksjesiden det aksjesiden selv kom fra. På de andre sidene
  gjelder AK5.
- **AK5 Direkte og ukjent.** Uten `fra`, med en `fra` funksjonen ikke kjenner
  (en annen sti, en annen vert, `//`, linjeskift, ukjente ledd, for lang, to
  ganger), og fra L7: «‹ Markedsoversikt» til `/`, kanten på
  «Markedsoversikt», og svaret er 200. Verdien står ingen steder i siden uten
  å være bygget på nytt.
- **AK6 Valgene på aksjesiden beholder hvor man kom fra.** Etter hvert av
  V1–V7 har siden samme lenke øverst, med samme navn og adresse, og samme
  knapp har kanten. Det gjelder også spørsmålet «Slett notatet?» og «Avbryt»
  der. Ankrene fra 8.36 (`#kursgrafen`, `#ki-teksten`,
  `#signalet-dag-for-dag`, `#mine-notater`, `#notatkort-…`, `#notatpanel…`) er
  som før.
- **AK7 Kanten.** På aksjesiden har nøyaktig én knapp `aria-current="true"`,
  og ingen har `aria-current="page"`. Reglene i `stil.css` er ikke endret.
- **AK8 «Følg en aksje».** «+ Følg en aksje» og «Bytt ut» sier hvor de kom
  fra. De tre lenkene «Tilbake» heter «‹ Markedsoversikt» eller «‹ Min liste»
  og går dit, til `#dine-egne-aksjer` eller `#din-egen-liste`, og «Avbryt» går
  samme sted. Filteret, «Alle», «Følg» i raden, «Velg en annen» og et avvist
  forsøk beholder hvor man kom fra. Uten `fra` er lenken «‹ Markedsoversikt»,
  eller «‹ Min liste» ved et bytte, til de samme stedene som i dag.
- **AK9 Teksten.** Lenkene heter nøyaktig «‹ Markedsoversikt», «‹ Børsometer»
  og «‹ Min liste» for øyet, så teksten i steg 21 i 8.37c stemmer. Vinkelen er
  skjult for skjermleseren, som leser navnet på siden.
- **AK10 Demoen og den ekte versjonen er like.** AK1–AK9 holder i demoen og
  med en base bygget slik hentingen gjør, under `tmp_path`. Det eneste som
  skiller, er investorsiden (spørsmål 6).
- **AK11 I nettleseren,** ved 1280 og 390 px: fra hver av de tre sidene, med
  en periode og en sortering valgt, inn på en aksje, ett valg på aksjesiden,
  og et trykk på lenken øverst. Siden man kommer til, er den man kom fra, med
  samme periodeknapp valgt og samme linje «Sortert på …».
- **AK12 Dokumentene.** `docs/hjelp.md` sier det sidene gjør, de daterte
  linjene etter spørsmål 1 og 2 er ført, og avtrykkene er regnet på nytt.

## Testene

`tests/test_tilbake_lenken_8_41.py`, hver test med en docstring som begynner
«Ville feilet hvis …». Testene bruker demoen og en testbase under `tmp_path`
(regel 22) og gjør ingen nettkall (AD-8). Nettlesertestene bruker Edge eller
Chrome uten hode, som `tests/test_hoppene_8_36.py`. Testene skrives og kjøres
før rettingen, og antallet som feilet, føres under «Det som ble gjort».

| Vei | Inn (feiler før rettingen) | Tilbake (feiler før rettingen) |
|---|---|---|
| Markedsoversikt | L1–L3 har `fra` med valgene, også med `?vis=min`, en periode, «Vis dagen» og en sortering | Lenken er «‹ Markedsoversikt» til samme adresse. Kanten står som før, og testen vokter den |
| Børsometer | L5, i rutene og i tabellen, med en periode og med en dag | «‹ Børsometer», adressen, og kanten på «Børsometer» |
| Min liste | L1 og L4, med og uten «Alle», med periode og sortering | «‹ Min liste», adressen, og kanten på «Min liste» |
| Notatene | L6 i Min liste, og i panelet på oversikten, Børsometer, Min liste, aksjesiden, «Følg en aksje» og Innstillinger | Navnet og adressen etter AK4 |
| Direkte og ukjent | – | Hver av verdiene i AK5 gir «‹ Markedsoversikt» til `/` og 200. Uten `fra` vokter testen det som er i dag, bortsett fra vinkelen |
| Valgene på aksjesiden | – | Én test per V1–V6 og for «Slett notatet?», fra hver av de tre sidene: lenken og kanten er de samme etterpå. V7 ventes å holde før rettingen og voktes |
| «Følg en aksje» | «+ Følg en aksje» på oversikten og i Min liste, og «Bytt ut» | De tre lenkene og «Avbryt», etter filteret, «Alle», «Følg» i raden, «Velg en annen» og et avvist forsøk |

I tillegg: en test som går gjennom alle malene og feiler hvis en lenke til
`/aksje/` på oversikten, Børsometer eller Min liste er skrevet uten makroen;
en test for at funksjonen som leser `fra`, og funksjonen som bygger den, går
rundt for hver kombinasjon av side, periode, dag og sortering; og
nettlesertesten i AK11.

### Eldre tester som må endres

- `tests/test_app.py` 2605–2608,
  `test_tilbakelenken_paa_aksjesiden_gaar_til_standarden`: låser K2. Uten
  `fra` går lenken fortsatt til `/`; testen får vinkelen og en søster med
  sorteringen (etter spørsmål 2).
- `tests/test_app.py` 2796–2801,
  `test_tilbakelenken_er_markedsoversikt_uten_pil`: låser K1 med den nøyaktige
  lenken, og nekter `←`, `→` og `›` på siden. Etter spørsmål 1 sier den at
  vinkelen bare står i lenken øverst, og får nytt navn.
  *Rettet 08.12 (gjennomgangen, TH10, AKF6):* testen beholdt navnet, fordi
  spesifikasjonen for 8.0d viser til det (se «Eldre tester» under «Det som ble
  gjort»).
- `tests/test_min_liste.py` 384 og 390: den nøyaktige lenken på aksjesiden og
  på siden uten kurser.
- `tests/test_app.py` 3542 (`_toppen`) deler siden på `<a class="tilbake"`.
  Klassen står først i lenken som før, så hjelperen holder.
- `tests/test_funnene_8_2b.py` 220 og 224 og `tests/test_funnene_8_23.py` 282:
  kanten på «Markedsoversikt» uten `fra`, og regelen i stilen. Ventes å holde.
- 24 testfiler har `href="/aksje/` i en påstand, og 8 har `href="/folg`. Hvor
  mange av påstandene som låser en lenke uten ledd fra en av de tre sidene, er
  ikke talt. Det vises når hele settet kjøres etter rettingen, og hver endres
  med en linje om svaret 08.12.
- `tests/test_hoppene_8_36.py`: ankrene skal holde uendret (AK6).
- **Avtrykkene** i `tests/test_docker.py` regnes på nytt, fordi malene,
  `app.py` og `historikk.py` endres.

## Det som ble gjort (08.12)

Bygget 08.12 kl. 17:49–19:02 (`date`), etter gruppens svar kl. 17:44. PR #204 er åpnet som utkast mot main.

- **Testene først:** `tests/test_tilbake_lenken_8_41.py` har 37 testfunksjoner
  og 245 tester med parametrene. Kjørt før rettingen kl. 17:55–18:03: **228
  feilet og 17 besto.** De 17 vokter det som alt holdt: skjemaene i panelet
  (V7), at knappene i stripa går til siden uten valg, investorsiden uten
  `fra`, og at et skjema ikke kan sende til en annen vert der koden ikke leste
  `fra` i det hele tatt. Under byggingen ble testene rettet på fem punkter,
  alle feil i testene selv: basen til den ekte versjonen i testene har ingen
  aksjer å følge, så radene på «Følg en aksje» prøves i demoen etter at en
  egen aksje er fjernet; det første notatet lander ved «Mine notater» eller
  ved kortet; linja heter «Sortert på sluttkurs» med liten s; den daterte
  linja i designreglene står med innrykk; og lenkene fra `/` har ikke leddet
  (se avvik 1).
  *Rettet 08.12 (gjennomgangen, AKF7):* tallet 228 og 17 gjelder testfila slik
  den var kl. 17:55–18:03. Fila ble endret etterpå, og commiten med testene
  (`b05faca2`) har fila slik den var etter byggingen, så tallet kan ikke kjøres
  på nytt fra grenen. Akseptkontrollen anslår at om lag 13, ikke 17, ville
  bestått uten rettingen; det er ikke kjørt.
- **Rettingen:** `src/app.py` (`les_fra`, `KomFra`, `FRA_SIDENE`,
  `boersometer_adresse`, `med_fra`, `aksjelenke`, `folglenke`,
  `investorlenke`, `_folg_tilbake`, og `fra` gjennom KI-bryteren, notatene,
  månedspilene og «Følg en aksje»), `src/historikk.py` (`adresse` med `fra`),
  og malene `_ramme.html`, `aksje.html`, `aksje_uten_kurser.html`,
  `_perioder.html`, `index.html`, `_hovedindeks.html`, `_egne.html`,
  `boersometer.html`, `_notat.html`, `bekreft_slett_notat.html`, `folg.html`,
  `investorside.html` og `_investorboble.html`. Ingen endring i `hjelp.js`
  eller `stil.css`.
  *Rettet 08.12 (gjennomgangen):* etter gjennomgangen er også `src/hjelpetekster.py`
  (M1), `src/historikk.py` (`kod_ledd`), `_perioder.html` og en kommentar i
  `stil.css` endret; reglene i stilarket er de samme.
- **Hjelpen:** `docs/hjelp.md` er rettet der teksten sto. `src/hjelpetekster.py`
  har ingen tekst om kanten eller lenken tilbake, så den er ikke endret, og
  omvisningstekstene er ikke rørt.
  *Rettet 08.12 (gjennomgangen, M1):* `src/hjelpetekster.py` måtte endres:
  kilden til hjelpeteksten «selskap» var lenken i `index.html` slik den sto før
  8.41, og `tests/test_hjelpetekster.py` feilet i CI. Kilden er nå
  `aksjelenke(rad.aksje.symbol)`. I `docs/hjelp.md` står også en setning om
  «Følg en aksje» ut over teksten i spørsmål 9; se spørsmål 15.
- **Eldre tester:** de to som låste de gamle svarene, sier den nye regelen:
  `test_tilbakelenken_er_markedsoversikt_uten_pil` (navnet står, fordi
  spesifikasjonen for 8.0d viser til det) og
  `test_tilbakelenken_paa_aksjesiden_gaar_til_standarden`, begge i
  `tests/test_app.py`, og de to påstandene i `tests/test_min_liste.py`. I
  `test_investorsiden.py` er linja for `investorlenke` lagt til i lista over
  bruken i `app.py`, og `test_vis_meg_rundt_8_26.py` ser etter den nye lenken
  i `_investorboble.html`. 16 testfiler leser nå siden gjennom `uten_fra` i
  `tests/conftest.py`, som tar leddet `fra` ut av lenkene til aksjesiden,
  «Følg en aksje» og investorsiden: de testene ser på resten av lenken
  (symbolet, navnet, dagen, byttet) og sier det samme som før.
- **Avtrykkene** i `tests/test_docker.py` er regnet på nytt, alle 20. Bildene
  er ikke tatt på nytt, og `docs/appen/bilder.md` sier det.
- **Kjørt lokalt** (én pytest om gangen): storyfila 245 bestått etter
  rettingen (i to kjøringer: 241 av 245, og de fire siste etter at testen om
  «Sortert på sluttkurs» var rettet). 38 eldre filer som rører lenkene, kl.
  18:14–18:40: 102 av 2580 feilet før de eldre testene var rettet; etter
  rettingene er de 102 kjørt på nytt og består. `tests/test_docker.py`,
  hurtigtesten, `test_skjermene_9_26.py`, `test_readme.py`, `test_ruff.py`,
  `test_prd_sporing_9_20.py` og `test_readme_runden_9_32.py`: 247 bestått.
  Hele settet og `--dokumentene` er ikke kjørt lokalt; det tar CI.

### Avvik fra spesifikasjonen

1. **Lenkene fra Markedsoversikt uten valg (`/`) har ikke leddet `fra`.** Det
   er det samme som ingen `fra`: «‹ Markedsoversikt» til `/`, med kanten på
   «Markedsoversikt». Da er lenkene fra forsiden som før, og om lag en tredel
   av de eldre testene som feilet, står urørt. Med et filter, en periode, en
   dag eller en sortering har lenkene leddet (AK1).
2. **Bare en adresse appen selv bygger, gjelder.** Funksjonen bygger adressen
   på nytt og sammenligner med verdien. Er de ulike, for eksempel fordi
   leddene står i en annen rekkefølge eller et ukjent ledd er med, er det som
   ingen `fra`. Det er strengere enn «bygges på nytt av kjente koder», og gjør
   at et ukjent ledd aldri følger med.
3. **Nettlesertesten (AK11)** følger veien med testklienten: lenken leses fra
   siden, og siden den går til, hentes. Aksjesiden man ender på, åpnes så i
   Edge uten hode ved 1280 og 390 px, i demoen og med testbasen, og testen
   måler at lenken står i vinduet, viser «‹ ‹navn›», og at knappen for siden
   man kom fra, alene har kanten på 2 px. Trykkene skjer altså ikke i
   nettleseren mot en server som kjører. Det er måten nettlesertestene i
   repoet virker på (`tests/test_hjelpefeltet.py`).
4. **«Følg en aksje» fra Børsometer** finnes ikke som vei inn, så `fra` med
   Børsometer er som ingen `fra` der.
5. **Skjermleseren:** vinkelen står i en `span` med `aria-hidden`, så navnet
   på lenken er navnet på siden. Det sto i AK9 og er bygget slik også på
   «Følg en aksje».

## Gjennomgangen med fire roller (08.12)

Rollene leste head-en `5d90fc62` kl. 19:03–19:12: **0 høye funn, 3 på
middels og 20 lave**, og to lave som legges fram for gruppen (S1 og S2).
Ingen av rollene fant åpen videresending, ukodet tekst i siden eller en 500
gjennom leddet `fra`. CI på `5d90fc62` (run 48125504507) ga et funn til, om
tiden for pytest, som står som høyt under. Funnene ble rettet av en ny
byggeagent kl. 19:40–20:30. Testene ble skrevet før rettingene og kjørt mot
koden før dem: 80 av de nye og endrede testene feilet og 52 besto (de 52 er
blant annet testene for M2 og M3, som vokter det som alt virket, og
mutasjonene under viser at de kan feile).

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| M1 (BL1, ECH1, AKF1) | middels | Kilden til hjelpeteksten «selskap» i `src/hjelpetekster.py` var lenken i `index.html` slik den sto før 8.41, så `test_hver_tekst_har_en_kilde_som_finnes` feilet i CI | Rettet: kilden er `aksjelenke(rad.aksje.symbol)`. Testen feilet uten rettingen og består med den. Avtrykkene i `tests/test_docker.py` er regnet ut på nytt |
| M2 (TH1) | middels | Et bytte med `fra` ble aldri hentet eller postet i testene | Rettet: `TestGjennomgangen::test_et_bytte_med_fra_gaar_hele_veien` følger «Bytt ut» fra `/min-liste?vis=alle&sorter=kurs&orden=stigende`, «Bytt inn» og skjemaet, og sjekker `Location`. Med mutasjonen «`_folg_tilbake` ser bort fra `fra` ved et bytte» feilet testen (svaret gikk til `/min-liste#din-egen-liste`) |
| M3 (TH2) | middels | «Velg en annen» var ikke testet | Rettet: `test_velg_en_annen_beholder_hvor_man_kom_fra`. Med `href="/folg"` i `folg.html` feilet testen |
| L1 (BL2, ECH4) | lav | `/folg?bytt=…&fra=%2F` viste «‹ Markedsoversikt», men svaret etter «Bytt inn» gikk til Min liste | Rettet: `_fra_til_folg` er regelen for siden, skjemaet og et avvist forsøk, og `fra=/` er som ingen `fra` også i lenken. `test_et_bytte_med_fra_oversikten_uten_valg_er_som_ingen_fra` feilet før rettingen |
| L2 (BL3, ECH3, AKF10) | lav | Oversikten og Min liste godtok en dato som ikke finnes i `fra`, Børsometer ikke | Rettet: `_periodeledd_fra` sjekker datoen med `_gyldig_dato`. `test_en_dato_som_ikke_finnes_er_som_ingen_fra` (3) og `…_gir_markedsoversikt_paa_aksjesiden` (2) feilet før rettingen |
| L3 (ECH2, AKF5) | lav | `_her()` la en ukjent `fra` i panelets skjemaer | Rettet, en liten endring: `_her()` tar ut `fra` når den ikke er kjent eller står to ganger. `test_en_ukjent_verdi_er_som_ingen` hopper ikke lenger over panelet og sjekker at det står i siden; 66 av 66 feilet før rettingen, og `test_fra_to_ganger_er_som_ingen` (2) |
| L4 (BL4, ECH6) | lav | `_perioder.html` kodet `fra` med Jinjas `urlencode`, som lar `/` stå | Rettet, en liten endring: `historikk.kod_ledd` koder leddet, og `med_fra`, pilene og filteret `ledd` i `_perioder.html` bruker den. `test_fra_er_kodet_likt_i_alle_lenkene` (4) feilet før rettingen |
| L5 (BL6) | lav | `_kom_fra` og `_folg_tilbake` ble regnet flere ganger, `_tilbake_til_notatene` kodet selv, `scheme` og `fragment` kunne ikke være satt, og `tilbake` til `folg.html` var ubrukt | Rettet: regnet én gang, `med_fra` i notatene, `scheme` og `fragment` tatt bort med en kommentar om hvorfor, og `tilbake` tatt bort (malen brukte den ikke). Ingen ny test: oppførselen er den samme, og testene for V6 og «Følg en aksje» består |
| L6 (AKF9) | lav | To kommentarer sa det gamle (`stil.css`, `app.py` ved `aktiv="aksje"`) | Rettet. Reglene i stilarket er de samme |
| L7 (TH3) | lav | De tre lenkene med vinkel i `folg.html` ble bare testet på teksten, og grenen «ingen bransje» ikke i det hele tatt | Rettet: `test_de_tre_lenkene_paa_folg_har_vinkelen_skjult` leser rå HTML i alle tre, også grenen uten bransje (MULTI lagt i testens egen demobase). Vokter det som var bygget |
| L8 (TH4, AKF4) | lav | Testen som går gjennom malene etter en håndskrevet `/aksje/`-lenke, fantes ikke; L1–L3 ble bare sjekket uten valg; to løkker i `test_aksjesiden_8_20a.py` kunne bli tomme | Rettet: `test_ingen_mal_skriver_en_aksjelenke_selv`, med `folg.html` («Appen følger alt …», S1) som eneste unntak. Prøvd én gang med en håndskrevet lenke i `index.html`: testen feilet, og malen er satt tilbake. `test_fra_markedsoversikt` sjekker L1–L3 i alle parametrene, og de to løkkene har `assert symbolene` |
| L9 (TH5) | lav | `if nytt:` og `if skjemaene:` kunne hoppe stille over «Lagre notatet» | Rettet: `test_notatskjemaene_nederst` sier at skjemaet står i den ekte versjonen og ikke i demoen, og `_skriv_notat` sjekker at kortet står etterpå |
| L10 (TH6) | lav | `test_verdien_skrives_aldri_uten_aa_vaere_kodet` kunne ikke feile på `|safe` | Rettet: ny navn, `test_html_i_verdien_avvises_og_staar_ikke_i_siden`, og en ny test, `test_en_gyldig_verdi_med_og_tegn_er_kodet_i_siden`, som leser `&amp;` i de skjulte feltene på aksjesiden og på «Slett notatet?» og prosentkodingen i «Avbryt» |
| L11 (TH7) | lav | Knappene i stripa ble bare sjekket i demoen og fra oversikten | Rettet: `test_knappene_i_stripa_gaar_alltid_til_siden_uten_valg` går i begge versjonene og fra alle tre sidene |
| L12 (TH8) | lav | Kombinasjoner uten test | Rettet: notatskjemaet med dagen og `fra`, månedspilene med perioden eller dagen og `fra`, «Slett» der kortet er borte, «Lagre notatet» og «Slett» i panelet med «Avbryt», Børsometer med en dag som ikke kan vises, Min liste med `periode=velg&dag=`, og `test_et_skjema_kan_ikke_sende_til_en_annen_vert` leser siden når svaret er 200 |
| L13 (TH9, AKF4) | lav | Spesifikasjonen lovet at `hjelp.js` sjekkes med test | Rettet: `test_skriptet_beholder_fra_i_filteret_og_ryddingen` kjører skriptet i Edge uten hode, fanger `history.replaceState` og sjekker at søket, en bransje, «Alle» og ryddingen av `lagret=` beholder `fra`. Besto før rettingene, fordi `hjelp.js` ikke er endret |
| L14 (TH10) | lav | `test_tilbakelenken_er_markedsoversikt_uten_pil` krever vinkelen, mens spesifikasjonen sa at den fikk nytt navn | Rettet i spesifikasjonen (Rettet-linje under «Eldre tester som må endres»); navnet står |
| L15 (AKF2) | lav | Linja etter spørsmål 2 sto under 8.41 og ikke under 8.15 i `epics.md` | Rettet: en datert linje under 8.15 |
| L16 (AKF3) | lav | `EXPERIENCE.md` sa at «Markedsoversikt» alltid har kanten fra aksjesiden, og at veien tilbake er lenken «Markedsoversikt» | Rettet: to Rettet-linjer, som 8.36 og 8.37b |
| L17 (AKF6) | lav | Spesifikasjonen motsa seg selv | Rettet: Rettet-linjer øverst, under «Det som ikke er slått opp» og under «Eldre tester som må endres». `status` i frontmatter er `in-review`, som storyen står i `sprint-status.yaml` (`review`) |
| L18 (AKF7) | lav | «228 feilet og 17 besto» kunne ikke etterprøves | Rettet: en Rettet-linje sier hva tallet gjelder. Ikke regnet ut på nytt |
| L19 (AKF8) | lav | `docs/hjelp.md` hadde en setning om «Følg en aksje» ut over spørsmål 9, og den var upresis | Rettet der teksten står (levende, regel 19): lenken heter «‹ Min liste» fra Min liste og ved et bytte der, ellers «‹ Markedsoversikt», og knappen for siden er oransje. Legges fram som spørsmål 15 |
| L20 (AKF9) | lav | `epics.md` sa at FR-101, FR-102, FR-106 og FR-109 ikke var lest | Rettet med en Rettet-linje under 8.41 etter at kravene er lest. FR-101 og FR-203 i `prd.md` sier at lenken er «Markedsoversikt» tilbake til oversikten: det er nytt spørsmål 17 (middels) |
| S1 (BL5) | lav | «Appen følger alt ‹navn›» på «Følg en aksje» er den eneste aksjelenken uten `fra` | Står: spørsmål 11 |
| S2 (ECH5) | lav | «Dine egne aksjer» under teksten om full liste går alltid til oversikten | Står: spørsmål 12 |
| CI1 | høy | pytest-jobben i CI ble avbrutt ved `timeout-minutes: 15` på `5d90fc62` (run 48125504507) etter `1 failed, 7623 passed, 101 skipped in 894.96s`; på main tar jobben om lag 12 min 50 s | Rettet: grensen er 25 minutter etter gruppens svar 08.12 kl. 20:02 (se linja under). Kommentaren i `tester.yml` sier det, og testen fra 9.33 som låste 15 minutter for pytest, sier 25 for pytest og 15 for docker |

*Lagt til 08.12 (gruppens svar kl. 20:02, rådet anbefalte det):* «pytest-jobben
får timeout-minutes: 25 i .github/workflows/tester.yml. Ingen tester gjøres
raskere nå, så byggeagenten bruker ikke tid på å måle eller endre dem.
Endringen tas i 8.41, med en datert linje i spesifikasjonen. Da er funnet om
tiden lukket.» Bare grensen for jobben `pytest` er endret. Før svaret kom, var
storyfila målt lokalt én gang: 245 bestått på 545,64 s, og de tregeste testene
tok 4–6 s hver, nettlesertestene ikke mer enn de andre. Den målingen er ikke
fulgt opp.

### Etter gjennomgangen

- **Storyfila** har 282 tester (52 testfunksjoner).
- **Kjørt lokalt**, én pytest om gangen: storyfila hel i én kjøring kl.
  20:11–20:22, 282 bestått på 649,15 s, også nettlesertestene i Edge uten
  hode. `tests/test_app.py`, `test_docker.py`, `test_hjelpetekster.py`,
  `test_notatpanel_8_27.py`, `test_notatkortet_8_37b.py`,
  `test_historikken.py` og `test_grensen_for_macos_jobben_9_33.py` kl.
  20:22–20:28: 824 bestått og 3 feilet, alle tre avtrykk i `test_docker.py`,
  fordi `ruff format` hadde endret `app.py` etter at avtrykkene var regnet ut.
  Rettet i `c2cade9a`, og `test_docker.py` ga så 158 bestått.
  `test_aksjesiden_8_20a.py`, `test_periodevalget_oversikten.py`,
  `test_periodevalget_min_liste_boersometer.py`, `test_hjelpetekster.py` og
  `test_min_liste.py` kl. 20:06: 241 bestått. Hele settet og `--dokumentene`
  er ikke kjørt lokalt; CI kjører dem.
- **Mutasjonene** er gjort i arbeidskopien og satt tilbake, og `git diff --
  src` viste bare rettingene etterpå: M2 (`_folg_tilbake` ser bort fra `fra`
  ved et bytte), M3 (`href="/folg"` på «Velg en annen») og L8 (en håndskrevet
  `/aksje/`-lenke i `index.html`). Hver ga en feilende test.
- **Commitene:** `bb465f5c` (M1), `083caeb5` (testene), `96bf4a53`
  (rettingene), `0267e695` (grensen i CI), `c2cade9a` (avtrykkene etter
  formateringen) og føringen i dokumentene.

## Det som ikke røres

- **Bildene i `docs/appen/`** tas ikke på nytt her. De tas samlet etter 8.37c
  (svaret 08.12 kl. 16:55).
- Ingen migrasjon, ingen ny tabell, ingen API-kall og ingen modell. Ingenting
  lagres om hvor man kom fra: det står bare i adressen.
- Knappene i stripa går dit de går i dag, uten perioden og sorteringen.
- Lenken «Tilbake til Min liste» på siden om EODHD i demoen
  (`eodhd_demo.html` 12), «Avbryt» ved en ferdig liste, og «Tilbake til siste
  børsdag» og «Til ‹måned›» får ikke nye navn.
- Omvisningen: stegene og tekstene er 8.37c. Denne storyen gir bare lenken
  steg 21 peker på.
- `docs/product-brief.md` (regel 17) og `prd.md`: ingen FR nevner lenken.
- Den ekte versjonen startes ikke, og basen, databasekopiene og kveldsjobben
  røres ikke (regel 22).

## Spørsmål til gruppen

1. **Vinkelen «‹» foran navnet (middels, kolliderer med K1).** Gruppen
   avgjorde 13.10 at tilbakelenken har tekst uten pil, og utdraget regner
   vinkelen på tavla med. Svaret 08.12 skriver lenkene med «‹», og teksten til
   steg 21 i 8.37c gjør det samme. **Forslag:** bygg med «‹», som svaret 08.12
   sier. Vinkelen står alt ved forrige børsdag (`_perioder.html` 45) og
   forrige måned (`aksje.html` 464), og kolonnene som sorterer, har en vinkel
   (`designregler.md` 270). Pilene med skaft (`←`, `→`, `↑`, `↓`) er fortsatt
   bare for retning. En datert linje i `designregler.md` og under 8.0d i
   `epics.md` sier at vinkelen er lov i en lenke som går tilbake, og testen
   fra 8.0d nekter fortsatt pilene. **Alternativ:** navnet uten vinkel
   («Børsometer», «Min liste», «Markedsoversikt»), og teksten i steg 21 i
   8.37c skrives om.
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* med «‹», og en datert linje i `designregler.md` om at tilbakelenken nå har vinkel, som forrige børsdag og forrige måned. Testen fra 13.10 endres til den nye regelen.
2. **Sorteringen følger med tilbake (middels, kolliderer med K2).** Gruppen
   svarte 15.10 at lenken «Markedsoversikt» går til standardrekkefølgen, og at
   tilbakeknappen i nettleseren beholder sorteringen. Svaret 08.12 sier «med
   perioden og sorteringen man hadde». **Forslag:** svaret 08.12 gjelder
   lenken øverst på aksjesiden når man kom fra en av de tre sidene. Kommer man
   direkte, går lenken til `/` i standardrekkefølgen, som svar 3 sa, og
   knappen «Markedsoversikt» i stripa går alltid til `/`. En datert linje
   under 8.15 i `epics.md` sier det. **Alternativ:** perioden følger med
   tilbake, men ikke sorteringen, så svar 3 står.
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått. Sorteringen og perioden følger med bare når man kom fra en av de tre sidene. Direkte gir standardrekkefølgen, og knappen i stripa går alltid til `/`.
3. **Hva «notatene» betyr som vei inn (middels).** Svaret nevner notatene som
   vei inn, men bare tre navn på lenken. Panelet kan åpnes på alle sidene.
   **Forslag:** navnet i et notatkort sier siden kortet står på (AK4): Min
   liste gir «‹ Min liste», panelet gir siden det er åpent på, og et kort i
   panelet på aksjesiden arver det aksjesiden kom fra, så man kan gå fra aksje
   til aksje i panelet og fortsatt komme tilbake der man begynte. På
   Innstillinger og «Følg en aksje» gir det «‹ Markedsoversikt».
   **Alternativ:** notatene gir alltid «‹ Min liste», og lenken går til
   `/min-liste#mine-notater`, fordi notatene står samlet der.
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått. Et notatkort gir siden kortet står på, panelet gir siden det er åpent på, og Innstillinger og «Følg en aksje» gir «‹ Markedsoversikt».
4. **Flere valg på aksjesiden enn de tre svaret nevner (lav).** Svaret sier
   «dag, måned, notater». **Forslag:** alt som laster aksjesiden på nytt,
   beholder hvor man kom fra: også periodeknappene, «Tilbake til siste
   børsdag», «Til ‹måned›», bryteren «Vis KI-tekst» og spørsmålet «Slett
   notatet?» (V1–V7). **Alternativ:** bare de tre.
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått: alt som laster aksjesiden på nytt.
5. **Hvor på siden man lander (lav; gjelder hoppene fra 8.36).** Hoppene på
   aksjesiden beholder ankrene sine, og `fra` legges bare til i adressen.
   Lenken øverst går til en annen side, og svaret sier ikke hvor på den.
   **Forslag:** øverst på siden, uten anker, som lenken gjør i dag.
   **Alternativ:** ved `#aksjetoppen` når man kom fra tabellen, så
   sorteringen synes med en gang; da lander man feil når man kom fra søylene
   eller «Dine egne aksjer».
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått: øverst på siden, uten anker.
6. **Investorsiden i demoen (lav; det eneste som skiller demoen og den ekte
   versjonen).** I den ekte versjonen åpnes investorsiden i en ny fane, så
   aksjesiden står. I demoen er den en side i appen, og «Tilbake til ‹navn›»
   går til `/aksje/<symbol>` uten noe om hvor man kom fra. **Forslag:** boblen
   i demoen sender `fra` med, og «Tilbake til ‹navn›» gir den tilbake, så de
   to versjonene er like. Investorsiden har kanten på samme knapp som
   aksjesiden. **Alternativ:** la det stå; etter investorsiden i demoen står
   «‹ Markedsoversikt».
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått: boblen i demoen sender `fra` med.
7. **«Følg en aksje»: det svaret ikke sier (lav).** **Forslag:** (a) alle tre
   lenkene «Tilbake» får navnet, og «Avbryt» heter «Avbryt» og går samme sted;
   (b) etter «Følg aksjen» lander man også der man kom fra, så et ønske sendt
   fra Min liste viser «Din egen liste» og ikke oversikten; (c) knappen som er
   fylt i stripa, følger hvor man kom fra; (d) perioden og sorteringen følger
   med tilbake, som fra aksjesiden; (e) et bytte uten `fra` er «‹ Min liste»,
   som i dag. **Alternativ:** bare lenken nederst endres, og (b)–(d) står som
   i dag.
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått, (a)–(e).
8. **«Min liste» på oversikten (lav).** Kommer man fra `/?vis=min`, er siden
   Markedsoversikt med et filter. **Forslag:** «‹ Markedsoversikt», tilbake
   til `/?vis=min`, og kanten på «Markedsoversikt». Navnet følger siden, ikke
   filteret.
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått.
9. **Teksten i hjelpen (lav).** `docs/hjelp.md` 168 sier at aksjesiden hører
   til oversikten. **Forslag til ny setning:** «På aksjesiden har knappen for
   siden du kom fra, en oransje kant uten fyll, og lenken øverst, for eksempel
   «‹ Børsometer», tar deg tilbake dit med perioden og sorteringen du hadde.
   Åpner du en aksje direkte, er det Markedsoversikt.»
   *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått.
10. **U142, hvor «Følg» står i raden (lav).** `docs/ux-logg.md` sier at det
    ses på sammen med denne byggingen. Svaret 08.12 nevner det ikke.
    **Forslag:** ikke her. U142 står åpent i loggen, med fristen den har.
    *Svar 08.12 kl. 17:44 (gruppens svar, rådet anbefalte det):* som foreslått. U142 står åpent i `docs/ux-logg.md`.

*Lagt til 08.12 etter gjennomgangen med fire roller:* spørsmål 11–17. Spørsmål
17 er på middels og står åpent til gruppen har svart (regel 25). De andre er
lave. Funnet om tiden i CI er svart på (kl. 20:02) og står i tabellen for
gjennomgangen.

*Rettet 08.12 etter gruppens svar kl. 20:36:* spørsmål 11–17 er besvart, og
svarene står ved hvert av dem. Ingen spørsmål står åpne på middels eller høyt.

11. **«Appen følger alt ‹navn›» på «Følg en aksje» (lav, S1).** Navnet er
    den eneste lenken til en aksje uten `fra` (`folg.html` 45). Fra Min liste,
    «+ Følg en aksje» og en aksje appen alt følger, gir navnet «‹ Markedsoversikt»
    på aksjesiden. Utenfor akseptkriteriene. **Forslag:** lenken tar med det
    «Følg en aksje» kom fra, i 8.38, som har de små tekstene på Følg-siden.
    **Alternativ:** la det stå.
    *Svar 08.12 kl. 20:36 (gruppens svar, rådet anbefalte det):* som foreslått: lenken tar med det «Følg en aksje» kom fra, i 8.38.
12. **«Dine egne aksjer» under teksten om full liste (lav, S2).** Lenken
    (`folg.html` 39) går alltid til `/#dine-egne-aksjer`, også når man kom fra
    Min liste. Den sto slik før 8.41. **Forslag:** ta det med i 8.38.
    **Alternativ:** la det stå.
    *Svar 08.12 kl. 20:36 (gruppens svar, rådet anbefalte det):* som foreslått: tas med i 8.38.
13. **Lenkene fra Markedsoversikt uten valg har ikke leddet (lav, avvik 1).**
    `fra=/` er det samme som ingen `fra`, så lenkene fra forsiden er som før
    8.41, og resultatet for brukeren er det samme. **Forslag:** la det stå.
    **Alternativ:** leddet også fra `/`, så alle lenkene fra de tre sidene ser
    like ut.
    *Svar 08.12 kl. 20:36 (gruppens svar, rådet anbefalte det):* som foreslått: det står.
14. **De eldre testene leser siden uten leddet (lav).** 16 eldre testfiler
    leser siden gjennom `uten_fra` i `tests/conftest.py`, som tar `fra` ut av
    lenkene til aksjesiden, «Følg en aksje» og investorsiden. De testene sier
    derfor ingenting om `fra`; det gjør storyfila. **Forslag:** la det stå.
    **Alternativ:** skriv påstandene i de eldre testene om med leddet.
    *Svar 08.12 kl. 20:36 (gruppens svar, rådet anbefalte det):* som foreslått: det står.
15. **Setningen om «Følg en aksje» i hjelpen (lav, L19).** `docs/hjelp.md`
    har en setning ut over de tre gruppen svarte på i spørsmål 9, skrevet fordi
    instruksjonen 03.12 kl. 22:44 sier at hjelpen følger med. Etter
    gjennomgangen lyder den: «På «Følg en aksje» heter lenken nederst «‹ Min
    liste» når du kom fra Min liste eller bytter ut en aksje der, og ellers
    «‹ Markedsoversikt». Den går tilbake dit med perioden og sorteringen du
    hadde, og knappen for den siden er oransje øverst.» **Forslag:** la den
    stå. **Alternativ:** ta den bort, så hjelpen bare har de tre setningene.
    *Svar 08.12 kl. 20:36 (gruppens svar, rådet anbefalte det):* som foreslått: setningen står.
16. **«Bytt ut» med en `fra` skrevet for hånd fra oversikten (lav).** Ingen
    lenke i appen gir et bytte med `fra` fra oversikten, men en adresse som
    `/folg?bytt=…&fra=%2F%3Fvis%3Dmin` gir «‹ Markedsoversikt», og svaret etter
    «Bytt inn» går dit. Uten `fra`, og med `fra=/` (L1), går et bytte til Min
    liste. **Forslag:** la det stå; adressen gjelder bare den som skriver den
    selv. **Alternativ:** et bytte går alltid tilbake til Min liste.
    *Svar 08.12 kl. 20:36 (gruppens svar, rådet anbefalte det):* som foreslått: det står.
17. **FR-101 og FR-203 i `prd.md` (middels).** FR-101 sier «Aksjesiden har en
    synlig lenke tilbake til oversikten» og «Aksjesiden har lenken
    «Markedsoversikt».», og FR-203 sier «Lenken «Markedsoversikt» tilbake til
    oversikten (FR-101)». Etter 8.41 stemmer det bare når man åpner en aksje
    direkte; fra Børsometer og Min liste heter lenken «‹ Børsometer» og «‹ Min
    liste» og går dit. FR-102, FR-106 og FR-109 har ingen tekst som er blitt
    feil. `prd.md` er levende (regel 19), og en endring i et krav føres som en
    datert linje i `prd-endringslogg.md` under «Endringer etter 12.11».
    **Forslag:** rett FR-101 og FR-203 der de står, til at lenken øverst sier
    siden man kom fra, Markedsoversikt, Børsometer eller Min liste, og går dit,
    og før en datert linje i endringsloggen, i 8.41 før flettingen.
    **Alternativ:** la kravet stå og før avviket bare i endringsloggen.
    *Svar 08.12 kl. 20:36 (gruppens svar, rådet anbefalte det):* som foreslått. FR-101 og FR-203 er rettet der de står i `prd.md`, og endringen er ført som en datert linje nederst i `prd-endringslogg.md`, under «Endringer etter 12.11», med den gamle teksten. Da står ingen spørsmål åpne på middels eller høyt.

## Det som ikke er slått opp

- **Instruksjonen om «hvor man kom fra» fra 03.12** (kl. 22:03–22:46).
  Dagsfilene sier at den ble lagret i scratchpad og skulle føres dagen den
  startet. Den står ikke i `docs/ai-prompts/2026-12-04.md` til `2026-12-08.md`
  slik de er søkt her, og scratchpaden fra 03.12 er ikke lest. Sier den noe
  annet enn svaret 08.12, er det ikke fanget.
- **Klokkeslettet:** instruksjonen kaller seg gruppens svar kl. 16:55, og
  statuslinja i dagsfila sier at den ble tatt imot kl. 16:50 (`date`). Her er
  svaret kalt «08.12 kl. 16:55», som instruksjonen selv sier (regel 12).
- **Hvor mange eldre påstander som må endres,** ut over de som er nevnt.
- **Om `hjelp.js` endrer rekkefølgen eller kodingen av leddene** når filteret
  på «Følg en aksje» skriver adressen. Lest: ryddingen av `lagret=` (910–912)
  bygger spørsmålet på nytt med `URL`. Ikke prøvd i nettleseren.
- **FR-109 og de andre kravene i `prd.md`** er ikke lest mot endringen. Søket
  på «tilbakelenk» ga ingen treff der.
- Ingenting er kjørt i nettleseren, og ingen test er kjørt ut over
  dokumenttestene for føringen.

*Rettet 08.12 (gjennomgangen, AKF6):* lista over gjaldt da spesifikasjonen ble
skrevet. Instruksjonen fra 03.12 er lest av den som styrer byggingen (linja
etter svaret kl. 17:44 øverst). Testene og nettlesertesten er kjørt; se «Det
som ble gjort» og «Gjennomgangen med fire roller». FR-101, FR-102, FR-106 og
FR-109 er lest mot endringen etter gjennomgangen; se spørsmål 17.

## Grenser

- Arbeidet skjer i worktreen `G74-lund-osen-8-41`. Hovedmappa står med vilje
  bak origin til omstarten 09.12 og røres ikke.
- Testene gjør ingen nettkall (AD-8), og grenen bruker bare testbaser (regel
  22). `data/`, `.env` og `_privat/` røres ikke.
- Én runde med fire roller, regel 25, og fletting låst til head-en når CI er
  grønn, utenom pausene om kvelden (svaret 08.12 kl. 16:55).

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Spørsmål 1, 2 og 3 (middels) er svart på av gruppen (regel 25): svaret 08.12 kl. 17:44, som foreslått
- [x] Testene feiler før rettingen, for hver vei inn og tilbake (228 av 245; de 17 andre vokter det som alt holdt)
- [x] AK1–AK12 har hver minst én test, og testene består etter rettingen (245 av 245)
- [x] Avtrykkene i `tests/test_docker.py` er regnet på nytt (bildene tas etter 8.37c)
- [x] `ruff check` og `ruff format --check` er grønne (`tests/test_ruff.py` besto)
- [ ] `uv run pytest` og `uv run pytest --dokumentene` er grønne (ikke kjørt lokalt; CI kjører hele settet)
- [x] Gjennomgangen med fire roller er tatt, og funnene er rettet (spørsmål 17, middels, står åpent)
- [ ] CI er grønn, og PR-en er flettet låst til head-en, før 8.37c

## Flettet 08.12

PR #204 er squash-flettet i `11bdff84` tirsdag 08.12 kl. 20:48, låst til head-en `92daf4b3`, etter gruppens svar 08.12 kl. 16:55 (steg 2), 17:44, 20:02 og 20:36, i `docs/ai-prompts/2026-12-08.md`. CI var grønn i alle fire jobbene (run 48144251351). Lenkene til aksjesiden fra Markedsoversikt, Børsometer, Min liste og notatene har leddet `fra`, og lenken øverst på aksjesiden heter «‹ Markedsoversikt», «‹ Børsometer» eller «‹ Min liste» og går tilbake dit med perioden og sorteringen man hadde; knappen for den siden har kanten. Direkte, eller med en verdi appen ikke selv bygger, er det «‹ Markedsoversikt» til `/`. Valgene på aksjesiden beholder leddet, og «Følg en aksje» har lenker som heter der de går. `fra` leses mot en lukket liste med `/`, `/boersometer` og `/min-liste` og bygges på nytt, så en annen vert, `//`, `\`, linjeskift og for lange verdier er som ingen `fra`. Vinkelen «‹» står med en datert linje i `designregler.md`, FR-101 og FR-203 i `prd.md` er rettet med den gamle teksten i `prd-endringslogg.md`, og `docs/hjelp.md` er rettet der teksten sto. Grensen for jobben `pytest` i CI er 25 minutter etter svaret kl. 20:02, fordi suiten tok 894,96 s på grenen og jobben ble avbrutt ved grensen på 15. Gjennomgangen med fire roller hadde ingen høye funn, 3 på middels og 20 lave, og alle er rettet; to lave (lenken «Appen følger alt …» og «Dine egne aksjer» under teksten om full liste på «Følg en aksje») tas i 8.38 etter svaret kl. 20:36. Storyfila ga 282 bestått i én samlet kjøring lokalt; hele settet er kjørt i CI. Tallet 228 som feilet før byggingen, gjelder testfila slik den var da, og kan ikke kjøres på nytt fra grenen. Bildene i `docs/appen/` tas samlet etter 8.37c, og sidene er ikke prøvd med trykk i en nettleser, bare målt i Edge uten hode. Storyen ble bygget av byggeagenter; den første stoppet på grensen for modellen, og en ny agent på Opus gjorde rettingene.
