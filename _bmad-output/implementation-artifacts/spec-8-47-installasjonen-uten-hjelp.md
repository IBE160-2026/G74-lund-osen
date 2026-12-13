---
title: 'Story 8.47: Installasjonen uten hjelp'
type: 'feature'
created: '2026-12-13'
updated: '2026-12-14T00:30'
status: 'in-progress'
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
  17 og 220). Den lytter ikke på port 5000.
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
   8000 som appen bruker (spriket mot 5000 under «Til gruppen»). Webserveren
   lytter som før bare på `127.0.0.1:8000`, og vinduet sjekker at appen svarer
   på `127.0.0.1`. Ingen linje i vinduet viser `127.0.0.1`.
4. **Lenken.** Etter nettleseren står lenken «Trykk her for å åpne OSE Signal»
   uten adressen. Den kan trykkes på i Windows Terminal, som en lenke med tekst
   (OSC 8). I det gamle konsollvinduet kan ingen tekst trykkes på, og der står
   en linje med adressen i stedet (spørsmål 6).
5. **Pausen ved en feil** («Trykk Enter for å lukke vinduet») står (spørsmål 4).

### Windows, den ekte versjonen

6. **Nøkkelen fra EODHD** spørres etter første gang med én linje, som sier at
   den limes inn med høyreklikk eller Ctrl+V. Det er det eneste brukeren gjør
   i vinduet. Registreringssiden åpnes som før.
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
- **AK10.** Nøkkelen spørres etter med én linje som sier høyreklikk eller
  Ctrl+V (Cmd+V på Mac), og nøkkelen skrives aldri ut (test).
- **AK11.** Nettleseren åpnes på `http://ose-signal.localhost:8000` på Windows,
  og ingen linje vinduet skriver, viser `127.0.0.1` (test).
- **AK12.** Appen svarer 200 på forsiden med vertsnavnet
  `ose-signal.localhost:8000`, med Flask og med waitress, og bryteren for
  KI-teksten godtar `Origin` med vertsnavnet (test).
- **AK13.** Fanen heter «OSE Signal» på forsiden i begge versjonene (test).
- **AK14.** Etter nettleseren står lenken «Trykk her for å åpne OSE Signal»,
  med adressen bare inne i lenken (OSC 8) i Windows Terminal og på Mac (test).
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

### Spriket om porten (regel 12)

Tillegget kl. 00:12 skriver `http://ose-signal.localhost:5000` og «127.0.0.1:5000
virker fortsatt». Funnet i `docs/brukertest.md` skriver også
`http://127.0.0.1:5000/`. Appen kjører på `127.0.0.1:8000` (`start/start.ps1`
linje 6, 25, 60 og 317), og port 5000 brukes ikke i startskriptene. 8.47 er
bygget med porten appen bruker: `http://ose-signal.localhost:8000`, og
`127.0.0.1:8000` virker fortsatt. **Åpent:** skal porten byttes til 5000? Det
er ikke gjort, fordi Docker, README-en og testene bruker 8000
(`test_porten_er_den_samme_overalt_og_ikke_5000` i `tests/test_docker.py`).

### Tekstene, ordrett, før og etter

Tekstene fra gruppen er «Trykk her for å åpne OSE Signal» og «Windows kan
spørre om tillatelse. Trykk Ja for å fortsette.» (den siste vises ikke, se
«Det som følger av kildene»). Resten er nye og står her ordrett.

