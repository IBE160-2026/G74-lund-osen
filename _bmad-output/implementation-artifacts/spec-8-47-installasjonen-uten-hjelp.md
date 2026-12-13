---
title: 'Story 8.47: Installasjonen uten hjelp'
type: 'feature'
created: '2026-12-13'
updated: '2026-12-13T22:30'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '9f4011fb'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-13.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-3-7-snarveien-spoer-foer-nettleseren.md'
  - '{project-root}/docs/installasjon.md'
  - '{project-root}/docs/brukertest.md'
---

Skrevet 13.12 kl. 22:30 (`date`) på grenen `story-8-47-installasjonen-uten-hjelp`
i worktreen `G74-lund-osen-8-47`, som står på `9f4011fb` (`origin/main`).
Storyen bygges i natt etter 8.46, og 8.44 og 8.46 går foran. Den flettes
mandag 14.12 på dagtid, låst til head-en når CI er grønn, etter én runde med
fire roller (regel 25).

**Ingen pytest i natt.** 8.44 og 8.46 går foran i pytest-køen, og det er
pytest-pause kl. 22:15–23:50. Bare ruff, `py_compile` og PowerShell-parsing
uten å kjøre (`[System.Management.Automation.Language.Parser]::ParseFile`) er
kjørt. Hver test står i en egen commit før rettingen, og **den røde kjøringen
tas når vinduet gir beskjed**. Startskriptene er ikke kjørt, Ollama og Gemma er
ikke installert, ingen snarvei er laget på denne maskinen, og ingen nett eller
API-kall er brukt. Basen, kveldsjobben og databasekopiene er ikke rørt.

## Storyen

Som **bruker uten teknisk kompetanse** vil jeg laste ned OSE Signal,
dobbeltklikke én gang og få appen åpnet i nettleseren, med KI-teksten på og en
snarvei på skrivebordet, uten å svare på spørsmål underveis, så jeg kan
installere og starte appen uten hjelp.

## Grunnlaget

| Kilde | Hva den avgjør |
|---|---|
| Gruppens instruksjon 13.12 kl. 21:55, steg 0–3 (`docs/ai-prompts/2026-12-13.md`, «Kl. 21:55: 8.47, installasjonen uten hjelp») | Hele oppdraget. Steg 2 er endringene, steg 3 er arbeidsmåten. |
| Samme instruksjon, steg 1 | «Funnene føres i docs/brukertest.md, datert 13.12, med gruppens ord.» Gruppens egne notater fra testen er ikke i repoet, så bare ordene i instruksjonen er ført (se «Funnene» under). |
| `spec-3-7-snarveien-spoer-foer-nettleseren.md` (BH8 og ECH9) | «Ollama-appen og `ollama serve` kan starte samtidig etter installasjonen» — at installasjonen starter Ollama-appen, er ført der 12.11. |
| `start/start.ps1`, `start/start.sh`, `start/ki-modell.ps1`, `start/snarvei.ps1`, `start/frist.ps1` på `9f4011fb` | Spørsmålene, pausene og fristene i dag (tabellene under). |

### Funnene fra brukertesten av installasjonen 13.12

Med gruppens ord fra instruksjonen, sitert, og ikke noe mer. Det eneste som
står som et funn, er at Gemma åpnet seg i et eget vindu; resten står som
endringer. Ingen navn eller noe som kan kjenne testpersonen igjen.

1. «Ingen spørsmål og ingen pauser: «J» og «Enter» fjernes.»
2. «Ingen installasjonsvalg: Ollama og Gemma (dagens valg 1) installeres
   automatisk.»
3. «Ingen fast tidsgrense på 30 sekunder.»
4. «Finn ut hvorfor Gemma åpnet seg i et eget vindu under testen (trolig
   Ollama sitt eget program som starter med vindu)»

## Det som er slått opp

Linjenumrene gjelder `9f4011fb`.

### Spørsmålene og pausene i dag

Alt som venter på et tastetrykk i det brukeren går gjennom fra dobbeltklikket
til appen er åpen:

