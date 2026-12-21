# Morgensjekken og de godkjente tilleggene i briefen

## 2026-12-21 kl. 21:33 — Marian Osen

### Oppgave
Morgensjekken meldte hver morgen «MERK: briefen er endret» og MERK om fristen for de fem tilleggene etter `arbeidskrav-product-brief-v8` som gruppen har godkjent. De skal telles i én linje, og bare endringer som ikke er godkjent, skal gi MERK. Regelen om at briefen ikke endres etter 27.09 står. Arbeidet bygger på gruppens svar 21.12 kl. 18:52, 20:15, 20:20, 20:22, 20:28, 20:30, 20:36, 21:30 og 21:35, og startet etter at PR #256 var flettet.

### Plan
- Worktreen `C:\Users\maria\G74-lund-osen-morgensjekk-brief`, med grenen `morgensjekken-godkjente-tillegg` fra main `8c1dc159`. Den første grenen fra `bad11e9d` var tom og ble laget på nytt etter flettingen, slik at dagsfila 21.12 fantes fra start.
- Testene først i `tests/test_morgensjekken_briefen.py`, så del 7 i `.github/scripts/morgensjekk.py`, og så setningen i regel 17.
- Gjennomgang med fire roller. Funnene legges fram før noe rettes.

### Resultat
- **Dagsfila:** `c51ae0b9` har Utført-linjene for 8.54 (10:25, 16:12, 17:52 og CI på #256) og meldingene kl. 20:15–20:22, som lå i scratchpad.
- **Testene først:** `0e637ef5`. Alle 10 feilet før koden.
- **Koden:** `a2ddad6b`.
  - `GODKJENTE_TILLEGG` har `ed6a7e42`, `a73aadb7`, `42295757`, `567de1ad` og `8021ad6d`, hver med dato og svar.
  - Del 7 teller dem i én linje, med entall eller flertall og «alle etter fristen» eller «N av dem etter fristen».
  - Datoen regnes i norsk tid og sammenlignes med `>`, så en endring 27.09 er innenfor fristen.
  - Kjørt mot repoet gir del 7 «5 godkjente tillegg etter arbeidskrav-product-brief-v8, alle etter fristen 27.09» og ingen MERK.
- **Regel 17:** `2f12cad6`. Bare setningen om hva morgensjekken melder er byttet.
- **Gjennomgangen:** én agent som bare leste. Den fant ni lave funn og ingen middels eller høye. Rettet i `45368f77` etter svarene kl. 21:30 og 21:35:
  - BL1, TH1 og TH2 er rettet.
  - AK1 og ECH2 står, med en kommentar og en test for hvert.
  - For ECH1 er det lagt til en kommentar, og TH3 faller dermed bort.
  - TH5 er ført i issues.md.
- **Testene:** filene for morgensjekken og filene som leser `CLAUDE.md` ga 345 passed og 0 failed. 9.23 er uendret.
- Ikke pushet ennå. Gruppen får beskjed før push.

### Åpne punkter
- TH5: `_del_7` i `test_morgensjekken_9_22.py` mangler `GODKJENTE_TILLEGG` (issues.md, lav).
- `docs/kvalitetssikring.md:1072` sier at skriptene for morgensjekken ikke har tester (issues.md, lav).
- En endring som er tilbakeført av commits som ikke er godkjent, gir «uendret» uten MERK (issues.md, lav).
