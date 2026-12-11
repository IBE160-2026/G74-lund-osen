---
title: 'Story 8.38: De små tekstene'
type: 'feature'
created: '2026-12-09'
updated: '2026-12-11T16:24'
status: 'done'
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

*Lagt til 2026-12-11 (story 8.39, gruppens svar kl. 14:25 på spørsmål 21):*
steg 15 i omvisningen er delt i to, «Linjene i grafen» og «Merkene på
kurslinja», og stegene etter har ett nummer til: 30 i demoen og 29 i den
ekte versjonen. Stegnumrene i denne spesifikasjonen er dem som gjaldt da
den ble skrevet; fra steg 16 er de ett lavere enn i appen nå.

*Lagt til 2026-12-09:* gruppen svarte 09.12 kl. 20:50, alle etter rådets
anbefaling: spørsmål 1 (høyt) og alle 16 på middels bygges som foreslått, og de
lave med forslaget. Svaret står ved hvert spørsmål. Tre av tekstene som var
feil, kom fra rådet (spørsmål 30, 34 og 35).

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
| Tillegg 2 (`instruks-8-38-tillegg-2.txt`): gruppens gjennomgang av omvisningen i den ekte versjonen 09.12 kl. 19:50–20:30, alle svar etter rådets anbefaling | To regler for hele omvisningen, stegene 12, 14, 17, 18, 21, 23, 25 og 26 i den ekte versjonen, rådets retting av steg 22, børslista (AK29, AK41–AK52) |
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
  *Rettet 10.12 etter gruppens svar kl. 11:40 på spørsmål 46:* slutten er
  «så grensene er ikke prøvd ut på så lite handel», ikke «så signalet er
  mindre sikkert».
  *Rettet 10.12 etter gruppens svar kl. 15:36 (rådet anbefalte det):*
  forklaringen er «Kan følges, men grensene i sjekkene er satt ut fra aksjer
  som handles mer.»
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
  *Rettet 2026-12-09 (tillegg 2, rådets retting, gruppens svar kl.
  19:50–20:30):* setningen «Trykk på en rute for å gå til aksjesiden.» tas ut
  igjen, fordi steget om rutene (23 i `omvisning.py`, 21 i den ekte) har den
  alt (`omvisning.py` 803–808). Raden i steg 22 (20 i den ekte) står som i
  dag, «under: én rute per aksje, samlet etter bransje», og AK29 er at den
  ikke endres. Steg 6 mister fortsatt raden om rutene (AK27). Beskjeden kl.
  19:32 kalte steget «steg 22»; teksten den gjaldt, står i steg 22 i
  `omvisning.py`, som er steg 20 i den ekte versjonen (se tabellen under
  «Tillegg 2»).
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

## Tillegg 2: omvisningen i den ekte versjonen (09.12 kl. 19:50–20:30)

Lest ordrett i `instruks-8-38-tillegg-2.txt`. Gruppens stegnumre er den ekte
versjonens, med 27 steg. `omvisningen()` (`src/omvisning.py` 1114–1147) tar
bort steg 19 utenfor demoen (`BARE_I_DEMOEN`, 52) og steg 18 og 19 når aksjen
i eksempelet ikke har investorside (`TRENGER_INVESTORSIDE`, 57), så 27 steg er
29 minus 18 og 19:

| Den ekte (27) | 1–17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `omvisning.py` | 1–17 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 |
| Tittelen | – | Notatene | Veien tilbake | Børsometeret | Bransjene: én rute per aksje | Se tallene som tabell | Min liste | Mine notater | Følg flere aksjer | Følg en aksje med ett trykk | Innstillinger |

Har aksjen investorside, er den ekte versjonen 28 steg, og numrene fra 18 er
ett høyere. Del 1–3 og tillegget kl. 19:42 bruker bare steg 1–17, som er like.
Under står begge numrene, «steg 18 (20)», med den ekte først.

### Akseptkriteriene fra tillegg 2

- **AK41 Regel 1: kontrollene tegnes som i appen.** Hvert merke, hver knapp,
  stjerne og bryter i boksen har farge, fyll, ikon og tilstand som i appen,
  helst av samme kode (spørsmål 37). Gruppens eksempler og stedene i dag:
  «Vis KI-tekst» som den gule bryteren i steg 9 og 16 (og 29), i dag
  `knapp("Vis KI-tekst")` (`omvisning.py` 522, 679, 923), i appen
  `form.ki-bryter` med `role="switch"` (`aksje.html` 398–402, `stil.css`
  768–788, på = `--oransje`); «Mine notater» med ikonet fra stripa i steg 24
  (26), i dag `knapp("Mine notater")` (847), i appen `_ramme.html` 67; «✓ Over
  32 MNOK» valgt i steg 25 (27) (`stil.css` 1348–1351); ★ gul og ☆ grå, i dag
  tegn i `merke` (452, 456, 837), i appen en SVG i `--gul-symbol` eller uten
  fyll (`index.html` 59, `stil.css` 568–574). Også: «Alle» og «Min liste»
  (`index.html` 325–331), «Notater» i steg 27 (29), som i appen heter «Vis
  notater» (`innstillinger.html` 47), og «‹Måned› samlet» i steg 17 (`aksje.html`
  510). *Test:* `test_omvisningen_8_38.py` henter hvert element fra siden det
  står på og fra boksen, og sammenligner tagg, klasser, `aria`-attributter og
  SVG. Ville feilet med `knapp("Vis KI-tekst")` i dag.
  *Rettet 10.12 (AKF16 i gjennomgangen):* byggingen bruker kopier fra siden
  (`data-klon`), ikke makroer (avvik 2, spørsmål 44). Testen sjekker at
  `data-klon` med velgeren står i steget og at velgeren treffer siden
  (`test_ingen_kontroll_tegnet_som_tekst`, og nettlesertesten TH7 i 8.37c); den
  sammenligner ikke tagg, klasser, `aria` og SVG, fordi kopien er elementet.
- **AK42 Regel 2: fast tekst ved tall fra appen stemmer uansett utfall.**
  Tabellen under er gjennomgangen av alle stegene. *Test:* hvert steg lages
  for hver styrke (0–3), hver retning, hver sjekk (+1, 0, -1, uten tall),
  med og uten KI-tekst, med en tekst skrevet for hånd, uten vurdering, i
  demoen og i den ekte, med siden sortert og med en annen dag; testen leser
  hver setning i tabellen mot utfallet. Ville feilet med eksempelnotatet i
  steg 18 (20) i dag, ved 3 av 3.
- **AK43 Steg 12, to rader øverst.** «[Egen] du har lagt den til selv» og
  «[Utenfor målingen] handles lite. Kan følges, men signalet er mindre
  sikkert», med merkene som i appen (`egenmerke`, `utenformerke`). Raden om
  «Utenfor målingen» faller bort når ingen aksje på siden har merket
  (`krever`). *Test:* raden står med en aksje under 32 MNOK og ikke uten.
- **AK44 Steg 14, summen i en boks.** Gul kant og lys gul bakgrunn ved 3 av 3,
  i samme gull som ringen (`--oransje`, `stil.css` 1708), uten gul kant ved
  færre. «Derfor skiller den seg ut.» i fet. Linja om kjøpe eller selge står
  under boksen. Spørsmål 38. *Test:* klassen for 3 av 3 bare ved styrke 3, og
  `<strong>` rundt setningen.
- **AK45 Steg 17, ringen tar med «[Måned] samlet».** Den store ringen
  (`anker`, i dag bare `ol.uker`, `omvisning.py` 1010–1020) tar med
  `p.maanedssum` (`aksje.html` 510). Merket i raden er teksten fra siden, ikke
  «Måneden samlet» (701). *Test:* ankeret har `p.maanedssum`, og
  nettlesertesten måler at linja er inne i ringen.
- **AK46 Steg 18 (20), notatene.** Rullingen viser overskriften «Mine notater»
  (`aksje.html` 532) over ringen, og ringen kutter ikke linja «Ingen notater
  for ‹navn› ennå.» (565). Eksempelnotatet blir «Ser på den igjen senere.»
  **Det trekker tilbake gruppens svar på G6 09.12 kl. 01:35** (eksempelteksten
  «Skilte seg ikke ut, men vil følge med.» sto, `spec-8-37c-omvisningen.md`
  623), fordi notatet sa «Skilte seg ikke ut» ved siden av eksempelet, som
  ofte har 3 av 3. *Test:* teksten i notatkortet, og i nettleseren at
  overskriften og hele linja er synlige.
- **AK47 Steg 21 (23), rutene.** Kortene viser små ruter som i børsometeret:
  fargen (lys og mørk grønn og rød, «opp», «opp 2 % +», «ned», «ned 2 % +»;
  spørsmål 33), størrelsen (tre ruter, «mer handel enn vanlig gir større
  rute», grått «for en periode er alle like store») og rammen (mørk «2 av 3»,
  gul «3 av 3»). Rutene bruker klassene fra børsometeret (`trinn-*`,
  `ramme-*`, `stil.css` 1114–1126). Grensene kommer fra `boersometer.py`
  (84–86). *Test:* klassene og at 2 og 0,5 endres med konstantene.
- **AK48 Steg 23 (25), Min liste.** Valgene «Alle» og «Min liste» som i appen,
  og to rader: «★ i Min liste: trykk for å ta den ut» og «☆ ikke i Min
  liste: trykk for å ta den inn». *Test:* markupen som AK41, og de to radene.
- **AK49 Steg 25 (27), omsetningen.** Raden «[✓ Over 32 MNOK] aksjene
  grensene i sjekkene er satt for. Velg [Alle] for å se resten, de kan også
  følges.», med 32 fra `GRENSE_MNOK` og merket valgt som i appen. Spørsmål 35.
- **AK50 Steg 26 (28), Følg en aksje.** Første linje «Alle aksjene på Oslo
  Børs kan følges, også de som handles lite. Lista viser dem med mest omsatt
  først.» (spørsmål 34). Så tre grupper: «Til høyre på hver rad»: [Følg]
  legger aksjen til; «Lista er full» taket er 18. Fjern eller bytt ut en
  først. «Ved navnet og omsetningen»: [Utenfor målingen] samme tekst som i
  steg 12; «ikke målt ennå» måles når appen har kall til overs. Kan følges
  likevel. «Etter et trykk på «Følg»»: Venter på henting → med fra neste
  henting. 18 fra `valg.TAK`. *Sjekket:* `valg.FULL` (`valg.py` 42) sier
  «Fjern en under «Dine egne aksjer», eller bytt ut en i Min liste», og
  appen har «Fjern» (`_egne.html` 43) og «Bytt ut» (165); målingen med
  kallene som er igjen står i `src/omsetning.py` 3–11; etter «Følg aksjen»
  står «Venter på henting …» (`_egne.html` 40) til hentingen. Standarden er
  «Mest omsatt først» (`app.py` 3290–3292).
- **AK51 Børslista i hjelpen.** Hjelpen bak «?» på «Følg en aksje» får «Lista
  over Oslo Børs er fra [dato]. Nye aksjer kommer med når lista leses på
  nytt.», med datoen fra fila lista ble lest fra, ikke skrevet fast
  (spørsmål 36). Teksten `foelg_en_aksje` har alt 3 setninger, som er taket
  (`tests/test_hjelpetekster.py` 669–676), så den nye står som egen nøkkel i
  samme vindu. *Test:* datoen endres når konstanten endres.
- **AK52 Videre arbeid i `docs/ux-logg.md`.** At lista ikke oppdateres av seg
  selv, føres som videre arbeid sammen med U155 (`ux-logg.md` 838) når
  storyen bygges. *Test:* dokumenttesten leser raden.

### Påstandene i tillegg 2, sjekket mot koden

| Påstand | Utfall | Kilde |
|---|---|---|
| Rutene: lys og mørk grønn og rød, «opp 2 % +» | Delvis: fem trinn, lys fra 0,5 %, grå under ±0,5 % | `boersometer.py` 84–86, 214–229; spørsmål 33 |
| Mer handel enn vanlig gir større rute; like store for en periode | Stemmer | `boersometer.py` 201–211, 543–549, 111; `hjelpetekster.py` 230 |
| Mørk ramme 2 av 3, gul 3 av 3 | Stemmer. Mørk bare for siste børsdag; gul også en annen dag eller en periode (gjelder siste børsdag) | `boersometer.py` 16–19, 168–173, 276–283; `stil.css` 1124–1126 |
| «Lista er full», taket er 18 | Stemmer | `valg.py` 33 og 42; `folg.html` 92 |
| «ikke målt ennå» måles når appen har kall til overs | Stemmer | `omsetning.py` 3–11 |
| Venter på henting → med fra neste henting | Stemmer | `_egne.html` 36–40, `app.py` 3352–3383 |
| Gull i steg 14 er samme gull som ringen | Ringen er `--oransje #F2B53A`; appen har ingen boks med lys gul bakgrunn | `stil.css` 1708, 1711; spørsmål 38 |
| «Alle aksjene på Oslo Børs kan følges» | Stemmer ikke helt | spørsmål 34 |
| «Velg [Alle] for å se resten» | Stemmer bare når «Over 32 MNOK» er valgt | spørsmål 35 |
| Datoen fra fila lista ble lest fra | Fila er en konstant; datoen er ikke i basen | spørsmål 36 |

### Regel 2: gjennomgangen av alle stegene

Hver setning i `_innhold` (`src/omvisning.py` 332–929) er lest. Under står
de som tar for gitt et signal, en retning, et antall, en dag eller noe på
siden. De lave bygges med forslaget (stående regel 08.12 kl. 21:43). Setningene
som alt er bundet til utfallet (`styrkesetning`, `retningssetning`,
`trendlinje`, `bevegelseslinje`, `interesselinje`, `summen`, `_styrkeord`,
`_retningsord`, radene med `krever`), stemmer for hvert utfall og står ikke
her.

