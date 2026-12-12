# 8.42 gjennomgått og rettet i natt

## 2026-12-12 kl. 04:32 — Marian Osen

### Oppgave
Vinduets arbeid fra 11.12 kl. 19:18 til 12.12 kl. 04:30. Det var føringer og spesifikasjonen for 8.44 etter gruppens beskjeder, og regel 26 flettet før kl. 22:10. I natt ble 8.42 gjennomgått med fire roller og rettet (instruksjonene kl. 23:50 og 00:45).

### Plan
- Hver beskjed ble lagret ordrett, ført i dagsfila og utført. Påstandene i beskjedene ble slått opp først (regel 3).
- Dokumentene ble testet med låsen og pushet når testene var grønne.
- 8.42: main ble flettet inn, fire roller leste PR-en, og vinduet sjekket hvert funn. Middels funn gikk til gruppen og lave ble bygget, og gruppens svar på T1–T5 ble bygget av den samme byggeagenten.

### Resultat
- Føringene på main (`fe798983`, 1060 passed):
  - testarket for brukertest 3 i `docs/brukertest.md`;
  - brukslogga for 11.12;
  - «Planen fram til innleveringen» i `docs/innlevering.md`;
  - morgensjekken som videre arbeid i `prd-endringslogg.md`.
- Spesifikasjonen for 8.44 på grenen `story-8-44-funnene-i-den-ekte-versjonen`:
  - AK26–AK29 (demosjekken), AK31 (hjelpen om ZIP-kopien), AK32 (lenken til siste børsdag i demoen), AK33–AK34 («i ettertid» og «Signalnett») og AK35 (stjernen);
  - spørsmål 18 og 20–25. Alle er besvart unntatt 24 og 25, som er lave og bygges som foreslått;
  - AK30 falt bort, fordi gruppen så demoen i en gammel ZIP-kopi fra 03.12.
- Regel 26 er flettet i `96199ec4` (#216). 312 passed på testene som leser `CLAUDE.md`. Hele kjøringen ble stoppet to ganger av lite minne.
- 8.42 (#215):
  - Gjennomgangen er i `2c427c94`, med fem middels, 20 lave og ti avviste funn.
  - Gruppen svarte på T1–T5 kl. 00:45.
  - Byggeagenten bygde alle unntatt T3, med en test som feilet først for hvert funn.
  - CI er grønn på `9d0d665f`. PR-en er ikke flettet.
- Kveldsloggen for 11.12: «Teksten om dagen: besto kontrollen.»

### Åpne punkter
- 8.42 flettes når gruppen har lest tekstene og avvikene i «Til gruppen før flettingen» og sagt «flett».
- 8.43 bygges etter 8.42, og 8.44 etter 8.43.
- Lørdag:
  - sjekklistene for README-prøven og brukertest 3. Arket følger kriteriet ordrett, med «uoppfordret» og et felt som viser at ingen hint ble gitt;
  - endringen kl. 19:50 i planen i `innlevering.md`: README-prøven kan tas mandag formiddag.
- Briefen: tillegget nederst og et datert unntak i regel 17, i en egen PR på dagtid.
- Bildene tas i én runde søndag, etter at 8.44 er flettet og før README-prøven.
- «Median» står fortsatt i `kilder-og-rettigheter.md`, `prd.md` og `designutdrag-2026-11-08.md` (T5 i 8.42).
