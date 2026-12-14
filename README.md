# OSE Signal

[![tester](https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml/badge.svg)](https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml)

Gruppe G74 (Ai Ai Ai) i IBE160 Programmering med KI, Høgskolen i Molde, høsten 2026.

OSE Signal er utviklet for vanlige sparere som ønsker å bruke fem minutter om morgenen på å få en rask oversikt over hvilke aksjer på Oslo Børs det kan være interessant å følge med på.

OSE står for Oslo Stock Exchange, mens Signal viser til de tre faktorene vi undersøker for hver aksje.

- Trend – Hvilken retning har aksjen beveget seg over tid?
- Bevegelse – Har aksjekursen endret seg merkbart?
- Interesse – Handles det flere aksjer enn vanlig?

En kursendring alene forteller ikke hele historien. Ved å se de tre faktorene i sammenheng får vi et bedre bilde av utviklingen. Hver faktor som gir utslag, gir ett poeng. Den samlede signalstyrken går fra 0 til 3.

Appen viser 15 aksjer på Oslo Børs som omsettes mye, fra minst åtte bransjer. Med «Følg en aksje» kan listen utvides til 18 aksjer. Beregningene gjøres med vanlig programkode, mens KI kan forklare signalet med ord. Appen gir ingen kjøps- eller salgsråd.

Versjon 1 er ferdig. Under «Ekstra» i «Status» finner du det som er utviklet utover briefen.

![Toppen av aksjesiden i demoen – navnet, 3 av 3, ↓ Negativ, T -1 B -1 I -1 og «Hvorfor signalet ble 3» med de tre sjekkene, med oppdiktede selskaper og kurser, ikke data fra Oslo Børs](docs/appen/aksjesiden-topp-brfe-demo.png)
*Hva signalet sier: Brattfjell Energi (oppdiktet) fikk 3 av 3 fredag. De tre sjekkene viser hvorfor.*

