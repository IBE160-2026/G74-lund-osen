---
title: 'Story 8.37: Ombyggingen av notatene'
type: 'feature'
created: '2026-12-07'
updated: '2026-12-08T22:49'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '947eaed5'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-21-egne-notater-paa-aksjesiden.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-24-notatene-to-ting.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-27-mine-notater-i-panel.md'
  - '{project-root}/docs/ux-logg.md'
  - '{project-root}/docs/brukertest.md'
---

Skrevet 07.12 kl. 08:48 (`date`) etter instruksjonen kl. 00:44 og gruppens svar
kl. 00:48 i `docs/ai-prompts/2026-12-07.md`. Spesifikasjonen er første commit
på grenen `story-8-37-ombyggingen-av-notatene`, som står på `947eaed5`.
**Ingenting er bygget:** ingen kode, ingen tester og ingen migrasjonsfil.
Instruksjonen sier at arbeidet stopper etter spesifikasjonen med spørsmålene
til gruppen, og at det bygges først når de er besvart. Numrene 8.34, 8.35 og
8.36 er i bruk på andre grener, så storyen har 8.37.

*Lagt til 2026-12-07 (gruppens svar kl. 10:49, rådet anbefalte alle):*
spørsmålene 1–21 er besvart, og hvert svar står ved spørsmålet. Storyen er
delt i 8.37a, 8.37b og 8.37c, se «Delene etter svaret» nederst i «Spørsmål
til gruppen». 8.37a bygges først. Ett spørsmål er nytt og åpent: spørsmål 22,
om omvisningen, som hører til 8.37c.

*Rettet 2026-12-08 (gjennomgangen av 8.37b, ført kl. 14:43):* linjenumrene til
`src/migrering.py` i «Migreringen» er rettet, punkt 2 der har fått tilfellene
testbasen nå dekker, og «8.37b: det som ble gjort» er rettet der gjennomgangen
endret koden: regelen `notat_endres_ikke`, tallene fra testbasen og verdien
i adressen etter lagring. Funnene, utfallet og fem nye spørsmål (37–41) står
nederst, i «Gjennomgangen av 8.37b (08.12)» og «Nye spørsmål etter 8.37b».

*Lagt til 2026-12-08 (gruppens svar kl. 15:27, ført kl. 15:40):* spørsmål 29 og
37–41 er besvart, og hvert svar står ved spørsmålet. Spørsmål 37 (en dobbel
post) og 38 (rekkefølgen på linjene) er bygget etter svaret, og ingen funn på
middels eller høyt står åpne etter gjennomgangen av 8.37b.

Bakgrunnen er U145 og U146 i `docs/ux-logg.md`, fra brukertest 2 05.12:
testpersonen forsto ikke tenkt kjøp og tenkt salg og så ikke verdien i det,
og det var ikke tydelig at notatet måtte lagres med knappen.

## Storyen

Som **bruker som skriver ned hva jeg tenker om en aksje** vil jeg ha ett kort
per aksje der jeg kan legge til en linje senere, og se signalet den dagen jeg
skrev og signalet nå, så jeg kan komme tilbake og se hva som skjedde etterpå,
uten knapper jeg ikke forstår.

Gruppens ord 03.12: «legge inn aksje, skrive noe tekst og så velge knapp».

## Det gruppen har avgjort

Alt i denne delen står i instruksjonen kl. 00:44 eller svaret kl. 00:48.
Der de to spriker, gjelder svaret kl. 00:48.

| Nr. | Avgjørelsen | Kilden i instruksjonen |
|---|---|---|
| G1 | Tenkt kjøp og tenkt salg fjernes helt: knappene, «Etterpå» for kjøpet og varselet om et åpent kjøp når en aksje fjernes. Notatet med fritekst og «Etterpå» for aksjen og hovedindeksen blir. | gruppens svar 05.12 kl. 15:54 |
| G2 | Ved skrivefeltet, i notatpanelet og på aksjesiden, står «Lagre notatet» og «Lagre og følg med». «Følg med» setter stjerne på aksjen i Min liste, og det trengs ingen nye data. Det må være tydelig at notatet lagres med knappen (U146). | gruppens svar 03.12 kl. 22:38–22:41, med endringene 05.12 |
| G3 | Notatene på samme aksje samles i ett kort. En knapp legger til en ny linje med dato. Den første teksten står uendret. Det trengs en ny tabell og en migrering. | samme |
| G4 | Knappen heter «Legg til», ikke «Tilføy». | gruppens svar 07.12 kl. 00:48 |
| G5 | «Etterpå» regnes fra det første notatet, og hver linje som er lagt til, viser datoen sin. | gruppens svar 05.12 kl. 23:24 |
| G6 | Hver linje viser signalet den dagen den ble skrevet: retningen, T/B/I og «x av 3», med de samme merkene som ellers. Ingen nye data lagres; signalet hentes fra vurderingene for datoen. | gruppens svar kl. 23:27 |
| G7 | Nederst i kortet står «Signalet nå:», ikke «Siste børsdag». | gruppens svar 07.12 kl. 00:48 |
| G8 | Kortet viser signalet notatdagen og siste børsdag, og én setning sier hvorfor. | gruppens svar 05.12 kl. 15:52 |
| G9 | «Slett» spør først, som i dag, og sletter notatet med tilleggene. | instruksjonen kl. 00:44 |
| G10 | Omvisningens steg «Mine notater» åpner panelet, ringen går rundt panelet, og panelet lukkes når man går videre. Teksten: «Mine notater: Trykk her for å åpne notatene dine i kanten av siden, uansett hvor du er i appen. Der ser du alle notatene, og kan skrive et nytt. Notatene lagres bare på denne maskinen.» | gruppens funn kl. 23:28 og svar kl. 23:30 |
| G11 | Omvisningens steg om notatene på aksjesiden: «Skriv ned hva du tenker om aksjen. Kom tilbake senere, så ser du hva som skjedde etterpå.» | gruppens svar 07.12 kl. 00:48 |
| G12 | Teksten under «Notater» i Innstillinger rettes, så den ikke nevner tenkt kjøp eller salg. | svaret kl. 23:36 |
| G13 | Migreringen når den ekte basen først når gruppen starter den ekte versjonen på nytt, og gruppen får beskjed før det, så de tar en kopi av basen først. | steg 3 i instruksjonen. Se punkt 12 under «Det som er slått opp» og spørsmål 4: koden gjør noe annet. |

Rådet anbefalte svarene, står det i instruksjonen. Datoen for svarene
kl. 23:27, 23:28, 23:30 og 23:36 står ikke i instruksjonen; de står etter
svaret 05.12 kl. 23:24.

*Rettet 2026-12-08 (story 8.37c, beskjeden 08.12 kl. 16:15):* G10 og G11 er erstattet av den nye omvisningen i sju deler, steg 20 og 26
i `spec-8-37c-omvisningen.md`. Tekstene i G10 og G11 gjelder ikke lenger.

**Bildet `notatkort-forslag.png` (A) er ikke funnet.** Instruksjonen viser til
det for G6. Det ligger ikke i scratchpad, og `git ls-files` har ingen fil med
«notatkort» eller «forslag» i navnet utenom spesifikasjoner og en test for
designforslaget. Oppsettet under følger derfor bare teksten i instruksjonen,
og ingenting her beskriver bildet (regel 11). Se spørsmål 19.

## Det som er slått opp

Slått opp 07.12 på `947eaed5`, før noe ble skrevet (regel 3). Den ekte basen
`data/db/ose.db` er ikke lest.

1. **Tabellene** står i `src/migrasjoner/0012_notat.sql`. `notat` (linje 13):
   `id`, `symbol`, `dato`, `tekst` (1–280 tegn) og `laget`, med indeksen
   `notat_symbol` (linje 24) og to triggere som avviser et symbol utenfor
   `aksje` (linje 26 og 33). `tenkt_kjoep` (linje 50): én rad per notat
   (`notat` er `UNIQUE`), med kjøpet, salget og sjekkene ved trykket, indeksen
   `tenkt_kjoep_ett_aapent` (linje 71) og to triggere som krever et notat for
   samme aksje (linje 74 og 81). Triggeren `notat_slett_tenkt_kjoep`
   (linje 89) sletter kjøpet når notatet slettes. `notatvalg` (linje 99) har
   bryteren «Notater».
2. **Siste migrasjon er `0016_eksdato.sql`.** Ingen gren, lokal eller på
   origin, har en fil med nummer 0017 eller høyere (sjekket med
   `git ls-tree` for alle grenene 07.12 kl. 08:44). Neste ledige nummer er
   **0017**.
3. **Porten og lageret.** `src/notater.py`: `Notat` (linje 28–34),
   `Notatlager` med `notater`, `skriv` og `slett` (linje 37–50), `rens` med
   grensen `MAKS_TEGN = 280` (linje 21 og 53–65), `MinneNotatlager`
   (linje 73–100), og fra linje 103 `TenktKjoep` og `kontroller_sjekker`.
   `SqliteNotatlager` står i `src/lagring_sqlite.py` linje 951–1047, med
   `alle_notater`, `kjoepene`, `noter_kjoep` og `noter_salg` fra linje 999.
   Et notat kan slettes, men ikke endres.
4. **«Etterpå»** står i `src/etterpaa.py`: `bygg_etterpaa` (linje 69–104) gir
   endringen i aksjen og hovedindeksen fra notatdagen til siste dag med kurs,
   og signalet som er lagret for de to dagene (`paa_dagen` og `paa_siste`),
   lest med `_dag` fra `historikk.py` og aldri regnet (AD-7). Fra linje 107
   står `Handelen` og `bygg_handelen` for det tenkte kjøpet.
5. **Rutene** i `src/app.py`: `_notatpanelet` (linje 1700–1738),
   `POST /notat` (1741–1763), `_notatene` (1766–1795), `_kan_kjoepe`
   (1798–1804), `_Notatet` (1807–1824), `_alle_notatene` (1827–1893),
   `POST /aksje/<symbol>/notat` (1967–1983), `…/notat/slett` (1986–2025),
   `_sjekkene_paa_siden`, `_sluttkursen_etter` og `_handelen` (2028–2097),
   `…/notat/kjoep` (2100–2106) og `…/notat/salg` (2109–2113). Rutene som
   skriver, står i `_SKRIVERE` (linje 430–432).
6. **Varselet om et åpent kjøp når en aksje fjernes** står fire steder:
   `fjern_egen` i `src/app.py` (linje 2958–2967) viser
   `bekreft_fjern.html` (teksten på linje 12 der), `_aapne_kjoep`
   (linje 2975–2995), kontekstprosessoren `_aapne_tenkte_kjoep`
   (linje 3010–3014), `ferdig_liste.html` linje 22–23 og `folg.html`
   linje 29.
7. **Malene.** `_notat.html` viser ett notat: dagen og teksten (linje 35–36),
   «Etterpå» med aksjen, hovedindeksen og signalet de to dagene
   (linje 37–47), det tenkte kjøpet (linje 48–71) og knappene «Noter et
   tenkt kjøp», «Noter et tenkt salg» og «Slett» (linje 72–82).
   `aksje.html` linje 506–552 har delen «Mine notater» med ingressen
   (linje 517), skjemaet med «Lagre notatet» (linje 526–533), de to nyeste
   notatene og «Vis alle (N)». `index.html` linje 409–426 har alle notatene
   nederst i Min liste. `_notatpanel.html` har de to skjemaene i panelet, på
   aksjesiden (linje 30–38) og med valg av aksje (linje 41–53), begge med
   «Lagre notatet». `bekreft_slett_notat.html` spør «Slett notatet?» og sier
   om et tenkt kjøp slettes også. Signalet vises med makroene
   `retningspille`, `brikker` og `styrke` fra `_brikker.html`
   (`_notat.html` linje 11–13), de samme som i «Signalet dag for dag».
8. **Innstillinger.** Teksten under bryteren står i `innstillinger.html`
   linje 51: «Dine egne notater på aksjesiden, samlet nederst i Min liste.
   Under hvert notat står hva aksjen og hovedindeksen gjorde etterpå, på kurs
   justert for utbytte, og et tenkt kjøp eller salg får den neste
   sluttkursen appen henter. Appen sier aldri om noe var riktig. Av skjuler
   notatene, men sletter ingenting.»
9. **Omvisningen.** `src/hjelpetekster.py` har steget for knappen «Mine
   notater» (`NOTATSTEGET`, linje 919–923, med en egen utgave for demoen),
   steget «Notatene» på aksjesiden (`NOTATENE_AKSJESIDEN`, linje 935, brukt
   på linje 1051) og i Min liste (`NOTATENE_MIN_LISTE`, linje 936, brukt på
   linje 1004), og steget for bryteren i Innstillinger (linje 1064–1068).
   Steget for knappen merker knappen (`NOTATKNAPP`) og åpner ikke panelet.
   Panelet finnes bare fra 1056 px (`NOTATPANEL` i `src/static/hjelp.js`
   linje 378–411 og skriptet fra linje 886); smalere er knappen en lenke til
   notatene i Min liste.
10. **Stjernen.** `POST /min-liste/merk` (`src/app.py` linje 2524) skriver
    `min_liste` gjennom `SqliteMinlistelager.merk`
    (`src/lagring_sqlite.py` linje 905). Webserveren fra main skriver alt
    både merkingen og notatene (regel 22), så «Lagre og følg med» skriver
    ingen ny tabell.
11. **Demoen.** `DEMONOTATER` i `src/demo.py` (linje 185–213) har fire
    oppdiktede notater: to på samme aksje, det ene med et avsluttet tenkt
    kjøp, ett på en annen aksje med et åpent tenkt kjøp og en tekst som
    nevner det, og ett uten. `skriv_demonotatene` står på linje 325–340.
12. **Hvem som migrerer basen.** `aapne_base` i `src/lagring_sqlite.py`
    (linje 94–127) kjører `migrer()` som standard, og docstringen sier at
    hentingen gjør det, og webserveren én gang per prosess. `fetch_prices.py`
    åpner basen slik (blant annet linje 671 og 2251). `start/kveldshenting.ps1`
    flytter jobbens arbeidskopi til commiten origin/main hadde ved midnatt
    (linje 128–153) og kjører så `fetch_prices.py` (linje 302–305). **Den
    første kveldsjobben etter midnatten etter flettingen migrerer altså den
    ekte basen, også om ingen har startet den ekte versjonen på nytt.** Det
    stemmer ikke med G13. En webserver som kjører eldre kode mot en base som
    er migrert, avvises av `_krev_siste_versjon` (linje 139–171, «Basen er
    nyere enn koden»). Dette er lest i koden, ikke prøvd. Se spørsmål 4.
