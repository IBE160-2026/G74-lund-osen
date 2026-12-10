---
title: 'Story 9.34: README-en etter prøven 07.12'
type: 'chore'
created: '2026-12-09'
updated: '2026-12-10T13:53'
status: 'done'
route: 'dispatch'
baseline_commit: 'f19f92d4'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/README.md'
  - '{project-root}/docs/kvalitetssikring.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-32-readme-runden.md'
---

# Story 9.34: README-en etter prøven 07.12

## Oppgaven

Gruppens svar 09.12 kl. 20:50, steg 3, står ordrett i [dagsfila 09.12](../../docs/ai-prompts/2026-12-09.md). Rådet anbefalte det. Svaret sier dette:

- **Teksten:** «Til faglærer» får teksten gruppen godkjente 09.12 kl. 00:22. Det er fire avsnitt med fete overskrifter: Demoen, Den ekte versjonen, Snarvei og Med Docker Desktop. Brukertestene lenkes under «Prosessen og KI-bruken». Teksten står ordrett i svaret.
- **Rettingene fra README-prøven 07.12:** de som er tekst i README-en og `docs/`, tas med. Det som krever kode, tas ikke her, men legges fram.
- **Nøkkelen:** teksten om å lime inn nøkkelen skal stemme med det vinduet ber om.
- **«Vis meg rundt»** skal ikke stå i README-en.

Storyen er ført av vinduet, ikke av en byggeagent, som svaret sier.

## Det som er gjort

- **«Til faglærer» i `README.md`:** punktet «Prøv appen», med underpunktene «Hovedflyten i demoen», «Brukertesten» og «Med Docker», er byttet ut med de fire avsnittene, ordrett som i svaret. Punktene «Testene», «Dokumentene» og «Prosessen og KI-bruken» står som før. «Prosessen og KI-bruken» har fått lenken [brukertestene](../../docs/brukertest.md).
  - *Rettet 2026-12-10 (gjennomgangen, AKF4):* teksten står ordrett, unntatt første setning i «Den ekte versjonen». Den har ZIP-steget fra svaret kl. 21:20, steg 2.
- **Testene som låste det gamle oppsettet, er rettet:**
  - Det gjelder 13 tester i `tests/test_docker.py`, `tests/test_readme_runden_9_32.py` og `tests/test_designen_9_30.py`.
  - De leser nå blokka fra «Til faglærer:» til bildet av toppen, fordi de fire avsnittene har tomme linjer mellom seg.
  - De sjekker de fire avsnittene i rekkefølge og lenkene i dem.
  - Hver retting har en kommentar med «Story 9.34».
  - Ingen sjekk er tatt bort uten at den er flyttet. Det som ikke lenger står i README-en, sjekkes der det står nå. Se lista under.

## Det som er tatt ut av README-en (regel 13)

