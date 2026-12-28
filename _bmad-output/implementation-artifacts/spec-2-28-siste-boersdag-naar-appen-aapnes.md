---
title: 'Story 2.28: Siste børsdag når appen åpnes'
type: 'feature'
created: '2026-12-19'
updated: '2026-12-27T21:13'
status: 'review'
route: 'dispatch'
baseline_commit: '46b65544'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-19.md'
  - '{project-root}/src/fetch_prices.py'
  - '{project-root}/src/boersdag.py'
  - '{project-root}/src/vurderingsdata.py'
  - '{project-root}/src/ettertid.py'
  - '{project-root}/src/omsetning.py'
  - '{project-root}/start/start.ps1'
---

Skrevet 19.12 kl. 00:37 (`date`) på grenen `spec-2-28-siste-boersdag-utkast` i worktreen `G74-lund-osen-2-28`, som står på `df7842b3`
(`origin/main`). Utkastet kommer fra gruppens svar 19.12 kl. 00:30, oppgave B, i
`docs/ai-prompts/2026-12-19.md`.

**Status: ready-for-dev** (gruppens svar 20.12 kl. 21:29, rettet samme kveld etter at
main `515c0be4` var flettet inn i grenen). De fem spørsmålene er besvart: 1a, 2a, 3c, 4a
og 5a. Svarene står under «Svarene 20.12 kl. 21:29», og akseptkriteriene og testene
følger dem. Ingenting er bygget eller testet. Koden bygges først når gruppen sier fra.

*Rettet 2026-12-23 (AK4 i gjennomgangen, gruppens svar kl. 13:20):* status er review. Del 1 er
bygget på grenen `story-2-28-siste-boersdag` og er ikke pushet. Valg a (gruppens svar 22.12
kl. 11:55): bildet av forrige børsdag (`ForrigeDag`) tas ved starten av kjøringen, før noe
skrives, og gis til lagrene for `vurdering`, `ki_logg` og `reservetekst`. Etter ECH1 (svaret
kl. 13:35) ser hvert lager bare på sin egen tabell i bildet, og en start før kl. 22 lager
KI-tekstene for forrige børsdag når dagen har vurderinger, men ingen rader i `ki_logg`.

*Rettet 2026-12-20 (svaret kl. 21:29):* en henting bruker opptil **19 kall**, ikke 16:
lista har opptil `TAK = 18` aksjer (`src/valg.py` 34), hver aksje bruker ett kall
(`KALL_PER_AKSJE`, 55), og hovedindeksen ett (`INDEKSKALL`, 53). Hentingen regner
`behov = len(lista) + 1` (`src/fetch_prices.py` 2162). Med standardlista på 15 er det 16,
som utkastet sa. Regnestykkene under bruker 19, fordi det er det en full liste trenger.
Docstringen øverst i `fetch_prices.py` (3–6) sier fortsatt «16 kall per kjoering» og
rettes når storyen bygges.

Nummeret 2.28: 2.27 er den siste storyen i Epic 2 i `epics.md`. Storyen føres i
`epics.md` og `sprint-status.yaml` når den bygges.

Basen, kopiene og `data/` er ikke lest. Ingen API-kall er gjort.

## Storyen

Som **bruker som åpner appen om morgenen eller på dagtid** vil jeg se kursene og
signalet for den siste fullførte børsdagen, også når maskinen var av i går kveld. Siden
skal si ærlig hva som mangler og når det tidligst kan hentes. Og som **bruker som har
appen åpen om kvelden** vil jeg at dagens kurser kommer etter kl. 22, uten at jeg må
starte appen på nytt (punktet fra 17.12 kl. 21:28 i `issues.md`).

## Slik virker det i dag (slått opp 19.12 på `df7842b3`)

- **Tidskontrollen** (`src/fetch_prices.py` 1664–1698):
  - På en børsdag før `TIDSGRENSE` henter hentingen ingenting og bruker 0 kall.
  - Unntaket er første henting i en tom base (story 2.3c). Den henter forrige børsdag,
    `forrige_boersdag`.
  - En base som ikke er tom, får 0 kall, også når forrige børsdag mangler.
  - På en dag børsen er stengt, gjelder ikke kontrollen. Da henter den inneværende
    børsdag, `innevaerende_boersdag`. For eksempel henter en henting på lørdag fredagen.
- **Grensen:** `TIDSGRENSE = time(22, 0)` i `src/boersdag.py` 33. `neste_henting`
  (189–202) sier når nye kurser tidligst kan hentes, og sier aldri at en henting kommer.
- **Appen henter bare når den startes.**
  - `start/start.ps1` 426 kjører `fetch_prices.py` én gang før webserveren starter.
  - Deretter venter vinduet på webserveren (`$server.WaitForExit()`, 466).
  - Står appen åpen over kl. 22, henter ingenting før kveldsjobben eller neste start.
- **Kveldsjobben** går hver dag kl. 22:15, 22:45, 23:15 og 23:45
  (`start/legg-inn-kveldshentingen.ps1` 7–9 og 47). Etter hentingen kjører den
  `--maal-omsetning` (`start/kveldshenting.ps1` 308–312).