| Nr. | Steg (ekte / `omvisning.py`) | Linje | Setningen | Blir feil når | Forslag | Grad |
|---|---|---|---|---|---|---|
| R1 | 1 / 1 | 364 | «Hvilke aksjer på Oslo Børs skilte seg ut i dag – og hvorfor?» | siste børsdag ikke er i dag (helg, før hentingen) | «… skilte seg ut siste børsdag – og hvorfor?» | lav |
| R2 | 2 / 2 | 397 | «Et eksempel fra siste børsdag: …» | oversikten viser en annen dag («Vis dagen»), så eksempelet er fra den | «Et eksempel fra ‹ukedag dato›: …» (`_dagen`) | lav |
| R3 | 4 / 4 | 434–435 | «Overskriften – hvor mange av aksjene som skilte seg ut siste børsdag …» | ingen aksje er vurdert: overskriften er «Markedsoversikt» (`index.html` 259) | raden får `krever="h1 mark"` | lav |
| R4 | 4 / 4 | 439 | «Mangler noen aksjer tall i dag, står det under hvorfor.» | en annen dag: linja står bare for siste dag (`app.py` 1457) | «Mangler noen aksjer tall, står det under overskriften hvorfor.», med `krever=".tallforklaring"` | lav |
| R5 | 5 / 5 | 448 | «2 eller 3 av 3 står øverst, med gul strek til venstre» | tabellen er sortert på en kolonne | «… står øverst i standard rekkefølge, …» | lav |
| R6 | 7 / 7 | 482 | «[2 av 3] – hvor mange som slo ut» | alltid 2 | AK28 | (avgjort) |
| R7 | 9 / 9 | 515 | «Kort om dagen: børsen, aksjene som skilte seg ut, og bransjene.» | dagen har ingen KI-tekst («Dagen er uten KI-tekst.») eller KI er av | avsnittet får `krever="#boersdagen-kort-fortalt .ki-tekst"` | lav |
| R8 | 11 / 11 | 572 | «Linja er rød når indeksen falt, og grønn når den steg.» | indeksen er uendret: linja er grå (`designregler.md`, 2.9b) | «… og grå når den sto stille.» | lav |
| R9 | 12 / 12 | 579, 589 | «Appen starter med 15 aksjer.» og «ny i dag» | – | erstattes av AK40 | (avgjort) |
| R10 | 16 / 16 | 664–667 | «[Med KI] [Laget av KI] – under: en språkmodell forklarer …» | KI er av, teksten ble ikke vist, eller demoteksten er skrevet for hånd og har et annet merke (`ki_visning.py` 89) | raden får `krever=".ki .merke-ki:not(.for-haand)"`, som steg 9 | lav |
| R11 | 16 / 16 | 682 | «Modellen kjører lokalt på maskinen.» | tjenesten er ikke lokal, eller demoen | spørsmål 12 | (middels) |
| R12 | 17 / 17 | 699 | «[Øverst] – hvor mange ganger aksjen har hatt 3 av 3» | aksjen er ikke vurdert: øverst står «Signalet er ikke regnet ennå» (`aksje.html` 461); steg 17 er ikke i `TRENGER_VURDERING` (56) | `krever="p.alle-sjekkene-aaret .pille"` | lav |
| R13 | 17 / 17 | 701 | «[Måneden samlet] – nederst: dagene som skilte seg ut, og hvor ofte hver sjekk slo ut» | måneden har ingen vurdering («… har ingen dager med vurdering.», `aksje.html` 513) | merket fra siden (AK45), og raden faller bort uten vurderte dager | lav |
| R14 | 18 / 20 | 740 | eksempelnotatet «Skilte seg ikke ut, men vil følge med.» | eksempelet har 2 eller 3 av 3 | AK46 | (avgjort) |
| R15 | 18 / 20 | 760 | «Notatene lagres bare på denne maskinen.» | i demoen, som lages på nytt ved hver start (`_notatpanel.html` 21) | i demoen «… til demoen startes på nytt.», som spørsmål 6 | lav |
| R16 | 21 / 23 | 791 | «grønn opp, rød ned; mørk = 2 % eller mer» | ruta er grå (under ±0,5 %) | spørsmål 33 | (middels) |
| R17 | 21 / 23 | 800 | «mørk {ANTALL_SJEKKER - 1} av 3» | terskelen er ikke 2 | `p.terskel` i stedet for `ANTALL_SJEKKER - 1` | lav |
| R18 | 23 / 25 | 839 | «Min liste lagres på denne maskinen.» | i demoen | som R15 | lav |
| R19 | 25 / 27 | 861 | «Du kan velge blant nesten alle aksjene på Oslo Børs.» | – (stemmer) | spørsmål 34 gjelder steg 26 | – |
| R20 | 26 / 28 | 887 | «Lista viser …, mest omsatt først.» | brukeren har valgt en annen sortering | delen «mest omsatt først» står bare når «Mest omsatt først» er valgt (`krever`) | lav |
| R21 | 27 / 29 | 926 | «Valgene huskes på maskinen.» | i demoen | som R15 | lav |

Ingen andre setninger i stegene tar for gitt et utfall. Tallene i steg 1, 11,
15, 23, 24 og 27 kommer fra konstantene og står for hvert utfall.

## Tillegget kl. 21:10: fem tekster bak «?» (PR 1, tekstene)

Lest ordrett i `instruks-2110.txt`, steg 1 (gruppens svar 09.12 kl. 21:10,
rådet anbefalte det). Steg 2 gjelder ordlista i 8.42 og bygges ikke her.
Hver påstand er slått opp i koden; der forslaget ikke stemmer, står et
spørsmål (39–42). Alle fem går i PR 1 (tekstene).

| Påstand | Utfall | Kilde |
|---|---|---|
| `kallene_lista`: «Det som er igjen, er margin …» stemmer ikke lenger | Delvis: kallene som er igjen, går først til nye forsøk, og så til målingen av omsetningen | `src/omsetning.py` 3–22 («Hentingen og nye forsoek faar kallene foerst») |
| `foelg_en_aksje`: «med en bransje som appen ikke følger» er uklart | Stemmer: lista er aksjene appen ikke følger, uten MULTI og SCOIN og uten dem appen ikke har en bransje for | `ferdige_lister.py` 352–354, 451–456 |
| En aksje som ikke er målt, har bare «ikke målt ennå» i lista, mens `folg.html` 56 og `valg.py` 114 sier noe annet | Stemmer, og er slik med vilje: i lista på «Følg en aksje» står «ikke målt ennå» uten merket (`Foelgbar.utenfor`, BH6); når aksjen følges, får den merket «Utenfor målingen» (`valg.utenfor_maalingen`, FR-412) | `folg.html` 56 og 91, `valg.py` 109–120, `ferdige_lister.py` 418–423; spørsmål 40 |
| `neste_henting`: forslaget | Stemmer: tidligst fra `TIDSGRENSE` en børsdag, og bare om appen eller kveldsjobben kjører | `boersdag.py` 189–202 |
| `endring` «fra forrige dag med kurs» og `boersometer_endring` «fra børsdagen før» | Samme regning: begge bruker `endring_i_prosent`, som tar raden før i serien, altså forrige dag med kurs | `markedsoversikt.py` 225–236, `boersometer.py` 326; spørsmål 41 |
| `oftere_positiv`: forslaget «Positiv er vanligere enn negativ» | Stemmer ikke alene: skjevheten gjelder en periode der kursene steg, og målingen «beskriver perioden, ikke det som kommer» | `begrunnelser.md` 278–285, `docs/hjelp.md` («Hvordan ble grensene valgt?»); spørsmål 42 |

### Akseptkriteriene fra tillegget kl. 21:10

- **AK53 `kallene_lista`.** Teksten sier at hver aksje bruker 1 av de 20
  kallene og hovedindeksen 1, og at resten går til et nytt forsøk og så til
  å måle omsetningen for andre aksjer (spørsmål 39). Tallene fra `valg.py`.
  *Test:* teksten har ikke «margin», og tallene endres med konstantene.
- **AK54 `foelg_en_aksje`.** Første setning sier hvilke aksjer lista har, og
  teksten om en aksje som ikke er målt, er den samme i hjelpen, lista, siden
  for én aksje og steg 26 (28) (spørsmål 40). *Test:* hjelpen har ikke «med en
  bransje som appen ikke følger», og de fire stedene sier det samme om «ikke
  målt ennå».
- **AK55 `neste_henting`.** «Neste henting: tidligst kl. 22 en børsdag.
  Kursene hentes bare hvis appen eller kveldsjobben kjører. Demoen henter
  ikke.», med klokkeslettet fra `grensen_som_tekst()`. *Test:* teksten, og at
  klokkeslettet endres med `TIDSGRENSE`.
- **AK56 `endring` og `boersometer_endring`.** Samme ord, «fra forrige dag
  med kurs» (spørsmål 41). *Test:* «børsdagen før» står ikke i de to.
- **AK57 `oftere_positiv`.** Teksten kan ikke leses som en spådom
  (spørsmål 42), og går gjennom rådordtesten og ordgrensen. *Test:* teksten
  ordrett.

AK53–AK57 har hver en test i `test_de_smaa_tekstene_8_38.py`, i demoen og i
den ekte versjonen, og tekstene holder 3 setninger og 50 ord
(`tests/test_hjelpetekster.py`, `tests/test_vis_meg_rundt_8_26.py`) og
rådordene.

## Testene

Fire nye testfiler (med `test_omvisningen_8_38.py` fra tillegg 2), hver test med en docstring som begynner «Ville feilet hvis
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

1. **8.38-1, tekstene:** AK5–AK17, AK19, AK20, AK22, AK23, AK31, AK32. *Lagt til 2026-12-09 (tillegget kl. 21:10):* og AK53–AK57.
2. **8.38-2, utseendet:** AK1–AK4, AK18, AK21, med nettlesertesten.
3. **8.38-3, merkene i hjelpen og omvisningen:** AK24–AK30 og AK40.
4. **8.38-4, KI-oppsettet:** AK33–AK38.

AK39 gjelder alle fire.

*Rettet 2026-12-09 (tillegg 2):* med AK41–AK52 blir omvisningen en egen del.
**Nytt forslag: fem PR-er.** 1 og 2 som over; **3, merkene i hjelpen:**
AK24–AK26; **4, omvisningen:** AK27–AK30, AK40–AK50 og nettlesertesten for
ringene og rullingen, etter 3, fordi omvisningen bruker merkene og
makroene; **5, KI-oppsettet:** AK33–AK38, og steg 9 og 16 i omvisningen når
4 er flettet. AK51 og AK52 (børslista) går i 1. Anslaget er nå 3 500–5 500
linjer i kode og tester, ikke målt. Hver PR får én runde med fire roller etter regel 25 og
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
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
2. **Forklaringslinja: «Appen følger 16.» (middels; AK19; tester
   `tests/test_aksjer_som_venter_8_34.py` 1015–1023 og 1108–1111).** Gruppens
   svar 07.12 kl. 08:45 (GT4, `2026-12-07.md` 200; kommentaren i
   `markedsoversikt.py` 549–551) sier «Tabellen har 16 aksjer.», ikke «Appen
   følger 16.», fordi det sprikte med linja under tabellen og kunne leses som
   «16.1». Del 2 har den gamle ordlyden. *Forslag:* «Tabellen har 16 aksjer. 2
   har ikke tall fredag: 1 venter på henting, 1 mangler kurs.», som i dag; da
   står AK19 alt på main. *Alternativ:* «Appen følger 16.», og testene fra 8.34
   endres.
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
3. **«alle tre slo ut» (middels; AK24 og AK28; test `tests/test_hjelpetekster.py`
   631–644 og 678–703).** Ordlista (`designregler.md` 110: «ikke «alle tre»»)
   og `VALGT_BORT` stopper «alle tre» i hjelpen og på sidene. Omvisningen har
   ordene alt (`omvisning.py` 179, 289, 372–373, 437), fordi omvisningstekstene
   ikke sjekkes mot ordlista. *Forslag:* «alle tre slo ut» godtas bare i raden
   rett etter merket «3 av 3», der tallet står med sifre; en datert linje i §4
   og et smalt unntak i testen. *Alternativ:* «3 av 3 – alle slo ut» i hjelpen
   og i steg 7.
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
4. **Ordgrensene for vinduene (middels; AK24–AK25; tester
   `tests/test_aksjesiden_8_20a.py` 389–410, `tests/test_boersometeret_8_20b.py`
   261–267, `tests/test_hjelpetekster.py` 669–676,
   `tests/test_vis_meg_rundt_8_26.py` 1419–1424).** Vinduet for Signalstyrke slik
   del 2 skriver det, er om lag 82 ord (talt med `\w+`, med merkene), over 60
   per vindu på aksjesiden. *Forslag:* hver rad er en egen tekst (da holder 3
   setninger og 50 ord per tekst), ordene i merkene telles ikke, og vinduet på
   aksjesiden har ikke linja om «–», som `ukjent_aksje` alt sier der.
   *Alternativ:* grensen heves til 80 ord for vinduer med merkerader.
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
5. **«hver tekst har også sin egen bryter» (middels; AK15; test
   `tests/test_innstillinger_ki.py` 55–57).** Bryteren ved hver KI-tekst skriver
   det samme valget som Innstillinger (`app.py` 2740–2773, 3499–3511):
   slås den av ved én tekst, er alle av. Påstanden stemmer ikke. *Forslag:* «Av
   skjuler alle. Bryteren ved hver tekst er det samme valget.» *Alternativ:*
   en egen bryter per tekst (ny tabell og migrasjon, utenfor denne storyen).
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
6. **«huskes på denne maskinen» i demoen (middels; AK14; test
   `tests/test_innstillinger.py` 78).** Demoen lager basen på nytt ved hver
   start (`start/start.ps1` 264–266), så valgene huskes ikke der. *Forslag:* i
   demoen slutter innledningen med «… huskes på denne maskinen til demoen
   startes på nytt.» *Alternativ:* samme tekst i begge, og `docs/hjelp.md` 226
   sier det om demoen.
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
7. **Notater: to ledd faller bort (middels; AK15; tester `tests/test_notater.py`
   737 og `tests/test_tenkt_kjoep_tas_bort_8_37a.py` 46–50).** Den nye teksten
   har ikke «Appen sier aldri om noe var riktig.» eller «på kurs justert for
   utbytte» (regel 13). *Forslag:* «Dine egne notater om aksjene, ett kort per
   aksje, med signalet den dagen og hva som skjedde etterpå. Samlet i «Mine
   notater». Appen sier aldri om noe var riktig. Av skjuler notatene, men sletter
   ingenting.» Utbyttet står i `docs/hjelp.md`. *Alternativ:* teksten som del 1.
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
   *Rettet 10.12 (AKF5 i gjennomgangen):* svaret sto under spørsmål 8 og er
   flyttet hit; spørsmål 8 ble avgjort av delene.
