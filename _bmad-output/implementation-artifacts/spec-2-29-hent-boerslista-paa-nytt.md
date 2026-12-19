---
title: 'Story 2.29: Hent lista over Oslo Børs på nytt'
type: 'feature'
created: '2026-12-19'
updated: '2026-12-19T20:52'
status: 'review'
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
- En dag børsen er stengt, krever kommandoen ingen kurser, bare ett kall igjen av dagens.
  På en børsdag henter den bare når det er minst 20 kall igjen av dagens, så kursene
  alltid har kallene de trenger. Ellers 0 kall, og utskriften sier hvorfor.
- Finnes dagens fil alt, hentes ingenting. Den leses inn, med 0 kall.
- En demobase skrives ikke (`nekt_demobase`).
- Kommandoen gir kode 0 når lista er lest inn, og 1 ellers.

## Del b: automatisk én gang i uka

Til slutt i hver henting, i `finally` i `kjoer` etter `hent_boerslista_om_den_mangler`, henter
en ny funksjon lista på nytt når alt dette er sant:

1. Dagen i Oslo er ikke en børsdag (`not er_boersdag(dag)`): helg eller helligdag.
2. Kurshentingen i denne kjøringen er ferdig og ikke avbrutt: `_henting` er ferdig, også
   når den stoppet med en kode (`SystemExit`). Etter Ctrl+C (`KeyboardInterrupt`) eller en
   annen feil hentes ikke lista. En aksje som mangler kursen, stopper ikke lista: en
   ticker som er byttet ut, som 2020, får aldri kurs igjen, og da må lista kunne hentes.
3. Den nyeste lagrede lista i `data/db/boerslista/` (den første mappa i
   `boerslista.mappene()`) er eldre enn 6 dager: `(dag - boerslista_dato(fil)).days > 6`.
   Finnes ingen lagret liste der, for eksempel når lista i basen kom fra `data/proever/`,
   regnes lista som eldre enn 6 dager.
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
| S2 | Når er kurshentingen «ferdig»? | Rettet etter gruppens svar kl. 20:00: når `_henting` er ferdig, også med en kode (`SystemExit`), men ikke etter Ctrl+C eller en annen feil. En aksje som mangler kursen, stopper ikke lista. Er tabellen `boersliste` tom, gjør `hent_boerslista_om_den_mangler` jobben som før, og den ukentlige hentingen venter til neste gang. |
| S3 | Kan kommandoen brukes på en børsdag? | Rettet etter gruppens svar kl. 20:00: ja, men bare med minst 20 kall igjen av dagens, så kursene alltid har kallene de trenger. Ellers 0 kall, og utskriften sier hvorfor. En dag børsen er stengt, holder ett kall, og kursene kreves ikke. |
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

**Gruppens svar 19.12 kl. 20:00: a**, og `"2020"` blir stående. Bransjen er «Energi», ikke
«Shipping»: selskapet driver nå med offshore supply og ikke tørrlast, og de fire andre
selskapene med offshore supply-skip i `BRANSJE` har «Energi»: DOFG (DOF Group), EIOF
(Eidesvik Offshore), HAVI (Havila Shipping) og SOFF (Solstad Offshore), sjekket av gruppen
10.11 kl. 14:43 (`bransjesjekk-2026-11-10.md`). `AHTS` legges inn i `BRANSJE` i
`src/ferdige_lister.py`, i alfabetisk rekkefølge. Tabellen i kontrollsjekken står urørt, fordi
`test_bransjene_8_22` og `test_bransjesjekk_8_22` låser den til de 295 fra 10.11, med
sha256 og antallet per kilde. AHTS føres i stedet under en ny overskrift, «Lagt til etter
kontrollsjekken», på samme måte som SOMA under «Bekreftet etter kontrollsjekken» 06.12. De to
testene tar AHTS ut av sjekken fra 10.11 og sjekker den for seg.

## Akseptkriteriene

- **AK1:** `--hent-boerslista` bruker ett kall og leser inn den nye lista.
- **AK2:** Ingen kall når kvoten er brukt. Utskriften sier hvorfor.
- **AK3:** Hentingen henter lista på nytt en lørdag når lista er eldre enn 6 dager eller
  ingen er lagret, også når en aksje i lista mangler kursen. Ikke på en børsdag, ikke når
  lista er 6 dager eller yngre, ikke uten kall igjen, og ikke etter Ctrl+C.
