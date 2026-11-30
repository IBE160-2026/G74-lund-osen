---
title: 'Story 10.14: hentingen sender «Utenfor målingen» for egne aksjer'
type: 'code'
created: '2026-11-30'
status: 'done'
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

## Resultatet

- **Feilen** sto i `_grunnlagene` i `src/ki_tekst.py`: kallet til
  `ki_grunnlag` hadde `utenfor_maalingen=False` fast. Nå spør
  `_utenfor_maalingen` der `ferdige_lister.egne_utenfor` én gang per kjøring,
  og hver aksje får svaret for seg.
- **Den felles regelen** er `egne_utenfor` i `src/ferdige_lister.py`: de egne
  aksjene i lista (`valg.egne_i_lista`) der `omsetningen` gir en median under
  32 MNOK eller ingen (`valg.utenfor_maalingen`). `omsetningen` er flyttet
  fra `app._omsetningen`, og `valg.siste_maaling` fra `Valglager.omsetning`,
  begge uten endring. `_egne_regnet` i `src/app.py` bruker `egne_utenfor` for
  aksjene i lista. Et ønske som venter, regnes som før.
- **Kan omsetningen ikke leses**, lages tekstene uten merket, og utskriften
  har linja «KI-teksten: omsetningen kunne ikke leses (…), så ingen aksje får
  merket «Utenfor målingen» i tekstene i kveld.»
- **Promptversjonen står som 6.** `src/ki_prompt.py`, `src/ki_grunnlag.py`,
  `src/ki_kontroll.py`, `src/ki_visning.py`, demoen og demotekstene er ikke
  endret, og avtrykket av prompten i testene er det samme.
- **Hjelpen** (`docs/hjelp.md`, «Signalet forklart») har én setning om at
  teksten for en egen aksje med merket sier at grensene ikke er målt på
  aksjen, og at en tekst laget før dette ikke har setningen. `updated` er
  satt fra `date`. README-en nevner ikke merket og er ikke endret.
- **Testene.** `tests/test_utenfor_maalingen_10_14.py` har 21 tester. Målt
  mot koden uten rettingen (`git stash push src/`, på `12adcdb1`) feilet 12
  av 21: de to i `TestHentingenSenderMerket` om en aksje utenfor, de to
  under grensen i `test_paa_hver_side_av_grensen`,
  `test_en_hoey_maaling_i_2_13_gaar_ikke_foran_kursene`,
  `test_en_egen_aksje_som_ikke_er_maalt`,
  `test_hentingen_og_siden_spoer_den_samme_funksjonen`,
  `test_den_felles_funksjonen_gir_bare_egne_aksjer_i_lista`,
  `test_tekstene_lages_uten_merket_og_utskriften_sier_det` (på linja i
  utskriften), `test_bare_lesing`,
  `test_aksjesiden_viser_teksten_for_raden_med_merket` og
  `test_en_eldre_rad_uten_merket_vises_som_foer`. De 9 som besto, er vakter:
  en egen aksje innenfor, de to over grensen, de 15 (tre tester), siden når
  omsetningen ikke kan leses, teksten for en av de 15, og tidspunktene.
  Etter rettingen består alle 21.
- **Kjørt lokalt 30.11**, én kjøring om gangen: den nye fila med
  `tests/test_ki_*.py`, `tests/test_demo_ki.py` og
  `tests/test_rikere_ki_tekster*.py`: 1454 bestått. `tests/test_fetch_prices.py`
  med `test_valg.py`, `test_ferdige_lister.py`, `test_ferdige_lister_8_11b.py`,
  `test_utenfor_maalingen_8_11c.py`, `test_foelg_en_aksje_8_22.py`,
  `test_din_egen_liste_8_22.py`, `test_hjelpetekster.py` og `test_ruff.py`:
  501 bestått og 16 hoppet over. Hele settet og `--dokumentene` er ikke kjørt.
