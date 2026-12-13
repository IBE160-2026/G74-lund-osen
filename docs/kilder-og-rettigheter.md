---
title: "Kilder og rettigheter"
status: aktiv
created: 2026-09-20
updated: 2026-12-12T16:59
---

# Kilder og rettigheter

*Rettet 2026-11-09 (gruppens svar 08.11 kl. 22:14):* der en avgjørelse i dette dokumentet står som én persons, som «Marians beslutning», «godkjent av Marian» eller «Marian bestemte», var den gruppens, og svaret ble gitt i økta for gruppen. Det en person gjorde selv, som å sende en e-post eller regne for hånd, står som før.

Oversikt over datakildene OSE Signal bruker eller har vurdert, hva vilkårene sier
om bruken vår, og når vi sist kontrollerte det. Formålet er at kildevalgene skal
være etterprøvbare, ikke bare dokumentert som «vi fant data».

**Premiss for v1:** applikasjonen kjøres lokalt i undervisningssammenheng og
publiseres ikke. Vurderingen gjelder derfor ikke-kommersiell, pedagogisk bruk.

**Men repoet er offentlig.** Kildekoden og planleggingsdokumentene ligger i
`IBE160-2026/G74-lund-osen`, som er åpent tilgjengelig. Applikasjonen er altså
ikke publisert, men arbeidet med den er. Skillet mellom hva som deles og hva som
blir liggende lokalt er derfor et valg vi må ta bevisst — se neste avsnitt.

---

## Status per kilde

