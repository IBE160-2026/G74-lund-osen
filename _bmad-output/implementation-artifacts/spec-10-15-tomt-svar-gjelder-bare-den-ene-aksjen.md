---
title: 'Story 10.15: et tomt svar eller et avslag stopper bare KI-teksten for den ene aksjen'
type: 'code'
created: '2026-11-30'
status: 'done'
route: 'dispatch'
baseline_commit: '90c9d3d9'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-10-2b-teksten-i-hentekommandoen.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-10-7b-noekkel-som-mangler-gir-ingen-rader.md'
---

Skrevet 30.11 etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`,
steg 5, og gruppens svar 24.11 kl. 21:47 på spørsmål 4 i
`kodegjennomgang-v1.md` og 26.11 kl. 22:22 (storyene flettes før brukertest
2). Rådet anbefalte det. Worktreen er `G74-lund-osen-10-15`, på grenen
`10-15-tomt-svar-gjelder-bare-den-ene-aksjen`, fra main (`90c9d3d9`).

## Storyen

Som **bruker** vil jeg at de andre aksjene og børsdagen får KI-teksten sin
selv om modellen gir et tomt svar eller avslår for én aksje, så én tekst som
mangler, ikke tar hele kvelden.

**Oppfyller:** G11 i kodegjennomgangen av v1 (D-ECH1 og D-ECH2, svaret 24.11
kl. 21:47) · **Begrenses av:** FR-604, NFR-04, AD-7, regel 3, 6, 16, 19, 20,
22 og 23; ingen migrasjon

**Avhenger av:** 10.2, 10.6, 10.7. **Én økt:** ja.

Svaret 24.11 kl. 21:47 på spørsmål 4 var «som foreslått», og forslaget var:
behold det for tidsfrist og nettfeil, og la et tomt svar eller et avslag
gjelde bare den ene aksjen. Storyen i `epics.md` sier at planen avgjør hva en
feil nøkkel regnes som.

## Det som er slått opp

- **Ett unntak, uten slag.** `ModellFeilet` i `src/ki_modell.py` er én
  klasse uten felter. Hver adapter reiser den med en kort tekst.
  `lag_ki_rad` fanger den og gir en rad uten tekst, med grunnen fra `_grunn`.
  Et svar som ikke er et `Modellsvar`, en tekst som er tom etter `strip`, og
  verdier `KIRad` ikke godtar, gir også en rad uten tekst.
- **Hentingen skiller dem ikke.** `lag_ki_tekster` i `src/ki_tekst.py` ser
  bare på `rad.modellen_feilet`, som er `tekst is None` (`src/kilogg.py`).
  Første rad uten tekst setter `feilet_for` til symbolet. Etter det lages
  hver rad av `_rad_uten_kall`, med grunnen «modellen feilet: ikke kalt,
  fordi den feilet for … i samme kjøring», og teksten om dagen av
  `dagsrad_uten_kall` i `src/ki_dagen.py`, med samme grunn. Modellen kalles
  ikke igjen.
- **Hvorfor.** `spec-10-2b`, BH3 (høy): henger Ollama, venter hver aksje på
  tidsfristen, opptil om lag 50 minutter. Rettingen der var at modellen ikke
  kalles for resten etter første feil. `spec-10-7b`: sjekken før første kall
  ser bare på nøkkelen og gjør ingen kall, og et feilsvar etter kallet, for
  eksempel HTTP 401, gir fortsatt en rad med grunnen (svaret 22.10
  kl. 14:38). ECH5 der, en nøkkel i riktig form som tjenesten avviser, ble
  avvist med samme grunn.
- **Raden.** `tekst` er tom, `besto` er usann, og `grunn` begynner med
  «modellen feilet». Tabellen har ingen kolonne for hva slags feil det var.
- **Utskriften** teller: «… og modellen feilet for N.», og «Teksten om
  dagen: modellen feilet.» Grunnen står ikke i utskriften.
- **Siden.** `bygg_ki_visning` i `src/ki_visning.py` gir tilstanden
  `modellen_feilet` for hver rad uten tekst, med setningen «Ingen KI-tekst
  for denne dagen: modellen svarte ikke da hentingen gikk.» Den leser ikke
  grunnen.
- **Nøkkel og adresse.** `_grunn` slår sammen mellomrom, bytter det som står
  etter `key`, `token`, `nøkkel`, `secret` eller `passord` med `***`, og
  korter grunnen til 200 tegn. Adapterne lager grunnene av faste tekster
  med navnet på tjenesten, statusen, tidsfristen eller typen på feilen.
  `ki_sky.kall` reiser `ModellFeilet` utenfor `except`-blokken, så feilen fra
  `requests` ikke henger ved den, og `ki_lokal.py` sier at grunnen er uten
  adressen.
- **Dokumentene.** `docs/installasjon.md` sier to steder at modellen ikke
  kalles for resten av aksjene etter en feil («Den lokale modellen» og «Egen
  nøkkel til Gemini, Anthropic eller OpenAI»), og `docs/hjelp.md` sier det
  for tjenestene med egen nøkkel. README-en sier det ikke.
- **Avtrykkene.** `src/ki_tekst.py`, `docs/hjelp.md` og
  `docs/installasjon.md` står i fillistene i `tests/test_docker.py`.
  `src/ki_modell.py`, `src/ki_lokal.py`, `src/ki_sky.py` og de tre
  tjenestene står der ikke.

  *Rettet 2026-11-30:* punktet over var feil. De tre filene er nevnt i
  `tests/test_docker.py`, men i andre tester
  (`test_meldingene_og_kommentarene_viser_til_installasjonen` og
  dokumenttestene), ikke i fillistene bak avtrykkene (`FILENE_BAK_…`). Ingen
  fil storyen endrer, står bak et bilde. Se «Resultatet».

Grunnene, slik koden reiser dem i dag, og slaget hver får:

| Hvor | Grunnen | Når | Slag |
|---|---|---|---|
| `ki_lokal.py` | «tidsavbrudd etter … s» | `requests.Timeout` | tjenesten |
| `ki_lokal.py` | «Ollama svarer ikke (kjører den?)» | `requests.ConnectionError` | tjenesten |
| `ki_lokal.py` | navnet på typen | en annen `RequestException` | tjenesten |
| `ki_lokal.py` | «modellen er ikke hentet (ollama pull …)» | HTTP 404 | tjenesten |
| `ki_lokal.py` | «Ollama svarte HTTP …» | en annen status enn 200 | tjenesten |
| `ki_lokal.py` | «svaret fra Ollama hadde ingen tekst» | svaret er ikke et objekt, eller `response` er ikke en tekst | svaret |
| `ki_sky.py`, `sjekk_noekkel` | «… mangler», «… har tegn som ikke kan sendes» | nøkkelen mangler eller kan ikke sendes, når adapteren kalles uten sjekken | tjenesten |
| `ki_sky.py`, `kall` | «tidsavbrudd etter … s» | `requests.Timeout` | tjenesten |
| `ki_sky.py`, `kall` | «… svarer ikke» | `requests.ConnectionError` | tjenesten |
| `ki_sky.py`, `kall` | navnet på typen | en annen `RequestException`, eller `UnicodeError` | tjenesten |
| `ki_sky.py`, `kall` | «… svarte HTTP …» | hver status utenom 200, også 401, 403, 404, 429 og 5xx | tjenesten |
| `ki_sky.py`, `kall` | «svaret fra … kunne ikke leses» | 200, men ikke et JSON-objekt | tjenesten |
| `ki_sky.py`, `tekst_fra` | «svaret fra … hadde ingen tekst» | ingen tekstdeler | svaret |
| `ki_sky.py`, `tekst_fra` | «svaret fra … hadde tegn som ikke kan lagres» | teksten kan ikke skrives som UTF-8 | svaret |
| `ki_anthropic.py` | «Anthropic avslo» | `stop_reason` er `refusal` | svaret |
| `ki_anthropic.py` | «svaret fra Anthropic ble kortet av» | `stop_reason` er `max_tokens` | svaret |
| `ki_openai.py` | «OpenAI avslo» | en del med type `refusal` | svaret |
| `ki_openai.py`, `ki_gemini.py` | «svaret fra … ble kortet av» | `status` er `incomplete` | svaret |
| `ki_openai.py`, `ki_gemini.py` | «… ga ingen ferdig tekst» | en annen `status` enn `completed`, for eksempel `failed` | tjenesten |
| `ki_modell.py`, `lag_ki_rad` | «svaret var ikke et Modellsvar» | adapteren ga noe annet | tjenesten |
| `ki_modell.py`, `lag_ki_rad` | «tom tekst» | teksten er tom, eller bare mellomrom | svaret |
| `ki_modell.py`, `lag_ki_rad` | «ugyldige verdier i svaret» | `KIRad` godtar ikke verdiene fra adapteren | tjenesten |

`ki_gemini.py` har ingen egen grunn for et avslag. Hvordan Gemini melder en
sikkerhetsstopp i Interactions API, er ikke slått opp i denne økta, og
`spec-10-7` siterer bare statusene `completed`, `failed` og `incomplete`.
Det står som spørsmål 4.

## Det som gjøres

1. **Slaget står på unntaket.** `SvaretFeilet` er en underklasse av
   `ModellFeilet` i `src/ki_modell.py`. `ModellFeilet` selv betyr som før at
   feilen gjelder tjenesten og vil gjenta seg for neste aksje. `SvaretFeilet`
   betyr at feilen gjelder dette ene svaret. Hentingen leser typen, aldri
   teksten i grunnen. En adapter som ikke kjenner den nye klassen, og hver
   falsk modell i testene som reiser `ModellFeilet`, stopper resten som nå.
2. **Adapterne** reiser `SvaretFeilet` for radene merket «svaret» i
   tabellen. Tekstene i grunnene endres ikke.
3. **`lag_ki_rad_med_slag`** i `src/ki_modell.py` gir raden og slaget:
   `None` når det kom en tekst, `TJENESTEN` eller `SVARET`. `lag_ki_rad` gir
   raden som før, så `demo_ki.py` og testene som bruker den, ikke endres.
   *Rettet 30.11 (gjennomgangen, AA3):* `demo_ki.py` bruker ikke `lag_ki_rad`.
   Den kaller `lag_ki_tekster`, så demoen har fått den nye oppførselen: et tomt
   svar stopper ikke resten før grensen. Kjøringen kastes likevel, og fila
   skrives ikke, som før.
   Raden og tabellen i basen er som før, uten ny kolonne og uten migrasjon.
4. **Hentingen.** `lag_ki_tekster` stopper resten bare når slaget er
   `TJENESTEN`. Er det `SVARET`, skrives raden med grunnen, og neste aksje og
   teksten om dagen lages som vanlig.
5. **Grensen.** Gir modellen tre svar på rad uten tekst av slaget `SVARET`,
   kalles den ikke for resten av aksjene eller for dagen. De får raden «ikke
   kalt», som nevner de tre aksjene. Et svar med tekst, også en tekst
   kontrollen stopper, nullstiller tellingen. Uten grensen ville en modell
   som gir et tomt svar hver gang, blitt kalt én gang per aksje. Tallet tre
   er et forslag, og står som spørsmål 1.
6. **En avvist nøkkel** (HTTP 401 eller 403) er av slaget tjenesten og
   stopper resten, som nå. Grunnen: nøkkelen er den samme for hver aksje, så
   neste kall får samme svar, og det er ingenting å vinne på flere kall.
   Det samme gjelder 404, 429 og 5xx. At radene da står, så dagen blir uten
   tekst selv om nøkkelen rettes samme kveld, er svaret 22.10 kl. 14:38
   (`spec-10-7b`) og endres ikke her. Det står som spørsmål 2.
7. **Et svar som ble kortet av,** og en tekst med tegn som ikke kan lagres,
   regnes som slaget svaret. Svaret 24.11 nevner bare et tomt svar og et
   avslag. Grunnen til valget: begge gjelder teksten i dette ene svaret, og
   neste aksje har en annen prompt. Grensen i punkt 5 gjelder dem også. Det
   står som spørsmål 3.
8. **Utskriften.** Linja til slutt er som før. Når det har skjedd, kommer en
   setning til om hvor mange av feilene som gjaldt bare det ene svaret, og
   en om at modellen ikke ble kalt for resten etter tre på rad.
9. **Teksten om dagen** kalles etter aksjene, så slaget for den endrer
   ingenting. `src/ki_dagen.py` røres ikke.
10. **Siden** viser det samme som før for en rad uten tekst. De andre
    aksjene viser teksten sin. `src/ki_visning.py` røres ikke. Setningen
    «modellen svarte ikke» for et avslag står som spørsmål 5.
11. **Tekstene.** `docs/installasjon.md` (begge stedene) og `docs/hjelp.md`
    sier det nye, der det står (regel 19). Modulteksten i `src/ki_tekst.py`
    og docstringene følger med.
12. **Bildene.** `src/ki_tekst.py`, `docs/hjelp.md` og `docs/installasjon.md`
    står bak avtrykkene, så de 20 bildene tas på nytt og sammenlignes, og
    avtrykkene regnes på nytt. *Rettet 2026-11-30:* filene står ikke bak
    avtrykkene (se rettingen under «Det som er slått opp»). Bildene ble
    likevel tatt og sammenlignet.

## Resultatet

- **Slaget.** `SvaretFeilet(ModellFeilet)` og konstantene `TJENESTEN` og
  `SVARET` i `src/ki_modell.py`. `lag_ki_rad_med_slag` gir raden og slaget,
  og `lag_ki_rad` gir raden som før.
- **Adapterne** reiser `SvaretFeilet` for radene merket «svaret» i tabellen:
  `ki_lokal.py` (svar uten tekst), `ki_sky.py` (`tekst_fra`, begge
  grunnene), `ki_anthropic.py` (avslag og kortet av), `ki_openai.py` (avslag
  og kortet av) og `ki_gemini.py` (kortet av). Tekstene i grunnene er de
  samme som før.
- **Hentingen.** `lag_ki_tekster` i `src/ki_tekst.py` stopper resten bare
  når slaget er `TJENESTEN`, eller når `GRENSE_PAA_RAD` (3) svar på rad var
  av slaget `SVARET`. Da nevner raden «ikke kalt» de tre aksjene.
  `src/ki_dagen.py`, `src/ki_visning.py` og `src/kilogg.py` er ikke endret.
  Ingen migrasjon.
- **Utskriften.** Etter «… og modellen feilet for N.» kommer, bare når det
  har skjedd: «For N av dem gjaldt det bare det ene svaret: et tomt svar, et
  svar som ble kortet av, eller et avslag.» og «Etter 3 slike på rad ble
  modellen ikke kalt for resten.»
- **Tekstene.** `docs/installasjon.md` («Den lokale modellen» og «Egen
  nøkkel til Gemini, Anthropic eller OpenAI») og `docs/hjelp.md` («Kan
  KI-teksten lages uten grafikkort?») sier det nye, med `updated` fra
  klokka. README-en nevner det ikke og er ikke endret.
- **Testen før rettingen.** `tests/test_tomt_svar_10_15.py` har 111 tester.
  Mot koden før rettingen (`85c00475`, bare spesifikasjonen) feilet 38, og
  73 besto. Ingen feilet på import eller oppsett: `SvaretFeilet` og
  `lag_ki_rad_med_slag` slås opp med `getattr`. De 38:
  - `TestEtTomtSvar`: 3 av 4 (den fjerde er vakten for en modell uten slag)
  - `TestEtAvslag`: alle 8
  - `TestTjenestenFeiler`: 1 av 10 (et tomt svar før et tidsavbrudd)
  - `TestEnAvvistNoekkel`: 0 av 18
  - `TestGrensen`: alle 7
  - `TestSlagetForHverTjeneste`: 12 av 57 (klassen, hver grunn av slaget
    svaret, og `lag_ki_rad_med_slag`)
  - `TestIngenNoekkel`: alle 4
  - `TestVisningen`: 1 av 1
  - `TestTekstene`: 2 av 2

  De 73 som besto, er vakter for det som skal stå: tidsavbrudd, nettfeil og
  hver status fra tjenesten stopper resten, og hver slik grunn har slaget
  tjenesten. De fire i `TestIngenNoekkel` feilet før rettingen fordi
  modellen ble kalt for få ganger, ikke fordi en nøkkel eller adresse sto
  noe sted. De viser at den nye veien heller ikke slipper dem ut.
- **Eksisterende tester.** Ingen eksisterende test er endret. Ingen av dem
  låste at et tomt svar eller et avslag stopper resten i hentingen: de som
  bruker hentingen, reiser `ModellFeilet` uten slag eller gir HTTP 401, og
  begge stopper resten som før.
- **Kjørt etter rettingen** (30.11 kl. 19:05–19:15, én pytest om gangen):
  - `tests/test_tomt_svar_10_15.py`: 111 bestått
  - `test_ki_tekst.py`, `test_ki_lokal.py`, `test_ki_modell.py`: 664 bestått
  - `test_ki_tjenestene.py`, `test_ki_dagen.py`, `test_ki_grunnlag.py`: 396
    bestått
  - `test_ki_visning.py`, `test_ki_teksten_forklarer.py`, `test_demo_ki.py`:
    266 bestått
  - `test_rikere_ki_tekster.py`, `test_rikere_ki_tekster_tillegg.py`: 107
    bestått
  - `test_docker.py`, `test_readme.py`, `test_ruff.py`: 167 bestått
  - `test_laaste_regler_2_25.py`, `test_ryddighet.py`,
    `test_innstillinger_ki.py`: 59 bestått
  - `test_dagen_ferdig.py`, `test_fetch_prices.py`: 328 bestått og 16 hoppet
    over. Kjøringen tok 3 min 27 s og ble flyttet til bakgrunnen av
    verktøyet; ingen annen pytest gikk samtidig.
  - `test_dobbeltklikk.py -k ae_oe_og_aa`: 6 bestått
  - `ruff check` og `ruff format --check` på `src` og `tests`: uten funn

  Hele settet og `--dokumentene` er ikke kjørt.
- **Bildene og avtrykkene.** Ingen endret fil står i fillistene bak
  avtrykkene. Bildene ble likevel tatt på port 8927 og sammenlignet:
  «bilder: 20 like, 0 ulike». Avtrykkene ble regnet på nytt: 8 avtrykk, 0
  endret. `tests/test_docker.py -k "avtrykk or bilde"`: 25 bestått.
- **Ikke gjort:** gjennomgangen med roller, CI, push, PR og fletting.
  Visningen er prøvd med `bygg_ki_visning`, ikke gjennom sidene i appen.
  Ingen ekte modell er kalt, så hva Ollama eller tjenestene faktisk svarer
  ved et tomt svar eller et avslag, er ikke prøvd; testene bruker formene
  adapterne alt leser.

### Etter svarene 30.11

Gruppen svarte 30.11 kl. 20:34–20:40 (svarene står ved spørsmålene): grensen
på tre står, spørsmål 2, 3 og 6 står, et avslag fra Gemini er story 10.17 i
backlog, og setningen på siden rettes. Rådet anbefalte alle. Dette er gjort
etter svarene:

- **Testene som manglet (`4f00114c`).** `tests/test_tomt_svar_10_15.py` har
  fått ni tester:
  - VG1, for hver av de tre tjenestene med nøkkel: en tekst med en enslig
    surrogat, som ikke kan lagres, har slaget svaret, og en `UnicodeError`
    fra hentefunksjonen i `ki_sky.kall` har slaget tjenesten.
  - VG2: et tomt svar for siste aksje, og dagen kalles; grensen nådd
    nøyaktig på siste aksje, og dagen kalles ikke.
  - VG3: «ugyldige verdier i svaret» har slaget tjenesten.

  Docstringen som sa at `demo_ki.py` bruker `lag_ki_rad`, er rettet (AA3).
- **Mutanten for VG1.** Med `ModellFeilet` i stedet for `SvaretFeilet` i den
  andre `raise` i `tekst_fra` i `src/ki_sky.py` feilet de tre testene for
  tegn som ikke kan lagres: 3 feilet og 61 besto i
  `TestSlagetForHverTjeneste`. Koden ble satt tilbake, og `git diff src` var
  tom etterpå. De tre testene for `UnicodeError` er vakter: de besto også
  før, fordi grunnen alltid har hatt slaget tjenesten.
- **Setningen (`c77e4e73`, spørsmål 5).** `GRUNNER[MODELLEN_FEILET]` i
  `src/ki_visning.py` er nå «Ingen KI-tekst for denne dagen: modellen ga
  ingen tekst da hentingen gikk.» Før sto «Ingen KI-tekst for denne dagen:
  modellen svarte ikke da hentingen gikk.» `TestSetningenPaaSiden` har seks
  tester: setningen selv, setningen for en dag uten rader, og aksjesiden for
  en rad med tomt svar, avslag, «ikke kalt» og tidsavbrudd. Før rettingen
  feilet 5 av 6; den sjette er vakten for setningen som skal stå.
- **Hvor den gamle ordlyden sto.** Bare i `src/ki_visning.py`, og i én test,
  `test_grunnen_naar_teksten_ikke_vises` i `tests/test_ki_visning.py`, som
  er rettet til den nye med en linje om 10.15. Den sto ikke i
  `docs/hjelp.md`, `docs/installasjon.md`, README-en eller `prd.md`, så
  ingen av dem er endret, og `prd-endringslogg.md` har ingen ny linje.
- **Det som står.** Setningen for en dag uten rader i KI-loggen
  (`INGEN_RAD`), «… KI var slått av, eller modellen svarte ikke da
  hentingen gikk.», er ikke endret: svaret gjelder bare setningen for en rad
  uten tekst, og uten rader vet siden ikke om modellen svarte. Den er
  sitert i `docs/ux-logg.md` og i `prd-endringslogg.md` (15.10), som
  historikk. `tests/test_kilogg.py` og `tests/test_kilogg_sqlite.py` bruker
  «modellen svarte ikke» som en oppdiktet grunn i en rad, ikke setningen på
  siden, og er ikke endret. Demotekstene er ikke endret.
- **Kjørt etter rettingen** (30.11 kl. 21:09–21:15, én pytest om gangen):
  - `tests/test_tomt_svar_10_15.py`: 126 bestått
  - `test_ki_visning.py`, `test_demo_ki.py`: 194 bestått
  - `test_prd_9_11.py`, `test_prd_sporing_9_20.py`, `test_hjelpetekster.py`,
    `test_readme.py` med `--dokumentene`: 85 bestått
  - `test_kilogg.py`, `test_kilogg_sqlite.py`, `test_ki_tjenestene.py`: 394
    bestått
  - `ruff check` og `ruff format --check` på `src` og `tests`: uten funn

  Hele settet er ikke kjørt.
- **Bildene og avtrykkene.** `src/ki_visning.py` står bak bildene. De 20
  bildene ble tatt på port 8927 og sammenlignet: «bilder: 20 like, 0
  ulike». Avtrykkene ble regnet på nytt:
  8 avtrykk, 6 endret, 15 steder i `tests/test_docker.py`.
  `tests/test_docker.py -k "avtrykk or bilde"`: 25 bestått.
- **Funnene på middels etter svarene:** VG1 er rettet, og AA2 og AA1/ECH1
  står etter gruppens svar. Statusene står i tabellen under.

## Gjennomgangen 30.11

Én leser, bare med lesing, i fire roller: Blind Hunter, Edge Case Hunter,
Acceptance Auditor og Verification Gap. Den kjørte ikke pytest. 10 funn:
ingen høye, 3 på middels og 7 lave. **Funnene på middels står åpne, og
storyen er stoppet her uten å flettes** (regel 25 og instruksjonen 30.11,
steg 5). PR #187 står åpen. En modell som henger, kalles fortsatt bare én
gang.

| Id | Grad | Funnet | Status |
|---|---|---|---|
| AA1, ECH1 | middels | Avslag fra Gemini: `ki_gemini.py` har ingen gren for avslag, og formen på en sikkerhetsstopp er ikke slått opp. Kommer den som en annen status eller som HTTP 400, stopper den resten, som før rettingen. Ingen test dekker Gemini, og kontrollpunktet «Et avslag likeså» er krysset av uten forbehold | Står etter svaret: story 10.17 i backlog |
| AA2 | middels | Grensen på tre på rad er en avgjørelse utover gruppens svar, og står alt som fakta i `docs/installasjon.md` og i utskriften. Tre svar uten tekst på rad gir samme utfall som før rettingen for resten av aksjene og dagen | Står etter svaret: grensen på tre står |
| VG1 | middels | Slaget for «tegn som ikke kan lagres» og for `UnicodeError` i kallet er ikke låst av en test, selv om kontrollpunktet sier hver grunn | Rettet 30.11 |
| AA3 | lav | Spesifikasjonen og en docstring sier at `demo_ki.py` bruker `lag_ki_rad`. Den kaller `lag_ki_tekster`, så demoen har fått den nye oppførselen. Utfallet er det samme: kjøringen kastes, og fila skrives ikke | Rettet her: påstanden var feil (regel 3). Docstringen i testfila er rettet 30.11 |
| VG2 | lav | Kantene mot teksten om dagen er ikke låst: tomt svar for siste aksje, og grensen nådd på siste aksje | Rettet 30.11: to tester |
| VG3 | lav | Slaget for «ugyldige verdier i svaret» er ikke testet | Rettet 30.11: én test |
| BH1 | lav | Utskriften sier «ikke kalt for resten» også når det ikke var noen rest | Står |
| AA4 | lav | Spørsmål 2 nevner bare 401 og 403, mens 400, 429 og 5xx får samme slag. Delen av G11 om en feil nøkkel er uendret | Står: lagt til i spørsmål 2 |
| AA5 | lav | Siden viser den faste setningen «modellen svarte ikke da hentingen gikk», ikke grunnen i raden | Rettet 30.11 etter svaret |
| AA6 | lav | `docs/hjelp.md` nevner verken «kortet av» eller grensen på tre | Står |

Uten funn: slaget i hver adapter stemmer med tabellen, én rad per aksje og
dag, ingen nøkkel, adresse eller rå tekst i grunnen eller utskriften, og de
ti mutantene leseren prøvde ved lesing, felles alle av testene.

## Spørsmål til gruppen

1. **Grensen på tre.** Etter tre svar på rad uten tekst, av slaget som
   gjelder bare svaret, kalles modellen ikke for resten av aksjene eller for
   dagen. *Forslag:* behold tre. Én eller to slike er tilfeldige; tre på rad
   tyder på at noe er galt med modellen eller prompten, og da sparer
   grensen kall og tid.
   *Svar 30.11 kl. 20:34–20:40:* grensen på tre står. Rådet anbefalte det.
2. **En avvist nøkkel.** HTTP 401 og 403 stopper resten, og radene står, så
   dagen blir uten KI-tekst også om nøkkelen rettes samme kveld (svaret
   22.10 kl. 14:38, ECH5 i `spec-10-7b`). *Forslag:* la det stå nå. Vil
   gruppen endre det, er forslaget en egen story der 401 eller 403 på første
   kall behandles som sjekken før første kall: ingen rader, og samme
   kommando kan kjøres igjen. *Lagt til 30.11 (gjennomgangen, AA4):* HTTP 400,
   429 og 5xx får samme slag og stopper også resten, og delen av G11 om en
   feil nøkkel er dermed uendret.
   *Svar 30.11 kl. 20:34–20:40:* la det stå. Rådet anbefalte det.
3. **Et svar som ble kortet av,** og en tekst med tegn som ikke kan lagres,
   regnes som slaget svaret, selv om svaret 24.11 bare nevner et tomt svar
   og et avslag. *Forslag:* behold det. Sier gruppen nei, er det ett ord per
   sted i adapterne, og seks tester snur.
   *Svar 30.11 kl. 20:34–20:40:* la det stå. Rådet anbefalte det.
4. **Et avslag fra Gemini.** `ki_gemini.py` har ingen egen grunn for et
   avslag, og hvordan Interactions API melder en sikkerhetsstopp, er ikke
   slått opp. Kommer det som en annen `status` enn `completed` og
   `incomplete`, blir grunnen «Gemini ga ingen ferdig tekst», som stopper
   resten. Kommer det som `completed` uten tekst, gjelder det bare den ene
   aksjen. *Forslag:* slå det opp i dokumentasjonen og gi avslaget en egen
   grunn, som en egen liten story.
   *Svar 30.11 kl. 20:34–20:40:* egen liten story i backlog, 10.17. Rådet anbefalte det.
5. **Setningen på siden.** En aksje med et tomt svar eller et avslag viser
   «Ingen KI-tekst for denne dagen: modellen svarte ikke da hentingen
   gikk.» Modellen svarte, men uten tekst. En egen setning krever at siden
   kjenner slaget, altså en ny kolonne (migrasjon) eller at den leser
   teksten i grunnen. *Forslag:* la det stå til etter brukertest 2, eller
   rett setningen til «modellen ga ingen tekst da hentingen gikk», som
   dekker begge. Det endrer `src/ki_visning.py`, som står bak avtrykkene.
   *Svar 30.11 kl. 20:34–20:40:* setningen rettes til «Ingen KI-tekst for denne dagen: modellen ga ingen tekst da hentingen gikk.» Rådet valgte dette fordi brukertesten nå kommer etter storyene. Gruppen kan snu det.
6. **Ollama med et svar som ikke er et objekt.** `ki_lokal.py` har én grunn,
   «svaret fra Ollama hadde ingen tekst», både når feltet `response` mangler
   og når hele svaret ikke kan leses. Begge får slaget svaret. Hos
   tjenestene med nøkkel er et svar som ikke kan leses, slaget tjenesten.
   *Forslag:* la det stå; grensen på tre dekker det.
   *Svar 30.11 kl. 20:34–20:40:* la det stå. Rådet anbefalte det.

## Grenser

- Ingen API-kall, og ingen kall til en språkmodell: testene bruker en falsk
  modell eller en falsk hentefunksjon (AD-8). Ollama startes ikke.
- `data/`, `.env` og `_privat/` røres ikke. Bare testbaser under `tmp_path`
  (regel 22). Ingen KI-tekst i en ekte base lages på nytt.
- Ingen migrasjon. `CLAUDE.md`, `prd.md` og arkitekturdokumentet røres ikke.
- Aldri to pytest samtidig. Lokalt kjøres testfilene storyen rører. Hele
  settet og `--dokumentene` kjøres ikke i denne økta.
- Ingen push, ingen PR og ingen fletting i denne økta. `epics.md`,
  `sprint-status.yaml`, `docs/skjermene.md`, `docs/kvalitetssikring.md` og
  `.logs/` føres etterpå.

## Kontroll

- [x] Et tomt svar for én aksje gir en rad som sier det, de andre aksjene får teksten sin, og teksten om dagen lages
- [x] Et avslag likeså
- [x] Et tidsavbrudd eller en nettfeil stopper resten som nå, og modellen kalles ikke én gang per aksje
- [x] En avvist nøkkel (401 eller 403) stopper resten som nå
- [x] Tre svar uten tekst på rad stopper resten, og et svar med tekst nullstiller tellingen
- [x] Hver tjeneste (lokal og de tre med egen nøkkel) gir slaget i tabellen for hver grunn
- [x] Slaget leses av typen, ikke av teksten i grunnen
- [x] Ingen nøkkel eller adresse i grunnen, utskriften eller loggen
- [x] Siden viser grunnen for aksjen uten tekst, og teksten for de andre
- [x] Ingen migrasjon, og raden i KI-loggen har samme form som før
- [x] Installasjonen og hjelpen sier det nye
- [x] Testen feilet før rettingen: 38 av 111 på `85c00475`
- [x] Bildene er like, og avtrykkene er regnet på nytt: 20 like og 0 ulike, 0 avtrykk endret
- [x] Testfilene storyen rører, er grønne lokalt: tallene står i «Resultatet», på `e162b8a1`
- [x] Gjennomgangen er tatt. Tre funn på middels står åpne, så storyen er stoppet (regel 25): spørsmål 1 og 4, og to tester
- [ ] CI er grønn i alle jobbene
- [ ] Flettet

## Flettet 30.11

PR #187 er squash-flettet i `37a725af` 30.11 kl. 21:28, låst til head-en `2b4511cc` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46504618802), med 6527 bestått og 101 hoppet over i jobben `pytest`. Etter svarene: grensen på tre på rad står, testene som manglet, er skrevet (VG1, VG2 og VG3), og setningen på siden er «Ingen KI-tekst for denne dagen: modellen ga ingen tekst da hentingen gikk.» Gruppen kan snu setningen. Avslag fra Gemini er story 10.17 i backlog. Spørsmål 2, 3 og 6 står som de er. Ingen migrering. Koden når kveldsjobben først 01.12.