| Sted | Hva det venter på | Gjelder |
|---|---|---|
| `start.ps1` 241, `start.sh` 157 | «Installere uv nå? Skriv j og trykk Enter for ja» | begge versjonene, første gang |
| `start.ps1` 284, `start.sh` 194 | «Nøkkelen» fra EODHD (lim inn og Enter) | den ekte, første gang |
| `ki-modell.ps1` 254 | «Skriv 1, 2 eller 3 og trykk Enter (bare Enter er 3)», høyst 30 sekunder | den ekte, Windows |
| `ki-modell.ps1` 197 og 206 | tjenesten (g, a eller o) og nøkkelen ved valg 2 | den ekte, Windows |
| `ki-modell.ps1` 177 | «Installer Ollama, og trykk Enter her …» uten winget, høyst 10 minutter | den ekte, Windows |
| `snarvei.ps1` 72 | «Lage snarveien … Skriv j og trykk Enter for ja, eller bare Enter for nei», høyst 30 sekunder | begge versjonene, Windows |
| `start.ps1` 32, `start.sh` 29 | «Trykk Enter for å lukke vinduet» | bare når noe har feilet |

### Tidsgrensene i dag

- `frist.ps1` 15: `Svar-Frist` gir 30 sekunder for spørsmålene i
  `ki-modell.ps1` og `snarvei.ps1`.
- `ki-modell.ps1` 133–147 og 180: Ollama får 30 sekunder til å svare, 120 rett
  etter en ny installasjon (9.34), og 10 sekunder før spørsmålet.
- `ki-modell.ps1` 185: `& $ollama pull $KiModell` venter uten grense og viser
  Ollamas egen framdrift.

### Demoen og den ekte versjonen deler oppstarten

Bare som fakta; gruppen har ikke gitt et oppdrag om demoen.

- `Start demoen.cmd` og `Start den ekte versjonen.cmd` kjører begge
  `start\start.ps1`, med `-Versjon demo` eller `-Versjon ekte`. `.command`-filene
  kjører begge `start/start.sh` med `demo` eller `ekte`.
- **Felles i `start.ps1` og `start.sh`:** porten, uv og spørsmålet om uv,
  `uv sync`, webserveren, ventingen på at den svarer, nettleseren og
  feilmeldingene. **Bare den ekte:** vernet mot en klon, nøkkelen,
  `Tilby-KI` (bare `start.ps1`, 300–301) og hentingen. **Bare demoen:**
  demobasen.
- **Snarveien** (`snarvei.ps1`) er felles kode med versjonen som argument:
  «OSE Signal (demo)» for demoen og «OSE Signal» for den ekte.
- **Følgen for 8.47:** at uv installeres uten spørsmål, gjelder også demoen,
  fordi det er samme kodelinje. Snarveien uten spørsmål, KI-installasjonen og
  lenken er bygget bare for den ekte versjonen. Demoen spør om snarveien som
  før, med fristen på 30 sekunder. Se spørsmål 3 under «Til gruppen».

### Hvorfor Gemma åpnet seg i et eget vindu

**Hva koden sier.** `ki-modell.ps1` 141 starter `ollama serve` med
`Start-Process -FilePath $Ollama -ArgumentList 'serve' -WindowStyle Hidden`.
Skriptet ber altså om et skjult vindu for Ollama, og `ollama pull` (185)
kjører i det samme vinduet som installasjonen. Ingen linje i skriptet åpner
et vindu for Gemma. Vinduet kom derfor fra et program skriptet ikke starter
med et eget vindu selv, og det er to kandidater:

1. **Ollama-programmet som installasjonen starter.** `winget install`
   (`ki-modell.ps1` 167) kjører Ollamas eget installasjonsprogram, og
   spesifikasjonen for 3.7 (BH8 og ECH9) fører at Ollama-appen starter etter
   installasjonen. Om den appen åpner et vindu, og hva det viser, er **ikke
   slått opp**: det krever Ollamas dokumentasjon eller en ekte installasjon,
   og ingen nett er brukt i natt.
2. **`-WindowStyle Hidden` gjennom `Start-Process`.** `Start-Process` starter
   programmet gjennom Windows-skallet. Om et skjult vindu blir vist likevel når
   Windows Terminal er standardterminalen (Windows 11), er **ikke slått opp**.
   `ollama serve` skriver Ollamas logg, også når den laster Gemma, så et slikt
   vindu ville sett ut som et vindu for Gemma.

**Det som gjøres i 8.47, mot begge.** (1) Etter en ny installasjon lukkes
Ollama-programmet installasjonen startet (`ollama app`, bare prosesser som
startet etter at installasjonen begynte). Navnet på prosessen er **ikke slått
opp**; finnes den ikke, skjer ingenting. (2) `ollama serve` startes uten
vindu, gjennom .NET med `CreateNoWindow` og uten skallet, som `netstat` i
`start.ps1` (98–101). Årsaken bekreftes på sjekklista mandag (punkt 6–8).

