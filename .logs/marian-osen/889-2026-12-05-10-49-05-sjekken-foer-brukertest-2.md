# Sjekken før brukertest 2, og natten før: 9.32 og 9.33 som utkast

## 2026-12-05 kl. 10:49 — Marian Osen

### Oppgave
Instruksjonen 05.12 kl. 10:46 i `docs/ai-prompts/2026-12-05.md`: sjekken før brukertest 2, bare med lesing. Loggen dekker også natten før: README-runden (9.32) og grensen for macOS-jobben i CI (9.33), etter beskjedene 04.12 kl. 18:53–23:40.

### Plan
- Lese loggene til kveldsjobben og den ekte basen med `mode=ro`, med sha256 før og etter.
- Ikke fjerne, skrive eller rette noe; det gjør gruppen.

### Resultat
- **Sjekken:** **Steg 1:** kveldsjobben 04.12 endte med kode 0 i alle fire kjøringene (kl. 22:15, 22:45, 23:15 og 23:45), både hentingen og målingen, og `LastTaskResult` er 0. Den brukte `1c9f4daa` (03.12 kl. 22:02), siste commit på origin/main før midnatt 04.12, og promptversjon 7 (`dag-3` for teksten om dagen), med `gemma4:e4b`. Den commiten har ikke 9.30, 9.31 og 8.32, som ble flettet 04.12. **Steg 2:** basen er lest med `mode=ro`, med samme sha256 før og etter. For hver av kveldene 02.12, 03.12 og 04.12: 18 tekster om aksjene laget, 18 besto og 0 stoppet, og teksten om dagen laget og bestått. I alt 57 tekster, ingen stoppet, så det er ingen setning å skrive. **Steg 3:** lista har 18 av 18 aksjer, så «Dine egne aksjer» har ingen ledig plass. Tre egne aksjer følges, og to av dem har ikke notat; én av de to må fjernes før oppgave D. Et ønske om å fjerne teller med en gang i taket (`src/valg.py`). De tre notatene gruppen skrev 17.11, står, på tre aksjer, og ingen tenkte kjøp er notert. Dager merket «i ettertid» finnes: for de 15 første aksjene til og med 01.10, og for de tre egne til og med 09.11. Siste henting er 04.12 kl. 22:15, med kursene og vurderingene for alle 18 og hovedindeksen for 04.12. «Vis KI-tekst» står på og må settes til «Av» før testen. Aksjen i oppgave B er ikke valgt i `docs/brukertest.md`. Seks aksjer skilte seg ut 04.12, og alle seks har en tekst som besto: ingen har råd om å kjøpe eller selge, og tallene i dem er antallene fra grunnlaget og «50» i «de siste 50 børsdagene», som er en fast del av setningen. Tekstene er vist ordrett i vinduet, ikke her (regel 16). **Steg 4:** ingen API-kall og ingen modell. Den ekte versjonen er ikke startet, og kveldsjobben og databasekopiene er ikke rørt; den nyeste kopien i mappa er fra 30.11. Ingenting er fjernet, skrevet eller rettet.
- **9.32, README-runden** (PR #193, utkast, head `8f7e2788`): bygget av byggeagenten etter spesifikasjonen, gjennomgått to ganger og rettet etter gruppens svar 04.12 kl. 21:58. CI er grønn (6978 bestått og 101 hoppet over). Fire lave funn rettes før flettingen.
- **9.33, grensen for macOS-jobben** (PR #194, utkast, head `db3e9221`): jobben `dobbeltklikk` har 45 minutter, og hvert steg egen grense. Spesifikasjonen lister 28 kjøringer på main fra 28.10 til 04.12 der bare macOS-jobben ble stoppet i køen. Virkningen er ikke bevist. CI er grønn (6974 bestått og 101 hoppet over).
- **CI på main:** de to røde kjøringene 04.12 ble grønne da de ble kjørt på nytt, og pushene 05.12 er grønne.
- **Feil i natt, alle rettet før noe ble flettet:** lista i 9.33 hadde 22 kjøringer og manglet seks; en commit med en rød test ble pushet på grenen for 9.33; og rapporten 04.12 kl. 22:04 nevnte ikke at CI på main var rød.
- **Bruksgrensen** for KI-tjenesten ble nådd to ganger 04.12, og arbeidet sto stille kl. 02:30–18:15 og en kort stund rundt kl. 21:30.

### Åpne punkter
- Før testen, av gruppen: kopien `ose-2026-12-05.db`, den ekte versjonen startet på nytt uten «Eksempeltall», én egen aksje uten notat fjernet, «Vis KI-tekst» satt til «Av», og bare oversikten åpen.
- Etter testen: 9.32 og 9.33 flettes, med main flettet inn i den som flettes sist; SM-1 og linja om brukertesten i README-en; avgjørelsen om 2.20 (siste dag 08.12); notatene og «hvor man kom fra», tidligst søndag 06.12.
- 9.33: første macOS-jobb som står i kø over 15 minutter, viser om den høyere grensen hjelper.
