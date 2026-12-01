# Testdagen 03.12 og svarene på spørsmål 9–11 i 10.16

## 2026-12-01 kl. 18:07 — Marian Osen

### Oppgave
Instruksjonen 01.12 kl. 17:39 i `docs/ai-prompts/2026-12-01.md`, med gruppens svar kl. 17:39: dagen for brukertest 2 skrives i `docs/brukertest.md` med tre nye rader før testen, og spørsmål 9–11 i 10.16 får en datert linje. Bare dokumenter, ingen kode.

### Plan
- Føre instruksjonen i dagsfila, og så én commit for brukertesten og én for svarene i 10.16.
- Slå opp det instruksjonen sier om kveldsjobben, før det skrives (regel 3).
- Dokumenttestene før pushen.

### Resultat
- **Kvoten kl. 17:40:** 0 av 20 brukt 01.12 i GMT, bonuskvoten 296. Ingen andre API-kall, og ingen modell er kalt.
- **Brukertest 2 tas torsdag 03.12** (`7684d697`): en datert linje under «Brukertest 2» med grunnen, og tre nye rader i «Før testen (brukertest 2)»: kveldsjobben 01.12 og 02.12 endte med 0 eller 4, en ny kopi av databasen er tatt før den ekte versjonen startes på nytt, og den ekte versjonen er startet på nytt etter 01.12 uten «Eksempeltall» øverst. Raden om KI-teksten for aksjen i oppgave B står som før. Raden som sto fra før om den ekte versjonen uten «Eksempeltall», står også.
- **Slått opp:** arbeidskopien til kveldsjobben sto kl. 17:40 på en commit fra 26.11, og den ekte basen, lest med `mode=ro`, har ikke tabellen `eksdato`. 2.14 ble flettet 30.11 kl. 16:06, så kjøringen 01.12 er den første med migreringen. Kodene 0 og 4 står forklart i hjelpen.
- **10.16** (`1f9e1bc7`): daterte linjer ved spørsmål 9, 10 og 11, alle står som foreslått, punktet i kontrollen er krysset av, og en linje under storyen i `epics.md` sier det samme.
- **Testene:** `uv run pytest --dokumentene` på `1f9e1bc7` kl. 17:41–18:07 ga 3373 bestått og 7 hoppet over; den kjører bare dokumenttestene, ikke hele settet.
- Lukket i `issues.md`: testdagen for brukertest 2, og spørsmål 9–11 i 10.16.
- Ikke gjort: den ekte versjonen er ikke startet, og kveldsjobben og databasekopiene er ikke rørt.

### Åpne punkter
- Før brukertest 2 torsdag 03.12: se at kveldsjobben 01.12 og 02.12 endte med 0 eller 4, ta en ny kopi av databasen, og start den ekte versjonen på nytt.
- Radene for 10.16 i `docs/kvalitetssikring.md` teller fortsatt funnene bak spørsmål 9–11 som utsatt. Gruppen har svart at de står, og tallene er ikke endret.
