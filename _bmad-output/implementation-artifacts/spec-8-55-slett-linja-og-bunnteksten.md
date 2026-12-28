---
title: 'Story 8.55: «Slett linja» med «Angre» i notatkortet, og bunnteksten'
type: 'feature'
created: '2026-12-22'
updated: '2026-12-28T17:05'
status: 'review'
baseline_commit: 'c57fdf08'
context:
  - '{project-root}/CLAUDE.md'
  - 'origin/story-8-44-funnene-i-den-ekte-versjonen:_bmad-output/implementation-artifacts/spec-8-44-funnene-i-den-ekte-versjonen.md'
  - '{project-root}/src/app.py'
  - '{project-root}/src/templates/_ramme.html'
---

# Story 8.55: «Slett linja» med «Angre» i notatkortet, og bunnteksten

Skrevet 22.12 kl. 21:32 (`date`) på grenen `story-8-55-slett-linja-og-bunnteksten` i worktreen `G74-lund-osen-8-55`. Grenen er laget fra `origin/main` (`46b65544`). Grunnlaget er gruppens melding 22.12 kl. 21:12 i `docs/ai-prompts/2026-12-22.md` på grenen `story-2-28-siste-boersdag`.

**Status: draft.** Bare spesifikasjonen er skrevet. Ingen kode er bygget og ingen test er skrevet. Koden bygges etter at 2.28 er ferdig (meldingen kl. 21:12). De åpne spørsmålene står nederst.

Bakgrunnen: gruppen lukket PR #218 (8.44), og grenen `story-8-44-funnene-i-den-ekte-versjonen` beholdes (`983a2c16`). To deler av den skal videre: «Slett linja» med «Angre» i notatkortet (AK4 og AK5 i 8.44) og at bunnteksten tas bort (AK8). Resten av 8.44 droppes. Spesifikasjonen for 8.44 er lest med `git show` fra grenen, som ikke er sjekket ut.

**Nummeret 8.55:**
- På `origin/main` er 8.54 den siste storyen i Epic 8 i `epics.md` (5829) og i `sprint-status.yaml` (381).
- Ingen gren heter `8-55`, og `8.55` står ikke i `_bmad-output` på main.
- Gruppen har ikke gitt noe nummer, og kan endre det.
- `git fetch` hang 22.12 kl. 21:1x, så `origin/main` er fra hentingen kl. 11:44. Grenen må få main inn før den bygges.

Storyen er ikke ført i `epics.md` eller `sprint-status.yaml` (bare spesifikasjonen, meldingen kl. 21:12).

## Storyen

Som **bruker som skriver notater** vil jeg kunne slette én linje i et notatkort, og angre det med en gang, uten å slette hele kortet.

## Akseptkriteriene

Fra spesifikasjonen for 8.44 (linje 502–530), ordrett.

**A. «Slett linja» med «Angre»** (AK4 og AK5 i 8.44)

- **AK4 «Slett linja».** Ved hver linje i et kort, også bak «Vis alle linjene
  (N)», står knappen «Slett linja» (gruppens navn), på aksjesiden, i Min liste og
  i panelet. Den sletter bare den linja: det første notatet, de andre linjene,
  «Etterpå» og «Signalet nå:» er de samme etter. En linje i et annet kort, en
  ukjent id og en linje for en annen aksje slettes ikke (400 eller tilbake uten
  sletting, som `slett_notat`). Ingen redigering: ingen rute eller knapp
  endrer teksten eller datoen.
- **AK5 Angre** som spørsmål 4 avgjør. Med forslaget: etter «Slett linja» står
  siden ved kortet med kvitteringen «Linja fra ‹ukedag dato› er slettet.»
  (forslag) og knappen «Angre», tegnet som i 8.33 (`knapp liten`). «Angre»
  setter linja tilbake med samme dato, tekst og tidspunkt, på samme plass i
  rekkefølgen. Uten skript virker begge.

AK6 i 8.44 hører til AK5 og følger med:

- **AK6 Ingen ny migrering.** `src/migrasjoner/` er ikke i diffen. De nye rutene
  står i `_RUTER_MED_BASE` og `_SKRIVERE` (`app.py` 447–494), og skriver
  bare `notatlinje` (regel 22, tillegget 08.12).