13. **Kravene.** FR-208 (notatene med «Etterpå») og FR-209 (tenkte kjøp og
    salg ved et notat) står i `prd.md` på linje 896 og 929, med tre rader i
    tabellen i §2 (linje 251–253, den tredje er «Et tenkt salg uten et tenkt
    kjøp først», «senere») og setningen på linje 286–288. UJ-2 (linje 151) og
    SM-10 (linje 1899) hviler på begge. `prd-sporing.md` har radene på
    linje 76–77 og sier på linje 150 at numrene FR-201–FR-209 går uten hull.
    `tests/test_prd_9_11.py` linje 211 krever at FR-208 og FR-209 finnes som
    krav. FR-108 er et krav som er tatt bort og står med teksten «Tatt bort
    etter gruppens ønske» og raden «tatt bort» i sporingen.
14. **Hjelpen.** `docs/hjelp.md` har «Hva er «Mine notater»?» på
    linje 226–234: fire avsnitt, der det tredje (linje 232) bare handler om
    tenkte kjøp og salg, og det første og fjerde nevner dem.
15. **Brukertesten.** Oppgave E i `docs/brukertest.md` (linje 115) er «Skriv
    et notat og et tenkt kjøp på en aksje.» Testen ble tatt 05.12, og svarene
    står på linje 209–216.
16. **Det dagsfila sier om basen.** Utført-linja 06.12 kl. 13:38 i
    `docs/ai-prompts/2026-12-06.md` sier at basen ble lest med `mode=ro` da,
    at notatene var tre, og at ingen tenkte kjøp sto. Det er ikke lest på
    nytt her, og det kan ha kommet til noe siden.
17. **Andre filer som nevner tenkt kjøp eller salg,** funnet med `git grep`:
    `README.md` linje 104, `docs/appen/bilder.md` (fem steder),
    `docs/skjermene.md` (fem), `docs/heuristisk-evaluering.md` (fem),
    `EXPERIENCE.md` i UX-designet (elleve), `CLAUDE.md` regel 22 (én), og
    testene i lista under «Testene».

## Det som gjøres

Nummereringen følger instruksjonen. Der et valg står åpent, står forslaget
her, og spørsmålet nederst.

### A. Tenkt kjøp og tenkt salg fjernes (G1)

- Rutene `POST /aksje/<symbol>/notat/kjoep` og `…/notat/salg` tas bort, med
  `_handelen`, `_sjekkene_paa_siden`, `_sluttkursen_etter`, `_kan_kjoepe` og
  feltene `handelen`, `kan_kjoepe`, `siste_dag`, `kan_handle` og `merknad` i
  `_Notatet`. En forespørsel til de to adressene gir 404.
- `TenktKjoep`, `kontroller_sjekker`, `Handelen`, `bygg_handelen`,
  `brikkene`, `kjoepene`, `noter_kjoep` og `noter_salg` tas bort.
- I malene tas bort: delen `div.tenkt` og de to knappene i `_notat.html`,
  linjene om at et tenkt kjøp eller salg ikke kan noteres (`aksje.html`
  linje 536, `index.html` linje 418, `_notatpanel.html` linje 59), og
  setningene om kjøpet i `bekreft_slett_notat.html`.
- Varselet når en aksje fjernes, tas bort: `bekreft_fjern.html`,
  `_aapne_kjoep`, `_aapne_tenkte_kjoep`, avsnittet i `ferdig_liste.html` og
  linja i `folg.html`. `POST /fjern` fjerner da uten å spørre, som for en
  aksje uten kjøp i dag.
- Tabellen `tenkt_kjoep` og radene i den: se «Migreringen» og spørsmål 3.

### B. Knappene ved skrivefeltet (G2)

- Skjemaet for et nytt notat har to knapper: «Lagre notatet» og «Lagre og
  følg med», på aksjesiden og i begge skjemaene i panelet.
- «Lagre og følg med» lagrer notatet og setter stjernen på aksjen i
  `min_liste`, i samme transaksjon. Har aksjen alt stjerne, lagres bare
  notatet. Ingen ny tabell og ingen nye data.
- Tydelig lagring (U146), forslag (spørsmål 9): en linje ved feltet, og en
  kvittering på siden etter lagring.

### C. Ett kort per aksje, med «Legg til» (G3, G4)

- Notatene på samme aksje står i ett kort. Kortet har det første notatet,
  med dagen og teksten uendret, og under det linjene som er lagt til, den
  eldste først, hver med datoen sin.
- «Legg til» legger en ny linje i kortet. Linja har høyst 280 tegn og renskes
  som et notat i dag (`rens`).
- En ny tabell holder linjene. Det første notatet står i `notat` som i dag.
- Hva «ett kort» betyr når en aksje alt har flere notater, og om en aksje
  kan ha mer enn ett kort, er spørsmål 1 og 2.

### D. «Etterpå» fra det første notatet (G5)

- «Etterpå» i kortet regnes fra dagen for det første notatet til siste dag
  med kurs for aksjen, for aksjen og hovedindeksen, som `bygg_etterpaa` gjør
  i dag. En linje som legges til, flytter ikke dagen.

### E. Signalet ved hver linje, og «Signalet nå:» (G6, G7, G8)

- Ved det første notatet og ved hver linje står signalet som er lagret for
  dagen linja har: retningspillen, T, B og I og styrken «x av 3», med
  makroene fra `_brikker.html`, og merket «i ettertid» der dagen har det.
  Signalet leses fra `vurdering` og regnes aldri (AD-7, FR-408).
- Har dagen ingen vurdering, står «–» med grunnen, som i dag
  (`_notat.html` linje 12).
- Nederst i kortet står «Signalet nå:» med signalet for siste dag med kurs
  for aksjen.
- Én setning sier hvorfor de to står der. Ordlyden er spørsmål 10.

### F. «Slett» (G9)

- «Slett» står én gang i kortet og spør først på siden «Slett notatet?».
  Ingenting slettes før svaret. Etter «Slett» er det første notatet og alle
  linjene borte.

### G. Omvisningen (G10, G11)

- Steget «Mine notater» åpner panelet, ringen går rundt panelet, og panelet
  lukkes når brukeren går videre, tilbake eller lukker omvisningen.
- Steget «Notatene» på aksjesiden får teksten i G11.

### H. Innstillinger (G12)

- Teksten under bryteren mister leddet om tenkt kjøp og salg.

## Akseptkriteriene

Tekstene merket **fast** er gruppens ord. De som er merket **forslag**, blir
gjeldende når gruppen har svart på spørsmålet som står ved dem.

### Skjemaet for et nytt notat

1. Skjemaet på aksjesiden har ledeteksten «Notatet får datoen ⟨ukedag⟩
   ⟨dato⟩.» og «Høyst 280 tegn.», som i dag, og knappene **«Lagre notatet»**
   og **«Lagre og følg med»** (fast), i den rekkefølgen. Skjemaene i panelet
   har de samme to knappene.
2. Under feltet står: «Notatet lagres når du trykker en av knappene.»
   (forslag, spørsmål 9).
3. «Lagre notatet» lagrer notatet og endrer ikke `min_liste`.
4. «Lagre og følg med» lagrer notatet og gir aksjen stjerne i `min_liste`.
   Feiler den ene skrivingen, er ingen av dem gjort. Har aksjen alt stjerne,
   vises ikke knappen (forslag, spørsmål 12).
5. Etter lagring kommer brukeren tilbake til samme side og sted som i dag
   (303), og over kortet står «Notatet er lagret.», eller «Notatet er
   lagret, og ⟨navn⟩ har fått stjerne i Min liste.» (forslag, spørsmål 9).
6. Et tomt notat, et på over 280 tegn, en dag uten kurs for aksjen og en
   aksje som er tatt ut av lista, avvises som i dag, og verken notatet eller
   stjernen skrives.

### Kortet

7. En aksje med notater har ett kort på aksjesiden, i Min liste og i
   panelet (forslag, spørsmål 1). Kortet har, ovenfra og ned:
   - det første notatet: «⟨ukedag⟩ ⟨dato⟩», signalet den dagen og teksten, i
     Min liste og panelet med navnet på aksjen som lenke foran dagen
   - hver linje som er lagt til, den eldste først: «⟨ukedag⟩ ⟨dato⟩»,
     signalet den dagen og teksten. *Rettet 2026-12-08 (gruppens svar kl.
     15:27 på spørsmål 38):* «den eldste først» er den som ble skrevet
     først, ikke den med den tidligste dagen
   - «Etterpå»: «Aksjen fra ⟨notatdag⟩ til ⟨siste dag⟩: ⟨prosent⟩» og
     «Hovedindeksen (⟨symbol⟩) samme dager: ⟨prosent⟩», som i dag, regnet fra
     dagen for det første notatet
   - **«Signalet nå:»** (fast) med signalet for siste dag med kurs
   - feltet og knappen **«Legg til»** (fast), og «Slett»
8. Teksten i det første notatet er byte for byte den samme før og etter at
   en linje er lagt til.
9. «Etterpå» viser de samme tallene før og etter at en linje er lagt til.
10. Signalet ved en linje er det som står i `vurdering` for dagen linja har.
    En test bytter kursene etter at vurderingen er lagret, og signalet i
    kortet er uendret.
11. Er dagen for det første notatet siste dag med kurs, står «Ingen børsdager
    med kurs etter notatdagen ennå.», som i dag, og «Signalet nå:» viser det
    samme signalet som ved notatet.
12. Over kortene står setningen om hvorfor: «Ved hver linje står signalet den
    dagen du skrev, og nederst signalet nå, så du ser hva som har endret
    seg.» (forslag, spørsmål 10).
13. Ingen tekst i kortet sier at noe var riktig eller galt, står i kroner
    eller har et ord fra rådlista (NFR-06).

### «Legg til»

14. «Legg til» med en tekst på 1–280 tegn gir en ny linje nederst blant
    linjene, med dagen fra spørsmål 7 (forslag: dagen siden viser på
    aksjesiden, ellers siste dag med kurs for aksjen). *Rettet 2026-12-08
    (gruppens svar kl. 15:27 på spørsmål 37 og 38):* linja står nederst
    også når dagen er tidligere enn dagen til de andre linjene. En tekst
    som er lik kortets nyeste tekst, med samme dag, gir ingen ny linje.
15. En tom linje, en på over 280 tegn, en dag uten kurs og en dag før dagen
    for det første notatet avvises, og ingenting skrives.
16. For en aksje som er tatt ut av lista, står kortet, men uten «Legg til»,
    som skjemaet i dag.
17. En linje kan ikke endres, og ikke slettes for seg (forslag, spørsmål 8).

### «Slett»

18. «Slett» uten `bekreftet=1` viser siden «Slett notatet?» og skriver
    ingenting. Siden sier «Notatet om ⟨navn⟩ fra ⟨dato⟩ slettes, og det kan
    ikke angres.», og med linjer: «Notatet om ⟨navn⟩ fra ⟨dato⟩ og de ⟨N⟩
    linjene som er lagt til, slettes, og det kan ikke angres.» (forslag; med
    én linje «og linja som er lagt til»). Knappen heter «Slett», og «Avbryt»
    går tilbake uten å slette.
19. Etter «Slett» er raden i `notat` og alle linjene for kortet borte, og
    ingen andre kort er rørt.

### Der brukeren lander etter «Slett» og «Legg til» (8.37b)

*Lagt til 2026-12-07 (gruppens svar kl. 18:15, rådet anbefalte det; følger
av gjennomgangen av hoppene i story 8.36):*

29. «Slett» og «Legg til» på et notatkort lander ved kortet, både på
    aksjesiden og i panelet, i 1366 og 390 px bredde, med en test som feiler
    først. Bakgrunnen, slik svaret gir den fra målingen i 8.36: i dag sender
    knappene på et notat lenger ned brukeren til toppen av «Mine notater»,
    så notatet kan stå under kanten. Slått opp i koden 07.12:
    `_tilbake_til_notatene` i `src/app.py` sender til ankeret
    `#mine-notater` for delen på aksjesiden og i Min liste, og til
    `#notatpanel` for panelet, ikke til det enkelte notatet. Målingen i 8.36
    er ikke lest her.
    - Etter «Legg til» står kortet med den nye linja innenfor vinduet.
    - Etter «Avbryt» på siden «Slett notatet?» står kortet innenfor vinduet.
    - Etter «Slett» er kortet borte. Svaret sier ikke hvor brukeren lander
      da. Lest slik her: der kortet sto, altså ved kortet som nå står på
      plassen, eller ved toppen av «Mine notater» når det var det eneste.
      Det avklares med gruppen før 8.37b bygges (spørsmål 27).
    - Panelet finnes bare fra 1056 px. I 390 px gjelder kravet aksjesiden og
      Min liste, som knappen «Mine notater» går til der.

### Tenkt kjøp og salg er borte

20. Ingen side har «Noter et tenkt kjøp», «Noter et tenkt salg», «Tenkt
    kjøp», «Kjøpsdag», «Salgsdag» eller «venter på sluttkursen».
21. `POST /aksje/<symbol>/notat/kjoep` og `…/notat/salg` gir 404.
22. `POST /fjern` for en aksje fjerner uten spørsmålet om et åpent tenkt
    kjøp, og `ferdig_liste.html` og `folg.html` har ikke avsnittet om det.
23. Teksten under «Notater» i Innstillinger er: «Dine egne notater på
    aksjesiden, samlet nederst i Min liste. Under hvert notat står hva aksjen
    og hovedindeksen gjorde etterpå, på kurs justert for utbytte. Appen sier
    aldri om noe var riktig. Av skjuler notatene, men sletter ingenting.»
    Det er teksten i dag uten leddet om tenkt kjøp og salg.

### Omvisningen

24. Steget «Mine notater» har teksten (fast): «Mine notater: Trykk her for å
    åpne notatene dine i kanten av siden, uansett hvor du er i appen. Der ser
    du alle notatene, og kan skrive et nytt. Notatene lagres bare på denne
    maskinen.»
25. Når steget vises på en skjerm fra 1056 px, er panelet åpent og ringen
    står rundt panelet. Etter «Neste», «Tilbake», «Lukk» eller Esc er panelet
    slik det var før steget (forslag, spørsmål 15).
26. Steget «Notatene» på aksjesiden har teksten (fast): «Skriv ned hva du
    tenker om aksjen. Kom tilbake senere, så ser du hva som skjedde etterpå.»
27. Med bryteren «Notater» av er stegene om notatene borte, som i dag.

*Rettet 2026-12-08 (story 8.37c, beskjeden 08.12 kl. 16:15):* akseptkriterium 24–27 er erstattet av akseptkriteriene i
`spec-8-37c-omvisningen.md`. Steget om notatene i den nye omvisningen er
borte med «Notater» av (spørsmål 5 der).

### Migreringen

28. Se «Migreringen». Etter migreringen finnes hver tekst, hver dato og hvert
    tidspunkt fra `notat` fra før, i `notat` eller i den nye tabellen, og
    antallet er det samme.

*Lagt til 2026-12-07 (gruppens svar kl. 22:29 på spørsmål 26, rådet
anbefalte det):*

