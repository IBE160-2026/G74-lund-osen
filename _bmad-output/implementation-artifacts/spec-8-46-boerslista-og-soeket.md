---
title: 'Story 8.46: Lista over Oslo Børs hentes, og søket på «Følg en aksje» viser treff fra starten først'
type: 'feature'
created: '2026-12-13'
updated: 2026-12-14T15:12
status: 'done'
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
- **AK3 Svaret lagres urørt i `data/db/boerslista/`.** Fila heter
  `symbolliste-OL-<ÅÅÅÅ-MM-DD>.json` med datoen i Oslo, og innholdet er
  bytene i svaret. Den skrives med `x`, så en fil skrives aldri over (AD-6).
  Så leses den inn med `valg.les_boerslista`. Et svar uten en eneste «Common
  Stock» lagres ikke. Grunnen til mappa: `data/` spores ikke (regel 10), en
  egen mappe holder lista unna `data/raa/`, som leses som øyeblikksbilder, og
  den gamle fila i `data/proever/` blir der den er. *Endret 14.12 (T1, valg
  (b), gruppens svar kl. 10:50):* mappa er under `data/db/`, som er volumet
  `ose-db` i Docker, ikke `data/boerslista/` (se «Gruppens svar 14.12 kl.
  10:50»).
- **AK4 Feiler kallet, går resten som før.** Kallet, lagringen og innlesingen
  kan ikke stoppe hentingen eller endre utgangskoden. Signalet i ettertid
  regnes som før.
- **AK5 Den nyeste fila finnes uten fast dato.** `boerslista.listefil()` gir
  den nyeste `symbolliste-OL-ÅÅÅÅ-MM-DD.json` i `data/db/boerslista/` og
  `data/proever/`, etter datoen i navnet. Ved lik dato går
  `data/db/boerslista/` foran. `boerslista_dato()` gir datoen for den, eller `None` uten fil.
  `--les-boerslista`, `--maal-omsetning` og datoen i hjelpen bruker den.
- **AK6 Teksten når lista er tom.** Så lenge `boersliste` er tom, står «Lista
  over aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting
  og bruker 1 kall.» på «Følg en aksje» i stedet for «0 aksjer på Oslo Børs kan
  følges.», og i steg 3 i `_egne.html`. «Ingen aksjer passer med søket og
  filteret.» står ikke alene da: står den, står teksten over den. I hjelpen bak «?» står den samme teksten i stedet
  for datoen når ingen fil finnes. *Endret 14.12 (T5, gruppens svar kl.
  10:50):* bare når tabellen også er tom; har den rader uten en lagret fil,
  står bare «Nye aksjer kommer med når lista leses på nytt.».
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
  datoen i navnet, også i `data/proever/`, med `data/db/boerslista/` foran ved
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
  rader i tabellen; linja om aksjene appen følger. Fra T5: hjelpen bak «?»
  med rader i tabellen og ingen lagret liste.
- `TestDocker` (T1, valg (b)): hentingen i et oppsett som etterligner `hent`
  i `compose.yaml`, der bare `data/db/` og `data/raa/` kan skrives, lagrer
  lista og bruker 1 kall; mappa er i volumet `ose-db`.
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

Rettingene etter gjennomgangen 14.12 (se «Gjennomgangen 14.12»):