- **Kvoten:**
  - En henting bruker ett kall per aksje i lista og ett for hovedindeksen
    (`src/fetch_prices.py` 2162), opptil 19 med en full liste på 18. Gratisnivået gir
    20 kall i døgnet. *Rettet 2026-12-20: her sto «16 kall: 15 aksjer og
    hovedindeksen».*
  - Kveldens henting tar i dag resten fra bonuskvoten når dagens kall ikke strekker til
    (`vurder_kvote`, 2182–2194). Første henting i en tom base gjør det aldri (2183–2190,
    ECH3 og VG8 i 2.3c).
  - Døgnet regnes i GMT (`les_kvotetall`, 385–). Kvoten nullstilles kl. 01 norsk tid om
    vinteren og kl. 02 om sommeren.
  - `/api/user` er gratis.
  - Kall 21 og videre trekker fra bonuskvoten uten å stoppe (regel 15 i `CLAUDE.md`).
- **AD-7:**
  - `skriv` i vurderingslageret og KI-loggen avviser enhver dato som ikke er inneværende
    børsdag.
  - Det eneste unntaket, godkjent 22.10 kl. 19:30, er `foerste_dag` for første henting
    på dagtid i en tom base (`ARCHITECTURE-SPINE.md`, AD-7).
- **Signalet i ettertid** (`src/ettertid.py`, story 2.17):
  - En børsdag med kurser men uten kveldsrad får en rad i ettertid. Raden har alltid en
    vurdering, aldri inneværende børsdag, og ingen KI-tekst.
  - KI-grunnlaget leser bare kveldsradene (`kveldsradene` i `src/vurderingsdata.py` 179).
- **Ønskene fra siden** tas bare i bruk på selve børsdagen, og ikke i første henting
  (`src/fetch_prices.py` 1704–1709, ECH3 i 2.12).
- **Målingen av omsetning** (`src/omsetning.py`, story 2.13 og 2.20):
  - Den bruker alle kallene som er igjen av dagens i GMT, også i helgene, og aldri
    bonuskvoten.
  - Den venter når en aksje i lista mangler kursen for børsdagen. Fra kl. 23:45 går den
    likevel.
  - Hver lørdag måles de 20 mest omsatte utenfor lista først.
- **AD-10:** webserveren starter aldri en henting og gjør ingen nettkall.

## Det storyen skal dekke

### 1. Forrige børsdag før kl. 22, når den mangler

Tilfellet: maskinen var av i går kveld, og appen startes i dag før kl. 22 på en børsdag.
Forrige børsdag mangler i basen.

- **Kursene:** én henting gir hele året per aksje, så kursene for forrige børsdag kan
  hentes før kl. 22. De er de samme uansett når de hentes (FR-403).
- **Vurderingen og KI-raden:** skrives for forrige børsdag gjennom et nytt unntak fra
  AD-7, som `foerste_dag` i 2.3c (svar 1a, teksten under «Forslaget til AD-7»).
- **Kvoten:** en henting før kl. 22 bruker opptil 19 av dagens 20 kall i GMT (svar 5a).
  Kveldens henting samme GMT-døgn får da 1 kall eller ingen, og hentingen trenger opptil
  19, så den bruker 0 kall. Dagens kurser kommer ved neste henting etter at kvoten er
  nullstilt kl. 01 (kl. 02 om sommeren). Bonuskvoten brukes aldri av hentingen.
- **En dag børsen er stengt:** dette virker i dag. Inneværende børsdag kan alt skrives
  (AD-7), så hentingen på for eksempel lørdag morgen gir fredagen med vurdering og
  KI-tekst. Storyen skal ikke endre det.

### 2. Én henting når appen står åpen over kl. 22

- Etter `TIDSGRENSE` på en børsdag starter vinduet fra `start/start.ps1` én henting av
  seg selv, når basen mangler dagens kurs (svar 4a). Vinduet venter i dag på
  webserveren (`$server.WaitForExit()`, 463) og må i stedet vente med en løkke som også
  ser på klokka. Hentingen bruker ikke flere kall enn kvoten har igjen av dagens i GMT.
- Webserveren starter aldri en henting (AD-10).
- To hentinger skal ikke gå samtidig, for eksempel vinduet og kveldsjobben kl. 22:15. Når
  fila for dagen finnes, stopper hentingen med 0 kall
  (`src/fetch_prices.py` 1570–1584). Om det holder når to starter samtidig, må slås opp
  når storyen bygges. Det er ikke slått opp her.
- Hentingen skjer én gang per kveld. Feiler den, gjør kveldsjobben nye forsøk som før.

### 3. KI-tekst for den siste fullførte børsdagen

- Siden skal vise KI-teksten for den siste fullførte børsdagen, når den finnes.
- Hentingen før kl. 22 skriver KI-raden for forrige børsdag én gang, som `foerste_dag` i
  2.3c (svar 1a).
- En dag fra ettertid (2.17) har fortsatt ingen KI-tekst, og siden sier det rett ut,
  uten at det ser ut som en feil.
- Reserveteksten fra 4.4 gjelder bare der det finnes en KI-rad.

### 4. Kvoten

- **Det gjelder også om morgenen:** kveldens kall og morgenens er samme døgn i GMT. En
  henting kl. 08:00 og en kl. 22:15 bruker begge kall fra samme døgn, så en henting om
  morgenen tar kveldens kall.
- **Uten bonuskvote** er det plass til én henting per døgn i GMT med en full liste
  (19 av 20), fra kl. 01/02 til midnatt GMT.
- **Svar 5a:** en henting om morgenen får ta kveldens kall når forrige børsdag mangler.
  Bonuskvoten brukes aldri av hentingen. Kveldens henting får da 1 kall eller ingen, og
  bruker 0. Dagens kurser kommer ved neste henting etter at kvoten er nullstilt.
