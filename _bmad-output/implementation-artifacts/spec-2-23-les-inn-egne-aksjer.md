---
title: 'Story 2.23: --les-inn tar også egne aksjer'
type: 'code'
created: '2026-11-30'
status: 'done'
route: 'dispatch'
baseline_commit: '9dc5930c'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/kodegjennomgang-v1.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-22-egen-kode-for-tatt-inn.md'
---

Skrevet 30.11 etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`,
steg 5, og gruppens svar 24.11 kl. 21:47 (spørsmål 1 i
`kodegjennomgang-v1.md`) og 26.11 kl. 22:22 (storyene flettes før
brukertest 2). Rådet anbefalte det. Worktreen er `G74-lund-osen-2-23`, på
grenen `2-23-les-inn-egne-aksjer`, fra main (`9dc5930c`).

## Storyen

Som **bruker med en egen aksje** vil jeg at rådet «Les den inn uten kall»
virker for aksjen min, så en råfil som alt er hentet, kan leses inn uten et
nytt kall.

**Oppfyller:** G5 i kodegjennomgangen av v1 (B-BH1 og B-VG2, middels; svaret
24.11 kl. 21:47), FR-412 · **Begrenses av:** NFR-01, AD-6, AD-7, regel 3, 6,
16, 19, 20, 22 og 23; ingen migrering

**Avhenger av:** 2.11, 2.12. **Én økt:** ja.

## Det som er slått opp

- `main` i `src/fetch_prices.py` gir `--les-inn FIL` til
  `les_inn(fil, base_sti, skriv)`. `les_inn` leser fila med `SnapshotKilde` og
  `SnapshotLeser`, og kaller
  `skriv_til_basen(base_sti, serier, hentet, fil, skriv)` uten parameteren
  `lista`.
- `skriv_til_basen` har `lista: tuple[Aksje, ...] = AKSJEUNIVERS` og lager
  `SqliteKurslager(tilkobling, lista)`. `erstatt_serie` i
  `src/lagring_sqlite.py` kaller `kontroller_skriving(symbol, rader, hentet,
  self._univers)` i `src/kursdata.py`, som reiser `ValueError` når symbolet
  ikke står i lista den får. `skriv_til_basen` skriver da «avvist og ikke
  skrevet», symbolet er ikke med i det som returneres, og `les_inn` ender
  med kode 1. Det er dette som avviser en egen aksje i dag: innlesingen
  bruker de 15 i `AKSJEUNIVERS`, ikke lista i basen.
- Hentingen gjør det annerledes: `kjoer` leser lista med
  `lista_fra_basen(base_sti, dato)` og gir den til `skriv_til_basen`
  (`skriv_til_basen(base_sti, serier, hentet_tid, fil, skriv, lista)`), og
  `nytt_forsoek` får lista fra `kjoer` og gir den videre på samme måte.
  *Rettet 2026-11-30:* her sto at `nytt_forsoek` «gjør det samme»; den
  leser ikke lista selv. `dato` i `kjoer` er
  `innevaerende_boersdag(norsk_dato(oeyeblikk))`, og `hentet` i fila er det
  samme øyeblikket i UTC. Unntaket er første henting (story 2.3c), der `dato`
  er forrige børsdag.
- `lista_fra_basen` åpner basen uten migrering og skrivebeskyttet
  (`_aapne_for_sjekken`) og leser med `les_lista` i `src/lagring_sqlite.py`:
  en aksje er i lista på en dato når `inn` er NULL eller ikke etter datoen,
  og `ut` er NULL eller etter datoen. Finnes basen ikke, eller kan den ikke
  leses, gir funksjonen `AKSJEUNIVERS`. En base uten kolonnene `inn` og `ut`
  gir alle aksjene i `aksje`.
- `valg.ta_i_bruk` setter `inn` til børsdagen for en aksje som følges, og
  `ut` til børsdagen eller dagen etter for en som fjernes. `kjoer` tar bare
  ønskene i bruk på selve børsdagen (`dag == dato`).
- Triggerne i `src/migrasjoner/0003_aksje.sql` krever at symbolet står i
  `aksje`. En egen aksje står der etter `ta_i_bruk`, så basen selv avviser
  den ikke.
- Rådet skrives av `_basen_feilet` i `src/fetch_prices.py`: «Fila … står.
  Les den inn uten kall med:» og kommandoen med `--les-inn`. Det skrives når
  basen ikke kan åpnes eller skrives i `skriv_til_basen`.
- Fila har også feltene `from` og `to` (`lag_oyeblikksbilde`), men
  `SnapshotKilde` leser bare `hentet` og `serier`.
- `tests/test_fetch_prices.py` (`TestInnlesing`) leser bare inn filer med de
  15. Ingen test leser inn en egen aksje.
- `docs/hjelp.md` nevner `--les-inn` ett sted, om signalet i ettertid.
  README-en og `docs/installasjon.md` nevner ikke `--les-inn`. Ingen av dem
  sier hvilke aksjer innlesingen tar.
- `src/fetch_prices.py` står ikke i fillistene bak bildene i
  `tests/test_docker.py`. Navnet står der bare i testene av Docker-oppsettet
  og kommandoene.

## Det som gjøres

1. **Rettingen.** `les_inn` leser lista med `lista_fra_basen` for børsdagen
   fila gjelder, og gir den til `skriv_til_basen`. Børsdagen regnes av
   `hentet` i fila, som i `kjoer`: `innevaerende_boersdag(norsk_dato(hentet))`.
   En egen aksje som sto i lista den dagen, leses inn. En aksje som ikke sto
   i lista den dagen, avvises som før, med kode 1.
2. **Som før:** finnes basen ikke, eller kan den ikke leses, er lista
   `AKSJEUNIVERS` (`lista_fra_basen`). Det samme gjelder når `hentet` ligger
   før børskalenderen begynner, så børsdagen ikke kan slås opp. Innlesingen
   leser ingen nøkkel, gjør ingen kall og skriver ingen vurdering (AD-7).
   Utskriften endres ikke.
   *Rettet 2026-11-30:* én tekst er annerledes, se «Resultatet».
3. **Testene** i `tests/test_les_inn_2_23.py` lager tilstandene med hentingen
   og `ta_i_bruk` selv, med faste øyeblikk, og viser at testene for en egen
   aksje feiler før rettingen.

## Resultatet

- **Feilen:** `les_inn` i `src/fetch_prices.py` kalte `skriv_til_basen` uten
  `lista`, så standardverdien `AKSJEUNIVERS` gjaldt, og
  `kontroller_skriving` avviste hver aksje utenfor de 15.
- **Rettingen:** `_lista_for_fila(base_sti, hentet)` i `src/fetch_prices.py`
  regner børsdagen av `hentet` i fila og leser lista med `lista_fra_basen`.
  `les_inn` gir den til `skriv_til_basen`. Ligger `hentet` før
  børskalenderen begynner, er lista `AKSJEUNIVERS`. Modulteksten og
  docstringen i `les_inn` sier det. Ingen annen kode er endret, og ingen
  migrering er lagt til.
- **Utskriften:** linjene er de samme. Én tekst er annerledes: når lista i
  basen ikke er nøyaktig de 15, sier avvisningen fra `kontroller_skriving`
  «lista som skrives» der den før sa «AKSJEUNIVERS». I en base uten egne
  aksjer står «AKSJEUNIVERS» som før (testet).
- **Endret oppførsel utover egne aksjer:** en av de 15 som er tatt ut av
  lista, avvises nå i en fil som er hentet etter at den ble tatt ut. Før ble
  den skrevet. Hentingen henter ikke en slik aksje, så en fil fra hentingen
  har den ikke. Se spørsmål 1.
- **Testene:** `tests/test_les_inn_2_23.py` har 15 tester. Mot koden før
  rettingen (`733b077d`) feilet 7 av 15: de fire i `TestEgenAksje`, og
  `test_en_aksje_som_er_tatt_ut_senere_leses_inn_fra_fila_fra_foer`,
  `test_en_fil_hentet_i_helgen_bruker_lista_for_fredagen` og
  `test_en_av_de_15_som_er_tatt_ut_avvises_i_en_fil_fra_etterpaa` i
  `TestDagen`. De 8 som besto, er vakter: en aksje utenfor lista avvises, en
  fil fra en dag aksjen ikke sto i lista, avvises, og de 15 leses inn som
  før. Etter rettingen: 15 bestått.
- **Kjørt etter rettingen** (30.11, ferdig kl. 17:10): den nye fila,
  `tests/test_fetch_prices.py`, `tests/test_meldingene_9_15.py`,
  `tests/test_ettertid_2_17.py` og `tests/test_ruff.py` i én kjøring, med
  386 bestått og 16 hoppet over, og `test_les_inn_nekter_en_demobase` i
  `tests/test_demo.py`, bestått. `ruff check` og `ruff format` ga ingen
  endringer. Hele settet og `--dokumentene` er ikke kjørt lokalt.
- **Dokumentene:** `docs/hjelp.md`, `docs/installasjon.md` og README-en sier
  ingenting om hvilke aksjer innlesingen tar, og er ikke endret.
- **Bildene:** `src/fetch_prices.py` står ikke i fillistene bak bildene i
  `tests/test_docker.py`, så bildene og avtrykkene er ikke tatt på nytt.

## Gjennomgangen 30.11

Én leser, bare med lesing, i fire roller: Blind Hunter, Edge Case Hunter,
Acceptance Auditor og Verification Gap. Den kjørte ikke pytest. 9 funn, alle
lave: ingen på høy eller middels grad. 3 er rettet i teksten her, og 6 står
med grunn.

| Id | Grad | Funnet | Gjort |
|---|---|---|---|
| AA1, AA2, AA3 | lav | Tre setninger i spørsmål 1, 2 og 4 var unøyaktige eller manglet en følge | Rettet, med daterte linjer i spørsmålene |
| BH1 | lav | En `hentet` helt i enden av datoområdet (år 9999) gir en traceback | Står: bare en håndlaget fil |
| BH2 | lav | Kan lista ikke leses, brukes de 15 uten at utskriften sier det | Står: tas med spørsmål 5 |
| ECH1 | lav | En egen aksje uten kurser som tas ut og inn igjen, avvises i en fil fra den første perioden | Står: `aksje` har bare én periode. Nevnt i spørsmål 1 |
| VG1 | lav | Ingen test har en fil hentet rett etter midnatt norsk tid, der UTC-datoen er en annen | Står |
| VG2 | lav | Testen for en fil fra før børskalenderen har ingen base | Står |
| VG3 | lav | Ingen test leser inn en forsøksfil med en egen aksje, og teksten «lista som skrives» er ikke låst | Står |

Uten funn: dagen lista leses for, er den hentingen brukte, basen åpnes bare
for lesing og uten migrering før kontrollene (regel 22), `kjoer` og
`nytt_forsoek` er urørt, 0 kall er låst i hver test, og de sju mutantene
leseren prøvde ved lesing, felles alle.

## Spørsmål til gruppen

1. **En av de 15 som er tatt ut.** Innlesingen avviser den nå i en fil fra
   etter at den ble tatt ut, med kode 1, slik den avviser en egen aksje som
   er tatt ut. *Forslag:* la det stå. Det følger lista i basen, som
   hentingen, og det som alt er lagret, røres ikke. *Lagt til 30.11
   (gjennomgangen, AA1 og ECH1):* en fil fra tidligere samme kveld kan ha
   aksjen, hvis basen feilet i hentingen og aksjen ble fjernet på siden før
   kommandoen ble kjørt igjen. Og en egen aksje uten kurser som tas ut og inn
   igjen, får ny `inn` (2.21), så en fil fra den første perioden avviser den.
2. **Dagen regnes av `hentet`, ikke av `to` i fila.** For en fil fra første
   henting på dagtid (2.3c) gir `hentet` dagen fila ble hentet, ikke forrige
   børsdag, som hentingen brukte. Da er basen tom og lista de 15, så
   forskjellen synes bare hvis en av de 15 tas ut samme kveld og fila leses
   inn etterpå. *Rettet 30.11 (gjennomgangen, AA2):* her sto det at aksjen da
   hoppes over fordi fila er eldre enn serien i basen. Det stemmer ikke: aksjen
   avvises. Utfallet er kode 1 i begge tilfeller. *Forslag:* la det stå. `SnapshotKilde` leser ikke `to`, og
   eldre filer kan mangle feltet.
3. **`hentet` før børskalenderen (før 2026).** Børsdagen kan ikke slås opp,
   og innlesingen bruker de 15, som før rettingen. *Forslag:* la det stå;
   ingen egen aksje kan ha stått i lista da.
4. **En base mer enn én versjon bak.** `lista_fra_basen` leser basen før
   `skriv_til_basen` migrerer den. Er basen mer enn én versjon bak, kan
   lista ikke leses, og innlesingen bruker de 15, så en egen aksje avvises
   der. Ikke testet. *Lagt til 30.11 (gjennomgangen, AA3):* `skriv_til_basen`
   migrerer basen i samme kjøring, så samme kommando en gang til leser den
   egne aksjen inn. *Forslag:* la det stå; webserveren fra main migrerer
   basen når den startes.
5. **Utskriften sier ikke hvilken dag lista gjelder.** En avvist aksje får
   teksten fra `kontroller_skriving`, som ikke nevner dagen. *Forslag:* en
   linje i `les_inn` som sier børsdagen lista er lest for, i en egen liten
   story hvis gruppen vil ha den.

## Grenser

- Ingen API-kall. `data/`, `.env` og `_privat/` røres ikke, og den ekte
  versjonen startes ikke. Kveldsjobben på PC-en røres ikke.
- Ingen migrering. Bare testbaser og råfiler under `tmp_path` (regel 22).
- Aldri to pytest samtidig. Lokalt kjøres bare testfilene storyen rører.
  Hele settet kjøres i CI.
- Ingen fil bak bildene endres, så bildene og avtrykkene tas ikke på nytt.
- `epics.md`, `sprint-status.yaml`, `docs/skjermene.md`,
  `docs/kvalitetssikring.md` og `.logs/` føres på main etter flettingen.

## Kontroll

- [x] `--les-inn` leser inn en råfil med en egen aksje som står i lista i basen
- [x] Rådet «Les den inn uten kall» fra hentingen virker for en egen aksje
- [x] En aksje som ikke står i lista, avvises som før, med kode 1
- [x] Lista leses for børsdagen fila gjelder: en aksje som er tatt ut senere, leses inn fra en fil fra før, og en aksje avvises i en fil fra en dag den ikke sto i lista
- [x] Innlesingen gjør 0 kall og leser ingen nøkkel
- [x] De 15 leses inn som før, uten base, i en base uten egne aksjer og i en base før første henting
- [x] Ingen migrering
- [x] Testene for en egen aksje feilet før rettingen: 7 av 15 på `733b077d`
- [x] Testfilene storyen rører, er grønne lokalt, og ruff er kjørt
- [x] Gjennomgangen med fire roller er tatt, og regel 25 holder: ingen funn på middels eller høy grad
- [ ] CI er grønn i alle jobbene
- [ ] Flettet og ført på main

## Flettet 30.11

PR #184 er squash-flettet i `77e2d3c7` 30.11 kl. 17:27, låst til head-en `64aa9708`, etter instruksjonen kl. 14:10 i `docs/ai-prompts/2026-11-30.md`, steg 5. CI var grønn i alle fire jobbene (run 46459864367), med 6339 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen hadde 9 funn, alle lave: ingen funn på middels eller høy grad sto åpne. Ingen migrering. Koden når kveldsjobben først 01.12. Spørsmål 1–5 (lave) står til gruppen har svart.