| Commit | Hva |
|---|---|
| `aa4253e5` | Test T1: en mappe som ikke kan skrives, og to hentinger samtidig |
| `03f4995e` | Retting T1: mappa og fila før `/api/user` og kallet |
| `da0feef4` | T2: `sidene.fyll()` lagrer også lista under `data/boerslista/` i `tmp_path` |
| `e4aa68d5` | T3: Alba Hav ASA i testene av søket uten skript og i `hjelp.js` |
| `4b2c7d06` | Test T4: Ctrl+C |
| `1928c4b7` | Retting T4 |
| `e4dc5075` | Test T6: målingen uten fil når tabellen har rader |
| `0fe229ae` | Retting T6 |
| `5ee4e0aa` | Test T8: én melding når dagens fil er uten aksjer |
| `6fb4775a` | Retting T8 |
| `3f992951` | Test T7: en nyere fil uten aksjer |
| `10d2e0c9` | Retting T7, med `test_boerslista` i `test_de_smaa_tekstene_8_38.py` |
| `8c1119e8` | Test T9: antallet i linja om hentingen |
| `d074e75c` | Retting T9 |
| `f1555257` | Test T10: datoen bare i den ekte versjonen |
| `56a0c422` | Retting T10, med avtrykkene i `tests/test_docker.py` |
| `63c47fd4` | Test T11: ingen «(story 8.46)» i utskriften |
| `84d03e0a` | Retting T11 |
| `30797fec` | Test T12: en base en versjon bak |
| `9938d22b` | Retting T12 |
| `16b76a11` | `AVTRYKK_I_PILENE["Den ekte versjonen"]` etter `7a725a35` |
| `8e970526` | `AVTRYKK_I_KOM_I_GANG["Slik virker dobbeltklikket"]` etter `7a725a35` |
| `d55c7948` | T13: `docs/installasjon.md`, og avtrykket av pila |
| `fdd24bff` | T14 (TH3): ALBA i testen av `filtrer` |
| `0f2a962c` | T14 (TH4): den nyeste etter navnet lages først |
| `f532ac95` | T14 (TH5): GMT, 401 og 403, `UlesbarKvote`, en base uten tabellen |
| `7e12e8fe` | T14 (TH6): grunnen i testene uten en lagret liste |
| `8650090c` | T14 (TH7): `test_boerslista_bare_i_den_ekte` med en lagret liste |

Etter gruppens svar 14.12 kl. 10:50 (se «Gruppens svar 14.12 kl. 10:50»):

| Commit | Hva |
|---|---|
| `081f3a12` | Main med 8.51 og 8.48 flettet inn, med konfliktene og avtrykkene |
| `bf7f6a3f` | `docs/skjermene.md` (181 storyer) og `docs/vurderingsmatrise.md` (139 uten bilde) |
| `add9d24f` | Test T1 (b): `TestDocker`, og stien `data/db/boerslista/` i testene |
| `506b50c6` | Retting T1 (b) |
| `2f2fe58e` | Test T5: hjelpen følger tabellen |
| `0139f16b` | Retting T5, med avtrykkene |
| `37227e3d` | Test T5: hjelpen leses fra vinduet og ut siden (feil i testen, se under) |
| `821b7874` | Denne spesifikasjonen: svaret og de røde kjøringene |
| `f74633bf` | Test T3: `data-kode` står med små bokstaver (feil i testen, funnet i den grønne kjøringen) |
| `c5fcb811` | `src/boerslista.py` i `FILENE_BAK_AKSJESIDEN`, og avtrykkene |
| `e74b7983` | Denne spesifikasjonen: den grønne kjøringen |
| `1aa2fe3e` | Main flettet inn igjen (konflikt i `last_updated` i sprint-status) |
| `89c606e7` | Main med #222 flettet inn, og avtrykkene regnet ut på nytt |
| `e939561b` | `test_soeket_uten_skript` (8.22) venter treffene fra starten først også i radene som er skjult (AK7), funnet i CI på PR #223 |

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
- *Etter svaret 14.12 kl. 10:50:* de røde kjøringene og gjennomgangen er
  tatt, og hele testsettet kjøres i CI på PR-en. Bildene av «Følg en aksje»
  (T16) tas senere.

## Videre arbeid

- **En nedre grense for lista (T9).** Et svar fra EODHD med minst én «Common
  Stock» lagres og leses inn, uansett hvor mange aksjer det har. Antallet
  står i linja om hentingen. En grense, for eksempel ut fra de 297 aksjene i
  §40 i `malinger.md`, er ikke bygget, etter gruppens svar 14.12 kl. 10:50.