## Endringene

### Windows, den ekte versjonen

1. **uv uten spørsmål.** Mangler uv, installeres den med den offisielle
   installasjonen, som før etter et ja.
2. **Nøkkelen fra EODHD** spørres etter som før, første gang. Det er det
   eneste brukeren skriver i vinduet (spørsmål 1 under).
3. **Ollama og Gemma uten valg** (`Tilby-KI` i `ki-modell.ps1`): ingen meny,
   ingen frist. Har Ollama modellen, skjer ingenting. Ellers:
   - svarer ikke Ollama, og den ikke er installert: «Installerer Ollama …», så
     linja fra gruppen, «Windows kan spørre om tillatelse. Trykk Ja for å
     fortsette.», og `winget install` som før. Ollama-programmet installasjonen
     åpnet, lukkes;
   - Ollama startes uten vindu, og vinduet venter til den svarer;
   - Gemma hentes gjennom Ollamas `/api/pull`, og vinduet viser
     «Henter Gemma … 45 %» for hvert femte prosent;
   - henger en del i over 20 minutter (installasjonen, starten eller
     hentingen uten framgang), sier vinduet hva som mangler, og går videre;
   - feiler noe, starter appen uten KI-tekst med én linje om at KI-teksten
     kommer når Gemma er klar, og neste start prøver igjen. Ingenting huskes
     som nei.
4. **Valg 2 og 3 er borte fra vinduet.** Egen nøkkel til Gemini, Anthropic
   eller OpenAI settes i `.env`, som `docs/installasjon.md` alt beskriver
   («Egen nøkkel til Gemini, Anthropic eller OpenAI»). Et «ikke nå» fra før
   (`data\ki-nei-ekte`) gjelder fortsatt (spørsmål 2).
5. **Snarveien «OSE Signal»** lages uten spørsmål. Peker den på en annen kopi
   av den ekte versjonen, settes den til denne kopien (spørsmål 4). Et nei fra
   før (`data\snarvei-nei-ekte` og `-nei-flytt-ekte`) gjelder fortsatt.
6. **Nettleseren** åpnes når appen svarer, som før, og så står lenken
   «Trykk her for å åpne OSE Signal: http://127.0.0.1:8000» i vinduet.
7. **Pausen ved en feil** («Trykk Enter for å lukke vinduet») står, fordi
   vinduet ellers lukkes før feilmeldingen kan leses (spørsmål 5).

### macOS

- uv uten spørsmål, som på Windows, og lenken etter at nettleseren er åpnet.
- **Ikke bygget på Mac:** Ollama og Gemma, og snarveien. Vinduet på Mac har
  aldri tilbudt dem (`Tilby-KI` returnerer utenfor Windows, og `start.sh`
  kaller den ikke). Se «Det som ikke er gjort».

### For testene og CI

- `OSE_START_SVAR_JA=1` (CI) gir som før verken KI-installasjon eller
  snarvei, og ingen pause ved en feil. Den svarer ikke lenger på noe, fordi
  det ikke er noe spørsmål om uv.
- **Ny:** `OSE_START_UTEN_INSTALLASJON=1` installerer verken uv eller Ollama og
  henter ikke Gemma. Testene som kjører hele skriptet, setter den, så ingen
  test kan laste ned noe (før stoppet de på et nei til spørsmålet om uv).
- **Ny:** `OSE_START_KI_GRENSE` setter grensen på 20 minutter i sekunder i
  testene. Den erstatter `OSE_START_OLLAMA_VENT`.
- **Ny:** `OSE_START_KI=1` kjører KI-installasjonen også med
  `OSE_START_SVAR_JA=1` (testene). Den erstatter `OSE_START_SVAR_KI`,
  `OSE_START_SVAR_KI_TJENESTE` og `OSE_START_SVAR_KI_NOEKKEL`, som er borte med
  spørsmålene.

## Akseptkriteriene

- **AK1.** I `start.ps1`, `start.sh`, `ki-modell.ps1` og den ekte versjonens
  vei gjennom `snarvei.ps1` finnes ingen `Read-Host`, `read -r` eller
  `Les-Med-Frist` utenom nøkkelen fra EODHD og pausen etter en feil (test).
- **AK2.** uv installeres uten spørsmål, med den offisielle installasjonen, og
  `OSE_START_UTEN_INSTALLASJON=1` stopper før installasjonen (test).
- **AK3.** Ingen meny med 1, 2 og 3. Mangler Ollama, kommer «Windows kan spørre
  om tillatelse. Trykk Ja for å fortsette.» rett før `winget install` (test
  med falsk winget).
