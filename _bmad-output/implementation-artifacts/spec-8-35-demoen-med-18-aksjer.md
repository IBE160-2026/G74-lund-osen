---
title: 'Story 8.35: demoen starter med 18 aksjer, alle med kurser og signal'
type: 'feature'
created: '2026-12-07'
status: 'done'
route: 'dispatch'
baseline_commit: 'bdb68971'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-34-aksjer-som-venter.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-10-16-teksten-bestaar-bare-med-formene.md'
  - '{project-root}/docs/ai-prompts/2026-12-07.md'
---

Skrevet 07.12 kl. 11:59 (`date`) etter gruppens svar 07.12 kl. 01:12, 01:25,
01:35 og 08:45, som rådet anbefalte. Svarene står ordrett i
`docs/ai-prompts/2026-12-07.md`. Der to svar spriker, gjelder det nyeste:
svaret kl. 08:45 erstatter Matfjord Merkevarer som en av de tre egne (svaret
kl. 01:25), og svaret kl. 01:35 erstatter sammenslåingen av stegene i
omvisningen (svaret kl. 01:25, punkt 3).

Storyen ble delt ut av 8.34 den 07.12 kl. 02:41, og vurderingen av hva den
berører, står i spesifikasjonen for 8.34, «Demoen med 18 aksjer (svaret 07.12
kl. 01:12): vurdert, ikke bygget her». 8.34 er flettet i `bdb68971`.
Spesifikasjonen er første commit på grenen `story-8-35-demoen-med-18`, som
står på `bdb68971`, og storyen bygges i en egen worktree.

## Storyen

Som **bruker som prøver demoen** vil jeg at demoen starter med en full liste
der alle aksjene har kurser, så tallene øverst er like overalt, og
forklaringslinja først kommer når jeg selv endrer lista.

## Svarene som gjelder

1. **Demoen starter med 18 aksjer, alle med kurser og signal:** de 15 og tre
   egne. Ingen aksje er uten kurs, og ingen venter fra start, så
   forklaringslinja fra 8.34 («Tabellen har 16 aksjer. …») står ikke der fra
   start, og «Dine egne aksjer» viser «Hentet» (svaret kl. 01:12 og 01:25).
2. **De tre egne** er Havrand Shipping, Havlys Kraft og Breivik Kraft
   (svaret kl. 08:45: Matfjord Merkevarer er alt blant de 15).
3. **Eksempeltekstene for de nye** skrives for hånd i de faste
   setningsformene fra story 10.16 og må bestå den strenge kontrollen som de
   andre. Ingen modell kjøres (svaret kl. 01:25). De merkes «Eksempeltekst
   skrevet for hånd i de faste setningsformene, ikke laget av KI.», ikke
   «Laget av KI» (svaret kl. 08:45).
4. **Demoindeksen regnes fra de 15,** så de 13 eksempeltekstene som finnes,
   står (svaret kl. 08:45).
5. **Full liste:** «Følg en aksje» sier i demoen at lista er full, med
   teksten fra 8.34 (svaret kl. 01:35, bygget i 8.34 og rettet etter svaret
   kl. 08:45).
6. **Omvisningen:** bare det som trengs for at stegene som finnes i dag,
   stemmer med en demo der ingen venter. Sammenslåingen av stegene og de små
   ringene hører til den nye omvisningen (svaret kl. 01:35).
7. **Bildene i `docs/appen/`** tas helt til slutt, ikke her (svaret kl. 01:13
   og svar 5 kl. 08:45).

## Det som er slått opp

Slått opp 07.12 på `bdb68971` (regel 3). Oppslagene i punkt 6–8 er gjort ved
å prøve endringen i arbeidsmappa på grenen før noe ble committet; ingenting
av det er skrevet i en sporet fil før denne spesifikasjonen.

1. **Demoen har 15 aksjer i lista i dag.** `DEMOUNIVERS` i `src/demo.py` har
   15, og Matfjord Merkevarer (`MTFJ`, `UTEN_KURSER`) er en av dem, med vilje
   uten kurser: `serie()` trekker tallene fra frøet og kaster serien. Varde
   Systemer (`VRDS`, `NYLIG_NOTERT`) har bare de siste 30 dagene.
2. **Navnene i svaret finnes i demodataene.** `DEMOBOERSEN` i `src/demo.py`
   har tolv oppdiktede selskaper som kan følges, blant dem `HAVR` Havrand
   Shipping, `HVLK` Havlys Kraft og `BRKR` Breivik Kraft. Bransjene står i
   `DEMOBRANSJE` i `src/ferdige_lister.py` (Shipping, Kraft og Kraft), og alle
   tre har en måling i `DEMOMAALT` over grensen på 32 MNOK (90, 85 og 48).
   Ingen av de tre er blant de 15. **De 15 og de tre gir 18,** som er taket
   (`TAK` i `src/valg.py`).
3. **En egen aksje** er en aksje i lista med et ønske om å følge som er tatt i
   bruk (`egne_i_lista()` i `src/valg.py`). Hentingen etterlater det med
   `ta_i_bruk()`: `inn` i `aksje` og `tatt_i_bruk` i `oenske`. `demo.py`
   skriver ingenting i `oenske` i dag, så demoen har 0 egne. Statusen
   «Hentet. Står i tabellen over.» kommer av seg selv for en egen aksje med
   kurser (`_egne_regnet()` i `src/app.py`).
4. **«Utenfor målingen» for en aksje i lista** regnes av kursene i appen
   (`_medianene()`, story 8.11c), ikke av `DEMOMAALT`. Startkursen og
   volumnivået for de tre må derfor gi en median over 32 MNOK.
5. **Kursene** lages i `serie()` med frøet `FROE * 100 + nummeret` og
   startkurs og volumnivå fra `START` i samme rekkefølge. Tre aksjer til, sist
   i lista, endrer ikke seriene til de 15. `SEKTOR` har ingen drift og
   volatilitet for Kraft.
6. **Demoindeksen med Matfjord.** `indeksserie()` er snittet av endringen for
   alle demoaksjene med kurs. Får Matfjord kursene frøet alltid har trukket,
   og regnes indeksen av de 15, endres nivået på indeksen hver dag. Prøvd
   07.12: grunnlaget for de 13 tekstene i `src/demo_ki_tekster.json` er
   **likt for alle 13,** regnet som `test_grunnlaget_stemmer_med_demodagen` i
   `tests/test_demo_ki.py` regner det. Grunnlaget har bare retningene
   («hovedindeksen falt») og tellinger, ikke nivået. «De 15» i svaret kan
   derfor være de 15 slik de står, med Matfjord, og de 13 tekstene står
   uendret.
7. **Det demoen da viser siste dag** (prøvd 07.12): 10 av 18 skilte seg ut,
   10 av 18 gikk bedre enn indeksen, Matfjord har signalstyrke 1, og de tre
   egne har alle 2. De 10 fargekombinasjonene av sjekkene finnes fortsatt
   (beslutningen 16.10). Medianene for de tre egne ligger over grensen med
   startverdiene under «Det som gjøres». Varde Systemer har fortsatt ingen
   vurdering (30 av 51 dager), se spørsmål 1.
8. **Teksten om dagen** (`src/demo_ki_dagen.json`, skrevet av Gemma) har
   grunnlaget for 15 aksjer, 14 med kurs og 7 bedre enn indeksen. Siden viser
   den bare når grunnlaget i raden er det samme som det siden regner
   (`bygg_dagsvisning()`), så med 18 aksjer faller den bort. Den må skrives
   på nytt, for hånd.