## Den røde kjøringen

Ikke tatt. Pytest er ikke tillatt i natt (låsen for brukertest 3). Når pytest
er tillatt: hver testcommit kjøres mot commiten før rettingen, og utfallet
føres her.

Etter gjennomgangen 14.12, også uten pytest (låsen for 8.51). Testcommitene
som skal feile på koden de ble skrevet mot, og bare der: `aa4253e5` (T1),
`4b2c7d06` (T4), `e4dc5075` (T6), `5ee4e0aa` (T8), `3f992951` (T7),
`8c1119e8` (T9), `f1555257` (T10), `63c47fd4` (T11) og `30797fec` (T12),
hver kjørt på seg selv, der koden ennå ikke er rettet. T2 og T3 retter
testene for koden som alt er bygget. `test_folg_naar_lista_har_aksjer`
(`da0feef4`) er en vakt: grønn med koden på `da0feef4`, og også med `src/`
fra `7a725a35`, før retting C, der teksten ikke fantes; de røde for C er de
andre i `TestSidene` (tabellen i `TH.md`). `test_siden_uten_skript` og
`test_skriptet_gir_samme_rekkefoelge` (`e4aa68d5`) skal være grønne med koden
på `e4aa68d5` og røde med `src/` fra `3a9c90ea`, før retting D. T14 og de to
avtrykkene (`16b76a11`, `8e970526`) trenger bare den grønne kjøringen. Kjøringene tas i worktreen, aldri i
hovedmappa, der `data/proever/symbolliste-OL-2026-10-22.json` finnes.

*Tatt 14.12:* de tretten røde kjøringene for testcommitene over er tatt av
vinduet 07:06–08:00, og alle feilet (tabellen i `docs/ai-prompts/2026-12-14.md`,
«Kl. 08:00: de røde kjøringene for 8.48, 8.47 og 8.46»).

Etter svaret kl. 10:50, hver kjørt i en midlertidig worktree med koden fra
forelderen, med låsen for pytest:

- `add9d24f` (T1 b), kl. 12:49–12:52: `tests/test_boerslista_8_46.py`,
  `test_de_smaa_tekstene_8_38.py`, `test_maal_alle_2_13b.py` og
  `test_omsetning.py` ga 13 feilet og 233 bestått. `TestDocker` feilet fordi
  hentingen brukte 0 kall (`assert [] == [NOEKKEL]`); de andre fordi lista lå
  i `data/db/boerslista/`, der koden ennå ikke leste.
- `2f2fe58e` (T5): `test_hjelpen_uten_fil_med_rader_i_tabellen` feilet med
  `TypeError` (ingen `boerslista_tom`), og tilfellet med rader i tabellen
  feilet fordi siden hadde den godkjente teksten for en tom liste. Tilfellet
  med tom tabell feilet av testen selv: delingen ga bare et mellomrom. Rettet
  i `37227e3d`; det tilfellet er en vakt og skal være grønt før og etter.

Den grønne kjøringen lokalt, 14.12 kl. 13:04–13:08, med låsen: storyens
tester, de berørte testfilene (`test_de_smaa_tekstene_8_38.py`,
`test_docker.py`, `test_maal_alle_2_13b.py`, `test_omsetning.py`),
`test_skjermene_9_26.py`, `test_dokumenttestene.py`, hurtigtesten
(`test_morgensjekken_9_22.py`, `test_morgensjekken_9_23.py`),
`test_ruff.py` og `test_readme.py` ga 2 feilet og 468 bestått.
`test_skriptet_gir_samme_rekkefoelge` ventet tickerne med store bokstaver,
men `data-kode` står med små i `folg.html` (rettet i `f74633bf`; testen var
ikke kjørt før). `test_avtrykket_dekker_modulene_appen_og_demoen_importerer`
manglet `src/boerslista.py`, som `app.py` importerer (rettet i
`c5fcb811`). Hele testsettet kjøres i CI på PR-en.

