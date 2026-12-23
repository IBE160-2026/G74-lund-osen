# Story 2.28, del 2: kallene og tekstene

## 2026-12-23 kl. 21:40 — Marian Osen

### Oppgave
Lage en egen spesifikasjon for del 2 av 2.28 (AK5, AK6, AK12 og AK14) og legge fram de åpne spørsmålene. Ingen kode og ingen tester før gruppen har svart.

### Plan
- Worktreen `G74-lund-osen-2-28-del2` med grenen `story-2-28-del-2` fra `origin/story-2-28-siste-boersdag` (`df0290c0`), fordi PR #258 var åpen.
- Lese [spesifikasjonen for 2.28](../../_bmad-output/implementation-artifacts/spec-2-28-siste-boersdag-naar-appen-aapnes.md), koden, testene og hjelpen.
- Skrive [spesifikasjonen for del 2](../../_bmad-output/implementation-artifacts/spec-2-28b-kallene-og-tekstene.md).

### Resultat
- `23ec05e6`: spesifikasjonen, status draft, med B1–B9, eksempler og fire spørsmål. Dagene i eksemplene er slått opp med `neste_boersdag` i koden.
- Funn i koden: ønskene tas før kvoten sjekkes, så banneret trenger ikke kvoten. Stripa kjenner verken kvoten eller del 1. Docker deler bare `data/db` med webserveren.
- Filnavnet har `2-28b`, fordi `tests/test_kvalitetssikring.py` ikke tillater to spesifikasjoner med samme merkelapp.
- Ingen tester er kjørt. Kvotesjekken i regel 15 er ikke gjort, fordi instruksjonen sa at `.env` ikke skulle røres.

- Etter gruppens svar kl. 21:42 (2a, 3a, 4a) og 22:48 (1b), kl. 22:53: `b4f396c2` fører 1b i begge spesifikasjonene, med Rettet-linje under AK14. `992a0a6a` og `203cf9dc` er testene, skrevet før koden.
- Kjørt på de berørte filene, uten kode: 15 av 157 feiler i de fem gamle filene (av `test_kveldshenting.py` bare den nye testen), og 26 av 33 i `tests/test_kallene_og_tekstene_2_28b.py`. De 7 som består der, er vern som skal bestå både før og etter koden. Hele settet er ikke kjørt.

### Åpne punkter
- Koden for del 2 er ikke skrevet, så testene feiler på grenen.