9. **Merket på siden.** Aksjesiden skriver «Laget av KI. Regelforklaringen
   over er det signalet bygger på.» og «Modell: <modell>, <tjeneste>»
   (`aksje.html`), og oversikten «Laget av KI» ved «Børsdagen kort fortalt»
   og samme linje med modellen (`index.html`). Begge leser modellen fra raden
   (`_modellnavnet()` i `src/ki_visning.py`). Tabellen `ki_logg` krever en av
   fire tjenester (`0005_ki_logg.sql`), og `KIRad` det samme. Radene fra
   eksempelskriveren i 10.10 (`ki_eksempel.py`, modellnavnet «eksempeltekst»)
   står som «Laget av KI» i dag; ingen av de 13 er slike.
10. **Investorsidene.** `src/investorsider.py` har en side for hver av de 15,
    med en tegning laget av KI. Boblen nederst på aksjesiden lenker i demoen
    til `/investorside/<symbol>` for enhver aksje (`_investorboble.html`), og
    ruten gir 404 for et symbol uten side. Siden for en aksje som venter,
    skjuler boblen for dem (`uten_boble`, 8.34). De tre egne har ingen side.
11. **Full liste.** Med 18 viser «Følg en aksje» overskriften og teksten
    `FULL`, uten søket og lista, og «Vis meg rundt» tilbys ikke der
    (`folg.html`). «Dine egne aksjer» og steg 3 i Min liste viser samme
    tekst i stedet for «+ Følg en aksje» (`_egne.html`). Teksten er bygget i
    8.34.
    *Rettet 2026-12-08 (AK3 i gjennomgangen):* slik var det før storyen. Etter gruppens svar 07.12 kl. 20:55 og
    21:00 viser «Følg en aksje» søket og lista også med 18, og «Vis meg
    rundt» står der.
12. **Omvisningen** (`omvisningen()` i `src/hjelpetekster.py`) har to steg på
    «Følg en aksje»: «Følg en aksje» («Her velger du en aksje fra Oslo Børs
    som appen skal hente og vurdere.») ved overskriften, og «Søk» ved
    søkefeltet. `hjelp.js` hopper over et steg uten delen det peker på, så
    med full liste vises det første og ikke det andre. Ingen steg nevner en
    aksje som venter. Stegene «Børsdagen kort fortalt» og «Signalet forklart»
    sier «skrevet av en språkmodell, merket «Laget av KI»», se spørsmål 2.
13. **Teksten om aksjen uten kurser.** «I demoen er Matfjord Merkevarer med
    vilje uten kurser, så du ser hvordan det ser ut.» (`DEMO_UTEN_KURSER` i
    `src/hjelpetekster.py`) står på siden for aksjen og bak «?» ved
    «Oppdatert» på oversikten i demoen, og `docs/hjelp.md` sier det samme.
14. **En demobase fra før** har 15 aksjer. `gammel_demobase()` i `demo.py`
    kjenner igjen en base fra før 3.4c og 2.17, og webserveren ber da om at
    den lages på nytt. En base med 15 aksjer kjennes ikke igjen i dag.
15. **Det som bygger på at demoen har 15 aksjer, én uten kurser:**
    - `src/`: `demo.py`, `demo_ki.py` (lager tekstene for `DEMOUNIVERS`),
      `hjelpetekster.py` og `app.py` (teksten i punkt 13),
      `aksje_uten_kurser.html` og `index.html`.
    - `tests/`: 69 testfiler nevner demoen, og `UTEN_KURSER`, Matfjord eller
      `MTFJ` står i 10 av dem. Hvilke som følger, står under «Det som ble
      gjort» når de er kjørt.
    - `docs/hjelp.md` («15 oppdiktede selskaper», Matfjord uten kurser,
      «Tekstene i demoen er laget én gang med Gemma»), som er et levende
      dokument (regel 19).
    - `README.md` nevner ikke antallet i demoen; «15 aksjer» der gjelder den
      ekte versjonen. `docs/installasjon.md` nevner det ikke.
    - Bildene: de 20 i `docs/appen/` og de 53 i `docs/skjermene/` er av
      demoen med 15. `docs/skjermene.md` har et bilde av siden for aksjen
      uten kurser under 8.26.
    - `prd.md`: FR-411 nevner ikke antallet og sier «Demoen viser ikke et
      eksempel når ingen endring venter», som stemmer med svaret.
16. **Testene som vokter bildene.** `tests/test_docker.py` har avtrykk
    (sha256) av filene bak bildene i `docs/appen/`, og tre tester som feiler
    når filene endres uten at bildene tas på nytt. 8.34 regnet avtrykkene på
    nytt uten nye bilder og sa det rett ut (spørsmål 25 og AK1 der, svar 5
    kl. 08:45: ja).

## Det som gjøres

### A. Lista og kursene (`src/demo.py`)

- `EGNE_I_DEMOEN` har de tre egne, og `DEMOLISTA` er `DEMOUNIVERS` og de
  tre. `DEMOUNIVERS` er fortsatt de 15.
- De tre får kurser etter samme regel som de 15, med numrene 15–17 og
  oppdiktet startkurs og volumnivå (64,0 og 1 400 000; 94,5 og 900 000; 137,0
  og 450 000). `SEKTOR` får Kraft. Seriene til de 15 er som før.
- Matfjord Merkevarer får serien frøet alltid har trukket. `UTEN_KURSER` tas
  ut.
- Demoindeksen regnes av de 15 i `DEMOUNIVERS`, også når de tre har kurser.
- De tre står i `aksje` med `inn` satt til første demodag, og hver har et
  ønske om å følge som er tatt i bruk samme dag. Ingen ønsker venter.
- Vurderingene, signalet i ettertid og «Demo Børs» gjelder alle 18.
- `gammel_demobase()` kjenner igjen en demobase uten de tre egne, så
  webserveren ber om at den lages på nytt.

### B. Eksempeltekstene

- Fire rader til i `src/demo_ki_tekster.json`: Matfjord Merkevarer og de tre
  egne. Teksten om dagen i `src/demo_ki_dagen.json` skrives på nytt.
  Grunnlaget i hver rad er det demoen regner, og teksten er skrevet for
  hånd, én setning per linje, i formene fra `ki_formene.py` og `ki_dagen.py`.
  Hver tekst kjøres gjennom kontrollen (`kontroller()` og
  `kontroller_dagen()`), og testene i `tests/test_demo_ki.py` gjør det på
  nytt.
- Radene har modellnavnet `SKREVET_FOR_HAAND` («skrevet for hånd») i
  `src/kilogg.py`, tjenesten «lokal» (tabellen krever en av de fire) og ingen
  av feltene om kjøringen. Promptversjonen og promptavtrykket er de som
  gjelder, så en endret form gjør testene røde.
- Siden merker en slik tekst «Eksempeltekst skrevet for hånd i de faste
  setningsformene, ikke laget av KI.» der den ellers sier «Laget av KI», og
  skriver ingen linje «Modell: …». På aksjesiden følger setningen
  «Regelforklaringen over er det signalet bygger på.» som før.
- `demo_ki.py` lager tekstene for `DEMOLISTA` hvis kommandoen kjøres med en
  modell senere. Den kjøres ikke her.

### C. Det som følger

- Teksten `DEMO_UTEN_KURSER` og hjelpeteksten `uten_data_demo` tas ut.
- Boblen til investorsiden står i demoen bare for aksjer som har en side
  (spørsmål 3).