8. *(Avgjort av delene; se «Kollisjoner som delene alt avgjør».)*
9. **Setningene i «Signalet forklart» uten del (middels; AK36).** Teksten om
   aksjen har også `SAMME_VEI`/`MOTSATT_VEI`, `SAMME_VEI_AV_FEM`, `SKIFT` og
   noen ganger `MERKET` (`ki_formene.py` 56, 84–85, 96–104), og alle demotekstene
   har dem. *Forslag:* en fjerde del, «Hovedindeksen», med samme vei og de
   siste 5; `SKIFT` under «De siste 20 børsdagene»; `MERKET` først, over
   delene. *Alternativ:* de står som løpende tekst under de tre delene.
   *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
10. **Teksten om dagen har ikke kontrollen fra 10.16 (lav; AK37).**
    `kontroller_dagen` godtar varianter (`ki_dagen.py` 210–266). *Forslag:*
    `REGLER_DAGEN` og `kontroller_dagen` endres ikke; oppsettet leser hver
    setning med `fullmatch` mot formene i `REGLER_DAGEN` og viser teksten som i
    dag når én ikke passer, også for eldre rader med en annen promptversjon.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
11. **Teksten fra del 4 i steg 9 (middels; AK38; test
    `tests/test_omvisningen_8_37c.py` 205–210).** Del 4 er teksten for
    «Signalet forklart, med og uten KI», som steg 16 alt har ordrett. For steg 9,
    «Børsdagen kort fortalt», passer tittelen og radene om sjekkene ikke.
    *Forslag:* steg 9 beholder sin tekst, og bare ringen flyttes til det nye
    oppsettet; steg 16 er som i dag. *Alternativ:* steg 9 får radene «Slik holdes
    KI i sjakk» fra del 4.
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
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
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
13. **Fire PR-er (middels).** Se «Størrelsen og delingen». *Rettet 2026-12-09 (tillegg 2):* forslaget er nå fem PR-er, med omvisningen for seg. *Alternativ:* to
    PR-er, 1–3 og KI-oppsettet.
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* fem PR-er, det viktigste
    først fordi det er det SM-1 måler: merkene i hjelpen (3), omvisningen (4),
    KI-oppsettet (5), tekstene (1) og til slutt utseendet med «?» (2). Hver
    flettes for seg når CI er grønn, på dagtid.
14. **Overskriftene i Børsometer (lav; AK4).** 07.12 kl. 11:44, steg 5, ber om
    spørsmål med forslag. *Forslag:* begge får den lille grå stilen
    (`section.slik-leser h2`, `stil.css` 348–349), som «Slik leser du signalet»
    alt har.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
15. **«Vanlig skjerm» for demostripa, og ordet «Eksempeltall» (lav; AK16).**
    *Forslag:* én linje fra 1280 px. `EKSEMPELTALL_MERKE` byttes, og «Eksempeltall»
    står etter AK20 ikke lenger i appen, så README 26, 27 og 39 og
    `docs/installasjon.md` 71 rettes i samme commit (regel 19).
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
16. **Samme vindu ved «Oppdatert» på aksjesiden (lav; AK17 og AK23; test
    `tests/test_hjelpetekster.py` 471 og 483).** Aksjesiden viser tiden for
    aksjen, de andre den eldste. *Forslag:* ett vindu med de tre avsnittene,
    der det første er «Når kursene sist ble hentet, i norsk tid.»; at
    oversikten viser det eldste tidspunktet, står i `docs/hjelp.md`. «?» står
    også i Min liste med tom tabell.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
17. **Linja om råd i hjelpen for Signalstyrke (lav; AK24; test
    `tests/test_hjelpetekster.py` 218–249).** Bare nøkkelen `ikke_raad` kan si
    «kjøpe eller selge». Den nye setningen har ikke «om sjekkene sier noe om
    kursen videre, er ikke målt» (regel 13). *Forslag:* setningen blir
    `ikke_raad`; leddet om kursen videre står i `docs/hjelp.md`.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
18. **«Ring rundt tallet betyr 2 eller 3» (lav; AK24).** Hjelpen og sidene
    sier det alt («Uten ring: 0 eller 1 av 3.», `aksje.html` 92, `docs/hjelp.md`
    174), men kommentaren i `stil.css` 620–621 sier at 2 av 3 er «uten ring»
    (gruppen 14.10 kl. 19:59) (regel 12). *Forslag:* teksten som del 2;
    kommentaren rettes.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
19. **«Gul strek» i hjelpen (lav; AK25).** Det finnes ingen hjelp eller «?» for
    gul strek. *Forslag:* raden «Gul strek» i «Slik leser du signalet» får
    samme form (en rad med streken som merke), uten nytt «?».
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
20. **Hvor merkene skal stå (lav; AK26).** *Forslag:* hjelpetekstene og
    boksene «Slik leser du …» der et resultat nevnes som verdi (lista fra
    `hjelpetekster.py`, `index.html` 283–305, `boersometer.html` 55 og 75);
    regelteksten nederst i sjekkortene (`aksjedetalj.py` 144–147) står som
    tekst, fordi den forklarer regelen, ikke et resultat.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
21. **«gul» eller «oransje» om streken (lav; AK1).** `docs/hjelp.md` 168 og 174
    kaller streken oransje. *Forslag:* «gul strek» overalt brukeren leser;
    tokenet heter som før.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
22. **Tallene under «Målt omsetning» (lav; AK10).** Tallene på bransjene teller
    alle som kan følges, og følger ikke de andre filtrene (VG5). *Forslag:*
    det samme for omsetningen, så 0 betyr at ingen aksje er i gruppen, som i
    eksempelet; en valgt knapp med 0 kan fortsatt velges bort.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
23. **«Vis alle» og skriptet (lav; AK11).** *Forslag:* en lenke til `/folg`
    med `fra` og et bytte, utenfor `#filteret`, så `hjelp.js` 1185–1186 ikke
    treffer den, og skriptet viser og skjuler den med teksten ved tom liste.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
24. **«Aksjer under det får merket «Utenfor målingen».» (lav; AK7).** På
    Følg-siden får en aksje som ikke er målt, «ikke målt ennå», ikke merket;
    andre steder får den merket (FR-412, `prd.md` 1275–1276). Setningen stemmer
    på Følg-siden. *Forslag:* teksten som del 1. `valg.utenfor_tekst` (`valg.py`
    114 og 120) henter også 32 fra `GRENSE_MNOK`.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
25. **«Venter på henting» i demoen (lav; AK5).** *Forslag:* i demoen «Venter på
    henting: ⟨navn⟩ følges på nytt. Kursene under er fra sist de ble hentet.
    (Demoen henter ikke.)», som den gule boksen.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
26. **U134 (lav; AK12).** Innledningen har sagt hva appen gjør siden 14.10
    (`index.html` 265–270, `cfc373eb`), men står under linja med børsen og
    datoen. *Forslag:* den første setningen («OSE Signal er et regelbasert
    signal for aksjer på …») flyttes rett under overskriften; ingen nye ord.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
27. **U147 (lav; AK13).** Teksten med «6 mnd» og dato som testpersonen leste,
    er ikke funnet i `aksje.html` 448–480. *Forslag:* byggingen finner den i
    demoen, deler perioden og datoen i to linjer, og viser teksten for gruppen
    før flettingen.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
28. **Pillene i hjelpen og KI-oppsettet på aksjesiden (lav; AK24 og AK34).**
    `.pille` har ingen stil der (`stil.css` 616–624, 887–907). *Forslag:*
    regelen for pillene løftes ut av `:where(.side-oversikt)`, så merkene ser
    like ut overalt.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
29. **8.42 og spesifikasjonen for 8.37c (lav).** *Forslag:* når 8.38 føres,
    får `spec-8-37c-omvisningen.md` 572–573 en Rettet-linje om at 9b er flyttet
    til 8.38 (del 3, gruppens svar 09.12 kl. 19:34), og 8.42 er dag for dag,
    U144 og ordlista. *Lagt til 2026-12-09 (tillegg 2):* samtidig får raden for
    steg 20 i «Til gruppen før flettingen» (`spec-8-37c-omvisningen.md` 623) en
    Rettet-linje om at svaret på G6 er trukket tilbake (AK46).
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).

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
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått. Grønn «Hentet» kom fra rådet og føres som rådets feil (svaret kl. 20:50).
31. **«Venter på henting – valgt i dag» (middels; AK40).** Ønsket tas av
    hentingen «i kveld etter kl. 22» på en børsdag fram til midnatt, og ellers
    neste børsdag (`oensket_hentes_tekst`, `markedsoversikt.py` 803–811). En
    aksje valgt lørdag står derfor som «Venter på henting» også søndag, og en
    valgt etter midnatt venter til kvelden. «valgt i dag» stemmer ikke alltid.
    *Forslag:* «Venter på henting – valgt, ikke hentet ennå». *Alternativ:*
    teksten som gruppen skrev; statusen i tabellen sier alltid når.
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
32. **«Tatt inn» kan hoppes over (lav; AK40).** «Tatt inn» er en aksje som er
    tatt inn i lista av en kjøring uten kall (story 9.28, kommentaren i
    `_egne.html` 37–38); får hentingen kurser, går en aksje rett fra «Venter
    på henting» til «Hentet» (`app.py` 3107–3112). Rekkefølgen i rekka stemmer
    når alle tre kommer. *Forslag:* rekka som gruppen skrev; pilene viser
    rekkefølgen, ikke at hver aksje er innom alle.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).

*Lagt til 2026-12-09 etter tillegg 2:* spørsmål 33–38. Funnene fra regel 2
står i tabellen under «Tillegg 2»; de lave der bygges med forslaget.

33. **Fargene på rutene i steg 23 (21 i den ekte) (middels; AK47).** Rutene
    har fem trinn, ikke fire: «opp» og «ned» (lys) er fra 0,5 % til under 2 %,
    og under ±0,5 % er ruta grå (`GRENSE_LYS = 0.5`, `GRENSE_STERK = 2.0`,
    `src/boersometer.py` 84–86; `fargetrinn` 214–229; `stil.css` 1114–1119).
    En dag helt uten endring er hvit med grå kant. Med bare «opp» og «ned» kan
    en grå rute ikke leses. *Forslag:* fem små ruter: «opp 2 % +», «opp
    0,5 % +», grå «under ±0,5 %», «ned 0,5 % +», «ned 2 % +», med grensene fra
    `boersometer.py`. *Alternativ:* fire ruter som gruppen skrev, og det grå
    «Under ±0,5 % er ruta grå.»
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
34. **«Alle aksjene på Oslo Børs kan følges» (middels; AK50).** Lista på
    «Følg en aksje» har ikke MULTI og SCOIN (`UTE`, `src/ferdige_lister.py`
    354) eller aksjer uten en bransje appen kjenner (451–456), og steg 27 sier
    i dag «Du kan velge blant nesten alle aksjene på Oslo Børs.» (`omvisning.py`
    861). Setningen stemmer ikke. *Forslag:* «Alle aksjene i lista kan følges,
    også de som handles lite. Lista viser dem med mest omsatt først.»
    *Alternativ:* «Nesten alle aksjene på Oslo Børs kan følges, …», som steg 27.
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått. «alle aksjene på Oslo Børs» i tillegg 2 kom fra rådet og føres som rådets feil.
35. **«✓ Over 32 MNOK» og «Velg [Alle] for å se resten» (middels; AK49).**
    Standarden på «Følg en aksje» er «Alle» (`app.py` 3287–3289), og steg 27 velger
    ingenting (ingen `handling`, `omvisning.py` 1074–1080; klonen viser
    knappen slik den er, 869). Da stemmer «Velg [Alle] for å se resten» bare
    om brukeren selv har valgt «Over 32 MNOK». *Forslag:* merket tegnes valgt
    (✓ og fyll, som `stil.css` 1348–1351), og teksten blir «[✓ Over 32 MNOK]
    viser bare aksjene grensene i sjekkene er satt for. [Alle] viser alle, og
    alle kan følges.» *Alternativ:* steget velger «Over 32 MNOK» mens det
    står, som steg 8 sorterer, og setter valget tilbake etterpå.
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått. «Velg [Alle]» i tillegg 2 kom fra rådet og føres som rådets feil.
36. **Datoen for børslista (middels; AK51).** Appen kjenner ikke datoen når
    sidene vises: tabellen `boersliste` har bare `kode` og `navn`
    (`0010_valg.sql`), og webserveren leser ikke fila. Stien er en konstant,
    `LISTEFIL = PROSJEKTROT / "data" / "proever" / "symbolliste-OL-2026-10-22.json"`
    (`src/omsetning.py` 84), som `--les-boerslista` leser
    (`fetch_prices.py` 2345–2350, `valg.les_boerslista` 465–481).
    *Forslag:* datoen leses av navnet på `omsetning.LISTEFIL` (ÅÅÅÅ-MM-DD), uten
    migrasjon, og en test sier at `--les-boerslista` leser den samme
    konstanten. *Alternativ:* datoen lagres i basen når lista leses
    (migrasjon; regel 22 sier hvem som skriver basen).
    *Svar 09.12 kl. 20:50 (gruppen, rådet anbefalte det):* som foreslått.
37. **Hvordan kontrollene tegnes som i appen (lav; AK41).** Ingen av dem er en
    makro i dag: bryteren «Vis KI-tekst» (`aksje.html` 398–402, `index.html`
    471–475), «Mine notater» med ikonet (`_ramme.html` 67), en valgt
    `valgbrikke` (`folg.html` 121, `stil.css` 1348–1351), stjernen
    (`index.html` 59, SVG, `stil.css` 568–574) og «Alle»/«Min liste»
    (`index.html` 325–331, `stil.css` 581–586). `omvisning.py` er ren Python
    uten Jinja. *Forslag:* hver kontroll blir en makro i en ny
    `_kontroller.html`, som sidene bruker; `omvisning.py` får hjelpere som gir
    samme tagg, klasser, `aria`-attributter og SVG, og en test sammenligner
    hver hjelper med makroen. Stilen løftes ut av `:where(.side-oversikt)`, så
    den virker i boksen på aksjesiden.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).