- **Bildene.** `src/app.py`, `src/valg.py`, `src/ferdige_lister.py` og
  `docs/hjelp.md` står i fillistene bak bildene i `tests/test_docker.py`. De
  20 bildene av demoen er tatt på nytt to ganger: kl. 18:43 var 18 like, og
  `notatpanelet-demo.png` og `vis-meg-rundt-demo.png` ulike; kl. 18:44 var
  alle 20 byte for byte de samme. Ingen bilder er byttet. De 8 avtrykkene er
  regnet ut på nytt (20 steder), og de 25 testene for avtrykk og bilder i
  `tests/test_docker.py` består.
- **Ikke prøvd:** ingen ekte modell er kalt, så det er ikke sett om Gemma
  eller en skytjeneste skriver setningen når prompten ber om den. Kvoten er
  ikke lest i denne økta, fordi økta ikke skulle gjøre API-kall.

## Etter svarene 30.11

Etter gruppens svar 30.11 kl. 20:34–20:40 på spørsmålene, og gjennomgangen
under. Gjort 30.11 kl. 21:18–21:23.

- **Testen som manglet (VG1).** `test_en_basefeil_stopper_heller_ikke_tekstene`
  i `tests/test_utenfor_maalingen_10_14.py`: den egne aksjen tas i bruk
  mandag, tas ut av `boersliste`, og tabellen `omsetning` fjernes i
  testbasen. Hentingen tirsdag ender med kode 0, alle 16 KI-radene lages og
  består, ingen har merket, utskriften har linja med «OperationalError», og
  «KI-teksten stoppet» står ikke. Koden håndterte basefeilen fra før, så
  testen besto uten endring i `src/`.
- **Mutanten.** Med `except ValueError` i stedet for
  `except (sqlite3.Error, ValueError)` i `_utenfor_maalingen` feilet den nye
  testen, og bare den: 1 feilet og 3 besto av de fire i
  `TestNaarOmsetningenIkkeKanLeses`. Fila ble satt tilbake fra en kopi, og
  fjerningen er ikke committet.
- **VG3.** Tirsdagens henting i
  `test_en_eldre_rad_uten_merket_vises_som_foer` sjekkes for kode 0.
- **AA3.** Docstringen øverst i `src/ki_grunnlag.py` sier «En egen aksje som
  siden merker «Utenfor målingen»», med en linje om svaret og om hva som sto
  før. Fila står ikke i fillistene i `tests/test_docker.py`, og avtrykket av
  prompten (`_promptteksten` i `tests/test_ki_modell.py` og `promptavtrykk`
  i `src/demo_ki.py`) leser bare `ki_prompt.py`, så ingen avtrykk er endret.
  I `docs/hjelp.md` sier setningen om hva modellen fikk, «et merke når
  aksjen er en egen aksje som er merket «Utenfor målingen»». Der sto
  «utenfor de 15 grensene er målt på».
- **AA5.** Hjelpen sier «så teksten kan si det samme som merket».
- **Rettet:** «Bildene» i «Resultatet» over og kommentaren ved avtrykkene i
  `tests/test_docker.py` sa at `docs/hjelp.md` står i fillistene bak bildene.
  Det gjør den ikke: fila nevnes i `tests/test_docker.py`, men ikke i
  listene avtrykkene regnes av. Kommentaren er rettet.
- **Tallene.** `tests/test_utenfor_maalingen_10_14.py` har 22 tester, og alle
  består. Den med `tests/test_ki_tekst.py`, `tests/test_ki_grunnlag.py` og
  `tests/test_hjelpetekster.py`: 208 bestått. `tests/test_docker.py` med
  `-k "avtrykk or bilde or hjelp"`: 32 bestått. ruff er ren.
- **Bildene.** De 20 bildene av demoen er tatt på nytt kl. 21:21–21:22:
  alle 20 er byte for byte de samme. `avtrykk.py` ga 0 endret av 8.
- **Ikke kjørt:** hele settet, `--dokumentene` og CI etter disse commitene.
  Ingen modell er kalt.

## Gjennomgangen 30.11

Én leser, bare med lesing, i fire roller: Blind Hunter, Edge Case Hunter,
Acceptance Auditor og Verification Gap. Den kjørte ikke pytest. 11 funn:
ingen høye, 3 på middels og 8 lave. **Funnene på middels står åpne, og
storyen er stoppet her uten å flettes** (regel 25 og instruksjonen 30.11,
steg 5). PR #186 står åpen.

