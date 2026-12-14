# OSE Signal

[![tester](https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml/badge.svg)](https://github.com/IBE160-2026/G74-lund-osen/actions/workflows/tester.yml)

Gruppe G74 (Ai Ai Ai) i IBE160 Programmering med KI, Høgskolen i Molde, høsten 2026.

OSE Signal viser 15 aksjer på Oslo Børs som omsettes mye, samlet i én oversikt, og med «Følg en aksje» kan lista ha opptil 18. Tre enkle sjekker – trend, bevegelse og interesse (handelsvolum) – gir hver aksje en signalstyrke fra 0 til 3, så en vanlig sparer kan se hva som har endret seg, og hvorfor. Beregningene gjøres med vanlig programkode, og KI kan forklare signalet med ord. Appen gir ikke råd om å kjøpe eller selge. Versjon 1 er ferdig. Under «Status» står «Ekstra», det som er ferdig utover briefen, og «Senere», det som ikke er med i v1.

Vi kalte appen OSE Signal fordi den viser signaler for aksjer på Oslo Børs. OSE står for Oslo Stock Exchange. Ordet «Signal» viser til de tre tingene vi sjekker for hver aksje: trend, bevegelse og interesse. Jo flere av sjekkene som gir utslag, desto sterkere blir signalet.

[[8.48: bildet under byttes til toppen av aksjesiden for eksempelaksjen i demoen (navnet, 3 av 3, retningen, merkene og «Hvorfor signalet ble 3»), tatt etter at 8.48 er flettet, med teksten «Hva signalet sier: [navn] (oppdiktet) fikk 3 av 3 fredag. De tre sjekkene viser hvorfor.»]]

![Toppen av oversikten i demoen, med overskriften, ingressen og kortet som forklarer signalet, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs](docs/appen/oversikten-topp-demo.png)
*Toppen av oversikten i demoen, med oppdiktede selskaper og kurser («Eksempeltall»).*

Flere bilder: [[[8.48: antallet telles etter de nye bildene]] 19 bilder av appen i demoen](docs/appen/bilder.md).[[bildehistorikken: « Bildene slik appen så ut før: [historikken](docs/appen/historikk.md).» når grenen bildehistorikken er flettet]]

**Innhold:** [Kom i gang](#kom-i-gang-nedlasting-og-installasjon) · [Status](#status) · [Tester](#tester) · [Dokumentene](#dokumentene) · [Mappestruktur](#mappestruktur) · [Medlemmer](#medlemmer)

<a name="demoen-og-den-ekte-versjonen"></a>

**Demoen og den ekte versjonen:**

| | Demoen | Den ekte versjonen |
|---|---|---|
| Kurser | Oppdiktede selskaper og kurser («Demoversjon») | Ekte sluttkurser fra Oslo Børs, hentet fra EODHD hver børsdag. Dagens vurdering lagres per aksje |
| Trenger | Ingen konto og ingen nøkkel | En gratis nøkkel fra EODHD, og [[MÅLES: ledig plass, gruppen anslår ca. 5,5 GB; grensen i 8.47 er 15,3 GB etter Ollamas egne tall]] ledig plass for Gemma på Windows |
| Klar | Med en gang | Etter første henting, som skjer når appen startes første gang ([[MÅLES: målt tid, gruppen anslår 5–7 minutter]]). Før kl. 22 på en børsdag henter den forrige børsdag, og dagens kurser etter kl. 22 trenger da bonuskvote hos EODHD. Børsdagene før får signalet regnet i ettertid av kursene, merket «i ettertid» og uten KI-tekst |
| KI-tekst | Ferdige tekster for siste dag, også «Børsdagen kort fortalt», laget én gang med Gemma | [[8.47 flettet: På: Gemma på maskinen, som vinduet i Windows henter første gang | 8.47 ikke flettet: På: Gemma på maskinen, som vinduet i Windows tilbyr å hente første gang]], eller en egen nøkkel til en KI-tjeneste. Uten modell lages ingen tekst, og siden sier hvordan den slås på |
| Følg en aksje | De oppdiktede selskapene | [[8.46 flettet: Lista over aksjene på Oslo Børs, hentet ved første henting | 8.46 ikke flettet: Lista over aksjene på Oslo Børs, når den er lest inn med `--les-boerslista`]] |
| Dagen | Fast: fredag 09.10.2026 | Den siste børsdagen som er hentet |
| Notatene | Bare til demoen startes på nytt, fordi demobasen lages på nytt ved hver start | Notatkort, lagret i basen på maskinen |
| Endringer i lista | Tas ikke i bruk, fordi demoen ikke henter | Venter på hentingen etter kl. 22 |
| Neste henting | Står ikke, fordi demoen ikke henter | Bak «Oppdatert» øverst står når nye kurser tidligst kan hentes |
| Investorsiden | En oppdiktet side i appen, i samme fane | Selskapets egen side, i en ny fane, når appen har adressen |
| «Åpne eodhd.com» | En side i appen med en tegning laget av KI, fordi demoen ikke trenger nøkkel | Registreringen hos EODHD, i en ny fane |

<a name="kom-i-gang"></a>

## Kom i gang: nedlasting og installasjon

<a name="den-ekte-versjonen"></a>Én ZIP-fil har både den ekte versjonen og demoen. Vi anbefaler at du prøver **den ekte versjonen** først: den viser ekte kurser fra Oslo Børs. Demoen er raskere og trenger ingen konto.

<a name="enklest-dobbeltklikk-uten-docker"></a>

### Enklest: dobbeltklikk (anbefalt)

1. **Lag en gratis konto hos EODHD** på [eodhd.com](https://eodhd.com/register), og kopier API-nøkkelen din på [eodhd.com/cp/dashboard](https://eodhd.com/cp/dashboard): der står «API token» med kopiknappen. Den trengs bare for den ekte versjonen.
2. **Last ned koden** med [den direkte lenken](https://github.com/IBE160-2026/G74-lund-osen/archive/refs/heads/main.zip) (eller Code → Download ZIP på [GitHub](https://github.com/IBE160-2026/G74-lund-osen)).
3. **Pakk ut.** Windows: høyreklikk fila i Nedlastinger og velg «Pakk ut alle». Mac: dobbeltklikk fila. Ikke start fra inne i ZIP-fila.
4. **Åpne** mappa `G74-lund-osen-main`, der README ligger, og **dobbeltklikk «Start den ekte versjonen»**. På Windows: den uten `.command`.
[[8.47 flettet: steg 5 og 6 under]]
5. **Lim inn API-nøkkelen** når vinduet spør (PowerShell på Windows, Terminal på Mac): høyreklikk eller Ctrl+V, på Mac Cmd+V, og trykk Enter. Det er det eneste du må gjøre.
[[BILDE etter 8.47: vinduet med nøkkelfeltet, der nøkkelen vises som stjerner]]
6. **Vent [[MÅLES: målt tid, gruppen anslår 5–7 minutter]] første gang.** Vinduet henter det appen trenger, Gemma på Windows og dagens kurser, og lager snarveien «OSE Signal» på skrivebordet i Windows. Nettleseren åpner appen av seg selv, og omvisningen starter.
[[8.47 ikke flettet: i stedet steg 5 og 6 under]]
5. **Lim inn API-nøkkelen** når vinduet spør (PowerShell på Windows, Terminal på Mac): høyreklikk eller Ctrl+V, på Mac Cmd+V, og trykk Enter. Spør det om uv først, skriver du `j` og trykker Enter.
6. **Vent [[MÅLES: målt tid, gruppen anslår 5–7 minutter]] første gang,** og svar på de to spørsmålene i Windows innen 30 sekunder: `1` og Enter henter Gemma, og `j` og Enter lager snarveien «OSE Signal». Nettleseren åpner appen av seg selv, og omvisningen starter.
[[/8.47]]
7. **Lukk vinduet** for å stoppe appen. Neste gang: dobbeltklikk snarveien «OSE Signal», på Mac «Start den ekte versjonen» igjen.

**Bare se demoen?** Dobbeltklikk «Start demoen» i steg 4, og hopp over steg 1 og 5[[8.47 ikke flettet: , utenom spørsmålene om uv og snarveien]]. Demoen trenger ingen konto, ingen nøkkel og ingen Gemma: den har oppdiktede selskaper og ferdige KI-tekster. Snarveien i Windows heter «OSE Signal (demo)», og begge kan ligge på samme maskin.

**Første gang** kan Windows og Mac stoppe fila fordi den er lastet ned fra nettet. Slik går du videre: [Windows](docs/hjelp.md#windows-advarer-mot-fila) og [Mac](docs/hjelp.md#mac-sier-at-fila-ikke-kan-åpnes).

[[8.47 flettet: avsnittet under]]
**KI-teksten** skrives av Gemma, en gratis språkmodell fra Google som kjører på maskinen. Den trenger [[MÅLES: ledig plass, gruppen anslår ca. 5,5 GB; grensen i 8.47 er 15,3 GB etter Ollamas egne tall]] på disken og er prøvd med 15,7 GB minne. Er det ikke plass, eller feiler hentingen, virker appen uten KI-tekst og prøver igjen neste gang. Gemma hentes automatisk på Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste (se [API-nøkler](#api-noekler)).
[[8.47 ikke flettet: i stedet avsnittet under]]
**KI-teksten** skrives av Gemma, en gratis språkmodell fra Google som kjører på maskinen. Den trenger [[MÅLES: ledig plass, gruppen anslår ca. 5,5 GB]] på disken og er prøvd med 15,7 GB minne. Vinduet på Windows tilbyr å hente Gemma første gang. Feiler hentingen, starter appen uten KI-tekst, og vinduet spør igjen neste gang. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste (se [API-nøkler](#api-noekler)).
[[/8.47]]

<a name="api-noekler"></a>

### API-nøkler

Appen kjøres lokalt. Ingen nøkkel følger med appen eller repoet.
- **Den ekte versjonen** trenger `EODHD_API_KEY`, en gratis nøkkel fra [eodhd.com](https://eodhd.com). Vilkårene lar oss ikke dele vår nøkkel eller dataene, så du lager din egen konto. Vinduet skriver nøkkelen i `.env`. Gratisnivået gir 20 kall i døgnet: ett per aksje, ett for hovedindeksen[[8.46 flettet: og første gang ett for lista over Oslo Børs | 8.46 ikke flettet: (setningen slutter her)]].
- **KI-teksten** trenger ingen nøkkel med Gemma. Vil du heller bruke en KI-tjeneste, velger du den med `OSE_KI_TJENESTE` og legger inn én nøkkel: `OSE_KI_GEMINI_NOKKEL` (Gemini), `OSE_KI_ANTHROPIC_NOKKEL` (Anthropic) eller `OSE_KI_OPENAI_NOKKEL` (OpenAI). Navnene står i [`.env.example`](.env.example) og i [Teknologi og nøkler](_bmad-output/planning-artifacts/architecture/teknologi-og-noekler.md).
- **Prøvd med ekte nøkkel:** bare Gemini, 04.10, i prøven av modellene før tjenestene kom inn i appen ([målingene §19](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/malinger.md#19-prøve-av-ki-modeller-for-teksten-2026-10-04)), og Anthropic og OpenAI er testet med automatiske tester uten nettkall.

**Docker, uv, Linux og hjelp når du står fast:** [Installasjonen](docs/installasjon.md).

## Status

Versjon 1 er ferdig: 8 punkter ferdig og 8 ekstra ferdig.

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
- Egne notater på aksjesiden som notatkort, ett per aksje, og alle notatene i et panel fra knappen øverst
- [[8.47 flettet: Ikonet i fanen og snarveien i Windows, også for demoen, og Gemma, som vinduet i Windows henter første gang | 8.47 ikke flettet: Ikonet i fanen og snarveien i Windows, også for demoen, med spørsmålet før nettleseren og tilbudet om Gemma første gang]]
- [[8.46 flettet: Faste bransjer, «Følg en aksje» med lista over Oslo Børs og «Din egen liste: kom i gang» i tre steg | 8.46 ikke flettet: Faste bransjer, «Følg en aksje» med hele lista og «Din egen liste: kom i gang» i tre steg]]
- [[8.48 flettet: «Omvisning» i to deler, som går gjennom oversikten og de andre sidene, og åpner seg selv de 3 første gangene | 8.48 ikke flettet: «Omvisning», som går gjennom oversikten og de andre sidene, og starter av seg selv første gang]]
- Bak «Oppdatert» øverst: når nye kurser tidligst kan hentes, i den ekte versjonen
- «De 15 mest omsatte» på hele børsen som ferdig liste, ved siden av bransjelistene
- «Din egen liste: kom i gang» som tavla, og styrken for én dag likt overalt

</details>

<details>
<summary>Senere, ikke i v1</summary>

- **Mac:** Gemma og snarveien på skrivebordet er laget for Windows. På Mac virker appen uten KI-tekst, eller med en egen nøkkel til en KI-tjeneste.
- **Mobil:** appen svarer bare på maskinen den kjører på. Bildene ved 390 px viser at sidene passer på en smal skjerm.
- **Børsmeldinger:** Euronext hadde ikke gitt tillatelse til automatisert henting innen fristen 28.09, så plan B gjelder. Se [e-posten til Euronext](docs/epost-til-euronext.md).
- **Lengre historikk:** gratiskontoen hos EODHD gir ett år bakover. Lengre krever en betalt konto og en børskalender for årene før 2026.
- **Funnene som ikke ble bygget:** [[8.48 flettet: U140 | 8.48 ikke flettet: U137, U138 og U140]] fra brukertest 2[[8.47 ikke flettet: , og funnene fra installasjonen 13.12]] ([UX-loggen](docs/ux-logg.md) og [brukertestene](docs/brukertest.md)).

</details>

README-prøvene ble tatt 07.12, 13.12 og 14.12: [README-prøvene](docs/brukertest.md#readme-prøvene).

«Ferdig» betyr flettet til main. Rundt appen er dette også ferdig: [brukertestene og README-prøvene](docs/brukertest.md), README-en og installasjonen med bilder i en egen fil, ruff i CI og i testene, den oppdaterte kvalitetssikringen og et ryddigere repo uten kopien av BMAD-skillene. Hentingen fyller hull i kursserien neste gang den henter. Fra 29.10 går hentingen av seg selv hver kveld på en PC i gruppen, og etterpå måler den omsetningen for andre aksjer på Oslo Børs med kallene som er igjen av dagen. Det som bygges etter demoen, skal vises i begge versjonene. Demoen sier selv at en endring i lista ikke tas i bruk der. Detaljene står i [sprintstatusen](_bmad-output/implementation-artifacts/sprint-status.yaml) og i [planen](_bmad-output/planning-artifacts/epics.md).

## Tester

Hver story som endrer koden, leveres med tester. Det er vårt svar på hvordan KI-generert kode kvalitetssikres. CI kjører hele settet, 8609 tester, på Linux ved hver push, og testene for dobbeltklikket på Windows og macOS, uten nettkall og uten ekte data. Stå i mappa med README, og kjør:

```
uv sync
```

```
uv run pytest
```

Hele settet tok 13 minutter i CI 14.12. Resten, også hvordan du installerer uv, står i [Kvalitetssikringen](docs/kvalitetssikring.md#kjoer-testene).

## Dokumentene

<details>
<summary>Dokumentlista: plan og krav, arbeidsprosess og kvalitet</summary>

`docs/` viser hvordan vi kom fram til noe og hvilken rolle KI spilte, og `_bmad-output/` viser hva vi kom fram til.

**Plan og krav**

- [Product Brief](_bmad-output/planning-artifacts/product-brief.md): versjon 8, laget etter [tilbakemeldingen fra faglærer 06.10](_bmad-output/planning-artifacts/tilbakemelding-product-brief.md) på versjon 7 (taggen `arbeidskrav-product-brief-v7`), og låst i taggen `arbeidskrav-product-brief-v8` (commit `52023c9`)
- [PRD](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/), med begrunnelser og målinger: skrevet om 12.11 etter [tilbakemeldingen fra faglærer](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/tilbakemelding-prd.md) på versjonen i taggen `prd-vurdert-2026-11-12`, med historikken i [endringsloggen](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd-endringslogg.md). Versjonen ved fristen står i taggen `prd-ferdig-2026-11-03`, og [«Kort fortalt»](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md#kort-fortalt) står først
- [Svaret på tilbakemeldingen på PRD-en](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/tilbakemelding-prd-svar.md): punkt for punkt hva som er gjort, med tallene for linjer og ord, og [sporingen](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd-sporing.md) av hvert krav til storyene og testene
- [Målingene](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/malinger.md): kallene, kvoten og prøvene av modellene som valgene i PRD-en bygger på
- [Relevanseksperimentet](_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/relevanseksperiment.md)
- [Arkitektur](_bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md)
- [Teknologioversikt fra faglærer](_bmad-output/planning-artifacts/architecture/technology.md): en referanse faglærer la inn 12.11, som beskriver et annet prosjekt, Website V2 hos Pytagoras Forlag, ikke OSE Signal
- [Teknologi og nøkler](_bmad-output/planning-artifacts/architecture/teknologi-og-noekler.md): OSE Signal i samme form, med tjenestene, teknologien, navnene på nøklene og miljøvariablene (aldri verdiene) og en sjekkliste for å sette opp appen igjen
- [Epics og stories](_bmad-output/planning-artifacts/epics.md)
- [Historien om designen](docs/designen.md): hva KI foreslo, og hva gruppen valgte, endret eller avviste, i rekkefølge og med lenker. KI-assistenten i Claude-appen tegnet designforslaget etter gruppens bestilling og skissene, og gruppen valgte og endret
- [Designregler](_bmad-output/planning-artifacts/designregler.md)
- [Ordlista](docs/ordlista.md): ordene appen, hjelpen og omvisningen bruker, hva de betyr, merket i appen og ordene som ikke brukes (story 8.42)
- [Utdrag fra designtavla 13.10](_bmad-output/planning-artifacts/designutdrag-2026-10-13.md): grunnlaget for planen til story 8.0d
- [Utdrag fra designtavla 08.11](_bmad-output/planning-artifacts/designutdrag-2026-11-08.md): egne aksjer, KI-teksten om dagen og Innstillinger, til story 2.12, 8.10, 8.10b og 10.6
- [UX-spesifikasjonen](_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/): [DESIGN.md](_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/DESIGN.md), hvordan appen ser ut, og [EXPERIENCE.md](_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/EXPERIENCE.md), hvordan den virker, laget 22.11 med bmad-ux fra det som er bygget, med åpne spørsmål til gruppen (story 9.24)
[[bildehistorikken: «- [Bildehistorikken](docs/appen/historikk.md): bildene av appen slik den så ut før, etter dato» når grenen er flettet]]
- [Skjermene](docs/skjermene.md): [[8.48: telles på nytt etter de nye bildene]] 53 bilder av demoen ordnet etter epic og story, med det kontrollen sjekket under hvert bilde
- [Kontrollsjekken av bransjene 10.11](_bmad-output/planning-artifacts/bransjesjekk-2026-11-10.md): den faste bransjen for hver aksje på Oslo Børs, til story 8.22
- [Endringsforslag 28.09](_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-28.md), godkjent samme dag
- [Endringsforslag 08.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-08.md): femten idéer inn i v1, godkjent samme dag
- [Endringsforslag 13.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-13.md): den samlede endringen fra samlelista, godkjent samme dag
- [Endringsforslag 19.10](_bmad-output/planning-artifacts/sprint-change-proposal-2026-10-19.md): endelig v1 er det briefen v8 lover, og resten er ekstra, godkjent samme dag
- [Kilder og bruksvilkår](docs/kilder-og-rettigheter.md), med e-postene til [EODHD](docs/epost-til-eodhd.md) og [Euronext](docs/epost-til-euronext.md)
- [Leveranseliste](docs/innlevering.md): kravene i emnet og hvor de står
- [Installasjonen](docs/installasjon.md): Docker, uv, Linux, «Står du fast?» og «Mer for den som vil», flyttet fra «Kom i gang»
- [Hjelp til «Kom i gang»](docs/hjelp.md): spørsmål og svar, sortert etter steg

**Arbeidsprosess og kvalitet**

- [Sprintstatus og story-spesifikasjoner](_bmad-output/implementation-artifacts/)
- [Kvalitetssikring](docs/kvalitetssikring.md)
- [Vurderingsmatrise for del 1](docs/vurderingsmatrise.md): status per kriterium
- [UX-loggen](docs/ux-logg.md): hva vi har sett og gjort for brukeropplevelsen fra starten, og funnene fra brukertestene
- [Brukertesten](docs/brukertest.md): skjemaet for story 8.1 og 10.4, tatt 10.11; brukertest 2 tatt 05.12; [brukertest 3](docs/brukertest.md#brukertest-3); [testen av installasjonen 13.12](docs/brukertest.md#brukertesten-av-installasjonen-1312); og [README-prøvene](docs/brukertest.md#readme-prøvene) 07.12, 13.12 og 14.12
- [Den heuristiske evalueringen](docs/heuristisk-evaluering.md): demoen gått gjennom mot de ti heuristikkene 17.11, med funn og forslag før brukertest 2
- [Brukslogga](docs/brukslogg.md): dagene gruppen bruker appen fra 4.11, for «Adopsjon» og «Fortsatt bruk» i §7 i PRD-en
- [Kontrollrapport 22.09](docs/kontroll-2026-09-22.md), med [rettingsplanen](docs/kontroll-2026-09-22-plan.md)
- [Kontrollrapport 26.09](docs/kontroll-2026-09-26.md)
- [Refleksjonslogg](docs/reflection-log.md) og [lagrede KI-prompts](docs/ai-prompts/)
- [[REFLEKSJONSRAPPORTEN: lenken legges til når gruppen har levert den]]

</details>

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

## Medlemmer

Joakim Lund og Marian Osen. Vi diskuterer og avgjør arbeidet sammen. Fra 25.09 har felles commits `Co-authored-by` for den av oss som ikke committet (regel 20 i `CLAUDE.md`).
