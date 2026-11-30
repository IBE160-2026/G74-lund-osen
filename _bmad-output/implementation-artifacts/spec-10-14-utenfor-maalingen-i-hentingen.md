---
title: 'Story 10.14: hentingen sender «Utenfor målingen» for egne aksjer'
type: 'code'
created: '2026-11-30'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '90c9d3d9'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-3-4b-ki-tekstene-i-demoen.md'
---

Skrevet 30.11 etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`,
steg 5, og gruppens svar 24.11 kl. 21:47 og 26.11 kl. 22:22. Rådet anbefalte
det. Worktreen er `G74-lund-osen-10-14`, på grenen
`10-14-utenfor-maalingen-i-hentingen`, fra main (`90c9d3d9`).

## Storyen

Som **bruker med en egen aksje** vil jeg at KI-teksten sier at grensene i
signalet ikke er målt på aksjen, så teksten sier det samme som merket på
siden.

**Oppfyller:** G12 i kodegjennomgangen av v1 (D-AA1 og D-VG3, svaret 24.11
kl. 21:47), kontrollen i 10.1, FR-412 · **Begrenses av:** FR-603, NFR-04,
NFR-06, AD-7, AD-13, regel 3, 16, 19, 20, 22 og 23; ingen migrering

**Avhenger av:** 10.1, 10.2, 2.12, 2.13. **Én økt:** ja.

## Det som er slått opp

- **Feilen.** `_grunnlagene` i `src/ki_tekst.py` kaller
  `ki_grunnlag(vurdering, utenfor_maalingen=False, dagen=dagen, moenstrene=moenstrene)`
  for hver aksje, så verdien er alltid False. `ki_grunnlag` i
  `src/ki_grunnlag.py` legger `merke` («Utenfor målingen») i grunnlaget bare
  når `utenfor_maalingen` er True, og `lag_prompt` i `src/ki_prompt.py` legger
  `UTENFOR` til prompten bare når grunnlaget har `merke`. Den delen av
  prompten er derfor aldri sendt fra hentingen.
- **`spec-3-4b`.** BH9 i gjennomgangen der, «`utenfor_maalingen=False` står
  fast i testen», ble avvist fordi `lag_ki_tekster` brukte samme verdi. Det
  var før lista kunne ha egne aksjer (2.12).
- **Regelen siden bruker.** `_egne_regnet` i `src/app.py` gir hver egen aksje
  `"utenfor": valg.utenfor_maalingen(omsetningen[0])`, og
  context-processoren `_utenfor_maalingen` gir malene `utenfor` bare fra
  dette. Docstringen der sier «Bare for egne aksjer; de 15 er målt
  (malinger.md §36)». Merket gjelder altså bare egne aksjer, aldri en av de
  15, heller ikke med lav omsetning. En egen aksje er en aksje i lista med et
  ønske om å følge som er tatt i bruk (`valg.egne_i_lista`).
- **Omsetningen bak merket.** `_omsetningen` i `src/app.py` (story 8.11c):
  står aksjen i `ferdige_lister.medianene`, er det medianen regnet av kursene
  i basen, i tre måneder til den siste dagen med kurser
  (`_aksjene_i_lista` i `src/ferdige_lister.py`, med `regn_ut` og `vindu` fra
  `src/omsetningsregning.py`). Det gjelder aksjene i `aksje` som også står i
  `boersliste`. Ellers er det den siste målingen i tabellen `omsetning`
  (`Valglager.omsetning` i `src/valg.py`, fra 2.13).
  `valg.utenfor_maalingen(median_nok)` er sann når medianen mangler eller er
  under `GRENSE_MNOK` (32) millioner.
- **Hentingen.** `fetch_prices.py` tar ønskene i bruk med `valg.ta_i_bruk`
  før lista leses, og kaller `lag_ki_tekster` etter at vurderingene er
  skrevet. `lag_ki_tekster` åpner basen med `aapne_base`, som migrerer, så
  tabellene `oenske`, `boersliste` og `omsetning` finnes der. En egen aksje
  som tas inn og hentes samme kveld, har kurser i basen når KI-teksten lages.
- **Visningen.** `stemmer` i `src/ki_visning.py` sammenligner bare `trend`,
  `bevegelse`, `interesse`, `styrke` og `retning` i grunnlaget med
  vurderingen. `merke` i grunnlaget endrer ikke om teksten vises, verken for
  eldre rader eller dagens.
- **Kontrollen.** `ki_kontroll.py` leser ikke `merke` i grunnlaget. Det
  eneste om merket der er unntaket i `_OM_DAGEN`, så «aksjene (som) grensene
  er målt på» ikke stoppes som noe om dagen. Setningen «Grensene er ikke målt
  på denne aksjen.» består uten merket
  (`test_2_regelens_faste_tall_og_styrken_er_lov` i `tests/test_ki_modell.py`)
  og med (`test_merket_og_en_tekst_som_sier_det`). Kontrollen krever altså
  ikke at teksten sier det når merket er der, og stopper ikke setningen når
  merket mangler.
- **Promptversjonen.** `src/ki_prompt.py` sier øverst at versjonen økes når
  teksten i prompten eller reglene den gir modellen, endres. `UTENFOR` og
  `lag_prompt` er med i avtrykket fra før (`promptavtrykk` i
  `src/demo_ki.py`).
- **Demoen.** `lag_tekstene` i `src/demo_ki.py` lager demotekstene med
  `lag_ki_tekster` på en ny demobase. `lag_demobase` i `src/demo.py` legger
  inn `boersliste` og målinger i `omsetning`, men ingen ønsker som er tatt i
  bruk, og `ta_i_bruk` kalles bare fra `fetch_prices.py`, som nekter en
  demobase. Demoen har derfor ingen egen aksje i lista og ingen KI-rad med
  merket. Ingen rad i `src/demo_ki_tekster.json` har `merke`.
- **Dokumentene.** `docs/hjelp.md` sier under «Dine egne aksjer» når en aksje
  merkes «Utenfor målingen», og under «Signalet forklart» hva KI-teksten
  inneholder, uten merket. README-en nevner ikke merket.
  `docs/kilder-og-rettigheter.md`, «Hva som sendes», sier fortegn, styrke,
  retning og antall.
- **Bildene.** `src/valg.py` og `src/ferdige_lister.py` står i fillistene
  bak bildene i `tests/test_docker.py`, og hele `src/app.py` står bak
  bildene av aksjesiden.

## Det som gjøres

1. **Én felles regel.** `ferdige_lister.egne_utenfor(tilkobling, medianer)`
   gir de egne aksjene i lista som merkes «Utenfor målingen».
   `ferdige_lister.omsetningen` er `_omsetningen` flyttet fra `app.py`, og
   `valg.siste_maaling` er spørringen fra `Valglager.omsetning`, så regelen
   kan brukes uten Flask og uten et valglager. Siden bruker `egne_utenfor`
   for aksjene i lista, og hentingen bruker den samme. Et ønske som venter,
   er ikke i lista og får ingen KI-tekst; siden regner det som før, med
   samme `omsetningen` og `valg.utenfor_maalingen`.
2. **Hentingen.** `_grunnlagene` i `src/ki_tekst.py` spør `egne_utenfor` én
   gang per kjøring og gir `ki_grunnlag` svaret for hver aksje. Bare lesing,
   ingen kall. Uten egne aksjer i lista leses bare `oenske` og `aksje`, og
   medianene regnes ikke.
3. **Kan omsetningen ikke leses** (`sqlite3.Error` eller `ValueError`),
   lages tekstene uten merket, og utskriften sier det i én linje. Siden viser
   heller ikke merket da (`_egne_regnet` gir None). KI-teksten og hentingen
   stopper ikke (NFR-04).
4. **Promptversjonen står som 6.** Verken teksten i prompten, reglene eller
   `lag_prompt` endres, og avtrykket i testene er det samme. `UTENFOR` har
   vært en del av versjon 6 hele tiden; det nye er at hentingen bruker den.
   Radene som alt står i basen, er laget uten merket og lages ikke på nytt
   (FR-604, AD-7).
5. **Demoen** røres ikke: den har ingen egen aksje i lista.
6. **Hjelpen** får én setning under «Signalet forklart» om at teksten for en
   egen aksje med merket sier at grensene ikke er målt på aksjen (regel 19).
7. **Testene** i `tests/test_utenfor_maalingen_10_14.py` kjører hentingen
   selv med en egen aksje i lista og en falsk modell som husker prompten
   (D-VG3).

## Grenser

- Ingen ny kontroll i FR-603: storyen krever den ikke. Se spørsmålene.
- Ingen migrering. Bare testbaser under `tmp_path` (regel 22). `data/`,
  `.env` og `_privat/` røres ikke, og ingen KI-tekst i en ekte base lages på
  nytt.
- Ingen API-kall og ingen kall til en språkmodell. Appen startes ikke på
  port 8000, og hentingen kjøres ikke mot ekte data.
- `CLAUDE.md`, `prd.md`, arkitekturdokumentet, `epics.md`,
  `sprint-status.yaml`, `docs/skjermene.md`, `docs/kvalitetssikring.md` og
  `.logs/` røres ikke.
- Aldri to pytest samtidig. Lokalt kjøres testfilene storyen rører, ikke
  hele settet og ikke `--dokumentene`.

## Kontroll

- [ ] Hentingen sender merket for en egen aksje som er «Utenfor målingen»: grunnlaget i KI-raden har `merke`, og prompten modellen fikk, har `UTENFOR`
- [ ] Hentingen sender ikke merket for en egen aksje innenfor målingen
- [ ] De 15 er som før, også med lav omsetning
- [ ] Siden og hentingen bruker den samme funksjonen: en aksje på hver side av grensen og en som ikke er målt
- [ ] Kan omsetningen ikke leses, lages tekstene likevel, og utskriften sier det
- [ ] Aksjesiden viser teksten for raden med merket
- [ ] Promptversjonen og avtrykket av prompten er som før, og demotekstene er ikke rørt
- [ ] Testen feilet før rettingen
- [ ] Ingen migrering, og hentingen skriver ikke noe nytt i basen utenom `merke` i grunnlaget
- [ ] Bildene er like, og avtrykkene er regnet ut på nytt
- [ ] ruff og testfilene storyen rører, er grønne lokalt
- [ ] Gjennomgangen er tatt
- [ ] CI er grønn i alle jobbene
- [ ] Flettet