30. Migreringen 0017 fjerner regelen (triggeren `notat_slett_tenkt_kjoep`
    fra 0012) som sletter et gammelt tenkt kjøp sammen med notatet, med en
    test som feiler først: etter migreringen finnes ikke triggeren, og når
    et notat som har en rad i `tenkt_kjoep` slettes, står raden igjen.
    Radene i `tenkt_kjoep` røres ikke av migreringen (se «Migreringen»).

### Dokumentene (8.37b)

*Lagt til 2026-12-07 (gruppens svar kl. 22:29 på spørsmål 25, rådet
anbefalte det):*

31. `EXPERIENCE.md` i UX-designet rettes i 8.37b, så den beskriver notatene
    slik kortet er bygget og ikke nevner «Noter et tenkt kjøp».
    `docs/heuristisk-evaluering.md` står som historikk og endres ikke.

## Migreringen

**Nummeret:** `src/migrasjoner/0017_notatlinje.sql`. Kommer en annen gren med
0017 først til main, får denne neste nummer; løperen stopper på to filer med
samme nummer (`src/migrering.py`: kontrollen står på linje 165–166 i
`_migrasjoner`, og er beskrevet i docstringen til `migrer` på linje 90–93).

**Den nye tabellen (forslag):**

```sql
CREATE TABLE notatlinje (
    id INTEGER PRIMARY KEY,
    notat INTEGER NOT NULL,
    dato TEXT NOT NULL CHECK (length(dato) = 10 AND date(dato) IS dato),
    tekst TEXT NOT NULL CHECK (length(trim(tekst)) >= 1 AND length(tekst) <= 280),
    laget TEXT NOT NULL CHECK (julianday(laget) IS NOT NULL)
);
```

med en indeks på `(notat, dato, laget)`, en trigger som avviser en linje uten
et notat, en som avviser en dag før notatets, en som sletter linjene når
notatet slettes, og triggere som avviser `UPDATE` av `tekst` og `dato` i
`notat` og `notatlinje`, så den første teksten ikke kan endres. Symbolet står
bare i `notat`. Ingen kurs, ingen sjekker og intet signal lagres (G6).

**Notatene som finnes (forslag, spørsmål 1 og 2):** for hver aksje blir det
eldste notatet (lavest `dato`, så `laget`, så `id`) stående i `notat` som
kortets første. De andre notatene på samme aksje flyttes til `notatlinje` med
sin egen `dato`, `tekst` og `laget`, og slettes fra `notat`. Så får `notat`
en unik indeks på `symbol`, så basen selv holder på ett kort per aksje. Ingen
tekst endres, og ingen tekst går tapt. Det som endrer seg for brukeren, er at
«Etterpå» for de senere notatene ikke lenger regnes fra deres egen dag, men
fra dagen for det første; signalet den dagen de ble skrevet, står fortsatt
ved dem.

**De tenkte kjøpene og salgene som finnes (forslag, spørsmål 3):** tabellen
`tenkt_kjoep` og radene i den blir stående urørt, og ingen side leser dem.
Triggeren `notat_slett_tenkt_kjoep` fjernes i 0017 før notatene flyttes,
ellers ville flyttingen slettet kjøpet ved et notat som blir en linje. Ingen
rad slettes av migreringen. Vil gruppen ha tabellen bort, er det en egen
migrasjon etter et eget svar. Dagsfila 06.12 sier at basen ikke hadde tenkte
kjøp kl. 13:38 (punkt 16 over); migreringen bygger ikke på det.

**Migrasjonsfila er ren SQL,** uten `BEGIN` og `COMMIT`; løperen kjører hver
fil i én `BEGIN IMMEDIATE`-transaksjon (`src/migrering.py` linje 117,
beskrevet i docstringen på linje 95–98), så
flyttingen enten skjer helt eller ikke i det hele tatt.

**Når den ekte basen migreres.** G13 sier at det skjer når gruppen starter
den ekte versjonen på nytt. Koden sier at kveldsjobben også migrerer
(punkt 12). Forslaget i spørsmål 4: gruppen får beskjed **før flettingen**,
tar kopien, og sier fra; først da flettes storyen. Byggingen starter ikke den
ekte versjonen og rører ikke kveldsjobben, basen eller databasekopiene
(steg 4 i instruksjonen).

*Rettet 08.12 kl. 15:45 (gruppens svar, rådet anbefalte det):* svaret 07.12
kl. 10:49 sa at gruppen starter den ekte versjonen på nytt samme dag som
flettingen, før kl. 22:15. Det er rettet, fordi rekkefølgen ville stoppet
hentingen den kvelden:

- Slått opp 08.12: kveldsjobben kjører commiten main hadde ved midnatt samme
  dag (`start/kveldshenting.ps1` linje 133–134, `rev-list -1 --first-parent
  --before=$midnatt origin/main`). Kvelden etter flettingen kjører den
  altså koden fra før flettingen, med 16 migrasjoner.
- Eldre kode nekter å åpne en base som er migrert av nyere kode
  (`_kontroller` i `src/migrering.py`, linje 231–236: «Basen er migrert av
  en nyere utgave av koden.»).
- Startes den ekte versjonen på nytt samme dag som flettingen, migrerer
  webserveren basen til 17, og kveldsjobben den kvelden kan ikke åpne den,
  så hentingen uteblir. Det er lest i koden og skriptet, ikke prøvd.

Derfor, i denne rekkefølgen:

1. Prøvekjøringen (spørsmål 5) tas mot en kopi gruppen tar 08.12.
2. 8.37b flettes 08.12 innen kl. 21:00, ellers onsdag.
3. Den ekte versjonen startes **ikke** på nytt samme dag som flettingen, og
   hovedmappa hentes ikke fra origin før omstarten.
4. Onsdag 09.12 på dagtid tar gruppen en fersk kopi av basen og starter den
   ekte versjonen på nytt før kl. 22:15. Da migrerer webserveren basen, og
   kveldsjobben den kvelden kjører commiten fra midnatt, som har 0017.

**Hvordan migreringen prøves uten den ekte basen:**

1. Bygges i egen worktree (`../G74-lund-osen-8-37`), fordi appen som kjører
   fra repo-mappa, lastes på nytt ved en checkout og kunne migrert basen
   (regel 22).
2. En test lager en base i `tmp_path` med migrasjonene 0001–0016 (en
   midlertidig katalog med de seksten filene), fyller den med oppdiktede
   aksjer og notater, og kjører så `migrer()` mot hele katalogen. Basen
   dekker: en aksje med ett notat, en med tre notater på ulike dager, to
   notater samme dag med ulik `laget`, et notat med et åpent tenkt kjøp, et
   med kjøp og salg, en aksje som er tatt ut, og en base uten notater.
   *Rettet 2026-12-08 (gjennomgangen, TH1 og AK1):* aksjen som er tatt ut,
   manglet i testbasen til gjennomgangen, og er med nå. Basen dekker også en
   aksje der et senere skrevet notat har en tidligere dag enn det som ble
   skrevet først, to notater med lik `dato` og lik `laget`, en tekst på 280
   tegn og en med linjeskift og æøå.
3. Testen sjekker: hver `(symbol, dato, tekst, laget)` fra før finnes
   nøyaktig én gang etterpå, i `notat` eller `notatlinje`; det eldste per
   aksje står i `notat`; `notat` har én rad per aksje; `tenkt_kjoep` har like
   mange rader som før; en ny `migrer()` gjør ingenting; og en feil midt i
   fila (en kopi av fila med en setning som feiler til slutt) lar basen stå
   som før.
4. Testen åpner aldri `data/db/ose.db`. En vakt i testen feiler hvis stien
   til testbasen ligger under `data/`.
5. En prøvekjøring mot en kopi av den ekte basen i en midlertidig mappe, som
   regel 22 åpner for (lagt til 08.11), gjøres bare hvis gruppen sier ja
   (spørsmål 5), fordi steg 4 i instruksjonen sier at basen og kopiene ikke
   skal røres.

## Testene

**Nye tester, som feiler før rettingen** (forslag til fil:
`tests/test_notatkortet_8_37.py`, og `tests/test_migrering_0017.py` for
migreringen): akseptkriteriene 1–28, hver med «Ville feilet hvis». I tillegg:
porten og minneutgaven har samme kontrakt som SQLite-adapteren for kortet og
linjene; «Lagre og følg med» er én transaksjon; rådordene; og JS-testene for
omvisningens steg som åpner og lukker panelet (Node, som testene for
`OMVISNING` og `NOTATPANEL` i dag).

**Eldre tester som må endres eller tas bort:**

| Fil | Hva |
|---|---|
| `tests/test_notater.py` (103 tester, 25 med kjøp, salg eller fjerning i navnet) | Testene for tenkt kjøp og salg og for varselet ved fjerning tas bort. Testene for «Etterpå», «Vis alle», skjemaet og «Slett» skrives om til kortet. |
| `tests/test_notatpanel_8_27.py` (44 tester) | Testene for kjøp i panelet (blant annet linje 385–392 og 678–696) tas bort, og testene for skjemaene får to knapper. Steget i omvisningen (linje 495–497) får den nye teksten. |
| `tests/test_statusene_9_27.py` | Linje 24 og 262–301 bruker et tenkt kjøp for å prøve teksten ved fjerning. Testene tas bort eller prøver det samme uten kjøpet. |
| `tests/test_raadordene_9_12.py` | Unntaket `TENKT_HANDEL` (linje 33–45) og testene for det (linje 141 og 146–149) tas bort. Da er «kjøp» og «salg» ikke lenger tillatt i notatene. |
| `tests/test_rettingene_9_18.py` | Testene for «Slett notatet?» (HE2) og stegene om notatene (HE17) følger de nye tekstene. |
| `tests/test_vis_meg_rundt_8_26.py`, `tests/test_omvisningen_8_25.py`, `tests/test_hjelpetekster.py`, `tests/test_ux_svarene_9_25.py` | Stegene om notatene: tekst, antall steg og at steget åpner panelet. |
| `tests/test_innstillinger.py` | Teksten under bryteren. |
| `tests/test_docker.py` | Avtrykkene bak bildene, bildetekstene som nevner «Slett notatet, kjøpet og salget» (linje 1394, 1907, 2079, 2305 og 2368) og linja om README-en (linje 4406). |
| `tests/test_demo.py`, `tests/test_kom_i_gang_8_29.py`, `tests/test_maalene_8_31.py` | Det de sier om demonotatene og notatene i Min liste, må leses mot kortet. Ikke lest linje for linje her. |
| `tests/test_prd_9_11.py`, `tests/test_prd_sporing_9_20.py` | Følger svaret på spørsmål 13 om FR-209. |
| `tests/test_skjermene_9_26.py` | Tallene øverst på `docs/skjermene.md` følger antall storyer og bilder. |

Tallene i tabellen er talt med `grep` 07.12 og er ikke en gjennomgang av
hver test. Hele settet kjøres når storyen bygges.

## Det som følger med

- **FR-208** skrives som gjeldende tekst i `prd.md`: kortet, «Legg til»,
  «Lagre og følg med», signalet ved hver linje, «Signalet nå:» og «Etterpå»
  fra det første notatet, med konsekvensene. **FR-209:** se spørsmål 13.
  Radene i §2, setningen på linje 286–288, UJ-2 og SM-10 følger. En
  Endret-linje for hvert krav føres nederst i `prd-endringslogg.md`, under
  «Endringer etter 12.11» (regel 19), og `prd-sporing.md` får storyen og de
  nye testfilene.
- **Hjelpen:** `docs/hjelp.md`, «Hva er «Mine notater»?», skrives om der
  teksten står (regel 19): avsnittet om tenkte kjøp og salg tas bort, og
  kortet, knappene, «Legg til», signalet og «Signalet nå:» forklares.
  Hjelpetekstene bak «?» i `src/hjelpetekster.py` følger.
- **Omvisningen:** `NOTATSTEGET`, `NOTATENE_AKSJESIDEN` og
  `NOTATENE_MIN_LISTE` i `src/hjelpetekster.py`, og skriptet i
  `src/static/hjelp.js`.
- **Demoen:** `DEMONOTATER` og `skriv_demonotatene` (spørsmål 18).
- **Bildene og avtrykkene:** `docs/appen/` (notatene på aksjesiden, i Min
  liste, panelet og «Slett notatet?», også mobilbildet), `docs/skjermene/`
  for 8.21, 8.24 og 8.27 slik gruppen har bestemt for de andre (bildene der
  står til siden tas samlet), og `docs/appen/bilder.md`.
- **Andre dokumenter:** `README.md` linje 104, `docs/skjermene.md`,
  `docs/kvalitetssikring.md` (rader for storyen, gjennomgangen og
  mutantene), `docs/ux-logg.md` (U145 og U146 får hva som ble gjort),
  `docs/brukertest.md` (spørsmål 17), `EXPERIENCE.md` i UX-designet og
  `docs/vurderingsmatrise.md`. `ARCHITECTURE-SPINE.md` nevner ikke
  notatene (sjekket med `grep`), så om den nye tabellen skal inn der,
  avgjøres ved byggingen.
- **CLAUDE.md, regel 22:** en linje om den nye tabellen (spørsmål 14).
- **Eldre spesifikasjoner** (8.21, 8.24 og 8.27) står som historikk og får
  en Rettet-linje øverst som viser hit.

## Det som ikke gjøres

- Ingen API-kall og ingen modell. Ingen nye data hentes eller lagres om
  signalet.
- Notatene deles ikke, eksporteres ikke og får ingen varsler.
- Panelets plass, bredde og knapper («Flytt», «Lukk») endres ikke.
- Bryteren «Notater» og tabellen `notatvalg` endres ikke.
- Den ekte versjonen startes ikke, og kveldsjobben, basen og
  databasekopiene røres ikke.

## Størrelsen: bør storyen deles?

**Forslag: ja, i tre, bygget og flettet i denne rekkefølgen.**

| Del | Innhold | Migrering |
|---|---|---|
| 8.37a | Tenkt kjøp og salg fjernes (A), teksten i Innstillinger (H), FR-209, hjelpen og rådordene | Ingen. Tabellen `tenkt_kjoep` står. |
| 8.37b | Kortet: den nye tabellen og migreringen, «Legg til», signalet ved hver linje, «Signalet nå:», «Slett» med linjene, de to knappene ved skrivefeltet (B–F), FR-208, demoen, bildene | 0017 |
| 8.37c | Omvisningen: steget som åpner panelet, og de nye tekstene (G) | Ingen |

Grunnene:

1. **Migreringen kan ikke angres på den ekte basen** uten kopien. Den bør
   gjennomgås for seg, sammen med kortet som bruker den, og ikke i samme
   diff som fjerningen av de tenkte kjøpene.
2. **Fjerningen er stor, men enkel.** Den rører rundt 25 tester i
   `test_notater.py`, malene og stedene i punkt 6 og 7 under «Det som er
   slått opp», og mange dokumenter. Uten migrering kan den flettes når som helst, og den svarer
   alene på U145.