## Gjennomgangen 14.12

Gjennomgangen (BL, ECH, TH og AKF etter hverandre, `TRIAGE.md`) ga T1 og T2
på høy, T3 på middels og T4–T16 på lav. Rettet 14.12 kl. 05:34–05:46 (`git
log`) i worktreen, uten pytest, uten kall, uten basen og `data/`, med
`uv run ruff check --fix` og `uv run ruff format` før hver commit i `src/`
og `tests/`.

- **T1 (høy), kodedelen:** `hent_boerslista_om_den_mangler` lager mappa og
  åpner fila med `x` før `/api/user` og kallet. En mappe som ikke kan
  skrives, gir 0 kall og én linje, og to hentinger samtidig gir ett kall: den
  andre får `FileExistsError` før kallet. Blir ingenting lagret, slettes fila,
  og mappa hvis hentingen laget den. Kvoten og kallet er skilt ut i
  `_hent_lista_med_kvoten`, med de samme tekstene. Docker-delen står åpen
  under «Til gruppen».
- **T2 (høy):** `sidene.fyll()` lagrer også lista den fyller tabellen fra,
  under `lagring_fil.DATA_KATALOG` (`tmp_path/data`), så
  `test_folg_naar_lista_har_aksjer` tester det den skal, like strengt.
- **T3 (middels):** Alba Hav ASA (ALBA) i `sidene.fyll()`: før B i A–Å og
  med «b» inne i navnet, så A–Å, «omsatt» og «bransje» alene gir ALBA
  først, og treffene fra starten først gir BAKKA og BWLPG først.
- **T4:** `kjoer` henter ikke lista etter `KeyboardInterrupt`.
- **T6:** `--maal-omsetning` uten en lagret liste bruker kodene i tabellen
  `boersliste` (skrivebeskyttet, uten migrering) og venter bare når den
  også er tom.
- **T7:** `listefil()` hopper over filer uten en eneste «Common Stock» eller
  som ikke kan leses, og gir den nyeste gyldige.
- **T8:** linja om at lista hentes på nytt, skrives bare når dagens fil ikke
  finnes.
- **T9:** antallet aksjer står i linja om hentingen. En nedre grense er ikke
  bygget (spørsmål under «Til gruppen»).
- **T10:** `app._hjelp` regner datoen for lista bare i den ekte versjonen
  (`hjelpetekster(..., med_boerslista=False)` i demoen). Avtrykkene i
  `tests/test_docker.py` er regnet ut på nytt, fordi `hjelpetekster.py` og
  `app.py` er med i alle: `AVTRYKK_BAK_BILDET`, `AVTRYKK_BAK_AKSJESIDEN` og
  alle i `AVTRYKK_BAK_DE_NYE_BILDENE`, uten nye bilder. Ingen annen retting
  endret en fil bak bildene.
- **T11:** «(story 8.46)» er tatt ut av utskriften.
- **T12:** lista venter til basen står på siste versjon, som signalet i
  ettertid (`bare_migrert`), og skriver da ingenting.
- **T13:** `docs/installasjon.md`: «… og 1 er igjen, unntatt første gang, da
  lista tar det.»
- **T14:** TH3–TH7 som i `TH.md`. Mappa som ikke kan skrives, `x` og Ctrl+C
  er prøvd i testene for T1 og T4.
- **Ikke gjort:** T16 (bildene av «Følg en aksje» tas senere), T5 og T15 (til
  gruppen).
- **Funnet under rettingen, ikke i gjennomgangen:** `7a725a35` endret to piler
  i `docs/installasjon.md` uten å sette avtrykkene på nytt, så
  `test_innholdet_i_pilene_er_det_samme_som_foer` og
  `test_det_som_er_flyttet_bak_pilene_er_det_samme_som_foer` ville feilet i
  den grønne kjøringen. Satt på nytt i `16b76a11` og `8e970526`, med teksten
  som er godkjent 22:45.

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

### Til gruppen etter gjennomgangen 14.12