- Steget «Følg en aksje» i omvisningen sier i demoen at lista er full, med
  ordene fra `FULL` (spørsmål 5).
  *Rettet 2026-12-08 (AK3 i gjennomgangen):* etter gruppens svar 07.12 kl. 21:00 følger steget lista, ikke demoen:
  det har `FULL` når appen følger 18, i begge versjonene.
- `docs/hjelp.md` sier 18, hvem de tre egne er, at ingen aksje er uten
  kurser, og hvilke tekster som er skrevet for hånd.
- Avtrykkene i `tests/test_docker.py` regnes på nytt uten nye bilder
  (spørsmål 6).

### Akseptkriteriene

- **AK1.** Demoen har 18 aksjer i lista: de 15, Havrand Shipping, Havlys
  Kraft og Breivik Kraft. Alle har kurs siste demodag.
- **AK2.** Ingen ønsker venter i demoen fra start, og de tre er egne:
  «Dine egne aksjer» sier «3 egne · appen følger 18 av 18», og hver av de
  tre står som «Hentet. Står i tabellen over.» med «Fjern».
- **AK3.** Overskriften på oversikten sier «N av 18 aksjer skilte seg ut
  fredag», linja under «… · 18 aksjer», og forklaringslinja («Tabellen har
  …») står ikke der fra start. Hovedindeksen sier «… av 18 gikk bedre enn
  indeksen».
- **AK4.** Forklaringslinja kommer når lista endres i demoen: etter «Fjern»
  på en egen og «Følg» på en annen står «Tabellen har 19 aksjer. 1 har ikke
  tall fredag: 1 venter på henting.»
- **AK5.** «Følg en aksje» sier i demoen at lista er full, med teksten
  `FULL`, og «Dine egne aksjer» og Min liste sier det samme.
- **AK6.** Seriene til de 15 er som før, og Matfjord Merkevarer har kurser
  alle demodagene. Demoindeksen er regnet av de 15 og endres ikke av de tre
  egne.
- **AK7.** De 13 radene fra før i `src/demo_ki_tekster.json` er uendret, og
  grunnlaget deres stemmer med demoen. Fila har 17 rader, én for hver aksje
  med vurdering.
- **AK8.** De fire nye radene og raden for dagen har modellnavnet «skrevet
  for hånd», består kontrollen, og har grunnlaget demoen regner.
- **AK9.** Siden for en aksje med en tekst skrevet for hånd, og «Børsdagen
  kort fortalt» på oversikten, sier «Eksempeltekst skrevet for hånd i de
  faste setningsformene, ikke laget av KI.», og verken «Laget av KI» ved
  teksten eller «Modell:». En aksje med tekst fra Gemma sier «Laget av KI»
  og «Modell: gemma4:e4b, lokal» som før.
- **AK10.** Ingen av de tre egne er merket «Utenfor målingen».
- **AK11.** Aksjesiden for en av de tre egne har ingen lenke til en
  investorside som ikke finnes, og de 15 har boblen som før.
- **AK12.** Steget «Følg en aksje» i omvisningen sier i demoen at lista er
  full og hvor en aksje fjernes, og er som før i den ekte versjonen.
  *Rettet 2026-12-08 (AK3 i gjennomgangen):* «som før i den ekte versjonen» gjelder ikke lenger. Etter gruppens
  svar 07.12 kl. 21:00 har steget teksten om full liste når appen følger 18,
  også i den ekte versjonen, og bare den første setningen ellers (spørsmål
  11).
- **AK13.** Teksten «med vilje uten kurser» står ingen steder på sidene.
- **AK14.** En demobase uten de tre egne kjennes igjen som gammel.
- **AK15.** Demokommandoen gjør ingen nettkall og importerer ingen modell,
  som før, og to kjøringer gir samme kurser (FR-411).

## Testene

`tests/test_demoen_med_18_8_35.py`, med minst én test per AK og «Ville feilet
hvis» i docstringene. Testene skrives før rettingen committes og kjøres mot
koden før rettingen (`bdb68971`). Eldre tester som låser demoen med 15
aksjer, følger i samme commit som rettingen. Testene bruker bare testbaser
(regel 22) og gjør ingen nettkall (AD-8).

## Det som ble gjort (07.12)

Skrevet 07.12 kl. 16:20 (`date`). Commitene på grenen, i rekkefølge:
spesifikasjonen (`ee360c9d`), testene (`3a71c4f0`), rettingen
(`252fe537`), avtrykkene (`de62ad75`) og føringen.

**De 18 aksjene demoen starter med:** Brattfjell Energi, Havdyp Olje,
Nordlysfeltet, Sølvbank Petroleum, Fjellheim Sparebank, Trygghavn
Forsikring, Varde Systemer, Kvitstein Mineral, Jordgrøde Gjødsel, Bølgetopp
Tankers, Lastfjord Container, Signalnett, Laksevik Sjømat, Tareøy Havbruk og
Matfjord Merkevarer (de 15), og de tre egne Havrand Shipping, Havlys Kraft og
Breivik Kraft. 17 har signal siste demodag; Varde Systemer har kurs, men ikke
signal (spørsmål 1).

**Rettingen** (`252fe537`):

- `src/demo.py`: `EGNE_I_DEMOEN` og `DEMOLISTA`, startkurs og volumnivå for de
  tre, Kraft i `SEKTOR`, `UTEN_KURSER` tatt ut, de tre egne i `aksje` med
  `inn` og et ønske som er tatt i bruk, demoindeksen av de 15, og
  `gammel_demobase()`. `indeksserie()` er ikke endret: `_bygg()` gir den
  seriene til de 15.
- `src/demo_ki_tekster.json`: fire rader til, for `MTFJ`, `HAVR`, `HVLK` og
  `BRKR`. `src/demo_ki_dagen.json`: raden for dagen skrevet på nytt for 18
  aksjer. Grunnlaget i radene er regnet av demoen med funksjonene hentingen
  bruker (`ki_grunnlag()` og `dagsgrunnlag()`), og tekstene er skrevet inn
  for hånd, én setning per linje. De er sammenlignet med det
  eksempelskriveren fra 10.10 (`ki_eksempel.py`) skriver for samme grunnlag,
  og er like, fordi kontrollen fra 10.16 bare godtar de faste formene. Ingen
  modell er kjørt. Hver tekst besto `kontroller()` og `kontroller_dagen()`
  før den ble lagt i fila. `src/demo_ki.py` lager tekstene for `DEMOLISTA`
  hvis kommandoen kjøres senere; den er ikke kjørt.
- `src/kilogg.py`: `SKREVET_FOR_HAAND`. `src/ki_visning.py`:
  `MERKE_FOR_HAAND` og `for_haand` i `KIVisning` og `Dagsvisning`.
  `aksje.html` og `index.html` skriver merket der «Laget av KI» ellers
  står, uten linja «Modell: …».
- `src/hjelpetekster.py`, `src/app.py`, `aksje_uten_kurser.html` og
  `index.html`: teksten `DEMO_UTEN_KURSER` og hjelpeteksten
  `uten_data_demo` er tatt ut. `FOLG_STEGET` og `FOLG_STEGET_DEMO`.
  *Rettet 2026-12-08 (AK3 i gjennomgangen):* `FOLG_STEGET_DEMO` er borte igjen (`02ab9dba`); steget har
  `FOLG_STEGET_FULL` når lista er full.
- `_investorboble.html` og `har_demoside` i `app.py`: boblen står i demoen
  bare for aksjer med en side.