Svaret på spørsmål 4 i 8.44 (linje 1362–1373), som AK5 bygger på:

4. **Angre etter «Slett linja» (middels; AK5, AK6).** Slettingen trenger ingen
   migrering, men Angre må holde den slettede linja et sted.
   *Forslag:* webserveren holder de siste slettede linjene i minnet til Angre
   eller til appen startes på nytt, og «Angre» setter linja inn igjen med samme
   dato, tekst og tidspunkt (ny id). Etter en omstart står kvitteringen uten
   «Angre». Ingen migrering. *Alternativ a:* teksten følger med i skjemaet til
   «Angre», så den går gjennom nettleseren; ingen migrering, men ruta må godta en
   linje med tidspunktet fra skjemaet. *Alternativ b:* en ny tabell (migrering
   0018) med linjene som er slettet, så Angre overlever en omstart og beholder
   id-en. Det er videre arbeid etter beskjeden kl. 18:10, og 8.44 har da
   «Slett linja» med spørsmålet først (spørsmål 3, alternativet).
   *Svar 11.12 kl. 18:40 (gruppen, rådet anbefalte det):* forslaget: de slettede linjene holdes i minnet til Angre eller omstart, uten migrering.

**B. Bunnteksten** (AK8 i 8.44)

- **AK8 Bunnteksten er borte.** Ingen side har «Versjon 1 er ferdig.» eller
  `class="under-arbeid"`, i demoen og den ekte versjonen. `UNDER_ARBEID`,
  `UNDER_ARBEID_TEKST` og `under_arbeid` finnes ikke i `src/`, og
  `<footer class="bunnlinje">` som spørsmål 7 avgjør. Testene i `test_app.py`
  1692–1718 og `test_demo.py` 551 og 632 er snudd til å kreve at teksten ikke
  står; `_avtrykk_bak_bildet` er uten leddet.

Spørsmål 7 i 8.44 (linje 1384–1389):

7. **`<footer>` (lav; AK8).** *Forslag:* hele `<footer class="bunnlinje">` og
   stilen tas bort, og `test_utseende.py` 458 sjekker bare `</header>` <
   `<main>`; luften nederst på siden måles i bildene. *Alternativ:* `<footer>`
   står tom.
   *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).

## Det som er slått opp på `origin/main` (`46b65544`)

- **Bunnteksten er alt tatt bort, i story 8.49.**
  - `src/app.py` 619–621: «Story 8.49 (gruppens svar 14.12 kl. 01:50, steg 2): linja nederst paa alle sidene, «Versjon 1 er ferdig.» (8.0c og 3.3k), er tatt bort, med UNDER_ARBEID og UNDER_ARBEID_TEKST.»
  - `src/templates/_ramme.html` 132–134 har en tom `<footer class="bunnlinje"></footer>` med kommentaren «footer-en står tom og gir luften under siden som før».
  - `footer.bunnlinje` står i `src/static/stil.css` 176.
  - `git grep` på `UNDER_ARBEID`, `under-arbeid` og «Versjon 1 er ferdig» i `src/` finner bare kommentaren i `app.py`. Det som gjenstår av AK8, er bare footer-en etter spørsmål 7 (spørsmål S2).
- **«Slett linja» finnes ikke.** `git grep` på «Slett linja», `slett_linje` og `notat/linje/slett` i `src/` finner ingenting.
  - Linjene står i tabellen `notatlinje` (`0017_notatlinje.sql`).
  - Triggeren `notat_slett_linjene` (0017, 77) sletter linjene når hele kortet slettes.
- **`samme_endring`, der BL1 er, finnes ikke på main.** Den kom med andre deler av 8.44 (`src/app.py` 1621 på grenen), som droppes.

## Funnene fra gjennomgangen 14.12 som gjelder delene

Fra «Gjennomgangen 14.12 (fire roller, `c11b55ce..6f7dec16`)» i spesifikasjonen for 8.44 (linje 2418–2520). Funnene er sitert ordrett og står åpne til gruppen har svart (regel 25).

**BL1 (høy)**, linje 2467:

- **BL1 (høy):** `samme_endring` i `src/app.py` (linje 1621 på grenen) leser
  `rad.under` for hver rad i `viste_rader`. Med sortering er `viste_rader`
  den sorterte lista, som kan ha en `RadUtenData` (en aksje som venter, eller
  uten kurs) uten `under`, og siden gir 500 når forrige børsdag er valgt i
  «Sammenlign med». *Forslag:* `getattr(rad, "under", None) is not None` i
  stedet for `rad.under is not None`, med en test: Min liste sortert, en
  aksje som venter på henting, og forrige børsdag i «Sammenlign med», som
  svarer 200 og har linja over tabellen bare når den gjelder.

**BL2 = AKF4 = TH1 (middels)**, linje 2475:

- **BL2 = AKF4 = TH1 (middels):** når kortet er slettet etter «Slett linja»,
  gir «Angre» ingen melding, fordi kvitteringen bare står i kortet.
  *Forslag:* den godkjente teksten «Linja kunne ikke settes tilbake.» står i
  en kvittering over «Mine notater» når kortet er borte, med en test.
  *Alternativ:* H1 gjelder bare en aksje som er tatt ut, og det føres som
  avvik.

**AKF3 (middels)**, linje 2493:

- **AKF3 (middels):** `docs/hjelp.md` 182 «Kursene ble ikke hentet den
  kvelden fordi det var før appen begynte å hente, før aksjen kom med i
  lista, eller en kveld uten henting.» og 234 ««Angre» virker bare til appen
  startes på nytt.» Ordlyden er ikke bekreftet. Venter på svar.

**De lave som gjelder «Slett linja» og «Angre»** (ECH4 og AKF8, linje 2511–2518):

- **ECH4:** «Angre» etter en omstart, eller fra en gammel side for en aksje
  som er tatt ut, gir ingen melding. *Forslag:* den godkjente teksten «Linja
  kunne ikke settes tilbake.» også når nøkkelen ikke er kjent og ikke
  nettopp er angret.
- **AKF8:** hjelpen og README-en følger M2, H1, ECH6 og ECH7 med BL3 og BL5
  over, og for H1 i `docs/hjelp.md` 242, etter «… eller legge til en
  linje.»: *Forslag:* «Du kan heller ikke slette en linje.»

Svaret 13.12 kl. 13:02 i 8.44 (linje 2599–2600), som gjaldt gjennomgangen på `c11b55ce`:

- **H1 (BL1, ECH3):** «Slett linja» skjules der «Legg til» er skjult. Feiler «Angre» likevel, vises «Linja kunne ikke settes tilbake.» (godkjent tekst).
- **H2 (ECH1):** `slettet=` tas bort i `_her()` som `lagret=`, med en test for to slettinger.

BL3, AKF1, AKF2, AKF5 og TH8 (middels) gjelder hjelpen til omvisningen, `docs/hjelp.md` 174 og 182, FR-101–106, FR-208 og målingene i omvisningen. Det er deler av 8.44 som droppes, så de er ikke tatt med her (spørsmål S6).

## Spørsmål til gruppen

1. **S1, BL1 (høy).** `samme_endring` finnes ikke på main, så feilen følger ikke med når bare de to delene tas videre. *Forslag:* BL1 lukkes for 8.55 med den grunnen. Den står åpen til gruppen har svart (regel 25).
2. **S2, AK8.** Bunnteksten er alt tatt bort i 8.49, men den tomme footer-en står igjen. *Forslag:* footer-en står, fordi 8.49 lar den gi luften under siden. Da er AK8 oppfylt på main og tas ut av 8.55. *Alternativ:* den tas bort med stilen, som spørsmål 7 i 8.44 foreslo.
3. **S3, BL2 (middels).** «Angre» etter at hele kortet er slettet, gir ingen melding. *Forslag* (fra gjennomgangen): «Linja kunne ikke settes tilbake.» står i en kvittering over «Mine notater» når kortet er borte, med en test. *Alternativ:* føres som avvik.
4. **S4, AKF3 (middels).** Teksten i hjelpen om «Angre». I 8.44 var den ««Angre» virker bare til appen startes på nytt.», og ordlyden er ikke bekreftet. Den står ikke i `docs/hjelp.md` på main. *Forslag:* teksten legges fram ordrett før den skrives, sammen med AKF8 («Du kan heller ikke slette en linje.») og ECH4.
5. **S5, koden.** Koden for «Slett linja» og «Angre» finnes på 8.44-grenen. *Forslag:* den skrives på nytt fra main med testene først, og grenen brukes bare som kilde. Grunnen er at 8.44 har endringer i de samme filene som droppes (94 filer).
6. **S6.** Kan BL3, AKF1, AKF2, AKF5 og TH8 lukkes med grunnen at delene de gjelder, droppes?