3. **Omvisningen deler `src/static/hjelp.js` og `src/hjelpetekster.py` med
   andre grener.** Dagsfila 07.12 sier at ringen i omvisningen fra 8.34 tas
   «i den nye omvisningen». Steget som åpner panelet, hører hjemme der eller
   rett etter, så de to ikke bygges mot hverandre.
4. **Gjennomgangen med fire roller** blir lesbar. Dagsfila 07.12 sier at
   8.34 ble delt under byggingen.

Ulempen er tre runder med bilder og avtrykk. Forslag: bildene tas én gang,
etter 8.37b, og 8.37a regner bare avtrykkene på nytt.

Deles storyen ikke, bygges den som én, med migreringen i egen commit.
Storyen står som én rad (8.37) i `epics.md` og `sprint-status.yaml` til
gruppen har svart (spørsmål 20).

## Spørsmål til gruppen

Hvert spørsmål har et forslag og en grad. Ingenting bygges før de er
besvart.

1. **Ett kort per aksje, eller ett kort per notat? (høy)** Instruksjonen
   sier «Notatene på samme aksje samles i ett kort», og «Slett» sletter
   «notatet med tilleggene». Det kan leses på to måter: (a) en aksje har
   høyst ett kort, og alt som skrives om den senere, er linjer i det; eller
   (b) hvert notat er et kort som kan få linjer, og en aksje kan ha flere
   kort. *Forslag:* (a), ett kort per aksje, som ordene sier. Vil brukeren
   begynne på nytt med en ny «Etterpå», sletter de kortet og skriver et nytt
   notat. Basen holder på det med en unik indeks.
    *Svar 07.12 kl. 10:49:* ja. Ett kort per aksje; senere tekst blir linjer med egen dato.
2. **Notatene som alt finnes på samme aksje. (høy)** Med (a) i spørsmål 1 må
   migreringen slå dem sammen. *Forslag:* det eldste blir kortets første
   notat, og de senere blir linjer med sin egen dato. Ingen tekst endres
   eller går tapt. Det som endrer seg: «Etterpå» for de senere notatene
   regnes fra dagen for det første, ikke fra deres egen. Alternativet er å
   la gamle notater stå som hvert sitt kort og bare holde på ett kort per
   aksje for nye, men da har basen to slags kort.
    *Svar 07.12 kl. 10:49:* ja. Notater som alt står på samme aksje, slås sammen: det eldste blir
    kortets første notat, og de senere blir linjer. Ingen tekst går tapt, og
    «Etterpå» regnes fra det første.
3. **De tenkte kjøpene og salgene som står i basen. (høy)** Instruksjonen ber
   om et spørsmål med forslag. *Forslag:* tabellen `tenkt_kjoep` og radene
   blir stående urørt, ingen side viser dem, og ingenting slettes av
   migreringen. Triggeren som sletter kjøpet med notatet, fjernes, så
   sammenslåingen i spørsmål 2 ikke sletter noe. Vil gruppen ha tabellen
   bort, tas det i en egen migrasjon etter et eget svar. Alternativet er å
   slette tabellen nå; da er radene borte for godt utenom i kopien. Dagsfila
   06.12 sier at basen ikke hadde tenkte kjøp kl. 13:38; basen er ikke lest
   på nytt.
    *Svar 07.12 kl. 10:49:* ja. Tabellen og radene med tenkt kjøp og salg står urørt og vises ikke.
    Ingenting slettes.
4. **Når den ekte basen migreres. (høy)** Instruksjonen sier at migreringen
   når basen først når gruppen starter den ekte versjonen på nytt. Koden
   sier noe annet: hentingen migrerer også, og kveldsjobben kjører commiten
   origin/main hadde ved midnatt. Den første kveldsjobben etter midnatten
   etter flettingen migrerer altså basen, og en ekte versjon som da kjører
   eldre kode, viser feilsiden til den startes på nytt. *Forslag:* gruppen
   får beskjed før **flettingen**, ikke bare før omstarten, tar kopien av
   basen og sier fra. Først da flettes delen med migreringen, og gruppen
   starter den ekte versjonen på nytt samme dag, før kveldsjobben.
    *Svar 07.12 kl. 10:49:* ja. Gruppen får beskjed før flettingen av delen med migreringen, ikke
    bare før omstarten. Gruppen tar selv kopien av basen og starter den ekte
    versjonen på nytt samme dag, før kl. 22:15. Delen flettes på dagtid, utenom
    pausene, og bare etter at gruppen har sagt at de er ved maskinen. Vinduet
    starter eller stopper ikke den ekte versjonen.
    *Rettet 08.12 kl. 15:45 (gruppens svar, rådet anbefalte det):* den ekte
    versjonen startes **ikke** på nytt samme dag som flettingen. Slått opp
    08.12: kveldsjobben kjører commiten main hadde ved midnatt samme dag
    (`start/kveldshenting.ps1` linje 133–134, `rev-list -1 --first-parent
    --before=$midnatt origin/main`), og eldre kode nekter å åpne en base
    som er migrert av nyere kode (`_kontroller` i `src/migrering.py`, linje
    231–236: «Basen er migrert av en nyere utgave av koden.»). Startes den
    ekte versjonen på nytt samme dag som flettingen, migrerer webserveren
    basen, og kveldsjobben den kvelden kan ikke åpne den, så hentingen
    uteblir. Det er lest i koden og skriptet, ikke prøvd. Derfor: 8.37b
    flettes 08.12 innen kl. 21:00, ellers onsdag. Onsdag 09.12 på dagtid tar
    gruppen en fersk kopi av basen og starter den ekte versjonen på nytt
    før kl. 22:15. Prøvekjøringen (spørsmål 5) tas mot en kopi gruppen tar
    08.12. Hovedmappa hentes ikke fra origin før omstarten.
5. **Prøvekjøring mot en kopi av den ekte basen før flettingen? (middels)**
   Regel 22 åpner for en kopi i en midlertidig mappe som slettes etterpå,
   med samme sha256 for basen før og etter. Steg 4 i instruksjonen sier at
   basen og databasekopiene ikke skal røres. *Forslag:* ja, én prøvekjøring
   mot en midlertidig kopi, etter at testene på den oppdiktede basen er
   grønne. Bare antallene rapporteres (notater før, kort og linjer etter,
   rader i `tenkt_kjoep`), ikke innholdet (regel 16). Sier gruppen nei,
   prøves migreringen bare på den oppdiktede basen.
    *Svar 07.12 kl. 10:49:* ja, som et unntak fra regelen om kopiene: én prøvekjøring av
    migreringen mot en midlertidig kopi av en kopi av den ekte basen. Den
    kopieres til en ny fil utenfor repoet, migreringen kjøres der, bare antall
    rapporteres (kort, linjer, notater før og etter), og den midlertidige fila
    slettes etterpå. Ingen tekst fra notatene, ingen kurser og ingen navn i
    rapporten, i commits eller i PR-en. Selve basen og kopiene røres ikke.
    Prøvekjøringen tas når 8.37b bygges.
6. **Hvor «Legg til» står, og hva skjemaet gjør for en aksje som har et
   kort. (middels)** *Forslag:* «Legg til» er et lite skjema nederst i
   kortet, med et tekstfelt og knappen, synlig uten skript. På aksjesiden
   står skjemaet for et nytt notat bare når aksjen ikke har et kort. I
   panelet utenfor aksjesiden, der aksjen velges i en liste, kan alle
   aksjene velges; har aksjen et kort, legges teksten til som en linje, og
   ledeteksten sier det.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
7. **Datoen på en linje som legges til. (middels)** *Forslag:* som for et
   notat i dag: dagen siden viser på aksjesiden, og siste dag med kurs for
   aksjen i Min liste og i panelet. Dagen må ha kurs, og kan ikke være før
   dagen for det første notatet; da står en setning i stedet for feltet:
   «En linje kan ikke få en dag før notatet. Velg ⟨dato⟩ eller senere.»
   Alternativet er at en linje alltid får siste dag med kurs, uansett hvilken
   dag siden viser.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
8. **Kan én linje slettes for seg? (middels)** Instruksjonen sier bare at
   «Slett» sletter notatet med tilleggene. *Forslag:* nei. En linje kan
   verken endres eller slettes for seg, som et notat i dag ikke kan endres.
   En skrivefeil rettes med en ny linje. Ulempen: én feil linje kan bare
   fjernes ved å slette hele kortet.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
9. **Hvordan det blir tydelig at notatet lagres med knappen (U146).
   (middels)** *Forslag:* to ting, begge uten skript: setningen «Notatet
   lagres når du trykker en av knappene.» under feltet, og kvitteringen
   «Notatet er lagret.» over kortet når siden kommer tilbake, eller «Notatet
   er lagret, og ⟨navn⟩ har fått stjerne i Min liste.» etter «Lagre og følg
   med». En advarsel fra nettleseren når siden forlates med tekst i feltet,
   foreslås ikke, fordi den krever skript og kan oppleves som mas.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
10. **Setningen som sier hvorfor signalet står to steder (G8). (middels)**
    Ordlyden er ikke gitt. *Forslag:* «Ved hver linje står signalet den
    dagen du skrev, og nederst signalet nå, så du ser hva som har endret
    seg.» Den står én gang over kortene, i ingressen på aksjesiden, i Min
    liste og i panelet, ikke i hvert kort.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
11. **«Signalet nå:» for en aksje der siste dag med kurs ikke er siste
    børsdag. (lav)** En aksje som er tatt ut av lista, har et gammelt signal
    som siste. *Forslag:* da står dagen med: «Signalet siste dag med kurs,
    ⟨ukedag⟩ ⟨dato⟩:». Ellers står bare «Signalet nå:».
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
12. **«Lagre og følg med» når aksjen alt har stjerne, og navnet. (lav)**
    *Forslag:* knappen vises ikke for en aksje som alt har stjerne, og ved
    «Legg til» står den ikke. Merk: «Følg med» ligner på «Følg» i «Følg en
    aksje», som betyr at appen henter kurser for aksjen, og brukertest 2
    viste at stjernen og «Følg» blandes (U148). Kvitteringen i spørsmål 9
    sier derfor «stjerne i Min liste».
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
13. **FR-209 i PRD-en. (middels)** Kravet handler bare om tenkte kjøp og
    salg. `tests/test_prd_9_11.py` krever at FR-209 finnes, og sporingen
    sier at numrene går uten hull. *Forslag:* som FR-108: overskriften står,
    teksten sier «Tatt bort etter gruppens svar 05.12.2026» og hva notatene
    har i stedet, raden i §2 blir «tatt bort», og raden «Et tenkt salg uten
    et tenkt kjøp først» (senere) tas ut. UJ-2 og SM-10 hviler da på FR-208.
    Det nye i kortet skrives inn i FR-208.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
14. **Regel 22 i CLAUDE.md. (lav)** Regelen lister tabellene webserveren fra
    main skriver, og nevner «de tenkte kjøpene og salgene». *Forslag:* en
    linje «Lagt til» ved byggingen: webserveren skriver også tabellen fra
    0017, og skriver ikke lenger `tenkt_kjoep`. Det som alt står, blir
    stående som historikk.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
15. **Steget «Mine notater» når panelet ikke finnes, og hva som skjer med
    panelet etterpå. (middels)** Panelet finnes bare fra 1056 px. Teksten
    sier «Trykk her», men ringen skal gå rundt panelet. *Forslag:* fra
    1056 px åpner steget panelet og ringer det inn, og etterpå står panelet
    slik det sto før steget, åpent hvis brukeren hadde det åpent. Smalere
    står ringen rundt knappen, som i dag, med samme tekst. Det gjelder både
    «Vis meg rundt» i Min liste og «Spill av omvisningen». I demoen står
    tillegget fra i dag etter siste setning: «… bare på denne maskinen, i
    demoen til den startes på nytt.»
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
    *Rettet 2026-12-08 (story 8.37c, beskjeden 08.12 kl. 16:15):* gjelder ikke lenger. «Vis meg rundt» er tatt bort, og
    steg 26 i den nye omvisningen har sin egen tekst og regel (spørsmål 6 i
    `spec-8-37c-omvisningen.md`).
16. **Steget «Notatene» i Min liste. (lav)** Svaret kl. 00:48 gir teksten
    for steget på aksjesiden, ikke for det i Min liste. *Forslag:* «Alle
    notatene dine, ett kort per aksje. Under hvert står hva aksjen og
    hovedindeksen gjorde etterpå, og signalet nå.»
    *Svar 07.12 kl. 10:49:* forslaget er ikke godtatt. Se «Svarene 07.12 kl. 10:49» og spørsmål 22.
    *Rettet 2026-12-08 (story 8.37c, beskjeden 08.12 kl. 16:15):* steget «Notatene» i Min liste finnes ikke i den nye
    omvisningen (10b).
17. **Oppgave E i `docs/brukertest.md`. (lav)** Oppgaven er «Skriv et notat
    og et tenkt kjøp på en aksje.», og den passer ikke etter ombyggingen.
    Testen er tatt, så raden er historikk. *Forslag:* raden og svarene står
    urørt, og en linje «Lagt til» under tabellen sier at tenkt kjøp er tatt
    bort i 8.37 etter U145, og at oppgaven i en ny test ville vært «Skriv et
    notat på en aksje, og legg til en linje.»
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
18. **Demoen. (lav)** To av de fire demonotatene står på samme aksje, og ett
    nevner et tenkt kjøp i teksten. *Forslag:* de to på samme aksje blir ett
    kort med én linje lagt til, teksten som nevner et tenkt kjøp, byttes med
    en ny oppdiktet tekst uten det, og det fjerde står. Da viser demoen et
    kort med og uten linjer.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
19. **Bildet `notatkort-forslag.png`. (middels)** Det er ikke funnet, så
    oppsettet i kortet følger bare teksten. *Forslag:* gruppen legger bildet
    i repoet, eller sier at rekkefølgen i akseptkriterium 7 er riktig:
    notatet, linjene, «Etterpå», «Signalet nå:», «Legg til» og «Slett».
    *Svar 07.12 kl. 10:49:* bildet ligger hos rådet. Rekkefølgen er bekreftet: notatet, linjene,
    «Etterpå», «Signalet nå:», «Legg til» og «Slett».
20. **Deling av storyen. (middels)** *Forslag:* tre deler, 8.37a, 8.37b og
    8.37c, som i «Størrelsen» over, med migreringen i 8.37b.
    *Svar 07.12 kl. 10:49:* delt i 8.37a (tenkt kjøp og salg tas bort, uten migrering), 8.37b
    (kortet med migreringen) og 8.37c (omvisningen). 8.37a kan flettes så snart
    den er klar.
