---
title: 'Story 8.47: Installasjonen uten hjelp'
type: 'feature'
created: '2026-12-13'
updated: 2026-12-14T21:14
status: 'done'
route: 'dispatch'
baseline_commit: '9edb24a9'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-13.md'
  - '{project-root}/docs/ai-prompts/2026-12-14.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-3-7-snarveien-spoer-foer-nettleseren.md'
  - '{project-root}/docs/installasjon.md'
  - '{project-root}/docs/brukertest.md'
---

Skrevet 13.12 kl. 22:30 og skrevet om 14.12 kl. 00:23 (`date`) på grenen
`story-8-47-installasjonen-uten-hjelp` i worktreen `G74-lund-osen-8-47`.
Byggingen stoppet 13.12 kl. 22:37 etter svaret kl. 22:38. Svaret 14.12
kl. 00:12 trakk det tilbake, og grenen er tatt opp igjen der den stoppet og
lagt oppå `origin/main` (`9edb24a9`). Tilleggene kl. 00:12 og 00:13 går foran
oppdraget kl. 21:55 der de er uenige.

**Ingen pytest før vinduet sier fra.** Rekkefølgen i natt er 8.44, 8.45, 8.46,
8.48 og så 8.47. Bare ruff, `py_compile` og PowerShell-parsing uten å kjøre
(`[System.Management.Automation.Language.Parser]::ParseFile`) er kjørt før
det. Testene står i en egen commit før rettingen, og **den røde kjøringen
tas når vinduet gir beskjed**. Startskriptene er ikke kjørt, Ollama og Gemma
er ikke installert, ingen snarvei er laget på denne maskinen, den ekte
versjonen er ikke startet, og ingen EODHD-kall er brukt. Basen, kveldsjobben
og databasekopiene er ikke rørt.

**Flettingen** (tillegget kl. 00:12, steg 3, og svaret kl. 00:28): 8.47 flettes bare hvis gruppen
har tatt prøven på sjekklista under før kl. 18 mandag 14.12 og sagt ja. Ellers
flettes den ikke, dagens installasjon leveres, og funnene står som «funnet,
ikke rettet» i `docs/brukertest.md`. Før flettingen tas én runde med fire
roller (regel 25), og flettingen låses til head-en når CI er grønn
(oppdraget kl. 21:55, steg 3).

## Storyen

Som **bruker uten teknisk kompetanse** vil jeg laste ned OSE Signal,
dobbeltklikke én gang og få appen åpnet i nettleseren, med KI-teksten på og en
snarvei på skrivebordet, uten å svare på spørsmål underveis og uten at andre
vinduer enn OSE Signal og nettleseren åpner seg, så jeg kan installere og
starte appen uten hjelp.

## Grunnlaget

| Kilde | Hva den avgjør |
|---|---|
| Gruppens instruksjon 13.12 kl. 21:55, steg 0–3 (`docs/ai-prompts/2026-12-13.md`, «Kl. 21:55: 8.47, installasjonen uten hjelp») | Oppdraget. Steg 2 er endringene, steg 3 er arbeidsmåten. |
| Gruppens svar 14.12 kl. 00:12, steg 0–3 (`docs/ai-prompts/2026-12-14.md`, «Kl. 00:12: 8.47 bygges likevel, samlet») | Beskjedene kl. 22:38 og 22:45 om å droppe 8.47 er trukket tilbake. Alt automatisk, Ollama bare for brukeren og uten administratorrettigheter hvis installasjonsprogrammet støtter det, demoen henter ikke Gemma, én linje om nøkkelen, begge snarveiene uten spørsmål, adressen med navn og lenken uten adressen, fanen «OSE Signal». **Går foran** kl. 21:55 der de er uenige. |
| Gruppens ønske 14.12 kl. 00:13, steg 0–1 (samme dagsfil, «Kl. 00:13: tillegg til 8.47, Ollama uten vindu») | Ollama åpner ingen vinduer, verken under installasjonen, når appen starter eller når Windows starter, og startes skjult bare når appen trenger den. |
| Gruppens svar 14.12 kl. 00:28, steg 0–1 («Svar på funnene om Gemma», instruksjonen i `ose-vindu`, føres i dagsfila av vinduet) | Ingen Gemma for Mac i 8.47, og README-en sier det. 8.47 sjekker ledig plass før hentingen, og appen starter uten KI og prøver igjen neste gang når plassen mangler eller hentingen feiler. Plassen Ollama og Gemma tar, måles ved prøven mandag, og README-en bruker det målte tallet. |
| `docs/brukertest.md`, «Brukertesten av installasjonen 13.12» (`68f35223` på main, og Rettet-linja 14.12 på grenen) | Funnene med gruppens ord, og forslagene som mulig videre arbeid. |
| Ollamas dokumentasjon, kildekoden til installasjonsprogrammet og Inno Setups dokumentasjon | Under «Kildene om Ollama». |
| `spec-3-7-snarveien-spoer-foer-nettleseren.md` (BH8 og ECH9) | At installasjonen starter Ollama-appen, er ført der 12.11. |
| `start/start.ps1`, `start/start.sh`, `start/ki-modell.ps1`, `start/snarvei.ps1`, `start/frist.ps1` på `9edb24a9` | Spørsmålene, pausene og fristene i dag (tabellene under). |

### Funnene fra brukertesten av installasjonen 13.12

Funnene står med gruppens ord i `docs/brukertest.md`, under «Brukertesten av
installasjonen 13.12»: J og Enter var uklart, 30 sekunder var for kort, for
mange valg og spørsmål («man stopper opp»), Gemma åpnet seg i et eget vindu,
og det var ikke forståelig å trykke på adressen. Ingenting som kan kjenne
testpersonen igjen, er ført.

## Kildene om Ollama

Lest 14.12 kl. 00:18–00:21 (`date`) med `curl` fra GitHub og jrsoftware.org.
Sitatene er ordrette.

### Ollamas dokumentasjon

1. **Windows** — https://docs.ollama.com/windows, kilden
   https://github.com/ollama/ollama/blob/main/docs/windows.mdx (siste endring
   25.06.2026, `f22ec2ec`).
   - Om administratorrettigheter: «The Ollama install does not require
     Administrator, and installs in your home directory by default.» og, om
     `OllamaSetup.exe`: «It installs in your account without requiring
     Administrator rights.»
   - Om plassen: «You'll need at least 4GB of space for the binary install.»
   - Det eneste valget for installasjonsprogrammet som står der, er mappa:
     `OllamaSetup.exe /DIR="d:\some\location"`.
   - Etter installasjonen: «After installing Ollama for Windows, Ollama will run
     in the background».
   - Uten installasjonsprogrammet: «If you'd like to install or integrate
     Ollama as a service, a standalone `ollama-windows-amd64.zip` zip file is
     available containing only the Ollama CLI and GPU library dependencies for
     Nvidia.» og «This allows for embedding Ollama in existing applications,
     or running it as a system service via `ollama serve` with tools such as
     NSSM.» AMD-kort trenger i tillegg `ollama-windows-amd64-rocm.zip`.
   - **Står ikke der:** om installasjonsprogrammet kan kjøres stille, og om det
     åpner Ollama-appen eller et vindu etter installasjonen.
2. **FAQ** — https://docs.ollama.com/faq, kilden `docs/faq.mdx`.
   - «Ollama for Windows and macOS register as a login item during
     installation.»
   - «Ollama binds 127.0.0.1 port 11434 by default.»
   - «By default models are kept in memory for 5 minutes before being
     unloaded.»
3. **API, «Pull a Model»** — `docs/api.md`, `POST /api/pull`. Strømmen er
   JSON-linjer: først `{"status": "pulling manifest"}`, så linjer med
   `status`, `digest`, `total` og `completed` («Until any of the download is
   completed, the `completed` key may not be included. The number of files to
   be downloaded depends on the number of layers specified in the manifest.»),
   og til slutt `{"status": "success"}`. Om feil midt i strømmen
   (`docs/api/errors.mdx`): «If an error occurs mid-stream, the error will be
   returned as an object in the `application/x-ndjson` format with an `error`
   property.»

4. **Modellen** — https://ollama.com/library/gemma4:e4b og
   https://ollama.com/library/gemma4/tags, lest 14.12 kl. 00:29 (`date`).
   Tagsiden oppgir `gemma4:e4b` som «6.6GB - 9.5GB». Modellsiden har to
   utgaver: «mlx» på 9.5GB og «llamacpp» på 6.6GB (modellen 5.5GB, projector
   992MB og draft 99MB). Hvilken av dem Ollama henter på Windows, står ikke på
   sidene.
5. **Hvor modellene ligger** — `docs/windows.mdx`: «`explorer %HOMEPATH%\.ollama`
   contains models and configuration», og mappa kan flyttes med
   `OLLAMA_MODELS`.

### Kildekoden, ikke dokumentasjonen