Spørsmål S7–S9 kom med gruppens melding 23.12 kl. 11:43. De gjelder de ferdige listene i Min liste, ikke notatkortet.

7. **S7, bransjeknappene.** Knappene under «Start fra en ferdig liste» (`src/templates/_egne.html` 152–160) ser ut som filtre, men hver av dem leder til «Er du sikker?» (`src/templates/ferdig_liste.html`), og der bytter «Bytt hele lista» ut hele lista. *Forslag:* én linje over knappene: «Hver knapp bytter hele lista med de mest omsatte aksjene i bransjen, opptil 18. Du får se endringen og svare før noe skjer.» Slått opp: taket er `valg.TAK` (`ferdige_lister.py` 617–619 og 712), og «Avbryt» og «Bytt hele lista» står i `ferdig_liste.html` 32–33.
8. **S8, «?» ved knappene.** Ved knappene står i dag `hjelpeknapp("hjelp-kallene", "Hjelp: kallene og de ferdige listene")` (`_egne.html` 142 og 150). *Forslag:* en nummerert forklaring i fire steg, laget i HTML og ikke som bilde:
   1. Trykk bransjen.
   2. «Er du sikker?» viser hva som kommer inn og hva som fjernes.
   3. Velg «Bytt hele lista» eller «Avbryt».
   4. Byttet skjer ved neste henting etter kl. 22.

   Hva «hjelp-kallene» sier i dag, er ikke slått opp.
9. **S9, 2020 Bulkers i Shipping-lista.** Gruppen ser 2020 som «kommer inn» i Shipping-lista, men aksjen har ikke hatt kurs siden 17.12 (byttet til AHTS 10.12). Slått opp i `ferdige_lister.py` på main:
   - `BRANSJE` har fortsatt `"2020": "Shipping"` (linje 37), og `"AHTS": "Energi"` (linje 53).
   - En aksje appen ikke følger og aldri har fulgt, kommer med fra den siste målingen i `omsetning` (2.13), når den står i `boersliste` og målingen har et tall (`_radene`, 724–732). Bransjen er den faste i `BRANSJE` (`fast_bransje`, 741). Ingenting i spørringen ser på når aksjen sist hadde kurs, så en måling fra før byttet holder den i lista så lenge koden står i `boersliste`.
   - En aksje appen følger eller har fulgt, regnes av kursene i basen. Vinduet går tre måneder bakover fra den siste dagen med kurser for noen aksje i basen (`_aksjene_i_lista`, 638–646), ikke fra aksjens egen siste dag. En aksje som stoppet 17.12, har da fortsatt kurser i vinduet og får en median (671–674).
   - Basen i hovedmappa følger ikke 2020, så der kommer den med fra målingen i `omsetning`. Basen i (19) følger 2020 og har vurdering 18.12 med grunnen `kurs_ikke_fra_dagen` (lest med `mode=ro` 23.12, se dagsfila for 23.12).

   *Forslag:* en aksje uten kurs de siste N børsdagene tas ikke med i de ferdige listene, heller ikke i «De 18 mest omsatte». Gruppen velger N. For en aksje appen ikke følger, har basen ingen kurser, så regelen trenger en kilde for den siste kursdagen. Det kan være datoen i målingen (`omsetning.maalt`) eller at koden er borte fra `boersliste`. Den kilden er ikke valgt.