| Kilde | Brukes til | Vilkår kontrollert | Vurdering |
|---|---|---|---|
| EODHD `/api/eod` | Sluttkurser | **2026-09-20, fullstendig** | Gratisnivå dekker EOD for alle tickere, men bare ett år tilbake. 1 kall per symbol. |
| EODHD `/api/real-time` | — (forkastet) | 2026-09-19 | Virker, men prissiden sier gratisnivået ikke har det. Ikke bygg på. |
| EODHD `/api/news` | Relevanseksperimentet, én gang | **2026-09-21, med skriftlig svar** | **Svarer for `.OL` på gratisnivå** (testet 21.09). **Språkmodellbruk er klarert av EODHD, ikke av rettighetshaverne**, med betingelser — skriftlig godkjenning 21.09, se egen seksjon. EODHD er et mellomledd: artiklene er syndikert fra `finance.yahoo.com` (se «EODHD er et mellomledd», lagt til 24.09). Betingelsene er ikke oppfylt før modelltjenestens treningsvilkår er dokumentert. Forkastet for daglig drift: 5 kall per ticker, altså 75 for de 15 mot en dagsgrense på 20. |
| EODHD `/api/calendar` | — (utilgjengelig) | 2026-09-19 | HTTP 403: «Only EOD data allowed for free users». |
| EODHD `/api/div` | — (prøvd) | Vilkår ikke lest. Prøvd 2026-10-13 | *Lagt til 2026-10-13:* svarer HTTP 200 for `.OL` på gratisnivå, med historikk fra 2001–2002, i motsetning til `/api/calendar` over. Se «Prøven 13.10: utbytte og valutakurs på gratisnivået». |
| Oslo Børs NewsWeb | Selskapsmeldinger | **2026-09-21, fullstendig** | Åpent JSON-API, ferdig tagget med utsteder. **Euronexts vilkår dekker `newsweb.oslobors.no` ved navn og forbyr automatisert henting uten skriftlig tillatelse.** Se egen seksjon. *28.09: ingen tillatelse innen fristen. Ikke brukt i v1 (plan B).* |
| E24 RSS | — (forkastet) | 2026-09-19 | Forbyr eksplisitt LLM-input. Se under. |
| NRK RSS | — (forkastet) | 2026-09-20 | Avviser automatisert henting med HTTP 403. Generelle nyheter uten finansfokus. |
| Euronext | Finanskalender | **2026-09-21, fullstendig** | Samme vilkår som NewsWeb — `live.euronext.com` står i samme liste i samme dokument. *28.09: ingen tillatelse innen fristen. Ikke brukt i v1 (plan B).* |
| Euronext, handelskalenderen | Stengte dager (punkt 3) | Som Euronext over | PDF lest av et menneske 2026-09-27, aldri hentet av programmet. Se seksjonen Handelskalenderen. |
| Alpha Vantage | — (forkastet som hovedkilde) | Ikke kontrollert | Testet mot Oslo Børs, men symbolene var ikke pålitelige nok. Brukt i tidlige tester på gull og sølv. |
| Tegningene til investorsidene i demoen | Logoen og tegningen for hvert av de 15 oppdiktede selskapene (story 3.4), i [`docs/bilder/investorsider/`](bilder/investorsider/) | Laget av KI i chatten 24.10.2026 | *Lagt til 2026-10-24:* godkjent av gruppen kl. 13:43. Forhåndsvisningene er tegnet med IBM Plex Sans, Newsreader, Inter Display, Lora og Liberation Mono, alle med OFL; de tre siste ligger ikke i repoet. *Lagt til 2026-11-07 (story 3.4h):* de tre ligger nå i `src/static/fonts/`, med en rad hver under. Tegningene og `bobler.json` er kopiert urørt til `src/static/investorsider/`, og en test krever at kopiene er byte for byte like. *Lagt til 2026-12-12 (story 8.44, AK28):* tegningen og slagordet for Vikvåg Forbruk (`vkvf.svg`) er laget av KI (Claude) i story 8.44, i samme stil, og venter på gruppens godkjenning før flettingen. Forhåndsvisningen for VKVF er et bilde av siden i appen. |
| Skissene etter gjennomgangen 06.11 | Forslag til aksjesiden, rammen «Signalet forklart», boblen til investorsiden og børsometeret, i [`docs/skisser/2026-11-06/`](skisser/2026-11-06/) | Laget av KI i chatten 06.11.2026 | *Lagt til 2026-11-07:* selskapene og tallene er oppdiktet, og ingen kurser er hentet fra en kilde. Investorsiden i skissene er forhåndsvisningen fra [`docs/bilder/investorsider/`](bilder/investorsider/). Skissene er ikke bygget. |
| Inter Display | Navnet og symbolet på sidene for BRFE, NLYS, BLGT og SGNT i demoen (story 3.4h), 200, 700, 800 kursiv og 900, i [`src/static/fonts/inter-display/`](../src/static/fonts/inter-display/) | **2026-11-07:** SIL Open Font License 1.1, lest før commit ([`OFL.txt`](../src/static/fonts/inter-display/OFL.txt), `LICENSE.txt` i zip-fila) | *Lagt til 2026-11-07:* Inter 4.1 fra utgivelsen [v4.1](https://github.com/rsms/inter/releases/tag/v4.1) hos rsms/inter, `Inter-4.1.zip` (sha256 `9883fdd4a49d4fb66bd8177ba6625ef9a64aa45899767dde3d36aa425756b11e`), `extras/ttf/InterDisplay-*.ttf`. Ingen reserverte navn. TTF-filene er pakket til WOFF 1.0 med bare zlib per tabell, uten WOFF-metadata og uten privat blokk, så tabellene er byte for byte de samme (OFL-FAQ 2.2.1 på [openfontlicense.org](https://openfontlicense.org/ofl-faq/), lest 07.11: en slik fil regnes ikke som en endret versjon, og navnet kan beholdes). Hele filer, ikke kuttet til tegnene i navnene (spørsmål 8 i spesifikasjonen for 3.4h). |
| Lora | Navnet og symbolet på sidene for HVDO, FJSB, KVST og LKSV i demoen (story 3.4h), 400, 500, 600 kursiv og 700, i [`src/static/fonts/lora/`](../src/static/fonts/lora/) | **2026-11-07:** SIL Open Font License 1.1, lest før commit ([`OFL.txt`](../src/static/fonts/lora/OFL.txt), lagt ved utgivelsen) | *Lagt til 2026-11-07:* Lora 3.021 fra utgivelsen [v3.021](https://github.com/cyrealtype/Lora-Cyrillic/releases/tag/v3.021) hos cyrealtype/Lora-Cyrillic, `Lora.zip` (sha256 `19061972d1124d258dffd41f3ad12ce2db513f9b31fb98ece7afe7b538e8647f`), `ttf/`. Reservert navn: «Lora». TTF-filene er pakket til WOFF 1.0 med bare zlib per tabell, uten WOFF-metadata og uten privat blokk, så tabellene er byte for byte de samme (OFL-FAQ 2.2.1 på [openfontlicense.org](https://openfontlicense.org/ofl-faq/), lest 07.11: en slik fil regnes ikke som en endret versjon, og navnet kan beholdes). Hele filer, ikke kuttet til tegnene i navnene (spørsmål 8 i spesifikasjonen for 3.4h). |
| Liberation Mono | Navnet og symbolet på sidene for VRDS og LSTF i demoen (story 3.4h), 400 og 700, i [`src/static/fonts/liberation-mono/`](../src/static/fonts/liberation-mono/) | **2026-11-07:** SIL Open Font License 1.1, lest før commit ([`OFL.txt`](../src/static/fonts/liberation-mono/OFL.txt), `LICENSE` i arkivet) | *Lagt til 2026-11-07:* Liberation 2.1.5 fra utgivelsen [2.1.5](https://github.com/liberationfonts/liberation-fonts/releases/tag/2.1.5) hos liberationfonts, `liberation-fonts-ttf-2.1.5.tar.gz` (sha256 `7191c669bf38899f73a2094ed00f7b800553364f90e2637010a69c0e268f25d0`), lenket fra utgivelsen. Reserverte navn: «Liberation», og «Arimo», «Tinos» og «Cousine». TTF-filene er pakket til WOFF 1.0 med bare zlib per tabell, uten WOFF-metadata og uten privat blokk, så tabellene er byte for byte de samme (OFL-FAQ 2.2.1 på [openfontlicense.org](https://openfontlicense.org/ofl-faq/), lest 07.11: en slik fil regnes ikke som en endret versjon, og navnet kan beholdes). Hele filer, ikke kuttet til tegnene i navnene (spørsmål 8 i spesifikasjonen for 3.4h). |

Mediekilder vurdert til relevanseksperimentet står i egen seksjon lenger nede, ikke i tabellen over.

---

## Selskapenes egne sider (eks.datoer)

*Lagt til 2026-11-24 (story 2.14, FR-414, gruppens svar kl. 13:05).* Kommende eks.datoer leses av en av oss på selskapets egen investorside og føres inn med `uv run python src/eksdato.py <symbol> <eks.dato> --sjekket <dato> --kilde <adresse>`. Programmet henter aldri siden. Datoene står bare i basen, aldri i en sporet fil (regel 16).

Et selskap får ingen dato før vilkårene for nettstedet er lest og ført i tabellen under. Kommandoen leser tabellen og avviser et symbol uten en rad. En rad teller når den har symbolet slik det står i lista, nettstedet som domene uten `https://`, datoen vilkårene ble lest som ÅÅÅÅ-MM-DD, og en vurdering som begynner med «ja». En vurdering som begynner med noe annet, for eksempel «nei» eller «uklart», gir ingen dato. Kilden som gis til kommandoen, må være en adresse på nettstedet i raden.

Tabellen er tom til gruppen har lest vilkårene for det første nettstedet. Gruppen fører radene selv.

| Symbol | Nettsted | Vilkår lest | Vurdering |
|---|---|---|---|

---

## E24: forbud mot KI-bruk

E24s RSS-feed inneholder i sitt eget `<description>`-felt en klausul som forbyr
bruk av innholdet som input til språkmodeller. Sitat, hentet 2026-09-19:

> E24 does not permit any unlicensed use of the content referenced in this feed —
> including article headlines, summaries, links, full-text, images, metadata or
> other elements — for the purpose of training, fine-tuning, or evaluating, or
> providing input to large language models (LLMs), generative AI systems, or any
> automated systems that produce derivative or synthetic content.

Dette rammer direkte arkitekturen vi vurderte, der KI skulle avgjøre hvilket
selskap en artikkel faktisk handler om. Kilden er derfor forkastet, ikke fordi den
var teknisk utilstrekkelig, men fordi vilkårene ikke tillater bruken.

Andre norske finansmedier (DN, Finansavisen, Hegnar, Kapital) publiserer ikke
lenger åpen RSS, så spørsmålet om deres vilkår ble ikke aktuelt.

---

## EODHD: hva de fullstendige vilkårene sier

**Kontrollert 2026-09-20.** Kilde: `https://eodhd.com/financial-apis/terms-conditions`,
lest i sin helhet. Utgiver er Unicorn Data Services, 835 149 998 R.C.S. Lyon,
Frankrike — det avgjør hvilken lov som fyller ut det vilkårene ikke sier.

**Spørsmålet:** tillater vilkårene at innhold fra nyhets-API-et brukes som input
til en språkmodell?

**Svaret er uklart — verken ja eller nei.** Dokumentet har tretten seksjoner
(Definitions, Personal and Commercial Use of Information, Non-Refundable
Payments, Provision of Services, No Warranties, Access to the Services, Use of
Personal Information, Termination, Exclusion of Liability, Indemnity,
Assignment, Severability, Amendments), og **ingen av dem nevner språkmodeller**.
Søk i hele teksten gir null treff på *machine learning*, *artificial
intelligence*, *LLM*, *language model*, *train*, *neural*, *algorithm* og
*automated*. Det finnes heller ingen seksjon om opphavsrett eller
immaterielle rettigheter.

### Det som faktisk står

Den eneste seksjonen som regulerer hva vi kan gjøre med dataene, er *Personal
and Commercial Use of Information*. Sitert ordrett:

> A Non-Professional User is an individual who views or uses EOD Historical Data
> Information solely in a personal capacity for their own personal investment
> activities.

> Non-Professional Users are permitted to store, manipulate, and analyze the
> data for private, non-commercial purposes. However, they are prohibited from:
> Sharing access to their account with others, including within groups.
> Selling, reselling, retransmitting, redistributing, displaying, or granting
> access to the Information or Services, whether in its original or repackaged
> form.

De fire spørsmålene vi stilte, besvart mot denne teksten:

| Spørsmål | Svar i vilkårene |
|---|---|
| Klausul om KI, maskinlæring eller automatisert behandling | **Finnes ikke.** Null treff i hele dokumentet |
| Hva er lov å lagre, og hvor lenge | «store, manipulate, and analyze» er uttrykkelig tillatt for private, ikke-kommersielle formål. **Ingen tidsgrense og ingen cache-regel er oppgitt** |
| Er ikke-kommersiell eller pedagogisk bruk særskilt regulert | Delvis. «Non-Professional User» er definert ved *personal investment activities* — skolearbeid er ikke nevnt, verken som tillatt eller forbudt. Ingen akademisk klausul. «Universities & Academic — research licensing» finnes som eget salgsspor på nettstedet, ikke som vilkår |
| Forskjell på gratisnivå og betalte planer | **Vilkårene skiller ikke.** Samme tekst gjelder alle planer; forskjellen ligger i kvote og endepunktstilgang, ikke i bruksrett |

### Sammenligningen med E24

E24 har en klausul som forbyr bruken eksplisitt, i sitt eget `<description>`-felt.
EODHD har ingen klausul i noen retning. Det er to forskjellige situasjoner, og
de skal ikke føres likt:

| | E24 | EODHD |
|---|---|---|
| Ordlyd om språkmodeller | Eksplisitt forbud, sitert over | Ingen |
| Vår status | **Nei — dokumentert** | **Uklart — udokumentert** |

**Taushet er ikke tillatelse.** Men taushet er heller ikke det nei-et vi lette
etter tilsvarende av. Det vi kan si med belegg, er at vilkårene ikke inneholder
noe forbud som rammer bruken — ikke at de tillater den.

### Den bindende begrensningen er en annen enn den vi lette etter

Forbudet som faktisk står der, treffer noe vi ikke spurte om:

> …prohibited from: Selling, reselling, retransmitting, redistributing,
> **displaying**, or granting access to the Information or Services, whether in
> its original or **repackaged** form.

To konsekvenser:

1. **«Displaying»** er forbudt for Non-Professional Users. Lest strengt rammer
   det å vise EODHD-kurser til andre — altså demonstrasjonen. Lest i
   sammenheng handler seksjonen om å gi andre tilgang til dataene, ikke om å
   vise en skjerm i et klasserom. Vi vet ikke hvilken lesning EODHD står for.
2. **«Repackaged form»** treffer publiseringsskillet i avsnittet over. Vår
   posisjon er at aggregert statistikk ikke er datasettet. Ordet «repackaged» er
   det nærmeste vilkårene kommer å si noe om det, og det trekker motsatt vei.
   Posisjonen er fortsatt forsvarlig — en median er ikke en kursserie — men den
   har nå en ordlyd mot seg, og ikke bare fravær av ordlyd.

Begge deler er argumenter for å spørre EODHD skriftlig, ikke bare for å lese
videre.

### Målt fra dokumentasjonen samtidig

Hentet 2026-09-20 fra `/financial-apis/financial-news-api` og
`/financial-apis/api-limits`:

> Each request consumes 5 API calls and 5 API calls per ticker. E.g: 10 API
> calls for one request with two tickers

**Rettet 2026-09-21 etter måling.** Setningen ble 20.09 lest som «10 kall for
én ticker — 5 for forespørselen og 5 for tickeren». Den lesningen stemmer ikke
med eksempelet i setningen selv, som sier 10 kall for *to* tickere; med 5 pluss
5 per ticker skulle to kostet 15.

Målingen avgjorde det: én forespørsel med én ticker flyttet `apiRequests` fra 0
til 5. **5 kall per ticker**, med forespørselen selv som gulv. Målemetode og
tall står i `malinger.md` §7.2.

For åtte selskaper blir det ~40 kall, ikke 80. Anslaget på 80 står fortsatt i
`prd.md` og `begrunnelser.md` og er ikke rettet der — se punktet nederst.
Konklusjonen om daglig drift endres ikke: 15 tickere er 75 kall mot en
dagsgrense på 20.

*Rettet 2026-09-25:* ~40 er nå målt. Åtte forespørsler med én ticker hver kostet
5 kall hver, 40 til sammen, og `limit=20` kostet ikke mer enn `limit=10`
(`relevanseksperiment.md` §6). Anslaget på 80 ble rettet i `prd.md` og
`begrunnelser.md` 24.09, så «står fortsatt … og er ikke rettet der» stemmer ikke
lenger. En forespørsel med flere tickere samtidig er ikke målt; kontrollen med
to tickere ble byttet ut (`bb54553`).

> Free plan — 20 API calls per day. Enough to try the endpoints out, not to run
> an application.

Og om hva gratisnivået faktisk gir tilgang til:

> Register for the free plan to receive your API key (limited to 20 API calls per
> day) with access to End-Of-Day Historical Stock Market Data API for any ticker,
> but within the past year only.

Alle datatyper er tilgjengelige **bare for seks demo-tickere** (AAPL.US, TSLA.US,
VTI.US, AMZN.US, BTC-USD.CC, EURUSD.FOREX). Sammenholdt med HTTP 403-svaret vi
selv målte på `/api/calendar` — «Only EOD data allowed for free users» — pekte
dette mot at nyhets-API-et ikke svarte for `.OL`-tickere på gratisnivå i det
hele tatt.

**Testet 2026-09-21: det stemte ikke.** Én forespørsel på `DNB.OL` ga HTTP 200
og ti artikler. Gratisnivået gir `/api/news` for norske tickere, og 403-svaret
på `/api/calendar` kan ikke generaliseres til de andre endepunktene. Måling og
rådatareferanse: `malinger.md` §7.2.

*Lagt til 2026-10-13:* `/api/div` svarte også HTTP 200 for `EQNR.OL` og `FRO.OL` på
gratisnivå, og `/api/eod` for `USDNOK.FOREX`. Se «Prøven 13.10: utbytte og
valutakurs på gratisnivået».

### Konklusjon på lesningen: uklart — men spørsmålet er nå besvart

**Lesningen alene ga uklart.** Vilkårene forbyr ikke språkmodellbruk, og de
tillater den ikke. Det som måtte til for å gjøre svaret til ja eller nei, var et
skriftlig svar fra `support@eodhistoricaldata.com`.

**Det svaret foreligger nå.** Se «EODHDs skriftlige svar: ja, med betingelser»
under. Avsnittene over står uendret, fordi de dokumenterer hva selve vilkårene
sier — og det er fortsatt ingenting. Godkjenningen er en tillatelse gitt oss,
ikke en endring i vilkårsteksten.

### Spørsmålet er sendt

**E-post sendt 20.09.2026** til `support@eodhistoricaldata.com`, med **ett**
spørsmål: om artikkeltekst fra `/api/news` kan sendes til en tredjeparts
språkmodell for klassifisering, i et ikke-kommersielt studentprosjekt der
resultatet ikke publiseres eller videreformidles.

**Besvart 2026-09-21**, fire dager før fristen 25.09. Svaret er ja, med
betingelser — se seksjonen under.

De tre øvrige spørsmålene i utkastet ble ikke sendt: om «displaying» rammer en
demonstrasjon i undervisning, om aggregert statistikk i et offentlig repo er
Informasjonen «in repackaged form», og om gratisnivået gir tilgang til
`/api/news` for `.OL`-tickere. De to første står fortsatt ubesvart og gjelder
demonstrasjonen og publiseringsskillet. Det tredje er avgjort av nyhetstesten
2026-09-21: gratisnivået dekker `/api/news` for `.OL`.

*Rettet 2026-09-24:* «står fortsatt ubesvart» stemmer ikke. De to første ble
sendt 21.09 kl. 19:33 og besvart samme kveld: «Yes, we confirm both». Se
«Oppfølgingen samme kveld: begge bekreftet».

---

## EODHDs skriftlige svar: ja, med betingelser

**Mottatt 2026-09-21** fra Alejandro C., EOD Support Team,
`support@eodhistoricaldata.com`. Svar på e-posten sendt 20.09.
*Rettet 2026-10-06:* ifølge Marians innboks kom svaret 20.09 kl. 22:56, fra
«EOD Level 1», `supportlevel1@eodhistoricaldata.com`, signert Alejandro C. med
`support@eodhistoricaldata.com` i signaturen. 21.09 er dagen det ble ført.

### Svaret, ordrett

> Hello Marian,
>
> Yes, we approve the limited use you described: sending headlines and article
> text obtained through our News API to a third-party language model solely to
> classify company relevance for your private, non-commercial course project.
>
> This approval is subject to the conditions you outlined: the output stays
> local, the project is not publicly deployed, and the data is not published,
> redistributed, resold, or used to train any model. Please ensure that your
> chosen LLM service does not use the submitted content for training either.
>
> Bien Cordialement,
>
> Alejandro C.
>
> EOD Support Team

### Spørsmålet som ble stilt, ordrett

Fra `docs/epost-til-eodhd.md`, sendt 20.09. E-posten inneholdt **bare dette ene
spørsmålet** — de tre øvrige i utkastet ble holdt tilbake med vilje, fordi
support erfaringsmessig svarer på det letteste når flere stilles samtidig:

> **Language models.** May article content retrieved from the news API
> (`/api/news`) be used as input to a large language model, in order to
> classify how relevant an article is to a given company and to generate a
> short explanation in Norwegian? The output would be shown only inside our
> locally run application. We ask because another provider we evaluated
> prohibits this explicitly in their feed terms, and your Terms and Conditions
> do not mention language models in either direction.

*Rettet 2026-10-06:* sitatet over er utkastet, ikke spørsmålet som ble sendt.
Det som ble sendt 20.09, står ordrett i [`epost-til-eodhd.md`](epost-til-eodhd.md), «Slik e-postene ble sendt (ført 2026-10-06 fra Marians innboks)».

### Hvem svaret kommer fra

**Avsenderen er EOD Support Team, ikke en juridisk avdeling.** Det er verdt å
føre, fordi det avgjør hvor mye vekt svaret tåler:

- Det er **skriftlig**, fra leverandørens egen supportadresse, og det gjengir
  bruken vår presist nok til at det ikke kan misforstås hva som er godkjent.
  Det er belegg, og det er mer enn vi hadde.
- Det er **ikke** en endring i vilkårene, og ikke et juridisk bindende
  dokument. Vilkårsteksten sier fortsatt ingenting om språkmodeller.

Vi behandler det som en tillatelse gitt til dette prosjektet, i dette omfanget,
i dette semesteret. Ikke som en generell regel, og ikke som noe som overlever en
endring i hva vi gjør.

### De fire betingelsene

Svaret er ikke ubetinget. Ordrett er godkjenningen «subject to the conditions
you outlined», og deretter legges én ny til:

| # | Betingelse | Status hos oss |
|---|---|---|
| 1 | «the output stays local» | Oppfylt. Resultatet vises bare i applikasjonen, som kjører lokalt |
| 2 | «the project is not publicly deployed» | Oppfylt. Applikasjonen publiseres ikke |
| 3 | «the data is not published, redistributed, resold, or used to train any model» | Oppfylt. Artiklene selv: `data/` er gitignorert. De utledede tallene: EODHD bekreftet skriftlig samme kveld at egne sammendragstall ikke er deres Informasjon «in repackaged form» — se «Oppfølgingen samme kveld». Forbeholdet som sto her, er dermed innfridd for EODHDs data. *24.09: gjaldt ikke 20.–23.09, da rå enkeltverdier fra EODHD sto i repoet. Se «Avvik, funnet og rettet 2026-09-23» under «Hva vi publiserer».* |
| 4 | «Please ensure that your chosen LLM service does not use the submitted content for training either» | **Ikke oppfylt.** Se under |

*2026-10-04:* betingelse 4 er oppfylt for den lokale modellen, som er standard, og for Gemini, Anthropic API og OpenAI API med egen nøkkel. For et ChatGPT-abonnement er det ikke avklart. Se «Betingelse 4 og KI-tjenestene (2026-10-04)».

**Betingelse 4 er en plikt EODHD har lagt på oss, ikke en de har oppfylt.**
Godkjenningen er ikke innfridd før vi har slått opp modelltjenestens faktiske
vilkår og sitert setningen som sier at innhold sendt gjennom API-et ikke brukes
til trening — med lenke og dato, på samme måte som alt annet i dette dokumentet.

Det kan ikke gjøres ennå, fordi **ingen modelltjeneste er valgt**. Verken
`prd.md`, `begrunnelser.md` eller noe annet dokument navngir en. FR-605 sier at
promptversjon og modell skal lagres med hver vurdering, men ikke hvilken modell.
Valget er dermed første steg, ikke oppslaget.

*2026-10-04:* tjenesten er valgt og vilkårene er sitert. Standard er en lokal modell, Gemma 4 E4B, og egne nøkler til Gemini, Anthropic API og OpenAI API er valg. Om ChatGPT-abonnementet trener på innholdet, er ikke avklart. Se «Betingelse 4 og KI-tjenestene (2026-10-04)» rett under.

Ført som oppfølgingspunkt med eier nederst i dokumentet.

*Lagt til 2026-10-06:* godkjenningen gjelder bare klassifisering av relevans
(«solely to classify company relevance»). Spørsmålet som ble sendt 20.09,
nevnte ikke forklaringer (`epost-til-eodhd.md`, «Slik e-postene ble sendt»).
Skal KI forklare artikler eller meldinger (plan A), må EODHD spørres på nytt.
Plan B sender ikke EODHDs innhold til modellen og berøres ikke.

### Betingelse 4 og KI-tjenestene (2026-10-04)

**Beslutningen 04.10.** Standard er en lokal modell, Gemma 4 E4B, som kjører i
Ollama i Docker. Den som vil, kan bruke sin egen nøkkel til Gemini 3.5
Flash-Lite, med gratis nøkkel, til Anthropic API eller til OpenAI API.
ChatGPT Plus eller Pro med «Sign in with ChatGPT» kommer senere. Et
Claude-abonnement kan ikke brukes. Ingen nøkkel eller innlogging følger med
appen eller repoet, og hver kobler bare til sin egen. Prøven som valget bygger
på, står i `malinger.md` §19.

**Hva som sendes.** Modellen får bare våre egne resultater: fortegn, styrke,
retning og antall. Den får ingen prosenter, forholdstall, kurser eller volumer,
og ingen artikkeltekst. Betingelse 4 ble stilt for artikkeltekst fra
`/api/news`. Det vi sender nå, er ikke EODHDs innhold. Vilkårene for hver
tjeneste står likevel her, fordi story 4.1 krever dem, og fordi godkjenningen
skal kunne brukes hvis artikkeltekst sendes senere (plan A).

*Lagt til 2026-10-21 (gruppens svar kl. 23:51, under «Prioritering» og story 10.1 i `epics.md`):* «Bare egne resultater». I den nye promptversjonen får modellen bare våre egne resultater. I tillegg til det den får i dag, fortegnet for de tre sjekkene, styrken og retningen (`ki_grunnlag` i `src/ki_grunnlag.py`), er det hvor lenge signalet har vært slik, retningen på hovedindeksen og børsometeret (8.6) når det er bygget. Modellen får ingen kurser, volumer, prosenter eller forholdstall, heller ikke tallene som står på siden. Teksten kan vise til tallene på siden uten å gjenta dem, og hvert tall i teksten kontrolleres fortsatt mot grunnlaget. Delen av linja 2026-10-21 kl. 22:57 om «tallene som alt står på siden» gjelder ikke lenger, og det åpne punktet i den er lukket. Grunnlaget holder seg innenfor avgjørelsen 04.10 (fortegn, styrke, retning og antall), som står, og EODHD spørres ikke. Fra den nye versjonen får grunnlaget for én aksje et antall (dagene), ulikt linja 15.10 (svar 10 kl. 15:53), der grunnlaget for én aksje er uten antall.

*Lagt til 2026-11-30 (gruppens svar kl. 20:34–20:40; G13 i kodegjennomgangen av v1 og story 10.14):* Prompten for dagen sender også selskapsnavn for aksjene i lista som skilte seg ut, høyst fem, og bransjenavn for bransjene med minst to aksjer med en endring, også til skytjenestene. For en egen aksje som siden merker «Utenfor målingen», sendes merket med. Merket er vårt eget resultat, ikke en verdi fra EODHD.

Alt under er lest 04.10.2026.

#### Lokal modell: Gemma 4 E4B

Ingenting sendes ut. Modellen kjører på maskinen, og ingen tredjepart får
grunnlaget eller teksten. Betingelse 4 er oppfylt av seg selv.

Lisensen, fra modellsiden https://huggingface.co/google/gemma-4-e4b-it:
«License: apache-2.0». Versjonen er `gemma4:e4b` med ID `dc35e8d9c606` i
Ollama, som i `malinger.md` §19.

#### Gemini API, med egen gratis nøkkel

Fra Gemini API Additional Terms of Service,
https://ai.google.dev/gemini-api/terms, «Last updated 2026-04-28 UTC»:

- Data i EØS: «If you're in the European Economic Area, Switzerland, or the
  United Kingdom, the terms under "How Google uses Your Data" in "Paid
  Services" apply to all Services, including Google AI Studio and unpaid quota
  in the Gemini API, even though they are offered free of charge.»
- Det som da gjelder: «When you use Paid Services, including, for example, the
  paid quota of the Gemini API, Google doesn't use your prompts (including
  associated system instructions, cached content, and files such as images,
  videos, or documents) or responses to improve our products».
- API-klienter i EØS: «You may use only Paid Services when making API Clients
  available to users in the European Economic Area, Switzerland, or the United
  Kingdom.»
- Formålet: «Use of Google AI Studio and Gemini API is for developers building
  with Google AI models for professional or business purposes, not for
  consumer use.»
- Alder og definisjonen av API-klienter: «You must be 18 years of age or older
  to use the APIs. You also will not use the Services as part of a website,
  application, or other service (collectively, "API Clients") that is directed
  towards or is likely to be accessed by individuals under the age of 18.»

Fra Google APIs Terms of Service, https://developers.google.com/terms, «Last
modified: November 9, 2021», avsnitt 4b: «Developer credentials (such as
passwords, keys, and client IDs) are intended to be used by you and identify
your API Client. You will keep your credentials confidential and make
reasonable efforts to prevent and discourage other API Clients from using your
credentials. Developer credentials may not be embedded in open source
projects.»

**Vår lesning.** Hver kjører sin egen kopi av appen med sin egen nøkkel. Vi gjør
ingen API-klient tilgjengelig for andre, og ingen nøkkel ligger i repoet eller
følger med appen (4b). I EØS gjelder datavilkårene for betalt nivå også
gratisnivået, så Google bruker ikke det som sendes, til å forbedre produktene.
«professional or business purposes» passer dårligst på oss. Det er vår
lesning, ikke en avklaring fra Google.

**Gratisgrensene for Flash-Lite:** 15 kall per minutt og 500 per dag. Tallene
står ikke på Googles side om rate limits, som viser til AI Studio. De er lest
av Marian i AI Studio 04.10.2026 kl. 12:39, for hennes eget prosjekt. Grensene
gjelder per prosjekt og kan være andre for andre.

#### Anthropic API, med egen nøkkel

Fra Commercial Terms of Service, https://www.anthropic.com/legal/commercial-terms,
«Effective June 17, 2025», del B «Customer Content»: «Anthropic may not train
models on Customer Content from Services.» Vilkårene gjelder «Customer's use of
Anthropic API keys».

Fra Anthropic Privacy Center, «Is my data used for model training?»,
https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training,
datert 18.08.2026: «By default, we will not use your inputs or outputs from our
commercial products (e.g. Claude for Work, Anthropic API, Claude Gov, etc.) to
train our models.» De to unntakene står i neste setning: «If you explicitly
report feedback or bugs to us (e.g. via our thumbs up/down feedback button), or
otherwise choose to allow us to use your data, then we may use your chats and
coding sessions to train our models.» Appen gir ingen tilbakemelding til
Anthropic, og den som kobler til, må ikke ha sagt ja til databruk.

**Claude-abonnementet kan ikke brukes.** Fra Agent SDK-oversikten,
https://code.claude.com/docs/en/agent-sdk/overview: «Unless previously
approved, Anthropic does not allow third party developers to offer claude.ai
login or rate limits for their products, including agents built on the Claude
Agent SDK. Use the API key authentication methods described in the Quickstart
instead.»

*Lagt til 2026-10-05:* fra Consumer Terms of Service,
https://www.anthropic.com/legal/consumer-terms, «Effective October 8, 2025»,
avsnitt 2 «Account creation and access», lest 05.10.2026: «You may not share
your Account login information, Anthropic API key, or Account credentials with
anyone else or make your Account available to anyone else.» Det er grunnen til
at ingen nøkkel eller innlogging følger med appen eller repoet (`AD-12`).
Dagsfila 04.10 sier at avsnittet ble slått opp da, men setningen ble ikke
sitert her før nå.

#### OpenAI API, med egen nøkkel

Fra OpenAI Services Agreement, https://openai.com/policies/services-agreement,
«Effective: January 1, 2026», punkt 4.2: «OpenAI will only use Customer Content
as necessary to provide Customer with the Services, comply with applicable law,
enforce the OpenAI Policies, and prevent abuse. OpenAI will not use Customer
Content to develop or improve the Services, unless Customer explicitly agrees to
such use.» Den som kobler til, må ikke ha sagt ja til datadeling.

#### ChatGPT med «Sign in with ChatGPT» (senere)

Fra OpenAIs cookbook-artikkel «Integrating Sign in with ChatGPT in your
Opensource App», https://developers.openai.com/cookbook/articles/sign-in-with-chatgpt,
28.09.2026: «At launch, ChatGPT plan usage is available to open-source projects,
personal projects that run locally, and selected private apps.»

Fra hjelpeartikkelen «Using your ChatGPT plan in other apps and sites»,
https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites:
«Anyone can sign in to participating apps and sites with ChatGPT, but the option
to use your ChatGPT plan is only available with Plus and Pro.»

**Ikke avklart:** ingen av sidene som er lest, sier om innhold sendt gjennom
ChatGPT-abonnementet brukes til trening. Ført som oppfølgingspunkt nederst i
dokumentet.

#### Hva som er oppfylt

| Tjeneste | Trener på det som sendes? | Status |
|---|---|---|
| Lokal modell, Gemma 4 E4B (standard) | Nei, ingenting sendes ut | Oppfylt |
| Gemini, gratis nøkkel, i EØS | Nei, etter EØS-setningen | Oppfylt, etter vår lesning av vilkårene |
| Anthropic API | Nei, unntatt ved tilbakemelding eller samtykke | Oppfylt |
| OpenAI API | Nei, unntatt ved samtykke | Oppfylt |
| ChatGPT-abonnement | Står ikke | Ikke avklart, senere |
| Claude-abonnement | – | Kan ikke brukes |

### Hva dette betyr for relevanseksperimentet

Beslutningen fra 20.09 sa at eksperimentet kjøres på medieartikler bare hvis
EODHD svarer skriftlig ja innen 25.09 **og** `/api/news` viser seg å dekke
`.OL`. Begge forutsetningene er innfridd 21.09, fire dager før fristen.

**Hovedalternativet gjelder.** Reservealternativet — 50 børsmeldinger fra
NewsWebs samlekategori — beholdes som dokumentert alternativ, men er ikke lenger
nødvendig. *Rettet 2026-09-24: her sto «Plan A» og «Plan B». «Plan B» betyr nå
Epic 5B, at KI forklarer signalet.* Det er en
vesentlig forbedring av risikobildet: eksperimentet deler ikke lenger kilde med
meldingsdelen, og et negativt svar fra Euronext velter derfor ikke begge deler
samtidig.

### EODHD er et mellomledd

*Lagt til 2026-09-24.* Godkjenningen over er gitt av EODHD. EODHD eier ikke
innholdet den gjelder. `malinger.md` §10 (22.09) fant at alle ti artiklene i
øyeblikksbildet fra §7.2 peker til `finance.yahoo.com`, og at `content` er et
syndikert utdrag. Kontrollert på nytt 24.09 mot
`data/nyhetstest-raa-2026-09-21.json`: alle ti lenkene har domenet
`finance.yahoo.com`, og det første utdraget er 394 tegn og ender på «Continue
Reading».

Språkmodellbruken er altså **klarert av EODHD, ikke av rettighetshaverne**.
Det er samme forhold som hos Euronext: en leverandør gir tillatelse over
innhold den distribuerer, men ikke eier. E24-klausulen øverst i dette
dokumentet viser at rettighetshavere kan forby nettopp denne bruken.

Det som taler den andre veien: EODHD visste hva API-et returnerer da de
godkjente «article text obtained through our News API». Men svaret kommer fra
supportteamet, og dette dokumentet fører det som belegg for hva leverandøren
aksepterer, ikke som en endring i vilkårene.

Om det holder, er ikke avgjort. Se «Å følge opp».

---

### Oppfølgingen samme kveld: begge bekreftet

**Mottatt 2026-09-21** fra Lana A., EOD Support Team,
`supportlevel1@eodhistoricaldata.com`. Svar på oppfølgingen sendt samme dag
kl. 19:33, i samme tråd som godkjenningen over.

#### Svaret, ordrett

> Hello,
>
> Yes, we confirm both.
>
> Bien Cordialement,
>
> Lana A.
>
> EOD Support Team

#### De to spørsmålene, ordrett slik de ble sendt

Fra `docs/epost-til-eodhd.md`, oppfølgingen sendt 21.09. Dette er spørsmål 2 og
3 fra det opprinnelige utkastet, holdt tilbake 20.09 til språkmodellspørsmålet
var besvart:

> 1. **"Displaying" in an educational setting.** The Personal Use section
>    states that Non-Professional Users are prohibited from "selling, reselling,
>    retransmitting, redistributing, displaying, or granting access to the
>    Information or Services, whether in its original or repackaged form". Does
>    "displaying" cover showing our application, with EODHD price data visible
>    on screen, in a single classroom demonstration to a teacher and fellow
>    students? We read the clause as being about giving others access to the
>    data, but we would rather ask than assume.

> 2. **Aggregated statistics in a public repository.** Our source code and
>    planning documents are in a public GitHub repository, while the downloaded
>    datasets themselves are kept local and excluded from version control. The
>    repository does contain summary statistics we computed from your data — for
>    example the median daily turnover in NOK for a ticker over a three-month
>    period, and the share of exchange announcements falling in a given category.
>    Does such aggregated, derived statistics count as the Information "in
>    repackaged form", or is it outside the scope of the clause?

> To be concrete about the second question: what is published is a table of
> fifteen tickers with one median turnover figure each, computed over 65 trading
> days, plus percentage shares per announcement category. The underlying price
> series and announcements are not published and are excluded from version
> control. If that distinction is not one your terms recognise, we would like to
> know now rather than later.

*Rettet 2026-10-06:* sitatene over er utkastet, ikke spørsmålene som ble
sendt. Det som ble sendt 21.09 kl. 19:33, står ordrett i [`epost-til-eodhd.md`](epost-til-eodhd.md), «Slik e-postene ble sendt (ført 2026-10-06 fra Marians innboks)».

#### Hva svaret dekker

Svaret er kort, men det er ikke uklart: begge spørsmålene er stilt som ja/nei
med vår egen lesning oppgitt, og «we confirm both» bekrefter den lesningen.
Konkret:

| # | Spørsmål | Bekreftet |
|---|---|---|
| 1 | Demonstrasjonen for lærer og klasse er del av det ikke-kommersielle studieprosjektet, ikke offentlig drift | Ja |
| 2 | Egne sammendragstall i et offentlig kodelager er vårt eget resultat, ikke Informasjonen «in repackaged form» | Ja |

#### Hva svaret ikke dekker

**Det gjelder EODHD og EODHDs data.** Det er den eneste rekkevidden en
leverandør kan gi: de kan si hva de aksepterer med sine egne data, ikke med
andres.

Det har en presis konsekvens her. Spørsmål 2 nevnte **to** typer tall — median
daglig omsetning per symbol, som er utledet av EODHD-kurser, og
kategorifordelinger i meldingsbildet, som er utledet av NewsWeb-meldinger.
Bekreftelsen rekker bare over den første. **Kategorifordelingene i
`malinger.md` §4 ligger under Euronexts vilkår**, og de er ikke avklart av
dette svaret. At begge sto i samme spørsmål, gjør ikke at ett svar dekker
begge.
*Rettet 2026-10-06:* spørsmål 2 i e-posten som ble sendt, nevnte bare median
daglig omsetning, ikke kategorifordelingene fra NewsWeb ([`epost-til-eodhd.md`](epost-til-eodhd.md), «Slik e-postene ble sendt (ført 2026-10-06 fra Marians innboks)»). De er derfor
ikke dekket. Konklusjonen står, men grunnen er en annen: de ble ikke spurt om.

**Avsenderen er igjen support, ikke en juridisk avdeling** — og en annen person
enn den som svarte om språkmodeller. Samme forbehold gjelder som over: dette er
belegg for hva leverandøren aksepterer, ikke en endring i vilkårsteksten.
Vilkårene sier fortsatt det de sa.

### Plan B for KI-laget: dekker svarene utledede kursverdier til en modell?

**Kontrollert 2026-09-23**, mot de to svarene over. Plan B sender *utledede*
verdier fra EODHD-kurser — fortegn og målinger for de tre sjekkene, styrke og
retning — til en tredjeparts språkmodell, som skal forklare signalet. Rå
kursserier sendes ikke.

**Ingen av de to svarene dekker dette direkte.**

| Svar | Hva det dekker, ordrett | Hvorfor det ikke dekker plan B |
|---|---|---|
| Alejandro C., 21.09 | «sending headlines and article text obtained through our News API to a third-party language model solely to classify company relevance» | Et annet endepunkt (`/api/news`, ikke `/api/eod`), et annet innhold (artikler, ikke kurser) og et annet formål (relevans, ikke forklaring) |
| Lana A., 21.09 | «Yes, we confirm both» — egne sammendragstall er ikke Informasjonen «in repackaged form» | Spørsmålet gjaldt å **publisere** utledede tall i repoet, ikke å **sende** dem til en tredjepart |

**Det nærmeste belegget** er det andre svaret: EODHD regner ikke egne utledede
tall som sine data «in repackaged form». Utledede signalverdier er av samme art.
Men det er en analogi. Ordlyden sier det ikke.

**Et funn som gjør grensen konkret:** forklaringen til interessesjekken er i dag
`"volum {dagens_volum} mot median {median_volum}"` (`src/signalberegning.py`).
Dagens volum er et **rått datapunkt fra EODHD**, ikke en utledet verdi. Sendes
målingene slik de står, går rådata til modellen. Plan B må sende forholdstallet
(volum mot median), ikke tallene det er regnet av.

*Rettet 2026-10-01 (story 2.1c):* forklaringen er nå forholdstallet, «volum X ×
medianen», og `Sjekk.maaling` er forholdstallet. Ingen volumtall står i teksten
lenger.

**Betingelse 4 gjelder uansett.** Modelltjenesten skal ikke trene på det som
sendes, og det må være dokumentert før noe sendes. Om ett spørsmål til EODHD
skal stilles om plan B, er ført under «Å følge opp».

*Avgjort 2026-10-04:* vi spør ikke. Grunnen: bare våre egne resultater sendes til modellen, altså fortegn, styrke, retning og antall, og ingen prosenter, forholdstall, kurser eller volumer. `malinger.md` §19 viste at målingene ikke ga bedre tekst.

---

## Prøven 13.10: utbytte og valutakurs på gratisnivået

*Lagt til 2026-10-13.* Tre kall etter kveldens henting, ett om gangen, godkjent
som svar 19, 20 og 22 i `sprint-change-proposal-2026-10-13.md`. Hvert kall kostet
1 kall. Kvoten etterpå: 18 brukt og 2 igjen, og `extraLimit` uendret. Svarene
ligger bare lokalt, i `data/raa/utbytte-proeve-2026-10-13.json` (regel 10 og 16).
Ingen beløp, kurser eller valutakurser står her.

| Endepunkt | Status | Rader | Første og siste `date` | Felt |
|---|---|---|---|---|
| `/api/div/EQNR.OL`, uten `from` og `to` | 200 | 64 | 2002-05-08 og 2026-11-13 | `date`, `declarationDate`, `recordDate`, `paymentDate`, `period`, `value`, `unadjustedValue`, `currency` |
| `/api/div/FRO.OL`, uten `from` og `to` | 200 | 68 | 2001-05-22 og 2026-09-17 | De samme åtte |
| `/api/eod/USDNOK.FOREX`, fra 2025-10-14 til 2026-10-13 | 200 | 313 | 2025-10-14 og 2026-10-13 | `date`, `open`, `high`, `low`, `close`, `adjusted_close`, `volume` |

Utbyttet:

- `currency` er `NOK` i alle radene for begge aksjene.
- `EQNR.OL`: `declarationDate` er fylt ut i 41 av 64 rader, `recordDate` i 0 og
  `paymentDate` i 52. `value` og `unadjustedValue` er like i alle 64.
- `FRO.OL`: `declarationDate`, `recordDate` og `paymentDate` er ikke fylt ut i
  noen av de 68 radene. `value` og `unadjustedValue` er ulike i 42.
- Kommende utbytte (spørsmål 19): ja for `EQNR.OL`. Én rad har `date`
  2026-11-13 og `paymentDate` 2026-11-25, etter 13.10. `FRO.OL` har ingen dato
  etter 13.10.

Utbyttet går altså lenger tilbake enn året vilkårene nevner for EOD-dataene
(«within the past year only»).

---

## EODHD: studentrabatt (svar 2026-09-16)

**Mottatt 2026-09-16 kl. 23:20**, slik Marians innboks viser det, fra «EOD Level 1»,
`supportlevel1@eodhistoricaldata.com`, signert Levon V., EODHD Support Team.
Svar på kontaktskjemaet på eodhd.com/pricing, sendt samme kveld.

### Svaret, ordrett

> Hello,
>
> To apply for a student/academic discount, you can pay for any package via
> credit card (it’s important: not PayPal) on this page:
> https://eodhd.com/pricing and then tell us about that, and after that you will
> need to provide your student card or a similar document to get the discount.
> We will modify the subscription, so you won’t pay for the second month
> (meaning the first two months, combined, will cost 50% each), and after that
> the subscription will cost 50% of its price for the next 10 months, for a
> total of 12 months of this discount.
>
> Bien Cordialement,
>
> Levon V.
>
> EODHD Support Team

### Spørsmålet som ble stilt, ordrett

> I would like to know more about discounts for students and for academic purposes

### Hvem svaret kommer fra

Kundestøtten, ikke en avtale. Rabatten og prisene kan endres, og sjekkes på nytt
før noen bruker dem.

### Hva vi gjorde med det

Se beslutningen i `prd.md`, NFR-01.

---

## Mediekilder vurdert for relevanseksperimentet

**Sjekket 20.09.2026.** Relevanseksperimentet skulle måle symbolmatching mot
KI-klassifisering på omtrent 50 medieartikler. Det forutsetter en mediekilde vi
har lov til å sende inn i en språkmodell. Seks kilder er vurdert.

| Kilde | Status | Hvorfor |
|---|---|---|
| E24 | **Avvist** | Åpen RSS med børsstoff, men feeden forbyr eksplisitt bruk som input til språkmodeller |
| Finansavisen / Hegnar | **Avvist** | Ingen lisensvilkår oppgitt, og stoffet ligger i hovedsak bak betalingsmur |
| NRK | **Avvist** | Avviser automatisert henting med HTTP 403 |
| NTB Kommunikasjon | **Avvist** | Ingen vilkår eller API dokumentert, og det er pressemeldinger — ikke medieartikler |
| finans.no | **Avvist** | Åpen RSS uten synlige restriksjoner, men dekker privatøkonomi, ikke børsnoterte selskaper |
| Feedly | **Avvist** | API-vilkårene forbyr masseimport og -eksport uten eksplisitt tillatelse |

### E24

Åpen RSS på `https://e24.no/feed/rss/`, med børsstoff. Feeden inneholder i sitt
eget `<description>`-felt en klausul som forbyr bruk av innholdet — overskrifter,
sammendrag, lenker, fulltekst og metadata — som input til store språkmodeller og
generative KI-systemer. Klausulen er sitert ordrett i seksjonen «E24: forbud mot
KI-bruk» over.

Lisenshenvendelser går til `nyhetssjefer@e24.no`. Kilden er altså ikke stengt for
alltid, men den er stengt for oss uten en avtale vi ikke har tid til å inngå før
uke 41.

### Finansavisen / Hegnar

`hegnar.no` omdirigerer til `finansavisen.no`. `robots.txt` har ingen
KI-spesifikke regler og oppgir `crawl-delay` på 10 sekunder. Ingen lisensvilkår
er oppgitt noe sted.

**Fraværet av et forbud er ikke en tillatelse.** `robots.txt` regulerer
høflighet i henting, ikke hva innholdet kan brukes til etterpå, og den er ikke
en lisens. Dette er samme resonnement som ble brukt på EODHD i seksjonen over:
taushet er ikke tillatelse. Stoffet ligger dessuten i hovedsak bak betalingsmur,
så spørsmålet om lovlig henting kommer før spørsmålet om lovlig bruk.

### NRK

Avviser automatisert henting med HTTP 403. Spørsmålet om vilkår ble derfor aldri
aktuelt — kilden svarer ikke.

### NTB Kommunikasjon

Publiserer pressemeldinger åpent, men ingen vilkår og intet API er dokumentert
på nettstedet.

Viktigere er sjangeren: dette er **pressemeldinger, ikke medieartikler**. Det er
samme sjanger som NewsWeb allerede gir oss gratis og med avklart
utstederkobling. Kilden ville ikke gitt eksperimentet det det mangler.

### finans.no

Åpen RSS uten synlige restriksjoner — den eneste av de seks som ikke stoppes av
vilkår. Men den dekker privatøkonomi: lån, sparing og forbruk, ikke
børsnoterte selskaper. Feil type kilde til dette formålet.

### Feedly

API-vilkårene forbyr masseimport eller -eksport av innhold uten eksplisitt
tillatelse, og en innsamling av 50 artikler er nøyaktig det.

Feedly ville dessuten lagt **en andre usikker lisens oppå utgiverens**. En
aggregator gir ikke rettigheter utgiveren ikke har gitt, så vi ville sittet med
to vilkårssett å svare for i stedet for ett.

### Konklusjon

**Det ble ikke funnet noen norsk mediekilde med åpen feed og vilkår som tillater
å sende innholdet inn i en språkmodell.**

De seks kildene faller på fire forskjellige grunner — eksplisitt forbud,
manglende vilkår, teknisk avvisning og feil sjanger — og det er verdt å merke
seg at bare én av dem, E24, faktisk har tatt stilling til spørsmålet. De andre
har ikke sagt nei; de har ikke sagt noe.

---

## Oslo Børs NewsWeb

```
https://api3.oslo.oslobors.no/v1/newsreader/list?category=&issuer=&fromDate=ÅÅÅÅ-MM-DD
```

Offisielle børsmeldinger. Ett døgn (15.09.2026) ga 102 meldinger fra 73 utstedere.
Meldingsobjektet har 20 felter — blant dem `issuerSign`, `issuerName`,
`category`, `publishedTime` og `title`, men **ikke noe språkfelt**. Hele
feltlista er målt 2026-09-21 og står i `malinger.md` §7.3.

Tre forbehold, to av dem nå avklart:

1. ~~**Vilkårene er ikke kontrollert.**~~ **Kontrollert 2026-09-21** — se
   seksjonen under. API-et er fortsatt udokumentert og er backend-en til Oslo
   Børs' egen nettside, ikke et publisert utvikler-API, men vilkårene for
   nettstedet dekker det.
2. **Ingen garanti for stabilitet.** Det kan endres eller stenges uten varsel.
   Vi lagrer derfor rådata lokalt fra første henting. *Merk at lagringen selv
   er berørt av vilkårene — se seksjonen under.*
3. ~~**Oslo Børs eies av Euronext.** Vilkårene henger derfor trolig sammen~~ —
   **bekreftet 2026-09-21.** Begge domenene er navngitt i samme dokument.

Meldingene er allerede knyttet til utsteder. Det betyr at KI ikke brukes til å
avgjøre hvilket selskap en melding gjelder — den jobben gjør `issuerSign`. KI
brukes først etter at kategorifiltrering i vanlig programkode har luket bort
støyen, og da til å forklare innholdet på norsk.

---

## Oslo Børs NewsWeb og Euronext: hva vilkårene sier

**Kontrollert 2026-09-21.** To dokumenter er lest i sin helhet, ikke forsidene:

1. `https://newsweb.oslobors.no/disclaimer` — NewsWebs egen ansvarsfraskrivelse
   og rettighetserklæring, på norsk og engelsk.
2. `https://www.euronext.com/en/terms-use` — Euronexts «Legal notices and terms
   and conditions of use», sist oppdatert 29. april 2021 ifølge dokumentet selv.

Alt som er sitert under, er ordrett fra de to. Der noe er uthevet i et sitat, er
uthevingen vår og er merket som det.

Funnet er uavhengig verifisert 2026-09-21 mot samme kilde.

### De to kildene deler vilkår — det er ikke lenger en antakelse

Forbeholdet fra 20.09 sa at vilkårene for NewsWeb og for finanskalenderen
«trolig henger sammen» fordi Oslo Børs eies av Euronext. Det er nå bekreftet på
to måter.

Euronexts vilkår lister opp hvilke nettsteder de gjelder for, og begge står der
(uthevingen er vår):

> This website, euronext.com, and the websites connect.euronext.com,
> **live.euronext.com**, ise.ie, interbolsa.pt, corporateservices.euronext.com,
> euronextfx.com, companywebcast.com, webcast.nl, webinar.nl, royalcast.nl,
> insiderlog.se, insiderlog.com, commcise.com, complylog.com, **oslobors.no**,
> **newsweb.oslobors.no**, euronextvps.no, fishpool.eu, vp.dk,
> borsaitaliana.it, mtsmarkets.com, montetitoli.com, ccg.it, gatelab.com and
> elite-network.com are owned and operated by Euronext N.V. and/or its
> subsidiaries and affiliates.

Og Oslo Børs' egen side om ansvar og rettigheter,
`oslobors.no/Oslo-Boers/Om-Oslo-Boers/Ansvar-og-rettigheter`, videresender nå
til nettopp `euronext.com/en/terms-use`. Kontrollert 2026-09-21.

Én vilkårskontroll dekker altså begge kildene, slik oppfølgingspunktet la opp
til.

### De tre klausulene som rammer oss

Dette er ikke en kilde som tier. Tre klausuler, sitert ordrett og uten
utheving.

**1. Automatisert henting — forbudt uten skriftlig tillatelse på forhånd:**

> Except if we give you prior written permission, use of any Web browsers
> (other than generally available third-party browsers), engines, software,
> spiders, robots, avatars, agents, tools or other devices or mechanisms to
> navigate, search or determine the Euronext Website is strictly prohibited.

«Software … or other devices or mechanisms to navigate, search or determine»
beskriver det vi gjør. Vi henter med en programmert forespørsel, ikke med en
alminnelig nettleser, så unntaket i parentesen — «generally available
third-party browsers» — treffer ikke.

**2. Systematisk uttrekk til en samling — forbudt uten skriftlig tillatelse.**
Klausulen står inne i en lengre oppramsing:

> You further acknowledge and agree that, unless Euronext, its applicable
> affiliate, and/or the applicable Third Party Provider give you prior written
> permission, you will not sell, license, rent, modify, print, copy, reproduce,
> download, upload, transmit, distribute, disseminate, publicly display,
> publicly perform, publish, edit, adapt, compile or create derivative works
> from any Content or materials (including, without limitation, through framing
> or systematic retrieval to create collections, compilations, databases or
> directories) or otherwise transfer any of the Content to any third person
> (including, without limitation, others in your company or organisation).

«Systematic retrieval to create collections, compilations, databases or
directories» er en presis beskrivelse av det lokale meldingslageret i FR-406.
Også `download` og `copy` står på lista.

**3. Hva én bruker faktisk har lov til.** Dette er den klausulen en
tillatelsesforespørsel må forholde seg til, fordi den definerer hva som er
tillatt uten avtale — og dermed hvor mye mer vi ber om:

> You may print or download a single, unaltered, permanent copy or one
> temporary copy in a single computer’s memory of any Content for your
> personal, non-commercial use only, provided you keep intact all trademark,
> copyright and other proprietary notices.

Rammen er **én kopi**, til **personlig, ikke-kommersiell** bruk. Et daglig
uttrekk for femten utstedere som bygger seg opp over tid, er noe annet enn én
kopi, uansett hvor privat bruken er. Det er avstanden mellom denne setningen og
det vi gjør, forespørselen til Euronext må dekke.

### Undervisningsunntaket

Unntaket står i avsnittet rett etter klausul 3, og er den eneste åpningen vi
har funnet i noen kilde i dette prosjektet:

> Educational institutions may download and reproduce Content on the Euronext
> Website for distribution in the classroom solely for educational purposes.
> Distribution outside the classroom or for other than solely educational
> purposes requires express written permission in accordance with the above
> provisions.

**Tre spenninger som ikke lar seg løse ved å lese videre:**

1. **Unntaket tillater nedlasting, forbudet rammer midlene.** Klausulen sier
   utdanningsinstitusjoner *kan* «download and reproduce Content». Forbudet mot
   software, roboter og verktøy for å navigere nettstedet har intet tilsvarende
   unntak. Den ene setningen tillater resultatet, den andre forbyr veien dit. Vi
   vet ikke hvordan Euronext leser de to sammen.
2. **«Educational institutions» — er det oss?** Klausulen er skrevet om
   institusjoner, ikke om studenter. Høgskolen i Molde er en
   utdanningsinstitusjon; en studentgruppe som kjører et prosjekt lokalt er ikke
   åpenbart det samme, og ikke åpenbart noe annet.
3. **Et offentlig repo er «distribution outside the classroom».** Det vi
   publiserer fra NewsWeb er utledet statistikk — kategorifordelingene i
   `malinger.md` §4 — ikke meldingene. Men unntaket er uttrykkelig avgrenset til
   klasserommet, og alt utenfor krever «express written permission».

### NewsWebs egen rettighetserklæring, i tillegg

`newsweb.oslobors.no/disclaimer` legger et norskrettslig lag oppå. Ordrett fra
den norske versjonen:

> Denne databasen er beskyttet av Åndsverksloven § 43 og Oslo Børs har enerett
> til å råde over hele eller vesentlige deler av databasens innhold.
> Tilgjengeliggjøring av materialet utenfor det private området og
> eksemplarfremstilling som ikke er til privat bruk eller som ellers er hjemlet
> i lov, kan kun skje etter særskilt avtale med Oslo Børs. Som
> eksemplarfremstilling regnes nedlasting og lagring på datamaskin eller på
> annen innretning som kan gjengi materialet. Som tilgjengeliggjøring regnes så
> vel aktiv overføring eller overlatelse av materialet til andre, som det at
> materialet stilles til rådighet for andres tilegnelse på eget initiativ.

Erklæringen definerer sine egne begreper, og definisjonene treffer oss direkte:
**nedlasting og lagring på datamaskin *er* eksemplarfremstilling** etter denne
teksten. Om automatisert henting sier den derimot ingenting — det står bare i
Euronext-vilkårene.

Ansvarsdelen er ren fraskrivelse og sier ingenting om bruk:

> Oslo Børs oppbevarer og distribuerer opplysninger på dette nettstedet iht.
> kravene i verdipapirhandelloven § 5-12. Oslo Børs har ikke ansvar for feil
> eller unøyaktigheter i informasjonen.

### Lenker til Euronexts nettsteder (lest 2026-10-06)

Marian leste avsnittet «Use of Links» i Euronexts vilkår
(https://www.euronext.com/en/terms-use) 2026-10-06 kl. 20:42. Vilkårene gjelder
også `newsweb.oslobors.no`, `oslobors.no` og `live.euronext.com` (lista under
«De to kildene deler vilkår»). Ordrett:

> Euronext prohibits caching, unauthorised hypertext links by others to the
> Euronext Website and the framing of any Content available on its Euronext
> Website. Euronext reserves the right to disable any unauthorised links or
> frames and disclaims any responsibility for the content available on any other
> site reached by links to or from the Euronext Website.

**Marians beslutning 2026-10-06:** appen lenker ikke til `newsweb.oslobors.no`,
`oslobors.no` eller `live.euronext.com`. Aksjedetaljen lenker til selskapets
investorside, der mange selskaper viser dagens kurs og børsmeldingene sine, og
nevner NewsWeb uten lenke. Vi ber ikke Euronext om tillatelse, fordi brevet
21.09 og purringen 22.09 ikke er besvart.

### Hvor vi henter fra, og hvorfor det ikke er et forsvar

**Faktum:** hentingen skjer fra `api3.oslo.oslobors.no`, og det vertsnavnet
står **ikke** i vilkårenes liste over nettsteder. Lista navngir
`newsweb.oslobors.no`, som er nettstedet API-et er backend for.

**Dette brukes ikke som forsvar.** Innholdet er det samme — de samme
børsmeldingene, fra den samme databasen. Og klausulen om «systematic retrieval
to create collections, compilations, databases or directories» rammer
*handlingen*, ikke vertsnavnet den utføres mot. Vilkårene definerer dessuten
«the Euronext Website» vidt: «the web pages of Euronext available to the general
public, including any linked pages owned and operated by Euronext».

Vi legger til grunn at API-et er dekket. Å bygge på at det ikke er navngitt,
ville vært å lete etter et smutthull, ikke etter et svar — og et smutthull er
ikke noe vi kan sitere i en innlevering.

### Hva dette betyr for oss

| Spørsmål | Svar i vilkårene |
|---|---|
| Sier de noe om automatisert henting? | **Ja, uttrykkelig.** Forbudt uten skriftlig tillatelse på forhånd |
| Sier de noe om videreformidling? | **Ja, uttrykkelig.** Forbudt uten skriftlig tillatelse, med ett unntak for utdanningsinstitusjoners bruk i klasserommet |
| Hva er tillatt uten avtale? | Én kopi, til personlig og ikke-kommersiell bruk |
| Er undervisningsbruk regulert? | Ja. Dette er den eneste kilden vi har undersøkt som har en uttrykkelig undervisningsklausul |
| Skiller de på kommersiell og ikke-kommersiell bruk? | Ja, i begge klausulene over |

Dette er motsatt situasjon av EODHD. Der var problemet taushet. Her er problemet
ordlyd.

### Vurderingen av det offentlige repoet står ikke lenger uimotsagt

**Rådgivningsøkta 2026-09-21 kl. 18:28** vurderte de aggregerte tallene i det
offentlige repoet — medianomsetning per symbol, kategorifordelinger, kalltall —
som **lav risiko**.

Den vurderingen var bygget på **EODHDs ordlyd alene**, der det eneste som
trekker mot oss er ordet «repackaged» i en klausul som ellers handler om å gi
andre tilgang.

Etter Euronext-funnet hadde posisjonen «sammendragsstatistikk er ikke
databasen» ordlyd mot seg i **tre** tekster. **Én av dem er nå avklart skriftlig
i vår favør**, de to andre står:

| Kilde | Ordlyden som trekker mot posisjonen | Status |
|---|---|---|
| EODHD | «…whether in its original or repackaged form» | **Avklart 2026-09-21.** EODHD bekrefter skriftlig at egne sammendragstall ikke er Informasjonen «in repackaged form» |
| Euronext | «Distribution outside the classroom … requires express written permission» | **Står.** Forespørselen er ubesvart |
| NewsWeb / Åndsverkloven § 43 | «enerett til å råde over hele eller **vesentlige deler** av databasens innhold» | **Står.** Hva som utgjør en «vesentlig del», er ikke noe vi kan avgjøre selv |

**Avklaringen rekker bare så langt som EODHDs egne data.** Den dekker
medianomsetning per symbol, som er regnet ut av EODHD-kurser. Den dekker ikke
kategorifordelingene i `malinger.md` §4, som er utledet av NewsWeb-meldinger og
ligger under de to tekstene som står igjen. Se «Oppfølgingen samme kveld: begge
bekreftet».

Posisjonen er altså delt i to. For EODHD-tallene er den ikke lenger vår egen
vurdering, men noe leverandøren har bekreftet skriftlig. For NewsWeb-tallene
står den som før: en forsvarlig posisjon med ordlyd mot seg i to tekster, og en
median er fortsatt ikke en kursserie.

**Konsekvensen er praktisk:** brevet til Euronext nevner derfor det offentlige
repoet **eksplisitt**, i stedet for å holde det utenfor og be om tillatelse bare
til hentingen. Å be om tillatelse til én ting mens man gjør to, gir et svar man
ikke kan bruke.

### Forespørsel om skriftlig tillatelse er sendt

**Sendt 2026-09-21** til `copyrightpermissionsEurope@euronext.com` — adressen
vilkårene selv oppgir for slike forespørsler, sammen med postadressen til
Euronext, Legal Department, Copyright Agent, Beursplein 5, 1012 JW Amsterdam.

Forespørselen beskriver det vi faktisk gjør:

- ikke-kommersielt studentprosjekt, høstsemesteret 2026
- **ett uttrekk per døgn** for ca. 15 utstedere
- applikasjonen kjører lokalt og publiseres ikke
- ingen videreformidling av meldingene
- **men kildekode og planleggingsdokumenter ligger i et offentlig repo**, med
  utledet statistikk og uten meldinger — ført eksplisitt, jf. avsnittet over
- samme spørsmål stilt for **finanskalenderen på `live.euronext.com`**, siden
  begge domenene ligger under de samme vilkårene

**Frist: 2026-09-28.** Den er vår egen — brevet ber ikke om svar innen noen dato,
og Euronext har ikke lovet noe.

**Purring sendt 2026-09-22**, i samme tråd. Den spør om forespørselen 21.09 kan
innvilges og om svaret også gjelder finanskalenderen (spørsmål 1). Den stiller
dessuten et spørsmål det første brevet ikke hadde med: om meldingstitler og
-tekst kan sendes til en tredjeparts språkmodell (spørsmål 2). Det er
overføringsklausulen, *«otherwise transfer any of the Content to any third
person»*. Purringen tilbyr også et smalere alternativ: et lite, manuelt innsamlet
utvalg, brukt én gang til et dokumentert klassifiseringseksperiment. Brevet
setter ingen dato, og vår frist 2026-09-28 står uendret internt. Teksten er ført
i `docs/epost-til-euronext.md`, men ingen sendt kopi finnes lokalt, så
ordlyden er slik den ble gjengitt.

### Beslutningen gruppen har tatt i mellomtiden

Hentingen fortsetter mens forespørselen er ubesvart. Det er et valg, ikke en
forglemmelse, og det skal stå som et valg.

**Faglærer er ikke varslet om funnet, og skal ikke varsles.** Det er besluttet
av gruppen 2026-09-21. Vi fører det her fordi det hører til beslutningen: det er
gruppen selv som bærer ansvaret for å fortsette hentingen mens rettighetshaveren
ikke har svart, uten å ha lagt spørsmålet fram for faglærer først.

Grunnlaget vi bygger på i mellomtiden, er undervisningsunntaket og det at
forespørselen faktisk er sendt — ikke at vilkårene tillater hentingen. De gjør
de ikke, og det står dokumentert over.

Uteblir svaret innen 28.09, er det en ny beslutning som må tas. Ført som
oppfølgingspunkt med eier nederst i dokumentet.

*Endret 2026-09-23.* **Det hentes ikke fra NewsWeb før Euronext har svart.**
Beslutningen over var begrunnet med at en stopp «ville lammet meldingsdelen i
den uken det er tid til å bygge den» (`docs/reflection-log.md`, 21.09). Den
grunnen gjelder ikke lenger. 23.09 ble det besluttet at Epic 1–3 bygges først,
at meldingsdelen (Epic 6) venter på Euronext, og at KI-laget har en plan B
(Epic 5B) som ikke trenger NewsWeb.

**Beslutningen fra 21.09 ble dessuten aldri satt ut i livet.** Siste henting var
21.09 kl. 17:42 (`data/newsweb-felter-raa-2026-09-21.json`), før forbudet ble
lest kl. 18:06, og det er ikke hentet etterpå. Kontrollert på gruppens maskiner
23.09.

**«Skal ikke varsles» er erstattet:** faglærer er ikke kontaktet direkte.
Avhengigheten av Euronext, at det ikke hentes, og plan B står i Product Brief,
som leveres 27.09.

### Konklusjon

**Nei — dokumentert, med et unntak som kan gjelde oss, og en forespørsel ute.**
Dette er den første kilden i prosjektet som både forbyr uttrykkelig *og* har en
undervisningsklausul. Spørsmålet er ikke lenger om vilkårene sier noe, men om
unntaket rekker over det vi gjør, og hvem det gjelder for.

Børsmeldinger er kjernen i produktet, og det er denne kilden som leverer dem.
Svaret fra Euronext er derfor prosjektets største åpne risiko.

---

## Handelskalenderen

*Lagt til 2026-09-27 (punkt 3 i PRD-en).* Kilden er Euronexts «2026 Holiday Calendar for Euronext’s Cash and Derivatives markets» (fila begynner med IF251107CADE), som viser til `www.euronext.com/terms-use`, vilkårene over. Marian lastet den ned selv, og programmet henter den aldri (klausul 1). Datoene ble lest ut i rådgivningsøkta, sjekket av Marian og kontrollert mot samme fil, SHA-256 617bc559510ef3a3d86d4a8b804422d0ba4c4dae43782a0a728d57a23fc4b1c5. PDF-en committes ikke. Klausul 2 nevner også «copy» og «publish», så her står bare dagene, med henvisning. At ti stengte dager ikke er dokumentet, er vår egen vurdering.

Stengt i 2026, alle hverdager: 2026-01-01, 2026-04-02, 2026-04-03, 2026-04-06, 2026-05-01, 2026-05-14, 2026-05-25, 2026-12-24, 2026-12-25 og 2026-12-31. 2026-04-01 er halv handelsdag og regnes som børsdag. Dagene for 2027 føres inn når Euronext publiserer dem.

Hodet i PDF-en sier «07 November 2026», men dokumentet er merket «© 2025». Datoene avhenger ikke av det.

*Lagt til 2026-11-07 (gruppens svar kl. 11:05 og 11:10, story 2.16):* Euronexts kalender for 2027 (fila begynner med IF261106CADE, 06.11.2026) ble lastet ned for hånd, lest ut av rådet og sjekket av gruppen, SHA-256 199618806d085c381a373449588495e5ba11e6ea96d1c8d7f77361fc6f18035e. Programmet henter den aldri, og PDF-en committes ikke. Stengt i 2027, alle hverdager: 2027-01-01, 2027-03-25, 2027-03-26, 2027-03-29, 2027-05-06, 2027-05-17, 2027-12-24 og 2027-12-31. 2027-03-24 er halv handelsdag og regnes som børsdag. Med story 2.16 regner appen ut de stengte hverdagene for hvert år etter reglene Oslo Børs følger, med påsken regnet ut, og listene for 2026 og 2027 blir tester regelen må stemme med (avgjort kl. 11:05). Ingen henting og ingen API-kall.

*Rettet 2026-11-07 (gjennomgangen av 2.16, VG4):* setningen over om at dagene for 2027 føres inn når Euronext publiserer dem, gjelder ikke lenger. Dagene for 2027 står over, og med 2.16 føres ingen dager inn for hånd.

---

## Hva vi publiserer, og hva vi ikke publiserer

Besluttet 2026-09-20, da det ble bekreftet at repoet er offentlig i
IBE160-organisasjonen.

Skillet går mellom **aggregert statistikk utledet av en kilde** og **selve
datasettet**.

| Publiseres i repoet | Blir liggende lokalt |
|---|---|
| Median daglig omsetning per symbol | Kursseriene fra EODHD |
| Kategorifordelinger i meldingsbildet | Meldingene fra NewsWeb |
| Kalltall, kvoteforbruk og måleresultater | Alt innhold i `data/` |
| Metodebeskrivelser og konklusjoner | |
| Meldingstitler: fjernet 2026-09-24 til Euronext har svart. Brevet 21.09 opplyste om dem, og de ligger i historikken | |
| Antall tagger og hva de handler om | EODHDs tagger ordrett, fjernet 2026-09-27. De ligger i historikken |

*2026-10-03:* demobasen (FR-411) har oppdiktede tall og er ikke kildedata. Den
ligger likevel under `data/` og publiseres ikke, så skillet over gjelder uendret.

*2026-09-24:* brevet til Euronext 21.09 opplyste om «a small number of
announcement titles quoted in our documentation to show what we measured»
(`docs/epost-til-euronext.md`). De 13 titlene fra NewsWeb sto ordrett i
`malinger.md` §4, og fire av dem også i `begrunnelser.md`. De er byttet med
korte beskrivelser, samme prinsipp som for EODHD-verdiene (regel 16 i
`CLAUDE.md`): vilkårene forbyr å gi innholdet videre, svaret er ikke kommet, og
én av titlene navnga en person. De tre titlene om språkgjenkjenningen i
`malinger.md` er konstruerte og står. Ingen artikkeltitler eller utdrag fra
EODHD-nyhetene står ordrett i sporede filer, kontrollert mot
`data/nyhetstest-raa-2026-09-21.json` samme dag.
*2026-09-26:* to titler i `malinger.md` («Fire sidefunn») og i PRD-memloggen ble
oversett 24.09. De er byttet med en beskrivelse.
*2026-09-27:* EODHDs tagger regnes også som meldingsinnhold. De sto ordrett i
`docs/kontroll-2026-09-22.md`, i rettingsplanen og i `malinger.md` §10, og er
byttet med antall og beskrivelser. Avgjort av oss etter kontrollen 26.09
(`docs/kontroll-2026-09-26.md`). Den andre av de tre konstruerte titlene i
`malinger.md` var bygget av en ekte tittel, og er skrevet om.

`data/` ligger i `.gitignore`, sammen med `.env`. Rådata og API-nøkler er derfor
ikke eksponert.
*24.09: gjelder filene. Rå enkeltverdier fra EODHD sto likevel i sporede
dokumenter 20.–23.09. Se «Avvik, funnet og rettet 2026-09-23» under.*

**Kontrollert 20.09.2026.** Hele repoet ble gjennomgått for kildedata som ligger
slik de kom fra leverandøren:

- Ingen fil under `data/` har noen gang vært sporet — ikke i HEAD, og ikke i noen
  commit i historikken. Kontrollert på objektnivå, ikke bare mot filnavn.
- Ingen sporet fil inneholder rålinjer fra EODHD eller NewsWeb: ingen
  `issuerSign`, `publishedTime` eller `adjusted_close`, og ingen JSON-blokker i
  dokumentene.
- Det som ligger offentlig av målinger, er utledede tall med metode og dato —
  medianomsetning per symbol i `malinger.md` §1, kategorifordelinger i §4,
  kalltall i §2.

Det betyr at en historikkomskriving ikke er nødvendig. Det finnes ingenting å
fjerne, og ingen commit å skrive om.
*24.09: stemte ikke. Det fantes enkeltverdier å fjerne, og de ligger fortsatt i
historikken. Se «Avvik, funnet og rettet 2026-09-23» rett under.*

**Avvik, funnet og rettet 2026-09-23.** Rå enkeltverdier fra EODHD — kurs eller
volum for en bestemt dag — har likevel stått i repoet:

| Kom inn | Commit | Hva | Hvor |
|---|---|---|---|
| 20.09, kl. 16:00 | `640c5d1` | DNOs sluttkurs 18.09 | `malinger.md` §1, `begrunnelser.md` |
| 21.09 | `5e96149` | Aker BPs volum 18.09, i eksempelet til FR-706 | `prd.md`, PRD-memloggen |
| 23.09 | `80586a6`, `f7f7f8c` | MOWIs volum og sluttkurs 21.09, og én hel rad fra `/api/eod` | `malinger.md` §11, `prd.md` punkt 23, `epics.md`, PRD-memloggen |

**Kontrollen over var riktig om det den så etter, men så ikke etter
enkeltverdier.** Den ble gjort kl. 21:58 20.09 (`499709f`) og lette etter
rålinjer og JSON-blokker. DNO-kursen lå der allerede fra kl. 16:00 samme dag.

Alle verdiene er fjernet eller byttet ut 23.09 med tall vi har regnet ut selv —
prosent og forholdstall — og poenget i hver tekst er beholdt. **De ligger
fortsatt i git-historikken.** Vi force-pusher ikke (regel 7 i `CLAUDE.md`).

**Regelen presisert:** rå enkeltverdier fra EODHD skal ikke stå i repoet. Tall vi
har regnet ut selv — medianer, prosenter, forholdstall — kan stå. EODHD
bekreftet 21.09 at egne utledede tall ikke er deres data («we confirm both», se
over). Søket 23.09 gikk gjennom alle sporede filer etter alle kurs- og
volumverdier i `data/`. Utover de over fant det bare medianer (§1) og oppdiktede
testtall.

**Medianene i §1 står.** Medianen av et oddetall dager er lik én dags verdi, men
den er regnet ut som et sammendrag, kan ikke knyttes til en dato, og EODHD har
bekreftet at egne sammendragstall ikke er deres data.

*Rettet 2026-09-24:* **bare medianomsetningen i §1 står.** Kolonnen «Median
volum» er fjernet fra `malinger.md` §1, og DNOs medianvolum er fjernet fra
teksten under tabellen og fra `begrunnelser.md`. Grunnen: e-posten til EODHD
beskrev det som publiseres som «a table of fifteen tickers with one median
turnover figure each» (`docs/epost-til-eodhd.md`). Volumkolonnen ble ikke nevnt,
så bekreftelsen 21.09 dekker den ikke. Poenget står med ord: DNO omsetter flere
aksjer enn DNB, men langt mindre i kroner. Verdiene ligger fortsatt i
git-historikken.

Mønsteret som gjorde dette mulig, er verdt å notere: `data/` ble gitignorert før
den første målingen ble kjørt. Rådata har aldri vært innom en commit, og da
trengs ingen opprydding. *24.09: gjelder rådatafilene. Enkeltverdier har vært
innom commits, se «Avvik, funnet og rettet 2026-09-23» over.* `.gitignore` er utvidet med mønstre for rådatafiler som
måtte havne utenfor `data/`.

**Begrunnelsen:** sammendragsstatistikk er ikke databasen. At medianomsetningen
for et symbol var 34,7 MNOK over en gitt periode, er et resultat vi har regnet
ut — det gjenskaper ikke kursserien det er regnet på, og det setter ingen i
stand til å omgå kildens egne vilkår. Det samme gjelder at en kategori utgjorde
28,9 % av meldingene i en måleperiode.

**Dette er en forsvarlig posisjon, men den skal stå som et bevisst valg.**
Slik det er nå, følger skillet av at `data/` tilfeldigvis ble gitignorert tidlig
i prosjektet. Det er ikke godt nok som begrunnelse. Regelen er herved skrevet
ned, og den gjelder også for filer vi lager senere: et måleresultat kan
publiseres, et datasett kan det ikke.

Posisjonen er ikke en erstatning for vilkårskontrollen. Den sier hva vi gjør i
mellomtiden, ikke at vilkårene tillater det.

**Oppdatert 2026-09-21.** Vilkårskontrollen er nå gjort, og posisjonen hadde
ordlyd mot seg i tre tekster — «repackaged form» hos EODHD, «distribution
outside the classroom» hos Euronext, og «vesentlige deler» i Åndsverkloven § 43
via NewsWebs egen rettighetserklæring. **EODHD har senere samme dag bekreftet
skriftlig at våre egne sammendragstall ikke er deres Informasjon «in repackaged
form».** Det avklarer EODHD-tallene. De to andre tekstene står, og de gjelder
tallene utledet av NewsWeb. Se «Vurderingen av det offentlige repoet står ikke
lenger uimotsagt» over.

---

## Å følge opp

- [x] ~~**Euronext samlet:** kontrollere bruksvilkårene for NewsWeb-data og for
      finanskalenderen i samme runde~~ — **gjort 2026-09-21.** De deler vilkår;
      begge domenene står navngitt i samme dokument. Se seksjonen «Oslo Børs
      NewsWeb og Euronext: hva vilkårene sier». Svaret er nei, med et
      undervisningsunntak som må avklares
- [x] ~~**Skrive til `copyrightpermissionsEurope@euronext.com`**~~ — **sendt
      2026-09-21.** Programmert henting fra `api3.oslo.oslobors.no`, ett uttrekk
      per døgn for ca. 15 utstedere, lokal kjøring, offentlig repo med utledet
      statistikk, og samme spørsmål for finanskalenderen på
      `live.euronext.com`. **Svar avventes. Egen beslutningsfrist 2026-09-28.**
      *28.09: ingen svar innen fristen, så plan B gjelder.*
      **Purret 2026-09-22** i samme tråd, med et nytt spørsmål om overføring
      til en språkmodell og et smalere alternativ. Brevet er
      arkivert ordrett i `docs/epost-til-euronext.md`. Faglærer er *ikke*
      varslet — besluttet av gruppen, se «Beslutningen gruppen har tatt i
      mellomtiden». *23.09: faglærer er ikke kontaktet direkte; avhengigheten,
      at det ikke hentes, og plan B står i Product Brief.*
- [x] ~~**Lenken til NewsWeb (plan B).**~~ — **avgjort 2026-10-06: ingen lenke.**
      Euronexts vilkår forbyr lenker uten tillatelse, og aksjedetaljen nevner
      NewsWeb uten lenke. Se «Lenker til Euronexts nettsteder (lest 2026-10-06)».
      Teksten som sto: En av oss slår opp adressen til
      selskapssidene og hva Euronexts vilkår sier om lenker, før lenken bygges.
      Sidene leses av et menneske og hentes ikke av programmet. **Eier: Gruppen.**
- [x] **Lenken til selskapenes nettsider.** En av oss slår opp adressen til den
      norske nettsiden for hver av de femten, før lenken bygges. Sidene leses av
      et menneske og hentes ikke av programmet. **Eier: Gruppen.**
      *Lagt til 2026-10-06, Marians beslutning:* lenken går til selskapets
      investorside. Se «Lenker til Euronexts nettsteder (lest 2026-10-06)».
      *Rettet 2026-11-16 (story 9.14):* krysset av. Lenken til investorsiden er bygget i story 10.5, som er done i
      `sprint-status.yaml`, og README-en og `docs/hjelp.md` beskriver den.
- [x] ~~**Beslutning hvis Euronext ikke svarer innen 2026-09-28.**~~ — **avgjort 2026-09-28: plan B.** Se punkt 1 i `prd.md` §8. Vilkårene
      krever tillatelse på forhånd, og vi henter allerede. Beslutningen 23.09:
      det hentes ikke, og 28.09 avgjør om Epic 5B utløses. Skal avgjøres og
      skrives ned, ikke bli stående fordi ingen tok det opp. **Eier: Gruppen.**
      Frist 2026-09-28. *Rettet 2026-09-24: her sto «Alternativene er å stoppe
      hentingen, fortsette bevisst under undervisningsunntaket, eller bygge
      meldingsdelen om». Det strider mot beslutningen 23.09 om at det ikke
      hentes fra NewsWeb før Euronext har svart.*

      *23.09:* «vi henter allerede» stemmer ikke. Siste henting var 21.09 kl.
      17:42, før forbudet var lest, og beslutningen om å fortsette ble aldri
      satt ut i livet. Det hentes ikke fra NewsWeb før Euronext har svart. Det
      som avgjøres 28.09, er om plan B (Epic 5B) utløses.

      **Huskeregel når svaret kommer** — den gjelder uansett om det kommer før
      eller etter fristen: *les hva brevet faktisk spurte om før du avgjør hvor
      langt svaret rekker.* EODHD-svaret 21.09 viste hvorfor. Spørsmål 2 nevnte
      to typer tall i samme setning — medianomsetning fra EODHD-kurser og
      kategorifordelinger fra NewsWeb-meldinger — og «Yes, we confirm both»
      bekreftet to *spørsmål*, ikke alle tallene nevnt i dem. Rekkevidden var
      tvetydig fordi spørsmålet selv blandet to kilder.
      *Rettet 2026-10-06:* spørsmål 2 i e-posten som ble sendt, nevnte bare
      median daglig omsetning, ikke kategorifordelingene fra NewsWeb
      (`epost-til-eodhd.md`, «Slik e-postene ble sendt (ført 2026-10-06 fra Marians innboks)»). De er derfor
      ikke dekket. Konklusjonen står, men grunnen er en annen: de ble ikke
      spurt om. Huskeregelen står.

      Brevet til Euronext har samme form, bare større: det ber om tillatelse
      til fire ting i én forespørsel, med hver sin overskrift i brevet —
      **Retrieval** (ett uttrekk per døgn), **Storage** (lokal lagring av
      metadata og titler), **Display** (demonstrasjonen i undervisning) og
      **Source code** (det offentlige repoet med utledede tall og siterte
      titler). I tillegg spør brevet om samme svar gjelder finanskalenderen på
      `live.euronext.com`. Purringen 22.09 la til en femte del: overføring av
      titler og tekst til en tredjeparts språkmodell. Et ja til de fire første
      er ikke et ja til den.

      Kommer det et kort svar, skal det derfor ikke føres som ja eller nei.
      **Før hvilke av de fem delene som er dekket og hvilke som ikke er det**,
      og om kalenderen er besvart. Et ja til «Retrieval» er ikke automatisk et
      ja til «Storage» — det står allerede i `docs/epost-til-euronext.md`,
      seksjonen «En klausul brevet ikke nevner ved navn», og huskeregelen her
      utvider det til alle fire.
- [x] ~~**Plan B for KI-laget: spørre EODHD eller ikke?**~~ *Avgjort 2026-10-04:*
      vi spør ikke. Grunnen: bare våre egne resultater sendes til modellen, altså fortegn, styrke, retning og antall, og ingen prosenter, forholdstall, kurser eller volumer. `malinger.md` §19 viste at målingene ikke ga bedre tekst. Teksten som sto:
      **Plan B for KI-laget: spørre EODHD eller ikke?** Ingen av svarene 21.09
      dekker at utledede kursverdier sendes til en språkmodell (se «Plan B for
      KI-laget» over). Alternativene er ett spørsmål til EODHD i samme tråd, eller
      å legge det andre svaret til grunn som analogi og skrive ned at det er gjort.
      **Eier: Gruppen.** Frist: før story 5B sender noe til en modell, og uansett
      etter at betingelse 4 er dokumentert
- [ ] **Holder EODHDs klarering når innholdet eies av andre?** *Lagt til
      2026-09-24.* EODHD er et mellomledd, og artiklene er syndikert fra
      `finance.yahoo.com` (se «EODHD er et mellomledd»). Før del 2 av
      relevanseksperimentet sender artikkeltekst til en modell, må gruppen
      avgjøre om EODHDs klarering holder, og skrive ned hvorfor.
      **Eier: Marian.** Frist: før del 2 av relevanseksperimentet
- [ ] Kontrollere Alpha Vantage sine vilkår for ikke-kommersiell bruk
      *Lagt til 2026-11-03 (gruppens svar 02.11 kl. 22:15):* Alpha Vantage brukes ikke i v1,
      og vilkårene er ikke kontrollert. Punkt 9 i §8 i `prd.md` er lukket av det.
- [x] ~~Lese EODHDs fullstendige ToS, ikke bare prissiden~~ — gjort 2026-09-20,
      se seksjonen «EODHD: hva de fullstendige vilkårene sier». Svaret er uklart
- [x] ~~Spørre `support@eodhistoricaldata.com` skriftlig om språkmodellbruk~~ —
      sendt 20.09.2026, **besvart 21.09.2026: ja, med fire betingelser.** Se
      «EODHDs skriftlige svar: ja, med betingelser»
- [x] ~~**De to gjenstående spørsmålene til EODHD ble ikke sendt:** om
      «displaying» rammer en demonstrasjon i undervisning, og om aggregert
      statistikk i et offentlig repo er Informasjonen «in repackaged form»~~ —
      **sendt 2026-09-21 kl. 19:33 og besvart samme kveld: begge bekreftet.**
      Svaret er ført ordrett i «Oppfølgingen samme kveld: begge bekreftet».
      Merk at bekreftelsen gjelder EODHDs egne data; kategorifordelingene
      utledet av NewsWeb ligger fortsatt under Euronexts vilkår
- [x] ~~Verifisere om `/api/news` svarer for `.OL`-tickere på gratisnivå~~ —
      **gjort 2026-09-21. Ja:** HTTP 200 og ti artikler for `DNB.OL`. Testen
      kostet 5 kall, ikke 10. Se `malinger.md` §7.2
- [x] ~~Rette kalltallet for nyhets-API-et der det er ført videre: `prd.md` og
      `begrunnelser.md` anslår ~80 kall for relevanseksperimentets åtte
      selskaper, bygget på det doble tallet. Med 5 per ticker blir det ~40.
      Målingen dekker bare én ticker; 5 per ticker for flere er utledet av
      EODHDs eget eksempel, ikke målt. Koster ingen kall å rette~~ — **gjort.
      `prd.md` og `begrunnelser.md` ble rettet 24.09, og 25.09 ble ~40 målt:
      åtte forespørsler med én ticker hver kostet 40 kall
      (`relevanseksperiment.md` §6). Flere tickere i én forespørsel er ikke
      målt; kontrollen med to tickere ble byttet ut (`bb54553`).** *Rettet
      2026-09-25*
- [x] ~~**Dokumentere at modelltjenesten ikke trener på innholdet.**~~ — **gjort
      2026-10-04.** Se «Betingelse 4 og KI-tjenestene (2026-10-04)». Det som ikke er
      avklart, ChatGPT-abonnementet, har eget punkt under. Teksten som sto:
      **Dokumentere at modelltjenesten ikke trener på innholdet.** Betingelse 4
      i EODHDs godkjenning av 21.09, og godkjenningen er ikke oppfylt før den er
      ført. To steg: (a) velge modelltjeneste — ingen er navngitt i noe dokument
      i dag; (b) slå opp tjenestens faktiske vilkår, sitere setningen ordrett og
      føre lenke og dato her. Koster ingen API-kall. **Eier: Gruppen.**
      Frist: før første KI-kall kjøres
- [ ] **Brukes innholdet til trening når appen bruker et ChatGPT-abonnement?**
      *Lagt til 2026-10-04.* Sidene om «Sign in with ChatGPT» som er lest, sier det
      ikke. **Eier: Gruppen.** Frist: før ChatGPT-innloggingen bygges
- [ ] Vurdere vilkårene på nytt dersom applikasjonen skal publiseres
- [ ] **Kontrollere at skillet over holder mot NewsWebs faktiske vilkår.**
      EODHD-halvdelen er lukket 2026-09-21: leverandøren har skriftlig bekreftet
      at våre sammendragstall ikke er deres Informasjon «in repackaged form».
      For NewsWeb er posisjonen fortsatt vår egen vurdering, med «distribution
      outside the classroom» og «vesentlige deler» mot seg. Henger sammen med
      Euronext-svaret. **Eier: Gruppen.** Frist 2026-09-28
