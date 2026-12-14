---
title: 'Story 8.51: KI venter på modellen'
type: 'bugfix'
created: '2026-12-14'
updated: '2026-12-14T11:04'
status: 'done'
route: 'dispatch'
baseline_commit: '9fda0501'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-14.md'
  - '{project-root}/src/ki_lokal.py'
  - '{project-root}/src/ki_tekst.py'
  - '{project-root}/src/fetch_prices.py'
  - '{project-root}/_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/malinger.md'
---

Skrevet 14.12 kl. 01:59 (`date`) på grenen `story-8-51-ki-venter-paa-modellen`,
som står på `9fda0501` (`origin/main`), i worktreen `G74-lund-osen-8-51`.
Storyen går foran alt annet i natt (gruppens krav 14.12 kl. 01:52). Den endrer
`src/ki_lokal.py` og `src/ki_tekst.py`, ikke startskriptene, og flettes før
8.47. Ingen migrasjon: FR-604 og AD-7 står. Basen, DB-kopiene og `data/` er
ikke lest, og ingen kall til Ollama eller EODHD er gjort fra økta som bygger.

## Storyen

Som **bruker med Gemma på maskinen** vil jeg at hentingen venter til
språkmodellen er startet før den ber om den første teksten, og sier at den
venter, så en treg start ikke gir «modellen feilet» for alle aksjene den dagen.

## Grunnlaget

Alt i tabellen er lest i denne økta.

| Kilde | Hva den avgjør |
|---|---|
| Kravet 14.12 kl. 01:52, steg 2 (`docs/ai-prompts/2026-12-14.md`, under «Kl. 01:52») | «KI-steget venter til modellen svarer (med fremdrift og en øvre grense), og kjøres for den siste børsdagen så snart modellen er klar, ved installasjonen og ved neste start, uten ny henting av kurser.» |
| Funnene under «Steg 1: årsaken» i samme fil | Modellen var hentet og svarte, men et kaldt første kall tok 91 s, 62 s av dem til å laste modellen, med 2,3 GB fritt minne. Tidsfristen per kall er 180 s, og et tidsavbrudd gjelder tjenesten. |
| `src/ki_lokal.py` 28–29, 74–89, 108–125 (på `9fda0501`) | `TIDSFRIST = 180` for hver tekst. `sjekk()` leser bare `/api/tags`, med 10 s, og laster ikke modellen. |
| `src/ki_tekst.py` 15–19, 441–476, 487–500, 324–346 | Sjekken før første kall. Sier den nei, skrives ingen rader for dagen. Et tidsavbrudd i første tekst gir rader om at modellen feilet for alle. |
| `src/migrasjoner/0005_ki_logg.sql` 60–87 | En rad i `ki_logg` kan ikke endres eller erstattes. |
| Ollamas API-dokumentasjon, `docs/api.md` i `ollama/ollama`, lest 14.12 | «If an empty prompt is provided, the model will be loaded into memory.» Kroppen er bare `"model"`, og svaret har `"response": ""` og `"done": true`. `keep_alive` «controls how long the model will stay loaded into memory following the request (default: `5m`)». Samme kall med `keep_alive` 0 slipper modellen, som `proeve-10-16-promptversjon-7-med-gemma.py` 306 alt gjør. |
| `malinger.md` §19, «Tid og kontroll per kjøring» | `gemma4:e4b` med grafikkort: median 0,9 s per tekst, første 79,9 s med innlastingen. Uten grafikkort: median 7,7 s, lengste 32,7 s, som var den første. |
| `start/start.ps1` 297–307 og `start/ki-modell.ps1` 223–240 | Den ekte versjonen kjører `Tilby-KI`, som starter Ollama når modellen er hentet, og så `fetch_prices.py`, ved hver start. |
| `start/legg-inn-kveldshentingen.ps1` 56 | Kveldsjobben har `ExecutionTimeLimit` 1 time. |

## Årsaken