21. **Lange kort og rekkefølgen på kortene. (lav)** I dag viser aksjesiden de
    to nyeste notatene og resten bak «Vis alle (N)». *Forslag:* kortet viser
    det første notatet og de tre nyeste linjene, og resten bak «Vis alle
    linjene (N)», uten grense for hvor mange linjer et kort kan ha. I Min
    liste og i panelet står kortet med den nyeste linja øverst.
    *Svar 07.12 kl. 10:49:* forslaget er godtatt.
22. **Omvisningen: svaret sier noe koden ikke har. (middels, hører til
    8.37c)** Lagt til 07.12 etter svaret kl. 10:49. Svaret sier at steget
    «Notatene» i Min liste ikke finnes lenger, at det er slått sammen med
    «Mine notater», som nå sier «Notatene åpnes i kanten av siden, uansett
    hvor du er. Der står alle notatene samlet: ett kort per aksje, med
    signalet ved hver linje og hva som skjedde etterpå.», og at omvisningen
    har 29 steg i demoen og 28 i den ekte. Slått opp på origin/main
    (`5cc98ee8`) 07.12 kl. 10:52: `omvisningen()` i `src/hjelpetekster.py`
    gir 26 steg både i demoen og i den ekte versjonen (23 med «Notater» av),
    steget «Notatene» i Min liste finnes (linje 1004), og teksten i svaret
    står ikke i noen fil under `src/`, `tests/` eller `docs/` på noen gren,
    lokal eller på origin. Teksten er også en annen enn G10, som gruppen ga
    kl. 00:44 for det samme steget. *Forslag:* gruppen sier hvor den nye
    omvisningen ligger (en gren, eller hos rådet), og hvilken av de to
    tekstene for «Mine notater» som gjelder. Til det er avklart, bygges
    ingenting i 8.37c på svaret, og spørsmål 15 og 16 står åpne for den
    delen. 8.37a og 8.37b rører ikke stegene i omvisningen utover det som
    følger av at tenkt kjøp er borte.
    *Lagt til 2026-12-08 (beskjeden kl. 16:15 i `docs/ai-prompts/2026-12-08.md`):*
    løst. «De sju delene er den nye omvisningen og erstatter G10 og G11, slik
    at spørsmål 22 er løst.» Den nye omvisningen står i delene 1–6 og 10b i
    samme dagsfil, og 8.37c har nå egen spesifikasjon,
    `spec-8-37c-omvisningen.md`. Spørsmål 15 og 16, G10, G11 og
    akseptkriterium 24–27 får Rettet-linjer når 8.37c bygges.
27. **Hvor brukeren lander etter «Slett», når kortet er borte. (lav, hører
    til 8.37b)** Lagt til 07.12 etter svaret kl. 18:15, som sier at «Slett»
    og «Legg til» lander ved kortet (akseptkriterium 29). Etter «Slett»
    finnes ikke kortet. *Forslag:* brukeren lander der kortet sto: ved
    kortet som nå står på plassen, og ved toppen av «Mine notater» når det
    var det eneste. Spørsmålene 23–26 står i delen om 8.37a på grenen for
    8.37a.

### Svarene 07.12 kl. 10:49

Gruppens svar 07.12 kl. 10:49, alle etter rådets anbefaling. Hvert svar står
som en linje ved spørsmålet over.

- **De høye, 1–4, og 5:** ja til forslagene, med det svarene legger til ved
  4 og 5.
- **«De middels 6–14»** i svaret følger rekkefølgen spørsmålene ble lagt
  fram i, og er spørsmål 6, 7, 8, 9, 10, 13, 15, 19 og 20 her. Alle
  forslagene er godtatt. «Til 13» i svaret er spørsmål 19 (bildet), og «Til
  14» er spørsmål 20 (delingen).
- **De lave,** 11, 12, 14, 17, 18 og 21: forslagene er godtatt. Spørsmål 16
  er ikke godtatt, og det svaret sier om omvisningen, stemmer ikke med
  koden. Det står som spørsmål 22.
- **Rekkefølgen:** 8.37a bygges først og kan flettes så snart den er klar,
  så 8.37b og 8.37c. Delen med migreringen (8.37b) flettes på dagtid, utenom
  pausene, og bare etter at gruppen har sagt at de er ved maskinen.
  *Rettet 08.12 kl. 15:45 (gruppens svar, rådet anbefalte det):* svar 4 er
  rettet. Den ekte versjonen startes ikke på nytt samme dag som flettingen,
  men dagen etter, på dagtid og før kl. 22:15. Grunnen og rekkefølgen står
  ved spørsmål 4 og under «Migreringen».

### Delene etter svaret

| Del | Omfang | Status 07.12 |
|---|---|---|
| 8.37a | A og H under «Det som gjøres», akseptkriteriene 20–23, FR-209 som i spørsmål 13, hjelpen, rådordene, linja i `docs/brukertest.md` (spørsmål 17), og i demoen at de tenkte kjøpene ikke skrives og at teksten som nevner et tenkt kjøp, byttes (første del av spørsmål 18). Ingen migrering og ingen ny tabell. Tabellen `tenkt_kjoep`, radene og triggeren `notat_slett_tenkt_kjoep` står urørt; triggeren fjernes i 0017, i 8.37b. Bildene i `docs/appen/` tas ikke; de tas til slutt. | Bygges på grenen `story-8-37a-tenkt-kjoep-og-salg-tas-bort` |
| 8.37b | B–F, akseptkriteriene 1–19 og 28, migreringen 0017, FR-208, prøvekjøringen i spørsmål 5, demoen med ett kort med en linje, og regel 22 (spørsmål 14). Lagt til 07.12 etter svarene kl. 18:15 og 22:29: akseptkriteriene 29, 30 og 31 | Ikke startet |
| 8.37c | G, akseptkriteriene 24–27 | Ikke startet; venter på svaret på spørsmål 22 |

*Lagt til 2026-12-08:* spørsmål 22 er løst av beskjeden kl. 16:15. 8.37c er nå
hele omvisningen og har egen spesifikasjon, `spec-8-37c-omvisningen.md`, som
erstatter G og akseptkriteriene 24–27 her.

## Grenser

Ingen API-kall og ingen modell. Ingen nettverkskall i testene (AD-8).
Byggingen skjer i egen worktree og rører aldri `data/db/ose.db` (regel 22).
Ingen rå kurser eller volumer og ikke innholdet i ekte notater i sporede
filer (regel 16). `data/` og `.env` committes aldri. Aldri force-push.
Gjennomgangen med fire roller følger regel 25: et funn på middels eller over
som følger av et svar, står åpent til gruppen har svart.

## Kontroll

Bare dokumenter er endret. Dokumenttestene (`uv run pytest --dokumentene`)
kjøres på grenen før push, etter at spesifikasjonen, `epics.md`,
`sprint-status.yaml`, `docs/skjermene.md` og `docs/vurderingsmatrise.md` er
ført. Tallet står i PR-en.

## Det som ikke er funnet eller ikke er sjekket

- Bildet `notatkort-forslag.png` er ikke funnet (spørsmål 19).
- Den ekte basen er ikke lest. Hvor mange notater og tenkte kjøp den har nå,
  er ikke kjent utover det dagsfila 06.12 sier.
- At kveldsjobben migrerer basen, er lest i koden og skriptet, ikke prøvd.
- Datoen for svarene kl. 23:27, 23:28, 23:30 og 23:36 står ikke i
  instruksjonen.
- De eldre testene er talt med `grep`, ikke lest én for én.

## 8.37a: det som ble gjort (07.12)

Bygget på grenen `story-8-37a-tenkt-kjoep-og-salg-tas-bort`, fra
spesifikasjonsgrenen, med main flettet inn etter at 8.34 var flettet.
Ingen migrering og ingen ny tabell.

**Testene først.** `tests/test_tenkt_kjoep_tas_bort_8_37a.py` har 22 tester.
19 feilet før rettingen (kjørt 07.12 kl. 15:22). Én av de 19 var en vakt med
en feil i testen selv (et vanlig mellomrom foran %, der siden har et hardt),
som ble rettet før rettingen i koden. Testene setter gamle kjøp rett inn i
testbasen, som om de var notert før storyen.

**Koden.**
- Rutene `POST /aksje/<symbol>/notat/kjoep` og `…/notat/salg` er borte og gir
  404, med `_handelen`, `_sjekkene_paa_siden`, `_sluttkursen_etter`,
  `_kan_kjoepe`, `_aapne_kjoep` og kontekstprosessoren `_aapne_tenkte_kjoep`
  i `src/app.py`.
- `TenktKjoep` og `kontroller_sjekker` (`src/notater.py`), `Handelen`,
  `bygg_handelen` og `brikkene` (`src/etterpaa.py`) og `kjoepene`,
  `noter_kjoep` og `noter_salg` (`src/lagring_sqlite.py`) er borte.
- `POST /fjern` fjerner uten spørsmål, og malen `bekreft_fjern.html` er
  slettet. Avsnittene i `ferdig_liste.html` og `folg.html` er borte.
- `_notat.html` har ikke delen for kjøpet eller de to knappene, og
  stilreglene for `.tenkt` er borte fra `stil.css`.
- Demoen skriver ikke kjøp. Ett eksempel har ny tekst.
- Ingen fil under `src/` utenom `0012_notat.sql` nevner tabellen.

**Tekstene på sidene, ordrett.**

| Sted | Før | Nå |
|---|---|---|
| Innledningen over notatene på aksjesiden | «Notatene lagres på denne maskinen. Under hvert notat står hva aksjen, hovedindeksen og signalet gjorde etterpå, og et tenkt kjøp eller salg får den neste sluttkursen appen henter.» | «Notatene lagres på denne maskinen. Under hvert notat står hva aksjen, hovedindeksen og signalet gjorde etterpå.» |
| Innledningen over notatene i Min liste | «Alle notatene dine, den nyeste først. Nye notater skriver du på siden for aksjen, og her kan du notere et tenkt kjøp eller salg og slette, med de samme reglene. Under hvert står hva aksjen, hovedindeksen og signalet gjorde etterpå.» | «Alle notatene dine, den nyeste først. Nye notater skriver du på siden for aksjen, og her kan du slette. Under hvert står hva aksjen, hovedindeksen og signalet gjorde etterpå.» |
| Under «Notater» i Innstillinger | Teksten i punkt 8 under «Det som er slått opp» | «Dine egne notater på aksjesiden, samlet nederst i Min liste. Under hvert notat står hva aksjen og hovedindeksen gjorde etterpå, på kurs justert for utbytte. Appen sier aldri om noe var riktig. Av skjuler notatene, men sletter ingenting.» |
| Knappen ved et notat | «Slett», «Slett notatet og det tenkte kjøpet» eller «Slett notatet, kjøpet og salget» | «Slett» |
| Siden «Slett notatet?» | «Notatet om ⟨navn⟩ fra ⟨dato⟩ slettes, og det kan ikke angres.», og med et kjøp også «Det tenkte kjøpet ved notatet slettes også.» eller «Det tenkte kjøpet og salget ved notatet slettes også.» | Bare «Notatet om ⟨navn⟩ fra ⟨dato⟩ slettes, og det kan ikke angres.», og knappen «Slett» |
| Aksjesiden, for en aksje som fjernes | «⟨navn⟩ fjernes fra lista ved hentingen ⟨når⟩ og får ingen nye kurser, så et tenkt kjøp eller salg kan ikke noteres.» | «⟨navn⟩ fjernes fra lista ved hentingen ⟨når⟩ og får ingen nye kurser.» |
| Min liste og panelet, ved det nyeste notatet for en aksje som fjernes | Samme setning som på aksjesiden | «⟨navn⟩ fjernes fra lista ved hentingen ⟨når⟩ og får ingen nye kurser.» |
| Demonotatet om den andre demoaksjen | «Eksempel: høyt volum uten nyheter jeg vet om. Noterer et tenkt kjøp for å følge med.» | «Eksempel: høyt volum uten nyheter jeg vet om. Vil se om det varer.» |

Borte uten erstatning: «Noter et tenkt kjøp», «Noter et tenkt salg», delen
«Tenkt kjøp» og «Tenkt kjøp og salg» under «Etterpå», «Et tenkt kjøp eller
salg noteres fra siden for siste dag med kurser.», «Et tenkt kjøp eller salg
noteres med sjekkene for siste dag med kurser, så knappene står når …»,
merknadene «… er tatt ut av lista, så et tenkt kjøp eller salg kan ikke
noteres.» og «… har ingen kurser ennå, så et tenkt kjøp eller salg kan ikke
noteres.», siden før en aksje med et åpent kjøp fjernes, og avsnittene om et
åpent tenkt kjøp i «Bytt ut» og «Er du sikker?» for en ferdig liste.

**Dokumentene.** FR-209 står som tatt bort, som FR-108, med den gamle teksten
ordrett i `prd-endringslogg.md`; raden i §2, UJ-2, SM-10, konsekvensen om
ordene «kjøp» og «salg» og sporingen følger. `docs/hjelp.md` og `README.md`
er rettet der teksten står. `docs/brukertest.md` og `docs/ux-logg.md` har en
datert linje. Unntaket for ordene ved tenkt kjøp er tatt ut av
`tests/test_raadordene_9_12.py`.

**De eldre testene.** I `tests/test_notater.py` er testene for kjøp, salg,
regelen for sluttkursen og spørsmålet før fjerning tatt bort, og testene for
demoen, «Slett» og Min liste er skrevet om uten kjøpet.
`tests/test_notatpanel_8_27.py`, `tests/test_statusene_9_27.py` (AA3),
`tests/test_docker.py` (linja om README-en) og `tests/test_boersometer.py`
(en kommentar) følger. Testene som vokter tabellen og kolonnene i
`tenkt_kjoep`, står.

**Ikke gjort i 8.37a.**
- Bildene i `docs/appen/` og `docs/skjermene/` er ikke tatt på nytt, og
  tekstene under dem i `docs/appen/bilder.md` og `docs/skjermene.md` er ikke
  endret, fordi de beskriver bildene slik de er. Avtrykkene bak bildene er
  ikke regnet på nytt (spørsmål 24).
- `EXPERIENCE.md` i UX-designet, `docs/heuristisk-evaluering.md` og
  `CLAUDE.md` regel 22 nevner fortsatt tenkte kjøp. Regel 22 tas i 8.37b
  (spørsmål 14). De to andre er ikke rørt (spørsmål 25).
- Radene i `docs/kvalitetssikring.md` føres når storyen er flettet.

### Nye spørsmål etter 8.37a

23. **Linja om at aksjen fjernes. (lav)** Setningen på aksjesiden og i Min
    liste kom med 8.21 for å si hvorfor et kjøp ikke kunne noteres, og 9.27
    (AA1 og AA2) bestemte hvilken dag den sier. *Forslag, og slik det er
    bygget:* setningen står, uten leddet om kjøp og salg, fordi «Etterpå»
    stopper på siste dag med kurs for en aksje som fjernes. Alternativet er
    å ta den bort helt.
    *Svar 07.12 kl. 22:29 (gruppens svar, rådet anbefalte det):* linja står
    som bygget.