- `docs/hjelp.md` (levende): 18 oppdiktede selskaper og hvem de tre egne
  er, at ingen aksje er uten kurser fra start, hvilke tekster som er skrevet
  for hånd, «3 av 18 aksjer skilte seg ut tirsdag» som eksempelet for «Vis
  dagen», og ferdige lister for tolv bransjer (se under).

**Det som fulgte, og som ikke sto i planen:**

- **Demoen har ferdige lister for tolv bransjer, ikke elleve.** Matfjord
  Merkevarer har kurser, så Konsum har en median og dermed en liste
  (`_aksjene_i_lista()` i `src/ferdige_lister.py`). `docs/hjelp.md` og to
  tester sier tolv.
- **Børsometeret har 18 ruter i 9 bransjer** (før 15 i 8): Kraft er ny, og
  Shipping har tre.
- **Streken med plassene i «Følg flere aksjer»** har 18 brukte ruter og
  ingen ledig fra start.
- **«Følg en aksje» viser bare overskriften og teksten om full liste fra
  start.** Søket, filteret, sorteringen og lista, som de sju ekstra
  selskapene på «Demo Børs» ble lagt inn for å vise (8.22), synes først når
  brukeren har fjernet en av de egne. Da kan ni av de tolv følges, og Kraft
  har to (Strømsvik Kraft og Lysvann Kraft), ikke fire. «Vis meg rundt»
  tilbys ikke på siden med full liste, og «?» står ikke der, som i den ekte
  versjonen. Bildet av «Følg en aksje» med Kraft valgt i
  `docs/appen/bilder.md` viser en side demoen ikke lenger har fra start
  (spørsmål 6).
  *Rettet 2026-12-08 (AK3 i gjennomgangen):* punktet gjelder ikke lenger. Etter gruppens svar 07.12 kl. 20:55 og
  21:00 står søket, filteret, sorteringen, lista, «Vis meg rundt» og «?» på
  siden også med full liste, med «Lista er full» ved hver rad. Bildet med
  Kraft valgt viser fortsatt «Følg» ved radene, som demoen ikke har fra
  start.
- **En aksje som fjernes i demoen, blir stående i lista,** fordi demoen
  ikke henter: etter «Fjern» på en egen sier «Dine egne aksjer» «2 egne ·
  appen følger 18 nå, 17 etter neste henting», og etter «Følg» på en annen
  «3 egne · appen følger 18 av 18», med forklaringslinja «Tabellen har 19
  aksjer. 1 har ikke tall fredag: 1 venter på henting.»
- **Tallene siste demodag:** «10 av 18 aksjer skilte seg ut fredag» og «10
  av 18 gikk bedre enn indeksen» (før 7 av 14 begge steder), og med «Vis
  dagen» 3 av 18 tirsdag 06.10 og 4 av 18 onsdag 07.10 (før 2 og 3 av 14).

**Eldre tester som fulgte,** i samme commit som rettingen: 28 testfiler og
ett tall i `tests/test_docker.py` (commit-meldingen sier 27, som er feil).
`tests/demoen_i_testene.py` er ny og har to hjelpere for testene som trenger
noe demoen ikke lenger har fra start: `lag_demobase_uten_kurser()` lager en
demobase der Matfjord Merkevarer er uten kurser, som til 8.35, og
`gjoer_plass()` skriver ønsket om å fjerne Havrand Shipping med samme port
som nettsiden bruker. Koden for en aksje uten kurser og for «Følg en aksje»
med ledig plass er den samme som før, og gjelder i begge versjonene.

- Med demobasen der én aksje er uten kurser: `test_boersometer.py`,
  `test_demoproeven.py`, `test_funnene_8_2b.py`, `test_investorsiden.py`, og
  fire tester i `test_vis_meg_rundt_8_26.py`. Disse filene prøver dermed
  ikke demoen slik den starter; det gjør `test_demo.py`, `test_demo_ki.py` og
  den nye testfila.
- Med `gjoer_plass()` eller «Fjern» først: `test_bransjene_8_22.py`,
  `test_foelg_en_aksje_8_22.py`, `test_hjelpetekster.py`,
  `test_notatpanel_8_27.py`, `test_omvisningen_8_25.py`,
  `test_plassstreken_8_30.py`, `test_statusene_9_27.py`,
  `test_ux_svarene_9_25.py`, `test_valg.py`, `test_vis_meg_rundt_8_26.py` og
  `test_aksjer_som_venter_8_34.py`. `test_omvisningen_8_25.py` prøver derfor
  at hvert steg peker på en del som finnes, på «Følg en aksje» med ledig
  plass, ikke slik demoen starter, der steget «Søk» hoppes over.
  *Rettet 2026-12-08 (AK3 i gjennomgangen):* steget «Søk» hoppes ikke lenger over: søket står også med full liste,
  så stegene «Følg en aksje» og «Søk» virker i demoen fra start.
- Tall og tekster som fulgte demoen: `test_demo.py`, `test_demo_ki.py`,
  `test_boersometeret_8_20b.py`, `test_ferdige_lister.py`,
  `test_funnene_8_23.py`, `test_indeks.py`, `test_ki_dagen.py`,
  `test_min_liste.py`, `test_neste_henting.py`,
  `test_periodevalget_oversikten.py`, `test_promptversjon_7_10_16.py`,
  `test_rikere_ki_tekster.py` og `test_designforslaget.py`.
- **Avtrykkene i `tests/test_demo.py`:** kursene til de 14 som hadde kurser
  før, har samme avtrykk som før (`e92012b8…`), regnet på koden før og etter.
  Avtrykket av vurderingene før siste dag gjaldt også radene med grunn for
  Matfjord og er byttet til ett for de 14 (`113cabde…`), regnet på koden før
  rettingen og etter, likt. De fire nye seriene har sitt eget avtrykk, regnet
  på Windows; CI på Linux viser om det er likt der.
- **Tre tester som målte flatene på børsometeret,** fant ikke lenger det
  de lette etter, fordi 18 ruter gir andre flater. To bruker en annen dag
  eller aksje i demoen som viser det samme: Trygghavn Forsikring 07.10 i
  `test_designforslaget.py`, og 05.10 i `test_funnene_8_2b.py`. Den tredje,
  om fotnoten for Varde Systemer i `test_funnene_8_2b.py`, venter nå to
  klasser i stedet for én.

**Avtrykkene bak bildene** (`de62ad75`): åtte verdier på 20 steder i
`tests/test_docker.py`, regnet på nytt uten nye bilder (spørsmål 6).

**Føringen:** `epics.md`, sprintstatusen (`review`) og
`docs/skjermene.md`. Antallet storyer i `docs/skjermene.md` og
`docs/vurderingsmatrise.md` er som før, fordi 8.35 alt var talt som backlog,
og matrisen er ikke rørt. `prd.md` er ikke endret.

**Sett i en nettleser.** Oversikten, aksjesiden for Havrand Shipping, «Følg
en aksje» og Min liste er tatt som bilder i Edge uten vindu, ved 1280 px, i
demoen på port 8935 med demobasen i den ignorerte mappa `data/` i
worktreen, 07.12 kl. 12:05. Oversikten og aksjesiden er sett på: merket
«Eksempeltekst skrevet for hånd …» står på én linje ved «Børsdagen kort
fortalt» og over teksten på aksjesiden, de tre egne har merket «Egen» i
tabellen, og «Dine egne aksjer» viser dem som «Hentet». Bildene av «Følg en
aksje» og Min liste er tatt, men ikke sett på. Sidene er ikke sett ved 390
px, og omvisningen er ikke spilt av i en nettleser. Bildene ligger ikke i
repoet. Serveren på 8935 er stoppet.

