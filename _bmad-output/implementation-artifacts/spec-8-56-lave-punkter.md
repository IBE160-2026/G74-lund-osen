---
title: 'Story 8.56: de lave punktene'
type: 'chore'
created: '2026-12-27'
updated: '2026-12-27T19:28'
status: 'in-progress'
baseline_commit: '2df332d6'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/.logs/marian-osen/issues.md'
  - 'story-8-55-slett-linja-og-bunnteksten:_bmad-output/implementation-artifacts/spec-8-55-slett-linja-og-bunnteksten.md'
  - '{project-root}/docs/ai-prompts/2026-12-27.md'
---

# Story 8.56: de lave punktene

*Rettet 2026-12-27 (svaret kl. 11:34):* storyen er 8.56, og S1–S10 er tatt ut og blir 8.55 senere. Overskriften var «De lave punktene og S1–S10 fra 8.55, samlet i én story».

Skrevet 27.12 kl. 10:38 (`date`) på grenen `story-lave-punkter` i worktreen
`G74-lund-osen-lave`. Grenen er laget fra `origin/main` (`2df332d6`) med
`git worktree add -b`, som for 8.55 og 4.5. Grunnlaget er gruppens melding 27.12
kl. 01:05 (vindu B) i `docs/ai-prompts/2026-12-27.md`.

**Status: draft.** Bare spesifikasjonen er skrevet. Ingen kode og ingen tester
skrives før gruppen har svart på c) og godkjent lista (steg 4).

**Nummeret:** ikke gitt. 8.55 står bare på grenen `story-8-55-slett-linja-og-bunnteksten`,
som ikke er flettet (`1b8e7d77` er ikke på `origin/main`). Se spørsmål C1.

## Hva lista bygger på

- `.logs/marian-osen/issues.md` på `origin/main`: 164 åpne punkter (`- [ ]`).
  68 er merket lav, lavt, lave eller low i punktet eller i en Sjekket-linje under det.
  Middels, høy og punkter uten grad (prøver, refleksjonsloggen, brukertester) er
  ikke med. Linjetallene under er linjene i `issues.md` på `2df332d6`.
- Spesifikasjonen for 8.55, lest med `git show` fra grenen (S1–S10).
- Punktene for 2.28 del 2 står bare på grenen `story-2-28-del-2` og er ikke med.
- Tre lave punkter om Børsometeret (23.12 kl. 12:12–12:13) står bare i
  `issues.md` på 8.55-grenen og er ikke med (spørsmål C2).

## a) Rettes med test i denne storyen

### a0) Lukkes i issues.md, fordi det alt er gjort på main

