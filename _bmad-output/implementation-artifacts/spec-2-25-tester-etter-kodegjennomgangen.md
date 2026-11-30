---
title: 'Story 2.25: tester for kallene underveis, byttet med full liste og tidsfristen mot Ollama'
type: 'code'
created: '2026-11-26'
status: 'done'
route: 'dispatch'
baseline_commit: '2099121d'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
---

Skrevet 26.11 etter instruksjonen kl. 22:23 i `docs/ai-prompts/2026-11-26.md`,
steg 2, og gruppens svar 24.11 kl. 21:47 og 26.11 kl. 22:22: storyene fra
kodegjennomgangen av v1 flettes før brukertest 2. Rådet anbefalte det.
Worktreen er `G74-lund-osen-2-25`, på grenen
`2-25-tester-etter-kodegjennomgangen`, fra main (`2099121d`).

## Storyen

Som **gruppe** vil vi at tre regler koden alt følger, er låst av tester, så
en senere endring ikke fjerner dem uten at noe feiler.

**Oppfyller:** G8, G10 og G14 i kodegjennomgangen av v1 · **Begrenses av:**
NFR-01, NFR-04, FR-412, AD-8, regel 3, 22 og 23; ingen kode utenom testene,
og ingen migrering

**Avhenger av:** 2.3b, 2.12 og 10.2. **Én økt:** ja.

## Det som er slått opp

- **G8 (B-VG1).** `nytt_forsoek` i `src/fetch_prices.py` leser kvoten etter
  hvert kall og stopper med «Dagens … kall er brukt. Forsøket stopper …» når
  `brukt_naa >= grense`. Leseren i kodegjennomgangen skrev at ingen test har
  den teksten, og antok at regelen kunne fjernes uten at noe feilet.
  `tests/test_fetch_prices.py` har likevel
  `test_dagens_kall_brukt_opp_underveis_stopper`, som ser etter «Dagens 20
  kall er brukt» og ett kall. Om den fanger mutanten, prøves under
  «Mutantene». Den har bare tilfellet der grensen nås etter første kall.
- **G10 (A-VG1).** `ta_i_bruk` i `src/valg.py` leser ønskene med
  `ORDER BY handling = 'folg', id`, så ønskene om å fjerne tas før ønskene
  om å følge. `Valglager.folg` med `bytt_ut` lager ønsket om å følge først,
  så det har lavest id. `tests/test_valg.py` tar ikke et bytte i bruk med 18
  i lista: `test_hentingen_tar_aldri_inn_mer_enn_18` har bare ønsker om å
  følge.
- **G14 (D-VG2).** `OllamaModell._kall` i `src/ki_lokal.py` har
  `tidsfrist: float = 10`, som gjelder sjekken (`sjekk`, `/api/tags`) og de
  tre oppslagene etter hver tekst (`/api/version`, `/api/tags` og
  `/api/ps`). `tests/test_ki_lokal.py` låser bare fristen for selve teksten
  (`TIDSFRIST`), og `test_sjekken_spoer_bare_listen` sammenligner bare
  metoden og adressen.

## Det som gjøres

Én ny testfil, `tests/test_laaste_regler_2_25.py`, med tre klasser. Ingen
fil under `src/` eller `start/` endres.

1. **`TestKalleneUnderveis` (G8).** Tre aksjer mangler, og kvoten sier at
   det er kall til alle. Grensen nås etter det andre kallet, og forsøket
   stopper før det tredje. Det som ble hentet før stoppen, er lagret, og en
   kvote over grensen stopper også.
2. **`TestBytteMedFullListe` (G10).** De 15 og tre egne gir 18 i lista. Et
   bytte tas i bruk, med en av de 15 og med en egen aksje ut, og ingen ønsker
   avvises. Et ønske om å følge uten et bytte avvises fortsatt.
3. **`TestTidsfristenMotOllama` (G14).** Sjekken og de tre oppslagene har 10
   s, også når teksten har en annen frist. En Ollama som gir teksten og så
   henger, gir teksten uten de tre feltene, og en sjekk som henger, gir
   grunnen. Hentefunksjonen gir fristen videre til `requests`.