10. **S10, korte lister i små bransjer** (gruppens melding 23.12 kl. 11:59). Gruppen ser Telekom 2, Konsum 4, Eiendom 7 og Kraft 9 i appen. «Bytt hele lista» kan da gjøre en liste på 15 om til 2. Slått opp i koden på main:
    - `BRANSJE` i `ferdige_lister.py` har 298 aksjer, talt med `ast` uten å importere fila. Per bransje: Telekom 2, Konsum 4, Eiendom 8, Kraft 10, Forbruk 15, Materialer 17, Sjømat 20, Helse 21, Shipping 27, Teknologi 32, Industri 34, Finans 50 og Energi 58.
    - En ferdig liste har bare de aksjene i bransjen som har en median, enten fra kursene eller fra den siste målingen (`_radene`), og høyst `valg.TAK` = 18 (`valg.py` 34, `ferdige_lister.py` 712). Derfor kan appen vise færre enn `BRANSJE` har, som Eiendom 7 av 8 og Kraft 9 av 10. Hvilke aksjer som mangler en måling, er ikke slått opp i basen.
    - «Er du sikker?» har i dag bare «Avbryt» og «Bytt hele lista» (`ferdig_liste.html` 32–33).

    *Forslag:* «Er du sikker?» får også «Legg til i lista». Den legger bransjens aksjer til lista du har, opptil taket på 18. Åpent: hvilke av bransjens aksjer som kommer med når det ikke er plass til alle (de mest omsatte først?), og hva siden sier om dem som ikke fikk plass.

## Det som ikke gjøres

- Ingen ny migrering (AK6 i 8.44).
- Ingen redigering av en linje (AK4).
- Ingen nye bilder før gruppen har svart.
- Avtrykkene i `tests/test_docker.py` regnes på nytt når koden bygges, hvis filene bak bildene endres.

## Det som ikke er slått opp

- Koden og testene for «Slett linja» på 8.44-grenen. Bare spesifikasjonen er lest.
- Om `docs/hjelp.md` på main nevner sletting av linjer.
- S8: hva `hjelp-kallene` sier i dag.
- S9: at 2020 ikke har hatt kurs siden 17.12, og at koden ble byttet til AHTS 10.12. Det er gruppens opplysning. Basen i (19) viser bare at 2020 hadde grunnen `kurs_ikke_fra_dagen` 18.12. Om 2020 fortsatt står i `boersliste` i hovedmappa, og datoen for den siste målingen i `omsetning`, er ikke slått opp.

## Gjennomgangen mot main 28.12

*Lagt til 2026-12-28 kl. 12:14 (`date`), etter gruppens melding 28.12 kl. 12:10.* Fila er hentet uendret med `git show` fra `story-8-55-slett-linja-og-bunnteksten` (`1b8e7d77`) til grenen `story-8-55-s1-s10`, laget fra `origin/main` (`c57fdf08`). Teksten over er historikk. Linjene under er slått opp på `c57fdf08`. Ingen kode og ingen tester er skrevet, og basene er ikke lest.

| ID | Grad | Gjelder | Fortsatt? | Forslag |
|---|---|---|---|---|
| S1 | høy | BL1: `samme_endring` gir 500 i Min liste | Nei. `samme_endring` finnes ikke på main. Den nærmeste koden, `app.py` 1551–1553, går gjennom `skilte_seg_ut` og `oevrige`, ikke den sorterte lista med `RadUtenData` | Lukkes. Gruppen må svare (regel 25) |
| S2 | lav | Den tomme footer-en | Nei. AK8 er oppfylt i 8.49, og `test_app.py` 1710 og `test_ki_grunnen_8_49.py` krever footer-en | Den står, og B tas ut av storyen |
| S3 | middels | BL2: «Angre» uten melding når kortet er slettet | Ja, når «Slett linja» bygges | «Linja kunne ikke settes tilbake.» i en kvittering over «Mine notater», med test. Gruppen må svare (regel 25) |
| S4 | middels | AKF3: hjelpen om «Slett linja» og «Angre» | Ja. `docs/hjelp.md` 238 sier i dag «en linje kan ikke slettes for seg», som blir feil | Tekstene H-a og H-b under. Gruppen må svare (regel 25) |
| S5 | ikke satt | Hvordan koden lages | Ja. Verken «Slett linja» eller «Angre» for en linje finnes på main | Skrives på nytt fra main med testene først, og 8.44-grenen er bare kilde |
| S6 | middels (alle fem) | BL3, AKF1, AKF2, AKF5 og TH8 | Nei for 8.55. De gjelder tekst, krav og målinger fra 8.44, som ble lukket | Lukkes. Gruppen må svare (regel 25) |
| S7 | ikke satt, forslag lav | Linja over bransjeknappene | Ja. `_egne.html` 152–160 har ingen forklaring som vises | Teksten L under |
| S8 | ikke satt, forslag lav | Stegene bak «?» | Ja. «?» forklarer kallene og har én setning om de ferdige listene (`hjelpetekster.py` 951–957) | Stegene T1–T4 under erstatter setningen |
| S9 | ikke satt, forslag lav | 2020 i Shipping-lista | Trolig løst av 2.29 (se under) | Ingen ny regel, så N trengs ikke |
| S10 | ikke satt, forslag lav | «Legg til i lista» | Ja. `ferdig_liste.html` 31–33 har bare «Avbryt» og «Bytt hele lista» | Bygges med reglene under |

