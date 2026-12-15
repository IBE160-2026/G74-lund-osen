---
title: 'Story 8.49: KI-grunnen på sidene og bunnlinja'
type: 'feature'
created: '2026-12-14'
updated: 2026-12-15T00:47
status: 'in-progress'
route: 'dispatch'
baseline_commit: '21f09d8f'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-14.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-43-tre-nivaaer.md'
  - '{project-root}/_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md'
---

Skrevet 14.12 kl. 01:57 (`date`) på grenen `story-8-49-ki-grunnen-og-bunnlinja`
i worktreen `G74-lund-osen-8-49`, som står på `21f09d8f` (`origin/main`). Basen,
DB-kopiene og `data/` er ikke lest, ingen API-kall er gjort, ingen modell er
kjørt, og den ekte versjonen er ikke startet. pytest kjøres av vinduet når det
er denne storyens tur (8.44 kjører hele settet nå).

## Storyen

Som **bruker som leser KI-teksten** vil jeg at siden sier hvorfor KI-teksten
mangler og hva som skjer med den, med grunnen appen faktisk vet, så jeg ikke
tror at appen er i stykker eller at teksten kommer av seg selv senere samme
dag. Og som **sensor** vil jeg ikke se en statuslinje nederst på hver side som
bare gjentar README-en.

## Grunnlaget

| Kilde | Hva den avgjør |
|---|---|
| Beskjeden kl. 01:50, steg 1 og 2 (`docs/ai-prompts/2026-12-14.md`, delen «Kl. 01:50», og `instruks-0150.txt` i scratchpad, lest ordrett) | Oppdraget, se under |
| Beskjeden kl. 01:47, steg 1, og statusen under den (samme fil) | Grunnene i `ki_lokal.py` 84–94. Årsaken ved prøven venter på gruppen; `ki_lokal.py` og tidsfristen endres ikke her |
| Beskjeden fra vinduet 14.12 (til 8.49) | En rad i `ki_logg` prøves aldri igjen samme dag (triggerne i `0005_ki_logg.sql` 64–87). 8.51 (egen gren) gjør at en modell som ikke laster, gir ingen rader. `ki_lokal.py` og sjekken i `ki_tekst.py` eies av 8.51 og røres ikke |

Steg 1 ordrett: «Når KI-teksten mangler, sier siden hvorfor og hva som skjer,
med grunnen fra appen, i «Børsdagen kort fortalt», på aksjesiden og overalt der
«uten KI-tekst» står. For eksempel: modellen svarte ikke → «KI-teksten kunne
ikke lages: språkmodellen svarte ikke. Den prøves igjen ved neste henting.»;
ingen modell eller nøkkel → hvordan KI slås på (som i dag); teksten ble stoppet
av kontrollen → det; dagen er regnet i ettertid → «i ettertid» som i dag. Bare
grunner appen faktisk vet. Test for hver grunn, i demoen og den ekte versjonen.»

Steg 2 ordrett: «‹Versjon 1 er ferdig.› fjernes fra bunnen av alle sidene, i
demoen og den ekte versjonen. Rett tester som krever linja. Status står bare i
README-en.»

## Det som er slått opp

Linjenumrene gjelder `21f09d8f`.

### Hvor grunnen kommer fra

- **`src/ki_lokal.py` 84–97** (`OllamaModell.lag_tekst`): `requests.Timeout` →
  «tidsavbrudd etter 180 s» (`TIDSFRIST = 180`, linje 29);
  `requests.ConnectionError` → «Ollama svarer ikke (kjører den?)»; annen
  `RequestException` → navnet på feilen (`type(feil).__name__`); HTTP 404 →
  «modellen er ikke hentet (ollama pull gemma4:e4b)»; annen status enn 200 →
  «Ollama svarte HTTP ‹kode›». Alle er `ModellFeilet`. Et svar uten tekst →
  `SvaretFeilet("svaret fra Ollama hadde ingen tekst")`.