| Det som sto | Hvor det står nå |
|---|---|
| Underpunktet «Med Docker»: `docker compose up --build demo`, adressen, hva «Serving on» betyr, og `docker compose --profile demo down` (9.29 og 9.32) | `docs/installasjon.md`, «Med Docker Desktop» steg 5–7. Testen `test_med_docker_desktop_lenker_til_stegene_der_kommandoene_staar` sjekker det, og «docker compose» står ikke lenger i README-en. |
| Lenken «demoen» til `docs/installasjon.md#demoen` | Avsnittet «Demoen» står i installasjonen, og lenken «steg 1–4» går dit. |
| «Prøv gjerne ekte kurser etterpå, med en gratis nøkkel fra EODHD» | Avsnittet «Den ekte versjonen» sier det samme, med lenken til `#den-ekte-versjonen`. |
| Underpunktet «Brukertesten» med målet på under 5 minutter og prøven 10.11 | `docs/brukertest.md`, som nå er lenket under «Prosessen og KI-bruken». |
| Underpunktet «Hovedflyten i demoen» (story 8.26, gruppens svar 12.11 kl. 16:23) | Står ikke noe annet sted i README-en. Avsnittet «Demoen» sier at omvisningen åpner seg selv første gang. *Svar 09.12 kl. 21:08, steg 1 (gruppens svar, rådet anbefalte det):* hovedflyten står ute. Gruppen valgte det 09.12 kl. 00:18 hos rådet, fordi omvisningen viser det samme første gang. |
| *Lagt til 2026-12-10 (gjennomgangen, TH5):* i underpunktet «Brukertesten»: «Etter det har appen fått rikere KI-tekster og en omvisning, som etter brukertest 2 er skrevet på nytt og starter av seg selv første gang» | Står ikke noe annet sted i README-en eller i `docs/brukertest.md` (søk 10.12). Lagt fram som spørsmål B under «Gjennomgangen». |
| *Lagt til 2026-12-10 (gjennomgangen, TH5):* i underpunktet «Med Docker»: «KI-teksten i Docker et grafikkort fra NVIDIA eller en egen nøkkel til en KI-tjeneste» | `docs/installasjon.md`, sjekket av `tests/test_uklare_krav_9_29.py`. |

## Sjekket mot koden

- **Nøkkelen:** første gang skriver vinduet i `start/start.ps1:275–279` og `start/start.sh:185–191` dette:
  - «Lag en gratis konto. Har du en konto hos EODHD fra før, logger du inn. Nøkkelen står som «API token» under «Dashboard» hos EODHD, med kopiknappen til høyre.»
  - «Lim den inn her med Ctrl+V eller et høyreklikk.»
  - Spørsmålet «Lim inn nøkkelen og trykk Enter».

  README-teksten «Lag en gratis konto hos EODHD, kopier nøkkelen derfra og lim den inn når vinduet spør.» stemmer med dette.

  *Rettet 2026-12-10 (gjennomgangen, AKF4):* sitatet over gjelder vinduet før `dc330428`. Nå står de tre nummererte linjene i `start/start.ps1:279–281` og `start/start.sh:189–191`, se «Vinduet for nøkkelen» under. Spørsmålet under linjene er bare «Nøkkelen» (BL8).
- **Snarveiene** heter «OSE Signal (demo)» og «OSE Signal» (`start/snarvei.ps1:17–18`).
- **Den ekte versjonen** starter ikke i en klon (`start/start.ps1:223`).
- **«Vis meg rundt»** står ikke i README-en.

## Svarene etter dette

*Lagt til 2026-12-09.* Gruppens svar kl. 21:08, 21:20 og 21:56 står ordrett i dagsfila 09.12. Rådet anbefalte dem, og 21:56 er gruppens egne ord. Med koden er 9.34 en vanlig story, med én runde med fire roller (regel 25).

- **KI-delen når modellen er klar (21:08, steg 2):**
  - **Startskriptet:** `start/ki-modell.ps1` skriver `data/ki-modell-klar` (`Ki-MerkKlar`) når Gemma er hentet, når Ollama alt har modellen, og når en egen nøkkel er lagret. Ved en feil eller et «ikke nå» skrives ingenting.
  - **Webserveren:** `modellen_er_klar()` i `src/app.py` sjekker bare om fila finnes, ved siden av `db/`, uten nettverk.
  - **Det siden sier:** har siste dag ingen KI-tekst og fila finnes, står det «Ingen KI-tekst for denne dagen ennå. Språkmodellen er klar, og teksten kommer ved neste henting.» på aksjesiden. I «Børsdagen kort fortalt» står det «Dagen er uten KI-tekst ennå. Språkmodellen er klar, og teksten kommer ved neste henting.». Ingen av dem har lenke (`MODELLEN_ER_KLAR` og `DAGEN_MODELLEN_ER_KLAR` i `src/ki_visning.py`).
  - **Uten fila:** står teksten med lenken som før.
  - **Testene:** `test_modellen_er_klar_uten_lenken` og `test_uten_rad_med_modellen_klar` feilet mot koden fra før. Testene for startskriptet krever fila etter at Gemma er hentet, når modellen finnes, og når en egen nøkkel er lagret.
  - **Kjent begrensning (lav):** fila slettes ikke hvis modellen fjernes senere. Da står «klar» til teksten kommer eller fila slettes. I Docker og med uv skrives fila ikke, og siden er som før.