| Id | Grad | Funnet | Status |
|---|---|---|---|
| AA1 | middels | `docs/kilder-og-rettigheter.md`, «Hva som sendes», lister fortegn, styrke, retning og antall som alt modellen får. Fra 10.14 sendes også merket, også til skytjenestene, og det sier i praksis at aksjen er en egen aksje med lav eller ukjent omsetning | Rettet 30.11: gruppen ga teksten, og den står under «Hva som sendes» |
| AA2 | middels | Ingen ekte modell er prøvd med linja om merket i prompten. Kontrollen krever ikke setningen, og den slipper bare «aksjene (som) grensene er målt på». Skriver modellen noe annet om aksjene, stoppes teksten, og en egen aksje som før fikk KI-tekst, kan stå uten | Står etter svaret: story 10.18 i backlog, etter at gruppen har lest den første KI-teksten for en egen aksje |
| VG1 | middels | Grenen for `sqlite3.Error` når omsetningen ikke kan leses, har ingen test: bare `ValueError` prøves | Rettet 30.11: `test_en_basefeil_stopper_heller_ikke_tekstene`, og mutanten uten `sqlite3.Error` felles |
| ECH1 | lav | En egen aksje som fjernes samme kveld, er i kveldens liste, men ikke blant de egne, og får KI-tekst uten merket i et nytt forsøk | Står |
| BH1 | lav | Andre unntak enn de to fanges ikke der, så alle KI-tekstene faller den kvelden. Hentingen stopper ikke | Står |
| BH2 | lav | `medianene()` gir en tom dict ved en basefeil, uten linje i utskriften, som siden | Står |
| AA3 | lav | Docstringen i `ki_grunnlag.py` og en setning i hjelpen sier fortsatt «utenfor de 15» | Rettet 30.11 etter svaret på spørsmål 2: docstringen og setningen i hjelpen sier en egen aksje som er merket |
| AA5 | lav | Hjelpen sier «så teksten sier det samme som merket», som ikke er sikret | Rettet 30.11: «så teksten kan si det samme som merket» |
| VG2 | lav | At omsetningen ikke leses når ingen aksje mangler raden, er ikke låst | Står |
| VG3 | lav | En henting i en test sjekkes ikke for kode 0 | Rettet 30.11 |
| BH3 | lav | Siden leser omsetningen to ganger per egen aksje | Står |

Uten funn: de flyttede funksjonene er ordrett de samme, siden gir samme
merke som før i alle tilfellene leseren gikk gjennom, webserveren importerer
ingen KI-modul gjennom `ferdige_lister` eller `valg` (AD-10), oppslaget
skriver ikke i basen, `merke` er bare den faste teksten uten omsetningstall,
promptversjonen står riktig som 6, og seks av de sju mutantene leseren
prøvde ved lesing, felles av testene.

## Spørsmål til gruppen

1. **Kontrollen krever ikke setningen.** `ki_kontroll.kontroller` leser ikke
   `merke`. En tekst uten setningen består når merket er der, og en tekst
   med setningen består når merket mangler. *Forslag:* en egen story etter
   at en ekte modell er prøvd med merket: stopper kontrollen en tekst uten
   setningen, og modellen ofte utelater den, blir den egne aksjen uten
   KI-tekst (FR-604).
   *Svar 30.11 kl. 20:34–20:40:* story 10.18 i backlog, som tas etter at gruppen har lest den første KI-teksten for en egen aksje. Rådet anbefalte det.
2. **En egen aksje over 32 MNOK får ikke merket.** Siden merker den ikke, så
   hentingen sender ikke merket. Story 10.1 sier «En aksje utenfor de 15
   (FR-412) sendes … med merket», og `UTENFOR` sier «Aksjen er ikke blant
   aksjene grensene er målt på». *Forslag:* la regelen følge siden, som
   storyen sier, og før en datert linje ved 10.1 om det.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: følg siden, med en datert linje ved 10.1. Rådet anbefalte det.
