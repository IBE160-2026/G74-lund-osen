---
title: 'Story 2.28, del 3: Vinduet over kl. 22, én henting av gangen, og nattkjøringen'
type: 'feature'
created: '2026-12-27'
updated: '2026-12-28T15:34'
status: 'review'
route: 'dispatch'
baseline_commit: 'ae41e851'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28-siste-boersdag-naar-appen-aapnes.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28b-kallene-og-tekstene.md'
  - '{project-root}/start/start.ps1'
  - '{project-root}/start/kveldshenting.ps1'
  - '{project-root}/start/legg-inn-kveldshentingen.ps1'
  - '{project-root}/src/fetch_prices.py'
  - '{project-root}/src/dagen_ferdig.py'
  - '{project-root}/src/omsetning.py'
  - '{project-root}/docs/installasjon.md'
---

Skrevet 27.12 (`date`, se `updated`) på grenen `story-2-28-del-3` i worktreen
`G74-lund-osen-2-28-del3`, fra `origin/main` (`ae41e851`, etter at PR #260 med del 2 er
flettet). Oppgaven er gruppens melding 27.12 kl. 19:20.

**Status: draft.** Spørsmålene nederst er ikke besvart. Ingen tester og ingen kode før
gruppen har svart. Basen, `data/` og `.env` er ikke lest, og ingen API-kall er gjort.

*Lagt til 2026-12-27 (gruppens svar kl. 20:15):* status er ready-for-dev. Svarene står under
«Svarene 27.12 kl. 20:15». Bygges med testene først, én commit per krav.

Denne fila gjelder AK2, AK3 (to hentinger samtidig), ECH3 fra gjennomgangen av del 1 og
oppsettet av nattkjøringen (AK13) i
[spesifikasjonen for 2.28](spec-2-28-siste-boersdag-naar-appen-aapnes.md), som står urørt.
Akseptkriteriene her heter C1–C12, så de ikke blandes med AK1–AK14 der eller B1–B9 i
[del 2](spec-2-28b-kallene-og-tekstene.md).

## Det som er gjort i del 1 og del 2

Fra svaret 21.12 kl. 22:07 (`docs/ai-prompts/2026-12-21.md`):