- **AK3b:** Kommandoen henter på en børsdag bare med minst 20 kall igjen av dagens.
- **AK3c:** AHTS står i «Følg en aksje» med bransjen «Energi» når den er på lista.
- **AK4:** Utskriften nevner en aksje i lista som mangler i den nye lista over Oslo Børs.
- **AK5:** Ingen feil i den ukentlige hentingen endrer utgangskoden til hentingen.
- **AK6:** README og `docs/hjelp.md` sier det kort. Videre arbeid står i `issues.md`.

## Testene (først, uten nett)

I `tests/test_hent_boerslista_2_29.py`, med falske `hent_liste` og `les_kvote` som teller
kallene, `tmp_path` som data og en testbase, aldri `data/` eller `ose.db`:

- Kommandoen: ett kall, fila lagret og lest inn (AK1). Kvoten brukt: 0 kall, og utskriften
  sier hvorfor (AK2). Dagens fil finnes: 0 kall, og den leses inn (S4). En børsdag med
  færre enn 20 kall igjen: 0 kall. En børsdag med 20: ett kall. En lørdag med ett kall
  igjen: ett kall (AK3b).
- Den ukentlige: en lørdag med en liste fra 8 dager før gir ett kall. En lørdag der én aksje
  i lista mangler fredagens kurs, men lista er eldre enn 6 dager, gir ett kall. Ingen lagret
  liste i `data/db/boerslista/` gir ett kall en lørdag. En børsdag, en liste fra 6 dager
  før, 0 kall igjen og Ctrl+C gir 0 kall (AK3). En feil i kallet endrer ikke koden (AK5).
- Utskriften: en aksje i lista som mangler i den nye lista, nevnes med navnet (AK4).
- AHTS i en testbase med lista over Oslo Børs står blant aksjene som kan følges, med
  bransjen «Energi» (AK3c).

## Dokumentene

- `README.md`: raden «Følg en aksje» (linje 125). README-en har ingen liste over kommandoene, så
  kommandoen står i `docs/hjelp.md` og `docs/installasjon.md` (gjennomgangen, AA5).
  `docs/hjelp.md`: noen få setninger.
- `epics.md`: story 2.29. `sprint-status.yaml`: 2.29.
- `.logs/marian-osen/issues.md`: å foreslå den nye tickeren automatisk.
- `bransjesjekk-2026-11-10.md`: AHTS med «Energi» under «Lagt til etter kontrollsjekken».

## Kilden til bransjen for AHTS (gruppens svar kl. 20:45, steg 3)

Kontrollsjekken av bransjene 10.11 brukte ikke ICB-klassifiseringen fra Euronext for hvert
selskap. Forslagene ble laget ut fra navnet og det som er kjent om selskapet, med definisjonene i
tabellen «Bransjene» i `designregler.md` §4, og gruppen sjekket dem
(`bransjesjekk-2026-11-10.md`, Fremgangsmåten punkt 2, og sesjonsloggen
`937-2026-11-11-00-31-57-bransjeforslag-for-hele-boerslista.md`). Etter regelen i svaret
beholder AHTS derfor «Energi», som DOFG, EIOF, HAVI og SOFF. Euronext klassifiserer AHTS med ICB
50206030 Marine Transportation, som er «Shipping» i kolonnen «Hos Euronext (ICB)» i §4. Den
kolonnen sier hvilken ICB-gruppe hver bransje svarer til, men ble ikke slått opp per selskap.
Videre arbeid i `issues.md`: bransjen til nye aksjer slås i dag opp for hånd.

## Gjennomgangen med fire roller (19.12) og gruppens svar kl. 20:45

Blind Hunter (BH), Edge Case Hunter (ECH), Verification Gap (VG) og Acceptance Auditor (AA) leste
`df7842b3..92c1922a`. Ingen høye funn.

