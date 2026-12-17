# Appen henter ikke når den står åpen over kl. 22

## 2026-12-17 kl. 21:36 — Marian Osen

### Oppgave
Gruppens svar 17.12 kl. 21:28: lage dagsfila 17.12 med beskjeden og Utført-linjen for flettingen av #249, føre ett punkt i issues.md som videre arbeid etter at det er slått opp i koden, og ta begge i én PR.

### Plan
- Slå opp at webserveren ikke starter en henting selv, og hvem som kjører `fetch_prices.py` (regel 3).
- Arbeide i en egen worktree (`G74-lund-osen-dagsfila-17-12`, grenen `dagsfila-17-12`), ikke i hovedmappa.
- Kjøre testene som leser dagsfilene i én pytest.

### Resultat
- Slått opp: `src/app.py` importerer ikke `fetch_prices` og bruker ikke `subprocess`. `fetch_prices.py` kjøres av `start/start.ps1` (426), `start/start.sh` (305) og `start/kveldshenting.ps1` (305 og 312). Ellers bare for hånd: tjenesten `hent` i `compose.yaml` og kommandoen brukeren kjører selv.
- issues.md: `578ac57e`, ett punkt datert 17.12, middels, funksjon.
- Dagsfila 17.12 med beskjeden kl. 21:28 og flettingen av #249 (17.12 kl. 00:41, main `39dc0472`).
- pytest med de sju testfilene som leser dagsfilene: 291 passed.
- Ingen kode er endret, og verken ose.db, kveldsjobben, G74-lund-osen-jobb, kopiene, Downloads eller .env er rørt.

### Åpne punkter
- Punktet om at appen ikke henter når den står åpen over kl. 22, står i `issues.md`.
