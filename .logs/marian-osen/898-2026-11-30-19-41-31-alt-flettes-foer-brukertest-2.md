# Alt flettes før brukertest 2: 2.25, 2.14 og 2.23 flettet, fem storyer stoppet på åpne funn

## 2026-11-30 kl. 19:41 — Marian Osen

### Oppgave
Instruksjonen 30.11 kl. 14:10 i `docs/ai-prompts/2026-11-30.md`, med gruppens svar 26.11 kl. 22:22: brukertest 2 er utsatt, og storyene fra kodegjennomgangen av v1 og 2.14 flettes før testen. Blokken ble påbegynt 26.11 kl. 22:23–22:35, bare lokalt (`docs/ai-prompts/2026-11-26.md`). To beskjeder 30.11 kl. 15:42 og 15:43 ba om en oppføring i refleksjonsloggen for 25.–30.11.

### Plan
- Dokumentene først, så storyene én om gangen fra main: spesifikasjonen som første commit, testen feiler før rettingen, bildene og avtrykkene, en leser med fire roller som bare leser, CI, fletting låst til head-en, og føringen på main.
- En story med et funn på middels eller høy grad åpent stoppes uten fletting, og funnet føres som spørsmål til gruppen med et forslag (regel 25 og steg 5).
- Aldri to pytest samtidig. 10.13, 2.23, 2.24, 10.14 og 10.15 ble bygget av hver sin agent i egen worktree, og gjennomgått av en annen.
- Spesifikasjonene står under `_bmad-output/implementation-artifacts/`: `spec-2-25-…`, `spec-2-14-eksdatoer.md` og `spec-2-23-…` på main, og `spec-10-12-…`, `spec-10-13-…`, `spec-2-24-…`, `spec-10-14-…` og `spec-10-15-…` på hver sin gren.

### Resultat
- Kvoten kl. 14:10: 0 av 20 brukt 30.11 i GMT, og bonuskvoten 296. Ingen andre API-kall, og ingen modell er kalt. `data/`, `.env` og `_privat/` er ikke rørt, den ekte versjonen ble ikke startet, og kveldsjobben og databasekopiene er ikke rørt. Basen ble lest én gang 26.11 med `mode=ro`, med samme sha256 før og etter, for å måle ordene i KI-tekstene (regel 22).
- **Dokumentene (steg 1):** de daterte linjene fra svaret 26.11 står i `kodegjennomgang-v1.md`, ved de sju storyene i `epics.md`, i `docs/brukertest.md` (`2099121d`, rettet i `e7dfe353`) og i spesifikasjonen for 2.14.
- **2.25 flettet:** PR #181, `c1337a6c` kl. 14:46, låst til `9bda3ad5`. 12 nye tester, 13 mutanter. Mutantene viste at G8 og deler av G14 alt var låst av eldre tester. Føringen: `77bb220c`.
- **2.14 flettet:** PR #180, `7aae61e3` kl. 16:06, låst til `2594659a`, etter at main var flettet inn i grenen. Linja i regel 22 og under AD-3 står i føringen (`9dc5930c`). Migreringen `0016_eksdato.sql` når den ekte basen tidligst ved neste start av den ekte versjonen, eller med kveldsjobben 01.12. Story 2.26, lista over det som er lagret, står i backlog (`0b686d4f`).
- **2.23 flettet:** PR #184, `77e2d3c7` kl. 17:27, låst til `64aa9708`. `--les-inn` leser lista fra basen for dagen fila ble hentet. 7 av 15 tester feilet før rettingen. Gjennomgangen: 9 lave funn. Føringen: `90c9d3d9`.
- **Stoppet uten fletting, med PR-ene åpne og funnene i spesifikasjonene:**
  - 10.12 (PR #182): første gjennomgang 31 funn, alt på høy og middels rettet. Andre gjennomgang, av rettingene: 2 høye og 6 på middels, åpne.
  - 10.13 (PR #183): 1 på middels, en aksje som tas ut og inn igjen. Kan ikke rettes uten en migrering.
  - 2.24 (PR #185): 4 på middels, om regelen «under halvparten», en serie som blir stående, og FR-406 og AD-5.
  - 10.14 (PR #186): 3 på middels, om «Hva som sendes», at ingen ekte modell er prøvd, og en test som mangler.
  - 10.15 (PR #187): 3 på middels, om grensen på tre, avslag fra Gemini, og to tester som mangler.
- **Refleksjonsloggen 25.–30.11** (`6e15e6f2` og `3d25c033`), med gruppens egne ord fra kl. 14:10 og 15:41 ordrett.
- **Pytest:** `--dokumentene` på main ble stoppet av lite minne tre ganger 30.11 og startet igjen. Føringen av 2.23 ble pushet etter de tre dokumenttestfilene som dekker den, og den fulle kjøringen ble tatt etterpå.
- Merge-commiten `2594659a` på grenen for 2.14 mangler Co-authored-by (regel 20). Squash-commiten `7aae61e3` har tittelen fra den gamle PR-tittelen, «(flettes ikke før brukertest 2)».
- Lukket i `issues.md`: PR #180 og linja i regel 22 og under AD-3, og punktet om storyene etter brukertest 2.

### Åpne punkter
- Den ekte versjonen må startes på nytt før brukertest 2, så den får 9.27, 9.28, 2.21, 2.22, 2.23 og migreringen fra 2.14.
- 10.12: gruppen velger retning (spørsmål 4): en story 10.16 med lukkede former, eller fletting som den står med funnene på høy grad åpne.
- 10.13: gruppen svarer på spørsmål 5 (flett som den står, eller en migrering for periodene først).
- 2.24: gruppen svarer på spørsmål 1, 3 og 5.
- 10.14: gruppen fører merket i «Hva som sendes», og avgjør om en prøvekjøring med en modell trengs før fletting.
- 10.15: gruppen svarer på spørsmål 1 (grensen på tre) og 4 (avslag fra Gemini).
- Grenene for 10.12, 10.13 og 10.14 endrer alle avtrykkene i `tests/test_docker.py`, så de må flettes én om gangen, med main flettet inn og avtrykkene regnet på nytt imellom.
- 2.14: spørsmål 5 (Docker) og spørsmål 7 (FR-414 står som «senere» i PRD-en, låst av en test etter svaret 12.11).
- 2.23: spørsmål 1–5, alle lave. 2.25: spørsmål 1, lav.
- Testdagen for brukertest 2 er ikke satt.
