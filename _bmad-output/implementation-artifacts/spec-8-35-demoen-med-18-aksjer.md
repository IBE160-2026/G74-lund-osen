---
title: 'Story 8.35: demoen starter med 18 aksjer, alle med kurser og signal'
type: 'feature'
created: '2026-12-07'
status: 'in-progress'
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
3. **De tre egne har ingen investorside i demoen (lav).** De 15 har en side
   med en tegning laget av KI; de tre har ingen, og boblen står derfor ikke
   på aksjesiden deres. *Forslag:* la det stå. Alternativet er tre sider til
   med tegninger, som må lages av en modell. Bygget som forslaget.
4. **De tre egne har ikke stjerne i Min liste (lav).** I den ekte versjonen
   gir «Følg» stjernen med en gang (8.26), og brukeren kan ta den bort.
   Demoen starter med de fem stjernene fra 8.3. *Forslag:* la det stå, så
   Min liste viser fem som hjelpen og bildene sier. Bygget som forslaget.
5. **Ordlyden i steget «Følg en aksje» i demoen (lav).** «Her velger du en
   aksje fra Oslo Børs som appen skal hente og vurdere. Demoen starter med
   18 aksjer, som er taket. Fjern en under «Dine egne aksjer», eller bytt ut
   en i Min liste, for å følge en annen.» Den første setningen er som før,
   og resten er ordene fra `FULL`, med tallet fra `TAK`. *Forslag:* la den
   stå, eller gi en annen ordlyd; teksten står ett sted i
   `src/hjelpetekster.py`. Steget «Søk» vises ikke med full liste, fordi
   søkefeltet ikke står der.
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
   `docs/skjermene.md` viser en side demoen ikke lenger har fra start.
7. **Merket på aksjesiden har setningen om regelforklaringen med (lav).**
   «Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av
   KI. Regelforklaringen over er det signalet bygger på.» Den andre
   setningen er den som følger «Laget av KI.» i dag. Linja «Modell: …» står
   ikke ved en tekst skrevet for hånd. *Forslag:* la det stå.
8. **Tekstene fra eksempelskriveren i 10.10 står fortsatt som «Laget av KI»
   (lav).** Modellnavnet «eksempeltekst» (`ki_eksempel.py`) finnes ikke i
   demofilene i dag, men kommandoen `demo_ki.py --eksempel` kan lage slike
   rader, og siden ville da si «Laget av KI» og «Modell: eksempeltekst,
   lokal». *Forslag:* en egen sak; ikke rørt her.

## Grenser

- Testene gjør ingen nettkall (AD-8). Grenen bruker bare testbaser (regel
  22), og arbeidet skjer i en egen worktree.
- `data/db/ose.db` og `.env` røres ikke. Den ekte versjonen startes og
  stoppes ikke, og kveldsjobben røres ikke.
- Ingen kurser eller volumer fra kildene står i sporede filer (regel 16):
  demotallene er oppdiktet og lages av frøet.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] Testene feiler før rettingen
- [ ] AK1–AK15 har hver minst én test, og testene består etter rettingen
- [ ] `docs/hjelp.md` sier hva demoen har
- [ ] Avtrykkene i `tests/test_docker.py` er regnet på nytt, uten nye bilder
- [ ] `ruff check` og `ruff format --check` er grønne
- [ ] `uv run pytest` og `uv run pytest --dokumentene` er kjørt
- [ ] CI er grønn på PR-en, som er et utkast og ikke flettes her