- **Del 1, hentingen** (PR #258): AK1, AK3 (ingen henting når dagen alt er hentet), AK4,
  AK7–AK11 og AK13 (samme vei som morgenen), og AD-7. Hentingen kl. 02:15 er alt testet i
  `tests/test_siste_boersdag_2_28.py` (644–), med klokka stilt om vinteren og om sommeren.
  Python-delen av nattkjøringen er altså ferdig. Det som mangler, er jobben som starter den.
- **Del 2, kallene og tekstene** (PR #260): AK5, AK6, AK12 og AK14, kvotefila
  `data/db/kvote.json` og `docs/hjelp.md`. Del 2 sier selv at «ECH3 (to morgenstarter
  samtidig), AK2 og nattkjøringen hører til del 3».

## Slik virker det i dag (slått opp på `ae41e851`)

- **Vinduet henter bare ved start.** `start/start.ps1` 426 kjører `fetch_prices.py` én
  gang, før webserveren. Så venter vinduet på webserveren med `$server.WaitForExit()`
  (463). Står appen åpen over kl. 22, henter ingenting før kveldsjobben eller neste start.
- **To hentinger samtidig kan begge bruke kall.** Filvakten sjekker kursfila før kallene,
  men fila skrives først etter kallene, med modus `"x"` (`src/fetch_prices.py` 2442).
  Starter to hentinger samtidig, leser begge `/api/user` før den andre har brukt noe, og
  begge henter. Den andre får `FileExistsError` når den skal lagre: «Da er kallene brukt
  og ingenting lagret» (docstringen i `kjoer`, 2005–2010). Med en full liste er det 19 + 19
  kall, og kall 21 og videre trekker fra bonuskvoten uten å stoppe (regel 15). Det er ECH3
  i gjennomgangen av del 1: to vinduer som startes samtidig om morgenen. Det samme kan
  skje når vinduet henter kl. 22 og kveldsjobben starter kl. 22:15 (C1–C3).
- **Lista over Oslo Børs** har alt et vern: fila åpnes med `"xb"` før `/api/user` og
  kallet, så to samtidig gir ett kall (1246–1260).
- **Kveldsjobben** går kl. 22:15, 22:45, 23:15 og 23:45 (`start/legg-inn-kveldshentingen.ps1`
  47–55), med `StartWhenAvailable = $false` (58), `LogonType Interactive` (59) og
  `MultipleInstances IgnoreNew` (56). Testene krever de fire tidene og at `-WakeToRun`
  ikke står i skriptet (`tests/test_kveldshenting.py` 174 og 180).
- **`WakeToRun` gjelder hele jobben.** Det er en parameter til
  `New-ScheduledTaskSettingsSet`, ikke til `New-ScheduledTaskTrigger` (slått opp 27.12 med
  `Get-Command` i Windows PowerShell). En nattkjøring med `WakeToRun` i samme jobb ville
  altså også vekke PC-en til kveldskjøringene.
- **Kveldsskriptet** (`start/kveldshenting.ps1`) flytter arbeidskopien til siste commit på
  origin/main før midnatt samme dato (128–153), sjekker dagen med `src/dagen_ferdig.py`,
  starter Docker og Ollama ved behov, henter og kjører `--maal-omsetning` (300–313).
- **Målingen om natta:** på en børsdag kl. 02:15 mangler inneværende børsdag kursen, så
  målingen venter med 0 kall (`src/omsetning.py` 615–620). Natt til lørdag, søndag og en
  helligdag finnes inneværende børsdag, og målingen bruker det døgnets kall.
- **Hentingen migrerer basen** (AD-16): `aapne_base` kjører migreringene som standard
  (`src/lagring_sqlite.py` 107–110), og hentingen bruker den, for eksempel i
  `ta_i_bruk_oenskene` og `regn_signalet_i_ettertid` (`src/fetch_prices.py` 1654 og 1847).
- **`src/dagen_ferdig.py`** leser basen bare for lesing, uten nøkkel og uten kall, og gir
  kode 0 med `FERDIG` når inneværende børsdag har kurser, vurderinger, indeksen og
  KI-tekstene.

## Løsningen

### 1. Vinduet over kl. 22 (AK2)

- I den ekte versjonen venter vinduet med en løkke som ser på webserveren og klokka, i
  stedet for `$server.WaitForExit()` uten tidsgrense.
- Første gang klokka er kl. 22 eller senere på en dato, kjører vinduet
  `uv run --no-sync python src/dagen_ferdig.py`. Gir den `FERDIG`, gjøres ingenting mer den
  datoen. Ellers kjører vinduet `uv run python src/fetch_prices.py` én gang, med
  `Kjoer-Steg` og utskriften i `data/start.log`, som ved start.
- Hentingen avgjør selv børsdagen, tidskontrollen og kvoten, slik den gjør ved start.
  PowerShell får ingen egen kalender.

### 2. Én henting av gangen (AK3 og ECH3)

- Hver kjøring som kan bruke kall, tar en lås før den første lesingen av `/api/user`, og
  slipper den når den er ferdig.
- Låsen er en fil ved siden av basen, `data/db/henting.laas`, fordi Docker bare deler den
  mappa (som `kvote.json` i del 2). Fila låses med operativsystemets fillås
  (`msvcrt.locking` på Windows, `fcntl.flock` ellers). Den slippes også når prosessen
  stopper eller krasjer, så det er ingen gammel lås å rydde.
- Finner en kjøring låsen tatt, bruker den 0 kall og sier det i én linje.

### 3. Nattkjøringen (AK13)

- Et skript legger inn en jobb som kjører `start\kveldshenting.ps1` i samme arbeidskopi
  kl. 02:15 lokal tid hver dag, med `WakeToRun`. Skriptet installeres ikke i del 3.
  Gruppen installerer det etter prøven (svaret 21.12 kl. 21:52).
- Hvor det legges inn, og hvilken commit natta kjører, er spørsmål 1 og 2.

## Akseptkriteriene

- **C1 (låsen):** `kjoer` (med nytt forsøk og indeksen alene), hentingen av lista over Oslo
  Børs og målingen tar låsen før første lesing av `/api/user`. Er den tatt, leser
  kjøringen ikke `/api/user`, gjør ingen kall, skriver verken kursfil eller `kvote.json`,
  og sier i én linje at en annen henting kjører. Koden er spørsmål 4.
- **C2 (låsen slippes):** etter en kjøring som er ferdig, som feiler eller som stoppes med
  et unntak, kan neste kjøring ta låsen. En prosess som blir drept, holder den ikke.
- **C3 (ingen lås uten base):** fila lages i mappa til basen, aldri i `data/` utenfor den.
  En test med basen under `tmp_path` får fila der. Demoen henter aldri og tar ingen lås.
- **C4 (vinduet venter):** i den ekte versjonen venter vinduet i en løkke, for eksempel
  hvert minutt. Stopper webserveren, gir vinduet samme melding som i dag (`start.ps1` 465).
  Demoen venter som før.
- **C5 (én gang per kveld):** første gang klokka er kl. 22 eller senere på en dato, kjører
  vinduet `dagen_ferdig.py` én gang, og `fetch_prices.py` én gang hvis dagen ikke er
  ferdig. Datoen merkes også når hentingen feiler. Da gjør kveldsjobben nye forsøk som
  før. Ble appen startet kl. 22 eller senere, regnes hentingen ved start som kveldens.
  Står vinduet åpent over midnatt, gjelder neste dato fra kl. 22.
- **C6 (teksten i vinduet):** vinduet skriver en kort linje, uten tall fra kildene.
  Forslag: «Kl. 22: henter dagens kurser … ferdig» og så «Last siden på nytt i
  nettleseren.» Feiler hentingen: «Dagens kurser ble ikke hentet nå. Loggfila: …». Kjører
  en annen henting, sier vinduet det (spørsmål 4). Ordlyden er spørsmål 7.
- **C7 (AD-10):** webserveren starter ingen henting og gjør ingen nettkall. `src/app.py`
  endres ikke for del 3.
- **C8 (nattkjøringen):** jobben kjører `start\kveldshenting.ps1` med `-Hovedkopi`, som
  kveldsjobben, kl. 02:15 lokal tid hver dag. `StartBoundary` står uten Z, som i
  `legg-inn-kveldshentingen.ps1` 52, så det er 02:15 hele året. Jobben har `WakeToRun`,
  `StartWhenAvailable = $false`, `LogonType Interactive`, `MultipleInstances IgnoreNew`
  og `ExecutionTimeLimit` på 1 time.
- **C9 (kveldsjobben er uendret):** `legg-inn-kveldshentingen.ps1` gir fortsatt 22:15, 22:45,
  23:15 og 23:45 uten `WakeToRun`, og testene i `tests/test_kveldshenting.py` står urørt.
- **C10 (å ta bort):** nattkjøringen kan tas bort med et skript, som kveldsjobben med
  `start\ta-bort-kveldshentingen.ps1`.
- **C11 (dokumentene):** `docs/installasjon.md` får en del om nattkjøringen: hvordan den
  legges inn og tas bort, at PC-en bare vekkes fra dvale når strømplanen tillater
  vekketidtakere, og at en PC som er slått av eller ikke er logget inn, ikke vekkes. Da
  henter snarveien om morgenen. Del 3 endrer ingen innstillinger for strøm og dvale.
  `docs/hjelp.md` («Når kan jeg hente?» og «Kan hentingen gå av seg selv hver kveld?»)
  sier at vinduet henter én gang etter kl. 22. Linja om `start/` i README-en nevner
  nattkjøringen (regel 19). `prd-endringslogg.md` får en linje hvis FR-401 endres.
  `epics.md`, `sprint-status.yaml` og statusen i spesifikasjonen for 2.28 følger med.
- **C12 (rammene):** ingen test går på nett, kaller en modell eller skriver utenfor
  `tmp_path` (AD-8, regel 22). Ingen test legger inn en jobb i Oppgaveplanlegger. Ingen
  migrasjon.

## Testene (skrives først, når spørsmålene er besvart)

- **Ny fil** `tests/test_vinduet_og_nattkjoeringen_2_28c.py`.
- **Låsen (C1–C3):** med basen under `tmp_path`, en falsk kilde og en falsk `les_kvote`:
  med låsen holdt av en annen prosess gir `kjoer`, nytt forsøk, indeksen alene, lista over
  Oslo Børs og målingen 0 kall, ingen lesing av kvoten og ingen `kvote.json`. Etter en
  vanlig kjøring, en feil og et unntak tar neste kjøring låsen. En prosess som blir drept
  med låsen, slipper den. Hver sjekk prøves med en mutant, som i 1.6 og 2.3c.
- **Vinduet (C4–C6):** funksjonen som avgjør om kvelden skal sjekkes, hentes ut av
  `start.ps1` og kjøres med klokka stilt, som testene i `tests/test_dobbeltklikk.py`
  (877–): kl. 21:59 nei, kl. 22:00 ja, samme dato igjen nei, neste dato kl. 22:00 ja, startet
  kl. 22:30 nei. Løkka prøves med en falsk `uv`: `FERDIG` gir ingen henting, kode 1 gir
  én, og en henting som feiler, gir ikke en til samme dato. Demoen har ingen løkke som
  henter. Bare på Windows, som de andre testene for `start.ps1`.
- **AD-10 (C7):** `src/app.py` importerer verken `fetch_prices` eller `subprocess`.
- **Nattkjøringen (C8–C10):** skriptet leses som tekst og kjøres med falske
  `Register-ScheduledTask` og `New-ScheduledTask*`, som testene for
  `legg-inn-kveldshentingen.ps1`: 02:15 uten Z, `WakeToRun`, `StartWhenAvailable = $false`,
  `Interactive`, `IgnoreNew`, eget navn og samme `kveldshenting.ps1`.
- **Dokumentene (C11):** setningene i `docs/installasjon.md` og `docs/hjelp.md`, og
  `tests/test_readme.py` for lenkene.
- **Avtrykkene** i `tests/test_docker.py` regnes på nytt etter endringene i `src/` og
  `start/`, som i del 2.

## Det som ikke endres

- Oppgaveplanlegger: ingenting legges inn, endres eller tas bort.
- Kveldsjobbens tider og innstillinger: `start/legg-inn-kveldshentingen.ps1` er urørt.
- `G74-lund-osen-jobb`, hovedmappa, appmappa, `data/`, `.env` og `ose.db`.
- Innstillingene for strøm og dvale på maskinen. `WakeToRun` virker bare der strømplanen
  alt tillater vekketidtakere.
- `TIDSGRENSE`, `SISTE_KJOERING`, bonuskvoten (hentingen bruker den aldri), AD-6, AD-7 og
  AD-10.
- Når ønskene tas i bruk (svar 2a), og tekstene fra del 2, som aldri nevner nattkjøringen.
- Demoen og `start/start.sh` (spørsmål 6).

## Svarene 27.12 kl. 20:15

| Spørsmål | Svar | Hva det betyr |
|---|---|---|
| 1. Hvor nattkjøringen legges inn | **a** | Egen jobb. `start/legg-inn-nattkjoeringen.ps1` og `start/ta-bort-nattkjoeringen.ps1` legges i `start/`, men installeres ikke. Oppgaveplanlegger røres ikke |
| 2. Hvilken commit natta kjører | **b** | Bryteren `-Natt` i `kveldshenting.ps1` bruker midnatt dagen før. Uten `-Natt` gjør skriptet nøyaktig det samme som i dag, og en test viser det, skrevet før koden |
| 3. Målingen om natta | **a** | Som i dag. Ingen endring |
| 4. Koden ved låst henting | **b** | En egen kode, `KODE_EN_ANNEN_HENTER`. Kveldsloggen får én linje, og vinduet sier «En annen henting kjører nå. Appen åpnes med det som er hentet før.» |
| 5. Vinduet etter dvale | **a** | Bare kl. 22. Henting om morgenen etter dvale føres i `issues.md` |
| 6. `start.sh` | **a** | Bare `start.ps1`. `start.sh` føres i `issues.md` |
| 7. Ordlyden i vinduet | **ja** | Forslaget i C6 |

*Åpent punkt til svar 4b (slått opp 27.12 etter svaret):* `src/fetch_prices.py` 356–357 har
alt `KODE_NOEKKEL_AVVIST = 5` og `KODE_NOEKKEL_USJEKKET = 6`, og `fetch_prices.py
--sjekk-noekkel` avslutter med dem (3210–3233). Utkastet sa at kodene er 0–4. Det gjaldt
hentingen, men ikke hele programmet. Kode 5 ville altså bety to ting for `fetch_prices.py`.
Neste ledige kode er 7. Spørsmålet er lagt fram for gruppen, og verdien settes etter svaret.

*Besvart 27.12 kl. 20:24:* kode 7, fordi 5 og 6 er i bruk. `KODE_EN_ANNEN_HENTER = 7` står i
`src/hentelaas.py`, og `fetch_prices.py` og `start.ps1` (`$KodeEnAnnenHenter`) har samme verdi.
Om kvelden sier vinduet «En annen henting kjører nå. Last siden på nytt i nettleseren når den
er ferdig.» (gruppens svar kl. 20:53).

## Spørsmålene

**1. Hvor legges nattkjøringen inn?**

Spesifikasjonen for 2.28 sier at den legges inn i `start/legg-inn-kveldshentingen.ps1`.
`WakeToRun` gjelder hele jobben, og `Register-ScheduledTask -Force` (61) erstatter jobben.
En ny utløser i samme jobb ville gi kveldskjøringene `WakeToRun` når jobben legges inn på
nytt, og testene i `tests/test_kveldshenting.py` 174 og 180 måtte endres.

- **a)** En egen jobb, «OSE Signal nattkjøring», lagt inn av et nytt skript
  `start/legg-inn-nattkjoeringen.ps1` og tatt bort med `start/ta-bort-nattkjoeringen.ps1`.
  Kveldsjobbens skript og tester er urørt.
- **b)** En ny utløser i `legg-inn-kveldshentingen.ps1`, som spesifikasjonen sier.
  Kveldskjøringene får da også `WakeToRun`.