| Sted | Før | Etter |
|---|---|---|
| `start.ps1` og `start.sh`, uv | «uv er ikke installert. Den offisielle installasjonen fra astral.sh legger den i brukermappa di.» og spørsmålet «Installere uv nå? Skriv j og trykk Enter for ja» | «uv er ikke installert, så den installeres nå med den offisielle installasjonen fra astral.sh, i brukermappa di.» |
| samme, et nei | «uv er ikke installert, og appen kan ikke starte uten. Dobbeltklikk på nytt, og skriv j og trykk Enter når vinduet spør om uv.» | tatt bort |
| samme, bare testene | – | «uv er ikke installert, og OSE_START_UTEN_INSTALLASJON=1 lar ikke vinduet installere den.» |
| `start.ps1`, nøkkelen | «Første gang trenger den ekte versjonen en nøkkel fra EODHD.» og tre linjer: «1. Lag en gratis konto (siden åpnes nå). Har du en konto hos EODHD fra før, logger du inn.», «2. Kopier «API token» under «Dashboard», med kopiknappen til høyre.», «3. Lim den inn her med høyreklikk eller Ctrl+V, og trykk Enter. Den vises som stjerner.» | «Lim inn API-nøkkelen fra EODHD her med høyreklikk eller Ctrl+V, og trykk Enter. Den vises som stjerner. Har du ingen ennå, lager du en gratis konto på siden som åpnes nå.» |
| `start.sh`, nøkkelen | som over, med «3. Lim den inn her med Cmd+V, og trykk Enter. Den vises ikke mens du limer inn, men den kommer med.» | «Lim inn API-nøkkelen fra EODHD her med Cmd+V, og trykk Enter. Den vises ikke, men den kommer med. Har du ingen ennå, lager du en gratis konto på siden som åpnes nå.» |
| `start.ps1` og `start.sh`, appen starter | «Starter appen på http://127.0.0.1:8000.» | «Starter appen.» |
| samme, appen svarer | «Appen kjører på http://127.0.0.1:8000.» | «Appen kjører.» |
| samme, appen svarer ikke | «appen svarte ikke på 127.0.0.1:8000 etter 2 minutter. …» | «appen svarte ikke etter 2 minutter. …» (resten som før) |
| `start.ps1`, porten | «… på http://127.0.0.1:8000 …» i de tre linjene om porten | samme linjer med «http://ose-signal.localhost:8000» |
| `snarvei.ps1`, lenken i Windows Terminal | – | «Trykk her for å åpne OSE Signal» som lenke |
| `snarvei.ps1`, lenken i det gamle konsollvinduet | – | «Åpnet ikke nettleseren seg, skriver du ose-signal.localhost:8000 i adressefeltet.» |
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
| ‹hva›, Gemma henger | – | «Gemma har ikke kommet videre på 20 minutter.» |
| ‹hva›, Gemma feilet | «Gemma ble ikke hentet (kode ‹n›). Sjekk at maskinen er koblet til nettet.» | «Gemma ble ikke hentet (‹grunnen fra Ollama›). Sjekk at maskinen er koblet til nettet, og at det er plass på disken.» |
| ‹hva›, for lite plass | – | «Det er ikke nok ledig plass til Ollama og Gemma: de trenger om lag ‹n› GB på ‹disk›, og der er ‹m› GB ledig.» med ett desimal og komma, for eksempel «15,3 GB på C:» |
| README-en, KI-teksten (svaret kl. 00:28, ordrett fra gruppen) | – | «Gemma hentes automatisk på Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste (se API-nøkler).» |
| ‹hva›, en uventet feil | «KI-valget stoppet: ‹feilen›» | «KI-installasjonen stoppet: ‹feilen›» |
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
Spørsmål 1, 4, 5 og 6 er på middels, fordi de følger av svarene kl. 00:12 og
00:13 og avviker fra ordene der, og står åpne til gruppen har svart (regel 25).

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
- E2. Vinduet spør bare etter API-nøkkelen, med én linje, og ikke etter noe
  annet før appen er åpen: ja eller nei.
- E3. Lim inn nøkkelen med høyreklikk eller Ctrl+V. Virket det: ja eller nei.
- E4. **Kom Windows-spørsmålet om tillatelse: ja eller nei.**
- E5. Vinduet viser «Henter Ollama … ‹n› %» og så «Henter Gemma … ‹n› %», med
  tall som øker. Hvor lang tid tok det til appen var åpen?
- E6. **Åpnet Ollama eller Gemma et eget vindu: ja eller nei.** Åpnet noe annet
  enn vinduet til OSE Signal og nettleseren seg, skriv ned tittelen.
- E7. Står `ollama app` i Oppgavebehandling: ja eller nei. (Ventet: nei.)
- E8. Står Ollama under «Oppstartsapper» i Oppgavebehandling: ja eller nei.
  (Ventet: nei.)
- E9. Snarveien «OSE Signal» ligger på skrivebordet, med ikonet: ja eller nei.
- E10. Nettleseren åpnet OSE Signal av seg selv, på ose-signal.localhost:8000,
  og fanen heter «OSE Signal»: ja eller nei.
- E11. Har en aksje KI-tekst etter første henting: ja eller nei.
- E12. **Plass Ollama og Gemma tar etter installasjonen: ___ GB.** Mål det med
  Egenskaper (høyreklikk) på mappene `%LOCALAPPDATA%\OSE Signal\Ollama` og
  `%USERPROFILE%\.ollama\models`, og skriv tallene hver for seg og summen.
  Ledig plass på disken før og etter: ___ GB og ___ GB.

**Lenken og etterpå**

- F1. Linja «Trykk her for å åpne OSE Signal» står i vinduet: ja eller nei.
  Står adressen i vinduet: ja eller nei.
- F2. Trykk på lenken, og med Ctrl og klikk. Åpnet den OSE Signal: ja eller nei.
- F3. Var vinduet Windows Terminal (faner øverst) eller det gamle
  konsollvinduet?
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

Fylles inn etter byggingen.
