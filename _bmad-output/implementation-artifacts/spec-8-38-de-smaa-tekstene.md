---
title: 'Story 8.38: De små tekstene'
type: 'feature'
created: '2026-12-09'
updated: '2026-12-09T19:56'
status: 'draft'
route: 'dispatch'
baseline_commit: '796daf9e'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-37c-omvisningen.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-41-tilbake-lenken.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/docs/ai-prompts/2026-12-07.md'
  - '{project-root}/docs/ai-prompts/2026-12-08.md'
  - '{project-root}/docs/ai-prompts/2026-12-09.md'
  - '{project-root}/docs/ux-logg.md'
---

Skrevet 09.12 kl. 19:47 (`date`) på grenen `story-8-38-de-smaa-tekstene`, som
står på `796daf9e` (`origin/main`). **Ingenting er bygget:** ingen kode, ingen
tester og ingen dokumenter utenom denne spesifikasjonen og føringen av den.
Del 2, steg 2, sier «Spesifikasjonen først, med ett akseptkriterium per punkt i
del 1 og 2». Storyen bygges når gruppen har svart på spørsmålene på middels og
høyt (regel 25). De lave bygges med forslaget etter den stående regelen 08.12
kl. 21:43 («Lave som foreslått», del 3, steg 0).

Storyen har tre deler. Del 3 kom kl. 19:34 og ble erstattet av en ny versjon
med en setning om steg 10 (gruppen kl. 19:40). Den nye versjonen gjelder.
«Bygg først når alle tre er inne» (del 3, steg 0): alle tre er inne.

## Storyen

Som **bruker som leser sidene for første gang** vil jeg at de små tekstene
sier det appen faktisk gjør, med de samme merkene som i tabellen, så jeg ikke
må gjette hva en knapp, et merke eller et spørsmålstegn betyr.

## Grunnlaget

Alt er lest ordrett i denne økta. Del 1–3 og tilleggene ligger i scratchpad og
føres i dagsfila 09.12 av vinduet; dagsfila på `796daf9e` har bare beskjeden
kl. 19:32 (`docs/ai-prompts/2026-12-09.md` 212–225).

| Kilde | Hva den avgjør |
|---|---|
| Del 1 av 2 (scratchpad `instruks-8-38-del-1.txt`), vedtak 05.–07.12 | Steg 1: det som alt var lovet 8.38, «test som feiler først, i demoen og i den ekte versjonen». Steg 2: Følg-siden, U134, U141, U147. Steg 3: Innstillinger, demostripa, «?» ved «Oppdatert», spørsmålstegnene i gull |
| Del 2 av 2 (`instruks-8-38-del-2.txt`), vedtak 05.–07.12 | Forklaringslinja, den gule boksen, Børsometer, lukkelinja, hjelpen ved «Oppdatert», hjelpen for Signalstyrke med merker, merkene i tekstene |
| Del 3 av 3, ny versjon (`instruks-8-38-del-3-ny.txt`), gruppens svar 09.12 kl. 19:34 og 19:40 | KI-oppsettet (9b) flyttes fra 8.42 til 8.38 (svarene 05.12 kl. 22:50 og 23:03); omvisningen steg 9 og «Signalet forklart»; funnene i steg 6, 7, 10 og 22 |
| Beskjeden kl. 19:32 (`2026-12-09.md` 225) | Steg 6 og 22 |
| Tillegget kl. 19:34 (`instruks-1934-8-38.txt`) | Steg 7. Står også i del 3, steg 3 |
| Svaret 08.12 kl. 20:36 (`spec-8-41-tilbake-lenken.md` 589–600) | S1 og S2 på «Følg en aksje» |
| Tillegget 09.12 kl. 19:42 (`instruks-8-38-tillegg-1942.txt`), gruppens svar, rådet anbefalte det | Steg 10 (samme tekst som del 3) og steg 12 gjort visuelt, som steg 10 (AK40) |
| Beskjedene 07.12 kl. 11:12–11:44 (`2026-12-07.md` 244–352) | Gul strek i forklaringene, samme høyde på kolonneoverskriftene, stegkortene, overskriftene på Børsometer |
| Svarene om 8.34, 07.12 kl. 16:14 (`2026-12-07.md` 384–398) | «Alle tre svarene føres og bygges i story 8.38» (384): svar 2 og 3 (svar 1 er «la det stå») |
| Svaret 08.12 kl. 17:44, steg 2 (`2026-12-08.md` 432) | Rekkefølgen og lista over hva 8.38 er |

Svarene 05.12 kl. 22:50 og 23:03 om KI-oppsettet står ikke ordrett i noen
dagsfil (`2026-12-08.md` 385: «Ingen blokk om KI-oppsettet fra 05.12 er limt
inn eller ført»). De står bare slik del 3 gjengir dem.

### Hva som flyttes fra 8.42

`docs/ai-prompts/2026-12-08.md` 523: «Dag for dag, 9b (KI-oppsettet), U144 og
ordlista med avvikslista bygges som én story etter den, 8.42.» Del 3 flytter
9b til 8.38. 8.42 har verken blokk i `epics.md` eller linje i
`sprint-status.yaml` (søkt på «8.42», «8-42» og «9b»), så ingenting må rettes
der for at 9b ikke skal stå to steder. Det står likevel ett sted:
`spec-8-37c-omvisningen.md` 572–573 («KI-oppsettet i «Signalet forklart»
bygges i 8.42 (9b)»). Det får en Rettet-linje når 8.38 føres (spørsmål 29),
ikke nå, fordi 8.37c føres i en annen arbeidskopi. 8.42 er etter dette dag for
dag, U144 og ordlista med avvikslista.

## Står alt på main

Slått opp i `796daf9e`. Disse punktene bygges ikke, men voktes av testene.

| Punkt | Hvor | Merknad |
|---|---|---|
| 07.12 kl. 11:44, steg 3: omvisningen, steg 5, raden «Skilte seg ut» med gul strek og ring | `src/omvisning.py` 447–448 («står øverst, med gul strek til venstre»), ringen 956 | Bygget i 8.37c |
| Forklaringslinja: regnes av appen, en grunn med 0 faller bort, ingen linje når alt er målt | `src/markedsoversikt.py` 512–556 (`maalte_aksjer`), `index.html` 262–264, `tests/test_aksjer_som_venter_8_34.py` 361–362 | Bare ordlyden er ulik, og den er et spørsmål (spørsmål 2) |
| Steg 16 har teksten fra del 4 av omvisningen ordrett | `src/omvisning.py` 660–684 | Bare ringen rundt det nye oppsettet mangler (AK38) |
| «Både +1 og -1 teller som utslag.» | `index.html` 283 («Slik leser du signalet»), `tests/test_app.py` 2334 | Setningen finnes; i hjelpen for Signalstyrke står den ikke |
| «Lukk»-knappen, Esc og et nytt trykk på samme «?» lukker hjelpen | `_hjelp.html` 30, `src/static/hjelp.js` 92–98 og 137–140 | Bare linja nederst endres (AK22) |
| En bransjeknapp med 0 er grå og kan ikke trykkes | `folg.html` 115–117, `stil.css` 1356 | Mønsteret brukes for «Målt omsetning» (AK10) |
| 32 kommer fra parametrene til «Følg en aksje» | `valg.GRENSE_MNOK = 32.0` (`src/valg.py` 57), `grense=valg.GRENSE_MNOK` (`app.py` 3347), `ferdige_lister.py` 364–365 | Brukes i de nye tekstene |
| Notater av sletter ingenting | `src/innstillinger.py` 67–74 skriver bare valget; sidene lar være å lese notatene (`app.py` 1823, 1949, 2200) | Påstanden stemmer |
| «Retning … Ikke et råd om å kjøpe eller selge.» i boksen på oversikten | `index.html` 290 | Fra sjekken 08.12 (`2026-12-08.md` 399, gruppe A), ikke i del 1–3 |
| «Gratiskontoen hos EODHD gir kurser ett år tilbake» | `docs/installasjon.md` 85, `docs/kilder-og-rettigheter.md` 30, `_egne.html` 78 | Påstanden i steg 10 stemmer med repoet |
| «I år» fra 1. januar, «1 år» de siste 12 månedene | `src/perioder.py` 74–89 (første børsdag fra 2. januar), `MAANEDER[ETT_AAR] = 12` (49) | Stemmer |

## Det som er slått opp

Linjenumrene gjelder `796daf9e`.

### Følg-siden

- `folg.html` 119–122: fieldset «Målt omsetning» med `valgbrikke` per verdi i
  `ferdige_lister.OMSETNINGSFILTER` (`src/ferdige_lister.py` 357–367): «Alle»,
  «Over 32 MNOK», «Under 32 MNOK», «Ikke målt ennå». Ingen tall, ingen `tom`,
  ingen `disabled`, ingen linje under.
- Tallene på bransjene (`folg.html` 117, `app.py` 3303) teller alle som kan
  følges, uavhengig av de andre filtrene og søket, og skriptet endrer dem ikke.
  Det låses av `tests/test_vis_meg_rundt_8_26.py` 1428–1436 (VG5).
- Tom liste: `folg.html` 143, «Ingen aksjer passer med søket og filteret.»,
  slått av og på av `hjelp.js` 1211. Ingen «Vis alle».
- `hjelp.js` 1185 tar den første `a.valgbrikke` i skjemaet som «Alle», og 1186
  skjuler hver `button[type=submit]` i skjemaet. «Vis alle» må stå slik at
  ingen av dem treffer den.
