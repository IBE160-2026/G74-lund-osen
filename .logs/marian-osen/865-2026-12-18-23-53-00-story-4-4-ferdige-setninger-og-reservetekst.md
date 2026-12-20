# Story 4.4: ferdige setninger og reservetekst

## 2026-12-18 kl. 23:53 — Marian Osen

### Oppgave
Gruppens svar 18.12 kl. 22:45 og 22:47, med nattillegget: story 4.4 i Epic 4. Setningene med tall skal gis ferdige under opplysningene, bare når feltet finnes. Når kontrollen stopper KI-teksten, skal siden vise en reservetekst etter faste regler. Spec, test først, kode, gjennomgang med fire roller, og én PR som står åpen. Tillegget kl. 23:22: slå opp hvilken base kveldsjobben bruker, og skriv «Før fletting og innhenting» i PR-en.

### Plan
- Spec: `_bmad-output/implementation-artifacts/spec-4-4-ferdige-setninger-naar-feltet-finnes.md`, godkjent i økta etter nattillegget.
- Testene først, så del A (promptversjon 8 og dag-4), del B (migrasjon 0018, porten, hentingen, visningen) og dokumentene.
- Gjennomgang med én agent på Opus i fire roller (BL, ECH, TH, AKF), avgjort etter regel 25 i økta.

### Resultat
- Worktree `G74-lund-osen-4-4`, gren `story-4-4-ferdige-setninger`, PR #252, åpen.
- Commits:
  - `8ab444af`: spec
  - `011d8217`: testene først
  - `ca34b8dd`: del A
  - `54cddacb`: del B
  - `b4a6a301`: dokumentene
  - `976ac8ec`, `aeb2a480` og `37125acd`: rettingene etter gjennomgangen
  - `b7e38b47`: spec-en med gjennomgangen
  - `84e040d5` og `8acae7b4`: dagsfila
- Gjennomgangen: 2 høye og 12 lave funn. 10 er rettet, 2 er delvis rettet, og 2 står.
- Testene er kjørt lokalt, én fil-gruppe om gangen: 1 584, 789, 114 og 155 tester, og alle besto. Hele pakken ble stoppet ved 15 % og kjøres i CI.
- Kveldsjobben bruker basen i hovedmappa (`data` er en junction). Den sjekker ut `origin/main` fra før midnatt, så en flettet 0018 kommer i jobben kvelden etter flettingen.
- Ingen kurser, ingen API-kall, ingen modell kjørt. Hovedmappa, `ose.db`, `G74-lund-osen-jobb` (bare lest) og kopiene er ikke rørt.

### Åpne punkter
- BL3: setningen om regelforklaringen ved reserveteksten, gruppen avgjør.
- ECH1: en reservetekst som ikke ble lagret, lages ikke senere.
- TH5 og TH7: første henting og hele veien fra hentingen til siden er ikke testet.
- PR #252 flettes av gruppen. Hovedmappa hentes inn dagen etter flettingen, før kl. 23:45 (regel 26 og svaret om kveldsjobben).

## 2026-12-19 kl. 00:13 — Marian Osen

### Oppgave
Fortsettelse av natta: CI på PR #252 feilet i pytest-jobben.

### Plan
- Les feilene i CI og rett dem på grenen, uten å flette.

### Resultat
- CI fant 20 tester i filer som ikke var kjørt lokalt. 17 låste ordlyden i versjon 7 og dag-3, avtrykkene eller kallet til `bygg_dagsvisning` (`a2e650ef`). 2 låste antallet storyer på skjermsiden (`44db6eaa`).
- 1 viste at rettingen av ECH3 ga 404 i stedet for 503 med kommandoen. Den er tatt ut, og ECH3 står som «ingen endring», med en test i `test_notater.py` (`b4841a96`).
- Avtrykkene bak bildene er regnet ut på nytt (`5eaa5925`). Spec-en og dagsfila er oppdatert (`6647e904`, `b28a6812`).
- Filene er kjørt lokalt, og alle besto: 635 tester i filene CI flagget, og 155 i `test_docker.py`.

### Åpne punkter
- Som over. PR #252 står åpen til gruppen fletter.

## 2026-12-19 kl. 00:38 — Marian Osen

### Oppgave
Gruppens svar 19.12 kl. 00:30: to oppgaver for natten etter at CI for PR #252 var ferdig. A: fire punkter i `issues.md` i PR #252. B: et utkast til spec for «Siste børsdag når appen åpnes» på en egen gren uten PR.

### Plan
- Lagre instruksjonen, slå opp påstandene i punkt a), føre punktene og kjøre testene som leser loggene.
- Les koden spec-en bygger på, og skriv utkastet med åpne spørsmål til gruppen.

### Resultat
- CI for PR #252 var grønn i alle fire jobbene.
- Dagsfila 19.12 er laget (`ed8bdf61`), og de fire punktene står i `issues.md` (`ead2e0df`). Testene som leser loggene, besto: 139 og 155.
- Utkastet står på grenen `spec-2-28-siste-boersdag-utkast` (`a5fa29fb`), uten PR, med fem åpne spørsmål.
- Ingen API-kall, ingen kode i utkastet. Ingenting er flettet, og hovedmappa er ikke hentet inn.

### Åpne punkter
- De fem spørsmålene i utkastet til 2.28 venter på gruppen.
- Versjonen 0.35.1 av Ollama i hovedmappa er ikke slått opp.