| Funn | Grad | Avgjort |
|---|---|---|
| BH1/ECH1: en avkortet, men gyldig liste byttes inn og står i sju dager | middels | Rettet etter svaret: en ny liste med under halvparten så mange aksjer som tabellen lagres (AD-6), men leses ikke inn, og utskriften sier fra med begge antallene. Gjelder den ukentlige hentingen og `--hent-boerslista`, også dagens fil. `--les-boerslista` leser som før, så en liste som er riktig, kan leses inn for hånd. |
| VG1: ingen test av at en annen feil i kurshentingen stopper lista | middels | Rettet: testen. |
| VG2: testen av AK5 nådde ikke vakten i `kjoer` | middels | Rettet: testen bytter ut `hent_boerslista_hver_uke` med en som feiler. |
| VG3: kodene fra kommandoen var utestet i de fleste feilveiene | middels | Rettet: tester uten nøkkel, med innlesing som feiler, og med en tom dagens fil. |
| AA1: teksten lovet at nye aksjer og nye tickere kan følges | middels | Rettet: hjelpen og utskriften sier at de må ha en bransje i appen. |
| ECH4: et kall som feiler, prøves i hver kjøring, opptil fire av helgens kall | lav | Rettet etter svaret: høyst ett forsøk om dagen i Oslo. Merket `siste-ukentlige-forsoek.txt` i `data/db/boerslista/` får dagen før kvoten leses. |
| ECH5: en lagret fil med dato fram i tid stopper lista | lav | Rettet: den regnes som gammel, og utskriften ber om å sjekke klokka. `listefil` velger den fortsatt foran nyere filer, så til den datoen er passert, prøves lista én gang hver dag børsen er stengt. |
| BH4: en feil i `meld_endringene` etter innlesingen gir en traceback | lav | Rettet. |
| BH5: en test fulgte den ekte klokka | lav | Rettet. |
| BH6/VG6: en påstand i `test_bransjene_8_22` var alltid sann | lav | Rettet: tatt ut, med en Rettet-linje. |
| VG4, VG5: `minst=1` og S7 var ikke låst | lav | Rettet: testene. |
| AA2, AA3: README og hjelpen sa ikke at lista bare hentes når en henting kjører, og ikke «ingen lagret» | lav | Rettet. |
| AA4: kontrollsjekken nevnte selskapsnavn | lav | Rettet: bare tickerne. |
| AA5: README-en nevner ikke kommandoen | lav | Avgjort i økta: README-en har ingen liste over kommandoer (under «Dokumentene»). |
| ECH3: docstringen tok feil om en base som ikke er migrert | lav | Rettet: docstringen. |

**Kjent og godtatt (gruppens svar kl. 20:45, steg 2):**

- **BH2/AA6:** `SystemExit` fra kurshentingen regnes alltid som ferdig. Det gjelder også når
  `_henting` stopper selv: etter 23:50, når kvoten ikke kan leses, eller når bonuskvoten synker.
  Den ukentlige hentingen kan da bruke ett kall av dagens, og aldri fra bonuskvoten.
  Å regne `SystemExit` som ferdig trengs for tilfellet med 2020, der én aksje aldri får kurs.
- **ECH2:** blir en ny liste lagret, men kan ikke leses inn, for eksempel fordi webserveren
  holder skrivelåsen, står den gamle lista i inntil sju dager. Utskriften «Neste henting leser
  den inn uten kall» stemmer bare når tabellen er tom. `--les-boerslista` leser den inn for hånd.
- **BH3:** grensen på 20 kall gjør at kommandoen på en børsdag bare kan brukes før noe kall er
  brukt. Det er gruppens regel fra svaret kl. 20:00.

## Det som ikke endres

Ingen migrasjon. Ingen endring i webserveren (AD-10) eller i kveldsjobben.
`hent_boerslista_om_den_mangler` virker som før: delen som åpner en ny fil og henter lista,
skilles ut i en egen funksjon som også kommandoen og den ukentlige hentingen bruker, og
testene for 8.46 står uendret.

## Kildene

- [AHTS Group Ltd. (formerly known as 2020 Bulkers Ltd.): change of name, ticker and website (Inderes)](https://www.inderes.dk/en/releases/ahts-group-ltd-formerly-known-as-2020-bulkers-ltd-euronext-oslo-bors-2020-and-euronext-notc-2020t-change-of-name-ticker-and-website)
- [2020 Bulkers completes offshore switch with AHTS Group rebrand (Splash247)](https://splash247.com/2020-bulkers-completes-offshore-switch-with-ahts-group-rebrand/)
