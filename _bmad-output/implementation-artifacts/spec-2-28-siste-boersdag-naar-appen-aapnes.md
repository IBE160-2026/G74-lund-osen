---
title: 'Story 2.28 (forslag): Siste børsdag når appen åpnes'
type: 'feature'
created: '2026-12-19'
updated: '2026-12-19T00:37'
status: 'utkast'
route: 'dispatch'
baseline_commit: 'df7842b3'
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

**Status: utkast.** Nattillegget gjelder ikke for denne spec-en. Den er ikke godkjent,
og ingenting er bygget eller testet. Spørsmålene under «Åpne spørsmål til gruppen» er
ikke avgjort i økta. Hvert har alternativer og en anbefaling.

Nummeret 2.28 er et forslag: 2.27 er den siste storyen i Epic 2 i `epics.md`. Storyen
står ikke i `epics.md` eller `sprint-status.yaml` før gruppen har godkjent den.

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
  - En henting bruker 16 kall: 15 aksjer og hovedindeksen (`src/fetch_prices.py` 3–6).
    Gratisnivået gir 20 kall i døgnet.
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
- **Vurderingen og KI-raden:** gjeldende regel gjør dem umulige å skrive (AD-7). Uten et
  nytt unntak får dagen en rad i ettertid og ingen KI-tekst. Spørsmål 1.
- **Kvoten:** en henting før kl. 22 bruker 16 av dagens 20 kall i GMT. Kveldens henting
  samme GMT-døgn får da 4, og dagens kurser kommer ikke uten bonuskvoten. Spørsmål 5.
- **En dag børsen er stengt:** dette virker i dag. Inneværende børsdag kan alt skrives
  (AD-7), så hentingen på for eksempel lørdag morgen gir fredagen med vurdering og
  KI-tekst. Storyen skal ikke endre det.

### 2. Én henting når appen står åpen over kl. 22

- Etter `TIDSGRENSE` på en børsdag starter appen én henting av seg selv, når basen
  mangler dagens kurs. Den bruker ikke flere kall enn kvoten har igjen av dagens i GMT.
- Webserveren gjør det ikke (AD-10). Hvem som gjør det, er spørsmål 4.
- To hentinger skal ikke gå samtidig, for eksempel vinduet og kveldsjobben kl. 22:15. Når
  fila for dagen finnes, stopper hentingen med 0 kall
  (`src/fetch_prices.py` 1570–1584). Om det holder når to starter samtidig, må slås opp
  når storyen bygges. Det er ikke slått opp her.
- Hentingen skjer én gang per kveld. Feiler den, gjør kveldsjobben nye forsøk som før.

### 3. KI-tekst for den siste fullførte børsdagen

- Siden skal vise KI-teksten for den siste fullførte børsdagen, når den finnes.
- Blir spørsmål 1 godkjent, skriver hentingen før kl. 22 KI-raden for forrige børsdag én
  gang, som `foerste_dag` i 2.3c.
- Blir det ikke godkjent, har en dag fra ettertid ingen KI-tekst. Siden sier det rett
  ut, uten at det ser ut som en feil.
- Reserveteksten fra 4.4 gjelder bare der det finnes en KI-rad.

### 4. Kvoten

- **Det gjelder også om morgenen:** kveldens kall og morgenens er samme døgn i GMT. En
  henting kl. 08:00 og en kl. 22:15 bruker begge kall fra samme døgn, så en henting om
  morgenen tar kveldens kall.
- **Uten bonuskvote** er det plass til én henting per børsdag, fra kl. 01/02 til
  midnatt GMT.
- **Det storyen må vise:** utskriften og siden skal si hvor mange kall en henting vil
  bruke, og hva som er igjen til kvelden.

### 5. Målingen av omsetning i helger og på helligdager

- En dag børsen er stengt, trengs ingen henting når inneværende børsdag alt er hentet.
  Alle kallene går da til målingen, som nå.
- Storyen skal ikke la en start på en stengt dag hente på nytt når inneværende børsdag
  finnes. Starter man appen på lørdag uten fredagen, bruker hentingen 16 kall, og
  målingen får resten.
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
- Hvor det vises, er spørsmål 3. Om det lagres i basen (en ny migrasjon) eller i en fil i
  `data/`, avgjøres når storyen bygges. Det er et designvalg, ikke et spørsmål til
  gruppen.

