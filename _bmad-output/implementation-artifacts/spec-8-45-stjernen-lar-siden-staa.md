---
title: 'Story 8.45: Stjernen lar siden stå'
type: 'feature'
created: '2026-12-13'
updated: 2026-12-13T18:51
status: 'draft'
route: 'dispatch'
baseline_commit: '36a72fdf'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-13.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-44-funnene-i-den-ekte-versjonen.md'
---

Skrevet 13.12 kl. 14:01 (`date`) på grenen `story-8-45-stjernen`, i en egen
worktree fra `36a72fdf` (`origin/main`). Spesifikasjonen for 8.44 står på
grenen `story-8-44-funnene-i-den-ekte-versjonen`, som ikke er flettet. Basen,
`data/`, `.env` og `_privat/` er ikke rørt. Ingen API-kall og ingenting fra
nettet i testene (AD-8). Sidene i testene er fra demoen i en testbase i
`tmp_path` (regel 22).

## Bakgrunn

AK35 i story 8.44 (beskjeden 11.12 kl. 21:16) skulle gjøre at et trykk på
stjernen lar siden stå der den sto. Stjernen er et skjema med POST til
`/min-liste/merk`, og svaret er 303 til samme side med ankeret `#rad-…`, eller
`#aksjetoppen` når raden blir borte. Nettlesertesten
`test_stjernen_lar_siden_staa` feilet i 1–3 av 8 kjøringer, i CI og lokalt.
Gruppen tok AK35 ut av 8.44 (svar 13.12 kl. 11:30), gjorde det til en egen
story 8.45 (svar kl. 11:40) og ba om at den bygges nå, fra main, og flettes
først etter 8.44 (ønsket kl. 13:55). Rådet anbefalte det.

## Årsaken (analysen 13.12 kl. 11:42)

Lest i koden på `c11b55ce`, ikke prøvd. Skriptet for stjernen nederst i
`src/static/hjelp.js` leser og sletter den lagrede plassen først i et
skjermbilde etter «load» (`requestAnimationFrame(tilbake)`). Testen sender
skjemaet på side 1 før det skjermbildet. Da kan skriptet på side 1 ta plassen
som var ment for side 2, og side 2 blir stående ved ankeret eller øverst.
Virtuell tid i nettleseren uten hode (`--virtual-time-budget=10000`) gjør det
tilfeldig. Det samme kan skje for en bruker som trykker på stjernen før
siden er ferdig lastet.

## Det som ble prøvd i 8.44

Fra «Videre arbeid» og steg 15 i spesifikasjonen for 8.44:

- `ca5e2cc1`: skriptet husker i sessionStorage hvor raden sto, og ruller
  tilbake etter svaret. `e69fe99f`: raden under når raden er øverst.
- `3e266eeb`: plassen rettes igjen etter 50, 150, 300 og 500 ms, til brukeren
  selv ruller eller trykker. CI ga fortsatt 2 av 8 feil.
- `c3ed9664`: testen venter på «load» og så 700 ms. Lokalt 2 av 8 feil. Tatt
  tilbake i `befdb07f`.
- `ad212ffb`: skriptet legger `plass=lagret` i skjemaet, og svaret kommer uten
  ankeret. Tre kjøringer ga 2, 3 og 1 av 8 feil, med siden øverst. Tatt
  tilbake i `87987f84`.
- Uten commit, 13.12 kl. 01:26–01:28: testen venter på «load» før skjemaet
  sendes. 1 av 8 feil, med raden ved ankeret.
- `6599548e`: AK35 tatt ut av 8.44, og stjernen er som på main.

Ingen av forsøkene flyttet lesingen av plassen bort fra skjermbildet etter
«load», og testen ventet på faste tider.

## Akseptkriterier

- **AK1 Siden står (AK35 fra 8.44).** Et trykk på stjernen, inn i eller ut av
  Min liste, på oversikten og i Min liste, lar siden stå der den sto. Raden,
  eller raden over når raden blir borte (raden under når den er øverst), står
  på samme sted i vinduet før og etter trykket (±1 px), og raden står i
  vinduet. Ved 390 og 1280 px, i demoen. *Rader som flytter seg* fordi lista
  sorteres på nytt, står som før. «Lagre og følg med» på aksjesiden lander
  som før (spørsmål 25 i 8.44).