*Anbefaling:* a. Da endres verken kveldsjobbens tider eller innstillinger. Linja i
spesifikasjonen for 2.28 får en Rettet-linje.

**2. Hvilken commit kjører nattkjøringen?**

`kveldshenting.ps1` flytter arbeidskopien til siste commit før midnatt samme dato
(128–153). Kl. 02:15 er det midnatt for den nye datoen. Det som ble flettet i går, går da
kl. 02:15 i stedet for kl. 22:15 i kveld. Har main fått en ny migrasjon, migrerer hentingen
`ose.db` om natta (AD-16), før basen er kopiert på dagtid (regel 26).

- **a)** Som kveldsjobben. `kveldshenting.ps1` er urørt.
- **b)** En ny bryter, `-Natt`, i `kveldshenting.ps1`, som bruker midnatt dagen før. Natta
  kjører da samme commit som kvelden før. Uten bryteren gjør skriptet det samme som i dag,
  men fila kveldsjobben kjører fra main, endres.

*Anbefaling:* b, så en ny migrasjon aldri kommer om natta. Men b endrer
`kveldshenting.ps1`, og meldingen sier «Ikke rør kveldsjobben». Derfor spør vi.

**3. Skal nattkjøringen måle omsetning?**

Kveldsskriptet kjører `--maal-omsetning` etter hentingen. På en børsdag kl. 02:15 venter
målingen med 0 kall (`omsetning.py` 615–620). Natt til lørdag, søndag og en helligdag måler
den med det døgnets kall. Lørdagsmålingen (2.20) går da kl. 02:15 i stedet for om kvelden,
med det samme døgnets kall i GMT.