24. **Avtrykkene bak bildene. (middels)** Malene bak bildene er endret, og
    bildene av notatene viser fortsatt tenkt kjøp. Testene i
    `tests/test_docker.py` som sammenligner avtrykket av kildene med det som
    sto da bildet ble tatt, vil feile til bildene er tatt på nytt eller
    avtrykkene er regnet på nytt. *Forslag:* som i 9.18: avtrykkene regnes
    på nytt nå, med en kommentar som sier at bildene ikke er tatt på nytt og
    tas samlet etter 8.37c, og `docs/appen/bilder.md` får en linje om at tre
    bilder viser notatene slik de var. Alternativet er å ta de fire bildene
    av notatene på nytt alt i 8.37a.
    *Svar 07.12 kl. 22:29 (gruppens svar, rådet anbefalte det):* avtrykkene
    regnes på nytt nå, med kommentar om at bildene tas samlet etter 8.37c,
    og `docs/appen/bilder.md` får en linje om at bildene av notatene viser
    dem slik de var. Svaret er ført her; avtrykkene og linja er ikke gjort i
    denne commiten og tas når 8.37a tas opp igjen.
    *Utført 08.12 kl. 11:09:* avtrykkene i `tests/test_docker.py` er regnet
    på nytt etter at main med 8.36 er flettet inn, med en kommentar på hvert
    av de tre stedene om at bildene ikke er tatt på nytt og tas samlet etter
    8.37c. `docs/appen/bilder.md` har linja, som nevner de fire bildene av
    notatene. Teksten i `SLIK_NAAS_BILDET` om hvordan bildet av spørsmålet
    før sletting tas, sier nå «Slett», som knappen heter. Ingen bilder er
    tatt.
25. **`EXPERIENCE.md` og den heuristiske evalueringen. (lav)** Begge nevner
    «Noter et tenkt kjøp». *Forslag:* `EXPERIENCE.md` rettes når kortet er
    bygget (8.37b), så den beskriver notatene én gang, og evalueringen står
    som historikk.
    *Svar 07.12 kl. 22:29 (gruppens svar, rådet anbefalte det):*
    `EXPERIENCE.md` rettes i 8.37b, og evalueringen står som historikk. Ført
    som akseptkriterium 31 for 8.37b.
26. **Et gammelt kjøp slettes fortsatt med notatet. (lav)** Triggeren
    `notat_slett_tenkt_kjoep` fra 0012 står, fordi den bare kan fjernes med
    en migrering. Sletter brukeren et notat som har et gammelt kjøp, slettes
    raden i `tenkt_kjoep` med det, uten at siden sier det. Ingenting annet
    sletter radene. *Forslag:* la det stå til 0017 i 8.37b fjerner
    triggeren.
    *Svar 07.12 kl. 22:29 (gruppens svar, rådet anbefalte det):* la stå til
    8.37b, der migreringen fjerner regelen. Ført som akseptkriterium 30 for
    8.37b.

### Gjennomgangen av 8.37a (08.12)

Gjennomgangen med fire roller leste head-en `4cd2aec7`, etter at main med
8.35 og 8.36 var flettet inn: 0 høye, 0 på middels og 7 lave. Fire er
rettet, og tre står.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| AK1 | lav | FR-209 i `prd.md` og linja i `prd-endringslogg.md` sa at gamle kjøp står urørt i basen, og at ingen kode skriver tabellen. Regelen fra 0012 sletter raden for kjøpet når notatet slettes. | Rettet: kravet og den siste konsekvensen sier det, og endringsloggen har en ny linje 08.12 som viser til svaret på spørsmål 26. |
| TH1 | lav | `vis=min-liste-alle` i skjemaet for «Slett» på `/min-liste?vis=alle` var ikke testet etter at knappene for kjøp og salg ble tatt bort. | Rettet: `test_slettingen_fra_min_liste_med_alle_aksjene` i `tests/test_notater.py`. Den feilet da linja i `src/app.py` ble endret til alltid `"min-liste"`, og koden er satt tilbake. |
| TH2 | lav | Storyfila festet ikke hva som skjer med raden i `tenkt_kjoep` når et notat med et gammelt kjøp slettes. | Rettet: testen sier at raden er borte og den andre står, med en kommentar om at akseptkriterium 30 for 8.37b snur påstanden. |
| TH3 | lav | Testen som slår bryteren «Notater» av, sjekket ikke svaret og hentet ingen side etterpå. | Rettet: `POST /innstillinger` gir 303, og aksjesiden og Min liste hentes med bryteren av. |
| GT1 | lav | Et gammelt kjøp slettes med notatet uten at siden sier det. | Står: besvart 07.12 kl. 22:29 (spørsmål 26), og tas i 8.37b. |
| AK2 | lav | Avsnittet i `docs/hjelp.md` om at tenkt kjøp og salg er tatt bort, bruker ordene i en beskjed til brukeren. | Står som spørsmål 28 under. *Svar 08.12 kl. 11:58 (gruppens svar, rådet anbefalte det):* står til 8.37b skriver om avsnittet. |
| TH4 | lav | `test_eksemplene_har_tall_og_ett_aapent_og_ett_avsluttet_kjoep` heter nå `test_eksemplene_har_tall`, men står i `TATT_BORT` i `tests/test_kvalitetssikring.py` og ikke som omdøpt. | Står: delen om kjøpene, som det gamle navnet sier, er tatt bort fra testen, så den nye testen er ikke den vedlegget fra 17.10 viser til. *Svar 08.12 kl. 11:58 (gruppens svar, rådet anbefalte det):* står ført som tatt bort. |

28. **Beskjeden i hjelpen om at tenkt kjøp og salg er tatt bort. (lav)**
    Avsnittet i `docs/hjelp.md` sier «Tenkt kjøp og tenkt salg ved et notat
    er tatt bort», og bruker dermed ordene som ellers er borte fra sidene.
    *Forslag:* la det stå til 8.37b skriver om avsnittet om notatene.
    Alternativet er å ta setningen bort nå.
    *Svar 08.12 kl. 11:58 (gruppens svar, rådet anbefalte det):* beskjeden
    står til 8.37b skriver om avsnittet.

**Testene etter rettingene (08.12).** Storyfila,
`tests/test_notater.py`, `tests/test_prd_9_11.py`,
`tests/test_dokumenttestene.py` og hurtigtesten: 197 bestått.

## Flettet 08.12: 8.37a

PR #202 er squash-flettet i `3a1da493` tirsdag 08.12 kl. 12:11, låst til head-en `e443a951` (main med 8.36 og 8.35 flettet inn i grenen), etter instruksjonen 07.12 kl. 00:44 og gruppens svar 07.12 kl. 10:49 og 22:29 og 08.12 kl. 11:58, i `docs/ai-prompts/2026-12-07.md` og `2026-12-08.md`. CI var grønn i alle fire jobbene (run 48045034454). Tenkt kjøp og tenkt salg er tatt bort fra sidene: knappene, delen under «Etterpå», de to rutene (som nå gir 404) og siden som spurte før en aksje med et åpent kjøp ble fjernet. «Slett» heter bare «Slett». Ingen migrering: tabellen `tenkt_kjoep` og radene står, og ingen kode leser dem. Regelen i basen fra 0012 sletter fortsatt et gammelt kjøp når notatet slettes; det står til 8.37b, der 0017 fjerner regelen (gruppens svar kl. 22:29). FR-209 står som tatt bort i PRD-en, med den gamle teksten i endringsloggen. Gjennomgangen med fire roller hadde ingen funn på høy eller middels og 7 lave: fire er rettet, to står etter gruppens svar kl. 11:58, og ett tas i 8.37b. Lokalt er bare storyens tester og de berørte filene kjørt; hele settet er kjørt i CI. Bildene av notatene i `docs/appen/` viser dem slik de var og tas samlet etter 8.37c. Sidene er ikke sett i en nettleser. Storyen ble bygget av byggeagenter. 8.37b og 8.37c er ikke bygget, og spesifikasjonen står derfor fortsatt som `in-progress`.

## 8.37b: planen

Ført 08.12 kl. 13:20 (`date`), før noe er bygget. Bygges på grenen
`story-8-37b-notatkortet` i en egen worktree fra origin/main
(`2100154f`), fordi grenen har en ny migrasjon (regel 22). Ingen kjøring
rører `data/db/ose.db` eller kopiene; migreringen prøves bare på oppdiktede
baser i `tmp_path`. Prøvekjøringen mot en kopi (spørsmål 5) tas ikke av
byggingen.

**Slått opp i koden slik den står etter 8.37a:**

- `src/notater.py` har `Notat`, porten `Notatlager` (`notater`, `skriv`,
  `slett`), `rens`, `sorter` og `MinneNotatlager`. `SqliteNotatlager` i
  `src/lagring_sqlite.py` har i tillegg `alle_notater`, og skriver i en
  egen transaksjon (`_Transaksjon`).
- `bygg_etterpaa` i `src/etterpaa.py` regner «Etterpå» for ett notat og
  leser signalet for notatdagen og siste dag med `_dag` fra `historikk.py`.
- `src/app.py`: `POST /notat` (panelet med valg av aksje),
  `POST /aksje/<symbol>/notat` og `…/notat/slett`; `_notatene` og
  `_alle_notatene` bygger `_Notatet` per notat; `_tilbake_til_notatene`
  sender til `#mine-notater` eller `#notatpanel`, ikke til et kort.
- Malene: `_notat.html` (makroen `notatet`), `_notatpanel.html`,
  `bekreft_slett_notat.html`, delen «Mine notater» i `aksje.html` (skjemaet,
  de to nyeste og «Vis alle (N)») og i `index.html`.
- `src/static/hjelp.js`: panelet åpnes når adressen ender på `#notatpanel`.
- `0012_notat.sql`: `notat`, `tenkt_kjoep` og triggeren
  `notat_slett_tenkt_kjoep`. Løperen (`src/migrering.py`) avviser bare
  transaksjonsord i en fil; `DROP TRIGGER` går gjennom.
- `SqliteMinlistelager.merk` setter stjernen med
  `INSERT … ON CONFLICT (symbol) DO NOTHING` i sin egen transaksjon, så
  «Lagre og følg med» må skrive begge radene selv for å være én transaksjon.
- `DEMONOTATER` i `src/demo.py` har fire notater, to på samme aksje.

**Rekkefølgen:**

1. Testene som feiler, i `tests/test_notatkortet_8_37b.py`, i egen commit.
2. Migreringen `0017_notatlinje.sql`: triggeren `notat_slett_tenkt_kjoep`
   fjernes først, så tabellen `notatlinje`, flyttingen av de senere
   notatene, den unike indeksen på `notat (symbol)` og triggerne. Testene
   som teller migrasjoner, følger.
3. Porten og lagrene: `Notatlinje`, `Kort`, `kort`, `alle_kort`,
   `legg_til` og `skriv` med stjernen i samme transaksjon.
4. Kortet på sidene: `bygg_kortet` i `etterpaa.py`, malene, rutene
   («Legg til», de to knappene, kvitteringen, «Slett» med linjene) og
   landingen ved kortet, med skriptet for panelet.
5. Demoen: ett kort med én linje.
6. Dokumentene: FR-208 med endringsloggen, hjelpen, `EXPERIENCE.md`,
   regel 22, og avtrykkene bak bildene regnet på nytt (bildene tas samlet
   etter 8.37c).

Spørsmål 27 (lav) har ikke fått svar. Det bygges etter forslaget: etter
«Slett» lander brukeren ved kortet som står på plassen, og ved toppen av
«Mine notater» når kortet var det eneste.

## 8.37b: det som ble gjort (08.12)

Ført 08.12 kl. 14:07 (`date`). Bygget på grenen `story-8-37b-notatkortet`, i
en egen worktree fra origin/main (`2100154f`). **Ikke flettet.** Delen har en
migrering, og flettes ikke før gruppen har tatt en kopi av basen og sagt ja
(svaret på spørsmål 4). Prøvekjøringen mot en kopi av den ekte basen
(spørsmål 5) er ikke gjort av byggingen. Ingen kjøring har rørt eller lest
`data/db/ose.db` eller kopiene.

**Testene først.** `tests/test_notatkortet_8_37b.py` har 61 tester. 55 feilet
før rettingen (kjørt 08.12, før commiten `fafd31d8`). De 6 som besto, er
vakten mot stier under `data/`, de fire ugyldige notatene som alt ble avvist,
og ett tilfelle av landingen som alt holdt («Slett» på aksjesiden og det
eneste kortet i panelet). To påstander i `tests/test_tenkt_kjoep_tas_bort_8_37a.py`
er snudd etter akseptkriterium 30, og feilet til 0017 fantes.

**Migreringen `src/migrasjoner/0017_notatlinje.sql`, steg for steg.** Løperen
kjører fila i én transaksjon, så enten skjer alt eller ingenting.

1. `DROP TRIGGER notat_slett_tenkt_kjoep`. Regelen fra 0012 som slettet et
   tenkt kjøp sammen med notatet, fjernes først, så flyttingen i steg 4 ikke
   sletter noe i `tenkt_kjoep`. Tabellen `tenkt_kjoep` og radene i den røres
   ikke av noen setning i fila.
2. `CREATE TABLE notatlinje (id, notat, dato, tekst, laget)`, med de samme
   kontrollene for dato, tekst (1–280 tegn) og tidspunkt som `notat` har, og
   indeksen `notatlinje_notat (notat, dato, laget)`.
3. For hver aksje er det eldste notatet (lavest `dato`, så `laget`, så `id`)
   kortets første, og blir stående i `notat` uendret. «Det eldste» er altså
   notatet med lavest notatdato, ikke det som ble skrevet først: er et
   senere skrevet notat ført på en tidligere dag, blir det kortets første
   (gjennomgangen 08.12, GT4, spørsmål 41). Da har ingen linje en dag før
   kortets.
4. De andre notatene på samme aksje kopieres til `notatlinje` med sin egen
   `dato`, `tekst` og `laget`, og `notat` satt til id-en til det eldste. Så
   slettes de fra `notat`. Ingen tekst, dato eller tidspunkt endres.
5. `CREATE UNIQUE INDEX notat_ett_kort ON notat (symbol)`: basen godtar ikke
   to kort på samme aksje.
6. Triggere: en linje må høre til et notat som finnes
   (`notatlinje_kjent_notat_insert`), og kan ikke ha en dag før notatets
   (`notatlinje_ikke_foer_notatet_insert`). Slettes notatet, slettes linjene
   (`notat_slett_linjene`). Ingen kolonne i `notat` kan endres
   (`notat_endres_ikke`: `id`, `symbol`, `dato`, `tekst` og `laget`), og
   ingenting i en linje kan endres (`notatlinje_endres_ikke`).
   *Rettet 2026-12-08 (gjennomgangen, BL1):* regelen dekket `id`, `dato` og
   `tekst`, og har fått `symbol` og `laget` før fila er kjørt mot en ekte
   base.