**Innhold:** [Kom i gang](#kom-i-gang-nedlasting-og-installasjon) · [Status](#status) · [Tester](#tester) · [Dokumentene](#dokumentene) · [Mappestruktur](#mappestruktur) · [Medlemmer](#medlemmer)

---

<a name="kom-i-gang"></a>

## Kom i gang: nedlasting og installasjon

Én ZIP-fil inneholder både den ekte versjonen og demoen.

Vi anbefaler at du prøver den ekte versjonen først. Den viser ekte aksjer og oppdaterte sluttkurser. Du trenger en gratis konto og en egen API-nøkkel hos EODHD. Det er slik vi selv har tenkt å bruke appen i hverdagen.

Demoen kan prøves uten konto eller API-nøkkel. Den bruker oppdiktede selskaper og er et alternativ dersom du ønsker å komme raskt i gang eller opplever problemer med installasjonen. Se [Installasjon av demoen, uten nøkkel](#installasjon-av-demoen-uten-nøkkel) nederst.

<a name="den-ekte-versjonen"></a>
<a name="enklest-dobbeltklikk-uten-docker"></a>

### Den ekte versjonen (anbefalt)

**Før du starter**

- Du trenger internettilgang.
- Første installasjon tar ca. **[[MÅLES: målt tid, gruppen anslår 5–7]]** minutter.
- På Windows trenger du 9,5 GB ledig lagringsplass, eller 15,3 GB dersom Ollama ikke allerede er installert.
- Mac: vi har ikke hatt en Mac å prøve på. Startfilene er testet automatisk på macOS i CI, men ikke av oss på en ekte Mac. Virker de ikke, se [installasjonen](docs/installasjon.md) for Docker eller uv.

**1. Last ned appen**

[Trykk her for å laste ned OSE Signal](https://github.com/IBE160-2026/G74-lund-osen/archive/refs/heads/main.zip)

**2. Pakk ut ZIP-filen**

- Windows: Høyreklikk på ZIP-filen i Nedlastinger og velg «Pakk ut alle».
- Mac: Dobbeltklikk på ZIP-filen.

Åpne deretter mappen `G74-lund-osen-main`. Appen må startes fra den utpakkede mappen. Har du lastet ned før, slett den gamle mappen og ZIP-filen først, så du får siste versjon.

**3. Start installasjonen**

Dobbeltklikk på filen for den ekte versjonen:

- Windows: `Start den ekte versjonen.cmd` (Windows viser den ofte uten `.cmd`, som «Start den ekte versjonen»).
- Mac: `Start den ekte versjonen.command`.

Første gang kommer en sikkerhetsadvarsel. Windows: klikk «Mer informasjon» og så «Kjør likevel». Mac: høyreklikk fila og velg Åpne; fra macOS 15 klikker du «Åpne likevel» under Systeminnstillinger > Personvern og sikkerhet. Mer hjelp: [Windows](docs/hjelp.md#windows-advarer-mot-fila) og [Mac](docs/hjelp.md#mac-sier-at-fila-ikke-kan-åpnes).

**4. Hent din gratis API-nøkkel**

[[8.47 flettet: avsnittet og lista under]]
Når installasjonen ber om en API-nøkkel, åpnes EODHD i nettleseren.

- Opprett en gratis konto, eller logg inn.
- Åpne [dashbordet](https://eodhd.com/cp/dashboard).
- Finn «API token» og trykk på kopiknappen.
- Gå tilbake til installasjonsvinduet (PowerShell på Windows, Terminal på Mac).
- Lim inn nøkkelen: høyreklikk eller Ctrl+V på Windows, Cmd+V på Mac.
- Trykk Enter. På Windows vises nøkkelen som stjerner. Dette er normalt.
[[8.47 ikke flettet: i stedet avsnittet og lista under]]
Spør installasjonsvinduet om uv, skriv j og trykk Enter. Når installasjonen ber om en API-nøkkel, åpner du [eodhd.com](https://eodhd.com/register) i nettleseren.

- Opprett en gratis konto, eller logg inn.
- Åpne [dashbordet](https://eodhd.com/cp/dashboard).
- Finn «API token» og trykk på kopiknappen.
- Gå tilbake til installasjonsvinduet (PowerShell på Windows, Terminal på Mac).
- Lim inn nøkkelen: høyreklikk eller Ctrl+V på Windows, Cmd+V på Mac.
- Trykk Enter. På Windows vises nøkkelen som stjerner. Dette er normalt.
[[/8.47]]

**5. Vent mens installasjonen fullføres**

[[8.47 flettet: de to avsnittene under]]
Appen henter aksjekursene[[8.46 flettet:  og lista over Oslo Børs | 8.46 ikke flettet: (ingenting)]]. På Windows installeres også språkmodellen Gemma, og det opprettes en snarvei på skrivebordet. La installasjonsvinduet stå åpent mens dette pågår.

Når installasjonen er ferdig, åpnes OSE Signal automatisk i nettleseren, og omvisningen starter. Åpnes den ikke, står en lenke i installasjonsvinduet: «Trykk her for å åpne OSE Signal».
[[8.47 ikke flettet: i stedet de to avsnittene under]]
Appen henter aksjekursene[[8.46 flettet:  og lista over Oslo Børs | 8.46 ikke flettet: (ingenting)]]. På Windows spør installasjonsvinduet to ganger, og du svarer innen 30 sekunder: `1` og Enter henter språkmodellen Gemma, og `j` og Enter lager snarveien «OSE Signal» på skrivebordet. La installasjonsvinduet stå åpent mens dette pågår.

Når installasjonen er ferdig, åpnes OSE Signal automatisk i nettleseren, og omvisningen starter.
[[/8.47]]

**6. Avslutt og start appen på nytt**

Lukk installasjonsvinduet for å stoppe appen. Neste gang dobbeltklikker du på:

| Versjon | Windows | Mac |
|---|---|---|
| Den ekte versjonen | snarveien «OSE Signal» | «Start den ekte versjonen» |
| Demoen | snarveien «OSE Signal (demo)» | «Start demoen» |

### Installasjon av demoen, uten nøkkel

Demoen trenger ingen konto, ingen nøkkel og ingen Gemma. Den viser oppdiktede selskaper og kurser, og er veien videre hvis noe ikke virker med den ekte versjonen.

**1.** [Last ned appen](https://github.com/IBE160-2026/G74-lund-osen/archive/refs/heads/main.zip) (samme ZIP-fil som over).

**2.** Pakk ut ZIP-filen og åpne mappen `G74-lund-osen-main`.

**3.** Dobbeltklikk på filen for demoen:

- Windows: `Start demoen.cmd` (Windows viser den ofte uten `.cmd`, som «Start demoen»).
- Mac: `Start demoen.command`.

Første gang kommer den samme sikkerhetsadvarselen som for den ekte versjonen: Windows: klikk «Mer informasjon» og så «Kjør likevel». Mac: høyreklikk fila og velg Åpne; fra macOS 15 klikker du «Åpne likevel» under Systeminnstillinger > Personvern og sikkerhet.[[8.47 ikke flettet:  Spør vinduet om uv, skriv j og trykk Enter.]]

**4.** OSE Signal åpnes i nettleseren, og omvisningen starter.[[8.47 ikke flettet:  Før det spør vinduet på Windows om snarveien «OSE Signal (demo)»: skriv j og trykk Enter innen 30 sekunder.]] Lukk vinduet for å stoppe demoen.

### Forskjellen på den ekte versjonen og demoen

| | Den ekte versjonen | Demoen |
|---|---|---|
| Kurser | Ekte sluttkurser fra Oslo Børs, hentet fra EODHD hver børsdag. Dagens vurdering lagres per aksje | Oppdiktede selskaper og kurser («Demoversjon») |
| Trenger | En gratis nøkkel fra EODHD, og 9,5 GB ledig, eller 15,3 GB hvis Ollama ikke er installert fra før, for KI-teksten på Windows | Ingen konto og ingen nøkkel |
| Klar | Etter første henting, som skjer når appen startes første gang ([[MÅLES: målt tid, gruppen anslår 5–7 minutter]]). Før kl. 22 på en børsdag hentes forrige børsdag. Børsdagene før får signalet regnet i ettertid, merket «i ettertid» og uten KI-tekst | Med en gang |
| KI-tekst | [[8.47 flettet: Gemma på maskinen, installert automatisk første gang på Windows | 8.47 ikke flettet: Gemma på maskinen, som vinduet i Windows tilbyr å hente første gang]], eller en egen nøkkel til en KI-tjeneste.[[8.49 flettet:  Uten modell sier siden hvorfor | 8.49 ikke flettet: (ingenting)]] | Ferdige tekster for siste dag, også «Børsdagen kort fortalt», laget én gang med Gemma |
| Følg en aksje | [[8.46 flettet: Lista over aksjene på Oslo Børs, hentet ved første henting | 8.46 ikke flettet: Lista over aksjene på Oslo Børs, når den er lest inn med `--les-boerslista`]] | De oppdiktede selskapene |
| Dagen | Den siste børsdagen som er hentet | Fast: fredag 09.10.2026 |
| Notatene | Notatkort, ett per aksje, lagret i basen på maskinen | Notatkort, bare til demoen startes på nytt |
| Endringer i lista | Venter på hentingen etter kl. 22 | Tas ikke i bruk, fordi demoen ikke henter |
| Neste henting | Bak «Oppdatert» øverst står når nye kurser tidligst kan hentes | Står ikke |
| Investorsiden | Selskapets egen side, i en ny fane, når appen har adressen | En oppdiktet side i appen, i samme fane |
| «Åpne eodhd.com» | Registreringen hos EODHD, i en ny fane | En side i appen med en tegning laget av KI |

[[BILDER AV DEN EKTE VERSJONEN: «Bilder fra den ekte versjonen uten markedsdata: [Den ekte versjonen](docs/appen/bilder.md#den-ekte-versjonen).» når delen finnes på bildesiden; den finnes ikke 14.12]]

**Flere bilder:** [bildene av appen](docs/appen/bilder.md), også på smal skjerm[[bildehistorikken: «, og [hvordan appen har endret seg](docs/appen/historikk.md), med omvisningen før og nå» når grenen er flettet]].

### KI-teksten

Den ekte versjonen kan bruke Gemma, en gratis språkmodell fra Google som kjører lokalt på maskinen.

**Plassbehov på Windows**

- 9,5 GB ledig diskplass dersom Ollama allerede er installert.
- 15,3 GB ledig diskplass dersom Ollama også må installeres.
- Løsningen er testet på en maskin med 15,7 GB arbeidsminne (RAM).

Første gang Gemma starter, kan det ta litt tid fordi modellen lastes inn i minnet. Har maskinen lite ledig minne, kan det hjelpe å lukke andre programmer.

Dersom det ikke er nok diskplass eller nedlastingen mislykkes, kan du fortsatt bruke appen uten KI-tekst. [[8.49 flettet: Appen forklarer hva som har skjedd | 8.49 ikke flettet: Installasjonsvinduet forklarer hva som har skjedd]][[8.47 flettet:  og forsøker på nytt ved neste oppstart | 8.47 ikke flettet: (ingenting)]].

På Mac kan appen brukes uten KI-tekst eller med egen API-nøkkel til en KI-tjeneste.

<a name="api-noekler"></a>

### API-nøkler

Appen kjøres lokalt. Ingen nøkkel følger med appen eller repoet.
- **Den ekte versjonen** trenger `EODHD_API_KEY`, en gratis nøkkel fra [eodhd.com](https://eodhd.com). Vilkårene lar oss ikke dele vår nøkkel eller dataene, så du lager din egen konto. Vinduet skriver nøkkelen i `.env`. Gratisnivået gir 20 kall i døgnet: 15 aksjer fra start, ett kall hver (med «Følg en aksje» opptil 18), og 1 for hovedindeksen: med 15 aksjer brukes 16 av 20 kall, 4 til overs; med 18 er 1 til overs.[[8.46 flettet:  Første gang går ett kall til lista over aksjene på Oslo Børs. | 8.46 ikke flettet: (ingenting)]] Kall som er igjen om kvelden, brukes til å måle omsetningen for andre aksjer.
- **KI-teksten** trenger ingen nøkkel med Gemma. Vil du heller bruke en KI-tjeneste, velger du den med `OSE_KI_TJENESTE` og legger inn én nøkkel: `OSE_KI_GEMINI_NOKKEL` (Gemini), `OSE_KI_ANTHROPIC_NOKKEL` (Anthropic) eller `OSE_KI_OPENAI_NOKKEL` (OpenAI). Navnene står i [`.env.example`](.env.example) og i [Teknologi og nøkler](_bmad-output/planning-artifacts/architecture/teknologi-og-noekler.md).

**Docker, uv, Linux og hjelp når du står fast:** [Installasjonen](docs/installasjon.md).

---

## Status

Versjon 1 er ferdig: 8 punkter ferdig og 8 ekstra ferdig. README-prøvene ble tatt 07.12, 13.12 og 14.12, og brukertestene står i [docs/brukertest.md](docs/brukertest.md).

### Ferdig

- De tre sjekkene, trend, bevegelse og interesse, styrken for hver aksje hver børsdag, også fra 2027, og regelforklaringen på aksjesiden
- Hentingen: kursene og hovedindeksen fra kl. 22, første gang på dagtid, med børsdagskontroll og forsøk med kallene som er igjen
- Oversikten og utseendet fra designforslaget og skissene 06.11, med tydeligere merking, hjelp bak «?» og sortering ved klikk i kolonneraden
- Periodevalget, hovedindeksen over tabellen med søylene og som stiplet linje i kursgrafen, og KI-teksten om dagen
- Kursgrafen med T, B og I forklart, justeringsdagene, signaldagene og datoene, lenken til investorsiden og signalet dag for dag med merkene forklart
- Min liste med stjernen foran hvert selskap, ferdige lister, egne aksjer og «Innstillinger», og børsometeret som et kart
- KI-teksten forklarer sjekkene og mønstrene med de samme merkene som tabellen, fra en lokal modell eller egen nøkkel, med bryter, bare tekster som besto kontrollen
- Docker for begge versjonene, og demoen med alle 10 fargekombinasjonene av de tre sjekkene, KI-tekst fra Gemma og investorsider

### Ekstra, ferdig

- Målingen av omsetning for aksjene som ikke var målt
- Notatkort på aksjesiden, ett per aksje, og alle notatene i et panel fra knappen øverst
- [[8.47 flettet: Installasjonen uten valg: Gemma, snarveien og nettsiden av seg selv, og ikonet i fanen | 8.47 ikke flettet: Ikonet i fanen og snarveien i Windows, også for demoen, med spørsmålet før nettleseren og tilbudet om Gemma første gang]]
- [[8.46 flettet: Faste bransjer, «Følg en aksje» med hele lista fra Oslo Børs og «Din egen liste: kom i gang» i tre steg | 8.46 ikke flettet: Faste bransjer, «Følg en aksje» med hele lista og «Din egen liste: kom i gang» i tre steg]]
- «Omvisning» i to deler: «Hvilke aksjer skilte seg ut – og hvorfor?» og «Slik bruker du resten av appen», som starter av seg selv de tre første gangene
- Tilbake-lenken som viser siden du kom fra
- Bak «Oppdatert» øverst: når nye kurser tidligst kan hentes, i den ekte versjonen
- «De 15 mest omsatte» på hele børsen som ferdig liste, ved siden av bransjelistene

### Senere, ikke i v1

- **Mac:** ikke prøvd på en ekte Mac. Gemma og snarveien på skrivebordet er laget for Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste.
- **Mobil:** appen svarer bare på maskinen den kjører på. Bildene ved 390 px viser at sidene passer på en smal skjerm.
- **Børsmeldinger:** Euronext hadde ikke gitt tillatelse til automatisert henting innen fristen 28.09, så plan B gjelder.
- **Lengre historikk:** gratiskontoen hos EODHD gir ett år bakover. Lengre krever en betalt konto og en børskalender for årene før 2026.
- **Funnene som ikke ble bygget:** U140 fra brukertest 2 ([UX-loggen](docs/ux-logg.md)).

«Ferdig» betyr flettet til main. Rundt appen er dette også ferdig: brukertestene og README-prøvene, README-en med installasjonen samlet, ruff i CI og i testene, den oppdaterte kvalitetssikringen og et ryddigere repo. Fra 29.10 går hentingen av seg selv hver kveld på en PC i gruppen. Detaljene står i [sprintstatusen](_bmad-output/implementation-artifacts/sprint-status.yaml) og i [planen](_bmad-output/planning-artifacts/epics.md).

---

## Tester

Hver story som endrer koden, leveres med tester. Det er vårt svar på hvordan KI-generert kode kvalitetssikres. CI kjører alle 8609 testene på Linux og testene for dobbeltklikket på Windows og macOS ved hver push, uten nettkall og uten ekte data. Vil du kjøre dem selv, står du i mappa med README og kjører:

```
uv sync
uv run pytest
```

Det tar 13 minutter i CI (kjøringen 14.12). Hvordan du installerer uv, hvilke tester som hoppes over, og hvordan testene er satt opp: [Kvalitetssikringen](docs/kvalitetssikring.md#kjoer-testene).

---

## Dokumentene

README er oppdatert 14.12. Eldre dokumenter kan ha tekst som er utdatert; rettelsene står som daterte linjer, og README gjelder hvis noe spriker.

`docs/` viser hvordan vi kom fram til noe og hvilken rolle KI spilte, og `_bmad-output/` viser hva vi kom fram til.

**Plan og krav:** [Product Brief](_bmad-output/planning-artifacts/product-brief.md) (versjon 8, etter [tilbakemeldingen fra faglærer](_bmad-output/planning-artifacts/tilbakemelding-product-brief.md)) · [PRD](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/) med [endringsloggen](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd-endringslogg.md), [tilbakemeldingen fra faglærer](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/tilbakemelding-prd.md) og [sporingen](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd-sporing.md) · [svaret på tilbakemeldingen på PRD-en](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/tilbakemelding-prd-svar.md) · [relevanseksperimentet](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/relevanseksperiment.md) · [arkitektur](_bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md) · [teknologioversikten fra faglærer](_bmad-output/planning-artifacts/architecture/technology.md), som beskriver et annet prosjekt · [teknologi og nøkler](_bmad-output/planning-artifacts/architecture/teknologi-og-noekler.md) · [epics og stories](_bmad-output/planning-artifacts/epics.md) · [historien om designen](docs/designen.md) · [designregler](_bmad-output/planning-artifacts/designregler.md) · [ordlista](docs/ordlista.md) · utdragene fra designtavla ([13.10](_bmad-output/planning-artifacts/designutdrag-2026-10-13.md) og [08.11](_bmad-output/planning-artifacts/designutdrag-2026-11-08.md)) · [UX-spesifikasjonen](_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/) · [skjermene](docs/skjermene.md) ([[8.48: telles på nytt etter de nye bildene]] 53 bilder) · [kontrollsjekken av bransjene](_bmad-output/planning-artifacts/bransjesjekk-2026-11-10.md) · endringsforslagene ([28.09](_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-28.md), [08.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-08.md), [13.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-13.md) og [19.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-19.md)) · [kilder og bruksvilkår](docs/kilder-og-rettigheter.md) · [leveranselista](docs/innlevering.md) · [installasjonen](docs/installasjon.md) · [hjelp til «Kom i gang»](docs/hjelp.md)

**Arbeidsprosess og kvalitet:** [sprintstatus og story-spesifikasjoner](_bmad-output/implementation-artifacts/) · [kvalitetssikring](docs/kvalitetssikring.md) · [vurderingsmatrise for del 1](docs/vurderingsmatrise.md) · [UX-loggen og funnene fra brukertestene](docs/ux-logg.md) · [brukertestene](docs/brukertest.md) (10.11, 05.12 og 13.12), [testen av installasjonen](docs/brukertest.md#brukertesten-av-installasjonen-1312) og [README-prøvene](docs/brukertest.md#readme-prøvene) · [den heuristiske evalueringen](docs/heuristisk-evaluering.md) · [brukslogga](docs/brukslogg.md) · kontrollrapportene ([22.09](docs/kontroll-2026-09-22.md) med [rettingsplanen](docs/kontroll-2026-09-22-plan.md), og [26.09](docs/kontroll-2026-09-26.md)) · [refleksjonsloggen](docs/reflection-log.md) og [lagrede KI-prompts](docs/ai-prompts/)

---

## Mappestruktur

<details>
<summary>Mappene og filene i repoet</summary>

- [`src/`](src/) og [`tests/`](tests/) — applikasjonen og testene
- [`docs/`](docs/) — arbeidsprosessen, [`docs/installasjon.md`](docs/installasjon.md) med Docker, uv og resten av installasjonen, og [`docs/hjelp.md`](docs/hjelp.md) med spørsmål og svar til «Kom i gang»
- [`docs/bilder/readme/`](docs/bilder/readme/) — de tre skjermbildene i [`docs/installasjon.md`](docs/installasjon.md): [`engine-running.png`](docs/bilder/readme/engine-running.png), [`github-download-zip.png`](docs/bilder/readme/github-download-zip.png) og [`powershell-mappa.png`](docs/bilder/readme/powershell-mappa.png)
- [`docs/bilder/investorsider/`](docs/bilder/investorsider/) — de 15 tegningene laget av KI til investorsidene i demoen, godkjent 24.10: SVG-ene, forhåndsvisningene, [`LESMEG.md`](docs/bilder/investorsider/LESMEG.md) og [`bobler.json`](docs/bilder/investorsider/bobler.json)
- [`docs/skisser/2026-11-06/`](docs/skisser/2026-11-06/) — skissene av aksjesiden og børsometeret laget av KI i chatten 06.11, etter gruppens gjennomgang, med oppdiktede selskaper og tall: fem PNG-er og [`docs/skisser/2026-11-06/LESMEG.md`](docs/skisser/2026-11-06/LESMEG.md) med svarene de bygger på. Bygget 07.11 i 8.20a, 8.20b og 3.4h
- [`docs/appen/`](docs/appen/) — [[8.48: lista lages på nytt fra filene som finnes etter de nye bildene]] bilder av appen, bare av demoen, i rekkefølgen på bildesiden, [`docs/appen/bilder.md`](docs/appen/bilder.md): [`oversikten-topp-demo.png`](docs/appen/oversikten-topp-demo.png), [`oversikten-demo.png`](docs/appen/oversikten-demo.png), [`aksjesiden-brfe-demo.png`](docs/appen/aksjesiden-brfe-demo.png), [`signalet-dag-for-dag-demo.png`](docs/appen/signalet-dag-for-dag-demo.png), [`notatene-brfe-demo.png`](docs/appen/notatene-brfe-demo.png), [`slett-notatet-demo.png`](docs/appen/slett-notatet-demo.png), [`investorsiden-brfe-demo.png`](docs/appen/investorsiden-brfe-demo.png), [`boersometeret-demo.png`](docs/appen/boersometeret-demo.png), [`min-liste-demo.png`](docs/appen/min-liste-demo.png), [`din-egen-liste-demo.png`](docs/appen/din-egen-liste-demo.png), [`folg-en-aksje-demo.png`](docs/appen/folg-en-aksje-demo.png), [`notatene-min-liste-demo.png`](docs/appen/notatene-min-liste-demo.png), [`notatpanelet-demo.png`](docs/appen/notatpanelet-demo.png), [`innstillinger-demo.png`](docs/appen/innstillinger-demo.png) og [`vis-meg-rundt-demo.png`](docs/appen/vis-meg-rundt-demo.png). Bildene ved 390 px ligger i [`docs/appen/mobil/`](docs/appen/mobil/): [`oversikten-390-demo.png`](docs/appen/mobil/oversikten-390-demo.png), [`notatene-brfe-390-demo.png`](docs/appen/mobil/notatene-brfe-390-demo.png), [`investorsiden-brfe-390-demo.png`](docs/appen/mobil/investorsiden-brfe-390-demo.png), [`boersometeret-390-demo.png`](docs/appen/mobil/boersometeret-390-demo.png) og [`folg-en-aksje-390-demo.png`](docs/appen/mobil/folg-en-aksje-390-demo.png)[[bildehistorikken: «. Bildene slik appen så ut før ligger i [`docs/appen/tidligere/`](docs/appen/tidligere/), én mappe per dato, med [`docs/appen/historikk.md`](docs/appen/historikk.md)» når grenen er flettet]]
- [`docs/skjermene/`](docs/skjermene/) — bildene til [`docs/skjermene.md`](docs/skjermene.md), av demoen, ett eller to per story med egen skjerm, 1280 px brede
- [`_bmad-output/`](_bmad-output/) — Product Brief, plan, krav og sprintstatus
- [`.github/`](.github/) — testkjøringen og morgensjekken
- [`.logs/`](.logs/) — loggene fra øktene med Claude Code, én mappe per bruker, og issues.md i hver mappe med det som gjenstår
- [`Dockerfile`](Dockerfile), [`compose.yaml`](compose.yaml) og [`.dockerignore`](.dockerignore) — imaget og tjenestene: webserveren, hentingen og demoen
- [`start/`](start/) og [`.gitattributes`](.gitattributes) — installasjonen som leveres, start med dobbeltklikk uten Docker: skriptene bak de fire filene Start demoen og Start den ekte versjonen i rota, for Windows og Mac, og linjeskiftene de trenger. [[8.47 flettet: Der står også snarveien på skrivebordet i Windows og hentingen av Ollama og Gemma første gang den ekte versjonen startes i Windows, uten spørsmål | 8.47 ikke flettet: Der står også snarveien på skrivebordet i Windows, som spør før nettleseren åpnes, spørsmålet om KI-modellen første gang den ekte versjonen startes]], jobben som henter hver kveld i Oppgaveplanlegging på Windows, og skriptene som legger den inn og tar den bort
- [`_bmad/`](_bmad/) og [`.claude/skills/`](.claude/skills/) — BMAD-rammeverket, ikke skrevet av oss, og skillen sesjonslogg, som kommer fra faglærer
- [`README.md`](README.md) — denne fila: hva appen er, hvordan den startes, status og testene
- [`CLAUDE.md`](CLAUDE.md) — reglene for KI-øktene i repoet, som Claude Code leser når en økt starter
- [`pyproject.toml`](pyproject.toml) og [`uv.lock`](uv.lock) — prosjektet for uv: Python-versjonen, avhengighetene og innstillingene for pytest og ruff, og de låste versjonene av avhengighetene, som uv sync og imaget installerer
- [`.env.example`](.env.example) — malen for .env, uten nøkkel, som den ekte versjonen kopierer første gang
- [`.gitignore`](.gitignore) og [`.mailmap`](.mailmap) — det git ikke skal spore, som nøklene, data/ og _privat/, og navnet og e-postadressen git log viser for hver av oss

Ikke i repoet: API-nøkkelen (`.env`), rådata, basen og demobasen (`data/`), lokale testskript (`local-tests/`) og den private arbeidsmappa (`_privat/`).

</details>

---

## Medlemmer

Joakim Lund og Marian Osen. Vi diskuterer og avgjør arbeidet sammen. Fra 25.09 har felles commits `Co-authored-by` for den av oss som ikke committet (regel 20 i `CLAUDE.md`).