## Mutantene

Hver mutant er en midlertidig endring i koden. Testfila og de eldre testene
ved siden av ble kjørt 30.11 med mutanten inne, og kilden ble satt tilbake
etter hver. `git status` viste bare den nye testfila etterpå, og ingen
fjerning er committet. Uten mutant består de 12 nye testene.

| Mutant | Endringen, midlertidig | Nye tester som feilet | Eldre tester som feilet |
|---|---|---|---|
| M1 | Fjern `if brukt_naa >= grense:` med `skriv` og `break` i `nytt_forsoek` | de tre i `TestKalleneUnderveis` | `test_dagens_kall_brukt_opp_underveis_stopper` |
| M2 | `brukt_naa >= grense` → `brukt_naa == grense` | `test_over_grensen_stopper_ogsaa` | ingen |
| M12 | `brukt_naa >= grense` → `brukt_naa >= grense - 1` | `test_stopper_foer_neste_kall_naar_dagens_kall_er_brukt` | ingen |
| M8 | `break` → `sys.exit(1)` i den samme grenen | `test_det_som_ble_hentet_foer_stoppen_er_lagret` og `test_stopper_foer_neste_kall_naar_dagens_kall_er_brukt` | ingen |
| M3 | Fjern `handling = 'folg',` fra `ORDER BY` i `ta_i_bruk` | `test_et_bytte_tas_i_bruk_med_18_i_lista`, begge | ingen, av 417 i `test_valg.py`, `test_foelg_en_aksje_8_22.py`, `test_notater.py` og `test_vis_meg_rundt_8_26.py` |
| M9 | `if i_lista >= TAK:` → `if False:` | `test_foelg_uten_bytte_avvises_fortsatt_med_full_liste` | `test_hentingen_tar_aldri_inn_mer_enn_18` |
| M4 | `tidsfrist: float = 10` → `3600` i `_kall` | `test_sjekken_har_10_s`, `test_oppslagene_etter_teksten_har_10_s`, `test_fristen_for_teksten_endrer_ikke_oppslagene` og `test_sjekk_som_henger_gir_en_grunn` | ingen |
| M5 | `_les` gir `self._tidsfrist` til oppslagene | `test_oppslagene_etter_teksten_har_10_s` og `test_fristen_for_teksten_endrer_ikke_oppslagene` | ingen |
| M13 | `self._tidsfrist` → `TIDSFRIST` i kallet for teksten | `test_fristen_for_teksten_endrer_ikke_oppslagene` | ingen |
| M6 | Fjern `except requests.RequestException` i `_les` | `test_oppslag_som_henger_gir_teksten_uten_feltene` | to i `TestKallet`, der `/api/ps` er borte |
| M11 | `except requests.RequestException` → `requests.ConnectionError` i `_les` | `test_oppslag_som_henger_gir_teksten_uten_feltene` | ingen |
| M10 | Fjern `except requests.RequestException` i `sjekk` | `test_sjekk_som_henger_gir_en_grunn` | `test_ollama_svarer_ikke` og `test_tidsavbrudd` |
| M7 | Fjern `timeout=tidsfrist` i `http` | `test_fristen_gaar_til_requests` | `TestHttp.test_gir_status_og_json` |

**Det mutantene viste om funnene.** G8 stemte ikke helt: stoppen var alt låst
av `test_dagens_kall_brukt_opp_underveis_stopper` (M1). De nye testene låser
det den ikke hadde: en kvote over grensen (M2), et kall rett under grensen
(M12), og at det som er hentet, lagres (M8). G14 stemte for fristen på 10 s
(M4, M5 og M13 ble bare felt av de nye), men at fristen går videre til
`requests` (M7), og at en sjekk som henger, gir en grunn (M10), var låst fra
før. G10 stemte: ingen eldre test felte M3.

## Gjennomgangen 30.11