- Merket i lista: `folg.html` 91, `<span class="utenformerke">Utenfor
  målingen</span>` uten `title` og uten noe å trykke på. På Følg-siden får en
  aksje som ikke er målt, «ikke målt ennå» i stedet (`Foelgbar.utenfor`,
  `ferdige_lister.py` 418–423). Andre steder har merket `title` fra
  `valg.utenfor_tekst` (`index.html` 63, `aksje.html` 51, `boersometer.html`
  118), som skriver «32» som tekst (`valg.py` 114 og 120).
- S1: `folg.html` 40, `Appen følger alt <a href="/aksje/{{ valgt.kode }}">`
  uten `fra`. `folg_side` setter `g.fra_folg` (`app.py` 3250), ikke
  `g.fra_aksje`, som `aksjelenke` leser (2928–2932). Unntaket i
  `tests/test_tilbake_lenken_8_41.py` 1138 må tas bort.
- S2: `folg.html` 34, `<a href="/#dine-egne-aksjer">Dine egne aksjer</a>`.
  `VALG_TILBAKE` (`app.py` 3215–3219) har adressene for oversikten og Min
  liste.
- Demoen og den ekte bruker samme mal. Demoen starter med full liste (18 =
  `valg.TAK`), og har 9 aksjer som kan følges: 3 over, 2 under og 4 ikke målt
  (`tests/test_foelg_en_aksje_8_22.py` 386–395). Ingen knapp under «Målt
  omsetning» er 0 i demoen; testen for 0 trenger en egen testbase.

### Innstillinger

- `innstillinger.html` 10: overskriften uten «?». 23, 34 og 49: de tre tekstene
  i dag. 51: linja nederst, «Valgene gjelder alle sidene og lagres på denne
  maskinen.» 41–42: «uten «?», fordi forklaringen står under bryteren»
  (gruppens svar 10.11 kl. 22:59).
- Valgene lagres i basen, tabellene `innstilling` (`0011_innstillinger.sql`
  10–13) og `notatvalg` (`0012_notat.sql`), og gjelder alle sidene gjennom
  `_innstillingene` (`app.py` 731–742). Demoen bruker `demo.db`, som lages på
  nytt ved hver start (`start/start.ps1` 264–266), og `docs/hjelp.md` 226 sier
  det: «I demoen lagres de i demobasen, som lages på nytt hver gang demoen
  starter.»
- KI-bryteren ved hver tekst (`aksje.html` 398–402, `index.html` 471–475)
  poster til `/ki` (`app.py` 2740–2773), som skriver det samme valget
  `vis_ki_tekst` som Innstillinger. Det er ingen bryter per tekst.
- Hjelp av skjuler «?» (`_hjelp.html` 12) og «Omvisning» (`app.py` 693–694,
  `_ramme.html` 74). Hjelpetekstene er faste strenger uten KI
  (`src/hjelpetekster.py` 3).
- KI-teksten sjekkes før den vises: ved hentingen (`ki_modell.py` 155) og ved
  visningen (`ki_visning.py` 119–138). Merket er «Laget av KI» (`aksje.html`
  427, `index.html` 470); i demoen har tekstene skrevet for hånd et annet merke
  (`ki_visning.py` 89).
- Notatene: ett kort per aksje (`notater.py` 9–12), med signalet den dagen
  (`_notat.html` 31 og 44) og «Etterpå» (61–68). «Mine notater» er knappen i
  stripa (`_ramme.html` 67), panelet (118) og delen i Min liste (`index.html`
  447–448).

### Demostripa og «Oppdatert»

- `_ramme.html` 95: «Demoversjon. {{ eksempeltall_merke }} Ekte kurser trenger
  en gratis nøkkel fra EODHD: se Den ekte versjonen ↗.», med
  `EKSEMPELTALL_MERKE = "Eksempeltall: oppdiktede selskaper og kurser, ikke data
  fra Oslo Børs."` (`app.py` 520). Ingen regel holder den på én linje
  (`stil.css` 127–143).
- «Oppdatert …» står i `_ramme.html` 83 på alle seks sidene. «?» står bare på
  oversikten og Min liste (`index.html` 141, bare når tabellen har rader) og
  aksjesiden (`aksje.html` 11). Børsometer, «Følg en aksje» og Innstillinger
  har ingen. Vinduene er ulike: `index.html` 530 (`data_hentet`,
  `neste_henting`, `uten_data` eller `tatt_inn_uten_kurser`) og `aksje.html`
  574 (`data_hentet_aksje`, `neste_henting`).

### Spørsmålstegnene

- `stil.css` 178–183: `button.hjelpeknapp` er 44 × 44 px med en sirkel på 21 px
  i `--blekk` og hvitt tegn; 195–198 hvit sirkel i stripa og over kolonnene.
  Ingen regel for mobil.
- Omvisningens ring: `.omvisning-ring`, `border: 3px solid var(--oransje)`
  (`stil.css` 1708–1709). `--oransje: #F2B53A` (71). Det finnes ingen egen
  gulltone. «?» tegnet i omvisningen er `<span class="hjelpeknapp
  omvisning-sp">` (`omvisning.py` 920, `stil.css` 1660–1662).
- Det finnes ingen mørk modus (`prefers-color-scheme` står ikke i stilarket).
  Mørk bakgrunn er stripa og kolonneraden på oversikten, begge `--blekk:
  #16181D` (`stil.css` 53, 126, 479).

### Oversikten, Børsometer og hjelpen

- Den gule boksen: `index.html` 151–154, «{% if eksempeltall %}Eksempeltall: {%
  endif %}{{ venter }} … i lista tas i bruk ved hentingen etter {{ tidsgrense()
  }}.» og i demoen «Demoen henter ikke, så den tas ikke i bruk her.» Tallet er
  `egne.ventende` (`app.py` 3186), klokkeslettet `grensen_som_tekst` fra
  `boersdag.TIDSGRENSE` (`markedsoversikt.py` 761–765).
- Børsometer: merket står sist i `a.rute` (`boersometer.html` 118). Det har
  ingen regel i ruta (`.rute .utenformerke` finnes ikke), og plassregningen i
  `src/boersometer.py` (717, 748) regner ikke med det. Ingen test.
- Hjelpevinduet: `_hjelp.html` 21–49. Linja nederst (46): «Lukk med «Lukk», Esc
  eller et nytt trykk på samme «?».» Teksten er ren tekst (37), uten merker.
- Hjelpetekstene for Signalstyrke og de andre: `hjelpetekster.py` 440–585
  (`uten_ramme`, `ringen`, `signalstyrke`, `ikke_raad_kort`, `uten_styrke`,
  `retning`, retningene, `*_aksje`, `trend`, `bevegelse`, `interesse`), 217–237
  (`boersometeret`, `boersometeret_ruta`), 822–831 (`ikke_raad`). «Gul strek»
  har ingen nøkkel og ingen «?».
- Vinduene: `index.html` 520–525 (`hjelp-signalstyrke`, `hjelp-retning`),
  `aksje.html` 583–596 (`hjelp-styrke`, `hjelp-retning-aksje`, én per sjekk),
  `boersometer.html` 197.

### Grensene for hjelpetekstene

- Høyst 3 setninger per tekst: `tests/test_hjelpetekster.py` 669–676.
- Høyst 50 ord per tekst: `tests/test_vis_meg_rundt_8_26.py` 1419–1424.
- Høyst 60 ord per vindu på aksjesiden og Børsometer:
  `tests/test_aksjesiden_8_20a.py` 389–410 og
  `tests/test_boersometeret_8_20b.py` 261–267 (linjene `vist` og `lukkes`
  telles ikke).
- Ordlista: `VALGT_BORT` i `tests/test_hjelpetekster.py` 631–644, med
  `\balle tre\b` og `\bde tre\b`, sjekket i hjelpetekstene (678–682) og på
  sidene (684–703). Regelen står i `designregler.md` 110: «Tall med sifre, også
  små: «3 av 3 sjekker», ikke «alle tre».»
- Rådordene i hjelpen: `RAADSORD` i `tests/test_hjelpetekster.py` 218–234 (med
  `\bkjøp`, `\bselg`, `\bhandl`); bare nøkkelen `ikke_raad` er unntatt
  (238–244).

### Merkene i tabellen

`src/templates/_brikker.html`:

- `brikker(sjekker, stor=false)`, linje 4–6: T, B og I med verdien («T -1», «B
  +1», «I 0»), klassene `pluss`, `minus` og `null`.
- `retningspille(retning)`, 8–10: «↑ Positiv», «↓ Negativ», «↔ Blandet», «–
  Ingen»; symbolene fra `markedsoversikt.py` 55–60.
- `styrke(verdi, antall, terskel)`, 25–29: `pille tre-av-tre` ved 3 av 3,
  `pille to-av-tre` ved terskelen eller mer, ellers `styrketall`.

Tabellen på oversikten skriver styrkepillen selv (`index.html` 108–111) og
bruker `brikker` (112) og `retningspille` (124). Børsometer skriver pillene
selv (`boersometer.html` 109 og 167). Omvisningen har Python-kopier
(`omvisning.py` 84–119: `brikke`, `brikkene`, `styrkepille`,
`retningspille`).

**Minustegnet** er vanlig bindestrek: `tallformat.fortegn` (`src/tallformat.py`
125–131) gir `f"{verdi:+d}"`, etter regel 21. U+2212 står ingen steder i malene
eller i `hjelpetekster.py`.

**CSS:** `.brikke` og `.retningspille` er globale (`stil.css` 263–282).
`.pille` har stil bare under `:where(.side-oversikt)` (616–624) og i
`.historikk`, `.sumrad` og `.noekkeltall` på aksjesiden (887–907). En pille i
et hjelpevindu eller i KI-teksten på aksjesiden har ingen stil i dag.

### KI-oppsettet (del 3)

