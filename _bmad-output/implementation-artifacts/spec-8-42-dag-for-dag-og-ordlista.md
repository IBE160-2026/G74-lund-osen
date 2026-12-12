---
title: 'Story 8.42: Dag for dag, U144 og ordlista'
type: 'feature'
created: '2026-12-10'
updated: '2026-12-12T11:31'
status: 'done'
route: 'dispatch'
baseline_commit: '27694608'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-38-de-smaa-tekstene.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-37c-omvisningen.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/docs/ai-prompts/2026-12-08.md'
  - '{project-root}/docs/ai-prompts/2026-12-09.md'
  - '{project-root}/docs/ai-prompts/2026-12-10.md'
  - '{project-root}/docs/ux-logg.md'
---

Skrevet 10.12 kl. 19:27 (`date`) på grenen `story-8-42-dag-for-dag-og-ordlista`,
som står på `27694608` (`origin/main`). **Ingenting er bygget:** ingen kode,
ingen tester, ingen pytest og ingen dokumenter utenom denne spesifikasjonen
(del 1: «skriv BARE spesifikasjonen nå, på egen gren, uten pytest og uten å røre
filene 8.39 endrer. Bygg først når begge delene er inne og 8.39 er flettet.»).
Begge delene er inne. Storyen bygges når 8.39 er flettet og gruppen har svart
på spørsmålene på middels (regel 25). De lave bygges med forslaget etter den
stående regelen 08.12 kl. 21:43 («Lave som foreslått», del 1, steg 0).

*Lagt til 2026-12-10:* gruppen svarte kl. 20:05 på alle 24 spørsmålene, og
beskjeden kl. 21:32 sa at 8.42 bygges i kveld oppå 8.39, ikke etter at 8.39 er
flettet. Storyen er bygget; se «Det som ble gjort», «Til gruppen før
flettingen» og de nye spørsmålene 25–27.

## Storyen

Som **bruker som blar bakover i signalet** vil jeg at kalenderen forklarer
merkene sine, starter der signalet starter og sier hvorfor den ikke går lenger
tilbake, at en dag jeg velger vises med en gang, og at alle tekstene i appen
bruker de samme ordene, så jeg ikke må lure på om to ord betyr det samme.

## Grunnlaget

Alt er lest ordrett i denne økta.

| Kilde | Hva den avgjør |
|---|---|
| Del 1 av 2, gruppens svar 10.12 kl. 19:15 (`docs/ai-prompts/2026-12-10.md` 288–311, scratchpad `instruks-1915-842-del1.txt`) | Steg 1: én story, vedtakene fra 05.12 kl. 23:04–23:15, test som feiler først i demoen og den ekte versjonen. Steg 2: «Signalet dag for dag», grensen bakover, datovalget overalt, omvisningen. Steg 3: U144, U142, «1 egen» / «3 egne» |
| Del 2 av 2 (`2026-12-10.md` 313–330, `instruks-842-del2.txt`) | Steg 1: ordlista (svaret 05.12 kl. 23:21) og avvikslista. Steg 2: steg 2 i beskjeden 09.12 kl. 21:10, `dine_egne_aksjer`, spørsmål 43, PRD-punkt 9, bildene |
| Beskjeden 09.12 kl. 21:10, steg 2 (`2026-12-09.md` 498) | «Klikk» → «Trykk» overalt, faguttrykkene, `hovedindeksen`, `ukjent`, `dine_egne_aksjer` |
| Rådets gjennomgang av de 60 hjelpetekstene (`C:\Users\maria\Downloads\hjelpetekstene-gjennomgatt-0912.md`, lest) | Forslagene merket «8.42 ordlista» og «8.42»: `endring`, `selskap`, `boersometer_endring`, `boersometer_volum`, `bevegelse`, `interesse`, `historikken`, `perioden_oversikten`, `perioden_boersometeret`, `perioden` |
| Svaret 10.12 kl. 15:36 (`2026-12-10.md` 204–220) | «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.», «Samme setning overalt der forklaringen står» |
| Svaret 10.12 kl. 19:10, steg 3 (`2026-12-10.md` 277) | Spørsmål 43 får hjelpens ord, «I demoen er noen av tekstene skrevet for hånd, og merket slik.» |
| PRD-sjekken kl. 13:15, steg 2 (`2026-12-10.md` 79), og rådets liste punkt 9 (`C:\Users\maria\Downloads\prd-sjekk-runde-1-1012.md` 18, lest) | «9 («Vis dagen») i 8.42»; FR-101, FR-104 og FR-201 |
| Sjekken av vedtakene 05.–07.12, gruppe C og F (`2026-12-08.md` 401, 404) og utfallet (415) | Hva som manglet 08.12: forklaringen «Stiplet ramme …», linja «Signalet regnes fra …», datovalget, ordlista; «1 egen» finnes |
| Svaret 08.12 kl. 21:43, slik `spec-8-37c-omvisningen.md` 63 gjengir det | «dag for dag, 9b, U144 og ordlista blir 8.42». Del 2 og del 3 av 8.38 flyttet 9b til 8.38 (`spec-8-38-de-smaa-tekstene.md` 53, 67–77) |
| Spørsmål 15 i `spec-8-37c-omvisningen.md` 808–813 | «gul» i omvisningen; `index.html` og `docs/hjelp.md` tas med ordlista i 8.42 |
| `docs/ux-logg.md` 808 (U142), 810 (U144), 813 (U147) | Forslagene og statusene |

**Vedtakene 05.12 kl. 23:04–23:15 og 23:21 står ikke ordrett i noen kilde som er
lest.** `docs/ai-prompts/2026-12-05.md` har 238 linjer, og den siste overskriften
er «21:53»; klokkeslettene 23:04–23:15 og 23:21 står ikke der (søkt). I
`2026-12-06.md` 243 er «gruppens funn kl. 23:21» et annet funn, 06.12, om
knappene i Min liste (8.36). Utført-linja 08.12 kl. 16:56 sier at «Ordene fra
gruppe A–F står ikke i dagsfilene 05.12–07.12» (`2026-12-08.md` 415). Vedtakene
står derfor bare slik del 1 og del 2 gjengir dem, og ingenting her siteres som
gruppens ord fra 05.12 utover det de to delene sier.

## Står alt på main

Slått opp i `27694608`. Disse punktene bygges ikke, men voktes av testene.

| Punkt | Hvor | Merknad |
|---|---|---|
| «1 egen», ikke «1 egne» | `src/templates/_egne.html` 14–15, bygget i 8.34 (`fd529c7c`, svaret 07.12 kl. 08:45, BL4 i `spec-8-34-aksjer-som-venter.md` 364–366) | Hva funnet 05.12 var, er ikke kjent (spørsmål 15) |
| Dagene i ettertid har stiplet ramme og merket «i ettertid» i kalenderen | `aksje.html` 493 og 500, `_brikker.html` 22–24, `stil.css` 1309 og 1314 | Bare forklaringen over kalenderen mangler (AK1) |
| Gul strek i venstre kant ved 3 av 3 i kalenderen | `stil.css` 900 (`li.dag.alle { box-shadow: inset 4px 0 0 var(--oransje) }`), `aksje.html` 493 | Kanten står bare ved 3 av 3 (svaret 09.12 kl. 01:35 på G5, kommentaren i `tests/test_omvisningen_8_37c.py` 284) |
| Kalenderen viser T, B og I, retningen og styrken med makroene fra tabellen | `aksje.html` 496–500 (`retningspille`, `brikker`, `styrke`, `ettertid`) | Forklaringen bruker de samme makroene |
| «Endring» og «Endring» i Børsometer sier begge «fra forrige dag med kurs» | `hjelpetekster.py` 376 og 484, 8.38 (AK56, spørsmål 41) | Rådets punkt om `endring` er løst |
| `kallene_lista`, `neste_henting`, `foelg_en_aksje`, `oftere_positiv` er rettet | `hjelpetekster.py` 886–899, 533–542, 924–940, 668–677 (8.38, AK53–AK55, AK57) | Rådets punkter merket «8.38» er ikke med her |
| Hjelpen for Signalstyrke har merkene | `hjelpetekster.py` 564–596, `aksje.html` 589 (8.38, AK24) | |
| «Gul» i omvisningen (spørsmål 15 i 8.37c) | `omvisning.py` 526 og 1040 | `docs/hjelp.md` 168 og 174 sier også «lys gul» og «sterk gul» |
| Gratiskontoen gir kurser ett år tilbake, sagt i appen og dokumentene | `docs/installasjon.md` 85, `docs/kilder-og-rettigheter.md` 30, `_egne.html` 78, `omvisning.py` 638–639 | Kilden for linja står under «Grensen bakover» |
| Første dag med en rad finnes alt to steder | `app.py` 2538–2552 (`_signaldagene`, `min(radene)`), `historikk.py` 311–315 (`AlleSjekkene.fra`) | Begge tar med rader med grunn; spørsmål 2 |
| Knappen «Vis dagen» står og virker uten skript | `_perioder.html` 40–65, `perioder.py` 38–46 | Den blir stående (del 1) |

## Det som er slått opp

Linjenumrene gjelder `27694608`.

### «Signalet dag for dag»

- Delen: `aksje.html` 447–519. Overskriften 453, ingressen 457 («Det appen
  skrev om ‹navn› hver børsdag, eller hvorfor det mangler. Velg en dag med kurs
  for å se hele siden for den dagen.»), linja om 3 av 3 det siste året 464–465,
  månedspilene 466–475, beskjeden 476, «Kursserien går fra … så dagene utenfor
  står tomme.» 479, kolonnenavnene 482, dagene 488–505, uka 508, måneden
  512–518.
- **Merkene i en dag:** retningen som pille, T, B og I som brikker, styrken
  (pille fra terskelen, tekst under), merket «i ettertid» med stiplet ramme
  (`aksje.html` 493–500); uten vurdering «– ‹grunn›» (502), for eksempel «ikke
  vurdert», «ikke børsdag» eller «utenfor børskalenderen, som begynner i 2026»
  (`markedsoversikt.py` 72–88, 117–120); en dag utenfor kursserien står tom
  (`historikk.py` 218–219, `stil.css` 901); en dag i en annen måned er tom og
  skjult for skjermleseren (`aksje.html` 490). Dagen med kurs er en lenke
  (494), ikke seriens første dag (`historikk.py` 222).
- **Ingen forklaring av merkene** står over kalenderen i dag; vinduet bak «?»
  er `historikken` (`hjelpetekster.py` 461–477, `aksje.html` 594).
- **Bla-knappene:** `bygg_maaned` setter `forrige` og `neste` til nærmeste
  måned med en **kursrad** (`historikk.py` 262–264), ikke med signal.
  `les_maaned` godtar en måned i adressen fra første til siste kursrad, ellers
  måneden for dagen og en beskjed (154–178). `app.py` 2555–2563 bygger
  måneden, og 1864 gir lenken «Til ‹måned›».
- **Hvilken måned kalenderen starter på:** måneden for dagen siden viser, siste
  børsdag eller dagen fra datofeltet (`historikk.py` 161–163, `app.py` 1767).
  Pilene kan så bla tilbake til første måned med en kursrad.
- **Demoen:** kursene starter 02.01.2026 (`demo.py` 129), kveldsradene
  21.09.2026 (`demo.py` 132), og dagene før er regnet i ettertid fra 13.03.2026
  (`docs/hjelp.md` 182). Regnet i denne økta: den 51. børsdagen fra 02.01.2026
  er 13.03.2026 (`boersdag.er_boersdag`, `nodvendige_dager()` = 51). I dag går
  «‹» i demoen tilbake til januar og februar, der dagene står som «ikke
  vurdert».
- **Den ekte versjonen:** hver henting tar et år bakover (`docs/hjelp.md` 274),
  og børskalenderen begynner i 2026 (`boersdag.py` 40, `FOERSTE_AAR = 2026`).
  En dag i 2025 uten rad står som «utenfor børskalenderen, som begynner i 2026»
  (`markedsoversikt.py` 83–88, 110–111), og i ettertid regnes ingen dag før
  kalenderen (`ettertid.py` 19–20 og 56). Pilene går i dag tilbake til
  måneder der alle dagene står slik (`tests/test_historikken.py` 303–317 låser
  «‹ desember 2025» i testbasen). Den ekte basen er ikke lest.

### Første dag med signal

Kan regnes av det siden alt leser, uten ny spørring på aksjesiden:
`_vurderingene` (`app.py` 2523–2535) leser alle radene for aksjen fra
`date.min` til siste dag i grafen, med radene i ettertid. Første dag med signal
er da den minste datoen med en `Vurdering` (en rad med `grunn IS NULL`,
`lagring_sqlite.py` 637–645), kveld eller ettertid. For en side med hele lista
trengs én spørring, for eksempel `MIN(dato)` per symbol i `vurdering` der
`grunn IS NULL` (AD-3, bare lesing). De to stedene som alt regner en første dag,
tar med rader med grunn (`_signaldagene`, `app.py` 2552; `AlleSjekkene.fra`,
`historikk.py` 311). Spørsmål 2 og 3.

### Datovalg og periodeknapper

Alle fire sidene bruker makroen `periodevalg` (`_perioder.html` 30–68): lenker
for knappene, og et skjema med GET, feltet `<input type="date" id="velg-dag"
name="dag" required>` med `min` og `max` (53–56), pilene til forrige og neste
børsdag og knappen «Vis dagen» (64). **Det finnes ikke noe skript for
datofeltet:** `hjelp.js` har ingen `velg-dag` og ingen lytter på feltet (søkt).

| Sted | Mal og kode | Første dag feltet godtar | En dag før signalet |
|---|---|---|---|
| Oversikten | `index.html` 309–310, `app.py` 1583–1596 (`_valget`), 1575–1580 | dagen etter første kurs i seriene (`_foerste_valgbare`) | Radene står med «– ikke vurdert» eller, i 2025, «– utenfor børskalenderen, som begynner i 2026» (`les_tilstand`); overskriften er «Markedsoversikt» når ingen rad er vurdert (`index.html` 258–262); fotnoten «ikke vurdert» (436). Ingen linje sier hvor signalet starter |
| Min liste, «Sammenlign siste børsdag med» | `index.html` 200–201 | som oversikten | Linja under hver rad har «signalet som er lagret for dagen» (`hjelpetekster.py` 781–792), altså «– ikke vurdert» |
| Børsometer | `boersometer.html` 70–75, `app.py` 1098–1118 | første kurs; en dag før gir første børsdag med kurs og en linje (`boersometer.html` 73) | Ruta får teksten fra `les_tilstand` og ingen styrke (`boersometer.py` 319–329); fotnoten (179). **8.39 rører filen** |
| Aksjesiden, kursgrafen | `aksje.html` 185–186, `app.py` 1723–1743, 1843 | andre dag i serien (`foerste_valgbare`) | Kortene og sjekkene sier «ikke vurdert» med fotnoten (`aksje.html` 169); kalenderen viser måneden for dagen; linja «Siden viser … ikke siste børsdag» (23) |

Periodeknappene (1 uke til 1 år) viser endringen i perioden, og signalet gjelder
siste børsdag (`hjelpetekster.py` 767–769, `index.html` 314), så en periode som
starter før signalet, viser ingen dag uten signal i tabellen. I kursgrafen står
prikkene bare fra første rad, og teksten sier «før den dagen er det ikke lagret
noe signal» (`aksje.html` 333). Den teksten er 8.39 sin.

### Omvisningen

- Steg 10 «Hvilken dag vil du se?» (`omvisning.py` 619–642, 1275): kopierer
  `.periodevalg li.datoen` med «Vis dagen» (634). Låst ordrett i
  `tests/test_omvisningen_8_37c.py` 219–225 og `tests/test_omvisningen_8_38.py`
  75–90 og 543–548. Knappen blir stående, så kopien og teksten «Bla, eller
  velg en dag» stemmer fortsatt.
- Steg 17 «Hva skjedde dag for dag?» (`omvisning.py` 830–863, 1304–1315): ringer
  `ol.uker` og `p.maanedssum`, og har den grå linja «Gul kant: 3 av 3 den dagen.
  …» (860). Låst i `tests/test_omvisningen_8_37c.py` 277–286. Den nye
  forklaringen over kalenderen står over `ol.uker`, utenfor ringen.
- Steg 15 (kursgrafen, 766–791) er 8.39 sitt og røres ikke.

### U144, U142 og «Dine egne aksjer»

- **U144** (`ux-logg.md` 810): forslaget er «Knappen heter «Bytt hele lista», og
  siden lister aksjene som fjernes, med navn, og sier fra om de har notater.»,
  i `ferdig_liste.html`, uten migrering. I dag: knappen heter «Bruk denne lista»
  (`ferdig_liste.html` 26), og siden sier bare antallet som fjernes, «og ‹n›
  aksjer som er i lista nå, fjernes» (17), uten navn og uten notater. Lista som
  fjernes er `ut` (13). Ruten er `app.py` 3483–3511, og POST 3514–3537.
  Bygget etter 05.12 i filen: bare 8.37a (`3a1da493`, 08.12). Notatene er siden
  8.37b ett kort per aksje (`notater.py` 9–12, `alle_kort` 109), og bryteren
  «Notater» skjuler dem (`innstillinger`). Spørsmål 13.
- **U142** (`ux-logg.md` 808): «Han måtte ha hjelp til å finne hvor aksjen
  følges.» I dag står «Følg» som en knapp i tredje kolonne, til høyre i raden
  (`folg.html` 94), og kolonnen har ingen synlig overskrift (`<span
  class="skjult">`, 141). Mellom søkefeltet (105–109) og lista står bransjene,
  omsetningen og sorteringen (114–134). Navnet i raden er ikke en lenke (92).
  Spørsmål 14.
- **«1 egen» / «3 egne»** (gruppe F, `2026-12-08.md` 404): på main står
  «‹n› egen» eller «‹n› egne» foran «· appen følger …» (`_egne.html` 15), og
  `antall_egne` teller radene som ikke fjernes (`app.py` 3232). Hva
  tekstsjekken 05.12 fant, står ikke i noen kilde som er lest; det nærmeste er
  funnet 06.12 kl. 13:35 om «3 egne · appen følger 14 av 18» mot «18 av 18»
  (`2026-12-06.md` 23), som 8.34 rettet i tallene. Spørsmål 15.
- **`dine_egne_aksjer`** (`hjelpetekster.py` 907–919): «Appen følger opptil 18
  aksjer. «Følg» gir stjerne og merket «Egen», og aksjen hentes ved neste
  henting om kvelden og bruker da 1 kall om dagen. Signalet er målt på aksjer
  som omsettes for over 32 MNOK om dagen, og andre merkes «Utenfor målingen».»
  18 og 32 er skrevet inn, mens `foelg_en_aksje` leser `GRENSE_MNOK` (933).
  `valg.UTENFOR_FORKLART` (`valg.py` 113) har setningen fra 15:36 ordrett.

### Spørsmål 43

`innstillinger.html` 42 har i demoen «I demoen er noen skrevet for hånd, og
merket slik.» `DEMO_FOR_HAAND` (`hjelpetekster.py` 1029) er «I demoen er noen
av tekstene skrevet for hånd, og merket slik.» `docs/hjelp.md` 228 siterer den
korte, og `tests/test_de_smaa_tekstene_8_38.py` 901 låser den.

### PRD-en

«Vis dagen» står tre steder i `prd.md`: FR-101 418 («Det går også an å velge en
dag i datofeltet med «Vis dagen».») og 445 («… (FR-104), også med «Vis
dagen» …»), og FR-201 760 («og datofeltet med «Vis dagen»»). FR-104 (544–573)
har ikke ordet; 567 sier «Med en dag valgt i datofeltet», som stemmer også når
dagen vises med en gang. Rådets punkt 9 sier «FR-101, FR-104 og FR-201»; spriket
er spørsmål 12. FR-203 (803–831) har «Signalet dag for dag» (813–814, 830) og
får forklaringen og grensen bakover.

## Grensen bakover

Del 1 gir linja ordrett:

> «Signalet regnes fra [første dag]. Kursene før brukes til snittet. Lengre
> historikk krever en betalt konto hos EODHD og en børskalender for årene før
> 2026. Det er ikke med i denne versjonen.»

- **[første dag]** regnes av appen per aksje, som under «Første dag med
  signal», og skrives med filteret `dato`, som datoene ellers i delen.
- **«2026»** er `boersdag.FOERSTE_AAR` (`boersdag.py` 40), lest når linja lages,
  så linja følger kalenderen. Ordene står ellers som gruppen skrev dem.
- **«Kursene før brukes til snittet»** stemmer med koden: signalet trenger 51
  kursdager (`signalberegning.py` 126–128: lengste vindu, `MA_VINDU = 50`, pluss
  dagen), og en dag i ettertid regnes med kursene til og med dagen, også dem
  før kalenderen (`ettertid.py` 52–60).