**Testene,** 07.12, én pytest om gangen, med låsen. Dette avsnittet er lagt
til etter kjøringene, og er det eneste som er endret siden.

- **Før rettingen:** `tests/test_demoen_med_18_8_35.py` mot koden på
  spesifikasjonscommiten (`ee360c9d`, i en egen worktree), kl. 18:00–18:01:
  43 tester, 37 feilet og 6 besto. De 6 vokter det som ikke skal endres:
  seriene til de 14, de 13 radene fra Gemma, merket på en tekst fra Gemma,
  boblen for de 15, antallet steg i omvisningen, og at ingen modell
  importeres.
- **Underveis:** de nære testfilene kl. 12:22–12:43 ga 95 feilet og 4121
  bestått, alle i eldre tester som låste demoen med 15 aksjer. Etter at de
  var rettet, ga hele settet kl. 14:21–14:56 5 feilet og 7260 bestått
  (`test_docker.py`, `test_plassstreken_8_30.py` og
  `test_promptversjon_7_10_16.py`), som også er rettet.
- **Etter rettingen, på `ac9ca677`:** hele `uv run pytest` kl. 18:01–18:40,
  7265 bestått og 24 hoppet over. `uv run pytest --dokumentene` kl.
  18:40–19:00, 3589 bestått og 7 hoppet over.
- **CI** på `ac9ca677` (kjøring 47853197037): `pytest`, `docker` og
  `dobbeltklikk (windows-latest)` besto. `dobbeltklikk (macos-latest)` ble
  avbrutt etter 15 minutter uten å få en maskin («The job was not acquired
  by Runner of type hosted even after multiple attempts»), så kjøringen står
  som feilet. Avtrykket av de fire nye seriene er dermed likt på Linux.

### Etter svarene 07.12 kl. 20:55 og 21:00

Gruppens svar står ordrett i `docs/ai-prompts/`, i dagsfila for dagen de
føres. Svaret kl. 21:00 går foran svaret kl. 20:55 der de spriker: teksten
øverst er den godkjente fra kl. 08:45 (`valg.FULL`), ikke en ny setning.
`origin/main` med 8.36 (`688775b2`) er flettet inn først (`6be4b1de`).

- **Spørsmål 1:** ingenting endres. Varde Systemer er eksempelet på for kort
  historikk, og 17 av 18 har signal.
- **Spørsmål 2:** `DEMO_FOR_HAAND` i `src/hjelpetekster.py` er setningen «I
  demoen er noen av tekstene skrevet for hånd, og merket slik.» I demoen
  står den sist i steget «Børsdagen kort fortalt», både i «Vis meg rundt»
  og i hele omvisningen, og som et eget avsnitt i hjelpen bak «?» ved den
  delen (`index.html`). Den ekte versjonen har den ikke. Hjelpetekstene
  selv er ikke endret, så grensen på 50 ord for dem står. Steget «Signalet
  forklart» og hjelpen ved den delen har ikke setningen: den bryter
  ordgrensene der (spørsmål 12, middels, åpent).
- **Følgen av 18 fra start, i begge versjonene:** `folg.html` viser søket,
  filteret, sorteringen og lista også når lista er full. Øverst står
  `valg.FULL` og under den lenken «Dine egne aksjer» til
  `/#dine-egne-aksjer`. Ved hver rad står «Lista er full» der «Følg» sto.
  Et avvist forsøk viser samme tekst én gang, som varsel (`role="alert"`),
  ikke i tillegg i den røde feillinja. «Vis meg rundt» står på siden også
  med full liste. Et bytte fra Min liste går som før.
- **Omvisningen:** `FOLG_STEGET_DEMO` er borte. `rundturer()` og
  `omvisningen()` har fått `full`, som `app.py` setter når appen følger
  `TAK` aksjer, og da er steget «Følg en aksje» den første setningen fulgt
  av `valg.FULL`. Stegene «Følg en aksje» og «Søk» virker dermed i demoen
  med 18 aksjer, og antallet steg er som før.
- **De fem lave (spørsmål 3, 4, 5, 7 og 8)** er godtatt som foreslått.
- **Testene** er skrevet før rettingen (`906cb53f`), i storyfila. Rettingen
  er `02ab9dba`. To eldre tester som låste at søket er borte med full
  liste, er snudd (`test_omvisningen_8_25.py` og `test_vis_meg_rundt_8_9.py`).
- **`docs/hjelp.md`** følger sidene.
- **Nye spørsmål:** 9, 10 og 11, alle lave, og 12, middels og åpent.

### Etter svaret 07.12 kl. 23:17

Gruppens svar, som rådet anbefalte, står ordrett i `docs/ai-prompts/`, i
dagsfila for dagen det føres. Ført her 08.12 kl. 00:18 (`date`).

- **Spørsmål 12:** i demoen står `DEMO_FOR_HAAND` som et eget avsnitt i
  hjelpen bak «?» ved «Signalet forklart» på aksjesiden (`aksje.html`), som
  ved «Børsdagen kort fortalt». Vinduet har da 64 ord, telt med `\w+` over
  tittelen og teksten. Den ekte versjonen har ikke setningen. Steget
  «Signalet forklart» i omvisningen er ikke endret og er det samme i begge
  versjonene, med «En dag med signalet regnet i ettertid har ingen
  KI-tekst.» sist. Setningen i steget «Børsdagen kort fortalt» står som
  bygget.
- **Unntaket fra ordgrensen** er smalt: de to testene som holder 60 ord
  (`test_hoeyst_60_ord_i_hvert_vindu` i `tests/test_aksjesiden_8_20a.py` og
  `test_hjelpen_ved_rammen_har_hoeyst_60_ord` i
  `tests/test_ki_teksten_forklarer.py`), kjører i demoen. De krever at
  setningen står nøyaktig én gang i vinduet `hjelp-ki`, tar den ut og teller
  resten, som fortsatt holder 60. De andre vinduene telles som før. Resten
  er hele vinduet i den ekte versjonen, og storyfila teller også det
  vinduet i den ekte versjonen (høyst 60).
- **De tre lave (spørsmål 9, 10 og 11)** er godtatt som foreslått.
- **Testene** er skrevet før rettingen (`1c4c0a1f`): 3 feilet og 54 besto i
  storyfila før commiten kl. 00:15, vinduet på to aksjesider og
  `docs/hjelp.md`. Rettingen er `b574b3a3`, og avtrykkene i
  `tests/test_docker.py` er regnet på nytt i `2ac3c811`, uten nye bilder.
- **`docs/hjelp.md`** sier at setningen står i hjelpen ved begge delene og
  i steget «Børsdagen kort fortalt».
- **Kjøringene.** Før svaret, 07.12 kl. 23:50–23:54, på `ca5b416c`:
  storyfila 55 bestått, de berørte eldre filene med hurtigtesten 231
  bestått, og avtrykk-testene 25 bestått. Etter rettingen, 08.12 mellom
  commitene kl. 00:15 og 00:18: storyfila, `test_aksjesiden_8_20a.py`,
  `test_ki_teksten_forklarer.py`, `test_neste_henting.py` og
  `test_dokumenttestene.py` 237 bestått, 57 av dem i storyfila, og
  avtrykk-testene (`tests/test_docker.py -k "avtrykk or bilde"`) 25 bestått.
  Hele settet og `--dokumentene` er ikke kjørt lokalt etter svaret; CI
  kjører dem.

