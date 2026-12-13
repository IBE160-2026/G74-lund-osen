---
title: 'Story 8.46: Lista over Oslo Børs hentes, og søket på «Følg en aksje» viser treff fra starten først'
type: 'feature'
created: '2026-12-13'
updated: 2026-12-13T22:45
status: 'in-review'
route: 'dispatch'
baseline_commit: '88ca1c67'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-13.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-12-velge-og-bytte-aksjer.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-43-tre-nivaaer.md'
  - '{project-root}/_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/malinger.md'
---

Skrevet 13.12 kl. 22:05 (`date`) på grenen `story-8-46-boerslista-og-soeket`, i
en egen worktree fra `88ca1c67` (`origin/main`). Basen, `data/`, `.env` og
`_privat/` er ikke rørt. Ingen API-kall, ingen modell og ingenting fra nettet i
testene (AD-8). **Ingen pytest i natt:** gruppen tar brukertest 3 på denne
maskinen, låsen for pytest står, og 8.44 går foran. Hver test er skrevet i en
egen commit før rettingen, og den røde kjøringen tas når pytest er tillatt
(«Den røde kjøringen» under). Grenen flettes ikke før mandag (gruppens svar
13.12 kl. 21:32).

## Bakgrunn

README-prøven 13.12: en testperson installerte den ekte versjonen fra
README-en på egen maskin, med egen gratis nøkkel. «Følg en aksje» viste ingen
aksjer, og de ferdige listene i steg 3 («Velg aksjene dine» i
`src/templates/_egne.html`) var tomme. I demoen skrev personen «b» i søket og
fikk Vikvåg Forbruk først, fordi søket treffer inne i navnet.

Årsaken til funn 1, bekreftet ved lesing 13.12 kl. 21:15 (dagsfila): tabellen
`boersliste` fylles bare av `fetch_prices.py --les-boerslista`
(`valg.les_boerslista`, `src/valg.py` 499) fra `boerslista.LISTEFIL` =
`data/proever/symbolliste-OL-2026-10-22.json` (`src/boerslista.py` 17), som
ikke spores (regel 10). Ingen startfil og ingen kveldshenting kaller den.
Søket (`ferdige_lister.foelgbare`, `valg.Valglager.sok`) og de ferdige
listene (`ferdige_lister._radene`, JOIN `boersliste`) leser bare tabellen.
`exchange-symbol-list/OL` koster 1 kall og ga 304 rader 22.10 (`malinger.md`
§40).

## Gruppens svar 13.12 kl. 21:32

Rådet anbefalte alle tre. Ordrett fra dagsfila (`docs/ai-prompts/2026-12-13.md`
534): «Funn 1: valg A, i 8.46. Hentingen henter børslista én gang når tabellen
boersliste er tom (1 kall), lagrer svaret i data/ og leser det inn. Den nyeste
fila finnes uten fast dato i navnet. Kallbudsjettet i FR-412 nevner kallet.
Ingenting fra lista legges i repoet. Teksten så lenge lista er tom er godkjent
ordrett: «Lista over aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved
neste henting og bruker 1 kall.» Funn 2: linja «Aksjer appen alt følger, står
ikke i lista.» er godkjent, og søket bygges som beskrevet. Bygg i natt som
foreslått. Ingen fletting før mandag, og 8.44 går foran.»

## Det som er slått opp

Linjenumrene gjelder `88ca1c67`.

- **Nettfunksjonene** står i `src/fetch_prices.py`: `hent_ett_symbol` (258) og
  `hent_kvote` (292). Begge vasker feilene, fordi nøkkelen står i adressen
  (story 2.0). `_uten_noekkel` (392) er andre lag.
- **Kvoten for et ekstra kall.** `hent_bare_indeksen` (2067) bruker bare kall
  som er igjen av dagens, aldri bonuskvoten (NFR-01), og kan kvoten ikke
  leses, blir det 0 kall. Det samme gjør `nytt_forsoek`. Målingen av omsetning
  (`omsetning.maal_omsetning`) venter i tillegg til hentingen har kursene.
- **`kjoer`** (1188) kaller `_henting` og regner til slutt signalet i ettertid
  i `finally`, også når hentingen stopper med en kode. Demobasen stoppes før
  (`nekt_demobase`).
- **Startfilene** kjører `uv run python src/fetch_prices.py` uten flagg
  (`start/start.ps1` 303, `start/start.sh` 206), og kveldsjobben det samme og
  så `--maal-omsetning` (`start/kveldshenting.ps1` 305 og 312).