Dokumentasjonen sier ikke hva installasjonsprogrammet gjør etter
installasjonen, så det er lest i kildekoden på GitHub
(https://github.com/ollama/ollama, grenen `main`). Det er kode, ikke en
lovnad, og kan endres i en ny versjon.

- `app/ollama.iss` (installasjonsprogrammet, Inno Setup):
  `PrivilegesRequired=lowest` og `DefaultDirName={localappdata}\Programs\{#MyAppName}`.
  Under `[Run]`: `Filename: "{cmd}"; Parameters: "/C set PATH={app};%PATH% & ""{app}\{#MyAppExeName}"""; Flags: postinstall nowait runhidden`,
  der `MyAppExeName` er `"ollama app.exe"`. Flagget `skipifsilent` står ikke der.
- `app/cmd/app/app.go`: appen startes skjult bare med argumentet `hidden`,
  `-j` eller `--hide`. Ellers viser `runInitialWindowsUI` et vindu, med `"/"`
  når introduksjonen ikke er vist, og ellers `"/connect"`.
- `app/cmd/app/app_windows.go`: første gang appen starter, lager den
  snarveien `Ollama.lnk` i Oppstart-mappa (`createLoginShortcut`), og startet
  fra den snarveien er den skjult.
- Inno Setups dokumentasjon (https://jrsoftware.org/ishelp/topic_runsection.htm
  og https://jrsoftware.org/ishelp/topic_setupcmdline.htm): «skipifsilent:
  Instructs Setup to skip this entry if Setup is running silently.» og «When a
  setup is very silent this installation progress window is not displayed.»
- Utgivelsen v0.40.22 (05.12.2026) på GitHub har `ollama-windows-amd64.zip`
  på 1 770 695 005 byte, `ollama-windows-arm64.zip` på 463 763 163 byte og
  `OllamaSetup.exe` på 2 044 830 112 byte.

### Det som følger av kildene

- **Administratorrettigheter trengs ikke**, verken for `OllamaSetup.exe` eller
  for zip-fila (dokumentasjonen). Windows sitt spørsmål om tillatelse ventes
  derfor ikke, og linja «Windows kan spørre om tillatelse. Trykk Ja for å
  fortsette.» står ikke i vinduet (tillegget kl. 00:12: den står når
  administratorrettigheter trengs likevel). Om spørsmålet kommer, prøves på
  sjekklista (punkt E4).
- **Stille installasjon:** Ollamas dokumentasjon sier ikke at
  installasjonsprogrammet kan kjøres stille. Det er bygget med Inno Setup, som
  har `/VERYSILENT`, men `[Run]` uten `skipifsilent` starter `ollama app.exe`
  også da, og appen viser et vindu og legger seg i Oppstart første gang. Med
  installasjonsprogrammet, også gjennom `winget`, kan tillegget kl. 00:13 derfor
  ikke holdes.
- **Derfor brukes zip-fila** som dokumentasjonen beskriver for å bygge Ollama
  inn i et annet program: den har bare `ollama`, uten appen og uten
  installasjonsprogram. Den pakkes ut i brukermappa, i
  `%LOCALAPPDATA%\OSE Signal\Ollama`, og `ollama serve` startes uten vindu bare
  når den ekte versjonen startes. Den legger seg ikke i Oppstart. Spørsmål 5
  under.

### Grensen for ledig plass (svaret kl. 00:28)

Før noe hentes, sjekker vinduet ledig plass. Tallet bygger på kildene over,
ikke på en måling:

- **Gemma: 9,5 GB**, den største av de to utgavene Ollama oppgir for
  `gemma4:e4b` (punkt 4), fordi det ikke står hvilken Windows får. På disken
  der modellene ligger: `OLLAMA_MODELS` hvis den er satt, ellers
  `%USERPROFILE%\.ollama\models`.
- **Ollama: 4 GB** utpakket («at least 4GB of space for the binary install»,
  punkt 1), **pluss 1,8 GB** for zip-fila (1 770 695 005 byte), som ligger på
  disken mens den pakkes ut og så slettes. Bare når Ollama ikke finnes fra før,
  på disken der `%LOCALAPPDATA%` ligger.
- **Til sammen** 15,3 GB når alt ligger på samme disk og Ollama mangler, og
  9,5 GB når Ollama finnes. Ligger de på hver sin disk, sjekkes hver for seg.

Mangler plassen, hentes ingenting, én linje sier hvor mye som trengs og hvor
mye som er ledig, appen starter uten KI-tekst, og neste start sjekker igjen.
Hvor mye Ollama og Gemma faktisk tar, måles ved prøven mandag (punkt E12 på
sjekklista), og grensen og README-en rettes etter det målte tallet.

### Hvorfor Gemma åpnet seg i et eget vindu

**Årsaken, etter kildene:** `ki-modell.ps1` installerte Ollama med
`winget install --id Ollama.Ollama` (linje 167 på `9edb24a9`). winget kjører
`OllamaSetup.exe`, og `[Run]` i installasjonsprogrammet starter `ollama
app.exe` uten `hidden` når installasjonen er ferdig. Appen åpner da sitt eget
vindu, med introduksjonen første gang. Samtidig hentet vinduet Gemma, så det
så ut som et vindu for Gemma. Appen legger seg også i Oppstart og starter med
Windows etterpå, skjult.

**Kandidat 2 fra 13.12**, at `Start-Process -WindowStyle Hidden` (linje 141)
ga et synlig vindu for `ollama serve`, er ikke slått opp, men den er borte med
8.47: `ollama serve` startes gjennom .NET med `CreateNoWindow` og uten skallet,
som `netstat` i `start.ps1`.

Årsaken er lest i koden, ikke sett på en ekte maskin. Sjekklista prøver den
(punkt E6–E8 og F4).

## Det som er slått opp

Linjenumrene gjelder `9edb24a9`.

### Spørsmålene og pausene i dag

Alt som venter på et tastetrykk fra dobbeltklikket til appen er åpen:

| Sted | Hva det venter på | Gjelder |
|---|---|---|
| `start.ps1` 241, `start.sh` 157 | «Installere uv nå? Skriv j og trykk Enter for ja» | begge versjonene, første gang |
| `start.ps1` 284, `start.sh` 194 | «Nøkkelen» fra EODHD (lim inn og Enter) | den ekte, første gang |
| `ki-modell.ps1` 254 | «Skriv 1, 2 eller 3 og trykk Enter (bare Enter er 3)», høyst 30 sekunder | den ekte, Windows |
| `ki-modell.ps1` 197 og 206 | tjenesten (g, a eller o) og nøkkelen ved valg 2 | den ekte, Windows |
| `ki-modell.ps1` 177 | «Installer Ollama, og trykk Enter her …» uten winget, høyst 10 minutter | den ekte, Windows |
| `snarvei.ps1` 72 | «Lage snarveien … Skriv j og trykk Enter for ja, eller bare Enter for nei», høyst 30 sekunder | begge versjonene, Windows |
| `start.ps1` 32, `start.sh` 29 | «Trykk Enter for å lukke vinduet» | bare når noe har feilet |

### Tidsgrensene i dag

- `frist.ps1` 15: `Svar-Frist` gir 30 sekunder for spørsmålene i
  `ki-modell.ps1` og `snarvei.ps1`.
- `ki-modell.ps1` 133–147 og 180: Ollama får 30 sekunder til å svare, 120 rett
  etter en ny installasjon (9.34), og 10 sekunder før spørsmålet.
- `ki-modell.ps1` 185: `& $ollama pull $KiModell` venter uten grense og viser
  Ollamas egen framdrift.

### Demoen og den ekte versjonen

- `Start demoen.cmd` og `Start den ekte versjonen.cmd` kjører begge
  `start\start.ps1`, med `-Versjon demo` eller `-Versjon ekte`. `.command`-filene
  kjører `start/start.sh` med `demo` eller `ekte`.
- **Demoen henter ikke Gemma, og starter ikke Ollama.** `Tilby-KI` kalles bare
  i grenen for den ekte versjonen i `start.ps1` (300–301), og `start.sh` kaller
  den ikke. Demoen har ferdige KI-tekster (`src/demo_ki_tekster.json`). Det står
  slik etter 8.47, med en test.
- **Snarveien** (`snarvei.ps1`) er felles kode med versjonen som argument:
  «OSE Signal (demo)» for demoen og «OSE Signal» for den ekte. Etter
  tillegget kl. 00:12 lages begge uten spørsmål.

### Adressen og vertsnavnet

- Appen lytter på `127.0.0.1:8000` (`start.ps1` 6, 25, 60 og 317, `start.sh`
  17 og 220).
- **Vertsnavnet:** Flask 3.1.3 (`uv.lock`) sjekker vertsnavnet bare når
  `TRUSTED_HOSTS` eller `SERVER_NAME` er satt, og `src/` setter ingen av dem.
  waitress sjekker ikke vertsnavnet. De tre stedene som sjekker `Origin`
  (bryteren for KI-teksten, stjernen og notatene, `app.py` 2903, 3158 og 3382),
  sammenligner med `request.host_url`, altså adressen siden selv ble åpnet med.
  Testene for vertsnavnet prøver det med Flask og med waitress.
- **Fanen:** `_ramme.html` har `OSE Signal` som tittel, og oversikten
  (`index.html` 144) bruker den. Testen prøver forsiden i begge versjonene.

## Endringene

### Windows, begge versjonene

1. **uv uten spørsmål.** Mangler uv, installeres den med den offisielle
   installasjonen, som før etter et ja.
2. **Snarveien uten spørsmål,** «OSE Signal» for den ekte og «OSE Signal (demo)»
   for demoen, med ikonet, før nettleseren åpnes. Peker den på en annen kopi
   av samme versjon, settes den til denne kopien (spørsmål 3). Et nei fra før
   (`data\snarvei-nei-<versjon>` og `-nei-flytt-<versjon>`) gjelder fortsatt.
   `frist.ps1` er borte, fordi ingenting spør lenger.
3. **Adressen.** Nettleseren åpnes på `http://ose-signal.localhost:8000`, port
   8000 som appen bruker (svaret 14.12 kl. 01:08). Webserveren lytter som før
   bare på `127.0.0.1:8000`, og vinduet sjekker at appen svarer på
   `127.0.0.1`. Ingen linje i vinduet viser `127.0.0.1` eller porten (svaret
   kl. 01:08): linjene om porten sier «porten» uten adressen, og webserverens
   egen linje «Serving on http://127.0.0.1:8000» vises ikke. `start.ps1`
   setter `OSE_WAITRESS_BARE_FEIL=1` for webserveren, og `src/app.py` setter
   da loggeren til waitress til advarsler og feil, så feil fra webserveren
   vises fortsatt. Docker og Mac setter den ikke, og der står linja som før.
4. **Lenken.** Etter nettleseren står lenken «Trykk her for å åpne OSE Signal»
   uten adressen. Den kan trykkes på i Windows Terminal, som en lenke med tekst
   (OSC 8). I det gamle konsollvinduet kan ingen tekst trykkes på, og der står
   «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja.»
   (svaret kl. 01:22). Det er den eneste linja i vinduet med adressen.
5. **Pausen ved en feil** («Trykk Enter for å lukke vinduet») står (spørsmål 4).

### Windows, den ekte versjonen

6. **Nøkkelen fra EODHD** (endret med tillegget kl. 01:44, se «Gruppens tillegg
   14.12 kl. 01:44» under «Til gruppen»; teksten her er det som ble bygget før):
   spørres etter første gang med én linje, som sier at
   den limes inn med høyreklikk eller Ctrl+V, og så linja fra svaret kl. 01:08:
   «Du finner nøkkelen under «API token» når du er logget inn på eodhd.com.»
   Det er det eneste brukeren gjør i vinduet. Registreringssiden åpnes som før.
   Ordet «API token» er sjekket mot EODHDs egen side, under «Til gruppen».
7. **Ollama og Gemma uten valg** (`Tilby-KI` i `ki-modell.ps1`): ingen meny,
   ingen frist på 30 sekunder, og ingen vinduer fra Ollama.
   - Har Ollama modellen, skjer ingenting.
   - Før noe hentes, sjekkes ledig plass (grensen over). Mangler den, hentes
     ingenting, og appen starter uten KI-tekst med én linje om det.
   - Finnes Ollama fra før (en installasjon brukeren har, eller zip-fila fra en
     tidligere start), brukes den. Svarer den ikke, startes `ollama serve` uten
     vindu.
   - Finnes den ikke, hentes zip-fila fra Ollamas utgivelse på GitHub
     (`ollama-windows-amd64.zip`, eller `-arm64` på ARM), med framdriften
     «Henter Ollama … 45 %», pakkes ut i `%LOCALAPPDATA%\OSE Signal\Ollama`, og
     zip-fila slettes.
   - Gemma hentes gjennom Ollamas `/api/pull`, og vinduet viser «Henter Gemma …
     45 %» for hvert femte prosent.
   - Henger en del i over 20 minutter uten framgang (hentingen av Ollama,
     starten eller hentingen av Gemma), sier vinduet hva som mangler, og går
     videre.
   - Feiler noe, også lite plass eller tregt nett, starter appen uten KI-tekst
     med én linje om at KI-teksten kommer når Gemma er klar, og neste start
     prøver igjen. Ingenting huskes som nei.
8. **Valg 2 og 3 er borte fra vinduet.** Egen nøkkel til Gemini, Anthropic
   eller OpenAI settes i `.env`, som `docs/installasjon.md` alt beskriver. Et
   «ikke nå» fra før (`data\ki-nei-ekte`) gjelder fortsatt (spørsmål 2).

### macOS

- uv uten spørsmål, nøkkelen med én linje (med Cmd+V), og lenken «Trykk her for
  å åpne OSE Signal» etter nettleseren, uten adressen, med OSC 8.
- **Adressen på Mac er fortsatt `http://127.0.0.1:8000`**, fordi det ikke er
  slått opp om Safari åpner `ose-signal.localhost` (spørsmål 7).
- **Ikke bygget på Mac:** Ollama og Gemma (svaret kl. 00:28: ingen Gemma for
  Mac i 8.47), og snarveien. Vinduet på Mac har aldri tilbudt dem. README-en
  får setningen fra svaret kl. 00:28: «Gemma hentes automatisk på Windows. På
  Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste
  (se API-nøkler).»

### For testene og CI

- `OSE_START_SVAR_JA=1` (CI) gir som før verken KI-installasjon eller snarvei,
  og ingen pause ved en feil.
- **Ny:** `OSE_START_UTEN_INSTALLASJON=1` installerer verken uv eller Ollama og
  henter ikke Gemma.
- **Ny:** `OSE_START_KI_GRENSE` setter grensen på 20 minutter i sekunder i
  testene. Den erstatter `OSE_START_OLLAMA_VENT`.
- **Ny:** `OSE_START_KI=1` kjører KI-installasjonen også med
  `OSE_START_SVAR_JA=1`. Den erstatter `OSE_START_SVAR_KI`,
  `OSE_START_SVAR_KI_TJENESTE` og `OSE_START_SVAR_KI_NOEKKEL`.
- **Ny:** `OSE_START_OLLAMA_ZIP` er adressen til zip-fila i testene, en falsk
  tjener på 127.0.0.1.
- **Ny:** `OSE_START_LEDIG` gir ledig plass i byte i testene, i stedet for å
  spørre disken.
- **Borte:** `OSE_START_SVAR_SNARVEI` og `OSE_START_SVAR_FRIST`, med spørsmålene.
- **CI:** et nytt steg kjører `tests/test_installasjonen_uten_hjelp_8_47.py` på
  Windows og feiler hvis en test hoppes over.

## Akseptkriteriene

- **AK1.** I `start.ps1`, `start.sh`, `ki-modell.ps1` og `snarvei.ps1` finnes
  ingen `Read-Host`, `read -r`, `ReadKey` eller `Les-Med-Frist` utenom nøkkelen
  fra EODHD og pausen etter en feil (test).
- **AK2.** uv installeres uten spørsmål, med den offisielle installasjonen, og
  `OSE_START_UTEN_INSTALLASJON=1` stopper før installasjonen (test).
- **AK3.** Ingen meny med 1, 2 og 3, ingen `winget` og intet
  installasjonsprogram: Ollama hentes som zip-fila og pakkes ut i
  `%LOCALAPPDATA%\OSE Signal\Ollama` (test med falsk tjener).
- **AK4.** Ingen fast frist på 30 sekunder i den ekte versjonens vei: hver del
  får 20 minutter uten framgang, og grensen kan settes i testene (test).
- **AK5.** Ollama og Gemma hentes med framdrift i vanlige ord, «Henter Ollama …
  45 %» og «Henter Gemma … 45 %», med hardt mellomrom foran % (regel 21), for
  hvert femte prosent (test med falsk Ollama på 127.0.0.1).
- **AK6.** Feiler Ollama eller Gemma, eller henger en del i over grensen, står
  én linje som sier hva som mangler, og at KI-teksten kommer når Gemma er klar,
  og appen starter. Ingenting huskes, så neste start prøver igjen (test).
- **AK7.** `ollama serve` startes uten vindu, uten `Start-Process` og uten
  skallet, og ingenting i skriptene starter `ollama app` (test av koden; selve
  vinduene på sjekklista).
- **AK8.** Snarveiene «OSE Signal» og «OSE Signal (demo)» lages uten spørsmål,
  med ikonet, før nettleseren åpnes (test).
- **AK9.** Demoen henter ikke Gemma og starter ikke Ollama (test).
- **AK10.** (Tillegget kl. 01:44.) Før nettleseren åpner EODHD står boksen med
  de tre stegene ordrett, på Windows og Mac, så «Lim inn nøkkelen her og trykk
  Enter:», og nøkkelen vises som stjerner. Rett etter at nøkkelen er lagret,
  står takke-setningen med tiden første gang. Nøkkelen skrives aldri ut (test).
- **AK11.** Nettleseren åpnes på `http://ose-signal.localhost:8000` på Windows,
  og ingen linje vinduet skriver, viser `127.0.0.1`, `localhost` eller porten,
  heller ikke linjene om porten eller webserverens «Serving on …» (test).
- **AK12.** Appen svarer 200 på forsiden med vertsnavnet
  `ose-signal.localhost:8000`, med Flask og med waitress, og bryteren for
  KI-teksten godtar `Origin` med vertsnavnet (test).
- **AK13.** Fanen heter «OSE Signal» på forsiden i begge versjonene (test).
- **AK14.** Etter nettleseren står lenken «Trykk her for å åpne OSE Signal»,
  med adressen bare inne i lenken (OSC 8) i Windows Terminal og på Mac. I det
  gamle konsollvinduet står «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja.» i stedet
  (svaret kl. 01:22), og det er det eneste unntaket fra AK11 (test).
- **AK15.** README-en, `docs/installasjon.md` og `docs/hjelp.md` sier det samme
  som vinduet, med færre steg (test av ordene).
- **AK17.** Er det mindre ledig plass enn grensen, hentes verken Ollama eller
  Gemma, én linje sier hvor mye som trengs og hvor mye som er ledig, appen
  starter, ingenting huskes, og neste start med nok plass henter (test).
- **AK16.** CI: stegene for dobbeltklikket på Windows og Mac kjører som før, og
  et nytt steg kjører testene for 8.47 på Windows og feiler hvis en hoppes over.

## Testene

Testene for 8.47 står i `tests/test_installasjonen_uten_hjelp_8_47.py`. Eldre
tester som sjekket spørsmålene, menyen og fristen, er endret eller tatt bort i
samme testcommit, og de står i listen under «Det som ble gjort».
**Den røde kjøringen tas når vinduet gir beskjed**, og den grønne etter
rettingen, med hele testsettet før flettingen. Testene for vertsnavnet (AK12)
og fanen (AK13) ventes grønne også før rettingen, fordi de prøver det som
allerede virker.

## Til gruppen

### Porten (svaret 14.12 kl. 01:08)

Porten er 8000, som appen, Docker, README-en og testene bruker, og adressen
er `http://ose-signal.localhost:8000`. `127.0.0.1:8000` virker fortsatt.
Spriket som sto her, er lukket med svaret.

### «API token» hos EODHD (svaret kl. 01:08)

Sjekket 14.12 mot EODHDs offentlige side «Quick Start»,
https://eodhd.com/financial-apis/quick-start-with-our-financial-data-apis,
uten API-kall. Siden sier: «Open your dashboard — your API token is shown
there, and it also arrives in the welcome email.» Ordet er «API token», som
i linja fra gruppen. Siden ble lest med WebFetch, som gjengir siden gjennom en
liten modell, så sitatet bør sjekkes i nettleseren ved prøven (punkt E3b).

### Tekstene, ordrett, før og etter

Tekstene fra gruppen er «Trykk her for å åpne OSE Signal» og «Windows kan
spørre om tillatelse. Trykk Ja for å fortsette.» (den siste vises ikke, se
«Det som følger av kildene»). Resten er nye og står her ordrett.

| Sted | Før | Etter |
|---|---|---|
| `start.ps1` og `start.sh`, uv | «uv er ikke installert. Den offisielle installasjonen fra astral.sh legger den i brukermappa di.» og spørsmålet «Installere uv nå? Skriv j og trykk Enter for ja» | «uv er ikke installert, så den installeres nå med den offisielle installasjonen fra astral.sh, i brukermappa di.» |
| samme, et nei | «uv er ikke installert, og appen kan ikke starte uten. Dobbeltklikk på nytt, og skriv j og trykk Enter når vinduet spør om uv.» | tatt bort |
| samme, bare testene | – | «uv er ikke installert, og OSE_START_UTEN_INSTALLASJON=1 lar ikke vinduet installere den.» |
| `start.ps1`, nøkkelen | «Første gang trenger den ekte versjonen en nøkkel fra EODHD.» og tre linjer: «1. Lag en gratis konto (siden åpnes nå). Har du en konto hos EODHD fra før, logger du inn.», «2. Kopier «API token» under «Dashboard», med kopiknappen til høyre.», «3. Lim den inn her med høyreklikk eller Ctrl+V, og trykk Enter. Den vises som stjerner.» | «Lim inn API-nøkkelen fra EODHD her med høyreklikk eller Ctrl+V, og trykk Enter. Den vises som stjerner. Har du ingen ennå, lager du en gratis konto på siden som åpnes nå.» *Erstattet av boksen fra tillegget kl. 01:44, se under.* |
| `start.ps1` og `start.sh`, nøkkelen, linja etter (svaret kl. 01:08, ordrett fra gruppen) | – | «Du finner nøkkelen under «API token» når du er logget inn på eodhd.com.» *Erstattet av boksen fra tillegget kl. 01:44, se under.* |
| `start.sh`, nøkkelen | som over, med «3. Lim den inn her med Cmd+V, og trykk Enter. Den vises ikke mens du limer inn, men den kommer med.» | «Lim inn API-nøkkelen fra EODHD her med Cmd+V, og trykk Enter. Den vises ikke, men den kommer med. Har du ingen ennå, lager du en gratis konto på siden som åpnes nå.» *Erstattet av boksen fra tillegget kl. 01:44 og svaret kl. 02:05 (Cmd+V), se under.* |
| `start.ps1` og `start.sh`, appen starter | «Starter appen på http://127.0.0.1:8000.» | «Starter appen.» *Erstattet av «Åpner OSE Signal …» fra svaret kl. 01:47, se under.* |
| samme, appen svarer | «Appen kjører på http://127.0.0.1:8000.» | «Appen kjører.» |
| samme, appen svarer ikke | «appen svarte ikke på 127.0.0.1:8000 etter 2 minutter. …» | «appen svarte ikke etter 2 minutter. …» (resten som før) |
| `start.ps1`, porten | «… på http://127.0.0.1:8000 …» i de tre linjene om porten | etter svaret kl. 01:08 uten adressen: «et annet program svarer allerede på porten, og det er ikke OSE Signal fra denne mappa. …» (resten som før), «Den andre versjonen av OSE Signal kjører allerede (prosess ‹n›). Den stoppes rett før denne starter appen, så den kjører videre hvis skriptet stopper før det.» og «porten ble ikke ledig etter 30 sekunder. Lukk vinduet der den andre versjonen kjører, og dobbeltklikk på nytt.» |
| `start.ps1`, webserveren | «INFO:waitress:Serving on http://127.0.0.1:8000» fra waitress | vises ikke (svaret kl. 01:08) |
| `snarvei.ps1`, lenken i Windows Terminal | – | «Trykk her for å åpne OSE Signal» som lenke |
| `snarvei.ps1`, lenken i det gamle konsollvinduet | – | «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja.» (svaret kl. 01:22, ordrett fra gruppen; før det «Trykk her for å åpne OSE Signal» som vanlig tekst etter svaret kl. 01:08, og først «Åpnet ikke nettleseren seg, skriver du ose-signal.localhost:8000 i adressefeltet.») |
| `start.sh`, lenken | – | «Trykk her for å åpne OSE Signal» som lenke |
| `ki-modell.ps1`, innledningen | Menyen med «KI-teksten på aksjesidene skrives av en språkmodell. Appen virker også uten.», valg 1–3 og «Skriv 1, 2 eller 3 og trykk Enter (bare Enter er 3)» | «KI-teksten på aksjesidene skrives av Gemma, en gratis språkmodell som kjører på denne maskinen. Ollama og Gemma installeres nå, i bakgrunnen, og ingenting sendes ut.» |
| `ki-modell.ps1`, Ollama | «Installerer Ollama med winget (Ollama.Ollama).» | «Henter Ollama, programmet Gemma kjører i. Det legges i brukermappa di og trenger ikke administratorrettigheter.», så «Henter Ollama … 0 %», «Henter Ollama … 5 %» og så videre, og «Pakker ut Ollama …» |
| `ki-modell.ps1`, uten winget | «winget finnes ikke på denne maskinen. Siden der Ollama lastes ned, åpnes nå: https://ollama.com/download» og «Installer Ollama, og trykk Enter her når den er installert (vinduet venter i høyst 10 minutter)» | tatt bort (winget brukes ikke) |
| `ki-modell.ps1`, starten | «Starter Ollama.» og «Venter på at Ollama starter (høyst 30 sekunder) …» | «Starter Ollama i bakgrunnen …» |
| `ki-modell.ps1`, hentingen | «Henter gemma4:e4b. Framdriften står under.» og Ollamas egen framdrift | «Henter Gemma … 0 %», «Henter Gemma … 5 %» og så videre til 100 % |
| `ki-modell.ps1`, ferdig | «Gemma er hentet. Hentingen lager KI-teksten med den, og ingenting sendes ut.» | uendret |
| `ki-modell.ps1`, linja for en feil | «‹hva› Appen starter som før, uten KI-tekst. Vinduet spør igjen neste gang, og hvordan det gjøres for hånd, står under «Den lokale modellen for KI-teksten» i docs/installasjon.md.» | «‹hva› Appen starter uten KI-tekst. KI-teksten kommer når Gemma er klar, og neste start prøver igjen.» |
| ‹hva›, Ollama ble ikke hentet | «Ollama kunne ikke installeres med winget (kode ‹n›). Sjekk at maskinen er koblet til nettet.» | «Ollama ble ikke hentet (‹grunnen›). Sjekk at maskinen er koblet til nettet, og at det er plass på disken.» |
| ‹hva›, hentingen av Ollama henger | – | «Ollama har ikke kommet videre på 20 minutter.» |
| ‹hva›, utpakkingen feilet | – | «Ollama kunne ikke pakkes ut (‹grunnen›). Sjekk at det er plass på disken.» |
| ‹hva›, Ollama starter ikke | «Ollama svarte ikke etter ‹n› sekunder.» | «Ollama har ikke startet etter 20 minutter.» |
| ‹hva›, `ollama serve` avslutter før den svarer (gjennomgangen 14.12, T3) | «Ollama har ikke startet etter 20 minutter.», etter 20 minutter | «Ollama stoppet med en gang den ble startet.», med en gang |
| ‹hva›, Gemma henger | – | «Gemma har ikke kommet videre på 20 minutter.» |
| ‹hva›, Gemma feilet | «Gemma ble ikke hentet (kode ‹n›). Sjekk at maskinen er koblet til nettet.» | «Gemma ble ikke hentet (‹grunnen fra Ollama›). Sjekk at maskinen er koblet til nettet, og at det er plass på disken.» |
| ‹hva›, for lite plass | – | «Det er ikke nok ledig plass til Ollama og Gemma: de trenger om lag ‹n› GB på ‹disk›, og der er ‹m› GB ledig.» med ett desimal og komma, for eksempel «15,3 GB på C:» |
| README-en, KI-teksten (svaret kl. 00:28, ordrett fra gruppen) | – | «Gemma hentes automatisk på Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste (se API-nøkler).» |
| ‹hva›, en uventet feil | «KI-valget stoppet: ‹feilen›» | «KI-installasjonen stoppet: ‹feilen›» |
| ‹hva›, zip-fila uten ollama.exe (ny under byggingen) | – | «Ollama kunne ikke pakkes ut (ollama.exe var ikke i zip-fila). Sjekk at det er plass på disken.» |
| ‹grunnen› når Gemma-hentingen slutter uten «success» (ny under byggingen) | – | «Gemma ble ikke hentet (hentingen sluttet før den var ferdig). Sjekk at maskinen er koblet til nettet, og at det er plass på disken.» |
| `snarvei.ps1`, snarveien feiler (ny under byggingen) | – | «Snarveien kunne ikke lages: ‹feilen› Appen kjører som før.» |
| ‹hva›, bare testene | – | «Ollama er ikke installert (OSE_START_UTEN_INSTALLASJON=1).» og «Gemma er ikke hentet (OSE_START_UTEN_INSTALLASJON=1).» |
| `ki-modell.ps1`, valg 2 og 3 | «Hvilken tjeneste? …», «Nøkkelen fra ‹tjeneste› limes inn …», «Valget er lagret i .env …», «Ingen KI-tekst nå. Vinduet spør ikke igjen. …» og de andre linjene i valg 2 og 3 | tatt bort |
| `snarvei.ps1` | «Nettleseren åpner appen når du har svart.», «Lage snarveien «‹navn›» på skrivebordet? …», «Skal den starte denne kopien (‹mappe›) i stedet? …», «Ingen svar på 30 sekunder …» og linjene etter et nei | ingen spørsmål. «Snarveien «‹navn›» ligger på skrivebordet.» og «Snarveien «‹navn›» starter nå denne kopien.» står som før |

«20 minutter» står i tekstene fordi grensen er 20 minutter; i testene står
grensen i sekunder. Tallene i «Henter … 45 %» har hardt mellomrom foran % etter
regel 21; instruksjonen hadde vanlig mellomrom.

Tekstene i README-en, `docs/installasjon.md` og `docs/hjelp.md` står under
«Det som ble gjort», med før og etter, når de er skrevet.

### Spørsmål

Forslagene bygges i natt etter den stående regelen for lave (08.12 kl. 21:43).
Spørsmål 1, 4, 5, 6 og 10 er på middels, fordi de følger av svarene kl. 00:12
og 00:13 og avviker fra ordene der. **Alle er besvart 14.12 kl. 01:08**, se
«Gruppens svar 14.12 kl. 01:08» under. Spørsmålene står som de ble stilt.

1. **Nøkkelen fra EODHD** (middels). Den ekte versjonen trenger brukerens egen
   nøkkel, fordi vilkårene ikke lar oss dele vår (README, «API-nøkler»).
   Linja ber om nøkkelen og sier høyreklikk
   eller Ctrl+V, som svaret kl. 00:12. Hvor nøkkelen står hos EODHD («API token»
   under «Dashboard»), står ikke lenger i vinduet, bare i README-en og
   hjelpen. *Forslag:* som bygget.
2. **Et «ikke nå» fra før** (lav). `data\ki-nei-ekte` fra et svar 3 før 8.47
   gjelder fortsatt. *Forslag:* som bygget.
3. **En snarvei til en annen kopi** (lav). Før spurte vinduet om den skulle
   starte denne kopien i stedet (svaret 11.11 kl. 13:47). *Forslag:* snarveien
   starter kopien som sist ble startet med dobbeltklikk, og vinduet sier det.
4. **Pausen ved en feil** (middels). «Trykk Enter for å lukke vinduet» står bare
   når noe har feilet, så feilmeldingen kan leses før vinduet lukkes.
   *Forslag:* den står.
5. **Ollama som zip-fila, ikke installasjonsprogrammet** (middels). Svaret
   kl. 00:12 sier «Ollama sitt installasjonsprogram». Det åpner Ollama-appen
   med et vindu og legger den i Oppstart (kildene over), som tillegget kl. 00:13
   ikke vil ha. Zip-fila er Ollamas egen fil for å bygge Ollama inn i et annet
   program. Følgen: Ollama står ikke under «Installerte apper» i Windows, den
   oppdaterer seg ikke selv, og den fjernes ved å slette mappa
   `%LOCALAPPDATA%\OSE Signal`. Har brukeren Ollama fra før, brukes den.
   *Forslag:* som bygget.
6. **Lenken i det gamle konsollvinduet** (middels). En lenke med tekst (OSC 8)
   kan trykkes på i Windows Terminal. I det gamle konsollvinduet (conhost) kan
   ingen tekst trykkes på, så der står «Åpnet ikke nettleseren seg, skriver du
   ose-signal.localhost:8000 i adressefeltet.», med adressen, som svaret
   kl. 00:12 ikke ville vise. Hvilket vindu en ny Windows-bruker får, er ikke
   slått opp. *Forslag:* som bygget, og punkt F3 på sjekklista.
7. **Adressen på Mac** (lav). Mac åpner fortsatt `http://127.0.0.1:8000`, fordi
   det ikke er slått opp om Safari åpner `ose-signal.localhost`. Linjene om
   porten på Mac viser fortsatt `127.0.0.1:8000` når noe annet bruker porten.
   *Forslag:* som bygget; Mac prøves ikke mandag.
8. **Ollama etter at vinduet er lukket** (lav). `ollama serve` som vinduet
   startet, går til brukeren logger av, også når appen er stoppet. Gemma ligger
   i minnet i 5 minutter etter siste bruk (FAQ-en). *Forslag:* som bygget.
9. **Kveldshentingen** (lav, bare fakta). `start/kveldshenting.ps1` bruker
   Ollama i Docker og er ikke endret.
10. **Linja fra waitress** (middels, funnet under byggingen). Webserveren
    skriver selv `Serving on http://{}:{}` med adressen den lytter på
    (`waitress/__init__.py`, `server.print_listen("Serving on http://{}:{}")`),
    altså `127.0.0.1:8000`, i vinduet når appen starter. Det er ikke vinduets
    egen tekst, og den er ikke endret. Svaret kl. 00:12 vil ikke vise
    127.0.0.1. *Forslag:* la linja stå, eller skjule den ved å sende
    utskriften fra waitress til en loggfil; det siste skjuler også feil fra
    webserveren. Ikke bygget.

### Gruppens svar 14.12 kl. 01:08

Rådet anbefalte alle. Ordrett i dagsfila 14.12.

- **Spørsmål 5:** Ollama som zip-fil i brukerens egen mappe er godkjent,
  fordi det unngår administrator, eget vindu og oppstart med Windows.
- **Porten:** 8000, adressen er `http://ose-signal.localhost:8000`.
- **Spørsmål 6 og 10:** adressen skjules i vinduet. Det gamle
  konsollvinduet viser bare «Trykk her for å åpne OSE Signal», og
  webserverens «Serving on …» vises ikke. Test for at ingen linje i vinduet
  viser 127.0.0.1 eller porten. Bygget med tester først; linjene om porten
  er også uten adressen nå.
- **Spørsmål 1:** vinduet sier også «Du finner nøkkelen under «API token»
  når du er logget inn på eodhd.com.» Ordet er sjekket mot EODHDs side
  (over). Linja står i begge vinduene, Windows og Mac, som linja om
  nøkkelen.
- **Spørsmål 7:** Mac endres ikke nå og åpner 127.0.0.1:8000 som før.
- **Spørsmål 4:** pausen bare etter en feil står som bygget.
- **Lave (2, 3, 8 og 9):** som foreslått.

Da står ingen åpne på middels eller høyt fra spørsmålene.

### Gruppens svar 14.12 kl. 02:05: spørsmål 11, 12 og 13

Rådet anbefalte alle. Ordrett i dagsfila 14.12. Svaret lukker spørsmål 11,
12 og 13 (regel 25):

- **13: én linje for hentingen står**, som bygget. Hentingen og kveldsjobben
  endres ikke for å dele opp linjene. **En egen linje før den** for
  språkmodellen, ordrett: «Starter språkmodellen Gemma … (første gang kan det
  ta noen minutter) … ferdig». Den kommer fra kommandoen story 8.51 lager
  (grenen `story-8-51-ki-venter-paa-modellen`, som flettes først), mens
  modellen lastes, så vinduet aldri står stille i minutter uten forklaring.
  **Ikke bygget ennå:** kallet bygges når 8.51 er flettet og grenen er
  rebaset (vinduet sier fra). Punkt L4 på sjekklista.
- **11: Mac får «høyreklikk eller Cmd+V»** i steg 3 i boksen. Windows
  beholder «høyreklikk eller Ctrl+V». Steg 3 på Mac, ordrett: «3. KOM
  TILBAKE TIL DETTE VINDUET og lim inn nøkkelen: høyreklikk eller Cmd+V, og
  trykk Enter.» Installasjonen og hjelpen sier «med et høyreklikk eller
  Cmd+V på Mac».
- **12: takke-setningen nevner Gemma bare når Gemma faktisk installeres.**
  Windows uten Gemma og Mac får setningen uten Gemma. Bygget slik:
  `Ki-Forbered` i `ki-modell.ps1` avgjør, uten å skrive noe og uten å
  hente noe, om Gemma hentes. Den kjøres før boksen, rett etter at `.env`
  finnes. `Ki-HenterGemma` gir svaret, og takke-setningen rett etter at
  nøkkelen er lagret, velger setningen med eller uten Gemma etter det.
  `Ki-Installer` skriver beskjeden og henter etterpå, der `Tilby-KI` sto
  før, og `Tilby-KI` er `Ki-Forbered` og så `Ki-Installer`. Gemma hentes
  ikke når `.env` har en annen tjeneste enn `lokal`, `data\ki-nei-ekte`
  finnes, modellen er der, plassen mangler, eller
  `OSE_START_UTEN_INSTALLASJON=1`.

**Spørsmål fra svaret kl. 02:05:**

16. **«Starter Ollama i bakgrunnen …» før boksen** (lav). Er Ollama
    installert, men stoppet, må den startes for å se om den har modellen.
    Siden `Ki-Forbered` nå kjøres før boksen, står den linja da før boksen,
    ikke etter takke-setningen. Det skjer bare den første gangen nøkkelen
    legges inn, på en maskin der Ollama er installert fra før og ikke
    kjører. *Forslag:* som bygget.

### Gruppens svar 14.12 kl. 01:47: korte linjer i vinduet, det tekniske i loggfila

Rådet anbefalte det. Ordrett i dagsfila 14.12. Steg 1 i samme svar (KI-teksten
feilet ved prøven) undersøkes av vinduet, ikke her: `src/ki_lokal.py` og
tidsfristen der er ikke endret. Bygget på Windows og Mac:

1. **Loggfila** er `data\start.log` i mappa med appen (`data/start.log` på
   Mac). `uv sync`, `src/demo.py` og `src/fetch_prices.py` skriver alt dit, med
   en linje med tidspunktet foran hver kjøring: antall kall, kvoter, AD-7,
   story-numre, antall børsdager og filnavn. Webserveren skriver det den
   skriver på stderr (waitress), til `data\webserver.log`, som skrives på
   nytt ved hver start. `data/` committes aldri (regel 10).
2. **Vinduet viser korte linjer**, ordrett:
   - «Installerer appen … ferdig» (`uv sync`)
   - «Lager demodataene … ferdig» (demoen)
   - «Henter kursene, regner signalet og lager KI-tekst … ferdig» (den ekte
     versjonen; spørsmål 13)
   - «Åpner OSE Signal …», i stedet for «Starter appen.»
   Feiler et steg, står «feilet» i stedet for «ferdig».
3. **Feiler noe**, sier vinduet det med én linje og hvor loggfila ligger,
   ordrett, med ‹sti› for hele stien:
   - «Installasjonen av appen feilet. Sjekk at maskinen er koblet til nettet,
     og dobbeltklikk på nytt. Loggfila: ‹sti›»
   - «Installasjonen av appen feilet, fordi den andre versjonen av OSE Signal
     kjører fra denne mappa. Lukk vinduet der den kjører, og dobbeltklikk på
     nytt. Loggfila: ‹sti›»
   - «Demodataene kunne ikke lages. Lukk andre vinduer der demoen kjører, og
     dobbeltklikk på nytt. Loggfila: ‹sti›»
   - «Kursene ble ikke hentet. Appen åpnes likevel, med det som er hentet før.
     Loggfila: ‹sti›» (appen åpnes, som før)
   - «appen svarte ikke etter 2 minutter. Lukk vinduet og dobbeltklikk på
     nytt. Loggfila: ‹sti til webserver.log›»
   - «appen stoppet med kode ‹n›. … Ellers står grunnen i loggfila ‹sti til
     webserver.log›: lukk vinduet og dobbeltklikk på nytt.»
   Stopp-linjene har som før «Noe gikk galt: » foran og linja om hjelpen
   under.
4. **Snarveien uten spørsmål og ingen ventetid på 30 sekunder** var bygget
   før (AK1 og AK8, `frist.ps1` er borte). Sjekket på nytt i koden 14.12.

**Spørsmål fra svaret kl. 01:47** (regel 25):

13. **Lukket med svaret kl. 02:05: én linje står, og en egen linje for
    språkmodellen kommer fra 8.51.** **Én linje for hentingen** (middels). Svaret har «Henter kursene …
    ferdig», «Regner signalet … ferdig» og «Lager KI-tekst … ferdig» som
    eksempler. Alle tre skjer i `src/fetch_prices.py`, i én kjøring, og
    vinduet kan ikke se når én del er ferdig uten at hentingen skriver egne
    merker for det. *Forslag:* én linje, «Henter kursene, regner signalet og
    lager KI-tekst … ferdig», som bygget. Tre linjer krever en endring i
    hentingen, som også kveldsjobben bruker.
14. **Installasjonen av uv** (lav). Linjene om uv («Appen trenger uv …» og
    «uv er ikke installert, så den installeres nå …») og utskriften fra
    installasjonen står som før, fordi README-en viser den samme kommandoen,
    og den bare kjører når uv mangler. *Forslag:* som bygget.
15. **KI-linjene** (lav). «Henter Ollama … 45 %», «Henter Gemma … 45 %» og
    linjene om plass og feil i `ki-modell.ps1` står i vinduet, fordi de
    allerede er korte og med vanlige ord. *Forslag:* som bygget.

### Gruppens tillegg 14.12 kl. 01:44: nøkkelen og ventetiden

Rådet anbefalte det. Ordrett i dagsfila 14.12. Funnet fra gruppens prøve er
ført med gruppens ord i `docs/brukertest.md`. Tillegget erstatter linjene om
nøkkelen fra svarene kl. 00:12 og 01:08 («Lim inn API-nøkkelen fra EODHD her
med …» og «Du finner nøkkelen under «API token» når du er logget inn på
eodhd.com.»), fordi boksen sier det samme og mer. Bygget på Windows og Mac:

1. **Boksen**, ordrett, mellom to streker, et steg per linje: «Nettleseren åpner nå eodhd.com. 1. Lag en gratis konto, eller logg inn. 2. Kopier «API token» med kopiknappen på https://eodhd.com/cp/dashboard. 3. KOM TILBAKE TIL DETTE VINDUET og lim inn nøkkelen: høyreklikk eller Ctrl+V, og trykk Enter.»
2. **Rett under:** «Lim inn nøkkelen her og trykk Enter:». På Windows er det
   spørsmålet til `Read-Host … -AsSecureString`, som viser stjerner. På Mac
   leser vinduet ett tegn om gangen og skriver en stjerne for hvert, med
   tilbaketasten, og kontrolltegn (som Ctrl+V i Terminal) tas ikke med.
   Før viste Mac ingenting mens nøkkelen ble limt inn.
3. **Nettleseren åpner https://eodhd.com/cp/dashboard**, ikke lenger
   `https://eodhd.com/register`. Sjekket 14.12 uten nøkkel og uten API-kall:
   `curl -sI https://eodhd.com/cp/dashboard` gir `HTTP/1.1 302 Found` og
   `Location: https://eodhd.com/login`, og innloggingssiden har lenken
   `https://eodhd.com/register?ref=%2F` for en ny konto. EODHD sender altså
   til innlogging derfra, og tillegget sier da at dashbordet åpnes direkte.
   Om EODHD sender videre til dashbordet etter innloggingen, er ikke slått
   opp, fordi det krever en konto (punkt E2b på sjekklista).
4. **Takke-setningen** rett etter at nøkkelen er lagret, i stedet for
   «Nøkkelen er lagret i .env.». Windows: «Takk! Nøkkelen er lagret. Nå installeres språkmodellen Gemma og resten av appen. Første gang tar det ‹FoersteGangTid›. Du trenger ikke gjøre noe. OSE Signal åpnes av seg selv i nettleseren når den er klar.» Mac, uten Gemma
   (svaret kl. 00:28): «Takk! Nøkkelen er lagret. Nå installeres resten av appen. Første gang tar det ‹FOERSTE_GANG_TID›. Du trenger ikke gjøre noe. OSE Signal åpnes av seg selv i nettleseren når den er klar.»
5. **Tiden første gang er ikke målt.** Den står i én konstant i hvert skript,
   `$FoersteGangTid` i `start.ps1` og `FOERSTE_GANG_TID` i `start.sh`, med
   plassholderen `[målt tid]`, som vinduet viser til tallet er målt ved
   prøven mandag (punkt E5) og fylt inn. Gruppen anslår 5–7 minutter;
   **ANSLAG**, ikke brukt i koden. Valget er det første i instruksjonen.
6. **Fremdriften** etterpå er som før: «Henter Ollama … ‹n› %», «Henter Gemma
   … ‹n› %», «Henter kurser. …», «Starter appen.» og «Appen kjører.».
   *Erstattet av svaret kl. 01:47: «Henter kurser. …» og «Starter appen.» er
   nå «Henter kursene, regner signalet og lager KI-tekst … ferdig» og «Åpner
   OSE Signal …», se under.*
7. **README-en** (lenken til dashbordet i steg 1 og bildet av vinduet i
   steg 5) gjøres i README-storyen, ikke i 8.47. På grenen er steg 1 i «Kom i
   gang» «**Last ned koden** med den direkte lenken» og steg 5 «**Lukk
   vinduet** for å stoppe appen.»; ingen av dem er endret her.

**Spørsmål fra tillegget** (middels, regel 25: står åpent til gruppen har
svart):

11. **Lukket med svaret kl. 02:05: «høyreklikk eller Cmd+V» på Mac, bygget.**
    **Ctrl+V på Mac** (middels). Boksen står ordrett på Mac også, med
    «høyreklikk eller Ctrl+V». I Terminal på Mac limer Cmd+V inn, ikke
    Ctrl+V; høyreklikk gir menyen med «Lim inn». Ctrl+V gir et kontrolltegn,
    som vinduet hopper over, så nøkkelen blir ikke feil. *Forslag:* «høyreklikk
    eller Cmd+V» i boksen på Mac. Ikke bygget, fordi boksen skulle stå ordrett.
12. **Lukket med svaret kl. 02:05: Gemma bare når den faktisk installeres,
    bygget.** **Gemma i takke-setningen** (lav). På Windows står «Nå installeres
    språkmodellen Gemma» også når `.env` har en annen tjeneste enn `lokal`,
    eller `data\ki-nei-ekte` finnes; da hentes ikke Gemma. *Forslag:* som
    bygget, fordi det gjelder bare den som har endret `.env` før første start.

### Gruppens svar 14.12 kl. 01:22

Rådet anbefalte alle. Ordrett i dagsfila 14.12.

- **Det gamle konsollvinduet** på Windows, der lenken ikke kan trykkes på,
  viser i stedet «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja.» Det nye
  vinduet (Windows Terminal) viser fortsatt bare den klikkbare lenken. Test
  for begge. Testen for at ingen linje viser adressen eller porten, har ett
  navngitt unntak for akkurat denne linja, og er ellers like streng.
- **Linja om «API token»** står på både Windows og Mac, som bygget.

### Gjennomgangen 14.12 (head `2f8f7735`)

Fire roller etter hverandre, bare lesing: BL (diffen), ECH (kanttilfeller),
TH (testene) og AKF (kravene og sjekklista). Funnene står med nummeret fra
triagen (T1–T11) og kilden.

**Nye punkter på sjekklista**, ordrett (T1, T2, T6, T11, SJ5–SJ7):

- «F8. Logg av prøvebrukeren (ikke Bytt bruker) før kl. 22, og sjekk i
  Oppgavebehandling at ingen ollama.exe kjører.» (T1, høy)
- «L7. Lim inn en feil nøkkel med vilje, og skriv ned hva vinduet og appen
  viser.» (T2, høy). Boksen kommer bare når `.env` ikke har en nøkkel
  (`start.ps1` 321, `start.sh` 235), så L7 tas i en ny mappe: pakk ut
  ZIP-fila på nytt.
- F2 er delt i to, og F3 står før dem (T6, middels): «F2a. Vanlig klikk på
  lenken. Åpnet den OSE Signal: ja eller nei.» og «F2b. Ctrl+klikk på
  lenken. Åpnet den OSE Signal: ja eller nei.»
- E11 har fått det ventede svaret (T11, middels): «(Ventet: nei til 8.51 er
  flettet.)»
- Rekkefølgen er E2, E2a, E2b, E3, E3a, E3b (SJ5, lav).
- «L2b. Søk (Ctrl+F i Notisblokk) etter de første tegnene i nøkkelen i
  data\start.log. Ikke funnet: ja eller nei.» (SJ6, lav)
- «E5b. Farten på nettet (for eksempel fra fast.com): ___ Mbit/s.» og
  «L5b. Mac: kunne «Trykk her for å åpne OSE Signal» trykkes på i Terminal:
  ja eller nei.» (SJ7, lav)

**Bygget etter gjennomgangen**, med tester først (commitene står under «Det
som ble gjort»):

- **T3 (middels):** avslutter `ollama serve` før den svarer (porten er tatt,
  eller den krasjer), går vinduet videre med en gang i stedet for å vente
  20 minutter, også i `Ki-Forbered` før boksen med nøkkelen. Svarer en annen
  Ollama på porten, brukes den. Ny linje i vinduet, ordrett, med halen som
  de andre KI-linjene: «Ollama stoppet med en gang den ble startet. Appen
  starter uten KI-tekst. KI-teksten kommer når Gemma er klar, og neste start
  prøver igjen.»
- **T4 (middels):** `ollama serve` har `%LOCALAPPDATA%\OSE Signal` som
  arbeidsmappe, så app-mappa kan slettes eller flyttes mens Ollama kjører.
  Ingen ny tekst i vinduet.
- **Lave etter den stående regelen 08.12 kl. 21:43**, uten nye tekster:
  ECH11a (proxyen får påloggingen fra Windows), ECH11b (Ollama v0.40.22 i
  stedet for den siste utgivelsen, den som plassgrensen er regnet for),
  BL11 (`[200~` og `[201~` tas ikke med i nøkkelen på Mac), TH3, TH4, TH5
  og TH7 (testene) og AKF8 (de utdaterte tekstene i spesifikasjonen er
  merket).

**Står åpent til gruppen har svart** (regel 25 for middels og høye):

- **T1 (høy):** `ollama serve` fra prøven holder `127.0.0.1:11434` til
  prøvebrukeren logger av, og da kan Ollama i Docker for kveldsjobben ikke
  starte, og dagen får ingen KI-tekst (AD-7). Følger av svaret på spørsmål 8.
  *Forslag:* vinduet starter sin `ollama serve` på en egen port
  (`OLLAMA_HOST=127.0.0.1:‹annen›`) og skriver den i `OSE_KI_OLLAMA_URL`,
  eller `kveldshenting.ps1` sier fra i loggen når 11434 er tatt av noe annet
  enn Docker. I dag: F8.
- **T2 (høy):** en feil nøkkel gir takken, Ollama og Gemma i flere minutter
  og en tom app. Hentingen vet at nøkkelen ble avvist, men det står bare i
  `data\start.log`, og boksen kommer ikke igjen. Tillegget kl. 01:44 sier at
  takken kommer når nøkkelen er «godtatt»; koden takker når den er lagret.
  Følger av svarene kl. 01:44 og 01:47. *Forslag:* sjekk nøkkelen med
  `/api/user` (gratis, regel 15) før takken. Ved 401 eller 403 sier vinduet
  «EODHD godtok ikke nøkkelen. Lim den inn på nytt.» og spør igjen uten å
  lagre. Testen først, med en falsk EODHD (TH1). I dag: L7.
- **T5 (middels):** tregt nett har ingen grense. Kommer det noe innen
  20 minutter, venter vinduet videre, og appen åpnes først når opptil
  9,5 GB + 1,8 GB er hentet. Svaret kl. 00:12 nevner «tregt nett». *Forslag:*
  gruppen velger mellom en samlet grense per del ut fra anslått tid igjen
  etter de første 2 minuttene, eller Gemma i en skjult prosess etter at appen
  er åpen. Bør avgjøres før en fletting. I dag: E5b.
- **T7 (middels):** på Mac er «Appen kjører på http://127.0.0.1:8000.» borte,
  og bare OSC 8-lenken har adressen. Terminal.app viser den trolig ikke som en
  lenke (ikke slått opp). Svaret kl. 01:08 sa «Mac endres ikke nå og åpner
  127.0.0.1:8000 som før». *Forslag:* sett tilbake linja med adressen på Mac,
  eller bruk OSC 8 bare når `TERM_PROGRAM` ikke er `Apple_Terminal`. Mac
  prøves ikke i dag (L5b hvis den prøves).
- **T8 (middels):** det som fylles inn etter prøven: `[målt tid]` (01:44),
  plassen fra E12 i README-en (00:28) og grensen i `Ki-Plass` og
  `docs/installasjon.md`. Ingenting hindrer en fletting med plassholderen.
  *Forslag:* én commit etter prøven og før flettingen, med `TIDEN` i testen
  endret først og en test som feiler når `[målt tid]` står i et skript.
- **T9 (middels):** linja for språkmodellen fra 02:05 («Starter
  språkmodellen Gemma … ferdig») venter på 8.51. *Forslag:* gruppen avgjør om
  8.47 kan flettes uten den hvis 8.51 ikke er flettet, og det føres her.
- **T10 (middels):** den røde kjøringen for testcommitene og den grønne for
  hele settet tas av vinduet når låsen er ledig. Utfallet føres per commit.

**Lave som ikke er bygget**, fordi de endrer tekster i vinduet eller
dokumentene, eller er større:

- **T4, dokumentet:** `docs/installasjon.md` sier at Ollama fjernes «ved å
  slette mappa `%LOCALAPPDATA%\OSE Signal`», men mappa kan ikke slettes mens
  `ollama.exe` i den kjører. *Forslag*, ordrett: «… og fjernes ved å slette
  mappa `%LOCALAPPDATA%\OSE Signal` etter at du har logget av og på igjen.»
- **ECH12/AKF4:** ‹grunnen› i KI-linjene er ofte en engelsk tekst fra .NET
  eller Ollama. *Forslag:* grunnen skrives i `data\start.log`, og linja i
  vinduet slutter med « Loggfila: ‹sti›», som feillinjene fra 01:47, for
  eksempel «Ollama ble ikke hentet. Sjekk at maskinen er koblet til nettet,
  og at det er plass på disken. Appen starter uten KI-tekst. KI-teksten
  kommer når Gemma er klar, og neste start prøver igjen. Loggfila: ‹sti›»
- **BL7/AKF6:** innledningen sier «i bakgrunnen», men appen åpnes først når
  Gemma er hentet. *Forslag*, ordrett: «KI-teksten på aksjesidene skrives av
  Gemma, en gratis språkmodell som kjører på denne maskinen. Ollama og Gemma
  installeres nå, uten vinduer, og ingenting sendes ut.»
- **BL12:** når Ollama svarer og bare Gemma hentes, nevner innledningen og
  plasslinja Ollama. *Forslag*, ordrett: «KI-teksten på aksjesidene skrives
  av Gemma, en gratis språkmodell som kjører på denne maskinen. Gemma
  installeres nå, i bakgrunnen, og ingenting sendes ut.» og «Det er ikke nok
  ledig plass til Gemma: den trenger om lag ‹n› GB på ‹disk›, og der er ‹m›
  GB ledig.»
- **BL6:** loggfila vokser for hver start, og utskriften fra et steg kommer i
  den først når steget er ferdig. *Forslag:* etter prøven, behold de siste
  kjøringene i stedet for å starte fila på nytt, fordi feillinjene ber
  brukeren dobbeltklikke på nytt, og da ville loggen fra feilen forsvinne.
  Ikke bygget før prøven, fordi `Kjoer-Steg` og `kjoer_steg` endres på begge
  systemene.
- **AKF5 (spørsmål):** README-delen av tillegget kl. 01:44 (lenken til
  dashbordet og bildet av vinduet) ligger i README-storyen. `b4b924a7` på
  `readme-foer-innleveringen` har lenken til https://eodhd.com/cp/dashboard,
  ikke bildet. *Forslag:* bildet tas i README-storyen etter prøven.
- **ECH8** (en halv henting og plassgrensen), **ECH9** (Ollama fra før er for
  gammel til Gemma 4, *forslag*: «Ollama på maskinen er for gammel til Gemma.
  Oppdater Ollama.») og **ECH10** (to vinduer under den første hentingen,
  *forslag*: en låsefil og «Ollama hentes alt i et annet vindu»): etter
  fletting eller i en egen story.
- **TH5, andre del:** modellene på en annen disk enn Ki-mappa
  (`OLLAMA_MODELS=D:\…`) er ikke prøvd.
- Bare merknader, ingen endring: BL9 (utskriften fra uv, spørsmål 14), BL10
  (høyreklikk på Mac åpner en meny), BL13 (slått opp: «Vinduet må være åpent mens
  appen kjører.» skrives av `start.ps1` 270 og `start.sh` 199, ikke av
  `demo.py`, så vinduet viser den fortsatt) og ECH13 (det som er lagret for `127.0.0.1:8000`, gjelder ikke for
  `ose-signal.localhost:8000`). BL8 er lukket: `fetch_prices.py` vasker
  `api_token` ut av feilene.

### Gruppens svar 14.12 på T1, T2, T7 og T5

Ordrett fra oppdraget til byggeagenten 14.12 (vinduet fører det i dagsfila).

- T1: «T1 – velg 1. Egen port. Den er bedre enn det jeg foreslo, altså å
  stoppe Ollama når vinduet lukkes. Med egen port kolliderer ikke
  testbrukerens Ollama med kveldsjobben. I tillegg treffer ikke testen Ollama
  hos deg ved et uhell, så den tester en ekte førstegangsinstallasjon.»
- T2: «Sjekk med /api/user (Recommended)». Forslaget i spesifikasjonen
  gjelder: vinduet sjekker nøkkelen med EODHDs `/api/user` (gratis) før
  takken. Ved 401 eller 403 sier vinduet «EODHD godtok ikke nøkkelen. Lim den
  inn på nytt.» og spør igjen uten å lagre. Testen først, med en falsk EODHD
  (TH1). Uten nett eller ved tidsavbrudd (ikke 401/403) låses ikke brukeren
  ute: da lagres nøkkelen som i dag, og vinduet sier fra kort.
- T7: «Velg 1. Linja tilbake på Mac. Det er den enkleste løsningen og den
  samme som før, og http://127.0.0.1:8000 virker alltid på Mac. Siden ingen av
  dere har en Mac å teste på, er det enkleste valget det tryggeste.»
- T5: «Som i dag: ingen samlet tidsgrense, fordi tregt nett ikke er en feil.
  Vinduet viser kort fremdrift (MB og prosent) for Ollama og Gemma, så
  brukeren ser at noe skjer, og detaljene går til loggfila. Feiler
  nedlastingen, åpnes appen uten KI-tekst. Begrunnelsen føres i
  spesifikasjonen, og README sier at første installasjon tar [målt tid].»
- T8: `[målt tid]` fylles inn etter gruppens test. Plassholderen står til da.
- T9: 8.51 er flettet på main (`8fb0d8f6`). Når main er slått inn, sjekkes
  linja for Gemma fra 02:05 mot 8.51, og T9 lukkes med grunn.
- T10: de røde og grønne kjøringene føres per commit.

### Bygget etter svarene 14.12 på T1, T2, T7 og T5

Testene først, i egne commiter, så rettingene. Commitene og kjøringene står
under «Det som ble gjort».

- **T1, lukket (høy):** `ollama serve` fra vinduet får
  `OLLAMA_HOST=127.0.0.1:11435`, og når verken miljøet eller `.env` har en
  adresse, skriver vinduet `OSE_KI_OLLAMA_URL=http://127.0.0.1:11435` i
  `.env` (`Ki-SkrivUrl`), så hentingen og `ki_last.py` spør den samme porten.
  `Ki-OllamaSvarer` spør bare adressen vinduet bruker, så en Ollama på 11434,
  i Docker for kveldsjobben eller hos en annen Windows-bruker, får ikke
  vinduet til å hoppe over installasjonen. Har miljøet eller `.env` en
  adresse fra før, brukes den, og `.env` røres ikke. `start.ps1` leser
  `.env` på nytt før nøkkelen lagres, ellers ville nøkkelen skrevet over
  adressen. **Porten:** 11435 er verken 8000 (appen) eller 11434 (Ollama i
  Docker og en Ollama brukeren har startet selv), ligger ved siden av
  Ollamas egen, så den kjennes igjen i loggen, og ligger under 49152, der
  Windows deler ut midlertidige porter og Hyper-V og Docker reserverer
  porter (`netsh interface ipv4 show excludedportrange protocol=tcp` viste
  reserverte porter fra 50000 til 64821 på maskinen 14.12, og
  `netsh int ipv4 show dynamicport tcp` start 49152 og 16384 porter).
  Ollamas FAQ (`docs/faq.mdx` på GitHub, lest 14.12 kl. 14:39): «Ollama
  binds 127.0.0.1 port 11434 by default. Change the bind address with the
  `OLLAMA_HOST` environment variable.» `start/kveldshenting.ps1` 51 og
  `src/ki_lokal.py` 24 står på 11434 og er ikke endret, fordi kveldsjobben og
  en Ollama startet for hånd bruker den; en test holder det. *Igjen (lav):*
  to Windows-brukere som begge har installert med vinduet, deler 11435, fordi
  en port gjelder hele maskinen. Den andre brukerens vindu bruker da den
  førstes Ollama, slik 11434 ble delt før. Gruppens prøve treffer ikke det,
  fordi ingen annen bruker på maskinen har Ollama fra vinduet.
- **T2, lukket (høy):** `fetch_prices.py --sjekk-noekkel` sjekker nøkkelen i
  `EODHD_API_KEY` i miljøet med `hent_kvote`, den eneste funksjonen som
  kaller `/api/user` (AD-2), med en tidsfrist på 10 sekunder i stedet for 30.
  Kode 0 er godtatt, 5 er avvist (401 eller 403), og 6 er «kunne ikke
  sjekkes». `Sjekk-Noekkel` i `start.ps1` og `sjekk_noekkel` i `start.sh` gir
  nøkkelen i miljøet for den ene kjøringen, aldri på kommandolinja, og
  utskriften går til loggfila uten nøkkelen. Ved kode 5 står gruppens linje,
  og vinduet spør igjen uten å lagre. **Valget uten nett og ved
  tidsavbrudd:** alle andre koder enn 5, også 429, 5xx, et svar som ikke kan
  leses og en feil i selve kommandoen, lagrer nøkkelen som før, med én linje:
  «Nøkkelen kunne ikke sjekkes hos EODHD nå, så den lagres uten sjekk.» Ingen
  låses ute, og en feil nøkkel som slipper gjennom, gir det samme som før:
  hentingen sier det i loggfila, og hjelpen sier hvordan den slettes. Kallet
  er gratis (regel 15), og testene bruker en falsk EODHD (TH1) og en falsk
  uv, uten nett (AD-8). Sjekken går gjennom Python og ikke rett fra
  skriptene, fordi AD-2 sier én hentefunksjon per kilde. *Etter CI 14.12:*
  skriptene kaller `uv run python src/sjekk_noekkel.py`, som bare kaller
  `fetch_prices.main(["--sjekk-noekkel"])`, fordi testene av rekkefølgen
  finner hentingen på kommandoen `uv run python src/fetch_prices.py`, som
  skal stå én gang (`08392d3f`). `Sjekk-Noekkel` starter den med
  `ProcessStartInfo` og gir nøkkelen bare til miljøet for den prosessen, så
  vinduet aldri leser eller endrer `$env:EODHD_API_KEY` (M2, `7bdd8f79`).
- **T7, lukket (middels):** `start.sh` viser «Appen kjører på
  http://127.0.0.1:8000.» igjen, før nettleseren og lenken, som før 8.47.
  Lenken står fortsatt under. Windows viser ingen adresse.
- **T5, lukket (middels):** ingen samlet tidsgrense, fordi tregt nett ikke er
  en feil, og grensen på 20 minutter uten framgang står. **Det vinduet viste
  før:** «Henter Ollama … ‹n› %» og «Henter Gemma … ‹n› %» for hvert femte
  prosent, uten MB (`Ki-Framdrift` i `ki-modell.ps1`), for både zip-fila og
  `/api/pull` (vinduet bruker API-et, ikke `ollama pull`). Nå: «Henter Gemma
  … 45 % (4 275 av 9 500 MB)», med hardt mellomrom foran % og som
  tusenskille (regel 21), hvert femte prosent, og en linje til når det har
  gått 30 sekunder uten et nytt steg og flere MB er hentet, så vinduet ikke
  står stille i minutter på tregt nett (5 % av 9,5 GB er 475 MB). MB rundes
  ned, så 100 % aldri viser mer enn totalen. Detaljene (adressen til
  zip-fila, svaret og antall byte, stegene fra Ollama og grunnen til en feil)
  går til `data\start.log` (`Ki-Logg`). Feiler hentingen, åpnes appen uten
  KI-tekst, som før. **Begrunnelsen:** en samlet grense ville stoppet en
  installasjon som går, bare fordi nettet er tregt, og brukeren ville fått
  appen uten KI-tekst og en ny henting på opptil 11 GB neste gang. Grensen
  uten framgang fanger det som faktisk har stoppet. README-en skrives om på
  en egen gren, og setningen om at første installasjon tar [målt tid] hører
  hjemme der.
- **T9, lukket (middels):** 8.51 er flettet (`8fb0d8f6`), og `src/ki_last.py`
  har gruppens linje fra 02:05 (`LINJA`). `start.ps1` kaller
  `uv run python src/ki_last.py` etter `Ki-Installer` og før hentingen, bare
  i den ekte versjonen, og koden stopper ikke appen (spesifikasjonen for
  8.51: «Ingen kode skal stoppe appen»). `ki_last.py` leser
  `OSE_KI_OLLAMA_URL` fra `.env`, så den spør porten fra T1. Mac kaller den
  ikke, fordi Mac ikke henter Gemma, og uten Ollama ville den skrevet «…
  ikke ferdig» ved hver start. Setningen 8.51 tok ut, «Mens den lastes,
  står «Starter språkmodellen Gemma … (første gang kan det ta noen
  minutter) … ferdig» i vinduet.», står igjen i installasjonen og hjelpen.
  L4 på sjekklista kan nå prøves. *Lav:* kallet går rett til vinduet, ikke
  gjennom loggfila, fordi linja er gruppens og skal stå der. Skriver uv
  eller Python noe til stderr, vises det også.
- **T8, åpen (middels) til gruppens prøve:** `[målt tid]` står i
  `$FoersteGangTid` og `FOERSTE_GANG_TID` til E5 er målt. Ingenting hindrer
  prøven med plassholderen.
- **T10:** de røde og grønne kjøringene står under «Det som ble gjort».

## Sjekklista for gruppens prøve mandag 14.12

Sjekklista står her og ikke i `docs/innlevering.md`, fordi prøven tas med
ZIP-fila fra grenen før flettingen, og grenen er der den kan leses da.

Gruppen går gjennom den på en **ny Windows-bruker** uten uv, Ollama og
snarvei, med ZIP-fila fra grenen `story-8-47-installasjonen-uten-hjelp`
(GitHub: velg grenen, «Code» og «Download ZIP»). Demoen først, så den ekte
versjonen i samme mappe. Nøkkelen fra EODHD limes inn uten å vises for andre,
og den skrives ikke ned noe sted. Svar ja eller nei der det står, og før
svarene i `docs/brukertest.md` etterpå.

**Demoen**

- D1. Pakk ut ZIP-fila og dobbeltklikk «Start demoen». Advarte Windows mot
  fila, og hva måtte trykkes?
- D2. Kom det noe spørsmål i vinduet, eller måtte noe trykkes i vinduet: ja
  eller nei.
- D3. Vinduet sier at uv installeres, uten å spørre: ja eller nei.
- D4. Ingen linje om Ollama eller Gemma: ja eller nei.
- D5. Snarveien «OSE Signal (demo)» ligger på skrivebordet, med ikonet: ja
  eller nei.
- D6. Nettleseren åpnet OSE Signal av seg selv, på ose-signal.localhost:8000,
  og fanen heter «OSE Signal»: ja eller nei.
- D7. Lukk vinduet.

**Den ekte versjonen**

- E1. Dobbeltklikk «Start den ekte versjonen» i samme mappe.
- E2. Vinduet spør bare etter API-nøkkelen, og ikke etter noe annet før appen
  er åpen: ja eller nei.
- E2a. Boksen med de tre stegene står i vinduet før nettleseren åpner EODHD,
  og under den «Lim inn nøkkelen her og trykk Enter:»: ja eller nei.
- E2b. Nettleseren åpnet eodhd.com og sendte til innlogging. Etter
  innloggingen, eller etter en ny konto, kom du til dashbordet med «API
  token» og kopiknappen: ja eller nei. Hvis nei, hvilken side kom du til?
- E3. Lim inn nøkkelen med høyreklikk eller Ctrl+V. Virket det: ja eller nei.
- E3a. Nøkkelen viste seg som stjerner da den ble limt inn: ja eller nei.
- E3b. Rett etter nøkkelen sto «Takk! Nøkkelen er lagret. …» med «[målt
  tid]» (ventet til tallet er fylt inn): ja eller nei.
- E4. **Kom Windows-spørsmålet om tillatelse: ja eller nei.**
- E5. Vinduet viser «Henter Ollama … ‹n› %» og så «Henter Gemma … ‹n› %», med
  tall som øker. **Tid fra nøkkelen er limt inn til appen er åpen i
  nettleseren: ___ minutter.** Tallet fylles inn i `$FoersteGangTid` og
  `FOERSTE_GANG_TID` (tillegget kl. 01:44). Mac måles for seg hvis den prøves:
  ___ minutter.
- E5b. Farten på nettet (for eksempel fra fast.com): ___ Mbit/s.
- E6. **Åpnet Ollama eller Gemma et eget vindu: ja eller nei.** Åpnet noe annet
  enn vinduet til OSE Signal og nettleseren seg, skriv ned tittelen.
- E7. Står `ollama app` i Oppgavebehandling: ja eller nei. (Ventet: nei.)
- E8. Står Ollama under «Oppstartsapper» i Oppgavebehandling: ja eller nei.
  (Ventet: nei.)
- E9. Snarveien «OSE Signal» ligger på skrivebordet, med ikonet: ja eller nei.
- E10. Nettleseren åpnet OSE Signal av seg selv, på ose-signal.localhost:8000,
  og fanen heter «OSE Signal»: ja eller nei.
- E11. Har en aksje KI-tekst etter første henting: ja eller nei. (Ventet: nei
  til 8.51 er flettet.)
- E12. **Plass Ollama og Gemma tar etter installasjonen: ___ GB.** Mål det med
  Egenskaper (høyreklikk) på mappene `%LOCALAPPDATA%\OSE Signal\Ollama` og
  `%USERPROFILE%\.ollama\models`, og skriv tallene hver for seg og summen.
  Ledig plass på disken før og etter: ___ GB og ___ GB.

**Korte linjer og loggfila (svaret kl. 01:47)**

- L1. Vinduet viste bare korte linjer, som «Installerer appen … ferdig» og
  «Henter kursene, regner signalet og lager KI-tekst … ferdig», uten antall
  kall, kvoter, AD-7, story-numre, antall børsdager, waitress eller filnavn:
  ja eller nei. Skriv ned en linje som var teknisk.
- L2. `data\start.log` i mappa finnes og har det tekniske fra hentingen: ja
  eller nei.
- L2b. Søk (Ctrl+F i Notisblokk) etter de første tegnene i nøkkelen i
  data\start.log. Ikke funnet: ja eller nei.
- L4. Når 8.51 er flettet og bygget inn: «Starter språkmodellen Gemma …
  (første gang kan det ta noen minutter) … ferdig» sto før hentingen, og
  vinduet sto aldri stille i minutter uten forklaring: ja eller nei.
- L5. Mac: steg 3 i boksen sa «høyreklikk eller Cmd+V», og Cmd+V limte inn
  nøkkelen med stjerner: ja eller nei.
- L5b. Mac: kunne «Trykk her for å åpne OSE Signal» trykkes på i Terminal: ja
  eller nei.
- L6. Takke-setningen nevnte Gemma bare når Gemma ble hentet etterpå
  (Windows uten Gemma, for eksempel med `OSE_KI_TJENESTE` satt til en annen
  tjeneste, og Mac: uten Gemma): ja eller nei.
- L3. Snarveien ble laget uten spørsmål, og vinduet ventet ikke 30 sekunder
  på noe: ja eller nei.
- L7. Lim inn en feil nøkkel med vilje, og skriv ned hva vinduet og appen viser.

**Lenken og etterpå**

- F1. Linja «Trykk her for å åpne OSE Signal» står i vinduet: ja eller nei.
  Står 127.0.0.1, localhost eller 8000 noe sted i vinduet: ja eller nei.
  (Ventet: nei i Windows Terminal. I det gamle konsollvinduet står i stedet
  «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja.», og ingen annen linje
  med adressen.)
- F3. Var vinduet Windows Terminal (faner øverst) eller det gamle
  konsollvinduet?
- F2a. Vanlig klikk på lenken. Åpnet den OSE Signal: ja eller nei.
- F2b. Ctrl+klikk på lenken. Åpnet den OSE Signal: ja eller nei.
- F4. Lukk vinduet, logg av og på igjen. Åpnet Ollama et vindu, eller står den
  i oppgavelinja: ja eller nei.
- F5. Dobbeltklikk snarveien «OSE Signal». Appen åpnes uten spørsmål og uten å
  hente Ollama eller Gemma på nytt: ja eller nei.
- F6. Feil med vilje (valgfritt): slå av nettet mens Gemma hentes. Linja sier
  hva som mangler, at KI-teksten kommer når Gemma er klar, og appen starter:
  ja eller nei. Slå på nettet og dobbeltklikk snarveien: hentingen prøves
  igjen: ja eller nei.
- F7. Tell handlingene fra nedlastingen til appen er åpen, for demoen og den
  ekte versjonen, og før tallene i `docs/brukertest.md`.
- F8. Logg av prøvebrukeren (ikke Bytt bruker) før kl. 22, og sjekk i
  Oppgavebehandling at ingen ollama.exe kjører.

## Det som ikke er slått opp

- At Chrome, Edge og Firefox på Windows åpner `ose-signal.localhost` som
  `127.0.0.1` uten oppslag i DNS (punkt D6 og E10), og om Safari gjør det.
- At Windows Terminal viser OSC 8 som en lenke fra Windows PowerShell 5.1, og
  hvilket vindu en ny Windows-bruker får (punkt F1–F3).
- Hvordan zip-fila er pakket (skriptet finner `ollama.exe` hvor den enn ligger
  i mappa), og hvor mye plass den tar utpakket. Dokumentasjonen sier minst
  4 GB for installasjonen.
- Om Windows-brannmuren spør når `ollama serve` lytter på 127.0.0.1 (punkt E4
  og E6).

## Det som ikke er gjort

- Ingen pytest før vinduet sier fra, ingen kjøring av startskriptene og ingen
  ekte installasjon.
- macOS: Ollama, Gemma og snarveien er ikke bygget, fordi vinduet på Mac aldri
  har hatt dem.
- uv og `uv sync` har ingen grense på 20 minutter: appen kan ikke starte uten
  dem, så det er ingenting å gå videre til.

## Det som ble gjort

Commitene på grenen `story-8-47-installasjonen-uten-hjelp`, fra `9edb24a9`:

- `315fd930`, `c6e822b3`, `a8cf345a`, `dabbbe6c`, `80eacb54`: spesifikasjonen,
  epics og sprint-status, og Rettet-linja i brukertesten.
- `6bfa9e85` **Story 8.47: testene som feiler først.** Den nye
  `tests/test_installasjonen_uten_hjelp_8_47.py`, og de gamle testene for
  spørsmålene rettet i `test_ikonet_og_snarveien_3_6.py`,
  `test_snarveien_foer_nettleseren_3_7.py` (testene for spørsmålene er
  flyttet), `test_dobbeltklikk.py`, `test_docker.py`, `test_readme.py` og
  `test_vis_meg_rundt_8_26.py`. **Denne commiten trenger en rød kjøring.**
- `eb1136d1` **Story 8.47: installasjonen uten hjelp.** `start/start.ps1`,
  `start/start.sh`, `start/snarvei.ps1` og `start/ki-modell.ps1` skrevet om,
  `start/frist.ps1` slettet, README-en, `docs/installasjon.md` og
  `docs/hjelp.md` i samme commit (regel 19), og et eget steg for 8.47 i CI
  på Windows. Denne commiten skal gi den grønne kjøringen.
- `9d21a218`: «Det som ble gjort» i spesifikasjonen.

Etter gruppens svar 14.12 kl. 01:08:

- `5b61afba`: svarene i spesifikasjonen, porten 8000 uten 5000, og linja i
  epics.
- `123c437f` **Testene for svaret kl. 01:08, som feiler først.** Ingen linje i
  vinduet på Windows viser 127.0.0.1, localhost eller porten, også i
  kjøringene av start.ps1 med porten opptatt (`test_dobbeltklikk.py`); «Serving
  on …» vises ikke med `OSE_WAITRESS_BARE_FEIL=1`; det gamle konsollvinduet
  får bare lenketeksten; linja om «API token». **Denne commiten trenger en
  rød kjøring**, sammen med `6bfa9e85`.
- `a3786a8a` **Rettingen.** Linjene om porten uten adressen, teksten i det
  gamle konsollvinduet, `OSE_WAITRESS_BARE_FEIL` i `start.ps1` og
  `waitress_bare_feil()` i `src/app.py`, linja om «API token» i begge
  vinduene, og `docs/installasjon.md` og `docs/hjelp.md` (regel 19). Denne
  commiten skal gi den grønne kjøringen.

Dokumentene etter svaret kl. 01:08, ordrett:

- `docs/installasjon.md`, før: «Etterpå står lenken «Trykk her for å åpne OSE
  Signal» i vinduet. I det gamle konsollvinduet i Windows, der ingen tekst kan
  trykkes på, står adressen i stedet.» Etter: «Etterpå står lenken «Trykk her
  for å åpne OSE Signal» i vinduet, og vinduet viser ingen adresse. I det
  gamle konsollvinduet i Windows kan ingen tekst trykkes på: skriv da
  ose-signal.localhost:8000 i adressefeltet.»
- `docs/installasjon.md`, før: «Den ekte versjonen spør etter nøkkelen fra
  EODHD første gang, med én linje, og registreringssiden …» Etter: «Den ekte
  versjonen spør etter nøkkelen fra EODHD første gang, og registreringssiden …»
- `docs/hjelp.md`, før: «I det gamle konsollvinduet i Windows står adressen i
  stedet: skriv ose-signal.localhost:8000 i adressefeltet.» Etter: «I det gamle
  konsollvinduet i Windows kan teksten ikke trykkes på: skriv da
  ose-signal.localhost:8000 i adressefeltet.»

Etter gruppens svar 14.12 kl. 01:22:

- `0dc11da9`: svaret i spesifikasjonen.
- `f15f8ac3` **Testene for svaret kl. 01:22, som feiler først.** Det gamle
  konsollvinduet får gruppens linje, Windows Terminal bare lenken, og
  testen for adressen og porten har ett navngitt unntak (`GAMLE_VINDUET`).
  **Denne commiten trenger en rød kjøring**, sammen med `6bfa9e85` og
  `123c437f`.
- `cb9fceaf` **Rettingen.** Linja i `snarvei.ps1`, og `docs/installasjon.md`
  og `docs/hjelp.md` (regel 19). Denne commiten skal gi den grønne kjøringen.

Dokumentene etter svaret kl. 01:22, ordrett: `docs/installasjon.md` sier nå
«I det gamle konsollvinduet i Windows, der ingen tekst kan trykkes på, står i
stedet «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv
ose-signal.localhost:8000 i adresselinja.»», og `docs/hjelp.md` sier «I det
gamle konsollvinduet i Windows, der teksten ikke kan trykkes på, står i
stedet «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv
ose-signal.localhost:8000 i adresselinja.» 127.0.0.1:8000 virker også, og den
adressen bruker Mac.»

Etter gruppens tillegg 14.12 kl. 01:44:

- `a18b4fc9`: tillegget i spesifikasjonen, spørsmål 11 og 12, og punktene
  E2a–E5 på sjekklista.
- `cf15644d`: funnet i `docs/brukertest.md`, med gruppens ord.
- `830e23c6` **Testene for tillegget kl. 01:44, som feiler først.** Boksen
  ordrett mellom to streker på Windows og Mac, dashbordet åpnes etter
  boksen, spørsmålet rett under, stjernene på Mac (tilbaketasten og
  kontrolltegnene i bash), og takk-setningen med `[målt tid]`. **Denne
  commiten trenger en rød kjøring**, sammen med `6bfa9e85`, `123c437f` og
  `f15f8ac3`.
- `fa380de0` **Rettingen.** Boksen og dashbordet i `start.ps1` og
  `start.sh`, `les_noekkel` med stjerner i `start.sh`, takk-setningen, og
  `docs/installasjon.md` og `docs/hjelp.md` (regel 19). Boksen erstatter
  linjene om nøkkelen fra 00:12 og 01:08. Dashbordet er sjekket uten
  API-kall: https://eodhd.com/cp/dashboard svarer 302 til /login.

Etter gruppens svar 14.12 kl. 01:47 (steg 2; steg 1 undersøkes av vinduet):

- `a140aeb4`: svaret i spesifikasjonen, spørsmål 13–15, og punktene L1–L3
  på sjekklista.
- `edb85e3a` **Testene for svaret kl. 01:47, som feiler først.** Uv sync,
  demoen og hentingen går gjennom loggfila; en falsk henting som skriver
  kall, AD-7 og filnavn, gir bare «… ferdig» eller «… feilet» i vinduet og
  utskriften i `data/start.log`, i PowerShell og bash; en feil gir én linje
  med stien til loggfila; waitress skriver til `data/webserver.log`;
  dokumentene sier hvor loggfila ligger; 35e-testene og CI-sjekken av æ, ø
  og å følger de nye linjene. **Denne commiten trenger en rød kjøring**,
  sammen med `6bfa9e85`, `123c437f`, `f15f8ac3` og `830e23c6`.
- `e1c431a0` **Rettingen.** `Kjoer-Steg` i `start.ps1` og `kjoer_steg` i
  `start.sh`, de nye linjene og feilene, waitress til sin loggfil,
  `docs/installasjon.md` og `docs/hjelp.md` (regel 19), og CI leser
  `data/start.log` for æ, ø og å fra demoen. `src/ki_lokal.py` og
  tidsfristen er ikke rørt.

Dokumentene etter svaret kl. 01:47, ordrett: `docs/installasjon.md` har et
nytt punkt og `docs/hjelp.md` et nytt spørsmål, «Vinduet sier at noe feilet,
og viser en loggfil.», begge med «Vinduet viser bare korte linjer, som
«Installerer appen … ferdig» og «Åpner OSE Signal …». Det tekniske står i
loggfila `data\start.log` i mappa (`data/start.log` på Mac), og det
webserveren skriver, i `data\webserver.log`. Feiler noe, sier vinduet det
med én linje og hvor loggfila ligger.» Avtrykket av pila «Slik virker
dobbeltklikket» er regnet ut på nytt med et skript. `Kjoer-Steg` er prøvd
med en falsk uv som lar et barn kjøre videre: steget var ferdig etter
0,2 sekunder, og loggfila hadde utskriften.

Etter gruppens svar 14.12 kl. 02:05 (spørsmål 11 og 12; linja for
språkmodellen venter på 8.51):

- `b88f93ac`: svaret i spesifikasjonen, spørsmål 16 (lav) og punktene
  L4–L6.
- `1930e2d7` **Testene for svaret kl. 02:05, som feiler først.** Steg 3 i
  boksen på Mac, takke-setningen med eller uten Gemma, `Ki-Forbered` før
  boksen og `Ki-Installer` etter takken, og `Ki-Forbered` i sju tilfeller
  med en falsk Ollama. Testen for hvordan nøkkelen limes inn
  (`test_dobbeltklikk.py`) leser nå også `printf`: den krevde spørsmålet på
  Mac, som skrives med `printf`, og feilet derfor også på `fa380de0`.
  **Denne commiten trenger en rød kjøring**, sammen med `6bfa9e85`,
  `123c437f`, `f15f8ac3`, `830e23c6` og `edb85e3a`.
- `c4ff4445` **Rettingen.** `start.sh`, `ki-modell.ps1` (Tilby-KI delt i
  `Ki-Forbered`, `Ki-HenterGemma` og `Ki-Installer`), `start.ps1`, og
  `docs/installasjon.md` og `docs/hjelp.md` (regel 19), før: «og med Cmd+V
  på Mac», etter: «og med et høyreklikk eller Cmd+V på Mac».

Etter gjennomgangen 14.12 (head `2f8f7735`, «Gjennomgangen 14.12» under
«Til gruppen»):

- `c8421dce` **Testene for T3, som feiler først.** En `ollama serve` som
  avslutter med en gang, gir linja innen 20 sekunder med en grense på
  45 sekunder, i `Ki-Forbered` og i `Ki-Installer`. Den falske
  `ollama serve` kan vente (`OSE_TEST_SERVE_VENT`), så testen for grensen
  prøver en Ollama som kjører uten å svare. **Trenger en rød kjøring.**
- `824293c0` **Rettingen for T3.** `Ki-StartUtenVindu` gir prosessen
  tilbake, og `Ki-StartOllama` gir linja om hva som mangler, eller `$null`.
- `9dbb8b4e` **Testene for T4, som feiler først.** Arbeidsmappa til
  `ollama serve`, for en Ollama fra før og fra zip-fila. **Trenger en rød
  kjøring.**
- `67a1a169` **Rettingen for T4.** `WorkingDirectory` er Ki-mappa, som lages
  når den mangler.
- `c440a636`: sjekklista (F8, L7, F2a og F2b, E11, rekkefølgen E2–E3b, L2b,
  E5b og L5b).
- `859f43c7` og `5b8e1597`: ECH11a, testen (**trenger en rød kjøring**) og
  rettingen.
- `b35d0a53` og `6521c0be`: ECH11b, testen (**trenger en rød kjøring**) og
  rettingen.
- `666941c1` og `ec20eef4`: BL11, testen i bash (**trenger en rød
  kjøring**) og rettingen. `les_noekkel` er prøvd alene i Git Bash med en
  falsk nøkkel.
- `f1530c08` (TH3), `36bc82e7` (TH4, omdirigeringen), `997aae34` (TH5) og
  `5ad575b9` (TH7): bare tester av det som virker, så de ventes grønne også
  på forelderen.
- `9715af57` og `55aabc60`: TH4, valget av arm64 eller amd64 i `Ki-ZipUrl`,
  testen (**trenger en rød kjøring**) og rettingen.
- `c04dc1d6`: AKF8, de utdaterte tekstene i spesifikasjonen er merket.

Etter gruppens svar 14.12 på T1, T2, T7 og T5 (head før: `5c863743`):

- `03df45fb`: svarene i spesifikasjonen.
- `245fab5a` (T1), `3b2bc232` (T2), `0b58eaaa` (T7) og `a280d199` (T5):
  testene, som feiler først.
- `e031e4dc`: fletting av main med 8.46 (`e051fc10`). Konfliktene i
  `sprint-status.yaml`, `epics.md`, `docs/brukertest.md`, `docs/hjelp.md` og
  `docs/installasjon.md` er løst med begge sider, og avtrykkene i
  `tests/test_docker.py` er regnet ut på nytt med `_avtrykk_bak_bildet`.
- `0dbef224` (T1), `b8568083` (T2), `fc630adf` (T7) og `469469b7` (T5):
  rettingene, med `docs/installasjon.md` og `docs/hjelp.md` (regel 19).
- `ee2898f8` (testene, som feiler først) og `37dbb445` (rettingen): T9.

Kjøringene (T10) står under, per commit.

Pytest er ikke kjørt (vinduet har låsen). `ki-modell.ps1` er lest av
PowerShells parser uten feil, og `start.sh` med `bash -n`.

*Lagt til 14.12 (T10):* kjøringene etter svarene, med pytest-låsen, i en
kopi av commiten (`git archive`) for de røde og i grenen for den grønne:

- **Rød, `a280d199`** (testene for T1, T2, T7 og T5), kl. 15:27–15:30,
  `test_installasjonen_uten_hjelp_8_47.py` og `test_dobbeltklikk.py`:
  35 feilet, 8 feil i oppsettet, 183 bestått, 8 hoppet over. Fra testene
  som feiler først: T1 7 (`TestEgenPort`), T2 9 og de 8 i oppsettet
  (`TestNoekkelenSjekkes`, `SJEKK_TIDSFRIST` fantes ikke) og 2
  (`TestNoekkelen`, løkka), T5 10 (`TestFramdriftenMedMB` og
  `TestKIKoden`), T7 2 (`TestAdressen` og
  `test_nettleseren_aapnes_etter_at_siden_svarer[start.sh]`). De 5 andre
  feilet alt før svarene (under).
- **Rød, `ee2898f8`** (testene for T9), kl. 15:12–15:13,
  `TestLinjaForSpraakmodellen`: 2 feilet (kallet i `start.ps1` og
  setningen i dokumentene), 2 bestått (linja i `ki_last.py` og at Mac ikke
  kaller den, som skal holde fra før).
- **Grønn, `b1630c70`**, kl. 15:35–15:53, 22 filer: storyens tester,
  `test_dobbeltklikk`, `test_docker`, `test_fetch_prices`,
  `test_ki_venter_8_51`, `test_ki_lokal`, `test_kveldshenting`, 3.6, 3.7,
  `test_hjelpetekster`, `test_readme`, `test_ruff`, `test_konsumentene`,
  8.20a, 8.26, `test_kvalitetssikring`, 9.33, 9.32, 9.26 og hurtigtesten:
  1275 bestått, 23 hoppet over, 0 feilet. Ingen test i fila for 8.47 ble
  hoppet over.

**CI 14.12, første gang på grenen.** Grenen hadde ikke kjørt CI før PR
#225. 22 tester feilet i `pytest` og to i dobbeltklikk på Windows. Rettet,
én sak per commit, uten at en test er tatt bort:

- Fra svarene i dag: `08392d3f` (`sjekk_noekkel.py`), `7bdd8f79` (M2),
  `d025edb8` (3.5e venter `ki_last.py`), `019ec54e` (VG10 i 3.7 venter
  11435) og `d7b0a104` (porttesten i `test_docker` kjenner 11435).
- Fra arbeidet i natt, som ikke var kjørt: `07a99626` (kommandoene i
  `Kjoer-Steg` og `kjoer_steg`, og binder-testen), `db5efd2d` (testene som
  fikk nye navn i 6bfa9e85, i `test_docker` og vedlegget fra 17.10),
  `e9ad211f` (lesingen fra BL11), `52bb3f8a` (unntaket i morgensjekken),
  `5c9c33a7` («slett fila» i `installasjon.md`), `df3d01af` (boksen i 2.16
  og 8.26), `d59a02b4` (10 minutter for steget i CI), `7e2062a9`
  (avtrykkene av to linjer i README, 9.32) og `b1630c70` (8.47 på
  skjermene).

**Åpent (lav, stående regel 08.12 kl. 21:43):** pila «Slik virker
dobbeltklikket» i `installasjon.md` viser ikke `uv run python
src/sjekk_noekkel.py` og `uv run python src/ki_last.py`. Testen har dem i
en egen liste, `UTEN_PILA`, og setningen kommer på README-grenen, som tar
lista ut (gruppens valg 14.12). **Åpent (lav):** steget på macOS i CI fikk
ingen maskin 14.12 («not acquired by Runner … capacity constraints») og
kjøres på nytt.

Kallet til kommandoen fra 8.51 («Starter språkmodellen Gemma …») er ikke
bygget; det venter på at 8.51 er flettet og grenen rebaset.

Ikke endret (lav, bare fakta): hentingen skriver «OSE_KI_OLLAMA_URL er ikke en
adresse som http://127.0.0.1:11434. …» (`src/ki_tekst.py` 165) bare når
adressen i `.env` er feil, og det er Ollamas adresse, ikke appens.

Avtrykket av pila «Slik virker dobbeltklikket» i `tests/test_docker.py` er
regnet ut med et skript mot teksten i `eb1136d1`, ikke med pytest, og står
allerede i testcommiten. Pytest er ikke kjørt (instruksjonen: vinduet sier
fra). Ingenting er installert, og startskriptene er ikke kjørt for ekte.
Skriptene i PowerShell er lest av PowerShells parser uten feil, og
`start.sh` med `bash -n`.

### Dokumentene, ordrett, før og etter

Fra `git diff 6bfa9e85 eb1136d1`. README-en sier ikke hvor mye plass
Ollama og Gemma tar, fordi tallet skal måles mandag (svaret kl. 00:28);
`docs/installasjon.md` sier hva grensen bygger på, og at tallene er
Ollamas egne. Flettes ikke 8.47, står ingenting av dette på main.
*Etter-tekstene her er fra `eb1136d1`. Svarene kl. 01:08, 01:22, 01:44,
01:47 og 02:05 har endret `docs/installasjon.md` og `docs/hjelp.md` siden.
Endringene er nevnt under hvert svar i «Det som ble gjort» over, og
teksten slik den er nå, står i filene på grenen (gjennomgangen 14.12,
AKF8).*

#### `README.md`

Før:

> **Den ekte versjonen:** last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der ([den ekte versjonen](#den-ekte-versjonen)). Den starter bare i en kopi fra ZIP-fila, ikke i en klon, og viser ekte kurser. Første gang trenger den en gratis nøkkel fra EODHD. Lag en gratis konto hos EODHD, kopier nøkkelen derfra og lim den inn når vinduet spør. KI-teksten skrives av Gemma, en gratis språkmodell som vinduet på Windows tilbyr å hente til maskinen første gang. Den trenger mye minne, og er prøvd med 15,7 GB. Du kan også bruke en egen nøkkel til en KI-tjeneste. Uten modell virker appen, men uten KI-tekst. Demoen har ferdige KI-tekster og trenger ingen modell.

Etter:

> **Den ekte versjonen:** last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der ([den ekte versjonen](#den-ekte-versjonen)). Den starter bare i en kopi fra ZIP-fila, ikke i en klon, og viser ekte kurser. Første gang trenger den en gratis nøkkel fra EODHD. Lag en gratis konto hos EODHD, kopier nøkkelen derfra og lim den inn når vinduet spør. KI-teksten skrives av Gemma, en gratis språkmodell som vinduet på Windows henter til maskinen første gang. Den trenger mye minne, og er prøvd med 15,7 GB. Du kan også bruke en egen nøkkel til en KI-tjeneste. Uten modell virker appen, men uten KI-tekst. Demoen har ferdige KI-tekster og trenger ingen modell.

Før:

> **Snarvei:** på Windows spør vinduet første gang om det skal lage en snarvei på skrivebordet, «OSE Signal (demo)» for demoen og «OSE Signal» for den ekte. Begge kan ligge på samme maskin.

Etter:

> **Snarvei:** på Windows lager vinduet første gang en snarvei på skrivebordet, «OSE Signal (demo)» for demoen og «OSE Signal» for den ekte. Begge kan ligge på samme maskin.

Før:

> | KI-tekst | Ferdige tekster for siste dag, også «Børsdagen kort fortalt», laget én gang med Gemma | På: Gemma på maskinen, som vinduet i Windows tilbyr å hente første gang, eller en egen nøkkel til en KI-tjeneste. Uten modell lages ingen tekst, og siden sier hvordan den slås på |

Etter:

> | KI-tekst | Ferdige tekster for siste dag, også «Børsdagen kort fortalt», laget én gang med Gemma | På: Gemma på maskinen, som vinduet i Windows henter første gang, eller en egen nøkkel til en KI-tjeneste. Uten modell lages ingen tekst, og siden sier hvordan den slås på |

Før:

> 4. **Svar `j`** og trykk Enter hvis vinduet spør om uv. Nettleseren åpner appen når den er klar, første gang etter noen minutter.

Etter:

> 4. **Vent.** Mangler uv, installerer vinduet den selv. Nettleseren åpner appen når den er klar, første gang etter noen minutter.

Før:

> **Første gang** kan Windows og Mac stoppe fila, fordi den er lastet ned fra nettet. Slik går du videre: [Windows](docs/hjelp.md#windows-advarer-mot-fila) og [Mac](docs/hjelp.md#mac-sier-at-fila-ikke-kan-åpnes). På Windows spør vinduet også om det skal lage snarveien «OSE Signal» med ikonet på skrivebordet, eller «OSE Signal (demo)» for demoen, før nettleseren åpner appen. Første gang starter omvisningen av seg selv på oversikten, og «Omvisning» øverst starter den igjen.

Etter:

> **Første gang** kan Windows og Mac stoppe fila, fordi den er lastet ned fra nettet. Slik går du videre: [Windows](docs/hjelp.md#windows-advarer-mot-fila) og [Mac](docs/hjelp.md#mac-sier-at-fila-ikke-kan-åpnes). På Windows lager vinduet også snarveien «OSE Signal» med ikonet på skrivebordet, eller «OSE Signal (demo)» for demoen, før nettleseren åpner appen. Første gang starter omvisningen av seg selv på oversikten, og «Omvisning» øverst starter den igjen.

Før:

> <a name="den-ekte-versjonen"></a>**Ekte kurser:** last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der, i stedet for «Start demoen». Den spør etter en gratis nøkkel fra EODHD første gang, og starter bare i en kopi fra ZIP-fila, ikke i en klon. Første gang tilbyr den også å hente Gemma, en gratis språkmodell som skriver KI-teksten på maskinen (prøvd med 15,7 GB minne), eller å bruke din egen API-nøkkel. Feiler «Hent Gemma», prøv en gang til. Appen virker også uten KI-tekst. Docker, uv, Linux, hjelp når du står fast og mer for den som vil: [Installasjonen](docs/installasjon.md).

Etter:

> <a name="den-ekte-versjonen"></a>**Ekte kurser:** last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der, i stedet for «Start demoen». Den spør etter en gratis nøkkel fra EODHD første gang, og starter bare i en kopi fra ZIP-fila, ikke i en klon. Gemma hentes automatisk på Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste (se [API-nøkler](#api-noekler)). Gemma er en gratis språkmodell som skriver KI-teksten på maskinen (prøvd med 15,7 GB minne). Mangler det plass, eller feiler hentingen, starter appen uten KI-tekst, og neste start prøver igjen. Docker, uv, Linux, hjelp når du står fast og mer for den som vil: [Installasjonen](docs/installasjon.md).


#### `docs/installasjon.md`

- `updated` satt fra `date`: `2026-12-14T00:52`.

Før:

> - Mangler [uv](https://docs.astral.sh/uv/), spør vinduet om det skal installeres. Skriv `j` og trykk Enter. Det er den offisielle installasjonen fra astral.sh, og den legger uv i brukermappa di.

Etter:

> - Vinduet spør ikke om noe, utenom nøkkelen i den ekte versjonen første gang. Mangler [uv](https://docs.astral.sh/uv/), installerer vinduet den med den offisielle installasjonen fra astral.sh, i brukermappa di.

Før:

> - Den ekte versjonen spør første gang, etter nøkkelen, om KI-teksten: hente Gemma, en gratis språkmodell som kjører på maskinen, bruke din egen API-nøkkel, eller ikke nå. Se [den lokale modellen](#ki-teksten).
>
> - På Windows spør vinduet første gang om det skal lage snarveien «OSE Signal» på skrivebordet, eller «OSE Signal (demo)» for demoen, med ikonet under. Spørsmålet kommer før nettleseren åpnes. Skriv `j` og trykk Enter for ja, eller bare Enter for nei. Vinduet venter høyst 30 sekunder; uten svar lages ingen snarvei, og spørsmålet kommer igjen neste gang. Ikonet er de tre søylene fra logoen, med den høyeste i oransje. Et nei huskes, og finnes snarveien, spørres det ikke igjen. Starter snarveien en annen kopi av appen, sier vinduet hvilken mappe den peker på, og spør én gang om den skal starte denne kopien i stedet. Snarveien starter appen som dobbeltklikket. Vil du bli spurt på nytt, sletter du fila i `data` som begynner med `snarvei-nei`.
>
> - Nettleseren åpner http://127.0.0.1:8000 når appen svarer og spørsmålet om snarveien er besvart.

Etter:

> - Den ekte versjonen på Windows henter første gang, etter nøkkelen, Ollama og Gemma, en gratis språkmodell som kjører på maskinen, i bakgrunnen og uten vinduer. Se [den lokale modellen](#ki-teksten).
>
> - På Windows lager vinduet første gang snarveien «OSE Signal» på skrivebordet, eller «OSE Signal (demo)» for demoen, med ikonet under, før nettleseren åpnes. Ikonet er de tre søylene fra logoen, med den høyeste i oransje. Finnes snarveien, skjer ingenting. Starter snarveien en annen kopi av appen, starter den denne kopien etterpå, og vinduet sier det. Sa du nei til snarveien før, lages den ikke: sletter du fila i `data` som begynner med `snarvei-nei`, lages den neste gang. Snarveien starter appen som dobbeltklikket.
>
> - Nettleseren åpner appen når den svarer, på http://ose-signal.localhost:8000 på Windows og http://127.0.0.1:8000 på Mac. Begge adressene virker. Etterpå står lenken «Trykk her for å åpne OSE Signal» i vinduet. I det gamle konsollvinduet i Windows, der ingen tekst kan trykkes på, står adressen i stedet.

Før:

> Den ekte versjonen spør etter nøkkelen fra EODHD første gang, og vinduet viser tre steg. 1. Lag en gratis konto: registreringssiden https://eodhd.com/register åpnes. Har du en konto hos EODHD fra før, logger du inn. 2. Kopier «API token» under «Dashboard», med kopiknappen til høyre. 3. Lim den inn i vinduet med Ctrl+V eller et høyreklikk på Windows, og med Cmd+V på Mac, og trykk Enter. På Windows vises den som stjerner, og på Mac vises den ikke. Den lagres bare i `.env` i mappa. Var den feil, sletter du det som står etter `EODHD_API_KEY=` i `.env`, så spør vinduet på nytt. Så hentes kursene før appen starter. Er alt hentet, brukes ingen kall.

Etter:

> Den ekte versjonen spør etter nøkkelen fra EODHD første gang, med én linje, og registreringssiden https://eodhd.com/register åpnes. Har du ingen konto, lager du en gratis. Har du en konto hos EODHD fra før, logger du inn. Nøkkelen står som «API token» under «Dashboard», med kopiknappen til høyre. Lim den inn i vinduet med Ctrl+V eller et høyreklikk på Windows, og med Cmd+V på Mac, og trykk Enter. På Windows vises den som stjerner, og på Mac vises den ikke. Den lagres bare i `.env` i mappa. Var den feil, sletter du det som står etter `EODHD_API_KEY=` i `.env`, så spør vinduet på nytt. Så hentes kursene før appen starter. Er alt hentet, brukes ingen kall.

Før:

> **Den lokale modellen uten Docker.** Første gang den ekte versjonen startes med dobbeltklikk på Windows, spør vinduet om KI-teksten, etter nøkkelen og før første henting, når Ollama ikke svarer med modellen:

Etter:

> **Den lokale modellen uten Docker.** Første gang den ekte versjonen startes med dobbeltklikk på Windows, henter vinduet Ollama og Gemma, etter nøkkelen og før første henting, når Ollama ikke svarer med modellen. Vinduet spør ikke, og det trengs ikke administratorrettigheter:

Før:

> - **1, hent Gemma:** Ollama installeres med `winget`, eller siden der den lastes ned, åpnes når `winget` mangler, og så hentes modellen, noen GB, med framdriften i vinduet.
>
> - **2, egen API-nøkkel:** se under.
>
> - **3, ikke nå, eller bare Enter:** huskes i `data\ki-nei-ekte`. Slett fila for å bli spurt igjen. Et annet svar huskes ikke.

Etter:

> - **Plassen** sjekkes først. Ollama og Gemma trenger om lag 15,3 GB når Ollama mangler, og 9,5 GB når den finnes: 9,5 GB for Gemma, som er den største utgaven Ollama oppgir for `gemma4:e4b`, 4 GB for Ollama og 1,8 GB for zip-fila mens den pakkes ut. Tallene er Ollamas egne, ikke målt. Mangler plassen, hentes ingenting.
>
> - **Ollama** hentes som zip-fila fra Ollamas utgivelse på GitHub, `ollama-windows-amd64.zip`, og pakkes ut i `%LOCALAPPDATA%\OSE Signal\Ollama`. Installasjonsprogrammet brukes ikke, fordi det åpner Ollama i et eget vindu og legger den i Oppstart. Har du Ollama fra før, brukes den. `ollama serve` startes i bakgrunnen, uten vindu.
>
> - **Gemma** hentes av Ollama, med framdriften i vinduet.

Før:

> Vinduet venter høyst 30 sekunder på svaret, og uten svar er det «ikke nå» bare denne gangen. Feiler noe, for eksempel uten nett, sier vinduet hva som skjedde, og appen starter uten KI-tekst. Når modellen er klar, eller din egen nøkkel er lagret, skriver vinduet `data\ki-modell-klar`, og siden sier at språkmodellen er klar til teksten kommer. Hentingen skriver fila når modellen har gitt tekst, også når modellen er hentet for hånd eller på Mac, og sletter den når modellen eller nøkkelen ikke virker. Da viser siden lenken igjen. Sa du nei, eller vil du gjøre det selv, er det to kommandoer i et terminalvindu på Windows: først `winget install --id Ollama.Ollama --exact --source winget`, og så `ollama pull gemma4:e4b`. På Mac installeres Ollama fra https://ollama.com/download, og modellen hentes med den samme `ollama pull`. Ollama starter når du logger inn. Med uv når hentingen den på http://127.0.0.1:11434. Gemma kjører også uten grafikkort, men tregere (`malinger.md` §19).

Etter:

> Står en del stille i 20 minutter, eller feiler noe, for eksempel uten nett, sier vinduet hva som skjedde i én linje, og appen starter uten KI-tekst. Ingenting huskes, så neste start prøver igjen. Et «ikke nå» fra før, i `data\ki-nei-ekte`, gjelder fortsatt: slett fila, så hentes Gemma neste gang. Når modellen er klar, skriver vinduet `data\ki-modell-klar`, og siden sier at språkmodellen er klar til teksten kommer. Hentingen skriver fila når modellen har gitt tekst, også når modellen er hentet for hånd eller på Mac, og sletter den når modellen eller nøkkelen ikke virker. Da viser siden lenken igjen. Ollama fra vinduet kjører til du logger av, også når appen er stoppet, og fjernes ved å slette mappa `%LOCALAPPDATA%\OSE Signal`. Vil du gjøre det selv, er det to kommandoer i et terminalvindu på Windows: først `winget install --id Ollama.Ollama --exact --source winget`, og så `ollama pull gemma4:e4b`. På Mac installeres Ollama fra https://ollama.com/download, og modellen hentes med den samme `ollama pull`. Ollama starter når du logger inn. Med uv når hentingen den på http://127.0.0.1:11434. Gemma kjører også uten grafikkort, men tregere (`malinger.md` §19).

Før:

> **På Mac** spør ikke vinduet om KI-teksten. Der installeres Ollama og hentes modellen for hånd, som over, eller du bruker en egen API-nøkkel, se «Egen nøkkel til Gemini, Anthropic eller OpenAI» under.

Etter:

> **På Mac** henter ikke vinduet Gemma. Der installeres Ollama og hentes modellen for hånd, som over, eller du bruker en egen API-nøkkel, se «Egen nøkkel til Gemini, Anthropic eller OpenAI» under.

Før:

> Startskriptet kan nå spørre: første gang den ekte versjonen startes med dobbeltklikk på Windows, er svar 2 i spørsmålet om KI-teksten egen API-nøkkel. Vinduet spør hvilken tjeneste, og så etter nøkkelen, som vises som stjerner. `OSE_KI_TJENESTE` og nøkkelen til den tjenesten skrives i `.env`, og ingenting annet der endres. En API-nøkkel er ikke det samme som et abonnement på ChatGPT eller Claude. Nøkkelen prøves ikke før første henting, og er den feil, sier hentingen det. Valget endres senere i `.env`: rett `OSE_KI_TJENESTE` og nøkkelen, eller sett `OSE_KI_TJENESTE=lokal` for den lokale modellen. Hentingen hver kveld med Oppgaveplanlegging velger selv: lokal når Ollama i Docker svarer, ellers av.

Etter:

> Startskriptet spør ikke om en egen nøkkel: sett den i `.env` som over. Med en annen tjeneste enn `lokal` i `.env` henter ikke vinduet Gemma. En API-nøkkel er ikke det samme som et abonnement på ChatGPT eller Claude. Nøkkelen prøves ikke før første henting, og er den feil, sier hentingen det. Valget endres senere i `.env`: rett `OSE_KI_TJENESTE` og nøkkelen, eller sett `OSE_KI_TJENESTE=lokal` for den lokale modellen. Hentingen hver kveld med Oppgaveplanlegging velger selv: lokal når Ollama i Docker svarer, ellers av.


#### `docs/hjelp.md`

- `updated` satt fra `date`: `2026-12-14T00:52`.

Før:

> ### Vinduet spør om snarveien, og nettleseren åpnes ikke.

Etter:

> ### Nettleseren åpnes ikke.

Før:

> Første gang på Windows spør vinduet om det skal lage snarveien på skrivebordet, og nettleseren åpner appen når du har svart, også etter et nei. Skriv `j` og trykk Enter for ja, eller bare Enter for nei. Svarer du ikke på 30 sekunder, lages ingen snarvei, nettleseren åpnes, og spørsmålet kommer igjen neste gang.

Etter:

> Vinduet åpner appen i nettleseren når den svarer, første gang etter noen minutter. Før det lager det snarveien på skrivebordet i Windows, uten å spørre. Etterpå står «Trykk her for å åpne OSE Signal» i vinduet, og den åpner appen igjen. I det gamle konsollvinduet i Windows står adressen i stedet: skriv ose-signal.localhost:8000 i adressefeltet. 127.0.0.1:8000 virker også, og den adressen bruker Mac.

Før:

> ### Vinduet sier at et annet program svarer på 127.0.0.1:8000.

Etter:

> ### Vinduet sier at et annet program svarer allerede på porten.

Før:

> ### Vinduet spør om KI-teksten første gang.

Etter:

> ### KI-teksten kommer ikke etter første start.

Før:

> Den ekte versjonen spør første gang, etter nøkkelen, hvem som skal skrive KI-teksten: 1 henter Gemma, en gratis språkmodell som kjører på maskinen, og installerer Ollama først; 2 bruker din egen API-nøkkel til Gemini, Anthropic eller OpenAI, og da sendes tallene teksten bygger på, til tjenesten, og det kan koste der; 3 er ikke nå, og vinduet spør ikke igjen. Feiler «Hent Gemma», prøv en gang til. Appen virker også uten KI-tekst. Svarer du ikke på 30 sekunder, spør vinduet igjen neste gang. Mer står under «Den lokale modellen for KI-teksten» i [installasjonen](installasjon.md#ki-teksten).

Etter:

> Den ekte versjonen på Windows henter Ollama og Gemma første gang, etter nøkkelen, uten å spørre, og vinduet viser hvor langt den har kommet. Er det ikke nok ledig plass, står en del stille i 20 minutter, eller feiler noe, sier vinduet hva som skjedde i én linje, og appen starter uten KI-tekst. Neste start prøver igjen. Appen virker også uten KI-tekst. På Mac henter ikke vinduet Gemma: bruk en egen nøkkel til en KI-tjeneste, eller hent modellen for hånd. Mer står under «Den lokale modellen for KI-teksten» i [installasjonen](installasjon.md#ki-teksten).

Før:

> Vinduet har hentet Gemma, funnet modellen i Ollama eller lagret din egen nøkkel, eller hentingen har fått KI-tekst fra modellen, og det står i `data\ki-modell-klar`. KI-teksten lages bare for inneværende børsdag, av en henting etter kl. 22. Gjelder siden en eldre børsdag, står det at teksten lages fra neste henting, ikke for denne dagen. Står `OSE_KI_TJENESTE=av` i `.env`, står lenken «Slik slår du den på» i stedet. Får hentingen ikke laget tekst fordi modellen eller nøkkelen ikke virker, sletter den fila, og lenken kommer tilbake.

Etter:

> Vinduet har hentet Gemma eller funnet modellen i Ollama, eller hentingen har fått KI-tekst fra modellen, og det står i `data\ki-modell-klar`. KI-teksten lages bare for inneværende børsdag, av en henting etter kl. 22. Gjelder siden en eldre børsdag, står det at teksten lages fra neste henting, ikke for denne dagen. Står `OSE_KI_TJENESTE=av` i `.env`, står lenken «Slik slår du den på» i stedet. Får hentingen ikke laget tekst fordi modellen eller nøkkelen ikke virker, sletter den fila, og lenken kommer tilbake.

*Ferdig 2026-12-14:* flettet i `8d95a9ae` (#225) kl. 19:35, etter gruppens ja kl. 18:35 til installasjonstesten, låst til head-en `ac71974d`, med CI grønn i alle fire jobbene (run 49352605978). Etter svaret kl. 18:35 kom to rettelser før flettingen: nettleseren åpner eodhd.com 15 sekunder etter forklaringen om nøkkelen (`8498c2d8`, testene feilet først, 6 failed), og tiden første gang er «ca. 8 minutter» i stedet for `[målt tid]` (`ac71974d`), delen av T8 om tiden. Plassen og grensen i `Ki-Plass`, resten av T8, er ikke slått opp ved føringen. Main (`2962ad4c`) ble slått inn i `bf3a2fe1`, og avtrykkene i `tests/test_docker.py` er regnet ut på nytt i `0367b762`. Ingen ny migrering. Radene i `docs/kvalitetssikring.md` er ført.