- **`src/ki_sky.py` 67–96** (Gemini, Anthropic, OpenAI): «tidsavbrudd etter
  ‹s› s», «‹navn› svarer ikke», navnet på feilen, «‹navn› svarte HTTP ‹kode›»,
  «svaret fra ‹navn› kunne ikke leses» (`ModellFeilet`); «svaret fra ‹navn›
  hadde ingen tekst» og «… hadde tegn som ikke kan lagres» (`SvaretFeilet`).
  Adapterne: «svaret fra ‹navn› ble kortet av» og «‹navn› avslo»
  (`SvaretFeilet`), «‹navn› ga ingen ferdig tekst» (`ModellFeilet`)
  (`ki_gemini.py` 79–81, `ki_anthropic.py` 72–74, `ki_openai.py` 75–80).
- **`src/ki_modell.py` 85–167**: grunnen i raden er «modellen feilet: ‹grunnen›»
  (`_grunn`, kortet til 200 tegn, noe som ligner en nøkkel er fjernet). Egne
  grunner: «tom tekst», «svaret var ikke et Modellsvar», «ugyldige verdier i
  svaret». En tekst kontrollen stoppet, har teksten og grunnene fra
  `ki_kontroll.kontroller` («1: …», «3: «Kjøp»» osv.), `besto=False`.
- **`src/ki_tekst.py` 306–321** og **`src/ki_dagen.py` 484–489**: «modellen
  feilet: ikke kalt, fordi den feilet for ‹X› i samme kjøring». ‹X› er ett
  symbol når feilen gjaldt tjenesten (`feilet_for = aksje.symbol`, 490), og tre
  symboler «A, B og C» når tre svar på rad var uten tekst (`GRENSE_PAA_RAD = 3`,
  129 og 494–496).
- **Ingen rad skrives** når sjekken før første kall sier nei (`ki_tekst.py`
  441–476: Ollama svarer ikke, modellen er ikke hentet, nøkkelen mangler), når
  KI er av (`velg_modell` gir `None`, 155–192), og for en rad i ettertid (427–429).
- **`src/kilogg.py`**: `KIRad.modellen_feilet` er `tekst is None` (244–249).
  `KILogg.skriv` gir `False` når raden for emnet finnes (263–271).
- **`src/migrasjoner/0005_ki_logg.sql` 64–87**: en ny INSERT for samme emne
  ignoreres (`ki_logg_erstattes_ikke`), UPDATE og DELETE avvises.
- **`src/ki_visning.py`**: tilstandene og `GRUNNER` (78–100), `bygg_ki_visning`
  (135–154), `DAGEN_UTEN` (221) og `bygg_dagsvisning` (260–277), som gir en
  tom `Dagsvisning()` for hver grunn: ingen rad, ingen tekst, ikke bestått,
  grunnlaget stemmer ikke, vakten.
- **`src/app.py`**: `_ki_visning` (2720–2759) legger på `INGEN_I_DEMOEN`,
  `INGEN_MODELL`, `MODELLEN_ER_KLAR` og `MODELLEN_ER_KLAR_SENERE` for en dag
  uten rad. `_boersdagen` (2762–2837) gir `DAGEN_UTEN` i fem tilfeller (2801,
  2810, 2834, 2837), `DAGEN_UTEN_MODELL` med lenken (2816) og de to «klar».
- **Malene**: `aksje.html` 489–510 (`ettertid`-setningen, `ki.grunn`, lenken
  «Slik slår du den på» for `ingen_modell`), `index.html` 502
  (`boersdagen.uten`, lenken for `boersdagen.lenke`).
- **«uten KI-tekst» ellers**: `DAGEN_AV` og `PERIODEN_UTEN` (ki_visning.py
  231–232) er grunner i seg selv. Utskriften fra hentingen (`fetch_prices.py`)
  er ikke en side. Ingen annen side viser KI-teksten.

### Om «Den prøves igjen ved neste henting» er sant

**Nei, ikke for dagen som har en rad.** Når modellen har feilet og raden er
skrevet, kalles ikke modellen igjen for den dagen: `lag_ki_tekster` hopper over
en aksje med rad (`ki_tekst.py` 430–432), teksten om dagen står fra før
(`_grunnlaget_for_dagen`, 289–290), og basen ignorerer en ny rad
(`0005_ki_logg.sql` 64–74). Det gjelder også hentingene samme kveld
(kveldsjobben går 22:15, 22:45, 23:15 og 23:45, `docs/hjelp.md` 278). Og en
rad for en eldre dag kan aldri skrives (AD-7, `IkkeInnevaerendeBoersdag`).