- **«Hent Gemma» (21:08, steg 2):** `start/ki-modell.ps1` er lest 09.12 fra kl. 21:06, innenfor de 30 minuttene, og grunnen er ikke funnet.
  - **Hypotese, ikke bevist:** rett etter installasjonen venter skriptet høyst 30 sekunder på at Ollama svarer (`Ki-Vent 30`). Første start for en ny bruker kan ta lenger tid. Da står «Ollama svarte ikke etter 30 sekunder», og neste forsøk går fordi Ollama da kjører.
  - **Det som er gjort:** README-en (linja «Ekte kurser») og `docs/hjelp.md` sier «Feiler «Hent Gemma», prøv en gang til.», og feilen er ført som kjent i `.logs/marian-osen/issues.md`.
  - **Forslag til gruppen (lav):** en lengre frist rett etter en ny installasjon. *Svar 09.12 kl. 22:47, steg 2 (gruppens svar, rådet anbefalte det):* bygget.
    - Rett etter en ny installasjon av Ollama er fristen 120 sekunder i stedet for 30 (`Ki-HentGemma`).
    - Mens vinduet venter, står «Venter på at Ollama starter (høyst N sekunder) …» (`Ki-StartOllama`).
    - Testen `test_fristen_er_2_minutter_rett_etter_en_ny_installasjon` sjekker 120 etter en ny installasjon og 30 når Ollama fantes fra før.
    - Setningen «Feiler «Hent Gemma», prøv en gang til.» står. Merket som ikke slettes når modellen fjernes, står som lavt, etter samme svar.
- **Vinduet for nøkkelen (21:08, steg 2):** `start/start.ps1` og `start/start.sh` sier det i tre nummererte linjer:
  1. «1. Lag en gratis konto (siden åpnes nå).»
  2. «2. Kopier «API token» under «Dashboard»»
  3. «3. Lim den inn her med høyreklikk eller Ctrl+V, og trykk Enter.» På Mac står «Cmd+V».

  Tre ting er beholdt fra før (regel 13, lavt): «Har du en konto hos EODHD fra før, logger du inn.» (U75), «med kopiknappen til høyre» (forprøven 24.10), og at nøkkelen vises som stjerner på Windows og ikke vises på Mac. Ordene på siden hos EODHD er ikke sett på nytt, fordi det krever en konto. «API token» og «Dashboard» er fra forprøven 24.10. `docs/installasjon.md` sier det samme i tre steg.
- **ZIP-fila (21:20, steg 2):** «Den ekte versjonen» i «Til faglærer», linja «Ekte kurser» og avsnittet om dobbeltklikket i installasjonen sier: «last ned ZIP-fila fra GitHub (Code → Download ZIP), pakk den ut og dobbeltklikk «Start den ekte versjonen» der». Vernet i en klon står.
- **Navnet (21:56):** gruppens egne ord står ordrett som eget avsnitt rett etter beskrivelsen, før «Innhold». Testene for toppen er rettet.
- **Avtrykkene i `tests/test_docker.py`:** de er regnet ut på nytt fordi `src/app.py` og installasjonen er endret. Bildene er ikke tatt på nytt.

## Det som krevde kode (lagt fram før svaret kl. 21:08)

Fra «Det som følger» etter README-prøven 07.12 i `docs/kvalitetssikring.md` §9:

1. **KI-delen når Gemma er klar:** `src/templates/aksje.html:432` og `src/templates/index.html:484` viser «Slik slår du den på» med lenke til installasjonen når det ikke finnes noen tekst. Ved prøven sto lenken der selv om Gemma var hentet, fordi teksten først kommer ved neste henting. Gruppen ba om at siden da sier at modellen er klar og at teksten kommer ved neste henting, uten lenke. Det krever at appen kan se at modellen er hentet.
2. **«Hent Gemma» feilet første gang** for en ny Windows-bruker uten administratorrettigheter, og feilmeldingen ble ikke tatt vare på. Koden i `start/ki-modell.ps1` må leses for å finne grunnen.
3. **Vinduet og de tre stegene for nøkkelen:** vinduet sier allerede at du skal lage en konto, hvor nøkkelen står og at den skal limes inn (se over). Om det er «rett ut» nok, må gruppen vurdere. Det er tekst i startskriptene, og derfor kode.

## Det som ikke er slått opp

- Godkjenningen 09.12 kl. 00:22 står ikke i noen dagsfil i repoet. Teksten er tatt ordrett fra svaret kl. 20:50, som sier at det er den godkjente teksten. *Svar 09.12 kl. 21:08, steg 1:* godkjenningen ble gitt hos rådet og står i rådets logg, ikke i en dagsfil.
- Prøven på en ny Windows-bruker er ikke tatt på nytt. Den neste er mandag 14.12.

## Gjennomgangen (10.12)

Fire roller på Opus leste head `f56cbd1f` med git, uten å kjøre noe. Ingen fant høye funn.

| Rolle | Høy | Middels | Lav |
|---|---|---|---|
| BL | 0 | 2 | 7 |
| ECH | 0 | 2 | 4 |
| TH | 0 | 0 | 6 |
| AKF | 0 | 1 | 8 |

### Til gruppen (middels, regel 25), åpne

*Lagt til 10.12: besvart av gruppen 10.12 kl. 11:40, alle etter rådets anbefaling. Svarene står ved hvert punkt, og de er bygget.*

- **T1 (BL1 + ECH1):** «Språkmodellen er klar, og teksten kommer ved neste henting.» lover tekst for en dag som ikke kan få den, fordi KI-tekst bare kan lages for inneværende børsdag (AD-7). Startes appen på dagtid, er siste dag i basen forrige børsdag.
  - *Forslag:* teksten står bare når siste dag er inneværende børsdag. Ellers står: «Språkmodellen er klar. KI-teksten lages fra neste henting etter kl. 22, ikke for denne dagen.»
  - *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* som foreslått. Bygget i `40ca07c9`: `kan_faa_teksten()` i `src/app.py` sammenligner med inneværende børsdag, som `skrivbar()` i `ki_tekst.py`, på aksjesiden og ved «Børsdagen kort fortalt». `test_modellen_er_klar_men_dagen_er_ikke_innevaerende` og `test_merket_naar_dagen_ikke_er_innevaerende` (søndag etter fredagen, mandag på dagtid, 31.12) feilet mot koden fra før. Hjelpen sier det i `c29b1ed9`.
- **T2 (BL2 + AKF1 + ECH4):** i `docs/installasjon.md` står ZIP-setningen foran «Der stopper vinduet …», så «Der» peker på ZIP-kopien.
  - *Forslag:* «I en klon stopper vinduet …», og den doble setningen om «Download ZIP» tas bort.
  - *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* som foreslått. Bygget i `a09be45d`, med `test_installasjonen_sier_hvor_vinduet_stopper_og_hva_mac_bruker`.