Første kall til Gemma etter en omstart laster modellen. Med lite fritt minne
tok lastingen og lesingen av en prompt på 23 tegn 91 s ved prøven 14.12 kl.
01:53. En ekte prompt er mye lengre, og første tekst passerte trolig
tidsfristen på 180 s. Et tidsavbrudd gjelder tjenesten, så modellen ble ikke
kalt for resten, og alle 15 fikk en rad om at den feilet. Radene står (FR-604).
Loggfila fra kjøringen hos `readmetest` er ikke lest, så grunnen i radene er
ikke bekreftet (se «Det som ikke er slått opp»).

## Rettingen

1. **Sjekken laster modellen.** Når `sjekk()` har funnet modellen i
   `/api/tags`, kaller `lag_ki_tekster` (gjennom `_ikke_klar`) den nye
   `OllamaModell.last(skriv)`. Den sender `POST /api/generate` med bare
   `{"model": ..., "keep_alive": "5m"}`, uten prompt, slik Ollamas
   dokumentasjon sier at en modell lastes. Kallet går i en egen tråd, så
   utskriften kan si at den venter: først «Starter språkmodellen …», så én
   linje hvert minutt, og til slutt «Språkmodellen er klar.». Tallet i
   ventelinja er minuttene vi har ventet, ikke tall fra kildene (regel 16).
   Bare `lokal` har `last`; skytjenestene og de falske modellene i testene
   har den ikke, og `_ikke_klar` kaller den bare når den finnes.
2. **Svarer den ikke innen grensen, eller feiler lastingen,** gir `last` en
   grunn, og steget går som når Ollama ikke svarer i dag: ingen rader skrives
   for dagen, og utskriften sier hvorfor og at steget prøves igjen. Merket
   `data/ki-modell-klar` står når bare lastingen feilet (T1 i gjennomgangen),
   fordi modellen er der; det slettes bare når sjekken sier nei. Grunnene:
   - tidsavbrudd: «språkmodellen ble ikke klar innen 10 minutter»
   - en annen status enn 200 og 404: «språkmodellen kunne ikke startes: Ollama svarte HTTP <status>»
   - 404: den samme grunnen som sjekken gir når modellen ikke er hentet
   - Ollama sluttet å svare under lastingen: «språkmodellen kunne ikke startes: Ollama sluttet å svare» (L8)
   - 200 uten `"done": true`: «språkmodellen kunne ikke startes (uventet svar)» (L1)
   - en annen feil fra `requests`: «språkmodellen kunne ikke startes (<typen>)»
   Alle grunnene fra lastingen, unntatt 404, begynner med `ki_lokal.LASTINGEN`,
   så rådet om minnet og merket velges etter den (L3). Er modellen lastet i
   samme kjøring for under 4 minutter siden, lastes den ikke igjen ved nytt
   forsøk (2.3b, L12).
   Ollamas feiltekst skrives ikke ut, og heller ikke adressen.
3. **Tidsfristen per tekst står på 180 s.** Se «Grensen og begrunnelsen».
4. **Neste kjøring lager radene uten kall til EODHD.** Se «Neste kjøring».

## Grensen og begrunnelsen

- **`LASTEGRENSE = 600` (10 minutter) for lastingen.** Den verste målte
  lastingen er 62 s (14.12, med 2,3 GB fritt), og den verste første teksten i
  §19 er 79,9 s. 10 minutter er mer enn sju ganger det, så en maskin som er
  treg fordi minnet er fullt, rekker det, og vinduet står ikke lenger enn 10
  minutter på én linje uten at noe skjer: hvert minutt kommer en ny linje.
  Lengre gir lite: tar lastingen over 10 minutter, er minnet så fullt at hver
  tekst etterpå også vil være svært treg.
- **`keep_alive` "5m" på lastingen.** Modellen må ligge inne fra lastingen
  til første tekst, mens grunnlaget regnes (sekunder). Hver tekst etterpå
  sender ingen `keep_alive`, så Ollamas standard på 5 minutter gjelder fra
  siste tekst, som før. *Rettet 14.12 (L2 i gjennomgangen):* først sto det
  "30m". Går tiden ut, men Ollama fullfører lastingen, holdt modellen da
  minnet i 30 minutter uten bruk. 5 minutter er Ollamas standard.
