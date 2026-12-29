---
title: 'Story 8.57: de små punktene'
type: 'chore'
created: '2026-12-28'
updated: '2026-12-29T19:46'
status: 'done'
baseline_commit: 'c57fdf08'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/.logs/marian-osen/issues.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-56-lave-punkter.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28b-kallene-og-tekstene.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28c-vinduet-og-nattkjoeringen.md'
  - '{project-root}/docs/ai-prompts/2026-12-28.md'
---

# Story 8.57: de små punktene

Skrevet 28.12 kl. 12:15 (`date`) på grenen `story-8-57-smaa-punkter` i worktreen
`G74-lund-osen-smaa`, laget fra `origin/main` (`c57fdf08`) uten upstream.
Grunnlaget er gruppens melding 28.12 kl. 12:12 (vindu C) i `docs/ai-prompts/2026-12-28.md`.

**Status: in-progress.** Gruppen svarte på c) 28.12 kl. 12:22 (se «Svarene»), og a) og c) bygges med testene først.

*Lagt til 2026-12-29 (gruppens melding kl. 00:58):* 8.57 er flettet 28.12 i PR #265 (`a7cc1ca7`), og status er done.

**Nummeret:** 8.57 er ledig. `git grep` på `origin/main` finner det ikke, og ingen gren har det i navnet.

## Hva lista bygger på

- `.logs/marian-osen/issues.md` på `c57fdf08`: 177 åpne punkter (`- [ ]`). 76 er merket
  lav, lavt, lave eller low i punktet eller i en linje under det. Alle 76 står i a), b) eller c).
  Linjetallene er linjene i `issues.md` på `c57fdf08`.
- De fire tilleggene fra gruppen og rådet: ordlyden ved kode 7, loggfilene med nummer 855,
  TH7, og innledningen på Innstillinger.
- Små punkter uten grad som ble slått opp: 216, 336, 340, 454, 497, 514, 535 og 543.
  Andre punkter uten grad (prøver, refleksjonsloggen, brukertester) er ikke gjennomgått.
- Vindu A tar målingen (2.30) og vindu B tar 8.55. Punkter som endrer `src/omsetning.py`, tas derfor ikke her.

## a) Rettes med test i denne storyen

### a0) Lukkes i issues.md, fordi det alt er gjort

