---
title: 'Story 2.25: tester for kallene underveis, byttet med full liste og tidsfristen mot Ollama'
type: 'code'
created: '2026-11-26'
status: 'in-progress'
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

Hver test prøves ved å ta regelen ut av koden, kjøre testfila og se at den
feiler. Fjerningen committes ikke. Utfallet føres her etter kjøringene.

| Mutant | Endringen, midlertidig | Skal felle |
|---|---|---|
| M1 | Fjern `if brukt_naa >= grense:` med `skriv` og `break` i `nytt_forsoek` | `TestKalleneUnderveis` |
| M2 | `brukt_naa >= grense` → `brukt_naa == grense` | `test_over_grensen_stopper_ogsaa` |
| M3 | Fjern `handling = 'folg',` fra `ORDER BY` i `ta_i_bruk` | `test_et_bytte_tas_i_bruk_med_18_i_lista` |
| M4 | `tidsfrist: float = 10` → `3600` i `_kall` | de fem testene som ser etter 10 s |
| M5 | `self._kall("GET", sti)` i `_les` får `self._tidsfrist` | `test_oppslagene_etter_teksten_har_10_s` og `test_fristen_for_teksten_endrer_ikke_oppslagene` |
| M6 | Fjern `except requests.RequestException` i `_les` | `test_oppslag_som_henger_gir_teksten_uten_feltene` |
| M7 | Fjern `timeout=tidsfrist` i `http` | `test_fristen_gaar_til_requests` |

## Grenser

- Ingen kode utenom testene, ingen migrering, og ingen bilder eller avtrykk:
  ingen fil bak bildene endres.
- Testene bruker bare testbaser under `tmp_path` (regel 22) og gjør ingen
  nettkall (AD-8). Ingen test kaller Ollama.
- `data/`, `.env` og `_privat/` røres ikke.

## Kontroll

- [ ] Spesifikasjonen er første commit på grenen
- [ ] Hver mutant er prøvd, og utfallet står i tabellen
- [ ] `ruff check` og `ruff format --check` er grønne
- [ ] Testfila og `--dokumentene` er grønne på grenen
- [ ] Gjennomgangen med fire roller er tatt, og regel 25 er fulgt
- [ ] CI er grønn, og PR-en er flettet låst til head-en
