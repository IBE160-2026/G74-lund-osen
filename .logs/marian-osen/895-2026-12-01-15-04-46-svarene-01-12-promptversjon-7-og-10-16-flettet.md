# Svarene 01.12: promptversjon 7, prøvekjøringen og 10.16 flettet

## 2026-12-01 kl. 15:04 — Marian Osen

### Oppgave
Instruksjonen 01.12 kl. 12:46 i `docs/ai-prompts/2026-12-01.md`, limt inn på nytt kl. 12:48 med én ny setning om squash-flettingene, med gruppens svar 01.12 kl. 10:07 på spørsmålene i 10.16 og svarene 30.11 kl. 20:34 på 2.14: en ny promptversjon som bare gir formene, en prøvekjøring med den lokale modellen på en kopi av basen, gjennomgang, og fletting av PR #188.

### Plan
- 2.14 og den lille storyen fra spørsmål 5 føres på main mens promptversjonen bygges på grenen for 10.16 av en agent.
- Prøvekjøringen kjøres av hovedvinduet, med Docker Desktop og bare tjenesten `ollama` startet og stoppet rundt den, og med en lås så pytest aldri går samtidig.
- Gjennomgang med fire roller av en annen agent som bare leser, og en smal gjennomgang av rettingene etterpå.
- Spesifikasjonen: `_bmad-output/implementation-artifacts/spec-10-16-teksten-bestaar-bare-med-formene.md`. Prøven står også i §59 i `malinger.md`.

### Resultat
- **Kvoten kl. 12:46:** 0 av 20 brukt 01.12 i GMT, bonuskvoten 296. Ingen andre API-kall.
- **En avkortet innliming** kl. 12:48 uten sluttmarkør ble ikke utført (regel 1). Den hele versjonen rett etter gjelder.
- **2.14 (steg 1):** daterte linjer ved spørsmål 5 og 7, og én setning i FR-414 om at tabellen og kommandoen finnes, med linje i endringsloggen (`3838380d`). Testen som låser svaret 12.11, er ikke endret.
- **Story 10.19** (de eldre testene av kontrollen ser på grunnen) står i backlog (`d8507774`).
- **10.16 flettet:** PR #188, `7129a09d` 01.12 kl. 14:32, låst til `ca1f33f7`, med main flettet inn. CI var grønn (run 46653628697, 6942 bestått og 101 hoppet over); jobben på macOS ble avbrutt første gang uten at et steg startet, og besto på nytt forsøk. Føringen: `4d5211b8`.
- **Promptversjon 7:** prompten sier at teksten bare kan ha formene, gir hver form ordrett, også setningen om grensene og én setning for hver retning, og linjene som ba om andre setninger, er tatt ut. Reglene bygges av `src/ki_formene.py`, så prompten og kontrollen har én kilde. Testene feilet før rettingen: 28 av 49, og 13 av 62 etter gjennomgangen.
- **Prøvekjøringen:** Prøvekjøringen ble tatt to ganger, fordi prompten ble rettet etter gjennomgangen. Den som gjelder, er fra kl. 13:56:12–13:57:48, på `814a2f88`: promptversjon 7 med bare `gemma4:e4b`, 54 av 54 tekster for 26.11, 27.11 og 30.11 laget, 54 besto, 0 stoppet og 0 der modellen feilet. Ingen av de 54 radene hadde merket, så 5 tekster til ble laget med merket lagt til i grunnlaget (`--med-merke 5`, et tillegg utover de tre dagene): 5 besto, alle med setningen om grensene. Alle fire retningene og alle ni formene for sjekkene forekom; formen for ett skift («1 gang») forekom ikke. 96,1 s i alt. sha256 for den ekte basen var lik før og etter (`5d7cdc1b…f71b`), kopien lå i en midlertidig mappe under Temp og er slettet, ingen nøkkel var satt i prosessen, EODHD ble ikke kalt, kveldsjobben sto som Ready, og ingen pytest gikk. Den første kjøringen, kl. 13:18:17–13:19:56 på `53ee3b24`, ga også 54 av 54 og 5 av 5, og står som historikk.
- **Demotekstene** ble laget på nytt med `gemma4:e4b` to ganger (kl. 13:20 og 13:57, 13 av 13 besto begge), fordi prompten ble endret og svaret 11.11 sier at demotekstene er fra Gemma. Det lå utenfor det steg 3 lister, og står som spørsmål 9.
- **Gjennomgangene:** promptversjon 7 og prøven: 0 høye, 1 på middels (to linjer i prompten som kunne leses som lov til andre setninger) og 16 lave etter id-ene; rapporten sa 15 lave. Funnet på middels og fjorten lave er rettet. Den smale gjennomgangen av rettingene: 0 høye, 0 på middels og 5 lave.
- **Kveldsjobben bruker promptversjon 7 første gang 02.12**, fordi den kjører commiten main hadde ved midnatt.
- **På main etter føringen:** `uv run pytest --dokumentene` på `4d5211b8` kl. 14:39–15:04 ga 3373 bestått og 7 hoppet over. Hele settet gikk i CI på head-en som ble flettet (6942 bestått og 101 hoppet over).
- **Avvik:** (1) Docker Desktop og tjenesten `ollama` ble startet og stoppet to ganger (kl. 13:17–13:21 og 13:55–13:58); appen ble ikke startet. (2) Agenten kjørte én `--collect-only` utenfor pytest-låsen og én lang kjøring i bakgrunnen med låsen holdt. (3) Merge-commiten `11c1edbc` på grenen har linjer med «# Conflicts» etter Co-authored-by. (4) Squash-commiten `7129a09d` har forfatternavnet fra GitHub-kontoen, som instruksjonen sa: flett som før.
- Lukket i `issues.md`: 10.16 stoppet, spørsmål 5 og 7 i 2.14, og forfatternavnet på squash-flettingene.

### Åpne punkter
- Den ekte versjonen må startes på nytt før brukertest 2.
- 10.16: spørsmål 9 (demotekstene med Gemma utenfor steg 3), 10 (prøven lagret ikke radene i kopien; lav, middels hvis gruppen mente at radene skulle skrives) og 11 («1 ganger» i eldre tekster fikk ikke unntak).
- Promptversjon 7 er bare prøvd med den lokale modellen, og «1 gang» er ikke prøvd med en modell. Første kveld med versjon 7 er 02.12.
- Tre lave funn om prompten står til neste promptversjon (R-GT1, R-GT2 og R-TH1), og fire lave fra første gjennomgang.
- 10.19 står i backlog.
