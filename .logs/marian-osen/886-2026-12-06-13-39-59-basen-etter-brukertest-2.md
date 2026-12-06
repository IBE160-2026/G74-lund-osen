# Basen etter brukertest 2: ingen ønsker venter

## 2026-12-06 kl. 13:39 — Marian Osen

### Oppgave
Beskjeden 06.12 kl. 13:37 i `docs/ai-prompts/2026-12-06.md`: les den ekte basen etter at gruppen startet den ekte versjonen på nytt, og finn ut hva de to tallene «14 av 18» og «18 av 18» teller.

### Plan
- Lese basen med `mode=ro`, med sha256 før og etter.
- Lese koden bak tallene og bak slettingen av ønsker. Ingenting rettes.

### Resultat
**Steg 1:** basen er lest kl. 13:38 med `mode=ro`, med samme sha256 før og etter. Ingen ønsker venter: tabellen har bare de tre ønskene fra 10.11, som er tatt i bruk. Lista har de samme 18 aksjene som før testen, og ingen er tatt ut. Notatene er de tre fra 17.11; notatene på KOG og BAKKA fra 04.12 er borte, og ingen tenkte kjøp står. To ting er ikke som før testen: Min liste har 9 stjerner mot 13 i sjekken før testen (stjernene på fire aksjer er borte), og «Vis KI-tekst» står på. Hvorfor de fire ikke sto som «Fjernes ved hentingen»: de fire ønskene om å fjerne, som sto i basen 05.12 kl. 20:10, er slettet, og en slettet rad sier ikke når eller av hva. Det er ikke funnet ut. Slått opp: kveldsjobben 05.12 tok ikke ønskene i bruk (loggen, og `dag == dato` i `src/fetch_prices.py`), og den ville uansett merket dem, ikke slettet dem. Ventende ønsker slettes bare to steder, begge i webappen: `angre()` (ett ønske, eller et bytte) og `bruk_liste()` (alle som venter, når en ferdig liste tas i bruk) i `src/valg.py`. Basen ble sist skrevet 06.12 kl. 13:35:55. **Steg 2:** de to linjene viser det samme tallet, `egne.antall` fra `_egne_regnet()` i `src/app.py`: aksjene i lista, pluss ønskene om å følge, minus ønskene om å fjerne. 14 av 18 er 18 minus fire som fjernes, og 18 av 18 er lista uten ønsker. De to sidene kan altså ikke vise ulike tall for samme tilstand; oversikten ble tegnet mens de fire ønskene sto, og Min liste etter at de var borte. Det gruppen så, er derfor ikke forklart av koden alene. Lista med 18 kort viser derimot alltid aksjene i lista, også dem som skal fjernes, så «14 av 18» over 18 kort er mulig, og det er forslaget til storyen med «6 av 18»: si «følger 18 nå, 14 etter neste henting» når tallene er ulike. Ingenting er rettet, og basen er ikke rørt.

### Åpne punkter
- Ikke funnet ut hva som slettet de fire ønskene om å fjerne mellom 05.12 kl. 20:10 og 06.12 kl. 13:35.
- Tallet «N av 18» over 18 kort rettes i storyen om aksjene som venter, med forslaget «følger 18 nå, 14 etter neste henting».
- Min liste har fire færre stjerner enn før testen, og «Vis KI-tekst» står på.

## 2026-12-06 kl. 18:00 — Marian Osen

### Oppgave
Beskjeden 06.12 kl. 18:00 i `docs/ai-prompts/2026-12-06.md`: gruppens svar kl. 18:00 på rapporten.

### Plan
- Føre forklaringen, og lukke punktene som er besvart.

### Resultat
Gruppen angret de fire ønskene om å fjerne i Min liste 06.12 kl. 13:35, med knappene fra 8.33. Det forklarer at de var borte, og de to tallene. Stjernene settes tilbake av gruppen, og «Vis KI-tekst» står på med vilje. Ingen kode er endret, og basen er ikke rørt.

### Åpne punkter
- Storyen om aksjene som venter og hoppet er ikke limt inn. Tallet «følger 18 nå, 14 etter neste henting» tas med der.