- **`TIDSFRIST = 180` per tekst endres ikke.** Med modellen lastet er median
  7,7 s per tekst uten grafikkort i §19, og den lengste av dem var den første,
  med innlastingen, 32,7 s. 180 s er over fem ganger det. Problemet var
  lastingen, og den har nå sin egen grense. En lavere frist ville gi
  tidsavbrudd på en treg maskin; en høyere ville la et heng vare lenger før
  resten får en rad uten kall. Ingen ny test trengs for en verdi som ikke
  endres; `test_laaste_regler_2_25.py` og `test_ki_lokal.py` holder den fra
  før.
- **Kveldsjobben.** I verste fall tar lastingen 10 minutter og hver av 16
  tekster nesten 180 s, til sammen 58 minutter, i jobbens grense på 1 time
  (`ExecutionTimeLimit`), med Docker og hentingen i tillegg. Det verste
  tilfellet var 48 minutter før. Det er et ytterpunkt: en tekst som tar 180
  s, gir tidsavbrudd og stopper resten. *Lagt til 14.12 (L10 i
  gjennomgangen):* med Docker og hentingen kan summen gå over 1 time. Da
  stopper Oppgaveplanleggeren prosessen, og `finally` i `fetch_prices.py`
  kjøres ikke, så resten av tekstene og teksten om dagen lages ikke den
  kvelden; radene som er skrevet, står. Det står som et åpent punkt for
  8.47, som eier startskriptene og jobben, med to valg: en høyere grense
  for jobben, eller en lavere `TIDSFRIST` når lastingen tok lang tid.

## Neste kjøring

Skrives ingen rader, prøves steget igjen neste gang `fetch_prices.py` kjøres
for samme børsdag. Det er slått opp på `9fda0501`:

- `src/fetch_prices.py` 1415–1480: har basen kursene for børsdagen for alle
  aksjene, skriver hentingen «Ingenting å hente (FR-402). 0 kall brukt.»
  (1427–1431), skriver radene i vurdering som mangler, av kursene i basen,
  uten kall (1432–1458), og kaller `lag_ki_tekster` i `finally` (1469–1474).
  Bare når hovedindeksen mangler dagen, brukes ett kall for den (1418–1425,
  `hent_bare_indeksen`), som før.
- `lag_ki_tekster` finner aksjene uten rad i `ki_logg` (`ki_tekst.py`
  424–433) og lager dem. Ingen kall til EODHD går derfra (docstringen,
  linje 32).
- `start/start.ps1` 300–303: den ekte versjonen kjører `Tilby-KI`, som starter
  Ollama når modellen er hentet, og så `fetch_prices.py`, ved hver start.
  Kveldsjobben kjører `fetch_prices.py` når `dagen_ferdig.py` sier at
  KI-radene mangler.

Testen `test_neste_kjoering_lager_radene_uten_kall` kjører `fp.kjoer` to
ganger, først med en lasting som går ut på tid, og så med en som lykkes, og
ser at den andre gir 15 rader og teksten om dagen med 0 kall til EODHD.

### Når det ikke holder

- **Børsdagen må fortsatt være inneværende** (AD-7). På en børsdag før kl.
  22 stopper hentingen før KI-steget når basen ikke er tom (1374–1381), og
  forrige børsdags rader kan ikke skrives lenger. Derfor sier utskriften «før
  midnatt», som før. I helgen er fredag inneværende børsdag til mandag.
- **Første henting på dagtid** (2.3c) skriver for forrige børsdag, som bare
  kan få rader i den første hentingen. Feiler lastingen der, sier utskriften
  som før at teksten for den dagen ikke kan lages senere, og kveldens henting
  lager tekstene for dagens børsdag. Rettingen gjør at første henting nå venter
  opptil 10 minutter på modellen i stedet for å gi opp etter 180 s.
- **Radene fra 11.12 hos `readmetest` står.** Den dagen får ikke KI-tekst uten
  en migrasjon, og det er ikke en del av 8.51.

## Kommandoen `src/ki_last.py`