- **Teksten om aksjen:** formene i `src/ki_formene.py`: `SJEKKENE` (58–74),
  `MED_RETNING` og `UTEN_RETNING` (77–78), `SAMME_VEI` og `MOTSATT_VEI` (84–85),
  `RETNINGSORDENE` og `setning_om_retningene` (88–93, 160–169),
  `SAMME_VEI_AV_FEM` (96–99), `SKIFT` (100–104), `MERKET` (56). Lesingen:
  setningene deles på 203–208, `les_setning` (234–244) med `fullmatch`, og
  `grunner_fra_formene` (282–301). Den strenge kontrollen kaller den
  (`ki_kontroll.py` 1075). Prompten: `src/ki_prompt.py`, `PROMPTVERSJON = "7"`
  (225), `regler()` (266–298).
- **Teksten om dagen** har egne former og egen kontroll, ikke 10.16:
  `REGLER_DAGEN` (`src/ki_dagen.py` 77–110, `DAGSPROMPTVERSJON = "dag-3"`, 70)
  og `kontroller_dagen` (351–465), som leter etter formene med `finditer` og
  godtar varianter (210–266). At teksten besto, betyr derfor ikke at hver
  setning har den faste formen.
- **«og 1 andre»:** prompten (`ki_dagen.py` 100), setningen appen sender med
  prompten (129), kontrollen (`_F_ANDRE`, 243, godtar bare «N andre») og linja
  appen skriver om Min liste (`dagsgrunnlag.py` 279). Appen kan rette linja om
  Min liste der den skrives, og KI-teksten bare i visningen etter kontrollen.
- **Visningen i dag:** `ki_visning.py` `prikkede_tall` (156–169) og `ki_tekst`
  (184–200) gir `<span class="tall">` med prikket strek (`stil.css` 756 og
  1546). En tekst som ikke besto, vises aldri (`bygg_ki_visning` 119–138,
  `bygg_dagsvisning` 237–254). Alt som besto, vises som én `<p
  class="ki-tekst">` (`index.html` 478, `aksje.html` 425 og 428).
- **Linja om Min liste:** `dagsgrunnlag.py` 261–281, `MEST_NAVN = 5` (72),
  vist i `index.html` 481 med «Skrevet av appen.».
- **Demotekstene:** `src/demo_ki_dagen.json` følger formene og har «5 andre»;
  `src/demo_ki_tekster.json` har 17 rader i versjon 7, alle med setningene om
  hovedindeksen, de siste 20, de siste 5 og skift (én mangler de siste 5).

### Omvisningen

`src/omvisning.py`, `_innhold(nr, …)` fra 332, stegene i `_alle_stegene`
(932–1100):

- Steg 6 (463–472): raden «Navn – navnene med strek i tabellene» og raden med
  `omvisning-rute` «rutene i Børsometeret, uten strek».
- Steg 7 (473–494): raden `styrkepille(2, p)` «hvor mange som slo ut» (482).
- Steg 9 (512–526): «Kort om dagen: børsen, aksjene som skilte seg ut, og
  bransjene.», raden «Laget av KI», «Vis KI-tekst», det grå «Hvordan KI holdes i
  sjakk, ser du på aksjesiden.»
- Steg 10 (527–547): første kort er knappen lest fra siden
  (`fra_siden(".periodevalg li:first-child a")`) med «Siste børsdag: heter «I
  dag», «I går» eller ukedagen»; kortene «1 uke» «1 mnd» og «‹ dato ›»; «Alt
  under følger valget: indeksen, tabellen og signalet.»; det grå «… Gratisversjonen
  av kursdataene går bare ett år tilbake.»
- Steg 16 (660–684): teksten fra del 4 (se «Står alt på main»).
- Steg 22 (768–786): raden «under: én rute per aksje, samlet etter bransje»
  (775).

Den første periodeknappen heter «I dag», «I går» eller ukedagen, for eksempel
«Fredag» på en mandag (`src/perioder.py` 131–139). Demoens siste dag er
09.10.2026, så i demoen heter den som regel ukedagen.

## Det som gjøres

### Fil for fil

- **`src/templates/folg.html`, `src/ferdige_lister.py`, `src/app.py`
  (`folg_side`), `src/static/hjelp.js`:** linja under «Målt omsetning», merket
  med forklaring, navnet på filterknappen, tallene og de grå knappene, teksten
  ved tom liste og «Vis alle», S1 og S2.
- **`src/templates/innstillinger.html`:** «?», innledningen, de tre tekstene,
  linja nederst bort.
- **`src/templates/_ramme.html`, `src/app.py` (`EKSEMPELTALL_MERKE`),
  `stil.css`:** demostripa, og «?» ved «Oppdatert» på alle seks sidene.
- **`src/templates/_hjelp.html`, `src/hjelpetekster.py`:** lukkelinja, hjelpen
  ved «Oppdatert», hjelpen med merker. Hjelpetekstene må kunne ha merker; i dag
  er de ren tekst (`_hjelp.html` 37). Forslag: en rad i hjelpen er (merke,
  forklaring), og merket lages av makroene i `_brikker.html`, så ingen merker
  skrives som tekst.
- **`src/static/stil.css`:** spørsmålstegnene, samme høyde på
  kolonneoverskriftene, stegkortene, overskriftene på Børsometer, merket i ruta,
  pillene i hjelpen og i KI-oppsettet.
- **`src/templates/index.html`, `boersometer.html`, `aksje.html`, `_egne.html`:**
  gul strek, den gule boksen, «Venter på henting», U134, U147.
- **`src/ki_visning.py`** (eller en ny `src/ki_oppsett.py`), **`index.html`,
  `aksje.html`, `src/dagsgrunnlag.py`:** KI-oppsettet. `ki_prompt.py`,
  `ki_formene.py`, `ki_kontroll.py`, `ki_dagen.py` (formene, prompten og
  kontrollen) endres ikke.
- **`src/omvisning.py`:** steg 6, 7, 9, 10, 16 og 22, og spørsmålstegnet som
  omvisningen tegner.
- **`tests/test_docker.py`:** avtrykkene regnes på nytt.

### Akseptkriteriene

Hvert kriterium har en test som feiler før rettingen, i demoen og i den ekte
versjonen (en testbase under `tmp_path`, regel 22). Der et spørsmål står
åpent, gjelder forslaget når gruppen har sagt ja. Teksten i «…» er gruppens
og står ordrett.

**A. Det som alt var lovet 8.38 (07.12)**

- **AK1 Gul strek.** Boksen «Slik leser du signalet» på oversikten har raden
  «Gul strek», ikke «Halvfet og strek» (`index.html` 289), og setningene under
  står. «Slik leser du børsometeret» sier «… med gul strek»
  (`boersometer.html` 55). Ingen tekst brukeren leser, sier «halvfet» om radene
  som skilte seg ut (07.12 kl. 11:44, steg 1–2). Ord om halvfet skrift om noe
  annet står.
- **AK2 Samme høyde.** I hver tabell (oversikten, Min liste, «Følg en aksje»,
  tabellen i Børsometer og «Dine egne aksjer») står navnene i
  kolonneoverskriftene på samme høyde, ±1 px; linjene under står som før
  (steg 4). I dag `vertical-align: middle` (`stil.css` 479–481).
- **AK3 Stegkortene.** De tre stegkortene under «Din egen liste» i Min liste
  har titler med lik høyde, så teksten under starter på samme linje når kortene
  står side om side (steg 5; `_egne.html` 76–131, `stil.css` 1392–1411).
- **AK4 Overskriftene i Børsometer.** «Mål mot børsen» og «Slik leser du
  børsometeret» har samme overskriftsstil, og «Slik leser du signalet» på
  oversikten følger samme valg (steg 5; spørsmål 14).
- **AK5 «Venter på henting».** Aksjesiden sier med tre korte setninger:
  «Venter på henting: ⟨navn⟩ følges på nytt. Kursene under er fra sist de ble
  hentet. Nye kommer ved neste henting, tidligst i kveld etter kl. 22.»
  Klokkeslettet fra parametrene (svar 2, 07.12 kl. 16:14; `aksje.html` 32).
  Demoen: spørsmål 25.
- **AK6 Den eldste dagen.** Spesifikasjonen for 8.0 får en Endret-linje om at
  overskriften og linja under viser tabellens siste dag, og at «Oppdatert …»
  fortsatt bruker den eldste (svar 3, 07.12 kl. 16:14). FR-101 i `prd.md` 466
  («Ukedagen i overskriften og datoen under den er den eldste dagen blant
  radene.») rettes der den står, med en datert linje i endringsloggen. Testen:
  dokumenttesten leser linja.

**B. Følg-siden (del 1, steg 2)**

- **AK7 Linja under «Målt omsetning».** «Alle aksjene kan følges. Grensene i
  sjekkene er målt på aksjer som omsettes for over 32 MNOK om dagen. Aksjer
  under det får merket «Utenfor målingen».» 32 kommer fra `valg.GRENSE_MNOK`;
  en test bytter verdien og ser teksten endre seg.
- **AK8 Merket forklart (U141).** Ved merket, ved trykk eller mus over: «Kan
  følges. Grensene i sjekkene er ikke målt på aksjer som omsettes så lite, så
  signalet er mindre sikkert.» Teksten kan nås med tastaturet og leses av
  skjermleseren, også på mobil (et `title` alene virker ikke ved trykk).
- **AK9 Filterknappen.** Knappen heter «Under 32 MNOK (kan følges)», med 32 fra
  `GRENSE_MNOK`.
