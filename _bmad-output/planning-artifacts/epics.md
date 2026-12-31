---
stepsCompleted: [1, 2, 3, 4]
inputDocuments:
  - _bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md
  - _bmad-output/planning-artifacts/architecture/architecture-G74-lund-osen-2026-09-22/ARCHITECTURE-SPINE.md
  - _bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/malinger.md
  - docs/kilder-og-rettigheter.md
excludedDocuments:
  - begrunnelser.md — rasjonale som med vilje er holdt ute av kravene. En nedbryting
    som leser den, skriver rasjonale inn i stories. Trenger en story en begrunnelse
    for å gi mening, er det kravet som er utydelig.
  - gjennomganger/ og memloggene — prosessmateriale, ikke krav.
---

# G74-lund-osen — Epic Breakdown

*Rettet 2026-11-09 (gruppens svar 08.11 kl. 22:14):* der en avgjørelse i dette dokumentet står som én persons, som «Marians beslutning», «godkjent av Marian» eller «Marian bestemte», var den gruppens, og svaret ble gitt i økta for gruppen. Det en person gjorde selv, som å sende en e-post eller regne for hånd, står som før.

## Overview

Nedbryting av OSE Signal i epics og stories, fra en PRD og en arkitekturspine
som begge står som `final` per 2026-09-22.

**Fire føringer gjelder hele nedbrytingen:**

1. **Hver story leveres med test som kan kjøres uten API-kall.** Punkt 14,
   lukket 22.09 som `AD-8`. `tests/conftest.py` sperrer `socket.connect`, så en
   story som trenger nett for å testes, er ikke ferdig. *Rettet 2026-09-26:* her
   sto «Åpent punkt 14, og allerede bindende som `AD-8`».
2. **Meldingsdelen (FR-5xx) skal kunne falle bort uten at resten ryker.** Den
   hviler på en ubesvart Euronext-forespørsel; 28.09 er vår egen frist for å ta
   stilling uten svar. Ingen annen epic skal forutsette at den finnes.
3. **KI-laget (FR-6xx) legges tidlig, ikke sist.** Briefen og PRD-en lover
   KI-bidrag i drift (suksessmål i PRD §7), og det krever at laget har vært i
   bruk over tid. De tre blokkeringene beskriver hva «tidlig» må bestå av, ikke
   at det ikke kan være tidlig: **første KI-epic er *velg modelltjeneste og
   dokumentér betingelse 4*.** Det er papirarbeid, kan gjøres nå, og låser opp
   resten. *Rettet 2026-09-26:* her sto «Eksamen ber om KI-bidrag i drift».
   Emnesiden ber om en KI-generert applikasjon, og om dokumentasjon av hvordan
   KI ble brukt og hvordan koden ble kvalitetssikret (`docs/innlevering.md`),
   ikke om KI i selve applikasjonen.
   *Lagt til 2026-10-06:* suksessmålet heter nå «KI-forklaringen» (`prd.md` §7,
   brief v8), og det krever fortsatt én ukes logget drift.
4. **Blokkerte krav får egne epics, tydelig merket.** Ikke av ryddighetshensyn,
   men fordi blokkeringene kan slå ut: kommer Euronext-svaret som et nei, skal
   meldingsdelen kunne falle bort som **én hel enhet**. Blandes blokkerte krav
   inn blant ublokkerte, etterlater et nei hull spredt utover planen i stedet
   for én epic som strykes. Å holde dem helt utenfor er også feil — da
   forsvinner sporet av at de var planlagt, og det er nettopp det
   refleksjonsrapporten skal kunne lese.

**Hver blokkert epic skal bære fire ting:**

| Felt | Hva det svarer på |
|---|---|
| Blokkert av | Hvilket åpent punkt, med nummer |
| Eier | Hvem som eier punktet |
| Avgjøres | Når |
| Ved nei | Strykes epicen, eller finnes en målt vei rundt slik FR-407 har? |

**Rekkefølgeregelen i KI-epicen er en betingelse, ikke en merknad.** Betingelse 4
i EODHDs godkjenning — at modelltjenesten ikke trener på innholdet — må være
**ført** før artikkeltekst sendes inn i en modell. En story som sender inn tekst
er **blokkert av** dokumentasjonsstoryen. Ikke rekkefølgemessig anbefalt:
blokkert.

**Utvelgelsen av modelltjeneste må kunne forsvares mot betingelse 4**, og det
krever tre konkrete svar per kandidat:

1. Brukes innsendte data til trening?
2. Kan det slås av?
3. Står det i **vilkårene**, eller bare i markedsføringen?

## Requirements Inventory

### Functional Requirements

**4.1 Markedsoversikten**

- **FR-101** — Fem kolonner: selskap, sluttkurs, endring, signalstyrke, retning
- **FR-102** — Standard sortering
- **FR-103** — Retning vises i tre redundante kanaler
- **FR-104** — Hovedindeksen i markedsoversikten *(ny 2026-10-01)*
- **FR-105** — Søylene under hovedindeksen *(ny 2026-10-01)*
- **FR-106** — Børsometeret *(ny 2026-10-08)*
- **FR-107** — Endret signalstyrke siden forrige børsdag *(ny 2026-10-08)*
- **FR-108** — Filter på signalet *(ny 2026-10-08)*
- **FR-109** — Hjelpen på sidene *(ny 2026-10-08)*
- **FR-110** — Innstillinger *(ny 2026-10-08)*
- **FR-407** — Merking av utbyttedager *(ID beholdt fra da kravet lå i datahentingen)*

**4.2 Aksjedetaljen**

- **FR-201** — Kursgraf med seks måneders historikk
- **FR-202** — MA50-linjen tegnes oppå kursen
- **FR-203** — Øvrig innhold
- **FR-204** — Aksjedetaljen for en aksje uten gyldig signal
- **FR-205** — Se nærmere *(lagt til 2026-10-03)*
- **FR-206** — Signaldager i kursgrafen *(ny 2026-10-08)*
- **FR-207** — Kommende eks.dato i kursgrafen *(ny 2026-10-08)*

**4.3 Kommende finansielle hendelser**

- **FR-301** — Kilde og kobling til selskap
- **FR-302** — Hvilke hendelser og hvor langt frem
- **FR-303** — Når kalenderen ikke svarer

**4.4 Datahenting og oppdatering**

- **FR-401** — Henting utløses eksplisitt, aldri av en oppstart
- **FR-402** — Kontroll mot forventet børsdag, ikke mot klokkeslett
- **FR-403** — Etterfylling av kurser etter dager uten bruk
- **FR-404** — Etterfylling av børsmeldinger
- **FR-405** — Avkorting ved lange meldingsintervaller
- **FR-406** — To lagre for kursdata, med hvert sitt ansvar
- **FR-408** — Dagens vurdering lagres per aksje
- **FR-409** — De tre tilstandene skal være skillbare i lageret *(ny 22.09. Rettet 2026-09-24: her sto «vises». Kravet gjelder lageret, ikke en skjerm)*
- **FR-410** — Hovedindeksen hentes i samme kjøring *(ny 2026-10-01)*
- **FR-411** — Demoversjonen har oppdiktede tall i en egen base *(ny 2026-10-03)*
- **FR-412** — Lista over aksjer *(ny 2026-10-08)*
- **FR-413** — Måling av omsetning *(ny 2026-10-08)*
- **FR-414** — Eks.datoer ført for hånd *(ny 2026-10-08)*

**4.5 Meldingsfilter og deduplisering**

- **FR-501** — Deduplisering av språkdubletter
- **FR-502** — Kategorifilter i tre bøtter
- **FR-503** — Eks.dato som datakilde for utbyttemerking

**4.6 KI-laget og grensen mot regelbasert kode**

- **FR-601** — Av/på-bryteren er brukersynlig
- **FR-602** — Visningen når KI-laget er av
- **FR-603** — KI-teksten sier ikke mer enn grunnlaget
- **FR-604** — Logging av KI-bidraget, fra første kjøring
- **FR-605** — Promptversjon og modell lagres med hver KI-tekst
- **FR-606** — Relevansskalaen
- **FR-607** — KI-teksten om dagen på forsiden *(lagt til 2026-10-03)*
- **FR-608** — Valg av tjeneste *(lagt til 2026-10-05)*

*Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.8), godkjent av Marian kl. 12:46:* titlene på FR-603 og FR-605 følger `prd.md` etter omskrivingen 05.10. Her sto «FR-603 — Usikkerhet vises som forbehold, ikke som rekkefølge» og «FR-605 — Promptversjon og modell lagres med hver vurdering». Den gamle FR-603 heter nå FR-603A. FR-602A, FR-603A, FR-604A og FR-606A står i `prd.md` §4.6A og gjelder plan A, utenfor v1. De telles ikke med i de 51.

**4.7 Signalstyrke og retning**

- **FR-701** — Tre navngitte sjekker
- **FR-702** — Nøytralsone i trendsjekken
- **FR-703** — Signalstyrke
- **FR-704** — Retning
- **FR-705** — Terskel for at en aksje skiller seg ut
- **FR-706** — Synlig begrunnelse i aksjedetaljen

**34 FR-er i alt.** FR-409 kom til 22.09, da konsekvensen av `AD-7` ble
avgjort eksplisitt i stedet for å bli stående som en stille mangel.

*Lagt til 2026-10-01:* FR-104, FR-105 og FR-410 kom til med hovedindeksen OSEBX i
v1 (Marians beslutning), så det er 37 FR-er.

*Rettet 2026-10-03:* FR-205 (story 8.4) og FR-607 (story 10.6) kom til med
Marians beslutninger 02.10 og sto i PRD-en, men manglet i lista. Med dem er det
39 FR-er.

*Lagt til 2026-10-03:* FR-411 kom til med demoversjonen (Marians beslutning), så
det er 40 FR-er.

*Lagt til 2026-10-05:* FR-608 kom til med valget av KI-tjeneste (gruppens
beslutning 04.10), så det er 41 FR-er.

*Lagt til 2026-10-08:* FR-106–FR-110, FR-206, FR-207 og FR-412–FR-414 kom til
med endringsforslaget 08.10 (Marians beslutning), så det er 51 FR-er. FR-101,
FR-102, FR-201, FR-202, FR-407, FR-409, FR-411 og NFR-01 har fått tillegg.

### NonFunctional Requirements

- **NFR-01** — Daglig drift skal holde seg innenfor API-kvoten
- **NFR-02** — Brukeren venter aldri på en henting
- **NFR-03** — Manglende data stopper ikke hovedflyten
- **NFR-04** — KI-laget skal ikke kunne ta ned hovedflyten
- **NFR-05** — Norsk i grensesnitt og forklaringer
- **NFR-06** — Løsningen gir ikke investeringsråd
- **NFR-07** — Rådata bevares fra første kjøring
- **NFR-08** — Bare tall vi kan stå for *(lagt til 2026-10-03)*

*Rettet 2026-10-03:* NFR-08 kom inn i PRD-en 2026-10-01 og sto i NFR Coverage
Map, men manglet i lista. Med den er det åtte NFR-er.

### Additional Requirements

Fra `ARCHITECTURE-SPINE.md`. Disse er bindende på samme måte som FR-ene, og
flere av dem er **allerede oppfylt i kode** — de er merket med opphav.

**Lagring og datamodell**

- `AD-3` — Én port per eid datasett, én skriver per datasett. Portene er
  `Kurslager`, `Meldingslager`, `Vurderingslager`, `KILogg`. *`Meldingskilde` omdøpt
  2026-09-24 etter navneregelen i spinen: porten har en skriver.* *Bruddet med
  `Kurskilde` ved siden av `Kurslager` ble lukket 2026-09-25 i story 1.4c (`a91ef79`)*
- `AD-4` — SQLite fra standardbiblioteket. Ingen hostet database. *Bekreftet av
  faglærerstaben 22.09*
- `AD-5` — `erstatt_serie(symbol, rader, hentet)` gjør DELETE+INSERT i én
  transaksjon, og setter `sist_hentet` i samme transaksjon. Ingen `legg_til_rad`.
  *Rettet 2026-09-24: `hentet` manglet*
- `AD-6` — Rådata er uforanderlige filer, aldri rader. `<prefiks>-raa-<dato>.json`
- `AD-7` — `Vurderingslager` og `KILogg` har ingen slette- eller endremetode.
  `skriv` avviser enhver dato som ikke er inneværende børsdag
- `AD-18` — `vurdering` lagrer kursen som **verdi**, ikke som fremmednøkkel
- `AD-19` — Porten returnerer `list[Kursrad]` med norske felt. **Innføres i
  SAMME endring som SQLite-adapteren**, ikke som egen runde. *Rettet
  2026-09-24:* slik ble det ikke. Rekkefølgen ble story 1.2 (`Kursrad` og
  porten, `a796214`), 1.3 (SQLite-adapteren, `f4fada0`) og 1.4a–c. `Kursrad`
  kom i en egen endring før adapteren, som i spinens «Slik det ble»
- `AD-16` — Skjemaendringer skjer med nummererte migrasjoner. Migrasjonsløperen
  må styre transaksjonen selv; `executescript()` gjør implisitt COMMIT

**Arkitekturgrenser**

- `AD-1` — Kjernen gjør ingen I/O *(oppfylt: commit `01af1a5`, `706720f` m.fl.)*
- `AD-2` — Nettkall bare i skallet, én hentefunksjon per kilde, injisert
- **Gjenstående brudd:** `kursdata.py` gjør I/O i dag — `SnapshotKilde.fra_fil`
  leser fil, `nyeste_snapshot` globber katalog, og `app.py` kaller den direkte
  utenom enhver port. Utskillingen er arbeid som må gjøres. *Lukket 2026-09-25:
  story 1.5 flyttet lesingen til `lagring_fil.py` og oversettelsen til
  `eodhd.py`, commit `23af8db`. `app.py` får en `Kursleser` fra
  `lagring_fil.nyeste_leser`*

**Drift og leveranse**

- `AD-9` — Imaget inneholder aldri data. Bygges fra repoet, som ikke har noen
- `AD-10` — Webserveren starter aldri en henting. `docker run` koster null kall
- `AD-11` — To volumer: `ose-db` og `ose-raa`
- `AD-12` — Hemmeligheter fra miljøet, aldri fra image eller git
- `AD-17` — Hentekommandoen skriver dagens vurdering i samme kjøring
- `AD-20` — Børsdager i Europe/Oslo, tidsstempler i UTC. **To kjente feil i
  kode:** `fetch_prices.main` blander lokal dato og UTC; `meldinger._minutt`
  kutter på tegn 16 uten å gå via et tidsobjekt

**Kvalitet**

- `AD-8` — Nettverk sperret i testkjøringen *(oppfylt: commit `266e6d9`, 166
  tester grønne 2026-09-22. DNS og proxy sperret i `982b216`, 23.09)*
- `AD-13` — Signalparametre er konstanter med måling bak seg *(oppfylt:
  `NOYTRALSONE`, `VOLUMFAKTOR`, `TERSKEL`, `VOLATILITET_VINDU` og `VOLUM_VINDU`
  i `signalberegning.py`. Linjenumre byttet med navn 2026-09-24. Terskel,
  volumfaktor og nøytralsone i commit
  `8e88ecd`, de to vinduene i `eb7fd9a`)*
- `AD-14` — Deduplisering før kategorifilter *(oppfylt: commit `9acb55c`)*
- `AD-15` — En aksje som mangler data stopper ikke hovedflyten *(oppfylt:
  hentingen i `fetch_prices.hent_universet`, commit `352e3a2`; visningen i
  `markedsoversikt.py`, `706720f`, og `app.py` + `index.html`, `f4112fc`)*

**Låste parameterverdier fra `malinger.md`** — en story som rører disse, skal
stoppe mot målingen, ikke mot hukommelse:

| Parameter | Verdi | Målt |
|---|---|---|
| Terskel | **2** | §7.4, 199 handelsdager |
| Volumfaktor | **1,5 ×** | §7.4 |
| Nøytralsone | **±2 %** | §7.4 |
| `VOLATILITET_VINDU` | **20** | §9, 2 985 aksjedager |
| `VOLUM_VINDU` | **20** | §9, 2 985 aksjedager |
| MA-vindu | **50** | FR-701 |
| Minste historikk | **175 handelsdager** | FR-406 |

**Vilkårsbegrensninger fra `docs/kilder-og-rettigheter.md`**

- Euronext forbyr automatisert henting fra NewsWeb uten tillatelse på forhånd.
  Forespørsel sendt 21.09, **ubesvart**. Dette treffer FR-404, FR-501, FR-502,
  FR-503 og dermed FR-407 hvis den velger meldingsveien
- EODHDs godkjenning av språkmodellbruk har fire betingelser. **Betingelse 4 —
  at modelltjenesten ikke trener på innholdet — er udokumentert**, og må føres
  **før** artikkeltekst sendes inn i en modell
- Ingenting forlater maskinen: «the output stays local, the project is not
  publicly deployed»

### UX Design Requirements

**Ingen.** `[CU] bmad-ux` er bevisst hoppet over — UX-innholdet ligger i PRD-en
som ordinære funksjonelle krav (FR-101 fem kolonner, FR-103 retning i tre
redundante kanaler, FR-201/202 grafen, FR-204 tom-tilstand, FR-706 synlig
begrunnelse), og NFR-05 dekker språk. Det finnes derfor ingen egne UX-DR-er å
hente ut, og ingen er oppfunnet for å fylle seksjonen.

*Oppfølging 2026-09-23:* beslutningen står — det finnes fortsatt ingen UX-DR-er,
og designet ble ikke laget på forhånd. Men `[CU] bmad-ux` kjøres **sent**, som
en gjennomgang av de to skjermbildene som finnes, ikke som design fra bunnen:
**story 8.2**. To skjermbilder bærer hele inntrykket, og jo enklere
applikasjonen er, jo tydeligere må den være. Beslutningen om å hoppe over
steget er ført i PRD-memloggen 22.09, ikke 20.09 som den senere ble omtalt som.

### FR Coverage Map

**Levert før nedbrytingen — 12 FR-er.** Bygget som ren logikk med tester. De
*berøres* av Epic 1 gjennom `Kursrad`, men leverer ingen ny brukerverdi der.

| FR | Levert i |
|---|---|
| FR-101, FR-102 | `markedsoversikt.py`, commit `706720f`. *Lagt til 2026-10-07:* endringen i NOK i FR-101 er Epic 8, story 8.5 (Marians beslutning kl. 23:11). *Lagt til 2026-10-08:* lista som er aktiv i FR-101 er Epic 2, story 2.11, periodevalget i FR-101 er Epic 8, story 8.17, og sorteringen ved klikk i FR-102 er Epic 8, story 8.15 (endringsforslaget 08.10). |
| FR-103 | `markedsoversikt.py` + `index.html`. **`706720f` inneholdt bruddet** — den hadde `Retningsvisning("Opp", "↑", "opp")`, mens kravet krever modellens egen streng. Oppfylt av den senere commiten som fjernet oversettelsen |
| FR-201 | `aksjedetalj.py` `076bb12`, `graf.py` `b6ba9d8` |
| FR-202, FR-204 | Samme, **pluss `app.py` og `src/templates/`** — tegnforklaring, 200-svar og «kunne ikke regnes»-beskjed ligger der. *Lagt til 2026-10-08:* periodevalget i FR-201 er Epic 8, story 8.16, og sjekk 2 og 3 i grafen (FR-202, tillegget) er Epic 8, story 8.7 (endringsforslaget 08.10) |
| FR-701 – FR-705 | `signalberegning.py`, commit `01af1a5` |
| FR-706 | `aksjedetalj.py` (`076bb12`) + `aksje.html`. **Ikke `signalberegning.py`** — kravet gjelder aksjedetaljen |

**Merk at tabellen er skrevet fra kjernemodulene.** `app.py` og
`src/templates/` bærer halvparten av fem av disse kravene, og sto ikke nevnt før
kontrollen 22.09 fant det.

*Rettet 2026-10-03 (kontrollen 26.09, E7):* FR-101 ble endret 23.09, og story 1.4c i Epic 1 oppfyller kravet slik det står nå. FR-101 er altså også levert i Epic 1, selv om FR-lista for Epic 1 ikke nevner det.

**Fordelt på epics — 22 FR-er.** *Rettet 2026-09-24: her sto 21. Tabellen har 22, og summen under er 12 + 22.*

| FR | Epic |
|---|---|
| FR-203 | **Epic 5, 6 og 7 — delt.** «Øvrig innhold» er meldinger *pluss* KI-forklaring *pluss* hendelser. `aksjedetalj.py` sier selv at alle tre mangler med vilje. Å mappe den til én epic ville vært feil. *Lagt til 2026-10-07:* høy og lav i FR-203 er Epic 2, story 2.10 (lagringen), og Epic 8, story 8.5 (visningen), etter Marians beslutning kl. 23:11. |
| FR-301, FR-302, FR-303 | Epic 7 🔒 |
| FR-401, FR-402, FR-403 | Epic 2 |
| FR-404, FR-405 | Epic 6 🔒 |
| FR-406, FR-408, FR-409 | Epic 1 |
| FR-407 | Epic 2 |
| FR-104, FR-105, FR-410 | Epic 2 *(lagt til 2026-10-01)*. *Lagt til 2026-10-08 kl. 21:48:* periodene for søylene i FR-105 er Epic 8, story 8.17 |
| FR-501, FR-502, FR-503 | Epic 6 🔒 |
| FR-601, FR-602, FR-603 | Epic 10 *(rettet 2026-10-13)* |
| FR-606 | Ikke i v1: skalaen brukes ikke i applikasjonen (`prd.md`, FR-606) *(rettet 2026-10-13)* |
| FR-602A, FR-603A, FR-604A, FR-606A | Epic 5 🔒 *(lagt til 2026-10-13)* |
| FR-604, FR-605 | Epic 4 |
| FR-205 | Epic 8 *(lagt til 2026-10-03)* |
| FR-607 | Epic 10 *(lagt til 2026-10-03)* |
| FR-411 | Epic 3 *(lagt til 2026-10-03)* |
| FR-608 | Epic 10 *(lagt til 2026-10-05)* |
| FR-106, FR-107, FR-108, FR-109, FR-110, FR-206, FR-207 | Epic 8 *(lagt til 2026-10-08)*: 8.6, 8.12, 8.11, 8.9 og 8.13, 8.10, 8.8 og 8.18 |
| FR-412, FR-413, FR-414 | Epic 2 *(lagt til 2026-10-08)*: 2.11 og 2.12, 2.13, 2.14. De ferdige listene i FR-412 er Epic 8, story 8.11 |

*Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.8), godkjent av Marian kl. 12:46:* her sto «FR-601, FR-602, FR-603, FR-606 | Epic 5 🔒». Kravene ble skrevet om 05.10. FR-601, FR-602 og FR-603 bygges i Epic 10, FR-606 brukes ikke i v1, og Epic 5 har nå bare A-variantene.

*Rettet 2026-10-03 (kontrollen 26.09, E7):* tabellen viser epicen der kravet først bygges. FR-401 hører også til Epic 3, der en story oppfyller tom-tilstanden, og FR-408 også til Epic 2, der story 2.5 skriver vurderingen i hentingen.

**12 + 22 = 34.** Alle FR-er er plassert.

*Lagt til 2026-10-01:* med FR-104, FR-105 og FR-410 er det 12 + 25 = 37.

*Rettet 2026-10-03:* FR-205 og FR-607 manglet i tabellen. Med dem er det
12 + 27 = 39.

*Lagt til 2026-10-03:* med FR-411 er det 12 + 28 = 40.

*Lagt til 2026-10-05:* med FR-608 er det 12 + 29 = 41.

*Lagt til 2026-10-08:* med FR-106–FR-110, FR-206, FR-207 og FR-412–FR-414 er det
12 + 39 = 51. Tillegget til FR-407 (justeringsdagene i grafen) er Epic 8, story
8.14, og tillegget til FR-409 («ikke i lista») er Epic 2, story 2.11.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.8), godkjent av Marian kl. 12:46:* summen står: 12 + 39 = 51. FR-601, FR-602 og FR-603 er flyttet til Epic 10, og FR-606 står som ikke i v1, men alle er fortsatt plassert. A-variantene telles ikke, som i kravlista.

### NFR Coverage Map

| NFR | Dekning |
|---|---|
| **NFR-01** Kvote | **Eid av Epic 2.** Tverrgående støtte: `AD-8` gjør at ingen test kan bruke kvote |
| **NFR-02** Venter aldri | **Eid av Epic 2** (`AD-10`). Brødteksten rettet 22.09 fordi den lovet en mekanisme som ikke finnes |
| **NFR-03** Manglende data | **Tverrgående.** Delvis levert: `hent_universet` fortsetter ved feil (`352e3a2`), `app.py` tåler `kilde=None`, FR-204 finnes. **Kontroll på hver story:** en test for den tomme eller manglende stien |
| **NFR-04** KI tar ikke ned hovedflyten | **Eid av Epic 5.** Bortfaller hvis Epic 5 strykes. *Rettet 2026-09-24:* bortfaller ikke med Epic 5 alene. Epic 5B begrenses også av NFR-04 (5B.2 og 5B.3), så kravet gjelder så lenge én av dem bygges |
| **NFR-05** Norsk | **Tverrgående, levert i alt som finnes.** **Kontroll på hver visningsstory:** all brukervendt tekst er norsk |
| **NFR-06** Ikke investeringsråd | **Tverrgående.** Forbeholdstekst finnes: `src/templates/index.html:108` sier «Signalstyrken er 0–3 og sier hvor kraftig de tre sjekkene slår ut — *ikke om aksjen bør kjøpes eller selges*». Kravet er likevel et **forbud**, ikke et tekstkrav: ingen del av grensesnittet skal formuleres som anbefaling. **Kontroll på hver visningsstory:** ordlyden leses mot NFR-06 |
| **NFR-07** Rådata bevares | **Eid av Epic 1** (`AD-6`). Delvis levert: `fetch_prices` skriver tidsstemplede øyeblikksbilder (`352e3a2`) |
| **NFR-08** Bare tall vi kan stå for *(lagt til 2026-10-01)* | **Tverrgående.** Levert i det som finnes: «Ukjent» i FR-101, og ingen fallback mellom `close` og `adjusted_close` i `eodhd.py`. **Kontroll på hver visningsstory:** et tall som mangler eller ikke består kontrollen, vises som «–» med grunnen. For KI-teksten gjelder FR-603 |

*Lagt til 2026-10-13, Marians ja kl. 13:44, etter faglærers tilbakemelding 06.10 (`tilbakemelding-product-brief.md`):* FR-411 er også tverrgående. **Kontroll på hver visningsstory:** det storyen viser, vises også med demobasen, og en test krever det. Gjelder fra 8.0c.

**Alle sju NFR-er er plassert:** fire eid av en epic (NFR-01, 02, 04, 07), tre
tverrgående med navngitt kontroll (NFR-03, 05, 06).
*Rettet 2026-10-01:* med NFR-08 er det åtte: fire eid av en epic og fire
tverrgående (NFR-03, 05, 06 og 08).

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.4), godkjent av Marian kl. 12:46:* fotnoten som raden for NFR-06 siterer, står nå i `src/templates/index.html:137`, ikke på linje 108. Den endres i 8.0c til «Signalstyrken sier hvor mange av de 3 sjekkene som slo ut, ikke om du bør kjøpe eller selge.» Forbeholdet om kjøp og salg står fortsatt synlig.

*Rettet 2026-11-11 (gruppens ønske 11.11 kl. 17:44, story 8.26):* fotnoten under tabellen på oversikten og i Min liste er tatt bort. Det den sa om sluttkursen, endringen og signalstyrken, står bak «?» ved kolonnene, og at signalstyrken ikke sier om du bør kjøpe eller selge, står synlig i innledningen på oversikten og i Min liste (NFR-06). Svaret føres etter instruksjonen kl. 18:01 11.11 og tillegg 1, som lagres i `docs/ai-prompts/2026-11-11.md` etter gruppens ja.

## Epic List

**Rekkefølge.** Pilene er harde avhengigheter, ikke anbefalinger.
Nummereringen er ikke byggerekkefølgen; grafen gjelder. *Lagt til 2026-09-24.*

```
Epic 1 (lagring) ──> Epic 2 (henting) ──> Epic 3 (leveranse)
                 └─> Epic 4.3 (SQLite-adapter for KILogg)

Epic 4.1 (papirarbeid)  ─┐  ingen avhengighet —
Epic 4.2 (port + minne) ─┘  parallelt med Epic 1 fra dag én

Epic 6 (meldinger) 🔒 ──> Epic 5 (KI i drift) 🔒 <── Epic 4.1
Epic 7 (hendelser) 🔒

Epic 2 ──> Epic 8.1 (brukertest) ──> Epic 8.2 (UX-gjennomgang)

Epic 4.1 + 4.2 ──> Epic 5B (KI forklarer signalet) 🔀 <── Epic 1.4a
                   utløses av nei eller taushet fra Euronext 28.09

Epic 1.9 (aksje-tabellen) ──> Epic 2 skriver til basen
Epic 2.2 + 2.5 ──> Epic 2.7 (historikken i aksjedetaljen)
Epic 2.1 ──> 2.1b (basen) ──> 2.5 ──> de daglige kjøringene til basen
Epic 2.1b ──> 2.1c (målingene) ──> 2.5   *(lagt til 2026-09-29)*
Epic 2.1b ──> Epic 4.3 (samme åpning av basen)
Epic 2.3 + 4.3 ──> 2.8 (indeksen hentes) ──> 2.9 (indeksen vises) ──> 2.9b (søylene)   *(lagt til 2026-10-01)*
Epic 2.2 ──> 2.9
Epic 4.1 ──> Epic 9.5 (relevanseksperimentet, del 2)   *(utgår 2026-10-06)*
Epic 2.5 ──> Epic 10.2 (teksten lages rett etter vurderingen)   *(lagt til 2026-10-03, E6)*
Epic 4.3 + 8.1 + 10.3 ──> Epic 10.4 (måle bidraget, med KILogg)   *(lagt til 2026-10-03, E6)*
Epic 4.0 + 4.2 + 4.3 ──> Epic 10.2 (nettsperren og KILogg før modellen)   *(lagt til 2026-10-05)*
Epic 10.1 ──> Epic 10.2 (grunnlaget)   *(lagt til 2026-10-05)*
Epic 3.4 + 10.2 + 10.3 ──> Epic 3.4b (KI-tekstene i demoen)   *(lagt til 2026-10-05)*
Epic 2.3 + 3.4 ──> Epic 2.3b (nye forsøk med kallene som er igjen)   *(lagt til 2026-10-05)*
Epic 8.0 ──> 8.0b + 8.0c ──> Epic 8.1   *(lagt til 2026-10-05)*
Epic 2.10 (høy og lav lagres) ──> Epic 8.5 (kroner, høy og lav)   *(lagt til 2026-10-07)*
Epic 2.3 + 2.8 ──> 2.11 (lista i basen) ──> 2.12 (velge og bytte) ──> 8.11 (ferdige lister)   *(lagt til 2026-10-08)*
Epic 2.3 + 2.8 ──> 2.13 (måling av omsetning) ──> 8.11   *(lagt til 2026-10-08)*
Epic 2.3 ──> 2.14 (eks.datoer for hånd) ──> 8.18 (eks.dato i grafen) <── 2.6   *(lagt til 2026-10-08)*
Epic 2.9b ──> 8.6 (børsometeret)   *(lagt til 2026-10-08)*
Epic 8.16 (startdagen) ──> 8.17 (periodene i oversikten) <── 8.3 + 8.6   *(lagt til 2026-10-08)*
Epic 2.7 ──> 8.8 (signaldager) og 8.12 (endret signalstyrke) <── 8.3   *(lagt til 2026-10-08)*
Epic 2.6 ──> 8.14 (justeringsdager)   *(lagt til 2026-10-08)*
Epic 8.0b ──> 8.9 (omvisningen) og 8.13 (Lær noe nytt)   *(lagt til 2026-10-08)*
Epic 8.0b + 8.3 + 10.3 ──> 8.10 (Innstillinger)   *(lagt til 2026-10-08)*
Epic 8.17 («Sammenlign med») ──> 8.12   *(lagt til 2026-10-08 kl. 21:48)*
```

*Lagt til 2026-10-08:* 8.6 sier i forslaget at den avhenger av 8.17 for
periodene, og 8.17 at den avhenger av 8.6. Grafen følger rekkefølgen Marian
godkjente: 8.6 først, med siste børsdag, og periodene i børsometeret kommer med
8.17. 8.7, 8.15 og 8.16 har ingen åpne avhengigheter. 8.9 bygges etter sidene den
viser.

*Lagt til 2026-10-05:* 10.2 skriver til `KILogg` (FR-604), og nettsperren må
dekke hele testkjøringen før noe kan kalle Ollama (`AD-8`). Derfor kommer 4.0,
4.2 og 4.3 før 10.2. Rekkefølgen for KI-laget er da 4.0, 4.2, 4.3, 10.1, 10.2,
3.1 med compose-fila, 10.3, 10.6, 3.4 og 10.7. 10.8 er kandidat til v1.1. Blir
tiden knapp, gir den lokale modellen alene gratis KI for alle, og 10.7 kan
vente.

*Rettet 2026-10-05, gruppens beslutning kl. 16:53, etter svaret fra
hjelpelæreren (`docs/innlevering.md`, «Svaret, 2026-10-05»):* 3.1, 3.2, 3.3
og 3.4 uten KI-tekster bygges rett etter 2.3. KI-laget kommer så i rekkefølgen
4.0, 4.2, 4.3, 10.1, 10.2, 10.3, 10.6, 3.4b og 10.7. 3.4b er KI-tekstene i
demoen. 10.8 er fortsatt kandidat til v1.1. Hentingen fortsetter hver børsdag
uansett hva som bygges, fordi en vurdering ikke kan fylles inn senere (`AD-7`).
En bygging som ikke er ferdig kl. 22:00, stopper på en commit, så hentingen kan
kjøres fra main.

*Lagt til 2026-10-05, gruppens beslutning kl. 19:17:* rekkefølgen er 2.3, 3.1–3.4, 2.3b, og så KI-laget. Når jobben kjører fra en egen arbeidskopi av main (svar 3 under story 2.3), gjelder ikke lenger regelen over om at byggingen stopper kl. 22:00.

*Lagt til 2026-10-17:* fra 19.10 går hentingen fra kl. 21:00 på børsdager (beslutningen 16.10 kl. 21:09 under story 2.3, `malinger.md` §31). Der regelen om at byggingen stopper, fortsatt gjelder, er klokkeslettet kl. 21:00.

*Lagt til 2026-10-20 kl. 15:24:* fra 20.10 går hentingen fra kl. 22:00 på børsdager igjen (gruppens svar 19.10 kl. 22:19 under story 2.3, `malinger.md` §37). Der regelen om at byggingen stopper, fortsatt gjelder, er klokkeslettet kl. 21:40.

*Lagt til 2026-10-05, Marians beslutning kl. 21:23:* 8.0b og 8.0c bygges etter 2.3b og før KI-laget.

*Lagt til 2026-10-06, Marians beslutning:* tilbakemeldingen på briefen ([`tilbakemelding-product-brief.md`](tilbakemelding-product-brief.md)) ber om at oversikten og aksjedetaljen er ferdige og stabile i demoen før KI-laget bygges ut, og at antall epics ikke vokser. Rekkefølgen fra 05.10 står: 2.3 først, fordi kveldshentingen da går fra egen arbeidskopi, og demoen kan bygges over flere dager uten stopp kl. 22:00. Så 9.6 og 3.1–3.4, før 2.3b, 8.0b, 8.0c og KI-laget.

*Rettet 2026-10-03 (kontrollen 26.09, E6):* grafen manglet to harde avhengigheter som står i storyene. 10.2 lager teksten i hentekommandoen rett etter vurderingen, og trenger derfor 2.5. 10.4 avhenger av 8.1 og 10.3, og måler bidraget med `KILogg` over minst én ukes drift, som krever 4.3.

*2026-09-28:* plan B er utløst. Epic 5, 6 og 7 er ute av v1, og Epic 5B heter Epic 10.

**Prioritering, besluttet 2026-09-23:** Epic 1, 2 og 3 først, fordi det er at
noen utenfor gruppen kan kjøre `docker run`, hente kurser og se begge
skjermbildene med ekte data. Brukertesten (8.1) kommer rett etter Epic 2, ikke
før innlevering. UX-gjennomgangen (8.2) kommer sent. Ingen utvidelse av
omfanget, og forbedringer ut over v1 tas først når dette er kontrollert og
virker. Begrunnelsen står i PRD-memloggen og i refleksjonsloggen 23.09.
**Epic 4.1 og 4.2 tas parallelt med Epic 1** (plan B, besluttet 23.09). De er
papirarbeid og en port, og de trengs i både plan A og plan B.

- **Epic 1 før Epic 2:** hentingen skriver gjennom `Kurslager`, som Epic 1
  oppretter. Uten porten har Epic 2 ingenting å skrive til.
- **Epic 2 før Epic 3:** Dockerfilen pakker to kommandoer, og den ene er
  hentekommandoen (`AD-10`). Den må finnes før den kan pakkes.
- **Epic 4.1 er parallell fra dag én.** Det er papirarbeid uten kodeavhengighet,
  og det er dette som gjør «KI tidlig» mulig i det hele tatt.
- **Bare Epic 4.3 venter på Epic 1.** Porten `KILogg` er en `Protocol` og vet
  ikke om lagringsformen — det er hele poenget med `AD-3`. Den kan defineres og
  prøves i sin helhet mot en minneimplementasjon, slik `MinneKilde` alt gjør i
  35 testreferanser over fire testfiler. Bare **SQLite-adapteren** trenger
  databasen. To av Epic 4s tre deler kan derfor kjøre parallelt med Epic 1.
  *Rettet 2026-09-25:* `MinneKilde` ble fjernet i story 1.4c. `MinneKurslager`
  viser det samme i dag: porten `Kurslager` prøves mot den i minnet.
- **Epic 5 etter både Epic 4.1 og Epic 6.** Se avhengighetsvarselet under.
- **Epic 8.1 rett etter Epic 2, ikke etter Epic 3.** Brukertesten trenger ekte
  data og begge skjermbildene, ikke Docker. Den kan kjøres på vår egen maskin.
- **Epic 8.2 etter 8.1.** Funnene fra brukertesten er det viktigste
  grunnlaget for gjennomgangen.

**Prioritering, oppdatert 2026-09-27**, etter svarene fra faglærerne og kodegjennomgangen av Epic 1. Prioriteringen fra 23.09 står, og rekkefølgen innenfor den er:
- *Må med, fordi faglærerne krever det:* databasen i bruk i Epic 2, med skrivingen først, fordi en vurdering ikke kan etterfylles (`AD-7`), og fordi «Adopsjon» og «Fortsatt bruk» i PRD §7 krever at vi bruker løsningen jevnlig. Punkt 23 avgjøres denne uka, fordi det blokkerer 2.1 *(avgjort 28.09)*. Deretter Dockerfile og README (Epic 3), `docs/kvalitetssikring.md` (9.1) og refleksjonsrapporten.
- *Det vi prøver å få til:* `aksje` med relasjoner (1.9) før Epic 2 skriver til basen, historikken i aksjedetaljen (2.7), KI-laget (4.0–4.3, og 5B.1–5B.3 hvis Euronext sier nei eller ikke svarer 28.09 (utløst 28.09)), målingene av KI (9.5 og 5B.4), brukertesten (8.1), og et kort demomanus med en reserve på kjente data (punkt D i `docs/innlevering.md`).
- *Hvis tiden strekker til:* 8.2 med endringene fra brukertesten, og 2.6.

Ingen av 1.9, 2.7 og 9.5 utvider omfanget: 1.9 er en skjemaendring før basen har data, 2.7 svarer på FR-408s eget spørsmål (punkt 20), og 9.5 er et suksessmål i PRD §7. «KI-bidrag i drift» krever minst én ukes drift før demonstrasjonen, som vi har anslått til uke 45, så KI-teksten må lages hver dag fra rundt 26.10.

**Prioritering, endret 2026-10-08, Marians beslutning** (endringsforslaget 08.10, [`sprint-change-proposal-2026-10-08.md`](sprint-change-proposal-2026-10-08.md), godkjent kl. 08:04 med endringene kl. 08:06): femten idéer er «Fast i v1», og 17 storyer kom til. «Ingen utvidelse av omfanget» fra 23.09 gjelder ikke dem. Rekkefølgen:
1. 2.3 bygges ferdig først, med kontrollpunktet om lista som parameter.
2. 3.1–3.4 før README-prøven 13.–16.10, med demoen i punkt 4.4 i forslaget.
3. 2.3b, 8.0b og 8.0c, som besluttet 05.10 og 06.10.
4. 4.0, 4.2, 4.3, 10.1 og 10.2, så KI-teksten lages hver dag fra rundt 26.10.
5. 10.3 og 3.4b rett etter 10.2, før de nye storyene, fordi KI-teksten må vises og være med i demoen for suksessmålet «KI-forklaringen».
6. De nye som bare leser det vi har, og er små: 8.15, 8.16 og 8.7.
7. Det som trenger historikken: 2.7, så 8.8 og 8.12. 2.6, så 8.14, og 2.14 og 8.18.
8. 10.6 og 10.7.
9. 2.8, 2.9, 2.9b, så 8.6 og 8.17.
10. 8.3, så 8.10, 8.9 og 8.13.
11. Lista: 2.11, 2.12, 2.13 og 8.11. 2.13 kan tas tidligere, fordi den ikke endrer lista.
12. 8.1, brukertesten for «Brukerutfall», har fast plass før uke 45 og før 8.2. 8.2, 8.4, 8.5, 2.10, 2.4 og 9.2 der de passer.

*Lagt til 2026-10-08 kl. 21:48:* storyene krever at 8.3 kommer før 8.17 og 8.12, og 8.17 før 8.12. Punkt 7, 9 og 10 følger ikke det, og rettes når rekkefølgen tas opp igjen etter README-prøven.

*Lagt til 2026-10-11, Marians beslutning:* 8.0d bygges etter 8.0b og 8.0c og før KI-laget (kl. 12:13).

Rekkefølgen tas opp igjen etter README-prøven, når farten er kjent. «Egen» avgjøres i planen for 2.12, og navnet på FR-407 og 2.6 i planen for 2.6.

*Lagt til 2026-10-13, endringsforslaget 13.10 ([`sprint-change-proposal-2026-10-13.md`](sprint-change-proposal-2026-10-13.md)), godkjent av Marian kl. 12:46:* 8.0e kommer etter 8.0c og før 8.0d. 10.6 kommer etter 2.9, fordi den trenger hovedindeksen (svar 16). Plassen til 8.19, 8.10b og resten avgjøres etter README-prøven (spørsmål 14 og 15). 2.15, endringen i 8.14 og tillegget i 10.1 og 10.2 føres etter prøven i kveld (N1, svar 6 og 23).

*Lagt til 2026-10-14 (gruppen kl. 22:19 og 22:25, «ja» og «1 ja mest mulig inn før readme prøven og 2 = ja»):* Rekkefølgen etter 8.0d er 8.15, så 2.8, 2.9 og 2.9b, 8.3, 8.10, 8.16 og 8.17, 2.7 og 8.8, 10.1–10.3, 8.10b, 10.6, og til slutt 2.11 og 2.12. README-prøven tas når mest mulig av dette er bygget, og senest én uke før innleveringen. Det erstatter linja under story 3.4 om at prøven tas etter at 8.0d er flettet (§9 i `docs/kvalitetssikring.md`).

*Lagt til 2026-10-15 (gruppens svar 10 kl. 14:47, spesifikasjonen for 8.15):* etter 8.15 kommer KI-laget først, med 4.2, 4.3 og 10.1–10.3, så resten i rekkefølgen fra 14.10 kl. 22:19 og 22:25. Grunnen er suksesskriteriet «KI-forklaringen» i briefen v8: én ukes drift skal være logget før demonstrasjonen.

*Avgjort 2026-10-17 kl. 22:06 (gruppens svar i chatten med rådet):* KI-tekstene i demoen (story 3.4b) bygges søndag 18.10 rett etter de to README-PR-ene og før 2.9b, fordi demoen i dag ikke har noen KI-tekst.

*Avgjort 2026-10-17 kl. 22:38, 22:41 og 22:42 (gruppens svar):* fire ting kommer inn: linter og formatterer i CI (story 9.7), tester i ekte nettleser, UX-gjennomgangen (8.2) med bilder av designarbeidet, og tabellen på smal skjerm. Søylene (2.9b) bygges før KI-tekstene i demoen (3.4b), og det erstatter rekkefølgen mellom de to i linja over fra kl. 22:06. Hovedindeksen blir en stiplet linje i kursgrafen på aksjesiden, som story 2.9c etter 2.9b. I natt bygges 9.7, 2.9b og 2.9c i den rekkefølgen, én PR hver.

*Avgjort 2026-10-18 kl. 00:03 (gruppens svar):* kopien `.agents/skills/` tas bort (story 9.8), og README-prøven tas første gang i uke 43, etter at de to README-PR-ene er flettet, og på nytt senest én uke før innleveringen, med ZIP-fila som leveres.

*Rettet 2026-10-21 kl. 18:33:* Delen av linja over om README-prøven i uke 43 (gruppens svar 18.10 kl. 00:03) gjelder ikke lenger. Prøven på en ren maskin er utsatt til v1 er ferdig bygget, etter avgjørelsen 2026-10-21 kl. 18:33 under «Prioritering» og story 3.3 i `epics.md`.

*Avgjort 2026-10-18 kl. 00:20 (gruppens svar):* et skjermbilde av oversikten i demoen kommer øverst i README-en igjen etter 3.4b, i en README-PR som stopper før flettingen (snur 16.10 kl. 21:38); arkitekturdokumentet oppdateres søndag etter 3.4b, med en test som krever at hver modul i `src/` står der, og `meldinger.py` tas bort med testene (story 9.9); de lange funksjonene i `fetch_prices.py` deles opp lørdag 24.10, uten endret oppførsel (story 9.10).

*Endret 2026-10-19 (gruppens svar 18.10 kl. 23:03, spesifikasjonen 3.3f):* bildet av oversikten står ikke lenger under «Til faglærer», men bak en knapp rett under beskrivelsen, sammen med de andre bildene av appen, i en egen mappe for bilder og video.

*Avgjort 2026-10-18 kl. 00:39 (gruppens svar):* etter søndagens arbeid kommer først det briefen v8 lover i v1: historikken (2.7), bryteren for KI-teksten på siden (8.10 og 8.10b), lenken til selskapets egen nettside (10.5) og egne nøkler (10.7). 8.16 og 8.17, 10.6, 2.11 og 2.12 kommer etter, siden briefen ikke nevner dem. Promptene fra 15.–23.09 føres inn denne uka som dagsfiler, merket som satt sammen i etterkant fra samtalene, uten nøkler, kurser eller andre navn enn medlemmene.

*Avgjort 2026-10-18 kl. 11:20 (gruppens svar):* spørsmålet kl. 00:39 bygde på en feil fra rådet. Bryteren for KI-teksten finnes alt på aksjesiden («Vis KI-teksten», FR-601), så briefens av/på-bryter er bygget, og 8.10 og 8.10b er ikke et løfte i briefen. De kommer etter 2.7, 10.5 og 10.7, og før 8.16 og 8.17, 10.6, 2.11 og 2.12. «Min liste» i briefen er story 8.3, som bygges i dag. 8.17 er periodevalget i oversikten, Min liste og børsometeret, og det nevner ikke briefen. En video av demoen, under 2 minutter og 5 MB, tas opp med nettlesertestene neste uke og lenkes fra README-en.

*Avgjort 2026-10-18 kl. 17:40 (gruppens svar):* appen bruker port 8000 i stedet for 5000, fordi AirPlay på Mac bruker 5000, i en egen PR i kveld (story 3.2b); og PR #67 flettes etter at spørsmålene om «Engine running» og «Cannot connect to the Docker daemon» er slått sammen til ett, fordi grunnen er den samme.

*Avgjort 2026-10-18 kl. 20:08 (gruppens svar, under instruksjonen kl. 19:51):* ordlista i `designregler.md` §4 gjelder vår tekst, ikke KI-teksten, til prompten får den. I PR-en for 3.4b ser testen for ordlista bort fra KI-teksten, med grunnen, og tekstene står som de ble (FR-604). Ordlista kommer inn i prompten i versjon 3, sammen med innstrammingen av «fordi», etter uka med logget drift som begynner mandag 19.10. Da lages tekstene i demoen på nytt.

*Avgjort 2026-10-18 kl. 20:39 (gruppens svar):* «Tester» står der den står, og får installasjonen av uv for Windows og Mac og hvor lang tid testene tar, i neste README-PR.

*Avgjort 2026-10-18 kl. 21:42 (gruppens svar):* bildet av oversikten tas høyere, så hele gruppen «Skilte seg ut» i tabellen er med, og PR #70 flettes etter det. Grunnen: i 1280 × 1000 slutter bildet der tabellen begynner, så signalstyrken og fargene per aksje er ikke med.

*Avgjort 2026-10-18 kl. 21:03 (gruppens svar):* hullet i kontrollen fra 3.4b rettes før byggestoppen mandag 19.10 kl. 20:40, så uka med logget drift går med den rettede kontrollen. Kontrollen i FR-603 leser da retningen og styrken også i formene Gemma skriver, som «Dette signalet er Negativt», «av typen Ingen» og «av styrke tre» (spesifikasjonen 10.2d). Prompten står, versjon 2.

*Avgjort 2026-10-18 kl. 21:46, 21:49 og 21:50 (gruppens svar):* 8.16 bygges i kveld etter PR #70 og 10.2d, og 8.17 flyttes ikke. Grafen får alle åtte knappene i `designregler.md` §2, som PRD-en sier (FR-201). «I går» (siste børsdag) og «Velg dag» viser 6 mnd fram til dagen, med dagen merket, endringen den dagen og signalet som er lagret for den.

*Avgjort 2026-10-18 kl. 22:06 (gruppens svar):* Selskap kan sorteres A til Å, og kolonnen tabellen er sortert på, får et lysere felt og en oransje strek under, som på designtavla, i en liten PR etter 8.16 i kveld (spesifikasjonen 8.15b). Grunnen: tavla har sorteringsmerket på Selskap, og i appen skiller bare fargen på vinkelen den sorterte kolonnen fra de andre.

*Avgjort 2026-10-18 kl. 23:03 (gruppens svar):* bildene av appen står bak en knapp rett under beskrivelsen, i en egen mappe for bilder og video, fordi appen endres hele tiden; de endelige bildene og videoen legges inn før innleveringen (spesifikasjonen 3.3f). Det endrer plassen fra svaret 18.10 kl. 00:20 og svar 4 i spesifikasjonen for 3.4 (11.10) om at bildene bare ligger i `docs/bilder/readme/`.

*Lagt til 2026-12-04 (story 9.31, gruppens svar 03.12 kl. 21:57 og 21:59):* svaret er erstattet for README-en: bildene står ikke lenger bak en knapp under beskrivelsen, men på en egen side, `docs/appen/bilder.md`, som README-en lenker til. Mappa `docs/appen/` og regelen om at bildene bare viser demoen, står.

*Avgjort 2026-10-19 kl. 00:00 (gruppens svar):* når en dag er valgt med «Velg dag», viser hele aksjesiden den dagen: kortene øverst, «Hvorfor signalet ble», KI-teksten og grafen, lest fra det som er lagret for dagen, med et merke øverst og en lenke tilbake til siste børsdag (spesifikasjonen 8.16b). Grunnen: etter 8.16 viste toppen siste børsdag og linja over grafen den valgte dagen, to ulike signaler på samme side. Det utvider svaret 18.10 kl. 21:50.

*Avgjort 2026-10-19 kl. 12:06 (gruppens svar):* stilen flyttes til én CSS-fil nå, som første del av 2.7 (spesifikasjonen 2.7a), før 8.3 og historikken, fordi seks regler står likt i `index.html` og `aksje.html`, og kontrollpunktet i 2.7 sier én layout og én CSS-fil. Det erstatter svarene kl. 11:54 og 11:58 samme dag om at rammen skulle telle som felles stil til en egen PR senere i uka. Historikken blir 2.7b.

*Avgjort 2026-10-19 kl. 13:59 (gruppens svar):* grenene som er flettet, slettes på GitHub, og «Automatically delete head branches» slås på, så lista over grener bare viser arbeid som pågår. PR-ene beholder commitene, og en slettet gren kan hentes tilbake fra PR-en.

*Avgjort 2026-10-19 kl. 14:46 (gruppens svar):* README-en anbefaler demoen for faglærer og sensor, som briefen v8 og tilbakemeldingen 06.10 sier, og den lokale modellen merkes som valgfri. Det snur svaret 11.10 kl. 22:32 om å anbefale den ekte versjonen (`spec-3-4-demoversjonen.md`), og med det «den ekte versjonen er fortsatt anbefalt» i svaret 16.10 kl. 21:16 under story 3.3. Rekkefølgen i «Kom i gang» står. Det bygges i spesifikasjonen 3.3g.

*Avgjort 2026-10-19 kl. 14:48 (gruppens svar):* det briefen ikke lover, bygges på egen gren og flettes bare ferdig og grønt; det som ikke er ferdig ved funksjonsstoppen, flettes ikke. Funksjonsstoppen er README-prøven med ZIP-fila, senest én uke før innleveringen. Briefens suksessmål går foran: README-prøven, brukertesten, én ukes drift og en stabil demo.

*Avgjort 2026-10-19 kl. 16:12 (gruppens svar):* egne nøkler til Gemini, Anthropic og OpenAI (10.7) står i briefen v8 under «Data og kilder» og hører til v1. Svaret 18.10 kl. 00:39 står uten rettelse.

*Avgjort 2026-10-19 kl. 15:43 (gruppens svar):* endelig v1 er det briefen v8 lover: kjernen, KI-teksten med bryter, historikken, hovedindeksen, Min liste, lenken til investorsiden og egne nøkler til Gemini, Anthropic og OpenAI (10.7, briefen under «Data og kilder», gruppens svar kl. 16:12), og det som alt er flettet. Det PRD-en ellers har under «Inne i v1», også de femten «Fast i v1» fra 08.10, flyttes til «Ekstra, hvis tiden rekker» og bygges etter regelen kl. 14:48; det som ikke er flettet ved funksjonsstoppen, står som plan for en senere versjon. Grunnen: tilbakemeldingen 06.10 om at omfanget ikke skal vokse, og at planen skal beskrive den appen som leveres. Endringsforslaget er `sprint-change-proposal-2026-10-19.md`.

*Avgjort 2026-10-19 kl. 10:29 (gruppens svar):* 8.3 bygges i dag og flettes etter kveldens henting og måling; stjernen står både i oversikten og i Min liste; demoen starter med fem merket, den ekte med en tom liste.

*Avgjort 2026-10-21 (gruppens svar):* historikken er månedsvisningen fra tavla, med piler så langt kursserien går tilbake. Målingene står på siden for dagen (8.16b), som hver dag lenker til, med en datert linje ved kontrollpunktet om målingene. Avgjørelsen 19.10 kl. 12:06 erstattet svaret kl. 11:54 om stilen; denne linja fører innholdet i historikken, så det ikke hviler på et svar som ikke står i repoet.

*Avgjort 2026-10-21 kl. 18:33 (gruppens svar):* README-prøven på en ren maskin er utsatt til v1 er ferdig bygget, fordi flere deler skal inn (historikken 2.7b, som ble flettet i `d4c2441` kl. 17:58 samme dag, og egne nøkler 10.7), og prøven skal gjelde den appen som leveres. Gruppen har kjørt oppskriften på egen maskin, og den virker. Den siste daterte gjennomgangen på egen maskin som står i repoet, er 16.10 kl. 20:40–21:11, under story 3.3 i `epics.md` (avgjørelsen 16.10 kl. 21:16), i tabellen i §13 i `docs/kvalitetssikring.md` og i `docs/reflection-log.md` 16.10. Den fant fire ting, som ble rettet i `fdaf403`, PR #66, 18.10. Prøven på en ren maskin er fortsatt funksjonsstoppen, senest én uke før innleveringen (svaret 19.10 kl. 14:48), og 3.4 står i review til den er tatt.

*Avgjort 2026-10-21 kl. 18:38 (gruppens svar):* de 20 kallene i døgnet hos EODHD er fordelt slik: 1 til hovedindeksen, 15 til de 15 aksjene, 3 holdt av til egne aksjer (story 2.12, taket på 18) og 1 i reserve, til et nytt forsøk hvis noe feiler eller til noe annet som trenger et kall. Brukes reserven til noe annet, er det ikke kall igjen til et nytt forsøk den kvelden. Til 2.12 er bygget, kan de 3 brukes til nye forsøk, som hentingen gjør i dag (`kall_til_nye_forsoek` i `src/fetch_prices.py`, som gir 4 med 15 aksjer og indeksen: de 3 og reserven). Taket på 18 står i linja kl. 16:47 under story 2.12.

*Avgjort 2026-10-21 kl. 22:47 (gruppens svar):* hjelpen ved «?» åpnes i et fast felt på siden, som blir stående åpent og ikke dekker det den forklarer. Hvordan feltet ser ut på smal skjerm, er ikke avgjort. I dag åpnes hjelpen som et vindu med attributtet `popover` (`src/templates/_hjelp.html`, story 8.0b). Datert linje også ved «Hjelp bak «?»» i `designregler.md` §4.

*Avgjort 2026-10-24 kl. 11:31 (gruppens svar):* på bred skjerm står feltet fast i høyre kant, og siden gir plass, så feltet ikke dekker noe. På smal skjerm åpnes hjelpen rett under «?». En knapp i feltet flytter det til venstre eller høyre, og valget huskes mens man blar. Gruppen spurte kl. 11:21 om høyre side og kl. 11:28 om å kunne flytte feltet. Bygges i 8.0f.

*Avgjort 2026-10-24 kl. 11:34 (gruppen uten preferanse, rådets forslag):* det er ett felt, et nytt «?» bytter innholdet, og feltet står åpent til «Lukk» eller Esc. Svarene står i repoet bare i instruksjonen 26.10 kl. 17:51 i `docs/ai-prompts/2026-10-26.md`.

*Avgjort 2026-10-21 kl. 22:51 (gruppens svar):* rekkefølgen er 10.7 (egne nøkler), så README-rettingen etter gjennomgangen av demoen 21.10, så 2.12. README-rettingen står ikke som egen story i repoet ennå.

*Avgjort 2026-10-21 kl. 22:57 (gruppens svar):* KI-teksten får mer å bygge på i en ny promptversjon etter uka med logget drift, som går med prompten versjon 2 (`PROMPTVERSJON` i `src/ki_prompt.py`, flettet 16.10 i `cafe067`, PR #55, og i drift fra 19.10): hvor lenge signalet har vært slik, tallene som alt står på siden, og retningen på hovedindeksen. Fortsatt ingen råd (NFR-06), og hvert tall i teksten kontrolleres mot grunnlaget. Børsometeret (8.6) kommer med når det er bygget. Det endrer grunnlaget fra 04.10 fra den nye versjonen, med en datert linje under «Avgjort 2026-10-04» i `prd.md`. Åpent punkt: avgjørelsen 04.10 om ikke å spørre EODHD bygde på at modellen bare får våre egne resultater, og ingen prosenter, forholdstall, kurser eller volumer («Betingelse 4 og KI-tjenestene (2026-10-04)» i `docs/kilder-og-rettigheter.md`). Om tallene som står på siden, kan sendes til Gemini, Anthropic eller OpenAI med egen nøkkel uten å spørre, er ikke avgjort.

*Avgjort 2026-10-21 kl. 23:09 (gruppens svar):* historikken i demoen («Signalet dag for dag», 2.7b) viser det samme bildet som den ekte: signal bare fra en startdag noen uker før siste demodag, og «ikke vurdert» før. Det må passe med de 10 fargekombinasjonene på siste demodag (avgjørelsen 16.10 kl. 21:49, 3.4) og KI-tekstene i demoen (3.4b).

*Avgjort 2026-10-21 kl. 23:33 (gruppens svar):* når basen er tom, henter første henting siste fullførte børsdag også på dagtid en hverdag, så en ny bruker ser kursene og signalet med en gang. Dagens rad skrives aldri før `TIDSGRENSE` (kl. 22:00 i `src/fetch_prices.py`), kallene er da brukt for dagen, og en base som ikke er tom, hentes som før. Bygges med README-rettingen, før 2.12 (rekkefølgen kl. 22:51). Det endrer tidskontrollen i 2.3, som i dag ikke henter noe på en børsdag før `TIDSGRENSE` uten `--uten-tidskontroll`, og må passe med FR-402 (kontroll mot forventet børsdag) og AD-7 (ingen slette- eller endremetode).

*Presisert 2026-10-22 kl. 18:36 (spesifikasjonen 2.3c):* «kallene er da brukt for dagen» i linja 2026-10-21 kl. 23:33 stemmer ikke helt med koden. Første henting på dagtid bruker 16 av dagens 20 kall. Kveldens henting samme dag trenger 16 til, og `vurder_kvote` i `src/fetch_prices.py` tar de 12 som mangler, fra bonuskvoten hvis kontoen har en, som for enhver kveld der dagens kall ikke holder (NFR-01, beslutningen 08.10 kl. 08:06). Har kontoen ingen bonuskvote, bruker kveldens henting 0 kall, og dagens kurser kommer neste kveld. README-en, `docs/hjelp.md` og utskriften sier det slik.

*Rettet 2026-10-22 kl. 18:51 (gjennomgangen av 2.3c, BH1, ECH2, VG1–VG3):* presiseringen over sier at dagens kurser kommer neste kveld, og at README-en sier det slik. Uten minst 12 i bonuskvoten får den dagen aldri signal: neste kveld hentes neste børsdag, og en vurdering kan bare skrives for inneværende børsdag (AD-7). Første henting bruker heller aldri bonuskvoten selv; mangler den kall, gir den 0 kall. README-en, `docs/hjelp.md` og utskriften sier det slik fra rettingen.

*Avgjort 2026-10-21 kl. 23:51 (gruppens svar):* «Bare egne resultater». I den nye promptversjonen får modellen bare våre egne resultater. I tillegg til det den får i dag, fortegnet for de tre sjekkene, styrken og retningen (`ki_grunnlag` i `src/ki_grunnlag.py`), er det hvor lenge signalet har vært slik, retningen på hovedindeksen og børsometeret (8.6) når det er bygget. Modellen får ingen kurser, volumer, prosenter eller forholdstall, heller ikke tallene som står på siden. Teksten kan vise til tallene på siden uten å gjenta dem, og hvert tall i teksten kontrolleres fortsatt mot grunnlaget. Delen av linja 2026-10-21 kl. 22:57 om «tallene som alt står på siden» gjelder ikke lenger, og det åpne punktet i den er lukket. Grunnlaget holder seg innenfor avgjørelsen 04.10 (fortegn, styrke, retning og antall), som står, og EODHD spørres ikke. Fra den nye versjonen får grunnlaget for én aksje et antall (dagene), ulikt linja 15.10 (svar 10 kl. 15:53), der grunnlaget for én aksje er uten antall.

*Avgjort 2026-10-22 kl. 00:09 (gruppens svar):* rekkefølgen er 10.7 (egne nøkler), README-rettingen, 8.6 (børsometeret), så 2.12. Det endrer rekkefølgen 2026-10-21 kl. 22:51, der 2.12 kom rett etter README-rettingen. 8.6 er fortsatt «Ekstra, hvis tiden rekker» (svaret 19.10 kl. 15:43) og flettes bare ferdig og grønt (svaret 19.10 kl. 14:48). Flettes den før den nye promptversjonen, kan børsometeret komme med i grunnlaget fra den (avgjørelsene 2026-10-21 kl. 22:57 og 23:51). Story 8.6 sier at den avhenger av 8.17 for periodene; hvordan 8.6 bygges før 8.17, avgjøres i spesifikasjonen. Gruppen meldte kl. 00:07 at børsometeret mangler i appen (U70 i `docs/ux-logg.md`).

*Avgjort 2026-10-22 kl. 14:38 (gruppens svar):* to svar etter 10.7. a) Modellene til Anthropic og OpenAI er Claude Haiku 5.5 (`claude-haiku-5-5`) og GPT-6 Luna (`gpt-6-luna`), som spesifikasjonen 10.7 valgte. Det åpne punktet er lukket. b) Mangler nøkkelen, skrives ingen rader, som når Ollama ikke kjører: hentingen sier hvilken variabel som mangler, og man kan legge den inn og hente igjen samme kveld. En feil hos tjenesten etter kallet gir fortsatt en rad med grunnen. Det endrer kontrollpunktet i story 10.7 om at en nøkkel som mangler, gir en rad. Det bygges i spesifikasjonen 10.7b.

*Avgjort 2026-10-22 kl. 17:42 (gruppens svar):* de to svarene om `cd` i steg 4 under «Står du fast?», «is not recognized as the name of a cmdlet» og «Cannot find path … because it does not exist», blir ett spørsmål med begge meldingene ordrett, så «Står du fast?» har fem spørsmål, som avgjort 16.10 kl. 21:53–21:58. Det erstatter grensen på 6 fra 3.3i (`a98146b`). Det bygges i spesifikasjonen 3.3j. Gruppen prøvde også steg 3 fra 3.3i samme minutt: PowerShell åpnet fra adressefeltet i Filutforsker i den innerste mappa, og `dir` viste `README.md` og `compose.yaml` (§13 i `docs/kvalitetssikring.md`).

*Avgjort 2026-10-22 kl. 19:30 (gruppens svar):* unntaket fra AD-7 i 2.3c er godkjent. Første henting på dagtid i en tom base skriver vurderingene og KI-radene for børsdagen rett før inneværende, bare når basen ikke har rader for en annen dato, og hver rad skrives én gang og regnes aldri på nytt. Uten unntaket ville en ny bruker ikke sett signalet med en gang, som avgjørelsen 2026-10-21 kl. 23:33 sier.

*Avgjort 2026-10-22 kl. 23:14 (gruppens svar):* i 2.12 velger brukeren aksjer bare fra lista over aksjene på Oslo Børs (`malinger.md` §40). Hentekommandoen henter lista med 1 kall, sjelden og med reservekallet, og lagrer den i basen, og siden viser bare tickere som står i lista. Webserveren henter aldri (AD-10). Da kan en ticker som ikke finnes, aldri koste et kall, som den gjorde i §40. Kontrollpunktet om en ticker som ikke gir rader ved hentingen, står som vern.

*Avgjort 2026-10-22 kl. 23:19 (gruppens svar):* børsometeret blir som tavla, én rute per aksje ordnet etter bransje, med farge for endringen, størrelse for volumet mot vanlig og ramme for signalet, og snittet per bransje i overskriften, som storyen krever. Først for siste børsdag og «Velg dag»; periodene kommer med 8.17.

*Avgjort 2026-10-23 kl. 11:56 (gruppens svar):* a) kallene som er igjen etter hentingen i kveld, går til de fire første «Common Stock» i lista fra §40 i `malinger.md`, i rekkefølgen der, som ikke står i rangeringen i §36 (§41). §41 finnes ikke ennå i `malinger.md` (slått opp kl. 14:44); den skrives med målingen. b) Etter 3.4d kommer opplegget for brukertesten 8.1, så 8.17. c) README-prøven på en ren maskin tas neste uke.

*Avgjort 2026-10-23 kl. 15:53 (gruppens svar):* små funn fra en gjennomgang rettes med en gang, ikke senere, og først de to åpne punktene i spesifikasjonen 3.4d.

*Avgjort 2026-10-23 kl. 16:16 (gruppens svar):* appen skal kunne startes med dobbeltklikk uten Docker, med «Start demoen» og «Start den ekte versjonen». Mangler uv, spør skriptet før det installeres i brukermappa. Den ekte versjonen spør etter nøkkelen fra EODHD første gang. CI prøver skriptet på Windows og Mac, og Docker står igjen som et valg. Gruppen spurte kl. 16:07 om en fil man laster ned og installerer som et program.

*Avgjort 2026-10-23 kl. 16:37 (gruppens svar):* tre veier prøves, hver på sin gren: dobbeltklikk med uv (3.5a), dobbeltklikk med Docker (3.5b) og et installasjonsprogram for Windows (3.5c), ikke for Mac. Gruppen velger hovedveien i «Kom i gang» før README-prøven, med Docker som reserve.

*Lagt til 2026-11-07 (svaret 06.11 kl. 22:05 under story 10.9):* rekkefølgen er story 10.9, KI-teksten forklarer det siden viser, så UX-rettingene fra gruppens gjennomgang 06.11 (U75–U102 i `docs/ux-logg.md`). Rådet anbefalte UX-rettingene først.

*Lagt til 2026-11-07 (svaret kl. 10:33 under story 8.20):* rekkefølgen er 10.9, 8.20c, 8.20a, 3.4h og 8.20b, fordi README-prøven er et suksessmål i briefen. Det endrer rekkefølgen i linja over, der UX-rettingene kom samlet etter 10.9.

*Avgjort 2026-11-07 kl. 17:36 (gruppens svar):* 8.20b bygges før 3.4h, så den blir ferdig før kl. 21:00, og 3.4h bygges i natt; brukertesten trenger 8.20a og 8.20b, ikke investorsidene. Det endrer rekkefølgen i svaret kl. 10:33 (spørsmål 21). Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 18:04 i `docs/ai-prompts/2026-11-07.md`.

*Avgjort 2026-11-07 kl. 22:48 (gruppens svar):* videoen av demoen beholdes og lages til slutt, rett før README-prøven. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-07 kl. 22:49 (gruppens svar):* målet er at alt er ferdig innen 15.11. Rådet var enig, hvis maskinen står på hver kveld mandag til fredag, minst én tar testen og funnene er små. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-07 kl. 22:51 (gruppens svar):* brukertesten, story 8.1 og 10.4, tas tirsdag 10.11 eller onsdag 11.11, eller begge dagene, med den ekte versjonen og dataene fra kvelden før. Opplegget står i `spec-8-1-brukertesten.md` og skjemaet i `docs/brukertest.md`. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-07 kl. 23:26 (gruppens svar):* README-en beholder hva appen er, de fem stegene for dobbeltklikket og én linje om den ekte versjonen. Docker, uv, Linux, «Står du fast?» og «Mer for den som vil» flyttes uendret til `docs/installasjon.md`, og testene følger med. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 11:24 (gruppens svar):* forslagene i spørsmål 1–3 i spesifikasjonen 3.5i (`spec-3-5i-installasjonen-i-egen-fil.md`) er godtatt, og rådet anbefalte alle tre. Overskriften «Enklest: dobbeltklikk (anbefalt)» med ankeret står over de fem stegene i README-en, og setningen om demoen flyttes først i `docs/installasjon.md`. Setningen «Velg versjon», som flyttes, sier «øverst i README-en». `docs/installasjon.md` er levende som README-en og `docs/hjelp.md`, med en ny linje om det i regel 19 i `CLAUDE.md`. Svaret er ført etter instruksjonen kl. 11:27 i `docs/ai-prompts/2026-11-08.md`.

*Lagt til 2026-12-02 (story 9.29, gruppens svar kl. 01:19, rådet anbefalte det):* svaret 08.11 kl. 11:24 erstattes bare for de to kommandoene for demoen, `docker compose up --build demo` og `docker compose --profile demo down`: de står også i underpunktet «Med Docker» under «Prøv appen» i «Til faglærer» i README-en, som et unntak. Resten står: stegene, pilene og de andre kommandoene står bare i installasjonen. At Docker ble flyttet dit, står i svaret 07.11 kl. 23:26 over; det er lest i `epics.md`, og gruppens svar nevner bare svaret 08.11.

*Avgjort 2026-11-08 kl. 11:41 og 11:43 (gruppens svar):* story 2.11 og 2.12 bygges i dag, så appen kan følge så mange aksjer som mulig. Rådet foreslo å vente til etter innleveringen. Kl. 11:43: brukeren velger blant alle aksjene på Oslo Børs og følger opptil 18, som rådet anbefalte, og storyene flettes i kveld etter kl. 23:50. Rådet foreslo fredag. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 11:51 (gruppens svar):* brukertesten, story 8.1 og 10.4, tas tirsdag 10.11, ikke onsdag, som svaret kl. 11:47 sa. Det endrer svaret 07.11 kl. 22:51, som ga tirsdag 10.11 eller onsdag 11.11, eller begge dagene. Svaret kl. 11:47 står ikke ellers i repoet. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 11:57 (gruppens svar):* å bytte aksjer (2.12) tas i bruk fra mandag 09.11. Rådet foreslo etter tellingen for 10.4. Brukeren velger bransjen, «Ollama i dag», og prøvekjøringer på `data/db/ose.db` skjer med `mode=ro`. Rådet anbefalte alle tre. Regel 22 i `CLAUDE.md`, som sier at kjøringer på en gren aldri rører `data/db/ose.db`, er ikke endret med svaret. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 12:18–12:24 (gruppens svar):* fristen for innleveringen er ukjent. Målet er at alt er ferdig 14.–15.11, med testene og kveldene mandag til fredag og refleksjonsrapporten til slutt. Alle bygges i dag og flettes etter kl. 23:50, når de er ferdige og grønne. Det presiserer svaret 07.11 kl. 22:49 om at alt er ferdig innen 15.11. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 12:25 (gruppens svar):* story 10.8 og KI for børsmeldinger blir liggende, av etiske grunner og etter reglene. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 12:32 (gruppens svar):* Claude Code bygger etter forslagene i spesifikasjonene, og gruppen går gjennom dem før flettingen. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 12:39 (gruppens svar):* egne aksjer bygges som i designforslaget, og Innstillinger har bare hjelpen og KI-teksten. Rådet anbefalte det. Rådets utdrag fra designtavla står i `designutdrag-2026-11-08.md`. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 12:46 (gruppens svar):* story 8.11 bygges i dag, etter de seks andre. Rådet foreslo mandag til onsdag. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 21:35 (gruppens svar):* alle forslagene i spesifikasjonene for 10.6, 2.11 og 2.12 er godtatt, også navnet «Børsdagen kort fortalt» i 10.6 og spørsmål 6 og 7 i 2.11. 10.6, 2.11 og 2.12 flettes i kveld, og 8.10, 8.10b, 8.8 og 8.11 mandag. Rådet anbefalte alt. Svaret er ført etter instruksjonen kl. 21:47 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 22:14 (gruppens svar):* avgjørelser som står i én persons navn i dokumentene, var gruppens, og svaret ble gitt i økta for gruppen. Det en person gjorde selv, som å sende en e-post, står. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-08 kl. 23:12 (gruppens svar):* alt gjøres i natt: svarene, 8.11 og 8.8, navnet i dokumentene, brukertesten, 8.10 og 8.10b uten fletting, og 8.11b. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:23 (gruppens svar):* forslagene i spørsmål 1–10 i spesifikasjonen 8.11b (`spec-8-11b-de-15-i-bransjelistene.md`) er godtatt, og spørsmål 9 blir et punkt i `issues.md` til senere. Webserveren migrerer basen når den startes, og skriver også ønskene (2.12) og innstillingene (8.10), med en Lagt til-linje under regel 22 i `CLAUDE.md`. Rådet anbefalte at `--les-boerslista` migrerer først tirsdag. 2.12, 8.10 og 8.10b squash-flettes samlet fra PR #126 kl. 23:50, og PR #124 og #125 lukkes som tatt med. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 10:28 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:30 og 10:43 (gruppens svar):* 2.4, 2.6 med 8.14, 8.7 og 8.9 bygges 09.11 og flettes onsdag 11.11 etter brukertesten, 8.9 så den ikke påvirker det testen måler. 3.5b og 3.5c ble valgt bort 24.10, og 8.18 er utenfor v1. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:47 og 10:53 (gruppens svar):* de fire små tingene fra `issues.md` tas 09.11, og loggene ryddes etter flettingen. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:55 (gruppens svar):* alt tas i ett ekstra vindu, så tidlig som mulig. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 11:24 (gruppens svar):* de tre små PR-ene (9.9, 8.11c og 9.10) bygges først i ekstravinduet og flettes i natt. Rådet anbefalte å flette dem tirsdag morgen, men gruppen valgte natten. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`, i tillegget kl. 11:28.

*Ønske 2026-11-09 kl. 11:30 (gruppens ønske):* ingenting skal stoppe opp, i natt eller ellers, fordi CI står fast. Starter ingen kjøring innen 10 minutter, lukkes og åpnes PR-en igjen, og en jobb som stopper uten at et steg feilet, kjøres på nytt én gang. Ønsket er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`, i tillegg 2 kl. 12:00.

*Avgjort 2026-11-09 kl. 15:41 (gruppens svar):* hele settet kjøres i deler, og ingenting skal stoppe opp fordi minnet er lavt. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`, i tillegg 3 kl. 15:43, og etter nattflettingen (kl. 12:00).

### Epic 1: Dataene overlever en omstart, og historikken lagres slik at den kan leses tilbake (punkt 20)

Brukeren kan slå av maskinen og finne oversikten igjen — og spørsmålet «hva sa
løsningen om EQNR for to uker siden?» får et svar. *Rettet 2026-09-24:* i v1
er historikken lagret, men ikke besvarbar. Hvordan spørsmålet skal kunne
stilles, er åpent punkt 20 i `prd.md`. *Avgjort 2026-09-27:* historikken vises i aksjedetaljen, story 2.7 i Epic 2, fordi den trenger at webserveren leser basen (2.2) og at vurderingen skrives (2.5).

**FR-er:** FR-406, FR-408, FR-409 · **NFR-07** · **AD-er:** 3, 4, 5, 6, 7, 16, 17, 18, 19

`AD-19` binder rekkefølgen inne i epicen: `Kursrad` innføres i **samme endring**
som SQLite-adapteren. *Rettet 2026-09-24:* slik ble det ikke. `Kursrad` og porten
kom i 1.2 (`a796214`), SQLite-adapteren i 1.3 (`f4fada0`) og lesegrensen i 1.4a,
som i AD-19-rettelsen og spinens «Slik det ble». Konsumentene — `markedsoversikt`, `aksjedetalj`, `graf`,
`signalberegning` — oppdateres her, med full testkjøring mellom hvert steg. Det
er også her `kursdata.py` sitt I/O-brudd lukkes og `app.py` slutter å lese
snapshot utenom porten.

### Epic 2: Ferske data uten at kvoten sprenges

Brukeren kan hente nye kurser bevisst, og kan ikke ved uhell brenne dagskvoten.

**FR-er:** FR-401, FR-402, FR-403, FR-407 · **NFR-01, NFR-02** · **AD-er:** 2, 10, 17, 20 · *utvidet 2026-09-28 med 2.1b og 2.5:* 4, 5, 6, 7, 11, 16, 21 · *utvidet 2026-10-01 med 2.8, 2.9 og 2.9b:* FR-104, FR-105, FR-410, AD-15 · *utvidet 2026-10-07 med 2.10:* del av FR-203 · *utvidet 2026-10-08 med 2.11–2.14, endringsforslaget 08.10:* FR-412, FR-413, FR-414, tillegget til FR-409, tillegget til NFR-01, `AD-3`, `AD-13`, `AD-21` (endret)

De to kjente `AD-20`-feilene rettes her: `fetch_prices.main` som blander lokal
dato og UTC, og `meldinger._minutt` som kutter på tegn 16. FR-407 ligger her
fordi deteksjonen — avviket mellom `close`- og `adjusted_close`-endringen —
skjer på serien under henting, og den veien gjør kravet uavhengig av NewsWeb.

### Epic 3: Løsningen kan kjøres av andre enn oss

Sensor kan bygge og kjøre den, uten vår nøkkel og uten våre data.

**FR-er:** FR-401 (tom-tilstanden, story 3.3) · **AD-er:** 9, 10, 11, 12 · Dekker punkt 18, lukket 22.09 *(rettet 2026-09-26: her sto «Dekker åpent punkt 18»)* · *utvidet 2026-10-03 med 3.4:* FR-411, NFR-08, AD-7, AD-21

### Epic 4: KI kan tas i bruk uten å bryte godkjenningen

Låser opp KI-laget, og gjør at det kan være i drift over tid i stedet for å
bygges til slutt.

**FR-er:** FR-604, FR-605

Epicen deler seg i tre, med hver sin avhengighet:

| Del | Innhold | Avhengig av |
|---|---|---|
| **4.1** | Velg modelltjeneste, dokumentér betingelse 4 | **Ingenting.** Papirarbeid, fra dag én |
| **4.2** | `KILogg` som `Protocol` + minneimplementasjon + tester | **Ingenting.** Porten vet ikke om lagringsformen |
| **4.3** | SQLite-adapter for `KILogg` | **Epic 1** |

Story 4.1 krever tre svar per kandidat: brukes innsendte data til trening, kan
det slås av, og står det i **vilkårene** eller bare i markedsføringen.
**Betingelse 4 må være ført før artikkeltekst sendes inn i en modell** — en
story som sender inn tekst er *blokkert av* 4.1, ikke anbefalt etter den.

### Epic 5: KI-laget i drift 🔒

*Ute av v1 fra 2026-09-28 (plan B, punkt 1 i `prd.md` §8).* Storyene står som plan for en senere versjon.

**FR-er:** FR-602A, FR-603A, FR-604A, FR-606A, del av FR-203 · **NFR-04**

*Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.8), godkjent av Marian kl. 12:46:* her sto «FR-601, FR-602, FR-603, FR-606». Etter omskrivingen 05.10 gjelder FR-601–FR-603 KI-teksten i plan B (Epic 10), og FR-606 brukes ikke i v1. Det tabellen under sier om at «alle seks FR-6xx er om meldinger», gjelder A-variantene i `prd.md` §4.6A.

| Felt | |
|---|---|
| **Blokkert av** | Åpent punkt 5b (betingelse 4) **og åpent punkt 1 (Euronext)** |
| **Eier** | Gruppen |
| **Avgjøres** | Punkt 5b av Epic 4.1, som er ublokkert. Punkt 1 av Euronext — 28.09 er vår egen frist |
| **Ved nei fra Euronext** | **Epicen strykes i sin helhet.** Alle seks FR-6xx er om meldinger — FR-602 «meldingene i samlekategorien», FR-604 «for hver melding», FR-606 «melding i samlekategorien». Uten Epic 6 finnes ikke datagrunnlaget. **Da bortfaller også NFR-04**, og suksessmålet «KI-bidrag i drift» kan ikke nås, fordi PRD-en måler det i hvilke *meldinger* laget forklarte. Det som overlever er relevanseksperimentet, som henter fra EODHDs nyhets-API og ikke fra NewsWeb — KI kan da demonstreres, men ikke vises i drift *Endret 2026-09-23:* med plan B (**Epic 5B**) er KI i drift likevel mulig, men som en forklaring av signalet, ikke av meldinger. Det som strykes, er KI-laget over meldinger. Plan A og B utelukker ikke hverandre: kommer et ja senere, bygges plan A oppå 5B. *Rettet 2026-09-24:* NFR-04 bortfaller ikke heller, fordi Epic 5B begrenses av det. |

### Epic 10: KI forklarer signalet (plan B) 🔀

*Het Epic 5B til 28.09.* *Utløst 2026-09-28:* Euronext ga ikke tillatelse innen fristen, og epicen bygges i v1. Nummeret ble endret fordi BMAD-skriptet bare leser epics med hele tall.

KI legger en forklaring i naturlig språk oppå den regelbaserte forklaringen i
FR-706, for én aksje om gangen, i aksjedetaljen. Bare utledede verdier fra
kursdata, ikke innhold fra tredjeparter.

**Bidraget er forståelighet, ikke informasjon.** Med bare kursdata kan KI ikke
vite noe reglene ikke vet. Den kan si det slik at en person forstår det første
gang hun leser det. Det er et mindre bidrag enn forklaringen av meldinger ville
vært, og det skal stå slik.

| Felt | |
|---|---|
| **Utløses av** | Nei eller taushet fra Euronext 28.09 (åpent punkt 1 og 19) |
| **Avhenger av** | Epic 4.1 (betingelse 4 dokumentert), `KILogg` (4.2/4.3), 1.4a (`Kursleser`), og at oppfølgingspunktet om EODHD og plan B er avgjort (`docs/kilder-og-rettigheter.md`) |
| **Krav** | FR-601..606 skrives ikke om før 28.09. Blir plan B utløst, skrives de om da, med «forståelighet, ikke informasjon» i kravteksten |
| **Forhold til plan A** | Ikke enten–eller. Kommer et ja senere, bygges plan A oppå 5B, ikke i stedet for |

*Lagt til 2026-10-05:* 4.1 er ført, og oppfølgingspunktet om EODHD og plan B er
avgjort 04.10 (vi spør ikke). FR-601 til FR-607 er skrevet om etter valget av
tjeneste, og FR-608 er ny. Epicen har fått 10.7 (egen nøkkel) og 10.8 (ChatGPT,
kandidat til v1.1).

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.8, svar 17), godkjent av Marian kl. 12:46:* **FR-er:** FR-601, FR-602, FR-603, FR-607, FR-608. 10.2 oppfyller FR-603, 10.3 oppfyller FR-601 og FR-602, 10.6 oppfyller FR-607, og 10.7 og 10.8 oppfyller FR-608.

### Epic 6: Børsmeldinger i oversikten 🔒

*Ute av v1 fra 2026-09-28 (plan B, punkt 1 i `prd.md` §8).* Storyene står som plan for en senere versjon.

**FR-er:** FR-404, FR-405, FR-501, FR-502, FR-503, del av FR-203

| Felt | |
|---|---|
| **Blokkert av** | Åpent punkt 1 — Euronext forbyr automatisert henting uten tillatelse på forhånd |
| **Eier** | Gruppen |
| **Avgjøres** | Forespørsel sendt 21.09, ubesvart. **28.09** er vår egen frist for å ta stilling uten svar |
| **Ved nei** | Strykes i sin helhet — **og tar Epic 5 med seg ned.** Det er ikke en fri strykning: den koster hele KI-laget, NFR-04, to av tre deler av FR-203, og suksessmålet «KI-bidrag i drift». Logikken i `meldinger.py` er bygget og testet fra før, og blir liggende som kode uten datakilde *Endret 2026-09-23:* det tar KI-laget **over meldinger** med seg ned, ikke hele KI-laget. Epic 5B står igjen. *Rettet 2026-09-24:* NFR-04 blir også stående, fordi Epic 5B begrenses av det. |

### Epic 7: Kommende finansielle hendelser 🔒

*Ute av v1 fra 2026-09-28 (plan B, punkt 1 i `prd.md` §8).* Storyene står som plan for en senere versjon.

**FR-er:** FR-301, FR-302, FR-303, del av FR-203

| Felt | |
|---|---|
| **Blokkert av** | Åpent punkt 1 (Euronext) og 12 (horisont og hendelsestyper) *(rettet 2026-09-27: her sto også «3 (kilde for handelskalenderen)». Punkt 3 gjelder hvilke dager børsen er åpen, ikke finanskalenderen, og er lukket 27.09)* |
| **Eier** | Gruppen |
| **Avgjøres** | Samme frist som Epic 6 |
| **Ved nei** | Strykes. Tar ingenting med seg ned — ingen annen epic leser kalenderen. Krever dessuten en manuelt vedlikeholdt oppslagstabell, siden kalenderen verken oppgir ticker eller ISIN |

### Epic 8: Tydelig for den som ikke har bygget den

En person utenfor gruppen forstår begge skjermbildene uten hjelp, og designet er
vurdert, ikke bare arvet fra kravene.

**FR-er:** ingen nye. Prøver FR-101–103, FR-201–204 og FR-706 fra utsiden ·
**NFR-05, NFR-06** · Oppfyller suksessmålet «Brukerutfall» (PRD §7)
*Lagt til 2026-10-07, Marians beslutning kl. 23:11:* story 8.5 oppfyller endringen i NOK i FR-101 og del av FR-203 (høy og lav i aksjedetaljen).
*Lagt til 2026-10-08, endringsforslaget 08.10, godkjent av Marian kl. 08:04:* story 8.6–8.18 oppfyller FR-106, FR-107, FR-108, FR-109, FR-110, FR-206, FR-207 og tilleggene til FR-101, FR-102, FR-201, FR-202 og FR-407, og ferdige lister i FR-412. «FR-er: ingen nye» over gjelder ikke lenger. Epic 8 er den største epicen, med 21 storyer.

Egen epic og ikke en del av Epic 3: Epic 3 har ett utfall — at løsningen kan
bygges og kjøres av andre — og brukertesten skal ikke vente på Dockerfilen.

### Epic 9: Dokumentasjon av prosessen

Sensor kan se hvordan KI ble brukt og hvordan koden er kvalitetssikret, uten å
lese git-loggen. Emnesiden legger dette under prosjektkoden (70 %): «Dokumentasjon
må vise hvordan KI ble brukt, og hvordan studentene har kvalitetssikret koden».

**FR-er:** ingen · Avhengigheter: 9.1 etter Epic 1; 9.2 og 9.3 ingen; 9.4 uke 39–40

---

# Stories

72 stories. Hver bærer hvilket krav den oppfyller, hvilke `AD`-er som begrenser
den, hva kontrollen faktisk ser etter, og om den kan gjøres ferdig i én økt.
*Rettet 2026-09-26:* her sto 42. Tallet er telt fra overskriftene «### Story».
*Rettet 2026-09-27:* her sto 46. Story 9.0 kom til 27.09.
*Rettet 2026-09-29:* her sto 47. Siden 27.09 har 1.8, 1.9, 2.1b, 2.1c, 2.7, 8.0,
9.5 og 10.5 kommet til. 10.1–10.4 er 5B.1–5B.4 med nytt navn, ikke nye.
*Rettet 2026-10-05:* her sto «55 stories». Siden 29.09 har 2.2b, 2.3b, 2.8, 2.9,
2.9b, 3.4, 3.4b, 8.0b, 8.0c, 8.3, 8.4, 10.6, 10.7 og 10.8 kommet til, og ingen er fjernet.
*Rettet 2026-10-06:* her sto «69 stories». Story 9.6 kom til 06.10.
*Rettet 2026-10-07:* her sto «70 stories». Story 2.10 og 8.5 kom til 07.10.
*Rettet 2026-10-08:* her sto «72 stories». Story 2.11–2.14 og 8.6–8.18 kom til
08.10 med endringsforslaget (`sprint-change-proposal-2026-10-08.md`), og det er
89. Forslaget sa først 87, før rad 12 ga 2.14 og 8.18.

**«Ville feilet hvis» er kontrollen.** Resten er beskrivelse. En story uten den
linjen er ikke ferdig spesifisert.

---

## Epic 1: Dataene overlever en omstart

*Lukket 2026-09-28:* alle storyene, 1.1–1.9 med 1.4a–1.4c og 1.5b, er flettet. Funnene fra kodegjennomgangen av Epic 1 (`kodegjennomgang-epic-1.md`) er rettet i 1.8 og 1.9 eller lagt til 2.1, 2.5 og 4.0. Verken appen eller hentingen bruker basen ennå. Det avgjøres når Epic 2 planlegges (innledningen til Epic 2).

Rekkefølgen inne i epicen er bundet av `AD-19`.

### Story 1.1: Migrasjonsløperen og `skjema_versjon`

Som **utvikler på laget**, vil jeg ha én vei å endre skjemaet på, så vi to ikke
bygger hver vår `ALTER TABLE` og basen slutter å være den samme hos begge.

**Oppfyller:** — *(infrastruktur for FR-406, FR-408)* · **Begrenses av:** `AD-16`, `AD-4`

**Kontroll — hva testen ser etter:**
- En tom base kjøres opp til nyeste versjon, og `skjema_versjon` viser riktig tall
- Samme migrasjon kjørt to ganger endrer ingenting andre gang
- **En migrasjon som feiler midtveis etterlater `skjema_versjon` uendret.** Testen skriver en migrasjon som med vilje feiler etter første setning, kjører den, og leser versjonsraden: den skal stå på tallet fra før. Skjemaet skal heller ikke være halvveis endret
- Løperen kan kalles **to ganger fra samme prosess** uten å endre oppførsel
- **Ville feilet hvis:** løperen brukte `executescript()`. Den gjør en implisitt `COMMIT` før den kjører noe, så den nærliggende måten å kjøre en `.sql`-fil på er **ikke** atomisk sammen med oppdateringen av `skjema_versjon`. Feilen er stille: skjemaet er halvveis endret mens versjonsraden sier at ingenting skjedde, og neste kjøring prøver den samme migrasjonen på nytt mot en base som alt er delvis migrert

**To ting storyen ikke skal avgjøre:**

| Åpent | Hvorfor 1.1 ikke lukker det | Hva som lukker det |
|---|---|---|
| **Hvem kjører migrasjonene, og når** | Storyen bygger løperen, ikke kalleren. `AD-16` sier at migrasjonene finnes, ikke hvem som anvender dem | **Story 3.1**, når Dockerfilen skrives. Merk at suksessmålet «Drift» krever at én kommando gjør hele hentingen — en egen `migrer`-kommando ville brutt det |
| **Skjemaendring på et uerstattelig lager** | 1.1 rører ikke `vurdering`. SQLite krever `DROP TABLE` for de fleste formendringer, og `AD-7` forbyr sletting gjennom porten uten å si om en migrasjon er unntatt | **Første migrasjon som rører `vurdering`** — tidligst etter story 1.6. Beslutningen tas da, ikke nå |

**Derfor skal løperen kunne kalles fra både hentekommandoen og webserverens
oppstart, uten å endres.** Den tar en tilkobling og en katalog med migrasjoner,
og gjør resten. Hvem som kaller den, er et valg Dockerfilen tar — ikke et valg
denne storyen tar ved å gjøre det ene enklere enn det andre.

**Og løperen skal ikke inneholde noe som foregriper det andre spørsmålet:** ingen
`DROP TABLE`-hjelpefunksjon, ingen «rebuild table»-mekanikk, ingen unntaksvei
for lagre `AD-7` verner. Trengs det, er det en beslutning som skal tas synlig.

**Én økt:** ja.

### Story 1.2: `Kursrad` og `Kurslager`-porten

Som **utvikler**, vil jeg at kursrader har navngitte norske felt, så en
feilstavet nøkkel blir en feil i stedet for `None`.

**Oppfyller:** — *(grunnlag for FR-406)* · **Begrenses av:** `AD-19`, `AD-3`, `AD-1`

**Kontroll — hva testen ser etter:**
- `Kursrad` har `dato`, `slutt`, `justert_slutt`, `volum` og avviser å bli konstruert uten dem
- `Kurslager`-protokollen har `erstatt_serie`, `serie` og `sist_hentet`, og **ingen** `legg_til_rad`
- En minneimplementasjon oppfyller protokollen og brukes av testene
- **Ville feilet hvis:** porten returnerte `list[dict]` med EODHDs engelske nøkler — da kunne en ny kilde bare passe inn ved å etterligne EODHDs feltnavn, og porten ville ikke lenger vært en port

*Endret 2026-09-23, før bygging:*
- **`sist_hentet(symbol) -> datetime | None`, i UTC (AD-20),** legges i porten nå og ikke i 1.4. Den settes av `erstatt_serie(symbol, rader, hentet)` i samme kall som serien byttes ut, så serie og tidsstempel kommer fra samme øyeblikk. Tidsstempelet er per symbol og ikke globalt, fordi AD-15 lar ett symbol feile og beholde sin gamle serie. Grunnen til å ta det nå: utsettes det, må porten endres to ganger, mens AD-19 sier at kjernen skal røres én gang. «Bare `erstatt_serie` og `serie`» var ment å holde `legg_til_rad` ute, ikke en lesemetode. Hvordan oversikten viser tidsstempelet, avgjøres i 1.4.
- **`Kursrad.dato` er `datetime.date`, ikke tekst.** En `date` kan ikke være feil formatert, og AD-20 sier at børsdagen er en kalenderdato. Adapteren oversetter.
- **`Kurskilde` blir stående ved siden av `Kurslager` til 1.4** (valg b). Det er et brudd på AD-3 så lenge det varer. En test hindrer at nye moduler tar `Kurskilde` i bruk. *Lukket 2026-09-25: story 1.4c fjernet `Kurskilde`, `MinneKilde` og testen, commit `a91ef79`.*

**Én økt:** ja.

### Story 1.3: SQLite-adapteren og `kurs`-tabellen

Som **bruker**, vil jeg at kursene finnes etter at maskinen har vært av, så
oversikten ikke er tom hver morgen.

**Oppfyller:** FR-406 · **Begrenses av:** `AD-4`, `AD-5`, `AD-16`, `AD-3`

**Kontroll — hva testen ser etter:**
- `erstatt_serie` på et symbol med eksisterende rader gir **nøyaktig** de nye radene, ikke de gamle pluss de nye
- Slettingen og innsettingen skjer i **én** transaksjon: en feil midtveis lar den gamle serien stå urørt
- `erstatt_serie` på ett symbol rører ikke de andre fjorten
- **Ville feilet hvis:** adapteren skjøtet på i stedet for å erstatte. Da ville `adjusted_close` blandet to justeringsgrunnlag etter første utbytte — og ingenting ville feilet, tallene ville bare vært gale
- `sist_hentet` byttes i samme transaksjon som radene: feiler innsettingen, står både gammel serie og gammel tid
- Serie og tid overlever at tilkoblingen lukkes og åpnes på nytt
- **En tom serie avvises** med `ValueError`, i begge lagre, og ingenting endres

*Endret 2026-09-23, før bygging:*
- **Adapteren er `src/lagring_sqlite.py`, klassen `SqliteKurslager`.** Den tar en
  `sqlite3.Connection`, ikke en filsti. Hvem som åpner basen og hvor fila ligger,
  avgjøres i skallet (1.5, 2.2, 3.1). Det er samme grense som for
  migrasjonsløperen.
- **1.3 lager den første migrasjonen, `src/migrasjoner/0001_kurs.sql`, og dermed
  katalogen.** Adapteren kjører ikke migrasjoner selv, og hvem som kaller
  `migrer`, er fortsatt 3.1s avgjørelse. Testene migrerer en tom base før de
  bruker adapteren.
- **`sist_hentet` lagres i en egen tabell, `kursserie(symbol PRIMARY KEY, hentet)`,**
  med én rad per symbol, skrevet i samme transaksjon som `kurs`-radene byttes
  ut. Kursradene byttes ut i sin helhet, mens tidsstempelet hører til symbolets
  serie og ikke til radene. Tabellen heter ikke `aksje`, fordi navn og sektor
  allerede har ett sted, `AKSJEUNIVERS`.
- **Adapteren oversetter ved grensen.** `Kursrad.dato` lagres som `YYYY-MM-DD`,
  og `hentet` som ISO 8601 med UTC-offset. Begge leses tilbake som `date` og
  `datetime` i UTC. Ingen tekst slipper ut av porten.
- **Kontrakttestene fra 1.2 kjøres mot både `MinneKurslager` og
  `SqliteKurslager`,** slik at de to beviselig oppfører seg likt.
- **En tom serie avvises i porten.** `erstatt_serie(symbol, [], t)` gir
  `ValueError` i begge lagre, og ingenting endres. AD-5 sier at hver henting
  dekker minst 175 handelsdager, så ingen lovlig kaller sender en tom liste. Den
  eneste veien dit er en feil et sted før porten, og da ville porten stille
  slettet symbolets historikk og satt et ferskt tidsstempel på ingenting. Det er
  samme feilklasse som AD-15 finnes for: en feil som ser ut som suksess.
  `MinneKurslager` fra 1.2 endres tilsvarende.

**Én økt:** ja.

**Story 1.4 er delt i 1.4a–c.** *Skrevet om 2026-09-23, før bygging.* Den gamle
teksten var én story merket
«Én økt: nei». Rettet: testtallet er 253 per 23.09, ikke 166. *24.09: 285, telt
ved å kjøre testene.* Mellomtilstanden
den advarte mot — porten lover `Kursrad` mens `SnapshotKilde` gir `dict` —
oppstod ikke, fordi valg b i 1.2 holdt `SnapshotKilde` utenfor `Kurslager`.
«Fem moduler» er erstattet med filene ved navn. Tre ting manglet: hvor appen
får `Kursrad` fra, fjerningen av `Kurskilde`, og visningen av `sist_hentet`.

### Story 1.4a: Lesegrensen — `Kursleser` og oversetteren fra øyeblikksbildet

Som **utvikler**, vil jeg at konsumentene kan få `Kursrad` fra øyeblikksbildet
uten at `SnapshotKilde` får en skrivemetode, så 1.4b har noe å lese fra.

**Oppfyller:** — *(grunnlag for FR-406 og FR-101)* · **Begrenses av:** `AD-3`,
`AD-7`, `AD-19`, `AD-20`

**Kontroll — hva testen ser etter:**
- `Kursleser` er en `Protocol` med `serie` og `sist_hentet`. `Kurslager` er
  `Kursleser` pluss `erstatt_serie`. Kontrollert på protokollene
- `SnapshotLeser` pakker inn `SnapshotKilde` og gir `Kursrad`, og `sist_hentet`
  i UTC. `SnapshotKilde` får ingen skrivemetode
- EODHDs feltnavn oversettes ett sted: `kursrad_fra_eodhd(rad)`. Epic 2 bruker den
  samme funksjonen når hentingen skriver til basen
- Lese-kontrakttestene kjøres mot tre lagre: `MinneKurslager`, `SqliteKurslager`
  og `SnapshotLeser`
- Et symbol med en rad som ikke kan oversettes, behandles som manglende: tom
  serie og ingen tid, og symbolet navngis for brukeren som manglende (AD-15). De
  andre symbolene leses som vanlig. Oversetteren tvinger aldri en rad gjennom
  ved å gjette. Dagens øyeblikksbilde har ingen slike rader: 3 735 rader og null
  manglende felt, kontrollert 23.09
- En EODHD-rad med NaN eller uendelig i `close` eller `adjusted_close` er en rad
  som ikke kan oversettes, og behandles likt (AD-15). Det samme gjelder feil
  type, et tall for stort for `float`, kurs på null eller under og negativt
  volum. `Kursrad` reiser `UgyldigKursrad` for alle disse fra 24.09.
  Oversetteren fanger `UgyldigKursrad` og `KeyError` (manglende felt), og har
  ingen egen sjekk av verdiene. *Rettet 2026-09-24:* her sto før at
  oversetteren skulle fange `ValueError`. `Kursrad` reiste også `TypeError` og
  `OverflowError`, og de ville sluppet gjennom
- Datoen parses strengt: en dato godtas bare hvis `dato.isoformat()` er lik
  teksten. Det avviser «2026-9-1», «20260921» og «2026-W39-1». En umulig
  dato som «2026-09-31» feiler allerede i parsingen. *Rettet 2026-09-24:* her
  sto `datetime.strptime(tekst, "%Y-%m-%d")` alene. Den godtar «2026-9-1», og
  `date.fromisoformat` godtar «20260921» og «2026-W39-1», prøvd 24.09
- **Ingen konsument røres.** Hele testsettet er grønt, og tallet telles før og
  etter
- **Ville feilet hvis:** oversetteren falt tilbake fra `adjusted_close` til
  `close` når feltet manglet. Det er fallbacken AD-19 finnes for å fjerne: den
  gir et tall som ser riktig ut, men er regnet på feil serie

**Merknad: lesekontrakten kan ikke kjøres uendret mot `SnapshotLeser`.**
*Lagt til 2026-09-24.* Kontrakttestene i `test_kurslager.py` fyller lageret med
`erstatt_serie`, og den har ikke `SnapshotLeser`. Testen for tid per symbol
(`TestSistHentet.test_er_per_symbol`) krever to ulike tider, mens
`SnapshotKilde` har én tid per fil. Løsning:
- En leser-fixture med én fyllefunksjon per lager. For `MinneKurslager` og
  `SqliteKurslager` kaller den `erstatt_serie`, for `SnapshotLeser` bygger den
  et øyeblikksbilde
- Tester som krever ulike tider per symbol, kjøres bare mot de to skrivbare
  lagrene
- Egne lesetester for det alle tre skal oppfylle: en tom serie gir
  `sist_hentet` `None`, og `serie` gir sorterte, unike datoer

**Én økt:** ja.

### Story 1.4b: Konsumentene leser `Kursrad`

Som **utvikler**, vil jeg at kjernen slutter å røre `dict`-nøkler, så `AD-19`
gjelder hele veien og ikke bare ved porten.

**Oppfyller:** — *(fullfører FR-406)* · **Begrenses av:** `AD-19`, `AD-1`, `AD-3`

**Kontroll — hva testen ser etter:**
- `signalberegning`, `markedsoversikt` og `aksjedetalj` tar `Kursrad` og leser
  gjennom `Kursleser`. `graf.py` får `dato` som `date`
- `app.py` gir konsumentene `SnapshotLeser` i stedet for `SnapshotKilde`
- Ingen av de fire kjernemodulene importerer `sqlite3`, `pathlib` eller
  `Kurskilde`
- Hele testsettet er grønt. Tallet telles før og etter og føres i
  commit-meldingen, det antas ikke
- **Ville feilet hvis:** en konsument regnet på `slutt` der den skal regne på
  `justert_slutt`. Kontrolleres med en serie der de to spriker (et utbytte), og
  med en mutant som bytter `justert_slutt` med `slutt` i `signalberegning`. Den
  feilen bryter FR-701 stille
- *Lagt til 2026-09-25:* kontrollregning på ekte data. Markedsoversikten og de
  15 aksjedetaljene bygges fra samme øyeblikksbilde før og etter endringen, og
  tallene skal være like. Utfallet føres som antall like rader, uten verdiene
  (regel 16). Ingen API-kall

**Omfang, telt 23.09:**
- 11 `dict`-oppslag: `signalberegning` 2, `markedsoversikt` 3, `aksjedetalj` 6
- To typeannotasjoner i `graf.py:39–40`, og koblingen i `app.py`
- I testene: de fire `serie()`-hjelperne og 32 `MinneKilde`-kall (`test_app` 17,
  `test_aksjedetalj` 8, `test_markedsoversikt` 7). De tre i `test_kursdata`
  tester `MinneKilde` selv og fjernes i 1.4c

**Kan ikke deles videre.** `beregn_signal` kalles av både
`markedsoversikt.bygg_rad` og `aksjedetalj` med de samme radene. Endres én av
dem uten de andre, må det ligge en midlertidig oversettelse fra `dict` til
`Kursrad` mellom dem. En midlertidig oversettelse er nettopp stedet der en
fallback fra justert til ujustert kurs kan gjemme seg. Grensen går derfor rundt
alle tre, pluss `app.py`, som kobler dem til kilden.

**Forutsetning** *(fra gjennomgangen av 23.09, lagt til 2026-09-24)*:
testhjelperne `serie()` i `test_app.py:23`, `test_markedsoversikt.py:31` og
`test_signalberegning.py:56` lager datoen som `f"2026-09-{…:02d}"`. En serie
med mer enn 30 rader gir datoer som «2026-09-31» og høyere. Talt 24.09 ved å
kjøre testene: `test_app` lager 50 slike datoer (til og med «2026-09-80»),
`test_signalberegning` 21, `test_markedsoversikt` ingen, fordi ingen av
seriene der er lengre enn 30. I dag går det bra fordi datoene er tekst:
`aksjedetalj._innenfor_vindu` (`aksjedetalj.py:121–134`) fanger `ValueError`
fra `date.fromisoformat` og faller stille tilbake til hele serien eller hopper
over raden. Når konsumentene leser `Kursrad`, vil de ugyldige datoene feile
eller behandles som manglende. De tre hjelperne byttes derfor til `date` +
`timedelta`, slik `test_aksjedetalj.py:20` gjør, i en egen commit før 1.4b.

**Én økt:** nei, dette er den største. Kodeendringen er liten, testendringen er
det ikke.

### Story 1.4c: Rydding — `Kurskilde` ut, `sist_hentet` inn

Som **gruppe**, vil vi at bruddet på AD-3 lukkes og at oversikten sier hvor
gamle dataene er, så ingen leser en foreldet rad som dagens.

**Oppfyller:** FR-101 *(endret 2026-09-23)* · **Begrenses av:** `AD-3`,
`AD-15`, `AD-20`

**Kontroll — hva testen ser etter:**
- `Kurskilde`, `MinneKilde` og `TestKurskildeErPaaVeiUt` er fjernet. Det finnes
  ingen referanse til dem i `src/` eller `tests/`
- Sidens tidsstempel er det **eldste** `sist_hentet` blant symbolene som vises
- En rad med eldre `sist_hentet` enn den nyeste viser sitt eget tidsstempel på
  raden, uten en sjette kolonne
- Tidsstempler vises i norsk tid (AD-20: lagret i UTC)
- Spinen og `epics.md` er i takt: AD-3-bruddet er merket lukket, med commit
- **Ville feilet hvis:** sidens tidsstempel var det nyeste. Da ser en side med én
  fersk rad og fjorten foreldede ut som fersk

**Én økt:** ja.

### Story 1.5: `SnapshotKilde` ut av `kursdata.py`

Som **utvikler**, vil jeg at portmodulen slutter å lese filer, så laginndelingen
i spinen beskriver koden og ikke bare ønsket.

**Oppfyller:** NFR-07 · **Begrenses av:** `AD-6`, `AD-2`, `AD-1`

**Kontroll — hva testen ser etter:**
- `kursdata.py` importerer verken `json` eller `pathlib`
- `app.py` kaller ikke `nyeste_snapshot()` direkte — den går gjennom en port
- `nyeste_snapshot` velger fortsatt på dato alene, og `KURSPREFIKS` vinner ved lik dato
- **Ville feilet hvis:** flyttingen tok med seg sammenligningen over tuplene `(dato, sti)`. Den falt tilbake på stien ved lik dato, og da vant `signaltest-` over `kurser-`

**Én økt:** ja.

### Story 1.5b: Migrasjonsløperen og SQLite-adapteren herdes

*Lagt til 2026-09-24.* Kontrollpunktene er forutsetningene a–h, som sto under
1.6. De er flyttet hit ordrett.

Som **utvikler**, vil jeg at løperen og adapteren tåler den neste migrasjonen,
så `0002` ikke kan kjøres feil, halvveis eller mot en katalog som er endret.

**Oppfyller:** — *(grunnlag for FR-408, som trenger `0002`)* · **Begrenses av:**
`AD-16`, `AD-5`, `AD-7`

**Kontroll — hva testen ser etter:**

**Forutsetninger før neste migrasjon** *(fra kodegjennomgangen 2026-09-23,
hver prøvd mot koden samme dag)*. Ingen av dem slår ut i dag, fordi det bare
finnes én migrasjon. Alle åtte må være på plass før `0002` skrives. *e–h lagt
til 2026-09-24, fra gjennomgangen av 23.09, og prøvd mot koden 24.09:*

- **a) `migrer()` sammenlikner bare antall.** Filnavnene lagres i
  `skjema_versjon`, men sammenliknes ikke. Prøvd: en base som har kjørt
  `0002_min.sql`, godtar en katalog med `0002_din.sql`, og `0002_din` kjøres
  aldri. Løperen skal avvise en katalog der et anvendt nummer har fått nytt
  filnavn.
- **b) En `COMMIT` i migrasjonsfila avslutter transaksjonen for tidlig.**
  Resten av fila kjøres uten den. Prøvd: `CREATE TABLE foer; COMMIT; CREATE
  TABLE etter; <ugyldig>` etterlater `foer`, `etter` og `skjema_versjon` med
  versjon 0, **mens feilmeldingen sier «rullet tilbake»**. Neste kjøring stopper
  på `table foer already exists`. `_kjoer()` skal sjekke `in_transaction` etter
  hver setning og avvise fila hvis transaksjonen er borte.
- **c) `SqliteKurslager` godtar en base på versjon 1** selv om katalogen har flere
  migrasjoner, fordi den bare sjekker `versjon < 1`. Adapteren skal kreve siste
  versjon.
- **d) Tilbakerullingen er ikke testet for feil i siste steg,** skrivingen til
  `kursserie`. Den er bare testet for feil midt i kurs-radene (like datoer).
  Koden er riktig i dag. Prøvd med trigger: serie og tid står uendret. Men
  ingen test holder den riktig. Testen bruker `RAISE(ABORT)` i triggere på
  **både** `INSERT` og `UPDATE` på `kursserie`, fordi `erstatt_serie` gjør
  `ON CONFLICT DO UPDATE` når symbolet finnes fra før. **Ville feilet hvis:**
  `COMMIT` lå før skrivingen til `kursserie`. Da får symbolet ny serie med
  gammel tid.
- **e) En kjørt migrasjonsfil som endres i ettertid, oppdages aldri.** Prøvd:
  en base som har kjørt `0001_a.sql`, godtar samme fil med helt annet innhold,
  og `migrer()` returnerer 1 uten feil. `skjema_versjon` skal lagre sha256 av
  filinnholdet, og løperen skal avvise katalogen hvis en kjørt fil er endret.
  Billigst nå, før noen ekte base finnes.
- **f) `migrer()` leser versjonen før transaksjonen starter,** og `BEGIN` er
  utsatt (deferred). Feilmeldingen regner ut versjonen (`nummer - 1`) i stedet
  for å lese den. Hentekommandoen og webserverens oppstart kan migrere
  samtidig. Prøvd med to tilkoblinger: A leser versjon 0, B migrerer til 1, og
  A kjører så `0001` og får «table a already exists … Basen staar paa versjon
  0», mens basen står på 1. Løperen skal bruke `BEGIN IMMEDIATE` og lese
  versjonen på nytt inne i transaksjonen.
- **g) Katalogkontrollen har tre hull.** Prøvd:
  - `glob("*.sql")` skiller store og små bokstaver på Linux og hopper stille
    over `0002_ny.SQL`. På Windows tar `glob` den med, og `FILNAVN` avviser
    den. Samme katalog oppfører seg altså ulikt på de to plattformene
  - En fil med nummer `0000` gir en villedende melding: `0000` og `0001` gir
    «Migrasjon 0002 mangler»
  - En tom katalog gir versjon 0 uten feil
- **h) To tester lover mer enn de sjekker.** «lar tom base være tom»
  (`test_migrering.py:174`) bruker `tabeller()`, som filtrerer bort
  `skjema_versjon`. «umigrert base … får ingen tabeller»
  (`test_lagring_sqlite.py:119`) sjekker bare versjonen. Begge skal sjekke
  `count(*)` i `sqlite_master`.

- **Ville feilet hvis:** `0002` ble skrevet før a–h var på plass. Da kjøres
  den første migrasjonen på en uerstattelig tabell av en løper som ikke
  oppdager et nytt filnavn, en endret fil eller en `COMMIT` midt i fila

**Én økt:** ikke vurdert. Åtte kontrollpunkter.

*Ferdig 2026-09-26:* flettet i `ef1cca7`, PR #5.

### Story 1.6: `Vurderingslager` med datoavvisning

Som **utvikler på laget**, vil jeg ha et `Vurderingslager` som **nekter** å
skrive en eldre dato, så historikken ikke kan skrives om i ettertid uten at noen
har bestemt det.

**Oppfyller:** FR-408 · **Begrenses av:** `AD-3`, `AD-7`, `AD-18`, `AD-20`

**Kontroll — hva testen ser etter:**
- `skriv` med en dato før inneværende børsdag **reiser** — den logger ikke og
  hopper ikke stille over. Testen injiserer klokka, så den ikke avhenger av
  hvilken dag den kjøres. *Rettet 2026-09-24:* her sto «gårsdagens dato». En
  lørdag er gårsdagen inneværende børsdag, og regelen i spinen er at `skriv`
  avviser enhver dato som ikke er inneværende børsdag
- `skriv` to ganger med samme `(symbol, dato)` gir **én** rad, og den siste vinner
- Porten har **ingen** `slett` og **ingen** `endre` — kontrollert på protokollen, ikke på implementasjonen
- En `vurdering` overlever `erstatt_serie` på samme symbol: kursverdiene i raden er uendret etterpå
- `vurdering`-tabellen opprettes av en nummerert migrasjon, `0002`, slik 4.3
  har for `ki_logg` *(lagt til 2026-09-24)*
- `vurdering` har plass til en rad med grunn i stedet for vurdering, og `skriv`
  lar aldri en rad med grunn skrive over en rad med vurdering samme dag *(lagt
  til 2026-09-27, punkt 24)*
- **Ville feilet hvis:** noen la til en `oppdater`-metode «for migrasjoner», eller hvis datogrensen ble regnet i UTC — da ville en kjøring 00:30 norsk tid (22:30 UTC dagen før) skrevet på
  gårsdagen. *Rettet 2026-09-24:* her sto 23:30. Det er samme dato i UTC og
  avslører ingenting. Feilvinduet er 00:00–02:00 norsk sommertid (00:00–01:00
  om vinteren), og 00:30 ligger i begge

**Forutsetning:** story 1.5b er ferdig, og åpent punkt 3 er avgjort (`prd.md`:
«Definisjonen må være avgjort før story 1.6»). `0002` skrives ikke før
migrasjonsløperen og SQLite-adapteren er herdet. *Flyttet 2026-09-24:
forutsetningene a–h sto her og er nå kontrollpunktene i 1.5b.* *Lagt til
2026-09-26: punkt 3, som PRD-en og Epic 1-konteksten alt krever.* *Oppfylt
2026-09-27:* punkt 3 er lukket (`prd.md` §8). Lista og funksjonen bygges i
denne storyen. *Punkt 24 lukket 2026-09-27:* svaret bestemmer formen på
`vurdering`, derfor før denne storyen (`prd.md` §8).

**Én økt:** ja.

*Ferdig 2026-09-27:* flettet i `7dc8a48`, PR #8.

### Story 1.7: De tre tilstandene skilles

Som **gruppe som skal forsvare tallene**, vil jeg kunne skille en dag uten
utslag fra en dag vi ikke kjørte, så et hull i vår egen drift ikke blir lest som
et funn om markedet.

**Oppfyller:** FR-409 · **Begrenses av:** `AD-7`, `AD-20`

**Kontroll — hva testen ser etter:**
- En rad med styrke 0 leses som **et svar**, ikke som fravær
- En manglende rad på en børsdag leses som «kommandoen ble ikke kjørt»
- En manglende rad på en ikke-børsdag leses som «dagen finnes ikke»
- De tre returnerer **tre forskjellige** verdier, ikke to og en `None`
- En rad med grunn leses som en rad: kommandoen kjørte, men kunne ikke vurdere
  aksjen. Den leses ikke som styrke 0 og ikke som fravær *(lagt til 2026-09-27,
  punkt 24)*
- **Ville feilet hvis:** lageret svarte `None` både for «ikke kjørt» og «ikke børsdag». Da er de to umulige å skille, og skillet kan ikke gjenskapes i ettertid
  *Løst slik 27.09 (spesifikasjonen for 1.7):* lageret svarer fortsatt `None` for begge, og `tilstand` skiller dem med kalenderen i `boersdag.py`. Skillet kan gjenskapes så lenge kalenderen dekker året (punkt 25 i `prd.md` §8).

**Forutsetning** *(lagt til 2026-09-24)*: «ingen rad på en børsdag betyr at
kommandoen ikke ble kjørt» holder ikke i to tilfeller. Kommandoen kan ha kjørt
før dagens kurs var publisert (åpent punkt 23 *(avgjort 28.09)*), og et symbol kan ha feilet mens
de andre ble hentet (`AD-15`). Begge gir ingen rad, uten at det er et hull i
driften. Ført som **åpent punkt 24** i `prd.md`, med frist før denne storyen:
en fjerde tilstand, eller en lagret grunn. *Oppfylt 2026-09-27:* punkt 24 er
lukket med en rad med grunnen (`prd.md` §8).

**Én økt:** ja.

*Ferdig 2026-09-27:* flettet i `5e9e6ad`, PR #9.

### Story 1.8: Hentingen godtar bare det leseren kan lese

*Lagt til 2026-09-27, fra kodegjennomgangen av Epic 1 (G1).*

Som **gruppe**, vil vi at en aksje hentingen melder som hentet, også kan leses, så ingen aksje forsvinner fra oversikten uten at noe er ført.

**Oppfyller:** — *(retting etter punkt 22 i `prd.md` §8)* · **Begrenses av:** `AD-15`, `AD-19`

**Grunnen:** `_riktig_form` i `fetch_prices.py` sjekker bare at feltene finnes og at `date` er tekst, mens `SnapshotLeser` oversetter hver rad og avviser like datoer. Prøvd 27.09: `close` 0, `volume` 1000.0 eller en dato som går igjen gir en serie som lagres uten noe i `feil`, og som leseren dropper.

**Kontroll — hva testen ser etter:**
- Én funksjon avgjør om en serie fra EODHD kan leses, og både `SnapshotLeser` og `hent_universet` bruker den
- Hver slags rad leseren avviser, gir «svar med feil form» for symbolet, og de andre lagres likevel. Testene for leseren og hentingen tar radene fra samme liste
- `fetch_prices.py` kommer under strengvakten i `test_konsumentene.py`, så EODHDs feltnavn bare står i `eodhd.py`
- Øyeblikksbildet har samme format som før
- G2–G5 og G8: `len(AKSJEUNIVERS)` for 14 og 15, en nøkkel med mellomrom i testen for URL-koding, `SnapshotLeser` i docstringene, en test som binder `styrke` i `Vurdering` til `beregn_signal`, og testnavnet uten `versjon_1`
- **Ville feilet hvis:** hentingen og leseren hadde hver sin regel for en gyldig serie

**Forutsetning:** ingen.

**Én økt:** ja.

*Ferdig 2026-09-27:* flettet i `5c316e8`, PR #10.

### Story 1.9: Aksjene i basen, og tabellene peker på dem

*Lagt til 2026-09-27, fra prioriteringen samme dag.*

Som **gruppe**, vil vi at basen selv kjenner de femten, så en rad for et symbol utenfor universet avvises av basen, og historikken kan hentes sammen med aksjen i én spørring.

**Oppfyller:** — *(grunnlag for FR-408, og G10 i kodegjennomgangen)* · **Begrenses av:** `AD-4`, `AD-7`, `AD-16`, `AD-18`

**Grunnen:** migrasjonene lager fire tabeller, `kurs`, `kursserie`, `grunn` og `vurdering`, og ingen av dem har fremmednøkler. Ingen spørring henter fra flere tabeller. Assisterende hjelpelærer godtok SQLite 22.09 ut fra «relasjoner mellom data, joins, migrasjoner og logging av KI-vurderinger» (`AD-4`).

**Kontroll — hva testen ser etter:**
- `0003` lager `aksje` med de femten, og en test holder tabellen og `AKSJEUNIVERS` like
- En rad i `kurs`, `kursserie` eller `vurdering` for et symbol som ikke står i `aksje`, avvises av basen, også `EQNR.OL` (G10)
- En aksje med rader kan ikke slettes
- Ingen fremmednøkkel fra `vurdering` til `kurs` (`AD-18`)
- Planen velger fremmednøkkel eller trigger, med grunnen fra `0002`. Fremmednøkler på en kolonne som finnes, krever at tabellen bygges om, og det er billigst før den har data
- **Ville feilet hvis:** porten var eneste vakt

**Forutsetning:** før Epic 2 skriver til basen.

**Én økt:** ja.

*Ferdig 2026-09-28:* flettet i `cfe2977`, PR #11.

---

## Epic 2: Ferske data uten at kvoten sprenges

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* i v1 står 2.7, historikken, som briefen v8 lover. 2.4, 2.6, 2.10, 2.11, 2.12, 2.13 og 2.14 er «Ekstra, hvis tiden rekker», etter regelen kl. 14:48. Resten av epicen er flettet.

**Føringer fra kvotemålingen 2026-09-23** (`malinger.md` §11). De gjelder hele
epicen:

1. **Hentekommandoen skal nekte å hente to ganger samme børsdag, ikke bare
   unngå det.** Grunnen er målt: kall nummer 21 stopper ikke, men trekker
   stille fra bonuskvoten (`extraLimit` 485 → 484). Kontrollen mot forventet
   børsdag i FR-402 er dermed et **kvotevern**, ikke bare en datakontroll.
   Story 2.3 skal prøves mot det: en andre kjøring samme børsdag gjør null kall.
2. **Siste rad kan endres i etterkant.** MOWI 21.09 fikk volumet justert ned
   0,8 % ved neste henting, med sluttkursen uendret, fordi raden var hentet mens
   børsen var åpen. Det er
   en egen grunn til å erstatte i stedet for å skjøte, uavhengig av utbytter
   (AD-5). Det reiser et spørsmål epicen må svare på: **når på døgnet skal
   hentekommandoen kjøres**, når dagens kurs ikke var publisert kl. 19:04? Ført
   som **åpent punkt 23** *(avgjort 28.09)* i `prd.md`, med frist før story 2.1.
   *Avgjort 2026-09-28:* på børsdager mellom kl. 22:00 og midnatt, norsk tid.
   *Lagt til 2026-10-17:* mellom kl. 21:00 og midnatt fra 19.10 (beslutningen 16.10 kl. 21:09 under story 2.3,
   `malinger.md` §31).
   *Lagt til 2026-10-20:* mellom kl. 22:00 og midnatt fra 20.10 (gruppens svar 19.10 kl. 22:19 under story 2.3,
   `malinger.md` §37).

*Lagt til 2026-09-25, fra planen for 1.5:* Ingen story i Epic 2 har som
kontrollpunkt at hentekommandoen skriver kursene til basen gjennom
`Kurslager`, eller at webserveren leser dem derfra i stedet for fra
øyeblikksbildet. Skrivingen er forutsatt i 2.5 («Én kjøring skriver kurser
**og** vurderinger»), og lesingen i 2.2 («også når basen er tom», «hvordan
webserveren åpner basen»). Når Epic 2 planlegges, avgjøres det om de to blir
egne stories. Meldingen «Ingen kursdata funnet i `data/`» i `deferred-work.md`
hører til lesingen.

*Avgjort 2026-09-28 (endringsforslaget, `sprint-change-proposal-2026-09-28.md`):* skrivingen blir en egen story, 2.1b, og lesingen blir kontrollpunkter i 2.2. Rekkefølgen i epicen er 2.1, 2.1b og 2.5, så begynner de daglige kjøringene til basen, og deretter 2.3, 2.2, 2.7, 2.4 og 2.6. 2.5 er storyen som gjør at hentingen kan kjøres hver børsdag mellom kl. 22:00 og midnatt og skrive til basen.

*Lagt til 2026-09-29, avgjort av gruppen 28.09:* story 2.1c, der vurderingen lagrer målingene bak de tre sjekkene, kommer mellom 2.1b og 2.5. Rekkefølgen er da 2.1, 2.1b, 2.1c og 2.5, så begynner de daglige kjøringene. 2.1c må være ferdig før den første ekte raden skrives, fordi en rad aldri kan endres eller fylles inn etterpå (AD-7).

*Lagt til 2026-10-01, med hovedindeksen OSEBX i v1 (Marians beslutning):* rekkefølgen er 2.1, 2.1b, 2.1c, 2.5, de daglige kjøringene, 2.3, 2.8 (etter 4.3), 2.2, 2.9, 2.9b, 2.7, 2.4 og 2.6. De daglige kjøringene begynner rett etter 2.5 og venter ikke på 2.8: indeksen kan bygges fra siste øyeblikksbilde, som har et helt år (`DAGER_TILBAKE` i `fetch_prices.py`), men en vurdering kan ikke etterfylles (AD-7). Blir 4.3 utsatt, tas den før 2.8, fordi indeksen får `0006` etter `ki_logg` i `0005`. Ingen av de tre står på lista «Kan ikke kuttes», og blir det trangt, venter 2.9b først.

### Story 2.0: Hentingen lekker ikke nøkkelen og skriver ikke over et øyeblikksbilde

*Lagt til 2026-09-26, fra kontrollen av repoet.*

Som **gruppe**, vil vi at hentingen aldri viser eller lagrer API-nøkkelen, og
aldri skriver over et øyeblikksbilde, så en feilmelding ikke kan føre nøkkelen
inn i repoet, og så råfilene forblir uforanderlige.

**Oppfyller:** NFR-03 — *(og grunnlag for NFR-07)* · **Begrenses av:** `AD-6`,
`AD-12`, `AD-15`

**Grunnen:** `hent_ett_symbol` sender nøkkelen som `api_token` i adressen.
Feiler kallet, tar feilteksten fra `requests` med hele adressen, og
`hent_universet` både skriver den ut og lagrer den i `feil` i øyeblikksbildet
(`deferred-work.md`). Kontrollen 26.09 fant ingen lekkasje. `filnavn()` bruker
kjøredagen, og `main()` skriver med `write_text`, så en ny kjøring samme dag
skriver over dagens øyeblikksbilde. AD-6 sier at råfilene aldri skrives om.

**Kontroll — hva testen ser etter:**
- En feil fra `requests`, både en HTTP-feil og en tilkoblingsfeil, gir en
  feiltekst uten nøkkelen, både i utskriften og i `feil`. Testen bruker en falsk
  nøkkel og ingen nett
- Et øyeblikksbilde som finnes fra før, skrives ikke over
- Et svar med feil form gir feilen «svar med feil form» for det symbolet, og de
  andre symbolene hentes og lagres likevel *(lagt til 2026-09-26, valg A i
  planen)*
- **Ville feilet hvis:** feilteksten fra `requests` ble lagret uendret, eller
  fila ble skrevet uten at det var sjekket at den ikke fantes

**Forutsetning:** ingen. Storyen rører bare `src/fetch_prices.py` og testene for
den, og tas før neste henting.

**Én økt:** ja.

*Ferdig 2026-09-26:* flettet i `4b65a3c`, PR #6.

### Story 2.1: Børsdag i Oslo, tidsstempel i UTC

Som **utvikler**, vil jeg at «dagen» betyr én ting, så to verdier ikke kan være
enige og begge være feil.

**Oppfyller:** — *(grunnlag for FR-402, FR-408)* · **Begrenses av:** `AD-20`

**Kontroll — hva testen ser etter:**
- Filnavn og `hentet` i samme øyeblikksbilde utledes av **samme** øyeblikk
- En kjøring 00:30 norsk tid gir filnavn og tidsstempel som peker på samme dag
- `meldinger._minutt` går via et tidsobjekt, ikke en tegnavkorting
- To representasjoner av samme øyeblikk gir **samme** dublettnøkkel
- En test kjører `main()` uten nett, og øyeblikksbildet havner i datakatalogen med Oslo-datoen i navnet *(lagt til 2026-09-27, G12 i kodegjennomgangen av Epic 1)*
- **Ville feilet hvis:** rettingen bare gjorde filnavn og tidsstempel konsistente uten å si hvilken sone de er i. To verdier kan være enige og begge være feil

**Én økt:** ja. Retter de to kjente feilene fra `AD-20`.

*Ferdig 2026-09-29:* flettet i `27ae8e3`, PR #13.

### Story 2.1b: Basen åpnes ett sted, og hentingen skriver kursene dit

*Lagt til 2026-09-28, fra endringsforslaget (`sprint-change-proposal-2026-09-28.md`).*

Som **gruppe**, vil vi at hentekommandoen skriver kursene til basen, så
databasen er i bruk fra første henting, og så vurderingen i 2.5 har noe å
regnes av.

**Oppfyller:** FR-406 · **Begrenses av:** `AD-4`, `AD-5`, `AD-6`, `AD-11`,
`AD-16`, `AD-21`

**Kontroll — hva testen ser etter:**
- Øyeblikksbildene skrives til `data/raa/`, og basen ligger i `data/db/ose.db`,
  som i mappetreet i spinen
- Én funksjon åpner basen: den lager mappa hvis den mangler, kobler til og
  kjører `migrer()`. Både hentekommandoen og webserveren (2.2) bruker den.
  Ingen egen kommando for migrasjonene (PRD §7, «Drift»)
- Hentekommandoen kaller `erstatt_serie` for hvert symbol som ble hentet, med
  samme `hentet` som øyeblikksbildet (AD-5, AD-20)
- Et symbol som feilet, rører ikke serien sin i basen (AD-15)
- Kjøringen virker når både `data/raa/` og `data/db/` mangler (3.2)
- Fire dagers opphold i serien er borte etter neste henting, uten ekstra kall
  (FR-403, se 2.4)
- Leseren av øyeblikksbildene ser i `data/raa/`, så markedsoversikten og
  aksjedetaljen viser de samme kursene før og etter flyttingen. Til 2.2 er
  ferdig, leser webserveren fortsatt øyeblikksbildene, og `nyeste_snapshot`
  ser i dag bare i `data/`
- Et øyeblikksbilde som alt finnes, kan skrives til basen uten API-kall, samme
  vei som etter en henting. Det skriver bare `kurs`, aldri `vurdering` (AD-7).
  Det gir en test med ekte data uten kall, og en reserve til demonstrasjonen
  (punkt D i `docs/innlevering.md`). AD-6 forbyr å lagre filene i basen, ikke å
  lese kursene ut av dem
- Testen der to migratorer overlapper (`deferred-work.md`, utsatt til 3.1), tas
  her, fordi det er her to innganger får samme åpning
- **Ville feilet hvis:** webserveren og hentekommandoen hadde hver sin
  åpning av basen. Da kan den ene migrere og den andre ikke, og AD-16 er brutt
  av den første som startet

**Forutsetning** *(flyttet fra 2.5)*: `SqliteKurslager` gjør avvisningen fra
`0003` om til `ValueError`, mens `MinneKurslager` godtar `EQNR.OL` (G10, G11).
Her avgjøres det om porten `Kurslager` skal sjekke symbolet.

**Spørsmål til planen:** `erstatt_serie` bytter ut hele serien (AD-5). Et
øyeblikksbilde som er eldre enn serien i basen, ville derfor skrevet en eldre
serie over en nyere. Planen avgjør om det avvises.

**Lokalt, utenfor git:** de eksisterende `kurser-raa-*.json` flyttes for hånd
fra `data/` til `data/raa/`. Målingsfilene blir liggende. `data/` committes
aldri (regel 10).

**Avhenger av:** 2.1. **Én økt:** ja.

*Ferdig 2026-09-29:* flettet i `9aa6131`, PR #14.

### Story 2.1c: Vurderingen lagrer målingene bak de tre sjekkene

*Lagt til 2026-09-29, avgjort av gruppen 28.09.*

Som **gruppe**, vil vi at hver vurdering lagrer tallene sjekkene ble avgjort av,
så en vurdering kan etterprøves og sjekkes. Et fortegn uten måling kan ikke det
(FR-706).

**Oppfyller:** FR-408 (raden «Målingene») · **Begrenses av:** `AD-1`, `AD-7`,
`AD-13`, `AD-16`, `AD-18`

**Kontroll — hva testen ser etter:**
- Fire tall lagres i `vurdering`, uavrundet og som brøk, i samme enhet som
  regelen regner i: `trend_avvik`, `dagens_endring`, `standardavvik` og
  `volumforhold`. Volumet lagres som forholdstall mot medianen, ikke som to
  volumtall
- Én funksjon avrunder, og visningen i FR-706, grunnlaget i 10.1 og kontrollen i
  FR-603 bruker den alle tre: én desimal for prosent og to for forholdstallet
- `Sjekk` får `maaling` og `grense`. Bare bevegelse har en grense som varierer
  (standardavviket). `forklaring` lages av de to feltene, og teksten for
  interesse blir forholdstallet i stedet for to volumtall
- Regelen for interesse avgjør med forholdstallet, så det lagrede tallet er det
  som avgjorde. Er medianvolumet 0, er `volumforhold` `None`, og interesse er 0
- Testene for `signalberegning` står uendret og er grønne. En ny test viser at
  regelen, brukt på `maaling` og `grense`, gir samme verdi som sjekken for hver
  av de tre
  *Rettet 2026-10-01:* tre tester fra 8.0 sjekket den gamle teksten for
  interesse og er byttet ut, fordi teksten følger FR-706. Resten står uendret.
- En kontrollregning på det nyeste øyeblikksbildet i `data/`, før og etter, som
  i 1.4b–1.5: styrke, retning og de tre verdiene er like for alle 15, og bare
  teksten for interesse skiller. Skifter noen, føres det. Ingen API-kall, og
  `fetch_prices.py` kjøres ikke
- Migrasjonen `0004_maalinger.sql` legger kolonnene til med `ADD COLUMN` og en
  CHECK i hver kolonne, uten `DROP TABLE`: en vurdering har alle fire, bortsett
  fra at `volumforhold` kan mangle når `interesse = 0`, og en rad med grunn har
  ingen av dem. En kommentar i `0004` gir enheten for hver kolonne
- `0004` har en hjelpetabell som `kontroll_0003`, som stopper migrasjonen hvis
  det finnes vurderingsrader uten grunn. De kan ikke få målinger etterpå (AD-7)
- `Vurdering` kontrollerer verdiene: endelige tall, standardavvik ≥ 0,
  forholdstall ≥ 0 eller `None`, og `None` bare når interesse er 0. Porten
  sjekker ikke fortegnet mot målingen, fordi den da ville vært bundet til
  parametrene i kjernen, og en eldre rad ikke lenger kunne leses
- Kolonnene står i `VURDERINGSKOLONNER`, så `_UPSERT` og `les` tar dem med
- **Ville feilet hvis:** målingene ble lagret avrundet, eller i prosent. Da er
  det lagrede tallet ikke det regelen sammenlignet med grensen, og fortegnet kan
  ikke regnes etter fra raden

**Forutsetning:** finnes det vurderingsrader uten grunn i basen på PC-en, stopper
`0004`, og gruppen avgjør hva som skjer med dem før 2.1c flettes.

**Avhenger av:** 2.1b. **Én økt:** ja.

*Ferdig 2026-10-01:* flettet i `4b7e074`, PR #16.

*Lagt til 2026-10-16 kl. 11:54:* delen av kontrollpunkt 2 om grunnlaget i 10.1 og kontrollen i FR-603 ble trukket 05.10: grunnlaget har ingen målinger lenger (avgjort 04.10, `prd.md` §4.6). Se «Rettet 2026-10-05» under story 10.1 og kontrollpunktet om sammenligningen i FR-602 under story 10.3. Delen om visningen i FR-706 står, og er oppfylt.

### Story 2.2: Hentekommandoen som egen inngang

Som **sensor som kjører containeren**, vil jeg at oppstart ikke bruker et eneste
API-kall, så jeg ikke brenner gruppens dagskvote ved å se på løsningen.

**Oppfyller:** FR-401 · **Begrenses av:** `AD-10`, `AD-2`, `AD-12`

**Kontroll — hva testen ser etter:**
- Å starte webserveren utløser **null** nettkall, også når basen er tom
- Tom base gir tom-tilstand med beskjed om hvordan man henter, ikke en feilside
- Hentekommandoen er en egen inngang mot samme kodebase
- Nøkkelen leses fra miljøet, ikke fra en fil i imaget
- Markedsoversikten og aksjedetaljen leser kursene fra basen gjennom
  `SqliteKurslager`, ikke fra øyeblikksbildet *(lagt til 2026-09-28, fra
  endringsforslaget)*
- Webserveren åpner basen med samme funksjon som hentekommandoen (2.1b), og
  kjører `migrer()` én gang ved oppstart, ikke ved hver forespørsel, fordi
  `migrer()` alltid tar skrivelås (`deferred-work.md`) *(lagt til 2026-09-28)*
- Én tilkobling per forespørsel, lukket når forespørselen er ferdig
  (forutsetningen under) *(lagt til 2026-09-28)*
- Meldingen på den tomme siden sier ikke lenger «Ingen kursdata funnet i
  `data/`» (`deferred-work.md`), og «Kom i gang» i README rettes i samme commit
  (regel 19) *(lagt til 2026-09-28)*
- **Ville feilet hvis:** noen la hentingen i en oppstartskrok «for at det skal virke ut av boksen». To kjøringer samme dag hadde da brukt 30 av 20 kall

**Forutsetning** *(fra kodegjennomgangen 2026-09-23)*: Flask kjører
forespørsler i egne tråder (`threaded=True` er standard, `flask/app.py:655`), og
en `sqlite3`-tilkobling kan som standard ikke deles mellom tråder
(`check_same_thread`). Prøvd: brukt fra en annen tråd gir den `ProgrammingError`.
Det avgjøres her hvordan webserveren åpner basen, for eksempel én tilkobling per
forespørsel. Åpner webserveren basen tidligere, følger forutsetningen dit.

**Spørsmål til planen** *(fra endringsforslaget 2026-09-28)*:
- Kan oversikten hente de femten fra `aksje` sammen med nyeste kurs i én
  spørring? Det er en join appen faktisk bruker. Gruppen vil ha minst én, og en
  join mot `aksje` i 2.7 bare for navnet teller ikke
- Skal oversikten lese dagens vurdering fra `vurdering` i stedet for å regne
  signalet av kursene ved hver visning? Samme data og samme parametre gir samme
  svar, men det er to veier til samme tall

Blir storyen mer enn én økt, deles den i 2.2 og 2.2b når den planlegges.

**Én økt:** ja.

*Delt 2026-10-03, Marians beslutning:* 2.2 tar de to inngangene, at sidene leser kursene fra basen, den tomme tilstanden og at oppstart gjør null nettkall. Signalet regnes fortsatt av kursene. De to spørsmålene over er tatt videre til 2.2b.

*Ferdig 2026-10-03:* flettet i `1570ae9`, PR #19.

### Story 2.2b: Sidene leser dagens vurdering

*Lagt til 2026-10-03, Marians beslutning, da 2.2 ble delt.*

Som **bruker**, vil jeg at oversikten og aksjedetaljen viser det løsningen mente
den dagen, så siden og historikken aldri sier hver sin ting.

**Oppfyller:** FR-101, FR-408, FR-409 · **Begrenses av:** `AD-3`, `AD-7`, `AD-17`

Svarene på de to spørsmålene i 2.2, gitt i planen 03.10:

- Oversikten henter de femten fra `aksje` sammen med nyeste og forrige kurs,
  `hentet` fra `kursserie` og dagens rad i `vurdering` i én spørring. Det er en
  join appen faktisk bruker.
- Oversikten og aksjedetaljen leser dagens vurdering fra `vurdering` for
  datoen til nyeste kurs, og regner ikke signalet av kursene. Da finnes det én
  vei til tallet.

**Kontroll — hva testen ser etter:**
- Oversikten bygges av én spørring med join mot `aksje`, og testen ser at den
  gir de femten med navn, kurs, endring og vurdering
- En aksje med rad i `vurdering` viser styrke, retning og sjekkene derfra.
  Aksjedetaljen tegner grafen av serien i `kurs` og forklarer sjekkene med
  målingene i `vurdering` (FR-706)
- En dag uten vurdering viser «–» med tilstanden fra `tilstand.py` (FR-409):
  grunnen når raden har en grunn, og «ikke vurdert» når kommandoen ikke ble
  kjørt. Signalet regnes ikke i stedet
- En base som er lest inn med `--les-inn`, viser ingen signaler, fordi
  `--les-inn` aldri skriver vurderinger (AD-7). Siden sier det med tilstanden
- **Ville feilet hvis:** siden regnet signalet når raden mangler. Da finnes to
  veier til samme tall, og en dag ingen kjørte kommandoen, ser ut som en dag
  med svar

**Avhenger av:** 2.2 og 2.5. **Én økt:** ja.

*Ferdig 2026-10-04:* flettet i `ff58ecf`, PR #20.

### Story 2.3: Børsdagskontroll før kvoten brukes

Som **gruppe med 20 kall i døgnet**, vil jeg at kommandoen sjekker om vi
allerede har dagens data, så en kjøring nummer to ikke koster 15 kall til.

**Oppfyller:** FR-402 · **Begrenses av:** `AD-20`, `AD-10`, NFR-01

**Kontroll — hva testen ser etter:**
- Er lagrede data fra siste forventede børsdag, hentes **ingenting** og kalltelleren er uendret
- Er de eldre, hentes det
- Er nyeste dato i svaret ikke forventet børsdag, vises siste kjente data med tidsstempel
- Kontrollen regner børsdag i **norsk** kalenderdato
- Startet før kl. 22:00, på en dag som ikke er børsdag, eller når dataene for siste børsdag finnes, bruker kommandoen **null** kall og sier hvorfor *(lagt til 2026-09-29)*
  *(rettet 2026-10-05, svar 2 kl. 19:17: på en dag som ikke er børsdag avgjør basen. Mangler siste børsdag for noen av aksjene, hentes den, fordi raden for den dagen fortsatt kan skrives (AD-7). Ellers null kall)*
- **Ville feilet hvis:** kontrollen lå i webserveren. Den kan ikke handle på utfallet, og da ville sjekken vært pynt

**Forutsetning** *(punkt 23, avgjort 2026-09-28)*: kommandoen kjøres på børsdager mellom kl. 22:00 og midnatt. Planen avgjør om den advarer eller nekter før kl. 22:00, fordi en kjøring som kommer for tidlig, bruker dagens kall uten å få dagens rad.

*Avgjort, lagt til 2026-09-29:* kommandoen nekter før kl. 22:00, med en uttrykkelig
overstyring for kjøring for hånd. En planlagt jobb kan ikke svare på en advarsel.

*Fra endringsforslaget 2026-09-28, et argument for planen og ikke en
avgjørelse:* en kjøring som kommer for tidlig, skriver dagens øyeblikksbilde, og
vernet fra 2.0 i `kjoer()` stopper da kveldens kjøring. Dagen får en grunn i
stedet for en vurdering, og kan ikke etterfylles. Det taler for at kommandoen
nekter før kl. 22:00, med en uttrykkelig overstyring. Mellom 2.5 og 2.3 kjøres
hentingen for hånd, bare på børsdager og bare mellom kl. 22:00 og midnatt.

**Følge** *(lagt til 2026-09-29)*: når 2.3 er flettet, endres FR-401, og oppsettet i
Oppgaveplanlegging beskrives i README (regel 19).

*Lagt til 2026-10-01:* med 2.8 koster en henting 16 kall, ikke 15. 2.8 utvider testen her med indekskallet, så en andre kjøring samme børsdag fortsatt gjør null kall.

*Avgjort 2026-10-05, gruppens svar kl. 19:17 på planen kl. 17:35:*
1. **Kvoten** leses med `/api/user` før første kall. Er det færre enn 15 igjen av dagens 20, men bonuskvoten (`extraLimit`) dekker resten, hentes det likevel, og utskriften sier hvor mange kall som tas fra bonusen. Dekker heller ikke bonusen 15, blir det 0 kall. Kan svaret ikke leses, hentes det, og utskriften sier det. Navn og e-post fra svaret står aldri i utskriften.
2. **Overstyringen** gjelder bare før kl. 22:00 på en børsdag. På en dag som ikke er børsdag avgjør basen: mangler siste børsdag for noen av aksjene, hentes den, fordi raden for den dagen fortsatt kan skrives (AD-7). Ellers 0 kall. Oppgaveplanlegging kjører derfor hver dag kl. 22:15, ikke bare på hverdager.
3. **Jobben** kjører fra en egen arbeidskopi av main. `data/` og `.env` deles med hovedkopien uten at nøkkelen kopieres, helst uten ny kode. Når jobben går slik, gjelder ikke lenger regelen fra 05.10 om at byggingen stopper kl. 22:00.
- **Rekkefølgen før første kall:** klokka, tidskontrollen, basen, filvakten, nøkkelen og kvoten.
- **Regelen om at grener bare bruker testbaser** føres i `CLAUDE.md` når 2.3 bygges, ikke i README-en.

*Lagt til 2026-10-08, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 6 og 10), godkjent av Marian kl. 08:04:*
- **Kontroll:** kvotesjekken tar antallet aksjer i lista som parameter og regner ikke med et fast 15. Testen prøver den med en kortere liste enn 15 (føringen 30.09 under `AD-21`). Med 2.8 er det antallet pluss 1. Da trenger 2.11 bare å gi den et annet tall.
- *Avgjort 2026-10-08 kl. 08:06, Marians beslutning:* svar 1 over står. Bonuskvoten brukes bare til å fullføre kveldens henting, aldri til 2.3b, målingen i 2.13 eller noe annet (NFR-01).

**Én økt:** ja.

*Ferdig 2026-10-08:* flettet i `249853e`, PR #22.

*Avgjort 2026-10-16, gruppens beslutning kl. 21:09:* hentingen på børsdager flyttes fra kl. 22:00 til kl. 21:00, på betingelse av at radene fra prøvene kl. 20:30 og 21:00 er like raden i kursfila etter kveldens henting (`malinger.md` §31). Er de ulike, tas spørsmålet opp igjen. Endringen bygges som en egen PR søndag 18.10 og gjelder fra mandag 19.10. Mangler noen aksjer raden kl. 21, henter et nytt forsøk dem senere samme kveld med kallene som er igjen (2.3b).

*Lagt til 2026-10-20 kl. 15:12:* beslutningen er snudd av gruppens svar 19.10 kl. 22:19 (under): hentingen på børsdager går tilbake til kl. 22:00 fra tirsdag 20.10, fordi raden fra kl. 21 ikke var endelig for DNO (`malinger.md` §37). Byggestoppen blir kl. 21:40.

*Lagt til 2026-10-17:* betingelsen holdt for EQNR.OL 16.10, i alle sju feltene (tillegget til §31 i `malinger.md`). Fra 19.10 er grensen kl. 21:00, og kl. 22:00 i kontrollpunktene og avgjørelsene over gjelder til da. Flagget som slipper forbi tidskontrollen, heter `--uten-tidskontroll` (spesifikasjonen `spec-2-3-hentingen-fra-kl-21.md`).

*Lagt til 2026-10-17 kl. 21:38:* grensen kl. 21:00 og flagget `--uten-tidskontroll` er flettet i `336204f`, PR #60. PR-en ble bygget lørdag kveld 17.10 etter gruppens svar kl. 21:01, i stedet for søndag 18.10. CI var grønn på head-en `f506133` (kjøring 39063125455) og på main (39063214018). Den gjelder fra første henting mandag 19.10.

*Avgjort 2026-10-17 kl. 22:00 (gruppens svar på ECH2 og BH7 i gjennomgangen av PR #60):* betingelsen for kl. 21:00 er prøvd for én aksje én dag. Hentingen går kl. 21:00 mandag 19.10, som avgjort. Trenger ingen aksje et nytt forsøk, brukes kallene som er igjen av dagens kvote etter kl. 22 til å hente fire aksjer på nytt og sammenligne radene for dagen med kursfila fra kl. 21, i alle sju feltene. Er noen ulike, tas spørsmålet opp igjen før tirsdag. Målingen bruker bare kallene som er igjen av dagens kvote, aldri bonuskvoten. Aksjene velges før kallene etter denne regelen: de fire med volumforholdet nærmest grensen for interesse (1,5) i kveldens vurderinger, fordi en endring i volumet der lettest endrer vurderingen. Verken kurser eller volum skrives av, bare om hvert felt er likt.

*Lagt til 2026-10-19 (målingen etter svaret kl. 22:00, `malinger.md` §37):* DNO, MOWI, GJF og AKRBP, de fire med volumforholdet nærmest 1,5 i kveldens vurderinger, ble hentet på nytt kl. 22:00. MOWI, GJF og AKRBP er like kursfila fra kl. 21 i alle sju feltene. DNO er ulik i `volume` og lik i de seks andre. Raden fra kl. 21 var altså ikke endelig for volumet til DNO, og spørsmålet tas opp igjen før tirsdag, som svaret sier. Om forskjellen endrer vurderingen for DNO, er ikke regnet ut.

*Avgjort 2026-10-19 kl. 22:19 (gruppens svar):* hentingen på børsdager går tilbake til kl. 22:00 fra tirsdag 20.10, fordi raden fra kl. 21 ikke var endelig for DNO (`malinger.md` §37), og en vurdering kan ikke skrives om (AD-7). Byggestoppen blir kl. 21:40. Det snur beslutningen 16.10 kl. 21:09.

*Lagt til 2026-10-20 kl. 16:07:* hentingen tilbake til kl. 22:00 på børsdager er squash-flettet i `54a4c51`, PR #79, låst til head-en `1eb5f6c` (spesifikasjonen `spec-2-3-hentingen-fra-kl-22.md`). Hele settet på `1eb5f6c`: 2763 bestått og 17 hoppet over. CI var grønn på head-en (39435878366). Grenen er slettet på GitHub. Mutantene G1 (grensen tilbake på kl. 21:00) og G2 (grensen på kl. 22:01) ble fanget.

*Avgjort 2026-10-20 kl. 22:41 (gruppens svar):* kallene som er igjen etter kveldens henting, brukes til måling, som regelen om måling med kall til overs i `prd.md` sier. Rådet foreslo å la de fire gå ut, fordi ingen av de 20 i §36 var over 25 MNOK, og vi holdt fast ved regelen. Hva de skulle måle, avgjorde vi kl. 22:42 (§38).

*Lagt til 2026-10-20 kl. 22:48 (målingen etter svaret 20.10 kl. 22:41 og 22:42, `malinger.md` §38):* FRO, MOWI, TEL og AKRBP, de fire med volumforholdet nærmest 1,5 i vurderingene for 20.10, ble hentet på nytt kl. 22:48. Alle fire er like kursfila fra kl. 22 i alle sju feltene, så ingen vurdering måtte regnes på nytt. 4 kall av dagskvoten, og bonuskvoten er ikke brukt.

*Lagt til 2026-10-21 kl. 23:30 (målingen etter gruppens svar 21.10 kl. 21:00, `malinger.md` §39):* EQNR, MOWI, GJF og VAR, de fire med volumforholdet nærmest 1,5 i vurderingene for 21.10, ble hentet på nytt kl. 23:30. Alle fire er like kursfila fra kl. 22 i alle sju feltene, så ingen vurdering måtte regnes på nytt. 4 kall av dagskvoten, de 3 som er holdt av til egne aksjer og reserven (fordelingen kl. 18:38), og bonuskvoten er ikke brukt. Svaret kl. 21:00 står i instruksjonen kl. 22:13 i dagsfila 21.10.

*Avgjort 2026-10-21 kl. 23:33 (gruppens svar):* når basen er tom, henter første henting siste fullførte børsdag også på dagtid en hverdag, så en ny bruker ser kursene og signalet med en gang. Dagens rad skrives aldri før `TIDSGRENSE` (kl. 22:00 i `src/fetch_prices.py`), kallene er da brukt for dagen, og en base som ikke er tom, hentes som før. Bygges med README-rettingen, før 2.12 (rekkefølgen kl. 22:51). Det endrer tidskontrollen i 2.3, som i dag ikke henter noe på en børsdag før `TIDSGRENSE` uten `--uten-tidskontroll`, og må passe med FR-402 (kontroll mot forventet børsdag) og AD-7 (ingen slette- eller endremetode).

*Presisert 2026-10-22 kl. 18:36 (spesifikasjonen 2.3c):* «kallene er da brukt for dagen» i linja 2026-10-21 kl. 23:33 stemmer ikke helt med koden. Første henting på dagtid bruker 16 av dagens 20 kall. Kveldens henting samme dag trenger 16 til, og `vurder_kvote` i `src/fetch_prices.py` tar de 12 som mangler, fra bonuskvoten hvis kontoen har en, som for enhver kveld der dagens kall ikke holder (NFR-01, beslutningen 08.10 kl. 08:06). Har kontoen ingen bonuskvote, bruker kveldens henting 0 kall, og dagens kurser kommer neste kveld. README-en, `docs/hjelp.md` og utskriften sier det slik.

*Rettet 2026-10-22 kl. 18:51 (gjennomgangen av 2.3c, BH1, ECH2, VG1–VG3):* presiseringen over sier at dagens kurser kommer neste kveld, og at README-en sier det slik. Uten minst 12 i bonuskvoten får den dagen aldri signal: neste kveld hentes neste børsdag, og en vurdering kan bare skrives for inneværende børsdag (AD-7). Første henting bruker heller aldri bonuskvoten selv; mangler den kall, gir den 0 kall. README-en, `docs/hjelp.md` og utskriften sier det slik fra rettingen.

*Avgjort 2026-10-22 kl. 19:30 (gruppens svar):* unntaket fra AD-7 i 2.3c er godkjent. Første henting på dagtid i en tom base skriver vurderingene og KI-radene for børsdagen rett før inneværende, bare når basen ikke har rader for en annen dato, og hver rad skrives én gang og regnes aldri på nytt. Uten unntaket ville en ny bruker ikke sett signalet med en gang, som avgjørelsen 2026-10-21 kl. 23:33 sier.

*Lagt til 2026-10-22 kl. 23:45:* første henting på dagtid er squash-flettet i `2a84142`, PR #87, låst til head-en `be511ee`, etter at main ble flettet inn i grenen i `be511ee` (spesifikasjonen `spec-2-3c-foerste-henting-paa-dagtid.md`). Er basen tom på en børsdag før `TIDSGRENSE`, henter første henting forrige børsdag, med kurser til og med den dagen, og skriver vurderingene og KI-radene for den dagen gjennom unntaket fra AD-7, godkjent kl. 19:30. En base som ikke er tom, gir 0 kall før kl. 22 som før. Hele settet: 3124 bestått og 17 hoppet over, og CI var grønn på head-en (39859331489). Alle tre mutantene, M1–M3, ble fanget.

### Story 2.3b: Kallene som er igjen, brukes på nye forsøk

*Lagt til 2026-10-05, gruppens beslutning kl. 19:17.*

Som **gruppe med 20 kall i døgnet**, vil vi at kallene som er igjen etter kveldens henting, brukes til å hente aksjer som mangler dagens kurs, så færre dager får en grunn i stedet for en vurdering.

**Oppfyller:** FR-402, NFR-01 · **Begrenses av:** `AD-6`, `AD-7`, `AD-20`

**Kontroll — hva testen ser etter:**
- Aksjer som feilet eller mangler dagens kurs etter hentingen, prøves igjen med det som er igjen av dagens 20 kall, aldri bonuskvoten. Eldste først, og rundt igjen til alle har dagens kurs, kallene er brukt eller klokka er 23:45
- En aksje som allerede har dagens kurs, hentes ikke igjen. Hvert kall henter hele året, så eldre kurser er alt sjekket
- Et forsøk som lykkes, skriver vurderingen over grunnen samme dag. En grunn skriver aldri over en vurdering (AD-7)
- Filvakten slipper gjennom et delvis forsøk uten å skrive over kveldens øyeblikksbilde
- Oppgaveplanlegging gjentar jobben hver halvtime fra 22:15 til 23:45
- **Ville feilet hvis:** et nytt forsøk brukte bonuskvoten eller hentet en aksje som har dagens kurs

Med 2.8 er det 4 kall igjen, ikke 5.

*Lagt til 2026-10-08, endringsforslaget 08.10:* kallene som er igjen, er 20 minus antallet aksjer i lista og indeksen, ikke et fast 4. Med 18 aksjer og indeksen er det 1. Testen prøver en liste med 18. Bonuskvoten brukes fortsatt aldri her (Marians beslutning kl. 08:06).

**Avhenger av:** 2.3, og bygges etter 3.4. **Én økt:** avgjøres i planen.

*Lagt til 2026-10-10, gruppens svar kl. 19:32 på planen kl. 19:07 (`spec-2-3b-kallene-som-er-igjen-brukes-paa-nye-forsoek.md`):*
1. Fila for et nytt forsøk heter `forsoek<n>-raa-<dato>.json`, med n fra 2.
2. Én runde per kjøring, eldste først. Gjentakelsen gir «rundt igjen».
3. En dag børsen er stengt, står raden, som beslutning 1 i spesifikasjonen til 2.5 (02.10 kl. 10:29).
4. Ingen nye kall etter kl. 23:50.
5. Kode 1 når en aksje mangler dagens kurs etter kjøringen, også når den feilet (ECH1 i 2.3).
6. ECH8 fra 2.3 tas i 2.3b: vurderingene som mangler når basen har kursene, skrives med 0 kall.
7. Flettes tidligst etter at hentingen mandag 12.10 er gjort og kontrollert. README-prøven fører commiten den brukte.
- Kontrollpunktet «Oppgaveplanlegging gjentar jobben hver halvtime fra 22:15 til 23:45» er flyttet til et eget steg etter README-prøven, med egen plan. 2.3b skriver ingen oppskrift for Oppgaveplanlegging.
- **Én økt:** ja.

*Ferdig 2026-10-12:* flettet i `c3d6660`, PR #28.

### Story 2.3d: Hentingen går av seg selv hver kveld

*Lagt til 2026-10-28, etter gruppens svar 26.10 kl. 22:58 og 27.10 kl. 20:58.*

Som **gruppe som henter for hånd hver kveld**, vil vi at hentingen går av seg selv fra en jobb i Oppgaveplanlegging, så en kveld uten henting ikke blir en vurdering som mangler for alltid (AD-7).

**Oppfyller:** FR-401 (beslutningen 29.09), FR-402, NFR-01, NFR-04 · **Begrenses av:** `AD-7`, `AD-10`, `AD-20`

**Grunnlaget:**
- Beslutningen 29.09 under FR-401 i `prd.md`: når 2.3 er bygget, kan hentekommandoen startes av en planlagt jobb i Oppgaveplanlegging på Marians PC. Tapte kjøringer tas ikke igjen, og utskriften går til en loggfil i `data/`.
- Svar 2 og 3 under story 2.3 (05.10 kl. 19:17): jobben kjører hver dag kl. 22:15, ikke bare på hverdager, og fra en egen arbeidskopi av main som deler `data/` og `.env` med hovedkopien uten at nøkkelen kopieres.
- Kontrollpunktet «Oppgaveplanlegging gjentar jobben hver halvtime fra 22:15 til 23:45», som ble flyttet ut av 2.3b til et eget steg. Det steget er denne storyen.
- Avgjørelsene 26.10 kl. 22:58 og 27.10 kl. 20:58 i dagsfila 28.10 (`0d5e922`): jobben bygges 28.10 og går første gang torsdag 29.10.

**Kontroll — hva testen ser etter:**
- Jobben starter kl. 22:15 hver dag og igjen hver halvtime til 23:45. Ingen ny kjøring starter mens en går (ECH3), og tapte kjøringer tas ikke igjen
- Jobben kjører fra en egen arbeidskopi av main, på commiten main hadde ved midnatt, så det som flettes en dag, ikke går samme kveld
- Nøkkelen og miljøet skrives aldri ut, verken i loggen eller i utskriften
- Svarer ikke Docker Desktop eller Ollama innen tidsgrensen, hentes det uten KI-tekst (NFR-04)
- **Ville feilet hvis:** skriptene skrev ut nøkkelen eller miljøet, kjørte fra en gren eller fra hovedkopien, brukte en nyere commit enn den fra midnatt, eller hadde andre tider enn over

**Avhenger av:** 2.3 og 2.3b. **Én økt:** ja. Bygges 28.10, og jobben legges inn på PC-en etter flettingen.

*Avgjort 2026-10-28 kl. 11:34 (gruppens svar):* BH6: ingen lås nå. Vi henter ikke for hånd mens jobben går, og fra 29.10 hentes det for hånd bare når loggen viser at jobben feilet. ECH5: jobben bruker alltid den lokale modellen, som instruksjonene for hentingen, så KI-tekstene i `ki_logg` kommer fra samme modell hver dag. FR-401 får en datert linje etter flettingen.

*Ferdig 2026-10-28:* squash-flettet i `817b331`, PR #104, låst til head-en `ad8ec4a` (spesifikasjonen `spec-2-3d-hentingen-hver-kveld.md`). Hele settet på `c852bbd`: 3806 bestått og 24 hoppet over, og CI var grønn på head-en (40673689106), med testene for kveldshentingen på `windows-latest`. Mutanten, `origin/main` i stedet for commiten fra midnatt, ble fanget. Jobben legges inn på PC-en i samme instruksjon og går første gang torsdag 29.10.

*Avgjort 2026-11-05 kl. 12:33 (gruppens svar):* kjøringene kl. 22:45, 23:15 og 23:45 stopper med en gang, før Docker og Ollama startes, når dagen alt er ferdig hentet, og feiler kjøringen kl. 22:15, prøver de senere som før.

*Avgjort 2026-11-05 kl. 19:33 (gruppens svar):* på spørsmålet i Utført-linja kl. 19:15, forslag a): når kursene og vurderingene for de 15, hovedindeksen og KI-tekstene for dagen er der, starter kjøringen verken Docker eller Ollama, men kjører `--maal-omsetning` som før, med reglene for kvoten og kl. 23:45 der. Det presiserer svaret kl. 12:33.

*Ferdig 2026-11-05:* squash-flettet i `0955f796`, PR #114, låst til head-en `fcc676e5` (spesifikasjonen `spec-2-3d-tidlig-stopp-og-ci.md`). Før steg 3 sjekker kveldsjobben med `src/dagen_ferdig.py`, med basen bare for lesing, om børsdagen er ferdig, og er den det, startes verken Docker eller Ollama, mens hentingen og målingen går som før. «Start demoen på Windows» i `tester.yml` slutter med `exit 0` (svaret 03.11 kl. 20:48, 1). Gjelder fra kjøringen fredag 06.11, når commiten fra midnatt har den. ECH1 står som spørsmål til gruppen: en indeks som feilet en dag der de 15 har kursene, hentes ikke på nytt, så den dagen går kjøringene som før.

*Avgjort 2026-11-05 kl. 21:01 (gruppens svar):* 1) ECH1 i PR #114 er middels, ikke lav, for graden skal ikke settes ned. Funnet godtas: hovedindeksen blir i «ferdig», og en kveld der den feiler, går kjøringene som i dag. PR #114 ble flettet med ECH1 åpent, mot steg 4 i instruksjonen kl. 19:41, og flettingen står. 2) Ny regel 25 i `CLAUDE.md`, «Funn som følger av et svar»: et funn på middels eller over som følger av et svar, står åpent til gruppen har svart, og graden settes aldri ned for å kunne flette.

*Lagt til 2026-11-07, fra loggen for kveldsjobben 06.11 (`data/logg/kveldshenting-2026-11-06.log`):* fire kjøringer. Kl. 22:15 (start 22:15:02, og på nytt 22:15:04 fordi skriptet ble endret av utsjekken): sjekken av dagen ga ikke FERDIG, men kode 1, Docker og Ollama ble startet og stoppet igjen, og hentingen avsluttet med kode 0. Kl. 22:45, 23:15 og 23:45 (start 22:45:03, 23:15:03 og 23:45:03): sjekken ga FERDIG, Docker og Ollama ble hoppet over, og hentingen avsluttet med kode 0. Loggen har ingen egen linje for sluttkoden. Skriptet avslutter med koden fra hentingen (`exit $kode` i `start/kveldshenting.ps1`) når det ikke har skrevet en FEIL-linje, og loggen har ingen, så sluttkoden var 0 i alle fire. Oppgaveplanleggeren viser 0 for den siste, kl. 23:45 (`LastTaskResult`).

### Story 2.4: Etterfylling av hull i kursserien

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

Som **bruker som ikke åpnet løsningen på en uke**, vil jeg at grafen er hel når
jeg kommer tilbake, så hullet ikke ser ut som en kursbevegelse.

**Oppfyller:** FR-403 · **Begrenses av:** `AD-5`, NFR-01

**Kontroll — hva testen ser etter:**
- Fire dagers opphold fylles ved neste henting
- Etterfyllingen koster **15 kall**, ikke 15 per manglende dag
- Serien erstattes i sin helhet, den skjøtes ikke
- **Ville feilet hvis:** noen etterfylte vurderinger på samme måte. Kurser kan etterfylles; vurderinger kan ikke, og `AD-7` skal stoppe forsøket

*Lagt til 2026-10-01:* med 2.8 blir tallet 16 kall, ikke 15.

**Én økt:** ja.

*Avgjort 2026-11-09 kl. 10:30 og 10:43 (gruppens svar):* bygget i ekstravinduet 09.11 (PR #133, med spesifikasjonen `spec-2-4-etterfylling-av-hull-i-kursserien.md` på grenen), og flettes onsdag 11.11 etter brukertesten. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-10 kl. 11:52 og 15:30 (gruppens svar):* kl. 11:52 ble forslagene i spørsmål 1–5 i spesifikasjonen godtatt. Spørsmål 6 (hovedindeksen etter en feil) sto under funnene og kom ikke med da. Kl. 15:30 svarte gruppen på det: hovedindeksen hentes også når bare den mangler. Rådet anbefalte forslaget om å la det være som før, men gruppen valgte dette, og det bygges på grenen før flettingen. Rådet anbefalte resten. Svarene er ført etter instruksjonen kl. 15:24 i `docs/ai-prompts/2026-11-10.md`.

*Avgjort 2026-11-10 kl. 17:43 (gruppens svar):* BH2 og ECH7 fra gjennomgangen av svaret kl. 15:30 lukkes som avgjort av gruppen, med graden urørt (regel 25): en base én versjon bak migreres når indeksen skrives, som ved all henting som skriver. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 15:24 i `docs/ai-prompts/2026-11-10.md`.

*Ferdig 2026-11-10:* flettet i `2c1a17af`, PR #133.

### Story 2.5: Vurderingen skrives i samme kjøring

Som **gruppe**, vil jeg at vurderingen regnes av kursene som nettopp ble lagret,
så den ikke kan regnes av en serie som er byttet ut siden.

**Oppfyller:** FR-408 · **Begrenses av:** `AD-17`, `AD-5`, `AD-7`

**Kontroll — hva testen ser etter:**
- Én kjøring skriver kurser **og** vurderinger for alle femten
- Vurderingen er regnet av de radene kjøringen selv lagret
- Kjøres kommandoen to ganger samme dag, finnes fortsatt én vurdering per aksje
- **Et symbol som feilet** (`AD-15`): storyen sier eksplisitt hva som skrives
  for det, og testen prøver det. Svaret avgjøres av åpent punkt 24 før 1.7: en
  rad med en egen tilstand, eller en rad med grunnen. Ingen rad er ikke et
  gyldig svar, fordi det da leses som at kommandoen ikke ble kjørt. *Lagt til
  2026-09-24* *Avgjort 2026-09-27 (punkt 24):* en rad med grunnen. Det gjelder
  også når nyeste kurs ikke er fra dagen, og når signalet ikke kan regnes.
- Datoen for vurderingen regnes én gang, fra samme øyeblikk som filnavnet og
  `hentet` (2.1). En kjøring som går over midnatt i Oslo, stopper og sier fra, i
  stedet for å få `ValueError` fra `skriv` midt i universet (`deferred-work.md`,
  fra spesifikasjonen for 1.6) *(lagt til 2026-09-28, fra endringsforslaget)*
- Vurderingene leses tilbake gjennom `Vurderingslager.les` i samme test, fra en
  base på disk, ikke bare `:memory:` *(lagt til 2026-09-28)*
- Vurderingen bygges med målingene fra `Signal` (2.1c), og testen leser dem
  tilbake *(lagt til 2026-09-29)*
- **Ville feilet hvis:** vurderingen ble skrevet av en egen kommando. Kjøres den etter en ny henting, er grunnlaget byttet ut — og raden ville lagret hva løsningen mente om *andre* data enn de som lå der

**Forutsetning** *(fra kodegjennomgangen av Epic 1, 2026-09-27)*: `SqliteKurslager` godtar ethvert symbol, også `EQNR.OL`, mens `SqliteVurderingslager` bare godtar symbolene i `AKSJEUNIVERS` (G10). *Løses i basen i 1.9 (lagt til 2026-09-27).* *Løst i basen i 1.9 (2026-09-27, AD-21):* `0003` avviser et ukjent symbol i `kurs`, `kursserie` og `vurdering`, og `SqliteKurslager` gjør avvisningen om til `ValueError`. `MinneKurslager` godtar fortsatt `EQNR.OL`, så de to lagrene oppfører seg ulikt der. `SqliteVurderingslager.skriv` slipper ut `sqlite3`-feil, mens `erstatt_serie` gjør `IntegrityError` om til `ValueError` (G11). Her avgjøres det om `Kurslager` skal sjekke symbolet, og hvilke feil kjøringen fanger. Blir skrivingen til basen en egen story, følger forutsetningen dit. *Flyttet til 2.1b 2026-09-28 for `Kurslager`.* Det som gjelder `SqliteVurderingslager.skriv`, som slipper ut `sqlite3`-feil (G11), står igjen her.

**Én økt:** ja.

*Ferdig 2026-10-02:* flettet i `c65f587`, PR #18.

### Story 2.6: Utbyttedager merkes

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

Som **bruker som regner etter**, vil jeg vite når en kurs falt på grunn av
utbytte, så avviket mellom vist kurs og vist prosent ikke ser ut som en feil.

**Oppfyller:** FR-407 · **Begrenses av:** `AD-5`, `AD-19`

**Kontroll — hva testen ser etter:**
- En dag der endringen i ujustert og justert kurs spriker, merkes
- Merkingen leses av **kursserien alene** — ingen avhengighet til NewsWeb
- En vanlig dag merkes ikke
- **Ville feilet hvis:** merkingen hentet eks.dato fra `melding`-tabellen. Da ville Epic 2 hvilt på Epic 6, som kan strykes 28.09

**Én økt:** ja. **Merk:** kilden er ikke endelig valgt — åpent punkt 4. Storyen
forutsetter den målte veien.

*Avgjort 2026-11-09 kl. 10:30 og 10:43 (gruppens svar):* bygget i ekstravinduet 09.11 sammen med 8.14 (PR #134, med spesifikasjonen `spec-2-6-justeringsdager.md` på grenen), og flettes onsdag 11.11 etter brukertesten. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-10 kl. 11:52 (gruppens svar):* alle sju forslagene i spesifikasjonen er godtatt, så sidene sier «justeringsdag». Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 15:24 i `docs/ai-prompts/2026-11-10.md`.

*Ferdig 2026-11-10:* flettet i `a2427bee`, PR #134.

### Story 2.7: Historikken i aksjedetaljen

*Lagt til 2026-09-27, fra prioriteringen samme dag.*

Som **bruker**, vil jeg se hva løsningen sa om aksjen de siste ukene, så FR-408s spørsmål har et svar i appen.

**Oppfyller:** FR-408, FR-409, punkt 20 i `prd.md` §8 · **Begrenses av:** `AD-3`, `AD-7`, `AD-20`

**Kontroll — hva testen ser etter:**
- De siste fire ukene, dag for dag: styrke og retning, eller grunnen, «ikke vurdert» eller «ikke børsdag»
  - *Lagt til 2026-10-21 kl. 17:59 (avgjørelsen 21.10 under, gjennomgangen av 2.7b, VG11):* historikken viser en måned om gangen, med piler så langt kursserien går, og ikke de siste fire ukene.
- Målingene vises dag for dag, avrundet som i FR-706 (2.1c) *(lagt til 2026-09-29)*
  - *Lagt til 2026-10-21 (avgjørelsen 21.10 under):* målingene står ikke i historikken, men på siden for dagen (8.16b), som hver dag i historikken lenker til.
- Hver dag går gjennom `tilstand`, så styrke 0, en grunn og en manglende rad aldri ser like ut
- `Vurderingslager` får en lesemetode for en periode, og ingen slette- eller endremetode (`AD-7`)
- Dagens rad som ikke er skrevet ennå, vises ikke som et hull
- Malene deler én layout og én CSS-fil
- **Ville feilet hvis:** historikken ble regnet ut på nytt av kursene. Da viser den dagens parametre, ikke hva løsningen sa

**Avhenger av:** 2.2 og 2.5. **Én økt:** ja.

*Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3, nr. 22), godkjent av Marian kl. 12:46:* her sto «ikke kjørt» i første kontrollpunkt. Teksten brukeren ser, er «ikke vurdert», som i `designregler.md` §2. `Art.IKKE_KJOERT` i koden står.

*Avgjort 2026-10-19 kl. 12:06 (gruppens svar):* stilen flyttes til én CSS-fil nå, som første del av 2.7 (spesifikasjonen 2.7a), før 8.3 og historikken, fordi seks regler står likt i `index.html` og `aksje.html`, og kontrollpunktet i 2.7 sier én layout og én CSS-fil. Det erstatter svarene kl. 11:54 og 11:58 samme dag om at rammen skulle telle som felles stil til en egen PR senere i uka. Historikken blir 2.7b.

*Lagt til 2026-10-19 kl. 14:28:* all stilen står i `src/static/stil.css`, lenket fra `_ramme.html` med et avtrykk av fila, og sidene ser ut som før, flettet i `dc521ff`, PR #76 (spesifikasjonen `spec-2-7a-stilen-i-en-css-fil.md`). Kontrollpunktet om én layout og én CSS-fil er oppfylt. Historikken er 2.7b.

*Avgjort 2026-10-21 (gruppens svar):* historikken er månedsvisningen fra tavla, med piler så langt kursserien går tilbake. Målingene står på siden for dagen (8.16b), som hver dag lenker til, med en datert linje ved kontrollpunktet om målingene. Avgjørelsen 19.10 kl. 12:06 erstattet svaret kl. 11:54 om stilen; denne linja fører innholdet i historikken, så det ikke hviler på et svar som ikke står i repoet.

*Lagt til 2026-10-21 kl. 17:59:* historikken, «Signalet dag for dag», er squash-flettet i `d4c2441`, PR #82 (spesifikasjonen `spec-2-7b-signalet-dag-for-dag.md`). Den står nederst på aksjesiden, en måned om gangen, lest med `Vurderingslager.les_periode`, og hver dag lenker til siden for dagen. Hjelpen ved Sluttkurs sier dagen siden viser (U5). Hele settet: 2843 bestått og 17 hoppet over. Alle 13 mutantene ble fanget. Spesifikasjonen er `done`.

### Story 2.8: Hovedindeksen hentes i samme kjøring

*Lagt til 2026-10-01, Marians beslutning.*

Som **bruker**, vil jeg at hovedindeksen hentes sammen med aksjene, så dagens
tall kan sammenlignes med børsen som helhet.

**Oppfyller:** FR-410 · **Begrenses av:** `AD-10`, `AD-15`, `AD-16`, `AD-21` med føringen 2026-10-01, NFR-01, NFR-07

**Kontroll — hva testen ser etter:**
- Én kjøring henter `OSEBX.OL` med ett kall, med samme intervall som aksjene, og bruker 16 kall i alt
- Rådata står i samme øyeblikksbilde som aksjene, under en egen nøkkel og ikke blant aksjeseriene
- Indeksen lagres i tabellen `indeks` fra migrering `0006`, aldri i `aksje`, `kurs`, `kursserie` eller `vurdering`
- Bare børsdager lagres, i årene `DEKKEDE_AAR` dekker, uten et fast årstall i koden. Datoene fra `malinger.md` §14 som aksjene ikke har, lagres ikke
  *Lagt til 2026-11-07 (story 2.16, flettet i `a1c67c1a`):* `DEKKEDE_AAR` er borte. Kalenderen dekker 2026 og hvert år etter (`FOERSTE_AAR = 2026` i `src/boersdag.py`, uten øvre grense), og 2025 står utenfor (svaret kl. 15:34).
- Feiler indekskallet, lagres og vurderes aksjene som vanlig. Indeksen står i `feil` og får ingen ny sjanse (`AD-15`), og `vurdering` får ingen rad for den
- Testen i 2.3 er utvidet med indekskallet: en andre kjøring samme børsdag gjør null kall
- README (linje 82, «15 kall») og diagrammet i spinen («15 kall, bevisst») rettes til 16 i samme commit som koden (regel 19)
- **Ville feilet hvis:** indeksen ble lagt i `kurs` eller `AKSJEUNIVERS` for å slippe en ny tabell. Da teller den som en aksje i signalet og i «x av N»

*Avgjort 2026-10-16, gruppens svar kl. 18:04 på planen for hovedindeksen (instruksjonen kl. 17:45):*
- **PR 1** (tabellen `indeks`, porten og demoindeksen) flettes etter PR #49, ikke før: prøvekjøringen av #49 bruker grenen, som bare kjenner versjon 5 av basen.
- **Demobasen** får en oppdiktet hovedindeks i PR 1, så 2.9 kan vises i demoen før kallet er flettet (beslutningen kl. 11:46 under story 2.12).
- **PR 2** (kallet for indeksen i hentingen) flettes lørdag 17.10, etter at PR #49 er flettet. Lørdag er det ingen henting.
- **Henteinstruksjonen** fra mandag 19.10 har 16 kall, versjon 6 og 4 kall til nye forsøk. Rådet skriver den.
- **README-henvisningen:** «README (linje 82, «15 kall»)» i kontrollen over gjelder nå `docs/hjelp.md`, som rettes i PR 2 (regel 19).

*Avgjort 2026-10-16 kl. 22:16 (gruppens beslutning, gitt i chatten med rådet):* sjekken av basen før kallene skal virke også når basen står en versjon bak, som 16.10 med `0005`: «Basen ose.db kunne ikke leses (RuntimeError). Henter likevel», og filvakten holdt (Utført-linja for hentingen 16.10, `6b07a53`). Det rettes i PR 2 lørdag 17.10, som egen commit med en test, før migrasjonen `0006` møter den ekte basen.

*Lagt til 2026-10-17:* PR 1 (2.8a), tabellen `indeks` i migrering `0006`, porten og demoindeksen, er flettet i `1d3a21d`, PR #56, etter gruppens ja kl. 00:25 og sjekken for hånd samme minutt av `DEMIX` og «Demoindeksen» mot lista hos Euronext. CI var grønn på head-en `114a380` (kjøring 38975808686). Storyen står som in-progress til PR 2, kallet i hentingen, er flettet.

*Avgjort 2026-10-17 kl. 11:58 (gruppens svar om PR #57):* feiler bare hovedindeksen, gir hentingen kode 3, så en feil med indeksen ikke ser ut som en vellykket kjøring (BH7 i gjennomgangen av 2.8b). Ikke 2, fordi argparse bruker 2 for feil i argumentene. Kode 1 går foran: mangler også en aksje dagens kurs, gir kjøringen 1, fordi aksjen kan prøves igjen samme kveld. Rådet anbefalte 0. Ja til flettingen når det er gjort.

*Lagt til 2026-10-17 kl. 12:30:* PR 2 (2.8b), kallet for `OSEBX.OL` i hentingen med 16 kall, kode 3 når bare hovedindeksen feiler, og sjekken av basen som leser en base en versjon bak, er flettet i `bcac2b5`, PR #57. CI var grønn på head-en `b4a0721` (kjøring 39025050482). Storyen er done.

*Lagt til 2026-10-17:* gruppen godtok kl. 12:44 at et nytt forsøk gir kode 3 når indeksen feilet i kveldens hovedhenting (rettingen etter gjennomgangen, `a15f234`), som går ut over beslutningen kl. 11:58.

**Avhenger av:** 2.3 og 4.3 (`ki_logg` er `0005`). **Én økt:** ja.

### Story 2.9: Hovedindeksen i markedsoversikten

*Lagt til 2026-10-01, Marians beslutning.*

Som **bruker**, vil jeg se hvordan børsen gikk i dag, og hvor mange av aksjene som
gikk bedre, før jeg leser tabellen.

**Oppfyller:** FR-104 · **Begrenses av:** FR-101, `AD-10`, `AD-21` med føringene 30.09 og 2026-10-01, NFR-03, NFR-06, NFR-08

**Kontroll — hva testen ser etter:**
- Over tabellen står «Hovedindeksen» med OSEBX ved siden av, verdien, dagens endring og «x av N gikk bedre enn indeksen». Tabellen har fortsatt fem kolonner (FR-101)
- Endringen regnes mot forrige børsdag, ikke mot forrige rad
- N er aksjene med kurs for indeksens dato, og testen prøver det med en kortere liste enn 15. En aksje som ikke er med, navngis
- «Bedre» avgjøres på endringen slik den vises, og lik er ikke bedre
- Uten indeks i basen viser siden det, og resten av siden virker (NFR-03). Webserveren gjør ingen nettkall (`AD-10`)
- **Ville feilet hvis:** N var et fast 15. Da står det «x av 15» en dag én aksje mangler kurs

*Lagt til 2026-10-17 kl. 19:55:* PR 3 for hovedindeksen, «Hovedindeksen» over tabellen på forsiden (FR-104), er flettet i `b44284f`, PR #59. CI var grønn på head-en `bdfd412` (kjøring 39055685375) og på main (39055792414). Spesifikasjonen er `spec-2-9-hovedindeksen-paa-forsiden.md`. Søylene (2.9b) kommer i PR 4.

**Avhenger av:** 2.2 og 2.8. **Én økt:** ja.

### Story 2.9b: Søylene under hovedindeksen

*Lagt til 2026-10-01, Marians beslutning kl. 18:19.*

Som **bruker**, vil jeg se dagens endring for hver aksje mot indeksen, så jeg ser
med en gang hvilke som trakk opp og ned.

**Oppfyller:** FR-105 · **Begrenses av:** FR-101, FR-104, `AD-21` med føringen 30.09, NFR-05, NFR-06

**Kontroll — hva testen ser etter:**
- Én søyle per aksje med kurs for indeksens dato, fra størst fall til størst stigning
- Antallet telles og prøves med en kortere liste enn 15
- Indeksens endring er en stiplet linje, grønn når indeksen steg og rød når den falt
- Skjermleserteksten har alle tallene
- Bransjesymbolene ligger i malen og hentes ikke fra nettet, som skriftene i `designregler.md`
- Grensene for fargene avgjøres i spesifikasjonen og føres i `designregler.md`
- Bare dagens søyler. Periodene og «Velg dag» fra designtavla er idé til v1.1
- Bransjesymbolet er gult når aksjen har 3 av 3 på siste børsdag (`designregler.md` §3) *(lagt til 2026-10-01)*
- **Ville feilet hvis:** søylene trengte et nytt kall eller en ny tabell. Endringen er den i FR-101, og bransjen står i `AKSJEUNIVERS`

*Avgjort 2026-10-16, gruppens svar kl. 18:04 på planen for hovedindeksen (instruksjonen kl. 17:45):* søylene viser bare dagens tall. Periodene og «Velg dag» kommer med 8.17.

**Avhenger av:** 2.9. **Én økt:** ja.

*Lagt til 2026-10-18 kl. 00:16:* søylene er flettet i `73098ed`, PR #63 (spesifikasjonen `spec-2-9b-soeylene-under-hovedindeksen.md`). Fargegrensene følger endringen slik den vises, og gult ved 3 av 3 er `#a67c00` (designregler §3 og §5). CI var grønn på head-en `dbb6fe6` (kjøring 39074089927) og på main (39074214167).

### Story 2.9c: Hovedindeksen som stiplet linje i kursgrafen

*Lagt til 2026-10-18, gruppens svar 17.10 kl. 22:38, 22:41 og 22:42 (instruksjonen 17.10 kl. 23:13, steg 5).*

Som **bruker**, vil jeg se hovedindeksen i kursgrafen på aksjesiden, så jeg ser om aksjen gikk bedre eller dårligere enn børsen i perioden.

**Oppfyller:** svaret kl. 22:38–22:42 under «Prioritering» · **Begrenses av:** FR-201, FR-104, `AD-10`, NFR-03, NFR-06, `designregler.md`

**Kontroll — hva testen ser etter:**
- Hovedindeksen er en stiplet linje i kursgrafen på aksjesiden. Stiplet linje brukes bare for indeksen (`designregler.md`)
- Linja regnes om, så den starter på aksjens justerte sluttkurs første dag i grafen og følger indeksens endring derfra. Aksjens linje over den stiplede betyr at aksjen gikk bedre enn børsen i perioden
- Bare dager indeksen har, uten nye kall. Indeksen leses fra basen gjennom porten, som på forsiden
- Mangler indeksen for perioden, tegnes ingen linje, og grafen sier det
- «?» og teksten for skjermleser forklarer linja, uten råd (NFR-06)
- Virker i demoen med DEMIX og ved 390 px
- **Ville feilet hvis:** indeksen ble tegnet i sine egne poeng, startet på en annen dag enn grafen, eller ble tegnet uten indeks

**Avhenger av:** 2.9b. **Én økt:** ja.

*Lagt til 2026-10-18 kl. 11:04:* linja er flettet i `24849dd`, PR #64 (spesifikasjonen `spec-2-9c-hovedindeksen-i-kursgrafen.md`). Startdagen er den første dagen i grafen som indeksen har, som er grafens første dag når indeksen har den (gjennomgangen, BH4 og VG1). CI var grønn på head-en `c41133e` (kjøring 39113646261) og på main (39113734933).

### Story 2.10: Høy og lav lagres med kursene

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-07, Marians beslutning kl. 23:11.*

Som **bruker**, vil jeg at dagens høyeste og laveste kurs finnes i basen, så
aksjedetaljen kan vise dem uten et nytt kall.

**Oppfyller:** FR-203 (tillegget 2026-10-07) · **Begrenses av:** `AD-5`, `AD-6`, `AD-16`, `AD-19`, NFR-01, NFR-08

**Kontroll — hva testen ser etter:**
- Adapteren i `eodhd.py`, `Kursrad` og lageret tar med `high` og `low` fra svaret, og en ny migrasjon legger dem til (`AD-16`)
- Ingen nye kall. Øyeblikksbildene har feltene alt (`AD-6`), og neste henting fyller dem for hele året, fordi serien byttes ut (`AD-5`)
- En rad uten `high` eller `low` lagres uten dem
- Grenen bruker bare testbaser og rører aldri `data/db/ose.db`
- **Ville feilet hvis:** en rad uten `high` eller `low` stoppet hentingen

**Avhenger av:** ingen åpne. **Én økt:** ja.

*Lagt til 2026-11-19:* 2.10 er squash-flettet med PR #171 i `92862551` kl. 16:40, låst til head-en `cc77e36f`, etter instruksjonen kl. 14:24 i `docs/ai-prompts/2026-11-19.md` (gruppens svar kl. 13:51), uten nytt ja. `Kursrad`, adapteren og lagrene tar med høy og lav, og `0015_hoey_lav.sql` legger dem til `kurs` og `indeks`. En rad uten dem lagres uten dem, og hentingen stopper ikke. Ingen nye kall. Aksjesiden viser dem ikke, og FR-203 står som «senere» for visningen. CI var grønn i alle jobbene (run 44555722272), med 6090 bestått og 99 hoppet over i jobben `pytest`.

### Story 2.11: Lista leses fra basen

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 6 og 10).*

Som **gruppe**, vil vi at hentingen og sidene leser lista fra basen, så den kan
byttes uten at koden endres.

**Oppfyller:** FR-412, FR-409 (tillegget), NFR-01 (tillegget) · **Begrenses av:**
`AD-3`, `AD-7`, `AD-10`, `AD-16`, `AD-21` (endret, punkt 4.3)

**Kontroll — hva testen ser etter:**
- `aksje` får når aksjen kom inn i lista og når den gikk ut, med ny migrasjon
  (`AD-16`). De 15 som står i dag, får datoen for den første raden sin
- Hentekommandoen henter aksjene som er i lista, og kvotesjekken fra 2.3 regner
  med antallet pluss indeksen
- En aksje som er tatt ut, hentes ikke, og vurderingene og kursene står (`AD-7`,
  `AD-21`). Aksjedetaljen viser den fortsatt med historikken
- En dag etter at aksjen gikk ut, gir «ikke i lista» i `tilstand`, ikke «ikke
  kjørt»
- `AKSJEUNIVERS` er lista appen starter med, og testen som holder `aksje` lik
  `AKSJEUNIVERS`, byttes mot en som holder de 15 i første migrasjon like
- Grenen bruker bare testbaser og rører aldri `data/db/ose.db`
- **Ville feilet hvis:** en aksje som ble tatt ut, mistet vurderingene sine, eller
  dagene etter ble talt som dager vi ikke kjørte

**Avhenger av:** 2.3, og 2.8 for indekskallet. **Én økt:** avgjøres i planen.

*Lagt til 2026-10-13, endringsforslaget 13.10 (N3, svar 24), godkjent av Marian kl. 12:46:*
- En aksje som kommer inn i lista, får en av de 13 bransjene i `designregler.md` §4, i feltet `sektor`
- **Ville feilet hvis:** en aksje kunne komme inn uten bransje, eller med en som ikke er blant de 13

*Avgjort 2026-11-08 kl. 11:41 og 11:43 (gruppens svar):* story 2.11 og 2.12 bygges i dag, så appen kan følge så mange aksjer som mulig. Rådet foreslo å vente til etter innleveringen. Kl. 11:43: brukeren velger blant alle aksjene på Oslo Børs og følger opptil 18, som rådet anbefalte, og storyene flettes i kveld etter kl. 23:50. Rådet foreslo fredag. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 11:57 (gruppens svar):* å bytte aksjer (2.12) tas i bruk fra mandag 09.11. Rådet foreslo etter tellingen for 10.4. Brukeren velger bransjen, «Ollama i dag», og prøvekjøringer på `data/db/ose.db` skjer med `mode=ro`. Rådet anbefalte alle tre. Regel 22 i `CLAUDE.md`, som sier at kjøringer på en gren aldri rører `data/db/ose.db`, er ikke endret med svaret. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 21:35 (gruppens svar):* forslagene i spørsmål 1–7 i spesifikasjonen 2.11 (`spec-2-11-lista-leses-fra-basen.md`) er godtatt. Spørsmål 6: en aksje som kommer inn igjen, får `ut` nullstilt, og en egen tabell med periodene venter til det trengs. Spørsmål 7: hentingen går videre med de 15 når basen ikke kan leses, som før 2.11. Storyen flettes i kveld. Rådet anbefalte alt. Svaret er ført etter instruksjonen kl. 21:47 i `docs/ai-prompts/2026-11-08.md`.

### Story 2.12: Velge og bytte aksjer

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 6 og 10).*

Som **bruker**, vil jeg velge opptil 18 aksjer selv og bytte underveis, så appen
følger aksjene jeg bryr meg om.

**Oppfyller:** FR-412, rad 6 og 10 · **Begrenses av:** NFR-01, NFR-06, `AD-3`,
`AD-10`, `AD-13`, `AD-21`

**Kontroll — hva testen ser etter:**
- Siden viser «x av 18 aksjer», og en nittende avvises med en forklaring
- Webserveren skriver bare ønsket om endring, i en egen tabell. Hentekommandoen
  tar ønsket i bruk ved neste henting og er fortsatt eneste skriver av kurser og
  vurderinger (`AD-3`). Webserveren henter aldri (`AD-10`)
- En ticker som ikke gir rader ved hentingen, tas ikke inn, og utskriften sier det
- Står omsetningen målt fra før (2.13), vises den før brukeren velger. Er den
  under det de 15 ble målt på, merkes aksjen «Utenfor målingen» i grått overalt
- Ingen forslag fra KI om hvilke aksjer man bør følge (NFR-06)
- **Ville feilet hvis:** et valg i nettsiden startet et API-kall, eller lista
  kunne få 19 aksjer

**Avhenger av:** 2.11. **Én økt:** avgjøres i planen.

*Lagt til 2026-10-13, endringsforslaget 13.10 (N3, svar 11 og 24), godkjent av Marian kl. 12:46:*
- En aksje som velges, får en av de 13 bransjene, og det brukeren ser, heter «bransje»
- Oversikten får delen «Dine egne aksjer» for aksjene brukeren har valgt selv (8.0e). Hva «egen» betyr, avgjøres i planen, som før
- **Ville feilet hvis:** en valgt aksje sto uten bransje, eller sto under «Øvrige aksjer» i stedet for «Dine egne aksjer»

*Lagt til 2026-10-16 (gruppens beslutning kl. 11:46, instruksjonen kl. 15:59):* demoen skal være mest mulig lik den ekte versjonen. Der demoen ikke kan gjøre det samme, fordi den ikke henter (FR-411), forklarer en boks hvordan det er i den ekte versjonen, gjerne med et bilde som blir stort ved klikk, trykk eller tastatur, ikke bare når musa holdes over. Bildet kan vise hele siden, for eksempel «Min liste» i den ekte versjonen, men lages fra testdata, aldri med ekte kurser (regelen 25.09 under story 3.3 i `epics.md`). For 2.12 betyr det noen ekstra oppdiktede selskaper i demobasen som kan velges, og at valget, «x av 18» og «Dine egne aksjer» virker likt i begge versjonene. Detaljene avgjøres i planen for 2.12.

*Avgjort 2026-10-16, gruppens beslutning kl. 21:49:* demoen viser alle 10 fargekombinasjonene av de tre sjekkene på siste dag, fra 3 grønne til 3 grå, og en test krever dem. De to aksjene som viser en grunn i stedet for en vurdering (`NYLIG_NOTERT` og `UTEN_KURSER` i `src/demo.py`), blir stående. Det bygges lørdag 17.10 etter PR 1 og PR 2 for hovedindeksen, fordi PR 1 også endrer demobasen.

*Avgjort 2026-10-21 kl. 16:47 (gruppens svar):* taket er 18 aksjer fordi 18 aksjer og hovedindeksen er 19 kall, og ett kall holdes igjen til et nytt forsøk samme kveld, til sammen de 20 i gratisnivået hos EODHD (docstringen i `src/fetch_prices.py`). Med ett kall igjen kan bare én aksje som feiler, prøves på nytt samme kveld; feiler flere, mangler de den dagen, og hullet tas av 2.4. Taket heves ikke uten en betalt konto eller en ny avgjørelse.

*Avgjort 2026-10-21 kl. 18:38 (gruppens svar):* de 20 kallene i døgnet hos EODHD er fordelt slik: 1 til hovedindeksen, 15 til de 15 aksjene, 3 holdt av til egne aksjer (story 2.12, taket på 18) og 1 i reserve, til et nytt forsøk hvis noe feiler eller til noe annet som trenger et kall. Brukes reserven til noe annet, er det ikke kall igjen til et nytt forsøk den kvelden. Til 2.12 er bygget, kan de 3 brukes til nye forsøk, som hentingen gjør i dag (`kall_til_nye_forsoek` i `src/fetch_prices.py`, som gir 4 med 15 aksjer og indeksen: de 3 og reserven). Taket på 18 står i linja kl. 16:47 over.

*Avgjort 2026-10-21 kl. 22:51 (gruppens svar):* rekkefølgen er 10.7 (egne nøkler), så README-rettingen etter gjennomgangen av demoen 21.10, så 2.12. README-rettingen står ikke som egen story i repoet ennå.

*Avgjort 2026-10-22 kl. 00:09 (gruppens svar):* rekkefølgen er 10.7 (egne nøkler), README-rettingen, 8.6 (børsometeret), så 2.12. Det endrer rekkefølgen 2026-10-21 kl. 22:51, der 2.12 kom rett etter README-rettingen. 8.6 er fortsatt «Ekstra, hvis tiden rekker» (svaret 19.10 kl. 15:43) og flettes bare ferdig og grønt (svaret 19.10 kl. 14:48). Flettes den før den nye promptversjonen, kan børsometeret komme med i grunnlaget fra den (avgjørelsene 2026-10-21 kl. 22:57 og 23:51). Story 8.6 sier at den avhenger av 8.17 for periodene; hvordan 8.6 bygges før 8.17, avgjøres i spesifikasjonen. Gruppen meldte kl. 00:07 at børsometeret mangler i appen (U70 i `docs/ux-logg.md`).

*Avgjort 2026-10-22 kl. 16:07 (gruppens svar):* de 4 kallene som er igjen av dagskvoten 22.10 i GMT, de 3 som er holdt av til egne aksjer og reserven (avgjort 21.10 kl. 18:38), går i kveld til oppslagene i `malinger.md` §40: lista over aksjene på Oslo Børs, en ticker som ikke finnes, og ett år for NEL og STB. Det erstatter svaret kl. 16:06 om NOD, NEL, SUBC og STB, fordi de fire alt er målt i §15, §16 og §28.

*Lagt til 2026-10-23 (gruppens opplysning i instruksjonen 23.10 kl. 22:23):* det var rådet i chatten som selv fant, kl. 16:07 og før kallene, at de fire aksjene i svaret kl. 16:06 alt var målt.

*Lagt til 2026-10-22 kl. 22:53 (målingen etter gruppens svar 22.10 kl. 16:07, `malinger.md` §40):* lista over aksjene på Oslo Børs (`exchange-symbol-list/OL`) koster 1 kall og har 304 rader, 297 av dem «Common Stock», med alle de 15, men med navnene i juridisk form («Equinor ASA», «DnB ASA», «Var Energi ASA»). En ticker som ikke finnes, gir HTTP 404 og koster et kall. NEL og STB har 250 rader til 2026-10-22, med median omsetning de siste tre månedene på 3,9 og 96,6 MNOK. Bonuskvoten er ikke brukt.

*Avgjort 2026-10-22 kl. 23:14 (gruppens svar):* i 2.12 velger brukeren aksjer bare fra lista over aksjene på Oslo Børs (`malinger.md` §40). Hentekommandoen henter lista med 1 kall, sjelden og med reservekallet, og lagrer den i basen, og siden viser bare tickere som står i lista. Webserveren henter aldri (AD-10). Da kan en ticker som ikke finnes, aldri koste et kall, som den gjorde i §40. Kontrollpunktet om en ticker som ikke gir rader ved hentingen, står som vern.

*Avgjort 2026-10-23 kl. 11:56 (gruppens svar):* a) kallene som er igjen etter hentingen i kveld, går til de fire første «Common Stock» i lista fra §40 i `malinger.md`, i rekkefølgen der, som ikke står i rangeringen i §36 (§41). §41 finnes ikke ennå i `malinger.md` (slått opp kl. 14:44); den skrives med målingen. Svaret er a) i avgjørelsen under «Prioritering».

*Lagt til 2026-10-23 kl. 22:07 (målingen etter gruppens svar 23.10 kl. 11:56, `malinger.md` §41):* de fire første «Common Stock» i lista fra §40 som ikke var rangert, 2020 Bulkers (2020), 5Th Planet Games (5PG), Aasen Sparebank (AASB) og Arctic Bioscience (ABS), har median omsetning på 0,9, 0,1, 0,0 og 0,0 MNOK og plass 130, 150, 165 og 164 av 166. Ingen er over 25 MNOK. Lista står alfabetisk, så de fire er de første i alfabetet. Kallene var de 4 som var igjen av dagskvoten 23.10 etter hentingen, og bonuskvoten er ikke brukt.

*Avgjort 2026-10-24 kl. 10:00 (gruppens svar):* dagens 20 kall, hele dagskvoten 24.10 i GMT på en dag uten henting, går til `malinger.md` §42: de neste 20 med typen «Common Stock» i lista fra §40 som ikke er rangert, valgt som i §41, i rekkefølgen i svaret og uten de som står i rangeringen i §41. Bonuskvoten brukes ikke.

*Lagt til 2026-10-24 kl. 10:16 (målingen etter gruppens svar 24.10 kl. 10:00, `malinger.md` §42):* de neste 20 «Common Stock» i lista fra §40 som ikke var rangert, plass 6–59 i lista, fra Aqua Bio Technology (ABTEC) til Cavendish Hydrogen (CAVEN), ga alle 67 rader. Den høyeste medianen er 1,1 MNOK (Arribatec Solutions, ARR, plass 128 av 186), 11 har 0,0 MNOK avrundet, og ingen er over 25 MNOK; 37 av 186 er fortsatt over 32 MNOK og 41 over 25 MNOK. Lista står alfabetisk, så de 20 er de neste i alfabetet. Kallene var alle de 20 i dagskvoten 24.10, og bonuskvoten er ikke brukt. De lokale råfilene gir rekkefølgen SNI, PLT, WWI på 8,3 MNOK, ikke den i §35–§41; det står som åpent punkt i §42.

*Avgjort 2026-10-24 kl. 11:08 (gruppens svar):* PLT og WWI bytter plass i «Alle 186, rangert» i §42 i `malinger.md`, så plass 72–74 er SNI, PLT, WWI, rekkefølgen den uavrundede medianen gir regnet fra de lokale råfilene (det åpne punktet i §42). §35 og §42 har hver fått en Rettet-linje om at råfilene for SNI og WWI finnes.

*Avgjort 2026-10-25 kl. 21:48 (gruppens svar):* dagens 20 kall, hele dagskvoten 25.10 i GMT på en dag uten henting, går til målingen: de neste 20 med typen «Common Stock» i lista fra §40 som ikke er rangert, valgt som i §42, etter CAVEN i rekkefølgen i svaret. Bonuskvoten brukes ikke.

*Lagt til 2026-10-25 kl. 23:40 (målingen etter gruppens svar 25.10 kl. 21:48, `malinger.md` §50):* de neste 20 «Common Stock» i lista fra §40 som ikke var rangert, plass 62–101 i lista, fra CodeLab Capital (CODE) til Goodtech (GOD), er målt med de 20 kallene i dagskvoten 25.10 i GMT. Alle 20 ga rader, og bonuskvoten er ikke brukt. Den høyeste medianen er 1,9 MNOK (DELIA, plass 122 av 206), og ingen er over 25 MNOK. ELOO har bare 14 handelsdager i vinduet, og hvorfor står åpent. Alle 206 er rangert i §50.

*Avgjort 2026-10-26 kl. 22:22 (gruppens svar):* kallene som er igjen 26.10 i GMT etter kveldshentingen, går til målingen: de neste med typen «Common Stock» i lista fra §40 som ikke er rangert, valgt som i §50, etter GOD. Bonuskvoten brukes ikke.

*Lagt til 2026-10-26 kl. 23:09 (målingen etter gruppens svar 26.10 kl. 22:22, `malinger.md` §51):* de 4 neste «Common Stock» i lista fra §40 som ikke var rangert, plass 102–108 i lista, GOLD ROAD INTL (GOLDR), Grong Sparebank (GRONG), Gyldendal (GYL) og HAV Group (HAV), er målt med de 4 kallene som var igjen i dagskvoten 26.10 i GMT etter kveldshentingen. Alle 4 ga rader, og bonuskvoten er ikke brukt. Den høyeste medianen er 0,8 MNOK (GOLDR, plass 136 av 210), og ingen er over 25 MNOK. Plassen hver av dem får i rangeringen fra §50, står i §51.

*Avgjort 2026-10-28 kl. 07:23 (gruppens svar):* hver børsdag går kallene som er igjen etter kveldshentingen, til målingen av de neste med typen «Common Stock» i lista fra §40 som ikke er rangert, valgt som i §50 og §51, til lista er rangert. Nye forsøk går først (2.3b), og bonuskvoten brukes aldri. 27.10 ble kallene ikke brukt (dagsfila 28.10). 28.10: de neste etter HAV. Svaret står i repoet bare i instruksjonen kl. 22:15 i dagsfila 28.10.

*Lagt til 2026-10-28 kl. 22:19 (målingen etter gruppens svar 28.10 kl. 07:23, `malinger.md` §52):* de 4 neste «Common Stock» i lista fra §40 som ikke var rangert, plass 109–113 i lista, Havila Shipping (HAVI), Hofseth Biocare (HBC), Huddly (HDLY) og Hermana Holding (HERMA), er målt med de 4 kallene som var igjen i dagskvoten 28.10 i GMT etter kveldshentingen. HELG (112) var alt rangert. Alle 4 ga rader, og bonuskvoten er ikke brukt. Den høyeste medianen er 0,1 MNOK (HDLY, plass 172 av 214), og ingen er over 25 MNOK. 83 «Common Stock» i lista er ennå ikke rangert.

*Avgjort 2026-11-08 kl. 11:41 og 11:43 (gruppens svar):* story 2.11 og 2.12 bygges i dag, så appen kan følge så mange aksjer som mulig. Rådet foreslo å vente til etter innleveringen. Kl. 11:43: brukeren velger blant alle aksjene på Oslo Børs og følger opptil 18, som rådet anbefalte, og storyene flettes i kveld etter kl. 23:50. Rådet foreslo fredag. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 11:57 (gruppens svar):* å bytte aksjer (2.12) tas i bruk fra mandag 09.11. Rådet foreslo etter tellingen for 10.4. Brukeren velger bransjen, «Ollama i dag», og prøvekjøringer på `data/db/ose.db` skjer med `mode=ro`. Rådet anbefalte alle tre. Regel 22 i `CLAUDE.md`, som sier at kjøringer på en gren aldri rører `data/db/ose.db`, er ikke endret med svaret. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 12:39 (gruppens svar):* egne aksjer bygges som i designforslaget, og Innstillinger har bare hjelpen og KI-teksten. Rådet anbefalte det. Rådets utdrag fra designtavla står i `designutdrag-2026-11-08.md`. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 21:35 (gruppens svar):* forslagene i spørsmål 1–11 i spesifikasjonen 2.12 (`spec-2-12-velge-og-bytte-aksjer.md`) er godtatt, og storyen flettes i kveld, etter 2.11. Rådet anbefalte alt. Svaret er ført etter instruksjonen kl. 21:47 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-09 kl. 10:23 (gruppens svar):* 2.12, 8.10 og 8.10b squash-flettes samlet fra PR #126 kl. 23:50, og PR #124 lukkes som tatt med. Rådet anbefalte det. Webserveren migrerer basen når den startes, og skriver også ønskene (regel 22). Rådet anbefalte at `--les-boerslista` migrerer først tirsdag. Svaret er ført etter instruksjonen kl. 10:28 i `docs/ai-prompts/2026-11-09.md`.

### Story 2.13: Kommandoen som måler omsetning

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 13).*

Som **gruppe**, vil vi måle omsetningen for nye aksjer med kallene som er til
overs, så lista kan vise den før noen velger en aksje.

**Oppfyller:** FR-413 · **Begrenses av:** NFR-01, `AD-2`, `AD-6`, `AD-10`,
`AD-16`

**Kontroll — hva testen ser etter:**
- Tallet og datoen lagres i en egen tabell, med ny migrasjon (`AD-16`). Rådata
  skrives til `data/raa/` (`AD-6`) og committes aldri (regel 10)
- Kommandoen nekter når dagens henting ikke er gjort eller har feilet, og bruker
  da 0 kall
- Den leser `/api/user` før første kall, sier hvor mange kall den vil bruke, og
  lar 2 stå igjen, med mindre alle er bedt om
- Den bruker aldri bonuskvoten: står `extraLimit` lavere etter første kall,
  stopper den
- OBX først, så resten, og en aksje målt de siste 3 månedene måles ikke på nytt
- Kommandoen er en del av hentekommandoen, som et eget valg, så Dockerfilen i
  3.1 fortsatt har to innganger. Planen avgjør navnet (`allow_abbrev=False`)
- **Ville feilet hvis:** målingen kunne startes fra nettsiden, eller tok et kall
  fra bonuskvoten

**Avhenger av:** 2.3 og 2.8. **Én økt:** ja.

*Avgjort 2026-10-28 kl. 22:17 (gruppens svar):* a) 2.13 bygges i natt, og 8.17a tas senere. b) Jobben fra 2.3d kjører målingen etter hentingen med alle kallene som er igjen den dagen i GMT, også på dager børsen er stengt. Hentingen og nye forsøk får kallene først, og bonuskvoten brukes aldri. c) Når hele lista er målt, måles de eldste målingene på nytt først. Det går foran «etter 3 måneder» og «lar 2 stå igjen» i FR-413.

*Svar 2026-12-06 kl. 22:57 (gruppens svar, rådet anbefalte det), story 2.20:* fra og med 2.20 gjelder «de som aldri er målt, først» fra c) ikke foran gruppa i helgen. Lørdag og søndag går gruppa på 20, de mest omsatte utenfor lista, foran aksjer som aldri er målt; resten av uka gjelder «aldri målt først» som før. Gruppen lot det stå som bygget (spørsmål 5 i [`spec-2-20-loerdagsmaalingen.md`](../implementation-artifacts/spec-2-20-loerdagsmaalingen.md)), og funnet L1 i gjennomgangen står som lavt. `test_vinduet_staar_ved_hvert_tall` i `tests/test_omsetning.py` venter derfor en lørdag raden for den første i gruppa.

*Avgjort 2026-10-28 kl. 23:19 (gruppens svar), om «Åpent» i spesifikasjonen:* a) Gårsdagens dato godtas før første kall og leses som 0 brukt i dag, som i hentingen (regel 15). Etter hvert kall må datoen være dagens. b) Vinduet er tre måneder bakover fra børsdagen (FR-413) og står ved hvert tall. c) Ingen lås, som for hentingen kl. 11:34: vi kjører ikke noe for hånd mens jobben går. d) Mangler én av de 15 kursen, går målingen kl. 23:45 med kallene som er igjen. Nye forsøk får fortsatt kallene først.

*Avgjort 2026-10-28 kl. 23:22 (gruppens svar):* e) 2.13 flettes torsdag 29.10 kl. 23:50, etter jobbens siste kjøring og før midnatt, så jobben fredag kjører den nye koden. Rekker det ikke før 23:59, flettes det ikke den kvelden.

*Avgjort 2026-10-28 kl. 23:36 (gruppens svar):* f) Kallene som er igjen torsdag, brukes av målingen for hånd rett etter flettingen, før midnatt. g) Målingene fra tabellen føres i `malinger.md` som en ny § hver søndag, med vinduet ved hvert tall, plassen i rangeringen og radene med feil, og rader med et annet vindu enn §50–§52 i egen tabell.

*Avgjort 2026-10-29 kl. 09:20 (gruppens svar):* a) Fra kl. 23:45 går målingen uansett hvor mange av de 15 som mangler kursen, også når alle mangler. Nye forsøk i samme kjøring får fortsatt kallene først, og i helga går målingen selv om fredagen feilet. b) Starter målingen etter midnatt i Oslo, venter den som nå. Hentingen gjør ingen nye kall fra 23:50, så det skjer sjelden, og i verste fall går noen kall tapt den kvelden.

*Lagt til 2026-10-29 (flettingen):* 2.13 er flettet i `676fbc8` (#105) kl. 23:50:38, etter jobbens siste kjøring kl. 23:45:00 (Ready med resultat 0 kl. 23:50:15), med CI 40966838852 grønn på `0f746e2`. Basen ble kopiert til `data/db/ose-foer-2-13-2026-10-29.db` først. Målingen for hånd (svaret kl. 23:36, f) gikk kl. 23:50:50–23:51:03 med 4 kall, for HGSB, HKY, HPUR og HSPG, og la 4 rader i `omsetning`. Basen har nå versjon 8, kvoten gikk fra 16 til 20 brukt 29.10 i GMT, og `extraLimit` er 463 før og etter.

*Avgjort 2026-10-30 kl. 10:45 (gruppens svar):* d) Tellingen i §5 i `docs/kvalitetssikring.md` står som ført: 56 rader, 29 rettet, 9 avvist og 8 utsatt, og de 10 radene som ikke står i noen kolonne, er forklart i linja fra 29.10 under tabellen.

*Lagt til 2026-11-03:* den første ukas § er skrevet: §53 i `malinger.md`, med de 48 radene i `omsetning` fra 29.10 til 01.11 (svaret 28.10 kl. 23:36, g), i `2abc02c4`. Alle 48 har et annet vindu enn §50–§52, og 0 har feil. `tests/test_omsetning.py` leser nå hver § fram til neste «## », så en ny § ikke telles med (`58382ffb`, svaret 03.11 kl. 00:40). De 4 radene fra 02.11 hører til neste §.

*Avgjort 2026-11-10 kl. 13:48 (gruppens svar):* aksjene i børslista som mangler en måling av omsetningen, måles én gang i natt med bonuskvoten, med et tak så minst 200 kall blir igjen i den. Det endrer regelen om at målingen aldri bruker bonuskvoten (beslutningen 08.10 kl. 08:06), bare for denne kjøringen. Rådet anbefalte det. Bygget som story 2.13b, med valget `--med-bonuskvoten` (`spec-2-13b-maal-alle-med-bonuskvoten.md`).

*Avgjort 2026-11-10 kl. 16:31 (gruppens svar):* 1) «Mangler en måling» betyr ingen rad i tabellen `omsetning`. De 214 i malinger.md ble målt i planleggingen, men tallene ligger ikke i basen. Rekkefølgen er som før. 2) Aksjene i appens liste er ikke med, som i `rekkefoelge()`, fordi appen regner omsetningen deres av kursene (8.11b). Rådet anbefalte begge.

*Avgjort 2026-11-10 kl. 17:42 (gruppens svar):* alle de elleve forslagene i spesifikasjonen for 2.13b er godtatt, også 9–11 slik de er bygget: med valget gjelder børsdagen før når målingen startes før kl. 06:00, tre kall på rad som feiler uten 404 stopper den, og det er ingen lås mot jobben. ECH1, ECH2 og ECH3 er lukket som avgjort av gruppen, med graden urørt (regel 25). Rådet anbefalte det.

*Lagt til 2026-11-10 (flettingen):* 2.13b er flettet med PR #137 i `178107d9` kl. 21:10:39, låst til head-en `7d61de0e`, med CI 42891875216 grønn. Kjøringen i natt føres i `docs/ai-prompts/2026-11-10.md`.

*Avgjort 2026-11-22 kl. 11:29 (gruppens svar):* jobben bruker alle kallene som er igjen den dagen i GMT, og ingen står i reserve. «lar 2 stå igjen, med mindre alle er bedt om» i kontrollen over gjelder ikke jobben, som svaret 28.10 kl. 22:17 (c) alt sa. Det er slik koden gjør (`plan[:igjen]` i `src/omsetning.py`), og slik FR-413 sier. Rådet anbefalte det. Ført etter instruksjonen kl. 11:33 i `docs/ai-prompts/2026-11-22.md`.

### Story 2.14: Eks.datoer føres inn for hånd

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 12, Marians beslutning kl. 08:06).*

Som **gruppe**, vil vi føre inn kommende eks.datoer fra selskapenes egne sider,
så appen kan vise dem uten en kilde vi ikke har.

**Oppfyller:** FR-414 · **Begrenses av:** NFR-08, `AD-3`, `AD-6`, `AD-10`,
`AD-16`, regel 16

**Kontroll — hva testen ser etter:**
- En egen tabell, med ny migrasjon (`AD-16`): symbol, eks.dato, datoen den ble
  sjekket og hvor den ble lest
- Kommandoen tar inn én dato for ett symbol, og nekter et symbol der vilkårene
  for nettstedet ikke er ført i `docs/kilder-og-rettigheter.md`
- Kommandoen gjør ingen nettkall, og webserveren skriver ikke tabellen
- Ingen eks.dato står i en sporet fil (regel 16)
- En ny sjekk av samme dato oppdaterer datoen den ble sjekket, og en flyttet dato
  erstatter den gamle
- **Ville feilet hvis:** programmet hentet en side fra et selskap, eller en dato
  kunne føres inn uten dato for sjekken

**Avhenger av:** 2.3. Vilkårene leses før første dato. **Én økt:** ja.

*Lagt til 2026-11-24 (instruksjonen kl. 13:02 i `docs/ai-prompts/2026-11-24.md`, gruppens svar kl. 13:05):* storyen bygges nå, på egen gren, med `0016_eksdato.sql` og kommandoen `src/eksdato.py`. PR-en åpnes, men flettes ikke før brukertest 2 er gjort. Rådet anbefalte det, fordi migreringen endrer den ekte databasen. Gruppen fører selv vilkårene for nettstedene i `docs/kilder-og-rettigheter.md`. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-2-14-eksdatoer.md`.

---

*Lagt til 2026-11-30:* 2.14 er flettet. PR #180 er squash-flettet i `7aae61e3` 30.11 kl. 16:06, låst til head-en `2594659a` (main flettet inn i grenen), etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md` og gruppens svar 26.11 kl. 22:22: PR-en flettes før brukertest 2. Gruppen tok en ny kopi av databasen 30.11 før instruksjonen. CI var grønn i alle fire jobbene (run 46443456645), med 6324 bestått og 101 hoppet over i jobben `pytest`. AA1 (middels) er lukket med den daterte linja i regel 22 i `CLAUDE.md` og under AD-3. Migreringen `0016_eksdato.sql` når den ekte basen tidligst ved neste start av den ekte versjonen, eller med kveldsjobben 01.12, som er første kjøring med en commit fra etter flettingen. Kommandoen er ikke kjørt mot den ekte basen, og ingen dato er ført.

### Story 2.16: Børskalenderen for alle år

*Lagt til 2026-11-07, etter instruksjonen kl. 13:35 i `docs/ai-prompts/2026-11-07.md`.* Nummeret 2.15 er gitt til «Utbytte fra EODHD» i endringsforslaget 13.10 (N1), så denne storyen får 2.16. Storyen gjelder punkt 25 i PRD-en: i dag dekker kalenderen i `src/boersdag.py` bare årene i `DEKKEDE_AAR`. Storyen har foreløpig bare gruppens svar, og resten skrives med spesifikasjonen.

*Avgjort 2026-11-07 kl. 11:05 (gruppens svar):* appen regner ut de stengte hverdagene for hvert år etter reglene Oslo Børs følger: 1. januar, skjærtorsdag, langfredag, 2. påskedag, 1. mai, 17. mai, Kristi himmelfartsdag, 2. pinsedag, julaften, 1. og 2. juledag og nyttårsaften, med påsken regnet ut. Listene for 2026 og 2027 blir tester regelen må stemme med. Ingen henting og ingen API-kall. Rådet anbefalte det.

*Sjekket 2026-11-07 kl. 11:10 (gruppens svar):* Euronexts kalender for 2027 (IF261106CADE, 06.11.2026), lastet ned for hånd, lest ut av rådet og sjekket av gruppen: stengt 2027-01-01, 03-25, 03-26, 03-29, 05-06, 05-17, 12-24 og 12-31, og 2027-03-24 er halv handelsdag og regnes som børsdag.

*Svar 2026-11-07 kl. 15:34 (gruppens svar):* forslagene i spørsmål 1–4 under «Spørsmål til gruppen før flettingen» i `spec-2-16-boerskalenderen-for-alle-aar.md` er godtatt: 1) kalenderen dekker 2026 og hvert år etter, og 2025 står utenfor, som avgjort 30.10 kl. 10:45; svaret kl. 11:05 gjaldt årene framover; 2) for en dag utenfor kalenderen står «utenfor børskalenderen, som begynner i 2026», og «ikke vurdert» står som før (spørsmål 18 i 8.20); 3) `Lyttere` i `start/start.ps1` spør først som før, så `Get-NetTCPConnection` uten tilstand etter raden med fjernport 0, og så netstat, fordi netstat alene så lytteren 0 og 4 av 30 ganger; 4) ingen øvre grense og ingen ny kontroll av klokka, og risikoen ved en klokke langt fram i tid er godtatt (BH1, ECH1). Rådet anbefalte alle fire. Svaret er ført etter instruksjonen kl. 15:37 i `docs/ai-prompts/2026-11-07.md`.

*Ferdig 2026-11-07 kl. 15:43:* PR #117 er squash-flettet i `a1c67c1a`, låst til head-en `20571270` (spesifikasjonen [`spec-2-16-boerskalenderen-for-alle-aar.md`](../implementation-artifacts/spec-2-16-boerskalenderen-for-alle-aar.md)). Kalenderen regner ut de stengte hverdagene for 2026 og hvert år etter, `DEKKEDE_AAR` og `STENGT` er borte, 8.20c (U75, U76, U100 og U101) er med, og `start.ps1` finner lytteren på port 8000 også når Windows melder feil tilstand. CI var grønn på head-en (run 42382704962) og på flettecommiten (run 42382919357). Hele settet alene på grenen før den siste kodecommiten `c140e607`: 4387 bestått, 24 hoppet over og 0 feilet.

---

### Story 2.17: Signalet regnet i ettertid

*Lagt til 2026-11-14, etter instruksjonen kl. 16:57 og tillegg 1 kl. 16:58 i `docs/ai-prompts/2026-11-14.md`.* v1.1, etter gruppens svar 14.11 kl. 05:41–05:49; rådet anbefalte det. Spesifikasjonen er [`spec-2-17-signalet-regnet-i-ettertid.md`](../implementation-artifacts/spec-2-17-signalet-regnet-i-ettertid.md), med svarene, spørsmålene med forslag og kontrollisten.

Som **bruker** vil jeg se signalet også for en børsdag appen ikke vurderte samme
kveld, merket «i ettertid», så historikken ikke har hull der kursene finnes.

**Oppfyller:** FR-408, FR-409 · **Begrenses av:** `AD-7` (merknaden 2026-11-14),
`AD-3`, `AD-16`, `AD-17`, NFR-04, regel 16 og 22

**Kontroll — hva testen ser etter:**
- Til slutt i hver henting regnes signalet for hver børsdag med kurser og uten
  rad, for aksjene i lista, med nok kurser, bare med kursene til og med dagen
- Aldri inneværende børsdag, og en kveldsrad, også med grunn, overskrives aldri
- Radene har eget merke i basen, og en kommando regner dem på nytt eller sletter
  dem uten å røre en kveldsrad
- Ingen KI-tekst for dem, og KI-grunnlaget leser bare kveldsradene
- En feil stopper aldri kvelden, og utskriften har ingen kurser
- «i ettertid» med stiplet kant overalt der en tidligere dag vises med signal
- **Ville feilet hvis:** en kveldsrad ble endret, en dag fikk et signal regnet med
  kurser etter dagen, eller en rad i ettertid så ut som en kveldsrad

**Avhenger av:** 2.4, 2.5, 2.7b, 2.16. **Én økt:** nei.

*Lagt til 2026-11-14:* 2.17 er squash-flettet med PR #157 i `1fafddce` kl. 21:23, låst til head-en `2d489390`, etter tillegg 2 i `docs/ai-prompts/2026-11-14.md`. Gruppen godtok alle forslagene i spørsmål 1–19 kl. 21:07, også spørsmål 19 (BH1) som bygget. Avtrykket av kveldsradene rett før flettingen står under «Kontroll etter flettingen» i spesifikasjonen. Hele settet ble kjørt i CI (run 43636648065): 5854 bestått og 99 hoppet over i jobben `pytest`, og alle jobbene grønne.

*Lagt til 2026-11-15 (beskjeden fra rådet 15.11 kl. 22:58, med tallene fra gruppens kjøring; vinduet leste ikke `data/`):* første kjøring med 2.17 mot `data/db/ose.db`. Gruppen kjørte kveldsjobben uten nye kurser kl. 22:52 (Enable, Start og Disable). Før det tok gruppen en ny kopi av basen (`Get-FileHash` ga True) og avtrykket av kveldsradene med kommandoen i punkt 1: `665d4eff98e57820f399d874f233667388ca32470e25818741200da5124e4bf9` og 477 rader. Etter kjøringen: `LastTaskResult` er 0 og `State` er Disabled; avtrykket med datoen `2026-11-14` er det samme, med 477 rader; `skjema_versjon` har `(14, 0014_regnet.sql, 2026-11-15T21:53:02+00:00)`; `vurdering` har 3105 rader i ettertid og 477 kveldsrader; og loggen for 15.11 sier kl. 22:53:02 at signalet er regnet i ettertid for 3105 børsdager, for 18 aksjer. Kontrollen etter flettingen er tatt, utenom at kveldens rader har KI-tekst, som sjekkes etter kveldsjobben 16.11 (spesifikasjonen, «Kontroll etter flettingen»).

*Lagt til 2026-11-17 (beskjeden fra rådet 17.11 kl. 11:02, med tallene fra gruppens kjøring; vinduet leste ikke `data/`):* kontrollen etter første kveldsjobb med nye kurser, 16.11 kl. 22:15. Gruppen hentet tallene med `mode=ro` 17.11 kl. 10:53–10:58. `vurdering` har 18 kveldsrader for 2026-11-16, og siste kveldsdag er 2026-11-16. I `ki_logg` for dagen besto 17 aksjetekster og dagsteksten. Én aksjetekst (EQNR) ble stoppet av regel 1 i kontrollen og står med grunnen. Loggen sier 19 kall, 18 serier og 18 vurderinger kl. 22:16:32, og målingen brukte 1 kall. Kvoten etterpå var 20 av 20 med `extraLimit` 296, så bonuskvoten er ikke brukt. Loggen har én FEIL-linje, kl. 22:16:32, og innholdet er ikke vist. Punkt 2 er dermed tatt, også at kveldens rader har KI-tekst, som før. Det står under «Kontroll etter flettingen» i spesifikasjonen.

### Story 2.18: Setningen om KI-teksten for en dag i ettertid bare med KI på

*Lagt til 2026-11-16, etter steg 3 i instruksjonen kl. 09:52 i `docs/ai-prompts/2026-11-16.md`, gruppens svar kl. 09:51 på spørsmål 1 i 9.14 og svaret kl. 11:20 om forsiden:* rådet anbefalte det. Spesifikasjonen er [`spec-2-18-ki-setningen-i-ettertid.md`](../implementation-artifacts/spec-2-18-ki-setningen-i-ettertid.md).

Som **bruker** vil jeg at aksjesiden ikke sier noe om KI når KI-teksten er slått
av, heller ikke for en dag med signalet regnet i ettertid, så bryteren gjør det
den sier.

**Oppfyller:** FR-601 · **Begrenses av:** FR-602, FR-607, spørsmål 7 i 2.17

**Kontroll — hva testen ser etter:**
- Med KI av har «Signalet forklart» for en dag i ettertid ingen setning om KI-teksten, i begge versjonene
- Med KI på står setningen som før, og linja under datoen står begge gangene
- I PRD-en, ikke i en test: FR-601 har unntaket for forsiden, med bryteren og linja om at KI-teksten er slått av (svaret kl. 11:20)
- **Ville feilet hvis:** setningen sto med KI av, eller var borte med KI på

**Avhenger av:** 2.17, 9.14. **Én økt:** ja.

*Lagt til 2026-11-16:* 2.18 er squash-flettet med PR #161 i `05bc46e7` kl. 12:36, låst til head-en `b1fa8c50`, etter steg 3 i instruksjonen kl. 09:52 i `docs/ai-prompts/2026-11-16.md`, uten nytt ja. CI var grønn i alle jobbene (run 43858445935), med 5865 bestått og 99 hoppet over i jobben `pytest`. Alle de 18 bildene ble tatt på nytt og er byte for byte de samme, så ingen bilder er endret.

### Story 2.19: Høy og lav mot sluttkursen

*Lagt til 2026-11-19, etter gruppens svar kl. 18:47 på spørsmål 2 i 2.10 (ECH3 i gjennomgangen av 2.10), ført i `docs/ai-prompts/2026-11-19.md`:* rådet anbefalte å vente til aksjesiden viser tallene, men gruppen valgte nå. Spesifikasjonen er [`spec-2-19-hoey-og-lav-mot-slutt.md`](../implementation-artifacts/spec-2-19-hoey-og-lav-mot-slutt.md).

Som **bruker** vil jeg at høy og lav i basen bare står der de passer med
sluttkursen, så aksjesiden aldri kan vise en dag der sluttkursen ligger
utenfor dagens høyeste og laveste kurs.

**Oppfyller:** FR-203 (tillegget 2026-10-07) · **Begrenses av:** `AD-5`, `AD-15`, `AD-19`, ECH3 i 2.10

**Kontroll — hva testen ser etter:**
- En rad der lav er over sluttkursen, eller høy er under den, lagres uten høy og lav, som en rad som mangler dem
- Hentingen stopper ikke, og den sier hvor mange rader det gjaldt
- Ingen ny migrasjon og ingen nye kall. Grenen bruker bare testbaser og rører aldri `data/db/ose.db`
- **Ville feilet hvis:** en slik rad ble lagret med høy og lav, eller stoppet hentingen

**Avhenger av:** 2.10. **Én økt:** ja.

*Lagt til 2026-11-19:* 2.19 er squash-flettet med PR #172 i `690fea4c` kl. 20:04, låst til head-en `2532598b`, etter gruppens svar kl. 18:47, uten nytt ja. En rad der lav er over sluttkursen, eller høy er under den, lagres uten høy og lav, og linja for symbolet i hentingen sier hvor mange rader det gjaldt. Ingen ny migrasjon og ingen nye kall. CI var grønn i alle jobbene (run 44593291667), med 6124 bestått og 99 hoppet over i jobben `pytest`.


### Story 2.20: Aksjene utenfor lista har ferske kurser når de følges

*Lagt til 2026-11-22, etter instruksjonen kl. 11:33 i `docs/ai-prompts/2026-11-22.md` og gruppens svar 22.11 kl. 11:29; rådet anbefalte svarene.* Storyen er skrevet om etter funnene 21.11 i sesjonsloggen (`471ab16b`). Den første versjonen ble stoppet 21.11 kl. 22:22, fordi grunnlaget var feil. «Ekstra, hvis tiden rekker»: den bygges på egen gren etter kodegjennomgangen, og flettes bare ferdig og grønn.

Som **bruker** vil jeg at en aksje jeg begynner å følge, alt har kurser og
signal, så jeg ikke må vente til neste børsdag kl. 22.

**Oppfyller:** FR-416 · **Begrenses av:** NFR-01, `AD-6`, `AD-21`, ECH3 i 2.12

**Grunnlaget:**
- Målingen i 2.13 bruker alle kallene som er igjen, også i helgene, og har målt alle de 280 aksjene utenfor lista.
- Hvert kall henter tre måneder, men basen får bare omsetningen. Svaret står uendret som råfil i `data/raa/` og går ikke inn i basen (`AD-6`).
- Et ønske tas bare i bruk på selve børsdagen (ECH3 i 2.12), fordi lista er knyttet til hver børsdag.

**Kontroll — hva testen ser etter:**
- Målingen henter hele året per kall, til samme pris.
- Hver lørdag måles de 20 mest omsatte utenfor lista først. Resten måles som nå, eldste først.
- Kursene fra målingen lagres, så en aksje som følges, kan vise dem med en gang, med datoen de er fra.
- En aksje som følges en dag børsen er stengt, hentes samme kveld med ett av dagens kall. ECH3 står: aksjen kommer inn i lista neste børsdag, og lista for en dag som alt er hentet, endres ikke.
- Signalet for dagene før regnes i ettertid, som i 2.17.
- Hentingen og de nye forsøkene får kallene først, og målingen bruker resten, uten reserve. Bonuskvoten brukes aldri, og taket på 18 endres ikke.
- **Ville feilet hvis:** lista for en hentet børsdag ble endret, en aksje med kurser herfra sto som «Venter på henting», et kall tok fra bonuskvoten, eller målingen tok kall før hentingen og de nye forsøkene.

**Planen avgjør** hvordan kursene lagres innenfor `AD-6` og `AD-21`. *Lagt til ved føringen 22.11, etter sjekken mot koden (steg 1 i instruksjonen):* planen avgjør også hvordan signalet regnes for en aksje som ennå ikke er i lista, fordi 2.17 bare regner for aksjene i lista (`src/ettertid.py`), og hva som skjer med et ønske en dag børsen er stengt, når målingen alt har brukt dagens kall i en tidligere kjøring samme kveld.

**Avhenger av:** 2.3b, 2.3d, 2.12, 2.13 og 2.17.

*Lagt til 2026-12-01 (gruppens svar kl. 20:33):* storyen avgjøres etter brukertest 2. Velger gruppen å bygge den, må den være flettet senest tirsdag 08.12. Ellers droppes den i v1, og FR-416 blir stående som «senere». Rådet anbefalte å vente med den til etter innleveringen. Storyen er ikke startet.

*Lagt til 2026-12-06 (gruppens svar kl. 11:22, instruksjonen kl. 19:26 i `docs/ai-prompts/2026-12-06.md`):* av storyen bygges bare lørdagsmålingen av de mest omsatte utenfor lista. Rådet anbefalte å droppe hele 2.20 i v1, fordi den endrer kveldsjobben like før fristen. Gruppen valgte lørdagsmålingen. Gruppen spurte også om søndag. Rådet svarte at søndag gir de samme tallene som lørdag, fordi børsen er stengt begge dagene, så målingen gjøres én gang, på lørdag. Storyen må være flettet senest tirsdag 08.12, og første ekte lørdagsmåling blir da lørdag 12.12. Spesifikasjonen, med spørsmål til gruppen, er [`spec-2-20-loerdagsmaalingen.md`](../implementation-artifacts/spec-2-20-loerdagsmaalingen.md). Storyen er delt slik:

- **Bygges nå (2.20):** hver lørdag måles de mest omsatte utenfor lista først, og resten som nå, eldste først. Hentingen og de nye forsøkene får kallene først, og målingen bruker resten, uten reserve. Bonuskvoten brukes aldri, og taket på 18 endres ikke. Av «Ville feilet hvis» over gjelder da: et kall tok fra bonuskvoten, eller målingen tok kall før hentingen og de nye forsøkene.
- **Senere, under FR-416, ikke i v1:** målingen henter hele året per kall, og kursene fra den lagres, så en aksje som følges, kan vise dem med en gang. En aksje som følges en dag børsen er stengt, hentes samme kveld med ett av dagens kall, og signalet for dagene før regnes i ettertid. Punktene under «Planen avgjør» hører til denne delen.

*Lagt til 2026-12-06 kl. 20:59 (gruppens svar kl. 20:40 på de fire spørsmålene i spesifikasjonen, PR #196):* (1) Søndag er reserve for lørdagen: søndag måles gruppa bare hvis lørdagsmålingen ikke ble fullført. Rådet anbefalte det, og forslaget i spesifikasjonen var nei. Søndag gir de samme tallene, så ingen kall går til spille, og gruppen får to sjanser før innleveringen. (2) `prd.md` får én setning i FR-413 og én i FR-416 ved byggingen, ført i endringsloggen, og FR-416 står ellers som «senere»; rådet anbefalte det. (3) Gruppa er `KVOTE` aksjer. (4) MULTI og SCOIN får ingen unntak. Innleveringsfristen er tirsdag 15.12, som `docs/innlevering.md` sier, så første ekte lørdagsmåling, lørdag 12.12, er tre dager før, og søndag 13.12 er reserven.

*Bygget 2026-12-06 (grenen `story-2-20-loerdagsmaalingen`, PR #196, ikke flettet):* bare rekkefølgen i `src/omsetning.py` er endret, og bare lørdag og søndag etter datoen i Oslo når målingen starter. Gruppa er de `KVOTE` (`src/valg.py`) kandidatene med høyest median i sin siste rad i `omsetning` fra før helgen, som begynner lørdag kl. 00:00 i Oslo, så gruppa er den samme lørdag og søndag. Lørdagsmålingen er fullført når hver aksje i gruppa har en rad fra helgen, med eller uten `feil`. De i gruppa som mangler en slik rad, måles først, med høyest median først, og resten som før. Mandag til fredag, `--med-bonuskvoten`, vaktene mot kvoten, jobben, tabellen og malene er uendret, og det er ingen migrasjon. Loggen har lørdag og søndag én linje om gruppa, bare med antall. Testene er `tests/test_loerdagsmaalingen_2_20.py`, med falske svar fra EODHD. Lørdagsmålingen er ikke prøvd på ekte før lørdag 12.12; spesifikasjonen sier hvordan gruppen ser at den gikk.

*Lagt til 2026-12-07:* lørdagsmålingen i 2.20 er flettet. PR #196 er squash-flettet i `090d636a` mandag 07.12 kl. 01:15, låst til head-en `5bdae802` (main flettet inn i grenen tre ganger), etter instruksjonen 06.12 kl. 19:26 og gruppens svar kl. 11:22, 20:40 og 22:57 i `docs/ai-prompts/2026-12-06.md`. CI var grønn i alle fire jobbene (run 47720068649), med 7049 bestått og 101 hoppet over i jobben `pytest`. Bare rekkefølgen i `--maal-omsetning` er endret, og bare lørdag og søndag: gruppa på `KVOTE` aksjer med høyest omsetning utenfor lista måles først lørdag, og søndag er reserve for dem i gruppa som mangler en måling fra helgen. Antall kall styres som før av det `/api/user` sier er igjen, og vaktene mot bonuskvoten er urørt. Ingen migrering og ingen endring i `start/kveldshenting.ps1`. Gjennomgangen med fire roller hadde 2 på middels, som er rettet. Første ekte kjøring er lørdag 12.12, med søndag 13.12 som reserve; målingen er ikke prøvd på ekte før da. Storyen ble bygget av en egen byggeagent etter spesifikasjonen.

---

### Story 2.21: En aksje som tas ut og inn igjen, får dagen den kom inn igjen

*Lagt til 2026-11-24, etter instruksjonen kl. 13:02 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 12:57 på spørsmål 2 i 9.28:* ECH5 fra gjennomgangen av 9.28 rettes her. Rådet anbefalte å vente til etter brukertest 2, men gruppen valgte nå. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-2-21-ut-og-inn-igjen.md`.

Som **bruker som følger en aksje på nytt** vil jeg at appen regner aksjen som ny fra dagen den kom inn igjen, så den ikke tas ut før kursene er hentet, og statusen sier når de kommer.

**Oppfyller:** ECH5 i 9.28 (svaret 24.11 kl. 12:57), FR-412, FR-415 · **Begrenses av:** AD-7, AD-21, regel 22; ingen ny migrasjon

**Kontroll — hva testen ser etter:**
- En egen aksje uten kurser som tas ut og inn igjen, får `inn` lik dagen den kom inn igjen
- Den tas ikke ut før hentingen har forsøkt den på nytt, og statusen fra 9.28 regner fra den nye dagen
- En aksje med kurser beholder `inn`, så lista for dagene den har kurser for, er som før
- **Ville feilet hvis:** aksjen sto som «Hentet» uten kurser etter at den kom inn igjen, eller ble tatt ut før den var forsøkt hentet; testen feilet før rettingen

**Avhenger av:** 9.28, 2.12. **Én økt:** ja.

*Lagt til 2026-11-24 (gjennomgangen, AA2 og AA3):* bare en aksje uten en eneste kurs får ny dag. En aksje med kurser beholder `inn`, som gruppen avgjorde 08.11 kl. 21:35 (spørsmål 6 i 2.11): `ut` nullstilles, og en tabell med periodene venter til det trengs. Det står som spørsmål 1 i spesifikasjonen.

*Lagt til 2026-11-24:* 2.21 er flettet. PR #178 er squash-flettet i `e80d9227` kl. 14:42, låst til head-en `20cd316b`, uten nytt ja. CI var grønn i alle fire jobbene (run 45405266824), med 6231 bestått og 99 hoppet over i jobben `pytest`. Ingen migrering.

### Story 2.22: En egen kode når det eneste som mangler, er aksjer tatt inn etter kveldens henting

*Lagt til 2026-11-24, etter beskjeden kl. 14:31 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 14:29 på spørsmål 3 i 9.28:* kjøringen som tar inn en aksje uten kall, ender i dag med kode 1, så `LastTaskResult` for kveldsjobben kan stå som 1 en kveld der alt er i orden. Rådet anbefalte å vente til etter brukertest 2, men gruppen valgte nå. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-2-22-egen-kode-for-tatt-inn.md`.

Som **gruppe som leser resultatet av kveldsjobben** vil vi at en kveld der alt er i orden, ikke ender med kode 1, så 1 fortsatt betyr at noe som skulle vært hentet, mangler.

**Oppfyller:** spørsmål 3 i 9.28 (svaret 24.11 kl. 14:29), FR-412 · **Begrenses av:** NFR-01, AD-6, AD-7, regel 22; ingen ny migrasjon

**Kontroll — hva testen ser etter:**
- En kjøring der det eneste som mangler, er aksjer tatt inn etter kveldens henting uten kall igjen, ender med en egen kode, 4, slik `KODE_BARE_INDEKSEN` (3) er for indeksen
- Mangler også en annen aksje eller indeksen, gjelder koden som gjaldt før
- Koden står i hjelpen, installasjonen og skriptet, med hva den betyr og at det er i orden
- **Ville feilet hvis:** kjøringen endte med 1 når bare en nylig inntatt aksje manglet, eller med 4 når noe som skulle vært hentet, manglet; testen feilet før rettingen

**Avhenger av:** 9.28, 2.21, 2.3b, 2.8. **Én økt:** ja.

*Lagt til 2026-11-24:* 2.22 er flettet. PR #179 er squash-flettet i `3f965546` kl. 16:25, låst til head-en `971e0149`, uten nytt ja. CI var grønn i alle fire jobbene (run 45423591264), med 6249 bestått og 101 hoppet over i jobben `pytest`. Etter gjennomgangen gir kode 4 seg bare når ingen forsøk i kveld har spurt EODHD om aksjen, hovedindeksen har børsdagen, og forsøket ikke ble avbrutt. Ingen migrering.

### Story 2.23: `--les-inn` tar også egne aksjer

*Lagt til 2026-11-24, etter instruksjonen kl. 21:54 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 21:47 på spørsmål 1 i `_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`; rådet anbefalte det.* G5 (B-BH1 og B-VG2, middels) fra kodegjennomgangen av v1. Storyen står i backlog og bygges **etter brukertest 2**, som den tredje av storyene derfra. Ingen kode er endret.

*Endret 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det, instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`):* brukertest 2 er utsatt, og storyen bygges og flettes **før brukertest 2**, ikke etter.

Som **bruker med en egen aksje** vil jeg at rådet «Les den inn uten kall» virker for aksjen min, så en råfil som alt er hentet, kan leses inn uten et nytt kall.

**Oppfyller:** G5 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47), FR-412 · **Begrenses av:** NFR-01, AD-6, AD-7, regel 22

**Funnet:** `--les-inn` avviser egne aksjer, fordi innlesingen bruker de 15 og ikke lista i basen. Ingen test leser inn en egen aksje.

**Kontroll — hva testen ser etter:**
- `--les-inn` leser inn en råfil for en egen aksje som står i lista i basen
- En aksje som ikke står i lista, avvises som før, og innlesingen gjør ingen kall
- **Ville feilet hvis:** innlesingen brukte de 15 i stedet for lista i basen; testen feiler før rettingen

**Avhenger av:** 2.11, 2.12. **Én økt:** ja.

*Lagt til 2026-11-30:* 2.23 er flettet. PR #184 er squash-flettet i `77e2d3c7` 30.11 kl. 17:27, låst til head-en `64aa9708`, etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`, steg 5. CI var grønn i alle fire jobbene (run 46459864367), med 6339 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen hadde 9 funn, alle lave: ingen funn på middels eller høy grad sto åpne. Ingen migrering. Koden når kveldsjobben først 01.12.

### Story 2.24: Et delvis svar erstatter ikke et helt år med kurser

*Lagt til 2026-11-24, etter instruksjonen kl. 21:54 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 21:47 på spørsmål 1 i `_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`; rådet anbefalte det.* G6 (B-ECH1, middels, kjent fra `deferred-work.md`) fra kodegjennomgangen av v1. Storyen står i backlog og bygges **etter brukertest 2**, som den fjerde av storyene derfra. Ingen kode er endret.

*Endret 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det, instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`):* brukertest 2 er utsatt, og storyen bygges og flettes **før brukertest 2**, ikke etter.

Som **bruker** vil jeg at kursene som alt er lagret, blir stående når EODHD svarer med bare en del av året, så signalet ikke regnes av for få børsdager.

**Oppfyller:** G6 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47), FR-406 · **Begrenses av:** AD-5, AD-6, AD-7, NFR-01, regel 22

**Funnet:** et delvis svar fra EODHD med dagens rad erstatter et helt år med kurser. Kravet om minst 175 børsdager (FR-406, AD-5) har ingen kontroll.

**Kontroll — hva testen ser etter:**
- Et svar med dagens rad og færre børsdager enn kravet erstatter ikke kursene som er lagret
- Utskriften sier hva som skjedde, uten kurser (regel 16)
- **Ville feilet hvis:** et delvis svar ble lagret over et helt år; testen feiler før rettingen

**Planen avgjør** hva som lagres av et delvis svar, og om en ny aksje uten kurser fra før kan ha færre børsdager.

**Avhenger av:** 2.2, 2.5. **Én økt:** ja.

*Lagt til 2026-11-30:* 2.24 er flettet. PR #185 er squash-flettet i `67d4e798` 30.11 kl. 21:14, låst til head-en `acdba96e` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46502443082), med 6401 bestått og 101 hoppet over i jobben `pytest`. Tillegget etter svaret (under 51 børsdager, og linja når et kort svar erstatter en lengre serie) ble gjennomgått av en ny leser, bare med lesing: 4 lave funn og ingen på middels eller høy grad. Av de fire på middels fra første gjennomgang er BH1, ECH1 og AA1 rettet, og BH2 står etter svaret: la det stå. Spørsmål 4 (hovedindeksen) står åpent. Ingen migrering. Koden når kveldsjobben først 01.12.

### Story 2.25: Tester for kallene underveis, byttet med full liste og tidsfristen mot Ollama

*Lagt til 2026-11-24, etter instruksjonen kl. 21:54 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 21:47 på spørsmål 1 i `_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`; rådet anbefalte det.* G8 (B-VG1), G10 (A-VG1) og G14 (D-VG2), alle middels og bare tester fra kodegjennomgangen av v1. Storyen står i backlog og bygges **etter brukertest 2**, som den siste av storyene derfra. Den står i Epic 2 fordi to av de tre testene gjelder hentingen og lista; G14 gjelder KI-teksten i Epic 10. Ingen kode er endret.

*Endret 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det, instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`):* brukertest 2 er utsatt, og storyen bygges og flettes **før brukertest 2**, ikke etter.

Som **gruppe** vil vi at tre regler koden alt følger, er låst av tester, så en senere endring ikke fjerner dem uten at noe feiler.

**Oppfyller:** G8, G10 og G14 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47) · **Begrenses av:** NFR-01, NFR-04, FR-412, AD-8, regel 22; ingen kode utenom testene

**Funnene:**
- G8: ingen test fanger det hvis et nytt forsøk slutter å stoppe når dagens kall er brukt underveis, så neste kall går fra bonuskvoten (NFR-01)
- G10: ingen test tar et bytte i bruk med full liste. Rekkefølgen «fjern før følg» i `ta_i_bruk` kan fjernes uten at en test feiler
- G14: tidsfristen på 10 s for sjekken av Ollama og oppslagene etter hver tekst er ikke låst av en test (NFR-04)

**Kontroll — hva testene ser etter:**
- Et nytt forsøk stopper når dagens kall er brukt underveis, og tar ikke fra bonuskvoten
- Et bytte med full liste tas i bruk, og feiler hvis «følg» går før «fjern»
- Sjekken av Ollama og oppslagene etter hver tekst har tidsfrist, og en Ollama som henger, stopper ikke hentingen
- **Ville feilet hvis:** en av de tre reglene ble fjernet fra koden. Hver test prøves ved å ta regelen ut og se at testen feiler

**Avhenger av:** 2.3b, 2.12, 10.2. **Én økt:** ja.

*Lagt til 2026-11-30:* 2.25 er flettet. PR #181 er squash-flettet i `c1337a6c` 30.11 kl. 14:46, låst til head-en `9bda3ad5`, etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`. CI var grønn i alle fire jobbene (run 46429969502), med 6261 bestått og 101 hoppet over i jobben `pytest`. Ingen funn på middels eller høy grad sto åpne: de 2 på middels er rettet. Ingen kode utenom testene, og ingen migrering.

### Story 2.26: Eks.datoene som er lagret, kan listes

*Lagt til 2026-11-30, etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`, steg 4, og gruppens svar 24.11 kl. 21:47 på spørsmål 3 i `_bmad-output/implementation-artifacts/spec-2-14-eksdatoer.md`; rådet anbefalte det.* AA2 fra gjennomgangen av 2.14 (lav): «Lista sjekkes minst én gang i uka» i FR-414 har ingen kode, fordi kommandoen ikke kan vise hva som er lagret. Storyen står i backlog og bygges sammen med visningen (FR-207, story 8.18).

Som **gruppe som fører eks.datoene for hånd** vil vi se hva som er lagret, og når hver dato sist ble sjekket, så vi vet hvilke som må sjekkes denne uka.

**Oppfyller:** AA2 i 2.14 (svaret 24.11 kl. 21:47), FR-414 · **Begrenses av:** FR-207, AD-3, AD-8, regel 16 og 22

**Kontroll — hva testen ser etter:**
- Kommandoen fra 2.14 har et valg som lister radene i `eksdato`: symbolet, eks.datoen, datoen den ble sjekket, og kilden
- Valget leser basen uten å skrive i den og uten å migrere den, og gjør ingen nettkall
- En rad som ikke er sjekket på over en uke, er merket
- **Ville feilet hvis:** valget skrev i basen, eller en rad manglet i lista

**Avhenger av:** 2.14, og bygges sammen med 8.18. **Én økt:** ja.

### Story 2.27: Hentingen retter bransjen til en egen aksje også når ingen ønsker venter

*Lagt til 2026-12-06, etter instruksjonen kl. 19:10 i `docs/ai-prompts/2026-12-06.md` og gruppens svar 06.12 kl. 19:10 på funnet kl. 18:03; rådet anbefalte det.* Bakgrunnen er funnet i samme dagsfil under «18:01, en beskjed: de tre egne aksjene har to ulike bransjer»: de tre egne aksjene i den ekte versjonen står med bransjen fra da de ble fulgt 10.11 i tabellen «Aksjene», børsometeret og grunnlaget for KI-teksten, og med den faste bransjen i «Dine egne aksjer». Rettingen fra 8.22 finnes i `ta_i_bruk()` i `src/valg.py`, men `ta_i_bruk_oenskene()` i `src/fetch_prices.py` åpnet bare basen for skriving når et ønske ventet eller en egen aksje manglet kurser. Spesifikasjonen er `_bmad-output/implementation-artifacts/spec-2-27-bransjen-rettes-uten-oensker.md`.

Som **bruker som følger en egen aksje** vil jeg at aksjen står med samme bransje på alle sidene, den gruppen har sjekket, så tabellen, børsometeret og «Dine egne aksjer» ikke sier hver sin bransje.

**Oppfyller:** funnet 06.12 kl. 18:03 (svaret kl. 19:10), story 8.22 (spørsmål 3) · **Begrenses av:** AD-3, AD-7, AD-8, regel 16 og 22; ingen migrering

**Kontroll — hva testene ser etter:**
- En testbase med en egen aksje i lista med en annen bransje enn den faste i `BRANSJE`, og ingen ønsker som venter: etter `ta_i_bruk_oenskene()` er bransjen den faste, og utskriften fra hentingen har linja «har fått bransjen»
- Med riktig bransje og ingen ønsker åpnes basen ikke for skriving, heller ikke kvelden etter at bransjen er rettet
- De 15, en aksje som er tatt ut, og en egen aksje uten fast bransje røres ikke og gir ikke skriving
- Bare `sektor` for aksjen endres: vurderingene, KI-loggen og hver annen rad er som før (AD-7)
- **Ville feilet hvis:** hentingen bare rettet bransjen når et ønske ventet, eller hvis tellingen og rettingen hadde hver sin regel for hva et avvik er

**Det som ikke gjøres:** ingenting som alt er lagret, skrives om. Vurderingene og KI-tekstene til nå står med den gamle bransjen i grunnlaget. Kveldsjobben bruker commiten `origin/main` hadde ved midnatt (`start/kveldshenting.ps1`): det som er flettet før midnatt, går i hentingen neste kveld. SOMA står som Energi, bekreftet av gruppen 06.12 kl. 19:10 (`bransjesjekk-2026-11-10.md`).

**Avhenger av:** 2.12, 8.22. **Én økt:** ja.

*Lagt til 2026-12-06:* 2.27 er flettet. PR #197 er squash-flettet i `0df673b9` søndag 06.12 kl. 20:29, låst til head-en `56d07982`, etter instruksjonen kl. 19:10 i `docs/ai-prompts/2026-12-06.md` (gruppens svar kl. 19:10). CI var grønn i alle fire jobbene (run 47688877528), med 7011 bestått og 101 hoppet over i jobben `pytest`. Flettingen er før midnatt, så kveldsjobben mandag 07.12 bruker den (AK-1 i gjennomgangen, middels): de tre egne aksjene får da den faste bransjen i hentingen mandag kveld, og basen leses etterpå med `mode=ro`. Gjennomgangen med fire roller fant ingen feil i koden som skriver til basen. Ingen migrering, og ingenting som alt er lagret, skrives om. Storyen ble bygget av en egen byggeagent etter spesifikasjonen. Rettingen er ikke prøvd mot den ekte basen før mandag kveld.

### Story 2.28: Siste børsdag når appen åpnes

*Lagt til 2026-12-22 (gruppens melding kl. 21:05 i `docs/ai-prompts/2026-12-22.md`).* **Status: done.** *Rettet 2026-12-31 (gruppens melding kl. 13:30):* del 1 er flettet i #258 (`c8f47ec5`), del 2 i #260 (`ae41e851`) og del 3 i #262 (`c57fdf08`). Var «Status: review. Del 1 er bygget, men ikke flettet.» Del 1 er bygget på grenen `story-2-28-siste-boersdag` fra main (`46b65544`) 22.12 og er ikke pushet. *Rettet 2026-12-23 (AK4 i gjennomgangen, gruppens svar kl. 13:20):* gjennomgangen med fire roller er tatt 23.12, og rettingene etter gruppens svar kl. 13:20 og 13:35 er gjort (`51810a9b`, `e9e45e83` og `570a3444`). Utfallet står i spesifikasjonen under «Gjennomgangen av del 1». Var «Gjennomgangen er ikke tatt, og hele settet er ikke kjørt etter de siste rettingene.» Spesifikasjonen er `_bmad-output/implementation-artifacts/spec-2-28-siste-boersdag-naar-appen-aapnes.md`. Storyen kommer i tre PR-er etter gruppens svar 21.12 kl. 22:07:
- del 1, hentingen: AK1, AK3 (ingen henting når dagen alt er hentet), AK4, AK7–AK11 og AK13;
- del 2, kallene og tekstene: AK5, AK6, AK12 og AK14;
- del 3, vinduet og nattkjøringen: AK2 og AK3 (to hentinger samtidig).

Som **bruker som åpner appen om morgenen eller på dagtid** vil jeg se kursene og signalet for den siste fullførte børsdagen, også når maskinen var av i går kveld.

**Oppfyller:** gruppens svar 20.12 kl. 21:29 (1a, 2a, 3c, 4a og 5a) og kl. 23:00 (b), 21.12 kl. 18:06 og 22:07, og 22.12 kl. 11:55 (valg a) · **Begrenses av:** AD-7 (med unntaket for forrige børsdag, lagt til i `28533f41`), AD-8, AD-10, regel 16 og 22; ingen migrering

**Kontroll for del 1 — hva testene ser etter** (`tests/test_siste_boersdag_2_28.py`):
- **AK1:** før kl. 22 på en børsdag henter hentingen kursene for forrige børsdag og skriver vurderingene og KI-radene for den dagen én gang. Det gjelder når dagen mangler og basen ikke er tom.
- **AK3 og AK4:** ingen kall når dagen alt er hentet, også når den finnes bare som rader i ettertid. På en stengt dag skjer ingen ny henting når inneværende børsdag finnes.
- **AK7:** dagene fra 23.12.2026 til 4.1.2027 gir det tabellen i spesifikasjonen sier.
- **AK9:** porten godtar en rad for forrige børsdag bare når `vurdering` og tabellen selv var uten rader for dagen i bildet fra starten av kjøringen, og bare én gang. En rad som finnes, skrives ikke om. En eldre dag avvises.
- **AK10:** om morgenen tas ikke ønskene i bruk.
- **AK11:** hentingen bruker aldri bonuskvoten.
- **AK13:** kl. 02:15 henter nattkjøringen forrige børsdag, og bruker 0 kall når dagen finnes.
- **Ville feilet hvis:** en base som ikke er tom, ga 0 kall om morgenen mens forrige børsdag manglet, en KI-rad ble skrevet for en dag kvelden alt hadde vurdert, eller hentingen tok kall fra bonuskvoten.

*Lagt til 2026-12-23 (del 2, gruppens svar 23.12 kl. 21:42, 22:48 og 22:57):* del 2 er bygget på grenen `story-2-28-del-2`. Spesifikasjonen er `_bmad-output/implementation-artifacts/spec-2-28b-kallene-og-tekstene.md`, med akseptkriteriene B1–B9.

*Rettet 2026-12-26 (gjennomgangen av del 2, AK3, svaret 24.12 kl. 23:20):* linja over sa også at del 2 «er ikke pushet», at gjennomgangen ikke var tatt og at hele settet ikke var kjørt. Gjennomgangen ble tatt 24.12 og står i spesifikasjonen. Om grenen er pushet og settet kjørt, står i PR-en.

*Lagt til 2026-12-26 (gjennomgangen av del 2, svaret 24.12 kl. 23:20):* gjennomgangen ga 0 høy, 3 middels og 18 lave funn. Funnene på middels og fem av de lave er rettet, tre lave har fått tester, ni er ført i `issues.md`, og AK2 er godtatt. Utfallet står i spesifikasjonen. Del 1 er flettet i #258, og grenen for del 2 er rebaset på `2df332d6`.

**Kontroll for del 2 — hva testene ser etter** (`tests/test_kallene_og_tekstene_2_28b.py`, og for B5 og B6 `tests/test_statusene_9_27.py`, `tests/test_neste_henting.py`, `tests/test_tatt_inn_9_28.py`, `tests/test_smaa_rettinger_8_54.py` og `tests/test_kveldshenting.py`):
- **B1 og B2:** `kvote.json` ved siden av basen har tallene etter siste kall, i fire felt. En feil i fila stopper verken hentingen eller sidene.
- **B3 og B4 (AK5):** Innstillinger viser kallene, og stripa bare når de er brukt opp. En lesing fra et tidligere døgn i GMT vises ikke som dagens.
- **B5 og B6 (AK14):** fra kl. 23:45 på en børsdag sier banneret og statusene neste børsdag, og 23:45 er den siste tiden i `legg-inn-kveldshentingen.ps1`. Datoen står bak ukedagen når dagen er mer enn tre dager fram.
- **B7 og B8 (AK6 og AK12):** stripa og utskriften sier når kallene ikke rekker, og når dagens kurser tidligst kommer.
- **Ville feilet hvis:** siden lovet en henting kallene ikke rekker til, banneret sa «i kveld» etter kveldsjobbens siste kjøring, eller en test skrev kvotefila utenfor `tmp_path`.

*Lagt til 2026-12-27 (del 3, gruppens svar 27.12 kl. 20:15, 20:24, 20:53 og 21:12):* del 3 er bygget på grenen `story-2-28-del-3` fra main (`ae41e851`). Spesifikasjonen er `_bmad-output/implementation-artifacts/spec-2-28c-vinduet-og-nattkjoeringen.md`, med akseptkriteriene C1–C12. Nattkjøringen er en egen jobb i egne skript, som ikke installeres (svar 1a).

**Kontroll for del 3 — hva testene ser etter** (`tests/test_vinduet_og_nattkjoeringen_2_28c.py`):
- **C1–C3 (AK3):** én henting av gangen. Hentingen, `--hent-boerslista` og målingen tar låsen `henting.laas` ved siden av basen før kvoten leses. Er den tatt, stopper kjøringen med 0 kall og kode 7. Låsen slippes etter en kode, et avbrudd og en prosess som drepes. En demobase får ingen låsfil.
- **C4–C7 (AK2):** vinduet i den ekte versjonen ser etter kvelden hvert minutt. Fra kl. 22, én gang per dato, sjekker det dagen med `dagen_ferdig.py` og henter når den mangler. Webserveren henter aldri (AD-10).
- **C8–C10 (AK13):** nattkjøringen kl. 02:15 kjører `kveldshenting.ps1 -Natt` med commiten fra midnatt dagen før. Uten `-Natt` er kveldsskriptet det samme som før. Den ekte `Register-ScheduledTask` kalles aldri i testene, og kveldsjobben er urørt.
- **Ville feilet hvis:** to hentinger samtidig begge brukte kall, vinduet hentet mer enn én gang samme dato, eller nattkjøringen endret kveldsjobben.

**Avhenger av:** 2.3c, 2.17, 8.46. **Én økt:** nei, tre PR-er.

### Story 2.29: Lista over Oslo Børs hentes på nytt

*Lagt til 2026-12-19, etter gruppens svar 19.12 kl. 19:40 og 20:00 i `docs/ai-prompts/2026-12-19.md`.* Bakgrunnen: 2020 Bulkers heter AHTS Group fra 10.12.2026, med tickeren AHTS i stedet for 2020. Lista over Oslo Børs i appen er fra før byttet, og den ble bare hentet når tabellen `boersliste` var tom (story 8.46), så AHTS kom aldri i «Følg en aksje». Nummeret er 2.29, fordi utkastet på grenen `spec-2-28-siste-boersdag-utkast` foreslo 2.28. Spesifikasjonen er `_bmad-output/implementation-artifacts/spec-2-29-hent-boerslista-paa-nytt.md`.

Som **bruker** vil jeg at lista over aksjene på Oslo Børs holdes oppdatert, så en aksje som har byttet ticker, kan følges med den nye, og en aksje som er borte fra børsen, sies fra om.

**Oppfyller:** gruppens svar 19.12 kl. 19:40 og 20:00, story 8.46 · **Begrenses av:** NFR-01, AD-6, AD-8, AD-10, regel 16 og 22; ingen migrering

**Kontroll — hva testene ser etter:**
- `--hent-boerslista` bruker ett kall, lagrer svaret urørt i `data/db/boerslista/` og leser det inn. Ingen kall når kvoten er brukt, og på en børsdag bare med minst 20 kall igjen av dagens. Dagens fil skrives ikke over og leses inn uten kall
- Hentingen henter lista på nytt en lørdag når den nyeste i `data/db/boerslista/` er eldre enn 6 dager eller ingen er lagret der, også når en aksje i lista mangler fredagens kurs. Ikke på en børsdag, ikke med en liste fra 6 dager før, ikke uten kall igjen og ikke etter Ctrl+C. En feil i kallet endrer ikke koden hentingen gir
- Utskriften etter en ny liste nevner en aksje i lista som ikke lenger står på den, med navnet, og nye aksjer uten bransje. Også `--les-boerslista`
- Gruppens svar kl. 20:45: en ny liste med under halvparten så mange aksjer som tabellen lagres, men leses ikke inn, og den gamle står. Høyst ett forsøk med den ukentlige hentingen om dagen, også når kallet feiler
- AHTS står i `BRANSJE` som Energi, som DOFG, EIOF, HAVI og SOFF, og kan følges når den er på lista. 2020 står som før
- **Ville feilet hvis:** en aksje som mangler kursen, stoppet lista, så en ticker som er byttet ut, låste lista for godt

**Det som ikke gjøres:** appen foreslår ikke den nye tickeren selv. Det er ført som videre arbeid i `.logs/marian-osen/issues.md`. En aksje som har byttet ticker, byttes ut for hånd. Tabellen i kontrollsjekken fra 10.11 er urørt, og AHTS står under «Lagt til etter kontrollsjekken».

**Avhenger av:** 8.46, 8.22. **Én økt:** ja.

### Story 2.30: Målingen av omsetning på helligdager

*Lagt til 2026-12-28 (ønsket 26.12 kl. 22:05, gruppens meldinger 28.12 kl. 12:10 og 12:18).* **Status: done.** *Rettet 2026-12-31 (gruppens melding kl. 13:30):* flettet i #263 (`3be9a348`) 28.12. Var «Status: review, ikke flettet.» Bygget på grenen `story-2-30-maalingen-paa-helligdager` fra main (`c57fdf08`). Målingen brukte alt kallene på helligdager (svaret 28.10 kl. 22:17 under 2.13), men målte de mest omsatte utenfor lista først bare lørdag og søndag. Spesifikasjonen er [`spec-2-30-maalingen-paa-helligdager.md`](../implementation-artifacts/spec-2-30-maalingen-paa-helligdager.md), med kravene H1–H9.

Som **bruker som vurderer å følge en aksje utenfor lista** vil jeg at de mest omsatte måles først også når børsen er stengt på en hverdag, så tallet jeg ser før jeg velger, er ferskt etter jul, nyttår og påske.

**Oppfyller:** FR-413 · **Begrenses av:** NFR-01, NFR-08, AD-8, regel 16 og 22; ingen migrering

**Kontroll — hva testene ser etter** (`tests/test_maalingen_paa_helligdager_2_30.py`):
- På en stengt hverdag måles de `KVOTE` mest omsatte utenfor lista først, etter børskalenderen i `src/boersdag.py` (svar 1a)
- En sammenhengende stengt periode er én: gruppa velges av radene fra før den og måles én gang i den (svar 2a)
- Mangler forrige børsdag, venter målingen med 0 kall til kl. 23:45. Fra da brukes alle kallene, som avgjort 28.10 og 29.10 (svar 3c)
- Bonuskvoten brukes aldri, og børsdagene, en vanlig helg og `--med-bonuskvoten` er uendret
- **Ville feilet hvis:** julaften målte de eldste først, gruppa ble målt på nytt lørdag 26.12, eller målingen tok kall før hentingen

**Avhenger av:** 2.16 og 2.20. **Én økt:** ja.

## Epic 3: Løsningen kan kjøres av andre enn oss

### Story 3.1: Dockerfile med to innganger

Som **sensor**, vil jeg kunne bygge og kjøre løsningen fra repoet alene, så
vurderingen ikke avhenger av at gruppens maskin er i rommet.

**Oppfyller:** **ingen FR — se merknad** · **Begrenses av:** `AD-9`, `AD-10`, `AD-12`, `AD-16`

**Kontroll — hva testen ser etter:**
- Imaget bygges fra et rent utsjekk og inneholder **ingen** rådatafiler og ingen base
- Å starte webserveren gjør null nettkall
- Hentekommandoen kjører hentingen
- Python-versjonen i imaget er **3.13**, samme som CI
- Migrasjoner kjøres **uten** et eget kommandosteg *(avgjort i 2.1b 2026-09-28: én funksjon åpner basen og kjører migrasjonene for begge inngangene, så 3.1 bare pakker)*
- **Ville feilet hvis:** migrasjonene ble lagt i en egen kommando. Det ville sett ut som ryddig ansvarsdeling og brutt suksessmålet «Drift»

*Lagt til 2026-10-05 (KI-laget, FR-608):*
- En compose-fil med appen og Ollama, og volumene `ose-db`, `ose-raa` og
  `ollama` (3.2)
- Modellen hentes første gang med Ollamas pull-endepunkt og bakes aldri inn i
  imaget (`AD-9`)
- Appen starter og viser sidene uten at Ollama kjører. KI er da av, og siden
  sier hvorfor (FR-601, NFR-04)
- **Ville feilet hvis:** modellen lå i imaget. Da blir imaget flere GB større,
  og modellen følger med leveransen i stedet for å hentes av den som kjører

*Rettet 2026-10-05, gruppens beslutning kl. 16:53:* compose-fila i 3.1 har bare
appen og volumene `ose-db` og `ose-raa`. Den lokale modellen starter ikke av seg
selv. Punktene over om Ollama og volumet `ollama` gjelder 10.2, der Ollama kommer
inn som eget valg. Punktet om at appen virker uten Ollama, står.

**Én økt:** ja.

> **Denne storyen har ingen FR bak seg, og det er ikke storyens mangel.**
> Ingen av de sju NFR-ene dekker at løsningen skal kunne bygges og kjøres av
> andre — kontrollert 2026-09-22. PRD-en har altså ikke med selve leveransen,
> mens faglærer navngir «kildekode og docker fil» som innleveringen. Ført som
> spørsmål til gruppen, ikke rettet. *24.09: sagt av faglærer i samtale 21.09,
> ikke på emnesiden (hjelpelærer 23.09); lages likevel.*

*Ferdig 2026-10-09:* flettet i `a2ecee8`, PR #23.

### Story 3.2: To volumer, og ingenting uerstattelig i imaget

Som **gruppe**, vil jeg at rådataøyeblikksbildene ligger utenfor alt som kan
slettes ved et uhell, så det som ikke kan hentes på nytt, overlever.

**Oppfyller:** NFR-07 · **Begrenses av:** `AD-11`, `AD-6`, `AD-9`

**Kontroll — hva testen ser etter:**
- `ose-db` og `ose-raa` er atskilte volumer
- Å fjerne basevolumet lar øyeblikksbildene stå
- Imaget kjører uten at noen av volumene finnes fra før
- **Ville feilet hvis:** ett volum dekket hele `data/`. Da tar én kommando med seg både det gjenoppbyggbare og det uerstattelige — og `vurdering` er uerstattelig selv om den ligger i basen

*Merknad 2026-10-05:* med den lokale modellen (FR-608) kommer et tredje volum,
`ollama`, for modellen. Det er gjenoppbyggbart: modellen kan hentes på nytt, og
volumet har ingen data fra kildene. Det holdes atskilt fra `ose-db` og
`ose-raa`, så å fjerne det tar verken basen eller øyeblikksbildene med seg. I
prøven i `malinger.md` §19 var volumet `ose-ki-ollama` på 6,2 GB med bare Gemma
igjen (dagsfila 04.10, instruksjonen kl. 21:29).

*Rettet 2026-10-05, gruppens beslutning kl. 16:53:* 3.2 har bare `ose-db` og
`ose-raa`. Merknaden over om det tredje volumet gjelder 10.2.

**Én økt:** ja.

*Ferdig 2026-10-09:* flettet i `088c885`, PR #24.

### Story 3.2b: Port 8000 i stedet for 5000

*Lagt til 2026-10-18, gruppens svar kl. 17:40 (instruksjonen kl. 18:05).*

Som **bruker på Mac**, vil jeg at appen starter uten at jeg må slå av noe, så jeg ikke står fast fordi AirPlay-mottakeren bruker port 5000.

**Oppfyller:** svaret kl. 17:40 under «Prioritering» · **Begrenses av:** `AD-10`, regel 19 i `CLAUDE.md`

**Kontroll — hva den ferdige storyen inneholder:**
- a) `compose.yaml` (begge tjenestene og kommentarene øverst), `Dockerfile` (`EXPOSE` og waitress), `src/app.py` (`app.run`) og CI i `.github/workflows/tester.yml` bruker 8000. Porten er den samme inne i containeren og på maskinen, så «Serving on» og adressen man åpner, sier det samme tallet
- b) README-en og `docs/hjelp.md`: hver adresse og «Serving on» sier 8000. Svaret om porten i `docs/hjelp.md` sier 8000, og setningen om AirPlay får en Rettet-linje
- c) `docs/kvalitetssikring.md`: radene i Prøve 1 og 2 som sa 5000, sier 8000, med en Rettet-linje. Arkitekturdokumentet får en datert linje der det nevner 5000. Spesifikasjonene og dagsfilene står som de er
- d) En test: porten er den samme i `compose.yaml`, `Dockerfile`, `src/app.py`, CI og README-en, og 5000 står ikke igjen i noen av dem
- Hentingen og basene røres ikke
- **Ville feilet hvis:** 5000 sto igjen i `compose.yaml`, README-en eller `Dockerfile`, eller to av dem sa forskjellige porter

**Avhenger av:** ingen. **Én økt:** ja.

*Lagt til 2026-10-18 kl. 19:07:* appen bruker port 8000, flettet i `3f1c789`, PR #68 (spesifikasjonen `spec-3-2b-port-8000.md`). Setningen om AirPlay er tatt ut av svaret om porten i `docs/hjelp.md` (gruppens svar kl. 18:58), og står ordrett i en Rettet-linje. CI var grønn på head-en `b4eaa7d` (kjøring 39147924016) og på main (39148045129).

*Lagt til 2026-10-20 (story 3.3h, gjennomgangen ECH4):* punkt b over og linja over sier at setningen om AirPlay får eller står i en Rettet-linje i `docs/hjelp.md`. Fra 3.3h er hjelpen et levende dokument (gruppens svar 20.10 kl. 16:19 under story 3.3), og setningen står bare i git.


### Story 3.3: README — «Slik kjører du den»

Som **en som ikke er oss**, vil jeg komme fra et rent utsjekk til begge
skjermbildene med ekte data ved å følge README alene.

**Oppfyller:** FR-401 (tom-tilstanden) · **Begrenses av:** `AD-9`, `AD-10`, `AD-12`

**Kontroll — hva testen og den ferdige storyen ser etter:**
- README-seksjonen: egen gratisnøkkel fra EODHD (20 kall i døgnet holder til én
  henting av de 15 symbolene), `.env` fra `.env.example`, bygging av imaget, og
  de to kommandoene — webserveren og hentingen
- **Avsnittet «Kom i gang» erstattes helt,** ikke utvides. Det sier i dag
  «Applikasjonen leser bare fra `data/`», som blir usant etter 1.4 og 1.5.
  *Rettet 2026-09-25:* setningen blir usann først når webserveren leser fra
  basen, som etter spinen skal ligge i `db/ose.db`. 1.4 og 1.5 endrer ikke
  hvor appen leser fra
- **Den tomme siden sier hvordan man henter, med samme kommando som README.**
  I dag sier den «Ingen kursdata funnet i `data/`. Kjør
  `uv run python src/fetch_prices.py` først» (`index.html:110–114`). Etter
  Epic 2 og 3 er det feil kommando og feil sted
- Kommandoen i tom-tilstanden kommer fra én konstant, og en test krever at den
  står i den tomme siden
- **Ville feilet hvis:** README og den tomme siden viste hver sin kommando. Da er
  det tilfeldig hvilken av dem som stemmer

*Lagt til 2026-10-09, gruppens svar kl. 23:13 (spesifikasjonen til 3.3):* kontrollpunktet om én konstant blir to, én for hver måte å kjøre på: `HENTEKOMMANDO` for uv og `HENTEKOMMANDO_DOCKER` for Docker. Den tomme siden viser Docker-kommandoen når `OSE_I_DOCKER=1`, som Dockerfile setter. README-en har begge, og testen krever det. Grunnen: Docker er hovedmåten og uv alternativet, og én kommando ville vært feil på den ene.

*Lagt til 2026-09-25:* Får README-en skjermbilder, viser de bare testdata, aldri
ekte kurser. Et skjermbilde med ekte EODHD-data i det offentlige repoet ville
publisert dataene, mot EODHDs betingelse («the data is not published») og regel
16.

*Lagt til 2026-10-05 (KI-laget, FR-608):*
- «Kom i gang» sier at den lokale modellen er gratis standard og hentes første
  gang, og at hver enkelt kan velge Gemini, Anthropic eller OpenAI med sin egen
  nøkkel, på sine egne vilkår
- README-en sier hvor mye minne den lokale modellen trenger, etter
  `malinger.md` §19. §19 har ikke målt et minstekrav. Den viser at Gemma
  kjørte med 2,1 GB ledig uten grafikkort og 3,3 GB med, på en PC med 15,7 GB
  og 8,2 GB til Docker Desktop. Tallet README-en oppgir, måles derfor når
  storyen bygges
- README-en sier at appen virker uten KI-tekst når minnet ikke holder (NFR-04)
- README-en endres først i denne storyen, når det den sier, stemmer. Ikke før
  (regel 19)

*Rettet 2026-10-05, gruppens beslutning kl. 16:53, etter svaret fra
hjelpelæreren (`docs/innlevering.md`, «Svaret, 2026-10-05»):*
- Docker er hovedmåten i README-en, og Python med uv er alternativet
- Demoen står først. EODHD med egen nøkkel er et eget avsnitt for den som vil
  teste med ekte data
- Punktene over om den lokale modellen og minnet gjelder 10.2, og punktet om
  egne nøkler gjelder 10.7. Punktet om at README-en endres når det den sier,
  stemmer, står

*Rettet 2026-10-26, etter gruppens svar 25.10 kl. 11:32 under story 3.5:*
Docker er ikke lenger hovedmåten i README-en. Dobbeltklikket (3.5a) er den
anbefalte hovedveien i «Kom i gang», Docker den andre og uv i terminalen den
tredje. Dockerfilen og `compose.yaml` leveres som før. Bygges i 3.5f.

**Avhenger av:** 3.1. **Én økt:** ja.

*Ferdig 2026-10-10:* flettet i `5816bc2`, PR #25.

*Lagt til 2026-10-16 kl. 11:54:* kontrollpunktet «Demoen står først» fra 05.10 ble snudd 11.10 kl. 22:32: README-en anbefaler den ekte versjonen og har den før demoen (spesifikasjonen for 3.4, `spec-3-4-demoversjonen.md`, «2026-10-11 kl. 22:32», og testen `tests/test_docker.py::TestReadme::test_ekte_versjonen_foerst_og_zip_foer_kommandoene`). Docker som hovedmåten og uv som alternativet står. Kontrollpunktene er gått gjennom igjen mot main, og alle er oppfylt. At 20 kall i døgnet holder til én henting, står i `docs/hjelp.md`, som README-en lenker til, etter omskrivingen i 3.4, PR 3. 3-3 er done.

*Avgjort 2026-10-16 kl. 21:16, med svarene kl. 21:25 og 21:57 (gruppens beslutning, gitt i chatten med rådet, ført etter instruksjonen kl. 23:32):* i «Kom i gang» kommer demoen etter fellesstegene og før den ekte versjonen, fordi faglærer prøver demoen. Det snur rekkefølgen fra 11.10 kl. 22:32, ikke anbefalingen: den ekte versjonen er fortsatt anbefalt. «Til faglærer» får lenker til demoen, den ekte versjonen og testene. Gruppen gikk selv gjennom «Kom i gang» kl. 20:40–21:11 og fant fire ting: ZIP-fila ble dratt inn i stedet for mappa, mellomrommet etter `cd` manglet, «Cannot find path» hadde ikke noe svar, og det var uklart hvor kommandoen limes inn og hvor kopi-ikonet er. Det bygges søndag 18.10 i README-PR-en, med tre skjermbilder fra gjennomgangen.

*Lagt til 2026-10-19 (story 3.3g):* «den ekte versjonen er fortsatt anbefalt» over er snudd av gruppens svar 19.10 kl. 14:46 under «Prioritering»: README-en anbefaler demoen for faglærer og sensor. Rekkefølgen står.

*Avgjort 2026-10-16 kl. 21:53–21:58 (gruppens beslutning, gitt i chatten med rådet):* README-en ryddes i en egen PR etter README-PR-en søndag: «Status» som to lister, fem spørsmål under «Står du fast?», uv-delen som to lister, forklaringen under «Tester» bak en knapp, en linje «Innhold» og lenker i «Mappestruktur».

*Lagt til 2026-10-16 kl. 16:02 (instruksjonen kl. 15:59, som sier at gruppen sa ja 15.10 kl. 22:54; det svaret er ikke ført i dagsfila for 15.10):* fem forbedringer i README-en for sensor er beslutninger, i `spec-3-3b-readme-for-sensor.md`: a) «Status» med det som er flettet siden sist, og «Neste:» i rekkefølgen her; b) et skjermbilde av oversikten i demoen, 1280 px bredt med «Eksempeltall» synlig, i `docs/bilder/`; c) under «Tester», hvordan testene kjøres uten Docker med uv, og hva man skal se; d) i «Kom i gang», at demoen er veien for å se appen med en gang på dagtid en børsdag, og helgen i steg 8 og raden «Klar»; e) under «Du trenger», versjonene, Docker Desktop slik den er prøvd, og Python. Skjermbildet erstatter «uten bilder» (svar 4, 11.10). Regelen fra 25.09 står: bildet viser bare demoen. Svar 3 står: `--hent-foer-kl-22` står verken i README-en eller i `docs/hjelp.md`, fordi en henting før dagens kurser finnes, kan låse dagen.

*Lagt til 2026-10-16 kl. 16:33:* README-en for sensor (3.3b) er flettet i `6b9dc2f`, PR #53 (ja kl. 16:31). Spesifikasjonen `spec-3-3b-readme-for-sensor.md` og 3-3b i sprintstatusen er done. README-prøven står igjen under story 3.4.

*Avgjort 2026-10-16:* gruppen tok 16.10 kl. 21:38 skjermbildet av oversikten i demoen ut av README-en igjen. Det snur punkt b i 3.3b (ja 15.10 kl. 22:54, flettet i `6b9dc2f`, PR #53). Bildet og teksten under det er tatt ut, `docs/bilder/readme/oversikten-demo.png` er slettet, og testene godtar igjen ingen bilder i README-en og i `docs/bilder/` utenom CI-merket (PR #54). Regelen står: bilder i README-en kommer bare fra `docs/bilder/readme/` og viser aldri den ekte versjonen. Bildene som kommer i «Kom i gang» søndag, er ikke berørt, men PR-en med dem må endre de to testene, med stien og alt-teksten som sier at det er demoen, og PR 1 for hovedindeksen trenger ikke ta bildet på nytt.

*Lagt til 2026-10-16:* uttaket av skjermbildet er flettet i `1a95495`, PR #54, etter gruppens ja kl. 22:55. CI var grønn på head-en `cecf94e` (kjøring 38965865603).

*Avgjort 2026-10-18 kl. 00:03 (gruppens svar):* README-prøven tas første gang i uke 43 (19.–25.10), etter at de to README-PR-ene er flettet: Prøve 1, og Prøve 2 samtidig hvis testeren har egen gratiskonto. Den tas på nytt senest én uke før innleveringen, med ZIP-fila som leveres. Det endrer setningen fra 14.10 under story 3.4 om at prøven tas når mest mulig er bygget (§9 og §13 i `docs/kvalitetssikring.md`).

*Rettet 2026-10-21 kl. 18:33:* Linja over om README-prøven i uke 43 (gruppens svar 18.10 kl. 00:03) gjelder ikke lenger. Prøven på en ren maskin er utsatt til v1 er ferdig bygget, etter avgjørelsen 2026-10-21 kl. 18:33 under «Prioritering» og story 3.3 i `epics.md`.

*Avgjort 2026-10-18 kl. 14:48 (gruppens svar, under instruksjonen kl. 12:23):* README-PR-en med bildene og rettelsene fra gjennomgangen 16.10 (`spec-3-3c-kom-i-gang-bilder-og-demoen-foerst.md`). «Står du fast?» kan ha høyst 10 spørsmål, ikke 8 som fra 11.10 kl. 22:32. Grensen på 65 ord per steg står for teksten i steget. Teksten under et bilde telles for seg, høyst 25 ord. Forklaringen av hvordan en kommando kopieres, står én gang, i et kort avsnitt rett før det første steget med en kommando, og hvert steg med en kommando sier bare at den limes inn i PowerShell-vinduet fra steg 4. Blir et steg fortsatt over 65 ord, flyttes detaljene til `docs/hjelp.md` med en lenke fra steget.

*Lagt til 2026-10-18 kl. 15:41:* tre skjermbilder i «Kom i gang», demoen først og fire rettelser fra gjennomgangen 16.10, flettet i `fdaf403`, PR #66 (spesifikasjonen `spec-3-3c-kom-i-gang-bilder-og-demoen-foerst.md`), etter gruppens ja kl. 15:35. CI var grønn på head-en `87e4f8e` (kjøring 39132413724) og på main (39132517882). Svarene på spørsmålene kl. 15:12 står i instruksjonen kl. 15:37: lenkene i «Til faglærer» kommer i README-ryddingen, og ryddingen tar «Står du fast?» ned til fem spørsmål, med svarene om mellomrommet etter `cd` og «Cannot find path» blant dem. Grensen på 10 gjelder bare til ryddingen. Instruksjonen sier at dette følger av beslutningene 16.10 og av gruppens svar kl. 21:56 og 21:57. De to svarene er ikke ført i repoet. Dagsfila 16.10 og `epics.md` nevner svaret kl. 21:57 bare ved rekkefølgen (beslutningen kl. 21:16), og de sier ikke hvilke fem spørsmål ryddingen beholder.

*Lagt til 2026-10-18 (instruksjonen kl. 17:04, story 3.3d):* README-ryddingen fra beslutningen 16.10 kl. 21:53–21:58 bygges i `spec-3-3d-readme-ryddingen.md`. Hvilke fem spørsmål «Står du fast?» beholder, er rådets forslag her, ikke avgjort 16.10: «Engine running», ZIP-fila som ser ut som en vanlig mappe, «is not recognized as the name of a cmdlet», «Cannot find path» og «no configuration file provided». «Status» får to lister, «Ferdig» og «Neste», i stedet for «Flettet til main» og «Neste:».

*Avgjort 2026-10-18 kl. 17:40 (gruppens svar):* appen bruker port 8000 i stedet for 5000, fordi AirPlay på Mac bruker 5000, i en egen PR i kveld (story 3.2b); og PR #67 flettes etter at spørsmålene om «Engine running» og «Cannot connect to the Docker daemon» er slått sammen til ett, fordi grunnen er den samme.

*Lagt til 2026-10-18 kl. 18:01:* README-ryddingen er flettet i `1be3a57`, PR #67 (spesifikasjonen `spec-3-3d-readme-ryddingen.md`): «Status» som «Ferdig» og «Neste», «Står du fast?» med fem spørsmål, der «Engine running» og «Cannot connect to the Docker daemon» er ett (svaret kl. 17:40), uv-delen som to lister, knappen i «Tester», tre lenker først under «Til faglærer», «Innhold» og lenker i «Mappestruktur». CI var grønn på head-en `8ffa969` (kjøring 39142845474) og på main (39142953539).

*Avgjort 2026-10-18 kl. 20:39 (gruppens svar):* «Tester» står der den står, og får installasjonen av uv for Windows og Mac og hvor lang tid testene tar, i neste README-PR.

*Avgjort 2026-10-18 kl. 21:42 (gruppens svar):* bildet av oversikten tas høyere, så hele gruppen «Skilte seg ut» i tabellen er med, og PR #70 flettes etter det. Grunnen: i 1280 × 1000 slutter bildet der tabellen begynner, så signalstyrken og fargene per aksje er ikke med.

*Lagt til 2026-10-18 kl. 22:09:* bildet av oversikten, uv i «Tester» og variablene i `.env` er flettet i `c5464e7`, PR #70 (spesifikasjonen `spec-3-3e-bildet-uv-og-variablene.md`). Bildet er tilbake under «Til faglærer», 1280 × 1573 px, til bunnen av «Skilte seg ut». «Tester» har installasjonen av uv for Windows og Mac og tiden for testene, og «Mer for den som vil» har tabellen over variablene.

*Avgjort 2026-10-18 kl. 23:03 (gruppens svar):* bildene av appen står bak en knapp rett under beskrivelsen, i en egen mappe for bilder og video, fordi appen endres hele tiden; de endelige bildene og videoen legges inn før innleveringen (spesifikasjonen 3.3f). Det endrer plassen fra svaret 18.10 kl. 00:20 og svar 4 i spesifikasjonen for 3.4 (11.10) om at bildene bare ligger i `docs/bilder/readme/`.

*Lagt til 2026-12-04 (story 9.31, gruppens svar 03.12 kl. 21:57 og 21:59):* svaret er erstattet for README-en: bildene står ikke lenger bak en knapp under beskrivelsen, men på en egen side, `docs/appen/bilder.md`, som README-en lenker til. Mappa `docs/appen/` og regelen om at bildene bare viser demoen, står.

*Avgjort 2026-10-19 kl. 11:57 (gruppens svar):* ja til flettingen av PR #75, etter at README-en før og etter og begge bildene er sett.

*Lagt til 2026-10-19 kl. 12:19:* bildene av appen står bak knappen «Bilder av appen (demoen)» rett under beskrivelsen, i `docs/appen/`, med bildet av oversikten og et nytt bilde av aksjesiden for KVST, flettet i `208d086`, PR #75 (spesifikasjonen `spec-3-3f-bildene-av-appen-bak-en-knapp.md`).

*Avgjort 2026-11-05 kl. 12:14 og 12:20 (gruppens svar):* toppen av oversikten står synlig under beskrivelsen i README-en, og alle hele bildene, også de nye av børsometeret og Min liste og av oversikten og børsometeret ved 390 px, står bak knappen «Bilder av appen (demoen)». «Dokumentene» under «Til faglærer» deles i korte punkter, raden «Klar» kortes ned, og brukertesten (8.1) står under «Neste i v1».

*Lagt til 2026-12-04 (story 9.31, gruppens svar 03.12 kl. 21:57 og 21:59):* svaret er berørt, uten at bestillingen nevner det: «Til faglærer» står nå rett under beskrivelsen og innholdslinja, og bildet av toppen av oversikten står synlig rett etter «Til faglærer», ikke rett under beskrivelsen. De hele bildene står på `docs/appen/bilder.md`, ikke bak knappen. Hvor bildet av toppen skal stå, er spørsmål 1 i spesifikasjonen for 9.31. *Lagt til 2026-12-04 (gruppens svar kl. 18:21, rådet anbefalte det):* a. Beskrivelsen, «Innhold», «Til faglærer», og så bildet av toppen, som på grenen. Svaret 05.11 kl. 12:14 og 12:20 erstattes bare for plasseringen av bildet.

*Avgjort 2026-10-19 kl. 16:46 (gruppens svar):* ja til flettingen av PR #77, etter at README-en før og etter er sett.

*Lagt til 2026-10-19 kl. 16:55:* README-en anbefaler demoen for faglærer og sensor, den lokale modellen er merket valgfri, og «Status» har «Neste i v1» og «Ekstra, hvis tiden rekker», flettet i `855ba75`, PR #77 (spesifikasjonen `spec-3-3g-readme-demoen-anbefales.md`).

*Avgjort 2026-10-20 kl. 10:14, 10:15, 10:18 og 10:19 (gruppens svar):* README-en blir kortere å lese, med mer bak en pil som foldes ut: de felles stegene står åpent, og demoen og den ekte versjonen står bak hver sin pil; «Dokumentene», «Mappestruktur» og installasjonen av uv står bak en pil; «Status» står åpent, og «Ferdig» blir en kort liste over det appen kan. Alt står i én fil, som virker fra ZIP-fila (spesifikasjonen 3.3h).

*Lagt til 2026-12-04 (story 9.32, gruppens svar 04.12 kl. 18:42–18:48):* at «Status» står åpent, er erstattet for listene: «Ferdig», «Ekstra, ferdig» og «Neste i v1» står bak hver sin knapp, med de samme punktene. Linja med tallene over knappene og avsnittene under står åpent. «Ferdig» er fortsatt en kort liste over det appen kan.

*Avgjort 2026-10-20 kl. 16:19 (gruppens svar):* `docs/hjelp.md` er et levende dokument som README-en: teksten rettes der den står, og historikken ligger i git, fordi hjelpen leses av brukere. De andre dokumentene får fortsatt en Rettet-linje.

*Avgjort 2026-10-20 kl. 20:20 (gruppens svar):* advarselen mot `docker compose down -v` står synlig rett under pila til den ekte versjonen, så den kommer rett etter steg 9 når pila er åpen, og synes for alle når den er lukket. Det snur avvisningen av BH4 og ECH8 i triagen til 3.3h.

*Lagt til 2026-10-20 kl. 20:42:* 3.3h er flettet i `fdbdf20`, PR #80, etter rettingene som svaret kl. 20:20 ba om: advarselen rett under pila til den ekte versjonen, og signalet først i «Ferdig» (rådets funn). Spesifikasjonen er `done`.

*Avgjort 2026-10-20 kl. 20:54 (gruppens svar):* «Ferdig» har høyst 8 punkter på høyst 20 ord (`fdbdf20`).

*Avgjort 2026-10-21 kl. 18:33 (gruppens svar):* README-prøven på en ren maskin er utsatt til v1 er ferdig bygget, fordi flere deler skal inn (historikken 2.7b, som ble flettet i `d4c2441` kl. 17:58 samme dag, og egne nøkler 10.7), og prøven skal gjelde den appen som leveres. Gruppen har kjørt oppskriften på egen maskin, og den virker. Den siste daterte gjennomgangen på egen maskin som står i repoet, er 16.10 kl. 20:40–21:11, under story 3.3 i `epics.md` (avgjørelsen 16.10 kl. 21:16), i tabellen i §13 i `docs/kvalitetssikring.md` og i `docs/reflection-log.md` 16.10. Den fant fire ting, som ble rettet i `fdaf403`, PR #66, 18.10. Prøven på en ren maskin er fortsatt funksjonsstoppen, senest én uke før innleveringen (svaret 19.10 kl. 14:48), og 3.4 står i review til den er tatt.

*Avgjort 2026-10-21 kl. 22:51 (gruppens svar):* rekkefølgen er 10.7 (egne nøkler), så README-rettingen etter gjennomgangen av demoen 21.10, så 2.12. README-rettingen står ikke som egen story i repoet ennå.

*Lagt til 2026-10-22 kl. 17:14:* README-rettingen etter gruppens gjennomgang av demoen 21.10 er squash-flettet i `a98146b`, PR #85, låst til head-en `492873a` (spesifikasjonen `spec-3-3i-readme-rettingen-etter-demoen.md`). Den løser U8–U15, U51, U52 og U55 i `docs/ux-logg.md`: steg 1–4 i «Felles for begge» med Docker Desktop fra før og «Resource Saver mode», utpakkingen og tallet i mappenavnet, PowerShell fra adressefeltet i Filutforsker og kontrollen med `dir` eller `ls`, svaret på `ERR_CONNECTION_REFUSED` under «Står du fast?», hva gratiskontoen hos EODHD gir, invitasjonen til den ekte versjonen, og lenken til den fra demolinja. «Står du fast?» har nå høyst 6 spørsmål, ikke 5 som avgjørelsen 16.10 kl. 21:53–21:58 sa, fordi instruksjonen ba om det nye spørsmålet der. Første henting på dagtid (U53, U54) kommer i 2.3c. Hele settet: 3087 bestått og 17 hoppet over, og CI var grønn på head-en (39801801370). Alle tre mutantene, M1–M3, ble fanget.

*Avgjort 2026-10-22 kl. 17:42 (gruppens svar):* de to svarene om `cd` i steg 4 under «Står du fast?», «is not recognized as the name of a cmdlet» og «Cannot find path … because it does not exist», blir ett spørsmål med begge meldingene ordrett, så «Står du fast?» har fem spørsmål, som avgjort 16.10 kl. 21:53–21:58. Det erstatter grensen på 6 fra 3.3i (`a98146b`). Det bygges i spesifikasjonen 3.3j. Gruppen prøvde også steg 3 fra 3.3i samme minutt: PowerShell åpnet fra adressefeltet i Filutforsker i den innerste mappa, og `dir` viste `README.md` og `compose.yaml` (§13 i `docs/kvalitetssikring.md`).

*Lagt til 2026-10-22 kl. 18:08:* fem spørsmål i «Står du fast?» igjen er squash-flettet i `6d67db0`, PR #86, låst til head-en `70e4de5` (spesifikasjonen `spec-3-3j-fem-spoersmaal-i-staar-du-fast.md`). «is not recognized as the name of a cmdlet» og «Cannot find path … because it does not exist» står i ett spørsmål med begge svarene, i README-en og `docs/hjelp.md`, så linja over fra 3.3i om høyst 6 spørsmål gjelder ikke lenger. Hele settet: 3089 bestått og 17 hoppet over, og CI var grønn på head-en (39811006651). Begge mutantene, M1 og M2, ble fanget.

*Avgjort 2026-10-23 kl. 11:56 (gruppens svar, c):* README-prøven på en ren maskin tas neste uke (avgjørelsen under «Prioritering»).

*Avgjort 2026-10-23 kl. 16:16 (gruppens svar):* appen skal kunne startes med dobbeltklikk uten Docker, med «Start demoen» og «Start den ekte versjonen». Mangler uv, spør skriptet før det installeres i brukermappa. Den ekte versjonen spør etter nøkkelen fra EODHD første gang. CI prøver skriptet på Windows og Mac, og Docker står igjen som et valg. Gruppen spurte kl. 16:07 om en fil man laster ned og installerer som et program.

*Avgjort 2026-10-23 kl. 16:37 (gruppens svar):* tre veier prøves, hver på sin gren: dobbeltklikk med uv (3.5a), dobbeltklikk med Docker (3.5b) og et installasjonsprogram for Windows (3.5c), ikke for Mac. Gruppen velger hovedveien i «Kom i gang» før README-prøven, med Docker som reserve.

*Avgjort 2026-11-07 kl. 22:48 (gruppens svar):* videoen av demoen beholdes og lages til slutt, rett før README-prøven. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-07 kl. 23:26 (gruppens svar):* README-en beholder hva appen er, de fem stegene for dobbeltklikket og én linje om den ekte versjonen. Docker, uv, Linux, «Står du fast?» og «Mer for den som vil» flyttes uendret til `docs/installasjon.md`, og testene følger med. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 11:24 (gruppens svar):* forslagene i spørsmål 1–3 i spesifikasjonen 3.5i (`spec-3-5i-installasjonen-i-egen-fil.md`) er godtatt, og rådet anbefalte alle tre. Overskriften «Enklest: dobbeltklikk (anbefalt)» med ankeret står over de fem stegene i README-en, og setningen om demoen flyttes først i `docs/installasjon.md`. Setningen «Velg versjon», som flyttes, sier «øverst i README-en». `docs/installasjon.md` er levende som README-en og `docs/hjelp.md`, med en ny linje om det i regel 19 i `CLAUDE.md`. Svaret er ført etter instruksjonen kl. 11:27 i `docs/ai-prompts/2026-11-08.md`.

*Lagt til 2026-12-02 (story 9.29, gruppens svar kl. 01:19, rådet anbefalte det):* svaret 08.11 kl. 11:24 erstattes bare for de to kommandoene for demoen, `docker compose up --build demo` og `docker compose --profile demo down`: de står også i underpunktet «Med Docker» under «Prøv appen» i «Til faglærer» i README-en, som et unntak. Resten står: stegene, pilene og de andre kommandoene står bare i installasjonen. At Docker ble flyttet dit, står i svaret 07.11 kl. 23:26 over; det er lest i `epics.md`, og gruppens svar nevner bare svaret 08.11.

*Lagt til 2026-11-14, etter instruksjonen 12.11 kl. 17:11 og tilleggene 1–6, som føres i `docs/ai-prompts/2026-11-12.md` og `docs/ai-prompts/2026-11-13.md` med flettingen.* Story 3.3k: bildene av appen i README-en i rekkefølgen fra knapperaden, med sidene man kommer til rett etter, og bildene ved 390 px i `docs/appen/mobil/` i en egen pil, med en setning om at mobil kommer senere. Linja nederst på sidene sier at versjon 1 er ferdig (tillegg 1), og tabellen «Demoen og den ekte versjonen» får radene for forskjellene etter natten (tillegg 5). 3.3b–3.3j var brukt, så dette er 3.3k. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-3-3k-bildene-av-appen-i-readme.md`.

*Avgjort 2026-11-12 kl. 17:09 (gruppens svar):* bildene står i rekkefølgen fra knapperaden. Rådet anbefalte rekkefølgen og to nye bilder, panelet «Mine notater» åpent og første steg i «Vis meg rundt»; gruppen valgte en egen mappe for mobil, fordi den viser at sidene alt virker i smal bredde, og at mobil kan komme senere.

*Avgjort 2026-11-12 kl. 20:44 (gruppens svar, tillegg 3):* PR-en flettes uten nytt stopp, etter 9.11, og forslagene i spesifikasjonen godtas som bygget. Rådet anbefalte det.

*Lagt til 2026-11-14:* 3.3k er squash-flettet med PR #155 i `e8e226ff` 14.11 kl. 05:41, låst til head-en `5a33c9bd`, etter instruksjonen 12.11 kl. 17:11, tilleggene 1–7 og det felles tillegget i `docs/ai-prompts/2026-11-12.md`, `2026-11-13.md` og `2026-11-14.md`. Grenen ble laget fra origin/main `21876255`, etter Utført-linjene for de sju storyene den ventet på, så main måtte ikke flettes inn. Hele settet i CI (run 43557292773), alle fire jobbene grønne, også Windows, etter gruppens svar 13.11 kl. 18:24; lokalt testfilene grenen endrer eller som leser filene den endrer, og `--dokumentene`.

### Story 3.4: Demoversjonen

*Lagt til 2026-10-03, Marians beslutning kl. 18:10.*

Som **faglærer, sensor eller medstudent uten egen EODHD-nøkkel**, vil jeg kunne
prøve appen med oppdiktede tall, så jeg ser hvordan den virker uten at gruppen
deler kontoen sin.

**Oppfyller:** FR-411 · **Begrenses av:** NFR-08, `AD-7`, `AD-9`, `AD-10`, `AD-12`, `AD-21`

**Kontroll — hva testen ser etter:**
- Demokommandoen lager `data/db/demo.db` med nettsperren på (AD-8) og uten
  `EODHD_API_KEY` i miljøet
- To kjøringer med samme frø gir like baser, rad for rad
- Serien er lang nok til seks måneder i grafen og MA50 fra grafens første punkt
  (FR-201, FR-202)
- Ingen symbol eller ticker i demobasen står i `AKSJEUNIVERS`. Navnene er
  kontrollert for hånd mot Oslo Børs' liste, og datoen står i spesifikasjonen;
  lista hentes aldri av programmet
- Demokommandoen fjerner de 15 som `0003` legger inn, før den skriver noe, og
  `aksje` i demobasen er lik `DEMOUNIVERS`. Testen som holder `aksje` lik
  `AKSJEUNIVERS` i den ekte basen, står (AD-21)
- Sidene leser selskapene fra `aksje` i basen. Portene som skriver, tar lista
  som parameter, med `AKSJEUNIVERS` som standard
- Hver børsdag i serien har én rad i `vurdering` per aksje, lik det `vurder()`
  gir for serien fram til den dagen. Raden er skrevet med `skriv` uendret og
  lagerets klokke stilt på dagen (AD-7)
- Bare demokommandoen setter `PRAGMA application_id` til demoverdien
- Hver side med demobasen viser «Eksempeltall», og ingen side med en ekte base
  gjør det. Merket leses fra basen, og testen bytter bryteren uten å bytte
  basen, og omvendt
- Begge vaktene: demokommandoen nekter en base uten demomerket, også en tom
  base, og hentekommandoen og `--les-inn` nekter en demobase før første kall
- Uten bryteren åpner webserveren `data/db/ose.db`. Med bryteren åpner den
  `data/db/demo.db` og lager den aldri selv. Mangler demobasen, viser siden
  kommandoen som lager den
- Imaget har ingen base, heller ikke demobasen
- README «Kom i gang» har demoversjonen, og en test krever at kommandoen der er
  den samme som i koden (regel 19)
- **Ville feilet hvis:** merket fulgte bryteren. Da kunne en ekte base vises som
  eksempeltall, eller en demobase vises uten merket, og det er det NFR-08 forbyr

**Hovedindeksen** kommer inn i demoen i den av 2.8 og 3.4 som bygges sist.
**Legger en senere story noe til på sidene,** får den et kontrollpunkt om at
demoen viser det også.

**Åpent:** hva KI-laget gjør med demobasen (Epic 10).

*Avgjort 2026-10-05:* demoen får ferdige KI-tekster for de oppdiktede dagene,
laget med Gemma og merket med modellen. Da ser faglærer KI uten Ollama og uten
å vente.
- De ferdige tekstene ligger i en fil i repoet, fordi demobasen aldri ligger der
  (`AD-9`). Demokommandoen leser fila og skriver tekstene inn i demobasen
- En test krever at grunnlaget for hver tekst stemmer med demodagen den hører
  til (FR-602)
- Tekstene består kontrollen i FR-603, og raden har tjenesten, modellen og
  hvordan modellen kjørte (FR-604, FR-605)
- **Ville feilet hvis:** demoen endret seg, og tekstene ble stående. Da forklarer
  KI en annen dag enn den siden viser

**Avhenger av:** 2.2b, 3.1 og 3.3, ikke av 2.8. **Én økt:** avgjøres i planen.

*Rettet 2026-10-05, gruppens beslutning kl. 16:53:* 3.4 bygges uten
KI-tekster, og demoen står først i «Kom i gang». Demoen er hovedveien for
vurderingen (svaret fra hjelpelæreren, `docs/innlevering.md`, «Svaret,
2026-10-05»). Den første kommandoen i README-en starter demoen. Hvordan,
avgjøres i planen for 3.1 og 3.4, uten at webserveren lager basen selv
(FR-411). Punktene over fra «Avgjort 2026-10-05» om KI-tekstene gjelder 3.4b.

*Lagt til 2026-10-06, etter tilbakemeldingen på briefen:* punkt 3 under «Neste steg for gruppen» i [`tilbakemelding-product-brief.md`](tilbakemelding-product-brief.md).
- README-oppskriften er fulgt fra start til slutt på en maskin som ikke har hatt repoet eller imaget før, uten nøkler. Dato, maskin og det som ikke stemte, føres i `docs/kvalitetssikring.md`. Prøven gjentas før innleveringen
- **Ville feilet hvis:** README-en bare var prøvd på maskinen den ble skrevet på

*Lagt til 2026-10-08, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, punkt 4.4), godkjent av Marian kl. 08:04:* alt i v1 skal kunne vises i demoen (tilbakemeldingen 06.10). Kontrollpunktene gjelder det som er bygget når 3.4 bygges, og en senere story legger til sitt eget, som avsnittet over sier.
- Demobasen har minst én aksje som er tatt ut av lista, én merket «Utenfor målingen», noen målte omsetninger, oppdiktede eks.datoer merket «Eksempeltall», og vurderinger nok til at signaldagene, merket for endret signalstyrke og «Velg dag» har noe å vise
- Lista i demoen kan byttes, og siden viser «x av 18», men det hentes aldri
- Når 2.11 er bygget, byttes testen som holder `aksje` lik `AKSJEUNIVERS`, mot den i 2.11
- **Ville feilet hvis:** en funksjon i v1 bare kunne vises med ekte data og nøkkel

*Ferdig 2026-10-10:* flettet i `0ed87be`, PR #26, og `59c0baf`, PR #27. README-prøven 13.–16.10 gjenstår (§9 i `docs/kvalitetssikring.md`).

*Lagt til 2026-10-11, Marians beslutning:* README-en skrives om for en som aldri har brukt Docker eller et terminalvindu, med steg, bilder og «Hvis noe går galt», før README-prøven (PR 3). Grunnen: Marian fant ikke ut hvor kommandoene skulle skrives. Bildet av demosiden tas etter 8.0d.

*Lagt til 2026-10-12:* PR 3 er flettet i `4464a10`, PR #30. README-en har en tabell over de to versjonene, felles steg 1–4, den ekte versjonen og demoen, «Står du fast?» og `docs/hjelp.md`, uten bilder (svar 4 11.10). README-prøven 13.–16.10 gjenstår (§9 i `docs/kvalitetssikring.md`).

*Lagt til 2026-10-13 (story 8.0e, PR 2):* README-prøven tas etter at 8.0d er flettet, så testeren ser det nye utseendet, og ikke 13.–16.10 (beslutningen kl. 23:40, §9 i `docs/kvalitetssikring.md`).

*Lagt til 2026-10-14 (gruppen kl. 22:19 og 22:25):* README-prøven tas når mest mulig av rekkefølgen etter 8.0d er bygget (se «Prioritering» øverst), og senest én uke før innleveringen. Det erstatter linja over om at prøven tas etter at 8.0d er flettet.

*Lagt til 2026-10-17 kl. 19:03:* demoen viser alle 10 fargekombinasjonene av de tre sjekkene på siste demodag (beslutningen 16.10 kl. 21:49 under story 2.12), flettet i `f21f927`, PR #58. Spesifikasjonen er `spec-3-4-alle-ti-kombinasjonene-paa-siste-demodag.md`. CI var grønn på head-en `33ca133` (kjøring 39051824634) og på main (39051953417).

*Avgjort 2026-10-21 kl. 23:09 (gruppens svar):* historikken i demoen («Signalet dag for dag», 2.7b) viser det samme bildet som den ekte: signal bare fra en startdag noen uker før siste demodag, og «ikke vurdert» før. Det må passe med de 10 fargekombinasjonene på siste demodag (avgjørelsen 16.10 kl. 21:49, 3.4) og KI-tekstene i demoen (3.4b).

*Avgjort 2026-10-22 kl. 18:20 (gruppens svar):* historikken i demoen som den ekte (avgjørelsen 2026-10-21 kl. 23:09, U45 i `docs/ux-logg.md`) bygges nå, før 8.6, i spesifikasjonen 3.4c.

*Lagt til 2026-10-22 kl. 20:03:* historikken i demoen som den ekte er squash-flettet i `9359a70`, PR #88, låst til head-en `d58ba83` (spesifikasjonen `spec-3-4c-historikken-i-demoen.md`). Vurderingene i demoen skrives bare fra mandag 21.09, tre uker før siste demodag 09.10, og dagene før står som «ikke vurdert», slik den ekte versjonen viser dagene før første henting. Kursene, de 10 fargekombinasjonene og KI-tekstene på 09.10 er som før. En demobase fra før sier fra og viser kommandoen som lager den på nytt. Hele settet: 3097 bestått og 17 hoppet over, og CI var grønn på head-en (39827715260). Alle tre mutantene, M1–M3, ble fanget.

*Avgjort 2026-10-22 kl. 20:11 (gruppens svar):* fotnoten for «ikke vurdert» (det åpne punktet ECH2 i spesifikasjonen 3.4c) får to tekster. Den ekte versjonen: «Ikke vurdert»: signalet lagres bare den kvelden kursene hentes, og regnes aldri ut bakover. Det gjelder dagene før første henting, og dager der kursene er lest inn med --les-inn. Demoen: «Ikke vurdert»: i demoen starter vurderingene mandag 21.09, slik den ekte versjonen har signal fra første henting. Datoen i demoteksten kommer fra `STARTDAG` i `src/demo.py`. Det bygges i spesifikasjonen 3.4d.

*Avgjort 2026-10-22 kl. 23:19 (gruppens svar):* den ekte teksten i fotnoten blir «Ikke vurdert»: signalet lagres bare den kvelden kursene hentes, og regnes aldri ut bakover. Det gjelder dagene før første henting, kvelder uten henting, og dager der kursene er lest inn med --les-inn. Den erstatter den ekte teksten fra kl. 20:11, og demoteksten står.

*Avgjort 2026-10-23 kl. 11:44 (gruppens svar, b):* fotnoten står også på børsometeret når en rute sier «ikke vurdert», med samme tekster.

*Lagt til 2026-10-23 kl. 13:45:* fotnoten for «ikke vurdert» er squash-flettet i `544648f`, PR #90, låst til head-en `3b10267` (spesifikasjonen `spec-3-4d-fotnoten-ikke-vurdert.md`). Fotnoten står i én felles mal på aksjesiden, oversikten og børsometeret, med den ekte teksten fra kl. 23:19 og demoteksten fra kl. 20:11, og datoen i demoteksten kommer fra `STARTDAG` gjennom `tallformat.py`. Hele settet på `3b10267`: 3219 bestått og 17 hoppet over. CI var grønn på head-en (39948115771). Mutantene M1–M3 og c M1–c M2 ble fanget. Demoteksten for en rad som mangler etter 21.09 står som åpent punkt i spesifikasjonen.

*Avgjort 2026-10-23 kl. 15:53 (gruppens svar):* små funn fra en gjennomgang rettes med en gang, ikke senere, og først de to åpne punktene i spesifikasjonen 3.4d.

*Avgjort 2026-10-23 kl. 19:10 (gruppens svar):* setningen i fotnoten står når dagen som vises, er siste børsdag fram til i dag, med samme regel som lagringen bruker (`innevaerende_boersdag` i `src/boersdag.py`), og den lyder: «Signalet for denne dagen kan fortsatt lagres hvis hentingen kjøres ferdig før neste børsdag.» Den erstatter vilkåret og setningen fra instruksjonen kl. 16:06, så ECH1 og BH2 i spesifikasjonen 3.4e er avgjort.

*Lagt til 2026-10-23 kl. 19:44:* fotnoten etter startdagen i demoen og for inneværende børsdag er squash-flettet i `e772cc6`, PR #91, låst til head-en `a1ed96f` (spesifikasjonen `spec-3-4e-fotnoten-etter-startdag.md`). Demoteksten står bare for en dag før `STARTDAG`, og setningen om at signalet kan lagres står når en av dagene er inneværende børsdag, etter svarene kl. 15:53 og 19:10. Hele settet på `a1ed96f`: 3250 bestått og 17 hoppet over. CI var grønn på head-en (39996686215). Mutantene M1–M3 ble fanget. Flere datoer på oversikten (BH4, ECH1 fra gjennomgangen 23.10 kveld) står som åpent punkt i spesifikasjonen.

*Avgjort 2026-10-23 kl. 20:27 (gruppens svar):* setningen i fotnoten sier datoen, for eksempel «Signalet for fredag 23.10 kan fortsatt lagres hvis hentingen kjøres ferdig før neste børsdag.», så den er klar når flere dager står «ikke vurdert» på oversikten (BH4 og ECH1 fra gjennomgangen 23.10 kveld). Den erstatter «denne dagen» fra svaret kl. 19:10, og bygges som 3.4f.

*Avgjort 2026-10-24 kl. 11:48 (gruppens svar):* alle lenker ut av appen åpnes i en ny fane.

*Avgjort 2026-10-24 kl. 11:58 (gruppens svar):* i demoen går knappen til investorsiden til en egen side i appen, med en logo med tekst i en sirkel og en tegning laget av KI, fordi selskapene er oppdiktet. I den ekte versjonen går den til selskapets egen side.

*Avgjort 2026-10-24 kl. 12:01 (gruppens svar):* både logoen og tegningen, med litt nerdehumor om navnet eller bransjen, ikke grov.

*Avgjort 2026-10-24 kl. 12:37 (gruppens svar):* bransjesymbolet fra appen står i logoen, og navnene har ulike skrifter.

*Avgjort 2026-10-24 kl. 12:39 (gruppens svar):* tegneserieaktig strek, men ikke for mye.

*Avgjort 2026-10-24 kl. 12:51 (gruppens svar):* ikke vannmerke.

*Avgjort 2026-10-24 kl. 13:02 (gruppens svar):* «Illustrasjon laget av KI» rett under tegningen, snakkeboblen nær den som snakker, tegningen på samme sted på alle sidene, ingen tekst som overlapper, og en lenke tilbake til aksjesiden øverst.

*Avgjort 2026-10-24 kl. 13:03 (gruppens svar):* navnene skrives aldri med små bokstaver.

*Godkjent 2026-10-24 kl. 13:43 (gruppens svar):* de 15 tegningene i `docs/bilder/investorsider/`.

*Avgjort 2026-10-24 kl. 15:21 (gruppens svar):* på aksjesiden er lenken til investorsiden et kort, «Mer om ‹navn›», med den samme logoen i 64 px og grå ring, fordi gul betyr «skilte seg ut». Logoen står ikke i lista på forsiden.

*Rettet 2026-10-24:* kanten for dem som skilte seg ut er oransje, ikke gul, som linja kl. 15:21 sier: sterk oransje (`--oransje`, #F2B53A) ved 3 av 3 og lys oransje (`--lys-oransje`, #F8DE9C) ved 2 av 3. Den grå ringen står: ringen i logoen har samme farge som kanten ved 3 av 3, og gult (`--gul-symbol`) betyr 3 av 3.

*Ferdig 2026-11-14 (story 9.13, tillegg 3 til 2.17 kl. 21:15 i `docs/ai-prompts/2026-11-14.md`, etter gruppens svar 14.11 kl. 17:45 og 21:07):* 3.4 er done. Demoversjonen er flettet og bygget ut i 3.4b–3.4h, og README-en og bildene av den er ferdige i 3.3k. Det eneste storyen ventet på, var README-prøven på en ren maskin (§9 i `docs/kvalitetssikring.md`). Den gjenstår, og står som et punkt i `issues.md` og i vurderingsmatrisen (spørsmål 1 i `spec-9-13-dokumentrunden-etter-v1-1.md`).

*Rettet 2026-11-15 (gruppens svar 15.11 kl. 05:20, spørsmål 1 i `spec-9-13-dokumentrunden-etter-v1-1.md`, rådet anbefalte det):* linja over gjelder ikke lenger. Gruppen holder fast ved avgjørelsen 12.11 kl. 20:04 og 20:06 under story 9.11: 3.4 er tilbake i review og blir done når README-prøven på en ren maskin er tatt og ført (§9 i `docs/kvalitetssikring.md`). Prøven står som et punkt i `issues.md`.

### Story 3.4b: KI-tekstene i demoen

*Lagt til 2026-10-05, gruppens beslutning kl. 16:53.*

Som **faglærer eller sensor**, vil jeg se KI-teksten i demoen, så jeg ser hva
KI-laget gjør uten Ollama og uten å vente.

**Oppfyller:** FR-411 for KI-tekstene · **Begrenses av:** FR-602, FR-603,
FR-604, FR-605, `AD-8`, `AD-9`

**Kontroll — hva testen ser etter:**
- Demoen får ferdige KI-tekster for de oppdiktede dagene, laget med Gemma og
  merket med modellen
- De ferdige tekstene ligger i en fil i repoet, fordi demobasen aldri ligger der
  (`AD-9`). Demokommandoen leser fila og skriver tekstene inn i demobasen
- En test krever at grunnlaget for hver tekst stemmer med demodagen den hører
  til (FR-602)
- Tekstene består kontrollen i FR-603, og raden har tjenesten, modellen og
  hvordan modellen kjørte (FR-604, FR-605)
- **Ville feilet hvis:** demoen endret seg, og tekstene ble stående. Da forklarer
  KI en annen dag enn den siden viser

**Avhenger av:** 3.4, 10.2 og 10.3. **Én økt:** ja.

*Avgjort 2026-10-17 kl. 22:06 (gruppens svar i chatten med rådet):* KI-tekstene i demoen (story 3.4b) bygges søndag 18.10 rett etter de to README-PR-ene og før 2.9b, fordi demoen i dag ikke har noen KI-tekst.

*Lagt til 2026-10-18 kl. 20:55:* KI-tekstene i demoen er flettet i `ab81d3f`, PR #69 (spesifikasjonen `spec-3-4b-ki-tekstene-i-demoen.md`). 13 rader for siste demodag, laget én gang med `gemma4:e4b`, og alle besto kontrollen. Ordlista gjelder ikke KI-teksten før prompten versjon 3 (gruppens svar kl. 20:08). CI var grønn på head-en `8d632b0` (kjøring 39156153956) og på main (39156267219).

### Story 3.4h: Investorsidene i demoen

*Lagt til 2026-11-06 kl. 23:54, etter svarene 24.10 under story 3.4.* Navnet 3.4h er fra instruksjonen 24.10 kl. 15:30 i `docs/ai-prompts/2026-10-24.md` og `docs/bilder/investorsider/LESMEG.md`, men storyen sto ikke her eller i `sprint-status.yaml` før nå.

Som **faglærer eller sensor**, vil jeg kunne følge lenken til investorsiden i demoen til en side for det oppdiktede selskapet, så jeg ser hva lenken gjør uten at den går til et selskap som ikke finnes.

**Oppfyller:** FR-411 for lenken til investorsiden (10.5) · **Begrenses av:** NFR-06

Oppsettet, de 15 tegningene, skriftene og plassen til snakkeboblene står i `docs/bilder/investorsider/LESMEG.md`. Kontrollpunktene settes i spesifikasjonen.

**Bygger på svarene 24.10 under story 3.4** (ført der i `408c15e` og `2025f2e`):
- *Avgjort 2026-10-24 kl. 11:48 (gruppens svar):* alle lenker ut av appen åpnes i en ny fane.
- *Avgjort 2026-10-24 kl. 11:58 (gruppens svar):* i demoen går knappen til investorsiden til en egen side i appen, med en logo med tekst i en sirkel og en tegning laget av KI, fordi selskapene er oppdiktet. I den ekte versjonen går den til selskapets egen side.
- *Avgjort 2026-10-24 kl. 12:01 (gruppens svar):* både logoen og tegningen, med litt nerdehumor om navnet eller bransjen, ikke grov.
- *Avgjort 2026-10-24 kl. 12:37 (gruppens svar):* bransjesymbolet fra appen står i logoen, og navnene har ulike skrifter.
- *Avgjort 2026-10-24 kl. 12:39 (gruppens svar):* tegneserieaktig strek, men ikke for mye.
- *Avgjort 2026-10-24 kl. 12:51 (gruppens svar):* ikke vannmerke.
- *Avgjort 2026-10-24 kl. 13:02 (gruppens svar):* «Illustrasjon laget av KI» rett under tegningen, snakkeboblen nær den som snakker, tegningen på samme sted på alle sidene, ingen tekst som overlapper, og en lenke tilbake til aksjesiden øverst.
- *Avgjort 2026-10-24 kl. 13:03 (gruppens svar):* navnene skrives aldri med små bokstaver.
- *Godkjent 2026-10-24 kl. 13:43 (gruppens svar):* de 15 tegningene i `docs/bilder/investorsider/`.
- *Avgjort 2026-10-24 kl. 15:21 (gruppens svar):* på aksjesiden er lenken til investorsiden et kort, «Mer om ‹navn›», med den samme logoen i 64 px og grå ring, fordi gul betyr «skilte seg ut». Logoen står ikke i lista på forsiden.
- *Rettet 2026-10-24:* kanten for dem som skilte seg ut er oransje, ikke gul, som linja kl. 15:21 sier: sterk oransje (`--oransje`, #F2B53A) ved 3 av 3 og lys oransje (`--lys-oransje`, #F8DE9C) ved 2 av 3. Den grå ringen står: ringen i logoen har samme farge som kanten ved 3 av 3, og gult (`--gul-symbol`) betyr 3 av 3.

**Avhenger av:** 3.4 og 10.5.

*Avgjort 2026-11-06 kl. 23:51 (gruppens svar):* investorsidene med tegningene bygges i demoen, og lenken til investorsiden nederst på aksjesiden går dit i demoen, i samme fane og uten pil.

*Avgjort 2026-11-07 kl. 08:57 (gruppens svar):* lenken til investorsiden er boblen nederst på aksjesiden i begge versjonene, og logoen står bare på demosiden. Det erstatter kortet «Mer om ‹navn›» fra svaret 24.10 kl. 15:21 over. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 09:10 i `docs/ai-prompts/2026-11-07.md`.

*Svar 2026-11-07 kl. 10:33 (gruppens svar):* forslagene i spørsmål 1–10 i `spec-3-4h-investorsidene-i-demoen.md` er godtatt, og teksten nederst på investorsiden blir «Oppdiktet selskap i demoen. I den ekte versjonen åpner lenken på aksjesiden selskapets egen investorside i en ny fane.», fordi kortet ble en boble 07.11 kl. 08:57. Rådet anbefalte begge. Svaret er ført etter instruksjonen kl. 10:38 i `docs/ai-prompts/2026-11-07.md`.

*Lagt til 2026-11-07:* 3.4h er flettet med PR #120 i `7565651f` kl. 23:33, låst til head-en `c994f368` (main flettet inn), etter instruksjonen kl. 23:27 i `docs/ai-prompts/2026-11-07.md`. CI var grønn på head-en (run 42420820179) og på flettecommiten (run 42421144454), med 4562 bestått og 31 hoppet over i jobben `pytest` på flettecommiten. Hele settet lokalt på grenen: 4568 bestått, 24 hoppet over og 0 feilet før `ac0944f9`, og fil for fil 4569 bestått, 24 hoppet over og 0 feilet før `72efb6e8`. Story 3.4h er done.

*Ønske 2026-11-08 kl. 23:59 (gruppens ønske):* README-en mangler et bilde av investorsiden i demoen, den man kommer til fra aksjesiden. Bildet tas som de andre i `docs/appen/` og står under «Bilder av appen (demoen)». Ønsket er ført etter instruksjonen kl. 00:30 i `docs/ai-prompts/2026-11-09.md`.

*Ønske 2026-11-09 kl. 22:01 (gruppens ønske):* bildet av investorsiden for BRFE står rett under bildet av aksjesiden i «Bilder av appen (demoen)», fordi man kommer dit fra aksjesiden, og et nytt bilde av investorsiden ved 390 px står sist blant bildene ved 390 px, med bildetekst og alt-tekst som de andre der. Ønsket er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`, i tillegg 5 kl. 22:08.

---

### Story 3.5: Start med dobbeltklikk

*Lagt til 2026-10-23, etter gruppens svar kl. 16:16 og 16:37 (avgjørelsene under «Prioritering» og story 3.3).*

Som **faglærer, sensor eller en annen bruker uten Docker**, vil jeg starte
demoen eller den ekte versjonen med et dobbeltklikk, så jeg slipper å skrive
kommandoer.

**Oppfyller:** svarene kl. 16:16 og 16:37 · **Begrenses av:** `AD-9`, `AD-10`,
regel 10 og 22 i `CLAUDE.md`

**Tre veier, hver på sin gren (svaret kl. 16:37):**
- **3.5a:** dobbeltklikk med uv, uten Docker. Mangler uv, spør skriptet før det
  installeres i brukermappa (svaret kl. 16:16).
- **3.5b:** dobbeltklikk med Docker.
- **3.5c:** et installasjonsprogram for Windows, ikke for Mac.

Gruppen velger hovedveien i «Kom i gang» før README-prøven, med Docker som
reserve. Til da endres ikke «Kom i gang».

**Kontroll — hva testen ser etter:**
- «Start demoen» og «Start den ekte versjonen» finnes for Windows og Mac
- Webserveren binder bare 127.0.0.1, aldri med debug
- Den ekte versjonen spør etter nøkkelen fra EODHD første gang, og nøkkelen
  vises aldri og skrives bare til `.env`
- CI prøver «Start demoen» på Windows og Mac (svaret kl. 16:16)
- **Ville feilet hvis:** et skript startet serveren på alle adresser, eller
  skrev ut nøkkelen

**Avhenger av:** 3.3 og 3.4. **Én økt:** én per vei.

*Avgjort 2026-10-23 kl. 23:31 (gruppens svar):*
- a) «Start den ekte versjonen» kjører hentingen før webserveren, og
  dobbeltklikket er den bevisste handlingen. FR-401 og AD-10 får hver en
  datert linje om at regelen står: webserveren henter aldri, og er det
  ingenting nytt å hente, gir dobbeltklikket 0 kall (FR-402).
- b) I en mappe med `.git` stopper den ekte versjonen og viser til «Download
  ZIP» og egen nøkkel, så et dobbeltklikk i en klon aldri henter med gruppens
  nøkkel. Det erstatter vernet «bare fra main» (VG1 og ECH9 i triagen i
  `spec-3-5a-dobbeltklikk-med-uv.md`).

*Lagt til 2026-10-24 kl. 13:06:* 3.5a, start med dobbeltklikk med uv, uten Docker, er squash-flettet i `afbc0af`, PR #92, låst til head-en `d902e22` (spesifikasjonen `spec-3-5a-dobbeltklikk-med-uv.md`). Etter svaret 23.10 kl. 23:31 stopper «Start den ekte versjonen» i en mappe med `.git`, også på main. Gruppens prøve 24.10 var «Download ZIP» av grenen og «Start demoen» på Windows. «Kom i gang» er uendret til gruppen har valgt hovedvei, og 3.5b og 3.5c står igjen.

*Avgjort 2026-10-24 kl. 12:04 (gruppens svar):* kjører den andre versjonen av OSE Signal, stopper skriptet den og sier det; et annet program stoppes aldri, og vinduet sier hva man gjør.

*Avgjort 2026-10-24 kl. 12:11 (gruppens svar):* forprøve av den ekte versjonen i en ZIP-kopi på gruppens PC med egen testkonto før README-prøven; nøkkelen bare i ZIP-mappa, som slettes etterpå.

*Lagt til 2026-10-24 kl. 17:41:* 3.5d, funnene fra forprøven av den ekte versjonen 24.10, er squash-flettet i `5e01a4f`, PR #94, låst til head-en `a48c5de` (spesifikasjonen `spec-3-5d-funn-fra-forproeven.md`). Vinduet sier hvor nøkkelen står og hvordan den limes inn, meldingene har æ, ø og å, webserveren har 8 tråder, og kjører OSE Signal fra samme mappa på porten, stopper skriptet den før uv. Alt annet stoppes aldri. Om stoppen skal flyttes til rett før webserveren (BH5 i triagen), og kommandolinja på Mac, står åpent i spesifikasjonen.

*Avgjort 2026-10-25 kl. 11:32 (gruppens svar):*
- a) Dobbeltklikket (3.5a) er den anbefalte hovedveien i «Kom i gang», Docker
  den andre og uv i terminalen den tredje. Dockerfilen og `compose.yaml`
  leveres som før.
- b) 3.5b og 3.5c bygges ikke: demoen virket i gruppens prøve 24.10,
  forprøvens funn er rettet i 3.5d, og Docker er reserven.

*Innspill kl. 11:26:* tre veier etter behov, og dobbeltklikket som egen del.
Resten ryddes etter alle testene.

*Avgjort kl. 11:49:* dobbeltklikket bruker bare uv, også når Docker kjører.

*Avgjort 2026-10-24 kl. 20:00 (gruppens svar, ført 26.10 fra instruksjonen kl. 09:57):* kjører den andre versjonen av OSE Signal fra samme mappe, stoppes den rett før webserveren startes, ikke før uv og hentingen, så den kjører videre hvis noe feiler før det. Et annet program på porten sjekkes fortsatt før uv og stoppes aldri. Det endrer «før uv og hentingen» i punkt d) i 3.5d. Svaret 25.10 kl. 20:00, «BH5 står åpent», gjaldt loggen for 24.10, fordi stoppen ikke var bygget.

*Lagt til 2026-10-26 kl. 10:34:* 3.5e, den andre versjonen stoppes rett før webserveren, er squash-flettet i `dbfa0b9`, PR #100, låst til head-en `2e8f347` (spesifikasjonen `spec-3-5e-stopp-foer-webserveren.md`). Porten sjekkes før uv, og et annet program stopper skriptet der. Den andre versjonen fra samme mappe stoppes rett før webserveren, så den kjører videre hvis skriptet stopper før det. BH5 i triagen til 3.5d er lukket.

*Lagt til 2026-10-26 kl. 13:32:* 3.5f, hovedveien i «Kom i gang», er squash-flettet i `8cd20b3`, PR #101, låst til head-en `e5f65f5` (spesifikasjonen `spec-3-5f-hovedveien.md`). Etter svaret 25.10 kl. 11:32 og innspillet kl. 11:26 heter overskriften «Kom i gang: nedlasting og installasjon», med ankeret `kom-i-gang` beholdt. «Velg vei etter hva du har» lenker rett inn til dobbeltklikket (anbefalt), «Med Docker Desktop» og «Uten Docker, med uv». Dobbeltklikket er en egen del først, med den direkte ZIP-lenken, og «Mappestruktur» forklarer hver fil og mappe i rota. `docs/hjelp.md` og §9 i kvalitetssikringen følger, med Docker som reserve.

*Avgjort 2026-10-26 kl. 23:00 (gruppens svar):* «Kom i gang» er for lang. Dobbeltklikket blir fem korte nummererte steg: last ned med den direkte lenken, pakk ut, åpne G74-lund-osen-main og dobbeltklikk «Start demoen», svar j når vinduet spør om uv, og nettleseren åpner appen, og lukk vinduet for å stoppe. Under stegene én linje om advarselen første gang på Windows og Mac, og én om den ekte versjonen. Alt annet står bak piler eller i `docs/hjelp.md`, og ingenting forsvinner. Det går foran innspillet 25.10 kl. 11:26 om at resten ryddes etter testene.

*Avgjort 2026-10-27 kl. 06:09 (gruppens svar)* om funnene i triagen til 3.5g (`spec-3-5g-kortere-kom-i-gang.md`):
- a) En tredje kort linje under stegene: «Linux: bruk Docker eller uv, under.» (BH3)
- b) Hver henvisning til et steg under «Står du fast?» sier hvilken vei den gjelder, som «steg 4 med Docker». (ECH7)
- c) Radene D1–D6 i §9 i kvalitetssikringen følger de fem stegene og linjene under dem. (VG5)
- d) 3.5g flettes når alt er grønt.

*Avgjort 2026-10-28 kl. 11:19 og 11:23 (gruppens svar):*
- e) Veiene står hver for seg, som i 3.5g, men tabellen «Demoen og den ekte versjonen» står uten pil under «Innhold», før «Til faglærer», så de to versjonene og hva som er laget, synes med en gang. Kl. 11:19 sto den etter stegene; svaret kl. 11:23 gjelder.
- f) «Til faglærer» kortes ned i en egen endring etter 3.5g.

*Lagt til 2026-12-04 (story 9.31, gruppens svar 03.12 kl. 21:57 og 21:59):* punkt e er erstattet: tabellen «Demoen og den ekte versjonen» står bak en knapp etter «Til faglærer», ikke uten pil før den. Ankeret og linja over tabellen står synlig. De andre punktene står.

*Lagt til 2026-12-04 (story 9.32, gruppens svar 04.12 kl. 18:42–18:48):* tre av radene, Kurser, Trenger og KI-tekst, står igjen uten knapp, rett under linja, etter «Til faglærer». De sju andre står bak knappen.

*Lagt til 2026-10-28 kl. 20:01:* 3.5g, «Kom i gang» med fem steg og resten bak piler, er squash-flettet i `27ccf82`, PR #103, låst til head-en `0f91a8f` (spesifikasjonen `spec-3-5g-kortere-kom-i-gang.md`), med a, b, c og e over. Tabellen «Demoen og den ekte versjonen» står uten pil før «Til faglærer», og f står igjen.

*Avgjort 2026-10-29 kl. 19:36 (gruppens svar):*
- a) «Til faglærer» blir fire korte punkter med alle lenkene: prøv appen, testene, dokumentene og prosessen. Ingen lenke forsvinner.
- b) Pila «Demoen og den ekte versjonen» under stegene heter «Velg vei: dobbeltklikk, Docker eller uv», og tabellen øverst beholder navnet (BH7).
- c) Ventingen første gang står i steg 4 som nå, ikke i et eget steg (BH4).
- d) Linja «Linux» får en egen rad D7 i §9 i kvalitetssikringen, som sjekker at lenkene til Docker og uv virker (BH9).

*Lagt til 2026-10-30 kl. 12:55:* 3.5h, «Til faglærer» med fire punkter og BH4, BH7 og BH9 fra 3.5g, er squash-flettet i `a3e6057`, PR #107, låst til head-en `83c9bbf` (spesifikasjonen `spec-3-5h-til-faglaerer.md`), med CI 41051154071 grønn. a, b og d er gjort, og c står som før.

*Lagt til 2026-11-08:* 3.5i er flettet med PR #121 i `17b940ef` kl. 13:06, låst til head-en `53f56638`, etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`. CI var grønn på head-en (run 42478404253), med 4566 bestått og 31 hoppet over i jobben `pytest`. Hele settet lokalt på grenen: 4573 bestått, 24 hoppet over og 0 feilet tre ganger, siste før `4d1656f7`. BH1 er lukket med gruppens svar kl. 12:57. VG2 (raden D7 og innledningen til §9 i `docs/kvalitetssikring.md`) og VG3 (morgensjekken) tas på main etter flettingen. Story 3.5i er done.

---

### Story 3.6: Ikonet og snarveien

*Lagt til 2026-11-11, etter instruksjonen for del C (limt inn 10.11 kl. 17:23) i `docs/ai-prompts/2026-11-10.md`.* 3.6 var neste ledige nummer i Epic 3.

Som **bruker i Windows**, vil jeg starte appen fra en snarvei med appens ikon på skrivebordet og kjenne den igjen i fanen, så jeg slipper å lete fram mappa og dobbeltklikke startfila.

Spesifikasjonen er `spec-3-6-ikonet-og-snarveien.md`.

*Avgjort 2026-11-10 kl. 14:07 (gruppens svar):* appen får et ikon laget av logoen i toppen, og en snarvei «OSE Signal» på skrivebordet i Windows. Rådet anbefalte det.

*Plan for en senere versjon (svaret kl. 14:07):* mobil kommer i en senere versjon, fordi appen bare svarer på 127.0.0.1. README-en og `docs/installasjon.md` sier det.

*Avgjort 2026-11-10 kl. 15:57 (gruppens svar):* gruppen blir vurdert på demoen, så alt nytt skal kunne ses der uten nøkkel. Startskriptet for demoen tilbyr også snarveien, med et eget navn, «OSE Signal (demo)». Rådet anbefalte det.

*Avgjort 2026-11-11 kl. 13:47 (gruppens svar):* ja til ikonet som bygget (spørsmål 1) og til forslagene i spørsmål 2–7 i spesifikasjonen. Når snarveien starter en annen kopi som finnes, skal startskriptet si hvilken mappe den peker på og spørre én gang om den skal starte denne kopien i stedet (spørsmål 8). Del C flettes når svarene er bygget, gjennomgått og CI er grønn, uten at gruppen ser på den igjen. Rådet anbefalte det.

*Avgjort 2026-11-11 kl. 13:49 (gruppens svar):* README-en får en fjerde liste under «Status», «Ekstra, ferdig», og brukertesten flyttes fra «Neste i v1» til setningen om det som er ferdig rundt appen, fordi «Ferdig» lister det appen kan. Rådet anbefalte det.

*Lagt til 2026-11-11:* 3.6 er flettet med PR #144 i `078c7c28` kl. 15:21, låst til head-en `11998215` (main flettet inn), etter instruksjonen kl. 14:26 i `docs/ai-prompts/2026-11-11.md` og gruppens svar 11.11 kl. 13:47 og 13:49. Hele settet lokalt i åtte deler før pushen kl. 15:15 (`date`), hver del bare når ingen annen pytest kjørte: 5166 bestått, 25 hoppet over og 0 feilet, til sammen de 5191 som `pytest --collect-only` finner. CI var grønn på head-en (run 43036831538), med 5143 bestått og 48 hoppet over i jobben `pytest`, og steget «Snarveien på Windows» kjørte 29 tester uten at noen ble hoppet over. Treet på main etter `git pull --ff-only` er likt treet på `11998215`. Ingen funn på middels eller over sto åpne.

### Story 3.7: Snarveien spør før nettleseren, og KI-teksten på en ny PC

*Lagt til 2026-11-12, etter instruksjonen «Ny liten story etter 3.6: snarveien spør før nettleseren åpnes» (limt inn 12.11 kl. 16:48) og tillegg 1–4, som føres i `docs/ai-prompts/2026-11-12.md` med flettingen.* 3.7 var neste ledige nummer i Epic 3.

Som **bruker i Windows**, vil jeg se spørsmålet om snarveien før nettleseren dekker vinduet, og få KI-teksten på en ny PC uten å lese installasjonen først, så appen virker som lovet første gang.

Spesifikasjonen er `spec-3-7-snarveien-spoer-foer-nettleseren.md`.

*Avgjort 2026-11-11 kl. 22:07 (gruppens svar):* snarveien spør før nettleseren åpnes, og får vinduet ikke svar innen 30 sekunder, lages ingen snarvei, og den tilbys igjen neste gang (rettelsen fra rådet 12.11, tillegg 4). Funnet fra demoprøven 11.11 kl. 22:06: snarveien kom ikke på skrivebordet, fordi spørsmålet sto i vinduet bak nettleseren. Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 16:32 (gruppens svar, tillegg 1):* KI-teksten står på når den ekte versjonen installeres på en ny PC: `.env.example` har `OSE_KI_TJENESTE=lokal`, og uten modell sier hentingen det i én linje, og sidene sier at teksten lages når maskinen har en modell, med lenke til installasjonen. Det retter svar 5 under Epic 10. Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 16:41 (gruppens svar, tillegg 2):* startskriptet tilbyr å hente Gemma første gang den ekte versjonen startes, som planen 05.10 sa (FR-608). Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 16:46 (gruppens svar, tillegg 3):* spørsmålet tilbyr også egen API-nøkkel til Gemini, Anthropic eller OpenAI. Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 19:06 (gruppens svar på spørsmålene i PR #148, tillegg 5):* alle 26 forslag i spesifikasjonen godtas som bygget, også spørsmål 26: lenken «Slik slår du den på» får fargen til teksten rundt, med understrek, som de andre lenkene i appen. Funnene som sto åpne til svaret (ECH3, ECH4, ECH5 og ECH13), er lukket. PR #148 flettes etter 8.27. Rådet anbefalte det.

*Avgjort 2026-11-13 kl. 10:18 (gruppens svar, tillegg 6):* 3.7 flettes før 8.27, med main slik den er, med 8.26, så README-prøven på en ny PC kan starte tidligere. Rekkefølgen blir 3.7, 10.11, 8.27 og 8.19. Rådet anbefalte det.

*Lagt til 2026-11-13:* 3.7 er flettet med PR #148 i `b565ccd0` kl. 11:29, låst til head-en `816f0be0` (main med 8.26 flettet inn), etter instruksjonen 12.11 kl. 16:48 og tillegg 1–5 i `docs/ai-prompts/2026-11-12.md` og tillegg 6 i `docs/ai-prompts/2026-11-13.md`. Hele settet lokalt i åtte deler kl. 10:33–10:57 (`date`), hver del bare når ingen annen pytest kjørte: 5612 bestått, 24 hoppet over og 0 feilet, til sammen de 5636 som `pytest --collect-only` finner. CI var grønn på head-en (run 43407401615), med 5537 bestått og 99 hoppet over i jobben `pytest`, og steget «Snarveien og KI-spørsmålet på Windows (3.7)» kjørte 60 tester uten at noen ble hoppet over. Treet på main etter `git pull --ff-only` er likt treet på `816f0be0`. Spørsmål 26 ble dekket av regelen for lenker fra 8.26, og alle 16 bildene i `docs/appen/` var like etter flettingen. Ingen funn på middels eller over sto åpne.

---

## Epic 4: KI kan tas i bruk uten å bryte godkjenningen

*Lagt til 2026-10-15 (gruppens svar på de ti spørsmålene i planen for KI-laget, instruksjonen kl. 15:53):* svarene er beslutninger. De som gjelder Epic 4:
- Svar 2: raden i `KILogg` står når den finnes, også når modellen feilet (FR-604).
- Svar 6: `0005` gir plass til dagsteksten i 10.6, med en dato som eneste emne. Et emne er da en meldings-id (plan A), et `(symbol, dato)`-par (plan B) eller en dato alene (FR-607).
- Svar 9: 4.0 er første PR i KI-laget.

Alle ti svarene står under Epic 10.

### Story 4.0: Nettsperren dekker hele testkjøringen

*Lagt til 2026-09-24.*

Som **gruppe**, vil vi at ingen del av testkjøringen kan nå nettet, så en
modelltjeneste som tas inn i Epic 4, ikke kan sende noe ut fra en test.

**Oppfyller:** — *(grunnlag for NFR-01)* · **Begrenses av:** `AD-8`

**Grunnen:** sperren i `tests/conftest.py` er en autouse-fixture med
funksjonsscope, og gjelder bare inne i testfunksjonene. Gruppen prøvde 23.09 en
fixture med `scope="module"`, som koblet seg til `192.0.2.1` uten
`NettverkISTest`; det forsøket er ikke ført i repoet. Kontrollert på nytt
24.09 uten nettkall: i en fixture med `scope="module"` var verken
`socket.connect` eller `socket.getaddrinfo` sperret, og `gethostbyname` er ikke
sperret i det hele tatt. Proxyvernet dekker i dag bare `requests` og `urllib`
(`getproxies`). En SDK for en modelltjeneste kan bruke et annet HTTP-bibliotek,
for eksempel `httpx`. Hvordan det leser proxyinnstillingene, er ikke
kontrollert; `httpx` er ikke installert.

**Kontroll — hva testen ser etter:**
- Socket-sperren settes i `pytest_configure` med `pytest.MonkeyPatch()` og
  fjernes i `pytest_unconfigure`. Fixturen beholdes for proxyvariablene
- Loopback slippes bare gjennom til porter som en socket i samme prosess lytter
  på (`socket.socket.listen` pakkes inn). Da stoppes en proxy på loopback
  uansett bibliotek
- `gethostbyname`, `gethostbyname_ex` og `getfqdn` sperres også, så docstringen i `conftest.py` stemmer når den sier at testene ikke gjør navneoppslag *(lagt til 2026-09-27, G9)*
- `getaddrinfo`-erstatningen får signaturen `(host, port, *resten, **navngitt)`,
  og `AF_UNIX` slippes gjennom
- Tester for `connect_ex` og for en fixture med `scope="module"`. Docstringen i
  `test_loopback_slippes_gjennom` rettes: Flask-testklienten bruker ikke socket
  (kontrollert 24.09: ingen `socket.connect`-kall fra `test_client().get("/")`)
- **Ville feilet hvis:** en fixture med `scope="module"` kunne nå nettet

**Én økt:** ja.

*Lagt til 2026-10-15:* flettet i `dc43569`, PR #44.

### Story 4.1: Velg modelltjeneste og dokumentér betingelse 4

Som **gruppe**, vil jeg ha modelltjenestens egne vilkår sitert og datert, så vi
kan sende artikkeltekst inn uten å bryte godkjenningen vi fikk.

**Oppfyller:** — *(lukker betingelse 4 i EODHDs godkjenning)* · **Begrenses av:** ingen AD-er

**Kontroll — hva den ferdige storyen inneholder:**
- Tre kandidater vurdert, med tre svar hver: brukes innsendte data til trening, kan det slås av, og står det i **vilkårene** eller bare i markedsføringen
- Den valgte tjenesten har setningen sitert **ordrett**, med lenke og dato, i `docs/kilder-og-rettigheter.md`
- **Ville feilet hvis:** svaret ble hentet fra en produktside i stedet for vilkårene. En markedsføringspåstand kan endres uten varsel; en vilkårsklausul kan siteres

**Én økt:** ja. Papirarbeid, ingen kode.

> **Ingen AD-er begrenser denne — og den er ikke triviell.** Den er en
> beslutning om noe utenfor systemet, og spinen fikser bare det som holder
> delene av systemet fra å sprike. **Enhver story som sender artikkeltekst inn i
> en modell, er blokkert av denne.** Ikke anbefalt etter: blokkert.

*Merknad 2026-10-04:* det som sendes til modellen i v1, er våre egne resultater: fortegn, styrke, retning og antall. Det er ikke artikkeltekst, og ikke prosenter, forholdstall, kurser eller volumer. Betingelse 4 ble stilt for artikkeltekst. Vilkårene er likevel ført for hver tjeneste, slik storyen krever. Valget: en lokal modell, Gemma 4 E4B, er standard, og egne nøkler til Gemini, Anthropic API og OpenAI API er valg. Prøven står i `malinger.md` §19.

*Ferdig 2026-10-04:* skrevet i `dcbce6d` (vilkårene i `docs/kilder-og-rettigheter.md`), `28851b0` (plan B) og `a4b7171` (`prd.md`), uten PR, fordi bare dokumenter endres. Står i review til Marian eller Joakim har lest seksjonen.

*Lest 2026-10-05:* Marian sa kl. 17:29 at seksjonen er lest, og 4-1 er done.

### Story 4.2: `KILogg`-porten med minneimplementasjon

Som **utvikler**, vil jeg definere KI-loggen som én port før modellen finnes, så
arbeidet ikke venter på et valg som ikke er tatt, og så plan A og plan B logger
til samme sted.

**Oppfyller:** FR-604, FR-605 · **Begrenses av:** `AD-3`, `AD-7`

*Skrevet om 2026-09-23, før bygging.* Første versjon definerte loggen for
meldinger alene. Med plan B (Epic 5B) logges også forklaringer av signalet, per
aksje per dag. **Det er én logg, ikke to:** én port, én tabell. Sammenlikningen
i refleksjonsrapporten — hva KI bidro med over tid — skal kunne gjøres på tvers
av begge, og to logger med ulik form ville gjort den til to rapporter.

**Kontroll — hva testen ser etter:**
- Hver rad har de **felles feltene**: dato, modell, promptversjon, hva regelen
  sa, og hva KI la til
- Hver rad har **ett emne**: enten en meldings-id (plan A) eller et
  `(symbol, dato)`-par (plan B). En rad med begge, eller ingen av dem, avvises
- Én lesing gir rader av begge slag, ordnet etter dato
- Porten har **ingen** `slett` og **ingen** `endre`
- Hele porten prøves mot minneimplementasjonen, uten database
- **Ville feilet hvis:** promptversjon og modell var utelatt fra raden. Justeres
  prompten i oktober, blir eksempelsettet en blanding av flere systemer som ser
  ut som ett
- **Ville også feilet hvis:** plan B fikk sin egen port eller tabell. Da kan ikke
  bidraget sammenliknes på tvers, og AD-3 er brutt

**Åpent, avgjøres når plan A bygges:** FR-604 nevner også utsteder, kategori,
publiseringstidspunkt og usikkerhetsmerke. Om de lagres i loggen eller slås opp
via meldings-id, avgjøres da. FR-604 står uendret til 28.09.

**Én økt:** ja. **Ingen avhengighet til Epic 1** — porten vet ikke om
lagringsformen.

*Lagt til 2026-10-15:* flettet i `a1d22f1`, PR #45.

### Story 4.3: SQLite-adapter for `KILogg`

Som **gruppe**, vil jeg at KI-loggen overlever en omstart, så eksempelsettet fra
én ukes drift finnes når det skal brukes.

**Oppfyller:** FR-604 · **Begrenses av:** `AD-4`, `AD-7`, `AD-16`

**Kontroll — hva testen ser etter:**
- `ki_logg`-tabellen opprettes av en nummerert migrasjon *(29.09: den blir
  `0005`, fordi `0004` er målingene i 2.1c)*
- En skrevet rad finnes etter omstart
- Ingen vei gjennom adapteren kan slette eller endre en eldre rad
- **Ville feilet hvis:** tabellen ble opprettet utenfor migrasjonsløperen. Da har to utviklere hvert sitt skjema, og `AD-16` er brutt av den første som kjørte

**Én økt:** ja. **Avhenger av Epic 1.**

*Lagt til 2026-10-15:* flettet i `3a089c8`, PR #46. Hentingen 16.10 kjører migrasjonen 0005 på ose.db.

### Story 4.4: Ferdige setninger når feltet finnes, og en reservetekst

*Lagt til 2026-12-18 (gruppens svar kl. 22:45 og 22:47).* Spesifikasjonen er
[`spec-4-4-ferdige-setninger-naar-feltet-finnes.md`](../implementation-artifacts/spec-4-4-ferdige-setninger-naar-feltet-finnes.md).

Som **bruker som leser KI-teksten**, vil jeg få en tekst som stemmer med tallene på
siden, også i en ny installasjon, i stedet for «stoppet av kontrollen».

**Oppfyller:** FR-603 · FR-605 · FR-607 · **Begrenses av:** `AD-7`, `AD-8`, `AD-10`

**Kontroll — hva testen ser etter:**
- Prompten gir setningene med tall ferdige under opplysningene, bare når feltet finnes,
  og kontrollen er uendret
- Når kontrollen stopper KI-teksten, lagrer hentingen en reservetekst som har gått
  gjennom den samme kontrollen (migrasjon `0018`)
- Siden viser reserveteksten med eget merke, aldri som KI-tekst, og ikke med KI av
- **Ville feilet hvis:** prompten viste en form for et felt som mangler, eller siden sa
  «stoppet av kontrollen» når reserveteksten besto

**Én økt:** ja. **Avhenger av 4.3, 10.16 og 10.11.**

### Story 4.5: Appen skriver setningene om dem som skilte seg ut, hovedindeksen og «bedre enn indeksen» ferdige

*Lagt til 2026-12-23 (gruppens svar kl. 13:10, 13:18 og 19:32).* Spesifikasjonen er
[`spec-4-5-retningssetningen-ferdig.md`](../implementation-artifacts/spec-4-5-retningssetningen-ferdig.md).

Som **bruker som leser «Børsdagen kort fortalt»**, vil jeg få KI-teksten når tallene i den
er riktige, i stedet for reserveteksten.

**Oppfyller:** FR-603 · FR-605 · FR-607 · **Begrenses av:** `AD-7`

**Kontroll — hva testen ser etter:**
- Setningen om dem som skilte seg ut står ferdig i prompten, uten en retning med 0, og
  setningene om hovedindeksen og «bedre enn indeksen» står ferdige når feltet finnes
  (promptversjon dag-6)
- Setningen om ‹ › står bare når BRANSJEFORMEN står i prompten
- `kontroller_dagen` er uendret (`KONTROLLAVTRYKK`)
- **Ville feilet hvis:** prompten lot modellen skrive en retning med 0, eller kontrollen ble
  endret uten ny promptversjon

**Én økt:** ja, én PR med koden. **Avhenger av 4.4 (#252) og 8.54 (#256).**

---

## Epic 5: KI-laget i drift 🔒

*Ute av v1 fra 2026-09-28 (plan B, punkt 1 i `prd.md` §8).* Storyene står som plan for en senere versjon.

> **Blokkert.** Av åpent punkt 5b (betingelse 4, løses av story 4.1) **og**
> åpent punkt 1 og 19 (Euronext). Et nei 28.09 stryker hele epicen, fordi alle
> FR-6xx handler om meldinger.
>
> Storyene er skrevet likevel. En blokkert epic uten stories ser billigere ut
> enn den er, og da blir et nei vanskeligere å vurdere.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.8), godkjent av Marian kl. 12:46:* storyene under gjelder kravene slik de sto før 05.10: 5.1 FR-601, som gjelder begge planene, 5.2 FR-602A, 5.3 FR-603A og 5.4 FR-606A (`prd.md` §4.6A). At «alle FR-6xx handler om meldinger», gjelder A-variantene.

### Story 5.1: Av/på-bryteren i grensesnittet 🔒

Som **person som ser demonstrasjonen**, vil jeg se KI-laget slås av og på mens
jeg ser på, så bidraget er noe jeg kan kontrollere og ikke noe jeg må tro på.

**Oppfyller:** FR-601 · **Begrenses av:** NFR-04

**Kontroll — hva testen ser etter:**
- Bryteren finnes i grensesnittet, ikke i en konfigurasjonsfil
- Med laget av svarer markedsoversikten like raskt
- En treg eller utilgjengelig modell stopper ikke hovedflyten
- **Ville feilet hvis:** bryteren var et miljøvariabelflagg. Da kan bidraget ikke vises fram under demonstrasjonen, som er hele grunnen til at kravet finnes

**Én økt:** ja.

### Story 5.2: Visningen når laget er av 🔒

Som **bruker**, vil jeg at meldingene fortsatt vises når KI er av, merket «ikke
vurdert», så av og på er sammenlignbart.

**Oppfyller:** FR-602, del av FR-203 · **Begrenses av:** NFR-04, NFR-05

**Kontroll — hva testen ser etter:**
- Med laget på vises KI-forklaringen per melding i aksjedetaljen, og med laget
  av «ikke vurdert» (FR-203) *(lagt til 2026-09-24)*
- Samlekategorien vises med laget av, merket «ikke vurdert»
- Antallet meldinger er **det samme** av og på
- **Ville feilet hvis:** meldingene forsvant når laget slås av. Da blander visningen sammen «færre meldinger» og «uforklarte meldinger», og sammenligningen blir meningsløs

**Én økt:** ja.

### Story 5.3: Usikkerhet som forbehold 🔒

Som **bruker**, vil jeg se at en vurdering er usikker der den står, så jeg ikke
må gjette hvorfor noe er sortert ned.

**Oppfyller:** FR-603 · **Begrenses av:** NFR-04, NFR-06

**Kontroll — hva testen ser etter:**
- Usikkerhet avledes av de tre observerbare kjennetegnene, ikke av en score fra modellen
- En usikker vurdering vises **der den står**, ikke lenger ned i lista
- **Ville feilet hvis:** usikkerhet ble håndtert ved å sortere meldingen ned. Da er informasjonen borte, og brukeren ser en rekkefølge uten å vite hvorfor

**Én økt:** ja. **Merk:** kjennetegn 1 bærer svakt når utstederen selv er
avsender — åpent punkt 6.

### Story 5.4: Relevansskalaen med tre verdier 🔒

Som **bruker**, vil jeg at samlekategorien sorteres i tre nivåer med det laveste
skjult men ikke borte, så jeg kan kontrollere hva som ble sortert vekk.

**Oppfyller:** FR-606 · **Begrenses av:** `AD-7`

**Kontroll — hva testen ser etter:**
- De tre verdiene er de samme som relevanseksperimentet bruker
- «Lite relevant» er skjult bak en bryter, ikke fjernet
- Hver vurdering lagres med promptversjon og modell
- **Ville feilet hvis:** skalaen fikk andre nivåer enn eksperimentet. Da kan resultatene ikke sammenlignes, og eksperimentet mister sin funksjon

**Én økt:** ja. **Merk:** hvor grensen går, er åpent punkt 2 og kan ikke avgjøres
på papir.

---

## Epic 10: KI forklarer signalet (plan B) 🔀

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* i v1 står 10.5, lenken til investorsiden, og 10.7, egne nøkler, som briefen v8 lover, og 10.4 for suksessmålet. 10.6 og 10.8 er «Ekstra, hvis tiden rekker», etter regelen kl. 14:48. 10.1–10.3 er flettet.

*Het Epic 5B til 28.09.* *Utløst 2026-09-28:* Euronext ga ikke tillatelse innen fristen, og epicen bygges i v1. Nummeret ble endret fordi BMAD-skriptet bare leser epics med hele tall.

> **Utløses av nei eller taushet fra Euronext 28.09.** 5B.1 kan bygges før
> det, fordi den ikke sender noe. Plan A og B utelukker ikke hverandre.

*Lagt til 2026-10-15 (gruppens svar på de ti spørsmålene i planen for KI-laget, instruksjonen kl. 15:53):* svarene er beslutninger:
1. Kveldshentingen går på PC-en den går på i dag (15,7 GB og RTX 4070), med Ollama i Docker som i `malinger.md` §19, alltid med grafikkort. Ingenting installeres på Windows.
   *Presisert 2026-11-12 (story 3.7, spørsmål 20, gruppens svar 12.11 kl. 19:06):* svar 1 gjelder fortsatt kveldsjobben, som bruker Ollama i Docker. Startskriptet i 3.7 kan installere Ollama på brukerens egen maskin, bare etter et ja (tillegg 2). Se `spec-3-7-snarveien-spoer-foer-nettleseren.md`.
2. Raden står når den finnes, også når modellen feilet (FR-604).
3. Kjøres hentingen på nytt samme dag og vurderingen endrer seg, vises dagen uten KI-tekst (FR-602).
4. Bryteren huskes i en informasjonskapsel nå. 8.10b flytter bryteren til innstillingene og bruker samme kapsel.
5. «av» er et eget valg i `OSE_KI_TJENESTE`. `.env.example` har «av», og README-en sier hvordan KI slås på. Uten variabelen gjelder «lokal», som i FR-608. Ført også under FR-608 i PRD-en.
   *Rettet 2026-11-12 (story 3.7, tillegg 1, gruppens svar 12.11 kl. 16:32):* `.env.example` har nå `lokal`, ikke `av`, så KI-teksten står på i en ny installasjon. Svarer ikke Ollama, lages ingen KI-tekst, og hentingen sier hvorfor. `av` er fortsatt et eget valg, og en `.env` som finnes fra før, endres ikke. Ført også under FR-608 i PRD-en og i story 3.7. Se `spec-3-7-snarveien-spoer-foer-nettleseren.md`.
6. `0005` gir plass til dagsteksten i 10.6, med en dato som eneste emne.
7. 3.4b kommer rett etter 10.3. Demotekstene lages med Gemma lokalt av de oppdiktede demodataene, i en egen avtalt kjøring.
8. Adressen til Ollama er `OSE_KI_OLLAMA_URL`, med `http://127.0.0.1:11434` som standard og `http://ollama:11434` i compose. Porten publiseres bare på 127.0.0.1.
9. 4.0 er første PR.
10. «Antall» gjelder dagsteksten i 10.6, og 10.1 sender ikke antall. Ført også under §4.6 i PRD-en.

Rekkefølgen er PR A (4.0), B (4.2), C (4.3), D (10.1), E (10.2a: porten `Modell`, prompten og kontrollen i FR-603), F (10.2b: teksten i hentekommandoen) og G (10.3).

### Story 10.1: Grunnlaget som sendes — bare utledede verdier

*Het Story 5B.1 til 28.09.*

Som **gruppe**, vil vi at det som sendes til modellen, er bestemt av én ren
funksjon, så ingen kan sende rådata ved et uhell.

**Oppfyller:** — *(plan B, punkt 2)* · **Begrenses av:** `AD-1`, betingelse 4

**Kontroll — hva testen ser etter:**
- `ki_grunnlag(signal)` er ren logikk og gir bare: fortegnet og målingen for hver
  av de tre sjekkene, styrken og retningen
- Interessesjekken sendes som **forholdstall** (volum mot median), ikke som de to
  volumtallene. Forklaringsteksten i dag inneholder rå volumtall
  (`signalberegning.py:165`) *(29.09: løses i 2.1c, der teksten blir
  forholdstallet. Linja er nå 168)*
- Målingene tas fra `Sjekk.maaling` og `Sjekk.grense` (2.1c), og avrundes med
  samme funksjon som FR-706 *(lagt til 2026-09-29)*
- En test krever at ingen kurs og ingen volumverdi fra serien finnes i grunnlaget
- **Ville feilet hvis:** grunnlaget inneholdt dagens volum eller en kurs. Da
  sendes et rått datapunkt fra EODHD til en tredjepart, og det har ingen av
  svarene fra EODHD godkjent

*Rettet 2026-10-05:* grunnlaget har ingen målinger lenger (`prd.md` §4.6,
avgjort 2026-10-04). Punktene over om forholdstallet og om målingene fra
`Sjekk.maaling` og `Sjekk.grense` gjelder ikke grunnlaget lenger. De står for
historikken.
- `ki_grunnlag(signal)` er ren logikk og gir bare fortegnet for hver av de tre
  sjekkene, styrken og retningen
- En test krever at det ikke finnes desimaltall i grunnlaget
- Testen om at ingen kurs og ingen volumverdi finnes i grunnlaget, står
- **Ville feilet hvis:** grunnlaget hadde en prosent eller et forholdstall. Da
  sendes mer enn våre egne resultater, mot beslutningen 04.10

*Lagt til 2026-10-08, endringsforslaget 08.10 (punkt 4.5), godkjent av Marian kl. 08:04:*
- En aksje utenfor de 15 (FR-412) sendes med de samme utledede verdiene som de andre, og med merket «Utenfor målingen»
- **Ville feilet hvis:** KI-teksten for en aksje utenfor målingen ikke kunne si at grensene ikke er målt på den

**Én økt:** ja. Kan bygges før 28.09, fordi den ikke sender noe.

*Lagt til 2026-10-15:* flettet i `6855861`, PR #47.

*Avgjort 2026-10-21 kl. 22:57 (gruppens svar):* KI-teksten får mer å bygge på i en ny promptversjon etter uka med logget drift, som går med prompten versjon 2 (`PROMPTVERSJON` i `src/ki_prompt.py`, flettet 16.10 i `cafe067`, PR #55, og i drift fra 19.10): hvor lenge signalet har vært slik, tallene som alt står på siden, og retningen på hovedindeksen. Fortsatt ingen råd (NFR-06), og hvert tall i teksten kontrolleres mot grunnlaget. Børsometeret (8.6) kommer med når det er bygget. Det endrer grunnlaget fra 04.10 fra den nye versjonen, med en datert linje under «Avgjort 2026-10-04» i `prd.md`. Åpent punkt: avgjørelsen 04.10 om ikke å spørre EODHD bygde på at modellen bare får våre egne resultater, og ingen prosenter, forholdstall, kurser eller volumer («Betingelse 4 og KI-tjenestene (2026-10-04)» i `docs/kilder-og-rettigheter.md`). Om tallene som står på siden, kan sendes til Gemini, Anthropic eller OpenAI med egen nøkkel uten å spørre, er ikke avgjort.

*Avgjort 2026-10-21 kl. 23:51 (gruppens svar):* «Bare egne resultater». I den nye promptversjonen får modellen bare våre egne resultater. I tillegg til det den får i dag, fortegnet for de tre sjekkene, styrken og retningen (`ki_grunnlag` i `src/ki_grunnlag.py`), er det hvor lenge signalet har vært slik, retningen på hovedindeksen og børsometeret (8.6) når det er bygget. Modellen får ingen kurser, volumer, prosenter eller forholdstall, heller ikke tallene som står på siden. Teksten kan vise til tallene på siden uten å gjenta dem, og hvert tall i teksten kontrolleres fortsatt mot grunnlaget. Delen av linja 2026-10-21 kl. 22:57 om «tallene som alt står på siden» gjelder ikke lenger, og det åpne punktet i den er lukket. Grunnlaget holder seg innenfor avgjørelsen 04.10 (fortegn, styrke, retning og antall), som står, og EODHD spørres ikke. Fra den nye versjonen får grunnlaget for én aksje et antall (dagene), ulikt linja 15.10 (svar 10 kl. 15:53), der grunnlaget for én aksje er uten antall.

*Lagt til 2026-11-30 (gruppens svar kl. 20:34–20:40 på spørsmål 2 i spesifikasjonen for 10.14, rådet anbefalte det):* kontrollpunktet «En aksje utenfor de 15 (FR-412) sendes med de samme utledede verdiene som de andre, og med merket «Utenfor målingen»» følger siden: merket sendes for en egen aksje som siden merker «Utenfor målingen», altså med median omsetning under 32 MNOK eller uten måling, og ikke for en egen aksje over grensen (story 10.14).

### Story 10.2: Teksten lages i hentekommandoen og lagres i `KILogg`

*Het Story 5B.2 til 28.09.*

Som **bruker**, vil jeg at KI-teksten er klar når jeg åpner siden, så jeg aldri
venter på en modell.

**Oppfyller:** FR-603, *(plan B, punkt 1 og 4)* · **Begrenses av:** `AD-2`, `AD-8`,
`AD-10`, `AD-17`, NFR-02, NFR-04

*Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.8, svar 17), godkjent av Marian kl. 12:46:* her sto «**Oppfyller:** — *(plan B, punkt 1 og 4)*». Kontrollen i FR-603 er en ren funksjon i denne storyen.

**Blokkert av:** 4.1 (betingelse 4) og oppfølgingspunktet om EODHD og plan B.

**Kontroll — hva testen ser etter:**
- Modellen kalles fra én skallfil med én hentefunksjon, og funksjonen er injisert
  (AD-2). Testene bruker en falsk modell (AD-8)
- Teksten lages i hentekommandoen, rett etter vurderingen (samme mønster som
  AD-17), ikke når siden vises
- Feil eller tidsavbrudd hos modellen stopper ikke hentingen. Aksjen får ingen
  KI-tekst den dagen, og det logges (NFR-04)
- `KILogg` får én rad per aksje per dag, med emnet `(symbol, dato)`: hva
  regelforklaringen sa, hva KI la til, promptversjon og modell (FR-605, story 4.2)
- Kontrollen i FR-603 er én ren funksjon, som kalles før teksten logges som
  bestått. En test med falsk modell viser at hvert av de fire punktene stopper en
  tekst: feil tall, feil retning eller styrke, råd og gjetning. Et tall kan stå
  uten fortegn når teksten sier «falt» eller «steg». En tekst som stopper, vises
  ikke og logges med grunnen (FR-604) *(lagt til 2026-10-01)*
- **Ville feilet hvis:** KI-kallet lå i webserveren. Da koster hver visning av
  siden et kall, brukeren venter (NFR-02), og teksten som ble vist, finnes ikke
  igjen i loggen

*Lagt til 2026-10-05:* blokkeringen er løst. 4.1 er ført, og spørsmålet om
EODHD og plan B er avgjort 04.10 (vi spør ikke). **Avhenger av:** 4.0, 4.2 og
4.3. 10.2 skriver til `KILogg` (FR-604), og nettsperren må dekke hele
testkjøringen før noe kan kalle Ollama (`AD-8`).
*Lagt til 2026-10-05, kl. 17:13:* avhengighetene over er i tillegg til de som
fantes. 2.5 gjelder fortsatt, fordi teksten lages rett etter vurderingen, og
10.1 gjelder fortsatt, fordi 10.2 sender grunnlaget fra `ki_grunnlag`. Grafen
har fått «Epic 10.1 ──> Epic 10.2 (grunnlaget)».
- Porten `Modell`, og `ki_lokal.py` mot Ollama med `think: false`,
  temperatur 0 og seed (FR-608, `AD-2`)
- Prompten forklarer at fortegnet for interessen følger dagens kursendring og
  ikke volumet. Det er lærdommen fra Gemma i C-med i `malinger.md` §19
- Kontrollen i FR-603 med de nye ordlistene, tall skrevet med ord og «fordi» om
  regelen. En test med falsk modell viser hvert av dem (`AD-8`)
- Raden har tjenesten, modell-ID, seed, temperatur, om modellen kjørte med
  eller uten grafikkort, og Ollama-versjonen (FR-604, FR-605)
- Kjører ikke Ollama, eller feiler tjenesten, blir det ingen tekst og en rad i
  loggen, og hentingen går videre (NFR-04)

*Lagt til 2026-10-05, gruppens beslutning kl. 16:53:* den lokale modellen
starter ikke av seg selv.
- Ollama kommer inn i compose-fila som eget valg, med volumet `ollama`.
  Punktene fra 3.1 og 3.2 om Ollama og det tredje volumet gjelder her
- README-en får avsnittet om den lokale modellen, med minnet målt. Punktene fra
  3.3 om den lokale modellen og minnet gjelder her (regel 19)

**Én økt:** ja.

*Lagt til 2026-10-15 (gruppens svar kl. 23:32 på spørsmålene i PR F og G, instruksjonen kl. 23:33):* a) G (story 10.3) flettes i kveld, fordi hentingen for 15.10 er ferdig. b) «lokal» gjelder fortsatt når `OSE_KI_TJENESTE` mangler (svar 5 kl. 15:53 står). c) Hentingen sjekker først at Ollama svarer og har modellen. Gjør den ikke det, skrives ingen rader i `ki_logg` for dagen, og utskriften sier hvorfor og at samme kommando kan kjøres igjen samme kveld, med 0 kall til EODHD. Svarer den, skrives rader som før, også når modellen feiler for en aksje (svar 2). Grunnen: formålet med FR-604, at en tekst ikke kan lages på nytt til man får en man liker, holder, fordi ingen tekst ble laget.

*Lagt til 2026-10-16:* PR F (10.2b), der hentekommandoen lager KI-teksten, er flettet i `b13e50f`, PR #49, etter prøvekjøringen kl. 22:26–22:27 (`malinger.md` §32) og gruppens ja kl. 22:33. CI var grønn på head-en `26cf89c` (kjøring 38963318061). Storyen står som in-progress, fordi prompten versjon 2 (beslutningen kl. 22:33 under) bygges i 10.2.

*Avgjort 2026-10-16, gruppens beslutning kl. 22:33:* i prøvekjøringen (`malinger.md` §32) stoppet regel 4 i kontrollen 9 av 15 tekster, 8 på «skyldes» og 1 på «indikerer», også der ordet bare forklarte regelen. Prompten får versjon 2, som ber modellen forklare regelen med «fordi» og ikke bruke «skyldes» eller «indikerer». Kontrollen endres ikke. Det bygges lørdag 17.10, med en ny prøvekjøring på en fersk kopi av basen, og flettes før hentingen mandag 19.10. Er det ikke flettet da, går mandagens henting med `OSE_KI_TJENESTE=av`, så ingen dag får tekster med versjon 1.

*Lagt til 2026-10-16:* prompten versjon 2 (PR H, 10.2c) er flettet i `cafe067`, PR #55, etter gruppens ja kl. 23:51. CI var grønn på head-en `f3e52bd` (kjøring 38972334506). I prøvekjøringen 16.10 kl. 23:43–23:44 (`malinger.md` §34) besto 15 av 15 tekster, mot 6 med versjon 1 (§32), og modellen feilet for 0. Mandagens henting går med versjon 2, så reserven med `OSE_KI_TJENESTE=av` fra beslutningen kl. 22:33 trengs ikke. Med PR E, F og H er kontrollpunktene i storyen oppfylt, og 10-2 er done. Innstrammingen av kontrollen fra beslutningen kl. 23:51 under er en egen liten PR, ført i `deferred-work.md`.

*Avgjort 2026-10-16, gruppens beslutninger kl. 23:51 (svarene på de to spørsmålene fra instruksjonen kl. 23:35):* 1) Kontrollen strammes inn i en liten PR neste uke: et «fordi»-ledd må nevne en av sjekkene, ellers stoppes teksten. Føres også i `deferred-work.md`. 2) En ny promptversjon flettes når den består minst like mange tekster som versjonen før, i en prøvekjøring på samme dags data, og ingen tekst gjetter på en årsak utenfor regelen.

*Avgjort 2026-10-18 kl. 21:03 (gruppens svar):* hullet i kontrollen fra 3.4b rettes før byggestoppen mandag 19.10 kl. 20:40, så uka med logget drift går med den rettede kontrollen. Kontrollen i FR-603 leser da retningen og styrken også i formene Gemma skriver, som «Dette signalet er Negativt», «av typen Ingen» og «av styrke tre» (spesifikasjonen 10.2d). Prompten står, versjon 2.

*Lagt til 2026-10-18 kl. 22:49:* kontrollen i FR-603 leser retningen og styrken også i formene Gemma skriver, flettet i `3c2bd51`, PR #71 (spesifikasjonen `spec-10-2d-kontrollen-leser-formene-gemma-skriver.md`), før byggestoppen mandag. Ingen av de 79 KI-tekstene i sporede filer fikk et annet svar, så tekstene i demoen står. Det åpne punktet i spesifikasjonen for 3.4b er dermed lukket.

*Avgjort 2026-10-24 kl. 15:50 (gruppens svar):* prompten versjon 3 bygges og flettes i kveld, etter uka med logget drift med versjon 2 (19.–23.10).

*Avgjort 2026-10-24 kl. 16:15 (gruppens svar):* a) hvor lenge signalet har vært slik, er børsdager på rad med samme retning og styrke, til og med dagen; b) fra børsometeret: hvor mange aksjer i lista som steg og falt fra børsdagen før, og om bransjen til aksjen steg eller falt i snitt. Begge er fortegn og antall.

*Avgjort 2026-10-24 kl. 21:49 (gruppens svar):* versjon 3 rettes og prøvekjøres på nytt, og flettes bare hvis prøvekjøringen består: færre enn tre tekster stoppet, og ingen tekst som sier feil om en sjekk eller om dagene.

*Avgjort 2026-10-24 kl. 23:23 (gruppens svar):* a) ett forsøk til med versjon 3 søndag 25.10: modellen får ferdig ordlyd for dagene og skriver dem aldri med egne ord. Den flettes bare med 15 av 15 i prøvekjøringen og ingen tekst med feil, etter beslutningen 16.10 kl. 23:51 (2). b) Blir demoteksten for KVST stoppet igjen, viser bildet av aksjesiden i README-en en demoaksje der KI-teksten besto; modellen kjøres ikke på nytt for en bedre tekst (FR-604).

*Avgjort 2026-10-25 kl. 00:51 (gruppens svar):* et fjerde forsøk med versjon 3, fordi gruppen ville prøve igjen (kl. 00:50). Modellen får ikke dagene og nevner dem ikke. Appen skriver dagene selv i en setning rett under KI-teksten på aksjesiden: «Signalet er slik i dag for første gang.», «Signalet har vært slik i 4 børsdager på rad.» eller «Signalet har vært slik i minst 12 børsdager.». Det endrer hvem som skriver dagene i svarene 21.10 kl. 22:57 og 23:51; tellingen i svaret 24.10 kl. 16:15 a) står. Flettes bare med 15 av 15 og ingen tekst med feil.

*Avgjort 2026-10-25 kl. 11:04 (gruppens svar):* a) testen for lesingen på aksjesiden godtar nøyaktig ett oppslag til, for dagene. Den passer fortsatt på at siden ikke leser dag for dag. b) Med «Velg dag» står ordlyden fra fjerde forsøk, som «Signalet ble slik denne dagen for første gang.», fordi datoen står øverst på siden.

*Avgjort 2026-10-25 kl. 12:12 (gruppens svar):* a) «for første gang» tas ut av setningen om dagene, fordi tellingen gjelder dagene på rad (BH2, ECH7): «Signalet ble slik i dag.», og for en dag som ikke er i dag «Signalet ble slik denne dagen.». Tellingen fra svaret 24.10 kl. 16:15 a) står. Det endrer ordlyden fra svarene kl. 00:51 og 11:04 b). b) «Fortsatt», «lenge» og «uke» stoppes som før, fordi modellen ikke vet hva som var før (ECH4, BH14). c) Ordlyden med «denne dagen» gjelder alle dager som ikke er i dag, også i helga og før kveldshentingen, ikke bare med «Velg dag».

*Avgjort 2026-10-25 kl. 12:19 (gruppens svar):* d) for en dag som ikke er i dag: «Denne dagen hadde signalet vært slik i 4 børsdager på rad.» og «Denne dagen hadde signalet vært slik i minst 12 børsdager.» (BH5). e) Med retningen Ingen står setningen som den er, fordi «slik» viser til retningen rett over (ECH10).

*Lagt til 2026-10-25 kl. 13:13:* prompten versjon 3 er flettet i `0c25686`, PR #95 (spesifikasjonen `spec-10-2e-prompten-versjon-3.md`), og brukes fra hentingen mandag 26.10. Modellen får ikke dagene og nevner dem ikke, og appen skriver dem i en setning under KI-teksten. §46 i `malinger.md` ga 15 av 15, også etter at kontrollen ble strammet inn etter gjennomgangen kl. 13. CI var grønn på head-en `3ca1378` (kjøring 40191436271).

*Avgjort 2026-10-25 kl. 18:34 og 18:35 (gruppens svar):* a) grunnen i prompten endres i kveld, fordi siden ikke lenger sier «for første gang» (svaret kl. 12:12 a). Linja blir: «Ikke si hvor lenge signalet har vart, om det er nytt, eller om det er første gang. Siden sier under teksten hvor lenge signalet har vart.» Regelen for modellen står. b) `PROMPTVERSJON` står som «3», fordi ingen tekst i `ose.db` er laget med versjon 3 ennå. Avtrykket settes på nytt, og demotekstene og prøvekjøringen lages på nytt, så alle tekster med versjon 3 er laget med samme prompt. Det er et unntak fra regelen om ny versjon i docstringen i `ki_prompt.py`, og docstringen sier det.

*Lagt til 2026-10-25 kl. 19:40:* prompten med den nye grunnen, «Siden sier under teksten hvor lenge signalet har vart.», er flettet i `a9c3bdd`, PR #96 (spesifikasjonen `spec-10-2f-grunnen-i-prompten.md`), og brukes fra hentingen mandag 26.10. `PROMPTVERSJON` står som «3». §47 i `malinger.md` ga 15 av 15, og CI var grønn på head-en `37b764c` (kjøring 40221717678).

*Avgjort 2026-10-25 kl. 19:54 og 19:56 (gruppens svar):* a) begge punktene rettes i kveld. b) Prompten får regelen «- Når retningen er Ingen, skriv at signalet ikke har noen retning.», fordi modellen skrev «Signalet er Ingen, fordi …» (BH10). Rekkefølgen på sjekkene (BH11) står åpen. c) Hver rad i `src/demo_ki_tekster.json` får promptens avtrykk ved `promptversjon`, og en test feiler hvis en rad har et annet avtrykk enn prompten (VG1, ECH2, BH13, rådets forslag). d) `PROMPTVERSJON` står som «3» av samme grunn som svaret kl. 18:35 b): ingen tekst i `ose.db` er laget med versjon 3 ennå.

*Lagt til 2026-10-25 kl. 20:46:* regelen for retningen Ingen, «- Når retningen er Ingen, skriv at signalet ikke har noen retning.», og promptens avtrykk i hver rad i `src/demo_ki_tekster.json` er flettet i `2aa7745`, PR #97 (spesifikasjonen `spec-10-2g-ingen-retning.md`). Regelen brukes fra hentingen mandag 26.10. `PROMPTVERSJON` står som «3». §48 i `malinger.md` ga 15 av 15, og «Ingen» sto som et ord i 0 av 15. CI var grønn på head-en `7daf0a0` (kjøring 40227006629). Rekkefølgen på sjekkene står åpen.

*Avgjort 2026-10-25 kl. 20:54 (gruppens svar):* a) kontrollen stopper ikke «Signalet er Ingen», fordi teksten er riktig, og regelen ga 0 i §48 (BH4). b) KI-loggen i basen får ikke promptens avtrykk (BH5). Fra hentingen mandag 26.10, når basen får tekster med versjon 3, gir enhver endring i prompten en ny versjon. c) Prompten får to linjer blant reglene, ordrett: «- Etter «fordi» står «ikke» foran verbet, for eksempel «fordi trenden ikke ga utslag».» og «- Når du nevner flere sjekker, ta dem i rekkefølgen trend, bevegelse og interesse.» (rådets ordlyd). d) `PROMPTVERSJON` står som «3» av samme grunn som svaret kl. 18:35 b).

*Avgjort 2026-10-25 kl. 22:11 (gruppens svar):* 10.2h flettes i kveld. Linja om ordstillingen virket: «fordi» med «ikke» etter verbet i 2 tekster i §48 og 0 i §49. Linja om rekkefølgen står, men modellen følger den ikke når bare én sjekk utenom trenden ga utslag (DNO i §48 og §49, og FJSB, LSTF og SGNT i demoen). Tekstene er riktige, og avviket står under «Åpent» (BH7, ECH2). En ny ordlyd gir versjon 4.

*Lagt til 2026-10-25 kl. 23:25:* linjene om ordstillingen etter «fordi» og rekkefølgen på sjekkene er flettet i `998dadd`, PR #98 (spesifikasjonen `spec-10-2h-ordstilling.md`), og reglene brukes fra hentingen mandag 26.10. `PROMPTVERSJON` står som «3», og avtrykket for versjon 3 er låst med en test. §49 i `malinger.md` ga 15 av 15, «fordi» med «ikke» etter verbet i 0 av 15, og sjekker i en annen rekkefølge i 1 (DNO). CI var grønn på head-en `a0a514f` (kjøring 40239989964). Avviket i rekkefølgen står under «Åpent» i spesifikasjonen.

### Story 10.3: Visningen i aksjedetaljen

*Het Story 5B.3 til 28.09.*

Som **bruker**, vil jeg lese regelforklaringen først og KI-teksten som et tillegg,
så jeg alltid ser hva signalet faktisk bygger på.

**Oppfyller:** FR-601, FR-602, *(plan B, punkt 1)* · **Begrenses av:** NFR-04, NFR-05, NFR-06

*Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.8, svar 17), godkjent av Marian kl. 12:46:* her sto «**Oppfyller:** — *(plan B, punkt 1)*». Siden viser KI-teksten og sier hvorfor når KI er av (FR-601, FR-602).

**Kontroll — hva testen ser etter:**
- Regelforklaringen (FR-706) står først og er alltid synlig
- KI-teksten står under, merket som laget av KI, med modellnavnet
- Av/på-bryteren er synlig for brukeren. Med KI av er siden lik den som finnes i
  dag
- En dag uten KI-tekst sier det, i stedet for å vise et tomt felt
- En vakt på vår side: tekst med ord som «kjøp», «selg» eller «anbefal» vises
  ikke, men logges (NFR-06)
- KI-teksten leses med `ki_logg` mot `vurdering`, så teksten vises sammen med
  vurderingen den forklarer *(lagt til 2026-09-28, fra endringsforslaget)*
- Sammenligningen i FR-602 tar med målingene, avrundet som i FR-706 (2.1c)
  *(lagt til 2026-09-29)* *(rettet 2026-10-05: gjelder ikke lenger.
  Sammenligningen tar ikke med målingene, fordi grunnlaget ikke har dem
  (FR-602))*
- **Ville feilet hvis:** KI-teksten erstattet regelforklaringen eller sto før den.
  Da leses KI som kilden og regelen som en fotnote

*Lagt til 2026-10-05:*
- Modellnavnet vises med tjenesten, også for den lokale modellen, for eksempel
  «gemma4:e4b, lokal» (FR-602)
- Er tjenesten ikke tilgjengelig, er KI av, og siden sier hvorfor (FR-601)

**Én økt:** ja.

*Lagt til 2026-10-15:* flettet i `e728c37`, PR #50. Står som review: kontrollpunktet om at siden sier hvorfor når tjenesten ikke er tilgjengelig (FR-601), er ikke oppfylt. Med svar c kl. 23:32 skriver hentingen ingen rad når Ollama ikke svarer, og siden viser da bare «Ingen KI-tekst for denne dagen.» uten grunnen. Det trengs et sted der hentingen fører at tjenesten ikke svarte for dagen, og det avgjøres av gruppen.

*Lagt til 2026-10-15 (gruppens svar kl. 23:57 på spørsmålet i Utført-linja kl. 23:51, instruksjonen kl. 23:58):* siden sier hvorfor med det loggen kan vise. Har dagen ingen rader i `ki_logg` i det hele tatt, står det «Ingen KI-tekst for denne dagen: KI var slått av, eller modellen svarte ikke da hentingen gikk.» Har andre aksjer rader for dagen, men ikke denne, sier siden at teksten for denne aksjen ikke ble laget i hentingen. Den nøyaktige grunnen står i utskriften fra hentingen og i Utført-linja for den kvelden. Med dette regnes kontrollpunktet fra 05.10 om at siden sier hvorfor (FR-601), som oppfylt.

*Lagt til 2026-10-16 kl. 00:21:* PR 2 flettet i `4a22199`, PR #51 (ja kl. 00:16). Alle kontrollpunktene er oppfylt på main, og 10-3 er done. At siden med KI av er lik den som fantes, ble sjekket ved å sammenligne aksjesiden i demoen med kapselen av mot siden fra `8c3a58b`, før 10.3: eneste forskjell er bryteren og stilen dens, som kontrollpunktet over krever. At teksten vakten stopper «logges», er raden i `ki_logg`, som står (AD-7).

### Story 10.4: Måle bidraget — egen brukertest, etter 8.1

*Het Story 5B.4 til 28.09.*

Som **gruppe**, vil vi vite om KI-teksten faktisk hjelper, så refleksjonsrapporten
kan vurdere det kritisk i stedet for å anta det.

**Oppfyller:** suksessmålet «KI-bidrag i drift», tilpasset plan B · **Begrenses
av:** —

*Lagt til 2026-10-06:* «KI-bidrag i drift» er erstattet av «KI-forklaringen»
(`prd.md` §7, brief v8). 10.4 dekker «Én ukes drift er logget» i det
kriteriet, og brukertesten står som måling til refleksjonsrapporten.

**Egen test, ikke en del av 8.1** *(avgjort 2026-09-23)*. 8.1 måler skjermen
uten KI. 5B.4 måler KI-tillegget. Blandes de, vet ingen hva som ble målt.

**Kontroll — hva den ferdige storyen inneholder:**
- Samme person ser samme aksje først med KI av og deretter med KI på. Svarene
  noteres ordrett
- `KILogg` over minst én ukes drift: hvor ofte KI-teksten sa noe regelforklaringen
  ikke sa med ord, og hvor ofte den bare gjentok
- Et funn om at KI ikke hjelper, føres som funn og ikke som feil
- **Ville feilet hvis:** personen så KI-versjonen først. Da er det ikke mulig å
  måle hvordan siden fungerer uten

**Avhenger av:** 8.1 og 5B.3. **Én økt:** ja.

*Avgjort 2026-10-23 kl. 12:29 (gruppens svar):* 10.4 tas rett etter 8.1, med samme person og samme aksje, først med KI av (8.1) og så på (10.4), som to tester med hvert sitt notat (avgjort 23.09). Brukertesten tas neste uke.

*Avgjort 2026-10-23 kl. 15:53 (gruppen uten preferanse, rådets forslag):* de to åpne punktene i `spec-8-1-brukertesten.md`. a) Har personen verken forklart noe eller åpnet en aksjeside i del A, er aksjen i del B den øverste i tabellen. b) Slår personen på KI-teksten selv i del A, teller forklaringen for 8.1 bare hvis den kom før det, del B hoppes over, og 10.4 tas med neste person.

*Avgjort 2026-11-07 kl. 22:51 (gruppens svar):* brukertesten, story 8.1 og 10.4, tas tirsdag 10.11 eller onsdag 11.11, eller begge dagene, med den ekte versjonen og dataene fra kvelden før. Opplegget står i `spec-8-1-brukertesten.md` og skjemaet i `docs/brukertest.md`. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-05 kl. 12:23 og 12:24 (gruppens svar):* uka som teller for «Én ukes drift er logget», er 29.10–04.11, de sju første dagene jobben gikk av seg selv. Den og loggdelen av 10.4 telles før brukertesten. Delen med en person venter på brukertesten.

*Lagt til 2026-11-05 (loggdelen, svarene kl. 12:23 og 12:24):* loggdelen er talt for uka 29.10–04.11 i `spec-10-4-loggdelen.md`. Av 75 KI-tekster som besto kontrollen, gjentar alle 75 regelforklaringen, 0 sier mer og 0 er usikre. Det er et funn til refleksjonsrapporten, ikke en feil. Delen med en person venter på brukertesten, så 10-4 står som `in-progress`.

*Avgjort 2026-11-05 kl. 16:05 (gruppens svar):* alle 75 KI-tekstene i uka 29.10–04.11 gjentar regelforklaringen, så en ny promptversjon lages før brukertesten, der modellen bes bruke bransjen, hovedindeksen og antallene med ord, innenfor kontrollen, og tellingen gjentas etter noen dager med den.

*Avgjort 2026-11-05 kl. 19:13 (gruppens svar):* på spørsmål 1 i PR #113: appen skriver setningen om hovedindeksen, bransjen og antallene, alltid riktig, som setningen om dagene, og modellen sier bare med faste ord om aksjen gikk samme vei som børsen, og det sjekker kontrollen. Det bygges 6.11, og 10.6 bygges etter det med samme løsning.

*Avgjort 2026-11-05 kl. 23:36 (gruppens svar):* spørsmål 2 og 3 i PR #113 er besvart av svaret kl. 19:13: appen lager setningen om dagen (BH6), og modellen skriver ikke om dagen; appens setning står for seg selv under teksten, som setningen om dagene, og sier aldri at dagen forklarer signalet (BH7).

*Avgjort 2026-11-06 kl. 09:55 (gruppens svar):* på spørsmålene i PR #113: 1) retningen på aksjen regnes som i tabellen, mot forrige rad, også på en dag med hull (BH4/ECH9); 2) delen om bransjen i appens setning står bare når bransjen har minst to aksjer i lista, så KOG, TEL og ORK får den ikke, og snittet er det samme som i børsometeret (ECH6/BH11).

*Avgjort 2026-11-06 kl. 11:15 (gruppens svar):* på de to spørsmålene i PR #113: 1) delen om bransjen i appens setning står bare når minst to aksjer i bransjen har en endring den dagen (BH1/ECH1/BH2); 2) aksjen regnes fortsatt som i tabellen, men ordlyden om hovedindeksen gis bare når aksjens forrige rad er forrige børsdag, så teksten aldri sammenligner to ulike perioder (BH3/ECH2/VG2).

*Avgjort 2026-11-06 kl. 12:16 (gruppens svar):* på BH4 i PR #113: bransjen og antallene i appens setning regnes mot forrige rad, som tabellen og børsometeret, også når en aksje har hull og endringen dens går over flere børsdager. Setningen viser de samme tallene som resten av siden, og den eneste sammenligningen, ordlyden om hovedindeksen, gis bare uten hull (svaret kl. 11:15).

*Ferdig 2026-11-06:* squash-flettet kl. 12:57 i `374f1bdb`, PR #113, låst til head-en `400646fb` (spesifikasjonen `spec-10-2i-prompten-versjon-4.md`). Promptversjon 4: appen skriver setningen om hva hovedindeksen, bransjen og antallene gjorde samme dag, og modellen gir bare den faste ordlyden om aksjen gikk samme vei som hovedindeksen, når aksjens forrige rad er forrige børsdag. CI var grønn på head-en (42209406759) og på flettecommiten (42214053328). Hele settet før de siste commitene med kode og tester (Utført-linja kl. 11:17): 4220, 4222 og 4221 bestått, 24 hoppet over, og bare 6, 6 og 7 porttester for `start.ps1` som feilet. Jobben tar main fra midnatt, så den bruker versjon 4 fra kjøringen lørdag 07.11 kl. 22:15. Tellingen i 10.4 gjentas etter noen dager med versjon 4 i driften.

*Avgjort 2026-11-08 kl. 11:51 (gruppens svar):* brukertesten, story 8.1 og 10.4, tas tirsdag 10.11, ikke onsdag, som svaret kl. 11:47 sa. Det endrer svaret 07.11 kl. 22:51, som ga tirsdag 10.11 eller onsdag 11.11, eller begge dagene. Svaret kl. 11:47 står ikke ellers i repoet. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-10 kl. 22:26 og 22:30 (gruppens svar):* del B ble tatt 10.11 med samme person, rett etter 8.1. Med KI på hjalp teksten ham å forstå helheten i forhold til enkeltaksjen. Svaret med KI av og aksjen ble ikke notert. Notatene står i `docs/brukertest.md`. Svarene er ført etter instruksjonen kl. 22:35 i `docs/ai-prompts/2026-11-10.md`.

### Story 10.5: Lenke til selskapets side på NewsWeb

*Lagt til 2026-09-28, med plan B.*

Som **bruker**, vil jeg komme til selskapets side på NewsWeb med ett klikk fra
aksjedetaljen, så børsmeldingene er ett klikk unna når løsningen ikke viser dem.

**Oppfyller:** §2 i `prd.md` («Lenke fra aksjedetaljen til selskapets side på
NewsWeb») · **Begrenses av:** `AD-2`

Én lenke per aksje i aksjedetaljen. Lenken henter ingenting, og ingen kode i
`src/` henter fra NewsWeb.

**Kontroll — hva testen ser etter:**
- Aksjedetaljen har lenken for hver av de femten
- **Ville feilet hvis:** programmet hentet innholdet fra NewsWeb for å vise det.
  Da er det automatisert henting, som Euronexts vilkår forbyr uten tillatelse

**Forutsetning:** punktet «Lenken til NewsWeb (plan B)» under «Å følge opp» i
`docs/kilder-og-rettigheter.md` er gjort.

**Én økt:** ja.

*Utvidet 2026-09-30:*

- Aksjedetaljen har to lenker: selskapets side på NewsWeb og selskapets egen
  nettside, på norsk der den finnes. Begge gjelder aksjen siden viser, og ingen
  av dem henter noe.
- Adressene slås opp én gang per aksje og står sammen med navn og bransje,
  knyttet til symbolet fra Oslo Børs (EQNR), ikke til tickeren hos EODHD
  (EQNR.OL).
- Tickeren fra Oslo Børs står ved navnet øverst i aksjedetaljen.
- Kontrollpunkter: begge lenkene finnes for hver av de femten, og tickeren står
  ved navnet. Ville feilet hvis en lenke gikk til en annen aksje enn den siden
  viser.

*Rettet 2026-10-06, Marians beslutning:* appen lenker ikke til
`newsweb.oslobors.no`, `oslobors.no` eller `live.euronext.com`, fordi Euronexts
vilkår forbyr lenker uten tillatelse (`docs/kilder-og-rettigheter.md`, «Lenker
til Euronexts nettsteder (lest 2026-10-06)»). Aksjedetaljen lenker til
selskapets investorside, der mange selskaper viser dagens kurs og børsmeldingene
sine, og nevner NewsWeb uten lenke. Vi ber ikke Euronext om tillatelse, fordi
brevet 21.09 og purringen 22.09 ikke er besvart. Tittelen står.
- Ingen mal har en lenke til `newsweb.oslobors.no`, `oslobors.no` eller
  `live.euronext.com`, og en test krever det
- Lenken går til selskapets investorside, slått opp for hånd for hver av de 15
- I demoen er selskapene oppdiktet, så der vises ingen lenke. Hva som står i
  stedet, avgjøres når 10.5 planlegges
- **Ville feilet hvis:** en lenke til et av Euronexts nettsteder kom inn i en mal

*Avgjort 2026-10-19 kl. 16:03 (gruppens svar):* adressene til investorsidene er åpnet og godkjent: EQNR https://www.equinor.com/investors, DNB https://www.ir.dnb.no/, KOG https://www.kongsberg.com/investor-relations/, AKRBP https://akerbp.com/en/investor/, NHY https://www.hydro.com/en/global/investors/, FRO https://www.frontlineplc.cy/investor-relations/, VAR https://varenergi.no/en/investor/, TEL https://www.telenor.com/investors/, YAR https://www.yara.com/investor-relations/, MOWI https://mowi.com/investors/, ORK https://www.orkla.com/investors/, SALM https://www.salmar.no/en/investor/, GJF https://www.gjensidige.com/investor-relations/, DNO https://www.dno.no/en/investors/ og MPCC https://www.mpc-container.com/investors/.

*Avgjort 2026-10-19 kl. 19:49 (gruppens svar):* `designregler.md` sier at lenken går til den norske investorsiden når den finnes, og tre har en: AKRBP https://akerbp.com/investor/, VAR https://varenergi.no/no/investor/ og GJF https://www.gjensidige.com/no/investorinformasjon. De tre byttes, og de andre tolv står. EQNR og NHY har bare en norsk side som viser til den engelske. Rådet sjekket ikke dette før lista kl. 16:03. I demoen står en kort tekst der lenken står: selskapet er oppdiktet og har ingen investorside, og i den ekte versjonen står lenken her. Det bygges i 10.5.

*Lagt til 2026-10-21 kl. 11:20:* lenken til investorsiden er squash-flettet i `bd19380`, PR #81, låst til head-en `4cb9266` (spesifikasjonen `spec-10-5-investorsiden.md`). Adressene står i `INVESTORSIDER` i `src/kursdata.py`, knyttet til symbolet, og demoen har teksten fra svaret kl. 19:49. Hele settet: 2797 bestått og 17 hoppet over, og CI var grønn på head-en (39575824580). Alle seks mutantene ble fanget. Spesifikasjonen er `done`.

*Lagt til 2026-11-07:* i demoen går lenken til investorsiden til siden for selskapet i story 3.4h (svaret 06.11 kl. 23:51 under 3.4h). Hvordan lenken ser ut, og at NewsWeb ikke nevnes, står under story 10.9 (svarene 06.11 kl. 22:16 og 22:23).

### Story 10.6: KI-teksten om dagen på forsiden

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-02, Marians beslutning.*

Som **bruker**, vil jeg lese noen setninger om hele børsdagen under tabellen, så
jeg ser sammenhengen uten å regne selv.

**Oppfyller:** FR-607 · **Begrenses av:** FR-601, FR-602, FR-603, FR-604, FR-605, NFR-02, NFR-06

Grunnlaget er bare utledede tall regnet av kursene: hvor mange som skilte seg ut,
hvor mange som gikk bedre enn hovedindeksen, indeksens endring og snittendringen
per bransje, for dagen og for uka. Teksten lages én gang i hentekommandoen, med
ett kall til modellen per børsdag, og logges. Den står under tabellen, merket som
laget av KI, med modellnavnet.

**Kontroll — hva testen ser etter:**
- Grunnlaget har ingen kurser eller rådata fra EODHD
- Teksten lages i hentingen, aldri når siden vises
- En tekst som ikke består FR-603, vises ikke
- Bryteren slår av begge KI-tekstene
- **Ville feilet hvis:** teksten nevnte et tall som ikke står i grunnlaget, eller kunne leses som et råd

**Avhenger av:** 10.1, 10.2 og 10.3, FR-104 og FR-410 for hovedindeksen, og spørsmålet til EODHD om plan B, som raden i §8 sier.
**Én økt:** ja.

*Rettet 2026-10-05:* grunnlaget følger FR-607 slik det står nå: bare antall og
retninger, altså hvor mange som skilte seg ut, antall per retning, hvor mange
som gikk bedre enn hovedindeksen, retningen for hovedindeksen og antall opp per
bransje. Ingen prosenter. Avsnittet over om indeksens endring og snittendringen
per bransje gjelder ikke lenger. Om uka skal med som antall, avgjøres når
storyen bygges. Spørsmålet til EODHD er avgjort 04.10: vi spør ikke.
- Samme kontroll som i 10.2 (FR-603), også for tall skrevet med ord
- En test krever at det ikke finnes desimaltall i grunnlaget

*Lagt til 2026-10-08, endringsforslaget 08.10 (punkt 4.5), godkjent av Marian kl. 08:04:*
- Teksten gjelder lista som er aktiv (FR-412), og tallet på aksjer telles. Testen prøver en liste med færre enn 15 og en med 18
- **Ville feilet hvis:** grunnlaget sa «av 15» når lista hadde et annet antall

*Avgjort 2026-11-08 kl. 21:35 (gruppens svar):* forslagene i spørsmål 1–12 i spesifikasjonen 10.6 (`spec-10-6-ki-teksten-om-dagen-paa-forsiden.md`) er godtatt, også navnet «Børsdagen kort fortalt» (spørsmål 11), og storyen flettes i kveld. Rådet anbefalte alt. Svaret er ført etter instruksjonen kl. 21:47 i `docs/ai-prompts/2026-11-08.md`.

*Rettet 2026-11-11 (story 10.10, gruppens svar 10.11 kl. 16:18 og 11.11 kl. 17:21 og 19:30):* grunnlaget for teksten om dagen har nå også navnene på dem som skilte seg ut (høyst fem, med styrke og retning), bransjen som steg og falt mest i snitt (bare navnet, ingen prosent), antallet mot snittet for de siste 20 børsdagene og retningen på hovedindeksen de siste fem børsdagene. Når bransjen som steg eller falt mest kan stå, står ikke formen med antallet som steg i én bransje. Rekkefølgen i teksten er fast. Uka er med som retning, ikke som antall. Se story 10.10.

*Rettet 2026-11-12 (story 10.11, gruppens svar 11.11 kl. 22:04):* bransjen som steg eller falt mest i snitt regnes bare av bransjene med minst to aksjer med en endring, og teksten sier det: «I snitt falt ‹bransje_mest_ned› mest av bransjene med minst to aksjer.» Se story 10.11.

### Story 10.7: Egen nøkkel til Gemini, Anthropic og OpenAI

*Lagt til 2026-10-05, gruppens beslutning 04.10.*

Som **bruker med egen nøkkel**, vil jeg kunne la en tjeneste jeg selv har valgt,
skrive KI-teksten, på mine egne vilkår.

**Oppfyller:** FR-608 · **Begrenses av:** `AD-2`, `AD-8`, `AD-12`, FR-603,
FR-604, FR-605, NFR-04

**Kontroll — hva testen ser etter:**
- `ki_gemini.py`, `ki_anthropic.py` og `ki_openai.py`, hver for seg og med samme
  port `Modell` som `ki_lokal.py` (10.2)
- `OSE_KI_TJENESTE` velger tjenesten, og nøkkelen leses fra miljøet
  (`OSE_KI_GEMINI_NOKKEL`, `OSE_KI_ANTHROPIC_NOKKEL`, `OSE_KI_OPENAI_NOKKEL`)
- Mangler nøkkelen, eller feiler tjenesten, blir det ingen tekst og en rad i
  loggen. Det er ingen stille overgang til en annen tjeneste
- Nøkkelen står aldri i loggen, i en feilmelding eller på en side
- Testene bruker en falsk modell og gjør ingen nettkall (`AD-8`)
- **Ville feilet hvis:** appen gikk over til en annen tjeneste da den valgte
  feilet. Da sendes grunnlaget til en tjeneste brukeren ikke har valgt, på
  vilkår brukeren ikke har godtatt

**Avhenger av:** 10.2. **Én økt:** ja. Den er liten.

*Lagt til 2026-10-05, gruppens beslutning kl. 16:53:* README-en får avsnittet om
egne nøkler (regel 19). Punktet fra 3.3 om egne nøkler gjelder her.

*Avgjort 2026-10-21 kl. 22:51 (gruppens svar):* rekkefølgen er 10.7 (egne nøkler), så README-rettingen etter gjennomgangen av demoen 21.10, så 2.12. README-rettingen står ikke som egen story i repoet ennå.

*Lagt til 2026-10-22 kl. 10:44:* egne nøkler er squash-flettet i `6b39b80`, PR #83, låst til head-en `98d0853` (spesifikasjonen `spec-10-7-egen-noekkel-til-gemini-anthropic-og-openai.md`). `OSE_KI_TJENESTE` velger `gemini`, `anthropic` eller `openai`, og nøkkelen leses fra `OSE_KI_GEMINI_NOKKEL`, `OSE_KI_ANTHROPIC_NOKKEL` eller `OSE_KI_OPENAI_NOKKEL` og sendes bare i en header. Modellen til Gemini er Gemini 3.5 Flash-Lite, som avgjørelsen 04.10 sier, og modellene til Anthropic og OpenAI er valgt i spesifikasjonen og står som åpent punkt der. En nøkkel som mangler, eller en tjeneste som feiler, gir ingen tekst og en rad i loggen, uten overgang til en annen tjeneste. Hele settet: 3039 bestått og 17 hoppet over, og CI var grønn på head-en (39749617187). Alle elleve mutantene, M1–M3 og N1–N8, ble fanget.

*Avgjort 2026-10-22 kl. 14:38 (gruppens svar):* to svar etter 10.7. a) Modellene til Anthropic og OpenAI er Claude Haiku 5.5 (`claude-haiku-5-5`) og GPT-6 Luna (`gpt-6-luna`), som spesifikasjonen 10.7 valgte. Det åpne punktet er lukket. b) Mangler nøkkelen, skrives ingen rader, som når Ollama ikke kjører: hentingen sier hvilken variabel som mangler, og man kan legge den inn og hente igjen samme kveld. En feil hos tjenesten etter kallet gir fortsatt en rad med grunnen. Det endrer kontrollpunktet i story 10.7 om at en nøkkel som mangler, gir en rad. Det bygges i spesifikasjonen 10.7b.

*Lagt til 2026-10-22 kl. 15:13:* 10.7b er squash-flettet i `286caa8`, PR #84, låst til head-en `907708d` (spesifikasjonen `spec-10-7b-noekkel-som-mangler-gir-ingen-rader.md`). Kontrollpunktet over om at en nøkkel som mangler, gir «ingen tekst og en rad i loggen», gjelder ikke lenger for nøkkelen: mangler den, eller har den tegn som ikke kan sendes, stopper KI-steget før noe sendes, uten rader, og man kan legge den inn og hente igjen samme kveld. En feil hos tjenesten etter kallet gir fortsatt en rad med grunnen, og det er fortsatt ingen overgang til en annen tjeneste. Hele settet: 3082 bestått og 17 hoppet over, og CI var grønn på head-en (39784625305). Begge mutantene, M1 og M2, ble fanget.

### Story 10.8: ChatGPT med «Sign in with ChatGPT»

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-05, gruppens beslutning 04.10.* **Kandidat til v1.1.**

**Blokkert av:** oppfølgingspunktet «Brukes innholdet til trening når appen
bruker et ChatGPT-abonnement?» i `docs/kilder-og-rettigheter.md`. Ingen av
sidene som er lest, sier det.

Som **bruker med ChatGPT Plus eller Pro**, vil jeg kunne logge inn med ChatGPT,
så KI-teksten bruker abonnementet jeg har.

**Oppfyller:** FR-608 · **Begrenses av:** `AD-2`, `AD-8`, `AD-12`

**Kontroll — hva testen ser etter:**
- Innloggingen går via `127.0.0.1`, og tokenfila ligger under `data/ki/`, som er
  gitignorert (regel 10)
- Samme port `Modell` som de andre tjenestene
- Tokenet står aldri i loggen, i en feilmelding eller på en side
- **Ville feilet hvis:** tokenfila lå et sted git kunne ta med. Da kan en
  innlogging havne i det offentlige repoet

**Avhenger av:** 10.7. **Én økt:** avgjøres i planen.

*Avgjort 2026-11-08 kl. 12:25 (gruppens svar):* story 10.8 og KI for børsmeldinger blir liggende, av etiske grunner og etter reglene. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

### Story 10.9: KI-teksten forklarer det siden viser

*Lagt til 2026-11-07 kl. 00:06, etter gruppens svar 06.11 kl. 20:35 og 20:38.* Svarene og rådets anbefaling er ført etter instruksjonen kl. 00:04 i `docs/ai-prompts/2026-11-07.md` og instruksjonen kl. 21:47 i `docs/ai-prompts/2026-11-06.md`; de står ikke andre steder i repoet. Storyen har foreløpig bare dette, og resten skrives med spesifikasjonen.

*Avgjort 2026-11-06 kl. 20:35 (gruppens svar):* KI-teksten forklarer hver sjekk med vanlige ord, og setningen om dagene får datoen signalet skiftet.

*Avgjort 2026-11-06 kl. 20:38 (gruppens svar):* i tillegg mønstre som appen regner ut, bare om det som har skjedd, og som modellen forklarer. Rådet anbefalte å vente med mønstrene. Modellen finner aldri mønstre selv: en liten modell med få tall ser mønstre som ikke finnes, og kontrollen kan ikke sjekke dem; og et mønster leses som et varsel, nær en anbefaling.

**Målet:** aksjesiden forstås på første lesning, målt med del B i brukertesten (`docs/brukertest.md`).

*Avgjort 2026-11-06 kl. 22:05 (gruppens svar):* appen regner ut tre mønstre: hvor ofte signalet hadde hver retning de siste 20 børsdagene, hvor ofte aksjen gikk samme vei som hovedindeksen de siste 5 børsdagene, og hvor mange ganger retningen skiftet den siste måneden. Det tredje la gruppen til; rådet foreslo de to første. KI-teksten har én setning per sjekk og én om mønstrene. Storyen bygges før UX-rettingene fra 06.11 (U75–U102 i `docs/ux-logg.md`); rådet anbefalte UX-rettingene først.

*Avgjort 2026-11-06 kl. 22:16 og 22:23 (gruppens svar):* KI-teksten står i rammen «Signalet forklart», med appens setninger først og bryteren fast øverst til høyre, både med KI på og av. Lenken til investorsiden står som en boble nederst, og NewsWeb nevnes ikke. Det endrer beslutningen 06.10 under story 10.5, der aksjedetaljen nevner NewsWeb uten lenke. Svarene og rådets anbefaling er ført etter instruksjonen kl. 00:20 i `docs/ai-prompts/2026-11-07.md`.

*Svar 2026-11-07 kl. 08:58 (gruppens svar):* forslagene i spørsmål 1–10 i [`spec-10-9-ki-teksten-forklarer-det-siden-viser.md`](../implementation-artifacts/spec-10-9-ki-teksten-forklarer-det-siden-viser.md) er godtatt, med ordstillingen «minst siden ‹dato›» i spørsmål 2, ikke «siden minst ‹dato›» som i forslaget. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 09:10 i `docs/ai-prompts/2026-11-07.md`.

*Svar 2026-11-07 kl. 12:32 (gruppens svar):* forslagene i spørsmål 1–4 under «Spørsmål til gruppen før flettingen» i [`spec-10-9-ki-teksten-forklarer-det-siden-viser.md`](../implementation-artifacts/spec-10-9-ki-teksten-forklarer-det-siden-viser.md) er godtatt: 1) kontrollen stopper ikke en tekst som deler mønstrene i to setninger; prompten ber fortsatt om én, og hjelpen sier «en setning eller to» (VG4); 2) tellingene godtas bare i formene, ved feltet sitt, ikke i `ANTALLENE` (BH2, ECH5); 3) de faste formene for sjekkene står til tellingen for 10.4 etter fem kvelder med versjon 5, og tas opp igjen da; 4) de fete navnene på sjekkene bygges i 8.20a. Rådet anbefalte alle fire. Svaret er ført etter instruksjonen kl. 12:47 i `docs/ai-prompts/2026-11-07.md`.

*Ferdig 2026-11-07 kl. 12:55:* PR #116 er squash-flettet i `03bd75c7`, låst til head-en `9557777e` (spesifikasjonen [`spec-10-9-ki-teksten-forklarer-det-siden-viser.md`](../implementation-artifacts/spec-10-9-ki-teksten-forklarer-det-siden-viser.md)). Promptversjon 5: KI-teksten forklarer hver sjekk med vanlige ord og de tre mønstrene appen regner ut, i rammen «Signalet forklart». CI var grønn på head-en (run 42370033815) og på flettecommiten (run 42370225294). Hele settet før den siste commiten med kode og tester (`c7159bb9`, Utført-linja kl. 12:14): 4330 bestått, 24 hoppet over, og bare 6 porttester for `start.ps1` som feilet. Etter svaret kl. 12:32 ble bare dokumenter endret (`9557777e`), og dokumenttestene og testene som leser `docs/hjelp.md` ga 993 bestått, 7 hoppet over og bare de 7 porttestene for `start.ps1` som feilet. Jobben tar main fra midnatt, så den bruker versjon 5 fra kjøringen søndag 08.11.


### Story 10.10: Rikere KI-tekster

*Lagt til 2026-11-11, etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-11.md` (gitt første gang 10.11 kl. 16:28) og gruppens svar 10.11 kl. 16:18.* Spesifikasjonen står i [`spec-10-10-rikere-ki-tekster.md`](../implementation-artifacts/spec-10-10-rikere-ki-tekster.md), med spørsmålene, svarene, triagen av gjennomgangene og mutantene.

Som **bruker**, vil jeg at KI-tekstene sier hvilke aksjer og bransjer som skilte seg ut, og at de har korte setninger, så jeg forstår dagen og aksjen på første lesning.

**Oppfyller:** FR-607, FR-603, svaret 10.11 kl. 16:18 · **Begrenses av:** FR-601, FR-602, FR-605, NFR-06, `AD-10`

**Kontroll — hva testen ser etter:**
- Teksten om dagen (dag-2) har navnene på høyst fem som skilte seg ut, 3 av 3 først og resten som antall, bransjene som steg og falt mest i snitt, antallet mot vanlig og hovedindeksen siste fem børsdager, i fast rekkefølge
- Teksten om én aksje (versjon 6) har korte setninger og ingen tall som er 0
- Kontrollen sjekker hvert navn og hvert tall, og stopper «bør», «verdt å følge», «følg med» og «vil»
- Min liste står som en linje appen skriver under teksten, ikke i KI-teksten
- Tekster med dag-1 vises fortsatt
- **Ville feilet hvis:** et navn sto med feil styrke eller retning, et navn manglet, et tall var 0 eller feil, eller forsiden regnet et annet grunnlag enn hentingen

*Avgjort 2026-11-11 kl. 16:05 (gruppens svar):* forslagene i spørsmål 1–5 og 7–9 er godtatt, og demoen viser tekster fra Gemma (spørsmål 6).

*Avgjort 2026-11-11 kl. 17:21 (gruppens svar):* teksten om dagen får Min liste, antallet mot vanlig og hovedindeksen siste uke. Rådet anbefalte de to første, og gruppen valgte også den tredje.

*Avgjort 2026-11-11 kl. 19:30 (gruppens svar):* formen med antallet i én bransje står bare uten «mest», rekkefølgen er fast, og storyen flettes i kveld. Rådet anbefalte det. Spørsmål 13 (BH2) står åpent til gruppen har svart.

*Avgjort 2026-11-15 kl. 05:20 (gruppens svar 15.11 kl. 05:20, spørsmål 17 i `spec-9-13-dokumentrunden-etter-v1-1.md`, rådet anbefalte det):* spørsmål 13 (BH2) i 10.10 godtas som foreslått. Hentingen fyller ikke inn eldre dager, og en dag uten tekst sier «Dagen er uten KI-tekst.».

*Ferdig 2026-11-11:* PR #145 er squash-flettet i `e5268b30`, låst til head-en `497548e0`.

*Rettet 2026-11-12 (story 10.11, gruppens svar 11.11 kl. 22:04):* formene med «mest» er nå «I snitt steg ‹bransje_mest_opp› mest av bransjene med minst to aksjer.» og det samme med «falt», i promptversjon dag-3, og kontrollen godtar bare dem. Formene uten «av bransjene med minst to aksjer» i dag-2 gjelder ikke lenger. Se story 10.11.

### Story 10.11: «mest av bransjene med minst to aksjer» i teksten om børsdagen

*Lagt til 2026-11-12, etter instruksjonen kl. 17:03 12.11 (føres i dagsfila med flettingen) og gruppens svar 11.11 kl. 22:04 på funn 4 fra demoprøven.* 10.11 var neste ledige nummer i Epic 10. Spesifikasjonen står i [`spec-10-11-mest-av-bransjene-med-minst-to-aksjer.md`](../implementation-artifacts/spec-10-11-mest-av-bransjene-med-minst-to-aksjer.md), med spørsmålene og forslagene.

Som **bruker**, vil jeg at teksten om børsdagen sier at bransjen som steg eller falt mest er regnet av bransjene med minst to aksjer, så den ikke ser feil ut når børsometeret viser en bransje med én aksje som falt mer.

**Oppfyller:** FR-607, FR-603, svaret 11.11 kl. 22:04 · **Begrenses av:** FR-605, NFR-06, `AD-7`, `AD-10`, regel 19

**Kontroll — hva testen ser etter:**
- Formene med «mest» i prompten sier «av bransjene med minst to aksjer», og prompten har versjon dag-3
- Kontrollen godtar bare de nye formene for «mest»
- En bransje med én aksje med en endring blir aldri «mest»
- Grunnlaget og tallene er de samme som i dag-2, og en tekst med dag-2 vises fortsatt
- Hjelpen ved «Børsdagen kort fortalt» og `docs/hjelp.md` sier det samme
- **Ville feilet hvis:** en form med «mest» uten «av bransjene med minst to aksjer» besto, eller en bransje med én aksje ble «mest»

*Avgjort 2026-11-11 kl. 22:04 (gruppens svar):* formene med «mest» i teksten om børsdagen sier at bransjen er den som steg eller falt mest av bransjene med minst to aksjer (funn 4 fra demoprøven). Rådet anbefalte det. Svaret er gjengitt fra instruksjonen kl. 17:03 12.11, fordi det ikke står andre steder i repoet.

*Avgjort 2026-11-12 kl. 19:06 (gruppens svar):* forslagene i alle seks spørsmålene i spesifikasjonen er godtatt som bygget, og PR #149 flettes i natt etter 3.7. Rådet anbefalte det. Svaret er gjengitt fra tillegg 4 til instruksjonen kl. 17:03.

*Avgjort 2026-11-13 kl. 10:18 (gruppens svar, tillegg 8):* rekkefølgen er 3.7, 10.11, 8.27 og 8.19, fordi notatvinduet sto og ventet på et spørsmål i natt. Rådet anbefalte det.

*Lagt til 2026-11-13:* 10.11 er flettet med PR #149 i `0c223890` kl. 14:19, låst til head-en `1402fed3` (main med 3.7 flettet inn), etter instruksjonen 12.11 kl. 17:03 og tillegg 1–7 i `docs/ai-prompts/2026-11-12.md` og tillegg 8 i `docs/ai-prompts/2026-11-13.md`. Flettingen ble en vanlig merge-commit, ikke squash som de andre. Hjelpen ved «Børsdagen kort fortalt» er den korte teksten fra spørsmål 4, 50 ord. Hele settet lokalt i fire deler kl. 13:08–14:14 (`date`), hver del bare når ingen annen pytest kjørte: 5632 bestått, 24 hoppet over og 0 feilet, til sammen de 5656 som `pytest --collect-only` finner. CI var grønn på head-en (run 43431952221). Treet i `0c223890` er likt treet på `1402fed3`. Testene for dokumentene på main etter flettingen: 2847 bestått, 7 hoppet over.

### Story 10.12: Kontrollen av KI-teksten for én aksje fanger tall og råd utenfor ordlistene

*Lagt til 2026-11-24, etter instruksjonen kl. 21:54 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 21:47 på spørsmål 1 i `_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`; rådet anbefalte det.* G1 (D-BH1, høy) og G2 (D-BH2 høy, D-AA3 og D-VG1 middels) fra kodegjennomgangen av v1. Storyen står i backlog og bygges **etter brukertest 2**, som den første av storyene derfra, fordi de gjelder NFR-06 og det brukeren leser. Ingen kode er endret.

*Endret 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det, instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`):* brukertest 2 er utsatt, og storyen bygges og flettes **før brukertest 2**, ikke etter.

Som **bruker som leser KI-teksten** vil jeg at en tekst med et oppdiktet tall eller et råd om å kjøpe eller selge ikke vises, så det jeg leser, bare forklarer det siden viser.

**Oppfyller:** G1 og G2 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47), NFR-06, FR-603 · **Begrenses av:** FR-601, FR-602, FR-604, AD-7, regel 22

**Funnene:**
- G1: oppdiktede tall og mengder består kontrollen for én aksje: de faste tallene 2, 3, 20 og 50 er lov hvor som helst, og «doblet», «øre» og «million» fanges ikke. Siden viser tallet med prikket strek, som om det var prøvd
- G2: et råd uten ord fra listene består både kontrollen og vakta på siden, også på engelsk. Kontrollen for én aksje er en ordliste. Visningen bruker bare den korte vakta, så rader som besto før 11.11, vises fortsatt. Flere ord i listene har ingen test

**Kontroll — hva testen ser etter:**
- En tekst med et tall eller en mengde som ikke står i grunnlaget, består ikke, også når tallet er et av de faste eller står med ord
- Et råd om å kjøpe eller selge består ikke, heller ikke uten ord fra listene eller på engelsk, og visningen stopper det samme som kontrollen
- Hvert ord i listene har en test
- **Ville feilet hvis:** en av setningene gjennomgangen prøvde mot `ki_kontroll.kontroller` 24.11, besto; testen feiler før rettingen

**Planen avgjør** hvordan et råd uten ord fra listene fanges, og hva som skjer med radene som alt har bestått.

**Til brukertest 2:** ingen kode endres før testen. Gruppen leser KI-teksten for aksjen i oppgave B før testen (`docs/brukertest.md`, «Før testen (brukertest 2)»).

**Avhenger av:** 10.2, 10.3, 10.9, 10.10. **Én økt:** nei, trolig to.

*Endret 2026-11-30 (gruppens svar 30.11 kl. 20:34–20:40, rådet anbefalte det; instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md`, steg 5):* 10.12 er **erstattet av story 10.16** og flettes ikke. Den ble bygget på grenen `10-12-kontrollen-fanger-tall-og-raad` og gjennomgått to ganger: første gjennomgang hadde 31 funn, og alt på høy og middels ble rettet; andre gjennomgang, av rettingene, hadde 2 høye og 6 på middels, som sto åpne. PR #182 er lukket uten fletting. Spesifikasjonen, gjennomgangene og testsetningene står på grenen, og spørsmål 1–3 vurderes på nytt i 10.16.

### Story 10.13: «Børsdagen kort fortalt» på en valgt dag bruker lista den dagen, og stjernen på en aksje som er tatt ut

*Lagt til 2026-11-24, etter instruksjonen kl. 21:54 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 21:47 på spørsmål 1 i `_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`; rådet anbefalte det.* G3 (C-ECH1, C-AA1 og C-VG3, middels) og G4 (C-ECH2, middels) fra kodegjennomgangen av v1. Storyen står i backlog og bygges **etter brukertest 2**, som den andre av storyene derfra. Den står i Epic 10 fordi «Børsdagen kort fortalt» er story 10.6; stjernen i G4 er fra 8.3 i Epic 8 og tas med her fordi begge gjelder «Vis dagen». Ingen kode er endret.

*Endret 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det, instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`):* brukertest 2 er utsatt, og storyen bygges og flettes **før brukertest 2**, ikke etter.

Som **bruker som ser på en tidligere dag** vil jeg at teksten om børsdagen og stjernen virker for lista den dagen, så siden ikke mister teksten eller viser en engelsk feilside etter et bytte i lista.

**Oppfyller:** G3 og G4 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47), FR-607, FR-111 · **Begrenses av:** FR-409, FR-412, AD-7, regel 22

**Funnene:**
- G3: «Børsdagen kort fortalt» på en valgt dag regnes av lista i dag, ikke lista den dagen. Etter et bytte i lista faller teksten bort for dagene før byttet. Ingen test har en valgt dag med endret liste. 2.11 (ECH5) rettet det samme på aksjesiden
- G4: stjernen på en aksje som er tatt ut, gir 400 med Werkzeugs engelske side, fra en vanlig knapp i «Vis dagen»

**Kontroll — hva testen ser etter:**
- En valgt dag før et bytte i lista viser «Børsdagen kort fortalt» for lista den dagen
- Stjernen på en aksje som er tatt ut, gir ikke en engelsk feilside
- **Ville feilet hvis:** teksten for en valgt dag ble regnet av lista i dag, eller knappen ga 400; testen feiler før rettingen

**Planen avgjør** om stjernen kan settes på en aksje som er tatt ut, eller om knappen ikke vises.

**Avhenger av:** 10.6, 2.11, 8.3. **Én økt:** ja.

*Lagt til 2026-11-30:* 10.13 er flettet. PR #183 er squash-flettet i `7e1e2c5a` 30.11 kl. 20:55, låst til head-en `7082fcef` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46499064373), med 6351 bestått og 101 hoppet over i jobben `pytest`. ECH1 (middels), en aksje som tas ut og inn igjen, står etter gruppens svar til periodene får egen tabell, som svaret 08.11 kl. 21:35 sa. Spørsmål 1–4 er tatt som foreslått. Ingen migrering. Koden når kveldsjobben først 01.12.

### Story 10.14: Hentingen sender «Utenfor målingen» for egne aksjer

*Lagt til 2026-11-24, etter instruksjonen kl. 21:54 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 21:47 på spørsmål 1 i `_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`; rådet anbefalte det.* G12 (D-AA1 og D-VG3, middels) fra kodegjennomgangen av v1. Storyen står i backlog og bygges **etter brukertest 2**, som den femte av storyene derfra. Ingen kode er endret.

*Endret 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det, instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`):* brukertest 2 er utsatt, og storyen bygges og flettes **før brukertest 2**, ikke etter.

Som **bruker med en egen aksje** vil jeg at KI-teksten sier at grensene i signalet ikke er målt på aksjen, så teksten sier det samme som merket på siden.

**Oppfyller:** G12 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47), kontrollen i 10.1, FR-412 · **Begrenses av:** FR-603, NFR-06, AD-7, AD-13, regel 22

**Funnet:** hentingen sender aldri merket «Utenfor målingen». Etter 2.12 kan lista ha egne aksjer, og KI-teksten for dem sier ikke at grensene ikke er målt på aksjen (story 10.1). Ingen test kjører hentingen med en slik aksje.

**Kontroll — hva testen ser etter:**
- Hentingen sender merket for en aksje som er «Utenfor målingen», og ikke for de andre
- Testen kjører hentingen selv med en slik aksje i lista, ikke bare funksjonen som lager grunnlaget
- **Ville feilet hvis:** hentingen sendte grunnlaget uten merket for en slik aksje; testen feiler før rettingen

**Avhenger av:** 10.1, 10.2, 2.12, 2.13. **Én økt:** ja.

*Lagt til 2026-11-30:* 10.14 er flettet. PR #186 er squash-flettet i `5eb7c701` 30.11 kl. 21:43, låst til head-en `0a51128b` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46507052987), med 6549 bestått og 101 hoppet over i jobben `pytest`. Etter svarene: testen for en basefeil er skrevet (VG1), og teksten gruppen ga, står under «Hva som sendes» i `docs/kilder-og-rettigheter.md`, med én presisering mot koden: selskapsnavn sendes for aksjene som skilte seg ut, høyst fem, og bransjenavn for bransjene med minst to aksjer med en endring. At kontrollen ikke krever setningen om merket (AA2), er story 10.18 i backlog, som tas etter at gruppen har lest den første KI-teksten for en egen aksje. Spørsmål 2–7 er tatt som foreslått. Ingen migrering. Kveldsjobben bruker 10.14 første gang 01.12, fordi den kjører commiten main hadde ved midnatt.

### Story 10.15: Et tomt svar eller et avslag stopper bare KI-teksten for den ene aksjen

*Lagt til 2026-11-24, etter instruksjonen kl. 21:54 i `docs/ai-prompts/2026-11-24.md` og gruppens svar kl. 21:47 på spørsmål 4 i `_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`; rådet anbefalte det.* G11 (D-ECH1 og D-ECH2, middels) fra kodegjennomgangen av v1. Storyen står i backlog og bygges **etter brukertest 2**, etter storyene fra spørsmål 1. Ingen kode er endret.

*Endret 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det, instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`):* brukertest 2 er utsatt, og storyen bygges og flettes **før brukertest 2**, ikke etter.

Som **bruker** vil jeg at de andre aksjene og børsdagen får KI-teksten sin selv om modellen gir et tomt svar eller avslår for én aksje, så én tekst som mangler, ikke tar hele kvelden.

**Oppfyller:** G11 i kodegjennomgangen av v1 (svaret 24.11 kl. 21:47) · **Begrenses av:** FR-604, NFR-04, AD-7, regel 22

**Funnet:** ett tomt svar, ett avslag eller en feil nøkkel regnes som at modellen feilet. Da kalles den ikke for resten av aksjene eller for dagen, og radene står, så hele børsdagen blir uten KI-tekst. Valget ble gjort for en modell som henger (`spec-10-2b`, `spec-10-7b`).

**Kontroll — hva testen ser etter:**
- En tidsfrist eller en nettfeil stopper KI-teksten for resten av kvelden, som nå
- Et tomt svar eller et avslag gjelder bare den ene aksjen: raden sier det, og hentingen går videre til neste aksje og til teksten om dagen
- **Ville feilet hvis:** ett tomt svar stoppet resten, eller en modell som henger, ble kalt for hver aksje; testen feiler før rettingen

**Planen avgjør** hva en feil nøkkel regnes som.

**Avhenger av:** 10.2, 10.6, 10.7. **Én økt:** ja.

*Lagt til 2026-11-30:* 10.15 er flettet. PR #187 er squash-flettet i `37a725af` 30.11 kl. 21:28, låst til head-en `2b4511cc` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46504618802), med 6527 bestått og 101 hoppet over i jobben `pytest`. Etter svarene: grensen på tre på rad står, testene som manglet, er skrevet (VG1, VG2 og VG3), og setningen på siden er «Ingen KI-tekst for denne dagen: modellen ga ingen tekst da hentingen gikk.» Gruppen kan snu setningen. Avslag fra Gemini er story 10.17 i backlog. Spørsmål 2, 3 og 6 står som de er. Ingen migrering. Koden når kveldsjobben først 01.12.

### Story 10.16: Teksten om én aksje består bare når hver setning er en av formene prompten gir

*Lagt til 2026-11-30, etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md`, steg 6, og gruppens svar 30.11 kl. 20:34–20:40, rådet anbefalte det, på spørsmål 4 i spesifikasjonen for 10.12.* Storyen erstatter 10.12, som ble lukket uten fletting (PR #182): to gjennomganger viste at en liste over ord og en regel for tallenes plass lukker setningene den er prøvd mot, og at neste leser finner nye. Storyen bygges fra main etter 10.13, 2.24, 10.15 og 10.14, og flettes før brukertest 2.

Som **bruker som leser KI-teksten** vil jeg at teksten om en aksje bare har setninger appen kjenner, med tallene og ordene fra aksjens egne data den dagen, så det jeg leser, ikke kan være et råd, en spådom eller et oppdiktet tall.

**Oppfyller:** G1 og G2 i kodegjennomgangen av v1, de åpne funnene i 10.12 (A1–A7), NFR-06, FR-603 · **Begrenses av:** FR-601, FR-602, FR-604, AD-7, AD-8, AD-10, regel 16 og 22; ingen migrering, og ingen tekst i den ekte basen lages på nytt

**Kontroll — hva testen ser etter:**
- En tekst om én aksje består bare når hver setning er en av formene prompten gir: formene for de tre sjekkene, merket, ordlyden om hovedindeksen, setningen om retningen og setningene om mønstrene
- Tall og ord som fylles inn i en form, stemmer med grunnlaget for aksjen den dagen, for eksempel styrken, retningen, fortegnet for sjekken og antallene i mønstrene
- De sju setningene fra kodegjennomgangen består ikke, og heller ikke de høye funnene fra de to gjennomgangene av 10.12
- De 24 setningene som har bestått med dagens prompt, består ikke med oppdiktede tall
- Tekstene med dagens promptversjon som har bestått i den ekte basen, består fortsatt. Basen leses bare med `mode=ro`
- Hjelpen sier hva kontrollen gjør, og bildene og avtrykkene er tatt på nytt
- **Ville feilet hvis:** en setning utenfor formene besto, eller en form med et tall som ikke stemmer med grunnlaget; testen feiler før rettingen

**Planen avgjør** hva som skjer med tekster fra eldre promptversjoner i visningen, og om ordlista fra 10.12 trengs ved siden av formene (spørsmål 1–3 i 10.12 vurderes på nytt her).

**Avhenger av:** 10.2, 10.9, 10.10 og grenen for 10.12 (testsetningene og de to gjennomgangene). **Én økt:** nei, trolig to.

*Lagt til 2026-12-01:* 10.16 er flettet. PR #188 er squash-flettet i `7129a09d` 01.12 kl. 14:32, låst til head-en `ca1f33f7` (main flettet inn i grenen), etter instruksjonen kl. 12:46 i `docs/ai-prompts/2026-12-01.md` og gruppens svar 01.12 kl. 10:07. CI var grønn i alle fire jobbene (run 46653628697), med 6942 bestått og 101 hoppet over i jobben `pytest`. Jobben på macOS ble avbrutt første gang uten at et steg startet, og besto da den ble kjørt på nytt. Etter svarene: spørsmål 1–6 er tatt som foreslått, de svakere eldre testene er story 10.19 i backlog, og prompten har versjon 7, som bare gir formene. Prøvekjøringen 01.12 kl. 13:56 med `gemma4:e4b` på en kopi av basen: 54 av 54 tekster for de tre siste børsdagene besto, og 5 av 5 med merket lagt til i grunnlaget. Gjennomgangen av promptversjon 7 hadde ett funn på middels, som er rettet, og den smale gjennomgangen av rettingene hadde ingen på middels eller høy grad. Spørsmål 9, 10 og 11 står åpne, alle lave, og tre lave funn om prompten står til neste promptversjon. Ingen migrering. Kveldsjobben bruker promptversjon 7 første gang 02.12, fordi den kjører commiten main hadde ved midnatt.

*Lagt til 2026-12-01 (gruppens svar kl. 17:39, rådet anbefalte det):* spørsmål 9, 10 og 11 i spesifikasjonen er svart på, og alle tre står som foreslått.

### Story 10.17: Et avslag fra Gemini får sin egen grunn

*Lagt til 2026-11-30, etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md`, steg 3, og gruppens svar 30.11 kl. 20:34–20:40, rådet anbefalte det, på spørsmål 4 i spesifikasjonen for 10.15.* AA1 og ECH1 fra gjennomgangen av 10.15: `src/ki_gemini.py` har ingen gren for et avslag, og hvordan tjenesten melder en sikkerhetsstopp, er ikke slått opp. Storyen står i backlog.

Som **bruker med Gemini som tjeneste** vil jeg at et avslag for én aksje bare gjelder den aksjen, som hos de to andre skytjenestene, så de andre aksjene og børsdagen får teksten sin.

**Oppfyller:** spørsmål 4 i 10.15 (svaret 30.11) · **Begrenses av:** FR-604, FR-605, NFR-04, AD-8; ingen kall til tjenesten i testene

**Kontroll — hva testen ser etter:**
- Formen på et avslag er slått opp i tjenestens dokumentasjon, og står i spesifikasjonen med kilden
- Et avslag gir en egen grunn og slaget «svaret», så hentingen går videre til neste aksje
- **Ville feilet hvis:** et avslag fra Gemini stoppet resten av aksjene; testen feiler før rettingen

**Avhenger av:** 10.7 og 10.15. **Én økt:** ja.

### Story 10.18: Kontrollen og setningen om merket «Utenfor målingen»

*Lagt til 2026-11-30, etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md`, steg 4, og gruppens svar 30.11 kl. 20:34–20:40, rådet anbefalte det, på spørsmål 1 i spesifikasjonen for 10.14.* AA2 fra gjennomgangen av 10.14: kontrollen krever ikke at teksten sier at grensene ikke er målt på aksjen når merket er med, og ingen ekte modell er prøvd med linja i prompten. Storyen står i backlog og tas **etter at gruppen har lest den første KI-teksten for en egen aksje**.

Som **bruker med en egen aksje** vil jeg at KI-teksten sier det samme som merket på siden, så jeg ser at grensene ikke er målt på aksjen.

**Oppfyller:** spørsmål 1 i 10.14 (svaret 30.11), kontrollen i 10.1 · **Begrenses av:** FR-603, FR-604, NFR-06, AD-7, AD-8

**Kontroll — hva testen ser etter:**
- Det gruppen fant i den første KI-teksten for en egen aksje, står i spesifikasjonen
- Kontrollen leser merket i grunnlaget: med merket skal setningen stå, og uten merket skal den ikke stå
- **Ville feilet hvis:** en tekst uten setningen besto med merket i grunnlaget; testen feiler før rettingen

**Planen avgjør** om en tekst uten setningen stoppes, eller om appen skriver setningen selv.

**Avhenger av:** 10.14 og 10.16. **Én økt:** ja.

### Story 10.19: De eldre testene av kontrollen ser på grunnen

*Lagt til 2026-12-01, etter instruksjonen kl. 12:46 i `docs/ai-prompts/2026-12-01.md`, steg 2, og gruppens svar 01.12 kl. 10:07 på spørsmål 5 i spesifikasjonen for 10.16, rådet anbefalte det.* Med punktet om formene i 10.16 stoppes enhver fri tekst. Eldre tester som bare sier at en tekst ikke består, uten å se på grunnen, består derfor også om punktet de var skrevet for, ble tatt ut: 9 linjer i `tests/test_ki_modell.py`, 8 i `tests/test_ki_teksten_forklarer.py` og 2 i `tests/test_rikere_ki_tekster.py`, talt med søk 30.11 og ikke lest én for én. Storyen står i backlog.

Som **den som endrer kontrollen** vil jeg at hver eldre test feiler når punktet den ble skrevet for, tas ut, så en feil i punkt 1–4 ikke skjules av punktet om formene.

**Oppfyller:** spørsmål 5 i 10.16 (svaret 01.12) · **Begrenses av:** FR-603, NFR-06, AD-8; ingen endring i hva kontrollen stopper

**Kontroll — hva testen ser etter:**
- Linjene er lest én for én, og tallet står i spesifikasjonen
- Hver test som bare sa at teksten ikke besto, ser nå på grunnen fra punktet sitt, eller er tatt ut med en setning om hvilket punkt som dekker den
- For hvert av punktene 1–4: tas punktet ut av koden, feiler minst én test som ikke hører til punktet om formene
- **Ville feilet hvis:** et punkt i kontrollen kunne tas ut uten at en test feilet; prøvd med én endring i koden for hvert punkt

**Planen avgjør** om noe i punkt 1–4 som punktet om formene nå dekker, tas ut av koden.

**Avhenger av:** 10.16. **Én økt:** ja.

---

## Epic 6: Børsmeldinger i oversikten 🔒

*Ute av v1 fra 2026-09-28 (plan B, punkt 1 i `prd.md` §8).* Storyene står som plan for en senere versjon.

> **Blokkert av åpent punkt 1 og 19.** Euronext forbyr automatisert henting uten
> tillatelse, og punkt 19 gjelder om innhold i det hele tatt kan sendes til en
> modelltjeneste.
>
> **Et nei stryker epicen i sin helhet — og tar Epic 5 med seg ned.**
> Logikken i `meldinger.py` er allerede bygget og testet; den blir liggende som
> kode uten datakilde.

*Avgjort 2026-11-08 kl. 12:25 (gruppens svar):* story 10.8 og KI for børsmeldinger blir liggende, av etiske grunner og etter reglene. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

### Story 6.1: Meldingslageret som port 🔒

Som **utvikler**, vil jeg at meldingene nås gjennom en port, så resten av
systemet ikke vet hvor de kom fra.

**Oppfyller:** — *(grunnlag for FR-404)* · **Begrenses av:** `AD-3`, `AD-2`

**Kontroll — hva testen ser etter:**
- `Meldingslager` har én skriver, og lesere går gjennom porten. *Het
  `Meldingskilde` til 2026-09-24*
- Hele porten prøves mot en minneimplementasjon
- **Ville feilet hvis:** meldingshentingen kalte nettet fra en modul utenfor skallet. `AD-2` krever én hentefunksjon per kilde, i sin egen skallfil

**Én økt:** ja.

### Story 6.2: Etterfylling med avkortingsvakt 🔒

Som **gruppe**, vil jeg at en avkortet henting stopper i stedet for å levere et
halvt resultat, så vi ikke bygger et meldingslager med usynlige hull.

**Oppfyller:** FR-404, FR-405 · **Begrenses av:** `AD-2`, `AD-20`

**Kontroll — hva testen ser etter:**
- `overflow: true` i svaret stopper hentingen og rapporterer feilen
- Et intervall som deles og hentes på nytt gir ikke dubletter i lageret
- `messageId` er primærnøkkel, så gjentatte svar er idempotente
- **Ville feilet hvis:** koden stolte på antall meldinger i stedet for `overflow`. Taket ligger mellom 557 og 601, og API-et returnerer HTTP 200 uten feilmelding når det kutter

**Én økt:** ja.

### Story 6.3: Deduplisering av språkdubletter 🔒

Som **bruker**, vil jeg se hver melding én gang, så den norske og engelske
versjonen ikke fyller lista med det samme.

**Oppfyller:** FR-501 · **Begrenses av:** `AD-14`, `AD-20`, NFR-05

**Kontroll — hva testen ser etter:**
- Dedupliseringen skjer **før** kategorifilteret
- To oversettelser av samme melding gir én rad, og den norske vinner
- Dublettnøkkelen tåler at tidsstemplene kommer i ulik representasjon
- **Ville feilet hvis:** rekkefølgen ble snudd. Da telles dubletter som passerer filteret to ganger — og `AD-14` finnes nettopp for det

**Én økt:** ja. **Merk:** `gjett_spraak` slår systematisk feil for Vår Energi,
åpent punkt 16. Storyen må ikke arve feilen.

### Story 6.4: Kategorifilteret i tre bøtter 🔒

Som **bruker**, vil jeg at rutinemeldinger sorteres bort av regler, så KI-laget
bare får det reglene ikke kan skille.

**Oppfyller:** FR-502 · **Begrenses av:** `AD-14`, `AD-1`

**Kontroll — hva testen ser etter:**
- Hver kategori havner i nøyaktig én bøtte
- En ukjent kategori vises merket «ukjent kategori» og sendes **ikke** til KI
- Filteret er ren logikk uten I/O
- **Ville feilet hvis:** ukjente kategorier ble sendt til KI-laget likevel. Prompten er skrevet for samlekategorien, og et svar som ser like sikkert ut men kommer fra en modell utenfor sitt område, er verre enn ingen vurdering

**Én økt:** ja.

### Story 6.5: Meldinger i aksjedetaljen 🔒

Som **bruker**, vil jeg se meldingene som gjelder aksjen der jeg leser om den,
så jeg slipper å lete et annet sted.

**Oppfyller:** FR-503, del av FR-203 · **Begrenses av:** `AD-1`, NFR-05

**Kontroll — hva testen ser etter:**
- Meldingene vises i aksjedetaljen, filtrert etter FR-502
- Eks.dato vises ikke som melding, men som merking
- **Ville feilet hvis:** utbyttemerkingen tok eks.dato herfra i stedet for fra kursserien. Da hviler FR-407 på en epic som kan strykes
- *Lagt til 2026-09-25:* telleren for funnet og vist, og bryteren Anbefalt/Alle
  (FR-203). Med Alle vises også det som er filtrert bort, merket med grunnen
- **Ville også feilet hvis:** bryteren endret hva KI-laget vurderer. Da kan KI
  på og av ikke sammenlignes (FR-602)

**Én økt:** ja.

---

## Epic 7: Kommende finansielle hendelser 🔒

*Ute av v1 fra 2026-09-28 (plan B, punkt 1 i `prd.md` §8).* Storyene står som plan for en senere versjon.

> **Blokkert av åpent punkt 1 (Euronext) og 12 (horisont og hendelsestyper).**
> *Rettet 2026-09-27:* her sto også «3 (kilde for handelskalenderen)». Punkt 3
> gjelder hvilke dager børsen er åpen, ikke finanskalenderen, og er lukket 27.09.
>
> **Et nei stryker epicen, men tar ingenting med seg ned** — ingen annen epic
> leser kalenderen.

### Story 7.1: Kalenderkilden og koblingen til selskap 🔒

Som **utvikler**, vil jeg koble kalenderhendelser til våre femten aksjer, så
hendelsene kan vises på riktig aksje.

**Oppfyller:** FR-301 · **Begrenses av:** `AD-2`, `AD-3`

**Kontroll — hva testen ser etter:**
- Koblingen skjer gjennom en oppslagstabell som vedlikeholdes manuelt
- En hendelse uten treff i tabellen forkastes ikke stille, men føres
- **Ville feilet hvis:** koblingen antok at kalenderen oppgir ticker eller ISIN. Den gjør ikke det, og det er grunnen til at tabellen må finnes

**Én økt:** ja.

### Story 7.2: Hendelser innenfor horisonten 🔒

Som **bruker**, vil jeg se hva som er på vei for aksjen, så jeg vet om det
kommer noe før jeg handler.

**Oppfyller:** FR-302, del av FR-203 · **Begrenses av:** `AD-1`, NFR-05

**Kontroll — hva testen ser etter:**
- Bare hendelser innenfor horisonten vises
- Hendelsestypene er de kalenderen oppgir
- **Ville feilet hvis:** horisonten ble hardkodet uten at åpent punkt 12 var avgjort. Tallet står i dag som `[FORELØPIG] 90` og er antatt

**Én økt:** ja.

### Story 7.3: Når kalenderen ikke svarer 🔒

Som **bruker**, vil jeg at resten av siden virker selv om kalenderen er nede, så
én kilde ikke tar ned aksjedetaljen.

**Oppfyller:** FR-303 · **Begrenses av:** NFR-03, `AD-15`

**Kontroll — hva testen ser etter:**
- Kalenderfeil gir en beskjed i seksjonen, ikke en feilside
- Signalet, grafen og meldingene vises som vanlig
- **Ville feilet hvis:** kalenderkallet lå i samme try-blokk som resten av siden. Da tar én kilde ned hele detaljen, stikk i strid med NFR-03

**Én økt:** ja.

---

## Epic 8: Tydelig for den som ikke har bygget den

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* i v1 står 8.3, Min liste, som briefen v8 lover, og 8.1 og 8.2. 8.4–8.14, 8.10b, 8.17, 8.18 og 8.19 er «Ekstra, hvis tiden rekker», etter regelen kl. 14:48. 8.0–8.0e, 8.15 og 8.16 er flettet.

### Story 8.0: De rene feilene i de to skjermbildene

*Lagt til 2026-09-29, fra gjennomgangen av skjermbildene 29.09 og regel 21.*

Som **bruker**, vil jeg at tallene står på norsk, at jeg ser hvilke aksjer som skiller seg ut og hva jeg kan klikke på, og at siden ikke sier noe som ikke stemmer, så 8.1 tester skjermbildene og ikke feil vi kjenner fra før.

**Oppfyller:** NFR-05, FR-705, navigasjonen i FR-101 · **Begrenses av:** FR-101–103, FR-706, NFR-06, regel 21

**Kontroll — hva testen ser etter:**
- Tallene følger regel 21 i begge skjermbildene: sluttkurs, endring og målingene. Én funksjon formaterer, og «-0,00» vises aldri
- Endringen i oversikten har to desimaler, som i dag, så rekkefølgen i FR-102 kan leses av
- En måling som blir lik grensen etter avrunding uten å være det, vises med så mange desimaler at forskjellen synes
- En aksje som skiller seg ut, er merket med tekst og ikke bare farge, og tabellen har fortsatt nøyaktig fem kolonner
- Selskapsnavnet ser ut som en lenke og har synlig fokus, og veien tilbake i aksjedetaljen er like tydelig
- Fotnoten i aksjedetaljen og docstringene i `app.py` og `aksjedetalj.py` sier det som stemmer etter plan B
- Tekst brukeren ser, har æ, ø og å (i dag står «for aa regne signal»)
- Datoen over tabellen avhenger ikke av sorteringen
- **Ville feilet hvis:** en rad med styrke 2 og en med styrke 1 så like ut for en som ikke ser farger, eller «-1,2 % mot 1,2 % standardavvik» sto ved en sjekk som ga -1

**Avhenger av:** ingen. 2.1c bruker samme funksjon når forklaringen lages av `maaling` og `grense`. **Én økt:** ja.

*Ferdig 2026-09-30:* flettet i `33317df`, PR #15.

### Story 8.0b: Hjelp bak et spørsmålstegn

*Lagt til 2026-10-01, Marians beslutning.*

Som **bruker**, vil jeg kunne trykke på et «?» og få forklart det appen viser, så
jeg forstår tallene uten å spørre noen.

**Oppfyller:** raden «Hjelp bak et spørsmålstegn» i v1.1-tabellen i `prd.md` §8 ·
**Begrenses av:** FR-701, FR-703, FR-704, NFR-06

Et «?» på begge skjermbildene åpner et lite vindu med fast tekst, uten nettkall og
uten KI. Det sier hva hver sjekk måler (FR-701), hvorfor akkurat disse tre (den
nye delen i §6 i `begrunnelser.md`), at grensene er valgt etter målinger over 199
børsdager (`malinger.md` §7.4 og §9), hvorfor retningen oftere blir positiv i en
stigende periode («Åpent punkt» i §6), og at signalet ikke sier noe om
fremtiden (FR-703, NFR-06).

Hjelpetekstene ligger i én fil, ikke spredt i malene, så et ord kan endres ett
sted. Min liste (8.3) bruker de samme.

**Kontroll — hva testen ser etter:**
- Tall i teksten, som 50 dager og 1,5 ganger, hentes fra `Parametre`, og en test krever det
- En test sjekker at hver tekst malene ber om, finnes i fila
- «Ingen» og «Ukjent» forklares hver for seg
- Retningen forklares med ordene i FR-704
- **Ville feilet hvis:** teksten sa noe koden ikke gjør, noe som ikke står i en kilde, eller noe som kan leses som et råd

**Avhenger av:** 8.0. Ferdig før 8.1, så testen viser om hjelpen blir brukt.
**Én økt:** ja.

*Lagt til 2026-10-05, Marians beslutning kl. 21:23:* i oversikten står et «?» ved overskriften Signalstyrke. I dag forklares 0–3 bare i fotnoten nederst.

*Lagt til 2026-10-11, Marians beslutning:* fotnotene under tabellene (funn 23 i gjennomgangen av 8.0b, `deferred-work.md`) tas i 8.0c, ikke før flettingen.

*Ferdig 2026-10-12:* flettet i `8d70762`, PR #29.

*Avgjort 2026-10-21 kl. 22:47 (gruppens svar):* hjelpen ved «?» åpnes i et fast felt på siden, som blir stående åpent og ikke dekker det den forklarer. Hvordan feltet ser ut på smal skjerm, er ikke avgjort. I dag åpnes hjelpen som et vindu med attributtet `popover` (`src/templates/_hjelp.html`, story 8.0b). Datert linje også ved «Hjelp bak «?»» i `designregler.md` §4.

*Avgjort 2026-10-24 kl. 11:31 (gruppens svar):* på bred skjerm står feltet fast i høyre kant, og siden gir plass, så feltet ikke dekker noe. På smal skjerm åpnes hjelpen rett under «?». En knapp i feltet flytter det til venstre eller høyre, og valget huskes mens man blar. Gruppen spurte kl. 11:21 om høyre side og kl. 11:28 om å kunne flytte feltet. Bygges i 8.0f.

*Avgjort 2026-10-24 kl. 11:34 (gruppen uten preferanse, rådets forslag):* det er ett felt, et nytt «?» bytter innholdet, og feltet står åpent til «Lukk» eller Esc. Svarene står i repoet bare i instruksjonen 26.10 kl. 17:51 i `docs/ai-prompts/2026-10-26.md`.

*Lagt til 2026-10-26 kl. 18:54:* 8.0f, hjelpen ved «?» i ett fast felt, er squash-flettet i `238ef18`, PR #102, låst til head-en `8621103` (spesifikasjonen `spec-8-0f-hjelpefeltet.md`): fra 1056 px står feltet fast i høyre kant og siden gir plass, smalere står det over en tom plass rett under «?», et nytt «?» bytter innholdet, «Lukk» og Esc lukker, og en knapp flytter feltet til venstre eller høyre. Uten JavaScript er hjelpen som før. U19 og U28 er løst.

### Story 8.0c: Tydelig merking, ord ved sjekkene og datoer på grafen

*Lagt til 2026-10-05, fra rådets gjennomgang av sidene og Marians beslutning kl. 21:23.*

Som **bruker**, vil jeg se med en gang hvilke aksjer som skiller seg ut, lese hva hver sjekk ga uten å tolke et fortegn, og se datoene langs grafen, så 8.1 tester skjermbildene og ikke feil vi kjenner fra før.

**Oppfyller:** designregler §3 for tabellen, FR-705, FR-706, FR-201 · **Begrenses av:** FR-101, FR-103, FR-704, NFR-05, NFR-06

**Kontroll — hva testen ser etter:**
- Signalstyrken i oversikten står som «N av 3», som i aksjedetaljen. 3 av 3 får gul ring (designregler §3). 2 av 3 merkes med mer enn lys bakgrunn, uten gult. «skiller seg ut» står fortsatt, og tabellen har fortsatt fem kolonner
- Ga-kolonnen viser tallet og et ord: positiv ved +1, negativ ved -1 og ingen utslag ved 0. Positiv og negativ bygges av konstantene i `signalberegning.py`, som retningen
- Kursgrafen har et merke ved første børsdag i hver måned, med norsk månedsnavn. Merket står på samme x som punktet for den dagen i kurslinja. Datoene i bildeteksten står fortsatt
- **Ville feilet hvis:** en rad med 2 av 3 bare skilte seg fra en med 1 av 3 ved lys bakgrunn, det sto opp eller ned ved en sjekk, eller et månedsmerke sto under feil dag fordi merkene ble spredd etter kalenderen, mens linja har lik avstand per børsdag

*Lagt til 2026-10-05, Marians beslutning kl. 22:24:* 05.10, den andre dagen med lagret vurdering, fikk ingen av aksjene 2 av 3 eller mer (4 fikk 0 og 11 fikk 1, dagsfila kl. 22:08), så ingen rad var merket, og siden sa ikke at ingen skilte seg ut. Det skjer 5 av 199 dager i målingene (FR-705).
- En dag der ingen aksje har styrke 2 eller mer, står det over tabellen: «Ingen aksjer skilte seg ut: ingen fikk 2 av 3 eller mer.»
- Tallet 2 hentes fra `Parametre` (terskelen i FR-705), ikke skrevet fast i malen, og en test krever det
- Setningen står ikke når minst én aksje har styrke 2 eller mer, og ikke når ingen rad har en vurdering
- **Ville feilet hvis:** setningen sto en dag der en aksje hadde 2 av 3, eller manglet en dag der alle hadde 0 eller 1

**Funnene bak** (rådets gjennomgang 05.10): signalstyrken 0–3 forklares bare i fotnoten. Radene som skiller seg ut, har bakgrunnen `#fafafa`, som er nesten hvit, og ellers bare den lille teksten «skiller seg ut». Ga-kolonnen viser bare +1, -1 og 0. Grafen har datoer bare i bildeteksten. Ordene ved sjekkene er FR-704 sine, positiv og negativ, ikke opp og ned (FR-103, endret 21.09).

**Avhenger av:** 8.0. Ferdig før 8.1, som 8.0b, så brukertesten ikke finner det vi alt vet. **Én økt:** ja.

*Lagt til 2026-10-11, Marians beslutning:*
- Overskriftene over tallkolonnene står over tallene, også i tabellene i aksjedetaljen
- Merket i demoen sier «Demoversjon» foran «Eksempeltall: …», og «Eksempeltall» står (FR-411, NFR-08)
- En linje nederst på alle sidene sier at appen er under arbeid, styrt av én innstilling, og `docs/innlevering.md` får et punkt om å bytte den ved innleveringen
- Radene i aksjedetaljen med sjekkene som slo ut, har også `#fafafa` og synes nesten ikke. De merkes så de synes, og hjelpeteksten «Målt mot» («lys bakgrunn») følger merkingen
- Planen avgjør «Oslo Børs ·» over tabellen i demoen (`deferred-work.md`, 10.10)
- Planen avgjør fotnotene under tabellene. De bruker ordene i FR-703, mens hjelpen sier det enklere. Forbeholdet om kjøp og salg står synlig (NFR-06), og raden for NFR-06 i denne fila, som siterer fotnoten, får en datert linje hvis den endres
- Planen avgjør om hjelpen i demoen skal si at målingen over 199 børsdager er gjort på ekte kurser (funn 21 i gjennomgangen av 8.0b)

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.1, 4.3 og 4.4, svar 2 og 4), godkjent av Marian kl. 12:46:*
- Hver tekst bak «?» har høyst 3 setninger. Unntak: «Grensene» og «Hvorfor retningen oftere er positiv», som forklarer en måling
- Tekstene som kan tas fra tavla, står ordrett, og de som må rettes, står med rettet ordlyd (punkt 4.2 og tekstene under svar 4 i endringsforslaget 13.10)
- Ordene følger ordlista i `designregler.md` §4, slik den står etter rettelsene i punkt 4.3. En test leter etter ordene ordlista har valgt bort («peker opp», «peker ned», «alle tre», «kroner») i malene og i hjelpetekstene
- Malene og hjelpen følger FR-701, FR-703 og FR-704 slik de ble rettet 13.10: fotnoten under oversikten slutter med «Signalstyrken sier hvor mange av de 3 sjekkene som slo ut, ikke om du bør kjøpe eller selge.», aksjesiden sier «Signalstyrken er hvor mange sjekker som slo ut:», og hjelpen for retning sier +1 og -1 (tabellen i punkt 4.4)
- Tall skrives med sifre («de 3 sjekkene»), og datoer som «22.09», med år bare når året er et annet. Formen bestemmes ett sted, med tester (regel 21)
- Tallene kommer fortsatt fra `Parametre`, og testene som krever det, står
- **Ville feilet hvis:** en tekst bak «?» hadde mer enn 3 setninger utenom unntakene, «peker opp» sto igjen i hjelpen for retning, eller en dato sto som 2026-10-12 på siden

*Lagt til 2026-10-13:* PR 1 flettet i `82271fb`, PR #35. PR 2 med datoene og månedsmerkene gjenstår.

*Lagt til 2026-10-13:* PR 2 flettet i `16e18d8`, PR #36. Begge PR-ene er flettet, og 8.0c er ferdig.

*Avgjort 2026-11-06 kl. 23:07 (gruppens svar):* på aksjesiden ett «?» per kort og del, så «Ga» og «Målt mot» forklares ved «Hvorfor signalet ble …», og hvert hjelpevindu har høyst 60 ord. Det endrer regelen fra 13.10 over, om at hver tekst bak «?» har høyst 3 setninger. Rådet anbefalte begge.

*Rettet 2026-11-07:* linja over sier feil om hvilken regel fra 13.10 svaret kl. 23:07 endrer. Svaret endrer regelen om at hvert «?» står ved det det forklarer (svar 6 i instruksjonen kl. 14:33 i `docs/ai-prompts/2026-10-13.md`, og punkt 6 i [`spec-8-0c-tydelig-merking-ord-ved-sjekkene-og-datoer-paa-grafen.md`](../implementation-artifacts/spec-8-0c-tydelig-merking-ord-ved-sjekkene-og-datoer-paa-grafen.md)): på aksjesiden står det nå ett «?» per kort og del. Grensen på 60 ord per hjelpevindu kommer i tillegg til regelen fra 13.10 over om høyst 3 setninger per tekst, som står.

### Story 8.0e: Oversikten fra designforslaget

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.6, nr. 1–4, svar 8, 11 og 12), godkjent av Marian kl. 12:46.*

Som **bruker**, vil jeg se i oversikten hvilke sjekker som slo ut og hvilke
aksjer som skilte seg ut, så jeg kan lese tabellen uten å åpne hver aksje.

**Oppfyller:** designforslaget, punkt 11 i samlelista · **Begrenses av:** FR-101,
FR-103, FR-703, FR-705, NFR-05, NFR-06

**Kontroll — hva testen ser etter:**
- Hver rad med vurdering viser T, B og I med +1, 0 eller -1, skrevet «T +1», i cellen for signalstyrke, under «N av 3». Tabellen har fortsatt fem kolonner (FR-101)
- Verdiene leses fra den lagrede vurderingen, aldri regnet på nytt (FR-101)
- En rad uten vurdering viser grunnen, som i dag, og ingen T, B eller I
- Radene med styrke på terskelen eller mer står under «Skilte seg ut», og de andre under «Øvrige aksjer». Terskelen kommer fra `Parametre` (FR-705). Er ingen over terskelen, står setningen fra 8.0c (05.10) i stedet for «Skilte seg ut»
- Over tabellen står «N av M aksjer skilte seg ut <ukedag>», der N og M telles fra radene, og ukedagen er børsdagen vurderingene gjelder, på norsk
- Under overskriften står innledningen fra tavla, med rettet ordlyd: «OSE Signal er et regelbasert signal for aksjer på Oslo Børs: 3 faste sjekker måler kurs og volum mot aksjens egen historikk. Hos disse 4 slo minst 2 av 3 ut. Det viser hvor du kan se nærmere, ikke hva du bør kjøpe eller selge.» Tallene telles fra radene og `Parametre`. Under står «3 av 3» og hvilke aksjer som fikk utslag på alle 3 sjekkene, med navnene fra radene
- «Slik leser du tabellen» står over tabellen med 3 korte punkter. Det første er «Signalstyrke 0–3» fra tavla, uten setningen om klikk til klikket finnes. De to andre er tavlas tekster om retning og selskapsnavnet
- **Ville feilet hvis:** tabellen fikk en sjette kolonne, en rad med 1 av 3 sto under «Skilte seg ut», M var skrevet fast som 15, ukedagen var dagen siden ble åpnet og ikke børsdagen, eller en rad uten vurdering viste T, B og I

Delen «Dine egne aksjer» kommer med 2.12 (svar 11).

**Avhenger av:** 8.0c. **Én økt:** avgjøres i planen.

*Lagt til 2026-10-13:* PR 1 flettet i `85fe8a4`, PR #37.

*Lagt til 2026-10-14:* PR 2 flettet i `cfc373e`, PR #38. Begge PR-ene er flettet, og 8.0e er ferdig.

*Lagt til 2026-10-14 (gruppen 14.10 kl. 21:04 og 21:06):* M i «N av M aksjer» er alle aksjene i lista, også de uten kurser, ikke bare radene. Det gjelder overskriften, linja under den og «… av M aksjer ble vurdert». Dette erstatter «N og M telles fra radene» over for M. Bygges i 8.0d, PR 2b (spesifikasjonen for 8.0d).

### Story 8.0d: Utseendet fra designforslaget

*Lagt til 2026-10-11, Marians beslutning kl. 12:13.*

Som **gruppe**, vil vi at sidene ser ut som designforslaget i designtavla, så
demoen sensor ser, har det utseendet vi har valgt.

**Oppfyller:** `designregler.md` §1, og reglene planen skriver inn i `designregler.md` ·
**Begrenses av:** FR-411, NFR-06, NFR-08

**Kontroll — hva testen ser etter:**
- Planen skriver reglene for utseendet inn i `designregler.md`, med dato og grunn, og gruppen godkjenner dem før noe bygges: farger, skrift, stripa øverst, kolonneraden, avstander og fokus. Tavla ligger i Claude og ikke i repoet, så rådet gir utdraget fra den
- Oversikten, aksjedetaljen og feilsiden følger reglene, også i demoen, og «Eksempeltall» synes like godt som før
- Skriften fra §1: filene ligger i appen med lisensen, ingen skrift eller skript hentes fra nettet, og tallcellene har tabelltall, med testene som sto i 8.2
- Tekst har kontrast på minst 4,5:1, og farger som skal skilles, skiller seg også i lyshet
- Ingen nye funksjoner og ingen knapp til en side som ikke finnes. Knapperaden kommer med 8.3
- **Ville feilet hvis:** en side hentet noe fra nettet, eller utseendet tok inn en funksjon som ikke er bygget

**Avhenger av:** 8.0b og 8.0c. **Én økt:** avgjøres i planen.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.3 og 4.6, svar 5, 12 og 18, og N3), godkjent av Marian kl. 12:46:*
- Lista over det planen skriver inn i `designregler.md`, får også rekkefølgen av delene på hver side og det grå feltet fra tavla
- 50-dagers snittet i kursgrafen er heltrukket, og hjelpeteksten om kursgrafen følger (i dag «den stiplede er snittet» i `src/hjelpetekster.py`). Stiplet linje er bare for hovedindeksen (`designregler.md` §4)
- Tilbakelenken på aksjesiden har tekst uten pil. Pilene er bare for retning (FR-103)
- Symbolene for de 13 bransjene (N3, `designregler.md` §4)
- 8.0d avhenger også av 8.0e, så utseendet legges på den nye oversikten
- **Ville feilet hvis:** snittet var stiplet, hjelpen sa noe annet enn grafen, eller en pil sto ved noe annet enn retningen

*Rettet 2026-12-08 (story 8.41, gruppens svar kl. 17:44, rådet anbefalte det):* tilbakelenken på aksjesiden har nå en vinkel, «‹», foran navnet på siden man kom fra, som forrige børsdag og forrige måned (`designregler.md` §4). Linja over om tekst uten pil gjelder ikke lenger for vinkelen. Pilene med skaft er fortsatt bare for retning, og testen fra 13.10 sier det nå slik.

*Lagt til 2026-10-14:* PR 1 flettet i `e862743`, PR #39. IBM Plex Sans har ikke `tnum`, men sifrene er like brede, så testen fra 8.2 krever like brede sifre i hver fil og `tnum` i Newsreader (`designregler.md` §1 og §5).

*Lagt til 2026-10-14:* PR 2 flettet i `179b415`, PR #40. Fargene ved en aksje er som i originalen (`designregler.md` §3, 14.10).

*Lagt til 2026-10-14:* PR 2b flettet i `8c9f8b7`, PR #41.

*Lagt til 2026-10-14 (gruppen kl. 19:59, «ja til begge»):* «2 av 3» får den hvite pillen med svart kant fra originalen (utdraget §6), med den lys oransje streken som før (`designregler.md` del 5). Sorteringen (8.15) kommer rett etter 8.0d.

*Lagt til 2026-10-15:* PR 3 flettet i `f7c5e64`, PR #42. Alle tre PR-ene er flettet, og 8.0d er ferdig.

### Story 8.1: Brukertest rett etter Epic 2

Som **gruppe**, vil vi se en person utenfor gruppen bruke løsningen tidlig, så
vi vet om FR-706 faktisk forklarer før vi bygger mer rundt den.

**Oppfyller:** suksessmålet «Brukerutfall», PRD §7 · **Begrenses av:** FR-706,
NFR-05, NFR-06

Suksessmålet, ordrett fra `prd.md`: «En person utenfor gruppen gjennomfører
hovedflyten og forklarer uoppfordret hvorfor en aksje skiller seg ut | Minst 1
person, under 5 minutter, uten hjelp | Før prosjektinnlevering».

**Kontroll — hva den ferdige storyen inneholder:**
- Én person utenfor gruppen, uten hjelp, med ekte data fra siste henting og begge skjermbildene
- Tiden måles fra det første skjermbildet vises til forklaringen er gitt. Terskelen er under 5 minutter
- Forklaringen personen gir, er notert **ordrett**, ikke referert
- Funnene er ført i `docs/` med dato, sammen med hva som endres og hva som ikke endres
- **Ville feilet hvis:** personen ble spurt «hvorfor skiller denne seg ut?». Da er forklaringen oppfordret, og testen måler om personen kan svare på et spørsmål, ikke om skjermen forklarer

**Spørsmål testen skal svare på** *(lagt til 2026-09-23)*: **Er oversikten for
tett med 15 rader?** 15 er valgt av kvoten, ikke av skjermen, og antall rader
per skjermbilde avgjøres ikke før testen har svart. Svaret observeres, det
spørres ikke om: stopper personen, scroller tilbake eller mister raden de leste,
noteres det, med tidspunkt.

**Tidspunkt:** rett etter Epic 2, ikke før innlevering. Suksessmålets frist
«Før prosjektinnlevering» står fortsatt som ytre grense.

*Lagt til 2026-10-01:* 2.9 og 2.9b er ferdige før testen. Testen får et spørsmål til, som observeres og ikke spørres om: legger personen merke til indeksen og søylene?

**Én økt:** ja.

*Avgjort 2026-10-23 kl. 12:29 (gruppens svar):* 10.4 tas rett etter 8.1, med samme person og samme aksje, først med KI av (8.1) og så på (10.4), som to tester med hvert sitt notat (avgjort 23.09). Brukertesten tas neste uke.

*Avgjort 2026-10-23 kl. 15:53 (gruppen uten preferanse, rådets forslag):* de to åpne punktene i `spec-8-1-brukertesten.md`. a) Har personen verken forklart noe eller åpnet en aksjeside i del A, er aksjen i del B den øverste i tabellen. b) Slår personen på KI-teksten selv i del A, teller forklaringen for 8.1 bare hvis den kom før det, del B hoppes over, og 10.4 tas med neste person.

*Avgjort 2026-11-07 kl. 22:51 (gruppens svar):* brukertesten, story 8.1 og 10.4, tas tirsdag 10.11 eller onsdag 11.11, eller begge dagene, med den ekte versjonen og dataene fra kvelden før. Opplegget står i `spec-8-1-brukertesten.md` og skjemaet i `docs/brukertest.md`. Svaret er ført etter instruksjonen kl. 10:36 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 11:51 (gruppens svar):* brukertesten, story 8.1 og 10.4, tas tirsdag 10.11, ikke onsdag, som svaret kl. 11:47 sa. Det endrer svaret 07.11 kl. 22:51, som ga tirsdag 10.11 eller onsdag 11.11, eller begge dagene. Svaret kl. 11:47 står ikke ellers i repoet. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-09 kl. 10:23 (gruppens svar):* webserveren migrerer basen når den startes, og skriver også ønskene (2.12) og innstillingene (8.10), så det åpne punktet om migreringen i `spec-8-1-brukertesten.md` og `docs/brukertest.md` er besvart (regel 22). Rådet anbefalte at `--les-boerslista` migrerer først tirsdag. Svaret er ført etter instruksjonen kl. 10:28 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-10 kl. 22:26 og 22:30 (gruppens svar):* brukertesten er tatt 10.11 med én testperson, med den ekte versjonen og dataene fra 09.11. Personen forklarte uoppfordret, med KI av, hvorfor en aksje skilte seg ut, men brukte over 5 minutter, så kravet om under 5 minutter ble ikke oppfylt. Notatene og funnene står i `docs/brukertest.md` og `docs/ux-logg.md`. Svarene er ført etter instruksjonen kl. 22:35 i `docs/ai-prompts/2026-11-10.md`.

*Lagt til 2026-11-16 (gruppens svar kl. 09:51, spørsmål 2 i `spec-9-14-kontrollrunden-etter-v1-1.md`):* 8.1 står som done. Kravet om under 5 minutter ble ikke nådd i brukertest 1 10.11. Spesifikasjonen for 8.1, som står `ready-for-dev`, og kvalitetssikringen rettes når brukertest 2 er ført.

### Story 8.2: UX-gjennomgang av de to skjermbildene med `[CU] bmad-ux`

Som **gruppe**, vil vi at de to skjermbildene er vurdert som design, så
inntrykket ikke bare hviler på at logikken er riktig.

**Oppfyller:** — *(oppfølging av beslutningen 22.09 om å hoppe over `bmad-ux`)* ·
**Begrenses av:** FR-101–103, FR-201–204, FR-706, NFR-05, NFR-06

**Kontroll — hva den ferdige storyen inneholder:**
- `[CU] bmad-ux` er kjørt som en **gjennomgang** av skjermbildene som finnes, ikke som design fra bunnen
- Funnene fra 8.1 er brukt som grunnlag
- Et dokument viser at designet ble vurdert, med konkrete forbedringer. Hver forbedring er knyttet til et skjermbilde og et krav
- Forbedringene som tas inn, blir egne små endringer med test
- **Ville feilet hvis:** gjennomgangen endte i nye skjermbilder eller ny funksjonalitet. Da er det design fra bunnen og en utvidelse av omfanget, ikke en gjennomgang

**Føring** *(lagt til 2026-09-23, fra v1.1-idéene i `prd.md` §8)*: gjennomgangen
skal si **hvordan et tredje skjermbilde ville passet inn** i navigasjonen, uten å
bygge det. Det er et svar på papir, ikke en endring.
*Rettet 2026-09-30:* Min liste blir det tredje skjermbildet (8.3) og er bygget
før gjennomgangen. Den sier fortsatt på papir hvordan Nyheter og Kalender ville
passet inn.

*Lagt til 2026-10-01:* skriftregelen i `designregler.md` §1 tas inn her, som en egen liten endring med tre tester: ingen mal viser til en skrift på nettet, tallcellene i tabellene har tabelltall, og skriftfilene har OpenType-funksjonen `tnum`.

*Lagt til 2026-10-11, Marians beslutning:* skriftregelen i `designregler.md` §1 flyttes til 8.0d, med de tre testene (kl. 12:13).

**Avhenger av:** 8.1. **Én økt:** ja.

*Avgjort 2026-10-24 kl. 11:49 (gruppens svar):* funn fra gruppens prøve av demoen 24.10 rettes i 8.2a, etter svarene kl. 11:21–11:49. Punkt e), sorteringen, står under story 8.15.
- a) Siden holder plassen (U36 og U35, kl. 11:21): periodeknappene og «Velg dag» på aksjesiden går til et anker ved kursgrafen, og KI-bryteren til KI-teksten.
- b) Hver aksje i lista har en rad (U23, kl. 11:34 og 11:35): en aksje uten kurser står nederst som Varde Systemer, med navnet som lenke, «–» i hver kolonne og «uten data», og fotnoten blir borte. Tallet i overskriften og linja under teller radene, så «7 av 15» stemmer og følger lista når aksjer legges til (2.12).
- c) Symbolene over søylene lenker til aksjesiden (U20, kl. 11:23), på oversikten og i børsometeret.
- d) Der signalet ikke kunne regnes, sier raden og ruta i børsometeret hvorfor, med samme tall som aksjesiden, for eksempel «for kort historikk: 32 av 50 dager» (kl. 11:29).
- f) «Bare» tas bort fra setningen om dem med 3 av 3 (kl. 11:49), så teksten ikke vurderer (NFR-06).

*Lagt til 2026-10-24 kl. 14:57:* 8.2a, seks funn fra prøven av demoen 24.10, er squash-flettet i `e4d1ba4`, PR #93, låst til head-en `775cd50` (spesifikasjonen `spec-8-2a-funn-fra-proeven-av-demoen.md`). Punkt e), én liste når man sorterer, er med, etter avgjørelsen under story 8.15.

*Avgjort 2026-11-03 kl. 22:01 (gruppens svar):* disse funnene fra `docs/ux-logg.md` tas i 8.2b. Bygges i natt, flettes etter bildene.
- a) Oversikten: U20–U22, U24–U26, U29 og U57.
- b) Aksjesiden, småting: U2, U6, U16, U31, U37, U39, U41, U44, U47 og U65.
- c) Aksjesiden som på designtavla: U33, U46, U62–U64 og U66–U68.
- d) Forsiden og Min liste som på tavla: U58, U59 og U69.

*Avgjort 2026-11-04 kl. 09:48 (gruppens svar):* på spørsmål 7 og 8 i `spec-8-2b-funnene-fra-ux-loggen.md`, og om tester som feiler.
- Summen under sjekkene på aksjesiden får styrken først, som tabellen (8.0e): «N av 3» og så T, B og I.
- Grafen ved 390 px blir egen story, 8.2c, ekstra.
- Feiler en test fordi endringene ikke er ferdige, rettes den, og hele settet kjøres på nytt før commit. Feiler noe annet, stopper alt.

*Avgjort 2026-11-04 kl. 09:58 (gruppens svar):* på spørsmål 1–6 i spesifikasjonen 8.2b.
- Spørsmål 1, 3, 4, 5 og 6 står som bygget: symbolet og tickeren over søylene (FR-105), U58 og U65 ikke bygget, bryteren i blekk og ikke i stripa.
- Søylene under hovedindeksen får lys og mørk farge, mørk fra 2 % opp eller ned som i børsometeret (grensen etter rådet). `designregler.md` §5 får en Rettet-linje.
- «?» ved «Ga» og «Målt mot» står i alle tre sjekkortene, som punkt 22 i 8.0d.

*Avgjort 2026-11-04 kl. 10:01 og 10:04 (gruppens svar):*
- I børsometeret er teksten i rutene og ved bransjenavnene 14 px, og «Mål mot børsen» og «Hva fargene betyr» 16 px.
  *Rettet 2026-11-05 (gruppens svar 04.11 kl. 22:23, svar 1):* store ruter får egne størrelser, symbolet 22 px, navnet 12,5 px og endringen 28 px. Små ruter beholder 14 px.
- Hver bransje får en tynn ramme.
- Styrken står i alle rutene som i tabellen, der ruta har plass: «3 av 3» og «2 av 3» i samme ring, «1 av 3» og «0 av 3» som tekst.
- «?» for periodene står først i raden, foran knappene, på alle sidene.

Tidligere avgjørelser som sier noe annet, har fått en datert linje: `designregler.md` §5 (søylene, 2.9b), punkt 22 i `spec-8-0d-utseendet-fra-designforslaget.md` («?» i det første kortet) og tekstnivåene i `spec-8-6b-som-tavla.md` (teksten på 13 px, merket bare for 2 av 3 og 3 av 3).

*Lagt til 2026-11-04 kl. 11:34:* 8.2b er squash-flettet i `6f62f564`, PR #109, låst til head-en `04a8cef` (spesifikasjonen `spec-8-2b-funnene-fra-ux-loggen.md`), med svarene kl. 09:48, 09:58, 10:01 og 10:04. Av de 29 funnene er 23 bygget, U33, U46, U57 og U67 delvis, og U58 og U65 står (svaret kl. 09:58). Hele settet på `8ea018f`, siste commit med kode: 3993 bestått, 24 hoppet over og 5 porttester for `start.ps1` som feilet (svaret 29.10 kl. 21:02). CI var grønn på head-en (41814535296) og på flettecommiten (41814827401). 13 mutanter ble fanget; Md1 først etter at testen fikk med «Alle». Gjennomgangene 04.11 kl. 01:16 og 11:15 ga ingen funn på høy, og alle på middels er rettet. Kontrollpunktet «Funnene fra 8.1 er brukt som grunnlag» er ikke oppfylt, fordi brukertesten i 8.1 ikke er gjort, så 8.2 står som `in-progress` i sprint-status.

*Avgjort 2026-11-04 kl. 19:21 (gruppens svar):*
- I børsometeret får styrken sin egen, lavere grense, så den står i alle ruter med plass til én linje til under symbolet og endringen. Merket for en annen dag og teksten står som før, på nivå 3.
- «?» foran periodeknappene står midt på høyden av knappene, på oversikten, i Min liste og i børsometeret.
- Aksjesiden får ingen egen «?» for periodene, fordi «?» ved «Kursutvikling» forklarer både grafen og periodene.

*Lagt til 2026-11-04 kl. 20:29:* rettingen etter svaret kl. 19:21 er squash-flettet i `e45d04a9`, PR #110, låst til head-en `9cdfe020`. Styrken har sin egen grense i børsometeret, `STYRKE = (81, 75)`, og «?» står midt på periodeknappene på oversikten, i Min liste og i børsometeret, også ved 390 px. Aksjesiden er ikke endret (svar 3). Hele settet på `fcb55a44`, siste commit med kode: 4003 bestått, 24 hoppet over og 5 porttester for `start.ps1` som feilet (svaret 29.10 kl. 21:02). CI var grønn på head-en (41896308524). Mutantene S1–S3 ble fanget. Gjennomgangen ga ingen funn på høy; VG1–VG4 er rettet, og ECH1, merket en annen dag på nivå 2, står etter svaret og er ført som spørsmål i spesifikasjonen 8.2b.

*Avgjort 2026-11-04 kl. 20:53 og 20:56 (gruppens svar):*
- En annen dag viser en rute med gul ramme styrken bare når merket «3 av 3 siste børsdag» også får plass (ECH1 i `spec-8-2b-funnene-fra-ux-loggen.md`).
- Ruter uten styrke viser «ikke vurdert» på linja der styrken ellers står, og hele grunnen der den får plass, som VRDS i demoen.
- Begge bygges 5.11.

*Avgjort 2026-11-04 kl. 22:23 (gruppens svar):* mot designforslaget. Størrelsene er gruppens; designtavla ligger i Claude, ikke i repoet (`designregler.md` §1), så de er ikke slått opp mot den. Bygges i en egen instruksjon.
- Store ruter i børsometeret får teksten som i originalen, med en egen grense: symbolet 22 px, selskapsnavnet under i 12,5 px, endringen i 28 px nederst og «3 av 3» øverst til høyre. Små ruter beholder 14 px.
- Under søylene på oversikten står lenken «Se perioden i Børsometer ›», som åpner børsometeret med samme periode.
- KI-delen på aksjesiden heter «<selskapet> kort fortalt» og har «?». «Laget av KI» står som før. I dag heter den «Med KI-ens ord» (`aksje.html`).
- Menyknappene øverst får ikonene fra originalen: rutenett, måler og stjerne.

*Avgjort 2026-11-05 kl. 09:34 (gruppens svar):* på spørsmål 1 og 2 i PR #111.
- Sier en rute i børsometeret «ikke vurdert» av en annen grunn enn at signalet ikke er lagret, står en kort fotnote under kartet om at grunnen står i tabellen og på aksjesiden (BH3 og ECH2 i `spec-8-2b-funnene-fra-ux-loggen.md`).
- «ikke vurdert» i en gul rute en annen dag står bare med merket, på nivå 3, som bygget (VG3 og ECH4).

*Lagt til 2026-11-05 kl. 10:49:* PR #111 er squash-flettet i `ab18d375`, låst til head-en `cac5e721`, med svarene 04.11 kl. 20:53 og 20:56 og 05.11 kl. 09:34 (spesifikasjonen `spec-8-2b-funnene-fra-ux-loggen.md`). En gul rute en annen dag viser styrken bare med merket, en rute uten styrke sier «ikke vurdert» der styrken ellers står, og børsometeret har en egen fotnote under kartet når en rute sier «ikke vurdert» av en annen grunn. Fotnoten står for øyet bare der en slik rute viser det. Hele settet på `2de6679f`, siste commit med kode: 4027 bestått, 24 hoppet over og 7 porttester for `start.ps1` som feilet (svaret 29.10 kl. 21:02). CI var grønn på head-en (42004977696). Mutantene N1–N5 ble fanget; N5 først etter `2de6679f`. Gjennomgangene 05.11 ga ingen funn på høy, og alle på middels er rettet eller avvist med grunnen. CI på flettecommiten står i Utført-linja i dagsfila 05.11.

*Avgjort 2026-11-05 kl. 14:29 (gruppens svar):* på spørsmålene i PR #112.
1. En stor gul rute en annen dag uten plass til merket viser merket og styrken i stedet for navnet.
2. Store ruter bare fra 1079 px: som bygget.
3. Lenken sier «Se dagen i Børsometer» ved én dag og «Se perioden i Børsometer» ved en periode.
4. Grensen for store ruter regnes for hver rute, så høye, smale ruter som HVDO og BRFE blir store når alt deres får plass.

*Lagt til 2026-11-05 kl. 17:44:* PR #112 er squash-flettet i `eb492502`, låst til head-en `f9ae2c05` (spesifikasjonen `spec-8-2b-som-designforslaget.md`), med svarene 04.11 kl. 22:23 og 05.11 kl. 14:29, og README-bildene etter svarene 05.11 kl. 12:14 og 12:20. Store ruter har grensen regnet for hver rute og står bare fra 1079 px, en stor gul rute en annen dag viser merket og styrken i stedet for navnet, og lenken sier «Se dagen» eller «Se perioden i Børsometer». Hele settet på `1be0676a`, siste commit med kode: 4072 bestått, 24 hoppet over og 2 porttester for `start.ps1` som feilet. CI var grønn på head-en (42066861195) og på flettecommiten (42067488900), med pytest, docker og dobbeltklikk på macOS og Windows.

*Ferdig 2026-11-14 (story 9.13, tillegg 3 til 2.17 kl. 21:15 i `docs/ai-prompts/2026-11-14.md`, etter gruppens svar 14.11 kl. 17:45 og 21:07):* 8.2 er done. Kontrollpunktet «Funnene fra 8.1 er brukt som grunnlag» er oppfylt: brukertesten i 8.1 ble tatt 10.11, og funnene står som U103–U112 i `docs/ux-logg.md` med storyen de tas i. 8.2a, 8.2b og 8.2c er flettet og done. Det som gjenstår, U33, U46, U57 og U67, som var delvis bygget, U58 og U65, som sto (linja 04.11 kl. 11:34 over), og svaret på papir om hvordan Nyheter og Kalender ville passet inn, står som et punkt i `issues.md` (spørsmål 2 i `spec-9-13-dokumentrunden-etter-v1-1.md`).

### Story 8.2c: Kursgrafen på smal skjerm

*Lagt til 2026-11-04 (gruppens svar kl. 09:48, spørsmål 8 i `spec-8-2b-funnene-fra-ux-loggen.md`):* «Ekstra, hvis tiden rekker», som 8.4–8.19 (svaret 19.10 kl. 15:43). Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt.

Som **bruker**, vil jeg kunne lese teksten i kursgrafen på mobilen, så grafen
ikke bare er en strek der.

**Oppfyller:** — *(oppfølging av gjennomgangen av 8.2b, ECH6)* · **Begrenses av:** FR-201, NFR-05

**Kontroll — hva den ferdige storyen inneholder:**
- Kursgrafen har egne mål på smal skjerm, så teksten i den ikke skaleres ned til om lag 5 px ved 390 px, som etter 8.2b
- 390 px uten vannrett rulling, som de andre sidene
- **Ville feilet hvis:** teksten i grafen var mindre ved 390 px enn i resten av siden

**Avhenger av:** 8.2b. **Én økt:** ja.

*Avgjort 2026-11-06 kl. 15:08 (gruppens svar):* 8.2c bygges nå på egen gren og flettes før kl. 21:20 hvis alt er grønt og ingen funn på middels eller over står åpne.

*Ferdig 2026-11-06 kl. 16:29:* PR #115 er squash-flettet i `b38617f9`, låst til head-en `25fa0b35` (spesifikasjonen `spec-8-2c-kursgrafen-paa-smal-skjerm.md`). Kursgrafen har egne mål på smal skjerm, 280 × 250, med de samme dataene, linjene og merkene, og navnene på linjene i en forklaring under datoene. Stilarket viser den når figuren er smalere enn 690 px. Teksten i grafen ved 390 px er 13,37 px, mot 11,5 px for den minste teksten ellers på siden (var 5,2). Navn på aksen som ville kommet borti hverandre, har bare streken. Brede vinduer er som før, og bildene i `docs/appen/` er byte for byte de samme. Hele settet før den siste commiten med tester (`b93bc5da`): 4257 bestått, 24 hoppet over og 2 porttester for `start.ps1` som feilet (svaret 29.10 kl. 21:02). CI var grønn på head-en (42243101765) og på flettecommiten (42243561704).

*Avgjort 2026-11-06 kl. 17:24 (gruppens svar):* begge valgene i spesifikasjonen for 8.2c godtas som bygget. I vinduer på om lag 451–767 px er den smale grafen 373 px bred og midtstilt, fordi den brede ville gitt tekst under 11,5 px. Ved 320 px er teksten i grafen 10,37 px, fordi kravet gjaldt 390 px.

### Story 8.3: Min liste: eget skjermbilde med stjerne og filter

*Lagt til 2026-09-30, Marians beslutning.*

Som **bruker**, vil jeg ha en egen side der jeg merker aksjene jeg følger med en
stjerne og ser bare dem.

**Oppfyller:** «Favorittmerking av aksjer» fra «Hvis vi rekker» i `prd.md` §2, og
knapperaden fra v1.1-raden «Navigasjon mellom flere skjermbilder», for
skjermbildene som finnes · **Begrenses av:** FR-101–103, `AD-3`, `AD-10`,
`AD-16`, `AD-21` med føringen 30.09

**Kontroll — hva testen ser etter:**
- Min liste har samme tabell som oversikten, med en stjerne på hver rad, og en knapp «Alle / Min liste» som viser alle eller bare de merkede, sortert etter FR-102
- Øverst på alle skjermbildene står en knapperad med Markedsoversikt og Min liste, og knappen for siden man står på, er fylt. Aksjedetaljen beholder veien tilbake (FR-101)
- Merkingen er et eget datasett med egen port og webserveren som eneste skriver (`AD-3`), i en egen tabell med ny migrering (`AD-16`). Webserveren skriver bare denne tabellen og henter aldri (`AD-10`)
- Merkingen overlever en omstart, gjelder maskinen (ingen innlogging) og koster ingen API-kall
- En tom liste sier hvordan man merker
- Lista tas som parameter og testes også med færre enn 15 aksjer (føringen 30.09 under `AD-21`)
- **Ville feilet hvis:** merkingen forsvant ved omstart, filteret endret rekkefølgen fra FR-102, eller lista fikk antall aksjer eller kjøpskurs. Da er det en personlig portefølje, som er utenfor v1

**Avhenger av:** 2.2. Bygges etter brukertesten i 8.1 og før UX-gjennomgangen i
8.2, så 8.2 vurderer alle tre skjermbildene.

*Avgjort 2026-10-19 kl. 10:29 (gruppens svar):* 8.3 bygges i dag og flettes etter kveldens henting og måling; stjernen står både i oversikten og i Min liste; demoen starter med fem merket, den ekte med en tom liste.

*Lagt til 2026-10-20 kl. 10:17:* PR #78 er squash-flettet i `e02240a`, etter gruppens svar 19.10 kl. 10:29 om å flette etter hentingen og målingen, låst til head-en `dca69d0`, der main var flettet inn (regel 7). Hele settet på `dca69d0`: 2761 bestått og 17 hoppet over. CI var grønn på head-en (39391917414). Grenen er slettet på GitHub. Basen ble kopiert til `data/db/ose-kopi-2026-10-20-foer-0007.db` før pullen, og migrasjonene på en kopi av kopien ga versjon 7 med like mange rader i kurs, vurdering, indeks og ki_logg (regel 22).

### Story 8.4: Se nærmere i aksjedetaljen

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-02, Marians beslutning.*

Som **bruker**, vil jeg se hva jeg kan sjekke selv når en aksje skiller seg ut, så
jeg forstår dagen uten at appen gir råd.

**Oppfyller:** FR-205 · **Begrenses av:** FR-104, FR-203, FR-408, NFR-06

Delen «Se nærmere» står rett under kursgrafen og har tre deler, som i FR-205:
«Børsen, bransjen eller selskapet?», med aksjens endring mot hovedindeksen og mot
snittet av de andre i samme bransje; «Står det noe i børsmeldingene?», med lenken
til NewsWeb; og «Er en slik dag vanlig for aksjen?», med målingene som er lagret i
vurderingen. Tekstene ligger i hjelpefila fra 8.0b.

**Kontroll — hva testen ser etter:**
- Hvert av de fem svarene i del 1, med grensene fra `Parametre`
- «Selskapet eller bransjen» når aksjen er alene i bransjen
- Del 3 bruker målingene i vurderingen og regner ikke kursene på nytt
- Ingen nye kall og ingen ny tabell
- **Ville feilet hvis:** et svar kunne leses som et råd eller en spådom, eller et tall ble gjettet

**Avhenger av:** 10.5 for lenken, FR-104 og FR-410 for hovedindeksen, og 2.5 for målingene.
**Én økt:** ja.

*Lagt til 2026-10-06, Marians beslutning kl. 20:42:* «Står det noe i børsmeldingene?» nevner NewsWeb uten lenke og viser til lenken til selskapets investorside (10.5). Euronexts vilkår forbyr lenker uten tillatelse (`docs/kilder-og-rettigheter.md`, «Lenker til Euronexts nettsteder (lest 2026-10-06)»).

*Lagt til 2026-10-13, endringsforslaget 13.10 (svar 5), godkjent av Marian kl. 12:46:* «Hva du kan sjekke selv» fra designforslaget hører hit, i delen «Se nærmere». Tekstene kontrolleres mot koden og PRD-en før de brukes, som i 8.0c.

### Story 8.5: Endring i kroner, og høy og lav i aksjedetaljen

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-07, Marians beslutning kl. 23:11.*

Som **bruker**, vil jeg se hvor mange kroner aksjen endret seg, og hvor høyt og
lavt den gikk, så jeg forstår dagen uten å regne selv.

**Oppfyller:** FR-101 og FR-203 (tilleggene 2026-10-07) · **Begrenses av:** FR-102, FR-201, FR-407, `AD-10`, NFR-08

**Kontroll — hva testen ser etter:**
- Markedsoversikten viser kronene på en mindre linje under prosenten, i samme celle. Det er fortsatt fem kolonner (FR-101), og sorteringen er fortsatt på prosent (FR-102)
- Aksjedetaljen viser kronene ved prosenten, og høy og lav for siste børsdag ved sluttkursen. Høy og lav tegnes ikke i grafen (FR-201)
- Kronene regnes av `adjusted_close` for de to siste børsdagene, som prosenten, så de to peker alltid samme vei. En utbyttedag merkes etter FR-407
- Høy og lav vises bare når begge finnes og lav ≤ sluttkurs ≤ høy, ellers «–» (NFR-08)
- Før høy og lav vises, sammenlignes noen dager for hånd med Oslo Børs' egen side, lest av en av oss (`malinger.md` §6, raden «Sluttkurs, høy og lav mot Oslo Børs»). Siden hentes aldri av programmet
- **Ville feilet hvis:** kronene ble regnet av `close` og pekte en annen vei enn prosenten på en utbyttedag, eller høy og lav ble vist når lav ≤ sluttkurs ≤ høy ikke holder

**Avhenger av:** 2.10 for høy og lav. **Én økt:** ja.

### Story 8.6: Børsometeret

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 1).*

Som **bruker**, vil jeg se hvilke sektorer som trakk opp og ned, så jeg ser om
dagen gjaldt hele børsen eller noen bransjer.

**Oppfyller:** FR-106 · **Begrenses av:** FR-101, FR-105, FR-412, `AD-10`,
`AD-21`, NFR-06, NFR-08

**Kontroll — hva testen ser etter:**
- Én verdi per sektor i lista som er aktiv, regnet som snittet av endringen i
  FR-101 for aksjene i sektoren
- En sektor med én aksje merkes «1 aksje»
- Antallet sektorer og aksjer telles fra lista og prøves med en kortere liste
  enn 15 (føringen 30.09 under AD-21)
- Gult bare ved 3 av 3 på siste børsdag (`designregler.md` §3)
- Ingen nye kall og ingen ny tabell
- **Ville feilet hvis:** en sektor med én aksje så ut som et snitt av flere, eller
  antallet sektorer var fast

**Avhenger av:** 2.9b for søylene den står ved, og 8.17 for periodene. **Én økt:** ja.

*Lagt til 2026-10-13, endringsforslaget 13.10 (N3, svar 24), godkjent av Marian kl. 12:46:*
- Børsometeret bruker de 13 bransjene i `designregler.md` §4, med symbolene fra 8.0d. Det brukeren ser, heter «bransje», og koden sier `sektor`
- **Ville feilet hvis:** siden sa «sektor», eller en bransje sto uten symbol

*Avgjort 2026-10-22 kl. 00:09 (gruppens svar):* rekkefølgen er 10.7 (egne nøkler), README-rettingen, 8.6 (børsometeret), så 2.12. Det endrer rekkefølgen 2026-10-21 kl. 22:51, der 2.12 kom rett etter README-rettingen. 8.6 er fortsatt «Ekstra, hvis tiden rekker» (svaret 19.10 kl. 15:43) og flettes bare ferdig og grønt (svaret 19.10 kl. 14:48). Flettes den før den nye promptversjonen, kan børsometeret komme med i grunnlaget fra den (avgjørelsene 2026-10-21 kl. 22:57 og 23:51). Story 8.6 sier at den avhenger av 8.17 for periodene; hvordan 8.6 bygges før 8.17, avgjøres i spesifikasjonen. Gruppen meldte kl. 00:07 at børsometeret mangler i appen (U70 i `docs/ux-logg.md`).

*Avgjort 2026-10-22 kl. 23:19 (gruppens svar):* børsometeret blir som tavla, én rute per aksje ordnet etter bransje, med farge for endringen, størrelse for volumet mot vanlig og ramme for signalet, og snittet per bransje i overskriften, som storyen krever. Først for siste børsdag og «Velg dag»; periodene kommer med 8.17.

*Avgjort 2026-10-23 kl. 09:24 (gruppens svar):* to svar på det åpne punktet og avviket i `spec-8-6-boersometeret.md`.
- a) Gult følger designreglene §3 også en dag uten vurdering: en aksje med 3 av 3 på siste børsdag har gul ramme på alle dagene, og mørk ramme for 2 av 3 står bare for siste børsdag. Det retter instruksjonen 23.10 kl. 00:09, der en dag uten vurdering ikke hadde ramme.
- b) Alle ruter lenker til aksjesiden. Aksjesiden for en aksje i lista uten kurser svarer 200 med en beskjed, ikke 404, slik FR-204 sier for en aksje uten gyldig signal.

Åpent punkt: siste avsnitt i FR-204 i `prd.md` forbeholder 404 for et symbol som ikke er i aksjeuniverset og for en aksje kilden ikke har en eneste kursrad for. Svar b endrer det siste for en aksje i lista. `prd.md` er ikke rettet.

*Lukket 2026-10-23 (gruppens svar kl. 11:44, a):* det åpne punktet om FR-204 er lukket med en Rettet-linje under siste avsnitt i FR-204 i `prd.md`.

*Lagt til 2026-10-23 kl. 10:51:* børsometeret er squash-flettet i `7f1c1f0`, PR #89, låst til head-en `4f5290a` (spesifikasjonen `spec-8-6-boersometeret.md`), med svarene kl. 09:24: gult alle dagene for 3 av 3 på siste børsdag, og aksjesiden for en aksje uten kurser svarer 200 med en beskjed. Hele settet på `b4f3a81`: 3208 bestått og 17 hoppet over. CI var grønn på head-en (39927276079). Mutantene M1–M3, N1 og N2 ble fanget. Periodene i børsometeret kommer med 8.17.

*Avgjort 2026-10-23 kl. 11:44 (gruppens svar, a):* en Rettet-linje under siste avsnitt i FR-204 i `prd.md`. 404 gjelder bare et symbol utenfor lista, og en base uten en eneste kurs før første henting, når ingen side lenker dit. En aksje i lista uten kurser svarer 200 med en beskjed (svaret kl. 09:24, b). Det åpne punktet om FR-204 over er dermed lukket.

*Avgjort 2026-10-24 kl. 11:54 (gruppens svar):* børsometeret gjøres likt tavla i 8.6b, søylene tas ut av børsometeret og står bare på oversikten, og hovedindeksen står som et tall i linja «Mål mot børsen».

*Avgjort 2026-10-25 kl. 21:41 (gruppens svar):* 8.6b bygges i natt og stopper før flettingen med bilder, og gruppen avgjør flettingen mandag før kl. 21:20. Periodene er 8.17b.

*Avgjort 2026-10-26 kl. 08:43 (gruppens svar):* valgene i spesifikasjonen 8.6b. a) Rammene måles mot det de grenser mot, den hvite linja innenfor og det hvite rundt ruta, og der har begge minst 3:1. b) Vekten holdes mellom 0,5 og 3 ganger vanlig volum, og hjelpen sier det. c) Ved 390 px er ingen rute under 44 × 44 px, og ved 320 px ingen under 24 × 24 px (WCAG 2.2, 2.5.8).

*Avgjort 2026-10-26 kl. 13:00 (gruppens svar):* a) I HTML-en står bransjene og rutene i den rekkefølgen kartet legger dem, den største først, så Tab følger kartet; tabellen under beholder rekkefølgen fra designreglene (BH2). b) Overskriften i feltet er som på tavla: navnet og «snitt» med tallet, eller «1 aksje» ved én aksje; antallet står i tabellen. Er feltet for smalt, skjules snittet for øyet før navnet kuttes med «…». c) For vinduer fra 360 px regnes teksten i rutene ved 328 px; under 360 px ved 288 px som nå. d) Når alt er grønt, flettes PR #99 med bilder tatt først, og gruppen ser dem etterpå.

*Avgjort 2026-10-26 kl. 13:07 (gruppens svar):* e) For vinduer fra 1080 px regnes teksten ved 1008 px, full bredde; mellom 761 og 1080 px ved 712 px som nå.

*Avgjort 2026-10-26 kl. 15:21 (gruppens svar):* f) Tabellen under kartet er lukket som standard, bak «Se tallene som tabell»; skjermleseren finner den, og svarene om tabellen kl. 08:43 og 13:00 står.

*Rettet 2026-11-10 (story 8.23, tillegg 3, gruppens svar kl. 15:54):* tabellen under kartet står åpen fra start, og knappen «Se tallene som tabell» lukker den. Rådet anbefalte det. Svaret f) over gjelder ikke lenger.

*Lagt til 2026-10-26 kl. 16:33:* 8.6b, børsometeret som tavla, er squash-flettet i `7f6d9e4`, PR #99, låst til head-en `dea0eae` (spesifikasjonen `spec-8-6b-som-tavla.md`), med svarene kl. 13:00, 13:07 og 15:21: Tab følger rekkefølgen kartet legges i, overskriften er navnet og «snitt» eller «1 aksje» og navnet forsvinner aldri helt, tekstnivået regnes ved 1008 og 328 px når kartet er så bredt, og tabellen står bak «Se tallene som tabell». BH7, ECH4 og BH10 er rettet. Hele settet på `dea0eae`: 3764 bestått og 24 hoppet over. CI var grønn på head-en (40347552446, macOS-jobben kjørt på nytt fordi den ikke fikk en runner). Begge mutantene ble fanget. Bildene er tatt, og gruppen ser dem etterpå (svaret kl. 13:00, d).

### Story 8.7: Sjekk 2 og 3 i kursgrafen

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 2).*

Som **bruker**, vil jeg se volumet og bevegelsen i grafen, så jeg ser hvorfor
sjekk 2 og 3 slo ut, slik MA50-linjen viser sjekk 1.

**Oppfyller:** FR-202 (tillegget) · **Begrenses av:** FR-201, FR-706, `AD-1`,
`AD-13`, NFR-08

**Kontroll — hva testen ser etter:**
- Volumsøylene står under kursgrafen, i samme SVG (`graf.py`)
- Streken for medianen og streken for grensen regnes med samme funksjon og
  samme vindu som sjekk 3. En test bytter vinduet i `Parametre` og ser at
  streken følger med
- Båndet for sjekk 2 bruker standardavviket fra sjekk 2, på `adjusted_close`
  (FR-201)
- Den siste dagen i grafen gir samme utslag som sjekkene i aksjedetaljen
- Mangler volumet eller medianen er 0, tegnes ikke streken, og grafen sier det
  (NFR-08)
- **Ville feilet hvis:** streken var en median over et annet vindu enn sjekk 3.
  Da forklarer grafen en annen regel enn den som ble brukt

**Avhenger av:** ingen åpne. **Én økt:** ja.

*Avgjort 2026-11-09 kl. 10:30 og 10:43 (gruppens svar):* bygget i ekstravinduet 09.11 (PR #135, med spesifikasjonen `spec-8-7-sjekk-2-og-3-i-grafen.md` på grenen), og flettes onsdag 11.11 etter brukertesten. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-10 kl. 11:52 (gruppens svar):* alle sju forslagene i spesifikasjonen er godtatt. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 15:24 i `docs/ai-prompts/2026-11-10.md`.

*Ferdig 2026-11-10:* flettet i `2d0cfc8b`, PR #135.

### Story 8.8: Signaldager i kursgrafen

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 3).*

Som **bruker**, vil jeg se hvilke dager aksjen skilte seg ut, så jeg ser hvordan
signalet har oppført seg over tid.

**Oppfyller:** FR-206 · **Begrenses av:** FR-408, FR-409, `AD-7`, `AD-20`, NFR-06

**Kontroll — hva testen ser etter:**
- Markeringene leses med lesemetoden for en periode fra 2.7
- Grafen sier hvilken dato markeringene starter, og før den datoen er det ingen
  markeringer
- En dag med grunn, en dag uten rad og en dag som ikke er børsdag ser ulike ut,
  eller markeres ikke, og ser aldri ut som styrke 0
- **Ville feilet hvis:** markeringene ble regnet av kursene. Da viser grafen
  dagens parametre, ikke hva løsningen sa

**Avhenger av:** 2.7. **Én økt:** ja.

*Avgjort 2026-11-08 kl. 22:53 (gruppens svar):* forslagene i spesifikasjonen for 8.8, 8.10 og 8.10b er godtatt. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

### Story 8.9: «Vis meg rundt»

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 4).*

Som **bruker som er ny**, vil jeg bli vist rundt på siden, så jeg vet hva hver
del er før jeg leser tallene.

**Oppfyller:** FR-109 · **Begrenses av:** FR-701, FR-703, FR-704, NFR-05, NFR-06

**Kontroll — hva testen ser etter:**
- En knapp «Vis meg rundt» på hver side som finnes
- Teksten ligger i samme tekstfil som hjelpen fra 8.0b
- En test sjekker at hvert steg peker på noe som finnes på siden
- Tall i teksten kommer fra `Parametre`, og en test krever det
- Ingen KI og ingen nettkall
- **Ville feilet hvis:** et steg pekte på noe siden ikke har, for eksempel
  børsometeret før 8.6 er bygget

**Avhenger av:** 8.0b, og bygges etter sidene den viser. **Én økt:** ja.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.1), godkjent av Marian kl. 12:46:*
- «Vis meg rundt» har høyst 7 steg, og stegene om retning, signalstyrke og sjekkene bruker tekstene fra tavla i punkt 4.2

*Avgjort 2026-11-09 kl. 10:30 og 10:43 (gruppens svar):* bygget i ekstravinduet 09.11 (PR #136, med spesifikasjonen `spec-8-9-vis-meg-rundt.md` på grenen), og flettes onsdag 11.11 etter brukertesten, så den ikke påvirker det testen måler. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-10 kl. 11:52 (gruppens svar):* alle åtte forslagene i spesifikasjonen er godtatt, også spørsmål 8 (tavla mot 8.20a). BH1 og BH4 lukkes som avgjort av gruppen, med graden urørt (regel 25). Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 15:24 i `docs/ai-prompts/2026-11-10.md`.

*Rettet 2026-11-11 (gruppens svar 10.11 kl. 22:59):* svaret kl. 11:52 godtok spørsmål 1, at det ikke er noen omvisning som flytter seg fra del til del. Det gjelder ikke lenger: «Vis meg rundt» får også knappen «Spill av omvisningen», som går side for side gjennom appen, i story 8.25 (`spec-8-25-spill-av-omvisningen.md`). Den nummererte lista fra 8.9 står. Rådet anbefalte onsdag, men gruppen valgte i natt. Svaret er ført etter instruksjonen kl. 23:02 10.11, som lagres i `docs/ai-prompts/2026-11-10.md` etter gruppens ja.

*Rettet 2026-11-11 (gruppens svar 11.11 kl. 16:58, story 8.26):* svaret 10.11 kl. 11:52 og føringen etter svaret kl. 22:59 over sier at den nummererte lista fra 8.9 står. Det gjelder ikke lenger: «Vis meg rundt» starter den samme boksen som omvisningen, bare med stegene for siden man står på, og lista er tatt bort, fordi testpersonen 10.11 gikk seg vill når siden hoppet. Etter svaret kl. 17:06 står «Vis meg rundt» og «Spill av omvisningen» i raden øverst etter «Innstillinger» (`spec-8-26-vis-meg-rundt-spiller-av-siden.md`). Svaret føres etter instruksjonen kl. 18:01 11.11, som lagres i `docs/ai-prompts/2026-11-11.md` etter gruppens ja.

*Ferdig 2026-11-10:* flettet i `eb3ba928`, PR #136.

### Story 8.10: Innstillinger øverst

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 5).*

Som **bruker**, vil jeg slå hjelpen og KI-teksten av og på ett sted, så valget
gjelder alle sidene og huskes.

**Oppfyller:** FR-110 · **Begrenses av:** FR-601, `AD-3`, `AD-10`, `AD-16`

**Kontroll — hva testen ser etter:**
- Valgene ligger i en egen tabell, med ny migrasjon (`AD-16`). Webserveren er
  eneste skriver av tabellen, som for Min liste (føringen 30.09 under `AD-3`)
- Valgene overlever en omstart og gjelder maskinen. Ingen innlogging
- Bryteren ved KI-teksten og valget i Innstillinger viser alltid det samme
- Ingen API-kall
- **Ville feilet hvis:** bryteren ved KI-teksten og Innstillinger kunne vise hver
  sin verdi

**Avhenger av:** 8.3 for knapperaden, 8.0b for hjelpen og 10.3 for KI-teksten.
**Én økt:** ja.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.1, svar 3), godkjent av Marian kl. 12:46:* 8.10 deles. 8.10 har «Vis hjelp» og avhenger av 8.3 for knapperaden og 8.0b for hjelpen. «Vis KI-tekst» kommer i 8.10b. Kontrollpunktet «Bryteren ved KI-teksten og valget i Innstillinger viser alltid det samme», «Ville feilet hvis» over og 10.3 i «Avhenger av» gjelder 8.10b.

*Avgjort 2026-11-08 kl. 12:39 (gruppens svar):* egne aksjer bygges som i designforslaget, og Innstillinger har bare hjelpen og KI-teksten. Rådet anbefalte det. Rådets utdrag fra designtavla står i `designutdrag-2026-11-08.md`. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 22:53 (gruppens svar):* forslagene i spesifikasjonen for 8.8, 8.10 og 8.10b er godtatt. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:23 (gruppens svar):* 8.10 squash-flettes samlet med 2.12 og 8.10b fra PR #126 kl. 23:50, og PR #125 lukkes som tatt med. Rådet anbefalte det. Webserveren migrerer basen når den startes, og skriver også innstillingene (regel 22). Rådet anbefalte at `--les-boerslista` migrerer først tirsdag. Svaret er ført etter instruksjonen kl. 10:28 i `docs/ai-prompts/2026-11-09.md`.

### Story 8.10b: «Vis KI-tekst» i Innstillinger

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.1), godkjent av Marian kl. 12:46.*

Som **bruker**, vil jeg slå KI-teksten av og på i Innstillinger, så valget
gjelder alle sidene og huskes.

**Oppfyller:** FR-110 (KI-delen) · **Begrenses av:** FR-601, `AD-3`, `AD-10`, `AD-16`

**Kontroll — hva testen ser etter:**
- «Vis KI-tekst» står i Innstillinger, i samme tabell som «Vis hjelp» fra 8.10
- Bryteren ved KI-teksten og valget i Innstillinger viser alltid det samme
- Ingen API-kall
- **Ville feilet hvis:** bryteren ved KI-teksten og Innstillinger kunne vise hver
  sin verdi

**Avhenger av:** 8.10 og 10.3. **Én økt:** ja.

*Avgjort 2026-11-08 kl. 12:39 (gruppens svar):* egne aksjer bygges som i designforslaget, og Innstillinger har bare hjelpen og KI-teksten. Rådet anbefalte det. Rådets utdrag fra designtavla står i `designutdrag-2026-11-08.md`. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 22:53 (gruppens svar):* forslagene i spesifikasjonen for 8.8, 8.10 og 8.10b er godtatt. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:23 (gruppens svar):* 8.10b squash-flettes kl. 23:50 fra PR #126, samlet med 2.12 og 8.10. Rådet anbefalte det. Webserveren skriver innstillingene til basen (regel 22). Svaret er ført etter instruksjonen kl. 10:28 i `docs/ai-prompts/2026-11-09.md`.

### Story 8.11: Ferdige lister og filter på signalet

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 7).*

Som **bruker**, vil jeg starte fra en ferdig liste og se bare aksjene med 3 av 3,
så jeg slipper å sette lista sammen selv.

**Oppfyller:** FR-108, FR-412 (tillegget) · **Begrenses av:** FR-102, FR-703,
NFR-01, NFR-06

**Kontroll — hva testen ser etter:**
- De ferdige listene står ett sted i koden og har aldri mer enn 18 aksjer
- Filteret viser bare aksjer med 3 av 3 i den retningen som er valgt, og
  rekkefølgen er fortsatt FR-102
- Filteret virker bare innenfor lista som er aktiv. Ingen kall
- En liste vi ikke har målt, står ikke som ferdig liste
- **Ville feilet hvis:** filteret kunne leses som et råd, eller en ferdig liste
  hadde 19 aksjer

**Avhenger av:** 2.12, og 2.13 for listene som må måles. **Én økt:** ja.

*Avgjort 2026-11-08 kl. 12:46 (gruppens svar):* story 8.11 bygges i dag, etter de seks andre. Rådet foreslo mandag til onsdag. Svaret er ført etter instruksjonen kl. 13:00 i `docs/ai-prompts/2026-11-08.md`.

*Avgjort 2026-11-08 kl. 22:01 (gruppens svar):* bransjen Claude Code foreslo for hver av de 88 aksjene i 8.11 (spørsmål 1 i `spec-8-11-ferdige-lister.md`) er godtatt. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-08 kl. 22:03 (gruppens svar):* gruppen tok rådets råd for sju av dem: VOIM blir Energi, NOSN, NTG og MVW blir Industri, PLCAN blir Shipping, NORTH blir Finans, og SCOIN tas ut, fordi selskapet er under avvikling. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-08 kl. 22:06 (gruppens svar):* forslagene i spørsmål 2, 4, 5 og 6 i spesifikasjonen 8.11 er godtatt, og story 8.11b tar de 15 inn i bransjelistene. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 00:01 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:23 (gruppens svar):* forslagene i spørsmål 1–10 i spesifikasjonen 8.11b (`spec-8-11b-de-15-i-bransjelistene.md`) er godtatt. Spørsmål 9, å bruke medianen av kursene også i merket «Utenfor målingen», blir et punkt i `issues.md` til senere. Svaret er ført etter instruksjonen kl. 10:28 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-09 kl. 10:55 (gruppens svar):* 8.11 (PR #128) og 8.11b (PR #129) flettes «alt så tidlig som mulig», etter flettingen av #126 kl. 23:50, og 8.11 før 8.11b. Svaret er ført etter nattflettingen (kl. 12:00) i `docs/ai-prompts/2026-11-09.md`.

*Rettet 2026-11-11 (gruppens ønske 11.11 kl. 17:48, story 8.26):* filteret på signalet fra denne storyen er tatt bort, fordi det ikke viste noe tabellen ikke alt viser under «Skilte seg ut». De ferdige listene står. Svaret føres etter instruksjonen kl. 18:01 11.11 og tillegg 4, som lagres i `docs/ai-prompts/2026-11-11.md` etter gruppens ja.

### Story 8.11c: «Utenfor målingen» med medianen av kursene

*Lagt til 2026-11-10 (gruppens svar 09.11 kl. 17:37):* spørsmål 9 i 8.11b, bygget i ekstravinduet 09.11 (PR #131, `spec-8-11c-utenfor-maalingen.md`). «Ekstra, hvis tiden rekker», som 8.11.

Som **bruker**, vil jeg at merket «Utenfor målingen» og de ferdige listene sier det samme om en aksje, så tallet ikke er ett sted i tabellen og et annet i lista.

**Oppfyller:** FR-412 (tillegget), ECH2 i 8.11b · **Begrenses av:** FR-703, NFR-06, regel 21

**Kontroll — hva testen ser etter:**
- Merket, aksjesiden, børsometeret og «Følg en aksje» bruker medianen av kursene for aksjene de ferdige listene regner av kursene, og målingen fra 2.13 for de andre
- Teksten sier «regnet av kursene til» for en median av kursene og «målt» for en måling
- Ingen API-kall og ingen migrasjon
- **Ville feilet hvis:** merket og den ferdige lista fikk hver sin median for samme aksje

**Avhenger av:** 8.11b. **Én økt:** ja.

*Avgjort 2026-11-09 kl. 17:37 (gruppens svar):* alle sju forslagene i spesifikasjonen er godtatt, og BH3 lukkes med spørsmål 5. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 21:41 i `docs/ai-prompts/2026-11-09.md`.

### Story 8.12: Endret signalstyrke siden forrige børsdag

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 8, skrevet om etter Marians beslutning 02.10 kl. 23:30).*

Som **bruker**, vil jeg se når signalstyrken har endret seg siden forrige
børsdag, så jeg ser med en gang hva som er nytt.

**Oppfyller:** FR-107 · **Begrenses av:** FR-103, FR-408, FR-409, `AD-7`, `AD-20`

**Kontroll — hva testen ser etter:**
- Merket står under signalstyrken i oversikten og i Min liste, for eksempel
  «var 1 mandag», og bare når styrken er en annen enn forrige lagrede børsdag
- Ukedagen er forrige børsdag, regnet i Europe/Oslo (`AD-20`)
- Merket regnes av to lagrede vurderinger, dagens og forrige børsdags, og vises
  fra 05.10
- En forrige dag med grunn, uten rad eller som ikke var børsdag, gir ikke noe
  merke
- Merket har ingen pil, og skjules når «Sammenlign med» er på
- **Ville feilet hvis:** forrige dags styrke ble regnet av kursene, eller merket
  hadde en pil som kunne leses som retning

**Avhenger av:** 2.7 for lesingen av en periode, og 8.3 for Min liste. **Én økt:** ja.

*Lagt til 2026-10-08 kl. 21:48:* avhenger også av 8.17, fordi merket ikke kan
prøves skjult før «Sammenlign med» finnes.

### Story 8.13: Lær noe nytt

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 9).*

Som **bruker**, vil jeg lære ett nytt begrep om dagen, så jeg forstår mer av det
appen viser.

**Oppfyller:** FR-109 · **Begrenses av:** NFR-05, NFR-06

**Kontroll — hva testen ser etter:**
- Tipsene står i en fast liste i repoet, og hvert tips er merket med hvem som
  kontrollerte det og når
- Dagens tips velges ut fra datoen, eller ut fra dagens tall når et tips passer.
  Valget er en regel i koden og testes med faste datoer
- Tall i teksten kommer fra `Parametre`
- Ingen KI og ingen nettkall når siden vises
- **Ville feilet hvis:** et tips kom på skjermen uten at noen av oss hadde
  kontrollert det, eller kunne leses som et råd

**Avhenger av:** 8.0b. **Én økt:** ja.

### Story 8.14: Justeringsdager i kursgrafen

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 11).*

Som **bruker**, vil jeg se dagene kursen ble justert det siste året, så jeg ser
hvor ofte det skjer og når det sist skjedde.

**Oppfyller:** FR-407 (tillegget) · **Begrenses av:** FR-201, `AD-5`, `AD-19`,
NFR-06, NFR-08

**Kontroll — hva testen ser etter:**
- Dagene er de samme som 2.6 finner, regnet av kursserien alene
- Antallet og den siste datoen står i aksjedetaljen
- Ordet «utbytte» står ikke ved dagene. En test krever det
- Teksten sier ikke noe om neste justering
- **Ville feilet hvis:** grensesnittet kalte en justering for utbytte, eller
  dagene ble lest fra en annen kilde enn kursserien

**Avhenger av:** 2.6. **Én økt:** ja.

*Avgjort 2026-11-09 kl. 10:30 og 10:43 (gruppens svar):* bygget i ekstravinduet 09.11 sammen med 2.6 (PR #134, med spesifikasjonen `spec-2-6-justeringsdager.md` på grenen), og flettes onsdag 11.11 etter brukertesten. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 11:00 i `docs/ai-prompts/2026-11-09.md`.

*Avgjort 2026-11-10 kl. 11:52 (gruppens svar):* alle sju forslagene i spesifikasjonen for 2.6 og 8.14 er godtatt, så sidene sier «justeringsdag». Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 15:24 i `docs/ai-prompts/2026-11-10.md`.

*Ferdig 2026-11-10:* flettet i `a2427bee`, PR #134.

### Story 8.15: Sortering ved klikk i kolonneraden

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 14).*

Som **bruker**, vil jeg sortere tabellen på kursen, endringen eller signalet, så
jeg finner det jeg leter etter.

**Oppfyller:** FR-102 (tillegget) · **Begrenses av:** FR-101, FR-103, NFR-05

**Kontroll — hva testen ser etter:**
- Uten klikk er rekkefølgen FR-102
- Ett klikk sorterer stigende eller fallende på kolonnen, og et nytt klikk snur
- Endring sorteres på prosent, ikke på kroner (FR-101, tillegget 07.10)
- Rader uten verdi står sist i begge retninger
- Kolonneraden sier hvilken kolonne og retning som gjelder, også til
  skjermleseren
- **Ville feilet hvis:** en rad uten signal kom først når rekkefølgen ble snudd

**Avhenger av:** ingen åpne. Gjelder også Min liste når 8.3 er bygget.
**Én økt:** ja.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.6, nr. 2), godkjent av Marian kl. 12:46:*
- Når tabellen er delt i «Skilte seg ut» og «Øvrige aksjer» (8.0e), gjelder sorteringen innenfor hver del
- **Ville feilet hvis:** en rad fra «Øvrige aksjer» havnet under «Skilte seg ut» etter et klikk

*Lagt til 2026-10-15:* flettet i `a13d273`, PR #43.

*Avgjort 2026-10-18 kl. 22:06 (gruppens svar):* Selskap kan sorteres A til Å, og kolonnen tabellen er sortert på, får et lysere felt og en oransje strek under, som på designtavla, i en liten PR etter 8.16 i kveld (spesifikasjonen 8.15b). Grunnen: tavla har sorteringsmerket på Selskap, og i appen skiller bare fargen på vinkelen den sorterte kolonnen fra de andre.

*Lagt til 2026-10-19 kl. 00:22:* Selskap kan sorteres, og den sorterte kolonnen har et lysere felt og en oransje strek under, flettet i `b6449ac`, PR #73 (spesifikasjonen `spec-8-15b-selskap-og-den-sorterte-kolonnen.md`).

*Avgjort 2026-10-24 kl. 11:39 (gruppens svar, 8.2a punkt e):* erstatter linja fra 13.10 om sorteringen innenfor hver del. Velges en kolonne, sorteres hele lista, uten delene «Skilte seg ut» og «Øvrige aksjer». Rader uten tall i kolonnen står sist, og de som skilte seg ut, beholder den gule kanten. Standardrekkefølgen etter signalstyrke har delene som nå. Teksten om sorteringen og designreglene §5 følger med. Gjelder oversikten og Min liste.
- **Ville feilet hvis:** en sortert tabell fortsatt var delt i to, eller en rad som skilte seg ut, mistet kanten etter et klikk

*Rettet 2026-10-24:* kanten for dem som skilte seg ut er oransje, ikke gul, som linja kl. 11:39 sier: sterk oransje (`--oransje`, #F2B53A) ved 3 av 3 og lys oransje (`--lys-oransje`, #F8DE9C) ved 2 av 3. Den grå ringen står: ringen i logoen har samme farge som kanten ved 3 av 3, og gult (`--gul-symbol`) betyr 3 av 3.

*Lagt til 2026-12-08 (story 8.41, gruppens svar kl. 17:44 på spørsmål 2, rådet anbefalte det):* svar 3 (15.10, `spec-8-15-sortering-ved-klikk-i-kolonneraden.md`), at lenken «Markedsoversikt» går til standardrekkefølgen, gjelder fortsatt når man åpner en aksje direkte, og for knappen «Markedsoversikt» i stripa, som alltid går til `/`. Kom man til aksjesiden fra Markedsoversikt, Børsometer eller Min liste, følger perioden og sorteringen med tilbake. Den samme linja står under 8.41.

### Story 8.16: Regelen for startdagen, og periodene i kursgrafen

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 15).*

Som **bruker**, vil jeg velge hvor langt tilbake kursgrafen går, med samme
knapper som ellers i appen.

**Oppfyller:** FR-201 (tillegget) · **Begrenses av:** FR-202, NFR-08, `AD-20`

**Kontroll — hva testen ser etter:**
- Én funksjon gir startdagen for hver periode, og regelen står skrevet i
  `designregler.md` §2 før koden
- Testene har faste datoer rundt helger, helligdager og nyttår
- Knappene står i rekkefølgen i `designregler.md` §2, og grafen åpner med 6 mnd
- 1 år viser bare det kursserien har, og grafen sier det når serien er kortere
- MA50-linjen finnes fra første punkt for 6 mnd og kortere (FR-406)
- **Ville feilet hvis:** to perioder regnet startdagen med hver sin regel

**Avhenger av:** ingen åpne. **Én økt:** ja.

*Avgjort 2026-10-18 kl. 21:46, 21:49 og 21:50 (gruppens svar):* 8.16 bygges i kveld etter PR #70 og 10.2d, og 8.17 flyttes ikke. Grafen får alle åtte knappene i `designregler.md` §2, som PRD-en sier (FR-201). «I går» (siste børsdag) og «Velg dag» viser 6 mnd fram til dagen, med dagen merket, endringen den dagen og signalet som er lagret for den.

*Lagt til 2026-10-18 kl. 23:28:* regelen for startdagen og periodene i kursgrafen er flettet i `be05337`, PR #72 (spesifikasjonen `spec-8-16-periodene-i-kursgrafen.md`). Regelen står i `designregler.md` §2, og `startdag` i `src/perioder.py` er funksjonen 8.17 skal bruke, sammen med delmalen `_perioder.html`.

*Avgjort 2026-10-19 kl. 00:00 (gruppens svar):* når en dag er valgt med «Velg dag», viser hele aksjesiden den dagen: kortene øverst, «Hvorfor signalet ble», KI-teksten og grafen, lest fra det som er lagret for dagen, med et merke øverst og en lenke tilbake til siste børsdag (spesifikasjonen 8.16b). Grunnen: etter 8.16 viste toppen siste børsdag og linja over grafen den valgte dagen, to ulike signaler på samme side. Det utvider svaret 18.10 kl. 21:50.

*Lagt til 2026-10-19 kl. 11:00:* med «Velg dag» viser hele aksjesiden dagen, lest fra det som er lagret, med et merke øverst og en lenke tilbake til siste børsdag, flettet i `4e43ba5`, PR #74 (spesifikasjonen `spec-8-16b-dagen-paa-hele-siden.md`).

### Story 8.17: Periodevalget i oversikten, Min liste og børsometeret

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 15).*

Som **bruker**, vil jeg se endringen over en uke eller en måned i oversikten, og
signalet for en dag jeg velger.

**Oppfyller:** FR-101 (tillegget), FR-106 · **Begrenses av:** FR-102, FR-409,
`AD-7`, NFR-08

**Kontroll — hva testen ser etter:**
- Startdagen kommer fra funksjonen i 8.16
- Endringen over en periode regnes av kursserien, på `adjusted_close`, som
  endringen for én dag
- «Velg dag» viser vurderingen som er lagret for dagen, eller «– ikke vurdert»,
  grunnen, eller «– ikke børsdag». Signalet regnes aldri på nytt (`AD-7`)
- Gult står ved 3 av 3 også når en annen dag eller periode vises
  (`designregler.md` §3)
- **Ville feilet hvis:** «Velg dag» for 01.10 viste et signal. Det finnes
  vurderinger fra 02.10

*Lagt til 2026-10-08 kl. 21:48, Marians beslutning (FR-105, FR-107):*
- Søylene under hovedindeksen følger periodevalget og «Velg dag», som tabellen,
  og indekslinja følger samme periode. Endringen regnes som i FR-101, av
  kursserien på `adjusted_close`. Bransjesymbolet er gult ved 3 av 3 som før
- «Sammenlign med» er periodevalget i Min liste: hver rad viser tallene for
  siste børsdag øverst og dagen man sammenligner med under
- **Ville feilet hvis:** søylene viste dagens endring mens tabellen viste en uke

**Avhenger av:** 8.16, 8.3 for Min liste og 8.6 for børsometeret. **Én økt:**
avgjøres i planen.

*Avgjort 2026-10-23 kl. 12:35 (gruppens svar):* a) En periode i oversikten: endringen gjelder perioden, og sluttkursen, signalet og «Skilte seg ut» gjelder siste børsdag, som kolonnen sier, og signalet regnes aldri for en periode (`AD-7`). b) En periode i børsometeret: like store ruter, fargen er endringen for perioden, og siden sier at størrelsen gjelder én dag. c) To PR-er: 8.17a, oversikten med søylene og indekslinja, og 8.17b, Min liste og børsometeret, i helga hvis tiden ikke rekker.

*Avgjort 2026-10-28 kl. 22:17 (gruppens svar):* a) 2.13 bygges i natt, og 8.17a tas senere. b) Jobben fra 2.3d kjører målingen etter hentingen med alle kallene som er igjen den dagen i GMT, også på dager børsen er stengt. Hentingen og nye forsøk får kallene først, og bonuskvoten brukes aldri. c) Når hele lista er målt, måles de eldste målingene på nytt først. Det går foran «etter 3 måneder» og «lar 2 stå igjen» i FR-413.

*Avgjort 2026-10-29 kl. 09:20 (gruppens svar):* 8.17a bygges på egen gren etter refleksjonen for 28.10, stopper før flettingen og flettes tidligst fredag, etter 2.13. Ført 30.10 i instruksjonen kl. 00:10, som svaret sa.

*Lagt til 2026-10-30:* 8.17a startet ikke torsdag, fordi testblokkene for 2.13 tok dagen. Byggingen startet fredag 30.10 etter midnatt, med frist kl. 21:00 samme dag.

*Avgjort 2026-10-30 kl. 10:45 (gruppens svar):* a) ECH1: linja over tabellen, og linja i kursgrafen fra 8.16, sier dagen den første kursen i perioden er fra, ikke en beregnet startdag, så ingen stengt dag nevnes. Børskalenderen får ikke 2025. b) VG5: søylene og indekslinja følger tabellens dag. Mangler indeksen kurs den dagen, står det over søylene. c) VG1: en automatisk test for 390 px.

*Avgjort 2026-10-30 kl. 12:21 (gruppens svar):* e) Hele delen med hovedindeksen følger tabellens dag, også tallet over søylene. Mangler indeksen kurs den dagen, står det der tallet ellers står. f) Om FR-105 svarte gruppen: «forstår ikke hva blir best i forhold til alle sidene, må være samkjørt». Det føres slik: alle sidene følger samme regel, én dag per side, og alt på siden, også indeksen, gjelder den dagen. FR-105 får en Rettet-linje om dette. Gruppen ser over tolkningen før flettingen.

*Avgjort 2026-11-02 kl. 17:40 (gruppens svar):* 1) Tolkningen av f er riktig, og Rettet-linjene under FR-104 og FR-105 står. 2) Avvikene beholdes og skrives inn som et felles unntak, slik koden er i dag: mangler en aksje kurs for dagen siden viser, viser raden i oversikten og i Min liste, og aksjesiden, aksjens egen siste dag, og indekslinja i kursgrafen slutter ved indeksens siste kurs. Bare tekst, ingen ny kode, og 8.17a flettes 2.11.

*Lagt til 2026-11-03:* flettingen ble flyttet til 3.11, fordi blokka ikke ble limt inn 2.11 (instruksjonen kl. 01:09 i dagsfila 03.11).

*Lagt til 2026-11-03:* 8.17a er squash-flettet i `b2e8b2c` kl. 01:30, PR #106, låst til head-en `047f1f7` (spesifikasjonen `spec-8-17a-periodevalget-i-oversikten.md`). Unntaket fra én dag per side står under FR-104 og FR-105 i `prd.md`, med `test_fr_104_og_fr_105_har_unntaket_fra_en_dag_per_side`. Hele settet på `047f1f7`: 3908 bestått, 24 hoppet over og 7 feilet, alle blant porttestene for `start.ps1` som CI avgjør (svaret 29.10 kl. 21:02). CI var grønn på head-en (41552952105). Mutantene M1–M3 ble fanget. Min liste og børsometeret er 8.17b, så 8.17 står som in-progress.

*Avgjort 2026-11-03 kl. 01:06 (gruppens svar):* 8.17b bygges i natt på egen gren, etter rettingen av PRD-en, og stopper før flettingen.

*Lagt til 2026-11-03:* rettingen av PRD-en var ikke limt inn natt til 3.11, så 8.17b startet etter den, med instruksjonen kl. 17:42 i dagsfila 03.11.

*Avgjort 2026-11-03 kl. 14:28 (gruppens svar):* en rad med eldre dag enn sidens viser datoen sin, i oversikten og i Min liste. Overskriften står som nå (FR-101).

*Avgjort 2026-11-03 kl. 19:25 (gruppens svar):* 1) Tolkningen av f i Min liste er riktig: siste børsdag er sidens dag, og linja under er sammenligningen. 2) Ved «Velg dag» i Min liste viser linja under endringen fra dagen til siste børsdag, som bygget. 3) Fargetrinnene i børsometeret er de samme ved en periode (BH8). 4) 8.17b flettes i kveld. Ingen ny kode.

*Lagt til 2026-11-03:* 8.17b er squash-flettet i `978bd1a` kl. 19:36, PR #108, låst til head-en `b6978b2` (spesifikasjonen `spec-8-17b-periodevalget-i-min-liste-og-boersometeret.md`). CI var grønn på head-en (41694504920). Hele settet på `496e619`, den siste commiten med kode: 3934 bestått, 24 hoppet over og 6 feilet, alle blant porttestene for `start.ps1` som CI avgjør (svaret 29.10 kl. 21:02). Mutantene M1–M4 ble fanget. Med 8.17a og 8.17b er story 8.17 done.

### Story 8.18: Kommende eks.dato i kursgrafen

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-08, Marians beslutning, endringsforslaget 08.10 (`sprint-change-proposal-2026-10-08.md`, rad 12, Marians beslutning kl. 08:06).*

Som **bruker**, vil jeg se neste eks.dato i kursgrafen, så jeg vet det før jeg
handler, og ser hvor gammel opplysningen er.

**Oppfyller:** FR-207 · **Begrenses av:** FR-201, FR-407, FR-411, NFR-06, NFR-08

**Kontroll — hva testen ser etter:**
- Neste eks.dato står i grafen med datoen den ble sjekket
- Sjekket for mer enn 7 dager siden: grått og «sjekket <dato>, kan være endret».
  En test med faste datoer prøver grensen
- En passert dato uten justering i kursserien (2.6) merkes «ikke bekreftet»
- Uten dato står det ingenting, og det ser ikke ut som en feil (FR-303)
- I demoen er datoene oppdiktet og merket «Eksempeltall»
- **Ville feilet hvis:** en dato som ikke er sjekket på over 7 dager, så like
  sikker ut som en som ble sjekket i dag

**Avhenger av:** 2.14, og 2.6 for «ikke bekreftet». **Én økt:** ja.

### Story 8.19: Neste henting i stripa øverst

*Lagt til 2026-10-19 (gruppens svar 19.10 kl. 15:43, `sprint-change-proposal-2026-10-19.md`):* «Ekstra, hvis tiden rekker». Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt (svaret kl. 14:48). Er den ikke flettet ved funksjonsstoppen, README-prøven senest én uke før innleveringen, står den som plan for en senere versjon.

*Lagt til 2026-10-13, endringsforslaget 13.10 (punkt 4.6, nr. 5 A, svar 13), godkjent av Marian kl. 12:46.*

Som **bruker**, vil jeg se når dataene ble hentet og når neste henting tidligst
kan komme, så jeg vet hvor ferske tallene er.

**Oppfyller:** designforslaget, punkt 11 i samlelista · **Begrenses av:** NFR-05,
NFR-08, `AD-10`

**Kontroll — hva testen ser etter:**
- Stripa øverst sier når dataene ble hentet, og når neste henting tidligst kan
  komme: «Neste: <dag> etter kl. 22»
- Klokkeslettet kommer fra `KL_22` i `fetch_prices.py`, og dagen fra
  `boersdag.py`, ikke skrevet fast
  *Lagt til 2026-10-17:* konstanten heter `TIDSGRENSE` og er kl. 21:00 fra 19.10
  (story 2.3, beslutningen 16.10 kl. 21:09), så stripa sier «etter kl. 21»
  *Lagt til 2026-10-20:* fra 20.10 er `TIDSGRENSE` kl. 22:00 igjen (story 2.3, gruppens
  svar 19.10 kl. 22:19), så stripa sier «etter kl. 22»
- Ingen API-kall
- **Ville feilet hvis:** stripa sa i morgen en fredag, eller klokkeslettet sto
  fast i malen

**Avhenger av:** 8.0d for stripa. **Én økt:** avgjøres i planen.

*Rettet 2026-11-12 (gruppens svar 12.11 kl. 17:01, tillegg 1 til 10.11):* bare den ekte versjonen viser bak «Oppdatert …» når nye kurser tidligst kan hentes, for eksempel «nye kurser fra kl. 22 i kveld» eller «nye kurser fra mandag kl. 22», og linja sier aldri at en henting kommer. Demoen viser den ikke, fordi den ikke henter. `TIDSGRENSE` står nå i `boersdag.py`, ikke i `fetch_prices.py`, så webserveren slipper å importere hentingen (AD-10), og `fetch_prices.TIDSGRENSE` er den samme. Spesifikasjonen står i [`spec-8-19-neste-henting-i-stripa.md`](../implementation-artifacts/spec-8-19-neste-henting-i-stripa.md).

*Avgjort 2026-11-12 kl. 17:01 (gruppens svar):* 8.19 bygges som egen story etter 10.11, med formen over. Rådet anbefalte det. Gjengitt fra tillegg 1 til instruksjonen kl. 17:03 12.11.

*Avgjort 2026-11-12 kl. 17:31 og 17:44 (gruppens svar):* omvisningen forklarer linja, også i demoen (tillegg 2), og fire steg i omvisningen rettes (tillegg 3). Begge bygges etter at 8.26 er flettet. Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 20:04 (gruppens svar):* spørsmål 1–9 i spesifikasjonen er godtatt, 1–7 som bygget og 8–9 som forslaget, som bygges etter 8.26, og 8.19 flettes i natt etter 10.11. Rådet anbefalte det. Spørsmål 10 (ECH1 og ECH2) står åpent til gruppen har svart. Svaret er gjengitt fra tillegg 5 til instruksjonen kl. 17:03.

*Avgjort 2026-11-12 kl. 20:42 (gruppens svar):* spørsmål 10 er godtatt som forslaget: stripa leser den siste kursdagen i basen, den eldste blant aksjene i lista, og aksjesiden bruker den samme dagen som oversikten. ECH1 og ECH2 er lukket. Rådet anbefalte det. Svaret er gjengitt fra tillegg 6 til instruksjonen kl. 17:03.

*Avgjort 2026-11-13 kl. 10:18 og 18:24 (gruppens svar):* 8.19 flettes etter 8.27 (tillegg 8 til 10.11), og i kveld kjøres hele settet i CI i stedet for lokalt, fordi kveldsjobben hoppes over. Rådet anbefalte begge.

*Lagt til 2026-11-13:* 8.19 er squash-flettet med PR #151 i `4fa06fc0` kl. 19:43, låst til head-en `4f473586` (main med 8.27 flettet inn), etter instruksjonen 12.11 kl. 17:03 og tillegg 1–3 og 5–7 i `docs/ai-prompts/2026-11-12.md` og tillegg 8 og det felles tillegget i `docs/ai-prompts/2026-11-13.md`. Hele settet i CI (run 43484368470), etter gruppens svar 13.11 kl. 18:24: 5730 bestått og 99 hoppet over i jobben `pytest`, og alle jobbene grønne. Commit-tittelen har med seg «(flettes ikke før gruppen svarer)» fra PR-tittelen, som ikke ble rettet før flettingen. Spesifikasjonen: [`spec-8-19-neste-henting-i-stripa.md`](../implementation-artifacts/spec-8-19-neste-henting-i-stripa.md).

---

### Story 8.20: UX-rettingene etter gjennomgangen 06.11

*Lagt til 2026-11-07, etter instruksjonen kl. 09:45 i `docs/ai-prompts/2026-11-07.md`.* Storyen gjelder U75–U102 i `docs/ux-logg.md`, utenom U77 (rettet i `7fc49f84`), U82 (story 10.9) og U84 (story 3.4h). Skissene rådet laget etter gjennomgangen, og hva i dem som er avgjort og hva som bare er ønsker, står i `docs/skisser/2026-11-06/LESMEG.md`. Rekkefølgen er 10.9 først og så denne storyen (svaret 06.11 kl. 22:05 under 10.9). Storyen har foreløpig bare dette og gruppens svar til rådet 06.11, og resten skrives med spesifikasjonen.

*Avgjort 2026-11-06 kl. 22:25 (gruppens svar):* toppen av aksjesiden står som i dag, med overskriften, de fire kortene, sjekkortene og summen, og fotnoten under summen flyttes.

*Avgjort 2026-11-06 kl. 22:24, 23:23 og 23:30 (gruppens svar):* periodeknappene og så datoen med «Vis dagen», samlet på én linje; er det for smalt, står datoen og knappen sammen på egen linje til venstre.

*Avgjort 2026-11-06 kl. 22:57 (gruppens svar):* for én dag følger størrelsen på rutene volumet, som avgjort 22.10 kl. 23:19, og for en periode er de like store. Gult har to nyanser som i appen.

*Avgjort 2026-11-06 kl. 23:34 og 23:42 (gruppens svar):* datofeltet viser dagen ved «I går» og ved en valgt dag, og er tomt i en periode, på alle sidene med datovelger. Rådet anbefalte det.

*Svar 2026-11-07 kl. 10:33 (gruppens svar):* forslagene i spørsmål 1–21 i `spec-8-20-ux-rettingene-etter-gjennomgangen-06-11.md` er godtatt, med fire endringer. 7: pilene står bare når datofeltet viser en dag, og er borte i en periode. 12: verdiene ved musepekeren står i en lapp i appens stil, som i skissen `aksjesiden-ki-paa.png`, som vises straks og følger musa, med CSS og uten skript, ikke med `<title>`. 2: én kort setning om hvorfor retningen oftere er positiv blir i vinduet for retningen, under 60 ord, og målingen står i `docs/hjelp.md` med grensene. 21: rekkefølgen er 10.9, 8.20c, 8.20a, 3.4h og 8.20b, fordi README-prøven er et suksessmål i briefen («Kjørbar for andre» i `product-brief.md`). Svaret er ført etter instruksjonen kl. 10:38 i `docs/ai-prompts/2026-11-07.md`.

*Lagt til 2026-11-07 (svaret kl. 12:32 under story 10.9, svar 4):* de fete navnene på sjekkene i KI-teksten (spørsmål 16) bygges i 8.20a, med resten av utseendet på aksjesiden; spesifikasjonen for 10.9 har dem ikke.

*Lagt til 2026-11-07 (svaret kl. 15:34 under story 2.16, svar 2):* for spørsmål 18 står «utenfor børskalenderen, som begynner i 2026», ikke «som bare har 2026», fordi kalenderen fra 2.16 ikke har noe siste år. «ikke vurdert» står som før.

*Avgjort 2026-11-07 kl. 17:36 (gruppens svar):* 8.20b bygges før 3.4h, så den blir ferdig før kl. 21:00, og 3.4h bygges i natt; brukertesten trenger 8.20a og 8.20b, ikke investorsidene. Det endrer rekkefølgen i svaret kl. 10:33 (spørsmål 21). Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 18:04 i `docs/ai-prompts/2026-11-07.md`.

*Lagt til 2026-11-07:* 8.20a er flettet med PR #118 i `427a1de2` kl. 18:09, låst til head-en `8f740b7e` (main flettet inn), etter instruksjonen kl. 18:04 i `docs/ai-prompts/2026-11-07.md`. CI var grønn på head-en (run 42394650968) og på flettecommiten (run 42394909599), med 4433 bestått og 31 hoppet over i jobben `pytest` begge gangene. Hele settet lokalt før `4cfdff78`: 4440 bestått, 24 hoppet over og 0 feilet. BH9 tas med 8.20b (instruksjonen kl. 18:04).

*Svar 2026-11-07 kl. 20:01 (gruppens svar):* børsometeret står som bygget, også 3327 px høyt ved 390 px, fordi linja med antallet og snittet under hver bransje aldri skjules (spørsmål 14 d); BH9 i gjennomgangen av 8.20b er dermed besvart (regel 25). Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 20:03 i `docs/ai-prompts/2026-11-07.md`.

*Lagt til 2026-11-07:* 8.20b er flettet med PR #119 i `8d89cf8c` kl. 20:08, låst til head-en `3266e7b2` (main flettet inn i `73de46d1`, og svaret kl. 20:01 med BH9 lukket i spesifikasjonen), etter instruksjonen kl. 20:03 i `docs/ai-prompts/2026-11-07.md`. CI var grønn på head-en (run 42404496878) og på flettecommiten (run 42404752485), med 4463 bestått og 31 hoppet over i jobben `pytest` begge gangene. Hele settet lokalt før `2aba7d25`: 4470 bestått, 24 hoppet over og 0 feilet. Med 8.20c (#117), 8.20a (#118) og 8.20b (#119) er 8.20 done; U84 bygges i 3.4h.

### Story 8.21: Egne notater på aksjesiden, med tenkte kjøp og salg

*Lagt til 2026-11-10, etter instruksjonen kl. 16:08 og tilleggene kl. 16:52 i `docs/ai-prompts/2026-11-10.md`.* Spesifikasjonen, med spørsmålene og forslagene, triagen og mutantene, står i `_bmad-output/implementation-artifacts/spec-8-21-egne-notater-paa-aksjesiden.md`.

Som **bruker**, vil jeg skrive et kort notat på aksjesiden og senere se hvordan det gikk etterpå, også med et tenkt kjøp og salg, så jeg kan lære av det jeg selv tenkte, uten at appen sier hva som var riktig.

**Oppfyller:** svarene 10.11 kl. 14:32, 14:44 og 15:57 · **Begrenses av:** NFR-06, NFR-08, `AD-3`, `AD-7`, `AD-10`, `AD-16`

**Kontroll — hva testen ser etter:**
- Et notat får dagen siden viser, og under det står endringen i aksjen og hovedindeksen fra notatdagen til siste dag med kurser, og signalet som er lagret for de dagene
- Notatene står under kursgrafen og «Signalet forklart», og samlet nederst i Min liste. Bryteren «Notater» i Innstillinger skjuler dem uten å slette noe
- Et tenkt kjøp og salg får neste sluttkurs etter trykket, lest fra serien og aldri lagret, med sjekkene slik de sto på siden, bare i prosent og med hovedindeksen ved siden av
- Notatene, kjøpene og bryteren lagres i nye tabeller i `0012_notat.sql` (`AD-16`), med webserveren som eneste skriver
- Demoen har oppdiktede eksempler merket «Eksempeltall»
- Ingen API-kall, og ingen ord om at noe var riktig eller galt (NFR-06)
- **Ville feilet hvis:** et notat fikk en annen dag enn siden viste, signalet eller kursen ved et kjøp ble regnet eller lagret i stedet for lest, eller siden brukte et av ordene riktig, galt, gevinst, tap eller vant

**Avhenger av:** 2.7b, 8.16b og 8.17b. **Én økt:** ja.

*Avgjort 2026-11-10 kl. 14:32 (gruppens svar):* egne notater på aksjesiden bygges i dag og flettes i natt kl. 23:50–23:58, fordi de trenger en ny tabell. Rådet anbefalte onsdag, men gruppen valgte i natt. Nettsiden får også skrive notatene til basen, som ønskene og innstillingene, og det utvider svaret 09.11 kl. 10:23; rådet anbefalte det. Svaret er ført etter instruksjonen kl. 16:08 i `docs/ai-prompts/2026-11-10.md`.

*Avgjort 2026-11-10 kl. 14:44 (gruppens svar):* notatet skrives under signalet og kursgrafen, alle notatene står samlet nederst i Min liste, og Innstillinger får bryteren «Notater», som rådet anbefalte. Tenkte kjøp og salg flyttes inn i v1 og bygges i samme story i natt; rådet anbefalte onsdag, men gruppen valgte i natt. Svaret kl. 14:32 om at nettsiden skriver notatene, gjelder også de tenkte kjøpene og salgene. Svaret er ført etter tillegget kl. 16:52 i `docs/ai-prompts/2026-11-10.md`.

*Rettet 2026-11-11 (gruppens svar 11.11 kl. 21:36):* plassen i svaret kl. 14:44 gjelder ikke lenger. «Mine notater» står nederst på aksjesiden, etter «Signalet dag for dag» og knappen til investorsiden, fordi siden ble lang, med skjemaet, de to nyeste notatene og «Vis alle (N)». Det bygges i story 8.27, tillegg 1 (`spec-8-27-mine-notater-i-panel.md`). Rådet anbefalte det. Svaret kl. 14:32 om at nettsiden skriver notatene, og resten av svaret kl. 14:44 står.

*Avgjort 2026-11-10 kl. 15:57 (gruppens svar):* gruppen blir vurdert på demoen, så alt nytt skal kunne ses der uten nøkkel, med oppdiktede eksempler merket «Eksempeltall». Rådet anbefalte det. Svaret er ført etter tillegg 2 kl. 16:52 i `docs/ai-prompts/2026-11-10.md`.

*Lagt til 2026-11-10:* 8.21 er flettet med PR #139 i `3919dd48` kl. 23:50, låst til head-en `a8b87de8`, etter instruksjonen kl. 16:08 i `docs/ai-prompts/2026-11-10.md`. CI var grønn på head-en (run 42907509591), og hele settet lokalt før flettingen: 5068 bestått og 24 hoppet over.

### Story 8.22: Faste bransjer, «Følg en aksje» med hele lista og «Din egen liste» i tre steg

*Lagt til 2026-11-11, etter instruksjonen kl. 16:26 («Del B 10.11», vindu 4) i `docs/ai-prompts/2026-11-10.md`.* 8.22 var neste ledige nummer i Epic 8.

Som **bruker**, vil jeg følge hvilken som helst aksje på Oslo Børs med en fast bransje, finne den i en liste jeg kan sortere og filtrere, og se i tre steg hva den egne lista krever, så jeg kan lage min egen liste uten å gjette.

Spesifikasjonen er `spec-8-22-foelg-en-aksje-og-min-liste.md`, med spørsmålene, triagen av gjennomgangene og målingen av tiden.

*Avgjort 2026-11-10 kl. 13:38 (gruppens svar):* alle aksjene i børslista kobles til en bransje gruppen har sjekket, så den som følger en aksje, ikke velger bransjen selv. Det erstatter svaret 08.11 kl. 11:57.

*Avgjort 2026-11-10 kl. 13:54 (gruppens svar):* ja til del A og B. Bare feltet i steg 2 bygges ikke, fordi nettsiden aldri skal røre nøkkelen (AD-10, svaret 08.11 kl. 12:39), og resten følger designforslaget.

*Avgjort 2026-11-10 kl. 14:43 (gruppens svar):* alle 195 forslag og usikre i kontrollsjekken er avgjort: 194 som foreslått, og MULTI er tatt ut.

*Avgjort 2026-11-10 kl. 14:53 (gruppens svar):* del B startes i et nytt vindu med en gang. Rådet anbefalte vindu 1 etter del C.

*Avgjort 2026-11-10 kl. 14:59 (gruppens svar):* ingen fletting før gruppen har svart.

*Avgjort 2026-11-10 kl. 15:22 (gruppens svar):* SCOIN er ute, som 08.11 kl. 22:03, fordi selskapet er under avvikling.

*Avgjort 2026-11-10 kl. 15:57 (gruppens svar):* gruppen blir vurdert på demoen, så alt nytt skal kunne ses der uten nøkkel, med oppdiktede selskaper merket «Eksempeltall».

*Avgjort 2026-11-10 kl. 22:44 (gruppens svar, tillegg 3):* kortet «Mest omsatt» tas bort, og lista sorteres «Mest omsatt først», «A–Å» eller «Bransje». Flere bransjer kan velges samtidig, og det valgte er oransje med et merke. Radene får stilen fra tabellen på oversikten. «Start fra en ferdig liste» får én knapp per bransje og siden «Er du sikker?». Rådet anbefalte alle fire.

*Avgjort 2026-11-10 kl. 22:50 (gruppens svar, tillegg 4):* steg 2 i «Din egen liste» blir som på designtavla, men uten felt. AD-10 og svaret 08.11 kl. 12:39 står. Der tavla har feltet, står en status regnet av siste henting. Rådet anbefalte det.

*Avgjort 2026-11-10 kl. 22:55 (gruppens svar, tillegg 5):* to nye bilder fra demoen ved 390 px, «Følg en aksje» og notatene for BRFE, i README-en.

*Avgjort 2026-11-11 kl. 14:29 (gruppens svar):* ja til forslagene i spørsmål 1–4, 6, 8–11, 13 og 16–18 som bygget. Tiden for medianene måles, og testen for et kall som feiler legges til (spørsmål 12 og 14). Det valgte står i oransje med hakemerket (spørsmål 15). Del B flettes når svarene er bygget, gjennomgått og CI er grønn, etter at del C er flettet. Rådet anbefalte alt.

*Rettet 2026-11-11 (gruppens svar 11.11 kl. 20:28, story 8.26, tillegg 12):* svaret kl. 14:29 godtok forslaget i spørsmål 9, at adressen i steg 1 står som tekst fordi sidene ikke har adresser til nettet. Det gjelder ikke lenger: steg 1 har knappen «Åpne eodhd.com ↗», som i den ekte versjonen åpner registreringen hos EODHD i en ny fane, med samme adresse som startskriptet, og i demoen en egen side. Kontrollpunktet i `test_hjelpetekster.py` godtar akkurat den lenken. Svaret føres etter instruksjonen kl. 18:01 11.11 og tillegg 12, som lagres i `docs/ai-prompts/2026-11-11.md` etter gruppens ja.

*Lagt til 2026-11-11:* 8.22 er flettet med PR #138 i `dcb0bc6f` kl. 16:04, låst til head-en `6b5b97b6` (main med 3.6 flettet inn), etter instruksjonen kl. 14:31 i `docs/ai-prompts/2026-11-11.md`. CI var grønn på head-en (run 43043943092). Tiden for én visning av hele lista var 0,046, 0,014 og 0,014 s, så medianene huskes ikke i minnet.

### Story 8.23: Funnene fra brukertesten 10.11 (del A)

*Lagt til 2026-11-11, etter instruksjonen om del A (lest 10.11 kl. 21:31) i `docs/ai-prompts/2026-11-10.md`.* 8.21 og 8.22 var tatt av de åpne PR-ene #139 og #138. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-23-funnene-fra-brukertesten.md`, med de 18 spørsmålene og forslagene.

Som **bruker fra brukertesten**, vil jeg at det som var uklart eller tungvint 10.11 blir rettet, så sidene sier det de viser og blir stående der jeg arbeider.

**Oppfyller:** funnene fra brukertesten 10.11 · **Begrenses av:** NFR-06, `AD-7`, `AD-10`, regel 21, designregler §3

**Kontroll — hva testen ser etter:**
- «Dine egne aksjer» som tabellen, med bransjeikonet, og sorteringen, «Standard rekkefølge» og filteret blir stående ved tabellen (`#aksjene`)
- Et nytt trykk på samme «?» lukker hjelpen
- Børsometeret: små ruter viser endringen og har lappen med styrken, forklaringen sier hva ringen og den tykke rammen er, «Volum mot vanlig» har to desimaler, og tabellen står åpen med «?» ved «Endring» og «Volum mot vanlig»
- Bryterne i Innstillinger og siden man er på i toppen er oransje, og kallene i «Følg flere aksjer» regnes av lista
- Filteret har antallet, og ved 0 lenken til dem som fikk 2 av 3 i samme retning; overskriften i Min liste stemmer med tabellen
- 0-brikken, «Mer om grafen», «13 av de 15 aksjene i lista», meldingen om endringer som venter, 3 av 3 det siste året, kanten på sjekkortene og «Min liste» som filter på oversikten
- Alt kan ses i demoen, med «Eksempeltall» der demoen trenger eksempler
- **Ville feilet hvis:** en av de 17 delene manglet; hver del har en mutant som ble fanget

**Én økt:** ja.

*Avgjort 2026-11-10 kl. 13:54 (gruppens svar):* «ja» til del A og B. Rådet anbefalte det. Kl. 14:15 la gruppen til overskriften i Min liste, kl. 14:53 og 14:59 sju småfunn fra gjennomgangen, kl. 15:54 tabellen på Børsometeret åpen fra start, og kl. 15:57 at alt skal kunne ses i demoen. Rådet anbefalte alle. Svarene er ført etter instruksjonen om del A og tilleggene i `docs/ai-prompts/2026-11-10.md`.

*Lagt til 2026-11-11:* 8.23 er flettet med PR #142 i `7fb9b1fd` kl. 03:41, låst til head-en `3e9c84ae`. CI var grønn på head-en (run 42945863521), og hele settet lokalt før flettingen: 5137 bestått og 25 hoppet over.

*Rettet 2026-11-11 (gruppens ønske 11.11 kl. 17:48, story 8.26):* antallet på knappene i filteret og lenken til dem som fikk 2 av 3 (A8) er tatt bort med filteret. Svaret føres etter instruksjonen kl. 18:01 11.11 og tillegg 4, som lagres i `docs/ai-prompts/2026-11-11.md` etter gruppens ja.

### Story 8.24: Notatene, to ting etter flettingen

*Lagt til 2026-11-11, etter instruksjonen kl. 23:01 i `docs/ai-prompts/2026-11-10.md`.* 8.22 og 8.23 er tatt av andre vinduer. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-24-notatene-to-ting.md`.

Som **bruker**, vil jeg ha forklaringen av notatene der de andre valgene har sin, og kunne notere et tenkt kjøp eller salg og slette fra notatene i Min liste.

**Oppfyller:** svaret 10.11 kl. 22:59 · **Begrenses av:** NFR-06, `AD-3`, `AD-10`

**Kontroll — hva testen ser etter:**
- Bryteren «Notater» i Innstillinger står uten «?», og forklaringen står under den, som ved Hjelp og KI-tekst
- Notatene i Min liste har «Noter et tenkt kjøp», «Noter et tenkt salg» og «Slett», med de samme reglene og varslene som på aksjesiden, og innledningen sier det
- **Ville feilet hvis:** «?» sto igjen ved Notater, eller Min liste manglet en knapp, tillot et kjøp aksjesiden ikke tillater, eller sendte svaret til en annen side

**Avhenger av:** 8.21. **Én økt:** ja.

*Avgjort 2026-11-10 kl. 22:59 (gruppens svar):* etter gruppens gjennomgang av bildene tas «?» ved Notater bort, fordi forklaringen står under bryteren, og notatene i Min liste får de samme knappene som på aksjesiden, med de samme reglene, varslene og «Er du sikker?» der aksjesiden har det. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 23:01 i `docs/ai-prompts/2026-11-10.md`.

*Lagt til 2026-11-11:* 8.24 er flettet med PR #141 i `38a0a0e9` kl. 02:03, låst til head-en `ae9e395e`. CI var grønn på head-en (run 42935503846), og hele settet lokalt før flettingen: 5083 bestått og 24 hoppet over.

### Story 8.25: «Spill av omvisningen» ved «Vis meg rundt»

*Lagt til 2026-11-11, etter instruksjonen kl. 23:02 i `docs/ai-prompts/2026-11-10.md`.* 8.22, 8.23 og 8.24 var brukt, så dette er 8.25. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-25-spill-av-omvisningen.md`, med spørsmålene, triagen av gjennomgangene og mutantene.

Som **ny bruker**, vil jeg kunne spille av en omvisning som går side for side gjennom appen og viser hva hver del er, så jeg finner fram uten å lese alt først.

**Oppfyller:** FR-109, svaret 10.11 kl. 22:59 · **Begrenses av:** NFR-06, `AD-10`

**Kontroll — hva testen ser etter:**
- Knappen «Spill av omvisningen» ved «Vis meg rundt» starter en omvisning gjennom oversikten, en aksjeside, børsometeret, Min liste, «Følg en aksje» og Innstillinger, i den rekkefølgen
- Hvert steg merker én del av siden og viser en kort tekst fra de samme tekstene som «Vis meg rundt», med «Tilbake», «Neste» og «Lukk»; Esc lukker, fokus flyttes til steget, og skjermleseren får rollen dialog
- Den nummererte lista fra 8.9 står
- Første gang appen åpnes, tilbys omvisningen én gang, og et nei huskes
- Ingen tekst gir råd, og omvisningen er lik i demoen og i den ekte versjonen
- **Ville feilet hvis:** omvisningen gikk i en annen rekkefølge, et steg pekte på en del som ikke finnes, Esc ikke lukket, eller et nei ikke ble husket

**Avhenger av:** 8.9. **Én økt:** ja.

*Avgjort 2026-11-10 kl. 22:59 (gruppens svar):* «Vis meg rundt» får også en omvisning som går side for side gjennom appen, slik prototypen kunne spilles av. Rådet anbefalte onsdag, men gruppen valgte i natt. Svaret endrer svaret 10.11 kl. 11:52 om 8.9 (Rettet-linje under 8.9).

*Avgjort 2026-11-11 kl. 13:49 (gruppens svar):* tilbudet første gang og et nei huskes i nettleseren, som bygget (spørsmål 3). Rådet anbefalte det.

*Rettet 2026-11-12 (gruppens svar 12.11 kl. 09:58, story 8.26, tillegg 21):* tilbudet første gang starter ikke lenger hele omvisningen, men «Vis meg rundt» for oversikten, med teksten «Første gang her? «Vis meg rundt» viser deg denne siden, ett steg om gangen.» og knappene «Vis meg rundt» og «Nei takk». Hele omvisningen er 23 steg på seks sider, og målet «Brukerutfall» i §7 i PRD-en er at en person utenfor gruppen gjennomfører hovedflyten og forklarer hvorfor en aksje skiller seg ut, under 5 minutter, uten hjelp. Svaret huskes i nettleseren som før, og «Spill av omvisningen» står øverst som før. Rådet anbefalte det. Svaret føres etter instruksjonen kl. 18:01 11.11 og tillegg 21, som lagres i `docs/ai-prompts/2026-11-12.md` etter gruppens ja.

*Avgjort 2026-11-11 kl. 14:33 (gruppens svar):* ja til forslagene i spørsmål 1, 2, 4, 5, 6 og 8 og til starten fra oversikten med alle aksjene (spørsmål 9), som bygget. Omvisningen får stegene fra «Følg en aksje» etter Min liste når del B er flettet (spørsmål 7), og flettes når svarene er bygget, gjennomgått og CI er grønn, etter at del C og del B er flettet, uten at gruppen ser på den igjen. Rådet anbefalte alt.

*Avgjort 2026-11-11 kl. 16:26 (gruppens svar):* lista «Ekstra, hvis tiden rekker» står borte fra README-en, og setningen under listene sier «Ekstra» igjen. Bildegrenene beholdes, så bildene i PR-ene står, og så gruppen kan vise endringene i refleksjonsloggen og rapporten. Rådet anbefalte det.

*Lagt til 2026-11-11:* 8.25 er flettet med PR #143 i `c53df5b1` kl. 17:10, låst til head-en `97003ae8`, etter instruksjonen kl. 16:07 i `docs/ai-prompts/2026-11-11.md`. CI var grønn på head-en (run 43054754599), og hele settet lokalt før flettingen: 5252 bestått og 37 hoppet over.

### Story 8.26: «Vis meg rundt» spiller av siden, knappene øverst og funnene fra demoprøven

*Lagt til 2026-11-13, etter instruksjonen 11.11 kl. 18:01 i `docs/ai-prompts/2026-11-11.md`, med tilleggene 1–20 der og tilleggene 21–24 i `docs/ai-prompts/2026-11-12.md`.* 8.25 var brukt, så dette er 8.26. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-26-vis-meg-rundt-spiller-av-siden.md`, med spørsmålene, svarene, triagen av gjennomgangene og mutantene.

Som **bruker i demoen og den ekte versjonen**, vil jeg at «Vis meg rundt» viser meg delene av siden der jeg står, uten at siden hopper, at knappene står sammen med sideknappene, og at funnene fra demoprøven er rettet, så sidene er roligere og sier det de viser.

**Oppfyller:** FR-109, svarene 11.11 kl. 16:58–22:20 og 12.11 kl. 09:58–16:24 · **Begrenses av:** NFR-06, `AD-3`, `AD-10`, regel 22

**Kontroll — hva testen ser etter:**
- «Vis meg rundt» starter den samme boksen som omvisningen, bare med stegene for siden man står på, og den nummererte lista fra 8.9 er borte
- «Vis meg rundt» og «Spill av omvisningen» står i raden øverst etter «Innstillinger», med hvert sitt ikon
- Tilbudet første gang starter «Vis meg rundt» for oversikten, og det siste steget der viser vei til navnene under «Skilte seg ut»
- En aksje uten kurser har de samme ordene og den samme forklaringen på hvorfor overalt
- En aksje som følges, får stjerne med en gang, og en aksje som venter på henting, står nederst med «venter på henting» (migrasjon 0013)
- Filteret på signalet er borte, og «Følg flere aksjer» og «Din egen liste» er bygget som på tavla
- README-en har hovedflyten og brukertesten under «Til faglærer» og forskjellene mellom demoen og den ekte versjonen
- Alt er likt i demoen og den ekte versjonen, og ingen tekst gir råd
- **Ville feilet hvis:** siden hoppet eller lista fra 8.9 sto, en knapp manglet i raden øverst, tilbudet startet hele omvisningen, ordene for en aksje uten kurser var ulike, stjernen manglet eller en aksje som venter, sto uten merket, eller en rad i tabellen i README-en ikke stemte med koden

**Avhenger av:** 8.9, 8.25. **Én økt:** nei, delene ble bygget etter hverandre.

*Avgjort 2026-11-11 kl. 16:58–17:53 (gruppens svar og ønsker, tilleggene 1–4):* «Vis meg rundt» spiller av siden, knappene står øverst (rådet anbefalte én knapp, gruppen valgte to), funnene fra demoprøven rettes, fotnoten og filteret tas bort, «uten data» sier hvorfor, en aksje som følges, får stjerne, og «Den ekte versjonen» åpnes i en ny fane.

*Avgjort 2026-11-11 kl. 18:09–22:20 (gruppens svar og ønsker, tilleggene 5–20):* siden står i ro, de samme ordene overalt, lenkene har samme farge før og etter besøk, «Din egen liste» og «Følg flere aksjer» som på tavla, brikkene, hjelpetekstene, bryterne og stegene i omvisningen. Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 09:58 (gruppens svar, tillegg 21):* tilbudet første gang starter «Vis meg rundt» for oversikten, etter målet «Brukerutfall» i §7 i PRD-en. Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 10:16 (gruppens svar, tillegg 22):* spørsmål 1–9 og 12–22 godtas som bygget, spørsmål 11 etter forslag 1, tillegg 11 kommer ikke (spørsmål 15), og forklaringen på en aksje uten kurser rettes (spørsmål 10). PR-en flettes 12.11 kl. 23:50–23:58 når alt er grønt. Rådet anbefalte alt.

*Avgjort 2026-11-12 kl. 16:23 og 16:24 (gruppens svar, tillegg 23):* gruppen antar at det ikke blir noen presentasjon, så README-en er inngangen for faglærer: to linjer under «Til faglærer», forskjellene mellom demoen og den ekte versjonen, og README-en sier at versjon 1 er ferdig. Bunnteksten i appen, «Appen er under utvikling og ikke ferdig.», er ikke endret, og står åpen til gruppen har svart.

*Lagt til 2026-11-14 (story 3.3k, tillegg 1, gruppens svar 12.11 kl. 16:23):* bunnteksten sier nå «Versjon 1 er ferdig.», som README-en, i begge versjonene (spørsmål 1 i `spec-3-3k-bildene-av-appen-i-readme.md`). Punktet over er lukket.

*Lagt til 2026-12-04 (story 9.32, gruppens svar 04.12 kl. 18:42–18:48):* svaret 12.11 kl. 16:23 og 16:24 er erstattet for tre ting i README-en. Den første setningen i «Status» er byttet ut med én linje med tallene fra listene, «Versjon 1 er ferdig: 8 punkter ferdig, 8 ekstra ferdig, og README-prøven står igjen.» (ordlyden etter gruppens svar kl. 21:58) Setningen i «Status» om at endringer i lista bare tas i bruk i den ekte versjonen, er tatt ut, fordi raden «Endringer i lista» i tabellen sier det samme. Og radene Kurser, Trenger og KI-tekst står synlige først i tabellen, så «Klar» står først bak knappen. README-en sier fortsatt at versjon 1 er ferdig, to ganger, og ingen rad er endret. *Rettet 2026-12-04 (gjennomgangen av 9.32, AK1):* raden sier ikke at demoen selv sier det, så setningen «Demoen sier selv at en endring i lista ikke tas i bruk der.» står i avsnittet under «Status».

*Ferdig 2026-11-12:* PR #146 er squash-flettet i `719e5f07` kl. 23:51, låst til head-en `82f50471`. CI var grønn på head-en (run 43261288679), og hele settet lokalt før flettingen: 5551 bestått og 24 hoppet over (5575, likt `--collect-only`).

### Story 8.27: «Mine notater» i et panel fra en knapp øverst

*Lagt til 2026-11-11, etter instruksjonen kl. 21:25 og tillegg 1 kl. 21:40, som lagres i `docs/ai-prompts/2026-11-11.md` med flettingen.* «Ekstra, hvis tiden rekker», som 8.4–8.19 (svaret 19.10 kl. 15:43). Briefen v8 lover ikke dette, så storyen er ikke v1. Den bygges på egen gren og flettes bare ferdig og grønt. 8.26 er tatt av et annet vindu, så dette er 8.27. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-27-mine-notater-i-panel.md`.

Som **bruker**, vil jeg nå notatene mine fra hvilken som helst side, i et panel ved siden av det jeg ser på, så jeg kan skrive og lese notater uten å gå fra siden.

**Oppfyller:** svarene 11.11 kl. 21:09–21:20 og 21:36 · **Begrenses av:** NFR-06, `AD-3`, `AD-10`

**Kontroll — hva testen ser etter:**
- Knappen «Mine notater» står øverst etter «Min liste», med eget ikon, og er borte når bryteren «Notater» er av
- Fra 1056 px åpner knappen et panel fast i kanten, som siden gir plass til, og som kan flyttes til venstre eller høyre; om det er åpent, og hvilken side det står på, huskes i nettleseren
- Panelet har alle notatene, de nyeste først, som i Min liste, og et skjema for et nytt notat: på aksjesiden for aksjen og dagen siden viser, ellers med et valg blant aksjene i lista; etter lagring kommer siden tilbake med panelet åpent
- Smalere enn 1056 px går knappen til notatene i Min liste, og i demoen sier panelet at notatene står til demoen startes på nytt
- På aksjesiden står «Mine notater» nederst, med skjemaet, de to nyeste notatene og «Vis alle (N)»
- **Ville feilet hvis:** knappen sto med bryteren av, panelet manglet et notat, et notat fra panelet fikk en annen aksje eller dag, svaret gikk til en annen side, eller nettsiden skrev noe annet enn notatene

**Avhenger av:** 8.0f, 8.21, 8.24. **Én økt:** ja.

*Avgjort 2026-11-11 kl. 21:09–21:20 (gruppens svar):* «Mine notater» får en knapp øverst etter «Min liste», som fra 1056 px åpner et panel fast i kanten som hjelpen, og som kan flyttes til venstre eller høyre. Panelet har alle notatene og et skjema for et nytt notat. Smalere går knappen til notatene i Min liste. Rådet foreslo to snarveier først, og gruppen valgte panelet nå, uten mobil. Rådet anbefalte å starte i kveld.

*Avgjort 2026-11-11 kl. 21:36 (gruppens svar):* på aksjesiden flyttes «Mine notater» nederst, etter «Signalet dag for dag» og knappen til investorsiden, med skjemaet, de to nyeste notatene og «Vis alle (N)». Rådet anbefalte det (Rettet-linje under 8.21).

*Avgjort 2026-11-11 kl. 22:20 (gruppens svar):* knappen «Mine notater» får et steg i omvisningen og i «Vis meg rundt», helst i delen for Min liste, bare når bryteren «Notater» er på, med hva panelet er, at det kan flyttes, og at notatene lagres på maskinen, i demoen til den startes på nytt. Steget legges inn når 8.26 er flettet og main er flettet inn i grenen; ellers venter det. Rådet anbefalte det.

*Avgjort 2026-11-11 mellom kl. 21:41 og 21:43 (gruppens svar i økta):* storyen står under «Ekstra, hvis tiden rekker» bare her, ikke i README-en, etter svaret kl. 16:26, og føres under «Ekstra, ferdig» der når den er flettet. Rådet anbefalte det.

*Avgjort 2026-11-12 kl. 10:16 (gruppens svar, tillegg 3):* alle 14 spørsmålene i spesifikasjonen godtas som bygget, også innholdet i en `<template>` på hver side (spørsmål 11) og knappene for et tenkt kjøp og salg i panelet på alle sidene (spørsmål 14). PR #147 flettes etter 8.26, som flettes 12.11 kl. 23:50–23:58, med steget fra svaret kl. 22:20 bygget etter forslaget i spørsmål 13, uten at gruppen ser på den igjen. Rådet anbefalte det.

*Avgjort 2026-11-13 kl. 10:18 (gruppens svar):* med 8.26 har raden øverst sju knapper. De står på én rad ved 1280 px med mindre luft i knappene, og to rader beholdes hvis det blir for trangt eller klikkflaten blir lavere (spørsmål 15 i spesifikasjonen). Rekkefølgen er endret: 3.7 og 10.11 flettes før 8.27, og PR #147 flettes når Utført-linja for 10.11 står på origin/main, med main flettet inn i grenen på nytt og hele settet før flettingen. Rådet anbefalte det.

*Avgjort 2026-11-13 (gruppens svar, kl. 18:07 i økta):* radene for 10.11 i `docs/kvalitetssikring.md` føres på main fra vinduet for 8.27, fordi main var rød i CI uten dem (`b92ebe0a`).

*Avgjort 2026-11-13 kl. 18:24 og 18:26 (gruppens svar, felles tillegg for køen):* kveldshentingen hoppes over i kveld, hele settet kjøres i CI, og rekkefølgen er 8.27, 8.19, 8.28, 9.11, 8.29, bildene 3.3k og 9.12. Rådet anbefalte det.

*Lagt til 2026-11-13:* 8.27 er flettet med PR #147 i `2a363adb` kl. 18:50, låst til head-en `9244203f` (main med 3.7 og 10.11 flettet inn), etter instruksjonen 11.11 kl. 21:25 og tillegg 1–2 i `docs/ai-prompts/2026-11-11.md`, tillegg 3 i `docs/ai-prompts/2026-11-12.md` og svarene 13.11 i `docs/ai-prompts/2026-11-13.md`. De sju knappene står på én rad ved 1280 px (spørsmål 15). Hele settet lokalt i fire deler kl. 18:10–18:33 (`date`), hver del bare når ingen annen pytest kjørte: 5793, likt `--collect-only`, og hele settet i CI (run 43470073941), alle fire jobbene grønne. Testene for dokumentene besto på `9244203f`.

### Story 8.29: «Din egen liste: kom i gang» som tavla, og investorknappen 44 px

*Lagt til 2026-11-13, etter instruksjonen kl. 11:26 og tillegg 1 kl. 11:26, som lagres i `docs/ai-prompts/2026-11-13.md` med flettingen.* «Ekstra, hvis tiden rekker», som 8.4–8.19 (svaret 19.10 kl. 15:43). Den bygges på egen gren og flettes ferdig og grønt. 8.27 og 8.28 er tatt av andre vinduer, så dette er 8.29. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-29-din-egen-liste-kom-i-gang.md`.

Som **bruker i demoen og den ekte versjonen**, vil jeg at «Din egen liste: kom i gang» i Min liste ser ut som på tavla, med én overskrift, titler som ikke skrives oppå seg selv og kort som står tett, og at knappen til investorsiden er stor nok å trykke på.

**Oppfyller:** svarene 13.11 kl. 10:32–10:54 og 10:59–11:02 · **Begrenses av:** NFR-06, `AD-10`, regel 22

**Kontroll — hva testen ser etter:**
- Delen har én overskrift, «Din egen liste: kom i gang» (h2, 32 px), og ingen «Din egen liste» alene
- Titlene i kortene har linjehøyde 1,2 og teksten 1,5, og brikkene i steg 3 er 30 px høye
- Steg 2 sier at startskriptet spør etter nøkkelen, uten felt eller knapp (AD-10)
- Delen har ingen ramme, bakgrunn eller luft på sidene, og bransjekortene står i opptil tre kolonner uten hull
- Knappen til investorsiden er minst 44 px høy, også når teksten brytes
- **Ville feilet hvis:** delen hadde to overskrifter, en tittel ble skrevet oppå seg selv, en brikke var lavere enn 24 px, kortene sto i rader med hull, eller knappen var lavere enn 44 px

**Avhenger av:** 8.22, 8.26. **Én økt:** ja.

*Avgjort 2026-11-13 kl. 10:32–10:54 (gruppens svar, med tavla «Min liste» 13.10):* «Din egen liste: kom i gang» bygges med tallene fra tavla, likt i demoen og den ekte versjonen, og investorknappen blir minst 44 px høy, som skissen 06.11. Rådet anbefalte det.

*Avgjort 2026-11-13 kl. 10:59–11:02 (gruppens ønske og svar, tillegg 1):* delen får ingen ramme, bakgrunn eller luft på sidene, og bransjekortene stables i kolonner uten hull. Rådet anbefalte begge og har prøvd dem.

*Lagt til 2026-11-14:* 8.29 er squash-flettet med PR #154 i `f98d979e` 14.11 kl. 00:15, låst til head-en `808044a0` (main med 8.27, 10.11, 8.19, 8.28 og 9.11 flettet inn), etter instruksjonen kl. 11:26, tillegg 1 og 2 og det felles tillegget i `docs/ai-prompts/2026-11-13.md`. «De 15 mest omsatte» fra 8.28 står først blant brikkene i steg 3, med samme klasse og stil, så det ble ikke et spørsmål. Hele settet i CI (run 43524921914), alle fire jobbene grønne, også Windows, etter gruppens svar 13.11 kl. 18:24; lokalt hele settet i deler før flettingen av 8.27 (5634 bestått og 24 hoppet over, 5658 som `--collect-only`), og etter det testfilene grenen endrer og `--dokumentene`.

*Avgjort 2026-11-14 kl. 05:10–05:13 (gruppens svar på spørsmål 7 og 8, tillegg 9 til 9.11):* spørsmål 8, «Som nå, med ring»: 2 av 3 har den hvite pillen også en tidligere dag, godtatt som bygget, og linja i designregler §3 står. Spørsmål 7, «endre så det blir riktig nå»: de ledige rutene i streken under «Appen følger N av 18» skal ha nok kontrast mot den beige bakgrunnen, bygget i 8.30. Rådet anbefalte begge.

### Story 8.30: De ledige rutene i plassstreken med nok kontrast

*Lagt til 2026-11-14, etter tillegg 9 til 9.11 (limt inn kl. 05:17), som står i `docs/ai-prompts/2026-11-14.md`.* Vinduet som bygde 8.29, er lukket, så vinduet for PRD-en tar det etter 9.12. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-30-plassstreken-kontrast.md`.

Som **bruker i demoen og den ekte versjonen** vil jeg se de ledige plassene i streken under «Appen følger N av 18» på den beige bakgrunnen. Da ser jeg hvor mange aksjer jeg kan følge til.

**Oppfyller:** svaret på spørsmål 7 i 8.29 · **Begrenses av:** NFR-06, designregler §3, WCAG 1.4.11, regel 22

**Kontroll — hva testen ser etter:**
- De ledige rutene har minst 3:1 mot `--bakgrunn`, regnet ut fra fargene i `stil.css`
- Brukt og ledig har minst 3:1 mot hverandre, og de brukte står som før
- Regelen for forced-colors står, og streken er lik i demoen og den ekte versjonen ved 1280 og 390 px
- **Ville feilet hvis:** de ledige rutene fikk tilbake `--strek-2` (1,34:1), eller brukt og ledig var for like

**Avhenger av:** 8.29. **Én økt:** ja.

*Lagt til 2026-11-14:* 8.30 er squash-flettet med PR #156 i `c1e8a1f0` kl. 07:19, låst til head-en `191a682e`, etter tillegg 9 til 9.11 i `docs/ai-prompts/2026-11-14.md`. De ledige rutene har `--dempet-2`: 4,14:1 mot bakgrunnen og 3,83:1 mot de brukte. Spørsmål 1–3 er bygget etter forslaget. Hele settet ble kjørt i CI (run 43565183283), etter gruppens svar 13.11 kl. 18:24: 5817 bestått og 99 hoppet over i jobben `pytest`, og alle jobbene grønne. Spesifikasjonen: [`spec-8-30-plassstreken-kontrast.md`](../implementation-artifacts/spec-8-30-plassstreken-kontrast.md).

### Story 8.31: Stegkortene og styrken for én dag målt i nettleseren

*Lagt til 2026-11-14, etter tillegg 4 til 2.17 (limt inn kl. 21:16, i `docs/ai-prompts/2026-11-14.md`) og gruppens ønske 14.11 kl. 21:07 om at natta brukes. Rådet anbefalte det.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-31-maalene-i-nettleseren.md`.

Som **gruppe** vil vi at målene fra tavla og designreglene for stegkortene og for styrken for én dag prøves i nettleseren, ikke bare som tekst i stilarket.

**Oppfyller:** VG8 og VG4 fra 8.29 · **Begrenses av:** regel 22, AD-8, bare tester og spesifikasjonen

**Kontroll — hva testen ser etter:**
- Stegkortene i «Din egen liste: kom i gang» ved 1280 px i demoen og den ekte versjonen: 18 px luft over og på sidene, 20 px nederst, 14 px hjørner og 14 px mellom
- Styrken for én dag i notatene og i «Signalet dag for dag», også en dag i ettertid: 3 av 3 med fyll i blekk, hvit tekst og en ring på 2 px i oransje, 2 av 3 i den hvite pillen med kant i blekk uten ring, og 1 og 0 av 3 som tekst uten pille
- **Ville feilet hvis:** luften, hjørnene eller avstanden i stegkortene var andre, eller en styrke ble vist på en annen måte enn regelen, også om en annen regel i stilarket overstyrte den

**Avhenger av:** 8.29, 2.17. **Én økt:** ja.

*Lagt til 2026-11-14:* 8.31 er squash-flettet med PR #159 i `167640bd` kl. 23:51, låst til head-en `c45cbb7c`, etter tillegg 4 i `docs/ai-prompts/2026-11-14.md`, uten nytt ja. CI var grønn i alle jobbene (run 43649592034). Alle testene besto uten endring i appen, og spørsmålene 1–7 i spesifikasjonen er bygget etter forslaget. VG8 og VG4 fra 8.29 er lukket i `issues.md`.

### Story 8.32: Halvfet skrift og strek forklares, og de to tabellene merker likt

*Lagt til 2026-12-04, etter gruppens svar 03.12 kl. 22:40 (instruksjonen kl. 22:42, i `docs/ai-prompts/2026-12-04.md`). Rådet anbefalte det.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-32-halvfet-og-strek.md`.

Som **bruker som ser på tabellen** vil jeg vite hva halvfet skrift og streken til venstre betyr, og se det samme merket i tabellen i børsometeret, så jeg ikke må gjette hvorfor noen rader ser annerledes ut.

**Oppfyller:** gruppens svar 03.12 kl. 22:40, designreglene §3 · **Berører:** FR-101 og FR-106, som ikke er endret · **Begrenses av:** regel 22, AD-8, ingen ny migrasjon, ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- «Slik leser du tabellen» på oversikten har linja «Halvfet og strek» rett etter «Signalstyrke»: «Aksjen skilte seg ut, med 2 eller 3 av 3. Raden står slik også når du sorterer tabellen.» Tallene følger terskelen og antallet sjekker, og symbolet er en liten rad med strek og halvfet skrift, skjult for skjermlesere
- Tabellen i børsometeret merker de samme radene som tabellen på oversikten i demoen: siste børsdag og i en periode halvfet og lys strek ved 2 av 3 og halvfet og oransje strek ved 3 av 3, og en annen dag bare streken ved 3 av 3 siste børsdag. Unntaket er en aksje uten kurs siste børsdag, som kan være merket på oversikten og ikke i børsometeret (gruppens svar 04.12 kl. 18:26), og en test låser det
- Radene i tabellen i børsometeret er like høye som før, og «Rammen» sier at tabellen under viser de samme aksjene med halvfet skrift og strek
- **Ville feilet hvis:** linja manglet, sto et annet sted eller hadde «2 eller 3» fast i malen, symbolet manglet streken, halvfet skrift eller `aria-hidden`, tabellen i børsometeret bare hadde strek ved 3 av 3, eller radene der ble 66 px høye

**Avhenger av:** 8.0c, 8.17a, 8.20b, 9.31. **Én økt:** ja.

*Lagt til 2026-12-04:* 8.32 er flettet. PR #192 er squash-flettet i `cba8176d` 04.12 kl. 19:09, låst til head-en `459662f2` (main flettet inn i grenen etter at 9.31 var flettet), etter instruksjonen 03.12 kl. 22:42 og beskjedene 04.12 kl. 18:21 og 18:26 i `docs/ai-prompts/2026-12-04.md`. CI var grønn i alle fire jobbene (run 47392965535), med 6969 bestått og 101 hoppet over i jobben `pytest`. Etter gruppens svar 04.12 kl. 18:26 står bildene i `docs/skjermene/` til siden tas samlet, begge setningene i «Rammen» står, og en aksje uten kurs siste børsdag er et kjent unntak, låst av en test. Gjennomgangen med fire roller hadde 3 på middels, som gruppen svarte på. Ingen migrering. Storyen ble bygget av en egen byggeagent etter spesifikasjonen, på en gren oppå grenen for 9.31.

### Story 8.33: «Angre» ved hver aksje som står som «Fjernes ved hentingen»

*Lagt til 2026-12-05, etter gruppens svar 05.12 kl. 15:40 (instruksjonen kl. 20:09, i `docs/ai-prompts/2026-12-05.md`). Rådet anbefalte det.* Bakgrunnen er U144 i `docs/ux-logg.md`, fra brukertest 2. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-33-angre-ved-hver-som-fjernes.md`. Storyen går foran storyen om aksjene som venter.

Som **bruker som har satt en aksje til å fjernes** vil jeg kunne angre det ved aksjen der den står som «Fjernes ved hentingen», også når aksjen ikke er en jeg har lagt til selv, så jeg ikke mister en aksje fordi knappen mangler.

**Oppfyller:** gruppens svar 05.12 kl. 15:40, U144 · **Berører:** FR-412, som ikke er endret · **Begrenses av:** AD-3, regel 22, AD-8, ingen ny migrasjon, ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- I kortene per bransje under «Følg flere aksjer» i Min liste har hver aksje som står som «Fjernes ved hentingen», knappen «Angre» etter statusen, også en aksje som ikke er egen: et skjema til `/angre` med id-en til ønsket, og en liten knapp med `aria-label="Angre at <navn> fjernes"`
- Et trykk sletter ønsket, aksjen står med «Bytt ut» som før, ingenting skrives i `aksje`, `kurs` eller `vurdering`, og brukeren kommer tilbake til kortene (`/min-liste#folg-flere`). Fjernes aksjen som halvdelen av et bytte, angres hele byttet
- En aksje som ikke fjernes, har ikke knappen. Avvisningen ved taket på 18 vises som før, på «Følg en aksje», og ønsket står
- Radene i «Dine egne aksjer» på oversikten er som før, og demoen virker likt
- **Ville feilet hvis:** en aksje som ikke er egen, sto som «Fjernes» uten «Angre», knappen pekte på et annet ønske, en aksje som ikke fjernes, fikk knappen, trykket ga 19 aksjer, eller skjemaet i «Dine egne aksjer» ble endret

**Avhenger av:** 2.12, 8.26, 8.28, 9.27. **Én økt:** ja.

*Lagt til 2026-12-06:* 8.33 er flettet. PR #195 er squash-flettet i `34fd1ce1` 06.12 kl. 00:31, låst til head-en `68992544`, etter instruksjonen 05.12 kl. 20:09 og gruppens svar kl. 21:55 i `docs/ai-prompts/2026-12-05.md`. CI var grønn i alle fire jobbene (run 47581973284), med 7000 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen med fire roller hadde 1 på middels (GT1), som gruppen svarte på: teksten i avvisningen ved taket er rettet her, og «Angre alle» blir en egen story, der GT2, GT3, GT4 og AK1 også tas. Bildene i `docs/appen/` står uten å være tatt på nytt, etter gruppens svar. Ingen migrering. Storyen ble bygget av en egen byggeagent etter spesifikasjonen.

### Story 8.34: En aksje som venter på henting, får en aksjeside, og tallene teller bare det som er målt

*Lagt til 2026-12-06, etter gruppens svar 05.12 kl. 14:16 og 15:10 og 06.12 kl. 18:00, 22:52 og 23:56 (svaret kl. 18:00 står i `docs/ai-prompts/2026-12-06.md`; de to bestillingene om siden og overskriften var ikke ført i dagsfila da storyen ble skrevet, og føres der av økta som bestilte bygget). Rådet anbefalte svarene.* Bakgrunnen er gruppens funn 05.12 kl. 13:56 og 15:03 og 06.12 kl. 13:35, etter brukertest 2. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-34-aksjer-som-venter.md`. De tre bestillingene bygges i én story, med én spesifikasjon, én gjennomgang og én fletting (svaret 05.12 kl. 15:10).

Som **bruker som har trykket «Følg» på en aksje** vil jeg kunne åpne siden for aksjen mens den venter på hentingen, og se tall øverst som bare teller aksjene som faktisk ble målt, så jeg ikke møter «Not Found» eller tall som spriker.

**Oppfyller:** gruppens svar 05.12 kl. 14:16 og 15:10 og 06.12 kl. 18:00, 22:52 og 23:56, ønsket 07.12 kl. 00:50 og svarene kl. 01:25 og 01:35 om overskriften i Min liste og teksten om full liste, og svarene 07.12 kl. 08:45 på funnene fra gjennomgangen · **Berører:** FR-101 og FR-204, som er endret (`prd-endringslogg.md`), og FR-412, som ikke er endret · **Begrenses av:** AD-3, AD-10, regel 22, AD-8, ingen ny migrasjon, ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- `/aksje/<symbol>` for en aksje som venter på hentingen etter «Følg», svarer 200 med navnet, tickeren, bransjen, «Venter på henting» og tiden kursene tidligst kommer, uten kursgraf og sjekker. Demoen sier at den ikke henter. Et symbol som verken er i lista eller venter, gir 404, også etter «Angre», i demoen og i den ekte versjonen
- Navnet er en lenke til siden i raden på oversikten, på oversikten med «Min liste», i Min liste, i «Dine egne aksjer» og i setningen på «Følg en aksje», og hver lenke svarer 200
- Overskriften på oversikten teller aksjene som ble målt den dagen, og bare dem av de som skilte seg ut. Det er samme telling som «N av M gikk bedre enn indeksen», også med «Vis dagen», der begge teller aksjene i lista den dagen (gruppens svar 07.12 kl. 08:45): i demoen «7 av 14 aksjer skilte seg ut fredag». Har tabellen flere aksjer, sier en linje under hvorfor, med grunnene som ikke er 0: «Tabellen har 16 aksjer. 2 har ikke tall fredag: 1 venter på henting, 1 mangler kurs.» (svaret 07.12 kl. 08:45; før «Appen følger 16.»). Er alt målt, står ikke linja
- Overskriften, linja under og forklaringslinja bruker samme dag, tabellens siste, og en aksje som henger etter, telles som «mangler kurs» (gruppens svar 07.12 kl. 08:45)
- Den vanlige aksjesiden for en aksje som er tatt ut med kurser og følges på nytt, sier med én setning øverst at aksjen venter (gruppens svar 07.12 kl. 08:45)
- Overskriften «Aksjene» over tabellen står uten antallet, og knappene «Alle» og «Min liste» har tallene sine som før
- Overskriften i Min liste handler om Min liste, også med «Alle»: «3 av 5 i Min liste skilte seg ut fredag», og teller bare de merkede som ble målt (gruppens ønske 07.12 kl. 00:50)
- Teksten om full liste er «Appen følger 18 aksjer, som er taket. Fjern en under «Dine egne aksjer», eller bytt ut en i Min liste, for å følge en annen.» i begge versjonene, med tallet fra `TAK` (gruppens svar 07.12 kl. 01:25 og 01:35, og kl. 08:45 om «Bytt ut»)
- Demoen med 18 aksjer (gruppens svar 07.12 kl. 01:12 og 01:25) er flyttet til story 8.35, og ringen i omvisningen (ønsket 07.12 kl. 00:50) til den nye omvisningen
- Er lista nå og lista etter neste henting ulike, står «følger 18 nå, 14 etter neste henting» både i «Dine egne aksjer» og i «Følg flere aksjer», med samme tall. Er de like, står «N av 18» som før. Med én egen står «1 egen» (gruppens svar 07.12 kl. 08:45)
- Siden skriver ingenting i basen
- **Ville feilet hvis:** siden ga 404 for en aksje som venter, navnet sto uten lenke, et ukjent symbol fikk en side, overskriften talte dem som venter eller mangler kurs, forklaringslinja sto når alt var målt, eller oversikten og Min liste viste ulike tall for samme tilstand

**Avhenger av:** 2.12, 8.26, 8.33, 9.27, 9.28. **Én økt:** ja.

*Lagt til 2026-12-07:* story 8.34 er flettet. PR #198 er squash-flettet i `bdb68971` mandag 07.12 kl. 11:44, låst til head-en `d188e29b` (main flettet inn i grenen), etter instruksjonene 06.12 kl. 22:14, 22:15 og 22:54 i `docs/ai-prompts/2026-12-06.md` og beskjedene og svarene 07.12 i `docs/ai-prompts/2026-12-07.md`, sist gruppens svar kl. 08:45 på de seks spørsmålene på middels. CI var grønn i alle fire jobbene (run 47801403209). En aksje som venter på henting, har en aksjeside og lenke på navnet. Overskriften på oversikten og i Min liste teller bare aksjene som ble målt tabellens siste dag, samme mengde som hovedindeksen, også med «Vis dagen», og en forklaringslinje («Tabellen har 16 aksjer. 2 har ikke tall fredag: …») står bare når tallene er ulike. «Aksjene» har ikke lenger et tall, og «Dine egne aksjer» sier «appen følger 15 nå, 16 etter neste henting» når lista endres ved hentingen. Gjennomgangen med fire roller hadde 1 høyt funn, 7 på middels og 13 lave: det høye og fem på middels er rettet, og AK1 og AK2 står etter gruppens svar. Ingen migrering. Bildene i `docs/appen/` er ikke tatt på nytt (gruppens svar 07.12 kl. 01:13 og 08:45), og de nye tekstene er prøvd gjennom testene, ikke sett i en nettleser. Demoen med 18 aksjer er story 8.35. Storyen ble bygget av egne byggeagenter etter spesifikasjonen.

### Story 8.35: Demoen starter med 18 aksjer, alle med kurser og signal

*Lagt til 2026-12-07, etter gruppens svar 07.12 kl. 01:12 og 01:25, som rådet anbefalte, og delingen av 8.34 samme natt.* Storyen er ikke bygget og står i backlog. Vurderingen av hva den berører, står i `_bmad-output/implementation-artifacts/spec-8-34-aksjer-som-venter.md`, «Demoen med 18 aksjer». Storyen får egen spesifikasjon når gruppen har svart på de tre spørsmålene som stopper den:

1. **Hvilke 18?** De tre egne i svaret (Havrand Shipping, Matfjord Merkevarer og Havlys Kraft) gir 17, fordi Matfjord alt er en av de 15.
   *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* Breivik Kraft er den 18., fordi Matfjord alt er blant de 15.
2. **Hva skal siden si om en tekst som ikke er laget av KI?** En tekst skrevet for hånd ville stått som «Laget av KI», med modellens navn.
   *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* håndskrevne eksempeltekster merkes «Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av KI.», ikke «Laget av KI».
3. **Er det greit at demoindeksen ikke regner med de tre egne?** Tre aksjer til endrer demoindeksen bak de 13 KI-tekstene som finnes, og teksten om dagen.
   *Svar 07.12 kl. 08:45 (gruppens svar, rådet anbefalte det):* ja: demoindeksen regnes fra de 15, så de 13 eksempeltekstene står.

*Lagt til 2026-12-07 kl. 09:06:* de tre spørsmålene er svart på, så storyen stoppes ikke lenger av dem. Den bygges rett etter at 8.34 er flettet (gruppens svar 07.12 kl. 08:45), med egen spesifikasjon. 8.34 flettes først, med forklaringslinja synlig i demoen til 8.35 er bygget.

*Lagt til 2026-12-07 kl. 14:01:* storyen er bygget på grenen `story-8-35-demoen-med-18`, etter 8.34 (`bdb68971`), og står til gjennomgang. Spesifikasjonen er `_bmad-output/implementation-artifacts/spec-8-35-demoen-med-18-aksjer.md`. To spørsmål på middels står åpne der til gruppen har svart (regel 25): Varde Systemer har kurser, men ikke signal (30 av 51 dager), så 17 av de 18 har signal, og hjelpen og omvisningen sier «merket «Laget av KI»» også ved tekstene som er skrevet for hånd. Demoindeksen regnes av de 15 med Matfjord Merkevarer, som har fått kurser; grunnlaget for de 13 tekstene er likt. Bildene er ikke tatt på nytt (gruppens svar 07.12 kl. 01:13 og 08:45).

*Lagt til 2026-12-08 kl. 00:30, etter gruppens svar 07.12 kl. 20:55, 21:00 og 23:17, som rådet anbefalte:* de to spørsmålene på middels er svart på, og spørsmål 12, som fulgte av svaret på spørsmål 2, også. «Følg en aksje» viser søket, filteret, sorteringen og lista også når lista er full, i begge versjonene, med teksten om full liste øverst og «Lista er full» ved hver rad der «Følg» sto; linja om at «Følg en aksje» sier at lista er full, i kontrollen under gjelder slik. Et bytte fra Min liste går som før. I demoen sier hjelpen bak «?» ved «Børsdagen kort fortalt» og «Signalet forklart», og steget «Børsdagen kort fortalt» i omvisningen, at noen av tekstene er skrevet for hånd. Gjennomgangen med fire roller 08.12 ga 0 høye, 2 på middels og 11 lave; de to på middels er rettet, og ingen spørsmål på middels står åpne. Fire lave spørsmål står i spesifikasjonen med forslag.

Som **bruker som prøver demoen** vil jeg at demoen starter med en full liste der alle aksjene har kurser og signal, så tallene øverst er like overalt, og forklaringslinja først kommer når jeg selv endrer lista.

**Oppfyller:** gruppens svar 07.12 kl. 01:12, 01:25 og 08:45 · **Berører:** FR-411 · **Begrenses av:** regel 16 (ingen kurser fra kildene), ingen modell kjøres, ingen API-kall

**Kontroll — hva testen ser etter:**
- Demoen har 18 aksjer med kurser og signal, ingen venter og ingen mangler kurs fra start, og overskriften sier «x av 18» uten forklaringslinje. De 18 er de 15, Havrand Shipping, Havlys Kraft og Breivik Kraft
- En eksempeltekst skrevet for hånd er merket «Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av KI.», og aldri «Laget av KI»
- Demoindeksen regnes fra de 15, og de 13 eksempeltekstene som finnes, står
- Forklaringslinja kommer når lista endres i demoen
- «Følg en aksje» sier at lista er full
- **Ville feilet hvis:** demoen startet med en aksje uten kurs eller en som venter, eller forklaringslinja sto fra start

**Avhenger av:** 8.34, 3.4, 3.4b, 10.6, 10.16. **Én økt:** nei.

*Lagt til 2026-12-08:* story 8.35 er flettet. PR #201 er squash-flettet i `570bfe7a` tirsdag 08.12 kl. 11:29, låst til head-en `a6a165a7` (main flettet inn i grenen), etter gruppens svar 07.12 kl. 01:12, 01:25, 08:45, 20:55, 21:00 og 23:17 og 08.12 kl. 11:00, i `docs/ai-prompts/2026-12-07.md` og `2026-12-08.md`. CI var grønn i alle fire jobbene (run 48038099256). Demoen starter med 18 aksjer: de 15, der Matfjord Merkevarer har fått kurser, og tre egne, Havrand Shipping, Havlys Kraft og Breivik Kraft. 17 av 18 har signal; Varde Systemer står som eksempelet på for kort historikk. Demoindeksen regnes av de 15, så de 13 eksempeltekstene fra modellen står, og de fem som er skrevet for hånd, er merket «Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av KI.» «Følg en aksje» viser søk, filter, sortering og lista også når lista er full, i begge versjonene, med «Lista er full» ved hver rad og teksten om full liste øverst. Gjennomgangen med fire roller hadde ingen høye funn, 2 på middels og 11 lave; de to på middels og seks lave er rettet. macOS-jobben i CI feilet på hver kjøring av grenen fordi steget «Start demoen på Mac» sendte `curl` rett inn i `grep -q` med pipefail, og forsiden med 18 aksjer var blitt større enn røret holder på Mac; demoen startet og svarte 200. Steget henter nå forsiden til en fil, med en test som feilet før rettingen, og svarte etter 8 sekunder i den grønne kjøringen. Lokalt er bare storyens tester og de berørte filene kjørt etter svarene 07.12 kl. 20:55; hele settet er kjørt i CI. Bildene i `docs/appen/` er ikke tatt på nytt, og sidene er sett i en nettleser bare for oversikten og én aksjeside ved 1280 px og ett utsnitt ved 390 px. Storyen ble bygget av byggeagenter, og rettingen i CI i vinduet.

### Story 8.36: Hoppene lander ved «Aksjene» med knappene synlige

*Lagt til 2026-12-07, etter gruppens svar 05.12 kl. 15:30 og 23:23 (instruksjonen 06.12 kl. 22:16, i `docs/ai-prompts/2026-12-06.md`) og svaret 07.12 kl. 08:45 om at storyen startes nå. Rådet anbefalte det.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-36-hoppene.md`, med lista over alle hoppene. Nummeret 8.35 er demoen med 18 aksjer, og 8.37 er satt av til notatene.

Som **bruker som bytter mellom «Alle» og «Min liste», sorterer eller velger en periode** vil jeg at siden blir stående slik at knappen jeg trykket på, fortsatt synes, så jeg kan bytte tilbake uten å rulle opp.

**Oppfyller:** gruppens svar 05.12 kl. 15:30 og 23:23 · **Berører:** FR-101, FR-102 og FR-109, som ikke er endret · **Begrenses av:** AD-3, regel 22, AD-8, ingen ny migrasjon, ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- På oversikten går «Alle» og «Min liste» over tabellen til `#aksjetoppen`, som står ved overskriften «Aksjene» og knappene. I nettleseren, ved 1280 og 390 px, står overskriften og begge knappene i vinduet etter hoppet, med toppen av tabellen under
- Kolonnenavnene som sorterer, «Standard rekkefølge» og stjernen som tar raden bort, lander på samme sted, på oversikten og i Min liste
- I Min liste står «Alle / Min liste» rett over tabellen, etter periodevalget, og ikke ved overskriften øverst. Uten merkede aksjer står knappene over «Ingen aksjer i Min liste ennå»
- Omvisningens steg «Aksjene dine» har knappene og tabellen i samme ring
- Hvert anker i en lenke, et skjema eller en omdirigering peker på en id som finnes på siden det går til, og periodeknappene, bryterne, månedspilene og stjernen står i vinduet etter hoppet
- **Ville feilet hvis:** knappene sto over kanten av vinduet etter hoppet, et anker pekte på en id som ikke finnes, «Alle / Min liste» sto ved overskriften i Min liste, eller ringen i omvisningen bare gikk rundt tabellen

**Avhenger av:** 8.3, 8.15, 8.23, 8.26, 8.34. **Én økt:** ja.

*Lagt til 2026-12-07:* story 8.36 er flettet. PR #200 er squash-flettet i `688775b2` mandag 07.12 kl. 21:29, låst til head-en `539de7d0` (main flettet inn i grenen), etter instruksjonen 06.12 kl. 22:16 i `docs/ai-prompts/2026-12-06.md` og gruppens svar 07.12 kl. 16:07 og 18:15 i `docs/ai-prompts/2026-12-07.md`. CI var grønn i alle fire jobbene (run 47910373460). «Alle», «Min liste», kolonnenavnene som sorterer, «Standard rekkefølge» og stjernen som tar raden bort, lander ved overskriften «Aksjene» med knappene synlige, i bredt og smalt vindu. I Min liste står «Alle» og «Min liste» rett over tabellen, ved en ny overskrift «Aksjene», og omvisningens steg «Aksjene dine» har én ring rundt overskriften, knappene og tabellen. Gjennomgangen med fire roller hadde ingen høye funn, 2 på middels og 13 lave. AK1 (sorteringen på smal skjerm) står som kjent begrensning, U152 i `docs/ux-logg.md`, og AK2 (knappene på et notat lenger ned) som U153, med et krav i 8.37b; begge etter gruppens svar. Ti lave er rettet. På grenen før flettingen: storyfila 76 bestått, dokumenttestene 3621 bestått og 7 hoppet over, og hele settet 7297 bestått og 24 hoppet over på `445ff987`, før de to siste commitene, som bare endret dokumenter. Bildene i `docs/appen/` er ikke tatt på nytt. Storyen ble bygget av en egen byggeagent.

### Story 8.37a: Tenkt kjøp og salg tas bort

*Lagt til 2026-12-07, etter instruksjonen kl. 00:44 og gruppens svar kl. 00:48 og 10:49. Rådet anbefalte svarene.* Ombyggingen av notatene er delt i 8.37a, 8.37b og 8.37c etter gruppens svar kl. 10:49 på spørsmål 20 i spesifikasjonen, `_bmad-output/implementation-artifacts/spec-8-37-ombyggingen-av-notatene.md`, som gjelder alle tre. Bakgrunnen er U145 i `docs/ux-logg.md`, fra brukertest 2. Numrene 8.34, 8.35 og 8.36 er i bruk på andre grener. 8.37a kan flettes så snart den er klar.

Som **bruker som skriver notater** vil jeg ikke ha knapper for tenkt kjøp og tenkt salg, så notatene bare er det jeg skriver og det som skjedde etterpå.

**Oppfyller:** gruppens svar 05.12 kl. 15:54 og 07.12 kl. 10:49 (spørsmål 3, 13, 17 og 18), U145 · **Berører:** FR-209, som står som tatt bort, og FR-208, med Endret-linjer i `prd-endringslogg.md` · **Begrenses av:** AD-3, AD-8, NFR-06, regel 22, ingen migrering, ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- Ingen side har «Noter et tenkt kjøp», «Noter et tenkt salg», «Tenkt kjøp», «Kjøpsdag», «Salgsdag» eller «venter på sluttkursen», og de to rutene for kjøp og salg gir 404
- En aksje fjernes eller byttes ut uten spørsmålet og avsnittet om et åpent tenkt kjøp
- Teksten under «Notater» i Innstillinger nevner ikke tenkt kjøp eller salg
- Notatene, «Etterpå» for aksjen og hovedindeksen, signalet de to dagene og «Slett» med spørsmålet er som før
- Tabellen `tenkt_kjoep`, radene og triggeren i 0012 står urørt, og ingen kode leser eller skriver tabellen. Ingen ny migrasjonsfil
- **Ville feilet hvis:** en knapp, en tekst eller en rute for tenkt kjøp sto igjen, en aksje med et gammelt kjøp i basen fortsatt ga spørsmålet før den fjernes, et notat med et gammelt kjøp ikke kunne vises eller slettes, eller en migrasjon var lagt til

**Avhenger av:** 8.21, 8.24, 8.27, 9.18, 9.22. **Én økt:** ja.

*Lagt til 2026-12-08:* story 8.37a er flettet. PR #202 er squash-flettet i `3a1da493` tirsdag 08.12 kl. 12:11, låst til head-en `e443a951` (main med 8.36 og 8.35 flettet inn i grenen), etter instruksjonen 07.12 kl. 00:44 og gruppens svar 07.12 kl. 10:49 og 22:29 og 08.12 kl. 11:58, i `docs/ai-prompts/2026-12-07.md` og `2026-12-08.md`. CI var grønn i alle fire jobbene (run 48045034454). Tenkt kjøp og tenkt salg er tatt bort fra sidene: knappene, delen under «Etterpå», de to rutene (som nå gir 404) og siden som spurte før en aksje med et åpent kjøp ble fjernet. «Slett» heter bare «Slett». Ingen migrering: tabellen `tenkt_kjoep` og radene står, og ingen kode leser dem. Regelen i basen fra 0012 sletter fortsatt et gammelt kjøp når notatet slettes; det står til 8.37b, der 0017 fjerner regelen (gruppens svar kl. 22:29). FR-209 står som tatt bort i PRD-en, med den gamle teksten i endringsloggen. Gjennomgangen med fire roller hadde ingen funn på høy eller middels og 7 lave: fire er rettet, to står etter gruppens svar kl. 11:58, og ett tas i 8.37b. Lokalt er bare storyens tester og de berørte filene kjørt; hele settet er kjørt i CI. Bildene av notatene i `docs/appen/` viser dem slik de var og tas samlet etter 8.37c. Sidene er ikke sett i en nettleser. Storyen ble bygget av byggeagenter.

### Story 8.37b: Notatkortet, med migreringen

*Lagt til 2026-12-07, etter gruppens svar kl. 10:49.* Del to av ombyggingen av notatene, med samme spesifikasjon som 8.37a. Bakgrunnen er U146 i `docs/ux-logg.md`. **Ikke bygget.** Delen har en migrering: gruppen får beskjed før flettingen, tar selv kopien av basen og starter den ekte versjonen på nytt samme dag, før kl. 22:15, og delen flettes på dagtid, bare etter at gruppen har sagt at de er ved maskinen (svaret på spørsmål 4).

Som **bruker som skriver ned hva jeg tenker om en aksje** vil jeg ha ett kort per aksje der jeg kan legge til en linje senere, og se signalet den dagen jeg skrev og signalet nå, så jeg kan komme tilbake og se hva som skjedde etterpå.

**Oppfyller:** gruppens svar 03.12 kl. 22:38–22:41, 05.12 kl. 15:52 og 23:24, og 07.12 kl. 00:48 og 10:49, U146 · **Berører:** FR-208, som endres ved byggingen · **Begrenses av:** AD-3, AD-7, AD-8, NFR-06, regel 22, en ny migrasjon (0017), ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- Skjemaet for et nytt notat har «Lagre notatet» og «Lagre og følg med», på aksjesiden og i panelet. «Lagre og følg med» lagrer notatet og gir aksjen stjerne i Min liste i samme transaksjon
- Notatene på samme aksje står i ett kort, i rekkefølgen notatet, linjene, «Etterpå», «Signalet nå:», «Legg til» og «Slett». «Legg til» gir en ny linje med dato, teksten i det første notatet er uendret, og «Etterpå» regnes fra det første notatet
- Ved hver linje står signalet som er lagret for dagen, med merkene fra «Signalet dag for dag». Signalet leses og regnes aldri
- «Slett» spør først og sletter notatet med linjene
- Migreringen: notater på samme aksje slås sammen, det eldste blir kortets første og de senere linjer; hver tekst, dato og hvert tidspunkt fra `notat` finnes nøyaktig én gang etterpå, og `tenkt_kjoep` har like mange rader. Prøvd på en oppdiktet base i `tmp_path`, aldri mot `data/db/ose.db`
- **Ville feilet hvis:** «Lagre og følg med» lagret notatet uten stjernen, en linje endret den første teksten eller dagen «Etterpå» regnes fra, signalet ble regnet av kursene, «Slett» lot linjene stå, eller migreringen mistet et notat eller slettet et tenkt kjøp

**Avhenger av:** 8.37a, 8.3, 2.17. **Én økt:** nei.

*Lagt til 2026-12-08:* bygget på grenen `story-8-37b-notatkortet`, med testene i `tests/test_notatkortet_8_37b.py` og migreringen `src/migrasjoner/0017_notatlinje.sql`. Det som ble gjort, står i spesifikasjonen, «8.37b: det som ble gjort». Delen er ikke flettet: den venter på gjennomgangen, prøvekjøringen mot en kopi av basen (spørsmål 5) og gruppens ja før flettingen (spørsmål 4).

*Lagt til 2026-12-08:* story 8.37b er flettet. PR #203 er squash-flettet i `38c69e69` tirsdag 08.12 kl. 16:04, låst til head-en `0fae9f4e`, etter gruppens ja kl. 16:02 og svarene 07.12 kl. 10:49, 18:15 og 22:29 og 08.12 kl. 15:27 og 15:45, i `docs/ai-prompts/2026-12-07.md` og `2026-12-08.md`. CI var grønn i alle fire jobbene (run 48084397823). Notatene er ett kort per aksje: det første notatet, linjene som er lagt til med «Legg til» i den rekkefølgen de ble skrevet, «Etterpå» fra det første notatet, «Signalet nå:», og «Slett» som sletter kortet med linjene. Skjemaet har «Lagre notatet» og «Lagre og følg med», som også gir aksjen stjerne. Et trykk med lik tekst og dag som kortets nyeste lagrer ingenting. Migreringen `0017_notatlinje.sql` fjerner regelen som slettet et gammelt tenkt kjøp med notatet, lager tabellen for linjene, lar notatet med lavest dato per aksje stå og flytter de andre til linjer, og holder på ett kort per aksje; tabellen `tenkt_kjoep` og radene røres ikke. Prøvekjøringen 08.12 kl. 15:54 mot en midlertidig kopi av gruppens kopi av basen ga 3 notater på 3 aksjer før og 3 kort uten linjer etter, like mange tegn i tekstene, ingen rader med tenkt kjøp, og integritetssjekken ok; kopien hadde samme sha256 før og etter. Gjennomgangen med fire roller hadde ingen høye funn, 4 på middels og 9 lave: ti er rettet, to av dem på middels etter gruppens svar kl. 15:27, og tre lave står etter samme svar. Den ekte basen er ikke migrert ennå: den ekte versjonen startes ikke på nytt 08.12, fordi kveldsjobben kjører commiten main hadde ved midnatt og eldre kode ikke åpner en base som er migrert av nyere (gruppens svar kl. 15:45, som retter svaret 07.12 kl. 10:49). Gruppen tar en fersk kopi og starter på nytt onsdag 09.12 på dagtid, før kl. 22:15. Lokalt er bare storyens tester og de berørte filene kjørt; hele settet er kjørt i CI. Bildene i `docs/appen/` tas samlet etter 8.37c, og sidene er ikke prøvd for hånd i en nettleser. Storyen ble bygget av byggeagenter.

### Story 8.37c: Omvisningen om notatene

*Lagt til 2026-12-07, etter gruppens svar kl. 10:49.* Del tre av ombyggingen av notatene, med samme spesifikasjon som 8.37a. **Ikke bygget, og venter på gruppen:** svaret kl. 10:49 sier at omvisningen har 29 steg i demoen og 28 i den ekte, og at steget «Notatene» i Min liste er slått sammen med «Mine notater». Koden på origin/main har 26 steg i begge og har steget (spørsmål 22 i spesifikasjonen).

Som **ny bruker som spiller av omvisningen** vil jeg at steget om notatene åpner panelet og sier hva notatene er til, så jeg ser hvor de står.

**Oppfyller:** gruppens svar 05.12 kl. 23:30 og 07.12 kl. 00:48 og 10:49 · **Berører:** FR-109, som ikke er lest mot endringen ennå · **Begrenses av:** AD-8, NFR-06, ingen migrering, ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- Steget «Mine notater» åpner panelet fra 1056 px, ringen står rundt panelet, og etter steget står panelet som før steget
- Stegene om notatene har tekstene gruppen ga, når spørsmål 22 er besvart
- Med bryteren «Notater» av er stegene om notatene borte
- **Ville feilet hvis:** steget lot panelet stå åpent etter omvisningen, ringen sto rundt knappen på en bred skjerm, eller et steg om notatene sto igjen med bryteren av

**Avhenger av:** 8.37b, 8.25, 8.26, 8.27, og svaret på spørsmål 22. **Én økt:** ja.

*Lagt til 2026-12-08 (beskjeden kl. 16:15, delene 1–6 og 10b, og gruppens svar kl. 16:55, 17:44 og 21:43):* spørsmål 22 er løst: de sju delene er den nye omvisningen og erstatter G10 og G11. Storyen er nå en ombygging av hele omvisningen, med 29 steg i demoen og 28 i den ekte, knappen «Omvisning» i stedet for «Vis meg rundt», «Spill av omvisningen» og tilbudet, boksen «Slik leser du signalet» på oversikten og Retning sortert Positiv, Blandet, Negativ, Ingen. Den har derfor egen spesifikasjon, `_bmad-output/implementation-artifacts/spec-8-37c-omvisningen.md`, skrevet på grenen `story-8-37c-omvisningen`. Kontrollen over er erstattet av akseptkriteriene og testplanen der. Ingenting er bygget: storyen venter på gruppens svar på spørsmålene på middels og høyt (regel 25); de lave bygges etter den stående regelen 08.12 kl. 21:43. Avhenger også av 8.41 (flettet).

*Lagt til 2026-12-09:* gruppen svarte 08.12 kl. 22:20 på spørsmålene på middels og høyt, og storyen bygges i to PR-er. PR 1 (steg 1–21, knappen «Omvisning», «Slik leser du signalet» og rekkefølgen for Retning) er bygget på grenen `story-8-37c-omvisningen` og åpnet som utkast. PR 2 (steg 22–29) er bygget på grenen `story-8-37c-2-omvisningen-resten` og åpnet som utkast med PR 1 som base. Ingen av dem er flettet.

*Lagt til 2026-12-09:* story 8.37c er flettet. PR #205 (steg 1–21) er squash-flettet i `382d8b30` onsdag 09.12 kl. 17:00, låst til head-en `a09a3b75`, og PR #206 (steg 22–29) i `737d151f` kl. 19:07, låst til head-en `ca0172f0`, etter gruppens svar 08.12 kl. 16:15 (delene), 16:55, 17:44, 21:43 (stående regel) og 22:20, og 09.12 kl. 01:35 (G1–G20), 11:12 (R1–R6), 11:20 (steg 14), 17:00 («lest, flett») og 18:42 (macOS-køen), i `docs/ai-prompts/2026-12-08.md` og `2026-12-09.md`. CI på head-en til PR #205 var grønn i alle fire jobbene (run 48280324850); i kjøringen på main etter flettingen (run 48343456021) ble macOS-jobben avbrutt i kø uten steg, og den var grønn da den ble kjørt på nytt. For PR #206 ble basen satt til main, og main ble flettet inn i `ca0172f0`; konfliktene etter squashingen av PR 1 ble løst med PR 2 sine filer, så treet er PR 2-head `29908790` pluss dagsfila. CI var grønn i alle fire jobbene (run 48343568988, forsøk 6), etter at macOS-jobben var avbrutt fem ganger etter om lag 15 minutter i kø uten steg (ført i spesifikasjonen for 9.33). Omvisningen har 29 steg i demoen og 28 i den ekte, med knappen «Omvisning» i stripa i stedet for «Vis meg rundt», «Spill av omvisningen» og tilbudet. Den åpner seg selv første gang oversikten åpnes, men står ikke på en side uten aksjer. Boksen på oversikten heter «Slik leser du signalet», og Retning sorteres Positiv, Blandet, Negativ, Ingen og Ukjent sist. Ingen migrering. Gjennomgangene med fire roller på Opus, som bare leste, ga 67 funn i PR 1 (G1 og G2 høye), 52 i PR 2 og 34 i rettingene. G1–G20 og R1–R6 er bygget etter gruppens svar, og de lave etter den stående regelen 08.12 kl. 21:43; G17 er utsatt som U155 i `docs/ux-logg.md`. Etter R1–R6 er ikke en ny full runde tatt. Lokalt er storyens tester og de berørte filene kjørt, én pytest om gangen; hele settet er kjørt i CI. Den ekte versjonen ble startet på nytt 09.12 etter kopien `ose-foer-8-37b-2026-12-09.db`, og webserveren migrerte basen til versjon 17 (`0017_notatlinje.sql` fra 8.37b); omvisningen virker der (gruppen 09.12 kl. 19:32). Bildene i `docs/appen/` er ikke tatt på nytt. Storyen ble bygget av byggeagenter på Opus.

### Story 8.41: Tilbake-lenken sier hvor man kom fra

*Lagt til 2026-12-08, etter gruppens svar kl. 16:55, steg 2 (i `docs/ai-prompts/2026-12-08.md`). Rådet anbefalte det.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-41-tilbake-lenken.md`. Numrene 8.38, 8.39 og 8.40 er lovet bort i dagsfilene og har ikke innlegg her ennå. Storyen bygges og flettes før 8.37c, som viser lenken i omvisningen. Svaret møtte to tidligere svar, teksten uten pil fra 8.0d (13.10) og standardrekkefølgen fra svar 3 i 8.15 (15.10), og de sto som spørsmål 1 og 2 i spesifikasjonen, sammen med spørsmål 3 om hva notatene betyr som vei inn. *Lagt til 2026-12-08:* gruppen svarte kl. 17:44 på spørsmål 1–10, alle som foreslått, og storyen er bygget på grenen `story-8-41-tilbake-lenken`, med PR #204 som utkast. Den er ikke flettet, og gjennomgangen med fire roller er ikke tatt.

Som **bruker som åpner en aksje fra Børsometer, Min liste eller notatene** vil jeg at lenken øverst på aksjesiden sier hvor jeg kom fra og tar meg tilbake dit, med perioden og sorteringen jeg hadde, så jeg ikke havner på Markedsoversikt og må finne veien tilbake selv.

**Oppfyller:** gruppens svar 08.12 kl. 16:55 · **Berører:** FR-101, FR-102, FR-106 og FR-109, som ikke er lest mot endringen ennå · **Begrenses av:** AD-3, AD-8, regel 22, ingen migrering, ingen API-kall og ingen modell

*Rettet 2026-12-08 (gjennomgangen av 8.41, AKF9):* FR-101, FR-102, FR-106 og FR-109 er lest mot endringen i `prd.md`. FR-102, FR-106 og FR-109 har ingen tekst som er blitt feil. FR-101 («Aksjesiden har en synlig lenke tilbake til oversikten» og «Aksjesiden har lenken «Markedsoversikt».») og FR-203 («Lenken «Markedsoversikt» tilbake til oversikten (FR-101)») stemmer når man åpner en aksje direkte, men ikke etter Børsometer eller Min liste. Det står som spørsmål til gruppen i spesifikasjonen.

**Kontroll — hva testen ser etter:**
- Lenkene til aksjesiden fra Markedsoversikt, Børsometer og Min liste sier hvor de kom fra. Lenken øverst på aksjesiden heter «‹ Markedsoversikt», «‹ Børsometer» eller «‹ Min liste» og går dit, med perioden og sorteringen, og knappen for den siden har kanten i stripa
- Kommer man direkte, eller med noe appen ikke kjenner i adressen, står «‹ Markedsoversikt» til `/`, og svaret er 200
- Det man velger på aksjesiden (perioden, dagen, måneden, bryteren og notatene), beholder hvor man kom fra
- På «Følg en aksje» heter lenkene «Tilbake» der de går, «‹ Markedsoversikt» eller «‹ Min liste», og går dit man kom fra
- Hvor man kom fra, leses mot en lukket liste av sider og bygges på nytt av kjente koder, så appen aldri lenker eller sender videre til en adresse utenfra
- **Ville feilet hvis:** aksjesiden sa «Markedsoversikt» etter Børsometer eller Min liste, perioden eller sorteringen var borte etter veien tilbake, et valg på aksjesiden mistet hvor man kom fra, eller en adresse utenfra sto i lenken

**Avhenger av:** 8.3, 8.6, 8.15, 8.17, 8.27, 8.36, 8.37b, og svarene på spørsmål 1–3. **Én økt:** ja.

*Lagt til 2026-12-08 (gruppens svar kl. 17:44, rådet anbefalte det):* svar 3 i story 8.15 (15.10), at lenken «Markedsoversikt» går til standardrekkefølgen, gjelder fortsatt når man åpner en aksje direkte, og for knappen «Markedsoversikt» i stripa, som alltid går til `/`. Kom man fra Markedsoversikt, Børsometer eller Min liste, følger perioden og sorteringen med tilbake. Testen fra 8.15 sier det nå slik.

*Lagt til 2026-12-08:* story 8.41 er flettet. PR #204 er squash-flettet i `11bdff84` tirsdag 08.12 kl. 20:48, låst til head-en `92daf4b3`, etter gruppens svar 08.12 kl. 16:55 (steg 2), 17:44, 20:02 og 20:36, i `docs/ai-prompts/2026-12-08.md`. CI var grønn i alle fire jobbene (run 48144251351). Lenkene til aksjesiden fra Markedsoversikt, Børsometer, Min liste og notatene har leddet `fra`, og lenken øverst på aksjesiden heter «‹ Markedsoversikt», «‹ Børsometer» eller «‹ Min liste» og går tilbake dit med perioden og sorteringen man hadde; knappen for den siden har kanten. Direkte, eller med en verdi appen ikke selv bygger, er det «‹ Markedsoversikt» til `/`. Valgene på aksjesiden beholder leddet, og «Følg en aksje» har lenker som heter der de går. `fra` leses mot en lukket liste med `/`, `/boersometer` og `/min-liste` og bygges på nytt, så en annen vert, `//`, `\`, linjeskift og for lange verdier er som ingen `fra`. Vinkelen «‹» står med en datert linje i `designregler.md`, FR-101 og FR-203 i `prd.md` er rettet med den gamle teksten i `prd-endringslogg.md`, og `docs/hjelp.md` er rettet der teksten sto. Grensen for jobben `pytest` i CI er 25 minutter etter svaret kl. 20:02, fordi suiten tok 894,96 s på grenen og jobben ble avbrutt ved grensen på 15. Gjennomgangen med fire roller hadde ingen høye funn, 3 på middels og 20 lave, og alle er rettet; to lave (lenken «Appen følger alt …» og «Dine egne aksjer» under teksten om full liste på «Følg en aksje») tas i 8.38 etter svaret kl. 20:36. Storyfila ga 282 bestått i én samlet kjøring lokalt; hele settet er kjørt i CI. Tallet 228 som feilet før byggingen, gjelder testfila slik den var da, og kan ikke kjøres på nytt fra grenen. Bildene i `docs/appen/` tas samlet etter 8.37c, og sidene er ikke prøvd med trykk i en nettleser, bare målt i Edge uten hode. Storyen ble bygget av byggeagenter; den første stoppet på grensen for modellen, og en ny agent på Opus gjorde rettingene.

### Story 8.38: De små tekstene

*Lagt til 2026-12-09, etter del 1–3 (vedtakene 05.–07.12, og gruppens svar 09.12 kl. 19:34 og 19:40) og beskjedene kl. 19:32 og 19:34. Rådet anbefalte alle.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-38-de-smaa-tekstene.md`, skrevet på grenen `story-8-38-de-smaa-tekstene`. Storyen tar også det som var lovet 8.38 07.12 (gul strek i forklaringene, samme høyde på kolonneoverskriftene, stegkortene og overskriftene i Børsometer, og svar 2 og 3 om 8.34), S1 og S2 fra 8.41 (svaret 08.12 kl. 20:36), og KI-oppsettet (9b), som del 3 flytter fra 8.42 til 8.38. 8.42 er etter dette dag for dag, U144 og ordlista med avvikslista. **Ikke bygget, og venter på gruppen:** ett spørsmål på høyt (spørsmålstegnene i gull mot «Gult betyr 3 av 3» og kontrasten) og seksten på middels. De lave bygges etter den stående regelen 08.12 kl. 21:43. *Lagt til 2026-12-10:* bygget i #208–#212 etter gruppens svar 09.12 kl. 20:50, 21:10 og 22:47. Funnene på middels fra gjennomgangen (S1–S16) venter på gruppen før flettingen.

Som **bruker som leser sidene for første gang** vil jeg at de små tekstene sier det appen faktisk gjør, med de samme merkene som i tabellen, så jeg ikke må gjette hva en knapp, et merke eller et spørsmålstegn betyr.

**Oppfyller:** vedtakene 05.–07.12 (del 1–3), gruppens svar 09.12 kl. 19:32, 19:34 og 19:40, og 08.12 kl. 20:36 · **Berører:** FR-101, FR-106, FR-109, FR-110, FR-112, FR-411, FR-412, FR-415, FR-602, FR-607 og FR-706, som leses mot endringen ved byggingen · **Begrenses av:** AD-8, NFR-06, regel 22, ingen migrering, ingen API-kall og ingen modell; prompten, formene og kontrollen for KI-tekstene endres ikke

**Kontroll — hva testen ser etter:**
- Følg-siden har linja under «Målt omsetning», forklaringen ved «Utenfor målingen», tallene og de grå knappene, grunnen ved tom liste og «Vis alle», med 32 fra parametrene
- Innstillinger, demostripa, «?» ved «Oppdatert» på alle seks sidene, lukkelinja og hjelpen ved «Oppdatert» har tekstene gruppen ga, og hver påstand stemmer med det appen gjør
- Hjelpen for Signalstyrke og de andre har merkene fra tabellen, laget av de samme makroene
- KI-teksten deles av appen bare når hver setning har den faste formen; ellers vises den som før
- **Ville feilet hvis:** en tekst sa noe appen ikke gjør, et merke var skrevet som tekst, 32 eller kl. 22 var skrevet inn, eller prompten eller kontrollen var endret

**Avhenger av:** 8.22, 8.26, 8.34, 8.37c, 8.41, 10.16, og svarene på spørsmålene på middels og høyt. **Én økt:** nei; forslaget er fem PR-er (spørsmål 13 i spesifikasjonen).

### Story 8.39: Kursgrafen, graftittelen og Børsometeret

*Lagt til 2026-12-10, etter beskjeden kl. 19:10, steg 4, og gruppens svar kl. 20:00 på spørsmål 1–18 (rådet anbefalte alle).* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-39-kursgrafen.md`, skrevet på grenen `story-8-39-kursgrafen`. 8.39 og 8.40 er én story (svaret 08.12 kl. 21:43). Bygget i PR #214, som er et utkast. Spørsmål 19 (middels) og tekstene i «Til gruppen før flettingen» venter på gruppen før flettingen.

*Lagt til 2026-12-11:* spørsmål 19 er besvart 10.12 kl. 22:35: graftittelen står som bygget, og det lave avviket i hjelpen står. Gjennomgangen med fire roller 11.12 ga T1–T7, og gruppen svarte kl. 11:30 og 12:15. Spørsmål 20 (steg 15 ved 390 px, T1) og de nye og endrede tekstene i «Til gruppen før flettingen» venter på gruppen før flettingen.

*Lagt til 2026-12-11:* spørsmål 20 er besvart kl. 13:45: boksen står øverst i steg 15, bygget og målt. Grafen får likevel ikke plass under boksen ved 390 × 844 og 1280 × 800, og spørsmål 21 venter på gruppen før flettingen.

*Lagt til 2026-12-11:* spørsmål 21 er besvart kl. 14:25: steg 15 i omvisningen er delt i «Linjene i grafen» og «Merkene på kurslinja», begge med boksen øverst, og stegene etter har ett nummer til (30 i demoen og 29 i den ekte versjonen). Grafen og det hvert steg forklarer, står under boksen ved 390 × 844, 1280 × 800 og 1920 × 1080.

Som **bruker som ser på kursgrafen og Børsometeret** vil jeg at hvert merke i grafen har et navn og en forklaring, at tittelen sier hvilken periode og dag grafen viser, og at Børsometeret sier med én setning hvilke bransjer som steg og falt mest, så jeg ikke må lete etter hva linjene og tallene betyr.

**Oppfyller:** steg 6 i beskjeden 07.12 kl. 11:44, svaret 07.12 kl. 00:50, gruppe B i sjekken 08.12 og steg 4 i beskjeden 10.12 kl. 19:10 · **Berører:** FR-106, FR-202, FR-206 og FR-407 · **Begrenses av:** AD-8, regel 22, ingen migrering, ingen API-kall og ingen modell

**Kontroll — hva testen ser etter:**
- Kursgrafen har de grå merkene T, B og I uten tall, navnene ved båndet og strekene i volumet, også i den smale grafen, og ingenting står utenfor grafen eller oppå noe annet
- Tittelen har «fram til» og dagen ved alle knappene
- Steg 15 i omvisningen har én rad per merke, tegnet som i grafen, uten U for utbytte
- Overskriften på Børsometer lages av appen uten KI, og linja under teller de målte aksjene
- **Ville feilet hvis:** et merke hadde tall eller farge for utslag, et navn sto uten linja det hører til, eller overskriften fulgte bryteren for KI

**Avhenger av:** 8.38 og svarene 10.12 kl. 20:00. **Én økt:** ja, én PR (spørsmål 17).

### Story 8.42: Dag for dag, U144 og ordlista

*Lagt til 2026-12-10, etter del 1 og 2 av beskjeden kl. 19:15 og gruppens svar kl. 20:05 på spørsmål 1–24 (rådet anbefalte det), og beskjeden kl. 21:32 om å bygge oppå 8.39.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-42-dag-for-dag-og-ordlista.md`, skrevet på grenen `story-8-42-dag-for-dag-og-ordlista`.

Som **bruker som blar bakover i signalet** vil jeg at kalenderen forklarer merkene sine, starter der signalet starter og sier hvorfor den ikke går lenger tilbake, at en dag jeg velger vises med en gang, og at alle tekstene i appen bruker de samme ordene, så jeg ikke må lure på om to ord betyr det samme.

**Oppfyller:** del 1 og 2 av beskjeden 10.12 kl. 19:15, steg 2 i beskjeden 09.12 kl. 21:10, U142 og U144, og punkt 9 i PRD-sjekken · **Berører:** FR-101, FR-106, FR-201, FR-202, FR-203, FR-412, FR-607 og FR-706 · **Begrenses av:** AD-3, AD-7, AD-8, regel 22, ingen migrering, ingen API-kall og ingen modell, og KI-formene og prompten står (AK18)

**Kontroll — hva testen ser etter:**
- Hvert merke i kalenderen står i forklaringen over den, med samme klasse, og setningen om «i ettertid» står ordrett
- Pila bakover stopper ved første måned med signal, og linja om grensen bakover har datoen fra basen og året fra `FOERSTE_AAR`, også på de fire sidene med datovalg
- En dag valgt i kalenderen i datofeltet sendes med en gang, men ikke en tast, en halv dato eller en dato utenfor `min` og `max`
- «Bytt hele lista» med aksjene som fjernes og notatkortene, «Følg» med synlig overskrift, og «1 egen aksje»
- Ordene i «Ikke bruk» i `docs/ordlista.md` står ikke i hjelpetekstene, på sidene, i omvisningen, i malene eller i appens deler av `docs/hjelp.md`
- Forklaringen over kalenderen står som rader, med «– ikke vurdert» og én rad for hver annen tekst etter «–» som måneden viser, og linja om grensen bakover står én gang på siden
- Kildelinja har ukedag, kurslinja heter «Kurs (justert)», «Mer om grafen» har én linje øverst og tre grupper med én rad per ting, og «Til ‹måned›» står på linja med pilene
- Linja over KI-teksten sier hvor regelforklaringen står, delen med T, B og I heter «Om sjekkene», og kortene for sjekkene har brikkene og ordene fra ordlista
- **Ville feilet hvis:** «‹» sto i første måned med signal, en rad ble borte fra basen, et ord ordlista har valgt bort sto på en side, eller 18 og 32 var skrevet inn i `dine_egne_aksjer`

*Rettet 2026-12-12 (gjennomgangen 11.12, L17):* «Berører» og kontrollpunktene har med svarene 11.12 kl. 11:20 og 20:20, tilleggene kl. 17:29–17:50 og de lave funnene fra gjennomgangen. Før sto «**Berører:** FR-101, FR-201, FR-203 og FR-412», og de tre punktene over «Ville feilet hvis» var ikke med.

**Avhenger av:** 8.39 og svarene 10.12 kl. 20:05. **Én økt:** ja, én PR på én gren; vinduet kan dele den (spørsmål 22).

### Story 8.43: Tre nivåer for omsetning på «Følg en aksje»

*Lagt til 2026-12-12, etter beskjeden 10.12 kl. 15:36, steg 1–2, og gruppens svar 11.12 kl. 12:15 og 12:18 på spørsmål 1–16 (rådet anbefalte de middels).* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-43-tre-nivaaer.md`, skrevet på grenen `story-8-43-tre-nivaaer`. Bygget oppå main etter at 8.42 ble flettet (`73181944`).

Som **bruker som velger en aksje å følge** vil jeg se aksjene på «Følg en aksje» delt i nivåer etter hvor mye de omsettes, så jeg ser hvor skillet går mellom aksjene grensene i sjekkene er satt for, og dem som handles mindre, uten at appen sier noe om hvor sikkert signalet er.

**Oppfyller:** steg 1 og 2 i beskjeden 10.12 kl. 15:36, og U141 · **Berører:** FR-415 · **Begrenses av:** AD-3, AD-8, regel 21 og 22, ingen migrering, ingen API-kall og ingen endring i sjekkene, grensene i dem, merket «Utenfor målingen» eller KI-laget

**Kontroll — hva testen ser etter:**
- Under «Målt omsetning» står «Alle», «Over 32 MNOK», «10–32 MNOK (kan følges)», «Under 10 MNOK (kan følges)» og «Ikke målt ennå», med tall, og en knapp med 0 er grå og kan ikke trykkes
- 32 kommer fra `valg.GRENSE_MNOK` og 10 fra `valg.NIVAAGRENSE_MNOK`, og en grense med desimaler avvises
- En aksje på en grense står i nivået over, serveren og skriptet gir de samme radene, og hvert nivå har sin grunn når lista er tom
- `?omsetning=under` fra før gir «Alle»
- Merket «Utenfor målingen» står på begge de nedre nivåene og følger ikke den nye grensen, og `egne_utenfor()` er det samme
- Ingen ord om hvor sikkert signalet er i knappene, linja, hjelpen eller omvisningen
- Demoen har en aksje i hvert nivå, så ingen knapp er grå
- **Ville feilet hvis:** en aksje på 10,0 MNOK sto i «Under 10», merket fulgte den nye grensen, eller 10 eller 32 var skrevet inn i en knapp

**Avhenger av:** 8.42 (flettet). **Én økt:** ja, én PR (spørsmål 15).

### Story 8.47: Installasjonen uten hjelp

*Lagt til 2026-12-13, etter gruppens brukertest av installasjonen 13.12 og gruppens svar kl. 21:55 (rådet anbefalte det).* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-47-installasjonen-uten-hjelp.md`, skrevet på grenen `story-8-47-installasjonen-uten-hjelp`. Bygges natt til 14.12 etter 8.46, og flettes mandag 14.12 på dagtid.

*Rettet 2026-12-14 (gruppens svar kl. 00:12, ønsket kl. 00:13 og svaret kl. 00:28, rådet anbefalte dem):* 8.47 bygges likevel etter svarene kl. 22:38 og 22:45, og flettes bare hvis gruppen har tatt prøven på sjekklista i spesifikasjonen før kl. 18 mandag 14.12 og sagt ja. Tilleggene: begge snarveiene uten spørsmål, demoen henter ikke Gemma, nøkkelen med én linje, adressen `http://ose-signal.localhost:8000` (port 8000 etter gruppens svar 14.12 kl. 01:08), lenken uten adressen, fanen «OSE Signal», Ollama uten vinduer (zip-fila fra Ollama i stedet for installasjonsprogrammet), ledig plass sjekkes før hentingen, og ingen Gemma for Mac. Kontrollpunktene under er rettet etter dem.

Som **bruker uten teknisk kompetanse** vil jeg laste ned OSE Signal, dobbeltklikke én gang og få appen åpnet i nettleseren, med KI-teksten på og en snarvei på skrivebordet, uten å svare på spørsmål underveis, så jeg kan installere og starte appen uten hjelp.

**Oppfyller:** steg 1–3 i instruksjonen 13.12 kl. 21:55 · **Berører:** startskriptene for Windows og macOS, README-en, `docs/installasjon.md` og `docs/hjelp.md` · **Begrenses av:** AD-8, regel 16, 21 og 22, ingen migrering, ingen API-kall, og nøkkelen skrives aldri ut

**Kontroll — hva testen ser etter:**
- Ingen `Read-Host`, `read -r` eller `Les-Med-Frist` i startskriptene utenom nøkkelen fra EODHD og pausen etter en feil
- uv installeres uten spørsmål, og testene kan stoppe all installasjon med `OSE_START_UTEN_INSTALLASJON=1`
- Ingen meny for KI-teksten: Ollama hentes som zip-fila uten administratorrettigheter, og Gemma hentes; demoen henter ingen av dem
- For lite ledig plass gir ingen henting, én linje, og appen starter; neste start prøver igjen
- Framdrift som «Henter Gemma … 45 %», ingen frist på 30 sekunder, og 20 minutter uten framgang før vinduet sier hva som mangler og går videre
- Feiler Gemma, starter appen med én linje om at KI-teksten kommer når Gemma er klar, og neste start prøver igjen
- `ollama serve` startes uten vindu, og ingenting starter Ollama-appen
- Snarveiene «OSE Signal» og «OSE Signal (demo)» lages uten spørsmål, nettleseren åpner `http://ose-signal.localhost:8000`, og vinduet har lenken «Trykk her for å åpne OSE Signal» uten `127.0.0.1`
- Appen godtar vertsnavnet `ose-signal.localhost`, og fanen heter «OSE Signal»
- **Ville feilet hvis:** et spørsmål ventet på et tastetrykk før appen var åpen, eller en test kunne laste ned uv, Ollama eller Gemma

**Avhenger av:** ingen; 8.44 og 8.46 går foran. **Én økt:** ja, én PR.

---

### Story 8.48: Omvisningen i to deler

*Lagt til 2026-12-14, etter instruksjonen 13.12 kl. 23:47 og funnet fra brukertest 3 13.12 (gruppens svar kl. 23:18–23:47, rådet var enig i alle).* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-48-omvisningen-i-to-deler.md`, skrevet på grenen `story-8-48-omvisningen-i-to-deler` fra `origin/main`. Funnet står i `docs/brukertest.md`.

Som **ny bruker** vil jeg ha en kort omvisning som svarer på «hvilke aksjer skilte seg ut – og hvorfor?», og så velge selv om jeg vil se resten, uten at et trykk på siden tar meg ut av omvisningen.

**Oppfyller:** steg 1–3 i instruksjonen 13.12 kl. 23:47 · **Berører:** FR-109 · **Begrenses av:** AD-8, regel 21 og 22, ingen migrering og ingen API-kall

**Kontroll — hva testen ser etter:**
- Rekkefølgen er én liste i koden, og den gamle settes tilbake med én linje; begge har en test
- Del 1 og del 2 har hver sin teller, «Del 1: 1 av N» og «Del 2: 1 av N», regnet per versjon
- Valgsteget «Omvisning del 1 er ferdig» har teksten og knappene ordrett, og «Tilbake» og knappen på Nestes plass står på samme sted i alle steg
- «Omvisning» øverst gir valget mellom del 1, del 2 og hele omvisningen
- Mens omvisningen er åpen, treffer et trykk på siden et lag over den, ikke siden
- Ingen tekst i omvisningen ber brukeren trykke på noe
- Den åpner seg selv på del 1 de tre første gangene, og ikke etter at del 1 er gått gjennom
- **Ville feilet hvis:** et trykk på siden kunne ta brukeren ut av omvisningen, eller «Tilbake» flyttet seg i valgsteget

**Avhenger av:** 8.44 (legges oppå når den er flettet). **Én økt:** ja, én PR.

---

### Story 8.51: KI venter på modellen

*Lagt til 2026-12-14, etter gruppens krav 14.12 kl. 01:52 (KI-teksten først) og funnene i `docs/ai-prompts/2026-12-14.md` under «Kl. 01:52».* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-51-ki-venter-paa-modellen.md`, skrevet på grenen `story-8-51-ki-venter-paa-modellen` fra `9fda0501`. Flettes før 8.47.

Som **bruker med Gemma på maskinen** vil jeg at hentingen venter til språkmodellen er startet før den ber om den første teksten, og sier at den venter, så en treg start ikke gir «modellen feilet» for alle aksjene den dagen.

**Oppfyller:** delvis steg 2 i kravet 14.12 kl. 01:52; «ved neste start» holder bare for inneværende børsdag (AD-7), og valget står under «Til gruppen» i spesifikasjonen · **Berører:** FR-604, FR-608, NFR-04 · **Begrenses av:** AD-2, AD-7, AD-8, regel 6, 16 og 22, ingen migrasjon, ingen API-kall, skytjenestene og startskriptene røres ikke

**Kontroll — hva testen ser etter:**
- Før første tekst lastes modellen med `POST /api/generate` uten prompt, med `keep_alive` og en egen grense på 10 minutter, og utskriften sier at den venter
- Svarer modellen ikke innen grensen, eller feiler lastingen, skrives ingen rader for dagen, og utskriften sier hvorfor og at steget prøves igjen
- Neste kjøring for samme børsdag lager radene med 0 kall til EODHD
- Tidsfristen per tekst står på 180 s
- **Ville feilet hvis:** første tekst ble bedt om før modellen var lastet, en lasting som gikk ut på tid ga rader om at modellen feilet, eller neste kjøring brukte kall

**Avhenger av:** ingen. **Én økt:** ja.

---

### Story 8.46: Lista over Oslo Børs hentes, og søket viser treff fra starten først

*Lagt til 2026-12-13, etter README-prøven 13.12 og gruppens svar kl. 21:32 (rådet anbefalte det).* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-46-boerslista-og-soeket.md`, skrevet og bygget på grenen `story-8-46-boerslista-og-soeket`, fra main (`88ca1c67`). Funnene står i `docs/brukertest.md`, «README-prøven 13.12».

Som **bruker som har installert den ekte versjonen** vil jeg kunne velge blant aksjene på Oslo Børs uten å kjøre en egen kommando, og finne aksjen jeg søker etter først i lista.

**Oppfyller:** funn 1 og 2 i README-prøven 13.12 · **Berører:** FR-410, FR-412, FR-415, NFR-01 · **Begrenses av:** AD-2, AD-6, AD-8, AD-10, regel 10, 16, 21 og 22, ingen migrering, og ingenting fra lista i repoet

**Kontroll — hva testen ser etter:**
- Er `boersliste` tom, henter hentingen lista med ett kall, lagrer svaret urørt i `data/db/boerslista/` og leser det inn; med rader i tabellen ingen kall
- Bare kall som er igjen av dagens, aldri bonuskvoten, og 0 kall når kvoten ikke kan leses; en feil i kallet endrer ikke hentingen
- Den nyeste `symbolliste-OL-ÅÅÅÅ-MM-DD.json` finnes uten fast dato, også den gamle i `data/proever/`
- Så lenge lista er tom, står «Lista over aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting og bruker 1 kall.» på «Følg en aksje» og i steg 3, og «Aksjer appen alt følger, står ikke i lista.» står under antallet
- Søket «b» gir aksjene der tickeren eller navnet begynner med b, foran treff inne i navnet, på serveren og i skriptet
- **Ville feilet hvis:** lista ble hentet med bonuskvoten, en fil ble skrevet over, eller Vikvåg Forbruk kom foran en aksje som begynner med b

**Avhenger av:** 8.44 (flettes først). **Én økt:** ja, én PR, ikke flettet før mandag 14.12.

---

### Story 8.49: KI-grunnen på sidene og bunnlinja

*Lagt til 2026-12-14, etter gruppens svar 14.12 kl. 01:50, steg 1 og 2 (rådet anbefalte begge).* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-49-ki-grunnen-og-bunnlinja.md`, skrevet på grenen `story-8-49-ki-grunnen-og-bunnlinja` fra main (`21f09d8f`).

Som **bruker som leser KI-teksten** vil jeg at siden sier hvorfor KI-teksten mangler og hva som skjer med den, med grunnen appen faktisk vet, og som **sensor** vil jeg ikke se en statuslinje nederst på hver side som bare gjentar README-en.

**Oppfyller:** steg 1 og 2 i svaret 14.12 kl. 01:50 · **Berører:** FR-601, FR-603 og FR-607 · **Begrenses av:** AD-7, AD-8, AD-10, FR-604, regel 16, 21 og 22, ingen migrering, ingen API-kall, og ingen endring i `ki_lokal.py`, sjekken i `ki_tekst.py` eller resten av hentingen (8.51)

**Kontroll — hva testen ser etter:**
- En rad der modellen ikke svarte (tidsavbrudd, svarer ikke, HTTP-kode, ikke hentet, en feil fra `requests`, ikke kalt etter en slik feil), gir «KI-teksten kunne ikke lages: språkmodellen svarte ikke.» med at teksten ikke lages på nytt for dagen, på aksjesiden og i «Børsdagen kort fortalt», i demoen og den ekte versjonen
- En rad uten tekst av andre grunner gir «språkmodellen ga ingen tekst», og en tekst kontrollen stoppet, sier at kontrollen stoppet den
- Ingen modell, modellen klar, i ettertid og en dag uten rad står som før
- «Versjon 1 er ferdig.» står ikke nederst på noen side, og README-en er uendret
- **Ville feilet hvis:** siden lovet at teksten prøves igjen for samme dag, viste grunnen fra raden, sa «svarte ikke» for et tomt svar, eller fortsatt hadde linja nederst

**Avhenger av:** ingenting som ikke er flettet. **Én økt:** ja, én PR.

---

### Story 8.53: «De 18 mest omsatte», og linja om Min liste med setningen før lista

*Lagt til 2026-12-20, etter gruppens svar 20.12 kl. 21:20 og tillegget kl. 21:23 i `docs/ai-prompts/2026-12-20.md`, og godkjenningen av spec-en kl. 21:33.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-53-de-18-mest-omsatte.md`, bygget på grenen `story-8-53-de-18-mest-omsatte` fra main (`515c0be4`).

Som **bruker som starter fra en ferdig liste** vil jeg at lista over de mest omsatte har like mange aksjer som taket i appen, og som **bruker som leser «Børsdagen kort fortalt»** vil jeg at linja om Min liste er en hel setning før lista, så ingenting står igjen etter siste navn.

**Oppfyller:** svaret 20.12 kl. 21:20 og tillegget kl. 21:23 (punktet i `issues.md` fra tillegget d 18:55) · **Berører:** FR-412, FR-607 · **Begrenses av:** AD-8, AD-10, regel 16, 21 og 22, ingen migrasjon, ingen API-kall, ingen nye bilder

**Kontroll — hva testen ser etter:**
- Antallet i lista er `valg.TAK`, 18, lest når siden vises, og knappen, tittelen og «Er du sikker?» sier «De 18 mest omsatte», i demoen og den ekte versjonen; med taket satt til 12 i testen sier de «De 12 mest omsatte» med 12 aksjer, og ingen fil i `src/` har antallet skrevet inn for hånd (gruppens svar kl. 23:34 på TH1)
- «Bytt hele lista» med «De 18 mest omsatte» og to egne aksjer gir 18 fulgte etter neste henting, ikke 20, og notatkortene blir liggende (svaret kl. 23:34)
- Med 20 målte aksjer står de 18 første, i samme rekkefølge som før; med færre står de som finnes
- Linja om Min liste er «Denne aksjen i Min liste skilte seg ut: …» eller «Disse aksjene i Min liste skilte seg ut: …», og delt opp står ingen tekst etter siste navn; teksten for ingen er uendret
- **Ville feilet hvis:** lista hadde 15, tallet var skrevet inn for hånd i en mal eller fil i `src/`, navnet ikke fulgte taket, «Bytt hele lista» ga mer enn taket, eller «seg ut.» sto etter siste navn

**Avhenger av:** 4.4 (#252, flettet). **Én økt:** ja, én PR.

---

### Story 8.54: Små rettinger fra issues.md etter 4.4

*Lagt til 2026-12-21, etter gruppens svar 20.12 kl. 21:26 (punktene) og kl. 21:57 (svarene) i `docs/ai-prompts/2026-12-20.md`, og instruksjonen 21.12 kl. 10:25 («#255 er flettet, start de små rettingene»).* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-54-smaa-rettinger.md`, bygget på grenen `story-8-54-smaa-rettinger` fra main (`bad11e9d`). Nummeret er valgt i økta, fordi gruppen ikke ga noe, og gruppen kan endre det.

Som **bruker som leser oversikten og «Er du sikker?»** vil jeg se hvilken dag en eldre endring gjelder, når et ønske hentes, og hva som skjer med hver aksje når lista byttes, og som **bruker som leser KI-tekstene** vil jeg at teksten deles i bolker også når bransjen har stor forbokstav.

**Oppfyller:** svarene 20.12 kl. 21:57 på punktene a, b, d, e, f, g og h; c er videre arbeid i `issues.md` · **Berører:** FR-102, FR-412, FR-607 · **Begrenses av:** AD-8, regel 16, 21 og 22, ingen migrasjon, ingen API-kall, ingen nye bilder, prompten for dagen uendret (dag-5)

**Kontroll — hva testen ser etter:**
- Prompten for dagen er den samme som på `bad11e9d` for ni grunnlag, og reglene har ingen `{…}` og ingen tom linje i lista over formene (a)
- «I Energi steg …» deles i bolker med «energi», og «0 blandet» stoppes med en egen grunn (b)
- En rad med eldre dag har «(tor 08.10)» etter endringen, og «siste kurs …» står som før; ikke med «Velg dag» eller en periode i oversikten (d)
- Banneret sier «mandag etter kl. 22» en lørdag, «i morgen etter kl. 22» en søndag og «i kveld etter kl. 22» en børsdag (e)
- «Den siste måneden» er en egen bolk etter «De siste 20 børsdagene» (f)
- «Er du sikker?» viser appens navn («Vår Energi»), og har én liste med «blir stående», «kommer inn» og «fjernes», de som fjernes til slutt, og antallene i innledningen (g og h)
- **Ville feilet hvis:** prompten var endret, bransjen med stor forbokstav ga én tekst, dagen manglet eller sto med en periode, banneret sa «etter kl. 22» en lørdag, setningen om måneden sto under de siste 20, navnet kom fra børslista, eller «Er du sikker?» hadde to lister

**Avhenger av:** 8.53 (#255, flettet). **Én økt:** ja, én PR.

### Story 8.55: «Slett linja» med «Angre», og teksten over de ferdige listene

*Lagt til 2026-12-28 (gruppens meldinger 22.12 kl. 21:12, 23.12 kl. 11:43 og 11:59 og 28.12 kl. 12:10 og 12:20).* Spesifikasjonen er
[`spec-8-55-slett-linja-og-bunnteksten.md`](../implementation-artifacts/spec-8-55-slett-linja-og-bunnteksten.md). Delene kommer fra 8.44, som ble lukket (PR #218).

Som **bruker som skriver notater** vil jeg kunne slette én linje i et notatkort, og angre det med en
gang, uten å slette hele kortet, og som **bruker som setter opp lista** vil jeg vite hva knappene for de
ferdige listene gjør før jeg trykker.

**Oppfyller:** S3, S4, S5, S7 og S8 i spesifikasjonen · **Berører:** FR-208, FR-412 · **Begrenses av:** AD-3,
AD-8, regel 16 og 22, ingen migrasjon, ingen API-kall, ingen nye bilder. S10 («Legg til i lista») er story 8.58.

**Kontroll — hva testen ser etter:**
- «Slett linja» står ved hver linje på aksjesiden, i Min liste og i panelet, og sletter bare den linja
- «Angre» setter linja tilbake med samme dag, tekst, tidspunkt og plass, bare én gang
- Er kortet borte, aksjen tatt ut eller appen startet på nytt, står «Linja kunne ikke settes tilbake.»
- Over de ferdige listene står teksten fra svaret 28.12, med tallet fra taket i appen, og bak «?» står de fire stegene
- «Angre» fra en gammel fane setter tilbake den siste slettingen av linja, eller sier at det ikke gikk
- **Ville feilet hvis:** en annen linje ble slettet, linja havnet i et nytt kort, «Angre» ikke sa noe når
  den ikke virket, eller en aksje som er tatt ut, hadde «Slett linja»

**Avhenger av:** 8.37b og 2.29. **Én økt:** ja, én PR.

### Story 8.56: De lave punktene

*Lagt til 2026-12-27 (gruppens meldinger kl. 01:05, 11:34, 12:15, 19:35 og 20:17).* Spesifikasjonen er
[`spec-8-56-lave-punkter.md`](../implementation-artifacts/spec-8-56-lave-punkter.md).

Som **gruppen** vil vi at de åpne lave punktene i `issues.md` som bare trenger en test, en
liten retting eller en beslutning, blir tatt samlet, så lista over åpne punkter er kortere og
hvert punkt har en grunn.

**Oppfyller:** de lave punktene i a0, a1 og a2 og C4 i spesifikasjonen · **Begrenses av:** AD-8,
regel 16 og 22, ingen migrasjon, ingen API-kall, ingen nye bilder, ingen ny prompt- eller dagsversjon

**Kontroll — hva testen ser etter:**
- Del 7 av morgensjekken får logglinjer og `GODKJENTE_TILLEGG` i testen (607)
- Testene for promptavtrykket bytter ut leddet og krever at avtrykket endres (635), og
  `GRUNNLAGENE` dekker `PROMPTENE` (645)
- Reserveteksten lagres ved første henting på dagtid og vises med merket på aksjesiden fra
  samme base (567), med setningen om regelforklaringen etter merket (563)
- Lenkene i `docs/vurderingsmatrise.md` og `issues.md` peker på noe som finnes (326)
- `KONTROLLAVTRYKK` sammenlignes bare med Python 3.13, og de brukte verdiene er låst (639, 641)
- **Ville feilet hvis:** del 7 manglet `GODKJENTE_TILLEGG`, et ledd i promptavtrykket ble tatt
  ut, reserveteksten ikke ble lagret eller vist, eller verdien for en brukt versjon ble byttet ut

**Avhenger av:** 4.5 (#259) og 2.28 del 2 (#260). **Én økt:** ja, én PR.

### Story 8.57: De små punktene

*Lagt til 2026-12-28 (gruppens meldinger kl. 12:12, 12:22, 12:34 og 13:01).* Spesifikasjonen er
[`spec-8-57-smaa-punkter.md`](../implementation-artifacts/spec-8-57-smaa-punkter.md).

Som **gruppen** vil vi at de små punktene som sto åpne etter 2.28 og 8.56, blir tatt samlet, så
vinduet sier det som skjedde, kallene regnes likt på siden og i hentingen, og testene dekker
veiene gjennomgangene fant.

**Oppfyller:** a0, a1, a2 og C1–C9 i spesifikasjonen · **Begrenses av:** AD-6, AD-7, AD-8, regel 16
og 22, ingen migrasjon, ingen API-kall, ingen nye bilder, ingen ny prompt- eller dagsversjon

**Kontroll — hva testen ser etter:**
- Vinduet sier «stoppet: en annen henting kjører» ved kode 7, «ferdig» ved kode 4 og «ferdig, men
  hovedindeksen mangler» ved kode 3 (C1, C3), og kodene er de samme som i `fetch_prices.py`
- Hentingen kl. 22 kjører med `--no-sync` (685), og hele veien prøves med en falsk `uv` (692)
- Kvoten lagres under datoen i GMT, også kl. 00:30 norsk tid (665), og skrivingen prøves igjen når
  Windows nekter byttet (664)
- En dag børsen er stengt, regner stripa uten ønskene som venter (662)
- **Ville feilet hvis:** vinduet sa «feilet» ved kode 3 eller 4, kvoten fikk norsk dato rett etter
  midnatt, eller 18 aksjer ikke ble regnet som 19 kall

**Avhenger av:** 2.28 del 3 (#262). **Én økt:** ja, én PR.

### Story 8.58: «Legg til i lista» for bransjelistene

*Lagt til 2026-12-28 (gruppens svar kl. 12:20, 14:55 og 15:17; S10 fra 8.55).* Spesifikasjonen er
[`spec-8-58-legg-til-i-lista.md`](../implementation-artifacts/spec-8-58-legg-til-i-lista.md).

Som **bruker som vil følge flere aksjer i en bransje** vil jeg kunne legge bransjens aksjer til
lista jeg har, så jeg slipper å bytte ut alle de andre.

**Oppfyller:** FR-412 · **Begrenses av:** AD-3, AD-10, taket på 18, ingen migrasjon, ingen
API-kall, ingen nye bilder

**Kontroll — hva testen ser etter:**
- «Er du sikker?» for en bransje har «Legg til i lista», og «De 18 mest omsatte» har den ikke
- De mest omsatte legges til først, til lista med ønskene som venter, har 18
- Ingen aksje fjernes, og ønskene som venter, er de samme etterpå
- Siden sier hvem som legges til, og hvor mange som ikke får plass, og skriver ingenting før svaret
- Knappen er borte når lista er full, og når alle i bransjelista følges eller venter
- **Ville feilet hvis:** ønskene ble slettet, lista fikk 19, siden og skrivingen regnet ulikt, en
  aksje som venter på å fjernes, ble lagt til på nytt, eller 18 sto skrevet inn i teksten

**Gjenstår:** ingenting. Steg 3 bak «?» ved de ferdige listene (H2) er bygget 28.12, etter at 8.55 ble flettet.

**Avhenger av:** 8.54 (én liste på «Er du sikker?»), og 8.55 for H2. **Én økt:** ja, én PR.

### Story 8.59: De lave punktene etter 2.28, 2.30, 8.55 og 8.56

*Lagt til 2026-12-29 (gruppens meldinger 28.12 kl. 15:51 og 16:14 og 29.12 kl. 00:58).* Spesifikasjonen er
[`spec-8-59-lave-punkter.md`](../implementation-artifacts/spec-8-59-lave-punkter.md).

Som **gruppen** vil vi at de lave punktene som sto åpne etter 2.28, 2.30 og 8.55, blir rettet eller
lukket med en grunn, så testene dekker veiene gjennomgangene fant, og vinduet ikke blir stående.

**Oppfyller:** D1–D11 i spesifikasjonen · **Begrenses av:** AD-7, AD-8, regel 16 og 22, ingen
migrasjon, ingen API-kall, ingen nye bilder

**Kontroll — hva testen ser etter:**
- Sjekken av om dagen er hentet, gir seg etter 120 sekunder, og hentingen går som ellers (686)
- «Slett linja» sletter ingenting når «Notater» er slått av i en annen fane (ECH5 i 8.55)
- «Slett linja» og «Angre» er minst 32 px høye (AKF2 i 8.55)
- Målingen gir kode 1 når dagsgrensen synker under det siste kallet (TH1), og 0 kall når
  kalenderen ikke dekker dagen (701)
- **Ville feilet hvis:** linja ble slettet uten at kortet vises, to «Angre» samtidig ga to linjer,
  eller den falske kvoten i testene telte forbi 20

**Avhenger av:** 8.55 (#264), 8.57 (#265) og 8.58 (#266). **Én økt:** ja, én PR.

### Story 8.60: Tre rettinger på Børsometeret

*Lagt til 2026-12-28 (D12 i spec-8-59, gruppens svar kl. 16:14, og meldingen kl. 19:03).* **Status: done.** *Rettet 2026-12-31 (gruppens melding kl. 13:30):* flettet i #268 (`93eacf57`) 30.12. Var «Status: review.» De sju spørsmålene (E1–E7) er besvart 28.12 kl. 19:24, alle som anbefalt. Spesifikasjonen er [`spec-8-60-boersometeret.md`](../implementation-artifacts/spec-8-60-boersometeret.md). Kode og tester er bygget 29.12 (gruppens melding kl. 19:53). Gjennomgått og rebaset på main med 8.59 samme kveld. Tallene i «Volum mot vanlig» står under hverandre etter gruppens ønske kl. 22:37. Bildene er tatt på nytt, og gruppen har lest i demoen.

Som **bruker som leser Børsometeret** vil jeg se signalstyrken også i de lave rutene, og forstå ordet ved volumet og hva rammen gjelder, så kartet sier det samme som tabellen under.

**Oppfyller:** FR-106 · **Begrenses av:** NFR-06, AD-7, regel 16, 21 og 22; ingen migrering og ingen kall

**Kontroll — hva testene skal se etter:**
- En liten rute med plass viser «N av 3» eller «ikke vurdert» under endringen eller på linja med den, og plassen regnes for hver rute
- Et volumforhold under 1 heter «under vanlig» i tabellen, for skjermleseren, i hjelpen og i omvisningen
- «Rammen» sier at rammen viser signalet siste børsdag, og at bare den gule står en annen dag
- **Ville feilet hvis:** en lav rute med plass manglet styrken, styrken ble kuttet, «lavt» sto igjen, eller forklaringen sa «også en annen dag»

**Avhenger av:** 8.57, 8.58 og 8.59, etter svaret på E7 (8.55 er flettet). **Én økt:** ja, én PR.

### Story 8.61: Toppen av «Signalet dag for dag»

*Lagt til 2026-12-30 (gruppens melding kl. 13:18).* **Status: done.** *Rettet 2026-12-31 (gruppens melding kl. 13:30):* flettet i #271 (`4d5e54cb`) 30.12. Var «Status: review.» Bygget 30.12 i én PR (meldingen kl. 17:00). Spesifikasjonen er [`spec-8-61-signalet-dag-for-dag.md`](../implementation-artifacts/spec-8-61-signalet-dag-for-dag.md). De fire spørsmålene (S1–S4) er besvart 30.12 kl. 17:36, og gruppen har lest delen i demoen.

Som **bruker som leser «Signalet dag for dag» på aksjesiden** vil jeg se merkene forklart i korte kort over kalenderen, så jeg kommer raskt til dagene uten å lese lange setninger først.

**Oppfyller:** FR-408, FR-409 · **Begrenses av:** NFR-06, AD-7, regel 16, 21 og 22; ingen migrering og ingen kall

**Kontroll — hva testene skal se etter:**
- Innledningen står bare bak «?», og «?» gjentar ikke det siden sier
- Sammendraget er én linje, med «3 av 3», antallet og datoene
- Fire kort på rad, Styrke, Sjekkene, Retning og Gul strek, med merkene fra kalenderen, og ingenting kan trykkes på
- Ett langt kort under med «i ettertid», «– ikke vurdert» og «– ikke børsdag», med teksten fra appen i dag
- På mobil står de fire to og to, og siden rulles ikke sidelengs
- **Ville feilet hvis:** innledningen sto igjen på siden, et merke i kalenderen manglet forklaring, et kort kunne trykkes på, en av de tre tekstene var skrevet om, eller kortene gikk utenfor skjermen ved 390 px

**Avhenger av:** 8.60 (#268). **Én økt:** ja, én PR, med bildene sist.

---

## Epic 9: Dokumentasjon av prosessen

### Story 9.0: Fem tester sjekker det de lover

*Lagt til 2026-09-27, fra kontrollen av repoet 26.09 (`docs/kontroll-2026-09-26.md`, «Utsatt», K3 og K4).*

Som **gruppe**, vil vi at hver test sjekker det navnet og docstringen lover, så en grønn testkjøring betyr det vi sier den betyr, og så 9.1 kan vise til tester som faktisk kan feile.

**Oppfyller:** — *(grunnlag for 9.1)* · **Begrenses av:** `AD-8`

**Grunnen:** kontrollen 26.09 fant fem tester som består uten å sjekke det de lover: `test_absolutt_endring_avgjoer_ved_lik_styrke`, `test_noeyaktig_paa_grensen_gir_null` og `test_formatet_kan_leses_av_snapshotkilde` (ført i `deferred-work.md`), og `test_kort_serie_viser_kurs_men_sier_at_signalet_mangler` og `test_ruta_gjoer_ingen_nettverkskall` (K3 og K4 i kontrollrapporten).

**Kontroll — hva testen ser etter:**
- Hver av de fem testene feiler mot en mutant som bryter det den lover, og består mot koden slik den er
- Koden i `src/` endres ikke. Viser en test at koden er feil, stopper vi og avgjør det som egen sak
- **Ville feilet hvis:** en av de fem fortsatt besto med mutanten for sitt løfte

**Forutsetning:** ingen. Storyen rører bare `tests/`.

**Én økt:** ja.

*Ferdig 2026-09-27:* flettet i `c2c26ba`, PR #7.

### Story 9.1: `docs/kvalitetssikring.md`

Som **sensor**, vil jeg finne i ett dokument hva som er testet, hvordan, og hva
som ikke er det, så jeg ikke må sette det sammen fra commit-meldinger.

**Oppfyller:** — *(emnesiden, «hvordan studentene har kvalitetssikret koden»)* ·
**Begrenses av:** `AD-8`

**Kontroll — hva den ferdige storyen inneholder:**
- Hva som testes og hvordan: antall tester (**telt da dokumentet skrives, ikke
  kopiert herfra**), CI, nettverkssperren i `tests/conftest.py`, og
  kontrakttestene som kjøres mot begge lagrene
- Mutantpraksisen: hva den er, og hver gang den er kjørt, med story, commit,
  mutant og hvilke tester som fanget den. Den forkastede transaksjonsmutanten
  fra 1.3 er med
- Hva kontrollensene 22.09 fant, med henvisning til `docs/kontroll-2026-09-22.md`
- **Hva som ikke testes**, som egen seksjon. Et eksempel: den ekte
  `hent_ett_symbol`, som bruker kvote og derfor aldri kjøres i tester
- **Ville feilet hvis:** dokumentet bare listet det som testes. Da ser et hull
  ut som dekning

**Tidspunkt:** skrives når Epic 1 er ferdig, og oppdateres ved hver epic.
**Én økt:** ja.

*Ferdig 2026-10-03:* skrevet i `2208ae1`, uten PR, fordi bare dokumenter endres. Står i review til Marian eller Joakim har lest dokumentet.

*Lagt til 2026-10-17 kl. 22:59:* dokumentet er oppdatert og flettet i `eca81b4`, PR #61 (spesifikasjonen `spec-9-1-kvalitetssikringen-oppdateres.md`). Tallene er talt på nytt, §3 og §5 har en rad for hver spesifikasjon fra 2.2 til 10.3, §6 har Rettet-linjer, og §11–§13 er nye. `tests/test_kvalitetssikring.py` holder radene og testnavnene. CI var grønn på head-en `d1a1d0d` (kjøring 39068835003) og på main (39068954002).

*Lest 2026-10-03:* Marian svarte kl. 01:05 at dokumentet er lest, og 9-1 er done.

### Story 9.2: `docs/ai-prompts/bygging/`

Som **gruppe**, vil vi at instruksjonene som styrte byggingen, ligger ordrett i
repoet, så refleksjonsrapporten kan vise dem i stedet for å gjenfortelle dem.

**Oppfyller:** — *(emnesiden, «hvordan KI ble brukt»)* · **Begrenses av:** regel
10, 11 og 18 i `CLAUDE.md`

*Endret 2026-09-24:* regel 18 i `CLAUDE.md` sier nå at hver innlimte
instruksjon lagres ordrett i `docs/ai-prompts/<ÅÅÅÅ-MM-DD>.md` før den
utføres, med klokkeslett og en linje om utfallet etterpå. Formatet står i
`docs/ai-prompts/README.md`. Fra 24.09 kl. 22:05 skjer det løpende. Det som
gjenstår i denne storyen, er å hente inn instruksjonene fra 21.–24.09 fra
historikken til øktene, i samme format. Punktene under om `bygging/` og
filnavn er erstattet av regel 18. *Avgjort av Marian 2026-09-24:* lesingen
før commit gjelder ikke dagsfilene etter regel 18, fordi Marian leser hver
instruksjon når hun limer den inn. Før hver commit sjekker økta selv at fila
ikke inneholder rådata, nøkler eller personopplysninger om andre enn Marian og
Joakim (regel 16). For instruksjonene fra 21.–24.09 som hentes inn her, gjelder
lesingen før commit som før.

**Kontroll — hva den ferdige storyen inneholder:**
- Katalogen finnes, og `docs/ai-prompts/README.md` peker på den
- Én fil per dag, med filnavn etter konvensjonen som alt står i README
  (`ÅÅÅÅ-MM-DD-navn-tema.md`)
- Blokkene legges inn **ordrett**, med sluttmarkøren, av Marian. Storyen gjelder
  strukturen, ikke innholdet
- **Hver fil leses av Marian eller Joakim før commit, fordi repoet er offentlig.**
  Det gjelder ikke bare nøkler, men også navn og formuleringer som ikke bør stå
  offentlig. Blokkene inneholder analyser av svar fra faglærerstaben. Innholdet
  i svarene står alt i `innlevering.md` og er ikke nytt — lesingen gjelder navn
  og formuleringer
- **Ville feilet hvis:** blokkene ble renskrevet eller oppsummert. Da er arkivet
  et referat, og det er nettopp i omskriving at krav har forsvunnet før (de seks
  detaljene i `reflection-log.md`)

**Én økt:** ja.

*Avgjort 2026-11-06 kl. 11:50 (gruppens svar):* før 9.2 bygges, sjekkes det bare med lesing om kildene til instruksjonene fra 21.–24.09 finnes, og så velger gruppen hvordan storyen gjøres.

*Kildene sjekket 2026-11-06 kl. 14:12 (bare lesing):* 1) Øktloggene til Claude Code finnes på denne PC-en, i `~/.claude/projects/C--Users-maria-G74-lund-osen/`: 103 filer på toppnivå (om lag 1,1 GB) fra 17.09, og 509 filer i undermappene, som ikke er telt. Fem filer dekker 21.–24.09 (første og siste tidsstempel i norsk tid): `db809a63…` 4,3 MB, 21.09 17:36–21:25; `57e32827…` 2,1 MB, 21.09 21:27–23:36; `63bb41e6…` 5,0 MB, 22.09 10:31–23:01; `52c81135…` 6,1 MB, 23.09 10:32–23:39; `d2603a29…` 7,2 MB, 24.09 17:56–25.09 00:42. Meldinger fra brukeren (tekst, uten verktøysvar, kommandoer og systemlinjer), med sluttmarkøren i parentes: 21.09 28 (0), 22.09 42 (20), 23.09 34 (33), 24.09 32 (30), av dem 18 (17) før kl. 22:05 og 14 (13) fra kl. 22:05. Ingen loggfil dekker tiden fra 21.09 kl. 23:36 til 22.09 kl. 10:31, fra 22.09 kl. 23:01 til 23.09 kl. 10:32 eller fra 23.09 kl. 23:39 til 24.09 kl. 17:56. Commitene ligger innenfor de samme tidsrommene. 2) `cleanupPeriodDays` er 365 i `~/.claude/settings.json`; prosjektmappa har ingen innstillingsfil, og ingen managed-settings finnes. 3) `docs/ai-prompts/2026-09-24.md` (committet 24.09 kl. 22:05) har 14 instruksjoner ordrett fra kl. 22:05 til 23:57, hver med sluttmarkøren og Utført-linje. Fila sier selv at instruksjonene fra tidligere den dagen hentes inn i 9.2. Det finnes ingen dagsfil for 21.–23.09. Under `.logs/` er den eldste loggen fra 28.10, og `issues.md` nevner ikke 21.–24.09. Under `_bmad-output/` har memloggen til PRD-en og memloggen til arkitekturen 63 og 22 linjer som nevner 21.–24.09, men ingen sluttmarkør, ingen kodeblokk og ingen «Kjør denne»: de er referater, ikke instruksjonene ordrett. 4) Commits på main, i norsk tid, alle med samme forfatter: 21.09 70 (17:37–23:26), 22.09 34 (10:36–22:58), 23.09 61 (10:41–23:36), 24.09 83 (17:58–23:57). Uklart: øktloggen har 14 meldinger fra 24.09 kl. 22:05 der 13 har sluttmarkøren, mens dagsfila har 14 med markøren; om det er samme 14, er ikke slått opp. Om meldingene uten markør er instruksjoner eller korte svar, er ikke slått opp. Mangler: instruksjonene fra 21.–24.09 før kl. 22:05 finnes bare i øktloggene på denne PC-en, ikke i repoet, og eventuelle økter på den andre maskinen i gruppen er ikke sjekket.

*Avgjort 2026-11-06 kl. 14:55 (gruppens svar):* alle de 122 meldingene fra brukeren i øktloggene 21.–24.09, før 24.09 kl. 22:05, skrives ordrett i utkast utenfor repoet, merket med om de har sluttmarkøren, og det som ikke bør stå offentlig, flagges. Ingenting committes før gruppen har lest utkastene og sagt hva som kan stå i repoet.

*Avgjort 2026-11-06 kl. 15:13 og 15:21 (gruppens svar):* i stedet for alle de 122 meldingene kommer 15 instruksjoner fra 21.–24.09 ordrett, de som satte en regel eller avgjorde noe, og én kort linje om hver av de andre. I meldingen 23.09 kl. 21:07 byttes de rå EODHD-tallene med [tall fjernet] (regel 16). Gruppen leser utvalget og linjene før noe committes, og resten blir bare i øktloggene og i `_privat/`.

*Rettet 2026-11-06 (gruppens svar kl. 17:25):* de rå EODHD-tallene sto i meldingen 23.09 kl. 21:35, ikke kl. 21:07, som linja over sier. Feilen kom fra instruksjonen, og svaret kl. 17:25 gjelder: kl. 21:07 tas med ordrett som den er, fordi den avgjorde plan B, og kl. 21:35 får bare en kort referatlinje uten tall. Utvalget er fortsatt 15. I 24.09 kl. 18:37 byttes medianvolumet med [tall fjernet]. Sitatene fra faglærerstaben, navnet på faglæreren, domenene og navnene i brevet 22.09 kl. 17:25 står alt i sporede filer på main, og står ordrett.

*Lest 2026-11-06 kl. 19:27 (gruppen):* `_privat/9-2-utkast/utvalg.md`. Det står ikke noe merke om lesingen i fila; se svaret kl. 19:54 under instruksjonen kl. 19:50 i `docs/ai-prompts/2026-11-06.md`.

*Avgjort 2026-11-06 kl. 19:47 (gruppens svar):* linja «Avgjorde» under 23.09 kl. 21:07 rettes før commit til «Det hentes ikke fra NewsWeb før Euronext har svart, og faglærer kontaktes ikke direkte. Product Brief skal si det og beskrive plan B, som ble avgjort kl. 19:57. Forslagene ble godkjent kl. 21:26.» Meldingen står ordrett.

*Rettet 2026-11-06 (gruppens svar kl. 19:47):* plan B ble avgjort 23.09 kl. 19:57, så «fordi den avgjorde plan B» i linja om svaret kl. 17:25 over stemmer ikke. Feilen kom fra rådet, som skrev svaret, og utvalget er det samme. Slått opp i utkastet for 23.09 uten å skrive ut tekst: meldingen kl. 19:57 sier at plan B er avgjort, og meldingen kl. 21:26 godkjenner forslagene med rettelser, og én av dem retter ordet «stoppet». Av de 122 meldingene er 3 linjer 22.09 satt inn av Claude Code da et svar ble avbrutt.

### Story 9.3: Arbeidsmønsteret

Som **sensor**, vil jeg forstå hvem som bestemte hva, så jeg kan vurdere hvordan
KI ble brukt og ikke bare at den ble brukt.

**Oppfyller:** — *(emnesiden, «hvordan KI ble brukt»)* · **Begrenses av:** ingen AD-er

**Kontroll — hva den ferdige storyen inneholder:**
- En kort beskrivelse i `docs/ai-prompts/README.md`: en rådgivende KI-økt uten
  tilgang til repoet, en byggeøkt med tilgang, og et menneske som relé mellom dem
  *Rettet 2026-10-03 (kontrollen 26.09, E22):* rådgivningsøkta hadde ikke tilgang
  til repoet de første dagene, men har lest det offentlige repoet gjennom sin egen
  kopi siden 23.09 (`docs/ai-prompts/README.md`, «Arbeidsmønsteret»)
- En tabell over hva som avgjøres av hvem
- Hvorfor mønsteret ble valgt
- **Tilfeller begge veier, med kilde.** Reléet går begge veier, og beskrivelsen
  skal vise det:
  - *Rådgivningsøkta tok feil, og feilen ble fanget:* `legal@oslobors.no` som
    adresse til Euronext (PRD-memloggen, 21.09), og «basen er gjenoppbyggbar»,
    som ble funnet ved å lese FR-408 helt ut (arkitekturmemloggen, 22.09)
  - *Rådgivningsøkta korrigerte byggeøkta:* byggeøkta skrev EODHD-utkastet med
    **fire** spørsmål (`0945818`, 20.09). Rådgivningsøkta avgjorde at det skulle
    sendes **ett** (`reflection-log.md`, 20.–21.09, «Det motsatte gjelder også»).
    Svaret kom på under ett døgn. Dette er en rettet vurdering, ikke en rettet
    faktafeil — et tilfelle der rådgivningsøkta fanget en faktafeil byggeøkta
    hadde skrevet, er ikke funnet med kilde
- **Ville feilet hvis:** beskrivelsen bare sa at mønsteret virker. Da mangler
  gangene det ikke virket, og det er dem refleksjonen trenger

**Én økt:** ja. Kort.

### Story 9.4: Relevanseksperimentet, del 1 — utvalg, innsamling og merking

*Lagt til 2026-09-24.* Ingen story dekket del 1, mens briefen og PRD §7 setter
innsamling og merking til uke 39–40. **Eier: Joakim.**

Som **gruppe**, vil vi ha et testsett på ~50 medieartikler fra åtte selskaper,
merket for hånd, så del 2 har noe å kjøre KI-klassifiseringen mot.

**Oppfyller:** suksessmålet «Relevanseksperiment», del 1 (PRD §7, punkt 5,
lukket 26.09) · **Begrenses av:** regel 6 og 16 i `CLAUDE.md` *(rettet
2026-09-26: her sto «åpent punkt 5»)*

**Kontroll — hva den ferdige storyen inneholder:**
- Utvalgskriteriene skriftlig **før** innsamlingen: hvilke åtte selskaper, hvor
  mange artikler per selskap, og hva som teller som at en artikkel handler om
  selskapet
- Kalltallet kontrolleres med den **første** forespørselen: to tickere, med
  `/api/user` lest før og etter. Differansen avgjør om ~40 eller ~80 kall er
  riktig (`malinger.md` §7.2). Ingen kall uten avtale (regel 6)
- Artiklene ligger bare lokalt, i `data/`. Ingen titler eller utdrag i sporede
  filer (regel 16)
- Merkingen gjøres for hånd, én vurdering per artikkel, før noen modell ser
  artiklene
- **Ville feilet hvis:** kriteriene ble skrevet etter at artiklene var sett. Da
  er utvalget tilpasset det som ble funnet

**Én økt:** nei. Merkingen tar tid.

*Endret 2026-09-25:* kontrollen med to tickere i den første forespørselen er
byttet ut. Den måler hva en forespørsel med flere tickere koster, og det
trenger vi ikke når hvert selskap hentes for seg. Prisen for én ticker er målt:
5 kall (`malinger.md` §7.2). I stedet leses `/api/user` før og etter hver
forespørsel, og koster en forespørsel noe annet enn 5 kall, stopper vi før
neste. Budsjettet er åtte forespørsler, ~40 kall. Se
`prds/prd-G74-lund-osen-2026-09-20/relevanseksperiment.md` §2.

### Story 9.5: Relevanseksperimentet, del 2 — KI-kjøringen

*Utgår fra 2026-10-06 (Marians beslutning kl. 21:11, `prd.md` §7).* Del 2 kjøres ikke, fordi nyhetene kan brukes privat, men ikke i en app som kan bli tilgjengelig for andre, og henvendelsene om dem er ikke besvart. Del 1 står og brukes i refleksjonsrapporten. Storyen står som den var.

*Lagt til 2026-09-27, fra prioriteringen samme dag.*

Som **gruppe**, vil vi kjøre KI-klassifiseringen på de merkede artiklene, så refleksjonsrapporten kan vurdere KI med tall.

**Oppfyller:** suksessmålet «Relevanseksperiment», del 2 · **Begrenses av:** regel 6 og 16 i `CLAUDE.md`, betingelse 4

**Kontroll — hva den ferdige storyen inneholder:**
- Tjenesten er valgt i 4.1, og betingelse 4 er dokumentert før noe sendes
- KI-en får samme kriterier og tekst som merkingen (§4 og §7 i `prds/prd-G74-lund-osen-2026-09-20/relevanseksperiment.md`), og resultatet regnes som §5 sier, uansett utfall
- Artiklene og svarene ligger bare i `data/`. Bare tallene føres i sporede filer
- **Ville feilet hvis:** kriteriene eller prompten ble justert etter at svarene var sett

**Avhenger av:** 4.1. **Én økt:** nei.

### Story 9.6: Product brief v8 etter plan B

*Lagt til 2026-10-06, fra tilbakemeldingen på briefen ([`tilbakemelding-product-brief.md`](tilbakemelding-product-brief.md), `d363002`).*

Som **gruppe**, vil vi ha en brief som beskriver appen vi leverer, så sensor kan følge veien fra brief til kode uten å møte børsmeldinger som ikke er i v1.

**Oppfyller:** punkt 1 og 2 under «Neste steg for gruppen» i tilbakemeldingen · **Begrenses av:** regel 17 i `CLAUDE.md`, FR-608

**Kontroll — hva den ferdige storyen inneholder:**
- v8 erstatter v7 i `product-brief.md` og får taggen `arbeidskrav-product-brief-v8`. v7 står urørt i sin tag. Øverst står kort hva som er endret mot v7. v8 er ikke lengre enn v7, telt som i regel 17
- Scope: børsmeldinger og kommende hendelser står under «Utenfor v1», med svaret fra Euronext som grunn. «Inne i v1» skiller kjernen som skal bli ferdig uansett (oversikten og aksjedetaljen med regelbasert signal, i demoen) fra trinnene etter, i rekkefølge
- Solution: det v7 hadde som reserveplan under «Data og kilder», er nå planen. KI-laget forklarer signalet ut fra fortegn, styrke, retning og antall (avgjort 04.10), og briefen sier hvilken modell som er standard og hva den koster (FR-608). Demoen med oppdiktede selskaper er versjonen sensor bruker, og alt i v1 kan vises der, også med KI av
- «KI-bidrag i drift» er skrevet om til et sjekkbart kriterium for KI-laget etter plan B
- Minst ett kriterium for at beregningene er riktige: kjente kursserier gir forhåndsberegnet styrke og retning, sporbart til testene med håndlagde serier i `tests/test_signalberegning.py`. De bruker korte vinduer, og de ekte parameterne dekkes av kontrollregningen for hånd i `malinger.md` §6. Den gjenstår, og briefen sier ikke at den er gjort
- **Ville feilet hvis:** v8 lovet noe som ikke er i v1, eller taggen for v7 ble flyttet

**Avhenger av:** ingen. Gjøres før 3.1, så demoen og briefen beskriver samme app. **Én økt:** ja.

*Lagt til 2026-10-06:* kontrollregningen i `malinger.md` §6 er gjort for EQNR 05.10 og stemmer (`55a1165`), så v8 kan vise til den.

*Lagt til 2026-10-06, Marians beslutning:* v8 lover ikke lenker til NewsWeb eller Oslo Børs, men kan nevne lenken til investorsiden (10.5).

*Lagt til 2026-10-06:* v8 er lagt inn i `product-brief.md` i `52023c9`, med taggen `arbeidskrav-product-brief-v8`, etter at Marian og Joakim leste utkastet og sa ja.

### Story 9.7: Linter og formatterer i CI

*Lagt til 2026-10-17, gruppens svar kl. 22:38, 22:41 og 22:42 (instruksjonen kl. 23:13).*

Som **gruppe**, vil vi at ruff finner ubrukte importer, rot i importene og vanlige feil før en commit, og at CI stopper det som slipper gjennom, så sensor ser kode som er formattert på én måte og sjekket av et verktøy.

**Oppfyller:** svaret kl. 22:38–22:42 under «Prioritering» · **Begrenses av:** regel 8 og 19 i `CLAUDE.md`, AD-8

**Kontroll — hva den ferdige storyen inneholder:**
- ruff er en utviklingsavhengighet i `uv.lock`, og reglene står i `pyproject.toml`. Bare regler som finner feil eller rot: pyflakes (`F`), importene (`I`) og bugbear (`B`), ikke smak
- Først én commit med `ruff format` på `src/` og `tests/`, uten endring i oppførsel, så én commit per regelgruppe
- CI kjører `ruff check` og `ruff format --check`, og en test gjør det samme, så `uv run pytest` feiler lokalt også
- README («Tester»), `docs/kvalitetssikring.md` og `CLAUDE.md` sier at ruff kjøres før en commit
- `src/meldinger.py` sier i docstringen at den ikke brukes i v1 (plan B), og at den er beholdt med testene
- **Ville feilet hvis:** en ubrukt import eller en linje som ikke er formattert, slapp gjennom testene

**Avhenger av:** ingen. **Én økt:** ja.

*Lagt til 2026-10-17 kl. 23:41:* ruff er i CI og i pytest, flettet i `faaa36c`, PR #62 (spesifikasjonen `spec-9-7-linter-og-formatterer-i-ci.md`). Reglene er pyflakes, importene og bugbear, med B905 slått av. CI var grønn på head-en `4cf27a9` (kjøring 39071749356) og på main (39071843876).

### Story 9.8: Kopien `.agents/skills/` tas bort

*Lagt til 2026-10-18, gruppens svar kl. 00:03 (instruksjonen kl. 11:40).*

Som **gruppe**, vil vi at BMAD-skillene ligger én gang i repoet, så sensor ikke finner 242 filer som er kopier, og så rotmappa bare har det vi bruker.

**Grunnen:** BMAD ble satt opp for Claude Code og Codex 15.09 (`59a90a2`). Installasjonen la de samme skillene i `.claude/skills/` for Claude Code og i `.agents/skills/` for Codex, 242 filer hver, med likt innhold. Gruppen bruker bare Claude Code.

**Oppfyller:** svaret kl. 00:03 under «Prioritering», raden «Ryddighet i repoet» i `docs/vurderingsmatrise.md` · **Begrenses av:** regel 8, 10 og 19 i `CLAUDE.md`, AD-8

**Kontroll — hva den ferdige storyen inneholder:**
- a) De 242 filene under `.agents/` er tatt ut av git, og `git diff` mot main er tom under `.claude/skills/`. Blir det igjen en lokal `.agents/` med bare `__pycache__`, slettes den; ellers står den, og det sies fra
- b) `_bmad/_config/manifest.yaml` har bare `claude-code` under `ides`, så en ny BMAD-installasjon ikke legger kopien inn igjen
- c) «Mappestruktur» i README-en nevner bare `_bmad/` og `.claude/skills/` (regel 19), og `.agents/` er tatt ut av unntaket i lekkasjesjekken i `.github/scripts/morgensjekk.py`
- d) En test i `tests/test_ryddighet.py`: ingen fil under `.agents/` er sporet i git (uten git hoppes den over), og manifestet har bare `claude-code`
- e) `.gitignore`: delen for Next.js fra malen er tatt bort (`.next/`, `out/`, `.vercel/`, `.turbo/`, `*.tsbuildinfo`, `next-env.d.ts` og loggene for npm, yarn og pnpm, som `*.log` dekker). `node_modules/`, `dist/` og `build/` står. Kommentarene er på norsk, og `test_ryddighet.py` består
- f) `.env.example` sier at det er tre variabler å sette i `.env`, ikke én, og at en full henting bruker 16 av de 20 kallene
- **Ville feilet hvis:** en fil under `.agents/` ble lagt inn i git igjen, eller `codex` kom tilbake under `ides` i manifestet

**Avhenger av:** ingen. **Én økt:** ja.

*Lagt til 2026-10-18 kl. 12:09:* kopien `.agents/skills/` er tatt bort, flettet i `b5395e9`, PR #65 (spesifikasjonen `spec-9-8-agents-kopien-bort.md`). Manifestet har bare `claude-code`, og `tests/test_ryddighet.py` har åtte nye tester, også for README-en, morgensjekken, `.gitignore` og `.env.example`. CI var grønn på head-en `76eae1c` (kjøring 39117952490) og på main (39118029686).

### Story 9.9: Dokumenttestene i én kommando

*Lagt til 2026-11-10 (gruppens svar 09.11 kl. 17:37):* punktet fra 08.11 i `issues.md` om at de seks dokumenttestene ikke dekker alle testene som leser README-en, bygget i ekstravinduet 09.11 (PR #130, `spec-9-9-dokumenttestene.md`).

Som **gruppe**, vil vi kjøre alle testene som leser dokumentene, med én kommando, så en commit som bare endrer et dokument, ikke gir rød CI.

**Oppfyller:** regel 19 og 23 i `CLAUDE.md`, `docs/kvalitetssikring.md` · **Begrenses av:** AD-8

**Kontroll — hva den ferdige storyen inneholder:**
- `uv run pytest --dokumentene` kjører testmodulene der koden peker på README-en, `docs/` eller `_bmad-output/`, også gjennom en hjelpemodul i `tests/`
- En vakt i hele settet feiler når en modul åpner et dokument uten å være med i kommandoen
- **Ville feilet hvis:** `test_aksjesiden_8_20a.py` eller en av de seks fra 24.10 falt utenfor kommandoen

**Avhenger av:** ingen. **Én økt:** ja.

*Avgjort 2026-11-09 kl. 17:37 (gruppens svar):* alle seks forslagene i spesifikasjonen er godtatt, så testene for dokumentene er `uv run pytest --dokumentene` fra flettingen av #130. Rådet anbefalte det. Svaret er ført etter instruksjonen kl. 21:41 i `docs/ai-prompts/2026-11-09.md`.

### Story 9.10: De lave funnene fra 10.6, 8.8, 8.11b og 3.4h

*Lagt til 2026-11-10 (gruppens svar 09.11 kl. 17:37):* de lave funnene fra `issues.md`, bygget i ekstravinduet 09.11 (PR #132, `spec-9-10-de-lave-funnene.md`), som en samlet opprydding.

Som **gruppe**, vil vi rette de lave funnene som står åpne fra fire storyer, så de ikke blir liggende til innleveringen.

**Oppfyller:** BH7 og ECH11, VG10 i 10.6, BH8 og ECH8 i 8.8, BH4 og ECH4 i 8.11b, ECH7 og BH16 i 3.4h · **Begrenses av:** AD-8, NFR-06

**Kontroll — hva den ferdige storyen inneholder:**
- Bryteren ved «Børsdagen kort fortalt» tar med sorteringen tilbake
- En test med en liste på 14 aksjer: hentingen lager teksten om dagen, og siden viser den
- Aksjesiden leser vurderingene én gang, og kursene i vinduet for bransjelistene leses i én spørring
- **Ville feilet hvis:** sorteringen ble borte etter bryteren, eller bransjelistene fikk andre medianer

**Avhenger av:** 10.6, 8.8 og 8.11b. **Én økt:** ja.

*Avgjort 2026-11-09 kl. 17:37 (gruppens svar):* forslagene i spørsmål 1 og 3–7 i spesifikasjonen er godtatt. På spørsmål 2 (ECH14 i 10.6) anbefalte rådet a, men gruppen valgte c: neste kveld lages teksten for forrige børsdag når den mangler og hovedindeksen nå er der. Det bygges senere, og ECH14 står åpent som lav. Rådet anbefalte resten. Svaret er ført etter instruksjonen kl. 21:41 i `docs/ai-prompts/2026-11-09.md`.

### Story 8.28: «De 15 mest omsatte» som ferdig liste

*Lagt til 2026-11-12, etter tillegg 2 til 9.11 (kl. 20:10) og gruppens svar 12.11 kl. 20:04 og 20:06:* spørsmål 15 i spesifikasjonen for 9.11. «De 15 mest omsatte» står i FR-412 og bygges som egen story. Rådet anbefalte 9.12, og gruppen valgte å bygge lista. 8.26 og 8.27 er tatt av åpne grener. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-8-28-de-15-mest-omsatte.md`, med spørsmålene og forslagene.

Som **bruker**, vil jeg kunne starte fra de mest omsatte aksjene på hele børsen, ikke bare fra én bransje, så lista mi følger de mest likvide uten at jeg velger dem én og én.

**Oppfyller:** FR-412 · **Begrenses av:** NFR-06, `AD-3`, `AD-10`, regel 19

**Kontroll — hva testen ser etter:**
- «De 15 mest omsatte» står først under «Start fra en ferdig liste», med antallet, og går til «Er du sikker?», som sier hele børsen og bransjen ved hver aksje
- Lista er de 15 med høyest median omsetning fra den samme målingen som bransjelistene, bare målte aksjer med en bransje, uten kravet om åtte bransjer
- «Bruk denne lista» følger hver aksje med sin egen bransje
- Likt i demoen og den ekte versjonen, og `docs/hjelp.md` sier det
- **Ville feilet hvis:** lista hadde flere enn 15, en aksje uten måling eller bransje, en annen rekkefølge enn omsetningen, eller en aksje ble fulgt med en annen bransje enn sin egen (`tests/test_de_15_mest_omsatte_8_28.py`)

**Avhenger av:** 8.11, 8.11b, 8.22. **Én økt:** ja.

*Lagt til 2026-11-13:* 8.28 er squash-flettet med PR #153 i `c8ad6f4c` kl. 21:51, låst til head-en `baaa5168` (main med 8.26, 8.27, 3.7, 10.11 og 8.19 flettet inn), etter tillegg 2 til 9.11 i `docs/ai-prompts/2026-11-12.md` og det felles tillegget i `docs/ai-prompts/2026-11-13.md`. 8.26 hadde flyttet de ferdige listene til steg 3 i «Din egen liste», så «De 15 mest omsatte» står først blant brikkene der, og setningen bak «?» gjelder hele børsen. Hele settet i CI (run 43504332042), etter gruppens svar 13.11 kl. 18:24: 5739 bestått og 99 hoppet over i jobben `pytest`, og alle jobbene grønne. Spesifikasjonen: [`spec-8-28-de-15-mest-omsatte.md`](../implementation-artifacts/spec-8-28-de-15-mest-omsatte.md).

### Story 9.11: PRD-en etter tilbakemeldingen fra faglærer 12.11

*Lagt til 2026-11-12, etter instruksjonen kl. 18:03 og gruppens svar 12.11 kl. 18:00:* en ny versjon av `prd.md` med gjeldende tekst, slik briefen fikk versjon 8 i 9.6. Rådet anbefalte det. Tilbakemeldingen står i [`tilbakemelding-prd.md`](prds/prd-G74-lund-osen-2026-09-20/tilbakemelding-prd.md) (`29cf2874`). Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-11-prd-etter-tilbakemeldingen.md`, med spørsmålene og forslagene.

Som **den som skal lage UX, stories eller tester**, vil jeg lese hvert krav som én gjeldende tekst med konsekvenser en test kan sjekke, så jeg ikke bygger etter en setning som ikke gjelder lenger.

**Oppfyller:** 4.1–4.5 og §5 i tilbakemeldingen · **Begrenses av:** regel 5, 13, 16, 17 og 20 i `CLAUDE.md`, NFR-06

**Kontroll — hva den ferdige storyen inneholder:**
- `prd.md` før omskrivingen står urørt i taggen `prd-vurdert-2026-11-12`, på `10265324`
- Hvert FR og NFR har én gjeldende tekst og «*Konsekvenser:*», med de samme ID-ene. Brukerreisen UJ-1, ordlista, tabellen «Kjerne, ekstra og senere», SM-1–SM-9 med krav, og plan A i vedlegg A
- Alle «Rettet»- og «Lagt til»-linjene og kommentaren om status står ordrett i `prd-endringslogg.md`, ordnet etter krav og dato, med tabellen over tilbakemeldingen øverst. Resonnement som ikke er krav, står i §13 i `begrunnelser.md`
- Kodenavnene og commitene som gikk ut av kravene, står i tabellen under, der de ikke sto i arkitekturen eller her fra før
- **Ville feilet hvis:** et «Rettet» eller «Lagt til» sto igjen i `prd.md`, endringsloggen hadde et annet antall enn taggen, et krav manglet konsekvenser eller en ID fra taggen, et SM manglet ID eller krav, eller en lenke til et anker i `prd.md` ikke virket (`tests/test_prd_9_11.py`)

**Avhenger av:** ingen. **Én økt:** ja.

**Navn og commits som gikk ut av kravene.** Disse sto i kravene i taggen og ikke i arkitekturen eller `epics.md` fra før:

| Navn eller commit | Krav i taggen | Hva det er |
|---|---|---|
| `/boersometer` | FR-106 | Siden for børsometeret, story 8.6 (`7f1c1f09`) og 8.6b (`7f6d9e4c`) |
| `238ef186` | FR-109 | Hjelpefeltet, story 8.0f, PR #102 |
| `24849dd9` | FR-104, FR-202 | Hovedindeksen som stiplet linje i kursgrafen, story 2.9c, PR #64 |
| `2a84142d` | FR-408 | Første henting på dagtid og unntaket fra `AD-7`, story 2.3c, PR #87 |
| `676fbc8b` | FR-413, NFR-01 | Målingen av omsetning i jobben, story 2.13 |
| `bygg_soeyler`, `bygg_soeyler_perioden` | FR-105 | Søylene bare for aksjene med kurs for tabellens dag |
| `eldre_enn_nyeste` | FR-104 | «hentet» under navnet, story 1.4c |
| `med_perioden`, `egne_dager` | FR-104 | Raden med aksjens egen siste dag, også ved en periode, story 8.17b |
| `sidens_dato`, `sidens_siste` | FR-104 | Den eldste dagen i overskriften, og den nyeste for indeksen og søylene |
| `data/logg/kveldshenting-<dato>.log` | FR-401 | Loggen fra kveldsjobben, story 2.3d |
| `spec-2-13-maalingen-av-omsetning.md` | FR-413 | Rekkefølgen i målingen av omsetning |
| `src/migrasjoner/0002_vurdering.sql` | FR-408 | Tabellen `vurdering`, uten kolonnen for meldinger |
| `src/tilstand.py` | FR-409 | Tilstandene, også «ikke i lista» |
| `issuerSign`, `issuerName`, `category`, `publishedTime` | FR-501 | Feltene i NewsWeb-målingene, plan A (`malinger.md`) |

*Avgjort 2026-11-12 kl. 20:04 og 20:06 (gruppens svar):* alle 20 forslagene i spesifikasjonen godtas som bygget, med tre avgjørelser. Min liste får sitt eget krav, FR-111, i 9.11 (spørsmål 14). «De 15 mest omsatte» står i FR-412 og bygges i natt som egen story i Epic 8 (spørsmål 15). Tabellen står med ja for FR-411, og 3.4 settes til done i dokumentrunden etter prøven på ny PC fredag (spørsmål 16). PR #150 flettes i natt, sist, etter 8.19 og lista. Rådet anbefalte alt utenom at lista bygges, som gruppen valgte. Svaret er ført etter tillegg 1 og 2 kl. 20:10 i `docs/ai-prompts/2026-11-12.md`.

*Rettet 2026-11-14 (story 9.13):* tillegg 3 til 2.17 (kl. 21:15 i `docs/ai-prompts/2026-11-14.md`) setter 3.4 til done før prøven på ny PC. Prøven står som et punkt i `issues.md` og som gjenstår i vurderingsmatrisen (spørsmål 1 i `spec-9-13-dokumentrunden-etter-v1-1.md`).

*Rettet 2026-11-15 (gruppens svar 15.11 kl. 05:20, spørsmål 1 i `spec-9-13-dokumentrunden-etter-v1-1.md`, rådet anbefalte det):* avgjørelsen over står. 3.4 er tilbake i review og settes til done i dokumentrunden etter README-prøven, ikke før.

*Lagt til 2026-11-13:* 9.11 er squash-flettet med PR #150 i `ef802733` kl. 22:47, låst til head-en `7f2edbce` (main med 8.26, 8.27, 3.7, 10.11, 8.19 og 8.28 flettet inn). Det skjedde etter instruksjonen 12.11 kl. 18:03 og tillegg 1 og 3–6 i `docs/ai-prompts/2026-11-12.md`, og tillegg 8 og det felles tillegget i `docs/ai-prompts/2026-11-13.md`. Steg 2 førte flettingene inn i kravteksten, lest i koden 13.11. Hele settet ble kjørt i CI (run 43512687583), etter gruppens svar 13.11 kl. 18:24: 5751 bestått og 100 hoppet over i jobben `pytest`, og alle jobbene grønne. Spesifikasjonen: [`spec-9-11-prd-etter-tilbakemeldingen.md`](../implementation-artifacts/spec-9-11-prd-etter-tilbakemeldingen.md).

### Story 9.12: Rådordene i alle malene, taggene i CI og technology.md

*Lagt til 2026-11-12, etter tillegg 2 til 9.11 (kl. 20:10) og gruppens svar 12.11 kl. 20:04 og 20:06:* punkt 26 i §8 i PRD-en og spørsmål 11 og 18 i spesifikasjonen for 9.11. Rådet anbefalte 9.12. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-12-raadordene-i-alle-malene.md`, med spørsmålene og forslagene.

Som **gruppe**, vil vi at én test går gjennom alt appen viser etter ordene i rådlista, så et råd ikke kan komme inn i en mal uten at testen feiler.

**Oppfyller:** NFR-06, forslaget i 4.2 i tilbakemeldingen 12.11, punkt 26 i §8 · **Begrenses av:** regel 17 og 19 i `CLAUDE.md`

**Kontroll — hva den ferdige storyen inneholder:**
- `tests/test_raadordene_9_12.py` går gjennom malene, hjelpetekstene, omvisningen og `hjelp.js` etter `RAAD` i `src/ki_kontroll.py`, med unntakene og grunnene i testen
- Jobben `pytest` i CI henter taggene, så testen av endringsloggen mot taggen kjører der
- `technology.md` fra faglærer er lenket under «Dokumentene», som en referanse som beskriver et annet prosjekt
- **Ville feilet hvis:** et ord fra rådlista sto i noe appen viser utenfor en nektende setning eller notatene om tenkte kjøp og salg, eller testen ikke leste alle malene

**Avhenger av:** ingen. Flettes etter 9.11. **Én økt:** ja.

*Avgjort 2026-11-12 kl. 20:44 (gruppens svar):* forslagene i spesifikasjonen for 9.12 godtas som bygget, og 9.12 flettes uten nytt stopp, sist av alle, etter bildene av appen i README-en (3.3k). Rådet anbefalte det. Svaret er ført etter tillegg 7 til 9.11 kl. 20:52 i `docs/ai-prompts/2026-11-12.md`.

*Lagt til 2026-11-14:* 9.12 er squash-flettet med PR #152 i `e537345f` kl. 06:25, låst til head-en `8cfaef22` (main med 8.19, 8.28, 9.11, 8.29 og 3.3k flettet inn), sist i køen etter Utført-linja for 3.3k, slik tillegg 7 til 9.11 sier (`docs/ai-prompts/2026-11-12.md`). Punkt 26 i §8 i PRD-en er lukket, og NFR-06 sier at testen finnes. Testen fant «følges med» fra 8.28 på siden «Er du sikker?», og setningen er skrevet om uten nye unntak. Hele settet ble kjørt i CI (run 43560865780), etter gruppens svar 13.11 kl. 18:24: 5808 bestått og 99 hoppet over i jobben `pytest`, og alle jobbene grønne. Spesifikasjonen: [`spec-9-12-raadordene-i-alle-malene.md`](../implementation-artifacts/spec-9-12-raadordene-i-alle-malene.md).

### Story 9.13: Dokumentrunden etter v1.1

*Lagt til 2026-11-14, etter tillegg 3 til 2.17 (kl. 21:15) og gruppens svar 14.11 kl. 17:45 og 21:07:* rådet anbefalte det. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-13-dokumentrunden-etter-v1-1.md`.

Som **gruppe**, vil vi at statusene, de åpne punktene og vurderingsmatrisen stemmer med det som er flettet til main etter v1.1, så det som gjenstår, er lett å se.

**Oppfyller:** regel 19 i `CLAUDE.md` · **Begrenses av:** bare dokumenter, README-en og testene for dem, ingen kode i `src/`

**Kontroll — hva den ferdige storyen inneholder:**
- 3.4 og 8.2 er done i `sprint-status.yaml`, spesifikasjonene og her, med en datert linje om hvorfor
- Hvert åpent punkt i `.logs/marian-osen/issues.md` er sjekket mot main, med en tabell i spesifikasjonen
- «Status 14.11.2026» i `docs/vurderingsmatrise.md` med bevisene fra 12.–14.11
- **Ville feilet hvis:** et testnavn i matrisen ikke fantes (`test_hver_test_dokumentene_nevner_finnes`), eller 3.4, 8.2 eller 9.13 ble satt til done uten rad i kvalitetssikringen (`test_hver_ferdige_spesifikasjon_har_en_rad`). Lenkene i matrisen og bevisene i `issues.md` er sjekket for hånd og i gjennomgangen, ikke av en test

**Avhenger av:** 2.17. **Én økt:** ja.

*Lagt til 2026-11-14:* 9.13 er squash-flettet med PR #158 i `5afabbc9` kl. 22:53, låst til head-en `ee756c36`, etter tillegg 3 i `docs/ai-prompts/2026-11-14.md`, uten nytt ja. CI var grønn i alle jobbene (run 43644459699). Spørsmål 3–18 i spesifikasjonen venter på gruppens svar, og punktene de gjelder, står åpne i `issues.md`.

*Avgjort 2026-11-15 kl. 05:20 (gruppens svar):* alle forslagene i spørsmål 1–18 i spesifikasjonen godtas, utenom spørsmål 1. Gruppen holder fast ved avgjørelsen 12.11 kl. 20:04 og 20:06, så 3.4 er tilbake i review og blir done når README-prøven er tatt og ført. Rådet anbefalte det. Svarene står under hvert spørsmål i spesifikasjonen, og punktene i `issues.md` følger dem.

### Story 9.14: Kontrollrunden etter v1.1

*Lagt til 2026-11-16, etter instruksjonen 15.11 kl. 23:38 i `docs/ai-prompts/2026-11-15.md` og gruppens svar 15.11 kl. 23:36 («Sjekk og rett klare feil»):* rådet anbefalte det. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-14-kontrollrunden-etter-v1-1.md`.

Som **gruppe**, vil vi at basen, dokumentene og koden er sjekket mot main etter v1.1, og at klare feil i dokumentene er rettet, så det vi leverer, stemmer med det appen gjør.

**Oppfyller:** regel 3, 12, 19 og 22 i `CLAUDE.md` · **Begrenses av:** ingen endringer i `src/`, ingenting slettes, `data/db/ose.db` leses bare

**Kontroll — hva den ferdige storyen inneholder:**
- Basen sjekket på en kopi med appens egne funksjoner: kveldsradene regnet på nytt, KI-tekstene mot visningen og kontrollen i dag, og radene; sha256 lik før og etter
- README-en, dokumentene i `docs/`, den gjeldende teksten i PRD-en, `epics.md`, `sprint-status.yaml` og `issues.md` sjekket mot main, og klare feil rettet med Rettet-linje der regelen krever det
- Koden, malene og testene lest for tekster som motsier v1.1, TODO og FIXME, og kode og filer som ikke brukes; ryddekandidatene som spørsmål
- Funnene med grad og kilde i spesifikasjonen, og spørsmål med forslag for alt som ikke er en klar feil

**Avhenger av:** 2.17, 9.13. **Én økt:** ja.

*Lagt til 2026-11-16:* PR #160 flettes ikke før gruppen har svart på spørsmål 1 og 2 i spesifikasjonen, som er på middels (regel 25). De klare feilene i dokumentene er rettet på grenen, og de andre funnene står som spørsmål med forslag.

*Avgjort 2026-11-16 kl. 09:51 (gruppens svar):* forslagene i spørsmål 2–11 i spesifikasjonen godtas. Spørsmål 1 (FR-601) rettes i dag i en egen liten story i epicen til 2.17. For spørsmål 2 står 8.1 som done, og spesifikasjonen for 8.1 og kvalitetssikringen rettes når brukertest 2 er ført. For spørsmål 6 har §8 og SM-9 i PRD-en fått en setning om svarene 14.11 og 15.11. Spørsmål 12: ryddingen tas etter innleveringen, og ingenting slettes nå. Rådet anbefalte alle svarene. Svarene står under hvert spørsmål i spesifikasjonen, og er ført etter instruksjonen kl. 09:52 i `docs/ai-prompts/2026-11-16.md`.

*Lagt til 2026-11-16:* 9.14 er squash-flettet med PR #160 i `19d37f80` kl. 11:45, låst til head-en `930deda1`, etter instruksjonen kl. 09:52 i `docs/ai-prompts/2026-11-16.md`, uten nytt ja. CI var grønn i alle jobbene (run 43850770160). Spørsmål 1 og 2 var besvart, så ingen funn på middels sto åpne. Spørsmål 1 bygges i 2.18, og 2, 4, 10, 11 og 12 venter, som svarene sier, og står i `issues.md`.

### Story 9.15: Meldingene etter v1.1 og det som ikke brukes

*Lagt til 2026-11-16, etter instruksjonen kl. 15:39 i `docs/ai-prompts/2026-11-16.md` og gruppens svar 16.11 kl. 15:39 på spørsmål 10, 11 og 12 i 9.14:* rådet anbefalte det. Svaret endrer svaret kl. 09:51 («etter innleveringen»). Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-15-meldingene-og-det-som-ikke-brukes.md`.

Som **gruppe** vil vi at meldingene fra hentingen sier det v1.1 gjør med en dag uten kveldsrad, og at kode som ikke brukes noe sted, er tatt bort, så det vi leverer, ikke motsier seg selv.

**Oppfyller:** spørsmål 10 og 11 i 9.14 · **Begrenses av:** 2.17 (FR-401, FR-408, AD-7), regel 16, 22 og 23

**Kontroll — hva den ferdige storyen inneholder:**
- D1–D4: meldingene i `_stoppet_ved_midnatt` og `_kan_skrives_til` i `src/fetch_prices.py`, docstringen i `src/tilstand.py` og utskriften fra `--les-inn` sier at en dag uten kveldsrad får signalet regnet i ettertid, med en test for hver som feilet mot teksten før rettingen
- D5–D10: `MinneNotatlagerMedKjoep` og `RETNINGENE` er tatt bort etter et søk i hele repoet; det testene bruker, ikonfilene som `src/ikon.py` lager, og `src/meldinger.py` (Epic 6) står med grunn
- Ingen bilder endret, og ingen endring i hva hentingen gjør

**Avhenger av:** 2.17, 9.14. **Én økt:** ja.

*Lagt til 2026-11-17:* 9.15 er squash-flettet med PR #162 i `9fea9fc8` kl. 11:07, låst til head-en `c040f478`, etter steg 2 i instruksjonen kl. 21:50 i `docs/ai-prompts/2026-11-16.md`, uten nytt ja. Gruppens svar 16.11 kl. 18:51 på spørsmål 1 (BH1): ikonfilene står. CI var grønn i alle jobbene (run 44060835062), med 5872 bestått og 99 hoppet over i jobben `pytest`. Alle de 18 bildene ble tatt på nytt og er byte for byte de samme, så ingen bilder er endret.

### Story 9.16: Flere brukerreiser i PRD-en

*Lagt til 2026-11-17, etter instruksjonen etter gruppens svar 16.11 kl. 20:22 i `docs/ai-prompts/2026-11-16.md` (design og UX før brukertest 2):* rådet anbefalte det. Skrevet etter at appen ble bygget. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-16-flere-brukerreiser.md`.

Som **gruppe** vil vi at §1 i PRD-en har flere brukerreiser enn UJ-1, slik at brukertest 2 og vurderingen kan se hvem appen er for også utenfor hovedflyten.

**Oppfyller:** steg 1 i instruksjonen etter svaret 16.11 kl. 20:22 · **Begrenses av:** regel 3, 11, 19 og 20

**Kontroll — hva den ferdige storyen inneholder:**
- UJ-2 (Min liste med notater for en som kommer tilbake) og UJ-3 (KI av og på) i §1, i samme form som UJ-1: en person, stegene, Climax, Edge, kravene og suksessmålet
- Hvert steg sjekket mot malene og testene på main, med kilde i spesifikasjonen
- En linje i `prd-endringslogg.md`, og ingen kode endret

**Avhenger av:** 2.18, 8.21, 8.27, 9.11. **Én økt:** ja.

*Lagt til 2026-11-17:* 9.16 er squash-flettet med PR #163 i `7d4a331c` kl. 13:14, låst til head-en `61db61e0`, etter beskjeden fra rådet kl. 12:32 i `docs/ai-prompts/2026-11-17.md`, uten nytt ja. Gruppens svar kl. 12:32 og 12:39: SM-10 og SM-11 i §7, målt i brukertest 2. CI var grønn i alle jobbene (run 44080174325), med 5876 bestått og 99 hoppet over i jobben `pytest`.

### Story 9.17: En heuristisk evaluering av demoen

*Lagt til 2026-11-17, etter instruksjonen etter gruppens svar 16.11 kl. 20:22 i `docs/ai-prompts/2026-11-16.md` (design og UX før brukertest 2):* rådet anbefalte det. Laget etter at appen ble bygget. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-17-heuristisk-evaluering.md`.

Som **gruppe** vil vi ha en heuristisk evaluering av demoen før brukertest 2, så vi vet hvilke brukbarhetsproblemer som finnes, og kan svare på små rettinger før testen.

**Oppfyller:** steg 2 i instruksjonen etter svaret 16.11 kl. 20:22 · **Begrenses av:** regel 3, 16, 19 og 22, og FR-411

**Kontroll — hva den ferdige storyen inneholder:**
- Oversikten, aksjesiden, Min liste, Innstillinger, «Vis meg rundt», hjelpen og visningen på 390 px er gått gjennom mot de ti heuristikkene (Nielsen), bare i demoen
- Hvert funn har heuristikken, siden, grad (lav, middels eller høy) og et forslag, i et nytt dokument i `docs/`, med rader i `docs/ux-logg.md` og en lenke fra README-en
- Ingen kode endret; små rettinger er forslag til gruppen

**Avhenger av:** 8.2, 8.9, 8.21, 8.27, 2.18. **Én økt:** ja.

*Lagt til 2026-11-17:* 9.17 er squash-flettet med PR #164 i `fc70bdf3` kl. 14:01, låst til head-en `ba17be8e`, etter beskjeden fra rådet kl. 13:19 i `docs/ai-prompts/2026-11-17.md`, uten nytt ja. Gruppens svar kl. 13:03–13:13: HE2, HE3, HE5, HE8, HE9 og HE10 og gruppens HE14–HE17 rettes før brukertest 2 i en egen story, HE1 blir et spørsmål i testen, og resten venter. CI var grønn i alle jobbene (run 44087764478), med 5876 bestått og 99 hoppet over i jobben `pytest`.

### Story 9.18: Rettingene før brukertest 2

*Lagt til 2026-11-17, etter instruksjonen om rettingene før brukertest 2 og beskjeden kl. 14:16 i `docs/ai-prompts/2026-11-17.md`, og gruppens svar 17.11 kl. 13:03–13:33 på spørsmålene i 9.17:* rådet anbefalte svarene. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-18-rettingene-foer-brukertest-2.md`.

Som **gruppe** vil vi rette funnene fra den heuristiske evalueringen som gruppen valgte før brukertest 2, så testen måler appen uten hindrene vi alt kjenner.

**Oppfyller:** svarene 17.11 kl. 13:03–13:33 i 9.17, og HE18 · **Begrenses av:** regel 3, 16, 19, 21, 22 og 23, NFR-06, og ingen ny migrasjon før testen

**Kontroll — hva den ferdige storyen inneholder:**
- HE2, HE3, HE5, HE8, HE9, HE10 og HE14–HE18 er rettet, hver med en test som feilet mot koden før rettingen
- Hjelpen, `docs/hjelp.md`, «Vis meg rundt» og kravene i `prd.md` sier det samme som appen, med en linje i endringsloggen der et krav endres
- En datert linje per funn i `docs/heuristisk-evaluering.md` og `docs/ux-logg.md`, og spørsmålet om HE1 under «Brukertest 2» i `docs/brukertest.md`
- Ingen ny migrasjon

**Avhenger av:** 9.17, 8.21, 8.22, 8.25, 8.26. **Én økt:** nei.

*Lagt til 2026-11-17:* 9.18 er squash-flettet med PR #165 i `9bf8769e` kl. 17:20, låst til head-en `dfcebde8`, etter beskjeden fra rådet kl. 16:21 i `docs/ai-prompts/2026-11-17.md`, uten nytt ja. HE2, HE3, HE5, HE8, HE9, HE10 og HE14–HE18 er rettet, hver med en test, og HE15 er lukket som alt bygget (gruppens svar kl. 16:19). Bildene i `docs/appen/` tas på nytt i en egen liten story rett etter 9.18. CI var grønn i alle jobbene (run 44123485449), med 5926 bestått og 99 hoppet over i jobben `pytest`.

### Story 9.19: Grensen på 640–760 px og bildene av appen

*Lagt til 2026-11-17, etter instruksjonen om grensen og bildene i `docs/ai-prompts/2026-11-17.md` og gruppens svar 17.11 kl. 16:19 og 18:23:* spørsmål 4 og VG1 i 9.18. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-19-grensen-og-bildene.md`.

Som **gruppe** vil vi at styrken og retningen står bare én gang i tabellen i alle bredder, og at bildene av appen viser rettingene fra 9.18, så README-en og brukertest 2 viser appen slik den er.

**Oppfyller:** spørsmål 4 og VG1 i 9.18 · **Begrenses av:** regel 3, 16, 19, 21, 22 og 23, og ingen ny migrasjon før testen

**Kontroll — hva den ferdige storyen inneholder:**
- Styrken og retningen står bare én gang i tabellen i alle bredder, med en test i nettleseren
- Bildene i `docs/appen/` og `docs/appen/mobil/` er tatt på nytt fra grenen i demoen, og avtrykkene er regnet ut fra dem, med bildene før og etter på en egen bildegren
- Svarene kl. 18:23 og VG1 i spesifikasjonen for 9.18, og en linje i UX-loggen om grensen

**Avhenger av:** 9.18, 3.3k. **Én økt:** ja.

*Lagt til 2026-11-17:* 9.19 er squash-flettet med PR #166 i `fced670f` kl. 21:28, låst til head-en `b5f5b77b`, etter instruksjonen om grensen og bildene i `docs/ai-prompts/2026-11-17.md`, uten nytt ja. Styrken og retningen står bare én gang i alle bredder (bruddene i tabellboksen), seks bilder av appen er tatt på nytt, og README-en viser ikke lenger bildene fra mobil i en egen pil (gruppens svar kl. 18:26). CI var grønn i alle jobbene (run 44168092781), med 5975 bestått og 99 hoppet over i jobben `pytest`.

*Lagt til 2026-12-04 (story 9.32, gruppens svar 04.12 kl. 18:42–18:48):* svaret 17.11 kl. 18:26 er erstattet for README-en: setningen «Mobil kommer kanskje senere, fordi appen bare svarer på denne maskinen.» er tatt ut av avsnittet «Første gang», og står bare i linja om bildene fra smal skjerm. `docs/installasjon.md` har setningen som før.

### Story 9.20: PRD-en mot faglærers rubrikk

*Lagt til 2026-11-17, etter instruksjonen om PRD-en mot rubrikken i `docs/ai-prompts/2026-11-17.md` og gruppens svar 17.11 kl. 12:29 («Rett alt, ID-ene står»), 13:03, 13:10 og 13:40:* rådet anbefalte dem. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-20-prd-mot-rubrikken.md`.

Som **den som skal lage UX, stories eller tester** vil jeg kunne lese i PRD-en hva som gjelder nå, uten å lete i historikken, så kravene kan brukes direkte.

**Oppfyller:** tilbakemeldingen fra faglærer 12.11 (punkt 1–7) og svarene 17.11 · **Begrenses av:** regel 3, 11, 12, 13, 14, 19 og 20; ingen ID endres; ingen kode i `src/`

**Kontroll — hva den ferdige storyen inneholder:**
- `prd.md` med «Slik leser du PRD-en», uten status og prosess i §7 og §8, med krav for det som er bygget uten krav, FR-407 i §4.4 og FR-603 med regelen om målingen
- En sporingsfil for hver ID, låst av en test, og en liste over [ANTAKELSE] og [FORELØPIG]
- Svarbrevet til faglærer og «Teknologi og nøkler», lenket fra README-en

**Avhenger av:** 9.11, 9.16–9.19. **Én økt:** nei.

*Lagt til 2026-11-18:* 9.20 er squash-flettet med PR #167 i `307109e9` kl. 11:02, låst til head-en `a9da567f`, etter instruksjonen om PRD-en mot rubrikken i `docs/ai-prompts/2026-11-17.md`, uten nytt ja. PRD-en har «Slik leser du PRD-en», nye krav FR-112, FR-208, FR-209 og FR-415, FR-407 i §4.4 og FR-603 med regelen om målingen. Sporingsfila, svarbrevet og «Teknologi og nøkler» er nye. CI var grønn i alle jobbene (run 44280715580), med 5987 bestått og 99 hoppet over i jobben `pytest`.

### Story 9.21: Bildene av spørsmålet før sletting og lenken tilbake

*Lagt til 2026-11-18, etter instruksjonen om svarene i 9.20 og bildene i `docs/ai-prompts/2026-11-18.md` og gruppens svar 17.11 kl. 22:18 på spørsmål 1 i 9.19:* rådet anbefalte svarene kl. 11:49. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-21-bildene-av-he2-og-he14.md`.

Som **den som leser README-en før brukertest 2** vil jeg se spørsmålet før et notat slettes og lenken tilbake i «Signalet dag for dag», så rettingene fra 9.18 synes der appen vises fram.

**Oppfyller:** spørsmål 1 i 9.19 · **Begrenses av:** regel 3, 16, 19 og 22; ingen kode i `src/` og ingen ny migrasjon

**Kontroll — hva den ferdige storyen inneholder:**
- To nye bilder fra demoen i `docs/appen/`, vist i README-en ved notatene og ved aksjesiden, med alt-tekst og tekst under
- Rekkefølgen, avtrykkene og testene for bildene i README-en følger med, og bildene ligger på en egen bildegren
- Ingen bilder fra mobil i README-en

**Avhenger av:** 9.18, 9.19. **Én økt:** ja.

*Lagt til 2026-11-18:* 9.21 er squash-flettet med PR #168 i `0c2ab7d2` kl. 13:11, låst til head-en `a858fe63`, etter instruksjonen om svarene i 9.20 og bildene i `docs/ai-prompts/2026-11-18.md`, uten nytt ja. README-en viser bildene av spørsmålet før et notat slettes og lenken tilbake i «Signalet dag for dag». CI var grønn i alle jobbene (run 44300672153), med 5987 bestått og 99 hoppet over i jobben `pytest`.

### Story 9.22: Morgensjekken uten falske alarmer, «51 børsdager» og ett navn på sletteknappen

*Lagt til 2026-11-18, etter instruksjonen om oppgavene for brukertest 2 og tre små rettinger i `docs/ai-prompts/2026-11-18.md` og gruppens svar 18.11 kl. 11:42, 11:49, 16:01 og 21:27:* rådet anbefalte rettingene, men for knappen anbefalte det å vente til etter brukertest 2, og gruppen valgte i dag. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-22-morgensjekken-og-to-rettinger.md`.

Som **gruppen som leser morgensjekken og bruker appen i brukertest 2** vil vi at sjekken bare merker det som er feil, og at appen bruker de samme ordene overalt, så et merke betyr noe og personen i testen ikke møter to navn på samme knapp.

**Oppfyller:** spørsmål 7 i 9.20, spørsmål 1 i 9.21 og punktene om morgensjekken i `issues.md` · **Begrenses av:** regel 3, 16, 19, 20 og 22; ingen ny migrasjon, og den planlagte oppgaven «Morgensjekk OSE Signal» endres ikke

**Kontroll — hva den ferdige storyen inneholder:**
- Morgensjekken teller instruksjonene og Utført-linjene i dagsfilene, kjenner taggen v8, har unntak med grunn for de kjente .json-filene og plassholderne, og teller bare gruppens commits for regel 20
- «51 børsdager» i FR-101 og i kilden i hjelpetekstene, med en linje i endringsloggen
- Samme navn på sletteknappen ved et notat med kjøp og salg som i spørsmålet, med bildene, avtrykkene og bildegrenen
- En test for hver retting, som feiler før rettingen

**Avhenger av:** 9.20, 9.21. **Én økt:** ja.

*Lagt til 2026-11-19:* 9.22 er squash-flettet med PR #169 i `7480e72c` 19.11 kl. 00:16, låst til head-en `1557ff5e`, etter instruksjonen om oppgavene for brukertest 2 og tre små rettinger i `docs/ai-prompts/2026-11-18.md`, uten nytt ja. Morgensjekken merker ikke lenger dagsfilene, taggen v8, de kjente plassholderne og commitene utenfor gruppen, FR-101 og kilden sier «51 børsdager», og knappen ved et notat med kjøp og salg heter som spørsmålet. CI var grønn i alle jobbene (run 44418120615), med 6002 bestått og 99 hoppet over i jobben `pytest`.

### Story 9.23: «51 børsdager» i koden og norsk tid i morgensjekken

*Lagt til 2026-11-19, etter instruksjonen om de to spørsmålene fra 9.22 i `docs/ai-prompts/2026-11-19.md` og gruppens svar 19.11 kl. 09:59:* rådet anbefalte å vente med begge til kodegjennomgangen etter brukertest 2, men gruppen valgte å ta dem nå. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-23-boersdager-og-norsk-tid.md`.

Som **gruppen som leser koden og morgensjekken** vil vi at kommentarene sier «børsdager» der FR-101 gjør det, og at klokkeslettene i morgensjekken står i norsk tid også når vi kjører den på Windows, så vi ikke må regne om en time.

**Oppfyller:** spørsmål 1 og 2 fra 9.22 og de to punktene i `issues.md` · **Begrenses av:** regel 3, 16, 20 og 22; ingen bilder og ingen ny migrasjon, og den planlagte oppgaven «Morgensjekk OSE Signal» endres ikke

**Kontroll — hva den ferdige storyen inneholder:**
- «51 børsdager» i kommentaren øverst i `src/fetch_prices.py` og i docstringen i `tests/test_fetch_prices.py`, og bare der
- «HEAD paa GitHub» og de andre klokkeslettene fra git i morgensjekken i norsk tid, også på Windows, og som før på GitHub
- En test for hver retting, som feiler før rettingen

**Avhenger av:** 9.22. **Én økt:** ja.

*Lagt til 2026-11-19:* 9.23 er squash-flettet med PR #170 i `3c7cbcfa` kl. 11:44, låst til head-en `bcf60783`, etter instruksjonen om de to spørsmålene fra 9.22 i `docs/ai-prompts/2026-11-19.md`, uten nytt ja. Kommentaren i `src/fetch_prices.py` og docstringen i testen sier «51 boersdager», uten ø som resten av teksten der, og morgensjekken skriver klokkeslettene fra git i norsk tid også på Windows. CI var grønn i alle jobbene (run 44507229045), med 6017 bestått og 99 hoppet over i jobben `pytest`.

### Story 9.24: UX-dokumentene, DESIGN.md og EXPERIENCE.md

*Lagt til 2026-11-22, etter instruksjonen kl. 14:46, som føres i `docs/ai-prompts/2026-11-22.md`, og gruppens svar 16.11 kl. 20:22 og 20.11 kl. 18:00:* rådet anbefalte det. Det som manglet i kursets steg om design og UX, var en samlet UX-spesifikasjon. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-24-ux-dokumentene.md`.

Som **gruppe** vil vi ha én samlet UX-spesifikasjon, med hvordan appen ser ut (`DESIGN.md`) og hvordan den virker (`EXPERIENCE.md`), så designet og opplevelsen kan leses ett sted, med kildene og testene som låser dem.

**Oppfyller:** steget om design og UX i kurset · **Begrenses av:** NFR-06 (også i teksten), regel 3, 11, 16, 19 og 22, og FR-411

**Kontroll — hva den ferdige storyen inneholder:**
- `DESIGN.md` og `EXPERIENCE.md` fra `bmad-ux` (headless, Create), med appen slik den er og uten nye designvalg; der kildene er uenige eller tause, står et åpent spørsmål til gruppen
- Hver del viser til kilden, kravet eller storyen, og til testen som låser det, der den finnes
- De åpne funnene fra den heuristiske evalueringen og brukertest 1, og hva brukertest 2 skal vise
- En lenke i README-en under «Dokumentene», og dokumentene nevnt i leveranselista og vurderingsmatrisen der UX står
- Ingen kode i `src/`, ingen migrasjon og ingen nye bilder

**Avhenger av:** 9.16, 9.17, 9.18, 9.21. **Én økt:** ja.

*Lagt til 2026-11-22:* 9.24 er squash-flettet med PR #173 i `737ea494` kl. 16:21, låst til head-en `9c3dfb89`, etter instruksjonen kl. 14:46, som er ført i `docs/ai-prompts/2026-11-22.md`, uten nytt ja. CI var grønn i alle jobbene (run 45037144698), med 6124 bestått og 99 hoppet over i jobben `pytest`. Dokumentene har 13 åpne spørsmål i `DESIGN.md` (D1–D13) og 8 i `EXPERIENCE.md` (E1–E8), som gruppen svarer på.

### Story 9.25: Svarene på E1, E2, E4, E5 og E6 i UX-dokumentene

*Lagt til 2026-11-22, etter instruksjonen kl. 18:33 i `docs/ai-prompts/2026-11-22.md` og gruppens svar kl. 18:23:* rådet ville vente med E1, E2, E4, E5 og E6 til etter brukertest 2, men gruppen valgte å ta dem nå. Svarene på D1–D13, E3, E7 og E8 står som daterte linjer på main. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-25-svarene-paa-ux-spoersmaalene.md`.

Som **bruker i brukertest 2** vil jeg at appen bruker de samme ordene og det samme klokkeslettet overalt, og at omvisningen forklarer alle valgene i Innstillinger, så jeg ikke møter to navn på det samme.

**Oppfyller:** E1, E2, E4, E5 og E6 i `EXPERIENCE.md`, FR-602 · **Begrenses av:** NFR-06, regel 3, 16, 19, 20, 21 og 22

**Kontroll — hva testen ser etter:**
- «Min liste» der Min liste sa «lista» om aksjene med stjerne (E1)
- «kl. 22» i malene kommer fra `TIDSGRENSE`, som i stripa, og testen ser også på malene (E2)
- Oversikten skriver «Modell: {modell}, {tjeneste}», som aksjesiden (E4, FR-602)
- Steget i omvisningen ved søkefeltet sier «ticker», og ordlista har ordet (E5)
- Omvisningen i Innstillinger har et steg for «Notater» (E6)
- **Ville feilet hvis:** en av de fem rettingene manglet; hver har en test som feilet før rettingen

**Avhenger av:** 9.24. **Én økt:** ja.

*Lagt til 2026-11-22:* 9.25 er flettet. PR #174 er squash-flettet i `c0192467` kl. 20:56, låst til head-en `8803a598`, uten nytt ja. CI var grønn i alle fire jobbene (run 45060734980), med 6140 bestått og 99 hoppet over i jobben `pytest`. Spørsmålene 1–3 i spesifikasjonen venter på gruppens svar.

### Story 9.26: Skjermene i OSE Signal, ordnet etter epic og story

*Lagt til 2026-11-22, etter instruksjonen kl. 19:06 i `docs/ai-prompts/2026-11-22.md` og gruppens svar kl. 19:05:* rådet anbefalte siden, og gruppen valgte at et vindu lager den i repoet nå. Den kan justeres senere. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-26-skjermene.md`.

Som **faglærer eller sensor** vil jeg se skjermene i OSE Signal ordnet etter epic og story, med det kontrollen sjekket under hvert bilde, så jeg kan se hva hver story ga uten å starte appen.

**Oppfyller:** gruppens svar 22.11 kl. 19:05 · **Begrenses av:** NFR-06, regel 3, 16, 19, 20 og 22; ingen kode i `src/` og ingen migrasjon

**Kontroll — hva den ferdige storyen inneholder:**
- `docs/skjermene.md`, ordnet etter epic og story, med antallet epics, storyer og bilder øverst
- Ett til to bilder fra demoen per story med egen skjerm, 1280 px brede, i `docs/skjermene/`, og én linje for storyene uten skjerm
- En kort tekst fra kontrollen under hvert bilde, med lenke til spesifikasjonen
- Mappa under 15 MB, og testene for siden og bildene
- En lenke i README-en under «Dokumentene», og siden nevnt i vurderingsmatrisen under «Design og brukeropplevelse»

**Avhenger av:** 9.25. **Én økt:** ja.

*Lagt til 2026-11-23:* 9.26 er flettet. PR #175 er squash-flettet i `16b74c35` kl. 00:20, låst til head-en `485dff7d`, uten nytt ja. CI var grønn i alle fire jobbene (run 45082122376), med 6150 bestått og 99 hoppet over i jobben `pytest`. Spørsmålene 1 og 2 i spesifikasjonen venter på gruppens svar.

### Story 9.27: Statusene i «Dine egne aksjer» og «Følg en aksje» regner dagen

*Lagt til 2026-11-23, etter instruksjonen kl. 14:50 i `docs/ai-prompts/2026-11-23.md` og gruppens svar kl. 14:49:* rådet ville vente med spørsmål 3 i 9.25 til etter brukertest 2, men gruppen valgte å ta det nå. Svarene på spørsmål 1 og 2 i 9.25 og på begge i 9.26 står som daterte linjer på main. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-27-statusene-regner-dagen.md`.

Som **bruker i brukertest 2** vil jeg at statusen ved en aksje jeg har valgt eller fjernet, sier hvilken dag hentingen tar den, så den ikke sier «i kveld» etter at kveldens henting er ferdig, eller en lørdag.

**Oppfyller:** spørsmål 3 i 9.25 (svaret 23.11 kl. 14:49), FR-412, FR-415 · **Begrenses av:** NFR-06, NFR-08, regel 3, 16, 19, 20, 21 og 22; ingen ny migrasjon

**Kontroll — hva testen ser etter:**
- Statusene sier «i kveld» på en børsdag før kl. 22
- Etter kveldsjobben sier de neste børsdag: «i morgen», eller ukedagen
- En lørdag sier de «mandag», også når basen mangler fredagen, fordi ønskene bare tas i bruk på en børsdag
- Klokkeslettet kommer fra `TIDSGRENSE`, som i 9.25
- **Ville feilet hvis:** statusene sa «i kveld» etter jobben eller en lørdag; testen feilet før rettingen

**Avhenger av:** 9.25. **Én økt:** ja.

*Lagt til 2026-11-23 (gruppens svar kl. 22:25 på spørsmålene i spesifikasjonen):* på en børsdag sier statusene «i kveld» helt til midnatt, også etter første kjøring av kveldsjobben, fordi en senere kjøring samme kveld tar ønsket. Rådet anbefalte «i morgen», som stripa; gruppen valgte «i kveld». Det andre punktet i kontrollen over, «Ville feilet hvis» og «etter at kveldens henting er ferdig» i storyen gjaldt til svaret. Aksjesiden, merknaden i Min liste, «Er du sikker?» og «Fjerner du aksjen før hentingen …» i «Følg en aksje» sier samme dag som statusen, og hjelpen følger med. I demoen står «i kveld» fast, som før.

*Lagt til 2026-11-24:* 9.27 er flettet. PR #176 er squash-flettet i `93b26f50` kl. 00:22, låst til head-en `fa6b59b7`, uten nytt ja. CI var grønn i alle fire jobbene (run 45287053341), med 6192 bestått og 99 hoppet over i jobben `pytest`. AA1 fra gjennomgangen etter svarene, en aksje som tas inn av en senere kjøring og står som «Hentet» uten kurser, er flyttet til story 9.28 (gruppens svar 23.11 kl. 23:27).

### Story 9.28: En egen aksje som er tatt inn uten kurser, står ikke som «Hentet»

*Lagt til 2026-11-24, etter instruksjonen kl. 23:29 i `docs/ai-prompts/2026-11-23.md` og gruppens svar 23.11 kl. 23:27 på spørsmål 4 i 9.27:* AA1 fra gjennomgangen etter svarene i 9.27 er flyttet hit. Rådet anbefalte å vente til etter brukertest 2, men gruppen valgte nå. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-28-tatt-inn-uten-kurser.md`.

Som **bruker som følger en aksje sent en børsdag** vil jeg at appen sier at aksjen er tatt inn og når kursene kommer, så jeg ikke leser «Hentet» om en aksje uten kurser, eller at EODHD ikke ga kurser når ingen har spurt.

**Oppfyller:** AA1 i 9.27 (svaret 23.11 kl. 23:27), FR-412, FR-415 · **Begrenses av:** NFR-06, NFR-08, AD-3, AD-10, regel 3, 16, 19, 20, 21 og 22; ingen ny migrasjon, og hentingen endres ikke

**Kontroll — hva testen ser etter:**
- En egen aksje som er tatt inn uten kurser og ikke er forsøkt hentet, står som «Tatt inn. Kursene kommer ved hentingen …», med dagen regnet som i 9.27
- «?» ved «Oppdatert» og siden for aksjen sier ikke at EODHD ikke ga kurser, eller at appen slutter å følge den
- En aksje EODHD faktisk ikke ga kurser for, har teksten som før
- Forskjellen ses av det som alt er lagret: en rad i `vurdering` fra dagen aksjen kom inn
- **Ville feilet hvis:** en aksje som bare er tatt inn, sto som «Hentet» eller med teksten om EODHD; testen feilet før rettingen

**Avhenger av:** 9.27. **Én økt:** ja.

*Lagt til 2026-11-24 (gjennomgangen, ECH1 og ECH2):* statusen sier dagen etter at aksjen kom inn, «i morgen etter kl. 22» og så «i kveld etter kl. 22», også i helgen, fordi jobben går hver dag og et nytt forsøk henter aksjen en lørdag. Det avviker fra «neste børsdag» i svaret og står som spørsmål 1 i spesifikasjonen. Tekstene sier «kursene er ikke hentet ennå», ikke at ingen kall er brukt.

*Lagt til 2026-11-24:* 9.28 er flettet. PR #177 er squash-flettet i `4c5bfca8` kl. 13:31, låst til head-en `c94afa88`, uten nytt ja. CI var grønn i alle fire jobbene (run 45393142565), med 6222 bestått og 99 hoppet over i jobben `pytest`. Gruppens svar kl. 12:57: dagen blir som grenen regner den, dagen etter og ikke neste børsdag (rådet anbefalte det), og en aksje som tas ut og inn igjen (ECH5), rettes nå i story 2.21 (rådet anbefalte å vente til etter brukertest 2). Kjøringen som tar inn en aksje uten kall, ender med kode 1, så `LastTaskResult` kan stå som 1 en kveld der alt er i orden: spørsmål 3 i spesifikasjonen.

### Story 9.29: Fem krav der dokumentene var uklare, og Docker i README-en

*Lagt til 2026-12-02, etter instruksjonen 01.12 kl. 22:14 i `docs/ai-prompts/2026-12-02.md` og gruppens svar 01.12 kl. 22:14.* Rådet anbefalte én dokumentrunde etter brukertest 2, 04.12, og gruppen valgte å rette før testen. En dokumentstory uten kode i `src/`, med én ny testfil. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-29-uklare-krav-og-docker-i-readme.md`.

Som **sensor som holder appen opp mot kravene i PRD-en** vil jeg at kravet, tabellen i §2 og sporingen sier det samme om hva som er bygget, og at README-en viser kommandoen for demoen i Docker, så jeg ikke må lete eller gjette.

**Oppfyller:** gruppens svar 01.12 kl. 22:14 · **Begrenses av:** regel 3, 13, 19 og 20; ingen kode i `src/`, ingen migrasjon, og testen som låser svaret 12.11 om FR-414, endres ikke

**Kontroll — hva testen ser etter:**
- FR-414: sporingen viser testfila for tabellen og kommandoen fra 2.14, og at visningen i appen er senere til FR-207 er bygget
- FR-108: kravet sier at filteret ble tatt bort 11.11
- FR-408: kravet sier, som §2, at KI-tekst for små hull er senere
- FR-204 og FR-702: sporingen viser opphavet med `[ADOPTED <dato>]` og commiten, ikke en ny story
- Hver endring i `prd.md` har en Endret-linje i endringsloggen med den gamle teksten ordrett
- README-en har underpunktet «Med Docker» under «Prøv appen» i «Til faglærer», med kommandoene for demoen ordrett fra `docs/installasjon.md`, uten kodebokser og uten et femte punkt (gruppens svar 29.10 kl. 19:36 og 08.11 kl. 11:24 står)
  *Lagt til 2026-12-02 (gruppens svar kl. 01:19, rådet anbefalte det):* svaret 29.10 står. Svaret 08.11 kl. 11:24 erstattes bare for de to kommandoene i underpunktet, og «docker compose» er tatt ut av lista i `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil`, som i stedet krever at den bare står på den linja.
- **Ville feilet hvis:** statusen i sporingen ikke fulgte tabellen i §2, en testfil i sporingen ikke fantes, eller en kommando i «Med Docker» ikke sto i en boks i installasjonen; `tests/test_uklare_krav_9_29.py` feilet før rettingen

**Avhenger av:** 9.20, 2.14 og 3.3. **Én økt:** ja.

*Lagt til 2026-12-02:* 9.29 er flettet. PR #189 er squash-flettet i `f157672e` 02.12 kl. 01:51, låst til head-en `276ffa14` (main flettet inn i grenen), etter instruksjonene 01.12 kl. 22:14 og 02.12 kl. 01:21 i `docs/ai-prompts/2026-12-02.md` og gruppens svar 01.12 kl. 22:14 og 02.12 kl. 01:19. CI var grønn i alle fire jobbene (run 46781342927), med 6948 bestått og 101 hoppet over i jobben `pytest`. Etter svarene: «Med Docker» er et underpunkt under «Prøv appen» med de to kommandoene for demoen (vei a), «docker compose» er tatt ut av lista i `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil`, som i stedet krever at den bare står på den linja, og testfila `tests/test_uklare_krav_9_29.py` beholdes. Gjennomgangen med fire roller hadde 2 høye og 4 på middels, som er rettet, det siste etter gruppens svar. Gjennomgangen av testendringen hadde ingen på middels eller høy grad. Ingen kode i `src/` og ingen migrering. Docker er ikke bygget eller startet; README-prøven tas 05.–07.12 på en PC som aldri har hatt repoet.

### Story 9.30: Historien om designen kan finnes fra README-en

*Lagt til 2026-12-03, etter instruksjonen kl. 21:03 i `docs/ai-prompts/2026-12-03.md` og gruppens ønske 03.12.* Rådet anbefalte å bygge den 04.12 på dagtid, og gruppen valgte kvelden 03.12. En dokumentstory uten kode i `src/`, med én ny testfil. Den flettes først etter brukertest 2. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-30-historien-om-designen.md`. *Rettet 2026-12-03 (gruppens svar kl. 21:04 og 21:26):* brukertest 2 tas lørdag 05.12, så storyen kan flettes natt til fredag 04.12.

Som **leser som vil se hvordan designen ble til** vil jeg finne fra README-en hva KI foreslo, og hva gruppen valgte, endret eller avviste, så jeg ikke må sette det sammen fra seks filer selv.

**Oppfyller:** gruppens ønske 03.12 · **Begrenses av:** regel 3, 4, 11, 16, 19 og 20; ingen kode i `src/`, ingen regel i `designregler.md` endres, og de fire punktene under «Til faglærer» fra svaret 29.10 står

**Kontroll — hva testen ser etter:**
- `docs/designen.md` har fem eller seks daterte linjer i rekkefølge, hver med lenke til en fil som finnes
- README-en har underpunktet «Designen» under «Prosessen og KI-bruken» i «Til faglærer», og en linje under «Dokumentene»
- `designregler.md` og de to utdragene fra tavla sier at «rådet» er KI-assistenten i Claude-appen
- Raden «Design og brukeropplevelse» i vurderingsmatrisen sier hvem som foreslo, og hvem som valgte
- Kommentaren i `_kommandoene` i `tests/test_docker.py` sier det som gjelder etter 9.29
- **Ville feilet hvis:** fila manglet, en linje sto uten lenke eller i feil rekkefølge, eller underpunktet manglet; `tests/test_designen_9_30.py` feilet før rettingen

**Avhenger av:** 8.0d, 9.24 og 9.29. **Én økt:** ja.

*Lagt til 2026-12-04:* 9.30 er flettet. PR #190 er squash-flettet i `cf5a699e` 04.12 kl. 00:16, låst til head-en `974c3720` (main flettet inn i grenen), etter instruksjonen 03.12 kl. 21:03 og beskjedene samme kveld i `docs/ai-prompts/2026-12-03.md`. CI var grønn i alle fire jobbene (run 47202819050), med 6955 bestått og 101 hoppet over i jobben `pytest`. Etter gruppens svar 03.12 kl. 21:30 og 21:46 sier `docs/designen.md` at rådet tegnet designtavla etter gruppens bestilling, og at tavla ble laget 29.09 og endret til 13.10. Gjennomgangen med fire roller hadde 1 høy og 4 på middels, og den smale gjennomgangen 1 på middels; alle er rettet, to av dem etter gruppens svar. Ingen kode i `src/` og ingen migrering. Bilder av tavla kommer senere, i en egen liten story.

### Story 9.31: README-en ryddes, så «Til faglærer» står øverst

*Lagt til 2026-12-04, etter instruksjonen 03.12 kl. 22:03 i `docs/ai-prompts/2026-12-04.md` og gruppens svar 03.12 kl. 21:57 og 21:59.* Rådet anbefalte å rydde etter brukertest 2, så README-en bare endres én gang, og gruppen valgte nå. Bildene på en egen side anbefalte rådet. En dokumentstory uten kode i `src/`. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-31-readme-ryddes.md`.

Som **faglærer eller sensor som åpner repoet** vil jeg se «Til faglærer» rett under beskrivelsen, uten å bla forbi en lang tabell og fjorten bilder, så jeg finner veien inn med en gang.

**Oppfyller:** gruppens svar 03.12 kl. 21:57 og 21:59 · **Begrenses av:** regel 13, 16, 19 og 20; ingen kode i `src/`, ingen tekst fjernes eller skrives om utenom det flyttingen krever, og de fire punktene under «Til faglærer» fra svaret 29.10 står. Svaret 28.10 kl. 11:23 om at tabellen står uten knapp før «Til faglærer», er erstattet

**Kontroll — hva testen ser etter:**
- «Til faglærer» står rett under beskrivelsen og innholdslinja
- Tabellen «Demoen og den ekte versjonen» står bak en knapp, med samme innhold, og ankeret og linja over står synlig
- De 14 bildene står på `docs/appen/bilder.md`, uendret og i samme rekkefølge, med «Tilbake til README» øverst og nederst, og README-en har bildet av toppen og én linje med lenke og antallet
- **Ville feilet hvis:** et bilde manglet, hadde feil tekst eller sto i feil rekkefølge, et bilde sto igjen i README-en, linja hadde feil antall, «Til faglærer» sto etter tabellen, eller tabellen sto åpent; prøvd med seksten endringer uten å committe

**Avhenger av:** 3.3k, 3.5h, 9.29 og 9.30. **Én økt:** ja.

*Lagt til 2026-12-04:* 9.31 er flettet. PR #191 er squash-flettet i `5308b827` 04.12 kl. 18:30, låst til head-en `0f5b3de2` (main flettet inn i grenen), etter instruksjonen 03.12 kl. 22:03 og beskjedene 04.12 kl. 18:21 og 18:26 i `docs/ai-prompts/2026-12-04.md`. CI var grønn i alle fire jobbene (run 47386466454), med 6955 bestått og 101 hoppet over i jobben `pytest`. Etter gruppens svar 04.12 kl. 18:21 står bildet av toppen av oversikten rett etter «Til faglærer» (a), og svaret 05.11 kl. 12:14 og 12:20 er erstattet bare for plasseringen av bildet. Gjennomgangen med fire roller hadde 1 på middels, som gruppen svarte på, og 5 lave. Ingen kode i `src/` og ingen migrering.

*Lagt til 2026-12-04 (story 9.32, gruppens svar 04.12 kl. 18:42–18:48):* svaret 03.12 kl. 21:57 og 21:59 er erstattet for tre rader og navnet på knappen: Kurser, Trenger og KI-tekst står synlige rett under linja «Demoen og den ekte versjonen:», og de sju andre radene står bak knappen «Vis alle forskjellene». Ankeret og linja står som før, og ingen rad er endret.

### Story 9.32: README-runden etter 9.31, med kortere tabell, «Status» og underpunkter

*Lagt til 2026-12-04, etter instruksjonen kl. 18:53 i `docs/ai-prompts/2026-12-04.md` og gruppens svar 04.12 kl. 18:42–18:48.* Rådet anbefalte alle. En dokumentstory uten kode i `src/`, med én ny testfil. Den flettes ikke før brukertest 2 er tatt. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-32-readme-runden.md`.

Som **faglærer eller sensor som leser README-en** vil jeg se det viktigste i tabellen, i «Status» og under «Til faglærer» uten å lese lange avsnitt, så jeg finner det jeg trenger, og kan åpne resten når jeg vil.

**Oppfyller:** gruppens svar 04.12 kl. 18:42–18:48 · **Begrenses av:** regel 3, 13, 19 og 20; ingen kode i `src/`, ingen rad i tabellen og ingen punkter i «Status» skrives om, og en setning tas bare ut når det den sier, står et annet sted i README-en. Svarene 03.12 kl. 21:57 og 21:59 (tabellen bak knappen), 17.11 kl. 18:26 (mobil) og 12.11 kl. 16:23 og 16:24 (første setning i «Status», setningen om endringer i lista og rekkefølgen av radene) er erstattet bare for dette, med daterte linjer ved 9.31, 9.19 og 8.26. Svaret 20.10 kl. 10:14–10:19 om at «Status» står åpent (3.3h), er erstattet for listene, og svaret 28.10 kl. 11:23 gjelder igjen for tre rader, begge med daterte linjer. Svaret 03.12 kl. 21:30 om «etter gruppens bestilling» i «Designen» står, etter gruppens svar 04.12 kl. 21:58

**Kontroll — hva testen ser etter:**
- Tabellen «Demoen og den ekte versjonen» har radene Kurser, Trenger og KI-tekst synlige rett under linja, og de sju andre bak knappen «Vis alle forskjellene», alle ti ordrett som før og ingen to ganger
- Setningen om mobil står bare i linja om bildene fra smal skjerm
- «Med Docker» har de to kommandoene, adressen og setningen om nøkkelen og grafikkortet, og «Designen» sier at KI-assistenten tegnet forslaget og skissene, og at gruppen valgte og endret, med lenken
- «Status» begynner med «Versjon 1 er ferdig: 8 punkter ferdig, 8 ekstra ferdig, og README-prøven står igjen.», med tallene regnet av listene, og «Ferdig», «Ekstra, ferdig» og «Neste i v1» står bak hver sin knapp med de samme punktene
- **Ville feilet hvis:** en rad var borte, sto to ganger eller var endret, et punkt var borte eller kom til uten at tallet fulgte, en knapp manglet, setningen om mobil sto i «Første gang», en kommando var endret, eller lenken til designen eller en lenke under «Status» var borte; `tests/test_readme_runden_9_32.py` feilet før rettingen

**Avhenger av:** 9.29, 9.30 og 9.31. **Én økt:** ja.

*Lagt til 2026-12-04 (gruppens svar kl. 21:58, rådet anbefalte det):* avsnittet under «Status» beholder de fem tingene som ikke står andre steder i README-en, «etter gruppens bestilling» står igjen under «Designen» (svaret 03.12 kl. 21:30), og linja i «Status» sier «8 punkter ferdig, 8 ekstra ferdig». Der linjene over siterer linja, er det ordlyden etter dette svaret.

*Lagt til 2026-12-05:* 9.32 er flettet. PR #193 er squash-flettet i `e901ee89` 05.12 kl. 16:14, låst til head-en `12966574` (main med 9.33 flettet inn i grenen), etter at brukertest 2 var tatt, som instruksjonen 04.12 kl. 18:53 i `docs/ai-prompts/2026-12-04.md` sier. CI var grønn i alle fire jobbene (run 47533977674), med 6983 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen med fire roller hadde 5 på middels, rettet etter forslagene og gruppens svar 04.12 kl. 21:58, og den smale gjennomgangen 05.12 hadde fire lave, som er rettet. Storyen ble bygget av en egen byggeagent etter spesifikasjonen.

### Story 9.33: Jobben for dobbeltklikket i CI tåler køen for macOS

*Lagt til 2026-12-05, etter beskjedene 04.12 kl. 23:03 og 23:40 i dagsfila og gruppens svar 04.12 kl. 23:02 og 23:40; rådet anbefalte å sjekke først og flette etter brukertest 2.* Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-33-grensen-for-macos-jobben.md`, med lista over kjøringene.

Som **gruppe som leser CI for main** vil vi at jobben for dobbeltklikket på macOS ikke blir avbrutt mens den står i kø for en maskin, så en rød kjøring betyr at noe faktisk feilet.

**Oppfyller:** gruppens svar 04.12 kl. 23:02 · **Begrenses av:** regel 3, 12 og 20; ingen kode i `src/`, og jobbene `pytest` og `docker` endres ikke

**Kontroll — hva testen ser etter:**
- Jobben `dobbeltklikk` har `timeout-minutes: 45`
- Hvert steg i jobben har sin egen grense på høyst 10 minutter
- `pytest` og `docker` har 15 som før
- **Ville feilet hvis:** jobben hadde 15 igjen, eller et steg sto uten egen grense; testen feilet før rettingen

**Ikke bevist:** om grensen teller tiden i køen. Spesifikasjonen sier hva som vil vise det etter flettingen.

**Avhenger av:** 3.5a. **Én økt:** ja.

*Lagt til 2026-12-05:* 9.33 er flettet. PR #194 er squash-flettet i `373a5697` 05.12 kl. 15:18, låst til head-en `db3e9221`, etter at brukertest 2 var tatt, som beskjeden 04.12 kl. 23:03 i `docs/ai-prompts/2026-12-05.md` sier. CI var grønn i alle fire jobbene (run 47446989826), med 6974 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen med fire roller hadde 1 på middels, som er rettet. Om grensen teller tiden i køen, er ikke bevist: punktet om den første macOS-jobben som står i kø over 15 minutter, står åpent i «Kontroll».

### Story 9.34: README-en etter prøven 07.12

*Lagt til 2026-12-09, etter gruppens svar kl. 20:50, steg 3; rådet anbefalte det.* README-storyen fra rekkefølgen 08.12 kl. 17:44 og 21:43. Spesifikasjonen står i `_bmad-output/implementation-artifacts/spec-9-34-readme-etter-proeven.md`.

Som **faglærer som åpner README-en** vil jeg se demoen, den ekte versjonen, snarveien og Docker i hvert sitt korte avsnitt, så jeg vet hva jeg skal dobbeltklikke og hva den ekte versjonen trenger.

**Oppfyller:** gruppens svar 09.12 kl. 20:50 og teksten godkjent 09.12 kl. 00:22, og den delen av «Det som følger» etter README-prøven 07.12 (`docs/kvalitetssikring.md` §9) som er tekst · **Begrenses av:** regel 3, 13 og 19; ingen kode i `src/` eller `start/`

**Kontroll — hva testen ser etter:**
- «Til faglærer» har de fire avsnittene «Demoen», «Den ekte versjonen», «Snarvei» og «Med Docker Desktop» i den rekkefølgen, og så punktene «Testene», «Dokumentene» og «Prosessen og KI-bruken»
- Brukertestene er lenket under «Prosessen og KI-bruken»
- Kommandoene for Docker, som ikke lenger står i README-en, står i `docs/installasjon.md`
- **Ville feilet hvis:** et avsnitt manglet eller sto i en annen rekkefølge, en lenke fra før falt ut uten grunn, eller «docker compose» sto igjen i README-en

**Avhenger av:** 9.32. **Én økt:** ja.

*Lagt til 2026-12-09 (gruppens svar kl. 21:08, 21:20 og 21:56):* 9.34 er nå en vanlig story med kode. Det som står over om «ingen kode i `src/` eller `start/`», gjelder ikke lenger. Storyen har fått tre kodeendringer:
- KI-delen sier at modellen er klar og at teksten kommer ved neste henting, uten lenken, når startskriptet har skrevet `data/ki-modell-klar`.
- Vinduet for nøkkelen fra EODHD har tre nummererte linjer.
- «Feiler «Hent Gemma», prøv en gang til.» står i README-en og hjelpen.

README-en har også fått steget for ZIP-fila og avsnittet om navnet, med gruppens egne ord. Kontrollen har derfor fått tre punkter til:
- Siden lenker ikke til installasjonen når fila finnes.
- Vinduet har de tre linjene i rekkefølge.
- Navnet står ordrett rett etter beskrivelsen.

Storyen får én runde med fire roller (regel 25).

*Lagt til 2026-12-10 (gjennomgangen av 9.34, BL4 og AKF3):* gruppens svar 09.12 kl. 22:47, steg 2, mangler over. «Hent Gemma» venter høyst 2 minutter på Ollama rett etter en ny installasjon, i stedet for 30 sekunder, og vinduet skriver «Venter på at Ollama starter …» mens det venter. Setningen «Feiler «Hent Gemma», prøv en gang til.» over er tekst, ikke kode. Kontrollen har derfor to punkter til:
- Fristen er 120 sekunder rett etter en ny installasjon av Ollama, og 30 sekunder når Ollama fantes fra før.
- ZIP-steget står i «Til faglærer», i linja «Ekte kurser» og i installasjonen.
