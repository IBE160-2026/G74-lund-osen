# Story 9.29: fem uklare krav og Docker i README-en, stoppet med ett spørsmål

## 2026-12-02 kl. 00:50 — Marian Osen

### Oppgave
Instruksjonen 01.12 kl. 22:14 i `docs/ai-prompts/2026-12-02.md`, med gruppens svar samme klokkeslett: vise resultatet av kveldsjobben 01.12, rette fem krav der dokumentene var uklare (story 9.29), legge kommandoene for demoen i Docker i README-en, gjennomgå med fire roller og flette.

### Plan
- Instruksjonen sa start ikke før kl. 07:00. Ventingen ble stoppet av lite minne kl. 23:58 og startet igjen. Etter en beskjed kl. 00:01 og svaret «fortsett» kl. 00:12 startet arbeidet kl. 00:12; det er vinduets lesning av ett ord.
- Spesifikasjonen først, på egen gren i egen worktree, og en leser som bare leser, til gjennomgangen.
- Spesifikasjonen: `_bmad-output/implementation-artifacts/spec-9-29-uklare-krav-og-docker-i-readme.md`.

### Resultat
- **Steg 1.** Kveldsjobben 01.12: alle fire kjøringene (kl. 22:15, 22:45, 23:15 og 23:45) endte med kode 0, både hentingen og målingen. Jobben brukte `d67519f0` (føringen av 10.14, 30.11 kl. 21:43), siste commit på origin/main før midnatt 01.12; den har 2.14, men ikke 10.16, så promptversjon 7 brukes første gang 02.12. Migreringen 0016 nådde den ekte basen: tabellen `eksdato` finnes, og `0016_eksdato.sql` står som anvendt 01.12 kl. 22:16 norsk tid. Basen er lest med `mode=ro`, med samme sha256 før og etter.
- **Story 9.29 på grenen** (seks commits, spesifikasjonen først i `7a4eba4d`): FR-414 har testfila i sporingen, FR-108 sier at filteret ble tatt bort etter gruppens ønske 11.11, FR-408 sier at KI-tekst for små hull er senere, og FR-204 og FR-702 har opphavet med `[ADOPTED <dato>]` og commiten. Hver har en Endret-linje i endringsloggen. README-en har underpunktet «Med Docker» under «Prøv appen».
- **Allerede riktig, og latt stå:** kravet og raden i §2 for FR-414, og raden i §2 og statusen i sporingen for FR-108.
- **Gjennomgangen:** 2 høye, 4 på middels og 8 lave. De høye var et storynummer i `prd.md` og en README-blokk som brøt fem tester; begge er rettet. Den smale gjennomgangen av rettingene: 0 høye, 1 på middels og 6 lave står.
- **Stoppet.** Story 9.29 er bygget på grenen `story-9-29-uklare-krav-og-docker-i-readme` (PR #189, utkast, head `9e739b18`) og **stoppet uten fletting** (regel 25): spørsmål 1 står åpent på middels grad. Bestillingen ber om kommandoene i README-en, men gruppens svar 08.11 kl. 11:24 flyttet Docker til installasjonen, og `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` krever at «docker compose» ikke står i README-en. Testen er ikke endret.
- **Testene:** `uv run pytest --dokumentene` på `1f909be8` kl. 00:24–00:48: 1 feilet, 3378 bestått og 7 hoppet over. Den ene er testen over. Den kjører bare dokumenttestene, ikke hele settet. Etter den siste commiten er bare seks testfiler kjørt (53 bestått).
- **Avvik:** (1) en ny testfil, `tests/test_uklare_krav_9_29.py`, selv om steg 5 sier ingen kodeendring; 6 av 6 feilet før rettingen, og ingen kode i `src/` og ingen test som fantes, er endret. (2) Ingen kvotesjekk, fordi steg 5 sier ingen API-kall. (3) Den første kjøringen av dokumenttestene på grenen ble stoppet etter gjennomgangen, fordi den gikk på en commit som skulle rettes.
- Ført i `issues.md`: README-prøven tas 05.–07.12.

### Åpne punkter
- 9.29 (PR #189): spørsmål 1 (middels) om «Med Docker» i README-en, med tre veier, og spørsmål 2 om de fem kravene skal flettes for seg. Ingenting flettes 03.12 før brukertest 2 er tatt.
- Jobben `pytest` i CI på PR #189 er ventet rød på den ene testen til gruppen har svart.
- Kveldsjobben 02.12 er den første med promptversjon 7, og skal ende med 0 eller 4 før testen.

## 2026-12-02 kl. 02:09 — Marian Osen

### Oppgave
Instruksjonen 02.12 kl. 01:21 i `docs/ai-prompts/2026-12-02.md`, med gruppens svar kl. 01:19 på spørsmålene i 9.29: vei a for «Med Docker», testfila beholdes, gjennomgang av testendringen, og fletting.

### Plan
- Endre den ene testen, vise at den fortsatt feiler, føre svarene, la den samme leseren gå gjennom testendringen, og flette låst til head-en når CI er grønn.

### Resultat
- **Flettet.** PR #189 er squash-flettet i `f157672e` kl. 01:51, låst til head-en `276ffa14`, med main flettet inn i grenen. CI var grønn i alle fire jobbene (run 46781342927), med 6948 bestått og 101 hoppet over i jobben `pytest`. Føringen: `a27cafd7`.
- **Testen:** «docker compose» er tatt ut av lista i `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` (`22cfc5d9` på grenen). I stedet krever testen at «docker compose» bare står på linja «Med Docker», nøyaktig to ganger, med de to kommandoene for demoen, og ikke under «Kom i gang». Det er mer enn å ta ut én linje; leseren satte det til lav (T-AK1), fordi det strammer inn.
- **Prøvene, uten å committe:** dobbeltklikket flyttet bak Docker feilet på en linje som fantes fra før (`tests/test_docker.py:5129`); en Docker-kommando til under «Status» og en tredje kommando uten kodeformat feilet på de nye linjene; underpunktet flyttet under «Testene» feilet i `tests/test_uklare_krav_9_29.py`. README-en ble satt tilbake.
- **Svarene er ført** ved spørsmål 1 og 2 og ved avviket om testfila i spesifikasjonen, og der svaret 08.11 kl. 11:24 står: to steder i `epics.md` og i spesifikasjonen for 3.5i.
- **Gjennomgangen av testendringen:** 0 høye, 0 på middels og 6 lave; fem er rettet, og T-AK1 står med grunn. Leseren rettet også sin forrige rapport, som hadde oversett testen i spørsmål 1.
- **Testene:** `uv run pytest --dokumentene` på grenen (`276ffa14`) kl. 01:25–01:43 og på main etter føringen (`a27cafd7`) kl. 01:52–02:09: 3379 bestått og 7 hoppet over begge ganger. Den kjører bare dokumenttestene; hele settet gikk i CI.
- **Avvik:** (1) dagsfil-commiten `24389f6b` ble pushet kl. 01:25 før noen test var kjørt på den; sjekken etterpå besto (24 bestått). (2) To kjøringer av dokumenttestene ble stoppet underveis, fordi commiten de gikk på, skulle rettes. (3) Docstringen i `tests/test_docker.py` som sier at README-en ikke har kommandoer, er ikke endret, fordi den ligger utenfor testen bestillingen nevner.
- Lukket i `issues.md`: 9.29 stoppet med spørsmål 1 og 2.

### Åpne punkter
- Før brukertest 2 torsdag 03.12: kveldsjobben 02.12 skal ende med 0 eller 4, en ny kopi av databasen tas, og den ekte versjonen startes på nytt.
- README-prøven tas 05.–07.12 på en PC som aldri har hatt repoet; da prøves også «Med Docker» for første gang.
- En docstring i `tests/test_docker.py` (ved `_blokkene`) sier fortsatt at README-en ikke har kommandoer.
- SM-1 og linja om brukertesten i README-en tas etter testen. Story 2.20 avgjøres etter testen, med 08.12 som siste dag.