- **AK10 Tallene og de grå knappene.** Knappene under «Målt omsetning» har tall
  som bransjene (spørsmål 22). En knapp med 0 er grå og kan ikke trykkes, med
  samme klasse og `disabled` som bransjene. Blir lista tom, sier siden hvorfor,
  for eksempel «Alle aksjene er målt, så ingen står under «Ikke målt ennå».»,
  både uten skript og når skriptet filtrerer.
- **AK11 «Vis alle».** En tom liste har knappen «Vis alle», som nullstiller
  søket og filtrene (bransjene, omsetningen; sorteringen og et bytte står).
  Den virker uten skript, og skriptet skjuler den ikke og tar den ikke for
  «Alle».
- **AK12 U134.** Oversikten har én setning rett under overskriften om hva
  appen gjør (spørsmål 26).
- **AK13 U147.** Teksten over «Signalet dag for dag» er lest på nytt, og
  perioden og datoen står i to linjer eller er kortet ned (spørsmål 27).

**C. Innstillinger, demostripa og spørsmålstegnene (del 1, steg 3)**

- **AK14 Innstillinger øverst.** «?» ved overskriften og innledningen øverst:
  «Her slår du av og på hjelpen, KI-teksten og notatene. Valgene gjelder alle
  sidene og huskes på denne maskinen.» (demoen: spørsmål 6). Linja nederst
  (`innstillinger.html` 51) står ikke lenger.
- **AK15 De tre tekstene.** Hjelp: «Spørsmålstegnene og knappen «Omvisning».
  Forklaringene er faste, skrevet og sjekket av oss, uten KI. Av skjuler dem.»
  KI-tekst: som del 1, med spørsmål 5. Notater: som del 1, med spørsmål 7.
  Testen sjekker hver påstand mot det appen gjør: Hjelp av fjerner «?» og
  «Omvisning», KI av fjerner tekstene, Notater av sletter ingen rader.
- **AK16 Demostripa.** «Demoversjon: oppdiktede selskaper og kurser. Ekte
  kurser trenger en gratis nøkkel fra EODHD: Den ekte versjonen ↗.» står på én
  linje fra 1280 px (spørsmål 15) og kan bryte på smal skjerm. Lenken åpnes i
  ny fane som før.
- **AK17 «Oppdatert» på alle seks sidene.** Oversikten, Min liste (også med tom
  tabell), Børsometer, aksjesiden, «Følg en aksje» og Innstillinger har «?» ved
  «Oppdatert …» med samme vindu (spørsmål 16).
- **AK18 Spørsmålstegnene.** Alle «?» har ring i samme farge som omvisningens
  ring, lys gul fyll på lys bakgrunn, mørk fyll med gull tegn på mørk
  bakgrunn, og et felt på 28 px, også på mobil. Kontrasten oppfyller WCAG
  (spørsmål 1, høy). Omvisningen tegner dem som de ser ut.

**D. Oversikten, Børsometer og hjelpetekstene (del 2)**

- **AK19 Forklaringslinja.** Linja står under overskriften bare når tallene er
  ulike, med tallene og grunnene fra appen; en grunn med 0 faller bort; med en
  testbase der alt er målt, står ingen linje. Ordlyden: spørsmål 2.
- **AK20 Den gule boksen.** «Eksempeltall:» er borte, og boksen sier det samme
  i begge versjoner, for eksempel «1 endring i lista venter på hentingen etter
  kl. 22.», med tallet og klokkeslettet fra appen. I demoen kommer «(Demoen
  henter ikke.)» til slutt.
- **AK21 Merket i ruta.** I Børsometer ligger «Utenfor målingen» ikke over
  endringen i ruta, ved 1280 og 390 px, for hvert nivå av rutene.
- **AK22 Lukkelinja.** Linja nederst i hvert hjelpevindu er «Lukk: trykk på
  samme ? igjen, eller på «Lukk» eller Esc.», med klassen `lukkes` som før.
- **AK23 Hjelpen ved «Oppdatert».** Tre korte avsnitt: når kursene sist ble
  hentet, når nye kan komme, og hva «Ingen kurser ennå» betyr. Detaljene om
  kveldsjobben står i `docs/hjelp.md`, ikke i vinduet.
- **AK24 Hjelpen for Signalstyrke.** «hvor mange av de 3 sjekkene som slo ut,
  fra 0 til 3», tre rader med merkene fra appen: «3 av 3» med ring «alle tre
  slo ut»; «2 av 3» «to slo ut: står under «Skilte seg ut»»; «1 av 3» «én slo
  ut, uten ring». Så «Både +1 og -1 teller som utslag. Ring rundt tallet betyr 2
  eller 3.», ««–» i stedet for et tall: ingen vurdering den dagen, og teksten
  under sier hvorfor.» og «Signalet er ikke en spådom og ikke et råd om å kjøpe
  eller selge.» 3, 2 og terskelen kommer fra parametrene (`ANTALL_SJEKKER`,
  `TERSKEL = 2` i `signalberegning.py` 36). Merkene lages av makroene i
  `_brikker.html`. Spørsmål 3, 4, 17 og 18.
- **AK25 Samme form.** Hjelpen for Retning, «Gul strek», børsometeret og de tre
  sjekkene på aksjesiden har rader med merket fra appen og en kort forklaring,
  som AK24 (spørsmål 19).
- **AK26 Merkene i tekstene.** Der en tekst appen skriver (hjelpen, boksene
  «Slik leser du …», linjene på sidene) nevner resultatet av en sjekk,
  signalstyrken eller retningen, står det samme merket som i tabellen (T -1, B
  +1, I 0, 3 av 3, ↓ Negativ), med samme minustegn (bindestrek, regel 21).
  KI-tekstenes faste former og prompten endres ikke. Spørsmål 20.

**E. Funnene i omvisningen 09.12**

- **AK27 Steg 6.** Bare raden «Navn – navnene med strek i tabellene»; raden om
  rutene er borte.
- **AK28 Steg 7.** Tre rader med merkene fra tabellen: «3 av 3 – alle tre slo
  ut», «2 av 3 – to slo ut», «1 av 3 – én slo ut», i stedet for «2 av 3 – hvor
  mange som slo ut». Samme form som AK24 (spørsmål 3).
- **AK29 Steg 22.** Raden om rutene er «under: én rute per aksje, samlet etter
  bransje. Trykk på en rute for å gå til aksjesiden.»
- **AK30 Steg 10** (del 3 og tillegget kl. 19:42, med samme tekst). Kortene: «[I går] – Siste børsdag», der merket er navnet
  knappen har den dagen («I dag», «I går» eller ukedagen, lest fra siden som i
  dag); «[1 uke] [1 mnd] – Endringen over en periode»; «[‹ dato ›] – Bla, eller
  velg en dag». Linja under: «Alt på siden følger valget.» Det grå: ««I år» er
  fra 1. januar, «1 år» de siste 12 månedene. Gratiskontoen hos EODHD gir
  kurser ett år tilbake.» Testen kjører steget med siste dag i dag, i går og
  for tre dager siden og ser «I dag», «I går» og ukedagen i merket.

**F. Fra 8.41**

- **AK31 S1.** «Appen følger alt ‹navn›» på «Følg en aksje» tar med det «Følg
  en aksje» kom fra, gjennom `aksjelenke`, og unntaket i
  `test_ingen_mal_skriver_en_aksjelenke_selv` er borte.
- **AK32 S2.** «Dine egne aksjer» under teksten om full liste går dit «Følg en
  aksje» kom fra: `/min-liste#din-egen-liste` fra Min liste, ellers
  `/#dine-egne-aksjer`, med perioden og sorteringen som lenken nederst.

**G. KI-oppsettet (del 3)**

- **AK33 «Børsdagen kort fortalt» i tre deler.** Når teksten har de faste
  formene, deler appen den i «Børsen» (indeksen og hvor mange som gjorde det
  bedre), «Skilte seg ut» (antallet og snittet) og «Bransjene», med små
  overskrifter.
- **AK34 Lista over dem som skilte seg ut.** Aksjene i setningen «Blant dem var
  …» står én per linje med merkene fra tabellen: styrken («3 av 3» med ring, «2
  av 3») og retningen (↑ Positiv, ↓ Negativ, ↔ Blandet). «og 1 andre» vises som
  «og 1 annen».
- **AK35 «I Min liste».** Linja appen skriver, får samme liste med merker, og
  sier «1 annen» der den skrives (`dagsgrunnlag.py` 279).
- **AK36 «Signalet forklart» i tre deler.** «Sjekkene» (én linje per sjekk med
  T-, B- eller I-merket), «Retningen» og «De siste 20 børsdagene», der tallene
  for positiv, negativ, blandet og uten retning står med merkene for
  retningene. Setningene som ikke hører til noen av delene: spørsmål 9.
- **AK37 Ordene er de samme.** `ki_prompt.py`, `ki_formene.py`,
  `ki_kontroll.py` og `REGLER_DAGEN`/`kontroller_dagen` i `ki_dagen.py` er
  uendret (testen sammenligner med `796daf9e`). Oppsettet gjøres etter at
  kontrollen har godkjent teksten, og bare når hver setning er en fast form
  (`fullmatch`); ellers vises teksten som i dag, i én `<p class="ki-tekst">`.
  Ordene i oppsettet er de samme som i teksten, bortsett fra «1 annen». Tallene
  har prikket strek som før. Spørsmål 10.
- **AK38 Omvisningen, steg 9 og 16.** Begge ringer boksen med det nye
  oppsettet. Teksten: spørsmål 11 og 12.