*Lagt til 14.12, etter gruppens svar kl. 02:05 (steg 1):* fremdriften i
startvinduet blir en egen linje før linja for hentingen, «Starter
språkmodellen Gemma … (første gang kan det ta noen minutter) … ferdig»,
og hentingen og kveldsjobben endres ikke for å dele opp linjene (8.47 sender
utskriften fra `fetch_prices.py` til `data/start.log`). Derfor har 8.51 en
egen kommando. Sjekken i KI-steget laster fortsatt selv, så kveldsjobben er
trygg uten kommandoen.

**Grensesnittet for 8.47:**

- **Kommandoen:** `uv run python src/ki_last.py`, fra mappa til appen, uten
  argumenter. Den leser bare `OSE_KI_*` fra miljøet og `.env`
  (`ki_tekst.ki_innstillinger`), ingen nøkkel til EODHD, og gjør ingen kall
  dit.
- **Bare lokal:** med `OSE_KI_TJENESTE` satt til noe annet enn `lokal`
  (`av`, `gemini`, `anthropic`, `openai`) gjør den ingenting, skriver
  ingenting og gir kode 0. Uten variabelen gjelder `lokal`, som i hentingen
  (FR-608). Innstillingene tolkes med `ki_tekst.velg_modell`, som i
  hentingen, så en `OSE_KI_OLLAMA_URL` som ikke er en adresse, gir også 0
  uten utskrift; hentingen sier fra om den (L4).
- **Bare når KI-steget vil kjøre (T2 i gjennomgangen):** kommandoen laster
  bare når hentingen i samme start vil kjøre KI-steget for inneværende
  børsdag. En børsdag før kl. 22 er det bare ved første henting, i en tom
  base. Ellers er det når `dagen_ferdig.mangler_for_dagen` sier at basen,
  kursene, vurderingen eller KI-teksten mangler. Kan basen ikke leses, laster
  den. Med `data/ki-nei-ekte` (svaret «3 Ikke nå» i startvinduet) gjør den
  ingenting. I begge tilfellene gir den 0 uten utskrift. Basen leses bare,
  uten migrering, som i `dagen_ferdig.py`.
- **Tiden gikk ut (T3 i gjennomgangen):** går tiden ut i lastingen, skriver
  kommandoen `data/ki-lasting-feilet` med klokkeslettet (ISO). Hentingen i
  samme start leser fila, sletter den, og venter ikke på modellen igjen når
  fila er under 30 minutter gammel (`ki_lokal.FERSK`). Da skrives ingen
  rader, merket står, og grunnen er «språkmodellen ble ikke klar innen 10
  minutter da appen startet». Er fila eldre, slettes den, og hentingen laster
  som vanlig. 8.47 trenger ingenting mer enn å kalle kommandoen før
  hentingen.
- **Utskriften:** først `Starter språkmodellen Gemma … (første gang kan det ta
  noen minutter) … ` uten linjeskift, så sjekken (`/api/tags`, 10 s) og
  lastingen (`ki_lokal.LASTEGRENSE`, 600 s), så `ferdig` og linjeskift. Feiler
  den, slutter linja med `ikke ferdig`, og én linje til sier grunnen (se «Til
  gruppen»). Ingen ventelinjer: linja selv sier hva som skjer.
- **Utgangskodene:** 0 når modellen er klar, eller når kommandoen ikke
  laster (over); 1 når Ollama ikke svarer, modellen ikke er hentet eller ikke
  ble klar; 2 ved en uventet feil, når innstillingene ikke kan leses, og ved
  Ctrl+C (L5). En feil i importene på toppen av fila (`ki_lokal`,
  `lagring_sqlite`, `boersdag`) gir Pythons spor og kode 1. Ingen kode skal
  stoppe appen: skriptet går videre til hentingen og appen uansett.
- **Forslag til 8.47:** kall kommandoen etter `Tilby-KI` og før `Henter
  kurser.` i `start.ps1` (og tilsvarende i `start.sh`), og bare i den ekte
  versjonen. Bruker man `$LASTEXITCODE`, er det bare til loggen.
- **Tegnene:** linja har «…» og norske bokstaver. Sendes utskriften til en fil
  i stedet for konsollen, avgjør 8.47 kodingen.
