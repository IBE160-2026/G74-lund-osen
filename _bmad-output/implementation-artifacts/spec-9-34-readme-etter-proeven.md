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
| Underpunktet «Hovedflyten i demoen» (story 8.26, gruppens svar 12.11 kl. 16:23) | Står ikke noe annet sted i README-en. Avsnittet «Demoen» sier at omvisningen åpner seg selv første gang. Det følger av den godkjente teksten. Gruppen kan si fra hvis hovedflyten skal tilbake. |

## Sjekket mot koden

- **Nøkkelen:** første gang skriver vinduet i `start/start.ps1:275–279` og `start/start.sh:185–191` dette:
  - «Lag en gratis konto. Har du en konto hos EODHD fra før, logger du inn. Nøkkelen står som «API token» under «Dashboard» hos EODHD, med kopiknappen til høyre.»
  - «Lim den inn her med Ctrl+V eller et høyreklikk.»
  - Spørsmålet «Lim inn nøkkelen og trykk Enter».

  README-teksten «Lag en gratis konto hos EODHD, kopier nøkkelen derfra og lim den inn når vinduet spør.» stemmer med dette.
- **Snarveiene** heter «OSE Signal (demo)» og «OSE Signal» (`start/snarvei.ps1:17–18`).
- **Den ekte versjonen** starter ikke i en klon (`start/start.ps1:223`).
- **«Vis meg rundt»** står ikke i README-en.

## Det som krever kode (legges fram, ikke gjort her)

Fra «Det som følger» etter README-prøven 07.12 i `docs/kvalitetssikring.md` §9:

1. **KI-delen når Gemma er klar:** `src/templates/aksje.html:432` og `src/templates/index.html:484` viser «Slik slår du den på» med lenke til installasjonen når det ikke finnes noen tekst. Ved prøven sto lenken der selv om Gemma var hentet, fordi teksten først kommer ved neste henting. Gruppen ba om at siden da sier at modellen er klar og at teksten kommer ved neste henting, uten lenke. Det krever at appen kan se at modellen er hentet.
2. **«Hent Gemma» feilet første gang** for en ny Windows-bruker uten administratorrettigheter, og feilmeldingen ble ikke tatt vare på. Koden i `start/ki-modell.ps1` må leses for å finne grunnen.
3. **Vinduet og de tre stegene for nøkkelen:** vinduet sier allerede at du skal lage en konto, hvor nøkkelen står og at den skal limes inn (se over). Om det er «rett ut» nok, må gruppen vurdere. Det er tekst i startskriptene, og derfor kode.

## Det som ikke er slått opp

- Godkjenningen 09.12 kl. 00:22 står ikke i noen dagsfil i repoet. Teksten er tatt ordrett fra svaret kl. 20:50, som sier at det er den godkjente teksten.
- Prøven på en ny Windows-bruker er ikke tatt på nytt. Den neste er mandag 14.12.