- **AK40 Steg 12, visuelt som steg 10** (tillegget kl. 19:42). Tittelen
  «Dine egne aksjer» (i dag «Aksjer appen henter fordi du har valgt dem»,
  `omvisning.py` 996). Innledningen: «Legg til aksjer appen skal hente, opptil
  18 i alt. De får merket [Egen].», med merket tegnet som i appen
  (`<span class="egenmerke">Egen</span>`, `_egne.html` 34; `stil.css`
  1322–1324, `--egen: #1D4ED8`). Tre kort: «[+ Følg en aksje] – Legg til»,
  «[Fjern] – Ta ut», «[Angre] – Før kl. 22». Så «Statusen følger hentingen
  kl. 22:» og statusene som en rekke med piler: «Venter på henting – valgt i
  dag» → «Tatt inn – kursene kommer» → «Hentet – står i tabellen», der
  «Hentet» har fargen i spørsmål 30. Under, for seg: «Fjernes ved hentingen –
  tas ut etter kl. 22». Det grå: «Taket er 18. Stjernen ★ velger bare hva som
  står i Min liste.» 18 kommer fra `valg.TAK`, og «kl. 22» fra
  `grensen_som_tekst()` (`boersdag.TIDSGRENSE = time(22, 0)`). Ringen er som
  før (`anker=["#dine-egne-aksjer"]`, `omvisning.py` 997). Spørsmål 30–32.

**H. Det felles**

- **AK39 Dokumentene og rådordene.** Alle nye tekster går gjennom
  `tests/test_raadordene_9_12.py` og `VALGT_BORT`; `docs/hjelp.md`, README,
  `prd.md` med endringsloggen, `ux-logg.md`, `designregler.md` og avtrykkene
  sier det appen gjør.

## Testene

Tre nye testfiler, hver test med en docstring som begynner «Ville feilet hvis
…». Testene bruker demoen og en testbase under `tmp_path` (regel 22) og gjør
ingen nettkall (AD-8). Nettlesertestene bruker Edge eller Chrome uten hode, som
`tests/test_hjelpefeltet.py`. Testene skrives og kjøres før rettingen, og
antallet som feilet, føres under «Det som ble gjort».

| AK | Testfil | Ville fanget |
|---|---|---|
| 1 | `test_de_smaa_tekstene_8_38.py` | «Halvfet og strek» eller «halvfet skrift og strek» igjen på en side eller i `docs/hjelp.md` |
| 2 | `test_de_smaa_tekstene_8_38_nettleser.py` | en overskrift med en linje under som står 7–8 px lavere enn naboen (målt 07.12) |
| 3 | `…_nettleser.py` | teksten i kort 3 som starter høyere enn i kort 1 og 2 ved 1280 px |
| 4 | `…_nettleser.py` | ulik `font-family` eller `font-size` på de to overskriftene |
| 5 | `test_de_smaa_tekstene_8_38.py` | den gamle setningen på aksjesiden, eller «kl. 22» skrevet inn |
| 6 | `tests/dokumenttestene.py` (som for 8.41) | FR-101 med «eldste dagen» om overskriften |
| 7, 9 | `test_de_smaa_tekstene_8_38.py` | «32» skrevet inn i stedet for `GRENSE_MNOK` (testen bytter verdien) |
| 8 | begge | merket uten forklaring, eller en forklaring som bare står i `title` |
| 10 | begge | en knapp med 0 som kan trykkes, eller en tom liste uten grunn; testbase der ingen er umålt |
| 11 | begge | «Vis alle» som mangler, som skriptet skjuler, eller som skriptet tar for «Alle» |
| 12, 13 | `test_de_smaa_tekstene_8_38.py` | setningen eller linjene som mangler der de skal stå |
| 14, 15 | `test_de_smaa_tekstene_8_38.py` | en tekst som sier noe appen ikke gjør (testen slår av hvert valg og leser sidene og basen) |
| 16 | `…_nettleser.py` | stripa på to linjer ved 1280 px |
| 17 | `test_de_smaa_tekstene_8_38.py` | en av de seks sidene uten «?» ved «Oppdatert», eller to ulike vinduer |
| 18 | begge | et «?» på 44 px, eller en farge under kravet (testen regner kontrasten av tokenene i `stil.css`, som `tests/test_utseende.py` 583–593) |
| 19 | `test_de_smaa_tekstene_8_38.py` | en linje når alt er målt, eller en grunn med 0 |
| 20 | `test_de_smaa_tekstene_8_38.py` | «Eksempeltall:» i boksen, eller ulik tekst i de to versjonene |
| 21 | `…_nettleser.py` | merket som overlapper `.endring` i en rute (rektanglene måles) |
| 22 | `test_de_smaa_tekstene_8_38.py` | et vindu med den gamle linja |
| 23 | `test_de_smaa_tekstene_8_38.py` | mer enn tre avsnitt, eller kveldsjobben i vinduet |
| 24, 25 | `test_de_smaa_tekstene_8_38.py` | et merke skrevet som tekst i stedet for med makroen, eller en rad som mangler |
| 26 | `test_de_smaa_tekstene_8_38.py` | «+1», «-1» eller «3 av 3» som ren tekst i en hjelpetekst der et merke skal stå, eller U+2212 |
| 27–30 | `tests/test_omvisningen_8_37c.py` (`ORDRETT`) og storyfila | den gamle raden i steg 6, 7, 10 eller 22 |
| 40 | `test_de_smaa_tekstene_8_38.py` og `tests/test_omvisningen_8_37c.py` (`ORDRETT` 228–240, `TITLENE` 359) | den gamle tittelen eller teksten i steg 12; statusene i en annen rekkefølge enn i appen; «Egen» som ren tekst og ikke `egenmerke`; 18 eller kl. 22 skrevet inn (testen bytter `TAK` og `TIDSGRENSE` og ser teksten endre seg); «Hentet» i en annen farge enn spørsmål 30 gir |
| 31, 32 | `test_de_smaa_tekstene_8_38.py` | lenken uten `fra`, eller «Dine egne aksjer» til oversikten fra Min liste |
| 33–36 | `test_ki_oppsettet_8_38.py` | teksten i én `<p>` når formene holder; en del som mangler; «1 andre» |
| 37 | `test_ki_oppsettet_8_38.py` | en endring i prompten, formene eller kontrollen; oppsett av en tekst med en setning utenfor formene (testen lager en slik tekst og ser den vist som i dag) |
| 38 | `test_ki_oppsettet_8_38.py` og `tests/test_omvisningen_8_37c.py` | ringen rundt noe annet enn det nye oppsettet |
| 39 | `tests/test_raadordene_9_12.py`, `tests/test_hjelpetekster.py`, `tests/dokumenttestene.py` | et rådord eller et ord fra ordlista i en ny tekst |

### Eldre tester som må endres

Talt med søk, ikke lest én for én:

- **Innstillinger:** `tests/test_innstillinger.py` 75–78 og 85–88,
  `tests/test_innstillinger_ki.py` 55–57, `tests/test_tenkt_kjoep_tas_bort_8_37a.py`
  46–50 og 274, `tests/test_notater.py` 736–737 (ingen «?» på
  Innstillinger), `tests/test_omvisningen_8_37c.py` 722.
- **Demostripa:** `tests/test_demo.py` 384–385, 529–530 og 610,
  `tests/test_utseende.py` 471, `tests/test_docker.py` 3634–3645,
  `tests/test_foelg_en_aksje_8_22.py` 388.
- **Den gule boksen:** `tests/test_funnene_8_23.py` 367–384,
  `tests/test_vis_meg_rundt_8_26.py` 1190 og 1641–1660 (også README-raden
  «Tas i bruk ved hentingen etter kl. 22»).
- **Hjelpen:** `tests/test_vis_meg_rundt_8_26.py` 131 (lukkelinja) og 1542,
  1563; `tests/test_hjelpetekster.py` 471 og 483 (nøklene i vinduet ved
  «Oppdatert»), 430–534; `tests/test_neste_henting.py` 96 og 200–205;
  `tests/test_vis_meg_rundt_8_26.py` 1265–1274 («Uten ring: 0 eller 1 av 3.»).
- **Spørsmålstegnene:** `tests/test_utseende.py` 486–488, 583–593 og 622–628;
  `tests/test_funnene_8_2b.py` 830–834 (margen regnes av høyden på feltet).
- **Følg-siden:** `tests/test_foelg_en_aksje_8_22.py` 127–136 og 199–206;
  `tests/test_vis_meg_rundt_8_26.py` 902–915, 945 og 1018–1021;
  `tests/test_omvisningen_8_37c.py` 1096–1100 (steg 27 kloner knapp nr. 2 under
  «Målt omsetning»); `tests/test_tilbake_lenken_8_41.py` 1138;
  `tests/test_demoen_med_18_8_35.py` 285–294.
- **Forklaringslinja:** bare hvis spørsmål 2 får alternativet:
  `tests/test_aksjer_som_venter_8_34.py` 1015–1023 og 1108–1111 og linjene med
  «Tabellen har».
- **Gul strek:** `tests/test_funnene_8_2b.py` 130, `tests/test_app.py` 2336,
  `tests/test_halvfet_og_strek_8_32.py` 74, 105, 254, 261,
  `tests/test_utseende.py` 658, `tests/test_docker.py` 1057, 2067, 2098, 2557.
- **KI-oppsettet:** testene som leser `<p class="ki-tekst">(.*?)</p>` eller
  deler på `</p>`: `tests/test_demo_ki.py` 351 og 388, `tests/test_ki_visning.py`
  402, 551 og 574, `tests/test_ki_dagen.py` 534, 617–621, 668, 760 og 822,
  `tests/test_aksjesiden_8_20a.py` 366 og 467–468, `tests/test_funnene_8_2b.py`
  359 og 385–391, `tests/test_utenfor_maalingen_10_14.py` 152–156, 429 og 451,
  `tests/test_demoen_med_18_8_35.py` 430–447, `tests/test_valgt_dag_10_13.py`
  179 og 201, `tests/test_ki_teksten_forklarer.py` 473 og 480,
  `tests/test_ettertid_2_17.py` 535 og 552, `tests/test_demo.py` 606–607,
  `tests/test_hjelpetekster.py` 695–698 (høyst én `<p class="ki-tekst">` per
  side, og bare den tas ut før ordlista sjekkes),
  `tests/test_rikere_ki_tekster_tillegg.py` 148–161 og 273.