Ført 14.12 kl. 05:48 (`date`). Ingenting her er besvart ennå. *Besvart 14.12 kl. 10:50, se «Gruppens svar 14.12 kl. 10:50» under.*

1. **T1, Docker (høy, åpent til gruppen har svart, regel 25).** Følger av
   svaret 22:45 («lista hentes alltid ved installasjonen»). I Docker har
   `hent` skrivebeskyttet rotfilsystem og bare volumene `ose-db` og `ose-raa`
   (`compose.yaml`), så `data/boerslista/` kan ikke lages. Etter rettingen
   bruker hentingen der 0 kall og skriver «Lista over Oslo Børs kan ikke
   lagres i boerslista/ (OSError), så den hentes ikke. 0 kall brukt.», men
   lista kommer aldri, og «Følg en aksje» sier «Den hentes ved neste henting
   og bruker 1 kall.», som ikke stemmer der. `compose.yaml` er ikke endret.
   Valgene:
   - (a) et eget volum for `/app/data/boerslista` i `hent` i `compose.yaml`;
   - (b) lista under `data/db/`, som alt er et volum (`boerslista.mappene`,
     dokumentene og testene endres);
   - (c) en egen tekst i Docker på siden og i hjelpen, og lista hentes ikke der.
2. **T5 (lav).** Hjelpen bak «?» følger fila (`boerslista.listefil`), og
   sidene følger tabellen `boersliste`. Med rader i tabellen og ingen fil sier
   hjelpen «… er ikke hentet ennå. …», mens lista viser aksjene. Skal hjelpen
   vise den teksten bare når tabellen også er tom? Da trengs en tekst for en
   liste i basen uten en lagret fil, uten dato.
3. **T15 (lav) og avvik 4.** Utskriftene i terminalen, ordrett (‹…› er det
   som settes inn). Fra 8.46, med to endret av rettingene:
   - «Lista over aksjene på Oslo Børs er ikke lagret ennå. Hentingen henter den med 1 kall når den mangler. 0 kall brukt.» (`--les-boerslista`; «(story 8.46)» er tatt ut, T11)
   - «Lista over Oslo Børs i ‹fil› kunne ikke leses inn i basen (‹feiltype›). Neste henting leser den inn uten kall.»
   - «Lista over Oslo Børs har ‹antall› aksjer i basen nå.»
   - «Lista over Oslo Børs leses inn fra ‹fil›. 0 kall brukt.»
   - «Lista over Oslo Børs i ‹fil› har ingen aksjer eller kan ikke leses, så den hentes på nytt.»
   - «‹fil› finnes alt i ‹mappe›/ og skrives ikke over (AD-6). Lista over Oslo Børs hentes ikke. 0 kall brukt.»
   - «Lista over Oslo Børs hentes ikke uten nøkkel. Legg EODHD_API_KEY i .env. 0 kall brukt.»
   - «Lista over Oslo Børs kunne ikke lagres i ‹mappe›/ (‹feiltype›). 1 kall brukt, og ingenting er lagret.»
   - «Lista over Oslo Børs er hentet med 1 kall og lagret i ‹mappe›/‹fil›, med ‹antall› aksjer.» (T9; var «… lagret i ‹mappe›/‹fil›.»)
   - «EODHD avviste nøkkelen ved /api/user (‹HTTP-feil›). Lista over Oslo Børs hentes ikke. 0 kall brukt.»
   - «Kvoten kunne ikke leses fra /api/user (‹HTTP-feil›). Lista over Oslo Børs hentes bare med kall som er igjen av dagens, aldri bonuskvoten, så det blir ingen kall. 0 kall brukt.»
   - «Kvoten kunne ikke leses fra /api/user (‹feiltype›). Lista over Oslo Børs hentes bare med kall som er igjen av dagens, aldri bonuskvoten, så det blir ingen kall. 0 kall brukt.»
   - «Kvoten: 0 kall igjen av dagens. Lista over Oslo Børs hentes aldri med bonuskvoten (NFR-01). 0 kall brukt.»
   - «Kvoten: ‹antall› kall igjen av dagens. Bonuskvoten brukes ikke. Henter lista over Oslo Børs med ett kall.»
   - «Lista over Oslo Børs kunne ikke hentes (‹feilen, uten nøkkelen›). 1 kall brukt, og ingenting er lagret. Neste henting prøver igjen.»
   - «Svaret fra EODHD har ingen aksjer med typen «Common Stock», så lista over Oslo Børs er ikke lagret. 1 kall brukt. Neste henting prøver igjen.»
   - «Lista over Oslo Børs: feil (‹feiltype›). Hentingen går som før.»
   - «Lista over aksjene på Oslo Børs er ikke lagret ennå. Hentingen henter den med 1 kall når den mangler, så målingen venter. 0 kall brukt.» (`--maal-omsetning`; etter T6 bare når tabellen også er tom)

   Ny fra T1: «Lista over Oslo Børs kan ikke lagres i ‹mappe›/ (‹feiltype›), så den hentes ikke. 0 kall brukt.»

   Hjelpeteksten til `--les-boerslista` (`--help`): «les den nyeste lista over aksjene på Oslo Børs (data/boerslista/ eller data/proever/) inn i basen, uten API-kall, så aksjer kan velges på siden (story 2.12 og 8.46)»

   Avvik 4 sier at utskriftene ikke er sidetekster og derfor ikke ble ført
   her. Svaret 22:45 tok avvik 3 og `test_s12`, ikke avvik 4. Er
   utskriftene godkjent som de står?