| issues.md | Punktet | Slått opp |
|---|---|---|
| 594 | Formene for hovedindeksen og «bedre enn indeksen», «Lukkes når 4.5 er flettet» | 4.5 er flettet i `2df332d6` (PR #259) |
| 585 | Delingen og «0 ‹retning›», «Lukkes når den er flettet» | 8.54 er flettet i `8c1dc159` (PR #256). `spec-8-54` 43–44: delingen godtar stor forbokstav, og `kontroller_dagen` stopper «0 ‹retning›» |
| 465 | `docs/installasjon.md` sier at tabellen står «øverst i README-en» | `grep` finner verken «øverst i README» eller «Demoen og den ekte versjonen» i `docs/installasjon.md` |
| 536 | 8.44 flettes når vilkårene holder | PR #218 er lukket 22.12 (`gh pr view 218`). 8.55 tar delene som går videre |

### a1) Tester og dokumenter, uten endring i koden appen kjører

| issues.md | Fil og linje på main | Hva som må gjøres |
|---|---|---|
| 468 | `tests/test_halvfet_og_strek_8_32.py` 211 | Ta bort `# noqa: E731`. E731 er ikke blant reglene i `pyproject.toml`. Testen er `tests/test_ruff.py` |
| 607 | `tests/test_morgensjekken_9_22.py` 204 (`_del_7`) | Legg `GODKJENTE_TILLEGG` inn i globals-oppsettet, med en test der den falske `git` gir logglinjer |
| 609 | `docs/kvalitetssikring.md` 1074–1075 | Rettet-linje: `morgensjekk.py` har tester i `test_morgensjekken_9_22.py`, `_9_23.py` og `_briefen.py`. `grep` finner ingen test som nevner `morgenrapport` |
| 633 | `tests/test_ferdige_setninger_4_4.py` 278 (`tekst_fra_dagsprompten`) | La egenskapstesten bruke `setning_om_skilte`, `setning_om_indeksen` og `setning_om_bedre`, og rett docstringen |
| 635 | `tests/test_retningssetningen_4_5.py` 170 og 308 | Krev at avtrykket endres når leddet endres, som testen i 385–390 gjør for `_RETNINGENE`, i stedet for å lete etter navnet i kildeteksten |
| 637 | `tests/test_ki_modell.py` 205 | En test som krever at `ki_formene._stemmer` og listene er med i `kontrollens_deler` |
| 645 | `tests/test_retningssetningen_4_5.py` 53 | Ta grunnlagene fra `PROMPTENE` (`tests/test_smaa_rettinger_8_54.py` 56) inn i `GRUNNLAGENE`, og prøv også «0 med positiv retning» |
| 581 (BL3, TH1–TH4) | `tests/` for 4.4, tabellen i `spec-4-4` 449–456 | De fem lave testfunnene som sto «til etter prøve 3». Prøve 3 er tatt (20.12) |
| 567 | Testene for reserveteksten (4.4) | Én test med `foerste_henting` og en stoppet tekst, og én som kjører hentingen og leser siden fra samme base under `tmp_path` |
| 467 | Testen for unntaket i 8.32 | Lås også streken når en annen dag er valgt, og før delen inn i designreglene §3 |
| 466 | 8.32: `parametre.terskel` mot rammen og ringen i børsometeret | En test som feiler hvis de to spriker for en annen terskel. Ingen endring i det siden viser |
| 326 | Ny test | En test som sjekker at lenkene i `docs/vurderingsmatrise.md` peker på noe som finnes, som `tests/test_readme.py` gjør for README-en |

### a2) Rettes i koden, med test

| issues.md | Fil og linje på main | Hva som må gjøres |
|---|---|---|
| 122 | `tests/test_docker.py` 1096 (`MALENE_BAK_BILDET`) | Legg `src/app.py` inn. Avtrykkene for bildene av oversikten regnes på nytt med en Rettet-linje, uten nye bilder |

## b) Føres videre, med grunn

| issues.md | Punktet | Grunnen |
|---|---|---|
| 629, 631 | `setning_om_indeksen` og `setning_om_skilte` (`src/ki_dagen.py` 208, 232–242) | Begge står i `promptens_avtrykk` (`tests/test_ki_dagen.py` 377–378), så en retting gir ny dagsversjon (E3) og en prøve med Gemma. Tas med neste versjon |
| 581 (BL2, ECH1, ECH2) | Kommentarene i `ki_dagen.py` og `reglene()` | Endrer avtrykket av fila eller prompten, som over |
| 248, 451, 588, 592 | Kontrollen for dagen og for én aksje | Endrer kontrollen, som gir ny versjon. 451 står selv «til neste promptversjon» |
| 593 | Merket og bryteren ved reserveteksten | U1–U3 i `spec-4-5` er en egen story (gruppens svar 23.12) |
| 120 | Stilen for nivå 4 | Endrer `stil.css`, som er med i avtrykket bak alle bildene. Tas i neste bilderunde |
| 601, 605 | Bildene | Venter på neste bilderunde |
| 24, 26, 28, 99, 254 | Prøver for hånd (to vinduer, 390–760 px, zoom 200 %, den ekte versjonen) | Kan ikke prøves uten å starte appen (steg 0) |
| 14, 30, 289, 571 | Drift og målinger | Trenger kveldsjobben eller rådata, som ikke røres |
| 208, 546, 547, 553, 565, 575, 583, 597, 599 | Videre arbeid | Gruppen har ført dem som videre arbeid, med et neste steg som er en ny funksjon |
| 20 | Hjelpen når installasjonen av uv feiler | Ny tekst i hjelpen må godkjennes ordrett |
| 306, 421, 422, 440 | Spørsmål der forslaget var å la det stå | Står som før |
| 220, 222, 229, 256, 261, 487, 519 | Samlepunkter fra triagene i 8.21, 8.24, 8.25, 10.10 og 2.27 (3–7 funn hver) | Ikke slått opp enkeltvis i koden. Se C5 |

## c) Trenger gruppens svar

| | Gjelder | Spørsmålet, med forslag |
|---|---|---|
| C1 | Nummeret | Hvilket nummer får storyen? *Forslag:* 8.56, med 8.55 for «Slett linja», som venter på S3–S5 |
| C2 | De tre lave om Børsometeret | De står bare på 8.55-grenen. *Forslag:* de tas med i a), etter at de er slått opp på main |
| C3 | 617, 618, 619, 621, 625 (2.28) | De står åpne også på `story-2-28-del-2`. 619 og 621 sier «i del 2 eller før PR-en». *Forslag:* de hører til 2.28 og tas ikke her |
| C4 | 563, 611, 641, 643, 647, 639 | Beslutningene punktene selv ber om: setningen etter merket (563), MERK når diffen er tom (611), ny nøkkel for en endret kontroll (641), linja i `ki_prompt.py` (643), én av de to testene av `KONTROLLAVTRYKK` (647) og Python-versjonen for `ast.unparse` (639). *Forslag for 647:* rett AK23 og behold begge. *Forslag for 639:* testen hoppes over utenfor 3.13, med en grunn |
| C5 | Samlepunktene i b) | *Forslag:* de føres videre. Alternativet er at de slås opp ett for ett og de som bare trenger en test, flyttes til a) |
| S1 | BL1 (høy), 8.55 | *Forslag i 8.55:* lukkes, fordi `samme_endring` ikke finnes på main. Står åpen til gruppen svarer (regel 25) |
| S2 | Den tomme footer-en, 8.55 | *Forslag i 8.55:* den står, og AK8 er oppfylt på main |
| S3 | BL2 (middels), 8.55 | «Angre» når kortet er slettet. *Forslag i 8.55:* kvittering over «Mine notater», med test |
| S4 | AKF3 (middels), 8.55 | Teksten i hjelpen om «Angre». *Forslag i 8.55:* legges fram ordrett før den skrives |
| S5 | Koden for «Slett linja», 8.55 | *Forslag i 8.55:* skrives på nytt fra main med testene først |
| S6 | BL3, AKF1, AKF2, AKF5, TH8, 8.55 | *Forslag i 8.55:* lukkes, fordi delene droppes |
| S7 | Linja over bransjeknappene | *Forslag i 8.55:* teksten der. Må godkjennes ordrett |
| S8 | «?» ved knappene | Fire steg i HTML. Hva `hjelp-kallene` sier i dag, er ikke slått opp |
| S9 | En aksje uten kurs i de ferdige listene | Gruppen velger N og kilden for den siste kursdagen |
| S10 | «Legg til i lista» på «Er du sikker?» | Hvilke aksjer kommer med når det ikke er plass, og hva sier siden om dem som ikke får plass? |