## 2026-12-19 kl. 18:46 — Marian Osen

### Oppgave
Gruppens svar 19.12 kl. 16:45 og 16:50 (2): gruppens prøve av PR #252 viste at dagteksten ble stoppet, fordi modellen kopierte merkelappene fra reglene inn i teksten. Rett dagsprompten og aksjeprompten i PR #252, test først, uten at kontrollen blir løsere. Kl. 16:50: enkle kommandoer. Kl. 18:32: kjør testene, push og følg CI.

### Plan
- Slå opp funnet i `src/ki_dagen.py` og `src/ki_prompt.py`.
- Skriv testene først, med grunnlag laget i testen, og se dem feile.
- La reglene ta ut linjene for setninger som ikke står under opplysningene, og legg til regelen om kolon.
- Regn ut avtrykkene på nytt, kjør de berørte testfilene i én pytest, før funnet i spec-en og dagsfila, og push.

### Resultat
- Funnet stemte for begge promptene.
- 28 nye tester (`16201049`). 23 feilet før rettingen, og 5 sa at kontrollen for aksjene alt stoppet en merkelapp.
- Rettingen (`31725c14`): `reglene(grunnlag)` og `regler(grunnlag)` nevner bare merkelappene og feltene for setningene som står der, og reglene sier «Ta bare med setningen etter kolon, aldri merkelappen.». `kontroller_dagen` gir en egen grunn for en merkelapp.
- Versjonene er fortsatt 8 og dag-4. Avtrykkene bak bildene er regnet ut på nytt uten nye bilder (`2a2d6a05`).
- Spec-en (`d8d52608`) og dagsfila (`ef3390bc`) er oppdatert.
- Én pytest med 34 filer: 3 123 besto. Ingen API-kall og ingen modell. Ingenting er flettet, og hovedmappa er ikke hentet inn.

### Åpne punkter
- Gruppen tar en ny prøve av PR #252.
- Reglene for dagen viser fortsatt to former med ‹ › når feltene mangler (ført i `issues.md`).

## 2026-12-20 kl. 20:48 — Marian Osen

### Oppgave
Gruppens svar 20.12 kl. 18:55, med tillegget d), og svaret kl. 19:06: prøve 2 av PR #252 viste at modellen fortsatt kopierte merkelappene «Setningen om …:» inn i dagteksten. Svar på om KI-tekstene for én dato kan lages på nytt på en kopi. Rett prompten (a), sett dag-5 (c) og gi hjelpen en setning om reserveteksten (d), test først. b) er droppet. Push før kl. 21:30, før prøve 3, og ta gjennomgangen med fire roller og CI etterpå.

### Plan
- Steg 1: slå opp `lag_ki_tekster`, `ki_logg`, `reservetekst` og valgene i `fetch_prices.py`, og svar i chatten.
- Skriv testene først og se dem feile.
- Sett setningene inn i lista over formene i `REGLER_DAGEN`, uten merkelapp og kolonregel. Sett dag-5 og regn ut avtrykkene.
- Legg `RESERVE_I_HJELPEN` som eget avsnitt i de to hjelpevinduene, bare i den ekte versjonen, og i `docs/hjelp.md`.
- Kjør de berørte testfilene, commit, push, og ta gjennomgangen og CI etterpå.

### Resultat
- Steg 1: det går ikke med koden som den er. `ki_logg` og `reservetekst` godtar ikke en ny rad for en dag som har en, og hentingen skriver bare for dagens børsdag. En kommando som tørrkjører en dato på en kopi med `mode=ro`, mangler. Ført i spec-en.
- Testene feilet først: 9 feil.
- `45fb6175` (a og c), `5547d50d` (d) og `29c6684b` (spec). Pushet kl. 20:42, `0c8572b3..29c6684b`, med de tre lokale commitene fra 19.12.
- Åtte eldre tester som låste ordlyden, avtrykkene eller avsnittene i hjelpevinduene, er rettet med en Rettet-linje. Bildene er ikke tatt på nytt.
- Gjennomgangen med fire roller: 9 lave funn og ingen middels eller høye. BL1, en setning i `docs/hjelp.md` på feil plass, er rettet. De 8 andre står til etter prøve 3. Tabellen står i spec-en.
- CI på `29c6684b` (run 50671223009) er grønn på alle fire jobbene.
- Gruppens svar kl. 21:00: prøve 3 på `29c6684b` besto, med aksjetekstene og dagteksten uten merkelapp og setningen om reserveteksten i begge hjelpevinduene. Ført i spec-en, og et nytt lavt UX-funn står i `issues.md`.
- Ingen API-kall og ingen modell. Ingenting er flettet, og hovedmappa er ikke hentet inn.

### Åpne punkter
- Gruppen fletter #253 og #254 og kjører `merge origin/main` i worktreen. Etterpå løses konfliktene i PR #252.
- Dagteksten fra modellen vises som én tekst og deles ikke (ført i `issues.md`).
- Åtte lave funn fra gjennomgangen 20.12 (BL2, BL3, ECH1, ECH2, TH1–TH4), etter prøve 3. Tabellen står i spec-en for 4.4.
- En kommando som tørrkjører KI-tekstene for én dato på en kopi av basen, uten å skrive, hvis gruppen vil ha den.
- UX: «seg ut.» etter siste navn i «I Min liste skilte … seg ut.» (ført i `issues.md`).