| issues.md | Punktet | Slått opp |
|---|---|---|
| 626 | To morgenstarter samtidig kan hente to ganger | Låsen i `src/hentelaas.py` (2.28 del 3, PR #262) stopper den andre med 0 kall |
| 663 | To hentinger kan skrive til samme midlertidige kvotefil | `Kvotefoelger` brukes tre steder (`fetch_prices.py` 1274 og 1952, `omsetning.py` 689), alle i kommandoer som holder låsen. Ikke prøvd i Docker |
| 336 | Meldingene fra før 2.17 (D1–D4) | 9.15 er flettet 17.11 (PR #162) |
| 340 | Kode og filer som ikke brukes | 9.15 er flettet, og ikonfilene står etter svaret 16.11 kl. 18:51 (BH1 i `spec-9-15`) |

### a1) Bare tester og docstringer

| issues.md | Fil og linje på main | Hva som må gjøres |
|---|---|---|
| 619 | `src/lagring_sqlite.py` (`bbd0e508`), testene fra `b7d94ced` | Mutant: ta bort bildet fra starten på prøve, se at testene feiler, og før resultatet |
| 620 (TH3) | `src/fetch_prices.py` 729 (`_igjen_etter`) og 966 (`skriv_vurderinger`) | Tester for `tom=False`, filvakten i en base som ikke er tom, sluttlinja og teksten i `skriv_vurderinger` |
| 622 (TH4), 666 (TH4) | `tests/test_siste_boersdag_2_28.py` 251 og 657, `tests/test_kallene_og_tekstene_2_28b.py` | En henting med 18 aksjer og 19 kall. Julaften og natta sjekker også vurderingen og KI-teksten. AD-7-testen (686) sjekker selve unntaket, ikke bare to ord. Docstringen i `tests/test_boerslista_8_46.py` 364 rettes |
| 667 (TH6) | `src/fetch_prices.py` 1293 og 1977 | En test som krever at kvoten ikke leses på nytt etter Ctrl+C |
| 668 (TH8) | `tests/conftest.py` 322 (`den_ekte_basen_er_uroert`) | Vernet ser også på `data/db/kvote.json` |
| 689 (TH1) | `src/hentelaas.py` (`en_av_gangen`) | En test der låsfila ikke kan åpnes: kode 1 og 0 kall |
| 690 (TH2) | `tests/test_vinduet_og_nattkjoeringen_2_28c.py` 410 | Vernet mot demobasen foran låsen, også for `--hent-boerslista` og målingen. Bare tester, `omsetning.py` røres ikke |
| 691 (TH3) | Samme fil, 582 | Et tilfelle med to FERDIG-linjer, så `-ge 1` feiler |
| 692 (TH4) | Samme fil, 501 | `Se-Etter-Kvelden` kjørt med den ekte `Kjoer-Steg` og en falsk `uv` |
| 693 (TH5) | Samme fil, 84 (`_tre_commits`) | Testen tåler at midnatt passeres mens den kjører |
| 694 (TH6) | Samme fil, 592 | `TEMP` og `TMP` settes under `tmp_path` |
| 695 (AK4) | Samme fil, 325 | En test for bare hovedindeksen med låsen tatt |
| 684 (BL6), en del | `src/fetch_prices.py` 1571 | Kode 7 i docstringen til `hent_boerslista_kommando` |

### a2) Rettes i koden, med testen først

| issues.md | Fil og linje på main | Hva som må gjøres |
|---|---|---|
| 660 (BL4) | `src/fetch_prices.py` 1275–1293 | `ctrl_c` får et navn som dekker enhver feil. Ingen endring i hva koden gjør |
| 662 (ECH1) | `src/markedsoversikt.py` (`_kallene_rekker_ikke`) | En dag børsen er stengt, regnes behovet uten ønskene som venter, som hentingen gjør. Teksten er den samme |
| 664 (ECH3) | `src/kvotefil.py` 52 | `os.replace` prøves noen ganger til når Windows nekter fordi fila leses |
| 665 (ECH4) | `src/fetch_prices.py` 449–462 | `dato_gmt` blir `apiRequestsDate` når den er senere enn klokka som ble lest |
| 685 (ECH2) | `start/start.ps1` (`Se-Etter-Kvelden`) | Hentingen kl. 22 kjører med `--no-sync`, fordi webserveren bruker `.venv` |
| 514 | `.github/workflows/tester.yml` 256 og 260 | `curl` lagrer til en fil som `grep` leser, som i Windows-jobben. Prøves bare av CI |

662 endrer `markedsoversikt.py`, så bildeavtrykkene i `tests/test_docker.py` regnes på
nytt med en Rettet-linje, uten nye bilder. Demoen viser ikke kallene.

## b) Føres videre, med grunn

| issues.md | Punktet | Grunnen |
|---|---|---|
| 630, 632 | `setning_om_indeksen` og `setning_om_skilte` | Er med i avtrykket av prompten, så en retting gir ny dagsversjon og en prøve med Gemma |
| 248, 451, 588, 592 | Kontrollen av KI-tekstene | Endrer kontrollen, som gir ny versjon |
| 593 | Merket og bryteren ved reserveteksten | Egen story (gruppens svar 23.12) |
| 120, 601, 605 | Stilen for nivå 4, og bildene | Neste bilderunde |
| 24, 26, 28, 99, 254 | Prøver for hånd | Krever at appen startes. For 26 stopper låsen nå den andre hentingen, men to vinduer er ikke prøvd |
| 14, 30, 289, 571 | Drift og målinger | Trenger kveldsjobben eller rådata |
| 661 (BL6) | «25 av 20» etter en måling med bonuskvoten | Målingen er vindu A, og om EODHD teller forbi grensen, kan ikke sjekkes uten kall |
| 684 (BL6), resten | Kommentaren og linjene i `kveldshenting.ps1`, og docstringen til `maal_omsetning` | Kveldsjobben røres ikke, og `omsetning.py` er vindu A |
| 686 (ECH3) | Ingen tidsgrense i `Kjoer-Steg` og `Dagen-Er-Ferdig` | En grense kan drepe en henting midt i kallene. Må avgjøres for seg |
| 687 (ECH4) | Natta sommertiden begynner | Neste gang er 28.03.2027. Hva Oppgaveplanlegging gjør, er ikke slått opp |
| 688 (ECH5) | Kveldsjobben starter Docker før kode 7 | Kveldsjobben røres ikke |
| 683 (BL5) | «Kl. 22: henter dagens kurser» i helgen | Ordlyden er godkjent i svar 7 i 2.28c |
| 697 | Kode 7 noen sekunder etter en drept henting | Windows slipper låsen selv, og neste forsøk virker |
| 678, 679 | Morgen etter dvale, og `start.sh` på Mac | Svar 5a og 6a i 2.28c. Nye funksjoner |
| 208, 546, 547, 553, 565, 575, 583, 597, 599 | Videre arbeid | Ført av gruppen som videre arbeid |
| 611 | MERK når diffen er tom | Svart nei 27.12 (C6 i 8.56) |
| 20 | Hjelpen når installasjonen av uv feiler | Ny tekst i hjelpen, som i 8.56 |
| 306, 421, 422, 440 | Forslaget var å la det stå | Står som før |
| 466, 467 | Rammen mot terskelen, og streken en annen dag | Grunnene i `spec-8-56` gjelder fortsatt |
| 220, 222, 229, 256, 261, 487, 519 | Samlepunkter fra eldre triager | Føres videre etter svaret på C5 i 8.56 |
| 216, 454, 497, 535 | Uten grad: vakten i siste del, tellingen for 10.16, `kandidatene()` og «Median» | 216 dekkes av CI. 454 endrer talte rader i `kvalitetssikring.md`. 497 er i `omsetning.py` (vindu A). 535: «median» i `kilder-og-rettigheter.md` står blant annet i det engelske e-postsitatet, og de andre stedene er ikke gjennomgått |

## c) Trenger gruppens svar

| | issues.md | Spørsmålet, med forslag |
|---|---|---|
| C1 | tillegg | **Ordlyden ved kode 7** i vinduet (`start/start.ps1` 268). I dag: «venter på en annen henting», men den venter ikke. *Forslag:* «stoppet: en annen henting kjører». Det endrer svaret 27.12 kl. 22:47 |
| C2 | 681 (BL3) | **Linja fra Python ved kode 7** (`src/hentelaas.py` 81) sier «Den andre henter det som mangler», også når målingen holder låsen. *Forslag:* setningen tas bort: «En annen henting kjører nå, så denne stopper før kvoten leses. 0 kall brukt. Kode 7 (story 2.28).» |
| C3 | 680 (BL2) | **Kode 3 og 4 i vinduet** gir «feilet» og «ble ikke hentet», selv om aksjene er hentet. *Forslag:* begge gir «ferdig» for hentingen, både ved start og kl. 22, og kl. 22 også «Last siden på nytt i nettleseren.» Detaljene står i loggfila |
| C4 | 670 (TH7) | **«kl. 22:00» mot «kl. 22».** *Forslag:* `_grensen()` gir «22», så alle utskriftene skriver det som sidene, og «22.30» hvis grensen får minutter. Testene som krever «22:00», rettes med Rettet-linjer. *Alternativ:* bare de to stedene i `_kvelden` |
| C5 | tillegg | **Innledningen på Innstillinger** (`innstillinger.html` 14). *Forslag:* ny setning til slutt, bare når delen om kallene vises, altså ikke i demoen: «Nederst står kallene til EODHD.» Avtrykkene regnes på nytt, uten nye bilder |
| C6 | 682 (BL4) | **`docs/installasjon.md` 393**, om `--med-bonuskvoten`: «Start den ikke mens jobben kjører, fordi begge da bruker kvoten og måler de samme aksjene.» *Forslag:* «Startes den mens jobben henter eller måler, stopper den med 0 kall og kode 7 (story 2.28).» «?»-teksten i `docs/hjelp.md` 276 står, fordi nattkjøringen er valgfri og beskrevet i svaret under |
| C7 | 543 | **`docs/installasjon.md` 85** sier ikke at du kan følge 18. *Forslag:* ny setning etter «… ett for hovedindeksen.»: «Med «Følg en aksje» kan du følge opptil 18, og da bruker en henting 19.» |
| C8 | 698 | **To loggfiler med nummer 855.** *Forslag:* begge står, fordi lenkene bruker hele filnavnet, og et nytt navn må rettes i over 20 lenker. Vindu A har tatt 854, og denne loggen er 853 |
| C9 | 618, 658, 674 | **Kan disse lukkes?** 618 (lav): `tests/conftest.py` sjekker sha256 av basen før og etter hver kjøring, men et worktree har ingen base å sjekke. 658 (middels): gjennomgangen av del 2 er tatt, og PR #260 er flettet. 674 (middels): spørsmålene i 2.28c er besvart, og PR #262 er flettet. *Forslag:* ja til alle tre. 658 og 674 venter på svaret (regel 25) |

## Svarene 28.12 kl. 12:22

Ja til alle forslagene, C1–C9, med to justeringer:

- **C3:** kode 4 gir «ferdig», og kl. 22 også «Last siden på nytt i nettleseren.» Kode 3 gir «ferdig, men hovedindeksen mangler».
- **C8:** loggfilene står, også de to med nummer 854 fra vindu A og B 28.12.

## Planen etter svaret

1. a0 og C9 lukkes i `issues.md` med grunnen, i én commit.
2. a1, a2 og svarene i c): én commit per punkt, med testen først. ruff før hver commit som endrer `src/` eller `tests/` (regel 23).
3. Lokalt kjøres testfilene som endres, og `test_docker.py`, `test_dobbeltklikk.py` og `test_installasjonen_uten_hjelp_8_47.py`, fordi `start/` endres. `--dokumentene` kjøres før push, men ikke mellom kl. 22:00 og 23:45 den 28.12. Hele settet kjøres av CI.
4. 8.57 føres i `epics.md`, `sprint-status.yaml`, `skjermene.md`, `vurderingsmatrise.md` og `kvalitetssikring.md`.
5. `git fetch`, push av grenen uten force, og én PR mot main. Ingen fletting.

## Byggingen 28.12

*Lagt til 2026-12-28 (gruppens melding kl. 19:07):* grenen er rebaset en gang til, på `1407fee6` (8.55, PR #264). Commitene i tabellene under er fra før den rebasen, og lista gammel → ny står i loggen `.logs/marian-osen/853-2026-12-28-12-15-53-story-8-57-smaa-punkter.md`. Det var ingen konflikt i kode, tall eller asserts. De 18 avtrykkene bak bildene er regnet på nytt.

Bygget med testene først, én commit per punkt. Grenen er rebaset på `3be9a348` (2.30, PR #263), og
commitene under er etter rebasen. Konfliktene var i dagsfila, `issues.md` og `updated`-feltene, og
ble løst etter reglene fra 27.12. Det var ingen konflikt i kode, tall eller asserts.

| Punkt | Commit | Feilet før koden, eller mutanten |
|---|---|---|
| 667 | `743bdb92` | Mutant: kvoten leses på nytt også etter Ctrl+C. 1 av 2 feilet |
| 660 | `1d73bea5` | Bare navnet. Testene var grønne før og etter |
| 664 | `1fb241ca` | 2 av 2 feilet før koden |
| 665 | `241ba844` og `9e1a2485` | 1 feilet før koden. `Kvotefoelger` regnet alt om til UTC (`astimezone(timezone.utc)`), så `naa_` er ikke norsk tid. Testen for kl. 00:30 (vinter) og 01:30 (sommer) fra meldingen kl. 12:34 besto derfor med en gang, og begge feiler når omregningen tas bort |
| 662 | `e5aed143` | 1 av 2 nye tilfeller feilet, det for lørdag. Det andre er vern |
| 668 | `21d51e55` | 1 av 1 feilet |
| C2 | `0958e489` | 1 feilet |
| C4 | `d87c8216` | 15 tester feilet med «22:00» |
| 620 | `d0e79181` | To mutanter, tekstene for en tom base. 1 feilet for hver |
| 622, 666 | `8808ae2a` | Tester av det som alt virket. Ingen mutant |
| 619 | `e751a7fd` | To mutanter, bildet lest på nytt i hvert av lagrene. Testen måtte få to rader av hver for å fange dem, og 1 feilet for hver |
| 689, 690, 695 | `357be1f0`, `bebe157a` og `759ca092` | Én mutant hver i `src/hentelaas.py`, alle fanget |
| 684, en del | `467669f2` | Docstring |
| C1 | `abfe5fe8` | 1 feilet |
| C3 | `2551939b` | 7 feilet |
| 685 | `2e4a95be` | 4 feilet. Commit-meldingen sier ECH5, men punktet er ECH2 (rettet i `1222b515`) |
| 694, 691, 692 | `3a3b1083`, `6cf3d479` og `197c9f0f` | Én mutant hver i `start/start.ps1`, alle fanget |
| 693 | `46acf8da` | Ingen mutant. Venter over midnatt når det er under to minutter igjen |
| 514 | `0afe0db0` | 1 feilet. Selve steget prøves bare av CI |
| C5 | `eb908c0a` | Testen overlevde først en mutant som viste setningen i demoen. Strammet inn, og så fanget |
| C6, C7 | `e61943c5` og `8752b20a` | Bare tekst, uten test |
| Avtrykkene | `0eef35b1` | 18 avtrykk bak bildene og ett i pilene, med Rettet-linjer og uten nye bilder |

- **C3:** kode 3 gir også «Last siden på nytt i nettleseren.» kl. 22, fordi aksjene er hentet. Svaret kl. 12:22 nevnte linja bare for kode 4, og svaret kl. 16:01 sier ja også for kode 3. Ved start sier vinduet ikke «Kursene ble ikke hentet» ved kode 3 og 4.
- **C7:** avsnittet hadde fra før «Følger appen 18 aksjer, brukes 19, og 1 er til overs …», så tallet står der to ganger. Ført i `issues.md`.

## Gjennomgangen 28.12

Fire roller i én agent som bare leste (blind leser BL, kanttilfeller ECH, testene TH og
spesifikasjonen AK), på `38fde404`: 0 høye, 3 middels og 8 lave. De på middels ventet på gruppen
(regel 25) og er rettet etter svarene kl. 16:01 og 17:06, med testene først.

| ID | Grad | Funnet | Utfall |
|---|---|---|---|
| ECH1 | middels | `start/start.sh` sier «feilet» og «Kursene ble ikke hentet» ved kode 3 og 4 | Samme tekster som i C3, `01e945ff`. 4 feilet før koden |
| TH1 | middels | `test_vent_over_midnatt` prøver bare regnestykket, ikke at `_tre_commits` venter | Ny test, `3e9d2e3b`. Den feiler når ventingen tas bort |
| AK1 | middels | `docs/hjelp.md` og `docs/installasjon.md` sier at den andre hentingen henter det som mangler ved kode 7 | Tatt ut begge steder, `a917c1c0`. Den første testen var for vid og traff også en riktig setning i hjelpen, så den er snevret inn til «den andre henter», som sto én gang i hver fil før rettingen |
| BL1 | lav | Kommentaren over `Kjoer-Steg` nevner bare to av fire utfall | Ført i `issues.md` |
| BL2 | lav | «Hent etter kl. 22. 0 kall brukt.» leses dårlig | Ført i `issues.md` |
| TH2 | lav | Tilfellet `alltid` for 664 feilet på main bare fordi `sleep` manglet i modulen, så «2 av 2» over viser bare én ny oppførsel | Ført i `issues.md` |
| TH3 | lav | Testen for vernet prøver hjelperen, ikke at vernet bruker den | Ført i `issues.md` |
| AK2 | lav | Kode 3 og «Last siden på nytt i nettleseren.» | Godkjent kl. 16:01 |
| AK3 | lav | 19 kall står to ganger i `docs/installasjon.md` 85 | Ført i `issues.md` |
| AK4 | lav | Spesifikasjonen sto som `in-progress` | Satt til review |
| AK5 | lav | Dagsfila og loggen viser til commitene før rebasen | Ført i `issues.md` |

## Det som ikke gjøres

- Ingen migrering, ingen nye bilder og ingen ny prompt- eller dagsversjon.
- Kveldsjobben, basen, hovedmappa, appmappa, `G74-lund-osen-jobb`, `data/`, `.env` og Oppgaveplanlegging røres ikke. Appen startes ikke, og EODHD kalles ikke.
