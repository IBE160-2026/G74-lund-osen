---
title: 'Story 9.34: README-en etter prøven 07.12'
type: 'chore'
created: '2026-12-09'
updated: '2026-12-09T20:58'
status: 'in-review'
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

## Sjekket mot koden

- **Nøkkelen:** første gang skriver vinduet i `start/start.ps1:275–279` og `start/start.sh:185–191` dette:
  - «Lag en gratis konto. Har du en konto hos EODHD fra før, logger du inn. Nøkkelen står som «API token» under «Dashboard» hos EODHD, med kopiknappen til høyre.»
  - «Lim den inn her med Ctrl+V eller et høyreklikk.»
  - Spørsmålet «Lim inn nøkkelen og trykk Enter».

  README-teksten «Lag en gratis konto hos EODHD, kopier nøkkelen derfra og lim den inn når vinduet spør.» stemmer med dette.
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