### Gjennomgangen med fire roller 08.12

Gjennomgangen av `c58cfd62` ga 0 høye, 2 på middels og 11 lave. Ført her
08.12 kl. 00:35 (`date`).

| Funn | Grad | Utfall |
|---|---|---|
| AK1: grenen hadde konflikt mot `origin/main` i `sprint-status.yaml` | middels | Rettet: `origin/main` er flettet inn (`6d2765c3`), med 8.36 som done og 8.35 som review |
| TH1: byttet med full liste hadde ingen test | middels | Rettet: to tester i storyfila (`c76476f8`). Hver feilet med sin mutasjon: uten `and not gammel` i `folg.html`, og uten `gammel is None` i `app.py` |
| GT1: `?feil=` lik teksten om full liste ble vist i rødt når lista ikke var full | lav | Rettet, test først (`c76476f8`, `58acb326`): teksten vises aldri som feil |
| TH2: ingen test holdt `full` i `_hjelp()` | lav | Rettet: testen leser `data-steg` på «Vis meg rundt» på `/folg` (`c76476f8`), og feilet med `full=False` |
| TH3: utdaterte kommentarer i fem testfiler | lav | Rettet (`589eff47`) |
| TH4: den løse vakten i `tests/test_demo.py` | lav | Rettet (`754765a9`): de tre radene under «Dine egne aksjer» har tre celler, og Varde Systemer har ingen styrke. Testen teller nå 17 av 21 rader med en vurdering |
| AK2: `epics.md` og `docs/skjermene.md` sa ikke hva som gjelder etter svarene | lav | Rettet: en datert linje i hver (`69f72ab4`) |
| AK3: spesifikasjonen sa ting som ikke gjelder lenger | lav | Rettet: Rettet-linjer ved punkt 11 under «Det som er slått opp», del C, AK12 og «Det som ble gjort» |
| GT3: merket ved «Børsdagen kort fortalt» er 12 ord i en brikke laget for 3 | lav | Sett på, ikke endret: ett bilde av delen ved 390 px, tatt av demoen på port 8937 med Edge uten vindu. Brikken brytes over to linjer inne i rammen og går ikke ut over bredden |
| BL1: «kan følges» og «Følg» ved siden av «Lista er full» | lav | Spørsmål 13 til gruppen. Forslag: la det stå |
| GT2: Innstillinger i demoen har ikke setningen om tekstene skrevet for hånd | lav | Spørsmål 14 til gruppen. Forslag: la det stå |
| AK4: «steg 27 og 28» i svaret kl. 20:55 | lav | Spørsmål 15 til gruppen. Forslag: numrene gjelder den nye omvisningen |
| BL2: «skrevet for hånd» er lagret som et modellnavn med tjenesten «lokal» | lav | Står, som i spørsmål 8 (godtatt 07.12 kl. 20:55) |

`folg.html` er endret for GT1, så avtrykket bak bildet av «Følg en aksje»
er regnet på nytt (`003bc766`), uten nytt bilde.

**Kjøringene 08.12, etter rettingene:** storyfila 61 bestått; de berørte
eldre filene (`test_aksjesiden_8_20a.py`, `test_ki_teksten_forklarer.py`,
`test_neste_henting.py`, `test_demo.py`, `test_vis_meg_rundt_8_26.py`,
`test_foelg_en_aksje_8_22.py`, `test_hjelpetekster.py`,
`test_omvisningen_8_25.py`, `test_vis_meg_rundt_8_9.py`,
`test_aksjer_som_venter_8_34.py`, `test_dokumenttestene.py` og
`test_skjermene_9_26.py`) 692 bestått; avtrykk-testene 25 bestått. Hele
settet og `--dokumentene` er ikke kjørt lokalt; CI kjører dem.

Ingen funn på middels eller høyt står åpne. Spørsmål 13, 14 og 15 er lave.

## Det som ikke gjøres

- **Bildene i `docs/appen/` og `docs/skjermene/` tas ikke.** De viser demoen
  med 15 aksjer til bildene tas helt til slutt (svaret 07.12 kl. 01:13 og
  svar 5 kl. 08:45). Se spørsmål 6.
- **Sammenslåingen av stegene og de små ringene i omvisningen** hører til
  den nye omvisningen (svaret 07.12 kl. 01:35).
- **Ingen modell kjøres, og ingen API-kall gjøres.** `demo_ki.py` kjøres
  ikke.
- **Ingen nye investorsider** for de tre egne (spørsmål 3).
- **Stjernene i Min liste** er de fem fra 8.3 (spørsmål 4).
- **`prd.md` endres ikke:** FR-411 nevner ikke antallet.

## Spørsmål til gruppen

Hvert spørsmål har et forslag og en grad. Et funn på middels eller over står
åpent til gruppen har svart, og graden settes ikke ned (regel 25).

1. **Varde Systemer har kurser, men ikke signal (middels, åpent).** Svaret
   07.12 kl. 01:12 sier «alle med kurser og signal». Varde Systemer har med
   vilje bare 30 av de 51 dagene signalet trenger, og er demoens eksempel på
   «for kort historikk»: raden, aksjesiden, børsometeret og `docs/hjelp.md`
   viser det. Overskriften teller den som målt (den har kurs), så tallene er
   like overalt, men 17 av de 18 har signal, ikke alle. *Forslag:* la Varde
   stå som eksempelet, og les «alle med kurser og signal» som «ingen uten
   kurs og ingen som venter», som parentesen i svaret sier. Alternativet er å
   gi Varde hele serien: da forsvinner eksempelet, én tekst til må skrives
   for hånd, og demoindeksen endres for dagene før de 30 (ikke prøvd om de 13
   tekstene da står). **Bygget som forslaget; Varde er ikke endret.**
   *Svar 07.12 kl. 20:55 (gruppens svar, rådet anbefalte det):* Varde
   Systemer står som eksempelet på for kort historikk; 17 av 18 med signal
   er riktig. Ingenting endres.
2. **Hjelpen og omvisningen sier «skrevet av en språkmodell, merket «Laget
   av KI»» også der teksten er skrevet for hånd (middels, åpent).** Steget
   «Børsdagen kort fortalt» på oversikten, steget «Signalet forklart» på
   aksjesiden og hjelpen bak «?» ved de to delene sier det. I demoen er
   teksten om dagen og 4 av de 17 tekstene om en aksje merket som skrevet
   for hånd. Det følger av svaret 07.12 kl. 08:45 om merket. *Forslag:* i
   demoen får de to stegene og de to hjelpetekstene én setning til: «I
   demoen er noen av tekstene eksempler skrevet for hånd, og merket sier
   det.» **Ikke bygget:** ordlyden er ikke gruppens, og svaret kl. 01:35
   holder omvisningen til det som trengs for at ingen venter.
   *Svar 07.12 kl. 20:55 (gruppens svar, rådet anbefalte det):* i demoen får
   hjelpen og omvisningen én setning: «I demoen er noen av tekstene skrevet
   for hånd, og merket slik.» Bare i demoen, med test. **Bygget 07.12 kl. 22:41:**
   se «Etter svarene 07.12 kl. 20:55 og 21:00». Bygget ved «Børsdagen kort
   fortalt», ikke ved «Signalet forklart»: se spørsmål 12.
