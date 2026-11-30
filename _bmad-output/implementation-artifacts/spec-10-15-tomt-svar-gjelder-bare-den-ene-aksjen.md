---
title: 'Story 10.15: et tomt svar eller et avslag stopper bare KI-teksten for den ene aksjen'
type: 'code'
created: '2026-11-30'
status: 'in-progress'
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
    avtrykkene regnes på nytt.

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

- [ ] Et tomt svar for én aksje gir en rad som sier det, de andre aksjene får teksten sin, og teksten om dagen lages
- [ ] Et avslag likeså
- [ ] Et tidsavbrudd eller en nettfeil stopper resten som nå, og modellen kalles ikke én gang per aksje
- [ ] En avvist nøkkel (401 eller 403) stopper resten som nå
- [ ] Tre svar uten tekst på rad stopper resten, og et svar med tekst nullstiller tellingen
- [ ] Hver tjeneste (lokal og de tre med egen nøkkel) gir slaget i tabellen for hver grunn
- [ ] Slaget leses av typen, ikke av teksten i grunnen
- [ ] Ingen nøkkel eller adresse i grunnen, utskriften eller loggen
- [ ] Siden viser grunnen for aksjen uten tekst, og teksten for de andre
- [ ] Ingen migrasjon, og raden i KI-loggen har samme form som før
- [ ] Installasjonen og hjelpen sier det nye
- [ ] Testen feilet før rettingen
- [ ] Bildene er like, og avtrykkene er regnet på nytt
- [ ] Testfilene storyen rører, er grønne lokalt
- [ ] Gjennomgangen er tatt, og regel 25 holder
- [ ] CI er grønn i alle jobbene
- [ ] Flettet