- **Omvisningen:** `tests/test_omvisningen_8_37c.py` 178–195, 205–217 og
  289–295 (`ORDRETT`), `tests/test_omvisningen_8_37c_svarene.py` 206–209.
- **Avtrykkene** i `tests/test_docker.py` regnes på nytt i samme commit som
  endrer filene bak bildene (`MALENE_BAK_BILDET` 1007–1039, `SKRIFTFILER`
  1041).

## Kontrasten (AK18)

Regnet etter WCAG 2.x (relativ luminans) av tokenene i `src/static/stil.css`:
`--oransje: #F2B53A` (71), `--hjelp-bakgrunn: #FFF1CC` (92), `--blekk:
#16181D` (53), `--brun: #6B4E00` (91), `--bakgrunn: #F3F2EE` (57), `--kort:
#FFFFFF` (58), `--gul-symbol: #a67c00` (74).

| Par | Forhold | Krav | Holder |
|---|---|---|---|
| Ring `--oransje` mot siden `--bakgrunn` | 1,64:1 | 3:1 (1.4.11, ikke-tekst) | nei |
| Ring `--oransje` mot kort `--kort` | 1,83:1 | 3:1 | nei |
| Ring `--oransje` mot fyllet `--hjelp-bakgrunn` | 1,63:1 | – | – |
| Fyll `--hjelp-bakgrunn` mot `--bakgrunn` / `--kort` | 1,00:1 / 1,12:1 | – | fyllet synes ikke som flate |
| Tegnet `--blekk` på fyllet `--hjelp-bakgrunn` | 15,82:1 | 4,5:1 (1.4.3) | ja |
| Tegnet `--brun` på fyllet `--hjelp-bakgrunn` | 6,89:1 | 4,5:1 | ja |
| Mørk bakgrunn: tegnet og ringen `--oransje` på `--blekk` | 9,68:1 | 4,5:1 og 3:1 | ja |
| Forslag: ring `--gul-symbol` mot `--bakgrunn` / `--kort` / `--hjelp-bakgrunn` | 3,41:1 / 3,82:1 / 3,40:1 | 3:1 | ja |

Feltet på 28 px holder 2.5.8 (AA i WCAG 2.2, minst 24 × 24 px), men ikke 2.5.5
(AAA, 44 px), og er under regelen i `designregler.md` 232 («Klikkflater er
minst 44 px.»). Se spørsmål 1.

## Dokumentene

- **`docs/hjelp.md`** (levende, regel 19): «Hva er demoen?» (164–168: «Halvfet
  og strek», streken kalt «oransje», «?» ved «Oppdatert»), «Hva viser
  børsometeret?» (172–174), «Hva er «Omvisning»?» (218–222), «Hva er
  «Innstillinger»?» (224–226), «Hvordan følger jeg andre aksjer?» (242–244:
  filteret, forklaringslinja, «Venter på henting», «Utenfor målingen»), «Når kan
  jeg hente?» og kveldsjobben (264–276, der detaljene fra vinduet ved «Oppdatert»
  havner).
- **`README.md`:** ingen ny linje: spesifikasjonen ligger i
  `_bmad-output/implementation-artifacts/`, som alt er lenket (233). Ved
  byggingen: linje 26, 27 og 39 bruker «Eksempeltall» om demoen, og linje 50
  «Tas i bruk ved hentingen etter kl. 22» (spørsmål 15 og AK20).
- **`docs/installasjon.md` 71** siterer `EKSEMPELTALL_MERKE`.
- **`prd.md`** (`_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md`,
  levende) **og `prd-endringslogg.md`** (datert linje under «Endringer etter
  12.11», 1607): FR-101 (388; 460–477, linje 466, AK6 og AK19), FR-106 (595,
  AK4 og AK21), FR-109 (640, AK17, AK18, AK22–AK25, omvisningen), FR-110 (676,
  AK14–AK15), FR-112 (717, AK3), FR-411 (1222, AK16 og AK20), FR-412 (1256,
  1275–1276, AK7–AK8), FR-415 (1343, AK7–AK11, AK31–AK32), FR-602 (1451),
  FR-607 (1601) og FR-706 (1748) for KI-oppsettet (AK33–AK37). Teksten i hvert
  krav leses mot endringen ved byggingen.
- **`docs/ux-logg.md`:** U134 (800), U141 (807) og U147 (813) får statusen
  «bygget i 8.38»; i dag «Gruppen velger før 14.12».
- **`designregler.md`:** datert linje i §3 og ved klikkflatene (spørsmål 1), i
  §4 om «alle tre» (spørsmål 3), og ved overskriftene (spørsmål 14).
- **`spec-8-0-de-rene-feilene-i-de-to-skjermbildene.md`:** Endret-linjen (AK6).
- **`spec-8-37c-omvisningen.md`:** Rettet-linje ved 572–573 (spørsmål 29).
- **`epics.md`** og **`sprint-status.yaml`:** 8.38, og 8.42 uten 9b.
- `docs/skjermene.md` og `docs/appen/bilder.md`: bildene tas samlet når
  omvisningen er godkjent (del 2, steg 2).

## Det som ikke gjøres

- Bildene i `docs/appen/` tas samlet når omvisningen er godkjent.
- Prompten, formene og kontrollen for KI-tekstene endres ikke, og ingen
  KI-tekst lages på nytt. Ingen API-kall, ingen modell, ingen migrasjon.
- Den ekte versjonen startes ikke, og kveldsjobben, basen og databasekopiene
  røres ikke.
- U142 står åpent i `docs/ux-logg.md` (svaret 08.12 kl. 17:44 på spørsmål 10
  i 8.41).
- «1 egen» / «3 egne» (`2026-12-08.md` 404, gruppe F) står ikke i del 1–3 eller
  i lista i svaret kl. 17:44 (432), og hører ikke hit.

## Størrelsen og delingen

Storyen er større enn 8.37c i antall steder den rører: rundt 15 maler,
`hjelpetekster.py` (merker i hjelpen), `omvisning.py`, `stil.css`, `hjelp.js`,
KI-visningen, og over 40 eldre testfiler. Anslag, ikke målt: 2 500–4 000 linjer
i kode og tester, og en ny nettlesertest. Den er for stor til én PR.
**Forslag: fire PR-er** (spørsmål 13):

1. **8.38-1, tekstene:** AK5–AK17, AK19, AK20, AK22, AK23, AK31, AK32.
2. **8.38-2, utseendet:** AK1–AK4, AK18, AK21, med nettlesertesten.
3. **8.38-3, merkene i hjelpen og omvisningen:** AK24–AK30 og AK40.
4. **8.38-4, KI-oppsettet:** AK33–AK38.

AK39 gjelder alle fire. Hver PR får én runde med fire roller etter regel 25 og
flettes låst til head-en når CI er grønn, utenom pausene om kvelden.

## Kollisjoner som delene alt avgjør

Disse er nyere vedtak som går foran eldre, og føres ved byggingen:

- «?» ved overskriften på Innstillinger, mot svaret 10.11 kl. 22:59 (Notater
  «uten «?»», `innstillinger.html` 41–42) og `tests/test_notater.py` 736.
- Tekstene under Hjelp, KI-tekst og Notater, mot tekstene fra 9.18, 8.10b og
  8.24.
- Omvisningens steg 6, 7, 10 og 22, mot de låste tekstene i 8.37c.

## Spørsmål til gruppen

Hvert spørsmål har en grad og et forslag. Middels og høyt står åpne til
gruppen har svart (regel 25). De lave bygges med forslaget etter den stående
regelen 08.12 kl. 21:43. Der det var usikkert om et spørsmål var lavt, står det
som middels.

1. **Spørsmålstegnene i gull, 28 px (høy; AK18; tester
   `tests/test_utseende.py` 486–488, 583–593, 622–628 og
   `tests/test_funnene_8_2b.py` 830–834).** Tre ting kolliderer:
   (a) `designregler.md` §3, «Gult betyr 3 av 3», og kommentaren i
   `_hjelp.html` 6, «Grått, aldri gult (designregler §3)»; (b) ringen i
   omvisningens farge, `--oransje`, har 1,64:1 mot siden og 1,83:1 mot et kort
   (tabellen under «Kontrasten»), under 3:1 for en del av en kontroll, og den
   lyse gule fyllen synes ikke mot siden (1,00:1); (c) regelen om minst 44 px
   (`designregler.md` 232) og lista over avvik (D7, 22.11). Tegnet holder
   kontrasten i begge varianter. *Forslag:* på lys bakgrunn ringen i
   `--gul-symbol` (`#a67c00`, 3,41:1 mot siden, 3,82:1 mot et kort), som alt
   brukes for kontrast mot hvitt (`designregler.md`, 8.0c), fyll
   `--hjelp-bakgrunn` og tegnet i `--blekk` (15,82:1); på mørk bakgrunn fyll
   `--blekk`, ring og tegn i `--oransje` (9,68:1). Feltet 28 × 28 px, som
   holder WCAG 2.5.8; ført som avvik i lista under D7. Datert linje i §3: «?» er
   unntaket fra «Gult betyr 3 av 3». *Alternativ:* ringen i `--oransje` også på
   lys bakgrunn, og tegnet alene bærer kontrasten.
