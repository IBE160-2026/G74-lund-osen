# OSE Signal

[![tester](https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml/badge.svg)](https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml)

Gruppe G74 (Ai Ai Ai) i IBE160 Programmering med KI, Høgskolen i Molde, høsten 2026.

OSE Signal viser 15 aksjer på Oslo Børs som omsettes mye, samlet i én oversikt, og med «Følg en aksje» kan lista ha opptil 18. Tre enkle sjekker – trend, bevegelse og interesse (handelsvolum) – gir hver aksje en signalstyrke fra 0 til 3, så en vanlig sparer kan se hva som har endret seg, og hvorfor. Beregningene gjøres med vanlig programkode, og KI kan forklare signalet med ord. Appen gir ikke råd om å kjøpe eller selge. Versjon 1 leveres 15.12.2026, og «Ekstra» under «Status» er det som er ferdig utover briefen.

Vi kalte appen OSE Signal fordi den viser signaler for aksjer på Oslo Børs. OSE står for Oslo Stock Exchange. Ordet «Signal» viser til de tre tingene vi sjekker for hver aksje: trend, bevegelse og interesse. Jo flere av sjekkene som gir utslag, desto sterkere blir signalet.

**Innhold:** [Kom i gang](#kom-i-gang) · [Status](#status) · [Tester](#tester) · [Dokumentene](#dokumentene) · [Mappestruktur](#mappestruktur) · [Medlemmer](#medlemmer)

Til faglærer:

**Demoen:** dobbeltklikk «Start demoen» ([Enklest: dobbeltklikk](#enklest-dobbeltklikk-uten-docker)). Demoen har oppdiktede tall og trenger verken konto eller nøkkel. Første gang åpner omvisningen seg selv, og du finner den igjen under «Omvisning» øverst.

**Den ekte versjonen:** last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der ([den ekte versjonen](#den-ekte-versjonen)). Den starter bare i en kopi fra ZIP-fila, ikke i en klon, og viser ekte kurser. Første gang trenger den en gratis nøkkel fra EODHD. Lag en gratis konto hos EODHD, kopier nøkkelen derfra og lim den inn når vinduet spør. KI-teksten skrives av Gemma, en gratis språkmodell som vinduet på Windows tilbyr å hente til maskinen første gang. Den trenger mye minne, og er prøvd med 15,7 GB. Du kan også bruke en egen nøkkel til en KI-tjeneste. Uten modell virker appen, men uten KI-tekst. Demoen har ferdige KI-tekster og trenger ingen modell.

**Snarvei:** på Windows spør vinduet første gang om det skal lage en snarvei på skrivebordet, «OSE Signal (demo)» for demoen og «OSE Signal» for den ekte. Begge kan ligge på samme maskin.

**Med Docker Desktop:** [steg 1–4](docs/installasjon.md#med-docker-desktop), så [demoen](docs/installasjon.md#demoen).

- Testene: de automatiske, med to kommandoer etter at uv er installert: [Tester](#tester)
- Dokumentene:
  - [Product Brief](_bmad-output/planning-artifacts/product-brief.md), arbeidskravet: versjon 8 etter [tilbakemeldingen 06.10](_bmad-output/planning-artifacts/tilbakemelding-product-brief.md), låst i taggen `arbeidskrav-product-brief-v8`
  - Plan og krav: [PRD](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md) (skrevet om 12.11 etter tilbakemeldingen fra faglærer; versjonen ved fristen står i taggen `prd-ferdig-2026-11-03`), med [«Kort fortalt»](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md#kort-fortalt) først
  - [Arkitektur](_bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md) og [epics og stories](_bmad-output/planning-artifacts/epics.md)
  - [Leveranselista](docs/innlevering.md): kravene i emnet og hvor de står
  - [Vurderingsmatrisen for del 1](docs/vurderingsmatrise.md): status per kriterium
- Prosessen og KI-bruken: [kvalitetssikringen](docs/kvalitetssikring.md), [refleksjonsloggen](docs/reflection-log.md), [brukertestene](docs/brukertest.md) og [de lagrede KI-promptene](docs/ai-prompts/)
  - Designen: KI-assistenten i Claude-appen tegnet designforslaget etter gruppens bestilling og skissene, og gruppen valgte og endret: [historien om designen](docs/designen.md)

![Toppen av oversikten i demoen, med overskriften, ingressen og kortet som forklarer signalet, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs](docs/appen/oversikten-topp-demo.png)
*Toppen av oversikten i demoen, med oppdiktede selskaper og kurser («Eksempeltall»).*

Flere bilder: [14 bilder av appen i demoen](docs/appen/bilder.md).

Appen passer også på smal skjerm (390 px, som en mobil). I versjon 1 svarer den bare på maskinen den kjører på (127.0.0.1), så å åpne den fra mobilen er videre arbeid. Bildene ligger i [`docs/appen/mobil/`](docs/appen/mobil/).

<a name="demoen-og-den-ekte-versjonen"></a>

**Demoen og den ekte versjonen:**

| | Demoen | Den ekte versjonen |
|---|---|---|
| Kurser | Oppdiktede selskaper og kurser («Demoversjon») | Ekte sluttkurser fra Oslo Børs, hentet fra EODHD hver børsdag. Dagens vurdering lagres per aksje |
| Trenger | Ingen konto og ingen nøkkel | En gratis nøkkel fra EODHD |
| KI-tekst | Ferdige tekster for siste dag, også «Børsdagen kort fortalt». De fleste er laget én gang med Gemma, og noen er skrevet for hånd i de faste formene og merket slik | På: Gemma på maskinen, som vinduet i Windows tilbyr å hente første gang, eller en egen nøkkel til en KI-tjeneste. Uten modell lages ingen tekst, og siden sier hvordan den slås på. Stopper kontrollen en tekst, sier siden hvorfor |
| KI-tekst for tidligere dager | Bare for siste børsdag, og aksjesiden for en tidligere dag lenker dit | Teksten hentingen laget den kvelden. Dagene som er regnet i ettertid, har ingen |
| Klar | Med en gang | Etter første henting, som kan startes når som helst. Før kl. 22 på en børsdag henter den forrige børsdag. Første henting og nye forsøk på kurser som mangler, bruker aldri bonuskvoten hos EODHD. Hentingen etter kl. 22 samme dag tar resten fra bonuskvoten hvis den dekker det, og ellers bruker den 0 kall. Børsdagene før får signalet regnet i ettertid av kursene, merket «i ettertid» og uten KI-tekst |
| Dagen | Fast: fredag 09.10.2026 | Den siste børsdagen som er hentet |
| Endringer i lista | Tas ikke i bruk, fordi demoen ikke henter | Venter på hentingen etter kl. 22 |
| «Følg en aksje» | 27 oppdiktede selskaper på «Demo Børs» | Aksjene på Oslo Børs, etter lista fra 22.10.2026 |
| Nivåene for omsetning | Tre nivåer, med oppdiktet omsetning | Tre nivåer, med omsetningen hentingen har målt |
| Notatene | Bare til demoen startes på nytt, fordi demobasen lages på nytt ved hver start | Lagres i basen på maskinen |
| Neste henting | Står ikke, fordi demoen ikke henter | Bak «Oppdatert» øverst står når nye kurser tidligst kan hentes |
| Investorsiden | En oppdiktet side i appen, i samme fane | Selskapets egen side, i en ny fane, når appen har adressen |
| «Åpne eodhd.com» | En side i appen med en tegning laget av KI, fordi demoen ikke trenger nøkkel | Registreringen hos EODHD, i en ny fane |

<a name="kom-i-gang"></a>

## Kom i gang: nedlasting og installasjon

<a name="enklest-dobbeltklikk-uten-docker"></a>

### Enklest: dobbeltklikk (anbefalt)

1. **Last ned koden** med [den direkte lenken](https://github.com/IBE160-2026/G74-lund-osen/archive/refs/heads/main.zip).
2. **Pakk ut.** Windows: høyreklikk fila i Nedlastinger og velg «Pakk ut alle». Mac: dobbeltklikk fila. Ikke start fra inne i ZIP-fila.
3. **Åpne `G74-lund-osen-main` og dobbeltklikk «Start demoen».** Bruk den innerste mappa, der README ligger. På Windows: den uten `.command`.
4. **Svar `j`** og trykk Enter hvis vinduet spør om uv. Nettleseren åpner appen når den er klar, første gang etter noen minutter.
5. **Lukk vinduet** for å stoppe appen.

**Første gang** kan Windows og Mac stoppe fila, fordi den er lastet ned fra nettet. Slik går du videre: [Windows](docs/hjelp.md#windows-advarer-mot-fila) og [Mac](docs/hjelp.md#mac-sier-at-fila-ikke-kan-åpnes). På Windows spør vinduet også om det skal lage snarveien «OSE Signal» med ikonet på skrivebordet, eller «OSE Signal (demo)» for demoen, før nettleseren åpner appen. Første gang starter omvisningen av seg selv på oversikten, og «Omvisning» øverst starter den igjen.

<a name="den-ekte-versjonen"></a>**Ekte kurser:** last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der, i stedet for «Start demoen». Den spør etter en gratis nøkkel fra EODHD første gang, og starter bare i en kopi fra ZIP-fila, ikke i en klon. Første gang tilbyr den også å hente Gemma, en gratis språkmodell som skriver KI-teksten på maskinen (prøvd med 15,7 GB minne), eller å bruke din egen API-nøkkel. Feiler «Hent Gemma», prøv en gang til. Appen virker også uten KI-tekst. Docker, uv, Linux, hjelp når du står fast og mer for den som vil: [Installasjonen](docs/installasjon.md).

<a name="api-noekler"></a>**API-nøkler:** appen kjøres lokalt på maskinen. Ingen nøkkel følger med appen eller repoet.
- **Demoen** trenger ingen nøkkel.
- **Den ekte versjonen** trenger `EODHD_API_KEY`, en gratis nøkkel fra [eodhd.com](https://eodhd.com). Den som vil prøve den, lager sin egen gratis konto hos EODHD, fordi vilkårene ikke lar oss dele vår nøkkel eller dataene. Startskriptet spør etter nøkkelen første gang og skriver den i `.env`. Gratisnivået gir 20 kall i døgnet, og hentingen bruker ett kall per aksje og ett for hovedindeksen.
- **KI-teksten** trenger ingen nøkkel med Gemma på maskinen. En egen nøkkel trengs bare når en KI-tjeneste velges med `OSE_KI_TJENESTE`: `OSE_KI_GEMINI_NOKKEL` for Gemini, `OSE_KI_ANTHROPIC_NOKKEL` for Anthropic eller `OSE_KI_OPENAI_NOKKEL` for OpenAI, og bare den ene.
- **Navnene** står i [`.env.example`](.env.example) og i [Teknologi og nøkler](_bmad-output/planning-artifacts/architecture/teknologi-og-noekler.md).

## Status

Versjon 1 leveres 15.12.2026: 8 punkter ferdig og 8 ekstra ferdig.

<details>
<summary>Ferdig</summary>

- De tre sjekkene, trend, bevegelse og interesse, styrken for hver aksje hver børsdag, også fra 2027, og regelforklaringen på aksjesiden
- Hentingen: kursene og hovedindeksen fra kl. 22, første gang på dagtid, med børsdagskontroll og forsøk med kallene som er igjen
- Oversikten og utseendet fra designforslaget og skissene 06.11, med tydeligere merking, hjelp bak «?» og sortering ved klikk i kolonneraden
- Periodevalget, hovedindeksen over tabellen på forsiden med søylene og som stiplet linje i kursgrafen, og KI-teksten om dagen
- Periodene i kursgrafen med «Vis dagen», sjekkene, justeringsdagene, signaldagene, datoene og månedsmerkene, lenken til investorsiden og signalet dag for dag
- Min liste, med stjernen foran hvert selskap, ferdige lister, egne aksjer og «Innstillinger», og børsometeret som et kart, med knappene
- KI-teksten forklarer sjekkene og mønstrene, fra en lokal modell eller egen nøkkel, med bryter, bare tekster som besto kontrollen
- Docker for begge versjonene, og demoen med alle 10 fargekombinasjonene av de tre sjekkene, KI-tekst fra Gemma og investorsider

</details>

<details>
<summary>Ekstra, ferdig</summary>

- Målingen av omsetning for aksjene som ikke var målt, og tre nivåer for omsetning på «Følg en aksje»
- Egne notater på aksjesiden, og alle notatene i et panel fra knappen øverst
- Ikonet i fanen og snarveien i Windows, også for demoen, med spørsmålet før nettleseren og tilbudet om Gemma første gang
- Faste bransjer, «Følg en aksje» med hele lista og «Din egen liste: kom i gang» i tre steg
- «Omvisning», som går gjennom oversikten og de andre sidene, og starter av seg selv første gang
- Bak «Oppdatert» øverst: når nye kurser tidligst kan hentes, i den ekte versjonen
- «De 15 mest omsatte» på hele børsen som ferdig liste, ved siden av bransjelistene
- «Din egen liste: kom i gang» som tavla, styrken for én dag likt overalt, og sidene på smal skjerm

</details>

<details>
<summary>Neste i v1</summary>

- Prøven av README-en på en ren maskin, når alt i v1 er bygget

</details>

Det som står under «Ekstra», er ikke lovet i briefen. Det er ferdig og testet før README-prøven, og etter prøven kommer bare rettinger av det prøven finner. [PRD-en](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md#kjerne-ekstra-og-senere) skiller det briefen lover, fra det som er ekstra.

«Ferdig» betyr flettet til main. Rundt appen er dette også ferdig: brukertesten med én person, README-en med demoen først og installasjonen med bilder i en egen fil, ruff i CI og i testene, den oppdaterte kvalitetssikringen og et ryddigere repo uten kopien av BMAD-skillene. Hentingen fyller hull i kursserien neste gang den henter. Fra 29.10 går hentingen av seg selv hver kveld på en PC i gruppen, og etterpå måler den omsetningen for andre aksjer på Oslo Børs med kallene som er igjen av dagen. Det som bygges etter demoen, skal vises i begge versjonene. Demoen sier selv at en endring i lista ikke tas i bruk der. Børsmeldinger er ikke med i v1, fordi Euronext ikke ga tillatelse til automatisert henting (plan B). Detaljene står i [sprintstatusen](_bmad-output/implementation-artifacts/sprint-status.yaml) og i [planen](_bmad-output/planning-artifacts/epics.md).

## Tester

Testene kjøres med [uv](https://docs.astral.sh/uv/), uten Docker. Har du ikke uv, står installasjonen bak pila under.

<details>
<summary>Har du ikke uv? Slik installerer du den</summary>

**På en ren maskin uten Docker** trenger du bare [uv](https://docs.astral.sh/uv/). Appen krever Python 3.13 eller nyere (`requires-python` i `pyproject.toml`), og uv henter den hvis maskinen ikke har den. Installer uv først, etter [fremgangsmåten hos uv](https://docs.astral.sh/uv/getting-started/installation/).

Windows (PowerShell):

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac (Terminal):

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Blir `uv` ikke funnet etterpå («The term 'uv' is not recognized» eller «command not found: uv»), lukker du vinduet, åpner et nytt og går til mappa, som i [steg 4 med Docker](docs/installasjon.md#med-docker-desktop) i installasjonen.

</details>

Stå i mappa der README og `pyproject.toml` ligger, og kjør:

```
uv sync
```

```
uv run pytest
```

Første `uv sync` laster ned Python og pakkene. Hele testsettet tok mellom 10 og 14 minutter på maskinen vår 08.11.

Er bare dokumentene endret, kjører `uv run pytest --dokumentene` testene som leser README-en, `docs/` eller `_bmad-output/`. Hvilke det er, finnes i koden, og en test i hele settet feiler hvis en test som leser dem, ikke er med.

Alle testene skal bestå. Noen hoppes over fordi de gjelder en annen type maskin, men alle kjøres minst ett sted.

<details>
<summary>Hvilke tester hoppes over, og hvorfor?</summary>

Grunnen står i utskriften når du legger til `-rs`.

**På Windows**, som PC-en vår: testene som bytter tidssone, fordi `time.tzset` ikke finnes der, testen for Unix-sokler, som Python på Windows ikke har, og testene for `start.sh`, skriptet bak dobbeltklikket på Mac, som krever bash, `lsof` og `ps`. De kjøres i CI ved hver push.

**På Linux og Mac:** testene for dobbeltklikket og kveldshentingen på Windows, som krever Windows PowerShell. De kjøres på PC-en vår før hver commit som endrer koden eller testene, og porten og kveldshentingen også i CI på Windows ved hver push.

**På alle maskiner, når noe mangler:**

- Uten Edge eller Chrome hoppes testene som åpner sidene i en nettleser, over. I CI feiler de i stedet.
- Uten IPv6 (`::1`) hoppes testen for den over.
- I en mappe fra ZIP-fila, uten git, hoppes testene som sjekker hva som er sporet i git, over.
- Er port 8000 i bruk, hoppes testene som starter appen på den porten, over.

De kjøres på PC-en vår før hver commit som endrer koden eller testene, og i CI ved hver push.

</details>

<details>
<summary>Slik er testene satt opp: ingen nettkall, ingen ekte data og CI ved hver push</summary>

- Ingen nettkall: `tests/conftest.py` sperrer nettverket i hver test.
- `data/` røres ikke: testene bruker en midlertidig mappe.
- CI kjører på hver push og pull request mot `main`, uten hemmeligheter og uten API-nøkkel.
- ruff kjøres før en commit: `uv run ruff check --fix`, som også sorterer importene, og så `uv run ruff format`. Reglene står i `pyproject.toml`: pyflakes, importene og bugbear, som finner feil og rot, ikke smak. CI kjører `ruff check` og `ruff format --check` før testene, og `tests/test_ruff.py` gjør det samme, så `uv run pytest` feiler hvis noe er glemt.

</details>

Hver story som endrer koden, leveres med tester. Det er vårt svar på hvordan KI-generert kode kvalitetssikres, og alt står i [`docs/kvalitetssikring.md`](docs/kvalitetssikring.md).

## Dokumentene

<details>
<summary>Dokumentlista: plan og krav, arbeidsprosess og kvalitet</summary>

`docs/` viser hvordan vi kom fram til noe og hvilken rolle KI spilte, og `_bmad-output/` viser hva vi kom fram til.

**Plan og krav**

- [Product Brief](_bmad-output/planning-artifacts/product-brief.md): versjon 8, laget etter [tilbakemeldingen fra faglærer 06.10](_bmad-output/planning-artifacts/tilbakemelding-product-brief.md) på versjon 7 (taggen `arbeidskrav-product-brief-v7`), og låst i taggen `arbeidskrav-product-brief-v8` (commit `52023c9`)
- [PRD](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/), med begrunnelser og målinger: skrevet om 12.11 etter [tilbakemeldingen fra faglærer](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/tilbakemelding-prd.md) på versjonen i taggen `prd-vurdert-2026-11-12`, med historikken i [endringsloggen](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd-endringslogg.md)
- [Svaret på tilbakemeldingen på PRD-en](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/tilbakemelding-prd-svar.md): punkt for punkt hva som er gjort, med tallene for linjer og ord, og [sporingen](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd-sporing.md) av hvert krav til storyene og testene
- [Relevanseksperimentet](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/relevanseksperiment.md)
- [Arkitektur](_bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md)
- [Teknologioversikt fra faglærer](_bmad-output/planning-artifacts/architecture/technology.md): en referanse faglærer la inn 12.11, som beskriver et annet prosjekt, Website V2 hos Pytagoras Forlag, ikke OSE Signal
- [Teknologi og nøkler](_bmad-output/planning-artifacts/architecture/teknologi-og-noekler.md): OSE Signal i samme form, med tjenestene, teknologien, navnene på nøklene og miljøvariablene (aldri verdiene) og en sjekkliste for å sette opp appen igjen
- [Epics og stories](_bmad-output/planning-artifacts/epics.md)
- [Historien om designen](docs/designen.md): hva KI foreslo, og hva gruppen valgte, endret eller avviste, i rekkefølge og med lenker
- [Designregler](_bmad-output/planning-artifacts/designregler.md)
- [Ordlista](docs/ordlista.md): ordene appen, hjelpen og omvisningen bruker, hva de betyr, merket i appen og ordene som ikke brukes (story 8.42)
- [Utdrag fra designtavla 13.10](_bmad-output/planning-artifacts/designutdrag-2026-10-13.md): grunnlaget for planen til story 8.0d
- [Utdrag fra designtavla 08.11](_bmad-output/planning-artifacts/designutdrag-2026-11-08.md): egne aksjer, KI-teksten om dagen og Innstillinger, til story 2.12, 8.10, 8.10b og 10.6
- [UX-spesifikasjonen](_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/): [DESIGN.md](_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/DESIGN.md), hvordan appen ser ut, og [EXPERIENCE.md](_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/EXPERIENCE.md), hvordan den virker, laget 22.11 med bmad-ux fra det som er bygget, med åpne spørsmål til gruppen (story 9.24)
- [Skjermene](docs/skjermene.md): 53 bilder av demoen ordnet etter epic og story, med det kontrollen sjekket under hvert bilde
- [Kontrollsjekken av bransjene 10.11](_bmad-output/planning-artifacts/bransjesjekk-2026-11-10.md): den faste bransjen for hver aksje på Oslo Børs, til story 8.22
- [Endringsforslag 28.09](_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-28.md), godkjent samme dag
- [Endringsforslag 08.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-08.md): femten idéer inn i v1, godkjent samme dag
- [Endringsforslag 13.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-13.md): den samlede endringen fra samlelista, godkjent samme dag
- [Endringsforslag 19.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-19.md): endelig v1 er det briefen v8 lover, og resten er ekstra, godkjent samme dag
- [Kilder og bruksvilkår](docs/kilder-og-rettigheter.md), med e-postene til [EODHD](docs/epost-til-eodhd.md) og [Euronext](docs/epost-til-euronext.md)
- [Leveranseliste](docs/innlevering.md)
- [Installasjonen](docs/installasjon.md): Docker, uv, Linux, «Står du fast?» og «Mer for den som vil», flyttet fra «Kom i gang»
- [Hjelp til «Kom i gang»](docs/hjelp.md): spørsmål og svar, sortert etter steg

**Arbeidsprosess og kvalitet**

- [Sprintstatus og story-spesifikasjoner](_bmad-output/implementation-artifacts/)
- [Kvalitetssikring](docs/kvalitetssikring.md)
- [Vurderingsmatrise for del 1](docs/vurderingsmatrise.md)
- [UX-loggen](docs/ux-logg.md): hva vi har sett og gjort for brukeropplevelsen fra starten, og funnene som står åpne før brukertesten
- [Brukertesten](docs/brukertest.md): skjemaet for story 8.1 og 10.4, tatt 10.11; brukertest 2 tatt 05.12
- [Den heuristiske evalueringen](docs/heuristisk-evaluering.md): demoen gått gjennom mot de ti heuristikkene 17.11, med funn og forslag før brukertest 2
- [Brukslogga](docs/brukslogg.md): dagene gruppen bruker appen fra 4.11, for «Adopsjon» og «Fortsatt bruk» i §7 i PRD-en
- [Kontrollrapport 22.09](docs/kontroll-2026-09-22.md), med [rettingsplanen](docs/kontroll-2026-09-22-plan.md)
- [Kontrollrapport 26.09](docs/kontroll-2026-09-26.md)
- [Refleksjonslogg](docs/reflection-log.md) og [lagrede KI-prompts](docs/ai-prompts/)

</details>

## Mappestruktur

<details>
<summary>Mappene og filene i repoet</summary>

- [`src/`](src/) og [`tests/`](tests/) — applikasjonen og testene
- [`docs/`](docs/) — arbeidsprosessen, [`docs/installasjon.md`](docs/installasjon.md) med Docker, uv og resten av installasjonen, og [`docs/hjelp.md`](docs/hjelp.md) med spørsmål og svar til «Kom i gang»
- [`docs/bilder/readme/`](docs/bilder/readme/) — de tre skjermbildene i [`docs/installasjon.md`](docs/installasjon.md): [`engine-running.png`](docs/bilder/readme/engine-running.png), [`github-download-zip.png`](docs/bilder/readme/github-download-zip.png) og [`powershell-mappa.png`](docs/bilder/readme/powershell-mappa.png)
- [`docs/bilder/investorsider/`](docs/bilder/investorsider/) — de 15 tegningene laget av KI til investorsidene i demoen, godkjent 24.10: SVG-ene, forhåndsvisningene, [`LESMEG.md`](docs/bilder/investorsider/LESMEG.md) og [`bobler.json`](docs/bilder/investorsider/bobler.json)
- [`docs/skisser/2026-11-06/`](docs/skisser/2026-11-06/) — skissene av aksjesiden og børsometeret laget av KI i chatten 06.11, etter gruppens gjennomgang, med oppdiktede selskaper og tall: fem PNG-er og [`docs/skisser/2026-11-06/LESMEG.md`](docs/skisser/2026-11-06/LESMEG.md) med svarene de bygger på. Bygget 07.11 i 8.20a, 8.20b og 3.4h
- [`docs/appen/`](docs/appen/) — bilder og senere video av appen, bare av demoen, i rekkefølgen på bildesiden, [`docs/appen/bilder.md`](docs/appen/bilder.md): [`oversikten-topp-demo.png`](docs/appen/oversikten-topp-demo.png), [`oversikten-demo.png`](docs/appen/oversikten-demo.png), [`aksjesiden-brfe-demo.png`](docs/appen/aksjesiden-brfe-demo.png), [`signalet-dag-for-dag-demo.png`](docs/appen/signalet-dag-for-dag-demo.png), [`notatene-brfe-demo.png`](docs/appen/notatene-brfe-demo.png), [`slett-notatet-demo.png`](docs/appen/slett-notatet-demo.png), [`investorsiden-brfe-demo.png`](docs/appen/investorsiden-brfe-demo.png), [`boersometeret-demo.png`](docs/appen/boersometeret-demo.png), [`min-liste-demo.png`](docs/appen/min-liste-demo.png), [`din-egen-liste-demo.png`](docs/appen/din-egen-liste-demo.png), [`folg-en-aksje-demo.png`](docs/appen/folg-en-aksje-demo.png), [`notatene-min-liste-demo.png`](docs/appen/notatene-min-liste-demo.png), [`notatpanelet-demo.png`](docs/appen/notatpanelet-demo.png), [`innstillinger-demo.png`](docs/appen/innstillinger-demo.png) og [`vis-meg-rundt-demo.png`](docs/appen/vis-meg-rundt-demo.png). Bildene ved 390 px ligger i [`docs/appen/mobil/`](docs/appen/mobil/): [`oversikten-390-demo.png`](docs/appen/mobil/oversikten-390-demo.png), [`notatene-brfe-390-demo.png`](docs/appen/mobil/notatene-brfe-390-demo.png), [`investorsiden-brfe-390-demo.png`](docs/appen/mobil/investorsiden-brfe-390-demo.png), [`boersometeret-390-demo.png`](docs/appen/mobil/boersometeret-390-demo.png) og [`folg-en-aksje-390-demo.png`](docs/appen/mobil/folg-en-aksje-390-demo.png)
- [`docs/skjermene/`](docs/skjermene/) — bildene til [`docs/skjermene.md`](docs/skjermene.md), av demoen, ett eller to per story med egen skjerm, 1280 px brede
- [`_bmad-output/`](_bmad-output/) — Product Brief, plan, krav og sprintstatus
- [`.github/`](.github/) — testkjøringen og morgensjekken
- [`.logs/`](.logs/) — loggene fra øktene med Claude Code, én mappe per bruker, og issues.md i hver mappe med det som gjenstår
- [`Dockerfile`](Dockerfile), [`compose.yaml`](compose.yaml) og [`.dockerignore`](.dockerignore) — imaget og tjenestene: webserveren, hentingen og demoen
- [`start/`](start/) og [`.gitattributes`](.gitattributes) — start med dobbeltklikk, uten Docker: skriptene bak de fire filene Start demoen og Start den ekte versjonen i rota, for Windows og Mac, og linjeskiftene de trenger. Der står også snarveien på skrivebordet i Windows, som spør før nettleseren åpnes, spørsmålet om KI-modellen første gang den ekte versjonen startes, jobben som henter hver kveld i Oppgaveplanlegging på Windows, og skriptene som legger den inn og tar den bort
- [`_bmad/`](_bmad/) og [`.claude/skills/`](.claude/skills/) — BMAD-rammeverket, ikke skrevet av oss, og skillen sesjonslogg, som kommer fra faglærer
- [`README.md`](README.md) — denne fila: hva appen er, hvordan den startes, status og testene
- [`CLAUDE.md`](CLAUDE.md) — reglene for KI-øktene i repoet, som Claude Code leser når en økt starter
- [`pyproject.toml`](pyproject.toml) og [`uv.lock`](uv.lock) — prosjektet for uv: Python-versjonen, avhengighetene og innstillingene for pytest og ruff, og de låste versjonene av avhengighetene, som uv sync og imaget installerer
- [`.env.example`](.env.example) — malen for .env, uten nøkkel, som den ekte versjonen kopierer første gang
- [`.gitignore`](.gitignore) og [`.mailmap`](.mailmap) — det git ikke skal spore, som nøklene, data/ og _privat/, og navnet og e-postadressen git log viser for hver av oss

Ikke i repoet: API-nøkkelen (`.env`), rådata, basen og demobasen (`data/`), lokale testskript (`local-tests/`) og den private arbeidsmappa (`_privat/`).

</details>

## Medlemmer

Joakim Lund og Marian Osen. Vi diskuterer og avgjør arbeidet sammen. Fra 25.09 har felles commits `Co-authored-by` for den av oss som ikke committet (regel 20 i `CLAUDE.md`).