- **T3 (ECH2):** merket viser det vinduet så ved start, ikke det hentingen fant, for eksempel når Ollama ikke svarer om kvelden eller nøkkelen ikke kan sendes.
  - *Forslag:* hentingen eier merket. Den sletter det når teksten ikke kan lages på grunn av modellen eller nøkkelen, og skriver det når rader er skrevet. Delen om `OSE_KI_TJENESTE=av` er bygget som BL6.
  - *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* som foreslått. Bygget i `c29b1ed9`: `merk_klar()` i `src/ki_tekst.py`, kalt med `merke=modellmerket(base_sti)` fra de fire stedene i `fetch_prices.py`. Merket skrives når modellen har gitt tekst, også en tekst kontrollen stoppet. Det slettes når sjekken sier at modellen eller nøkkelen ikke er klar, når modellen feilet for alle radene som ble skrevet, og uten modell. Ble ingen rader skrevet, står det. Demoen sender ikke med merket. De ti testene i `TestMerketForModellen` feilet mot koden fra før. Det dekker også ECH3: hentes modellen for hånd eller på Mac, skrives merket etter første tekst.
- **T4 (ECH6, lav, men gruppens tekst):** avsnittet «Den ekte versjonen» sier at vinduet tilbyr Gemma. Det gjør det bare på Windows.
  - *Forslag:* teksten står, og installasjonen sier hva Mac bruker. Alternativet er «på Windows» i setningen.
  - *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* «på Windows» settes inn i gruppens setning i «Den ekte versjonen», så den stemmer på Mac, og installasjonen sier hva Mac bruker. Bygget i `a09be45d`: «som vinduet på Windows tilbyr å hente», og et avsnitt «**På Mac** spør ikke vinduet om KI-teksten.» i «Den lokale modellen for KI-teksten».

### Lave, bygget etter den stående regelen 08.12 kl. 21:43

Commitene er `de18336a` (BL6 og TH3), `e12abd0d` (BL8), `f52aa06c` (hjelpen og TH1), `25a83ecb` (TH2), `fd7a48c0` (TH4), `4946408c` (AKF8) og `441390ce` (BL3, BL4, AKF2 og AKF3). Kodetestene: 7851 passed og 25 skipped, med ett avtrykk rettet etterpå (pila «Dokumentene» etter AKF8).

- **BL3 og AKF2:** linja i `docs/skjermene.md` sier hva storyen endrer, og hvorfor det ikke er tatt bilde.
- **BL4 og AKF3:** `epics.md` har en datert linje for svaret kl. 22:47 med to nye kontrollpunkter, og `sprint-status.yaml` har en ny kommentarlinje.
- **BL5, ECH5 og AKF7:** hjelpen har svaret «Det står at språkmodellen er klar.», og installasjonen sier når `data\ki-modell-klar` skrives og at fila kan slettes. Testen `test_hjelpen_og_installasjonen_forklarer_merket` feilet uten dem.
- **BL6:** `modellen_er_klar()` sier nei når `OSE_KI_TJENESTE=av` står i miljøet eller i `.env`, uten å importere `ki_tekst` (AD-10). Testene `test_merket_teller_ikke_naar_ki_er_av` (aksjesiden og «Børsdagen kort fortalt») feilet mot koden fra før.
- **BL8:** spørsmålet under de tre linjene er bare «Nøkkelen», så vinduet ikke ber om det samme to ganger. Installasjonen sier «og vinduet viser tre steg». Testen for vinduet feilet mot skriptene fra før.
- **ECH3, kjent begrensning (lav):** merket skrives bare av vinduet på Windows. Hentes modellen for hånd, etter et «3» eller på Mac, skrives det ikke, og siden viser lenken som før. Installasjonen sier det nå. T3 vil dekke det hvis hentingen eier merket.
- **TH1:** `test_hjelpen_sier_at_hent_gemma_kan_proeves_igjen`. Den strammer inn og besto mot koden fra før.
- **TH2:** `test_merket_naar_en_stoppet_ollama_startes_og_har_modellen`. Den feilet med `Ki-MerkKlar` tatt bort fra den veien (prøvd 10.12).
- **TH3:** `test_merket_endrer_ikke_en_eldre_dag` og `test_merket_endrer_ikke_de_andre_tilfellene`. De feilet med sjekken av merket flyttet foran (prøvd 10.12). Demoen er ikke med, fordi demoen har KI-tekst for siste dag.
- **TH4:** `TIL_FAGLAERER_AVSNITTENE` i `tests/test_docker.py` har de fire avsnittene ordrett. Testen feilet med ett ord endret (prøvd 10.12).
- **TH5:** to rader i tabellen «Det som er tatt ut av README-en».
- **TH6 og AKF9, avvik fra regel 8:** avtrykkene for `src/app.py` og installasjonen ble regnet ut i `71471614`, commiten for navnet, ikke i `4eb5d74f` og `dc330428`. `4eb5d74f` har også både KI-delen og fristen for «Hent Gemma», og `202178eb` både ZIP-steget og setningen om «Hent Gemma». Historikken skrives ikke om (regel 7). Avtrykkene har nå historikklinjer.
- **AKF4:** `updated` er satt fra `date`, og «Sjekket mot koden» og «Det som er gjort» har Rettet-linjer.
- **AKF5:** linja om «Hent Gemma» i `.logs/marian-osen/issues.md` føres med sesjonsloggen på main.
- **AKF6, åpent punkt:** ordene «API token» og «Dashboard» hos EODHD er fra forprøven 24.10, ikke sett på nytt 09.12, fordi det krever en konto. *Forslag:* de sjekkes ved prøven 14.12. README-en følger gjennom gruppens tekst i «Til faglærer» og lenken til installasjonen, og de tre stegene står ikke i «Ekte kurser».
- **AKF8:** README-en sier «brukertest 2 tatt 05.12» i stedet for «gjenstår» (`docs/brukertest.md`, «Før testen (brukertest 2)»). Avtrykket i pila «Dokumentene» er regnet ut på nytt.