S1–S10 er sitert kort. Hele teksten står i spesifikasjonen for 8.55 på grenen.
S3, S4 og S1 er middels eller høy og venter på gruppen (regel 25).

## Svarene 27.12 kl. 11:34 og 12:15, og det som er bygget

*Lagt til 2026-12-27 kl. 19:28 (`date`).*

- **C1:** ja, storyen er 8.56.
- **C2:** nei, de tre om Børsometeret tas ikke med.
- **C3:** ja, 617–625 blir i 2.28.
- **C4:** ja til alle seks forslagene (svaret kl. 12:15).
- **C5:** ja, samlepunktene føres videre.
- **S1–S10:** tas ut av denne storyen og blir 8.55 senere. Tabellen over står som historikk.

Bygget med testene først, én commit per punkt:
`c97e97b3` (607), `e45c8291` (468), `e3b6eda2` (609), `c19195c8` (633),
`a2c10d5b` (635), `15d54dda` (637), `7111ee15` (645), `a1bebbf1` (567),
`84b396b8` (326), `bb90169d` (639 og 641), `431812e3` (563) og `c72598ef` (647).
643 trenger ingen endring, fordi `ki_prompt.py` ikke får linja. Punktene og a0 er
lukket i `issues.md`.

Flyttet etter oppslaget, før bygging:
- **581** til a0: alle åtte funnene ble tatt i 8.54 (`spec-8-54` 25–36, PR #256).
  Linjene om 581 i a1 og b) gjelder derfor ikke lenger.
