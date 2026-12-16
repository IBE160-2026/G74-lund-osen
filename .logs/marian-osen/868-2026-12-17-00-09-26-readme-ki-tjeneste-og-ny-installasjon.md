# README: KI-tjenesten, kurser om morgenen og en ny installasjon

## 2026-12-17 kl. 00:09 — Marian Osen

### Oppgave
Gruppens svar 16.12 kl. 23:38 og 23:53, som erstattet beskjedene kl. 23:13 og 23:32: dagsfila for 16.12, to punkter sist under «Senere, ikke i v1» og et avsnitt om å bytte til en KI-tjeneste sist under «KI-teksten» i README, tre punkter i issues.md som videre arbeid, og én PR med alt.

### Plan
- Slå opp påstandene i koden før de skrives (regel 3).
- Arbeide i en egen worktree (`G74-lund-osen-dagsfila-16-12`, grenen `dagsfila-16-12`), ikke i hovedmappa.
- Kjøre testene som leser README i én pytest, rette det som låser ordlyden, kjøre de rettede testene på nytt.

### Resultat
- Beskjeden kl. 23:13 ble ikke utført slik den sto: «Det gjelder fra neste henting» stemte ikke for kveldsjobben, som setter `OSE_KI_TJENESTE` til `lokal` eller `av` i miljøet (`start/kveldshenting.ps1` 289–297), og miljøet går foran `.env` (`ki_innstillinger` i `src/ki_tekst.py`). Gruppen ga ny ordlyd kl. 23:38.
- Slått opp: bare `start/kveldshenting.ps1` kjører `--maal-omsetning`. `_radene` i `src/ferdige_lister.py` tar bare målte aksjer og aksjene i lista. «Er du sikker?» sier «på hele børsen» (`src/templates/ferdig_liste.html` 17). `oensket_hentes_tekst` i `src/markedsoversikt.py` sier «i kveld etter kl. 22» på en børsdag, regnet bare av klokka.
- README og tre tester: `a7e47086`. Testene som låste ordlyden: `test_docker.py` (EKSTRA_FERDIG), `test_installasjonen_uten_hjelp_8_47.py` (Mac-setningen sist under «KI-teksten») og `test_readme_runden_9_32.py` (SENERE).
- issues.md: `9e326f36`, tre punkter datert 16.12.
- pytest med de 33 testfilene som leser README: 3 failed, 3098 passed, 20 skipped (17 min). Etter rettingen: de rettede testene og testene for dagsfilene, 47 passed.
- Ingen kode er endret, og verken ose.db, kveldsjobben, G74-lund-osen-jobb eller .env er rørt. Ingen kvotesjekk (gruppens svar kl. 23:38).

### Åpne punkter
- De tre punktene fra svaret kl. 23:53 står i `issues.md`.