- **Dokumentene (T4 i gjennomgangen):** ingenting kaller kommandoen før 8.47,
  så setningen «Mens den lastes, står «Starter språkmodellen Gemma … (første
  gang kan det ta noen minutter) … ferdig» i vinduet.» er tatt ut av
  `docs/hjelp.md` og `docs/installasjon.md`. 8.47 legger den inn igjen, etter
  «lukk da andre programmer.», i samme commit som kommandoen kobles inn.
- **To meldinger til 8.47 (L17):** til 8.47 sender utskriften fra
  `fetch_prices.py` til loggen, står både kommandoens linje og hentingens
  «Starter språkmodellen (gemma4:e4b). …» i vinduet når begge laster. Med
  kommandoen før hentingen er modellen lastet, så hentingens lasting går på
  sekunder.

## Startskriptene

Ingenting trengs i startskriptene for at 1–2 virker: `Tilby-KI` starter Ollama
før hentingen, og hentingen venter selv på modellen. For 8.47, som eier
skriptene, beskrives bare:

- Kommandoen over, med grensesnittet.
- Kveldsjobbens grense på 1 time og verste tilfelle på 58 minutter (over).

## Akseptkriteriene

- Før første tekst sendes ett `POST /api/generate` med bare modellen og
  `keep_alive` "5m", med en egen grense på 600 s, etter `/api/tags`
- Et svar 200 uten `"done": true` regnes ikke som lastet
- Feilet bare lastingen, står merket `data/ki-modell-klar` (T1)
- `src/ki_last.py` laster bare når KI-steget vil kjøre, og ikke med
  `data/ki-nei-ekte` (T2); går tiden ut der, venter hentingen i samme start
  ikke igjen (T3)
- Utskriften har «Starter språkmodellen (gemma4:e4b). Første gang etter en
  omstart kan det ta noen minutter.» før lastingen og «Språkmodellen er
  klar.» etter, og en ventelinje hvert minutt mens den venter
- Svarer modellen ikke innen grensen, eller feiler lastingen, skrives ingen
  rader for aksjene og ingen for dagen, ingen tekst bes om, og utskriften
  sier grunnen og at steget prøves igjen før midnatt, med 0 kall til EODHD
  når basen har kursene
- Neste kjøring av `fp.kjoer` for samme børsdag lager radene, med 0 kall til
  EODHD
- Skytjenestene sender ingen lasting, og deres utskrift er som før
- `TIDSFRIST` er 180 s
- **Ville feilet hvis:** første tekst ble bedt om før modellen var lastet,
  en lasting som gikk ut på tid ga rader om at modellen feilet, eller neste
  kjøring brukte kall

## Testene

I `tests/test_ki_venter_8_51.py`, med en falsk Ollama gjennom den injiserbare
`hent` i `OllamaModell` (AD-2). Ingen test kaller Ollama eller EODHD (AD-8).

- `TestLastingen`: kroppen, grensen og rekkefølgen; tidsavbrudd, HTTP 500,
  404 og ingen forbindelse gir hver sin grunn; ventelinja kommer når lastingen
  tar lengre enn intervallet (med små verdier for grensen og intervallet).
- `TestSteget`: lasting innen grensen gir 15 rader og teksten om dagen, og
  lastingen kommer før første tekst; lasting over grensen eller med HTTP 500
  gir ingen rader og riktig utskrift; neste kjøring lager radene med 0 kall
  til EODHD; skytjenestene sender ingen lasting.
- `TestKommandoen`: linja ordrett og kode 0, sjekken før lastingen (L13),
  ingenting uten lokal (også fra `.env`), kode 1 med grunnen ved
  tidsavbrudd, HTTP 500 og når Ollama ikke svarer, og kode 2 ved en uventet
  feil, uten sporet.
- Fra gjennomgangen: `TestMerket` (T1), `TestKommandoenBareNaarStegetKjoerer`
  (T2), `TestTidenGikkUtVedStart` (T3), `test_den_oevre_grensen` (T6, en
  lasting som svarer «klar» etter grensen), `TestDeLaveIKommandoen` (L4, L5,
  L15), `TestDeLaveISteget` (L9, L14), `TestEnUventetFeilFoerLinja` (L5), og
  testene for L1–L3, L7, L8, L12 og L16 i `TestLastingen`.