- **466** til b): en test som feiler når rammen og tabellene spriker, feiler
  allerede med terskel 3, fordi rammen bruker antallet sjekker minus én. Da må
  koden endres, og det er en beslutning, ikke bare en test.
- **467** til b): det er ikke slått opp hva streken skal vise når en annen dag er
  valgt, så testen ville bare låst det som står nå.
- **122** til c) (C7): kommentaren over `MALENE_BAK_BILDET` i `tests/test_docker.py`
  sier at `app.py` er holdt utenfor med vilje, og at bare merket «Eksempeltall»
  er med som tekst (3.3e).

Nye spørsmål:
- **C6, 611:** forslaget snur `test_tellelinja_staar_ogsaa_naar_briefen_er_uendret`
  i `tests/test_morgensjekken_briefen.py` (ECH2, svaret 21.12 kl. 21:30). Den
  krever «uendret» og ingen MERK når en endring som ikke er godkjent, har satt
  briefen tilbake. Skal testen snus? Ikke bygget.
- **C7, 122:** skal `app.py` med i `MALENE_BAK_BILDET`? Da endres avtrykkene
  bak oversikten ved hver endring i `app.py`. *Forslag:* nei, punktet lukkes med
  grunnen fra 3.3e.


**Svarene 27.12 kl. 19:35:** C6 nei: testen snus ikke, fordi svaret 21.12 kl. 21:30 (ECH2) står, og 611 føres videre med den grunnen. C7 nei: 122 lukkes med grunnen fra 3.3e. Fila har fått nytt navn, fra `spec-lave-punkter-og-8-55-s1-s10.md` til `spec-8-56-lave-punkter.md`.

## Planen etter svaret

1. a0: punktene lukkes i `issues.md` med `[x]` og grunnen, i én commit.
2. a1 og a2: én commit per punkt, med testen først. ruff før hver commit som endrer `tests/` eller `src/` (regel 23).
3. Lokalt kjøres bare testfilene som endres, `tests/test_docker.py` og `--dokumentene`, i bakgrunnen. Hele settet kjøres av CI.
4. Det gruppen svarer på i c), føres inn her og bygges etter samme regler.
5. Push av grenen uten force, etter `git fetch`, og én PR mot main. Ingen fletting.

## Det som ikke gjøres

- Ingen ny migrering, ingen nye bilder, og ingen ny prompt- eller dagsversjon.
- Kveldsjobben, `data/`, `.env`, hovedmappa og `G74-lund-osen-jobb` røres ikke, og appen startes ikke.

## Det som ikke er slått opp

- Om hvert punkt i a1 fortsatt står på samme linje når det bygges. Linjene er fra `2df332d6`.
- Hvilke tester som hører til 567, 467 og 466, utover det punktene selv sier.
- Funnene i samlepunktene i b) (C5).