- **`LISTEFIL`** brukes av `omsetning.py` (66, `maal_omsetning`),
  `fetch_prices.py` (2371 og 2384), `hjelpetekster.py` (1005–1009, datoen i
  hjelpen og kildene) og testene `test_de_smaa_tekstene_8_38.py` (599–616),
  `test_maal_alle_2_13b.py` (222) og `test_omsetning.py` (552).
- **Søket på siden.** Alle radene står i siden (`folg.html` 152). `treff` sier
  hvilke som vises uten skript (`app.py` 3485), og rekkefølgen er sorteringen
  (`ferdige_lister.sorter`). Skriptet sorterer med `FOLGLISTA.sammenlign` og
  filtrerer med `FOLGLISTA.passer` (`hjelp.js` 412–437 og 1257–1263).
  `ferdige_lister.filtrer` (528) er veien uten skript. `Valglager.sok`
  (`valg.py` 253) brukes ikke av sidene, bare av testene.
- **Tekstene.** «0 aksjer på Oslo Børs kan følges.» er linja `antall-folg`
  (`folg.html` 105), og «Ingen aksjer passer med søket og filteret.» er
  `app.INGEN_TREFF` (3393) i `ingen-treff` (158), som skriptet skriver på nytt
  (`hjelp.js` 1279).

## Akseptkriterier

- **AK1 Hentingen henter lista når tabellen er tom.** Etter hentingen
  (`kjoer`, som startfilene og kveldsjobben kjører, aldri webserveren, AD-10)
  sjekkes `boersliste` skrivebeskyttet. Har den rader, skjer ingenting og
  ingenting skrives ut. Er den tom, og finnes en lagret liste (AK3), leses den
  inn uten kall. Ellers hentes `exchange-symbol-list/OL` med ett kall og den
  vanlige nøkkelen.
- **AK2 Bare kall av dagens.** Kvoten leses med `/api/user` først, som i
  `hent_bare_indeksen`: bare kall som er igjen av dagens i GMT, aldri
  bonuskvoten (NFR-01). Med 0 igjen, eller en kvote som ikke kan leses, blir
  det 0 kall. En nøkkel EODHD avviser, gir 0 kall.
- **AK3 Svaret lagres urørt i `data/boerslista/`.** Fila heter
  `symbolliste-OL-<ÅÅÅÅ-MM-DD>.json` med datoen i Oslo, og innholdet er
  bytene i svaret. Den skrives med `x`, så en fil skrives aldri over (AD-6).
  Så leses den inn med `valg.les_boerslista`. Et svar uten en eneste «Common
  Stock» lagres ikke. Grunnen til mappa: `data/` spores ikke (regel 10), en
  egen mappe holder lista unna `data/raa/`, som leses som øyeblikksbilder, og
  den gamle fila i `data/proever/` blir der den er.
- **AK4 Feiler kallet, går resten som før.** Kallet, lagringen og innlesingen
  kan ikke stoppe hentingen eller endre utgangskoden. Signalet i ettertid
  regnes som før.
- **AK5 Den nyeste fila finnes uten fast dato.** `boerslista.listefil()` gir
  den nyeste `symbolliste-OL-ÅÅÅÅ-MM-DD.json` i `data/boerslista/` og
  `data/proever/`, etter datoen i navnet. Ved lik dato går `data/boerslista/`
  foran. `boerslista_dato()` gir datoen for den, eller `None` uten fil.
  `--les-boerslista`, `--maal-omsetning` og datoen i hjelpen bruker den.
- **AK6 Teksten når lista er tom.** Så lenge `boersliste` er tom, står «Lista
  over aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting
  og bruker 1 kall.» på «Følg en aksje» i stedet for «0 aksjer på Oslo Børs kan
  følges.», og i steg 3 i `_egne.html`. «Ingen aksjer passer med søket og
  filteret.» står ikke alene da: står den, står teksten over den. I hjelpen bak «?» står den samme teksten i stedet
  for datoen når ingen fil finnes.
- **AK7 Treff fra starten først.** Med et søk står aksjene der tickeren eller
  navnet begynner med det som er skrevet, først, og treff inne i navnet etter.
  Innen hver gruppe står de i sorteringen som er valgt. Det samme i
  `ferdige_lister.filtrer` og på siden uten skript, og i `hjelp.js` mens man
  skriver.
