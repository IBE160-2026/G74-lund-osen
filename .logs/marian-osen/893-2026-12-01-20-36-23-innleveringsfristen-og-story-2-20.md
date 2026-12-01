# Innleveringsfristen og story 2.20

## 2026-12-01 kl. 20:36 — Marian Osen

### Oppgave
Instruksjonen 01.12 kl. 20:13 i `docs/ai-prompts/2026-12-01.md`, med gruppens svar kl. 20:10: innleveringsfristen skrives i `docs/innlevering.md`. Ingen andre filer endres.

### Plan
- Føre instruksjonen i dagsfila, skrive fristen som daterte linjer, og kjøre dokumenttestene før pushen.

### Resultat
- **Fristen** (`946855c1`): prosjektinnleveringen er tirsdag 15. desember 2026. Kilden er faglærer, muntlig. Klokkeslettet er ikke bekreftet, og gruppen spør faglærer. Hvor refleksjonsrapporten leveres, er ikke kjent ennå. Det står som daterte linjer tre steder i `docs/innlevering.md`: under «Status», under «C. Dato for prosjektinnlevering» og i raden «Datoene». Teksten som sto, er ikke endret, og datoen for demonstrasjonen står som før.
- **Testene:** `uv run pytest --dokumentene` på `946855c1` kl. 20:14–20:35 ga 3373 bestått og 7 hoppet over. Den kjører bare dokumenttestene, ikke hele settet.
- Ingen API-kall, og kvoten er ikke sjekket på nytt etter kl. 17:40.

### Åpne punkter
- Klokkeslettet for prosjektinnleveringen 15.12 er ikke bekreftet; gruppen spør faglærer.
- Hvor refleksjonsrapporten leveres, er ikke kjent.
- Åpent punkt 13 i `prd.md` og de andre dokumentene som sier at datoen er ukjent, er ikke endret, fordi instruksjonen sa at ingen andre filer endres.

## 2026-12-01 kl. 21:01 — Marian Osen

### Oppgave
Instruksjonen 01.12 kl. 20:33 i `docs/ai-prompts/2026-12-01.md`, med gruppens svar kl. 20:33 om story 2.20: føres som åpent punkt i `issues.md` og som en datert linje ved storyen i `epics.md`. Ingen kode endres, og storyen startes ikke.

### Plan
- Vente til dokumenttestene for fristen var ferdige, så filene ikke ble endret mens de ble lest.
- Slå opp storyen, FR-416 og sprintstatusen før linja skrives.

### Resultat
- **Slått opp:** 2.20 står i backlog i sprintstatusen, og FR-416 står som «senere» i `prd.md`.
- **Linja ved story 2.20 i `epics.md`** (`fad4702c`): storyen avgjøres etter brukertest 2. Velger gruppen å bygge den, må den være flettet senest tirsdag 08.12. Ellers droppes den i v1, og FR-416 blir stående som «senere». Rådet anbefalte å vente med den til etter innleveringen.
- **Testene:** `uv run pytest --dokumentene` på `fad4702c` kl. 20:37–21:01 ga 3373 bestått og 7 hoppet over; den kjører bare dokumenttestene, ikke hele settet.

### Åpne punkter
- Story 2.20 avgjøres etter brukertest 2 (03.12), med 08.12 som siste dag for fletting hvis den bygges.

## 2026-12-01 kl. 21:12 — Marian Osen

### Oppgave
En tekst ble limt inn uten sluttmarkør og uten å si hva som skulle gjøres, og svaret på spørsmålet om den var «nei ta bort siste».

### Plan
- Ikke utføre teksten (regel 1), og se bort fra den etter svaret.

### Resultat
- Ingenting ble skrevet fra den innlimte teksten, verken i sporede filer, i `_privat/` eller i scratchpad, så det var ingenting å ta bort. Teksten er ikke gjengitt i dagsfila.

### Åpne punkter
Ingen.

## 2026-12-01 kl. 21:40 — Marian Osen

### Oppgave
Instruksjonen 01.12 kl. 21:14 i `docs/ai-prompts/2026-12-01.md`, med gruppens svar kl. 21:13: åpent punkt 13 i `prd.md` rettes, så PRD-en sier det samme som `docs/innlevering.md`. Ingen kode og ingen API-kall.

### Plan
- Slå opp raden, formen i endringsloggen og alt som viser til punkt 13, også testene.
- Skrive raden om der den står, med én linje i endringsloggen, og kjøre dokumenttestene før kl. 22:15.

### Resultat
- **Rad 13 i §8** (`dc716607`): den andre kolonnen sier at prosjektinnleveringen er tirsdag 15. desember 2026 (faglærer, muntlig), og at klokkeslettet og datoen for demonstrasjonen ikke er oppgitt ennå. Den siste kolonnen er «Avventer faglærer: klokkeslettet og demonstrasjonen». Eieren står som før. Ingen datert linje i `prd.md`.
- **Endringsloggen** har én linje med den gamle teksten ordrett og hvor fristen står i `docs/innlevering.md`.
- **Slått opp:** ingen tabell eller sporing ellers viser til teksten i raden. §7 og punkt 21 i `prd.md` viser bare til nummeret og står som før. Ingen test låste den gamle teksten.
- **Testene:** `uv run pytest --dokumentene` på `dc716607` kl. 21:15–21:40 ga 3373 bestått og 7 hoppet over. Den kjører bare dokumenttestene, ikke hele settet.
- Lukket i `issues.md`: åpent punkt 13 sa at datoen var ukjent.

### Åpne punkter
- `docs/innlevering.md` sier flere steder at punkt 13 har status «avventer Bård Inge». Det er eldre tekst som står som historikk, og den er ikke endret.