- **Det storyen må vise:** utskriften og siden sier hvor mange kall hentingen bruker,
  at kveldens henting da får få eller ingen kall, og at dagens kurser kommer ved neste
  henting etter kl. 01 (kl. 02 om sommeren).
- **Følgen over flere dager (må prøves på en ekte maskin):** kveldsjobben går siste
  gang kl. 23:45, før kvoten nullstilles. Startes appen hver morgen, mangler forrige
  børsdag hver morgen, og morgenhentingen tar kallene hver dag. Appen henter da alltid
  én dag på etterskudd, og målingen av omsetning får ingen kall på børsdager. Kjeden
  brytes en dag appen ikke startes før kl. 22, eller når kveldsjobben har kall nok.

### 5. Målingen av omsetning i helger og på helligdager

- En dag børsen er stengt, trengs ingen henting når inneværende børsdag alt er hentet.
  Alle kallene går da til målingen, som nå.
- Storyen skal ikke la en start på en stengt dag hente på nytt når inneværende børsdag
  finnes. Starter man appen på lørdag uten fredagen, bruker hentingen opptil 19 kall,
  og målingen får resten.
- I jula, fra 24.12 til 27.12 og fra 31.12 til 3.1, er det mange dager der alle kallene
  kan gå til målingen.

### 6. Kallene som er igjen (punkt c i `issues.md`)

- Hentingen og målingen leser `/api/user` (gratis). Storyen lagrer den siste lesingen:
  klokkeslettet, kall brukt, grensen og datoen i GMT.
- Webserveren leser det lagrede og gjør ingen nettkall (AD-10).
- Teksten kan for eksempel være: «18 av 20 kall brukt i dag (sist sjekket kl. 22:20).
  Nye kall fra kl. 01.» Klokkeslettet for nye kall regnes fra midnatt GMT i
  Europe/Oslo, altså kl. 01 om vinteren og kl. 02 om sommeren.
- Er lesingen fra et tidligere døgn i GMT, viser siden ikke tallene som dagens.
- Svar 3c: tallet står i stripa øverst bare når kallene i dag er brukt opp, og alltid i
  Innstillinger. Om lesingen lagres i basen (en ny migrasjon) eller i en fil i `data/`,
  avgjøres når storyen bygges. Det er et designvalg, ikke et spørsmål til gruppen.

### 7. Ærlig statustekst

Siden sier bare det som er sant nå, og aldri at en henting kommer (som `neste_henting`).
Tilfellene:

- **Alt er hentet:** «Kursene er fra <dag>.» Som nå.
- **Forrige børsdag mangler og kan ikke hentes nå** (kallene i dag er brukt opp): at den
  mangler, og når den tidligst kan hentes.
- **Forrige børsdag ble hentet om morgenen:** at kveldens henting får få eller ingen
  kall, og at dagens kurser kommer ved neste henting etter kl. 01 (kl. 02 om sommeren).
- **Dagens kurs er ikke hentet etter kl. 22:** at den kan hentes nå, og om kallene i dag
  er brukt opp.
- **En dag fra ettertid:** at signalet er regnet i ettertid, og at den ikke har noen
  KI-tekst.
- **Kvoten er brukt opp:** at nye kall kommer fra kl. 01 (eller 02).

Ordlyden skrives i byggingen. Hjelpen (`docs/hjelp.md`) følger med.

### 8. Helger og jul

Slått opp med `er_boersdag` i `src/boersdag.py`:

| Dag | Børsdag | Hva appen gjør ved start |
|---|---|---|
| ons 23.12.2026 | ja | vanlig børsdag. Kveldens henting gir 23.12 |
| tor 24.12–søn 27.12 | nei | inneværende er 23.12. Mangler den, hentes den med vurdering og KI-tekst. Ellers går kallene til målingen |
| man 28.12 | ja | før kl. 22 mangler ingenting, hvis 23.12 er hentet. Ellers gjelder del 1 |
| tir 29.12–ons 30.12 | ja | vanlige børsdager |
| tor 31.12 og fre 1.1.2027 | nei | inneværende er 30.12 |
| lør 2.1–søn 3.1 | nei | inneværende er 30.12 |
| man 4.1.2027 | ja | vanlig børsdag |

`stengte_dager` regner ut julaften, 1. og 2. juledag, nyttårsaften og 1. januar hvert år
(`src/boersdag.py` 73–108). Storyen trenger ingen egen liste.

## Akseptkriteriene

*Rettet 2026-12-20 (svaret kl. 21:29):* AK1 og AK5 er skrevet om etter svarene, og
AK9–AK12 er lagt til, ett per svar. Svar 4a står i AK2.

- **AK1 (svar 1a og 5a):** på en børsdag før kl. 22, når forrige børsdag mangler og
  basen ikke er tom, henter appen kursene og skriver vurderingene og KI-radene for
  forrige børsdag, én gang.
- **AK2 (svar 4a):** står appen åpen over kl. 22 på en børsdag, og dagens kurs mangler,
  starter vinduet fra `start/start.ps1` én henting. Webserveren gjør ingen nettkall og
  starter ingen henting (AD-10).
- **AK3:** to hentinger går ikke samtidig, og ingen henting bruker kall når dagen alt
  er hentet.
- **AK4:** en dag børsen er stengt, henter appen ikke på nytt når inneværende børsdag
  finnes. Målingen av omsetning får kallene som før.