3. **Merket kan skifte etter at raden er skrevet.** Siden regner medianen
   når den vises, og raden i KI-loggen står (AD-7). Krysser medianen 32 MNOK
   senere, eller er raden fra før rettingen, sier merket på siden og teksten
   for den dagen ulikt. *Forslag:* la det stå. Hjelpen sier «slik det var da
   kursene ble hentet».
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: la det stå. Rådet anbefalte det.
4. **Når omsetningen ikke kan leses,** lages tekstene uten merket, med en
   linje i utskriften. Alternativet er å la de egne aksjene stå uten
   KI-tekst den kvelden. *Forslag:* la det stå: siden viser heller ikke
   merket da.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: la det stå. Rådet anbefalte det.
5. **«Hva som sendes» i `docs/kilder-og-rettigheter.md`** nevner ikke merket.
   Det er vårt eget resultat og ingen rå verdi, men det står ikke der.
   *Forslag:* gruppen fører en datert linje, sammen med G13.
   *Svar 30.11 kl. 20:34–20:40:* gruppen ga teksten, og den står under «Hva som sendes» i `docs/kilder-og-rettigheter.md`, datert 30.11. Den gjelder både G13 og 10.14. Rådet anbefalte det.
6. **Demoen** har ingen egen aksje i lista, så den viser aldri en KI-tekst
   med setningen. *Forslag:* la det stå: demoen henter aldri.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: la det stå. Rådet anbefalte det.
7. **Teksten om dagen (10.6)** er ikke endret. `src/dagsgrunnlag.py` og
   `src/ki_dagen.py` har ikke merket (søkt, ikke lest i sin helhet), så
   teksten om dagen kan nevne en egen aksje uten å si at grensene ikke er
   målt på den. *Forslag:* la det stå til gruppen har sett en slik tekst.
   *Svar 30.11 kl. 20:34–20:40:* som foreslått: la det stå. Rådet anbefalte det.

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

- [x] Hentingen sender merket for en egen aksje som er «Utenfor målingen»: grunnlaget i KI-raden har `merke`, og prompten modellen fikk, har `UTENFOR`
- [x] Hentingen sender ikke merket for en egen aksje innenfor målingen
- [x] De 15 er som før, også med lav omsetning
- [x] Siden og hentingen bruker den samme funksjonen: en aksje på hver side av grensen og en som ikke er målt
- [x] Kan omsetningen ikke leses, lages tekstene likevel, og utskriften sier det
- [x] Aksjesiden viser teksten for raden med merket
- [x] Promptversjonen og avtrykket av prompten er som før, og demotekstene er ikke rørt
- [x] Testen feilet før rettingen: 12 av 21 på `12adcdb1`
- [x] Ingen migrering, og hentingen skriver ikke noe nytt i basen utenom `merke` i grunnlaget
- [x] Bildene er like i den andre av to kjøringer (18 like og 2 ulike i den første), og avtrykkene er regnet ut på nytt
- [x] ruff og testfilene storyen rører, er grønne lokalt: 1454 bestått, og 501 bestått og 16 hoppet over, på `f8d0c408`
- [x] Gjennomgangen er tatt. Tre funn på middels står åpne, så storyen er stoppet (regel 25): spørsmål 1 og 5, og en test for basefeilen
- [ ] CI er grønn i alle jobbene
- [ ] Flettet

## Flettet 30.11

PR #186 er squash-flettet i `5eb7c701` 30.11 kl. 21:43, låst til head-en `0a51128b` (main flettet inn i grenen), etter instruksjonen kl. 20:45 i `docs/ai-prompts/2026-11-30.md` og gruppens svar kl. 20:34–20:40. CI var grønn i alle fire jobbene (run 46507052987), med 6549 bestått og 101 hoppet over i jobben `pytest`. Etter svarene: testen for en basefeil er skrevet (VG1), og teksten gruppen ga, står under «Hva som sendes» i `docs/kilder-og-rettigheter.md`, med én presisering mot koden: selskapsnavn sendes for aksjene som skilte seg ut, høyst fem, og bransjenavn for bransjene med minst to aksjer med en endring. At kontrollen ikke krever setningen om merket (AA2), er story 10.18 i backlog, som tas etter at gruppen har lest den første KI-teksten for en egen aksje. Spørsmål 2–7 er tatt som foreslått. Ingen migrering. Kveldsjobben bruker 10.14 første gang 01.12, fordi den kjører commiten main hadde ved midnatt.