- **AK4.** Ingen fast frist på 30 sekunder i den ekte versjonens vei: Ollama
  og Gemma får hver 20 minutter uten framgang, og grensen kan settes i
  testene (test).
- **AK5.** Gemma hentes med framdrift i vanlige ord: «Henter Gemma … 45 %»,
  med hardt mellomrom foran % (regel 21), for hvert femte prosent (test med
  falsk Ollama på 127.0.0.1).
- **AK6.** Feiler Ollama eller Gemma, eller henger en del i over grensen, står
  én linje som sier hva som mangler, og at KI-teksten kommer når Gemma er klar,
  og appen starter. Ingenting huskes, så neste start prøver igjen (test).
- **AK7.** `ollama serve` startes uten vindu og uten `Start-Process`, og
  Ollama-programmet installasjonen åpnet, lukkes (test av koden; selve vinduet
  på sjekklista).
- **AK8.** Snarveien «OSE Signal» lages uten spørsmål for den ekte versjonen,
  med ikonet, og demoen spør som før (test).
- **AK9.** Etter at nettleseren er åpnet, står «Trykk her for å åpne OSE
  Signal: http://127.0.0.1:8000» i vinduet, i begge skriptene (test).
- **AK10.** README-en og `docs/installasjon.md` og `docs/hjelp.md` sier det
  samme som vinduet, med færre steg (test av ordene).
- **AK11.** CI: stegene for dobbeltklikket på Windows og Mac kjører som før,
  og et nytt steg kjører testene for 8.47 på Windows og feiler hvis en hoppes
  over.

## Testene

Testene for 8.47 står i `tests/test_installasjonen_uten_hjelp_8_47.py`. Eldre
tester som sjekket spørsmålene, er endret i samme testcommit. Hver testcommit
står før rettingen, og listen med commitene står under «Det som ble gjort».
**Den røde kjøringen tas når vinduet gir beskjed**, og den grønne etter
rettingen, med hele testsettet før flettingen.

## Til gruppen

### Tekstene, ordrett, før og etter

Tekstene fra gruppen: «Windows kan spørre om tillatelse. Trykk Ja for å
fortsette.» og «Trykk her for å åpne OSE Signal». Resten er forslag.