4. **T13 (lav), ny tekst i `docs/installasjon.md`:** «Følger appen 18 aksjer,
   bruker en henting 19, og 1 er igjen, unntatt første gang, da lista tar
   det.» (var «… og 1 er igjen.»).
5. **T9 (lav), valgfritt.** Antallet står nå i linja om hentingen. Skal et
   svar med færre enn et visst antall aksjer heller ikke lagres? §40 ga 297
   «Common Stock» av 304 rader 22.10 (`malinger.md`). Ingen grense er bygget,
   fordi tallet er gruppens valg.
6. **T16 (lav), åpent:** bildene av «Følg en aksje» i demoen
   (`docs/appen/folg-en-aksje-demo.png` og
   `docs/appen/mobil/folg-en-aksje-390-demo.png`) viser ikke linja «Aksjer
   appen alt følger, står ikke i lista.». De tas senere.

## Gruppens svar 14.12 kl. 10:50

Rådet anbefalte alle. Ordrett fra dagsfila (`docs/ai-prompts/2026-12-14.md`),
steg 2 punkt 2: «8.46: T1 valg (b), lista lagres under data/db/; ellers
forslagene dine.» Og steg 3: «Alle andre åpne spørsmål i 8.44, 8.45, 8.46,
8.47 og 8.48 avgjøres etter forslagene dine.» Ført 14.12 i worktreen, uten
kall, uten basen og uten `data/`.