Det som er sant: teksten lages ikke på nytt for den dagen, og neste henting
for **neste børsdag** kaller modellen igjen (`lag_ki_tekster` gjelder `dato`,
inneværende børsdag, 396–398 og 425–433). Det står i de nye tekstene. Gruppens
ordlyd står under «Til gruppen».

Når sjekken sier nei, skrives ingen rad, og samme kommando kan kjøres igjen
samme kveld (`ki_tekst.py` 461–476). Da viser siden tilstandene for en dag uten
rad, som i dag. Etter 8.51 gjelder det også en modell som ikke laster.

## Tabellen over grunnene

«Uendret» betyr at teksten står som i dag. A, B og K er de nye tekstene under
tabellen.

| Grunn i appen | Hvor den står | Tilstand | Aksjesiden i dag | «Børsdagen kort fortalt» i dag | Ny tekst |
|---|---|---|---|---|---|
| Tidsavbrudd («tidsavbrudd etter … s») | rad, `modellen feilet: …` | ny `modellen_svarte_ikke` | «Ingen KI-tekst for denne dagen: modellen ga ingen tekst da hentingen gikk.» | «Dagen er uten KI-tekst.» | A begge steder |
| Ollama eller tjenesten svarer ikke | rad | `modellen_svarte_ikke` | som over | som over | A |
| HTTP-kode fra Ollama eller tjenesten (også 401, 429, 500) | rad | `modellen_svarte_ikke` | som over | som over | A |
| Modellen er ikke hentet (404 i kallet, etter at sjekken besto) | rad | `modellen_svarte_ikke` | som over | som over | A |
| Navnet på en feil fra `requests` | rad | `modellen_svarte_ikke` | som over | som over | A |
| Ikke kalt, fordi modellen feilet for én aksje samme kjøring | rad | `modellen_svarte_ikke` | som over | som over | A |
| Ikke kalt, etter tre svar uten tekst på rad | rad | `modellen_feilet` | som over | som over | B |
| Tom tekst, svar uten tekst, kortet av, avslag, tegn som ikke kan lagres | rad | `modellen_feilet` | som over | som over | B |
| «ga ingen ferdig tekst», «kunne ikke leses», «ikke et Modellsvar», «ugyldige verdier» | rad | `modellen_feilet` | som over | som over | B |
| «modellen feilet» uten mer, eller en grunn appen ikke kjenner | rad | `modellen_feilet` | som over | som over | B |
| Kontrollen stoppet teksten (FR-603) | rad, `besto=False` med tekst | `besto_ikke` | «Ingen KI-tekst for denne dagen: teksten sa mer enn regelen, og ble ikke vist.» | «Dagen er uten KI-tekst.» | K begge steder |
| Vakten på siden (NFR-06) | rad besto, ord fra den korte lista | `stoppet_av_vakten` | «Ingen KI-tekst for denne dagen: teksten ble stoppet, fordi den kunne leses som et råd.» | «Dagen er uten KI-tekst.» | V begge steder |
| Grunnlaget stemmer ikke med det siden viser | rad besto | `stemmer_ikke` / dagen | «… vurderingen er skrevet på nytt etter at teksten ble laget.» | «Dagen er uten KI-tekst.» | S på aksjesiden, D på forsiden |
| Ingen rad, siste dag, ekte versjon, ingen modell | ingen rad, ikke `ki-modell-klar` | `ingen_modell` | «… Den lages når kursene hentes, på en maskin med en språkmodell.» + «Slik slår du den på» | samme med «Dagen er uten KI-tekst.» + lenken | uendret («som i dag») |
| Ingen rad, modellen klar | `ki-modell-klar` | `modellen_er_klar`, `…_senere` | «… teksten kommer ved neste henting.» / «… lages fra neste henting etter kl. 22, ikke for denne dagen.» | det samme | uendret |
| Ingen rad, eldre dag eller KI av | ingen rad | `ingen_rad` | «… KI var slått av, eller modellen svarte ikke da hentingen gikk.» | «Dagen er uten KI-tekst.» | uendret: appen vet ikke hvilken |
| Ingen rad for aksjen, andre har | ingen rad | `ingen_for_aksjen` | «… teksten ble ikke laget i hentingen.» | – | uendret |
| Demoen, en dag før siste | ingen rad | `ingen_i_demoen` | «… demoen har KI-tekst bare for siste børsdag.» | «Dagen er uten KI-tekst.» | uendret |
| I ettertid (story 2.17) | vurderingen | – | ettertid-setningen i `aksje.html` 490 | «Dagen er uten KI-tekst.» | uendret («som i dag») |
| KI av med bryteren, en periode | kapselen, valget | – | ingen melding | `DAGEN_AV`, `PERIODEN_UTEN` | uendret |
| Loggen kunne ikke leses | unntak | `ukjent` | «Ingen KI-tekst for denne dagen.» | «Dagen er uten KI-tekst.» | uendret: appen vet ikke |