- **AK5 (svar 3c):** kallene som er igjen, står i stripa øverst bare når kallene i dag
  er brukt opp, og alltid i Innstillinger, fra den siste lesingen og med når nye kall
  kommer, regnet i GMT. En lesing fra et tidligere døgn i GMT vises ikke som dagens.
- **AK6:** statusteksten sier aldri at en henting kommer, og skiller manglende,
  i ettertid og uten KI-tekst.
- **AK7:** dagene fra 23.12.2026 til 4.1.2027 i tabellen over gir det tabellen sier, i
  tester med klokka stilt.
- **AK8:** ingen test går på nett eller kaller en modell (AD-8). Ingen gren rører
  `data/db/ose.db` (regel 22).
- **AK9 (svar 1a, unntaket):** porten godtar en rad for forrige børsdag bare når den
  dagen ikke har noen rad, og bare én gang. En rad som finnes, kan ikke skrives om, en
  eldre dag enn forrige børsdag avvises, og uten unntaket er vernet som før.
- **AK10 (svar 2a):** en henting om morgenen tar ikke ønskene fra siden i bruk. De tas i
  bruk ved kveldens henting, som nå.
- **AK11 (svar 5a, kvoten):** morgenhentingen bruker aldri bonuskvoten. Kveldens henting
  samme døgn i GMT med for få kall bruker 0 kall og aldri bonuskvoten.
- **AK12 (svar 5a, teksten):** etter en henting om morgenen sier siden og utskriften at
  kveldens henting får få eller ingen kall, og at dagens kurser kommer ved neste henting
  etter kl. 01 (kl. 02 om sommeren).

## Testene (planlagt, ikke skrevet)

- Tidskontrollen med en base som mangler forrige børsdag, før og etter kl. 22, på en
  børsdag og en stengt dag (AK1, AK4).
- Juledagene i tabellen, med klokka stilt og en falsk kilde (AK7).
- **Svar 1a:** porten med unntaket: godtar forrige børsdag uten rad; avviser den samme
  dagen andre gang; avviser en dag før forrige børsdag; avviser når unntaket ikke er
  slått på. Hver sjekk prøvd med en mutant, som i 1.6 og 2.3c (AK9).
- **Svar 2a:** en henting før kl. 22 med et ønske lagret: lista er den samme etterpå,
  og ønsket tas i bruk av hentingen etter kl. 22 (AK10).
- **Svar 3c:** stripa med kall igjen og med alle brukt opp, og Innstillinger i begge
  tilfellene; en lesing fra et tidligere døgn i GMT rundt kl. 01 og 02 norsk tid (AK5).
- **Svar 4a:** vinduet starter én henting når klokka passerer 22 og dagens kurs mangler,
  ingen når den finnes, og bare én per kveld. Testet med en falsk klokke og en falsk
  henting, som testene for `start.ps1`. Webserveren har ingen kode som starter en
  henting (AK2, AK3).
- **Svar 5a:** kvoten med 20 kall igjen om morgenen og en liste på 18: 19 brukt; kvelden
  med 1 igjen og bonuskvote: 0 brukt, og bonuskvoten urørt (AK11). Teksten på siden og i
  utskriften etter en morgenhenting (AK12).
- Statustekstene for hvert tilfelle i del 7 (AK6).

## Dokumentene

- `docs/hjelp.md` (levende) og README-en, hvis noe de sier om hentingen, endres
  (regel 19).
- `prd-endringslogg.md`, med en datert linje under «Endringer etter 12.11».
- `ARCHITECTURE-SPINE.md` under AD-7, med teksten under «Forslaget til AD-7», når
  storyen bygges (svar 1a). Fila endres ikke før det.
- `epics.md` og `sprint-status.yaml` når storyen bygges.
- Docstringen og kommentaren i `src/fetch_prices.py` (3–6 og 2161) om 16 kall.
- `docs/skjermene.md` og vurderingsmatrisen, hvis storyen gir et bilde.

## Det som ikke endres

- `TIDSGRENSE` er fortsatt kl. 22:00. Å måle når kursene er klare, er et eget punkt i
  `issues.md` 19.12.
- AD-10: webserveren starter aldri en henting.
- AD-6 og AD-7 for rader som finnes. Ingen rad skrives om.
- Kveldsjobben, nye forsøk (2.3b) og målingen, bortsett fra at målingen får færre kall
  en dag appen har hentet om morgenen.
- Ønskene fra siden tas i bruk ved kveldens henting, som nå (svar 2a).

## Svarene 20.12 kl. 21:29

| Spørsmål | Svar | Hva det betyr |
|---|---|---|
| 1. Unntak fra AD-7 | **a** | Som `foerste_dag` i 2.3c: bare forrige børsdag, bare når den ikke har noen rad, bare én gang. Teksten under «Forslaget til AD-7» |
| 2. Byttene om morgenen | **a** | Byttene tas i bruk ved kveldens henting, som nå |
| 3. Kallene som er igjen | **c** | I stripa bare når kallene i dag er brukt opp, alltid i Innstillinger |
| 4. Hvem henter over kl. 22 | **a** | Vinduet fra `start/start.ps1`. Webserveren henter aldri (AD-10) |
| 5. Morgenen tar kveldens kall | **a** | Ja, når forrige børsdag mangler. Siden og utskriften sier hva det betyr. Bonuskvoten brukes aldri av hentingen |

Svar 5a går mot anbefalingen i utkastet (b). Antallet er rettet fra 16 til opptil 19
kall i hele spec-en.