### Tekstene som må godkjennes ordrett

**H-a** (`docs/hjelp.md` 238). Gammel: «Det første notatet og linjene kan ikke endres, og en linje kan ikke slettes for seg. Skriver du feil, legger du til en ny linje.» Ny: «Det første notatet og linjene kan ikke endres. «Slett linja» tar bort én linje, og «Angre» setter den tilbake. «Angre» virker bare til appen startes på nytt.»

**H-b** (`docs/hjelp.md` 246). Gammel: «… men du kan ikke skrive et nytt notat eller legge til en linje.» Ny: «… men du kan ikke skrive et nytt notat, legge til en linje eller slette en linje.» Den erstatter AKF8. ECH4 (lav): «Linja kunne ikke settes tilbake.» vises også etter en omstart.

**L** (S7), over knappene: «Hver knapp er en ferdig liste med opptil 18 aksjer, de mest omsatte på børsen eller i bransjen. Du ser endringen og svarer før noe skjer.» Den første teksten i S7 sa at knappen bytter hele lista. Det stemmer ikke lenger med «Legg til i lista», og «i bransjen» passer ikke for «De 18 mest omsatte». Tallet regnes av `valg.TAK`.

**T1–T4** (S8), en nummerert liste i HTML:

1. «Trykk på en liste.»
2. ««Er du sikker?» viser hvilke aksjer som kommer inn, blir stående og fjernes.»
3. «Velg «Bytt hele lista», «Legg til i lista» eller «Avbryt».»
4. «Endringen skjer ved neste henting etter kl. 22 på en børsdag.»

Steg 3 er uten «Legg til i lista» hvis svaret på S10 er nei. En henting før kl. 22 for forrige børsdag tar ikke ønskene i bruk (`fetch_prices.py` 2225), så «etter kl. 22» i steg 4 må stå.

### S9: hva 2.29 løste