3. **De tre egne har ingen investorside i demoen (lav).** De 15 har en side
   med en tegning laget av KI; de tre har ingen, og boblen står derfor ikke
   på aksjesiden deres. *Forslag:* la det stå. Alternativet er tre sider til
   med tegninger, som må lages av en modell. Bygget som forslaget.
   *Svar 07.12 kl. 20:55:* godtatt som foreslått.
4. **De tre egne har ikke stjerne i Min liste (lav).** I den ekte versjonen
   gir «Følg» stjernen med en gang (8.26), og brukeren kan ta den bort.
   Demoen starter med de fem stjernene fra 8.3. *Forslag:* la det stå, så
   Min liste viser fem som hjelpen og bildene sier. Bygget som forslaget.
   *Svar 07.12 kl. 20:55:* godtatt som foreslått.
5. **Ordlyden i steget «Følg en aksje» i demoen (lav).** «Her velger du en
   aksje fra Oslo Børs som appen skal hente og vurdere. Demoen starter med
   18 aksjer, som er taket. Fjern en under «Dine egne aksjer», eller bytt ut
   en i Min liste, for å følge en annen.» Den første setningen er som før,
   og resten er ordene fra `FULL`, med tallet fra `TAK`. *Forslag:* la den
   stå, eller gi en annen ordlyd; teksten står ett sted i
   `src/hjelpetekster.py`. Steget «Søk» vises ikke med full liste, fordi
   søkefeltet ikke står der.
   *Svar 07.12 kl. 20:55 og 21:00:* godtatt som foreslått, men ordlyden
   følger nå svaret kl. 21:00: én tekst overalt, og omvisningen bruker samme
   tekst som siden. Steget har ingen egen variant for demoen lenger, og
   steget «Søk» vises også med full liste. Ordlyden i steget erstattes
   uansett av den nye omvisningen (8.37c).
6. **Bildene i `docs/appen/` og `docs/skjermene/` er gamle til de tas på
   nytt (middels, svart).** De tre testene som vokter bildene i
   `docs/appen/` (`test_bildet_tas_paa_nytt_naar_oversikten_endres`,
   `test_bildet_tas_paa_nytt_naar_aksjesiden_endres` og
   `test_de_nye_bildene_tas_paa_nytt_naar_siden_endres` i
   `tests/test_docker.py`) ville feilet nå, og avtrykkene regnes om for å
   holde dem grønne. Ingen test skrus av, men vakten er satt ut for denne
   endringen, som i 8.34. *Svar 07.12 kl. 08:45 (gruppens svar 5, rådet
   anbefalte det):* ja, bildene og README-en viser gamle tall til bildene
   tas helt til slutt. Bildet av siden for aksjen uten kurser under 8.26 i
   `docs/skjermene.md`, og bildet av «Følg en aksje» med Kraft valgt i
   `docs/appen/bilder.md`, viser sider demoen ikke lenger har fra start.
7. **Merket på aksjesiden har setningen om regelforklaringen med (lav).**
   «Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av
   KI. Regelforklaringen over er det signalet bygger på.» Den andre
   setningen er den som følger «Laget av KI.» i dag. Linja «Modell: …» står
   ikke ved en tekst skrevet for hånd. *Forslag:* la det stå.
   *Svar 07.12 kl. 20:55:* godtatt som foreslått.
8. **Tekstene fra eksempelskriveren i 10.10 står fortsatt som «Laget av KI»
   (lav).** Modellnavnet «eksempeltekst» (`ki_eksempel.py`) finnes ikke i
   demofilene i dag, men kommandoen `demo_ki.py --eksempel` kan lage slike
   rader, og siden ville da si «Laget av KI» og «Modell: eksempeltekst,
   lokal». *Forslag:* en egen sak; ikke rørt her.
   *Svar 07.12 kl. 20:55:* godtatt som foreslått.
9. **Lenken til «Dine egne aksjer» står på en egen linje under teksten
   (lav, nytt 07.12 kl. 22:41).** Svaret kl. 21:00 sier at teksten står øverst «med
   lenke til «Dine egne aksjer»» og at ingen ny setning skal til. Lenken er
   bygget som en egen linje rett under teksten, med lenketeksten «Dine egne
   aksjer», ikke som en lenke inne i setningen. Grunnen: eldre tester, blant annet i
   `test_aksjer_som_venter_8_34.py` og `test_vis_meg_rundt_8_26.py`,
   kjenner igjen full liste på at `<p class="full">` har teksten uavbrutt.
   *Forslag:* la det stå, eller si fra om lenken skal stå inne i setningen;
   da rettes de testene med.
   *Svar 07.12 kl. 23:17:* godtatt som foreslått; lenken står på egen linje.
10. **En adresse med en aksje viser lista når lista er full (lav, nytt
    07.12 kl. 22:41).** `/folg?kode=…` viste før bare teksten om full liste. Nå viser
    den teksten, søket og lista, som `/folg`, også etter et avvist forsøk.
    Et bytte (`?bytt=…`) går som før. *Forslag:* la det stå.
    *Svar 07.12 kl. 23:17:* godtatt som foreslått.
11. **Steget «Følg en aksje» har teksten om full liste også i den ekte
    versjonen (lav, nytt 07.12 kl. 22:41).** Svaret kl. 21:00 sier «én tekst overalt»,
    og følgen av 18 fra start gjelder begge versjonene. Steget følger lista:
    med 18 aksjer har det teksten siden viser, og med en ledig plass bare
    den første setningen, i begge versjonene. I demoen betyr det at steget
    ikke lenger sier at lista er full etter at brukeren har fjernet en.
    *Forslag:* la det stå til den nye omvisningen (8.37c).
    *Svar 07.12 kl. 23:17:* godtatt som foreslått.
12. **Setningen om demoen får ikke plass ved «Signalet forklart» (middels,
    åpent, nytt 07.12 kl. 22:51).** Svaret kl. 20:55 gir hjelpen og
    omvisningen setningen «I demoen er noen av tekstene skrevet for hånd, og
    merket slik.» (12 ord, telt med `\w+`). Ved «Børsdagen kort fortalt» er
    den bygget. Ved «Signalet forklart» bryter den to grenser gruppen har
    satt før: steget i omvisningen har 47 ord med tittelen og får 59, over
    de 50 som `tests/test_neste_henting.py` holder for hvert steg, også i
    demoen; og hjelpevinduet på aksjesiden har 52 ord og får 64, over de 60
    fra svaret 06.11 kl. 23:07 (`tests/test_aksjesiden_8_20a.py` og
    `tests/test_ki_teksten_forklarer.py`). **Ikke bygget der:** valget
    mellom setningen og grensene er gruppens, og en grense settes ikke opp
    for å få en test grønn. Aksjesidene for de fire tekstene skrevet for
    hånd har merket «Eksempeltekst skrevet for hånd …» ved selve teksten.
    *Forslag:* i demoen bytter steget «Signalet forklart» ut den siste
    setningen, «En dag med signalet regnet i ettertid har ingen KI-tekst.»,
    med setningen om demoen (49 ord), og hjelpevinduet får setningen med et
    unntak i de to testene som sier at den ikke telles i demoen (som linja
    «Siden viser», som heller ikke telles). Alternativene: la «Signalet
    forklart» stå uten setningen, som nå, eller kort ned de to tekstene i
    begge versjonene. Hjelpevinduet ved «Børsdagen kort fortalt» har 53 ord
    og får 65 med setningen; ingen test holder 60 ord for vinduene på
    oversikten, så det er bygget, men nevnes her.
    *Svar 07.12 kl. 23:17:* setningen står i hjelpevinduet bak «?» ved
    «Signalet forklart» i demoen, med et unntak for ordgrensen i testen for
    det vinduet. Omvisningssteget om «Signalet forklart» får den ikke, og
    «En dag med signalet regnet i ettertid har ingen KI-tekst.» står som
    før. Setningen i steget «Børsdagen kort fortalt» står som bygget. Bygget
    i `b574b3a3`; se «Etter svaret 07.12 kl. 23:17».