### Ikke bygget, fordi forslaget endrer gruppens ord eller går mot et svar

- **Spørsmål A, BL7:** «Med Docker Desktop: [steg 1–4]» stopper før demoen startes. Steg 5–7 står i pila «Demoen». Teksten er gruppens. *Spørsmål:* «steg 1–7», lenken til `#demoen` tilbake, eller som det står?
  - *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* «**Med Docker Desktop:** [steg 1–4](docs/installasjon.md#med-docker-desktop), så [demoen](docs/installasjon.md#demoen).» Bygget i `a09be45d`, med de tre testene som holder linja.
- **Spørsmål B, TH5:** setningen om at appen har fått rikere KI-tekster og en ny omvisning etter brukertestene, står ikke noe annet sted. *Spørsmål:* står den ute, eller skal den inn under «Prosessen og KI-bruken»?
  - *Svar 10.12 kl. 11:40 (gruppen, rådet anbefalte det):* setningen står ute. Ingenting er endret.
- **BL9:** de to første delene går mot svarene, og den tredje er T4.
  - ZIP-steget i linja «Ekte kurser» står etter svaret kl. 21:20, steg 2: «og i delen om den ekte versjonen».
  - «Feiler «Hent Gemma», prøv en gang til.» er gruppens ord, og svaret kl. 22:47 sier at setningen står.
  - *Lagt til 10.12:* linja «Ekte kurser» sier fortsatt «Første gang tilbyr den også å hente Gemma», uten «på Windows». Svaret på T4 gjaldt avsnittet «Den ekte versjonen», så linja er ikke endret. Den legges fram med de andre ordene under.
- **Ordene vinduet har valgt selv:** AKF lister ti steder der ordene ikke er gruppens, for eksempel «(høyst N sekunder)» i linja mens vinduet venter, og innholdet i merket. De står i `9-34-AKF.md` i scratchpad og legges fram med T1–T4.

*Ferdig 2026-12-10:* flettet i `06d191a4` (#207), låst til head-en `40f6ca17`, med CI grønn i alle fire jobbene (run 48541289218) og --dokumentene grønn (4177 passed og 8 skipped). Radene står i `docs/kvalitetssikring.md`.