### Forslaget til AD-7 (føres i `ARCHITECTURE-SPINE.md` når storyen bygges)

> - *Lagt til ‹dato› (story 2.28, gruppens svar 20.12 kl. 21:29, svar 1a):* en
>   henting på dagtid på en børsdag, i en base som ikke er tom, skriver vurderingene og
>   KI-radene for forrige børsdag når den dagen mangler. Det er det samme unntaket som
>   `foerste_dag` i 2.3c (godkjent 2026-10-22 kl. 19:30), utvidet til en base med rader:
>   en rad godtas bare for børsdagen rett før inneværende, bare når den dagen ikke har
>   noen rad i tabellen, og bare én gang. En rad som finnes, kan ikke skrives om, heller
>   ikke av unntaket, og en eldre dag enn forrige børsdag avvises som før. Uten
>   unntaket er vernet uendret. Signalet regnes med kursene til og med forrige børsdag,
>   så raden er den samme som kveldsraden ville vært. Det er et unntak fra skjerpingen
>   over, ikke en ny metode.

### Ett punkt å bekrefte før koden (besvart 20.12 kl. 23:00: b)

*Besvart 2026-12-20 kl. 23:00 (gruppens svar):* b. Hentingen bruker aldri bonuskvoten,
heller ikke kveldens henting. Det endrer regelen i `fetch_prices.py` 2182–2194 fra
beslutningen 08.10 kl. 08:06, og AK11 gjelder som skrevet.

Svar 5a sier at bonuskvoten aldri brukes av hentingen. I dag tar kveldens henting resten
fra bonuskvoten når dagens kall ikke strekker til (`src/fetch_prices.py` 2182–2194,
beslutningen 08.10 kl. 08:06 som kommentaren på 2185 viser til). Første henting i en tom
base bruker den aldri.

- **a)** «Aldri» gjelder bare morgenhentingen, som første henting i 2.3c. Kveldens
  henting tar fortsatt resten fra bonuskvoten, som i dag, og dagens kurser kommer samme
  kveld når det finnes bonuskvote.
- **b)** «Aldri» gjelder også kveldens henting etter en morgenhenting. Dagens kurser
  kommer ved neste henting etter at kvoten er nullstilt, som svaret beskriver.

*Anbefaling:* b, fordi svaret beskriver følgen slik («kveldens henting får da få eller
ingen kall, og dagens kurser kommer ved neste henting etter at kvoten er nullstilt»).
Spec-en er skrevet etter b (AK11). Blir svaret a, rettes AK11 og teksten i AK12.

## Gruppens svar 20.12 kl. 23:00: hovedregelen og nattkjøringen

**Hovedregelen:** PC-en står ofte av om natten. Når appen åpnes fra snarveien og den
siste fullførte børsdagen mangler, hentes den med en gang, med vurdering og KI-tekst
(1a og 5a). Hentingen bruker aldri bonuskvoten (b).

**I tillegg: en nattkjøring** som henter forrige børsdag med de nye kallene, så appen er
klar når den åpnes. Slått opp 20.12 på `515c0be4`:

- **Hva AD-7 godtar om natten:** kl. 01:15 en tirsdag er norsk dato tirsdag
  (`norsk_dato`), og `innevaerende_boersdag(tirsdag)` er tirsdag, fordi den gir «siste
  børsdag på eller før dag» (`src/boersdag.py` 116–135). Porten godtar da bare tirsdag,
  ikke mandag. Tidskontrollen henter heller ikke noe på en børsdag før kl. 22. Om natten
  er altså forrige børsdag det samme tilfellet som om morgenen. Den godtas bare gjennom
  unntaket i 1a (`forrige_boersdag(tirsdag)` er mandag, 138–147), og nattkjøringen
  bruker samme vei som hentingen fra snarveien. Natt til lørdag og søndag er
  inneværende børsdag fredag, og det virker allerede i dag uten unntaket.
- **Kl. 01:15 holder bare om vinteren:** kvoten nullstilles ved midnatt GMT, kl. 01 om
  vinteren og kl. 02 om sommeren (regel 15). Kl. 01:15 om sommeren er 23:15 GMT, så
  kjøringen ville brukt gårsdagens kvote. Oppgaveplanleggingen bruker lokal tid
  (`start/legg-inn-kveldshentingen.ps1` 50–52). **Forslag: kl. 02:15 hele året.**
- **Vekke PC-en:** jobben har i dag `StartWhenAvailable = $false` (58), og tapte
  kjøringer tas ikke igjen (beslutningen 29.09 under FR-401). Den kjører bare når
  brukeren er logget inn (`LogonType Interactive`, 59). `WakeToRun` i
  innstillingene vekker PC-en fra dvale når strømplanen tillater vekketimere. En PC som
  er slått av eller startet på nytt uten innlogging, vekkes ikke. Da tar hentingen fra
  snarveien over om morgenen. Om KI-modellen og Docker er oppe om natten, må slås opp
  når storyen bygges.
- **Kvoten med nattkjøringen:** har kveldens henting gått, finner nattkjøringen
  forrige børsdag og bruker 0 kall. Har den ikke gått, bruker nattkjøringen opptil 19
  av det nye døgnets kall, og kvelden samme døgn får 1 kall eller ingen. Da hentes
  dagen alltid om natten, til en helg bryter kjeden: natt til lørdag hentes fredag, ingen
  henting trengs søndag eller natt til mandag, og mandag kveld har hele kvoten igjen.

