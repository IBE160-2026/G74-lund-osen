# Story 2.28 del 3: vinduet og nattkjøringen

## 2026-12-27 kl. 20:09 — Marian Osen

### Oppgave
Gruppens melding 27.12 kl. 19:20 (vindu A): ny worktree for del 3 av 2.28 fra origin/main, les spesifikasjonene for del 1 og 2, svaret 21.12 kl. 22:07, `start.ps1`, `kveldshenting.ps1` og `docs/installasjon.md`, og skriv spec-2-28c med spørsmål til gruppen. Ingen tester og ingen kode før gruppen har svart.

### Plan
- `git fetch`, worktree `G74-lund-osen-2-28-del3` med grenen `story-2-28-del-3` fra `origin/main` (`ae41e851`), og upstream tatt bort.
- Dagsfila 27.12: linjene som ikke var committet i worktreen 2-28-del2, er lagt til ordrett med `>>`, og meldingen kl. 19:20 er lagret under dem.
- Lest spesifikasjonene, skriptene og testene, og slått opp `WakeToRun` med `Get-Command`.
- Spesifikasjonen: [spec-2-28c-vinduet-og-nattkjoeringen.md](../../_bmad-output/implementation-artifacts/spec-2-28c-vinduet-og-nattkjoeringen.md).

### Resultat
- `01fa3475`: dagsfila 27.12. `82f41433`: spec-2-28c med status draft, C1–C12 og sju spørsmål.
- Funnet: to hentinger samtidig kan begge bruke kall, fordi kursfila skrives med `"x"` først etter kallene (`src/fetch_prices.py` 2442). Det er ECH3 fra del 1, og del 3 foreslår en lås i `data/db/henting.laas`.
- `WakeToRun` gjelder hele jobben, ikke én utløser. Derfor foreslås en egen jobb for natta, så kveldsjobbens tider og innstillinger står urørt.
- `uv run pytest --dokumentene`: 6474 bestått og 29 hoppet over (44 minutter). `tests/test_docker.py`: 155 bestått. Dokumenttestene gikk samtidig med `test_docker.py`, fordi den første kjøringen gikk over til bakgrunnen.
- Ingen kode, ingen push. Kveldsjobben, ose.db, hovedmappa, appmappa, G74-lund-osen-jobb, `.env`, `data/` og Oppgaveplanlegger er ikke rørt. Ingen kall til EODHD, og kvotesjekken er ikke gjort, slik meldingen sa.

### Åpne punkter
- Spec-2-28c: sju spørsmål venter på gruppen (hvor nattkjøringen legges inn, hvilken commit den kjører, målingen om natta, koden ved låst henting, vinduet etter dvale, `start.sh`, ordlyden i vinduet). Tester og kode venter på svarene.