- **a)** Ja, som i dag. Ingen endring.
- **b)** Nei. Det krever en bryter i `kveldshenting.ps1` (som i 2b).

*Anbefaling:* a.

**4. Hvilken kode gir en kjøring som finner låsen tatt?**

Kodene er 0–4 (docstringen i `kjoer`). `kveldshenting.ps1` gir koden videre (337–342), og
`start.ps1` 427 sier «Kursene ble ikke hentet» ved alt som ikke er 0.

- **a)** Kode 1, som filvakten. Vinduet sier det samme som i dag.
- **b)** En ny kode 5 (*rettet 27.12, svaret kl. 20:24: kode 7*), `KODE_EN_ANNEN_HENTER`. Kveldsloggen får én linje om den, som for kode 4,
  og vinduet sier «En annen henting kjører nå. Appen åpnes med det som er hentet før.»

*Anbefaling:* b. Da ser ikke en vanlig dobbeltstart ut som en feil.

**5. Skal vinduet hente om morgenen etter dvale?**

Står vinduet åpent mens PC-en sover om natta, mangler forrige børsdag om morgenen, og
vinduet henter ikke før kl. 22. Da får forrige børsdag bare signalet i ettertid.

- **a)** Nei, bare kl. 22, som AK2. Nattkjøringen dekker natta når den er installert.
- **b)** Ja, én gang når datoen har skiftet og kvoten er nullstilt (kl. 01 om vinteren, kl. 02
  om sommeren), som en ny start.