**Kjøringen kl. 22:15: beholde eller fjerne?**

| | Beholde kl. 22:15 (og 4a) | Fjerne kl. 22:15 |
|---|---|---|
| Fordeler | Den som ser på appen om kvelden, får dagens signal samme kveld. Nattkjøringen bruker 0 kall når kvelden har gått. Ingen endring i 2.3d, testene eller hjelpen for kveldsjobben | Én jobb i stedet for to. Hvert døgns kvote går alltid til forrige børsdag, så det er forutsigbart. Målingen av omsetning får resten hver natt |
| Ulemper | To jobber. Mister PC-en kvelden, går den over i nattmodus til helgen, og kvelden får da ikke kall | Dagens signal kommer aldri før natten. 4a (vinduet over kl. 22) gir lite mening. 2.3d, hjelpen og testene for kveldsjobben må endres |

*Anbefaling:* beholde kl. 22:15 og legge nattkjøringen til kl. 02:15 som et forsøk til.
Den koster ingenting når kvelden har gått, og den dekker natten når PC-en er i dvale.

**Til akseptkriteriene og testene:**
- **AK13 (svaret kl. 23:00):** nattkjøringen kl. 02:15 henter forrige børsdag med
  vurdering og KI-tekst gjennom unntaket i 1a når den mangler, og bruker 0 kall når den
  finnes. Den bruker aldri bonuskvoten.
- **Testene:** med klokka stilt til 02:15 norsk tid en tirsdag om vinteren og om
  sommeren: kvoten er det nye døgnets i GMT, mandag hentes, og tirsdag kommer ikke med.
  Natt til lørdag gir fredag uten unntaket. Oppsettet av jobben har `WakeToRun` og
  02:15 i lokal tid, testet som testene for `legg-inn-kveldshentingen.ps1`.

## Gruppens svar 21.12 kl. 18:06 og 21:52

Lest inn 21.12 kl. 22:01 på grenen `story-2-28-siste-boersdag` i worktreen
`G74-lund-osen-2-28b`, fra main `46b65544`. Spec-fila er hentet fra
`spec-2-28-siste-boersdag-utkast` (`22f26522`), som bare la til denne fila.

1. **Bonuskvoten: b.** Hentingen bruker den aldri. Mangler det kall, hentes resten etter
   at kvoten er nullstilt (5a). AK11 gjelder som skrevet.
2. **Kjøringen kl. 22:15 beholdes**, og nattkjøringen kl. 02:15 kommer i tillegg (AK13).
3. **Punktet fra 8.54 i `issues.md`** er med: en børsdag sier banneret og statusene
   «i kveld etter kl. 22» til midnatt, også når kveldens siste henting har gått.
   Statusen skal si når ønsket faktisk tas med.
   - **AK14 (svaret kl. 18:06, punkt 3):** banneret og statusene sier når et ønske
     faktisk tas med. Etter kveldens siste kjøring sier de ikke «i kveld», men den
     neste kjøringen som tar ønsker (nattkjøringen eller neste børsdag).
   - *Gruppens svar 21.12 kl. 22:03 og 22:10:* appen kan ikke vite om nattkjøringen er
     installert eller om PC-en står på, så teksten nevner den aldri. Et ønske tas bare
     med når hentingen henter selve dagen, en børsdag etter kl. 22 (`dag == dato`,
     `src/fetch_prices.py` 2014). En henting om morgenen eller natta tar det ikke med
     (svar 2a). Regelen: på en børsdag fra kl. 23:45, kveldsjobbens siste kjøring
     (`start/legg-inn-kveldshentingen.ps1` 7–9), og til midnatt regnes neste børsdag.
     Ordlyden er den samme som i dag (`_dagen_som_tekst`):

     | Når | I dag | Med AK14 |
     |---|---|---|
     | Børsdag før kl. 23:45 | «i kveld etter kl. 22» | «i kveld etter kl. 22» (uendret) |
     | Mandag–torsdag kl. 23:45–23:59 | «i kveld etter kl. 22» | «i morgen etter kl. 22» |
     | Fredag kl. 23:45–23:59 | «i kveld etter kl. 22» | «mandag etter kl. 22» |
     | Ons 23.12 kl. 23:45–23:59 | «i kveld etter kl. 22» | «mandag 28.12 etter kl. 22» |
     | Lørdag, søndag og helligdager | neste børsdag | uendret, men med datoen når dagen er mer enn tre dager fram, som torsdag 24.12: «mandag 28.12 etter kl. 22» |

     *Rettet 2026-12-23 (gruppens svar kl. 22:48, 1b i `spec-2-28b-kallene-og-tekstene.md`):*
     raden over sa bare «uendret». Datoen står bak ukedagen overalt når dagen er mer enn
     tre dager fram, også i stripa. Ordlyden fra `_dagen_som_tekst` endres altså der.

     Kl. 23:45 blir en konstant i `src/boersdag.py`, med en test som sjekker at den er
     den siste tiden i `start/legg-inn-kveldshentingen.ps1`. Svaret 23.11 kl. 22:25
     («i kveld» til midnatt) gjelder da til kl. 23:45. AK14 bygges i del 2.
4. **Status ready-for-dev.** Bygges med testene først, gjennomgang med fire roller, PR og
   CI. Funn på middels og høyt venter på gruppen (regel 25). Ikke flett.

