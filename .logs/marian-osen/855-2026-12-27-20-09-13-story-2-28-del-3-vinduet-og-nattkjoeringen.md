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

## 2026-12-27 kl. 20:48 — Marian Osen

### Oppgave
Meldingen kl. 20:43: ikke bruk Write på filer som finnes. Bevisste feil i mutasjonsprøver lages og settes tilbake med Edit, eller med git checkout -- <fil>. Vis git status og git diff --stat for src/hentelaas.py og start/start.ps1, sett tilbake det som ikke er ment, og kjør testene for de to filene på nytt.

### Plan
- Vise git status, diff --stat og git diff for de to filene, og sjekke BOM i start.ps1 i HEAD, HEAD~1 og arbeidskopien.
- Kjøre testfilene for de to filene, én om gangen.

### Resultat
- Mutasjonsprøvene etter 20576732 og før 78936117 laget feilene med write (hele fila) og satte dem tilbake med write. Fra nå brukes Edit eller git checkout -- <fil>.
- git status viste bare dagsfila. git diff --stat og git diff for src/hentelaas.py og start/start.ps1 var tomme, og ingenting måtte settes tilbake. src/hentelaas.py er uendret siden 20576732. start.ps1 har BOM i HEAD, HEAD~1 og arbeidskopien. 78936117 endrer start.ps1 med 63 linjer inn og 3 ut, altså ikke hele fila.
- Testene: tests/test_vinduet_og_nattkjoeringen_2_28c.py ga 38 passed, og tests/test_ikonet_og_snarveien_3_6.py ga 24 passed. tests/test_dobbeltklikk.py ga 4 failed og 61 passed, og tests/test_installasjonen_uten_hjelp_8_47.py ga 3 failed og 153 passed.
- Feilene kommer fra mine commits. I 20576732 ble linja «if ($kode -ne 0) …» i start.ps1 til «elseif», og installasjonstesten krever linja ordrett. I 78936117 står de nye funksjonene før hentingen ved start, og de inneholder kommandoene for hentingen og dagen_ferdig.py. Testene leter etter første forekomst og etter lista over kommandoer. I tillegg står de to linjene med $naa mellom ki_last.py og hentingen. Testene for 2.28c fanget ingen av dette, og test_dobbeltklikk og installasjonstesten ble ikke kjørt før commitene.

### Åpne punkter
- De 7 testene som feiler i test_dobbeltklikk.py og test_installasjonen_uten_hjelp_8_47.py, rettes i neste steg. Funksjonene flyttes etter webserveren, merkingen med $naa kommer før ki_last.py, linja «if ($kode -ne 0)» blir stående ordrett, og dagen_ferdig.py føres i installasjon.md og i lista over kommandoer i test_dobbeltklikk.py.