1. **T1 (høy), valg (b).** Lista lagres i `data/db/boerslista/`
   (`boerslista.mappene`), ved siden av basen. `data/db/` er volumet
   `ose-db`, som både `hent` og `app` har i `compose.yaml`, så hentingen i
   Docker kan lagre lista, og webserveren i Docker finner den for datoen i
   hjelpen. Teksten «Den hentes ved neste henting og bruker 1 kall.» er da
   sann også i Docker.
   - **`compose.yaml` er ikke endret:** volumet finnes fra før i begge
     tjenestene, og `Dockerfile` lager `data/db` med eieren `ose` (linje
     42–43), så hentingen kan lage mappa i volumet.
   - **Stien er flyttet** i `src/boerslista.py`, hjelpeteksten til
     `--les-boerslista` og docstringen i `src/fetch_prices.py`,
     `docs/hjelp.md`, `docs/installasjon.md`, `epics.md` og testene. Utskriftene
     sier mappa med navnet (`{mappe.name}/`), så de sier fortsatt
     «boerslista/» og er uendret. Linja «Lista over Oslo Børs kan ikke lagres
     i ‹mappe›/ (‹feiltype›), så den hentes ikke. 0 kall brukt.» står for en
     mappe som ikke kan skrives av en annen grunn.
   - **Gamle filer i `data/boerslista/` leses ikke.** Mappa kom med denne
     grenen og har aldri vært på main, og grenen har aldri hentet mot `data/`
     (regel 22; testene bruker `tmp_path`). Sjekket 14.12 kl. 12:40 med
     `test -d`, uten å lese eller skrive noe: ingen `data/boerslista/` i
     hovedmappa eller i worktreene `G74-lund-osen-8-35`, `G74-lund-osen-8-36`
     og `G74-lund-osen-jobb`, og worktreen for 8.46 har ingen `data/`. Fila
     fra §40 i `data/proever/` leses fortsatt.
   - **Testen som feilet først:** `TestDocker` i
     `tests/test_boerslista_8_46.py` etterligner `hent`: `mkdir` og `open`
     for skriving utenfor `data/db/` og `data/raa/` gir `OSError` (EROFS).
     Lista lagres der og bruker 1 kall. De andre testene som lagrer en liste
     der `mappene()` finner den, bruker `data/db/boerslista/`.
2. **T5 (lav), etter forslaget.** Hjelpen bak «?» viser «Lista over aksjene
   på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting og bruker 1
   kall.» bare når tabellen `boersliste` også er tom, som sidene
   (`app._hjelp` gir `hjelpetekster(..., boerslista_tom=...)` fra
   `valg.boerslista_er_tom`). Med rader i tabellen og ingen lagret liste står
   bare den andre setningen fra 8.38, uten dato, ordrett: «Nye aksjer kommer
   med når lista leses på nytt.» (`boerslista.NYE_AKSJER`). Det er ingen ny
   setning, men den står alene. Ny tekst i `docs/hjelp.md`, ordrett: «… når
   ingen er lagret og lista på siden også er tom. Står aksjene på siden uten
   en lagret liste, sier hjelpen bare «Nye aksjer kommer med når lista leses
   på nytt.» Lista leses ikke på nytt av seg selv, …» (var «… når ingen er
   lagret; den leses ikke på nytt av seg selv, …»).
3. **T9 (lav): ingen nedre grense nå.** Avgjort. Står under «Videre arbeid».
4. **T15 (lav) og avvik 4.** De 18 utskriftene og hjelpeteksten til
   `--les-boerslista` er godkjent slik de står ordrett under «Til gruppen
   etter gjennomgangen 14.12». Hjelpeteksten har fått den nye stien etter
   T1, ellers ordrett: «les den nyeste lista over aksjene på Oslo Børs
   (data/db/boerslista/ eller data/proever/) inn i basen, uten API-kall, så
   aksjer kan velges på siden (story 2.12 og 8.46)».
5. **T13 (lav).** Setningen i `docs/installasjon.md` er godkjent: «Følger
   appen 18 aksjer, bruker en henting 19, og 1 er igjen, unntatt første gang,
   da lista tar det.»
6. **T16 (lav).** Bildene av «Følg en aksje» tas senere.

Ingen funn på middels eller høyt står åpent etter svaret: T1 er bygget med
valg (b), T2 og T3 ble rettet 14.12 kl. 05:34–05:46.

*Ferdig 2026-12-14:* flettet i `e051fc10` (#223) etter gruppens svar kl. 10:50 og 15:30, låst til head-en `534280ad`, med CI grønn i alle fire jobbene (run 49295874286). Main med #224 (U140) ble slått inn i `534280ad`, og avtrykkene i `tests/test_docker.py` er regnet ut på nytt der. Ingen ny migrering. Radene i `docs/kvalitetssikring.md` er ført.