Det som endrer seg for notatene som finnes: «Etterpå» for de senere notatene
på en aksje regnes fra dagen for det første, ikke fra deres egen dag (svaret
på spørsmål 2). Signalet for dagen de ble skrevet, står fortsatt ved dem.

Prøvd på oppdiktede baser i `tmp_path`, bygget med 0001–0016: en aksje med
tre notater på ulike dager, en med to samme dag og ulik `laget`, en med ett,
en med et åpent tenkt kjøp, en der det seneste notatet har kjøp og salg, og
en base uten notater. Etter 0017: 9 tekster før og 9 etter (5 kort og 4
linjer), hver `(symbol, dato, tekst, laget)` nøyaktig én gang; `tenkt_kjoep`
har de samme to radene; triggeren er borte, og kjøpet står når notatet
slettes; en ny kjøring gjør ingenting; og en kopi av fila med en setning som
feiler til slutt, lar basen stå på versjon 16 med alt som før.
*Rettet 2026-12-08 (gjennomgangen, TH1):* testbasen har nå også tilfellene
i punkt 2 under «Hvordan migreringen prøves», så tallene er 15 tekster før
og 15 etter (8 kort og 7 linjer). `tenkt_kjoep` har de samme to radene.

**Koden.**
- `src/notater.py`: `Notatlinje`, `Kort` og `HarKort`. Porten har `kort`,
  `alle_kort` og `legg_til`, og `skriv` tar `foelg`. `SqliteNotatlager`
  skriver notatet og stjernen i samme transaksjon.
- `src/etterpaa.py`: `bygg_kortet` gir «Etterpå» fra det første notatet,
  signalet for hver linje og signalet nå. Signalet leses fra `vurdering`.
- `src/app.py`: ny rute `POST /aksje/<symbol>/notat/linje`. `POST /notat` og
  `POST /aksje/<symbol>/notat` tar `foelg=1`, og legger teksten til som en
  linje når aksjen alt har et kort. `_tilbake_til_notatene` sender til
  kortet (`#notatkort-<symbol>`, og `#notatpanel-kort-<symbol>` fra panelet)
  etter «Legg til» og «Avbryt», og etter «Slett» til kortet som står på
  plassen. Etter lagring av et nytt notat har adressen `lagret=<symbol>`,
  med `,stjerne` når aksjen fikk stjerne og `,panel` når skjemaet sto i
  panelet, og siden viser kvitteringen når aksjen har et kort.
  *Rettet 2026-12-08 (gjennomgangen, GT1 og GT6):* verdien var `lagret=1`,
  eller symbolet når aksjen fikk stjerne, og kvitteringen ble vist uten at
  siden så etter om noe var lagret, både i delen på aksjesiden og i
  panelet. «Lagre og følg med» gir nå stjernen også når teksten blir en
  linje, i samme transaksjon (`legg_til` tar `foelg`).
- Malene `_notat.html`, `_notatpanel.html`, `aksje.html`, `index.html` og
  `bekreft_slett_notat.html`, stilen, og skriptet for panelet, som åpner
  panelet og ruller til kortet.
- «Vis alle (N)» for notatene på aksjesiden og `alle=1` er borte, fordi
  aksjen har ett kort.
- Demoen: det andre eksemplet på samme aksje er en linje i kortet, så demoen
  har ett kort med en linje og to uten.

**Tekstene på sidene, ordrett.** «G» er gruppens ord, «S» er forslag i
spesifikasjonen som gruppen godtok 07.12 kl. 10:49, og «B» er valgt ved
byggingen (spørsmål 30).

| Sted | Teksten | Fra |
|---|---|---|
| Knappene ved skrivefeltet, på aksjesiden og i panelet | «Lagre notatet» og «Lagre og følg med» | G |
| Under feltet for et nytt notat | «Notatet lagres når du trykker en av knappene.» | S |
| Over kortet etter lagring | «Notatet er lagret.» | S |
| Over kortet etter «Lagre og følg med» | «Notatet er lagret, og ⟨navn⟩ har fått stjerne i Min liste.» | S |
| Knappen i kortet | «Legg til» | G |
| Nederst i kortet | «Signalet nå:» | G |
| Nederst i kortet, når aksjen ikke har kurs fra siste dag i basen | «Signalet siste dag med kurs, ⟨ukedag⟩ ⟨dato⟩:» | S |
| Over kortene, i ingressen | «Ved hver linje står signalet den dagen du skrev, og nederst signalet nå, så du ser hva som har endret seg.» | S |
| Kortet med mer enn tre linjer | «Vis alle linjene (⟨N⟩)» | S |
| Kortet på aksjesiden, når siden viser en dag før notatet | «En linje kan ikke få en dag før notatet. Velg ⟨dato⟩ eller senere.» | S |
| Siden «Slett notatet?», med én linje | «Notatet om ⟨navn⟩ fra ⟨dato⟩ og linja som er lagt til, slettes, og det kan ikke angres.» | S |
| Siden «Slett notatet?», med flere linjer | «Notatet om ⟨navn⟩ fra ⟨dato⟩ og de ⟨N⟩ linjene som er lagt til, slettes, og det kan ikke angres.» | S |
| Ingressen på aksjesiden | «Notatene lagres på denne maskinen. Under notatet står hva aksjen og hovedindeksen gjorde etterpå.», og så setningen over | B |
| Ingressen i Min liste | «Alle notatene dine, ett kort per aksje, med det du skrev sist, øverst. Nye notater skriver du på siden for aksjen, og her kan du legge til en linje og slette. Under notatet står hva aksjen og hovedindeksen gjorde etterpå.», og så setningen over | B |
| Ledeteksten ved «Legg til» | «Ny linje, med datoen ⟨ukedag⟩ ⟨dato⟩.», og i Min liste og panelet «Ny linje om ⟨navn⟩, med datoen ⟨ukedag⟩ ⟨dato⟩.» | B |
| Kortet på aksjesiden, når siden viser en dag uten kurs | «En linje får dagen siden viser, og ⟨ukedag⟩ ⟨dato⟩ har ingen kurs for ⟨navn⟩. Velg en børsdag med kurs for å legge til en linje.» | B |
| Ledeteksten i panelet med valg av aksje | «Notatet får siste dag med kurs for aksjen du velger. Har aksjen alt et notat, legges teksten til som en linje i kortet.» | B |

Borte: «Vis alle (⟨N⟩)» under de to nyeste notatene, og linjene «Signalet
⟨ukedag⟩ ⟨dato⟩:» under «Etterpå», som er erstattet av signalet ved notatet
og «Signalet nå:».

**Dokumentene.** FR-208 er skrevet som gjeldende tekst, med den gamle teksten
ordrett i `prd-endringslogg.md`, og FR-209 sier at et gammelt kjøp står når
notatet slettes. `docs/hjelp.md` er skrevet om der teksten står, og beskjeden
om at tenkt kjøp og salg er tatt bort, er ute (svaret 08.12 kl. 11:58).
`EXPERIENCE.md` er rettet (akseptkriterium 31). Regel 22 i `CLAUDE.md` har
en Lagt til-linje (spørsmål 14). `prd-sporing.md`, `docs/skjermene.md`,
`epics.md`, `docs/ux-logg.md` og `docs/appen/bilder.md` har storyen.

**De eldre testene.** `tests/test_notater.py`, `tests/test_notatpanel_8_27.py`,
`tests/test_hoppene_8_36.py` (H14 og H15), `tests/test_kom_i_gang_8_29.py`,
`tests/test_maalene_8_31.py`, `tests/test_ettertid_2_17.py` og
`tests/test_eksdato_2_14.py` følger kortet, og hver rettet test har en
Rettet-linje. Ingen test er tatt bort eller har fått nytt navn. Testene som
teller migrasjoner, sier 17. Avtrykkene bak bildene i `tests/test_docker.py`
er regnet på nytt, og bildene er ikke tatt (svaret på spørsmål 24).

**Ikke gjort i 8.37b.**
- Prøvekjøringen av migreringen mot en midlertidig kopi av en kopi av den
  ekte basen (spørsmål 5). Den tas før flettingen.
- Bildene i `docs/appen/` og `docs/skjermene/` er ikke tatt på nytt. De tas
  samlet etter 8.37c.
- Radene i `docs/kvalitetssikring.md` føres når delen er flettet, som for
  8.37a.
- Gjennomgangen med fire roller er ikke tatt. *Rettet 2026-12-08:*
  gjennomgangen er tatt, se «Gjennomgangen av 8.37b (08.12)» nederst.
- Hele testsettet og `--dokumentene` er ikke kjørt lokalt, bare filene som
  er nevnt over og hurtigtesten. CI kjører resten.
- Sidene er ikke prøvd for hånd i en nettleser. Landingen er målt i en
  nettleser uten vindu i testene, i 1366 og 390 px, og bilder av kortet
  fra en midlertidig demobase er sett på under byggingen, uten at de er lagt
  i repoet.
- Omvisningen (8.37c) er ikke rørt. Stegene om notatene har de gamle
  tekstene.
- `docs/vurderingsmatrise.md` og `ARCHITECTURE-SPINE.md` er ikke endret.
- Andre steder i `EXPERIENCE.md` som viser til `bekreft_fjern.html`, som ble
  slettet i 8.37a, er ikke rettet.

### Nye spørsmål etter 8.37b

29. **Knappenavnet «Lagre og følg med» og rådlista. (middels)** «følg med»
    står på rådlista i FR-603 (lagt til i 10.10 for KI-tekstene), og testen
    for NFR-06 i `tests/test_raadordene_9_12.py` går gjennom alle malene.
    Knappenavnet er gruppens (G2), så testen feilet på de tre skjemaene.
    *Slik det er bygget, for at knappen kan stå:* testen har et unntak som
    bare dekker hele knappenavnet «Lagre og følg med», med tester for at
    «følg med» ellers stoppes og at navnet er i bruk. *Forslag:* unntaket
    står, fordi knappen gir aksjen stjerne og ikke er noe appen anbefaler.
    Alternativet er et annet navn på knappen, for eksempel «Lagre og gi
    stjerne». Etter regel 25 står funnet åpent til gruppen har svart.
    *Svar 08.12 kl. 15:27 (gruppens svar, rådet anbefalte det):* unntaket for knappenavnet står.
30. **Tekstene som er valgt ved byggingen. (lav)** De fem radene merket «B»
    i tabellen over. *Forslag:* de står som bygget.
31. **Linja under feltet når bare én knapp står. (lav)** For en aksje som
    alt har stjerne, står bare «Lagre notatet», men linja sier fortsatt
    «Notatet lagres når du trykker en av knappene.» *Forslag:* la den stå,
    fordi ordlyden er godtatt. Alternativet er «Notatet lagres når du
    trykker knappen.» når bare én står.
32. **Kvitteringen ligger i adressen. (lav)** Etter lagring har adressen
    `lagret=1`, eller symbolet. Skriptet tar det bort fra adresselinja, så
    kvitteringen ikke kommer igjen når siden lastes på nytt. Uten skript
    står den til brukeren går videre. «Legg til» har ingen kvittering:
    siden står ved kortet med den nye linja. *Forslag:* står som bygget.
    *Lagt til 2026-12-08 (gjennomgangen, GT6):* verdien er nå
    `lagret=<symbol>`, med `,stjerne` og `,panel`, og kvitteringen vises
    bare når aksjen har et kort (og stjerne, når kvitteringen sier det), og
    bare der skjemaet sto. Adressen alene gir ingen kvittering for en aksje
    uten kort. Spørsmålet om «Legg til» uten kvittering er spørsmål 38.
33. **«Lagre og følg med» i panelet med valg av aksje. (lav)** Der velges
    aksjen i en liste, så siden vet ikke om aksjen har stjerne, og knappen
    står alltid. Har aksjen alt stjerne, lagres bare notatet, og
    kvitteringen sier «Notatet er lagret.» *Forslag:* står som bygget.
34. **En tekst sendt som nytt notat for en aksje som har et kort. (lav)**
    Det kan skje fra en gammel fane. Teksten blir en linje i kortet, i
    stedet for å bli avvist, så den ikke går tapt. *Forslag:* står som
    bygget. *Lagt til 2026-12-08 (gjennomgangen, GT1 og GT5):* med «Lagre og
    følg med» får aksjen da også stjernen. Unntaket står i spørsmål 39.
    *Lagt til 2026-12-08 (gruppens svar kl. 15:27 på spørsmål 37 og 39):* to
    unntak. Er dagen i skjemaet før dagen for kortets første notat, er
    svaret 400, og teksten lagres ikke. Er teksten og dagen lik kortets
    nyeste tekst, lagres ingenting, og svaret er som etter den første
    posten.
35. **Gamle rader i `tenkt_kjoep` etter migreringen. (lav)** En rad for et
    kjøp ved et notat som blir en linje, peker etterpå på en id som ikke
    finnes i `notat`, og SQLite kan gi samme id til et nytt notat senere.
    Ingen kode leser tabellen, og radene er urørt, som svaret på spørsmål 3
    sier. *Forslag:* la stå. Vil gruppen ha tabellen bort, er det en egen
    migrasjon.
36. **«Signalet nå:» og siste dag i basen. (lav)** Kortet sier «Signalet
    nå:» når aksjens siste dag med kurs er siste dag noen aksje i lista har
    kurs for, og ellers «Signalet siste dag med kurs, ⟨ukedag⟩ ⟨dato⟩:».
    Svaret på spørsmål 11 sier «siste børsdag»; her er det lest som siste
    dag i basen. *Forslag:* står som bygget.
37. **En dobbel post gir en lik linje som ikke kan fjernes for seg.
    (middels, GT2 i gjennomgangen)** Et dobbeltklikk på «Lagre notatet»
    sender skjemaet to ganger: den første posten lager kortet, og den andre
    blir en linje med samme tekst (spørsmål 34). Et dobbeltklikk på «Legg
    til» gir to like linjer. En linje kan ikke slettes for seg (spørsmål
    8), så den like linja blir stående til hele kortet slettes. *Forslag:*
    en post avvises stille, med samme svar som den første fikk, når teksten
    er lik kortets nyeste tekst med samme dag for samme aksje.
    *Alternativ:* knappen slås av ved innsending med skriptet; det virker
    ikke uten skript. Ikke bygget, og oppførselen i dag er ikke festet i en
    test (TH3). Etter regel 25 står funnet åpent til gruppen har svart.
    *Svar 08.12 kl. 15:27 (gruppens svar, rådet anbefalte det):* bygges som foreslått. *Bygget i `659fbd73`:* et trykk med lik
    tekst, samme dag og samme aksje som kortets nyeste tekst (linja som ble
    skrevet sist, eller det første notatet når kortet ikke har linjer)
    lagrer ingenting, og brukeren får samme omdirigering og samme
    kvittering som etter det første trykket. Det gjelder «Lagre notatet»,
    «Lagre og følg med» og «Legg til». Teksten sammenlignes slik den lagres,
    etter `rens()`. Sjekken står i samme transaksjon som innsettingen i
    `SqliteNotatlager.legg_til`, og transaksjonen tar skrivelåsen først
    (`BEGIN IMMEDIATE`). Samme tekst en annen dag, en annen tekst samme dag,
    og samme tekst som en eldre linje som ikke er den nyeste, lagres.
    Stjernen settes ikke av en post som avvises; etter «Lagre og følg med»
    to ganger står stjernen fra det første trykket, og kvitteringen om
    stjernen vises når aksjen har stjerne.