2. **Forklaringslinja: «Appen følger 16.» (middels; AK19; tester
   `tests/test_aksjer_som_venter_8_34.py` 1015–1023 og 1108–1111).** Gruppens
   svar 07.12 kl. 08:45 (GT4, `2026-12-07.md` 200; kommentaren i
   `markedsoversikt.py` 549–551) sier «Tabellen har 16 aksjer.», ikke «Appen
   følger 16.», fordi det sprikte med linja under tabellen og kunne leses som
   «16.1». Del 2 har den gamle ordlyden. *Forslag:* «Tabellen har 16 aksjer. 2
   har ikke tall fredag: 1 venter på henting, 1 mangler kurs.», som i dag; da
   står AK19 alt på main. *Alternativ:* «Appen følger 16.», og testene fra 8.34
   endres.
3. **«alle tre slo ut» (middels; AK24 og AK28; test `tests/test_hjelpetekster.py`
   631–644 og 678–703).** Ordlista (`designregler.md` 110: «ikke «alle tre»»)
   og `VALGT_BORT` stopper «alle tre» i hjelpen og på sidene. Omvisningen har
   ordene alt (`omvisning.py` 179, 289, 372–373, 437), fordi omvisningstekstene
   ikke sjekkes mot ordlista. *Forslag:* «alle tre slo ut» godtas bare i raden
   rett etter merket «3 av 3», der tallet står med sifre; en datert linje i §4
   og et smalt unntak i testen. *Alternativ:* «3 av 3 – alle slo ut» i hjelpen
   og i steg 7.
4. **Ordgrensene for vinduene (middels; AK24–AK25; tester
   `tests/test_aksjesiden_8_20a.py` 389–410, `tests/test_boersometeret_8_20b.py`
   261–267, `tests/test_hjelpetekster.py` 669–676,
   `tests/test_vis_meg_rundt_8_26.py` 1419–1424).** Vinduet for Signalstyrke slik
   del 2 skriver det, er om lag 82 ord (talt med `\w+`, med merkene), over 60
   per vindu på aksjesiden. *Forslag:* hver rad er en egen tekst (da holder 3
   setninger og 50 ord per tekst), ordene i merkene telles ikke, og vinduet på
   aksjesiden har ikke linja om «–», som `ukjent_aksje` alt sier der.
   *Alternativ:* grensen heves til 80 ord for vinduer med merkerader.
5. **«hver tekst har også sin egen bryter» (middels; AK15; test
   `tests/test_innstillinger_ki.py` 55–57).** Bryteren ved hver KI-tekst skriver
   det samme valget som Innstillinger (`app.py` 2740–2773, 3499–3511):
   slås den av ved én tekst, er alle av. Påstanden stemmer ikke. *Forslag:* «Av
   skjuler alle. Bryteren ved hver tekst er det samme valget.» *Alternativ:*
   en egen bryter per tekst (ny tabell og migrasjon, utenfor denne storyen).
6. **«huskes på denne maskinen» i demoen (middels; AK14; test
   `tests/test_innstillinger.py` 78).** Demoen lager basen på nytt ved hver
   start (`start/start.ps1` 264–266), så valgene huskes ikke der. *Forslag:* i
   demoen slutter innledningen med «… huskes på denne maskinen til demoen
   startes på nytt.» *Alternativ:* samme tekst i begge, og `docs/hjelp.md` 226
   sier det om demoen.
7. **Notater: to ledd faller bort (middels; AK15; tester `tests/test_notater.py`
   737 og `tests/test_tenkt_kjoep_tas_bort_8_37a.py` 46–50).** Den nye teksten
   har ikke «Appen sier aldri om noe var riktig.» eller «på kurs justert for
   utbytte» (regel 13). *Forslag:* «Dine egne notater om aksjene, ett kort per
   aksje, med signalet den dagen og hva som skjedde etterpå. Samlet i «Mine
   notater». Appen sier aldri om noe var riktig. Av skjuler notatene, men sletter
   ingenting.» Utbyttet står i `docs/hjelp.md`. *Alternativ:* teksten som del 1.
8. *(Avgjort av delene; se «Kollisjoner som delene alt avgjør».)*
9. **Setningene i «Signalet forklart» uten del (middels; AK36).** Teksten om
   aksjen har også `SAMME_VEI`/`MOTSATT_VEI`, `SAMME_VEI_AV_FEM`, `SKIFT` og
   noen ganger `MERKET` (`ki_formene.py` 56, 84–85, 96–104), og alle demotekstene
   har dem. *Forslag:* en fjerde del, «Hovedindeksen», med samme vei og de
   siste 5; `SKIFT` under «De siste 20 børsdagene»; `MERKET` først, over
   delene. *Alternativ:* de står som løpende tekst under de tre delene.
10. **Teksten om dagen har ikke kontrollen fra 10.16 (lav; AK37).**
    `kontroller_dagen` godtar varianter (`ki_dagen.py` 210–266). *Forslag:*
    `REGLER_DAGEN` og `kontroller_dagen` endres ikke; oppsettet leser hver
    setning med `fullmatch` mot formene i `REGLER_DAGEN` og viser teksten som i
    dag når én ikke passer, også for eldre rader med en annen promptversjon.
11. **Teksten fra del 4 i steg 9 (middels; AK38; test
    `tests/test_omvisningen_8_37c.py` 205–210).** Del 4 er teksten for
    «Signalet forklart, med og uten KI», som steg 16 alt har ordrett. For steg 9,
    «Børsdagen kort fortalt», passer tittelen og radene om sjekkene ikke.
    *Forslag:* steg 9 beholder sin tekst, og bare ringen flyttes til det nye
    oppsettet; steg 16 er som i dag. *Alternativ:* steg 9 får radene «Slik holdes
    KI i sjakk» fra del 4.
12. **«Modellen kjører lokalt på maskinen.» (middels; AK38; test
    `tests/test_omvisningen_8_37c.py` 263).** Det stemmer når tjenesten er den
    lokale (`ki_tekst.py` 148–185, Ollama på `127.0.0.1:11434`, `ki_lokal.py`
    24–25). Med en nøkkel til Gemini, Anthropic eller OpenAI kjører modellen
    der (`ki_tekst.py` 111–115, 180), og i demoen kjører ingen modell
    (`demo.py` 77–83). Siden vet tjenesten per tekst (`ki_visning.py` 141–145).
    *Forslag:* det grå følger tjenesten: lokal «Modellen kjører lokalt på
    maskinen.»; med nøkkel «Modellen kjører hos ‹tjeneste›, med nøkkelen din.»;
    i demoen «I demoen er tekstene laget på forhånd.» *Alternativ:* setningen
    står bare når tjenesten er lokal.
13. **Fire PR-er (middels).** Se «Størrelsen og delingen». *Alternativ:* to
    PR-er, 1–3 og KI-oppsettet.
14. **Overskriftene i Børsometer (lav; AK4).** 07.12 kl. 11:44, steg 5, ber om
    spørsmål med forslag. *Forslag:* begge får den lille grå stilen
    (`section.slik-leser h2`, `stil.css` 348–349), som «Slik leser du signalet»
    alt har.
15. **«Vanlig skjerm» for demostripa, og ordet «Eksempeltall» (lav; AK16).**
    *Forslag:* én linje fra 1280 px. `EKSEMPELTALL_MERKE` byttes, og «Eksempeltall»
    står etter AK20 ikke lenger i appen, så README 26, 27 og 39 og
    `docs/installasjon.md` 71 rettes i samme commit (regel 19).
16. **Samme vindu ved «Oppdatert» på aksjesiden (lav; AK17 og AK23; test
    `tests/test_hjelpetekster.py` 471 og 483).** Aksjesiden viser tiden for
    aksjen, de andre den eldste. *Forslag:* ett vindu med de tre avsnittene,
    der det første er «Når kursene sist ble hentet, i norsk tid.»; at
    oversikten viser det eldste tidspunktet, står i `docs/hjelp.md`. «?» står
    også i Min liste med tom tabell.
17. **Linja om råd i hjelpen for Signalstyrke (lav; AK24; test
    `tests/test_hjelpetekster.py` 218–249).** Bare nøkkelen `ikke_raad` kan si
    «kjøpe eller selge». Den nye setningen har ikke «om sjekkene sier noe om
    kursen videre, er ikke målt» (regel 13). *Forslag:* setningen blir
    `ikke_raad`; leddet om kursen videre står i `docs/hjelp.md`.
18. **«Ring rundt tallet betyr 2 eller 3» (lav; AK24).** Hjelpen og sidene
    sier det alt («Uten ring: 0 eller 1 av 3.», `aksje.html` 92, `docs/hjelp.md`
    174), men kommentaren i `stil.css` 620–621 sier at 2 av 3 er «uten ring»
    (gruppen 14.10 kl. 19:59) (regel 12). *Forslag:* teksten som del 2;
    kommentaren rettes.
19. **«Gul strek» i hjelpen (lav; AK25).** Det finnes ingen hjelp eller «?» for
    gul strek. *Forslag:* raden «Gul strek» i «Slik leser du signalet» får
    samme form (en rad med streken som merke), uten nytt «?».
20. **Hvor merkene skal stå (lav; AK26).** *Forslag:* hjelpetekstene og
    boksene «Slik leser du …» der et resultat nevnes som verdi (lista fra
    `hjelpetekster.py`, `index.html` 283–305, `boersometer.html` 55 og 75);
    regelteksten nederst i sjekkortene (`aksjedetalj.py` 144–147) står som
    tekst, fordi den forklarer regelen, ikke et resultat.
21. **«gul» eller «oransje» om streken (lav; AK1).** `docs/hjelp.md` 168 og 174
    kaller streken oransje. *Forslag:* «gul strek» overalt brukeren leser;
    tokenet heter som før.