- **AK2 Plassen leses med en gang.** Skriptet leser og sletter plassen i
  sessionStorage med en gang det kjører, ikke etter «load». Det ser bort fra
  en plass som er lagret etter at siden selv ble åpnet
  (`tid >= performance.timeOrigin`), og fra en som er eldre enn 30 s, som før.
- **AK3 Svaret uten anker med skriptet.** Når skriptet har lagret plassen,
  legger det `plass=lagret` i skjemaet, og `/min-liste/merk` sender tilbake
  uten ankeret. Uten skript står ankeret som før: `#rad-…`, eller
  `#aksjetoppen` når raden blir borte.
- **AK4 Plassen rettes på faste tidspunkter.** Plassen rettes når skriptet
  kjører, når skriftene er lastet (`document.fonts.ready`) og ved «load», til
  brukeren selv ruller, trykker eller bruker tastaturet. Ventetidene på
  50–500 ms tas bort.
- **AK5 En test som feiler først.** Ved «load» sender testen stjerneskjemaet
  straks, venter to skjermbilder og sjekker at plassen fortsatt står i
  sessionStorage. Den feiler med AK35-koden fra 8.44 lagt på main.
- **AK6 Stjernetesten venter på skjermbilder.** `test_stjernen_lar_siden_staa`
  fra 8.44 venter på skjermbilder (`requestAnimationFrame` to ganger) i stedet
  for faste tider. Kravet er det samme: ±1 px, og raden står i vinduet.
  *Bygget annerledes, se «Avvik»:* to skjermbilder kommer ikke pålitelig i
  nettleseren uten hode. Begge testene måler neste side ved «load», etter
  skriftene, og igjen 400 ms etter. AK5 sjekker at neste side står riktig,
  som instruksjonen også åpnet for, i stedet for sessionStorage.
- **AK7 24 av 24.** Stjernetestene kjøres 3 × 8 ganger, og alle 24 må bestå.
  Består ikke alle, stopper 8.45, det som er prøvd, føres her, og grenen
  står. Testen gjøres aldri mildere.
- **AK8 Hjelpen stemmer.** `docs/hjelp.md` sier det samme om stjernen som
  appen gjør (regel 19).

## Begrensninger

Regel 8, 16, 21, 22 og 23. Ingen migrering, ingen API-kall, ingen modell og
ingenting fra nettet i testene. Grenen flettes ikke før 8.44 er flettet. Den
legges da oppå main, med hele testsettet og en gjennomgang med fire roller
(ønsket kl. 13:55, steg 3).

## Filene

- `src/static/hjelp.js`: skriptet for stjernen, fra `c11b55ce`, nederst.
- `src/app.py`: `merk()` sender tilbake uten ankeret med `plass=lagret`.
- `tests/test_stjernen_8_45.py`: svaret med og uten `plass=lagret`, og
  nettlesertestene.
- `tests/test_notatpanel_8_27.py`: unntaket for stjernens del, fra `c11b55ce`.
- `tests/test_docker.py`: avtrykkene, regnet ut på nytt, uten nye bilder.
- `docs/hjelp.md`: setningen om stjernen, hvis den ikke stemmer etter
  rettingen.

## Det som er bygget

- `5cd11b62`: skriptet for stjernen fra `c11b55ce` lagt på main, hentet med
  `git show`, ikke flettet, med unntaket i `test_notatpanel_8_27.py`.
- `20a220cb`: testene i `tests/test_stjernen_8_45.py`, som feiler mot
  `5cd11b62`.
- `877a4354`, rettingen: skriptet leser og sletter plassen med en gang det kjører, legger
  `plass=lagret` i skjemaet og retter plassen når det kjører, når skriftene er
  lastet og ved «load». `merk()` i `src/app.py` sender tilbake uten ankeret
  med `plass=lagret`. Ventetidene på 50–500 ms og `requestAnimationFrame` er
  borte fra skriptet. Setningen om stjernen i `docs/hjelp.md` er rettet
  (regel 19, se «Til gruppen»).

## Den røde kjøringen

13.12 kl. 14:11 (`date`), `tests/test_stjernen_8_45.py` mot `5cd11b62`, med
rettingen lagt til side: 18 feilet og 1 besto (`test_med_ankeret_uten_skriptet`).
I den nye testen (AK5, skjemaet sendt straks ved «load») sto neste side i
alle 8 tilfellene feil: 6 ved ankeret (raden øverst, -1 til -5 px fra
toppen av vinduet, i stedet for 400–417 px) og 2 ved «Aksjene» (212 px i
stedet for 484–499 px). Stjernetesten feilet i alle 8 fordi skriptet ikke la
`plass=lagret` i skjemaet. I 3 av dem sto raden også feil, ved ankeret.

