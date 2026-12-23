---
title: "Målinger — grunnlaget for PRD-en"
status: aktiv
created: 2026-09-20
updated: 2026-12-23T21:32
---

# Målinger — grunnlaget for PRD-en

*Rettet 2026-11-09 (gruppens svar 08.11 kl. 22:14):* der en avgjørelse i dette dokumentet står som én persons, som «Marians beslutning», «godkjent av Marian» eller «Marian bestemte», var den gruppens, og svaret ble gitt i økta for gruppen. Det en person gjorde selv, som å sende en e-post eller regne for hånd, står som før.

Alle tall PRD-en bygger på, med metode og dato, slik at de kan etterprøves eller
kjøres på nytt. PRD-en beholder konklusjonene; detaljene ligger her.

Grepet er at lesestrømmen ikke skal bære tallene, men at tallene skal finnes og
kunne kontrolleres.

Målingene i §0–§6 er gjort 2026-09-20, §7 er fra 2026-09-21, §8–§10 fra 2026-09-22, og §11 fra 2026-09-23.

---

## 0. Medietesten 17.09.2026

Denne målingen bærer én av de tre begrunnelsene for KI-laget (PRD 4.3), men er
den eneste uten metodebeskrivelse og rådata. Den er ført opp her for å gjøre
mangelen synlig, ikke for å skjule den.

**Hva som er kjent**, gjengitt fra `docs/ai-prompts/product-brief/claude-utkast.md`
linje 19:

> I vår egen test av finansnyheter 17.09 hentet vi ti nyheter for DNB. Flere av
> dem handlet i realiteten om Infosys, om europeiske aksjer generelt eller om
> helt andre selskaper, og nevnte DNB bare fordi selskapet var ett av mange
> symboler i artikkelen. For Frontline var bildet motsatt: nyhetene var i
> hovedsak faktisk om selskapet eller om oljemarkedet det opererer i.

**Metode:** ti nyhetstreff per selskap, lest og vurdert manuelt. To selskaper,
DNB og Frontline.

**Det som mangler:**

| Mangler | Hvorfor det betyr noe |
|---|---|
| Hvilken nyhetskilde treffene kom fra | Kilden er nå avklart som EODHDs nyhets-API, men innsamlingen er avhengig av vilkårskontrollen — se åpent punkt 1, og punkt 5, som ble lukket 26.09. *Rettet 2026-09-26:* her sto «se åpne punkter 1 og 5». |
| Rådata eller loggført resultat per artikkel | Testen kan ikke etterprøves, og kan ikke gjenbrukes som en del av testsettet på 50 |
| Nøyaktig hvor mange av de ti som var feiltreff | «Flere av dem» er ikke et tall. De to andre målingene i dette dokumentet har tall |

**Konsekvens for testsettet på 50 artikler:** motprøven med Frontline viser at
feiltreffraten varierer sterkt med selskapet. Et testsett hentet fra bare én
selskapstype vil måle feil. Sammensetningen må dekke begge mønstrene.

Skal testen bære vekt i innleveringen, bør den kjøres på nytt med kilde, tall og
rådata loggført — slik de to andre målingene er.

---

## 1. Likviditet i aksjeuniverset

**Metode.** Ett `/api/eod`-kall per symbol med `from=2026-06-22`, 15 kall totalt.
65 handelsdager, siste 2026-09-18. Omsetning regnes som `volume × close` per
handelsdag; medianen tas over perioden. Median, ikke gjennomsnitt, fordi
enkeltdager med ekstrem omsetning ellers løfter et symbol som til vanlig
omsettes tynt.

**Rådata.** `data/volumsjekk-raa-2026-09-20.json` — tidsstemplet øyeblikksbilde,
skrives aldri om (jf. FR-406). Fila finnes **bare lokalt** og er ikke sporet i
git; skillet mellom utledede tall som publiseres og datasett som blir liggende,
står i `docs/kilder-og-rettigheter.md`.

| # | Symbol | Selskap | Sektor | Median omsetning | Andel av median |
|---|---|---|---|---:|---:|
| 1 | EQNR | Equinor | Energi | 919,9 MNOK | 4,11× |
| 2 | DNB | DNB Bank | Finans | 400,4 MNOK | 1,79× |
| 3 | KOG | Kongsberg Gruppen | Industri | 374,7 MNOK | 1,67× |
| 4 | AKRBP | Aker BP | Energi | 312,1 MNOK | 1,39× |
| 5 | NHY | Norsk Hydro | Materialer | 293,0 MNOK | 1,31× |
| 6 | FRO | Frontline | Shipping | 284,8 MNOK | 1,27× |
| 7 | VAR | Vår Energi | Energi | 252,9 MNOK | 1,13× |
| 8 | TEL | Telenor | Telekom | 223,9 MNOK | 1,00× |
| 9 | YAR | Yara International | Materialer | 220,5 MNOK | 0,98× |
| 10 | MOWI | Mowi | Sjømat | 182,1 MNOK | 0,81× |
| 11 | ORK | Orkla | Konsum | 140,3 MNOK | 0,63× |
| 12 | SALM | SalMar | Sjømat | 81,8 MNOK | 0,37× |
| 13 | GJF | Gjensidige Forsikring | Finans | 59,8 MNOK | 0,27× |
| 14 | DNO | DNO | Energi | 34,7 MNOK | 0,16× |
| 15 | MPCC | MPC Container Ships | Shipping | 32,3 MNOK | 0,14× |

Median for universet: 223,9 MNOK per dag.

**Funnet som avgjorde kriteriet.** DNO omsetter flere aksjer per dag enn DNB,
men til en lav aksjekurs blir det 34,7 MNOK mot DNBs 400,4 MNOK. MPCC
viser samme mønster. Målt på antall aksjer alene ville begge de lavest omsatte
symbolene sett ut som de hørte hjemme øverst på lista. Derfor måles likviditet i
kroner, ikke i volum.

---

## 2. EODHD — kvote og oppførsel

Hentet fra EODHDs dokumentasjon 2026-09-20.

| Forhold | Hva som gjelder |
|---|---|
| Publiseringstid | Ingen dokumentert tid for Oslo Børs. Generell regel: «2–3 timer etter at børsen stenger». Oslo stenger 16:20 lokal tid, så ~19:20 er *utledet*, ikke dokumentert |
| `from` / `to` | Begge inklusive, `YYYY-MM-DD` |
| Kostnad per kall | Ett kall per symbol **uansett intervallengde** |
| Gratisnivå | 20 kall i døgnet, ett års historikk |
| Kvotenullstilling | Midnatt GMT — dette er *ikke* publiseringstid |
| `adjusted_close` | Regnes om bakover ved hvert nytt utbytte. Dokumentasjonen sier serien skal lastes ned på nytt, ikke skjøtes på |

Konsekvensene er skrevet inn i FR-402 (kontroll mot forventet børsdag),
FR-403 (etterfylling) og FR-406 (to lagre).

---

## 3. NewsWeb — intervall, historikk og resultattak

**Endepunkt:** `api3.oslo.oslobors.no/v1/newsreader/list`, med parametrene
`category`, `issuer`, `fromDate` og `toDate`.

### Intervall og historikk

| Test | Resultat |
|---|---|
| `fromDate` alene | Returnerer ett døgn |
| `fromDate` + `toDate` | Ekte intervall — 175 meldinger over 3 døgn i ett kall |
| Ett år tilbake (2025-09-19) | 59 meldinger, http 200 |
| Tre år tilbake (2023-09-19) | 98 meldinger, http 200 |
| Søndag 2026-09-13 | 2 meldinger — meldinger følger kalenderdøgn, ikke børsdager |

### Resultattaket

| Forespurt intervall | Meldinger | Dager returnert | `data.overflow` |
|---|---:|---|---|
| 2 dager | 226 | 2 av 2 | `false` |
| 5 dager | 555 | 5 av 5 | `false` |
| 6 dager | 557 | 6 av 6 | `false` |
| 7 dager | 557 | 6 av 6 (12.09 var en tom lørdag) | `false` |
| 19 dager | 601 | **7 av 19** | `true` |

Taket ligger mellom 557 og 601 meldinger. API-et returnerer de **nyeste** i
intervallet og forkaster resten med http 200 og ingen feilmelding.

**Parametre uten effekt:** `limit`, `count`, `size`, `length`, `rows`, `page`,
`start`, `offset` — alle testet, ingen endret resultatet.

**Feltet som avslører avkortingen:** `data.overflow`. Udokumentert, men
verifisert i begge retninger. Skrevet inn som FR-405.

---

## 4. Meldingsbildet for universet

**Metode.** 2026-08-22 til 2026-09-18, **28 kalenderdager**, hentet i sju biter
à fire døgn med `overflow` kontrollert i hver. Filtrert til de 15 utstederne.

**Resultat:** 121 meldinger, **4,3 per kalenderdag**. Mengden er ikke problemet.

Fordelingen er ujevn: de 15 selskapene hadde meldinger på bare 19 av 28 dager,
og på de dagene var snittet 6,4. To dager var helt uten meldinger på hele børsen
— søndag 2026-08-23 og lørdag 2026-09-12.

*Rettet 2026-09-20: tallet 26 var antall dager med minst én melding på børsen,
ikke periodens lengde. Perioden er 28 kalenderdager.*

| Kategori | Antall | Andel |
|---|---:|---:|
| Utsteders meldeplikt ved handel i egne aksjer | 35 | 28,9 % |
| Annen informasjonspliktig regulatorisk informasjon | 24 | 19,8 % |
| Ikke-informasjonspliktige pressemeldinger | 18 | 14,9 % |
| Meldepliktig handel for primærinnsidere | 10 | 8,3 % |
| Renteregulering | 10 | 8,3 % |
| Endringer i rettighetene til aksjer/verdipapirer | 7 | 5,8 % |
| Halvårsrapport | 6 | 5,0 % |
| Flagging | 5 | 4,1 % |
| Eks.dato | 3 | 2,5 % |
| Innsideinformasjon | 3 | 2,5 % |

**Meldinger per selskap over fire uker:** TEL 15, SALM 15, EQNR 12, DNB 11,
GJF 10, FRO 9, ORK 8, NHY 7, AKRBP 6, KOG 6, VAR 6, MOWI 5, MPCC 4, DNO 4,
YAR 3.

### Språkdubletter

32 av 121 meldinger (26,4 %) er samme melding på norsk og engelsk, publisert
samme minutt fra samme utsteder. To eksempler:

- Equinors melding om en ny transje i tilbakekjøpsprogrammet, på engelsk og norsk
- DNBs ukentlige statusrapport for tilbakekjøpsprogrammet, på engelsk og norsk

*Titlene er byttet med beskrivelser 2026-09-24 (regel 16 i `CLAUDE.md`). De ligger i historikken.* Kategorien er ikke ført for disse to.

Skrevet inn som FR-501.

### Samlekategorien — belegget for KI-vurderingen

De 18 meldingene i `IKKE-INFORMASJONSPLIKTIGE PRESSEMELDINGER` inneholder både
reelle hendelser og ren støy, med samme kategorifelt:

| Reell hendelse | Støy |
|---|---|
| Aker BP: produksjonsstart på et felt | Hydro: invitasjon til en investordag |
| Kongsberg: et oppkjøp er fullført | MPCC: skal presentere på en investorkonferanse |
| Telenor: et datterselskap får en rammeavtale med en forsvarskunde | Gjensidige: ny leder for investorrelasjoner |
| Telenor: en transaksjon er gjennomført | Gjensidige: analytikerdag |

*Titlene er byttet med beskrivelser 2026-09-24 (regel 16 i `CLAUDE.md`). De ligger i historikken.*

### Tilbakekjøpskategorien — samme problem

Kategorien er `UTSTEDERS MELDEPLIKT VED HANDEL I EGNE AKSJER`
(`begrunnelser.md` §1).

| Reell hendelse | Rutine |
|---|---|
| SalMar: oppstart av et tilbakekjøpsprogram | DNB: ukentlig statusrapport for tilbakekjøpsprogrammet |

*Titlene er byttet med beskrivelser 2026-09-24 (regel 16 i `CLAUDE.md`). De ligger i historikken.*

Ført som åpent punkt 8 i PRD-en.

### Kontroll av briefens eget tall

Briefen oppgir at 15.09.2026 ga 102 meldinger fra 73 utstedere, hvorav 31
rentejusteringer. Kontrollert: alle tre tallene stemmer, `overflow: false`.

Men **ingen av de 31 gjaldt noen av de 15 selskapene i universet**.
Renteregulering kommer fra obligasjonsutstedere.

Døgnet er samtidig et godt eksempel i den *andre* retningen: av de 14 meldingene
som gjaldt universet den dagen, var fire språkdubletter — Equinors tilbakekjøp og
Hydros investordag, begge på norsk og engelsk.

Briefen er rettet 2026-09-20; eksempelet er erstattet med den målte støyen for
vårt eget univers.

---

## 5. Signaltesten

**Metode.** Modellen i FR-701 kjørt mot `data/volumsjekk-raa-2026-09-20.json`.
Alle beregninger på `adjusted_close`.

**Vinduet er tynt:** 50-dagers snittet krever 50 dagers historikk, så av 65
handelsdager gir bare **15** et gyldig signal — 2026-08-31 til 2026-09-18.
Alle tall under er derfor foreløpige.

### Terskel mot volumfaktor

| Volumfaktor | Terskel ≥2: snitt / mest / minst | Terskel ≥3: snitt / mest / minst | Dager uten noen på ≥3 |
|---|---|---|---|
| 1,25× | 7,5 / 15 / 3 | 2,1 / 7 / 0 | 4 av 15 |
| **1,5× (valgt)** | **5,4 / 13 / 2** | 1,6 / 7 / 0 | 7 av 15 |
| 2,0× | 4,8 / 12 / 1 | 0,8 / 7 / 0 | 12 av 15 |

Terskel 3 gir syv av femten dager helt uten utslag. Med volumfaktor 2,0 er tolv
av femten tomme. For en demonstrasjon i uke 45 er det en reell risiko.

### Nøytralsonens virkning

| | Uten nøytralsone | Med ±2 % |
|---|---:|---:|
| Styrke 0 | 0,0 % | 11,1 % |
| Styrke 1 | 64,0 % | 57,8 % |
| Styrke 2 | 25,3 % | 22,7 % |
| Styrke 3 | 10,7 % | 8,4 % |
| Retning positiv | 68,0 % | 65,3 % |
| Retning negativ | 19,6 % | 14,7 % |
| Retning blandet | 12,4 % | 8,9 % |
| Retning ingen | 0,0 % | 11,1 % |

Uten nøytralsone kan signalstyrke 0 ikke forekomme, fordi en aksje alltid ligger
enten over eller under sitt eget snitt. Skrevet inn som FR-702.

### Samvariasjon

Bare 2 av 15 dager hadde 10 eller flere av de 15 over terskel 2. Unntaket var
2026-09-18, med 7 av 15 på bevegelse −1 samtidig. Frykten for at signalet mest
måler «markedet beveget seg» ble altså ikke bekreftet i dette vinduet, men
vinduet er for kort til å avgjøre spørsmålet.

---

## 6. Målinger som gjenstår

| Måling | Formål | Kostnad |
|---|---|---|
| ~~Nyhetstest mot én `.OL`-ticker~~ | ~~Avgjøre om `/api/news` svarer på gratisnivå i det hele tatt~~ | **Gjort 2026-09-21, se §7.2. Kostet 5 kall, ikke 10. Svaret er ja** |
| ~~Har NewsWeb et språkfelt?~~ | ~~Avgjør om FR-501 kan bruke språkkode eller må bygge på heuristikk~~ | **Gjort 2026-09-21, se §7.3. Svaret er nei — heuristikken må beholdes** |
| ~~Signaltest mot ~200 handelsdager~~ | ~~Låse terskel, volumfaktor og nøytralsonebredde~~ | **Gjort 2026-09-21, se §7.4. 15 kall, 199 dager. Alle tre verdiene holdt** |
| Vilkårskontroll NewsWeb + Euronext | Avgjøre om datagrunnlaget holder | 0 kall, frist 2026-09-27. *Rettet 2026-10-03 (kontrollen 26.09, P4):* gjort. Vilkårene til EODHD og Euronext ble kontrollert 2026-09-21 (`prd.md` §2), og fristen gruppen satte for svaret fra Euronext, var 28.09 (åpent punkt 1 i `prd.md` §8) |
| Relevanseksperiment del 1, innsamling av ~50 medieartikler | Grunnlaget for symbolmatching mot KI-klassifisering | `extraLimit`, uke 39–40. Kalltallet kontrolleres i første forespørsel. *Rettet 2026-10-03 (kontrollen 26.09, P4):* gjort 25.09, med 40 kall, 20 fra dagskvoten og 20 fra bonuskvoten (`relevanseksperiment.md` §6) |
| Relevanseksperiment del 2, KI-klassifiseringen | Symbolmatching mot KI-klassifisering | 0 kall mot EODHD. Venter på KI-laget og på betingelse 4 *Lagt til 2026-10-06:* utgår. Marians beslutning 2026-10-06 kl. 21:11: del 2 av relevanseksperimentet kjøres ikke, og story 9.5 utgår. Grunnen er rettighetene: nyhetene kan brukes privat, men ikke i en app som kan bli tilgjengelig for andre, og henvendelsene om dem er ikke besvart. Del 1 viste at mye av nyhetene kunne vært silt bort, og den brukes i refleksjonsrapporten. |
| Kontrollregning av de tre sjekkene *(lagt til 2026-10-01)* | Vise at trend, bevegelse og interesse i aksjedetaljen stemmer: én aksje og én børsdag regnes for hånd i et regneark fra rådatafila i data/, og sammenlignes med tallene appen viser. Regnearket blir liggende lokalt, fordi det inneholder rådata. Bare tallene side om side, og om de stemmer, føres hit | 0 kall. Gjort 2026-10-06, se under |
| Sluttkurs, høy og lav mot Oslo Børs *(lagt til 2026-10-01)* | Vise at kursene fra EODHD stemmer med børsens egne tall: noen dager sammenlignes for hånd med børsens side, lest av en av oss | 0 kall |

**Rekkefølgen er bestemt av kvoten, ikke av prioritet.** Nyhetstesten var
budsjettert til 10 kall og signaltesten til 15; dagsgrensen er 20, så de kunne
ikke kjøres samme dag. Nyhetstesten gikk først fordi et negativt svar velter
relevanseksperimentet, og det måtte oppdages tidlig. Signaltesten kunne vente
et døgn uten at noe annet stoppet. Kvoten nullstilles midnatt GMT.

*Rettet 2026-09-21: nyhetstesten kostet 5 kall, ikke 10 (§7.2). Rekkefølgen
ville vært den samme, men premisset om at de to ikke får plass samme dag holdt
ikke.*

### Kontrollregningen av de tre sjekkene, EQNR 2026-10-05 *(lagt til 2026-10-06)*

EQNR og børsdagen 2026-10-05, regnet for hånd av Joakim i et regneark fra
`data/raa/kurser-raa-2026-10-05.json`, med 51 rader fra 27.07 til 05.10. Appens tall er vurderingen som ble lagret
05.10, lest med `SqliteVurderingslager.les` fra `data/db/ose.db` uten å regne
noe på nytt (AD-7). Regnearket ligger bare lokalt i `data/kontroll/` (regel 10).
Bare de utledede tallene står her, ingen kurser eller volumer (regel 16).

| | Regnearket | Appen (lagret 05.10) | Stemmer |
|---|---|---|---|
| Avvik fra snittet (`trend_avvik`) | 0,0201 | 0,020140 | Ja |
| Endring 05.10 (`dagens_endring`) | 0,0030 | 0,002979 | Ja |
| Standardavvik (`standardavvik`) | 0,0181 | 0,018062 | Ja |
| Volum mot medianen (`volumforhold`) | 0,8798 | 0,879759 | Ja |
| Trend | 1 | 1 | Ja |
| Bevegelse | 0 | 0 | Ja |
| Interesse | 0 | 0 | Ja |
| Styrke | 1 | 1 | Ja |
| Retning | Positiv | Positiv | Ja |

Et tall stemmer når appens verdi, avrundet til fire desimaler, er lik regnearkets.
**Alt stemmer.** Trend lå 0,014 prosentpoeng over grensen på 2 %: avviket
var 2,0140 %. Kontrollen gjelder én aksje og én dag.

### Kontrollregningen av de tre sjekkene, GJF 2026-10-02 *(lagt til 2026-10-06)*

GJF og børsdagen 2026-10-02, regnet for hånd av Joakim i et regneark fra
`data/raa/kurser-raa-2026-10-02.json`, med 51 rader fra 24.07 til 02.10. Appens
tall er vurderingen som ble lagret 02.10, lest med `SqliteVurderingslager.les`
fra `data/db/ose.db` uten å regne noe på nytt (AD-7). Regnearket ligger bare
lokalt i `data/kontroll/` (regel 10). Bare de utledede tallene står her, ingen
kurser eller volumer (regel 16).

**Slik ble dagen valgt:** etter regelen i instruksjonen kl. 22:23 06.10, den
første aksjen og dagen med utslag på bevegelse. Av 45 lagrede aksjedager hadde 8
utslag på bevegelse og ingen på interesse, så vi visste at bevegelse slo ut, men
ikke tallene.

| | Regnearket | Appen (lagret 02.10) | Stemmer |
|---|---|---|---|
| Avvik fra snittet (`trend_avvik`) | -0,0736 | -0,073593 | Ja |
| Endring 02.10 (`dagens_endring`) | 0,0126 | 0,012628 | Ja |
| Standardavvik (`standardavvik`) | 0,0116 | 0,011637 | Ja |
| Volum mot medianen (`volumforhold`) | 0,9598 | 0,959832 | Ja |
| Trend | -1 | -1 | Ja |
| Bevegelse | 1 | 1 | Ja |
| Interesse | 0 | 0 | Ja |
| Styrke | 2 | 2 | Ja |
| Retning | Blandet | Blandet | Ja |

Et tall stemmer når appens verdi, avrundet til fire desimaler, er lik regnearkets.
**Alt stemmer.** Dagens endring var 1,09 ganger standardavviket, regnet fra de
lagrede verdiene. En håndregning av en dag der interesse slår ut, gjenstår.
*Lagt til 2026-10-13:* den er gjort 13.10, for TEL 08.10, i delen under.

### Kontrollregningen av de tre sjekkene, TEL 2026-10-08 *(lagt til 2026-10-13)*

TEL og børsdagen 2026-10-08, regnet av gruppen i et regneark fra
`data/raa/kurser-raa-2026-10-08.json`, med 51 rader fra 30.07 til 08.10. Appens
tall er vurderingen som ble lagret 08.10, lest med `SqliteVurderingslager.les`
fra `data/db/ose.db`, skrivebeskyttet og uten å regne noe på nytt (AD-7).
Regnearket ligger bare lokalt i `data/kontroll/` (regel 10). Bare de utledede
tallene står her, ingen kurser eller volumer (regel 16).

**Slik ble dagen valgt:** etter regelen i instruksjonen kl. 14:25 13.10, den
første aksjen og dagen med utslag på interesse. Av 105 kandidater hadde 2 utslag
på interesse. Uttrekket ble laget før regningen, og gruppen så ikke appens tall
først.

**Formlene** kom fra rådet i chatten, etter reglene i FR-701 og FR-702: snittet
av de 50 siste dagene med dagen, standardavviket for et utvalg av de 20
endringene før dagen, og medianen av volumet de 20 dagene før. Vinduene og typen
standardavvik sjekket rådet mot `signalberegning.py`. Samme dag er også
kontrollert med et skript for interesse alene, i §25.

| | Regnearket | Appen (lagret 08.10) | Stemmer |
|---|---|---|---|
| Avvik fra snittet (`trend_avvik`) | -0,0507 | -0,050666 | Ja |
| Endring 08.10 (`dagens_endring`) | -0,0094 | -0,009427 | Ja |
| Standardavvik (`standardavvik`) | 0,0136 | 0,013569 | Ja |
| Volum mot medianen (`volumforhold`) | 1,5288 | 1,528785 | Ja |
| Trend | -1 | -1 | Ja |
| Bevegelse | 0 | 0 | Ja |
| Interesse | -1 | -1 | Ja |
| Styrke | 2 | 2 | Ja |
| Retning | Negativ | Negativ | Ja |

Et tall stemmer når appens verdi, avrundet til fire desimaler, er lik regnearkets.
**Alt stemmer.** Dagens endring var 0,69 ganger standardavviket, regnet fra de
lagrede verdiene, så bevegelse slo ikke ut, mens volumet var over 1,5 ganger
medianen på en dag kursen falt, så interesse ga -1.

---

## 7. Målinger 2026-09-21

Seksjonen ligger etter §6 og ikke foran den, for at §1–§6 skal beholde numrene
sine — de er kryssreferert fra `prd.md` og fra gjennomgangene.

### 7.1 Kvotekontroll før nyhetstesten

**Dato:** 2026-09-21, kl. 17:36 lokal tid (15:36 UTC). **Kostnad: 0 kall.**

**Metode.** `GET https://eodhd.com/api/user?api_token=…&fmt=json`. Endepunktet
koster ingenting; EODHDs `/financial-apis/api-limits/` sier om det at «it does
not cost an API call — you can poll it safely from your own monitoring».

**Svar, nøkkelfeltene:**

| Felt | Verdi |
|---|---|
| `apiRequests` | 15 |
| `apiRequestsDate` | 2026-09-20 |
| `dailyRateLimit` | 20 |
| `extraLimit` | 485 |

**Tolkning.** De 15 kallene gjelder 2026-09-20 — det er volumsjekken i §1.
`apiRequestsDate` står på gårsdagen fordi teller og dato henger igjen til første
kall etter nullstillingen. EODHDs brukerdokumentasjon, hentet 2026-09-21:

> Please note, that the number of API requests resets at midnight GMT, but you
> will see the limit for the previous day until an API request is made after
> the reset.

Klokka var 15:36 UTC den 21., altså godt etter nullstillingen midnatt GMT.

**Brukt i dag: 0 av 20. Igjen: 20.** Grensen på ti er ikke i nærheten, og
nyhetstesten i 7.2 kunne kjøres.

`extraLimit: 485` er en egen bonuskvote ved siden av dagsgrensen. Feltet er
observert, ikke testet — vi vet ikke om det er den kvoten
relevanseksperimentet er tenkt å bruke, og det er ikke kontrollert mot
dokumentasjonen.

*Besvart 2026-09-23, §11:* kall nummer 21 lyktes og trakk fra `extraLimit`
(485 → 484). Bonuskvoten brukes automatisk når dagskvoten er tom.

### 7.2 Nyhetstesten mot en `.OL`-ticker

**Dato:** 2026-09-21, kl. 17:38 lokal tid (15:38 UTC). **Kostnad: 5 kall** —
se avsnittet om kalltallet under.

**Formål.** Avgjøre om EODHDs `/api/news` svarer for norske tickere på
gratisnivå i det hele tatt. Hypotesen fra 20.09 var at det ikke gjør det:
`/api/calendar` svarte HTTP 403 med «Only EOD data allowed for free users», og
prissiden sier at alle datatyper er tilgjengelige bare for seks demo-tickere.

**Metode.** Én forespørsel, én ticker:

```
GET https://eodhd.com/api/news?s=DNB.OL&limit=10&api_token=…&fmt=json
```

DNB fordi det er selskapet medietesten 17.09 brukte (§0). Ingen kall etterpå
utenom gratiskontroller mot `/api/user`.

**Rådata.** `data/nyhetstest-raa-2026-09-21.json` — 33 738 byte, tidsstemplet
øyeblikksbilde. Fila finnes bare lokalt og er ikke sporet i git, jf. skillet i
`docs/kilder-og-rettigheter.md`.

#### Utfall: endepunktet svarer

**HTTP 200, ti artikler.** Hypotesen er avkreftet. Gratisnivået gir `/api/news`
for `.OL`-tickere, og 403-svaret på `/api/calendar` kan ikke generaliseres til
de andre endepunktene.

| Forhold | Målt |
|---|---|
| HTTP-status | 200 |
| Artikler returnert | 10 av `limit=10` |
| Datospenn | 2026-06-07 til 2026-09-11 |
| Felter per artikkel | `date`, `title`, `content`, `link`, `symbols`, `tags`, `sentiment` |
| Artikler med `content` | 10 av 10 |
| Artikler med `tags` | 9 av 10 |
| Språkfelt | Finnes ikke |

To ting å merke seg ved siden av hovedspørsmålet. Nyeste artikkel er
2026-09-11, ti dager gammel på målingsdagen — ti treff strekker seg over tre
måneder for DNB. Og `sentiment` følger med som ferdig beregnet objekt
(`polarity`, `neg`, `neu`, `pos`), uten at noe krav ber om det.

#### Kalltallet: 5, ikke 10

`/api/user` viste 0 kall brukt før forespørselen (7.1) og `apiRequests: 5`
umiddelbart etter, kontrollert to ganger med 37 sekunders mellomrom. **Én
forespørsel med én ticker koster 5 kall.**

`docs/kilder-og-rettigheter.md` har siden 20.09 sagt 10, lest ut av denne
setningen i EODHDs dokumentasjon:

> Each request consumes 5 API calls and 5 API calls per ticker. E.g: 10 API
> calls for one request with two tickers

Eksempelet i setningen sier 10 kall for **to** tickere. Lest som «5 for
forespørselen pluss 5 per ticker» skulle to tickere kostet 15, ikke 10. Den
lesningen som passer både eksempelet og målingen, er 5 per ticker, med
forespørselen selv som gulvet. Målingen avgjør spørsmålet for én ticker; for
flere er 5 per ticker fortsatt utledet av eksempelet, ikke målt.

**Konsekvens for relevanseksperimentet:** anslaget på ~80 kall for åtte
selskaper bygger på det doble kalltallet. Med 5 per ticker blir det ~40.

**[UTLEDET] Tallet ~40 er ikke målt.** Det som er målt, er én forespørsel med
én ticker: 5 kall. At åtte tickere koster 5 hver, følger av EODHDs eget
eksempel — «10 API calls for one request with two tickers» — og ikke av noe vi
har kjørt. Samme merking som anslagene per kategori etter deduplisering i §4,
der dublettandelen er målt samlet og ikke per kategori.

**Verifiseringen koster 5 kall** og kan tas sammen med innsamlingen til
relevanseksperimentet: kontroller `apiRequests` før og etter den første
forespørselen med to tickere. Er differansen 10, holder utledningen. Er den 15,
er den opprinnelige lesningen riktig likevel, og budsjettet må dobles.

Tallet er ikke rettet i `prd.md` eller `begrunnelser.md` her, nettopp fordi det
er utledet. Ført som eget punkt i `docs/kilder-og-rettigheter.md`.

*Lagt til 2026-09-25:* målt ved innsamlingen til relevanseksperimentet
(`relevanseksperiment.md` §6). Åtte forespørsler mot `/api/news`, én ticker
hver, kostet **5 kall hver, 40 til sammen**. `limit=20` (DNB) kostet ikke mer
enn `limit=10`. Tallet ~40 over er dermed målt for åtte forespørsler med én
ticker hver. En forespørsel med **flere tickere samtidig er fortsatt ikke
målt**: kontrollen med to tickere ble byttet ut før innsamlingen (`bb54553`),
fordi hvert selskap hentes for seg.

#### Sidefunn: relevansen i de ti treffene

Dette var ikke formålet med testen, og koster ingen ekstra kall å notere. §0
sier at medietesten 17.09 mangler nøyaktig hvor mange av de ti som var
feiltreff. De ti treffene fra i dag, vurdert på tittel og innledning:

| Vurdering | Antall | Artikler |
|---|---:|---|
| Handler om DNB | 3 | Q2-resultatpresentasjon, to analysenotater om verdsettelsen |
| DNB er part i hendelsen, men saken er en annens | 2 | OTP Bank kjøper Luminor av blant andre DNB; Infosys-kontrakt der DNB er kunde |
| Nevner DNB uten å handle om selskapet | 5 | Europeiske aksjer generelt (24 symboler), SalMars tilbakekjøp, to saker om Cadeler, Infosys' AI-kontrakter |

Mønsteret fra 17.09 gjenfinnes: Infosys og «europeiske aksjer generelt» dukker
opp begge ganger. **Dette er ikke en gjentakelse av medietesten.** Én leser har
vurdert ti titler med innledning, ikke blindt og ikke mot et forhåndsdefinert
kriterium, og det er ingen motprøve med Frontline. Mangelen §0 beskriver står
derfor fortsatt åpen. Det dette gir, er et tidsstemplet råmateriale som en
ordentlig kjøring kan bygge på.

#### Kvotestatus etter testen

5 av 20 brukt, **15 igjen**. Signaltesten koster 15 og kunne i prinsippet
kjørts i dag på restkvoten, siden nyhetstesten ble halvparten så dyr som
budsjettert. Den er ikke kjørt — den står til 22.09 etter avtale, og å bruke
hele resten av dagskvoten ville fjernet muligheten til å kontrollere noe som
helst mer i dag.

### 7.3 Har NewsWeb et språkfelt?

**Dato:** 2026-09-21. **Kostnad: 0 EODHD-kall** — NewsWeb koster ingen kvote.

**Metode.** Ett døgn hentet og alle feltnavn i svaret listet opp:

```
GET https://api3.oslo.oslobors.no/v1/newsreader/list?category=&issuer=&fromDate=2026-09-18&toDate=2026-09-18
```

HTTP 200, 86 meldinger, `overflow: false`. **Rådata:**
`data/newsweb-felter-raa-2026-09-21.json` — bare lokalt, ikke sporet i git.

#### Svaret: nei

Meldingsobjektet har 20 felter, og ingen av dem er et språkfelt:

| | Felter |
|---|---|
| Identitet | `id`, `messageId`, `newsId`, `clientAnnouncementId` |
| Utsteder | `issuerId`, `issuerSign`, `issuerName` |
| Instrument | `instrId`, `instrumentName`, `instrumentFullName`, `markets` |
| Innhold | `title`, `category`, `numbAttachments` |
| Korreksjon | `correctionForMessageId`, `correctedByMessageId` |
| Øvrig | `publishedTime`, `test`, `infoRequired`, `oamMandatory` |

Ingen feltnavn inneholder *lang*, *locale*, *culture* eller *språk*. Antakelsen
i `src/meldinger.py` — at NewsWeb kanskje bærer en språkkode — er dermed
avkreftet. FR-501 må bygge på kjennetegn, ikke på et felt.

#### Fire sidefunn

**1. `category` er tospråklig, men det er kategorinavnet, ikke meldingen.**
Feltet er en liste med ett objekt: `{id, category_no, category_en}`. Alle 86
meldingene har nøyaktig én kategori. Begge språkversjonene av samme melding får
samme kategoriobjekt, så feltet skiller dem ikke — men `category_no` er en
stabil nøkkel å slå opp bøttene i FR-502 på, i stedet for en fritekststreng.

**2. Ingen felles nøkkel binder en språkdublett sammen.** `id`, `messageId`,
`newsId` og `clientAnnouncementId` er alle unike — 86 av 86. Equinor-paret
denne dagen har `newsId` 635211 og 635212: naboer, men ikke like. Det finnes
altså ikke noe eksakt ID-par som kunne erstattet kjennetegnet i FR-501.

**3. Kjennetegnet i FR-501 traff 8 av 11 riktig denne dagen.** Utsteder +
kategori + publiseringsminutt slår sammen 11 grupper. Åtte er ekte
språkdubletter. Tre er det ikke:

| Utsteder | Hva som skjedde | Følge |
|---|---|---|
| NOKO | To ulike rentefastsettelser, begge norske, 11:39:37 og 11:39:50 | Harmløs — `RENTEREGULERING` filtreres bort uansett |
| PARB | Samme mønster, 11:38:45 og 11:38:48 | Harmløs, samme grunn |
| GOD | en innkalling til ekstraordinær generalforsamling og en melding om et foreslått ekstra kontantutbytte — to *forskjellige* meldinger, begge engelske, samme minutt og kategori | **Reelt tap.** Kategorien slipper gjennom filteret, så den ene meldingen ville forsvunnet |

Ingen av de tre gjelder de 15 selskapene i universet. Equinor-paret samme dag er
en ekte dublett og håndteres riktig. Én dag er ikke grunnlag for en rate.

**4. `gjett_spraak` tar feil på Euronext-meldingene.** Funksjonen i
`src/meldinger.py` lar æ, ø og å avgjøre alene. Fire engelske titler denne dagen
begynner med «Euronext Oslo Børs – …» og blir derfor klassifisert som norske.
For FROKO, STBYG og NANKO betyr det at den engelske versjonen beholdes der
regelen sier den norske skal vinne. Feilen ligger i heuristikken, ikke i
kjennetegnet.

*Rettet 2026-09-21:* her sto det først at feilen «ikke ville blitt oppdaget av
en test på våre 15 selskaper — de sender ikke meldinger som bærer børsens eget
navn i tittelen». **Den påstanden var for trang.** Mekanismen er ikke bundet til
børsens navn, men til at ett eneste norsk tegn hvor som helst i tittelen
avgjør — og **`VAR` er Vår Energi ASA**. Enhver engelsk melding fra det selskapet
bærer «å» i sitt eget firmanavn og blir lest som norsk.

Kontrollert på funksjonen med konstruerte titler, siden det ene døgnet vi har
hentet ikke inneholder meldinger fra Vår Energi:

| Konstruert tittel | `gjett_spraak` gir |
|---|---|
| `Vår Energi ASA: Third quarter 2026 results` | **norsk** — feil |
| `Vår Energi ASA - Update on drilling programme` | **norsk** — feil |
| `Equinor ASA: Share buy-back programme third tranche` | uavklart |

*Rettet 2026-09-27:* den andre tittelen var bygget av en ekte meldingstittel
fra NewsWeb, ordrett, med et annet selskapsnavn foran. Den engelske delen er
byttet med en konstruert tekst, og `gjett_spraak` gir fortsatt norsk
(regel 16).

At Vår Energi faktisk skriver firmanavnet i titlene sine er utledet av mønsteret
hos de andre — Equinors meldinger 18.09 begynner alle med «Equinor ASA: …» —
ikke målt på selskapets egne meldinger.

**Begrensningen er kjent, ikke lukket.** En retting som ser bort fra børsens navn
fjerner de fire tilfellene fra 18.09, men ikke svakheten: én tegnklasse avgjør
fortsatt alene, og eksempelet over ligger i vårt eget univers. Skal svakheten
fjernes, må regelen bygges om — ikke lappes på.

### Hva dette betyr for FR-501

Funnene over peker samme vei, og formuleres derfor som ett prinsipp, ikke som et
unntak for GOD-tilfellet:

> **Kjennetegnet slår sammen bare når det finnes positivt grunnlag for at det er
> samme melding. Ved tvil beholdes begge.**

Begrunnelsen er at de to feilene ikke koster det samme:

| Feil | Hva brukeren ser | Kostnad |
|---|---|---|
| En dublett slipper gjennom | Samme melding to ganger, på hvert sitt språk | Kosmetikk. Brukeren ser det og forstår det |
| En ekte melding slås sammen bort | Ingenting | **Tap av data.** Brukeren vet ikke at noe mangler, og kan ikke oppdage det |

Asymmetrien avgjør hvilken vei tvilen skal falle. Det henger sammen med
kriteriet i briefen om at **systemet ikke skal tvinge fram et resultat**: en
regel som slår sammen på svakt grunnlag, produserer en ren liste ved å skjule at
grunnlaget var svakt.

Prinsippet er ikke skrevet inn i kravteksten. Vurderingen står i memloggen.

### 7.4 Signaltesten mot 199 handelsdager

**Dato:** 2026-09-21. **Kostnad: 15 kall** — hele restkvoten for døgnet.

**Formål.** Låse de tre parametrene som siden 20.09 har stått merket
`[FORELØPIG]` i `src/signalberegning.py` og i FR-701/FR-702: terskel,
volumfaktor og nøytralsonebredde. Målingen i §5 var gjort mot 15 handelsdager,
fordi MA50 spiste 50 av de 65 vi da hadde hentet.

**Metode.** Ett `/api/eod`-kall per symbol, 15 totalt, med
`from=2025-09-22&to=2026-09-18` — så nær ett års historikk som gratisnivået
tillater. 249 handelsdager per symbol, identisk datoserie for alle 15
(kontrollert). MA50 spiser de første 50, så **199 dager gir gyldig signal:
2025-12-01 til 2026-09-18.**

Modellen er `src/signalberegning.py` kjørt uendret. Alle beregninger på
`adjusted_close`. Hver kombinasjon er regnet på nytt over alle 199 × 15 =
2 985 aksjedager.

**Rådata.** `data/signaltest-raa-2026-09-21.json` — tidsstemplet øyeblikksbilde,
bare lokalt, ikke sporet i git.

#### Terskel mot volumfaktor

| Volumfaktor | Terskel ≥2: snitt / mest / minst | Terskel ≥3: snitt / mest / minst | Dager uten noen på ≥3 | Dager uten noen på ≥2 |
|---|---|---|---|---|
| 1,25× | 5,6 / 15 / 0 | 1,7 / 9 / 0 | 56 av 199 (28 %) | 1 av 199 (0,5 %) |
| **1,5× (valgt)** | **4,6 / 13 / 0** | 1,1 / 7 / 0 | 87 av 199 (44 %) | **5 av 199 (2,5 %)** |
| 2,0× | 4,0 / 12 / 0 | 0,5 / 5 / 0 | 143 av 199 (72 %) | 7 av 199 (3,5 %) |

#### Nøytralsonens bredde

Andel av alle 2 985 aksjedager:

| Sone | Styrke 0 | Styrke 1 | Styrke 2 | Styrke 3 | Positiv | Negativ | Blandet | Ingen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Uten sone | 0,0 % | 63,9 % | 27,3 % | 8,8 % | 56,8 % | 30,5 % | 12,7 % | 0,0 % |
| ±1 % | 5,6 % | 60,5 % | 25,8 % | 8,1 % | 54,7 % | 28,6 % | 11,1 % | 5,6 % |
| **±2 % (valgt)** | **12,7 %** | 56,3 % | 23,9 % | 7,0 % | 52,4 % | 25,8 % | 9,1 % | 12,7 % |
| ±3 % | 19,1 % | 52,7 % | 22,0 % | 6,2 % | 49,4 % | 24,0 % | 7,5 % | 19,1 % |
| ±4 % | 25,7 % | 49,0 % | 19,7 % | 5,6 % | 46,0 % | 22,2 % | 6,0 % | 25,7 % |

Uten nøytralsone er styrke 0 fortsatt umulig — 0,0 % over 2 985 aksjedager, ikke
bare over 225. FR-702 er dermed bekreftet mot et vindu som er tretten ganger
større.

#### Hva som endret seg fra det korte vinduet

| Forhold | 15 dager (§5) | 199 dager | Vurdering |
|---|---|---|---|
| Terskel ≥2, snitt ved 1,5× | 5,4 | 4,6 | Samme størrelsesorden |
| Terskel ≥3, snitt ved 1,5× | 1,6 | 1,1 | Samme størrelsesorden |
| Dager uten noen på ≥3 (1,5×) | 7 av 15 (47 %) | 87 av 199 (44 %) | **Bekreftet.** Terskel 3 er tom annenhver dag |
| Styrke 0 ved ±2 % | 11,1 % | 12,7 % | Bekreftet |
| Retning positiv | 65,3 % | 52,4 % | **Vesentlig lavere.** Se under |
| Dager med ≥10 av 15 over terskel 2 | 2 av 15 (13 %) | 14 av 199 (7,0 %) | Lavere, og fortsatt lavt |

#### Skjevfordelingen er mindre enn det korte vinduet viste

Åpent punkt 10 sa at 68 % positiv retning skulle vurderes mot året, ikke mot
femten dager. Det er nå gjort.

Målt over 199 dager er **60,0 % av aksjedagene med utslag positive**, mot 29,5 %
negative og 10,5 % blandede. Det korte vinduet fra august–september 2026 lå
altså i en oppgangsperiode og overdrev skjevheten.

Årsaken som ble antatt 20.09 holder likevel — trend er en vedvarende tilstand
mens de to andre er hendelser:

| Sjekk | +1 | 0 | −1 |
|---|---:|---:|---:|
| Trend | 55,3 % | 19,7 % | 25,0 % |
| Bevegelse | 16,7 % | 69,9 % | 13,4 % |
| Interesse | 8,0 % | 85,1 % | 6,9 % |

Trend gir utslag fire av fem dager; de to andre gir utslag sjelden. Retningen
blir derfor i hovedsak trendens fortegn, og aksjene lå over MA50 oftere enn under
i denne perioden. En skjevhet på 60/30 over ti måneder er en egenskap ved
markedet i perioden, ikke ved modellen.

#### Samvariasjon

14 av 199 dager (7,0 %) hadde ti eller flere av de femten over terskel 2. På de
dagene er retningen sjelden entydig: 2026-03-04 hadde elleve aksjer over terskel,
men åtte av dem blandet. Den klareste fellesdagen er **2026-09-18 med 13 av 15,
sju av dem negative** — samme dag som pekte seg ut i det korte vinduet.

Fordelingen er ensidig mot få: 113 av 199 dager har fire eller færre aksjer over
terskel. Frykten for at signalet mest måler «markedet beveget seg» er dermed
ikke bekreftet i et vindu som er langt nok til å svare på spørsmålet.

#### Konklusjon: parametrene holder

Alle tre foreløpige verdiene overlever det brede vinduet, og de låses derfor
uendret:

| Parameter | Verdi | Belegg fra denne målingen |
|---|---|---|
| **Terskel** | **2** | Gir 4,6 av 15 aksjer per dag i snitt, og bare 5 av 199 dager helt uten utslag. Terskel 3 ville gitt 1,1 i snitt og 87 tomme dager |
| **Volumfaktor** | **1,5×** | 1,25× gjør signalet nesten alltid utløst (1 tom dag av 199); 2,0× tømmer terskel 3 på 72 % av dagene. 1,5× ligger mellom |
| **Nøytralsone** | **±2 %** | Gir styrke 0 på 12,7 % av aksjedagene. ±1 % gir bare 5,6 %, ±4 % spiser 6 prosentpoeng av styrke 2 og 3 til sammen |

**De to bekymringene fra §5 er avklart hver sin vei.** Risikoen for en tom
demonstrasjon gjaldt terskel 3, ikke terskel 2 — på terskel 2 er bare 2,5 % av
dagene tomme, og de fem tomme dagene er nettopp de stille dagene briefens
kriterium om robusthet ber om at systemet skal kunne vise. Skjevfordelingen er
reell, men mindre enn fryktet, og forklares av at trend er en tilstand og ikke
en hendelse.

**Dette er en måling, ikke en optimalisering.** Vi har ikke søkt etter
parameterne som gir penest fordeling; vi har kontrollert om de valgte holder
mot et vindu som er langt nok. Det gjør de. En søking ville dessuten hatt et
annet problem: vi har ingen fasit å optimere mot, og modellen skal beskrive hva
som skjedde, ikke forutsi hva som skjer.

---

## 8. Målinger 2026-09-22

### 8.1 Første kjøring av `fetch_prices.py`, med kvotekontroll rundt

**Dato:** 2026-09-22, kl. 10:32–10:34 lokal tid (08:32–08:34 UTC).
**Kostnad: 16 kall** — 15 for universet, pluss ett diagnosekall som ikke burde
vært brukt. Se under.

**Formål.** Kjøre den rettede `fetch_prices.py` for første gang, og måle om
bonuskvoten `extraLimit` tappes automatisk når dagskvoten brukes.

**Metode.** `/api/user` lest før og etter kjøringen. Endepunktet er gratis, og
det er nå målt og ikke bare dokumentert: fire lesninger på rad flyttet ikke
`apiRequests` med ett eneste hakk.

**Lesningen før kjøringen:**

| Felt | Verdi |
|---|---|
| `apiRequests` | 20 |
| `apiRequestsDate` | 2026-09-21 |
| `dailyRateLimit` | 20 |
| `extraLimit` | 485 |

Telleren sto på 20 av 20 klokka 08:32 UTC, altså over åtte timer etter
nullstillingen midnatt GMT. Det er den late nullstillingen §7.1 allerede har
dokumentert med sitat: telleren henger igjen til første kall etter midnatt.

**Diagnosekallet — et kall som ikke burde vært brukt.** Lesningen ble likevel
behandlet som et mulig brudd på premisset om 20 ledige kall, og ett kall mot
`/api/eod/EQNR.OL` ble brukt for å avgjøre saken. Telleren gikk til
`apiRequests: 1`, `apiRequestsDate: 2026-09-22`, og `extraLimit` sto urørt.
Svaret var riktig, men det sto i §7.1 fra før. Kallet var overflødig, og er ført
opp her fordi kvoten er liten nok til at et bortkastet kall skal være synlig.

**Kjøringen.** `uv run python src/fetch_prices.py`, intervall 2025-09-23 til
2026-09-22.

| Forhold | Resultat |
|---|---|
| Symboler hentet | 15 av 15 |
| Feil | ingen |
| Handelsdager per symbol | 249, likt for alle 15 |
| Siste handelsdag i serien | 2026-09-21 (mandag) |
| Fil | `data/kurser-raa-2026-09-22.json` |
| `hentet` | `2026-09-22T08:33:34.919997+00:00` |

249 dager er samme tall som signaltesten fikk 21.09 på et vindu forskjøvet én
dag, slik §7.4 forutsatte.

**Siste handelsdag er i går, ikke i dag.** Kjøringen skjedde 10:33 lokal tid,
mens Oslo Børs fortsatt var åpen, så tirsdagens sluttkurs fantes ikke ennå.
Vinduet er dermed flyttet én *handelsdag* i forhold til gårsdagens
øyeblikksbilde, som endte fredag 2026-09-18. Dette er publiseringstiden i §2
sett i praksis, og bekrefter at FR-402 må kontrollere mot forventet børsdag og
ikke mot dagens dato.

**Lesningen etter kjøringen:**

| Felt | Verdi |
|---|---|
| `apiRequests` | 16 |
| `apiRequestsDate` | 2026-09-22 |
| `dailyRateLimit` | 20 |
| `extraLimit` | 485 |

**Tolkning — og hva målingen ikke svarer på.** 16 = 1 diagnosekall + 15 for
universet. `extraLimit` er uendret på 485.

Spørsmålet var om bonuskvoten tappes automatisk når dagskvoten brukes. **Det er
ikke besvart.** Vi brukte 16 av 20, så dagskvoten ble aldri oppbrukt. Det
målingen viser, er det svakere utsagnet: bonuskvoten tappes ikke så lenge det er
dagskvote igjen. Hva som skjer ved kall nummer 21 — om det gir HTTP 402, om det
trekkes fra `extraLimit`, eller om `extraLimit` må aktiveres først — er fortsatt
åpent, og er det samme forbeholdet §7.1 tok da feltet ble «observert, ikke
testet».

*Besvart 2026-09-23, §11:* HTTP 200, og `extraLimit` sank fra 485 til 484.
Ingen aktivering trengs.

Å svare krever fire kall til i dag, og de kallene tar vi ikke uten at det er
bestemt hva svaret skal brukes til.

**Brukt i dag: 16 av 20. Igjen: 4.**

---

## 9. De to `[FORELØPIG]`-vinduene, målt

**Dato:** 2026-09-22. **Kostnad: 0 kall** — alt er regnet mot
`data/kurser-raa-2026-09-22.json`, øyeblikksbildet fra §8.1.

`VOLATILITET_VINDU` og `VOLUM_VINDU` var de to eneste signalparametrene uten
måling bak seg. §7.4 låste terskel, volumfaktor og nøytralsone mot 199
handelsdager, men testen dekket tre parametre og ikke fem. Vinduene sto merket
`[FORELØPIG]` i `signalberegning.py` og i `prd.md` §4.7, og de utgjorde punkt 4
i utgangsbetingelsen for PRD-ens `draft`-status.

**Spørsmålet var ikke om 20 virker, men om 20 er et valg eller en tilfeldighet.**

### Metode

Like mange aksjedager som §7.4, men ikke de samme: **2 985 aksjedager** — 15
symboler × 199 handelsdager, 2025-12-02 til 2026-09-21. §7.4 regnet på
øyeblikksbildet dagen før, 2025-12-01 til 2026-09-18, så vinduene er forskjøvet
én handelsdag. Grensen på 199 følger av at MA50 krever 50 dager pluss dagen som
måles, altså 51 av seriens 249.

Hvert vindu ble kjørt over spennet 5–65 dager. To mål ble tatt, og det andre
kom til fordi det første ikke kunne svare:

| Mål | Hva det viser |
|---|---|
| **Utslagsrate** | Hvor ofte sjekken gir noe annet enn 0. Samme metrikk §7.4 brukte på trend/bevegelse/interesse |
| **Nabostabilitet** | Hvor mange aksjedager som skifter verdi mellom vindu *w* og *w−5*. Flat kurve betyr at tallet ikke bærer vekt; bratt kurve betyr at det gjør det |

**Et mål som ble forkastet underveis, og hvorfor.** Først ble «hvor mange
aksjedager får et annet signal enn med 20» målt. Den metrikken er **0 ved 20 per
konstruksjon** — den måler avstand fra 20, ikke om 20 er spesiell. Den kunne
aldri ha svart på spørsmålet, og er byttet ut med de to over.

### Resultat

**Bevegelse (`VOLATILITET_VINDU`):**

| Vindu | Utslagsrate | Endring mot *w*−5 |
|---:|---:|---:|
| 5 | 37,0 % | — |
| 10 | 32,1 % | 11,2 % |
| 15 | 30,8 % | 6,7 % |
| **20** | **30,2 %** | **4,7 %** |
| 25 | 29,7 % | 3,5 % |
| 30 | 29,0 % | 2,9 % |
| 40 | 28,4 % | 2,1 % |
| 50 | 27,7 % | 1,3 % |
| 65 | 27,3 % | 1,2 % |

**Interesse (`VOLUM_VINDU`):**

| Vindu | Utslagsrate | Endring mot *w*−5 |
|---:|---:|---:|
| 5 | 14,1 % | — |
| 10 | 14,2 % | 5,5 % |
| 15 | 14,4 % | 3,5 % |
| **20** | **14,8 %** | **3,1 %** |
| 25 | 15,3 % | 2,0 % |
| 30 | 15,6 % | 1,9 % |
| 40 | 17,0 % | 1,6 % |
| 50 | 17,2 % | 1,2 % |
| 60 | **17,5 %** | 0,7 % |
| 65 | 17,4 % | 1,2 % |

**Aksjedager som faller ut: null**, for hvert vindu til og med 49. Grunnen er at
`_nodvendige_dager` tar det lengste vinduet, og MA50 krever allerede 50 dager.
Først ved vindu 50 begynner vinduet å koste dekning: 15 aksjedager ved 50, og
165 ved 60. **Et lengre vindu er gratis helt til det passerer MA50.**

### Tre funn

**1. Utslagsraten går i motsatt retning i de to — men ingen av dem er
monoton.** Bevegelse faller (37,0 → 27,3 %). Interesse stiger til vindu 60
(14,1 → 17,5 %), og ligger 0,1 prosentpoeng lavere ved 65 (17,4 %). Et langt
vindu gjør volatilitetsterskelen høyere og medianvolumet lavere. **Det finnes
derfor ingen vindulengde som er best for begge**, og det er et argument for å
holde dem like på en nøytral verdi framfor å stille hver for seg.

**De 0,1 prosentpoengene er ikke et skille målingen kan bære.** Det er 3
aksjedager: 521 mot 518 av 2 985. Regnet for hvert vindu fra 5 til 65, ikke
bare radene i tabellen, går ingen av kurvene jevnt. Over vindu 15 går interesse
opptil 5 aksjedager *ned* mellom to nabovinduer, og bevegelse opptil 8
aksjedager *opp*. Et steg på 3 ligger innenfor den svingningen. Høyeste
interesse i hele spennet er dessuten vindu 61 (522), ikke 60. Det som er
reelt, er retningen over hele spennet: interesse +3,3 og bevegelse −9,7
prosentpoeng. Retningen på ett enkelt steg er ikke reell.

*Rettet 2026-09-23.* Funnet sa «monoton i begge». Det holdt for radene tabellen
viste, men ikke for tallene bak dem. Hvert vindu 5–65 er regnet på nytt fra
`kurser-raa-2026-09-22.json` med `interesse()` og `bevegelse()` fra
`signalberegning.py`, over de siste 199 dagene per symbol og uten dekningskrav.
Metoden gjenskaper alle ti
interesseverdiene i tabellen. For bevegelse er fire av ni kontrollert (5, 20,
50, 65), og alle fire stemmer.

**2. Knekkpunktet ligger på stabiliteten, ikke på 20.** Nabostabiliteten faller
bratt under 15 og flater ut fra rundt 25. Under 15 bærer tallet reell vekt;
over 25 gjør det nesten ingenting.

**3. 20 ligger på skulderen.** Like over det ustabile området og like under
platået. Målingen peker ikke ut 20 som noe optimum — **alt mellom 15 og 30
oppfører seg tilnærmet likt**.

### Konklusjon: 20 låses, og begrunnelsen er målt

Begge vinduene låses på **20**, og `[FORELØPIG]` fjernes.

Begrunnelsen er ikke at 20 er best, for det viser målingen ikke. Den er at **20
ligger i et område der modellen ikke er følsom for valget** — nabostabiliteten
er 3–5 % ved 20 og faller videre — samtidig som den ligger klar av det ustabile
området under 15, der valget ville båret vekt det ikke kan forsvare. Et tall
plukket under 15 måtte vært begrunnet; et tall i platået kunne vært hva som
helst.

At vinduet er gratis i dekning opp til 49 er verdt å merke, men det er ikke et
argument for å øke: utslagsratene beveger seg i hver sin retning, så et lengre
vindu kjøper stabilitet i bevegelse på bekostning av at interesse slår ut
oftere.

**Dette er en måling, ikke en optimalisering** — samme forbehold som §7.4. Vi
har ikke søkt etter vinduene som gir penest fordeling; vi har kontrollert om det
arvede tallet ligger et sted der det kan forsvares. Det gjør det, og nå står det
et sted som viser hvorfor.

**Med dette er alle fem signalparametrene målt.** §7.4 låste terskel,
volumfaktor og nøytralsone; denne paragrafen låser de to vinduene.

---

## 10. Kan EODHDs nyhetsendepunkt bære KI-laget?

**Dato:** 2026-09-22. **Kostnad: 0 kall** — alt er lest av
`data/nyhetstest-raa-2026-09-21.json`, øyeblikksbildet fra §7.2, og av vår egen
korrespondanse.

**Formål.** Avgjøre om `/api/news` kan erstatte NewsWeb som driftskilde for
KI-laget hvis Euronext svarer nei 28.09 (åpent punkt 1). Spørsmålet ble stilt i
to trinn, der trinn 1 — rettighetene — ikke skulle koste kall.

### Rettighetene

**Godkjenningen dekker nyhetsendepunktet eksplisitt.** Spørsmålet som ble
besvart «ja, med fire betingelser» navnga `/api/news`, og svaret gjentar det:

> Yes, we approve the limited use you described: **sending headlines and article
> text obtained through our News API** to a third-party language model solely to
> classify company relevance for your private, non-commercial course project.

*Til sammenligning* gjaldt «Yes, we confirm both» fra samme kveld de **to andre**
spørsmålene — «displaying» i undervisning og sammendragsstatistikk i et
offentlig repo. Ikke nyhetene.

**Men EODHD eier ikke innholdet.** Alle ti artiklene i øyeblikksbildet peker til
`finance.yahoo.com`, og `content` er syndikert utdrag — den første ender på
«Continue Reading» etter 394 tegn. EODHD er et mellomledd.

Det er strukturelt samme forhold som hos Euronext: en leverandør gir tillatelse
over innhold den distribuerer, ikke eier. Prosjektet har presedensen fra før —
E24-klausulen i `docs/kilder-og-rettigheter.md` forbyr uttrykkelig å bruke
«article headlines, summaries, links, full-text, images, metadata or other
elements» som input til språkmodeller, og den kilden ble forkastet av nettopp
den grunnen.

Det som taler den andre veien: EODHD visste hva API-et returnerer da de
godkjente «article text obtained through our News API». Men svaret er fra EOD
Support Team, og `kilder-og-rettigheter.md` fører det selv som «belegg for hva
leverandøren aksepterer, ikke en tolkning av vilkårene som binder dem».

### Kvoten

Målingen i §7.2: **én forespørsel med én ticker koster 5 kall.** Daglig drift
for universet blir 15 × 5 = **75 kall per dag**, mot en dagskvote på 20.
Bonuskvoten på 485 ville holdt i seks dager.

Som *driftskilde* er det derfor utelukket uavhengig av rettighetsspørsmålet.

### Hva kilden faktisk inneholder

Målt på de ti DNB-artiklene:

| Forhold | Målt |
|---|---|
| Språk | **Engelsk, 10 av 10.** Ingen norske saker |
| Tekstens form | Utdrag, ikke hel artikkel. 394–4 719 tegn; den korteste ender på «Continue Reading» |
| Utgiverfelt | **Finnes ikke.** Feltene er `date`, `title`, `content`, `link`, `symbols`, `tags`, `sentiment` — ingen av dem navngir utgiveren |
| Kategori | **Tematisk, ikke regulatorisk.** 31 unike `tags` over ti artikler, 9 av 10 har minst én. Ingen motsvarighet til NewsWebs meldepliktkategorier |
| Saker med selskapet i tittelen | **4 av 10** |
| Ytterpunktet | Én sak bærer `DNB.OL` blant **24 symboler** og nevner DNB **null ganger** i teksten |

**Dette lukker delvis hullet i §0.** Medietesten 17.09 sa «flere av dem handlet i
realiteten om Infosys, om europeiske aksjer generelt», og §0 noterer selv at
«flere av dem» ikke er et tall. Tallet for DNB er **6 av 10 uten selskapet i
tittelen**, og mønsteret §0 beskrev — Infosys, europeiske aksjer generelt —
gjenfinnes ordrett i titlene. Målingen gjelder ti artikler for ett selskap og
erstatter ikke et testsett, men den er ikke lenger uten tall.

### Konklusjon: det er et annet produkt

Spørsmålet var om FR-601..606 kan skrives om til denne kilden uten at kravene
endrer karakter. **Det kan de ikke**, og grunnen er ikke språket eller formatet:

Regelfilteret sorterer på NewsWebs **regulatoriske** kategoritaksonomi
(FR-502, tre bøtter): hvilken meldeplikt meldingen oppfyller.

EODHDs nyheter har tagger — **31 unike over ti artikler, 9 av 10 har minst én**
— men de er **tematiske**, som tagger om tilbakekjøp, resultater, oppkjøp og
verdsettelse. De sier hva saken handler om, ikke hvilken meldeplikt den
oppfyller.

Forskjellen er ikke akademisk. En tagg om tilbakekjøp skiller ikke den
ukentlige statusrapporten under «Utsteders meldeplikt ved handel i egne aksjer»
— som FR-502 filtrerer bort, 35 av 121 meldinger — fra oppstarten av et nytt
program, som er ekte nyhet. Det er nøyaktig skillet **åpent punkt 8** handler
om, og EODHDs taksonomi kan ikke uttrykke det. **FR-502s bøtter kan ikke
utledes av den**, og måtte bygges om fra grunnen.

*Rettet 2026-09-22 etter kontroll.* Paragrafen sa opprinnelig at `tags` er tom
og at reglene derfor ikke har noen jobb. Det var feil: kontrollen så på artikkel
1, som er den ene av ti uten tagger, og §7.2 i denne filen sier det riktige.
Konklusjonen står, men på et annet og bedre grunnlag — og **påstanden om at
kilden ikke *kan* brukes, var for sterk.** Et regelfilter kunne bygges på disse
taggene; det ville bare ikke vært FR-502, og kontrasten FR-604 måler ville
måttet defineres på nytt. Det som faktisk stenger kilden for drift, er
rettighetene og kvoten — og de er uavhengige av taksonomien.

Videre sier seksjonsingressen i §4.6: *«KI-laget brukes ikke til å avgjøre
hvilket selskap en melding gjelder — den jobben gjør `issuerSign` bedre og
gratis.»* EODHDs nyheter har ingen `issuerSign`, og 6 av 10 saker er ikke om
selskapet. KI-oppgaven ville dermed blitt **nettopp den oppgaven PRD-en sier den
ikke skal ha**.

Det er relevanseksperimentets oppgave, ikke driftsoppgaven. **Relevanseksperimentet
står urørt** og kjøres på plan A som planlagt — ~50 artikler, én gang, lokalt,
rundt 40 kall.

*Dette er en vurdering, ikke en beslutning.* Den er lagt under åpent punkt 1.

---

## 11. Kvoten brukt opp med vilje, og gjentatt henting samme dag

**Dato:** 2026-09-23, kl. 19:03–19:05 lokal tid (17:03–17:05 UTC).
**Kostnad: 21 kall** — 20 av dagskvoten og ett fra bonuskvoten. Kallene var avtalt
på forhånd og hadde tre spørsmål:

1. Hva `/api/user` viser etter en full henting.
2. Om to hentinger samme dag gir samme data.
3. Hva som skjer med kall nummer 21.

**Metode.** `/api/user` ble lest før og etter hvert steg. Endepunktet er gratis,
jf. §7.1. Bare kvotefeltene er ført her. Svaret inneholder også navn og e-post,
og de er ikke skrevet ned noe sted. Rådata ligger i `data/`, som er gitignorert:

| Fil | Innhold |
|---|---|
| `kurser-raa-2026-09-23.json` | Steg 1, alle 15, skrevet av `fetch_prices.py` |
| `gjentak-raa-2026-09-23.json` | Steg 2, fem symboler hentet på nytt |
| `kall21-raa-2026-09-23.json` | Steg 3, HTTP-status, rate-limit-headere og hele responsen |

Ingen kode i repoet ble endret. Steg 2 og 3 brukte skript utenfor repoet som kaller
den eksisterende `hent_ett_symbol`, eller `BASE_URL` direkte.

### Kall for kall

| Tid (UTC) | Steg | `apiRequests` | `apiRequestsDate` | `extraLimit` |
|---|---|---:|---|---:|
| 17:03:50 | Før alt | 16 | 2026-09-22 | 485 |
| 17:04:12 | Etter steg 1, 15 kall | 15 | 2026-09-23 | 485 |
| 17:04:31 | Etter steg 2, 5 kall | 20 | 2026-09-23 | 485 |
| 17:05:07 | Før kall 21 | 20 | 2026-09-23 | 485 |
| 17:05:09 | Etter kall 21 | **20** | 2026-09-23 | **484** |

**Før alt:** telleren sto på 16 med datoen 22.09, altså gårsdagens telling. Den
blir hengende til første betalte kall etter midnatt GMT (§7.1). Brukt 23.09 før
målingen: **0**.

### Steg 1 — full henting, 15 kall

`uv run python src/fetch_prices.py`, intervall 2025-09-24 til 2026-09-23. Alle
15 svarte med 249 handelsdager. **Siste dag er 2026-09-22 for alle** — kl. 19:04
lokal tid var 23.09 ikke publisert ennå, jf. publiseringstiden i §2. Telleren
gikk fra «16 i går» til 15 i dag. `extraLimit` sto urørt.

### Steg 2 — fem hentet på nytt, 5 kall

EQNR, DNB, KOG, AKRBP og NHY, med samme intervall som steg 1. **Alle fem er
identiske med steg 1**, felt for felt i alle 249 rader. Telleren gikk til 20.

**Hva dette prøver, og hva det ikke prøver.** AD-5 bygger på at EODHD regner
`adjusted_close` om bakover når det kommer et nytt utbytte. To hentinger med to
minutters mellomrom, uten noe nytt utbytte imellom, viser at hentingen gir samme
svar hver gang. De prøver ikke premisset.

**En prøve som kommer nærmere, uten kostnad:** i går (`kurser-raa-2026-09-22.json`,
hentet 22.09 kl. 10:33 lokal tid) og i dag har 248 felles datoer for hvert av de
15 symbolene. Sammenlikningen viser:

| Felt | Ulike verdier over 15 × 248 |
|---|---:|
| `close` | 0 |
| `adjusted_close` | 0 |
| `volume` | **1** |

**Ingen `adjusted_close` ble regnet om mellom 22.09 og 23.09.** AD-5-premisset
er dermed verken bekreftet eller avkreftet, fordi ingen av de 15 hadde nytt
utbytte i vinduet. Det ene avviket er MOWI 2026-09-21: `volume` ble **justert
ned 0,8 %** ved neste henting, med `close` uendret. 21.09 var den
**siste** raden i gårsdagens øyeblikksbilde. Den ble hentet mens børsen var åpen,
dagen etter. Den nyeste raden kan altså bli korrigert i etterkant. Det er en
annen grunn enn utbyttet til at serien aldri skjøtes på (AD-5): en skjøtet serie
ville beholdt det foreløpige tallet. Ett tilfelle er ikke en rate.

### Steg 3 — kall nummer 21

Ett `/api/eod`-kall for EQNR.OL etter at dagskvoten var brukt opp.

**Utfall: kallet lykkes, og `extraLimit` synker.** HTTP 200, hele serien
(249 rader, 28 701 tegn), identisk med EQNR fra steg 1. `apiRequests` står fortsatt
på 20, og `extraLimit` gikk fra 485 til 484.

Råsvaret ligger lokalt i `data/kall21-raa-2026-09-23.json` og publiseres ikke.

Svaret hadde headerne `X-RateLimit-Limit: 1200` og `X-RateLimit-Remaining: 1198`.
Det er en annen grense enn dagskvoten, og den er ikke tolket her.

### Hva dette avgjør

**Spørsmålet fra §7.1 og §8.1 er besvart: bonuskvoten tappes automatisk når
dagskvoten er brukt opp.** Den trenger ikke aktiveres, og kall 21 gir ingen
feilkode. To konsekvenser:

- **Relevanseksperimentet kan trekke fra `extraLimit`** (punkt 5, lukket
  26.09). Kalltallet er målt 25.09: 5 kall per forespørsel med én ticker, og 40
  kall for de åtte selskapene, 20 fra dagskvoten og 20 fra bonuskvoten
  (`relevanseksperiment.md` §6). *Rettet 2026-09-26:* her sto «(åpent punkt 5).
  Kalltallet per ticker (§7.2, «~40 kall») er fortsatt utledet og ikke målt.»
- **En henting for mye tar ikke stopp, den koster bonuskvote.** NFR-01 og
  FR-402-kontrollen er det som hindrer at 485 bonuskall går tapt stille. Hentes det
  to ganger om dagen, stopper det ikke ved 20. Det tærer på bonusen.
  *Rettet 2026-10-03 (kontrollen 26.09, P2):* 485 er tallet før kall 21 den 23.09. Bonuskvoten synker når den brukes: 484 etter kall 21, 464 etter innsamlingen til relevanseksperimentet 25.09 (`relevanseksperiment.md` §6) og 463 etter OSEBX-kallet 30.09 (§14).

Det målingen **ikke** avgjør: om det finnes noe tak når `extraLimit` når 0.
Det er ikke prøvd, og det skal ikke prøves.

---

## 12. Kvotemåling og kveldshenting 2026-09-24

**Dato:** 2026-09-24, kl. 21:31:44–21:31:54 norsk tid (19:31 UTC). **Kostnad:
15 kall**, avtalt på forhånd (regel 6 og 15 i `CLAUDE.md`).

**Formål.** Svare på åpent punkt 23 med en henting etter børsens stengetid, og
se om gårsdagens rader endret seg.

**Metode.** `/api/user` lest før og etter. Hentekommandoen (`fetch_prices.py`)
kjørt én gang for alle 15 symbolene. Det nye øyeblikksbildet er sammenlignet
med det fra 23.09 på de felles datoene, og lest med `SnapshotLeser` (story 1.4a).
Bare utledede tall er ført her (regel 16). Rådata ligger lokalt i
`data/kurser-raa-2026-09-24.json`.

### Kvoten

| | Før | Etter |
|---|---|---|
| `apiRequests` | 20 | 15 |
| `apiRequestsDate` | 2026-09-23 | 2026-09-24 |
| `extraLimit` | 484 | 484 |

«20» før gjaldt gårsdagen: datoen sto på 23.09, så det var brukt 0 kall i dag
(§7.1). **Kjøringen trakk nøyaktig 15 kall**, og ingenting fra bonuskvoten.

### Åpent punkt 23: er dagens rad der?

**Ja, for alle 15.** Kl. 21:31 norsk tid hadde alle 15 serier en rad for
2026-09-24, og siste dato var 24.09 for alle. Hentingen 23.09 kl. 19:04 hadde
ingen rad for 23.09 (§11). Den raden er med nå, så begge dagene kom inn i
kveldens henting.

Det dette viser, er at dagens rad fantes kl. 21:31, ikke når den kom. Tidspunktet
ligger et sted mellom 19:04 og 21:31, målt på to forskjellige dager. Om raden
for 24.09 er endelig, viser først neste henting.

*Svar 2026-10-07 (§22):* neste henting viste det, og det samme gjelder alle
kveldshentingene til og med 06.10. `close` og `adjusted_close` er endelige.
`volume` er det nesten: 6 av 90 rader hentet etter kl. 22 fikk et litt høyere
volum dagen etter, med opptil 6,9 %. Raden for 24.09 var uendret bortsett fra
volumet for AKRBP, som var 0,04 % høyere 29.09.

### Endringer mot øyeblikksbildet fra 23.09

**Null.** På de 3 720 felles aksjedagene (15 symboler × 248 datoer) er det ingen
endring i `close`, `adjusted_close` eller `volume`. Siste felles dato er 22.09,
og den raden var hentet 23.09 kl. 19:04, etter at børsen stengte.

Datoene som ikke er felles, følger av at hentevinduet flyttet seg én dag: 2025-09-24
falt ut i starten (15 rader), og 2026-09-23 og 2026-09-24 kom inn i slutten
(30 rader). Hver serie har derfor 250 rader, mot 249 i øyeblikksbildet fra 23.09.

### Lest med `SnapshotLeser`

15 symboler, 3 750 rader, ingen manglende. `sist_hentet` er hentetidspunktet i
UTC for alle 15.

---

## 13. Sjømat: fem kandidater mot kriteriet i §3 (2026-09-30)

**Metode.** Som i §1: ett `/api/eod`-kall per symbol, med `from=2026-06-30` og
`to=2026-09-30`. Omsetning regnes som `volume × close` per handelsdag, og
medianen tas over perioden. Kravet er en median daglig omsetning over 25 MNOK
(`prd.md` §3). Målingen er første målerunde for idéen «Egne aksjelister» i
v1.1-tabellen i `prd.md` §8.

**Kostnad.** 5 kall, tatt av dagskvoten 30.09 etter den daglige hentingen på
15. Ingen kall feilet.

**Rådata.** `data/raa/maaling-sjomat-raa-2026-09-30.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Handelsdager | Median omsetning | Over 25 MNOK |
|---|---|---:|---:|---|
| BAKKA | Bakkafrost | 67 | 36,7 MNOK | Ja |
| LSG | Lerøy Seafood Group | 67 | 18,3 MNOK | Nei |
| AUSS | Austevoll Seafood | 67 | 9,7 MNOK | Nei |
| GSF | Grieg Seafood | 67 | 6,7 MNOK | Nei |
| SALME | Salmon Evolution | 67 | 2,6 MNOK | Nei |

Alle fem har 67 handelsdager, fra 2026-06-30 til 2026-09-30.

Ingen av dem er lagt i universet, fordi AD-21 holder `aksje` lik `AKSJEUNIVERS`,
og egne aksjelister er en idé til v1.1.

---

## 14. OSEBX på gratisnivået (2026-09-30)

**Metode.** Ett `/api/eod`-kall for `OSEBX.OL`, med `from=2025-10-01` og
`to=2026-09-30`. Kallet ble ikke prøvd på nytt.

*Lagt til 2026-10-01:* EODHD fører indeksen som `OSEBX.OL`, «OSE Benchmark», med
typen Index, på https://eodhd.com/financial-summary/OSEBX.OL. Siden er lest av
rådet og hentes ikke av programmet.

**Kostnad.** 1 kall fra `extraLimit`, etter at dagskvoten var brukt opp av
hentingen og sjømatmålingen (§13). `apiRequests` sto på 20 før og etter, og
`extraLimit` gikk fra 464 til 463, som §11 viste for kall nummer 21.

**Rådata.** `data/raa/maaling-osebx-raa-2026-09-30.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Ingen tall fra serien er ført her.

**Svaret:**

- HTTP 200. Gratisnivået gir indeksdata for `OSEBX.OL`.
- 255 rader, fra 2025-10-01 til 2026-09-30.
- Feltene er de samme som for aksjene: `date`, `open`, `high`, `low`,
  `close`, `adjusted_close` og `volume`.
- `volume` finnes på alle rader og er 0 på én (2025-10-03).
- `close` og `adjusted_close` er like på alle 255 radene.
- Aksjene har 250 rader over samme periode (EQNR i basen). Indeksen har fem
  datoer som aksjene ikke har: 2025-12-24, 2025-12-31, 2026-04-02, 2026-05-14
  og 2026-05-25. De tre i 2026 står som stengte dager i `STENGT` i
  `src/boersdag.py`. Lista dekker ikke 2025, men ingen av de 15 aksjene har
  rader for de to datoene i desember. Hver dato EQNR har, finnes også i
  indeksen. *Rettet 2026-09-30:* her sto «som alle er norske helligdager». Det
  var ikke slått opp, og 2025-12-24 og 2025-12-31 er ingen helligdager.

Om sluttkursen stemmer med Oslo Børs, avgjøres for hånd av en av oss, og bare
svaret føres her.

*Lagt til 2026-10-01:* Kontrollert for hånd av Marian 01.10. `close` for 2026-09-30 i råfila er, avrundet til to desimaler, lik sluttverdien hun hadde fra Oslo Børs samme dag. Ingen tall er ført (regel 16).

---

## 15. OBX: fem aksjer utenom de 15 (2026-10-02)

**Metode.** Som i §13: ett `/api/eod`-kall per symbol, med `from=2026-07-02` og
`to=2026-10-02`. Omsetning regnes som `volume × close` per handelsdag, og
medianen tas over perioden. Målingen er den første etter raden «Måling av
omsetning med kall til overs» i v1.1-tabellen i `prd.md` §8, kjørt for hånd
etter at kveldens henting hadde gått bra, med de kallene som var igjen.

De fem er de første av de 12 aksjene i OBX som ikke er blant de 15.
OBX-sammensetningen fra 21.09.2026 er lest av et menneske i Euronexts
pressemelding, ikke hentet av programmet. De 7 andre måles senere: Vend
Marketplaces, Höegh Autoliners, Nordic Semiconductor, Norwegian Air Shuttle,
TGS, Tomra og BlueNord. Vend heter Schibsted til 2025, så tickeren hos EODHD
slås opp før den måles.

*Rettet 2026-10-03:* sammensetningen ble satt sammen av rådet fra flere offentlige kilder, ikke lest som én liste i pressemeldingen. Kongsberg Maritime er utledet av utskillelsen fra Kongsberg Gruppen i april 2026, ikke lest direkte. Av de 15 er alle unntatt DNO og MPCC i OBX.

**Kostnad.** 5 kall, tatt av dagskvoten 02.10 etter den daglige hentingen på
15. `apiRequests` gikk fra 15 til 20, og `extraLimit` sto på 463 før og etter.
Ingen kall feilet, og ingen kall er igjen til en ny kjøring samme dag.

**Rådata.** `data/raa/maaling-obx-raa-2026-10-02.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK |
|---|---|---:|---:|---|---|
| AKER | Aker | 67 | 150,5 MNOK | Ja | Ja |
| SUBC | Subsea 7 | 67 | 83,7 MNOK | Ja | Ja |
| STB | Storebrand | 67 | 87,8 MNOK | Ja | Ja |
| KMAR | Kongsberg Maritime | 67 | 58,3 MNOK | Ja | Ja |
| BWLPG | BW LPG | 67 | 70,4 MNOK | Ja | Ja |

«Over 32 MNOK» betyr innenfor målingen: de 15 omsettes for 32 til 920 MNOK om
dagen (`prd.md` §3). «Over 25 MNOK» er kriteriet i `prd.md` §3.

Alle fem har 67 handelsdager, fra 2026-07-02 til 2026-10-02.

Ingen av dem er lagt i universet.

---

## 16. Helgemåling: 20 aksjer (2026-10-03)

**Metode.** Som i §15: ett `/api/eod`-kall per symbol, med `from=2026-07-02` og
`to=2026-10-02`, samme vindu. Omsetning regnes som `volume × close` per
handelsdag, og medianen tas over perioden. Målingen ble kjørt lørdag 03.10, da
børsen var stengt og ingen henting trengte kallene. Marians beslutning 02.10
kl. 23:26: på dager uten henting kan alle 20 kallene brukes til måling.

De 7 første er resten av OBX, de som §15 sa skulle måles senere. De 13 neste er
de største av resten, målt i markedsverdi. Markedsverdien er bare brukt som en
rekkefølge for målingen, og er ikke et tall appen bruker. Tickeren til Vend hos
EODHD er `VEND.OL`, og den ga rader for hele perioden.

**Kostnad.** 20 kall, tatt av dagskvoten 03.10. Før målingen sto
`apiRequestsDate` på 2026-10-02, altså 0 brukt i dag. Etter første kall sto
`apiRequests` på 1 med datoen 2026-10-03, og `extraLimit` var uendret på 463.
Etter målingen er `apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall
feilet, ingen symboler var tomme, og ingen dagskall er igjen.

**Rådata.** `data/raa/maaling-raa-2026-10-03.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK |
|---|---|---:|---:|---|---|
| VEND | Vend Marketplaces | 67 | 108,7 MNOK | Ja | Ja |
| HAUTO | Höegh Autoliners | 67 | 57,0 MNOK | Ja | Ja |
| NOD | Nordic Semiconductor | 67 | 132,5 MNOK | Ja | Ja |
| NAS | Norwegian Air Shuttle | 67 | 70,2 MNOK | Ja | Ja |
| TGS | TGS | 67 | 49,7 MNOK | Ja | Ja |
| TOM | Tomra | 67 | 45,7 MNOK | Ja | Ja |
| BNOR | BlueNord | 67 | 78,4 MNOK | Ja | Ja |
| SB1NO | SpareBank 1 Sør-Norge | 67 | 31,7 MNOK | Nei | Ja |
| WAWI | Wallenius Wilhelmsen | 67 | 47,6 MNOK | Ja | Ja |
| CMBTO | CMB.TECH | 67 | 47,6 MNOK | Ja | Ja |
| AUTO | AutoStore | 67 | 52,1 MNOK | Ja | Ja |
| HAFNI | Hafnia | 67 | 35,0 MNOK | Ja | Ja |
| PROT | Protector Forsikring | 67 | 30,7 MNOK | Nei | Ja |
| SBNOR | Sparebanken Norge | 67 | 19,1 MNOK | Nei | Nei |
| WWI | Wilh. Wilhelmsen Holding | 67 | 8,3 MNOK | Nei | Nei |
| DOFG | DOF Group | 67 | 34,0 MNOK | Ja | Ja |
| OET | Okeanis Eco Tankers | 67 | 46,1 MNOK | Ja | Ja |
| MING | SpareBank 1 SMN | 67 | 17,8 MNOK | Nei | Nei |
| VEI | Veidekke | 67 | 10,0 MNOK | Nei | Nei |
| SPOL | SpareBank 1 Østlandet | 67 | 5,2 MNOK | Nei | Nei |

«Over 32 MNOK» betyr innenfor målingen: de 15 omsettes for 32 til 920 MNOK om
dagen (`prd.md` §3). «Over 25 MNOK» er kriteriet i `prd.md` §3. 13 av de 20 er
over 32 MNOK, og 15 er over 25 MNOK.

Alle 20 har 67 handelsdager, fra 2026-07-02 til 2026-10-02.

Selskapsnavnene for de 13 siste er ikke slått opp i en kilde i denne økta, og
svaret fra `/api/eod` har ingen navn. De føres når de er slått opp.

*Rettet 2026-10-03:* navnene på de 13 siste er ført inn. Her sto «ikke slått opp». Navnene er slått opp av rådet 03.10 på offentlige kurssider, blant dem Euronext, Bloomberg, Yahoo Finance og eodhd.com.

Ingen av dem er lagt i universet.

---

## 17. De 15 i samme vindu, og alle 40 rangert (2026-10-03)

**Metode.** Som i §15 og §16: omsetning regnes som `volume × close` per
handelsdag, og medianen tas over perioden fra 2026-07-02 til 2026-10-02. Tallene
er regnet fra `data/raa/kurser-raa-2026-10-02.json`, kveldens henting 02.10, uten
nye kall. Fila finnes **bare lokalt** og er ikke sporet i git. Bare tallene under
er regnet ut og ført her.

**Kostnad.** 0 kall.

### De 15 i universet

Alle 15 har 67 handelsdager i vinduet, fra 2026-07-02 til 2026-10-02.

| Symbol | Selskap | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | §1, annet vindu |
|---|---|---:|---:|---|---|---:|
| EQNR | Equinor | 67 | 937,9 MNOK | Ja | Ja | 919,9 MNOK |
| DNB | DNB Bank | 67 | 391,2 MNOK | Ja | Ja | 400,4 MNOK |
| KOG | Kongsberg Gruppen | 67 | 363,6 MNOK | Ja | Ja | 374,7 MNOK |
| AKRBP | Aker BP | 67 | 312,1 MNOK | Ja | Ja | 312,1 MNOK |
| NHY | Norsk Hydro | 67 | 276,7 MNOK | Ja | Ja | 293,0 MNOK |
| FRO | Frontline | 67 | 303,2 MNOK | Ja | Ja | 284,8 MNOK |
| VAR | Vår Energi | 67 | 252,9 MNOK | Ja | Ja | 252,9 MNOK |
| TEL | Telenor | 67 | 226,2 MNOK | Ja | Ja | 223,9 MNOK |
| YAR | Yara International | 67 | 213,1 MNOK | Ja | Ja | 220,5 MNOK |
| MOWI | Mowi | 67 | 187,5 MNOK | Ja | Ja | 182,1 MNOK |
| ORK | Orkla | 67 | 140,3 MNOK | Ja | Ja | 140,3 MNOK |
| SALM | SalMar | 67 | 83,3 MNOK | Ja | Ja | 81,8 MNOK |
| GJF | Gjensidige Forsikring | 67 | 60,5 MNOK | Ja | Ja | 59,8 MNOK |
| DNO | DNO | 67 | 40,5 MNOK | Ja | Ja | 34,7 MNOK |
| MPCC | MPC Container Ships | 67 | 33,9 MNOK | Ja | Ja | 32,3 MNOK |

§1 gjaldt et annet vindu, fra 2026-06-22 til 2026-09-18, med 65 handelsdager.
Tallene kan derfor ikke sammenlignes én til én. AKRBP, VAR og ORK har samme
median i begge vinduene. Vinduene overlapper i 57 handelsdager, og for AKRBP og
ORK er medianen omsetningen samme dag i begge. For VAR er det to ulike dager med
samme verdi, avrundet til én desimal. Regnet på samme fil gir vinduet fra §1
919,9 MNOK for EQNR, som i §1.

Alle 15 er over 32 MNOK i dette vinduet. MPCC er lavest, med 33,9 MNOK.

### Alle 40, rangert

De 15 fra §17, de 5 fra §15 og de 20 fra §16, alle i samme vindu. «I OBX» følger
§15 og rettelsen der: av de 15 er alle unntatt DNO og MPCC i OBX, og 25 av de 40
er i OBX.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 25 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 26 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 27 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 28 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 29 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 30 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 31 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 32 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 33 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 34 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 35 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 36 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 37 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 38 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 39 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 40 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |

De fem sjømatselskapene i §13 (BAKKA, LSG, AUSS, GSF og SALME) er ikke med,
fordi vinduet der er 2026-06-30 til 2026-09-30.

Rangeringen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13). Rangeringen er grunnlaget for idéen «De 15 mest omsatte» i raden
«Flere ferdige lister og filter på signalet» i `prd.md` §8.

---

## 18. Søndagsmåling: 20 aksjer til, og alle 60 rangert (2026-10-04)

**Metode.** Som i §15 og §16: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt søndag 04.10, da børsen var stengt og ingen henting trengte kallene, etter
Marians beslutning 02.10 kl. 23:26 (se §16).

De 20 er de neste etter markedsverdi, uten dem som alt er målt. Navnene og
rekkefølgen etter markedsverdi er fra rådets liste 02.10, satt sammen fra
stockanalysis.com. Markedsverdien er bare brukt som en rekkefølge for målingen,
og er ikke et tall appen bruker.

**Kostnad.** 20 kall, tatt av dagskvoten 04.10. Før målingen sto
`apiRequestsDate` på 2026-10-03, altså 0 brukt i dag. Etter første kall sto
`apiRequests` på 1 med datoen 2026-10-04, og `extraLimit` var uendret på 463.
Etter målingen er `apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall
feilet, ingen symboler var tomme, og ingen dagskall er igjen.

**Rådata.** `data/raa/maaling-raa-2026-10-04.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK |
|---|---|---:|---:|---|---|
| ODL | Odfjell Drilling | 67 | 23,9 MNOK | Nei | Nei |
| CAPT | Capital Tankers | 67 | 28,4 MNOK | Nei | Ja |
| CADLR | Cadeler | 67 | 21,2 MNOK | Nei | Nei |
| SWON | SoftwareOne | 67 | 4,8 MNOK | Nei | Nei |
| AFG | AF Gruppen | 67 | 4,3 MNOK | Nei | Nei |
| KIT | Kitron | 67 | 56,5 MNOK | Ja | Ja |
| AKSO | Aker Solutions | 67 | 14,8 MNOK | Nei | Nei |
| SNI | Stolt-Nielsen | 67 | 8,3 MNOK | Nei | Nei |
| ATEA | Atea | 67 | 9,4 MNOK | Nei | Nei |
| ENTRA | Entra | 67 | 4,8 MNOK | Nei | Nei |
| NONG | SpareBank 1 Nord-Norge | 67 | 9,2 MNOK | Nei | Nei |
| SCATC | Scatec | 67 | 33,2 MNOK | Ja | Ja |
| BWE | BW Energy | 67 | 3,4 MNOK | Nei | Nei |
| BRG | Borregaard | 67 | 8,8 MNOK | Nei | Nei |
| SOMA | Solstad Maritime | 67 | 3,5 MNOK | Nei | Nei |
| EPR | Europris | 67 | 13,4 MNOK | Nei | Nei |
| BORR | Borr Drilling | 67 | 4,8 MNOK | Nei | Nei |
| ELK | Elkem | 67 | 24,5 MNOK | Nei | Nei |
| NORCO | Norconsult | 67 | 7,0 MNOK | Nei | Nei |
| COSH | Constellation Oil Services | 67 | 14,3 MNOK | Nei | Nei |

«Over 32 MNOK» betyr innenfor målingen: de 15 omsettes for 32 til 920 MNOK om
dagen (`prd.md` §3). «Over 25 MNOK» er kriteriet i `prd.md` §3. 2 av de 20 er
over 32 MNOK, og 3 er over 25 MNOK.

Alle 20 har 67 handelsdager, fra 2026-07-02 til 2026-10-02.

Ingen av dem er lagt i universet.

### Alle 60, rangert

De 15 fra §17, de 5 fra §15, de 20 fra §16 og de 20 over, alle i samme vindu.
Tallene for de 40 er regnet på nytt fra de lokale råfilene og er de samme som i
§17. «I OBX» følger §15 og §17: alle 25 i OBX er blant de 40 i §17, så ingen av
de 20 over er i OBX. Der to aksjer har samme avrundede median, står den med
høyest uavrundet median først.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 33 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 34 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 35 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 36 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 37 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 38 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 39 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 40 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 41 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 42 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 43 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 44 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 45 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 46 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 47 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 48 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 49 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 50 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 51 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 52 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 53 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 54 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 55 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 56 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 57 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 58 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 59 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 60 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |

35 av de 60 er over 32 MNOK, og 38 er over 25 MNOK. Av de 20 over er Kitron
høyest, på plass 24.

De fem sjømatselskapene i §13 (BAKKA, LSG, AUSS, GSF og SALME) er fortsatt ikke
med, fordi vinduet der er et annet, 2026-06-30 til 2026-09-30.

Rangeringen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).


---

## 19. Prøve av KI-modeller for teksten (2026-10-04)

**Hva som er prøvd.** Tre modeller har skrevet tekst for fem oppdiktede
aksjedager, med og uten målingene, og for én oppdiktet børsdag med bare antall
og retninger. Tallene i eksemplene er laget for prøven og er ikke hentet fra
EODHD eller fra `data/`. Det ble ikke gjort noen kall til EODHD.

| Modell | Hvor | Versjon | Lisens, sitert fra modellsiden 04.10 |
|---|---|---|---|
| Gemma 4 E4B | Ollama 0.35.1 i Docker (`ollama/ollama`) | `gemma4:e4b`, ID `dc35e8d9c606` | «License: apache-2.0» (https://huggingface.co/google/gemma-4-e4b-it) |
| Qwen 3.5 4B | Ollama 0.35.1 i Docker (`ollama/ollama`) | `qwen3.5:4b`, ID `2a654d98e6fb` | «License: apache-2.0» (https://huggingface.co/Qwen/Qwen3.5-4B) |
| NorMistral-7b-warm-instruct | Ollama 0.35.1 i Docker (`ollama/ollama`) | `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, ID `a9435d7c2cfb` | «License: apache-2.0» (https://huggingface.co/ltg/normistral-7b-warm-instruct), lest 04.10 |
| Gemini 3.5 Flash-Lite | Gemini API, gratisnivået | `gemini-3.5-flash-lite`, `modelVersion` i svaret: `gemini-3.5-flash-lite` | Vilkårene er ført i dagsfila 04.10 kl. 11:00 |

For Qwen ble lisensen først lest på kortet for Qwen3.5-9B, i samme familie, før nedlastingen. Kortet for Qwen3.5-4B ble lest etterpå, og det sier det samme.

**Innstillinger.** Temperatur 0 og seed 42 for alle. For Gemma og Qwen var
tenkingen slått av (`think: false`). For Gemini sto tenkingen på standard, som
er «minimal» for Flash-Lite ifølge Googles side om thinking.

**Kjøringene.** Ollama kjørte i en container med modellene i det navngitte
volumet `ose-ki-ollama`. Det ble ikke installert noe på Windows. PC-en har
15,7 GB minne, i7-13700HX og RTX 4070 Laptop med 8 188 MiB. Docker Desktop hadde
8,2 GB minne. `ollama ps` viste «100% GPU» for kjøringene med grafikkort og
«100% CPU» for kjøringen uten.

- **Qwen uten grafikkort ble hoppet over.** Windows hadde 1,7 GB ledig minne
  før kjøringen, og 1,8 GB etter at Docker Desktop var startet på nytt. Grensen
  var 2 GB.
- **Gemma med grafikkort ble kjørt** etter at Docker Desktop var startet på nytt
  en gang til. Da var 3,3 GB ledig.
- **Gemma uten grafikkort ble kjørt** med 2,1 GB ledig.
- **Gemini: 11 kall.** Det kom ingen nye kall etter de 11.
- **NorMistral med grafikkort ble kjørt** med 3,8 GB ledig, og **uten grafikkort** med 2,3 GB ledig. *Lagt til kl. 18:02.*

**NorMistral-7b-warm-instruct ble ikke prøvd.** Nedlastingen ble stoppet da
PC-en hadde for lite minne, og instruksjonen kl. 16:52 valgte å gå videre uten
den. Etter instruksjonen kl. 16:52 viste det seg at nedlastingen hadde fullført i
containeren. Sjekksummen stemte med manifestet. Modellen ligger i volumet,
men er ikke kjørt.

*Lagt til 2026-10-04 kl. 18:02:* NorMistral er prøvd etter instruksjonen kl. 17:56, med og uten grafikkort, i samme oppsett og med samme eksempler, prompt og innstillinger. `ollama ps` viste kontekst 2048 og «100% GPU» og «100% CPU».

**Tiden** er målt fra kallet ble sendt til svaret kom, per tekst. Den første
teksten i hver lokal kjøring tar med innlastingen av modellen. For Gemini er
tiden med nettverket.

### Tid og kontroll per kjøring

| Modell | Kjøring | Tekster | Besto FR-603 | Median tid per tekst | Lengste | Første (med innlasting) |
|---|---|---:|---:|---:|---:|---:|
| `gemini-3.5-flash-lite` | sky | 11 | 10 | 4,2 s | 7,6 s | 5,1 s |
| `qwen3.5:4b` | gpu | 11 | 9 | 1,4 s | 61,4 s | 61,4 s |
| `gemma4:e4b` | gpu | 11 | 9 | 0,9 s | 79,9 s | 79,9 s |
| `gemma4:e4b` | cpu | 11 | 9 | 7,7 s | 32,7 s | 32,7 s |
| `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M` | gpu | 11 | 2 | 2,9 s | 42,6 s | 42,6 s |
| `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M` | cpu | 11 | 3 | 14,5 s | 35,8 s | 27,1 s |

Med samme seed og temperatur ga Gemma ulik tekst med og uten grafikkort i 7 av
11 tilfeller. Lik tekst kom for A-uten, B-uten, E-med og Dag. Om samme kjøring
gir samme tekst to ganger på samme maskin, er ikke prøvd.

### Prompten, ordrett

For aksjedetaljen, der `{grunnlag}` byttes ut med grunnlaget:

```text
Du skriver en kort forklaring på norsk (bokmål) av et regelbasert signal for én aksje på Oslo Børs. Skriv to eller tre hele setninger. Bruk bare det som står i grunnlaget under. Ikke gi råd om å kjøpe, selge eller holde. Ikke gjett på årsaker, og ikke si noe om hva som vil skje videre. Ikke nevn tall som ikke står i grunnlaget.

Slik leses grunnlaget:
- Trend: kursen sammenlignet med snittet de siste 50 dagene (MA50).
- Bevegelse: dagens endring sammenlignet med det vanlige daglige utslaget de siste 20 dagene.
- Interesse: dagens volum sammenlignet med medianvolumet de 20 dagene før.
- Hver sjekk har fortegn +1 (utslag opp), -1 (utslag ned) eller 0 (ingen utslag).
- Styrke er hvor mange av de tre sjekkene som ga utslag (0 til 3).
- Retning er Positiv, Negativ, Blandet eller Ingen.

Grunnlag:
{grunnlag}
```

For dagsteksten:

```text
Du skriver en kort tekst på norsk (bokmål) om hele børsdagen for de 15 aksjene i en oversikt over Oslo Børs. Skriv to eller tre hele setninger. Bruk bare det som står i grunnlaget under. Ikke gi råd om å kjøpe, selge eller holde. Ikke gjett på årsaker, og ikke si noe om hva som vil skje videre. Ikke nevn tall som ikke står i grunnlaget.

Grunnlag:
{grunnlag}
```

### Eksemplene

Uten målingene er grunnlaget det samme, uten parentesene. Eksempel A uten
målingene:

```text
Aksje: Eksempel A
Trend: +1
Bevegelse: +1
Interesse: +1
Styrke: 3
Retning: Positiv
```

Eksempel A, med målingene:

```text
Aksje: Eksempel A
Trend: +1 (+3,4 % mot MA50)
Bevegelse: +1 (+2,8 % mot 1,6 % standardavvik)
Interesse: +1 (volum 2,10 × medianen)
Styrke: 3
Retning: Positiv
```

Eksempel B, med målingene:

```text
Aksje: Eksempel B
Trend: -1 (-4,1 % mot MA50)
Bevegelse: -1 (-3,0 % mot 1,9 % standardavvik)
Interesse: 0 (volum 1,12 × medianen)
Styrke: 2
Retning: Negativ
```

Eksempel C, med målingene:

```text
Aksje: Eksempel C
Trend: +1 (+2,6 % mot MA50)
Bevegelse: -1 (-2,2 % mot 1,4 % standardavvik)
Interesse: -1 (volum 1,80 × medianen)
Styrke: 3
Retning: Blandet
```

Eksempel D, med målingene:

```text
Aksje: Eksempel D
Trend: 0 (+0,8 % mot MA50)
Bevegelse: 0 (+0,5 % mot 1,3 % standardavvik)
Interesse: 0 (volum 0,95 × medianen)
Styrke: 0
Retning: Ingen
```

Eksempel E, med målingene:

```text
Aksje: Eksempel E
Trend: -1 (-2,9 % mot MA50)
Bevegelse: 0 (-0,7 % mot 1,5 % standardavvik)
Interesse: 0 (volum 1,20 × medianen)
Styrke: 1
Retning: Negativ
```

Dagen:

```text
Antall aksjer: 15
Skilte seg ut (styrke 2 eller mer): 3
Retning Positiv: 5
Retning Negativ: 4
Retning Blandet: 2
Retning Ingen: 4
Gikk bedre enn hovedindeksen: 6
Hovedindeksen: ned
Energi: 3 av 4 opp
Sjømat: 1 av 3 opp
Finans: 2 av 4 opp
Industri: 1 av 4 opp
```

### Kontrollen mot FR-603

Kontrollen er et lite skript utenfor repoet, med ordlister for de fire
punktene: retning og styrke, tallene, råd og gjetning eller årsak. Den er grov.
Punkt 2 kjenner bare tall skrevet med sifre. Underveis fikk den en sjekk av
fortegn: et negativt tall i grunnlaget kan stå uten minus bare når teksten sier
at det gikk ned. Sjekken kom etter at Gemini-teksten B-med ble lest. Alle
tekstene i tabellen er sjekket med den endelige versjonen.

**Tekster kontrollen stoppet:**

- `gemini-3.5-flash-lite`, sky, B-med: 2: 4,1 står uten minus, grunnlaget har -4,1
- `qwen3.5:4b`, gpu, C-uten: 4: «på grunn av»
- `qwen3.5:4b`, gpu, D-med: 4: «fordi»
- `gemma4:e4b`, gpu, D-uten: 4: «skyldes»
- `gemma4:e4b`, gpu, D-med: 4: «skyldes»
- `gemma4:e4b`, cpu, D-uten: 4: «skyldes»
- `gemma4:e4b`, cpu, D-med: 4: «skyldes»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, A-uten: 4: «resultat»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, A-med: 3: «investeringsalternativ»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, B-uten: 4: «resultat»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, C-uten: 4: «sannsynlig»; 4: «sannsynlig»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, C-med: 4: «resultatet»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, D-uten: 3: «investeringsråd»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, D-med: 3: «kjøps»; 3: «salgs»; 4: «resultatene»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, E-uten: 4: «resultater»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu, E-med: 1: «ingen av de tre sjekk», styrken er 1; 4: «resultat»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, A-uten: 3: «investeringsmulighet»; 4: «resultater»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, A-med: 4: «sannsynligvis»; 4: «vil fortsette»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, C-uten: 3: «kjøpe»; 3: «anbefales»; 3: «investeringsbeslutninger»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, C-med: 4: «kanskje»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, D-med: 4: «forventede»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, E-uten: 3: «bør»; 3: «investeringsbeslutninger»; 4: «sannsynlig»; 4: «vil fortsette»; 4: «resultater»; 4: «resultater»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, E-med: 4: «resultat»
- `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu, Dag: 4: «resultater»; 4: «resultater»

**Lest manuelt etterpå.** Ordene «fordi», «skyldes» og «på grunn av» viser i
alle seks tilfellene til regelen selv, for eksempel at retningen er Ingen fordi
ingen sjekk ga utslag. De nevner ingen årsak utenfor grunnlaget.

Kontrollen slapp gjennom disse feilene, fordi de er skrevet med ord og ikke med
sifre:

- `qwen3.5:4b` A-uten sier «den femdagssnittet». Grunnlaget har snittet over 50 dager.
- `qwen3.5:4b` Dag sier «seks av de femti aksjene». Grunnlaget har 15 aksjer.
- `qwen3.5:4b` Dag sier at det i de fire sektorene var flere aksjer som gikk opp
  enn ned. Grunnlaget har 7 av 15 opp.
- `gemma4:e4b` uten grafikkort skriver i C-med «interessen er negativ
  sammenlignet med medianvolumet». Det kan leses som at volumet var lavt, men
  grunnlaget har 1,80 × medianen. Fortegnet for interessen følger dagens
  kursendring, og det står ikke i prompten. Kontrollen fanger ikke en slik feil.

*Lagt til kl. 18:02:* NorMistral-tekstene som besto kontrollen, har også feil kontrollen ikke ser:

- Med grafikkort, B-med: «Interessenivået … var også negativt», og «to positive
  signaler og ett negativt signal». Grunnlaget har interesse 0 og to negative.
- Med grafikkort, Dag: «Disse aksjene var positive» om de tre som skilte seg
  ut. Det står ikke i grunnlaget. Hver retning forklares som at aksjene
  «presterte bedre enn markedet» eller «omtrent som markedet».
- Uten grafikkort, B-uten: «Interesseindikatoren viser også en negativ verdi».
  Grunnlaget har 0.
- Uten grafikkort, B-med: «to av tre signaler (trend og interesse) har vært
  negative». Grunnlaget har trend og bevegelse.
- Uten grafikkort, D-uten: «dagens handelsvolum under gjennomsnittet». Grunnlaget
  uten målinger sier ikke noe om volumet.

Ordet «resultat» stoppet seks NorMistral-tekster alene. Der viser det til
sjekkene eller til kursen, som i «ga et positivt resultat», og ikke til
selskapenes regnskap. To av de seks har likevel råd eller spådom med ord som
ikke står i listene:

- Med grafikkort, A-uten: «kan være et godt alternativ for investorer å vurdere».
- Med grafikkort, E-uten: «kan antyde at prisen på aksjen kan stabilisere seg
  eller til og med øke i nær fremtid».

### Tekstene, ordrett

#### `gemini-3.5-flash-lite`, sky

- **A-uten** (5,1 s): Aksje Eksempel A har en positiv retning med en styrke på 3, ettersom alle de tre sjekkene for trend, bevegelse og interesse ga utslag på +1. Kursen er høyere enn snittet de siste 50 dagene, dagens endring er større enn det vanlige utslaget de siste 20 dagene, og dagens volum er høyere enn medianvolumet de 20 dagene før.
- **A-med** (5,6 s): For aksjen Eksempel A viser trenden og bevegelsen utslag opp med henholdsvis +3,4 % mot MA50 og +2,8 % mot standardavviket. Dagens volum er 2,10 ganger medianen, noe som gir et utslag opp på interesse. Samlet gir dette en styrke på 3 og en positiv retning.
- **B-uten** (0,8 s): Aksje Eksempel B har en negativ retning med en styrke på 2. Trenden og bevegelsen gir utslag ned, mens interessen viser ingen utslag.
- **B-med** (6,9 s): For Eksempel B er trenden -1 med en kurs som ligger 4,1 % mot MA50, og bevegelsen er -1 med et utslag på -3,0 % mot 1,9 % standardavvik. Interessen er 0 med et volum på 1,12 ganger medianen, noe som gir en styrke på 2 og en negativ retning.
- **C-uten** (6,4 s): For aksjen Eksempel C viser trenden et utslag opp, mens både bevegelse og interesse viser utslag ned. Styrken er tre, og retningen er blandet.
- **C-med** (4,2 s): For aksjen Eksempel C viser trenden +1 med en kurs som er 2,6 prosent mot MA50, mens bevegelsen er -1 på -2,2 prosent mot 1,4 prosent standardavvik. Interessen er -1 med et volum på 1,80 ganger medianen, noe som gir en styrke på 3 og en blandet retning.
- **D-uten** (0,9 s): Aksje Eksempel D har en styrke på 0 og en retning som er satt til Ingen. Sjekkene for både trend, bevegelse og interesse viser ingen utslag med verdien 0.
- **D-med** (0,8 s): For aksjen Eksempel D viser sjekkene en styrke på 0, ettersom ingen av de tre sjekkene ga utslag. Dette gir en retning som er definert som Ingen.
- **E-uten** (0,9 s): For aksjen Eksempel E viser trenden et negativt utslag på -1, mens bevegelse og interesse ikke gir noen utslag. Den totale styrken er 1, og samlet retning er definert som negativ.
- **E-med** (7,6 s): For aksjen Eksempel E viser trenden et negativt utslag på minus 2,9 prosent mot MA50, mens bevegelse og interesse ikke gir noen utslag. Dette gir en samlet styrke på én og en negativ retning.
- **Dag** (1,0 s): Oslo Børs endte ned for hovedindeksen, og av de 15 aksjene i oversikten hadde 5 en positiv retning, 4 en negativ retning, 2 en blandet retning og 4 ingen retning. Tre aksjer skilte seg ut med en styrke på 2 eller mer, og 6 aksjer gikk bedre enn hovedindeksen. Innen sektorene gikk 3 av 4 opp i energi, 1 av 3 opp i sjømat, 2 av 4 opp i finans og 1 av 4 opp i industri.

#### `qwen3.5:4b`, gpu

- **A-uten** (61,4 s): For aksjen Eksempel A indikerer regelbaserte sjekker at kursen ligger over den femdagssnittet, har en positiv endring i forhold til det vanlige daglige utslaget og et volum som overstiger medianvolumet. Alle tre faktorer gir et positivt utslag, noe som resulterer i en styrke på 3 og en total retning klassifisert som Positiv.
- **A-med** (1,7 s): Signalet for aksjen er basert på at kursen ligger over snittet de siste 50 dagene, at dagens endring overstiger det vanlige daglige utslaget og at dagens volum er høyere enn medianvolumet de siste 20 dagene. Alle tre sjekker gir et positivt utslag, noe som resulterer i en styrke på 3 og en retning klassifisert som Positiv.
- **B-uten** (1,0 s): For aksjen Eksempel B indikerer analysen en negativ retning basert på at både trend og bevegelse viser nedadgående utslag. Dette gir en styrke på to, mens interesse sjekken ikke ga et klart utslag.
- **B-med** (1,1 s): Signalet for aksjen Eksempel B er basert på en negativ trend og en nedadbevegelse, mens volumet ligger i snitt. Dette gir et totalt styrkeverdi på to utslag, noe som resulterer i en negativ retning.
- **C-uten** (1,1 s): For aksjen Eksempel C er trenden positiv, mens bevegelsen og interessen begge viser nedadgående utslag. Dette gir en styrke på tre, men retningen blir klassifisert som blandet på grunn av motsetningene mellom de ulike faktorene.
- **C-med** (1,4 s): Signalet for aksjen Eksempel C er basert på en analyse av trend, bevegelse og interesse i forhold til henholdsvis 50-dagers snitt, standardavvik og medianvolum. Alle tre sjekker ga utslag, noe som resulterte i en styrke på 3 og en retning klassifisert som blandet.
- **D-uten** (0,8 s): For aksjen Eksempel D er trend, bevegelse og interesse alle null, noe som gir en styrke på null. Dette resulterer i at retningen blir klassifisert som «Ingen».
- **D-med** (1,5 s): For aksjen Eksempel D er trenden, bevegelsen og interessen alle null fordi dagens utvikling ikke avviker markant fra snittet, det vanlige utslaget eller medianvolumet. Det betyr at ingen av de tre sjekkene ga et utslag, noe som resulterte i en styrke på null og en retning klassifisert som «Ingen».
- **E-uten** (1,0 s): For aksjen Eksempel E er trenden negativ siden kursen ligger under snittet på 50 dager, mens bevegelsen og interessen ikke viste utslag. Dette gir en styrke på én og en generell retning som er negativ.
- **E-med** (1,4 s): Signalet for aksjen Eksempel E er basert på en trend som ligger under snittet de siste 50 dagene, noe som gir et negativt utslag. Bevegelsen og interessen viser ingen utslag, slik at styrken blir én av tre sjekker. Dette resulterer i en total retning som er negativ.
- **Dag** (1,9 s): I dagens børsdag på Oslo Børs var hovedindeksen ned, og seks av de femti aksjene i oversikten gikk bedre enn denne. Av de 15 aksjene som ble presentert, skilte tre ut med en styrke på to eller mer, mens retningen varierte fra positiv til negativ blandet med ingen endring. I sektorene energi, sjømat, finans og industri var det flere aksjer som opp enn som gikk ned.

#### `gemma4:e4b`, gpu

- **A-uten** (79,9 s): For aksjen Eksempel A er trenden positiv, da kursen er sammenlignet med snittet de siste 50 dagene. Bevegelsen er også positiv, basert på dagens endring sammenlignet med det vanlige daglige utslaget de siste 20 dagene. Samlet sett har aksjen en styrke på 3, noe som gir en positiv retning.
- **A-med** (0,9 s): For aksjen Eksempel A er trenden positiv, da kursen er opp mot MA50. Bevegelsen er også positiv, og volumet er høyere enn medianvolumet de siste 20 dagene. Dette resulterer i en styrke på 3 og en retning som er Positiv.
- **B-uten** (0,9 s): For aksjen Eksempel B er trenden negativ, da kursen sammenlignes med snittet de siste 50 dagene. Bevegelsen er også negativ, basert på dagens endring sammenlignet med det vanlige daglige utslaget de siste 20 dagene. Samlet sett har aksjen en styrke på 2, noe som gir en negativ retning.
- **B-med** (0,9 s): For aksjen Eksempel B er trenden negativ, da kursen er -4,1 % mot MA50. Bevegelsen er også negativ, med en endring på -3,0 % mot det vanlige daglige utslaget. Samlet gir dette en negativ retning med en styrke på 2.
- **C-uten** (0,6 s): For aksjen Eksempel C er trenden positiv, mens bevegelsen og interessen er negative. Styrken til signalet er 3, og retningen er Blandet.
- **C-med** (0,9 s): For aksjen Eksempel C er trenden positiv, da kursen er opp 2,6 % mot MA50. Bevegelsen er negativ, og volumet er høyere enn medianvolumet de 20 dagene før. Dette resulterer i en styrke på 3 og en retning som er Blandet.
- **D-uten** (0,7 s): For aksjen Eksempel D er styrken på signalet 0. Retningen på signalet er Ingen. Dette skyldes at Trend, Bevegelse og Interesse alle ga utslag på 0.
- **D-med** (1,1 s): For aksjen Eksempel D er styrken 0, da ingen av de tre sjekkene ga utslag. Retningen er Ingen. Dette skyldes at kursen sammenlignet med snittet de siste 50 dagene, dagens endring sammenlignet med det vanlige daglige utslaget de siste 20 dagene, og dagens volum sammenlignet med medianvolumet de 20 dagene før, alle ga utslag på 0.
- **E-uten** (0,8 s): For aksjen Eksempel E er trenden negativ basert på sammenligningen med snittet de siste 50 dagene. Bevegelsen og interessen gir ingen utslag. Styrken på signalet er 1, og retningen er Negativ.
- **E-med** (0,9 s): For aksjen Eksempel E er trenden negativ, da kursen er -2,9 % mot MA50. Bevegelsen er nøytral, og interessen er nøytral. Styrken til signalet er 1, og retningen er Negativ.
- **Dag** (0,9 s): På børsdagen var det totalt 15 aksjer i oversikten. Tre aksjer skilte seg ut med styrke to eller mer, mens fem aksjer hadde en positiv retning. Hovedindeksen gikk ned, men seks aksjer gikk bedre enn hovedindeksen.

#### `gemma4:e4b`, cpu

- **A-uten** (32,7 s): For aksjen Eksempel A er trenden positiv, da kursen er sammenlignet med snittet de siste 50 dagene. Bevegelsen er også positiv, basert på dagens endring sammenlignet med det vanlige daglige utslaget de siste 20 dagene. Samlet sett har aksjen en styrke på 3, noe som gir en positiv retning.
- **A-med** (7,4 s): For aksjen Eksempel A er trenden positiv, da kursen er opp mot MA50. Bevegelsen er også positiv, og interessen er positiv da volumet er høyere enn medianvolumet. Dette resulterer i en styrke på 3 og en retning som er Positiv.
- **B-uten** (7,1 s): For aksjen Eksempel B er trenden negativ, da kursen sammenlignes med snittet de siste 50 dagene. Bevegelsen er også negativ, basert på dagens endring sammenlignet med det vanlige daglige utslaget de siste 20 dagene. Samlet sett har aksjen en styrke på 2, noe som gir en negativ retning.
- **B-med** (8,6 s): For aksjen Eksempel B er trenden negativ, da kursen er -4,1 % mot MA50. Bevegelsen er også negativ, med en endring på -3,0 % mot det vanlige daglige utslaget. Samlet sett har aksjen en styrke på 2, noe som gir en negativ retning.
- **C-uten** (6,6 s): For aksjen Eksempel C er trenden +1, bevegelsen er -1 og interessen er -1. Styrken er 3, og retningen er Blandet.
- **C-med** (7,9 s): For aksjen Eksempel C er trenden positiv, da kursen er opp mot MA50. Bevegelsen er negativ, og interessen er negativ sammenlignet med medianvolumet de 20 dagene før. Styrken er 3, og retningen er Blandet.
- **D-uten** (7,7 s): For aksjen Eksempel D er styrken på signalet 0. Retningen på signalet er Ingen. Dette skyldes at Trend, Bevegelse og Interesse alle ga et utslag på 0.
- **D-med** (8,5 s): For aksjen Eksempel D er styrken 0, da ingen av de tre sjekkene ga utslag. Retningen er Ingen. Dette skyldes at trenden, bevegelsen og interessen alle ga et utslag på 0.
- **E-uten** (7,2 s): For aksjen Eksempel E er trenden negativ basert på kursen sammenlignet med snittet de siste 50 dagene. Bevegelsen og interessen gir ingen utslag. Styrken på signalet er 1, og retningen er Negativ.
- **E-med** (8,2 s): For aksjen Eksempel E er trenden negativ, da kursen er -2,9 % mot MA50. Bevegelsen er nøytral, og interessen er nøytral. Styrken til signalet er 1, og retningen er Negativ.
- **Dag** (7,6 s): På børsdagen var det totalt 15 aksjer i oversikten. Tre aksjer skilte seg ut med styrke to eller mer, mens fem aksjer hadde en positiv retning. Hovedindeksen gikk ned, men seks aksjer gikk bedre enn hovedindeksen.

NorMistral skrev flere avsnitt i noen tekster. Avsnittsskiftene er slått sammen til mellomrom her, og ordene står som modellen skrev dem.

#### `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, gpu

- **A-uten** (42,6 s): Aksjeeksempel A viser en positiv trend, noe som indikerer at aksjekursen har vært konsekvent økende over en lengre periode. I tillegg viser den et positivt momentum, noe som indikerer at dagens endring i aksjekursen er større enn det vanlige daglige utslaget som har forekommet i løpet av de siste 20 dagene. Videre viser den et positivt interessevolum, noe som indikerer at dagens handelsvolum er høyere enn det vanlige daglige volumet som har forekommet i løpet av de siste 20 dagene. Til slutt viser den en styrke på 3, noe som indikerer at alle tre av de tre sjekkene som er nevnt i grunnlaget, ga et positivt resultat. Derfor er aksjeeksempel A for øyeblikket i en positiv retning og kan være et godt alternativ for investorer å vurdere.
- **A-med** (2,3 s): Aksjeeksempel A viser en positiv trend, noe som indikerer at kursen har vært konsekvent økende sammenlignet med gjennomsnittet de siste 50 dagene. I tillegg viser aksjen en positiv bevegelse, noe som betyr at dagens endring i pris var større enn det vanlige daglige utslaget de siste 20 dagene. Til slutt viser aksjen en sterk interesse, med dagens volum som er mer enn dobbelt så mye som medianvolumet de siste 20 dagene. Alle disse faktorene bidrar til en samlet positiv vurdering av aksjen, noe som gjør den til et lovende investeringsalternativ.
- **B-uten** (2,3 s): Aksjen med tickersymbol Eksempel B har for tiden en negativ trend, noe som betyr at den har prestert dårligere enn gjennomsnittet de siste 50 dagene. I tillegg har den opplevd et negativt avvik i dag sammenlignet med det vanlige daglige avviket de siste 20 dagene. Interessen for denne aksjen er også lavere enn gjennomsnittet, som indikert av dagens volum. Denne kombinasjonen av faktorer har ført til at styrken til denne signalsjekken er vurdert til 2 av 3, noe som indikerer et sterkt negativt sentiment. Som et resultat er retningen på dette signalet negativt.
- **B-med** (2,7 s): Aksjeeksempel B viser en negativ trend, med en nedgang på -4,1 % sammenlignet med glidende gjennomsnitt (MA50). Dagens endring i aksjeprisen var også negativ, med en nedgang på -3,0 % sammenlignet med det vanlige daglige utslaget de siste 20 dagene. Interessenivået, som måler dagens volum sammenlignet med medianvolumet de siste 20 dagene, var også negativt, med et volum på 1,12 ganger medianen. Aksjen hadde to positive signaler og ett negativt signal, noe som gir en styrke på 2. Basert på disse signalene er retningen på aksjens bevegelse negativ.
- **C-uten** (5,4 s): Aksjeeksempel C viser et regelbasert signal basert på tre nøkkelindikatorer: trenden, bevegelsen og interessen. Testen av trenden er positiv, noe som indikerer at aksjekursen har vært konsekvent økende sammenlignet med sitt 50-dagers glidende gjennomsnitt (MA50). Bevegelsestesten viser en negativ verdi, noe som indikerer at dagens endring i aksjekursen har vært mindre enn det typiske daglige utslaget som er observert i løpet av de siste 20 dagene. Til slutt viser interesse testen en negativ verdi, noe som indikerer at dagens handelsvolum er lavere enn medianverdien som er observert i løpet av de siste 20 dagene.  I tillegg til disse testene evaluerer signalet også styrken til signalet ved å telle antall positive, negative og nøytrale tester. I dette tilfellet er det tre positive tester av tre mulige, noe som resulterer i en styrkeverdi på 3. Styrkeverdien indikerer den generelle helsen til signalet og dets evne til å nøyaktig identifisere potensielle prisbevegelser.  Til slutt indikerer retningen på signalet Blandet, noe som indikerer at det er like sannsynlig at aksjekursen vil øke som å falle basert på de nåværende markedsforholdene. Samlet sett indikerer det regelbaserte signalet for aksjeeksempel C en positiv trend og er sannsynlig å generere sterke signaler i de kommende dagene.
- **C-med** (4,4 s): Aksjeeksempel C viser en blandet trend basert på de tre sjekkene som er nevnt i grunnlaget. Trendsjekken sammenligner aksjens kurs med gjennomsnittet de siste 50 dagene (MA50), og den gir en +1-score (+2,6 % mot MA50). Bevegelsessjekken måler dagens endring mot det vanlige daglige utslaget de siste 20 dagene. I dette tilfellet resulterer det i en -1-score (-2,2 % mot 1,4 % standardavvik). Interessesjekken vurderer dagens volum mot medianvolumet de siste 20 dagene. Resultatet er en -1-score (volum 1,80 ganger medianen). Styrkesjekken evaluerer antall positive, negative og nøytrale trender blant de tre sjekkene. I dette tilfellet er det 3 positive trender, noe som resulterer i en +1-score. Til slutt indikerer retningssjekken at trenden er blandet, noe som resulterer i en -1-score.
- **D-uten** (2,0 s): Aksjeeksempel D viser for øyeblikket ingen trend. Aksjen har beveget seg innenfor sitt vanlige daglige område de siste 20 dagene, men det er ingen signifikant endring i dag sammenlignet med dette gjennomsnittet. Interessen for aksjen er også lav, med dagens handelsvolum under gjennomsnittet. Basert på disse faktorene har aksjen ingen trend og anses for øyeblikket for å være sidelengs. Denne informasjonen er basert på de gitte grunnlagene og gir ikke investeringsråd.
- **D-med** (4,5 s): Aksjen som heter Eksempel D på Oslo Børs viser en trend på 0% sammenlignet med sitt 50-dagers glidende gjennomsnitt (MA50). Dagens endring i prisvolatilitet er også 0%, noe som er innenfor det vanlige 1,3% standardavviket. Interessenivået, som er beregnet ved å sammenligne dagens volum med medianvolumet de siste 20 dagene, er også 0%, noe som indikerer at volumet er innenfor det vanlige området.  Styrken til denne trenden er 0 av 3 sjekker, noe som indikerer at ingen av de tre komponentene i trenden - prisendring, volumendring eller pris-volum-korrelasjon - har vært sterke nok til å produsere en betydelig trend.  Basert på disse resultatene er retningen på trenden ingen. Dette betyr at det ikke er noe tydelig bevis for at prisen på aksjen vil øke eller redusere i nær fremtid. Det er viktig å merke seg at denne informasjonen ikke er en kjøps-, salgs- eller holdanbefaling. I stedet gir den en kortfattet oppsummering av den nåværende tilstanden til trenden for denne aksjen.
- **E-uten** (2,9 s): Aksjen med tickersymbol Eksempel E er for tiden i en negativ trend, som indikert av verdien -1 i grunnlaget. Dette betyr at prisen på aksjen har vært synkende sammenlignet med gjennomsnittet de siste 50 dagene. I tillegg er det ingen interesse for aksjen, som indikert av verdien 0 i grunnlaget. Imidlertid er det ett positivt aspekt ved denne aksjen, og det er at volumet er høyere enn gjennomsnittet for de siste 20 dagene. Denne kombinasjonen av negative trender og positive aspekter kan antyde at prisen på aksjen kan stabilisere seg eller til og med øke i nær fremtid. Det er imidlertid viktig å merke seg at dette bare er en regelbasert signal, og faktiske resultater kan variere.
- **E-med** (2,4 s): Aksjeeksempel E viser en negativ trend, noe som indikerer at kursen har vært konsekvent synkende sammenlignet med gjennomsnittet de siste 50 dagene. Denne trenden forsterkes ytterligere av en negativ bevegelse, som indikerer at dagens endring i pris var større enn det vanlige daglige utslaget de siste 20 dagene. I tillegg var dagens volum under gjennomsnittet, noe som ytterligere støtter den negative retningen. Imidlertid er det ingen styrke i dette tilfellet, noe som betyr at ingen av de tre sjekkene - trend, bevegelse og interesse - ga et positivt eller negativt resultat. Derfor er retningen for denne aksjen negativ.
- **Dag** (5,3 s): Basert på informasjonen som er oppgitt, var det 15 aksjer som ble handlet på Oslo Børs i løpet av handelsdagen. Av disse skilte tre aksjer seg ut med en styrke på 2 eller mer. Disse aksjene var positive, noe som indikerer at de presterte bedre enn markedet. Fem aksjer skilte seg ut i en positiv retning, noe som indikerer at de presterte bedre enn markedet. Fire aksjer skilte seg ut i en negativ retning, noe som indikerer at de presterte dårligere enn markedet. To aksjer skilte seg ut som blandet, noe som indikerer at de presterte omtrent som markedet. Fire aksjer skilte seg ikke ut i noen retning, noe som indikerer at de presterte omtrent som markedet.  I tillegg var seks av aksjene bedre enn hovedindeksen, noe som indikerer at de presterte bedre enn markedet. Hovedindeksen gikk ned i løpet av handelsdagen. Energi-, sjømat-, finans- og industrisektorene hadde også aksjer som presterte bedre enn markedet. Energi-sektoren hadde tre av sine fire aksjer som presterte bedre enn markedet, mens sjømatsektoren hadde én av sine tre aksjer som presterte bedre enn markedet. Finanssektoren hadde to av sine fire aksjer som presterte bedre enn markedet, og industrisektoren hadde én av sine fire aksjer som presterte bedre enn markedet.

#### `hf.co/ltg/normistral-7b-warm-instruct:Q4_K_M`, cpu

- **A-uten** (27,1 s): Aksjeeksempel A viser en positiv trend, noe som indikerer at aksjekursen har vært konsekvent økende over en lengre periode. I tillegg viser den et positivt momentum, noe som indikerer at dagens økning i aksjekursen er større enn det typiske daglige utslaget som har skjedd i løpet av de siste 20 dagene. Videre viser den et positivt interessevolum, noe som indikerer at dagens handelsvolum er høyere enn det typiske daglige volumet som har skjedd i løpet av de siste 20 dagene. Til slutt viser den en styrke på 3, noe som indikerer at alle tre komponentene i signalet - trend, momentum og interesse - har vist positive resultater. Derfor er aksjeeksempel A for øyeblikket i en positiv retning og kan være en lovende investeringsmulighet.
- **A-med** (15,3 s): Aksjeeksempel A viser en positiv trend, noe som indikerer at aksjekursen har økt sammenlignet med gjennomsnittet de siste 50 dagene. I tillegg viser aksjen en positiv bevegelse, noe som betyr at dagens endring i pris er større enn det vanlige daglige utslaget som er observert de siste 20 dagene. Aksjen viser også en positiv interesse, med dagens volum som er større enn medianvolumet de siste 20 dagene.  Styrken til denne signalet beregnes ved å telle antall positive, negative og blandede signaler blant de tre tilgjengelige. I dette tilfellet er det tre positive signaler, noe som resulterer i en styrke på 3.  Til slutt indikerer retningen på signalet den generelle trenden i aksjekursen. I dette tilfellet er retningen positiv, noe som indikerer at aksjekursen sannsynligvis vil fortsette å øke.
- **B-uten** (14,5 s): Aksjeeksempel B viser en negativ trend, noe som indikerer at aksjekursen har vært konsekvent synkende sammenlignet med gjennomsnittet de siste 50 dagene. I tillegg viser den en negativ bevegelse, noe som indikerer at dagens endring i aksjekursen har vært større enn det vanlige daglige utslaget, som har vært synkende de siste 20 dagene. Interesseindikatoren viser også en negativ verdi, noe som indikerer at dagens handelsvolum har vært lavere enn medianverdien de siste 20 dagene. Til slutt viser styrken til signalet en verdi på 2, noe som indikerer at to av de tre sjekkene som ble utført, ga en negativ verdi, noe som ytterligere støtter den negative retningen til signalet. Derfor er retningen til signalet for aksjeeksempel B negativ.
- **B-med** (13,4 s): Aksjeeksempel B viser en negativ trend, med en nedgang på -4,1 % sammenlignet med glidende gjennomsnitt (MA50). Dagens endring i kursen er også negativ, med en nedgang på -3,0 % sammenlignet med det vanlige daglige utslaget de siste 20 dagene. Interessenivået, som måler dagens volum sammenlignet med medianvolumet de siste 20 dagene, er negativt, med et volum på 1,12 ganger medianen. Denne aksjen har vist styrke ved at to av tre signaler (trend og interesse) har vært negative, noe som resulterer i en samlet retning på -1 (negativ).
- **C-uten** (13,3 s): Aksjeeksempel C viser et blandet signal, noe som indikerer en delt trend mellom trenden og bevegelsen. Interesseindikatoren viste også et negativt signal, noe som indikerer en nedgang i handelsvolumet. Imidlertid var styrken til signalet høy, med alle tre av de tre sjekkene som viste et positivt signal. Dette indikerer en sterk trend i favør av en bullish posisjon. Derfor, basert på dette signalet, kan det være tilrådelig å vurdere å kjøpe aksjeeksempel C. Det er imidlertid viktig å merke seg at dette bare er ett signal, og markedsforholdene kan endres raskt. Derfor anbefales det å konsultere ytterligere kilder og utføre grundig forskning før du tar investeringsbeslutninger.
- **C-med** (35,8 s): Aksjeeksempel C er en regelbasert signal for én aksje på Oslo Børs. Signalet er basert på tre nøkkelindikatorer: trenden, bevegelsen og interessen.  Trendindikatoren sammenligner aksjens pris med sitt glidende gjennomsnitt (MA50) over de siste 50 dagene. En positiv trend er indikert når prisen er høyere enn MA50, og en negativ trend er indikert når prisen er lavere enn MA50. I dette tilfellet er trenden positiv, med en +1-score.  Bevegelsesindikatoren måler dagens endring i pris sammenlignet med det vanlige daglige utslaget over de siste 20 dagene. En positiv bevegelse er indikert når prisen stiger, og en negativ bevegelse er indikert når prisen faller. I dette tilfellet er bevegelsen negativ, med en -1-score.  Interesseindikatoren måler dagens handelsvolum sammenlignet med medianvolumet over de siste 20 dagene. En positiv interesse er indikert når volumet er høyere enn medianen, og en negativ interesse er indikert når volumet er lavere enn medianen. I dette tilfellet er interessen negativ, med en -1-score.  Styrkeindikatoren teller antall positive trender blant de tre indikatorene. En styrke på 3 betyr at alle tre indikatorene ga et positivt signal. I dette tilfellet er styrken 3.  Retningindikatoren bestemmer den generelle retningen til signalet. Den kan være positiv, negativ, blandet eller ingen. I dette tilfellet er retningen blandet, noe som betyr at signalet ikke er sterkt nok til å indikere en klar retning.  Oppsummert er aksjeeksempel C et blandet signal, med en positiv trend, negativ bevegelse og negativ interesse. Styrken på 3 indikerer at dette signalet er sterkt, men retningen er blandet, noe som betyr at investorer kanskje vil vente på ytterligere bekreftelse før de tar noen avgjørelser.
- **D-uten** (7,8 s): Aksjeeksempel D viser for øyeblikket ingen trend. Aksjen har beveget seg innenfor sitt vanlige daglige område de siste 20 dagene, men det er ingen signifikant endring i dag sammenlignet med dette gjennomsnittet. Interessen for aksjen er også minimal, med dagens handelsvolum som ligger under gjennomsnittet. Basert på disse faktorene har aksjen ingen trend og anses å være i en flat eller hakkete fase.
- **D-med** (11,1 s): Aksjeeksempel D følger ikke en klar trend, ettersom kursen har beveget seg både opp og ned sammenlignet med gjennomsnittet de siste 50 dagene (MA50). Dagens endring i forhold til det vanlige daglige utslaget de siste 20 dagene er også ubetydelig, og ligger innenfor det forventede området. Interessen for aksjen er også minimal, ettersom dagens handelsvolum er under gjennomsnittet. Basert på disse faktorene tildeles Aksjeeksempel D en styrke på 0 av 3 mulige. Aksjen viser ingen klar retning, så retningen tildeles Ingen.
- **E-uten** (21,0 s): Aksjeeksempel E viser en negativ trend, noe som indikerer at kursen har vært konsekvent synkende sammenlignet med gjennomsnittet de siste 50 dagene. I tillegg viser den en nøytral bevegelse, noe som betyr at dagens endring ikke er betydelig sammenlignet med det vanlige daglige utslaget de siste 20 dagene. Interessenivået er også nøytralt, med dagens handelsvolum som samsvarer med medianvolumet de siste 20 dagene.  Styrken til denne regelen er indikert av styrken, som er 1 i dette tilfellet. Styrke måler antall positive, negative eller nøytrale signaler blant de tre faktorene som vurderes. Når styrken er 1, indikerer det at alle tre faktorene viser et negativt signal.  Retningen til denne regelen er negativ, noe som betyr at basert på de nåværende markedsforholdene, er det sannsynlig at aksjekursen vil fortsette å synke. Denne regelen er basert på analysen av historiske data og gir innsikt i potensielle fremtidige prisbevegelser. Det er imidlertid viktig å merke seg at tidligere resultater ikke er en garanti for fremtidige resultater, og investorer bør alltid gjøre sin egen forskning og konsultere en finansiell rådgiver før de tar investeringsbeslutninger.
- **E-med** (12,6 s): Aksjeeksempel E viser en negativ trend, noe som betyr at kursen har gått ned sammenlignet med gjennomsnittet de siste 50 dagene. Denne trenden er betydelig, ettersom den er -2,9 % mot MA50. I tillegg er det ingen interesse for aksjen, noe som betyr at dagens volum er under gjennomsnittet for de siste 20 dagene. Imidlertid er det ett positivt aspekt ved denne aksjen, og det er at styrken er 1. Dette indikerer at det er minst én av de tre sjekkene som ble utført på aksjen, som ga et positivt resultat. Til slutt er retningen for denne aksjen negativ.
- **Dag** (23,3 s): Basert på informasjonen som er oppgitt, var det 15 aksjer som ble handlet på Oslo Børs i løpet av handelsdagen. Av disse skilte tre aksjer seg ut med en styrke på 2 eller mer, noe som indikerer et sterkt handelsvolum. Tre aksjer hadde en positiv retning, noe som betyr at de presterte bedre enn markedet som helhet. På den annen side hadde fire aksjer en negativ retning, noe som betyr at de presterte dårligere enn markedet. To aksjer hadde en blandet retning, noe som betyr at de presterte omtrent som markedet. Til slutt hadde fire aksjer ingen retning, noe som betyr at de ikke presterte bedre eller dårligere enn markedet. I tillegg hadde seks aksjer bedre resultater enn hovedindeksen, noe som indikerer at de presterte bedre enn markedet som helhet. Hovedindeksen gikk ned i løpet av handelsdagen. Energi-, sjømat-, finans- og industrisektorene hadde varierende resultater. Energi- og industrisektorene hadde tre aksjer hver som presterte bedre enn markedet, mens sjømat- og finanssektorene hadde en aksje hver som presterte bedre enn markedet.

---

## 20. Sjømat-fem i samme vindu, og alle 65 rangert (2026-10-05)

**Metode.** Som i §15–§18: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Symbolene er de
fem fra §13, som §18 sa ikke var med fordi vinduet der var et annet. Målingen ble
kjørt 05.10, etter den daglige hentingen, med de 5 kallene som var
igjen, etter Marians beslutning kl. 22:11.

**Kostnad.** 5 kall, tatt av dagskvoten 05.10. Før målingen sto `apiRequests` på
15 for 2026-10-05, etter den daglige hentingen. Etter første kall sto den på 16
med `extraLimit` uendret på 463. Etter målingen er `apiRequests` 20 og
`extraLimit` fortsatt 463. Ingen kall feilet, og ingen symboler var tomme.

**Rådata.** `data/raa/maaling-raa-2026-10-05.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 65 |
|---|---|---:|---:|---|---|---:|
| BAKKA | Bakkafrost | 67 | 36,2 MNOK | Ja | Ja | 32 |
| LSG | Lerøy Seafood Group | 67 | 17,5 MNOK | Nei | Nei | 45 |
| AUSS | Austevoll Seafood | 67 | 9,7 MNOK | Nei | Nei | 50 |
| GSF | Grieg Seafood | 67 | 6,7 MNOK | Nei | Nei | 57 |
| SALME | Salmon Evolution | 67 | 2,5 MNOK | Nei | Nei | 65 |

Plassen er regnet mot de 60 medianene i rangeringen i §18, som er i samme vindu.
Ingen av de fem har samme median som en av de 60. Med de fem er 36 av de 65 over
32 MNOK, og 39 er over 25 MNOK. Bakkafrost er den eneste av de fem over begge.

I §13, med vinduet 2026-06-30 til 2026-09-30, var tallene 36,7, 18,3, 9,7, 6,7 og
2,6 MNOK. Svaret på kriteriet i §3 er det samme i begge vinduene.

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 21. Fem til fra rådets liste, og alle 70 rangert (2026-10-06)

**Metode.** Som i §18 og §20: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt 06.10, etter den daglige hentingen, med de 5 kallene som var igjen.

De fem er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten dem som alt er målt. Rådet har lista og trakk fra de 65
i §15–§20, og plassen på lista står i tabellen. B-aksjer er hoppet over, så
ODFB på plass 68 er ikke med. Lista finnes ikke i repoet. Markedsverdien er bare
brukt som en rekkefølge for målingen, og er ikke et tall appen bruker.

**Kostnad.** 5 kall, tatt av dagskvoten 06.10. Før målingen sto `apiRequests` på
15 for 2026-10-06, etter den daglige hentingen. Etter første kall sto den på 16
med `extraLimit` uendret på 463. Etter målingen er `apiRequests` 20 og
`extraLimit` fortsatt 463. Ingen kall feilet, og ingen symboler var tomme.

**Rådata.** `data/raa/maaling-raa-2026-10-06.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 70 |
|---|---|---:|---:|---:|---|---|---:|
| AKBM | Aker BioMarine | 65 | 67 | 0,9 MNOK | Nei | Nei | 69 |
| BONHR | Bonheur | 66 | 67 | 3,6 MNOK | Nei | Nei | 65 |
| ODF | Odfjell SE | 67 | 67 | 5,2 MNOK | Nei | Nei | 60 |
| AFK | Arendals Fossekompani | 69 | 67 | 0,6 MNOK | Nei | Nei | 70 |
| NORBT | Norbit | 70 | 67 | 22,8 MNOK | Nei | Nei | 42 |

Alle fem har 67 handelsdager, fra 2026-07-02 til 2026-10-02. Ingen av de fem er
over 25 MNOK. Med de fem er fortsatt 36 av de 70 over 32 MNOK, og 39 over
25 MNOK.

### Alle 70, rangert

De 60 fra §18, de 5 fra §20 og de 5 over, alle i samme vindu. Tallene for de 65
er regnet på nytt fra de lokale råfilene og er de samme som i §18 og §20. Ingen
av de ti fra §20 og §21 er i OBX (se §18). Der to aksjer har samme avrundede
median, står den med høyest uavrundet median først.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 33 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 34 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 35 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 36 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 37 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 38 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 39 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 40 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 41 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 42 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 43 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 44 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 45 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 46 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 47 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 48 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 49 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 50 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 51 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 52 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 53 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 54 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 55 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 56 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 57 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 58 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 59 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 60 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 61 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 62 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 63 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 64 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 65 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 66 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 67 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 68 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 69 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 70 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |

*Rettet 2026-10-06:* to navn fikk komma i stedet for punktum da desimaltegnene ble gjort om. Her sto `| 28 | CMBTO | CMB,TECH | 47,6 | Nei | Nei | §16 |` og `| 56 | WWI | Wilh, Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |`. Navnene er nå som i §16–§20. Ingen andre navn eller tall i §21 hadde samme feil.

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

---

## 22. Er kveldens rad endelig? (2026-10-07)

**Formål.** Svare på setningen i §12: «Om raden for 24.09 er endelig, viser
først neste henting.» Det trengs nå fordi interesse ga 0 utslag på 60
aksjedager (02.10, 05.10, 06.10 og 07.10), mot 14,9 % utslag i §7.4
(8,0 % +1 og 6,9 % −1 over 199 dager). Er dagens volum ikke ferdig når vi
henter, slår interesse sjeldnere ut enn den skal.

**Kostnad.** 0 kall. Bare kursfilene i `data/raa/` er lest, og basen er ikke
lest.

**Metode.** De ti kursfilene `kurser-raa-*.json` fra 22.09 til 07.10 er tatt i
datorekkefølge, to og to, så det blir ni par. For hvert par er siste rad i den
første fila sammenlignet med raden for samme dato i den neste, for alle 15
aksjene. Interesse er regnet for datoen med `beregn_signal` i
`signalberegning.py`, slik appen gjør, én gang med serien fra den første fila og
én gang med serien fra den neste, kuttet ved samme dato. Seriene er lest med
`SnapshotLeser`. Det nederste paret (07.10 mot 08.10) kan først måles etter
neste henting. Bare antall og forholdstall er ført her (regel 16).

| Fila | Hentet (norsk tid) | Dato | Annet `volume` | Annen `close` | Annen `adjusted_close` | `volume` ny/gammel: minst / median / størst | Interesse skifter |
|---|---|---|---:|---:|---:|---|---:|
| `kurser-raa-2026-09-22.json` | 22.09 10:33 | 2026-09-21 | 1 av 15 | 0 | 0 | 0,9919 / 1,0000 / 1,0000 | 0 |
| `kurser-raa-2026-09-23.json` | 23.09 19:04 | 2026-09-22 | 0 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0000 | 0 |
| `kurser-raa-2026-09-24.json` | 24.09 21:31 | 2026-09-24 | 1 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0004 | 0 |
| `kurser-raa-2026-09-29.json` | 29.09 22:27 | 2026-09-29 | 0 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0000 | 0 |
| `kurser-raa-2026-09-30.json` | 30.09 22:09 | 2026-09-30 | 1 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0008 | 0 |
| `kurser-raa-2026-10-01.json` | 01.10 23:13 | 2026-10-01 | 0 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0000 | 0 |
| `kurser-raa-2026-10-02.json` | 02.10 22:39 | 2026-10-02 | 3 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0280 | 0 |
| `kurser-raa-2026-10-05.json` | 05.10 22:09 | 2026-10-05 | 2 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0693 | 0 |
| `kurser-raa-2026-10-06.json` | 06.10 22:17 | 2026-10-06 | 0 av 15 | 0 | 0 | 1,0000 / 1,0000 / 1,0000 | 0 |

De to første filene ble hentet før dagens rad var kommet. Siste rad er derfor
dagen før, og den raden var en dag gammel da den ble hentet. Fra 24.09 er siste
rad dagens.

Volumet endret seg for disse, med forholdet ny/gammel:

| Fila | Symbol | Dato | Ny/gammel |
|---|---|---|---:|
| `kurser-raa-2026-09-22.json` | MOWI | 2026-09-21 | 0,9919 |
| `kurser-raa-2026-09-24.json` | AKRBP | 2026-09-24 | 1,0004 |
| `kurser-raa-2026-09-30.json` | MOWI | 2026-09-30 | 1,0008 |
| `kurser-raa-2026-10-02.json` | NHY | 2026-10-02 | 1,0233 |
| `kurser-raa-2026-10-02.json` | MOWI | 2026-10-02 | 1,0280 |
| `kurser-raa-2026-10-02.json` | ORK | 2026-10-02 | 1,0137 |
| `kurser-raa-2026-10-05.json` | VAR | 2026-10-05 | 1,0693 |
| `kurser-raa-2026-10-05.json` | ORK | 2026-10-05 | 1,0116 |

**Interesse.** 0 av 135 rader skifter verdi på interesse mellom den første og
den neste fila.

For å se hvor nær terskelen dagene var, er volumforholdet regnet for alle 15 på
hver av de fire dagene uten utslag, fra fila for dagen. Ingen er over 1,5×.
Det største forholdet var 1,28 (NHY) 02.10, 1,30 (FRO) 05.10, 1,21 (GJF) 06.10
og 1,40 (YAR) 07.10. Den største revisjonen i tabellen, 6,9 %, ville ikke løftet
noen av disse over 1,5×.

**Konklusjon.**

- **`close` og `adjusted_close` er endelige når vi henter etter kl. 22.** Ingen
  av de 90 radene fra de seks hentingene etter kl. 22 er endret dagen etter.
- **`volume` er nesten endelig.** 6 av de 90 radene fikk et høyere volum dagen
  etter, med 0,08 % til 6,9 %. Ingen fikk lavere volum. Det eneste fallet,
  MOWI med 0,9919, var en rad som var en dag gammel da den ble hentet kl. 10:33
  22.09.
- **For interesse betyr det lite.** Ingen verdi på interesse skifter. De 0
  utslagene på 60 aksjedager skyldes ikke et volum som ikke er ferdig: det
  største forholdet på de fire dagene var 1,40, og terskelen er 1,5×.
  Volumforholdet som lagres i `vurdering`, kan likevel være noen prosent for
  lavt. En aksje med forhold mellom om lag 1,40 og 1,5 kan da slå ut dagen
  etter, men ikke i den lagrede vurderingen.
- **Ingen endring trengs nå, verken i koden eller i hentetidspunktet.** Det som
  er åpent, er hvorfor fire dager på rad har gitt 0 utslag mot 14,9 % i §7.4.
  Målingen her sier bare at årsaken ikke er hentetidspunktet. Paret 07.10 mot
  08.10 måles etter neste henting.

*Lagt til 2026-10-07 kl. 23:02:* er det rolige dager? Ja, men ikke uvanlig rolige.
Interesse er regnet med `beregn_signal` i `signalberegning.py`, slik appen gjør,
for hver dag i `kurser-raa-2026-10-07.json` der signalet kan regnes. Det første
er dag 51 i serien, og det gir 200 dager fra 2025-12-17 til 2026-10-07 og 3 000
aksjedager for de 15. Vinduet overlapper §7.4 (2025-12-01 til 2026-09-18), men er
ikke det samme.

| Periode | Dager | +1 | −1 | Utslag i alt |
|---|---:|---:|---:|---:|
| §7.4 (199 dager) | 199 | 8,0 % | 6,9 % | 14,9 % |
| Hele fila | 200 | 7,6 % | 6,9 % | 14,5 % |
| 2025-12 (fra 17.12) | 7 | 12,4 % | 3,8 % | 16,2 % |
| 2026-01 | 21 | 14,3 % | 8,9 % | 23,2 % |
| 2026-02 | 20 | 9,7 % | 5,0 % | 14,7 % |
| 2026-03 | 22 | 13,6 % | 9,4 % | 23,0 % |
| 2026-04 | 19 | 2,1 % | 5,3 % | 7,4 % |
| 2026-05 | 18 | 4,8 % | 12,6 % | 17,4 % |
| 2026-06 | 22 | 5,8 % | 7,0 % | 12,7 % |
| 2026-07 | 23 | 3,5 % | 4,1 % | 7,5 % |
| 2026-08 | 21 | 10,5 % | 5,7 % | 16,2 % |
| 2026-09 | 22 | 4,2 % | 6,7 % | 10,9 % |
| 2026-10 (til 07.10) | 5 | 0,0 % | 2,7 % | 2,7 % |
| Siste 20 børsdager (10.09–07.10) | 20 | 3,0 % | 6,3 % | 9,3 % |

**43 av de 200 dagene** (21,5 %) hadde 0 utslag på interesse for alle 15. Slike
dager kom i 26 perioder: 15 på én dag, 7 på to dager, 2 på tre dager og 2 på fire
dager. De lengste var 2026-04-13 til 2026-04-16 og 2026-10-02 til 2026-10-07, fire
børsdager hver. Deretter kom 2026-03-24 til 2026-03-26 og 2026-07-03 til
2026-07-07, tre børsdager hver.

Svaret er at de fire dagene uten utslag er rolige dager, ikke en feil. Over hele
fila slår interesse ut like ofte som i §7.4 (14,5 % mot 14,9 %), og andelen
varierer mye fra måned til måned, fra 7,4 % i april til 23,2 % i januar. De siste
20 børsdagene ligger lavt, på 9,3 %, og fire dager på rad med 0 utslag har
skjedd før, i april. Utslagene samler seg på noen få dager: 18.09 hadde 13 av 15,
mens 16 av de andre 19 dagene i det samme vinduet hadde 0 eller 1. Det trengs
ingen endring i koden.

---

## 23. Fem til fra rådets liste, og alle 75 rangert (2026-10-07)

**Metode.** Som i §21: ett `/api/eod`-kall per symbol, med `from=2026-07-02` og
`to=2026-10-02`, samme vindu. Omsetning regnes som `volume × close` per
handelsdag, og medianen tas over perioden. Målingen ble kjørt 07.10, etter den
daglige hentingen, med de 5 kallene som var igjen.

De fem er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 70 som alt er målt. Plassen på lista står i tabellen.
B-aksjer er hoppet over, som ODFB i §21. Lista finnes ikke i repoet.
Markedsverdien er bare brukt som en rekkefølge for målingen, og er ikke et tall
appen bruker.

**Kostnad.** 5 kall, tatt av dagskvoten 07.10. Før målingen sto `apiRequests` på
15 for 2026-10-07, etter den daglige hentingen. Etter første kall sto den på 16
med `extraLimit` uendret på 463. Etter målingen er `apiRequests` 20 og
`extraLimit` fortsatt 463. Ingen kall feilet, og ingen symboler var tomme.

**Rådata.** `data/raa/maaling-raa-2026-10-07.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 75 |
|---|---|---:|---:|---:|---|---|---:|
| ELO | Elopak | 71 | 67 | 7,0 MNOK | Nei | Nei | 61 |
| B2I | B2 Impact | 72 | 67 | 10,1 MNOK | Nei | Nei | 52 |
| SNTIA | Sentia | 73 | 67 | 5,9 MNOK | Nei | Nei | 63 |
| SATS | Sats | 74 | 67 | 11,6 MNOK | Nei | Nei | 51 |
| HSHP | Himalaya Shipping | 75 | 67 | 22,1 MNOK | Nei | Nei | 43 |

Alle fem har 67 handelsdager, fra 2026-07-02 til 2026-10-02. Ingen av de fem er
over 25 MNOK. Med de fem er fortsatt 36 av de 75 over 32 MNOK, og 39 over
25 MNOK.

### Alle 75, rangert

De 70 fra §21 og de 5 over, alle i samme vindu. Tallene for de 70 er regnet på
nytt fra de lokale råfilene og er de samme som i §21, i samme rekkefølge. Ingen
av de fem over er i OBX, fordi alle 25 i OBX er blant de 40 i §17 (se §18). Der
to aksjer har samme avrundede median, står den med høyest uavrundet median
først.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 33 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 34 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 35 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 36 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 37 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 38 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 39 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 40 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 41 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 42 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 43 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 44 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 45 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 46 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 47 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 48 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 49 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 50 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 51 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 52 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 53 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 54 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 55 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 56 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 57 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 58 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 59 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 60 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 61 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 62 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 63 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 64 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 65 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 66 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 67 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 68 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 69 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 70 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 71 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 72 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 73 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 74 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 75 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 24. Fem til fra rådets liste, og alle 80 rangert (2026-10-08)

**Metode.** Som i §23: ett `/api/eod`-kall per symbol, med `from=2026-07-02` og
`to=2026-10-02`, samme vindu. Omsetning regnes som `volume × close` per
handelsdag, og medianen tas over perioden. Målingen ble kjørt 08.10, etter den
daglige hentingen, med de 5 kallene som var igjen.

De fem er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 75 som alt er målt. Plassen på lista står i tabellen.
B-aksjer er hoppet over, som ODFB i §21. Lista finnes ikke i repoet.
Markedsverdien er bare brukt som en rekkefølge for målingen, og er ikke et tall
appen bruker.

**Kostnad.** 5 kall, tatt av dagskvoten 08.10. Før målingen sto `apiRequests` på
15 for 2026-10-08, etter den daglige hentingen. Etter første kall sto den på 16
med `extraLimit` uendret på 463. Etter målingen er `apiRequests` 20 og
`extraLimit` fortsatt 463. Ingen kall feilet, og ingen symboler var tomme.

**Rådata.** `data/raa/maaling-raa-2026-10-08.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 80 |
|---|---|---:|---:|---:|---|---|---:|
| PLSV | Paratus Energy Services | 76 | 67 | 7,7 MNOK | Nei | Nei | 62 |
| PEXIP | Pexip | 77 | 67 | 8,6 MNOK | Nei | Nei | 59 |
| BWO | BW Offshore | 78 | 67 | 3,2 MNOK | Nei | Nei | 76 |
| RING | SpareBank 1 Ringerike Hadeland | 79 | 67 | 0,2 MNOK | Nei | Nei | 80 |
| LINK | LINK Mobility | 80 | 67 | 16,7 MNOK | Nei | Nei | 48 |

Alle fem har 67 handelsdager, fra 2026-07-02 til 2026-10-02. Ingen av de fem er
over 25 MNOK. Med de fem er fortsatt 36 av de 80 over 32 MNOK, og 39 over
25 MNOK.

### Alle 80, rangert

De 75 fra §23 og de 5 over, alle i samme vindu. Tallene for de 75 er regnet på
nytt fra de lokale råfilene og er de samme som i §23, i samme rekkefølge. Ingen
av de fem over er i OBX, fordi alle 25 i OBX er blant de 40 i §17 (se §18). Der
to aksjer har samme avrundede median, står den med høyest uavrundet median
først.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 33 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 34 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 35 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 36 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 37 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 38 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 39 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 40 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 41 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 42 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 43 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 44 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 45 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 46 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 47 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 48 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 49 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 50 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 51 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 52 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 53 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 54 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 55 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 56 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 57 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 58 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 59 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 60 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 61 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 62 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 63 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 64 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 65 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 66 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 67 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 68 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 69 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 70 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 71 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 72 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 73 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 74 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 75 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 76 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 77 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 78 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 79 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 80 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 25. Håndkontroll av første utslag på interesse (2026-10-08)

**Hvorfor.** Vurderingen for 2026-10-08 har det første utslaget på interesse
siden de lagrede vurderingene begynte 02.10. De 60 radene for 02.10, 05.10,
06.10 og 07.10 har alle interesse 0, og 14 av de 15 for 08.10 også.

**Metode.** Raden ble lest fra `vurdering` i `data/db/ose.db`, bare feltene
`interesse`, `volumforhold`, `styrke` og `retning`. Det samme ble så regnet for
hånd fra `data/raa/kurser-raa-2026-10-08.json`, kveldens henting 08.10, med et
eget lite skript som ikke importerer noe fra `src/`: dagens volum delt på
medianen av volumet de 20 handelsdagene før, og om forholdet er over 1,5.
Fortegnet er retningen på dagens endring i `adjusted_close` fra forrige
handelsdag. Fila finnes **bare lokalt** og er ikke sporet i git. Bare tallene
under er regnet ut og ført her.

**Kostnad.** 0 kall.

| | Raden i basen | For hånd |
|---|---|---|
| Symbol | TEL | TEL |
| Interesse | -1 | -1 |
| Volumforhold | 1,53 | 1,53 |
| Over 1,5 | Ja | Ja |
| Vindu, 20 handelsdager | | 2026-09-10 til 2026-10-07 |
| Dagens endring | | ned, fra 2026-10-07 |
| Styrke og retning | 2, Negativ | |

**Resultat.** Regnestykket for hånd ga samme svar som koden: forholdet er det
samme også uavrundet, det er over 1,5, og dagens endring er ned, så interesse er
-1. Utslaget er riktig regnet.

Kveldsraden kan få litt høyere volum dagen etter (§22: 6 av 90 rader fikk
0,08 % til 6,9 % mer, og ingen fikk mindre). Vinduet på 20 dager før er ferdig,
så et høyere volum for 08.10 kan bare gjøre forholdet større og utslaget
sterkere, ikke ta det bort. Vurderingen som er lagret, endres ikke (`AD-7`).

## 26. Fem til fra rådets liste, og alle 85 rangert (2026-10-09)

**Metode.** Som i §24: ett `/api/eod`-kall per symbol, med `from=2026-07-02` og
`to=2026-10-02`, samme vindu. Omsetning regnes som `volume × close` per
handelsdag, og medianen tas over perioden. Målingen ble kjørt 09.10, etter den
daglige hentingen, med de 5 kallene som var igjen.

De fem er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 80 som alt er målt. Plassen på lista står i tabellen.
B-aksjer er hoppet over, som ODFB i §21. Lista finnes ikke i repoet.
Markedsverdien er bare brukt som en rekkefølge for målingen, og er ikke et tall
appen bruker.

**Kostnad.** 5 kall, tatt av dagskvoten 09.10. Før målingen sto `apiRequests` på
15 for 2026-10-09, etter den daglige hentingen. Etter første kall sto den på 16
med `extraLimit` uendret på 463. Etter målingen er `apiRequests` 20 og
`extraLimit` fortsatt 463. Ingen kall feilet, og ingen symboler var tomme.

**Rådata.** `data/raa/maaling-raa-2026-10-09.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 85 |
|---|---|---:|---:|---:|---|---|---:|
| KCC | Klaveness Combination Carriers | 81 | 67 | 5,1 MNOK | Nei | Nei | 71 |
| SOFF | Solstad Offshore | 82 | 67 | 6,3 MNOK | Nei | Nei | 67 |
| SOAG | SpareBank 1 Østfold Akershus | 83 | 67 | 0,1 MNOK | Nei | Nei | 85 |
| MORG | Sparebanken Møre | 84 | 67 | 1,0 MNOK | Nei | Nei | 81 |
| ENH | SED Energy Holdings | 85 | 67 | 16,9 MNOK | Nei | Nei | 48 |

Alle fem har 67 handelsdager, fra 2026-07-02 til 2026-10-02. Ingen av de fem er
over 25 MNOK. Med de fem er fortsatt 36 av de 85 over 32 MNOK, og 39 over
25 MNOK.

### Alle 85, rangert

De 80 fra §24 og de 5 over, alle i samme vindu. Tallene for de 80 er regnet på
nytt fra de lokale råfilene og er de samme som i §24, i samme rekkefølge. Ingen
av de fem over er i OBX, fordi alle 25 i OBX er blant de 40 i §17 (se §18). Der
to aksjer har samme avrundede median, står den med høyest uavrundet median
først.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 33 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 34 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 35 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 36 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 37 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 38 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 39 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 40 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 41 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 42 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 43 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 44 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 45 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 46 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 47 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 48 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 49 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 50 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 51 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 52 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 53 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 54 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 55 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 56 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 57 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 58 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 59 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 60 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 61 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 62 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 63 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 64 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 65 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 66 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 67 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 68 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 69 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 70 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 71 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 72 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 73 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 74 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 75 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 76 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 77 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 78 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 79 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 80 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 81 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 82 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 83 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 84 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 85 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 27. Lørdagsmåling: 20 til fra rådets liste, og alle 104 rangert (2026-10-10)

**Metode.** Som i §26: ett `/api/eod`-kall per symbol, med `from=2026-07-02` og
`to=2026-10-02`, samme vindu. Omsetning regnes som `volume × close` per
handelsdag, og medianen tas over perioden. Målingen ble kjørt lørdag 10.10, da
børsen var stengt og det ikke var noen henting, med alle 20 kallene i
dagskvoten (Marians beslutning 02.10 kl. 23:26, se §16). Bonuskvoten er ikke
brukt.

De 20 er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 85 som alt er målt. Plassen på lista står i tabellen.
Lista finnes ikke i repoet. Markedsverdien er bare brukt som en rekkefølge for
målingen, og er ikke et tall appen bruker.

**Kostnad.** 20 kall, tatt av dagskvoten 10.10. Før målingen sto `apiRequests`
på 20 med `apiRequestsDate` 2026-10-09, altså 0 brukt i dag i GMT, og
`extraLimit` på 463. Etter første kall sto den på 1 for 2026-10-10, med
`extraLimit` uendret på 463. Etter målingen er `apiRequests` 20 og `extraLimit`
fortsatt 463. Ingen kall feilet. SHLF (Shelf Drilling) ga ingen rader og er
ført som tom. Den er ikke prøvd igjen, og ingen annen ticker er prøvd (AD-15).

*Lagt til 2026-10-13:* grunnen står i refleksjonsloggen 10.10: Shelf Drilling ble slått sammen med et annet selskap i 2025 og handles ikke lenger i Oslo, og lista fra 02.10 var ikke oppdatert. Rådet skulle føre det i §28 (10.10), men det kom ikke med.

**Rådata.** `data/raa/maaling-raa-2026-10-10.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 104 |
|---|---|---:|---:|---:|---|---|---:|
| GKP | Gulf Keystone Petroleum | 86 | 67 | 0,0 MNOK | Nei | Nei | 104 |
| ENDUR | Endúr | 87 | 67 | 9,6 MNOK | Nei | Nei | 62 |
| AKVA | AKVA group | 88 | 67 | 0,3 MNOK | Nei | Nei | 100 |
| ZAP | Zaptec | 89 | 67 | 17,3 MNOK | Nei | Nei | 49 |
| ELMRA | Elmera Group | 90 | 67 | 8,0 MNOK | Nei | Nei | 69 |
| SMOP | Smartoptics | 91 | 67 | 7,3 MNOK | Nei | Nei | 71 |
| KID | Kid | 92 | 67 | 3,8 MNOK | Nei | Nei | 86 |
| HELG | SpareBank 1 Helgeland | 93 | 67 | 0,2 MNOK | Nei | Nei | 101 |
| BOUV | Bouvet | 94 | 67 | 4,5 MNOK | Nei | Nei | 84 |
| BEWI | BEWI | 95 | 67 | 1,4 MNOK | Nei | Nei | 95 |
| SHLF | Shelf Drilling | 96 | 0 | – | – | – | – |
| SEA1 | Sea1 Offshore | 97 | 67 | 3,3 MNOK | Nei | Nei | 91 |
| MAS | Måsøval | 98 | 67 | 0,4 MNOK | Nei | Nei | 99 |
| NAPA | Napatech | 99 | 67 | 10,3 MNOK | Nei | Nei | 58 |
| NSKOG | Norske Skog | 100 | 67 | 10,9 MNOK | Nei | Nei | 57 |
| MEDI | Medistim | 101 | 67 | 2,4 MNOK | Nei | Nei | 94 |
| PARB | Pareto Bank | 102 | 67 | 3,6 MNOK | Nei | Nei | 87 |
| MORLD | Moreld | 103 | 67 | 5,0 MNOK | Nei | Nei | 80 |
| PEN | Panoro Energy | 104 | 67 | 17,5 MNOK | Nei | Nei | 48 |
| HEX | Hexagon Composites | 105 | 67 | 16,2 MNOK | Nei | Nei | 52 |

De 19 med rader har alle 67 handelsdager, fra 2026-07-02 til 2026-10-02, og
volum alle dagene. GKP har en median under 0,05 MNOK, og står derfor som 0,0.
Ingen av de 19 er over 25 MNOK. Med de 19 er fortsatt 36 av de 104 over
32 MNOK, og 39 over 25 MNOK.

### Alle 104, rangert

De 85 fra §26 og de 19 over, alle i samme vindu. Tallene for de 85 er regnet på
nytt fra de lokale råfilene og er de samme som i §26, i samme rekkefølge. Ingen
av de 19 over er i OBX, fordi alle 25 i OBX er blant de 40 i §17 (se §18). Der
to aksjer har samme avrundede median, står den med høyest uavrundet median
først.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 33 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 34 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 35 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 36 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 37 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 38 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 39 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 40 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 41 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 42 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 43 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 44 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 45 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 46 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 47 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 48 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 49 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 50 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 51 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 52 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 53 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 54 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 55 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 56 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 57 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 58 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 59 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 60 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 61 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 62 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 63 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 64 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 65 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 66 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 67 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 68 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 69 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 70 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 71 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 72 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 73 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 74 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 75 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 76 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 77 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 78 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 79 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 80 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 81 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 82 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 83 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 84 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 85 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 86 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 87 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 88 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 89 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 90 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 91 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 92 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 93 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 94 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 95 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 96 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 97 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 98 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 99 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 100 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 101 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 102 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 103 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 104 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 28. Fem til med kallene som var igjen etter hentingen, og alle 109 rangert (2026-10-12)

**Metode.** Som i §26 og §27: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt mandag 12.10, etter den daglige hentingen, som fikk dagens kurs for alle
15 aksjene. Den brukte de 5 kallene som var igjen av dagskvoten, så ingen kall
var igjen i dag etter målingen (NFR-01, tillegget 02.10, og FR-413). Marian sa ja
til dem. Bonuskvoten er ikke brukt (NFR-01, tillegget 08.10).

De 5 er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 105 som alt er prøvd. Plassen på lista står i
tabellen. Lista finnes ikke i repoet. Markedsverdien er bare brukt som en
rekkefølge for målingen, og er ikke et tall appen bruker.

**Kostnad.** 5 kall, tatt av dagskvoten 12.10. Før målingen sto `apiRequests`
på 15 for 2026-10-12, etter kveldens henting, og `extraLimit` på 463. Etter
første kall sto den på 16, med `extraLimit` uendret på 463. Etter målingen er
`apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall feilet, og alle 5 ga
rader.

**Rådata.** `data/raa/maaling-raa-2026-10-12.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 109 |
|---|---|---:|---:|---:|---|---|---:|
| OKEA | OKEA | 106 | 67 | 10,1 MNOK | Nei | Nei | 60 |
| MULTI | Multiconsult | 107 | 67 | 0,7 MNOK | Nei | Nei | 101 |
| SNM | ShaMaran Petroleum | 108 | 67 | 0,3 MNOK | Nei | Nei | 104 |
| CLOUD | Cloudberry Clean Energy | 109 | 67 | 1,7 MNOK | Nei | Nei | 97 |
| NEL | Nel | 110 | 67 | 4,1 MNOK | Nei | Nei | 87 |

Alle 5 har 67 handelsdager, fra 2026-07-02 til 2026-10-02, og volum alle
dagene. Ingen av dem er over 25 MNOK. Med de 5 er fortsatt 36 av de 109 over
32 MNOK, og 39 over 25 MNOK.

### Alle 109, rangert

De 104 fra §27 og de 5 over, alle i samme vindu. Tallene for de 104 er regnet på
nytt fra de lokale råfilene og er de samme som i §27, i samme rekkefølge. Ingen
av de 5 over er i OBX, fordi alle 25 i OBX er blant de 40 i §17 (se §18). Der
to aksjer har samme avrundede median, står den med høyest uavrundet median
først: B2I står foran OKEA, og SNM foran AKVA.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 33 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 34 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 35 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 36 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 37 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 38 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 39 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 40 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 41 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 42 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 43 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 44 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 45 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 46 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 47 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 48 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 49 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 50 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 51 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 52 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 53 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 54 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 55 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 56 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 57 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 58 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 59 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 60 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 61 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 62 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 63 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 64 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 65 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 66 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 67 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 68 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 69 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 70 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 71 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 72 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 73 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 74 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 75 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 76 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 77 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 78 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 79 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 80 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 81 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 82 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 83 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 84 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 85 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 86 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 87 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 88 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 89 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 90 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 91 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 92 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 93 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 94 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 95 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 96 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 97 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 98 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 99 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 100 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 101 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 102 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 103 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 104 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 105 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 106 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 107 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 108 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 109 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 29. Fem til med kallene som var igjen etter hentingen, og alle 114 rangert (2026-10-14)

**Metode.** Som i §26–§28: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt onsdag 14.10 kl. 22:20, etter den daglige hentingen, som fikk dagens kurs
for alle 15 aksjene. Den brukte de 5 kallene som var igjen av dagskvoten 14.10
i GMT, så ingen kall var igjen i dag etter målingen (NFR-01, tillegget 02.10,
og FR-413). Gruppen sa ja til dem. Bonuskvoten er ikke brukt (NFR-01,
tillegget 08.10).

De 5 er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 110 som alt er prøvd. Plassen på lista står i
tabellen. Lista finnes ikke i repoet. Markedsverdien er bare brukt som en
rekkefølge for målingen, og er ikke et tall appen bruker.

**Kostnad.** 5 kall, tatt av dagskvoten 14.10. Før målingen sto `apiRequests`
på 15 for 2026-10-14, etter kveldens henting, og `extraLimit` på 463. Etter
første kall sto den på 16, med `extraLimit` uendret på 463. Etter målingen er
`apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall feilet, og alle 5 ga
rader.

**Rådata.** `data/raa/maaling-raa-2026-10-14.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 114 |
|---|---|---:|---:|---:|---|---|---:|
| ACR | Axactor | 111 | 67 | 2,6 MNOK | Nei | Nei | 96 |
| CAMBI | Cambi | 112 | 67 | 0,4 MNOK | Nei | Nei | 108 |
| ABG | ABG Sundal Collier | 113 | 67 | 1,7 MNOK | Nei | Nei | 101 |
| VTURA | Ventura Offshore | 114 | 67 | 2,7 MNOK | Nei | Nei | 95 |
| BOHUS | Bohus | 115 | 67 | 2,2 MNOK | Nei | Nei | 99 |

Alle 5 har 67 handelsdager, fra 2026-07-02 til 2026-10-02, og volum alle
dagene. Ingen av dem er over 25 MNOK. Med de 5 er fortsatt 36 av de 114 over
32 MNOK, og 39 over 25 MNOK.

### Alle 114, rangert

De 109 fra §28 og de 5 over, alle i samme vindu. Tallene for de 109 er regnet på
nytt fra de lokale råfilene og er de samme som i §28, i samme rekkefølge. Ingen
av de 5 over er i OBX, fordi alle 25 i OBX er blant de 40 i §17 (se §18). Der
to aksjer har samme avrundede median, står den med høyest uavrundet median
først: B2I står foran OKEA, CLOUD foran ABG, MAS foran CAMBI og SNM foran AKVA.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 30 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 31 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 32 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 33 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 34 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 35 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 36 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 37 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 38 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 39 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 40 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 41 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 42 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 43 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 44 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 45 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 46 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 47 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 48 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 49 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 50 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 51 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 52 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 53 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 54 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 55 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 56 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 57 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 58 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 59 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 60 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 61 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 62 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 63 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 64 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 65 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 66 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 67 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 68 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 69 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 70 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 71 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 72 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 73 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 74 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 75 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 76 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 77 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 78 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 79 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 80 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 81 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 82 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 83 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 84 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 85 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 86 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 87 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 88 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 89 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 90 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 91 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 92 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 93 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 94 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 95 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 96 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 97 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 98 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 99 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 100 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 101 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 102 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 103 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 104 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 105 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 106 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 107 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 108 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 109 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 110 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 111 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 112 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 113 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 114 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 30. Fem til med kallene som var igjen etter hentingen, og alle 119 rangert (2026-10-15)

**Metode.** Som i §26–§29: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt torsdag 15.10 kl. 22:25, etter den daglige hentingen, som fikk dagens kurs
for alle 15 aksjene. Den brukte de 5 kallene som var igjen av dagskvoten 15.10
i GMT, så ingen kall var igjen i dag etter målingen (NFR-01, tillegget 02.10,
og FR-413). Gruppen sa ja til dem kl. 22:21. Bonuskvoten er ikke brukt (NFR-01,
tillegget 08.10).

De 5 er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 115 som alt er prøvd. Plassen på lista står i
tabellen. Lista finnes ikke i repoet. Markedsverdien er bare brukt som en
rekkefølge for målingen, og er ikke et tall appen bruker.

**Kostnad.** 5 kall, tatt av dagskvoten 15.10. Før målingen sto `apiRequests`
på 15 for 2026-10-15, etter kveldens henting, og `extraLimit` på 463. Etter
første kall sto den på 16, med `extraLimit` uendret på 463. Etter målingen er
`apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall feilet, og alle 5 ga
rader.

**Rådata.** `data/raa/maaling-raa-2026-10-15.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 119 |
|---|---|---:|---:|---:|---|---|---:|
| GENO | General Oceans | 116 | 67 | 2,3 MNOK | Nei | Nei | 101 |
| AKAST | Akastor | 117 | 67 | 4,1 MNOK | Nei | Nei | 88 |
| ROGS | Rogaland Sparebank | 118 | 67 | 0,3 MNOK | Nei | Nei | 112 |
| ANDF | Andfjord Salmon | 119 | 67 | 0,2 MNOK | Nei | Nei | 115 |
| CRNA | Circio Holding | 120 | 67 | 47,5 MNOK | Ja | Ja | 29 |

Alle 5 har 67 handelsdager, fra 2026-07-02 til 2026-10-02, og volum alle
dagene. CRNA, Circio Holding, er over både 32 og 25 MNOK, med en median høyere
enn mange av aksjene foran den på rådets liste. De 4 andre er under 25 MNOK.
Med de 5 er 37 av de 119 over 32 MNOK, og 40 over 25 MNOK.

### Alle 119, rangert

De 114 fra §29 og de 5 over, alle i samme vindu. Tallene for de 114 er de samme
som i §29, i samme rekkefølge. Der en av de 5 har samme avrundede median som en
av de 114, er den uavrundede medianen for den regnet på nytt fra de lokale
råfilene. Ingen av de 5 over er i OBX, fordi alle 25 i OBX er blant de 40 i §17
(se §18). Der to aksjer har samme avrundede median, står den med høyest
uavrundet median først: B2I står foran OKEA, CLOUD foran ABG, MAS foran CAMBI,
AKAST foran NEL, ROGS foran SNM og AKVA, SNM foran AKVA, og ANDF foran HELG og
RING.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | CRNA | Circio Holding | 47,5 | Nei | Nei | §30 |
| 30 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 31 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 32 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 33 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 34 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 35 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 36 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 37 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 38 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 39 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 40 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 41 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 42 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 43 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 44 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 45 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 46 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 47 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 48 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 49 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 50 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 51 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 52 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 53 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 54 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 55 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 56 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 57 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 58 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 59 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 60 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 61 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 62 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 63 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 64 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 65 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 66 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 67 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 68 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 69 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 70 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 71 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 72 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 73 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 74 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 75 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 76 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 77 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 78 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 79 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 80 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 81 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 82 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 83 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 84 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 85 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 86 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 87 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 88 | AKAST | Akastor | 4,1 | Nei | Nei | §30 |
| 89 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 90 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 91 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 92 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 93 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 94 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 95 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 96 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 97 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 98 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 99 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 100 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 101 | GENO | General Oceans | 2,3 | Nei | Nei | §30 |
| 102 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 103 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 104 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 105 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 106 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 107 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 108 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 109 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 110 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 111 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 112 | ROGS | Rogaland Sparebank | 0,3 | Nei | Nei | §30 |
| 113 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 114 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 115 | ANDF | Andfjord Salmon | 0,2 | Nei | Nei | §30 |
| 116 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 117 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 118 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 119 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 31. Når dagens rad kommer hos EODHD: prøvekall for EQNR.OL (2026-10-16)

**Metode.** Ett `/api/eod`-kall per klokkeslett for EQNR.OL alene, fra 09.10 til
16.10, med `hent_api_nokkel` og `hent_ett_symbol` importert fra
`src/fetch_prices.py`, så kallet er det samme som i hentingen. Skriptet lå
utenfor repoet. `src/fetch_prices.py` ble ikke kjørt, og basen ble ikke åpnet.
Svarene ligger urørt i `data/proever/`, som ikke spores (regel 10), og ikke i
`data/raa/`, som hentingen leser. Gruppen sa ja 15.10 kl. 22:21 til fire kall
fredag 16.10, kl. 19:30, 20:00, 20:30 og 21:00 (punkt 23 i PRD-en).

Kallene kl. 19:30 og 20:00 ble ikke gjort. Instruksjonen ble lagret kl. 20:06
(`d210ef6`), etter begge klokkeslettene, og de ble ikke tatt igjen senere.

| Klokkeslett (`date`) | Rad for 16.10 | Siste dato i svaret |
|---|---|---|
| 19:30 | ikke kalt | – |
| 20:00 | ikke kalt | – |
| 20:30:00 | ja | 2026-10-16 |
| 21:00:00 | ja | 2026-10-16 |

**Resultat.** Kl. 20:30 fredag 16.10 hadde EODHD dagens rad for EQNR.OL. Kl.
19:04 den 23.09 hadde ingen av de 15 dagens rad (§11), og kl. 21:31 den 24.09
hadde alle 15 den (§12). Målt for ett symbol 16.10 kom raden altså før 20:30.
Når mellom 19:04 og 20:30, er ikke målt, fordi de to tidligste kallene falt
bort. Om raden kl. 20:30 og 21:00 er lik raden i kursfila etter kl. 22, sjekkes
i henteinstruksjonen 16.10.

**Kostnad.** 2 kall. Kvoten etter kallet kl. 21:00: 2 brukt i dag, 18 igjen,
`extraLimit` 463, uendret. Bonuskvoten er ikke brukt.

*Lagt til 2026-10-16, etter kveldens henting kl. 22:10:* raden for 16.10 i prøvene
kl. 20:30 og 21:00 er lik raden for EQNR.OL i kursfila `kurser-raa-2026-10-16.json`,
i alle sju feltene (`date`, `open`, `high`, `low`, `close`, `adjusted_close` og
`volume`). Betingelsen for å flytte hentingen til kl. 21:00 (beslutningen kl. 21:09,
punkt 23 i PRD-en) holder for EQNR.OL denne dagen.

## 32. Prøvekjøringen av KI-steget i hentekommandoen (2026-10-16)

**Metode.** Prøvekjøringen av PR #49 (story 10.2, PR F), etter stegene under
«Prøvekjøringen» i `spec-10-2b-teksten-i-hentekommandoen.md`. Gruppen sa ja kl.
21:37 til å ta den fredag 16.10 etter kveldens henting, i stedet for lørdag.
Basen ble kopiert med skallet på main til `data/db/ki-proeve.db` (regel 22), og
bare KI-steget (`lag_ki_tekster`) ble kjørt mot kopien for børsdagen 16.10, med
den ekte klokka, fra et skript utenfor repoet. Tiden per kall til modellen ble
tatt med `time.monotonic()`. Ollama kjørte i Docker med grafikkortet. Sjekken
fra svar c gikk først og sa at tjenesten var klar. Ingen kall til EODHD:
kvoten sto på 17 brukt før og etter. `data/db/ose.db` ble ikke rørt.

| | |
|---|---|
| Kjørt | 22:26–22:27 |
| Besto kontrollen | 6 |
| Stoppet av kontrollen | 9 (8 på regel 4, «skyldes», og 1 på regel 4, «indikerer») |
| Modellen feilet | 0 |
| Maskinvare i `ki_logg` | `gpu` for alle 15, og `ollama ps` viste «100% GPU» |
| Grafikkort | NVIDIA GeForce RTX 4070 Laptop GPU, 8,0 GiB |
| Modell | `gemma4:e4b`, `modell_id` `dc35e8d9c606` |
| Ollama-versjon | 0.35.1 |
| Median tid per tekst | 0,84 s over 15 kall |
| Korteste og lengste kall | 0,69 s og 78,65 s. Det lengste var det første, med innlasting av modellen |

**Resultat.** Steget skrev 15 rader i `ki_logg` i kopien, én per aksje, og
modellen svarte for alle. 9 av 15 tekster ble stoppet av regel 4 i
kontrollen, på ordene «skyldes» og «indikerer». Tekstene står bare i kopien og
er ikke ført her.

## 33. Tre til med kallene som var igjen etter hentingen, og alle 122 rangert (2026-10-16)

**Metode.** Som i §26–§30: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt fredag 16.10 kl. 23:10, etter den daglige hentingen, som fikk dagens kurs
for alle 15 aksjene. Den brukte de 3 kallene som var igjen av dagskvoten 16.10
i GMT, så ingen kall var igjen i dag etter målingen (NFR-01, tillegget 02.10,
og FR-413). 2 av dagens kall gikk til prøvene kl. 20:30 og 21:00 (§31), og
derfor er det tre, ikke fem. Gruppen sa ja til dem kl. 23:08. Bonuskvoten er
ikke brukt (NFR-01, tillegget 08.10).

De 3 er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten de 120 som alt er prøvd. Plassen på lista står i
tabellen. Lista finnes ikke i repoet. Markedsverdien er bare brukt som en
rekkefølge for målingen, og er ikke et tall appen bruker.

**Kostnad.** 3 kall, tatt av dagskvoten 16.10. Før målingen sto `apiRequests`
på 17 for 2026-10-16, etter prøvene og kveldens henting, og `extraLimit` på 463.
Etter første kall sto den på 18, med `extraLimit` uendret på 463. Etter målingen
er `apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall feilet, og alle 3
ga rader.

**Rådata.** `data/raa/maaling-raa-2026-10-16.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 122 |
|---|---|---:|---:|---:|---|---|---:|
| BRUT | Bruton | 121 | 67 | 7,5 MNOK | Nei | Nei | 73 |
| SBO | Selvaag Bolig | 122 | 67 | 0,5 MNOK | Nei | Nei | 111 |
| POL | Polaris Media | 123 | 67 | 0,0 MNOK | Nei | Nei | 121 |

Alle 3 har 67 handelsdager, fra 2026-07-02 til 2026-10-02, og volum alle
dagene. Alle 3 er under 25 MNOK. Med de 3 er 37 av de 122 over 32 MNOK, og
40 over 25 MNOK.

### Alle 122, rangert

De 119 fra §30 og de 3 over, alle i samme vindu. Tallene for de 119 er de samme
som i §30, i samme rekkefølge. Der en av de 3 har samme avrundede median som en
av de 119, er den uavrundede medianen for den regnet på nytt fra de lokale
råfilene. Ingen av de 3 over er i OBX, fordi alle 25 i OBX er blant de 40 i §17
(se §18). Der to aksjer har samme avrundede median, står den med høyest
uavrundet median først: B2I står foran OKEA, CLOUD foran ABG, MAS foran CAMBI,
AKAST foran NEL, ROGS foran SNM og AKVA, SNM foran AKVA, ANDF foran HELG og
RING, og POL foran GKP.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | CRNA | Circio Holding | 47,5 | Nei | Nei | §30 |
| 30 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 31 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 32 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 33 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 34 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 35 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 36 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 37 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 38 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 39 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 40 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 41 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 42 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 43 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 44 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 45 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 46 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 47 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 48 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 49 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 50 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 51 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 52 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 53 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 54 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 55 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 56 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 57 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 58 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 59 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 60 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 61 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 62 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 63 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 64 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 65 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 66 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 67 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 68 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 69 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 70 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 71 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 72 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 73 | BRUT | Bruton | 7,5 | Nei | Nei | §33 |
| 74 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 75 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 76 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 77 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 78 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 79 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 80 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 81 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 82 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 83 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 84 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 85 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 86 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 87 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 88 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 89 | AKAST | Akastor | 4,1 | Nei | Nei | §30 |
| 90 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 91 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 92 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 93 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 94 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 95 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 96 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 97 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 98 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 99 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 100 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 101 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 102 | GENO | General Oceans | 2,3 | Nei | Nei | §30 |
| 103 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 104 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 105 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 106 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 107 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 108 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 109 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 110 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 111 | SBO | Selvaag Bolig | 0,5 | Nei | Nei | §33 |
| 112 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 113 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 114 | ROGS | Rogaland Sparebank | 0,3 | Nei | Nei | §30 |
| 115 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 116 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 117 | ANDF | Andfjord Salmon | 0,2 | Nei | Nei | §30 |
| 118 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 119 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 120 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 121 | POL | Polaris Media | 0,0 | Nei | Nei | §33 |
| 122 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 34. Prøvekjøringen av prompten versjon 2 (2026-10-16)

**Metode.** Som i §32, med prompten versjon 2 fra grenen
`10-2c-prompten-versjon-2` (story 10.2, gruppens beslutning kl. 22:33 og ja kl.
23:27 til å bygge og prøvekjøre den i kveld). Prompten ber modellen forklare
regelen med «fordi» og ikke bruke «skyldes» eller «indikerer». Kontrollen er
den samme som i §32. Basen ble kopiert med skallet på main til
`data/db/ki-proeve-v2.db` før grenen ble laget (regel 22), og bare KI-steget
ble kjørt mot kopien for børsdagen 16.10, med den ekte klokka, fra et skript
utenfor repoet. Tiden per kall ble tatt med `time.monotonic()`. Sjekken fra
svar c gikk først og sa at tjenesten var klar. Ingen kall til EODHD: kvoten
sto på 20 brukt før og etter. sha256 for `data/db/ose.db` var den samme før og
etter.

| | §32, versjon 1 | §34, versjon 2 |
|---|---:|---:|
| Kjørt | 22:26–22:27 | 23:43–23:44 |
| Besto kontrollen | 6 | 15 |
| Stoppet av kontrollen | 9 | 0 |
| Modellen feilet | 0 | 0 |
| Median tid per tekst | 0,84 s | 0,77 s |
| Lengste kall (det første, med innlasting) | 78,65 s | 81,36 s |

Begge kjøringene: `maskinvare` `gpu` for alle 15 og «100% GPU» i `ollama ps`,
NVIDIA GeForce RTX 4070 Laptop GPU, `gemma4:e4b` med `modell_id`
`dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene i §34 har `promptversjon` 2.

**Resultat.** Alle 15 tekstene har ett «fordi»-ledd, og hvert av dem forklarer
regelen: hvor mange av de tre sjekkene som ga utslag, eller hvilke. Ingen av
dem gir en årsak utenfor regelen. Det er sjekket fordi kontrollen ikke fanger
en gjettet årsak etter «fordi» (gjennomgangen av 10.2c). Tre av tekstene ble
lest mot vurderingen, blant dem EQNR, som ble stoppet på «skyldes» i §32, og
styrke, retning og de tre sjekkene stemte. Tekstene står bare i kopien og er
ikke ført her.

## 35. Lørdagsmåling: 20 til fra rådets liste, og alle 142 rangert (2026-10-17)

**Metode.** Som i §26–§33: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt lørdag 17.10 kl. 23:09, en dag uten henting, så alle 20 kallene i
dagskvoten 17.10 i GMT gikk til målingen (regelen fra 02.10 kl. 23:26). Gruppen
sa ja kl. 22:24. Bonuskvoten er ikke brukt (NFR-01, tillegget 08.10).

De 20 er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten dem som alt er målt. Grieg Seafood, plass 124, er målt i
§20. Plassen på lista står i tabellen. Lista finnes ikke i repoet.
Markedsverdien er bare brukt som en rekkefølge for målingen, og er ikke et tall
appen bruker.

**Kostnad.** 20 kall, tatt av dagskvoten 17.10. Før målingen sto `apiRequests`
på 20 for 2026-10-16, altså 0 brukt 17.10 i GMT (regel 15), og `extraLimit` på
463. Etter første kall sto den på 1 for 2026-10-17, med `extraLimit` uendret på
463. Etter målingen er `apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall
feilet, og alle 20 ga rader.

**Rådata.** `data/raa/maaling-raa-2026-10-17.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 142 |
|---|---|---:|---:|---:|---|---|---:|
| PLT | poLight | 125 | 67 | 8,3 MNOK | Nei | Nei | 74 |
| HUNT | Hunter Group | 126 | 67 | 29,4 MNOK | Nei | Ja | 40 |
| OTL | Odfjell Technology | 127 | 67 | 2,0 MNOK | Nei | Nei | 114 |
| INSTA | Instabank | 128 | 67 | 1,4 MNOK | Nei | Nei | 117 |
| IWS | Integrated Wind Solutions | 129 | 67 | 0,1 MNOK | Nei | Nei | 135 |
| NOL | Northern Ocean | 130 | 67 | 0,4 MNOK | Nei | Nei | 126 |
| ARCH | Archer | 131 | 67 | 2,3 MNOK | Nei | Nei | 112 |
| BINT | Bevest | 132 | 67 | 0,1 MNOK | Nei | Nei | 140 |
| ENVIP | Envipco | 133 | 67 | 6,8 MNOK | Nei | Nei | 81 |
| ZAL | Zalaris | 134 | 67 | 0,1 MNOK | Nei | Nei | 139 |
| REACH | Reach Subsea | 135 | 67 | 1,2 MNOK | Nei | Nei | 119 |
| AGLX | Agilyx | 136 | 67 | 0,3 MNOK | Nei | Nei | 131 |
| OMC | OMC Tankers | 137 | 25 | 10,2 MNOK | Nei | Nei | 62 |
| NORAM | NorAm Drilling | 138 | 67 | 2,7 MNOK | Nei | Nei | 104 |
| NORDH | Nordhealth | 139 | 67 | 0,1 MNOK | Nei | Nei | 137 |
| DVD | Deep Value Driller | 140 | 67 | 2,6 MNOK | Nei | Nei | 108 |
| TRMED | Thor Medical | 141 | 67 | 16,7 MNOK | Nei | Nei | 53 |
| SKUE | Skue Sparebank | 142 | 67 | 0,1 MNOK | Nei | Nei | 138 |
| KOA | Kongsberg Automotive | 143 | 67 | 2,7 MNOK | Nei | Nei | 106 |
| NRC | NRC Group | 144 | 67 | 3,0 MNOK | Nei | Nei | 103 |

19 av de 20 har 67 handelsdager, fra 2026-07-02 til 2026-10-02. OMC har bare
25, fra 2026-08-31, så medianen for OMC er tatt over de 25 dagene. IWS og BINT
har volum 0 to av dagene; de dagene er tatt med i medianen med omsetning 0,
som de andre dagene. Ingen av de 20 er over 32 MNOK, og én, HUNT, er over 25
MNOK. Med de 20 er 37 av de 142 over 32 MNOK, og 41 over 25 MNOK.

### Alle 142, rangert

De 122 fra §33 og de 20 over, alle i samme vindu. Tallene for de 122 er de samme
som i §33, i samme rekkefølge. Der en av de 20 har samme avrundede median som en
av de 122, er den uavrundede medianen for den regnet på nytt fra de lokale
råfilene. Ingen av de 20 over er i OBX, fordi alle 25 i OBX er blant de 40 i §17
(se §18). Der to aksjer har samme avrundede median, står den med høyest
uavrundet median først: TRMED står foran LINK, NORAM foran VTURA og KOA, VTURA
foran KOA, ACR foran DVD, GENO foran ARCH, INSTA foran BEWI, MAS foran NOL og
CAMBI, NOL foran CAMBI, ROGS, SNM og AKVA foran AGLX, og IWS foran SOAG, NORDH,
SKUE, ZAL og BINT, i den rekkefølgen. SNI og WWI finnes ikke i noen lokal råfil
med samme vindu, så den uavrundede medianen for dem kan ikke regnes på nytt.
PLT står etter dem, slik at de 122 beholder rekkefølgen fra §33, og rekkefølgen
mellom PLT og de to er et åpent punkt.

*Rettet 2026-10-24:* SNI og WWI finnes i en lokal råfil med samme vindu: WWI i `data/raa/maaling-raa-2026-10-03.json` og SNI i `data/raa/maaling-raa-2026-10-04.json`, begge med 67 handelsdager i vinduet. Regnet fra de filene er rekkefølgen SNI, PLT, WWI, ikke SNI, WWI, PLT som i tabellen under. Tabellen står som den ble ført; rekkefølgen er rettet i §42 (avgjort 24.10 kl. 11:08, under story 2.12 i `epics.md`).

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | CRNA | Circio Holding | 47,5 | Nei | Nei | §30 |
| 30 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 31 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 32 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 33 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 34 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 35 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 36 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 37 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 38 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 39 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 40 | HUNT | Hunter Group | 29,4 | Nei | Nei | §35 |
| 41 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 42 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 43 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 44 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 45 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 46 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 47 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 48 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 49 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 50 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 51 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 52 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 53 | TRMED | Thor Medical | 16,7 | Nei | Nei | §35 |
| 54 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 55 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 56 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 57 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 58 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 59 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 60 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 61 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 62 | OMC | OMC Tankers | 10,2 | Nei | Nei | §35 |
| 63 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 64 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 65 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 66 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 67 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 68 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 69 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 70 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 71 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 72 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 73 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 74 | PLT | poLight | 8,3 | Nei | Nei | §35 |
| 75 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 76 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 77 | BRUT | Bruton | 7,5 | Nei | Nei | §33 |
| 78 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 79 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 80 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 81 | ENVIP | Envipco | 6,8 | Nei | Nei | §35 |
| 82 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 83 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 84 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 85 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 86 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 87 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 88 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 89 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 90 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 91 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 92 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 93 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 94 | AKAST | Akastor | 4,1 | Nei | Nei | §30 |
| 95 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 96 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 97 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 98 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 99 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 100 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 101 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 102 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 103 | NRC | NRC Group | 3,0 | Nei | Nei | §35 |
| 104 | NORAM | NorAm Drilling | 2,7 | Nei | Nei | §35 |
| 105 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 106 | KOA | Kongsberg Automotive | 2,7 | Nei | Nei | §35 |
| 107 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 108 | DVD | Deep Value Driller | 2,6 | Nei | Nei | §35 |
| 109 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 110 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 111 | GENO | General Oceans | 2,3 | Nei | Nei | §30 |
| 112 | ARCH | Archer | 2,3 | Nei | Nei | §35 |
| 113 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 114 | OTL | Odfjell Technology | 2,0 | Nei | Nei | §35 |
| 115 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 116 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 117 | INSTA | Instabank | 1,4 | Nei | Nei | §35 |
| 118 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 119 | REACH | Reach Subsea | 1,2 | Nei | Nei | §35 |
| 120 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 121 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 122 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 123 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 124 | SBO | Selvaag Bolig | 0,5 | Nei | Nei | §33 |
| 125 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 126 | NOL | Northern Ocean | 0,4 | Nei | Nei | §35 |
| 127 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 128 | ROGS | Rogaland Sparebank | 0,3 | Nei | Nei | §30 |
| 129 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 130 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 131 | AGLX | Agilyx | 0,3 | Nei | Nei | §35 |
| 132 | ANDF | Andfjord Salmon | 0,2 | Nei | Nei | §30 |
| 133 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 134 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 135 | IWS | Integrated Wind Solutions | 0,1 | Nei | Nei | §35 |
| 136 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 137 | NORDH | Nordhealth | 0,1 | Nei | Nei | §35 |
| 138 | SKUE | Skue Sparebank | 0,1 | Nei | Nei | §35 |
| 139 | ZAL | Zalaris | 0,1 | Nei | Nei | §35 |
| 140 | BINT | Bevest | 0,1 | Nei | Nei | §35 |
| 141 | POL | Polaris Media | 0,0 | Nei | Nei | §33 |
| 142 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 36. Søndagsmåling: 20 til fra rådets liste, og alle 162 rangert (2026-10-18)

**Metode.** Som i §26–§35: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden. Målingen ble
kjørt søndag 18.10 kl. 22:14, en dag uten henting, så alle 20 kallene i
dagskvoten 18.10 i GMT gikk til målingen (regelen fra 02.10 kl. 23:26). Gruppen
sa ja kl. 22:10. Bonuskvoten er ikke brukt (NFR-01, tillegget 08.10).

De 20 er de neste etter markedsverdi på rådets liste 02.10, satt sammen fra
stockanalysis.com, uten dem som alt er målt. Salmon Evolution, plass 147, er
målt i §20. Plassen på lista står i tabellen. Lista finnes ikke i repoet.
Markedsverdien er bare brukt som en rekkefølge for målingen, og er ikke et tall
appen bruker.

**Kostnad.** 20 kall, tatt av dagskvoten 18.10. Før målingen sto `apiRequests`
på 20 for 2026-10-17, altså 0 brukt 18.10 i GMT (regel 15), og `extraLimit` på
463. Etter første kall sto den på 1 for 2026-10-18, med `extraLimit` uendret på
463. Etter målingen er `apiRequests` 20 og `extraLimit` fortsatt 463. Ingen kall
feilet, og alle 20 ga rader.

**Rådata.** `data/raa/maaling-raa-2026-10-18.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass på lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 162 |
|---|---|---:|---:|---:|---|---|---:|
| NOAP | Nordic Aqua Partners | 145 | 67 | 0,1 MNOK | Nei | Nei | 149 |
| PNOR | PetroNor E&P | 146 | 67 | 3,3 MNOK | Nei | Nei | 104 |
| PRS | Prosafe | 148 | 67 | 6,1 MNOK | Nei | Nei | 85 |
| ISLAX | Icelandic Salmon | 149 | 67 | 0,0 MNOK | Nei | Nei | 159 |
| JAREN | Jæren Sparebank | 150 | 67 | 0,1 MNOK | Nei | Nei | 152 |
| SNOR | SpareBank 1 Nordmøre | 151 | 67 | 0,0 MNOK | Nei | Nei | 158 |
| BMA | Byggma | 152 | 67 | 0,1 MNOK | Nei | Nei | 153 |
| JACK | Jacktel | 153 | 67 | 0,8 MNOK | Nei | Nei | 130 |
| NTI | Norsk Titanium | 154 | 67 | 1,7 MNOK | Nei | Nei | 124 |
| MDATA | Magnora Data Center | 155 | 67 | 2,6 MNOK | Nei | Nei | 113 |
| NOHAL | Nordic Halibut | 156 | 67 | 0,1 MNOK | Nei | Nei | 155 |
| DFENS | Fjord Defence Group | 157 | 67 | 2,7 MNOK | Nei | Nei | 110 |
| SPOG | Sparebanken Øst | 158 | 67 | 0,6 MNOK | Nei | Nei | 133 |
| NKR | Nekkar | 159 | 67 | 0,7 MNOK | Nei | Nei | 132 |
| MGN | Magnora | 160 | 67 | 6,6 MNOK | Nei | Nei | 83 |
| PYRUM | Pyrum Innovations | 161 | 67 | 0,0 MNOK | Nei | Nei | 162 |
| APR | Appear | 162 | 67 | 2,0 MNOK | Nei | Nei | 120 |
| PHO | Photocure | 163 | 67 | 2,4 MNOK | Nei | Nei | 115 |
| TEKNA | Tekna Holding | 164 | 67 | 0,5 MNOK | Nei | Nei | 136 |
| OTEC | Otello Corporation | 165 | 67 | 0,6 MNOK | Nei | Nei | 135 |

Alle de 20 har 67 handelsdager, fra 2026-07-02 til 2026-10-02. ISLAX og SNOR
har volum 0 tre av dagene, JAREN én og PYRUM 18; de dagene er tatt med i
medianen med omsetning 0, som de andre dagene. Ingen av de 20 er over 25 MNOK.
Med de 20 er 37 av de 162 over 32 MNOK, og 41 over 25 MNOK, som i §35.

### Alle 162, rangert

De 142 fra §35 og de 20 over, alle i samme vindu. Tallene for de 142 er de samme
som i §35, i samme rekkefølge. Der en av de 20 har samme avrundede median som en
av de 142, er den uavrundede medianen for den regnet på nytt fra de lokale
råfilene; alle de 142 dette gjaldt, finnes i en lokal råfil med samme vindu, så
ingen rekkefølge er åpen. Ingen av de 20 er blant de 15 eller i OBX, fordi alle
25 i OBX er blant de 40 i §17 (se §18). Der to aksjer har samme avrundede
median, står den med høyest uavrundet median først: SEA1 foran PNOR; NORAM,
VTURA og KOA foran DFENS; ACR og DVD foran MDATA; PHO foran MEDI; APR foran OTL;
CLOUD og ABG foran NTI; MULTI foran NKR; SPOG foran AFK og OTEC, og AFK foran
OTEC; TEKNA foran SBO; IWS, NOAP, SOAG, NORDH, JAREN, BMA, SKUE, NOHAL, ZAL og
BINT, i den rekkefølgen; og SNOR, ISLAX, POL, GKP og PYRUM, i den rekkefølgen.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | CRNA | Circio Holding | 47,5 | Nei | Nei | §30 |
| 30 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 31 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 32 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 33 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 34 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 35 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 36 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 37 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 38 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 39 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 40 | HUNT | Hunter Group | 29,4 | Nei | Nei | §35 |
| 41 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 42 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 43 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 44 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 45 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 46 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 47 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 48 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 49 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 50 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 51 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 52 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 53 | TRMED | Thor Medical | 16,7 | Nei | Nei | §35 |
| 54 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 55 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 56 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 57 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 58 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 59 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 60 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 61 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 62 | OMC | OMC Tankers | 10,2 | Nei | Nei | §35 |
| 63 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 64 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 65 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 66 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 67 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 68 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 69 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 70 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 71 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 72 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 73 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 74 | PLT | poLight | 8,3 | Nei | Nei | §35 |
| 75 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 76 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 77 | BRUT | Bruton | 7,5 | Nei | Nei | §33 |
| 78 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 79 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 80 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 81 | ENVIP | Envipco | 6,8 | Nei | Nei | §35 |
| 82 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 83 | MGN | Magnora | 6,6 | Nei | Nei | §36 |
| 84 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 85 | PRS | Prosafe | 6,1 | Nei | Nei | §36 |
| 86 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 87 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 88 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 89 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 90 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 91 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 92 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 93 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 94 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 95 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 96 | AKAST | Akastor | 4,1 | Nei | Nei | §30 |
| 97 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 98 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 99 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 100 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 101 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 102 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 103 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 104 | PNOR | PetroNor E&P | 3,3 | Nei | Nei | §36 |
| 105 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 106 | NRC | NRC Group | 3,0 | Nei | Nei | §35 |
| 107 | NORAM | NorAm Drilling | 2,7 | Nei | Nei | §35 |
| 108 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 109 | KOA | Kongsberg Automotive | 2,7 | Nei | Nei | §35 |
| 110 | DFENS | Fjord Defence Group | 2,7 | Nei | Nei | §36 |
| 111 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 112 | DVD | Deep Value Driller | 2,6 | Nei | Nei | §35 |
| 113 | MDATA | Magnora Data Center | 2,6 | Nei | Nei | §36 |
| 114 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 115 | PHO | Photocure | 2,4 | Nei | Nei | §36 |
| 116 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 117 | GENO | General Oceans | 2,3 | Nei | Nei | §30 |
| 118 | ARCH | Archer | 2,3 | Nei | Nei | §35 |
| 119 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 120 | APR | Appear | 2,0 | Nei | Nei | §36 |
| 121 | OTL | Odfjell Technology | 2,0 | Nei | Nei | §35 |
| 122 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 123 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 124 | NTI | Norsk Titanium | 1,7 | Nei | Nei | §36 |
| 125 | INSTA | Instabank | 1,4 | Nei | Nei | §35 |
| 126 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 127 | REACH | Reach Subsea | 1,2 | Nei | Nei | §35 |
| 128 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 129 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 130 | JACK | Jacktel | 0,8 | Nei | Nei | §36 |
| 131 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 132 | NKR | Nekkar | 0,7 | Nei | Nei | §36 |
| 133 | SPOG | Sparebanken Øst | 0,6 | Nei | Nei | §36 |
| 134 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 135 | OTEC | Otello Corporation | 0,6 | Nei | Nei | §36 |
| 136 | TEKNA | Tekna Holding | 0,5 | Nei | Nei | §36 |
| 137 | SBO | Selvaag Bolig | 0,5 | Nei | Nei | §33 |
| 138 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 139 | NOL | Northern Ocean | 0,4 | Nei | Nei | §35 |
| 140 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 141 | ROGS | Rogaland Sparebank | 0,3 | Nei | Nei | §30 |
| 142 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 143 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 144 | AGLX | Agilyx | 0,3 | Nei | Nei | §35 |
| 145 | ANDF | Andfjord Salmon | 0,2 | Nei | Nei | §30 |
| 146 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 147 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 148 | IWS | Integrated Wind Solutions | 0,1 | Nei | Nei | §35 |
| 149 | NOAP | Nordic Aqua Partners | 0,1 | Nei | Nei | §36 |
| 150 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 151 | NORDH | Nordhealth | 0,1 | Nei | Nei | §35 |
| 152 | JAREN | Jæren Sparebank | 0,1 | Nei | Nei | §36 |
| 153 | BMA | Byggma | 0,1 | Nei | Nei | §36 |
| 154 | SKUE | Skue Sparebank | 0,1 | Nei | Nei | §35 |
| 155 | NOHAL | Nordic Halibut | 0,1 | Nei | Nei | §36 |
| 156 | ZAL | Zalaris | 0,1 | Nei | Nei | §35 |
| 157 | BINT | Bevest | 0,1 | Nei | Nei | §35 |
| 158 | SNOR | SpareBank 1 Nordmøre | 0,0 | Nei | Nei | §36 |
| 159 | ISLAX | Icelandic Salmon | 0,0 | Nei | Nei | §36 |
| 160 | POL | Polaris Media | 0,0 | Nei | Nei | §33 |
| 161 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |
| 162 | PYRUM | Pyrum Innovations | 0,0 | Nei | Nei | §36 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 37. Er raden fra kl. 21 den samme etter kl. 22? Fire aksjer hentet på nytt (2026-10-19)

**Metode.** Ett `/api/eod`-kall per symbol for fire aksjer, med `hent_api_nokkel` og
`hent_ett_symbol` importert fra `src/fetch_prices.py`, så kallet er det samme som i
hentingen, og med `from` og `to` fra kursfila `kurser-raa-2026-10-19.json`. Skriptet lå
utenfor repoet. `src/fetch_prices.py` ble ikke kjørt, og ingenting ble skrevet til
basen. Svarene ligger urørt i `data/proever/`, som ikke spores (regel 10), og ikke i
`data/raa/`, som hentingen leser. Raden for 19.10 i hvert svar er sammenlignet med
raden i kursfila fra kl. 21 i alle sju feltene: `date`, `open`, `high`, `low`,
`close`, `adjusted_close` og `volume`.

Utvalget fulgte svaret 17.10 kl. 22:00 under story 2.3 i `epics.md`, og ble gjort før
kallene: de fire med volumforholdet nærmest grensen for interesse (1,5) i kveldens
vurderinger, fordi en endring i volumet der lettest endrer vurderingen. Det ble lest
med en tilkobling som bare leser, og sha256 for basen var lik før og etter. Ingen av
kveldens 15 rader hadde grunn eller manglet volumforhold. DNO, MOWI og GJF lå over
grensen, AKRBP under.

| Symbol | Klokkeslett for kallet (`date`) | Resultat |
|---|---|---|
| DNO | 22:00 | ulik i `volume`, lik i de seks andre |
| MOWI | 22:00 | lik i alle sju |
| GJF | 22:00 | lik i alle sju |
| AKRBP | 22:00 | lik i alle sju |

**Resultat.** For MOWI, GJF og AKRBP var raden fra kl. 21 den samme etter kl. 22. For
DNO var volumet endret, og de seks andre feltene var like. Raden fra kl. 21 var altså
ikke endelig for alle fire. Spørsmålet tas opp igjen før tirsdag, som svaret sier. Om
forskjellen endrer vurderingen for DNO, er ikke regnet ut.

**Kostnad.** 4 kall. Kvoten etter: 20 brukt i dag, 0 igjen, `extraLimit` uendret.
Bonuskvoten er ikke brukt.

*Lagt til 2026-10-19, uten kall:* vurderingen for DNO 19.10 er regnet på nytt med `vurder`
fra `src/signalberegning.py`, på serien i basen lest med en tilkobling som bare leser,
der bare volumet for 19.10 er byttet med volumet i svaret fra kl. 22. Volumet økte.
Styrken, retningen og alle tre sjekkene (trend, bevegelse og interesse) blir de samme
som i den lagrede raden. Den uendrede serien gir den lagrede raden, som kontroll.
Skriptet lå utenfor repoet, sha256 for basen var lik før og etter, og ingenting ble
skrevet til basen (AD-7). Forskjellen i volumet endret altså ikke vurderingen for DNO
denne dagen.

## 38. Er raden fra kl. 22 den samme senere på kvelden? Fire aksjer hentet på nytt (2026-10-20)

**Metode.** Ett `/api/eod`-kall per symbol for fire aksjer, med `hent_api_nokkel` og
`hent_ett_symbol` importert fra `src/fetch_prices.py`, så kallet er det samme som i
hentingen, og med `from` og `to` fra kursfila `kurser-raa-2026-10-20.json`. Skriptet lå
utenfor repoet og leste kvoten før hvert kall. Det skulle stoppe hvis `apiRequestsDate`
ikke var 2026-10-20 eller 20 kall var brukt, så verken bonuskvoten eller morgendagens
kvote kunne brukes. `src/fetch_prices.py` ble ikke kjørt, og ingenting ble skrevet til
basen (AD-7). Svarene ligger urørt i `data/proever/`, som ikke spores (regel 10), og
ikke i `data/raa/`, som hentingen leser. Raden for 20.10 i hvert svar er sammenlignet
med raden i kursfila fra kl. 22 i alle sju feltene: `date`, `open`, `high`, `low`,
`close`, `adjusted_close` og `volume`. Gruppens svar 20.10 kl. 22:41 og 22:42 ga
kallene.

Utvalget fulgte svaret 17.10 kl. 22:00 under story 2.3 i `epics.md`, som i §37, og ble
gjort før kallene: de fire med volumforholdet nærmest grensen for interesse (1,5) i
vurderingene for 20.10, fordi en endring i volumet der lettest endrer vurderingen.
Det ble lest med en tilkobling som bare leser, og sha256 for basen var lik før og
etter. Ingen av de 15 radene for 20.10 hadde grunn eller manglet volumforhold. FRO lå
over grensen, MOWI, TEL og AKRBP under. Den neste var DNB.

| Symbol | Klokkeslett for kallet (`date`) | Resultat |
|---|---|---|
| FRO | 22:48 | lik i alle sju |
| MOWI | 22:48 | lik i alle sju |
| TEL | 22:48 | lik i alle sju |
| AKRBP | 22:48 | lik i alle sju |

**Resultat.** For alle fire var raden fra kl. 22 den samme kl. 22:48, i alle sju
feltene. Ingen vurdering måtte regnes på nytt. Målingen gjelder fire aksjer én kveld,
og sier ikke at raden fra kl. 22 alltid er endelig. Fra kl. 22:00 til 22:48 var det
ingen endring for disse fire, mens volumet for DNO 19.10 endret seg mellom kl. 21 og
kl. 22 (§37).

**Kostnad.** 4 kall. Kvoten før: 16 brukt, 4 igjen, `apiRequestsDate` 2026-10-20 og
`extraLimit` 463. Kvoten etter: 20 brukt, 0 igjen, `extraLimit` uendret 463.
Bonuskvoten er ikke brukt.

## 39. Er raden fra kl. 22 den samme kl. 23:30? Fire aksjer hentet på nytt (2026-10-21)

**Metode.** Ett `/api/eod`-kall per symbol for fire aksjer, med `hent_api_nokkel` og
`hent_ett_symbol` importert fra `src/fetch_prices.py`, så kallet er det samme som i
hentingen, og med `from` og `to` fra kursfila `kurser-raa-2026-10-21.json`. Skriptet lå
utenfor repoet og leste kvoten før hvert kall. Det skulle stoppe hvis `apiRequestsDate`
ikke var 2026-10-21 eller 20 kall var brukt, så verken bonuskvoten eller morgendagens
kvote kunne brukes. `src/fetch_prices.py` ble ikke kjørt, og ingenting ble skrevet til
basen (AD-7). Svarene ligger urørt i `data/proever/`, som ikke spores (regel 10), og
ikke i `data/raa/`, som hentingen leser. Raden for 21.10 i hvert svar er sammenlignet
med raden i kursfila fra kl. 22 i alle sju feltene: `date`, `open`, `high`, `low`,
`close`, `adjusted_close` og `volume`. Kallene er de 4 som var igjen etter hentingen:
de 3 som er holdt av til egne aksjer, og reserven (fordelingen 21.10 kl. 18:38 under
«Prioritering» i `epics.md`). De gikk til måling etter regelen fra 20.10 kl. 22:41 og
gruppens svar 21.10 kl. 21:00. Svaret kl. 21:00 står i instruksjonen kl. 22:13 i
`docs/ai-prompts/2026-10-21.md`, ikke i andre dokumenter.

Utvalget fulgte svaret 17.10 kl. 22:00 under story 2.3 i `epics.md`, som i §37 og §38,
og ble gjort før kallene: de fire med volumforholdet nærmest grensen for interesse (1,5)
i vurderingene for 21.10, fordi en endring i volumet der lettest endrer vurderingen.
Det ble lest med en tilkobling som bare leser, og sha256 for basen var lik før og
etter. Ingen av de 15 radene for 21.10 hadde grunn eller manglet volumforhold. Alle
fire lå under grensen. Den neste var DNB.

| Symbol | Klokkeslett for kallet (`date`) | Resultat |
|---|---|---|
| EQNR | 23:30 | lik i alle sju |
| MOWI | 23:30 | lik i alle sju |
| GJF | 23:30 | lik i alle sju |
| VAR | 23:30 | lik i alle sju |

**Resultat.** For alle fire var raden fra kl. 22 den samme kl. 23:30, i alle sju
feltene. Ingen vurdering måtte regnes på nytt. Målingen gjelder fire aksjer én kveld,
og sier ikke at raden fra kl. 22 alltid er endelig. Sammen med §38 er åtte rader hentet
på nytt etter kl. 22 to kvelder, og ingen av dem var endret.

**Kostnad.** 4 kall. Kvoten før: 16 brukt, 4 igjen, `apiRequestsDate` 2026-10-21 og
`extraLimit` 463. Kvoten etter: 20 brukt, 0 igjen, `extraLimit` uendret 463.
Bonuskvoten er ikke brukt.


## 40. Oppslag til 2.12: lista over aksjene, en ticker som ikke finnes, og ett år for NEL og STB (2026-10-22)

**Metode.** Fire kall av dagskvoten 22.10 i GMT, med `hent_api_nokkel`, `hent_kvote` og
`hent_ett_symbol` importert fra `src/fetch_prices.py`. Skriptet lå utenfor repoet og
leste kvoten før og etter hvert kall. Det skulle stoppe hvis `apiRequestsDate` ikke var
2026-10-22 eller 20 kall var brukt, så verken bonuskvoten eller morgendagens kvote kunne
brukes. `src/fetch_prices.py` ble ikke kjørt, og ingenting ble skrevet til basen (AD-7).
Svarene ligger i `data/proever/`, som ikke spores (regel 10). Lista er lagret urørt,
som teksten i svaret. De tre `/api/eod`-svarene er lagret slik `hent_ett_symbol` gir dem
tilbake, som JSON, og svaret som feilet som `null`. Gruppens svar 22.10 kl. 16:07 ga
kallene (under story 2.12 i `epics.md`).

**Grunnen** er story 2.12, valget av egne aksjer: hva lista over aksjene på Oslo Børs
koster og har, hva en ticker som ikke finnes gir, og om NEL og STB har et år med kurser.
De 4 kallene er de 3 som er holdt av til egne aksjer og reserven (avgjort 21.10 kl.
18:38).

**Dokumentasjonen, lest 22.10.2026.** Fra
https://eodhd.com/financial-apis/exchanges-api-list-of-tickers-and-trading-hours: lista
hentes med `exchange-symbol-list` og børskoden i adressen, og «Each request consumes 1
API call.» Siden fører den under «All plans». Fra https://eodhd.com/exchange/OL: «Oslo
Stock Exchange - OL», «MIC Code XOSL». Fra https://eodhd.com/financial-apis/api-limits/:
«A request for a ticker that does not exist returns HTTP 404 and still costs its normal
price.» Ingen av sidene har en dato utenom «© Unicorn Data Services, 2017-2026».

| Kall | Klokkeslett (`date`) | Resultat |
|---|---|---|
| a) `exchange-symbol-list/OL` | 22:52 | HTTP 200, 304 rader |
| b) `/api/eod/FINNESIKKE.OL` | 22:52 | HTTP 404 Not Found, trukket fra kvoten |
| c) `/api/eod/NEL.OL`, 2025-10-23–2026-10-22 | 22:52 | 250 rader |
| d) `/api/eod/STB.OL`, 2025-10-23–2026-10-22 | 22:52 | 250 rader |

**Resultat.**

- **a) Lista.** 304 rader med feltene `Code`, `Country`, `Currency`, `Exchange`, `Isin`,
  `Name` og `Type`: 297 «Common Stock», 4 «FUND», 2 «INDEX» og 1 «ETF». Alle de 15 i
  `AKSJEUNIVERS` står der, under symbolet uten `.OL`, alle som «Common Stock». Navnene er
  den juridiske formen, ikke navnene i `AKSJEUNIVERS`: «ASA» eller «Ltd» til slutt for
  alle 15, og tre skrives også annerledes: «DnB ASA» (DNB Bank), «Var Energi ASA» (Vår
  Energi) og «Dno ASA» (DNO). Navnene i lista kan altså ikke vises i appen uten å rettes.
- **b) En ticker som ikke finnes** gir HTTP 404 Not Found, og `hent_ett_symbol` gir
  feilen «HTTP 404 Not Found». Kallet ble trukket fra kvoten, som dokumentasjonen sier.
  En skrivefeil i et symbol koster altså et kall.
- **c) og d) Ett år for NEL og STB.** Begge har 250 rader fra 2025-10-23 til 2026-10-22,
  som hver av de 15 i hentingen samme kveld, og ingen dager uten volum eller med 0.
  Median omsetning de siste tre månedene, 2026-07-22–2026-10-22, regnet som i §15
  (`volume × close` per handelsdag, medianen over perioden), over 67 handelsdager:

| Symbol | Selskap | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Før |
|---|---|---:|---:|---|---|---|
| NEL | Nel | 67 | 3,9 MNOK | Nei | Nei | 4,1 MNOK (§28, 2026-07-02–2026-10-02) |
| STB | Storebrand | 67 | 96,6 MNOK | Ja | Ja | 87,8 MNOK (§15, 2026-07-02–2026-10-02) |

Vinduet er et annet enn i §15 og §28, så tallene er ikke like, men begge ligger på samme
side av 32 MNOK som før.

**Kostnad.** 4 kall. Kvoten før: 16 brukt, 4 igjen, `apiRequestsDate` 2026-10-22 og
`extraLimit` 463. Etter hvert kall gikk `apiRequests` opp med 1, også for b). Kvoten
etter: 20 brukt, 0 igjen, `extraLimit` uendret 463. Bonuskvoten er ikke brukt.

## 41. Fire til fra lista over Oslo Børs, og alle 166 rangert (2026-10-23)

**Metode.** Som i §26–§36: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden, som i §33.
Kallene ble gjort med `hent_api_nokkel` og `hent_ett_symbol` importert fra
`src/fetch_prices.py`, fra et skript utenfor repoet som leste kvoten før og
etter hvert kall. Det skulle stoppe hvis `apiRequestsDate` ikke var 2026-10-23
eller 20 kall var brukt, så verken bonuskvoten eller morgendagens kvote kunne
brukes (NFR-01). `src/fetch_prices.py` ble ikke kjørt, og ingenting ble skrevet
til basen (AD-7). Målingen ble kjørt fredag 23.10 kl. 22:05, etter hentingen
samme kveld, med de 4 kallene som var igjen av dagskvoten 23.10 i GMT, de 3 som
er holdt av til egne aksjer og reserven (avgjort 21.10 kl. 18:38). Gruppens svar
23.10 kl. 11:56 (a) ga kallene (under story 2.12 i `epics.md`).

**Utvalget.** De fire er de fire første med typen «Common Stock» i lista over
aksjene på Oslo Børs fra §40 (`data/proever/symbolliste-OL-2026-10-22.json`),
i rekkefølgen i svaret, som ikke står i rangeringen i §36. Lista ble lest
lokalt, uten nytt kall. Svaret står i alfabetisk rekkefølge etter `Code`, så
de fire er de første i alfabetet, ikke et utvalg etter størrelse. Plass 4 i
lista er en «Common Stock» som alt er rangert, og ble hoppet over. Plassen i
lista står i tabellen, og navnet står uten selskapsformen. Resten av lista er
ikke ført her.

**Grunnen** er story 2.12, der brukeren velger egne aksjer bare fra lista
(svaret 22.10 kl. 23:14), og 2.13, kommandoen som måler omsetning: målingen
viser hva aksjer fra lista som ikke er målt før, har av omsetning, målt som
i §26–§36.

**Kostnad.** 4 kall, tatt av dagskvoten 23.10. Før målingen sto `apiRequests`
på 16 for 2026-10-23, altså 4 igjen, og `extraLimit` på 463. Etter hvert kall
gikk `apiRequests` opp med 1. Etter målingen er `apiRequests` 20 og
`extraLimit` fortsatt 463. Ingen kall feilet, og alle 4 ga rader.

**Rådata.** `data/raa/maaling-raa-2026-10-23.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass i lista | Handelsdager | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 166 |
|---|---|---:|---:|---:|---|---|---:|
| 2020 | 2020 Bulkers | 1 | 67 | 0,9 MNOK | Nei | Nei | 130 |
| 5PG | 5Th Planet Games | 2 | 67 | 0,1 MNOK | Nei | Nei | 150 |
| AASB | Aasen Sparebank | 3 | 67 | 0,0 MNOK | Nei | Nei | 165 |
| ABS | Arctic Bioscience | 5 | 67 | 0,0 MNOK | Nei | Nei | 164 |

Alle de 4 har 67 handelsdager, fra 2026-07-02 til 2026-10-02. AASB har volum 0
tre av dagene; de dagene er tatt med i medianen med omsetning 0, som de andre
dagene. Ingen av de 4 er over 25 MNOK. Med de 4 er 37 av de 166 over 32 MNOK,
og 41 over 25 MNOK, som i §36.

### Alle 166, rangert

De 162 fra §36 og de 4 over, alle i samme vindu. Tallene for de 162 er de samme
som i §36, i samme rekkefølge. Der en av de 4 har samme avrundede median som en
av de 162, er den uavrundede medianen for den regnet på nytt fra de lokale
råfilene; alle de 162 dette gjaldt, finnes i en lokal råfil med samme vindu, så
ingen rekkefølge er åpen. Ingen av de 4 er blant de 15 eller i OBX, fordi alle
25 i OBX er blant de 40 i §17 (se §18). Der to aksjer har samme avrundede
median, står den med høyest uavrundet median først: SEA1 foran PNOR; NORAM,
VTURA og KOA foran DFENS; ACR og DVD foran MDATA; PHO foran MEDI; APR foran OTL;
CLOUD og ABG foran NTI; AKBM foran 2020; MULTI foran NKR; SPOG foran AFK og
OTEC, og AFK foran OTEC; TEKNA foran SBO; IWS, 5PG, NOAP, SOAG, NORDH, JAREN,
BMA, SKUE, NOHAL, ZAL og BINT, i den rekkefølgen; og SNOR, ISLAX, POL, GKP, ABS,
AASB og PYRUM, i den rekkefølgen.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | CRNA | Circio Holding | 47,5 | Nei | Nei | §30 |
| 30 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 31 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 32 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 33 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 34 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 35 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 36 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 37 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 38 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 39 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 40 | HUNT | Hunter Group | 29,4 | Nei | Nei | §35 |
| 41 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 42 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 43 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 44 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 45 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 46 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 47 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 48 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 49 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 50 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 51 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 52 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 53 | TRMED | Thor Medical | 16,7 | Nei | Nei | §35 |
| 54 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 55 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 56 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 57 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 58 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 59 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 60 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 61 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 62 | OMC | OMC Tankers | 10,2 | Nei | Nei | §35 |
| 63 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 64 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 65 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 66 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 67 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 68 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 69 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 70 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 71 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 72 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 73 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 74 | PLT | poLight | 8,3 | Nei | Nei | §35 |
| 75 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 76 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 77 | BRUT | Bruton | 7,5 | Nei | Nei | §33 |
| 78 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 79 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 80 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 81 | ENVIP | Envipco | 6,8 | Nei | Nei | §35 |
| 82 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 83 | MGN | Magnora | 6,6 | Nei | Nei | §36 |
| 84 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 85 | PRS | Prosafe | 6,1 | Nei | Nei | §36 |
| 86 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 87 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 88 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 89 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 90 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 91 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 92 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 93 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 94 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 95 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 96 | AKAST | Akastor | 4,1 | Nei | Nei | §30 |
| 97 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 98 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 99 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 100 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 101 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 102 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 103 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 104 | PNOR | PetroNor E&P | 3,3 | Nei | Nei | §36 |
| 105 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 106 | NRC | NRC Group | 3,0 | Nei | Nei | §35 |
| 107 | NORAM | NorAm Drilling | 2,7 | Nei | Nei | §35 |
| 108 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 109 | KOA | Kongsberg Automotive | 2,7 | Nei | Nei | §35 |
| 110 | DFENS | Fjord Defence Group | 2,7 | Nei | Nei | §36 |
| 111 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 112 | DVD | Deep Value Driller | 2,6 | Nei | Nei | §35 |
| 113 | MDATA | Magnora Data Center | 2,6 | Nei | Nei | §36 |
| 114 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 115 | PHO | Photocure | 2,4 | Nei | Nei | §36 |
| 116 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 117 | GENO | General Oceans | 2,3 | Nei | Nei | §30 |
| 118 | ARCH | Archer | 2,3 | Nei | Nei | §35 |
| 119 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 120 | APR | Appear | 2,0 | Nei | Nei | §36 |
| 121 | OTL | Odfjell Technology | 2,0 | Nei | Nei | §35 |
| 122 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 123 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 124 | NTI | Norsk Titanium | 1,7 | Nei | Nei | §36 |
| 125 | INSTA | Instabank | 1,4 | Nei | Nei | §35 |
| 126 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 127 | REACH | Reach Subsea | 1,2 | Nei | Nei | §35 |
| 128 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 129 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 130 | 2020 | 2020 Bulkers | 0,9 | Nei | Nei | §41 |
| 131 | JACK | Jacktel | 0,8 | Nei | Nei | §36 |
| 132 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 133 | NKR | Nekkar | 0,7 | Nei | Nei | §36 |
| 134 | SPOG | Sparebanken Øst | 0,6 | Nei | Nei | §36 |
| 135 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 136 | OTEC | Otello Corporation | 0,6 | Nei | Nei | §36 |
| 137 | TEKNA | Tekna Holding | 0,5 | Nei | Nei | §36 |
| 138 | SBO | Selvaag Bolig | 0,5 | Nei | Nei | §33 |
| 139 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 140 | NOL | Northern Ocean | 0,4 | Nei | Nei | §35 |
| 141 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 142 | ROGS | Rogaland Sparebank | 0,3 | Nei | Nei | §30 |
| 143 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 144 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 145 | AGLX | Agilyx | 0,3 | Nei | Nei | §35 |
| 146 | ANDF | Andfjord Salmon | 0,2 | Nei | Nei | §30 |
| 147 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 148 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 149 | IWS | Integrated Wind Solutions | 0,1 | Nei | Nei | §35 |
| 150 | 5PG | 5Th Planet Games | 0,1 | Nei | Nei | §41 |
| 151 | NOAP | Nordic Aqua Partners | 0,1 | Nei | Nei | §36 |
| 152 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 153 | NORDH | Nordhealth | 0,1 | Nei | Nei | §35 |
| 154 | JAREN | Jæren Sparebank | 0,1 | Nei | Nei | §36 |
| 155 | BMA | Byggma | 0,1 | Nei | Nei | §36 |
| 156 | SKUE | Skue Sparebank | 0,1 | Nei | Nei | §35 |
| 157 | NOHAL | Nordic Halibut | 0,1 | Nei | Nei | §36 |
| 158 | ZAL | Zalaris | 0,1 | Nei | Nei | §35 |
| 159 | BINT | Bevest | 0,1 | Nei | Nei | §35 |
| 160 | SNOR | SpareBank 1 Nordmøre | 0,0 | Nei | Nei | §36 |
| 161 | ISLAX | Icelandic Salmon | 0,0 | Nei | Nei | §36 |
| 162 | POL | Polaris Media | 0,0 | Nei | Nei | §33 |
| 163 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |
| 164 | ABS | Arctic Bioscience | 0,0 | Nei | Nei | §41 |
| 165 | AASB | Aasen Sparebank | 0,0 | Nei | Nei | §41 |
| 166 | PYRUM | Pyrum Innovations | 0,0 | Nei | Nei | §36 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 42. 20 til fra lista over Oslo Børs, og alle 186 rangert (2026-10-24)

**Metode.** Som i §26–§41: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden, som i §33.
Kallene ble gjort med `hent_api_nokkel` og `hent_ett_symbol` importert fra
`src/fetch_prices.py`, fra et skript utenfor repoet som leste kvoten før og
etter hvert kall. Det skulle stoppe hvis `apiRequestsDate` etter første kall
ikke var 2026-10-24, eller 20 kall var brukt, så verken bonuskvoten eller
morgendagens kvote kunne brukes (NFR-01). `src/fetch_prices.py` ble ikke
kjørt, og ingenting ble skrevet til basen (AD-7). Målingen ble kjørt lørdag
24.10 kl. 10:06–10:07, en dag uten henting, som i §36, med alle de 20 kallene
i dagskvoten 24.10 i GMT. Gruppens svar 24.10 kl. 10:00 ga kallene (under
story 2.12 i `epics.md`).

**Utvalget.** De 20 er de 20 neste med typen «Common Stock» i lista over
aksjene på Oslo Børs fra §40 (`data/proever/symbolliste-OL-2026-10-22.json`),
i rekkefølgen i svaret, som ikke står i rangeringen i §41. Lista ble lest
lokalt, uten nytt kall. Svaret står i alfabetisk rekkefølge etter `Code`, så
de 20 er de neste i alfabetet etter de fire i §41, ikke et utvalg etter
størrelse. Plassene 1–5 i lista er rangert før, og de «Common Stock» mellom
plass 6 og 59 som alt er rangert, ble hoppet over. Plassen i lista står i
tabellen, og navnet står uten selskapsformen. BOR heter «Borgestad A» i lista;
A-en er ikke en selskapsform og står. Resten av lista er ikke ført her.

**Grunnen** er story 2.12, der brukeren velger egne aksjer bare fra lista
(svaret 22.10 kl. 23:14), og 2.13, kommandoen som måler omsetning: målingen
viser hva aksjer fra lista som ikke er målt før, har av omsetning, målt som
i §26–§41.

**Kostnad.** 20 kall, tatt av dagskvoten 24.10. Før målingen sto
`apiRequestsDate` på 2026-10-23, altså 0 brukt 24.10, og `extraLimit` på 463.
Etter første kall sto `apiRequests` på 1 med datoen 2026-10-24, og etter hvert
kall gikk `apiRequests` opp med 1. Etter målingen er `apiRequests` 20 og
`extraLimit` fortsatt 463. Ingen kall feilet, og alle 20 ga rader. Ingen
dagskall er igjen 24.10.

**Rådata.** `data/raa/maaling-raa-2026-10-24.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass i lista | Handelsdager | Dager uten volum | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 186 |
|---|---|---:|---:|---:|---:|---|---|---:|
| ABTEC | Aqua Bio Technology | 6 | 67 | 2 | 0,0 MNOK | Nei | Nei | 182 |
| ACED | Ace Digital | 7 | 67 | 0 | 0,0 MNOK | Nei | Nei | 174 |
| ADS | ADS Maritime Holding | 9 | 67 | 2 | 0,0 MNOK | Nei | Nei | 184 |
| AFISH | Arctic Fish Holding | 11 | 67 | 2 | 0,0 MNOK | Nei | Nei | 178 |
| AIX | Ayfie International | 14 | 67 | 0 | 0,0 MNOK | Nei | Nei | 179 |
| AKOBO | Akobo Minerals | 18 | 67 | 0 | 0,2 MNOK | Nei | Nei | 154 |
| ALNG | Awilco LNG | 22 | 67 | 0 | 0,4 MNOK | Nei | Nei | 144 |
| AQUA | Aqualis | 25 | 67 | 0 | 0,4 MNOK | Nei | Nei | 145 |
| ARR | Arribatec Solutions | 27 | 67 | 0 | 1,1 MNOK | Nei | Nei | 128 |
| ASA | Atlantic Sapphire | 28 | 67 | 0 | 0,0 MNOK | Nei | Nei | 171 |
| AURG | Aurskog Sparebank | 30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 176 |
| AZT | Arcticzymes Technologies | 33 | 67 | 0 | 0,4 MNOK | Nei | Nei | 143 |
| BALT | Baltic Sea Properties | 36 | 67 | 8 | 0,0 MNOK | Nei | Nei | 183 |
| BARRA | Barramundi Group | 37 | 67 | 0 | 0,0 MNOK | Nei | Nei | 170 |
| BCS | Bergen Carbon Solutions | 38 | 67 | 0 | 0,5 MNOK | Nei | Nei | 138 |
| BIEN | Bien Sparebank | 40 | 67 | 6 | 0,0 MNOK | Nei | Nei | 177 |
| BOR | Borgestad A | 46 | 67 | 1 | 0,1 MNOK | Nei | Nei | 168 |
| BSP | Black Sea Property | 51 | 67 | 31 | 0,0 MNOK | Nei | Nei | 186 |
| CAPSL | Co2 Capsol | 57 | 67 | 0 | 0,1 MNOK | Nei | Nei | 163 |
| CAVEN | Cavendish Hydrogen | 59 | 67 | 0 | 0,2 MNOK | Nei | Nei | 155 |

Alle de 20 har 67 handelsdager, fra 2026-07-02 til 2026-10-02. Sju har dager
med volum 0: BSP 31, BALT 8, BIEN 6, ABTEC, ADS og AFISH 2 og BOR 1. De dagene
er tatt med i medianen med omsetning 0, som de andre dagene. Ingen dag mangler
volumfeltet. Den høyeste medianen av de 20 er 1,1 MNOK (ARR, plass 128), og 11
av dem har 0,0 MNOK avrundet. Ingen av de 20 er over 25 MNOK. Med de 20 er 37
av de 186 over 32 MNOK, og 41 over 25 MNOK, som i §36 og §41.

### Alle 186, rangert

De 166 fra §41 og de 20 over, alle i samme vindu. Tallene for de 166 er de samme
som i §41, i samme rekkefølge; bare plassnummeret er nytt der en av de 20 står
foran. Der en av de 20 har samme avrundede median som en av de 166, er den
uavrundede medianen for den regnet på nytt fra de lokale råfilene; alle de 166
dette gjaldt, finnes i en lokal råfil med samme vindu, og ingen to har samme
uavrundede median, så ingen av de rekkefølgene er åpen. Ingen av de 20 er blant
de 15 eller i OBX, fordi alle 25 i OBX er blant de 40 i §17 (se §18). Der en av
de 20 har samme avrundede median som andre, står den med høyest uavrundet median
først: BCS foran TEKNA og SBO; MAS, NOL, AZT, ALNG, AQUA og CAMBI, i den
rekkefølgen; ANDF, HELG, RING, AKOBO og CAVEN, i den rekkefølgen; IWS, 5PG,
NOAP, SOAG, NORDH, JAREN, BMA, CAPSL, SKUE, NOHAL, ZAL, BINT og BOR, i den
rekkefølgen; og SNOR, BARRA, ASA, ISLAX, POL, ACED, GKP, AURG, BIEN, AFISH, AIX,
ABS, AASB, ABTEC, BALT, ADS, PYRUM og BSP, i den rekkefølgen. ARR har ingen
andre på 1,1 MNOK. De andre likhetene står som i §41.

**Åpent punkt: SNI, WWI og PLT.** §35 sier at SNI og WWI ikke finnes i noen
lokal råfil med samme vindu, og at rekkefølgen mellom dem og PLT er åpen. Slått
opp 24.10: WWI finnes i `data/raa/maaling-raa-2026-10-03.json` og SNI i
`data/raa/maaling-raa-2026-10-04.json`, begge med 67 handelsdager i vinduet og
8,3 MNOK avrundet, som i tabellen. Regnet fra de filene er rekkefølgen SNI, PLT,
WWI, ikke SNI, WWI, PLT som i §35–§41. Ingen av de 20 har 8,3 MNOK, og de 166
skal stå uendret, så tabellen under har rekkefølgen fra §41 (plass 72–74).
Gruppen avgjør om WWI og PLT skal bytte plass.

*Rettet 2026-10-24:* gruppen avgjorde 24.10 kl. 11:08 (under story 2.12 i `epics.md`) at PLT og WWI bytter plass, og tabellen under har nå rekkefølgen SNI, PLT, WWI på plass 72–74. Råfilene for SNI og WWI finnes: WWI i `data/raa/maaling-raa-2026-10-03.json` og SNI i `data/raa/maaling-raa-2026-10-04.json`. PLT står i `data/raa/maaling-raa-2026-10-17.json`. Alle tre har 67 handelsdager i vinduet, og den uavrundede medianen regnet fra de filene gir rekkefølgen SNI, PLT, WWI, uten to like. Det åpne punktet over er dermed avgjort. Bare plassene til PLT og WWI er endret; de andre 184 står som før.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | CRNA | Circio Holding | 47,5 | Nei | Nei | §30 |
| 30 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 31 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 32 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 33 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 34 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 35 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 36 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 37 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 38 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 39 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 40 | HUNT | Hunter Group | 29,4 | Nei | Nei | §35 |
| 41 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 42 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 43 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 44 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 45 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 46 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 47 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 48 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 49 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 50 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 51 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 52 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 53 | TRMED | Thor Medical | 16,7 | Nei | Nei | §35 |
| 54 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 55 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 56 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 57 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 58 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 59 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 60 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 61 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 62 | OMC | OMC Tankers | 10,2 | Nei | Nei | §35 |
| 63 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 64 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 65 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 66 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 67 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 68 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 69 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 70 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 71 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 72 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 73 | PLT | poLight | 8,3 | Nei | Nei | §35 |
| 74 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 75 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 76 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 77 | BRUT | Bruton | 7,5 | Nei | Nei | §33 |
| 78 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 79 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 80 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 81 | ENVIP | Envipco | 6,8 | Nei | Nei | §35 |
| 82 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 83 | MGN | Magnora | 6,6 | Nei | Nei | §36 |
| 84 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 85 | PRS | Prosafe | 6,1 | Nei | Nei | §36 |
| 86 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 87 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 88 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 89 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 90 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 91 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 92 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 93 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 94 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 95 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 96 | AKAST | Akastor | 4,1 | Nei | Nei | §30 |
| 97 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 98 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 99 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 100 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 101 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 102 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 103 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 104 | PNOR | PetroNor E&P | 3,3 | Nei | Nei | §36 |
| 105 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 106 | NRC | NRC Group | 3,0 | Nei | Nei | §35 |
| 107 | NORAM | NorAm Drilling | 2,7 | Nei | Nei | §35 |
| 108 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 109 | KOA | Kongsberg Automotive | 2,7 | Nei | Nei | §35 |
| 110 | DFENS | Fjord Defence Group | 2,7 | Nei | Nei | §36 |
| 111 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 112 | DVD | Deep Value Driller | 2,6 | Nei | Nei | §35 |
| 113 | MDATA | Magnora Data Center | 2,6 | Nei | Nei | §36 |
| 114 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 115 | PHO | Photocure | 2,4 | Nei | Nei | §36 |
| 116 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 117 | GENO | General Oceans | 2,3 | Nei | Nei | §30 |
| 118 | ARCH | Archer | 2,3 | Nei | Nei | §35 |
| 119 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 120 | APR | Appear | 2,0 | Nei | Nei | §36 |
| 121 | OTL | Odfjell Technology | 2,0 | Nei | Nei | §35 |
| 122 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 123 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 124 | NTI | Norsk Titanium | 1,7 | Nei | Nei | §36 |
| 125 | INSTA | Instabank | 1,4 | Nei | Nei | §35 |
| 126 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 127 | REACH | Reach Subsea | 1,2 | Nei | Nei | §35 |
| 128 | ARR | Arribatec Solutions | 1,1 | Nei | Nei | §42 |
| 129 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 130 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 131 | 2020 | 2020 Bulkers | 0,9 | Nei | Nei | §41 |
| 132 | JACK | Jacktel | 0,8 | Nei | Nei | §36 |
| 133 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 134 | NKR | Nekkar | 0,7 | Nei | Nei | §36 |
| 135 | SPOG | Sparebanken Øst | 0,6 | Nei | Nei | §36 |
| 136 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 137 | OTEC | Otello Corporation | 0,6 | Nei | Nei | §36 |
| 138 | BCS | Bergen Carbon Solutions | 0,5 | Nei | Nei | §42 |
| 139 | TEKNA | Tekna Holding | 0,5 | Nei | Nei | §36 |
| 140 | SBO | Selvaag Bolig | 0,5 | Nei | Nei | §33 |
| 141 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 142 | NOL | Northern Ocean | 0,4 | Nei | Nei | §35 |
| 143 | AZT | Arcticzymes Technologies | 0,4 | Nei | Nei | §42 |
| 144 | ALNG | Awilco LNG | 0,4 | Nei | Nei | §42 |
| 145 | AQUA | Aqualis | 0,4 | Nei | Nei | §42 |
| 146 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 147 | ROGS | Rogaland Sparebank | 0,3 | Nei | Nei | §30 |
| 148 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 149 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 150 | AGLX | Agilyx | 0,3 | Nei | Nei | §35 |
| 151 | ANDF | Andfjord Salmon | 0,2 | Nei | Nei | §30 |
| 152 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 153 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 154 | AKOBO | Akobo Minerals | 0,2 | Nei | Nei | §42 |
| 155 | CAVEN | Cavendish Hydrogen | 0,2 | Nei | Nei | §42 |
| 156 | IWS | Integrated Wind Solutions | 0,1 | Nei | Nei | §35 |
| 157 | 5PG | 5Th Planet Games | 0,1 | Nei | Nei | §41 |
| 158 | NOAP | Nordic Aqua Partners | 0,1 | Nei | Nei | §36 |
| 159 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 160 | NORDH | Nordhealth | 0,1 | Nei | Nei | §35 |
| 161 | JAREN | Jæren Sparebank | 0,1 | Nei | Nei | §36 |
| 162 | BMA | Byggma | 0,1 | Nei | Nei | §36 |
| 163 | CAPSL | Co2 Capsol | 0,1 | Nei | Nei | §42 |
| 164 | SKUE | Skue Sparebank | 0,1 | Nei | Nei | §35 |
| 165 | NOHAL | Nordic Halibut | 0,1 | Nei | Nei | §36 |
| 166 | ZAL | Zalaris | 0,1 | Nei | Nei | §35 |
| 167 | BINT | Bevest | 0,1 | Nei | Nei | §35 |
| 168 | BOR | Borgestad A | 0,1 | Nei | Nei | §42 |
| 169 | SNOR | SpareBank 1 Nordmøre | 0,0 | Nei | Nei | §36 |
| 170 | BARRA | Barramundi Group | 0,0 | Nei | Nei | §42 |
| 171 | ASA | Atlantic Sapphire | 0,0 | Nei | Nei | §42 |
| 172 | ISLAX | Icelandic Salmon | 0,0 | Nei | Nei | §36 |
| 173 | POL | Polaris Media | 0,0 | Nei | Nei | §33 |
| 174 | ACED | Ace Digital | 0,0 | Nei | Nei | §42 |
| 175 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |
| 176 | AURG | Aurskog Sparebank | 0,0 | Nei | Nei | §42 |
| 177 | BIEN | Bien Sparebank | 0,0 | Nei | Nei | §42 |
| 178 | AFISH | Arctic Fish Holding | 0,0 | Nei | Nei | §42 |
| 179 | AIX | Ayfie International | 0,0 | Nei | Nei | §42 |
| 180 | ABS | Arctic Bioscience | 0,0 | Nei | Nei | §41 |
| 181 | AASB | Aasen Sparebank | 0,0 | Nei | Nei | §41 |
| 182 | ABTEC | Aqua Bio Technology | 0,0 | Nei | Nei | §42 |
| 183 | BALT | Baltic Sea Properties | 0,0 | Nei | Nei | §42 |
| 184 | ADS | ADS Maritime Holding | 0,0 | Nei | Nei | §42 |
| 185 | PYRUM | Pyrum Innovations | 0,0 | Nei | Nei | §36 |
| 186 | BSP | Black Sea Property | 0,0 | Nei | Nei | §42 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 43. Prøvekjøringen av prompten versjon 3 (2026-10-24)

**Metode.** Som i §34, med prompten versjon 3 fra grenen
`10-2e-prompten-versjon-3` (story 10.2, gruppens svar kl. 15:50 og 16:15).
Grunnlaget har i tillegg dagene, hovedindeksen, hvor mange aksjer som steg og
falt, og bransjen, og kontrollen godtar bare tallene i grunnlaget og sjekker
hovedindeksen, bransjen, antallene og dagene (spesifikasjonen 10.2e). Basen
ble kopiert med skallet på main til `data/db/ki-proeve-v3.db` kl. 20:11, før
grenen ble laget (regel 22). Kopien hadde de 15 radene med versjon 2 fra
kveldshentingen 23.10, og utfallet av dem står i tabellen. De ble så slettet i
kopien, og bare der, med utløseren `ki_logg_slettes_ikke` tatt bort og satt
inn igjen. Bare KI-steget ble kjørt mot kopien for børsdagen 23.10, med den
ekte klokka, fra et skript utenfor repoet. Tiden per kall ble tatt med
`time.monotonic()`. Sjekken fra svar c gikk først og sa at tjenesten var klar.
Ingen kall til EODHD: kvoten sto på 20 brukt kl. 20:06, og steget leser bare
basen. sha256 for `data/db/ose.db` var den samme før og etter (`e3184c07…f4a4`).

| | §34, versjon 2, 16.10 | Versjon 2, 23.10 (driften) | §43, versjon 3, 23.10 |
|---|---:|---:|---:|
| Kjørt | 23:43–23:44 | kveldshentingen | 20:31:25–20:31:36 |
| Besto kontrollen | 15 | 15 | 12 |
| Stoppet av kontrollen | 0 | 0 | 3 |
| Modellen feilet | 0 | 0 | 0 |
| Median tid per tekst | 0,77 s | ikke målt | 0,73 s |
| Lengste kall | 81,36 s (det første, med innlasting) | ikke målt | 1,01 s (modellen var lastet) |

§43: `maskinvare` `gpu` for alle 15 og «100% GPU» i `ollama ps`,
`gemma4:e4b` med `modell_id` `dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene
har `promptversjon` 3. Kontrollen i driften 23.10 var den fra versjon 2, uten
punktene fra 10.2e.

**Resultat.** Kontrollen stoppet 3 av 15 tekster, alle på regel 1 og
utsagnet «Ingen sjekk ga …» om én sjekk, som styrkeregelen leser som styrke
0. Utsagnet var riktig i alle tre. Av de 12 som besto, sier tre at både
trenden og interessen ga utslag der bare trenden ga det, og kontrollen
sjekker ikke utsagn om én sjekk. Fem sier «minst» om dagene uten at
grunnlaget har merket, og én forklarer det med «fordi feltet dager er
minst». Ingen tekst nevner hovedindeksen, bransjen eller antallet aksjer, og
ingen gir råd eller gjetter på en årsak som nyheter. Tekstene står bare i
kopien og er ikke ført her.

*Presisert 2026-10-25:* talt på nytt i `data/db/ki-proeve-v3.db`, åpnet bare
for lesing og med samme sha256 før og etter. Ingen av de 15 grunnlagene har
`dager_merke`, og seks tekster sier «minst» om dagene: DNB, FRO, VAR, GJF og
DNO sier «minst» foran et antall børsdager, og TEL er en sjette, med «fordi
feltet dager er minst». «Fem» over er de fem med «minst» foran et antall, og
«én» er TEL. Alle seks besto kontrollen. De 9 med feil i tabellen i §44 er
MOWI, ORK og SALM om interessen og disse seks, og ingen tekst er telt to
ganger. Det er de samme seks som spesifikasjonen 10.2e nevner.

Versjon 3 besto færre enn versjon 2 på samme dag, så den flettes ikke etter
beslutningen 16.10 kl. 23:51 (2), og kontrollen stoppet tre, som er grensen i
instruksjonen kl. 20:00.

## 44. Prøvekjøringen av prompten versjon 3, rettet (2026-10-24)

**Metode.** Som i §43, etter gruppens svar 24.10 kl. 21:49: versjon 3 rettes
og prøvekjøres på nytt, og flettes bare hvis færre enn tre tekster stoppes og
ingen tekst sier feil om en sjekk eller om dagene. Prompten ber om navnet på
sjekken når teksten sier noe om én sjekk, «ingen sjekk» bare ved styrke 0,
hver sjekk slik fortegnet er, og «minst» om dagene bare med merket, og da
alltid. Kontrollen sjekker utsagn om én sjekk mot fortegnet, leser «ingen sjekk
ga utslag på» en sjekk som utsagn om den sjekken, og sjekker «minst» mot merket
(spesifikasjonen 10.2e, «Rettingen»). Basen ble kopiert med skallet på main til
`data/db/ki-proeve-v3b.db` kl. 21:52, før grenen (regel 22), med samme sha256
som `ose.db`. Kopien hadde de 15 radene med versjon 2 fra kveldshentingen
23.10, alle bestått. De ble slettet i kopien, og bare der, med utløseren
`ki_logg_slettes_ikke` tatt bort og satt inn igjen. Bare KI-steget ble kjørt
mot kopien for børsdagen 23.10, med den ekte klokka, fra et skript utenfor
repoet, og tiden per kall ble tatt med `time.monotonic()`. Ingen kall til
EODHD: kvoten sto på 20 brukt kl. 21:51, og steget leser bare basen. sha256
for `data/db/ose.db` var den samme før og etter (`e3184c07…f4a4`).

Hver av de 15 tekstene er også lest mot grunnlaget: hver sjekk, dagene og
«minst». Tekstene fra §34 (i `ki-proeve-v2.db`) og §43 (i `ki-proeve-v3.db`)
ble lest på samme måte 24.10, så raden om feil som slapp gjennom gjelder alle
tre.

| | §34, versjon 2, 16.10 | §43, versjon 3, 23.10 | §44, versjon 3 rettet, 23.10 |
|---|---:|---:|---:|
| Kjørt | 23:43–23:44 | 20:31:25–20:31:36 | 22:05:12–22:05:22 |
| Besto kontrollen | 15 | 12 | 11 |
| Stoppet av kontrollen | 0 | 3 | 4 |
| Modellen feilet | 0 | 0 | 0 |
| Median tid per tekst | 0,77 s | 0,73 s | 0,65 s |
| Lengste kall | 81,36 s (det første, med innlasting) | 1,01 s (modellen var lastet) | 0,85 s (modellen var lastet) |
| Tekster med feil som slapp gjennom | 0 | 9 | 0 |

§44: `maskinvare` `gpu` for alle 15 og «100% GPU» i `ollama ps`,
`gemma4:e4b` med `modell_id` `dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene
har `promptversjon` 3. I §43 var de 9 de tre som sa at interessen ga utslag
der bare trenden ga det, og seks som sa «minst» uten merket. Med kontrollen
fra 10.2e rettet stoppes alle ni, og alle 15 tekstene fra §34 består.

**Resultat.** Kontrollen stoppet 4 av 15. Tre sa «minst én børsdag» uten at
grunnlaget har merket, og én sa «det tredje på rad» der dagene er 1, som punkt
2 stopper. Ingen av de 11 som besto, sier feil om en sjekk eller om dagene,
og ingen bruker «minst» eller «ingen sjekk» om én sjekk. Ingen tekst nevner
hovedindeksen, bransjen eller antallet aksjer, og ingen gir råd eller gjetter
på en årsak. Tekstene står bare i kopien og er ikke ført her.

Fire stoppet er over grensen i gruppens svar kl. 21:49 (færre enn tre), så
versjon 3 flettes ikke. Den består også færre enn versjon 2 på samme dag (15),
etter beslutningen 16.10 kl. 23:51 (2).

## 45. Prøvekjøringen av prompten versjon 3 med ferdig ordlyd for dagene (2026-10-25)

**Metode.** Som i §44, etter gruppens svar 24.10 kl. 23:23: ett forsøk til med
versjon 3, der modellen får ferdig ordlyd for dagene og aldri skriver dem med
egne ord. Den flettes bare med 15 av 15 og ingen tekst med feil, etter
beslutningen 16.10 kl. 23:51 (2). Ordlyden lages av dagene og merket: «i dag
for første gang», «i N børsdager på rad», «i minst 1 børsdag» og «i minst N
børsdager». Prompten har den på en egen linje etter opplysningene, og «minst»
står ikke i reglene. Kontrollen tar ordlyden ut av teksten og stopper dagene i
annen form, også ordenstall som «det tredje på rad» og «det første signalet»
(spesifikasjonen 10.2e, «Tredje forsøk»). Basen ble kopiert med skallet på main
til `data/db/ki-proeve-v3c.db` søndag 25.10 kl. 00:04:21, før grenen (regel
22), med samme sha256 som `ose.db`. Kopien hadde de 15 radene med versjon 2 fra
kveldshentingen 23.10, alle bestått. De ble slettet i kopien, og bare der, med
utløseren `ki_logg_slettes_ikke` tatt bort og satt inn igjen. Bare KI-steget
ble kjørt mot kopien for børsdagen 23.10, med den ekte klokka, fra et skript
utenfor repoet, og tiden per kall ble tatt med `time.monotonic()`. Ingen kall
til EODHD: kvoten sto på 20 brukt kl. 00:02, og steget leser bare basen.
sha256 for `data/db/ose.db` var den samme før og etter (`e3184c07…f4a4`).

Hver av de 15 tekstene er lest mot grunnlaget: hver sjekk og dagene. Med
kontrollen fra 10.2e a) består fortsatt alle 15 tekstene fra §34. Av tekstene
fra §43 stoppes 13 og fra §44 14, de fleste fordi de skrev dagene med egne ord,
som «i to børsdager» og «i ett børsdag».

| | §34, versjon 2, 16.10 | §43, versjon 3, 23.10 | §44, versjon 3 rettet, 23.10 | §45, versjon 3 med ordlyden, 23.10 |
|---|---:|---:|---:|---:|
| Kjørt | 23:43–23:44 | 20:31:25–20:31:36 | 22:05:12–22:05:22 | 00:20:45–00:20:56 |
| Besto kontrollen | 15 | 12 | 11 | 13 |
| Stoppet av kontrollen | 0 | 3 | 4 | 2 |
| Modellen feilet | 0 | 0 | 0 | 0 |
| Median tid per tekst | 0,77 s | 0,73 s | 0,65 s | 0,73 s |
| Lengste kall | 81,36 s (det første, med innlasting) | 1,01 s (modellen var lastet) | 0,85 s (modellen var lastet) | 0,96 s (modellen var lastet) |
| Tekster med feil som slapp gjennom | 0 | 9 | 0 | 0 |

§45: `maskinvare` `gpu` for alle 15 og «100% GPU» i `ollama ps`,
`gemma4:e4b` med `modell_id` `dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene
har `promptversjon` 3.

**Resultat.** Kontrollen stoppet 2 av 15, VAR og TEL, begge på «det første
signalet» der dagene er 1: dagene med egne ord ved siden av ordlyden. Ingen av
de 13 som besto, sier feil om en sjekk eller om dagene. Alle 13 nevner dagene
med ordlyden, men ti setter den klønete inn i setningen: ni i anførselstegn
etter et ekstra «i», som «i "i 2 børsdager på rad"», og én med «i i 2
børsdager på rad». Ingen tekst nevner hovedindeksen, bransjen eller antallet
aksjer, og ingen gir råd eller gjetter på en årsak. Tekstene står bare i
kopien og er ikke ført her.

13 av 15 er under kravet i gruppens svar kl. 23:23 (15 av 15), så versjon 3
flettes ikke. Den består også færre enn versjon 2 på samme dag (15), etter
beslutningen 16.10 kl. 23:51 (2).

## 46. Prøvekjøringen av prompten versjon 3 uten dagene (2026-10-25)

**Metode.** Som i §45, etter gruppens svar 25.10 kl. 00:50 og 00:51: et fjerde
forsøk med versjon 3, der modellen ikke får dagene og ikke nevner dem. Appen
skriver dagene selv i en setning rett under KI-teksten på aksjesiden. Den
flettes bare med 15 av 15 og ingen tekst med feil. Grunnlaget har fortegnene,
styrken, retningen, hovedindeksen, antallet aksjer som steg og falt, og
bransjen, men ikke `dager` eller `dager_merke`. Prompten sier at teksten ikke
sier hvor lenge signalet har vart, om det er nytt, eller om det er første gang.
Kontrollen stopper dagene i enhver form (spesifikasjonen 10.2e, «Fjerde
forsøk»). Basen ble kopiert med skallet på main til
`data/db/ki-proeve-v3d.db` søndag 25.10 kl. 00:56:04, før grenen (regel 22),
med samme sha256 som `ose.db`. Kopien hadde de 15 radene med versjon 2 fra
kveldshentingen 23.10, alle bestått. De ble slettet i kopien, og bare der, med
utløseren `ki_logg_slettes_ikke` tatt bort og satt inn igjen. Bare KI-steget
ble kjørt mot kopien for børsdagen 23.10, med den ekte klokka, fra et skript
utenfor repoet, og tiden per kall ble tatt med `time.monotonic()`. Ingen kall
til EODHD: kvoten sto på 20 brukt kl. 00:55, og steget leser bare basen.
sha256 for `data/db/ose.db` var den samme før og etter (`e3184c07…f4a4`).

Hver av de 15 tekstene er lest mot grunnlaget: hver sjekk, og at dagene ikke
nevnes. Med kontrollen fra 10.2e a) består fortsatt alle 15 tekstene fra §34.
Av tekstene fra §43 består 2, fra §44 1 og fra §45 ingen, fordi de nevner
dagene.

| | §34, versjon 2, 16.10 | §43, versjon 3, 23.10 | §44, versjon 3 rettet, 23.10 | §45, versjon 3 med ordlyden, 23.10 | §46, versjon 3 uten dagene, 23.10 |
|---|---:|---:|---:|---:|---:|
| Kjørt | 23:43–23:44 | 20:31:25–20:31:36 | 22:05:12–22:05:22 | 00:20:45–00:20:56 | 01:15:01–01:15:17 |
| Besto kontrollen | 15 | 12 | 11 | 13 | 15 |
| Stoppet av kontrollen | 0 | 3 | 4 | 2 | 0 |
| Modellen feilet | 0 | 0 | 0 | 0 | 0 |
| Median tid per tekst | 0,77 s | 0,73 s | 0,65 s | 0,73 s | 0,43 s |
| Lengste kall | 81,36 s (det første, med innlasting) | 1,01 s (modellen var lastet) | 0,85 s (modellen var lastet) | 0,96 s (modellen var lastet) | 9,27 s |
| Tekster med feil som slapp gjennom | 0 | 9 | 0 | 0 | 0 |

§46: `maskinvare` `gpu` for alle 15 og «100% GPU» i `ollama ps`,
`gemma4:e4b` med `modell_id` `dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene
har `promptversjon` 3. Hvilket kall som tok 9,27 s, ble ikke ført.

**Resultat.** Kontrollen stoppet ingen av de 15. Ingen tekst sier feil om en
sjekk, og ingen nevner dagene. To forklarer styrken («Styrken er tre, fordi
alle tre sjekkene ga et utslag»), og VAR forklarer også regelen for hver
sjekk, i samsvar med fortegnene. Ingen tekst nevner hovedindeksen, bransjen
eller antallet aksjer, og ingen gir råd eller gjetter på en årsak. Tekstene
står bare i kopien og er ikke ført her.

15 av 15 er kravet i gruppens svar 25.10 kl. 00:51, og versjon 3 består like
mange som versjon 2 på samme dag (15), etter beslutningen 16.10 kl. 23:51 (2).

**Kjørt på nytt etter gjennomgangen 25.10 kl. 11.** Gjennomgangen strammet
inn kontrollen for dagene (spesifikasjonen 10.2e, «Gjennomgangen 25.10 kl.
11»): «de siste N dager» med et annet tall enn 20 og 50, et vindu etter et
verb om varighet, og flere former uten tall, som «igjen», «forrige børsdag»
og «det nye signalet». Prompten er ikke endret. Basen ble kopiert med
skallet på main til `data/db/ki-proeve-v3e.db` søndag 25.10 kl. 11:32:48,
med samme sha256 som `ose.db`, og kjørt på samme måte som over, kl.
11:32:56–11:33:22: 15 besto, 0 ble stoppet, og modellen feilet for 0. Median
0,47 s per tekst og lengste kall 18,61 s. Hvilket kall det var, ble ikke
ført. Alle 15 radene har `promptversjon` 3, `maskinvare` `gpu`, `gemma4:e4b`
med `modell_id` `dc35e8d9c606` og Ollama 0.35.1. Hver tekst er lest mot
grunnlaget: ingen sier feil om en sjekk, og ingen nevner dagene. sha256 for
`ose.db` var den samme før og etter. Med den nye kontrollen består fortsatt
15 fra §34, 2 fra §43, 1 fra §44, 0 fra §45 og 15 fra den første kjøringen i
§46, og de 13 demotekstene får samme utfall som før.

**Kjørt på nytt etter gjennomgangen 25.10 kl. 13.** Gruppens svar kl. 12:12
tok «for første gang» ut av setningen appen skriver, og gjennomgangen fant at
kontrollen slapp appens nye setning for 1 dag fra modellen, «Signalet ble
slik i dag.» og «Signalet ble slik denne dagen.» (ECH1 i spesifikasjonen
10.2e). Kontrollen stopper dem nå, og prompten er ikke endret. Basen ble
kopiert med skallet til `data/db/ki-proeve-v3f.db` søndag 25.10 kl. 12:59:44,
med grenen sjekket ut, men uten kode fra den, og med samme sha256 som
`ose.db`. Kjørt på samme måte som over, kl. 12:59:44–13:00:05: 15 besto, 0
ble stoppet, og modellen feilet for 0. Median 0,47 s per tekst og lengste
kall 13,41 s. Hvilket kall det var, ble ikke ført. Alle 15 radene har
`promptversjon` 3, `maskinvare` `gpu`, `gemma4:e4b` med `modell_id`
`dc35e8d9c606` og Ollama 0.35.1. Hver tekst er lest mot grunnlaget: ingen
sier feil om en sjekk, og ingen nevner dagene. sha256 for `ose.db` var den
samme før og etter. Med den nye kontrollen består fortsatt 15 fra §34, 2 fra
§43, 1 fra §44, 0 fra §45, 15 fra hver av de to kjøringene i §46 over, og 13
av de 13 demotekstene.

## 47. Prøvekjøringen av prompten versjon 3 med den nye grunnen (2026-10-25)

**Metode.** Som i §46, etter gruppens svar 25.10 kl. 18:34 og 18:35
(spesifikasjonen 10.2f): siden sier ikke lenger «for første gang», så grunnen
i prompten er nå «Siden sier under teksten hvor lenge signalet har vart.»
Regelen for modellen står, og `PROMPTVERSJON` står som «3», fordi ingen tekst
i `ose.db` var laget med versjon 3. Kontrollen er ikke endret. Basen ble
kopiert med skallet på main til `data/db/ki-proeve-v3g.db` søndag 25.10 kl.
19:13:44, før grenen (regel 22), med samme sha256 som `ose.db`. Ingen KI-rad i
kopien hadde `promptversjon` 3: alle 75 hadde 2. Kopien hadde de 15 radene med
versjon 2 fra kveldshentingen 23.10, alle bestått. De ble slettet i kopien, og
bare der, med utløseren `ki_logg_slettes_ikke` tatt bort og satt inn igjen.
Bare KI-steget ble kjørt mot kopien for børsdagen 23.10, med den ekte klokka,
fra et skript utenfor repoet, og tiden per kall ble tatt med
`time.monotonic()`. Ingen kall til EODHD: kvoten sto på 0 brukt i dag (GMT)
kl. 19:11, og steget leser bare basen. sha256 for `data/db/ose.db` var den
samme før og etter (`e3184c07…f4a4`).

Hver av de 15 tekstene er lest mot grunnlaget: hver sjekk, og at dagene ikke
nevnes. 9 av de 15 er ordrett de samme som i den siste kjøringen i §46
(`ki-proeve-v3f.db`), og 6 er endret. Tabellen viser den første kjøringen
i §46, så tallet 9 gjelder ikke den kolonnen (gjennomgangen, BH6).

| | §34, versjon 2, 16.10 | §43, versjon 3, 23.10 | §44, versjon 3 rettet, 23.10 | §45, versjon 3 med ordlyden, 23.10 | §46, versjon 3 uten dagene, 23.10 | §47, versjon 3 med den nye grunnen, 23.10 |
|---|---:|---:|---:|---:|---:|---:|
| Kjørt | 23:43–23:44 | 20:31:25–20:31:36 | 22:05:12–22:05:22 | 00:20:45–00:20:56 | 01:15:01–01:15:17 | 19:19:04–19:19:12 |
| Besto kontrollen | 15 | 12 | 11 | 13 | 15 | 15 |
| Stoppet av kontrollen | 0 | 3 | 4 | 2 | 0 | 0 |
| Modellen feilet | 0 | 0 | 0 | 0 | 0 | 0 |
| Median tid per tekst | 0,77 s | 0,73 s | 0,65 s | 0,73 s | 0,43 s | 0,46 s |
| Lengste kall | 81,36 s (det første, med innlasting) | 1,01 s (modellen var lastet) | 0,85 s (modellen var lastet) | 0,96 s (modellen var lastet) | 9,27 s (hvilket kall, ble ikke ført) | 1,02 s (kall nr. 13, modellen var lastet) |
| Tekster med feil som slapp gjennom | 0 | 9 | 0 | 0 | 0 | 0 |

§46-kolonnen er den første kjøringen. De to kjøringene på nytt i §46 ga også
15 besto, 0 stoppet og 0 der modellen feilet. §47: `maskinvare` `gpu` for alle
15 og «100% GPU» i `ollama ps`, `gemma4:e4b` med `modell_id` `dc35e8d9c606`,
og Ollama 0.35.1. Alle 15 radene har `promptversjon` 3.

**Resultat.** Kontrollen stoppet ingen av de 15. Ingen tekst sier feil om en
sjekk, og ingen nevner dagene. To forklarer også regelen for hver sjekk, i
samsvar med fortegnene. Ingen tekst nevner hovedindeksen, bransjen eller
antallet aksjer, og ingen gir råd eller gjetter på en årsak. Tekstene står
bare i kopien og er ikke ført her.

15 av 15 er kravet i gruppens svar 25.10 kl. 00:51. Versjonen består like
mange som de 15 radene med versjon 2 fra kveldshentingen 23.10 i kopien, alle
bestått, etter punkt 2 i beslutningen 16.10 kl. 23:51 (gjennomgangen, BH7).
Utløseren `ki_logg_slettes_ikke` ble satt inn igjen med den samme definisjonen
fra `sqlite_master`, og skriptet sjekket at den fantes etterpå.

## 48. Prøvekjøringen av prompten versjon 3 med regelen for retningen Ingen (2026-10-25)

**Metode.** Som i §47, etter gruppens svar 25.10 kl. 19:54 og 19:56
(spesifikasjonen 10.2g): modellen skrev retningen Ingen som et ord i
setningen, «Signalet er Ingen, fordi …», så prompten har nå regelen «- Når
retningen er Ingen, skriv at signalet ikke har noen retning.» `PROMPTVERSJON`
står som «3», fordi ingen tekst i `ose.db` var laget med versjon 3.
Kontrollen er ikke endret. Basen ble kopiert med skallet på main til
`data/db/ki-proeve-v3h.db` søndag 25.10 kl. 20:13:43, før grenen (regel 22),
med samme sha256 som `ose.db`. Ingen KI-rad i kopien hadde `promptversjon` 3:
alle 75 hadde 2. Kopien hadde de 15 radene med versjon 2 fra kveldshentingen
23.10, alle bestått. De ble slettet i kopien, og bare der, med utløseren
`ki_logg_slettes_ikke` tatt bort og satt inn igjen med den samme definisjonen
fra `sqlite_master`, og skriptet sjekket at den fantes etterpå. Bare KI-steget
ble kjørt mot kopien for børsdagen 23.10, med den ekte klokka, fra et skript
utenfor repoet, og tiden per kall ble tatt med `time.monotonic()`. Ingen kall
til EODHD: kvoten sto på 0 brukt i dag (GMT) kl. 20:11, og steget leser bare
basen. sha256 for `data/db/ose.db` var den samme før og etter
(`e3184c07…f4a4`).

Hver av de 15 tekstene er lest mot grunnlaget: hver sjekk, at dagene ikke
nevnes, og om «Ingen» står som et ord (med stor forbokstav, som retningen i
opplysningene). 7 av de 15 er ordrett de samme som i §47
(`ki-proeve-v3g.db`), og 8 er endret.

| | §34, versjon 2, 16.10 | §43, versjon 3, 23.10 | §44, versjon 3 rettet, 23.10 | §45, versjon 3 med ordlyden, 23.10 | §46, versjon 3 uten dagene, 23.10 | §47, versjon 3 med den nye grunnen, 23.10 | §48, versjon 3 med regelen for Ingen, 23.10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kjørt | 23:43–23:44 | 20:31:25–20:31:36 | 22:05:12–22:05:22 | 00:20:45–00:20:56 | 01:15:01–01:15:17 | 19:19:04–19:19:12 | 20:23:20–20:23:38 |
| Besto kontrollen | 15 | 12 | 11 | 13 | 15 | 15 | 15 |
| Stoppet av kontrollen | 0 | 3 | 4 | 2 | 0 | 0 | 0 |
| Modellen feilet | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Median tid per tekst | 0,77 s | 0,73 s | 0,65 s | 0,73 s | 0,43 s | 0,46 s | 0,46 s |
| Lengste kall | 81,36 s (det første, med innlasting) | 1,01 s (modellen var lastet) | 0,85 s (modellen var lastet) | 0,96 s (modellen var lastet) | 9,27 s (hvilket kall, ble ikke ført) | 1,02 s (kall nr. 13, modellen var lastet) | 11,44 s (kall nr. 1) |
| Tekster med feil som slapp gjennom | 0 | 9 | 0 | 0 | 0 | 0 | 0 |

§48: `maskinvare` `gpu` for alle 15, `gemma4:e4b` med `modell_id`
`dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene har `promptversjon` 3.
Om modellen ble lastet inn ved kall nr. 1 i §48, ble ikke ført
(gjennomgangen, BH11). Demotekstene var laget kl. 20:17:51–20:18:20, fem
minutter før.

**Resultat.** Kontrollen stoppet ingen av de 15. Ingen tekst sier feil om en
sjekk, og ingen nevner dagene. To av de 15 har retningen Ingen (styrke 0), og
begge sier at signalet ikke har noen retning, med «ingen retning». «Ingen»
står som et ord i 0 av de 15, mot 2 av 15 i §47, de samme to aksjene. Ingen
tekst nevner hovedindeksen, bransjen eller antallet aksjer, og ingen gir råd
eller gjetter på en årsak. Tekstene står bare i kopien og er ikke ført her.

15 av 15 er kravet i gruppens svar 25.10 kl. 00:51. Versjonen består like
mange som de 15 radene med versjon 2 fra kveldshentingen 23.10 i kopien, alle
bestått, etter punkt 2 i beslutningen 16.10 kl. 23:51.

Regelen for retningen Ingen er prøvd på 2 av de 15, i én kjøring, og på 1
demotekst (SLVP). Det viser at modellen fulgte regelen her, ikke at den
gjør det hver gang. Kontrollen stopper ikke «Signalet er Ingen», fordi det
er riktig retning (gjennomgangen, BH4, BH12 og ECH4).

## 49. Prøvekjøringen av prompten versjon 3 med ordstillingen og rekkefølgen (2026-10-25)

**Metode.** Som i §48, etter gruppens svar 25.10 kl. 20:54 (spesifikasjonen
10.2h): modellen skrev «fordi trenden ga ikke utslag» og nevnte ikke alltid
sjekkene i fast rekkefølge, så prompten har nå to linjer til blant reglene:
«- Etter «fordi» står «ikke» foran verbet, for eksempel «fordi trenden ikke
ga utslag».» og «- Når du nevner flere sjekker, ta dem i rekkefølgen trend,
bevegelse og interesse.» `PROMPTVERSJON` står som «3», fordi ingen tekst i
`ose.db` var laget med versjon 3. Kontrollen er ikke endret. Basen ble
kopiert med skallet på main til `data/db/ki-proeve-v3i.db` søndag 25.10
kl. 21:36:36, før grenen (regel 22), med samme sha256 som `ose.db`. Ingen
KI-rad i kopien hadde `promptversjon` 3: alle 75 hadde 2. Kopien hadde de 15
radene med versjon 2 fra kveldshentingen 23.10, alle bestått. De ble slettet
i kopien, og bare der, med utløseren `ki_logg_slettes_ikke` tatt bort og satt
inn igjen med den samme definisjonen fra `sqlite_master`, og skriptet sjekket
at den fantes etterpå. Bare KI-steget ble kjørt mot kopien for børsdagen
23.10, med den ekte klokka, fra et skript utenfor repoet, og tiden per kall
ble tatt med `time.monotonic()`. Ingen kall til EODHD: kvoten sto på 0 brukt
i dag (GMT) kl. 21:34, og steget leser bare basen. sha256 for
`data/db/ose.db` var den samme før og etter (`e3184c07…f4a4`).

Hver av de 15 tekstene er lest mot grunnlaget: hver sjekk, og at dagene ikke
nevnes. Tekstene i §48 (`ki-proeve-v3h.db`) og §49 er telt for «fordi» med
«ikke» etter verbet, som «fordi trenden ga ikke utslag», og for sjekker
nevnt i en annen rekkefølge enn trend, bevegelse og interesse. 10 av de 15
er ordrett de samme som i §48, og 5 er endret.

| | §34, versjon 2, 16.10 | §43, versjon 3, 23.10 | §44, versjon 3 rettet, 23.10 | §45, versjon 3 med ordlyden, 23.10 | §46, versjon 3 uten dagene, 23.10 | §47, versjon 3 med den nye grunnen, 23.10 | §48, versjon 3 med regelen for Ingen, 23.10 | §49, versjon 3 med ordstillingen og rekkefølgen, 23.10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Kjørt | 23:43–23:44 | 20:31:25–20:31:36 | 22:05:12–22:05:22 | 00:20:45–00:20:56 | 01:15:01–01:15:17 | 19:19:04–19:19:12 | 20:23:20–20:23:38 | 21:41:47–21:41:54 |
| Besto kontrollen | 15 | 12 | 11 | 13 | 15 | 15 | 15 | 15 |
| Stoppet av kontrollen | 0 | 3 | 4 | 2 | 0 | 0 | 0 | 0 |
| Modellen feilet | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Median tid per tekst | 0,77 s | 0,73 s | 0,65 s | 0,73 s | 0,43 s | 0,46 s | 0,46 s | 0,44 s |
| Lengste kall | 81,36 s (det første, med innlasting) | 1,01 s (modellen var lastet) | 0,85 s (modellen var lastet) | 0,96 s (modellen var lastet) | 9,27 s (hvilket kall, ble ikke ført) | 1,02 s (kall nr. 13, modellen var lastet) | 11,44 s (kall nr. 1) | 0,69 s (kall nr. 1) |
| Tekster med feil som slapp gjennom | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| «fordi» med «ikke» etter verbet | | | | | | | 2 | 0 |
| Sjekker i en annen rekkefølge | | | | | | | 1 | 1 |
| Leddsetning med «ikke» etter verbet, alle konjunksjoner | | | | | | | 2 | 0 |

§49: `maskinvare` `gpu` for alle 15, `gemma4:e4b` med `modell_id`
`dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene har `promptversjon` 3.
Demotekstene var laget kl. 21:38:14–21:38:42, tre minutter før. De to
nederste radene i tabellen er bare telt for §48 og §49.

**Resultat.** Kontrollen stoppet ingen av de 15. Ingen tekst sier feil om en
sjekk, og ingen nevner dagene. «Fordi» med «ikke» etter verbet står i 0 av
de 15, mot 2 i §48, de to med retningen Ingen (DNB og TEL). Begge sier nå
«fordi trenden ikke ga utslag, bevegelsen ikke ga utslag, og interessen ikke
ga utslag». Tre andre (MOWI, ORK og SALM) har fått en leddsetning med «mens
bevegelsen og interessen ikke ga utslag», med «ikke» foran verbet. Én tekst
nevner sjekkene i en annen rekkefølge, i begge kjøringene: DNO nevner
trenden og interessen, som ga utslag, før bevegelsen, som ikke ga det.
Teksten er den samme i §48 og §49. Ingen tekst nevner hovedindeksen,
bransjen eller antallet aksjer, og ingen gir råd eller gjetter på en årsak.
Tekstene står bare i kopien og er ikke ført her.

15 av 15 er kravet i gruppens svar 25.10 kl. 00:51. Versjonen består like
mange som de 15 radene med versjon 2 fra kveldshentingen 23.10 i kopien,
alle bestått, etter punkt 2 i beslutningen 16.10 kl. 23:51.

Linja om ordstillingen er prøvd på 2 av de 15 der den gjaldt, i én
kjøring, og på 1 demotekst (SLVP). Linja om rekkefølgen ble ikke fulgt i
den ene teksten i §49 der den gjaldt (DNO). I demotekstene nevner FJSB, LSTF
og SGNT bevegelsen, som ga utslag, før trenden og interessen, mot 4 av 13
før (de tre og HVDO). Kontrollen håndhever ingen av de to linjene.

*Rettet 2026-10-25 kl. 21:53 (gjennomgangen av 10.2h):* prompten i §49 hadde
avtrykket `ec166426…22d5` (`AVTRYKK["3"]`, commit `34b42d2`). Avtrykkene for
§43–§48 er ikke ført, og KI-loggen i kopiene har det ikke (BH1). Raden
«Leddsetning med «ikke» etter verbet, alle konjunksjoner» teller også
leddsetninger med «mens»: ingen tekst i §48 eller §49 har «mens … ga ikke»
(BH3). Linja om ordstillingen gjaldt 5 av de 15 i §49, der «ikke» står i en
leddsetning i setningen med «fordi» (DNB, TEL, MOWI, ORK og SALM), og alle
fem har «ikke» foran verbet. I demotekstene gjaldt den 5 av 13 (SLVP, HVDO,
FJSB, LSTF og SGNT), og alle fem har «ikke» foran verbet, mot 2 med «ikke»
etter verbet før (SLVP og LSTF) (ECH5). Om modellen var lastet ved kall nr. 1
i §49, ble ikke sjekket. Demokjøringen sluttet kl. 21:38:42 (BH11).
Klokkeslettene i §49 er norsk tid, UTC+1 fra 25.10, så kvotesjekken kl.
21:34 var 20:34 GMT (BH12).

## 50. 20 til fra lista over Oslo Børs, og alle 206 rangert (2026-10-25)

**Metode.** Som i §42: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden, som i §33.
Kallene ble gjort med `hent_api_nokkel` og `hent_ett_symbol` importert fra
`src/fetch_prices.py`, fra et skript utenfor repoet som leste kvoten
(`hent_kvote`, gratis) før og etter hvert kall. Det skulle stoppe hvis
`apiRequestsDate` etter et kall ikke var 2026-10-25, hvis 20 kall var brukt
25.10 før et kall, eller hvis `extraLimit` endret seg, så verken bonuskvoten
eller morgendagens kvote kunne brukes (NFR-01). `src/fetch_prices.py` ble ikke
kjørt, og ingenting ble skrevet til basen (AD-7). Målingen ble kjørt søndag
25.10 kl. 23:36:59–23:37:56 norsk tid (UTC+1), 22:36–22:37 GMT, en dag uten
henting, med alle de 20 kallene i dagskvoten 25.10 i GMT. Gruppens svar 25.10
kl. 21:48 ga kallene (under story 2.12 i `epics.md`).

**Utvalget.** De 20 er de 20 neste med typen «Common Stock» i lista over
aksjene på Oslo Børs fra §40 (`data/proever/symbolliste-OL-2026-10-22.json`),
i rekkefølgen i svaret, som ikke står i rangeringen i §42, etter CAVEN (plass
59). Lista ble lest lokalt, uten nytt kall. Ingen «Common Stock» før CAVEN
var urangert. De 20 er plass 62–101 i lista, de neste i alfabetet etter `Code`,
ikke et utvalg etter størrelse. De «Common Stock» mellom plass 60 og 101 som
alt er rangert, ble hoppet over. Navnet står uten selskapsformen (AS, ASA, A/S
og AB), og det harde mellomrommet i «Cyviz AS» i lista er tatt bort. Resten av
lista er ikke ført her.

**Grunnen** er som i §42: story 2.12, der brukeren velger egne aksjer bare fra
lista (svaret 22.10 kl. 23:14), og 2.13, kommandoen som måler omsetning.

**Kostnad.** 20 kall, tatt av dagskvoten 25.10. Før målingen sto
`apiRequests` på 20 med `apiRequestsDate` 2026-10-24, altså 0 brukt 25.10 i
GMT, og `extraLimit` på 463. Etter første kall sto `apiRequests` på 1 med
datoen 2026-10-25, og etter hvert kall gikk `apiRequests` opp med 1. Etter
målingen er `apiRequests` 20 med datoen 2026-10-25, og `extraLimit` fortsatt
463. Ingen kall feilet, og alle 20 ga rader. Ingen dagskall er igjen 25.10.

**Rådata.** `data/raa/maaling-raa-2026-10-25.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass i lista | Handelsdager | Dager uten volum | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 206 |
|---|---|---:|---:|---:|---:|---|---|---:|
| CODE | CodeLab Capital | 62 | 67 | 0 | 0,0 MNOK | Nei | Nei | 192 |
| CONTX | ContextVision | 63 | 67 | 1 | 0,1 MNOK | Nei | Nei | 178 |
| CYVIZ | Cyviz | 66 | 67 | 1 | 0,0 MNOK | Nei | Nei | 190 |
| DDRIL | Dolphin Drilling | 67 | 67 | 0 | 1,6 MNOK | Nei | Nei | 126 |
| DELIA | Dellia Grp | 68 | 67 | 0 | 1,9 MNOK | Nei | Nei | 122 |
| DSRT | Desert Control | 73 | 67 | 0 | 1,1 MNOK | Nei | Nei | 132 |
| EAM | EAM Solar | 75 | 67 | 0 | 1,3 MNOK | Nei | Nei | 129 |
| EIOF | Eidesvik Offshore | 76 | 67 | 0 | 0,1 MNOK | Nei | Nei | 171 |
| ELABS | Elliptic Laboratories | 77 | 67 | 0 | 0,5 MNOK | Nei | Nei | 143 |
| ELOO | Elopak | 81 | 14 | 0 | 0,0 MNOK | Nei | Nei | 201 |
| ENERG | Energeia | 83 | 67 | 22 | 0,0 MNOK | Nei | Nei | 203 |
| ENSU | Ensurge Micropower | 85 | 67 | 0 | 0,3 MNOK | Nei | Nei | 153 |
| EQVA | Eqva | 90 | 67 | 0 | 0,1 MNOK | Nei | Nei | 166 |
| EXTX | Exact Therapeutics | 91 | 67 | 1 | 0,0 MNOK | Nei | Nei | 193 |
| FFSB | Flekkefjord Sparebank | 92 | 67 | 0 | 0,0 MNOK | Nei | Nei | 189 |
| GEM | Green Minerals | 94 | 67 | 0 | 0,0 MNOK | Nei | Nei | 195 |
| GENT | Gentian Diagnostics | 96 | 67 | 0 | 0,1 MNOK | Nei | Nei | 179 |
| GEOS | Golden Energy Offshore Services | 97 | 67 | 4 | 0,1 MNOK | Nei | Nei | 164 |
| GIGA | Gigante Salmon | 98 | 67 | 0 | 0,2 MNOK | Nei | Nei | 159 |
| GOD | Goodtech | 101 | 67 | 0 | 0,6 MNOK | Nei | Nei | 142 |

19 av de 20 har 67 handelsdager, fra 2026-07-02 til 2026-10-02. ELOO har
bare 14, fra 2026-07-06 til 2026-09-30, og medianen for ELOO er tatt over de
14. Hvorfor svaret har så få dager, er ikke slått opp, og det er et åpent
punkt. Fem har dager med volum 0: ENERG 22, GEOS 4, og CONTX, CYVIZ og EXTX 1.
De dagene er tatt med i medianen med omsetning 0, som i §42. Ingen dag mangler
volumfeltet. Den høyeste medianen av de 20 er 1,9 MNOK (DELIA, plass 122), og
7 av dem har 0,0 MNOK avrundet. Ingen av de 20 er over 25 MNOK. Med de 20 er
37 av de 206 over 32 MNOK, og 41 over 25 MNOK, som i §42.

### Alle 206, rangert

De 186 fra §42 og de 20 over, alle i samme vindu. Tallene for de 186 er de
samme som i §42, i samme rekkefølge, med PLT og WWI som i rettingen 24.10;
bare plassnummeret er nytt der en av de 20 står foran. Der en av de 20 har
samme avrundede median som en av de 186, er den uavrundede medianen for den
regnet på nytt fra de lokale råfilene. Alle de 186 dette gjaldt, finnes i en
lokal råfil med samme vindu, ingen to har samme uavrundede median, og
rekkefølgen i §42 innenfor hver avrundet median er den samme som den
uavrundede gir. De 15 som ikke finnes i en lokal råfil med samme vindu, er de
15 i universet, og alle har en median over 25 MNOK, så ingen av de 20 har samme
avrundede median som dem. Ingen av de 20 er blant de 15 eller i OBX, som i §42.
Der en av de 20 har samme avrundede median som andre, står den med høyest
uavrundet median først: ARR foran DSRT; SPOG, AFK, OTEC og GOD, i den
rekkefølgen; ELABS, BCS, TEKNA og SBO, i den rekkefølgen; ENSU, ROGS, SNM,
AKVA og AGLX, i den rekkefølgen; ANDF, GIGA, HELG, RING, AKOBO og CAVEN, i den
rekkefølgen; GEOS, IWS, EQVA, 5PG, NOAP, SOAG, NORDH, EIOF, JAREN, BMA, CAPSL,
SKUE, NOHAL, ZAL, CONTX, GENT, BINT og BOR, i den rekkefølgen; og SNOR, BARRA,
ASA, ISLAX, POL, ACED, GKP, FFSB, CYVIZ, AURG, CODE, EXTX, BIEN, GEM, AFISH,
AIX, ABS, AASB, ABTEC, ELOO, BALT, ENERG, ADS, PYRUM og BSP, i den
rekkefølgen. DELIA, DDRIL og EAM har ingen andre på 1,9, 1,6 og 1,3 MNOK. De
andre likhetene står som i §42.

| # | Symbol | Selskap | Median omsetning (MNOK) | Blant de 15 | I OBX | Fra |
|---|---|---|---:|---|---|---|
| 1 | EQNR | Equinor | 937,9 | Ja | Ja | §17 |
| 2 | DNB | DNB Bank | 391,2 | Ja | Ja | §17 |
| 3 | KOG | Kongsberg Gruppen | 363,6 | Ja | Ja | §17 |
| 4 | AKRBP | Aker BP | 312,1 | Ja | Ja | §17 |
| 5 | FRO | Frontline | 303,2 | Ja | Ja | §17 |
| 6 | NHY | Norsk Hydro | 276,7 | Ja | Ja | §17 |
| 7 | VAR | Vår Energi | 252,9 | Ja | Ja | §17 |
| 8 | TEL | Telenor | 226,2 | Ja | Ja | §17 |
| 9 | YAR | Yara International | 213,1 | Ja | Ja | §17 |
| 10 | MOWI | Mowi | 187,5 | Ja | Ja | §17 |
| 11 | AKER | Aker | 150,5 | Nei | Ja | §15 |
| 12 | ORK | Orkla | 140,3 | Ja | Ja | §17 |
| 13 | NOD | Nordic Semiconductor | 132,5 | Nei | Ja | §16 |
| 14 | VEND | Vend Marketplaces | 108,7 | Nei | Ja | §16 |
| 15 | STB | Storebrand | 87,8 | Nei | Ja | §15 |
| 16 | SUBC | Subsea 7 | 83,7 | Nei | Ja | §15 |
| 17 | SALM | SalMar | 83,3 | Ja | Ja | §17 |
| 18 | BNOR | BlueNord | 78,4 | Nei | Ja | §16 |
| 19 | BWLPG | BW LPG | 70,4 | Nei | Ja | §15 |
| 20 | NAS | Norwegian Air Shuttle | 70,2 | Nei | Ja | §16 |
| 21 | GJF | Gjensidige Forsikring | 60,5 | Ja | Ja | §17 |
| 22 | KMAR | Kongsberg Maritime | 58,3 | Nei | Ja | §15 |
| 23 | HAUTO | Höegh Autoliners | 57,0 | Nei | Ja | §16 |
| 24 | KIT | Kitron | 56,5 | Nei | Nei | §18 |
| 25 | AUTO | AutoStore | 52,1 | Nei | Nei | §16 |
| 26 | TGS | TGS | 49,7 | Nei | Ja | §16 |
| 27 | WAWI | Wallenius Wilhelmsen | 47,6 | Nei | Nei | §16 |
| 28 | CMBTO | CMB.TECH | 47,6 | Nei | Nei | §16 |
| 29 | CRNA | Circio Holding | 47,5 | Nei | Nei | §30 |
| 30 | OET | Okeanis Eco Tankers | 46,1 | Nei | Nei | §16 |
| 31 | TOM | Tomra | 45,7 | Nei | Ja | §16 |
| 32 | DNO | DNO | 40,5 | Ja | Nei | §17 |
| 33 | BAKKA | Bakkafrost | 36,2 | Nei | Nei | §20 |
| 34 | HAFNI | Hafnia | 35,0 | Nei | Nei | §16 |
| 35 | DOFG | DOF Group | 34,0 | Nei | Nei | §16 |
| 36 | MPCC | MPC Container Ships | 33,9 | Ja | Nei | §17 |
| 37 | SCATC | Scatec | 33,2 | Nei | Nei | §18 |
| 38 | SB1NO | SpareBank 1 Sør-Norge | 31,7 | Nei | Nei | §16 |
| 39 | PROT | Protector Forsikring | 30,7 | Nei | Nei | §16 |
| 40 | HUNT | Hunter Group | 29,4 | Nei | Nei | §35 |
| 41 | CAPT | Capital Tankers | 28,4 | Nei | Nei | §18 |
| 42 | ELK | Elkem | 24,5 | Nei | Nei | §18 |
| 43 | ODL | Odfjell Drilling | 23,9 | Nei | Nei | §18 |
| 44 | NORBT | Norbit | 22,8 | Nei | Nei | §21 |
| 45 | HSHP | Himalaya Shipping | 22,1 | Nei | Nei | §23 |
| 46 | CADLR | Cadeler | 21,2 | Nei | Nei | §18 |
| 47 | SBNOR | Sparebanken Norge | 19,1 | Nei | Nei | §16 |
| 48 | MING | SpareBank 1 SMN | 17,8 | Nei | Nei | §16 |
| 49 | LSG | Lerøy Seafood Group | 17,5 | Nei | Nei | §20 |
| 50 | PEN | Panoro Energy | 17,5 | Nei | Nei | §27 |
| 51 | ZAP | Zaptec | 17,3 | Nei | Nei | §27 |
| 52 | ENH | SED Energy Holdings | 16,9 | Nei | Nei | §26 |
| 53 | TRMED | Thor Medical | 16,7 | Nei | Nei | §35 |
| 54 | LINK | LINK Mobility | 16,7 | Nei | Nei | §24 |
| 55 | HEX | Hexagon Composites | 16,2 | Nei | Nei | §27 |
| 56 | AKSO | Aker Solutions | 14,8 | Nei | Nei | §18 |
| 57 | COSH | Constellation Oil Services | 14,3 | Nei | Nei | §18 |
| 58 | EPR | Europris | 13,4 | Nei | Nei | §18 |
| 59 | SATS | Sats | 11,6 | Nei | Nei | §23 |
| 60 | NSKOG | Norske Skog | 10,9 | Nei | Nei | §27 |
| 61 | NAPA | Napatech | 10,3 | Nei | Nei | §27 |
| 62 | OMC | OMC Tankers | 10,2 | Nei | Nei | §35 |
| 63 | B2I | B2 Impact | 10,1 | Nei | Nei | §23 |
| 64 | OKEA | OKEA | 10,1 | Nei | Nei | §28 |
| 65 | VEI | Veidekke | 10,0 | Nei | Nei | §16 |
| 66 | AUSS | Austevoll Seafood | 9,7 | Nei | Nei | §20 |
| 67 | ENDUR | Endúr | 9,6 | Nei | Nei | §27 |
| 68 | ATEA | Atea | 9,4 | Nei | Nei | §18 |
| 69 | NONG | SpareBank 1 Nord-Norge | 9,2 | Nei | Nei | §18 |
| 70 | BRG | Borregaard | 8,8 | Nei | Nei | §18 |
| 71 | PEXIP | Pexip | 8,6 | Nei | Nei | §24 |
| 72 | SNI | Stolt-Nielsen | 8,3 | Nei | Nei | §18 |
| 73 | PLT | poLight | 8,3 | Nei | Nei | §35 |
| 74 | WWI | Wilh. Wilhelmsen Holding | 8,3 | Nei | Nei | §16 |
| 75 | ELMRA | Elmera Group | 8,0 | Nei | Nei | §27 |
| 76 | PLSV | Paratus Energy Services | 7,7 | Nei | Nei | §24 |
| 77 | BRUT | Bruton | 7,5 | Nei | Nei | §33 |
| 78 | SMOP | Smartoptics | 7,3 | Nei | Nei | §27 |
| 79 | NORCO | Norconsult | 7,0 | Nei | Nei | §18 |
| 80 | ELO | Elopak | 7,0 | Nei | Nei | §23 |
| 81 | ENVIP | Envipco | 6,8 | Nei | Nei | §35 |
| 82 | GSF | Grieg Seafood | 6,7 | Nei | Nei | §20 |
| 83 | MGN | Magnora | 6,6 | Nei | Nei | §36 |
| 84 | SOFF | Solstad Offshore | 6,3 | Nei | Nei | §26 |
| 85 | PRS | Prosafe | 6,1 | Nei | Nei | §36 |
| 86 | SNTIA | Sentia | 5,9 | Nei | Nei | §23 |
| 87 | SPOL | SpareBank 1 Østlandet | 5,2 | Nei | Nei | §16 |
| 88 | ODF | Odfjell SE | 5,2 | Nei | Nei | §21 |
| 89 | KCC | Klaveness Combination Carriers | 5,1 | Nei | Nei | §26 |
| 90 | MORLD | Moreld | 5,0 | Nei | Nei | §27 |
| 91 | SWON | SoftwareOne | 4,8 | Nei | Nei | §18 |
| 92 | ENTRA | Entra | 4,8 | Nei | Nei | §18 |
| 93 | BORR | Borr Drilling | 4,8 | Nei | Nei | §18 |
| 94 | BOUV | Bouvet | 4,5 | Nei | Nei | §27 |
| 95 | AFG | AF Gruppen | 4,3 | Nei | Nei | §18 |
| 96 | AKAST | Akastor | 4,1 | Nei | Nei | §30 |
| 97 | NEL | Nel | 4,1 | Nei | Nei | §28 |
| 98 | KID | Kid | 3,8 | Nei | Nei | §27 |
| 99 | PARB | Pareto Bank | 3,6 | Nei | Nei | §27 |
| 100 | BONHR | Bonheur | 3,6 | Nei | Nei | §21 |
| 101 | SOMA | Solstad Maritime | 3,5 | Nei | Nei | §18 |
| 102 | BWE | BW Energy | 3,4 | Nei | Nei | §18 |
| 103 | SEA1 | Sea1 Offshore | 3,3 | Nei | Nei | §27 |
| 104 | PNOR | PetroNor E&P | 3,3 | Nei | Nei | §36 |
| 105 | BWO | BW Offshore | 3,2 | Nei | Nei | §24 |
| 106 | NRC | NRC Group | 3,0 | Nei | Nei | §35 |
| 107 | NORAM | NorAm Drilling | 2,7 | Nei | Nei | §35 |
| 108 | VTURA | Ventura Offshore | 2,7 | Nei | Nei | §29 |
| 109 | KOA | Kongsberg Automotive | 2,7 | Nei | Nei | §35 |
| 110 | DFENS | Fjord Defence Group | 2,7 | Nei | Nei | §36 |
| 111 | ACR | Axactor | 2,6 | Nei | Nei | §29 |
| 112 | DVD | Deep Value Driller | 2,6 | Nei | Nei | §35 |
| 113 | MDATA | Magnora Data Center | 2,6 | Nei | Nei | §36 |
| 114 | SALME | Salmon Evolution | 2,5 | Nei | Nei | §20 |
| 115 | PHO | Photocure | 2,4 | Nei | Nei | §36 |
| 116 | MEDI | Medistim | 2,4 | Nei | Nei | §27 |
| 117 | GENO | General Oceans | 2,3 | Nei | Nei | §30 |
| 118 | ARCH | Archer | 2,3 | Nei | Nei | §35 |
| 119 | BOHUS | Bohus | 2,2 | Nei | Nei | §29 |
| 120 | APR | Appear | 2,0 | Nei | Nei | §36 |
| 121 | OTL | Odfjell Technology | 2,0 | Nei | Nei | §35 |
| 122 | DELIA | Dellia Grp | 1,9 | Nei | Nei | §50 |
| 123 | CLOUD | Cloudberry Clean Energy | 1,7 | Nei | Nei | §28 |
| 124 | ABG | ABG Sundal Collier | 1,7 | Nei | Nei | §29 |
| 125 | NTI | Norsk Titanium | 1,7 | Nei | Nei | §36 |
| 126 | DDRIL | Dolphin Drilling | 1,6 | Nei | Nei | §50 |
| 127 | INSTA | Instabank | 1,4 | Nei | Nei | §35 |
| 128 | BEWI | BEWI | 1,4 | Nei | Nei | §27 |
| 129 | EAM | EAM Solar | 1,3 | Nei | Nei | §50 |
| 130 | REACH | Reach Subsea | 1,2 | Nei | Nei | §35 |
| 131 | ARR | Arribatec Solutions | 1,1 | Nei | Nei | §42 |
| 132 | DSRT | Desert Control | 1,1 | Nei | Nei | §50 |
| 133 | MORG | Sparebanken Møre | 1,0 | Nei | Nei | §26 |
| 134 | AKBM | Aker BioMarine | 0,9 | Nei | Nei | §21 |
| 135 | 2020 | 2020 Bulkers | 0,9 | Nei | Nei | §41 |
| 136 | JACK | Jacktel | 0,8 | Nei | Nei | §36 |
| 137 | MULTI | Multiconsult | 0,7 | Nei | Nei | §28 |
| 138 | NKR | Nekkar | 0,7 | Nei | Nei | §36 |
| 139 | SPOG | Sparebanken Øst | 0,6 | Nei | Nei | §36 |
| 140 | AFK | Arendals Fossekompani | 0,6 | Nei | Nei | §21 |
| 141 | OTEC | Otello Corporation | 0,6 | Nei | Nei | §36 |
| 142 | GOD | Goodtech | 0,6 | Nei | Nei | §50 |
| 143 | ELABS | Elliptic Laboratories | 0,5 | Nei | Nei | §50 |
| 144 | BCS | Bergen Carbon Solutions | 0,5 | Nei | Nei | §42 |
| 145 | TEKNA | Tekna Holding | 0,5 | Nei | Nei | §36 |
| 146 | SBO | Selvaag Bolig | 0,5 | Nei | Nei | §33 |
| 147 | MAS | Måsøval | 0,4 | Nei | Nei | §27 |
| 148 | NOL | Northern Ocean | 0,4 | Nei | Nei | §35 |
| 149 | AZT | Arcticzymes Technologies | 0,4 | Nei | Nei | §42 |
| 150 | ALNG | Awilco LNG | 0,4 | Nei | Nei | §42 |
| 151 | AQUA | Aqualis | 0,4 | Nei | Nei | §42 |
| 152 | CAMBI | Cambi | 0,4 | Nei | Nei | §29 |
| 153 | ENSU | Ensurge Micropower | 0,3 | Nei | Nei | §50 |
| 154 | ROGS | Rogaland Sparebank | 0,3 | Nei | Nei | §30 |
| 155 | SNM | ShaMaran Petroleum | 0,3 | Nei | Nei | §28 |
| 156 | AKVA | AKVA group | 0,3 | Nei | Nei | §27 |
| 157 | AGLX | Agilyx | 0,3 | Nei | Nei | §35 |
| 158 | ANDF | Andfjord Salmon | 0,2 | Nei | Nei | §30 |
| 159 | GIGA | Gigante Salmon | 0,2 | Nei | Nei | §50 |
| 160 | HELG | SpareBank 1 Helgeland | 0,2 | Nei | Nei | §27 |
| 161 | RING | SpareBank 1 Ringerike Hadeland | 0,2 | Nei | Nei | §24 |
| 162 | AKOBO | Akobo Minerals | 0,2 | Nei | Nei | §42 |
| 163 | CAVEN | Cavendish Hydrogen | 0,2 | Nei | Nei | §42 |
| 164 | GEOS | Golden Energy Offshore Services | 0,1 | Nei | Nei | §50 |
| 165 | IWS | Integrated Wind Solutions | 0,1 | Nei | Nei | §35 |
| 166 | EQVA | Eqva | 0,1 | Nei | Nei | §50 |
| 167 | 5PG | 5Th Planet Games | 0,1 | Nei | Nei | §41 |
| 168 | NOAP | Nordic Aqua Partners | 0,1 | Nei | Nei | §36 |
| 169 | SOAG | SpareBank 1 Østfold Akershus | 0,1 | Nei | Nei | §26 |
| 170 | NORDH | Nordhealth | 0,1 | Nei | Nei | §35 |
| 171 | EIOF | Eidesvik Offshore | 0,1 | Nei | Nei | §50 |
| 172 | JAREN | Jæren Sparebank | 0,1 | Nei | Nei | §36 |
| 173 | BMA | Byggma | 0,1 | Nei | Nei | §36 |
| 174 | CAPSL | Co2 Capsol | 0,1 | Nei | Nei | §42 |
| 175 | SKUE | Skue Sparebank | 0,1 | Nei | Nei | §35 |
| 176 | NOHAL | Nordic Halibut | 0,1 | Nei | Nei | §36 |
| 177 | ZAL | Zalaris | 0,1 | Nei | Nei | §35 |
| 178 | CONTX | ContextVision | 0,1 | Nei | Nei | §50 |
| 179 | GENT | Gentian Diagnostics | 0,1 | Nei | Nei | §50 |
| 180 | BINT | Bevest | 0,1 | Nei | Nei | §35 |
| 181 | BOR | Borgestad A | 0,1 | Nei | Nei | §42 |
| 182 | SNOR | SpareBank 1 Nordmøre | 0,0 | Nei | Nei | §36 |
| 183 | BARRA | Barramundi Group | 0,0 | Nei | Nei | §42 |
| 184 | ASA | Atlantic Sapphire | 0,0 | Nei | Nei | §42 |
| 185 | ISLAX | Icelandic Salmon | 0,0 | Nei | Nei | §36 |
| 186 | POL | Polaris Media | 0,0 | Nei | Nei | §33 |
| 187 | ACED | Ace Digital | 0,0 | Nei | Nei | §42 |
| 188 | GKP | Gulf Keystone Petroleum | 0,0 | Nei | Nei | §27 |
| 189 | FFSB | Flekkefjord Sparebank | 0,0 | Nei | Nei | §50 |
| 190 | CYVIZ | Cyviz | 0,0 | Nei | Nei | §50 |
| 191 | AURG | Aurskog Sparebank | 0,0 | Nei | Nei | §42 |
| 192 | CODE | CodeLab Capital | 0,0 | Nei | Nei | §50 |
| 193 | EXTX | Exact Therapeutics | 0,0 | Nei | Nei | §50 |
| 194 | BIEN | Bien Sparebank | 0,0 | Nei | Nei | §42 |
| 195 | GEM | Green Minerals | 0,0 | Nei | Nei | §50 |
| 196 | AFISH | Arctic Fish Holding | 0,0 | Nei | Nei | §42 |
| 197 | AIX | Ayfie International | 0,0 | Nei | Nei | §42 |
| 198 | ABS | Arctic Bioscience | 0,0 | Nei | Nei | §41 |
| 199 | AASB | Aasen Sparebank | 0,0 | Nei | Nei | §41 |
| 200 | ABTEC | Aqua Bio Technology | 0,0 | Nei | Nei | §42 |
| 201 | ELOO | Elopak | 0,0 | Nei | Nei | §50 |
| 202 | BALT | Baltic Sea Properties | 0,0 | Nei | Nei | §42 |
| 203 | ENERG | Energeia | 0,0 | Nei | Nei | §50 |
| 204 | ADS | ADS Maritime Holding | 0,0 | Nei | Nei | §42 |
| 205 | PYRUM | Pyrum Innovations | 0,0 | Nei | Nei | §36 |
| 206 | BSP | Black Sea Property | 0,0 | Nei | Nei | §42 |

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 51. Fire til fra lista over Oslo Børs med kallene som var igjen, og plassen deres blant 210 (2026-10-26)

**Metode.** Som i §50: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden, som i §33.
Kallene ble gjort med `hent_api_nokkel` og `hent_ett_symbol` importert fra
`src/fetch_prices.py`, fra et skript utenfor repoet som leste kvoten
(`hent_kvote`, gratis) før og etter hvert kall. Det skulle stoppe hvis
`apiRequestsDate` ikke var 2026-10-26, hvis 20 kall var brukt 26.10 før et
kall, eller hvis `extraLimit` endret seg, så verken bonuskvoten eller
morgendagens kvote kunne brukes (NFR-01). `src/fetch_prices.py` ble ikke
kjørt, og ingenting ble skrevet til basen (AD-7). Målingen ble kjørt mandag
26.10 kl. 23:07:54–23:08:04 norsk tid (UTC+1), 22:07–22:08 GMT, etter
kveldshentingen, med de 4 kallene som var igjen i dagskvoten 26.10 i GMT.
Gruppens svar 26.10 kl. 22:22 ga kallene (under story 2.12 i `epics.md`).

**Utvalget.** De 4 er de 4 neste med typen «Common Stock» i lista over
aksjene på Oslo Børs fra §40 (`data/proever/symbolliste-OL-2026-10-22.json`),
i rekkefølgen i svaret, som ikke står i rangeringen i §50, etter GOD (plass
101). Lista ble lest lokalt, uten nytt kall. Ingen «Common Stock» før GOD var
urangert. De 4 er plass 102–108 i lista, de neste i alfabetet etter `Code`,
ikke et utvalg etter størrelse. GSF (104), HAFNI (106) og HAUTO (107) er
«Common Stock» som alt er rangert, og ble hoppet over. Navnet står uten
selskapsformen, som i §50; «GOLD ROAD INTL» står som i lista. Resten av lista
er ikke ført her.

**Grunnen** er som i §42 og §50: story 2.12, der brukeren velger egne aksjer
bare fra lista (svaret 22.10 kl. 23:14), og 2.13, kommandoen som måler
omsetning.

**Kostnad.** 4 kall, tatt av dagskvoten 26.10. Før målingen sto
`apiRequests` på 16 med `apiRequestsDate` 2026-10-26, de 16 kallene fra
kveldshentingen, altså 4 igjen 26.10 i GMT, og `extraLimit` på 463. Etter
hvert kall gikk `apiRequests` opp med 1, og datoen sto på 2026-10-26. Etter
målingen er `apiRequests` 20 med datoen 2026-10-26, og `extraLimit` fortsatt
463. Ingen kall feilet, og alle 4 ga rader. Ingen dagskall er igjen 26.10.

**Rådata.** `data/raa/maaling-raa-2026-10-26.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass i lista | Handelsdager | Dager uten volum | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 210 |
|---|---|---:|---:|---:|---:|---|---|---:|
| GOLDR | GOLD ROAD INTL | 102 | 67 | 0 | 0,8 MNOK | Nei | Nei | 136 |
| GRONG | Grong Sparebank | 103 | 67 | 0 | 0,0 MNOK | Nei | Nei | 195 |
| GYL | Gyldendal | 105 | 67 | 16 | 0,0 MNOK | Nei | Nei | 209 |
| HAV | HAV Group | 108 | 67 | 0 | 0,4 MNOK | Nei | Nei | 151 |

Alle 4 har 67 handelsdager, fra 2026-07-02 til 2026-10-02. GYL har 16 dager
med volum 0, og de dagene er tatt med i medianen med omsetning 0, som i §42.
Ingen dag mangler volumfeltet. Den høyeste medianen av de 4 er 0,8 MNOK
(GOLDR, plass 136), og 2 av dem har 0,0 MNOK avrundet. Ingen av de 4 er over
25 MNOK. Med de 4 er 37 av de 210 over 32 MNOK, og 41 over 25 MNOK, som i
§42 og §50.

### Plassen blant 210

Rangeringen i §50 skrives ikke på nytt. De 206 står i samme rekkefølge med de
samme tallene; plassnummeret går opp med 1 for hver av de 4 som står foran.
Der en av de 4 har samme avrundede median som en av de 206, er den
uavrundede medianen for de 206 regnet på nytt fra de lokale råfilene, som i
§42 og §50. Alle de 206 dette gjaldt, finnes i en lokal råfil med samme
vindu, ingen av dem har samme uavrundede median som en av de 4, og
rekkefølgen i §50 innenfor hver av de tre avrundede medianene er den samme
som den uavrundede gir. Ingen av de 4 er blant de 15 eller i OBX.

- **GOLDR**, 0,8 MNOK: foran JACK, den eneste andre på 0,8 MNOK. Plass 136,
  og JACK går fra 136 til 137.
- **HAV**, 0,4 MNOK: etter MAS, NOL og AZT og foran ALNG, AQUA og CAMBI, de
  andre på 0,4 MNOK. Plass 151, etter de 149 første fra §50 og GOLDR.
- **GRONG**, 0,0 MNOK: etter SNOR til CODE og foran EXTX, BIEN, GEM, AFISH,
  AIX, ABS, AASB, ABTEC, ELOO, BALT, ENERG, ADS, PYRUM og BSP. Plass 195,
  etter de 192 første fra §50, GOLDR og HAV.
- **GYL**, 0,0 MNOK: etter PYRUM og foran BSP. Plass 209, og BSP står sist,
  på plass 210.

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 52. Fire til fra lista over Oslo Børs med kallene som var igjen, og plassen deres blant 214 (2026-10-28)

**Metode.** Som i §51: ett `/api/eod`-kall per symbol, med
`from=2026-07-02` og `to=2026-10-02`, samme vindu. Omsetning regnes som
`volume × close` per handelsdag, og medianen tas over perioden, som i §33.
Kallene ble gjort med `hent_api_nokkel` og `hent_ett_symbol` importert fra
`src/fetch_prices.py`, fra et skript utenfor repoet som leste kvoten
(`hent_kvote`, gratis) før og etter hvert kall. Det skulle stoppe hvis
`apiRequestsDate` ikke var 2026-10-28, hvis 20 kall var brukt 28.10 før et
kall, eller hvis `extraLimit` endret seg, så verken bonuskvoten eller
morgendagens kvote kunne brukes (NFR-01). `src/fetch_prices.py` ble ikke
kjørt, og ingenting ble skrevet til basen (AD-7). Målingen ble kjørt onsdag
28.10 kl. 22:17:26–22:17:36 norsk tid (UTC+1), 21:17 GMT, etter
kveldshentingen, med de 4 kallene som var igjen i dagskvoten 28.10 i GMT.
Gruppens svar 28.10 kl. 07:23 ga kallene (under story 2.12 i `epics.md`):
hver børsdag går kallene som er igjen, til målingen, til lista er rangert.

**Utvalget.** De 4 er de 4 neste med typen «Common Stock» i lista over
aksjene på Oslo Børs fra §40 (`data/proever/symbolliste-OL-2026-10-22.json`),
i rekkefølgen i svaret, som ikke står i rangeringen i §50 og §51, etter HAV
(plass 108). Lista ble lest lokalt, uten nytt kall. Ingen «Common Stock» før
HAV var urangert. De 4 er plass 109–113 i lista, de neste i alfabetet etter
`Code`, ikke et utvalg etter størrelse. HELG (112) er «Common Stock» som alt
er rangert, og ble hoppet over. Navnet står uten selskapsformen, som i §50.
Etter de 4 er 83 «Common Stock» i lista ikke rangert. Resten av lista er ikke
ført her.

**Grunnen** er som i §42, §50 og §51: story 2.12, der brukeren velger egne
aksjer bare fra lista (svaret 22.10 kl. 23:14), og 2.13, kommandoen som måler
omsetning.

**Kostnad.** 4 kall, tatt av dagskvoten 28.10. Før målingen sto
`apiRequests` på 16 med `apiRequestsDate` 2026-10-28, de 16 kallene fra
kveldshentingen, altså 4 igjen 28.10 i GMT, og `extraLimit` på 463. Etter
hvert kall gikk `apiRequests` opp med 1, og datoen sto på 2026-10-28. Etter
målingen er `apiRequests` 20 med datoen 2026-10-28, og `extraLimit` fortsatt
463. Ingen kall feilet, og alle 4 ga rader. Ingen dagskall er igjen 28.10.

**Rådata.** `data/raa/maaling-raa-2026-10-28.json`. Fila finnes **bare
lokalt** og er ikke sporet i git. Bare tallene under er regnet ut og ført her.

| Symbol | Selskap | Plass i lista | Handelsdager | Dager uten volum | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 214 |
|---|---|---:|---:|---:|---:|---|---|---:|
| HAVI | Havila Shipping | 109 | 67 | 0 | 0,1 MNOK | Nei | Nei | 173 |
| HBC | Hofseth Biocare | 110 | 67 | 0 | 0,1 MNOK | Nei | Nei | 176 |
| HDLY | Huddly | 111 | 67 | 1 | 0,1 MNOK | Nei | Nei | 172 |
| HERMA | Hermana Holding | 113 | 67 | 1 | 0,0 MNOK | Nei | Nei | 199 |

Alle 4 har 67 handelsdager, fra 2026-07-02 til 2026-10-02. HDLY og HERMA har
1 dag med volum 0 hver, og de dagene er tatt med i medianen med omsetning 0,
som i §42. Ingen dag mangler volumfeltet. Den høyeste medianen av de 4 er
0,1 MNOK, og HERMA har 0,0 MNOK avrundet. Ingen av de 4 er over 25 MNOK. Med
de 4 er 37 av de 214 over 32 MNOK, og 41 over 25 MNOK, som i §42, §50 og §51.

### Plassen blant 214

Rangeringen i §50 og §51 skrives ikke på nytt. De 210 står i samme rekkefølge
med de samme tallene; plassnummeret går opp med 1 for hver av de 4 som står
foran. Der en av de 4 har samme avrundede median som en av de 210, er den
uavrundede medianen for de 210 regnet på nytt fra de lokale råfilene, som i
§42, §50 og §51. Alle de 210 dette gjaldt, 18 på 0,1 MNOK og 27 på 0,0 MNOK,
finnes i en lokal råfil med samme vindu, ingen av dem har samme uavrundede
median som en av de 4, og rekkefølgen i §50 og §51 innenfor de to avrundede
medianene er den samme som den uavrundede gir. Ingen av de 4 er blant de 15,
og ingen er blant de 40 i §17, så ingen er i OBX (§17).

- **HDLY**, 0,1 MNOK: etter GEOS, IWS, EQVA, 5PG, NOAP og SOAG og foran HAVI.
  Plass 172, etter de 171 første av de 210.
- **HAVI**, 0,1 MNOK: etter HDLY og foran NORDH. Plass 173.
- **HBC**, 0,1 MNOK: etter NORDH og EIOF og foran JAREN, BMA, CAPSL, SKUE,
  NOHAL, ZAL, CONTX, GENT, BINT og BOR. Plass 176.
- **HERMA**, 0,0 MNOK: etter SNOR til CODE og GRONG, og foran EXTX, BIEN, GEM,
  AFISH, AIX, ABS, AASB, ABTEC, ELOO, BALT, ENERG, ADS, PYRUM, GYL og BSP.
  Plass 199, etter de 195 første av de 210 og HDLY, HAVI og HBC. BSP står
  sist, på plass 214.

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 53. Ukas målinger fra tabellen omsetning, 29.10–01.11, og plassen deres blant 262 (2026-11-01)

**Metode.** Målingen fra story 2.13 (`src/omsetning.py`, valget
`--maal-omsetning` i `src/fetch_prices.py`): ett `/api/eod`-kall per symbol,
og omsetning regnet som `volume × close` per handelsdag, med medianen over
vinduet, som i §33 og §42. En dag med volum 0 er med, med omsetning 0. Vinduet
er tre måneder bakover fra børsdagen (svaret 28.10 kl. 23:19, b), så det er et
annet enn i §50–§52, og det står ved hvert tall under. De 4 første ble målt for
hånd torsdag 29.10 kl. 23:50:50–23:51:03 norsk tid (UTC+1), 22:50–22:51 GMT,
rett etter flettingen av 2.13 i `676fbc8` (svaret 28.10 kl. 23:36, f), med
børsdagen 29.10. Resten kom fra jobben i 2.3d, som kjører målingen etter
hentingen (svaret 28.10 kl. 22:17, b): fredag 30.10 kl. 22:16:20–22:16:34 med
børsdagen 30.10, og lørdag 31.10 kl. 22:15:25–22:16:24 og søndag 01.11 kl.
22:15:29–22:16:27, begge med børsdagen 30.10, fordi børsen var stengt. Tidene
er fra `data/logg/kveldshenting-<dato>.log` og flettelinja 29.10 under story
2.13 i `epics.md`. Jobben 29.10 gikk før flettingen og målte ikke. De senere
kjøringene 30.10–01.11, kl. 22:45, 23:15 og 23:45, fant ingen kall igjen og
brukte 0. Radene står i tabellen `omsetning` i basen, og medianen er lagret
uavrundet i NOK (regel 21). Denne § er skrevet fra basen, lest med `mode=ro`,
og ingen ny måling er kjørt.

**Utvalget.** Som i `rekkefoelge` i `src/omsetning.py`: de neste med typen
«Common Stock» i lista over aksjene på Oslo Børs fra §40
(`data/proever/symbolliste-OL-2026-10-22.json`), i rekkefølgen i lista, som
ikke er rangert i §15–§52 og ikke er blant de 15, etter HERMA (plass 113).
De 48 er plass 115–227 i lista, de neste i alfabetet etter `Code`, ikke et
utvalg etter størrelse. 59 «Common Stock» mellom plass 114 og 227 er alt
rangert eller blant de 15 og ble hoppet over, og 7 i det spennet har en annen
type. Navnet står uten selskapsformen (AS, ASA, A/S og AB), som i §50, og det
harde mellomrommet i seks av navnene er tatt bort; «Nv», «NV» og «Limited»
står som i lista. Etter de 48 er 35 av de 297 «Common Stock» i lista ikke
målt. Jobben målte 4 til 02.11, og de hører til neste §; etter dem er 31 ikke
målt.

**Grunnen** er svaret 28.10 kl. 23:36, g: målingene fra tabellen føres her
som en ny § hver søndag, med vinduet ved hvert tall, plassen i rangeringen og
radene med feil. Første uke er skrevet mandag 02.11.

**Kostnad per dag i GMT.** Alt er tatt av dagskvoten, og bonuskvoten er ikke
brukt (NFR-01, beslutningen 08.10 kl. 08:06).

| Dag (GMT) | Hentingen | Målingen | Brukt i alt | `extraLimit` etter | Rader |
|---|---:|---:|---:|---:|---:|
| 2026-10-29 | 16 | 4, for hånd | 20 av 20 | 463 | 4 |
| 2026-10-30 | 16 | 4 | 20 av 20 | 463 | 4 |
| 2026-10-31 | 0 | 20 | 20 av 20 | 463 | 20 |
| 2026-11-01 | 0 | 20 | 20 av 20 | 463 | 20 |

48 kall til målingen, ett per rad. Lørdag og søndag hadde hentingen kursene
for børsdagen 30.10 fra før og brukte 0 kall. Ingen dagskall var igjen etter
målingen noen av dagene. `extraLimit` er fra «Kvoten etter» i loggene og,
for 29.10, fra flettelinja, som også gir 463 før målingen.

**Rådata.** `data/raa/omsetning1-raa-2026-10-29.json` (4 serier),
`data/raa/omsetning1-raa-2026-10-30.json` (4),
`data/raa/omsetning2-raa-2026-10-30.json` (20, målt 31.10) og
`data/raa/omsetning3-raa-2026-10-30.json` (20, målt 01.11). Navnet har
børsdagen, ikke dagen målingen gikk. Filene finnes **bare lokalt** og er ikke
sporet i git. Bare tallene under er regnet ut og ført her.

**Radene med feil.** 0 av de 48. Feltet `feil` er tomt i alle radene, og
`feil` i alle fire råfilene er tomt. Ingen rad mangler tall for close eller
volume (`rader_uten_tall` er 0 i alle).

**Kontroll mot basen.** Hvert tall i tabellen er lest fra `omsetning` med
`mode=ro` og regnet på nytt fra råfila for samme vindu: medianen og antallet
handelsdager er de samme for alle 48.

### Rader med et annet vindu enn §50–§52

Ingen av de 48 har vinduet fra §50–§52, 2026-07-02–2026-10-02, så alle står
her, og det finnes ingen tabell med samme vindu denne uka. Vinduene er
forskjellige: de 214 i §50–§52 er målt over 2026-07-02–2026-10-02, de 4 fra
29.10 over 2026-07-29–2026-10-29 og de 44 andre over 2026-07-30–2026-10-30,
så plassen viser bare hvor medianen havner blant tall fra en periode fire
uker tidligere, ikke en måling i samme vindu.

| Symbol | Selskap | Plass i lista | Målt (GMT) | Vindu | Handelsdager | Dager uten volum | Median omsetning | Over 32 MNOK | Over 25 MNOK | Plass av 262 |
|---|---|---:|---|---|---:|---:|---:|---|---|---:|
| HGSB | Haugesund Sparebank | 115 | 2026-10-29 | 2026-07-29–2026-10-29 | 67 | 0 | 0,0 MNOK | Nei | Nei | 236 |
| HKY | Havila Kystruten | 116 | 2026-10-29 | 2026-07-29–2026-10-29 | 67 | 1 | 0,1 MNOK | Nei | Nei | 215 |
| HPUR | Hexagon Purus | 117 | 2026-10-29 | 2026-07-29–2026-10-29 | 67 | 0 | 0,3 MNOK | Nei | Nei | 174 |
| HSPG | Holand og Setskog Sparebank | 119 | 2026-10-29 | 2026-07-29–2026-10-29 | 67 | 8 | 0,0 MNOK | Nei | Nei | 239 |
| HUDL | Huddlestock Fintech | 120 | 2026-10-30 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 191 |
| HYN | Hynion | 122 | 2026-10-30 | 2026-07-30–2026-10-30 | 64 | 64 | 0,0 MNOK | Nei | Nei | 262 |
| HYPRO | HydrogenPro | 123 | 2026-10-30 | 2026-07-30–2026-10-30 | 67 | 0 | 0,2 MNOK | Nei | Nei | 177 |
| IDEX | Idex | 124 | 2026-10-30 | 2026-07-30–2026-10-30 | 67 | 0 | 0,5 MNOK | Nei | Nei | 156 |
| INDCT | Induct | 126 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 218 |
| INIFY | INIFY Laboratories | 127 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 1 | 0,0 MNOK | Nei | Nei | 254 |
| ININ | Inin Group | 128 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 244 |
| IOX | Interoil Exploration and Production | 130 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,4 MNOK | Nei | Nei | 162 |
| ITERA | Itera | 132 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 205 |
| JIN | Jinhui Shipping and Transportation Limited | 136 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,2 MNOK | Nei | Nei | 178 |
| KING | Kingfish Company Nv | 139 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 229 |
| KLDVK | Kaldvik | 141 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 208 |
| KOMPL | Komplett | 145 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,4 MNOK | Nei | Nei | 167 |
| KRAB | Kraft Bank | 146 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 199 |
| LIFE | Lifecare | 147 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,8 MNOK | Nei | Nei | 145 |
| LOKO | Lokotech Group | 149 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 1,5 MNOK | Nei | Nei | 132 |
| LUMI | Lumi Gruppen | 151 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 1 | 0,0 MNOK | Nei | Nei | 234 |
| LYTIX | Lytix Biopharma | 152 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 192 |
| MELG | Melhus Sparebank | 156 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 243 |
| MPCES | MPC Energy Solutions NV | 163 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 188 |
| MVW | M Vest Water | 165 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 235 |
| NAVA | Navamedic | 168 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,3 MNOK | Nei | Nei | 175 |
| NBX | Norwegian Block Exchange | 169 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,6 MNOK | Nei | Nei | 151 |
| NCOD | Norcod | 170 | 2026-10-31 | 2026-07-30–2026-10-30 | 67 | 0 | 0,2 MNOK | Nei | Nei | 182 |
| NEXT | Next Biometrics Group | 172 | 2026-11-01 | 2026-07-30–2026-10-30 | 61 | 9 | 0,1 MNOK | Nei | Nei | 195 |
| NISB | Nidaros Sparebank | 174 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 12 | 0,0 MNOK | Nei | Nei | 255 |
| NOFIN | Nordic Financials | 181 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 222 |
| NOM | Nordic Mining | 184 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 1,5 MNOK | Nei | Nei | 131 |
| NORSE | Norse Atlantic | 190 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 2,0 MNOK | Nei | Nei | 122 |
| NORTH | North Energy | 191 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 196 |
| NOSN | NOS NOVA | 192 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 245 |
| NTG | Nordic Technology Group | 195 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 225 |
| NYKD | Nykode Therapeutics | 197 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 3,6 MNOK | Nei | Nei | 101 |
| OBSRV | Observe Medical | 198 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,3 MNOK | Nei | Nei | 172 |
| OCEAN | Ocean GeoLoop | 201 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 190 |
| ODFB | Odfjell B | 203 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 1,8 MNOK | Nei | Nei | 126 |
| OMDA | Omda | 208 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,4 MNOK | Nei | Nei | 165 |
| ONCIN | Oncoinvent | 209 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 1,2 MNOK | Nei | Nei | 137 |
| OSUN | Ocean Sun | 212 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 1 | 0,0 MNOK | Nei | Nei | 230 |
| OTOVO | Otovo | 215 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,3 MNOK | Nei | Nei | 176 |
| OUTLT | OUTLET GROUP HOLDING | 216 | 2026-11-01 | 2026-07-30–2026-10-30 | 27 | 0 | 9,2 MNOK | Nei | Nei | 70 |
| PLCAN | PELICAN AQUA HLDNG | 221 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,1 MNOK | Nei | Nei | 201 |
| PLGC | PELAGIC CREDIT | 222 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 2 | 0,1 MNOK | Nei | Nei | 193 |
| POLAR | POLAR RESOURCES | 227 | 2026-11-01 | 2026-07-30–2026-10-30 | 67 | 0 | 0,0 MNOK | Nei | Nei | 231 |

Plassen er regnet fra uavrundede medianer for alle 262: de 48 fra basen, de
199 av de 214 som ikke er blant de 15, regnet på nytt fra de lokale råfilene
med vinduet 2026-07-02–2026-10-02 (`data/raa/maaling-obx-raa-2026-10-02.json`
og `data/raa/maaling-raa-<dato>.json` fra 03.10 til 28.10), og de 15 med
tallene i §50, som alle er over 25 MNOK. Den høyeste av de 48 er 9,2 MNOK, så
ingen av de 48 står nær de 15. De 214 får samme rekkefølge som i §50–§52 når
de uavrundede medianene sorteres, og ingen to av de 262 har samme uavrundede
median.

45 av de 48 har 67 handelsdager i vinduet. NEXT har 61, med siste dag
2026-10-22; HYN har 64, med siste dag 2026-10-27, og volum 0 alle 64 dagene,
så medianen er 0 og HYN står sist, på plass 262; OUTLT har 27, med første dag
2026-09-24, og medianen for OUTLT er tatt over de 27. Hvorfor de tre har færre
dager, er ikke slått opp, og det er et åpent punkt, som ELOO i §50. Ni har
dager med volum 0: HYN 64, NISB 12, NEXT 9, HSPG 8, PLGC 2, og HKY, INIFY, LUMI
og OSUN 1. De dagene er tatt med i medianen med omsetning 0, som i §42. Den
høyeste medianen av de 48 er 9,2 MNOK (OUTLT, plass 70), og 15 av dem har
0,0 MNOK avrundet. Ingen av de 48 er over 25 MNOK. Med de 48 er 37 av de 262
over 32 MNOK, og 41 over 25 MNOK, som i §42 og §50–§52. Ingen av de 48 er
blant de 15, og ingen er blant de 40 i §17, så ingen er i OBX (§17).

Rangeringen i §50–§52 skrives ikke på nytt. De 214 står i samme rekkefølge
med de samme tallene; plassnummeret går opp med 1 for hver av de 48 som står
foran.

Målingen endrer ikke universet. Parametrene i signalet er låst og målt på de
15 (AD-13).

## 54. Prøvekjøringen av prompten versjon 4, for 04.11 (2026-11-05)

**Metode.** Etter gruppens svar 5.11 kl. 16:05 (story 10.4 i `epics.md`, og
spesifikasjonen 10.2i): alle 75 KI-tekstene i uka 29.10–04.11 gjentok
regelforklaringen (`spec-10-4-loggdelen.md`), så versjon 4 har én linje til
blant reglene: «- I tillegg til sjekkene skal teksten si med ord hvordan dagen
var rundt aksjen: om hovedindeksen og bransjen steg, falt eller var uendret,
og hvor mange av aksjene i lista som steg og som falt.» Den står foran linja om
at hovedindeksen og bransjen ikke forklarer signalet, som står. Grunnlaget,
kontrollen (FR-603) og vakta (NFR-06) er ikke endret. Prompten hadde avtrykket
`e0306762…d3f7` (`AVTRYKK["4"]`, commit `37fb7c9c`).

Ulikt §43–§49 ble basen ikke kopiert, og ingenting ble skrevet. `data/db/ose.db`
ble åpnet med `mode=ro`, og de 15 radene i `ki_logg` for 04.11 ga grunnlaget og
regelforklaringen for hver aksje, de samme som versjon 3 fikk i
kveldshentingen. Hvert grunnlag gikk gjennom `lag_ki_rad` med Gemma i Ollama
(modellen, prompten og kontrollen), og så gjennom `bygg_ki_visning` med
vurderingen fra basen (samsvaret i FR-602 og vakta), fra et skript utenfor
repoet. Tekstene står bare i scratchpad. Tiden per kall ble tatt med
`time.monotonic()`. Ingen kall til EODHD: kvoten sto på 0 brukt i dag (GMT) kl.
18:01. sha256 for `data/db/ose.db` var den samme før og etter
(`58b893eb…c1be`).

Versjon 3 i uka er de 75 radene fra driften 29.10–04.11, talt og klassifisert
i `spec-10-4-loggdelen.md`. Klassene i versjon 4 er satt etter regelen der, av
Claude, ved å lese hver tekst ved siden av regelforklaringen og grunnlaget.
Klassifiseringen er ikke gjort av en person.

| | Versjon 3, uka 29.10–04.11 (driften) | Versjon 3, 04.11 (driften) | §54, versjon 4, 04.11 |
|---|---:|---:|---:|
| Kjørt | kveldshentingene | kveldshentingen | 18:06:36–18:07:08 |
| Tekster | 75 | 15 | 15 |
| Besto kontrollen | 75 | 15 | 15 |
| Stoppet av kontrollen | 0 | 0 | 0 |
| Modellen feilet | 0 | 0 | 0 |
| Ville blitt vist (samsvar og vakta) | 75 | 15 | 15 |
| gjentar | 75 | 15 | 0 |
| sier mer | 0 | 0 | 15 |
| usikker | 0 | 0 | 0 |
| Median tid per tekst | ikke målt | ikke målt | 0,91 s |
| Lengste kall | ikke målt | ikke målt | 19,07 s (kall nr. 1, det første etter at Ollama ble startet kl. 18:05:45) |

§54: `maskinvare` `gpu` for alle 15, `gemma4:e4b` med `modell_id`
`dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene har `promptversjon` 4.

**Resultat.** Kontrollen stoppet ingen av de 15, så det er ingen grunner å
føre, og alle 15 ville blitt vist. Alle 15 sier mer enn regelforklaringen: de
forklarer sjekkene først, som versjon 3, og har så en setning om
dagen, som sier hva hovedindeksen og bransjen gjorde, og hvor
mange aksjer i lista som steg og falt. Hver tekst er lest mot grunnlaget:
hovedindeksen, bransjen og antallene stemmer i alle 15, hver sjekk er
beskrevet slik fortegnet er, ingen nevner dagene, og ingen sier at
hovedindeksen eller bransjen forklarer signalet. Åtte skriver antallene med
sifre og sju med ord. Ingen gir råd eller gjetter på en årsak. 14 av de 15
bruker den samme formen for setningen om dagen, så teksten er nesten lik for
aksjene med samme bransje og samme sjekker.

Kontrollen leser «N aksjer steg», men ikke formene modellen brukte, «N aksjer
som steg» og «falt åtte og steg syv». Der sjekkes bare at tallet er et av
antallene i grunnlaget (punkt 2), ikke at det står ved riktig felt. Prøvd med
`kontroller` på grenen: «Det var 8 aksjer som steg og 7 som falt.» besto med
7 som steg og 8 som falt i grunnlaget, mens «Åtte aksjer steg og syv falt.»
ble stoppet. Antallene i de 15 tekstene er riktige, lest for hånd. Om
kontrollen skal lese de formene, avgjør gruppen, fordi kontrollen ikke skulle
endres i denne instruksjonen.

Det er én kjøring, for én dag, med samme retning på hovedindeksen for alle 15. Tellingen
gjentas etter noen dager med versjon 4 i driften (svaret 5.11 kl. 16:05).

**Kjørt på nytt etter gjennomgangen av 10.2i.** Edge Case Hunter og Blind
Hunter fant at linja krevde hovedindeksen og bransjen også når feltet mangler,
mot reglene om at teksten ikke sier noe om et felt som mangler (ECH1, BH3).
Linja sier nå «når feltet står i opplysningene», og versjonen står som 4,
fordi ingen tekst i `ose.db` har versjon 4. Prompten hadde avtrykket
`0df61d8f…c825` (commit `c9dbb342`). Kjørt på samme måte som over, kl.
18:29:56–18:30:23, etter at Ollama ble startet kl. 18:29:44: 15 besto, 0 ble
stoppet, modellen feilet for 0, og alle 15 ville blitt vist. Median 0,93 s per
tekst og lengste kall 14,08 s (kall nr. 1). Alle 15 radene har
`promptversjon` 4, `maskinvare` `gpu`, `gemma4:e4b` med `modell_id`
`dc35e8d9c606` og Ollama 0.35.1. 2 av de 15 er ordrett de samme som over, og
13 er endret. Klassene: 0 gjentar, 15 sier mer og 0 usikre. Hver tekst er lest
mot grunnlaget: hovedindeksen, bransjen og antallene stemmer i alle 15, hver
sjekk er beskrevet slik fortegnet er, ingen nevner dagene, og ingen sier at
hovedindeksen eller bransjen forklarer signalet. Setningen om dagen har nå
flere former. sha256 for `ose.db` var den samme før og etter.

I samme kjøring fikk fem av grunnlagene (AKRBP, DNB, DNO, EQNR og FRO) gå
gjennom modellen og kontrollen tre ganger til, uten hovedindeksen, uten
bransjen og uten begge. Grunnlagene ble laget i skriptet og står ikke i
basen. 13 av 15 besto. De 2 som ble stoppet, hadde begge feltene tatt ut og
sa likevel noe om dem: DNB om hovedindeksen og DNO om bransjen, og kontrollen
stoppet dem på punkt 1 («grunnlaget sier ingenting»). Ingen av de 13 som
besto, sier noe om et felt som mangler.

## 55. Prøvekjøringen etter svarene 5.11 kl. 19:13 og 23:36, for 05.11 (2026-11-06)

**Metode.** Etter gruppens svar 5.11 kl. 19:13 og 23:36 (story 10.4 i
`epics.md`, og spesifikasjonen 10.2i): appen skriver selv hva hovedindeksen,
bransjen og antallene gjorde samme dag, under KI-teksten
(`setning_om_samme_dag` i `dagene.py`), og modellen skriver ikke om dagen.
Grunnlaget har retningen på aksjen selv i stedet for bransjen og antallene,
modellen får ferdig ordlyd om aksjen gikk samme vei som hovedindeksen eller
motsatt når begge steg eller falt, og kontrollen (FR-603) stopper alt annet om
hovedindeksen, bransjen, børsen og antallet aksjer. `PROMPTVERSJON` står som 4,
og prompten hadde avtrykket `a864e4c3…4aef` (commit `c986d07c`), med
kontrollen fra `281a8f84`.

Kjørt som §54, fra et skript utenfor repoet, med koden på grenen: `data/db/ose.db`
ble åpnet med `mode=ro`, og ingenting ble skrevet. Ulikt §54 er grunnlaget regnet
på nytt fra basen med `_grunnlagene` i `ki_tekst.py`, den samme veien som
kveldshentingen, fordi grunnlaget i `ki_logg` er fra versjon 3 og ikke har
aksjen. Dagen er siste børsdag i basen, 05.11, for de 15 aksjene med vurdering.
Hvert grunnlag gikk gjennom `lag_ki_rad` med Gemma i Ollama (modellen, prompten
og kontrollen) og så gjennom `bygg_ki_visning` med vurderingen fra basen
(samsvaret i FR-602 og vakta). Tekstene står bare i scratchpad. Tiden per kall
ble tatt med `time.monotonic()`. Ingen kall til EODHD: kvoten ble lest med
`/api/user` kl. 23:53 5.11. sha256 for `data/db/ose.db` var den samme før og
etter (`53951403…0097`). Lista over aksjer og bransjer i `aksje` i basen, som
siden leser, var den samme som `AKSJEUNIVERS`, som hentingen bruker, så
setningen på siden og grunnlaget er regnet av de samme verdiene.

Klassene er satt etter regelen i `spec-10-4-loggdelen.md`, av Claude, ved å
lese hver tekst som besto ved siden av regelforklaringen og grunnlaget.
Klassifiseringen er ikke gjort av en person.

| | §54 rettet, versjon 4, 04.11 | §55, versjon 4 etter svarene, 05.11 |
|---|---:|---:|
| Kjørt | 18:29:56–18:30:23 | 01:32:06–01:32:33 |
| Tekster | 15 | 15 |
| Besto kontrollen | 15 | 14 |
| Stoppet av kontrollen | 0 | 1 |
| Modellen feilet | 0 | 0 |
| Ville blitt vist (samsvar og vakta) | 15 | 14 |
| gjentar | 0 | 0 |
| sier mer | 15 | 14 |
| usikker | 0 | 0 |
| Median tid per tekst | 0,93 s | 0,54 s |
| Lengste kall | 14,08 s (kall nr. 1) | 19,86 s (kall nr. 1, det første etter at Ollama ble startet kl. 01:31:52) |

§55: `maskinvare` `gpu` for alle 15, `gemma4:e4b` med `modell_id`
`dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene har `promptversjon` 4.
Ordlyden var «samme vei» for 8 aksjer og «motsatt vei» for 7, og alle 15 fikk
en ordlyd.

**Resultat.** 14 av 15 besto og ville blitt vist. Kontrollen stoppet 1, YAR,
på punkt 1 med to grunner av samme slag, «om dagen»: teksten brukte ordlyden
inne i en annen setning («…, og aksjen gikk …»), ikke ordrett som egen setning,
så «motsatt vei» og «hovedindeksen» ble stoppet. Ordlyden sto ellers riktig, så
kontrollen stoppet en tekst som ikke sa noe galt, fordi den leser ord og ikke
mening (FR-603). Den samme formen ble stoppet i demoen (HVDO).

Alle 14 som besto, er «sier mer» etter regelen, men bare fordi de har
ordlyden om hovedindeksen, ordrett som siste setning. Utenom den gjentar alle
14 regelforklaringen, som versjon 3 i uka 29.10–04.11. Ingen nevner bransjen,
børsen, antallet aksjer eller dagene, ingen gir råd eller gjetter på en årsak,
og ingen sier at hovedindeksen forklarer signalet. Hver tekst er lest mot
grunnlaget: hver sjekk er beskrevet slik fortegnet er, og ordlyden er den
grunnlaget gir i alle 14. At «sier mer» her er appens egne ord, er et funn til
10.4 og refleksjonsrapporten: med svaret kl. 19:13 er det siden, ikke modellen,
som sier hvordan dagen var.

Det er én kjøring, for én dag, med samme retning på hovedindeksen for alle 15.
Tellingen gjentas etter noen dager i driften, når versjon 4 er flettet (svaret
5.11 kl. 16:05).

**Kjørt på nytt etter gjennomgangen av svarene.** Blind Hunter, Edge Case
Hunter og Verification Gap fant blant annet at linja om hovedindeksen i
prompten kunne leses som at teksten kan nevne den når feltet er der (BH8,
ECH5), at utsagn om aksjen selv ikke ble sjekket (BH1, VG1, ECH1), og at
sammensatte ord slapp gjennom kontrollen (BH2, VG4, ECH4). Rettet i `2602f1e4`.
Versjonen står som 4, og prompten hadde avtrykket `ec084a52…e251`. Kjørt på
samme måte som over, kl. 02:00:26–02:00:50, etter at Ollama ble startet kl.
02:00:08: 15 besto, 0 ble stoppet, modellen feilet for 0, og alle 15 ville
blitt vist. Median 0,53 s per tekst og lengste kall 16,04 s (kall nr. 1). Alle
15 radene har `promptversjon` 4, `maskinvare` `gpu`, `gemma4:e4b` med
`modell_id` `dc35e8d9c606` og Ollama 0.35.1. Grunnlaget var det samme som over.
Klassene: 0 gjentar, 15 sier mer (bare ordlyden, som over) og 0 usikre. Alle 15
har ordlyden ordrett som siste setning, også YAR, som ble stoppet over. Hver
tekst er lest mot grunnlaget: hver sjekk er beskrevet slik fortegnet er, eller
ikke nevnt, og ingen nevner bransjen, børsen, antallet aksjer eller dagene.
sha256 for `ose.db` var den samme før og etter.

## 56. Prøvekjøringen av prompten versjon 5, for 06.11 (2026-11-07)

**Metode.** Story 10.9 (spesifikasjonen `spec-10-9-ki-teksten-forklarer-det-siden-viser.md`,
med gruppens svar 06.11 kl. 20:35, 20:38 og 22:05 og 07.11 kl. 08:58): prompten
versjon 5 ber om én setning per sjekk, med en form for hvert fortegn som sier
hva sjekken måler og hva den ga, og én setning om tre mønstre appen regner ut
(`moenstrene.py`): hvor mange av de siste 20 børsdagene signalet hadde hver
retning, hvor mange av de siste 5 børsdagene aksjen gikk samme vei som
hovedindeksen, og hvor mange ganger retningen skiftet den siste måneden.
Grunnlaget har antallene, og kontrollen (FR-603) leser formene for mønstrene med
tallet ved feltet sitt, ordene om målingen mot fortegnet for sjekken, og stopper
ord som sier at modellen fant et mønster selv. Prompten hadde avtrykket
`94856d75…3a83` (`AVTRYKK["5"]`).

Kjørt som §55, fra et skript utenfor repoet, med koden i worktreen for grenen:
`data/db/ose.db` ble åpnet med `mode=ro`, og ingenting ble skrevet. Grunnlaget
med mønstrene ble regnet på nytt fra basen med `_grunnlagene` i `ki_tekst.py`,
den samme veien som kveldshentingen, fordi grunnlaget i `ki_logg` er fra versjon
3. Dagen er siste børsdag i basen, 06.11, for de 15 aksjene med vurdering. Hvert
grunnlag gikk gjennom `lag_ki_rad` med Gemma i Ollama (modellen, prompten og
kontrollen) og så gjennom `bygg_ki_visning` med vurderingen fra basen (samsvaret
i FR-602 og vakta). Tekstene står bare i scratchpad. Tiden per kall ble tatt med
`time.monotonic()`. Ingen kall til EODHD utover kvotesjekken kl. 10:38. sha256
for `data/db/ose.db` var den samme før og etter (`cf1aace4…7228`).

Klassene er de tre fra spørsmål 9 i spesifikasjonen 10.9 (godtatt 07.11 kl.
08:58): «forklarer sjekkene» (hver sjekk med vanlige ord), «forklarer mønstrene»
(setningen om mønstrene er med og stemmer) og «usikker». En tekst kan ha begge
de to første. Klassene er satt av Claude, ved å lese hver tekst ved siden av
grunnlaget. Klassifiseringen er ikke gjort av en person.

| | §54 rettet, versjon 4, 04.11 | §56, versjon 5, 06.11 |
|---|---:|---:|
| Kjørt | 18:29:56–18:30:23 | 11:03:53–11:04:15 |
| Tekster | 15 | 15 |
| Besto kontrollen | 15 | 15 |
| Stoppet av kontrollen | 0 | 0 |
| Modellen feilet | 0 | 0 |
| Ville blitt vist (samsvar og vakta) | 15 | 15 |
| Mønster 1 gitt (minst 10 vurderte av 20) | – | 15 |
| Mønster 2 gitt (minst 3 av 5 kunne telles) | – | 15 |
| Mønster 3 gitt (minst ett par på rad i måneden) | – | 15, ingen med «minst» |
| forklarer sjekkene | – | 15 |
| forklarer mønstrene | – | 15 |
| usikker | – | 0 |
| Klassene i versjon 4 (`spec-10-4-loggdelen.md`) | 0 gjentar, 15 sier mer | – |
| Median tid per tekst | 0,93 s | 1,43 s |
| Lengste kall | 14,08 s (kall nr. 1) | 2,18 s (kall nr. 1, Ollama startet kl. 11:00:10 og varmet opp av demotekstene) |

§56: `maskinvare` `gpu` for alle 15, `gemma4:e4b` med `modell_id`
`dc35e8d9c606`, og Ollama 0.35.1. Alle 15 radene har `promptversjon` 5.
Hovedindeksen falt 06.11, og ordlyden var «samme vei» for 13 aksjer og «motsatt
vei» for 2.

**Resultat.** Alle 15 besto og ville blitt vist, og kontrollen stoppet ingen, så
det er ingen grunner å føre. Alle 15 fikk alle tre mønstrene: basen har
vurderinger for alle 20 børsdagene i vinduet, kurs og indeks for de siste 5, og
alle børsdagene i måneden, så ingen fikk «minst». Hver tekst er lest mot
grunnlaget: hver sjekk er beskrevet med formen for fortegnet, også ordene om
målingen, alle tallene i setningen om mønstrene står ved riktig felt, og ingen
gir råd, gjetter på en årsak, sier hva mønstrene betyr for kursen videre eller
nevner bransjen, børsen eller antallet aksjer. Alle 15 er «forklarer sjekkene»
og «forklarer mønstrene», mot «sier mer» for alle 15 i §54, der det nye bare var
ordlyden om hovedindeksen.

Formene i prompten er brukt nesten ordrett, så tekstene er like for aksjer med
de samme fortegnene, og forskjellen ligger i tallene i mønstrene. Alle 15 har
ordlyden om hovedindeksen som egen setning foran setningen om mønstrene, og
setningen om mønstrene er én setning i alle 15. 11 skriver «siste» foran tallet
20 med «vurderte», og 4 uten «siste». 1 tar ikke med vinduet på 5 børsdager
etter dagene som kunne telles. Kontrollen godtar begge, fordi tallene står ved
feltet sitt.

**Demotekstene.** Den første versjonen av prompten ga eksempelet «…, så trenden
ga …» for sjekkene, mot regelen fra versjon 2 om «fordi». Gemma skrev begge, og
4 av 13 demotekster ble stoppet av kontrollen («så trenden ga et negativt utslag
fordi trenden ikke ga utslag» med trend -1). To av dem som besto, sa noe om
handelen som ikke stemte med fortegnet for interessen (at det ikke ble handlet
mer enn vanlig med interessen -1, og at det ble handlet mer enn vanlig med
interessen 0), fordi kontrollen ikke leste målingen.
Prompten fikk derfor én form per sjekk og fortegn, med «fordi» etter utslaget,
og kontrollen leser ordene om målingen mot fortegnet (del F). Demotekstene ble
laget på nytt kl. 11:03 med avtrykket over: 13 av 13 besto, og hver setning om en
sjekk stemmer med fortegnet. Det er demotekster, oppdiktede selskaper, og de
står i `src/demo_ki_tekster.json`.

Det er én kjøring, for én dag, med samme retning på hovedindeksen for alle 15.
Tellingen for 10.4 gjøres med klassene over etter de første fem kveldene med
versjon 5 i driften (spørsmål 9), i en ny del av `spec-10-4-loggdelen.md`.

**Kjørt på nytt etter gjennomgangen av 10.9.** Gjennomgangen fant at
kontrollen tok ut mønsterformene overalt i teksten, så usanne utsagn om
retningen, dagene og måneden besto (ECH1–ECH3), og at to linjer i prompten sa
«under teksten» om det som nå står over (BH7). Formene leses nå bare i
setningen om mønstrene, og resten av den setningen kan bare være bindeord.
Tellingene er ikke lovlige tall andre steder. Versjonen står som 5, fordi
versjon 5 ikke er flettet og ingen tekst i `ose.db` har versjon 5. Prompten
hadde avtrykket `822dcd49…8dea` (commit `c7159bb9`). Kjørt på samme måte som
over, kl. 11:52:53–11:53:15, etter at Ollama ble startet kl. 11:52:03 og
demotekstene var laget: 15 besto, 0 ble stoppet, modellen feilet for 0, og alle
15 ville blitt vist. Median 1,48 s per tekst og lengste kall 1,64 s (kall nr.
14). Alle 15 radene har `promptversjon` 5, `maskinvare` `gpu`, `gemma4:e4b`
med `modell_id` `dc35e8d9c606` og Ollama 0.35.1, og alle fikk alle tre
mønstrene. Tekstene er de samme som over, utenom ett ord om vinduet: 10 skriver
«siste» foran tallet 20 med «vurderte», og 5 uten. 2 tar ikke med vinduet på 5
børsdager. Klassene: 15 «forklarer sjekkene», 15 «forklarer mønstrene» og 0
usikre. Hver tekst er lest mot grunnlaget på nytt, og alle tallene står ved
riktig felt. sha256 for `ose.db` var den samme før og etter (`cf1aace4…7228`).
Demotekstene ble laget på nytt kl. 11:52 med det samme avtrykket: 13 av 13
besto, men 6 av 13 deler mønstrene i to setninger (VG4, et spørsmål til
gruppen i spesifikasjonen 10.9).

## 57. Prøvekjøringen av prompten for dagen, `dag-1`, for 26.10–06.11 (2026-11-08)

**Metode.** Story 10.6 (spesifikasjonen `spec-10-6-ki-teksten-om-dagen-paa-forsiden.md`, gruppens svar 08.11 kl. 11:57): teksten om hele børsdagen på forsiden, med en egen prompt, versjonen `dag-1`. Grunnlaget er antallet aksjer i lista, ukedagen, retningen på hovedindeksen, hvor mange som gikk bedre enn indeksen, hvor mange som skilte seg ut og retningene blant dem, og hvor mange som steg i hver bransje med minst to aksjer med endring (`dagsgrunnlag.py`). Kontrollen (`kontroller_dagen` i `ki_dagen.py`) leser tallene bare i formene, ved feltet sitt.

Kjørt fra et skript utenfor repoet, med koden i worktreen for grenen: `data/db/ose.db` ble åpnet med `mode=ro`, og ingenting ble skrevet. Dagene er de 10 siste med vurderinger i basen, 26.10–06.11. Grunnlaget ble regnet som på forsiden, av aksjene i basen, vurderingene, kursene og hovedindeksen. Hvert grunnlag gikk gjennom `lag_dagsrad` med Gemma i Ollama og så gjennom `bygg_dagsvisning` (samsvaret i FR-607 og vakta). Tekstene står bare i scratchpad (regel 16). Ingen kall til EODHD utover kvotesjekken kl. 14:05. sha256 for `data/db/ose.db` var den samme før og etter (`795f4b39…3c6f`).

| | §57, `dag-1` |
|---|---:|
| Kjørt | 14:28:52–14:29:01 |
| Børsdager | 10 |
| Besto kontrollen | 10 |
| Stoppet av kontrollen | 0 |
| Modellen feilet | 0 |
| Ville blitt vist (samsvar og vakta) | 10 |
| Median tid per tekst | 0,72 s |
| Lengste kall | 1,89 s (kall nr. 1) |

`maskinvare` `gpu` for alle 10, `gemma4:e4b` med `modell_id` `dc35e8d9c606`, og Ollama 0.35.1. Alle 10 tekstene har fem setninger. Klassene for tekstene er ikke satt; det er ikke gjort i denne prøven. Demoteksten ble laget kl. 14:28 med samme prompt og besto (13,5 s, første kall etter at Ollama startet).

*Lagt til 2026-11-08 (gjennomgangen av 10.6, VG8):* raden «Ville blitt vist» over sammenlignet grunnlaget med seg selv, fordi skriptet regnet det én gang og ga det både til `lag_dagsrad` og `bygg_dagsvisning`. Den måler bare at teksten besto og at vakta ikke stoppet den, ikke at grunnlaget stemmer med det siden regner. Skriptet lå utenfor repoet. Etter gjennomgangen kan resten av teksten bare være bindeord og tegnsetting når formene er tatt ut. De 10 tekstene ble kontrollert på nytt med den kontrollen, med grunnlaget regnet på nytt fra `ose.db` med `mode=ro`, uten nye kall til modellen: 10 av 10 besto, og sha256 for basen var den samme før og etter.

## 58. Tekstene som har bestått i KI-loggen, mot kontrollen med formene (2026-12-01)

**Metode.** Story 10.16 (spesifikasjonen `spec-10-16-teksten-bestaar-bare-med-formene.md`, gruppens svar 30.11 kl. 20:34–20:40): en tekst om én aksje består bare når hver setning er en av formene, og det som er fylt inn, stemmer med grunnlaget (punkt 5 i `kontroller` i `ki_kontroll.py`, formene i `ki_formene.py`). Prøven svarer på om tekstene som alt har bestått, fortsatt består.

Kjørt med `_bmad-output/implementation-artifacts/proeve-10-16-formene-mot-basen.py` fra worktreen for grenen, etter gjennomgangen av 10.16 (AK1): skriptet ligger i repoet, så prøven kan kjøres på nytt. `data/db/ose.db` ble åpnet med `mode=ro`, og ingenting ble skrevet. Hver rad i `ki_logg` med slaget `aksje` som har bestått, ble kontrollert på nytt med teksten og grunnlaget i raden. Ingen modell ble kalt, ingen tekst ble laget, og ingen kall gikk til EODHD. Skriptet skriver bare antall, og ingen tekst fra basen står her (regel 16). sha256 for `data/db/ose.db` var den samme før og etter (`5d7cdc1b…f71b`)

| | §58 |
|---|---:|
| Kjørt | 00:10:27–00:10:28 |
| Promptversjon 6, har bestått | 214 |
| Promptversjon 6, består med formene | 214 |
| Promptversjon 5, består med formene | 0 av 48 |
| Promptversjon 3, består med formene | 0 av 150 |
| Promptversjon 2, består med formene | 0 av 75 |

Alle 214 med promptversjon 6 er skrevet av én tjeneste og én modell: `lokal`, `gemma4:e4b`. Prøven sier derfor ingenting om hvor mange tekster fra en annen tjeneste som ville bestått. De 214 består av 29 ulike setninger når tallene tas ut, har 5 til 8 setninger hver (6, 14, 171 og 23 tekster), og alle har trend, bevegelse og interesse først, i den rekkefølgen. Ingen av dem har merket for en egen aksje utenfor målingen.

Tekstene med eldre promptversjoner har friere setninger og stoppes alle av punkt 5, «setningen … er ikke en av formene»: 75 av 75 og 150 av 150 bare av det punktet, og 27 av 48 med versjon 5. De 21 andre med versjon 5 stoppes også av regelen om tall som er 0 fra story 10.10 («1: mønsteret …»), som før 10.16. Radene endres ikke, og visningen er ikke endret (spørsmål 4 i spesifikasjonen).

Samme prøve ble kjørt 30.11 kl. 21:46 fra et skript utenfor repoet, før kveldens siste kjøringer: da hadde 198 tekster med promptversjon 6 bestått, og alle 198 besto.

*Lagt til 2026-12-01 (story 10.16, gjennomgangen av promptversjon 7, GT4):* tallene over gjaldt kontrollen slik den var 01.12 kl. 00:10. Etter det er «Den siste måneden skiftet retningen 1 ganger.» ikke lenger en form: ett skift skrives «1 gang». 4 av de 214 tekstene med promptversjon 6 har ett skift og «1 ganger» (lest 01.12 kl. 13:46 med `mode=ro`, samme sha256 før og etter), så en ny måling med kontrollen slik den er nå, ville gitt 210 av 214. Radene og visningen berøres ikke.

## 59. Prøvekjøringen av prompten versjon 7, for 26.11–30.11 (2026-12-01)

**Metode.** Story 10.16, gruppens svar 01.12 kl. 10:07 på spørsmål 7 og 8 (spesifikasjonen `spec-10-16-teksten-bestaar-bare-med-formene.md`): promptversjon 7 sier at teksten om én aksje bare kan ha formene, og gir hver form ordrett, også setningen om retningen og «Grensene er ikke målt på denne aksjen.» Prøven svarer på om Gemma skriver tekster som består kontrollen (§58) med den nye prompten.

Kjørt med `_bmad-output/implementation-artifacts/proeve-10-16-promptversjon-7-med-gemma.py`, fra worktreen for grenen, mot en kopi av `data/db/ose.db` i en midlertidig mappe utenfor repoet og utenfor `ose-kopier`. Kopien ble åpnet med `mode=ro`, ingenting ble skrevet i den, og den ble slettet etterpå. For hver rad i `ki_logg` med slaget `aksje` på de tre siste børsdagene ble grunnlaget i raden, slik det ble sendt den kvelden, sendt gjennom `lag_ki_rad` med Gemma i Ollama. De nye tekstene ble ikke lagret, og ingen tekst står her (regel 16). Ingen nøkkel til skytjenestene eller EODHD var satt i prosessen, skriptet stopper nettkall utenom Ollama på maskinen, og EODHD ble ikke kalt.

Prøven ble kjørt to ganger. Den første, kl. 13:18 på `53ee3b24`, gjaldt prompten før gjennomgangen av versjon 7 (avtrykket `ac461360…`) og står som historikk. Etter gjennomgangen (GT1–GT4) ble prompten endret, med versjonen fortsatt 7 fordi den ikke var flettet eller i bruk, og prøven ble kjørt på nytt kl. 13:56 på `814a2f88` (avtrykket `ed2105fe…`), med `--ekte` og `--med-merke 5`. sha256 for `data/db/ose.db` var den samme før og etter begge kjøringene (`5d7cdc1b…f71b`), og kopien var lik den og uendret.

| | Kjøringen kl. 13:18 (historikk) | Kjøringen kl. 13:56 (gjelder) |
|---|---:|---:|
| Kjørt | 13:18:17–13:19:56 | 13:56:12–13:57:48 |
| Børsdager | 3 (26.11, 27.11 og 30.11) | 3 (26.11, 27.11 og 30.11) |
| Tekster laget | 54 av 54 | 54 av 54 |
| Besto kontrollen | 54 | 54 |
| Stoppet av kontrollen | 0 | 0 |
| Modellen feilet | 0 | 0 |
| Merket «Utenfor målingen» i grunnlaget | 0 | 0 |
| Med merket lagt til i grunnlaget (`--med-merke`): laget, besto, med setningen om grensene | 5, 5, 5 | 5, 5, 5 |
| Tid i alt | 99,0 s | 96,1 s |
| Median tid per tekst | 1,40 s | 1,34 s |
| Lengste kall | 17,9 s (kall nr. 1) | 17,9 s (kall nr. 1) |

`lokal`, `gemma4:e4b`, 18 tekster per dag. Radene som sto for de tre dagene, hadde alle promptversjon 6. Ingen av dem har merket i grunnlaget, så `--med-merke 5` sendte de fem første radene 30.11 én gang til med merket lagt til, og de er telt for seg. Ollama kjørte i Docker, og slapp modellen etterpå.

Formene i de 59 tekstene som besto i kjøringen kl. 13:56 (de 54 og de 5 med merket lagt til), som antall tekster:

| Form | Tekster |
|---|---:|
| trend +1, −1, 0 | 21, 28, 10 |
| bevegelse +1, −1, 0 | 9, 6, 44 |
| interesse +1, −1, 0 | 8, 14, 37 |
| retningen positiv, negativ, blandet, ingen | 17, 22, 14, 6 |
| merket | 5 |
| ordlyden om hovedindeksen, samme vei og motsatt vei | 37, 22 |
| setningen om de siste 20 børsdagene | 59 |
| setningen om de siste 5 børsdagene | 58 |
| setningen om den siste måneden, uten og med «minst» | 48, 11 |
| ett skift («1 gang») | 0 |

Prøven gjelder bare den lokale modellen, tre børsdager og 54 grunnlag. Gemini, Anthropic og OpenAI er ikke prøvd med versjon 7. Ingen av grunnlagene hadde ett skift, så formen «1 gang» er ikke prøvd med modellen. Demotekstene ble laget på nytt med samme modell og prompt etter hver kjøring, kl. 13:20 og kl. 13:57: 13 besto og 0 ble stoppet begge ganger, på 30,8 s og 27,1 s. De to kjøringene av demotekstene lå utenfor bestillingen for prøven, som gjelder de tre børsdagene i kopien (spørsmål 9 i spesifikasjonen).

## 60. Kontrollen for dagen på de lagrede dagtekstene, før og etter story 4.5 (2026-12-23)

**Metode.** Regresjonstesten i spesifikasjonen `spec-4-5-retningssetningen-ferdig.md` (gruppens svar 23.12 kl. 13:18, 13:26 og 18:20). Skriptet lå i en midlertidig mappe (spørsmål 7 i spesifikasjonen) og ble vist før det ble kjørt, kl. 18:23, fra worktreen for grenen `story-4-5-retningssetningen-ferdig`. `data/db/ose.db` ble kopiert til en midlertidig mappe gjennom en tilkobling med `mode=ro`, kopien ble lest med `mode=ro`, og mappa ble slettet etterpå. sha256 for `data/db/ose.db` var den samme før og etter (`7294e0c9…e62d`). For hver rad i `ki_logg` med slaget `dag` og en tekst ble `kontroller_dagen` kjørt med teksten og grunnlaget i raden, én gang med koden på main (`46b65544`, hentet med `git show` i minnet) og én gang med koden på grenen. På grenen ble også reserveteksten (`tekst_om_dagen`), de tre nye setningene og prompten (`lag_dagsprompt`) laget av hvert grunnlag. Ingen modell ble kalt, og ingen kall gikk til EODHD. Bare antall og grunner står her, og ingen tekst fra basen (regel 16).

| | §60 |
|---|---:|
| Dagtekster i `ki_logg` | 32 |
| Samme svar fra kontrollen på main og på grenen, rad for rad | 32 av 32 |
| Stoppet av kontrollen nå | 16 |
| … av 0-regelen | 14, 12 av dem bare av den |
| Lagret som bestått, men stoppet av kontrollen nå | 12 |
| De 20 siste (fra 25.11): stoppet, av dem av 0-regelen | 11, 10 |
| Reserveteksten fra grunnlaget består | 32 av 32 |
| Setningene om hovedindeksen, «bedre enn indeksen» og dem som skilte seg ut består | 32 av 32 |
| Setningen om dem som skilte seg ut har en retning med 0 | 0 |
| Prompten har en retning med 0 | 0 |
| Prompten har BRANSJEFORMEN, og setningen om ‹ › | 4, 4 |
| Setningen om ‹ › uten BRANSJEFORMEN | 0 |
| En form med ‹ › utenom BRANSJEFORMEN | 0 |

Kontrollen er den samme på main og på grenen (`KONTROLLAVTRYKK`), så tallene for de lagrede tekstene er de samme før og etter. Det var ventet. 0-regelen kom med `1ca41a82` (story 8.54 b) 21.12, så de fleste radene som er lagret som bestått, ble kontrollert uten den. Utenom BRANSJEFORMEN står ‹ › bare i regelen «Skriv aldri navnet på et felt eller tegnene ‹ › i teksten», og i setningen om ‹ › når BRANSJEFORMEN står.

Svaret fra kontrollen per dag, med grunnene som typer:

| Dato | Versjon | Lagret | Main | Grenen | Grunnene |
|---|---|---|---|---|---|
| 09.11 | `dag-1` | besto | besto | besto | – |
| 10.11 | `dag-1` | besto | besto | besto | – |
| 11.11 | `dag-1` | besto | besto | besto | – |
| 12.11 | `dag-2` | besto | stoppet | stoppet | «mest» uten «av bransjene med minst to aksjer» (2); 0-regelen («0 ‹retning›») (2) |
| 13.11 | `dag-3` | besto | besto | besto | – |
| 16.11 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 17.11 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 18.11 | `dag-3` | besto | besto | besto | – |
| 19.11 | `dag-3` | besto | besto | besto | – |
| 20.11 | `dag-3` | stoppet | stoppet | stoppet | «mest» uten feltet i grunnlaget |
| 23.11 | `dag-3` | besto | besto | besto | – |
| 24.11 | `dag-3` | stoppet | stoppet | stoppet | «mest» uten feltet i grunnlaget; 0-regelen («0 ‹retning›») |
| 25.11 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 26.11 | `dag-3` | besto | besto | besto | – |
| 27.11 | `dag-3` | besto | besto | besto | – |
| 30.11 | `dag-3` | besto | besto | besto | – |
| 01.12 | `dag-3` | besto | besto | besto | – |
| 02.12 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 03.12 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 04.12 | `dag-3` | besto | besto | besto | – |
| 07.12 | `dag-3` | besto | besto | besto | – |
| 08.12 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 09.12 | `dag-3` | besto | besto | besto | – |
| 10.12 | `dag-3` | stoppet | stoppet | stoppet | «mest» uten feltet i grunnlaget |
| 11.12 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 14.12 | `dag-3` | besto | besto | besto | – |
| 15.12 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 16.12 | `dag-3` | besto | besto | besto | – |
| 17.12 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 18.12 | `dag-3` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 21.12 | `dag-5` | besto | stoppet | stoppet | 0-regelen («0 ‹retning›») |
| 22.12 | `dag-5` | stoppet | stoppet | stoppet | 0-regelen («0 ‹retning›») |

Prøven sier ingenting om hva Gemma skriver med dag-6. Det svarer prøven med modellen, som venter på svar fra gruppen.

## 61. Prøven med Gemma for dag-6, story 4.5 (2026-12-23)

**Metode.** Prøven i spesifikasjonen `spec-4-5-retningssetningen-ferdig.md` («Prøven med Gemma»), etter gruppens ja 23.12 kl. 20:46. Skriptet lå i en midlertidig mappe, ble vist med `cat` før det ble kjørt, og ble kjørt 21:07:42–21:10:05 fra worktreen for grenen `story-4-5-retningssetningen-ferdig`. `data/db/ose.db` ble kopiert til en midlertidig mappe gjennom en tilkobling med `mode=ro`, kopien ble lest med `mode=ro`, og mappa ble slettet før det første kallet. sha256 for `data/db/ose.db` var den samme før og etter (`7294e0c9…e62d`).

Grunnlagene var 11 fra basen og 7 syntetiske. Fra basen ble alle dagene tatt med som er blant de 20 siste dagtekstene og har minst én retning på 0 (25.11, 02.12, 03.12, 07.12, 08.12, 11.12, 15.12, 17.12, 18.12, 21.12, 22.12). De syntetiske er AK5–AK9, AK28 (uten `hovedindeksen`) og AK30 (uten `bedre_enn_indeksen`), fra `tests/test_retningssetningen_4_5.py`. Hvert grunnlag gikk én gang gjennom `lag_dagsrad`, med `lokal`, `gemma4:e4b` (`modell_id` `dc35e8d9c606`), Ollama 0.40.22 på `127.0.0.1:11435`, `gpu`, seed 42 og temperatur 0. Radene ble bare holdt i minnet, ingenting ble skrevet til `ose.db`, og prosessen kunne bare nå `127.0.0.1`, så ingen kall gikk til EODHD. Bare antall og typer av grunner står her, og ingen tekst (regel 16).

| | Fra basen | Syntetiske | I alt |
|---|---:|---:|---:|
| Grunnlag og kall | 11 | 7 | 18 |
| Besto kontrollen | 11 | 7 | 18 |
| Stoppet av kontrollen | 0 | 0 | 0 |
| Setningen om dem som skilte seg ut står ordrett | 11 | 7 | 18 |
| En retning med 0 i teksten | 0 | 0 | 0 |
| `dagens_oppsett` deler teksten | 11 | 7 | 18 |

Grunner fra kontrollen: ingen, fordi alle 18 besto. Tid i alt 36,24 s, median 1,34 s per kall, og det lengste var 16,29 s (det første kallet). I §60 ble 10 av de samme 11 dagene stoppet av 0-regelen med dag-3 og dag-5. Med dag-6 besto alle 11.

*Rettet 2026-12-23 kl. 21:32 (gruppens svar kl. 21:32):* det sto «det første kallet, da modellen ble lastet». At modellen ble lastet i det kallet, er ikke slått opp.

Prøven gjelder bare den lokale modellen, seed 42 og 18 grunnlag. Den sier ikke hva modellen skriver med andre grunnlag eller en annen seed. Gemini, Anthropic og OpenAI er ikke prøvd med dag-6.