**De nye tekstene** (ordrett også under «Til gruppen»). *Rettet 14.12 etter
gruppens svar kl. 02:05, steg 2:* A er gruppens ordlyd, og de andre er i samme
form, også vakten og en vurdering skrevet på nytt på aksjesiden, som før var
«uendret» i tabellen. Utkastet kl. 01:57 hadde «Den lages ikke på nytt for
denne dagen. Språkmodellen prøves igjen når kursene for neste børsdag hentes.»
i stedet for «for denne dagen» og den siste setningen.

- **A:** «KI-teksten kunne ikke lages for denne dagen: språkmodellen svarte ikke. Neste børsdag får KI-tekst som vanlig.»
- **B:** «KI-teksten kunne ikke lages for denne dagen: språkmodellen ga ingen tekst. Neste børsdag får KI-tekst som vanlig.»
- **K:** «KI-teksten for denne dagen ble stoppet av kontrollen og vises ikke. Neste børsdag får KI-tekst som vanlig.»
- **V** (vakten, begge stedene): «KI-teksten for denne dagen vises ikke: den kunne leses som et råd. Neste børsdag får KI-tekst som vanlig.»
- **S** (aksjesiden, vurderingen skrevet på nytt): «KI-teksten for denne dagen vises ikke: vurderingen er skrevet på nytt etter at teksten ble laget. Neste børsdag får KI-tekst som vanlig.»
- **D** (forsiden, grunnlaget stemmer ikke): «KI-teksten for denne dagen vises ikke: det modellen fikk, er ikke det samme som siden viser nå. Neste børsdag får KI-tekst som vanlig.»

Ingen tekst har tall, kurser eller grunnen fra raden (regel 16 og 21). Grunnen i
raden står fortsatt bare i loggen.

**Hvordan siden skiller A fra B.** Raden har bare grunnen som tekst, ikke
slaget fra 10.15. `ki_visning.svarte_ikke(grunn)` leser grunnene over, som
koden vår skriver. En grunn den ikke kjenner, blir B, som sier det minste
(«ga ingen tekst», det 10.15 valgte for alle). Testene lager grunnene med de
ekte adapterne og en falsk hentefunksjon, så en endret grunn gir en rød test.
`ki_visning.py` importerer fortsatt verken `ki_modell` eller `ki_lokal` (AD-10).

**Det ene skjevhetspunktet:** når første feil var av slaget «tjenesten», men
svaret kom («ga ingen ferdig tekst», «kunne ikke leses», «ikke et Modellsvar»,
«ugyldige verdier»), viser den aksjen B og resten A («ikke kalt» med ett
symbol). Det er sjeldent, og begge er sanne for aksjen de står ved.

## Akseptkriteriene

**Steg 1**

- **AK1 Modellen svarte ikke.** For hver grunn i A-radene i tabellen viser
  aksjesiden og «Børsdagen kort fortalt» A, i den ekte versjonen (testbase under
  `tmp_path`) og i demoen (demobase med en endret rad). Ikke grunnen fra raden,
  ikke B.
- **AK2 Modellen ga ingen tekst.** For hver grunn i B-radene viser begge
  stedene B, ikke «svarte ikke».
- **AK3 Kontrollen stoppet teksten.** En rad med `besto=False` og tekst gir K
  på begge stedene, i begge versjonene, og aldri modellens tekst.
- **AK4 Forsiden sier grunnen.** Vakten gir aksjesidens tekst, og et grunnlag
  som ikke stemmer, gir D.
- **AK5 Som i dag.** Ingen modell (med lenken), modellen klar, ingen rad, ingen
  rad for aksjen, demoen før siste dag, i ettertid, KI av og en periode gir
  tekstene de har i dag. Testene for dem står uendret.
