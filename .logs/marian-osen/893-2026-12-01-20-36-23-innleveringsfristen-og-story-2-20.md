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