*Anbefaling:* a i del 3, og b føres i `issues.md` som en egen sak.

**6. Gjelder del 3 også `start/start.sh` på Mac?**

AK2 nevner bare `start.ps1`. `start.sh` venter på webserveren på samme måte.

- **a)** Bare `start.ps1`. `start.sh` føres i `issues.md`.
- **b)** Begge.

*Anbefaling:* a. Låsen i Python gjelder uansett begge.

**7. Ordlyden i vinduet (C6).** Ja til forslaget, eller en annen ordlyd?

## Gjennomgangen av del 3

*Gjort 27.12, ferdig kl. 21:26:* gjennomgangen hadde fire roller, som for del 1 og del 2, alle i én agent som bare leste: blind leser BL, kanttilfeller ECH, testene TH og spesifikasjonen AK. Den leste diffen mot `ae41e851` på `5d012f0d`, denne spesifikasjonen, koden og dokumentene, uten git, pytest, PowerShell, nett, `data/` eller `.env`. Den fant 0 høy, 4 middels og 17 lave funn. Agenten fant ingen vei til kall forbi låsen, og ingen test legger inn en ekte jobb. Funnene på middels venter på gruppen (regel 25), og de lave er ført i `issues.md` (den faste regelen 27.12 kl. 19:20). `uv run pytest --dokumentene` ga 6512 passed og 29 skipped på `5d012f0d`.