- **AK6 Ikke i hentingen.** `ki_lokal.py`, `ki_tekst.py`, `ki_modell.py`,
  `ki_dagen.py`, `ki_sky.py`, adapterne og `src/migrasjoner/` er ikke i diffen
  (8.51 eier `ki_lokal.py` og sjekken).

**Steg 2**

- **AK7 Bunnlinja er borte.** «Versjon 1 er ferdig.» står ikke på noen side, i
  demoen eller den ekte versjonen, heller ikke på feilsiden. `UNDER_ARBEID` og
  `UNDER_ARBEID_TEKST` er tatt bort fra `app.py`, `<p class="under-arbeid">` fra
  `_ramme.html`, og regelen `footer.bunnlinje p` fra `stil.css`. `<footer
  class="bunnlinje">` står igjen tom, så luften under siden er som før.
- **AK8 README-en står.** «Versjon 1 er ferdig: … punkter …» i README-en og
  testene for den (`test_readme_runden_9_32.py`, `test_vis_meg_rundt_8_26.py`
  1684, `test_docker.py` 4319 og 4562) røres ikke.

## Testene

Ny fil `tests/test_ki_grunnen_8_49.py`, hver test med en docstring som begynner
«Ville feilet hvis …». Testbase under `tmp_path` (regel 22), ingen nettkall
(AD-8), ingen modell.

| AK | Test |
|---|---|
| 1, 2 | `svarte_ikke` og `bygg_ki_visning` for hver grunn, laget av `OllamaModell` med en falsk `hent` (Timeout, ConnectionError, TooManyRedirects, 404, 500, 200 uten tekst), av `ki_sky.kall`/`tekst_fra` og adapterne (avslo, kortet av, ingen ferdig tekst), av `lag_ki_rad_med_slag` (tom tekst, ikke Modellsvar) og av `_rad_uten_kall`/`dagsrad_uten_kall` (ett og tre symboler) |
| 1–3 | aksjesiden i den ekte versjonen for hver grunn: teksten, ikke grunnen fra raden |
| 1–4 | forsiden i den ekte versjonen: A, B, K, vakten og D |
| 1–3 | aksjesiden og forsiden i demoen, med `demo.les_radene` og `demo.les_dagsraden` byttet ut |
| 5 | ingen ny lenke for A/B/K, og `DAGEN_UTEN_MODELL` står ikke ved en rad |
| 6 | filene i AK6 er uendret mot `origin/main` (git diff) |
| 7 | ingen «Versjon 1 er ferdig» og ingen `under-arbeid` på oversikten, aksjesiden, Min liste, «Følg en aksje», Innstillinger og feilsiden, i begge versjonene; `app` har ikke `UNDER_ARBEID_TEKST` |

### Eldre tester som må endres (de krevde det gamle)

Talt med søk på `21f09d8f`:

- `tests/test_tomt_svar_10_15.py` 612–664: `SETNINGEN` blir B, og
  parametriseringen deles: tomt svar og avslag gir B, «ikke kalt» (ett symbol)
  og tidsavbrudd gir A. Kravet at grunnen fra raden ikke står, står for alle.
- `tests/test_ki_visning.py` 262–263: «modellen ga ingen tekst da hentingen
  gikk» → B, «teksten sa mer enn regelen» → K.
- `tests/test_demo_ki.py` 376: «teksten sa mer enn regelen» → K.
- `tests/test_ki_dagen.py` 543–553: et grunnlag som ikke stemmer, gir D, og en
  tekst som ikke besto, gir K; begge sjekker fortsatt at teksten ikke står.
- `tests/test_app.py` 1701–1727: de to testene for linja blir én test for at
  den er borte på begge sidene.
- `tests/test_demo.py` 552 og 633: `UNDER_ARBEID_TEKST in html` blir at «Versjon
  1 er ferdig» ikke står.
- `tests/test_docker.py` 2795–2798: avtrykket tar ikke lenger med linja.
- `tests/test_utseende.py` 458 står: `<footer class="bunnlinje">` er der fortsatt.

## Avtrykkene