- **Kilden for ett år på gratiskontoen:** eodhd.com/help/plans, sjekket av
  gruppen 05.12 (del 1, steg 2). Den er gruppens kilde og er ikke åpnet i denne
  økta; ingen nettverkskall er gjort. Repoet sier det samme i
  `docs/installasjon.md` 85 (med lenken https://eodhd.com/pricing) og
  `docs/kilder-og-rettigheter.md` 30 («bare ett år tilbake»).

## Akseptkriteriene

Hvert kriterium har en test som feiler før byggingen, i demoen og i den ekte
versjonen (en testbase under `tmp_path`, regel 22) der det gjelder. Der et
spørsmål står åpent, gjelder forslaget når gruppen har sagt ja. Tekst i «…» som
er merket «del 1» eller «del 2», er gruppens og står ordrett.

**A. «Signalet dag for dag» (del 1, steg 2)**

- **AK1 Forklaringen over kalenderen.** Mellom linja om 3 av 3 det siste året
  og månedspilene står en kort forklaring av alle merkene i kalenderen, som
  rader med merket først, laget av makroene i `_brikker.html` (som 8.38, AK24):
  retningen, T, B og I, styrken, gul strek i kanten (spørsmål 9), stiplet ramme
  og «i ettertid» med setningen fra del 1 ordrett: «Stiplet ramme og «i
  ettertid»: signalet for dagen ble regnet ut senere fra kursene, ikke samme
  kveld. Slike dager har ingen KI-tekst.», og «–» med grunnen. Ordene er
  ordlistas (AK13). Testen: hvert merke som finnes i kalenderen, finnes i
  forklaringen, med samme klasse; ingen merker skrevet som tekst.
- **AK2 Bla-knappene starter på første måned med signal.** «‹» står ikke i
  første måned med signal for aksjen (første rad med vurdering, kveld eller i
  ettertid, spørsmål 2), og ikke i en måned før den. «›» og lenken «Til
  ‹måned›» står som før. Demoen: BRFE har ingen «‹» i mars 2026. Den ekte
  versjonen: en testbase med kurser fra desember 2025 og signal fra januar 2026
  har ingen «‹» i januar. Testen regner første måned av basen, ikke en dato i
  testen.
- **AK3 Linja om grensen bakover.** Linja i «Grensen bakover» står ordrett, med
  datoen regnet av appen og året fra `FOERSTE_AAR`, i første måned med signal og
  i en måned før den (spørsmål 5 og 6). Testen bytter `FOERSTE_AAR` og første
  rad i testbasen og ser linja endre seg.
- **AK4 Ingenting fjernes fra dataene.** Antall rader i `kurs` og `vurdering` er
  det samme før og etter at siden er vist, og en måned før første signal kan
  fortsatt vises med `?maaned=` (spørsmål 6), uten feilside.

**B. Datovalget (del 1, steg 2)**

- **AK5 En dag før signalet.** Velges en dag før første dag med signal på
  oversikten, Min liste, Børsometer eller aksjesiden, står samme linje som i
  AK3 (spørsmål 3 og 5). Tabellene viser «– ikke vurdert» eller «– utenfor
  børskalenderen …» som før. Testen velger en dag før og en dag etter første
  signal på alle fire sidene, i begge versjonene.
- **AK6 Dagen vises med en gang.** Når en hel, gyldig dato er valgt i kalenderen
  i datofeltet, går siden til dagen uten «Vis dagen», på alle fire sidene.
  Skriver man datoen med tastaturet, vises ingenting før Enter eller «Vis
  dagen». Uten skript virker «Vis dagen» som i dag. En dato utenfor `min` og
  `max` eller en halv dato sender ingenting (spørsmål 8). Testen kjører i Edge
  eller Chrome uten hode, som `tests/test_hjelpefeltet.py`, og teller
  sidevisningene.
- **AK7 Hjelpetekstene for periodene.** `perioden_oversikten`,
  `perioden_boersometeret` og `perioden` (`hjelpetekster.py` 764–825) sier at en
  dag valgt i datofeltet vises med en gang, ikke at «Vis dagen» viser den.
  Høyst 50 ord (8.26, tillegg 18).
- **AK8 Omvisningen.** Steg 10 og 17 endres bare der en test ellers ryker;
  teksten fra 8.37c står ellers (del 1). `ORDRETT` for steg 10 og 17 i
  `tests/test_omvisningen_8_37c.py` er uendret, med mindre gruppen svarer ja på
  spørsmål 10 eller 11.
- **AK9 PRD-en.** FR-101 (418, 445) og FR-201 (760) sier at en dag valgt i
  datofeltet vises med en gang, og at «Vis dagen» står for tastaturet og uten
  skript. FR-203 (813–814, 830) sier at forklaringen står over kalenderen, at
  pilene starter på første måned med signal, og linja om grensen bakover.
  Datert linje under «Endringer etter 12.11» i `prd-endringslogg.md` med
  kravenes ID. FR-104: spørsmål 12. Testen: dokumenttesten leser linjene.

**C. U144, U142 og «Dine egne aksjer» (del 1, steg 3)**

- **AK10 U144.** På «Er du sikker?» for en ferdig liste heter knappen «Bytt hele
  lista», og siden lister aksjene som fjernes, med navn, og sier ved hver om
  den har et notatkort (spørsmål 13). Demoen: «De 15 mest omsatte» med den
  fulle lista i demoen. Den ekte versjonen: en testbase med et notatkort på en
  aksje som fjernes.
- **AK11 U142.** Som svaret på spørsmål 14.
- **AK12 «1 egen» / «3 egne».** Som svaret på spørsmål 15.

**D. Ordlista (del 2)**

- **AK13 Ordlista finnes.** Lista under «Ordlista» står der svaret på spørsmål
  1 sier, med ordet, hva det betyr, merket og ordene som ikke brukes.
- **AK14 Vakten.** Ordene ordlista har valgt bort, står ikke i hjelpetekstene,
  omvisningen, malene og appens deler av `docs/hjelp.md`. Testen utvider
  `VALGT_BORT` (`tests/test_hjelpetekster.py` 669–683) og leser ordene fra
  ordlista, så et nytt ord i lista gir en ny sjekk. KI-teksten tas ut som i dag
  (744–750), og installasjonsdelene av `docs/hjelp.md` er unntatt «Klikk»
  (spørsmål 18).
- **AK15 De lave stedene i avvikslista** er rettet som foreslått, hvert med en
  test som feiler før.
- **AK16 `dine_egne_aksjer`** har setningen fra 15:36 (spørsmål 16), med 18 fra
  `valg.TAK` og 32 fra `valg.GRENSE_MNOK`. Testen bytter verdiene.
- **AK17 Spørsmål 43.** `innstillinger.html` 42 har `DEMO_FOR_HAAND` i demoen,
  lest fra konstanten, og `docs/hjelp.md` 228 siterer den. Den ekte versjonen
  har ikke setningen.
- **AK18 KI-formene og prompten er uendret.** `ki_formene.py`, `ki_prompt.py`,
  `ki_kontroll.py` og `ki_dagen.py` er ikke i diffen, og `AVTRYKK` i
  `tests/test_ki_dagen.py` 312 og `tests/test_ki_modell.py` 75 er uendret.
  Avvikene der står bare i avvikslista.

**E. Avtrykkene, bildene og dokumentene**

- **AK19 Avtrykkene og bildene** som under «Avtrykkene og bildene».
- **AK20 Dokumentene** som under «Dokumentene», i samme commit som endringen de
  beskriver (regel 19).

## Ordlista

### Ordene som brukes overalt

Forslag til innholdet (spørsmål 1 om hvor den står). Ordene fra del 2 står
først. «Ikke bruk» gjelder appens tekster, hjelpen og omvisningen, ikke
KI-formene (AK18) og ikke installasjonen.

| Ordet | Betyr | Merket | Ikke bruk |
|---|---|---|---|
| Trend (T) | kursen mot snittet de siste 50 børsdagene | brikken T +1, T 0, T -1 | «sjekk 1», «MA50» |
| Bevegelse (B) | dagens endring mot hvor mye aksjen vanligvis svinger | brikken B | «sjekk 2», «standardavvik» |
| Interesse (I) | volumet mot det vanlige | brikken I | «sjekk 3», «median», «medianvolumet», «fortegnet» |
| Positiv | alle sjekkene som slo ut, ga +1 | ↑ Positiv | «opp» om retningen |
| Negativ | alle sjekkene som slo ut, ga -1 | ↓ Negativ | «ned» om retningen |
| Blandet | noen ga +1 og noen -1 | ↔ Blandet | «hver sin vei», «spriker» |
| Ingen | ingen av sjekkene slo ut, styrken er 0 | – Ingen | «uten retning» |
| Ukjent | ingen vurdering for dagen; grunnen står under | – Ukjent | «femte retning» |
| signalstyrke | hvor mange av de 3 sjekkene som slo ut, 0–3 | pillen «3 av 3», «2 av 3»; «1 av 3» som tekst | «hvor kraftig», «summen av tallene» |
| slo ut | ga +1 eller -1 | +1, -1 | |
| Skilte seg ut | signalstyrke 2 eller mer | gul strek i tabellen | |
| gul (strek, ring, ramme, symbol) | 3 av 3; lys gul strek ved 2 av 3 i tabellen | | «oransje» om 3 av 3 |
| «i ettertid» | signalet for dagen ble regnet ut senere fra kursene, ikke samme kveld; ingen KI-tekst | merket «i ettertid», stiplet ramme | |
| ikke vurdert | en børsdag uten lagret vurdering | «– ikke vurdert» | |
| Min liste | aksjene med gul stjerne | ★ | |
| Dine egne aksjer | aksjene du har lagt til selv, opptil 18 i alt | «Egen» | |
| Utenfor målingen | omsettes for under 32 MNOK om dagen, eller ikke målt; «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» | grått merke | «mindre sikkert», «Signalet er målt på» |
| teller like mye | uten vekt i en sum eller et snitt | | «uten vekt», «uten vekting» |
| det vanlige | medianen eller de vanlige svingningene, i appens tekster; tallene står i `docs/hjelp.md` | | |
| Trykk | å velge en lenke, knapp eller dag | | «Klikk» |
| Vis dagen | knappen ved datofeltet | | «Velg dag» |
| siste børsdag | siste dag med kurser i dataene | | «i går» om noe annet enn knappen |
| hovedindeksen | OSEBX, i demoen DEMIX | stiplet linje | |
| kursen justert for utbytte | kursen EODHD har regnet om bakover ved utbytte | | |

### Avvikslista

Hvert sted der omvisningen, hjelpetekstene, boksene «Slik leser du …»,
`docs/hjelp.md` eller forklaringene under grafene sier noe ulikt eller bruker
faguttrykk. **44 steder: 31 lave, 10 middels og 3 bare ført opp** (KI-formene).
K betyr at 8.39 rører samme fil eller tekst (se «Kollisjoner med 8.39»), og at
stedet bygges på main etter 8.39.

| Nr | Sted | Står i dag | Forslag | Grad |
|---|---|---|---|---|
| O1 | `hjelpetekster.py` 322, `selskap` | «Klikk på et selskapsnavn …» | «Trykk på et selskapsnavn …» | lav |
| O2 | `hjelpetekster.py` 323, `selskap` | «Klikk på «Selskap» for å sortere …» | «Trykk på «Selskap» …» | lav |
| O3 | `hjelpetekster.py` 339, `boersometeret` | «Klikk på en rute for å se aksjen.» | «Trykk på en rute …» | lav, K |
| O4 | `hjelpetekster.py` 467–470, `historikken` | «… «i ettertid» er regnet senere …», «Klikk på en dag med kurs …» | «Trykk på en dag med kurs …», og «i ettertid» med ordene fra AK1; høyst 50 ord | lav |
| O5 | `hjelpetekster.py` 376–378, `boersometer_endring` | «gjennomsnittet av endringen … uten vekt» | «snittet av endringen for aksjene i bransjen som har kurs, og de teller like mye» | lav, K |
| O6 | `hjelpetekster.py` 386, `boersometer_volum` | «dagens volum delt på medianen for de 20 børsdagene før» | «dagens volum mot det vanlige de 20 børsdagene før» | lav, K |
| O7 | `hjelpetekster.py` 401–403, `hovedindeksen` | «… større endring enn indeksen, slik tallene vises, og lik teller ikke.» | «… som steg mer eller falt mindre enn indeksen, med tallene slik de står. Lik teller ikke.» (regelen i FR-104 står) | lav |
| O8 | `hjelpetekster.py` 634–636, `ukjent` | «Det er ikke en femte retning: «Ingen» betyr …» | «… og grunnen står under signalstyrken. «Ingen» betyr at sjekkene ble regnet, men ingen slo ut.» | lav |
| O9 | `hjelpetekster.py` 690–692, `bevegelse` | «Slår ut over 1 standardavvik.» | «Slår ut når endringen er større enn aksjen vanligvis svinger.» (grensen står i `docs/hjelp.md` 194) | lav |
| O10 | `hjelpetekster.py` 700, `bevegelse_null` | «innenfor 1 standardavvik» | «innenfor det vanlige» | lav |
| O11 | `hjelpetekster.py` 704–706, `interesse` | «volumet mot medianvolumet …», «1,5 ganger medianen», «fortegnet følger dagens kursendring» | «volumet mot det vanlige de 20 børsdagene før. Slår ut over 1,5 ganger det vanlige. Volum har ingen retning i seg selv, så +1 eller -1 følger dagens kursendring.» | lav |
| O12 | `hjelpetekster.py` 722, `sjekkene` | «Summen teller sjekkene som slo ut, uten vekting.» | «… og de teller like mye.» (omvisningen steg 7 sier «De tre teller like mye.», `omvisning.py` 576) | lav |
| O13 | `hjelpetekster.py` 767–769, `perioden_oversikten` | ««Vis dagen» viser en dag du velger …» | AK7 | lav |
| O14 | `hjelpetekster.py` 799–801, `perioden_boersometeret` | «og «Vis dagen» en dag du velger» | AK7 | lav, K |
| O15 | `hjelpetekster.py` 817, `perioden` | «datoen med «Vis dagen» viser hele siden for en dag» | AK7 | lav, K |
| O16 | `hjelpetekster.py` 910–912, `dine_egne_aksjer` | «Signalet er målt på aksjer som omsettes for over 32 MNOK …» | AK16, spørsmål 16 | lav |
| O17 | `index.html` 298, «Slik leser du signalet» | «Klikk for å se sjekkene …» | «Trykk for å se …» | lav |
| O18 | `index.html` 312, linja ved en valgt dag | «En oransje strek og «3 av 3 siste børsdag» …» | «En gul strek …» (spørsmål 15 i 8.37c) | lav |
| O19 | `boersometer.html` 31, innledningen | «Klikk på en rute for å se aksjen.» | «Trykk …» | lav, K |
| O20 | `boersometer.html` 59, «Slik leser du børsometeret» | «Klikk for å se sjekkene …» | «Trykk …» | lav, K |
| O21 | `boersometer.html` 57, «Slik leser du børsometeret» | «mot medianen for de 20 børsdagene før» | «mot det vanlige for de 20 børsdagene før» | lav, K |
| O22 | `aksje.html` 457, ingressen til «Signalet dag for dag» | «Velg en dag med kurs for å se hele siden …» | «Trykk på en dag med kurs …», som omvisningen steg 17 (`omvisning.py` 836) | lav |
| O23 | `innstillinger.html` 42 | «I demoen er noen skrevet for hånd, og merket slik.» | `DEMO_FOR_HAAND` (AK17) | lav |
| O24 | `valg.py` 131 og 137, `utenfor_tekst`, teksten bak merket (`app.py` 3202 og 678; `title` i `index.html` 64 og `boersometer.html` 118, og synlig på aksjesiden, `aksje.html` 53) | «Signalet er målt på aksjer som omsettes for over 32 MNOK …», «… ikke prøvd på en aksje som omsettes så lite» | spørsmål 17 | middels |
| O25 | `valg.py` 121–122, `omsetningslinje` | «Grensene i sjekkene er målt på aksjer som omsettes for over …» | spørsmål 18 | middels |
| O26 | `omvisning.py` 560–561, steg 7 | kortene «Slo ut opp», «Slo ut ned» | spørsmål 11 | middels |
| O27 | `omvisning.py` 570–571, steg 7 | «de som slo ut, gikk opp», «… gikk ned» | spørsmål 11 | middels |
| O28 | `omvisning.py` 860, steg 17 | «Gul kant: 3 av 3 den dagen.» | spørsmål 10 | middels |
| O29 | `omvisning.py` 775, steg 15 | «Trend: snittet siste 50 dager» (hjelpen: «børsdagene») | spørsmål 19 | middels, K |
| O30 | `aksje.html` 203 og 208, linjenavnet og `aria-label` | «50-dagers snitt (sjekk 1)» | spørsmål 19 | middels, K |
| O31 | `aksje.html` 323, kort forklaring under grafen | «Båndet og søylene viser sjekk 2 og 3.» | spørsmål 19 | middels, K |
| O32 | `aksje.html` 347, «Mer om grafen» | «sjekk 2», «ett standardavvik», «medianvolumet», «sjekk 3», «× medianen» | spørsmål 19 | middels, K |
| O33 | `docs/hjelp.md` 166, «Hva er demoen?» | «du klikker på et selskapsnavn», «Klikker du på et kolonnenavn», «et nytt klikk» | «trykker», «Trykker du», «et nytt trykk» | lav |
| O34 | `docs/hjelp.md` 174, «Hva viser børsometeret?» | «et klikk på ruta», «Klikk på en rute», «uten vekt», «mot medianen» | «trykk», «teller like mye», «mot det vanlige» | lav, K |
| O35 | `docs/hjelp.md` 178, «Hva gjør knappene over hovedindeksen?» | «Velg en dag i feltet og trykk «Vis dagen»», «Med datoen og «Vis dagen»» | som AK6 | lav |
| O36 | `docs/hjelp.md` 182, «Hva sa appen om en aksje tidligere?» | «Klikk på en dag med kurs», «i pillen med oransje ring» | «Trykk …», «med gul ring»; forklaringen og grensen bakover (AK1–AK3) | lav |
| O37 | `docs/hjelp.md` 194, «Hva er båndet og søylene i kursgrafen?» | «sjekk 1/2/3», «standardavvik», «medianvolumet» | spørsmål 19 | middels, K |
| O38 | `docs/hjelp.md` 228, «Hva er «Innstillinger»?» | siterer «I demoen er noen skrevet for hånd …» | AK17 | lav |
| O39 | `docs/hjelp.md` 232, «Hva er «Mine notater»?» | «dagen du har valgt med «Vis dagen»» | «dagen du har valgt i datofeltet» | lav |
| O40 | `docs/hjelp.md` 246, «Hvordan følger jeg andre aksjer?» | «når du klikker på en bransje», «fordi signalet bare er målt på aksjer som omsettes mer», «Med «Vis dagen»» | «trykker», «fordi grensene i sjekkene er satt ut fra aksjer som handles mer» (15:36: «Samme setning overalt … hjelpen»), «Med en dag valgt i datofeltet» | lav |
| O41 | `docs/hjelp.md` 254, «Hva betyr «ikke i lista»?» | «Med «Vis dagen» for en dag …» | «Med en dag valgt i datofeltet …» | lav |
| O42 | `ki_formene.py` 92, KI-formen for de siste 20 | «uten retning» (tabellen: «Ingen») | bare ført opp; KI-oppsettet viser pillen «Ingen» (`ki_oppsett.py` 243) | ført opp |
| O43 | `ki_formene.py` 56, `MERKET` | «Grensene er ikke målt på denne aksjen.» (15:36: «satt ut fra aksjer som handles mer») | bare ført opp | ført opp |
| O44 | `docs/hjelp.md` 200, om KI-teksten | «positivt, negativt, blandet og uten retning» | står, fordi den beskriver KI-formen | ført opp |

## Testene

Nye testfiler, hver test med en docstring som begynner «Ville feilet hvis …».
Testene bruker demoen og en testbase under `tmp_path` (regel 22) og gjør ingen
nettkall (AD-8). Nettlesertesten bruker Edge eller Chrome uten hode, som
`tests/test_hjelpefeltet.py`. Testene skrives og kjøres før byggingen, og
antallet som feilet, føres under «Det som ble gjort».

| AK | Testfil | Ville fanget |
|---|---|---|
| 1 | `test_dag_for_dag_8_42.py` | en kalender uten forklaring, et merke i kalenderen som mangler i forklaringen, eller setningen fra del 1 som ikke står ordrett |
| 2, 3, 4 | `test_dag_for_dag_8_42.py` | «‹» i første måned med signal (demoen: mars 2026), linja med en dato eller et år skrevet inn, en rad som er borte fra basen, eller en feilside for `?maaned=` før signalet |
| 5 | `test_dag_for_dag_8_42.py` | en side av de fire uten linja ved en dag før signalet, eller linja ved en dag etter |
| 6 | `test_dag_for_dag_8_42_nettleser.py` | en side som ikke går til dagen etter et valg i kalenderen, en visning for hvert tastetrykk, eller «Vis dagen» som ikke virker uten skript |
| 7 | `test_dag_for_dag_8_42.py` | «Vis dagen» viser … i en av de tre tekstene, eller over 50 ord |
| 8 | `tests/test_omvisningen_8_37c.py` (`ORDRETT`), uendret | en endret tekst i steg 10 eller 17 uten svar |
| 9 | `tests/dokumenttestene.py` (som for 8.41) | FR-101 eller FR-201 med «Vis dagen» som eneste vei, eller ingen datert linje |
| 10–12 | `test_ferdig_liste_8_42.py`, `test_dag_for_dag_8_42.py` | «Bruk denne lista», en aksje som fjernes uten navn, et notatkort som ikke nevnes |
| 13, 14 | `test_ordlista_8_42.py`, `tests/test_hjelpetekster.py` | et ord ordlista har valgt bort på en side, i en hjelpetekst, i omvisningen eller i appens deler av `docs/hjelp.md` |
| 15 | `test_ordlista_8_42.py` | den gamle teksten på et lavt sted i avvikslista |
| 16 | `test_ordlista_8_42.py` | 18 eller 32 skrevet inn (testen bytter `TAK` og `GRENSE_MNOK`) |
| 17 | `test_ordlista_8_42.py` | den korte setningen i demoen, eller setningen i den ekte versjonen |
| 18 | `tests/test_ki_dagen.py`, `tests/test_ki_modell.py` | en endring i formene eller prompten |

### Eldre tester som må endres

Talt med søk, ikke lest én for én:

- **Pilene:** `tests/test_historikken.py` 303–307 og 309–318 låser «‹ desember
  2025» og pilene ut fra kursserien. De sa det motsatte av del 1, og endres med
  en linje om svaret.
- **«Klikk»:** `tests/test_app.py` 2349 («Selskapsnavnet Klikk for å se …»),
  `tests/test_boersometer.py` 1070 (K).
- **U144:** `tests/test_ferdige_lister.py` 187 og
  `tests/test_foelg_en_aksje_8_22.py` 439 («Bruk denne lista»).
- **Spørsmål 43:** `tests/test_de_smaa_tekstene_8_38.py` 901.
- **«Vis dagen»:** testene som sjekker knappen
  (`tests/test_aksjesiden_8_20a.py` 179–188,
  `tests/test_periodevalget_min_liste_boersometer.py` 209–210 og 230–231,
  `tests/test_app.py` 3598–3599 og 3663–3664) står, fordi knappen blir stående.
- **Omvisningen:** bare ved ja på spørsmål 10 eller 11:
  `tests/test_omvisningen_8_37c.py` 285 og `ORDRETT` for steg 7.

## Avtrykkene og bildene

Alle avtrykkene bak bildene tar med `src/templates/_*.html` og
`src/static/*.js` og `*.css` (`tests/test_docker.py` 2613–2630), og
`MALENE_BAK_BILDET` (1008–1045) har `hjelpetekster.py`, `omvisning.py`,
`perioder.py` og `valg.py`. Endringen i `_perioder.html` og `hjelp.js` (AK6)
endrer derfor alle disse, og de regnes ut på nytt i samme commit som endrer
filene:

- `AVTRYKK_BAK_BILDET` (1500)
- `AVTRYKK_BAK_AKSJESIDEN` (2084)
- alle 18 i `AVTRYKK_BAK_DE_NYE_BILDENE` (2567–2588)

Uendret: `AVTRYKK_AV_BILDENE` (2753, bare hvis `docs/appen/bilder.md` endres),
`AVTRYKK_I_PILENE` (5011) og `AVTRYKK_I_KOM_I_GANG` (5078), fordi pilene og
installasjonen ikke endres, og `AVTRYKK` i `tests/test_ki_dagen.py` 312 og
`tests/test_ki_modell.py` 75 (AK18).

**Bildene der boksene er avbildet, tas på nytt** (del 2, steg 2), fra demoen,
med fremgangsmåten i `SLIK_TAS_BILDET`, `SLIK_TAS_AKSJESIDEN` og
`SLIK_TAS_DE_NYE_BILDENE`:

| Bilde | Hva som er endret i bildet |
|---|---|
| `docs/appen/signalet-dag-for-dag-demo.png` | forklaringen over kalenderen, pilene og linja (AK1–AK3); tatt av `?maaned=2026-09`, så en tidligere måned trengs for å vise linja (spørsmål 24) |
| `docs/appen/oversikten-topp-demo.png`, `docs/appen/oversikten-demo.png`, `docs/appen/mobil/oversikten-390-demo.png` | «Slik leser du signalet», «Trykk» (O17) |
| `docs/appen/boersometeret-demo.png`, `docs/appen/mobil/boersometeret-390-demo.png` | «Slik leser du børsometeret» (O19–O21), etter 8.39 |
| `docs/appen/innstillinger-demo.png` | setningen fra spørsmål 43 (AK17) |
| `docs/appen/aksjesiden-brfe-demo.png` | ingressen er ikke med i bildet; tas bare hvis bildet endres (avtrykket regnes uansett) |

Bildet av «Er du sikker?» er `docs/skjermene/8-28-er-du-sikker.png`, ikke i
`docs/appen/`; 8.42 får et eget bilde under «Dokumentene».

## Dokumentene

- **`prd.md`** (levende, regel 19) og **`prd-endringslogg.md`** (datert linje
  under «Endringer etter 12.11», 1607): FR-101 418 og 445, FR-201 760, FR-203
  813–814 og 830 (AK9). FR-412 (1267–1305) for «Bytt hele lista» (AK10) og
  FR-415 (1354–) for U142, hvis svaret endrer siden. FR-104: spørsmål 12.
- **`docs/hjelp.md`** (levende): O33–O41, og «Hva sa appen om en aksje
  tidligere?» (182) med forklaringen og grensen bakover. «Hva er de ferdige
  listene?» (250) med «Bytt hele lista».
- **Omvisningen:** ingen endring utenom AK8.
- **`docs/skjermene.md`:** ny del «### 8.42 Dag for dag, U144 og ordlista» etter
  8.38, med bildet av kalenderen og bildet av «Er du sikker?». Linja 598 om
  8.20a står (spørsmål 23).
- **Ordlista** der spørsmål 1 sier, med frontmatter som `prd.md` (regel 4), og
  lenke i «Dokumentene» i `README.md` (regel 19). `designregler.md` §4 (100–)
  får en datert linje om at ordlista står der.
- **`designregler.md` §2** (38, 41): datert linje om at en dag valgt i
  kalenderen vises med en gang, og at «Vis dagen» står.
- **`ux-designs/ux-G74-lund-osen-2026-11-22/EXPERIENCE.md`** 148 («Bruk denne
  lista») og 177 (datofeltet med «Vis dagen»): Rettet-linjer.
- **`docs/ux-logg.md`:** U142 (808) og U144 (810) får statusen «bygget i 8.42»,
  eller svaret.
- **`epics.md`** og **`sprint-status.yaml`:** 8.42 har verken blokk eller linje
  (søkt på «8.42» og «8-42»; bare kommentarer i `sprint-status.yaml` 282–284 og
  i blokken for 8.38). Blokken og linja føres når storyen bygges.
- **`docs/kvalitetssikring.md`:** radene når storyen er done.
- **`README.md`** 100 («Periodene i kursgrafen med «Vis dagen» …») står,
  fordi knappen står.

## Kollisjoner med 8.39

8.39 (kursgrafen, graftittelen og Børsometer, med steg 15 i omvisningen)
skrives på grenen `story-8-39-kursgrafen`, som ved skrivingen står på
`13408622` uten egne commits og uten spesifikasjon i arbeidskopien. Hva 8.39
endrer, er derfor lest bare av instruksjonen kl. 19:10, steg 4
(`2026-12-10.md` 279), og PRD-sjekken punkt 8 (FR-202 og FR-206). 8.42 bygges
etter at 8.39 er flettet, og de stedene under rebaseres på 8.39 før byggingen.
Ingenting av det er rørt her.

1. **Børsometer** (`boersometer.html`, `boersometer.py`): O19–O21 («Klikk»,
   «medianen»), linja ved en dag før signalet (AK5, ved 70–75), og
   hjelpetekstene `boersometeret`, `boersometer_endring`, `boersometer_volum`
   og `perioden_boersometeret` (O3, O5, O6, O14). Også `docs/hjelp.md` 174
   (O34) og testen i `tests/test_boersometer.py` 1070.
2. **Forklaringene under kursgrafen** (`aksje.html` 184–360): «sjekk 1/2/3»,
   «standardavvik» og «median» (O30–O32, spørsmål 19) og `docs/hjelp.md` 186
   og 194 (O37). 8.42 legger forslaget fram og venter på 8.39.
3. **Graftittelen og periodevalget på aksjesiden** (`aksje.html` 184–186): AK5
   og AK6 rører periodevalget ved siden av tittelen, og hjelpeteksten
   `perioden` (O15) står ved kursgrafen. Forslaget er å sette linja ved
   «Siden viser … ikke siste børsdag» (`aksje.html` 23), ikke ved grafen
   (spørsmål 5).
4. **Steg 15 i omvisningen** (`omvisning.py` 766–791): røres ikke; O29 er et
   spørsmål. `ORDRETT` i `tests/test_omvisningen_8_37c.py` har steg 10 og 17
   (8.42) og 15 (8.39) i samme ordbok.
5. **`hjelpetekster.py`**: 8.39 endrer trolig `grafen` og `utbyttejustert`
   (rådets liste: «Følger steg 15 og «U» i 8.39»); 8.42 endrer andre nøkler i
   samme fil.
6. **Felles filer som begge legger til i:** `prd.md` (FR-201 for 8.42 og
   FR-202, FR-206 og FR-106 for 8.39), `prd-endringslogg.md`, `docs/hjelp.md`,
   `docs/skjermene.md`, `docs/ux-logg.md`, `epics.md`, `sprint-status.yaml` og
   avtrykkene i `tests/test_docker.py`, som regnes ut på nytt etter at 8.39 er
   flettet inn.

### Løst mot det 8.39 har gjort (10.12)

8.42 er bygget oppå grenen for 8.39, flettet inn to ganger med merge, ikke
rebase, fordi grenen er pushet: `cd4e2bfb` i `9b02b633` og `5a595247` (PR #214,
ingen flere commits i kveld) i `7a637ff6`. Lest i `spec-8-39-kursgrafen.md`
(«Det som ble gjort» og «Til gruppen før flettingen») og i koden på grenen.
Kollisjonene er løst mot 8.39, ikke mot main:

1. **Børsometer.** 8.39 har ny overskrift og linje under (`boersometer.py`,
   `boersometer.html` 24–34) og la overskriften inn i første setning av
   `boersometeret`. «Klikk på en rute» i `boersometeret` (O3), «Klikk» og
   «mot medianen» i boksen (O19–O21), `boersometer_endring` (O5),
   `boersometer_volum` (O6) og `perioden_boersometeret` (O14) var ikke rørt av
   8.39, og er rettet her oppå 8.39 sin tekst. Linja ved en dag før signalet
   står under periodevalget (AK5), etter beskjeden.
2. **Forklaringene under kursgrafen (spørsmål 19).** **Ferdig i 8.39:**
   navnet «{n}-dagers snitt (Trend)» i grafen og etiketten for skjermleseren
   (O30), og den korte linja «Båndet og søylene viser Bevegelse og Interesse.»
   (O31). Det som sto igjen, er «Mer om grafen» (O32: «sjekk 2 (Bevegelse)»,
   «ett standardavvik», «medianvolumet», «sjekk 3 (Interesse)», «× medianen»),
   steg 15 i omvisningen («snittet siste {n} dager», O29) og `docs/hjelp.md`
   194 (O37). De er rettet her, med «det vanlige» som stemmer med svaret på
   8.39 sp. 8, «Mørk strek: vanlig volum de 20 børsdagene før» (presiseringen
   i svaret 10.12 kl. 20:05). Tallene står i `docs/hjelp.md`.
3. **Graftittelen og periodevalget.** 8.39 flyttet ikke periodevalget. Linja
   ved en dag før signalet står i linja øverst på aksjesiden (spørsmål 5),
   ikke ved grafen.
4. **Steg 15.** Bare «dager» → «børsdagene» i Trend-raden (O29); resten er
   8.39 sitt og står.
5. **`hjelpetekster.py`.** 8.39 tok setningen om T, B og I ut av `grafen` igjen
   (`cfee6665`, 60 ord i vinduet), og rørte ikke `utbyttejustert`. 8.42 rører
   ingen av dem.
6. **Felles filer.** Avtrykkene er regnet ut på nytt oppå 8.39, med
   historikklinjer «Story 8.42, …». `prd.md` og `prd-endringslogg.md` har 8.39
   sine linjer først, og 8.42 sin under.

## Størrelsen og delingen

Anslag, ikke målt: 1 500–2 500 linjer i kode og tester, og en ny
nettlesertest. **Forslag: tre PR-er** (spørsmål 22): (1) dag for dag og
datovalget, AK1–AK9; (2) U144, U142 og «1 egen», AK10–AK12; (3) ordlista,
AK13–AK18. AK19 og AK20 gjelder alle tre. Hver PR får én runde med fire roller
etter regel 25 og flettes låst til head-en når CI er grønn, utenom pausene om
kvelden (del 2, steg 2).

## Spørsmål til gruppen

Hvert spørsmål har en grad, et forslag og et alternativ. Middels står åpne til
gruppen har svart (regel 25). De lave bygges med forslaget etter den stående
regelen 08.12 kl. 21:43. Der det var usikkert om et spørsmål var lavt, står det
som middels.

1. **Hvor ordlista står (lav; AK13).** Del 2 gir valget «i ux-logg.md eller en
   egen fil». `designregler.md` §4 (100–160) har alt en ordliste fra 01.10, med
   linjer som ikke lenger gjelder (for eksempel «Velg dag» og «Kolonnehodet
   sier «i går»»). *Forslag:* en egen fil, `docs/ordlista.md`, med frontmatter
   som `prd.md` og status `aktiv`, levende som `docs/hjelp.md` (teksten rettes
   der den står), lenket i «Dokumentene» i README-en, og en datert linje i §4
   som peker dit. Testen i AK14 leser «Ikke bruk» derfra. *Alternativ:* en ny
   del nederst i `docs/ux-logg.md`, uten lenke i README-en.
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
2. **Hva er første dag med signal (lav; AK2, AK3).** *Forslag:* første dag med
   en rad med vurdering, kveld eller i ettertid, for aksjen siden viser. En
   rad med grunn teller ikke, fordi den ikke har et signal. *Alternativ:* første
   rad med vurdering eller grunn, som «Signalet er lagret fra …» under grafen
   (`app.py` 2552).
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
3. **Første dag på sidene med hele lista (middels; AK5).** Oversikten, Min liste
   og Børsometer viser mange aksjer, og en egen aksje kan ha signal fra senere
   enn de andre. *Forslag:* linja bruker den tidligste første dagen blant
   aksjene i lista, og står når dagen som er valgt, er før den. En rad for en
   aksje med signal fra senere står med «– ikke vurdert» og fotnoten som før.
   *Alternativ:* linja står når minst én rad i tabellen er før sin egen første
   dag, med den seneste datoen.
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
4. **Linja i demoen (middels; AK3).** I demoen starter de oppdiktede kursene
   02.01.2026 (`demo.py` 129) fordi demoen er laget slik, ikke på grunn av
   kontoen. *Forslag:* samme linje i begge versjonene, fordi den sier hva appen
   krever; demostripa sier alt at tallene er oppdiktet. *Alternativ:* i demoen
   en setning til, «I demoen starter de oppdiktede kursene 02.01.2026.», med
   datoen fra `demo.FOERSTE_DAG`.
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
5. **Hvor linja står (lav; AK3, AK5).** *Forslag:* i kalenderen under
   månedspilene, der «‹» mangler; på oversikten og i Min liste under
   periodevalget, der `periodebeskjed` står (`index.html` 310 og 201); på
   Børsometer under periodevalget (71, K); og på aksjesiden i linja øverst
   «Siden viser … ikke siste børsdag» (`aksje.html` 23), ikke ved grafen.
   Teksten står i én delmal. *Alternativ:* under fotnoten «ikke vurdert», som
   står på alle tre sidene (`_fotnote_ikke_vurdert.html`).
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
6. **En måned før første signal i adressen (lav; AK4).** *Forslag:* `?maaned=`
   for en måned før første signal viser måneden som før (ingenting fjernes),
   uten «‹», med linja. *Alternativ:* som en måned utenfor kursserien:
   måneden for dagen og en beskjed (`historikk.py` 173–177).
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
7. **En aksje uten en eneste vurdering (lav).** Varde Systemer i demoen har
   ingen (`aksje.html` 464, «Signalet er ikke regnet ennå»). *Forslag:* pilene
   som i dag, ut fra kursserien, og ingen linje, fordi det ikke finnes noen
   første dag. *Alternativ:* ingen piler.
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
8. **Kalender mot tastatur (lav; AK6).** Nettleseren sier ikke om datoen kom
   fra kalenderen eller tastaturet. *Forslag:* skriptet sender skjemaet ved
   `change` bare når ingen tast er trykket i feltet siden siden ble vist eller
   siden sist, og datoen er gyldig og mellom `min` og `max`. Har man trykket en
   tast, sender Enter eller «Vis dagen». *Alternativ:* `change` med en kort
   pause, som kan gi en visning midt i en dato som skrives.
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
9. **Gul strek i kalenderen bare ved 3 av 3 (lav; AK1).** I tabellen har 2 av 3
   lys gul strek (`docs/hjelp.md` 174), i kalenderen har bare 3 av 3 kanten
   (`stil.css` 900; svaret 09.12 kl. 01:35 på G5). *Forslag:* som nå, og
   forklaringen sier «Gul strek i kanten: 3 av 3 den dagen.» *Alternativ:* lys
   gul strek ved 2 av 3 også i kalenderen, som tabellen.
   *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
10. **Steg 17 «Gul kant» (middels; O28).** Del 1 sier «den gule streken i
    kanten», boksen på oversikten «Gul strek», og omvisningen «Gul kant»
    (`omvisning.py` 860, låst i `tests/test_omvisningen_8_37c.py` 285).
    *Forslag:* «Gul strek: 3 av 3 den dagen. …», resten av setningen som før.
    *Alternativ:* som nå, fordi teksten fra 8.37c står (del 1).
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
11. **Steg 7: «gikk opp» og «Slo ut opp» (middels; O26, O27).** Retningen
    forklares med +1 og -1, ikke opp og ned (`designregler.md` §4, FR-704;
    `markedsoversikt.py` 45–51: «Opp» og «Ned» inviterer til å lese pilen som
    kursbevegelse). Omvisningen steg 7 sier «de som slo ut, gikk opp» og har
    kortene «Slo ut opp» og «Slo ut ned» (`omvisning.py` 560–561, 570–571).
    *Forslag:* «alle som slo ut, ga +1», «alle som slo ut, ga -1», og kortene
    «Slo ut, +1» og «Slo ut, -1». *Alternativ:* som nå (teksten fra 8.37c).
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
12. **FR-104 og «Vis dagen» (lav; AK9, regel 12).** Rådets punkt 9 sier at
    FR-101, FR-104 og FR-201 sier «Vis dagen». I `prd.md` står ordet i FR-101
    (418, 445) og FR-201 (760); FR-104 sier «Med en dag valgt i datofeltet»
    (567), som fortsatt stemmer. *Forslag:* FR-101 og FR-201 rettes, og FR-104
    står. *Alternativ:* FR-104 får samme setning som FR-101.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
13. **U144 etter notatkortet (middels; AK10).** Forslaget i U144 er fra 05.12;
    8.37b (08.12) gjorde notatene om til ett kort per aksje, og bryteren
    «Notater» kan skjule dem. *Forslag:* knappen «Bytt hele lista»; under
    setningen om hva som skjer står aksjene som fjernes, med navnet og
    tickeren, og «har et notatkort, som blir liggende» ved dem som har det, bare
    når «Notater» er på. *Alternativ:* «har notater» ved hver uansett bryteren.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
14. **U142, «Følg» i raden (middels; AK11).** «Følg» står til høyre i tredje
    kolonne uten synlig overskrift (`folg.html` 94, 141), langt under søket.
    *Forslag:* kolonnen får den synlige overskriften «Følg», og knappen står i
    hovedstilen (`knapp hoved`), som «+ Følg en aksje», så den skiller seg ut i
    raden. *Alternativ:* knappen står først i raden, foran navnet.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
15. **«1 egen» / «3 egne» (middels; AK12).** Hva tekstsjekken 05.12 fant, står
    ikke i noen kilde som er lest. På main: «3 egne · appen følger 18 av 18»
    (`_egne.html` 15). To tall står ved siden av hverandre, og «egne» står uten
    substantiv. *Forslag:* «3 egne aksjer · appen følger 18 av 18» og «1 egen
    aksje · …». *Alternativ:* gruppen sier hva som ble funnet 05.12, og
    forslaget skrives etter det.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
16. **`dine_egne_aksjer`: to ordlyder (lav; AK16, regel 12).** Beskjeden 09.12
    kl. 21:10 sier «Grensene i sjekkene er satt for aksjer som handles for over
    32 MNOK om dagen» (`2026-12-09.md` 498). Del 2 sier «samme ord som
    «Utenfor målingen» etter svaret 10.12 kl. 15:36 («… grensene i sjekkene er
    satt ut fra aksjer som handles mer»)». De er enige om «grensene i sjekkene
    er satt». *Forslag:* den nyeste: «Under 32 MNOK om dagen merkes «Utenfor
    målingen»: kan følges, men grensene i sjekkene er satt ut fra aksjer som
    handles mer.» *Alternativ:* ordlyden fra 09.12.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
17. **Teksten bak merket «Utenfor målingen» (middels; O24).** `utenfor_tekst`
    (`valg.py` 126–138, «utdraget 08.11 §2») sier «Signalet er målt på aksjer
    som omsettes for over 32 MNOK om dagen», mens svaret 15:36 sier «Samme
    setning overalt der forklaringen står». *Forslag:* den andre setningen blir
    `UTENFOR_FORKLART`, og målingen med datoen står foran som før.
    *Alternativ:* som nå.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
18. **Linja under «Målt omsetning» (middels; O25).** «Grensene i sjekkene er
    målt på aksjer som omsettes for over 32 MNOK om dagen» (`valg.py` 121–122)
    er gruppens tekst fra 8.38 (AK7). Den sier det samme som 15:36 med andre ord.
    *Forslag:* som nå. *Alternativ:* «satt ut fra aksjer som omsettes for over
    32 MNOK om dagen».
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
19. **«sjekk 1/2/3», «standardavvik» og «median» i grafen (middels; O29–O32,
    O37, K).** Del 2 nevner «sjekk 1» i grafen mot «Trend». Alle stedene er i
    kursgrafen, som 8.39 bygger om. *Forslag:* «Trend», «Bevegelse» og
    «Interesse» med brikkene, og «det vanlige» der median og standardavvik står
    i appen; tallene står i `docs/hjelp.md`. Bygges i 8.42 etter 8.39, med
    rebasen. *Alternativ:* tas i 8.39.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
    Presiseringen i svaret: «Nr. 19 («det vanlige») skal stemme med svaret på
    8.39 sp. 8 («Mørk strek: vanlig volum de 20 børsdagene før»).» Det 8.39 alt
    har gjort, står under «Kollisjoner med 8.39».
20. **«Klikk» i `docs/hjelp.md` (lav; AK14).** «Klikk» står også i
    installasjonen (dobbeltklikk, «Klikk «Mer informasjon»» i Windows,
    `docs/hjelp.md` 12–40, 116). *Forslag:* «Trykk» i appens deler, fra
    «## Demoen» (152); installasjonen står, fordi den beskriver Windows og
    macOS. *Alternativ:* «Trykk» overalt.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
21. **Steg 17 og forklaringen (lav; AK8).** Den nye forklaringen står over
    `ol.uker`, utenfor ringen i steg 17. *Forslag:* ringen og teksten står (del
    1). *Alternativ:* ringen tar med forklaringen.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
22. **Delingen (lav).** *Forslag:* tre PR-er, som under «Størrelsen og
    delingen». *Alternativ:* én PR.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
23. **`docs/skjermene.md` 598 (lav).** Linja beskriver bildet fra 8.20a med
    «Vis dagen». *Forslag:* står, fordi den beskriver bildet fra da, og knappen
    står. *Alternativ:* en Rettet-linje.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.
24. **Bildet av kalenderen (lav).** `signalet-dag-for-dag-demo.png` er tatt av
    `?maaned=2026-09` (`tests/test_docker.py` 2233 og 2606–2609), som ikke viser linja.
    *Forslag:* bildet tas som før av september, og et nytt bilde av mars 2026
    går i `docs/skjermene/` under 8.42. *Alternativ:* bildet tas av mars 2026.
    *Svar 10.12 kl. 20:05 (gruppen, rådet anbefalte det):* som foreslått.

### Nye spørsmål fra byggingen 10.12

Funnet av vakten i AK14 under byggingen (25 og 26) og av hele kodesettet
(27). Alle er middels og står åpne til
gruppen har svart (regel 25). De er ikke bygget, fordi de ville endret
gruppens ord utover svarene 10.12 kl. 20:05, og vakten hopper over dem
(`VENTER_PAA_SVAR` og `SJEKKORTENE` i `tests/test_ordlista_8_42.py`, og
«Unntakene» i `docs/ordlista.md`).

25. **Ordlista mot to eldre tekster (middels; AK14).** Ordlista har «hver sin
    vei» under «Ikke bruk» for Blandet og «Signalet er målt på» for «Utenfor
    målingen». To tekster som gruppen har godkjent før, bruker dem:
    omvisningen sier «De dro hver sin vei» om Blandet (`omvisning.py` 262, 373
    og 597, steg 2 og 7, fra 8.37c), og «Følg en aksje» sier «Det er under de
    32 MNOK signalet er målt på, så den merkes «Utenfor målingen».» og «Det er
    over de 32 MNOK signalet er målt på.» (`folg.html` 53, utdraget 08.11).
    Avvikslista hadde dem ikke. *Forslag:* omvisningen sier «noen ga +1 og
    noen -1», som ordlista, og `folg.html` 53 «Det er under de 32 MNOK
    grensene i sjekkene er satt ut fra, så den merkes «Utenfor målingen».» og
    «Det er over de 32 MNOK grensene i sjekkene er satt ut fra.» *Alternativ:*
    tekstene står, og ordlista får dem som unntak.
    *Svar 11.12 kl. 11:20 (gruppen, rådet anbefalte det):* «rett etter
    ordlista. Blandet i omvisningen får ordlistas ord. «Følg en aksje» får
    setningen fra 10.12 kl. 15:36: «... grensene i sjekkene er satt ut fra
    aksjer som handles mer». Tekstene i «Til gruppen før flettingen».»
26. **Kortene for sjekkene på aksjesiden (middels; AK14).** Kortene under
    «Hvorfor signalet ble» (FR-706) sier «Sjekk 1», «Sjekk 2» og «Sjekk 3»
    (`aksje.html` 130–132), «Dagens volum mot medianvolumet …»
    (`aksjedetalj.py` 137), «En endring større enn ett standardavvik …» (146)
    og «Mer enn 1,5 × medianen …» (147), og «Målt mot» har «… standardavvik»,
    «medianvolumet … er 0» og «volum 4,95 × medianen» (`signalberegning.py`
    158, 172 og 174). Ordlista har alle ordene under «Ikke bruk», men
    avvikslista tok bare med kursgrafen (spørsmål 19). Teksten i
    `signalberegning.py` lagres med vurderingen, og det er ikke slått opp om
    KI-grunnlaget leser den (AK18). *Forslag:* «Sjekk 1–3» står, fordi
    nummeret er kortets; «det vanlige» i `hva_den_maaler` og `regelen`
    (`aksjedetalj.py`); «Målt mot» står med tallene, fordi det er tallet
    sjekken ble avgjort av, og ordlista får det som unntak. *Alternativ:* alt
    rettes til «det vanlige», etter en sjekk av at KI-formene og avtrykkene
    står.
    *Svar 11.12 kl. 11:20 (gruppen, rådet anbefalte det):* «slå opp først om
    teksten i kortene (FR-706, signalberegning.py) går inn i grunnlaget for
    KI-teksten eller kontrollen. Gjør den det: la stå, før det som kjent avvik
    i docs/ordlista.md. Gjør den det ikke: rett bare det som vises, etter
    ordlista. Si hva du fant.»
    *Slått opp 11.12 kl. 11:30 (lest i koden på grenen):* teksten går ikke
    inn i grunnlaget eller kontrollen. `ki_grunnlag.ki_grunnlag`
    (`ki_grunnlag.py` 117–178) bygger grunnlaget bare av fortegnene
    (`sjekk.verdi` eller `Vurdering.trend/bevegelse/interesse`), styrken,
    retningen, merket «Utenfor målingen», hovedindeksen og aksjen (fra
    `Dagsbilde`) og antallene i mønstrene; `Sjekk.forklaring` leses ikke.
    `dagsgrunnlag.py`, `ki_prompt.py` og `ki_kontroll.py` importerer bare
    konstanter fra `signalberegning.py` (`dagsgrunnlag.py` 48, `ki_kontroll.py`
    142), og kontrollen sammenligner KI-teksten med grunnlaget, ikke med
    kortene. Teksten lagres heller ikke: basen har bare tallene
    (`VURDERINGSKOLONNER`, `lagring_sqlite.py` 351–363), og
    `signalberegning.sjekker_fra` (262–291) lager «Målt mot» på nytt av dem
    når siden vises, som `_trendforklaring` sier (138). Det som står over,
    «Teksten i `signalberegning.py` lagres med vurderingen», var feil. Derfor
    er bare det som vises, rettet etter ordlista (se «Til gruppen før
    flettingen»).
27. **Steg 17 i omvisningen ved 1920 × 1080 (middels; AK1, spørsmål 21).**
    Funnet av hele kodesettet 11.12 kl. 00:38. Forklaringen over kalenderen
    står mellom linja om 3 av 3 det siste året og pilene, som AK1 sier.
    Steg 17 har en liten ring ved den linja og den store ringen rundt
    `ol.uker` og «‹Måned› samlet» (8.38, AK45). Med forklaringen imellom
    får den lille ringen ikke plass, og den store går under boksen nederst,
    så «… samlet» er dekket (`test_ringene_og_knappene[3-1920-1080]`: «ring
    under boksen»). Ved 1366 × 768 sto testen. Ikke rettet, fordi det
    endrer omvisningen fra 8.37c og 8.38 eller plasseringen i AK1.
    *Forslag:* steg 17 tar ikke med den lille ringen ved linja om 3 av 3
    (`omvisning.py`, `ringer` for steg 17), så siden rulles til kalenderen.
    *Alternativ:* forklaringen står under pilene, rett over ukene, og den
    store ringen i steg 17 tar den med.
    *Svar 11.12 kl. 11:20 (gruppen, rådet anbefalte det):* «forklaringen over
    kalenderen (AK1) står. Flytt boksen og ringen i steg 17 så «... samlet» og
    ringen synes på alle skjermstørrelsene testen bruker, også 1920 x 1080.»

**Vaktene.** *Svar 11.12 kl. 11:20 (gruppen, rådet anbefalte det), steg 2:*
«Vaktene: rett vakten, ikke teksten.
- «bør» skal treffe som eget ord, ikke inne i «børsdagene». «Mørk strek: vanlig
  volum de 20 børsdagene før» kommer tilbake (svaret på 8.39 sp. 8), og
  «dagene før» tas bort der det ble endret.
- «handl»: bare «handles mer» og «handles lite» slipper gjennom; råd som
  «handle nå» eller «bør handle» skal fortsatt stoppes.
- Begge endringene får test som feiler først, også en test som viser at vakten
  fortsatt stopper et råd. Står endringen i 8.39 (PR #214), rett den der før
  8.39 flettes.»

### Nytt spørsmål fra flettingen 11.12

28. **«Med «Vis dagen»» i tekstene fra 8.39 (lav).** 8.42 skrev «Med datoen og
    «Vis dagen»» om til «Med en dag valgt i datofeltet», fordi en dag valgt i
    kalenderen vises med en gang, og «Vis dagen» står for tastaturet og uten
    skript (AK6, AK7, FR-101). Tre tekster som 8.39 skrev 11.12 (T5 og
    spørsmål 4, gruppens svar kl. 12:15), sier fortsatt «Vis dagen» om å vise
    en tidligere dag: «Med «Vis dagen» sier linja det samme for den dagen, …»
    (`docs/hjelp.md` 174), «Med «Vis dagen» står grunnene for dagen, …»
    (`prd.md` 615, FR-106) og «… står ved alle knappene unntatt «Vis dagen»,
    der kortene øverst har dagen.» (`prd.md` 783, FR-201). Ingen av dem er
    feil, fordi knappen står, men de bruker et annet ord enn 8.42 for det
    samme. Ikke rettet, fordi det endrer tekster gruppen godkjente kl. 12:15.
    *Forslag:* «Med en dag valgt i datofeltet …» i alle tre, og en datert
    linje i endringsloggen for PRD-en. *Alternativ:* tekstene står.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått (lav). Bygget: se «Etter svaret 11.12 kl. 20:20».

## Tilleggene 11.12 kl. 17:29–17:50

Gruppen brukte den ekte versjonen etter 8.39 og sendte seks tillegg til 8.42,
alle etter rådets råd. De bygges i rekkefølge i samme PR (#215). Hvert tillegg
får en test som skrives først og feiler mot koden fra før.

### Tillegg A: merkene og ikonene i boksene (kl. 17:29)

Ordrett: «Steg 1.
- Merkene inne i teksten (+1, 0, -1, 2 av 3, 3 av 3, Blandet og de andre) får én og samme lave høyde, ikke høyere enn linja, med samme form og farge som i tabellen. Linjeavstanden i boksen blir jevn.
- Ikonene i kolonnen til venstre får samme størrelse, ramme og stil.
- Gjelder alle boksene «Slik leser du ...» (oversikten, aksjesiden, børsometeret, Min liste) og samme merker i hjelpen bak «?».
- Ingen tekst endres her; «Klikk» -> «Trykk» følger ordlista som før.
Steg 2. Test som feiler først: en nettlesertest måler at merkene i boksen har samme høyde, og at avstanden mellom linjene er lik, ved 390, 1280 og 1920 bredde. Bilde av boksen før og etter legges ved «Til gruppen før flettingen». 8.42 flettes lørdag som før.»

Slått opp: boksene er «Slik leser du signalet» (`index.html` 289, på
oversikten og i Min liste på oversikten, `/?vis=min`), «Slik leser du
børsometeret» (`boersometer.html` 56) og forklaringen over kalenderen på
aksjesiden (`ul.dagforklaring`, AK1). Siden `/min-liste` har ingen slik boks;
der måles hjelpen bak «?». Merkene er `.brikke`, `.retningspille` og `.pille`
fra `_brikker.html`; «1 av 3» er tekst (`.styrketall`), som i tabellen.

- **AKA1** Hvert merke i boksene og i hjelpen bak «?» er like høyt, på alle
  sidene og i begge versjonene, og ikke høyere enn linja.
- **AKA2** Avstanden mellom grunnlinjene i hver rad i boksene og i hvert
  avsnitt i hjelpen er lik, og avstanden fra rad til rad i hjelpen er lik.
- **AKA3** Ikonene i kolonnen til venstre har samme bredde, høyde, hjørner,
  bakgrunn og ramme.
- **AKA4** Ingen tekst endres.
- **AKA5** Testen er `tests/test_merkene_i_boksene_8_42_nettleser.py`, ved
  390, 1280 og 1920 px, i demoen og i den ekte versjonen.
- **AKA6** Bildene `_bmad-output/implementation-artifacts/8-42-boksen-foer.png` og
  `8-42-boksen-etter.png` (oversikten, 1280 px, demoen).

### Tillegg B: kildelinja under overskriften (kl. 17:33)

Ordrett: «Den grå kildelinja under overskriften skrives likt overalt, med ukedag, som på Børsometeret etter 8.39: «Oslo Børs · torsdag 10.12 · 18 aksjer». Oversikten har i dag «Oslo Børs · 10.12 · 18 aksjer». Finn alle sider med en slik linje, gjør dem like, før formen i docs/ordlista.md, og test som feiler først. Den grå, mindre skriften står som i dag.»

Slått opp (`p.meta` i malene): oversikten og Min liste der (`index.html` 269,
«{børs} · {dato} · {n} aksjer»), Børsometer (`boersometer.html` 34, «{børs} ·
{ukedag} {dato} · {n} aksjer i {m} bransjer») og aksjesiden (`aksje.html` 64,
«{børs} · {dato}»). Siden `/min-liste` har ingen slik linje.
`aksje_uten_kurser.html` 23 har bare børsen, uten dag, og demoens
investorside og EODHD-side har en annen linje (bransjen, steget); de endres
ikke.

- **AKB1** Linja er «{børs} · {ukedag} {dd.mm}», og «· {n} aksjer» der siden
  teller aksjer, laget av én makro (`_kildelinje.html`), med ukedagen fra
  filteret `ukedag`, som Børsometer.
- **AKB2** Børsometer beholder «i {m} bransjer» etter antallet.
- **AKB3** Den grå, mindre skriften (`p.meta`) står.
- **AKB4** Formen står i `docs/ordlista.md`.
- **AKB5** Testen sjekker linja på oversikten, Min liste på oversikten,
  Børsometer og aksjesiden, i demoen og i den ekte versjonen.

### Tillegg C: datoen i graftittelen og «Kurs (justert)» (kl. 17:38)

Ordrett: «- Graftittelen på aksjesiden: datoen («torsdag 10.12») får samme størrelse, skrift og farge som «Kursutvikling, 6 måneder fram til». Linjeskiftet på smal skjerm etter U147 står.
- Navnet på kurslinja blir «Kurs (justert)» i stedet for «Kurs (justert for utbytte)», fordi kursen fra EODHD er justert for både utbytte og splitt, og appen ikke kan skille dem (undersøkelsen 10.12). «Mer om grafen» får én setning om at kursen er justert for utbytte og splitt. Sjekk at FR-407 og testene om ordet «utbytte» fortsatt består, og før ordet i docs/ordlista.md.
Steg 2. Test som feiler først for begge. Tekstene i «Til gruppen før flettingen».»

Setningen om «Mer om grafen» er erstattet av tillegg D (kl. 17:45).

- **AKC1** `span.grafdato` har samme `font-size`, `font-family`,
  `font-weight` og `color` som resten av tittelen, ved 390, 1280 og 1920 px.
  Datoen står fortsatt på egen linje (`display: block`, U147).
- **AKC2** Navnet på kurslinja i grafen og i forklaringen under datoene på
  smal skjerm er «Kurs (justert)». Hjelpen som peker på navnet, følger.
- **AKC3** FR-407: «utbytte» står ikke ved merket for justeringsdagen, og
  testene i `tests/test_justeringsdager_2_6_8_14.py` består.
- **AKC4** `docs/ordlista.md` har «Kurs (justert)» og «justert for utbytte og
  splitt». FR-202 og `docs/hjelp.md` følger, med en datert linje i
  endringsloggen.

### Tillegg D: «Mer om grafen» i rader (kl. 17:45)

Ordrett: «I stedet for ett langt grått avsnitt: vanlig tekststørrelse og tekstfarge, én rad per ting med merket tegnet som i grafen (samme klasser) til venstre, i tre grupper:
- Øverst én linje: «Grafen viser [fra] til [til]. Kursen er justert for utbytte og splitt.»
- Linjene: «Kursen» · T «Trend: snittet de siste 50 dagene. Kurs langt over eller under gir utslag.» · B «Bevegelse: det lyse båndet er vanlig sving de 20 børsdagene før. Kurs utenfor båndet gir utslag.» · stiplet «Hovedindeksen, regnet om så den starter på aksjens kurs. Over den stiplede = bedre enn indeksen.»
- Merkene på kurslinja: «Positiv · signalstyrke 2 eller mer» · «Negativ» · «Blandet» · «Regnet i ettertid · [n] av [m] dager» · «Justeringsdag · [n] det siste året, sist [dato]» (raden bare når grafen har en).
- Volumet: I «Interesse: den gule streken (1,5 × vanlig volum). En søyle over streken gir utslag.» · «Vanlig volum de 20 børsdagene før».
Tallene ({n}, datoene, terskelen 2) regnes av appen som i dag. Ingen «standardavvik», «median» eller «sjekk 2/3» (ordlista). Samme i demoen.
Steg 2. Test som feiler først (radene og merkene finnes, ingen faguttrykk, skriftstørrelse lik brødteksten), nettleserbilde ved 390 og 1280 bredde i «Til gruppen før flettingen».»

Tallene i teksten er de koden bruker: 50 (`MA_VINDU`), 20
(`VOLATILITET_VINDU` og `VOLUM_VINDU`), 1,5 (`VOLUMFAKTOR`) og 2 (`TERSKEL`)
i `signalberegning.py` 31–41. De settes inn fra `Parametre`, ikke som tekst.

- **AKD1** «Mer om grafen» har én linje øverst og tre grupper, «Linjene»,
  «Merkene på kurslinja» og «Volumet», med én rad per ting og merket til
  venstre, tegnet med de samme klassene som i grafen (`grafmerke` fra
  `omvisning.py`, som steg 15 og 16).
- **AKD2** En rad står bare når grafen har det raden forklarer.
- **AKD3** Ingen ord fra «Ikke bruk» i ordlista.
- **AKD4** Skriften i radene har samme `font-size` og farge som brødteksten.
- **AKD5** Bildene `_bmad-output/implementation-artifacts/8-42-mer-om-grafen-390.png` og
  `8-42-mer-om-grafen-1280.png` (demoen).
- **AKD6** Hjelpen, `docs/hjelp.md` og FR-202 følger, med en datert linje i
  endringsloggen.

### Tillegg E: linja «Laget av KI. Regelforklaringen over …» (kl. 17:50)

Ordrett: «Punkt 1: linja «Laget av KI. Regelforklaringen over er det signalet bygger på.» står mellom KI-teksten og sjekkene, og sier «over» om sjekkene, som står under. Sjekk hvilke deler av boksen som er KI og hvilke som er regler, og gjør skillet tydelig: merket «Laget av KI» står ved KI-teksten, og ordet peker riktig vei til regelforklaringen. Prompten, KI-formene og kontrollen (10.16) endres ikke. Test som feiler først; teksten i «Til gruppen før flettingen».»

**Slått opp og målt 11.12 (ikke bygget, spørsmål 31).** Linja står i
`aksje.html` 459 (demoens tekst for hånd, med `merke_for_haand` foran) og 463
(«Laget av KI. …»), rett over KI-teksten i rammen «Signalet forklart». Målt i
Edge uten hode på `/aksje/BRFE` i demoen med KI på, toppen av hver del:

| Del | 390 px | 1280 px |
|---|---|---|
| «Hvorfor signalet ble 3» og kortene for T, B og I (regelforklaringen, FR-602) | 949–2106 | 614–1030 |
| Kursgrafen | (lenger ned) | 1317–1776 |
| Rammen «Signalet forklart» | 3266 | 1957 |
| «Signalet ble slik denne dagen.» og «Samme dag …» (appens setninger) | 3377–3477 | 2032–2084 |
| «Laget av KI. Regelforklaringen over er det signalet bygger på.» | 3502 | 2109 |
| KI-teksten, med den første delen «Sjekkene» og T, B og I som brikker | 3548–4426 | 2137–2699 |
| «Signalet bygger bare på kurs og volum i sjekkene over, …» | 4464 | 2737 |

Regelforklaringen står altså **over** rammen, så «over» peker riktig vei i
begge bredder. Det som står under linja, er KI-teksten selv: `ki_oppsett.py`
62 setter overskriften «Sjekkene» over KI-setningene om T, B og I, med
brikkene fra tabellen (8.38, AK33–AK37). Det er trolig det som ble lest som
sjekkene. «Under» ville pekt feil vei. Linja står ikke i prompten, i
KI-formene eller i kontrollen, og ikke i avtrykkene i `test_ki_dagen.py` og
`test_ki_modell.py`. Den er låst i `test_demo_ki.py` 357–361,
`test_demoen_med_18_8_35.py` 43 og `test_designforslaget.py` 472 (bare
«Laget av KI.»). En test som feiler først, kan ikke skrives for «over», fordi
ordet alt peker riktig vei.

### Tillegg F: «Til ‹måned›» i linja over kalenderen (kl. 17:48)

Ordrett: «i «Signalet dag for dag» står lenken «Til desember 2026» et hakk høyere enn «‹ september 2026», «Oktober 2026» og «november 2026 ›» i linja over kalenderen. Alle fire skal stå på samme linje med samme høyde. 8.42 endrer bla-knappene uansett; er det alt rettet der, si fra. Nettlesertest som måler at de fire står på samme linje ved 390, 1280 og 1920 bredde, og bilde i «Til gruppen før flettingen».»

**Ikke rettet i 8.42.** Målt på `/aksje/BRFE?maaned=2026-09` i demoen:
«‹ august 2026» og «oktober 2026 ›» har toppen 3132,63 og høyden 44 px ved
1280 og 1920 px, «Til oktober 2026» toppen 3126,63, 6 px høyere. Grunnen er
`margin: 0 0 12px 8px` på `a.tilbake-maaned` (`stil.css` 918, 9.18), som
løfter lenken i en rad med `align-items: center`. Ved 390 px får de fire
ikke plass på én linje (rundt 550 px tekst og luft), så lenken bryter til en
ny linje i ruta, og står 6 px for høyt der også.

- **AKF1** «‹ ‹måned›», «‹Måned›», «‹måned› ›» og «Til ‹måned›» har samme
  midtlinje og pilene og lenken samme høyde (44 px) ved 1280 og 1920 px.
- **AKF2** Ved 390 px har det som står på samme linje, samme midtlinje.
  At alle fire står på én linje ved 390 px, krever mindre skrift eller luft
  (spørsmål 32).
- **AKF3** Testen er `tests/test_maanedslinja_8_42_nettleser.py`.
- **AKF4** Bildene `_bmad-output/implementation-artifacts/8-42-maanedslinja-foer.png` og
  `8-42-maanedslinja-etter.png` (1280 px, demoen).

### Spørsmål fra tilleggene

29. **FR-407 og raden for justeringsdagen i «Mer om grafen» (middels;
    tillegg D).** Tillegg D sier «Justeringsdag · [n] det siste året, sist
    [dato]» med «raden bare når grafen har en». FR-407 sier at aksjesiden
    sier hvor mange det var det siste året og den siste, «eller at det ikke
    var noen» (`prd.md` 1152–1154), og
    `test_ingen_justeringsdager` i `tests/test_justeringsdager_2_6_8_14.py`
    låser «Ingen justeringsdager det siste året.». Uten en justeringsdag i
    grafen ville den setningen forsvinne. Ikke bygget slik. *Bygget nå:*
    raden med merket står når grafen har en justeringsdag; ellers står
    setningen fra før (FR-407) som den er, uten merke, i samme gruppe.
    *Forslag:* slik det er bygget. *Alternativ:* FR-407 endres, og
    setningen tas bort.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått, slik det er bygget.
30. **Setningene i «Mer om grafen» som skissen ikke har (middels; tillegg
    D, regel 13).** Avsnittet hadde setninger som bærer krav, og som
    skissen ikke nevner: «Kursserien begynner …, så grafen viser bare det den
    har.» (FR-201), «Signalet er lagret fra …» og «før den dagen er det ikke
    lagret noe signal» (8.8), «Ingen av dagene i grafen hadde signalstyrke …»,
    «Dagen er merket med en strek.» og «… har ingen kurs, så grafen slutter
    …» (8.16b), «Streken mangler for {n} dager …» (NFR-08, FR-202),
    «Indeksen går bare til …», «Hovedindeksen mangler for perioden …» og
    «Hovedindeksen kunne ikke leses …» (2.9c), og lista over dagene for
    skjermleser. Ikke tatt ut. *Bygget nå:* de står som rader uten merke i
    gruppen de hører til, når de gjelder. *Forslag:* slik. *Alternativ:* de
    tas ut, og kravene endres.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått, slik det er bygget.
31. **Linja «Laget av KI. Regelforklaringen over …» (middels; tillegg E).**
    Målingen over viser at regelforklaringen står over, så «over» er riktig,
    og «under» ville pekt feil vei. Det som står under, er KI-teksten med
    delen «Sjekkene». Ikke bygget. *Forslag:* linja sier hvor
    regelforklaringen står, for eksempel «Laget av KI. Regelforklaringen er
    kortene under «Hvorfor signalet ble …» øverst på siden.», og delen i
    KI-teksten heter noe annet enn «Sjekkene» (`ki_oppsett.py` 62, ikke
    prompten eller formene). *Alternativ:* linja står, og bare overskriften i
    KI-teksten endres.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått: linja sier hvor regelforklaringen står, og KI-delen får en annen overskrift enn «Sjekkene» (`SJEKKENE_OVERSKRIFT`, `ki_oppsett.py` 62). Prompten, formene og kontrollen endres ikke. Gruppen ba om et forslag til ordet og at det bygges med forslaget. *Forslag til ordet, bygget:* «Om sjekkene». «Sjekkene» er alt navnet på hjelpen bak «?» ved «Hvorfor signalet ble …» (`aksje.html` 671), altså regelforklaringen. «Om sjekkene» sier at KI-teksten handler om sjekkene uten å være dem, og passer med de andre delene («Retningen», «Hovedindeksen»). Tillegg E er bygget etter dette svaret.
32. **Linja over kalenderen ved 390 px (lav; tillegg F).** De fire får ikke
    plass på én linje ved 390 px. *Bygget nå:* samme midtlinje for det som
    står på samme linje, og lenken bryter til neste linje i ruta.
    *Forslag:* slik. *Alternativ:* mindre skrift og luft ved smal skjerm.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått (lav), slik det er bygget.
33. **«Trend: snittet de siste 50 dagene» (lav; tillegg D).** Skissen sier
    «dagene», steg 15 og ordlista «børsdagene» (O29). Bygget ordrett,
    «dagene». *Forslag:* «børsdagene», som steg 15. *Alternativ:* som bygget.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått (lav): «børsdagene», som steg 15.
34. **«Regnet i ettertid · [n] av [m] dager» (lav; tillegg D).** Lest som
    {dager i ettertid} av {dager med prikk i grafen}, som linja fra før
    («{n} dager i grafen, {m} i ettertid»). *Forslag:* slik.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått (lav), slik det er bygget.
35. **«justert for utbytte» i hjelpen (lav; tillegg C).** Navnet på linja er
    «Kurs (justert)», og «Mer om grafen» sier «justert for utbytte og
    splitt». Hjelpetekstene `endring`, `utbyttejustert`, `trend` og `grafen`
    sier fortsatt «kursen justert for utbytte» (`hjelpetekster.py` 385, 497,
    693, 769). Ikke endret, fordi tillegget gjaldt navnet og én setning.
    *Forslag:* «justert for utbytte og splitt» der også. *Alternativ:* de
    står.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* som foreslått (lav): «justert for utbytte og splitt» der også.

## Det som ble gjort

Bygget 10.12 kl. 21:30–22:15 (`date`) på grenen, oppå 8.39 (`5a595247`), som én
PR i delingen fra spørsmål 22. Commitene, i rekkefølge (`git log`):

| Commit | Sak |
|---|---|
| `9b02b633` | 8.39 flettet inn (`cd4e2bfb`) |
| `1d6d2a9b` | Svarene 10.12 kl. 20:05 ved hvert spørsmål |
| `7a637ff6` | 8.39 flettet inn igjen (`5a595247`) |
| `e468f2ce` | Testene for del A og B, før byggingen |
| `5befafc9` | Forklaringen over kalenderen, pilene og linja om grensen bakover (AK1–AK5) |
| `e9ab5df5` | Datofeltet viser dagen med en gang (AK6, AK7) |
| `09af19cd` | Testene for del C og D og PRD-en, før byggingen |
| `dad40725` | U144, U142 og «1 egen aksje» (AK10–AK12) |
| `a271461b` | Kollisjonene løst mot 8.39 |
| `3f84e823` | Ordlista og de lave stedene i avvikslista (AK13–AK17), med `docs/hjelp.md` og README-en |
| `51edc102` | PRD-en, designreglene, EXPERIENCE, ux-loggen, skjermene, epics og sprintstatusen (AK9, AK20) |
| denne | Det som ble gjort, tekstene til gruppen og spørsmål 25 og 26 |

Avvik fra grensene: to lesende git-kommandoer, `git diff` kl. 22:11 og `git
status` kl. 22:14 (`date`), ble kjørt i vinduet 22:10–22:20. Ingen av dem
skrev noe.

Avtrykkene i `tests/test_docker.py` er regnet ut på nytt i hver commit som
endret en fil bak dem, med en linje «Story 8.42, …: … Var xxxxxxxx....»
(AK19). Bildene i `docs/appen/` er ikke tatt på nytt (se under).

**Testene før byggingen.** Hver testfil ble kjørt mot koden fra før:

- `test_dag_for_dag_8_42.py` og `…_nettleser.py` kl. 21:38: **40 feilet og 7
  sto.** De 7 er vokterne: pila til første måned med signal, pilene for en
  aksje uten vurdering (VRDS), radene som står, og skjemaet med «Vis dagen»
  uten skript. Nettlesertesten feilet med `kalender: 0`.
- `test_ferdig_liste_8_42.py` kl. 21:58: **10 feilet og 2 sto** (vokteren for
  «Notater» av).
- `test_ordlista_8_42.py` og `test_prd_8_42.py` kl. 21:58, mot dokumentene fra
  før: **25 feilet og 4 sto** (fronten og ordene i den nye ordlista, setningen
  i den ekte versjonen, og sitatet i hjelpen, som alt var det lange i «Hva er
  demoen?»). De to er dokumenttester og kjøres med `--dokumentene`.

**Etter byggingen.** De nye testene og de eldre som er endret, sto i
kjøringene av filene som rører det som er endret (kl. 21:54–22:10). **Hele
kodesettet** (`uv run pytest -q --no-header -p no:cacheprovider`) ble kjørt
10.12 kl. 23:51 til 11.12 kl. 00:38 med 8.39 (`5a595247`) flettet inn: **21 feilet, 8301
sto og 32 ble hoppet over.** Alle de 21 var tekster eller tall som 8.42
endret med vilje, og er rettet i en egen commit med en linje om svaret i
hver test: «uten vekting», «Klikk», «sjekk 2», «Bruk denne lista» og «egne»
i eldre tester; den stiplede prøven i forklaringen; linja om grensen bakover
i merket øverst for en dag før signalet (`test_app.py`, 816b); avtrykket av
«Dokumentene» i README-en (`AVTRYKK_I_PILENE`) og tallene på skjermsiden
og i vurderingsmatrisen (177 storyer, 135 uten bilde); en regel i stilarket
med to sider (`test_utseende.py`); delen av `hjelp.js` for datofeltet i
`test_vis_meg_rundt_8_26.py`; ordene i ingressen og i `historikken`; «bør» i
«børsdagene» i «Mer om grafen»; og KI-formens «uten retning» (O42) på
aksjesiden. Etter rettingen er de 20 filene kjørt på nytt (se under).

**Etter rettingen** sto alle de 20 filene unntatt én test:
`test_omvisningen_8_37c_nettleser.py::test_ringene_og_knappene[3-1920-1080]`
feiler fortsatt. Det er spørsmål 27, som venter på gruppen, og testen er ikke
endret. Forklaringen står nå med radene ved siden av hverandre (`flex-wrap`),
ikke under hverandre, så den tar mindre plass; det flyttet ringen 30 px, men
ikke nok.

**Eldre tester som er endret**, hver med en linje om svaret:
`test_historikken.py` (pilene, og forklaringen tatt ut av tellingen for
måneden), `test_foelg_en_aksje_8_22.py` (overskriften, hovedstilen,
«Bytt hele lista», og delen av `hjelp.js` for datofeltet holdt utenfor),
`test_ferdige_lister.py`, `test_aksjer_som_venter_8_34.py`,
`test_demoen_med_18_8_35.py` og `test_valg.py` («1 egen aksje»),
`test_boersometer.py` (O19, O21), `test_kursgrafen_8_39.py`,
`test_omvisningen_8_37c.py` og `…_svarene.py` (spørsmål 10, 11 og 19),
`test_de_smaa_tekstene_8_38.py` (spørsmål 43) og `test_hjelpetekster.py`
(«aksjer som handles mer» i setningen fra 15:36 er ikke et råd, se under).

**Funn underveis, rettet i byggingen (lave):**

- Porten `Vurderingslager` har bare `skriv`, `les` og `les_periode` (to
  tester vokter det). Første dag med signal for sidene med hele lista leses
  derfor med en egen funksjon, `foerste_signaldag` i `lagring_sqlite.py`, ikke
  en ny metode.
- `perioden_boersometeret` ble 62 ord i vinduet med den første teksten; den er
  kortet til «og en dag i feltet vises med en gang».
- Setningen fra 15:36 i `dine_egne_aksjer` («aksjer som handles mer») traff
  ordet «handl» i vakten for råd (NFR-06). Testen tar ut nettopp den frasen,
  med en linje om hvorfor; ingen andre ord er sluppet gjennom.
- «Følg» står ikke i demoen, som følger 18 av 18, så testen for U142 prøver
  knappen i et bytte («Bytt inn»), som har samme kolonne og stil.

**Bildene som må tas på nytt** (ikke i kveld): `docs/appen/signalet-dag-for-dag-demo.png`
(forklaringen over kalenderen; bildet av september viser ikke linja),
`docs/appen/oversikten-topp-demo.png`, `docs/appen/oversikten-demo.png` og
`docs/appen/mobil/oversikten-390-demo.png` («Trykk» i «Slik leser du
signalet»), `docs/appen/boersometeret-demo.png` og
`docs/appen/mobil/boersometeret-390-demo.png` («Trykk» og «det vanlige»),
`docs/appen/innstillinger-demo.png` (setningen fra spørsmål 43),
`docs/appen/folg-en-aksje-demo.png` og `docs/appen/mobil/folg-en-aksje-390-demo.png`
(overskriften «Følg»), `docs/appen/min-liste-demo.png` og
`docs/appen/din-egen-liste-demo.png` («egne aksjer»), og de to nye i
`docs/skjermene/` under 8.42: kalenderen for mars 2026 og «Er du sikker?» for
«De 15 mest omsatte» (spørsmål 24).

### Etter svaret 11.12 kl. 11:20

Bygget 11.12 kl. 11:18–11:48 (`date`) på grenen. Commitene, i rekkefølge:

| Commit | Sak |
|---|---|
| `2a38b09d` | Svarene ved spørsmål 25–27 og svaret om vaktene |
| `5bdc85a0` | Testene for vaktene, før rettingen |
| `da221cb7` | Vaktene rettet, og «børsdagene» tilbake i «Mer om grafen» |
| `7d6e38be` | Steg 17: smalere boks og ringen ved «‹Måned› samlet» (spørsmål 27) |
| `8926f901` | Blandet i omvisningen og «Følg en aksje» etter ordlista (spørsmål 25) |
| `bf229ba1` | Kortene for sjekkene etter ordlista (spørsmål 26) |
| denne | Det som ble gjort etter svaret |

**Hvor vaktene sto.** Vakten under grafen (`("kjøp", "selg", "bør")` som
del av et ord, `test_app.py`, `TestIndekslinjaPaaAksjesiden`) kom fra main,
`24849dd9` 18.10, ikke fra 8.39 eller 8.42. Unntaket for «aksjer som handles
mer» i `TestIkkeRaad` (`test_hjelpetekster.py`) kom fra 8.42 (`3f84e823`), og
`\bhandl` fra main (`faaa36ca` 17.10). «dagene før» i «Mer om grafen» kom fra
8.7 på main (`2d0cfc8b`, PR #135); 8.42 skrev «børsdagene» og satte «dagene
før» tilbake i `87b007ac`. Ingenting av dette står i 8.39
(`5a595247`), så 8.39 trenger ingen retting for vaktene.

**Testene som feilet først:**

- Vaktene kl. 11:19: 5 feilet og 41 sto («børsdagene» lest som «bør»,
  «handles lite» og «handles mer» uten «aksjer som» stoppet, og «dagene før»
  i «Mer om grafen»). Testene som viser at «bør handle», «handle nå»,
  «Handler du nå?» og «Den handles mye.» fortsatt stoppes, sto.
- Steg 17 kl. 11:24: `test_ringene_og_knappene[3-1366-768]` og
  `[3-1920-1080]` feilet med `FAAR_IKKE_PLASS` uten steg 17. Med bare den
  lille ringen flyttet feilet 1920 × 1080 fortsatt, nå med den store ringen
  under boksen (kl. 11:25); med den smalere boksen sto begge (kl. 11:27).
- Spørsmål 25 kl. 11:34: 6 feilet (vakten for ordlista i omvisningen og i
  `folg.html`, og tekstene i `test_omvisningen_8_37c.py`).
- Spørsmål 26 kl. 11:39: 23 feilet (vakten for ordlista på aksjesiden, de to
  nye testene i `TestSpoersmaal26Kortene` og 19 eldre tester som låste
  «Sjekk 1–3», «standardavvik» og «× medianen»; hver har nå en linje om
  svaret).

**Etter rettingen** sto de berørte testfilene (kl. 11:20–11:47; én eldre
test i `test_aksjedetalj.py` som var glemt, ble rettet kl. 11:47 før commiten). Hele
kodesettet er ikke kjørt, fordi 8.42 legges oppå main etter at 8.39 er
flettet; CI kjører det.

**Bildet som også må tas på nytt:** `docs/appen/aksjesiden-brfe-demo.png`
(kortene for sjekkene, spørsmål 26), og bildene av omvisningen i steg 17
hvis de tas.

### Flettet oppå main 11.12

Bygget 11.12 kl. 16:23–16:31 (`date`) i worktreen `G74-lund-osen-8-42`.
8.39 er flettet til main som én squash-commit, `12030488` (#214). Grenen
bygde på en eldre head av 8.39, `5a595247`. Main er flettet inn med merge,
ikke rebase, fordi grenen er pushet: `3bf0ee06`.

**Slik er konfliktene løst.** Git regnet flettingen fra `043bccee`, der 8.39
ikke var med, og ga 27 filer med konflikt, fordi begge sider hadde 8.39 fra
`5a595247`. Hver av dem er flettet på nytt med `git merge-file` mot
`5a595247` som felles grunnlag (`origin/story-8-39-kursgrafen`, `50d2014f`,
har samme tre som `12030488` og bygger på `5a595247`). Da sto 12 konflikter
igjen. Filene git flettet selv, er sjekket på samme måte og var like, utenom
linjeskift.

| Fil | Konflikten | Løst slik |
|---|---|---|
| `src/hjelpetekster.py`, `boersometeret` | 8.39 skrev om teksten (T6, «når den kan», «Klikk på ruta»); 8.42 hadde «Trykk på en rute» (O3) | 8.39 sin tekst med «Trykk på ruta»; samme antall ord |
| `src/omvisning.py`, `_steg` | begge la til `boks` | én `boks` med begge kommentarene: «oeverst» (8.39, steg 15 og 16) og «smal» (8.42) |
| `src/omvisning.py`, steg 15 | 8.39 delte steget og la `krever` på radene (ECH5); 8.42 hadde «snittet de siste {n} børsdagene» (O29) | radene står i steg 15 «Linjene i grafen» med `krever`, og Trend-raden har 8.42 sin tekst |
| `src/static/hjelp.js` | begge satte en klasse på boksen etter `s.boks` | begge linjene |
| `tests/test_omvisningen_8_37c_nettleser.py` | `FAAR_IKKE_PLASS` og kommentaren | `{768: {14: 1}}` fra 8.42 (spørsmål 27), med steg 18, og `OEVERST = {15, 16}` fra 8.39 |
| `tests/test_omvisningen_8_37c_svarene.py` | steg 17 «Gul strek» (8.42) mot steg 18 «Gul kant» (8.39) | steg 18 og «Gul strek» |
| `docs/hjelp.md`, Børsometer og «Under grafen» | begge skrev om de samme avsnittene | flettet ord for ord mot `5a595247`, uten konflikt: 8.39 sine setninger (T4–T6, den gule streken, 17.08) og 8.42 sine ord («trykk», «det vanlige», «snittet», Bevegelse og Interesse for «sjekk 2» og «sjekk 3») |
| `prd-endringslogg.md`, `docs/ux-logg.md` | begge la til nederst | begge, i tidsrekkefølge: 8.42 sin linje 10.12 først, så 8.39 sine linjer 11.12. «Løst mot det 8.39 har gjort» punkt 6 sa 8.39 først; beskjeden 11.12 sier tidsrekkefølge |
| `tests/test_docker.py`, tre avtrykk | begge regnet ut på nytt | regnet ut på nytt etter flettingen; historikklinjene fra begge står, 8.39 sine først, og en linje «Story 8.42, main med 8.39 (#214, 12030488) flettet inn 11.12» med verdiene fra begge. Spesifikasjonen ber ikke om å slå sammen linjene for 8.42, så de står hver for seg |
| `updated` i `designregler.md`, `prd.md`, `prd-endringslogg.md`, `docs/hjelp.md`, `docs/skjermene.md`, `docs/ux-logg.md`, `docs/vurderingsmatrise.md`, og `last_updated` i `sprint-status.yaml` | begge | satt fra `date` |

**Stegnumrene.** 8.39 delte steg 15 i to (spørsmål 21, svaret kl. 14:25):
steg 15 er «Linjene i grafen», steg 16 «Merkene på kurslinja», og stegene etter
har ett nummer til, 30 i demoen og 29 i den ekte versjonen (`SISTE_STEG = 30`).
Det 8.42 sa om steg 17, gjelder steget om kalenderen, «Hva skjedde dag for
dag?», som nå er **steg 18**: svaret på spørsmål 27 (`boks="smal"` og den lille
ringen ved `p.maanedssum strong`, `omvisning.py` 1400 og 1404), «Gul strek» i
det grå (929) og `FAAR_IKKE_PLASS`. Kommentaren i `stil.css` (1711) sier nå
steg 18. Steg 15 (O29) er fortsatt steg 15. Spørsmålene 10, 21 og 27 og
tabellene over står med numrene fra da de ble skrevet; tabellen i «Til
gruppen før flettingen» har de nye.

**Teksten under grafen.** «sjekk 2» og «sjekk 3» i «Mer om grafen» ble rettet
i 8.42 (`da221cb7`, nr. 19 og svaret 11.12 kl. 11:30), og flettingen rørte dem
ikke: «Den mørke streken er vanlig volum de {n} børsdagene før, …»
(`aksje.html` 380) stemmer med «Mørk strek: vanlig volum de {n} børsdagene
før» i steg 15 (`omvisning.py` 828). Den korte linja «Båndet og søylene
viser Bevegelse og Interesse.» var lik i begge. I `docs/hjelp.md` 194 hadde
8.39 sin tekst fortsatt «sjekk 2 og 3», «sjekk 1, Trend», «sjekk 2,
bevegelsen» og «sjekk 3, interessen»; etter flettingen står 8.42 sine ord der.

### Tilleggene 11.12 kl. 17:29–17:50

Bygget 11.12 kl. 17:31–18:01 (`date`) i worktreen. Testene ble skrevet og
committet først, én commit per tillegg, og rettingene etter:

| Commit | Sak |
|---|---|
| `465042bc` | Tilleggene og spørsmål 29–35 i spesifikasjonen |
| `9ef966cf` | A: testen, før rettingen |
| `0e644fc8` | B: testen, før rettingen |
| `03c3fa5f` | C: testene, før rettingen |
| `db560042` | D: testene, før rettingen |
| `3630ae07` | F: testen, før rettingen |
| `538b3155` | B: kildelinja med ukedag fra én makro |
| `3aae5d21` | A: merkene og ikonene i boksene, med avtrykkene for A og B |
| `48ee8517` | C: datoen i graftittelen og «Kurs (justert)» |
| `dad2203c` | F: «Til ‹måned›» på linja med pilene |
| `b9157fc1` | D: «Mer om grafen» i rader |
| denne | Det som ble gjort, og tekstene til gruppen |

E er ikke bygget her (spørsmål 31; bygget etter svaret kl. 20:20, se under). `538b3155` (B) ble committet før `3aae5d21`
(A), så avtrykkene for B er regnet ut i commiten for A.

**Tillegg A, tallene før og etter** (målt med testens egen måling, i Edge
uten hode, demoen, 390, 1280 og 1920 px):

| | Før | Etter |
|---|---|---|
| Høyden på merkene i teksten | 21,6–28 px (brikkene 24, retningen 28, pillene 21,6–24,6) | 18 px alle |
| Linjehøyden i boksen / i hjelpen | 19,575 / 23,25 px | 19,575 / 23,25 px (uendret) |
| Avstandene mellom grunnlinjene i boksen på oversikten | 19,56–26,55 px | 19,56 px |
| Avstanden fra rad til rad i hjelpen | 28,05 og 28,8 px | 28,05 px |
| Ikonene til venstre | 36 × 36 px, og 36 × 66 px for +1, 0, -1 | 48 × 48 px alle |
| Avvik i testen (oversikten / Børsometer / aksjesiden) | 33–34 / 5 / 41–42 | 0 / 0 / 0 |

Rettet i `stil.css`: merkene i `.slik-leser li`, `ul.dagforklaring li` og
`.hjelpevindu p` har `--merke-hoeyde: 18px`, `line-height: 1` og 11,5 px
skrift; «0 av 3» og «1 av 3» står på grunnlinja (8.38 løftet dem 0,05em, som
ga en rad 0,75 px høyere); prøven uten ramme i boksen og dagprøven over
kalenderen har samme høyde; forklaringen over kalenderen har `line-height:
1,45`; ikonene er `--ikon: 48px`. Ingen tekst er endret.

*Rettet etter testene kl. 19:06:* ikonene var først 44 px med +1, 0 og -1 i
10,5 px. `test_funnene_8_2b.py` låser 12 px fra U25 (8.2b, «symbolene er
større»), så skriften er 12 px igjen, med 1 px luft over og under, og alle
ikonene er 48 × 48 px, så de tre får plass. Bildet etter er tatt på nytt.

**Tillegg F, tallene før og etter** (`/aksje/BRFE?maaned=2026-09`, demoen):
ved 1280 og 1920 px sto «Til oktober 2026» med toppen 6 px over pilene
(3126,63 mot 3132,63); etter rettingen har alle fire samme topp, 3126,63, og
pilene og lenken 44 px. Ved 390 px står lenken på linja den bryter til, med
samme topp som «oktober 2026 ›».

**Testene før rettingen** ble kjørt mot koden på `465042bc` med de nye
testene lagt til, i en kopi i en midlertidig mappe (`git archive`), så
worktreen ikke ble rørt. Utfallet står under «Testene» i rapporten.

### Etter svaret 11.12 kl. 20:20

Gruppen svarte på spørsmålene 28–35, alle som foreslått, og ba om et ord for
KI-delen (spørsmål 31). Bygget 11.12 kl. 20:17–20:21 (`date`), med testene
skrevet før hver retting:

| Commit | Sak |
|---|---|
| `25e50085` | Svarene i spesifikasjonen, med ordet «Om sjekkene» |
| `f35e5b1b` | E (31): linja over KI-teksten og «Om sjekkene»; FR-607 og endringsloggen |
| `d5e42490` | D (33): «børsdagene» i raden for trenden |
| `4da2265d` | C (35): «justert for utbytte og splitt» i hjelpen og etiketten |
| `ccb15ea0` | 28: «Med en dag valgt i datofeltet» i FR-106, FR-201 og `docs/hjelp.md` |

De nye testene: `tests/test_ki_linja_8_42.py`, `test_hjelpen_sier_utbytte_og_splitt`
i `test_graftittelen_og_kurslinja_8_42.py`, `test_spoersmaal_28_samme_ord_som_8_42`
i `test_prd_8_42.py`, og raden for trenden i `test_mer_om_grafen_8_42.py`. De
ble kjørt mot en kopi av `25e50085` (`git archive`) før rettingen.

### Rettet etter CI 11.12 kl. 21:51

CI på `099f972a` hadde 11 feil i pytest-jobben (8387 besto). De tre andre
jobbene var grønne. Rettet:

- Bildene fra tilleggene A, D og F lå i `docs/skjermene/`. Galleriet der
  krever at hvert bilde er 1280 px bredt og vist på `docs/skjermene.md`, og
  har ett eller to bilder per story (`test_skjermene_9_26.py`). Bildene er
  flyttet ved siden av denne spesifikasjonen, i
  `_bmad-output/implementation-artifacts/8-42-*.png`, og lenkene er rettet.
  Tilleggene ba om `docs/skjermene/`, så stedet er et åpent punkt (spørsmål 36).
- `--merke-hoeyde` og `--ikon` står i den ene `:root`-regelen, og velgerne
  for «Mer om grafen» er skrevet ut uten `:is(…)` (`test_utseende.py`).
- Vinduet ved kursgrafen ble 62 ord med «og splitt» (grensen er 60,
  `test_aksjesiden_8_20a.py`). Hjelpeteksten `grafen` er nå «den tykke linja
  er kursen justert for utbytte og splitt, den tynne snittet de siste {n}
  børsdagene, som trenden måler mot.», med «snittet de siste {n} børsdagene»
  som i raden for trenden (spørsmål 37).
- Tre tester for kildelinja i `test_aksjer_som_venter_8_34.py` og én for
  kurslinja i `test_boersometeret_8_20b.py` (merkene i «Mer om grafen» har
  samme klasse) er rettet.

36. **Stedet for bildene fra tilleggene (lav).** Tilleggene A, D og F ba
    om bilder i `docs/skjermene/`, men galleriet tar bare 1280 px brede bilder
    som står på `docs/skjermene.md`, ett eller to per story. *Bygget nå:*
    bildene ligger ved spesifikasjonen. *Forslag:* slik, og bildet av 8.42 i
    galleriet tas samlet senere, som linja der sier. *Alternativ:* to av
    bildene gjøres 1280 px brede og føres i galleriet.
37. **Hjelpen ved kursgrafen etter «og splitt» (lav; spørsmål 35).** Teksten
    var «…, og den tynne snittet av de siste {n} børsdagene, …». «og» og «av»
    er tatt ut, så vinduet holder 60 ord. *Forslag:* slik. *Alternativ:*
    «og splitt» står ikke i vinduet ved grafen.

### Gjennomgangen 11.12 med fire roller

Fire roller leste #215 på `42ccdcc1`, der main med regel 26 er flettet inn: BL
(blind), ECH (kanttilfeller), TH (testene) og AKF (akseptkriteriene). Diffen
var mot main, uten bildene, dagsfila, sesjonsloggen og denne spesifikasjonen.
Hvert funn er sjekket mot koden i grenen av vinduet før graden ble satt. Like
funn er slått sammen. Høy og middels er spørsmål til gruppen (regel 25). Lave
bygges som foreslått (stående regel 08.12 kl. 21:43). Ingen høye funn.

**Middels, spørsmål til gruppen lørdag morgen**

38. **T1 (middels; AKF1, ECH5): radene Positiv, Negativ og Blandet står i «Mer
    om grafen» selv om grafen ikke har slike dager.** Alle tre står inne i
    samme `{% if n %}` (`aksje.html` 394–399). En graf med bare negative dager
    viser «Positiv · signalstyrke 2 eller mer» og «Blandet». Det bryter AKD2
    («En rad står bare når grafen har det raden forklarer») og `docs/hjelp.md`
    194. *Forslag:* hver rad står bare når grafen har minst én dag med den
    retningen. Terskelen står én gang, over radene: «Dagene med signalstyrke 2
    eller mer:». Radene i «Volumet» står bare når streken og grensen er tegnet.
    En test med en graf som bare har negative dager. *Alternativ:* radene står
    som nå, og AKD2 får en Rettet-linje.
    *Svar 12.12 kl. 00:45 (gruppen, rådet anbefalte det):* radene Positiv,
    Negativ og Blandet i «Mer om grafen» vises bare når grafen har slike
    dager (AKD2). L2 følger med og bygges også.
39. **T2 (middels; BL1): tre krav fra FR-202 er borte fra «Mer om grafen»
    (regel 13).** (1) Båndet går rundt forrige dags kurs. (2) «Begge linjene er
    tegnet på kursen justert …», kravet om samme serie for kurslinja og MA50.
    (3) At indekslinja er regnet om «fra startdagen». Ankeret i
    `hjelpetekster.py` 519 som vaktet setningen om samme serie, er byttet til
    «Kursen er justert for utbytte og splitt.». *Forslag:* (1) og (3) står i
    radene: «Bevegelse: det lyse båndet rundt forrige dags kurs er …» og
    «Hovedindeksen, regnet om så den starter på aksjens kurs den første dagen i
    grafen.». (2) står i linja øverst: «Kursen og snittet er justert for
    utbytte og splitt.», og ankeret vakter den. *Alternativ:* tekstene står som
    nå, og FR-202 får en dato i endringsloggen.
    *Svar 12.12 kl. 00:45 (gruppen, rådet anbefalte det):* de tre kravene
    fra FR-202 settes inn igjen i «Mer om grafen» som korte rader med enkle
    ord, uten faguttrykk (ordlista): båndet går rundt forrige dags kurs;
    kursen og snittet bruker samme justerte serie; indeksen er regnet om fra
    første dag i grafen. En vakt (anker) ser etter setningen om samme serie
    igjen.
40. **T3 (middels; AKF2, BL11): bildene er ikke tatt på nytt.** AK19, svaret
    på spørsmål 24 (et nytt bilde av mars 2026) og «Dokumentene» ber om nye
    bilder. Avtrykkene i `test_docker.py` er regnet om «uten nye bilder», også
    for `signalet-dag-for-dag-demo.png`, `folg-en-aksje-demo.png`,
    `boersometeret-demo.png`, toppen av oversikten, `innstillinger-demo.png`,
    `notatene-*` og `slett-notatet-demo.png`. `docs/skjermene.md` nevner bare
    to. *Forslag:* alle bildene tas i én runde søndag, etter at 8.44 er
    flettet og før README-prøven, fordi 8.43 og 8.44 endrer de samme sidene.
    `docs/skjermene.md` får nå en liste over hvert bilde som må tas, med
    storyen. *Alternativ:* bildene for 8.42 tas før flettingen lørdag.
    *Svar 12.12 kl. 00:45 (gruppen, rådet anbefalte det):* ingen kode.
    Bildene tas i én runde søndag, etter at 8.44 er flettet og før
    README-prøven.
41. **T4 (middels; TH): to datoer for når signalet begynner.** «Signalet er
    lagret fra …» i «Mer om grafen» (`aksje.html` 400–401) tar med rader med
    grunn (`_signaldagene`, `app.py` 2604). Linja «Signalet regnes fra …»
    (`foerste_signal`, `historikk.py` 297) tar dem ikke med. En aksje som først
    fikk «Trenger 51 dager», viser da to ulike datoer på samme side. I den
    ekte versjonen gjelder det aksjer som er tatt inn i lista. *Forslag:* «Mer
    om grafen» bruker samme dato som linja, og sier «Signalet regnes fra …».
    *Alternativ:* begge står, og setningen i «Mer om grafen» sier «Vurderinger
    er lagret fra …, signalet fra …».
    *Svar 12.12 kl. 00:45 (gruppen, rådet anbefalte det):* aksjesiden viser
    én dato for når signalet begynner, fra samme kilde overalt. Det gjelder
    også aksjer som først fikk «Trenger 51 dager». «Mer om grafen» og linja
    bruker altså samme dato.
42. **T5 (middels; AKF3, AKF5): ordlista og vakten.** Ordlista har «medianen»
    og «medianvolumet», ikke «median» som i forslaget gruppen sa ja til (svar
    1). «Median omsetning» står i appen på «Følg en aksje» (`folg.html` 52) og
    i `docs/hjelp.md` 246. Vakten (`tests/test_ordlista_8_42.py`) godtar
    «standardavvik», «medianen» og «medianvolumet» i hele `docs/hjelp.md`, men
    ordlista gir unntaket bare i avsnittet om båndet og søylene. «regnes
    medianen av kursene i appen» (hjelp.md 246) slipper derfor gjennom.
    «uten retning» er unntatt på alle sider, ikke bare i KI-oppsettet. Ord med
    «om …» etter seg («opp», «ned», «oransje», «i går») sjekkes ikke.
    `VALGT_BORT` i `test_hjelpetekster.py` er ikke utvidet. *Forslag:*
    «medianen» og «medianvolumet» står som bygget, og ordlista sier at «median
    omsetning» er ordet på «Følg en aksje». Unntakene i vakten gjelder bare
    avsnittet ordlista nevner og KI-oppsettet. hjelp.md 246 får «regnes
    omsetningen av kursene i appen». Ordene med «om …» sjekkes der de står i
    appens tekster. *Alternativ:* «median» velges bort, og «Median omsetning»
    på «Følg en aksje» får et nytt ord.
    *Svar 12.12 kl. 00:45 (gruppen, rådet anbefalte det):* ordlista har både
    «median» og «medianen» under ord som ikke brukes. Vakten strammes inn,
    så den ikke slipper gjennom mer enn ordlista tillater. Unntakene gjelder
    bare avsnittet ordlista nevner og KI-oppsettet, og ordene med «om …»
    sjekkes. «median» i appens tekster («Median omsetning …» og
    kolonneoverskriften i `folg.html`, «Median daglig omsetning …» i
    `valg.py` og `docs/hjelp.md`) får et vanlig ord etter ordlista.

**Lave, bygges som foreslått**

- **L1 (ECH3, BL): linja om grensen bakover står to ganger** når en dag før
  første signal er valgt (`aksje.html` 32 og 553). Under pilene står den bare
  når linja øverst ikke står. Test som feiler først.
- **L2 (BL2): bare «Positiv» har «signalstyrke N eller mer».** Løses med T1.
  Blir T1 alternativet, får «Negativ» og «Blandet» det samme.
- **L3 (BL3): «×» i raden for Interesse** (`aksje.html` 412). Teksten blir
  «… ({{ volumfaktor }} ganger vanlig volum)», som ellers i 8.42.
- **L4 (BL4): hjelpen «Kurs (justert)» nevner bare utbytte.** «EODHD regner
  kursen om bakover ved hvert nytt utbytte og hver splitt, …», innenfor
  grensen for ord.
- **L5 (AKF7): «snittet siste {vindu} dager» i omvisningen** (`omvisning.py`
  288). Det blir «snittet de siste {vindu} børsdagene», som svaret på spørsmål
  33.
- **L6 (AKF4): forklaringen over kalenderen står i flere kolonner**
  (`ul.dagforklaring`, `display: flex; flex-wrap: wrap`). Den står som rader,
  som AK1 sier.
- **L7 (BL14): forklaringen over kalenderen har ikke «– ikke i lista».** Den får
  en rad for hver tekst med klassen `tilstand` som kalenderen kan vise, og
  testen `MERKENE` sjekker teksten, ikke bare klassen.
- **L8 (AKF13): T, B og I i kortene for sjekkene er vanlig tekst.** De blir
  brikkene fra `_brikker.html`, som ordlista sier.
- **L9 (ECH4): Børsometer og oversikten kan gi ulik dato i linja.** Børsometer
  regner med de samme aksjene som oversikten (`app.py` 1238 mot 1578).
- **L10 (TH1, TH2, TH3, ECH9): testene for første dag med signal.** En grunnrad
  før første vurdering, linja på selve dagen (`<` og ikke `<=`), og en liste
  der den tidligste aksjen ikke er med. Hjelperen i testen regner over de
  samme aksjene som appen.
- **L11 (TH4, BL15): nettlesertesten for datofeltet.** Den dekker en tast og
  så `pointerdown` og et valg i kalenderen, og Enter etter tasting.
- **L12 (TH5): feilgrenene** i `_signalet_fra` og ved lesingen av notatkortene
  får en test hver med monkeypatch.
- **L13 (TH6): merket for «Regnet i ettertid» i «Mer om grafen»** testes med
  klassen.
- **L14 (TH): testnavnet** `test_nest_siste_og_nest_foerste_maaned_har_begge_pilene`
  sier det testen sjekker.
- **L15 (BL13, BL12): docstringen i `_bevegelsesforklaring`** og kommentarene
  om «steg 17» i `test_docker.py` (nå steg 18).
- **L16 (AKF8): `updated` i `docs/hjelp.md`** settes fra `date` (regel 4).
- **L17 (AKF9, BL): dokumentene om 8.42.** Kommentaren i `sprint-status.yaml`
  og `last_updated`, «Berører» og kontrollpunktene for 8.42 i `epics.md`, og
  linja i `docs/ux-logg.md` som sier «ikke flettet».
- **L18 (BL7): eksempelet i FR-706** viser teksten appen viser nå, og
  `prd-endringslogg.md` får en linje for spørsmål 25 og 26.
- **L19 (BL10): Rettet-linjer i `EXPERIENCE.md`** for tillegg B–E og spørsmål
  26, og raden «Periodevelgeren».
- **L20 (BL17): raden «kildelinja» i ordlista** nevner «Demo Børs».

**Avvist, med grunn**

- ECH1: hjelpen sier «skrevet inn: Enter eller «Vis dagen»», og det stemmer
  med `hjelp.js`.
- ECH2: `reportValidity()` viser nettleserens melding, så siden sier fra.
- ECH6: terskelen er 2 og sjekkene 3, så lista blir 3, 2 og 1. Det andre
  tilfellet krever andre parametre.
- ECH7 og ECH8: en median på nøyaktig 32 000 000 og en grense som ikke er et
  heltall, er ikke tilfeller appen har.
- BL5: «Omsetningen er ikke målt ennå. Kan følges, …» er gruppens svar på
  spørsmål 17 (10.12 kl. 20:05).
- BL16: siden «Er du sikker?» uten merknad når basen ikke kan leses. Det er
  sjeldent, og rettingen krever en ny gren. Testen for feilgrenen er L12.
- BL18: de to tekstene om grensen sier det samme med ulike ord.
- AKF6: «i ettertid» i hjelpen rettes i 8.44 (AK33, svaret kl. 20:46).
- AKF10 og AKF11: rettingen er i spesifikasjonen, ikke i koden.
- AKF12: setningen fra kl. 15:36 gjelder bare under grensen, som bygget.

### Etter gjennomgangen 11.12

De lave funnene L1–L20 og svarene 12.12 kl. 00:45 på spørsmål 38–42 (T1,
T2, T4 og T5; T3 er uten kode). Én sak per commit. Hver endring i appen fikk
først en test som feilet mot koden fra før; en test for noe som alt virket,
er prøvd mot en endring som ble tatt tilbake. Tidene er fra `date` i
kjøringene, `slutt` er når pytest var ferdig.

| Funn | Commit | Testen først | Etter |
|---|---|---|---|
| L1 | `9ccfaab3` | `test_linja_staar_en_gang_paa_aksjesiden` feilet 2 ganger kl. 00:06 (linja to ganger) | 95 besto kl. 00:09 |
| L3 | `061d43e8` | 3 feilet kl. 00:10 | 121 besto kl. 00:11 |
| L4 | `df5fbae3` | `test_hjelpen_kurs_justert_nevner_splitten` feilet kl. 00:12; første tekst ga 62 ord i vinduet ved Endring, «de 3» er tatt ut | 290 besto kl. 00:20 |
| L5 | `f55da2e8` | `test_tallene_kommer_fra_konstantene` feilet kl. 00:20 | 187 besto kl. 00:22, omvisningen i nettleseren 34 kl. 00:24 |
| L6 | `bf7fe229` | `test_forklaringen_star_som_rader` feilet 4 ganger kl. 00:25 (1280 og 1920 px) | 142 besto kl. 00:31, omvisningen i nettleseren 34 kl. 00:33 |
| L7 | `15424e5d` | `TestL7TekstenEtterStreken` feilet 4 ganger mot koden fra før | 202 besto, `slutt` 00:55 |
| L8 | `c6ed001d` | `test_sjekkene_staar_som_kort_foer_grafen` feilet kl. 00:56 | 1354 besto og 1 feilet (`test_kortene_og_sjekkene_viser_den_valgte_dagen`, ny tekst «B -1 Ga -1»), rettet, `slutt` 01:15 |
| L9 | `cc2e013f` | `test_samme_dato_naar_en_aksje_er_tatt_ut` feilet kl. 00:31 og 00:34 («13.03» på Børsometer mot «11.03» på oversikten) | 280 besto kl. 00:37 |
| L10 | `c93a7f3c` | bare tester; med `<=` i `_grensen_fra` feilet `test_ingen_linje_paa_selve_dagen` 4 ganger, `slutt` 03:01 | 10 besto, `slutt` 02:57 |
| L11 | `5699fab8` | bare test; uten `pointerdown` i `hjelp.js` feilet alle 8, `slutt` 03:01 | 8 besto, `slutt` 02:57 |
| L12 | `1d1b0f1f` | bare tester; med bare `ValueError` fanget i de to grenene feilet alle 4 | 4 besto kl. 01:18 |
| L13 | `f9d247da` | bare test; med merket for positiv i raden feilet den 2 ganger | 2 besto |
| L14 | `19bac22d` | bare navnet | 2 besto kl. 01:17 |
| L15 | `93d0547e` | ingen atferd | 212 besto kl. 01:17, avtrykkene uendret |
| L16 | `6a0cb76e` | ingen atferd | `updated` fra `date` |
| L17 | `687dcc9c` | dokumenter | `--dokumentene`: 4808 besto og 15 ble hoppet over, `slutt` 02:54 |
| L18 | `9897a683` | `test_fr_706_viser_teksten_kortene_har` feilet kl. 01:19 mot PRD-en fra før | 5 besto kl. 01:19 |
| L19 | `34290b9e` | dokument | 117 besto, `slutt` 02:57 |
| L20 | `cd9a9a38` | `test_kildelinja_nevner_demo_boers` feilet kl. 01:18 mot ordlista fra før | 4 besto kl. 01:18 |
| T1 og L2 | `954d7f54`, rettet i `77d9b3f0` | `TestT1RetningeneGrafenHar` og to rettede tester feilet 8 ganger, `slutt` 03:03:58 (BLGT, 1 mnd., hadde raden Negativ uten en negativ dag) | 658 besto, `slutt` 03:13:29; navnet `retningene` var alt i bruk i malen, så forklaringen over kalenderen mistet retningene (`TestAK1Forklaringen` feilet 4 ganger, `slutt` 03:29:19), rettet: 245 besto, `slutt` 03:32:01 |
| T2 | `d78cc38a` | 5 feilet mot malen fra før, `slutt` 03:13:47 | 693 besto, `slutt` 03:20:51 |
| T4 | `406eb37d` | 3 feilet mot koden fra før, `slutt` 03:21:18 | 652 besto, `slutt` 03:40:20 |
| T5 | `fe489c4d` | `test_ordlista_8_42.py`: 4 feilet, `slutt` 03:40:46 («Alle pekte ned, så retningen er …» i omvisningen, «medianen» i «Hvordan følger jeg andre aksjer?», og ordlista uten «median») | 21 filer: 1013 besto og 8 ble hoppet over, `slutt` 04:05:35 |

Avvik fra forslagene, til gruppen:

- **L7:** forklaringen over kalenderen har «– ikke vurdert» alltid, og en rad
  til bare for de andre tekstene etter «–» som måneden viser. Med alle sju
  radene ble forklaringen så høy at «‹Måned› samlet» kom utenfor vinduet i
  steg 18 i omvisningen ved 1366 × 768 (`test_ringene_og_knappene`).
- **T1:** «Volumet» er som før. Svaret nevner bare Positiv, Negativ og
  Blandet, ikke forslaget om radene i «Volumet».
- **T2:** raden for indeksen sier datoen indeksen starter når den mangler
  den første dagen i grafen, fordi «den første dagen i grafen» da ikke
  stemmer (`test_en_indeks_uten_grafens_foerste_dag_starter_paa_den_neste`).
- **T5:** vakten fant «Alle pekte opp/ned, så retningen er …» og «Sum: … slo
  ut og pekte opp» i omvisningen, «opp» og «ned» om retningen. De er rettet
  til «ga +1» og «ga -1», som «Noen ga +1 og noen -1». I `{{ … }}` i malene
  leser vakten nå teksten i anførselstegn, men ikke navn i koden med bare
  små bokstaver, som «median» i `linjemerke("median")`. «Median» står fortsatt
  i dokumenter som ikke er appens tekster (`docs/kilder-og-rettigheter.md`
  1155, `prd.md` 324 og 341, `designutdrag-2026-11-08.md`); ordlista gjelder
  ikke dem.
- **T3:** ingen kode, og ingen bilder er tatt.

## Til gruppen før flettingen

Svaret 10.12 kl. 20:05 sier at tekstene vises gruppen før flettingen. Hver ny
eller endret tekst står her ordrett, med fil og linje på grenen. Merket sier
hvem sine ord det er: **gruppens** (ordrett fra en beskjed eller et svar),
**forslag** (fra et spørsmål eller avvikslista i denne spesifikasjonen, som
gruppen sa ja til) eller **egne** (skrevet av byggingen). `{n}` er tallet fra
parametrene eller konstantene.

**«Signalet dag for dag»** (`src/templates/aksje.html`)

| Tekst | Hvor | Hvem |
|---|---|---|
| Forklaringen over kalenderen, etikett «Merkene i kalenderen» | 494 | egne |
| De fire retningene, så «Retningen: hva sjekkene som slo ut, ga den dagen.» | 495 | egne |
| T +1, B 0, I -1, så «Trend, Bevegelse og Interesse, og hva hver av dem ga.» | 496 | egne |
| 3 av 3, 2 av 3, 1 av 3, så «Signalstyrke: hvor mange av de {n} sjekkene som slo ut.» | 497 | egne |
| «Gul strek i kanten: {n} av {n} den dagen.» | 498 | forslag (spørsmål 9) |
| «Stiplet ramme og «i ettertid»: signalet for dagen ble regnet ut senere fra kursene, ikke samme kveld. Slike dager har ingen KI-tekst.» | 499 | gruppens (del 1) |
| «– ikke vurdert», så «Ingen vurdering for dagen. Grunnen står etter streken.» | 500 | egne |
| «Signalet regnes fra {dato}. Kursene før brukes til snittet. Lengre historikk krever en betalt konto hos EODHD og en børskalender for årene før {FOERSTE_AAR}. Det er ikke med i denne versjonen.» | `_grensen_bakover.html` 7, brukt i `aksje.html` 30 og 514, `index.html` 204 og 315, `boersometer.html` 81 | gruppens (del 1); datoen og året fra appen |
| Ingressen: «… Trykk på en dag med kurs for å se hele siden for dagen.» | 481 | forslag (O22); «den» er tatt ut, fordi ingressen har høyst 25 ord (`test_funnene_8_2b.py`) |

**Kursgrafen, «Mer om grafen»** (`aksje.html` 371; spørsmål 19, presisert mot 8.39 sp. 8)

| Tekst | Hvem |
|---|---|
| «Det lyse båndet er Bevegelse: forrige dags kurs pluss og minus det vanlige svinget de {n} børsdagene før. En kurs utenfor båndet er en endring større enn det vanlige.» | egne, etter forslaget i spørsmål 19; «børsdagene» etter svaret 11.12 kl. 11:20 (steg 2) |
| «Den mørke streken er vanlig volum de {n} børsdagene før, og den gule er grensen for Interesse, {faktor} ganger det vanlige.» | egne; «vanlig volum de {n} børsdagene før» som svaret på 8.39 sp. 8, etter svaret 11.12 kl. 11:20 (steg 2): vakten for råd i `test_app.py` (`RAADSORD_VED_GRAFEN`) leser nå «bør» som eget ord |
| «… eller det vanlige volumet var 0.» | egne |

**Kortene for sjekkene på aksjesiden** (spørsmål 26, svaret 11.12 kl. 11:20:
teksten går ikke inn i KI-grunnlaget eller kontrollen, så det som vises, er
rettet etter ordlista)

| Tekst | Her sto | Hvor | Hvem |
|---|---|---|---|
| «T», «B» og «I» øverst til venstre i kortet, og navnet («Trend») som `aria-label` | «Sjekk 1», «Sjekk 2», «Sjekk 3»; «Sjekk 1: Trend» | `aksje.html` 132–134 | egne, etter ordlista (merket «brikken T») |
| «Dagens volum mot det vanlige de siste {n} børsdagene.» | «… mot medianvolumet de siste {n} børsdagene.» | `aksjedetalj.py` 138 | egne, etter ordlista |
| «En endring større enn aksjen vanligvis svinger, gir +1 eller -1, etter retningen.» | «En endring større enn ett standardavvik gir …» | `aksjedetalj.py` 148 | egne, etter ordlista |
| «Mer enn {faktor} ganger det vanlige gir +1 eller -1, etter dagens kursendring.» | «Mer enn {faktor} × medianen gir …» | `aksjedetalj.py` 149 | egne, etter ordlista |
| «Målt mot»: «{endring} mot vanlig sving på {sving}», for eksempel «-3,4 % mot vanlig sving på 1,2 %» | «-3,4 % mot 1,2 % standardavvik» | `signalberegning.py` 160–161 | egne; «vanlig sving» som i grafen («Lyst bånd: vanlig sving») |
| «Målt mot»: «volum {forhold} ganger det vanlige» | «volum {forhold} × medianen» | `signalberegning.py` 178 | egne, etter ordlista |
| «Målt mot»: «–, det vanlige volumet de {n} dagene før er 0» | «–, medianvolumet de {n} dagene før er 0» | `signalberegning.py` 176 | egne, etter ordlista |

**Hjelpen bak «?»** (`src/hjelpetekster.py`)

| Nøkkel | Ny tekst | Linje | Hvem |
|---|---|---|---|
| `selskap` | «Trykk på et selskapsnavn …», «Trykk på «Selskap» …» | 324–325 | forslag (O1, O2) |
| `boersometeret` | «… Trykk på ruta for å se aksjen.» (etter flettingen: teksten fra T6 i 8.39, med «Trykk» for «Klikk») | 347 | forslag (O3); resten av setningen er 8.39 sin (T6) |
| `boersometer_endring` | «Snitt i raden for bransjen er snittet av endringen for aksjene i bransjen som har kurs, og de teller like mye.» | 383–384 | forslag (O5) |
| `boersometer_volum` | «dagens volum mot det vanlige de {n} børsdagene før. …» | 392 | forslag (O6) |
| `hovedindeksen` | ««Gikk bedre» teller aksjene med kurs samme dag som steg mer eller falt mindre enn indeksen, med tallene slik de står. Lik teller ikke.» | 409–410 | forslag (O7) |
| `historikken` | «det appen skrev hver børsdag, aldri regnet på nytt; «i ettertid» er regnet senere fra kursene. … Trykk på en dag med kurs for å se hele siden for den dagen.» | 475–478 | forslag (O4); kortet til 50 ord (`test_vis_meg_rundt_8_26.py`) |
| `ukjent` | «… og grunnen står under signalstyrken. «Ingen» betyr at sjekkene ble regnet, men ingen slo ut.» | 644–645 | forslag (O8) |
| `bevegelse` | «Slår ut når endringen er større enn aksjen vanligvis svinger.» | 701 | forslag (O9) |
| `bevegelse_null` | «B 0 innenfor det vanlige» | 711 | forslag (O10) |
| `interesse` | «volumet mot det vanlige de {n} børsdagene før. Slår ut over {faktor} ganger det vanlige. Volum har ingen retning i seg selv, så +1 eller -1 følger dagens kursendring.» (+1 og -1 som merker) | 716–718 | forslag (O11) |
| `sjekkene` | «Sjekkene som slo ut, teller like mye i summen.» | 734 | forslag (O12), skrevet om for å holde 50 ord (`test_vis_meg_rundt_8_26.py`) |
| `perioden_oversikten` | «… En dag du velger i datofeltet, vises med en gang, med signalet som er lagret for den. …» | 784–785 | egne (AK7) |
| `perioden_boersometeret` | «… og en dag i feltet vises med en gang. …» | 816–818 | egne (AK7), kortet for 60 ord |
| `perioden` | «Knappene velger hvor langt tilbake grafen går, og en dag i datofeltet viser hele siden med en gang.» | 835 | egne (AK7) |
| `dine_egne_aksjer` | «Appen følger opptil {TAK} aksjer. … Under {GRENSE_MNOK} MNOK om dagen merkes «Utenfor målingen»: kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» | 930–933 | forslag (spørsmål 16), setningen gruppens (15:36) |

**Malene**

| Tekst | Hvor | Hvem |
|---|---|---|
| «Selskapsnavnet Trykk for å se sjekkene, tallene bak og kursgrafen.» | `index.html` 301 | forslag (O17) |
| «En gul strek og «{n} av {n} siste børsdag» …» | `index.html` 317 | forslag (O18) |
| «… Trykk på en rute for å se aksjen. …» | `boersometer.html` 39 | forslag (O19) |
| «… mot det vanlige for de {n} børsdagene før …» | `boersometer.html` 65 | forslag (O21) |
| «Ruta Trykk for å se sjekkene, tallene bak og kursgrafen.» | `boersometer.html` 67 | forslag (O20) |
| `DEMO_FOR_HAAND` i demoen: «I demoen er noen av tekstene skrevet for hånd, og merket slik.» | `innstillinger.html` 42 | gruppens (spørsmål 43, svaret 10.12 kl. 19:10) |
| «Bytt hele lista» | `ferdig_liste.html` 36 | forslag (U144) |
| «Denne fjernes:» / «Disse fjernes:», lista med navn og ticker, og «har et notatkort, som blir liggende» | `ferdig_liste.html` 22–24 | «har et notatkort, som blir liggende» forslag (spørsmål 13); overskriftene egne |
| «Lista etter neste henting:» over den ferdige lista | `ferdig_liste.html` 27 | egne |
| Overskriften «Følg» (eller «Bytt inn») i kolonnen, og knappen i hovedstilen | `folg.html` 144 og 97 | forslag (spørsmål 14) |
| «… {mnok} MNOK, {kilde}. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» | `folg.html` 57 | forslag (spørsmål 17), setningen gruppens (15:36) |
| «Det er under {g} MNOK, så den merkes «Utenfor målingen».» Her sto «Det er under de {g} MNOK signalet er målt på, så den merkes «Utenfor målingen».» Setningen fra 15:36 («Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.», `valg.UTENFOR_FORKLART`) står i linja rett under, så den står ikke to ganger. | `folg.html` 56 | egne, etter svaret 11.12 kl. 11:20 på spørsmål 25 |
| «Det er over {g} MNOK, så den merkes ikke «Utenfor målingen».» Her sto «Det er over de {g} MNOK signalet er målt på.» | `folg.html` 56 | egne, etter svaret 11.12 kl. 11:20 på spørsmål 25 |
| «1 egen aksje · appen følger …» / «3 egne aksjer · …» | `_egne.html` 17 | forslag (spørsmål 15) |

**Merket «Utenfor målingen»** (`src/valg.py` 132 og 136, spørsmål 17): «Omsetningen
er ikke målt ennå. Kan følges, men grensene i sjekkene er satt ut fra aksjer som
handles mer.» og «Median daglig omsetning de 3 siste månedene er {mnok} MNOK,
{kilde}. Kan følges, men …». Forslag; setningen er gruppens fra 15:36.

**Omvisningen** (`src/omvisning.py`)

| Tekst | Linje | Hvem |
|---|---|---|
| Kortene «Slo ut, +1» og «Slo ut, -1» i steg 7 | 585–586 | forslag (spørsmål 11) |
| «alle som slo ut, ga +1», «alle som slo ut, ga -1» i steg 7 | 595–596 | forslag (spørsmål 11) |
| «Trend: snittet de siste {n} børsdagene. Kursen langt over eller under gir utslag» i steg 15, «Linjene i grafen» | 813 | forslag (O29, spørsmål 19) |
| «Gul strek: {n} av {n} den dagen. …», resten som før, i steg 18 (kalenderen; steg 17 før 8.39 delte steg 15) | 929 | forslag (spørsmål 10) |
| «Noen ga +1 og noen -1, så retningen er ↔ Blandet.» i eksempelet (steg 2); her sto «De dro hver sin vei, …» | 263 | ordlista, etter svaret 11.12 kl. 11:20 på spørsmål 25 |
| «retningen: noen ga +1 og noen -1» i steg 13; her sto «retningen: de dro hver sin vei» | 374 | ordlista, etter svaret 11.12 kl. 11:20 på spørsmål 25 |
| ↔ Blandet «noen ga +1 og noen -1» i steg 7; her sto «de dro hver sin vei» | 601 | ordlista, etter svaret 11.12 kl. 11:20 på spørsmål 25 |

Steg 17, nå steg 18, etter svaret 11.12 kl. 11:20 på spørsmål 27 (ingen ny tekst): boksen er
420 px bred i steget, ikke 460 px, fra 640 px bredde (`stil.css`,
`.omvisning-smal`; `omvisning.py`, `boks="smal"`; `hjelp.js`), så den står til
høyre for kalenderen og den store ringen ved 1920 × 1080. «Neste» står på samme
sted. Den lille ringen ved linja «‹Måned› samlet» tar bare «‹Måned› samlet:»
(`p.maanedssum strong`), ikke hele linja. Forklaringen over kalenderen står
(AK1). Ved 1366 × 768 mister steg 18 (før delingen 17) ikke lenger en ring
(`FAAR_IKKE_PLASS` i `test_omvisningen_8_37c_nettleser.py`).

**Dokumentene:** `docs/ordlista.md` (ny, forslaget i spesifikasjonen med
«Unntakene», egne; under Interesse står «medianen» og «medianvolumet», ikke
«median», fordi «median omsetning» på «Følg en aksje» er et tall og ikke det
vanlige volumet), `docs/hjelp.md` 166, 174, 178, 182, 194, 218, 228, 232,
246, 250 og 254 (forslagene O33–O41, og «Signalet dag for dag» med
forklaringen og linja), PRD-en FR-101, FR-201 og FR-203 med linja i
endringsloggen, `designregler.md` §2 og §4, `EXPERIENCE.md`, `docs/ux-logg.md`
(U142, U144), `docs/skjermene.md`, `epics.md` og `sprint-status.yaml`. Alle
egne, etter svarene.

**Nytt eller endret etter flettingen med main 11.12.** Ingen ny tekst er
skrevet. Disse er satt sammen av to tekster gruppen har sett:

| Tekst | Hvor | Hvem |
|---|---|---|
| «Børsometer: én rute per aksje etter bransje; overskriften sier hvilke bransjer som steg og falt mest, når den kan. Fargen er endringen, i fem trinn. Trykk på ruta for å se aksjen.» | `src/hjelpetekster.py` 346–347 | 8.39 sin tekst (T6), med «Trykk» fra ordlista (O3) |
| «Trend: snittet de siste {n} børsdagene. Kursen langt over eller under gir utslag», nå i steg 15 «Linjene i grafen», og bare når grafen har snittet (`krever`, ECH5 i 8.39) | `src/omvisning.py` 813 | forslag (O29); `krever` fra 8.39 |
| `docs/hjelp.md` 174 (Børsometer): 8.39 sine setninger om overskriften og «Vis dagen» (T4–T6) står, med 8.42 sine ord: «et trykk på ruta», «mot det vanlige for de 20 børsdagene før», «Med en dag valgt i datofeltet ser du en tidligere dag», «Trykk på en rute for å se aksjen den dagen» og «snittet …, og de teller like mye» | `docs/hjelp.md` 174 | 8.39 (egne, T4–T6) og 8.42 (forslag O33–O41) |
| `docs/hjelp.md` 194 (under grafen): «Båndet og søylene viser Bevegelse og Interesse i grafen, som snittet viser Trend.», «… I ved den gule streken i volumet med en liten strek i samme gul og «Grense (Interesse)» i brunt.», «Det lyse båndet rundt kurslinja er Bevegelse, det vanlige svinget: …» og «Den mørke streken over søylene er det vanlige volumet, medianvolumet de 20 børsdagene før, og den gule er grensen for Interesse, 1,5 ganger medianen: …» | `docs/hjelp.md` 194 | 8.39 (den gule streken, svaret kl. 11:30) og 8.42 (forslag O37) |

Spørsmål 28 under gjelder «Med «Vis dagen»» i tre tekster fra 8.39.

**Etter tilleggene 11.12 kl. 17:29–17:50.** Tekstene som er nye eller endret,
ordrett. `{n}` er tallet fra Parametre.

*Tillegg A* (ingen tekst endret). Bildene:
[før](8-42-boksen-foer.png) og
[etter](8-42-boksen-etter.png), boksen «Slik leser du
signalet» på oversikten, 1280 px, demoen.

*Tillegg B, kildelinja* (`src/templates/_kildelinje.html` 8; gruppens form):

| Side | Linja i demoen | Linja i den ekte versjonen | Hvor |
|---|---|---|---|
| Oversikten og Min liste der (`/?vis=min`) | «Demo Børs · fredag 09.10 · 18 aksjer» | «Oslo Børs · {ukedag} {dd.mm} · {n} aksjer» | `index.html` 271 |
| Børsometer | «Demo Børs · fredag 09.10 · 18 aksjer i 9 bransjer» | «Oslo Børs · {ukedag} {dd.mm} · {n} aksjer i {m} bransjer» | `boersometer.html` 36 |
| Aksjesiden | «Demo Børs · fredag 09.10» | «Oslo Børs · {ukedag} {dd.mm}» | `aksje.html` 66 |

Ordlista: raden «kildelinja» med formen «Oslo Børs · torsdag 10.12 · 18
aksjer» (gruppens), og forklaringen etter (egne).

*Tillegg C*

| Tekst | Hvor | Hvem |
|---|---|---|
| «Kurs (justert)», navnet på kurslinja | `aksje.html` 227 | gruppens |
| «Kurs (justert):», tittelen på hjelpen `utbyttejustert` | `hjelpetekster.py` 509 | egne, etter navnet |
| «… og «fredag 09.10» på linja under, i samme størrelse, skrift og farge, …» | `docs/hjelp.md` 178 | egne |
| «B under kursnavnet «Kurs (justert)» med en liten rute …» | `docs/hjelp.md` 194 | egne |
| FR-202: «Kurslinja heter «Kurs (justert)», og «Mer om grafen» sier at kursen er justert for utbytte og splitt.» | `prd.md` 804–805 | egne, etter gruppens svar |
| Ordlista: «Kurs (justert)» – «navnet på kurslinja i grafen: kursen EODHD har regnet om bakover, justert for utbytte og splitt, fordi appen ikke kan skille dem»; ikke bruk «Kurs (justert for utbytte)» | `docs/ordlista.md` | egne, etter gruppens svar |

*Tillegg D, «Mer om grafen»* (`src/templates/aksje.html` 374–417). Bildene:
[390 px](8-42-mer-om-grafen-390.png) og
[1280 px](8-42-mer-om-grafen-1280.png), BRFE i demoen.

| Rad | Tekst | Hvem |
|---|---|---|
| Øverst | «Grafen viser {fra} til {til}. Kursen er justert for utbytte og splitt.» | gruppens |
| Linjene | «Kursen» · T «Trend: snittet de siste {n} børsdagene. Kurs langt over eller under gir utslag.» (etter svaret på spørsmål 33; skissen sa «dagene») · B «Bevegelse: det lyse båndet er vanlig sving de {n} børsdagene før. Kurs utenfor båndet gir utslag.» · stiplet «Hovedindeksen, regnet om så den starter på aksjens kurs. Over den stiplede = bedre enn indeksen.» | gruppens |
| Merkene på kurslinja | «Positiv · signalstyrke {terskel} eller mer» · «Negativ» · «Blandet» · «Regnet i ettertid · {n} av {m} dager» · «Justeringsdag · {n} det siste året, sist {dato}» | gruppens; «dager» bøyd etter tallet |
| Volumet | I «Interesse: den gule streken ({faktor} × vanlig volum). En søyle over streken gir utslag.» · «Vanlig volum de {n} børsdagene før» | gruppens |
| For skjermleser i raden for indeksen | «Indeksen er {symbol}, og den starter på aksjens kurs {dato}.» | egne, symbolet og startdagen fra den gamle teksten |
| For skjermleser i raden for positiv | «{n} dager i grafen, {m} i ettertid: {dato} ({retning}, {s} av 3, i ettertid), …» | fra før (8.8) |
| Uten merke, når det gjelder (spørsmål 29 og 30) | «Kursserien begynner …, så grafen viser bare det den har.», «Dagen er merket med en strek.», «{dato} har ingen kurs, så grafen slutter …», «Indeksen går bare til …», «Hovedindeksen kunne ikke leses, så den er ikke tegnet.», «Hovedindeksen mangler for perioden, så den er ikke tegnet.», «Signalet er lagret fra …, etter den siste dagen i grafen, så grafen har ingen prikker.», «Ingen av dagene i grafen hadde signalstyrke {n} eller mer.», «Signalet er lagret fra …; før den dagen er det ikke lagret noe signal.», «Det siste året var det {n} justeringsdager, den siste {dato}.» / «Ingen justeringsdager det siste året.», «Streken mangler for {n} dager i grafen, fordi det var for få dager før, eller det vanlige volumet var 0.» | fra før |
| `docs/hjelp.md` 194 | «Der står øverst hvilke dager grafen viser, og at kursen er justert for utbytte og splitt, og så tre grupper, «Linjene», «Merkene på kurslinja» og «Volumet», med én rad per linje eller merke og merket tegnet som i grafen til venstre, i vanlig skrift. En rad står bare når grafen har det raden forklarer, og raden for justeringsdagen sier hvor mange det var det siste året og den siste.» | egne |
| FR-202 | «Detaljene står bak «Mer om grafen», med én linje øverst og tre grupper, «Linjene», «Merkene på kurslinja» og «Volumet», med én rad per ting og merket tegnet som i grafen til venstre, i vanlig skrift.» | egne |

Tatt ut av avsnittet, fordi skissen erstatter dem: «Rund prikk er positiv,
firkant negativ og rute blandet.» (radene har formene), «En prikk med hvit
midte og stiplet kant er regnet i ettertid.» (raden har merket), «kilden
regnet de eldre kursene om, så sluttkursen og endringen stemmer ikke helt
den dagen» (forklaringen står ved endringen, FR-407), «Kursen og snittet er
tegnet på kursen justert for utbytte, og indeksen er regnet om til samme
skala.» og «Ligger aksjens linje over den stiplede, har aksjen gått bedre enn
indeksen fra startdagen til den dagen.» (radene sier det samme kortere).

*Tillegg E:* bygget etter svaret 11.12 kl. 20:20 på spørsmål 31; se under.

**Etter svaret 11.12 kl. 20:20** (spørsmålene 28, 31, 33 og 35). Tekstene som
er nye eller endret, ordrett:

| Tekst | Hvor | Hvem |
|---|---|---|
| «Laget av KI. Regelforklaringen er kortene under «Hvorfor signalet ble …» øverst på siden.» | `aksje.html` 493 | forslaget i spørsmål 31, gruppen sa ja |
| «{merket for en tekst skrevet for hånd} Regelforklaringen er kortene under «Hvorfor signalet ble …» øverst på siden.» (demoen) | `aksje.html` 489 | samme, egne for demoen |
| «Om sjekkene», overskriften på KI-delen med T, B og I (var «Sjekkene») | `ki_oppsett.py` 64 | egne, forslaget gruppen ba om |
| «… deles på samme måte, i «Om sjekkene», med T, B eller I …» | `docs/hjelp.md` 208 | egne |
| FR-607: «… teksten om aksjen i FR-706 («Om sjekkene», «Retningen», …» | `prd.md` 1683 | egne |
| «Trend: snittet de siste {n} børsdagene. Kurs langt over eller under gir utslag.» | `aksje.html` 382 | gruppens, med ordet fra svaret på spørsmål 33 |
| «justert for utbytte og splitt» i stedet for «justert for utbytte» i hjelpetekstene `boersometer_endring`, `endring`, `trend`, `grafen` og `grafen_uten_snitt` | `hjelpetekster.py` 385, 499, 697, 773, 782 | forslaget i spørsmål 35 |
| Det samme i etiketten til grafen, «… den tykke linja er kursen justert for utbytte og splitt …» | `aksje.html` 233 | samme |
| Det samme i hjelpen: «regnet på kursen justert for utbytte og splitt» og «på kurs justert for utbytte og splitt som endringen ellers» | `docs/hjelp.md` 178 og 236 | samme |
| «Med en dag valgt i datofeltet sier linja det samme for den dagen, …» (var «Med «Vis dagen» …») | `docs/hjelp.md` 174 | 8.39 sin tekst, med ordet fra forslaget i spørsmål 28 |
| «… står også ved alle knappene, men ikke med en dag valgt i datofeltet, der kortene øverst har dagen.» (var «men ikke med «Vis dagen»») | `docs/hjelp.md` 178 | samme; ikke nevnt i spørsmål 28, men samme setning som FR-201 |
| FR-106: «Med en dag valgt i datofeltet står grunnene for dagen, …» | `prd.md` 615 | samme |
| FR-201: «… står ved alle knappene unntatt med en dag valgt i datofeltet, der kortene øverst har dagen.» | `prd.md` 783 | samme |
| To daterte linjer i endringsloggen for PRD-en (FR-607 og FR-106/FR-201) | `prd-endringslogg.md` nederst | egne |

Hjelpeteksten `utbyttejustert` hadde ikke ordene og er uendret. Prompten,
KI-formene og kontrollen er ikke endret (testen
`test_prompten_formene_og_kontrollen_er_urort`).

*Tillegg F* (ingen tekst endret). Bildene:
[før](8-42-maanedslinja-foer.png) og
[etter](8-42-maanedslinja-etter.png), linja over
kalenderen på `/aksje/BRFE?maaned=2026-09`, 1280 px, demoen.

**Etter gjennomgangen 11.12** (de lave funnene og svarene 12.12 kl. 00:45 på
spørsmål 38–42). Linjene er på grenen etter T5.

| Tekst | Hvor | Hvem |
|---|---|---|
| «Interesse: den gule streken ({faktor} ganger vanlig volum). En søyle over streken gir utslag.» (var «×») | `aksje.html` 423 | forslag (L3) |
| «EODHD regner kursen om bakover ved hvert nytt utbytte og hver splitt, så et ordinært utbytte ikke ser ut som et kursfall. Endringen, sjekkene og kursgrafen bruker den.» | `hjelpetekster.py` 510, `utbyttejustert` | forslag (L4); «de 3» er tatt ut, så vinduet ved «Endring» holder 60 ord |
| «Trend: kursen er … snittet de siste {n} børsdagene.» (var «snittet siste {n} dager») | `omvisning.py` 293 og 296 | forslag (L5) |
| Forklaringen over kalenderen: «– ikke vurdert» / «En børsdag uten lagret vurdering.» (alltid), og når måneden har dem: «– ikke børsdag» / «Børsen var stengt.», «– ikke i lista» / «Aksjen var ikke i lista den dagen, så appen vurderte den ikke.», «– hentingen feilet» / «Hentingen av aksjen feilet den kvelden.», «– ingen kurs fra dagen» / «Hentingen fikk ingen kurs fra dagen.», «– signalet kunne ikke regnes» / «Serien var for kort eller hadde hull.», og «– utenfor børskalenderen, som begynner i {år}» / «Appen kan ikke si om dagen var børsdag.» | `historikk.py` 325–331, brukt i `aksje.html` 553 | egne (L7); tekstene etter «–» er de kalenderen viser (`markedsoversikt.py`) |
| «… og «– ikke vurdert», med en rad til for hver annen tekst etter «–» som måneden har, som «– ikke børsdag», «– ikke i lista» eller en grunn.» | `docs/hjelp.md` 182 | egne (L7) |
| Brikken «T +1», «B 0» eller «I -1» øverst i kortet for sjekken (var bokstaven alene) | `aksje.html` 139 | forslag (L8) |
| «Dagene med signalstyrke {n} eller mer:», så radene «Positiv», «Negativ» og «Blandet», hver bare når grafen har en slik dag (var «Positiv · signalstyrke {n} eller mer» og alle tre radene) | `aksje.html` 406–407 | gruppens (T1 og L2) |
| «Grafen viser … til …. Kursen og snittet bruker den samme kursen, justert for utbytte og splitt.» (uten snitt: «Kursen er justert for utbytte og splitt.», som før) | `aksje.html` 380 | egne, etter svaret på T2 |
| «Bevegelse: det lyse båndet rundt forrige dags kurs er vanlig sving de {n} børsdagene før. Kurs utenfor båndet gir utslag.» | `aksje.html` 389 | forslag (T2) |
| «Hovedindeksen, regnet om så den starter på aksjens kurs den første dagen i grafen. Over den stiplede = bedre enn indeksen.» (datoen i stedet for «den første dagen i grafen» når indeksen mangler den dagen) | `aksje.html` 391 | forslag (T2), datoen er egne |
| «… og at kursen og snittet bruker den samme kursen, justert for utbytte og splitt, …» | `docs/hjelp.md` 194 | egne (T2) |
| «Signalet regnes fra {dato}, etter den siste dagen i grafen, så grafen har ingen prikker.» og «Signalet regnes fra {dato}; før den dagen er det ikke lagret noe signal.» (var «Signalet er lagret fra …», med første rad, også en grunn) | `aksje.html` 411–412 | forslag (T4) |
| «Under grafen står datoen signalet regnes fra, den første dagen med signal for aksjen, den samme som i linja «Signalet regnes fra …» på siden, og før den er det ingen prikker.» | `docs/hjelp.md` 186 | egne (T4) |
| «Vanlig omsetning de 3 siste månedene: ca. {n} MNOK om dagen, …» (var «Median omsetning …») | `folg.html` 52 | egne (T5) |
| «Vanlig daglig omsetning de 3 siste månedene er {n} MNOK, …» (var «Median daglig …») | `folg.html` 57 og `valg.py` 137 | egne (T5) |
| «Ordnet etter vanlig omsetning de 3 siste månedene, ikke etter kursen eller signalet.» | `folg.html` 143 | egne (T5) |
| Kolonnen «Omsetning», under: «vanlig per dag, 3 mnd.» (var «median per dag, 3 mnd.») | `folg.html` 147 | egne (T5) |
| «Alle ga +1, så retningen er …», «Begge ga -1, …», «Den ga +1, …» (var «pekte opp/ned») og «Sum: to av tre slo ut og ga +1: …» (var «og pekte opp») | `omvisning.py` 252, 266 og 345 | egne (T5) |
| «… ordner etter vanlig omsetning de 3 siste månedene, …», «Omsettes den vanligvis for mindre enn 32 MNOK om dagen de 3 siste månedene, …» og «… regnes den vanlige omsetningen av kursene i appen, …» | `docs/hjelp.md` 246 | egne (T5) |
| Ordlista: «median» i «Ikke bruk» for Interesse, og «median», «medianen» for «det vanlige», med «vanlig omsetning» på «Følg en aksje»; unntaket for tallene gjelder bare avsnittet om båndet og søylene; «uten retning» er lov på sidene bare i KI-oppsettet; et nytt punkt «Ord med «om …»» erstatter «Median» om omsetningen | `docs/ordlista.md` | egne (T5) |

## Det som ikke er slått opp

- **Vedtakene 05.12 kl. 23:04–23:15 og 23:21** står ikke ordrett i noen kilde
  som er lest (se «Grunnlaget»). Hva tekstsjekken 05.12 fant om «1 egen» /
  «3 egne», er heller ikke kjent.
- **eodhd.com/help/plans** er ikke åpnet; ingen nettverkskall er gjort. Ett år
  på gratiskontoen står som gruppens kilde, sjekket 05.12.
- **Den ekte basen** er ikke lest, så første dag med signal i den ekte
  versjonen er ikke kjent. `docs/hjelp.md` 182 sier at dagene før første
  henting er regnet i ettertid «fra 2026».
- **Hendelsene til `input type="date"`** i Edge, Chrome, Firefox og Safari, og
  om `change` kommer for hvert tastetrykk når datoen er gyldig, er ikke prøvd i
  en nettleser.
- **Hvordan ruta i Børsometer ser ut** for en dag før signalet, er bare lest i
  koden (`boersometer.py` 319–329), ikke sett.
- **Hva 8.39 endrer,** utover instruksjonen kl. 19:10, steg 4, og PRD-sjekken
  punkt 8: spesifikasjonen er ikke skrevet ennå.
- **Appen er ikke kjørt,** og ingen tester er kjørt (del 1: uten pytest).
  Antall ord i de nye hjelpetekstene er ikke telt.

*Ferdig 2026-12-12:* flettet i `73181944` (#215) etter gruppens svar kl. 11:15, låst til head-en `eb53b2d3`, med CI grønn i alle fire jobbene (run 48962301899). Avvikene står som bygget. Radene står i `docs/kvalitetssikring.md`.