### 7. Ærlig statustekst

Siden sier bare det som er sant nå, og aldri at en henting kommer (som `neste_henting`).
Tilfellene:

- **Alt er hentet:** «Kursene er fra <dag>.» Som nå.
- **Forrige børsdag mangler, og det er børsdag før kl. 22:** at den mangler, og når den
  tidligst kan hentes. Teksten avhenger av spørsmål 5.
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

## Akseptkriteriene (utkast)

- **AK1:** på en børsdag før kl. 22, når forrige børsdag mangler og basen ikke er tom,
  henter appen kursene for forrige børsdag etter svaret på spørsmål 5. Vurderingen og
  KI-raden skrives bare etter svaret på spørsmål 1.
- **AK2:** står appen åpen over kl. 22 på en børsdag, og dagens kurs mangler, startes
  én henting. Webserveren gjør ingen nettkall (AD-10).
- **AK3:** to hentinger går ikke samtidig, og ingen henting bruker kall når dagen alt
  er hentet.
- **AK4:** en dag børsen er stengt, henter appen ikke på nytt når inneværende børsdag
  finnes. Målingen av omsetning får kallene som før.
- **AK5:** siden viser den siste lesingen av kvoten og når nye kall kommer, regnet i GMT,
  der spørsmål 3 sier.
- **AK6:** statusteksten sier aldri at en henting kommer, og skiller manglende,
  i ettertid og uten KI-tekst.
- **AK7:** dagene fra 23.12.2026 til 4.1.2027 i tabellen over gir det tabellen sier, i
  tester med klokka stilt.
- **AK8:** ingen test går på nett eller kaller en modell (AD-8). Ingen gren rører
  `data/db/ose.db` (regel 22).

## Testene (planlagt, ikke skrevet)

- Tidskontrollen med en base som mangler forrige børsdag, før og etter kl. 22, på en
  børsdag og en stengt dag.
- Juledagene i tabellen, med klokka stilt og en falsk kilde.
- Kvoten: lesingen lagres, og en lesing fra et tidligere døgn i GMT vises ikke som
  dagens, rundt kl. 01 og 02 norsk tid.
- Vinduet eller oppgaven som henter når appen står åpen: én gang per kveld, ikke
  samtidig med kveldsjobben. Testet med en falsk klokke, som testene for `start.ps1`.
- Statustekstene for hvert tilfelle i del 7.

## Dokumentene

- `docs/hjelp.md` (levende) og README-en, hvis noe de sier om hentingen, endres
  (regel 19).
- `prd-endringslogg.md`, med en datert linje under «Endringer etter 12.11».
- `ARCHITECTURE-SPINE.md` under AD-7, hvis spørsmål 1 godkjennes.
- `epics.md` og `sprint-status.yaml` når storyen er godkjent.
- `docs/skjermene.md` og vurderingsmatrisen, hvis storyen gir et bilde.

## Det som ikke endres

- `TIDSGRENSE` er fortsatt kl. 22:00. Å måle når kursene er klare, er et eget punkt i
  `issues.md` 19.12.
- AD-10: webserveren starter aldri en henting.
- AD-6 og AD-7 for rader som finnes. Ingen rad skrives om.
- Kveldsjobben, nye forsøk (2.3b) og målingen, bortsett fra at målingen får færre kall
  en dag appen har hentet om morgenen.

## Åpne spørsmål til gruppen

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
kall i GMT.

- **a)** Ja. Forrige børsdag kommer med en gang, og kveldens henting av dagen bruker
  bonuskvoten eller venter til neste døgn i GMT.
- **b)** Nei. Siden sier at forrige børsdag mangler og hentes etter kl. 22 sammen med
  dagens, fordi hvert kall gir hele året. Spørsmål 1 gjelder da kveldens henting.
- **c)** Bare når kvoten for dagen har plass til både denne hentingen og kveldens, altså
  bare med bonuskvote.

*Anbefaling:* b på gratisnivået. Kveldens henting gir begge dagene for de samme 16
kallene, og målingen beholder resten.