Fra svaret kl. 21:52:
- 2.28 endrer bare kode, skript og dokumenter i repoet. Oppgaveplanleggeren,
  kveldsjobben, `G74-lund-osen-jobb`, hovedmappa og strøm- og dvaleinnstillingene på
  PC-en endres ikke.
- Nattkjøringen legges inn i `start/legg-inn-kveldshentingen.ps1`, men installeres ikke.
  Det er et eget steg som gruppen gjør etter prøven.
  *Rettet 2026-12-27 (del 3, svar 1a 27.12 kl. 20:15):* nattkjøringen er en egen jobb i egne
  skript, `start/legg-inn-nattkjoeringen.ps1` og `start/ta-bort-nattkjoeringen.ps1`, og
  `legg-inn-kveldshentingen.ps1` er uendret. Skriptene installeres ikke. Se
  `spec-2-28c-vinduet-og-nattkjoeringen.md`.
- Føringen av de ferdige storyene venter til PR-en for 2.28 er flettet.

Fra svaret kl. 22:07: 2.28 kommer i **tre PR-er**, i rekkefølge, hver fra main etter at
den forrige er flettet:
- **del 1, hentingen:** AK1, AK3 (ingen henting når dagen alt er hentet), AK4, AK7–AK11
  og AK13 (samme vei som morgenen), og AD-7 i `ARCHITECTURE-SPINE.md`. Grenen
  `story-2-28-siste-boersdag` med dagsfila og spec-en blir del 1;
- **del 2, kallene og tekstene:** AK5, AK6, AK12 og AK14, og `docs/hjelp.md`;
- **del 3, vinduet og nattkjøringen:** AK2, AK3 (to hentinger samtidig) og oppsettet av
  nattkjøringen i `start/legg-inn-kveldshentingen.ps1`, som installeres av gruppen
  etter prøven.

Del 1 starter 22.12 på dagtid.

## Spørsmålene fra utkastet (besvart 20.12 kl. 21:29, svarene over)

**1. Et unntak fra AD-7 for forrige børsdag?**

Skal en henting før kl. 22 skrive vurderingen og KI-raden for forrige børsdag når den
mangler, også i en base som ikke er tom?

- **a)** Ja, som `foerste_dag` i 2.3c: bare forrige børsdag, bare når den ikke har noen
  rad, og bare én gang. Raden er det kvelden ville skrevet, med de samme kursene.
- **b)** Nei. Kursene hentes, og dagen får en rad i ettertid uten KI-tekst (2.17), som
  i dag.
- **c)** Nei, og ingen henting før kl. 22 på en børsdag. Som i dag.

*Anbefaling:* a. Signalet for forrige børsdag regnes med kursene til og med den dagen,
så raden blir den samme som kveldsraden. Unntaket er like smalt som det som alt er
godkjent. Det må stå under AD-7 før storyen flettes.

**2. Tas byttene i bruk ved en henting om morgenen?**

Ønskene fra siden tas i dag bare i bruk på selve børsdagen, og ikke i første henting
(ECH3 i 2.12).

- **a)** Nei. En henting om morgenen gjelder forrige børsdag, og lista for den dagen
  endres ikke. Byttene tas i bruk ved kveldens henting, som nå.
- **b)** Ja, for dagens liste, slik at en aksje som tas inn, hentes allerede om morgenen.
  Det koster et kall per ny aksje og endrer regelen fra 2.12.

*Anbefaling:* a. Lista er knyttet til hver børsdag, og kveldens henting tar byttene
uansett.

**3. Hvor vises kallene som er igjen?**

- **a)** I stripa øverst, ved «Oppdatert …» og neste henting (8.19).
- **b)** Bare i Innstillinger.
- **c)** I stripa bare når kallene i dag er brukt opp, og alltid i Innstillinger.

*Anbefaling:* c. Stripa viser det bare når brukeren må vite det, og tallet finnes alltid
i Innstillinger.

**4. Hvem starter hentingen når appen står åpen over kl. 22?**

Spørsmålet er lagt til i utkastet, fordi AD-10 utelukker webserveren.

- **a)** Vinduet fra `start/start.ps1`, som alt står åpent og venter på webserveren.
- **b)** En egen planlagt oppgave, som kveldsjobben.
- **c)** Kveldsjobben alene, uten noe nytt. Da hjelper storyen ikke den som ikke har lagt
  inn kveldsjobben.

*Anbefaling:* a. Vinduet startet alt hentingen ved oppstart, og AD-10 står.

**5. Skal en henting om morgenen få ta kveldens kall?**

Spørsmålet er lagt til i utkastet, fordi en henting før kl. 22 bruker 16 av dagens 20
kall i GMT. *Rettet 2026-12-20: opptil 19 med en full liste, se rettingen øverst.*

- **a)** Ja. Forrige børsdag kommer med en gang, og kveldens henting av dagen bruker
  bonuskvoten eller venter til neste døgn i GMT.
- **b)** Nei. Siden sier at forrige børsdag mangler og hentes etter kl. 22 sammen med
  dagens, fordi hvert kall gir hele året. Spørsmål 1 gjelder da kveldens henting.
- **c)** Bare når kvoten for dagen har plass til både denne hentingen og kveldens, altså
  bare med bonuskvote.

*Anbefaling:* b på gratisnivået. Kveldens henting gir begge dagene for de samme 16
kallene, og målingen beholder resten.

*Svar 20.12 kl. 21:29:* a. Se «Svarene» og «Ett punkt å bekrefte før koden».