- Story 2.29 (PR #253) henter lista over Oslo Børs på nytt en dag børsen er stengt, når den nyeste er eldre enn 6 dager. `les_boerslista` (`valg.py` 530–537) tømmer tabellen først, så en kode som er borte fra børsen, er også borte fra `boersliste`.
- Begge spørringene i `ferdige_lister.py` krever at koden står i `boersliste` (`_radene` og `_aksjene_i_lista`). 2020 faller derfor ut av de ferdige listene når en liste uten 2020 er lest inn.
- Ikke slått opp: om gruppens app har lest inn en ny liste etter 10.12, og om EODHDs liste er uten 2020. Basen og `data/` røres ikke av dette vinduet. Gruppen kan se det i appen: står 2020 fortsatt i Shipping-lista, er S9 ikke løst.
- *Alternativ:* N = 5 børsdager, bare for aksjene i lista nå. En aksje som er tatt ut, slutter å få kurser fordi appen ikke henter den, så regelen ville tatt den ut av de ferdige listene på feil grunnlag. For aksjer appen aldri har fulgt, finnes ingen siste kursdag i basen, så N kan ikke brukes der.

### S10: reglene for «Legg til i lista»

- Bare for bransjelistene, ikke «De 18 mest omsatte».
- Aksjene i bransjelista som ikke følges eller venter, legges til med de mest omsatte først, til lista har 18. Plassene regnes etter ønskene som venter (`Valglager.antall`).
- Ingen aksje fjernes, og ønskene som venter, blir stående. «Bytt hele lista» sletter dem, som i dag.
- Ingen stjerne i Min liste, som for «Bytt hele lista».
- Er lista full, eller følges alle i bransjen alt, står ikke knappen.
- Teksten over knappene, som må godkjennes ordrett: ««Legg til i lista» beholder aksjene du har, og legger til 3: ‹navn›, ‹navn› og ‹navn›.» Får ikke alle plass, kommer også: «4 får ikke plass, fordi appen følger høyst 18.» Tallene er eksempler.

### Spørsmålene som venter

1. **S1 og S6:** kan BL1 (høy) og BL3, AKF1, AKF2, AKF5 og TH8 (middels) lukkes?
2. **S3:** kvitteringen over «Mine notater», eller føres det som avvik?
3. **S4:** godkjennes H-a og H-b?
4. **S7 og S8:** godkjennes L og T1–T4?
5. **S9:** ingen ny regel, eller N = 5 for aksjene i lista nå?
6. **S10:** skal «Legg til i lista» bygges med reglene og teksten over?
7. **De tre lave om Børsometeret** (under): med i 8.55, eller bare føres i `issues.md` på denne grenen? *Forslag:* bare føres.

S2 og S5 bygges som foreslått hvis gruppen ikke sier noe annet.

Tre lave punkter om Børsometeret fra 23.12 («N av 3» i lave ruter, «lavt» i volumforholdet og «Rammen») står bare i `issues.md` på den gamle grenen (`1b8e7d77`). Svaret 23.12 kl. 12:56 sa at teksten om «Rammen» godkjennes i gjennomgangen av 8.55, og svaret 27.12 på C2 i 8.56 var nei til å ta dem med der.

## Svarene 28.12 kl. 12:20

*Lagt til 2026-12-28 kl. 12:17 (`date`).*

1. **S1 og S6:** lukkes, fordi koden og delene de gjelder, ikke finnes på main.
2. **S3:** ja til kvitteringen «Linja kunne ikke settes tilbake.» over «Mine notater» når kortet er borte, med test.
3. **S4:** H-a og H-b er godkjent.
4. **S7:** L er godkjent. **S8** venter: teksten vises på nytt. Steg 3 er uten «Legg til i lista», fordi S10 ikke bygges nå.
5. **S9:** lukkes uten ny regel, med 2.29 som grunn.
6. **S10:** føres videre i `issues.md` som en egen story senere.
7. **De tre lave om Børsometeret:** føres bare i `issues.md`.

S2 og S5 som foreslått: footer-en står, og koden skrives på nytt fra main med testene først. Det som bygges nå, er S3, S4, S5 og S7.

## Gjennomgangen av koden 28.12, fire roller

*Lagt til 2026-12-28 kl. 14:51 (`date`). Blind (BL), grensetilfeller (ECH), akseptkriterier (AKF) og tester (TH), på `462d8806`. TH er kjørt på nytt mot `876ff1a2`.*

Ingen høye. Fem middels venter på gruppen (regel 25), og ingenting av dem er rettet.

| ID | Grad | Hva | Forslag |
|---|---|---|---|
| ECH1 | middels | Slett linja, «Angre», og slett den samme linja igjen. «Angre» fra en gammel fane eller etter Tilbake gjør da ingenting, og siden sier ingenting. Det samme skjer når linja er satt tilbake og hele kortet så er slettet | Står linja ikke i kortet, brukes den nyeste slettingen av samme linje. Finnes den ikke, står «Linja kunne ikke settes tilbake.» |
| TH1 | middels | `test_en_aksje_som_er_tatt_ut` ser bare på aksjesiden, ikke på Min liste og panelet | Test på alle tre stedene |
| TH2 | middels | Ingen test for «Angre» når id-en til linja er tatt i bruk av en ny linje | Test i ruta og i `test_porten` |
| TH3 | middels | Ingen test for at `vis` og `fra` på aksjesiden følger med gjennom «Slett linja» og «Angre» | Test med en periode og `fra=/min-liste` |
| TH4 | middels | Ingen test for kvitteringen i panelet på siden for en annen aksje | Test med `tilbake=/aksje/<en annen>` |
| BL1 og ECH6 | lav | En side med `slettet=` venter på låsen mens basen skrives, målt til 5 s når basen er opptatt | Les minnet uten låsen |
| BL2 og ECH4 | lav | «Angre» med en ukjent nøkkel tar en av de 50 plassene | Ikke lagre feilmeldingene i minnet |
| BL3 og ECH3 | lav | «Angre» for en aksje som er tatt ut, er brukt opp også når aksjen kommer inn igjen | Prøv på nytt når linja finnes i minnet |
| BL4 og ECH2 | lav | En gammel adresse viser «Angre» i et nytt kort, der det ikke kan virke | Vis kvitteringen bare i kortet linja sto i |
| ECH5 | lav | Er «Notater» slått av i en annen fane, slettes linja uten kvittering | Ikke slett når bryteren er av |
| AKF2 | lav | Knappene er 14 px skrift uten 32 px minstehøyde, ikke `knapp liten` som AK5 sier | 32 px minstehøyde |
| AKF3 | lav | Kvitteringen «Linja fra ‹ukedag dato› er slettet.» og navnet for skjermleseren er ikke vist til gruppen for godkjenning | Gruppen godkjenner tekstene |
| TH5–TH12 | lav | Mindre hull i testene: meldingen for en annen aksje, ankeret, navnet på knappen, `role="status"` og året, basefeil i `_har_kort`, samtidige trykk, lageret, og S7 uten bransjelister | Egne tester |

Rettet i dokumentene: AKF4 og AKF5 (FR-208 og FR-412 i PRD-en, `876ff1a2`). Avvik og grenser som føres her:

- **AKF1:** etter en omstart står ingen kvittering når siden lastes på nytt, mens AK5 sier at den står uten «Angre». Et trykk på «Angre» på en gammel side gir «Linja kunne ikke settes tilbake.».
- **AKF6:** appen husker de 50 siste. Er en linje eldre enn det, virker «Angre» ikke, og siden sier det.

## Svarene 28.12 kl. 14:58

*Lagt til 2026-12-28 kl. 15:33 (`date`).*

1. **ECH1:** ja, som foreslått. Rettet: står linja ikke i kortet, bruker «Angre» den nyeste slettingen av den samme linja, også når linja har fått en ny id. Finnes ingen, står «Linja kunne ikke settes tilbake.»
2. **TH1–TH4:** testene er skrevet.
3. **BL1–BL4:** rettet. En side med `slettet=` leser minnet uten låsen. Bare den siste meldingen for en ukjent nøkkel huskes, og den tar ingen av de 50 plassene. «Angre» kan prøves på nytt når aksjen er tatt inn igjen. Kvitteringen står bare i kortet linja sto i.
4. **Tekstene:** kvitteringen «Linja fra ‹ukedag dato› er slettet.» og navnet på knappen for skjermleseren er godkjent (AKF3).
5. **S8:** godkjent og bygget, som en nummerert liste i vinduet bak «?». Klokkeslettet i steg 4 regnes av `TIDSGRENSE`.

S10 bygges som story 8.58 av vindu A. ECH5, AKF2 og TH5–TH12 (lave) står i `issues.md`.

## Rettingen av steg 21, 28.12 kl. 16:48

*Lagt til 2026-12-28 kl. 17:05 (`date`).* `--dokumentene` viste at ringen rundt «Mine notater» i steg 21 gikk 16 px under boksen ved 1920 × 1080, fordi «Slett linja» sto på en egen rad under hver linje. Testen består på `3be9a348`, prøvd i en detached kopi. Gruppen svarte ja til å flytte knappen til raden med datoen, med bare CSS. Kortet er nå like høyt som på main. Rutenettet gjelder bare linjene i kortet, fordi boksen i steg 21 også har en `.notatlinje`.