38. **Boksen rundt summen i steg 14 (lav; AK44).** Appen har ingen boks med
    gul kant og lys gul bakgrunn. *Forslag:* kant i `--oransje` (samme som
    `.omvisning-ring`, `stil.css` 1708) og bakgrunn
    `color-mix(in srgb, var(--oransje) 16%, transparent)`, som den gule rammen
    rundt kolonnen i steg 8 (`stil.css` 1711); teksten i `--blekk`.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43, gjentatt 09.12 kl. 20:50).

*Lagt til 2026-12-09 etter tillegget kl. 21:10:* spørsmål 39–42.

39. **Kallene som er igjen (lav; AK53).** Forslaget sier «Resten måler
    omsetningen til andre aksjer», men hentingen og nye forsøk får kallene
    først (`omsetning.py` 15–22). *Forslag:* «Hver aksje bruker 1 av de 20
    kallene i døgnet hos EODHD, og hovedindeksen 1. Resten går først til et
    nytt forsøk hvis noe feiler, og så til å måle omsetningen for andre aksjer,
    så «Følg en aksje» kan vise den.»
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43).
40. **En aksje som ikke er målt (middels; AK54).** I lista på «Følg en aksje»
    står «ikke målt ennå» uten merket, med vilje (BH6 i 8.22,
    `Foelgbar.utenfor`), mens appen ellers merker en aksje som ikke er målt,
    «Utenfor målingen» (`valg.utenfor_maalingen`, FR-412, `prd.md`
    1275–1276), og siden for én aksje sier det (`folg.html` 56). Det er to
    tilstander: i lista før den følges, og etter. *Forslag:* oppførselen står,
    og tekstene sier det likt alle fire steder: «Ikke målt ennå» i lista, og
    merket «Utenfor målingen» når den følges, til omsetningen er målt. Hjelpen:
    «En aksje som ikke er målt ennå, merkes «Utenfor målingen» når den
    følges.» *Alternativ:* lista viser også merket «Utenfor målingen» ved
    «ikke målt ennå», som resten av appen (kode i `folg.html` og
    `Foelgbar.utenfor`, og VG5-testene).
    *Svar 09.12 kl. 22:47 (gruppen, rådet anbefalte det):* som foreslått.
41. **«forrige dag med kurs» og «børsdagen før» (lav; AK56).** Begge regnes
    av `endring_i_prosent` fra raden før i serien. *Forslag:* «fra forrige dag
    med kurs» i begge, fordi det er det koden gjør når en aksje mangler kurs en
    børsdag.
    *Svar:* lav, bygges med forslaget (stående regel 08.12 kl. 21:43).
42. **«Positiv er vanligere enn negativ» (middels; AK57).** Skjevheten gjelder
    en periode der kursene steg (`begrunnelser.md` 278–280), og målingen
    beskriver perioden, ikke det som kommer. Forslaget sier det som en regel.
    *Forslag:* «Positiv har vært vanligere enn negativ i perioder der kursene
    steg, fordi en trend kan vare i uker.» *Alternativ:* forslaget fra
    tillegget ordrett.
    *Svar 09.12 kl. 22:47 (gruppen, rådet anbefalte det):* som foreslått.

*Lagt til 2026-12-10 fra gjennomgangen av alle fem PR-ene (lave funn der
forslaget er et spørsmål til gruppen):*

43. **KI-tekst på Innstillinger i demoen (lav; AKF9).** Teksten sier «skrevet
    av en språkmodell … Merket «Laget av KI».», også i demoen. I demoen er
    teksten om dagen og fem tekster om aksjer skrevet for hånd, med et annet
    merke (`ki_visning.py` 89, `docs/hjelp.md` 166). *Forslag:* teksten i
    demoen slutter med «I demoen er noen skrevet for hånd, og merket slik.»,
    som hjelpen for «Signalet forklart». *Alternativ:* som nå.
    *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* som foreslått.
    Bygget 10.12 i #211 (`d55a4b50`): `innstillinger.html` har setningen
    ordrett fra forslaget, bare i demoen (`eksempeltall`), og
    `docs/hjelp.md` sier det. Hjelpen for «Signalet forklart» sier «I demoen
    er noen av tekstene skrevet for hånd, og merket slik.» (`DEMO_FOR_HAAND`);
    forslaget har «noen» uten «av tekstene», og byggingen bruker forslagets
    ord. Gruppen ser forskjellen i «Til gruppen før flettingen». `test_43_ki_teksten_i_demoen` i
    `test_de_smaa_tekstene_8_38.py` feilet mot koden fra før, i demoen og i
    den ekte versjonen (hjelpen).
44. **Kopier fra siden i stedet for makroer (lav; AKF16, AK41, avvik 2).** Det
    godkjente forslaget i spørsmål 37 var makroer i `_kontroller.html`. Byggingen
    bruker kopier fra siden (`data-klon`), som har stilen og tilstanden fra
    appen, og en rad faller bort når elementet ikke finnes på siden (for
    eksempel ☆-raden i steg 25 når alle aksjene har stjerne). *Forslag:*
    kopiene står. *Alternativ:* makroene i spørsmål 37.
    *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* som foreslått.
    Kopiene fra siden (`data-klon`) står, og koden er ikke endret.
45. **«og 1 andre» når KI-oppsettet faller tilbake (lav; ECH6, AK34).**
    Rettingen til «og 1 annen» skjer bare i oppsettet. Står én setning utenfor
    formene, eller har et navn punktum og mellomrom («Wilh. Wilhelmsen»), står
    teksten som før, med «1 andre». *Forslag:* et filter bytter bare
    «og 1 andre» med «og 1 annen» også i teksten som faller tilbake.
    *Alternativ:* rettingen gjelder bare oppsettet, og spesifikasjonen sier det.
    Bygget nå: i linja om Min liste byttes bare «og 1 annen» til slutt, ikke
    «annen» inne i et navn (`ki_oppsett.min_liste_oppsett`).
    *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* som foreslått.
    Bygget 10.12 i #210 (`ac04da11`): filteret `ki_oppsett.en_annen` bytter
    bare «) og 1 andre» etter parentesen for den siste aksjen med «) og 1
    annen», og `index.html` bruker det for teksten om dagen når den står i én
    `<p class="ki-tekst">`. Et navn har ingen parentes, så «andre» eller
    «annen» inne i et navn, «og 11 andre» og «andres» står. De to nye testene
    i `TestSvaret10_12` (`test_ki_oppsettet_8_38.py`) feilet mot koden fra
    før: filteret fantes ikke, og oversikten med «Wilh. Wilhelmsen» viste «og
    1 andre».
46. **«så signalet er mindre sikkert» (lav; BL11, AK8).** Setningen er gruppens
    ordrett (`valg.UTENFOR_FORKLART`, og steg 12 og 26), men «mindre sikkert»
    kan leses som at signalet ellers er sikkert, mot «Signalet er ikke en
    spådom». Henger sammen med S7 (steg 12). *Forslag:* «… så grensene er ikke
    prøvd ut på så lite handel», som den gamle raden i steg 28. *Alternativ:*
    som nå.
    *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* som foreslått.
    Svaret kaller «mindre sikkert» rådets ord. Setningen står i del 1 og i
    tillegg 2 (`docs/ai-prompts/2026-12-09.md` 272 og 400), og tillegg 2 sier
    at alle svarene der er etter rådets anbefaling. Rettingen er gruppens svar.
    Bygget 10.12 med `grep` etter «mindre sikkert» i `src/`, `tests/` og
    `docs/hjelp.md`: steg 12 og 28 i `omvisning.py` i #209 (`2d5aecd9`), og
    `valg.UTENFOR_FORKLART` og `docs/hjelp.md` i #211 (`bc25ecc4`). I
    omvisningen står «Kan følges, men grensene er ikke prøvd ut på så lite
    handel». Forklaringen ved merket blir «Kan følges. Grensene i sjekkene er
    ikke målt på aksjer som omsettes så lite, så grensene er ikke prøvd ut på
    så lite handel.», der «Grensene» og «grensene» nå står i begge leddene;
    se «Til gruppen før flettingen». Testene som feilet mot koden fra før:
    `TestSvaret10_12::test_46_ikke_mindre_sikkert` i
    `test_omvisningen_8_38.py` og `test_de_smaa_tekstene_8_38.py`, og de
    eldre testene med teksten (`TestSteg12::test_teksten_og_merkene`,
    `test_steg_26_foelg_en_aksje`, `test_s7_utenfor_maalingen_i_steg_12`,
    `test_teksten_staar_ordrett[28]` og `test_merket_forklart`). Det som står
    i dagsfilene, i svaret på S7 og i spørsmålet over, er historikk og står
    som før.
    *Svar 10.12 kl. 15:36 (gruppen, rådet anbefalte det), på merknaden om to
    ganger «grensene» (se «Særskilt»):* forklaringen blir ordrett «Kan følges,
    men grensene i sjekkene er satt ut fra aksjer som handles mer.», den
    samme setningen overalt. Sjekket mot koden før byggingen: grensene i
    sjekkene er målt på de 15 aksjene, som alle omsettes for over 32 MNOK
    (`prd.md` 363–364, «grensene i signalet er målt på dem»;
    `valg.GRENSE_MNOK`; `designregler.md` 125), så setningen stemmer. Bygget 10.12 i #209
    (`a534bae8`, steg 12 og 28) og #211 (`0109d5db`, `valg.UTENFOR_FORKLART`,
    Følg-siden og `docs/hjelp.md`). `grep` etter «prøvd ut på så lite handel»
    og «ikke målt på aksjer som omsettes så lite» finner ingen i `src/`,
    `tests/` (utenom testene som leter etter dem) eller `docs/hjelp.md`.
    `test_46_ikke_mindre_sikkert` i begge testfilene leter også etter den
    eldre setningen; den, `test_merket_forklart` og de eldre testene med
    teksten feilet mot koden fra før.


## Gjennomgangen av alle fem PR-ene (09.–10.12)

Fire roller lest mot head-ene `6ffa9b5c`, `1b764407`, `918e4911`, `2f0645cc`
og `83b49316`: ingen høye, 16 på middels (S1–S16) og 44 lave. Funnene står i
scratchpad (`8-38-funn.md` og `8-38-{BL,ECH,TH,AKF}.md`). De lave er bygget
etter den stående regelen 08.12 kl. 21:43, med forslaget i fila, i den PR-en
der de oppsto.

