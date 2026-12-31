# Rydding etter morgensjekken 31.12

## 2026-12-31 kl. 13:35 — Marian Osen

### Oppgave
Gruppens melding 31.12 kl. 13:30: sett flettede storyer som står i review, til done, før tre Utført-linjer for 30.12, rett overskriften i refleksjonsloggen og kryss av punktet om snarveien. Bare dokumenter, én PR.

### Plan
- Slå opp hver story mot PR-en og flettecommiten, én Edit per sted, og dokumenttestene uten filter.

### Resultat
- `d59f3e3a`: 2.28, 2.30, 4.5, 8.54, 8.55, 8.56, 8.59, 8.60 og 8.61 er done. Spesifikasjonene for 2.29, 4.4 og 8.53 følger sprintstatusen, som alt sa done. `epics.md` er rettet for de fire storyene som hadde status der.
- Samme commit: `docs/kvalitetssikring.md` har ni rettede og fem nye rader i tabellen per story, og 14 nye rader i tabellen over gjennomgangene. `test_kvalitetssikring.py` krever det når en spesifikasjon er done. Tallene er talt fra tabellene i spesifikasjonene.
- 3.4 står i review: gruppens svar 15.12 kl. 02:56 holder den der til README-prøven på en ren maskin er tatt.
- `7b3013ee`: Utført-linjene for 30.12. `0da8be36`: overskriften. `70bf2d0f`: snarveien er prøvd fra appmappa på `4d5e54cb`.
- Testfilene som nevner de endrede dokumentene, er kjørt hele, uten `-k`: 2969 bestått og 8 hoppet over. Resten av settet kjøres i CI.
- Kvoten ble ikke sjekket ved start (regel 15), fordi meldingen sa ingen kall mot EODHD og ikke les `.env`.

### Åpne punkter
- Gjennomgangen av 8.56 er ikke funnet.
- Morgensjekken kjenner ikke klokkeslett i overskrifter som begynner med «Kl.».