38. **En linje med en tidligere dag enn de andre linjene, og «Legg til»
    uten kvittering. (middels, GT3 i gjennomgangen)** Linjene i kortet står
    etter dagen sin. Legges en linje til med en tidligere dag enn linjene
    som alt står der, for eksempel fra aksjesiden med «Velg dag», havner
    den ikke nederst, og med mer enn tre linjer kan den bli skjult bak «Vis
    alle linjene (N)». «Legg til» har ingen kvittering, så det ser ut som
    ingenting ble lagret. *Forslag:* linjene vises i den rekkefølgen de ble
    skrevet (`laget`), hver med datoen sin, så en ny linje alltid står
    nederst og synes. *Alternativ:* datorekkefølgen beholdes, og «Vis alle
    linjene» åpnes når den nye linja ligger der. Ikke bygget. Etter regel
    25 står funnet åpent til gruppen har svart.
    *Svar 08.12 kl. 15:27 (gruppens svar, rådet anbefalte det):* bygges som foreslått. *Bygget i `2334f463`:* linjene sorteres
    etter `laget`, så `id`, med datoen sin ved hver, så en ny linje alltid
    står nederst og er blant de tre som vises; «Vis alle linjene (N)»
    skjuler de som ble skrevet først. `Kort.sist` følger når det sist ble
    skrevet i kortet, så kortet «du skrev i sist», står øverst i Min liste
    og panelet. «Legg til» har fortsatt ingen kvittering; siden står ved
    kortet med den nye linja nederst. `docs/hjelp.md` og FR-208 sier «de
    tre nyeste linjene» og «det med den nyeste teksten først», og er ikke
    endret. 0017 er ikke endret: indeksen `notatlinje_notat` brukes fortsatt
    til å finne linjene for et kort.
39. **En gammel fane som sender et nytt notat med en dag før kortets.
    (lav, GT5 i gjennomgangen)** Spørsmål 34 sier at teksten blir en linje.
    Er dagen i skjemaet før dagen for kortets første notat, kan den ikke
    bli en linje (akseptkriteriet om at en linje ikke har en dag før
    notatet), og svaret er 400 uten at teksten lagres. *Forslag:* unntaket
    føres ved spørsmål 34, og koden står.
    *Svar 08.12 kl. 15:27 (gruppens svar, rådet anbefalte det):* står som foreslått. Unntaket er ført ved spørsmål 34.
40. **Id-er brukes om igjen. (lav, BL2 i gjennomgangen)** SQLite kan gi et
    nytt kort samme id som et som er slettet. «Slett» i en gammel fane,
    med id-en til et kort som er slettet, kan da slette et nytt kort for
    samme aksje. *Forslag:* la stå. Roten er den samme som i spørsmål 35.
    *Svar 08.12 kl. 15:27 (gruppens svar, rådet anbefalte det):* står som foreslått.
41. **«Det eldste» notatet er det med lavest notatdato. (lav, opplysning,
    GT4 i gjennomgangen)** Migreringen velger kortets første notat etter
    `dato`, så `laget`, så `id` (svaret på spørsmål 2), ikke etter når det
    ble skrevet. Et notat som ble skrevet senere, men ført på en tidligere
    dag, blir kortets første. Det er ført ved migreringen i «8.37b: det som
    ble gjort», steg 3, og testbasen har tilfellet. Ingenting å avgjøre med
    mindre gruppen vil ha det annerledes.
    *Svar 08.12 kl. 15:27 (gruppens svar, rådet anbefalte det):* står som foreslått.

Spørsmål 27 (lav) har ikke fått svar og er bygget etter forslaget: etter
«Slett» i Min liste og i panelet lander brukeren ved kortet som står på
plassen, altså det under i lista, eller det over når kortet sto nederst, og
ved toppen av «Mine notater» eller panelet når det var det eneste. På
aksjesiden er kortet det eneste, og siden går til toppen av «Mine notater».

**Merk for flettingen.** Fra main migrerer både kveldsjobben, webserveren
ved start og `src/eksdato.py` når en dato godtas (regel 22). Den første av
dem som kjører etter flettingen, kjører 0017 mot den ekte basen.
*Rettet 08.12 kl. 15:45 (gruppens svar):* rekkefølgen for flettingen og
omstarten står under «Migreringen». Den ekte versjonen startes ikke på nytt
samme dag som flettingen.

### Gjennomgangen av 8.37b (08.12)

Ført 08.12 kl. 14:43 (`date`). Gjennomgangen leste head-en `850d1f7f`: 0 høye,
4 på middels og 9 lave. To på middels og fem lave er rettet på grenen, to på
middels står åpne som spørsmål 37 og 38 til gruppen (regel 25), og fire lave
står: tre er ført som spørsmål 39–41 med forslag, og TH3 venter på svaret på
spørsmål 37. Ingen grad er satt ned.

*Lagt til 2026-12-08 kl. 15:40 (gruppens svar kl. 15:27):* gruppen har svart
på spørsmål 29 og 37–41. GT2, GT3 og TH3 er rettet etter svaret, og GT4, GT5
og BL2 står som foreslått. Alle de fire på middels er dermed rettet, og
ingen funn på middels eller høyt står åpne. Tabellen viser utfallet nå.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| GT1 | middels | «Lagre og følg med» for en aksje som alt har et kort (panelet med valg av aksje, eller en gammel fane) ga en linje, men ingen stjerne, mot FR-208. | Rettet i `6cbbc054`: `legg_til` tar `foelg` og setter stjernen i samme transaksjon som linja. Kvitteringen er den som alt sto for stjernen: «Notatet er lagret, og ⟨navn⟩ har fått stjerne i Min liste.» |
| GT2 | middels | En dobbel post gir en lik linje som ikke kan fjernes for seg. | Rettet etter gruppens svar 08.12 kl. 15:27 (spørsmål 37), i `659fbd73`: en post med lik tekst, samme dag og samme aksje som kortets nyeste tekst lagrer ingenting og får samme svar som den første. |
| GT3 | middels | En linje med en tidligere dag enn de andre linjene havner ikke nederst og kan bli skjult bak «Vis alle linjene (N)», og «Legg til» har ingen kvittering. | Rettet etter gruppens svar 08.12 kl. 15:27 (spørsmål 38), i `2334f463`: linjene står i den rekkefølgen de ble skrevet, så en ny linje står nederst og synes, og kortene står etter når det sist ble skrevet i dem. |
| TH1 | middels | I alle radene i testbasen fulgte `dato` og `laget` hverandre, så nøkkelen i 0017 kunne byttes til `(laget, id)` uten at en test feilet. | Rettet i `31b35d35`: testbasen har en aksje der et senere skrevet notat har en tidligere dag, to notater med lik dato og lik `laget`, en aksje som er tatt ut, en tekst på 280 tegn og en med linjeskift og æøå, og en test leser den migrerte basen gjennom `SqliteNotatlager`. Med nøkkelen `(laget, id)` i 0017 feilet fire tester, blant dem `test_det_eldste_er_notatet_med_lavest_dato`, og fila er satt tilbake. |
| GT4 | lav | «Det eldste» notatet er det med lavest notatdato, ikke det som ble skrevet først. | Opplysning: ført ved migreringen (steg 3) og som spørsmål 41. Svar 08.12 kl. 15:27: står. |
| GT5 | lav | En gammel fane som sender et nytt notat med en dag før kortets dag, får 400, og teksten lagres ikke, mens spørsmål 34 sier at teksten blir en linje. | Står etter gruppens svar 08.12 kl. 15:27 (spørsmål 39): unntaket er ført ved spørsmål 34. |
| GT6 | lav | Kvitteringen kunne forfalskes: `/?lagret=<symbol>` viste «Notatet er lagret, og ⟨navn⟩ har fått stjerne …» uten at noe var lagret, og den sto to steder med `role="status"` når panelet var åpent på aksjesiden. | Rettet i `daae6b19`: verdien er `lagret=<symbol>` med `,stjerne` og `,panel`, og kvitteringen vises bare når aksjen har et kort, har stjerne når den sier det, og er aksjen siden viser, og bare der skjemaet sto. |
| BL1 | lav | Regelen `notat_endres_ikke` i 0017 dekket `id`, `dato` og `tekst`, men ikke `symbol` og `laget`. | Rettet i `853553cc`, før fila er kjørt mot en ekte base: `BEFORE UPDATE OF id, symbol, dato, tekst, laget ON notat`. Testene prøver `UPDATE` av hver kolonne i `notat` og `notatlinje`. |
| BL2 | lav | Id-er brukes om igjen, så «Slett» i en gammel fane kan slette et nytt kort for samme aksje. | Står etter gruppens svar 08.12 kl. 15:27 (spørsmål 40). |
| BL3 | lav | `kort()` leste alle linjene i `notatlinje` for å bygge ett kort. | Rettet i `bcf75e21`: linjene leses for det ene kortet. Indeksen `notat_symbol` fra 0012 står, fordi gamle migrasjoner ikke endres. |
| TH2 | lav | Unntaket for «Lagre og følg med» i `tests/test_raadordene_9_12.py` gjaldt strengen hvor som helst, og linja som skulle vise at unntaket er smalt, besto bare fordi setningen også hadde et annet rådord. | Rettet i `40feb6dc`: unntaket gjelder bare hele innholdet i en `<button>` eller verdien på en knapp, og testlinja har bare «følg med». Svar 08.12 kl. 15:27 på spørsmål 29: unntaket står. |
| TH3 | lav | Ingen test fester hva som skjer ved en dobbel post. | Rettet etter gruppens svar 08.12 kl. 15:27 (spørsmål 37), i `659fbd73`: `TestDobbelPost` i storyfila har ti tester for dobbel post. |
| AK1 | lav | «Migreringen» punkt 2 lovet en aksje som er tatt ut, som testbasen ikke hadde, og linjenumrene til `src/migrering.py` var gale. | Rettet: testbasen har aksjen (TH1), og linjenumrene er slått opp: kontrollen av to filer med samme nummer på linje 165–166, og `BEGIN IMMEDIATE` på linje 117. |

**Testene etter rettingene (08.12).** `tests/test_notatkortet_8_37b.py` har
100 tester. Storyfila, `tests/test_notater.py`,
`tests/test_notatpanel_8_27.py`, `tests/test_raadordene_9_12.py`,
`tests/test_migrering.py`, `tests/test_dokumenttestene.py`,
`tests/test_skjermene_9_26.py`, hurtigtesten og `tests/test_ruff.py`: 463
bestått. Avtrykk-testene i `tests/test_docker.py`: 25 bestått, og avtrykkene
er regnet på nytt etter hver endring i `src/`. `tests/test_hoppene_8_36.py`
ble kjørt etter GT6, fordi to tester der fester adressen etter lagring, og
besto. Hele testsettet og `--dokumentene` er ikke kjørt lokalt; CI kjører
resten.

**Testene etter svarene (08.12 kl. 15:40).** De 14 nye testene (10 for
spørsmål 37 og 4 for spørsmål 38, med de to utgavene av porten talt hver
for seg) feilet alle før rettingen. Én eldre test i storyfila,
`test_kortet_linjene_og_slettingen`, er rettet etter den nye rekkefølgen og
har en Rettet-linje. `tests/test_notatkortet_8_37b.py` har 114 tester.
Storyfila, `tests/test_notater.py`, `tests/test_notatpanel_8_27.py`,
`tests/test_hoppene_8_36.py`, `tests/test_dokumenttestene.py`, hurtigtesten
og `tests/test_ruff.py`: 490 bestått. Avtrykk-testene i
`tests/test_docker.py`: 25 bestått, med avtrykkene regnet på nytt.
`src/migrasjoner/0017_notatlinje.sql` er ikke endret av svarene. Hele
testsettet og `--dokumentene` er ikke kjørt lokalt; CI kjører resten.

## Flettet 08.12: 8.37b

PR #203 er squash-flettet i `38c69e69` tirsdag 08.12 kl. 16:04, låst til head-en `0fae9f4e`, etter gruppens ja kl. 16:02 og svarene 07.12 kl. 10:49, 18:15 og 22:29 og 08.12 kl. 15:27 og 15:45, i `docs/ai-prompts/2026-12-07.md` og `2026-12-08.md`. CI var grønn i alle fire jobbene (run 48084397823). Notatene er ett kort per aksje: det første notatet, linjene som er lagt til med «Legg til» i den rekkefølgen de ble skrevet, «Etterpå» fra det første notatet, «Signalet nå:», og «Slett» som sletter kortet med linjene. Skjemaet har «Lagre notatet» og «Lagre og følg med», som også gir aksjen stjerne. Et trykk med lik tekst og dag som kortets nyeste lagrer ingenting. Migreringen `0017_notatlinje.sql` fjerner regelen som slettet et gammelt tenkt kjøp med notatet, lager tabellen for linjene, lar notatet med lavest dato per aksje stå og flytter de andre til linjer, og holder på ett kort per aksje; tabellen `tenkt_kjoep` og radene røres ikke. Prøvekjøringen 08.12 kl. 15:54 mot en midlertidig kopi av gruppens kopi av basen ga 3 notater på 3 aksjer før og 3 kort uten linjer etter, like mange tegn i tekstene, ingen rader med tenkt kjøp, og integritetssjekken ok; kopien hadde samme sha256 før og etter. Gjennomgangen med fire roller hadde ingen høye funn, 4 på middels og 9 lave: ti er rettet, to av dem på middels etter gruppens svar kl. 15:27, og tre lave står etter samme svar. Den ekte basen er ikke migrert ennå: den ekte versjonen startes ikke på nytt 08.12, fordi kveldsjobben kjører commiten main hadde ved midnatt og eldre kode ikke åpner en base som er migrert av nyere (gruppens svar kl. 15:45, som retter svaret 07.12 kl. 10:49). Gruppen tar en fersk kopi og starter på nytt onsdag 09.12 på dagtid, før kl. 22:15. Lokalt er bare storyens tester og de berørte filene kjørt; hele settet er kjørt i CI. Bildene i `docs/appen/` tas samlet etter 8.37c, og sidene er ikke prøvd for hånd i en nettleser. Storyen ble bygget av byggeagenter. 8.37c er ikke bygget, og spesifikasjonen står derfor fortsatt som `in-progress`.