13. **Med full liste står «N aksjer … kan følges», «Alle som kan følges» og
    kolonneoverskriften «Følg» ved siden av «Lista er full» (lav, nytt
    08.12, BL1 i gjennomgangen).** Tekstene sier hva som finnes på børsen,
    og teksten om full liste øverst sier hvorfor ingen kan følges nå.
    *Forslag:* la det stå.
    *Svar 08.12 kl. 11:00 (gruppens svar, rådet anbefalte det):* det står som foreslått.
14. **Innstillinger i demoen sier «skrevet av en språkmodell» og «Laget av
    KI» uten setningen om tekstene skrevet for hånd (lav, nytt 08.12, GT2 i
    gjennomgangen).** Svarene 07.12 kl. 20:55 og 23:17 nevner bare hjelpen
    og omvisningen. *Forslag:* la det stå.
    *Svar 08.12 kl. 11:00 (gruppens svar, rådet anbefalte det):* det står som foreslått.
15. **Svaret kl. 20:55 sier «omvisningens steg 27 og 28», mens
    `omvisningen()` har 26 steg, og «Følg en aksje» og «Søk» er nummer 21 og
    22 (lav, nytt 08.12, AK4 i gjennomgangen).** *Forslag:* numrene gjelder
    forslaget til ny omvisning (8.37c), ikke omvisningen som er bygget. De
    to stegene virker i demoen med 18 aksjer:
    `test_omvisningen_har_de_samme_stegene_som_foer` og
    `test_vis_meg_rundt_har_teksten_om_full_liste` i storyfila.
    *Svar 08.12 kl. 11:00 (gruppens svar, rådet anbefalte det):* det står som foreslått.

## macOS-jobben i CI (08.12)

Jobben `dobbeltklikk (macos-latest)` feilet på hver kjøring av grenen som
fikk en maskin (`a401ce0d`, `ca5b416c` og `341f6595` to ganger), på steget
«Start demoen på Mac», mens den besto på main og på grenen for 8.36. Steget
ble stoppet av grensen på 10 minutter før det skrev ut loggen. Etter gruppens
svar 08.12 kl. 11:00 gir steget selv opp etter 8 minutter og skriver ut hva
forsiden svarte, og de siste linjene fra «Start demoen» (`3205e8e3`).

**Grunnen** (run 48035507156, lest kl. 11:15): demoen startet og forsiden
svarte 200, men steget fant aldri «Eksempeltall» i 420 forsøk. Steget har
`shell: bash`, som setter pipefail, og sendte `curl` rett inn i `grep -q`.
`grep -q` slutter å lese ved første treff, og `curl` får da SIGPIPE hvis den
ikke har skrevet hele siden, så røret teller som feilet selv om ordet ble
funnet. Med 18 aksjer er forsiden blitt større enn det røret holder på Mac.
Feilen ligger altså i sjekken i CI, ikke i demoen på Mac, og oppstarten tar
ikke lenger tid enn før. At røret er grunnen, er lest av utskriften og av
hvordan pipefail virker; det bekreftes av neste kjøring.

**Rettingen:** en test i `tests/test_grensen_for_macos_jobben_9_33.py`, som
feilet før rettingen, krever at ingen steg med `shell: bash` sender `curl`
rett inn i `grep -q`. Steget henter nå forsiden til en
fil, og `grep` leser fila (`df85a912`). `df85a912` ble pushet med testen rød,
fordi kommentaren i steget skrev røret ordrett og testen traff den; det er
rettet i `6b08604f`. Grensen på 10 minutter er ikke økt. Ført kl. 11:16.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel
  22), og arbeidet skjer i en egen worktree.
- `data/db/ose.db` og `.env` røres ikke. Den ekte versjonen startes og
  stoppes ikke, og kveldsjobben røres ikke.
- Ingen kurser eller volumer fra kildene står i sporede filer (regel 16):
  demotallene er oppdiktet og lages av frøet.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Testene feiler før rettingen (37 av 43, kl. 18:00–18:01)
- [x] AK1–AK15 har hver minst én test, og testene består etter rettingen (43 av 43, i kjøringen 07.12 kl. 16:12–16:14)
- [x] `docs/hjelp.md` sier hva demoen har
- [x] Avtrykkene i `tests/test_docker.py` er regnet på nytt, uten nye bilder
- [x] `ruff check` og `ruff format --check` er grønne (`tests/test_ruff.py` besto kl. 16:12–16:14)
- [x] Spørsmål 1 og 2 (middels) er svart på av gruppen (regel 25): svarene 07.12 kl. 20:55 og 21:00
- [x] Spørsmål 12 (middels), som følger av svaret på spørsmål 2, er svart på av gruppen (regel 25): svaret 07.12 kl. 23:17
- [x] `uv run pytest` og `uv run pytest --dokumentene` er kjørt (7265 og 3589 bestått på `ac9ca677`)
- [x] CI er grønn i alle fire jobbene (run 48038099256), og PR-en er flettet låst til head-en (`570bfe7a`, 08.12 kl. 11:29)

## Flettet 08.12

PR #201 er squash-flettet i `570bfe7a` tirsdag 08.12 kl. 11:29, låst til head-en `a6a165a7` (main flettet inn i grenen), etter gruppens svar 07.12 kl. 01:12, 01:25, 08:45, 20:55, 21:00 og 23:17 og 08.12 kl. 11:00, i `docs/ai-prompts/2026-12-07.md` og `2026-12-08.md`. CI var grønn i alle fire jobbene (run 48038099256). Demoen starter med 18 aksjer: de 15, der Matfjord Merkevarer har fått kurser, og tre egne, Havrand Shipping, Havlys Kraft og Breivik Kraft. 17 av 18 har signal; Varde Systemer står som eksempelet på for kort historikk. Demoindeksen regnes av de 15, så de 13 eksempeltekstene fra modellen står, og de fem som er skrevet for hånd, er merket «Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av KI.» «Følg en aksje» viser søk, filter, sortering og lista også når lista er full, i begge versjonene, med «Lista er full» ved hver rad og teksten om full liste øverst. Gjennomgangen med fire roller hadde ingen høye funn, 2 på middels og 11 lave; de to på middels og seks lave er rettet. macOS-jobben i CI feilet på hver kjøring av grenen fordi steget «Start demoen på Mac» sendte `curl` rett inn i `grep -q` med pipefail, og forsiden med 18 aksjer var blitt større enn røret holder på Mac; demoen startet og svarte 200. Steget henter nå forsiden til en fil, med en test som feilet før rettingen, og svarte etter 8 sekunder i den grønne kjøringen. Lokalt er bare storyens tester og de berørte filene kjørt etter svarene 07.12 kl. 20:55; hele settet er kjørt i CI. Bildene i `docs/appen/` er ikke tatt på nytt, og sidene er sett i en nettleser bare for oversikten og én aksjeside ved 1280 px og ett utsnitt ved 390 px. Storyen ble bygget av byggeagenter, og rettingen i CI i vinduet.