- **S1 (BL1, #211)** Webserveren lastet modellfilene ved hver side gjennom
  `hjelpetekster()` → `omsetning` → `fetch_prices` (AD-10). *Forslag:*
  `LISTEFIL` og `boerslista_dato` i en egen modul, og testen ber om en side
  som viser hjelpen. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* som foreslått: `src/boerslista.py`, og BH14-testen
  ber også om `/innstillinger`.
- **S2 (BL2, AKF2, #212)** «Utenfor målingen» var bare for skjermleseren i
  ruta i Børsometer. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* merket står synlig under endringen i ruta der det
  er plass (`utenforplass` i `boersometer.py`, klassen `utenfor-bredest`), og
  alltid i tabellen under.
- **S3 (BL3, #212)** `docs/hjelp.md` sa «halvfet» om radene. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* som
  foreslått: «gul strek», og en test finner «halvfet».
- **S4 (ECH1, #210)** Linja om Min liste mistet streken. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* som
  foreslått: regelen gjelder også `<div>`.
- **S5 (ECH2, #210)** Prikket strek på styrken i «Blant dem var», ikke på
  «og N andre» i linja om Min liste. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* som foreslått.
- **S6 (ECH8, BL8, #209)** Gruppen «Etter et trykk på «Følg»» med full liste og
  i et bytte. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* som foreslått: ingen gruppe med full liste, og «Etter et
  trykk på «Bytt inn»» i et bytte.
- **S7 (ECH9, #209)** Steg 12: «handles lite» om en aksje som ikke er målt.
  *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* rådets tekst rettes som foreslått: «handles lite, eller er ikke målt
  ennå. Kan følges, men signalet er mindre sikkert».
- **S8 (AKF1)** «Til gruppen før flettingen» viste ingen tekst ordrett. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):*
  delen er skrevet om fra koden på #212, med fil og linje og hvem sine ord
  hver tekst er. Gruppen leser den før flettingen.
- **S9 (AKF3, #209)** Knappene i boksen var `omvisning-knapp`. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* som
  foreslått: kopier fra siden (`data-klon`), i elementene de står i der
  (`data-klon-omslag`), med knappen fra appen som reserve når siden ikke har
  den (`data-klon-reserve`).
- **S10 (AKF4, #211)** Leddet «, med en bransje appen kjenner» i
  `foelg_en_aksje`. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* leddet beholdes, fordi det er riktig (lista utelater
  aksjer uten en bransje appen kjenner, spørsmål 34); rådet anbefalte det, mot
  forslaget. Teksten er som før.
- **S11 (TH1, #209)** Testen for AK30 prøvde ikke steg 10. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* en
  nettlesertest med siste dag i dag, i går og for tre dager siden.
- **S12 (TH2, #211)** Testen for den grå knappen med 0 møtte aldri en 0.
  *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* grensen settes over alle aksjene i testen, så «Over …» har 0, i
  begge versjonene.
- **S13 (TH3, #209)** Testen fra 8.41 for `fra` var løsnet. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* som
  foreslått.
- **S14 (TH4, #210)** KI-oppsettet var bare prøvd i demoen. *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* én tekst
  per fast form, og en tekst om dagen og en om aksjen i den ekte versjonen.
- **S15 (TH5, #210)** *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* avtrykket av hele `src/ki_dagen.py`.
- **S16 (TH7, #210)** *Svar 10.12 kl. 00:05 (gruppen, rådet anbefalte det):* testen i `test_demo_ki.py` teller prikket strek
  og fete navn i oppsettet mot teksten, og ordene.

De lave som venter eller er spørsmål: BL11 er spørsmål 46, ECH6 (det som
faller tilbake) spørsmål 45, AKF9 spørsmål 43 og AKF16 spørsmål 44. Alle
fire er besvart 10.12 kl. 11:40 og bygget (se spørsmålene). BL12 og
AKF6 er rettet i #212. ECH14 sier at børsen også skal være en verdi i
`foelg_en_aksje`; etter svaret på S10 står teksten som før, så bare grensen
er tatt fra `valg.GRENSE_MNOK` (AKF11). TH19 for AK21 i den ekte versjonen
følger S2.

## Til gruppen før flettingen

*Skrevet om 10.12 etter svaret på S8 (AKF1), fra koden på grenen for #212
(`16b6f2ab`), etter rettingene fra gjennomgangen og svarene kl. 00:05. Gruppen
leser delen før flettingen.*

*Laget på nytt 10.12 etter svaret kl. 11:40 på spørsmål 43–46, med det samme
skriptet, fra koden på #212 (`6001abcc`). Tekstene som er endret, er de tre
med «grensene er ikke prøvd ut på så lite handel» (spørsmål 46), KI-teksten på
Innstillinger (spørsmål 43) og den nye raden om «og 1 annen» (spørsmål 45);
merkingen av dem er satt for hånd. Resten er linjenumre som har flyttet seg.*

*Laget på nytt 10.12 etter gruppens svar kl. 15:36 og flettingen av main, fra
koden på #212 (`0287e944`). De tre radene med forklaringen ved «Utenfor
målingen» har nå «Kan følges, men grensene i sjekkene er satt ut fra aksjer
som handles mer.», merket for hånd som gruppens ordrett. Resten er
linjenumre.*

Hver ny eller endret tekst står ordrett, med fil og linje. Merkene, som
brikkene og pillene, står som [T +1], [3 av 3] eller [Blandet]. Et felt fra
appen står som ‹navn›, og en kontroll som omvisningen kopierer fra siden, som
[kopi fra siden: velger]. Hvem sine ord teksten er, står i kursiv:

- *gruppens ordrett*: står ordrett i del 1–3, tilleggene eller et svar
  (akseptkriteriene i spesifikasjonen);
- *forslag fra spørsmål N*: forslaget i spørsmålet, godkjent av gruppen eller
  den stående regelen for lave;
- *forslag fra gjennomgangen*: forslaget i et funn, godkjent 10.12 kl. 00:05;
- *byggeagentens egne*: står ikke ordrett i spesifikasjonen.

Merkingen er slått opp mot spesifikasjonen av et skript, setning for setning.
*Gruppens, med byggeagentens ord i resten* betyr at minst én setning står
ordrett der og minst én ikke gjør det.

Alle tekstene er sjekket mot `RAAD` og `GJETNING` (med `AARSAKER`) i
`src/ki_kontroll.py`. Bare én har treff: «Signalet er ikke en spådom og ikke
et råd om å kjøpe eller selge.» («råd», «kjøp», «selg»), og «ikke» står foran
i samme setning, så `tests/test_raadordene_9_12.py` stopper den ikke
(spørsmål 17 for `tests/test_hjelpetekster.py`).

### Hjelpen bak «?» (`hjelpetekster.py`)

- «Signalstyrke: hvor mange av de 3 sjekkene som slo ut, fra 0 til 3.» — `src/hjelpetekster.py` 567. *byggeagentens egne.*
- «[3 av 3] alle tre slo ut» — `src/hjelpetekster.py` 114. *forslag fra spørsmål 3.*
- «[2 av 3] to slo ut: står under «Skilte seg ut»» — `src/hjelpetekster.py` 114. *gruppens ordrett.*
- «[1 av 3] én slo ut, uten ring» — `src/hjelpetekster.py` 114. *gruppens ordrett.*
- «Både [+1] og [-1] teller som utslag. Ring rundt tallet betyr 2 eller 3.» — `src/hjelpetekster.py` 587. *gruppens, med byggeagentens ord i resten.*
- ««–» i stedet for et tall: ingen vurdering den dagen, og teksten under sier hvorfor.» — `src/hjelpetekster.py` 597. *gruppens ordrett.*
- «Signalet er ikke en spådom og ikke et råd om å kjøpe eller selge.» — `src/hjelpetekster.py` 986. *gruppens ordrett.*
- «Retningen sier om sjekkene som slo ut, ga [+1] eller [-1], ikke hvor kursen går videre.» — `src/hjelpetekster.py` 612. *byggeagentens egne.*
- «Retning: om de sjekkene som slo ut, ga [+1] eller [-1], ikke hvor kursen går videre.» — `src/hjelpetekster.py` 643. *byggeagentens egne.*
- «Positiv har vært vanligere enn negativ i perioder der kursene steg, fordi en trend kan vare i uker.» — `src/hjelpetekster.py` 668. *forslag fra spørsmål 42.*
- «Trend: ligger kursen justert for utbytte mer enn 2 % over eller under snittet av de siste 50 børsdagene?» — `src/hjelpetekster.py` 678. *byggeagentens egne.*
- «[T +1] mer enn 2 % over» — `src/hjelpetekster.py` 685. *byggeagentens egne.*
- «[T 0] innenfor 2 %» — `src/hjelpetekster.py` 686. *byggeagentens egne.*
- «[T -1] mer enn 2 % under» — `src/hjelpetekster.py` 687. *byggeagentens egne.*
- «Bevegelse: endringen fra børsdagen før, mot de vanlige svingningene de 20 børsdagene før. Slår ut over 1 standardavvik. Måles mot hvor mye akkurat denne aksjen pleier å svinge.» — `src/hjelpetekster.py` 688. *byggeagentens egne.*
- «[B +1] slo ut, og kursen steg» — `src/hjelpetekster.py` 699. *byggeagentens egne.*
- «[B 0] innenfor 1 standardavvik» — `src/hjelpetekster.py` 700. *byggeagentens egne.*
- «[B -1] slo ut, og kursen falt» — `src/hjelpetekster.py` 701. *byggeagentens egne.*
- «Interesse: volumet mot medianvolumet de 20 børsdagene før. Slår ut over 1,5 ganger medianen. Volum har ingen retning i seg selv, så fortegnet følger dagens kursendring.» — `src/hjelpetekster.py` 702. *byggeagentens egne.*
- «[I +1] slo ut en dag kursen steg» — `src/hjelpetekster.py` 709. *byggeagentens egne.*
- «[I 0] slo ikke ut, eller kursen var uendret» — `src/hjelpetekster.py` 710. *byggeagentens egne.*
- «[I -1] slo ut en dag kursen falt» — `src/hjelpetekster.py` 713. *byggeagentens egne.*
- «Hvorfor signalet ble: 3 sjekker, hver på sin del av dataene: kursnivå, endring og volum. «Ga» er det sjekken ga: [+1], [0] eller [-1], og «Målt mot» er tallet sjekken ble avgjort av, med prikken mot feltet der sjekken gir 0. Summen teller sjekkene som slo ut, uten vekting.» — `src/hjelpetekster.py` 718. *byggeagentens egne.*
- «Sammenlign siste børsdag med: øverst i hver rad står alltid siste børsdag. Med en periode eller en dag du velger, står en linje under hver rad: sluttkursen den dagen, endringen derfra til siste børsdag og signalet som er lagret for dagen. [3 av 3] gjelder siste børsdag.» — `src/hjelpetekster.py` 781. *byggeagentens egne.*
- «Søylene: endringen for hver aksje, fra størst fall til størst stigning, mørk fra 2 % opp eller ned. Den stiplede linja er indeksen: grønn når den steg, rød når den falt, grå ved 0,00 %. Et gult bransjesymbol er [3 av 3] siste børsdag.» — `src/hjelpetekster.py` 423. *byggeagentens egne.*
- «Signalet dag for dag: det appen skrev hver børsdag, aldri regnet på nytt, og «i ettertid» er regnet senere. Uka og måneden teller dagene med signalstyrke 2 eller mer, og [3 av 3] har ring. Klikk på en dag med kurs for å se hele siden for den dagen.» — `src/hjelpetekster.py` 461. *byggeagentens egne.*
- «For én dag følger størrelsen volumet mot vanlig, og for en periode er rutene like store.» — `src/hjelpetekster.py` 347. *byggeagentens egne.*
- «[ramme-gul] [3 av 3] siste børsdag: gul ramme» — `src/hjelpetekster.py` 354. *byggeagentens egne.*
- «[ramme-moerk] [2 av 3] siste børsdag: mørk ramme» — `src/hjelpetekster.py` 359. *byggeagentens egne.*
- «[uten-ramme] uten ramme: [0 av 3] eller [1 av 3]» — `src/hjelpetekster.py` 365. *byggeagentens egne.*
- «Uten ramme: [0 av 3] eller [1 av 3].» — `src/hjelpetekster.py` 557. *byggeagentens egne.*
- «Endring: endringen i prosent fra forrige dag med kurs, regnet på kursen justert for utbytte. På aksjesiden står de to dagene ved endringen, med ukedag og dato.» — `src/hjelpetekster.py` 480. *byggeagentens egne.*
- «Endring: endringen i sluttkursen fra forrige dag med kurs, eller for perioden du har valgt, justert for utbytte. Snitt i raden for bransjen er gjennomsnittet av endringen for aksjene i bransjen som har kurs, uten vekt.» — `src/hjelpetekster.py` 372. *byggeagentens egne.*
- «Oppdatert: når kursene sist ble hentet, i norsk tid.» — `src/hjelpetekster.py` 511. *byggeagentens egne.*
- «Neste henting: tidligst kl. 22 en børsdag. Kursene hentes bare hvis appen eller kveldsjobben kjører. Demoen henter ikke.» — `src/hjelpetekster.py` 533. *gruppens ordrett.*
- «Ingen kurser ennå: appen har ikke fått kurser for aksjen. En aksje som nettopp er tatt inn, får dem ved en senere henting.» — `src/hjelpetekster.py` 519. *byggeagentens egne.*
- «Et trykk på en bryter slår valget av eller på med en gang, og gjelder alle sidene. Valgene endrer ikke signalet.» — `src/hjelpetekster.py` 950. *byggeagentens egne.*
- «Kallene: hver aksje bruker 1 av de 20 kallene i døgnet hos EODHD, og hovedindeksen 1. Resten går først til et nytt forsøk hvis noe feiler, og så til å måle omsetningen for andre aksjer, så «Følg en aksje» kan vise den.» — `src/hjelpetekster.py` 886. *byggeagentens egne.*
- «Lista har aksjene på Oslo Børs appen ikke følger ennå, med en bransje appen kjenner. «Mest omsatt først» ordner etter omsetningen de 3 siste månedene, ikke etter signalet. Under 32 MNOK om dagen merkes «Utenfor målingen».» — `src/hjelpetekster.py` 924. *byggeagentens egne.*
- «En aksje som ikke er målt ennå, merkes «Utenfor målingen» når den følges.» — `src/hjelpetekster.py` 944. *forslag fra spørsmål 40.*
- «Lista over Oslo Børs er fra 22.10.2026. Nye aksjer kommer med når lista leses på nytt.» — `src/hjelpetekster.py` 958. *gruppens, med byggeagentens ord i resten.*
- «[Blandet] noen av sjekkene som slo ut, ga [+1], og noen [-1].» — `src/hjelpetekster.py` 627. *byggeagentens egne.*
- «[Blandet] noen [+1] og noen [-1].» — `src/hjelpetekster.py` 627. *byggeagentens egne.*

### «Følg en aksje» og Innstillinger

- «Alle aksjene kan følges. Grensene i sjekkene er målt på aksjer som omsettes for over 32 MNOK om dagen. Aksjer under det får merket «Utenfor målingen».» — `src/valg.py` 116. *gruppens ordrett.*
- «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» — `src/valg.py` 113. *gruppens ordrett (svaret 10.12 kl. 15:36 på merknaden etter spørsmål 46, rådet anbefalte det).*
- «Over 32 MNOK» — `src/ferdige_lister.py` 366. *forslag fra spørsmål 35.*
- «Under 32 MNOK (kan følges)» — `src/ferdige_lister.py` 366. *gruppens ordrett.*
- «Ikke målt ennå» — `src/ferdige_lister.py` 366. *forslag fra spørsmål 40.*
- «Alle aksjene er målt, så ingen står under «Ikke målt ennå».» — `src/app.py` 3300. *gruppens ordrett.*
- «Ingen av aksjene er målt over 32 MNOK, så ingen står under «Over 32 MNOK».» — `src/app.py` 3301. *byggeagentens egne.*
- «Ingen av aksjene er målt under 32 MNOK, så ingen står under «Under 32 MNOK (kan følges)».» — `src/app.py` 3302. *byggeagentens egne.*
- «Ingen aksjer passer med søket og filteret.» — `src/app.py` 3294. *byggeagentens egne.*
- «Demoversjon: oppdiktede selskaper og kurser.» — `src/app.py` 567. *gruppens ordrett.*

### Malene

- «Her slår du av og på hjelpen, KI-teksten og notatene. Valgene gjelder alle sidene og huskes på denne maskinen til demoen startes på nytt.» — `src/templates/innstillinger.html` 14. *gruppens, med byggeagentens ord i resten.*
- «Spørsmålstegnene og knappen «Omvisning». Forklaringene er faste, skrevet og sjekket av oss, uten KI. Av skjuler dem.» — `src/templates/innstillinger.html` 28. *gruppens ordrett.*
- «Korte tekster om dagen og om hver aksje, skrevet av en språkmodell ut fra appens tall og sjekket før de vises. Merket «Laget av KI». Av skjuler alle. Bryteren ved hver tekst er det samme valget. I demoen er noen skrevet for hånd, og merket slik.» — `src/templates/innstillinger.html` 42. *byggeagentens egne; siste setning, «I demoen er noen skrevet for hånd, og merket slik.», står bare i demoen og er forslaget i spørsmål 43 ordrett. Hjelpen for «Signalet forklart» sier «I demoen er noen av tekstene skrevet for hånd, og merket slik.».*
- «Dine egne notater om aksjene, ett kort per aksje, med signalet den dagen og hva som skjedde etterpå. Samlet i «Mine notater». Appen sier aldri om noe var riktig. Av skjuler notatene, men sletter ingenting.» — `src/templates/innstillinger.html` 59. *forslag fra spørsmål 7.*
- «Signalet viser hvor du kan se nærmere, ikke hva du bør kjøpe eller selge.» — `src/templates/index.html` 275. *byggeagentens egne.*
- «‹venter› ‹"endring" if venter == 1 else "endringer"› i lista venter på hentingen etter ‹tidsgrense›. (Demoen henter ikke.)» — `src/templates/index.html` 155. *byggeagentens egne.*
- «Gul strek: Aksjen skilte seg ut, med [2 av 3] eller [3 av 3]. Raden står slik også når du sorterer tabellen.» — `src/templates/index.html` 296. *byggeagentens egne: merkene i stedet for «2 eller 3 av 3» (AK26, avvik 4).*
- «Tabellen under viser de samme aksjene med gul strek.» — `src/templates/boersometer.html` 55. *byggeagentens egne.*
- «Tabellen under har gul strek ved aksjene med gul ramme.» — `src/templates/boersometer.html` 55. *byggeagentens egne.*
- «Venter på henting: ‹detalj.aksje.navn› følges på nytt. Kursene under er fra sist de ble hentet. (Demoen henter ikke.)Nye kommer ved neste henting, tidligst ‹oensket_hentes›.» — `src/templates/aksje.html` 34. *gruppens, med byggeagentens ord i resten.*
- «‹ukedag› ‹dato›» — `src/templates/aksje.html` 184. *byggeagentens egne.*
- «Median omsetning de 3 siste månedene: ca. ‹tall› MNOK om dagen, ‹'regnet av kursene til' if omsetning.kursene else 'målt'› ‹dato›. Det er under de ‹tall› MNOK signalet er målt på, så den merkes «Utenfor målingen».Det er over de ‹tall› MNOK signalet er målt på.» — `src/templates/folg.html` 52. *byggeagentens egne.*
- «Vis alle» — `src/templates/folg.html` 150. *forslag fra spørsmål 23.*
- «Lukk: trykk på samme ? igjen, eller på «Lukk» eller Esc.» — `src/templates/_hjelp.html` 51. *gruppens ordrett.*
- «ki-delnavn">‹del.overskrift›» — `src/templates/_ki_oppsett.html` 30. *byggeagentens egne.*
- «og 1 annen» i stedet for «og 1 andre» i teksten om dagen som står som før, bare etter parentesen for den siste aksjen — `src/ki_oppsett.py` 121 (`en_annen`), brukt i `src/templates/index.html` 488. *forslag fra spørsmål 45.*

### Omvisningen (`omvisning.py`), stegene med teksten i boksen

- **Steg 1 (demoen), «Velkommen til OSE Signal»** (`src/omvisning.py` 418):
  - «Hvilke aksjer på Oslo Børs skilte seg ut siste børsdag – og hvorfor?» *byggeagentens egne.*
  - «Hver børsdag sjekker appen tre ting:» *byggeagentens egne.*
  - «T +1 Trend Hvilken vei kursen har gått over tid» *byggeagentens egne.*
  - «B +1 Bevegelse Svingte mer enn den pleier i dag» *byggeagentens egne.*
  - «I +1 Interesse Ble handlet mer enn vanlig» *byggeagentens egne.*
  - «T +1 B +1 I +1 3 av 3 Alt grønt: opp på alle tre» *byggeagentens egne.*
  - «T -1 B -1 I -1 3 av 3 Alt rødt: ned på alle tre» *byggeagentens egne.*
  - «Jo flere som slår ut, jo mer har endret seg. Signalet sier hva som har skjedd – ikke hva du bør kjøpe eller selge.» *byggeagentens egne.*
  - «Kursene kommer fra EODHD, en tjeneste for børsdata. Gratisversjonen gir 20 kall om dagen: 18 aksjer, 1 til hovedindeksen og 1 i reserve. Du velger blant aksjene på Oslo Børs. KI kan forklare signalet med ord. Demo med oppdiktede selskaper.» *byggeagentens egne.*
- **Steg 3 (demoen), «Lurer du på noe? Trykk på ?»** (`src/omvisning.py` 479):
  - «Trykk på ? ved en overskrift for å få en forklaring. Her er hjelpen for Signalstyrke åpnet til venstre .» *byggeagentens egne.*
  - «Lukk: trykk på ? igjen, eller på [kopi fra siden: .hjelpevindu button.lukk].» *byggeagentens egne.*
  - «Kan slås av under Innstillinger.» *byggeagentens egne.*
- **Steg 4 (demoen), «Det viktigste først»** (`src/omvisning.py` 501):
  - «Overskriften hvor mange av aksjene som skilte seg ut siste børsdag, med 2 eller 3 av 3» *byggeagentens egne.*
  - «3 av 3 disse slo ut på alle tre sjekkene» *byggeagentens egne.*
  - «Mangler noen aksjer tall, står det under overskriften hvorfor.» *gruppens ordrett.*
- **Steg 5 (demoen), «Tabellen: alle aksjene»** (`src/omvisning.py` 519):
  - «Skilte seg ut 2 eller 3 av 3 står øverst i standard rekkefølge, med gul strek til venstre» *byggeagentens egne.*
  - «[kopi fra siden: #aksjene button.stjerneknapp.merket] gul stjerne: aksjen er i Min liste» *byggeagentens egne.*
  - «[kopi fra siden: #aksjene button.stjerneknapp:not(.merket)] tom stjerne: ikke i Min liste. Trykk for å legge den til» *byggeagentens egne.*
  - «[kopi fra siden: nav.visvalg a.visknapp:nth-of-type(1)] alle aksjene appen følger» *byggeagentens egne.*
  - «[kopi fra siden: nav.visvalg a.visknapp:nth-of-type(2)] bare dem med gul stjerne. Tallet på knappen er hvor mange» *byggeagentens egne.*
  - «Stjernen endrer ikke hvilke aksjer appen henter. Det velger du under «Dine egne aksjer».» *byggeagentens egne.*
- **Steg 6 (demoen), «Trykk på et selskap»** (`src/omvisning.py` 548):
  - «Navn navnene med strek i tabellene» *byggeagentens egne.*
  - «Trykk på et selskap for å gå rett til aksjesiden. Det virker overalt der et selskap står.» *byggeagentens egne.*
- **Steg 7 (demoen), «Signalstyrke og retning»** (`src/omvisning.py` 556):
  - «T +1 Slo ut opp» *byggeagentens egne.*
  - «T -1 Slo ut ned» *byggeagentens egne.*
  - «I 0 Slo ikke ut» *byggeagentens egne.*
  - «3 av 3 alle tre slo ut» *byggeagentens egne.*
  - «2 av 3 to slo ut» *byggeagentens egne.*
  - «1 av 3 én slo ut» *byggeagentens egne.*
  - «↑ Positiv de som slo ut, gikk opp» *byggeagentens egne.*
  - «↓ Negativ de som slo ut, gikk ned» *byggeagentens egne.*
  - «↔ Blandet de dro hver sin vei» *byggeagentens egne.*
  - «– Ingen ingen slo ut» *byggeagentens egne.*
  - «De tre teller like mye. Forklaringen står alltid i boksen «Slik leser du signalet» på oversikten. Bruk signalet til å velge hvilke aksjer du vil se nærmere på: les aksjesiden og selskapets egne sider, og gjør din egen vurdering.» *byggeagentens egne.*
- **Steg 8 (demoen), «Sorter etter det som betyr noe for deg»** (`src/omvisning.py` 582):
  - «Trykk på en overskrift for å sortere. Her er tabellen sortert på Endring.» *byggeagentens egne.*
  - «Selskap A til Å» *byggeagentens egne.*
  - «Sluttkurs høyest kurs øverst» *byggeagentens egne.*
  - «Endring størst oppgang øverst» *byggeagentens egne.*
  - «Signalstyrke 3 av 3 øverst» *byggeagentens egne.*
  - «Retning Positiv øverst» *byggeagentens egne.*
  - «Trykk to ganger for motsatt vei. «Standard rekkefølge» tar deg tilbake: de som skilte seg ut, øverst.» *byggeagentens egne.*
- **Steg 9 (demoen), «Dagen med ord, av KI»** (`src/omvisning.py` 599):
  - «Kort om dagen: børsen, aksjene som skilte seg ut, og bransjene.» *gruppens ordrett.*
  - «Laget av KI skrevet av en språkmodell» *byggeagentens egne.*
  - «[kopi fra siden: #boersdagen-kort-fortalt form.dagsbryter] av og på her, eller under Innstillinger» *byggeagentens egne.*
  - «Hvordan KI holdes i sjakk, ser du på aksjesiden.» *byggeagentens egne.*
- **Steg 10 (demoen), «Hvilken dag vil du se?»** (`src/omvisning.py` 619):
  - «[kopi fra siden: .periodevalg li:first-child a] Siste børsdag» *gruppens ordrett.*
  - «[kopi fra siden: .periodevalg li:nth-child(2) a] [kopi fra siden: .periodevalg li:nth-child(3) a] Endringen over en periode» *gruppens ordrett.*
  - «[kopi fra siden: .periodevalg li.datoen] Bla, eller velg en dag» *gruppens ordrett.*
  - «Alt på siden følger valget.» *gruppens ordrett.*
  - ««I år» er fra 1. januar, «1 år» de siste 12 månedene. Gratiskontoen hos EODHD gir kurser ett år tilbake.» *gruppens ordrett.*
- **Steg 11 (demoen), «Slo aksjene børsen?»** (`src/omvisning.py` 643):
  - «mørk søyle: 2 % eller mer, opp eller ned» *byggeagentens egne.*
  - «lys søyle: under 2 %» *byggeagentens egne.*
  - «hovedindeksen» *forslag fra spørsmål 39.*
  - «0 %, ingen endring» *byggeagentens egne.*
  - «trykk på merket over en søyle for å gå rett til aksjen» *byggeagentens egne.*
  - «Gapet mellom 0-streken og den stiplede linja er hvor mye indeksen endret seg. En søyle som går lenger opp enn den stiplede linja, gjorde det bedre enn indeksen. Tallet under indeksen sier hvor mange som gjorde det.» *byggeagentens egne.*
  - «Linja er rød når indeksen falt, grønn når den steg, og grå når den sto stille.» *byggeagentens egne.*
- **Steg 12 (demoen), «Dine egne aksjer»** (`src/omvisning.py` 671):
  - «Egen du har lagt den til selv» *byggeagentens egne.*
  - «Utenfor målingen handles lite, eller er ikke målt ennå. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» *gruppens, med byggeagentens ord i resten; «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» er gruppens ordrett (svaret 10.12 kl. 15:36).*
  - «Legg til aksjer appen skal hente, opptil 18 i alt. De får merket Egen .» *gruppens ordrett.*
  - «[kopi fra siden: #dine-egne-aksjer a.knapp.hoved] Legg til» *gruppens ordrett.*
  - «[kopi fra siden: #dine-egne-aksjer form[action="/fjern"] button.knapp.liten] Ta ut» *byggeagentens egne.*
  - «[kopi fra siden: #dine-egne-aksjer form[action="/angre"] button.knapp.liten] Før kl. 22» *byggeagentens egne.*
  - «Statusen følger hentingen kl. 22:» *gruppens ordrett.*
  - «Venter på henting valgt, ikke hentet ennå» *byggeagentens egne.*
  - «→ Tatt inn kursene kommer» *byggeagentens egne.*
  - «→ Hentet står i tabellen» *byggeagentens egne.*
  - «Fjernes ved hentingen tas ut etter kl. 22» *byggeagentens egne.*
  - «Taket er 18. Stjernen ★ velger bare hva som står i Min liste.» *gruppens ordrett.*
- **Steg 15 (demoen), «Kursgrafen: hva linjene betyr»** (`src/omvisning.py` 766):
  *Rettet 2026-12-11 (spørsmål 15 i 8.39, gruppens svar 10.12 kl. 20:00):* radene i steg 15 er gruppens tekst fra del 4 (`spec-8-37c-omvisningen.md` 209), ikke byggeagentens egne. Steget er delt i 15 og 16 i 8.39 (svaret 11.12 kl. 14:25).
  - «kursen» *forslag fra spørsmål 16.*
  - «hovedindeksen» *forslag fra spørsmål 39.*
  - «T Trend: snittet siste 50 dager. Kursen langt over eller under gir utslag» *byggeagentens egne.*
  - «B Bevegelse: lyst bånd, vanlig sving. Kursen utenfor båndet gir utslag» *byggeagentens egne.*
  - «I Interesse: gul strek i volumet. Søyle over streken gir utslag» *byggeagentens egne.*
  - «Prikkene på kurslinja er dagene som skilte seg ut, i fargen for retningen, med gul ring ved 3 av 3. Før musa over grafen for å se tallene hver dag.» *byggeagentens egne.*
- **Steg 16 (demoen), «Signalet forklart, med og uten KI»** (`src/omvisning.py` 792):
  - «Uten KI øverst: appen selv, etter reglene. Står alltid.» *byggeagentens egne.*
  - «Med KI Laget av KI under: en språkmodell forklarer de tre sjekkene med vanlige ord» *byggeagentens egne.*
  - «Slik holdes KI i sjakk:» *byggeagentens egne.*
  - «1 den får bare appens tall for aksjen og dagen» *byggeagentens egne.*
  - «2 hvert tall sjekkes, og er merket med prikket strek» *byggeagentens egne.*
  - «3 stemmer et tall ikke, eller står det «kjøp» eller «selg», vises ikke teksten» *byggeagentens egne.*
  - «[kopi fra siden: #ki-teksten form.ki-bryter] slå KI av og på her eller under Innstillinger. Signalet blir det samme.» *byggeagentens egne.*
  - «I demoen er tekstene laget på forhånd.» *forslag fra spørsmål 12.*
- **Steg 17 (demoen), «Hva skjedde dag for dag?»** (`src/omvisning.py` 830):
  - «[kopi fra siden: #signalet-dag-for-dag li.dag:not(.tom):not(.utenfor):not(.ettertid):has(.retningspille)] hver børsdag: retningen, de tre merkene og signalstyrken. Trykk på en dag for hele siden den dagen.» *byggeagentens egne.*
  - «[kopi fra siden: #signalet-dag-for-dag li.dag.ettertid] regnet ut fra kursene etterpå, ikke samme kveld. Signalstyrken er med, KI-teksten ikke.» *byggeagentens egne.*
  - «Øverst hvor mange ganger aksjen har hatt 3 av 3» *byggeagentens egne.*
  - «Uka til høyre: hvor mange dager den uka skilte seg ut» *byggeagentens egne.*
  - «[tekst fra siden: #signalet-dag-for-dag p.maanedssum strong] nederst: dagene som skilte seg ut, og hvor ofte hver sjekk slo ut» *gruppens ordrett.*
  - «Gul kant: 3 av 3 den dagen. KI skriver bare samme kveld, aldri i ettertid, så den ikke finner på noe selv.» *byggeagentens egne.*
- **Steg 18 (demoen), «Vil du vite hva som skjer i selskapet?»** (`src/omvisning.py` 865):
  - «Signalet bygger bare på kurs og volum. Nyheter, rapporter og planer finner du hos selskapet selv.» *byggeagentens egne.*
  - «[kopi fra siden: .investorboble a] selskapets egne sider med årsrapporter, kvartalstall og presentasjoner» *byggeagentens egne.*
  - «I demoen åpnes en oppdiktet side i samme vindu. I den ekte versjonen står ↗, og selskapets egen side åpnes i et nytt vindu. Appen henter ingenting derfra.» *byggeagentens egne.*
- **Steg 20 (demoen), «Notatene: skriv ned hva du tenker»** (`src/omvisning.py` 895):
  - «Kom tilbake senere, så ser du hva som skjedde etterpå.» *byggeagentens egne.*
  - «[kopi fra siden: .notatknapper button:not([name])] lagrer teksten med dato og signal for dagen siden viser» *byggeagentens egne.*
  - «[kopi fra siden: .notatknapper button[name="foelg"]] lagrer og setter stjerne i Min liste» *byggeagentens egne.*
  - «[kopi fra siden: form.legg-til button] ny linje med dato i samme kort» *byggeagentens egne.*
  - «Ett kort per aksje. Slett fjerner hele kortet. Notatene lagres bare på denne maskinen til demoen startes på nytt.» *byggeagentens egne.*
- **Steg 21 (demoen), «Veien tilbake»** (`src/omvisning.py` 945):
  - «Øverst står siden du kom fra, for eksempel ‹ Markedsoversikt eller ‹ Børsometer. Trykk der for å gå tilbake.» *byggeagentens egne.*
- **Steg 25 (demoen), «Min liste: bare aksjene med gul stjerne»** (`src/omvisning.py` 1046):
  - «[kopi fra siden: nav.visvalg a.visknapp:nth-of-type(1)] alle aksjene appen følger» *byggeagentens egne.*
  - «[kopi fra siden: nav.visvalg a.visknapp:nth-of-type(2)] bare aksjene med gul stjerne ★» *byggeagentens egne.*
  - «[kopi fra siden: #aksjene button.stjerneknapp.merket] i Min liste: trykk for å ta den ut» *gruppens ordrett.*
  - «[kopi fra siden: #aksjene button.stjerneknapp:not(.merket)] ikke i Min liste: trykk for å ta den inn» *gruppens ordrett.*
  - «Min liste lagres på denne maskinen til demoen startes på nytt.» *byggeagentens egne.*
- **Steg 26 (demoen), «Mine notater: alltid for hånden»** (`src/omvisning.py` 1068):
  - «Alle notatene dine samlet, uansett hvor du er i appen.» *byggeagentens egne.*
  - «[kopi fra siden: #notatknapp] åpner og lukker panelet» *byggeagentens egne.*
  - «[kopi fra siden: #notatpanel button.panelflytt] flytter panelet til den andre siden» *byggeagentens egne.*
  - «[kopi fra siden: header.stripe a.sideknapp[href="/innstillinger"]] slå av notatene helt, så forsvinner knappen» *byggeagentens egne.*
- **Steg 27 (demoen), «Følg flere aksjer»** (`src/omvisning.py` 1087):
  - «Søk navn eller ticker» *byggeagentens egne.*
  - «[kopi fra siden: .bransjefilter label.valgbrikke:not(.tom)] [kopi fra siden: .omsetningsfilter label.valgbrikke:nth-of-type(2)] filtrer på bransje og omsetning» *byggeagentens egne.*
  - «[kopi fra siden: .sorteringen label.valgbrikke:has(input:checked)] sorter lista» *byggeagentens egne.*
  - «[kopi fra siden: .omsetningsfilter label.valgbrikke:nth-of-type(2)] viser bare aksjene grensene i sjekkene er satt for. [kopi fra siden: .omsetningsfilter label.valgbrikke:nth-of-type(1)] viser alle, og alle kan følges.» *forslag fra spørsmål 35.*
  - «Høyst 18 i alt, fordi gratisversjonen av kursdataene gir 20 kall om dagen. I demoen kan du velge blant noen få oppdiktede selskaper.» *byggeagentens egne.*
- **Steg 28 (demoen), «Følg en aksje med ett trykk»** (`src/omvisning.py` 1124):
  - «Alle demoselskapene i lista kan følges, også de som handles lite. Lista viser dem med mest omsatt først.» *gruppens, med byggeagentens ord i resten.*
  - «Til høyre på hver rad» *gruppens ordrett.*
  - «[kopi fra siden: #foelgbare td.valg a.knapp] legger aksjen til» *gruppens ordrett.*
  - «Ved navnet og omsetningen» *gruppens ordrett.*
  - «Utenfor målingen handles lite. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» *gruppens, med byggeagentens ord i resten; «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» er gruppens ordrett (svaret 10.12 kl. 15:36).*
  - «ikke målt ennå måles når appen har kall til overs. Kan følges likevel, og merkes «Utenfor målingen» når den følges.» *byggeagentens egne.*
  - «Etter et trykk på «Følg»» *gruppens ordrett.*
  - «Venter på henting → demoen henter ikke, så den blir stående» *byggeagentens egne.*
- **Steg 29 (demoen), «Innstillinger»** (`src/omvisning.py` 1192):
  - «? Vis hjelp: viser ? og knappen Omvisning» *byggeagentens egne.*
  - «[kopi fra siden: #ki-valget button.innstillingsbryter] KI-tekst: av eller på» *byggeagentens egne.*
  - «[kopi fra siden: #notater-valget button.innstillingsbryter] Notater: av eller på» *byggeagentens egne.*
  - «Valgene huskes på maskinen til demoen startes på nytt. Omvisningen finner du igjen under «Omvisning» øverst.» *byggeagentens egne.*
- **Steg 22 (demoen), «Børsometeret: hele lista som et kart»** (`src/omvisning.py` 950):
  - «Hele lista på ett blikk. Hvilke bransjer steg, og hvilke falt? Det står over hver bransje.» *byggeagentens egne.*
  - «under: én rute per aksje, samlet etter bransje» *gruppens ordrett.*
  - «Mål mot børsen: slo aksjene hovedindeksen?» *byggeagentens egne.*
  - «Slik leser du børsometeret: fargene, rammene og størrelsen. Neste steg viser dem på kartet.» *gruppens, med byggeagentens ord i resten.*
- **Steg 23 (demoen), «Bransjene: én rute per aksje»** (`src/omvisning.py` 969):
  - «opp 2 % + opp 0,5 % + under ±0,5 % ned 0,5 % + ned 2 % + Fargen» *byggeagentens egne.*
  - «Størrelsen mer handel enn vanlig gir større rute» *byggeagentens egne.*
  - «2 av 3 3 av 3 Rammen» *byggeagentens egne.*
  - «For en periode er alle like store.» *byggeagentens egne.*
  - «Trykk på en rute, for eksempel , for å gå rett til aksjesiden.» *byggeagentens egne.*
- **Steg 24 (demoen), «Se tallene som tabell»** (`src/omvisning.py` 1026):
  - «Tallene bak kartet, samlet etter bransje.» *byggeagentens egne.*
  - «[tekst fra siden: table.boersometertabell tbody td.tall:nth-child(3):has(.volumord)] volum mot vanlig: lavt, vanlig eller høyt. 1,00 er som vanlig, over 1,5 kan Interesse slå ut» *byggeagentens egne.*
  - «gul strek: aksjen skilte seg ut» *byggeagentens egne.*
  - «[kopi fra siden: details.tallene > summary] trykk igjen for å lukke» *byggeagentens egne.*
- **Steg 1 (den ekte), «Velkommen til OSE Signal»** (`src/omvisning.py` 418):
  - «Hvilke aksjer på Oslo Børs skilte seg ut siste børsdag – og hvorfor?» *byggeagentens egne.*
  - «Hver børsdag sjekker appen tre ting:» *byggeagentens egne.*
  - «T +1 Trend Hvilken vei kursen har gått over tid» *byggeagentens egne.*
  - «B +1 Bevegelse Svingte mer enn den pleier i dag» *byggeagentens egne.*
  - «I +1 Interesse Ble handlet mer enn vanlig» *byggeagentens egne.*
  - «T +1 B +1 I +1 3 av 3 Alt grønt: opp på alle tre» *byggeagentens egne.*
  - «T -1 B -1 I -1 3 av 3 Alt rødt: ned på alle tre» *byggeagentens egne.*
  - «Jo flere som slår ut, jo mer har endret seg. Signalet sier hva som har skjedd – ikke hva du bør kjøpe eller selge.» *byggeagentens egne.*
  - «Kursene kommer fra EODHD, en tjeneste for børsdata. Gratisversjonen gir 20 kall om dagen: 18 aksjer, 1 til hovedindeksen og 1 i reserve. Du velger blant aksjene på Oslo Børs. KI kan forklare signalet med ord.» *byggeagentens egne.*
- **Steg 16 (den ekte), «Signalet forklart, med og uten KI»** (`src/omvisning.py` 792):
  - «Uten KI øverst: appen selv, etter reglene. Står alltid.» *byggeagentens egne.*
  - «Med KI Laget av KI under: en språkmodell forklarer de tre sjekkene med vanlige ord» *byggeagentens egne.*
  - «Slik holdes KI i sjakk:» *byggeagentens egne.*
  - «1 den får bare appens tall for aksjen og dagen» *byggeagentens egne.*
  - «2 hvert tall sjekkes, og er merket med prikket strek» *byggeagentens egne.*
  - «3 stemmer et tall ikke, eller står det «kjøp» eller «selg», vises ikke teksten» *byggeagentens egne.*
  - «[kopi fra siden: #ki-teksten form.ki-bryter] slå KI av og på her eller under Innstillinger. Signalet blir det samme.» *byggeagentens egne.*
- **Steg 18 (den ekte), «Vil du vite hva som skjer i selskapet?»** (`src/omvisning.py` 865):
  - «Signalet bygger bare på kurs og volum. Nyheter, rapporter og planer finner du hos selskapet selv.» *byggeagentens egne.*
  - «[kopi fra siden: .investorboble a] selskapets egne sider med årsrapporter, kvartalstall og presentasjoner» *byggeagentens egne.*
  - «↗ betyr at selskapets egen side åpnes i et nytt vindu. Appen henter ingenting derfra.» *byggeagentens egne.*
- **Steg 20 (den ekte), «Notatene: skriv ned hva du tenker»** (`src/omvisning.py` 895):
  - «Kom tilbake senere, så ser du hva som skjedde etterpå.» *byggeagentens egne.*
  - «[kopi fra siden: .notatknapper button:not([name])] lagrer teksten med dato og signal for dagen siden viser» *byggeagentens egne.*
  - «[kopi fra siden: .notatknapper button[name="foelg"]] lagrer og setter stjerne i Min liste» *byggeagentens egne.*
  - «[kopi fra siden: form.legg-til button] ny linje med dato i samme kort» *byggeagentens egne.*
  - «Ett kort per aksje. Slett fjerner hele kortet. Notatene lagres bare på denne maskinen.» *gruppens, med byggeagentens ord i resten.*
- **Steg 25 (den ekte), «Min liste: bare aksjene med gul stjerne»** (`src/omvisning.py` 1046):
  - «[kopi fra siden: nav.visvalg a.visknapp:nth-of-type(1)] alle aksjene appen følger» *byggeagentens egne.*
  - «[kopi fra siden: nav.visvalg a.visknapp:nth-of-type(2)] bare aksjene med gul stjerne ★» *byggeagentens egne.*
  - «[kopi fra siden: #aksjene button.stjerneknapp.merket] i Min liste: trykk for å ta den ut» *gruppens ordrett.*
  - «[kopi fra siden: #aksjene button.stjerneknapp:not(.merket)] ikke i Min liste: trykk for å ta den inn» *gruppens ordrett.*
  - «Min liste lagres på denne maskinen.» *gruppens ordrett.*
- **Steg 27 (den ekte), «Følg flere aksjer»** (`src/omvisning.py` 1087):
  - «Søk navn eller ticker» *byggeagentens egne.*
  - «[kopi fra siden: .bransjefilter label.valgbrikke:not(.tom)] [kopi fra siden: .omsetningsfilter label.valgbrikke:nth-of-type(2)] filtrer på bransje og omsetning» *byggeagentens egne.*
  - «[kopi fra siden: .sorteringen label.valgbrikke:has(input:checked)] sorter lista» *byggeagentens egne.*
  - «[kopi fra siden: .omsetningsfilter label.valgbrikke:nth-of-type(2)] viser bare aksjene grensene i sjekkene er satt for. [kopi fra siden: .omsetningsfilter label.valgbrikke:nth-of-type(1)] viser alle, og alle kan følges.» *forslag fra spørsmål 35.*
  - «Høyst 18 i alt, fordi gratisversjonen av kursdataene gir 20 kall om dagen. Du kan velge blant nesten alle aksjene på Oslo Børs.» *gruppens, med byggeagentens ord i resten.*
- **Steg 28 (den ekte), «Følg en aksje med ett trykk»** (`src/omvisning.py` 1124):
  - «Alle aksjene i lista kan følges, også de som handles lite. Lista viser dem med mest omsatt først.» *forslag fra spørsmål 34.*
  - «Til høyre på hver rad» *gruppens ordrett.*
  - «[kopi fra siden: #foelgbare td.valg a.knapp] legger aksjen til» *gruppens ordrett.*
  - «Ved navnet og omsetningen» *gruppens ordrett.*
  - «Utenfor målingen handles lite. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» *gruppens, med byggeagentens ord i resten; «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» er gruppens ordrett (svaret 10.12 kl. 15:36).*
  - «ikke målt ennå måles når appen har kall til overs. Kan følges likevel, og merkes «Utenfor målingen» når den følges.» *byggeagentens egne.*
  - «Etter et trykk på «Følg»» *gruppens ordrett.*
  - «Venter på henting → med fra neste henting» *gruppens ordrett.*
- **Steg 29 (den ekte), «Innstillinger»** (`src/omvisning.py` 1192):
  - «? Vis hjelp: viser ? og knappen Omvisning» *byggeagentens egne.*
  - «[kopi fra siden: #ki-valget button.innstillingsbryter] KI-tekst: av eller på» *byggeagentens egne.*
  - «[kopi fra siden: #notater-valget button.innstillingsbryter] Notater: av eller på» *byggeagentens egne.*
  - «Valgene huskes på maskinen. Omvisningen finner du igjen under «Omvisning» øverst.» *gruppens, med byggeagentens ord i resten.*

### Ord byggeagenten har valgt selv (de 28 punktene i AKF-gjennomgangen)

Punktene fra `8-38-AKF.md`, med det som er endret etter gjennomgangen. Tekstene
står ordrett i lista over.

1. Sjekkradene i hjelpen: «[T +1] mer enn 2 % over», «[T 0] innenfor 2 %»,
   «[T -1] mer enn 2 % under», «[B +1] slo ut, og kursen steg», «[B 0] innenfor
   1 standardavvik», «[B -1] slo ut, og kursen falt», «[I +1] slo ut en dag
   kursen steg», «[I 0] slo ikke ut, eller kursen var uendret» og «[I -1] slo
   ut en dag kursen falt», og hovedtekstene for de tre sjekkene, som er kortet.
2. Rammeradene: «[3 av 3] siste børsdag: gul ramme», «[2 av 3] siste børsdag:
   mørk ramme» og «uten ramme: [0 av 3] eller [1 av 3]», regnet av
   `boersometer.ramme()` (BL9), og `boersometeret_ruta`.
3. Retningsradene med merket først.
4. «Gul strek»: «Aksjen skilte seg ut, med [2 av 3] eller [3 av 3].» (avvik 4).
5. «Ga noen [+1] og noen [-1], står det [Blandet].» i «Slik leser du signalet».
6. «Rammen» i Børsometer: «Tabellen under viser de samme aksjene med gul
   strek.» og «Tabellen under har gul strek ved aksjene med gul ramme.»
7. Steg 28 i demoen: «Alle demoselskapene i lista kan følges, også de som
   handles lite.»
8. Steg 28: gruppene er små linjer. Etter S6 står gruppen «Etter et trykk …»
   ikke med full liste, og heter «Etter et trykk på «Bytt inn»» i et bytte.
   Pila står ved «Venter på henting» (AKF10).
9. Steg 23: rutene har «opp 2 % +», «opp 0,5 % +», «under ±0,5 %», «ned 0,5 %
   +» og «ned 2 % +» (spørsmål 33). Rammene har styrken som pille (BL6).
10. Steg 29: «Notater: av eller på» ved bryteren «Vis notater».
11. Radene fra R1–R21 (de lave forslagene), som «Mangler noen aksjer tall,
    står det under overskriften hvorfor.» og «… til demoen startes på nytt.» i
    steg 20, 25 og 29.
12. Steg 12: statusrekka (spørsmål 31), og etter S7 «handles lite, eller er
    ikke målt ennå».
13. Overskriftene i KI-oppsettet: «Sjekkene», «Retningen», «De siste 20
    børsdagene» og «Hovedindeksen» (spørsmål 9, avvik 5).
14. Vinduet ved overskriften på Innstillinger.
15. «Ingen kurser ennå: …».
16. «Oppdatert: når kursene sist ble hentet, i norsk tid.» (spørsmål 16).
17. `foelg_en_aksje`: «, med en bransje appen kjenner». Etter svaret på S10
    står leddet, fordi det er riktig (spørsmål 34).
18. Grunnene ved tom liste for «Over» og «Under».
19. `folg.html`: «Omsetningen er ikke målt ennå, så den merkes «Utenfor
    målingen» når den følges, til omsetningen er målt.»
20. Steg 28: «… og merkes «Utenfor målingen» når den følges.» (spørsmål 40;
    «da» er byttet etter S6, BL8).
21. «En aksje som ikke er målt ennå, merkes «Utenfor målingen» når den
    følges.» (spørsmål 40).
22. «Venter på henting» i demoen: «… (Demoen henter ikke.)» (spørsmål 25).
23. Datoen for børslista står bare i den ekte versjonen.
24. Kursgrafen: datoen på egen linje (U147, spørsmål 27). Se under.
25. Vinduene heter «Oppdatert» og «Innstillinger», og knappene «Hjelp:
    oppdatert» og «Hjelp: innstillinger».
26. README: «(«Demoversjon»)» og «Venter på hentingen etter kl. 22».
27. `docs/hjelp.md`: de nye avsnittene er byggeagentens prosa.
28. Utseendet i #212: «Utenfor målingen» står etter S2 synlig under endringen
    der ruta har plass, og alltid i tabellen; «Mål mot børsen» har den små grå
    stilen (spørsmål 14); «?» ved periodeknappene har `margin-top: 4px` og
    krymper ikke (TH19); titlene i stegkortene har `min-height: 52px`.

### Særskilt

- **U147 (spørsmål 27, AKF13).** Testpersonen leste teksten med «6 mnd» og
  dato. Den står i overskriften over kursgrafen på aksjesiden, ikke over
  tabellen i «Signalet dag for dag», så byggingen valgte overskriften. Den har
  nå to linjer: «Kursutvikling, ‹perioden› fram til» og under den «‹ukedag›
  ‹dato›» (`span.grafdato`). Statusen i `docs/ux-logg.md` venter på gruppens ja.
- **«Signalet viser hvor du kan se nærmere, ikke hva du bør kjøpe eller
  selge.»** (ECH13). Før sto «Det viser hvor …», og «Det» viste til setningen
  om hva appen gjør, som er flyttet opp (U134). Spørsmål 26 sa «ingen nye
  ord», så gruppen ser ordet «Signalet».
- **Spørsmål 43–46** fra de lave er besvart 10.12 kl. 11:40 (gruppen, rådet
  anbefalte det), som foreslått, og bygget: KI-tekst i demoen (AKF9) i #211,
  kopiene i stedet for makroene (AKF16) står uten kodeendring, «og 1 annen» i
  teksten som faller tilbake (ECH6) i #210, og «så grensene er ikke prøvd ut
  på så lite handel» i stedet for «så signalet er mindre sikkert» (BL11) i
  #209 og #211. Tekstene står ordrett over, med hvem sine ord de er.
- **Spørsmål 46: to ganger «grensene».** Med svaret blir forklaringen ved
  merket «Kan følges. Grensene i sjekkene er ikke målt på aksjer som omsettes
  så lite, så grensene er ikke prøvd ut på så lite handel.» Første ledd er
  gruppens ord fra del 1, og andre ledd er forslaget i spørsmål 46. De sier
  nesten det samme. Byggingen har ikke endret mer enn svaret sier; gruppen
  ser setningen her.
  *Svar 10.12 kl. 15:36 (gruppen, rådet anbefalte det):* forklaringen blir
  «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles
  mer.», bygget i #209 og #211 (se spørsmål 46).

### PRD-sjekken, punkt 3 og 4 (gruppens svar 10.12 kl. 13:15, steg 2)

- **Punkt 3, «Eksempeltall» (FR-411, NFR-08).** Sjekket mot koden på #211 og
  #212: ordet står ikke på hver demoside etter 8.38. Demostripa i
  `_ramme.html` sier `EKSEMPELTALL_MERKE`, «Demoversjon: oppdiktede selskaper
  og kurser.» (`src/app.py` 530, spørsmål 15 og AK16), og ordet står bare som
  merket ved notatene i demoen (`_notat.html` 44). Appen gjør det spørsmål 15
  avgjorde, så PRD-en er rettet, ikke appen: FR-411 (to setninger) og NFR-08
  i `prd.md` sier nå demostripa, med en datert linje i `prd-endringslogg.md`
  med de gamle setningene, i #211 (`a1a15b28`). Linja 09.12 i
  endringsloggen sa at kravtekstene ikke sier ordlyden; FR-411 og NFR-08
  gjorde det. `TestPrdSjekken` i `test_de_smaa_tekstene_8_38.py` prøver
  stripa på åtte demosider, at den ekte versjonen ikke har den, og PRD-en;
  testen for PRD-en feilet mot PRD-en fra før. FR-207 (`prd.md` 907)
  sier også at oppdiktede eks.datoer i demoen er merket «Eksempeltall». Den
  er ikke endret: punktet gjelder FR-411 og NFR-08, og FR-207 er merket «Ikke
  i v1».
- **Punkt 4, webserveren og modellen (NFR-02, NFR-04).** Sjekket på #211 og
  #212: rettingen for S1 er inne (`src/boerslista.py`; `hjelpetekster.py`
  importerer `boerslista_dato` derfra, ikke fra `omsetning.py`), og
  `test_webserveren_importerer_ingen_modell_heller_ikke_under_en_forespoersel`
  i `tests/test_ki_visning.py` ber om `/innstillinger`, som viser hjelpen
  (`hjelp-innstillinger`), og krever at verken `fetch_prices`, `omsetning`
  eller en `ki_`-modul utenom `ki_visning`, `ki_oppsett` og `ki_formene` er
  lastet. Prøvd 10.12 med koden i testen: med `hjelpetekster.py` fra
  `434cad59` (før S1) laster forespørselen mot `/innstillinger`
  `fetch_prices`, `omsetning` og elleve `ki_`-moduler, blant dem `ki_modell`;
  uten forespørselen lastes ingen (`/aksje/EQNR` gir 404 i testbasen). Testen
  har alt forespørselen, så den er ikke endret.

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

## Det som ble gjort

Bygget 09.12 etter gruppens svar kl. 20:50, i fem PR-er og i rekkefølgen
fra svaret, steg 2. Rettingene etter CI og spørsmål 40 og 42 (svaret kl.
22:47) kom samme kveld. Hver PR har main som base, så CI kjører;
diffen til en PR tar med de forrige til de er flettet.

| PR | Del i spesifikasjonen | Gren | AK | Nye tester som feilet før | Lokalt etter |
|---|---|---|---|---|---|
| #208 | 3, merkene i hjelpen | `story-8-38-de-smaa-tekstene` | 24–26 | 27 av 31 | 112 passed |
| #209 | 4, omvisningen | `story-8-38-omvisningen` | 27–30, 40–50 | 53 av 59 (7 hoppet over) | 216 passed med 8.37c |
| #210 | 5, KI-oppsettet | `story-8-38-ki-oppsettet` | 33–38 | alle (`ki_oppsett` fantes ikke) | 23 passed |
| #211 | 1, tekstene | `story-8-38-tekstene` | 5–17, 19–23, 31, 32, 51–57 | 40 av 49 | hele fila |
| #212 | 2, utseendet med «?» | `story-8-38-utseendet` | 1–4, 18, 21 | 17 av 19 | 97 passed med nettlesertesten |

Avvik fra spesifikasjonen, som står i hver PR:

- Mørk ramme følger `boersometer.ramme()` (`ANTALL_SJEKKER - 1`), ikke
  terskelen, i hjelpen og i steg 21 (23). Forslaget i R17 stemte ikke med
  koden.
- AK41: kontrollene i boksen er kopier av elementene på siden (`data-klon`),
  ikke makroer i en ny `_kontroller.html`.
- AK45 og AK46 har en nettlesertest
  (`tests/test_omvisningen_8_38_nettleser.py`). «over» gjør bare at siden
  rulles mindre, så ringen ikke flyttes ned under boksen.
- Steg 26 (28) er tettere enn i spesifikasjonen: setningen om sorteringen står
  i første avsnitt, og gruppene er små linjer, ikke overskrifter. Radene
  under gruppene står uten luft. Ellers dekket boksen ringen rundt det første
  «Utenfor målingen» ved 768 px høyde (R3 i 8.37c) og ved 390 px bredde
  (ECH4).
- AK21: merket «Utenfor målingen» i ruta er bare for skjermleseren.
- U147 (spørsmål 27): teksten med «6 mnd» og dato er overskriften over
  kursgrafen; datoen står i en egen linje.
- Spørsmål 40 og 42 (middels, tillegget kl. 21:10) er bygget i #211 som
  foreslått, etter svaret kl. 22:47, med resten av AK53–AK57.
- README-linjene om «Demoversjon» og «Venter på hentingen etter kl. 22» står i
  #211 (regel 19). «Til faglærer», avsnittet om navnet og linja «Ekte
  kurser» er urørt, fordi #207 har dem.
- Flettecommiten 64d734ea i #212 mangler Co-authored-by-linjene. Den skrives
  ikke om (regel 7).
- Spørsmål 29 (Rettet-linjene i `spec-8-37c-omvisningen.md`) gjøres når 8.38
  føres.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Spørsmål 1 (høy) og 2–7, 9, 11–13, 30, 31 og 33–36 (middels) er svart på av gruppen (regel 25), 09.12 kl. 20:50
- [x] Testene feiler før rettingen, i demoen og i den ekte versjonen
- [ ] AK1–AK57 har hver minst én test, og testene består etter rettingen
- [ ] Avtrykkene i `tests/test_docker.py` er regnet på nytt
- [ ] `ruff check` og `ruff format --check` er grønne
- [ ] Gjennomgangen med fire roller er tatt per PR
- [ ] CI er grønn, og hver PR er flettet låst til head-en

*Ferdig 2026-12-10:* flettet i rekkefølge, hver låst til head-en med CI grønn i alle fire jobbene: #208 i `0d3b9927`, #209 i `f1bb0bce`, #210 i `564e32f1`, #211 i `382bc7de` og #212 i `d5fe8001`. Etter hver squash-fletting ble main flettet inn i neste gren, med samme tre som den testede head-en. Hele kodesettet på #212 (`b02396bb`): 8012 passed, og de 127 som feilet med 0xC0000142 (en underprosess som ikke fikk starte, mens maskinen hadde lite minne), besto ved omkjøring. Spørsmål 29 er ført i `spec-8-37c-omvisningen.md`. Radene står i `docs/kvalitetssikring.md`.