| Sted | Før | Etter |
|---|---|---|
| `start.ps1` og `start.sh`, uv | «uv er ikke installert. Den offisielle installasjonen fra astral.sh legger den i brukermappa di.» og spørsmålet «Installere uv nå? Skriv j og trykk Enter for ja» | «uv er ikke installert, så den installeres nå med den offisielle installasjonen fra astral.sh, i brukermappa di.» |
| samme, et nei | «uv er ikke installert, og appen kan ikke starte uten. Dobbeltklikk på nytt, og skriv j og trykk Enter når vinduet spør om uv.» | tatt bort |
| samme, bare testene | – | «uv er ikke installert, og OSE_START_UTEN_INSTALLASJON=1 lar ikke vinduet installere den.» |
| `start.ps1` og `start.sh`, etter nettleseren (den ekte) | – | «Trykk her for å åpne OSE Signal: http://127.0.0.1:8000» |
| `ki-modell.ps1`, innledningen | Menyen med «KI-teksten på aksjesidene skrives av en språkmodell. Appen virker også uten.», valg 1–3 og «Skriv 1, 2 eller 3 og trykk Enter (bare Enter er 3)» | «KI-teksten på aksjesidene skrives av Gemma, en gratis språkmodell som kjører på denne maskinen. Ollama og Gemma installeres nå, og ingenting sendes ut.» |
| `ki-modell.ps1`, Ollama | «Installerer Ollama med winget (Ollama.Ollama).» | «Installerer Ollama, programmet Gemma kjører i.» og så «Windows kan spørre om tillatelse. Trykk Ja for å fortsette.» |
| `ki-modell.ps1`, uten winget | «winget finnes ikke på denne maskinen. Siden der Ollama lastes ned, åpnes nå: https://ollama.com/download» og «Installer Ollama, og trykk Enter her når den er installert (vinduet venter i høyst 10 minutter)» | «winget finnes ikke på denne maskinen, så Ollama kan ikke installeres av seg selv. Siden der Ollama lastes ned, åpnes nå: https://ollama.com/download», og så linja for en feil med «Ollama er ikke installert.» |
| `ki-modell.ps1`, starten | «Starter Ollama.» og «Venter på at Ollama starter (høyst 30 sekunder) …» | «Starter Ollama i bakgrunnen …» |
| `ki-modell.ps1`, hentingen | «Henter gemma4:e4b. Framdriften står under.» og Ollamas egen framdrift | «Henter Gemma … 0 %», «Henter Gemma … 5 %» og så videre til 100 % |
| `ki-modell.ps1`, ferdig | «Gemma er hentet. Hentingen lager KI-teksten med den, og ingenting sendes ut.» | uendret |
| `ki-modell.ps1`, linja for en feil | «‹hva› Appen starter som før, uten KI-tekst. Vinduet spør igjen neste gang, og hvordan det gjøres for hånd, står under «Den lokale modellen for KI-teksten» i docs/installasjon.md.» | «‹hva› Appen starter uten KI-tekst. KI-teksten kommer når Gemma er klar, og neste start prøver igjen.» |
| ‹hva›, winget feilet | «Ollama kunne ikke installeres med winget (kode ‹n›). Sjekk at maskinen er koblet til nettet.» | uendret |
| ‹hva›, installasjonen henger | – | «Ollama er ikke installert etter 20 minutter.» |
| ‹hva›, Ollama starter ikke | «Ollama svarte ikke etter ‹n› sekunder.» | «Ollama har ikke startet etter 20 minutter.» |
| ‹hva›, Gemma henger | – | «Gemma har ikke kommet videre på 20 minutter.» |
| ‹hva›, Gemma feilet | «Gemma ble ikke hentet (kode ‹n›). Sjekk at maskinen er koblet til nettet.» | «Gemma ble ikke hentet (‹grunnen fra Ollama›). Sjekk at maskinen er koblet til nettet, og at det er plass på disken.» |
| ‹hva›, en uventet feil | «KI-valget stoppet: ‹feilen›» | «KI-installasjonen stoppet: ‹feilen›» |
| ‹hva›, bare testene | – | «Ollama er ikke installert (OSE_START_UTEN_INSTALLASJON=1).» |
| `ki-modell.ps1`, valg 2 og 3 | «Hvilken tjeneste? …», «Nøkkelen fra ‹tjeneste› limes inn …», «Valget er lagret i .env …», «Ingen KI-tekst nå. Vinduet spør ikke igjen. …» og de andre linjene i valg 2 og 3 | tatt bort |
| `snarvei.ps1`, den ekte | «Nettleseren åpner appen når du har svart.», «Lage snarveien «OSE Signal» på skrivebordet? …» og «Skal den starte denne kopien (‹mappe›) i stedet? …» | ingen spørsmål. Linjene «Snarveien «OSE Signal» ligger på skrivebordet.» og «Snarveien «OSE Signal» starter nå denne kopien.» står som før |

«20 minutter» står i tekstene fordi grensen er 20 minutter; i testene står
grensen i sekunder. Tallet i «Henter Gemma … 45 %» har hardt mellomrom foran
% etter regel 21; instruksjonen hadde vanlig mellomrom.

Tekstene i README-en, `docs/installasjon.md` og `docs/hjelp.md` står under
«Det som ble gjort», med før og etter, når de er skrevet.

### Spørsmål

Forslagene bygges i natt etter den stående regelen for lave (08.12 kl. 21:43).
Spørsmål 1 og 5 er på middels, fordi de gjelder målet «ingen spørsmål og ingen
pauser», og står åpne til gruppen har svart (regel 25).

1. **Nøkkelen fra EODHD** (middels). Den ekte versjonen trenger brukerens egen
   nøkkel, og vilkårene lar oss ikke dele vår (README, «API-nøkler»). Den er
   det eneste brukeren skriver i vinduet. *Forslag:* den står som i dag.
2. **Et «ikke nå» fra før** (lav). `data\ki-nei-ekte` fra et svar 3 før 8.47
   gjelder fortsatt, så den som har sagt nei, ikke får Ollama installert.
   *Forslag:* som bygget.
3. **Demoen** (lav, bare fakta). Demoen deler `start.ps1` og `start.sh` med den
   ekte. Den får uv uten spørsmål fordi det er samme linje, men spør fortsatt om
   snarveien, med fristen på 30 sekunder, og får ikke lenken. *Forslag:* ingen
   endring før gruppen gir et oppdrag om demoen.
4. **En snarvei til en annen kopi** (lav). Før spurte vinduet om den skulle
   starte denne kopien i stedet (svaret 11.11 kl. 13:47). Uten spørsmål må
   skriptet velge. *Forslag:* snarveien starter kopien som sist ble startet med
   dobbeltklikk, og vinduet sier det.