## Gjennomgangen av del 1

*Gjort 23.12, ferdig kl. 13:19:* gjennomgangen hadde fire roller, alle i én agent som bare leste: blind leser BL, kanttilfeller ECH, testene TH og spesifikasjonen AK. Den leste diffene mot `46b65544` på `9511d5bb`, uten git og uten pytest. Resultatet ble fire funn på middels, ingen på høy, og tolv lave. Funnene på middels er sjekket i koden av økta, men ikke kjørt: ECH2 (`fetch_prices.py` 2242–2259), TH1 (`lagring_sqlite.py` 522–532), AK1 (`prd.md` 1054–1056 og 1901–1906) og TH2. ECH1 er agentens lesning og er ikke prøvd. Alle funnene står åpne til gruppen har svart (regel 25).

*Svaret 23.12 kl. 13:20 og 13:35:* funnene på middels og BL1–BL3, TH2, AK3 og AK4 rettes nå, TH3 og TH4 føres i `issues.md`, ECH3 tas i del 3, og AK2 godtas og nevnes i PR-teksten. Utfallet står i tabellen.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| ECH1 | middels (følger av valg a) | Har morgenhentingen skrevet vurderingene uten at modellen var klar, kan KI-teksten for forrige børsdag ikke lages senere. Bildet i neste kjøring har da rader i `vurdering` (`ki_tekst.py` 567–577, `fetch_prices.py` 2031) | Rettet i `51810a9b` (svar 13:20 og 13:35): KI-lageret ser bare på `ki_logg`, og en start før kl. 22 lager KI-tekstene uten kall. Testen fra 11:52 er rettet |
| ECH2 | middels (følger av svar b) | Kan ikke `/api/user` leses, henter hentingen likevel, og kall over 20 tas da fra bonuskvoten (`fetch_prices.py` 2244–2259). Det var slik før 2.28, men en henting både morgen og kveld i samme døgn i GMT blir nå vanlig (AK11) | Rettet i `51810a9b` (svar 13:20, og 13:35: også om kvelden): 0 kall og kode 1 |
| AK1 | middels (regel 19) | `prd.md` 1054–1056 sier at unntaket er «første henting i en tom base», og 1901–1906 at bonuskvoten fullfører kveldens henting. `prd-endringslogg.md` har ingen linje for 2.28 | Rettet i `570a3444` |
| TH1 | middels | Sjekken for hver rad mot omskriving i `skriv` (`lagring_sqlite.py` 526–528) er ikke testet. `test_en_rad_som_finnes_skrives_ikke_om` bruker et nytt lager, så det er bildet som avviser raden | Rettet i `51810a9b`, `test_samme_lager_skriver_ikke_samme_rad_to_ganger` |
| BL1 | lav | Rådet i filvakten (`fetch_prices.py` 2181–2189) sier «hent etter kl. 22», og da får dagen bare signalet i ettertid | Rettet i `51810a9b` |
| BL2 | lav | Docstrings om bonuskvoten og 2.3c er utdatert (`fetch_prices.py` 449, 925, 1930, 1981) | Rettet i `51810a9b` |
| BL3 | lav | Tekster som lover mer enn koden gjør (`fetch_prices.py` 2051 og 2276, `hjelp.md` 272 «venter til kvoten er nullstilt», `lagring_sqlite.py` 530) | Rettet i `51810a9b` og `e9e45e83` |
| BL4 | lav | Sjekken om raden finnes, kjøres før `BEGIN`. Det er ufarlig med én skriver | Godtatt (svar 20:35): det er bare én skriver |
| ECH3 | lav (del 3) | To morgenstarter samtidig kan hente to ganger og ta fra bonuskvoten (`start/start.ps1` 426). Bør tas med i AK3 i del 3 | Tas i del 3 (svar 13:20) |
| TH2 | lav | `test_kursene_finnes_men_ikke_radene` godtar `len(kall) <= 1`, og kommentaren sier at indeksen «kan hentes alene». Koden henter den ikke (`fetch_prices.py` 2099) | Rettet i `51810a9b` |
| TH3 | lav | Nye tekster og veier uten test: `_igjen_etter(tom=False)`, filvakten i en base som ikke er tom, sluttlinja og teksten i `skriv_vurderinger` | Føres i `issues.md` (svar 13:20) |
| TH4 | lav | Ingen test med lista på 18 (19 kall). Julaften og natta sjekker ikke vurdering og KI-tekst. Docstringen i `test_boerslista_8_46.py` 364–375 er utdatert. AD-7-testen sjekker bare to ord | Føres i `issues.md` (svar 13:20) |
| TH5 | lav | Hele settet er ikke kjørt etter rettingene, så CI eller hele settet må kjøres før PR-en | Hele settet kjøres i grupper før kl. 22 (svar 13:20) |
| AK2 | lav | README 17 («13 bransjer», meldingen 23.12 kl. 11:40) står i samme commit som 2.28-teksten (`b0927bf3`), mot regel 8 | Godtatt, og nevnes i PR-teksten (svar 13:20) |
| AK3 | lav | `installasjon.md` 17 og 112 og `hjelp.md` 278 sier bare «første gang» om når appen kan hente | Rettet i `e9e45e83` |
| AK4 | lav | Spec-en står som `ready-for-dev`, og valg a (22.12 kl. 11:55) er ikke ført i den. `epics.md` sier «gjennomgangen er ikke tatt» | Rettet 23.12: status review, og valg a er ført under «Status» |