## Kjøringene 3 × 8

13.12 kl. 16:10–16:32 (`date`), på `877a4354`: `tests/test_stjernen_8_45.py`
kjørt 24 ganger etter hverandre, hver med låsen og bare denne fila. Hver
kjøring har 19 tester, 16 av dem i nettleseren. **Alle 24 besto**, 19 av 19
hver gang. 23 kjøringer tok 35–47 s. Den andre i første runde tok 292 s og
besto. Grunnen til at den tok lengre tid, er ikke slått opp.

Før det besto `test_docker.py` (avtrykkene), `test_notatpanel_8_27.py` og
`test_readme.py` med `-k "avtrykk or paa_nytt or skriptet_og_stilen or
readme"`: 88 besto. Hele testsettet og `--dokumentene` er ikke kjørt, fordi
instruksjonen sa bare stjernetestene. Det gjøres når grenen legges oppå main
etter 8.44.

## Avvik

- **Testen venter ikke på `requestAnimationFrame` to ganger.** Det ble prøvd
  først. I nettleseren uten hode med `--virtual-time-budget=10000` (som
  `test_hjelpefeltet.py` bruker) kom det første skjermbildet etter 0–860 ms
  virtuell tid, og det andre sjelden. Målt 13.12 kl. 14:05–14:09 med 1, 2,
  3 og 5 skjermbilder etter hverandre: 12 forsøk ga aldri mer enn ett, 12
  forsøk med en prikk som ble endret i hvert skjermbilde ga høyst to, og med
  `--run-all-compositor-stages-before-draw` kom ingen av 6 til tre. En test
  som venter på to
  skjermbilder, blir da hengende til tiden er ute. Det er trolig også grunnen
  til at testen i 8.44 var ustabil: skriptet rettet plassen i et skjermbilde
  etter «load», og det kom når det kom. Testen måler i stedet neste side i
  testskriptets lytter på «load», etter skriftene. Skriptets lyttere er lagt
  til før og går først, så plassen er rettet da. Testen måler også 400 ms
  etter, som i 8.44, så et hopp etterpå blir fanget. Kravet er det samme som
  i 8.44 (±1 px, og raden står i vinduet), nå på to tidspunkter.
- **Tiden for plassen sammenlignes som `aapnet < performance.timeOrigin`,
  ikke `tid >= performance.timeOrigin`.** Med `tid` fra `Date.now()` eller
  `performance.timeOrigin + performance.now()` ble plassen brukt bare
  noen ganger i testen (2 av 16 nettlesertester feilet kl. 14:12, med siden øverst). Med virtuell
  tid går klokka på siden fortere enn `performance.timeOrigin` på neste side,
  så en plass lagret før neste side ble åpnet, så ut som den var lagret
  etter. Skriptet lagrer derfor også når siden der stjernen ble trykket, ble
  åpnet (`aapnet: performance.timeOrigin`), og ser bort fra plassen når den
  ikke er eldre enn siden selv. Det er samme regel: en plass siden har lagret
  selv, er ment for neste side og blir liggende. Grensen på 30 s bruker
  `Date.now()` som før.
- **Feilen kl. 14:18.** Én kjøring av hele fila tok 165 s, og
  `test_stjernen_lar_siden_staa[/-BRFE-1280]` feilet, trolig fordi
  nettleseren ble stående til grensen på 120 s. Utskriften ble ikke tatt
  vare på, så grunnen er ikke slått opp. Den er før de 24 kjøringene og
  telles ikke med i dem.

*Godtatt 13.12 kl. 18:52 (gruppens svar, rådet anbefalte det):* de tre avvikene
over er godtatt.

## Til gruppen

- **`docs/hjelp.md`, avsnittet om Min liste.** Før: «Siden står etterpå ved
  raden, eller ved tabellen når aksjen ble tatt ut av Min liste og raden er
  borte.» Nå: «Siden står etterpå der den sto. Uten JavaScript står den ved
  raden, eller ved tabellen når aksjen ble tatt ut av Min liste og raden er
  borte.» Ingen tekst på sidene er endret.
  *Godkjent ordrett 13.12 kl. 18:52 (gruppens svar).* 8.45 kan flettes i natt
  etter vilkårene fra kl. 12:42, med hele testsettet og gjennomgangen med fire
  roller først.