22. **Tallene under «Målt omsetning» (lav; AK10).** Tallene på bransjene teller
    alle som kan følges, og følger ikke de andre filtrene (VG5). *Forslag:*
    det samme for omsetningen, så 0 betyr at ingen aksje er i gruppen, som i
    eksempelet; en valgt knapp med 0 kan fortsatt velges bort.
23. **«Vis alle» og skriptet (lav; AK11).** *Forslag:* en lenke til `/folg`
    med `fra` og et bytte, utenfor `#filteret`, så `hjelp.js` 1185–1186 ikke
    treffer den, og skriptet viser og skjuler den med teksten ved tom liste.
24. **«Aksjer under det får merket «Utenfor målingen».» (lav; AK7).** På
    Følg-siden får en aksje som ikke er målt, «ikke målt ennå», ikke merket;
    andre steder får den merket (FR-412, `prd.md` 1275–1276). Setningen stemmer
    på Følg-siden. *Forslag:* teksten som del 1. `valg.utenfor_tekst` (`valg.py`
    114 og 120) henter også 32 fra `GRENSE_MNOK`.
25. **«Venter på henting» i demoen (lav; AK5).** *Forslag:* i demoen «Venter på
    henting: ⟨navn⟩ følges på nytt. Kursene under er fra sist de ble hentet.
    (Demoen henter ikke.)», som den gule boksen.
26. **U134 (lav; AK12).** Innledningen har sagt hva appen gjør siden 14.10
    (`index.html` 265–270, `cfc373eb`), men står under linja med børsen og
    datoen. *Forslag:* den første setningen («OSE Signal er et regelbasert
    signal for aksjer på …») flyttes rett under overskriften; ingen nye ord.
27. **U147 (lav; AK13).** Teksten med «6 mnd» og dato som testpersonen leste,
    er ikke funnet i `aksje.html` 448–480. *Forslag:* byggingen finner den i
    demoen, deler perioden og datoen i to linjer, og viser teksten for gruppen
    før flettingen.
28. **Pillene i hjelpen og KI-oppsettet på aksjesiden (lav; AK24 og AK34).**
    `.pille` har ingen stil der (`stil.css` 616–624, 887–907). *Forslag:*
    regelen for pillene løftes ut av `:where(.side-oversikt)`, så merkene ser
    like ut overalt.
29. **8.42 og spesifikasjonen for 8.37c (lav).** *Forslag:* når 8.38 føres,
    får `spec-8-37c-omvisningen.md` 572–573 en Rettet-linje om at 9b er flyttet
    til 8.38 (del 3, gruppens svar 09.12 kl. 19:34), og 8.42 er dag for dag,
    U144 og ordlista.

*Lagt til 2026-12-09 etter tillegget kl. 19:42 (steg 10 og 12 i omvisningen):*
spørsmål 30–32. Slått opp: statusene settes i `app.py` 3107–3127 («venter»
for et ønske, så «tatt_inn» eller «hentet»), og står som tekst i `_egne.html`
36–41 («Hentet. Står i tabellen over.», «Tatt inn. Kursene kommer ved hentingen
…», «Venter på henting …», «Fjernes ved hentingen …»), alle i `--dempet`
(`stil.css` 1309 og 1316). `valg.TAK = 18` (`src/valg.py` 33).
`boersdag.TIDSGRENSE = time(22, 0)` (`src/boersdag.py` 33), skrevet «kl. 22»
av `grensen_som_tekst` (`markedsoversikt.py` 761–765). At stjernen bare velger
hva som står i Min liste, står alt i steg 12 i dag (`omvisning.py` 594–596).
«Angre før kl. 22» står også i steg 12 i dag (585); om «Angre» virker etter
kl. 22 til hentingen har tatt ønsket, er fortsatt ikke slått opp (som i 8.37c).

30. **Fargen på «Hentet» (middels; AK40).** Statusene har ingen egen farge:
    alle står i `--dempet` (`stil.css` 1309, 1316). Det nærmeste appen har for
    noe som er i orden, er haken ✓ ved «Nøkkelen virket …» i `--opp: #13703C`
    (`stil.css` 1416, `_egne.html` 93–94), men `--opp` er fargen for Positiv
    og en kurs som steg (FR-103), så grønn ved «Hentet» kan leses som et
    signal. *Forslag:* grå, med `--dempet`, slik gruppen skriver for det
    tilfellet at appen ikke har en farge for ferdig. *Alternativ:* «Hentet»
    med haken ✓ i `--opp`, som «Nøkkelen virket».
31. **«Venter på henting – valgt i dag» (middels; AK40).** Ønsket tas av
    hentingen «i kveld etter kl. 22» på en børsdag fram til midnatt, og ellers
    neste børsdag (`oensket_hentes_tekst`, `markedsoversikt.py` 803–811). En
    aksje valgt lørdag står derfor som «Venter på henting» også søndag, og en
    valgt etter midnatt venter til kvelden. «valgt i dag» stemmer ikke alltid.
    *Forslag:* «Venter på henting – valgt, ikke hentet ennå». *Alternativ:*
    teksten som gruppen skrev; statusen i tabellen sier alltid når.
32. **«Tatt inn» kan hoppes over (lav; AK40).** «Tatt inn» er en aksje som er
    tatt inn i lista av en kjøring uten kall (story 9.28, kommentaren i
    `_egne.html` 37–38); får hentingen kurser, går en aksje rett fra «Venter
    på henting» til «Hentet» (`app.py` 3107–3112). Rekkefølgen i rekka stemmer
    når alle tre kommer. *Forslag:* rekka som gruppen skrev; pilene viser
    rekkefølgen, ikke at hver aksje er innom alle.

## Til gruppen før flettingen

Tekstene gruppen skal se ordrett før flettingen. Alle er sjekket mot `RAAD`
og `GJETNING` (med `AARSAKER`) i `src/ki_kontroll.py` 890–962. Bare én har
treff: «Signalet er ikke en spådom og ikke et råd om å kjøpe eller selge.»
(«råd», «kjøp», «selg»), og «ikke» står foran i samme setning, så
`tests/test_raadordene_9_12.py` stopper den ikke (spørsmål 17 for
`tests/test_hjelpetekster.py`).

- **De nye tekstene fra del 1–3**, slik de står over i AK7–AK30 og AK33–AK36.
- **Forslagene i spørsmålene:** 2 (forklaringslinja), 3 («alle slo ut» hvis
  alternativet velges), 5 (KI-tekst), 6 (innledningen i demoen), 7 (Notater),
  9 («Hovedindeksen»), 12 (det grå i steg 16), 31 (statusen i steg 12), 16 (første avsnitt ved
  «Oppdatert»), 25 («Venter på henting» i demoen), 26 (U134) og 27 (U147).
- **Tekstene byggingen skriver selv:** grunnen ved tom liste for hver knapp
  under «Målt omsetning» (AK10), de tre avsnittene ved «Oppdatert» (AK23),
  radene for Retning, «Gul strek», børsometeret og de tre sjekkene (AK25), og
  overskriftene i KI-oppsettet om spørsmål 9 får forslaget.

## Det som ikke er slått opp

- Svarene 05.12 kl. 22:50 og 23:03 og vedtakene 05.12 kl. 23:19 (forslag A) og
  23:32–23:35 (filtrene) står ikke ordrett i dagsfilene; de er brukt slik del 1
  og 3 gjengir dem.
- Hvor teksten med «6 mnd» og dato i U147 står (spørsmål 27).
- Hva `oensket_hentes()` gir om kvelden, natta og i helgen, og om «i kveld» i
  AK5 alltid stemmer.
- Hvor mange ord hvert av de andre vinduene får med merkene (bare Signalstyrke
  er talt).
- Teksten i FR-106, FR-109, FR-110, FR-112, FR-411, FR-412, FR-415, FR-602,
  FR-607 og FR-706 er ikke lest i sin helhet; bare overskriftene og linjene
  som er sitert.
- Om `.venter-melding` (den gule boksen) også står i Min liste med samme tekst;
  malen er felles (`index.html` 151–154), så det er ventet.
- Om mørk modus er ment: appen har ingen, og «mørk bakgrunn» er her lest som
  stripa og kolonneraden.
- De eldre testene er talt med søk, ikke lest én for én. Linjenumrene i
  testene er fra søkene i denne økta og stikkprøvd.
- Ingenting er kjørt: ingen pytest, ingen nettleser og ingen app.

## Grenser

- Arbeidet skjer i worktreen `G74-lund-osen-8-38`. Hovedmappa og
  `G74-lund-osen-foering` røres ikke.
- Testene gjør ingen nettkall (AD-8), og grenen bruker bare testbaser (regel
  22). `data/`, `.env` og `_privat/` røres ikke.
- Ingen pytest kl. 22:15–23:50, ingen git kl. 22:10–22:20, 22:43–22:48,
  23:13–23:18 og 23:43–23:48, og aldri to pytest samtidig.
- Én runde med fire roller per PR, regel 25, og fletting låst til head-en når
  CI er grønn, utenom pausene.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] Spørsmål 1 (høy) og 2–7, 9, 11–13, 30 og 31 (middels) er svart på av gruppen (regel 25)
- [ ] Testene feiler før rettingen, i demoen og i den ekte versjonen
- [ ] AK1–AK40 har hver minst én test, og testene består etter rettingen
- [ ] Avtrykkene i `tests/test_docker.py` er regnet på nytt
- [ ] `ruff check` og `ruff format --check` er grønne
- [ ] Gjennomgangen med fire roller er tatt per PR
- [ ] CI er grønn, og hver PR er flettet låst til head-en