5. **Pausen ved en feil** (middels). «Trykk Enter for å lukke vinduet» står bare
   når noe har feilet, så feilmeldingen kan leses før vinduet lukkes. *Forslag:*
   den står.
6. **Lenken som kan trykkes** (lav). Om adressen kan trykkes på i vinduet,
   avgjøres av Windows og terminalen, ikke av skriptet, og er **ikke slått
   opp**. I Windows Terminal kan det kreve Ctrl og klikk. *Forslag:* linja
   har adressen etter gruppens ord, og punkt 11 på sjekklista prøver den.
7. **Hvis Ollama-programmet åpner seg ved neste pålogging** (lav). Lukkingen i
   8.47 gjelder rett etter installasjonen. Om Ollama starter med Windows og
   viser et vindu da, er ikke slått opp. *Forslag:* punkt 12 på sjekklista; et
   funn der blir en egen story.

## Sjekklista for en ny Windows-bruker mandag

Gruppen går gjennom den på en ny Windows-bruker uten uv, Ollama og snarvei, med
ZIP-fila fra grenen (eller main etter flettingen). Nøkkelen fra EODHD limes inn
uten å vises for andre, og den skrives ikke ned noe sted.

1. Last ned ZIP-fila, pakk den ut og dobbeltklikk «Start den ekte versjonen».
   Skriv ned om Windows advarte mot fila, og hva som måtte trykkes.
2. Ingen spørsmål om uv: vinduet sier at uv installeres, og fortsetter.
3. Vinduet spør bare etter nøkkelen fra EODHD, og ikke etter noe annet før
   appen er åpen.
4. Rett før Ollama installeres står «Windows kan spørre om tillatelse. Trykk Ja
   for å fortsette.» Skriv ned om Windows spurte, og om det var det eneste
   spørsmålet fra Windows.
5. Vinduet viser «Henter Gemma … ‹n› %» med tall som øker. Skriv ned hvor lang
   tid hentingen tok.
6. Ingen andre vinduer åpnes mens Ollama installeres og Gemma hentes, utenom
   Windows sitt spørsmål. Åpnes et vindu, skriv ned tittelen og hva det viser.
7. Etter installasjonen: står `ollama app` i Oppgavebehandling? (Navnet på
   prosessen bekrefter eller avkrefter kandidat 1.)
8. Står `ollama` (serve) i Oppgavebehandling uten et vindu på skjermen?
9. Snarveien «OSE Signal» ligger på skrivebordet, med ikonet, og starter appen.
10. Nettleseren åpner OSE Signal av seg selv når appen er klar.
11. Linja «Trykk her for å åpne OSE Signal: http://127.0.0.1:8000» står i
    vinduet. Prøv å trykke på adressen, og med Ctrl og klikk. Skriv ned hva som
    virket.
12. Logg av og på igjen. Åpnes et vindu fra Ollama av seg selv?
13. Feil med vilje (valgfritt): slå av nettet mens Gemma hentes. Linja sier
    hva som mangler, at KI-teksten kommer når Gemma er klar, og appen starter.
    Slå på nettet og dobbeltklikk snarveien: hentingen prøves igjen.
14. Tell handlingene fra nedlastingen til appen er åpen, og før tallet i
    `docs/brukertest.md`.

## Det som ikke er slått opp

- Ollamas installasjonsprogram, om Ollama-appen viser et vindu, og hva
  prosessen heter (ingen nett i natt).
- Formatet på svaret fra `/api/pull` (linjer med `status`, `digest`, `total`
  og `completed`) er skrevet etter det kjente API-et, ikke lest i Ollamas
  dokumentasjon i denne økta. Testene bruker en falsk Ollama med det formatet.
  Punkt 5 på sjekklista prøver det mot den ekte.
- Om `-WindowStyle Hidden` blir vist med Windows Terminal som
  standardterminal.
- Om adressen i vinduet kan trykkes på.

## Det som ikke er gjort

- Ingen pytest, ingen kjøring av startskriptene og ingen ekte installasjon.
- macOS: Ollama, Gemma og snarveien er ikke bygget, fordi vinduet på Mac aldri
  har hatt dem; det ville vært en ny funksjon, ikke en endring.
- uv og `uv sync` har ingen grense på 20 minutter: appen kan ikke starte uten
  dem, så det er ingenting å gå videre til.

## Det som ble gjort

Fylles inn etter byggingen.
