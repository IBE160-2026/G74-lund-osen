---
title: 'Story 2.29: Hent lista over Oslo Børs på nytt'
type: 'feature'
created: '2026-12-19'
updated: '2026-12-19T19:58'
status: 'draft'
route: 'dispatch'
baseline_commit: 'df7842b3'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-19.md'
  - '{project-root}/src/fetch_prices.py'
  - '{project-root}/src/boerslista.py'
  - '{project-root}/src/valg.py'
  - '{project-root}/src/ferdige_lister.py'
---

Skrevet 19.12 kl. 19:58 (`date`) på grenen `story-2-29-hent-boerslista-paa-nytt` i worktreen
`G74-lund-osen-boerslista`, fra `df7842b3` (`origin/main`). Storyen kommer fra gruppens svar
19.12 kl. 19:40 i `docs/ai-prompts/2026-12-19.md`. Nummeret er 2.29: main har til og med 2.27,
og utkastet på grenen `spec-2-28-siste-boersdag-utkast` foreslo 2.28. Basen er ikke lest,
ingen API-kall er gjort, og det er ikke skrevet kode.

## Storyen

Som bruker vil jeg at lista over aksjene på Oslo Børs holdes oppdatert, så en aksje som har
byttet ticker, kan følges med den nye, og en aksje som er borte fra børsen, sies fra om.

## Bakgrunnen, slått opp

- **Byttet stemmer.** 2020 Bulkers Ltd. heter nå AHTS Group Ltd., og tickeren på Oslo Børs
  er «AHTS» i stedet for «2020», fra 10.12.2026 (børsmeldingen hos Inderes, se kildene
  nederst). Datoen 9.12 for selve meldingen er ikke sett i meldingen.
- **Den lagrede lista er fra før byttet.** Den eneste lista under `data/` er
  `data/proever/symbolliste-OL-2026-10-22.json`. Den har koden `2020` og ikke `AHTS`.
- **Kursene for 2020 til og med 17.12** kan ikke slås opp her. `2020` står ikke i
  kursfilene i `data/raa/` for desember, fordi aksjen ikke er i lista på denne maskinen.
  Den står bare i målingen av omsetning 04.12. Prøvemappene er ikke lest.
- **Lista hentes bare når tabellen er tom.** `hent_boerslista_om_den_mangler`
  (`src/fetch_prices.py` 1046–1163) gjør ingenting når `valg.boerslista_er_tom`
  (`src/valg.py` 517) er usann. `--les-boerslista` leser den nyeste lagrede fila
  (`boerslista.listefil`), uten kall.
- **En ny liste er ikke nok for AHTS.** «Følg en aksje» viser bare aksjer som har en fast
  bransje i `ferdige_lister.BRANSJE`, eller en sektor i `aksje`
  (`foelgbare`, `src/ferdige_lister.py` 498–503). `BRANSJE` har `"2020": "Shipping"`
  (linje 36), men ikke `AHTS`. Se spørsmål 1.

## Del a: kommandoen `--hent-boerslista`

`uv run python src/fetch_prices.py --hent-boerslista` henter en ny liste med ett kall, lagrer
svaret urørt i `data/db/boerslista/symbolliste-OL-<dato i Oslo>.json` og leser den inn, som
`hent_boerslista_om_den_mangler` gjør i dag. Den bruker de samme delene:
`_hent_lista_med_kvoten` (bare kall som er igjen av dagens i GMT, aldri bonuskvoten),
åpning med modus `x` før kallet (AD-6), og `_les_lista_inn`.

- Ingen kall når kvoten er brukt, når kvoten ikke kan leses, eller uten nøkkel. Utskriften
  sier hvorfor, med «0 kall brukt», som i dag.
- Finnes dagens fil alt, hentes ingenting. Den leses inn, med 0 kall.
- En demobase skrives ikke (`nekt_demobase`).
- Kommandoen gir kode 0 når lista er lest inn, og 1 ellers.

## Del b: automatisk én gang i uka

Til slutt i hver henting, i `finally` i `kjoer` etter `hent_boerslista_om_den_mangler`, henter
en ny funksjon lista på nytt når alt dette er sant:

1. Dagen i Oslo er ikke en børsdag (`not er_boersdag(dag)`): helg eller helligdag.
2. Kursene er på plass: basen har inneværende børsdag for alle aksjene i lista
   (`manglende_i_basen` er tom).
3. Den nyeste lagrede lista er eldre enn 6 dager: `(dag - boerslista_dato(fil)).days > 6`.
4. Det er minst ett kall igjen av dagens (`_hent_lista_med_kvoten`).

Aldri på en børsdag, så kursene alltid får kallene først. Som i dag: ingen feil her endrer
utgangskoden, ingenting skjer etter Ctrl+C, og ingenting skjer i en test som ikke gir
`hent_liste` og `listemapper` (AD-8).

## Etter en ny liste

Når en ny liste er lest inn (del a, del b og `--les-boerslista`), sier utskriften:

- hvilke aksjer i lista i basen (`lista_fra_basen` for inneværende børsdag) som ikke lenger
  står på lista over Oslo Børs, med navnet, for eksempel «2020 (2020 Bulkers) står ikke
  lenger på lista over Oslo Børs. En aksje som har byttet ticker, må byttes ut for hånd med
  den nye (se hjelpen).»