`ki_visning.py`, `app.py` og `aksje.html` står i `FILENE_BAK_AKSJESIDEN`,
`index.html` og `_*.html` i `MALENE_BAK_BILDET`, og `stil.css` i alle. Steg 1
endrer `AVTRYKK_BAK_AKSJESIDEN` og bildene med de filene. Steg 2 endrer alle,
også fordi `_avtrykk_bak_bildet` ikke lenger tar med linja. Avtrykkene regnes ut
på nytt i samme commit, med en kommentarlinje «Story 8.49, …: regnet ut på nytt
14.12, uten nye bilder. Var …» som før. **Bildene tas ikke på nytt her** (ingen
side startes): bildene som viser bunnen av siden, viser linja til bilderunden.
`AVTRYKK` i `test_ki_dagen.py` og `test_ki_modell.py` er uendret (AK6).

## Dokumentene

- **`prd.md`** (levende): FR-601 sier grunnene og at teksten ikke lages på nytt
  for dagen, FR-603 at siden sier at kontrollen stoppet teksten, FR-607 at
  forsiden sier grunnen. **`prd-endringslogg.md`:** datert linje under
  «Endringer etter 12.11».
- **`docs/hjelp.md`** (levende): 206 og 306 sier grunnene.
- **`docs/skjermene.md`** 380 (10.15) og **`docs/innlevering.md`** §5 (327–331):
  en datert linje om 8.49.
- **`EXPERIENCE.md`** 68 (bunnlinja): en datert linje.
- **`epics.md`** og **`sprint-status.yaml`**: 8.49 føres nå.
- **`docs/kvalitetssikring.md`**: radene når storyen er done.

## Til gruppen

1. **«Den prøves igjen ved neste henting» stemmer ikke** for en dag som har
   fått en rad om at modellen feilet (se «Om … er sant»). Ordlyden kl. 01:50:
   «KI-teksten kunne ikke lages: språkmodellen svarte ikke. Den prøves igjen ved
   neste henting.» *Svart kl. 02:05, steg 2:* gruppens ordlyd er bygget ordrett:
   «KI-teksten kunne ikke lages for denne dagen: språkmodellen svarte ikke.
   Neste børsdag får KI-tekst som vanlig.»
2. **Ordlydene for de andre grunnene**, i samme form (svaret kl. 02:05),
   bygget som foreslått (stående regel 08.12 kl. 21:43), til morgenmeldingen:
   - Språkmodellen ga ingen tekst (tomt svar, avslag, kortet av, ugyldig svar):
     «KI-teksten kunne ikke lages for denne dagen: språkmodellen ga ingen
     tekst. Neste børsdag får KI-tekst som vanlig.»
   - Kontrollen stoppet teksten: «KI-teksten for denne dagen ble stoppet av
     kontrollen og vises ikke. Neste børsdag får KI-tekst som vanlig.»
   - Vakten stoppet teksten (aksjesiden og forsiden): «KI-teksten for denne
     dagen vises ikke: den kunne leses som et råd. Neste børsdag får KI-tekst
     som vanlig.»
   - Vurderingen er skrevet på nytt (aksjesiden): «KI-teksten for denne dagen
     vises ikke: vurderingen er skrevet på nytt etter at teksten ble laget.
     Neste børsdag får KI-tekst som vanlig.»
   - Grunnlaget stemmer ikke med siden (forsiden): «KI-teksten for denne dagen
     vises ikke: det modellen fikk, er ikke det samme som siden viser nå. Neste
     børsdag får KI-tekst som vanlig.»
   - Uendret: ingen modell (med «Slik slår du den på»), modellen klar, ingen
     rad, ingen rad for aksjen, demoen før siste dag, i ettertid, KI av og en
     periode.
   «Som vanlig» forutsetter at modellen svarer og KI ikke er slått av neste
   børsdag; siden vet ikke det på forhånd.
3. **A og B er to tekster, ikke én.** Svaret 30.11 kl. 20:34–20:40 (10.15) tok
   bort «modellen svarte ikke» fordi en rad uten tekst også kan være et tomt
   svar eller et avslag. Derfor sier siden A bare når grunnen viser at modellen
   ikke svarte, og ellers B. Vil gruppen ha én tekst, er B den som er sann for
   alle.
4. **HTTP-kode og «ikke hentet» er A.** En avvist nøkkel (401) eller en full
   kvote (429) hos en tjeneste gir også «språkmodellen svarte ikke». Ønsker
   gruppen en egen tekst for nøkkelen, er det en ny grunn.
