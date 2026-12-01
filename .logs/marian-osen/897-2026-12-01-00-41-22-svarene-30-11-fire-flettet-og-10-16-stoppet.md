# Svarene 30.11: 10.13, 2.24, 10.15 og 10.14 flettet, 10.12 erstattet, og 10.16 bygget og stoppet

## 2026-12-01 kl. 00:41 — Marian Osen

### Oppgave
Instruksjonen 30.11 kl. 20:45 i `docs/ai-prompts/2026-11-30.md`, med gruppens svar kl. 20:34–20:40 på spørsmålene i de fem stoppede storyene: 10.13, 2.24, 10.15 og 10.14 flettes før brukertest 2, 10.12 lukkes og erstattes av en ny story 10.16, som bygges fra main etterpå.

### Plan
- Hver story får datert linje ved spørsmålene, main flettes inn i grenen og avtrykkene regnes på nytt, og så flettes den låst til head-en når CI er grønn. Føringen på main etter hver fletting.
- 10.16 bygges i egen worktree av en agent, med spesifikasjonen som første commit, og gjennomgås av en annen agent som bare leser, i fire roller.
- Pausene om kvelden holdes: ingen fletting kl. 22:10–23:58 og ingen pytest kl. 22:15–23:50. Ventingen prøves før den brukes.
- Spesifikasjonene: `spec-10-13-…`, `spec-2-24-…`, `spec-10-15-…` og `spec-10-14-…` på main under `_bmad-output/implementation-artifacts/`, og `spec-10-16-teksten-bestaar-bare-med-formene.md` på grenen `10-16-teksten-bestaar-bare-med-formene`.

### Resultat
- **10.13 flettet:** PR #183, `7e1e2c5a` 30.11 kl. 20:55, låst til `7082fcef`. Føringen: `8e7cf187`.
- **2.24 flettet:** PR #185, `67d4e798` kl. 21:14, låst til `acdba96e`, med tillegget fra svaret (under 51 børsdager, og linja når et kort svar erstatter en lengre serie). Tillegget ble gjennomgått av en ny leser: 4 lave funn. Føringen: `34385c65`.
- **10.15 flettet:** PR #187, `37a725af` kl. 21:28, låst til `2b4511cc`. Grensen på tre står, de tre testene som manglet, er skrevet, og setningen på siden er den gruppen ga. Føringen: `5e5eae76`.
- **10.14 flettet:** PR #186, `5eb7c701` kl. 21:43, låst til `0a51128b`. Testen for en basefeil er skrevet. Gruppens tekst står under «Hva som sendes» i `docs/kilder-og-rettigheter.md`, med én presisering mot koden: selskapsnavn sendes for aksjene som skilte seg ut, høyst fem, og bransjenavn for bransjene med minst to aksjer med en endring. Merket følger siden (`84d879e8`). Føringen: `d67519f0`.
- **Kveldsjobben bruker 10.14 første gang 01.12**, fordi den kjører commiten main hadde ved midnatt. Det samme gjelder 10.13, 2.24 og 10.15.
- **10.12 er erstattet av 10.16:** PR #182 er lukket uten fletting, og 10.16, 10.17 (avslag fra Gemini) og 10.18 (kontrollen og setningen om merket) står i `epics.md`, sprintstatusen og `docs/skjermene.md` (`55097572`).
- **10.16 er bygget og stoppet uten fletting (PR #188, head `ebb15d6b`).** `src/ki_formene.py` er ny, og punkt 5 i `kontroller` krever at hver setning er en av formene, med verdiene fra grunnlaget. 197 av 230 tester feilet før rettingen, og testfila har 330 tester etter gjennomgangen. Den ekte basen er lest med `mode=ro`, med samme sha256 før og etter: 198 av 198 tekster med promptversjon 6 besto 30.11 kl. 21:46, og 214 av 214 ved prøven 01.12 kl. 00:10, som står i §58 i `malinger.md` på grenen. Alle er fra den lokale modellen. Bildene var like, og ingen avtrykk endret seg. CI på head-en `ebb15d6b` var grønn i alle fire jobbene (run 46537118366), med 6879 bestått og 101 hoppet over i jobben `pytest`.
- **Gjennomgangen av 10.16 med fire roller:** 0 høye, 4 på middels og 10 lave. TH1 (en test som var blitt tom) og AK1 (prøven mot basen sto bare som et tall) er rettet. GT1 og GT2 står åpne som spørsmål 7 og 8, begge om prompten, så storyen er stoppet (regel 25).
- **Hele settet på main:** `uv run pytest --dokumentene` på `d67519f0` 01.12 kl. 00:02–00:26: 3373 bestått og 7 hoppet over.
- **Kvoten:** 0 av 20 brukt kl. 14:10. Kl. 00:30 01.12 (23:30 GMT) sto 20 av 20 brukt 30.11 i GMT, og bonuskvoten 296. Økta har ikke gjort andre API-kall enn kvotesjekken, og ingen modell er kalt. En egen kvotesjekk kl. 20:45 finner jeg ikke igjen i økta.
- **Avvik:** (1) fem dokumenttestfiler (3 s) ble kjørt på main mens agenten for 10.15 kan ha hatt pytest i gang. (2) En kjedet kommando pushet grenen for 2.24 før merge-commiten var laget; den ble committet og pushet rett etter. (3) Ventingen ble stoppet av lite minne én gang og startet igjen.
- Lukket i `issues.md`: G13, de fem punktene om de stoppede storyene, og punktet om avtrykkene.

### Åpne punkter
- Den ekte versjonen må startes på nytt før brukertest 2, så den får alt som er flettet siden 9.27.
- 10.16: gruppen svarer på spørsmål 7 (setningen om merket ordrett i prompten) og 8 (en ny promptversjon som bare tillater formene og gir setningen om retningen). Spørsmål 1–6 står med forslag, og fire lave funn står åpne.
- 2.24: spørsmål 4, hovedindeksen.
- 10.13: ECH1 står til periodene får egen tabell.
- 10.17 og 10.18 står i backlog. 10.18 tas etter at gruppen har lest den første KI-teksten for en egen aksje.
