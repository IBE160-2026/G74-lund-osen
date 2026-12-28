---
title: "Installasjonen"
status: aktiv
created: 2026-11-08
updated: 2026-12-28T15:21
---

# Installasjonen

Vi anbefaler at du prøver den ekte versjonen først, med en egen gratis nøkkel fra EODHD. Demoen trenger ingen nøkkel og viser hovedfunksjonene med faste eksempeldata, også KI-teksten. Den er et ekstra valg, og veien videre hvis noe ikke virker.

**Linux:** bruk [Docker](#med-docker-desktop) eller [uv](#uten-docker-med-uv), under.

<details>
<summary>Velg vei: dobbeltklikk, Docker eller uv</summary>

Den ekte versjonen er for å prøve løsningen med kurser fra EODHD. Begge versjonene har samme kode. Den ekte versjonen henter dagens kurser først etter kl. 22 på en børsdag. Før kl. 22 en børsdag henter den forrige børsdag når den mangler, også første gang, så du ser kursene og signalet med en gang. Demoen står først i stegene for Docker og uv, fordi den er raskest.

**Velg vei etter hva du har:**

- [Den ekte versjonen](../README.md#enklest-dobbeltklikk-uten-docker) (anbefalt): last ned, pakk ut og dobbeltklikk. Du skriver ingen kommandoer.
- [Med Docker Desktop](#med-docker-desktop): har du Docker Desktop, eller vil du kjøre appen i Docker.
- [Uten Docker, med uv](#uten-docker-med-uv): kommandoene i et terminalvindu.

</details>

<details>
<summary>Du trenger</summary>

**Du trenger** en Windows-maskin eller en Mac, lov til å installere programmer, nett og noen GB ledig plass, men verken git eller Docker, og demoen trenger ingen konto. Første gang tar det en stund. Dobbeltklikket og «Uten Docker, med uv» trenger bare [uv](https://docs.astral.sh/uv/), som henter Python 3.13 eller nyere hvis maskinen ikke har den. Dobbeltklikket installerer uv uten å spørre. Med Docker trenger du Docker Desktop, og på Linux Docker Engine med Compose i stedet. Vi prøvde 10.10 med Docker Desktop 4.91.0 (motor 29.8.0, Compose v5.5.1) på Windows, og imaget bruker Python 3.13.15. Appen er ikke prøvd på en ekte Mac, verken med Docker Desktop eller med dobbeltklikket. Dobbeltklikket kjøres i CI på macOS. Står du fast, se [«Står du fast?»](#står-du-fast) lenger ned.

</details>

<details>
<summary><a name="med-docker-desktop"></a>Med Docker Desktop</summary>

1. **Installer og start Docker Desktop** fra [docker.com](https://www.docker.com/products/docker-desktop/). Har du det fra før, starter du det bare. Hopp over innloggingen. Det er klart når det står «Engine running» nederst i vinduet. «Resource Saver mode», med en måne, er også klart: motoren hviler fordi ingen containere kjører, og starter selv når den trengs. La det være åpent.

![Docker Desktop med «Engine running» nederst i vinduet](bilder/readme/engine-running.png)

*Slik ser det ut nederst i Docker Desktop når det er klart. Står det «Engine starting», venter du litt til.*

2. **Last ned koden.** Trykk knappen «Code» på [GitHub-siden](https://github.com/IBE160-2026/G74-lund-osen) og «Download ZIP». Windows: høyreklikk fila i Nedlastinger og velg «Pakk ut alle», der den ligger. Mac: dobbeltklikk fila. Det er klart når du har mappa `G74-lund-osen-main`. [Har den tall i navnet](hjelp.md#det-er-to-mapper-med-samme-navn): bruk den nyeste. Har du fått koden som mappe eller ZIP-fil, pakker du den ut og går til steg 3.

![Menyen under «Code» på GitHub, med «Download ZIP» nederst](bilder/readme/github-download-zip.png)

*Menyen under den grønne knappen «Code». Trykk «Download ZIP» nederst, eller bruk [den direkte lenken](https://github.com/IBE160-2026/G74-lund-osen/archive/refs/heads/main.zip). Adressen i boksen trenger du ikke.*

3. **Åpne PowerShell** i mappa. Windows: åpne den innerste `G74-lund-osen-main` i Filutforsker, skriv `powershell` i adressefeltet og trykk Enter. Da gjør du bare kontrollen i steg 4. Eller trykk Start og velg «Windows PowerShell», ikke ISE og ikke som administrator. Mac: åpne **Terminal** med Cmd+mellomrom. Det er klart når et vindu venter på at du skriver.
4. **Skriv `cd` og et mellomrom**, dra mappa `G74-lund-osen-main` fra steg 2 (ikke ZIP-fila), der README og compose ligger, inn i vinduet, og trykk Enter. [Står det `.zip` til slutt?](hjelp.md#står-det-zip-til-slutt-i-linja) **Kontroll:** det er klart når `dir` (Windows) eller `ls` (Mac) viser `README.md` og `compose.yaml`. Har mappa et annet navn, drar du den mappa der README og compose ligger.

![PowerShell med en linje som slutter med G74-lund-osen-main og >](bilder/readme/powershell-mappa.png)

*Slik ser det ut etter steg 4. Stien blir en annen hos deg, men mappenavnet skal stå foran `>` (`%` på Mac). Sjekk med `dir` eller `ls`.*

**Slik limer du inn en kommando.** Kopier kommandoen med ikonet til høyre i den grå boksen. Ikonet, som stegene kaller knappen, synes først når musa er over boksen. Du kan også markere den og trykke Ctrl+C eller Cmd+C, eller skrive den inn. Lim den inn i PowerShell-vinduet fra steg 4 (Terminal på Mac) med Ctrl+V eller Cmd+V, og trykk Enter.

**Velg versjon.** Klikk på pila for den versjonen du vil prøve. [Tabellen «Forskjellen på den ekte versjonen og demoen»](../README.md#forskjellen-på-den-ekte-versjonen-og-demoen) i README-en viser forskjellen.

</details>

<details>
<summary><a name="demoen"></a>Demoen: uten nøkkel</summary>

5. **Start demoen.** Kopier kommandoen med knappen til høyre i boksen, lim den inn i PowerShell-vinduet fra steg 4 (Ctrl+V eller Cmd+V) og trykk Enter. Første gang tar det noen minutter. Demoen er klar når det står `Serving on http://0.0.0.0:8000`. Den linja betyr bare at demoen kjører. Den adressen skal du ikke åpne.

```
docker compose up --build demo
```

6. **Åpne http://127.0.0.1:8000** i en ny fane. Øverst står «Demoversjon: oppdiktede selskaper og kurser.», med en lenke til den ekte versjonen. Klikk på et selskapsnavn for å se en aksje. Nederst på aksjesiden går boblen «Investorsiden til ‹navn›» til en side i appen med en tegning laget av KI, fordi selskapene er oppdiktet.
7. **Stopp** med Ctrl+C i terminalvinduet, også på Mac, og lim så inn denne i PowerShell-vinduet fra steg 4. Det er klart når det står at containerne er fjernet (Removed).

```
docker compose --profile demo down
```

Vil du også prøve den ekte versjonen, går du videre til steg 5 i [den ekte versjonen](#den-ekte-versjonen) og klikker på pila.

</details>

<details>
<summary><a name="den-ekte-versjonen"></a>Den ekte versjonen: kurser fra EODHD, med egen nøkkel</summary>

Appen er gratis. Gratiskontoen hos EODHD gir 20 kall i døgnet og kurser ett år tilbake, og en henting bruker 16: ett per aksje og ett for hovedindeksen. Med «Følg en aksje» kan du følge opptil 18, og da bruker en henting 19. Et betalt abonnement gir fra 100 000 kall i døgnet ([prisene hos EODHD](https://eodhd.com/pricing), lest 22.10.2026), men appen bruker ikke flere kall av den grunn. Med 15 aksjer brukes 16 av 20 kall, og 4 er til overs. Første gang bruker hentingen 1 kall til, for lista over aksjene på Oslo Børs. Følger appen 18 aksjer, brukes 19, og 1 er til overs, unntatt første gang, da lista tar det. Kallene som er til overs, går til nye forsøk samme kveld og til å måle omsetningen for andre aksjer ([hentingen hver kveld](#hentingen-hver-kveld)). Gratiskontoen holder.

5. **Hent en nøkkel.** Lag en gratis bruker hos [EODHD](https://eodhd.com/register), og kopier API-nøkkelen din. Har du en konto hos EODHD fra før, logger du inn og kopierer «API token» under «Dashboard». Det er klart når du har nøkkelen.
6. **Legg inn nøkkelen, bare første gang.** Kopier kommandoene med knappen til høyre i boksen, lim dem inn i PowerShell-vinduet fra steg 4 én om gangen (Ctrl+V eller Cmd+V) og trykk Enter. Den første lager fila [`.env`](#mer-for-den-som-vil), og den neste åpner den (Windows eller Mac). Lim inn nøkkelen etter `EODHD_API_KEY=`, lagre og lukk. Det er klart når nøkkelen står etter `EODHD_API_KEY=`.

```
cp .env.example .env
```

Windows:

```
notepad .env
```

Mac:

```
open -e .env
```

7. **Start appen.** Lim inn denne i PowerShell-vinduet fra steg 4, og trykk Enter. Første gang tar det noen minutter. Det er klart når det står `Serving on http://0.0.0.0:8000`, som bare betyr at appen kjører. Åpne http://127.0.0.1:8000 i en ny fane. Første gang er oversikten tom og viser kommandoen som henter.

```
docker compose up --build
```

8. **Hent kursene** etter kl. 22 og før midnatt på en børsdag. Før kl. 22, og i helgen, henter den forrige børsdag når den mangler. Åpne et nytt terminalvindu i samme mappe (steg 3 og 4), og lim inn denne i det nye PowerShell-vinduet. Det er klart når utskriften sier hvilken børsdag vurderingene gjelder. Last siden på nytt når hentingen er ferdig.

```
docker compose run --rm hent
```

9. **Stopp** med Ctrl+C i vinduet med appen, og lim så inn denne i PowerShell-vinduet fra steg 4. Det er klart når det står at containerne er fjernet (Removed).

```
docker compose down
```

</details>

**Skriv aldri `docker compose down -v`.** Det sletter kursene og vurderingene, og vurderingene kan ikke lages på nytt.

<details>
<summary><a name="uten-docker-med-uv"></a>Uten Docker, med uv</summary>

Med Python 3.13 og [uv](https://docs.astral.sh/uv/). Installasjonen av uv står under [«Tester»](../README.md#tester). Først demoen.

**Demoen**

1. Installer avhengighetene:

```
uv sync
```

2. Lag demobasen, `data/db/demo.db`:

```
uv run python src/demo.py
```

3. Start demoen på http://127.0.0.1:8000:

```
uv run python src/app.py --demo
```

**Den ekte versjonen**

1. Bare første gang: kopier malen, og fyll inn `EODHD_API_KEY` i `.env`:

```
cp .env.example .env
```

2. Hent kurser:

```
uv run python src/fetch_prices.py
```

3. Start webserveren på http://127.0.0.1:8000:

```
uv run python src/app.py
```

Basen, demobasen og øyeblikksbildene ligger da i `data/` i mappa. Uten `--demo` åpner webserveren den ekte basen.

</details>

<details>
<summary><a name="slik-virker-dobbeltklikket"></a>Slik virker dobbeltklikket</summary>

Docker trengs ikke, og du skriver ingen kommandoer.

- **Last ned koden** med [den direkte lenken](https://github.com/IBE160-2026/G74-lund-osen/archive/refs/heads/main.zip), eller trykk «Code» på [GitHub-siden](https://github.com/IBE160-2026/G74-lund-osen) og «Download ZIP».
- **Pakk ut.** Windows: høyreklikk fila i Nedlastinger og velg «Pakk ut alle», der den ligger. Mac: dobbeltklikk fila. Det er klart når du har mappa `G74-lund-osen-main`. Pakk ut først: inne i ZIP-fila finner ikke startfilene skriptene i `start/`. [Har mappa tall i navnet](hjelp.md#det-er-to-mapper-med-samme-navn): bruk den nyeste.
- **Finn de fire filene** øverst i den innerste `G74-lund-osen-main`, der README ligger: `Start demoen` og `Start den ekte versjonen`, som `.cmd` for Windows og `.command` for Mac. På Windows tar du den som bare heter «Start demoen», ikke «Start demoen.command».
- **Dobbeltklikk «Start demoen».** Vil du prøve ekte kurser, dobbeltklikker du «Start den ekte versjonen».

Når vinduet er åpent:

- Vinduet spør ikke om noe, utenom nøkkelen i den ekte versjonen første gang. Mangler [uv](https://docs.astral.sh/uv/), installerer vinduet den med den offisielle installasjonen fra astral.sh, i brukermappa di.
- Første gang tar det noen minutter, fordi uv henter Python og pakkene appen bruker.
- Vinduet viser bare korte linjer, som «Installerer appen … ferdig» og «Åpner OSE Signal …». Det tekniske står i loggfila `data\start.log` i mappa (`data/start.log` på Mac), og det webserveren skriver, i `data\webserver.log`. Feiler noe, sier vinduet det med én linje og hvor loggfila ligger.
- Den ekte versjonen på Windows henter første gang, etter nøkkelen, Ollama og Gemma, en gratis språkmodell som kjører på maskinen, i bakgrunnen og uten vinduer. Se [den lokale modellen](#ki-teksten).
- På Windows lager vinduet første gang snarveien «OSE Signal» på skrivebordet, eller «OSE Signal (demo)» for demoen, med ikonet under, før nettleseren åpnes. Ikonet er de tre søylene fra logoen, med den høyeste i oransje. Finnes snarveien, skjer ingenting. Starter snarveien en annen kopi av appen, starter den denne kopien etterpå, og vinduet sier det. Sa du nei til snarveien før, lages den ikke: sletter du fila i `data` som begynner med `snarvei-nei`, lages den neste gang. Snarveien starter appen som dobbeltklikket.
- Nettleseren åpner appen når den svarer, på http://ose-signal.localhost:8000 på Windows og http://127.0.0.1:8000 på Mac. Begge adressene virker. Etterpå står lenken «Trykk her for å åpne OSE Signal» i vinduet, og vinduet i Windows viser ingen adresse. På Mac står «Appen kjører på http://127.0.0.1:8000.» over lenken, som før. I det gamle konsollvinduet i Windows, der ingen tekst kan trykkes på, står i stedet «OSE Signal åpnes i nettleseren. Åpnet den seg ikke, skriv ose-signal.localhost:8000 i adresselinja.»
- Appen svarer bare på denne maskinen (127.0.0.1), så den kan ikke åpnes fra en mobil. Mobil kommer kanskje senere.
- Stopp appen ved å lukke vinduet, eller med Ctrl+C.

**Advarselen fra Windows.** Første gang kan Windows vise «Windows beskyttet PC-en», fordi fila er lastet ned fra nettet. Klikk «Mer informasjon», og så «Kjør likevel». Spør Windows om du vil kjøre fila, svarer du ja.

**Godkjenningen på Mac.** Første gang kan macOS stoppe fila, fordi den er lastet ned fra nettet. Fra macOS 15 holder det ikke å høyreklikke og velge Åpne. Velg Apple-menyen > Systeminnstillinger, og Personvern og sikkerhet i sidepanelet. Under Sikkerhet klikker du «Åpne likevel» og skriver inn passordet ditt. Knappen står der i omtrent en time etter at du prøvde å åpne fila. Dobbeltklikk så fila på nytt. På macOS 14 og eldre kan du også høyreklikke fila, velge Åpne og bekrefte.

**Den ekte versjonen** starter bare i en kopi fra «Download ZIP», ikke i en klon av repoet med `.git`. Last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der. I en klon stopper vinduet før noe installeres eller hentes, så et dobbeltklikk der aldri henter med nøkkelen som ligger i den. Bruk din egen nøkkel. Demoen starter i begge. Vernet gjelder bare dobbeltklikket: kommandoene under «Uten Docker, med uv» og Docker henter også i en klon.

Den ekte versjonen spør etter nøkkelen fra EODHD første gang. Vinduet viser en boks med tre steg og «Nettleseren åpner eodhd.com om 15 sekunder.» Etter 15 sekunder åpner nettleseren https://eodhd.com/cp/dashboard, som sender til innlogging hos EODHD. Har du ingen konto, lager du en gratis der. Har du en konto hos EODHD fra før, logger du inn. Nøkkelen står som «API token» under «Dashboard», med kopiknappen til høyre. Kom tilbake til vinduet, lim den inn med Ctrl+V eller et høyreklikk på Windows, og med et høyreklikk eller Cmd+V på Mac, og trykk Enter. På Windows vises den som stjerner, og på Mac også. Før den lagres, sjekker vinduet nøkkelen hos EODHD med `/api/user`, som ikke bruker av kvoten. Avviser EODHD den, står «EODHD godtok ikke nøkkelen. Lim den inn på nytt.», og vinduet spør igjen uten å lagre. Kan den ikke sjekkes, for eksempel uten nett, lagres den likevel, og vinduet sier det med én linje. Så sier vinduet hvor lang tid første gang tar. Den lagres bare i `.env` i mappa. Var den feil, sletter du det som står etter `EODHD_API_KEY=` i `.env`, så spør vinduet på nytt. Så hentes kursene, og første gang lista over aksjene på Oslo Børs, før appen starter. Er alt hentet, brukes ingen kall.

Skriptene står i [`start/`](../start/) og kjører de samme kommandoene som under «Uten Docker, med uv»: `uv sync`, så `uv run python src/demo.py` for demoen eller `uv run python src/fetch_prices.py` for den ekte versjonen. Når nøkkelen er limt inn, kjører begge skriptene `uv run python src/sjekk_noekkel.py` før nøkkelen lagres, og nøkkelen står bare i miljøet til den ene prosessen. I den ekte versjonen kjører `start.ps1` også `uv run python src/ki_last.py` etter KI-installasjonen og før `uv run python src/fetch_prices.py`. Mens appen kjører, ser vinduet i den ekte versjonen på klokka hvert minutt. Fra kl. 22, én gang per dato, sjekker det med `uv run --no-sync python src/dagen_ferdig.py` om børsdagen alt er ferdig. Sjekken leser bare basen, uten nøkkel og uten kall. Mangler noe, henter vinduet med `uv run python src/fetch_prices.py`, og sier «Last siden på nytt i nettleseren.» når hentingen er ferdig. Feiler hentingen, prøves den ikke igjen samme kveld, og vinduet sier hvor loggfila er. Startes appen kl. 22 eller senere, er hentingen ved start kveldens. Kjører en annen henting, som jobben i Oppgaveplanlegging, venter ingen av dem: den som kom sist, stopper med 0 kall, og vinduet sier «En annen henting kjører nå.». Webserveren henter aldri selv. Demoen henter ikke. Webserveren startes med `uv run waitress-serve --listen=127.0.0.1:8000 --threads=8 app:app`, bare på 127.0.0.1 og uten debug, med 8 tråder, med `PYTHONPATH=src`, og `OSE_DEMO=1` i demoen. Den bruker port 8000, som Docker. Kjører OSE Signal allerede fra denne mappa, med webserveren fra `.venv` i mappa, sier skriptet fra og stopper den rett før webserveren starter, så den kjører videre hvis skriptet stopper før det, for eksempel fordi `uv sync` feiler. Feiler hentingen, starter appen likevel, og da stoppes den. Porten sjekkes igjen rett før webserveren, og et annet program som har tatt den i mellomtiden, stoppes ikke. Det gjelder også en webserver du har startet selv med kommandoen over. Et annet program på porten, også OSE Signal fra en annen mappe og demoen eller appen i Docker, stoppes aldri. Da sier vinduet hvilket program det er, og du stopper det selv, Docker med `docker compose --profile demo down`.

</details>

<details>
<summary><a name="står-du-fast"></a>Står du fast?</summary>

Klikk på spørsmålet som passer.

<details>
<summary>«Engine running» kommer ikke, eller det står «Cannot connect to the Docker daemon» eller «error during connect».</summary>

Docker Desktop er ikke startet, eller motoren er ikke klar. Start Docker Desktop, vent til det står «Engine running» (steg 1 med Docker), og prøv kommandoen igjen. Kommer det ikke etter noen minutter, avslutter du Docker Desktop helt: høyreklikk hvalen ved klokka (Windows) eller klikk den i menylinja øverst (Mac), og velg «Quit Docker Desktop». Åpne det igjen og vent. Hjelper ikke det, starter du maskinen på nytt.

Står det «Resource Saver mode», med en måne, er alt i orden: Docker har stoppet motoren fordi ingen containere kjører, og starter den selv når den trengs, bare litt tregere. Da trenger du ikke vente på «Engine running».

</details>

<details>
<summary>ZIP-fila ser ut som en vanlig mappe.</summary>

Du må pakke ut. Står det «Komprimert størrelse» (Compressed size) som kolonne og «Pakk ut alle» (Extract All) øverst i vinduet, er du inne i ZIP-fila, og den er ikke pakket ut. Trykk «Pakk ut alle», og bruk mappa som lages. På Windows finner du Nedlastinger (Downloads) i Filutforsker (File Explorer), og etter «Pakk ut alle» trykker du «Pakk ut» (Extract).

</details>

<details>
<summary>«is not recognized as the name of a cmdlet» eller «Cannot find path … because it does not exist» etter cd.</summary>

Kommer «is not recognized as the name of a cmdlet»: Det mangler mellomrom etter `cd`. Står `cd` klistret til stien i meldingen, for eksempel `'cdC:\...'`, skriver du `cd`, et mellomrom, og drar mappa inn i vinduet på nytt (steg 4 med Docker). Står det `'docker'` i meldingen, er Docker Desktop ikke installert, eller vinduet ble åpnet før installasjonen: lukk det og åpne et nytt (steg 3 med Docker). Står det `'uv'` i meldingen, er uv ikke installert, eller vinduet ble åpnet før installasjonen: se «Tester» i README-en.

Kommer «Cannot find path … because it does not exist»: Mappa ligger ikke der stien sier, for eksempel fordi den er flyttet, eller fordi ZIP-fila ble dratt inn i stedet for mappa. Skriv `cd` og et mellomrom, og dra mappa inn i vinduet på nytt (steg 4 med Docker).

</details>

<details>
<summary>Nettleseren sier at 127.0.0.1 nektet å koble til.</summary>

Nettleseren viser da `ERR_CONNECTION_REFUSED`. Andre nettlesere sier det med andre ord. Ingenting svarer på adressen ennå. Appen er ikke klar, eller den er stoppet. Se i terminalvinduet: vent til linja med «Serving on» har kommet, og sjekk at vinduet fortsatt er åpent og at Docker Desktop kjører. Last så siden på nytt. Adressen er http://127.0.0.1:8000, ikke 0.0.0.0.

</details>

<details>
<summary>«no configuration file provided: not found».</summary>

Terminalvinduet står i feil mappe. Gjør steg 4 med Docker på nytt, og dra den mappa der fila compose ligger. Windows viser den uten filendelsen, som compose og ikke compose.yaml.

</details>

Flere spørsmål og svar står i [docs/hjelp.md](hjelp.md).

</details>

### Mer for den som vil

<details>
<summary>Bytte mellom demoen og den ekte versjonen</summary>

Begge bruker port 8000, så bare én kan kjøre om gangen. `docker compose down` stopper ikke demoen, fordi demoen ligger i en egen profil. `docker compose --profile demo down` stopper begge.

Stopp demoen og den ekte versjonen:

```
docker compose --profile demo down
```

Start så den ekte versjonen:

```
docker compose up --build
```

eller demoen:

```
docker compose up --build demo
```

Volumene står når du bytter, også basen med vurderingene.

</details>

<details>
<summary>Variablene i .env</summary>

`.env` lages fra `.env.example` i steg 6 i den ekte versjonen. Demoen trenger ingen av dem.

| Variabel | Hva den gjør | Standard | Når den trengs |
|---|---|---|---|
| `EODHD_API_KEY` | Nøkkelen til EODHD, som hentingen bruker til sluttkursene | Ingen | Til hentingen i den ekte versjonen. Webserveren og demoen trenger den ikke |
| `OSE_KI_TJENESTE` | Om hentingen lager KI-tekst, og med hva: `av`, `lokal` (Gemma i Ollama), eller `gemini`, `anthropic` eller `openai` med egen nøkkel | `lokal` etter steg 6, fordi `.env.example` har `OSE_KI_TJENESTE=lokal`. Står variabelen ikke i `.env`, gjelder `lokal` også da, og en tom verdi gir ingen KI-tekst. Svarer ikke Ollama, lages ingen KI-tekst, og hentingen sier hvorfor | Når du vil velge en annen tjeneste, eller slå KI-teksten av |
| `OSE_KI_OLLAMA_URL` | Adressen til Ollama | `http://127.0.0.1:11434`, og `http://ollama:11434` i Docker. Vinduet på Windows skriver `http://127.0.0.1:11435` for sin egen Ollama | Bare med uv, når Ollama ikke svarer på standardadressen |
| `OSE_KI_GEMINI_NOKKEL` | Din egen nøkkel til Gemini | Ingen | Bare med `OSE_KI_TJENESTE=gemini` |
| `OSE_KI_ANTHROPIC_NOKKEL` | Din egen nøkkel til Anthropic API | Ingen | Bare med `OSE_KI_TJENESTE=anthropic` |
| `OSE_KI_OPENAI_NOKKEL` | Din egen nøkkel til OpenAI API | Ingen | Bare med `OSE_KI_TJENESTE=openai` |

`OSE_DEMO` og `OSE_I_DOCKER` settes av `compose.yaml` og `Dockerfile`, og skal ikke i `.env`. Med uv slås demoen på med `--demo`.

</details>

<a name="ki-teksten"></a>

<details>
<summary>Den lokale modellen for KI-teksten (valgfri)</summary>

Den lokale modellen er valgfri. Appen virker uten KI-tekst, og demoen trenger den ikke, fordi den har ferdige KI-tekster. Hentingen kan lage en KI-tekst for hver aksje, med en modell som kjører på maskinen: Gemma i Ollama, i Docker, med grafikkortet. Med adressen som står som standard, sendes ingenting ut. KI-teksten står på i `.env.example` (`lokal`). Svarer ikke Ollama, lages ingen KI-tekst, hentingen sier hvorfor i én linje, og kursene hentes som før. Sidene sier da for siste børsdag at teksten lages når kursene hentes, på en maskin med en språkmodell, med en lenke hit.

Det trengs et grafikkort fra NVIDIA med driver, og at Docker Desktop kan bruke det. Uten det starter ikke Ollama i Docker. Uten Docker kjører Gemma også uten grafikkort, se under.

Bare første gang: start Ollama, og hent modellen til volumet `ose-ki-ollama`.

```
docker compose --profile ki up -d ollama
```

```
docker compose exec ollama ollama pull gemma4:e4b
```

Slå på KI-teksten: sett `OSE_KI_TJENESTE=lokal` i `.env`. Står variabelen ikke i `.env` i det hele tatt, er den også på.

Før hver henting med KI-tekst må Ollama kjøre:

```
docker compose --profile ki up -d ollama
```

Så hentes det som vanlig. Med uv når hentingen Ollama på http://127.0.0.1:11434, og i Docker på tjenestenavnet. Stopp Ollama etterpå:

```
docker compose --profile ki down
```

Hentingen sjekker først at Ollama svarer og har modellen. Så laster den modellen i minnet og venter i høyst 10 minutter, med en linje hvert minutt. Gjør Ollama ikke det, eller blir modellen ikke klar, lages ingen KI-tekst, og utskriften sier hvorfor. Start Ollama, eller lukk programmer som bruker mye minne, og kjør samme kommando igjen samme kveld, før midnatt: da lages tekstene. Den ekte versjonen gjør det også når den startes på nytt. Har basen dagens kurs for alle aksjene, gir det 0 kall til EODHD. Mangler noen aksjer dagens kurs, gjør samme kommando et nytt forsøk for dem, og det bruker kall. Svarer Ollama, men modellen feiler for en aksje, får aksjen en rad om det. Et tomt svar gjelder bare den ene aksjen: tekstene for de andre aksjene og for dagen lages som vanlig. Et tidsavbrudd, eller at Ollama ikke svarer lenger, gjelder tjenesten: da kalles modellen ikke for resten av aksjene den kvelden, og de får en rad om at modellen ikke ble kalt. Det samme skjer etter tre slike på rad, altså tre svar uten tekst etter hverandre. Radene står, så en aksje med en slik rad får ikke tekst den dagen (FR-604).

Første gang språkmodellen starter, tar det noen minutter, fordi den lastes inn i minnet. Har maskinen lite ledig minne, går det tregere; lukk da andre programmer. Mens den lastes, står «Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … ferdig» i vinduet.

Slå av KI-teksten: sett `OSE_KI_TJENESTE=av` i `.env`.

Modellen ble prøvd på en maskin med 15,7 GB minne og et grafikkort med 8 GB, der Docker Desktop hadde 8,2 GB (`malinger.md` §19).

**Den lokale modellen uten Docker.** Første gang den ekte versjonen startes med dobbeltklikk på Windows, henter vinduet Ollama og Gemma, etter nøkkelen og før første henting, når Ollama ikke svarer med modellen. Vinduet spør ikke, og det trengs ikke administratorrettigheter:

- **Plassen** sjekkes først. Ollama og Gemma trenger om lag 15,3 GB når Ollama mangler, og 9,5 GB når den finnes: 9,5 GB for Gemma, som er den største utgaven Ollama oppgir for `gemma4:e4b`, 4 GB for Ollama og 1,8 GB for zip-fila mens den pakkes ut. Tallene er Ollamas egne, ikke målt. Mangler plassen, hentes ingenting.
- **Ollama** hentes som zip-fila fra Ollamas utgivelse på GitHub, `ollama-windows-amd64.zip`, og pakkes ut i `%LOCALAPPDATA%\OSE Signal\Ollama`. Installasjonsprogrammet brukes ikke, fordi det åpner Ollama i et eget vindu og legger den i Oppstart. Har du Ollama fra før, brukes programmet. `ollama serve` startes i bakgrunnen, uten vindu, på sin egen port, 11435, og vinduet skriver `OSE_KI_OLLAMA_URL=http://127.0.0.1:11435` i `.env`, så hentingen finner den. Ollama i Docker for kveldsjobben og en Ollama du har startet selv, bruker 11434, så de kolliderer ikke, og en Ollama på 11434, også hos en annen Windows-bruker, får ikke vinduet til å hoppe over installasjonen. Står det en adresse i `.env` fra før, brukes den.
- **Gemma** hentes av Ollama. For Ollama og Gemma viser vinduet framdriften i MB og prosent, for eksempel «Henter Gemma … 45 % (4 275 av 9 500 MB)», for hvert femte prosent og ellers hvert halve minutt mens noe kommer. Detaljene, som adressen til zip-fila og stegene fra Ollama, står i loggfila `data\start.log`. Det er ingen samlet tidsgrense, fordi tregt nett ikke er en feil.

Står en del stille i 20 minutter, eller feiler noe, for eksempel uten nett, sier vinduet hva som skjedde i én linje, og appen starter uten KI-tekst. Ingenting huskes, så neste start prøver igjen. Et «ikke nå» fra før, i `data\ki-nei-ekte`, gjelder fortsatt: er fila slettet, hentes Gemma neste gang. Når modellen er klar, skriver vinduet `data\ki-modell-klar`, og siden sier at språkmodellen er klar til teksten kommer. Hentingen skriver fila når modellen har gitt tekst, også når modellen er hentet for hånd eller på Mac, og sletter den når modellen eller nøkkelen ikke virker. Da viser siden lenken igjen. Ollama fra vinduet kjører til du logger av, også når appen er stoppet, og fjernes ved å slette mappa `%LOCALAPPDATA%\OSE Signal`. Vil du gjøre det selv, er det to kommandoer i et terminalvindu på Windows: først `winget install --id Ollama.Ollama --exact --source winget`, og så `ollama pull gemma4:e4b`. På Mac installeres Ollama fra https://ollama.com/download, og modellen hentes med den samme `ollama pull`. Ollama starter når du logger inn. Med uv når hentingen den på http://127.0.0.1:11434. Gemma kjører også uten grafikkort, men tregere (`malinger.md` §19).

**På Mac** henter ikke vinduet Gemma. Der installeres Ollama og hentes modellen for hånd, som over, eller du bruker en egen API-nøkkel, se «Egen nøkkel til Gemini, Anthropic eller OpenAI» under.

</details>

<details>
<summary>Egen nøkkel til Gemini, Anthropic eller OpenAI (valgfri)</summary>

I stedet for den lokale modellen kan hentingen la en tjeneste du selv har valgt, skrive KI-teksten, med din egen nøkkel og på dine egne vilkår. Det trengs verken grafikkort eller Ollama. Ingen nøkkel følger med appen eller repoet.

| Tjeneste | `OSE_KI_TJENESTE` | Nøkkelen i `.env` | Modellen |
|---|---|---|---|
| Gemini | `gemini` | `OSE_KI_GEMINI_NOKKEL` | Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`), som kan brukes med en gratis nøkkel |
| Anthropic API | `anthropic` | `OSE_KI_ANTHROPIC_NOKKEL` | Claude Haiku 5.5 (`claude-haiku-5-5`) |
| OpenAI API | `openai` | `OSE_KI_OPENAI_NOKKEL` | GPT-6 Luna (`gpt-6-luna`) |

Slå den på: sett for eksempel `OSE_KI_TJENESTE=gemini` i `.env`, og lim inn nøkkelen etter `OSE_KI_GEMINI_NOKKEL=`. Så hentes det som vanlig.

Startskriptet spør ikke om en egen nøkkel: sett den i `.env` som over. Med en annen tjeneste enn `lokal` i `.env` henter ikke vinduet Gemma. En API-nøkkel er ikke det samme som et abonnement på ChatGPT eller Claude. Nøkkelen prøves ikke før første henting, og er den feil, sier hentingen det. Valget endres senere i `.env`: rett `OSE_KI_TJENESTE` og nøkkelen, eller sett `OSE_KI_TJENESTE=lokal` for den lokale modellen. Hentingen hver kveld med Oppgaveplanlegging velger selv: lokal når Ollama i Docker svarer, ellers av.

Det du bør vite før du slår den på:

- **Grunnlaget sendes til tjenesten du har valgt.** Det er reglene for teksten og bare våre egne resultater for hver aksje, uten navnet: fortegnet for de tre sjekkene, styrken og retningen. Fra prompten versjon 4 kommer også om hovedindeksen og aksjen selv steg, falt eller var uendret den dagen, når basen har dem, med aksjen regnet mot forrige kurs, som endringen i tabellen, og en ferdig setning om aksjen gikk samme vei som hovedindeksen eller motsatt, som modellen bruker ordrett eller ikke. Hovedindeksen og setningen kommer bare med når aksjens forrige kurs er fra forrige børsdag, så de er regnet over den samme dagen. Fra versjon 5 kommer også antallene i tre mønstre appen regner ut av signalene og kursene som er lagret: hvor mange av de siste 20 børsdagene signalet hadde hver retning, hvor mange av de siste 5 børsdagene aksjen gikk samme vei som hovedindeksen, og hvor mange ganger retningen skiftet den siste måneden. Bransjen og hvor mange aksjer i lista som steg og falt, sendes ikke med grunnlaget for hver aksje: appen skriver dem selv over teksten, bransjen bare når minst to aksjer i bransjen har en endring den dagen. Hvor mange børsdager på rad signalet har vært slik, sendes ikke: det ble tatt ut 25.10, og appen skriver det selv over teksten. Teksten om dagen er ett kall til, og den får mer: navnene på høyst fem av aksjene som skilte seg ut, med styrken og retningen, og bransjene med minst to aksjer, med hvor mange som steg og hvilken som steg og falt mest. Ingen kurser, volumer, prosenter eller tekster fra EODHD sendes. Med den lokale modellen sendes ingenting ut.
- **Det kan koste hos dem.** Hver henting gir ett kall per aksje med vurdering, opptil 18, og ett for teksten om dagen. Prisen og grensene står hos tjenesten.
- **Nøkkelen skal aldri deles.** Den står bare i `.env`, som aldri committes, og sendes bare til tjenesten den hører til, i en header. Appen skriver den aldri ut.
- **Du må ikke ha sagt ja til at tjenesten trener på innholdet.** Vilkårene vi har lest, sier at det som sendes gjennom API-et, ikke brukes til trening uten samtykke. For Gemini gjelder det i EØS også gratisnøkkelen. Sitatene står i [`docs/kilder-og-rettigheter.md`](kilder-og-rettigheter.md), «Betingelse 4 og KI-tjenestene (2026-10-04)».

Det er én tjeneste per henting. Hentingen sjekker nøkkelen før noe sendes. Mangler den, eller har den tegn som ikke kan sendes, for eksempel et mellomrom inne i den, skrives ingen rader i KI-loggen, og utskriften sier hvilken variabel det gjelder. Legg den inn og kjør samme kommando igjen samme kveld, før midnatt: da lages tekstene. Har basen dagens kurs for alle aksjene, gir det 0 kall til EODHD. Feiler tjenesten for én aksje, for eksempel fordi nøkkelen er feil, tjenesten ikke svarer, eller kvoten hos dem er brukt, kalles den ikke for resten av aksjene den kvelden, og alle får en rad i KI-loggen om det. Radene står, så ingen av dem får tekst den dagen, heller ikke om du retter det og henter igjen samme kveld (FR-604). Et tomt svar, et svar som ble kortet av, eller et avslag gjelder bare den ene aksjen: den får en rad om det, og de andre aksjene og dagen får teksten sin. Etter tre slike på rad kalles tjenesten ikke for resten. Hentingen går ikke over til en annen tjeneste, så grunnlaget sendes aldri til en tjeneste du ikke har valgt. Utskriften sier hvilken tjeneste teksten lages av. Kursene hentes som før.

Slå av KI-teksten: sett `OSE_KI_TJENESTE=av` i `.env`.

</details>

<details>
<summary><a name="hentingen-hver-kveld"></a>Hentingen hver kveld med Oppgaveplanlegging (Windows, valgfri)</summary>

En jobb i Oppgaveplanlegging kan hente for deg hver kveld, med den samme kommandoen som du kjører selv, `uv run python src/fetch_prices.py`. Jobben går hver dag kl. 22:15, og igjen kl. 22:45, 23:15 og 23:45, så aksjer som mangler dagens kurs, prøves på nytt med kallene som er til overs. En ny kjøring starter ikke mens en går, og en kveld PC-en er av eller du ikke er logget inn, hentes ikke senere.

Etter hentingen kjører jobben `uv run python src/fetch_prices.py --maal-omsetning` i hver kjøring (story 2.13). Den måler median omsetning de siste tre månedene for de neste aksjene i lista over Oslo Børs, med alle kallene som er igjen av dagens, også på dager børsen er stengt. Den bruker aldri bonuskvoten, og den venter til hentingen har kursene for alle aksjene i lista, så hentingen og nye forsøk får kallene først. Startes målingen kl. 23:45 eller senere, som i jobbens siste kjøring, går den likevel med kallene som er igjen når en kurs mangler, og den sier hvor mange av aksjene i lista som mangler. Vinduet er tre måneder bakover fra børsdagen og står ved hvert tall. Når alle er målt, måles de eldste på nytt først. Lørdag måles først de 20 mest omsatte utenfor lista, etter den siste målingen fra før helgen, og søndag de av dem som ikke ble målt lørdag (story 2.20); loggen har da en linje som begynner med «Lørdagsmålingen:» eller «Søndag som reserve for lørdagsmålingen:», med hvor mange som er i gruppa, og hvor mange av dem som er målt i helgen. Er børsen stengt på en hverdag, gjelder det samme for hele den stengte perioden, for eksempel 24.–27.12: de 20 måles én gang, fra den første stengte dagen, og linja begynner med «Målingen i den stengte perioden fra» og datoen (story 2.30). Tallet og datoen står i tabellen `omsetning` i basen, og rådataene i `data/raa/omsetning<n>-raa-<dato>.json`. Lista over Oslo Børs leses fra den nyeste `symbolliste-OL-<dato>.json` i `data/db/boerslista/` eller `data/proever/`; uten en lagret liste bruker målingen 0 kall. Hentingen henter lista med 1 kall når den mangler i basen, med kall som er igjen av dagens og aldri fra bonuskvoten, og lagrer svaret urørt i `data/db/boerslista/` (story 8.46). En dag børsen er stengt, henter hentingen lista på nytt med 1 kall før målingen når den nyeste i `data/db/boerslista/` er eldre enn 6 dager, eller ingen er lagret der, høyst ett forsøk om dagen, og `uv run python src/fetch_prices.py --hent-boerslista` henter den med en gang (story 2.29). En ny liste med under halvparten så mange aksjer som den gamle lagres, men leses ikke inn.

Med `--med-bonuskvoten` i tillegg, `uv run python src/fetch_prices.py --maal-omsetning --med-bonuskvoten` (story 2.13b), måles bare aksjene i lista over Oslo Børs som ikke har en rad i tabellen `omsetning`, i samme rekkefølge og uten aksjene i appens liste. Den bruker kallene som er igjen av dagens og så bonuskvoten, og tar ikke et kall fra bonuskvoten som ville gitt under 200. Kallene av dagens brukes også når bonuskvoten alt er under 200, fordi de ikke trekker fra den. Startes den før kl. 06:00, måler den til børsdagen før, så en kjøring etter midnatt måler til kvelden før. Tre kall på rad som feiler uten svar om at tickeren ikke finnes, stopper den. Startes den mens jobben henter eller måler, stopper den med 0 kall og kode 7 (story 2.28). Valget ble laget for én kjøring 10.11, og jobben bruker det ikke. Uten valget bruker målingen aldri bonuskvoten.

Jobben kjører fra en egen arbeidskopi av main (`git worktree`), ikke fra mappa du jobber i. Før hver kjøring flyttes arbeidskopien til commiten main hadde ved midnatt, så det som flettes en dag, går først neste kveld. `data/` og `.env` i arbeidskopien er lenker til mappa du jobber i, så basen og nøkkelen er de samme, og nøkkelen kopieres ikke. Jobben starter Docker Desktop og Ollama hvis de ikke kjører. Svarer de ikke innen tre minutter til sammen, hentes det uten KI-tekst. Det jobben startet selv, stopper den etterpå. Før Docker Desktop og Ollama startes, sjekker jobben med `uv run --no-sync python src/dagen_ferdig.py` om børsdagen alt er ferdig: kursene og vurderingene for aksjene i lista, hovedindeksen og KI-tekstene. Basen leses bare, uten nøkkel og uten kall. Er alt der, startes verken Docker Desktop eller Ollama, og hentingen (0 kall) og målingen går som før, uten KI-tekst. Mangler noe, eller feiler sjekken, går kjøringen som før.

Alt jobben gjør, står i loggen `data/logg/kveldshenting-<dato>.log` i mappa du jobber i, én fil per kveld. Nøkkelen skrives aldri ut.

Jobben avslutter med koden fra hentingen, og Oppgaveplanlegging viser koden fra kveldens siste kjøring som `LastTaskResult`. Kode 0 betyr at alt er hentet. Kode 1 betyr at noe som skulle vært hentet, mangler eller feilet, eller at skriptet stoppet før hentingen. Kode 3 betyr at bare hovedindeksen feilet. Kode 4 betyr at det eneste som mangler, er aksjer du begynte å følge etter kveldens henting, og som det ikke var kall igjen til. Det er i orden, og kursene hentes ved neste henting. Kode 7 betyr at en annen henting kjørte samtidig, for eksempel vinduet etter kl. 22 eller en henting for hånd, og at kjøringen stoppet med 0 kall før kvoten ble lest (story 2.28). Den andre hentingen henter det som mangler. Koden fra hver kjøring står i loggen, i linja «Hentingen avsluttet med kode …».

Slå den på, i PowerShell i mappa du jobber i, med arbeidskopien ved siden av:

```
git worktree add --detach ..\G74-lund-osen-jobb origin/main
```

```
cmd /c mklink /J ..\G74-lund-osen-jobb\data data
```

```
New-Item -ItemType HardLink -Path ..\G74-lund-osen-jobb\.env -Target .env
```

```
powershell -NoProfile -ExecutionPolicy Bypass -File start\legg-inn-kveldshentingen.ps1 -Arbeidskopi ..\G74-lund-osen-jobb -FoersteDato 2026-10-29
```

Uten `-FoersteDato` går den første gang i kveld, hvis den legges inn før kl. 22:15. Er commiten fra midnatt eldre enn jobben, stopper den og sier det i loggen, og går fra neste kveld. Lager du `.env` på nytt, må lenken også lages på nytt; ellers stopper jobben og sier det i loggen.

Slå den av:

```
powershell -NoProfile -ExecutionPolicy Bypass -File start\ta-bort-kveldshentingen.ps1
```

Arbeidskopien, `data/` og loggene står etterpå.

<a name="nattkjoeringen"></a>**Nattkjøringen kl. 02:15 (valgfri).** En egen jobb i Oppgaveplanlegging, «OSE Signal nattkjøring», kan hente forrige børsdag kl. 02:15 når kvelden ikke rakk det, for eksempel fordi PC-en sov eller kallene var brukt opp (story 2.28). Den kjører det samme skriptet som kveldsjobben, `start\kveldshenting.ps1`, med `-Natt`, fra den samme arbeidskopien. Med `-Natt` flyttes arbeidskopien til commiten main hadde ved midnatt dagen før, den samme som kveldsjobben brukte kvelden før. Ellers går kjøringen som kveldsjobben: hentingen henter forrige børsdag når den mangler, og bruker 0 kall når kvelden har hentet den. Kvoten nullstilles ved midnatt GMT, kl. 01 om vinteren og kl. 02 om sommeren, så kl. 02:15 er kallene nye hele året.

Jobben går én gang hver natt. En ny kjøring starter ikke mens en går, og den stoppes etter en time. Den kan vekke PC-en fra dvale, men bare når strømplanen tillater vekketidtakere. En PC som er slått av, eller der du ikke er logget inn, vekkes ikke, og en natt som går tapt, hentes ikke senere. Da henter snarveien forrige børsdag når appen åpnes om morgenen. Skriptene endrer ingen innstillinger for strøm og dvale. Går to hentinger samtidig, stopper den som startet sist, med 0 kall og kode 7.

Alt nattkjøringen gjør, står i loggen `data/logg/kveldshenting-<dato>.log`, som kveldsjobben bruker, med datoen natta kjøringen går.

Slå nattkjøringen på, i PowerShell i mappa du jobber i, når arbeidskopien over finnes:

```
powershell -NoProfile -ExecutionPolicy Bypass -File start\legg-inn-nattkjoeringen.ps1 -Arbeidskopi ..\G74-lund-osen-jobb -FoersteDato 2026-12-29
```

Uten `-FoersteDato` går den første gang i natt. Legg den inn tidligst dagen etter at nattkjøringen kom i main. Jobben kjører skriptet i arbeidskopien, som står på commiten fra midnatt, og legg-inn-skriptet stopper uten å legge inn jobben når det skriptet ikke kjenner `-Natt` ennå.

Slå nattkjøringen av:

```
powershell -NoProfile -ExecutionPolicy Bypass -File start\ta-bort-nattkjoeringen.ps1
```

Kveldsjobben står urørt når nattkjøringen legges inn eller tas bort.

</details>
