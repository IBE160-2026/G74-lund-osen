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

- Etter gruppens ja kl. 22:57, kl. 23:18: koden er skrevet. `d28c7014` (banneret, datoen og konstanten), `af539a66` (kvotefila `src/kvotefil.py`, hentingen og målingen), `92892769` (Innstillinger, stripa og `docs/hjelp.md`) og `360fd7ab` (klokka, og to tester med Rettet-linje fordi kvoten nå leses en gang til etter kallene). Siste kjøring av sju berørte testfiler: 803 passed, 16 skipped in 427.40s (0:07:07). Av `test_kveldshenting.py` er bare den nye testen kjørt.
- Etter gruppens svar kl. 23:52, kl. 23:56: hjelpen ved «Oppdatert» sier «tidligst kl. 22 en børsdag, eller før når forrige børsdag mangler» (`51fbc1f1`, testen først). Første utkast hadde fire setninger og brøt grensene på tre setninger og 60 ord, så teksten ble kortet ned. PRD-en med endringsloggen er `08af1060`, `EXPERIENCE.md` `23a88698`, og `epics.md` og `sprint-status.yaml` `d66f0eff`. 252 tester bestått i de fire filene som låser hjelpen, og 63 i dem som låser dokumentene.

### Åpne punkter
- Hele settet og `--dokumentene` er ikke kjørt etter koden for del 2. Mange testfiler leser stripa, Innstillinger, hentingen og `docs/hjelp.md`.
- Gjennomgangen av del 2 er ikke tatt, og grenen er ikke oppdatert mot main (`c8f47ec`).

## 2026-12-26 kl. 21:01 — Marian Osen

### Oppgave
Gjennomgangen av del 2 med fire roller (meldingen 24.12 kl. 22:59), og rettingene etter gruppens svar 24.12 kl. 23:20 (meldingen 26.12 kl. 08:32).

### Plan
- Én agent som bare leste diffene mot `df0290c0` på `12dc4417`, spesifikasjonen og koden. Funnene ble ført i spesifikasjonen, og de tre på middels slått opp av økta.
- Testene først for BL1, TH1 og TH2, så koden. Deretter BL2, BL3, AK1, AK3 og BL5, testene for TH3, TH5 og TH7, og ni punkter i `issues.md`.
- Bare testfilene som ble endret, er kjørt. Ingen rebase og ingen push.

### Resultat
- Gjennomgangen ga 0 høy, 3 middels og 18 lave funn. Den står i spesifikasjonen, `ae215574`, og dagsfila 24.12 i `3b142309`.
- BL1: testen `a0691253` feilet før rettingen `1356a611` i `docs/hjelp.md`.
- TH1 (`5d9730cc`) og TH2 (`dc7a9f4f`): de nye testene feilet begge da koden ble endret på prøve med en plugin i scratchpad, uten at filene i worktreen ble endret. Med koden som den er, består de.
- BL2 `e112b79a`, BL3 `2ee399cd`, AK1 `0ba81666`, AK3 `af810d10` og BL5 `e1a00b1d`, hver med test der det går an. BL3 måtte kortes ned til «og kallene rekker» for å holde grensen på 60 ord i «?»-vinduet.
- TH5 `dd362446`, TH3 `2c0ff13c` og TH7 `7b712565`. Utskriften sier «kl. 22:00» i «Den kan gjøres etter kl. 22:00.», og testen krever det koden sier.
- Kjørt: `test_kallene_og_tekstene_2_28b.py`, `test_statusene_9_27.py`, `test_smaa_rettinger_8_54.py`, `test_de_smaa_tekstene_8_38.py` og `test_neste_henting.py`, alle grønne til slutt. I tillegg er `test_readme.py` kjørt én gang (3 passed). Hele settet er ikke kjørt.
- AK2 er godtatt og skal nevnes i PR-teksten.

### Åpne punkter
- De ni lave punktene BL4, BL6, ECH1–ECH4, TH4, TH6 og TH8 er ført i `issues.md`.
- Avtrykkene i `tests/test_docker.py` regnes på nytt etter rebase på main når 4.5 er flettet (svaret 26.12 kl. 08:32).
- Hele settet og `--dokumentene` er ikke kjørt etter del 2.

## 2026-12-27 kl. 10:29 — Marian Osen

### Oppgave
Fullføre steg 2–6 fra gruppens melding 26.12 kl. 21:10: rebase på main etter 4.5, nye avtrykk, dokumentene for del 2, dagsfila fra 4.5-vinduet, hele settet og PR mot main (meldingene 26.12 kl. 21:16–23:37 og 27.12 kl. 10:31).

### Plan
- Overskriften «Hva står bak «Oppdatert …»?» i `docs/hjelp.md`, slik at `test_docker.py` bare finner kl. 22 under «Når kan jeg hente?» (svaret kl. 21:40).
- Steg 4: kvalitetssikringen, skjermene, `sprint-status.yaml` og `epics.md` som 4.5 i `e9edcb84`.
- Steg 2: linjene fra 4.5-vinduet ordrett med >>.
- Steg 5: 4.5-skriptet for hele settet med bare WT, UT og kommentaren byttet (svaret kl. 23:37), i bakgrunnen.
- Steg 6: `git fetch`, push uten force og PR, uten fletting.

### Resultat
- `bbf40069` overskriften. De 44 filene som leser hjelpen: 3 072 passed og 7 skipped. Den første kjøringen ble ødelagt da REPL-skriptet ble stoppet etter ti minutter, og 55 tester som starter egne prosesser feilet. Kjøringen på nytt i bakgrunnen var grønn.
- Steg 4: `5332282b` og `4d159bd1`. `vurderingsmatrise.md` er ikke endret, fordi antallet storyer er det samme. 58 tester i seks dokumentfiler består.
- Steg 2: `0e668835`, 95 linjer.
- Ønsket om målingen av omsetning alle dager børsen er stengt: `2b18f73e` (middels, beslutning).
- Hele settet på `f4f7744d`: g1 2 727 passed og 24 skipped, g2 3 203 passed og 1 skipped, g3 1 620 passed og 8 skipped, g4 2 011 passed, og `--dokumentene` 6 487 passed og 16 skipped, alle med exit 0.
- `git fetch` 27.12: origin/main står fortsatt på `2df332d6`.
- Punktet om avtrykkene i `issues.md` er lukket, fordi de ble regnet på nytt i `44b25bc6`.

### Åpne punkter
- De ni lave punktene fra gjennomgangen, TH7 og ønsket om målingen står i `issues.md`.
- PR-en flettes av gruppen, ikke av økta.