Eldre tester som teller kallene til `/api/generate` (`OllamaEtterManus` i
`test_tomt_svar_10_15.py`), regner ikke med lastingen. De rettes så de bare
teller kall med en prompt, fordi lastingen ikke er en tekst. `FalskOllama` i
`test_ki_lokal.py` svarer på lastingen med `"done": true`, som Ollama (L1).

## Dokumentene

- `src/ki_lokal.py` og `src/ki_tekst.py`: docstringene om sjekken.
- `docs/installasjon.md` (levende, regel 19): avsnittet om sjekken under «Den
  lokale modellen», og forklaringen fra tillegget kl. 02:07 som eget avsnitt
  rett under det. *Rettet 14.12 kl. 04:19:* forklaringen sto først som et
  sjette spørsmål under «Står du fast?», men det bryter grensen på høyst 5
  spørsmål der (gruppens avgjørelse 16.10 og 22.10 kl. 17:42,
  `test_staar_du_fast_har_hoeyst_5_spoersmaal` og fire tester til i
  `tests/test_docker.py`, funnet av vinduet kl. 03:54–04:08). Det er tatt ut
  igjen, så «Står du fast?» er som på main, og ingen test og intet avtrykk er
  endret. Motstriden står under «Til gruppen».
- `docs/hjelp.md` (levende): et nytt spørsmål med samme navn, før «Når appen
  kjører, eller ikke».
- README endres ikke i 8.51: setningen under «Kom i gang» hører til
  README-storyen (tillegget kl. 02:07, steg 1), med tiden fra
  installasjonsprøven.
- **«?» ved KI-teksten** (tillegget kl. 02:07) bygges i 8.49, ikke i 8.51
  (vinduet godtok forslaget fra byggingen). Teksten bak «?» ved «Signalet forklart»
  kommer fra `src/hjelpetekster.py` («signalet_forklart»), og vinduet bygges i
  `src/templates/aksje.html` 693. Både `hjelpetekster.py`, `aksje.html` og
  `app.py` er med i avtrykkene for bildene (`MALENE_BAK_BILDET` og
  `FILENE_BAK_AKSJESIDEN` i `tests/test_docker.py`), så en endring krever
  nye avtrykk og bilder. Vinduet har også en grense på 60 ord
  (`test_aksjesiden_8_20a.py`, `test_ki_teksten_forklarer.py`). Forslaget for
  8.49: de to første setningene fra «Til gruppen» som eget avsnitt, bare i
  den ekte versjonen, med et unntak fra grensen som for `DEMO_FOR_HAAND` i
  8.35.
- `_bmad-output/planning-artifacts/epics.md` og `sprint-status.yaml` får 8.51.
- `src/demo_ki.py` endres ikke (L11 i gjennomgangen): `_MedTid` sender `last`
  videre til modellen, så tidene i `tider` tar ikke lenger med lastingen, og
  den første teksten er ikke lenger den med innlastingen, som i §19. Det står
  her og ikke i docstringen, fordi `demo_ki.py` er med i avtrykkene bak
  bildene (`tests/test_docker.py`), og en endring der krever nye avtrykk.

## Til gruppen

*Gruppens svar 14.12 kl. 10:50 (rådet anbefalte alle), ført av vinduet:* tekstene er godkjent, T5 er godtatt (AD-7 står), og T7 er valg (c): forklaringen om minnet står under «Den lokale modellen» i `docs/installasjon.md`, ikke som et sjette spørsmål under «Står du fast?». 8.51 flettes når CI er grønn.

Alle nye utskriftstekster, ordrett. `<dato>` er børsdagen som ISO-dato, `<n>`
og `<m>` er antall aksjer, og `<status>` og `<typen>` er fra feilen.

Fremdriften:

```text
Starter språkmodellen (gemma4:e4b). Første gang etter en omstart kan det ta noen minutter.
Venter fortsatt på språkmodellen, <n> min så langt. Grensen er 10 minutter.
Språkmodellen er klar.
```

Grunnene (står etter «ennå:» i linja under):

