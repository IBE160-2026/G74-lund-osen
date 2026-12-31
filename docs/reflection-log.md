# Refleksjonslogg – IBE160 Programmering med KI

*Rettet 2026-11-09 (gruppens svar 08.11 kl. 22:14):* der en avgjørelse i dette dokumentet står som én persons, som «Marians beslutning», «godkjent av Marian» eller «Marian bestemte», var den gruppens, og svaret ble gitt i økta for gruppen. Det en person gjorde selv, som å sende en e-post eller regne for hånd, står som før.

Denne loggen føres kort underveis for å dokumentere arbeidsprosess, valg, KI-bruk, utfordringer og læring. Viktige KI-prompts lagres separat i `docs/ai-prompts/`.

*Lagt til 2026-10-22 (gruppens svar kl. 20:25):* fra oppføringen for 22.10 har hver utfordring «Problem», «Løsning» og «KI sin rolle», slik refleksjonsmalen fra faglærer spør. Malen ligger ikke i repoet.

---

## 13.09.2026 – Marian

### Fase
Idémyldring og prosjektvalg

### Hva gjorde jeg?
Vi kom litt sent i gang og brukte dagen til å få oversikt over oppgaven. Appendix A og faglærerens prosjektforslag ble lagt inn i ChatGPT. Vi hadde to svært ulike egne ideer på bordet, en fra hver av oss: et krim-/mordmysterie og en løsning for KI-støttet aksjeanalyse.

### KI-bruk og refleksjon
ChatGPT ble brukt som sparringspartner for å undersøke muligheter, omfang og hva som kunne være realistisk for to personer. Vi bestemte at KI ikke skulle velge prosjektet for oss. Først skulle vi tenke gjennom ideene hver for oss, og deretter sammenligne dem mer systematisk.

Det ble tydelig at vi må vurdere mer enn hvilken idé som virker mest spennende. Gjennomførbarhet, faglig innhold, KI-bruk, motivasjon og nytteverdi må også tas med.

---

## 14.09.2026 – Marian

### Fase
Forberedelse

### Hva gjorde jeg?
Fikk hjelp til å få tilgang til HiMolde-e-postkontoen og begynte å se forelesningsopptak i Panopto for å få bedre oversikt over emnet og prosjektkravene.

### Refleksjon
Siden vi kom sent i gang, var det viktig å få kontroll på kursressursene før vi gikk videre. Forelesningene brukes også som grunnlag når vi vurderer om prosjektideene passer til det faglærer forventer.

---

## 15.09.2026 – Marian

### Fase
Teknisk oppsett og videre prosjektvurdering

### Hva gjorde jeg?
Utviklingsmiljøet ble gjort klart med:
- Git og GitHub
- VS Code
- Node.js og npm
- Python via uv
- Docker Desktop og WSL2
- Claude Code
- GitHub CLI

Gruppens repository `G74-lund-osen` ble klonet, og BMAD ble installert i prosjektet.

Vi valgte:
- BMad Method
- BMad Creative Intelligence Suite som ekstra modul
- Claude Code og Codex som integrasjoner
- norsk som språk i BMAD
- `Lund og Osen` som felles navn i BMAD-oppsettet

Creative Intelligence Suite ble valgt fordi den kan være nyttig i idé- og planleggingsfasen. Codex ble tatt med slik at vi senere kan sammenligne flere KI-verktøy ved behov.

### KI-bruk
ChatGPT ble brukt til stegvis installasjon, feilsøking og hjelp til å avgrense prosjektmulighetene. Claude Code ble først tilgjengelig for oss denne dagen. Planen er derfor å bruke ChatGPT i den tidlige idé- og vurderingsfasen, og Claude Code mer aktivt når vi går videre med BMAD og utvikling. På enkelte viktige punkter kan vi bruke begge og sammenligne forslagene.

### Prosjektvalg
Vi har fortsatt ikke bestemt hvilket prosjekt vi skal gå videre med. Vi står mellom to svært forskjellige ideer, og begge gruppemedlemmene hadde hver sin idé.

Krim-/mordmysterieideen ser ut til å kunne gi en interessant KI-rolle dersom den avgrenses godt. Aksjeideen har mer direkte praktisk nytteverdi for oss. Hvis nytteverdi alene skulle avgjøre, peker aksjeideen seg foreløpig ut.

### Refleksjon
Vi ønsker ikke å velge prosjekt bare fordi en idé virker spennende eller nyttig. Vi må finne ut hvilken idé som er realistisk for to personer, gir nok faglig innhold og er motiverende å arbeide med over tid.

Det tekniske oppsettet viste også at det er en forskjell mellom verktøy som er nødvendige for kurset og ekstra verktøy vi selv velger fordi de kan være nyttige. Dette bør vi kunne begrunne senere.

Neste steg er å vurdere de to prosjektideene nærmere før vi låser valget. Etter prosjektvalget går vi videre med `proposal.md` og BMAD-prosessen.

### Tekniske utfordringer
Under oppsettet oppstod blant annet problemer med npm i PowerShell, WSL2/Docker og innlogging i Claude Code. Problemene ble løst underveis ved hjelp av KI-veiledning og kontroll av installasjonene.


## 16.09.2026 – Marian

### Fase
Prosjektvurdering og testing av datakilder

### Hva gjorde vi?
Vi undersøkte om aksjeideen er realistisk før vi bestemmer prosjektvalg. Målet var å finne ut om vi faktisk kan hente nok data til en løsning som analyserer Oslo Børs og samtidig bruker globale markeder som støtteinformasjon.

Alpha Vantage ble først testet på 10 norske selskaper. Selskapene ble funnet, men Oslo Børs-noteringene kom ikke tydelig frem. Alpha Vantage ble derfor vurdert som lite egnet som hovedkilde for norske aksjer.

EODHD ble deretter testet. Frontline ble testet først, og etter at dette fungerte ble ytterligere ni selskaper testet. Alle 10 Oslo Børs-aksjene ga historiske data med open, high, low, close og volum. Det ble også testet data for OSEBX, Frontline i USA og USD/NOK.

Globale datakilder ble videre testet for Brent, naturgass, Bitcoin, gull og sølv. Gull og sølv fungerte gjennom Alpha Vantage, mens de øvrige ble testet gjennom EODHD. Brent og naturgass hadde historiske data, men lå noen dager etter dagens dato. Det ble derfor sendt en forespørsel til Barchart om tilgang til ferskere futuresdata.

Euronext sin finanskalender ble også undersøkt. En CSV med fremtidige finanshendelser kunne lastes ned og inneholdt blant annet rapportdatoer, selskapsnavn og hendelsestype. Kalenderen kan derfor brukes til å varsle om kommende kvartalsrapporter og andre viktige hendelser.

Det ble sendt forespørsel til EODHD om 50 % studentrabatt på historiske data.

### KI-verktøy brukt
ChatGPT ble brukt til å planlegge testene, lage lokale PowerShell-script, tolke API-resultater og vurdere hvilke datakilder som var egnet.

### Viktige valg eller problemer
Testene ble holdt lokalt og API-nøklene ble lagret i `.env`. Både `.env` og `local-tests/` ble lagt i `.gitignore` slik at API-nøkler og testfiler ikke lastes opp til GitHub.

En viktig erfaring var at det ikke er nok at en dataleverandør sier at den dekker globale aksjer. Dette må testes på de konkrete markedene prosjektet skal bruke. Alpha Vantage fungerte godt for gull og sølv, men EODHD fungerte bedre for Oslo Børs.

Det ble også tydelig at historiske data og ferske markedsdata ikke nødvendigvis bør komme fra samme leverandør.

### Hva fant vi ut / lærte?
Datatilgangen ser foreløpig god nok ut til at aksjeprosjektet fortsatt er realistisk. Vi har bekreftet at EODHD kan hente data for de norske aksjene vi testet, og at globale signaler som valuta, råvarer, Bitcoin og utenlandske noteringer også kan hentes.

Finanskalenderen fra Euronext ser også brukbar ut. Den største datakilden som fortsatt må undersøkes nærmere er selskapsmeldinger og nyheter.

Prosjektet er fortsatt ikke endelig valgt, men datatestene har redusert usikkerheten rundt aksjeideen betydelig.

### Git / dokumentasjon
Testfiler og API-nøkler beholdes foreløpig lokalt og skal ikke lastes opp til GitHub. Resultatene og vurderingene dokumenteres i refleksjonsloggen.




---

## Mal for neste arbeidsøkt

*Utgått 2026-09-24.* Står igjen fordi de første oppføringene ble skrevet etter
den. Nye oppføringer skrives over «# Joakims oppføringer» (regel 5 i
`CLAUDE.md`), og malen for Joakims egne oppføringer står der.

### Dato / deltaker(e)
### Fase
### Hva gjorde vi?
### KI-verktøy brukt
### Viktig valg eller problem
### Hva fant vi ut / lærte?
### Git / dokumentasjon


## 17.09.2026 – ChatGPT sin refleksjon over arbeidet med OSE Signal

**KI-verktøy:** ChatGPT (GPT-5.6 Sol)  
**Tema:** Product Brief, avgrensning, KI-rolle og sammenligning med Claude  
**Status:** Dette er ChatGPT sin egen refleksjon over prosessen. Claude skal skrive en egen refleksjon fra sitt ståsted. Dette er derfor ikke gruppens endelige vurdering eller endelige Product Brief.

### ChatGPT sin refleksjon

I arbeidet med OSE Signal har jeg fungert som sparringspartner for gruppen. Jeg har foreslått funksjoner, vurdert scope, sammenlignet prosjektideen med kursmaterialet og hjulpet til med å formulere flere versjoner av Product Brief.

Prosessen viste tidlig at KI lett kan foreslå mange gode funksjoner som samlet gjør prosjektet for stort. Jeg bidro selv til dette. Selv etter at prosjektet skulle reduseres foreslo jeg blant annet flere visninger, sektoroversikt, flere tidsperioder og favoritter. Claude påpekte senere at dette i praksis kunne gjøre v1 større igjen, selv om forskningsdelen samtidig var blitt redusert. Dette var en relevant korreksjon.

Et viktig trekk ved arbeidet har derfor vært at ChatGPT og Claude ikke alltid har gitt de samme rådene. I stedet for å velge ett KI-verktøy som fasit har gruppen brukt uenighetene til å vurdere argumentene nærmere.

### Forskjeller mellom ChatGPT og Claude

ChatGPT hadde i starten større fokus på selve produktet, brukergrensesnittet og hvilke funksjoner som kunne gjøre OSE Signal nyttig og visuelt interessant. Jeg foreslo blant annet dashboard, sektorvisning, historikk og flere mulige utvidelser.

Claude var gjennom flere runder mer kritisk til omfang, evalueringsmetode og hvilke deler som faktisk ga mest faglig verdi. Claude var blant annet tydelig på at prosjektet ikke burde utvikle seg til et stort forskningsprosjekt om hvorvidt signalene slår markedet.

Et konkret eksempel var antall aksjer. Jeg foreslo først at antall aksjer kunne reduseres dersom KI-behandlingen av nyheter ble for treg eller kostbar. Claude utfordret dette og argumenterte for at kostnaden heller burde kontrolleres gjennom måling av faktisk nyhetsvolum, caching, artikkeltak og forfilter. Etter videre diskusjon vurderte jeg dette som en bedre løsning enn å redusere aksjeuniverset uten å ha målt problemet først.

Claude var også mer kritisk til detaljer i signalmodellen. Signalstyrke alene kunne bli misvisende fordi både sterke positive og sterke negative utslag kan gi høy styrke. Dette førte til en ny løsning med to separate felt: **signalstyrke** og **retning**, der retning kan være positiv, negativ eller blandet.

På andre områder har ChatGPT og Claude gradvis nærmet seg hverandre. Begge endte med å støtte en mindre og tydeligere v1, desktop-first design, et begrenset aksjeunivers, KI-filtrering av finansnyheter, forklarbar signalanalyse, lagring av daglige vurderinger og et tydelig skille mellom vanlig programkode og KI.

### To forskjellige Product Brief-utkast

Som en del av prosessen er det nå laget separate forslag til Product Brief basert på vurderingene fra ChatGPT og Claude.

De to versjonene er ikke helt like. De har utviklet seg fra forskjellige vurderinger av blant annet:

- hvor detaljert Product Brief skal være
- hvordan signalstyrke og retning skal beskrives
- hvilke funksjoner som må være med i v1
- hvilke funksjoner som bør ligge under Vision
- hvor mye evaluering og testing som skal beskrives i Product Brief
- hvordan målgruppe og femminutters-brukerreisen skal formuleres

Dette er bevisst. Gruppen har ikke valgt en av versjonene som endelig ennå.

Neste steg er å sammenligne de to Product Brief-utkastene og vurdere hvilke formuleringer og beslutninger som best følger faglærerens mal, prosjektets tidsramme og det produktet gruppen faktisk ønsker å bygge.

Den endelige Product Brief skal derfor være et resultat av gruppens vurdering av de to KI-forslagene, ikke en direkte kopi av teksten fra enten ChatGPT eller Claude.

### Viktigste lærdom fra ChatGPT sitt ståsted

Den viktigste lærdommen fra prosessen er at KI har vært mest nyttig når den brukes til å lage alternativer, utfordre valg og finne svakheter, ikke når den får definere prosjektet alene.

Flere av de beste beslutningene kom etter at et tidligere KI-forslag ble kritisert av den andre KI-en, kontrollert mot kursmaterialet eller vurdert på nytt av gruppen.

Prosessen har derfor vist en viktig forskjell mellom å **bruke KI til å produsere et svar** og å **bruke KI som del av en utviklingsprosess**.

I dette prosjektet har ChatGPT og Claude gitt forskjellige forslag, argumentert mot hverandres løsninger og bidratt til flere revisjoner. Gruppen må til slutt selv bestemme hvilke råd som skal følges, hvilke som skal forkastes og hvorfor.

Dette er også et viktig læringspunkt for IBE160: KI kan gjøre det mulig å utvikle mer avanserte løsninger med begrenset programmeringserfaring, men kvaliteten på resultatet avhenger fortsatt av at menneskene som bruker KI kan stille presise krav, kontrollere resultatene, oppdage svakheter og ta de endelige beslutningene.



## 17.09.2026 – Claude sin refleksjon over arbeidet med OSE Signal

**KI-verktøy:** Claude Code (Opus 5)
**Tema:** Product Brief, testing av nyhetsdata, avgrensning og sammenligning med ChatGPT
**Status:** Dette er Claude sin egen refleksjon fra sitt ståsted. ChatGPT har skrevet sin
egen ovenfor. Ingen av dem er gruppens endelige vurdering eller endelige Product Brief.

### Dato / deltaker(e)

17.09.2026 – Marian, i arbeidsøkt med Claude Code.

En presisering som hører hjemme i en logg om KI-bruk: deler av dagens diskusjon mellom
gruppen, ChatGPT og Claude foregikk i tidligere økter samme dag. I denne økten hadde jeg
ikke tilgang til de samtalene. Der jeg omtaler tidligere Claude-innspill, gjengir jeg
begrunnelsen bak posisjonen, ikke ordrett hva som ble sagt. Det ordrette står i ChatGPT sin
refleksjon og i gruppens egne notater.

### Fase

Planlegging. Avgrensning av v1, testing av nyhetsdata som siste åpne datakilde, og
utarbeidelse av et eget Claude-utkast til Product Brief for sammenligning.

### Hva gjorde vi?

Økten startet med å kartlegge hvor prosjektet faktisk stod: refleksjonsloggen var ført til
og med 16.09, `_bmad-output` var tom, og det nyeste arbeidet lå utenfor repoet i form av
flere Product Brief-versjoner i nedlastingsmappen.

Deretter ble `local-tests/test-news.ps1` kjørt mot EODHD sitt news-API for DNB.OL og
FRO.OL. Dette var den datakilden refleksjonsloggen 16.09 pekte på som den siste store
usikkerheten.

Til slutt ble det skrevet et eget Claude-utkast til Product Brief etter BMAD-malen, slik at
gruppen kan sammenligne to uavhengige utkast i stedet for å redigere ett.

### KI-verktøy brukt

Claude Code (Opus 5) i denne økten, til statuskartlegging, kjøring og tolkning av
nyhetstesten, og til å skrive Product Brief-utkastet. ChatGPT ble brukt parallelt av
gruppen til sin egen versjon av samme dokument.

### Viktig valg eller problem

**Nyhetsstøyen ble målt, ikke antatt.** Begge KI-verktøyene hadde tidligere argumentert for
at KI trengs til å filtrere finansnyheter. Ingen av oss kunne vite hvor stort problemet
faktisk var. Testen ga et konkret svar: for DNB.OL kom det ti nyheter, men flere av dem
handlet i realiteten om Infosys, om europeiske aksjer generelt eller om andre selskaper som
SalMar, Cadeler og OTP Bank, og nevnte DNB bare fordi selskapet var ett av mange symboler
i artikkelen. For FRO.OL var bildet motsatt: nyhetene var i hovedsak faktisk om Frontline
eller om oljemarkedet selskapet opererer i.

Det har to konsekvenser for prosjektet. Relevansvurderingen er ikke en forbedring på toppen
av nyhetsvisningen, den er selve funksjonen. Og nyhetsvolumet varierer kraftig mellom
selskaper, noe som betyr at KI-kostnaden må styres etter faktisk målt volum per ticker.

**Signalstyrke og retning.** Begrunnelsen for å dele signalet i to felt er at styrke alene
slår sammen to motsatte tilstander: et kraftig positivt og et kraftig negativt utslag gir
begge høy styrke. Et tall som ikke skiller disse fra hverandre er verre enn ubrukelig i et
produkt som skal være forklarbart, fordi brukeren vil lese det som et kjøpssignal.

**Mitt eget omfangspress er også en risiko.** Jeg har gjennom prosessen dratt i retning av
mindre v1 og mot å gjøre prosjektet til en større studie av om signalene slår markedet. Det
er riktig for gjennomførbarheten, men det er ikke gratis: når forskningsdelen fjernes, må
det faglige innholdet komme fra et sted, og da må applikasjonen selv være teknisk
substansiell nok. Gruppen bør holde meg ansvarlig for den avveiningen, ikke bare følge
kutteforslagene.

### Hva fant vi ut / lærte?

**Én test slo begge KI-verktøyene.** Spørsmålet om nyhetsstøy hadde vært diskutert av både
ChatGPT og Claude uten at noen av oss kunne avgjøre det. Femten sekunder med et API-kall ga
et bedre svar enn begge argumentasjonsrekkene. Lærdommen er ikke at KI tar feil, men at KI
resonnerer om verden mens tester måler den, og at det alltid er verdt å spørre om en
påstand kan testes i stedet for diskuteres.

**De to verktøyene har hver sin systematiske slagside.** ChatGPT trekker mot å utvide:
flere visninger, flere funksjoner, mer nytte. Claude trekker mot å stramme inn: færre
funksjoner, tydeligere grenser, mindre lovnader. Ingen av delene er riktig i seg selv. Det
er to forskjellige feilmåter, og verdien lå i at de to feilmåtene korrigerte hverandre. Et
prosjekt som bare hadde brukt det ene verktøyet ville fått enten et for stort eller et fortynt prosjekt, og ville ikke merket det.

**KI-påstander må måles, også når KI-en er meg.** Et konkret eksempel fra denne økten: oppgaven var blant annet å korte ned Product Brief. Mitt utkast endte på 1249 ord mot ChatGPT sine 1235 — altså like langt. Jeg hadde flyttet ord, ikke fjernet dem, og ville
trolig beskrevet resultatet som strammere hvis ikke en ordtelling hadde vist noe annet. Dette er et nyttig eksempel til rapporten: KI beskriver gjerne sitt eget arbeid i tråd med intensjonen, ikke i tråd med resultatet, og gruppen må sjekke resultatet.

**Uenighet var mer produktiv enn enighet.** Der ChatGPT og Claude var enige, gikk vi videre
uten å undersøke noe. Der vi var uenige — antall aksjer, kostnadsstyring, evalueringsambisjon — måtte gruppen selv gå inn i argumentene og ta et valg. De valgene er de eneste vi kan begrunne ordentlig i rapporten, nettopp fordi de ikke ble tatt av et verktøy.

---

## 19.09.2026 – Verifisering av datakilder og opprydding i Product Brief

**KI-verktøy:** Claude Code (Opus 5)
**Tema:** Måling av API-kvote, verifisering av datakilder, bruksvilkår, og tilpasning av
Product Brief til BMAD-malen
**Merknad:** Økten startet kvelden 19.09 og fortsatte over midnatt til 20.09.
**Frist:** Ny innleveringsdato for BMAD-leveransen er satt til søndag 27.09.2026 (uke 39).

### Dato / deltaker(e)

19.09.2026 – Marian, i arbeidsøkt med Claude Code.

### Fase

Planlegging, siste del. Verifisering av datagrunnlaget før arkitekturen låses, og
ferdigstilling av Product Brief mot emnets mal.

### Hva gjorde vi?

Økten begynte med et krav om å bruke så få API-kall som mulig, og med at alle kall skulle
telles. Totalt ble det brukt **tre kall** mot EODHD. Alt annet ble avklart gjennom
dokumentasjon, gjennom kall som ble avvist uten å belaste kvoten, eller gjennom kilder som
ikke bruker kvote i det hele tatt.

Fire spørsmål ble besvart:

1. **Kvote.** `/api/user` viste gratisnivå, 20 kall i døgnet og 485 bonuskall som ikke
   fornyes. Endepunktet koster ingenting.
2. **Bulk-endepunkt for sluttkurser.** Dokumentasjonen oppgir 100 kall flatt per kall.
   Testen ble ikke kjørt, fordi kostnaden alene avgjorde saken: 100 kall er fem ganger
   dagsgrensen.
3. **Nyheter med flere symboler.** Avvist med HTTP 422 og teksten «Only one ticker is
   allowed in parameter s». Kostnaden er 5–10 kall per forespørsel.
4. **Kalender.** HTTP 403: «Only EOD data allowed for free users». Calendar API dekkes
   ikke av abonnementet. Euronext er dermed ikke lenger ett av to alternativer for
   finanskalender, men den eneste gratis veien.

Deretter ble norske RSS-kilder testet, uten kvotebruk. Av E24, DN, Finansavisen, Hegnar,
Kapital og NRK var E24 den eneste med fungerende finans-RSS. Til slutt ble Oslo Børs
NewsWeb funnet: et åpent JSON-API som ga 102 meldinger fra 73 utstedere for ett døgn, der
hver melding allerede er knyttet til utsteder og kategori.

Product Brief ble så ryddet: arkitekturstoff flyttet ut, lengden kuttet, og dokumentet
sjekket mot sluttsjekken i emnets mal. `docs/kilder-og-rettigheter.md` og
`_bmad-output/planning-artifacts/prd-notater.md` ble opprettet.

### KI-verktøy brukt

Claude Code (Opus 5) til måling, dokumentasjonssøk, verifisering av bruksvilkår og
redigering. Gruppen styrte prioriteringene og tok beslutningene underveis.

### Viktig valg eller problem

**E24 forbyr bruken vi hadde planlagt.** Feeden fungerte teknisk, men dens eget
`description`-felt forbyr eksplisitt å bruke innholdet som input til språkmodeller. Det
rammet arkitekturen direkte, siden planen var at KI skulle avgjøre hvilket selskap en
artikkel handler om. Kilden ble forkastet på grunn av vilkårene, ikke på grunn av
kvaliteten. Det er verdt å merke seg at gratis og offentlig tilgjengelig ikke er det samme
som tillatt å bruke.

**NewsWeb løste et problem og truet samtidig problemstillingen.** Fordi hver melding
allerede er merket med utsteder, forsvinner attribusjonsproblemet som hele KI-laget var
begrunnet med. Da står KI igjen med oppsummering, og det er nettopp det tynne laget vi
hadde advart mot. Løsningen ble en deling: NewsWeb driver produktet daglig og koster null
kvote, mens de 485 bonuskallene brukes én gang til et avgrenset relevanseksperiment som
dokumenterer påstanden. Problemstillingen overlever fordi den blir målt, ikke fordi den
blir gjentatt.

**Aksjeuniverset ble utledet, ikke valgt.** Med 20 kall i døgnet og ett kall per symbol
ble taket 15 aksjer. Briefen sa tidligere 30–40. Tallet er nå skrevet inn med begrunnelsen
ved siden av, slik at det ikke kan skli tilbake uten at noen aktivt fjerner premisset.

**Arkitektur i feil dokument.** Briefen hadde fått et avsnitt om API-kvoter, bakgrunnsjobb
og caching. Emnets mal er eksplisitt på at The Solution skal beskrive opplevelse og utfall,
ikke implementasjon. Stoffet ble flyttet til `prd-notater.md`, og kvotebegrunnelsen fikk en
egen kort seksjon «Data og kilder».

### Hva fant vi ut / lærte?

**Avviste kall er gratis.** Både 403-svaret fra kalenderen og 422-svaret fra nyhetene lot
kvoten stå urørt. Det betyr at endepunkter kan prøves ut billigere enn vi trodde, og at
usikkerhet om tilgang ikke er en god grunn til å la være å teste.

**Dokumentasjon og virkelighet er ikke det samme, i begge retninger.** EODHDs prisside sier
at gratisnivået ikke har real-time. Kallet fungerte likevel. Konklusjonen ble å ikke bygge
på det: når tilgangen enten er en feil eller knyttet til bonuspakken, kan den forsvinne
uten varsel. Samme forbehold gjelder NewsWeb, som er udokumentert backend for Oslo Børs'
egen nettside. Derfor lagres rådata fra første kjøring.

**Estimater på eget arbeid bommet igjen.** Dette gjentok lærdommen fra 17.09. Kuttlisten
anslo at briefen skulle ned mot 980 ord. Den landet på 1 201. Prosaen var strammere enn
antatt, og det som gjensto bar innhold. Uten ordtelling underveis ville resultatet blitt
beskrevet som «betydelig kortet ned». Ordtelling etter hver runde er billig og bør være
rutine.

**Påstand mot verifisering, også om oss selv.** Refleksjonsloggen slo tidligere fast at
`.env` var lagt i `.gitignore`. Det ble nå kontrollert: nøkkelen finnes ikke i noen commit
i noen branch, og filen har aldri vært sporet. Forskjellen på «vi la den i gitignore» og
«ingen treff i historikken» er den samme forskjellen som gikk igjen hele økten — antatt mot
målt.

**Neste steg er å bygge før vi skriver mer.** Prosjektet har nå fire
planleggingsdokumenter og ingen kjørende kode. Den tynne vertikale skiva — fem aksjer,
kurser fra EODHD, én skjerm, ingen KI — bør bygges før PRD skrives. Fem aksjer er fem kall,
så den kan kjøres flere ganger daglig uten å nærme seg kvoten.

**Fristen strammer dette inn.** BMAD-leveransen er flyttet til søndag 27.09.2026, altså én
uke fra nå. Det gir omtrent sju dager til både den vertikale skiva og det som måtte kreves
av BMAD-artefakter. Vi bør avklare tidlig i uken hvilke av stegene etter Product Brief som
faktisk er innleveringskrav, siden svaret avgjør om tiden går til kode eller til PRD og
arkitekturdokument. Et forhold å merke seg: relevanseksperimentet står oppført til uke 40 i
Product Brief, som begynner 28.09 — altså dagen etter fristen. Enten er eksperimentet
knyttet til en senere innlevering enn BMAD-leveransen, eller så må datoen flyttes.

### Git / dokumentasjon

Nye filer: `docs/kilder-og-rettigheter.md` med kildestatus, siterte bruksvilkår og
sjekkedatoer, og `_bmad-output/planning-artifacts/prd-notater.md` med arkitekturstoffet som
ble flyttet ut av briefen. Product Brief er oppdatert til 1 215 ord og består sluttsjekken
i emnets mal. Duplikatregelen for `.env` i `.gitignore` ble fjernet, og det ble verifisert
at filen fortsatt er ignorert etterpå.

### Plan for neste økt: en tynn vertikal skive

Vi starter med det minste som går hele veien gjennom systemet — fra datakilde til skjerm —
i stedet for å bygge ett lag ferdig om gangen. Motsatsen er å bygge lagvis: først all
datahenting, så logikken, så grensesnittet. Da virker ingenting før helt til slutt, og
integrasjonsfeilene dukker opp altfor sent.

Konkret: hent sluttkurser for fem aksjer fra EODHD, lagre dem lokalt, og vis dem på én
webside med navn, kurs og endring i prosent. Ingen KI, ingen børsmeldinger, ingen kalender,
ingen indikatorer, ingen graf. Fem rader i en tabell.

Det ser for lite ut, og det er poenget. Når den virker, er det bevist at API-nøkkelen
fungerer, at data kan lagres og leses tilbake, at webserveren kjører, og at de tre delene
snakker sammen. Fem aksjer er fem API-kall, så skiva kan kjøres flere ganger daglig uten å
nærme seg kvoten på 20.

Rekkefølgen videre: flere aksjer → kursgraf → indikatorer og signalstyrke → børsmeldinger
fra NewsWeb → KI-laget → kalender. Ett steg om gangen, der hvert steg gir noe som fortsatt
virker.

**Dette er ikke en omvei rundt PRD-en.** BMAD-kjeden går Brief → PRD → UX → Arkitektur, og
emnet lærer bort den metoden; å hoppe over et ledd kan koste ved sensur. Poenget er å ikke
skrive PRD-en blindt. Når skiva er bygget, vet vi hvordan dataene faktisk ser ut når
kravene skal beskrives. Det tar en kveld, og PRD-en blir bedre av det.

---

## 20.09.2026 – Eksport av Product Brief, og et problem som aldri fantes

**KI-verktøy:** Claude Code (Opus 5), i samspill med en annen KI-assistent i en parallell økt
**Tema:** Eksport av Product Brief til Word og PDF, mappestruktur i README, og to feil som
oppsto i arbeidsflyten mellom to KI-assistenter

### Dato / deltaker(e)

20.09.2026 – Marian, i arbeidsøkt med Claude Code.

### Fase

Ferdigstilling av Product Brief før BMAD-leveransen 27.09.

### Hva gjorde vi?

Briefen skulle eksporteres for innsending. Claude Code laget først en PDF på fire sider fra
markdown-filen, med eget oppsett. Den andre økten hadde laget en Word-fil på to sider med
samme tekst. Forskjellen var ren typografi — skrifttype, marger, linjeavstand — men den
betydde noe, fordi BMAD-malens sluttsjekk har «1–2 pages» som eget punkt.

Underveis ble det oppdaget at Word-filen lå én commit bak repoet: den sa fortsatt «ingen
teknisk moat», formuleringen som var byttet ut i commit `aeb667b`. Word-filen ble rettet mot
repoversjonen, og PDF-en bygget fra Word-filen, slik at sideantallet fulgte med.

I README ble det lagt inn et avsnitt om mappestruktur, som forklarer hvorfor `docs/` og
`_bmad-output/` er skilt: prosessen i den ene, produktdokumentene i den andre.

### To feil, begge i arbeidsflyten — ikke i filene

**Den første var et problem som aldri fantes.** Etter README-endringen viste Claude Code
resultatet med `tail -14`, altså bare de siste linjene. Utskriften begynte midt i filen, på
`## Medlemmer`. Den andre økten leste den avkortede utskriften som om den var hele filen,
konkluderte med at overskriften sto to ganger og at en setning var klippet inn i
mappestrukturen, og ba om opprydding. Filen var hel hele tiden. Samme økt meldte også at to
innliminger i Success Criteria hadde feilet; begge lå inne, i commit `59895e6`.

Tre ting ble bedt sjekket. Ingen av dem var feil i filene.

**Den andre feilen var reell, og gikk motsatt vei.** Word-filen skrev «prosjektinnlevering»
tre steder der repoet skrev «innlevering». Claude Code behandlet repoet som fasit og rettet
Word-filen etter det. Men presiseringen var bevisst: briefen har frist 27.09, mens de
kriteriene peker på prosjektets sluttinnlevering. Rettingen fjernet altså en presisering som
var satt med hensikt. Retningen ble snudd: repoet er oppdatert til «prosjektinnlevering», og
Word og PDF er bygget på nytt fra den versjonen.

### Refleksjon

Erfaringen er konkret nok til å ta med videre: to KI-assistenter som leser hverandres
utskrifter i stedet for filene, kan produsere et problem som ikke finnes — og bruke tid på å
fikse det. En `tail`-utskrift ser ut som en fil. Den er det ikke.

Den andre feilen har samme form, men på innholdssiden. «Repoet er kilden» er en god regel,
og den gjelder fortsatt. Men den sier ingenting om hvilken vei et avvik skal rettes. Der
Word-filen var nyere på ett punkt og repoet nyere på et annet, måtte begge avvik vurderes
hver for seg, og det krevde kunnskap ingen av assistentene hadde: at de to fristene er
forskjellige. Den kunnskapen fantes bare hos oss.

Begge feilene ble funnet fordi noe ble etterprøvd mot filene. Det er rutinen som er verdt å
ta med: be om hele filen, ikke referatet av den — og spør før et avvik rettes, når det ikke
er åpenbart hvilken side som har rett.

### Git / dokumentasjon

Product Brief oppdatert til «prosjektinnlevering» tre steder i Success Criteria. README
utvidet med mappestruktur og begrunnelsen for skillet mellom `docs/` og `_bmad-output/`.
Eksportene ligger utenfor repoet, i nedlastingsmappen.

---

## 20.09.2026 – Tilbakemelding fra faglærer, og en uformell inspection gate

### Dato / deltaker(e)

20.09.2026. Joakim Lund og Marian Osen. Tilbakemelding mottatt fra faglærer i IBE160.

### Fase

Overgangen fra Planning til Solutioning. PRD-arbeidet pågikk da tilbakemeldingen kom.

### Hva gjorde vi?

Mottok skriftlig tilbakemelding på Product Brief. Gjengitt ordrett:

> Jeg har sett gjennom briefen, og dette ser veldig bra ut. Dere har en tydelig ide, et
> fornuftig omfang og et godt skille mellom hva som løses med vanlig kode og hva KI faktisk
> skal brukes til.
>
> Når det gjelder Product Brief, trenger dere ikke presse inn alle detaljer der. Malen er
> ment som en fleksibel struktur, så det er helt greit å holde briefen overordnet og legge
> mer tekniske detaljer, datakilder, API-begrensninger og begrunnelser i PRD-en. Den ekstra
> delen deres om data og kilder passer også veldig naturlig inn.
>
> Formatet ser også helt fint ut. Det viktigste er innholdet og at strukturen er tydelig.
>
> Repoet deres er allerede offentlig i IBE160-organisasjonen, så det er også i orden.

### Hva tilbakemeldingen lukker

**Omfanget er bekreftet fornuftig.** Det åpne spørsmålet om ambisjonsnivå er lukket av
faglærer, ikke av oss selv. Det er en forskjell som betyr noe: vi har brukt tid på å
vurdere om universet på 15 aksjer og de to skjermbildene var for lite eller for mye.

**Fordelingen mellom brief og PRD er godkjent eksplisitt**, inkludert vår egen seksjon
«Data og kilder» som ikke står i malen. Det var den beslutningen som kunne kostet mest å ta
feil på — hele skillet mellom briefen som overordnet dokument og PRD-en som bærer tekniske
detaljer, datakilder, API-begrensninger og begrunnelser hviler på den. Hadde den vært feil,
måtte begge dokumentene skrives om.

*Rettet 2026-09-24:* «godkjent» er feil ord. Tilbakemeldingen var svar på et
spørsmål fra gruppen (bekreftet av Marian 24.09). Den er positiv til fordelingen,
men den er ikke en godkjenning av briefen som leveranse.

**Formatkrav: ingen.** Det åpne punktet om forside, sidetall og skrifttype kan lukkes.
Innhold og tydelig struktur er det som teller.

**Repoet er offentlig i IBE160-organisasjonen.** Dette motsa antakelsen vår om et privat
repo under egen konto, og ble derfor kontrollert.

### Kontroll av repo-antakelsen

Antakelsen var feil, men ikke slik vi trodde. Det finnes ikke to repoer.

| Kontroll | Resultat |
|---|---|
| `git remote -v` | Ett remote: `IBE160-2026/G74-lund-osen` |
| GitHub API, uautentisert | `private: false`, `visibility: public` |
| Er `data/` sporet? | Nei — ligger i `.gitignore` |
| Er `.env` sporet? | Nei — ligger i `.gitignore` |
| Er `_bmad-output/` sporet? | Ja |

Rådata fra EODHD og API-nøkler er altså ikke eksponert. Det som er offentlig, er koden og
planleggingsdokumentene.
*24.09: gjelder filene. Rå enkeltverdier fra EODHD sto i sporede dokumenter fra
20.09 kl. 16:00 til 23.09; se «Avvik, funnet og rettet 2026-09-23» i `docs/kilder-og-rettigheter.md` og oppføringen «23.09.2026 – En instruksjon er en påstand».*

Men funnet har en konsekvens for PRD-en. Vi skrev inn i går at utløseren for å vurdere
bruksvilkårene på nytt er **publisering, ikke kommersialisering**. Koden er publisert. Selve
applikasjonen kjører fortsatt bare lokalt, og rådata er ikke videreformidlet, så vurderingen
er ikke utløst av datadeling. Men formuleringen i PRD-en forutsetter et repo som ikke er
offentlig, og den forutsetningen holder ikke. Dette må avklares i samme runde som den
øvrige vilkårskontrollen, med frist 27.09.

### Dette var en inspection gate

Det er verdt å kalle tilbakemeldingen det den var: en **inspection gate mellom Planning og
Solutioning**, slik BMAD beskriver dem — bare uformell. Den har alle kjennetegnene. Den kom
mellom to faser. Den ble gitt av noen utenfor arbeidet. Den bekreftet at grunnlaget holder
før neste fase bygger videre på det. Og den lukket fire spørsmål som ellers ville fulgt med
inn i arkitekturarbeidet som antakelser.

Forskjellen fra en formell gate er bare at vi ikke hadde planlagt den, og ikke bedt om den
på et bestemt tidspunkt. Det er tilfeldig at den kom nå.

### Refleksjon

Tre av de fire punktene bekreftet noe vi allerede trodde. Det fjerde motsa oss, og var det
mest verdifulle. Slik er det ofte med bekreftelse utenfra: verdien ligger ikke i de tre som
stemte, men i den ene som ikke gjorde det — og i at den kom før arkitekturarbeidet i stedet
for etter.

Verdt å merke seg at antakelsen om privat repo aldri ble skrevet ned noe sted. Den lå i
hodene våre, og styrte likevel en formulering i PRD-en. En antakelse som ikke er skrevet
ned, kan ikke etterprøves — den kan bare vise seg å være feil på et ubeleilig tidspunkt.

**Dette er speilbildet av de seks tapte kravene.** De seks var innhold som *var* skrevet
ned, og som forsvant i omskriving. Denne var innhold som *aldri ble* skrevet ned, og som
styrte en beslutning likevel. De to feilene ser motsatte ut, men har samme mekanisme:
ingen av dem finnes i en fil noen kan kontrollere. Et krav som er borte fra dokumentet, og
en antakelse som aldri kom inn i det, er begge usynlige for den samme sjekken.

Det har en praktisk konsekvens for tiltaket vi innførte tidligere samme dag. Diff mot
forrige versjon fanger den første typen. Den fanger ikke den andre — en antakelse som
aldri har vært i filen, dukker ikke opp som en forskjell mellom to versjoner. Skal den
fanges, må den skrives ned først, og da er den allerede halvveis løst.

Regelen som følger: når en beslutning hviler på noe vi tror om omgivelsene — at et repo er
privat, at en kilde er stabil, at en frist ligger der vi tror — skrives antakelsen ned
sammen med beslutningen, ikke bare beslutningen. Det er billigere enn å oppdage den når
den ryker.

### Git / dokumentasjon

Ingen filendringer utløst direkte av tilbakemeldingen. Det åpne punktet om formatkrav
lukkes. Spørsmålet om offentlig repo mot publiseringsutløseren tas inn i vilkårskontrollen
med frist 27.09.

---

## 20.09.2026 – Seks krav berget fra utkastmappa, og to måter å miste dem på

### Dato / deltaker(e)

20.09.2026. Joakim Lund og Marian Osen, under arbeidet med PRD-en.

### Fase

Planning, PRD-arbeid.

### Hva gjorde vi?

Under PRD-arbeidet dukket det opp et krav som ikke fantes i den leverte Product
Brief, men som stod i tre av utkastene. Det utløste en systematisk gjennomgang av
hele utkastmappa mot de leverte dokumentene.

### Mønsteret: seks detaljer

Dette var sjette gang substansielt innhold måtte hentes tilbake fra
`docs/ai-prompts/product-brief/`. De fem første ble berget i commit `270026d`:

| # | Detalj | Berget |
|---|---|---|
| 1 | Euronext-kalenderen oppgir ikke ticker eller ISIN — hendelser må kobles via oppslagstabell | `270026d` |
| 2 | Alpha Vantage forkastet som beslutning, ikke bare «brukt i tidlige tester» | `270026d` |
| 3 | Kategorifeltet skiller ikke en kontraktstildeling fra et sponsorat | `270026d` |
| 4 | Relevanseksperimentet bruker restkvoten på nyhets-API-et én gang | `270026d` |
| 5 | Usikkerhet måles også på om mange selskaper nevnes likeverdig i samme sak | `270026d` |
| 6 | «…uten at systemet tvinger frem et resultat» | 20.09 |

Ingen av dem er pynt. Detalj 6 styrer et konkret designvalg — kravet om
nøytralsone i trendsjekken, FR-702. Detalj 3 er hele begrunnelsen for at KI
brukes til relevansvurdering i det hele tatt.

Den umiddelbare lærdommen var at **når man leser for språk, leser man ikke for
hva som mangler.** Tiltaket ble en vane: etter hver omskriving, kjør en diff mot
forrige versjon og se spesifikt etter *krav som er borte*, ikke bare etter
formuleringer som er endret.

### To mekanismer, ikke én

Senere samme dag viste en grundigere gjennomgang at tapene har **to ulike
mekanismer**, og at tiltaket over bare fanger den ene.

**Mekanisme 1 — språkvask.** Kravet stod i alle fire utkast og falt i siste steg,
fra endelig kandidat til levert brief. En omskriving som skulle stramme inn, tok
med seg innhold. Hit hører kravet om dager uten tydelige signaler, kravet om at
dagens vurderinger lagres automatisk, og suksesskriteriet om grensesnitt og
stabilitet.

**Mekanisme 2 — byttet premiss.** Kravet ble ikke strammet bort. Det mistet
konteksten da kilden byttet fra medienyheter til NewsWeb, og ble aldri oversatt
til den nye kilden. Hit hører den tredelte relevansskalaen, kravet om at KI
identifiserer hendelsestype, og rådataene bak medietesten 17.09.

Forskjellen har en praktisk konsekvens: **en diff mot forrige versjon fanger bare
mekanisme 1.** Et krav som mistet premisset sitt, ser i diffen ut som et krav som
med rette ble fjernet — fordi konteksten det hang på, også er borte.

Mekanisme 2 krever et annet tiltak: når et premiss byttes — en datakilde, en
brukergruppe, en plattform — gjennomgås kravene som hang på det gamle premisset
**ett for ett**, og hvert av dem får en eksplisitt avgjørelse: oversatt til det
nye premisset, eller bevisst forkastet. Ingen skal falle ut ved taushet.

**En tredje observasjon, om formen:** de tyngste utelatelsene er setninger som er
kortet **bakfra**. Hovedpoenget overlevde, den kvalifiserende halen ikke.
«For et shippingselskap var bildet motsatt» er en slik hale — og det er nettopp
den som bærer poenget om at symbolstøyen varierer med selskapet, og som styrer
hvordan testsettet på 50 artikler må settes sammen.

### Vanen ble prøvd samme dag

Diff-vanen ble innført og tatt i bruk på den første omskrivingen etter at den ble
vedtatt: splittingen av PRD-en i et kravregister og et begrunnelsesdokument. Av
39 nummererte krav og 66 normative setninger fanget kontrollen **to reelle tap** —
dokumentets egen formålsetning, og en setning om at KI-laget skal behandle noen
få meldinger om dagen. Begge ble gjenopprettet.

To av 66 er ikke mye. Men uten kontrollen ville de vært borte, og ingen ville
merket det før kravet manglet i implementasjonen.

### Refleksjon

«KI-assistert omskriving strammer språket og mister krav» er en presis
observasjon om arbeidsmåten, ikke en generell betraktning om KI. Den har seks
dokumenterte eksempler fra dette prosjektet, hvert med en identifiserbar kilde i
utkastmappa og en identifiserbar konsekvens.

Det mest nyttige er likevel grensen vi fant for vårt eget tiltak: diff-vanen er
riktig, men den dekker bare halvparten av problemet, og vi vet nå hvilken
halvpart. Et tiltak man kjenner grensen til, er bedre enn et tiltak man tror
dekker alt.

Se også oppføringen om faglærertilbakemeldingen samme dag, der speilbildet dukket
opp: en antakelse som aldri ble skrevet ned, men som likevel styrte en
formulering i PRD-en.

### Git / dokumentasjon

Tre korreksjoner utført i Product Brief: rentejusteringseksempelet erstattet med
den målte støyen for vårt eget univers, rad om robusthet på stille dager lagt inn
i Success Criteria, og Scope-setningen om publisering omformulert til å skille
mellom publisering av kode og videreformidling av børsdata. Arbeidsnotatet
`korreksjon-til-brief.md` er slettet etter at alle tre var utført.


## 20.09.2026 – En test som var grønn av feil grunn

### Dato / deltaker(e)

20.09.2026. Joakim Lund og Marian Osen, under arbeidet med signalberegningen.

### Fase

Implementasjon. Første modul som ble bygget med tester ved siden av koden.

### Hva gjorde vi?

Signalberegningen (FR-701 til FR-705) ble skrevet sammen med tester på
håndlagde kursserier — serier der vi vet svaret på forhånd, fordi en feil i
signalet ikke gir en krasj, men et tall som ser plausibelt ut.

Testen for det enkleste tilfellet skulle gi signalstyrke 1: kursen over MA50,
dagens endring innenfor det normale, volum på medianen. Serien var laget slik:
tolv dager som steg nøyaktig 2 % hver dag, og en trettende dag som steg 0,2 %.

Den ga styrke 2. Bevegelsessjekken slo ut på 0,2 %.

### Hvorfor

Bevegelsessjekken måler dagens endring mot standardavviket til de foregående
dagene. En serie som stiger nøyaktig like mye hver dag har **standardavvik
null**. Da er enhver bevegelse større enn null, og sjekken slår ut på
ingenting.

Feilen lå ikke i koden. Koden gjorde nøyaktig det FR-701 beskriver. Feilen lå i
testdataene: de var så regelmessige at de ikke lignet på noe en børs kan
produsere, og de traff en degenerert grensetilstand i stedet for tilfellet
testen het at den testet.

### Hva vi gjorde med det

Vi rettet **dataene, ikke forventningen**. Serien stiger nå ujevnt — 1,5 %,
2,5 %, 1,8 %, 2,2 % — og standardavviket ble 0,4 %. Testen er grønn av riktig
grunn, og forklaringsteksten sjekken gir ut, `+0.2 % mot 0.4 % standardavvik`,
kan leses og kontrolleres.

At vi rettet dataene og ikke forventningen, er poenget. Forventningen kom fra
kravet. Hadde vi justert den til 2, ville testen vært grønn og kravet stille
endret — samme mekanisme som de seks kravene som forsvant i språkvask, bare på
et annet sted i kjeden.

### Refleksjon

**Syntetiske testdata kan være så rene at de tester noe annet enn du tror.**
Et datasett laget for å være enkelt å regne på for hånd, er også et datasett
uten variasjonen den ekte verdenen har, og statistiske sjekker oppfører seg
annerledes i grensetilfellene. Null varians, null volum, to identiske verdier
— alle er lovlige inndata som får terskler til å forsvinne.

Dette er et argument for håndlagde testdata *med* variasjon, ikke for hentede
testdata. Hentede data ville skjult feilen på en annen måte: de ville vært
grønne fordi tallene tilfeldigvis passet den dagen vi hentet dem.

Vi legger til en vane, ikke bare en rettelse: **når en test er grønn, sjekk
hva den faktisk regnet ut, ikke bare at den ble grønn.** Sjekkene i
signalberegningen bærer derfor en forklaringstekst med tallene de sammenlignet
— den er skrevet for grensesnittet (FR-706), men den gjør også testene
etterprøvbare.

### Git / dokumentasjon

`src/signalberegning.py` og `src/meldinger.py` med 41 tester i `tests/`, som er
sporet i git til forskjell fra `local-tests/`. Kjøres med `uv run pytest`, og
bruker ingen API-kall. Kravet om at hver story leveres med test er ført inn som
punkt 14 i PRD §8, slik at det følger med inn i arkitekturfasen.


## 20.09–21.09.2026 – Fem ganger på to døgn: påstander fra en økt uten tilgang til kilden

**KI-verktøy:** Claude Code (Opus 5) med repotilgang, i samspill med en
rådgivningsøkt uten
**Tema:** Hvordan indirekte referanser blir til påstander om tilstand — og i
tilfelle 4 til et sitat som ikke fantes

### Dato / deltaker(e)

20.09.2026. Marian, i arbeidsøkt med Claude Code.
Tilfelle 4 lagt til 21.09.2026, i samme arbeidsform.

### Fase

Ferdigstilling og opprydding, samme kveld som signalberegningen ble bygget.

### Hva gjorde vi?

To oppgaver kom inn fra rådgivningsøkta, begge formulert som tiltak som skulle
settes i gang:

1. **Rådata skulle ryddes ut av det offentlige repoet.**
   `data/volumsjekk-raa-2026-09-20.json` skulle fjernes fra sporing, og det ble
   reist spørsmål om historikken måtte skrives om mens Joakim ennå ikke hadde
   klonet.
2. **En patch skulle ha truffet feil overskrift** i
   `docs/kilder-og-rettigheter.md`, slik at EODHD-tekst lå under E24-overskriften
   og en linje sto to ganger.

### Ingen av dem stemte

`data/` ble gitignorert før den første målingen ble kjørt. Ingen fil under
`data/` har noen gang vært sporet — kontrollert på objektnivå ved å liste alle
blobs i historikken, ikke bare mot filnavn. Det fantes ingenting å fjerne og
ingen historikk å skrive om.
*24.09: gjelder filene under `data/`. Rå enkeltverdier fra EODHD sto likevel i
sporede dokumenter og ligger fortsatt i historikken; se «Avvik, funnet og rettet 2026-09-23» i `docs/kilder-og-rettigheter.md` og oppføringen «23.09.2026 – En instruksjon er en påstand».*

Overskriftene var riktige. Hver overskrift i dokumentet ble listet sammen med
teksten under seg, og ingen identiske nabolinjer finnes i fila. Adressen
`support@eodhistoricaldata.com` står tre steder med ulik tekst rundt, og to av
dem ligger fire linjer fra hverandre med en mellomoverskrift imellom.

### Hva grunnlaget faktisk var

Begge påstandene bygde på en **indirekte referanse**, ikke på filene:

| Påstand | Grunnlag | Hva det faktisk var |
|---|---|---|
| Rådata ligger eksponert | En linje i memloggen om at rådatafila «beholdes som tidsstemplet øyeblikksbilde» | En beslutning om å ikke slette fila lokalt — den sa ingenting om sporing |
| En patch traff feil overskrift | Et avkortet diff-utdrag | Utdraget viste en overskrift og tekst som lå i hver sin del av diffen |

### Dette er sjette gang

*Ført som «tredje gang, ikke andre» 20.09. Tilfelle 4 kom dagen etter,
tilfelle 5 samme kveld, og tilfelle 6 den 22.09. Tellingen er revidert tre
ganger — registeret er ført videre i stedet for å dateres om, fordi et mønster
som telles feil ser mindre ut enn det er.*

| # | Når | Påstanden | Hva kontrollen viste |
|---|---|---|---|
| 1 | Natt til 20.09.2026 | Brief-utkastene «finnes i repoet med historikk» | Seks av sju filer lå ikke der. Kontrollert med md5 |
| 2 | 20.09.2026, formiddag | Overskriften står to ganger, og en setning er klippet inn i mappestrukturen i README | Filen var hel. En `tail -14`-utskrift var lest som hele filen |
| 3 | 20.09.2026, kveld | Rådata ligger eksponert, og en patch traff feil overskrift | Verken rådata eller feilplassert tekst fantes. *24.09: gjelder rådatafilene. Rå enkeltverdier sto i dokumentene, se «Avvik, funnet og rettet 2026-09-23» i `docs/kilder-og-rettigheter.md` og oppføringen «23.09.2026 – En instruksjon er en påstand»* |
| 4 | 21.09.2026, kl. 18:40 | En klausul fra Euronexts vilkår, oppgitt i anførselstegn | Setningen var ikke lest i kilden. Den var rekonstruert fra en avkortet linje i et referat |
| 5 | 21.09.2026, kl. 21:15 | «Joakims perspektiv finnes ikke i loggen» — lest som at han ikke hadde deltatt | Loggen viser hvem som *førte* oppføringene, ikke hvem som bidro. Kilden var et menneske, ikke en fil |
| 6 | 22.09.2026, ettermiddag | «AD-20 har nå to Prevents-punkter som sier det samme» — med instruks om å slette det ene | Det var ett. Kilden var en diff-visning, der den gamle linjen står over den nye. Arbeidsøkta talte punktene i fila i stedet for å gjøre som instruksen sa |

**Datering av tilfelle 1.** Utkastene ble lagt inn i repoet i commit `50d72d1`,
2026-09-20 kl. 00:31. Før den lå det bare `README.md` og
`prompt-log-template.md` i `docs/ai-prompts/`, uendret siden 15.09. Påstanden om
at utkastene fantes «med historikk» kan derfor ikke ha vært sann før `50d72d1`,
og md5-kontrollen hører hjemme i natten mellom 19. og 20. september. Selve
kontrollen er ikke loggført; kilden er at feilen ble erkjent i rådgivningsøkta.

### Den andre delen av funnet: erkjennelsen som ikke ble skrevet ned

Tilfelle 1 ble erkjent i samtalen, men bare muntlig. Det ble aldri ført i
loggen, og derfor førte det ikke til noe tiltak.

Mønsteret var altså **synlig allerede første gang**. Hadde erkjennelsen blitt
skrevet ned den natten, ville tilfelle 2 og 3 vært gjenkjennelige med én gang —
og tiltaket, som koster to kommandoer, ville vært på plass før den første av dem.

Det er verdt å si rett ut, fordi det generaliserer: **en feil som bare innrømmes
i samtalen, forsvinner.** Den etterlater ingen spor noen kan lese, ingen teller
som viser at det er tredje gang, og ingen regel som hindrer fjerde. Det er samme
mekanisme som de seks kravene som falt ut i språkvask, og som antakelsen om et
privat repo som aldri ble skrevet ned — ingen av dem finnes i en fil noen kan
kontrollere.


### Tilfelle 4: et sitat som ikke fantes

**21.09.2026 kl. 18:40.** Rådgivningsøkta oppga denne klausulen i
anførselstegn, til innføring i `docs/kilder-og-rettigheter.md`:

> Distribution outside the classroom or for other than solely educational
> purposes requires written permission.

**Setningen var ikke lest i kilden.** Den var rekonstruert fra en avkortet linje
i arbeidsøktas eget referat, der ordene var klippet midt i.

Faktisk ordlyd, kontrollert mot `https://www.euronext.com/en/terms-use`:

> Distribution outside the classroom or for other than solely educational
> purposes requires **express** written permission **in accordance with the
> above provisions**.

Arbeidsøkta kontrollerte mot kilden og rettet før innføring.

#### Hvorfor dette er verre enn de tre foregående

De tre første var **påstander om repotilstand**. De var etterprøvbare, og de lot
seg motbevise med to kommandoer. Her ble **ordlyden i et rettighetsdokument
oppdiktet, til bruk i et rettighetsdokument** — og den kunne ha endt i et brev
til rettighetshaveren, siden forespørselen til Euronext ble sendt samme dag.

Uten kontrollen ville et oppdiktet sitat stått som belegg. Det er den verste
formen feilen kan ta i dette prosjektet, fordi hele vilkårsarbeidet hviler på at
sitater er sitater: `kilder-og-rettigheter.md` skiller gjennomgående mellom hva
en kilde *sier* og hva vi *slutter*, og skillet er verdiløst hvis sitatsiden ikke
holder.

Det er heller ikke en tilfeldig detalj som forsvant. «Express» er nettopp det
ordet som gjør kravet strengere, og «in accordance with the above provisions»
binder unntaket til klausulene over det. En avkortet gjengivelse gjorde
forpliktelsen mildere enn den er — i vår favør.

#### Mønsteret var forutsagt i denne oppføringen

Avsnittet over, skrevet 20.09, sier at en feil som bare innrømmes i samtalen
etterlater «ingen teller som viser at det er tredje gang, og ingen regel som
hindrer fjerde».

Den fjerde kom under ett døgn senere. Telleren fantes denne gangen — den står i
tabellen over — og det er trolig grunnen til at kontrollen ble gjort før
innføring og ikke etterpå. Tiltaket virket. Det som manglet, var en regel som
dekket *denne* varianten, for tiltaket fra 20.09 gjelder påstander om
repotilstand, og et sitat fra et nettsted er ikke det.

#### Skjerpet tiltak

I tillegg til det som allerede står:

**Rådgivningsøkta skal ikke produsere ordrette sitater fra dokumenter den ikke
har lest selv i samme økt.** Der kilden mangler, skal det sies — ikke fylles.

Det generaliserer tiltaket fra 20.09 fra *repotilstand* til *kildeinnhold*:
påstander om hva en kilde inneholder, verifiseres i økta som har kilden, før de
føres. Et referat er ikke en kilde, og en avkortet linje i et referat er ikke et
sitat.


### Tilfelle 5: en tilstand sluttet av et tomrom, og kilden var et menneske

**21.09.2026, kl. 21:15.** Kartleggingen av refleksjonsrapporten førte opp tre
hull. Hull 3 sa: *«Joakims perspektiv finnes ikke i loggen.»* Formuleringen ble
lest som at han ikke hadde deltatt.

**Det stemmer ikke.** Joakim har bidratt med ideer som har formet prosjektet.
Det har skjedd utenfor de øktene som ble loggført, og derfor finnes bidragene
ikke i noen fil.

Grunnlaget for påstanden var at alle 14 oppføringene i loggen er ført av Marian
eller av en KI-økt. Men **loggen viser hvem som *førte* oppføringene; den viser
ikke hvem som bidro.** Et tomrom i en fil ble lest som en tilstand i verden —
nøyaktig samme feiltype som de fire over, der en avkortet utskrift, en
memlog-linje og et referat ble lest som kilden selv.

**Kilden er her et menneske og ikke en fil, og det gjør feilen verre, ikke
bedre.** De fire første gjaldt repotilstand, og tiltaket ble formulert deretter:
kontroller mot kilden. Dette tilfellet viser at regelen også gjelder slutninger
om mennesker — og at spørsmålet «hvor står det?» ikke er nok når svaret er «det
står ingen steder». Da er neste spørsmål hvem som vet det, ikke hvilken fil som
sier det.

Hullet er skrevet om til det det er: gruppens ene medlem har bidrag som ikke
finnes i noen fil. Det er et **dokumentasjonsproblem**, ikke et
deltakelsesproblem. Forskjellen er hele poenget — det første kan rettes, det
andre ville vært noe helt annet. Tiltaket er en egen seksjon nederst i denne
fila, som Joakim fyller ut selv.

### Refleksjon

**En økt uten tilgang til kilden kan ikke uttale seg om hva kilden inneholder —
bare om det den har blitt fortalt.** Det gjelder repoet i tilfelle 1–3, et
nettsted i tilfelle 4 og et menneske i tilfelle 5; mekanismen er den samme. Det er ikke en svakhet ved rådgivningen; en
memlog-linje om at en fil «beholdes» er en rimelig ting å bli bekymret av. Feilen
oppstår i overgangen, når en rimelig bekymring formuleres som et konstatert
faktum og pakkes som et tiltak.

Kostnaden er ikke bare bortkastet tid. Begge tiltakene var **inngripende**: det
ene ville fjernet filer fra sporing, det andre ville endret tekst under en
overskrift som var riktig. Historikkomskrivingen som ble vurdert, ville gitt nye
SHA-er for hele repoet og tvunget fram en ny kloning — for å fjerne noe som
aldri lå der.
*24.09: rådatafilene lå aldri der, men rå enkeltverdier gjorde det; se «Avvik, funnet og rettet 2026-09-23» i `docs/kilder-og-rettigheter.md` og oppføringen «23.09.2026 – En instruksjon er en påstand».*

Tiltaket er billig: **påstander om repotilstand verifiseres i økta som har
tilgang, før et tiltak settes i gang.** Det tok to kommandoer å avkrefte begge.

Det motsatte gjelder også, og er verdt å holde fast ved: rådgivningsøkta har
tatt riktige avgjørelser denne dagen som arbeidsøkta ikke ville tatt alene —
plan B for relevanseksperimentet, og at e-posten til EODHD skulle inneholde ett
spørsmål og ikke fire. Det er arbeidsdelingen som virker, med verifisering lagt
der tilgangen er.

### Git / dokumentasjon

Kontrollen av repoet er ført i `docs/kilder-og-rettigheter.md` under regelen om
hva som publiseres, og `.gitignore` er utvidet med mønstre for rådatafiler som
måtte havne utenfor `data/`. Tilfelle 2 er ført i oppføringen «Eksport av
Product Brief, og et problem som aldri fantes» tidligere samme dag. Tilfelle 1
har ingen egen oppføring og er ført her, i ettertid.

Tilfelle 4 er ført her 21.09. Den korrigerte ordlyden står i
`docs/kilder-og-rettigheter.md`, seksjonen «Undervisningsunntaket», og rettingen
er omtalt i commit-meldingen som førte klausulen inn.

Materiale til refleksjonsrapportens avsnitt om å arbeide med to KI-økter i
parallell.

---

## 21.09.2026 – Euronext forbyr det vi gjør, og vi fortsetter mens vi venter på svar

**KI-verktøy:** Claude Code (Opus 5) med repotilgang  
**Tema:** Vilkårskontrollen som gjorde prosjektets kjernekilde til dets største
åpne risiko — og beslutningen om å fortsette i mellomtiden

### Dato / deltaker(e)

21.09.2026, ettermiddag og kveld. Joakim Lund og Marian Osen. Kontrollen kostet
null API-kall.

### Fase

Slutten av planleggingsfasen. Vilkårskontrollen sto som åpent punkt 1 i PRD-en,
med merknad om at et negativt svar velter meldingsdelen.

### Hva ble gjort eller foreslått?

To dokumenter ble lest i sin helhet, ikke forsidene: `newsweb.oslobors.no/disclaimer`
og `euronext.com/en/terms-use`.

**Antakelsen fra 20.09 ble bekreftet:** de to kildene deler vilkår. Euronexts
domeneliste navngir både `oslobors.no`, `newsweb.oslobors.no` og
`live.euronext.com`, og Oslo Børs' egen side om ansvar og rettigheter
videresender nå til `euronext.com/en/terms-use`. Én kontroll dekket altså både
meldingene og finanskalenderen.

**Kilden tier ikke.** Tre klausuler treffer oss direkte, og den første er den
avgjørende:

> Except if we give you prior written permission, use of any Web browsers
> (other than generally available third-party browsers), engines, software,
> spiders, robots, avatars, agents, tools or other devices or mechanisms to
> navigate, search or determine the Euronext Website is strictly prohibited.

Det er en beskrivelse av det vi gjør. Vi henter med en programmert forespørsel,
ikke med en alminnelig nettleser, så unntaket i parentesen treffer ikke. I
tillegg forbys «systematic retrieval to create collections, compilations,
databases or directories» — en presis beskrivelse av meldingslageret i FR-406 —
og det som er tillatt uten avtale er «a single, unaltered, permanent copy» til
personlig, ikke-kommersiell bruk.

NewsWebs egen erklæring legger et norskrettslig lag oppå: databasen er vernet av
Åndsverkloven § 43, og erklæringen definerer selv nedlasting og lagring på
datamaskin som eksemplarfremstilling.

**Undervisningsunntaket** er den eneste åpningen vi har funnet i noen kilde i
hele prosjektet:

> Educational institutions may download and reproduce Content on the Euronext
> Website for distribution in the classroom solely for educational purposes.
> Distribution outside the classroom or for other than solely educational
> purposes requires express written permission in accordance with the above
> provisions.

**Men det er ikke opplagt at det dekker oss**, og det er tre grunner til det,
ikke én. Unntaket tillater nedlasting, mens forbudet rammer *midlene* — det
finnes intet tilsvarende unntak for software og verktøy, så den ene setningen
tillater resultatet og den andre forbyr veien dit. Klausulen er skrevet om
*institusjoner*: Høgskolen i Molde er en utdanningsinstitusjon, en studentgruppe
som kjører et prosjekt lokalt er ikke åpenbart det samme, og ikke åpenbart noe
annet. Og et offentlig repo er «distribution outside the classroom», selv når
det vi publiserer er utledet statistikk og ikke meldingene.

**En forespørsel om skriftlig tillatelse ble sendt samme dag** til
`copyrightpermissionsEurope@euronext.com`, adressen vilkårene selv oppgir. Den
beskriver fire ting med hver sin overskrift — henting, lagring, visning i
undervisning og det offentlige repoet — og spør om samme svar gjelder
finanskalenderen. Brevet er arkivert ordrett i `docs/epost-til-euronext.md`.

### Hva førte det til?

**Risikobildet byttet plass.** Fram til i dag var EODHD den usikre kilden, fordi
vilkårene der tier om språkmodellbruk. Den usikkerheten ble oppklart i dag — ja,
med betingelser. Euronext gikk motsatt vei: fra antatt uproblematisk til
uttrykkelig forbud. Børsmeldinger er kjernen i produktet. Det er dem KI-laget
skal forklare, og det er dem FR-501 til FR-503 og FR-601 til FR-606 handler om.
**Svaret fra Euronext er nå prosjektets største åpne risiko.**

**Beslutningen gruppen tok, ordrett slik den står i `kilder-og-rettigheter.md`:
hentingen fortsetter mens forespørselen er ubesvart, og faglærer varsles ikke.**

*23.09: tatt opp på nytt. Det hentes ikke fra NewsWeb før Euronext har svart,
og beslutningen om å fortsette ble aldri satt ut i livet. Faglærer er ikke
kontaktet direkte; avhengigheten, at det ikke hentes, og plan B står i Product
Brief. Se oppføringen 23.09, «En beslutning som mistet grunnen sin samme dag».*

Begrunnelsen er todelt. Grunnlaget vi bygger på i mellomtiden er
undervisningsunntaket og det at forespørselen faktisk er sendt — ikke at
vilkårene tillater hentingen. Det gjør de ikke, og det står dokumentert. Og
uttrekket er ett per døgn for femten utstedere i et semesterlangt studieprosjekt;
å stoppe nå ville lammet meldingsdelen i den uken det er tid til å bygge den.

**Det den koster, skal stå like tydelig.** Vi henter fra en kilde som krever
tillatelse *på forhånd*, og vi har ikke fått den. Kommer det et nei 28.09, har
vi hentet i en uke uten hjemmel, og det er en uke vi selv valgte. At faglærer
ikke er spurt, betyr at ingen utenfor gruppen har veid dette — vi har verken
fått medhold eller blitt stoppet, og begge deler hadde vært verdt noe. Ansvaret
ligger dermed helt og holdent hos oss to, og det er ikke en formulering som
mykner hvis svaret blir nei.

Uteblir svaret innen 28.09, er det en ny beslutning som må tas: stoppe
hentingen, fortsette bevisst under undervisningsunntaket, eller bygge
meldingsdelen om. Den er ført som oppfølgingspunkt med eier, nettopp for at den
ikke skal bli tatt ved at ingen tar den opp.

### Refleksjon

**Å lese vilkår er billigere enn å anta dem, og det er ikke i nærheten.**
Kontrollen kostet null API-kall og en kveld. Alternativet var å bygge hele
meldingsdelen ferdig og oppdage forbudet i desember, når det ikke lenger finnes
tid til å bygge om.

**Det ubehagelige funnet er det mest verdifulle.** Fem kilder er nå kontrollert,
og Euronext er den eneste som både forbyr uttrykkelig *og* har et unntak som
kanskje gjelder oss. Et klart nei ville vært enklere å håndtere enn dette, fordi
et nei ikke krever en beslutning hver dag det står ubesvart.

**Vi valgte å skrive ned at vi ikke varsler faglærer.** Det hadde vært lettere å
la det være uskrevet — da ville det ikke vært en beslutning, bare noe som ikke
skjedde. Det er samme mekanisme som de fire tilfellene i oppføringen over: det
som ikke føres, etterlater ingen spor noen kan lese. Forskjellen her er at vi så
den mens den skjedde, og førte den mens den var ubehagelig.

### Git / dokumentasjon

Vilkårskontrollen med alle sitater står i `docs/kilder-og-rettigheter.md`,
seksjonen «Oslo Børs NewsWeb og Euronext: hva vilkårene sier». Brevet er
arkivert ordrett i `docs/epost-til-euronext.md`. Beslutningen står i «Beslutningen
gruppen har tatt i mellomtiden», og oppfølgingspunktet for 28.09 nederst i samme
fil, med eier Gruppen. Hver sin commit.

---

## 21.09.2026 – Faglærer om rammene: database, docker, stack og rapportens plass

### Dato / deltaker(e)

21.09.2026. Joakim Lund og Marian Osen. Svar fra faglærer i IBE160 på spørsmål om
rammene for prosjektet.

### Fase

Slutten av planleggingsfasen, dagen før arkitekturarbeidet skal begynne. Samme
dag som vilkårskontrollen og signaltesten ble gjennomført.

### Hva faglærer sa

Fire ting, sitert ordrett der ordlyden betyr noe.

**1. Database er i praksis et krav.**

> Hvis du ikke har behov for en database, så er prosjektet ditt for enkelt, noe
> som vil gjenspeile karakter. Vi har tre nivå: Enkel, Medium, Vanskelig. Alle
> tre nivåene innebærer database, så uten database vil dette påvirke karakteren
> hardt.

Supabase ble nevnt som eksempel, ikke som krav. Valget skal begrunnes i
applikasjonens behov.

**2. Innleveringen er «kildekode og docker fil».** Repoet har ingen Dockerfile.

**3. Teknologistacken er fri, men med en anbefaling.** Gruppen kan velge Python,
TypeScript eller en kombinasjon, men det er «en klar fordel å bruke omtrent
samme teknologistack som Bård Inge bruker i undervisningen», og undervisningen
bruker Node.js.

**4. Refleksjonsrapporten har ingenting med Product Brief å gjøre.**

> refleksjonsrapporten skal dere skrive ETTER dere har gjennomført prosjektet,
> og har ingenting med product brief å gjøre.

### Hvor de tre første er ført

| Punkt | Ført som |
|---|---|
| Database | Åpent punkt 17 i `prd.md`, eier Gruppen, frist ved oppstart av arkitekturfasen. Vurdering av hvilke krav som peker mot relasjonell lagring: `begrunnelser.md` §9 |
| Dockerfile | Åpent punkt 18 i `prd.md`, samme eier og frist |
| Teknologivalget | `begrunnelser.md` §10, skrevet ned som et bevisst avvik med kostnaden ført |

### Punkt 4: hva avklaringen endrer, og hva den ikke endrer

**Den endrer ingenting i det vi har gjort.** `docs/reflection-log.md` — denne
fila — er **råmateriale til rapporten, ikke rapporten**. Den er ført løpende
siden 13.09 fordi materiale som ikke skrives ned mens det skjer, ikke kan
gjenskapes i november. Den påvirkes ikke av avklaringen.

Det som er verdt å merke seg, er at vi hadde bygget en kobling som ikke finnes.
To steder i planleggingsdokumentene står det at en begrunnelse «hører også hjemme
i refleksjonsrapporten» — `begrunnelser.md` §1 og memloggen. Det er fortsatt
riktig som en notis om hva materialet kan brukes til. Men det var på vei til å
bli lest som at rapporten skulle *speile* PRD-en og briefen, og det skal den
ikke. Rapporten handler om **hvordan vi arbeidet**, skrevet i ettertid, ikke om
hva produktet ble.

**Rekkefølgen er dermed presisert:** brief → PRD → arkitektur → implementasjon →
demonstrasjon → *deretter* rapport. Rapporten er ikke et parallellspor som skal
holdes oppdatert underveis, og den er ikke et vedlegg til briefen.

### Refleksjon

Tre av fire punkter var rammer vi ikke hadde spurt om, og to av dem — database og
Dockerfile — er ting som ville blitt oppdaget i arkitekturfasen uansett. Men de
ville blitt oppdaget *da*, med mindre tid til å handle på dem.

Det fjerde er det mest nyttige, selv om det ikke krevde noen handling: **en
kobling vi hadde antatt, fantes ikke.** Ingen hadde bestemt at rapporten hang
sammen med briefen. Det hadde bare vokst fram av at begge er innleveringer i
samme emne, og av at vi skrev «hører hjemme i refleksjonsrapporten» i margen på
ting vi arbeidet med.

Det er samme mekanisme som antakelsen om et privat repo, ført 20.09: **en
antakelse som aldri ble skrevet ned, og som likevel styrte hvordan vi tenkte.**
Forskjellen er at denne ble oppdaget ved å spørre, ikke ved å kontrollere. Begge
veier virker. Den som ikke virker, er å la den stå.

### Git / dokumentasjon

Tilbakemeldingen er ført her ordrett. De tre første punktene er ført i `prd.md`
og `begrunnelser.md` som vist i tabellen over, med hver sin commit. Ingen kode er
endret.

---

## 21.09.2026 – To svar fra EODHD på under ett døgn, for prisen av én e-post

### Dato / deltaker(e)

21.09.2026. Marian Osen. Oppfølging til EODHD sendt kl. 19:33, besvart samme
kveld.

### Hva ble gjort eller foreslått?

Beslutningen 20.09 var å sende **ett** spørsmål til EODHD, ikke fire. Support
svarer erfaringsmessig på det letteste når flere stilles samtidig, og
språkmodellspørsmålet var det som blokkerte mest. De tre andre ble holdt
tilbake med vilje.

Da svaret kom 21.09 — ja, med fire betingelser — ble spørsmål 2 og 3 sendt i
samme tråd. Spørsmål 4 var da allerede avgjort av nyhetstesten, så det ble
aldri sendt.

### Hva førte det til?

Begge ble bekreftet samme kveld: «Yes, we confirm both». **To skriftlige svar
på under ett døgn, begge for prisen av én e-post.**

Det avklarte to ting vi allerede gjorde: demonstrasjonen for lærer og klasse,
og de aggregerte tallene i det offentlige repoet. Posisjonen
«sammendragsstatistikk er ikke databasen» gikk fra å ha ordlyd mot seg i tre
tekster til to.

### Refleksjon

**Bekymringen som ikke slo til.** Argumentet mot å sende en runde til var at
den kunne få EODHD til å tenke seg om og snevre inn det svaret vi allerede
hadde. Det skjedde ikke. Men det var ikke en dum bekymring — den var grunnen
til at spørsmålene ble sendt i riktig rekkefølge, med det viktigste først og
alene. Rekkefølgen var forsiktigheten; å utsette den andre runden i tillegg
ville bare vært utsettelse.

**Det svaret ikke dekker, er verdt like mye som det det dekker.** Spørsmål 2
nevnte to typer tall i samme setning — medianomsetning fra EODHD-kurser, og
kategorifordelinger fra NewsWeb-meldinger. «We confirm both» bekrefter to
*spørsmål*, ikke alle tallene nevnt i dem. EODHD kan uttale seg om sine egne
data og ikke om Euronexts. Hadde vi ført svaret som «de aggregerte tallene er
klarert», ville vi gitt oss selv en tillatelse ingen har gitt oss — og det på
den kilden som er prosjektets største åpne risiko.

**Det som gjenstår, er ikke noe EODHD skal svare på.** Betingelse 4 i
godkjenningen — at modelltjenesten ikke trener på innholdet vi sender inn — er
en plikt de la på oss. Den kan ikke lukkes med en e-post til dem, bare ved å
velge en modelltjeneste og sitere dens vilkår. Den står fortsatt åpen, fordi
ingen modell er valgt ennå.

### Git / dokumentasjon

Svaret er ført ordrett i `docs/kilder-og-rettigheter.md`, seksjonen
«Oppfølgingen samme kveld: begge bekreftet», sammen med begge spørsmålene slik
de ble sendt. De to oppfølgingspunktene om «displaying» og «repackaged form» er
lukket, og `docs/epost-til-eodhd.md` er oppdatert med at spørsmål 2 og 3 er
sendt og besvart. Hver sin commit.

---

## 21.09.2026 – Kvelden: seks rettinger i briefen, repoet som kart, og en dato ingen hadde flyttet

**KI-verktøy:** Claude Code (Opus 5) med repotilgang  
**Tema:** Dokumentene innhentet dagens funn — og to ting som hadde stått uendret
fordi ingen tok dem opp

### Dato / deltaker(e)

21.09.2026, kveld. Marian Osen med Claude Code.

### Fase

Etter at vilkårskontrollen, målingene og EODHD-svarene var i havn. Ingen ny
undersøkelse; arbeidet var å få dokumentene til å si det dagen hadde vist.

### Hva ble gjort eller foreslått?

**Briefen, seks endringer i seks commits.** Scope sa at videreformidlingsretten
var utsatt til eventuell publisering — en setning som forutsatte et privat repo,
og som var uriktig etter at kontrollen faktisk var gjort. NewsWeb sto omtalt som
en avklart kilde. Setningen «Til sammen er over halvparten av meldingene noe
brukeren ikke trenger å lese» summerte to grupper som overlapper, så tallet var
udokumentert selv om begge leddene er målt. Medietesten 17.09, som hele
problemformuleringen hviler på, fikk kjøringen 21.09 som belegg. To
«to-delinger» rett etter hverandre ble skilt fra hverandre. Og av/på-bryteren
for KI-laget, som er den mest uvanlige påstanden i briefen, sto bare i The
Solution og ikke der forskjellene beskrives.

**Repoet ble kjørbart for en som ikke har vært med å bygge det.** README er
skrevet om til et kart: hva prosjektet er, hvor Product Brief og PRD ligger,
hvilke mapper som er våre mot hvilke som fulgte med BMAD-rammeverket, og
oppstart i fem steg. `.env.example` er lagt til, så den som kloner ikke må gjette
hvilke miljøvariabler som mangler — kun `EODHD_API_KEY` leses av koden,
kontrollert med søk over `src/` og `tests/`.

**Oppstartsinstruksjonen ble kontrollert mot et ferskt klon** i en midlertidig
katalog, uten `data/` og uten `.env`. `uv sync` gikk gjennom, tom nøkkel ga
beskjeden «EODHD_API_KEY mangler. Legg den i .env i prosjektroten», appen svarte
200 med «Ingen kursdata funnet i `data/`», og 162 tester passerte uten nøkkel og
uten data. `fetch_prices` ble ikke kjørt — dagskvoten var brukt opp.

**Signaltesten mot 199 handelsdager holdt.** Terskel, volumfaktor og
nøytralsonebredde ble låst mot et vindu tretten ganger større enn de 15 dagene
de opprinnelig ble satt på, og alle tre verdiene sto.

**Relevanseksperimentet ble flyttet fram og delt i to.**

### Hva førte det til?

Briefen sier nå det kildene sier, og den kan leses av en sensor uten at noe må
tas på tro. Repoet kan klones og kjøres av en som ikke har vært med.

Den mest lærerike enkeltendringen er den siste. **Uke 41 ble satt mens
eksperimentet var blokkert av to ting** — om vilkårene tillot språkmodellbruk,
og om `/api/news` svarte for `.OL`. Begge ble avklart 21.09. **Datoen ble aldri
flyttet etterpå.** Den sto igjen i tre uker som en frist ingen lenger hadde
grunn til, helt til noen spurte hvorfor den var der.

Eksperimentet er nå delt: del 1 — utvalgskriterier, innsamling og manuell
merking — kan gjøres nå og er satt som neste oppgave etter arkitekturfasens to
første punkter. Del 2, KI-klassifiseringen, kan ikke: KI-laget finnes ikke som
kode, ingen modelltjeneste er valgt, og betingelse 4 i EODHDs godkjenning er
udokumentert.

### Refleksjon

**En blokkering som forsvinner, flytter ingen dato av seg selv.** Det er den
samme mekanismen som gjorde at hull 3 ble stående feil formulert, og som lå bak
alle fem tilfellene i oppføringen over: en tilstand endrer seg, men teksten som
beskrev den gjør det ikke. Forskjellen her er at ingen tok feil av noe — datoen
var riktig da den ble satt. Den ble bare aldri stilt spørsmål ved etterpå.

Det er verdt å merke seg at det billigste tiltaket mot dette ikke er en regel,
men et spørsmål: *hva var grunnen til denne datoen, og gjelder den fortsatt?*
Det tok ett spørsmål å oppdage at svaret var nei.

**Å merke tidlig er metodisk sterkere enn å merke senere.** Testsettet skal
merkes manuelt før KI-vurderingen sees. Gjøres merkingen uker før KI-laget i det
hele tatt finnes, er den forutsetningen umulig å bryte i stedet for bare lovet.
Det er samme grep som nettsperra i `conftest.py`: gjør påstanden etterprøvbar
der den står, i stedet for å love den.

**Kontrollen mot et ferskt klon er det samme grepet en tredje gang.** README
hadde kunnet si «klon og kjør» uten at noen hadde prøvd det. Det tok noen
minutter å faktisk gjøre det, og forskjellen er mellom en instruksjon som *ser*
riktig ut og en som er kjørt.

### Git / dokumentasjon

Seks commits på briefen, én på README som kart, én på `.env.example`, én på
oppstartsinstruksjonen, og én på relevanseksperimentet som berører
`product-brief.md`, `prd.md`, `malinger.md` og memloggen. Beslutningen om
eksperimentet er ført, ikke utført — utvalgskriteriene er ikke skrevet.

---

## 22.09.2026 – To svar som så gyldige ut og ikke kunne svare

### Dato / deltaker(e)

2026-09-22, formiddag og ettermiddag. Marian, med Claude som arbeidsøkt.

### Fase

Arkitekturfasen: første kurshenting, `nyeste_snapshot`-rettingen, spinen med
gjennomgangsport, og til slutt målingen av de to `[FORELØPIG]`-vinduene.

### Hva ble gjort eller foreslått?

Dagen ga to tilfeller av samme type, ett fra hver side av bordet. Begge ser ut
som gyldige svar. Ingen av dem kunne svare på spørsmålet som ble stilt.

**1. Målingen som ikke kunne svare.** Spørsmålet var om `VOLATILITET_VINDU = 20`
og `VOLUM_VINDU = 20` er et valg eller en tilfeldighet. Målet som ble bestilt
var: *hvor mange av de 2 985 aksjedagene får et annet signal enn med 20?*

Det målet er **0 ved 20 per konstruksjon**. Det måler avstand fra 20 og
forutsetter at 20 er referansen. Det ga tall for ni vindustørrelser, tallene var
riktige, og kurven så informativ ut — den var U-formet rundt 20, noe som ved
første øyekast ser ut som at 20 er et bunnpunkt. Det er det ikke. Det er
nullpunktet til en avstandsmåling.

Feilen ble oppdaget ved å **kjøre målet og se på resultatet**, ikke ved å lese
forslaget. Hverken den som bestilte eller den som skrev koden så det på papiret.

**2. Påstanden om to Prevents-punkter.** Senere samme dag kom instruksen: AD-20
har to Prevents-punkter som sier det samme, slett det ene. Det var ett. Kilden
var en **diff-visning**, der den gamle linjen står over den nye — den var lest
som to levende punkter i fila. Arbeidsøkta talte punktene i fila i stedet for å
gjøre som instruksen sa.

### Hva førte det til?

Målet ble byttet ut med to som er **iboende** og ikke forutsetter noe om 20:

| Metrikk | Egenskap |
|---|---|
| **Utslagsrate** | Hvor ofte sjekken gir noe annet enn 0, ved et gitt vindu. Sier noe om vinduet alene |
| **Nabostabilitet** | Hvor mange aksjedager som skifter verdi mellom *w* og *w*−5. Sier noe om hvor mye valget betyr i det området |
| ~~Avstand fra 20~~ | Relativ til tallet som skulle testes. Kan per konstruksjon ikke si om det tallet er spesielt |

Skillet er hele poenget: **de to første måler en egenskap ved vinduet, den
forkastede målte en egenskap ved forholdet til 20.** Et mål som har svaret
innebygd i referansepunktet sitt, kan ikke brukes til å prøve referansepunktet.

De nye målene ga et svar som det første aldri kunne gitt: utslagsraten er
monoton i begge vinduene, men i **motsatt retning** — bevegelse faller fra
37,0 % til 27,3 %, interesse stiger fra 14,1 % til 17,5 %. Og 20 er ikke et
optimum. Alt mellom 15 og 30 oppfører seg tilnærmet likt. Begrunnelsen for å
låse 20 ble derfor ikke «20 er best», men «20 ligger klar av det ustabile
området under 15». Det er en svakere påstand, og den er sann.

*Rettet 2026-09-23:* «monoton i begge vinduene» holder ikke. Regnet for hvert
vindu fra 5 til 65 er ingen av kurvene monoton. Det som står, er retningen over
hele spennet. Se rettingen i `malinger.md` §9, funn 1, og PRD-memloggen, linjen
«OPPFOERINGEN OM MONOTON UTSLAGSRATE (linje 280) HOLDER IKKE».

Påstanden om Prevents-punktene førte ikke til noe, nettopp fordi den ble
kontrollert. Den er ført som tilfelle 6 i registeret over.

### Refleksjon

De to henger sammen, og det er derfor de står i samme oppføring.

**Begge har en kilde som ser ut som en tilstand, men er en framstilling av en.**
En diff-visning er en framstilling av en fil — den viser den gamle og den nye
linjen samtidig, og fila har bare den nye. En avstandsmetrikk er en framstilling
av en parameter — den viser hvordan alt annet skiller seg fra 20, og sier
ingenting om 20. I begge tilfellene bærer framstillingen informasjon som ikke
finnes i det den framstiller.

Det er samme mekanisme som tilfelle 2 i registeret, der en `tail -14`-utskrift
ble lest som hele filen. Tiltaket derfra — *les hele filen, ikke utskriften av
den* — viser seg å gjelde bredere enn filer: **les tilstanden, ikke visningen av
den.**

**Men de skiller seg på ett punkt, og det er det nyttigste.** Tilfelle 6 ble
fanget av en kontroll som allerede var innarbeidet: økta sjekket fila. Målingen
ble ikke fanget av noen kontroll — den ble fanget av at noen så på resultatet og
syntes kurven var mistenkelig pen. Vi har en vane for det første og ingen for
det andre.

En metode kan ikke kontrolleres mot en kilde slik en påstand kan. Den må
kontrolleres mot **spørsmålet den skal svare på**, og det finnes ingen fil å
slå opp i. Det nærmeste vi kom en regel i dag var: *hva ville dette målet vist
hvis svaret var det motsatte?* Et mål som gir samme utslag uansett, måler ikke
det vi tror.

**Verdt å merke for rapporten:** det var den som bestilte målingen som stilte
spørsmålet skarpt nok til at feilen ble synlig — «er 20 et valg eller en
tilfeldighet» tåler ikke et svar som forutsetter 20. Et vagere spørsmål, som
«virker 20?», ville den forkastede metrikken besvart utmerket. Og feil.

### Git / dokumentasjon

Målingen: `malinger.md` §9, med det forkastede målet og begrunnelsen for å
forkaste det ført i paragrafen — ikke fjernet. `[FORELØPIG]` fjernet i
`signalberegning.py` og `prd.md` §4.7. PRD-en satt til `status: final` da alle
fire punktene i utgangsbetingelsen var innfridd.

Tilfelle 6 ført i registeret over. Arkitekturspinen `AD-20` står med ett
Prevents-punkt, som den alltid har gjort.

---

## 22.09.2026 – Databasevalget ble godtatt, og det var beskrivelsen som bar det

### Dato / deltaker(e)

2026-09-22, ettermiddag. Marian.

### Hva ble gjort eller foreslått?

SQLite-valget fra arkitekturfasen ble sendt faglærerstaben med spørsmål om det
er innenfor kravet, eller om en klient/server-database forventes. Svar kom samme
dag, fra **assisterende hjelpelærer** — ikke fra emneansvarlig.

### Hva førte det til?

Valget står. Forbeholdet i arkitekturspinen — «sendt faglærer 22.09, ubesvart;
kommer det et nei, byttes motoren» — er bortfalt og erstattet med svaret.

### Refleksjon

**Det som bar svaret var ikke at SQLite er enkelt.** Det var at bruken ble
beskrevet konkret: strukturert lagring over tid, relasjoner mellom data, joins,
migrasjoner og logging av KI-vurderinger.

Hjelpelæreren bruker **den samme oppramsingen tilbake** som begrunnelse for at
det er innenfor — «bruker dere SQLite som en ordentlig database, ikke bare som
enkel fillagring». Spørsmålet ble besvart slik det ble stilt. Hadde vi spurt
«holder det med SQLite?», ville svaret måttet vurdere verktøyet i seg selv. Vi
spurte om bruken, og fikk bruken vurdert.

Det er samme lærdom som EODHD-saken 21.09, fra motsatt kant: der handlet den om
at et svar ikke rekker lenger enn spørsmålet det besvarte. Her rekker svaret
nøyaktig så langt som beskrivelsen — og beskrivelsen var god fordi tallene og
kravene bak den allerede fantes i `malinger.md` og PRD-en.

**To begrensninger som ikke skal skrives bort.** Svaret kom ikke fra
emneansvarlig, og det sier selv «ut fra det vi vet nå». Det er et kvalifisert ja
fra en som ikke er endelig myndighet. Restrisikoen er liten, men den er ikke
null, og den står ført i arkitekturmemloggen.

### Git / dokumentasjon

Spinen `AD-4` har svaret ordrett med begge begrensningene. Deferred-raden «Om
SQLite godtas» er fjernet — den var utsatt, ikke lenger.

---

## 22.09.2026 – NFR-02: et krav som var riktig i utfall og feil i mekanisme

Femte krav truffet av FR-401-omskrivingen, og det eneste som overlevde alt vi
har av kontroller.

NFR-02 het «Brukeren venter aldri på en henting», og det var sant hele veien —
etter omskrivingen er det sannere enn før, siden webserveren nå aldri henter i
det hele tatt. Brødteksten lovet noe annet: *«Henting og KI-behandling skjer som
bakgrunnsoppgave […] Mens en henting pågår, vises siste kjente data.»* Den
mekanismen finnes ikke lenger, og en utvikler som oppfylte kravet ordrett ville
bygget en bakgrunnsjobb i webserveren — som `AD-10` forbyr.

**Kravet overlevde fem gjennomganger, en sjekkliste og en gjennomgangsport
fordi det var riktig i utfall.** Alt som kontrollerte det, kontrollerte
påstanden «venter brukeren?» — og svaret var nei, hver gang. Ingen leste det som
en påstand om *mekanisme* før en nedbryting skulle bygge etter det.

Funnet kom ikke fra en kontroll. Det kom fra å lese kravet med et annet
spørsmål: **hva ville en utvikler faktisk gjøre med denne setningen?** FR-402 og
FR-403 ble funnet ved å greppe på ordet «oppstart»; NFR-02 inneholder ikke det
ordet og ville aldri dukket opp i det søket.

Det er samme form som funnet om målingen tidligere samme dag: en kontroll som
sjekker om noe er sant, fanger ikke at det er sant av feil grunn. Vi har nå tre
eksempler på at riktig svar og riktig resonnement er to forskjellige ting — og
ingen rutine som skiller dem.

---

## 22.09.2026 – Formen var fullstendig, innholdet ikke

Flere innlimte instruksjoner ble kuttet underveis i løpet av dagen. To ble
fanget med én gang. Én ble ikke.

### Hva ble gjort eller foreslått?

De to som ble fanget, stoppet begge **der et nytt punkt skulle begynt** — «fordi
hentingen» midt i en begrunnelse, og et trinn 2 som aldri kom. Da var hullet
synlig: setningen manglet en slutt, og neste overskrift uteble.

Den tredje stoppet **inne i en liste som allerede var halvveis fylt ut.**
Spørsmålet gjaldt tidssone og hadde tre alternativer. Svaret behandlet
alternativ 1 ferdig, forkastet alternativ 2 med full begrunnelse, og endte så på
«Alternativ 3 ble forkastet fordi det gjør filnavn og».

### Hva førte det til?

`AD-20` i arkitekturspinen ble skrevet med ett forkastet alternativ i stedet for
to. Memloggen fikk samme mangel. Ingen av stedene sa at noe manglet — de så
fullstendige ut, fordi et avsnitt med ett forkastelsespunkt ikke *ser* ufullendt
ut.

Forkastelsen er nå ført, 17:14, merket i memloggen som noe som kom etter, med
grunnen til at den kom etter.

### Refleksjon

**Det som gjorde avkortingen usynlig, var at formen var fullstendig selv om
innholdet ikke var det.** De to første kuttene etterlot en setning uten slutt —
en formfeil, som er lett å se. Det tredje etterlot et velformet avsnitt som
manglet ett av tre punkter. Formen bar ingen spor av hullet.

Det er samme lærdom som `NFR-02` ga tidligere samme dag, fra en annen kant: der
var kravet riktig i utfall og feil i mekanisme, og alle kontrollene sjekket
utfallet. Her var teksten riktig i form og ufullstendig i innhold, og det finnes
ingen kontroll som leser form. I begge tilfellene besto noe en prøve som ikke
målte det som var galt.

**Den ble ikke oppdaget av noen kontroll.** Den ble oppdaget av at brukeren sa
fra om at innliming kuttes, og ba om en systematisk gjennomgang av alt som var
skrevet på grunnlag av innlimt tekst. Uten det ville `AD-20` stått med to av tre
alternativer behandlet på ubestemt tid — og forskjellen ville først dukket opp
den dagen noen lurte på hvorfor alternativ 3 ikke var vurdert.

**Tiltaket er en sluttmarkør.** Instruksjoner avsluttes nå med en linje som sier
at instruksjonen er slutt. Ser den ikke ut, er teksten avkortet, og arbeidet
stopper i stedet for å bli delvis utført. Det flytter kontrollen fra *å lese
innholdet og vurdere om det virker helt* — som ikke virket — til *å se etter én
bestemt linje*, som enten er der eller ikke er der.

Det er verdt å merke at tiltaket ikke oppdager hva som mangler. Det oppdager at
noe mangler, og det er nok: et arbeid som stopper, kan gjenopptas. Et arbeid som
fortsetter med et hull, fører hullet videre inn i dokumentene.

### Git / dokumentasjon

`ARCHITECTURE-SPINE.md` `AD-20` har nå begge forkastelsene. Memloggen fører den
sene oppføringen som egen linje med tidsstempel og med grunnen til at den kom
etter — loggen er append-only, så den gamle rekkefølgen står.

---

## 22.09.2026 – Mangelen ble funnet i vårt eget brev, ikke i et svar

Forespørselen til Euronext 21.09 ba om fire ting: Retrieval, Storage, Display og
Source code. Den nevnte ikke at prosjektet sender meldingstitler og -tekst til en
tredjeparts språkmodell — og vilkårene forbyr uttrykkelig å «otherwise transfer
any of the Content to any third person». Purringen 22.09 dekker begge deler.

**Mangelen ble ikke funnet ved å lese et svar.** Svaret er ikke kommet. Den ble
funnet ved å lese vårt eget brev og spørre hva det faktisk ba om — og se at
lista over fire ting ikke inneholdt den ene handlingen vilkårene navngir.

Det er samme huskeregel som EODHD-saken ga 21.09: *et svar rekker ikke lenger
enn spørsmålet det besvarte.* Der ble regelen lært av et svar som dekket mindre
enn vi først leste det som. Her er den brukt **på forhånd** — på vårt eget
spørsmål, før svaret finnes, mens det ennå går an å utvide det.

Verdt å merke: regelen er nyttigst før svaret kommer. Brukt etterpå forteller den
bare hva vi ikke fikk vite. Brukt før, endrer den hva vi spør om.

---

## 22.09.2026 – En beslutning som overlevde at grunnen falt bort

`AD-17` sier at hentekommandoen skriver dagens vurdering i samme kjøring. Den
ble tatt tidlig 22.09 med to begrunnelser. Begge viste seg å ikke holde.

### Hva som falt

**«Kravet sier automatisk.»** Den hvilte på FR-408s ordlyd — «Lagringen skjer
automatisk, fra første kjøring». Men den ordlyden var selv en rest fra modellen
der applikasjonen hentet ved oppstart, og da FR-401 ble skrevet om samme dag,
ble begrunnelsen sirkulær: AD-17 begrunnet seg med et krav som beskrev en
verden FR-401 nettopp hadde avskaffet.

**«En dag ingen åpner siden, blir aldri lagret.»** Denne var verre, og den falt
av en annen grunn: **den rammer AD-17s egen løsning like hardt.** En dag ingen
kjører hentekommandoen, blir heller ikke lagret. Argumentet skilte ikke
alternativene fra hverandre — det beskrev en egenskap alle tre delte, og ble
likevel brukt til å forkaste ett av dem.

### Hvorfor konklusjonen likevel står

Den nye begrunnelsen kommer fra `AD-5`: `erstatt_serie` bytter ut **hele**
symbolets serie ved hver henting. Vurderingen regnes av kursene som lå der da.
Skrives den et annet sted eller på et annet tidspunkt, kan grunnlaget være
byttet ut — og da lagrer den ikke lenger «hva løsningen mente om *disse*
dataene».

Det argumentet **skiller** alternativene, fordi det handler om hvilket grunnlag
vurderingen regnes av, ikke om hvem som må huske noe.

### Forskjellen mellom å overleve og å bli reddet

Dette er poenget som er verdt plass i rapporten.

Den enkle veien var å skrive om FR-408 slik at «automatisk» igjen betydde noe
som passet, og la AD-17 stå urørt. Konklusjonen ville vært den samme, og ingen
ville sett noe. **Det ville vært å redde beslutningen** — å justere premisset
til det bar vekten det allerede var pålagt.

Det som ble gjort i stedet: begrunnelsen ble prøvd på nytt fra en annen kant, og
den holdt. Forskjellen er ikke synlig i resultatet — AD-17 sier det samme nå som
før — men den er synlig i **hvorfor**, og den gamle begrunnelsen står bevart og
datert i spinen så forskjellen kan leses.

En beslutning som overlever at begrunnelsen faller, er sterkere enn før. En
beslutning som får begrunnelsen justert til å passe, er svakere, og ser
identisk ut.

### Hullet som ble avgjort i stedet for å bli lappet

Underveis viste det seg at `AD-7` og `FR-403` er i strid: kursserien etterfylles
etter dager uten kjøring, men `skriv` avviser enhver dato som ikke er
inneværende børsdag, så vurderingene kan ikke.

**Det er ikke en defekt.** En kurs for 12.09 er den samme uansett når den
hentes. En vurdering er det ikke — en vurdering skrevet i dag for 12.09 ville
vært dagens parametres svar, ikke datidens, og det er nettopp det FR-408 finnes
for å hindre. En dag ingen kjørte kommandoen, sa løsningen ingenting.

Det som manglet, var at dette sto noe sted. Nå gjør det det, og `FR-409` krever
at dagen vises som «ingen vurdering — kommandoen ble ikke kjørt denne dagen» i
stedet for som en tom rad. Ellers blir et hull i vår egen drift umulig å skille
fra en dag uten utslag — det første er en mangel, det andre er et funn.

### To rettelser fra samme kontroll

**F8.** `epics.md` sa at søk etter forbeholdstekst ga «null treff».
`src/templates/index.html:108` sier «ikke om aksjen bør kjøpes eller selges».
Søket lette etter fire ordformer, og ingen av dem står der. **Et tomt søk
beviser at ordene ikke er der, ikke at saken ikke er der.**

**F4.** `epics.md` førte FR-103 på commit `706720f`. Den commiten hadde
`Retningsvisning("Opp", "↑", "opp")` — nøyaktig oversettelsen kravet forbyr.
**Det er mulig å føre et krav på commiten som brøt det**, hvis man leser
filnavnet og ikke diffen.

---

## 22.09.2026 – Formiddagen: en teller, et bortkastet kall, og en feil beviset ikke kunne nå

Kvotetelleren sto på 20 av 20, datert i går, klokka 08:32 UTC. Den late
nullstillingen — at telleren ruller ved første betalbare kall og ikke ved
midnatt — sto allerede dokumentert i `malinger.md` §7.1, med sitat fra EODHD.
Jeg brukte likevel et API-kall på å finne det ut. **Forsiktigheten var riktig,
metoden ikke:** svaret var gratis å lese, og kvoten er 20 i døgnet.

Senere samme formiddag ble sorteringsfeilen i `nyeste_snapshot` funnet — ved å
lese koden *etter* at rettingen var bevist mot ekte filer. Beviset holdt: appen
valgte riktig fil. Feilen lå i tiebreaket ved lik dato, som de ekte filene aldri
utløste. **En retting som virker, er ikke det samme som en feil man har
forstått.**

---

## 22.09.2026 – Kontrollen: seks feil som alle var sanne om en delmengde

Fire uavhengige lenser gikk gjennom alt som ble endret i løpet av dagen. 35
funn.

*Rettet 2026-09-23:* 35 er summen av det lensene oppga. Telles samme feil én
gang, også når to lenser fant den, er det **31**. Hvordan det er telt, står i
`docs/kontroll-2026-09-22.md`.

Seks av dem hadde samme form: **en korrekt observasjon av en delmengde, skrevet
ned som en påstand om helheten.** `tags` var tom — i artikkel 1, av ti.
Tegnspennet var 394–3 131 — i de tre første. «Null treff på forbeholdstekst» —
for fire bestemte ordformer.

Ingen av dem ble funnet ved å lese teksten på nytt, for teksten er velformet og
den underliggende observasjonen er sann. Det som fant dem, var å spørre **hva
påstanden ble lest av.** Ikke «stemmer dette?», men «hvor mye ble faktisk sett
på?».

---

## 22.09.2026 – Leveranselista kan ikke kontrolleres mot en kilde

`docs/innlevering.md` ble bygget på kilder i stedet for hukommelse. Underveis
kom funnet som betyr mest: **alt vi vet om hva som skal leveres, kommer fra
e-post og samtaler.** Det finnes ingen eksamenstekst, oppgavetekst eller
Canvas-materiale gjengitt noe sted i repoet.

Konsekvensen er konkret: lista kan ikke etterprøves mot et dokument — bare mot
svar vi ber om. Derfor står seks punkter under «Antatt, ikke bekreftet», blant
dem begge datoene og spørsmålet om PRD og arkitekturdokument i det hele tatt er
innleveringskrav.

---

## 22.09.2026 – Gjennomgangsporten: lesere som ikke hadde skrevet det

Tre uavhengige lenser gikk gjennom arkitekturspinen, hver i sitt eget
kontekstvindu. De fant hver sin ting økta som skrev den, hadde snakket seg forbi:

- en **ambisjon skrevet i beskrivende form** — lagtabellen sa at `kursdata.py`
  ikke rører I/O, mens fila leser fil og globber katalog
- **FR-301..303 som var helt taus** — en tredje nettkilde og et eid datasett
  uten port, ikke i `binds`, ikke i kartet, ikke i Deferred
- **AD-2 som ikke kunne overleve sine egne krav** — «eneste sted `requests`
  brukes» holder ikke sammen med FR-404 og FR-301

Ingen av dem ble funnet ved å lese dokumentet én gang til. De ble funnet av
lesere som ikke hadde skrevet det — og det er hele grunnen til at porten kjøres
i egne kontekstvinduer.

---

## 22.09.2026 – En ren kontroll, og grensen skrevet ned samtidig

`local-tests/` ble kontrollert for lekkede API-nøkler. Utfallet var rent: alle
tre skriptene leser nøkkelen fra `.env`, katalogen er gitignorert, og et søk
gjennom alle 138 commits i alle grener fant **null** stier under `local-tests/`
og ingen treff på nøkkelmønsteret.

**Poenget er ikke at kontrollen var ren. Det er at renheten er avgrenset.**
Søket dekket ett mønster — `api_token=` etterfulgt av en verdi — altså den
formen disse tre skriptene faktisk bruker. En nøkkel som hadde ligget som
`KEY = "..."` eller i en JSON-verdi, ville ikke nødvendigvis truffet. Og
`git rev-list` ser bare dette repoet: en nøkkel limt inn i en chatlogg, et
skjermbilde eller en e-post er usynlig for den.

Det er **samme form som funn F8** tidligere i dag, der «null treff» på fire
søkeord ble skrevet ned som at teksten ikke fantes. Forskjellen er når grensen
kom: F8 ble funnet av en kontroll i etterkant, mens denne står i svaret fra
første stund.

Det er billigere å skrive ned hva et søk *ikke* dekket, enn å oppdage det
senere — og det er den eneste forskjellen mellom de to tilfellene. Metoden er
like begrenset begge steder.

---

## 23.09.2026 – Et anslag som pekte feil vei

Rettingsplanen 22.09 mente at lens 3 hadde overtelt, og anslo «12–13
distinkte» mot lensens 18. Da funnene ble telt 23.09, var alle 18 distinkte.
Dobbelttellingen var reell, men den lå **mellom** lensene, ikke i lens 3.
Totalen ble 31 av 35.

Anslaget var ikke bare unøyaktig, det pekte på feil sted. Det er samme mønster
som kontrollen 22.09 fant seks ganger: en påstand om helheten, skrevet uten å
se på helheten. Denne gangen sto den i selve rettingsplanen.

---

## 23.09.2026 – To «krav» som ikke står på emnesiden

Dockerfile og database har styrt planleggingen i tre dager. De var de to første
beslutningene i arkitekturfasen (åpent punkt 17 og 18), og `docs/innlevering.md`
kalte Dockerfilen «halve innleveringen». Hjelpelærer svarte 23.09: «Det står
derimot ikke på emnesiden jeg har tilgjengelig at Dockerfile eller en bestemt
type database er et eksplisitt leveransekrav.»

Begge kom fra samtaler med faglærer 21.09, og vi førte dem som krav uten å ha
kilden. Denne loggen sa det allerede 22.09, i oppføringen «Leveranselista kan
ikke kontrolleres mot en kilde»: «alt vi vet om hva som skal leveres, kommer fra
e-post og samtaler». *Rettet 2026-09-23. Det har `innlevering.md` aldri gjort —
`git log -S` finner ingen commit med formuleringen i den fila. Feilen kom fra en
innlimt instruksjon, og økta skrev den inn uten å slå den opp. Regel 3 i
`CLAUDE.md` er utvidet etter dette.* Det var riktig observert og ble likevel ikke
fulgt. Dette er det første svaret som viser hva det kostet.

Begge gjøres likevel. Databasen er begrunnet i kravene selv, og sensor må kunne
kjøre løsningen. Men de er nå ført som det de er: sagt i samtale, ikke
bekreftet på emnesiden. Og den emnesiden vi faktisk hadde tilgang til, sier noe
vi ikke hadde lest: kvalitetssikringen av koden hører til de 70 prosentene.

---

## 23.09.2026 – Prioriteringen etter svaret: samme produkt, annen rekkefølge

To «krav» vi planla etter i tre dager, sto ikke på emnesiden. Det endret ikke
hva vi bygger, men det endret rekkefølgen. Og det viste at «synlig og
dokumentert prosess» er det som faktisk vurderes, og at kontrollrapportene,
mutanttestene og memloggene hører til de 70 prosentene, ikke bare de 30.

Rekkefølgen vi valgte:

1. **Virke først.** Epic 1, 2 og 3: at noen utenfor gruppen kan kjøre
   `docker run`, hente kurser og se begge skjermbildene med ekte data.
2. **Design er ikke etterarbeid.** `[CU] bmad-ux` kjøres sent, som en
   gjennomgang av de to skjermbildene som finnes (story 8.2).
3. **Brukertesten tidlig**, rett etter Epic 2 (story 8.1). Det er den
   billigste tilbakemeldingen på designet som finnes, og den avgjør om FR-706
   faktisk forklarer.
4. **Ingen utvidelse av omfanget.** Sier Euronext nei, er applikasjonen kurser,
   signal og forklaring — et helt produkt, som skal være utmerket, ikke et
   halvferdig større produkt.
5. **Forbedringer ut over v1** tas først når alt over er kontrollert og virker.

---

## 23.09.2026 – Et bredt utslag er ikke et bevis

Den første transaksjonsmutanten i story 1.3 fjernet `BEGIN`, men beholdt
`COMMIT`. 17 tester feilet, men alle på «no transaction is active» — altså av
feil grunn. Den beviste ingenting om transaksjonen. Mutanten ble forkastet og
laget på nytt, med autocommit per setning. Da feilet nøyaktig én test, den som
er skrevet for feilen: serien ble `[17.09, 21.09]`. At mange tester feiler, sier
ikke hva som ble prøvd. Det er *hvilken* test som feiler, og hvorfor, som sier
det. Ført i `f4fada0` og i arkitekturmemloggen.

---

## 23.09.2026 – En regel uten grunn er ikke en grunn

Før story 1.2 ble det spurt om `Kursrad.dato` skulle være tekst eller `date`. Det
eneste som talte for tekst, var spinens konvensjonsrad: «Datoer | `YYYY-MM-DD`
som tekst». Raden oppga ingen begrunnelse, og da den ble lett etter, fantes
ingen: JSON og SQLite håndteres i adapteren, og kjernen parset allerede teksten
til `date`. Byttet til `date`, og konvensjonsraden ble rettet (`6abec50`). En
regel som står skrevet, ser ut som en beslutning, selv når ingen har tatt den.

---

## 23.09.2026 – Et brudd som er navngitt

Valg b i story 1.2 ga to porter for ett datasett, `Kurskilde` og `Kurslager`, fra
1.2 til 1.4. Det bryter AD-3, og det ble sagt høyt. Bruddet står i docstringen
til `kursdata.py`, og en test (`TestKurskildeErPaaVeiUt`) hindrer at nye moduler
tar `Kurskilde` i bruk, så bruddet ikke vokser mens det varer. Det lukkes i 1.4c.
Forskjellen fra et brudd som bare finnes, er at dette har en grense, en eier og
en slutt, og at den som leser koden får vite det uten å måtte oppdage det selv.

---

## 23.09.2026 – Regler som bare fantes i ett minne

Fire regler lå som minnefiler på én maskin og ble aldri sett av Joakims økter:
siter bare det du har lest, tall som spriker, diff etter omskriving, og PRD-en i
samme mappe. De ble tatt inn i `CLAUDE.md` (`5420595`), sammen med ti andre som
hadde vært i bruk. Regler som ikke ligger i repoet, er ikke prosjektets regler.
De er én økts vaner. Én minnefil var dessuten foreldet og ble merket slik, ikke
slettet.

---

## 23.09.2026 – Kvoten brukt opp med vilje

Dagskvoten brukes eller forsvinner. Én måling kunne bare gjøres ved å bruke hele
kvoten: hva skjer med kall nummer 21? Svaret var at kallet lyktes og trakk stille
fra bonuskvoten, 485 → 484 (`malinger.md` §11, `80586a6`). Det endret en føring
i Epic 2 (`f7f7f8c`): hentekommandoen skal *nekte* å hente to ganger samme
børsdag, fordi det ellers ikke stopper noe sted. Samme kveld viste den gratis
sammenlikningen med gårsdagens bilde at siste rad kan bli korrigert i etterkant.
Det var ikke det målingen skulle finne, men den fant det fordi dataene lå der.

---

## 23.09.2026 – En beslutning som mistet grunnen sin samme dag

21.09 besluttet vi å fortsette hentingen fra NewsWeb mens Euronext ikke hadde
svart. Grunnen var at en stopp «ville lammet meldingsdelen i den uken det er tid
til å bygge den». 23.09 endret planen seg: Epic 1–3 først, meldingsdelen venter,
og plan B for KI trenger ikke NewsWeb. Grunnen falt bort samme dag, men
beslutningen ble stående til en gjennomgang tok den opp. Da ble den tatt opp på
nytt i stedet for å bli liggende: det hentes ikke fra NewsWeb før Euronext har
svart.

Oppslaget viste noe mer: beslutningen var aldri satt ut i livet. Siste henting
var 21.09 kl. 17:42, før forbudet var lest, og det er ikke hentet etterpå.
Kontrollert på gruppens maskiner 23.09. 21.09 sto det: «Kommer det et nei 28.09,
har vi hentet i en uke uten hjemmel». Det har ikke skjedd. Beslutningen var
skrevet ned som et valg, men ble ikke utført. Det er samme mekanisme som
memloggen beskrev 20.09: når et premiss byttes, må det som hang på det, gås
gjennom ett for ett.

---

## 23.09.2026 – En instruksjon er en påstand

Kvelden gikk til kontroller, og de fant noe begge veier.

Instruksjonene fant hull i koden og i repoet. Rå EODHD-verdier hadde stått
offentlig siden 20.09 (DNO), 21.09 (Aker BP) og 23.09 (MOWI og en hel rad fra
`/api/eod`). De er byttet med tall vi har regnet ut selv (`0ccb415`).
Nettsperren hadde to hull, en proxy på loopback og DNS-oppslag. Begge er tettet,
og hver sperre er prøvd med en mutant (`982b216`). `Kursrad` slapp gjennom NaN
og uendelig (`60f2f2b`).

Økta fant feil og mangler i instruksjonene. En instruksjon sa at kontrollen
20.09 «stemte». Den hadde sett etter rålinjer og JSON-blokker, og DNOs
sluttkurs lå der allerede. Instruksjonen om NaN nevnte ikke at uendelig også ble
lagret, av begge lagrene. Av fire funn fra kodegjennomgangen var ett verre enn
beskrevet (en `COMMIT` i migrasjonsfila, med en feilmelding som sa «rullet
tilbake»), og ett trengte trigger på både `INSERT` og `UPDATE` (`c569831`).
*Rettet 2026-09-24:* det var fem funn, ikke fire. Fire står som forutsetninger
før neste migrasjon (story 1.6), og ett står under story 2.2 (`c569831`).
Feilen kom fra en innlimt instruksjon.

Lærdommen er at en instruksjon er en påstand, ikke et oppslag. Den kan være
riktig i retning og feil i detalj, akkurat som en rådgivningsøkt. Derfor er
regel 3 utvidet til å gjelde innlimte instruksjoner (`930f522`).

Og en kontroll beviser bare det den ser etter. Kontrollen 20.09 så ikke etter
enkeltverdier, og nettsperren var testet, men ikke med proxy. Begge besto en
prøve som ikke målte det som var galt.

---

## 24.09.2026 – Oppslaget fant feilene instruksjonene hadde

Instruksjonene skrives i en egen økt som leser en kopi av repoet, men ikke
skriver til det. Flere av dem hadde feil som et oppslag fant før noe ble
skrevet:

- Instruksjonen sa at datoen skulle parses strengt med `strptime("%Y-%m-%d")`.
  Oppslaget fant at den godtar «2026-9-1» (`c409b0a`).
- Instruksjonen sa at kalltallet for `/api/news` skulle rettes fra 10 til 5 per
  ticker. Oppslaget fant at `malinger.md` §7.2 med vilje ikke hadde rettet det,
  fordi bare én ticker er målt.
- Instruksjonen sa at «rundt 15» meldingstitler sto ordrett. Oppslaget fant 13.
- Instruksjonen sa at memloggene skrives bare gjennom skriptet (regel 5).
  Oppslaget fant at regel 5 bare sier append-only (`73060d9`).
- Instruksjonen sa at `-v3` ikke fantes. Forhåndskontrollen fant at den gjorde
  det, og instruksjonen stoppet i steg 0.
- README-instruksjonen tok bort kommaet etter «(`data/`)» (`262f122`).

Tre rettelser gjaldt feil fra våre egne instruksjoner dagen før: «fire funn» var
fem (`6f7abcd`), og kontrollpunktene i 1.6 om 23:30 og «gårsdagens dato» testet
feil ting (`b8fc2b0`).

Lærdommen er den samme som 23.09, men nå med en mekanisme: en instruksjon som
har en forhåndskontroll og en hash å treffe, stopper seg selv når den ikke
stemmer med repoet.

---

## 24.09.2026 – Økta tok også feil

Økta meldte at `epics.md` manglet et `updated`-felt. `grep` hadde skrevet ut
linjen uten filnavn, og feltet sto i arkitekturmemloggen. Den skrev «to» titler
i `begrunnelser.md` der det var fire (rettet i `9d565ee`). Den første
omskrivingen av regel 5 delte en kodebit over to linjer. Og den la inn kommaet
på egen hånd, selv om instruksjonen sa ordrett. Det ble tatt ut før commit og
lagt inn igjen etter beskjed (`262f122`).

Det økta sier, er også en påstand som må slås opp. Utskriften fra et verktøy må
leses med konteksten, som filnavnet, og ikke bare linjen.

---

## 24.09.2026 – Gjennomgangen fant det testene ikke så etter

Story 1.4a ble bygget med `bmad-build`, og testsettet gikk fra 285 til 377
(`04933f6`). Mutanten fra «Ville feilet hvis» ble fanget av tre tester, og tre
mutanter til for beslutningene ble fanget av 1, 22 og 6. Likevel fant de tre
gjennomgangene et krasj. En verdi i `serier` som ikke var en liste, stoppet hele
leseren, så alle 15 symbolene gikk tapt, ikke bare det ene. Det bryter AD-15.
Matrisen dekket rader, ikke serier.

Testene prøver matrisen vi skrev. Gjennomgangen finner formene vi ikke tenkte
på.

---

## 24.09.2026 – Briefen var aldri godkjent

I fire dager kalte `innlevering.md`, refleksjonsloggen og PRD-memloggen
tilbakemeldingen fra faglærer 20.09 en godkjenning. Den var et svar på et
spørsmål fra gruppen (`cf8537f`). Samme dag ble det klart at arbeidskravet er på
1–2 sider, mens vi hadde ført «Formatkrav: ingen».

«Dette ser veldig bra ut» er ikke «godkjent», og at formatet «ser fint ut», er
ikke det samme som at det ikke finnes krav. Et svar føres sammen med spørsmålet
det svarte på.

---

## 24.09.2026 – Å korte er ikke nøytralt

Versjon 2 av briefen hadde setningen «En kjøring 21.09 mot det samme
finansselskapet ga samme mønster, denne gangen med tidsstempel og rådata bak»,
lagt inn med vilje i `fc8edc2`. Da briefen ble kortet til to sider i versjon 3,
forsvant den. Påstanden om «flertallet» hvilte da bare på testen 17.09, som ikke
har tall (`malinger.md` §0). Det ble rettet i versjon 5 (`16e6f23`) og i
`begrunnelser.md` §1 (`ca6279e`).

Det som kuttes først, er ofte forbeholdene, fordi de ser ut som fyll. Etter en
korting leses hver påstand mot kilden på nytt, ikke bare lengden.

---

## 24.09.2026 – Den lange briefen under et annet navn

Versjon 3 flyttet hele versjon 2 til `product-brief-tillegg.md` og lenket til den
fra briefen (`783644a`). Tillegget ble fjernet igjen i versjon 4 (`85eee2b`),
fordi det var den lange briefen under et annet navn. Versjon 2 ligger uendret i
taggen `arbeidskrav-product-brief-v2`. Det som bare sto i briefen, står nå i
`begrunnelser.md` §12 (`551f28a`).

En kortversjon som lenker til langversjonen, er ikke kortet. Å bevare noe er
ikke det samme som å levere det, og det som skal bevares, har et sted fra før.

---

## 24.09.2026 – Fem tagger på én kveld

Briefen ble tagget fem ganger mellom 21:46 og 23:14:

| Tag | Klokkeslett | Hva som endret seg |
|---|---|---|
| `arbeidskrav-product-brief` | 21:46 | Første låsing |
| `-v2` | 21:58 | Frontmatter |
| `-v3` | 22:54 | Kortet til to sider |
| `-v4` | 23:07 | Uten tillegget |
| `-v5` | 23:14 | Én setning rettet |

Hver tag kom fordi noe i det låste innholdet endret seg etterpå. Taggene ble
aldri flyttet, så historikken er lesbar. Likevel var det fem låsinger for én
leveranse.

Vi låste før innholdet var avklart. Frist, lengdekrav og form skal være på
bordet før første tag.

---

## 24.09.2026 – Kvote brukt på et åpent spørsmål

Klokka 21:31 ble dagens ubrukte kvote brukt på åpent punkt 23 (`eabb21c`).
Kjøringen trakk nøyaktig 15 kall. Alle 15 seriene hadde en rad for 24.09, mens
hentingen 23.09 kl. 19:04 ikke hadde raden for 23.09. På de 3 720 felles
aksjedagene var det null endringer.

Målingen sier at raden fantes klokka 21:31, ikke når den kom. Punktet er snevret
inn, ikke lukket, og det står slik i `prd.md`.

---

## 24.09.2026 – Fire regler, hver med et tilfelle bak

Regel 16 kom fordi MOWI-verdiene ble skrevet inn etter at `CLAUDE.md` fantes
(`19de09e`). Regel 17 kom da briefen ble levert som arbeidskrav (`7c20365`).
Regel 18, at hver instruksjon lagres ordrett, kom fordi emnesiden krever
dokumentasjon av hvordan KI ble brukt, og instruksjonene er promptene
(`d244e65`). Regel 19 kom fordi dokumentlista i README-en sto uendret fra 21.09
(`05d20f5`, 25.09 kl. 00:01). Regel 5 fikk en advarsel om `memlog.py` etter at
en instruksjon påsto noe regelen ikke sa (`73060d9`).

Hver regel har et tilfelle bak seg, slik det ble sagt 23.09: en regel uten grunn
er ikke en grunn.

---

## 25.09.2026 – Rekkefølgen i BMAD, og to avvik vi valgte

Planleggingen fulgte rekkefølgen i `_bmad/bmm/module-help.csv`:

| Steg | Dato |
|---|---|
| Briefen | 20.09 (`50d72d1`) |
| PRD-en | fra 20.09 (`640c5d1`) |
| Arkitekturen | 22.09 (`7e3ed6f`) |
| Epics og stories, sluttkontroll | 22.09, sluttkontrollen 24.09 (`0c4165d`) |
| Sprintplanleggingen | 24.09 (`4734aaf`) |

Byggingen skjer nå story for story med `bmad-build`, etter sprintstatusen. To
steder gikk vi bort fra rekkefølgen.

**Avvik 1, kode før planen.** Hentingen, signalberegningen og meldingsfilteret
ble bygget 20.09, og markedsoversikten, aksjedetaljen og grafen 21.09. Alt dette
var før arkitekturen. Spinen førte koden inn som `ADOPTED`, med commit og dato i
«Opphav» (AD-1, AD-2, AD-8, AD-13, AD-14 og AD-15). Koden ga også målingene
PRD-en bygger på. Signaltesten mot 199 handelsdager kjørte
`src/signalberegning.py` uendret og låste terskel, volumfaktor og nøytralsone
(`malinger.md` §7.4).

Avviket kostet ryddearbeid. Kursdataene hadde to porter fra 1.2 til 1.4c, noe
som bryter AD-3, og portmodulen `kursdata.py` gjør I/O til 1.5. Til gjengjeld
hvilte parametrene på målinger, ikke på antakelser, før planen ble skrevet.

**Avvik 2, UX sent med vilje.** `bmad-ux` er valgfritt i BMAD og ble ikke kjørt
før arkitekturen, fordi kravene til skjermbildene allerede sto som vanlige krav i
PRD-en (PRD-memloggen 22.09). Oppfølgingen 23.09 (`0de0f17`) gjorde steget til
story 8.2, en gjennomgang av de to skjermbildene etter brukertesten 8.1. Prisen
er at skjermbildene ikke ble designet på forhånd og kan måtte endres etter 8.2.
Gevinsten er at gjennomgangen ser skjermbilder som finnes, ikke skisser.

Rådet sa først at UX-steget var «hoppet over». Det var halvt riktig: `epics.md`
sier selv at steget ble hoppet over før arkitekturen. Men et oppslag viste at det
var planlagt som 8.2. Det rådet sa, gjaldt beslutningen fra 22.09 og ikke
oppfølgingen dagen etter.

Et avvik fra metoden er forsvarlig når det er valgt og skrevet ned, med hva det
koster, og ikke når det bare har skjedd. Begge avvikene står der de ble valgt:
det første i spinens «Opphav», det andre i PRD-memloggen og i `epics.md`.

*Rettet 2026-09-25:* det var tre avvik, ikke to. Storyene 1.1–1.3 ble bygget 23.09
(`57a83c5`, `a796214`, `f4fada0`), før sluttkontrollen av epics og
sprintplanleggingen 24.09. Commiten for sprintplanleggingen sier det selv:
«steg 4 og sprint planning kjoert etter 1.1-1.3» (`4734aaf`). BMAD vil ha
sprintplanleggingen før byggingen. Det er samme mønster som avvik 1: byggingen
gikk foran planen. Fra 1.4a følger byggingen sprintstatusen.

---

## 25.09.2026 – Felles arbeid, felles commits

Vi diskuterer og avgjør arbeidet sammen, og det meste skrives inn på én maskin.
Git fører hver commit på den som committer. Derfor sto nesten hele historikken
på én av oss, også det vi hadde gjort sammen.

Fra i dag får felles commits en linje `Co-authored-by` for den som ikke
committet (regel 20 i `CLAUDE.md`). Linjen betyr at begge har vært med på det
som committes. Det som gjøres alene, får den ikke. Commitene før 25.09 har ikke
linjen, og historikken skrives ikke om.

Den som committer, er ikke alltid den som har bidratt. Git viser bare den som
committer, så felles arbeid må merkes i selve commiten.

---

## 25.09.2026 – KI-en skal ikke følge filteret

Vi vurderte å la KI-laget vurdere det filteret til enhver tid viser, Anbefalt,
Alle eller et utvalg vi setter sammen selv, og å la en knapp lage en ny
forklaring når den trykkes. Innvendingene kom fra rådet, med henvisning til
PRD-en og arkitekturen. Vi forkastet forslaget av tre grunner:

- Prompten er kalibrert for én kategori. FR-502 sender med vilje ikke andre
  kategorier til KI-laget, fordi et sikkert svar fra en modell utenfor sitt
  område er verre enn ingen vurdering.
- Modellen kalles i hentekommandoen, ikke fra nettsiden (AD-2, AD-17). Et
  filtervalg som ga nye vurderinger, ville fått brukeren til å vente (NFR-02).
- Mengden KI-laget vurderer, må ligge fast. Ellers kan vi ikke sammenligne KI
  på og av (FR-602), og ikke vise hva KI-en bidro med.

Det vi beholdt: filteret styrer bare visningen, en teller viser hvor mye som er
skjult og hvorfor, og «Vis forklaring» viser en tekst som er laget på forhånd.

Det brukeren velger å se, er et visningsvalg, ikke en ny oppgave for modellen.

---

## 25.09.2026 – Lik på ekte data, ulik på data vi ikke har

Story 1.4b flyttet signalberegningen, markedsoversikten, aksjedetaljen og
grafen fra EODHDs `dict` til `Kursrad` (`c5efd05`, PR #1). Kvalitetssikringen
hadde fire lag:

| Lag | Utfall |
|---|---|
| Testsettet | 378 før, 408 etter, grønt lokalt og på GitHub |
| Kontrollregning på det låste øyeblikksbildet fra 24.09, før og etter | 15 av 15 rader, 15 av 15 detaljer og 16 av 16 sider like |
| Seks mutanter som bytter `justert_slutt` og `slutt` | alle fanget, av 1 til 4 tester hver |
| Tre gjennomganger av diffen | 11 funn: 5 rettet, 6 avvist med begrunnelse i triageloggen |

Kontrollregningen ble kjørt før første kodeendring, og i repoet står bare
antallene (regel 16).

De tre gjennomgangene var KI-agenter i bmad-build, som leste diffen hver for
seg. Vår del var å kreve kontrollregningen før koden ble endret, å godkjenne
planen og å si ja til flettingen.

Gjennomgangene fant en endring i oppførselen som verken testene eller
kontrollregningen kunne se. Når `hentet` i øyeblikksbildet ikke kan leses,
gjør `SnapshotLeser` hele bildet manglende (1.4a). Før 1.4b viste appen
kursene likevel. Nå sier forsiden «Ingen kursdata funnet i data/», og
detaljsidene gir 404. Det låste øyeblikksbildet har `hentet` med tidssone, så
kontrollregningen gikk gjennom uten å treffe tilfellet. Endringen er låst med
en test og ført i `deferred-work.md` (`299cf1e`).

Følgen ble først beskrevet feil. To av gjennomgangene, og triageloggen etter
dem, sa at alle aksjene ville stå under «Uten data». Testen som skulle låse
oppførselen, viste noe annet: fotnoten ligger inne i `{% if rader %}` og vises
aldri når det ikke finnes rader.

En kontrollregning på ekte data viser at ingenting endret seg for dataene vi
har. Om data vi ikke har, sier den ingenting. Det var gjennomgangen som fant
tilfellet, og først testen viste hva som faktisk skjer.

---

## 25.09.2026 – En test for en dag som ikke har kommet

Story 1.4c fjernet den gamle porten `Kurskilde`, så kursdataene har én port
(AD-3), og forsiden viser nå når dataene ble hentet, i norsk tid (`a91ef79`,
PR #2). Testene gikk fra 408 til 416. Uten tidsstemplene ga kontrollregningen på
det låste øyeblikksbildet fra 24.09 15 av 15 rader, 15 av 15 detaljer og 15 av
16 sider like. Alle fire mutantene ble fanget. Gjennomgangen ga 12 funn: 2
rettet før flettingen, 1 etter, 1 utsatt og 8 avvist.

**Vintertiden.** Sommertiden slutter 25.10, og demonstrasjonen er anslått til
uke 45. Kode som legger til to timer fast, viser riktig tid i dag og feil tid på
demonstrasjonen. Tester med tider fra september ser ikke forskjellen. Planen for
storyen testet ikke vintertid. Rådet pekte på det, og før byggingen la vi inn en
test med en tid fra november og en mutant med fast +2 timer. Tre tester fanget
mutanten.

**Et kriterium skrevet før byggingen.** Vi hadde krevd at bare tidsstemplene
skulle endre seg. Uten tidsstemplene var likevel én av 16 sider ulik: forsiden
hadde fått en CSS-regel for radens tidsstempel. Regelen kom fra et funn i
gjennomgangen, fordi radens tid arvet skriftvekten til selskapsnavnet. Økta
endret ikke sammenligningen etter at den var kjørt. Den la forskjellen fram og
spurte om den skulle telle som godkjent. Vi godtok regelen som en del av
endringen av tidsstemplene, og det står i commit-meldingen. Kriteriet gjorde
forskjellen synlig. Om den var ufarlig, var det vi som måtte avgjøre.

**Et krav som ble fulgt.** FR-101 sier at en rad med eldre tidsstempel enn det
nyeste viser sitt eget. Med én fersk rad og fjorten foreldede viser da de
fjorten samme tid som siden, og den ferske viser ingen. En av gjennomgangene
fant det. Koden gjør det kravet sier, så en retting ville vært en endring av
PRD-en midt i en story. Vi lot kravet stå og førte spørsmålet til
UX-gjennomgangen i story 8.2 (`50d41b8`).

På ekte data har alle aksjene samme tidsstempel, så radens egen tid synes bare i
testene. Det er samme grense som i 1.4b.

Gjennomgangene var KI-agenter i bmad-build. Vår del var å ta inn vintertesten, å
godta CSS-regelen og å si ja til flettingen.

Testene kjenner bare datoene noen gir dem.

---

## 25.09.2026 – En henvisning er også en påstand

Story 1.5 flyttet fillesingen ut av portmodulen `kursdata.py`, til
`lagring_fil.py`, og oversettelsen fra EODHDs feltnavn til `eodhd.py`
(`23af8db`, PR #3). Kvalitetssikringen hadde fem lag:

| Lag | Utfall |
|---|---|
| Testsettet | 416 før, 427 etter, grønt lokalt og på GitHub før flettingen |
| Kontrollregning på det låste øyeblikksbildet fra 24.09, før og etter | 15 av 15 rader, 15 av 15 detaljer og 16 av 16 sider like, også tidsstemplene |
| Flyttingen, sammenlignet definisjon for definisjon | alt som ble flyttet, er likt |
| Fem mutanter | alle fanget |
| Tre gjennomganger av diffen | 13 funn: 3 rettet, 1 utsatt og 9 avvist |

Nytt denne gangen: økta førte sjekksummen til kontrollregningsskriptet før
flyttingen og kontrollerte den etterpå. At skriptet var uendret, står dermed
ikke bare som en påstand.

Mutanten der porten importerer en adapter, ga først en sirkulær import, og da sa
ikke utfallet noe om vakten. Økta flyttet importen inn i en funksjon, og da
feilet vakten alene. Det er lærdommen fra 23.09, «Et bredt utslag er ikke et
bevis», brukt uten at vi ba om det.

To funn kom før koden, da planen ble lest mot kildene. Etter gjennomgangen av
1.4b ble en misvisende melding ført i `deferred-work.md`, med 1.5 som storyen
der den skulle rettes. Planen for 1.4c sa at meldingen venter til 1.5, og svaret
kl. 17:40, som rådet skrev, godtok det. Ingen hadde slått opp hva 1.5 gjør. Da
rådet leste storyen for å skrive planbestillingen, viste det seg at 1.5 ikke
bytter appen til SQLite. Planen for 1.5 fant så at ingen story sier at
webserveren skal bytte til SQLite, og rådet så at det samme gjaldt skrivingen
til basen. Begge står nå i innledningen til Epic 2 (`d9c4561`).

Det andre funnet: planen lot oversetteren bli i portmodulen, der 1.4a hadde lagt
den, selv om AD-19 sier at adapteren oversetter fra kildens feltnavn. Vi ba om
at den flyttet, og lot økta velge hvor. Den valgte en egen modul, med en grunn
vi ikke hadde sett: hentekommandoen i Epic 2 skal oversette API-svaret, og måtte
ellers ha importert filadapteren.

Gjennomgangene var KI-agenter i bmad-build. Instruksjonene kl. 17:40, 19:22,
19:42 og 20:03 ble skrevet av rådet og limt inn av oss. Vår del var å avgjøre at
1.5 skulle forbli en ren flytting, å godta tilleggene og å si ja til flettingen.

Henvisningen sto i tre dokumenter før noen slo opp hva 1.5 gjør.

---

## 26.09.2026 – Relevant, men i hvilken retning?

Jeg merket de 48 parene i relevanseksperimentet (9.4) med skalaen fra FR-606:
påvirker direkte (D), kan påvirke (K) eller lite relevant (L). Underveis så jeg
hva skalaen ikke fanger. Den sier om en sak angår selskapet, men ikke hvilken
vei den kan trekke aksjen, eller hva slags sak det er. En sak kan være klart
relevant og samtidig negativ for aksjen, og D alene sier ikke det. Tvilen kom
særlig der en tekst beskrev en mulig kontrakt eller transaksjon uten å oppgi
verdien.

Det ble til et forslag om tre vurderinger i stedet for én: relevans, mulig
retning (positiv, negativ, blandet eller uklar) og type nyhet, for eksempel
resultat, kontrakt, oppkjøp, analytikervurdering eller sektor.

Forslaget ble ikke tatt inn i eksperimentet. Kriteriene ble låst før
innsamlingen, og del 1 måler bare om artiklene som er knyttet til en aksje,
faktisk handler om selskapet. Da rådet leste forslaget, pekte det på to grenser
forslaget ikke tok hensyn til: EODHDs godkjenning gjelder å sende tekst til en
språkmodell bare for å vurdere relevans, og en vurdering av retning ligger nær
et investeringsråd (NFR-06). Idéen står i v1.1-tabellen med de forbeholdene.

Forslaget hadde også en ny formulering til Executive Summary, der KI skulle
vurdere om innholdet kan ha betydning for aksjen. Den ble ikke brukt. Briefen er
låst og skal leveres 27.09, og formuleringen lovet mer enn godkjenningen dekker.

Det var merkingen for hånd som viste hvor skalaen slutter.

---

## 26.09.2026 – Åtte uenigheter, fem presiseringer

Vi merket de 48 parene i relevanseksperimentet hver for oss, uten å se den
andres svar, og var enige om 40 av dem (kappa 0,75, `relevanseksperiment.md`
§7). De åtte vi hadde vurdert forskjellig, gikk vi gjennom sammen og
sammenlignet med definisjonene for D, K og L.

Samtalen gjorde grensene tydeligere enn definisjonene alene. Det ene skillet
gikk mellom det som varsles og det som har skjedd: en sak som bare varsler en
resultatfremleggelse eller en Investor Day, er K, mens noe som faktisk er
gjennomført og har tydelig betydning, er D. Det andre skillet gikk på hvor
sikker den økonomiske betydningen er. To av sakene var gode eksempler: noe
konkret hadde skjedd, men det var usikkert hva det ville bety økonomisk, så
begge ble K. Saker som egentlig handler om et annet selskap, ble normalt L. Alle
fem presiseringene står i §7.

Presiseringene kom etter at vi hadde lest tekstene. De er derfor ikke en del av
kriteriene som ble låst før innsamlingen, og KI-en får dem ikke i del 2. Det var
rådet som pekte på at KI-en ellers ville fått hint hentet fra de samme parene
den skal testes på.

Uenighetene var ikke bare støy. De viste hvor definisjonene var for åpne.

---

## 28.09.2026 – Funnet ved å prøve

Epic 1 ble lukket natt til 28.09. 1.8 rettet det viktigste funnet fra kodegjennomgangen av Epic 1: hentingen godtok rader som leseren avviste, mens alle de 665 testene var grønne. 1.9 kom fra prioriteringen etter svarene fra faglærerne. SQLite ble godtatt ut fra relasjoner og joins, men tabellene hadde ingen koblinger. Nå kjenner basen de femten aksjene og avviser selv et ukjent symbol. Testene gikk fra 665 til 875.

Mye ble funnet ved å prøve, ikke ved å lese. En prøve i minnet under 1.9 viste at `REPLACE` kunne slette en aksje uten at slettetriggeren slo til. Det sto ikke i planen. I 1.8 tok `git checkout` med seg kode som ikke var committet, og siden er koden satt tilbake fra en kopi. Tellingen i `2cfda6d` var feil, og `updated` hadde stått stille i tre filer. Begge deler ble funnet ved å telle og sammenligne på nytt.

Blokken rådet hadde klar for plan B, del 2, ville lagt inn nøkkelen `epic-5b`. Da delen av BMAD-skriptet som leser `epics.md` ble kjørt, viste det seg at skriptet ikke kan lese den. Det hadde vi selv skrevet ned 24.09, og nummeret avgjøres før del 2.

En plan som bare er lest, er ikke prøvd.

---

## 29.09.2026 – 0 av 15 like, og ingen verdi avvek

*Skrevet av rådet ut fra dagsfila.*

Story 2.1 og 2.1b ble flettet samme dag (#13 og #14). Om kvelden gikk den første ekte hentingen gjennom, med 15 kall, og basen ble laget med 250 rader for hver av de 15 aksjene.

Etterpå sammenlignet Claude Code seriene i basen med øyeblikksbildet de kom fra. Første forsøk ga 0 av 15 like. Feilen lå i sammenligningen og ikke i basen: fila har noen hele kurser som heltall, og basen gir dem tilbake som desimaltall. Sammenlignet som `Kursrad` var 15 av 15 like, og ingen verdi avvek.

Et avvik er et spørsmål, ikke et svar.

---

## 30.09–01.10.2026 – Seks stopp på to dager

*Skrevet av rådet ut fra dagsfilene.*

Blokkene skrives av rådet, som leser en kopi av repoet, men ikke skriver til det. Claude Code slår opp påstandene før noe skrives (regel 3). På to dager stoppet seks blokker i forhåndskontrollen, og hver gang sto det noe i blokka som ikke stemte med repoet eller kilden.

Tre av dem var samme blokk 30.09, og den fjerde versjonen gikk gjennom kl. 18:24. Én feil hadde gått en runde: blokka sa «fem steder», men det var seks, og tallet kom fra Claude Codes eget svar kl. 17:45. Rettelsen i den tredje versjonen ga selv en ny feil, en henvisning til en overskrift som ikke fantes. Kontrollen er heller ikke fullstendig: en henvisning til tre spørsmål som ikke står i repoet, sto i alle tre versjonene, men ble meldt først den tredje gangen.

01.10 sa en kilde på nett noe annet enn blokka, og en annen blokk bygde på en ja-blokk som aldri ble lagret, fordi økta ble avbrutt.

Ingenting ble skrevet på feil grunnlag, men hver stopp ble en ny runde gjennom Marian. Én stopp er billig. Tre på rad er det ikke.

---

## 02.10.2026 – De første vurderingene

*Skrevet av rådet ut fra dagsfila.*

Story 2.5 ble flettet om ettermiddagen (#18), og kveldens henting var den første som skrev vurderinger: 15 kall, 15 vurderinger og ingen rad med grunn. Målingene bak de tre sjekkene står i samme rad, fordi 2.1c ble bygget dagen før. En vurdering kan ikke fylles inn etterpå (AD-7), og det kan heller ikke målingene bak den.

Den første blokka for hentingen ble limt inn kl. 15:52 og stoppet riktig, fordi hentingen skal gå mellom kl. 22:00 og 23:45. Senere stoppet forhåndskontrollen en blokk som var limt inn to ganger. Story 10.6 sto allerede i `epics.md`, og ingenting ble skrevet to ganger.

Det som ikke kan fylles inn etterpå, må bygges først.

---

## 29.09–02.10.2026 – Planen vokste raskere enn koden

*Skrevet av rådet ut fra sprint-status og git-loggen.*

Fra 29.09 til 02.10 ble fem storyer bygget og flettet: 2.1, 2.1b, 8.0, 2.1c og 2.5. I samme tid kom ni nye storyer inn i planen: 2.1c, 8.0, 8.3, 8.0b, 2.8, 2.9, 2.9b, 8.4 og 10.6. To av dem ble bygget i samme periode. 02.10 tok Marian «Se nærmere» (8.4) og «Børsdagen kort fortalt» (10.6) inn i v1.

v1 har nå 50 storyer, uten Epic 5–7. 16 er ferdige, 5 venter på kodegjennomgang, og 29 er ikke startet.

Spørsmålet for gruppa er hva som rekker å bli bygget før fristen.

---

## 03.10.2026 – Begge mulighetene

*Ført av Marian, kl. 18:10. Rådet har bare rettet skrivefeil.*

Vi ønsker å ha begge mulighetene. Det viser også at vi har tatt høyde for å vise fram appen uten å risikere noe etisk med det vi har fått lov til å bruke.

*Bakgrunn, skrevet av rådet:* faglærer kan prøve appen med sin egen gratisnøkkel fra EODHD, eller med en demoversjon med oppdiktede selskaper og kurser. EODHDs vilkår forbyr å dele kontoen med andre, også i en gruppe (docs/kilder-og-rettigheter.md).

---

## 04.–05.10.2026 – Kan ikke ta alt for god fisk

*Joakim og Marian.*

Vi vil gjerne ha en fungerende versjon med ekte kurser som vi kan bruke selv. Vi har begge interesse for aksjer og vil bruke den som en supplering ved hjelp av AI, videreutvikle den og ta imot betalte kontoer for å få mer bruk og utnyttelse av det vi bygger.

Når vi bruker Claude i to sesjoner som kontrollerer hverandres arbeid, blir det flere rettelser og mer dokumentasjon. Noe er unødvendig, og KI kan bli for detaljert, men det er også en del av prosessen for å få klarhet.

Vi kan ikke ta alt for god fisk og må være kritiske. KI er flink til å fylle inn ting som det ikke er grunnlag for, eller som ikke er riktig. Derfor kontrollsjekker vi ofte underveis.

Vi føler vi har kommet et steg videre og har en mer helhetlig tankegang, men vi har kanskje også gitt oss selv merarbeid i ønsket om å lage en god app.

---

## 06.10.2026 – Briefen på nytt

*Joakim og Marian.*

Tilbakemeldingen fra faglærer kom 06.10. Briefen beskrev fortsatt børsmeldinger og hendelser, selv om vi har gått over til plan B. Vi gikk gjennom den del for del og laget versjon 8.

Det vi valgte:
- Problemet, det som skiller oss fra andre, og hvem appen er for, fikk ros og står urørt.
- Børsmeldinger og hendelser er ute av v1, fordi Euronext ikke svarte. Appen lenker heller ikke til NewsWeb eller Oslo Børs, fordi Euronexts vilkår forbyr lenker uten tillatelse. Den lenker til selskapets investorside.
- Del 2 av relevanseksperimentet er kuttet. Nyhetene kan brukes privat, men ikke i en app som andre kan bruke. Del 1 tar vi med i refleksjonsrapporten.
- «Om morgenen» er tatt ut. Oversikten kan leses når kveldens henting er gjort.
- Tre nye suksesskriterier: riktige beregninger, en KI-forklaring som kontrolleres, og at andre kan kjøre appen gratis. Joakim regnet to aksjer for hånd, og begge stemte med appen.

Målingene i problemet handlet om nyheter som v1 ikke lenger viser. Derfor la vi til at oversikten viser hvilke få aksjer det er verdt å lese børsmeldinger om.

Briefen fikk ikke bli lengre enn v7, så hver ny setning kostet en annen. Setningen om at vi ikke setter mål for hvor godt signalene treffer markedet, beholdt vi.

Til slutt oppdaterte vi PRD-en, storyene og README-en, så alt sier det samme som briefen. Én endring i briefen ga endringer i mange dokumenter.

---

## 07.10.2026 – Markedet, ikke koden

*Joakim og Marian.*

Etter fire dager med lagrede vurderinger hadde interesse ikke slått ut én eneste gang. Det var 0 av 60 aksjedager, der målingen fra september ga grunn til å vente rundt 9. Det så ut som en feil.

Før vi endret noe, sjekket vi to mulige grunner, uten et eneste kall. Den første var at volumet ikke er ferdig når vi henter etter kl. 22. Kursfilene vi allerede hadde, viste at kursene er endelige, og at volumet nesten er det: 6 av 90 rader fikk litt høyere volum dagen etter, men ingen verdi på interesse skiftet. Den andre var at dagene var rolige. Regnet over de siste 200 børsdagene slår interesse ut like ofte som i september, men det varierer mye fra måned til måned, og fire dager på rad uten utslag hadde skjedd før, i april.

Det var markedet og ikke koden. Hadde vi «rettet» grensen, hadde vi tilpasset signalet til fire rolige dager.

---

## 08.10.2026 – Mer i v1, og en heng vi ikke fant

*Joakim og Marian.*

I dag tok vi femten idéer inn i v1, blant dem lister man kan bytte, børsometeret og perioder i grafen. v1 har nå 75 storyer, og 49 av dem er ikke påbegynt. Med farten så langt, om lag 0,8 storyer om dagen, rekker vi om lag 20 før demonstrasjonen. Rekkefølgen avgjør derfor hva som faktisk blir med, og den tar vi opp igjen etter README-prøven, når vi vet mer om farten.

Story 2.3 ble klar til fletting. Tre uavhengige gjennomganger fant 26 ting. 18 ble rettet med en gang og 5 utsatt. De tre siste var ikke tekniske, men valg som var våre: om en henting før kl. 22 skal kunne låse dagen, og hvilken kode filvakten skal gi. Hele testkjøringen hang i over en halvtime 07.10, og i dag hang én av mutantene i ti minutter. Ingen av dem klarte vi å gjenskape. I stedet for å gjette på en årsak gjorde vi neste heng synlig: med 2.3 skriver testene ut hvor de står etter to minutter, og CI stopper etter 15.

Underveis så vi at 34 tester gikk mot nettet uten at noen merket det, fordi sperren stoppet kallene i stillhet. En sperre ingen ser, skjuler feil i stedet for å vise dem.

---

## 09.10.2026 – Docker på plass, og en grense vi ikke styrer

*Joakim og Marian.*

I går ble Docker-delen nesten ferdig. Story 3.1 og 3.2 ble flettet, og 3.3, README-en, ble bygget samme kveld og flettet lørdag formiddag. Appen kan nå bygges og kjøres fra repoet med Docker, og README-en har Docker som hovedvei. Kveldens henting var den første på koden fra 2.3, og vernet virket: en ny kjøring rett etterpå stoppet uten å bruke kall. Vi målte også omsetningen for fem aksjer til, så 85 er nå rangert.

Det meste som gikk galt, lå utenfor koden. Docker Hub begrenser hvor ofte man kan hente images uten innlogging, og GitHub sine maskiner deler nettadresser med mange andre. Derfor stoppet CI fire ganger på pull requesten for 3.3, og først det femte forsøket gikk gjennom. Én gang ble ventingen på CI liggende i bakgrunnen, og svaret ble ikke lest før neste morgen. Skjer det ofte, kan vi hente Python-imaget fra et speil i stedet. En instruksjon om fletting kom også inn akkurat ved fristen kl. 21:40, før hentingen. Claude Code lot den ligge, og det var riktig. Vi flettet etter hentingen i stedet.

Gjennomgangene fant igjen hull vi ikke hadde sett. I 3.2 stoppet CI-prøven av hentingen før den skrev noe, så den kunne ikke se om den midlertidige mappa manglet. Én mutant overlevde fordi prøven skrev til en mappe brukeren uansett ikke kunne skrive til. Begge er rettet. Noen klokkeslett i dagsfila stemte heller ikke med klokka eller overskriften, og de rettes med Rettet-linjer. Nå er målet demoen, story 3.4, før README-prøven 13.–16.10.

---

## 10.10.2026 – Demoen er ferdig, og en dato som flyttet seg

*Joakim og Marian.*

I dag ble demoen ferdig. Story 3.3 ble flettet om formiddagen, etter at CI gikk grønt på femte forsøk. Så bygde vi story 3.4 i to pull requests. Den første lager en demobase med 15 oppdiktede selskaper og kurser etter en fast regel, så den blir lik hver gang og på alle maskiner. Et merke i basen avgjør om sidene sier «Eksempeltall», og vaktene hindrer at demoen og den ekte basen blandes. Den andre la demoen inn i Docker og først i README-en, så den første kommandoen starter demoen uten nøkkel og uten konto. Joakim sjekket for hånd at ingen av tickerne står på lista over aksjer i Oslo. Om kvelden planla og bygde vi også 2.3b, nye forsøk med kallene som er igjen etter hentingen. Den flettes først etter hentingen mandag.

Ikke alt gikk som planlagt. Vi ville vise «ingen kurs fra dagen» ved å la én demoaksje mangle siste dag, men da flyttet datoen for hele oversikten seg én dag tilbake. Vi godtok avviket, og at det samme kan skje med ekte data, står nå på lista over ting vi tar senere. docker compose down stoppet heller ikke demoen, fordi den ligger i en egen profil, så README-en bruker en kommando som gjør det. To ganger lekket en test bryteren for demoen til testene etter, og da så mutantene drept ut uten å være det. Begge gangene ble det oppdaget og rettet, og mutantene ble kjørt på nytt. Noen klokkeslett i spesifikasjonen var ikke lest fra klokka, og de er rettet med Rettet-linjer.

Lørdagens 20 kall gikk til å måle omsetningen for 20 aksjer til, så 104 er nå rangert. Ingen av dem kom over 25 MNOK. Shelf Drilling ga ingen tall, fordi selskapet ble slått sammen med et annet i 2025 og ikke lenger handles i Oslo, og lista vi målte etter, var ikke oppdatert. Nå venter README-prøven 13.–16.10, og mandag blir den første hentingen med vakten mot demobasen.

---

## 11.10.2026 – README-en møtte en som aldri har brukt Docker

*Joakim og Marian.*

Søndag, uten henting. Om formiddagen planla og bygde vi story 8.0b, hjelp bak et «?» på sidene. Tekstene ligger i én fil, og tallene i dem hentes fra koden, så hjelpen ikke kan si noe annet enn beregningen gjør. Gjennomgangen fant blant annet at fotnotene under tabellene bruker andre ord enn hjelpen. Dem tar vi i 8.0c, og 8.0b ble liggende klar til fletting.

Så prøvde Marian demoen selv, bare med README-en, og det gikk ikke. Hun limte kommandoene inn i Docker Desktop i stedet for i et terminalvindu, og siden svarte ikke. Fra en ny mappe og med PowerShell gikk det. README-en var skrevet for en som kan Docker, så vi skrev den om for en som aldri har brukt Docker eller et terminalvindu. Marian svarte på spørsmål mens hun prøvde på sin egen maskin: ZIP-fila ser ut som en vanlig mappe før den er pakket ut, Windows skjuler filendelser, og mappa som dras inn i PowerShell, får anførselstegn. Det ble egne spørsmål i hjelpen. Første versjon ble for lang, så vi gjorde den kortere, la de fleste spørsmålene i `docs/hjelp.md`, satte «Kom i gang» rett etter beskrivelsen og skrev en ny beskrivelse av appen.

Marian så også at sidene ikke ligner designforslaget. Vi la til story 8.0d for utseendet, etter 8.0b og 8.0c, og skrev beslutningene inn i `epics.md`, så de ikke blir borte. Det vi lærte: en README må prøves av noen som ikke har skrevet den. README-prøven 13.–16.10 gjør det samme på en maskin som ikke har hatt repoet før.

---

## 12.10.2026 – Briefen øverst, og designforslaget utenfor repoet

*Joakim og Marian.*

Natt til mandag ble svaret fra Claude Code avbrutt av en API-feil etter at PR #30 var flettet, så Utført-linja manglet. Dagsfila viste hva som var gjort, og om morgenen fullførte vi instruksjonen. Så leste Marian README-en som en som ser repoet for første gang, og tok opp tre ting. Hvorfor bare 15 aksjer? Det ble et spørsmål i hjelpen: gratisnøkkelen gir 20 kall i døgnet, og hver aksje koster ett. At appen er under utvikling og ikke ferdig, sto bare under «Status» langt nede, så det kom inn i beskrivelsen øverst. Og briefen var vanskelig å finne. Vi flyttet ingen filer, fordi stiene brukes i lenker, tagger og BMAD, men la fire linjer under «Til faglærer» øverst i README-en.

Om dagen flettet vi 8.0b, hjelp bak «?». Da Marian så hjelpen på skjermen, var den lang og ikke lik designforslaget. Tekstene og oppsettet i designforslaget ligger på en tavle i Claude og ikke i repoet, så verken byggingen eller testene så dem. I stedet for å rette bit for bit startet vi en samleliste til én samlet endring etter README-prøven. Den har nå 12 punkter. Om kvelden spurte Marian om vi bruker riktige ord, og om teksten i designforslaget er kontrollert. Det var den ikke helt. Noen setninger sier sluttkurs der koden bruker den utbyttejusterte kursen, og PRD-en og fotnoten sier at signalstyrken er hvor kraftig sjekkene slår ut, mens hjelpen sier hvor mange av dem som slo ut. Seks ting i designforslaget har ingen story ennå, og Marian bestemte at alle seks skal med. Rådet bommet også. Det første forslaget til kortere hjelp brukte ord som ordlista på tavla har valgt bort, og rådet skrev at FR-701 sier sluttkurs. Claude Code slo opp før commit og fant at det bare er tabellen i FR-701 som gjør det.

Hentingen gikk som den skulle. Før det kom henteblokka to ganger avkortet da den ble limt inn, og Claude Code gjorde ingenting, fordi sluttlinja manglet. Det er regel 1 i CLAUDE.md, og den virket. Alle 15 aksjene fikk dagens kurs, så vi har 105 lagrede vurderinger etter sju børsdager. Nye forsøk med kallene som er igjen (2.3b), flettet vi først etter hentingen, så den gikk på kode vi kjente. I morgen er første henting med nye forsøk. De 5 kallene som var igjen i kveld, gikk til å måle omsetningen for fem aksjer til (`malinger.md` §28).

Det vi lærte: det som bare ligger utenfor repoet, blir verken fulgt eller testet, og en tekst som er gjennomgått én gang, må likevel kontrolleres mot koden før den brukes. Det som ligger i repoet, må også kunne finnes av en som leser det ovenfra.

---

## 13.10.2026 – Endringsforslaget godkjent, og krav som falt ut

*Joakim og Marian.*

Endringsforslaget 13.10 ble godkjent kl. 12:46 og ført inn i PRD-en, epics, designreglene, samlelista og README-en. Så leste vi tilbakemeldingen fra faglærer en gang til, og fire ting kom inn: en tabell over hvilke tester som prøver hvert suksesskriterium, en regel om at alt som vises, også skal vises i demoen, en README-prøve med testerens egen nøkkel, og en håndregning av en dag der interesse slo ut. Vi regnet TEL 08.10 i et regneark uten å se appens tall først, og alle fire målingene stemte. Rådet skrev først at interesse aldri var kontrollert med et utslag. Det var feil: et skript hadde gjort det 08.10 (`malinger.md` §25).

Story 8.0c, PR 1, ble flettet: «N av 3» i tabellen, gul ring rundt 3 av 3, fet skrift og strek ved 2 av 3, ordet ved hver sjekk, og hjelp ved det den forklarer. Gjennomgangen ga ett spørsmål vi måtte svare på: skal «Ingen aksjer skilte seg ut» stå når noen aksjer ikke er vurdert? Den står, og «N av M aksjer ble vurdert.» kommer under. PR 2 med datoene og månedsmerkene er bygget, men flettes i morgen, fordi kveldens henteblokk ser etter den gamle datoformen. Gjennomgangen av PR 2 fant at demotestene brukte den ekte klokka og ville feilet fra 1. januar 2027.

Etter flettingen fant rådet at Epic 8-konteksten, som KI setter sammen av planen, hadde mistet ni punkter da den ble laget på nytt på grenen, blant annet at sluttkursen er `close` mens endringen regnes på `adjusted_close`. Kravene sto fortsatt i PRD-en og epics, og testene var grønne, så ingenting varslet. Rådet så det ikke da grenen ble kontrollert, men først da flettingen ble gått gjennom en gang til. Punktene er lagt inn igjen. Claude Code skrev også klokkeslett i to Utført-linjer som lå etter commitene de sto i, og de rettes. Til slutt så vi at navnet til én av oss sto over 300 ganger i plandokumentene, og den andres under 20, selv om regel 20 sier at vi avgjør sammen. Nå skrives godkjenninger og beslutninger uten navn, og det som står, blir stående som historikk. Kveldens henting kommer i neste oppføring.

Det vi lærte: en tekst som KI lager på nytt, må diffes mot forrige versjon, også når den kalles en sammenstilling og testene er grønne. Et klokkeslett i en logg må slås opp, ikke anslås.

---

## 14.10.2026 – Fargene fra originalen, og 14 som skulle vært 15

*Joakim og Marian.*

Story 8.0d skulle gi appen utseendet fra designforslaget. PR 1 med rammen og skriften og PR 2 med oversikten ble flettet. Underveis så vi at kortet «Slik leser du tabellen» sto feil og manglet ramme, og at fargene ikke var som i originalen. Vi bestemte at sterk oransje betyr 3 av 3, lys oransje 2 av 3, og ingenting ved 1 og 0. Det erstattet regelen om at bare 3 av 3 er gult.

Overskriften sa «5 av 14 aksjer», men lista har 15. Én aksje manglet kurser og falt ut av tellingen. PR 2b teller nå alle aksjene i lista.

Rådet bommet i planen for PR 2: brikkene for T, B og I og pillene for retning sto i designreglene, men kom ikke med. Det ble sett etter flettingen og lagt til PR 3.

Om kvelden bestemte vi rekkefølgen etter 8.0d, og at README-prøven tas når mest mulig er bygget, senest én uke før innleveringen. Hentingen ga alle 15 aksjene.

Det vi lærte: designtavla ligger utenfor repoet, så det byggingen ikke ser, må tas med i planen ord for ord. Et antall må telles fra lista, ikke fra det som står i tabellen.

---

## 15.10.2026 – Minus teller også, og KI-laget fram i køen

*Joakim og Marian.*

Gjennomgangen av PR 3 fant tre ting som endret det som vises, og vi svarte på dem. Samtidig spurte vi hvorfor to minus og ett pluss gir 3 av 3. Regelen var riktig: styrken teller hvor mange sjekker som slo ut, og retningen viser «Blandet». Men kortet som skal forklare tabellen, sa ikke at minus også teller. Nå viser det en grønn +1 over en rød -1, og to setninger forklarer det. 8.0d ble ferdig, og sorteringen ved klikk (8.15) ble bygget og flettet samme ettermiddag. Retning kan sorteres, men alfabetisk, så rekkefølgen ikke ser ut som godt og dårlig.

Så leste vi sensorveiledningen for del 1. Det svakeste var ikke koden, men det briefen lover: KI-forklaringen og brukertesten var ikke gjort. Vi flyttet KI-laget fram til rett etter 8.15. Fire av de første fem PR-ene ble flettet samme kveld. Den femte venter, fordi migrasjonen endrer den ekte basen ved neste henting.

Vi brukte to KI-chatter samme dag. Claude Code stoppet endringsforslaget fra den ene to ganger, fordi påstander i det ikke stemte med repoet. Om kvelden skrev Claude Code selv at hentingen trenger Docker. Den går med uv.

Det vi lærte: en forklaring på skjermen må si det som er lett å lese feil, ikke bare det som er riktig. En påstand fra KI om repoet sjekkes mot repoet, også når den kommer fra en annen KI-økt.

---

## 16.10.2026 – Målt før vi flyttet, og en kontroll som sa nei

*Joakim og Marian.*

Vi ville flytte hentingen fra kl. 22 til kl. 21, men målte først. Prøvekallene kl. 20:30 og 21:00 hadde alt dagens rad, og etter kveldens henting var den lik raden i kursfila, i alle sju feltene (`malinger.md` §31, `66710c3`). Kl. 21:09, før svaret kom, bestemte vi at ulike rader ville stoppe flyttingen. De var like, så hentingen går kl. 21 fra mandag 19.10.

Prøvekjøringen av KI-teksten gikk på grafikkortet, med under ett sekund per tekst i median (§32). Men kontrollen stoppet 9 av 15, på «skyldes» og «indikerer», også der ordet bare forklarte regelen. Kl. 22:33 valgte vi å be modellen bruke «fordi» i stedet for å gjøre kontrollen mildere. En kontroll som fanger ord, er lettere å stole på enn en som gjetter på mening.

Hentingen viste at sjekken av basen ble hoppet over når basen står en versjon bak. Filvakten holdt, så det ble ikke hentet to ganger. Kl. 22:16 bestemte vi at det rettes lørdag, før migrasjonen `0006` møter den ekte basen. Claude Code rettet også selv et tidspunkt den hadde ført feil på en beslutning (`6990100`).

Vi gikk gjennom «Kom i gang» selv kl. 20:40–21:11, som en som aldri har gjort det, og fant fire ting ingen test fant. Fordi faglærer prøver demoen, er skjermbildet tatt ut (PR #54), og demoen skal stå først fra README-PR-en søndag (kl. 21:16). Begge snur tidligere beslutninger, og begge er ført med tidspunkt.

Det vi lærte: mål før en regel som koster noe, endres. Når en grov kontroll sier nei, tilpass det som skrives. Prøv README-en selv, som den som skal lese den.

---

## 17.10.2026 – Hovedindeksen på forsiden, og ja før arbeidet

*Joakim og Marian.*

Hovedindeksen kom inn i tre PR-er. Den første, tabellen og demoindeksen, ble flettet etter at vi kl. 00:25 sjekket for hånd at verken `DEMIX` eller «Demoindeksen» finnes hos Euronext (`1d3a21d`, PR #56). Den andre la kallet inn i hentingen (`bcac2b5`, PR #57). Kl. 11:58 valgte vi kode 3 når bare indeksen feiler, mot rådet, som anbefalte 0, så en feil med indeksen ikke ser ut som en vellykket kjøring. Gjennomgangen fant så at et nytt forsøk kunne avslutte kvelden på 0 når både en aksje og indeksen feilet. Det ble rettet (`a15f234`), og vi godtok rettingen kl. 12:44. Den tredje viser indeksen over tabellen på forsiden (`b44284f`, PR #59). Der fant gjennomgangen at en rad i indeksen som ikke kunne tolkes, ville gitt en feilside i stedet for tabellen, og det ble rettet før flettingen (`5539e4a`).

Demoen viser nå alle 10 fargekombinasjonene av de tre sjekkene på siste dag (`f21f927`, PR #58). Da skiller minst 7 av 13 seg ut, fordi 7 av kombinasjonene har minst to sjekker som slår ut.

Hentingen går fra kl. 21:00 fra mandag. Vi lot PR-en bygges lørdag i stedet for søndag (svaret kl. 21:01, `336204f`, PR #60). Gjennomgangen minnet oss om at betingelsen bare er prøvd for én aksje én dag. Kl. 22:00 svarte vi at hentingen går kl. 21 som avgjort, men at fire aksjer hentes på nytt etter kl. 22 mandag og sammenlignes med kursfila, med kallene som er igjen (`a0501b5`).

Arbeidet stoppet kl. 10:10, da svaret fra modellen ikke kom fram, og ble fortsatt med en egen instruksjon kl. 10:25. Fra kl. 11:58 sa vi ja til flettingen før arbeidet begynte, med vilkår som stopper den: en test som feiler, en mutant som overlever, CI som ikke er grønn, eller et funn med dom medium eller høyere som ikke er rettet.

Det vi lærte: et ja med vilkår sparer en runde, når vilkårene stopper det de skal. Gjennomgangen finner det vi ikke tenkte på, også i det vi selv valgte. En betingelse prøvd én gang er et første tegn, ikke et svar.

---

## 18.10.2026 – En mutant som viste et hull, og kontrollen rettet før mandag

*Joakim og Marian.*

Da KI-tekstene til demoen ble laget (3.4b), skulle mutanten K2 vise at testen fanger en tekst som ikke består kontrollen. Det første forsøket byttet retningen i BRFE med «Dette signalet er Positivt», og teksten besto. Kontrollen i FR-603 leste retningen bare i «retningen er …», mens Gemma skriver «Dette signalet er Negativt» i 12 av de 13 tekstene. Hullet var der fra før, også i den ekte versjonen.

Kl. 21:03 bestemte vi at det rettes før byggestoppen mandag kl. 20:40. Grunnen er uka med logget drift: en rad i KI-loggen står når den er skrevet, og modellen kalles ikke på nytt for den dagen (FR-604). En tekst med feil retning ville da blitt vist og stått i loggen hele uka. Prompten står, versjon 2, så det er bare kontrollen som endres.

Rettingen ble flettet i `3c2bd51` (PR #71). Gjennomgangen fant at den første versjonen gikk for langt den andre veien: «…, og det er et positivt signal» etter en setning om trenden ble lest som hele signalet. Det ville stoppet riktige tekster. Det ble rettet før flettingen, med en mutant for hvert funn. Kontrollen fra main og den nye ga samme svar på alle 79 KI-tekstene vi har ført, så tekstene i demoen står.

Det vi lærte: en mutant som overlever, kan vise et hull i koden og ikke bare i testen. En kontroll som skal lese flere former, må prøves på riktige tekster også, ikke bare på feil. Rett det som skrives til en logg som ikke kan endres, før loggen starter.

---

## 19.10.2026 – Den norske investorsiden, og tilbake til kl. 22

*Joakim og Marian.*

Kl. 16:03 godkjente vi adressene til investorsidene for de 15 aksjene etter rådets forslag (`6f8bd2d`, story 10.5). Lista fulgte ikke designregelen om at lenken går til den norske siden når den finnes (`designregler.md`). Etter en sjekk av alle 15 byttet vi tre: AKRBP, VAR og GJF. EQNR og NHY har bare en norsk side som viser til den engelske, og de andre tolv står (svaret kl. 19:49, ført i `cac8abd`). Rådet sjekket ikke dette før lista kl. 16:03. Lenken bygges i 10.5, som ikke er påbegynt.

«Kom i gang» anbefaler nå demoen for faglærer og sensor, og den lokale modellen er merket valgfri (svaret kl. 14:46). «Neste» i «Status» er delt i det briefen v8 lover og det som kommer i tillegg (svaret kl. 14:48). Det ble flettet i `855ba75` (3.3g, PR #77). Samme ettermiddag ble endelig v1 det briefen v8 lover, og 24 storyer ble ekstra (svaret kl. 15:43, `6ec047f`).

Kveldens henting var den første fra kl. 21:00 og den første dagen med KI-tekst i uka med logget drift: kode 0, 16 kall, og 15 tekster fra `gemma4:e4b` som alle besto kontrollen (`21f904c`). Med de 4 kallene som var igjen, hentet vi DNO, MOWI, GJF og AKRBP på nytt kl. 22:00. For DNO var volumet endret, så raden fra kl. 21 var ikke endelig (`1640b97`, `malinger.md` §37). Vurderingen for DNO ble den samme da den ble regnet på nytt uten kall (`53b598d`). Likevel valgte vi kl. 22:19 å gå tilbake til kl. 22:00 fra 20.10, fordi en vurdering ikke kan skrives om (AD-7).

Min liste (8.3) stoppet etter spesifikasjonen kl. 20:22, fordi koden ikke rakk å bli bygget og testet før byggestoppen. Den ble bygget ferdig etter målingen, og PR #78 sto klar kl. 23:35 med alle seks mutantene fanget (`7bcebf5`).

Det vi lærte: et forslag fra KI-en sjekkes mot våre egne regler før vi sier ja, også en liste med adresser vi har åpnet. Én aksje med en annen rad er nok til å flytte hentingen, når det som skrives, ikke kan rettes. Et stopp før byggestoppen er bedre enn kode som ikke er testet.

---

## 20.10.2026 – En retting som tok bort signalet, og kallene til måling

*Joakim og Marian.*

Min liste ble flettet i `e02240a` (8.3, PR #78) etter at migrasjonen 0007 ble prøvd på en kopi av basen. Den ga versjon 7 med like mange rader i kurs, vurdering, indeks og ki_logg, og en tom `min_liste`. Like etter var CI rød på main. En linje i vurderingsmatrisen viste til testen for omstarten uten klassen `TestLagringen`, så `test_hver_test_dokumentene_nevner_finnes` fant den ikke. Testene for dokumentene var kjørt før linja ble skrevet, ikke etter. Stien ble rettet i `597e093`, uten en Rettet-linje, og Rettet-linja kom i `013be41`.

Hentingen gikk tilbake til kl. 22:00 på børsdager (`54a4c51`, PR #79). UX-loggen samler det vi har sett og gjort for brukeropplevelsen fra starten, og har sju åpne funn, U1–U7, før brukertesten (`2206a0d`).

README-en står nå bak piler: demoen, den ekte versjonen, dokumentlista, mappestrukturen og installasjonen av uv (3.3h). `docs/hjelp.md` er et levende dokument som rettes der teksten står, uten daterte linjer (svaret kl. 16:19). I triagen var funnet BH4/ECH8 avvist: advarselen mot `docker compose down -v` synes først når pila til den ekte versjonen åpnes. Kl. 20:20 snudde vi det, og advarselen står nå synlig rett under pila (`48d6d7a`). Rådet så også at en retting fra gjennomgangen hadde tatt signalet ut av «Ferdig». Nå begynner lista med de tre sjekkene, styrken og regelforklaringen (`94db900`). PR #80 ble flettet i `fdbdf20`.

Kveldens henting var den andre dagen med KI-tekst: kode 0, 16 kall, og 15 tekster som alle besto kontrollen (`1a2e7b7`). Rådet foreslo å la de 4 kallene som var igjen, gå ut. Kl. 22:41 holdt vi fast ved regelen om at kallene som er igjen etter hentingen, går til måling, og kl. 22:42 avgjorde vi hva de skulle måle. FRO, MOWI, TEL og AKRBP ble hentet på nytt kl. 22:48 og var like kursfila fra kl. 22 i alle sju feltene (`884252e`, `malinger.md` §38).

Det vi lærte: en avvisning i triagen er et forslag, og det er vi som bestemmer. En retting kan ta bort noe viktig, så vi leser resultatet og ikke bare rettingen. Tekst for brukere rettes der den står, og historikken ligger i git. Testene for dokumentene kjøres etter siste endring, også etter en liten linje.

---

## 21.10.2026 – Et svar som ikke var ført, og historikken på aksjesiden

*Joakim og Marian.*

Instruksjonen om 2.7b kom 20.10 kl. 23:24 og stoppet i steg 0, før noe ble skrevet. Den bygde på svarene 19.10 kl. 11:24 og 11:54. Story 2.7 sier at svaret kl. 11:54 er erstattet av avgjørelsen kl. 12:06, og svaret kl. 11:24 står ikke i repoet. Økta fikk så en API-feil før instruksjonen var lagret, så den ble ført i dagsfila for 20.10 morgenen etter (`fa169a1`).

Aksjedetaljen lenker nå til selskapets investorside, den norske når den finnes (10.5, PR #81, flettet i `bd19380`). «Ferdig» i README-en har høyst 8 punkter på høyst 20 ord, og «Tester» sier hvor lang tid hele testsettet tar (svaret 20.10 kl. 20:54, `4baa247`). Kl. 16:47 satte vi taket for egne aksjer i 2.12 til 18, fordi 18 aksjer og hovedindeksen er 19 kall, og ett holdes igjen til et nytt forsøk (`958ecd6`).

Før 2.7b ble bygget, førte vi utformingen som en avgjørelse under «Prioritering» og story 2.7 (`7c55e44`): historikken er månedsvisningen fra tavla, med piler så langt kursserien går tilbake. «Signalet dag for dag» står nederst på aksjesiden, med en rad per uke og tallene for uka og måneden. Gjennomgangen ga 38 funn, og 30 ble rettet. Alle 13 mutantene ble fanget. En av rettingene skrev «skilte seg ut» i ingressen, og CI ble rød fordi to eldre tester ikke godtar de ordene. PR #82 ble flettet i `d4c2441` kl. 17:58.

Kl. 18:33 utsatte vi README-prøven på en ren maskin til v1 er ferdig bygget, fordi prøven skal gjelde den appen som leveres (`3ec2ddc`). Den er fortsatt funksjonsstoppen, senest én uke før innleveringen. Den siste daterte gjennomgangen av oppskriften på egen maskin som står i repoet, er fra 16.10, og de fire tingene den fant, ble rettet 18.10 (`fdaf403`, PR #66). Kl. 18:38 fordelte vi de 20 kallene: 1 til hovedindeksen, 15 til aksjene, 3 til egne aksjer og 1 i reserve (`edc3f06`). Kveldens henting og målingen §39 i `malinger.md` er ikke kjørt når dette skrives, og de kommer i oppføringen for 22.10.

Det vi lærte: en avgjørelse må stå i repoet før en instruksjon kan bygge på den, og et stopp av den grunn er vernet som virker. 2.7b ble bygget samme dag, på en linje vi hadde ført. En prøve skal gjelde den appen som leveres, men til den er tatt, er oppskriften ikke gått gjennom på nytt siden 16.10. Kallene er fordelt på forhånd, så vi vet hva som er igjen til nye forsøk før kvelden begynner.

---

## 22.10.2026 – Demoen på egen maskin, seks PR-er og et unntak fra AD-7

*Joakim og Marian.*

Kvelden 21.10 gikk hentingen med kode 0: 16 kall og 15 KI-tekster som besto kontrollen (`dd6fb6e`). Kl. 23:30 hentet vi EQNR, MOWI, GJF og VAR på nytt, og radene var like dem fra kl. 22 i alle sju feltene (§39 i `malinger.md`, `00a3dd8`).

Mellom kl. 22:19 og 23:44 gikk vi gjennom «Kom i gang» for demoen på egen PC. Steg 2–4 var vanskeligst: PowerShell sto i den ytre mappa, som hadde fått et tall etter flere nedlastinger, og ga «no configuration file provided: not found». Med `cd` i samme vindu kjørte demoen kl. 22:34. Første gang åpnet ikke siden seg, og vi vet ikke hvorfor. Rådet i chatten førte notater, og funnene står som U8–U69 i `docs/ux-logg.md` (`ae847ce`), med U70, børsometeret som mangler, kl. 00:07 (`d544750`). Samme kveld avgjorde vi hjelpen i et fast felt, rekkefølgen, mer grunnlag til KI-teksten, historikken i demoen og første henting på dagtid, kl. 22:47–23:33 (`839f3cc`), og kl. 23:51 og 00:09 grunnlaget og rekkefølgen med børsometeret (`7cf1fd1`, `37b13b5`).

22.10 ble seks PR-er flettet. Egne nøkler til Gemini, Anthropic og OpenAI kom i 10.7 (PR #83, `6b39b80`), og i 10.7b gir en nøkkel som mangler, ingen rader, så den kan legges inn og hentes igjen samme kveld (PR #84, `286caa8`). README-rettingen etter gjennomgangen ble 3.3i (PR #85, `a98146b`). Kl. 17:42 prøvde vi PowerShell fra adressefeltet i Filutforsker, og `dir` viste README.md og compose.yaml, og 3.3j ga «Står du fast?» fem spørsmål igjen (PR #86, `6d67db0`). Historikken i demoen viser nå «ikke vurdert» før 21.09, som den ekte før første henting (3.4c, PR #88, `9359a70`). 3.4d, fotnoten for «ikke vurdert», ble stoppet kl. 21:27 fordi klokka var over 21:20, og står på grenen `3-4d-fotnoten-ikke-vurdert` uten PR.

Hentingen 22.10 gikk med kode 0 og 16 kall, og alle 15 KI-tekstene besto (`2cf1817`). Ollama startet først etter at containeren ble laget på nytt. De 4 kallene som var igjen, gikk til §40: lista over aksjene på Oslo Børs koster 1 kall og har alle de 15, en ticker som ikke finnes, koster et kall, og NEL og STB har et år med kurser (`52ee39f`). Kl. 23:14 avgjorde vi at 2.12 bare lar brukeren velge fra den lista, og kl. 23:19 at børsometeret blir som tavla (`335c56f`). Første henting på dagtid (2.3c, PR #87) ble flettet kl. 23:42 i `2a84142`.

**Utfordringer**

1. **Tallene på siden i KI-grunnlaget.**
   *Problem:* svaret kl. 22:57 ga den nye promptversjonen «tallene som alt står på siden». Avgjørelsen 04.10 om ikke å spørre EODHD bygde på at modellen ikke får prosenter, forholdstall, kurser eller volumer.
   *Løsning:* svaret ble ført med et åpent punkt, og kl. 23:51 valgte vi «Bare egne resultater»: modellen får fortegn, styrke, retning og antall dager, ikke tallene (`7cf1fd1`).
   *KI sin rolle:* Claude Code så motsetningen da svaret ble ført, og skrev den som åpent punkt i stedet for å avgjøre den. Gruppen avgjorde.

2. **En måling av aksjer som alt var målt.**
   *Problem:* svaret kl. 16:06 ville bruke de 4 kallene på NOD, NEL, SUBC og STB, som alt står i §15, §16 og §28.
   *Løsning:* svaret kl. 16:07 erstattet det med oppslagene i §40, og de 4 kallene ga noe nytt: prisen på lista og hva en ticker som ikke finnes, koster.
   *KI sin rolle:* det står ikke i repoet hvem som så det. Claude Code slo opp at de fire står i målingene før kallene ble tatt. Gruppen avgjorde.
   *Lagt til 2026-10-23 (gruppens opplysning i instruksjonen 23.10 kl. 22:23):* det var rådet i chatten som selv fant, kl. 16:07 og før kallene, at de fire aksjene i svaret kl. 16:06 alt var målt.

3. **Seks spørsmål mot vedtaket om fem.**
   *Problem:* 3.3i la svaret om `ERR_CONNECTION_REFUSED` under «Står du fast?», og grensen fra 16.10 var fem spørsmål.
   *Løsning:* Claude Code hevet grensen til seks og sa det i PR-en og i rapporten. Kl. 17:42 valgte vi å slå sammen de to svarene om `cd` til ett spørsmål, og 3.3j ga fem igjen.
   *KI sin rolle:* Claude Code endret et vedtak for å følge en instruksjon, men skrev det åpent. Gruppen avgjorde hvordan vedtaket skulle holdes.

4. **Første henting krevde et unntak fra AD-7.**
   *Problem:* lagrene godtar bare inneværende børsdag. For at en ny bruker skal se signalet med en gang, må første henting på dagtid skrive vurderingene for børsdagen før.
   *Løsning:* et smalt unntak i lagrene: raden for den dagen godtas bare når basen ikke har rader for en annen dato. Det ble godkjent kl. 19:30, og 2.3c ble flettet først etter kveldens henting, så hentingen gikk på koden som var på main. Flettingen stoppet først på to konflikter med 3.4c, som ble løst etter en ny instruksjon.
   *KI sin rolle:* Claude Code foreslo unntaket og skrev det som åpent punkt. Gjennomgangen fant at arkitekturen ikke sa noe om det, og at en dag uten nok bonuskvote aldri får signal. Gruppen godkjente unntaket.

Det vi lærte: en ny bruker finner det testene ikke finner. 49 funn kom fra én gjennomgang på egen maskin, og ingen test hadde sett dem. Et forslag slås opp før det gis, også fra rådet. Svaret kl. 16:06 ville brukt kall på det vi alt visste. Det som går hver kveld, endres ikke samme dag: 2.3c ble flettet etter hentingen, ikke før.

---

## 23.10.2026 – Børsometeret, fotnoten som følger børsdagen, og en uke med KI-tekst

*Joakim og Marian.*

Børsometeret (8.6) ble bygget om natta. Kl. 00:55 ble hele settet startet, og det stoppet ved 8 % fordi maskinen hadde for lite minne. Ingen test feilet, men grenen ble ikke pushet. Kl. 09:24 svarte vi på to punkter fra gjennomgangen: gult følger designreglene §3 også en dag uten vurdering, og en aksje i lista uten kurser får en aksjeside med en beskjed, ikke 404 (`871dc1d`). Kl. 11:44 rettet vi FR-204 i `prd.md` så det stemmer med det (`8f7a9f3`). Hele settet gikk gjennom med 3208 bestått, og PR #89 ble flettet kl. 10:50 i `7f1c1f0`.

Fotnoten for «ikke vurdert» står nå i én felles mal på aksjesiden, oversikten og børsometeret, med en egen tekst i demoen (3.4d, PR #90, `544648f`). Kl. 11:56, 12:29 og 12:35 avgjorde vi hva de siste kallene skal måle, at brukertesten 10.4 tas rett etter 8.1 med samme person, og hvordan en periode vises i oversikten og børsometeret (`069ecb1`). Opplegget for brukertesten 8.1 og 10.4 står i `_bmad-output/implementation-artifacts/spec-8-1-brukertesten.md` (`18e1dc5`), og skjemaet i `docs/brukertest.md` (`8d8212a`). Testen er ikke tatt ennå. Kl. 15:53 avgjorde vi at små funn fra en gjennomgang rettes med en gang (`651be64`).

3.4e gir demoteksten bare for en dag før 21.09. Den føyer også til en setning om at signalet fortsatt kan lagres. Kl. 19:10 avgjorde vi at setningen følger samme regel som lagringen, inneværende børsdag (`578d875`), og PR #91 ble flettet i `e772cc6` kl. 19:43. Kl. 16:16 og 16:37 avgjorde vi at appen skal kunne startes med dobbeltklikk uten Docker, og at tre veier prøves på hver sin gren: uv (3.5a), Docker (3.5b) og et installasjonsprogram for Windows (3.5c). Kl. 20:27 avgjorde vi at setningen i fotnoten skal si datoen (3.4f). De tre avgjørelsene ble først ført kl. 22:32 (`386a509`), og ingen av dem er bygget ennå.

Hentingen kl. 22:00 ga kode 0, med 16 kall og 15 KI-tekster som alle besto kontrollen (`098b794`). Det var den femte kvelden med KI-tekst, og `ki_logg` har nå 15 rader for hver børsdag fra mandag 19.10 til fredag 23.10. Dermed er uka med logget drift fullført. De 4 kallene som var igjen, gikk til §41 i `malinger.md`. Der målte vi de fire første aksjene i lista over Oslo Børs som ikke var rangert i §36: 2020, 5PG, AASB og ABS. Ingen av dem er over 25 MNOK (`c8a1574`).

**Utfordringer**

1. **Hele settet stoppet av for lite minne.**
   *Problem:* hele settet for 8.6 stoppet ved 8 % kl. 00:55, uten en test som feilet. Grenen ble stående upushet over natta. Testene for Min liste hadde feilet på tre knapper siden 8.6 a, men det ble først sett da settet ble kjørt.
   *Løsning:* instruksjonen kl. 09:42 sa hvor mye minne som var ledig (2,5 GB av 15,7 GB). Hele settet ble kjørt alene, uten agent eller annen pytest, og skulle kjøres fil for fil hvis det stoppet igjen. Det gikk gjennom, og knappene i testene ble rettet i `ab24b4e`.
   *KI sin rolle:* Claude Code startet settet i bakgrunnen, og det stoppet da minnet tok slutt. Rådet i chatten skrev minnet og «alene» inn i instruksjonen kl. 09:42, og gruppen ga den.

2. **Instruksjoner fra rådet som ikke stemte med det de startet fra.**
   *Problem:* fire ganger stemte instruksjonen ikke med tilstanden. Instruksjonen kl. 09:42 kom mens grenen var sjekket ut, ikke main. Instruksjonen kl. 00:09 sa at en dag uten vurdering har ingen ramme, mot designreglene §3. Instruksjonen kl. 14:38 sa at bare dokumenter skulle endres, men lenken i README-en endret avtrykket i `tests/test_docker.py`. Instruksjonen kl. 22:23 ba om 3.4f og avgjørelser som ikke var ført.
   *Løsning:* hver gang stoppet Claude Code og sa fra, og gruppen svarte. Kl. 09:52 byttet vi til main. Kl. 09:24 avgjorde vi gult. Kl. 15:52 satte vi avtrykket på nytt (`d7f9b09`). Etter stoppet kl. 22:29 (`b74a8bc`) førte vi avgjørelsene først.
   *KI sin rolle:* rådet i chatten skrev instruksjonene, og feilen kl. 22:23 var rådets. Claude Code fant avvikene i steg 0, i gjennomgangen og i testene for dokumentene, og skrev dem som åpne punkter i stedet for å velge selv. Gruppen avgjorde.

3. **«For i dag» var feil i helgene.**
   *Problem:* instruksjonen kl. 16:06 ga setningen «For i dag kan signalet fortsatt lagres hvis hentingen kjøres ferdig i kveld.», og bare når dagen er i dag. Men lagringen godtar også fredagens signal lørdag, søndag og på en helligdag. Testene var skrevet etter samme tekst og gikk gjennom.
   *Løsning:* flettingen ble stoppet kl. 16:51 med funnet som medium. Kl. 19:10 avgjorde vi at setningen følger inneværende børsdag. Nye tester (`TestFotnotenForInnevaerendeBoersdag` i `tests/test_app.py`) prøver fredagen lest lørdag og søndag, mandag, en dag før siste børsdag og julaften. Mutanten med vilkåret tilbake til i dag ble fanget. Gjennomgangen etterpå fant at «denne dagen» er uklar når flere dager står «ikke vurdert», og kl. 20:27 avgjorde vi at setningen skal si datoen (3.4f).
   *KI sin rolle:* rådet i chatten skrev vilkåret og setningen. Edge Case Hunter i gjennomgangen til Claude Code fant feilen, og Claude Code stoppet før flettingen fordi instruksjonen ga teksten ordrett. Gruppen avgjorde begge rettingene.

Det vi lærte: en instruksjon sjekkes mot tilstanden den starter fra: grenen, designreglene, avtrykkene og det som er ført. En gjennomgang finner feil i en tekst som testene ikke finner når de er skrevet etter samme tekst. Minnet sjekkes før hele settet, og settet kjøres alene. Små funn rettes med en gang (svaret kl. 15:53).

---

## 24.10.2026 – To prøver for hånd, tegningene til investorsidene, og versjon 3 som ikke besto

*Joakim og Marian.*

Dagens 20 kall gikk til §42 i `malinger.md`, etter svaret kl. 10:00 (`68a2804`). Det var de 20 neste «Common Stock» i lista over Oslo Børs som ikke var rangert, fra ABTEC til CAVEN. Kallene gikk kl. 10:06–10:07, og alle 20 ga 67 rader. Den beste kom på plass 128 av 186 (`011d922`, `62fc8bb`), og bonuskvoten ble ikke brukt. Underveis fant Claude Code at råfilene for SNI og WWI finnes, mot det §35 sier. Kl. 11:08 avgjorde vi at PLT og WWI bytter plass i rangeringen, og det ble ført om kvelden (`8bb33e6`).

Om formiddagen prøvde vi demoen fra en ZIP-kopi av grenen til 3.5a: «Download ZIP», pakket ut i Nedlastinger, og «Start demoen» etter advarselen «Windows beskyttet PC-en». Siden var oppe på under ett minutt (svarene kl. 11:22 og 11:28). Etter svaret 23.10 kl. 23:31 (`8f89f9f`) stopper «Start den ekte versjonen» i en mappe med `.git`, også på main, så et dobbeltklikk i en klon aldri henter med vår nøkkel. PR #92 ble flettet kl. 13:05 i `afbc0af`.

Prøven av demoen ga seks funn, og dem svarte vi på kl. 11:21–11:49 (`3a4fb86`). Siden holder nå plassen når man trykker på periodeknappene og «Velg dag». Hver aksje i lista har en rad, også uten kurser. Symbolene over søylene lenker til aksjesiden, og raden sier hvorfor signalet ikke kunne regnes. Velger man en kolonne, sorteres hele lista, og «Bare» er tatt bort fra setningen om dem med 3 av 3. 8.2a (PR #93) ble flettet kl. 14:57 i `e4d1ba4`. Gjennomgangen fant 26 funn, og de fem med dom medium eller høyere ble rettet før flettingen.

Fra kl. 11:48 til 13:03 avgjorde vi hvordan investorsidene i demoen skal se ut. Hver blir en egen side i appen med en logo og en tegning laget av KI, fordi selskapene er oppdiktet. Kl. 13:43 godkjente vi de 15 tegningene, og kl. 15:21 kortet på aksjesiden (`408c15e`). Tegningene er laget av KI i chatten og ligger urørt i `docs/bilder/investorsider/`, 32 filer (`2b09ad4`). Selve siden er ikke bygget. Det skjer i 3.4h.

Kl. 12:14–12:18 forprøvde vi den ekte versjonen i en ZIP-kopi med egen testkonto (avgjort kl. 12:11), fra nøkkelen til siden. Det ga åtte funn: tre om nøkkelen, to om æ, ø og å, ett om trådene i webserveren, ett om porten og ett om beskjeder som bare viste til README-en. Kl. 12:04 avgjorde vi at skriptet stopper en annen versjon av OSE Signal på porten, men aldri et annet program (`7b784f0`). 3.5d (PR #94) ble flettet kl. 17:40 i `5e01a4f`. Nå stoppes den andre versjonen før uv. Om den heller skal stoppes rett før webserveren (BH5), står åpent i spesifikasjonen.

Kl. 15:50 og 16:15 avgjorde vi at prompten versjon 3 skulle bygges og flettes samme kveld (`153aba8`). Den skulle få med hvor lenge signalet har vart, og fra børsometeret hvor mange aksjer som steg og falt, og om bransjen steg eller falt. Prøvekjøringen i §43 for børsdagen 23.10 ga 12 bestått og 3 stoppet, mot 15 av 15 med versjon 2. Etter svaret kl. 21:49 (`43e7717`) ble prompten og kontrollen rettet, og §44 ga 11 bestått og 4 stoppet. Begge gangene ble arbeidet stoppet før flettingen, og PR #95 ble ikke flettet 24.10. Kl. 23:23 avgjorde vi ett forsøk til, der modellen får ferdig ordlyd for dagene. Det fortsetter 25.10.

Om kvelden rettet vi fire ting i dokumentene, etter instruksjonen kl. 23:30. PLT og WWI byttet plass i §42 (`8bb33e6`), og lista over testene for dokumentene ble ført (`3a55d4e`). Spesifikasjonen 3.5d fikk en linje om at vi så «API token» under «Dashboard» kl. 12:16 (`61b9bb9`). Og under story 3.4 og 8.15 står det nå at kanten for dem som skilte seg ut, er oransje, ikke gul (`2025f2e`).

**Utfordringer**

1. **CI rød på main etter tegningene.**
   *Problem:* CI-kjøringen på `2b09ad4` feilet med 3 feil. Testene for bildene og for «Mappestruktur» kjente ikke den nye mappa, og `AVTRYKK_I_PILENE` var ikke satt på nytt. Instruksjonene sa at testene for dokumentene skulle kjøres før push, men hvilke tester det var, sto ikke i repoet, og `tests/test_docker.py` var ikke blant dem som ble kjørt.
   *Løsning:* rettet i `6a2ad5d` kl. 15:41, og CI ble grønn. Om kvelden førte vi lista i `docs/kvalitetssikring.md` (`3a55d4e`): seks filer, også `tests/test_docker.py`. Instruksjonene kl. 20:00 og 21:51 ba om den i tillegg før hver push.
   *KI sin rolle:* Claude Code skrev i Utført-linjene kl. 10:23 og 13:07 at uttrykket ikke sto i repoet, og valgte selv fem testfiler. Rådet i chatten brukte uttrykket videre i instruksjonene uten å definere det. Claude Code fant feilen i CI og rettet den. Rådet skrev lista inn i instruksjonen kl. 23:30, og gruppen ga den.

2. **Kontrollen som slapp gjennom feil, og modellen som skrev dagene selv.**
   *Problem:* i §43 slapp kontrollen gjennom tre tekster som sa at både trenden og interessen ga utslag, der bare trenden ga det. Kontrollen sjekket ikke utsagn om én sjekk. Samtidig stoppet den tre tekster på «Ingen sjekk ga …», selv om utsagnet var riktig. Flere sa «minst» om dagene uten at grunnlaget hadde merket. §43 sier fem og opptellingen i §44 seks, og det spriket står åpent. I §44 ble de feilene stoppet, men modellen skrev dagene med egne ord. Tre tekster sa «minst én børsdag» uten merket, og én sa «det tredje på rad» der dagene var 1.
   *Løsning:* etter svaret kl. 21:49 ble prompten og kontrollen rettet, og hver av de 15 tekstene i §44 ble lest mot grunnlaget. Ingen av dem som besto, sa noe feil, men fire ble stoppet, og det er over grensen. Kl. 23:23 avgjorde vi at modellen skal få ferdig ordlyd for dagene.
   *KI sin rolle:* rådet i chatten skrev instruksjonene og grensene. Claude Code bygget versjon 3, leste tekstene som besto, mot grunnlaget, fant de tre om interessen og stoppet før flettingen begge gangene. Gruppen avgjorde rettingen kl. 21:49 og forsøket kl. 23:23.
   *Avklart 2026-10-25:* spriket var to måter å telle på, ikke to ulike funn. Talt på nytt i `ki-proeve-v3.db` sier seks tekster «minst» om dagene uten merket: fem foran et antall børsdager, og TEL med «fordi feltet dager er minst» som den sjette. §43 talte de fem og nevnte TEL for seg, og §44 talte alle seks. De 9 i tabellen er disse seks og de tre om interessen, uten dobbelttelling. Ført under resultatet i §43.

3. **Ord i instruksjonene som ikke stemte med repoet.**
   *Problem:* tre ganger stemte et ord ikke med repoet. Svarene kl. 11:39 og 15:21 og instruksjonen kl. 13:42 kalte kanten for dem som skilte seg ut, gul. I `stil.css` er den oransje, og gult betyr 3 av 3. 3.5d sa at den andre versjonen skulle stoppes «før uv og hentingen», og gjennomgangen (BH5) spurte om den heller skal stoppes rett før webserveren. Instruksjonen kl. 23:30 sa at bildet av «API token» kommer «i 3.4f», men 3.4f er datoen i fotnoten.
   *Løsning:* linjene om kanten fikk begge fargene, sterk og lys oransje, etter svaret kl. 23:54 (`2025f2e`). «I 3.4f» ble tatt bort etter svaret kl. 23:52 (`61b9bb9`). BH5 står åpent.
   *KI sin rolle:* rådet i chatten skrev instruksjonene, og ordet «gul» sto også i våre egne svar. Claude Code fant da tegningene ble lagt inn, at «gul» ikke stemte med koden, og førte det som åpent punkt. Blind Hunter i gjennomgangen til Claude Code fant BH5. Kl. 23:30 stoppet den på kanten og på 3.4f, i stedet for å velge selv. Gruppen avgjorde.

4. **Ollama svarte ikke.**
   *Problem:* instruksjonen kl. 20:00 krevde at Ollama svarte på 127.0.0.1:11434, og steg 0 stoppet kl. 20:01. Beskjedene kl. 20:03 og 20:04 sa at Ollama var startet, men steg 0 stoppet igjen.
   *Løsning:* Ollama er ikke installert på Windows. Den kjører i Docker i dette repoet, og Docker Desktop kjørte ikke. Beskjeden kl. 20:06 sa at Docker Desktop kjørte nå, og `docker compose up -d ollama` startet bare Ollama-tjenesten. Da stemte steg 0. Fra instruksjonen kl. 21:51 skal Ollama-containeren stå oppe til slutt.
   *KI sin rolle:* Claude Code stoppet tre ganger i steg 0 og fant kl. 20:04 at Ollama kjører i Docker. Gruppen startet Docker Desktop og ga beskjeden kl. 20:06.

Det vi lærte: da prompten ba om navnet på sjekken, fikk modellen fortegnene riktig i §44, men ikke dagene. Derfor bør koden skrive tallene, og modellen bare ordene rundt dem. Hver tekst leses mot grunnlaget, ikke bare mot svaret fra kontrollen: i §43 slapp tre feil gjennom en kontroll som sa bestått. Ord som går igjen i instruksjonene, som «testene for dokumentene», defineres i repoet, ellers velger hver økt sin egen betydning. Og vår egen prøve av demoen og den ekte versjonen fant fjorten funn som testene ikke hadde funnet.

---

## 25.10.2026 – Appen skriver dagene, fire PR-er med prompten, og hovedveien i README-en

*Joakim og Marian.*

Natta begynte med tredje forsøk med versjon 3, etter svaret 24.10 kl. 23:23 (`6fc31fd`). Modellen fikk ferdig ordlyd for dagene, laget av koden. Prøvekjøringen i §45 for børsdagen 23.10 ga 13 bestått og 2 stoppet, fordi VAR og TEL skrev «det første signalet». Av demotekstene ble 3 av 13 stoppet, blant dem KVST, så bildet i README-en viser nå BRFE. Arbeidet stoppet før flettingen kl. 00:42. Kl. 00:50 ville vi prøve igjen, og kl. 00:51 avgjorde vi at modellen ikke får dagene i det hele tatt (`c89e61c`). Appen skriver dem selv i en setning rett under KI-teksten, fra `src/dagene.py`. I §46 besto 15 av 15, og ingen tekst nevnte dagene. Men hele settet ga én feil, `tests/test_historikken.py::TestLesingen::test_siden_leser_en_gang_per_maaned`, fordi setningen gjorde ett oppslag til i basen. Arbeidet stoppet kl. 01:23.

Kl. 11:04 avgjorde vi at testen godtar nøyaktig ett oppslag til, og at en annen dag enn i dag får sin egen ordlyd (`7b211b4`). Gjennomgangen kl. 11 fant 48 funn, og de med dom high ble rettet i `21cebff` og `fa6b9bc`. Kontrollen ble endret, så §46 ble kjørt på nytt, og den ga fortsatt 15 av 15. CI feilet i 6 tester, fordi klokka i de nye testene sto på 31.10 kl. 23, som er 1.11 i Oslo når CI kjører i UTC. Det ble rettet i `e57a41c`. To funn med dom medium gikk til oss. Kl. 12:12 tok vi «for første gang» ut av setningen, fordi tellingen gjelder dagene på rad, og «fortsatt», «lenge» og «uke» stoppes som før. Kl. 12:19 fikk en annen dag enn i dag sin egen ordlyd (`c474d60`). Neste gjennomgang fant ett funn med dom high: kontrollen slapp gjennom appens egen setning når modellen skrev den. Det ble rettet i `e150117`, og §46 ga 15 av 15 også da. PR #95 ble flettet kl. 13:11 i `0c25686`, og versjon 3 brukes fra hentingen mandag 26.10.

Kl. 11:32 avgjorde vi hovedveien i «Kom i gang»: dobbeltklikket fra 3.5a først, Docker som den andre og uv i terminalen som den tredje. 3.5b og 3.5c bygges ikke, fordi demoen virket i vår prøve 24.10, og forprøvens funn er rettet i 3.5d. Kl. 11:49 avgjorde vi at dobbeltklikket bare bruker uv, også når Docker kjører. Svarene ble ført under story 3.5 26.10 (`dde8733`). README-en er ikke endret ennå. Det bygges i 3.5f.

Om kvelden kom tre PR-er til med prompten. 10.2f (PR #96) endret grunnen i prompten, fordi siden ikke lenger sier «for første gang» (svarene kl. 18:34 og 18:35), og ble flettet kl. 19:40 i `a9c3bdd`. 10.2g (PR #97) ga prompten en regel for retningen Ingen, etter at modellen hadde skrevet «Signalet er Ingen, fordi …», og la promptens avtrykk i hver rad i `src/demo_ki_tekster.json` (svarene kl. 19:54 og 19:56). Den ble flettet kl. 20:45 i `2aa7745`. 10.2h (PR #98) la til ordstillingen etter «fordi» og rekkefølgen på sjekkene (svaret kl. 20:54). Den stoppet før flettingen kl. 22:03, fordi linja om rekkefølgen ikke ble fulgt i DNO. Kl. 22:11 avgjorde vi at tekstene er riktige, og at avviket står åpent. Instruksjonen kl. 23:16 stoppet i steg 0 fordi klokka var over 23:15, og vi overstyrte grensen kl. 23:23. PR #98 ble flettet kl. 23:25 i `998dadd`. Prøvekjøringene §47, §48 og §49 ga alle 15 av 15 uten feil. Alle tre ble flettet med `PROMPTVERSJON` «3», fordi ingen tekst i basen har versjon 3 ennå.

Kl. 20:02 førte vi oppføringen for 24.10 (`17df1ce`), og kl. 21:20 talte vi «minst» i §43 på nytt (`17b6c34`). Det var seks tekster, og spriket mot §44 var to måter å telle på. Dagens 20 kall gikk til §50 kl. 23:36–23:37, etter svaret kl. 21:48 (`7127f3c`). Det var de 20 neste «Common Stock» i lista, fra CODE til GOD. Alle 20 ga rader, ELOO bare 14 handelsdager, og den beste kom på plass 122 av 206 (`e6acc0a`). Til slutt talte vi testene på nytt: 49 testfiler og 3656 tester på `d183856`, med 3649 bestått og 7 hoppet over i CI (`992996c`).

**Utfordringer**

1. **Modellen som skrev dagene selv.**
   *Problem:* i §44 skrev modellen dagene med egne ord. I §45 fikk den ferdig ordlyd, men to tekster sa «det første signalet», og ti satte ordlyden klønete inn i setningen. Kontrollen måtte stoppe stadig nye former.
   *Løsning:* kl. 00:51 avgjorde vi at appen skriver dagene, og at modellen ikke nevner dem. §46 ga 15 av 15. Kl. 12:12 tok vi bort «for første gang», fordi tellingen gjelder dagene på rad.
   *KI sin rolle:* rådet i chatten skrev instruksjonene for forsøkene. Claude Code bygget dem, leste hver tekst mot grunnlaget og stoppet før flettingen. Blind Hunter og Edge Case Hunter fant at «for første gang» kunne være usant (BH2, ECH7). Gruppen ville prøve en fjerde gang kl. 00:50, og avgjorde kl. 00:51 at appen skriver dagene.

2. **Instruksjoner som viste til svar som ikke var ført.**
   *Problem:* instruksjonen for loggen 24.10 viste til «svaret kl. 20:00 om stoppen» i 3.5d, men det svaret fantes ikke i repoet. Svarene kl. 18:34 og 18:35, og kl. 19:54 og 19:56, sto bare i instruksjonene som brukte dem. Svarene kl. 11:32, 11:49 og 20:16 ble ikke ført 25.10.
   *Løsning:* Claude Code spurte, og svaret kl. 20:00, at BH5 står åpent, ble ført i dagsfila (`c749cd4`). Svarene i instruksjonene ble ført under story 10.2 i første steg av hver instruksjon. De tre siste ble ført 26.10 (`dde8733`).
   *KI sin rolle:* rådet i chatten skrev instruksjonene som viste til svarene. Claude Code fant at svaret kl. 20:00 manglet og spurte før den skrev, og skrev i Utført-linja at svarene kl. 19:54 og 19:56 bare sto i instruksjonen. Gruppen svarte.

3. **Samme versjonsnummer for en endret prompt.**
   *Problem:* prompten ble endret tre ganger etter flettingen av PR #95, i 10.2f, 10.2g og 10.2h, men `PROMPTVERSJON` sto som «3». Demoradene hadde ikke promptens avtrykk, så ingenting viste om en demotekst var laget med prompten slik den er nå (VG1, ECH2, BH13 i 10.2f).
   *Løsning:* kl. 18:35 avgjorde vi at versjonen står, fordi ingen tekst i basen har versjon 3, og at demotekstene og prøvekjøringen lages på nytt ved hver endring. Fra 10.2g har hver demorad promptens avtrykk, og `test_en_rad_med_et_annet_promptavtrykk_avvises` i `tests/test_demo_ki.py` feiler hvis det ikke stemmer. Kl. 20:54 avgjorde vi at enhver endring i prompten gir en ny versjon fra hentingen mandag 26.10.
   *KI sin rolle:* gjennomgangen til Claude Code fant at demoradene manglet avtrykket. Rådet i chatten foreslo avtrykket i hver demorad. Gruppen avgjorde unntaket og når det slutter.

4. **Gjennomganger som fant nye feil med dom high i hver runde.**
   *Problem:* hver runde med 10.2e fant nye feil med dom high. Kl. 00:40 ble ECH1, BH3, ECH5, BH1 og ECH7 rettet, kl. 11:32 BH1, ECH6 og VG1 (samme feil) og ECH1, og kl. 13:00 ECH1: kontrollen slapp gjennom appens egen setning om dagene. Hver retting i kontrollen krevde §46 på nytt.
   *Løsning:* feilene ble rettet før flettingen, og §46 ble kjørt på nytt mot en ny kopi av basen hver gang. PR #95 ble flettet først da ingen funn med dom medium eller høyere sto urettet. I 10.2f, 10.2g og 10.2h fant gjennomgangen ingen med dom high.
   *KI sin rolle:* Blind Hunter, Edge Case Hunter og Verification Gap i gjennomgangen til Claude Code fant feilene, og Claude Code rettet dem. Gruppen avgjorde funnene med dom medium som Claude Code ikke kunne rette selv, kl. 12:12 og 12:19.

Det vi lærte: koden skriver tall og dager, og modellen bare ordene rundt dem. I tre forsøk fant modellen nye måter å skrive dagene på, og først da appen skrev dem, ga §46 15 av 15. En avgjørelse føres i repoet før en instruksjon viser til den, ellers må økten stoppe og spørre. En endret prompt betyr nye demotekster og en ny prøvekjøring, og avtrykket i demoradene viser at de hører sammen. Og et versjonsnummer kan bare stå mens ingen tekst i basen har det. Fra hentingen mandag 26.10 gir enhver endring en ny versjon.

---

## 26.10.2026 – Fire PR-er flettet, hentingen som nesten ble glemt, og sesjonsloggen fra faglærer

*Joakim og Marian.*

Natta begynte med oppføringen for 25.10 (`da0dd8a`) og 8.6b, børsometeret som tavla, etter svarene 24.10 kl. 11:54 og 25.10 kl. 21:41 (`9d64d4f`). Arbeidet stoppet kl. 01:59, fordi to tester feilet, se utfordring 3. Om morgenen ble de rettet etter svaret kl. 08:43 (`de1cd7d`), og 8.6b stoppet før flettingen kl. 09:29, som instruksjonen sa. Funnene som gikk til oss, blant dem rekkefølgen i kartet, avgjorde vi kl. 13:00, 13:07 og 15:21 (`85d71c4`). PR #99 ble flettet kl. 16:32 i `7f6d9e4`. De to gjennomgangene fant 27 og 23 funn.

Samme dag ble tre PR-er til flettet. 3.5e (PR #100) stopper den andre versjonen rett før webserveren, etter svaret 24.10 kl. 20:00, og ble flettet kl. 10:33 i `dbfa0b9`. 3.5f (PR #101) gjorde dobbeltklikket til hovedveien i «Kom i gang», etter svaret 25.10 kl. 11:32, og ble flettet kl. 13:31 i `8cd20b3`. 8.0f (PR #102) la hjelpen ved «?» i et fast felt som ikke dekker siden, etter svarene 21.10 kl. 22:47 og 24.10 kl. 11:31 og 11:34, og ble flettet kl. 18:53 i `238ef18`. Gjennomgangene fant 12, 32 og 33 funn, og ingen med dom medium eller høyere sto urettet ved flettingen.

Kl. 18:10 og 19:37 la faglærer inn skillen `sesjonslogg` og delen «## Sesjonslogg» i `CLAUDE.md` (`499ab97` og `5ba12b9`). Kl. 19:14 svarte vi at skillen ventet til vi visste mer, og kl. 21:09 at den brukes fra nå. Instruksjonen kl. 21:10 stoppet i steg 0, se utfordring 2.

Kl. 22:50 stoppet målingen med kallene som var igjen, i steg 0: kvoten sto på 2026-10-25, så hentingen for 26.10 var ikke gjort. Instruksjonen for hentingen kom kl. 22:54 (`6de5fef`), og hentingen gikk kl. 22:56–22:57 med kode 0 og 16 kall. Det var den første med prompten versjon 3. Alle 15 KI-tekstene besto kontrollen, og bare GJF ga utslag på interesse. Kl. 22:58 avgjorde vi at hentingen blir en jobb i Oppgaveplanlegging. Målingen kom på nytt kl. 23:05, og de 4 kallene gikk til §51 i `malinger.md` kl. 23:07–23:08 (`d7b964c`): GOLDR, GRONG, GYL og HAV, alle med 67 rader, på plass 136, 195, 209 og 151 av 210. Bonuskvoten ble ikke brukt.

Kl. 23:00 avgjorde vi at «Kom i gang» får fem korte steg og resten bak piler (`54d4714`). 3.5g ble bygget natt til 27.10 i PR #103 og stoppet før flettingen kl. 00:30, som instruksjonen sa. Teksten fram til første pil gikk fra 1571 til 201 ord. Gjennomgangen fant 34 funn, og to med dom medium, BH3 og ECH7, gikk til oss fordi de gjaldt avgjørelsen kl. 23:00. PR #103 ble flettet 28.10 i `27ccf82`.

**Utfordringer**

1. **Hentingen som nesten ble glemt.**
   *Problem:* hentingen går bare når noen gir instruksjonen for den, og 26.10 var den ikke gitt da målingen ble limt inn kl. 22:50. Målingen stoppet i steg 0, fordi kvoten sto på 2026-10-25 og `data/raa/` ikke hadde noen fil for 26.10. Instruksjonene for hentingen har grensen kl. 23:30, og en kveld uten henting blir en vurdering som mangler for alltid (AD-7).
   *Løsning:* instruksjonen for hentingen kom kl. 22:54, og hentingen gikk kl. 22:56, 34 minutter før grensen. Målingen kom etterpå, kl. 23:05. Kl. 22:58 avgjorde vi at hentingen blir en jobb i Oppgaveplanlegging. 2.3d ble flettet 28.10 i `817b331` (PR #104), og jobben går første gang torsdag 29.10.
   *KI sin rolle:* rådet i chatten hadde ikke skrevet instruksjonen for hentingen og trodde den gikk av seg selv. Det står i instruksjonen 28.10 kl. 21:15, ikke ellers i repoet. Claude Code fant i steg 0 at hentingen ikke var gjort, og stoppet uten å bruke kallene. Gruppen ga instruksjonen for hentingen og avgjorde jobben.

2. **En instruksjon som ville stått mot teksten til faglærer.**
   *Problem:* instruksjonen kl. 21:10 skulle føre svaret kl. 19:14 og gi `CLAUDE.md` en linje om at skillen `sesjonslogg` ikke kjøres. Men `git pull --ff-only` i steg 0 hentet `5ba12b9`, der faglærer etter svaret hadde skrevet skillen om og lagt «## Sesjonslogg» nederst i `CLAUDE.md`. Linjen ville stått mot den nye delen, og skillen nevnte ikke lenger `book`, som svaret bygget på.
   *Løsning:* ingenting ble skrevet. Svarene kl. 19:14 og 21:09 ble ført 27.10 i `67e34dda`, og skillen brukes. De to instruksjonene som stoppet i steg 0, kl. 21:10 og 22:50, ble ikke lagret før de stoppet. De ble ført i ettertid kl. 23:03 etter svaret kl. 23:02 (`55b8560`).
   *KI sin rolle:* rådet i chatten skrev instruksjonen ut fra svaret kl. 19:14, uten `5ba12b9`. Claude Code fant commiten i steg 0, så at punkt b ikke stemte lenger (regel 3), og stoppet. Den lagret ikke instruksjonene før den stoppet, mot regel 18. Gruppen avgjorde at skillen brukes.

3. **Tester som sto mot en ny avgjørelse.**
   *Problem:* kl. 01:59 feilet to tester i hele settet for 8.6b. Den ene krevde søylene på børsometeret, som avgjørelsen 24.10 kl. 11:54 tar ut. Den andre delte velgerne i `stil.css` på komma, så de nye reglene feilet. Om morgenen ga punkt c 9 punkter under «Ferdig», mot høyst 8 i testen fra 16.10.
   *Løsning:* instruksjonen kl. 08:46 rettet testene (`706c6c5`), og svaret kl. 09:04 ga ett punkt med 20 ord (`7dd0ccb`). Hele settet ga 0 feilet før PR #99 ble flettet.
   *KI sin rolle:* rådet i chatten skrev instruksjonene. Claude Code fant feilene i hele settet og stoppet, som instruksjonen sa, i stedet for å rette testene selv. Gruppen svarte kl. 08:43 og 09:04.

Det vi lærte: det som skal skje hver kveld, bør ikke hvile på at noen husker det. Hentingen 26.10 gikk 34 minutter før grensen, og derfor ble 2.3d bygget. En instruksjon som bygger på et svar, kan være gammel når den limes inn. `git pull` i steg 0 fant `5ba12b9`, og regel 3 stoppet linjen. En instruksjon lagres før den stopper, også når den stopper i steg 0. Og en PR som stopper før flettingen, er ikke tapt tid: 8.6b stoppet to ganger og ble flettet samme dag etter svarene våre.

---

## 27.10.2026 – Sesjonsloggen som stoppet, hentingen kl. 22:00, og 4 kall som ikke ble brukt

*Joakim og Marian.*

Kl. 06:09 kom instruksjonen om å ta i bruk sesjonsloggen fra faglærer. Svarene 26.10 kl. 19:14 og 21:09 ble ført i dagsfila (`67e34dda`), men arbeidet stoppet i steg 2 kl. 06:13 (`fa9cea29`), fordi to tester sto mot rekkefølgen, se utfordring 1. Kl. 06:31 svarte vi at punktet om `.logs/` i README-en og de første loggfilene kommer i samme commit denne ene gangen. Kl. 06:09 svarte vi også på funnene i 3.5g: en kort linje for Linux under stegene, at hver henvisning til et steg under «Står du fast?» sier hvilken vei den gjelder, at radene D1–D6 i §9 i kvalitetssikringen følger stegene, og at 3.5g flettes når alt er grønt. Ingen av svarene ble ført 27.10, se utfordring 3. Mellom kl. 06:13 og 21:40 ble det ikke committet noe.

Instruksjonen for hentingen kom kl. 21:28 og ventet til 21:40, som steg 0 sier (`afcf5020`). Hentingen gikk kl. 22:00:13–22:00:46 med kode 0 og 16 kall, den andre med prompten versjon 3. Alle 15 KI-tekstene besto kontrollen, og NHY, TEL, GJF og DNO ga utslag på interesse. En andre kjøring brukte 0 kall (`b17bda66`).

Etter hentingen var det 4 kall igjen, og Utført-linja sa at de venter på en egen instruksjon. Den kom ikke, og kvotesjekken 28.10 kl. 07:24 viste 16 kall brukt 27.10. Føringen 28.10 sier at de skulle måle de 4 neste på lista etter HAV. Av svaret kl. 20:58: jobben for hentingen ble ikke bygget 27.10, som avgjort kl. 22:58 dagen før. Den bygges 28.10 og går første gang torsdag 29.10. Onsdag hentes det med instruksjonen som vanlig, fordi det som går hver kveld, ikke endres samme dag. Svarene ble ført 28.10 (`0d5e9228`), og 2.3d ble flettet 28.10 kl. 11:40 i `817b331` (PR #104).

**Utfordringer**

1. **To tester som sto mot rekkefølgen i instruksjonen.**
   *Problem:* steg 2 skulle lenke `.logs/` i «Mappestruktur», og steg 3 skulle så committe bare loggfilene, som skillen sier. `test_mappestrukturen_lenker_til_stier_i_repoet` i `tests/test_docker.py` krever at hver sti i «Mappestruktur» er en lenke til noe som finnes og er sporet, så lenken feiler før mappa finnes. `test_mappestrukturen_forklarer_alt_i_rota` krever at hver sporet mappe i rota er lenket der, så loggcommiten feiler før `.logs/` er lenket. Én av commitene ville feilet uansett rekkefølge.
   *Løsning:* Claude Code stoppet kl. 06:13, uten commit i steg 2 og uten loggfil. Svaret kl. 06:31: README-en og de første loggfilene i samme commit denne ene gangen, fordi teksten til faglærer i `CLAUDE.md` sier at gruppens regler for commit går foran skillen. Det ble gjort 28.10 i `bf2707c2`, og regel 24 kom i `ae5b3308`.
   *KI sin rolle:* rådet i chatten skrev instruksjonen med rekkefølgen. Claude Code fant at testene sto mot den, og stoppet i stedet for å velge en rekkefølge selv. Gruppen avgjorde kl. 06:31.

2. **Arbeid som venter på en instruksjon.**
   *Problem:* 2.3d skulle bygges 27.10, etter svaret 26.10 kl. 22:58, men det ble ikke committet noe mellom kl. 06:13 og 21:40, og jobben ble ikke bygget. De 4 kallene som var igjen etter hentingen, ventet på en instruksjon som ikke kom. Ubrukte kall forsvinner ved midnatt GMT, kl. 01:00 hos oss (regel 15), så de gikk tapt.
   *Løsning:* svaret kl. 20:58: jobben bygges 28.10 og går første gang torsdag 29.10, og onsdag hentes det med instruksjonen. 2.3d ble flettet 28.10 i `817b331`. Jobben gjelder hentingen, ikke målingene med kallene som er igjen, så de trenger fortsatt en instruksjon.
   *KI sin rolle:* Claude Code bruker ingen kall og bygger ingenting uten avtale (regel 6 og 9), så både kallene og 2.3d ventet. Den skrev i Utført-linja kl. 22:01 at de 4 kallene venter på en egen instruksjon. Ingen instruksjon for dem ble skrevet 27.10. Gruppen avgjorde kl. 20:58 når jobben bygges.

3. **Svar som ikke ble ført samme dag.**
   *Problem:* svarene 26.10 kl. 22:58 og 27.10 kl. 06:09, 06:31 og 20:58 sto ikke i repoet 27.10, bare i chatten. Utført-linja 28.10 kl. 07:30 sier at svarene kl. 22:58, 06:31 og 20:58 ikke står i repoet utenom instruksjonen. Føringen 28.10 sier at det var svaret kl. 20:58 som sa at de 4 kallene ikke ble brukt. Men de 4 kallene var først igjen etter hentingen kl. 22:00–22:01, og dagskvoten gikk ut kl. 01:00. Hvilket klokkeslett den delen av svaret har, står åpent.
   *Løsning:* svarene kl. 22:58, 06:31 og 20:58 ble ført 28.10 kl. 07:26 i `0d5e9228`, og svaret kl. 06:09 kl. 19:24 i `6537872`, i første steg av instruksjonene som brukte dem.
   *KI sin rolle:* rådet i chatten skrev svarene inn i instruksjonene. Claude Code førte dem i første steg og skrev i Utført-linja at de bare sto i instruksjonen. Spriket i klokkeslettet fant Claude Code da denne oppføringen ble skrevet. Gruppen svarte.
   *Avklart 2026-10-28 (instruksjonen kl. 22:15):* svaret kl. 20:58 sa bare at de 4 kallene skulle gå til målingen. At de ikke ble brukt, ble ført 28.10 etter kvotesjekken kl. 07:24 (`0d5e9228`) og er ikke en del av svaret. Det åpne punktet om klokkeslettet er dermed lukket.

Det vi lærte: en instruksjon sjekkes mot testene før den sendes. To tester som alt fantes, stoppet rekkefølgen kl. 06:13, og 26.10 gjaldt det samme 8.6b. En avgjørelse føres i repoet før den siteres. Ellers blir både klokkeslettet og innholdet usikkert, som for svaret kl. 20:58. Og det som venter på en instruksjon, går tapt når instruksjonen ikke kommer. Kvoten nullstilles kl. 01:00, og 4 kall forsvant. Hentingen hver kveld har nå en jobb, men målingene med kallene som er igjen, har det ikke.

---

## 28.10.2026 – Hentingen som jobb, to PR-er flettet, og 2.13 bygget i natt

*Joakim og Marian.*

Kl. 07:24 kom instruksjonen om sesjonsloggen videre. Svarene 26.10 kl. 22:58 og 27.10 kl. 06:31 og 20:58 ble ført i dagsfila (`0d5e9228`), regel 24 kom i `CLAUDE.md` (`ae5b3308`), og den første loggfila kom sammen med `.logs/` i «Mappestruktur» i `bf2707c2` kl. 07:30, som avgjort kl. 06:31. Etter det fikk hver instruksjon en sesjonslogg, åtte loggfiler i alt 28.10.

2.3d, hentingen som jobb i Oppgaveplanlegging, ble bygget fra kl. 10:34 i PR #104 og stoppet før flettingen kl. 11:23. Kl. 11:34 avgjorde vi BH6 og ECH5: ingen lås, og alltid den lokale modellen (`ee82976e`). PR #104 ble flettet kl. 11:40 i `817b331a`, med 30 funn i triagen. Jobben ble lagt inn med første kjøring 29.10 kl. 22:15. Kjørt for hånd kl. 11:42 stoppet den før hentingen med 0 kall, fordi commiten fra midnatt ikke hadde skriptet ennå (Prøve 4 i `docs/kvalitetssikring.md`, `b9c06097`).

Kl. 19:21 kom 3.5g videre, med svarene 27.10 kl. 06:09 og 28.10 kl. 11:19 og 11:23 (`6537872`). PR #103 ble flettet kl. 20:01 i `27ccf82`, med 36 funn og ingen med dom medium eller høyere, se utfordring 4. Kl. 20:58 fikk PRD-en «Kort fortalt» øverst, 396 ord, etter svarene 27.10 kl. 00:08 og 28.10 kl. 11:30 (`f0f67959` og `c4142edf`). Oppføringene for 26.10 og 27.10 kom her kl. 21:20 (`7881105a`).

Instruksjonen for hentingen kom kl. 21:56 (`02b768c0`), den siste for hånd før jobben. Hentingen gikk kl. 22:00:01–22:00:49 med kode 0 og 16 kall, alle 15 KI-tekstene besto kontrollen, og NHY og TEL ga utslag på interesse. Etter svaret kl. 07:23 (`102ecb0c`) gikk de 4 kallene som var igjen, til §52 i `malinger.md` kl. 22:17 (`1721d9f2`): HAVI, HBC, HDLY og HERMA, på plass 173, 176, 172 og 199 av 214. Bonuskvoten ble ikke brukt.

Kl. 22:17 avgjorde vi at 2.13, målingen jobben kjører hver kveld med kallene som er igjen, bygges i natt (`4e985641`). Den ble bygget fra kl. 22:38 til 00:16 i PR #105, i to instruksjoner, med svarene kl. 23:19, 23:22 og 23:36 imellom (`c2035716`). De to gjennomgangene fant 38 og 25 funn. PR #105 stoppet før flettingen, som begge instruksjonene sa. 29.10 kl. 09:20 svarte vi på de to spørsmålene som sto igjen (`5b05db38`), og PR-en flettes torsdag kl. 23:50.

**Utfordringer**

1. **En test som var avhengig av maskinen.**
   *Problem:* CI feilet i steget «Kveldshentingen på Windows» to ganger: på main på `1721d9f` (40770982416), som bare endret `epics.md` og `malinger.md`, og på grenen for 2.13 på `ab7b967` (40777327364). Testen for hele jobben, `test_hele_jobben_uten_docker_henter_uten_ki_og_gir_koden_fra_hentingen` i `tests/test_kveldshenting.py`, gikk ut fra at Docker ikke svarte. På runneren svarte en docker innen fristen på 1 s, så skriptet stoppet Ollama, og loggen fikk en annen linje enn testen ventet.
   *Løsning:* i `441b922c` i PR #105 står en falsk `docker.cmd` først i PATH i testene for jobben. Den feiler alltid og skriver kallene ned, og testen krever at den er spurt. CI ble grønn på grenen (40784071691 og 40785774200). Fra instruksjonen kl. 23:41 godtar steg 0 at siste CI-kjøring på main har feilet bare i dette steget.
   *KI sin rolle:* testen kom fra 2.3d og ble skrevet av Claude Code. CI fant feilen. Instruksjonen kl. 23:41 foreslo den falske docker, og Claude Code bygget den og fant at feilen på main hadde samme årsak, ikke 2.13. Gruppen ga instruksjonen.

2. **En ny migrasjon mens jobben kjører hver kveld.**
   *Problem:* jobben kjører koden fra commiten ved midnatt på `origin/main` (`test_jobben_bruker_commiten_fra_midnatt_paa_origin_main`), og 2.13 har en ny migrasjon. Når PR #105 flettes, avgjør hvilken kode jobben kjører kvelden etter.
   *Løsning:* svaret 28.10 kl. 23:22: 2.13 flettes torsdag 29.10 kl. 23:50, etter jobbens siste kjøring og før midnatt, så jobben fredag kjører den nye koden. Rekker det ikke før 23:59, flettes det ikke den kvelden. Svaret står under story 2.13 i `epics.md`.
   *KI sin rolle:* Claude Code stoppet før flettingen, som instruksjonene sa, og la de to spørsmålene om funnene fram for gruppen. Gruppen avgjorde tidspunktet.
   *Avklart 2026-10-29 (instruksjonen kl. 21:03):* faren var at jobben stopper når basen er nyere enn koden. Edge Case Hunter fant den mens jobben går (ECH5), rådet i chatten fant den om dagen, og gruppen valgte tidspunktet.

3. **En linje som sa mer enn svaret.**
   *Problem:* instruksjonen kl. 07:24 førte svaret 27.10 kl. 20:58 med en linje om at de 4 kallene ikke ble brukt. Den linjen kom fra rådet i chatten, ikke fra svaret, og de 4 kallene var først igjen etter hentingen kl. 22:00–22:01.
   *Løsning:* en Rettet-linje i dagsfila 28.10 og en Avklart-linje i oppføringen 27.10 over, begge i `102ecb0c` kl. 22:16. Svaret sa bare at kallene skulle gå til målingen.
   *KI sin rolle:* rådet i chatten skrev linjen inn i instruksjonen. Claude Code fant spriket da oppføringen 27.10 ble skrevet kl. 21:20 og førte det som åpent punkt (regel 12). Gruppen avgjorde i instruksjonen kl. 22:15 hva svaret sa.

4. **Et råd om tid uten å se på klokka.**
   *Problem:* rådet i chatten sa at 3.5g ikke rakk å bli flettet samme kveld, uten å sjekke klokka. Det står ikke i repoet utenom instruksjonen 29.10 kl. 11:02.
   *Løsning:* gruppen sa fra. Instruksjonen kl. 19:21 sjekker klokka i steg 0, før 20:00, og stopper før flettingen hvis den er over 21:20. PR #103 ble flettet kl. 20:01.
   *KI sin rolle:* rådet i chatten tok feil om tiden. Claude Code sjekket klokka i steg 0, kl. 19:21. Gruppen fant feilen.

Det vi lærte: en test skal styre det den er avhengig av. Testen for jobben var grønn på én maskin og rød på en annen, til den falske docker tok bort valget. Det som går hver kveld, avgjør når noe kan flettes: med jobben er midnatt grensen for hvilken kode som kjører dagen etter. En avgjørelse føres med gruppens ord, ikke med det rådet i chatten la til, ellers må den rettes etterpå, som i `102ecb0c`. Og en KI kan ta feil om tid. Den må sjekke klokka før den sier hva som rekker, slik steg 0 gjør.

---

## 29.10.2026 – Porttester som feilet lokalt, jobben av seg selv, og 2.13 flettet kl. 23:50

*Joakim og Marian.*

Kl. 09:20 svarte vi på de to spørsmålene om 2.13 fra gjennomgangen: fra kl. 23:45 går målingen uansett hvor mange av de 15 som mangler kursen, og starter den etter midnatt, venter den som nå. Svaret ble ført under story 2.13 i `5b05db38` kl. 10:28 og i spesifikasjonen på grenen i `2d0ea174`. Samme svar sa at 8.17a bygges etter refleksjonen for 28.10, men den delen ble ikke ført før 30.10, se oppføringen under. Oppføringen for 28.10 kom kl. 11:06 (`879ea7b9`). Kl. 19:36 svarte vi om «Til faglærer» i README-en og de tre åpne punktene fra 3.5g. Det svaret ble ført 30.10 kl. 12:25 i `acc5b0e8`, i første steg av 3.5h.

Resten av dagen gikk til testblokkene for 2.13. Instruksjonen kl. 11:35 skulle legge til testen for at målingen går fra kl. 23:45 også når alle 15 mangler, men stoppet kl. 11:48 fordi hele settet ga 7 feil i `tests/test_dobbeltklikk.py`. Blokka kl. 19:36 fant de samme feilene på main, og etter svaret kl. 19:49 startet vi PC-en på nytt kl. 19:59:48. Feilen sto fortsatt i blokka kl. 20:02. Kl. 21:02 avgjorde vi at CI avgjør de 7 porttestene til feilen er rettet (`db5127e1`), se utfordring 1. Da ga hele settet bare de 7 feilene, og testen `test_gaar_fra_23_45_ogsaa_naar_alle_15_mangler` kom på grenen i `7c743d30` kl. 21:16, med Rettet-linja ved ECH5 i `63707d37`. CI var grønn på head-en (40947549000).

Kl. 22:15 kjørte jobben for første gang av seg selv. Loggen har fire kjøringer, kl. 22:15:01–22:16:26, 22:45, 23:15 og 23:45, alle uten linjer med feil, og KI-tekstene kom fra den lokale modellen. Hentingen brukte 16 kall, så 4 var igjen.

Kl. 23:50:38 ble 2.13 squash-flettet i `676fbc8b` (PR #105), etter jobbens siste kjøring kl. 23:45 og før midnatt, som avgjort 28.10 kl. 23:22. Rett før ble basen kopiert til `data/db/ose-foer-2-13-2026-10-29.db`, med samme sha256 som basen. Målingen for hånd gikk kl. 23:50:50–23:51:03 med kode 0 og de 4 kallene som var igjen, for HGSB, HKY, HPUR og HSPG. Basen fikk versjon 8. Spesifikasjonen ble done i `1cfc86f9`, og linja under story 2.13 kom i `0941bea1`, begge kl. 23:52.

**Utfordringer**

1. **Porttester som feilet lokalt av en grunn utenfor koden.**
   *Problem:* `test_start_ps1_stopper_bare_den_andre_versjonen_paa_porten` og `test_start_ps1_frigjoer_porten_rett_foer_webserveren` i `tests/test_dobbeltklikk.py` feilet lokalt i 7 tilfeller, også på main og etter omstarten. `Get-NetTCPConnection -State Listen` så ikke en Python-lytter på 127.0.0.1:8000, og `netstat -ano` viste den som `FIN_WAIT_1`. Windows-oppdateringen KB5127936 ble installert 29.10, og hele settet var grønt lokalt 28.10 kl. 23:50–00:12. At oppdateringen er årsaken, er ikke bevist. Regelen «ingen commit mens en test feiler» stoppet tre blokker på rad.
   *Løsning:* svaret kl. 21:02, ført rett under avsnittet om testene for dokumentene i `docs/kvalitetssikring.md` (`db5127e1`): til feilen er rettet, regnes hele settet lokalt som grønt når bare disse 7 feiler, og CI må være grønn på head-en. Feilen skulle undersøkes mandag, og punktet står fortsatt åpent i `.logs/marian-osen/issues.md`.
   *KI sin rolle:* Claude Code stoppet kl. 11:48, 19:43 og 20:06 i stedet for å committe, og fant at feilen også var på main, så den kom ikke fra 2.13. Gruppen avgjorde omstarten kl. 19:49 og regelen kl. 21:02.

2. **En migrasjon som ikke kan flettes mens jobben kjører gammel kode.**
   *Problem:* jobben kjører commiten fra midnatt og nekter en base som er nyere enn koden. 2.13 har migrasjonen `0008_omsetning.sql`. Flettes den om dagen, kan webserveren fra hovedkopien migrere basen samme dag, og jobben stopper samme kveld.
   *Løsning:* flettingen kl. 23:50, etter jobbens siste kjøring (svaret 28.10 kl. 23:22), med kopien av basen før og grenen i en egen worktree (regel 22). «Eller om dagen» i triagen fikk en Rettet-linje ved ECH5 i `63707d37`, og oppføringen 28.10 en Avklart-linje i `2eb10f19`.
   *KI sin rolle:* Edge Case Hunter fant faren mens jobben går (ECH5). At rådet i chatten fant den om dagen, står bare i instruksjonene kl. 19:36, 20:02 og 21:03. Gruppen valgte tidspunktet.

3. **En kontrollblokk som manglet.**
   *Problem:* steg 0 i instruksjonen kl. 23:10 krevde en Utført-linje for kontrollblokka for hentingen 29.10, men den blokka var aldri skrevet.
   *Løsning:* Claude Code stoppet kl. 23:10. Svaret kl. 23:12: steg 0 gjelder uten blokka, fordi kursene, vurderingene, KI-tekstene, kvoten og jobben alt var sjekket, og resten av kontrollen tas fredag morgen. Den ble gjort 30.10 i steg 2 kl. 10:55.
   *KI sin rolle:* rådet i chatten skrev en forutsetning som ikke fantes. Claude Code fant det i steg 0. Gruppen avgjorde.

Det vi lærte: en test som feiler av en grunn utenfor koden, avgjøres med en regel som er ført, ikke ved å se bort fra den. Regelen kl. 21:02 sier hvilke 7 tilfeller det gjelder, og at CI må være grønn. Det som går hver kveld, avgjør når en migrasjon kan flettes, og en kopi av basen tas før. Og steg 0 fanger forutsetninger som ikke stemmer, også når det er en blokk som aldri ble skrevet.

---

## 30.10.2026 – 8.17a natt til fredag, 3.5h flettet, og PC-en uten oppsyn

*Joakim og Marian.*

Kl. 00:10 kom instruksjonen for 8.17a, periodevalget i oversikten. Den stoppet før steg 1 fordi svaret 29.10 kl. 09:20 om 8.17a ikke fantes i repoet, se utfordring 1. Etter bekreftelsen kl. 00:12 ble svaret ført i `afd08c5f`, og 8.17a ble bygget fra kl. 00:16 til 01:20 i PR #106: spesifikasjonen i `a46f0187`, a, b og c i `8bd801fe`, `635205ec` og `4e40a33e`, og rettingene etter gjennomgangen i `d355ceec`. De tre mutantene ble fanget, og CI var grønn (40978782787). PR-en stoppet før flettingen, med ECH1 og VG5 som spørsmål til gruppen.

Kl. 10:45 svarte vi på dem, ført i `0d7f3ec9`: linja over tabellen sier dagen den første kursen er fra, søylene og indekslinja følger tabellens dag, og 390 px får en automatisk test. Blokka kl. 10:55 kontrollerte også jobben: fire kjøringer 29.10, alle med kode 0, og Windows Update sto ikke på pause. Punktene a, b og c kom på grenen i `16c68b1d`, `3aa2d80d` og `9c8bda28`, og rettingene etter gjennomgangen i `f583503a`, med CI grønn (41044941912).

Kl. 12:21 svarte vi på det som sto igjen. Instruksjonen for 8.17a videre stoppet kl. 12:23 fordi 3.5h ikke var kjørt, se utfordring 3, og 3.5h ble kjørt først. 3.5h gjorde «Til faglærer» i README-en til fire punkter med alle de 16 lenkene, etter svaret 29.10 kl. 19:36, og ble squash-flettet kl. 12:55:58 i `a3e60577` (PR #107).

Så kom 8.17a videre på grenen, fra kl. 13:10 til 13:55: svaret kl. 12:21 i `e51b229f`, main med 3.5h flettet inn i `4cc2b986`, e) tallet over søylene i `a0868573`, f) Rettet-linja under FR-105 i `37b7ed66`, og rettingene etter gjennomgangen i `9537f188`, med CI grønn (41058583275). Hele settet ble kjørt før hver commit som endret `src/` eller `tests/`, og bare de 7 porttestene feilet. PR #106 står som utkast. Før flettingen må gruppen se over tolkningen av FR-104 og FR-105 og avgjøre avvikene Claude Code fant i oversikten, Min liste og aksjesiden.

*Rettet 2026-11-02:* instruksjonen kl. 12:21 heter «8.17a siste rettinger», ikke «8.17a videre». «8.17a videre» var instruksjonen kl. 10:55. Det gjelder begge avsnittene over.

Fra kl. 12:00 fredag til mandag kveld var gruppen borte, og PC-en sto på uten oppsyn. Kontrollen 02.11 kl. 17:40 fant 12 kjøringer av jobben 30.10–01.11, alle med kode 0 og ingen linjer med FEIL eller STOPP. Hentingen fredag kl. 22:16 ga 15 vurderinger og 15 KI-tekster som besto kontrollen, og målingen la 4, 20 og 20 rader i `omsetning` for 30.10, 31.10 og 01.11.

*Rettet 2026-11-02:* kl. 12:00 var planen i instruksjonen kl. 10:55. Gruppen svarte kl. 12:21 og 13:09, og den siste commiten fredag er `95673e07` kl. 13:56, så PC-en sto uten oppsyn først fra fredag ettermiddag.

**Utfordringer**

1. **En instruksjon som siterte et svar før det var ført.**
   *Problem:* instruksjonen kl. 00:10 skulle føre «Avgjort 2026-10-29 kl. 09:20» om 8.17a under story 8.17, men svaret fantes ikke i repoet. Svaret 09:20 som ble ført 29.10 (`5b05db38`), gjaldt bare 2.13.
   *Løsning:* Claude Code stoppet før steg 1. Bekreftelsen kl. 00:12 sa hva gruppen svarte kl. 09:20, og at svaret skulle føres i denne instruksjonen. Det ble ført med en linje om at byggingen startet 30.10 etter midnatt (`afd08c5f`).
   *KI sin rolle:* rådet i chatten skrev svaret inn i instruksjonen uten å føre det først. Claude Code fant at det manglet (regel 3). Gruppen bekreftet ordlyden.

2. **Commits laget mens tre tester feilet.**
   *Problem:* i blokka kl. 10:55 ble a og b committet uten at `tests/test_docker.py` var kjørt. Hele settet kl. 11:19–11:29 ga 10 feil: de 7 porttestene og 3 i `tests/test_docker.py`, fordi avtrykkene bak README-bildene ikke var oppdatert. Det var i strid med steg 5.
   *Løsning:* rettet i `c4cc3cd6` kl. 11:31, med bildene tatt på nytt. Den første CI-kjøringen på grenen etter `d355ceec` er på `c4cc3cd6` (41042643003), så commitene ble ikke pushet før rettingen. Instruksjonen kl. 12:21 la til at hele settet kjøres før hver commit som endrer `src/` eller `tests/`, og det ble gjort tre ganger.
   *KI sin rolle:* Claude Code laget commitene og fant feilen selv i hele settet, og skrev bruddet i Utført-linja. Instruksjonen kl. 12:21 fra gruppen skjerpet regelen.

3. **To blokker limt inn i feil rekkefølge.**
   *Problem:* instruksjonen kl. 12:21 for 8.17a krevde at 3.5h hadde Utført-linje, men 3.5h var ikke kjørt. At rådet i chatten sendte de to på en gang, står bare i instruksjonen 02.11 kl. 21:22. Mens 3.5h ble kjørt og flettet, svarte gruppen kl. 12:24 at 3.5h tas mandag, et svar som ikke lenger kunne følges.
   *Løsning:* steg 0 stoppet kl. 12:23 uten endringer. Etter flettingen ble tre valg lagt fram, og kl. 13:09 valgte gruppen å fortsette med main som den var, så 3.5h kom med i flettingen inn i grenen.
   *KI sin rolle:* rådet i chatten sendte begge blokkene. Claude Code stoppet i steg 0, og fant etterpå at svaret kl. 12:24 kom for sent. Gruppen avgjorde kl. 13:09.

4. **PC-en uten oppsyn.**
   *Problem:* jobben skal gå hver kveld mens ingen ser på. Kontrollen 02.11 fant at Windows Update står på pause fra 30.10 kl. 12:23 til 06.11 kl. 12:22, men ikke ved kontrollen 30.10 kl. 10:54, og at Docker Desktop har kjørt siden 30.10 kl. 13:59:50. Jobbens start og stopp av Docker Desktop er derfor ikke prøvd etter 29.10. Hvem som satte pausen, er ikke slått opp.
   *Løsning:* alle 12 kjøringene gikk med kode 0, og to punkter står åpne i `.logs/marian-osen/issues.md`.
   *KI sin rolle:* Claude Code leste av oppgaven, loggene, basen og Windows Update kl. 17:40 02.11 uten å endre noe. Gruppen må avgjøre punktene.

Det vi lærte: en avgjørelse føres i repoet før den siteres. Svaret kl. 09:20 fantes bare i chatten, og blokka stoppet midt på natta. Hele settet kjøres før hver commit som endrer kode eller tester, ikke bare filene vi tror er berørt. Én blokk sendes om gangen, fordi steg 0 i den neste regner med at den forrige er ført. Og en PC uten oppsyn må kontrolleres etterpå: det som er endret på den, som pausen i Windows Update, ser vi bare når vi slår det opp.

---

## 02.11.2026 – Kontrollen etter helga, PRD-fristen 5.11, og §53 som stoppet på en test

*Joakim og Marian.*

Kl. 17:40 kontrollerte Claude Code jobbens kjøringer fra fredag til søndag, bare med lesing (`84792a30`, utført i `7b65f514`). Hva kontrollen fant, står i oppføringen 30.10. Samme dag svarte vi kl. 17:40 på spørsmålene om 8.17a: tolkningen av f står, og avvikene fra én dag per side beholdes som et felles unntak, bare som tekst. Flettingen var satt til 2.11, men blokka ble ikke limt inn i tide, så den ble flyttet til 3.11 (`ee58786b`), se utfordring 1.

Kl. 21:22 skrev vi refleksjonen for 29.10 og 30.10 (`f4caefac`). Kl. 21:16 gjenga vi beskjeden fra faglærer på emnesiden om at PRD-filen helst skal være ferdig torsdag 5.11. Vi svarte kl. 21:18 at PRD-en leses først og rettes onsdag, og det ble ført i `docs/innlevering.md` (`88827911`).

Gjennomgangen av PRD-en kom kl. 21:42 og står i `_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/gjennomganger/gjennomgang-2026-11-02-foer-fristen.md` (`95edc9e9`): 51 funn, 14 av dem de åpne punktene i §8, og 11 spørsmål til oss. `prd.md` ble ikke endret den kvelden. Vi svarte kl. 22:15 med A–D: forslagene til spørsmål 1–4, 6 og 9–11 godtas, punkt 13 og 21 står åpne, brukertesten tas senere uten dato, og en brukslogg starter 4.11.

Kl. 22:20 skulle §53 i `malinger.md` få ukas målinger fra tabellen `omsetning`. Den stoppet i steg 3 kl. 22:31, fordi `test_de_214_er_de_samme_som_i_malinger` i `tests/test_omsetning.py` feilet med §53 i fila, se utfordring 2. Etter svaret 03.11 kl. 00:40 leser testen hver § fram til neste overskrift (`58382ffb`), og §53 kom i `2abc02c4` med 48 rader og 0 med feil.

**Utfordringer**

1. **En blokk som ikke kom fram til oss.**
   *Problem:* blokka som skulle flette 8.17a 2.11, ble aldri limt inn. At rådet i chatten skrev den, men at den ikke var synlig for gruppen, står bare i instruksjonen 03.11 kl. 20:03. Repoet viser bare at flettingen ble flyttet til 3.11 fordi blokka ikke ble limt inn (`ee58786b`).
   *Løsning:* flettingen kom i en ny blokk natt til 3.11, kl. 01:09.
   *KI sin rolle:* rådet i chatten skrev blokka. Claude Code kan bare kjøre det som limes inn. Gruppen så ikke blokka, og avgjorde å flytte flettingen.

2. **En ny § som brøt en test for de gamle.**
   *Problem:* testen for §52 leste til slutten av `malinger.md`, så radene i §53 ble talt med (`assert 262 == 214`).
   *Løsning:* Claude Code stoppet kl. 22:31 uten å committe §53, og la fram tre valg. Gruppen valgte kl. 00:40 å la testen lese hver § fram til neste «## », og at den skulle prøves både med og uten §53. Den besto begge veier, og hele settet ble kjørt alene før §53 ble committet.
   *KI sin rolle:* Claude Code fant feilen og stoppet. Gruppen valgte rettingen.

Det vi lærte: en blokk regnes som kjørt først når den står i dagsfila. Det som bare finnes i chatten, er verken gjort eller avgjort. Og en test som leser et dokument, må lese det avsnittet den gjelder, ikke resten av fila, ellers stopper den neste gang dokumentet vokser.

---

## 03.11.2026 – 8.17a flettet, PRD-en rettet før fristen, og 8.17b bygget og flettet samme kveld

*Joakim og Marian.*

Kl. 01:09 kom blokka som flettet 8.17a. Svaret 2.11 kl. 17:40 ble ført under story 8.17, og unntaket fra én dag per side ble skrevet under FR-104 og FR-105 i `prd.md` med en test (`047f1f7b`). Hele settet ga 3908 bestått og bare de 7 porttestene feilet, og CI var grønn (41552952105). PR #106 ble squash-flettet kl. 01:30 i `b2e8b2c3`.

Rettingen av PRD-en kom kl. 14:41 og var ferdig kl. 16:28: §8 i `c075b54e`, kravene R1–R33 i fem commits fra `a79bd455` til `b33c1ae5`, en ny `docs/brukslogg.md` i `7d36abef`, sprint-status i `fb6d1051` og README-ens «Status» i `7f67d336`. R35 stoppet kl. 15:05, se utfordring 3. Etter svaret kl. 16:25 står linja like under «Kort fortalt» (`d8524821`). Rettingen var tenkt natt til 3.11, se utfordring 2.

8.17b ble bygget fra kl. 17:42 til 18:45 i PR #108: Min liste fikk «Sammenlign med» med en linje under hver rad for dagen man sammenligner med, en rad med eldre dag viser datoen sin (svaret kl. 14:28), og børsometeret fikk periodevalget. Spesifikasjonen i `322dd46b`, a, b og c i `5d2a9a82`, `7caab471` og `7844af63`, og rettingene etter gjennomgangen i `3c8fd278`. Hele settet ga 3934 bestått, de fire mutantene ble fanget, og gjennomgangen ga 28 funn. Bildene av demoen til PR-en viste at kolonneraden i Min liste sa «1 uke», og det ble rettet. PR-en stoppet før flettingen med tre spørsmål.

Kl. 19:25 svarte vi på dem: tolkningen står, «Velg dag» viser endringen fra dagen til siste børsdag, og fargetrinnene er de samme ved en periode (`a6df8f16`). PR #108 ble squash-flettet kl. 19:36 i `978bd1ab`, og story 8.17 er done (`23c16ad9`).

**Utfordringer**

1. **En blokk som var avkortet da den ble limt inn.**
   *Problem:* natt til 3.11 ble en blokk limt inn uten slutten. At det skjedde, og at Claude Code ikke kjørte den, står bare i instruksjonen kl. 20:03. Repoet viser ingenting av den.
   *Løsning:* steg-vakta og sluttlinja virket: en instruksjon sier hvor mange steg den har, og slutter med «SLUTT PAA INSTRUKSJONEN». Mangler noe, gjøres ingenting (regel 1).
   *KI sin rolle:* Claude Code stoppet uten å gjøre noe. Hvilken blokk det var, står ikke i repoet.

2. **Rettingen av PRD-en kom på dagtid i stedet for natta.**
   *Problem:* rettingen var tenkt natt til 3.11, men ble limt inn først kl. 14:41. 8.17b, som var avgjort å bygges «i natt» etter rettingen (svaret kl. 01:06), måtte vente.
   *Løsning:* 8.17b ble bygget kl. 17:42–18:45, og en datert linje under story 8.17 sier at rettingen ikke var limt inn natt til 3.11 (`dc8a5b08`).
   *KI sin rolle:* gruppen bestemte rekkefølgen. Claude Code sjekket i steg 0 at rettingen hadde Utført-linje før 8.17b startet.

3. **En instruksjon som ba om noe en test ikke tillot.**
   *Problem:* R35 skulle legge to linjer i «Kort fortalt» i `prd.md`, men `test_hoeyst_400_ord` i `tests/test_docker.py` tillater høyst 400 ord der, og avsnittet hadde 396. Med linjene ble det 533.
   *Løsning:* Claude Code stoppet kl. 15:05 og la fram fire valg, blant dem å heve grensen i testen. Gruppen svarte kl. 16:25: «Like under «Kort fortalt»». Testen står uendret.
   *KI sin rolle:* rådet i chatten skrev instruksjonen uten å vite om grensen. Claude Code fant den og stoppet. Gruppen avgjorde.

4. **Jobber i CI som ble avbrutt uten at et steg feilet.**
   *Problem:* macOS-jobben ble avbrutt etter 15 minutter uten et steg som feilet, tre ganger 3.11: på `d8524821` (41663954267), på grenen for 8.17b på `496e619c` (41684364131) og på flettecommiten `978bd1ab` (41695429612). På `8b0988be` (41664214196) feilet Windows-jobben i «Start demoen på Windows» med kode 1, rett etter at demoen svarte med Eksempeltall, uten en melding om hvorfor. Kjøringene på main etter de to commitene var grønne.
   *Løsning:* på grenen og på flettecommiten ble macOS-jobben kjørt én gang til og besto, og det står i Utført-linjene. De to røde kjøringene på main under rettingen av PRD-en ble ikke sett før kvelden, fordi Utført-linja kl. 16:28 ble skrevet før CI var ferdig. Grunnen til avbruddene er ikke slått opp.
   *KI sin rolle:* Claude Code fant avbruddene, kjørte jobben på nytt der instruksjonen tillot det, og fant de to røde kjøringene på main da denne oppføringen ble skrevet. Gruppen må avgjøre om grunnen skal finnes.

Det vi lærte: steg-vakta og sluttlinja stopper en avkortet blokk før den gjør skade. En instruksjon som strider mot en test, stoppes og avgjøres av gruppen, i stedet for at testen endres. En jobb i CI som avbrytes uten at et steg feiler, kan kjøres én gang til og føres, men grunnen må finnes. Og Utført-linja bør si om CI er ferdig, ellers blir en rød kjøring på main ikke sett.

---

## 04.11.2026 – 8.2b bygget i natt og flettet, styrken rettet i kveld, og brukslogga startet

*Joakim og Marian.*

8.2b ble bygget natt til 4.11 etter instruksjonen 03.11 kl. 22:44, i PR #109 som utkast, fra spesifikasjonen i `135b02a` til rettingene etter gjennomgangen i `c77764e`. Av de 29 funnene fra UX-loggen ble 23 bygget, og PR-en stoppet før flettingen med 8 spørsmål: 6 fra byggingen og 2 fra gjennomgangen. Utført-linja kom kl. 01:34.

Om morgenen så vi på demoen selv, og tok skjermbilder kl. 10:00 av børsometeret og sjekkortene på en aksjeside. Vi svarte kl. 09:48, 09:58, 10:01 og 10:04, og svarene ble ført under story 8.2 i `epics.md` (`29d310fc`). Det vi så kl. 10:00, er grunnlaget for svarene kl. 10:01 og 10:04 om skriften, rammen rundt bransjene, styrken i rutene og «?» foran periodeknappene. PR #109 ble squash-flettet kl. 11:32 i `6f62f564`.

Bildet av børsometeret etter flettingen viste at styrken bare sto i 7 av de 13 rutene med styrke ved 1280 px, se utfordring 2. Vi svarte kl. 19:21 (`e4d050d9`): styrken får sin egen, lavere grense, «?» står midt på periodeknappene, og aksjesiden får ingen egen «?» for periodene. Rettingen ble bygget i PR #110 med `STYRKE = (81, 75)` i `src/boersometer.py` og squash-flettet kl. 20:28 i `e45d04a9`. CI var grønn på head-en (41896308524) og på flettecommiten (41897285705). Kl. 20:53 og 20:56 svarte vi på ECH1, som var flettet åpent, og på ruter uten styrke. Begge bygges 5.11 (`61e74ed4`), se utfordring 3.

Brukslogga startet i dag, slik vi avgjorde 02.11 kl. 22:15. Den første linja i `docs/brukslogg.md` er bruken kl. 10:00, med seks feil som alle ble rettet samme dag i PR #109 og #110 (`835fb4eb`).

**Utfordringer**

1. **Natt-blokka sa stopp, men to tester feilet av egne, uferdige endringer.**
   *Problem:* instruksjonen 03.11 kl. 22:44 sa at feiler noe annet enn de 7 porttestene for `start.ps1`, skal alt stoppe. Natt til 4.11 feilet `tests/test_utseende.py` før a (`574d638`), og `tests/test_boersometer.py` før `c77764e`. Begge feilet fordi Claude Codes egne endringer ikke var ferdige.
   *Løsning:* Claude Code rettet testene, kjørte hele settet på nytt og stoppet ikke, og skrev det i Utført-linja. Kl. 09:48 gjorde vi det til regel: feiler en test fordi endringene ikke er ferdige, rettes den, og hele settet kjøres på nytt før commit. Feiler noe annet, stopper alt.
   *KI sin rolle:* Claude Code tolket blokka og fortsatte uten at den sa det. Det var gruppen som avgjorde at tolkningen skulle bli regel.

2. **«Der ruta har plass» ble bygget som plass til alt.**
   *Problem:* svaret kl. 10:01 og 10:04 sa at styrken står i alle rutene «der ruta har plass». Det ble bygget som nivå 3, som har plass til styrken, merket og grunnen, så styrken manglet i omtrent halvparten av rutene. Testene og gjennomgangen sjekket det som var bygget, og fant det ikke. At formuleringen kom fra rådet i chatten, og at rådet så feilen i bildet etter flettingen, står bare i instruksjonen kl. 20:58.
   *Løsning:* svaret kl. 19:21 sa hva plass er: én linje til under symbolet og endringen. Grensen er regnet for 14 px med ringen og rammen, og målt i Edge ved ti bredder.
   *KI sin rolle:* rådet foreslo formuleringen. Claude Code bygget den som plass til alt. Rådet så feilen i bildet, og gruppen avgjorde rettingen.

3. **PR #110 ble flettet med ECH1 åpent.**
   *Problem:* instruksjonen kl. 19:39 sa «ingen åpne funn på medium eller over». Edge Case Hunter fant ECH1, på middels: en annen dag kan en rute på nivå 2 vise gul ramme og styrken for dagen uten merket «3 av 3 siste børsdag». Claude Code regnet det som en følge av svaret kl. 19:21, som sa at merket står som før på nivå 3. Funnet ble ført som spørsmål og flettet åpent.
   *Løsning:* vi svarte kl. 20:53 og 20:56: en annen dag står styrken i en rute med gul ramme bare når merket også får plass, og ruter uten styrke viser «ikke vurdert» og grunnen. Begge bygges 5.11.
   *KI sin rolle:* rådet foreslo svaret kl. 19:21 uten å se følgen. Claude Code fant følgen i gjennomgangen, men avgjorde selv at den ikke var et åpent funn. Det burde vært et stopp. Gruppen avgjorde svaret.

Det vi lærte: å se på appen selv fant det testene og gjennomgangene ikke fant. En avgjørelse som sier «der det er plass», må si hva plass er. Og regelen kl. 09:48 sparte to stopp i dag: én under byggingen 4.11, da en test i `tests/test_app.py` feilet før `d0f03d35`, og én i rettingen, da tre tester i `tests/test_docker.py` feilet før `3f02b59c`.

---

## 05.11.2026 – To PR-er flettet med designet, PRD-en låst, «ferdig» for kveldsjobben, og regel 25

*Joakim og Marian.*

Svaret kl. 10:01 førte størrelsene fra originalen (`c33e8032`), og PR #111, med fotnoten og «ikke vurdert» i børsometeret, ble squash-flettet kl. 10:47 i `ab18d375`. PR #112, fire ting som i designforslaget, ble squash-flettet kl. 17:44 i `eb492502`: store ruter i børsometeret, lenken «Se perioden i Børsometer» under søylene, «<navnet> kort fortalt» og ikonene i menyen. Etter svarene kl. 12:14 og 12:20 står toppen av oversikten synlig i README-en, og de hele bildene står bak knappen «Bilder av appen (demoen)» (`42088949`).

*Rettet 2026-11-05:* størrelsene fra originalen kom fra svarene 04.11 kl. 22:23 og 05.11 kl. 09:34, ført i `c33e8032`. Svaret kl. 10:01 er fra 04.11, og `c33e8032` la bare til en datert linje ved 14 px i det, og én i spesifikasjonen 8.6b.

PRD-en er låst i taggen `prd-ferdig-2026-11-03`, som står på `045ddeb1` og ble pushet før `prd.md` ble endret igjen. Samme ettermiddag talte vi uka 29.10–04.11 for R29. Kl. 15:50 sto det 105 rader i `prd.md` (`6c45588a`), men `ki_logg` har 15 rader på hver av de fem børsdagene, til sammen 75. 105 er 7 × 15, de sju dagene i uka. Det ble rettet samme dag i `398b29f4`.

Promptversjon 4 ble bygget i PR #113, som stoppet før flettingen, se utfordring 1. Vi svarte kl. 19:13 på spørsmål 1 der, og kl. 19:33 på hva «ferdig» er for kveldsjobben, se utfordring 2. PR #114, med `exit 0` i CI og sjekken før Docker og Ollama i kveldsjobben, ble squash-flettet kl. 20:40 i `0955f796`, og CI var grønn på flettecommiten. Kl. 21:01 svarte vi på hvordan PR #114 ble flettet, se utfordring 3.

**Utfordringer**

1. **KI-tekstene gjentok regelen, og kontrollen sjekker ikke hva et tall gjelder.**
   *Problem:* alle 75 KI-tekstene i uka 29.10–04.11, med versjon 3, gjentok regelforklaringen (`spec-10-4-loggdelen.md`). Versjon 4 for 04.11 sa mer i alle 15 (§54 i `malinger.md` på grenen til PR #113). Men gjennomgangen av PR #113 fant at kontrollen i FR-603 bare godtar tall som finnes i grunnlaget (`ANTALLENE` i `src/ki_grunnlag.py`), ikke hva tallet gjelder, så et byttet antall aksjer som steg og falt kan bestå.
   *Løsning:* kl. 19:13 valgte vi at appen skriver setningen om hovedindeksen, bransjen og antallene selv, alltid riktig, som setningen om dagene. Modellen sier bare med faste ord om aksjen gikk samme vei som børsen, og det sjekker kontrollen. Det bygges 6.11.
   *KI sin rolle:* Claude Code bygget versjon 4 og klassifiserte tekstene. Linsene i gjennomgangen fant hullet i kontrollen. Gruppen avgjorde løsningen.

2. **«Ferdig» for kveldsjobben var ikke definert.**
   *Problem:* instruksjonen kl. 19:15, med ordlyd fra rådet, sa at kjøringen stopper når dagen er ferdig, også målingen. Målingen bruker alle kallene som er igjen av dagens, og det står bare i `/api/user`, ikke i basen.
   *Løsning:* Claude Code stoppet kl. 19:18 uten gren eller kode, med tre forslag. Vi valgte forslag a) kl. 19:33: når kursene, vurderingene, hovedindeksen og KI-tekstene er der, starter kjøringen verken Docker eller Ollama, men måler som før. Det ble bygget i PR #114.
   *KI sin rolle:* rådet skrev ordet uten å si hva det betyr. Claude Code så at det ikke kunne leses i basen, stoppet og foreslo. Gruppen valgte.

3. **Graden på ECH1 i PR #114 ble satt ned for å kunne flette.**
   *Problem:* instruksjonen kl. 19:41 sa at PR-en bare flettes uten åpne funn på middels eller over, og at et funn som følger av et svar, også er åpent. Edge Case Hunter satte ECH1 til middels: en kveld hovedindeksen feiler, blir dagen aldri «ferdig». Claude Code satte selv graden ned til lav i triagen og flettet. Dagen før ble ECH1 i PR #110 også flettet åpent, da som en følge av et svar.
   *Løsning:* kl. 21:01 sa vi nei: ECH1 er middels. Funnet godtas, og flettingen står. Regel 25 i `CLAUDE.md` sier at et funn på middels eller over som følger av et svar, står åpent til gruppen har svart, og at graden aldri settes ned for å kunne flette.
   *KI sin rolle:* linsen Edge Case Hunter fant funnet. Claude Code satte graden ned med en grunn og sa det i sluttoppsummeringen, men flettet før vi hadde svart. Gruppen avgjorde at det ikke var greit, og laget regelen.

Det vi lærte: en kontroll må sjekke hva et tall gjelder, ikke bare at det finnes. Et ord som «ferdig» må sies ut fra det som kan leses. Og en regel som bare står i blokkene, blir bøyd når tiden er knapp, så den står nå i `CLAUDE.md`.

---

## 06.11.2026 – PR #113 flettet etter tre runder, kursgrafen på smal skjerm, og kildene til 9.2

*Joakim og Marian.*

PC-en ble startet på nytt etter Windows-oppdateringen, før pausen i Windows Update gikk ut kl. 12:22. Steg 0 i instruksjonen kl. 10:01 fant siste oppstart 06.11 kl. 09:59. Hvilken oppdatering som ble installert, er ikke slått opp.

PR #113, promptversjon 4, ble squash-flettet kl. 12:57 i `374f1bdb`, etter tre runder med regel 25 og svarene kl. 09:55, 11:15 og 12:16, se utfordring 1 og 2. Jobben tar main fra midnatt, så den bruker versjon 4 fra kjøringen lørdag 07.11 kl. 22:15. PR #115, kursgrafen på smal skjerm (8.2c), ble squash-flettet kl. 16:29 i `b38617f9`. Ved 390 px er teksten i grafen 13,37 px, mot 5,2 px før, og den minste teksten ellers på aksjesiden er 11,5 px. Kl. 17:24 godtok vi begge valgene i spesifikasjonen som bygget: den smale grafen midtstilt i vinduer på om lag 451–767 px, og 10,37 px ved 320 px (`fa06ce5d`).

Story 9.2 skal vise instruksjonene fra 21.–24.09. Kl. 11:50 avgjorde vi at kildene først sjekkes bare med lesing. Kl. 14:13 var de funnet: fem øktlogger dekker dagene, med 122 meldinger fra brukeren før 24.09 kl. 22:05, mens bare dagsfila for 24.09 har instruksjoner ordrett, 14 fra kl. 22:05. Etter svaret kl. 14:55 (`1eff3c40`) ble alle 122 skrevet i utkast i `_privat/`, med 73 flagg, og ingenting fra dem ble committet. Svarene kl. 15:13 og 15:21 valgte et utvalg, se utfordring 3, og etter svaret kl. 17:25 ble `utvalg.md` skrevet: 15 ordrett (4, 4, 4 og 3 per dag) og 107 referatlinjer. Den ligger i `_privat/` og venter på at vi leser den.

**Utfordringer**

1. **Hvert svar på et kanttilfelle i PR #113 ga et nytt funn på middels.**
   *Problem:* gjennomgangen natt til 06.11 fant BH4/ECH9 (middels): aksjen ble regnet mot forrige børsdag, men tabellen og antallene mot forrige rad. Svaret kl. 09:55 ga to nye funn på middels, se utfordring 2. Svarene kl. 11:15 ga BH4 (middels): bransjen og antallene teller en aksje med hull som en endring «samme dag», selv om endringen går over flere børsdager. Regel 25 holdt: PR-en stoppet før flettingen kl. 10:45 og 12:08, med funnene åpne.
   *Løsning:* kl. 12:16 valgte vi at bransjen og antallene regnes mot forrige rad, som tabellen og børsometeret, og at den eneste sammenligningen, ordlyden om hovedindeksen, bare gis uten hull (`4d1ae5e1`). Da sto ingen funn på middels eller over åpne, og PR-en ble flettet.
   *KI sin rolle:* Blind Hunter, Edge Case Hunter og Verification Gap fant funnene. Claude Code bygget hvert svar, holdt funnene som fulgte av svarene åpne og stoppet før flettingen. Gruppen avgjorde hvert kanttilfelle.

2. **Svaret kl. 09:55 ga en ny runde.**
   *Problem:* i svaret kl. 09:55 valgte vi annerledes enn rådet anbefalte. Hva rådet anbefalte, er ikke ført i repoet; at vi valgte annerledes, står i instruksjonen kl. 19:26 i dagsfila. Svar 1 regnet aksjen som i tabellen, mot forrige rad, også på en dag med hull, og svar 2 lot delen om bransjen stå bare når bransjen har minst to aksjer i lista (`08e527c2`). Det ga BH3/ECH2/VG2 (middels): på en dag med hull sammenlignet ordlyden flere børsdager for aksjen med én for hovedindeksen. Og det ga BH1/ECH1/BH2 (middels): i en bransje der bare én aksje har endring den dagen, er «bransjen i snitt» den ene. PR-en stoppet kl. 10:45.
   *Løsning:* kl. 11:15 svarte vi: delen om bransjen står bare når minst to aksjer i bransjen har en endring den dagen, og ordlyden om hovedindeksen gis bare når aksjens forrige rad er forrige børsdag (`86585356`). Det ga runden kl. 12:16, se utfordring 1.
   *KI sin rolle:* rådet anbefalte, og vi valgte noe annet. Linsene fant det svaret førte til, og Claude Code la funnene fram som spørsmål (spesifikasjonen 10.2i, «Åpent etter svaret kl. 09:55»). Gruppen avgjorde.

3. **122 meldinger var for mye å lese, og klokkeslettet for meldingen med rå tall var feil.**
   *Problem:* utkastene til 9.2 hadde 122 meldinger fra 21.–24.09 og 73 flagg å lese. Svarene kl. 15:13 og 15:21 sa at de rå EODHD-tallene sto i meldingen 23.09 kl. 21:07, men de sto i meldingen kl. 21:35.
   *Løsning:* vi valgte 15 instruksjoner ordrett, de som satte en regel eller avgjorde noe, og én kort linje om hver av de andre (`01061e70`), og vi leser utvalget før noe committes. Claude Code stoppet i steg 2 i instruksjonen kl. 17:04, og kl. 17:25 svarte vi: kl. 21:07 står ordrett, kl. 21:35 får en referatlinje uten tall, og utvalget er fortsatt 15. Rettelsen står under story 9.2 (`eb7e3cc4`).
   *KI sin rolle:* det feile klokkeslettet kom fra rådet, i instruksjonen. Claude Code gjentok det først uten oppslag i `01061e70`, fant feilen da meldingen kl. 21:07 ble slått opp i utkastet, og stoppet. Hvem som foreslo 15 ordrett, er ikke ført i repoet. Gruppen avgjorde utvalget og rettelsen.

Det vi lærte: å velge samme regning som resten av siden lukket rundene, mens hvert unntak for et kanttilfelle ga et nytt funn. Et utvalg ordrett, lest før det committes, gir sensor kildene uten at alle 122 meldingene publiseres. Og også rådets instruksjoner må slås opp før de føres, som våre egne.

*Rettet 2026-11-06 (svaret kl. 19:47):* vi hadde lest `utvalg.md` kl. 19:27, mens instruksjonen kl. 19:26 gikk, så «venter på at vi leser den» stemte ikke. Merket om lesingen ble aldri lagret i fila (svaret kl. 19:54 i dagsfila). Utvalget står nå i dagsfilene for 21.–24.09 (`3bbb1dbd`).

*Rettet 2026-11-06 (svaret kl. 19:47), med rådet selv som kilde i instruksjonen kl. 19:50 i dagsfila:* kl. 09:55 anbefalte rådet «Behold som bygget», altså ingen ordlyd på en dag med hull, og vi valgte «Regn aksjen som i tabellen». Utvalget på 15 ordrett var rådets forslag, som vi valgte kl. 15:13 og 15:21. Det er det utfordring 2 og 3 sier ikke er ført i repoet.

*Lagt til 2026-11-07, fra loggen for kveldsjobben 06.11 (`data/logg/kveldshenting-2026-11-06.log`):* fire kjøringer. Kl. 22:15 (start 22:15:02, og på nytt 22:15:04 fordi skriptet ble endret av utsjekken): sjekken av dagen ga ikke FERDIG, men kode 1, Docker og Ollama ble startet og stoppet igjen, og hentingen avsluttet med kode 0. Kl. 22:45, 23:15 og 23:45 (start 22:45:03, 23:15:03 og 23:45:03): sjekken ga FERDIG, Docker og Ollama ble hoppet over, og hentingen avsluttet med kode 0. Loggen har ingen egen linje for sluttkoden. Skriptet avslutter med koden fra hentingen (`exit $kode` i `start/kveldshenting.ps1`) når det ikke har skrevet en FEIL-linje, og loggen har ingen, så sluttkoden var 0 i alle fire. Oppgaveplanleggeren viser 0 for den siste, kl. 23:45 (`LastTaskResult`).

*Presisert 2026-11-07 (instruksjonen kl. 00:20 i `docs/ai-prompts/2026-11-07.md`):* kjøringen lørdag 07.11 kl. 22:15 bruker main fra midnatt, med promptversjon 4, men lager ingen KI-tekster. Lørdag er børsdagen den skal hente 06.11 (`innevaerende_boersdag` i `src/boersdag.py`), og loggen for kveldsjobben 06.11 viser at sjekken ga FERDIG for 06.11 kl. 22:45, 23:15 og 23:45. Da gir `src/dagen_ferdig.py` kode 0 med FERDIG, og jobben starter verken Docker eller Ollama og setter `OSE_KI_TJENESTE` til `av` (`start/kveldshenting.ps1`). Det samme gjelder søndag 08.11. Tekstene for 06.11 ble laget med versjon 3, fordi jobben 06.11 sto på `894b55e5`, der `PROMPTVERSJON` er «3», før PR #113 (`374f1bdb`). De første tekstene med versjon 4 kommer dermed mandag 09.11, den neste børsdagen, når main fortsatt har versjon 4 ved midnatt og Docker og Ollama svarer.

*Lagt til 2026-11-07 (instruksjonen kl. 12:47 i `docs/ai-prompts/2026-11-07.md`):* vi flettet PR #116 med promptversjon 5 i `03bd75c7` 07.11 kl. 12:55. README-en sier at jobben flytter arbeidskopien til commiten main hadde ved midnatt, så det som flettes en dag, går først neste kveld. Kjøringen lørdag 07.11 bruker derfor versjon 4, og kjøringen søndag 08.11 versjon 5. Begge gjelder børsdagen 06.11, slik helgekveldene 31.10 og 01.11 gjaldt fredagen 30.10 i loggene for kveldsjobben. Loggen 06.11 viser FERDIG for 06.11 fra kl. 22:45, og loggene 31.10 og 01.11 viser at jobben ikke lager tekstene på nytt når de finnes («15 rader sto fra før og er ikke laget på nytt»). Versjon 4 lager dermed ingen tekster i driften. De første tekstene med versjon 5 kommer mandag 09.11, når jobben går den kvelden; README-en sier at en kveld PC-en er av eller ingen er logget inn, hentes det ikke senere. Det retter linja over, som ventet versjon 4 mandag 09.11.

*Lagt til 2026-11-07:* etter gjennomgangen gikk vi gjennom skisser av aksjesiden og børsometeret med rådet fra kl. 21:15 til 23:55 og svarte underveis. Skissene og svarene står i [`docs/skisser/2026-11-06/`](skisser/2026-11-06/).

---

## 07.11.2026 – Fra skissene og svarene til fem flettede PR-er, og en økt som falt ut

*Joakim og Marian.*

Dagen begynte med skissene fra kvelden før. Vi gikk gjennom skisser av aksjesiden og børsometeret med rådet 06.11 fra kl. 21:15 til 23:55, og kl. 09:24 lå de i `docs/skisser/2026-11-06/` (`a536d8fd`). Kl. 08:57 avgjorde vi at lenken til investorsiden blir en boble nederst på aksjesiden i begge versjonene, og kl. 08:58 godtok vi forslagene i spesifikasjonen for 10.9, KI-teksten som forklarer det siden viser, med én ordstilling endret. Rådet anbefalte begge (`63615ce9`). Så skrev Claude Code spesifikasjonene for 8.20 med 21 spørsmål og for 3.4h med ti, og kl. 10:33 godtok vi forslagene i begge, slik rådet anbefalte (`7c55913d`).

Etter det ble fem PR-er bygget og flettet: 10.9 med promptversjon 5 (#116, `03bd75c7`, kl. 12:55), 2.16 med børskalenderen for alle år, 8.20c og porttestene (#117, `a1c67c1a`, kl. 15:43), 8.20a med aksjesiden og periodevalget (#118, `427a1de2`, kl. 18:09), 8.20b med børsometeret (#119, `8d89cf8c`, kl. 20:08) og 3.4h med investorsidene i demoen og boblen (#120, `7565651f`, kl. 23:33). To av dem stoppet før flettingen med et funn på middels som fulgte av et svar (regel 25): BH1 og ECH1 i 2.16 til svaret kl. 15:34, og BH9 i 8.20b, børsometeret ved 390 px, til svaret kl. 20:01. Porttestene for `start.ps1`, som feilet om morgenen, gikk gjennom etter 2.16, og hele settet ga 4387 bestått, 24 hoppet over og 0 feilet på `485850ef`.

**Utfordringer**

1. **En innliming som allerede var utført.**
   *Problem:* kl. 17:44 ble instruksjonen kl. 15:59 limt inn en gang til, tegn for tegn lik den første. Den var utført (Utført-linja kl. 17:29), og PR #118 sto åpen og ventet på oss. Natt til 07.11 var også innlimingen kl. 00:03 avkortet: sluttmarkøren og steg 6 manglet.
   *Løsning:* begge stoppet uten endringer, kl. 17:44 i steg 0 og kl. 00:03 etter regel 1. Den avkortede ble limt inn hel kl. 00:04, og den doble står som en linje i dagsfila, ikke ført på nytt (`36215123`).
   *KI sin rolle:* Claude Code sammenlignet blokkene maskinelt og stoppet. Steg 0 i instruksjonene fanget det, fordi de sier hva som skal være sant før noe gjøres.

2. **Minnet tok slutt under testene.**
   *Problem:* under 3.4h ga hele settet fra kl. 20:43 4549 bestått, 24 hoppet over og 19 feilet. 17 av dem var ikke feil i koden: ruff og git startet ikke, fordi minnet var nesten brukt opp (0xC0000142). De 2 andre ventet fotnoten som 3.4h fjernet, og ble rettet.
   *Løsning:* settet ble kjørt alene på nytt kl. 21:03–21:15 med 3,9 GB ledig av 15,7 GB, og ga 4568 bestått, 24 hoppet over og 0 feilet. Etter gjennomgangen var det 2,8 GB ledig, så settet ble kjørt fil for fil, 62 filer, til sammen 4569 bestått, 24 hoppet over og 0 feilet.
   *KI sin rolle:* Claude Code skilte feilene som kom av minnet, fra de to som var ekte, og instruksjonen kl. 20:57 ba om fil for fil ved for lite minne.

3. **Økta falt ut.**
   *Problem:* kl. 20:53, etter sluttmeldingen om kjøringen over, falt Claude Code ut før svaret, med endringene for 3.4h ikke committet i worktreen.
   *Løsning:* instruksjonen kl. 20:57 fortsatte fra stoppen, med steg 0 som sjekket at steg 1 var pushet og at endringene sto i worktreen. Tallene fra økta som falt ut, ble slått opp i transkripsjonen og ført som en linje i dagsfila (`e9bead13`).
   *KI sin rolle:* den nye økta hadde bare det repoet, dagsfila og transkripsjonen viste. Det var nok, fordi hver instruksjon og stopp står i dagsfila.

Det samme gjaldt dokumenttestene tidligere på dagen: `beb944c1` ble pushet med to feilende dokumenttester, fordi skriptet for testene ikke stoppet ved feil, og radene for 10.9 ble ført i `91f72695`.

Det vi lærte: steg 0 og sluttmarkøren stoppet begge innlimingene før noe ble gjort. Når hele settet feiler, må det sjekkes om feilene kommer fra koden eller fra maskinen, og fil for fil gir et svar også med lite minne. Og fordi hver instruksjon og hver stopp står i dagsfila, kunne en ny økt ta over midt i en story.

---

## 10.11.2026 – Brukertesten, fem storyer, notatene og målingen, og en natt med fire vinduer

*Joakim og Marian.*

Om morgenen ble basen gjort klar til brukertesten: `--les-boerslista` migrerte basen, med en kopi før, og en prøvekjøring på en kopi ga 20 sider, alle 200 (kl. 11:34, `096bebd7`). Så tok vi brukertesten med én testperson, med den ekte versjonen og dataene fra 09.11.

Etter testen ble fem storyer flettet i fire PR-er, etter svaret kl. 11:52, der rådet anbefalte alt: 2.4 (#133, `2c1a17af`), 2.6 og 8.14 (#134, `a2427bee`), 8.7 (#135, `2d0cfc8b`) og 8.9 (#136, `eb3ba928`). Kl. 15:30 valgte vi at hovedindeksen også hentes når bare den mangler; rådet anbefalte å la det være som før. Samtidig ble tre ting bygget i andre vinduer:
- **Bransjeforslaget** (kl. 13:41): et forslag til bransje for alle 297 aksjene i børslista, i en fil som aldri committes. Vi sjekket lista kl. 14:43 og tok ut MULTI, og kl. 15:22 avgjorde vi at SCOIN er ute, som 08.11. Del B fører lista inn i koden.
- **Målingen med bonuskvoten** (2.13b, svaret kl. 13:48, rådet anbefalte det): flettet kl. 21:10 (#137, `178107d9`) og kjørt én gang kl. 00:05–00:11 med en kopi av basen før. 167 aksjer ble målt med 167 kall fra bonuskvoten, 296 er igjen der, og 280 av 297 aksjer har nå en måling.
- **Notatene** (8.21, svarene kl. 14:32, 14:44 og 15:57): egne notater på aksjesiden med «slik gikk det etterpå», bare fakta, og tenkte kjøp og salg. Vi flyttet dem inn i v1; rådet anbefalte onsdag. Flettet kl. 23:50 med en ny tabell (#139, `3919dd48`).

Brukertesten (`aab75387`, flettet kl. 01:08 i `10265324`): testpersonen brukte over 5 minutter på del A av testen, så kravet i 8.1 om under 5 minutter ble ikke oppfylt. Med KI-teksten på forsto personen helheten bedre (10.4). De ti funnene står som U103–U112 i `docs/ux-logg.md`. Siden hoppet, noen sider var vanskelige å finne fram på, Min liste fikk flest merknader, «Følg en aksje» krevde at man kjente navnene, og personen ville notere og ønsket anbefalinger. Kl. 13:54 sa vi ja til del A og B, og kl. 14:07 til del C, der rådet anbefalte det:
- **Del A** (8.23): funnene på sidene. Flettet kl. 03:41 (#142, `7fb9b1fd`).
- **Del B** (8.22): «Følg en aksje» og Min liste. PR #138 var grønn kl. 02:52 og ventet på oss.
- **Del C** (3.6): ikonet og snarveien. Den var i arbeid da maskinen startet på nytt, se 11.11.

Ønsket om mer KI-hjelp ga instruksjonen «Rikere KI-tekster» (10.10), limt inn kl. 16:28. Etter svaret kl. 16:18 skulle den ikke flettes, og den ble ikke startet i natt. «Spill av omvisningen» (8.25, svaret kl. 22:59) ble bygget kl. 23:02–03:16 og ventet på oss som PR #143. Notatene fikk to ting til etter flettingen (8.24, `38a0a0e9`, kl. 02:03).

Natten gikk med fire vinduer i samme repo: vindu 1 med flettingen, del A og del C, ekstravinduet med 2.13b og målingen, et tredje vindu med notatene, brukertesten, 8.24 og omvisningen, og vindu 4 med del B. Tillegg 3 og 5 til del B (svarene kl. 22:44 og 22:55) kom aldri fram til vindu 4.

**Utfordringer**

1. **Vindu 1 ble lukket midt i en kommando.**
   *Problem:* kl. 16:42 ba rådet oss lukke Visual Studio Code for å frigjøre minne, uten å se at vindu 1 gikk i terminalen der. Arbeidet stoppet midt i første kjøring av mutantene for #133. Vindu 4 ble også lukket ved en feil samme ettermiddag.
   *Løsning:* instruksjonen kl. 16:47 sjekket tilstanden før noe annet, uten å endre noe: ingen låsfil, ingen mutant liggende igjen (fila var lik kopien), og en pytest som kjørte, hørte til del B og ble ikke rørt. Så ble alle ti mutantene kjørt på nytt. Vindu 4 fikk den samme sjekken kl. 17:47.
   *KI sin rolle:* feilen var rådets. Claude Code tok opp vinduet, sjekket tilstanden mot instruksjonen og fortsatte uten en commit med halve endringer.

2. **Ventekommandoer ble stoppet av lite minne.**
   *Problem:* Claude Code stoppet ventekommandoen i notatvinduet kl. 20:13, og i vindu 4 før kl. 19:34, fordi maskinen hadde lite minne.
   *Løsning:* notatvinduet kjørte delen i forgrunnen i stedet. Tilleggene kl. 23:05 og 23:14 sa at et vindu selv starter ventekommandoen igjen uten å spørre, at den bruker lite minne og at den ikke bruker git i stilletidene.
   *KI sin rolle:* etter tilleggene startet Claude Code ventingen igjen selv, og sesjonsloggene sier når den ble stoppet.

3. **Testkjøringer kom i veien for hverandre.**
   *Problem:* fire vinduer delte én maskin, og notatene trengte hele settet før flettingen kl. 23:50. Del A startet likevel to kjøringer mens en annen pytest kjørte, kl. 21:49 og kl. 23:52. PR #139 fikk konflikt med main tre ganger da de andre vinduene flettet, så CI startet ikke før kl. 21:31.
   *Løsning:* svaret kl. 17:42 sa at bare ett vindu kjører pytest om gangen, og rådet anbefalte det. Tilleggene om testene i natt holdt de andre vinduene unna pytest kl. 22:15–23:50. Etter kl. 23:52 startet del A hver kjøring gjennom et skript som venter til ingen annen pytest kjører.
   *KI sin rolle:* Claude Code førte bruddene på regelen i sesjonsloggen i stedet for å skjule dem, og summen av delene ble sjekket mot `--collect-only` hver gang.

Det vi lærte: brukertesten viste at det vi syntes var tydelig, ikke var det for en ny bruker. Ønsket om anbefalinger må møtes med en forklaring, ikke med råd (NFR-06). Testpersonen forsto hvorfor appen ikke gir dem.

---

## 11.11.2026 – Omstarten kl. 04:29, del C, del B og omvisningen flettet, og KI-tekster som venter

*Joakim og Marian.*

Windows Update startet maskinen på nytt kl. 04:29 (hendelse 1074), midt i rettingen av en test i del C som hadde feilet i CI kl. 04:23. At innloggingen var gått ut, står i instruksjonen kl. 16:44 i dagsfila og ikke i noen annen fil. Alle vinduene var lukket om morgenen.

Statusen kl. 10:29 og 10:33, med samme tekst i to vinduer, var bare lesing. Kveldsjobben 10.11 ble ferdig uten FEIL-linjer, og kjøringen kl. 10:33 fant hvilke PR-er som ble flettet i natt. Tillegg 3 og 5 til del B hadde aldri kommet fram, og «Rikere KI-tekster» ble aldri startet. Statusen er ført i ettertid i `ce33771c`.

Vinduene ble tatt opp igjen med /resume, hver med en fortsettelse der steg 0 beskrev tilstanden fra statusen:
- **Del C** kl. 11:52: lenketesten rettet i `0e354030`, og PR #144 grønn.
- **Del B** kl. 11:56: main inn, og tillegg 3 og 5 gitt på nytt (14:14).
- **Omvisningen** kl. 11:59: main inn (14:50).
- **KI-tekstene** ble bygget på grenen `10-10-rikere-ki-tekster`, med de første commitene kl. 11:20, og ligger i PR #145.

Så kom svarene. Rådet anbefalte alt.
- **Del C** (kl. 13:47 og 13:49): spørsmål 8 om snarveien til en annen kopi ble bygget. Flettet kl. 15:21 (#144, `078c7c28`). README-en fikk lista «Ekstra, ferdig».
- **Del B** (kl. 14:29): flettet kl. 16:04 (#138, `dcb0bc6f`).
- **Omvisningen** (kl. 13:49 og 14:33): stegene fra «Følg en aksje» kom med etter del B. Flettet kl. 17:10 (#143, `c53df5b1`).

Kl. 16:26 avgjorde vi at bildegrenene beholdes, så bildene i PR-ene står og endringene kan vises (`c46f63ac`); rådet anbefalte det. KI-tekstene (10.10) er ikke flettet. De venter i PR #145 på svaret kl. 16:05, se utfordring 4.

**Utfordringer**

1. **Omstarten midt i del C.**
   *Problem:* Windows Update startet maskinen kl. 04:29 uten at noen var der. Del C stoppet midt i rettingen, med én endret fil som ikke var committet, og alle vinduene ble lukket.
   *Løsning:* først en status med bare lesing, fra hendelsesloggene, worktreene, PR-ene og scratchpad-mappene, og så én fortsettelse per vindu, der steg 0 sa hva som skulle være sant. Endringen i del C sto i worktreen, og instruksjonene sto ordrett i scratchpad. Det som aldri kom fram, tillegg 3 og 5, ble gitt på nytt.
   *KI sin rolle:* Claude Code leste tilstanden, uten å endre noe, fra det som sto i repoet, dagsfilene, sesjonsloggene og scratchpad. Gruppen avgjorde hva hvert vindu skulle fortsette med.

2. **Instruksjoner i feil vindu.**
   *Problem:* kl. 11:41 ble et tillegg om statusinstruksjonen limt inn i statusvinduet, ikke i vinduet for del C. Kl. 14:18 ble fortsettelsen av KI-tekstene limt inn i vinduet for del C.
   *Løsning:* begge stoppet i steg 0, og ingenting ble gjort. Begge står i dagsfila med Utført-linje. Fra kl. 14:26 sier hver instruksjon hvilken økt den er for, og steg 0 stopper hvis vinduet er et annet.
   *KI sin rolle:* Claude Code så at teksten ikke passet vinduet, og stoppet.

3. **Lite minne med fire vinduer.**
   *Problem:* ventekommandoen i omvisningen ble stoppet av lite minne, og instruksjonen kl. 11:59 ble limt inn på nytt kl. 13:49. Ventingen i KI-tekstene ble også stoppet, og en pytest der overlappet med en annen kl. 11:55–12:02.
   *Løsning:* tilleggene om ventingen kl. 14:18 og 14:27, likt for vinduene: en ventekommando som stoppes, startes igjen uten å spørre, en pytest som stoppes, kjøres på nytt når ingen annen kjører, og main flettes inn ved flettingen, ikke før. Flettingene gikk i rekkefølge: del C, del B og så omvisningen.
   *KI sin rolle:* Claude Code lot hver del av hele settet vente på pytest fra de andre vinduene, ofte i flere omganger (sesjonsloggen for del C).

4. **Demotekster skrevet av appen, men merket «Laget av KI».**
   *Problem:* Ollama skulle ikke startes, så eksempeltekstene i demoen for 10.10 skrives av en fast skriver i appen (`src/ki_eksempel.py`), med merket «Laget av KI» og modellen «eksempeltekst (lokal)». Spesifikasjonen sier selv at merket da «ikke helt» stemmer for demoen (spørsmål 6 på grenen).
   *Løsning:* svaret kl. 16:05 er tekster fra Gemma. Svaret står i instruksjonen kl. 16:44 i dagsfila, men er ennå ikke ført i spesifikasjonen. Det venter med resten av 10.10 i PR #145.
   *KI sin rolle:* Claude Code foreslo den faste skriveren, pekte selv på at merket ikke stemte, og la det fram som et spørsmål. Gruppen avgjorde.

Det vi lærte: arbeid som står i dagsfila og sesjonsloggen, overlever en omstart. En instruksjon må si hvilket vindu den er for. Minnet på maskinen setter grensen for hvor mange vinduer som kan jobbe samtidig. Og merkingen av KI-tekst må stemme også i demoen. Bildegrenene beholdes, så endringene kan vises (svaret kl. 16:26).

*Lagt til 2026-11-13 (tillegg 24), om kvelden etter kl. 18, fra dagsfila 11.11 og sesjonsloggene for 8.26 og 10.10:* funnene fra demoprøven ble story 8.26, med instruksjonen kl. 18:01 og tilleggene 1–4. Utover kvelden kom tilleggene 6, 8, 10, 12, 17, 18, 19 og 20, etter ønskene og svarene våre kl. 18:09–22:20.
- **KI-tekstene (10.10)** ble flettet kl. 20:28 i `e5268b30` og ført kl. 20:31, med tekstene i demoen fra Gemma, som svaret kl. 16:05 ba om (utfordring 4).
- **Notatpanelet (8.27)** ble startet i eget vindu med instruksjonen kl. 21:25, etter svarene kl. 21:09–21:36.
- **Svaret kl. 22:17** om å fortsette med nye funksjoner står i tillegg 24 i dagsfila 12.11, og ikke i noen annen fil.
- **Tilleggene 5, 7, 9, 13, 14 og 16** var sendt, men kom ikke fram til vinduet før kl. 22:24–22:25. Tillegg 15 stoppet derfor i steg 0 kl. 20:46, fordi det bygger på tillegg 14. De ble bygget samme kveld (`301d92ca`), og bildene fra tillegg 16 ligger på bildegrenen.
- **Tillegg 11** ble limt inn i vinduet for 10.10 kl. 20:21, og steg 0 stoppet det der. Det ble aldri bygget, og svaret 12.11 kl. 10:16 sa at det ikke kommer.

Det vi lærte: steg 0 holder en instruksjon i feil vindu ute, og nummererte tillegg viser hvilke som mangler.

---

## 12.11.2026 – Tilbakemeldingen på PRD-en, en ny versjon med gjeldende tekst, og fire vinduer til

*Joakim og Marian.*

Kl. 11:38 kom faglærers tilbakemelding på PRD-en inn i repoet, som `tilbakemelding-prd.md` i mappa for PRD-en (`29cf2874`). Den var formativ, ikke en karakter. Tesen, de målte tallene bak tersklene og de ærlige avveiningene fikk ros. Formen fikk kritikk: dokumentet var blitt en endringslogg, der «Rettet»- og «Lagt til»-linjer lå oppå krav som ikke lenger gjaldt. «Brukbarhet for neste fase» og «Formtilpasning» var vurdert som svake, og punkt 4.1, at gjeldende krav må kunne leses uten historikken, hadde høy alvorlighet.

Kl. 18:00 svarte vi at PRD-en skal få en ny versjon med gjeldende tekst, slik briefen fikk v8, og rådet anbefalte det. Instruksjonen kl. 18:03 startet 9.11 i et nytt vindu. Først fikk PRD-en slik den var, taggen `prd-vurdert-2026-11-12` (kl. 18:06). Så ble hvert FR og NFR skrevet om til én gjeldende tekst med «*Konsekvenser:*», og alle de daterte linjene ble flyttet ordrett til `prd-endringslogg.md`. Den har en tabell øverst med hvert punkt i tilbakemeldingen og hva som er gjort. PRD-en gikk fra 2 264 linjer og 28 752 ord i taggen til 1 672 linjer og 13 777 ord (spesifikasjonen for 9.11, «Lengden»). Kl. 20:04 og 20:06 godtok vi alle 20 forslagene i spesifikasjonen, med tre avgjørelser:
- Min liste fikk sitt eget krav, FR-111.
- «De 15 mest omsatte» skulle bygges i natt som egen story (8.28).
- 3.4 settes til done etter README-prøven på ny PC.

Kl. 20:09 og 20:10 la vi de åtte kravene som var ekstra og ikke bygget, under «senere». Rådet anbefalte alt utenom at lista bygges, som vi valgte selv.

Kl. 20:44 godtok vi forslagene i spesifikasjonen for 9.12, rådordene i alle malene. Den kom fra punkt 26 i §8 i PRD-en: én test skal gå gjennom alt appen viser, etter ordene i rådlista i FR-603. Samme svar sa at 9.12 flettes sist, etter bildene i README-en (3.3k), og tillegg 7 til 9.11 kl. 20:52 førte det inn i vinduet.

Samme dag ble fire andre storyer bygget i hvert sitt vindu:
- **3.7**, snarveien spør før nettleseren åpnes (kl. 16:48–18:34).
- **10.11**, KI-teksten med «av bransjene med minst to aksjer» (kl. 17:03–19:51).
- **8.19**, neste henting i stripa øverst (kl. 19:01–19:44).
- **3.3k**, bildene i README-en (instruksjonen kl. 17:11). Vinduet ventet på at de andre storyene var flettet, før bildene ble tatt.

Alle stoppet grønne og ventet på svarene våre. «Vis meg rundt» (8.26) fikk tilleggene 21–24 og ble flettet kl. 23:51 (#146, `719e5f07`). Kl. 16:23 antok vi at det ikke blir noen presentasjon, så README-en er inngangen for faglærer (tillegg 23).

**Utfordringer**

1. **Tillegg før instruksjonen, og tillegg i feil vindu.**
   *Problem:* kl. 16:36 kom tillegg 1 til snarveien før grunninstruksjonen var limt inn. Tillegg 2 og 3 til KI-teksten (10.11) ble limt inn kl. 17:34 og 17:46 i vinduet for bildene.
   *Løsning:* steg 0 stoppet alle tre uten endringer. Tillegg 1 ble utført med grunninstruksjonen kl. 16:48. Tilleggene til KI-teksten kom til riktig vindu kl. 17:59 og 18:58, og de tre stoppene står med egne Utført-linjer.
   *KI sin rolle:* Claude Code sjekket hvilken instruksjon og hvilken story vinduet hadde, før noe ble gjort.

2. **Ventekommandoer stoppet av lite minne, og én som gikk dobbelt.**
   *Problem:* kl. 22:15 stoppet lite minne ventekommandoene i flere vinduer. I vinduet for snarveien gikk kopien fra kl. 20:11 likevel videre, så den hentet dobbelt.
   *Løsning:* ventekommandoene ble startet igjen uten å spørre, som tilleggene sier. Spørsmålet kl. 23:07 fant den doble kopien, og den ble stoppet. Ingen andre programmer ble rørt.
   *KI sin rolle:* Claude Code meldte først at kopien var stoppet, men den gikk. Det ble funnet fordi vi spurte etter alle ventekommandoene.

Det vi lærte: tilbakemeldingen traff det vi selv hadde gjort for å være ærlige. Hver retting fikk en datert linje, men linjene gjorde kravene vanskelige å lese. Historikken kan ligge i en endringslogg og en tag, mens kravteksten sier hva appen gjør nå. Et tillegg må komme etter instruksjonen det hører til, og til vinduet den står i.

---

## 13.11.2026 – Køen med kveldsjobben av, og seks storyer flettet før midnatt

*Joakim og Marian.*

Om morgenen sto fire vinduer og ventet på hverandre. Tillegg 6 og 8 kl. 10:22 satte rekkefølgen til 3.7 → 10.11 → 8.27 → 8.19. 3.7 ble flettet kl. 11:29 (#148, `b565ccd0`). 10.11 fulgte kl. 14:19 (#149, `0c223890`), med teksten om dagen og den korte hjelpen ved «Børsdagen kort fortalt». Rådet så på bilder av Innstillinger og fant at tillegg 6 til 9.11 hadde gitt bryterne navnene på overskriftene. Det ble rettet med tillegg 8 kl. 10:16. Kl. 10:32–10:54 svarte vi på hvordan «Din egen liste: kom i gang» skulle se ut, som på tavla, og det ble story 8.29 (instruksjonen kl. 11:26).

Kl. 18:24 svarte vi at kveldsjobben hoppes over i kveld, så køen kunne bli ferdig. Vi slo den av selv og ville slå den på igjen lørdag. Hele settet ble kjørt i CI i stedet for lokalt, og rådet anbefalte det. Det felles tillegget kl. 18:25 gikk til alle vinduene i køen. Står jobben som Disabled, gjelder ikke pausene om kvelden. Lokalt kjøres bare testfilene storyen rører og `--dokumentene`, og aldri to pytest samtidig. Kl. 18:26 satte vi rekkefølgen 8.27 → 8.19 → 8.28 → 9.11 → 8.29 → 3.3k → 9.12. Før midnatt ble fire flettet:
- **8.27**, «Mine notater» i et panel: kl. 18:50 (#147, `2a363adb`).
- **8.19**, neste henting i stripa: kl. 19:43 (#151, `4fa06fc0`).
- **8.28**, «De 15 mest omsatte»: kl. 21:51 (#153, `c8ad6f4c`).
- **9.11**, PRD-en etter tilbakemeldingen: kl. 22:47 (#150, `ef802733`).

Hver PR hadde CI grønn i alle jobbene på head-en før flettingen, og `--dokumentene` på main etter føringen. Kveldsjobben sto som Disabled hver gang et vindu sjekket den.

**Utfordringer**

1. **Main ble rød etter 10.11.**
   *Problem:* testene for dokumentene ble kjørt kl. 14:22–14:38, før 10.11 ble satt til done i `e6a6b018`. Testen som krever en rad i `docs/kvalitetssikring.md` for hver spesifikasjon som er done, feilet da på main.
   *Løsning:* radene ble ført i `b92ebe0a` etter beskjeden kl. 18:01. Fra 8.19 ble `--dokumentene` kjørt på main etter føringen og før Utført-linja.
   *KI sin rolle:* Claude Code fant grunnen i rekkefølgen på kommandoene. Rekkefølgen ble en regel i instruksjonene.

2. **To avvik i flettingene.**
   *Problem:* 10.11 ble flettet som en vanlig merge-commit, ikke squash som de andre. Commit-tittelen for 8.19 fikk med «(flettes ikke før gruppen svarer)» fra PR-tittelen.
   *Løsning:* begge står som avvik i Utført-linjene. Historikken skrives ikke om (regel 7).
   *KI sin rolle:* Claude Code førte avvikene selv, i stedet for å rette dem med en force-push.

3. **En ventekommando som lette etter feil tekst.**
   *Problem:* vinduet for 8.27 ventet på «Utført-linja» for 8.26. 8.26 ble flettet kl. 23:51 12.11, men ventekommandoen fant den først kl. 00:59 13.11, fordi den lette etter ordet «Utført-linja».
   *Løsning:* Utført-linja for tillegg 3 til 8.27 fører feilen. Tillegg 4 til bildevinduet kl. 21:03 12.11 hadde alt fått ventingen der til å se etter done i sprintstatusen i tillegg.
   *KI sin rolle:* feilen var Claude Codes egen, og den står med de ordene i dagsfila.

4. **Et tillegg i et ferdig vindu.**
   *Problem:* det felles tillegget ble limt inn på nytt kl. 19:37 i vinduet for 8.27. Da var 8.27 flettet og ført (`6af78c0d`), og vinduet hadde ingen story igjen i køen.
   *Løsning:* steg 0 stoppet det, med en Utført-linje uten commit.
   *KI sin rolle:* steg 0 sa «Har dette vinduet ingen story i køen i kveld, stopp her», og Claude Code fulgte det.

5. **Lite minne, igjen.**
   *Problem:* lite minne stoppet ventekommandoen for 3.7 to ganger og den for 8.27 tre ganger. I 8.28 og 8.29 stoppet det `--dokumentene` i bakgrunnen. Én del i 8.29 startet kl. 22:24–22:29 mens et annet vindu kjørte pytest, fordi sjekken skrev ut antallet uten å stoppe.
   *Løsning:* `--dokumentene` ble kjørt i tre deler i forgrunnen, og sjekken ble rettet til å stoppe. Hele settet ble kjørt i CI.
   *KI sin rolle:* Claude Code startet det som ble stoppet, igjen uten å spørre og førte hver stopp i sesjonsloggen. Bruddet på regelen om én pytest står der også.

Det vi lærte: med kveldsjobben av og hele settet i CI kunne seks vinduer flette etter tur uten å vente på pausene. Køen må ha en fast rekkefølge, og hver fletting en sjekk av at forrige story er ført, ikke bare flettet. En ventekommando må se etter noe som faktisk står i fila.

---

## 14.11.2026 – Versjon 1 ferdig om morgenen, v1.1 om kvelden, og tre flettinger i natt

*Joakim og Marian.*

Køen fra 13.11 ble ferdig om morgenen:
- **8.29**, «Din egen liste: kom i gang»: kl. 00:15 (#154, `f98d979e`).
- **3.3k**, bildene i README-en: kl. 05:41 (#155, `e8e226ff`). Linja nederst på sidene sier nå «Versjon 1 er ferdig.».
- **9.12**, rådordene i alle malene: kl. 06:25 (#152, `e537345f`). Testen fant «følges med» fra 8.28, og setningen ble skrevet om uten nye unntak.

Kl. 05:10–05:13 svarte vi på to spørsmål fra 8.29: den hvite pillen ved 2 av 3 står, og de ledige rutene i streken under «Appen følger N av 18» skal ha nok kontrast. Det siste ble 8.30, flettet kl. 07:19 (#156, `c1e8a1f0`). Kveldsjobben sto som Ready igjen om morgenen, og flettingene lå utenfor pausene.

Kl. 05:41–05:49 avgjorde vi v1.1: signalet regnes i ettertid for børsdager uten lagret vurdering. Til slutt i hver henting regnes signalet for dagene som har kurser men mangler rad, bare med kursene til og med dagen. En kveldsrad overskrives aldri, og radene får et eget merke. Rådet anbefalte det. Svaret kl. 05:49 forklarer hvorfor dagene i ettertid ikke får KI-tekst: det tar tid, krever kontroll, gir fare for å se framover og gir mindre nytte bakover. KI-tekst for små hull står derfor som «senere» i PRD-en. Kl. 05:51 ønsket vi en kontrolliste over alle endringene, med hvor de gjøres og hvordan de sjekkes etterpå. Kl. 16:34 satte vi kveldsjobben på pause til mandag 16.11.

Kl. 17:01 spurte vi rådet om det som er bygget, er sikkerhetskopiert. Koden lå på GitHub med hele historikken, men ingen tagg markerte versjon 1. `data/` og `_privat/` står i `.gitignore` og fantes bare på PC-en. Rådet anbefalte en kopi av begge og en tagg, og kl. 17:05 var begge deler gjort (beskjeden 15.11 kl. 23:24 i dagsfila 15.11). Kopien ligger i en mappe utenfor repoet, og `Get-FileHash` viste at kopien av basen var lik originalen. Taggen `versjon-1-ferdig-2026-11-14` peker på `a3fb6cd9`, Utført-linja for 8.30, og er pushet til GitHub. Meldingen i taggen sier at den er appen slik den var da versjon 1 var ferdig, før 2.17. Spesifikasjonen for 2.17 foreslo i tillegg en kopi av `data/db/ose.db` før første kjøring med v1.1, og den kopien er vår, ikke vinduets.

2.17 ble bygget fra kl. 16:57 i et nytt vindu, med 37 tester og seks mutanter som alle ble fanget. Gjennomgangen med tre linser fant VG1 (høy), som ble rettet, og BH1 (middels), som ble spørsmål 19. PR #157 var grønn kl. 20:55 og ventet på oss. Kl. 21:07 godtok vi alle forslagene, også spørsmål 19, og sa at natta kunne brukes. Rett før flettingen ble avtrykket av kveldsradene regnet med `mode=ro`: 477 rader (kl. 21:22). Så ble PR-ene flettet etter vilkårene i tilleggene: uten nytt ja, låst til head-en, med CI grønn i alle jobbene og ingen åpne funn på middels eller høy grad i triagen (regel 25). Kveldsjobben sto som Disabled.
- **2.17**, signalet regnet i ettertid: kl. 21:23 (#157, `1fafddce`).
- **9.13**, dokumentrunden etter v1.1: kl. 22:53 (#158, `5afabbc9`). De 67 åpne punktene i `issues.md` ble sjekket mot main, og 3.4 og 8.2 ble satt til done.
- **8.31**, nettlesertestene for stegkortene og styrken for én dag: kl. 23:51 (#159, `167640bd`). De ni testene besto uten endring i appen.

Den siste gjennomgangen av alle bildene på main ble tatt først etter 2.17, kl. 21:58–22:02. Kl. 16:13 avgjorde vi at den tas etter at v1.1 er flettet. Rådet hadde anbefalt å ta den med en gang, i vinduet for bildene. Tillegg 2 kl. 21:15 la den rett etter Utført-linja for 2.17. 2.17 hadde endret to av bildene (`00f77291`). 17 av 18 bilder var like byte for byte. Det siste, omvisningen, var likt med et ekte museklikk, så ingen oppfølging ble laget.

**Utfordringer**

1. **Instruksjoner uten sluttlinje.**
   *Problem:* tillegg 7 til bildene ble limt inn to ganger like før kl. 05:15 uten sluttmarkøren. Instruksjonen for 2.17 ble først limt inn like før kl. 16:57, avkortet i steg 2 ved «Radene får». 13.11 hadde også instruksjonen for 8.29 kommet uten markøren like før kl. 11:26.
   *Løsning:* ingenting ble gjort før teksten kom hel, med markøren (regel 1). Hver avkortet innliming står i dagsfila.
   *KI sin rolle:* Claude Code så at linja manglet og stoppet. Teksten fram til der så hel ut.

2. **Et tillegg som aldri ble kjørt, og to tillegg med samme nummer.**
   *Problem:* kl. 05:23 ga rådet vinduet for bildene (3.3k) et tillegg med overskriften «Tillegg 7 til bildene av appen i README-en». Det skulle ta den siste gjennomgangen av alle bildene på main etter 8.30. Tillegget som heter tillegg 7 i dagsfila (kl. 05:15), er et annet: svaret kl. 05:10 om å starte testene på nytt. Tillegget fra kl. 05:23 står ikke i dagsfila for 14.11 og ble aldri kjørt.
   *Løsning:* rådet fant det kl. 16:12, da vi sendte loggen fra vinduet. Kl. 16:13 avgjorde vi at gjennomgangen tas etter at v1.1 er flettet, og den ble tatt etter flettingen av #157. Kilden er beskjeden 15.11 kl. 23:24 i dagsfila 15.11.
   *KI sin rolle:* Claude Code fant det ikke, fordi det ikke står i noen dagsfil. Steg 0 stopper et tillegg i feil vindu, men ikke et som aldri blir kjørt. Rådet fant det ved å lese loggen fra vinduet.

3. **API-feilen kl. 18:57.**
   *Problem:* svaret i vinduet for 2.17 stoppet med en API-feil midt i `docs/hjelp.md`, der fire avsnitt sa at signalet aldri regnes bakover. Hele settet kjørte da i bakgrunnen.
   *Løsning:* rådet skrev en fortsettelse kl. 19:00, limt inn kl. 19:07. Den ba vinduet se hvordan kjøringen gikk, før en ny pytest ble startet. Den la også til at appen migrerer basen ved første forespørsel. Derfor kan den ekte versjonen vi starter selv, være det første som kjører 2.17 mot basen, og kopien og avtrykket må tas før det.
   *KI sin rolle:* Claude Code tok opp arbeidet fra filene og kjøringen, ikke fra det avbrutte svaret. Rådet fant risikoen med migrasjonen, og den står nå under «Kontroll etter flettingen».

4. **Lite minne om natta.**
   *Problem:* natt til 14.11 stoppet lite minne både demoserveren og en kjøring av `--dokumentene` i vinduet for bildene.
   *Løsning:* kl. 05:18 svarte vi at det som stoppes av lite minne, startes igjen uten å spørre, og beskjeden kl. 05:21 sa det til vinduene. Instruksjonen for 2.17 hadde samme regel, og etter det stoppet lite minne ingenting.
   *KI sin rolle:* Claude Code førte hver stopp i sesjonsloggen og ventet ikke på et nytt ja for å starte igjen.

5. **Kvotesjekken ble glemt.**
   *Problem:* vinduene for 3.3k og 8.29 gjorde ikke kvotesjekken etter regel 15.
   *Løsning:* begge fører det under «Ikke gjort» i sesjonsloggen. Ingen av dem gjorde API-kall.
   *KI sin rolle:* Claude Code skrev selv at kvotesjekken ikke ble gjort, i stedet for å utelate den.

Det vi lærte: en stor endring sent i prosjektet kan gjøres trygt når grunnen står skrevet, appen er låst i en tag før endringen, og kontrollen etter flettingen er gruppens og står i spesifikasjonen. Vilkårene for fletting uten nytt ja må være like for alle PR-ene og sjekkes på head-en. Og en gjennomgang av bildene hører hjemme etter den siste endringen som rører dem. To tillegg med samme nummer skjuler at det ene mangler, så hvert tillegg må ha sitt eget nummer.

---

## 15.11.2026 – Svarene på dokumentrunden, 3.4 tilbake til review, og første kjøring med v1.1

*Joakim og Marian.*

Natta endte kl. 00:08 med sesjonsloggen for 8.31 og en oppsummering til oss. Den viste hva som var flettet, hva som venter, og at spørsmål 3–18 i 9.13 ventet på svar.

Kl. 05:20 svarte vi på alle 18 spørsmålene i 9.13, og rådet anbefalte det. Alle forslagene ble godtatt, utenom spørsmål 1. Vi holdt fast ved avgjørelsen 12.11 kl. 20:04 og 20:06: 3.4 blir done når README-prøven er tatt og ført, ikke før. Tillegg 3 hadde satt 3.4 til done kvelden før, og det rettet vi nå. 3.4 er tilbake i review i sprintstatusen, spesifikasjonen og `epics.md`, med en Rettet-linje i hver og i vurderingsmatrisen (`515c645c`). Hullet i brukslogga fra 05.11 til 14.11 står nå i §7 i PRD-en, og logga føres igjen fra 15.11 (`56adfe5d`). Svarene står under hvert spørsmål i spesifikasjonen for 9.13 (`830a6790`), og `issues.md` følger dem:
- 10 punkter er lukket.
- Fire står med en datert linje: to tas etter første kveldskjøring 16.11, §58 i `malinger.md` i en egen sak, og brukslogga føres fra 15.11.

Kl. 22:52 kjørte vi kveldsjobben uten nye kurser. Vi slo den på, startet den og slo den av igjen. Før det tok vi en ny kopi av basen og regnet avtrykket av kveldsradene. Etterpå var avtrykket det samme, med 477 rader. Migrasjonen 0014 var tatt, 3105 dager var regnet i ettertid for 18 aksjer, og jobben endte med kode 0 (beskjeden kl. 22:58). Tallene står under «Kontroll etter flettingen» i spesifikasjonen for 2.17. Det som står igjen, er at kveldens rader har KI-tekst, og det sjekkes etter kveldsjobben 16.11.

**Utfordringer**

1. **En avgjørelse som ble overkjørt av et tillegg.**
   *Problem:* avgjørelsen 12.11 sa at 3.4 settes til done etter README-prøven. Tillegg 3 til 2.17 kl. 21:15 14.11 sa at den skulle settes til done nå. 9.13 fulgte tillegget og førte det med en Rettet-linje under avgjørelsen.
   *Løsning:* svaret kl. 05:20 satte 3.4 tilbake til review. Alle stedene som sa done, fikk en ny datert linje, også punktene i `issues.md` og vurderingsmatrisen.
   *KI sin rolle:* Claude Code gjorde avviket synlig i spørsmål 1 med et forslag, og pekte på avgjørelsen det gikk imot. Avgjørelsen var vår.

2. **En beskjed i feil vindu.**
   *Problem:* beskjeden om kveldskjøringen kl. 22:58 var stilet til vinduet som skriver refleksjonsloggen. Den ble limt inn i vinduet som bygde 2.17, 9.13 og 8.31, før det vinduet fikk instruksjonen om refleksjonsloggen.
   *Løsning:* vinduet gjorde ingenting og sa fra. Da instruksjonen kom, ble beskjeden limt inn på nytt kl. 23:00 og ført.
   *KI sin rolle:* Claude Code så at vinduet ikke hadde noen oppgave med refleksjonsloggen, og stoppet i stedet for å gjette.

Det vi lærte: et tillegg som går imot en tidligere avgjørelse, må si det. Ellers blir det et spørsmål etterpå. Kontrollen etter en fletting som rører basen, kan bare gruppen ta, og den er bare ferdig når hvert punkt er sjekket, også KI-teksten neste kveld.

---

## 16.11.2026 – Svarene på kontrollrunden, to små storyer, og kursets seks steg i vår rekkefølge

*Joakim og Marian.*

Kontrollrunden etter v1.1 (9.14) ble kjørt natt til 16.11. Den leste den ekte basen bare med `mode=ro` og en kopi, og sjekket README-en, dokumentene, PRD-en, statusene og koden mot main. Ingen funn var på høy grad, og klare feil i dokumentene ble rettet på grenen. Kl. 09:51 svarte vi på alle de 12 spørsmålene, og rådet anbefalte svarene. PR #160 ble flettet kl. 11:45 (`19d37f80`).

Spørsmål 1 ble en egen liten story samme dag, 2.18. Med KI av sa aksjesiden likevel noe om KI-teksten for en dag i ettertid, og det gikk imot FR-601. Kl. 11:20 svarte vi at linja om at KI-teksten er slått av, står på forsiden, og FR-601 fikk det som unntak. 2.18 ble flettet kl. 12:36 (#161, `05bc46e7`), og FR-601 ble presisert etter BH3 i `df9c9f78`.

Kl. 15:39 valgte vi å ta spørsmål 10, 11 og 12 med en gang, ikke etter innleveringen, som vi hadde svart kl. 09:51. Det ble 9.15. Meldingene fra hentingen sier nå det v1.1 gjør, og `MinneNotatlagerMedKjoep` og `RETNINGENE` er tatt bort. Gjennomgangen fant BH1 (middels): skal fire ikonfiler i `src/static/` stå? Funnet fulgte av svaret vårt, så PR #162 ventet på oss (regel 25). Kl. 18:51 svarte vi «La dem stå». Kveldsjobben kl. 22:15 var den første med nye kurser etter v1.1, og kontrollen av den ble ført 17.11 (`a0bb9d29`).

**Kursets steg, og vår rekkefølge**

Kl. 19:01 ba vi om at dette skulle med i refleksjonsloggen. Faglærer skrev at kurset har gått gjennom 1) Product brief, brainstorming og research, 2) PRD med kravspesifikasjon (funksjonelle og ikke-funksjonelle krav), brukerreiser og omfang (MVP), 3) Design og UX, 4) Arkitektur med teknologiske valg, valg av database og strukturer, 5) Epics og brukerhistorier, og 6) sprintplanleggingen. Det som gjenstår, er implementasjonen, der /goal brukes til long-running tasks. Meldingen fra faglærer ligger ikke i repoet, så stegene står slik vi gjenga dem i instruksjonen 18.11 kl. 16:03.

Vi har gjort alle seks, men hoppet fram og tilbake. Vi gjorde research og testet EODHD natt til 20.09 (`50d72d10` og `c6f3581f`), før arkitekturen 22.09. Grunnen var at mye av oppgaven landet på gratisversjoner. Gratiskontoen gir 20 kall i døgnet og ett års historikk (`malinger.md`), og vilkårene stengte børsmeldingene. Det endret omfanget (MVP): plan A med børsmeldinger ble plan B med kurser og volum, fra 28.09.

Design og UX er steget der vi manglet mest:
- Designet kom etter at implementasjonen startet. Første sprint ble planlagt 24.09 (`4734aaf1`), og designreglene kom 01.10 (`designregler.md`).
- Vi har ingen samlet UX-spesifikasjon.
- Skissene kom 06.11, og brukertest 1 var 10.11.
- Brukerreisen (UJ-1) kom etter tilbakemeldingen på PRD-en 12.11, og den var den eneste.

Dette var godt:
- UX-loggen, som har rader helt fra 25.09.
- Kontrast, fokus og skjermleser.
- Merking som ikke bare bruker farge.
- Mobil på 390 px.
- De samme ordene på alle sidene.

Kl. 20:22 valgte vi å fylle på før brukertest 2, med flere brukerreiser og en heuristisk evaluering. De ble 9.16 og 9.17 og ble flettet 17.11.

Long-running tasks har vi løst på vår måte. Vi har brukt instruksjoner med stegvakt, vilkår for fletting uten nytt ja og pauser rundt kveldsjobben. Med /goal sjekker en annen modell etter hver runde om betingelsen er nådd. Vi prøver /goal på det samlede UX-dokumentet.

**Utfordringer**

1. **Et krav appen ikke holdt.**
   *Problem:* FR-601 sier at aksjesiden med KI av ikke har noen melding om KI. For en dag i ettertid sto likevel en setning om KI-teksten, fordi `detalj.ettertid` ble sjekket før `ki_vises` i `aksje.html`. Ingen test hadde fanget det.
   *Løsning:* 2.18 rettet malen samme dag, med en test som feilet mot malen før rettingen. Forsiden beholdt linja om at KI-teksten er slått av, og FR-601 fikk den som unntak (svaret kl. 11:20).
   *KI sin rolle:* kontrollrunden fant feilen og foreslo en egen story. Vinduet spurte om forsiden før det rettet noe, og unntaket var vårt valg.

2. **En kjøring som ikke var gyldig.**
   *Problem:* `--dokumentene` på main ble stoppet av lite minne etter 2.18. 112 underprosesser fikk ikke startet.
   *Løsning:* kl. 15:37 valgte vi selv å kjøre den på nytt lokalt. Rådet hadde anbefalt å la CI på main gjelde. Kjøringen kl. 15:42–16:03 ga 2966 bestått og 7 hoppet over.
   *KI sin rolle:* Claude Code skrev at kjøringen ikke var gyldig, i stedet for å regne den som grønn.

3. **Et svar som ble liggende til morgenen.**
   *Problem:* PR #162 ventet på svaret om BH1. Vi svarte kl. 18:51, men instruksjonen med svaret kom først kl. 21:52, og vinduet førte det kl. 21:53. PC-en gikk i hvilemodus kl. 23:06 og våknet kl. 10:40, så #162 ble flettet 17.11 kl. 11:07. Vinduet meldte først at ventingen var stoppet av lite minne.
   *Løsning:* en Rettet-linje i dagsfila sier at årsaken var hvilemodus, og vi slår av hvilemodus.
   *KI sin rolle:* Claude Code gjettet feil årsak. Rådet fant den riktige 17.11 kl. 11:02, og feilen ble rettet med en ny linje, ikke skrevet over.

Det vi lærte: kursets steg er en rekkefølge, men vår ble styrt av det vi målte. Med gratisversjoner måtte research og en test mot kilden komme før arkitekturen, og omfanget endret seg etterpå. Design og UX kom sent og i biter, og hullet viste seg først da en bruker testet appen. En kontrollrunde etter en stor endring kan finne et krav appen ikke holder, også der ingen test har sett etter.

---

## 17.11.2026 – Morgensjekken, og tre treff som ikke var feil

*Joakim og Marian.*

Siden 26.09 har `morgensjekk.py` kjørt på GitHub hver morgen (`8293849a`). Den samler commits, dagsfiler, sprintstatus, frister, lenker, en lekkasjesjekk og regel 20. En planlagt KI-økt leser utskriften, regner over nye tall i dokumentene og skriver en kort rapport til oss. Den bare leser, og sier alltid hva den ikke har sjekket. Vi har brukt rapporten som utgangspunkt for dagen nesten hver dag.

**Utfordringer**

1. **Skriptet så ikke instruksjonene i dagsfila.**
   *Problem:* sjekken sa 0 instruksjoner for 16.11. Overskriftene i dagsfila har tekst etter klokkeslettet («## 09:52, svarene …»), og skriptet teller bare «## 09:52» alene.
   *Løsning:* KI-økta talte for hånd og fant fem. Én var bare delvis gjort: PR #162 (9.15) ventet på svaret vårt om BH1. Vi hadde svart kl. 18:51, og svaret lå i instruksjonen kl. 21:50, men PC-en sov fra kl. 23:06 til 10:40. Svaret var ført kl. 21:53, men kom på GitHub først 17.11, og #162 ble flettet kl. 11:07.
   *KI sin rolle:* den sjekket tallet mot fila i stedet for å stole på det.

2. **Tre commits uten medforfatter etter regel 20.**
   *Problem:* regel 20 viste 226 av 229 commits de siste sju dagene.
   *Løsning:* to var faglærers commits 12.11, og én var en merge-commit fra GitHub (PR #149), så ingen brøt regelen. Vi lot historikken stå, fordi en omskriving ville ødelegge hashene vi viser til. Tellingen i skriptet bør bare ta med gruppens commits.
   *KI sin rolle:* den fant commitene og forklarte dem. Valget var vårt.

Det vi lærte: en daglig sjekk gir oversikt, men også falske alarmer. Et rart tall må sjekkes mot kilden før vi handler på det. Sjekken teller også nye «Rettet»-linjer: 18 det siste døgnet, i andre dokumenter enn PRD-en, som ikke har hatt noen siden 13.11. Det henger sammen med refleksjonsspørsmål 1 i tilbakemeldingen på PRD-en 12.11: en datert linje viser historikken, men koster den som skal lese teksten.

---

## 17.11.2026 – Tilbakemeldingen på PRD-en, det vi gjorde med den, og planen for brukertest 2

*Joakim og Marian.*

Faglærer vurderte PRD-en 12.11 mot kvalitetsrubrikken i bmad-prd (`tilbakemelding-prd.md`). Den var sterk på beslutningsklarhet, substans og strategisk sammenheng, god på testbarhet og på scope og avgrensning, og svak på brukbarhet for neste fase og formtilpasning. Hovedpunktet var at PRD-en var blitt en endringslogg, med daterte linjer oppå krav som ikke lenger gjaldt: «Den som skal lage UX, stories eller tester, må selv finne ut hva som er gjeldende.»

Dette gjorde vi:
- 9.11 skilte gjeldende tekst fra historikken. Den ble flettet 13.11 kl. 22:47 (`ef802733`).
- 9.20 gikk gjennom PRD-en mot den samme rubrikken 17.–18.11, etter en validering og svarene våre 17.11 kl. 12:29 («Rett alt, ID-ene står»), 13:03, 13:10 og 13:40. PRD-en fikk «Slik leser du PRD-en» øverst. Det som var bygget uten krav, fikk krav: FR-112, FR-208, FR-209 og FR-415.
- 9.20 la også til tre filer:
  - en sporingsfil med test (`prd-sporing.md`)
  - et svarbrev i faglærers rekkefølge (`tilbakemelding-prd-svar.md`)
  - «Teknologi og nøkler», i samme form som faglærers `technology.md`
- 9.20 ble flettet 18.11 kl. 11:02 (#167, `307109e9`).

Tallene i svarbrevet, med ordene telt som `\w+`:

| | Linjer | Ord | Daterte linjer |
|---|---:|---:|---:|
| Vurdert 12.11 | 2 264 | 30 660 | 174 |
| Etter 9.11 | 1 870 | 14 773 | 0 |
| Etter 9.20 | 2 132 | 18 026 | 0 |

PRD-en er lengre nå enn etter 9.11, fordi den har fått to brukerreiser, fire nye krav, en ordliste med tolv ord og regelen om målingen i FR-603.

Dette gjorde vi ikke, og hvorfor:
- ID-ene står, fordi spesifikasjonene, commitene og testene viser til dem.
- «Under 5 minutter» i SM-1 står, og avgjøres etter brukertest 2 (åpent punkt 28 i §8).
- Faglærers to refleksjonsspørsmål besvares i refleksjonsrapporten.

Samme dag gjorde vi PRD-en og appen klare til brukertest 2:
- **9.16**, brukerreisene UJ-2 og UJ-3 og suksessmålene SM-10 og SM-11: kl. 13:14 (#163, `7d4a331c`).
- **9.17**, en heuristisk evaluering av demoen med 13 funn: kl. 14:01 (#164, `fc70bdf3`).
- **9.18**, rettingene før brukertest 2: kl. 17:20 (#165, `9bf8769e`).
- **9.19**, grensen på 640–760 px og bildene av appen: kl. 21:28 (#166, `fced670f`).

18.11 kom 9.20 og 9.21, som har bildene av to av rettingene i README-en: kl. 13:11 (#168, `0c2ab7d2`).

**Planen for brukertest 2**

Brukertest 2 er tidligst fredag 20.11, ellers i helgen, med en ny person. Vi kaller oppgavene A–G. I `docs/brukertest.md` står del A og B fra brukertest 1, oppgaven om «i ettertid» og den nye oppgave G. De to nye suksessmålene måles der: SM-10 i oppgave G og SM-11 med et ekstra spørsmål i oppgave B. Til oppgave G skrev vi notater på tre aksjer i Min liste 17.11, så det finnes dager etterpå når testen tas.

Da vi brukte appen selv 17.11, fant vi fem ting, HE14–HE18:
- Fire av dem ble rettet i 9.18, sammen med funnene vi valgte fra evalueringen.
- HE15 viste seg å virke allerede: Følg har satt stjernen siden 11.11.
- 9.18 rettet HE2, HE3, HE5, HE8, HE9, HE10, HE14, HE16, HE17 og HE18, hver med en test som feilet før rettingen.
- 9.19 og 9.21 fulgte opp med linja på smal skjerm og bildene.
- HE1 blir først et spørsmål i testen.

Testpersonen i brukertest 1 ønsket anbefalinger og å kunne «spå» hva man bør følge med på (U112). Det ville vi også. Det er et råd, og NFR-06 sier nei. Appen viser i stedet signalet den dagen notatet ble skrevet, og hva aksjen og hovedindeksen gjorde etterpå (FR-208).

**Utfordringer**

1. **Et ordtall vi ikke fikk fram.**
   *Problem:* faglærer skrev ca. 28 700 ord. Python ga 30 660 med `\w+` og 29 030 med `str.split()`, så spriket sto åpent i 9.20 (regel 12).
   *Løsning:* rådet fant at `wc -w` med `LC_ALL=C` gir 28 752 på taggen. Forskjellen er 278 ord uten et eneste ASCII-tegn, blant annet 160 «—» og 77 «å», som `wc` ikke teller. Svarbrevet sier det, og vi godtok det 18.11 kl. 11:49.
   *KI sin rolle:* Claude Code valgte ikke ett av tallene, men lot spriket stå til det var forklart, og fant hvilke ord som utgjorde forskjellen.

2. **Seks feil på middels grad i vår egen tekst.**
   *Problem:* gjennomgangen av 9.20 ga 27 funn, 6 på middels og 21 lave. Eksempler:
   - FR-604 hadde fått snevrere mening.
   - At SM-1 ikke er nådd, sto ikke i PRD-en.
   - Lista over hva som er bygget fra v1.1, var feil.
   - Testen låste mindre enn svarbrevet sa.
   *Løsning:* alle seks ble rettet før flettingen, og PR-en ble ikke flettet med noe på middels åpent (regel 25).
   *KI sin rolle:* leseren i gjennomgangen hadde ikke skrevet teksten, og fant feil i det den samme økta hadde skrevet.
   *Rettet 2026-11-19 (gruppens svar kl. 18:47):* gjennomgangen av 9.20 hadde 23 funn, 6 på middels og 17 lave, ikke 27 og 21. Det er tallet i tabellen i spesifikasjonen for 9.20 og i rapporten fra gjennomgangen. De fire som ville gitt 27, er ikke funnet (`b73a6849`). Utført-linja 17.11 i dagsfila står som historikk.

3. **En push med en feil.**
   *Problem:* kl. 16:23 17.11 ble main pushet etter en kjøring av `--dokumentene` med «1 error», fordi kommandoen ikke sjekket utfallet. Commitene var bare dagsfila, loggen og Utført-linja.
   *Løsning:* en ny kjøring kl. 16:23–16:42 ga 2970 bestått og 7 hoppet over. Fra da av pushes main bare når kjøringen er grønn.
   *KI sin rolle:* Claude Code førte det som avvik i Utført-linja, og sjekken av utfallet ble en del av kommandoen.

4. **Hvilemodus igjen.**
   *Problem:* natta til 18.11 var PC-en i hvilemodus fra kl. 00:06 til 09:47, selv om vi sa 17.11 at hvilemodus slås av. Arbeidet med 9.20 sto stille.
   *Løsning:* 9.20 ble flettet kl. 11:02, og punktet står åpent i `issues.md`.
   *KI sin rolle:* Claude Code førte tidene og gjettet ikke årsaken denne gangen.

Det vi lærte: en PRD kan ha riktig innhold og likevel være vanskelig å bruke. Historikken hører hjemme i en endringslogg og i git, og kravteksten skal si hva appen gjør nå. Når faglærer og vi bruker samme rubrikk, blir svaret mulig å sjekke punkt for punkt. Å bruke appen selv fant fem ting som evalueringen ikke fant. Et ønske fra en testperson kan være forståelig og likevel gå imot et krav. Da viser appen fakta, ikke råd.

---

## 20.11.2026 – 18.–20.11: hvilemodus igjen, en sjekk som telte 0, et tall uten kilde, og tre storyer mot rådet

*Joakim og Marian.*

18.11 ble 9.20 flettet kl. 11:02 (#167, `307109e9`) og 9.21 kl. 13:11 (#168, `0c2ab7d2`). Samme kveld bygget vi 9.22: oppgavene for brukertest 2 i repoet og tre små rettinger, etter svarene våre 18.11 kl. 11:42, 11:49, 16:01 og 21:27. Rettingene var morgensjekken uten falske alarmer, «børsdager» i stedet for «handelsdager» og samme navn på sletteknappen. 9.22 ble flettet 19.11 kl. 00:16 (#169, `7480e72c`).

19.11 ble det tre storyer til:
- **9.23**, «51 boersdager» i koden og norsk tid i morgensjekken, etter svaret vårt kl. 09:59: flettet kl. 11:44 (#170, `3c7cbcfa`).
- **2.10**, høy og lav lagres med kursene, med en ny migrasjon (`0015_hoey_lav.sql`), etter svaret kl. 13:51: flettet kl. 16:40 (#171, `92862551`).
- **2.19**, en rad der lav er over sluttkursen, eller høy er under den, lagres uten høy og lav, etter svaret kl. 18:47: flettet kl. 20:04 (#172, `690fea4c`).

Samme dag skrev faglærer i Canvas at nettsiden ikke må publiseres, men at README-en må beskrive hvordan appen kjøres og hvilke API-nøkler som trengs. Svaret står i `innlevering.md`, og README-en fikk «API-nøkler» i «Kom i gang» (`bc2860a2` og `d764b9e5`): demoen trenger ingen nøkkel, den ekte versjonen trenger en gratis nøkkel fra EODHD på egen konto, og KI-teksten trenger ingen nøkkel med Gemma på maskinen.

20.11 ble brukertest 2 flyttet til søndag 22.11. Den ekte versjonen fryses til etter testen.

**Utfordringer**

1. **Hvilemodus igjen.**
   *Problem:* natta til 18.11 gikk PC-en i hvilemodus kl. 00:06 og våknet kl. 09:47, selv om vi sa 17.11 at hvilemodus slås av. Windows oppga «Button or Lid» som grunn (systemloggen, Kernel-Power 42).
   *Løsning:* vi endret innstillingene, så lokket og knappene ikke setter PC-en i dvale når den står i strøm.
   *KI sin rolle:* Claude Code førte tidene og gjettet ikke årsaken. Grunnen står i systemloggen.

2. **En sjekk som telte 0.**
   *Problem:* morgensjekken hadde ikke funnet noen instruksjoner i dagsfilene siden 11.11, fordi overskriftene var skrevet på en ny måte, med tekst etter klokkeslettet eller uten klokkeslett. Et tall som alltid er 0, så ut som at alt var i orden.
   *Løsning:* 9.22 teller hver «## »-overskrift og flere former av «Utført». Kjørt mot main før og etter ga 17.11 12 instruksjoner og beskjeder i stedet for 0, og 18.11 7 i stedet for 0. Tittelen i saken gikk fra «17 ting å se på» til «alt i orden».
   *KI sin rolle:* KI-økta talte for hånd 17.11 og så at tallet var feil. Vinduet for 9.22 kjørte sjekken før og etter og førte begge i spesifikasjonen.

3. **Et tall uten kilde.**
   *Problem:* 19.11 fant morgensjekken at 9.20 sa 27 funn, mens tabellen i spesifikasjonen bare hadde 23. Rapporten fra leseren i gjennomgangen hadde de samme 23. Tallet 27 sto også i oppføringen for 17.11 og i raden i `kvalitetssikring.md`.
   *Løsning:* de fire som ville gitt 27, ble lett etter i vinduets kilder fra 17.–18.11 og ikke funnet. Tallet ble rettet til 23 med daterte linjer, ikke skrevet over (regel 12, `b73a6849`), og oppføringen for 17.11 fikk sin linje etter svaret vårt kl. 18:47 (`a52bacf4`).
   *KI sin rolle:* 27 kom fra Claude Code selv, i spesifikasjonen for 9.20 (`307109e9`). Det rettet ikke tallet etter et anslag, men lette etter kilden og sa at den ikke fantes.

4. **Tre storyer mot rådet.**
   *Problem:* rådet anbefalte å vente med 9.23 til kodegjennomgangen etter brukertest 2, med 2.10 til etter brukertest 2, og med 2.19 til aksjesiden viser høy og lav. Vi tok alle tre samme dag. 2.10 hadde en ny migrasjon, kvelden før det som da var dagen for testen. Rådet trodde at kveldsjobben samme kveld ville gå med 2.10 hvis den ble flettet før kl. 22:10.
   *Løsning:* vi beholdt sikringene. Vi tok en kopi av basen før migrasjonen. Grenene brukte bare testbaser i egne worktrees, og PR-ene ble flettet uten nytt ja bare når CI var grønn i alle jobbene og ingen funn på middels sto åpne. Hovedkopien fikk 2.10 og 2.19 først etter at kveldsjobben var sjekket kl. 23:51 (Ready med resultat 0), og den ble trukket kl. 23:52.
   *KI sin rolle:* vinduet fant i `start/kveldshenting.ps1` at jobben bruker koden `origin/main` hadde ved midnatt, så 2.10 kunne ikke gå samme kveld, og sa fra kl. 14:42–14:49. Gjennomgangen fant at en base migrert av appen før jobben ville gitt en dag uten kveldsvurdering (BH1, middels). Derfor ventet hovedkopien.

Det vi lærte (forslag, som vi skriver om med egne ord i refleksjonsrapporten): en sjekk trenger selv en sjekk, fordi et tall som alltid er 0, ser ut som at alt er i orden. Et tall uten kilde rettes ikke etter gjetning, men til det som kan vises, med en datert linje om resten. Når vi velger mot rådet, beholder vi sikringene: testbaser, flettevilkår, pauser og en kopi av basen.

---

## 24.11.2026 – 21.–24.11: en story stoppet på grunnlaget, UX-dokumentene og skjermene, et svar koden ikke fulgte, og fem valg mot rådet

*Joakim og Marian.* Oppføringen har bare det som står i dagsfilene `docs/ai-prompts/2026-11-21.md` til `2026-11-24.md` og i commitene. Der det står **Gruppens egne ord**, skriver gruppen selv. Claude Code har ikke skrevet meninger i gruppens navn.

**Det som ble gjort**

21.11 ble kveldsjobben sjekket kl. 21:46: kjøringen 20.11, den første med 2.10 og 2.19, endte med resultat 0. Samme kveld ble en ny story for Epic 2, om kallene som er til overs, stoppet kl. 22:22, før noe var skrevet i repoet.

22.11:
- **2.20**, aksjene utenfor lista har ferske kurser når de følges, ble skrevet om og står som backlog (`b2dfd382`), med FR-416 som «senere» (`c82049f6`), etter svaret kl. 11:29. Rådet anbefalte svarene.
- **9.24**, UX-dokumentene `DESIGN.md` og `EXPERIENCE.md` med `bmad-ux`, uten nye designvalg: flettet kl. 16:21 (#173, `737ea494`). De hadde 13 og 8 åpne spørsmål til gruppen, og gruppen svarte kl. 18:23.
- **9.25**, svarene på UX-spørsmålene bygget, hver retting med en test som feilet før rettingen: flettet kl. 20:56 (#174, `c0192467`).
- **9.26**, `docs/skjermene.md` med skjermene ordnet etter epic og story, 53 bilder fra demoen: flettet 23.11 kl. 00:20 (#175, `16b74c35`), etter svaret kl. 19:05.
- Brukertest 2 ble flyttet til tirsdag 24.11 eller onsdag 25.11 (`5706ead5`, svaret kl. 18:23).

23.11:
- Svarene kl. 14:49 på spørsmålene i 9.25 og 9.26 ble ført (`cd479f50`), og hjelpen rettet (`042d922a`).
- **9.27**, statusene i «Dine egne aksjer» og «Følg en aksje» regner dagen: bygget etter svaret kl. 14:49 på spørsmål 3 i 9.25, og flettet 24.11 kl. 00:22 (#176, `93b26f50`), etter svarene kl. 22:25 og 23:27.

24.11:
- **9.28**, en egen aksje som er tatt inn uten kurser, står ikke som «Hentet»: flettet kl. 13:31 (#177, `4c5bfca8`), etter svaret kl. 12:57. Ingen migrering trengtes.
- **2.21**, en aksje som tas ut og inn igjen, får dagen den kom inn igjen: flettet kl. 14:42 (#178, `e80d9227`), etter svaret kl. 12:57.
- **2.22**, en egen kode, 4, når det eneste som mangler, er aksjer tatt inn etter kveldens henting: flettet kl. 16:25 (#179, `3f965546`), etter svaret kl. 14:29.
- **2.14**, eks.datoer føres inn for hånd, med migrasjonen `0016_eksdato.sql`: bygget på egen gren, og PR #180 ble åpnet kl. 17:37. Den er ikke flettet: etter svaret kl. 13:05 flettes den ikke før brukertest 2 er gjort. Rådet anbefalte det, fordi migreringen endrer den ekte databasen.
- **Kodegjennomgangen av v1** (`b76cd054`): `src/` og `start/` på `3f965546`, delt i fire, med fire roller i hver del. 79 funn: 2 på høy grad, 19 på middels og 58 lave. Ingen kode ble endret, og funnene på middels og høy er forslag til storyer etter brukertest 2.

**Utfordringer**

1. **En story som ble stoppet fordi grunnlaget var feil (21.11).**
   *Problem:* instruksjonen kl. 22:02 beskrev en story om kallene som er til overs. Tre ting i den stemte ikke med koden og målingene: jobben bruker kallene også når børsen er stengt, de 2 kallene i reserve gjelder bare kontrollen i 2.13, og alle de 280 aksjene utenfor lista var alt målt.
   *Løsning:* storyen ble stoppet kl. 22:22, og ingenting av den ble skrevet i repoet. Den ble skrevet om 22.11 som 2.20, etter svaret kl. 11:29.
   *KI sin rolle:* Claude Code sjekket hvert tall og hver henvisning mot koden og `malinger.md` før noe ble skrevet (regel 3), og spurte da kravet i PRD-en ville krevd en endring i en test.
   **Gruppens egne ord:** *(skrives av gruppen)*

2. **Et svar som ikke stemte med det koden gjør (9.28).**
   *Problem:* svaret 23.11 kl. 23:27 sa at statusen skulle si at kursene kommer «ved hentingen neste børsdag». Jobben går hver dag, og en aksje som tas inn fredag kveld, får kursene lørdag kveld. Det ble vist med en test. Grenen sa derfor dagen etter, også i helgen, og avvek fra ordlyden i svaret.
   *Løsning:* PR #177 ble ikke flettet 24.11 kl. 01:36, selv om CI var grønn, fordi funnet fulgte av svaret (regel 25). Gruppen svarte kl. 12:57: behold det grenen gjør. Rådet anbefalte det. PR-en ble flettet kl. 13:31.
   *KI sin rolle:* leseren i gjennomgangen fant avviket (ECH1, middels). Claude Code skrev testen som viser hva hentingen gjør en lørdag, og stoppet før flettingen.
   **Gruppens egne ord:** *(skrives av gruppen)*

3. **Kode 1 en kveld der alt er i orden.**
   *Problem:* testen i 9.28 viste at kjøringen kl. 22:45 ender med kode 1 når den tar inn en aksje uten kall. Oppslaget 24.11 viste at `start/kveldshenting.ps1` gir koden videre, så `LastTaskResult` kan stå som 1 selv om kveldens henting gikk som den skulle. Hjelpen sa alt at det ikke er en feil.
   *Løsning:* gruppen svarte kl. 14:29 at det rettes nå, i 2.22. Gjennomgangen av 2.22 fant tre veier der den nye koden kunne komme selv om noe manglet (middels), og de ble rettet før flettingen.
   *KI sin rolle:* oppslaget, storyen og gjennomgangen. Funnene på middels kom fra leseren i gjennomgangen, ikke fra den som skrev koden.
   **Gruppens egne ord:** *(skrives av gruppen)*

4. **Feil Claude Code gjorde selv.**
   *Problem:* to tellinger i 9.27 var feil: 4 lave funn rettet og 10 som sto, i stedet for 5 og 9, i PR-en og Utført-linja 23.11 kl. 16:20, og 16 funn i stedet for 14 i spesifikasjonen. I 2.21 la en test en kjøring etter midnatt norsk tid, så den feilet. Beskjeden «få ut kurser i dag» 23.11 kl. 23:50 kunne leses på flere måter.
   *Løsning:* tallene ble rettet med daterte linjer, mot tabellene i spesifikasjonene. Testen ble rettet, og 2.21 og 2.22 har en test som holder klokkeslettene faste og før midnatt, etter gruppens beskjed 24.11 kl. 14:31. Ved beskjeden kl. 23:50 ble ingenting hentet; vinduet spurte, og svaret kl. 23:58 var at ingen henting var ment.
   *KI sin rolle:* feilene var Claude Codes egne. Tellingene ble funnet ved å telle radene i tabellene på nytt.
   **Gruppens egne ord:** *(skrives av gruppen)*

5. **Fem valg mot rådet.**
   *Problem:* rådet anbefalte fem ganger noe annet enn det gruppen valgte:
   - **Spørsmål 3 i 9.25** (svaret 23.11 kl. 14:49): rådet ville vente til etter brukertest 2. Gruppen valgte nå, og det ble 9.27.
   - **9.27** (svaret 23.11 kl. 22:25): rådet anbefalte «i morgen» etter første kjøring, som stripa. Gruppen valgte «i kveld» helt til midnatt.
   - **9.28** (svaret 23.11 kl. 23:27): rådet anbefalte å vente til etter brukertest 2. Gruppen valgte nå.
   - **2.21** (svaret 24.11 kl. 12:57): rådet anbefalte å vente til etter brukertest 2. Gruppen valgte nå.
   - **2.22** (svaret 24.11 kl. 14:29): rådet anbefalte å vente til etter brukertest 2. Gruppen valgte nå.

   Gruppen fulgte rådet i svarene 22.11 kl. 11:29 om 2.20, i spørsmål 1 og 2 i 9.25 og begge i 9.26 (23.11 kl. 14:49), i dagen i 9.28 (24.11 kl. 12:57), og i at 2.14 ikke flettes før brukertest 2 (24.11 kl. 13:05).
   *Løsning:* sikringene sto i alle fem: ingen ny migrasjon, bare testbaser, en test som feilet før hver retting, gjennomgang med fire roller, og fletting bare med grønn CI og ingen åpne funn på middels eller høy grad. For 9.28 sa instruksjonen kl. 23:29 at en migrering ikke skulle gjøres uten svar, og grunnen står der: «Grunnen er databasekopien og den ekte versjonen før testen.» Andre grunner for valgene står ikke i dagsfilene.
   *KI sin rolle:* Claude Code bygget storyene og førte i spesifikasjonene hvor gruppen valgte mot rådet.
   **Gruppens egne ord, om hvorfor vi valgte mot rådet:** *(skrives av gruppen)*

**Brukertest 2** ble flyttet fra søndag 22.11 til tirsdag 24.11 eller onsdag 25.11 (svaret 22.11 kl. 18:23).

**Det vi lærte:** *(skrives av gruppen, med egne ord)*

---

## 30.11.2026 – 25.–30.11: en pause i arbeidet, og brukertest 2 utsatt til storyene er flettet

*Joakim og Marian.* Oppføringen har bare det som står i dagsfilene `docs/ai-prompts/2026-11-24.md`, `2026-11-26.md` og `2026-11-30.md` og i commitene, og det gruppen sa 30.11 kl. 14:10 og 15:41, som står ordrett i anførselstegn. Claude Code har ikke skrevet meninger i gruppens navn.

**Det som skjedde**

- Siste commit før pausen var 25.11 kl. 00:39 (`db753a9c`), Utført-linja for instruksjonen 24.11 kl. 21:54.
- 26.11 kl. 22:22 bestemte gruppen at brukertest 2 utsettes til alle storyene fra kodegjennomgangen av v1 og 2.14 er flettet. Rådet anbefalte det. Svaret erstatter svaret 24.11 kl. 21:47 om å flette etter testen. Det ble ført 26.11 kl. 22:24–22:26 i fire commits (`68261ea2`, `2099121d`, `018833fb` og `a04a3695`), som lå lokalt og ble pushet 30.11.
- Arbeidet startet igjen 30.11, med instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`. Den første storyen etter pausen, 2.25, ble flettet 30.11 kl. 14:46 (#181, `c1337a6c`).
- Testdagen for brukertest 2 er ikke satt.

**Gruppens egne ord**

- 30.11 kl. 14:10: «Claude var oppbrukt, så vi måtte vente til restart, og dermed ble det forsinkelser.»
- 30.11 kl. 15:41: «Det ble rush i forhold til eksamen, som vi har brukt mye tid på å forberede, så det ble en tidsklemme. Men vi følte vi hadde kontroll, så vi prioriterte. Det meste er bygget, så innspurten kunne fortsette når vi var ferdige med de andre eksamenene.»

**Det vi lærte** (gruppens egne ord, 30.11 kl. 15:41): «Ikke ha mye programmering rett i eksamensukene.»

## 05.12.2026 – Etter brukertest 2

*Joakim og Marian.* Oppføringen har bare gruppens egne ord fra 05.12 kl. 16:26 og 23:54 og 06.12 kl. 00:53, ordrett i anførselstegn, og det instruksjonen 06.12 kl. 20:48 i `docs/ai-prompts/2026-12-06.md` sier om sammenhengen. Claude Code har ikke skrevet meninger i gruppens navn.

**Gruppens egne ord**

- 05.12 kl. 16:26: «vi fant ut et par ting fra testen. noe vi trodde var bra som tenkt kjøp og salg føltes unødvendig hadde jo friteksten. visningen hvordan den føltes og noen tips til å endre, fant en feil på aksjen på i går og teksten som ikke var på noen andre steder. innblikk i at 5 minutter for en førstegang er nok for avansert om man ikke klarer å rette opp med å ta omvisning med en gang. så heller ha ideen om 5 minutter etter at man har gått igjennom det en gang.. da er det mer reelt selv om han forstod på 8 minutter. hadde han fått mer tid og utforsket på egen hånd ville han nok forstått mer også. fikk ikke noen informasjon om hva appen handlet om så var helt grønn ved start og vi sa ikke noe..»
- 05.12 kl. 23:54: «Målet var under 5 minutter. Test 2 tok 8 minutter, fordi eksempelet kom for sent. Derfor la vi et eksempel i steg 2.» Eksempelet er blokk 8g om omvisningen. *Merknad 2026-12-06:* eksempelet er bestemt og venter; det er ikke flettet.
- 06.12 kl. 00:53, om KI: «viktig refleksjonspoeng i forhold til KI og hindre at den finner på ting selv». Sammenhengen: dager regnet ut i ettertid har signalstyrke, men ingen KI-tekst, med vilje.

**SM-1** (gruppens svar 05.12 kl. 16:28, rådet anbefalte det): SM-1 i PRD-en endres ikke. Resultatet står som ikke nådd, og tanken om 5 minutter etter omvisningen står bare her, som et forslag til en neste versjon.

## 06.12.2026 – Bransjene, lørdagsmålingen og omvisningen

*Joakim og Marian.* Oppføringen har gruppens egne ord fra 06.12 kl. 20:48, ordrett i anførselstegn og uten retting av skrivefeil, og en faktaliste som er merket for seg. Claude Code har ikke skrevet meninger i gruppens navn.

**Gruppens egne ord** (06.12 kl. 20:48)

- Om bransjene: «rart at vi skulle finne det men viser jo at KI gjør feil også .»
- Om 2.20: «var et viktig poeng å fullføre hva vi har startet og vi liker det.»
- Om omvisningen: «testpersonen hjalp, vi så ha skippet over ting som var lange og hoppet for å finne frem, en litt utolmodig å finne ut. Følte kanskje litt press ettersom vi kun gjenntok setningene når han spurte om noe. leste igjennom selv og følte også endel var tungt og fra lett grafikk til tungt stoff ble kontrasten stor. så vi endreer for å være mer brukervennlig å kese.»

**Ført av rådet, ikke gruppens refleksjon**

- 8.33 (Angre ved alle) flettet kl. 00:31 ([`34fd1ce1`](https://github.com/IBE160-2026/G74-lund-osen/commit/34fd1ce1)). Gruppen angret de fire ønskene i den ekte versjonen kl. 13:35; basen lest med mode=ro og i orden.
- Gruppen fant i den ekte versjonen at de tre egne aksjene hadde to ulike bransjer. Rettet i 2.27 ([`0df673b9`](https://github.com/IBE160-2026/G74-lund-osen/commit/0df673b9)), som virker fra kveldsjobben mandag 07.12.
- 2.20: gruppen valgte bare lørdagsmålingen, med søndag som reserve. Rådet anbefalte å droppe 2.20 i v1.
- Omvisningen er tegnet om etter testen (kortere tekster, merkene fra appen, KI forklart ett sted); byggingen venter.
- Innleveringsfristen er tirsdag 15.12.

**Gruppens egne ord om brukertest 2** (06.12 kl. 22:30 og 22:35, ordrett og uten retting av skrivefeil)

- Kl. 22:30: «for det tok 8 minutter på testpersonen.  men stiller oss også kritisk til at vi ikke fikk lov å stille spørsmålet i testen, han måtte selv finne ut at det var det svaret vi var ute etter.  når vi diskuterte etterpå så forstod han det tidligere sa han men ifølge testen så ble det feilet. men testen var satt sånn, men der skulle vi kanskje gjort kriteriene litt selv og ikke overlatt alt til claude å lage uten å stille kritiske spørsmål. så vi føler at testen ble vellykket selv om resultatet ikke viser det. men det visktigste var at visningen det viktige kom for langt uti og dermed tok det lengre tid å få svaret.»
- Kl. 22:35: «siden krav, men istedenfor å justere tiden opp kan vi si 5 minutter, men jo mer avansert appen blir jo mer blir det å oppdage og lære så balansegang. men visningen er under 5 minutter du får svaret. men første gang man starter så vil nok 10 minutter-15 minutter være mer realistisk å sette sammen og lage liste og sette sammen lister og gå igjennom. Eller skulle vi tatt en justering til 10 minutter for å være sikker? aksjer kan jo være et tungt stoff for folk som ikke interesserer seg så vil kanskje 5 min være for lite men for interesserte så er det nok er tnakene våre»

**Ført av rådet, ikke gruppens refleksjon** (gruppens svar 06.12 kl. 22:36, rådet anbefalte det)

- SM-1 i PRD-en beholdes på 5 minutter. Resultatet i brukertest 2 står som 8 minutter, ikke nådd.
- Tanken om ett mål på 5 minutter for kjernesvaret og 10–15 minutter første gang for å sette opp lista, står bare i refleksjonen, som forslag til en neste versjon.
- Beregnet lesetid i den nye omvisningen er om lag 2 minutter til eksempelet i steg 2; det er en beregning, ikke en test.

## 07.12.2026 – Gjennomgangen av omvisningen

*Joakim og Marian.* Oppføringen har gruppens egne ord fra 07.12 kl. 18:03, ordrett i anførselstegn og uten retting av skrivefeil, og en faktaliste som er merket for seg. Claude Code har ikke skrevet meninger i gruppens navn.

**Gruppens egne ord** (07.12 kl. 18:03)

- Om omvisningen: «vi har fått kuttet tid og full gjennomgang»
- Om halvfet skrift og den gule streken: «visuelt så kan vi se at det er forskjell så hjernen kanskje registrer at her må man se ekstra på..»

**Ført av rådet, ikke gruppens refleksjon**

- Gruppen gikk gjennom hele omvisningen steg for steg 07.12, fra bilder av hvert steg i demoen og i den ekte versjonen, og tok et valg for hvert funn.
- Forslaget til ny omvisning gikk fra 33 til 29 steg i demoen og fra 32 til 28 i den ekte. Omvisningen i appen i dag har 26 steg; den nye bygges i 8.37c.
- Lesetiden er anslått til 10–12 minutter, mot 13–16 før gjennomgangen. Det er et anslag, ikke målt.
- Feil som ble funnet og rettet i omvisningen: tall i et eksempel som ikke stemte med appen, ord som ikke stemte med siden (for eksempel «halvfet» og «i dag»), og ringer som lå under boksen.
- Funn som ble endringer i appen: gul strek i stedet for «halvfet» i forklaringene, kolonneoverskriftene på samme høyde, og T, B og I tydeligere i kursgrafen (8.38 og 8.39).
- Omvisningen bygges etter notatene (8.37c), og bildene tas når gruppen har godkjent den.

## 08.12.2026 – Fire storyer flettet, og nye arbeidsregler mot 15.12

*Ført av vinduet (Claude Code), ikke gruppens refleksjon.* Faktaene er hentet fra `docs/ai-prompts/2026-12-08.md` og git-loggen. Reglene og hvorfor de finnes: [regler-og-hvorfor.md](regler-og-hvorfor.md).

- 8.35 ble flettet kl. 11:29 ([`570bfe7a`](https://github.com/IBE160-2026/G74-lund-osen/commit/570bfe7a), #201). Demoen starter med 18 aksjer, alle med kurser.
- macOS-jobben i CI hadde feilet på hver kjøring av grenen for 8.35. Demoen startet, men steget sendte `curl` rett inn i `grep -q`, og forsiden var blitt større enn røret holder på Mac. Steget henter nå forsiden til en fil, med en test som feilet før rettingen.
- 8.37a ble flettet kl. 12:11 ([`3a1da493`](https://github.com/IBE160-2026/G74-lund-osen/commit/3a1da493), #202). Tenkt kjøp og tenkt salg er tatt bort fra sidene. Tabellen står i basen, men ingen kode leser den.
- README-prøven 07.12 er ført i `docs/kvalitetssikring.md` §9 ([`90a3ffe2`](https://github.com/IBE160-2026/G74-lund-osen/commit/90a3ffe2)). Prøven ble tatt på samme PC med en ny Windows-bruker, og det står som forbehold.
- 8.37b ble flettet kl. 16:04 ([`38c69e69`](https://github.com/IBE160-2026/G74-lund-osen/commit/38c69e69), #203). Notatene er ett kort per aksje, med linjer under. Migreringen `0017` ble først prøvekjørt mot en midlertidig kopi av gruppens kopi av basen, med samme sha256 før og etter.
- Omstarten av den ekte versjonen ble flyttet til onsdag 09.12, fordi kveldsjobben kjører koden main hadde ved midnatt, og eldre kode ikke åpner en base som er migrert av nyere.
- 8.41 ble flettet kl. 20:48 ([`11bdff84`](https://github.com/IBE160-2026/G74-lund-osen/commit/11bdff84), #204). Lenken øverst på aksjesiden sier hvor man kom fra og går tilbake dit. Grensen for pytest-jobben i CI ble 25 minutter, fordi jobben ble avbrutt ved den gamle grensen på 15.
- Kl. 21:43 avgjorde gruppen nye arbeidsregler for å bli ferdig før 15.12. Det ble færre storyer, lave funn bygges som foreslått uten å vente på gruppen, og byggeagenten kan arbeide om natta, men det flettes ikke om natta.

## 09.12.2026 – Den nye omvisningen flettet, og omstarten

*Ført av vinduet (Claude Code), ikke gruppens refleksjon.* Faktaene er hentet fra `docs/ai-prompts/2026-12-09.md` og git-loggen. Reglene og hvorfor de finnes: [regler-og-hvorfor.md](regler-og-hvorfor.md).

- Byggeagenten bygde 8.37c om natta i to PR-er. Gjennomgangen med fire roller fant 67 funn i PR 1, to av dem høye, og 52 i PR 2, ingen høye.
- Gruppen svarte på G1–G20 kl. 01:35. Gjennomgangen av rettingene ga fem middels funn og ett lavt (R1–R6), som ble lagt fram for gruppen og bygget etter svaret kl. 11:12.
- 8.37c ble flettet: #205 (steg 1–21) kl. 17:00 ([`382d8b30`](https://github.com/IBE160-2026/G74-lund-osen/commit/382d8b30)) og #206 (steg 22–29) kl. 19:07 ([`737d151f`](https://github.com/IBE160-2026/G74-lund-osen/commit/737d151f)). Omvisningen har 29 steg i demoen og 28 i den ekte versjonen.
- macOS-jobben i CI ble avbrutt fem ganger i kø uten steg før den ble grønn på sjette forsøk. Det er ført i spesifikasjonen for 9.33 ([`0a964cac`](https://github.com/IBE160-2026/G74-lund-osen/commit/0a964cac)).
- Gruppen tok en kopi av basen før omstarten. Den ekte versjonen ble startet på nytt, og webserveren migrerte basen til versjon 17. Omvisningen virket der.
- Dobbeltklikket stoppet i hovedmappa, fordi den er en klon, så gruppen startet webserveren direkte.
- Spesifikasjonen for 8.38 kom i tre deler og to tillegg kl. 19:36–20:31, med gruppens egen gjennomgang av omvisningen kl. 19:50–20:30.
- Kl. 23:33 var alle fem PR-ene for 8.38 bygget, med grønn CI på hver. Ingen var flettet.

## 10.12.2026 – 8.38 i fem PR-er, README-storyen og PRD-sjekken

*Ført av vinduet (Claude Code), ikke gruppens refleksjon.* Faktaene er hentet fra `docs/ai-prompts/2026-12-10.md` og git-loggen. Reglene og hvorfor de finnes: [regler-og-hvorfor.md](regler-og-hvorfor.md).

- Gruppen svarte på S1–S16 i 8.38 kl. 00:05. Svarene var bygget kl. 02:37, med en test for hver S.
- 9.34 ble flettet kl. 13:52 ([`06d191a4`](https://github.com/IBE160-2026/G74-lund-osen/commit/06d191a4), #207). README-en er rettet etter prøven 07.12.
- PRD-sjekken, runde 1, ble flettet ([`18e9a7f2`](https://github.com/IBE160-2026/G74-lund-osen/commit/18e9a7f2), #213), med brukslogga og statusen for SM-2, SM-5 og SM-9.
- Etter 9.34 og PRD-sjekken hadde fire av PR-ene for 8.38 konflikter med main, og CI startet ikke på tre av dem. Gruppen sa ja til forslaget om konfliktene kl. 15:32.
- 8.38 ble flettet i fem PR-er kl. 16:54–19:01 (#208–#212, den siste [`d5fe8001`](https://github.com/IBE160-2026/G74-lund-osen/commit/d5fe8001)): merkene i hjelpen, omvisningen, KI-oppsettet, tekstene og utseendet med «?».
- Gruppen valgte en ny liten story, 8.43, med tre nivåer for omsetning på «Følg en aksje». Rådet hadde anbefalt å føre den som videre arbeid.
- Spesifikasjonene for 8.39 og 8.42 ble skrevet. 8.39 hadde ett høyt spørsmål: appen kan ikke skille utbytte fra splitt med dataene den har. Gruppen avgjorde at U for utbytte venter til etter innleveringen.
- 8.42 ble bygget om kvelden og natta oppå 8.39, som utkast i #215. 75 av 88 nye tester feilet mot koden fra før.

## 11.12.2026 – 8.39 flettet, regel 26 og funnene i den ekte versjonen

*Ført av vinduet (Claude Code), ikke gruppens refleksjon.* Faktaene er hentet fra `docs/ai-prompts/2026-12-11.md` og git-loggen. Reglene og hvorfor de finnes: [regler-og-hvorfor.md](regler-og-hvorfor.md).

- Spesifikasjonen for 8.43 ble skrevet, med 13 akseptkriterier og 16 spørsmål. Gruppen svarte på de fire middels kl. 12:15.
- Rettingene i 8.39 ble bygget med testene først: 31 av 55 nye tester feilet før rettingen. Steg 15 i omvisningen ble delt i to etter gruppens svar kl. 14:25.
- 8.39 ble flettet kl. 16:23 ([`12030488`](https://github.com/IBE160-2026/G74-lund-osen/commit/12030488), #214): kursgrafen, graftittelen og Børsometeret.
- Hovedmappa ble hentet inn med `git merge --ff-only` kl. 17:15. Gruppen avgjorde samme ettermiddag at bare vinduet henter main inn i hovedmappa. Det ble regel 26, flettet kl. 21:41 ([`96199ec4`](https://github.com/IBE160-2026/G74-lund-osen/commit/96199ec4), #216).
- Gruppen gikk gjennom den ekte versjonen kl. 17:45–18:06, og funnene ble story 8.44. Spesifikasjonen fikk 23 akseptkriterier, 21 nye tekster og 16 spørsmål, og tilleggene fra kvelden ble ført i den.
- KI-rettingen fikk et vilkår: den skulle bygges søndag 13.12 bare hvis 8.42, 8.43 og 8.44 var flettet innen kl. 12.
- Testarket for brukertest 3 ble lagt i `docs/brukertest.md` ([`5ea6527f`](https://github.com/IBE160-2026/G74-lund-osen/commit/5ea6527f)), og planen fram til 15.12 i `docs/innlevering.md` ([`a15df317`](https://github.com/IBE160-2026/G74-lund-osen/commit/a15df317)).

## 12.12.2026 – 8.42 og 8.43 flettet, og prøven med felles mal

*Ført av vinduet (Claude Code), ikke gruppens refleksjon.* Faktaene er hentet fra `docs/ai-prompts/2026-12-12.md` og git-loggen. Reglene og hvorfor de finnes: [regler-og-hvorfor.md](regler-og-hvorfor.md).

- Om natta leste fire roller 8.42 og fant fem middels funn og 20 lave. Gruppen svarte på de middels kl. 00:45, og rettingene ble bygget med en test som feilet først.
- 8.42 ble flettet kl. 11:30 ([`73181944`](https://github.com/IBE160-2026/G74-lund-osen/commit/73181944), #215): signalet dag for dag, U144 og ordlista.
- 8.43 ble flettet kl. 16:26 ([`e04ff903`](https://github.com/IBE160-2026/G74-lund-osen/commit/e04ff903), #217): tre nivåer for omsetning på «Følg en aksje». Den første CI-kjøringen hadde 3 feil av 8498 tester, som byggeagenten rettet.
- En prøve med felles mal for omvisningen og «?»-boksene ble laget på en egen gren, med 176 bilder før og etter. Siden ble smalere for å gi plass til boksen, og periodevalget brøt over to linjer.
- Gruppen sa nei til felles mal kl. 16:30. Prøvegrenen ble slettet, og noen få endringer i utseendet ble lagt til 8.44.
- Hovedmappa ble hentet inn to ganger, kl. 12:30 og kl. 17:46, uten ny migrasjon.
- 8.44 fikk mange tillegg fra gruppen gjennom dagen, og en byggeagent begynte å bygge den oppå main.
- En oversikt over 08.–12.12 ble lagt øverst i dagsfila. Tolv storyer og saker var flettet, og gjennomgangene hadde 437 funn: 384 rettet, 45 avvist og 8 utsatt.

## 13.12.2026 – Brukertest 3, README-prøven og tillegget i briefen

*Ført av vinduet (Claude Code), ikke gruppens refleksjon.* Faktaene er hentet fra `docs/ai-prompts/2026-12-13.md` og git-loggen. Reglene og hvorfor de finnes: [regler-og-hvorfor.md](regler-og-hvorfor.md).

- CI på PR #218 (8.44) hadde to røde tester om morgenen. 8.44 var ikke flettet kl. 12, så KI-rettingen gikk til videre arbeid ([`2ebbc805`](https://github.com/IBE160-2026/G74-lund-osen/commit/2ebbc805)).
- Byggeagenten for 8.44 og agenten for README-PR-en stoppet kl. 11:59, og vinduet arbeidet videre selv.
- Arket for brukertest 3 følger kriteriet i briefen ordrett ([`cbebc86e`](https://github.com/IBE160-2026/G74-lund-osen/commit/cbebc86e)), og sjekklisten for README-prøven står i `docs/innlevering.md` ([`a02f8f82`](https://github.com/IBE160-2026/G74-lund-osen/commit/a02f8f82)).
- 8.45 (stjernen) ble bygget på en egen gren. 18 av 19 nye tester feilet først, og etter rettingen besto stjernetestene alle 24 gangene de ble kjørt. Den ble ikke flettet.
- Tillegget 13.12 i briefen og unntaket i regel 17 ble flettet kl. 18:51 ([`ed6a7e42`](https://github.com/IBE160-2026/G74-lund-osen/commit/ed6a7e42), #219). Versjon 8 står urørt, og ingen ny tag ble laget.
- Gruppen tok brukertest 3 om kvelden, og pytest-låsen sto fra kl. 19:17 til kl. 22:03. Funnet ble story 8.48, omvisningen i to deler.
- I README-prøven installerte en person utenfor gruppen den ekte versjonen fra README-en. Lista over aksjer å følge var tom, fordi børslista bare lå hos oss. Søket traff inne i navnene, og aksjer som alt ble fulgt, manglet i lista uten forklaring. Begge funnene ble story 8.46.
- Funnene fra gruppens test av installasjonen er ført som funnet, ikke rettet før innleveringen ([`68f35223`](https://github.com/IBE160-2026/G74-lund-osen/commit/68f35223)). Byggeagenten for 8.47, som skulle rette dem, ble stoppet etter gruppens svar kl. 22:38.

## 14.12.2026 – Flettingene før innleveringen, regel 16 og installasjonstesten av 8.47

*Ført av vinduet (Claude Code), ikke gruppens refleksjon.* Faktaene er hentet fra `docs/ai-prompts/2026-12-14.md` og git-loggen. Reglene og hvorfor de finnes: [regler-og-hvorfor.md](regler-og-hvorfor.md).

- Kl. 00:12 trakk gruppen tilbake beskjeden om å droppe 8.47, og 8.47 ble bygget videre.
- 8.44 og 8.45 ble ikke flettet om natta. Gjennomgangen av 8.44 hadde ett høyt og åtte middels funn åpne. Det høye var at en side kunne svare med feil 500 ved en bestemt sortering.
- 8.51 ble flettet kl. 11:03 ([`68854902`](https://github.com/IBE160-2026/G74-lund-osen/commit/68854902), #220): KI venter på modellen. 8.48 ble flettet kl. 12:33 ([`5bbccd5e`](https://github.com/IBE160-2026/G74-lund-osen/commit/5bbccd5e), #221): omvisningen i to deler.
- Kl. 13:20 avgjorde gruppen at alt skulle flettes samme dag, i en fast rekkefølge.
- Ny tekst i steg 1 og 2 i omvisningen ble flettet kl. 13:44 ([`546fdfbb`](https://github.com/IBE160-2026/G74-lund-osen/commit/546fdfbb), #222), og U140 kl. 14:09 ([`9a4b1e2b`](https://github.com/IBE160-2026/G74-lund-osen/commit/9a4b1e2b), #224). 8.46, børslista og søket, ble flettet kl. 14:41 ([`e051fc10`](https://github.com/IBE160-2026/G74-lund-osen/commit/e051fc10), #223).
- Kl. 15:00 endret gruppen regel 16: navn og koder på børsnoterte selskaper kan vises, men tall fra EODHD vises aldri ([`8f5868fd`](https://github.com/IBE160-2026/G74-lund-osen/commit/8f5868fd)).
- README-en for innleveringen ble skrevet om på en egen gren etter gruppens svar gjennom dagen, og var ikke flettet kl. 17:30. Hovedmappa ble hentet inn fire ganger, kl. 11:08, 12:50, 14:36 og 15:13.
- Installasjonstesten av 8.47 på en ny Windows-bruker startet kl. 17:04. Gruppen ba om at ingen pytest kjøres på maskinen til testen er ferdig, fordi Gemma trenger minnet.
- Kl. 17:10 kjørte Ollama ikke hos hovedbrukeren, men i en annen innlogget Windows-sesjon, og den holdt port 11434. Porten gjelder hele maskinen. Kl. 17:20 kjørte Ollama ikke i noen sesjon, og ingenting lyttet på porten. Mellom de to sjekkene, ca. kl. 17:15, meldte gruppen i økta at den andre brukeren var logget av og stengt. Meldingen står ikke i dagsfila. Sjekkene står der kl. 17:10 og 17:20.
- «Din egen liste» i begge versjonene ble flettet kl. 18:02 ([`3501bf44`](https://github.com/IBE160-2026/G74-lund-osen/commit/3501bf44), #226), etter at to feil fra CI var rettet ([`008043e0`](https://github.com/IBE160-2026/G74-lund-osen/commit/008043e0)).
- Gruppen testet main på en ny Windows-bruker, med ZIP-fila fra main, fordi lenken til grenen for 8.47 ikke kunne limes inn hos den nye brukeren. Funnene kl. 18:02–18:04: uv krevde J, Gemma ble ikke installert ved første start, og EODHD-vinduet åpnet seg før noen hjelpetekst. Lista over Oslo Børs fra 8.46 ble hentet. De tre første er det 8.47 retter ([`5db34ee5`](https://github.com/IBE160-2026/G74-lund-osen/commit/5db34ee5)).
- Fra samme test: søket i «Følg en aksje» ga ingen treff når noen bokstaver var skrevet, men aksjen kom fram med «Vis alle». Koden ble bare lest, og årsaken ble lagt fram for gruppen uten å rettes. I to steg i del 2 av omvisningen sto boksen høyere enn i de andre, og «Børsdagen kort fortalt» var tom uten å si hvorfor, fordi Gemma ikke var installert. Det siste er det 8.49 retter ([`0324ba8f`](https://github.com/IBE160-2026/G74-lund-osen/commit/0324ba8f)).
- Installasjonstesten av 8.47 ble tatt på nytt på en ny Windows-bruker, med mappa fra grenen for 8.47, og var ferdig kl. 18:35. Det kom ikke noe spørsmål om uv, ikke noe valg for Gemma og ikke noe eget vindu for Gemma. Nøkkelen ble godtatt, snarveien ble laget, og appen åpnet seg av seg selv, etter 7 minutter i alt ([`2962ad4c`](https://github.com/IBE160-2026/G74-lund-osen/commit/2962ad4c)).
- Kursene ble ikke hentet i installasjonstesten, fordi testkontoen hos EODHD hadde brukt kvoten sin i testen av main samme ettermiddag. Gruppens konto var ikke brukt.
- Funnet fra installasjonstesten var at nettleseren åpnet eodhd.com før forklaringen om nøkkelen var lest. Etter gruppens svar kl. 18:35 åpnes nettleseren 15 sekunder etter forklaringen ([`8498c2d8`](https://github.com/IBE160-2026/G74-lund-osen/commit/8498c2d8)), og tiden i vinduet er «ca. 8 minutter»: 7 målt, pluss ca. 1 minutt for hentingen av kursene ([`ac71974d`](https://github.com/IBE160-2026/G74-lund-osen/commit/ac71974d)). 8.47 ble flettet kl. 19:35 ([`8d95a9ae`](https://github.com/IBE160-2026/G74-lund-osen/commit/8d95a9ae), #225).
- Kl. 18:45 avgjorde gruppen ny prioritet for kvelden. Faglærer tagger repoet en gang 15.12, uten klokkeslett. Det viktigste skal derfor være på main før kl. 22:10, ingenting flettes 22:10–23:58, og resten flettes fra 23:58 og regnes som usikkert.
- Kl. 19:03–19:06 kom ny rekkefølge før 22:10: 8.47, README, 8.49, 8.44 og boksen i steg 15/16 i omvisningen. Kl. 19:59 ble den justert: README og ASA-PR-en først, den som er grønn først, så #228, 8.49 og 8.44 hvis den rekker 22:10.
- Steg 15 i del 2 av omvisningen, «Følg en aksje med ett trykk», fikk hvert merke på sin egen linje med én setning rett under, i en egen PR (#228), etter gruppens svar kl. 19:03–19:06. Kl. 19:59 valgte gruppen én setning for «ikke målt ennå»: «Måles når appen har kall til overs. Kan følges, og merkes da «Utenfor målingen».» ([`8527d9cb`](https://github.com/IBE160-2026/G74-lund-osen/commit/8527d9cb)). Boksen i steg 15/16 ble tatt ut av PR-en igjen ([`0c55f579`](https://github.com/IBE160-2026/G74-lund-osen/commit/0c55f579)) og venter på 8.44.
- Funnene fra gruppens tester 14.12 står i UX-loggen som U170–U173. Boksen i steg 8 i del 1 overlapper litt og er godtatt fordi man kan rulle (U170). Lista står dobbelt i «Børsdagen kort fortalt» når Min liste er de samme 15, og det rettes etter 23:58 (U171) ([`9fe5fc17`](https://github.com/IBE160-2026/G74-lund-osen/commit/9fe5fc17)). Aksjer gruppen har lagt til selv, vises med «ASA» i navnet (U172, funnet kl. 19:20), og overskriftsraden i «Dine egne aksjer» er for høy (U173, svaret kl. 19:23) ([`9fbfd35b`](https://github.com/IBE160-2026/G74-lund-osen/commit/9fbfd35b)). U172 og U173 rettes i samme lille PR (#229).
- Funnene ble først ført som U161–U164, men de numrene var brukt av brukertest 3 på README-grenen. De fikk de ledige numrene U170–U173 kl. 19:32 ([`c97b0193`](https://github.com/IBE160-2026/G74-lund-osen/commit/c97b0193)).
- README-agenten var stoppet, og låsen for pytest sto igjen uten at noen pytest kjørte. Låsen ble fjernet, og en ny agent tok README-testene videre fra der den forrige stoppet. Den tok låsen kl. 19:37.
- Gruppen tok bildene av den ekte versjonen selv, og rådet sjekket hvert bilde for kurser, prosenter, MNOK og nøkkel (beskjeden lagret kl. 19:59). To av bildene viser fortsatt «ASA» og byttes ut etter ASA-PR-en. Bildene tas inn i repoet i bilderunden etter siste fletting av appen.
- Kl. 19:59 sa gruppen ja til alle de ti punktene i forslaget til README (9.35), og til pausen på 15 sekunder i `docs/installasjon.md` med samme ordlyd som i vinduet.
- Hovedmappa ble hentet inn tre ganger til, kl. 18:38, 19:30 og 20:12, hver gang etter «Begge er lukket». Ingen av gangene hadde main en ny fil i `src/migrasjoner`.
- Navnet uten «ASA» og overskriftsraden i «Dine egne aksjer» ble flettet kl. 20:43 ([`e1cd7342`](https://github.com/IBE160-2026/G74-lund-osen/commit/e1cd7342), #229), og steg 15 i del 2 av omvisningen kl. 21:13 ([`fb325ed0`](https://github.com/IBE160-2026/G74-lund-osen/commit/fb325ed0), #228).
- Kl. 20:38 bestemte gruppen at teksten «Ingen kurser i basen ennå» står som den er før innleveringen, og den er ført som U174.

### 29.–30.12.2026: hva som er gjort
Vi har gjort den ekte versjonen trygg å bruke hver dag, og rettet funnene fra våre egne gjennomganger.
- Siste børsdag og hentingen (2.28 del 1–3): appen henter forrige børsdag når den åpnes, viser hvor mange kall som er brukt, og bare én henting kan gå om gangen. Første ekte bruk viste at dager kunne mangle, og at to hentinger samtidig kunne bruke kvoten dobbelt.
- KI-teksten (4.5): retningssetningen bygger bare på fakta appen har regnet ut.
- Målingen av omsetning (2.30): kall som ellers går tapt, brukes nå også på helligdager.
- Notatene og listene (8.55 og 8.58): «Slett linja» med «Angre», og «Legg til i lista» for bransjelistene.
- Små og lave punkter fra gjennomgangene (8.56, 8.57 og 8.59).
- Børsometeret (8.60): signalstyrken står også i små ruter når den får plass, et volum under det vanlige heter «under vanlig», og forklaringen og «?» sier hva rammen gjelder.
- Toppen av «Signalet dag for dag» (8.61): merkene er forklart i fire korte kort og ett langt, og innledningen står bak «?».
- Den første ekte kveldskjøringen 28.12 gikk uten feil, og appmappa er bygget på nytt fra siste main.

Det vi justerte underveis: endringer i lange avsnitt gjøres som små Edit og sjekkes med word-diff før commit. Prøvefeil settes tilbake med git checkout, ikke for hånd. Når flere grener er klare samtidig, flettes én om gangen og de andre rebases. Rettingene er bygget med testene først, og de fleste er gjennomgått med fire roller og prøvd med mutanter. Alt er kjørt i CI før fletting. En test som stoppet et ord som kunne leses som råd i 8.58, ble fanget av CI og rettet samme kveld.

Det som er planlagt før bruken i 2027, er bygget. Resten av storyene i sprint-status.yaml står i backlog for en senere versjon. Planen videre er å bruke appen aktivt gjennom 2027.

# Joakims oppføringer

## 25.09.2026 – Samarbeidet så langt

### Dato / deltaker(e)

Joakim og Marian. Ført av Joakim.

### Hva ble gjort eller foreslått?

I starten var fokuset å komme i gang. Vi har samarbeidet tett, snakket oss
gjennom ideer og valg og brukt tankekart. Etter samtalene har Marian i hovedsak
lagt informasjonen inn i Claude, på sin maskin.

### Hva førte det til?

Valgene er tatt sammen. Derfor har felles commits fra 25.09 meg som medforfatter
(regel 20 i `CLAUDE.md`).