- **AK8 Linja om aksjene appen følger.** «Aksjer appen alt følger, står ikke i
  lista.» står på «Følg en aksje», rett under antallet og over søket, i lista
  (ikke på siden for én aksje).
- **AK9 Dokumentene stemmer.** FR-412 nevner kallet, med en datert linje i
  `prd-endringslogg.md`. `docs/hjelp.md` og `docs/installasjon.md` sier ikke
  lenger at lista bare leses inn med `--les-boerslista` fra en fast fil
  (regel 19).

## Begrensninger

Regel 6, 8, 10, 16, 21, 22 og 23. Ingen migrering (tabellen finnes fra
`0010_valg.sql`), ingen modell, og ingenting fra lista legges i repoet.
Testene har falske nettfunksjoner og testbaser i `tmp_path`.

## Testene

Hver i en egen commit før rettingen.

- `tests/test_boerslista_8_46.py`, `TestNyesteFil`: `listefil()` velger etter
  datoen i navnet, også i `data/proever/`, med `data/boerslista/` foran ved
  lik dato, hopper over navn uten gyldig dato, og gir `None` uten fil. Datoen
  i hjelpen følger fila, og uten fil står den godkjente teksten.
  `--les-boerslista` leser den nyeste fila. De eldre testene i
  `test_de_smaa_tekstene_8_38.py`, `test_maal_alle_2_13b.py` og
  `test_omsetning.py` bytter mappene i stedet for `LISTEFIL`, med de samme
  kravene.
- `TestHentingen`: lista hentes med ett kall når tabellen er tom, lagres urørt
  og leses inn; ingen kall når tabellen har rader; en lagret fil leses inn
  uten kall; 0 kall med 0 igjen av dagens, også med bonus; 0 kall når kvoten
  ikke kan leses; et kall som feiler, gir samme utgangskode og ingen fil; et
  svar uten aksjer lagres ikke; nøkkelen står ikke i utskriften; `main` gir
  den ekte nettfunksjonen og mappene under `data/` som `lagring_fil` peker på.
- `TestSidene`: teksten på «Følg en aksje» og i steg 3 med en tom
  `boersliste`, uten «0 aksjer …» og uten «Ingen aksjer passer …»; ikke med
  rader i tabellen; linja om aksjene appen følger.
- `TestSoeket`: `filtrer` og siden uten skript gir treff fra starten først,
  i sorteringen; `FOLGLISTA` i `hjelp.js` gir samme rekkefølge (med Node).

## Det som ble gjort

Bygget 13.12 kl. 22:05–22:22 (`date`), uten pytest. Kontrollert med
`uv run ruff check` og `uv run ruff format --check` (alle filer i `src/` og
`tests/`), `py_compile` for de endrede Python-filene, `node --check` for
`hjelp.js`, og at `folg.html`, `_egne.html` og `index.html` kan leses av
Jinja. Avtrykkene i `tests/test_docker.py` er regnet ut på nytt etter hver
retting som endret en fil de dekker, med skriptet fra 8.45.

- **A (AK5):** `boerslista.LISTEFIL` er byttet med `listefil()`,
  `mappene()` og `boerslista_dato()`. `IKKE_HENTET` er den godkjente teksten.
  `--les-boerslista` og `--maal-omsetning` stopper med 0 kall uten en lagret
  liste.
- **B (AK1–AK4):** `fetch_prices.hent_boerslista()` (den tredje
  nettfunksjonen) og `hent_boerslista_om_den_mangler()`, kalt i `finally` i
  `kjoer()` før signalet i ettertid, bare når `main` gir nettfunksjonen og
  mappene. `valg.boersaksjene()` og `valg.boerslista_er_tom()` er nye, og
  `les_boerslista` bruker den første.
- **C (AK6, AK8):** `folg.html` og `_egne.html` får teksten når
  `boerslista_er_tom()`, og linja om aksjene appen alt følger.
- **D (AK7):** `ferdige_lister.begynner_med()` og `soekeorden()`, brukt av
  `filtrer()` og lista på siden uten skript, og `FOLGLISTA.foran()` i
  `hjelp.js`, brukt i `oppdater()`.
- **AK9:** `prd.md` (FR-410, FR-412, FR-415) og to linjer i
  `prd-endringslogg.md`, `docs/hjelp.md`, `docs/installasjon.md` og README-en
  («Kom i gang»). `docs/brukertest.md` har «README-prøven 13.12».
  `epics.md` og `sprint-status.yaml` har 8.46.

## Commitene