```text
språkmodellen ble ikke klar innen 10 minutter
språkmodellen ble ikke klar innen 10 minutter da appen startet
språkmodellen kunne ikke startes: Ollama svarte HTTP <status>
språkmodellen kunne ikke startes: Ollama sluttet å svare
språkmodellen kunne ikke startes (uventet svar)
språkmodellen kunne ikke startes (<typen>)
```

Linja når lastingen feiler, med basen som har kursene (setningen om dagen
står bare når teksten om dagen også venter):

```text
Ingen KI-tekst for børsdagen <dato> ennå: språkmodellen ble ikke klar innen 10 minutter. Ingen rader er skrevet i KI-loggen, og <n> aksjer venter på teksten. Lukk gjerne programmer som bruker mye minne, så språkmodellen får plass. Steget prøves igjen neste gang hentingen kjøres før midnatt, også når den ekte versjonen startes på nytt. Det gir 0 kall til EODHD. Teksten om dagen venter også.
```

Har det blitt en ny børsdag mens modellen ble lastet, kommer i stedet den
vanlige linja som begynner med «KI-teksten stoppet: det er blitt en ny
børsdag», så linja lover ikke «før midnatt» for en dag som ikke kan få rader
(L9).

Ved første henting på dagtid er slutten av linja som før, med det nye rådet:

```text
… kan ikke lages senere, fordi den ikke er inneværende børsdag (AD-7). Kveldens henting lager tekstene for dagens børsdag. Lukk gjerne programmer som bruker mye minne, så språkmodellen får plass.
```

Fremdriftslinja i vinduet fra `src/ki_last.py` (gruppens svar kl. 02:05,
ordrett), når modellen er klar:

```text
Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … ferdig
```

Når den ikke ble klar (to linjer; `<grunn>` er en av grunnene over, eller
«Ollama svarer ikke (kjører den?)», eller «modellen gemma4:e4b er ikke hentet
(ollama pull gemma4:e4b)»):

```text
Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … ikke ferdig
Grunnen: <grunn>. Appen starter likevel, og KI-teksten prøves igjen ved neste henting.
```

Ved en uventet feil er grunnen «en uventet feil (<typen>)», og ved Ctrl+C
«kommandoen ble avbrutt». Kan innstillingene ikke leses, eller kommer en
uventet feil før fremdriftslinja, kommer bare én linje:

```text
KI-innstillingene kunne ikke leses (<typen>). Appen starter likevel.
Språkmodellen ble ikke startet: en uventet feil (<typen>). Appen starter likevel.
```

Forklaringen i `docs/hjelp.md` og som eget avsnitt under «Den lokale
modellen» i `docs/installasjon.md` (tillegget kl. 02:07), ordrett. *Rettet
14.12 (L17 i gjennomgangen):* her sto først «under «Står du fast?»», men
forklaringen ble tatt ut derfra (se «Dokumentene»). Setningen om vinduslinja
er tatt ut til 8.47 (T4).

I `docs/hjelp.md`, spørsmålet og avsnittet:

```text
### Språkmodellen bruker lang tid på å starte.

Første gang språkmodellen starter, tar det noen minutter, fordi den lastes inn i minnet. Har maskinen lite ledig minne, går det tregere; lukk da andre programmer. Hentingen venter i høyst 10 minutter. Blir modellen ikke klar, lages ingen KI-tekst den gangen, og ingen rad skrives, så hentingen prøver igjen neste gang den kjøres samme børsdag, også når den ekte versjonen startes på nytt før midnatt, uten kall til EODHD.
```

I `docs/installasjon.md`, de nye setningene i avsnittet om sjekken under «Den
lokale modellen», og avsnittet etter det:

```text
Så laster den modellen i minnet og venter i høyst 10 minutter, med en linje hvert minutt. Gjør Ollama ikke det, eller blir modellen ikke klar, lages ingen KI-tekst, og utskriften sier hvorfor. Start Ollama, eller lukk programmer som bruker mye minne, og kjør samme kommando igjen samme kveld, før midnatt: da lages tekstene. Den ekte versjonen gjør det også når den startes på nytt.

Første gang språkmodellen starter, tar det noen minutter, fordi den lastes inn i minnet. Har maskinen lite ledig minne, går det tregere; lukk da andre programmer.
```