5. **Lav:** bildene som viser bunnen av siden, viser «Versjon 1 er ferdig.» til
   bilderunden.

## Det som ble gjort

*14.12 kl. 02:07 (`date`).* Gruppens svar kl. 02:08: én agent om gangen, så
arbeidet stopper etter steg 1. pytest er ikke kjørt.

- **Steg 1 er bygget:** `ki_visning.py` (tilstanden `modellen_svarte_ikke`,
  `svarte_ikke()`, tekstene over, `Dagsvisning.uten`), `app.py` (forsiden viser
  `uten`), PRD-en (FR-601, FR-603, FR-607) med linja i endringsloggen,
  `docs/hjelp.md` og en Rettet-linje i `docs/skjermene.md`.
  `AVTRYKK_BAK_AKSJESIDEN` og 16 av 18 i `AVTRYKK_BAK_DE_NYE_BILDENE` er regnet
  ut på nytt, uten nye bilder. `ki_lokal.py`, `ki_tekst.py`, `ki_modell.py`,
  `ki_dagen.py`, adapterne og `src/migrasjoner/` er ikke endret.
- **Klassifiseringen er prøvd** med et skript i scratchpad (ikke pytest): de
  ni grunnene fra adapterne der modellen ikke svarte, og «ikke kalt» med ett
  symbol, gir A; de seks andre fra adapterne, «tom tekst», «modellen feilet» og
  «ikke kalt» med tre symboler gir B.
- **Steg 2 (bunnlinja) er ikke startet.** Det som gjenstår, står under
  «Akseptkriteriene» (AK7, AK8), «Eldre tester som må endres» og «Dokumentene».

*14.12 kl. 17:08 (`date`), vinduet, under installasjonstesten av 8.47 (ingen pytest).*

- **Main er flettet inn** (`4d17a46d`). Konfliktene i dokumentene er løst ved å beholde begge sidene. I `tests/test_docker.py` er mains versjon tatt, og avtrykkene regnes ut på nytt når pytest kan kjøres.
- **Gruppens svar kl. 02:25, steg 1:**
  - A og B er én tekst, B: «KI-teksten kunne ikke lages for denne dagen: språkmodellen ga ingen tekst. Neste børsdag får KI-tekst som vanlig.»
  - `MODELLEN_SVARTE_IKKE`, `svarte_ikke()` og `UTEN_SVARTE_IKKE` er tatt bort.
  - `tjenestens_grunn()` gir `NOEKKELEN_AVVIST` for 401 og 403 og `KVOTEN_BRUKT_OPP` for 429 fra en KI-tjeneste («<tjeneste> svarte HTTP <kode>» fra `ki_sky.kall`). Alt annet er `MODELLEN_FEILET`, også en kode fra Ollama, som har verken nøkkel eller kvote.
  - Tekstene er ordrett fra svaret: «KI-teksten kunne ikke lages for denne dagen: KI-tjenesten avviste nøkkelen. Sjekk nøkkelen i .env.» og «KI-teksten kunne ikke lages for denne dagen: kvoten hos KI-tjenesten er brukt opp.» Nøkkelen skrives aldri ut, og en test sjekker det.
  - Kontrollen og vakten står som foreslått.
  - Tabellen og «Til gruppen» over viser utkastet før svaret. A-radene i tabellen gir nå B.
- **Gruppens svar kl. 10:50:** endringene i FR-601, FR-603 og FR-607 er godtatt. FR-601 i `prd.md` følger svaret kl. 02:25, med en datert linje i `prd-endringslogg.md`. `docs/hjelp.md` 306 og Rettet-linja i `docs/skjermene.md` er rettet.
- **Testene:** `tests/test_ki_grunnen_8_49.py` og `tests/test_tomt_svar_10_15.py` følger svaret, og de er ikke kjørt. Hver test skal kjøres rød mot koden før denne commiten, så grønn, når gruppen sier at testen er ferdig.
- **Steg 2 (bunnlinja)** gjenstår.

*Lagt til 2026-12-15 (gruppens svar kl. 00:46, rådet anbefalte det):* Gjennomgangen og mutasjonsprøven for 8.49 er ikke ført med tall; storyen er flettet etter grønn CI og gruppens godkjenning. Flettet i `20fd2aef` (#227) 14.12 kl. 22:20, med CI grønn i alle fire jobbene.
