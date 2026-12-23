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

### Åpne punkter
- Spørsmål 1 i spesifikasjonen (datoen bak ukedagen) venter på svar. 2a, 3a og 4a er besvart 23.12 kl. 21:42 og ført i spesifikasjonen.
