---
title: 'Story 8.51: KI venter på modellen'
type: 'bugfix'
created: '2026-12-14'
updated: '2026-12-14T02:02'
status: 'draft'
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
   `{"model": ..., "keep_alive": "30m"}`, uten prompt, slik Ollamas
   dokumentasjon sier at en modell lastes. Kallet går i en egen tråd, så
   utskriften kan si at den venter: først «Starter språkmodellen …», så én
   linje hvert minutt, og til slutt «Språkmodellen er klar.». Tallet i
   ventelinja er minuttene vi har ventet, ikke tall fra kildene (regel 16).
   Bare `lokal` har `last`; skytjenestene og de falske modellene i testene
   har den ikke, og `_ikke_klar` kaller den bare når den finnes.
2. **Svarer den ikke innen grensen, eller feiler lastingen,** gir `last` en
   grunn, og steget går som når Ollama ikke svarer i dag: ingen rader skrives
   for dagen, merket `data/ki-modell-klar` slettes, og utskriften sier hvorfor
   og at steget prøves igjen. Grunnene:
   - tidsavbrudd: «språkmodellen ble ikke klar innen 10 minutter»
   - en annen status enn 200 og 404: «språkmodellen kunne ikke startes: Ollama svarte HTTP <status>»
   - 404: den samme grunnen som sjekken gir når modellen ikke er hentet
   - Ollama svarer ikke: den samme grunnen som sjekken gir i dag
   - en annen feil fra `requests`: «språkmodellen kunne ikke startes (<typen>)»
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
- **`keep_alive` "30m" på lastingen.** Modellen må ligge inne fra lastingen
  til første tekst, mens grunnlaget regnes (sekunder). Hver tekst etterpå
  sender ingen `keep_alive`, så Ollamas standard på 5 minutter gjelder fra
  siste tekst, som før. 30 minutter er bare en sikker margin før første tekst.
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
  s, gir tidsavbrudd og stopper resten. Det står som et åpent punkt for 8.47,
  som eier startskriptene og jobben.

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

## Startskriptene

Ingenting trengs i startskriptene for at 1–2 virker: `Tilby-KI` starter Ollama
før hentingen, og hentingen venter selv på modellen. For 8.47, som eier
skriptene, beskrives bare:

- Linja `Henter kurser. Er alt hentet, brukes ingen kall.` (start.ps1 302)
  kommer før «Starter språkmodellen …». Ventetiden er nå synlig i linjene fra
  hentingen, så den trenger ingen endring.
- Kveldsjobbens grense på 1 time og verste tilfelle på 58 minutter (over).

## Akseptkriteriene

- Før første tekst sendes ett `POST /api/generate` med bare modellen og
  `keep_alive` "30m", med en egen grense på 600 s, etter `/api/tags`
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

Eldre tester som teller kallene til `/api/generate` (`OllamaEtterManus` i
`test_tomt_svar_10_15.py`), regner ikke med lastingen. De rettes så de bare
teller kall med en prompt, fordi lastingen ikke er en tekst.

## Dokumentene

- `src/ki_lokal.py` og `src/ki_tekst.py`: docstringene om sjekken.
- `docs/installasjon.md` (levende, regel 19): avsnittet om sjekken under «Den
  lokale modellen», som sier at hentingen først sjekker at Ollama svarer.
- `docs/hjelp.md` og README nevner ikke sjekken eller tidsfristen, og endres
  ikke.
- `_bmad-output/planning-artifacts/epics.md` og `sprint-status.yaml` får 8.51.

## Til gruppen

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
språkmodellen kunne ikke startes: Ollama svarte HTTP <status>
språkmodellen kunne ikke startes (<typen>)
```

Linja når lastingen feiler, med basen som har kursene (setningen om dagen
står bare når teksten om dagen også venter):

```text
Ingen KI-tekst for børsdagen <dato> ennå: språkmodellen ble ikke klar innen 10 minutter. Ingen rader er skrevet i KI-loggen, og <n> aksjer venter på teksten. Lukk gjerne programmer som bruker mye minne, så språkmodellen får plass. Steget prøves igjen neste gang hentingen kjøres før midnatt, også når appen startes på nytt. Det gir 0 kall til EODHD. Teksten om dagen venter også.
```

Ved første henting på dagtid er slutten av linja som før, med det nye rådet:

```text
… kan ikke lages senere, fordi den ikke er inneværende børsdag (AD-7). Kveldens henting lager tekstene for dagens børsdag. Lukk gjerne programmer som bruker mye minne, så språkmodellen får plass.
```

Spørsmål (lave, bygges med forslaget etter den stående regelen 08.12 kl.
21:43): grensen 10 minutter, `keep_alive` 30 minutter og ventelinja hvert
minutt.

## Det som ikke er slått opp

- Loggfila fra kjøringen 14.12 kl. 01:42 hos `readmetest` (ingen tilgang), så
  grunnen i radene der er ikke bekreftet.
- Om Ollama fortsetter å laste modellen når klienten gir opp: ikke i
  dokumentasjonen. Lastingen har derfor én grense, uten nye forsøk i samme
  kjøring.
- Hvilke verdier `keep_alive` godtar utover `5m` og `0`: dokumentasjonen
  nevner bare dem. "30m" har samme form som `5m`.
- Kjøringen mot en kopi av en kopi av basen gjøres av vinduet etter
  byggingen, med skriptet i `.claude/jobs/…/tmp/ki-kopi/kjoer.py`.