| Commit | Hva |
|---|---|
| `72f0f8c8` | Denne spesifikasjonen, som utkast |
| `14b503dd` | Test A: den nyeste fila (AK5), og de eldre testene som byttet `LISTEFIL` |
| `700a2839` | Retting A |
| `ec0b8efe` | Test B: hentingen (AK1–AK4) |
| `7a725a35` | Retting B, med README-en og dokumentene |
| `8defa213` | Test C: tekstene på sidene (AK6, AK8) |
| `3a9c90ea` | Retting C |
| `b223aefe` | Test D: søket (AK7) |
| `7df2994d` | Retting D |
| `f5297e20` | PRD-en og endringsloggen |
| `864be20d` | `docs/brukertest.md`, «README-prøven 13.12» |
| `4097fc4a` | `epics.md` og `sprint-status.yaml` |

## Avvik

- **Ingen pytest.** Verken den røde eller den grønne kjøringen er tatt, og
  hele testsettet er ikke kjørt. Testene er bare kontrollert med ruff og
  `py_compile`, så de kan ha feil som bare en kjøring viser.
- **«Ingen aksjer passer med søket og filteret.»** er ikke fjernet når lista
  er tom: avsnittet `ingen-treff` står som før, fordi en eldre test
  (`test_s12` med den ekte versjonen og en tom `boersliste`) venter det. Den
  godkjente teksten står over det, så det står ikke alene (AK6).
- **Et kall til på kvelden, en gang.** Lista hentes bare med kall som er igjen
  av dagens. Men tar en første henting på dagtid kallet, har kveldshentingen
  ett kall mindre av dagens, og kan da bruke ett kall til fra bonuskvoten til
  kursene (NFR-01 gjelder bare kallet for lista).
- **Utskriftene i terminalen** fra hentingen, `--les-boerslista` og
  `--maal-omsetning` er nye, men står ikke på sidene, så de er ikke ført
  under «Til gruppen» som sidetekster. De står i `src/fetch_prices.py`
  (`hent_boerslista_om_den_mangler`, `les_boerslista`) og `src/omsetning.py`.
- **Hjelpen bak «?»** viser den godkjente teksten når ingen fil finnes,
  ikke en ny tekst.

## Det som ikke er gjort

- Den røde kjøringen, hele testsettet og gjennomgangen. Ingen PR, ingen
  fletting, ingen demo og ingen nye bilder.

## Den røde kjøringen

Ikke tatt. Pytest er ikke tillatt i natt (låsen for brukertest 3). Når pytest
er tillatt: hver testcommit kjøres mot commiten før rettingen, og utfallet
føres her.

## Til gruppen

Tekstene på sidene, ordrett. Ingen andre nye tekster på sidene.

- «Følg en aksje», når `boersliste` er tom. Før: «0 aksjer på Oslo Børs kan
  følges.» og «Ingen aksjer passer med søket og filteret.» Nå: «Lista over
  aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting og
  bruker 1 kall.» (godkjent 13.12 kl. 21:32).
- Steg 3 i «Din egen liste: kom i gang», når `boersliste` er tom: den samme
  teksten under «Start med dagens …».
- «Følg en aksje», under antallet: «Aksjer appen alt følger, står ikke i
  lista.» (godkjent 13.12 kl. 21:32).
- Hjelpen bak «?» på «Følg en aksje» i den ekte versjonen, uten en lagret
  liste: den godkjente teksten over i stedet for «Lista over Oslo Børs er fra
  ….».
- Ingen ny tekst for søket: rekkefølgen er endret, ikke tekstene.
- Spørsmål: en første henting på dagtid kan gi ett bonuskall til på kvelden
  (se «Avvik»). Er det greit, eller skal lista bare hentes av kveldshentingen?

*Svar 13.12 kl. 22:45 (gruppen, rådet anbefalte begge), ført av vinduet:* lista hentes alltid ved installasjonen og ved den første hentingen, også på dagtid, selv om kveldshentingen samme dag da kan bruke ett kall fra bonuskvoten (avvik 3 er besvart slik). Tekstene i `docs/hjelp.md`, hjelpen bak «?», README, `docs/installasjon.md` og `prd.md` (FR-410, FR-412 og FR-415) er godkjent som skrevet. Avviket med `test_s12` står: «Ingen aksjer passer med søket og filteret.» står under den godkjente teksten når lista er tom. Rekkefølgen etter kl. 23:50 er 8.44, så 8.45 og 8.46. 8.46 flettes mandag.
