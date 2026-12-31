---
title: "Kvalitetssikring"
status: aktiv
created: 2026-10-03
updated: 2026-12-31T13:32
---

# Kvalitetssikring

*Rettet 2026-11-09 (gruppens svar 08.11 kl. 22:14):* der en avgjørelse i dette dokumentet står som én persons, som «Marians beslutning», «godkjent av Marian» eller «Marian bestemte», var den gruppens, og svaret ble gitt i økta for gruppen. Det en person gjorde selv, som å sende en e-post eller regne for hånd, står som før.

Hva som er testet i OSE Signal, hvordan, og hva som ikke er det. Dokumentet er
story 9.1 i [`epics.md`](../_bmad-output/planning-artifacts/epics.md). Det skulle
vært skrevet da Epic 1 ble ferdig 28.09, så det dekker alt som er flettet til nå.

**Gjelder for commit `3803b4d`, 03.10.2026.** Tall og status er talt mot den
commiten. Hver påstand har en kilde: en commit, en spesifikasjon i
[`_bmad-output/implementation-artifacts/`](../_bmad-output/implementation-artifacts/),
en dagsfil i [`docs/ai-prompts/`](ai-prompts/) eller en memlogg.

Forkortelser i kildene: `S/` er `_bmad-output/implementation-artifacts/`, og
`D/` er `docs/ai-prompts/`.

*Oppdatert 2026-10-17:* tallene i §1 og §2, radene i §3 og §5 og linjene i §6 er talt og slått opp på nytt mot `3699a16`. §11–§13 er nye. Det som står uten en datert linje, gjelder fortsatt `3803b4d`. `tests/test_kvalitetssikring.py` passer på radene i §3 og §5 og testnavnene (§8).

## 1. Kort fortalt

*Status 2026-12-14 (gruppens svar kl. 13:15):* den siste kjøringen av hele settet i CI på main, kjøring 49280067315 (nummer 2795) på `24e17fa9`, ga 8623 bestått og 111 hoppet over, 8734 i alt, i jobben `pytest` på Linux. Selve testene tok 805 sekunder, 13 minutter og 25 sekunder. Tallene under er historikk. README-en sier 8609, som er tallet fra kjøringen 49184110208 på `1c8ed6da` (8498 bestått og 111 hoppet over) under «Kjør testene selv».

- 1074 tester i 22 testfiler. Lokalt på Windows består 1058, og 16 hoppes over.
  I CI på Linux består alle 1074 (kjøring 37072797767 på `74fc69b`, den siste
  på main da dette ble skrevet, med samme tester som `3803b4d`; `D/2026-10-03.md`).
  *Rettet 2026-11-16 (story 9.14):* tallene fra 25.10 under gjelder ikke lenger. Main har 100 testfiler, 56 moduler i `src/` og 14 migrasjoner i `src/migrasjoner/` (`ls`), og den siste kjøringen av hele settet i CI ga 5863 bestått og 99 hoppet over (kjøring 43649592034 på `c45cbb7c`, story 8.31). Antallet er ikke talt med `--collect-only` i 9.14.
  *Oppdatert 2026-10-25, og det er tallene som gjelder nå:* 3656 tester i 49 testfiler, telt med `uv run pytest --collect-only -q` på `d183856`, med 40 moduler i `src/` og sju migrasjoner i `src/migrasjoner/`. I CI på Linux består 3649, og 7 hoppes over (kjøring 40242295656 på `d183856`). Lokalt på Windows besto 3636, og 20 ble hoppet over, i den siste hele kjøringen 25.10 (21:55:10–22:02:40, fil for fil, på `9b28e1e`; `git diff 9b28e1e d183856 -- src tests` er tom). Tabellen fra 25.10 står over den fra 17.10 i §2.
  *Oppdatert 2026-10-17:* 2383 tester i 38 testfiler, telt med `uv run pytest --collect-only -q` på `3699a16`. Lokalt på Windows består 2366, og 17 hoppes over (målt på `59976ee` etter gjennomgangene av PR #60, slik beskrivelsen av PR #60 sier; `git diff 59976ee 3699a16 -- src tests` er tom). I CI på Linux består alle 2383 (kjøring 39066471455 på `3699a16`). Tabellen fra 17.10 står over den fra 03.10 i §2.
  *Lagt til 2026-10-17:* story 9.1 legger til `tests/test_kvalitetssikring.py` med 10 tester, så etter flettingen har main 2393 tester i 39 testfiler. Tabellen i §2 er talt før den kom til.
  *Oppdatert 2026-10-05:* 1148 tester i 23 testfiler, telt med `uv run pytest --collect-only -q` på `3fac7cc`. Lokalt på Windows består 1132, og 16 hoppes over. I CI på Linux består alle 1148 (kjøring 37348017033 på `3fac7cc`). Siden 03.10 har story 2.2 (`1570ae9`, PR #19) og 2.2b (`ff58ecf`, PR #20) kommet til, med den nye testfila `test_oversiktsleser.py`. Tabellen under er fra 03.10.
- Testene kan ikke nå nettet. En sperre i `tests/conftest.py` stopper det
  (AD-8), men den dekker ikke hele testkjøringen ennå (§6).
  *Rettet 2026-11-16 (story 9.14):* sperren dekker hele testkjøringen fra story 4.0 (`dc43569`, PR #44), som §2 sier.
- Hver story med kode er prøvd med mutanter: koden er ødelagt med vilje, og
  en test skal feile. Vedlegget har 197 linjer, én per mutant eller per gruppe
  som kilden bare teller. 18 tilfeller overlevde en stund, og hvert av dem fikk
  en test eller en forklaring (§3).
  *Oppdatert 2026-10-25:* vedlegget har nå 264 linjer: de 197 fra 03.10 og 67 i
  «Fra 2.2 til 10.3, én linje per spesifikasjon», talt på `d183856`.
  *Rettet 2026-11-16 (story 9.14):* vedlegget har nå 326 linjer: de 197 fra 03.10 og 129 i «Fra 2.2 til 10.3, én linje per spesifikasjon», talt på `e90f0afa`.
- Fra story 1.4a fikk hver story med kode en gjennomgang med tre eller fire
  lenser før flettingen, og Epic 1 fikk en samlet gjennomgang etterpå (§5).
- Koden er også kontrollert mot ekte data, og ikke bare mot testdata (§4).
- §6 sier hva som ikke er testet.

## 2. Testene

### Antall

*Rettet 2026-11-16 (story 9.14):* tabellen under er fra 25.10 og gjelder ikke lenger: main har 100 testfiler, og den siste kjøringen av hele settet i CI ga 5863 bestått og 99 hoppet over (kjøring 43649592034 på `c45cbb7c`, story 8.31). Tabellen er ikke talt på nytt.

Talt med `uv run pytest --collect-only -q` 25.10.2026, på `d183856`, med CI-kjøringen 40242295656 for samme commit (3649 bestått og 7 hoppet over). Dette er tallene som gjelder nå:

| Fil | Tester |
|---|---:|
| `test_ki_modell.py` | 481 |
| `test_fetch_prices.py` | 332 |
| `test_app.py` | 306 |
| `test_ki_tjenestene.py` | 239 |
| `test_vurderingslager.py` | 170 |
| `test_snapshotleser.py` | 133 |
| `test_docker.py` | 131 |
| `test_ki_visning.py` | 127 |
| `test_kurslager.py` | 113 |
| `test_kilogg.py` | 106 |
| `test_boersometer.py` | 91 |
| `test_markedsoversikt.py` | 82 |
| `test_demo.py` | 74 |
| `test_dobbeltklikk.py` | 67 |
| `test_ki_grunnlag.py` | 66 |
| `test_min_liste.py` | 64 |
| `test_aksje.py` | 59 |
| `test_utseende.py` | 57 |
| `test_ki_tekst.py` | 54 |
| `test_signalberegning.py` | 52 |
| `test_hjelpetekster.py` | 51 |
| `test_boersdag.py` | 49 |
| `test_kilogg_sqlite.py` | 49 |
| `test_migrering.py` | 49 |
| `test_hovedindeks.py` | 48 |
| `test_historikken.py` | 46 |
| `test_perioder.py` | 43 |
| `test_konsumentene.py` | 40 |
| `test_ki_lokal.py` | 39 |
| `test_aksjedetalj.py` | 38 |
| `test_indeks.py` | 38 |
| `test_ryddighet.py` | 35 |
| `test_ingen_nettverk.py` | 32 |
| `test_graf.py` | 31 |
| `test_meldinger.py` | 31 |
| `test_tallformat.py` | 31 |
| `test_tilstand.py` | 29 |
| `test_demoproeven.py` | 27 |
| `test_lagring_sqlite.py` | 26 |
| `test_investorsiden.py` | 25 |
| `test_demo_ki.py` | 21 |
| `test_kursdata.py` | 19 |
| `test_oversiktsleser.py` | 16 |
| `test_lagring_fil.py` | 13 |
| `test_kvalitetssikring.py` | 11 |
| `test_ruff.py` | 6 |
| `test_tidssone.py` | 5 |
| `test_suksesskriterier.py` | 3 |
| `test_readme.py` | 1 |
| **Sum** | **3656** |

Tabellen fra 17.10 står under, som den var.

Talt med `uv run pytest --collect-only -q` 17.10.2026, på `3699a16`, med CI-kjøringen 39066471455 for samme commit (2383 bestått):

| Fil | Tester |
|---|---:|
| `test_fetch_prices.py` | 304 |
| `test_ki_modell.py` | 211 |
| `test_app.py` | 175 |
| `test_vurderingslager.py` | 170 |
| `test_snapshotleser.py` | 133 |
| `test_kurslager.py` | 113 |
| `test_kilogg.py` | 106 |
| `test_docker.py` | 81 |
| `test_markedsoversikt.py` | 78 |
| `test_ki_visning.py` | 67 |
| `test_aksje.py` | 59 |
| `test_signalberegning.py` | 52 |
| `test_ki_tekst.py` | 51 |
| `test_hjelpetekster.py` | 51 |
| `test_migrering.py` | 49 |
| `test_kilogg_sqlite.py` | 49 |
| `test_boersdag.py` | 49 |
| `test_demo.py` | 48 |
| `test_utseende.py` | 47 |
| `test_ki_grunnlag.py` | 42 |
| `test_konsumentene.py` | 40 |
| `test_ki_lokal.py` | 39 |
| `test_indeks.py` | 38 |
| `test_aksjedetalj.py` | 38 |
| `test_hovedindeks.py` | 37 |
| `test_ingen_nettverk.py` | 32 |
| `test_tallformat.py` | 31 |
| `test_meldinger.py` | 30 |
| `test_tilstand.py` | 29 |
| `test_ryddighet.py` | 27 |
| `test_lagring_sqlite.py` | 26 |
| `test_graf.py` | 25 |
| `test_kursdata.py` | 19 |
| `test_oversiktsleser.py` | 15 |
| `test_lagring_fil.py` | 13 |
| `test_tidssone.py` | 5 |
| `test_suksesskriterier.py` | 3 |
| `test_readme.py` | 1 |
| **Sum** | **2383** |

Tabellen fra 03.10 står under, som den var.

Talt med `uv run pytest --collect-only -q` 03.10.2026, på `3803b4d`:

| Fil | Tester |
|---|---:|
| `test_vurderingslager.py` | 170 |
| `test_fetch_prices.py` | 145 |
| `test_snapshotleser.py` | 133 |
| `test_kurslager.py` | 113 |
| `test_aksje.py` | 59 |
| `test_signalberegning.py` | 52 |
| `test_boersdag.py` | 49 |
| `test_migrering.py` | 49 |
| `test_app.py` | 47 |
| `test_markedsoversikt.py` | 38 |
| `test_konsumentene.py` | 36 |
| `test_meldinger.py` | 30 |
| `test_tilstand.py` | 29 |
| `test_aksjedetalj.py` | 24 |
| `test_tallformat.py` | 23 |
| `test_lagring_sqlite.py` | 20 |
| `test_kursdata.py` | 19 |
| `test_graf.py` | 13 |
| `test_lagring_fil.py` | 13 |
| `test_ingen_nettverk.py` | 6 |
| `test_tidssone.py` | 5 |
| `test_readme.py` | 1 |
| **Sum** | **1074** |

`tests/` har også `conftest.py` og `eodhd_serier.py`, som ikke er testfiler.

Testdataene er kursserier vi har skrevet selv. Testdata som hentes, endrer
seg, og da tester vi børsen i stedet for koden (README, «Tester»).

### CI

[`.github/workflows/tester.yml`](../.github/workflows/tester.yml) kjører
`uv sync --locked` og `uv run pytest -q` på hver push til `main` og hver pull
request mot `main`, på `ubuntu-latest` med Python 3.13. Workflowen har
`permissions: contents: read` og ingen hemmeligheter, så en test kan ikke
bruke API-nøkkelen. CI har kjørt siden 21.09 (`266e6d9`), og fra story 1.4b
(PR #1) også på pull requesten før flettingen. Kjørings-ID-en står i dagsfila,
for eksempel PR #18 og kjøring 36987808151 i `D/2026-10-02.md`.

`morgensjekk.yml` er ingen testkjøring. Den lager morgenrapporten i saken
«Morgensjekk».

<a name="kjoer-testene"></a>

### Kjør testene selv

*Lagt til 2026-12-14 (story 9.35, gruppens svar 14.12 kl. 01:08–01:23):* flyttet hit fra «Tester» i README-en, som nå bare har det korte. Tiden og antallet er tatt fra CI 14.12, og det om hvor testene kjøres, er rettet etter `.github/workflows/tester.yml` og det som gjøres nå.

Testene kjøres med [uv](https://docs.astral.sh/uv/), uten Docker. Appen krever Python 3.13 eller nyere (`requires-python` i `pyproject.toml`), og uv henter den hvis maskinen ikke har den. Installer uv først, etter [fremgangsmåten hos uv](https://docs.astral.sh/uv/getting-started/installation/).

Windows (PowerShell):

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac (Terminal):

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Blir `uv` ikke funnet etterpå («The term 'uv' is not recognized» eller «command not found: uv»), se [«Står du fast?»](installasjon.md#står-du-fast) i installasjonen: lukk vinduet, åpne et nytt og gå til mappa.

Stå i mappa der README og `pyproject.toml` ligger, og kjør `uv sync` og så `uv run pytest`. Første `uv sync` laster ned Python og pakkene.

**Antallet og tiden.** I CI-kjøringen 49184110208 på main 14.12, for `1c8ed6da`, besto 8498 tester i jobben `pytest` på Linux, og 111 ble hoppet over, 8609 i alt. Selve testene tok 805 sekunder, 13 minutter og 25 sekunder, og hele jobben 13 minutter og 47 sekunder. Tiden som sto i README-en, mellom 10 og 14 minutter på maskinen vår 08.11, gjelder ikke lenger.

Er bare dokumentene endret, kjører `uv run pytest --dokumentene` testene som leser README-en, `docs/` eller `_bmad-output/`. Hvilke det er, finnes i koden, og en test i hele settet feiler hvis en test som leser dem, ikke er med.

Alle testene skal bestå. Noen hoppes over fordi de gjelder en annen type maskin. Grunnen står i utskriften når du legger til `-rs`.

**Hvor testene kjøres.** CI har fire jobber, ved hver push til `main` og hver pull request mot `main`:

- `pytest` kjører hele settet på Linux (`ubuntu-latest`), etter `ruff check` og `ruff format --check`.
- `dobbeltklikk` kjører på Windows og macOS: «Start demoen» og «Start den ekte versjonen» i klonen, og `tests/test_dobbeltklikk.py -k "porten or sjekken"`. På Windows kjører den også `tests/test_kveldshenting.py`, `tests/test_ikonet_og_snarveien_3_6.py -k "Snarveien"` og `tests/test_snarveien_foer_nettleseren_3_7.py`.
- `docker` bygger imaget og prøver det på Linux.

Lokalt kjører PC-en vår storyens egne tester og hurtigtesten under arbeidet og rett før fletting, og CI tar hele settet og dokumenttestene. En story flettes bare når CI er grønn i alle fire jobbene (gruppens svar 07.12 kl. 22:21, i `docs/ai-prompts/2026-12-07.md`). Før 07.12 ble hele settet også kjørt på PC-en før hver commit som endret koden eller testene.

**Testene som hoppes over, og hvor de kjøres:**

- **På Windows**, som PC-en vår: testene som bytter tidssone, fordi `time.tzset` ikke finnes der, testen for Unix-sokler, som Python på Windows ikke har, og testene for `start.sh`, skriptet bak dobbeltklikket på Mac, som krever bash, `lsof` og `ps`. De kjøres i jobben `pytest` på Linux, og testene for porten i `start.sh` også i jobben `dobbeltklikk` på macOS.
- **På Linux og Mac:** testene for dobbeltklikket og kveldshentingen på Windows, som krever Windows PowerShell. Testene for porten, kveldshentingen og snarveien kjøres i jobben `dobbeltklikk` på Windows. Tre står bare på en Windows-maskin, ikke i CI: `tests/test_dobbeltklikk.py::test_start_ps1_stopper_den_ekte_versjonen_i_en_mappe_med_git`, `tests/test_dobbeltklikk.py::test_start_ps1_kjenner_lytteren_i_netstat_uansett_tilstand` og `tests/test_dobbeltklikk.py::test_start_ps1_finner_lytteren_naar_tilstanden_er_feil`. Den første har et eget steg i CI som gjør det samme: «Start den ekte versjonen i klonen på Windows».
- **På alle maskiner, når noe mangler:**
  - Uten Edge eller Chrome hoppes testene som åpner sidene i en nettleser, over. I CI feiler de i stedet.
  - Uten IPv6 (`::1`) hoppes testen for den over.
  - I en mappe fra ZIP-fila, uten git, hoppes testene som sjekker hva som er sporet i git, over.
  - Er port 8000 i bruk, hoppes testene som starter appen på den porten, over.

**Oppsettet:**

- Ingen nettkall: `tests/conftest.py` sperrer nettverket i hver test.
- `data/` røres ikke: testene bruker en midlertidig mappe.
- CI kjører på hver push og pull request mot `main`, uten hemmeligheter og uten API-nøkkel.
- ruff kjøres før en commit: `uv run ruff check --fix`, som også sorterer importene, og så `uv run ruff format`. Reglene står i `pyproject.toml`: pyflakes, importene og bugbear, som finner feil og rot, ikke smak. CI kjører `ruff check` og `ruff format --check` før testene, og `tests/test_ruff.py` gjør det samme, så `uv run pytest` feiler hvis noe er glemt.

### Hoppes over lokalt

16 tester hoppes over på Windows: 14 og 2 i `TestMaskinensSoneSpillerIngenRolle`
i `tests/test_fetch_prices.py`. De kjører hele hentingen med maskinen satt til
`UTC` og `Pacific/Auckland`, og krever `time.tzset`, som ikke finnes på
Windows. Grunnen står i skip-meldingen: «time.tzset finnes ikke her (Windows);
TZ-testene kjoeres i CI». I CI på Linux kjører de (story 2.1, spinen AD-20).

*Oppdatert 2026-10-17:* 17 hoppes over på Windows: de 16 over, og 1 i `tests/test_ingen_nettverk.py` med grunnen «AF_UNIX finnes ikke i Python paa Windows» (story 4.0, `dc43569`). Talt med `uv run pytest -rs` på grenen for story 9.1 17.10, med samme tester som `3699a16` (spesifikasjonen `S/spec-9-1-kvalitetssikringen-oppdateres.md`).

*Oppdatert 2026-11-07:* 24 hoppes over på Windows, talt med `uv run pytest -rs` på `efc685f0` 07.11 kl. 13:00:40–13:11:44, alene og uten Ollama (4329 bestått, og bare de 7 porttestene for `start.ps1` feilet). 16 i `tests/test_fetch_prices.py` (14 og 2) med grunnen «time.tzset finnes ikke her (Windows); TZ-testene kjoeres i CI», som over. 1 i `tests/test_ingen_nettverk.py` med grunnen «AF_UNIX finnes ikke i Python paa Windows», som over. 7 i `tests/test_dobbeltklikk.py` med grunnen «krever bash, lsof og ps»: de 3 tilfellene av `test_start_sh_stopper_bare_den_andre_versjonen_paa_porten` (story 3.5d, `5e01a4f5`, PR #94) og de 4 av `test_start_sh_frigjoer_porten_rett_foer_webserveren` (story 3.5e, `dbfa0b97`, PR #100). De prøver `start.sh` og hopper over på Windows.

### Nettsperren

`tests/conftest.py` har fixturen `ingen_nettverk`, som gjelder hver test
(`autouse=True`). Den fjerner proxyvariablene og byttet `getproxies` i
`requests` og `urllib`. Den sperrer `socket.getaddrinfo` for alt utenom
loopback, og `socket.socket.connect` og `connect_ex` for alt utenom
127.0.0.1, ::1 og localhost. En test som prøver, feiler med `NettverkISTest`.
Sperren prøves av 6 tester i `tests/test_ingen_nettverk.py`. Proxy-sperren og
DNS-sperren ble tatt bort hver for seg, og testen for den delen feilet
(`982b216`, vedlegget). `connect_ex` og `getproxies` i `urllib` har ingen egen
test (§6).

*Oppdatert 2026-10-17:* story 4.0 (`dc43569`, PR #44) la sperren over hele testkjøringen, også innsamlingen, og `tests/test_ingen_nettverk.py` har nå 32 tester, blant dem `tests/test_ingen_nettverk.py::test_innsamlingen_er_sperret`, `tests/test_ingen_nettverk.py::test_connect_ex_blokkeres`, `tests/test_ingen_nettverk.py::test_udp_blokkeres` og `tests/test_ingen_nettverk.py::test_navneoppslag_blokkeres`. Linja over om `connect_ex` gjelder 03.10.

Grunnen er kvoten: 20 kall i døgnet hos EODHD. En test som kaller et ekte
endepunkt, ville brukt av den på hver push (AD-8, README, «Tester»). Hullene
i sperren står i §6.

En annen autouse-fixture, `stiene_i_tmp_path`, peker `DATA_KATALOG`,
`RAA_KATALOG` og `BASE_STI` mot en midlertidig mappe, så ingen test rører
`data/` (story 2.1b).

### Kontrakttestene

Samme test kjøres mot hver adapter som oppfyller en port:

- `tests/test_kurslager.py`: fixturen med `params=["minne", "sqlite"]` gir
  `MinneKurslager` og `SqliteKurslager` til `TestKurslagerKontrakt`,
  `TestAvvisningEndrerIngenting` og `TestSistHentet`.
- Fixturen med `params=["minne", "sqlite", "snapshot"]` gir i tillegg
  `SnapshotLeser` til `TestKursleserKontrakt` og `TestKursleserSistHentet`
  (story 1.4a).
- `TestKurslagerProtokollen` og `TestKursleserProtokollen` sjekker formen på
  portene: metodenavn og typeangivelser. At hver adapter oppfyller porten,
  sjekkes av `test_oppfyller_protokollen` i de to kontraktklassene, med
  `isinstance` mot protokollen. Den ser bare at metodene finnes.

`Vurderingslager` har bare én adapter, med vilje: reglene for overskriving
skal stå ett sted, i adapterens upsert (`src/vurderingsdata.py`, docstringen).
Den har derfor ingen kontrakttest mot to lagre (§6).

### Vakter i kildeteksten

Noen tester leser koden i stedet for å kjøre den. `tests/test_konsumentene.py`
sjekker at kjernen ikke importerer I/O eller skallet, at portene ikke
importerer adaptere, at `signalberegning.py` bare importerer `kursdata`,
`tallformat` og `vurderingsdata` (story 2.5), og at bare `aapne_base` kobler
til basen (story 2.1b). `tests/test_tidssone.py` avviser `date.today(`,
`datetime.now()` og `astimezone()` uten argument i hele `src/` (story 2.1).
`tests/test_readme.py` sjekker at hver lenke i README peker på noe som finnes.

*Lagt til 2026-10-24:* «testene for dokumentene», som instruksjonene og endringsforslagene viser til, er `tests/test_readme.py`, `tests/test_kvalitetssikring.py`, `tests/test_ryddighet.py`, `tests/test_suksesskriterier.py`, `tests/test_hjelpetekster.py` og `tests/test_docker.py`.

*Lagt til 2026-11-09 (story 9.9, ekstravinduet):* «testene for dokumentene» er fra nå `uv run pytest --dokumentene`. Modulene finnes i koden (`tests/dokumenttestene.py`), uten å endre testfilene, og `test_ingen_test_som_leser_dokumentene_faller_utenfor` i `tests/test_dokumenttestene.py` feiler i hele settet hvis en testmodul åpner README-en, `docs/` eller `_bmad-output/` uten å være med. De seks over er med.

*Avgjort 2026-10-29 kl. 21:02 (gruppens svar):* etter Windows-oppdateringen 29.10 feiler de 7 tilfellene av `test_start_ps1_stopper_bare_den_andre_versjonen_paa_porten` og `test_start_ps1_frigjoer_porten_rett_foer_webserveren` i `tests/test_dobbeltklikk.py` lokalt, også på main og etter omstart, fordi `Get-NetTCPConnection` ikke ser en lytter på 127.0.0.1:8000 som `Listen`. Til feilen er rettet, avgjør CI dem: hele settet lokalt regnes som grønt når bare disse 7 feiler, og CI må være grønn på head-en. Feilen undersøkes mandag.

*Avgjort 2026-11-07 kl. 11:47 (gruppens svar):* porttestene rettes i samme PR: start.ps1 finner lytteren på port 8000 med netstat når Get-NetTCPConnection ikke ser den. Rådet anbefalte det.

*Lagt til 2026-11-07 (svaret kl. 15:34 under story 2.16 i `epics.md`, svar 3):* `Lyttere` i `start/start.ps1` spør først som før, så `Get-NetTCPConnection` uten tilstand etter raden med fjernport 0, og så netstat, fordi netstat alene så lytteren 0 og 4 av 30 ganger.

*Avgjort 2026-10-25 kl. 20:16 (gruppens svar):* ingen sperre før push. Regelen står i hver instruksjon, og CI fanger feil.

## 3. Mutantpraksisen

### Hva den er

En test som aldri har feilet, er ikke prøvd. For hvert kontrollpunkt i en
story endres koden med vilje, slik at kontrollpunktet ikke lenger holder. Det
kalles en mutant. Så kjøres hele testsettet, og minst én test skal feile. Én
mutant legges inn om gangen. Koden settes tilbake fra en kopi, ikke med
`git checkout`, fordi det i 1.8 tok med seg kode som ikke var committet
(`S/spec-1-8-hentingen-godtar-bare-det-leseren-kan-lese.md`, Implementation
Notes).

En mutant som overlever, viser et hull. Da kommer en ny test til, eller koden
viser seg å være overflødig. En mutant som feiler av feil grunn, forkastes og
lages på nytt (1.3, under).

Praksisen har strammet seg til underveis. I 1.6 og 1.7 ble koden satt tilbake
med `git checkout` mellom mutantene (`S/spec-1-6-…`, Implementation Notes). Fra
1.8 settes den tilbake fra en kopi, og fra 2.1b sjekkes sha256 av kopien.

### Per story

Én rad per story. Hver mutant står med testene som fanget den, i vedlegget
sist i dokumentet.

| Story | Commit | Linjer i vedlegget | Overlevde eller forkastet | Kilde |
|---|---|---:|---|---|
| 1.1 Migrasjonsløperen | `57a83c5` | 1 | – (versjonsradtesten alene fanget den ikke, skjemakontrollen gjorde) | commitmeldingen; arkitekturens memlogg, linje 74 |
| 1.2 Kursrad, med to senere rettinger av `Kursrad` | `a796214`, `60f2f2b`, `54696d9` | 5 (11 mutanter) | – | commitmeldingene. Sju av dem er bare talt («Sju mutanter proevd») |
| 1.3 SQLite-adapteren | `f4fada0` | 4 (3 og den forkastede) | 1 forkastet | commitmeldingen; memloggen, linje 77 |
| 1.4a Lesegrensen | `04933f6` | 4 | – | `S/spec-1-4a-…`, Implementation Notes |
| 1.4b Konsumentene leser Kursrad | `c5efd05` (#1) | 4 (3 i spesifikasjonen, 6 i refleksjonsloggen) | – | `S/spec-1-4b-…`, linje 78; `docs/reflection-log.md`, 25.09 |
| 1.4c Rydding | `a91ef79` (#2) | 4 | – | `S/spec-1-4c-…`, Implementation Notes |
| 1.5 SnapshotKilde | `23af8db` (#3) | 5 | – | `S/spec-1-5-…`, Implementation Notes |
| 1.5b Løperen herdes | `ef1cca7` (#5) | 19 | 7 overlevde en stund | `S/spec-1-5b-…`, Implementation Notes, Design Notes og triage |
| 1.6 Vurderingslageret | `7dc8a48` (#8) | 27 | 5 overlevde en stund, 1 forkastet som ekvivalent | `S/spec-1-6-…`, Implementation Notes og triage |
| 1.7 De tre tilstandene | `5e9e6ad` (#9) | 10 | – | `S/spec-1-7-…`, Implementation Notes |
| 1.8 Hentingen godtar bare det leseren kan lese | `5c316e8` (#10) | 12 | 1 overlevde en stund | `S/spec-1-8-…`, tabellen i Implementation Notes |
| 1.9 Aksjene i basen | `cfe2977` (#11) | 18 | 1 overlevde en stund | `S/spec-1-9-…`, tabellen i Implementation Notes |
| 2.0 Hentingen lekker ikke nøkkelen | `4b65a3c` (#6) | 17 | 4 overlevde, funnet senere i kodegjennomgangen av Epic 1 | `S/spec-2-0-…`; `S/kodegjennomgang-epic-1.md`, linje 118–120 |
| 2.1 Børsdag i Oslo | `27ae8e3` (#13) | 8 | 1 overlevde en stund | `S/spec-2-1-…`, Implementation Notes og triage |
| 2.1b Basen åpnes ett sted | `9aa6131` (#14) | 15 | – | `S/spec-2-1b-…`, Implementation Notes og triage |
| 2.1c Målingene i vurderingen | `4b7e074` (#16) | 13 | – | `S/spec-2-1c-…`, Verification |
| 2.5 Vurderingen i samme kjøring | `c65f587` (#18) | 17 | 3 lagt til etter gjennomgangen | `S/spec-2-5-…`, Verification og triage |
| 8.0 De rene feilene | `33317df` (#15) | 6 (17 mutanter, 1–12 på én linje) | 2 lagt til etter gjennomgangen | `S/spec-8-0-…`, Implementation Notes og triage |
| 9.0 Fem tester sjekker det de lover | `c2c26ba` (#7) | 6 | – | `S/spec-9-0-…`, Implementation Notes |
| AD-8, nettsperren | `982b216` | 2 | – | commitmeldingen |
| 2.2 Hentekommandoen som egen inngang | `1570ae9` (#19) | 1 (18 mutanter, M1–M18) | M7 og M11 overlevde først, og testene ble rettet i `e4f1be8`. M15 ble ikke fanget av testen den var laget for, men av to andre | `S/spec-2-2-hentekommandoen-som-egen-inngang.md`, tabellen over mutantene |
| 2.2b Sidene leser dagens vurdering | `ff58ecf` (#20) | 1 (15, M1–M15) | M15 overlevde først, og en ny test tar bort tabellen `vurdering` | `S/spec-2-2b-sidene-leser-dagens-vurdering.md`, Implementation Notes |
| 2.3 Børsdagskontrollen | `249853e` (#22) | 1 (32 kjøringer, 28 navn) | To flyttinger overlevde før testene fra gjennomgangen (VG1). M4 hang én gang og ble delt i M4a og M4b | `S/spec-2-3-boersdagskontroll-foer-kvoten-brukes.md` |
| 2.3, kl. 21 Hentingen fra kl. 21:00 | `336204f` (#60) | 1 (3, T1–T3) | – | `S/spec-2-3-hentingen-fra-kl-21.md`, «Mutantene» |
| 2.3, kl. 22 Hentingen tilbake til kl. 22:00 | `54a4c51` (#79) | 1 (2, G1–G2) | – | `S/spec-2-3-hentingen-fra-kl-22.md`, «Mutantene» |
| 2.3b Nye forsøk | `c3d6660` (#28) | 1 (28) | M10 og M20 overlevde første kjøring, og to tester kom til i `bf41134` | `S/spec-2-3b-kallene-som-er-igjen-brukes-paa-nye-forsoek.md` |
| 2.7a All stilen i én CSS-fil | `dc521ff` (#76) | 1 (6, M1–M3 og N1–N3) | – Skjermbildene, den beregnede stilen og bildene i `docs/appen/` ble sammenlignet med main | `S/spec-2-7a-stilen-i-en-css-fil.md` |
| 2.8a Tabellen indeks og porten | `1d3a21d` (#56) | 1 (4, I1–I4) | – | `S/spec-2-8a-indeks-tabellen-og-porten.md`, «Mutantene» |
| 2.8b Kallet for hovedindeksen | `bcac2b5` (#57) | 1 (11) | – Første kjøring i en klone med CRLF ble gjort om, fordi sha256 ble sammenlignet mot andre linjeskift | `S/spec-2-8b-indekskallet-i-hentingen.md`, «Mutantene» og «Kode 3» |
| 2.9 Hovedindeksen på forsiden | `b44284f` (#59) | 1 (4, H1–H4) | – | `S/spec-2-9-hovedindeksen-paa-forsiden.md`, «Mutantene» |
| 3.1 Dockerfile med to innganger | `a2ecee8` (#23) | 1 (24 statiske og 9 i imaget) | I5 overlevde først (uv lastet ned 3.13), og `UV_PYTHON_DOWNLOADS=never` kom til. D21 overlevde først | `S/spec-3-1-dockerfile-med-to-innganger.md` |
| 3.2 To volumer | `088c885` (#24) | 1 (10 statiske og 8 i CI) | C3, S8, S9 og S10 overlevde først. Første forsøk med C7 bygget ikke | `S/spec-3-2-to-volumer-og-ingenting-uerstattelig-i-imaget.md` |
| 3.2b Port 8000 | `3f1c789` (#68) | 1 (5, P1–P5) | – | `S/spec-3-2b-port-8000.md` |
| 3.3 README | `5816bc2` (#25) | 1 (15 statiske og 1 i CI) | – | `S/spec-3-3-readme-slik-kjoerer-du-den.md` |
| 3.3b README for sensor | `6b9dc2f` (#53), `1a95495` (#54) | 1 (21 i PR #53) | – | `S/spec-3-3b-readme-for-sensor.md` |
| 3.3c Bilder i «Kom i gang», demoen først og fire rettelser | `fdaf403` (#66) | 1 (9, M1–M9) | – M1–M4 er fra instruksjonen, M5–M9 fra funnene med dom medium | `S/spec-3-3c-kom-i-gang-bilder-og-demoen-foerst.md` |
| 3.3d README-ryddingen | `1be3a57` (#67) | 1 (11, N1–N11) | N6 overlevde først på `8dc1e8f` og ble fanget etter at testen ble rettet i `ff2f540` | `S/spec-3-3d-readme-ryddingen.md` |
| 3.3e Bildet av oversikten, uv i «Tester» og variablene i .env | `c5464e7` (#70) | 1 (8, E1–E8) | E5 traff ikke linja første gang og ble kjørt på nytt. E8 er bildet fra før gruppens svar kl. 21:42 | `S/spec-3-3e-bildet-uv-og-variablene.md` |
| 3.3f Bildene av appen bak en knapp | `208d086` (#75) | 1 (4, M1–M3 og N1) | Første forsøk på å kjøre M1–M3 på nytt la ikke inn noen mutant (feil i skriptet) og ble gjort om | `S/spec-3-3f-bildene-av-appen-bak-en-knapp.md` |
| 3.3g README-en anbefaler demoen, og regelen for omfanget | `855ba75` (#77) | 1 (7, M1, M2a, M2b, M3 og N1–N3) | Med `-x` fanget en eldre test M1 og M2a først. Alle sju ble også kjørt mot de nye testene alene | `S/spec-3-3g-readme-demoen-anbefales.md` |
| 3.3h README-en bak piler, og hjelpen som levende dokument | `fdbdf20` (#80) | 1 (7, M1–M7) | – M1–M5 ble kjørt på `3042a7f` og `8e551a1`, M6 og M7 på `94db900` etter svaret kl. 20:20 | `S/spec-3-3h-readme-bak-piler-og-levende-hjelp.md` |
| 3.4 Demoversjonen | `0ed87be` (#26), `59c0baf` (#27), `4464a10` (#30), `4c01a7e` (#31), `41a9df7` (#32), `1ead55a` (#33), `dfe6884` (#34) | 1 (#26: 24, #27: 28, #30: 17, 16, 16, 10 og 6, #31: 4, #32–#34: 2 hver) | M20 i #26 og H12 og H13 i #30 overlevde først. T9 ble forkastet, og B6 ble ikke kjørt ferdig. Spesifikasjonen står i review | `S/spec-3-4-demoversjonen.md` |
| 3.4, alle 10 Kombinasjonene på siste demodag | `f21f927` (#58) | 1 (4, R1–R4) | – | `S/spec-3-4-alle-ti-kombinasjonene-paa-siste-demodag.md`, «Mutantene» |
| 3.4b KI-tekstene i demoen | `ab81d3f` (#69) | 1 (6, K1–K6) | K2 og K3 traff ikke første gang og ble laget på nytt. K6 ble fanget av fiksturen | `S/spec-3-4b-ki-tekstene-i-demoen.md` |
| 4.0 Nettsperren dekker hele testkjøringen | `dc43569` (#44) | 1 (10) | – Under N1 og N4 ble det gjort ekte oppslag og tilkoblingsforsøk (BH10) | `S/spec-4-0-nettsperren-dekker-hele-testkjoeringen.md` |
| 4.2 KILogg-porten | `a1d22f1` (#45) | 1 (11) | – | `S/spec-4-2-kilogg-porten-med-minneimplementasjon.md` |
| 4.3 SQLite-adapter for KILogg | `3a089c8` (#46) | 1 (7) | – | `S/spec-4-3-sqlite-adapter-for-kilogg.md` |
| 8.0b Hjelp bak «?» | `8d70762` (#29) | 1 (19) | M12 overlevde først, og testen ble rettet i `ccdd7ee` | `S/spec-8-0b-hjelp-bak-et-spoersmaalstegn.md` |
| 8.0c Tydelig merking | `82271fb` (#35), `16e18d8` (#36) | 1 (25) | – | `S/spec-8-0c-tydelig-merking-ord-ved-sjekkene-og-datoer-paa-grafen.md` |
| 8.0d Utseendet | `e862743` (#39), `179b415` (#40), `8c9f8b7` (#41), `f7c5e64` (#42) | 1 (47) | – E9–E11 ble kjørt senere, fordi maskinen hadde for lite minne. M2 og M8 trengte en testfil til | `S/spec-8-0d-utseendet-fra-designforslaget.md` |
| 8.0e Oversikten | `85fe8a4` (#37), `cfc373e` (#38) | 1 (16) | – | `S/spec-8-0e-oversikten-fra-designforslaget.md` |
| 8.3 Min liste | `e02240a` (#78) | 1 (6, M1–M3 og N1–N3) | M1 og M2 ble først fanget av hele fila, men ikke av testen sin alene, på `203be21`. Testene ble gjort sterkere i `9b3f7fa`, og alle seks ble kjørt på `b01871f` | `S/spec-8-3-min-liste.md` |
| 8.15 Sortering | `a13d273` (#43) | 1 (16, og 5 tester fra gjennomgangen prøvd som mutanter) | – | `S/spec-8-15-sortering-ved-klikk-i-kolonneraden.md` |
| 8.15b Selskap og den sorterte kolonnen | `b6449ac` (#73) | 1 (5, M1–M3 og N1–N2) | M1–M3 ble kjørt på `b5f2400` og på nytt etter rettingene | `S/spec-8-15b-selskap-og-den-sorterte-kolonnen.md` |
| 8.16 Startdagen og periodene i kursgrafen | `be05337` (#72) | 1 (8, P1–P4 og Q1–Q4) | P1–P4 ble kjørt på `697f459` og på nytt etter rettingene. Testen for bildet feilet på commiten for b til bildet ble tatt på nytt i c | `S/spec-8-16-periodene-i-kursgrafen.md` |
| 8.16b Dagen på hele aksjesiden | `4e43ba5` (#74) | 1 (6, K1–K3 og N1–N3) | K1–K3 ble kjørt på `f1e2fae` og på nytt etter rettingene | `S/spec-8-16b-dagen-paa-hele-siden.md` |
| 10.1 Grunnlaget som sendes | `6855861` (#47) | 1 (8) | GR2 overlevde først, og testen ble endret i `2ae86b4` | `S/spec-10-1-grunnlaget-som-sendes-bare-utledede-verdier.md` |
| 10.2a Modellen, prompten og kontrollen | `77ebf31` (#48) | 1 (12) | – Spesifikasjonen står in-progress | `S/spec-10-2a-modellen-prompten-og-kontrollen.md` |
| 10.2b Teksten i hentekommandoen | `b13e50f` (#49) | 1 (18) | FR2 overlevde først, og testen ble skrevet om i `48838a7` | `S/spec-10-2b-teksten-i-hentekommandoen.md` |
| 10.2c Prompten versjon 2 | `cafe067` (#55) | 1 (4) | – | `S/spec-10-2c-prompten-versjon-2.md` |
| 10.2d Kontrollen leser formene Gemma skriver | `3c2bd51` (#71) | 1 (12, D1–D12) | Testen i punkt a var først xfail av feil grunn, fordi `\b` i mønsteret var skrevet som backspace. Rettet i `aae2eef` før D1–D4 ble kjørt | `S/spec-10-2d-kontrollen-leser-formene-gemma-skriver.md` |
| 10.2e Prompten versjon 3 | `0c25686` (#95) | 2 (9 i seks runder) | – M1 og M2 kjørt på `1795981` 24.10, rettingen M1 og M2 på `f42c9d7` og `4a1d088`, tredje forsøk på `d5a3476` og `c6d0c85`, fjerde forsøk M1 og M2 på `9aa4219`, lesingen på `dfa39fc` og ordlyden på `7d61aaf` 25.10 | `S/spec-10-2e-prompten-versjon-3.md` og Utført-linjene i dagsfila for 25.10 |
| 10.2f Grunnen i prompten | `a9c3bdd` (#96) | 1 | – kjørt på `6ea0aed` og `3751c95` 25.10 | `S/spec-10-2f-grunnen-i-prompten.md` |
| 10.2g Regelen for retningen Ingen og promptens avtrykk i demotekstene | `2aa7745` (#97) | 1 (2, M1 og M2) | – kjørt på `2ded327` og `2e7883d`, og igjen på `a71a9e7` 25.10 | `S/spec-10-2g-ingen-retning.md` |
| 10.2h Ordstillingen etter «fordi» og rekkefølgen på sjekkene i prompten | `998dadd` (#98) | 1 | – kjørt på `34b42d2` og `5261ebf` 25.10 | `S/spec-10-2h-ordstilling.md` |
| 10.3 Visningen i aksjedetaljen | `e728c37` (#50), `4a22199` (#51) | 1 (15) | – | `S/spec-10-3-visningen-i-aksjedetaljen.md` |
| 10.5 Lenken til selskapets investorside | `bd19380` (#81) | 1 (6, M1–M3 og N1–N3) | – N1–N3 er mutantene fra Edge Case Hunter som overlevde, kjørt etter rettingen i `18a377c` | `S/spec-10-5-investorsiden.md` |
| 2.7b Signalet dag for dag | `d4c2441` (#82) | 1 (13, M1–M3 og N1–N10) | – N1–N10 er mutantene fra Edge Case Hunter som overlevde, og to til, kjørt etter rettingen i `4289d93` | `S/spec-2-7b-signalet-dag-for-dag.md` |
| 10.7 Egen nøkkel til Gemini, Anthropic og OpenAI | `6b39b80` (#83) | 1 (11, M1–M3 og N1–N8) | – N1–N8 dekker mutantene fra Edge Case Hunter som overlevde på `c3be49c`, og rettingene, kjørt etter rettingen i `761c970` | `S/spec-10-7-egen-noekkel-til-gemini-anthropic-og-openai.md` |
| 10.7b En nøkkel som mangler, gir ingen rader | `286caa8` (#84) | 1 (2, M1 og M2) | – kjørt på `6d0981c` og igjen etter rettingen i `d7feed6` | `S/spec-10-7b-noekkel-som-mangler-gir-ingen-rader.md` |
| 3.3i README-rettingen etter gjennomgangen av demoen | `a98146b` (#85) | 1 (3, M1–M3) | – kjørt på `b4a9ae2` og igjen etter rettingen i `1edd479` | `S/spec-3-3i-readme-rettingen-etter-demoen.md` |
| 3.3j Fem spørsmål i «Står du fast?» igjen | `6d67db0` (#86) | 1 (2, M1 og M2) | – kjørt på `3252f5b` og igjen etter rettingen i `1c757b4` | `S/spec-3-3j-fem-spoersmaal-i-staar-du-fast.md` |
| 3.4c Historikken i demoen som den ekte | `9359a70` (#88) | 1 (3, M1–M3) | – kjørt på `c137b66` og igjen etter rettingen i `c60be34` | `S/spec-3-4c-historikken-i-demoen.md` |
| 2.3c Første henting på dagtid når basen er tom | `2a84142` (#87) | 1 (3, M1–M3) | – kjørt på `9ad2c60` og igjen etter rettingen i `1431a6a` | `S/spec-2-3c-foerste-henting-paa-dagtid.md` |
| 8.6 Børsometeret | `7f1c1f0` (#89) | 1 (5, M1–M3, N1 og N2) | – M1–M3 kjørt før og etter rettingen i `2d72dc2`, og igjen på `a1f869f`; N1 og N2 for svarene kl. 09:24 på `a1f869f` | `S/spec-8-6-boersometeret.md` |
| 8.6b Børsometeret som tavla | `7f6d9e4` (#99) | 2 | – begge kjørt på `4af6efa` og `6f5815b`, og igjen på `38cbb3e` 26.10 etter punktene a–d og gjennomgangen | `S/spec-8-6b-som-tavla.md` |
| 8.0f Hjelpen ved «?» i ett fast felt | `238ef18` (#102) | 2 | – begge kjørt på `2889c93`, og igjen på `8621103` 26.10 etter gjennomgangen | `S/spec-8-0f-hjelpefeltet.md` |
| 3.4d Fotnoten for «ikke vurdert» | `544648f` (#90) | 1 (5, M1–M3, c M1 og c M2) | – M1–M3 kjørt på `8dcde6d` 22.10, c M1 og c M2 for svarene kl. 23:19 og 11:44 på `abdb110` | `S/spec-3-4d-fotnoten-ikke-vurdert.md` |
| 3.4e Fotnoten etter startdagen i demoen, og for inneværende børsdag | `e772cc6` (#91) | 1 (3, M1–M3) | – M1 og M2 kjørt på `622e25f`, M3 for svaret kl. 19:10 på `2fd2635` | `S/spec-3-4e-fotnoten-etter-startdag.md` |
| 3.5a Start med dobbeltklikk med uv, uten Docker | `afbc0af` (#92) | 2 (4, M1–M3 og vernet) | – M1–M3 kjørt på `1d46532` og igjen på `6287033` 23.10, vernet «bare fra main» én gang med `-x` på `2a3dd7e` 24.10 | `S/spec-3-5a-dobbeltklikk-med-uv.md` |
| 3.5d Funnene fra forprøven av den ekte versjonen 24.10 | `5e01a4f` (#94) | 1 (1, sjekken av kommandolinja) | – kjørt én gang med `-x` på `50ab5a6` 24.10, før sjekken ble snevret inn etter gjennomgangen | `S/spec-3-5d-funn-fra-forproeven.md` |
| 3.5f Hovedveien i «Kom i gang» | `8cd20b3` (#101) | 1 (1, Docker-delen tatt ut av «Kom i gang») | – kjørt med `-x` på `b5e4faa` og igjen på `a052c74` 26.10 | `S/spec-3-5f-hovedveien.md` |
| 3.5e Den andre versjonen stoppes rett før webserveren | `dbfa0b9` (#100) | 1 (1, stoppen tilbake før uv) | – kjørt med `-x` på `df6b0a0` og igjen på `fd19b7f` 26.10 | `S/spec-3-5e-stopp-foer-webserveren.md` |
| 2.3d Hentingen går av seg selv hver kveld | `817b331` (#104) | 1 (1, `origin/main` i stedet for commiten fra midnatt) | – kjørt med `-x` på `5b5b737` og igjen på `c852bbd` 28.10 | `S/spec-2-3d-hentingen-hver-kveld.md` |
| 3.5g «Kom i gang» med fem steg og resten bak piler | `27ccf82` (#103) | 1 (1, steg 3 tatt ut av dobbeltklikket) | – kjørt med `-x` på `e450ff9` 27.10 | `S/spec-3-5g-kortere-kom-i-gang.md` |
| 3.5h «Til faglærer» med fire punkter, og BH4, BH7 og BH9 fra 3.5g | `a3e6057` (#107) | 0 | – bare dokumenter og testene for dem, og instruksjonen ba ikke om mutant | `S/spec-3-5h-til-faglaerer.md` |
| 2.13 Målingen av omsetning som jobben kjører hver kveld | `676fbc8` (#105) | 3 (3: stoppen ved endret `extraLimit`, grensen kl. 23:45 og ventingen når alle 15 mangler) | – de to første kjørt med `-x` på `ab7b967` og `fda73fd` 28.10 og på `e744f87` 28.10 og `0640378` 29.10, den tredje 29.10 uten at commiten er ført | `S/spec-2-13-maalingen-av-omsetning.md` |
| 8.17a Periodevalget i oversikten, med søylene og indekslinja | `b2e8b2c` (#106) | 1 (3, M1–M3) | – kjørt med `-x` på `635205e` 30.10 | `S/spec-8-17a-periodevalget-i-oversikten.md` |
| 8.17b Periodevalget i Min liste («Sammenlign med») og i børsometeret | `978bd1a` (#108) | 1 (4, M1–M4) | – kjørt med `-x` på `7844af6` og igjen på `3c8fd27` 03.11 | `S/spec-8-17b-periodevalget-i-min-liste-og-boersometeret.md` |
| 8.2b 29 funn fra UX-loggen, med svarene 04.11 | `6f62f56` (#109) | 1 (13, Ma1–Md1, Me1–Me5 og Mg1) | Md1 overlevde på `f116c30` og ble fanget etter at testen fikk med «Alle»; alle kjørt med `-x` 04.11 | `S/spec-8-2b-funnene-fra-ux-loggen.md` |
| 8.2b, rettingen 04.11 kl. 19:21: styrken og «?» | `e45d04a` (#110) | 1 (3, S1–S3) | – kjørt med `-x` 04.11 | `S/spec-8-2b-funnene-fra-ux-loggen.md` |
| 8.2b, svarene 04.11 kl. 20:53 og 20:56 og 05.11 kl. 09:34: styrken en annen dag, «ikke vurdert» og fotnoten | `ab18d37` (#111) | 1 (5, N1–N5) | N5 overlevde først, fanget etter `2de6679f` | `S/spec-8-2b-funnene-fra-ux-loggen.md` |
| 8.2b, designforslaget: svarene 04.11 kl. 22:23 og 05.11 kl. 14:29, store ruter, lenken, «kort fortalt» og ikonene | `eb49250` (#112) | 1 (10, M1–M4 og P1–P6) | – | `S/spec-8-2b-som-designforslaget.md` |
| 2.3d, tidlig stopp: svarene 03.11 kl. 20:48 (1), 05.11 kl. 12:33 og 19:33, `exit 0` i CI og sjekken før steg 3 i kveldsjobben | `0955f79` (#114) | 1 (2, A og B) | – | `S/spec-2-3d-tidlig-stopp-og-ci.md` |
| 10.2i, promptversjon 4: svarene 5.11 kl. 16:05, 19:13 og 23:36 og 6.11 kl. 09:55, 11:15 og 12:16, appens setning om samme dag og ordlyden om hovedindeksen | `374f1bd` (#113) | 1 (9, mutanten, A–D, 1–2 kl. 09:55 og 1–2 kl. 11:15) | – | `S/spec-10-2i-prompten-versjon-4.md` |
| 8.2c Kursgrafen på smal skjerm: svaret 6.11 kl. 15:08 | `b38617f` (#115) | 1 (3, M1–M3) | – | `S/spec-8-2c-kursgrafen-paa-smal-skjerm.md` |
| 10.9 KI-teksten forklarer det siden viser: promptversjon 5 og tre mønstre, svarene 6.11 kl. 20:35, 20:38, 22:05, 22:16 og 22:23 og 7.11 kl. 08:58 og 12:32 | `03bd75c` (#116) | 1 (17, A–H på `ba68533` og A–H og F2 på `c7159bb`) | – | `S/spec-10-9-ki-teksten-forklarer-det-siden-viser.md` |
| 2.16 Børskalenderen for alle år, 8.20c og porttestene: svarene 7.11 kl. 11:05, 11:10, 11:47 og 15:34 | `a1c67c1` (#117) | 1 (14, A–D og 8.20c på `fea11d4` og fem på `c140e60`) | C, som ventet: demoen slår ikke opp dager etter 09.10.2026, og B fanger den | `S/spec-2-16-boerskalenderen-for-alle-aar.md` |
| 8.20 UX-rettingene etter gjennomgangen 06.11: 8.20a og 8.20b, svarene 7.11 kl. 10:33, 17:36 og 20:01 (8.20c står i raden for 2.16) | `427a1de` (#118), `8d89cf8` (#119) | – (29 mutanter i spesifikasjonen: 8 på `5bc2689` og 3 på `4cfdff7` for 8.20a, 12 på `d95dcc4` og 6 på `2aba7d2` for 8.20b) | A i 8.20a overlevde først, fanget etter `1c11844`; BH9 i 8.20b overlevde først, fanget etter `54a7cc5` | `S/spec-8-20-ux-rettingene-etter-gjennomgangen-06-11.md` |
| 3.4h Investorsidene i demoen, og boblen nederst på aksjesiden: svarene 6.11 kl. 23:51 og 7.11 kl. 08:57 og 10:33 | `7565651` (#120) | 1 (12, A–G på `ac0944f` og fem på `72efb6e`) | – | `S/spec-3-4h-investorsidene-i-demoen.md` |
| 3.5i Installasjonen i `docs/installasjon.md`, og «Kom i gang» med de fem stegene: svarene 7.11 kl. 23:26 og 8.11 kl. 11:24 og 12:57 | `17b940e` (#121) | 1 (7: a, c, d, e, f to ganger og g) | f overlevde først på `7be9aac`, fanget fra `059a0ea` | `S/spec-3-5i-installasjonen-i-egen-fil.md` |
| 3.6 Ikonet og snarveien (del C): svarene 10.11 kl. 14:07 og 15:57 og 11.11 kl. 13:47 og 13:49 | `078c7c2` (#144) | 1 (13: tre før gjennomgangen, seks etter, lenketesten, spørsmål 8 og to etter gjennomgangen av det) | `New-Item` utenfor `try` overlevde, fordi `New-Item -Force` ikke feiler når `data` er en fil; `Set-Content` feiler der, og den mutanten ble fanget | `S/spec-3-6-ikonet-og-snarveien.md` |
| 10.6 KI-teksten om dagen på forsiden, «Børsdagen kort fortalt»: svaret 8.11 kl. 21:35 | `c517e46` (#122) | 1 (10: A–G på `1c27113`, C2, D2 og E2 på `d78f2e4`) | – | `S/spec-10-6-ki-teksten-om-dagen-paa-forsiden.md` |
| 2.11 Lista leses fra basen: svaret 8.11 kl. 21:35 | `ac8147a` (#123) | 1 (9 på `db9e4ab`: A, A2, B, B2, C, C2, D, B3 og E; sju før gjennomgangen på `4594dfa`) | – | `S/spec-2-11-lista-leses-fra-basen.md` |
| 8.8 Signaldagene i kursgrafen: svaret 8.11 kl. 22:53 | `ab5fb6a` (#127) | 1 (10: A–D på `9a7f7fa`, A–F på `c44330b`) | – | `S/spec-8-8-signaldager-i-kursgrafen.md` |
| 2.12 Velge og bytte aksjer, «Dine egne aksjer» og «Din egen liste»: svarene 8.11 kl. 21:35 og 9.11 kl. 10:23 | `edf4bc6` (#126, med #124) | 1 (20: A–H på `f87c29e`, og A, A2, A3 og B–J på `1f936f3`) | – | `S/spec-2-12-velge-og-bytte-aksjer.md` |
| 8.10 Innstillinger øverst, med «Vis hjelp»: svarene 8.11 kl. 22:53 og 9.11 kl. 10:23 | `edf4bc6` (#126, med #125) | 1 (12: A, B, B2, C, D og E på `d9f2aaf` og på nytt på `1b9b742`) | – | `S/spec-8-10-innstillinger-oeverst.md` |
| 8.10b «Vis KI-tekst» i Innstillinger: svarene 8.11 kl. 22:53 og 9.11 kl. 10:23 | `edf4bc6` (#126) | 1 (10: A–D på `5f98fe8`, A–E på `b870f69` og én for `_boersdagen` etter flettingen av 10.6) | – | `S/spec-8-10b-vis-ki-tekst-i-innstillinger.md` |
| 8.11 Ferdige lister og filter på signalet: svarene 8.11 kl. 22:01, 22:03 og 22:06 og 9.11 kl. 10:23 og 10:55 | `b5e423f` (#128) | 1 (13: A–E på `713a5fd`, A–G på `48f4b3e` og én for `bruk_liste`) | E overlevde først på `713a5fd`, fanget på `48f4b3e` | `S/spec-8-11-ferdige-lister.md` |
| 8.11b De 15 i bransjelistene: svarene 9.11 kl. 10:23 og 10:55 | `4d87658` (#129) | 1 (11: A, A2, B, B2, C, D og E på arbeidskopien, og F1–F4 for rettingene) | B (uten `BETWEEN` i SQL-en) overlevde og er ført, fordi `regn_ut` selv bare tar med radene i vinduet | `S/spec-8-11b-de-15-i-bransjelistene.md` |
| 8.11c «Utenfor målingen» med medianen av kursene: svaret 9.11 kl. 17:37 | `d12301a` (#131) | 1 (8: A–D og `mnok` på `a1914c9`, BH1, BH4 og BH5 på `ec21d3f`) | BH4 og BH5 overlevde først på `ec21d3f`, fanget etter `TestEnGangPerSide` og `test_teksten_med_tusenskille` | `S/spec-8-11c-utenfor-maalingen.md` |
| 9.10 De lave funnene fra 10.6, 8.8, 8.11b og 3.4h: svaret 9.11 kl. 17:37 | `e963843` (#132) | 1 (7: A, B, D og E på `05e3e86`, og B for `&`, ECH2 og den gamle `max(dato)` for rettingene) | B overlevde først på `05e3e86`, fanget da testen bare så i bryterens skjema; den gamle `max(dato)` overlevde først, fanget da testen krevde `symbol=` | `S/spec-9-10-de-lave-funnene.md` |
| 9.9 Dokumenttestene i én kommando: svaret 9.11 kl. 17:37 | `26496be` (#130) | 1 (6: A–C på `b47a6bc`, og VG1, ECH3 og BH1 på `5f5b411`) | BH1 overlevde først på `5f5b411`, fanget etter at testen fikk en f-streng som ser ut som en sti | `S/spec-9-9-dokumenttestene.md` |
| 2.4 Etterfylling av hull i kursserien: svarene 10.11 kl. 11:52, 15:30 og 17:43 | `2c1a17a` (#133) | 1 (16: A–D og B2 09.11, én på `72aa38d` 10.11, og ti etter gjennomgangen 10.11) | B2 overlevde først 09.11; M4–M9, M11 og M12 overlevde på `72aa38d` i gjennomgangen 10.11, sju ble fanget etter rettingen, og M9 (`open` med `"w"`) er ført (VG7) | `S/spec-2-4-etterfylling-av-hull-i-kursserien.md` |
| 2.6 og 8.14 Justeringsdagene: svaret 10.11 kl. 11:52 | `a2427be` (#134) | 1 (15: A–D på `3746880` 09.11, og 11 i gjennomgangen 09.11) | M2, M3 og M11 overlevde i gjennomgangen og ble fanget etter rettingen; mutanten for BH1 (grafen får dagene for året) overlever, fordi serien aldri er lengre enn ett år (`DAGER_TILBAKE`) | `S/spec-2-6-justeringsdager.md` |
| 8.7 Sjekk 2 og 3 i kursgrafen: svaret 10.11 kl. 11:52 | `2d0cfc8` (#135) | 1 (23: A–D på `482ab6d` 09.11, og 19 i gjennomgangen 09.11) | M4, M7, M13 og M15 overlevde i gjennomgangen og ble fanget etter rettingen av VG1–VG3 | `S/spec-8-7-sjekk-2-og-3-i-grafen.md` |
| 8.9 «Vis meg rundt»: svaret 10.11 kl. 11:52 | `eb3ba92` (#136) | 1 (14: A1, A2 og B1–B3 på `d20090b`, 6 i gjennomgangen og 3 etter rettingen 09.11) | A1 (et tall skrevet for hånd i «Tallene bak») overlevde først, fordi det samme tallet sto i steget om kursgrafen, og ble fanget da testen så på hvert steg for seg (`a411159`) | `S/spec-8-9-vis-meg-rundt.md` |
| 2.13b Målingen av aksjene uten måling, med bonuskvoten: svarene 10.11 kl. 13:48, 16:31 og 17:42 | `178107d` (#137) | 1 (8: A–D på `97f0fdc`, ECH1, ECH2 og BH1 på `36bca8c`, BH3 på `36bca8c` og `39c89eb`) | BH3 (forskjellen fra starten i «Kall fra bonuskvoten») overlevde først på `36bca8c`, fanget etter `test_kallene_fra_bonusen_telles_uten_det_andre_bruker_mellom_kallene` (`39c89eb`) | `S/spec-2-13b-maal-alle-med-bonuskvoten.md` |
| 8.21 Egne notater på aksjesiden, med tenkte kjøp og salg: svarene 10.11 kl. 14:32, 14:44 og 15:57 | `3919dd4` (#139) | 1 (8: A–D på `5a8816b`, og på nytt på `05e9a87`, `1c35ca2` og `84daf5a`; E–H på `89892c5` og `1c35ca2`) | D (teksten under bildet av «Mine notater» tatt bort) overlevde på `84daf5a`, fordi alt-teksten sier det samme, og ble fanget etter at testen krevde teksten under bildet (`e59a109`) | `S/spec-8-21-egne-notater-paa-aksjesiden.md` |
| 8.24 Notatene, to ting etter flettingen: svaret 10.11 kl. 22:59 | `38a0a0e` (#141) | 1 (2: A og B på `efb3f25`, og på nytt på `ae9e395`) | ingen overlevde | `S/spec-8-24-notatene-to-ting.md` |
| 8.23 Funnene fra brukertesten 10.11 (del A): svarene 10.11 kl. 13:54, 14:15, 14:53, 14:59, 15:54 og 15:57 | `7fb9b1f` (#142) | 1 (17: én per del, på arbeidskopien 10.11 kl. 23:51–23:52) | – | `S/spec-8-23-funnene-fra-brukertesten.md` |
| 8.22 Faste bransjer, «Følg en aksje» og «Din egen liste» (del B): svarene 10.11 kl. 13:38, 13:54, 14:43, 14:53, 14:59, 15:22, 15:57, 22:44, 22:50 og 22:55 og 11.11 kl. 14:29 | `dcb0bc6` (#138) | 1 (A–D og demoen før gjennomgangen, og 18 etter: 4 for rettingene, 2 for tillegg 4, 9 for tillegg 3 og 3 for svarene kl. 14:29) | ingen overlevde | `S/spec-8-22-foelg-en-aksje-og-min-liste.md` |
| 8.25 «Spill av omvisningen» ved «Vis meg rundt»: svarene 10.11 kl. 22:59 og 11.11 kl. 13:49, 14:33 og 16:26 | `c53df5b` (#143) | 1 (5: A–D på `de66640` og på nytt på `d25271a`, og én for «Følg en aksje» på `5862d1f`) | ingen overlevde | `S/spec-8-25-spill-av-omvisningen.md` |
| 10.10 Rikere KI-tekster: svarene 10.11 kl. 16:18 og 11.11 kl. 16:05, 17:21 og 19:30 | `e5268b3` (#145) | 1 (9: A–E på `2c2d5b1` og på nytt etter rettingene, F–H for tillegget og I for svaret kl. 19:30) | ingen overlevde | `S/spec-10-10-rikere-ki-tekster.md` |
| 8.26 «Vis meg rundt» spiller av siden, knappene øverst og funnene fra demoprøven: svarene 11.11 kl. 16:58–22:20 og 12.11 kl. 09:58, 10:16, 16:23 og 16:24 | `719e5f0` (#146) | 1 (26: én per del og tillegg, M13–M28) | ingen overlevde | `S/spec-8-26-vis-meg-rundt-spiller-av-siden.md` |
| 3.7 Snarveien spør før nettleseren, og KI-teksten på en ny PC: svarene 11.11 kl. 22:07 og 12.11 kl. 16:32, 16:41, 16:46 og 19:06, rettelsen fra rådet (tillegg 4) og svaret 13.11 kl. 10:18 | `b565ccd` (#148) | 1 (7: én per del og tillegg, og én for spørsmål 26) | ingen overlevde | `S/spec-3-7-snarveien-spoer-foer-nettleseren.md` |
| 10.11 «mest av bransjene med minst to aksjer» i teksten om børsdagen: svarene 12.11 kl. 19:06 og 13.11 kl. 10:18 | `0c22389` (#149) | 1 (1: grunnen for formen uten «av bransjene med minst to aksjer» tatt bort) | ingen overlevde | `S/spec-10-11-mest-av-bransjene-med-minst-to-aksjer.md` |
| 8.27 «Mine notater» i et panel fra en knapp øverst: svarene 11.11 kl. 21:09–21:20, 21:36 og 22:20, 12.11 kl. 10:16 og 13.11 kl. 10:18; hele settet lokalt og i CI (run 43470073941), etter gruppens svar 13.11 kl. 18:24 | `2a363ad` (#147) | 1 (9: A–E, ECH1 og ECH4 på `39548c04` 11.11, F for steget i omvisningen og G for raden 13.11) | ingen overlevde | `S/spec-8-27-mine-notater-i-panel.md` |
| 8.19 Neste henting i stripa øverst, med omvisningen: svarene 12.11 kl. 17:01, 17:31, 17:44, 20:04 og 20:42 og 13.11 kl. 10:18; hele settet i CI (run 43484368470), etter gruppens svar 13.11 kl. 18:24 | `4fa06fc` (#151) | 1 (2: grenen før kl. 22 i `neste_henting` og den eldste kursdagen i `kursdag_felles`) | ingen overlevde | `S/spec-8-19-neste-henting-i-stripa.md` |
| 8.28 «De 15 mest omsatte» som ferdig liste: svarene 12.11 kl. 20:04 og 20:06; hele settet lokalt før flettingen av main og i CI (run 43504332042), etter gruppens svar 13.11 kl. 18:24 | `c8ad6f4` (#153) | 1 (1: lista fikk 16 aksjer, `MEST_OMSATTE_ANTALL + 1`) | ingen overlevde | `S/spec-8-28-de-15-mest-omsatte.md` |
| 9.11 PRD-en etter tilbakemeldingen fra faglærer: svarene 12.11 kl. 18:00, 20:04, 20:06, 20:09, 20:10, 20:21 og 20:40, og rettelsen fra rådet 13.11 (tillegg 8); hele settet i CI (run 43512687583), etter gruppens svar 13.11 kl. 18:24 | `ef80273` (#150) | 1 (3: «*Konsekvenser:*» fjernet fra FR-108, FR-108 med «ja» og FR-412 med «nei» i tabellen i §2) | ingen overlevde | `S/spec-9-11-prd-etter-tilbakemeldingen.md` |
| 8.29 «Din egen liste: kom i gang» som tavla, og investorknappen 44 px: svarene 13.11 kl. 10:32–10:54 og 10:59–11:02 og ønsket kl. 20:35 (tillegg 2); hele settet lokalt før flettingen av 8.27 og i CI (run 43524921914), etter gruppens svar 13.11 kl. 18:24 | `f98d979` (#154) | 1 (2, M1 og M2) | ingen overlevde | `S/spec-8-29-din-egen-liste-kom-i-gang.md` |
| 3.3k Bildene av appen i rekkefølgen fra knapperaden, mobilbildene i egen mappe og «Versjon 1 er ferdig.» nederst: svarene 12.11 kl. 16:23, 17:09, 20:06, 20:44 og 21:15 og 13.11 kl. 10:32–10:54; hele settet i CI (run 43557292773), etter gruppens svar 13.11 kl. 18:24 | `e8e226f` (#155) | 1 (1, M1) | ingen overlevde | `S/spec-3-3k-bildene-av-appen-i-readme.md` |
| 9.12 Rådordene i alle malene, taggene i CI og technology.md: svarene 12.11 kl. 20:04, 20:06 og 20:44 (tillegg 7); hele settet i CI (run 43560865780), etter gruppens svar 13.11 kl. 18:24 | `e537345` (#152) | 1 (1: «Du bør kjøpe aksjene med gul ramme.» i `boersometer.html`) | ingen overlevde | `S/spec-9-12-raadordene-i-alle-malene.md` |
| 8.30 De ledige rutene i plassstreken med nok kontrast: svarene 14.11 kl. 05:10–05:13 (tillegg 9 til 9.11); hele settet i CI (run 43565183283), etter gruppens svar 13.11 kl. 18:24 | `c1e8a1f` (#156) | 1 (1, M1: `--strek-2` tilbake for de ledige rutene) | ingen overlevde | `S/spec-8-30-plassstreken-kontrast.md` |
| 8.31 Stegkortene og styrken for én dag målt i nettleseren: tillegg 4 til 2.17, etter gruppens ønske 14.11 kl. 21:07; hele settet i CI (run 43649592034) | `167640b` (#159) | 1 (2, M1 og M2) | ingen overlevde | `S/spec-8-31-maalene-i-nettleseren.md` |
| 2.17 Signalet regnet i ettertid: svarene 14.11 kl. 05:41–05:49 og 21:07, tillegg 1 og 2; hele settet i CI (run 43636648065) | `1fafddc` (#157) | 1 (6, A–F) | ingen overlevde | `S/spec-2-17-signalet-regnet-i-ettertid.md` |
| 9.13 Dokumentrunden etter v1.1: tillegg 3 til 2.17, etter svarene 14.11 kl. 17:45 og 21:07; hele settet i CI (run 43644459699) | `5afabbc` (#158) | 1 (2, M1 og M2) | ingen overlevde | `S/spec-9-13-dokumentrunden-etter-v1-1.md` |
| 9.14 Kontrollrunden etter v1.1: svaret 15.11 kl. 23:36 og svarene 16.11 kl. 09:51; hele settet i CI (run 43850770160) | `19d37f8` (#160) | 0 | – bare dokumenter og avtrykkene i én test, og instruksjonen ba ikke om mutant | `S/spec-9-14-kontrollrunden-etter-v1-1.md` |
| 2.18 Setningen om KI-teksten for en dag i ettertid bare med KI på: svarene 16.11 kl. 09:51 og 11:20; hele settet i CI (run 43858445935) | `05bc46e` (#161) | 1 (1, malen før rettingen) | ingen overlevde | `S/spec-2-18-ki-setningen-i-ettertid.md` |
| 9.15 Meldingene etter v1.1 og det som ikke brukes: svarene 16.11 kl. 15:39 og 18:51; hele settet i CI (run 44060835062) | `9fea9fc` (#162) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-9-15-meldingene-og-det-som-ikke-brukes.md` |
| 9.16 Flere brukerreiser i PRD-en: svarene 16.11 kl. 20:22 og 17.11 kl. 12:32 og 12:39; hele settet i CI (run 44080174325) | `7d4a331` (#163) | 1 (1, sjekkortene med KI på) | ingen overlevde | `S/spec-9-16-flere-brukerreiser.md` |
| 9.17 En heuristisk evaluering av demoen: svarene 16.11 kl. 20:22 og 17.11 kl. 13:03–13:13; hele settet i CI (run 44087764478) | `fc70bdf` (#164) | 0 | – bare dokumenter og avtrykket for «Dokumentene» i én test, og ingen kode å prøve en mutant mot | `S/spec-9-17-heuristisk-evaluering.md` |
| 9.18 Rettingene før brukertest 2: svarene 17.11 kl. 13:03–13:33, 14:16 og 16:19; hele settet i CI (run 44123485449) | `9bf8769` (#165) | 11 (11, koden før hver retting og før ECH1 i gjennomgangen) | ingen overlevde | `S/spec-9-18-rettingene-foer-brukertest-2.md` |
| 9.19 Grensen for linja på smal skjerm og bildene av appen: svarene 17.11 kl. 16:19, 18:23 og 18:26; hele settet i CI (run 44168092781) | `fced670` (#166) | 3 (3, stilen før hver retting) | ingen overlevde | `S/spec-9-19-grensen-og-bildene.md` |
| 9.20 PRD-en mot faglærers rubrikk: svarene 17.11 kl. 12:29–13:40; hele settet i CI (run 44280715580) | `307109e` (#167) | 8 (8, feil satt inn for hånd i sporingsfila, svarbrevet og PRD-en) | ingen overlevde | `S/spec-9-20-prd-mot-rubrikken.md` |
| 9.21 Bildene av spørsmålet før sletting og lenken tilbake: svaret 17.11 kl. 22:18; hele settet i CI (run 44300672153) | `0c2ab7d` (#168) | 0 | – bare bilder, README-en og testene for bildene, og ingen kode å prøve en mutant mot | `S/spec-9-21-bildene-av-he2-og-he14.md` |
| 9.22 Morgensjekken uten falske alarmer, «51 børsdager» og ett navn på sletteknappen: svarene 18.11 kl. 11:42, 11:49, 16:01 og 21:27; hele settet i CI (run 44418120615) | `7480e72` (#169) | 6 (6, koden før hver retting) | ingen overlevde | `S/spec-9-22-morgensjekken-og-to-rettinger.md` |
| 9.23 «51 boersdager» i koden og norsk tid i morgensjekken: svaret 19.11 kl. 09:59; hele settet i CI (run 44507229045) | `3c7cbcf` (#170) | 3 (3, koden før hver retting) | ingen overlevde | `S/spec-9-23-boersdager-og-norsk-tid.md` |
| 2.10 Høy og lav lagres med kursene: svaret 19.11 kl. 13:51; hele settet i CI (run 44555722272) | `9286255` (#171) | 5 (M1–M5) | ingen overlevde | `S/spec-2-10-hoey-og-lav.md` |
| 2.19 Høy og lav mot sluttkursen: svaret 19.11 kl. 18:47; hele settet i CI (run 44593291667) | `690fea4` (#172) | 6 (M1–M6) | ingen overlevde | `S/spec-2-19-hoey-og-lav-mot-slutt.md` |
| 9.24 UX-dokumentene, DESIGN.md og EXPERIENCE.md: svarene 16.11 kl. 20:22 og 20.11 kl. 18:00; hele settet i CI (run 45037144698) | `737ea49` (#173) | 0 | – bare dokumenter og avtrykket for «Dokumentene» i én test, og ingen kode å prøve en mutant mot | `S/spec-9-24-ux-dokumentene.md` |
| 9.25 Svarene på E1, E2, E4, E5 og E6 i UX-dokumentene: svaret 22.11 kl. 18:23; hele settet i CI (run 45060734980) | `c019246` (#174) | 5 (5, koden før hver retting) | ingen overlevde | `S/spec-9-25-svarene-paa-ux-spoersmaalene.md` |
| 9.26 Skjermene i OSE Signal, ordnet etter epic og story: svaret 22.11 kl. 19:05; hele settet i CI (run 45082122376) | `16b74c3` (#175) | 3 (3, siden og bildene) | ingen overlevde | `S/spec-9-26-skjermene.md` |
| 9.27 Statusene i «Dine egne aksjer» og «Følg en aksje» regner dagen: svarene 23.11 kl. 14:49, 22:25 og 23:27; hele settet i CI (run 45287053341) | `93b26f5` (#176) | 2 (2, koden før hver retting) | ingen overlevde | `S/spec-9-27-statusene-regner-dagen.md` |
| 9.28 En egen aksje som er tatt inn uten kurser, står ikke som «Hentet»: svarene 23.11 kl. 23:27 og 24.11 kl. 12:57; hele settet i CI (run 45393142565) | `4c5bfca` (#177) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-9-28-tatt-inn-uten-kurser.md` |
| 2.21 En aksje som tas ut og inn igjen, får dagen den kom inn igjen: svaret 24.11 kl. 12:57; hele settet i CI (run 45405266824) | `e80d922` (#178) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-2-21-ut-og-inn-igjen.md` |
| 2.22 En egen kode når det eneste som mangler, er aksjer tatt inn etter kveldens henting: svaret 24.11 kl. 14:29; hele settet i CI (run 45423591264) | `3f96554` (#179) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-2-22-egen-kode-for-tatt-inn.md` |
| 2.25 Tester for kallene underveis, byttet med full liste og tidsfristen mot Ollama: G8, G10 og G14 i kodegjennomgangen av v1, svaret 26.11 kl. 22:22; hele settet i CI (run 46429969502) | `c1337a6` (#181) | 13 (13, reglene tatt ut av koden én om gangen) | ingen overlevde | `S/spec-2-25-tester-etter-kodegjennomgangen.md` |
| 10.14 Hentingen sender «Utenfor målingen» for egne aksjer: G12 i kodegjennomgangen av v1, svaret 30.11 kl. 20:34–20:40; hele settet i CI (run 46507052987) | `5eb7c70` (#186) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-10-14-utenfor-maalingen-i-hentingen.md` |
| 10.16 Teksten om én aksje består bare med formene, og promptversjon 7: erstatter 10.12, svarene 30.11 kl. 20:34–20:40 og 01.12 kl. 10:07; hele settet i CI (run 46653628697) | `7129a09` (#188) | 1 (4, koden før rettingen tre ganger og én mutant) | ingen overlevde | `S/spec-10-16-teksten-bestaar-bare-med-formene.md` |
| 9.29 Fem krav der dokumentene var uklare, og Docker i README-en: gruppens svar 01.12 kl. 22:14 og 02.12 kl. 01:19; hele settet i CI (run 46781342927) | `f157672` (#189) | 5 (dokumentene før rettingen, på `24c52099`, og README-en endret fire ganger uten å committe) | ingen overlevde | `S/spec-9-29-uklare-krav-og-docker-i-readme.md` |
| 9.30 Historien om designen kan finnes fra README-en: gruppens ønske 03.12 og svarene kl. 21:30 og 21:46; hele settet i CI (run 47202819050) | `cf5a699` (#190) | 1 (dokumentene før rettingen, på `73cbd4ef`) | ingen overlevde | `S/spec-9-30-historien-om-designen.md` |
| 9.31 README-en ryddes, så «Til faglærer» står øverst: gruppens svar 03.12 kl. 21:57 og 21:59 og 04.12 kl. 18:21; hele settet i CI (run 47386466454) | `5308b82` (#191) | 17 (README-en før rettingen, på `001726e0`, og README-en eller bildesiden endret seksten ganger uten å committe) | ingen overlevde | `S/spec-9-31-readme-ryddes.md` |
| 8.32 Halvfet skrift og strek forklares, og de to tabellene merker likt: gruppens svar 03.12 kl. 22:40 og 04.12 kl. 18:26; hele settet i CI (run 47392965535) | `cba8176` (#192) | 1 (koden før rettingen, på `fc53fba6`) | ingen overlevde | `S/spec-8-32-halvfet-og-strek.md` |
| 9.32 README-runden etter 9.31: gruppens svar 04.12 kl. 18:42–18:48 og 21:58; hele settet i CI (run 47533977674) | `e901ee8` (#193) | 15 (README-en med én endring uten commit, P1–P15) | ingen overlevde | `S/spec-9-32-readme-runden.md` |
| 9.33 Jobben for dobbeltklikket i CI tåler køen for macOS: gruppens svar 04.12 kl. 23:02 og 23:40; virkningen er ikke bevist; hele settet i CI (run 47446989826) | `373a569` (#194) | 1 (`tester.yml` før rettingen) | ingen overlevde | `S/spec-9-33-grensen-for-macos-jobben.md` |
| 8.33 Angre ved hver aksje som står som «Fjernes ved hentingen»: gruppens svar 05.12 kl. 15:40 og 21:55; hele settet i CI (run 47581973284) | `34fd1ce` (#195) | 2 (malen før rettingen, på `399c0c26`, og teksten i avvisningen før rettingen, på `a713600b`) | ingen overlevde | `S/spec-8-33-angre-ved-hver-som-fjernes.md` |
| 2.27 Hentingen retter bransjen til en egen aksje også når ingen ønsker venter: gruppens svar 06.12 kl. 19:10; hele settet i CI (run 47688877528) | `0df673b` (#197) | 1 (koden før rettingen, på `dc42ebbf`) | ingen overlevde | `S/spec-2-27-bransjen-rettes-uten-oensker.md` |
| 2.20 Lørdagsmålingen av de mest omsatte utenfor lista, med søndag som reserve: gruppens svar 06.12 kl. 11:22, 20:40 og 22:57; ikke prøvd på ekte før 12.12; hele settet i CI (run 47720068649) | `090d636` (#196) | 1 (koden før rettingen, på `cded207e`) | ingen overlevde | `S/spec-2-20-loerdagsmaalingen.md` |
| 8.34 En aksje som venter på henting, får en aksjeside, og tallene teller bare det som er målt: gruppens svar 05.12 kl. 15:10, 06.12 kl. 18:00, 22:52 og 23:56, og 07.12 kl. 01:25, 01:35 og 08:45; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 47801403209) | `bdb6897` (#198) | 3 (koden før rettingen, på `fc11d6fa`; telleren og nevneren før rettingen, på `8df41071`; og koden før rettingene etter svarene, på `483bbb30`) | ingen overlevde | `S/spec-8-34-aksjer-som-venter.md` |
| 8.36 Hoppene lander ved «Aksjene» med knappene synlige: gruppens svar 05.12 kl. 15:30 og 23:23, og 07.12 kl. 16:07 og 18:15; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 47910373460) | `688775b` (#200) | 1 (malene før rettingen, på `187370d8`) | ingen overlevde | `S/spec-8-36-hoppene.md` |
| 8.35 Demoen starter med 18 aksjer, alle med kurser: gruppens svar 07.12 kl. 01:12, 01:25, 08:45, 20:55, 21:00 og 23:17 og 08.12 kl. 11:00; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48038099256) | `570bfe7` (#201) | 3 (demoen før rettingen, på `3a71c4f0`; og to mutasjoner av byttet med full liste, i `folg.html` og `app.py`) | ingen overlevde | `S/spec-8-35-demoen-med-18-aksjer.md` |
| 8.37a Tenkt kjøp og salg tas bort, uten migrering: gruppens svar 05.12 kl. 23:24 (U145), 07.12 kl. 10:49 og 22:29, og 08.12 kl. 11:58; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48045034454) | `3a1da49` (#202) | 2 (koden før rettingen, på `2c397608`; og «Slett» fra «Alle» i Min liste med `vis` låst til `min-liste`) | ingen overlevde | `S/spec-8-37-ombyggingen-av-notatene.md` |
| 8.37b Notatkortet, med migreringen 0017: gruppens svar 07.12 kl. 10:49, 18:15 og 22:29, og 08.12 kl. 15:27, 15:45 og 16:02; prøvekjørt mot en midlertidig kopi av en kopi av basen, den ekte basen migreres først ved omstarten 09.12; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48084397823) | `38c69e6` (#203) | 2 (koden før rettingen, på `fafd31d8`; og nøkkelen i 0017 byttet til tidspunktet i stedet for datoen) | ingen overlevde | `S/spec-8-37-ombyggingen-av-notatene.md` |
| 8.41 Tilbake-lenken sier hvor man kom fra: gruppens svar 08.12 kl. 16:55, 17:44, 20:02 og 20:36; grensen for pytest-jobben i CI er 25 minutter; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48144251351) | `11bdff8` (#204) | 4 (koden før rettingen; `_folg_tilbake` som ser bort fra `fra` ved et bytte; «Velg en annen» tilbake til `/folg`; en håndskrevet `/aksje/`-lenke i `index.html`) | ingen overlevde | `S/spec-8-41-tilbake-lenken.md` |
| 8.37c Omvisningen, i to PR-er: gruppens svar 08.12 kl. 16:15, 16:55, 17:44, 21:43 og 22:20, og 09.12 kl. 01:35, 11:12, 11:20, 17:00 og 18:42; ingen migrering; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48280324850 for PR 1 og 48343568988 for PR 2) | `382d8b3` (#205), `737d151` (#206) | 4 (koden før byggingen, på `952f5695`; koden fra PR 1 før steg 22–29; koden før rettingene etter svaret 09.12 kl. 01:35 i PR 1, på `1e3055d4`; og i PR 2, på `58730d4a`) | ingen overlevde | `S/spec-8-37c-omvisningen.md` |
| 9.34 README-en etter prøven 07.12: gruppens svar 09.12 kl. 20:50, 21:08, 21:20, 21:56 og 22:47, og 10.12 kl. 11:40 (T1–T4 og spørsmål A og B) og 13:15 (PRD-sjekken punkt 5); bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48541289218) | `06d191a` (#207) | 9 (koden før KI-delen når modellen er klar; koden før BL6; skriptene før BL8; hjelpen og installasjonen før BL5; `Ki-MerkKlar` tatt bort fra veien der Ollama startes; sjekken av merket flyttet foran; ett ord endret i avsnittene til faglæreren; koden før T1; koden før T3) | ingen overlevde | `S/spec-9-34-readme-etter-proeven.md` |
| 8.38 De små tekstene, i fem PR-er: gruppens svar 09.12 kl. 19:32, 19:34, 19:40, 20:50, 21:10 og 22:47, og 10.12 kl. 00:05 (S1–S16), 11:40 (spørsmål 43–46), 13:15 (PRD-sjekken punkt 3 og 4), 13:18 (lest), 15:32 og 15:36; bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48577591672, 48586278516, 48590226581, 48603684771 og 48608623939) | `0d3b992` (#208), `f1bb0bc` (#209), `564e32f` (#210), `382bc7d` (#211), `d5fe800` (#212) | 8 (koden før hver av de fem PR-ene; koden før rettingene etter svaret 10.12 kl. 00:05; koden før svarene kl. 11:40 og 15:36; `prd.md` før PRD-sjekken punkt 3) | ingen overlevde | `S/spec-8-38-de-smaa-tekstene.md` |
| 8.39 Kursgrafen, graftittelen og Børsometeret: gruppens svar 10.12 kl. 19:10, 20:00, 21:30 og 22:35, og 11.12 kl. 11:30, 12:15, 13:45 og 14:25 (spørsmål 1–21, T1–T7); bildene i `docs/appen/` er ikke tatt på nytt; hele settet i CI (run 48807202651) | `1203048` (#214) | 4 (koden før byggingen; koden før rettingene etter gjennomgangen 11.12; steg 15 før boksen øverst; steg 15 før delingen i 15 og 16) | ingen overlevde | `S/spec-8-39-kursgrafen.md` |
| 8.42 Dag for dag, U144 og ordlista: gruppens svar 10.12 kl. 20:05, 11.12 kl. 11:20, 17:29–17:50 og 20:20, og 12.12 kl. 00:45 og 11:15 (spørsmål 1–42, tilleggene A–F, T1–T5); bildene i `docs/appen/` er ikke tatt på nytt (T3: én runde søndag); hele settet i CI (run 48962301899) | `7318194` (#215) | 5 (koden før byggingen; koden før svaret 11.12 kl. 11:20; koden før tilleggene; koden før svarene kl. 20:20; koden før rettingene etter gjennomgangen 11.12) | ingen overlevde | `S/spec-8-42-dag-for-dag-og-ordlista.md` |
| 8.43 Tre nivåer for omsetning på «Følg en aksje»: gruppens svar 11.12 kl. 12:15 og 12:18 (spørsmål 1–16) og 12.12 kl. 12:55 (TH1, BL11) og 16:30; bildene i `docs/appen/` er ikke tatt på nytt (bilderunden søndag); hele settet i CI (run 48981978927) | `e04ff90` (#217) | 2 (koden før byggingen; koden før rettingene etter gjennomgangen 12.12) | ingen overlevde | `S/spec-8-43-tre-nivaaer.md` |
| 8.51 KI venter på modellen: gruppens svar 14.12 kl. 01:52, 02:05, 02:07 og 10:50 (tekstene godkjent, T5 godtatt, T7 valg (c)); kjøringen mot en kopi av en kopi av basen 04:31 (18 besto, 0 stoppet, 0 feilet); bildene i `docs/appen/` er ikke tatt på nytt; hele settet lokalt (7752 av 8665 på `80e9f9c6` før lite minne stoppet det, resten på `8ae0f5fc`) og i CI (run 49258212925) | `6885490` (#220) | 7 (koden før hver av de sju testcommitene: `c946a3b0`, `86cfc440`, `54f4479f`, `9994b099`, `504f50a4`, `03fabfd0`, `7de3d19b`) | ingen overlevde | `S/spec-8-51-ki-venter-paa-modellen.md` |
| 8.48 Omvisningen i to deler: instruksjonen 13.12 kl. 23:47, gruppens svar 14.12 kl. 01:08 og 10:50 («Lukk» til høyre, «ja» fra før etter regelen fra 8.44, FR-109 beholdt, resten etter forslagene); bildene i `docs/appen/` er ikke tatt på nytt; storyens egne tester lokalt før main ble slått inn, hele settet i CI (run 49272752667) | `5bbccd5` (#221) | 9 (koden før hver av testcommitene `9a78a6a1`, `75ed1b8c`, `f1e6e01e`, `ef1340ee`, `8e0ccd9f`, `b0767bc2` og `ffd59872`; koden før svaret kl. 10:50 på spørsmål 11 og 10) | ingen overlevde | `S/spec-8-48-omvisningen-i-to-deler.md` |
| 8.46 Lista over Oslo Børs hentes, og søket viser treff fra starten først: gruppens svar 13.12 kl. 21:32 og 22:45 og 14.12 kl. 10:50 (T1 valg (b), lista under `data/db/boerslista/`, resten etter forslagene); bildene av «Følg en aksje» er ikke tatt på nytt (T16); storyens egne tester og de berørte testfilene lokalt, hele settet i CI (run 49295874286) | `e051fc1` (#223) | 15 (koden før de tretten testcommitene etter gjennomgangen, tatt 07:06–08:00, og koden før `add9d24f` (T1 b) og `2f2fe58e` (T5)) | ingen overlevde | `S/spec-8-46-boerslista-og-soeket.md` |
| 8.47 Installasjonen uten hjelp: gruppens svar 14.12 kl. 00:12, 00:13, 00:28, 01:08, 01:22, 01:47 og 02:05, tillegget kl. 01:44, svarene på T1, T2, T7 og T5 (dagsfila kl. 14:33) og ja kl. 18:35 etter installasjonstesten på en ny Windows-bruker (pausen på 15 sekunder og «ca. 8 minutter»); bildene i `docs/appen/` er ikke tatt på nytt; storyens egne tester og de berørte testfilene lokalt (22 filer på `b1630c70`), hele settet i CI (run 49352605978) | `8d95a9a` (#225) | 15 (koden før de tolv testcommitene i tabellen kl. 08:00 i `docs/ai-prompts/2026-12-14.md`, koden før testene for T1, T2, T7 og T5, kjørt samlet på `a280d199`, og koden før `ee2898f8` (T9) og `8498c2d8` (pausen)) | ingen overlevde | `S/spec-8-47-installasjonen-uten-hjelp.md` |
| 8.52 Knappene i månedsvalget står stille: gruppens svar 15.12 kl. 08:52 og 08:55; bare `stil.css`; avtrykkene i `test_docker.py` regnet ut på nytt uten nye bilder; storyens tester og testene for 8.42 og 8.2b lokalt, hele settet i CI | (#242) | 1 (koden før rettingen) | ingen overlevde | `S/spec-8-52-maanedsknappene.md` |
| 10.15 Et tomt svar eller et avslag stopper bare KI-teksten for den ene aksjen: G11 i kodegjennomgangen av v1, svarene 24.11 kl. 21:47 og 30.11 kl. 20:34–20:40; hele settet i CI (run 46504618802) | `37a725a` (#187) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-10-15-tomt-svar-gjelder-bare-den-ene-aksjen.md` |
| 2.24 Et delvis svar erstatter ikke et helt år med kurser: G6 i kodegjennomgangen av v1, svaret 30.11 kl. 20:34–20:40; hele settet i CI (run 46502443082) | `67d4e79` (#185) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-2-24-delvis-svar-erstatter-ikke-aaret.md` |
| 10.13 «Børsdagen kort fortalt» på en valgt dag bruker lista den dagen, og stjernen på en aksje som er tatt ut: G3 og G4 i kodegjennomgangen av v1, svaret 30.11 kl. 20:34–20:40; hele settet i CI (run 46499064373) | `7e1e2c5` (#183) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-10-13-boersdagen-kort-fortalt-paa-en-valgt-dag.md` |
| 2.23 `--les-inn` tar også egne aksjer: G5 i kodegjennomgangen av v1, svaret 26.11 kl. 22:22; hele settet i CI (run 46459864367) | `77e2d3c` (#184) | 1 (1, koden før rettingen) | ingen overlevde | `S/spec-2-23-les-inn-egne-aksjer.md` |
| 2.14 Eks.datoer føres inn for hånd: tabellen `eksdato` (`0016`), kommandoen og kontrollene, svaret 26.11 kl. 22:22; hele settet i CI (run 46443456645) | `7aae61e` (#180) | 0 (ny kode uten en feil som rettes) | ingen | `S/spec-2-14-eksdatoer.md` |
| 8.2a Seks funn fra prøven av demoen 24.10 | `e4d1ba4` (#93) | 1 (5, M1–M5) | – kjørt på `7ca19d9` 24.10 | `S/spec-8-2a-funn-fra-proeven-av-demoen.md` |
| 9.1 Kvalitetssikringen, oppdatering 17.10 | PR-en for 9.1; flettecommiten står under story 9.1 i `epics.md` | 1 (4, Q1–Q4) | Q3 og Q4 overlevde på grencommiten `af04741` og ble fanget etter rettingen i `70a22ef` | `S/spec-9-1-kvalitetssikringen-oppdateres.md` |
| 9.7 Linter og formatterer i CI | `faaa36c` (#62) | 1 (5, A1–A5) | – | `S/spec-9-7-linter-og-formatterer-i-ci.md` |
| 2.9b Søylene under hovedindeksen | `73098ed` (#63) | 1 (6, S1–S6) | – | `S/spec-2-9b-soeylene-under-hovedindeksen.md` |
| 2.9c Hovedindeksen i kursgrafen | `24849dd` (#64) | 1 (6, C1–C6) | – | `S/spec-2-9c-hovedindeksen-i-kursgrafen.md` |
| 9.8 Kopien `.agents/skills/` tas bort | `b5395e9` (#65) | 1 (8, S1–S8) | – S5 ble først ikke brukt, fordi erstatningen ikke traff, og ble fanget da den ble kjørt på nytt | `S/spec-9-8-agents-kopien-bort.md` |
| 2.28 Siste børsdag når appen åpnes, del 1 (flettet 23.12): svarene 20.12 kl. 21:29 og 23:00 og 22.12 kl. 11:55; hele settet lokalt i åtte deler 22.12 før rettingene av fire tester, ikke etter | `c8f47ec5` (#258) | 1 (koden på main, `46b65544`) | ingen overlevde; testene for bildet fra starten (`b7d94ced`) er ikke prøvd mot koden før `bbd0e508` | `S/spec-2-28-siste-boersdag-naar-appen-aapnes.md` |
| 4.5 Retningssetningen ferdig, dag-6 (flettet 26.12): gruppens svar 23.12 kl. 13:18, 13:26, 13:48, 18:20, 19:32, 21:32 og 21:36; hele settet lokalt i fire deler og `--dokumentene` 24.12 etter rebasen på `c8f47ec5`, med to feil i `test_skjermene_9_26.py` som er rettet 26.12 | `2df332d6` (#259) | 3 (koden på main, `c8f47ec5`; koden før regelen om ‹ ›; koden før rettingene etter gjennomgangen) | ingen overlevde | `S/spec-4-5-retningssetningen-ferdig.md` |
| 2.28b Siste børsdag når appen åpnes, del 2 (flettet 27.12): gruppens svar 23.12 kl. 21:42, 22:48 og 22:57 og 24.12 kl. 23:20; rebaset på `2df332d6` 26.12, og hele settet er kjørt i CI i PR-en | `ae41e851` (#260) | 3 (koden før del 2, `df0290c0`; stripa med `behov` og `behov_foer_kvelden` byttet; `kvotefil.les` uten sjekken av typene) | ingen overlevde | `S/spec-2-28b-kallene-og-tekstene.md` |
| 8.55 «Slett linja» med «Angre», og teksten over de ferdige listene (flettet 28.12): gruppens svar 28.12 kl. 12:20 og 14:58; lokalt bare testfilene som er endret, `tests/test_docker.py` og `--dokumentene`, hele settet i CI | `1407fee6` (#264) | 15 (M1–M15) | ingen overlevde | `S/spec-8-55-slett-linja-og-bunnteksten.md` |
| 8.56 De lave punktene (flettet 28.12): gruppens svar 27.12 kl. 11:34, 12:15, 19:35 og 20:17; rebaset på `ae41e851` 27.12; lokalt bare testfilene som er endret, `tests/test_docker.py` og `--dokumentene`, hele settet i CI | `c878e015` (#261) | 2 (promptavtrykket uten `setning_om_bedre`; `_skriv_reserve` som ikke lagrer) | ingen overlevde | `S/spec-8-56-lave-punkter.md` |
| 2.30 Målingen av omsetning på helligdager (flettet 28.12): gruppens svar 28.12 kl. 12:18; lokalt testfilene for målingen, `tests/test_docker.py` og `--dokumentene`, hele settet i CI | `3be9a348` (#263) | 1 (koden på main, `c57fdf08`) | ingen overlevde | `S/spec-2-30-maalingen-paa-helligdager.md` |
| 8.57 De små punktene (flettet 28.12): gruppens svar 28.12 kl. 12:22, 12:34, 13:01, 16:01 og 17:06; rebaset på `3be9a348` og så på `1407fee6` 28.12; lokalt hele `--dokumentene` før rebasen på `1407fee6`, og etter den bare `tests/test_docker.py`, de endrede testfilene og dokumenttestene som leser de endrede dokumentene, hele settet i CI | `a7cc1ca7` (#265) | 15 (én eller to for 619, 620, 665, 667, 689, 690, 691, 692, 694, 695, C4 og C5, og én for TH1 i gjennomgangen) | 1 i første prøve: setningen om kallene i demoen (C5); testen er strammet inn og fanger den nå | `S/spec-8-57-smaa-punkter.md` |
| 8.58 «Legg til i lista» for bransjelistene (flettet 28.12): gruppens svar 28.12 kl. 15:17; lokalt bare testfilene som er endret, `tests/test_docker.py` og `--dokumentene`, hele settet i CI; H2 er bygget etter rebasen på main med 8.55 | `d36c9742` (#266) | 6 (M1–M6 på `be850ab7`) | M6 overlevde og endrer ingenting; M1 overlevde først, og testen ble rettet i `15f25d7b` | `S/spec-8-58-legg-til-i-lista.md` |
| 8.59 De lave punktene etter 2.28, 2.30, 8.55 og 8.56 (flettet 29.12): gruppens svar 28.12 kl. 16:14 og meldingene 29.12 kl. 00:58 og 19:46; rebaset på `d36c9742` 29.12; lokalt `tests/test_docker.py`, de endrede testfilene, `tests/test_dobbeltklikk.py`, `tests/test_installasjonen_uten_hjelp_8_47.py`, `tests/test_ruff.py` og dokumenttestene som leser de endrede dokumentene, hele settet i CI | `67d0adbe` (#267) | 12 (701, 702, TH1, tidsgrensen i 686 og åtte for «Slett linja», «Angre» og teksten over listene) | ingen overlevde | `S/spec-8-59-lave-punkter.md` |
| 8.60 Tre rettinger på Børsometeret (flettet 30.12): gruppens svar 28.12 kl. 19:24 og meldingene 29.12 kl. 19:53, 20:38, 21:20, 22:26 og 22:37; rebaset på `67d0adbe` 29.12; lokalt de endrede testfilene, `tests/test_boersometeret_8_20b.py`, `tests/test_rettingene_8_39.py`, `tests/test_docker.py` og `--dokumentene`; bildene og avtrykkene er tatt på nytt 29.12; hele settet i CI | `93eacf57` (#268) | 12 (ti for E1–E5 og to for målingen i nettleseren) | ingen overlevde; målingen i nettleseren fanget først ikke linja uten rutenett og ble gjort strengere i `0d7eb09c` | `S/spec-8-60-boersometeret.md` |
| 8.61 Toppen av «Signalet dag for dag» (flettet 30.12): gruppens meldinger 30.12 kl. 13:18, 17:00, 17:16 og 17:36; lokalt de endrede testfilene, testene for omvisningen i nettleseren, `tests/test_docker.py`, `tests/test_skjermene_9_26.py`, `tests/test_raadordene_9_12.py` og dokumenttestene for de endrede dokumentene; bildene og avtrykkene er tatt på nytt 30.12; hele settet i CI | `4d5e54cb` (#271) | 6 | ingen overlevde | `S/spec-8-61-signalet-dag-for-dag.md` |
| 2.28c Siste børsdag når appen åpnes, del 3, vinduet og nattkjøringen (flettet 28.12, ført 31.12): gruppens svar 27.12 kl. 20:15, 20:24, 20:53, 21:12 og 22:47; hele settet i CI | `c57fdf08` (#262) | 0 (prøvene av låsen og av merkingen av datoen er bare nevnt i PR-en) | 1 overlevde: `$linjer.Count -eq 1` → `-ge 1` i `Dagen-Er-Ferdig` (TH3), rettet i 8.57 (`6cf3d479`) | `S/spec-2-28c-vinduet-og-nattkjoeringen.md`; PR #262 |
| 2.29 Lista over Oslo Børs hentes på nytt (flettet 20.12, ført 31.12): gruppens svar 19.12 kl. 19:40, 20:00 og 20:45 | `1cc18e5f` (#253) | 0 (ingen mutanter er ført) | – | `S/spec-2-29-hent-boerslista-paa-nytt.md` |
| 4.4 Ferdige setninger når feltet finnes, og en reservetekst (flettet 20.12, ført 31.12): gruppens svar 18.12 kl. 22:45 og 22:47 og 20.12 kl. 18:55, 19:06 og 21:00 | `515c0be4` (#252) | 0 (ingen mutanter er ført) | – | `S/spec-4-4-ferdige-setninger-naar-feltet-finnes.md` |
| 8.53 «De 18 mest omsatte», og linja om Min liste med setningen før lista (flettet 21.12, ført 31.12): gruppens svar 20.12 kl. 21:20, 21:23, 23:34 og 23:40 | `bad11e9d` (#255) | 0 (ingen egne mutanter er ført; 14 av de første 18 testene feilet mot koden på main) | – | `S/spec-8-53-de-18-mest-omsatte.md`; PR #255 |
| 8.54 Små rettinger fra `issues.md` etter 4.4 (flettet 21.12, ført 31.12): gruppens svar 20.12 kl. 21:26 og 21:57 og 21.12 kl. 17:51 og 18:03 | `8c1dc159` (#256) | 0 (ingen mutanter er ført) | – | `S/spec-8-54-smaa-rettinger.md` |

**Ingen story mangler.** Lista er satt sammen fra storyene med status `done`
eller `review` i `sprint-status.yaml` (21 storyer) og squash-commitene med
`(#NN)` i git-loggen. 9.3 og 9.4 har ingen rad: de er dokumentasjon og et
eksperiment uten kode i `src/`, og ingen mutanter er kjørt.

*Rettet 2026-10-17:* setningen gjaldt 03.10. Lista sluttet ved 2.5, 8.0, 9.0 og nettsperren. 27 rader kom til 17.10, én for hver spesifikasjon fra 2.2 til 10.3, også 3.4 (review) og 10.2a (in-progress). Tallene er hentet fra spesifikasjonene, og vedlegget har én linje per spesifikasjon for dem. `tests/test_kvalitetssikring.py` krever en egen rad for hver spesifikasjon med status `done`, så en spesifikasjon som settes til done uten rad, gjør testen rød.

**Åpne punkter i kildene** (regel 12):

- **1.4b:** spesifikasjonen fører tre mutanter, én per funksjon som leste
  `slutt` i stedet for `justert_slutt`. Refleksjonsloggen 25.09 sier «Seks
  mutanter». De tre andre er ikke navngitt noe sted.
- **8.0:** mutant 1–12 sto i planen som ble vist i chatten 30.09. Dagsfila
  sier ikke hva de var, så bare antallet står: 17 i alt (`33317df`).
  Spesifikasjonen sier «de tolv fra planen», mens `D/2026-09-30.md` sier «14
  fra planen».
- **2.5:** vedlegget teller 17 kjøringer, M1–M16 der M8 er delt i a og b.
  Utført-linjen i `D/2026-10-02.md` sier 16.
- **1.2, 1.4a, 1.4c, 1.5, 1.7, 1.9, 2.0, 2.1 og 2.1c:** kildene oppgir for
  mange av mutantene hvor mange tester som feilet, men ikke navnene. Det står i
  vedlegget.
- **2.0:** testene i vedlegget er de som var planlagt for hver mutant (Design
  Notes). Implementation Notes sier bare at alle ble fanget av testene for sitt
  kontrollpunkt.
- **2.5, triagen:** spesifikasjonen gir 10 rettet og 8 avvist, mens
  `D/2026-10-02.md` sier 11 rettet og 7 avvist.

*Lagt til 2026-10-17, fra radene som kom til:*

- **2.2:** spesifikasjonen har 18 mutanter (M1–M18). Utført-linja kl. 18:05 i `D/2026-10-03.md` sier «**Mutantene:** 17». M18 kom til før flettingen og er nevnt kl. 19:30. Triagen har 15 rader med 10 rettet i spesifikasjonen, og Rettet-linja i dagsfila sier 14 rader med 9 rettet. Raden «Rådet 03.10» kom til kl. 19:30.
- **2.2b:** spesifikasjonen sier ulikt med seg selv: lista under Verification har 11 mutanter, og tabellen i Implementation Notes har 15.
- **2.3:** dagsfila teller funn («26 funn. 18 er rettet …»), og spesifikasjonen teller rader (20 rader, 15 rettet). Begge kan stemme.
- **2.8a:** lista over avviste i `D/2026-10-17.md` nevner BH6 to ganger og ikke de to ECH-radene spesifikasjonen avviser. BH10 står i to rader i spesifikasjonen.
- **2.8b:** `D/2026-10-17.md` kl. 11:37 sier «Defer: BH7». Spesifikasjonen har BH7 som patch, med en Rettet-linje om at ruten var defer (kode 3, beslutningen kl. 11:58).
- **3.2:** dagsfila sier at fire overlevde først (C3, S8, S9 og S10). Spesifikasjonen sier i tillegg at `sitecustomize` overlevde i C7, og den første tabellen sier «8 av 8 drept» med S8, mens avsnittet etter gjennomgangen sier at S8 overlevde først.
- **3.3b, PR #54:** mutantene U1 og U2 står bare i `D/2026-10-16.md`, ikke i spesifikasjonen.
- **3.4, PR #26 og #27:** dagsfila sier 15 og 12 rettet. Spesifikasjonen har 14 og 11 rader med patch, og én rad hver med en annen rute (status satt til in-review, og en Rettet-linje).
- **3.4, PR #33:** spesifikasjonen har to mutanter, og `D/2026-10-12.md` har tre.
- **8.0b:** `D/2026-10-12.md` har to mutanter til ved flettingen, som spesifikasjonen ikke nevner.
- **8.0c:** spesifikasjonen sier «Alle 19 ble fanget», men tabellen har 20 rader for PR 1 og 25 i alt. M24 kom til kl. 16:42. For PR #36 sier `D/2026-10-13.md` «11 er rettet», og spesifikasjonen har 10 rader med patch.
- **10.2b:** spesifikasjonen og dagsfila sier begge 16 funn fra BH og 5 fra VG i første runde, men BH5 og VG5 står ikke i tabellen.
- **10.2c:** dagsfila sier at to ting ble utsatt, og spesifikasjonen har tre rader med defer.
- **10.3, PR #51:** spesifikasjonen sier «BH, 15 funn», men BH8 står ikke i tabellen for PR 2.

*Rettet 2026-11-16 (story 9.14):* raden for 10.2a over sier «Spesifikasjonen står in-progress». Statusen er satt til done i 9.14, fordi PR #48 er flettet og 10-2 er done.

### Mutanter som overlevde

Hver mutant som overlevde en stund, med hvordan den ble funnet, testen som
kom til, og commiten. «Funnet av gjennomgangen» betyr at en av lensene i
kodegjennomgangen viste at ingen test ville feilet.

| Story | Hva overlevde | Funnet av | Det som kom til | Commit |
|---|---|---|---|---|
| 1.5b | `BEGIN IMMEDIATE` → `BEGIN`: alle tester besto | mutantkjøringen og gjennomgangen | `TestToMigratorerOverlapper` i 2.1b, to tråder mot samme fil. Kjørt 50 ganger, besto alle, og mutanten feiler nå | `9aa6131` |
| 1.5b | `glob("*.sql")` i katalogvalget: besto på Windows | mutantkjøringen, prøvd på Linux i Docker samme kveld | Koden bruker `iterdir()` med `suffix.lower()`, og CI kjører på Linux | `ef1cca7` |
| 1.5b | LF-normaliseringen fjernet | mutantkjøringen | Ingen test: linjen var overflødig, fordi `read_text()` alt gjør CRLF om til LF, og ble fjernet | `ef1cca7` |
| 1.5b | `ROLLBACK` fjernet etter avvisning | gjennomgangen (VG1) | `assert not base.in_transaction` etter avvisningene, og tre tester fanger den | `ef1cca7` |
| 1.5b | `!=` → `<` i versjonskontrollen | gjennomgangen (2-BH2) | Test for en base som er nyere enn katalogen | `ef1cca7` |
| 1.5b | `TRANSAKSJONSORD = {"COMMIT"}` | gjennomgangen (BH5) | `test_alle_seks_transaksjonsordene_avvises`. Utfallet etterpå er ikke ført | `ef1cca7` |
| 1.5b | `siste_versjon` teller `.sql`-filer med `glob` | gjennomgangen (2-VG2) | `TestSisteVersjon` og testen for en katalog som ikke er i orden | `ef1cca7` |
| 1.6 | B8: sonevakten så bare på `tzinfo` | gjennomgangen (VG1) | Test for en sone uten forskyvning | `7dc8a48` |
| 1.6 | R5: ingen `ROLLBACK` i `skriv` | gjennomgangen (VG2) | Test der en midlertidig trigger stopper `INSERT` | `7dc8a48` |
| 1.6 | R3: `les` godtok et tidspunkt som dato | gjennomgangen (VG3) | Egen test for `les` | `7dc8a48` |
| 1.6 | R6: `styrke=True` ble avvist av summen, ikke av `bool`-kontrollen | gjennomgangen (VG4) | Testtilfellet fikk riktig sum | `7dc8a48` |
| 1.6 | `OverflowError` var ikke testet | gjennomgangen (VG4) | `10**400` testet. Utfallet etterpå er ikke ført | `7dc8a48` |
| 1.8 | En henting som snur rådataene på stedet | gjennomgangen (BH5, ECH1) | `copy.deepcopy` og en usortert serie i `test_raadataene_lagres_uendret` | `5c316e8` |
| 1.9 | `NOT IN` i kontrollen i versjon 2 | gjennomgangen (BH7) | `test_null_i_kursserie_stopper_migrasjonen` | `cfe2977` |
| 2.0 | `adjusted_close` fjernet fra `FELT`, og tekstkontrollen av `date` (to mutanter) | kodegjennomgangen av Epic 1 (B-VG1) | Ingen egen test: koden ble erstattet av `serie_fra_eodhd` i 1.8 (G1), der mutanten «egen regel» gir 30 feil | `5c316e8` |
| 2.0 | En `main` som skriver til en annen katalog | kodegjennomgangen av Epic 1 (B-VG2) | `test_main_skriver_fila_for_norsk_dato_uten_noekkel` i 2.1 (G12) | `27ae8e3` |
| 2.0 | `quote` eller `quote_plus` fjernet fra `_uten_noekkel` | kodegjennomgangen av Epic 1 (B-VG-a) | En nøkkel med mellomrom i 1.8 (G3), 1 feil per mutant | `5c316e8` |
| 2.1 | `hentet = oeyeblikk.isoformat()` | gjennomgangen (BH1) | Ny rad i matrisen med øyeblikket i Europe/Oslo | `27ae8e3` |

Fire tilfeller er ikke talt som overlevende, fordi kilden ikke viser at
mutanten ble kjørt før rettingen:

- **8.0, f-strengen i `_interesseforklaring` og aksen i grafen.**
  Gjennomgangen viste at ingen test ville fanget en tilbakeføring. Mutant 16
  og 17 ble laget etterpå og fanget (`S/spec-8-0-…`, triagerad 1 og 2).
- **2.5, `except BASEFEIL` i `skriv_vurderinger` (G11).** Gjennomgangen viste at
  ingen test lot basen feile etter kursene. To tester kom til, og M14–M16 ble
  laget etterpå og fanget (`S/spec-2-5-…`, triagerad BH3 og VG1).
- **2.1b, den andre `except BASEFEIL`.** Gjennomgangen (VG1) viste hullet, og
  to tester kom til. Mutantene ble fanget etter det (`S/spec-2-1b-…`, triage
  VG1).

### Forkastet

- **1.3, transaksjonsmutanten.** Første forsøk fjernet `BEGIN`, men beholdt
  `COMMIT`. 17 tester feilet på «no transaction is active», altså av feil
  grunn. Mutanten ble forkastet og laget på nytt som autocommit per setning,
  og den nye ble fanget av `test_to_rader_med_samme_dato_avvises[sqlite]`
  (`f4fada0`; arkitekturens memlogg, linje 77).
- **1.6, kontrollen av området 0–3.** Mutanten var ekvivalent: summen av tre
  sjekker er alltid 0–3. Kontrollen ble fjernet (`S/spec-1-6-…`, triage VG4).

## 4. Kontrollregning på ekte data

Testene bruker serier vi har skrevet selv. Noen ganger er koden i tillegg
kjørt på ekte øyeblikksbilder, og bare antall og utfall er ført. Skriptene og
resultatene ligger i `data/`, som aldri committes (regel 10 og 16).

| Dato | Story | Hva | Utfall | Kilde |
|---|---|---|---|---|
| 25.09 | 1.4b | Oversikten, de 15 detaljene og HTML for 16 sider, på et låst øyeblikksbilde, før og etter endringen | 15 av 15 rader, 15 av 15 detaljer og 16 av 16 sider like | commitmeldingen til `c5efd05`; `docs/reflection-log.md`, 25.09 |
| 25.09 | 1.4c | Samme øyeblikksbilde og samme kontroll | Etter rettingene og uten tidsstemplene: 15 av 15 rader og detaljer, og 15 av 16 sider like. Den ene forskjellen var CSS-regelen for radens tidsstempel | `S/spec-1-4c-…`, linje 94–97 |
| 25.09 | 1.5 | Samme kontroll, med skriptet uendret (sha256 ført før og etter) | 15 av 15, 15 av 15 og 16 av 16 like, også tidsstemplene | `S/spec-1-5-…`, linje 87–91 |
| 29.09 | 2.1b | Et ekte øyeblikksbilde lest inn i en midlertidig base | 15 serier, 250 rader per symbol, 0 vurderinger | `S/spec-2-1b-…`, linje 146 |
| 29.09 | – | Tre rådatafiler flyttet til `data/raa/` | sha256 lik før og etter for alle tre, seriene like for 15 av 15 | `D/2026-09-29.md` |
| 29.09 | – | Den første ekte hentingen, etterkontroll | 15 kall, 250 rader per symbol, `hentet` lik fila for 15 av 15 | `D/2026-09-29.md`, kl. 22:26 |
| 29.09 | – | Basen sammenlignet med øyeblikksbildet den kom fra | Først 0 av 15 like: fila har noen hele kurser som heltall. Som `Kursrad` 15 av 15 like, og ingen verdi avvek | `D/2026-09-29.md`, kl. 22:32; `docs/reflection-log.md` |
| 30.09 | – | Daglig henting, etterkontroll | Serien byttet ut, ikke skjøtt på (AD-5): samme radtall, første dato flyttet én dag. Ingen kopi av basen er nevnt | `D/2026-09-30.md` |
| 01.10 | – | Daglig henting, etterkontroll | Kopi av basen tatt, uten ført sha256. Byttet ut, ikke skjøtt på, kontrollert mot kopien | `D/2026-10-01.md` |
| 01.10 | 2.1c | Signalet før og etter, på et ekte øyeblikksbilde | Styrke, retning og de tre verdiene like for alle 15. Bare teksten for interesse ulik, som ventet | `S/spec-2-1c-…`, linje 107 |
| 02.10 | 2.5 | `vurder()` på et ekte øyeblikksbilde, uten nett og uten basen | 15 av 15 gir en `Vurdering`, ingen gir en grunn | `S/spec-2-5-…`, Implementation Notes |
| 02.10 | – | Den første hentingen med vurderinger, etterkontroll | Kopi med samme sha256 som basen. Byttet ut, ikke skjøtt på. 15 vurderinger lest tilbake med `SqliteVurderingslager.les`, ingen med grunn | `D/2026-10-02.md`, kl. 22:37 |
| 2.13b | «Kall fra bonuskvoten» som forskjellen fra starten (`bonus - etter[2]`): testen der noe annet bruker bonuskvoten, ga samme tall | mutantkjøringen for BH3 | `test_kallene_fra_bonusen_telles_uten_det_andre_bruker_mellom_kallene`, der noe annet bruker 5 mellom to kall | `39c89eb` |

Kontrollregningen fanger ikke alt. I 1.4b ble tilfellet med en `hentet` som
ikke kan leses, funnet av gjennomgangen og ikke av kontrollregningen
(`docs/reflection-log.md`, 25.09).

## 5. Kodegjennomganger og kontroller

### Gjennomgangen av hver story

Hver story med spesifikasjon ble gjennomgått før flettingen med Blind Hunter,
Edge Case Hunter og Verification Gap, og noen også med Acceptance Auditor.
Det gjelder fra 1.4a. Funnene står i «Review Triage Log» i spesifikasjonen, med dom og rute for hvert
funn. Antall rader i loggen:

| Story | Rader | Rettet | Avvist | Utsatt |
|---|---:|---:|---:|---:|
| 1.4a | 13 | 3 | 9 | 1 |
| 1.4b | 11 | 5 | 6 | – |
| 1.4c | 12 | 3 | 8 | 1 |
| 1.5 | 13 | 3 | 9 | 1 |
| 1.5b, del 1 | 25 | 14 | 6 | 5 |
| 1.5b, del 2 | 22 | 21 | 1 | – |
| 1.6 | 41 | 24 | 10 | – |
| 1.7 | 16 | 10 | 6 | – |
| 1.8 | 13 | 8 | 5 | – |
| 1.9 | 15 | 10 | 5 | 1 |
| 2.0 | 26 | 24 | 2 | – |
| 2.1 | 13 | 5 | 8 | – |
| 2.1b | 20 | 9 | 11 | – |
| 2.1c | 15 | 8 | 7 | – |
| 2.5 | 18 | 10 | 8 | – |
| 8.0 | 17 | 9 | 7 | 1 |
| 9.0 | 11 | 4 | 7 | – |
| 2.2 | 15 | 10 | 3 | 2 |
| 2.2b | 18 | 9 | 8 | 1 |
| 2.3 | 20 | 15 | – | 5 |
| 2.3, kl. 21 | 13 | 8 | 5 | – |
| 2.3, kl. 22 | 19 | 12 | 6 | – |
| 2.3b | 21 | 16 | 4 | 1 |
| 2.7a | 19 | 10 | 9 | – |
| 2.8a | 19 | 8 | 8 | 2 |
| 2.8b, del 1 | 18 | 10 | 8 | – |
| 2.8b, kode 3 | 15 | 5 | 10 | – |
| 2.9 | 20 | 8 | 12 | – |
| 3.1 | 17 | 15 | 1 | 1 |
| 3.2 | 16 | 9 | 7 | – |
| 3.2b | 16 | 8 | 8 | – |
| 3.3 | 13 | 10 | 2 | 1 |
| 3.3b, PR #53 | 22 | 16 | 5 | 1 |
| 3.3b, PR #54 | 12 | 5 | 6 | 1 |
| 3.3c | 27 | 17 | 8 | 2 |
| 3.3d | 21 | 15 | 5 | 1 |
| 3.3e | 22 | 15 | 7 | 0 |
| 3.3f | 22 | 6 | 15 | 1 |
| 3.3g | 29 | 13 | 16 | – |
| 3.3h | 25 | 20 | 4 | – |
| 3.4, PR #26 | 21 | 14 | 5 | 1 |
| 3.4, PR #27 | 22 | 12 | 8 | 2 |
| 3.4, PR #30, første runde | 29 | 25 | 4 | – |
| 3.4, PR #30, kort form | 26 | 21 | 5 | – |
| 3.4, PR #30, helhetlig form | 24 | 19 | 5 | – |
| 3.4, PR #30, rekkefølgen | 11 | 10 | 1 | – |
| 3.4, alle 10 | 16 | 9 | 7 | – |
| 3.4b | 24 | 13 | 9 | 2 |
| 4.0 | 21 | 14 | 6 | 1 |
| 4.2 | 22 | 19 | 2 | 1 |
| 4.3 | 16 | 13 | 1 | 2 |
| 8.0b | 23 | 12 | 10 | 1 |
| 8.0c, PR #35 | 32 | 17 | 9 | 5 |
| 8.0c, PR #36 | 16 | 10 | 3 | 2 |
| 8.0d, PR 1 | 17 | 9 | 6 | 2 |
| 8.0d, PR 2 | 20 | 14 | 4 | 2 |
| 8.0d, PR 2b | 9 | 3 | 4 | 2 |
| 8.0d, PR 3 | 26 | 7 | 14 | 2 |
| 8.0d, svarene 15.10 | 14 | 5 | 7 | – |
| 8.0e, PR 1 | 13 | 7 | 6 | – |
| 8.0e, PR 2 | 11 | 4 | 7 | – |
| 8.3 | 33 | 20 | 13 | – |
| 8.15 | 19 | 11 | 7 | 1 |
| 8.15b | 26 | 11 | 15 | – |
| 8.16 | 29 | 15 | 13 | 1 |
| 8.16b | 20 | 5 | 14 | 1 |
| 10.1 | 15 | 13 | 2 | – |
| 10.2a | 25 | 20 | 4 | 1 |
| 10.2b, første runde | 24 | 20 | 2 | – |
| 10.2b, svar c | 19 | 13 | 6 | – |
| 10.2c | 17 | 8 | 4 | 3 |
| 10.2d | 23 | 17 | 6 | – |
| 10.2e, første gjennomgang 24.10 | 20 | 7 | 3 | 10 |
| 10.2e, rettingen 24.10 | 25 | 18 | 2 | 5 |
| 10.2e, natt til 25.10 | 25 | 15 | 6 | 4 |
| 10.2e, 25.10 kl. 11 | 30 | 13 | 4 | 13 |
| 10.2e, 25.10 kl. 13 | 11 | 6 | 2 | 3 |
| 10.2f, 25.10 kl. 19:30 | 17 | 10 | 5 | 2 |
| 10.2g, 25.10 kl. 20:37 | 15 | 9 | 3 | 3 |
| 10.2h, 25.10 kl. 21:54 | 15 | 10 | 0 | 5 |
| 10.3, PR #50 | 21 | 13 | 8 | – |
| 10.3, PR #51 | 13 | 9 | 2 | 2 |
| 10.5 | 25 | 16 | 4 | – |
| 2.7b | 38 | 30 | 3 | – |
| 10.7 | 26 | 22 | 2 | – |
| 10.7b | 13 | 8 | 3 | – |
| 3.3i | 20 | 15 | 1 | – |
| 3.3j | 13 | 7 | 1 | – |
| 3.4c | 11 | 6 | 1 | – |
| 2.3c | 18 | 13 | – | – |
| 8.6, to gjennomganger 23.10 | 36 | 24 | 12 | – |
| 3.4d, gjennomgangene 22.10 og 23.10 | 27 | 15 | 12 | – |
| 3.4e, to gjennomganger 23.10 | 36 | 22 | 13 | 1 |
| 3.5a, gjennomgangene 23.10 og 24.10 | 48 | 34 | 14 | – |
| 3.5d | 24 | 15 | 8 | 1 |
| 3.5f | 23 | 13 | 9 | 1 |
| 3.5e | 10 | 8 | – | 2 |
| 2.3d | 30 | 16 | 9 | 5 |
| 3.5g, to gjennomganger 27.10 og 28.10 | 36 | 18 | 14 | 4 |
| 3.5h, gjennomgangen 30.10 | 15 | 10 | 2 | 3 |
| 2.13, to gjennomganger 28.10 og 29.10 | 56 | 29 | 9 | 8 |
| 8.17a, tre gjennomganger 30.10 | 66 | 39 | 13 | 10 |
| 8.17b, gjennomgangen 03.11 | 26 | 9 | 5 | 10 |
| 8.6b, gjennomgangene 26.10 | 37 | 21 | 13 | 3 |
| 8.0f, gjennomgangen 26.10 | 25 | 22 | 3 | – |
| 8.2b, gjennomgangene 04.11 kl. 01:16 og 11:15 | 45 | 31 | 13 | 1 |
| 8.2b, gjennomgangen av rettingen 04.11 | 15 | 5 | 9 | 1 |
| 8.2b, gjennomgangen 05.11 av svarene kl. 20:53 og 20:56 | 22 | 14 | 8 | – |
| 8.2b, gjennomgangen 05.11 av svar 1 kl. 09:34 | 16 | 9 | 7 | – |
| 8.2b, designforslaget: gjennomgangen 05.11 kl. 13:30 av svarene 04.11 kl. 22:23 | 19 | 11 | 5 | 3 |
| 8.2b, designforslaget: gjennomgangen 05.11 av svarene kl. 14:29 | 22 | 12 | 4 | 6 |
| 2.3d, tidlig stopp: gjennomgangen 05.11 kl. 20:11 | 19 | 8 | 1 | 10 |
| 10.2i, promptversjon 4: gjennomgangen 05.11 | 19 | 5 | – | 14 |
| 10.2i, promptversjon 4: gjennomgangen 06.11 av svarene kl. 19:13 og 23:36 | 19 | 12 | 1 | 6 |
| 10.2i, promptversjon 4: gjennomgangen 06.11 av svaret kl. 09:55 | 13 | 5 | 1 | 7 |
| 10.2i, promptversjon 4: gjennomgangen 06.11 av svarene kl. 11:15 | 16 | 4 | 3 | 9 |
| 8.2c, gjennomgangen 06.11 | 17 | 13 | 1 | 3 |
| 10.9, gjennomgangen 07.11 | 36 | 30 | 3 | 3 |
| 2.16, gjennomgangen 07.11 (BH1 og ECH1 avvist med gruppens svar kl. 15:34, VG6 rettet ved flettingen) | 29 | 22 | 6 | 1 |
| 8.20, gjennomgangen av 8.20a 07.11 (BH9 avvist der og rettet i 8.20b) | 22 | 12 | 10 | – |
| 8.20, gjennomgangen av 8.20b 07.11 (BH9 lukket med gruppens svar kl. 20:01) | 26 | 17 | 9 | – |
| 3.4h, gjennomgangen 07.11 (BH1, BH12 og ECH3 falske, talt som avvist) | 23 | 9 | 11 | 3 |
| 3.5i, gjennomgangen 08.11 (24 funn i 20 rader; BH1 avvist med gruppens svar kl. 12:57, VG2 rettet i kommentaren og VG3 utsatt) | 20 | 7 | 12 | 1 |
| 3.6, gjennomgangene 11.11 (36 og 16 funn, telt per funn; BH2 og ECH4 rettet etter gruppens svar kl. 13:47; de lave som ikke er rettet, talt som utsatt) | 52 | 28 | 0 | 24 |
| 10.6, gjennomgangen 08.11 (36 funn, telt per funn; BH9 avvist, BH7/ECH11, ECH9, ECH14, VG10 og VG11 ført som åpne punkter) | 36 | 29 | 1 | 6 |
| 2.11, gjennomgangen 08.11 (30 funn, telt per funn; BH3, ECH3, VG3 og ECH6 lukket med gruppens svar kl. 21:35, talt som avvist, og BH3, ECH3 og VG3 delvis rettet) | 30 | 19 | 4 | 7 |
| 8.8, gjennomgangen 08.11 (34 funn, 33 i triagen, telt per funn; ECH9 står ikke i spesifikasjonen) | 33 | 20 | 0 | 13 |
| 2.12, gjennomgangen 08.11 (34 funn, telt per funn; BH6 og ECH5 lukket med gruppens svar kl. 21:35, talt som avvist; BH7 står både som rettet og ført og er talt som rettet) | 34 | 26 | 2 | 6 |
| 8.10, gjennomgangen 08.11 (23 funn, telt per funn; BH2, BH3 og BH4 delvis rettet og ført, godtatt med gruppens svar kl. 22:53, talt som utsatt) | 23 | 19 | 0 | 4 |
| 8.10b, gjennomgangen 08.11 (19 funn, 18 i triagen, telt per funn; ECH5 står ikke i spesifikasjonen, og BH3 og ECH3 ble rettet 09.11) | 18 | 10 | 0 | 8 |
| 8.11, gjennomgangen 08.11 (37 funn, telt per funn; BH1, BH2 og BH5 ikke reelle, talt som avvist; BH11, VG6 og VG10 rettet etter triagen) | 37 | 18 | 3 | 16 |
| 8.11b, gjennomgangen 09.11 (16 funn, telt per funn; ECH2 og BH2 lukket med gruppens svar kl. 10:23 og BH7 ikke reelt, talt som avvist) | 16 | 9 | 3 | 4 |
| 8.11c, gjennomgangen 09.11 (21 funn, telt per funn; BH3 lukket med gruppens svar kl. 17:37 og BH2 ikke reelt, talt som avvist) | 21 | 14 | 2 | 5 |
| 9.10, gjennomgangen 09.11 (17 funn, telt per funn; BH1–BH4 ikke reelle, talt som avvist; ECH1 rettet ved å ta del A ut, med BH5 og VG2) | 17 | 10 | 4 | 3 |
| 9.9, gjennomgangen 09.11 (23 funn, telt per funn) | 23 | 14 | 0 | 9 |
| 2.4, gjennomgangene 09.11 og 10.11 (21 og 28 funn, telt per funn; ECH1 var høy og er rettet; BH2 og ECH7 lukket med gruppens svar 10.11 kl. 17:43, talt som utsatt) | 49 | 30 | 4 | 15 |
| 2.6 og 8.14, gjennomgangen 09.11 (23 funn, telt per funn; BH2 og BH3 ikke reelle, talt som avvist; VG6 talt som rettet) | 23 | 12 | 2 | 9 |
| 8.7, gjennomgangen 09.11 (23 funn, telt per funn; BH8 ikke reelt, talt som avvist) | 23 | 15 | 1 | 7 |
| 8.9, gjennomgangen 09.11 (21 funn, telt per funn; BH5 ikke reelt, talt som avvist; BH1 og BH4 lukket med gruppens svar 10.11 kl. 11:52, talt som utsatt) | 21 | 11 | 1 | 9 |
| 2.13b, gjennomgangen 10.11 (18 funn, telt per funn; ECH1, ECH2 og ECH3 lukket med gruppens svar kl. 17:42; ECH3, BH2, ECH4, ECH5, BH7 og VG4 ført, talt som utsatt) | 18 | 12 | 0 | 6 |
| 8.21, gjennomgangene 10.11 (26 og 28 funn, telt per funn; BH1, BH2, BH5, BH12, BH4, BH11 og ECH7 ikke reelle, talt som avvist; BH6, ECH4 og ECH6 i første runde og ECH4, ECH5 og ECH6 i andre ført, talt som utsatt) | 54 | 41 | 7 | 6 |
| 8.24, gjennomgangen 11.11 (22 funn, telt per funn; BH1, BH3 og BH9 ikke reelle, talt som avvist; ECH2, BH6, ECH6, VG4, VG6, BH8 og BH10 ført, talt som utsatt) | 22 | 12 | 3 | 7 |
| 8.23, gjennomgangen 10.11 (40 funn, telt per funn; VG1 høy og rettet; BH4 og BH5 ikke reelle, talt som avvist; BH6 og ECH10 talt som rettet) | 40 | 26 | 2 | 12 |
| 8.22, gjennomgangene 10.11 og 11.11 (36, 11, 38 og 25 funn, slått sammen til 69 rader i triagen; ECH5 lukket med gruppens svar 11.11 kl. 14:29 etter målingen, talt som utsatt; VG2 i tillegg 4 rettet etter svaret) | 69 | 49 | 6 | 14 |
| 8.25, gjennomgangene 11.11 (31, 8 og 21 funn, telt per funn; VG6, BH13 og BH1, BH2, BH6, BH8 og BH9 i tredje runde ikke reelle, talt som avvist; de førte talt som utsatt, ECH4 i tredje runde også) | 60 | 37 | 7 | 16 |
| 10.10, gjennomgangene 11.11 (24, 17, 4 og 2 funn, telt per funn; BH4 i første runde og BH1 i tillegget avvist; BH2 i tillegget, spørsmål 13, og funnene som står, talt som utsatt) | 47 | 38 | 2 | 7 |
| 8.26, gjennomgangene 11.11 og 12.11 (35, 30, 30 og 36 funn, telt per funn i triagen; i runden for tilleggene 10 og 12 står VG3–VG6 ikke i triagen, så den har 26; VG1 i første runde godtatt som bygget, talt som utsatt; ECH2, BH3 og VG2 for tilleggene 6 og 8 rettet i del 14, talt som rettet; de førte talt som utsatt) | 127 | 60 | 11 | 56 |
| 3.7, gjennomgangen 12.11 (18, 15 og 15 funn, telt per funn; de lave som ikke er rettet, talt som utsatt; ECH3, ECH4, ECH5 og ECH13 rettet før svaret og lukket med svaret kl. 19:06) | 48 | 36 | 0 | 12 |
| 10.11, gjennomgangen 12.11 (8, 6 og 7 funn, telt per funn; ECH3 og ECH5 lukket med svaret kl. 19:06 og de lave som står, talt som utsatt) | 21 | 15 | 0 | 6 |
| 8.27, gjennomgangen 11.11 (15, 11 og 10 funn, telt per funn; BH15 og ECH2 lukket med svaret 12.11 kl. 10:16 og de lave som ikke er rettet, talt som utsatt) | 36 | 24 | 0 | 12 |
| 8.19, gjennomgangen 12.11 (Edge Case Hunter, 8 funn; ECH1 og ECH2 bygget med spørsmål 10 og lukket med svaret kl. 20:42, og de lave som står, talt som utsatt) | 8 | 4 | 0 | 4 |
| 8.28, gjennomgangen 12.11 (Edge Case Hunter, 3 funn; ECH1 rettet, ECH2 og ECH3 lave som står, talt som utsatt) | 3 | 1 | 0 | 2 |
| 9.11, gjennomgangene 12.11 (27, 8, 13 og 12 funn fra Blind Hunter, Edge Case Hunter og Verification Gap i to deler, og 10 fra Blind Hunter i språkrunden, telt per funn; BH7 i språkrunden uten endring, talt som avvist; spørsmålene lukket med svarene kl. 20:04 og 20:06 og de lave som står, talt som utsatt) | 70 | 58 | 1 | 11 |
| 8.29, gjennomgangene 13.11 (21 og 15 funn, telt per funn; VG8 og VG4 delvis rettet, talt som rettet; ECH3 utsatt, spørsmål 7, og ECH2 i tillegg 2 utsatt, spørsmål 9) | 36 | 31 | 3 | 2 |
| 3.3k, gjennomgangen 14.11 (Edge Case Hunter, 5 funn; ECH1 middels og ECH2–ECH4 lave rettet, ECH5 lav som står, talt som utsatt) | 5 | 4 | 0 | 1 |
| 9.12, uten gjennomgang med Hunter-leserne (tillegg 2 ba ikke om en); testen fant «følges med» fra 8.28 i CI 13.11 (run 43519071873), skrevet om i `a2ae3884` uten nye unntak, talt som rettet | 1 | 1 | 0 | 0 |
| 8.30, gjennomgangen 14.11 (Edge Case Hunter, 3 lave funn, alle rettet i `af986b9b`) | 3 | 3 | 0 | 0 |
| 8.31, gjennomgangen 14.11 (Edge Case Hunter, 3 middels og 5 lave funn, alle rettet før commit) | 8 | 8 | 0 | 0 |
| 2.17, gjennomgangen 14.11 (Blind Hunter, Edge Case Hunter og Verification Gap; VG1 høy og de middels rettet i `0ff7d1cd`, BH1 lukket med svaret kl. 21:07, de 8 som står er begrunnet i spesifikasjonen) | 30 | 22 | 8 | 0 |
| 9.13, gjennomgangen 14.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; de seks på middels og tolv lave rettet, E2 og E3 står med grunn i spesifikasjonen, talt som avvist) | 20 | 18 | 2 | 0 |
| 9.14, gjennomgangen 16.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; VG1 høy, VG2 og ECH3 middels og de 11 lave rettet i `aec37c87` og `e3bfab0b`) | 14 | 14 | 0 | 0 |
| 2.18, gjennomgangen 16.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; 9 lave, 8 rettet i `cb21c7d2`, BH3 står med grunn i spesifikasjonen, talt som avvist) | 9 | 8 | 1 | 0 |
| 9.15, gjennomgangen 16.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1 middels og fem lave rettet i `d2f3f5e3` og `82f97c58`; ECH3 og VG4 står med grunn, og BH1 middels står etter gruppens svar 16.11 kl. 18:51, talt som avvist) | 9 | 6 | 3 | 0 |
| 9.16, gjennomgangen 17.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1–ECH3, VG1 og VG2 middels og tolv lave rettet, BH1 middels besvart 17.11 kl. 12:32 med SM-10 og SM-11, talt som rettet; sju lave står med grunn, talt som avvist) | 24 | 17 | 7 | 0 |
| 9.17, gjennomgangen 17.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1 og VG1 middels og 15 lave rettet, BH4 og VG2 står med grunn, talt som avvist) | 19 | 17 | 2 | 0 |
| 9.18, gjennomgangen 17.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1 og VG2 middels og sju lave rettet; VG1 middels besvart 17.11 kl. 16:19 med en egen story for bildene, talt som utsatt; seks lave står med grunn, talt som avvist) | 16 | 9 | 6 | 1 |
| 9.19, gjennomgangen 17.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; BH1, ECH1 og BH2 middels og ti lave rettet, VG2 og VG3 står med grunn, talt som avvist) | 15 | 13 | 2 | 0 |
| 9.20, gjennomgangen 17.11–18.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; BH1–BH5 og VG1 middels og 15 lave rettet, BH6 og VG2 står med grunn, talt som avvist) | 23 | 21 | 2 | 0 |
| 9.21, gjennomgangen 18.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1 middels og seks lave rettet, ECH3, ECH4 og VG1 står med grunn, talt som avvist) | 10 | 7 | 3 | 0 |
| 9.22, gjennomgangen 18.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1 og ECH2 middels og åtte lave rettet, ECH5 står med grunn, talt som avvist) | 11 | 10 | 1 | 0 |
| 9.23, gjennomgangen 19.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1–ECH3, VG2 og VG3 lave rettet, VG1 står med grunn, talt som avvist) | 6 | 5 | 1 | 0 |
| 2.10, gjennomgangen 19.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; BH1 og BH2 middels og ti lave rettet, BH6, ECH2 og ECH3 står med grunn, talt som avvist) | 15 | 12 | 3 | 0 |
| 2.19, gjennomgangen 19.11 (Blind Hunter, Edge Case Hunter og Verification Gap i én leser, bare med lesing; ECH1, VG1 og P1 lave rettet, ECH2 og VG2 står med grunn, talt som avvist) | 5 | 3 | 2 | 0 |
| 9.24, gjennomgangen 22.11 (Blind Hunter, Edge Case Hunter og Verification Gap for hvert dokument, fire lesere i parallell, bare med lesing, den siste også mot demoen; VGD1 høy og de 19 på middels rettet, BH10, BH16, BH19, BH20, BH22, BH26, BH27 og ECH9 lave står med grunn, talt som avvist) | 90 | 82 | 8 | 0 |
| 9.25, gjennomgangen 22.11 (Blind Hunter og Edge Case Hunter i én leser, Acceptance Auditor og Verification Gap i en annen, bare med lesing, den andre også mot demoen; BH1 middels og seks lave rettet, VG2 og ECH4 lave står med grunn, talt som avvist, og ECH1, ECH2, AA4 og ECH3 lave er spørsmål til gruppen, talt som utsatt) | 13 | 7 | 2 | 4 |
| 9.26, gjennomgangen 22.11 (tre lesere for tekstene mot bildene, kontrollen og demoen, og Blind Hunter og Edge Case Hunter i en fjerde for testene, README-en og spesifikasjonen, bare med lesing; de 19 på middels og 34 lave rettet, A14 og A16 lave står med grunn, talt som avvist) | 55 | 53 | 2 | 0 |
| 9.27, gjennomgangen 23.11 før svarene (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; ECH1, VG1 og AA1–AA3 middels og AA4 og AA5 lave rettet etter svarene kl. 22:25, seks andre lave rettet, og ECH2–ECH4, VG3, VG5 og VG6 lave står med grunn, talt som avvist) | 19 | 13 | 6 | 0 |
| 9.27, gjennomgangen 23.11 etter svarene (de samme fire rollene i én leser, bare med lesing og uten git; VG1 høy, VG2 middels og sju lave rettet, VG3, VG5, BH3 og ECH4 lave står med grunn, talt som avvist, og AA1 middels er flyttet til story 9.28, talt som utsatt) | 14 | 9 | 4 | 1 |
| 9.28, gjennomgangen 24.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; T1 høy, ECH2, AA1, VG1 og VG2 middels og fem lave rettet, ECH1 og AA2 middels rettet og lukket av svaret 24.11 kl. 12:57, seks lave står med grunn, talt som avvist, og ECH5 lav er flyttet til story 2.21, talt som utsatt) | 19 | 12 | 6 | 1 |
| 2.21, gjennomgangen 24.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; VG1 og AA1 høye og tre lave rettet, AA2 lav står som spørsmål 1, talt som utsatt, og ti lave står med grunn, talt som avvist) | 16 | 5 | 10 | 1 |
| 2.22, gjennomgangen 24.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; ECH1, ECH2, AA1, VG1 og VG2 middels og åtte lave rettet, og ni lave står med grunn, talt som avvist) | 22 | 13 | 9 | 0 |
| 2.25, gjennomgangen 30.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; BH1 og AA1 middels og sju lave rettet, og tre lave står med grunn, talt som avvist) | 12 | 9 | 3 | 0 |
| 10.14, gjennomgangen 30.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; AA1 og VG1 middels og tre lave rettet etter svarene, AA2 middels står etter gruppens svar som story 10.18, og fem lave står med grunn, talt som avvist) | 11 | 5 | 6 | 0 |
| 10.16, gjennomgangen 30.11–01.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; TH1, AK1, GT1 og GT2 middels og fire lave rettet, GT1 og GT2 etter gruppens svar 01.12 med promptversjon 7, og seks lave står med grunn, talt som avvist) | 14 | 8 | 6 | 0 |
| 10.16, gjennomgangen av promptversjon 7 og prøvekjøringen 01.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; GT1 middels og fjorten lave rettet, og AK1 og AK5 lave står som spørsmål 10 og 9, talt som utsatt; rapporten sa 16 funn, id-ene gir 17) | 17 | 15 | 0 | 2 |
| 10.16, den smale gjennomgangen av rettingene 01.12 (den samme leseren, bare med lesing; R-AK2 lav rettet, R-AK1 lav står som spørsmål 11, og R-GT1, R-GT2 og R-TH1 lave står til neste promptversjon, talt som utsatt) | 5 | 1 | 0 | 4 |
| 9.29, gjennomgangen 02.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; GT1 og GT2 høye, AK1, TH1, TH2 og TH3 middels og seks lave rettet, AK1 etter gruppens svar 02.12 kl. 01:19, og TH4 og resten av BL3 lave står med grunn, talt som avvist) | 14 | 12 | 2 | 0 |
| 9.29, den smale gjennomgangen av rettingene 02.12 (den samme leseren, bare med lesing; R-1, R-2 og R-3 lave rettet, og R-4 lav står, fordi gruppen valgte formen, talt som avvist) | 4 | 3 | 1 | 0 |
| 9.29, gjennomgangen av testendringen 02.12 (den samme leseren, bare med lesing; fem lave rettet, og T-AK1 lav står med grunn, talt som avvist) | 6 | 5 | 1 | 0 |
| 9.30, gjennomgangen 03.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; GT1 høy, TH1–TH4 middels og TH5 lav rettet, TH1 etter gruppens svar kl. 21:30, og BL1, AK1 og GT2 lave står med grunn, talt som avvist) | 9 | 6 | 3 | 0 |
| 9.30, den smale gjennomgangen av rettingene 03.12 (den samme leseren, bare med lesing; R-1 middels lukket av gruppens svar kl. 21:46, og R-2, R-3 og R-4 lave rettet) | 4 | 4 | 0 | 0 |
| 9.30, den siste kontrollen 03.12 (den samme leseren, bare med lesing; S-1 og S-2 lave rettet) | 2 | 2 | 0 | 0 |
| 9.31, gjennomgangen 04.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; TH1 middels rettet etter gruppens svar kl. 18:21, BL2, GT1 og GT2 lave rettet, og BL1 og AK1 lave står med grunn, talt som avvist) | 6 | 4 | 2 | 0 |
| 8.32, gjennomgangen 04.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; AK1, AK3 og GT1 middels står etter gruppens svar kl. 18:26, GT1 med en test som låser unntaket, talt som rettet; ni lave rettet, og ni lave står med grunn, talt som avvist; rapporten sa 13 lave, id-ene gir 18) | 21 | 12 | 9 | 0 |
| 8.32, den smale gjennomgangen av rettingene 04.12 (den samme leseren, bare med lesing; R-1 lav rettet ved føringen, med punktet om terskelen i `issues.md`, og R-2 og R-3 lave står som åpne punkter, talt som utsatt) | 3 | 1 | 0 | 2 |
| 9.32, gjennomgangen 04.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; AK1, AK2, AK3, TH1 og GT1 middels rettet, AK3 etter gruppens svar kl. 21:58; åtte lave rettet, og AK4 og BL3 står med grunn, talt som avvist) | 15 | 13 | 2 | 0 |
| 9.32, den smale gjennomgangen av rettingene 05.12 (den samme leseren, bare med lesing; R-1 til R-4 lave, rettet før flettingen) | 4 | 4 | 0 | 0 |
| 9.33, gjennomgangen 05.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing, med oppslag hos GitHub; TH1 middels rettet: lista hadde 22 kjøringer og har nå 28; seks lave rettet, og GT2, BL2 og AK1 står med grunn, talt som avvist) | 10 | 7 | 3 | 0 |
| 8.33, gjennomgangen 05.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; GT1 middels rettet etter gruppens svar kl. 21:55; seks lave rettet, også BL1 med bilder fra en nettleser; GT2, GT3, GT4 og AK1 lave tas i storyen om «Angre alle», talt som utsatt) | 11 | 7 | 0 | 4 |
| 2.27, gjennomgangen 06.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; AK-1 middels løst ved at storyen ble flettet før midnatt 06.12; fem lave rettet med fire nye tester og én setning; GT-3, GT-4 og TH-3 står med grunn, talt som avvist; GT-1, GT-2 og GT-5 står som spørsmål, talt som utsatt) | 12 | 6 | 3 | 3 |
| 2.20, gjennomgangen 06.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; M1 og M2 middels rettet: main flettet inn så CI kjørte, og sporingen følger `prd.md`; fem lave rettet, to av dem med nye tester; L1 står som lavt etter gruppens svar kl. 22:57, og L4 og L5 står med grunn, talt som avvist; L3 står som spørsmål 6 og L8 til etter innleveringen, talt som utsatt) | 12 | 7 | 3 | 2 |
| 8.34, gjennomgangen 07.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; BL1/GT1 høy rettet med tester først; TH1 middels rettet; GT2, GT3, GT4 og GT5 middels rettet etter gruppens svar kl. 08:45; AK1 og AK2 middels står etter samme svar, og AK4 lav står, talt som avvist; ti lave rettet; GT7 tas i storyen om børsometeret og GT6 i en egen story, talt som utsatt) | 21 | 16 | 3 | 2 |
| 8.36, gjennomgangen 07.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; AK1 middels står som kjent begrensning, U152, etter gruppens svar kl. 16:07, og AK3, AK6 og BL4 lave står, talt som avvist; AK2 middels tas i 8.37b etter gruppens svar kl. 18:15, U153, talt som utsatt; ti lave rettet, flere med nye tester) | 15 | 10 | 4 | 1 |
| 8.35, gjennomgangen 08.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; AK1 og TH1 middels rettet: main flettet inn, og to tester for bytte med full liste; seks lave rettet, tre av dem med nye tester; BL1, GT2 og AK4 lave står etter gruppens svar 08.12 kl. 11:00, og BL2 og GT3 står med grunn, talt som avvist) | 13 | 8 | 5 | 0 |
| 8.37a, gjennomgangen 08.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; ingen høye eller på middels; AK1, TH1, TH2 og TH3 lave rettet, tre av dem med nye eller strammere tester; AK2 og TH4 lave står etter gruppens svar kl. 11:58, talt som avvist; GT1 tas i 8.37b etter svaret 07.12 kl. 22:29, talt som utsatt) | 7 | 4 | 2 | 1 |
| 8.37b, gjennomgangen 08.12 (Blind leser, grensetilfeller, akseptanse og testhull i én leser, bare med lesing; ingen vei funnet der en notattekst går tapt i migreringen; GT1 og TH1 middels rettet rett fram, og GT2 og GT3 middels rettet etter gruppens svar kl. 15:27; seks lave rettet, flere med nye tester; GT4, GT5 og BL2 lave står etter samme svar, talt som avvist; etter rettingene er bare de rettede punktene sjekket, ikke en ny full runde) | 13 | 10 | 3 | 0 |
| 8.41, gjennomgangen 08.12 (Blind leser, grensetilfeller, testhull og akseptanse som fire lesere, bare med lesing; ingen åpen videresending, ukodet tekst eller 500 gjennom `fra`; tre roller fant hver for seg kilden i `hjelpetekster.py` som en eldre test ville feile på, og CI bekreftet det; M1–M3 og L1–L20 rettet av en ny byggeagent etter modellgrensen; CI1 høy, tiden for pytest-jobben, rettet etter gruppens svar kl. 20:02; S1 og S2 lave utsatt til 8.38 etter svaret kl. 20:36; spørsmål 17 middels om FR-101 og FR-203 rettet etter samme svar; etter rettingene er ikke en ny full runde tatt) | 27 | 25 | 0 | 2 |
| 8.37c, gjennomgangen av PR 1 09.12 (Blind leser, grensetilfeller, testhull og akseptanse som fire lesere på Opus, bare med lesing, på `00bd179e`; 67 funn, talt per funn før like funn ble slått sammen; G1 og G2 høye og G3–G12 middels rettet etter gruppens svar kl. 01:35, unntatt G6 (eksempelnotatet i steg 20 står som gruppen skrev det) og AKF4 i G8 (de små ringene som ikke får plass, tegnes ikke), talt som avvist sammen med BL6, BL14, ECH8 og AKF14, som står med grunn; BL7 («gul» og «oransje») tas med ordlista i 8.42, talt som utsatt; de andre lave rettet etter den stående regelen 08.12 kl. 21:43, BL16, TH9, TH19, TH20 og AKF17c i PR 2) | 67 | 60 | 6 | 1 |
| 8.37c, gjennomgangen av PR 2 09.12 (samme fire roller, bare med lesing, på `c60b7dd0`; 52 funn, talt per funn; ingen høye; G13–G16 og G18–G20 middels rettet etter gruppens svar kl. 01:35, G14 bygget annerledes og godtatt i svaret kl. 11:12 på R2; G17 utsatt som U155 i `docs/ux-logg.md`; BL6, BL7, BL13 og AKF8 står med grunn, talt som avvist; AKF7 talt som rettet, fordi a og c er bygget og b og d står; de andre lave rettet etter den stående regelen) | 52 | 47 | 4 | 1 |
| 8.37c, gjennomgangen av rettingene 09.12 (samme fire roller, bare med lesing, på `6cfc9e75`; 34 funn, talt per funn; ingen høye; R1–R5 middels og R6 lav, til sammen 13 funn, lagt fram og rettet etter gruppens svar kl. 11:12; de 21 andre lave rettet etter den stående regelen; etter R1–R6 er ikke en ny full runde tatt) | 34 | 34 | 0 | 0 |
| 9.34, gjennomgangen 10.12 (Blind leser, grensetilfeller, testhull og akseptanse som fire lesere på Opus, bare med lesing, på `f56cbd1f`; 30 funn, talt per funn; ingen høye; T1–T3 middels og T4 lav lagt fram og rettet etter gruppens svar kl. 11:40; BL7 rettet etter svaret på spørsmål A; de andre lave rettet etter den stående regelen; BL9 står mot svarene kl. 21:20 og 22:47, talt som avvist; AKF6 sjekkes ved prøven 14.12, talt som utsatt) | 30 | 28 | 1 | 1 |
| 8.38, gjennomgangen av alle fem PR-ene 09.–10.12 (Blind leser, grensetilfeller, testhull og akseptanse som fire lesere på Opus, bare med lesing, på `6ffa9b5c`, `1b764407`, `918e4911`, `2f0645cc` og `83b49316`; 60 funn, talt per funn; ingen høye; S1–S16 middels lagt fram og rettet etter gruppens svar 10.12 kl. 00:05, bortsett fra S10, der leddet står etter svaret, talt som avvist; de 44 lave rettet etter den stående regelen, fire av dem etter svarene på spørsmål 43–46 kl. 11:40; PRD-sjekken punkt 4 sjekket uten funn) | 60 | 59 | 1 | 0 |
| 8.39, gjennomgangen 11.12 (Blind leser, grensetilfeller, testhull og akseptanse som fire lesere på Opus, bare med lesing, på `5a595247`; 56 funn, talt per funn; 3 høye og 4 middels etter at like funn ble slått sammen (T1–T7), lagt fram og rettet etter gruppens svar kl. 12:15, med T1 etter svarene på spørsmål 20 kl. 13:45 og 21 kl. 14:25; BL2 og BL3 står etter svaret 10.12 kl. 22:35, og BL5, BL6, BL7, BL10 og AKF6 står som merknader etter svaret kl. 13:45, talt som avvist; de andre lave rettet etter den stående regelen) | 56 | 49 | 7 | 0 |
| 8.42, gjennomgangen 11.12 (Blind leser, grensetilfeller, testhull og akseptanse som fire lesere på Opus, bare med lesing, på `42ccdcc1`; 48 funn, talt per funn; ingen høye og 5 middels etter at like funn ble slått sammen (T1–T5), lagt fram og bygget etter gruppens svar 12.12 kl. 00:45; T3 er bildene i én runde søndag, talt som utsatt; de lave rettet etter den stående regelen) | 48 | 34 | 12 | 2 |
| 8.43, gjennomgangen 12.12 (Blind leser, grensetilfeller, testhull og akseptanse som fire lesere på Opus, bare med lesing, på `01263ca3`; 30 funn, talt per funn; ingen høye og 1 middels (TH1), lagt fram og bygget etter gruppens svar kl. 12:55 sammen med BL11; BL1, BL4 og BL6 avvist etter oppslag, AKF7 avvist fordi CI var grønn før flettingen, og ECH4 tilfelle 2 står etter svaret på spørsmål 7; de lave rettet etter den stående regelen som L1–L12) | 30 | 26 | 4 | 0 |
| 8.51, gjennomgangen 14.12 (Blind leser, grensetilfeller, testhull og akseptanse på Opus, bare med lesing; talt etter triagen: 1 høy (T1), 6 middels og 17 lave; T1–T4 og T6 og de lave L1–L17 rettet, T5 og T7 står etter gruppens svar kl. 10:50, talt som avvist) | 24 | 22 | 2 | 0 |
| 8.48, gjennomgangen 14.12 (Blind leser, grensetilfeller, testhull og akseptanse på Opus etter hverandre i én agent, bare med lesing, på `e11c5af1`; talt etter triagen: ingen høye, 5 middels (M1–M5) og 18 lave; M1–M3 og M5 rettet, M4 bygget etter gruppens svar kl. 10:50, L1–L11 rettet, L12, L13 og L18 bygget eller løst etter forslagene, L14–L16 står som de er, talt som avvist, og L17 venter på 8.44, talt som utsatt) | 23 | 19 | 3 | 1 |
| 8.46, gjennomgangen 14.12 (Blind leser, grensetilfeller, testhull og akseptanse etter hverandre, bare med lesing; talt etter triagen: 2 høye (T1, T2), 1 middels (T3) og 13 lave; T1 bygget med valg (b) etter gruppens svar kl. 10:50, T2–T8 og T10–T14 rettet, T9 og T15 står etter svaret, talt som avvist, og T16, bildene, tas senere, talt som utsatt) | 16 | 13 | 2 | 1 |
| 8.47, gjennomgangen 14.12 (BL, ECH, TH og AKF etter hverandre, bare med lesing, på `2f8f7735`; talt per nummer i spesifikasjonen, med ECH12/AKF4 og BL7/AKF6 som ett funn hver og merknadene BL8–BL10, BL13 og ECH13 ikke talt: 2 høye (T1, T2), 9 middels (T3–T11) og 21 lave; T1, T2, T5, T7 og T9 bygget etter gruppens svar, T3 og T4 rettet, T6 og T11 på sjekklista, T10 med kjøringene og T8 med «ca. 8 minutter» i `ac71974d` (bare tiden er slått opp), SJ5–SJ7 på sjekklista og ECH11a, ECH11b, BL11, TH3, TH4, TH5, TH7 og AKF8 rettet; BL6, AKF5 og ECH8–ECH10 tas senere, talt som utsatt; dokumentdelen av T4, ECH12/AKF4, BL7/AKF6, BL12 og andre del av TH5 er ikke bygget, talt som avvist) | 32 | 22 | 5 | 5 |
| 8.52, gjennomgangen 15.12 (BL, ECH, TH og AKF etter hverandre i én agent på Opus, bare med lesing, på `83f22686`; talt etter gradene på funnene: ingen høye, 5 middels og 3 lave; BL1, ECH1, TH1, TH2, AKF1, BL2 og TH3 rettet, ECH2 står, talt som avvist) | 8 | 7 | 1 | 0 |
| 8.57, gjennomgangen 28.12 (BL, ECH, TH og AK i én agent, bare med lesing, på `38fde404`; ingen høye, 3 middels og 8 lave; ECH1, TH1 og AK1 rettet etter gruppens svar, AK4 rettet, AK3 og AK5 rettet i 8.59, AK2 godkjent som den er, talt som avvist, og BL1, BL2, TH2 og TH3 står i `issues.md`, talt som utsatt) | 11 | 6 | 1 | 4 |
| 8.58, gjennomgangen 28.12 (fire roller; ingen høye, 3 middels og 9 lave; ECH1, ECH2 og AK1 rettet etter gruppens svar, ECH4, BL1–BL3, TH1–TH3 og AK2 rettet, og ECH3 godtatt, talt som avvist) | 12 | 11 | 1 | 0 |
| 2.28, gjennomgangen av del 1 23.12 (ført 31.12; fire roller i én agent, bare med lesing, på `9511d5bb`; ingen høye, 4 middels og 12 lave; de middels og BL1–BL3, TH2, AK3 og AK4 rettet etter gruppens svar, TH5 løst ved at hele settet ble kjørt, BL4 og AK2 godtatt, talt som avvist, og ECH3, TH3 og TH4 ført videre, talt som utsatt) | 16 | 11 | 2 | 3 |
| 2.28b, gjennomgangen av del 2 24.12 (ført 31.12; samme roller, på `12dc4417`; ingen høye, 3 middels og 18 lave; de middels og BL2, BL3, BL5, TH3, TH5, TH7, AK1 og AK3 rettet, AK2 godtatt, talt som avvist, og ni lave ført i `issues.md`, talt som utsatt) | 21 | 11 | 1 | 9 |
| 2.28c, gjennomgangen av del 3 27.12 (ført 31.12; samme roller, på `5d012f0d`; ingen høye, 4 middels og 17 lave; BL1, ECH1, AK2 og AK3 rettet, AK1 godtatt etter gruppens svar, talt som avvist, og 16 lave ført i `issues.md`, talt som utsatt; flere av dem er tatt i 8.57 og 8.59) | 21 | 4 | 1 | 16 |
| 2.29, gjennomgangen 19.12 (ført 31.12; fire roller, på `df7842b3..92c1922a`; ingen høye og 5 middels; talt per linje i spesifikasjonen; de middels rettet, AA5 og de tre punktene under «Kjent og godtatt» står, talt som avvist) | 18 | 14 | 4 | 0 |
| 2.30, gjennomgangen 28.12 (ført 31.12; fire roller, bare med lesing, på `ae050431`; ingen høye eller middels og 9 lave; BL3, TH1 og TH2 ført i `issues.md`, talt som utsatt) | 9 | 6 | 0 | 3 |
| 4.4, gjennomgangene 18.12 og 20.12 (ført 31.12; fire roller, på `b4a6a301` og `dc0a1c28..29c6684b`; 14 og 9 funn, 2 høye og 21 lave; TH1 og TH2 høye rettet, ECH3 uten endring, talt som avvist, og BL3 og ECH1 fra 18.12 og åtte fra 20.12 utsatt; de åtte ble tatt i 8.54) | 23 | 12 | 1 | 10 |
| 4.5, gjennomgangen 23.12 (ført 31.12; fire roller, bare med lesing; ingen høye, 2 middels og 14 lave; BL1, AK1, TH3, AK2, AK4 og AK6 rettet etter gruppens svar, og ti lave ført i `issues.md`, talt som utsatt) | 16 | 6 | 0 | 10 |
| 8.53, gjennomgangen 20.12 (ført 31.12; fire roller, bare med lesing; ingen høye, 1 middels og 11 lave; TH1 middels rettet etter gruppens svar, og ECH2 uten endring, talt som avvist) | 12 | 11 | 1 | 0 |
| 8.54, gjennomgangen 21.12 (ført 31.12; fire roller, bare med lesing, på `5eaa9d8e`; 1 høy, 1 middels og 11 lave; AK1 høy og AK2 middels rettet etter gruppens svar, og ECH1 uten endring, talt som avvist) | 13 | 12 | 1 | 0 |
| 8.55, gjennomgangen 28.12 (ført 31.12; fire roller, på `462d8806`; ingen høye og 5 middels; BL1–BL4 er talt sammen med ECH2–ECH4 og ECH6; de middels, BL1–BL4, AKF4 og AKF5 rettet, AKF3 godkjent og AKF1 og AKF6 ført som grenser, talt som avvist, og ECH5, AKF2 og TH5–TH12 ført i `issues.md`, talt som utsatt) | 24 | 11 | 3 | 10 |
| 8.56 (ført 31.12): ingen gjennomgang med roller er funnet i spesifikasjonen, sesjonsloggen eller PR #261 | – | – | – | – |
| 8.59, gjennomgangene 28.12 og 29.12 (ført 31.12; fire roller, bare med lesing, på `6710b25e` og `37fe1e0e`; ingen høye eller middels, 3 og 4 lave; ECH1 fra 29.12 ført i `issues.md`, talt som utsatt) | 7 | 6 | 0 | 1 |
| 8.60, gjennomgangen 29.12 (ført 31.12; roller for kode, tester, tilgjengelighet og tekst, lest av økta som bygget storyen; ingen høye, 1 middels og 5 lave; X1 middels rettet etter gruppens svar, T1 rettet, og X2, X3, K1 og A1 ført i `issues.md`, talt som utsatt) | 6 | 2 | 0 | 4 |
| 8.61, gjennomgangen 30.12 (ført 31.12; fire roller; 1 høy, 2 middels og 18 lave; ECH1 høy og TH1 og TH2 middels rettet etter gruppens svar, BH2, ECH2 og AKF3–AKF5 godtatt eller uten endring, talt som avvist, og BH3 og ECH3 ført i `issues.md`, talt som utsatt) | 21 | 14 | 5 | 2 |
| 10.15, gjennomgangen 30.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; VG1 middels og fire lave rettet etter svarene, AA1 og AA2 middels står etter gruppens svar, som story 10.17 og grensen på tre, og tre lave står med grunn, talt som avvist) | 10 | 5 | 5 | 0 |
| 2.24, gjennomgangene 30.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing, og en ny leser av tillegget etter svaret; BH1, ECH1 og AA1 middels og to lave rettet, BH2 middels står etter gruppens svar, og tolv lave står med grunn, talt som avvist) | 18 | 5 | 13 | 0 |
| 10.13, gjennomgangen 30.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; ECH1 middels står etter gruppens svar 30.11 til periodene får egen tabell, og seks lave står med grunn, alle talt som avvist) | 7 | 0 | 7 | 0 |
| 2.23, gjennomgangen 30.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; ni lave: tre rettet i teksten, og seks står med grunn, talt som avvist) | 9 | 3 | 6 | 0 |
| 2.14, gjennomgangen 24.11 (Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap i én leser, bare med lesing; VG1 høy, ECH1 og VG2 middels og seks lave rettet, AA1 middels lukket 30.11 med linja i regel 22 og under AD-3, og 14 lave står med grunn, talt som avvist) | 24 | 10 | 14 | 0 |
| 8.2a | 21 | 15 | 6 | – |
| 9.1, oppdatering 17.10 | 19 | 17 | 2 | – |
| 9.7 | 19 | 13 | 6 | – |
| 2.9b | 23 | 17 | 6 | – |
| 2.9c | 15 | 8 | 7 | – |
| 9.8 | 20 | 14 | 6 | – |

Noen rader slår sammen flere funn, så kolonnene summerer ikke alltid til
radtallet. 1.6 har i tillegg seks rader med «ingen endring», og BH2 ble avvist
for 1.6, men ført i `deferred-work.md` for 2.5. 1.9 har 18 funn i 15 rader:
13 funn ble rettet i 10 rettinger, og BH11 ble både rettet i spinen og utsatt
for `docs/innlevering.md`. 1.1–1.3 har ingen spesifikasjon, og en gjennomgang av dem
23.09 står i `S/kodegjennomgang-epic-1.md`. Tallene for 8.0 ble rettet etter
tabellen 03.10.

*Lagt til 2026-10-17:* radene fra 2.2 til 10.3 er talt rad for rad i spesifikasjonene. «Rettet» er rader med patch, også en Rettet-linje, en delvis patch og raden BH2 i 2.3b, som har ruten «Verification under». «Avvist» tar også med rader med «ikke endret», «false» og «ingen». Rader som går til gruppen, et spørsmål eller «info», står ikke i noen av de tre kolonnene, så summen kan bli mindre enn radtallet: 2.8a har 1 til gruppen, 3.4 PR #26 1 med status satt til in-review, 8.0c PR #35 1 spørsmål, 8.0c PR #36 1 info, 8.0d PR 3 3 til gruppen, 8.0d svarene 2 avgjort av gruppen, 10.2b første runde 2 til gruppen og 10.2c 2 til gruppen. Der spesifikasjonen og dagsfila sier ulikt, står det under «Åpne punkter i kildene» i §3.

*Lagt til 2026-10-29 (story 2.13):* 10 av de 56 radene står ikke i noen kolonne: 5 spørsmål til gruppen og 5 avgjort av gruppen uten endring. Rader med «står» og «utsatt» er talt som utsatt, og raden «prøvd» med den nye testen som rettet.

*Lagt til 2026-11-03 (story 8.17a):* 4 av de 66 radene står ikke i noen kolonne: 3 spørsmål til gruppen (VG5, BH1 og ECH2, og BH13) og VG1, som ble prøvd for hånd før svaret kl. 10:45 ga testen `TestSmalSkjerm`. To rader med «delvis rettet» er talt som rettet, og rader med «står» som utsatt. Svarene fra gruppen med en retting er talt som rettet.

*Lagt til 2026-11-03 (story 8.17b):* 2 av de 26 radene står ikke i noen kolonne: svarene fra gruppen 03.11 kl. 19:25 på BH8 og BH15, avgjort uten endring. ECH2/VG2 og VG3 er rettet for testene og talt som rettet, og rader med «står» er talt som utsatt.

*Rettet 2026-11-19 (gruppens svar kl. 13:51):* raden for 9.20 sa 27 rader, 25 rettet og «19 lave rettet», men tabellen i spesifikasjonen har 23 funn: 6 på middels og 17 lave, og 21 er rettet. Rapporten fra leseren i økta 18.11 kl. 00:05 har de samme 23, og de fire som skulle gitt 27, er ikke funnet, verken i økta eller i scratchpad. Tallet 27 har ingen kilde (regel 12).

*Lagt til 2026-10-17:* fra story 9.1 (17.10) får hver PR triagen fra spesifikasjonen som kommentar, med lenke til spesifikasjonen. PR #56–#60 fikk den i ettertid 17.10, satt sammen fra triagen i spesifikasjonene.

### Kodegjennomgangen av v1

*Lagt til 2026-11-24 (instruksjonen kl. 13:02, steg 4):* [`S/kodegjennomgang-v1.md`](../_bmad-output/implementation-artifacts/kodegjennomgang-v1.md), 24.11. Hele `src/` og `start/` på `3f965546` ble delt i fire, og hver del fikk én leser med fire roller: Blind Hunter, Edge Case Hunter, Acceptance Auditor og Verification Gap. Leserne leste bare, og ingen kode er endret. De førte 79 funn: 2 på høy grad, 19 på middels og 58 lave, og 21 var kjent eller delvis kjent fra før. De 21 på middels og høy er samlet i G1–G14 og er forslag til storyer etter brukertest 2. De to på høy grad gjelder kontrollen av KI-teksten for én aksje, og er prøvd mot `ki_kontroll.kontroller` etterpå.

### Kodegjennomgangen av Epic 1

[`S/kodegjennomgang-epic-1.md`](../_bmad-output/implementation-artifacts/kodegjennomgang-epic-1.md),
27.09. Hele diffen fra `57a83c5^` til `8fa254f` ble delt i to, og hver del
fikk fire lenser: Blind Hunter, Edge Case Hunter, Verification Gap og
Acceptance Auditor. Lensene fant 61 funn. Etter sortering sto 14 igjen,
samlet i G1–G12:

- G1–G5 og G8 ble rettet i 1.8 (`5c316e8`).
- G10 ble løst i 1.9 (`cfe2977`) og 2.1b.
- G11 ble tatt i 2.5, og G12 i 2.1.
- G6 ble avvist, og G7 var ikke et funn.
- G9 venter på story 4.0.

Tellingen nederst i dokumentet ble rettet 03.10, fordi den regnet G11 og G12
som ventende.

### Kontrollen 22.09

[`docs/kontroll-2026-09-22.md`](kontroll-2026-09-22.md) kontrollerte alt som
ble endret 22.09: 22 commits i 15 filer. Fire lenser gikk i hvert sitt
kontekstvindu: påstander om koden, kryssreferanser, omskrevne krav, og tall og
tidsstempler. Lensene oppga 35 feil. Talt på nytt 23.09 ble det 31 distinkte.
Rapporten samler dem under A1–A14, uten å si hvilken lens hvert funn kom fra,
så de 31 kan ikke kobles én og én til A-punktene. Rettingene ble foreslått i
[`docs/kontroll-2026-09-22-plan.md`](kontroll-2026-09-22-plan.md):

| Funn | Rettet i | Dato |
|---|---|---|
| A1, A2, A3, A5, A6, A7 og A12 | `a2a9c0c` | 22.09 |
| A4 | `a2a9c0c`, `61df5b9` og `a08d8e1` | 22.09 |
| A9 | `a2a9c0c`, `cfbee46`, `6c3e095`, `d408e9e` og `e0980e7` | 22.–24.09 |
| A11 | `a2a9c0c` og `4d4321e` | 22.–23.09 |
| A8 | `571dcc2` | 23.09 |
| A10 | `f7acedf` | 23.09 |
| A13 | `6ffa556` | 23.09 |
| U1–U4, de fire uenighetene | `94fd482`, `3c78c8a`, `5a056fd` og `027866a` | 23.09 |
| A14, to `updated`-felter | ikke funnet i noen commit | – |

Del B hadde 16 uklare punkter. Bare B5 er sporet med nummer: det ble U3
(`5a056fd`). Noen av de andre ser ut til å være tatt i senere rettinger av
PRD-en, som `e0980e7` (punkt 10 lukket, «reservealternativet» for punkt 19) og
`4d4321e` (eieroppsummeringen), men commitene viser ikke til B-numrene. Tabellen er satt sammen
03.10 fra commitmeldingene og `git log -S`.

### Kontrollen 26.09

[`docs/kontroll-2026-09-26.md`](kontroll-2026-09-26.md) kontrollerte hele
repoet 26.09 mot `7af4992`, og det som sto igjen, ble slått opp på nytt mot
`802ab16` natt til 27.09. Fem lenser oppga 122 funn, og 105 var distinkte.
**Tallene gjelder 26.–27.09:**

| Utfall | Antall |
|---|---:|
| Rettet 26.09 | 22 |
| Delvis rettet | 3 |
| Utsatt til en egen story for testene | 3 |
| Spørsmål til gruppa | 2 |
| Ikke funn likevel | 3 |
| Usikker | 1 |
| Står igjen | 71 |
| **Sum** | **105** |

**De 71 som sto igjen, er ikke kontrollert på nytt siden 27.09.** Ingen commit
etter 27.09 viser til rapporten eller til numrene i den, og dagsfilene fra
28.09 til 02.10 nevner den ikke. De tre som ble utsatt, og K3 og K4 ble tatt i
story 9.0 (`c2c26ba`, 27.09), og D11 ble rettet i `1f7336d` samme dag. Minst
tre av de 71 er altså lukket. Noen funn hører til storyer som er bygget siden,
som K8 til 2.1, men ingen har ført om de er lukket.

*Rettet 2026-10-03:* alle 74 punktene under «Står igjen» er slått opp på nytt mot `9214a95`. 5 var lukket, 6 delvis og 63 sto. Ni av dem ble rettet samme dag, og etter det er 14 lukket, 6 delvis og 54 står. Ni av dem som står, venter på en story og har punkt i `deferred-work.md`. Tolv gjelder meldinger og plan A, som er utenfor v1. Tabellen står i [«Etterkontroll 03.10»](kontroll-2026-09-26.md#etterkontroll-0310).

*Rettet 2026-10-03, senere samme dag:* seks til ble rettet (P3, P5, P6, P11, P13 og E6). Nå er 20 lukket, 4 delvis og 50 står. P9, P10, P12 og E8 er spørsmål til gruppa.

*Rettet 2026-10-03, etter svarene fra gruppa:* P9, P10, P12 og E8 er skrevet inn. Nå er 24 lukket, 4 delvis og 46 står.

### Det som står igjen i `deferred-work.md`

[`S/deferred-work.md`](../_bmad-output/implementation-artifacts/deferred-work.md)
har sju punkter uten `resolved:` 03.10:

| Fra | Hva | Venter på |
|---|---|---|
| 1.4b | Forsiden sier «Ingen kursdata funnet» når `hentet` ikke kan leses | 2.2 |
| 1.4c | Datoen over tabellen kan motsi sidens eldste tidsstempel | ingen story navngitt |
| 1.4c | Hvordan tiden merkes på ferske og foreldede rader (UX-spørsmål) | 8.2 |
| 1.5 | Et ødelagt øyeblikksbilde gir 500 på alle sidene | 2.2 |
| 1.5b | `migrer()` krever skrivetilgang også når basen er oppdatert (ubekreftet) | 3.1 |
| 1.9 | `docs/innlevering.md` nevner bare `0001_kurs.sql` | ingen story navngitt |
| 8.0 | Aksen i kursgrafen har 0 desimaler | 8.2 |

*Rettet 2026-10-03:* ni punkter fra kontrollen 26.09 ble lagt til samme dag (`1635bab`), så 16 står nå uten `resolved:`. De ni venter på story 4.0, 2.3 eller 2.4, 3.1, Epic 3, neste endring i CI og neste story som rører filene (§5, «Kontrollen 26.09»).

## 6. Hva som ikke testes

- **Den ekte `hent_ett_symbol`.** Det er den eneste funksjonen som når nettet,
  og hvert kall bruker kvote (docstringen i `src/fetch_prices.py`). Testene
  kjører den bare med `requests.get` byttet ut (`tests/test_fetch_prices.py`).
  Om EODHD svarer som vi venter, prøves bare av den daglige hentingen (§4).
  *Lagt til 2026-10-17:* det samme gjelder kallet for hovedindeksen,
  `hent_indeksen` (story 2.8, `bcac2b5`), som bruker `hent_ett_symbol`. Første
  ekte henting med indeksen er mandag 19.10.
- **Nettsperren dekker ikke hele testkjøringen.** Den er en autouse-fixture med
  funksjonsscope og gjelder bare inne i testfunksjonene. En fixture med
  `scope="module"` nådde nettet 23.09, og `gethostbyname`, `gethostbyname_ex`
  og `getfqdn` er ikke sperret. Story 4.0 skal rette det, og legge til tester
  for `connect_ex` og en fixture med module-scope (`epics.md`, story 4.0).
  Sperren stopper heller ikke UDP. Det er K11 i kontrollen 26.09, og rapporten
  legger det til story 4.0 (`docs/kontroll-2026-09-26.md`, linje 211 og 443).
  *Rettet 2026-10-17:* story 4.0 (`dc43569`, PR #44) la sperren over hele
  testkjøringen, også innsamlingen, navneoppslagene og UDP. Testene står i §2,
  blant dem `tests/test_ingen_nettverk.py::test_innsamlingen_er_sperret` og
  `tests/test_ingen_nettverk.py::test_udp_blokkeres`.
- **TZ-testene lokalt.** De 16 testene som hoppes over på Windows, kjøres bare
  i CI (§2).
  *Lagt til 2026-10-17:* nå hoppes 17 over, med testen for `AF_UNIX` fra story
  4.0 (§2).
- **Vurderingslageret mot to adaptere.** Det finnes bare `SqliteVurderingslager`,
  med vilje (§2).
- **Skriptene for morgensjekken.** `.github/scripts/morgensjekk.py` og
  `morgenrapport.py` har ingen tester.
  *Rettet 2026-12-27 (story 8.56):* `morgensjekk.py` har tester fra 9.22 og 9.23,
  i `tests/test_morgensjekken_9_22.py`, `tests/test_morgensjekken_9_23.py` og
  `tests/test_morgensjekken_briefen.py`. Ingen test nevner `morgenrapport.py`.
- **Det appen viser fra basen.** Webserveren leser fortsatt øyeblikksbildene,
  ikke basen (README, «Kom i gang»). Vurderingene som lagres fra 02.10, vises
  ikke ennå (story 2.2 og 2.7).
  *Rettet 2026-10-17:* webserveren leser basen fra story 2.2 (`1570ae9`, PR #19),
  og sidene viser dagens vurdering fra 2.2b (`ff58ecf`, PR #20), med
  `tests/test_app.py::test_rutene_gjoer_ingen_nettverkskall`. Historikken, de
  lagrede vurderingene dag for dag, vises ennå ikke (story 2.7, backlog).
- **Det som ikke er bygget.** Docker finnes ikke (ingen `Dockerfile`).
  KI-laget er ikke bygget (Epic 10), og `src/` har ingen KI-kode.
  Børsdagskontrollen (2.3) og hovedindeksen (2.8) er ikke bygget.
  *Rettet 2026-10-17:* alt i punktet er bygget og flettet. Docker: story 3.1
  (`a2ecee8`, PR #23) og 3.2 (`088c885`, PR #24), og CI bygger og kjører imaget
  i jobben `docker` i `.github/workflows/tester.yml`. KI-laget: 4.2 (`a1d22f1`),
  4.3 (`3a089c8`), 10.1 (`6855861`), 10.2 (`77ebf31`, `b13e50f` og `cafe067`) og
  10.3 (`e728c37` og `4a22199`). Børsdagskontrollen: 2.3 (`249853e`, PR #22),
  med grensen kl. 21:00 fra `336204f`. Hovedindeksen: 2.8 (`1d3a21d` og
  `bcac2b5`) og visningen i 2.9 (`b44284f`). Søylene (2.9b), historikken (2.7),
  «Min liste» (8.3) og KI-tekstene i demoen (3.4b) står i backlog.
  *Lagt til 2026-10-20:* grensen er kl. 22:00 igjen fra 20.10 (gruppens svar 19.10 kl. 22:19 under story 2.3, `malinger.md` §37),
  i PR-en for `spec-2-3-hentingen-fra-kl-22.md`.
- **Brukere.** Ingen brukertest er gjort ennå (story 8.1). Sidene er bare
  prøvd med Flask sin testklient, ikke i en nettleser.
  *Lagt til 2026-10-17:* står fortsatt. 8.1 står i backlog, og ingen test i
  `tests/` starter en nettleser. Vi har gått gjennom «Kom i gang» selv 16.10 (§13).
  *Rettet 2026-11-16 (story 9.14):* brukertesten i story 8.1 ble tatt 10.11 (`docs/brukertest.md`), og flere tester åpner sidene i Edge eller Chrome uten hode, for eksempel `tests/test_hjelpefeltet.py` og `tests/test_maalene_8_31.py`.
- **To kontroller for hånd** står som gjenstående i `malinger.md` §6: de tre
  sjekkene i et regneark, og kursene mot Oslo Børs. Ingenting viser at de er
  gjort. Sluttverdien for OSEBX er kontrollert for hånd én gang (`malinger.md`
  §14).
  *Rettet 2026-10-06:* kontrollregningen av de tre sjekkene er gjort for EQNR
  05.10 (`malinger.md` §6). De fire målingene, de tre verdiene, styrken og
  retningen i regnearket er like det appen lagret 05.10. Kontrollen av kursene
  mot Oslo Børs gjenstår, utenom OSEBX 01.10 (§14).
  *Lagt til 2026-10-06:* kontrollregningen er også gjort for GJF 02.10, en dag
  der bevegelse slo ut (`malinger.md` §6). Også der er regnearket og det appen
  lagret, like. En dag med utslag på interesse gjenstår.
  *Lagt til 2026-10-13:* kontrollregningen er også gjort for TEL 08.10, en dag
  med utslag på interesse (`malinger.md` §6). De fire målingene, de tre
  verdiene, styrken og retningen i regnearket er like det appen lagret 08.10.
- **De 71 punktene fra kontrollen 26.09** er ikke kontrollert på nytt. Minst
  tre av dem er lukket (§5).
  *Rettet 2026-10-03:* de er kontrollert på nytt. Etter rettingene samme dag er
  14 av de 74 lukket, 6 delvis og 54 står (§5, og «Etterkontroll 03.10» i
  [`docs/kontroll-2026-09-26.md`](kontroll-2026-09-26.md#etterkontroll-0310)).
  *Rettet 2026-10-03, senere samme dag:* nå er 20 lukket, 4 delvis og 50 står.
  *Rettet 2026-10-03, etter svarene fra gruppa:* nå er 24 lukket, 4 delvis og 46 står.

*Lagt til 2026-10-17, nye hull:*

- **Ekte svar fra den lokale modellen.** Testene for `OllamaModell` bruker en
  falsk Ollama (`tests/test_ki_lokal.py`), og ingen test kaller modellen. Den
  er bare prøvd i prøvekjøringene mot en kopi av basen, ført i `malinger.md`
  §32 og §34.
- **At CI kjører uten hemmeligheter, har ingen test.** Arbeidsflyten har
  `permissions: contents: read` og ingen `secrets.`, sjekket for hånd 17.10 mot
  `.github/workflows/tester.yml`. Ingen test leser det.
- **README-prøven er ikke tatt.** Prøve 1, 2 og 3 i §9 står uten dato og
  resultat, og story 3.4 står i review til den er tatt (§9 og §13).
- **Hovedindeksen med ekte data.** Kallet, lagringen og visningen er prøvd
  med testserier. Første ekte henting med indeksen er mandag 19.10, og verdien
  for OSEBX er kontrollert for hånd én gang (`malinger.md` §14).
- **Grensen kl. 21:00 er prøvd for én aksje én dag** (`malinger.md` §31).
  Mandag 19.10 sammenlignes fire aksjer med kursfila etter kl. 22, med kallene
  som er igjen (beslutningen 17.10 kl. 22:00 under story 2.3 i `epics.md`).
  *Lagt til 2026-10-20:* målingen er tatt (`malinger.md` §37). DNO var ulik i
  `volume` etter kl. 22, så raden fra kl. 21 var ikke endelig, og grensen er
  kl. 22:00 igjen fra 20.10 (gruppens svar 19.10 kl. 22:19 under story 2.3).

## 7. Hvordan KI-arbeidet kontrolleres

Rollene og hvem som avgjør hva, står i «Arbeidsmønsteret» i
[`docs/ai-prompts/README.md`](ai-prompts/README.md), og skrives ikke om her.
Hver innlimte instruksjon går gjennom en forhåndskontroll: byggeøkta slår opp
påstandene i repoet før noe skrives, og stopper og sier fra når noe ikke
stemmer (regel 3 i `CLAUDE.md`). To eksempler står i
[`docs/reflection-log.md`](reflection-log.md): «Oppslaget fant feilene
instruksjonene hadde» (24.09) og «Seks stopp på to dager» (30.09–01.10).

## 8. Slik holdes dokumentet oppdatert

Dokumentet oppdateres ved hver epic, sammen med kodegjennomgangen av den
(story 9.1, «Tidspunkt»):

1. Testene telles på nytt med `uv run pytest --collect-only -q`, og tallet og
   CI-kjøringen i §1 og §2 settes på nytt.
2. Hver ny story får en rad i tabellen i §3 og én linje per mutant i
   vedlegget. Mutanter som overlevde, føres i lista i §3.
3. Kontrollregninger og etterkontroller fra dagsfilene føres i §4.
4. Triageloggen i hver ny spesifikasjon telles inn i §5, og lista fra
   `deferred-work.md` tas på nytt.
5. §6 gås gjennom: det som er bygget, tas ut, og nye hull føres inn.
6. Commiten og `updated` øverst settes på nytt.

**Fra 03.10 navngir hver spesifikasjon hver mutant og testen som fanget den**,
så dokumentet kan oppdateres uten hull. Det var ikke gjort for alle storyene
før 03.10 (§3, «Åpne punkter i kildene»).

*Lagt til 2026-10-17 (story 9.7):* ruff kjøres før en commit, `uv run ruff check --fix` og så `uv run ruff format`, med pyflakes, importene og bugbear (`pyproject.toml`). CI kjører `ruff check` og `ruff format --check` før testene, og `tests/test_ruff.py` gjør det samme, så pytest feiler lokalt også.

*Lagt til 2026-10-17:* `tests/test_kvalitetssikring.py` passer på to av punktene: hver spesifikasjon med status `done` har en rad i §3 og i §5, og hver test dette dokumentet og `vurderingsmatrise.md` nevner med fil og navn, finnes. Hver PR får triagen som kommentar (§5).

## 9. README-prøven

Kontrollpunktet i story 3.4 i [`epics.md`](../_bmad-output/planning-artifacts/epics.md):
README-oppskriften følges fra start til slutt på en maskin som ikke har hatt
repoet eller imaget før, uten nøkler. Prøven er planlagt 13.–16.10 (punkt 2 i
rekkefølgen i `epics.md`, fra endringsforslaget 08.10), og gjentas før
innleveringen. Avsnittet er laget i story 3.4, PR 2, og fylles ut av den som
prøver. Det som står over, gjelder fortsatt commit `3803b4d`.

Kommandoene står i den rekkefølgen «Kom i gang» i [`README.md`](../README.md)
har dem. Endres README-en før prøven, rettes lista her i samme commit.

*Rettet 2026-11-08 (story 3.5i, VG2 og VG3, instruksjonen kl. 13:00):* fra 3.5i står stegene med Docker og uv, linja «Linux» og resten av det som sto i «Kom i gang», ordrett i [`docs/installasjon.md`](installasjon.md). README-en har de fem stegene for dobbeltklikket, linja «Første gang» og linja «Ekte kurser», som lenker til installasjonen. Kommandoene i reserven står derfor i den rekkefølgen installasjonen har dem, og endres installasjonen før prøven, rettes lista her i samme commit. Morgensjekken sjekker fra 08.11 også at lenkene i installasjonen går til filer som finnes, og `tests/test_readme.py` sjekker filene og ankrene i begge.

*Lagt til 2026-10-10 (story 2.3b):* teksten under «Når du henter» i README-en er endret. Setningen om dager børsen er stengt nevner ikke lenger fila for dagen, og en ny setning sier at samme kommando kjørt igjen senere samme kveld prøver aksjene som mangler dagens kurs. Ingen kommando er ny eller endret, så tabellen under står. Prøven fører commiten den brukte.

*Lagt til 2026-10-12 (flettingen av 2.3b):* etter PR #30 står teksten ikke lenger i README-en, men under «Når kan jeg hente?» i `docs/hjelp.md`. Endringen fra 2.3b er ført der. Ingen kommando i «Kom i gang» er endret.

*Lagt til 2026-10-13 (story 8.0e, PR 2):* steg 2 i README-en slutter nå med setningen fra «Jeg har fått koden fra før» i `docs/hjelp.md`, og steg 4 med «Har mappa et annet navn, drar du den mappa der README og compose ligger.» Rad 2 og 4 i Prøve 1 er rettet etter det. Ingen kommando i «Kom i gang» er endret. Prøve 1 og 2 tas etter at 8.0d er flettet, så testeren ser det nye utseendet (beslutningen 13.10 kl. 23:40), og ikke 13.–16.10 som over. Prøven før innleveringen bruker ZIP-fila som faktisk leveres (beslutningen 13.10 kl. 23:22).

*Lagt til 2026-10-14 (gruppen kl. 22:19 og 22:25):* Rekkefølgen etter 8.0d er 8.15, så 2.8, 2.9 og 2.9b, 8.3, 8.10, 8.16 og 8.17, 2.7 og 8.8, 10.1–10.3, 8.10b, 10.6, og til slutt 2.11 og 2.12. README-prøven tas når mest mulig av dette er bygget, og senest én uke før innleveringen. Det erstatter setningen over om at Prøve 1 og 2 tas etter at 8.0d er flettet. Rekkefølgen står i `epics.md`.

*Lagt til 2026-10-18 (gruppens svar kl. 00:03):* Prøve 1 tas i uke 43 (19.–25.10), etter at de to README-PR-ene er flettet, og Prøve 2 samtidig hvis testeren har egen gratiskonto. Prøven tas på nytt senest én uke før innleveringen, med ZIP-fila som leveres. Det endrer setningen fra 14.10 over om at prøven tas når mest mulig er bygget. Beslutningen står under «Prioritering» og story 3.3 i `epics.md`.

*Rettet 2026-10-21 kl. 18:33:* Linja over om README-prøven i uke 43 (gruppens svar 18.10 kl. 00:03) gjelder ikke lenger. Prøven på en ren maskin er utsatt til v1 er ferdig bygget, etter avgjørelsen 2026-10-21 kl. 18:33 under «Prioritering» og story 3.3 i `epics.md`.

*Lagt til 2026-10-19 (story 3.3g, gruppens svar kl. 14:46 og 14:48):* «Kom i gang» anbefaler nå demoen for faglærer og sensor, og «(anbefalt)» står ikke lenger ved den ekte versjonen. Knappen for den lokale modellen under «Mer for den som vil» heter «Den lokale modellen for KI-teksten (valgfri)» og sier at den ikke trengs for demoen eller for å vurdere appen. Ingen kommando i «Kom i gang» er endret. README-prøven med ZIP-fila, senest én uke før innleveringen, er også funksjonsstoppen: det briefen ikke lover og som ikke er ferdig da, flettes ikke.

*Lagt til 2026-10-20 (story 3.3h, gjennomgangen ECH7):* i «Kom i gang» står demoen og den ekte versjonen nå bak hver sin pil etter linja «Velg vei», og testeren klikker på pila før steg 5 i hver av dem. Stegene og kommandoene er de samme, så ingen rad i tabellene endres.

*Avgjort 2026-10-21 kl. 18:33 (gruppens svar):* README-prøven på en ren maskin er utsatt til v1 er ferdig bygget, fordi flere deler skal inn (historikken 2.7b, som ble flettet i `d4c2441` kl. 17:58 samme dag, og egne nøkler 10.7), og prøven skal gjelde den appen som leveres. Gruppen har kjørt oppskriften på egen maskin, og den virker. Den siste daterte gjennomgangen på egen maskin som står i repoet, er 16.10 kl. 20:40–21:11, under story 3.3 i `epics.md` (avgjørelsen 16.10 kl. 21:16), i tabellen i §13 i `docs/kvalitetssikring.md` og i `docs/reflection-log.md` 16.10. Den fant fire ting, som ble rettet i `fdaf403`, PR #66, 18.10. Prøven på en ren maskin er fortsatt funksjonsstoppen, senest én uke før innleveringen (svaret 19.10 kl. 14:48), og 3.4 står i review til den er tatt.

### Prøve 1

- **Hvem som prøver:** åpent.
- **Dato og klokkeslett:**
- **Maskin og operativsystem:**
- **Docker Desktop, versjon** (`docker version`, linjen med «Docker Desktop»):
- **Logget inn i Docker Desktop:** ja / nei. Prøven gjøres uten innlogging, så vi vet at README-en virker uten Docker-konto.
- **Maskinen har aldri hatt repoet eller imaget:** ja / nei. Sjekket med
  `docker images` (ingen `ose-signal`) og at mappa `G74-lund-osen` ikke fantes.
- **Commit som ble prøvd** (`git log -1 --oneline`):
- **uv fra før** (`uv --version` før prøven, eller «ikke installert»), for hovedveien:

*Lagt til 2026-10-26 (story 3.5f, gruppens svar 25.10 kl. 11:32 under story 3.5 i `epics.md`):* dobbeltklikket er hovedveien i «Kom i gang», og prøven begynner med det, i tabellen «Hovedveien» under. Docker Desktop trengs ikke for radene D1–D6. Tabellen med Docker og uv, rad 1–23, er reserven og tas etterpå. Ingen rad i den er endret.

*Rettet 2026-10-28 (story 3.5g, gruppens svar 27.10 kl. 06:09, c, under story 3.5 i `epics.md`):* radene D1–D6 følger de fem stegene under «Enklest: dobbeltklikk (anbefalt)» og linjene under dem, «Første gang», «Ekte kurser» og «Linux». Hver rad sier hvilket steg eller hvilken linje den gjelder, og spørsmålene fra før står i radene: «Dobbeltklikk «Start demoen»» er flyttet fra D3 til D2, fordi det er steg 3, og advarselen sjekkes mot svarene i `docs/hjelp.md` som linja «Første gang» lenker til, fordi avsnittet i README-en står bak pila «Slik virker dobbeltklikket». Overskriften over tabellen har navnet fra før 3.5g, som ankeret `enklest-dobbeltklikk-uten-docker` beholder. Ingen rad i reserven er endret.

*Lagt til 2026-10-30 (story 3.5h, gruppens svar 29.10 kl. 19:36, d, under story 3.5 i `epics.md`):* linja «Linux» under stegene har sin egen rad D7, som sjekker at lenkene til Docker og uv virker (BH9 i 3.5g). Spørsmålet om linja «Linux» sist i D6 er det samme, og besvares i D7 (gjennomgangen av 3.5h, BH2 og VG1).

*Rettet 2026-11-08 (story 3.5i, VG2 og VG3, instruksjonen kl. 13:00):* linja «Linux» står ikke lenger under stegene i README-en, men øverst i [`docs/installasjon.md`](installasjon.md), med lenkene til pilene «Med Docker Desktop» og «Uten Docker, med uv» der. README-en viser til installasjonen fra linja «Ekte kurser». D7, og spørsmålet om linja «Linux» sist i D6, gjelder derfor linja i installasjonen. Morgensjekken sjekker også lenkene der.

**Hovedveien: «Enklest: dobbeltklikk, uten Docker»**

| # | Steg i README-en | Det som skjedde | Tid (min) |
|---|---|---|---|
| D1 | Steg 1 og 2: last ned med den direkte lenken, eller «Code» → «Download ZIP», og pakk ut med «Pakk ut alle» (Windows) eller dobbeltklikk (Mac), ikke fra inne i ZIP-fila. Kom det en mappe `G74-lund-osen-main`, og lå de fire filene i den innerste? | | |
| D2 | Steg 3: åpne den innerste `G74-lund-osen-main`, finn de fire filene øverst i mappa, og dobbeltklikk «Start demoen», på Windows den uten `.command`. Viste Windows dem som «Start demoen» og «Start den ekte versjonen», uten filendelsen? | | |
| D3 | Linja «Første gang»: kom advarselen fra Windows eller godkjenningen på Mac, og holdt svaret i `docs/hjelp.md` som lenken går til? Steg 4: spurte vinduet om uv skulle installeres, og gikk det videre etter `j` og Enter? | | |
| D4 | Steg 4: åpnet nettleseren http://127.0.0.1:8000, og står «Eksempeltall» på siden? Hvor lang tid tok det fra dobbeltklikket? | | |
| D5 | Steg 5: en aksje i demoen åpnes fra oversikten. Så lukkes vinduet: svarer http://127.0.0.1:8000 etterpå? | | |
| D6 | Linja «Ekte kurser»: dobbeltklikk «Start den ekte versjonen» uten nøkkel. Åpnet registreringssiden hos EODHD seg, og spurte vinduet etter nøkkelen? Lukk vinduet uten å lime inn noe, og slett `.env` som vinduet laget, før reserven. Linja «Linux»: går lenkene til pilene «Med Docker Desktop» og «Uten Docker, med uv»? | | |
| D7 | Linja «Linux»: virker lenkene til Docker og uv, så de åpner pila «Med Docker Desktop» og pila «Uten Docker, med uv»? På Linux: gå videre med den ene av dem, fra steg 1 med Docker eller fra uv. | | |

**Reserven: Docker Desktop, og uv i terminalen**

| # | Kommando eller steg i README-en | Det som skjedde | Tid (min) |
|---|---|---|---|
| 1 | Steg 1: installer og start Docker Desktop uten å logge inn, og vent til det står «Engine running». Ba installasjonen om administrator eller omstart? | | |
| 2 | Steg 2: «Code» → «Download ZIP» på GitHub, og pakk ut med «Pakk ut alle» (Windows) eller dobbeltklikk (Mac). Lå det en mappe med samme navn inni? Viste Windows filene som README og compose? Fikk prøveren koden som mappe eller ZIP-fil fra før, ble den pakket ut og prøven fortsatt fra steg 3? | | |
| 3 | Steg 3: åpne «Windows PowerShell», ikke «Windows PowerShell ISE» (Windows), eller Terminal (Mac) | | |
| 4 | Steg 4: `cd`, mellomrom, og den innerste mappa dratt inn i vinduet. Fikk en sti med mellomrom anførselstegn? Hadde mappa et annet navn, ble mappa der README og compose ligger, dratt inn? | | |
| 5 | Demoen, steg 5: `docker compose up --build demo`, kopiert med knappen i boksen, til linja med «Serving on» kommer. Hvor lang tid tok det, og kom det en linje med valg under? | | |
| 6 | Demoen, steg 6: åpne http://127.0.0.1:8000. Står «Eksempeltall» på siden? | | |
| 7 | En aksje i demoen åpnes fra oversikten | | |
| 8 | `docker compose run --rm demo-lag`, i et nytt vindu mens demoen kjører | | |
| 9 | Demoen, steg 7: `Ctrl+C` i vinduet med demoen, så `docker compose --profile demo down`. Stod det «Removed»? | | |
| 10 | Den ekte versjonen, steg 5: nøkkelen hos EODHD. Hoppes over i prøven, som gjøres uten nøkkel | | |
| 11 | Den ekte versjonen, steg 6: `cp .env.example .env`, så `notepad .env` (Windows) eller `open -e .env` (Mac), uten å fylle inn nøkkelen | | |
| 12 | Den ekte versjonen, steg 7: `docker compose up --build` og http://127.0.0.1:8000. Var oversikten tom, med kommandoen som henter? | | |
| 13 | Den ekte versjonen, steg 8: `docker compose run --rm hent`, uten nøkkel | | |
| 14 | Siden lastet på nytt | | |
| 15 | Den ekte versjonen, steg 9: `docker compose down`. Stod det «Removed»? | | |
| 16 | Byttet, fra den ekte versjonen til demoen og tilbake: `docker compose up --build`, så `docker compose down` og `docker compose up --build demo`, så `docker compose --profile demo down` og `docker compose up --build` igjen | | |
| 17 | uv: `uv sync` | | |
| 18 | `uv run python src/demo.py` | | |
| 19 | `uv run python src/app.py --demo` og http://127.0.0.1:8000 | | |
| 20 | `uv run python src/fetch_prices.py`, uten nøkkel | | |
| 21 | `uv run python src/app.py` | | |
| 22 | `docker ps -a` til slutt: står det containere igjen fra prøven? | | |
| 23 | Ble et spørsmål i «Står du fast?» eller i `docs/hjelp.md` brukt? Hvilket, og hjalp svaret? | | |

- **Prøvd på Mac:** ikke prøvd (svar 3 11.10). Står slik til noen har prøvd stegene på en Mac.
- **Den ekte versjonen med nøkkel:** prøves ikke her. Prøven gjøres uten nøkkel, så sjekken i steg 8 («utskriften sier hvilken børsdag vurderingene gjelder») og at oversikten fylles etter hentingen, er ikke prøvd etter README-en.
  *Lagt til 2026-10-13:* den ekte versjonen med nøkkel prøves i Prøve 2 under, med begge sjekkene.

*Rettet 2026-10-11 (story 3.4, PR 3):* tabellen følger «Kom i gang» slik den ble etter instruksjonen kl. 22:32: steg 1–4 felles, så den ekte versjonen (steg 5–9) og demoen (steg 5–7), i den rekkefølgen README-en har dem. Før PR 3 sto `git clone https://github.com/IBE160-2026/G74-lund-osen.git` og `cd G74-lund-osen` som rad 2 og 3, demoen før den ekte versjonen, og `Ctrl+C` og `docker compose --profile demo down` som to rader. Nytt i PR 3: rad 1 (installer og start, slått sammen av to rader), rad 2–4 (Download ZIP, PowerShell eller Terminal, og `cd`), rad 5 (nøkkelen), `notepad .env` og `open -e .env` i rad 6, og rad 23 (spørsmålene i «Står du fast?» og `docs/hjelp.md`). Slått sammen: rad 15 (Ctrl+C og `docker compose --profile demo down`). Flyttet: radene for den ekte versjonen står nå før demoen, som 6–10 (før rad 10–14). De andre radene er de samme som før, med nytt nummer. Koden hentes nå med «Download ZIP», så prøveren har ikke git: commiten som ble prøvd, er den GitHub viser øverst på siden når ZIP-fila lastes ned, og mappa som ikke skal finnes, er `G74-lund-osen-main`, ikke `G74-lund-osen` som i punktet om maskinen over. Radene 2 og 3 følger Marians svar kl. 21:14 samme dag: ZIP-fila må pakkes ut med «Pakk ut alle», Windows viser filene uten filendelse, og «Windows PowerShell ISE» står også i lista.

*Rettet 2026-10-18 (story 3.3c):* tabellen følger «Kom i gang» med demoen før den ekte versjonen (gruppen 16.10 kl. 21:16, svarene kl. 21:25). Radene for demoen, som var 11–15, er nå 5–9, og radene for den ekte versjonen, som var 5–10, er nå 10–15. Teksten i radene er den samme. Kolonnen «Tid» er ny: hvor lang tid hvert steg tok, i minutter.

*Rettet 2026-10-18 (gjennomgangen av 3.3c, BH7 og BH8):* rad 16 er skrevet om etter den nye rekkefølgen. Før sto det «Byttet: `docker compose --profile demo down`, så `docker compose up --build`, så det samme tilbake til `docker compose up --build demo`», som begynte med å stoppe demoen, men nå er den ekte versjonen den siste som kjørte (rad 15). Kolonnen heter «Tid (min)», så enheten står i tabellen.

*Rettet 2026-10-18 (story 3.2b):* appen bruker port 8000 fra 18.10, etter gruppens svar kl. 17:40, fordi AirPlay-mottakeren på Mac bruker 5000. Rad 6, 12 og 19 i Prøve 1 og rad 3 i Prøve 2 sa http://127.0.0.1:5000, og sier nå http://127.0.0.1:8000.

- **Det som ikke stemte:**
- **Rettet i** (commit eller story):

### Prøve 2: den ekte versjonen med egen nøkkel

*Lagt til 2026-10-13, etter faglærers tilbakemelding 06.10 og Marians ja kl. 13:44.*
Kriteriet «Kjørbar for andre» i briefen v8 krever også den ekte versjonen med
egen gratiskonto hos EODHD (`prd.md` §7), og Prøve 1 gjøres uten nøkkel. Testeren
lager sin egen gratiskonto, så kallene går fra testerens kvote og aldri fra
gruppens. EODHDs vilkår forbyr å dele kontoen (FR-411). Maskinen er den fra
Prøve 1 eller en annen ren maskin, aldri PC-en gruppen utvikler på. Prøven tas når
hentingen kan gi kurser, se «Når kan jeg hente?» i
[`docs/hjelp.md`](hjelp.md): etter kl. 22 og før midnatt på en børsdag.

*Lagt til 2026-10-17:* fra 19.10 er det etter kl. 21 og før midnatt, og `docs/hjelp.md` sier det (beslutningen 16.10 kl. 21:09 under story 2.3, `malinger.md` §31). Det gjelder også steg 4 i tabellen under.

*Lagt til 2026-10-20:* fra 20.10 er det etter kl. 22 og før midnatt igjen, og `docs/hjelp.md` sier det i en Rettet-linje under svaret (gruppens svar 19.10 kl. 22:19 under story 2.3, `malinger.md` §37). Det gjelder også steg 4 i tabellen under.

*Rettet 2026-10-20 (story 3.3h, gjennomgangen ECH1 og VG1):* linja over sier at `docs/hjelp.md` har kl. 22 i en Rettet-linje under svaret. Fra 3.3h er hjelpen et levende dokument (gruppens svar 20.10 kl. 16:19), og selve svaret «Når kan jeg hente?» sier kl. 22. Rettet-linja er tatt ut.

- **Hvem som prøver:** åpent.
- **Dato og klokkeslett:**
- **Maskin og operativsystem:**
- **Docker Desktop, versjon** (`docker version`, linjen med «Docker Desktop»):
- **Logget inn i Docker Desktop:** ja / nei.
- **Maskinen:** den fra Prøve 1 / en annen ren maskin. Ikke PC-en gruppen utvikler på.
- **Egen gratiskonto hos EODHD, laget av testeren:** ja / nei. Nøkkelen skrives ikke her.
- **Commit som ble prøvd** (den GitHub viser når ZIP-fila lastes ned):

| # | Kommando eller steg i README-en | Det som skjedde |
|---|---|---|
| 1 | Den ekte versjonen, steg 5: lag en gratis bruker hos EODHD og kopier API-nøkkelen. Ba registreringen om kort eller betaling? | |
| 2 | Den ekte versjonen, steg 6: `cp .env.example .env`, så `notepad .env` (Windows) eller `open -e .env` (Mac), og lim inn nøkkelen etter `EODHD_API_KEY=` | |
| 3 | Den ekte versjonen, steg 7: `docker compose up --build` og http://127.0.0.1:8000. Var oversikten tom, med kommandoen som henter? | |
| 4 | Den ekte versjonen, steg 8: `docker compose run --rm hent` i et nytt vindu, etter kl. 22 på en børsdag. Sa utskriften hvilken børsdag vurderingene gjelder? (Prøve 1 tar ikke denne sjekken) | |
| 5 | Siden lastet på nytt: ble oversikten fylt med aksjene, signalstyrken og retningen? (Prøve 1 tar ikke denne sjekken) | |
| 6 | En aksje åpnes fra oversikten | |
| 7 | Den ekte versjonen, steg 9: Ctrl+C i vinduet med appen, så `docker compose down`. Stod det «Removed»? | |
| 8 | `docker ps -a` til slutt: står det containere igjen fra prøven? | |
| 9 | Ble et spørsmål i «Står du fast?» eller i `docs/hjelp.md` brukt? Hvilket, og hjalp svaret? | |

- **Det som ikke stemte:**
- **Rettet i** (commit eller story):

### Prøve 3: den lokale modellen

*Lagt til 2026-10-15 (story 10.2, PR F, planen for KI-laget 15.10 kl. 15:43):* «Den lokale modellen (KI-teksten)» under «Mer for den som vil» i README-en. Prøven tas på en maskin med grafikkort fra NVIDIA, etter Prøve 2, med den ekte versjonen og egen EODHD-nøkkel. Ollama trenger ingen nøkkel.

*Lagt til 2026-10-19 (story 3.3g, gjennomgangen VG5):* knappen heter nå «Den lokale modellen for KI-teksten (valgfri)», og første setning sier at den ikke trengs for demoen eller for å vurdere appen. Prøven står som før.

- **Dato:**
- **Maskin og grafikkort:**
- **Commit som ble prøvd:**

| # | Kommando eller steg i README-en | Det som skjedde |
|---|---|---|
| 1 | `docker compose --profile ki up -d ollama`. Startet Ollama, og hvor lang tid tok det første gang? | |
| 2 | `docker compose exec ollama ollama pull gemma4:e4b`. Hvor lang tid tok det? | |
| 3 | `OSE_KI_TJENESTE=lokal` i `.env` | |
| 4 | Hentingen som i Prøve 2. Sa utskriften hvor mange KI-tekster som besto kontrollen? | |
| 5 | `docker compose --profile ki down`. Stod det «Removed»? | |
| 6 | En henting uten Ollama: sa utskriften at Ollama ikke svarer, at ingen rader er skrevet i KI-loggen, og gikk hentingen som før? | |
| 7 | En henting med Ollama i gang, men uten modellen hentet: sa utskriften at modellen ikke er hentet, og at ingen rader er skrevet? | |
| 8 | Ollama startet og hentingen kjørt igjen samme kveld etter steg 6: ble KI-tekstene laget? Les `/api/user` før og etter: `apiRequests` skal være uendret | |
| 9 | Modellen hentet og hentingen kjørt igjen etter steg 7: ble KI-tekstene laget? | |
| 10 | `OSE_KI_TJENESTE=av` i `.env` til slutt | |

- **Det som ikke stemte:**
- **Rettet i** (commit eller story):

### Prøve 4: hentingen hver kveld

*Lagt til 2026-10-28 (story 2.3d):* «Hentingen hver kveld med Oppgaveplanlegging (Windows, valgfri)» under «Mer for den som vil» i README-en. Prøven tas på PC-en som skal hente, i mappa vi jobber i, etter at 2.3d er flettet, og før kl. 22:00, så hentingen gir 0 kall.

- **Dato:** 2026-10-28, kl. 11:41–11:42
- **Commit som ble prøvd:** `a6b4e41` på main, etter flettingen i `817b331`

| # | Kommando eller steg i README-en | Det som skjedde |
|---|---|---|
| 1 | `git worktree add --detach ..\G74-lund-osen-jobb origin/main` | Kode 0, «HEAD is now at a6b4e413» |
| 2 | `cmd /c mklink /J ..\G74-lund-osen-jobb\data data`. Står det «Junction created»? | Ja, kode 0. `LinkType` `Junction` til `data` i hovedkopien |
| 3 | `New-Item -ItemType HardLink -Path ..\G74-lund-osen-jobb\.env -Target .env`. Viser `Get-Item ..\G74-lund-osen-jobb\.env` `LinkType` `HardLink`? | Ja. Innholdet er ikke skrevet ut |
| 4 | `powershell -NoProfile -ExecutionPolicy Bypass -File start\legg-inn-kveldshentingen.ps1 -Arbeidskopi ..\G74-lund-osen-jobb -FoersteDato 2026-10-29`. Viser Oppgaveplanlegging jobben med kl. 22:15 og hver halvtime? | Ja: `StartBoundary` `2026-10-29T22:15:00` uten Z, daglig, gjentakelse `PT30M` i `PT1H35M` med `StopAtDurationEnd` av, `MultipleInstances` `IgnoreNew`, `StartWhenAvailable` av, `LogonType` `Interactive`, og neste kjøring 29.10 kl. 22:15 |
| 5 | Jobben kjørt for hånd før kl. 22:00 (`Start-ScheduledTask`). Sier loggen i `data/logg/` commiten fra midnatt, 0 kall og koden? Les `/api/user` før og etter: `apiRequests` skal være uendret | 28.10 kl. 11:42:31, før commiten fra midnatt hadde jobben: loggen sier «STOPP: Commiten fra midnatt, b17bda66…, har ikke start/kveldshenting.ps1 ennå. Jobben går fra neste kveld.», siste resultat 1, 0 kall, og `apiRequests` 16 med `apiRequestsDate` 2026-10-27 både før og etter. Arbeidskopien ble ikke flyttet |
| 6 | `powershell -NoProfile -ExecutionPolicy Bypass -File start\ta-bort-kveldshentingen.ps1`, bare hvis jobben skal av | |

- **Det som ikke stemte:** ingenting.
- **Rettet i** (commit eller story): –

*Lagt til 2026-10-28 kl. 11:43:* rad 5 ble tatt samme dag som flettingen, så jobben stoppet før hentingen, som den skal. Prøven med 0 kall fra selve hentingen tas 29.10 før kl. 22:00, eller leses i loggen etter første kjøring 29.10 kl. 22:15.

*Lagt til 2026-11-17 (spørsmål 5 i `spec-9-13-dokumentrunden-etter-v1-1.md`, beskjeden fra rådet 17.11 kl. 11:02, med gruppens lesing av loggen; vinduet leste ikke `data/`):* prøven med 0 kall fra selve hentingen. Kjøringen kl. 22:45 16.11, etter at kvelden var hentet kl. 22:15, sa «Dagen er ferdig (FERDIG 2026-11-16 …)» og «Basen har alt kursene for børsdagen 2026-11-16 for alle 18 aksjene. Ingenting å hente (FR-402). 0 kall brukt.», og målingen brukte 0 kall.

### Prøve 5: nattkjøringen

*Lagt til 2026-12-27 (story 2.28 del 3, svar 1a 27.12 kl. 20:15, regel 19):* «Nattkjøringen kl. 02:15» i pila «Hentingen hver kveld» i `docs/installasjon.md`. Del 3 legger ikke inn jobben. Prøven tas av gruppen på PC-en som skal hente, etter flettingen og etter prøve 4, når gruppen bestemmer det.

- **Dato:**
- **Commit som ble prøvd:**

| # | Kommando eller steg i README-en | Det som skjedde |
|---|---|---|
| 1 | `powershell -NoProfile -ExecutionPolicy Bypass -File start\legg-inn-nattkjoeringen.ps1 -Arbeidskopi ..\G74-lund-osen-jobb -FoersteDato 2026-12-29`. Viser Oppgaveplanlegging «OSE Signal nattkjøring» kl. 02:15 med `WakeToRun` på, og kveldsjobben uendret? | |
| 2 | `powershell -NoProfile -ExecutionPolicy Bypass -File start\ta-bort-nattkjoeringen.ps1`, bare hvis jobben skal av | |

- **Det som ikke stemte:**
- **Rettet i** (commit eller story):

### Prøven 07.12: dobbeltklikket på en ny Windows-bruker

*Lagt til 2026-12-08 (gruppens resultat 07.12 kl. 21:38, instruksjonen 07.12 kl. 22:04 i `docs/ai-prompts/2026-12-07.md`):* README-prøven (SM-9 i `prd.md` §7) er tatt av gruppen, etter «Kom i gang» med dobbeltklikket, ikke etter tabellene for Docker over. Det som står her, er gruppens resultat, ført ordrett i innhold og ikke prøvd på nytt av andre.

- **Når og hvor:** 07.12 ca. kl. 21:30, Windows 11 Home, på en ny lokal Windows-bruker uten administratorrettigheter. Windows Sandbox finnes ikke i Home.
- **Demoen:** «Kom i gang» ble fulgt ordrett: ZIP fra lenken, «Pakk ut alle», «Start demoen». Ingen innlogging på GitHub trengtes. Vinduet spurte om uv, svaret var j, og uv ble installert. Svaret på snarveien var ja. Demoen åpnet i nettleseren under 5 minutter fra lenken.
- **Den ekte versjonen:** virket også, med en egen gratis konto hos EODHD, ikke gruppens nøkkel. Det var vanskelig å forstå at nøkkelen skulle kopieres fra eodhd.com og limes inn i vinduet.
- **«Hent Gemma» (valg 1):** feilet første gang, uten at feilmeldingen ble tatt vare på; appen virket likevel. Andre gang ble modellen installert og pakket ut på noen minutter. KI-delen viste så «Ingen KI-tekst … Slik slår du den på» med lenke til installasjonen, selv om Gemma var klar, fordi teksten først kommer ved neste henting.
- **Forbehold:** samme PC, ny bruker, ikke en helt ren maskin. Programmer installert for hele maskinen kunne i prinsippet ha hjulpet til; uv var ikke blant dem. Avsnittet over sier «aldri PC-en gruppen utvikler på», og det kravet er altså ikke oppfylt i denne prøven.
- **Koden som ble prøvd:** den nedlastede koden var main før 8.35–8.40, så appen var forrige versjon. Commiten er ikke notert.

**Det som følger** (gruppen 07.12 kl. 22:03): tre rettinger tas i en liten story etter 8.38: vinduet ved første start av den ekte versjonen sier de tre stegene for nøkkelen rett ut, og README-en sier det samme; når en språkmodell er installert, men teksten ikke er laget ennå, sier siden at modellen er klar og at teksten kommer ved neste henting, uten lenke; og koden for «Hent Gemma» leses for å finne hva som kan få første forsøk til å feile for en ny bruker uten administratorrettigheter. **Ny prøve mandag 14.12**, når alt er flettet: demoen og den ekte versjonen, på en ny Windows-bruker igjen, med egen gratis konto hos EODHD. Resultatet føres her.

*Lagt til 2026-12-14 kl. 18:53 (gruppens svar kl. 18:35, rådet anbefalte det):* prøven 14.12 var installasjonstesten av 8.47, og den føres som tatt, med forbeholdet om kursene. Kursene ble ikke hentet, fordi testkontoen hos EODHD hadde brukt kallene sine i testen av main samme ettermiddag. Resultatet står i [`brukertest.md`](brukertest.md#installasjonstesten-av-847-1412), under «README-prøvene», som samler prøvene.

## 10. Suksesskriteriene og testene

*Lagt til 2026-10-13, etter faglærers tilbakemelding 06.10
([`tilbakemelding-product-brief.md`](../_bmad-output/planning-artifacts/tilbakemelding-product-brief.md)):*
«Legg til suksesskriterier for at signalberegningen er riktig, slik at testene
kan spores tilbake til briefen.»

De fire kriteriene i briefen v8
([`product-brief.md`](../_bmad-output/planning-artifacts/product-brief.md),
«Success Criteria»), slik de står i `prd.md` §7, med testene og kontrollene som
viser dem. Tabellen viser bare tester og kontroller som finnes. En test i
`tests/test_suksesskriterier.py` krever at hver test tabellen viser til, finnes,
og at alle fire kriteriene står her.

| Kriterium | Testene og kontrollene som viser det | Det som står igjen |
|---|---|---|
| **Riktige beregninger**: håndlagde kursserier gir forhåndsberegnet styrke og retning, ved hver testkjøring | `tests/test_signalberegning.py::TestSignalstyrke::test_alle_tre_sjekkene_slaar_ut`, `tests/test_signalberegning.py::TestSignalstyrke::test_sjekkene_spriker_gir_blandet`, `tests/test_signalberegning.py::TestSignalstyrke::test_flat_serie_gir_styrke_0_og_ingen_retning`, `tests/test_signalberegning.py::TestStyrke::test_styrke_er_summen_av_absoluttverdiene`, `tests/test_signalberegning.py::TestRetning::test_alle_utslag_opp_er_positiv`, `tests/test_signalberegning.py::TestRetning::test_alle_utslag_ned_er_negativ`, `tests/test_signalberegning.py::TestRetning::test_sprikende_utslag_er_blandet`, `tests/test_signalberegning.py::TestRetning::test_ingen_utslag_er_ingen`, `tests/test_signalberegning.py::TestJustertKurs::test_signalet_foelger_justert_ikke_ujustert_kurs`, `tests/test_signalberegning.py::TestNoytralsone::test_noeyaktig_paa_grensen_gir_null`, `tests/test_signalberegning.py::TestTerskel::test_styrke_paa_terskelen_skiller_seg_ut` og `tests/test_signalberegning.py::TestMaalingen::test_regelen_paa_maalingene_gir_verdien_sjekken_ga`. Kontrollene: håndregningen for EQNR 05.10 og GJF 02.10 i `malinger.md` §6, håndkontrollen av første utslag på interesse i `malinger.md` §25, mutantpraksisen i §3 og kontrollregningen på ekte data i §4 her | Ingenting. Testene kjøres i CI ved hver push (§2) |
| **Brukerutfall**: minst én person utenfor gruppen gjennomfører hovedflyten og forklarer uoppfordret hvorfor en aksje skiller seg ut, under 5 minutter, uten hjelp | Ingen ennå. Kriteriet måles med en person, ikke med en test | Brukertesten i story 8.1 |
| **KI-forklaringen**: hver KI-tekst som vises, har bestått kontrollen mot grunnlaget, og testene viser at feil stoppes. Én ukes drift er logget | Ingen ennå. KI-laget er ikke bygget | Kontrollen i FR-603 (story 10.2), loggen i FR-604 (story 4.2 og 4.3), visningen (story 10.3) og målingen av bidraget (story 10.4) |
| **Kjørbar for andre**: README-oppskriften fullføres gratis på en ren maskin, uten gruppens nøkler: demoen uten konto, og den ekte versjonen med egen gratiskonto hos EODHD | `tests/test_demo.py::TestDemokommandoen::test_lages_uten_nett_og_uten_noekkel`, `tests/test_demo.py::TestSidene::test_bryteren_med_demobase_viser_eksempeltall`, `tests/test_docker.py::TestImaget::test_ingen_noekkel_i_imaget`, `tests/test_docker.py::TestReadme::test_kommandoene_er_de_samme_som_i_koden_og_compose`, `tests/test_docker.py::TestReadme::test_readme_proeven_har_hver_kommando` og `tests/test_readme.py::test_hver_lenke_i_readme_peker_paa_noe_som_finnes`. Kontrollen: README-prøven i §9, Prøve 1 (demoen uten nøkkel) og Prøve 2 (den ekte versjonen med egen nøkkel) | Ingen av prøvene i §9 er gjort ennå |

*Lagt til 2026-10-13:* håndregningen for TEL 08.10, en dag med utslag på
interesse, står i `malinger.md` §6, ved siden av EQNR 05.10 og GJF 02.10.

*Lagt til 2026-10-16:* raden «KI-forklaringen» sier «KI-laget er ikke bygget». Det stemte 13.10, men nå finnes testene for kontrollen, loggen og visningen. Kontrollen i FR-603 (story 10.2a, PR #48, `77ebf31`): `tests/test_ki_modell.py`, med `TestKontrollen` og `TestRaden`. Loggen i FR-604 (story 4.2 og 4.3): `tests/test_kilogg.py`, der kontrakttestene kjøres mot både minnet og SQLite, og `tests/test_kilogg_sqlite.py`. Visningen (story 10.3, PR #50 og #51): `tests/test_ki_visning.py`, med `TestSiden::test_vakten_paa_siden` og `TestGrunnenPaaSiden`. Talt 16.10: 207 tester i `test_ki_modell.py`, 106 i `test_kilogg.py`, 49 i `test_kilogg_sqlite.py` og 67 i `test_ki_visning.py`. Teksten lages ennå ikke i hentingen (story 10.2b, PR #49, ikke flettet), så ingen KI-tekst er laget med ekte data. Én ukes logget drift begynner når PR #49 er flettet, og målingen av bidraget er story 10.4.

*Lagt til 2026-10-23 kl. 14:51:* raden «Brukerutfall»: opplegget for brukertesten står i `spec-8-1-brukertesten.md`, og skjemaet er `docs/brukertest.md`. Testen tas neste uke, med story 10.4 rett etter, med samme person og samme aksje (gruppens svar 23.10 kl. 12:29). Kriteriet er ikke målt ennå.

*Rettet 2026-11-16 (story 9.14):* brukertesten ble tatt 10.11 med én person og den ekte versjonen. Personen brukte over 5 minutter, så kriteriet «Brukerutfall» er målt og ikke nådd (`docs/brukertest.md`, SM-1 i §7 i PRD-en). Raden over sier «Ingen ennå». Brukertest 2 måler det på nytt.

*Lagt til 2026-11-13 (tillegg 24, story 10.4):* raden «KI-forklaringen»: én ukes drift er logget. KI-loggen har 19 kvelder, alle børsdagene fra 19.10 til 12.11, telt fra `ki_logg` med `mode=ro` og samme sha256 før og etter. 294 tekster om aksjene ble laget, 288 besto kontrollen i FR-603 og 6 ble stoppet (3 kvelden 11.11 med versjon 5 og 3 kvelden 12.11 med versjon 6), med versjon 2 av instruksjonen 19.10–23.10, versjon 3 26.10–06.11, versjon 5 09.11–11.11 og versjon 6 12.11. De 4 tekstene om dagen (09.11–12.11, `dag-1` og `dag-2`) besto. Tallene for hver kveld står under del B i `docs/brukertest.md`.

*Lagt til 2026-12-14 (gruppens svar kl. 13:15):* raden «Brukerutfall»: brukertest 2 ble tatt 05.12, og forklaringen kom etter 8 minutter, så kriteriet var ikke nådd. Brukertest 3 ble tatt 13.12 i demoen, og personen forklarte under 5 minutter, «men det holdt så vidt», så kriteriet er nådd. Kilden er `docs/brukertest.md` («Brukertest 2» og «Resultatet 13.12 (brukertest 3)») og SM-1 i §7 i PRD-en, med statusen i `prd-endringslogg.md` 14.12.

*Lagt til 2026-12-15 (gruppens svar kl. 00:46, rådet anbefalte det):* Gjennomgangen og mutasjonsprøven for 8.49 er ikke ført med tall; storyen er flettet etter grønn CI og gruppens godkjenning. Flettet i `20fd2aef` (#227) 14.12 kl. 22:20, med CI grønn i alle fire jobbene.

*Lagt til 2026-12-14 (gruppens svar kl. 13:15):* raden «KI-forklaringen»: story 8.51 (PR #220, `68854902`) laster modellen før tekstene lages og venter til den er klar. Kjøringen mot en kopi av en kopi av basen 14.12 ga 18 bestått, 0 stoppet og 0 feilet. Kveldens kjøring kl. 22 er den første prøven i drift.

## 11. Feil vi fant og rettet

*Lagt til 2026-10-17.* Tolv eksempler fra repoet, med minst ett for hver måte en feil ble funnet. «Rettet i» er commiten på main. Ble PR-en squash-flettet, står grencommiten i parentes, og den finnes i PR-en på GitHub. En mutant som overlevde, viser et hull i testene, ikke nødvendigvis en feil i koden.

| # | Hva var feil | Funnet av | Rettet i | Testen som passer på nå |
|---|---|---|---|---|
| 1 | Nøkkelen kunne stå i feilteksten fra `requests`, fordi adressen med `api_token` står i teksten | **En test:** de nye testene ble kjørt mot koden før rettingen, og HTTP-testen feilet med adressen og den falske nøkkelen i teksten (`S/spec-2-0-…`, linje 75) | `4b65a3c` (#6) | `tests/test_fetch_prices.py::TestNoekkelenLekkerIkke::test_http_feil_gir_statuskode_uten_adresse` |
| 2 | Ingen test viste at to migreringer samtidig bare kjører `0001` én gang: `BEGIN` i stedet for `BEGIN IMMEDIATE` ga ingen feil | **En mutant** som overlevde i 1.5b (§3) | `9aa6131` (#14) | `tests/test_migrering.py::TestToMigratorerOverlapper::test_begge_lykkes_og_0001_kjoeres_en_gang` |
| 3 | Ingen test fanget at et nytt forsøk fredag kveld kunne skrive raden etter midnatt (M10), eller at et forsøk uten kall laget en tom fil (M20) | **Mutanter** som overlevde første kjøring i 2.3b | `c3d6660` (#28, `bf41134`) | `tests/test_fetch_prices.py::TestNyttForsoekEtterMutantene::test_fredag_over_midnatt_skriver_ingen_rad` og `tests/test_fetch_prices.py::TestNyttForsoekEtterMutantene::test_ingen_kall_gir_ingen_fil` |
| 4 | uv lastet ned sin egen Python i imaget (I5) | **En mutant** som overlevde i 3.1 | `a2ecee8` (#23), med `UV_PYTHON_DOWNLOADS=never` | `tests/test_docker.py::TestImaget::test_uv_laster_aldri_ned_en_egen_python` |
| 5 | Grunnlaget til KI sjekket ikke at retningen er en av de fire i lista (GR2) | **En mutant** som overlevde i 10.1 | `6855861` (#47, `2ae86b4`) | `tests/test_ki_grunnlag.py::TestKontrollen::test_retning_utenfor_den_lukkede_lista` |
| 6 | En henting som snudde rådataene på stedet, ville ikke blitt fanget | **En linse** i gjennomgangen av 1.8 (BH5 og ECH1, §3) | `5c316e8` (#10) | `tests/test_fetch_prices.py::TestHentUniverset::test_raadataene_lagres_uendret` |
| 7 | En `Indeks` med symbolet til en aksje ble godtatt av porten | **En linse** i gjennomgangen av 2.8a (ECH) | `1d3a21d` (#56) | `tests/test_indeks.py::TestPorten::test_en_aksje_avvises_ogsaa_naar_den_er_gitt_som_indeks` |
| 8 | Feilet en aksje og indeksen samme kveld, kunne et nytt forsøk som rettet aksjen, avslutte kvelden med kode 0 | **En linse** i gjennomgangen av kode 3 (BH4 og ECH2, `S/spec-2-8b-…`) | `bcac2b5` (#57, `a15f234`) | `tests/test_fetch_prices.py::TestKode3EtterGjennomgangen::test_et_nytt_forsoek_etter_en_aksje_og_indeksen_gir_kode_3` |
| 9 | En rad i indeksen som ikke kunne tolkes, ville gitt feilsiden (500) i stedet for tabellen | **En linse** i gjennomgangen av 2.9 (ECH1, ECH5 og BH4, `S/spec-2-9-…`) | `b44284f` (#59, `5539e4a`) | `tests/test_app.py::TestHovedindeksenPaaForsiden::test_en_rad_som_ikke_kan_tolkes_stopper_ikke_siden` |
| 10 | Sjekken av basen før kallene falt bort når basen sto en versjon bak, og bare filvakten holdt | **Utskriften fra den ekte hentingen** 16.10 kl. 22:10: «Basen ose.db kunne ikke leses (RuntimeError). Henter likevel» (`D/2026-10-16.md`) | `bcac2b5` (#57, `1610a24`) | `tests/test_fetch_prices.py::TestSjekkenLeserEnBaseEnVersjonBak::test_de_tre_sjekkene_virker_en_versjon_bak_og_fila_er_uendret` |
| 11 | Kontrollen stoppet 9 av 15 KI-tekster på regel 4 («skyldes» og «indikerer»), også der ordet bare forklarte regelen | **Kontrollen av KI-teksten** i prøvekjøringen 16.10 (`malinger.md` §32) | `cafe067` (#55), prompten versjon 2. I prøvekjøringen etter besto 15 av 15 (§34) | `tests/test_ki_modell.py::TestPrompten::test_regelen_forklares_med_fordi` og `tests/test_ki_modell.py::TestPrompten::test_versjonen_foelger_teksten` |
| 12 | I «Kom i gang» ble ZIP-fila dratt inn i stedet for mappa, mellomrommet etter `cd` manglet, «Cannot find path» hadde ikke noe svar, og det var uklart hvor kommandoen limes inn og hvor kopi-ikonet er | **Vår egen gjennomgang** av «Kom i gang» 16.10 kl. 20:40–21:11 (under story 3.3 i `epics.md`) | **Ikke rettet ennå.** Det bygges i README-PR-en søndag 18.10 | Ingen ennå |

*Rettet 2026-11-16 (story 9.14):* rad 12 sier «Ikke rettet ennå». De fire tingene ble rettet i README-PR-en, story 3.3c, flettet i `fdaf403` (PR #66), som linja 18.10 i §13 sier.

## 12. Feilhåndtering, validering av input og hemmeligheter

*Lagt til 2026-10-17.* Hva appen gjør når noe mangler eller er feil, og hvordan nøkkelen holdes ute, med testene som viser det.

- **Nøkkelen står aldri i koden eller i repoet.** `.env` holdes ute av `.gitignore`, og ingenting av det er sporet i git: `tests/test_ryddighet.py::test_gitignore_holder_ute_noekler_data_og_private_mapper` og `tests/test_ryddighet.py::test_ingenting_av_det_er_sporet_i_git`.
- **Nøkkelen står aldri i imaget,** og bare tjenesten som henter, får den: `tests/test_docker.py::TestImaget::test_ingen_noekkel_i_imaget`, `tests/test_docker.py::TestCompose::test_bare_hent_har_noekkelen` og `tests/test_docker.py::TestOllama::test_ingen_noekkel_i_compose`.
- **Nøkkelen står aldri i utskriften eller i fila.** Feilene fra `requests` vaskes, også når nøkkelen er URL-kodet: `tests/test_fetch_prices.py::TestNoekkelenLekkerIkke::test_http_feil_gir_statuskode_uten_adresse`, `tests/test_fetch_prices.py::TestNoekkelenLekkerIkke::test_hent_universet_fjerner_noekkelen_fra_enhver_feil` og `tests/test_fetch_prices.py::TestNoekkelenLekkerIkke::test_url_kodet_noekkel_fjernes_ogsaa`.
- **CI kjører uten hemmeligheter.** Arbeidsflyten har `permissions: contents: read` og ingen `secrets.`. Det har ingen test, og står i §6.
- **Webserveren gjør ingen nettkall,** og importerer verken hentingen eller en modell: `tests/test_app.py::test_rutene_gjoer_ingen_nettverkskall`, `tests/test_konsumentene.py::test_webserveren_importerer_ikke_hentingen` og `tests/test_ki_visning.py::test_webserveren_importerer_ingen_modell`.
- **Sidene når basen mangler, er tom eller feiler.** En tom base gir en beskjed med kommandoen som henter, og en base som er nyere enn koden eller feiler under lesingen, gir 503 med grunnen og uten stier. En base som mangler, lages ikke av siden som leser: `tests/test_app.py::test_uten_kilde_viser_beskjed_i_stedet_for_aa_feile`, `tests/test_app.py::TestBasenIWebserveren::test_tom_base_gir_tom_tilstand_med_kommandoen`, `tests/test_app.py::TestBasenIWebserveren::test_basen_nyere_enn_koden_gir_503_med_grunnen`, `tests/test_app.py::TestBasenIWebserveren::test_feilsiden_viser_ingen_stier`, `tests/test_app.py::TestVurderingenIDetaljen::test_feil_i_spoerringen_gir_503_paa_begge_rutene` og `tests/test_lagring_sqlite.py::TestAapneBaseUtenMigrering::test_en_base_som_mangler_lages_ikke`.
- **Sidene når indeksen mangler eller ikke kan leses.** Delen sier det, og tabellen vises (NFR-03): `tests/test_app.py::TestHovedindeksenPaaForsiden::test_uten_indeks_sier_siden_det_og_tabellen_vises`, `tests/test_app.py::TestHovedindeksenPaaForsiden::test_en_indeks_som_ikke_kan_leses_stopper_ikke_siden` og `tests/test_app.py::TestHovedindeksenPaaForsiden::test_en_rad_som_ikke_kan_tolkes_stopper_ikke_siden`.
- **Validering av input.** En kursrad med et tall som ikke er endelig, avvises, og et svar med feil form gir en feil for den ene aksjen, mens de andre hentes (AD-15). En ukjent sortering i adressen gir standardrekkefølgen, og et ukjent eller uleselig symbol gir 404. Det gamle navnet på flagget avvises: `tests/test_kurslager.py::TestKursrad::test_ikke_endelige_tall_avvises`, `tests/test_fetch_prices.py::TestSvarMedFeilForm::test_feil_form_gir_feil_for_symbolet_og_de_andre_hentes`, `tests/test_fetch_prices.py::TestSvarMedFeilForm::test_ingen_aksje_forsvinner_uten_aa_staa_i_feil`, `tests/test_markedsoversikt.py::TestSorteringVedKlikk::test_ukjent_i_adressen_gir_ingen_sortering`, `tests/test_app.py::TestAksjedetalj::test_ukjent_symbol_gir_404`, `tests/test_app.py::TestAksjedetalj::test_uleselig_symbol_gir_404` og `tests/test_fetch_prices.py::TestTidskontrollen::test_det_gamle_flaggnavnet_godtas_ikke`.
  *Rettet 2026-10-23 (story 8.6, gruppens svar kl. 09:24, b; gjennomgangen VG2):* et uleselig symbol gir 404 bare når basen ikke har en eneste kurs, som før første henting. En aksje i lista uten kurser i en base med andre kurser svarer 200 med en beskjed: `tests/test_app.py::test_uleselig_symbol_navngis_i_fotnoten` og `tests/test_boersometer.py::TestSvaretKl0924::test_aksjesiden_uten_kurser_svarer_200_med_beskjed`.
- **Kvoten leses før kallene.** Nøkkelen og kvoten kommer før første kall, og en kvote som ikke holder, gir 0 kall: `tests/test_fetch_prices.py::TestRekkefoelgen::test_noekkelen_og_kvoten_kommer_foer_foerste_kall`, `tests/test_fetch_prices.py::TestKvoten::test_under_15_uten_nok_bonus_gir_0_kall_og_kode_1` og `tests/test_fetch_prices.py::TestKvoten::test_15_igjen_holder_ikke_for_16_uten_bonus`.
- **Vaktene mot demobasen.** Hentingen nekter en demobase før alt annet, og demokommandoen nekter en ekte base og en tom fil: `tests/test_demo.py::TestVaktene::test_hentingen_nekter_en_demobase_foer_alt_annet`, `tests/test_demo.py::TestVaktene::test_demokommandoen_nekter_en_ekte_base` og `tests/test_demo.py::TestVaktene::test_demokommandoen_nekter_en_tom_fil`.

## 13. Manuelle tester og testplaner

*Lagt til 2026-10-17.* Det som er prøvd for hånd eller er planlagt, med dato og resultat der det finnes.

| Hva | Dato | Resultat | Kilde |
|---|---|---|---|
| README-prøven, Prøve 1 (demoen uten nøkkel), Prøve 2 (den ekte versjonen med egen nøkkel) og Prøve 3 (den lokale modellen) | Ikke tatt. Tas senest én uke før innleveringen | Ingen ennå | §9 |
| Kontrollregningen av de tre sjekkene i et regneark | Dagene 05.10 (EQNR), 02.10 (GJF, utslag på bevegelse) og 08.10 (TEL, utslag på interesse), ført 06.10 og 13.10 | De fire målingene, de tre verdiene, styrken og retningen i regnearket er like det appen lagret | `malinger.md` §6; §6 og §10 her |
| Kursene mot Oslo Børs, for hånd | OSEBX 01.10 | Sluttverdien for OSEBX er kontrollert én gang. Kontrollen av aksjene gjenstår | `malinger.md` §6 og §14 |
| Navnene i demoen mot lista hos Euronext, for hånd | 10.10 kl. 12:25 | Kontrollert av en av oss, og av rådet med et søk på nettet samme dag. Resultatet per navn står ikke i kommentaren | kommentaren ved `DEMOUNIVERS` i `src/demo.py` |
| `DEMIX` og «Demoindeksen» mot lista hos Euronext, for hånd | 17.10 kl. 00:25 | Verken symbolet eller navnet finnes der, og PR #56 ble flettet | `S/spec-2-8a-indeks-tabellen-og-porten.md` |
| Vår egen gjennomgang av «Kom i gang», som en som aldri har gjort det | 16.10 kl. 20:40–21:11 | Fire ting som ingen test fant (§11, eksempel 12). De bygges i README-PR-en søndag 18.10 | under story 3.3 i `epics.md`; `docs/reflection-log.md`, 16.10 |
| Gruppens gjennomgang av «Kom i gang» for demoen på egen PC | 21.10, steg 1–5 kl. 22:19–22:34 og steg 6–7 til kl. 23:44 | Demoen startet, sidene ble gått gjennom, og demoen ble stoppet, så steg 1–7 er gått gjennom. Steg 2–4 var vanskeligst: PowerShell sto i den ytre mappa, som hadde fått et nummer etter flere nedlastinger, og ga «no configuration file provided: not found». Det ble løst med `cd` i samme vindu kl. 22:34. Første gang åpnet ikke siden seg i nettleseren, og grunnen er ikke kjent. 49 funn fra gjennomgangen og 13 forskjeller mot designtavla står som U8–U69, og seks avgjørelser kom samme kveld | `docs/ux-logg.md`, «Åpne funn før brukertesten», U8–U69; avgjørelsene 21.10 kl. 22:47–23:51 under «Prioritering» i `epics.md` |
| PowerShell fra adressefeltet i Filutforsker, i den innerste mappa (steg 3 etter 3.3i) | 22.10 kl. 17:42, på maskinen repoet ligger på: Windows 11 Home, versjon 25H2 (build 26200), slått opp med `Get-CimInstance Win32_OperatingSystem` | PowerShell åpnet i mappa, og `dir` viste `README.md` og `compose.yaml` | gruppens svar 22.10 kl. 17:42 under story 3.3 i `epics.md`; `S/spec-3-3i-readme-rettingen-etter-demoen.md` |
| Prøvekjøringene av KI-teksten mot en kopi av basen | 16.10 kl. 22:26–22:27 og kl. 23:43–23:44 | 6 av 15 besto med prompten versjon 1, og 15 av 15 med versjon 2 | `malinger.md` §32 og §34 |
| Grensen kl. 21:00: fire aksjer hentes på nytt og sammenlignes med kursfila | Planlagt mandag 19.10, etter kl. 22 | Ingen ennå | beslutningen 17.10 kl. 22:00 under story 2.3 i `epics.md` |
| Brukertesten (story 8.1) | Ikke tatt | Ingen ennå. Den måler også suksesskriteriet «Brukerutfall» (§10) | `sprint-status.yaml`, 8-1 i backlog |

*Lagt til 2026-10-20:* raden «Grensen kl. 21:00»: målingen ble tatt 19.10 etter kl. 22 (`malinger.md` §37). MOWI, GJF og AKRBP var like kursfila fra kl. 21 i alle sju feltene, og DNO var ulik i `volume`. Grensen er kl. 22:00 igjen fra 20.10 (gruppens svar 19.10 kl. 22:19 under story 2.3). Raden i tabellen er ikke endret.

*Lagt til 2026-10-18 (gruppens svar kl. 00:03):* README-prøven i første rad tas første gang i uke 43 (19.–25.10), etter at de to README-PR-ene er flettet: Prøve 1, og Prøve 2 samtidig hvis testeren har egen gratiskonto. Den tas på nytt senest én uke før innleveringen, med ZIP-fila som leveres (§9).

*Rettet 2026-10-21 kl. 18:33:* Linja over om README-prøven i uke 43 (gruppens svar 18.10 kl. 00:03) gjelder ikke lenger. Prøven på en ren maskin er utsatt til v1 er ferdig bygget, etter avgjørelsen 2026-10-21 kl. 18:33 under «Prioritering» og story 3.3 i `epics.md`.

*Avgjort 2026-10-21 kl. 18:33 (gruppens svar):* README-prøven på en ren maskin er utsatt til v1 er ferdig bygget, fordi flere deler skal inn (historikken 2.7b, som ble flettet i `d4c2441` kl. 17:58 samme dag, og egne nøkler 10.7), og prøven skal gjelde den appen som leveres. Gruppen har kjørt oppskriften på egen maskin, og den virker. Den siste daterte gjennomgangen på egen maskin som står i repoet, er 16.10 kl. 20:40–21:11, under story 3.3 i `epics.md` (avgjørelsen 16.10 kl. 21:16), i tabellen i §13 i `docs/kvalitetssikring.md` og i `docs/reflection-log.md` 16.10. Den fant fire ting, som ble rettet i `fdaf403`, PR #66, 18.10. Prøven på en ren maskin er fortsatt funksjonsstoppen, senest én uke før innleveringen (svaret 19.10 kl. 14:48), og 3.4 står i review til den er tatt.

*Lagt til 2026-10-18 kl. 15:41 (story 3.3c, ECH16 i triagen):* README-en har nå tre skjermbilder i «Kom i gang», fra gruppens gjennomgang 16.10 kl. 20:40–21:11 (raden i tabellen over): «Engine running» i steg 1, menyen under «Code» med «Download ZIP» i steg 2, og PowerShell med mappenavnet foran `>` i steg 4. De ligger i `docs/bilder/readme/` og viser ikke appen. Demoen står før den ekte versjonen, og de fire tingene gjennomgangen fant, er rettet. Flettet i `fdaf403`, PR #66.

*Lagt til 2026-10-23 kl. 14:51:* raden «Brukertesten (story 8.1)»: opplegget står i `spec-8-1-brukertesten.md`, med story 10.4 i samme økt (gruppens svar 23.10 kl. 12:29), og skjemaet er `docs/brukertest.md`. Testen er ikke tatt, og tas neste uke. 8-1 og 10-4 er ready-for-dev i `sprint-status.yaml`.

*Rettet 2026-11-16 (story 9.14):* raden «Brukertesten (story 8.1)» sier «Ikke tatt» og «8-1 i backlog». Testen ble tatt 10.11, og 8-1 er done i `sprint-status.yaml` (PR #140, `10265324`).

## Vedlegg: hver mutant

Én linje per mutant: storyen, mutanten slik kilden beskriver den, testene som
fanget den, og kilden. Der kilden ikke navngir mutanten eller testen, står
det. Linjene er hentet fra spesifikasjonene og commitmeldingene 03.10.

| Story | Mutanten | Fanget av | Kilde |
|---|---|---|---|
| 1.1 | `_kjoer` byttet midlertidig til `executescript()` | 3 av 6 i `TestFeilMidtveis`, av riktig grunn; versjonsradtesten alene fanget den ikke | `57a83c5`; architecture-memlog `.memlog.md:74` |
| 1.2 | `dict` sluppet inn i lageret | fanget, ikke navngitt i kilden | `a796214`; architecture-memlog `.memlog.md:75` |
| 1.2 | tekst som dato | fanget, ikke navngitt i kilden | `a796214`; architecture-memlog `.memlog.md:75` |
| 1.2 | `hentet` uten tidssone | fanget, ikke navngitt i kilden | `a796214`; architecture-memlog `.memlog.md:75` |
| 1.2 | `Kursrad` uten `isfinite` | de seks nye avvisningstestene (NaN, inf, -inf i begge feltene), ingen andre | `60f2f2b` |
| 1.2 | sju mutanter for `UgyldigKursrad`, ikke navngitt i kilden | alle fanget; testene ikke navngitt i kilden | `54696d9` |
| 1.3 | autocommit per setning (ingen `BEGIN`/`COMMIT`) | `test_to_rader_med_samme_dato_avvises[sqlite]` alene | `f4fada0`; architecture-memlog `.memlog.md:77` |
| 1.3 | skjøter (ingen `DELETE`) | `test_erstatt_serie_erstatter_ikke_skjoeter[sqlite]` alene | `f4fada0`; architecture-memlog `.memlog.md:77` |
| 1.3 | tom serie sluppet gjennom | 4 tester: begge tom-serie-testene i begge lagre | `f4fada0`; `36cb171` |
| 1.3 | første transaksjonsmutant: fjernet `BEGIN`, beholdt `COMMIT` | forkastet: 17 tester feilet av feil grunn («no transaction is active»); laget på nytt | `f4fada0`; architecture-memlog `.memlog.md:77` |
| 1.4a | `rad.get("adjusted_close", rad["close"])` i `kursrad_fra_eodhd` («Ville feilet hvis») | 3 tester, ikke navngitt i kilden | `spec-1-4a-*.md:73` (Implementation Notes) |
| 1.4a | like datoer slipper gjennom | 1 test, ikke navngitt i kilden | `spec-1-4a-*.md:73` |
| 1.4a | tid uten serie | 22 tester, blant dem «hvis og bare hvis»-testen (ukjent symbol gir tid) | `spec-1-4a-*.md:73`; triage rad 6, `:88` |
| 1.4a | `hentet` uten sone gir likevel serier | 6 tester, ikke navngitt i kilden | `spec-1-4a-*.md:73` |
| 1.4b | `slutt` i stedet for `justert_slutt` i `signalberegning` | fanget («alle fanget»), testene ikke navngitt i kilden | `spec-1-4b-*.md:78` (AC); `c5efd05` |
| 1.4b | `slutt` i stedet for `justert_slutt` i `endring_i_prosent` | fanget («alle fanget»), testene ikke navngitt i kilden | `spec-1-4b-*.md:78` (AC); `c5efd05` |
| 1.4b | `slutt` i stedet for `justert_slutt` i `bygg_punkter` | fanget («alle fanget»), testene ikke navngitt i kilden | `spec-1-4b-*.md:78` (AC); `c5efd05` |
| 1.4b | tre til, ifølge refleksjonsloggen 25.09 («Seks mutanter») | ikke navngitt i kilden | docs/reflection-log.md:2260 |
| 1.4c | sidens tidsstempel er det nyeste | 2 tester, ikke navngitt; fanget også etter rettelsene | `spec-1-4c-*.md:95–96` |
| 1.4c | UTC vises i stedet for norsk tid | 11 tester, ikke navngitt; fanget også etter rettelsene | `spec-1-4c-*.md:95–96` |
| 1.4c | radens tidsstempel vises aldri | 1 test, ikke navngitt; fanget også etter rettelsene | `spec-1-4c-*.md:95–96` |
| 1.4c | fast +2 timer i stedet for `Europe/Oslo` | 3 tester, ikke navngitt; fanget også etter rettelsene | `spec-1-4c-*.md:95–96`; reflection-log.md:2302 |
| 1.5 | `nyeste_snapshot` velger med `max` over `(dato, sti)` | 2 tester, ikke navngitt i kilden | `spec-1-5-*.md:92` |
| 1.5 | `app.py` kaller `nyeste_snapshot()` direkte | 3 tester (vakten), ikke navngitt i kilden | `spec-1-5-*.md:92` |
| 1.5 | `"adjusted_close"` lagt tilbake i `kursdata.py` | 2 tester, ikke navngitt i kilden | `spec-1-5-*.md:92` |
| 1.5 | `kursdata.py` importerer en adapter | `test_porten_importerer_verken_io_eller_adapter`; import på modulnivå gir i tillegg sirkulær import | `spec-1-5-*.md:92` |
| 1.5 | `app.py` gir `DATA_KATALOG` til `nyeste_leser` selv (femte, etter gjennomgangen) | vakten for `app.py` | `spec-1-5-*.md:93` |
| 1.5b | filnavnsjekken fjernet (a) | testene for punktet, ikke navngitt i kilden | `spec-1-5b-*.md:196` (Design Notes), `:97` |
| 1.5b | forhåndssjekken fjernet (b) | testene for `COMMIT` | `spec-1-5b-*.md:196`, `:97` |
| 1.5b | forhåndssjekken ser på hele setningen, ikke første ord (b) | triggertesten | `spec-1-5b-*.md:196`, `:97` |
| 1.5b | sjekken skiller store og små bokstaver (b) | testen med «commit;» | `spec-1-5b-*.md:196`, `:97` |
| 1.5b | `in_transaction`-sjekken fjernet, forhåndssjekken slått av (b) | testen for ekstra sikring | `spec-1-5b-*.md:196`, `:97` |
| 1.5b | `TRANSAKSJONSORD = {"COMMIT"}` (b) | overlevde først; rettet med `test_alle_seks_transaksjonsordene_avvises` (utfallet etterpå ikke ført) | `spec-1-5b-*.md:130` (BH5), `:92` |
| 1.5b | `ROLLBACK` fjernet etter avvisning | overlevde først, fanget av tre tester etter `assert not base.in_transaction` | `spec-1-5b-*.md:146` (VG1) |
| 1.5b | kravet tilbake til `versjon < 1` (c) | testen for eldre versjon | `spec-1-5b-*.md:106`, `:196` |
| 1.5b | kontrollen av nyere base fjernet, `!=` → `<` (c) | overlevde først, fanget etter ny test for nyere versjon | `spec-1-5b-*.md:107`, `:158` (2-BH2) |
| 1.5b | `MigrasjonsFeil` pakkes ikke inn | testen for katalog som ikke er i orden | `spec-1-5b-*.md:108` |
| 1.5b | `siste_versjon` teller `.sql`-filer med `glob` | `TestSisteVersjon` og testen for katalog som ikke er i orden; fanget etter rettelsen 2-VG2 | `spec-1-5b-*.md:109`, `:176` |
| 1.5b | `COMMIT` før skrivingen til `kursserie` (d) | begge d-testene; de gamle testene besto | `spec-1-5b-*.md:110`, `:191–194` |
| 1.5b | `CREATE TABLE skjema_versjon` før `BEGIN` (h, første test) | den nye h-testen; de gamle testene besto | `spec-1-5b-*.md:192–194` |
| 1.5b | adapteren lager en tabell før kontrollen (h, andre test) | h-testen; den gamle h-testen fra `f5516d5` besto | `spec-1-5b-*.md:111`, `:193` |
| 1.5b | hashsjekken fjernet (e) | testene for punktet, ikke navngitt i kilden | `spec-1-5b-*.md:196`, `:97` |
| 1.5b | LF-normaliseringen fjernet (e) | overlevde: linjen var overflødig og er fjernet | `spec-1-5b-*.md:94` |
| 1.5b | `_tekst` leser rå bytes (e) | CRLF-testen | `spec-1-5b-*.md:94` |
| 1.5b | `BEGIN IMMEDIATE` byttet med `BEGIN`, lest utenfor (f) | overlevde; utsatt (`deferred-work.md`), fanget i 2.1b av `TestToMigratorerOverlapper` (`9aa6131`) | `spec-1-5b-*.md:97`, `:148` (VG3) |
| 1.5b | tilbake til `glob("*.sql")` (g) | overlevde på Windows; på Linux (Docker) `TestKatalogkontrollen::test_stor_filendelse_avvises_likt_paa_alle_plattformer` | `spec-1-5b-*.md:97` |
| 1.6 | B1: 2026-04-06 fjernet fra `STENGT` | påsketesten for 04-06 og testen mot dokumentet | `spec-1-6-*.md:115` |
| 1.6 | B2: 2026-04-01 lagt til i `STENGT` | halvdagstesten, påsketestene og testen mot dokumentet | `spec-1-6-*.md:116` |
| 1.6 | B3: årsvakten fjernet | 2026-01-01-testen og begge testene for dager utenfor 2026 | `spec-1-6-*.md:117` |
| 1.6 | B4: årsvakten sjekker uka rundt nyttår | 2026-01-02-testen; 2026-01-01-testen feiler på meldingen | `spec-1-6-*.md:118` |
| 1.6 | B5: lørdag regnes som hverdag | helgetestene, påsketestene 04-04 til 04-06, testen for 12-26; senere også 2. pinsedag | `spec-1-6-*.md:119`, `:128` |
| 1.6 | B6: datoen regnes i UTC | begge 00:30-testene og testen med tidspunkt i Oslo | `spec-1-6-*.md:120` |
| 1.6 | B7: et tidspunkt godtas som dag | testen for `datetime` | `spec-1-6-*.md:121` |
| 1.6 | B8: sonevakten ser bare på `tzinfo` | overlevde først, fanget etter ny test for en sone uten forskyvning | `spec-1-6-*.md:125`, `:180` (VG1) |
| 1.6 | B9: 2027 i `DEKKEDE_AAR` uten dagene for 2027 | testen for 2027-01-04 og testen for at lista og årene stemmer | `spec-1-6-*.md:126` |
| 1.6 | K1: datokontrollen fjernet | 6 tester (i går, i morgen, lørdag, 00:30 i begge tider, gårsdagens rad neste dag) | `spec-1-6-*.md:139` |
| 1.6 | K1: UTC i stedet for Oslo | begge 00:30-testene og testen for en klokke uten sone | `spec-1-6-*.md:140` |
| 1.6 | K2: `INSERT` uten `ON CONFLICT` | de fire testene for overskriving | `spec-1-6-*.md:141` |
| 1.6 | K3: `endre` i protokollen | testen for protokollen og testen for at adapteren oppfyller den | `spec-1-6-*.md:142` |
| 1.6 | K4: `erstatt_serie` sletter fra `vurdering` | testen for at vurderingen overlever | `spec-1-6-*.md:143` |
| 1.6 | K5: tabellen lages av adapteren | 25 tester (24 i `TestSkjemaet`, åpen transaksjon); senere 28 | `spec-1-6-*.md:144`, `:159` |
| 1.6 | K6: `WHERE` fjernet | testen for grunn over vurdering | `spec-1-6-*.md:145` |
| 1.6 | K6: `WHERE` som stopper vurdering over grunn | testene for vurdering over grunn og grunn over grunn | `spec-1-6-*.md:146` |
| 1.6 | K6: triggerne fjernet | de tre testene for ukjent grunn; senere 4 | `spec-1-6-*.md:147`, `:159` |
| 1.6 | K6: `CHECK` fjernet | 16 tester for enten/eller; senere 17 | `spec-1-6-*.md:148`, `:159` |
| 1.6 | R1: triggerne på `grunn` fjernet | de to testene for sletting og endring | `spec-1-6-*.md:152` |
| 1.6 | R2: retningen kontrolleres ikke mot sjekkene | alle 27 retningstestene | `spec-1-6-*.md:153` |
| 1.6 | R3: `les` kontrollerer ikke symbol og dato | de to testene for `les`; datodelen overlevde først (VG3) | `spec-1-6-*.md:154`, `:209` |
| 1.6 | R4: kursen gjøres ikke om til float | de to testene for store heltall | `spec-1-6-*.md:155` |
| 1.6 | R5: ingen tilbakerulling i `skriv` | overlevde først (VG2), fanget av testen for tilbakerullingen | `spec-1-6-*.md:156`, `:208` |
| 1.6 | R6: `bool` godtas som styrke | overlevde først (VG4), fanget av testen for `styrke=True` | `spec-1-6-*.md:157`, `:210` |
| 1.6 | kontrollen av området 0–3 | forkastet: ekvivalent mutant; kontrollen fjernet, summen dekker den | `spec-1-6-*.md:210` (VG4) |
| 1.6 | `OverflowError` utestet | overlevde først; `10**400` testet etter rettelsen (utfallet etterpå ikke ført) | `spec-1-6-*.md:210` (VG4) |
| 1.7 | T1: styrke 0 som fravær | 3 tester, blant dem testen for styrke 0 og for fire forskjellige verdier | `spec-1-7-*.md:93` |
| 1.7 | T2: `None` for begge fravær | 14 tester, ikke navngitt i kilden | `spec-1-7-*.md:94` |
| 1.7 | T3: fraværene byttet | 11 tester, ikke navngitt i kilden | `spec-1-7-*.md:95` |
| 1.7 | T4: grunn som fravær | 5 tester, blant dem de tre grunnene | `spec-1-7-*.md:96` |
| 1.7 | T5: egen kalender som bare ser på ukedagen | 4 tester (langfredag, julaften, de to årene utenfor lista) | `spec-1-7-*.md:97` |
| 1.7 | T6: fremtiden godtas | de 3 testene for fremtid | `spec-1-7-*.md:98` |
| 1.7 | T7: `er_boersdag` gjetter utenfor lista | 4 tester, i `test_boersdag.py` og `test_tilstand.py` | `spec-1-7-*.md:99` |
| 1.7 | T8: kalenderen før raden | testen for at raden går foran | `spec-1-7-*.md:100` |
| 1.7 | T9: datoen kontrolleres før typen | testen for feil innhold med en dato etter i dag | `spec-1-7-*.md:104`, `:120` (BH7) |
| 1.7 | T10: `tilstand.py` importerer `lagring_sqlite` | vakten mot skallet i `test_konsumentene.py` | `spec-1-7-*.md:105`, `:115` (BH2) |
| 1.8 | M1: hentingen med sin egen regel (`fetch_prices.py` fra baseline) | 30 feil: testene over lista, strukturtesten og strengvakten | `spec-1-8-*.md:94` |
| 1.8 | M2: hentingen hopper over kontrollen og lagrer rådataene | 54 feil: alle 27 i begge testene over lista | `spec-1-8-*.md:95` |
| 1.8 | M3: seriefunksjonen sjekker ikke like datoer | 6 feil, for leseren og hentingen | `spec-1-8-*.md:96` |
| 1.8 | M4: `rader[-1]['date']` tilbake i utskriften | 1 feil: strengvakten for `fetch_prices.py`. Etter ECH2 fanger også utskriftstesten den | `spec-1-8-*.md:97` |
| 1.8 | M5: den oversatte serien lagres | 29 feil: rådatatesten, `test_formatet_kan_leses_av_visningen` og alle 27 gjennom `kjoer` | `spec-1-8-*.md:98` |
| 1.8 | M6: `UgyldigSerie` for `[]` | 2 feil: «tomt svar» i hentingen og testen for funksjonen | `spec-1-8-*.md:99` |
| 1.8 | G2: en 16. aksje i `AKSJEUNIVERS` | de nye testene består (81 av 81); testene fra før G2 gir 5 feil | `spec-1-8-*.md:100`, `:124` (BH8) |
| 1.8 | G3: `quote` fjernet fra `_uten_noekkel` | 1 feil, i sin parametrisering | `spec-1-8-*.md:101` |
| 1.8 | G3: `quote_plus` fjernet fra `_uten_noekkel` | 1 feil, i sin parametrisering | `spec-1-8-*.md:101` |
| 1.8 | G5: `finn_styrke` uten `abs` | 22 feil, 19 i testen over de 27 kombinasjonene | `spec-1-8-*.md:102` |
| 1.8 | G5: `beregn_signal` summerer selv uten `abs` | 4 feil, blant dem de to seriene med negative sjekker i `TestStyrke` | `spec-1-8-*.md:103` |
| 1.8 | en henting som snur rådataene på stedet | overlevde først, fanget etter `copy.deepcopy` og usortert serie i `test_raadataene_lagres_uendret` | `spec-1-8-*.md:121` (BH5/ECH1) |
| 1.9 | M1: MPCC mangler i 0003 | 1 feil: testen mot `AKSJEUNIVERS` | `spec-1-9-*.md:98` |
| 1.9 | M2: `Var Energi` i stedet for `Vår Energi` | 1 feil: testen mot `AKSJEUNIVERS` | `spec-1-9-*.md:99` |
| 1.9 | M2b: EQNR og DNB byttet om | 1 feil: testen mot `AKSJEUNIVERS` | `spec-1-9-*.md:100` |
| 1.9 | M3: INSERT-triggeren på `kurs` mangler (`WHEN 0`) | 5 feil: alle fem ukjente symboler i `kurs`; etter ECH1 også adaptertesten | `spec-1-9-*.md:101`, `:125` |
| 1.9 | M4: triggeren på `kursserie` med `NOT IN` | 1 feil: NULL-testen | `spec-1-9-*.md:102` |
| 1.9 | M5: INSERT-triggeren på `vurdering` mangler | 5 feil, ikke navngitt i kilden | `spec-1-9-*.md:103` |
| 1.9 | M6: UPDATE-triggeren mangler, på `kurs`, `kursserie` og `vurdering` hver for seg | 1 feil hver, ikke navngitt i kilden | `spec-1-9-*.md:104` |
| 1.9 | M7: slettetriggeren sjekker bare `kurs` | 2 feil: rad bare i `kursserie`, og bare i `vurdering` | `spec-1-9-*.md:105` |
| 1.9 | M7b: slettetriggeren mangler | 1 feil: rad bare i `kurs` | `spec-1-9-*.md:106` |
| 1.9 | M8: triggeren for endret symbol mangler | 2 feil: med og uten rader | `spec-1-9-*.md:107` |
| 1.9 | M8b: REPLACE-triggeren for INSERT mangler | 4 feil, ikke navngitt i kilden | `spec-1-9-*.md:108` |
| 1.9 | M8c: REPLACE-triggeren for UPDATE mangler | 1 feil, ikke navngitt i kilden | `spec-1-9-*.md:109` |
| 1.9 | M9: en trigger fra `vurdering` til `kurs` | 55 feil, blant dem AD-18-testene og testene i `test_vurderingslager.py` | `spec-1-9-*.md:110` |
| 1.9 | M10: `except IntegrityError` fjernet i `SqliteKurslager` | 4 feil: adaptertesten og tre eksisterende | `spec-1-9-*.md:111` |
| 1.9 | M11: kontrollen i versjon 2 mangler (`CHECK (1)`) | 3 feil: én per tabell | `spec-1-9-*.md:112` |
| 1.9 | M11b: kontrollen teller ikke `kursserie` | 1 feil, ikke navngitt i kilden | `spec-1-9-*.md:113` |
| 1.9 | uten `AND symbol IS NOT OLD.symbol` (ticker-oppdatering) | ikke prøvd før; 1 feil etter `test_ticker_kan_endres_uten_kollisjon` | `spec-1-9-*.md:123` (VG1/BH6) |
| 1.9 | `NOT IN` i kontrollen i versjon 2 | overlevde først, fanget etter `test_null_i_kursserie_stopper_migrasjonen` (1 feil) | `spec-1-9-*.md:133` (BH7) |
| AD-8 (982b216) | proxy-sperren tatt bort | proxy-testen (`test_proxy_paa_loopback_slipper_ikke_forbi`), ingen andre | `982b216`, commit-meldingen |
| AD-8 (982b216) | DNS-sperren (`socket.getaddrinfo`) tatt bort | DNS-testen (`test_dns_oppslag_blokkeres`), ingen andre | `982b216`, commit-meldingen |
| 2.0 | lag 1 fjernet | HTTP-testen og tilkoblingstesten på `hent_ett_symbol` (navn ikke i kilden) | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:77`, Design Notes `:147` |
| 2.0 | lag 1 bare for `HTTPError` | tilkoblingstesten (navn ikke i kilden) | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:78`, Design Notes `:148` |
| 2.0 | `HTTPError` beholder `response` | testene for kontrollpunktet, ikke navngitt i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:79,90`; triage ECH5 |
| 2.0 | `from None` fjernet for `RequestException` | tilkoblingstesten (triage VG3), navn ikke i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:80,90`; triage VG3 |
| 2.0 | lag 2 fjernet | testen gjennom `hent_universet`, både utskrift og `feil` (navn ikke i kilden) | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:81`, Design Notes `:149` |
| 2.0 | lag 2 uten URL-kodet form | testene for kontrollpunktet, ikke navngitt i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:82,90` |
| 2.0 | sjekken før første kall fjernet | testen «dagens fil finnes» (henteren kalles), navn ikke i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:83`, Design Notes `:150` |
| 2.0 | `"x"` byttet med `"w"` | testen «fil dukker opp under kjøringen», navn ikke i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:84`, Design Notes `:151` |
| 2.0 | kode 1 byttet med `return None` | testene for kontrollpunktet, ikke navngitt i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:85,90` |
| 2.0 | `mkdir` i `kjoer` fjernet | testene for kontrollpunktet, ikke navngitt i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:86,90` |
| 2.0 | kontrollen av formen fjernet | testen med feil form (navn ikke i kilden) | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:87`, Design Notes `:152` |
| 2.0 | bare `date` kontrolleres | testene for kontrollpunktet, ikke navngitt i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:88,90` |
| 2.0 | tomt svar sjekkes før formen | testene for kontrollpunktet, ikke navngitt i kilden | `spec-2-0-hentingen-lekker-ikke-noekkelen.md:89,90` |
| 2.0 | `adjusted_close` fjernet fra `FELT` | overlevde, funnet i kodegjennomgangen av Epic 1 (B-VG1). Koden (`FELT`, `_riktig_form`) ble fjernet i 1.8 (`ba7e019`, G1); ingen egen mutant for den | `kodegjennomgang-epic-1.md:118`; `spec-1-8-hentingen-godtar-bare-det-leseren-kan-lese.md:21` |
| 2.0 | tekstkontrollen av `date` fjernet | overlevde, funnet i kodegjennomgangen av Epic 1 (B-VG1). Koden ble fjernet i 1.8 (`ba7e019`, G1); ingen egen mutant for den | `kodegjennomgang-epic-1.md:118`; `spec-1-8-hentingen-godtar-bare-det-leseren-kan-lese.md:21` |
| 2.0 | en `main` som skriver til en annen katalog | overlevde, funnet i kodegjennomgangen av Epic 1 (B-VG2). Test lagt til i 2.1 (G12): `test_main_skriver_fila_for_norsk_dato_uten_noekkel` | `kodegjennomgang-epic-1.md:119`; `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:91` |
| 2.0 | én av formene (`quote`/`quote_plus`) fjernet fra `_uten_noekkel` | overlevde, funnet i kodegjennomgangen av Epic 1 (B-VG-a). Test lagt til i 1.8 (G3): nøkkel med mellomrom, 1 feil hver | `kodegjennomgang-epic-1.md:120`; `spec-1-8-hentingen-godtar-bare-det-leseren-kan-lese.md:71,101` |
| 2.1 | M1: `hentet` leses fra klokka etter hentingen | 7 feilet; docstringen i `TestBoersdagIOsloTidsstempelIUtc` (`test_filnavn_og_hentet_fra_samme_oeyeblikk`) | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:88,114`; `tests/test_fetch_prices.py:545` |
| 2.1 | M2: `dag = oeyeblikk.date()` (UTC-dagen) | 6 feilet; docstringen i `TestBoersdagIOsloTidsstempelIUtc` | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:89,115`; `tests/test_fetch_prices.py:546` |
| 2.1 | M3: `[:16]` tilbake i `_minutt` | 3 feilet, ikke navngitt i kilden | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:90,116` |
| 2.1 | M4: `_minutt` godtar tidsstempel uten sone | 1 feilet, ikke navngitt i kilden | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:90,117` |
| 2.1 | M5: `date.today()` tilbake i `main` | 2 feilet: G12 (`test_main_skriver_fila_for_norsk_dato_uten_noekkel`) og strengvakten | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:91,118`; `tests/test_fetch_prices.py:616` |
| 2.1 | M6: `dag = oeyeblikk.astimezone().date()` (maskinens sone) | 2 feilet lokalt: strengvakten (`test_ingen_kode_i_src_leser_maskinens_sone`) og øyeblikket uten sone; TZ-testene i CI | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:92,119`; `tests/test_tidssone.py:44` |
| 2.1 | M7: `hentet` i Oslo-tid (`+02:00`) | 7 feilet; fanget av K1 (`TestBoersdagIOsloTidsstempelIUtc`) | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:92,120`; `tests/test_fetch_prices.py:546` |
| 2.1 | `hentet = oeyeblikk.isoformat()` (BH1) | overlevde først (890 passed); etter retting 1 failed: ny rad i matrisen med øyeblikket i Europe/Oslo | `spec-2-1-boersdag-i-oslo-tidsstempel-i-utc.md:124`, triage BH1 `:131` |
| 2.1b | M1: `kjoer` skriver fila i `DATA_KATALOG` (`main` gir `DATA_KATALOG`) | 1 feilet (G12-testen) | `spec-2-1b-basen-aapnes-ett-sted-og-hentingen-skriver-kursene-dit.md:100,132` |
| 2.1b | M2: uten `mkdir` | 14 feilet, blant dem `test_sti_uten_mappe_gir_mappe_og_base_paa_siste_versjon` | `spec-2-1b-….md:101,133`; `tests/test_lagring_sqlite.py:274` |
| 2.1b | M3: uten `migrer` | 52 feilet, blant dem `test_sti_uten_mappe_gir_mappe_og_base_paa_siste_versjon` | `spec-2-1b-….md:101,134`; `tests/test_lagring_sqlite.py:274` |
| 2.1b | M4: `fetch_prices` kaller `sqlite3.connect` selv | 1 feilet (vakten, `test_bare_aapne_base_kobler_til_basen`) | `spec-2-1b-….md:101,135`; `tests/test_konsumentene.py:184` |
| 2.1b | M5: `hentet` fra klokka i stedet for øyeblikket | 6 feilet, blant dem `test_foerste_henting_lager_begge_mappene_og_skriver_15_serier` | `spec-2-1b-….md:102,136`; `tests/test_fetch_prices.py:703` |
| 2.1b | M6: symbolet som feilet, skrives likevel | 2 feilet, blant dem `test_symbol_som_feilet_faar_ingen_rad_i_ny_base` | `spec-2-1b-….md:102,137`; `tests/test_fetch_prices.py:725` |
| 2.1b | M7: basen skrives før fila | 1 feilet (`test_basen_kan_ikke_aapnes_fila_staar_og_kode_1`) | `spec-2-1b-….md:103,138`; `tests/test_fetch_prices.py:773` |
| 2.1b | M8: innlesingen leser nøkkelen | 2 feilet, blant dem `test_innlesing_gir_15_serier_uten_vurdering_noekkel_eller_kall` | `spec-2-1b-….md:104,139`; `tests/test_fetch_prices.py:938` |
| 2.1b | M9: sammenligningen fjernes | 1 feilet (`test_eldre_oeyeblikksbilde_hopper_over_symbolet_og_gir_kode_1`) | `spec-2-1b-….md:105,140`; `tests/test_fetch_prices.py:994` |
| 2.1b | M10: symbolsjekken fjernes fra `kontroller_skriving` | 9 feilet, blant dem `test_symbol_utenfor_universet_avvises` | `spec-2-1b-….md:106,141`; `tests/test_kurslager.py:359` |
| 2.1b | M11: `BEGIN IMMEDIATE` blir `BEGIN` | 1 feilet (overlapptesten, `TestToMigratorerOverlapper`) | `spec-2-1b-….md:107,142`; `tests/test_migrering.py:505` |
| 2.1b | M12: `kjoer` skriver bare symboler som ikke finnes i basen | 3 feilet, blant dem `test_fire_dagers_opphold_fylles_med_15_kall` | `spec-2-1b-….md:108,143`; `tests/test_fetch_prices.py:868` |
| 2.1b | M13: `nyeste_leser` leser `DATA_KATALOG` | 4 feilet, blant dem `test_standardstien_er_raa_katalog_slik_den_er_ved_kallet` | `spec-2-1b-….md:109,144`; `tests/test_lagring_fil.py:153` |
| 2.1b | andre `except BASEFEIL` fjernet (VG1) | feiler nå etter to nye tester (låst base midt i løkka, base nyere enn koden); hvilken som fanget, står ikke | `spec-2-1b-….md:156`, triage VG1; `tests/test_fetch_prices.py:796,817` |
| 2.1b | `BASEFEIL` innsnevret (VG1) | feiler nå etter de samme to nye testene; hvilken som fanget, står ikke | `spec-2-1b-….md:156`, triage VG1 |
| 2.1c | 1. Målingen i prosent | 3 feilet, ikke navngitt i kilden | `spec-2-1c-vurderingen-lagrer-maalingene-bak-de-tre-sjekkene.md:108,143` |
| 2.1c | 2. Målingen avrundet | 1 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 3. CHECK på `trend_avvik` fjernet | 2 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 4. CHECK på `volumforhold` godtar NULL uansett interesse | 2 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 5. Hjelpetabellen fjernet | 2 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 6. `>` → `>=` i interesse | 2 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 7. Porten godtar `None` med interesse 1 | 2 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 8. Porten godtar negativt standardavvik | 1 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 9. En kolonne mangler i `VURDERINGSKOLONNER` | 17 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 10. Fast to desimaler i stedet for `desimaler_mot_grense` | 1 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 11. Medianvolum 0 gir `0.0` | 2 feilet, ikke navngitt i kilden | `spec-2-1c-….md:108,143` |
| 2.1c | 12. CHECK `standardavvik >= 0` fjernet | 1 feilet, ikke navngitt i kilden | `spec-2-1c-….md:48,108,143` |
| 2.1c | 13. CHECK `volumforhold >= 0` fjernet | 1 feilet, ikke navngitt i kilden | `spec-2-1c-….md:48,108,143` |
| 2.5 | M1: `standardavvik` og `dagens_endring` byttet om | 2 feilet, blant dem `test_en_kjoering_skriver_kurser_og_vurderinger_for_alle_femten` | `spec-2-5-vurderingen-skrives-i-samme-kjoering.md:101,136`; `tests/test_fetch_prices.py:1138` |
| 2.5 | M2: Vurderingen regnes før kursene er skrevet | 12 feilet, blant dem `test_vurderingen_er_regnet_av_serien_kjoeringen_selv_lagret` | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1165` |
| 2.5 | M3: Et feilet symbol gir ingen rad | 4 feilet, blant dem `test_symbol_som_feilet_i_hentingen_faar_en_rad_med_grunn` | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1181` |
| 2.5 | M4: Datokontrollen i `vurder` fjernet | 2 feilet, blant dem `test_nyeste_kurs_ikke_fra_dagen_gir_en_rad_med_grunn` | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1219` |
| 2.5 | M5: `ValueError` fanges ikke i `vurder` | 4 feilet, blant dem `test_signal_som_ikke_kan_regnes_gir_en_rad_med_grunn` | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1234` |
| 2.5 | M6: `WHERE`-leddet i `_UPSERT` fjernet | 2 feilet, blant dem `test_grunn_skriver_ikke_over_vurderingen_fra_tidligere_i_dag` | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1266` |
| 2.5 | M7: Datoen leses på nytt for hvert symbol | 1 feilet (`test_midnatt_midt_i_universet_stopper_og_sier_fra`) | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1300` |
| 2.5 | M8a: sjekken før vurderingene fjernet | 2 feilet, blant dem `test_midnatt_foer_vurderingene_stopper_ogsaa_fredag` | `spec-2-5-….md:101`, triage BH8; `tests/test_fetch_prices.py:1326` |
| 2.5 | M8b: `ValueError` fra `skriv` fanges ikke | 1 feilet (`test_midnatt_midt_i_universet_stopper_og_sier_fra`) | `spec-2-5-….md:101`, triage BH8; `tests/test_fetch_prices.py:1301` |
| 2.5 | M9: `les_inn` skriver vurderinger | 2 feilet, blant dem `test_innlesing_skriver_aldri_vurdering` | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1369` |
| 2.5 | M10: `slutt` i utskriften | 1 feilet (`test_utskriften_har_antall_dag_og_grunner_men_ingen_kurser`) | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1397` |
| 2.5 | M11: Vurderingene skrives når basen har feilet | 1 feilet (`test_basen_feiler_ingen_vurdering_og_kode_1`) | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1435` |
| 2.5 | M12: Raden for en stengt dag skrives over | 1 feilet (`test_stengt_dag_lar_raden_fra_foer_staa`) | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1527` |
| 2.5 | M13: Datoen regnes etter kallene | 1 feilet (`test_utenfor_kalenderen_stopper_foer_foerste_kall`) | `spec-2-5-….md:101,136`; `tests/test_fetch_prices.py:1548` |
| 2.5 | M14: `sqlite3`-feilen i vurderingene slipper ut | 1 feilet (`test_basen_feiler_midt_i_vurderingene_kode_1_og_melding`); lagt til etter gjennomgangen | `spec-2-5-….md:101,113,136`; `tests/test_fetch_prices.py:1458` |
| 2.5 | M15: Feil i basen midt i vurderingene gir kode 0 | 1 feilet (`test_basen_feiler_midt_i_vurderingene_kode_1_og_melding`); lagt til etter gjennomgangen | `spec-2-5-….md:101,113,136`; `tests/test_fetch_prices.py:1459` |
| 2.5 | M16: Basen som ikke åpnes for vurderingene, gir kode 0 | 1 feilet, ikke navngitt i kilden; lagt til etter gjennomgangen | `spec-2-5-….md:101,113,136` |
| 8.0 | mutant 1–12, ikke navngitt i kilden (planen ble vist i chatten 30.09, og dagsfila sier ikke hva de var) | 12, alle fanget; mutant 2 først ikke lagt inn (literalt hardt mellomrom), fanget etter `7e7aa54` | `spec-8-0-de-rene-feilene-i-de-to-skjermbildene.md:88`; `33317df` |
| 8.0 | 13: nyeste dato i stedet for eldste over tabellen | fanget av datotestene (to rekkefølger, én eldre rad), ikke navngitt i kilden | `spec-8-0-….md:35,88` |
| 8.0 | 14: tilbakelenken uten understrek | fanget, ikke navngitt i kilden | `spec-8-0-….md:88` |
| 8.0 | 15: endringen farges opp/ned når teksten viser «0,00 %» | `test_endring_som_vises_som_null_har_ingen_farge` | `spec-8-0-….md:104` (triage 6), `:117` |
| 8.0 | 16: tilbakeført aksen i grafen (`"%.0f"`) | aksen i `test_tallene_i_detaljen_er_norske` | `spec-8-0-….md:100` (triage 2), `:117` |
| 8.0 | 17: tilbakeført f-streng i `_interesseforklaring` | `test_interesse_gjennom_beregn_signal` (byttet ut i 2.1c, beslutning 1) | `spec-8-0-….md:99` (triage 1), `:117`; `spec-2-1c-….md:44` |
| 9.0 | `abs` fjernet i `_sorteringsnokkel` | bare `test_absolutt_endring_avgjoer_ved_lik_styrke` | `spec-9-0-fem-tester-sjekker-det-de-lover.md:77` |
| 9.0 | `<=` byttet med `<` i `trend` | bare `test_noeyaktig_paa_grensen_gir_null` | `spec-9-0-….md:78` |
| 9.0 | `naa` i `kjoer` uten tidssone | bare `test_formatet_kan_leses_av_visningen` | `spec-9-0-….md:79` |
| 9.0 | Sluttkursen fjernet fra `aksje.html` | K3-testen (`test_kort_serie_viser_kurs_men_sier_at_signalet_mangler`) og `test_rutene_gjoer_ingen_nettverkskall` | `spec-9-0-….md:43,80` |
| 9.0 | `hent_leser` kaller `requests.get` | `test_rutene_gjoer_ingen_nettverkskall` og de to testene i `TestHentLeser` | `spec-9-0-….md:81` |
| 9.0 | andresortering på navn i stedet for `abs` (BH1) | bare `test_absolutt_endring_avgjoer_ved_lik_styrke`; lagt til etter gjennomgangen | `spec-9-0-….md:82`, triage BH1 `:92` |

### Fra 2.2 til 10.3, én linje per spesifikasjon

*Lagt til 2026-10-17.* Mutantene står med testene som fanget dem, slik spesifikasjonen navngir dem. Der testene er mange, viser linja til tabellen i spesifikasjonen, der hver mutant står med sin test.

| Story | Mutantene | Fanget av | Kilde |
|---|---|---|---|
| 2.2 | M1–M18 | M1 `test_oppstart_med_tom_base_gjoer_ingen_nettkall`, M2 `test_migrer_kjoeres_en_gang_for_to_forespoersler`, M3 `test_tilkoblingen_lukkes_etter_forespoerselen`, M7 `test_en_base_som_mangler_lages_ikke`, M10 og M15 `test_basen_nyere_enn_koden_gir_503_med_grunnen`, M14 `test_slettet_base_lages_paa_nytt`, M16 `test_feilsiden_viser_ingen_stier`, M17 `test_andre_ruter_roerer_ikke_basen`, M18 `test_feil_mens_sidene_leser_gir_503`; resten i tabellen | `S/spec-2-2-…` |
| 2.2b | M1–M15 | M4, M8 og M10 blant andre `test_app_har_ingen_sql_og_regner_ikke_signalet`, M6 `test_styrke_0_vises_som_0`, M9 `test_utenfor_boerskalenderen_gir_tekst_ikke_feil`, M13 `test_dato_etter_i_dag_gir_tekst_ikke_feil`, M15 `test_feil_i_spoerringen_gir_503_paa_begge_rutene`; resten i tabellen | `S/spec-2-2b-…` |
| 2.3 | M1–M8, K1–K4 og V1–V4, så 15 mot hver sin test og B4 | M1 og M5 `TestTidskontrollen::test_boersdag_kl_20_59_59_gir_0_kall_og_nevner_flagget` (før 17.10: `test_boersdag_foer_kl_22_gir_0_kall_og_nevner_flagget`), K1 `test_dagen_regnes_i_gmt_ikke_i_oslo`, K4 `TestRekkefoelgen::test_noekkelen_og_kvoten_kommer_foer_foerste_kall`, V2 `TestVintertid::test_kl_20_59_i_oslo_i_november_nekter` (før 17.10: `test_kl_21_59_i_oslo_i_november_nekter`); resten i tabellen. De to tidstestene fikk nytt navn med grensen kl. 21:00 (`336204f`) | `S/spec-2-3-boersdagskontroll-…` |
| 2.3, kl. 21 | T1–T3 | T1 `test_grensen_er_kl_21`, T2 `test_kl_21_presis_henter`, T3 `test_det_gamle_flaggnavnet_godtas_ikke` | `S/spec-2-3-hentingen-fra-kl-21.md` |
| 2.3, kl. 22 | G1–G2 | G1 `test_boersdag_kl_21_59_59_gir_0_kall_og_nevner_flagget` (i hele fila først `test_grensen_er_kl_22`), G2 `test_kl_22_presis_henter` | `S/spec-2-3-hentingen-fra-kl-22.md` |
| 2.3b | 28 | M1, M2, M6 og M13 `TestNyttForsoek::test_bare_de_som_mangler_hentes_eldste_foerst`, M10 `test_fredag_over_midnatt_skriver_ingen_rad`, M20 `test_ingen_kall_gir_ingen_fil`, M22 `test_dagens_kall_brukt_opp_underveis_stopper`, M23 `test_fil_som_dukker_opp_gir_neste_n`; resten i tabellen | `S/spec-2-3b-…` |
| 2.7a | M1–M3 og N1–N3 | M1 `test_ingen_style_i_malene`, M2 `test_ingen_velger_staar_to_ganger_med_samme_kropp`, M3 `test_fila_svarer_200_fra_lenken_paa_hver_side`, N1 `test_siden_vises_ogsaa_naar_fila_ikke_kan_leses`, N2 `test_de_seks_felles_reglene_staar_en_gang_for_alle_sidene`, N3 `test_velgere_med_ulik_kropp_er_avgrenset_til_hver_sin_side` | `S/spec-2-7a-…` |
| 2.8a | I1–I4 | I1 og I3 `test_serien_byttes_ut_ikke_skjoetes_paa[sqlite]`, I2 `test_en_loerdag_og_en_helligdag_lagres_ikke[minne]`, I4 `test_indeksen_for_alle_demodagene` | `S/spec-2-8a-…` |
| 2.8b | A1, B2–B5, V1, V2, K1–K4 | A1 `test_de_tre_sjekkene_virker_en_versjon_bak_og_fila_er_uendret`, B2 `test_indeksen_lagres_i_indeks_aldri_i_kurs_eller_vurdering`, B3 `test_15_igjen_holder_ikke_for_16_uten_bonus`, B4, K1 og K2 `test_et_feilet_indekskall_stopper_ikke_aksjene[feil]`, B5 `test_bare_de_som_mangler_hentes_eldste_foerst`, V1 `test_en_serie_porten_avviser_stopper_ikke_aksjene`, V2 `test_en_eldre_fil_skriver_ikke_over_en_nyere_indeks`, K3 `TestOyeblikksbilde::test_formatet_kan_leses_av_visningen`, K4 `test_et_nytt_forsoek_etter_en_aksje_og_indeksen_gir_kode_3` | `S/spec-2-8b-…` |
| 2.9 | H1–H4 | H1 `test_n_er_aksjene_med_kurs_og_en_uten_navngis`, H2 `test_et_hull_foer_indeksens_dato_gir_ingen_endring`, H3 `test_lik_er_ikke_bedre`, H4 `test_like_foerst_etter_avrundingen_er_ikke_bedre` | `S/spec-2-9-…` |
| 3.1 | D1–D24 og I1–I9 | D1 `test_python_er_313_som_ci`, D4 `test_ingen_noekkel_i_imaget`, D5 og D23 `test_ikke_root`, D12 `test_bare_hent_har_noekkelen`, D18 `test_uv_laster_aldri_ned_en_egen_python`; I1–I9 fanges av stegene i CI, ikke av tester | `S/spec-3-1-…` |
| 3.2 | S1–S10 og C1–C8 | S1 og S2 `test_navngitte_volumer_aldri_data_paa_maskinen` og `test_volumene_overlapper_ikke`, S6 `test_skrivebeskyttet_rot_med_tmp_som_tmpfs`; C1–C8 fanges av stegene i CI. For S9 og S10 navngir tabellen ingen test | `S/spec-3-2-…` |
| 3.2b | P1–P5 | alle `test_porten_er_den_samme_overalt_og_ikke_5000` | `S/spec-3-2b-…` |
| 3.3 | R1–R15 og C1 | R1 `test_kommandoen_paa_den_tomme_siden_staar_i_readme`, R8 `test_tjenestene_i_readme_finnes_i_compose`, R9 `test_raadet_om_tidspunkt_uten_flagget`; for R13–R15 står bare «drept» | `S/spec-3-3-…` |
| 3.3b | S1–S20 og S5b (PR #53) | ikke navngitt per mutant i spesifikasjonen | `S/spec-3-3b-…` |
| 3.3c | M1–M9 | M1 `test_bildene_er_de_tre_fra_gjennomgangen_og_ci_merket`, M2, M8 og M9 `test_steg_4_mappa_ikke_zip_fila`, M3 `test_svaret_om_mellomrommet_etter_cd`, M4 `test_demoen_foerst_og_zip_foer_kommandoene`, M5 og M6 `test_kopieringen_forklares_en_gang_og_hvert_steg_sier_hvor`, M7 `test_henvisningene_og_proevetabellen` | `S/spec-3-3c-…` |
| 3.3d | N1–N11 | N1, N7 og N10 `test_status_uten_storynumre_og_uten_kommando`, N2 og N11 `test_staar_du_fast_har_hoeyst_5_spoersmaal` (N11 også `test_det_foerste_spoersmaalet_er_at_docker_ikke_kjoerer`), N3 `test_hvert_tema_staar_i_readme_eller_hjelp`, N4 `test_forklaringen_i_tester_staar_bak_en_knapp`, N5 og N9 `test_lenkene_virker`, N6, N8 og N9 `test_mappestrukturen_lenker_til_stier_i_repoet` | `S/spec-3-3d-…` |
| 3.3e | E1–E8 | E1 `test_bildene_er_de_tre_fra_gjennomgangen_og_ci_merket`, E2 og E5 `test_bildet_tas_paa_nytt_naar_oversikten_endres`, E3 `test_testene_uten_docker`, E4 `test_variablene_i_tabellen_er_de_i_env_example`, E6 `test_installasjonen_av_uv_staar_foer_uv_sync`, E7 `test_porten_er_den_samme_overalt_og_ikke_5000` og `test_standardene_i_tabellen_er_de_i_koden`, E8 `test_fila_finnes_og_er_1280_px_bred_og_1573_px_hoey` | `S/spec-3-3e-…` |
| 3.3f | M1–M3 og N1 | testene står per mutant i spesifikasjonen | `S/spec-3-3f-…` |
| 3.3g | M1, M2a, M2b, M3 og N1–N3 | M1 og N1 `test_kom_i_gang_anbefaler_demoen_for_faglaerer_og_sensor`, M2a og M2b `test_delen_om_den_lokale_modellen_sier_at_den_er_valgfri`, M3, N2 og N3 `test_ingen_av_de_ekstra_staar_under_neste_i_v1` | `S/spec-3-3g-…` |
| 3.3h | M1–M7 | M1 `test_de_felles_stegene_staar_ikke_bak_en_pil`, M2 `test_pila_til_demoen_sier_at_den_er_anbefalt_for_faglaerer_og_sensor`, M3 `test_hvert_steg_hver_kommando_og_hver_lenke_fra_foer_finnes`, M4 `test_markdown_inne_i_pilene_vises_riktig_paa_github`, M5 `test_hjelpen_sier_klokkeslettet_fra_tidsgrensen_og_har_ingen_daterte_linjer`, M6 `test_advarselen_mot_down_v_staar_synlig`, M7 `test_ferdig_begynner_med_signalet` | `S/spec-3-3h-…` |
| 3.4 | PR #26–#34 | testene står per mutant i tabellene i spesifikasjonen for PR #26, #27 og #30; for #31–#34 nevner avsnittene testen, som `test_hvorfor_bare_15_aksjer` og `test_til_faglaerer_lenker_til_briefen_med_gjeldende_tag` | `S/spec-3-4-demoversjonen.md` |
| 3.4, alle 10 | R1–R4 | med hele fila `test_kursene_har_samme_fingeravtrykk_paa_alle_plattformer`, med bare klassen `test_alle_ti_kombinasjonene_paa_sluttdato` | `S/spec-3-4-alle-ti-…` |
| 3.4b | K1–K6 | K1 `test_grunnlaget_stemmer_med_demodagen`, K2 `test_hver_tekst_demoen_viser_bestaar_kontrollen_slik_den_er_naa`, K3 `test_skriver_radene_uten_nett_og_uten_ollama`, K4 `test_en_kjoering_som_ikke_er_hel_skriver_ikke_fila`, K5 `test_en_oedelagt_fil_gir_en_demo_uten_ki_tekst`, K6 fiksturen `radene` i `tests/test_demo_ki.py` | `S/spec-3-4b-…` |
| 4.0 | N1–N5 og R1–R5 | N1, N3 og N5 `test_innsamlingen_er_sperret`, N2 `test_navneoppslag_blokkeres[gethostbyname]`, N4 `test_connect_ex_blokkeres`, R1 `test_asyncio_blokkeres`, R2 `test_udp_blokkeres` | `S/spec-4-0-…` |
| 4.2 | K1–K5 og KR1–KR6 | K3 `test_bare_skriv_og_lesemetoder`, K4 `test_bare_inneveerende_boersdag`, KR3 `test_dagen_regnes_i_oslo`; resten i tabellen | `S/spec-4-2-…` |
| 4.3 | C1–C3 og CR1–CR4 | C1 `test_tabellen_lages_bare_i_migrasjonen`, C2 `test_adapteren_skriver_bare_med_insert`, C3, CR2 og CR3 `test_basen_sjekker_formen`, CR1 `test_replace_erstatter_ikke_en_rad`, CR4 `test_en_feil_rulles_tilbake` | `S/spec-4-3-…` |
| 8.0b | M1–M19 | M12 `test_hjelpen_virker_ogsaa_i_demoen`; resten i tabellen | `S/spec-8-0b-…` |
| 8.0c | 25, i PR #35 og #36 | M7 og M8 `test_merket_staar_paa_samme_x_som_punktet_for_dagen`, M24 `test_noen_mangler_vurdering_gir_begge_setningene`, M25 `test_datoen_skrives_som_dd_mm`; resten i tabellen | `S/spec-8-0c-…` |
| 8.0d | 47, i PR 1, 2, 2b og 3 | testene står per mutant i tabellene i spesifikasjonen | `S/spec-8-0d-…` |
| 8.0e | M1–M8 og P1–P8 | testene står per mutant i tabellene i spesifikasjonen | `S/spec-8-0e-…` |
| 8.3 | M1–M3 og N1–N3 | M1 `test_merkingen_overlever_en_omstart`, M2 `test_filteret_endrer_ikke_rekkefoelgen`, M3 `test_en_post_fra_en_annen_side_gir_403`, N1 `test_alle_er_samme_tabell_ogsaa_naar_ingen_skilte_seg_ut`, N2 `test_oevrige_har_overskriften_naar_bare_de_er_merket`, N3 `test_antallet_teller_bare_merkede_med_en_rad` | `S/spec-8-3-…` |
| 8.15 | S1–S13 og T1–T3 | testene står per mutant i tabellen i spesifikasjonen | `S/spec-8-15-…` |
| 8.15b | M1–M3 og N1–N2 | testene står per mutant i spesifikasjonen | `S/spec-8-15b-…` |
| 8.16 | P1–P4 og Q1–Q4 | testene står per mutant i spesifikasjonen | `S/spec-8-16-…` |
| 8.16b | K1–K3 og N1–N3 | testene står per mutant i spesifikasjonen | `S/spec-8-16b-…` |
| 10.1 | G1–G4 og GR1–GR4 | G1–G4 `test_signalet_gir_bare_fortegn_styrke_og_retning`; resten i tabellen | `S/spec-10-1-…` |
| 10.2a | E1–E6 og ER1–ER6 | testene står per mutant i tabellen i spesifikasjonen | `S/spec-10-2a-…` |
| 10.2b | F1–F5, FR1–FR4, FC1–FC8 og F2b | testene står per mutant i tabellen i spesifikasjonen | `S/spec-10-2b-…` |
| 10.2c | H1–H4 | testene står per mutant i tabellen i spesifikasjonen | `S/spec-10-2c-…` |
| 10.2d | D1–D12 | testene står per mutant i spesifikasjonen | `S/spec-10-2d-…` |
| 10.2e | M1 og M2 24.10, og M1 og M2 i rettingen | M1 `test_dagene_naar_styrken_byttes`, M2 `test_2_tall_og_mengder_som_ikke_er_i_grunnlaget[Femdagssnittet ligger lavere.]`; i rettingen M1 `test_de_tre_tekstene_i_43_som_sa_feil_om_interessen`, M2 av testen for «minst» uten merket, som ble tatt bort i fjerde forsøk | `S/spec-10-2e-…` |
| 10.2e | tredje forsøk, fjerde forsøk M1 og M2, lesingen og ordlyden 25.10 | tredje forsøk `test_dagene_byttet_med_styrken`; M1 `test_en_dag_paa_siden`, M2 `test_dagene_byttet_med_styrken`; lesingen `test_siden_leser_en_gang_per_maaned`; ordlyden `test_setningen[4-False-True-…]` | `S/spec-10-2e-…` og dagsfila 25.10 |
| 10.2f | den gamle grunnen tilbake i prompten, på `6ea0aed` og `3751c95` | `test_grunnen_er_at_siden_sier_hvor_lenge_signalet_har_vart` begge gangene | `S/spec-10-2f-grunnen-i-prompten.md` |
| 10.2g | M1 regelen tatt ut av prompten, M2 sammenligningen med prompten tatt ut av `fra_json`, på `2ded327`/`2e7883d` og `a71a9e7` | M1 `test_retningen_ingen_skrives_som_ingen_retning`, M2 `test_en_rad_med_et_annet_promptavtrykk_avvises`, begge gangene | `S/spec-10-2g-ingen-retning.md` |
| 10.2h | Linja om rekkefølgen tatt ut av prompten, på `34b42d2` og `5261ebf` | `test_ordstillingen_og_rekkefoelgen_staar_i_reglene`, begge gangene | `S/spec-10-2h-ordstilling.md` |
| 10.3 | V1–V4, VR1–VR4 og B1–B7 | testene står per mutant i tabellene i spesifikasjonen | `S/spec-10-3-…` |
| 10.5 | M1–M3 og N1–N3 | M1 `test_hver_av_de_15_har_adressen_fra_svarene`, M2 `test_ingen_mal_lenker_til_euronext`, M3 `test_demoen_viser_teksten_og_ingen_lenke`, N1 og N2 `test_lenken_paa_siden_gaar_til_aksjen_siden_viser`, N3 `test_en_ekte_aksje_uten_adresse_faar_setningen_uten_lenke` | `S/spec-10-5-…` |
| 2.7b | M1–M3 og N1–N10 | M1 og M2 `test_hver_tilstand_ser_ulik_ut`, M3 `test_tallene_for_ukene`, N1–N10 i tabellen i spesifikasjonen | `S/spec-2-7b-…` |
| 10.7 | M1–M3 og N1–N8 | M1 `test_en_valgt_tjeneste_som_feiler_gir_ingen_tekst_fra_en_annen`, M2 `test_kallet_slik_dokumentasjonen_sier`, M3 `test_ikke_i_feilen_eller_grunnen_naar_feilen_har_den`, N1–N8 i tabellen i spesifikasjonen | `S/spec-10-7-…` |
| 10.7b | M1 og M2 | M1 `test_en_valgt_tjeneste_som_feiler_gir_ingen_tekst_fra_en_annen`, M2 `test_noekkelen_mangler`, begge også av `test_ingen_rader_og_ingen_kall` alene | `S/spec-10-7b-…` |
| 3.3i | M1–M3 | M1 `test_ingen_lenke_i_den_ekte_versjonen`, M2 `test_err_connection_refused_under_staar_du_fast`, M3 `test_tallene_20_og_16_stemmer_med_koden`, de nye testene alene (`-k`) | `S/spec-3-3i-…` |
| 3.3j | M1 og M2 | M1 `test_staar_du_fast_har_hoeyst_5_spoersmaal`, M2 `test_svaret_om_mellomrommet_etter_cd`, og `test_begge_meldingene_i_samme_spoersmaal` alene (`-k`) | `S/spec-3-3j-…` |
| 3.4c | M1–M3 | M1 `test_ingen_vurdering_foer_startdagen`, M2 `test_en_rad_per_aksje_hver_boersdag_fra_startdagen`, M3 `test_startdagen`, de nye testene alene (`-k`) | `S/spec-3-4c-…` |
| 2.3c | M1–M3 | M1 og M3 `test_tom_base_foer_22_henter_forrige_boersdag`, M2 `test_base_som_ikke_er_tom_gir_0_kall_foer_22`, `TestFoersteHenting` alene (`-k`) | `S/spec-2-3c-…` |
| 8.6 | M1–M3, N1 og N2 | M1 `test_snittet_er_av_endringen_for_alle_aksjene_i_bransjen`, M2 `test_gult_bare_ved_3_av_3`, M3 `test_rekkefoelgen_er_den_i_designreglene`, N1 `test_en_annen_dag_foelger_gult_siste_boersdag` og `test_uten_kurs_en_annen_dag_har_gult_fra_siste_boersdag` alene (`-k`), N2 `test_hver_rute_lenker_til_aksjesiden` og `test_aksjesiden_uten_kurser_svarer_200_med_beskjed` alene (`-k`) | `S/spec-8-6-…` |
| 8.6b | grensen 0,5 flyttet til 1 (`GRENSE_LYS`) | `test_hvert_trinn_ved_grensene[0.4951-lys-opp]` på `4af6efa`, `6f5815b` og `38cbb3e` | `S/spec-8-6b-…` |
| 8.6b | arealet uten vekten (`squarify([1.0 for r in bransje.ruter], …)` i `_legg_ut`) | `test_arealet_foelger_volumforholdet_i_tabellen` på `4af6efa`, `6f5815b` og `38cbb3e` | `S/spec-8-6b-…` |
| 8.0f | siden gir ikke plass (regelen `.hjelpefelt body:has(.hjelpevindu:popover-open)` tatt ut av `stil.css`) | `test_ingen_tekst_under_feltet[/aksje/BRFE-1280]` på `2889c93` og `8621103` | `S/spec-8-0f-…` |
| 8.0f | Esc lukker ikke (linjen med `Escape` tatt ut av `hjelp.js`) | `test_esc_og_lukk_lukker_og_fokus_gaar_tilbake[Esc]` på `2889c93` og `[Esc-1280]` på `8621103` | `S/spec-8-0f-…` |
| 3.4d | M1–M3, c M1 og c M2 | M1–M3 fanget på `8dcde6d` 22.10 (Utført-linja kl. 21:30), c M1 `test_datoen_i_fotnoten_kommer_fra_startdag` og `test_datoen_paa_sidene_kommer_fra_startdag` alene (`-k`), c M2 `test_demoen_foer_startdagen_har_fotnoten` og `test_den_ekte_versjonen_har_den_ekte_teksten` alene (`-k`) | `S/spec-3-4d-…` |
| 3.4e | M1–M3 | M1 `TestFotnotenIDemoen::test_oversikten_med_en_rad_som_mangler`, M2 `TestVurderingenPaaOversikten::test_ikke_vurdert_med_fotnoten`, M3 `TestFotnotenForInnevaerendeBoersdag::test_fredagen_i_helga[loerdag-/]`, og hver av de nye testene alene (`-k`) | `S/spec-3-4e-…` |
| 3.5a | M1–M3 | M1 `test_skriptene_bruker_kommandoene_i_readme[start.ps1]` og `test_webserveren_binder_bare_127_0_0_1`, M2 `test_noekkelen_og_miljoeet_skrives_aldri_ut[start.sh]`, M3 `test_aldri_debug_eller_down_v[start.ps1]` | `S/spec-3-5a-…` |
| 3.5a | vernet tilbake til «bare fra main» i begge skriptene | `test_den_ekte_versjonen_stopper_i_en_mappe_med_git[start.ps1]`, med `-x` | `S/spec-3-5a-…` |
| 3.5d | sjekken av kommandolinja borte i `start.ps1`, så alt på porten stoppes | `test_start_ps1_stopper_bare_den_andre_versjonen_paa_porten[fremmed]`, med `-x` | `S/spec-3-5d-…` |
| 3.5f | Docker-delen, fra `### Med Docker Desktop` til `### Står du fast?`, tatt ut av `README.md` | `TestCompose::test_porten_er_den_samme_overalt_og_ikke_5000` med `-x` mot tre testfiler, og `TestHovedveien::test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` med `-k TestHovedveien`, på `b5e4faa` og `a052c74` | `S/spec-3-5f-…` |
| 3.5e | stoppen tilbake før uv i `start.ps1` (`Frigjoer-Porten $true` der porten sjekkes) | `test_start_ps1_stopper_bare_den_andre_versjonen_paa_porten[oss]`, med `-x` | `S/spec-3-5e-…` |
| 2.3d | `rev-list -1 --first-parent --before=$midnatt origin/main` byttet til `rev-parse origin/main` i `start/kveldshenting.ps1` | `test_jobben_bruker_commiten_fra_midnatt_paa_origin_main` med `-x`, og `test_arbeidskopien_flyttes_til_commiten_fra_midnatt[gren]` med `-k arbeidskopien_flyttes`, på `5b5b737` og `c852bbd` | `S/spec-2-3d-…` |
| 3.5g | Linja med steg 3 tatt ut av dobbeltklikket i `README.md` | `TestReadmeBakPiler::test_hvert_steg_hver_kommando_og_hver_lenke_fra_foer_finnes` med `-x` mot tre testfiler, og `TestHovedveien::test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` med `-k TestHovedveien`, på `e450ff9` 27.10 | `S/spec-3-5g-…` |
| 2.13 | stoppen ved endret `extraLimit` tatt ut: begge linjene `if bonus_naa != bonus:` i `src/omsetning.py` byttet til `if False:` | `test_stopper_naar_extraLimit_endres_etter_et_kall`, med `-x`, på `ab7b967` og `fda73fd` 28.10 | `S/spec-2-13-…` |
| 2.13 | grensen kl. 23:45 tatt ut: betingelsen byttet til `True`, så målingen alltid venter når en kurs mangler | `test_gaar_fra_23_45_naar_en_kurs_mangler`, med `-x`, på `e744f87` 28.10 og `0640378` 29.10 | `S/spec-2-13-…` |
| 2.13 | målingen venter når alle mangler (`len(mangler) == len(lista)` i betingelsen) | `test_gaar_fra_23_45_ogsaa_naar_alle_15_mangler`, 29.10 | `S/spec-2-13-…` |
| 8.17a | M1–M3 | M1 `test_1_uke_og_1_mnd_mot_den_haandregnede_serien`, M2 `test_soeylene_og_linja_foelger_perioden`, M3 `test_dagen_viser_det_som_er_lagret`, med `-x`, på `635205e` 30.10 | `S/spec-8-17a-…` |
| 8.17b | M1–M4 | M1 og M2 `test_1_uke_og_1_mnd_mot_den_haandregnede_serien`, M3 `test_like_store_ruter_ved_en_periode`, M4 `test_raden_viser_datoen_sin_i_oversikten_og_min_liste`, med `-x`, på `7844af6` og `3c8fd27` 03.11 | `S/spec-8-17b-…` |
| 8.2b, rettingen 04.11 kl. 19:21 | S1–S3 | S1 `test_styrkeplass`, S2 `test_spoersmaalstegnet_staar_midt_paa_den_foerste_knappen`, S3 `test_klassen_for_styrken_bare_paa_ruter_med_styrke`, alle med `-x` | `S/spec-8-2b-funnene-fra-ux-loggen.md` |
| 8.2b, svarene 04.11 kl. 20:53 og 20:56 og 05.11 kl. 09:34 | N1–N5 | N1 `test_styrkelinje_en_annen_dag_med_gul_ramme`, N2 `test_klassen_for_styrken_bare_paa_ruter_med_styrke`, N3 `test_grunnplass`, N4 `test_annen_grunn_bare_for_en_rute_med_kurs_og_en_annen_grunn`, N5 `test_klassene_for_fotnoten_er_der_ruta_viser_ikke_vurdert` (lagt til etter at N5 overlevde) | `S/spec-8-2b-funnene-fra-ux-loggen.md` |
| 8.2b, designforslaget: svarene 04.11 kl. 22:23 og 05.11 kl. 14:29 | M1–M4, P1–P6 | M1 4 tester, 2 i test_designforslaget.py og 2 i test_boersometer.py; M2 3 tester for lenken; M3 `test_ki_delen_heter_navnet_kort_fortalt`; M4 4 tester for ikonene; P1 `test_merket_og_grunnen_der_de_faar_plass`, `test_merket_i_stedet_for_navnet_som_lksv_18_09` og `test_lksv_18_09_viser_merket_i_stedet_for_navnet`; P2 `test_lenken_til_boersometeret_har_samme_periode` (3 av periodene); P3 `test_storplass_regnes_for_hver_rute`, `test_endringen_maa_faa_plass_i_28_px`, `test_hoeye_smale_ruter_er_store_i_demoen` og 2 i `TestKartet`; P4 `test_hoeye_smale_ruter_er_store_i_demoen` og 2 i `TestKartet`; P5 `test_til_faglaerer_og_kom_i_gang_foer_status`; P6 `test_storplass_regnes_for_hver_rute` (3) og `test_stor_den_bredeste_er_stor_bredde`. Fila var lik HEAD etter hver | `S/spec-8-2b-som-designforslaget.md` |
| 2.3d, tidlig stopp: svarene 03.11 kl. 20:48 (1), 05.11 kl. 12:33 og 19:33 | A, B | A (`exit 0` tatt ut av «Start demoen på Windows») `test_start_demoen_paa_windows_slutter_med_exit_0_etter_siste_kontroll`; B (`$sjekk.Kode -eq 0 -and` tatt ut av `start/kveldshenting.ps1`) `test_alt_annet_enn_ferdig_gir_kjoeringen_som_foer[ferdig-kode-1]`. Fila var lik HEAD etter begge (git-bloben og sha256 uten CR) | `S/spec-2-3d-tidlig-stopp-og-ci.md` |
| 10.2i, promptversjon 4: svarene 5.11 kl. 16:05, 19:13 og 23:36 og 6.11 kl. 09:55 og 11:15 | mutanten, A–D, 1–2 (09:55), 1–2 (11:15) | mutanten (den nye linja tatt ut av prompten, kjørt to ganger) `test_versjonen_foelger_teksten`, `test_hver_rad_har_promptens_avtrykk_ved_promptversjonen` og testen for linja, som ble tatt ut med linja etter svaret kl. 19:13; A (`steg` og `falt` byttet i `_VERBET`) 4 tester; B (aksjen regnet av indeksserien) 2 tester; C (`==` til `!=`, byttede retninger) 7 tester; D (kontrollen godtar alltid «samme vei») 5 tester; 1 kl. 09:55 (aksjen regnet som hovedindeksen igjen) `test_aksjen_paa_en_dag_med_hull`; 2 kl. 09:55 (grensen for bransjen satt til 1) 3 tester; 1 kl. 11:15 (grensen talt på aksjene i lista) `test_bransje_med_to_der_bare_den_ene_har_endring` og `test_uten_bransjen_naar_bare_aksjen_har_endring`; 2 kl. 11:15 (sjekken av `samme_periode` tatt ut av `ki_grunnlag`) `test_ingen_ordlyd_paa_en_dag_med_hull`. Fila var lik HEAD etter hver (sha256 uten CR) | `S/spec-10-2i-prompten-versjon-4.md` |
| 8.2c, svaret 6.11 kl. 15:08 | M1–M3 | M1 (`_uten_overlapp` gir merkene uendret) `test_navnene_paa_aksen_kommer_ikke_borti_hverandre` for 1 uke, 1 mnd, 6 mnd, I år og 1 år; M2 (grensen i `@container` satt til 1 px) `test_stilarket_viser_den_smale_naar_figuren_er_smal` og `test_teksten_i_grafen_i_nettleseren` ved 390 og 320 px; M3 (`tynn=True` igjen i `bygg_graf`) `test_navnene_paa_aksen_kommer_ikke_borti_hverandre` for 1 mnd til 09.04 og 30.12. Fila var lik HEAD etter hver (sha256 uten CR) | `S/spec-8-2c-kursgrafen-paa-smal-skjerm.md` |
| 10.9, svarene 7.11 kl. 08:58 og 12:32 | A–H, A–H og F2 | på `ba68533`: A (`foerste_dag_i_rekka` én børsdag for langt tilbake) 7 tester i `tests/test_ki_visning.py`; B (en dag med hull telles i mønster 2) `test_en_dag_med_hull_telles_ikke`; C (appens setninger tatt ut av rammen) 23 tester; D (hjelpen ved rammen får en setning til) `test_hjelpen_ved_rammen_har_hoeyst_60_ord`; E (linja om én setning per sjekk tatt ut av prompten) 3 tester, også `test_versjonen_foelger_teksten`; F (tallet ved feltet sjekkes ikke i mønster 1) 2 tester i `TestKontrollen`; G (demotekstene med versjon 4 tilbake) `test_demotekstene_har_versjon_5_og_moenstrene`; H (grunnlaget kontrollerer ikke mønstrene) 6 tester i `TestGrunnlaget`. På nytt på `c7159bb`, med F oppdatert og F2 (setningen om mønstrene sier mer enn formene): A 7, B 1, C 23, D 1, E 3, F 2, F2 4, G 1 og H 6 tester. Hver fil var lik HEAD etterpå | `S/spec-10-9-ki-teksten-forklarer-det-siden-viser.md` |
| 2.16, svarene 7.11 kl. 11:05, 11:47 og 15:34 | A–D og 8.20c på `fea11d4`, fem på `c140e60` | på `fea11d4`: A (2. pinsedag fra påskedag + 49) `test_regelen_stemmer_med_euronext[2026]` og testen for 2. pinsedag 2026; B (`dekker` slutter i 2026) `test_aarsskiftet_gir_nye_dager_i_indeksen`, `test_2027_skrives`, `test_ingen_rad_i_2027_er_ikke_kjoert` og `test_nyttaar_2027_er_i_kalenderen`; C (samme som B) ikke fanget av `TestDemoenIJanuar2027`, som ventet; D (`Lyttere` uten spørsmålet uten tilstand) `test_start_ps1_finner_lytteren_naar_tilstanden_er_feil`, og D (netstat-linjene lest etter LISTENING) `test_start_ps1_kjenner_lytteren_i_netstat_uansett_tilstand`; 8.20c (`debug=True`, setningen om kontoen borte, «utenfor børskalenderen» uten året, «Sammenlign med») testene i avsnittet 8.20c i spesifikasjonen for 8.20. På `c140e60`: bare én runde i `Lyttere` (`tredje_runde`), prosess 0 tatt med (`prosess_0_og_ipv6`), raden uten tilstand bare når ingen er sett (`to_lyttere`), året skrevet fast i teksten (`test_utenfor_boerskalenderen_foelger_foerste_aar`) og cachen rundt grensen (`test_grensen_gjelder_ogsaa_et_aar_som_er_regnet_ut`). Hver fil var lik HEAD etter | `S/spec-2-16-boerskalenderen-for-alle-aar.md` |
| 8.20a og 8.20b, svaret 7.11 kl. 10:33 | 29: på `5bc2689` A–E, U88, BH10 og J, og på `4cfdff7` BH11, ECH2 og ECH3 (8.20a); på `d95dcc4` U98, spørsmål 14 b, U99, U97, U94, U93, størrelsen, spørsmål 15, E, J, U102 og BH9, og på `2aba7d2` BH1, BH11, ECH4, BH15, VG3 og VG4 (8.20b) | alle fanget. A (2 av 3 uten ring) overlevde først, fordi testen brukte symbolene fra skissen, og ble fanget etter `1c11844`; BH9 ble fanget etter `54a7cc5`, fordi testen først åpnet aksjesiden med 6 mnd, der streken ikke står. Testene for hver del står ved delen i spesifikasjonen («Ville feilet hvis»), og testene for rettingene i triagene, men kilden sier ikke hvilken test som fanget hver mutant. Hver fil var lik HEAD etterpå | `S/spec-8-20-ux-rettingene-etter-gjennomgangen-06-11.md` |
| 3.4h, svaret 7.11 kl. 10:33 | 12: på `ac0944f` A–G, én per del, og på `72efb6e` VG1, VG2, BH2, BH3 og BH8 | alle fanget. På `ac0944f`: A (KI-merket), B (ruta i den ekte versjonen), C (toppen av boblen regnet mot bredden), D (vekten til Lora 700 i `@font-face`), E (ny fane i demoen), F (tegningen 560 px på smal skjerm) og G (en endret kopi av `brfe.svg`). På `72efb6e`: VG1 (boblen uten adresse i `aksje_uten_kurser.html`), VG2 (sjekken av `basefeil` i ruta), BH2 (klassen på `<body>`), BH3 (én byte i `Lora-Bold.woff`) og BH8 (steg 6 i README-en). Testene for hver del står ved delen i spesifikasjonen («Ville feilet hvis»), og testene for rettingene i triagen, men kilden sier ikke hvilken test som fanget hver mutant. Hver fil var lik HEAD etterpå | `S/spec-3-4h-investorsidene-i-demoen.md` |
| 3.5i, svaret 8.11 kl. 11:24 | 7: a, c, d, e, f, f på nytt og g | alle fanget. a (linja «Linux» tilbake i «Kom i gang» i README-en) og c (ankeret tatt av linja om den ekte versjonen) `TestHovedveien::test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil`; d («Til faglærer» lenker til `#med-docker-desktop` i README-en) `test_hver_lenke_i_readme_og_installasjonen_gaar_til_en_fil_og_et_anker_som_finnes` i `tests/test_readme.py`; e (meldingen «Start Ollama» sier «i README-en») `TestInstallasjonen::test_meldingene_og_kommentarene_viser_til_installasjonen`; f (`test_stopp_i_begge_versjonene` gjort om til en hjelpefunksjon) overlevde på `7be9aac` og ble fanget fra `059a0ea`, og f på nytt (samme test med nytt navn) ble fanget på `4d1656f`, begge med `TestInstallasjonen::test_testene_leser_delene_i_installasjonen_og_ingen_er_borte`; g (lenketeksten «Installasjonen» i «Dokumentene» endret) `TestInstallasjonen::test_dokumentene_og_mappestrukturen_lenker_til_installasjonen`. Hver fil var lik HEAD etterpå | `S/spec-3-5i-installasjonen-i-egen-fil.md` |
| 3.6, svarene 10.11 kl. 14:07 og 15:57 og 11.11 kl. 13:47 | 13 | 12 fanget: åtte av de ni fra natten 11.11 av testene i `tests/test_ikonet_og_snarveien_3_6.py`, som spesifikasjonen sier; `/static/ikon-64.png` i lenkene `test_hver_lenke_gaar_til_en_side_som_finnes`; spørsmål 8 uten spørsmål `test_en_snarvei_til_en_annen_kopi_ja_flytter_den_hit` og `test_en_snarvei_til_en_annen_kopi_nei_huskes_i_denne_kopien`; neiet i samme fil (ECH1) `test_et_nei_til_aa_flytte_stopper_ikke_tilbudet_naar_den_blir_doed`; spørsmålet ikke skrevet (VG1) `test_ja_lager_snarveien_med_ikonet`. `New-Item` utenfor `try` overlevde. Hver fil var lik før og etter | `S/spec-3-6-ikonet-og-snarveien.md` |
| 10.6, svaret 8.11 kl. 21:35 | 10: A–G, C2, D2 og E2 | alle fanget. A (grunnlaget sier alltid 15 aksjer) 3 tester i `TestGrunnlaget`; B (linja om råd tatt ut av prompten) 3 tester, også `test_versjonen_foelger_teksten`; C (tallet ved feltet sjekkes ikke) 4 tester i `TestKontrollen`; D (modellen kalles for dagen selv om den feilet for en aksje) 3 tester; E (teksten vises uten at grunnlaget stemmer med siden) `test_grunnlaget_maa_stemme_med_siden`; F (hjelpen sier ikke at teksten ikke gir råd) `test_hjelpen_har_ordene_fra_utdraget_i_tre_setninger`; G (demoen skriver ikke inn teksten om dagen) 3 tester; C2 (ord utenfor formene godtas) 17 tester; D2 (teksten om dagen lages selv om en aksje mangler raden) 1 test; E2 (modellen uten tjenesten) 2 tester. Kilden navngir ikke hver test for D, G, C2, D2 og E2. Hver fil var lik HEAD etterpå | `S/spec-10-6-ki-teksten-om-dagen-paa-forsiden.md` |
| 2.11, svaret 8.11 kl. 21:35 | 9 på `db9e4ab`: A, A2, B, B2, C, C2, D, B3 og E | alle fanget, med A 1, A2 4, B 2, B2 2, C 2, C2 1, D 1, B3 1 og E 1 test. C2 er den nye regelen i oversikten, B3 «en tom liste blir de 15» og E «morgensjekken bruker de 15»; kilden beskriver ikke de andre og navngir ikke testene. De sju på `4594dfa` (A, A2, B, B2, C, C2 og D) ble også fanget. Hver fil var lik HEAD etterpå | `S/spec-2-11-lista-leses-fra-basen.md` |
| 8.8, svaret 8.11 kl. 22:53 | 4 på `9a7f7fa` (A–D) og 6 på `c44330b` (A–F) | alle fanget. På `9a7f7fa`: A (en dag under terskelen markeres) 2, B (3 av 3 får ikke ringen) 1, C (grafen sier ikke datoen) 1 og D (den smale grafen mangler prikkene) 1 test. På `c44330b`: A 4, B 2, C 5, D 1, E («retningen bare med farge») 1 og F («lista synlig») 1 test. Kilden navngir ikke testene. Hver fil var lik HEAD etterpå | `S/spec-8-8-signaldager-i-kursgrafen.md` |
| 2.12, svarene 8.11 kl. 21:35 og 9.11 kl. 10:23 | 8 på `f87c29e` (A–H) og 12 på `1f936f3` (A, A2, A3 og B–J) | alle fanget. På `1f936f3`: A 2, A2 (angre sjekker ikke taket) 1, A3 (hentingen tar inn mer enn 18) 1, B 1, C 4, D (en aksje med rader samme dag får ut samme dag) 1, E 1, F 1, G 1, H 1, I (et bytte angres bare halvveis) 1 og J («Utenfor målingen» mangler i tabellen) 1 test. Kilden beskriver ikke de andre og navngir ikke testene. Hver fil var lik HEAD etterpå | `S/spec-2-12-velge-og-bytte-aksjer.md` |
| 8.10, svarene 8.11 kl. 22:53 og 9.11 kl. 10:23 | 6 på `d9f2aaf` og de samme 6 på `1b9b742`: A, B, B2, C, D og E | alle fanget. A (tabellen godtar en annen verdi), B («?» står med hjelpen av), B2 (hjelpevinduet står), C (knappen mangler i stripa), D (valget lagres ikke) og E (en annen side kan endre), med 1 test hver på `d9f2aaf`, og på `1b9b742` A 1, B 3, B2 1, C 1, D 4 og E 3 tester. Kilden navngir ikke testene. Hver fil var lik HEAD etterpå | `S/spec-8-10-innstillinger-oeverst.md` |
| 8.10b, svarene 8.11 kl. 22:53 og 9.11 kl. 10:23 | 4 på `5f98fe8` (A–D), 5 på `b870f69` (A–E) og én for `_boersdagen` | alle fanget. På `5f98fe8`: A (bryteren ved teksten skriver ikke raden) 1, B (siden leser bare kapselen) 2, C (Innstillinger kan ikke lagre KI-teksten) 2 og D (uten rad gjelder ikke kapselen) 1 test. På `b870f69`: A 2, B 2, C 3, D 1 og E (kapselen settes når raden ikke kan skrives) 1 test. «`_boersdagen` leser kapselen direkte» ble fanget av begge tilfellene i `TestBoersdagen` i `tests/test_innstillinger_ki.py`. Kilden navngir ikke de andre testene. Hver fil var lik HEAD etterpå | `S/spec-8-10b-vis-ki-tekst-i-innstillinger.md` |
| 8.11, svarene 8.11 kl. 22:01–22:06 og 9.11 kl. 10:23 | 5 på `713a5fd` (A–E), 7 på `48f4b3e` (A–G) og én for `bruk_liste` | alle fanget til slutt. På `713a5fd`: A (en ferdig liste får 19) 1, B (en aksje målt med feil er med) 1, C (`bruk_liste` skriver ikke fjern) 1 og D (filteret slipper inn 2 av 3) 2 tester. E (filteret uten teksten om råd) overlevde, fordi testen bare så etter en del av setningen, som også står et annet sted på siden; testen sjekker nå hele setningen. På `48f4b3e`: A 1, B 2, C 2, D 2, E 2, F («overskriften regnes etter filteret») 1 og G («Min liste viser alle med 3 av 3») 1 test. «Bransjen sjekkes ikke i `bruk_liste`» ble fanget av `test_en_bransje_utenfor_de_13_avvises`. Kilden navngir ikke de andre testene. Hver fil var lik HEAD etterpå | `S/spec-8-11-ferdige-lister.md` |
| 8.11b, svaret 9.11 kl. 10:23 | 7 på arbeidskopien (A, A2, B, B2, C, D og E) og 4 for rettingene (F1–F4) | B overlevde, de andre ble fanget. A (ingen aksjer fra lista) `test_en_aksje_i_lista_er_med_med_medianen_av_kursene`; A2 (`ut` ignoreres) testen for en aksje som er tatt ut, som ble gjort om med ECH1 i `2abfdc5` og nå heter `test_en_aksje_som_er_tatt_ut_er_med_saa_lenge_den_har_kurser`; B (uten `BETWEEN` i SQL-en) overlevde, fordi `regn_ut` selv bare tar med radene i vinduet, og er ført; B2 (vinduet fra `date.min`) `test_vinduet_er_tre_maaneder_til_siste_kursdag`; C (en eldre måling går foran) `test_kursene_gaar_foran_en_eldre_maaling`; D (uten `boersliste`) `test_bare_aksjer_i_boerslista`; E (`ferdige_lister` importerer `omsetning`) `TestSammeUtregning`. F1 (bare aksjene i lista regnes), F2 (bare de med median går foran målingen), F3 (ingen bransje fra `aksje` for de målte) og F4 (`ValueError` fanges ikke) ble fanget av hver sin test; kilden navngir ikke testene. Hver fil var lik etterpå | `S/spec-8-11b-de-15-i-bransjelistene.md` |
| 8.11c, svaret 9.11 kl. 17:37 | 5 på `a1914c9` (A–D og `mnok`) og 3 på `ec21d3f` (BH1, BH4 og BH5) | alle fanget til slutt. På `a1914c9`: A (medianene doblet) `TestMedianene`, B (`_omsetningen` bruker aldri medianene) `TestMerket`, C (`kursene` alltid usann på «Følg en aksje») `TestFoelgSiden`, D (teksten sier alltid «målt») `TestTeksten` i `tests/test_utenfor_maalingen_8_11c.py`, og `mnok` med % `test_mnok_uten_fortegn_og_prosent` og `TestFoelgSiden`. På `ec21d3f`: BH1 (dagen er basens siste dag) `test_dagen_er_aksjens_siste_dag_med_kurser`; BH4 (`_egne()` uten bufferen) og BH5 (teksten regner tallet selv) overlevde, fordi ingen test talte utregningene eller hadde en median over 1000 MNOK, og ble fanget av `TestEnGangPerSide` og `test_teksten_med_tusenskille`. Hver fil var lik HEAD etterpå | `S/spec-8-11c-utenfor-maalingen.md` |
| 9.10, svaret 9.11 kl. 17:37 | 4 på `05e3e86` (A, B, D og E) og 3 for rettingene (B for `&`, ECH2 og den gamle `max(dato)`) | alle fanget til slutt. På `05e3e86`: A (ventingen tatt bort) ble fanget av testen for hovedindeksen for dagen, men del A er tatt ut igjen etter gjennomgangen (ECH1), med testen; B (skjemaet uten sorteringen) overlevde, fordi testen fant sorteringen i skjemaet for merkingen, og ble fanget da testen bare så i bryterens skjema; D (setningen om dagene med alle dagene) bare av `test_setningen_om_dagene_bare_til_dagen_siden_viser`, som leser kildeteksten (BH7, VG3); E (én kursrad per aksje) av `TestKurseneIEnSpoerring` og testene i `tests/test_ferdige_lister_8_11b.py`. For rettingene: B for `&` (valgfri igjen) av `TestSorteringenIBryteren`, og ECH2 (`JOIN` uten `CROSS`) og den gamle `max(dato)` over hele `kurs` av `test_kurs_leses_aldri_i_sin_helhet`; den gamle `max(dato)` overlevde først, fordi SQLite skriver «SEARCH … COVERING INDEX» også når hele indeksen leses, og ble fanget da testen krevde `symbol=`. Hver fil var lik HEAD eller indeksen etterpå | `S/spec-9-10-de-lave-funnene.md` |
| 9.9, svaret 9.11 kl. 17:37 | 3 på `b47a6bc` (A–C) og 3 på `5f5b411` (VG1, ECH3 og BH1) | alle fanget til slutt. På `b47a6bc`: A (docstringer teller som stier) `test_bare_koden_teller`, B (`--dokumentene` hopper ikke over noe) `test_kommandoen_kjoerer_bare_dokumenttestene`, C (lytteren noterer ingenting) `test_lytteren_noterer_en_aapning`. På `5f5b411`: VG1 (`utenfor()` gir alltid tom) `test_utenfor_finner_en_modul_som_ikke_er_med`, ECH3 (filene på kommandolinja tas ikke ut) `test_kommandoen_tar_ut_en_fil_paa_kommandolinja`, og BH1 (delene av en f-streng teller som stier) overlevde, fordi f-strengen i testen ikke så ut som en sti, og ble fanget av `test_bare_koden_teller` da testen fikk `f"se README.md for {n}"`. Hver fil var lik HEAD etterpå | `S/spec-9-9-dokumenttestene.md` |
| 2.4, svarene 10.11 kl. 11:52, 15:30 og 17:43 | 4 på `653d8d0` 09.11 (A–D) og B2 i gjennomgangen; 1 på `72aa38d` 10.11; 10 etter gjennomgangen 10.11 | alle fanget til slutt, utenom M9, som er ført. 09.11: A `test_eldre_rader_er_kildens_nye`, B `test_hullet_i_hovedindeksen_fylles_ogsaa` (og B2 etter rettingen), C `test_samme_kall_etter_et_hull_som_dagen_etter`, D `test_ad7_stopper_et_forsoek_paa_aa_etterfylle`. 10.11: `indeksen_mangler` alltid `False` av alle åtte testene i `TestHovedindeksenAlene`. Etter gjennomgangen: M5 `test_noekkelen_som_funksjon`, M6 og M7 `test_kvoten_som_ikke_kan_leses_gir_0_kall_og_ingen_krasj`, M8 `test_basen_som_feiler_gir_ikke_hentet`, M11 `test_en_base_uten_tabellen_indeks`, M12 `test_kvoten_fra_gaarsdagen_er_0_brukt_i_dag`, BH3 `test_raadet_foelger_grunnen`, ECH2 `test_ki_tekstene_etter_indeksen_ogsaa_naar_den_stopper`, ECH1 `test_maaler_ikke_naar_bare_hovedindeksen_mangler`, og M4 av `test_en_senere_kjoering_samme_kveld_henter_den_med_ett_kall`, fordi mutanten også slo av hentingen. Hver fil var lik før og etter | `S/spec-2-4-etterfylling-av-hull-i-kursserien.md` |
| 2.6 og 8.14, svaret 10.11 kl. 11:52 | 4 på `3746880` (A–D) og 11 i gjennomgangen 09.11 | A (terskelen 1,0) `test_terskelen`, B (merket ved en periode) `test_ikke_for_en_periode`, C (kortet merker hver dag med to rader) `test_kortet_sier_justeringsdag`, D (året til siste rad) `test_dagene_er_de_samme_som_2_6_finner`. I gjennomgangen overlevde M2, M3 og M11 og ble fanget etter rettingen av VG1–VG3; mutanten for BH1 overlever og er forklart. Hver fil var lik HEAD etterpå | `S/spec-2-6-justeringsdager.md` |
| 8.7, svaret 10.11 kl. 11:52 | 4 på `482ab6d` (A–D) og 19 i gjennomgangen 09.11 | A (medianen med vinduet fra `STANDARD`) `test_streken_foelger_vinduet_i_parametre`, B (båndet med to standardavvik) `test_baandet_er_forrige_kurs_pluss_og_minus_avviket`, C (grensen to ganger medianen) `test_baand_soeyler_og_streker`, D (teksten om båndet tatt bort) `test_i_samme_svg_og_teksten`. I gjennomgangen: M7 (faktoren 2,0) `test_grafen_faar_volumfaktoren_fra_parametre`, M4 og M15 `test_baandet_og_grensen_holder_seg_i_feltet`, M13 (medianen med dagen selv) `test_vinduene_er_dagene_foer_uten_dagen_selv`, etter at den først overlevde. Hver fil var lik HEAD etterpå | `S/spec-8-7-sjekk-2-og-3-i-grafen.md` |
| 8.9, svaret 10.11 kl. 11:52 | 5 på `d20090b` (A1, A2 og B1–B3), og mutantene i og etter gjennomgangen 09.11 | A1 (et tall skrevet for hånd) overlevde først og ble fanget da testen så på hvert steg for seg; A2 (en egen tekst for signalstyrken) av testen for tekstene, som etter ECH5 heter `test_tekstene_fra_tavla`, B1 (børsometeret uten knappen) `test_knappen_og_stegene_peker_paa_noe_som_finnes`, B2 (aksjesiden alltid med sjekkene) `test_aksjesiden_uten_sjekker`, B3 (knappen uten «Vis hjelp») `test_borte_naar_hjelpen_er_av`. Etter gjennomgangen ble mutanten med den gamle teksten fanget av `test_tekstene_fra_tavla`. Hver fil var lik HEAD etterpå | `S/spec-8-9-vis-meg-rundt.md` |
| 2.13b, svarene 10.11 kl. 13:48, 16:31 og 17:42 | 4 på `97f0fdc` (A–D) og 4 for rettingene (ECH1, ECH2, BH1 og BH3) | A (filteret tatt bort) `TestUtvalget`, B (taket ett for høyt) `TestTaket`, C (kontrollen før kallet tatt bort) `TestKontrollenFoerHvertKall`, D (`med_bonus=False` i `main()`) `TestUtenValget`, ECH1 og ECH2 `TestGjennomgangen`, BH1 `TestUtvalget`; BH3 overlevde først og ble fanget etter den nye testen. Hver fil var lik HEAD etterpå (`git hash-object`) | `S/spec-2-13b-maal-alle-med-bonuskvoten.md` |
| 8.21, svarene 10.11 kl. 14:32, 14:44 og 15:57 | 4 på `5a8816b` (A–D) og på nytt på `05e9a87` og `1c35ca2`; 4 på `89892c5` (E–H) og på nytt på `1c35ca2`; D på nytt på `84daf5a` og `e59a109` | A (`slett` sletter for en annen aksje) `test_slett_sletter_ikke_for_en_annen_aksje`, B (en dag uten kurs godtas) `test_avvist_skjema_skriver_ingenting`, C (endringen på sluttkursen) `test_endringen_er_paa_justert_kurs` og `test_samme_tall_som_basen`, D (README-en) `test_readme_og_hjelpen_nevner_notatene`, etter at den overlevde på `84daf5a`; E (bryteren av viser notatene) `test_av_skjuler_notatene_og_sletter_ingenting`, F (Min liste med den eldste først) `test_alle_notatene_samlet_nyeste_foerst_med_lenke`, G (kursen fra dagen for trykket) `TestHandelen`, H (demoen uten det avsluttede kjøpet) `test_eksemplene_har_tall_og_ett_aapent_og_ett_avsluttet_kjoep`. Hver fil var lik HEAD etterpå | `S/spec-8-21-egne-notater-paa-aksjesiden.md` |
| 8.24, svaret 10.11 kl. 22:59 | 2 på `efb3f25` (A og B) og på nytt på `ae9e395` | A («?» satt tilbake ved Notater) `test_bryteren_staar_i_innstillinger_med_hjelpen`, B (Min liste uten knappene) `TestKnappeneIMinListe` og `TestMinListeEtterGjennomgangen`. Hver fil var lik HEAD etterpå | `S/spec-8-24-notatene-to-ting.md` |
| 8.23, svarene 10.11 kl. 13:54, 14:15, 14:53, 14:59, 15:54 og 15:57 | 17, én per del | alle fanget: A1 `test_radene_er_en_tabell_som_tabellen_over`, A2 `test_lenkene_i_kolonneraden_gaar_til_tabellen`, A3 `test_et_nytt_trykk_paa_samme_knapp_lukker`, A4 `test_alle_rutene_har_symbolet_endringen_og_styrken_i_lappen` og `test_volum_mot_vanlig_med_to_desimaler`, A5 `test_tabellen_er_aapen_og_har_hjelp_ved_kolonnene`, A6 `test_bryterne`, A7 `test_tallene_foelger_konstantene`, A8 `test_ved_0_staar_2_av_3_med_lenke`, tillegg 1 `test_med_alle_staar_begge_tallene`, B1 `test_tre_brikker`, B2 `test_kort_og_resten_bak_mer_om_grafen`, B3 `test_paa_aksjesiden`, B4 `test_med_en_endring_som_venter`, B5 `test_regnet_av_radene_som_er_lagret`, B6 `test_kortene_har_klassen_og_kanten`, B7 `test_bare_de_merkede_paa_oversikten`. Hver fil var lik før og etter | `S/spec-8-23-funnene-fra-brukertesten.md` |
| 8.22, svarene 10.11 kl. 13:38–22:55 og 11.11 kl. 14:29 | A–D og demoen før gjennomgangen; 4 for rettingene, 2 for tillegg 4, 9 for tillegg 3 og 3 for svarene kl. 14:29 | alle fanget. Etter gjennomgangen: forslagene skjules av søket, ønsker for MULTI og SCOIN tas i bruk, `bransjen` slipper dem gjennom, bekreftelsen sier «Oslo Børs» i demoen; steg 2 teller alle dagene og leser nøkkelen; tillegg 3 og svarene kl. 14:29 med testene navngitt i spesifikasjonen | `S/spec-8-22-foelg-en-aksje-og-min-liste.md` |
| 8.25, svarene 10.11 kl. 22:59 og 11.11 kl. 14:33 | 4 på `de66640` (A–D) og på nytt på `d25271a`; 1 på `5862d1f` (`omvisning_side=None` i `folg_side`) | alle fanget av `tests/test_omvisningen_8_25.py`: A (børsometeret før aksjesiden), B (et steg uten delen hoppes ikke over), C (et nei huskes ikke), D (omvisningen bare i demoen), og «Følg en aksje» `test_hver_side_vet_hvilken_side_den_er` og `test_foelg_en_aksje_er_folg_i_omvisningen`. Hver fil var lik HEAD etterpå | `S/spec-8-25-spill-av-omvisningen.md` |
| 10.10, svarene 10.11 kl. 16:18 og 11.11 kl. 17:21 og 19:30 | 5 (A–E) på `2c2d5b1` og på nytt etter rettingene; 3 (F–H) på `5567b81`; 1 (I) på `de9a4ff` | alle fanget av `tests/test_rikere_ki_tekster.py` og `tests/test_rikere_ki_tekster_tillegg.py`: A (navnene uten 3 av 3 først), B (tall som er 0 i prompten), C (setningen med færre navn), D (modellnavnet), E (setningen om brukertesten), F (Min liste med alle aksjene), G (snittet alltid rundet opp), H (fire børsdager), I (formen for én bransje med «mest»). Hver fil var lik HEAD etterpå | `S/spec-10-10-rikere-ki-tekster.md` |
| 8.26, svarene 11.11 kl. 16:58–22:20 og 12.11 kl. 09:58 og 10:16 | 26: én per del 1–6, én per tillegg 6, 8, 10 og 12, M13–M26 for tilleggene 5–20, og M27 og M28 for tilleggene 21 og 22 | alle fanget av `tests/test_vis_meg_rundt_8_26.py`. Del 4 ble fanget i demoen; testbasen for den ekte versjonen har ingen aksje uten kurser, så den varianten besto. M27 og M28 står i sesjonsloggen for 8.26. Hver fil var lik HEAD etterpå | `S/spec-8-26-vis-meg-rundt-spiller-av-siden.md` |
| 3.7, svarene 11.11 kl. 22:07 og 12.11 kl. 16:32–19:06, med tillegg 4 | 7: A (nettleseren før spørsmålet), T4 (fristen uten svar), B (linja uten modell), T2 (Ollama finnes ikke), T3 (like linjer i `.env`), VG1 (svaret på standard inn) og spørsmål 26 (regelen for lenker med blå farge) | alle fanget, B av `tests/test_ki_visning.py` og de andre av `tests/test_snarveien_foer_nettleseren_3_7.py`. Hver fil var lik HEAD etterpå | `S/spec-3-7-snarveien-spoer-foer-nettleseren.md` |
| 10.11, svaret 12.11 kl. 19:06 | 1: grunnen for formen uten «av bransjene med minst to aksjer» tatt bort i `src/ki_dagen.py` (`if False:`) | fanget av `test_mest_uten_av_bransjene_stoppes` (to former) og `test_den_gamle_formen_faar_en_egen_grunn` i `tests/test_mest_av_bransjene.py`. Fila var lik HEAD etterpå | `S/spec-10-11-mest-av-bransjene-med-minst-to-aksjer.md` |
| 8.27, svarene 11.11 kl. 21:09–22:20, 12.11 kl. 10:16 og 13.11 kl. 10:18 | 9: A (knappen med bryteren av), B (notatene i motsatt rekkefølge), C (første dag med kurs), D (linja om demoen i den ekte), E (tre notater på aksjesiden), ECH1 (aldri en tidligere dag), ECH4 (Esc med hjelpen åpen), F (steget med «Notater» av) og G (mer luft i raden) | alle fanget av `tests/test_notatpanel_8_27.py`, én klasse per del. Hver fil var lik HEAD etterpå | `S/spec-8-27-mine-notater-i-panel.md` |
| 8.19, svarene 12.11 kl. 17:01–20:42 | 2: grenen «før kl. 22 en børsdag gir i dag» tatt bort i `src/boersdag.py`, og `kursdag_felles` med den nyeste kursdagen (`max`) i `src/app.py` (spørsmål 10) | fanget, den første av `test_teksten`, `test_klokkeslettet_kommer_fra_tidsgrensen` og `test_den_ekte_versjonen_viser_linja`, den andre av `test_ech2_en_aksje_mangler_dagen`, alle i `tests/test_neste_henting.py`. Hver fil var lik HEAD etterpå | `S/spec-8-19-neste-henting-i-stripa.md` |
| 8.28, svarene 12.11 kl. 20:04 og 20:06 | 1: lista fikk 16 aksjer i stedet for 15 (`MEST_OMSATTE_ANTALL + 1`) i `src/ferdige_lister.py` | fanget av to tester i `tests/test_de_15_mest_omsatte_8_28.py`. Fila var lik HEAD etterpå | `S/spec-8-28-de-15-mest-omsatte.md` |
| 9.11, svarene 12.11 kl. 18:00–20:40 og tillegg 6 | 3: «*Konsekvenser:*» fjernet fra FR-108 på `d38e1101`, og FR-108 med «ja» og FR-412 med «nei» i tabellen i §2 13.11 | fanget av `test_hvert_krav_har_konsekvenser` og `test_de_aatte_som_ikke_er_i_v1_staar_som_senere` i `tests/test_prd_9_11.py`. Fila var lik før og etter, målt med sha256 | `S/spec-9-11-prd-etter-tilbakemeldingen.md` |
| 8.29, svarene 13.11 kl. 10:32–10:54 og 10:59–11:02, og ønsket kl. 20:35 | 2: M1 på `be35000a`, `min-height: 30px` til `20px` for brikkene i steg 3 i `stil.css`; M2 for tillegg 2, `verdi >= terskel` til `verdi > terskel` i makroen `styrke` i `_brikker.html`, fanget av 7 tester i `tests/test_kom_i_gang_8_29.py` og `tests/test_historikken.py` | fanget av `test_brikkene_i_stilen` og `test_delen_i_nettleseren` ved 1280, 700 og 390 px i demoen (den ekte versjonen har ingen ferdige lister). `stil.css` var lik HEAD etterpå | `S/spec-8-29-din-egen-liste-kom-i-gang.md` |
| 3.3k, svarene 12.11 kl. 17:09 og 21:15 | 1: M1, notatene på aksjesiden og investorsiden byttet om i README-en | fanget av `test_begge_bildene_ligger_i_docs_appen_med_alt_tekst_og_teksten_under` i `tests/test_docker.py`. README-en var lik HEAD etterpå (`git hash-object`) | `S/spec-3-3k-bildene-av-appen-i-readme.md` |
| 9.12, tillegg 2 | 1: «Du bør kjøpe aksjene med gul ramme.» satt inn i en kopi av `boersometer.html` på `349f052b` | fanget av `test_ingen_raad_i_det_appen_viser` i `tests/test_raadordene_9_12.py`. Malen var lik HEAD etterpå, målt med sha256 | `S/spec-9-12-raadordene-i-alle-malene.md` |
| 8.30, svarene 14.11 kl. 05:10–05:13 | 1: M1 på `6de80813`, `--dempet-2` til `--strek-2` for de ledige rutene i `stil.css` | fanget av alle 8 testene i `tests/test_plassstreken_8_30.py`, også i nettleseren ved 1280 og 390 px. `stil.css` var lik HEAD etterpå, målt med sha256 og git-hashen | `S/spec-8-30-plassstreken-kontrast.md` |
| 8.31, tillegg 4 | M1 og M2 i `stil.css` på `04c26cdb`, tatt på nytt etter gjennomgangen | M1 (luften nederst i stegkortene 18 px) `test_stegkortene` i begge versjonene ved 1280 og 390 px; M2 (ringen rundt 3 av 3 i «Signalet dag for dag» i blekk) `test_styrken_for_en_dag` for LKSV i demoen og EQNR i den ekte versjonen. `stil.css` var lik HEAD etterpå, målt med git-hashen | `S/spec-8-31-maalene-i-nettleseren.md` |
| 2.17, svarene 14.11 kl. 05:41–05:49 | A–F på `92763443`, med `tests/test_ettertid_2_17.py` | A (`slett` uten `regnet = 'ettertid'`) `test_ny_utregning_og_sletting_roerer_bare_radene_i_ettertid` og `test_kommandoene_roerer_bare_radene_i_ettertid`; B (signalet regnet med kursen dagen etter) `test_likt_det_som_regnes_med_kursene_etter_dagen_fjernet`; C (`--slett-ettertid` og `--regn-ettertid-paa-nytt` byttet) `test_kommandoene_roerer_bare_radene_i_ettertid`; D (`les_periode` med radene i ettertid uten `med_ettertid`) `test_kveldsporten_ser_ikke_radene_i_ettertid`; E (demoen uten radene før STARTDAG) tre tester i `TestVisningen` og `test_radene_foer_startdagen_og_ingen_kveldsrad_eller_ki_tekst_endret`; F («i ettertid» borte fra cellen i «Signalet dag for dag») `test_signalet_dag_for_dag_merker_dagen_og_teller_dem` i begge versjonene. Hver fil var lik HEAD etter, målt med sha256 og git-hashen | `S/spec-2-17-signalet-regnet-i-ettertid.md` |
| 9.13, tillegg 3 | M1 og M2 på `8fe6b3cd`, med `tests/test_kvalitetssikring.py` | M1 (et testnavn i matrisen som ikke finnes) `test_hver_test_dokumentene_nevner_finnes`; M2 (spesifikasjonen for 9.13 satt til done uten rad) `test_hver_ferdige_spesifikasjon_har_en_rad`, i §3 og §5. Begge filene var like HEAD etterpå, målt med sha256 | `S/spec-9-13-dokumentrunden-etter-v1-1.md` |
| 2.18, svaret 16.11 kl. 09:51 | 1: malen før rettingen, `{% if detalj.ettertid %}` på `5bf104fd`, med den nye testen | fanget av `test_med_ki_av_ingen_melding_om_ki_for_dagen` i `tests/test_ettertid_2_17.py`, i begge versjonene | `S/spec-2-18-ki-setningen-i-ettertid.md` |
| 9.15, svaret 16.11 kl. 15:39 | 1: koden før rettingen, meldingene i `src/fetch_prices.py` og docstringen i `src/tilstand.py` på `c2adf7f5`, med de nye testene | fanget av `test_d1_stoppet_ved_midnatt_sier_at_dagen_faar_signalet_i_ettertid`, `test_d2_kan_skrives_til_gjelder_kveldsraden`, `test_d3_tilstand_sier_ikke_at_hullet_er_endelig` og `test_d4_les_inn_sier_at_dagene_faar_signalet_ved_neste_henting` i `tests/test_meldingene_9_15.py`, og D5 og D6 av `test_d5_minnenotatlager_med_kjoep_er_tatt_bort` og `test_d6_retningene_er_tatt_bort` | `S/spec-9-15-meldingene-og-det-som-ikke-brukes.md` |
| 9.16, gjennomgangen 17.11 (VG1) | 1: et ekstra element i `sjekkort-rad` bare med KI på, i `aksje.html` på `32885761` | fanget av `test_sjekkortene_er_like_med_ki_av_og_paa` i `tests/test_ki_visning.py`; malen ble satt tilbake | `S/spec-9-16-flere-brukerreiser.md` |
| 9.18, rettingene | 11: koden før hver retting, HE2, HE3, HE5, HE8, HE9, HE10, HE14, HE16, HE17 og HE18 på `bb8488dc`, og malen før ECH1 i gjennomgangen | fanget av `TestTilbakeTilMaaneden` i `tests/test_historikken.py`, `TestSlettSpoerFoerst` i `tests/test_notater.py`, `TestTabellenPaaSmalSkjerm`, `TestBoksenIOmvisningen`, `TestOmvisningenBlarBareNaarDetTrengs` og `TestStegetOmNotatene` i `tests/test_rettingene_9_18.py`, `test_teksten_og_steget_sier_at_av_ogsaa_skjuler_omvisningen`, `test_trend_sier_snittet_med_ord`, `test_oevrige_uten_en_gruppe_nevner_den_ikke`, `test_tre_stegkort_i_rekkefoelgen_fra_utdraget` og `test_linja_under_navnet_paa_smal_skjerm_har_merket` | `S/spec-9-18-rettingene-foer-brukertest-2.md` |
| 9.19, grensen | 3: bruddet på 760 px i vinduet (9.18), ett brudd på 743 px uten mellomtrinn, og brudd i vinduet uten boks og uten minstebredde | fanget av `test_styrken_og_retningen_en_gang_hver`, `test_med_rullefelt` og `test_en_dag_i_ettertid` i `tests/test_rettingene_9_18.py` | `S/spec-9-19-grensen-og-bildene.md` |
| 9.20, sporingen | 8: en rad fjernet for FR-415, FR-407 til §4.1, statusen for FR-111 satt til senere, en story som ikke finnes, et nummer endret i «uten hull», en antakelse lenket feil, en antakelse uten lenke i PRD-en, og et anker som ikke finnes i svarbrevet | fanget av `test_hver_id_i_prd_har_en_rad`, `test_avsnittet_er_der_overskriften_staar`, `test_statusen_er_regnet_av_tabellen_i_2`, `test_storyene_finnes_i_epics`, `test_numrene_som_mangler`, `test_antakelsene_begge_veier` og `test_lenkene_peker_paa_noe_som_finnes` i `tests/test_prd_sporing_9_20.py` | `S/spec-9-20-prd-mot-rubrikken.md` |
| 9.22, rettingene | 6: koden før hver retting på `origin/main` (`0c650e14`): del 2, 7, 9 og 10 i `morgensjekk.py`, «51 handelsdager» i FR-101 og i kilden, og knappen i `_notat.html` | fanget av `TestDagsfilene`, `TestTaggene`, `TestLekkasjesjekken` og `TestRegel20` i `tests/test_morgensjekken_9_22.py` (10 av 11 feilet; den siste passer på at en ny tag fortsatt merkes), `tests/test_boersdager_9_22.py` og `test_knappen_ved_notatet_heter_som_i_spoersmaalet_med_salg` i `tests/test_notater.py` | `S/spec-9-22-morgensjekken-og-to-rettinger.md` |
| 9.23, rettingene | 3: koden før hver retting på `origin/main` (`beb6aa15`): «51 handelsdager» på de to stedene, tiden fra git med `--date=format-local`, og feltene i del 1 skilt med «\|» før ECH1 i gjennomgangen | fanget av `TestBoersdagerIKoden` i `tests/test_boersdager_9_23.py` (3 av 4 feilet; den siste passer på at «handelsdag» står der det er brukt med vilje) og `TestNorskTid` i `tests/test_morgensjekken_9_23.py` | `S/spec-9-23-boersdager-og-norsk-tid.md` |
| 2.10, delene | 5: M1–M5 i `src/eodhd.py`, `src/lagring_sqlite.py` og `0015_hoey_lav.sql`: adapteren krever `high` og `low`, høy under lav slipper gjennom, lageret leser alltid kolonnene, 0015 uten CHECK, og lageret skriver ikke `hoey` | fanget av `tests/test_hoey_lav_2_10.py`: M1 `test_hentingen_stopper_ikke_naar_hoey_eller_lav_mangler` og tre i `TestAdapteren`, M2 `test_high_under_low_gir_ingen_av_dem`, M3 `test_en_base_en_versjon_bak_leses_av_sjekken`, M4 `test_basen_avviser_det_kursrad_avviser`, M5 `test_sqlite_kurslager_gir_tilbake_det_som_ble_skrevet` | `S/spec-2-10-hoey-og-lav.md` |
| 2.19, delene | 6: M1–M6 i `src/eodhd.py` og `src/fetch_prices.py`: ingen sjekk mot `close`, sjekken mot `adjusted_close`, lik sluttkursen avvist, sjekken bare når begge finnes, og ingen linje om antallet for aksjene eller hovedindeksen | fanget av `tests/test_hoey_lav_mot_slutt_2_19.py`: M1 14, M2 12, M3 6, M4 6, M5 og M6 `test_hentingen_stopper_ikke_og_sier_hvor_mange` | `S/spec-2-19-hoey-og-lav-mot-slutt.md` |
| 9.25, rettingene | 5: koden før hver retting på `9ef4c60b`: «lista» om stjernen i `index.html`, «kl. 22» skrevet inn i fire maler, modellnavnet i parentes på oversikten, «symbolet» i steget og ordlista uten «Ticker», og steget for «Notater» borte | fanget av `TestE1MinListe`, `TestE2Klokkeslettet`, `TestE4Modellnavnet`, `TestE5Ticker` og `TestE6Notater` i `tests/test_ux_svarene_9_25.py` (13 av 14 feilet; den siste låser at sidene er som før med grensen kl. 22) | `S/spec-9-25-svarene-paa-ux-spoersmaalene.md` |
| 9.26, siden | 3: på siden og bildene før gjennomgangen, før `f8cf3fe3`: en bildefil som mangler, feil tall øverst og et anker som ikke finnes | fanget av `tests/test_skjermene_9_26.py` (hver mutant ga én feilende test av ni) | `S/spec-9-26-skjermene.md` |
| 9.27, rettingene | 2: koden før hver retting: på `85300ee5`, der «i kveld etter kl. 22» sto skrevet inn i statusene, og på `afa41456`, der statusene sa «i morgen» etter kl. 22 en børsdag og aksjesiden, merknaden i Min liste, «Er du sikker?» og «Følg en aksje» sa «i kveld» og «før kvelden» | fanget av `tests/test_statusene_9_27.py` (28 av 35 feilet på den første, og 34 av 42 på den andre; de som besto, skal si det samme før og etter) | `S/spec-9-27-statusene-regner-dagen.md` |
| 9.28, rettingen | 1: koden før rettingen, på `29cb5e45`, der en egen aksje som bare var tatt inn, sto som «Hentet» og med teksten om at EODHD ikke ga kurser | fanget av `tests/test_tatt_inn_9_28.py` (20 av 24 feilet; de som besto, skal si det samme før og etter) | `S/spec-9-28-tatt-inn-uten-kurser.md` |
| 2.21, rettingen | 1: koden før rettingen, på `f01dd638`, der en aksje som ble tatt inn igjen, beholdt dagen den først kom inn | fanget av `tests/test_ut_og_inn_2_21.py` (6 av 8 feilet; de to som besto, er vakter som skal si det samme før og etter) | `S/spec-2-21-ut-og-inn-igjen.md` |
| 2.22, rettingen | 1: koden før rettingen, på `852f1aa9`, der kjøringen som tar inn en aksje uten kall, endte med kode 1 | fanget av `tests/test_kode_4_2_22.py` (8 av 15 feilet; de sju som besto, er vakter for at kode 1 står der noe mangler) | `S/spec-2-22-egen-kode-for-tatt-inn.md` |
| 2.25, mutantene | 13: stoppen når dagens kall er brukt, rekkefølgen «fjern før følg», taket på 18, fristen på 10 s og unntakene mot Ollama, tatt ut eller endret én om gangen | alle fanget av `tests/test_laaste_regler_2_25.py`; fem av dem også av eldre tester, så G8 og deler av G14 var alt låst | `S/spec-2-25-tester-etter-kodegjennomgangen.md` |
| 10.14, rettingen | 2: koden før rettingen, på `12adcdb1`, der hentingen alltid sendte grunnlaget uten merket, og `sqlite3.Error` tatt ut av unntaket når omsetningen leses | fanget av `tests/test_utenfor_maalingen_10_14.py` (12 av 21 feilet før rettingen, og 1 med mutanten) | `S/spec-10-14-utenfor-maalingen-i-hentingen.md` |
| 10.16, rettingen | 4: koden før rettingen, på `b5b212d7`, der kontrollen ikke kjente formene; koden på `9929a627`, med promptversjon 6; koden på `11c1edbc`, før rettingene etter gjennomgangen av promptversjon 7; og `_dagene` tatt ut av punkt 1 i `kontroller` | fanget av `tests/test_formene_10_16.py` (197 av 230 feilet før rettingen), `tests/test_promptversjon_7_10_16.py` (28 av 49, og så 13 av 62) og `test_tekstene_fra_45_stoppes` i `tests/test_ki_modell.py` (1 med mutanten) | `S/spec-10-16-teksten-bestaar-bare-med-formene.md` |
| 9.29, rettingen | 5: dokumentene før rettingen, på `24c52099`; dobbeltklikket flyttet bak Docker under «Kom i gang»; en Docker-kommando til under «Status»; en tredje kommando uten kodeformat på linja «Med Docker»; og underpunktet flyttet under «Testene» | fanget av `tests/test_uklare_krav_9_29.py` (6 av 6 feilet før rettingen, og 2 med underpunktet flyttet) og `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` i `tests/test_docker.py` (1 med hver av de tre andre) | `S/spec-9-29-uklare-krav-og-docker-i-readme.md` |
| 9.30, rettingen | 1: dokumentene før rettingen, på `73cbd4ef`, uten `docs/designen.md`, underpunktet og setningene | fanget av `tests/test_designen_9_30.py` (7 av 7 feilet før rettingen) | `S/spec-9-30-historien-om-designen.md` |
| 9.31, rettingen | 17: README-en før rettingen, på `001726e0`; et bilde som mangler, feil tekst under et bilde, en alt-tekst uten «Eksempeltall», to bilder som har byttet plass, «Tilbake til README» borte, et bilde igjen i README-en, feil antall i lenkelinja, lenkelinja borte, «Til faglærer» etter tabellen, tabellen uten knapp, ankeret borte, en rad borte i tabellen, et femte punkt under «Til faglærer», og en tekstfil til i `docs/appen/` | fanget av testene i `tests/test_docker.py`, `tests/test_vis_meg_rundt_8_26.py` og `tests/test_uklare_krav_9_29.py` (18 feilet før rettingen, og 1–10 for hver av de seksten) | `S/spec-9-31-readme-ryddes.md` |
| 8.32, rettingen | 1: koden før rettingen, på `fc53fba6`, uten linja i kortet og med strek bare ved 3 av 3 i tabellen i børsometeret | fanget av `tests/test_halvfet_og_strek_8_32.py` (13 av 13 feilet før rettingen) | `S/spec-8-32-halvfet-og-strek.md` |
| 9.32, rettingen | 15: README-en med én endring uten commit hver (P1–P15), som en rad for mye synlig, knappen uten navn, en setning borte eller linja i «Status» endret | alle fanget; `tests/test_readme_runden_9_32.py` feilet 9 av 9 før rettingen | `S/spec-9-32-readme-runden.md` |
| 9.33, rettingen | 1: `tester.yml` før rettingen, med 15 minutter for jobben og steg uten egen grense | fanget av `tests/test_grensen_for_macos_jobben_9_33.py` (4 av 5 feilet før rettingen) | `S/spec-9-33-grensen-for-macos-jobben.md` |
| 8.33, rettingen | 2: malen uten knappen, på `399c0c26`, og den gamle teksten i avvisningen, på `a713600b` | fanget av `tests/test_angre_ved_hver_som_fjernes_8_33.py` (10 av 14 feilet før rettingen av malen, og 1 av 17 før rettingen av teksten) | `S/spec-8-33-angre-ved-hver-som-fjernes.md` |
| 2.27, rettingen | 1: koden før rettingen, på `dc42ebbf`, der basen bare åpnes når et ønske venter eller en egen aksje mangler kurser | fanget av `tests/test_bransjen_rettes_uten_oensker_2_27.py` (4 av 7 feilet før rettingen; de tre andre vokter at basen ikke åpnes); de fire testene etter gjennomgangen er ikke mutasjonsprøvd | `S/spec-2-27-bransjen-rettes-uten-oensker.md` |
| 2.28, del 1, testene først | 1: koden på main (`46b65544`), før `bbd0e508` og `d0d704f3` | fanget av `tests/test_siste_boersdag_2_28.py`: 18 av 51 tester feilet mot main (`e539f1a1`). Testene for bildet fra starten (`b7d94ced`) er ikke mutasjonsprøvd | `S/spec-2-28-siste-boersdag-naar-appen-aapnes.md` |
| 4.5, testene først | 3, prøvd 26.12 på commitene etter rebasen: koden på main (`c8f47ec5`), før `d72a743c`; koden før regelen om ‹ › (`02fdcedc`); og koden før BL1 og TH3 (`bc511c45`) | fanget av `tests/test_retningssetningen_4_5.py`: 80 av 113 tester feilet mot main (`bc0dca4a`); 4 av 203 i `tests/test_ki_dagen.py` og `tests/test_retningssetningen_4_5.py` før regelen om ‹ › (`b571e15a`); 2 av 255 i de fire filene før BL1 og TH3 (`56acdc3f`) | `S/spec-4-5-retningssetningen-ferdig.md` |
| 2.28, del 2, testene først | 3: koden før del 2 (`df0290c0`), prøvd 23.12 før `9fbc5b42`, `1a354abd`, `787e6af6` og `f45fbbf4`; og 26.12 to endringer gjort i minnet med en plugin i scratchpad, uten å endre filene: feltene `behov` og `behov_foer_kvelden` byttet, og `kvotefil.les` uten sjekken av typene | fanget av `tests/test_kallene_og_tekstene_2_28b.py`: 26 av 33 tester feilet før koden (de 7 andre er vern), og 15 av 157 i de fem andre filene (`e71b9c56` og `7204f908`); 2 av 2 i `test_oenskene_som_venter` med feltene byttet (`69b972fd`); 6 av 12 i `test_uten_en_fil_som_kan_leses` uten sjekken av typene (`2b968fbf`) | `S/spec-2-28b-kallene-og-tekstene.md` |
| 8.55, etter byggingen | 15. Seks prøvd 28.12 på `345e5982`: tidspunktet til linja ikke sjekket (M1), bare id-en til kortet sjekket (M2), ingen kvittering når kortet er borte (M3), `slettet=` med videre i panelet (M4), knappen for en aksje som er tatt ut (M5) og «Angre» som setter inn to ganger (M6) | fanget av `tests/test_slett_linja_8_55.py`: M1 og M2 av 2 tester hver, M3 av 3, og M4, M5 og M6 av 1 hver. Ni prøvd med rettingene etter gjennomgangen (`1be9053a`): ECH1 (M7 og M8), BL1–BL4 (M9–M12), TH2 (M13), TH1 (M14) og TH4 (M15): M7 av 2, M13 av 3 og de andre av 1 hver | `S/spec-8-55-slett-linja-og-bunnteksten.md` |
| 8.56, testene først | 2, prøvd 27.12 før rebasen på `ae41e851`, med fila kopiert først og lik etterpå: `setning_om_bedre` tatt ut av `promptens_avtrykk` i `tests/test_ki_dagen.py`; og `_skriv_reserve` i `src/ki_tekst.py` som gir `None` uten å lagre | fanget av `tests/test_retningssetningen_4_5.py`: 1 av 3 i `test_avtrykket_tar_med_de_nye_funksjonene` (`a2c10d5b`); og av `tests/test_reservetekst_4_4.py`: 2 av 2 i `TestHeleVeien` (`a1bebbf1`) | `S/spec-8-56-lave-punkter.md` |
| 8.58, etter gjennomgangen | 6 på `be850ab7`, prøvd 28.12 i en kopi utenfor repoet: M1 en aksje som venter på å fjernes, legges til på nytt; M2 plassene regnes uten ønskene som venter; M3 ønskene som venter, slettes; M4 taket regnes før låsen; M5 uten `max(0, …)`; M6 uten `urlencode` i omdirigeringen | fanget av `tests/test_legg_til_i_lista_8_58.py`: M1 1, M2 8, M3 7, M4 1 og M5 1 av 31. M6 overlevde, fordi Flask koder adressen selv. M1 overlevde først, fordi testaksjen ikke sto i børslista (rettet i `15f25d7b`), og M4 og M5 var hull gjennomgangen fant (`4a1ca3fb`) | `S/spec-8-58-legg-til-i-lista.md` |
| 2.20, rettingen | 1: koden før rettingen, på `cded207e`, der målingen tar de eldste først alle dager | fanget av `tests/test_loerdagsmaalingen_2_20.py` (28 av 36 feilet før rettingen; de åtte andre vokter det som skal være uendret); de to testene etter gjennomgangen er ikke mutasjonsprøvd | `S/spec-2-20-loerdagsmaalingen.md` |
| 2.30, testene først | 1: koden på main (`c57fdf08`), der bare lørdag og søndag måler gruppa først | fanget av `tests/test_maalingen_paa_helligdager_2_30.py` (32 av 43 feilet før koden; de elleve andre vokter det som skal være uendret) | `S/spec-2-30-maalingen-paa-helligdager.md` |
| 8.57, testene først | 15, prøvd 28.12, 14 av dem før rebasen på `3be9a348`, satt tilbake etter hver prøve: bildet fra starten lest på nytt i `src/lagring_sqlite.py` (2), kvoten lest igjen etter Ctrl+C, klokka uten omregning til UTC, tekstene for en tom base i `src/fetch_prices.py` (2), grensen som «22:00», låsen og demovernet i `src/hentelaas.py` (3), `start/start.ps1` (3), innledningen i `innstillinger.html` (prøvd to ganger) og ventingen i `_tre_commits` | fanget av `tests/test_siste_boersdag_2_28.py`, `tests/test_kallene_og_tekstene_2_28b.py`, `tests/test_vinduet_og_nattkjoeringen_2_28c.py`, `tests/test_fetch_prices.py` og `tests/test_de_smaa_tekstene_8_38.py`; den første prøven av C5 overlevde, og testen ble strammet inn. Testene for 514, 662, 664, 665, 668, 685, C1, C2 og C3 og ECH1 i gjennomgangen feilet mot koden på main | `S/spec-8-57-smaa-punkter.md` |
| 8.59 | 12, prøvd 28.12 og 29.12, satt tilbake med `git checkout`: målingen gjetter på børsdagen (701); starten av perioden med sommertid (702); vakten «over dagens» slått av (TH1); en sjekk som henger etter FERDIG, regnet som kode 0 i `start/start.ps1` (686); i «Slett linja» og «Angre» beskjeden for en annen aksje (TH5), ankeret (TH6), hele navnet på knappen (TH7), `role="status"` og året (TH8, 2), basefeilen (TH9) og låsen ved samtidige trykk (TH10); teksten over listene når bare «De 18 mest omsatte» finnes (TH12) | fanget av `tests/test_omsetning.py`, `tests/test_maalingen_paa_helligdager_2_30.py`, `tests/test_vinduet_og_nattkjoeringen_2_28c.py` og `tests/test_slett_linja_8_55.py`. Testene for 661, 686, ECH5 og AKF2 feilet før koden | `S/spec-8-59-lave-punkter.md` |
| 8.60 | 12, prøvd 29.12, satt tilbake med `git checkout`: rammen regnet for alle rutene, bredden av endringen utelatt, styrken bare på nivå 2, linja uten rutenett, endringen regnet med 0,4 em og høyden av ringen utelatt (E1, 6); «ikke vurdert» får aldri plass (E2); «lavt» tilbake i `VOLUMORD` (E3); «Rammen» sier at begge rammene står en annen dag (E4); «Uten ramme» også en annen dag (E5); endringen klemt i høyden og styrken trukket inn over endringen (målingen, 2) | fanget av `tests/test_boersometeret_8_60.py`. Linja uten rutenett ble først bare fanget av testen som leser stilen, og målingen ble gjort strengere (`0d7eb09c`). Styrken over endringen ble bare fanget av testen fra gjennomgangen (`331460c6`). Testene for E1–E5 og X1 feilet før koden, og målingen av tallene i «Volum mot vanlig» feilet på koden før `fe1c8728` | `S/spec-8-60-boersometeret.md` |
| 8.61 | 6, prøvd 30.12, satt tilbake med `git checkout`: den gule rammen borte, én kolonne på smal skjerm, streken i prøven borte (TH1), feil tekst for «det siste året» (TH2), «– ikke børsdag» bare i måneder som har en, og «i ettertid» tilbake i sammendraget | fanget av `tests/test_signalet_dag_for_dag_8_61.py`. 34 av testene feilet på koden før endringen, to av dem også på grunn av en feil i testen selv, rettet etterpå. Målingen av den faste kolonnen feilet på stilen før rettingen | `S/spec-8-61-signalet-dag-for-dag.md` |
| 8.34, rettingen | 3: koden før rettingen, på `fc11d6fa`; overskriften der telleren og nevneren telles av to mengder, på `8df41071`; og koden før rettingene etter svarene 07.12, på `483bbb30` | fanget av `tests/test_aksjer_som_venter_8_34.py` (40 av 54 feilet før rettingen, i versjonen som lot seg samle; 2 av 4 før rettingen av telleren; 28 av 95 før rettingene etter svarene) | `S/spec-8-34-aksjer-som-venter.md` |
| 8.36, rettingen | 1: malene før rettingen, på `187370d8`, der hoppene går til `#aksjene` og valget står ved tittelen i Min liste | fanget av `tests/test_hoppene_8_36.py` (56 av 65 feilet før rettingen; de ni andre vokter det som skal være uendret); testen for tom Min liste er prøvd ved å fjerne hver lukking | `S/spec-8-36-hoppene.md` |
| 8.35, rettingen | 3: demoen før rettingen, på `3a71c4f0`, og byttet med full liste uten `and not gammel` i `folg.html` og uten `gammel is None` i `app.py` | fanget av `tests/test_demoen_med_18_8_35.py` (37 av 43 feilet før rettingen; hver av de to mutasjonene felte sin test); testen for røret i CI feilet før rettingen i `tests/test_grensen_for_macos_jobben_9_33.py` | `S/spec-8-35-demoen-med-18-aksjer.md` |
| 8.37a, rettingen | 2: koden før rettingen, på `2c397608`, og `vis` i slett-skjemaet låst til `min-liste` | fanget av `tests/test_tenkt_kjoep_tas_bort_8_37a.py` (19 av 22 feilet før rettingen; én av de 19 var en feil i testen selv, rettet før koden) og av `test_slettingen_fra_min_liste_med_alle_aksjene` i `tests/test_notater.py` | `S/spec-8-37-ombyggingen-av-notatene.md` |
| 8.37b, rettingen | 2: koden før rettingen, på `fafd31d8`, og nøkkelen i `0017_notatlinje.sql` byttet til tidspunktet først | fanget av `tests/test_notatkortet_8_37b.py` (55 av 61 feilet før rettingen; 4 av 12 migreringstester feilet med mutasjonen; de 14 testene for dobbel post og rekkefølgen feilet alle før rettingen) | `S/spec-8-37-ombyggingen-av-notatene.md` |
| 8.41, rettingen | 4: koden før rettingen; `_folg_tilbake` som ser bort fra `fra` ved et bytte; «Velg en annen» tilbake til `/folg`; en håndskrevet `/aksje/`-lenke i `index.html` | fanget av `tests/test_tilbake_lenken_8_41.py` (228 av 245 feilet før byggingen mot fila slik den var da; 80 av de nye og endrede testene feilet mot koden uten rettingene etter gjennomgangen; `test_et_bytte_med_fra_gaar_hele_veien`, `test_velg_en_annen_beholder_hvor_man_kom_fra` og `test_ingen_mal_skriver_en_aksjelenke_selv` feilet med hver sin mutant) | `S/spec-8-41-tilbake-lenken.md` |
| 8.37c, rettingen | 4: koden før byggingen, på `952f5695`; koden fra PR 1 før steg 22–29; koden før rettingene etter svaret 09.12 kl. 01:35 i PR 1, på `1e3055d4`; og i PR 2, på `58730d4a` | fanget av `tests/test_omvisningen_8_37c.py` og `tests/test_omvisningen_8_37c_nettleser.py` (48 av 89 og 12 av 12 feilet før byggingen av PR 1; 44 av 135 feilet mot koden fra PR 1 før steg 22–29) og av testene for rettingene, blant dem `tests/test_omvisningen_8_37c_svarene.py` og `tests/test_omvisningen_8_37c_nettleser_svarene.py` (18 av 38 nye feilet før rettingene i PR 1, og 5 av de 12 første av 13 nye før rettingene i PR 2; G2 og G8 krevde ingen endring i koden, og testene vokter det); for rettingene etter svaret kl. 11:12 og de lave fra gjennomgangen av rettingene står ingen tall i spesifikasjonen | `S/spec-8-37c-omvisningen.md` |
| 9.34, rettingen | 9: koden før KI-delen når modellen er klar; koden før BL6; skriptene før BL8; hjelpen og installasjonen før BL5; `Ki-MerkKlar` tatt bort fra veien der Ollama startes (TH2); sjekken av merket flyttet foran (TH3); ett ord endret i avsnittene til faglæreren (TH4); koden før T1; koden før T3 | fanget av `tests/test_ki_visning.py`, `tests/test_ki_dagen.py`, `tests/test_dobbeltklikk.py`, `tests/test_snarveien_foer_nettleseren_3_7.py`, `tests/test_docker.py` og `tests/test_ki_tekst.py` (`TestMerketForModellen`, 10 av 10 feilet før T3) | `S/spec-9-34-readme-etter-proeven.md` |
| 8.38, rettingen | 8: koden før hver av de fem PR-ene; koden før rettingene S1–S16; koden før svarene på spørsmål 43, 45 og 46 og svaret kl. 15:36; `prd.md` før PRD-sjekken punkt 3 | fanget av testene i hver PR (27 av 31 feilet før #208, 53 av 59 før #209, alle før #210, 40 av 49 før #211 og 17 av 19 før #212), av testene for S1–S16, og av `TestSvaret10_12`, `test_43_ki_teksten_i_demoen`, `test_merket_forklart` og `TestPrdSjekken::test_punkt_3_prd_sier_det_appen_sier` | `S/spec-8-38-de-smaa-tekstene.md` |
| 8.39, rettingen | 4: koden før byggingen; koden før rettingene etter gjennomgangen 11.12; steg 15 før boksen øverst; steg 15 før delingen | fanget av `tests/test_kursgrafen_8_39.py`, `tests/test_kursgrafen_8_39_nettleser.py`, `tests/test_boersometeret_8_39.py` og `tests/test_rettingene_8_39_nettleser.py` (80 av 94 feilet før byggingen; 31 av 55 før rettingene; testen for boksen øverst ved alle tre størrelsene; 6 av 6 før delingen) | `S/spec-8-39-kursgrafen.md` |
| 8.42, rettingen | 5: koden før byggingen; koden før svaret 11.12 kl. 11:20; koden før tilleggene; koden før svarene kl. 20:20; koden før rettingene etter gjennomgangen 11.12 | fanget av `tests/test_dag_for_dag_8_42.py`, `tests/test_ordlista_8_42.py`, `tests/test_mer_om_grafen_8_42.py` og testene for tilleggene og rettingene (8 av 10 før svarene kl. 20:20; etter gjennomgangen feilet T1 8, T2 5, T4 3 og T5 4, og mutantene i L10–L13 ble fanget av 4, 8, 4 og 2) | `S/spec-8-42-dag-for-dag-og-ordlista.md` |
| 8.43, rettingen | 2: koden før byggingen; koden før rettingene etter gjennomgangen 12.12 | fanget av `tests/test_tre_nivaaer_8_43.py` (25 av 33 feilet før byggingen; etter gjennomgangen feilet testene for L1, L2, L3, L5, L7 og BL11 først, og TH1 og L8 ble prøvd mot en tenkt feil som ble satt tilbake) | `S/spec-8-43-tre-nivaaer.md` |
| 8.51, rettingen | 7: koden før hver av testcommitene `c946a3b0`, `86cfc440`, `54f4479f`, `9994b099`, `504f50a4`, `03fabfd0` og `7de3d19b` | fanget av `tests/test_ki_venter_8_51.py`, `tests/test_ki_lokal.py` og `tests/test_tomt_svar_10_15.py` (27 feilet før byggingen; etter gjennomgangen feilet 3, 17, 5, 10, 3 og 1) | `S/spec-8-51-ki-venter-paa-modellen.md` |
| 8.48, rettingen | 9: koden før testcommitene `9a78a6a1`, `75ed1b8c`, `f1e6e01e`, `ef1340ee`, `8e0ccd9f`, `b0767bc2` og `ffd59872`; koden før spørsmål 11 (`4a2c382b`) og 10 (`e5c0f6bd`) | fanget av `tests/test_omvisningen_i_to_deler_8_48.py`, `tests/test_omvisningen_i_to_deler_8_48_nettleser.py` og `tests/test_omvisningen_8_37c.py` (24, 15, 3, 4, 3, 1 og 14 feilet før rettingen; 4 før spørsmål 11 og 20 før spørsmål 10) | `S/spec-8-48-omvisningen-i-to-deler.md` |
| 8.46, rettingen | 15: koden før de tretten testcommitene etter gjennomgangen (`aa4253e5`, `4b2c7d06`, `e4dc5075`, `5ee4e0aa`, `3f992951`, `8c1119e8`, `f1555257`, `63c47fd4`, `30797fec`, `da0feef4` og `e4aa68d5`, tabellen kl. 08:00 i `docs/ai-prompts/2026-12-14.md`), og koden før `add9d24f` og `2f2fe58e` | fanget av `tests/test_boerslista_8_46.py` (alle tretten feilet; 13 feilet før T1 b, og T5 feilet med `TypeError`) | `S/spec-8-46-boerslista-og-soeket.md` |
| 8.47, rettingen | 15: koden før de tolv testcommitene i tabellen kl. 08:00 i `docs/ai-prompts/2026-12-14.md` (`c8421dce`, `9dbb8b4e`, `859f43c7`, `b35d0a53`, `666941c1`, `9715af57`, `6bfa9e85`, `123c437f`, `f15f8ac3`, `830e23c6`, `edb85e3a` og `1930e2d7`); koden før testene for T1, T2, T7 og T5 (`245fab5a`, `3b2bc232`, `0b58eaaa` og `a280d199`, kjørt samlet på `a280d199`); og koden før `ee2898f8` (T9) og `8498c2d8` (pausen på 15 sekunder) | fanget av `tests/test_installasjonen_uten_hjelp_8_47.py` og de andre testfilene i testcommitene (2, 2, 1, 1, 1, 5, 80, 20, 11, 27, 29 og 21 feilet; 35 feilet og 8 feil i oppsettet på `a280d199`, med `tests/test_dobbeltklikk.py`, og 5 av de 35 feilet alt før svarene; 2 feilet på `ee2898f8` og 6 før `8498c2d8`; testen i `ac71974d` er endret i samme commit som rettingen, og ingen rød kjøring er ført for den) | `S/spec-8-47-installasjonen-uten-hjelp.md` |
| 8.52, rettingen | 1: koden før rettingen, `50b12018` | fanget av `tests/test_maanedsknappene_8_52.py` (alle fire feilet på `b1c5dc80` før rettingen; testene for rettingene etter gjennomgangen er ikke kjørt mot `83f22686`, fordi den lokale kjøringen ble stoppet for lite minne) | `S/spec-8-52-maanedsknappene.md` |
| 10.15, rettingen | 3: koden før rettingen, på `85c00475`, der et tomt svar stoppet resten; «tegn som ikke kan lagres» som slaget tjenesten; og setningen på siden før rettingen | fanget av `tests/test_tomt_svar_10_15.py` (38 av 111 feilet før rettingen, 3 feilet med mutanten, og 5 av 6 før setningen ble rettet) | `S/spec-10-15-tomt-svar-gjelder-bare-den-ene-aksjen.md` |
| 2.24, rettingen | 2: koden før rettingen, på `8ff27c2d`, der et delvis svar erstattet året, og koden før tillegget, på `ad649cdd`, der 50 mot 100 i basen ble skrevet | fanget av `tests/test_delvis_svar_2_24.py` (11 av 29 feilet før rettingen, og 6 av de nye før tillegget) | `S/spec-2-24-delvis-svar-erstatter-ikke-aaret.md` |
| 10.13, rettingen | 1: koden før rettingen, på `fe7d525a`, der teksten om dagen for en valgt dag ble regnet av lista i dag, og stjernen på en aksje som er tatt ut, ga 400 | fanget av `tests/test_valgt_dag_10_13.py` (6 av 12 feilet; de seks som besto, er vakter) | `S/spec-10-13-boersdagen-kort-fortalt-paa-en-valgt-dag.md` |
| 2.23, rettingen | 1: koden før rettingen, på `733b077d`, der `--les-inn` avviste en egen aksje | fanget av `tests/test_les_inn_2_23.py` (7 av 15 feilet; de åtte som besto, er vakter for det som skal være som før) | `S/spec-2-23-les-inn-egne-aksjer.md` |
| 8.2b | Ma1–Md1, Me1–Me5, Mg1 | Ma1 `test_stjernen_sender_til_tabellen_naar_raden_er_borte`, Ma2 `test_hovedindeksen_og_soeylene_har_hvert_sitt_vindu`, Mb1 `test_grafen_har_felt_til_tallene_datoene_og_navnene`, Mb2 `test_demoen_sier_at_ki_teksten_bare_er_for_siste_boersdag`, Mc1 `test_tallene_i_ki_teksten_har_prikket_strek`, Mc2 `test_kortet_retning_sier_hva_sjekkene_ga`, Md1 `test_min_liste_har_tittelen_med_antallet` (etter at testen fikk med «Alle»), Me1 `test_summen_under_sjekkene`, Me2 `test_grensen_for_moerk_soeyle_er_tallet_slik_det_vises`, Me3 `test_hvert_spoersmaalstegn_staar_ved_det_det_forklarer`, Me4 `test_styrken_staar_i_rutene_som_i_tabellen`, Me5 `test_spoersmaalstegnet_for_periodene_staar_foerst`, Mg1 `test_feltet_flytter_til_knappen_i_et_annet_kort`, med `-x` 03.11–04.11 | `S/spec-8-2b-…` |
| 8.2a | M1–M5 | M1 `test_periodeknappene_og_velg_dag_gaar_til_kursgrafen`, M2 `test_aksjen_uten_kurser_har_en_rad_nederst_og_ingen_fotnote`, M3 `test_symbolene_over_soeylene_lenker_til_aksjesiden[/]`, M4 `test_raden_sier_hvorfor_med_samme_tall_som_aksjesiden[/]`, M5 `test_sortert_er_hele_lista_en_liste_uten_delene[synkende]` | `S/spec-8-2a-…` |
| 9.1 | Q1–Q4 | Q1, Q3 og Q4 `test_hver_ferdige_spesifikasjon_har_en_rad`, Q2 `test_hver_test_dokumentene_nevner_finnes` | `S/spec-9-1-…` |
| 9.7 | A1–A5 | A1 `test_ruff_check_finner_ingenting`, A2 og A3 `test_ruff_format_er_kjoert`, A4 `test_ci_kjoerer_ruff_foer_testene`, A5 `test_ingen_modul_i_src_bruker_meldinger` | `S/spec-9-7-…` |
| 2.9b | S1–S6 | S1 `test_en_soeyle_per_aksje_med_kurs_fra_stoerst_fall`, S2 `test_antallet_telles_med_en_kortere_liste`, S3 `test_den_stiplede_linja_er_groenn_naar_indeksen_steg_og_roed_naar_den_falt`, S4 og S5 `test_ingen_aksje_med_rad_foer_dagen_navngis_uten_soeyler`, S6 `test_hoeyden_er_paa_endringen_slik_den_vises` | `S/spec-2-9b-…` |
| 2.9c | C1–C6 | C1 `test_linja_starter_paa_aksjens_kurs_og_foelger_indeksen`, C2 `test_startdagen_er_grafens_foerste_dag_ikke_indeksens`, C3 `test_uten_indeks_ingen_linje_og_grafen_sier_det`, C4 `test_uten_grafens_foerste_dag_starter_linja_paa_den_neste`, C5 `test_teksten_sier_hva_linja_er_uten_raad`, C6 `test_hjelpen_for_linja_ogsaa_uten_snitt` | `S/spec-2-9c-…` |
| 9.8 | S1–S8 | S1 `test_ingen_fil_under_agents_er_sporet` og `test_det_finnes_ingen_agents_i_rotmappa`, S2 og S4 `test_manifestet_har_bare_claude_code`, S3 `test_det_finnes_ingen_agents_i_rotmappa`, S5 `test_mappestrukturen_nevner_bmad_og_claude_skills_ikke_agents`, S6 `test_lekkasjesjekken_unntar_ikke_agents`, S7 `test_gitignore_uten_nextjs_men_med_node_og_byggemappene`, S8 `test_env_example_har_variablene_koden_leser_og_kallene_en_henting_bruker` | `S/spec-9-8-…` |

*Rettet 2026-11-11 (story 8.26, gruppens ønske kl. 17:48):* filteret på signalet er tatt bort, og med det `test_ved_0_staar_2_av_3_med_lenke`, som fanget mutanten A8 i 8.23. Raden over står som historikk.

*Lagt til 2026-10-20 (story 2.3, kl. 22):* testene for grensen fikk nye navn da grensen gikk tilbake til kl. 22:00 fra 20.10. I radene «2.3» og «2.3, kl. 21» over er `test_boersdag_kl_20_59_59_gir_0_kall_og_nevner_flagget` nå `test_boersdag_kl_21_59_59_gir_0_kall_og_nevner_flagget`, `test_kl_20_59_i_oslo_i_november_nekter` nå `test_kl_21_59_i_oslo_i_november_nekter`, `test_grensen_er_kl_21` nå `test_grensen_er_kl_22` og `test_kl_21_presis_henter` nå `test_kl_22_presis_henter`. De gamle navnene står i `OMDOEPT` i `tests/test_kvalitetssikring.py`.