Én leser, bare med lesing, i fire roller: Blind Hunter, Edge Case Hunter,
Acceptance Auditor og Verification Gap. Den kjørte ikke pytest. 12 funn: 2
på middels og 10 lave. Begge på middels er rettet, 7 lave er rettet, og 3
lave står med grunn.

| Id | Grad | Funnet | Gjort |
|---|---|---|---|
| BH1 | middels | Testfila sa at hver test er prøvd med en mutant, men tre tester hadde ingen egen | Rettet: M8, M9 og M10 er lagt til og kjørt, og teksten i testfila viser hit |
| AA1 | middels | «Det som er slått opp» sa at bare fristen for teksten var låst, men `TestHttp` låser alt at fristen går til `requests` | Rettet: det står under «Det mutantene viste», og i testens docstring |
| BH2 | lav | «13 tester» var 12 nye og én eldre | Rettet: tallet er lest av utskriften |
| BH3, VG6 | lav | Ingen test så at fristen for teksten ble brukt i kallet | Rettet: testen ser etter 600 i kallet, og M13 feller den |
| BH4 | lav | Testen for `requests` sendte og ventet 10 | Rettet: den bruker 7 |
| ECH1, VG8 | lav | Ingen test hadde et kall rett under grensen | Rettet: 19 av 20 etter første kall, og M12 feller testen |
| ECH2 | lav | Testen så bare at KOG sto i linja, ikke at de to andre var ute | Rettet: «1 aksjer: KOG» |
| AA2 | lav | M4 feller fire tester, ikke fem | Rettet i tabellen |
| AA3 | lav | M3 var bare kjørt mot den nye fila | Rettet: kjørt mot de fire testfilene som bruker `bytt_ut` |
| ECH3 | lav | En kvote over grensen med samme bonuskvote er et konstruert tilfelle | Står: det sier docstringen nå, og testen skiller `>=` fra `==` |
| ECH4 | lav | Et bytte er ikke udelelig i `ta_i_bruk`: avvises «følg», tas «fjern» likevel | Står: utenfor G10. Spørsmål 1 |
| VG7 | lav | `, id` kan fjernes fra `ORDER BY` uten at en test feiler | Står: SQLite gir trolig samme rekkefølge, så mutanten er vanskelig å felle |

Uten funn: ingen kode utenom testene, ingen nettkall, bare testbaser, faste
øyeblikk, og ingen delt tilstand mellom testene.

## Spørsmål til gruppen

1. **Et bytte der «følg» avvises (ECH4, lav).** Avviser hentingen ønsket om
   å følge i et bytte, tas ønsket om å fjerne likevel, og lista får én
   aksje mindre. *Forslag:* la det stå til etter brukertest 2, og ta det
   som en liten story hvis det skjer i bruk.

## Grenser

- Ingen kode utenom testene, ingen migrering, og ingen bilder eller avtrykk:
  ingen fil bak bildene endres.
- Testene bruker bare testbaser under `tmp_path` (regel 22) og gjør ingen
  nettkall (AD-8). Ingen test kaller Ollama.
- `data/`, `.env` og `_privat/` røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Hver mutant er prøvd, og utfallet står i tabellen
- [x] `ruff check` og `ruff format --check` er grønne
- [x] Testfila er grønn på grenen (12 nye tester), og hele settet i CI. `--dokumentene` gikk på main etter føringen
- [x] Gjennomgangen med fire roller er tatt, og regel 25 er fulgt
- [x] CI er grønn (run 46429969502, på `9bda3ad5`), og PR-en er flettet låst til head-en

## Flettet 30.11

PR #181 er squash-flettet i `c1337a6c` 30.11 kl. 14:46, låst til head-en `9bda3ad5`, etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`. CI var grønn i alle fire jobbene (run 46429969502), med 6261 bestått og 101 hoppet over i jobben `pytest`. Ingen funn på middels eller høy grad sto åpne: de 2 på middels er rettet. Ingen kode utenom testene, og ingen migrering. Spørsmål 1 (ECH4, lav) står til gruppen har svart.