- hvilke aksjer som er nye på lista siden forrige, og som ikke har en bransje i appen, så de
  ikke kan følges ennå.

`docs/hjelp.md` får to setninger om at lista hentes på nytt hver uke, og at en aksje som har
byttet ticker, må byttes ut for hånd med den nye i «Følg en aksje». Å foreslå den nye tickeren
automatisk er videre arbeid, ført i `.logs/marian-osen/issues.md`.

## Småspørsmål, avgjort i økta

| # | Spørsmålet | Avgjort |
|---|---|---|
| S1 | Hva er «eldre enn 6 dager»? | Datoen i filnavnet mot dagen i Oslo: mer enn 6 dager, altså fra 7. Lørdag til lørdag gir én ny liste i uka. Feiler lørdagen, prøver søndagen. |
| S2 | Hva er «kursene er på plass»? | `manglende_i_basen` for inneværende børsdag er tom. Finnes ikke basen, eller er lista i den tom, hentes ikke lista (det gjør `hent_boerslista_om_den_mangler`). |
| S3 | Kan kommandoen brukes på en børsdag? | Ja, men bare når kursene for dagen er på plass, samme sjekk som S2. Ellers 0 kall, og utskriften sier at kursene får kallene først. |
| S4 | Hva om kommandoen kjøres to ganger samme dag? | Dagens fil skrives ikke over (AD-6). Den leses inn, med 0 kall. |
| S5 | Hvilken liste sammenlignes? | De aktive aksjene i basen på inneværende børsdag. Hovedindeksen er ikke med. |
| S6 | Sier også `--les-boerslista` hvilke aksjer som mangler? | Ja, med samme funksjon, fordi den også leser inn en liste. |
| S7 | Nye aksjer uten bransje? | Nevnes i utskriften, så det synes hvorfor de ikke er i «Følg en aksje». De legges ikke inn i `BRANSJE` automatisk. |

## Spørsmål til gruppen

**Spørsmål 1: AHTS og bransjen.** Uten en fast bransje kommer AHTS ikke i «Følg en aksje»,
heller ikke etter en ny liste.

- a) Legg inn `"AHTS": "Shipping"` i `BRANSJE` i denne storyen, samme bransje som 2020 hadde.
  `"2020"` blir stående, fordi den kan være i lista i en base.
- b) La `BRANSJE` være. AHTS kommer med i en egen story om bransjen for nye aksjer.

**Anbefaling: a.** Det er samme selskap, og det er AHTS storyen gjelder.

## Akseptkriteriene

- **AK1:** `--hent-boerslista` bruker ett kall og leser inn den nye lista.
- **AK2:** Ingen kall når kvoten er brukt. Utskriften sier hvorfor.
- **AK3:** Hentingen henter lista på nytt en lørdag når lista er eldre enn 6 dager og
  kursene er på plass. Ikke på en børsdag, ikke når lista er 6 dager eller yngre, og ikke uten
  kall igjen.
- **AK4:** Utskriften nevner en aksje i lista som mangler i den nye lista over Oslo Børs.
- **AK5:** Ingen feil i den ukentlige hentingen endrer utgangskoden til hentingen.
- **AK6:** README og `docs/hjelp.md` sier det kort. Videre arbeid står i `issues.md`.

## Testene (først, uten nett)

I `tests/test_hent_boerslista_2_29.py`, med falske `hent_liste` og `les_kvote` som teller
kallene, `tmp_path` som data og en testbase, aldri `data/` eller `ose.db`:

- Kommandoen: ett kall, fila lagret og lest inn (AK1). Kvoten brukt: 0 kall, og utskriften
  sier hvorfor (AK2). Dagens fil finnes: 0 kall, og den leses inn (S4). En børsdag uten
  kursene: 0 kall (S3).
- Den ukentlige: en lørdag med en liste fra 8 dager før gir ett kall. En børsdag, en liste
  fra 6 dager før, 0 kall igjen og kurser som mangler, gir 0 kall (AK3). En feil i kallet
  endrer ikke koden (AK5).
- Utskriften: en aksje i lista som mangler i den nye lista, nevnes med navnet (AK4).

## Dokumentene

- `README.md`: raden «Følg en aksje» (linje 125) og kommandoen. `docs/hjelp.md`: to setninger.
- `epics.md`: story 2.29. `sprint-status.yaml`: 2.29.
- `.logs/marian-osen/issues.md`: å foreslå den nye tickeren automatisk.

## Det som ikke endres

Ingen migrasjon. Ingen endring i webserveren (AD-10), i kveldsjobben eller i
`hent_boerslista_om_den_mangler`, utenom at den ukentlige hentingen kalles etter den.

## Kildene

- [AHTS Group Ltd. (formerly known as 2020 Bulkers Ltd.): change of name, ticker and website (Inderes)](https://www.inderes.dk/en/releases/ahts-group-ltd-formerly-known-as-2020-bulkers-ltd-euronext-oslo-bors-2020-and-euronext-notc-2020t-change-of-name-ticker-and-website)
- [2020 Bulkers completes offshore switch with AHTS Group rebrand (Splash247)](https://splash247.com/2020-bulkers-completes-offshore-switch-with-ahts-group-rebrand/)