| ID | Grad | Funn | Utfall |
|---|---|---|---|
| BL1 | middels | `Kjoer-Steg` skriver «… feilet» før beskjeden ved kode 7, både ved start og om kvelden (`start/start.ps1` 267, 435–436, 502–504). Det går mot grunnen til 4b og svaret kl. 20:53 om én beskjed | Rettet med testene først (svaret kl. 22:47) |
| ECH1 | middels | Første natt etter fletting kjører skriptet fra commiten kvelden før, som ikke kjenner `-Natt`. PowerShell stopper ved bindingen før loggen, og natta henter ikke (`start/legg-inn-nattkjoeringen.ps1` 41 og 52, `start/kveldshenting.ps1` 40–48) | Setningen i installasjonen, og legg-inn-skriptet stopper uten `[switch]$Natt`, med testene først (svaret kl. 22:47) |
| AK1 | middels | 4b sier at kveldsloggen får én linje for kode 7, som for kode 4. `kveldshenting.ps1` har ingen slik linje, og testen for 2b (sha256 av skriptet uten Natt-linjene) hindrer den. 2b og 4b kolliderer | Godtatt: linja fra Python er nok, og 2b står (svaret kl. 22:47) |
| AK2 | middels | FR-401 i `prd.md` er ikke endret: steg 6 kjøres ikke ved kode 7, og vinduet kl. 22 og nattkjøringen er ikke nevnt. `prd-endringslogg.md` har ingen linje | FR-401 i `prd.md` og en linje i `prd-endringslogg.md` (svaret kl. 22:47) |
| BL2 | lav | Kode 3 og 4 om kvelden gir «Dagens kurser ble ikke hentet nå» i stedet for «Last siden på nytt» | Føres i `issues.md` |
| BL3 | lav | Linja ved kode 7 sier «Den andre henter det som mangler», også når målingen eller `--hent-boerslista` holder låsen | Føres i `issues.md` |
| BL4 | lav | `docs/installasjon.md` 393 («Start den ikke mens jobben kjører») og «?»-teksten i `docs/hjelp.md` 276 nevner verken låsen eller nattkjøringen | Føres i `issues.md` |
| BL5 | lav | «Kl. 22: henter dagens kurser» står også i helgen, da forrige børsdag hentes. Ordlyden er godkjent i svar 7 | Føres i `issues.md` |
| BL6 | lav | Kode 7 og nattkjøringen mangler i kommentaren øverst i `kveldshenting.ps1`, i linjene «Kveldshentingen starter» og «Jobben går fra neste kveld», og i docstringene til `hent_boerslista_kommando` og `maal_omsetning` | Føres i `issues.md` |
| ECH2 | lav | Hentingen kl. 22 kjører `uv run` med synkronisering mens webserveren bruker `.venv` | Føres i `issues.md` |
| ECH3 | lav | `Dagen-Er-Ferdig` og `Kjoer-Steg` venter uten tidsgrense, så løkka og beskjeden i C4 kan vente | Føres i `issues.md` |
| ECH4 | lav | Natta sommertiden begynner, finnes ikke kl. 02:15 lokal tid. Det er ikke slått opp hva Oppgaveplanlegging gjør da | Føres i `issues.md` |
| ECH5 | lav | Henter vinduet fra kl. 22, starter kveldsjobben Docker Desktop og Ollama og får så kode 7, også for målingen | Føres i `issues.md` |
| TH1 | lav | Grenen der låsfila ikke kan åpnes (`src/hentelaas.py`, `sys.exit(1)`), er ikke testet | Føres i `issues.md` |
| TH2 | lav | Demovernet foran låsen er bare testet for `kjoer`, ikke for målingen og lista | Føres i `issues.md` |
| TH3 | lav | Mutasjonen `$linjer.Count -eq 1` → `-ge 1` i `Dagen-Er-Ferdig` overlever | Føres i `issues.md` |
| TH4 | lav | Testene bytter ut `Kjoer-Steg`, så linja «… ferdig/feilet» og løkka prøves bare som tekst | Føres i `issues.md` |
| TH5 | lav | `_tre_commits` kan feile rundt midnatt, fordi tiden leses i Python og midnatt i PowerShell | Føres i `issues.md` |
| TH6 | lav | `Dagen-Er-Ferdig` lager midlertidige filer i `%TEMP%`, utenfor `tmp_path`. De slettes i `finally` | Føres i `issues.md` |
| AK3 | lav | 5a og 6a sto ikke i `issues.md` | Ført i `issues.md` 27.12 |
| AK4 | lav | «Indeksen alene» med låsen tatt har ingen egen test, og løkka er prøvd med falske funksjoner, ikke med en falsk `uv` | Føres i `issues.md` |

*Svaret 27.12 kl. 22:47 (regel 25):* BL1 rettes som foreslått, med testene først: `Kjoer-Steg` sier «venter på en annen henting» ved kode 7. ECH1: setningen i installasjonen, og `legg-inn-nattkjoeringen.ps1` stopper før `Register-ScheduledTask` med en tydelig melding når `kveldshenting.ps1` i arbeidskopien ikke har `[switch]$Natt`, med testen først. AK1 godtas: linja fra Python er nok, og 2b står. AK2: FR-401 i `prd.md` og én datert linje i `prd-endringslogg.md`. Commitene står i PR-en.

*Rettet 2026-12-28 (story 8.57, gruppens svar kl. 12:22):* ved kode 7 sier `Kjoer-Steg` «stoppet: en annen henting kjører», og linja fra Python lover ikke lenger at den andre henter det som mangler. Kode 4 gir «ferdig» og kode 3 «ferdig, men hovedindeksen mangler».