**«noen minutter» (lav, L17):** kjøringen mot en kopi av basen 14.12 kl.
04:31 målte lastingen til 13,5 s, og den verste målte er 62 s (14.12 kl.
01:53, med 2,3 GB fritt). Teksten sier «noen minutter» fordi svaret kl. 02:05
gir vinduslinja ordrett med de ordene, og dokumentene følger den. Endres de
til målt tid, må linja i `src/ki_last.py` endres med dem; det avgjør gruppen.
README-storyen skal ikke skrive forklaringen en gang til, men lenke til
hjelpen.

**Motstriden (middels, står åpen til gruppen svarer, regel 25):** tillegget
kl. 02:07 sier at forklaringen skal stå «under «Står du fast?»» i
`docs/installasjon.md`, men der er grensen høyst 5 spørsmål (avgjørelsen 16.10
og 22.10 kl. 17:42), og det er 5 fra før. Testene gjøres ikke mildere. Tre
valg:

- **(a)** Slå sammen to av de fem spørsmålene, så det blir plass til
  forklaringen som spørsmål nr. 5. Det endrer «Står du fast?», så avtrykket
  `AVTRYKK_I_KOM_I_GANG` og testene for spørsmålene må rettes.
- **(b)** Høyst 6 spørsmål. Det endrer avgjørelsen fra 16.10 og 22.10, og
  testen for grensen og avtrykket.
- **(c)** Bare utenfor «Står du fast?», som bygget nå: eget avsnitt under «Den
  lokale modellen» i installasjonen, og et spørsmål i `docs/hjelp.md`, som
  «Står du fast?» lenker til. Setningen om vinduet legges inn av 8.47 (T4).

**Kravet holder bare delvis (middels, T5 i gjennomgangen, står åpen til
gruppen svarer, regel 25):** kravet 14.12 kl. 01:52 sier at KI-steget «kjøres
for den siste børsdagen så snart modellen er klar, ved installasjonen og ved
neste start, uten ny henting av kurser». Det holder bare så lenge børsdagen er
inneværende: til midnatt, og i helgen til mandag (se «Når det ikke holder»).
Det holder ikke ved første henting på dagtid, der forrige børsdag bare kan få
rader i den første hentingen, og ikke ved en start neste hverdag. «Oppfyller»
i `epics.md` står derfor som delvis. Ingenting er bygget for det. To valg:

- **(a)** Godta AD-7 som det står: en dag som ikke er inneværende, får ikke
  KI-tekst senere, og utskriften sier det, som nå.
- **(b)** La første henting vente på `src/ki_last.py`: 8.47 kaller kommandoen
  før hentingen også ved første henting, så modellen er lastet når KI-steget
  kommer. Det endrer ikke AD-7, men gjør at første henting sjelden feiler på
  lastingen.

Spørsmål (lave, bygges med forslaget etter den stående regelen 08.12 kl.
21:43): grensen 10 minutter, `keep_alive` 5 minutter (først 30, L2), ventelinja hvert minutt
i hentingen, og kodene 1 og 2 i kommandoen.

## Det som ikke er slått opp

- Loggfila fra kjøringen 14.12 kl. 01:42 hos `readmetest` (ingen tilgang), så
  grunnen i radene der er ikke bekreftet.
- Om Ollama fortsetter å laste modellen når klienten gir opp: ikke i
  dokumentasjonen. Lastingen har derfor én grense, uten nye forsøk i samme
  kjøring.
- Hvilke verdier `keep_alive` godtar utover `5m` og `0`: dokumentasjonen
  nevner bare dem. Lastingen sender nå `5m` (L2).
- Kjøringen mot en kopi av en kopi av basen gjøres av vinduet etter
  byggingen, med skriptet i `.claude/jobs/…/tmp/ki-kopi/kjoer.py`.

*Ferdig 2026-12-14:* flettet i `68854902` (#220) etter gruppens svar kl. 10:50, låst til head-en `085a4836`, med CI grønn i alle fire jobbene (run 49258212925). Tekstene er godkjent, T5 er godtatt (AD-7 står), og T7 er valg (c). Ingen ny migrering. Radene i `docs/kvalitetssikring.md` er ført.
