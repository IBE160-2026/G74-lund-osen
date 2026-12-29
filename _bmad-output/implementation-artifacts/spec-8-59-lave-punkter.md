---
title: 'Story 8.59: de lave punktene etter 2.28, 2.30, 8.55 og 8.56'
type: 'chore'
created: '2026-12-28'
updated: '2026-12-29T19:46'
status: 'review'
baseline_commit: '3be9a348'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/.logs/marian-osen/issues.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28b-kallene-og-tekstene.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-28c-vinduet-og-nattkjoeringen.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-2-30-maalingen-paa-helligdager.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-56-lave-punkter.md'
  - 'story-8-57-smaa-punkter:_bmad-output/implementation-artifacts/spec-8-57-smaa-punkter.md'
  - 'story-8-55-s1-s10:_bmad-output/implementation-artifacts/spec-8-55-slett-linja-og-bunnteksten.md'
  - '{project-root}/docs/ai-prompts/2026-12-28.md'
---

# Story 8.59: de lave punktene etter 2.28, 2.30, 8.55 og 8.56

Skrevet 28.12 kl. 16:02 (`date`) på grenen `story-8-59-lave-punkter` i worktreen
`G74-lund-osen-8-59`, fra `origin/main` (`3be9a348`). Grunnlaget er gruppens melding
28.12 kl. 15:51 i `docs/ai-prompts/2026-12-28.md`.

**Status: in-progress.** Gruppen svarte ja til alle D1–D14 28.12 kl. 16:14, som anbefalt. Bygget før rebasen: 661
(`663e9179`), 700 (`5f8e7f7c`), 701 (`5ebf5338`), 702 (`2360963b`) og docstringen i 684 (`001b7e8a`). Resten venter
på rebasen når 8.55, 8.57 og 8.58 er flettet (D14).

*Lagt til 2026-12-29:* grenen er rebaset på `d36c9742`, resten er bygget, og status er review. Se «Byggingen 29.12» nederst.
Commitene over er fra før rebasen og heter nå `348cb00f`, `e5d3f54d`, `767eba33`, `b9c1b31a` og `e7b2d793`.

*Lagt til 28.12 kl. 17:12, hva som feilet:* 661 feilet på `(23, 200) == (20, 200)` før modellen ble rettet.
701 og 702 besto med en gang, og feilet med mutantene under. 701 har klokka 23:45 og ikke 22:15, for da stopper ikke
en manglende kurs målingen, så bare kalenderen kan stoppe den.

## Kort

- På main står 36 åpne lave punkter fra 2.28 del 1–3 og 2.30. **26 av dem er alt rettet
  eller lukket på grenen for 8.57**, som ikke er flettet. De gjøres ikke på nytt her.
- **10 står igjen.** Fire rettes med tester, tekst eller docstring (661, 700, 701 og 702),
  to er forslag til små rettinger (684 og 686), og fire foreslås lukket uten kode
  (683, 687, 688 og 697).
- 8.57 har selv ført tre nye lave, og 8.55 har åtte åpne lave punkter på sin gren. 8.56 lagde
  ingen nye, men førte tre videre med egen grunn.
- **BL6 i del 2 («25 av 20») er besvart av målinger vi alt har**, uten nye kall (se 661).

## Hva lista bygger på

- `.logs/marian-osen/issues.md` på `3be9a348`. Nummeret på et punkt er linja der.
- `issues.md`, spesifikasjonene og koden på de tre åpne grenene, lest med `git show`:
  8.55 på `6a63022e`, 8.57 på `38fde404` og 8.58 på `eb04cfcd`. Ingen av dem er flettet, og de kan endre seg.
- Ingen tester er kjørt. Det som står om hva en test vil gjøre, er lest ut av koden.
- `.env`, `data/` og basen er ikke lest, og EODHD er ikke kalt.

## Merkingen

| Merke | Betyr |
|---|---|
| **V57** | Berører `start/start.ps1`, `start/kveldshenting.ps1` eller en fil 8.57 endrer. Bygges først når 8.57 er flettet og grenen er rebaset |
| **V58** | Berører en fil 8.58 endrer. Venter også på 8.58 |
| **V55** | Koden finnes bare på grenen for 8.55. Venter også på 8.55 |
| **Fri** | Berører bare filer ingen av de tre grenene endrer |

`issues.md`, `epics.md`, `sprint-status.yaml` og dagsfila endres av alle grenene. Konflikter
der løses etter reglene fra 27.12, så de er ikke merket for hvert punkt.

## a) De ti som står igjen fra 2.28 og 2.30

| issues.md | Punktet | Merke | Forslag |
|---|---|---|---|
| 661 | BL6, 2.28 del 2: «25 av 20» | Fri | Lukkes, og testmodellen rettes (D6) |
| 683 | BL5, 2.28c: «dagens kurser» i helgen | V57 | Godkjent i svar 7. Lukkes uten endring (D4) |
| 684 | BL6, 2.28c: kode 7 og natta i kommentarene | V57 | Kommentaren og docstringen rettes, logglinjene står (D5) |
| 686 | ECH3, 2.28c: ingen tidsgrense | V57 | Grense bare i `Dagen-Er-Ferdig` (D1) |
| 687 | ECH4, 2.28c: natta sommertiden begynner | ingen kode | Bare et oppslag. Lukkes (D2) |
| 688 | ECH5, 2.28c: Docker startes før kode 7 | V57 | Står som det er. Lukkes (D3) |
| 697 | 2.28c: kode 7 etter en drept henting | ingen kode | Står som det er. Lukkes (D7) |
| 700 | BL3, 2.30: tekstene om mandag til fredag | Fri | Teksten rettes |
| 701 | TH1, 2.30: kalenderen dekker ikke dagen | Fri | Ny test |
| 702 | TH2, 2.30: overgangen til sommertid | Fri | Ny test |

### 661, BL6 i 2.28 del 2: «25 av 20 kall brukt i dag»

- **Hva:** funnet sier at Innstillinger kan vise flere kall brukt enn grensen etter en måling
  med `--med-bonuskvoten`. Det var ikke sjekket om EODHD teller forbi grensen.
- **Hvor:** `kallene_tekst` i `src/markedsoversikt.py` viser tallet, og målingen lagrer det med
  `Kvotefoelger` (`src/omsetning.py` 707).
- **Slått opp:** EODHD teller ikke forbi grensen. `malinger.md` §11 (linje 1194–1196): etter kall
  nummer 21 sto `apiRequests` fortsatt på 20, og `extraLimit` sank med 1. Målingen 11.11 viste det
  samme etter 167 kall fra bonuskvoten (`936-2026-11-11-00-32-37-maalingen-av-alle-aksjene-2-13b.md`
  25–26). Målingen lagrer bare tall lest fra `/api/user` (den bruker `les`, ikke reserven i `ferdig`,
  som legger sammen kallene selv), så «25 av 20» kan ikke komme av den.
- **Det som er feil, er testmodellen:** `Kvote.hent` i `tests/test_omsetning.py` 69–72 øker `brukt`
  også over grensen, og docstringen (49–50) sier at den teller som EODHD.
- **Retting:** `brukt` stopper på grensen i modellen. Appen endres ikke.
- **Feiler først:** `tests/test_maal_alle_2_13b.py` 112 krever i dag `(23, BONUSGULV)`. Den endres
  til `(20, BONUSGULV)` med en Rettet-linje og feiler til modellen er rettet.

### 683, BL5 i 2.28c: «Kl. 22: henter dagens kurser» i helgen

- **Hva:** linja står også i helgen, da det er forrige børsdag som hentes.
- **Hvor:** `Se-Etter-Kvelden` i `start/start.ps1` (fra 497 på main, 513 på 8.57).
- **Godkjent som det er:** ordlyden er svar 7 i 2.28c (27.12 kl. 20:15). Ingen retting og ingen test.

### 684, BL6 i 2.28c: kode 7 og nattkjøringen mangler i tekstene

Docstringen til `hent_boerslista_kommando` er rettet i 8.57 (`467669f2`). Resten:

| Hvor | Hva som mangler | Forslag |
|---|---|---|
| `start/kveldshenting.ps1` 22–26, kommentaren | Kodene er 0, 1, 3 og 4 | «og 7 (story 2.28) når en annen henting kjørte, så denne stoppet med 0 kall.» |
| `src/omsetning.py` 595–597, docstringen til `maal_omsetning` | «Gir 0 … og 1 …» | «Er låsen tatt, stopper den med kode 7 (hentelaas.py).» |
| `start/kveldshenting.ps1` 105 og 152, logglinjene | «Kveldshentingen starter» og «Jobben går fra neste kveld» også om natta | Står, se under |

- **Hvorfor logglinjene står:** svar 2b sier at skriptet uten `-Natt` skal gjøre nøyaktig det samme
  som før, og `test_uten_natt_er_kveldsskriptet_det_samme_som_foer` låser det med sha256.
  Kommentarer er ikke med i avtrykket, så kommentaren kan endres uten å røre testen.
- **Feiler først:** ingen, det er bare kommentar og docstring. Testen over skal bestå uendret.
- **Merk:** kveldsjobben kjører fila fra main. En ny kommentar når den kvelden etter flettingen, og
  skriptet starter da seg selv på nytt én gang, som ved enhver endring (linje 165–175).
- Docstringen i `omsetning.py` er fri, men kommentaren er V57.

### 686, ECH3 i 2.28c: ingen tidsgrense i vinduet

- **Hva:** `Dagen-Er-Ferdig` og `Kjoer-Steg` venter til programmet er ferdig. Henger det, ser løkka
  ikke på webserveren, og beskjeden om at appen har stoppet, kommer ikke.
- **Hvor:** `$prosess.WaitForExit()` i `start/start.ps1`: 259 og 476 på main, 264 og 485 på 8.57.
- **Retting:** `Dagen-Er-Ferdig` får en grense på 120 sekunder, som `-Sjekkgrense` i
  `kveldshenting.ps1` (44). Går den ut, stoppes sjekken med prosessene under, dagen regnes som ikke
  ferdig, og hentingen går som ellers. Sjekken leser bare basen, så det er trygt å stoppe den.
  `Kjoer-Steg` får ingen grense, fordi en henting som stoppes midt i, kan ha brukt kall uten å lagre.
- **Feiler først:** `test_dagen_er_ferdig_gir_seg_etter_grensen` i
  `tests/test_vinduet_og_nattkjoeringen_2_28c.py`: en falsk `uv` som ikke svarer, og en grense på to
  sekunder. Svaret skal være usant, loggen skal si at sjekken ikke svarte, og den falske `uv` skal
  være stoppet. I dag venter funksjonen til den falske `uv` er ferdig.

### 687, ECH4 i 2.28c: natta sommertiden begynner

- **Hva:** kl. 02:15 finnes ikke den natta. Det er **bare noe som må slås opp**, og ingen feil er vist.
- **Hvor:** `start/legg-inn-nattkjoeringen.ps1` 59–62, `StartBoundary` i lokal tid.
- **Slått opp 28.12 med ett nettsøk:** jeg fant ingen dokumentasjon fra Microsoft som sier hva dagens
  Windows gjør. Treffene var en eldre artikkel om Windows 2000 og XP (KB 325413) og forumtråder som
  spriker. Sidene er ikke lest i sin helhet, så dette er **ikke avklart**.
- **Hva det betyr for oss:** natta er 28. mars 2027, som er påskedag. Børsen er stengt 25.–29. mars
  (tabellen i `spec-2-30`), så siste børsdag er onsdag 24. mars. Mangler den, har også nettene 25.,
  26. og 27. mars prøvd, og hentingen neste natt eller ved neste start tar den.
- **Retting:** ingen. **Test:** ingen, for en test hos oss sier ikke hva Oppgaveplanlegging gjør.

### 688, ECH5 i 2.28c: kveldsjobben starter Docker og får så kode 7

- **Hva:** henter vinduet fra kl. 22 og ikke er ferdig kl. 22:15, starter jobben Docker Desktop og
  Ollama, og både hentingen og målingen stopper med kode 7.
- **Hvor:** `start/kveldshenting.ps1` 261–298 (steg 3) og 316–324 (steg 4).
- **Følgen:** noen minutter med Docker til ingen nytte. Ingen kall brukes, jobben stopper det den
  startet, og kjøringen kl. 22:45 tar målingen.
- **Forslag:** står som det er. Alternativet er å se på låsen før steg 3. Det endrer kveldsjobben,
  og avtrykket fra svar 2b måtte byttes.
- **Feiler først (bare ved alternativet):** en test i `tests/test_kveldshenting.py` der låsen er holdt,
  og den falske `docker` ikke skal bli kalt.

### 697, 2.28c: kode 7 noen sekunder etter en drept henting

- **Hva:** Windows bruker litt tid på å slippe låsen etter at en prosess er drept.
- **Hvor:** `_ta` i `src/hentelaas.py` 39–52, som prøver én gang (`LK_NBLCK`).
- **Forslag:** står som det er. Det skjer bare når en henting er drept, 0 kall brukes, og neste
  forsøk virker. Venting i `_ta` ville gjort hver vanlige kode 7 tregere.
- **Test:** ingen ny. `test_en_prosess_som_drepes_holder_ikke_laasen` dekker at låsen slippes.

### 700, BL3 i 2.30: tekstene om mandag til fredag

- **Hva:** tekstene sier at mandag til fredag er som før. Etter 2.30 gjelder det børsdagene.
- **Hvor:** `tests/test_loerdagsmaalingen_2_20.py` 5–6 (docstringen øverst) og 305–308.
- **Retting:** «Børsdagene og --med-bonuskvoten er som før», og testen får navnet
  `test_boersdagene_er_uendret`. Det gamle navnet står bare i testfila.
- **Feiler først:** ingen, bare tekst og navn. Testen skal bestå før og etter.

### 701, TH1 i 2.30: kalenderen dekker ikke dagen

- **Hva:** ingen test viser at målingen gir kode 1 og 0 kall når børskalenderen ikke dekker dagen.
- **Hvor:** `src/omsetning.py` 615–620. 01.01.2026 er stengt og krever 31.12.2025, som er før
  `FOERSTE_AAR` (`src/boersdag.py` 45).
- **Retting:** ny test i `tests/test_omsetning.py` med klokka 01.01.2026 kl. 22:15 i Oslo: kode 1, ingen
  kall, kvoten ikke lest, og «gjetter ikke på børsdagen (NFR-08)» i utskriften.
- **Feiler først:** den består med en gang, fordi koden er riktig. Den prøves derfor med en mutant:
  `except`-grenen setter børsdagen til datoen i stedet for å stoppe. Da skal testen feile.

### 702, TH2 i 2.30: overgangen til sommertid

- **Hva:** ingen test har en rad fra kvelden før en stengt periode der sommertiden begynner.
- **Hvor:** `periodestart` i `src/omsetning.py` 388–396 og `periodegruppa` 416–445.
- **Retting:** ny test i `tests/test_maalingen_paa_helligdager_2_30.py`: en aksje målt onsdag 24.03.2027
  kl. 23:45, og måling 2. påskedag 29.03.2027. Raden er fra før perioden, så aksjen skal måles først.
- **Feiler først:** den består med en gang. Mutanten regner starten med forskyvningen for måledagen
  (+02:00). Starten blir da 24.03 kl. 22:00 UTC i stedet for kl. 23:00, raden fra kl. 22:45 UTC havner
  inne i perioden, og testen skal feile.

## b) Tre nye lave fra 8.57

De står bare i `issues.md` på grenen for 8.57. Meldingen nevner dem ikke, men de er rester av 2.28,
og foreslås tatt med (D8). Linjene er på `38fde404`.

| Punktet | Hvor | Merke | Retting | Feiler først |
|---|---|---|---|---|
| Vinduet på Mac sier «feilet» ved kode 3 og 4. Slått opp: også ved kode 7 | `start/start.sh` 205–217 og 305–307 | V57 (`tests/test_dobbeltklikk.py`) | Samme ord som på Windows: «ferdig» (4), «ferdig, men hovedindeksen mangler» (3), «stoppet: en annen henting kjører» (7), og «Kursene ble ikke hentet» bare ved andre koder. Kode 7 gir «En annen henting kjører nå. Appen åpnes med det som er hentet før.» | Ny test som kjører `kjoer_steg` med kode 0, 1, 3, 4 og 7 |
| Dokumentene sier at den andre hentingen «henter det som mangler», også når den andre er målingen | `docs/hjelp.md` 284 og `docs/installasjon.md` 399 | V57 og V58 | `hjelp.md`: «, og den andre henter det som mangler» tas bort. `installasjon.md`: «Den andre hentingen henter det som mangler.» tas bort | En test som krever at setningene ikke står ved kode 7 |
| 19 kall med 18 aksjer står to ganger | `docs/installasjon.md` 85 | V57 | «Følger appen 18 aksjer, brukes 19, og 1 er til overs, unntatt første gang, da lista tar det.» blir «Med 18 aksjer er 1 til overs, unntatt første gang, da lista tar det.» | Ingen, bare tekst |

## c) Lave punkter fra 8.55

De står bare på grenen for 8.55 (`6a63022e`), i `issues.md` og i tabellen «Gjennomgangen av koden
28.12, fire roller» i `spec-8-55`. Alle er **V55**.

| Punktet | Hvor | Merke | Forslag | Feiler først |
|---|---|---|---|---|
| ECH5: er «Notater» slått av i en annen fane, slettes linja uten kvittering | `slett_linje` i `src/app.py` 2730–2766 | V55, V58 | Er bryteren av, slettes ingenting, og svaret går tilbake til siden (303) (D9) | `test_notater_er_slaatt_av`: linja skal fortsatt stå i basen. I dag er den borte |
| AKF2: knappene har ikke 32 px minstehøyde | `src/static/stil.css`, regelen for `.slett-linje` og `.angre-linje` | V55, V57 (`tests/test_docker.py`) | `min-height: 32px`, som `knapp liten` (D10) | En test som leser regelen i `stil.css` |
| TH5–TH12: mindre hull i testene | `tests/test_slett_linja_8_55.py` | V55 | Testene under (D11) | Mutanter, se under |
| Bildene mangler «Slett linja» og teksten over de ferdige listene | `docs/appen/` | V55 | Neste bilderunde | Ingen |
| To loggfiler med nummer 854 | `.logs/marian-osen/` | V55 | Avgjort: svaret 28.12 kl. 12:22 (C8 i 8.57) lar begge stå. Lukkes | Ingen |
| Børsometeret: «N av 3» mangler i lave ruter | `src/boersometer.py` 828–849 og 885–897 | V55 | Egen story (D12) | Avgjøres der |
| Børsometeret: «lavt» blir «under vanlig» | `src/boersometer.py` 73, malen, omvisningen og hjelpen | V55, V57, V58 (`docs/hjelp.md`) | Ordet er valgt av gruppen 23.12. Egen story (D12) | `tests/test_omvisningen_8_37c.py` 357 med ny tekst |
| Børsometeret: forklaringen «Rammen» er uklar | `src/templates/boersometer.html` 67 | V55, V57, V58 (`docs/hjelp.md`) | Teksten må godkjennes. Egen story (D12) | `tests/test_boersometer.py` 1410–1414 med ny tekst |

**TH5–TH12.** Spesifikasjonen har én samlet rad med åtte hull, uten nummer på hvert. Her er de i
rekkefølgen de står, så nummeret er min tolkning. Kolonnen til høyre er lest i testfila på `6a63022e`.

| Hull | Det som finnes | Ny test |
|---|---|---|
| TH5: meldingen for en annen aksje | 362–370 sjekker bare radene i basen | «Linja kunne ikke settes tilbake.» står når nøkkelen er for en annen aksje |
| TH6: ankeret | 139–141 etter «Slett linja», og 390 når kortet er borte | Ankeret etter en «Angre» som virket |
| TH7: navnet på knappen | 126–127 krever bare fem ulike navn | Hele navnet, med dagen og starten av teksten |
| TH8: `role="status"` og året | 394 gjelder bare kvitteringen over kortene | Rollen i kortet, og året når linja er fra et annet år |
| TH9: basefeil i `_har_kort` | Funksjonen finnes ikke lenger; `_foerste_notat` (`src/app.py` 2288) gjør jobben | En base som ikke kan leses, gir siden uten kvittering og ikke 500 |
| TH10: samtidige trykk | 302 prøver at siden ikke venter på låsen, og 212 to trykk etter hverandre | To «Angre» samtidig gir én linje |
| TH11: lageret | `test_porten` 466–491 | Ikke avklart hva som mangler. Slås opp i 8.55 før den skrives |
| TH12: teksten over listene uten bransjelister | 523–531 tar bort alle listene | Teksten når bare bransjelistene mangler |

Koden er etter gjennomgangen riktig på disse punktene, så testene består trolig med en gang. Hver prøves med
en mutant. Feiler en av dem uten mutant, er det et funn. Det får egen grad, og middels eller høy venter
på gruppen (regel 25).

## d) 8.56

8.56 lagde ingen nye lave punkter. Tre åpne punkter ble ført videre der med en egen grunn:

| issues.md | Punktet | Hvor | Merke | Forslag |
|---|---|---|---|---|
| 466 | Rammen bruker antallet sjekker minus én, tabellene bruker terskelen | `ramme` i `src/boersometer.py` 277–284 | Fri | Føres videre. Med terskel 2 er de like. En endring er en ny regel for rammen, ikke en retting |
| 467 | Streken en annen dag når aksjen mangler kurs | `tests/test_halvfet_og_strek_8_32.py` 215–236 | Fri | Føres videre. Hva streken skal vise da, er ikke avgjort |
| 611 | MERK når briefen er tilbakeført | `.github/scripts/morgensjekk.py`, del 7 | Fri | Føres videre. Gruppen svarte nei 27.12 kl. 19:35 (C6) |

Resten av b) i `spec-8-56` er eldre punkter fra andre storyer. De er gjennomgått på nytt i b) i
`spec-8-57` og er ikke med her.

## e) Alt gjort på grenen for 8.57, gjøres ikke her

Disse 26 står åpne på main, men er lukket med commit eller grunn i `issues.md` på `38fde404`:

- **Del 1:** 618, 619, 620, 622 og 626 (ECH3, to morgenstarter samtidig).
- **Del 2:** 660, 662, 663, 664 (ECH3), 665 (ECH4), 666, 667, 668 og 670.
- **Del 3:** 680, 681, 682, 685, 689–695 og 698.

**ECH3 og ECH4 finnes i flere gjennomganger.** I del 1 og del 2 er de gjort i 8.57. De i 2.28c er
686 og 687 og står i a). Etter rebasen sjekkes det at alle 26 er lukket på main. Er en av dem ikke
det, tas den inn her.

678 og 679 (henting om morgenen etter dvale, og vinduet over kl. 22 på Mac) er ikke merket lav. De er
svar 5a og 6a i 2.28c og nye funksjoner, så de er ikke med.

## Spørsmålene

| | Gjelder | Spørsmålet | Anbefalt svar |
|---|---|---|---|
| D1 | 686 (ECH3) | Skal vinduet ha en tidsgrense? | **Ja, bare i `Dagen-Er-Ferdig`**, 120 sekunder. Hentingen får ingen, fordi den kan ha brukt kall |
| D2 | 687 (ECH4) | Kan punktet lukkes uten at vi vet hva Oppgaveplanlegging gjør? | **Ja.** Natta i 2027 er påskedag, og neste henting tar det som mangler |
| D3 | 688 (ECH5) | Skal kveldsjobben se på låsen før den starter Docker? | **Nei, lukkes.** Det koster bare noen minutter, og kveldsjobben står urørt |
| D4 | 683 (BL5) | Kan punktet lukkes med svar 7? | **Ja** |
| D5 | 684 (BL6, 2.28c) | Kan kommentaren i `kveldshenting.ps1` rettes, mens logglinjene står? | **Ja.** Koden i skriptet er den samme, og svar 2b holder |
| D6 | 661 (BL6, del 2) | Kan punktet lukkes med `malinger.md` §11, og testmodellen rettes? | **Ja til begge** |
| D7 | 697 | Kan punktet lukkes som det er? | **Ja** |
| D8 | b) | Skal de tre nye lave fra 8.57 være med, med tekstene i tabellen? | **Ja** |
| D9 | ECH5, 8.55 | Hva skal «Slett linja» gjøre når «Notater» er slått av i en annen fane? | **Ikke slette**, og gå tilbake til siden |
| D10 | AKF2, 8.55 | Skal høyden rettes nå? `stil.css` er med i avtrykket bak bildene | **Ja**, med avtrykkene regnet på nytt og uten nye bilder. Bildene står alt på lista til neste bilderunde |
| D11 | TH5–TH12, 8.55 | Skal alle åtte testene skrives her? | **Ja**, med TH11 etter et oppslag |
| D12 | Børsometeret | Skal de tre punktene være med? | **Nei, egen story sammen med neste bilderunde.** De endrer det bildene viser, og svaret 28.12 kl. 12:20 var at de bare føres |
| D13 | 573, 603 og 671, middels | De ser ut til å være gjort: kallene på siden og banneret fra kl. 23:45 (2.28 del 2, PR #260), og målingen på helligdager (2.30, PR #263). Kan de lukkes? | **Ja.** De er middels, så de lukkes ikke uten svar (regel 25) |
| D14 | Rekkefølgen | Skal vi vente på både 8.55, 8.57 og 8.58 før rebasen? | **Ja, én rebase når alle tre er flettet.** c) trenger 8.55, og `app.py` og `hjelp.md` endres også av 8.58. Haster det, kan 661, 700, 701, 702 og docstringen i 684 bygges før |

## Planen etter svarene

1. `git fetch` og rebase etter D14. Linjenumrene over slås opp på nytt, og e) sjekkes.
2. Punktene som bare lukkes, i én commit i `issues.md` med grunnen.
3. Resten med én commit per punkt og testen først. ruff bare på endrede filer.
4. Lokalt kjøres testfilene som endres, og `test_docker.py`, `test_dobbeltklikk.py`,
   `test_installasjonen_uten_hjelp_8_47.py` og `test_kveldshenting.py` når `start/` endres. Ingen tunge
   tester mellom kl. 22:00 og 23:45.
5. 8.59 føres i `epics.md`, `sprint-status.yaml`, `skjermene.md`, `vurderingsmatrise.md` og
   `kvalitetssikring.md`. Nummeret er ledig på main.
6. Gjennomgangen med fire roller. Push og PR først når gruppen sier fra.

## Det som ikke gjøres

- Ingen migrering, ingen nye bilder og ingen ny prompt- eller dagsversjon.
- Kveldsjobbens tider, `G74-lund-osen-jobb`, hovedmappa, appmappa, `data/`, `.env`, basen og
  Oppgaveplanlegger røres ikke. Appen startes ikke, og EODHD kalles ikke.

## Gjennomgangen av det som er bygget (28.12)

Tatt 28.12 av én agent som bare leste, på `6710b25e`: blind leser BL, kanttilfeller ECH, testhull TH
og akseptanse AK. Den gjaldt 661, 700, 701, 702 og docstringen i 684. **0 høye, 0 middels og 3 lave.** Den
fant ingen feil i koden. Ingen tester eller mutanter ble kjørt på nytt. De tre funnene er kontrollert mot
filene etterpå.

| Id | Grad | Hva | Utfall |
|---|---|---|---|
| TH1 | lav | Ingen test prøver vakten «over dagens» i `src/omsetning.py` 831–832. Synker dagsgrensen under det siste kallet, skal koden bli 1. Hullet er eldre enn storyen | Føres i `issues.md` |
| AK1 | lav | `issues.md` 684 sa at begge docstringene er rettet. Den i `src/fetch_prices.py` 1588 er bare rettet på grenen for 8.57 (`467669f2`) | Føres i `issues.md`, og sjekkes etter rebasen |
| AK2 | lav | Loggen sa «de fire testfilene som bruker kvoten». Sju bruker den. `test_kallene_og_tekstene_2_28b.py`, `test_vinduet_og_nattkjoeringen_2_28c.py` og `test_boerslista_8_46.py` er ikke kjørt etter 661 | Føres i `issues.md`, og kjøres etter rebasen |

BL og ECH ga ingen funn. Resten av 8.59 får sin egen gjennomgang når den er bygget.

## Byggingen 29.12

Etter gruppens meldinger 29.12 kl. 00:58, 19:46 og 19:50. Rebasen på `d36c9742` ga bare konflikter i
`issues.md` og dagsfila 28.12. De 26 punktene i e) er lukket på main. Punktene i a), b) og c) som ikke
sto i meldingen kl. 00:58, er bygget fordi de er godkjent i D1–D11.

| Punkt | Hva | Commit |
|---|---|---|
| TH1 (8.59) | Koden var riktig, så bare testen er ny. Den feiler når vakten «over dagens» er slått av | `f0adc276` |
| 684 (D5) | Kode 7 i kommentaren øverst i `kveldshenting.ps1`. Docstringen i `fetch_prices.py` står på main (`a6808496`, AK1) | `84abd25d` |
| 686 (D1) | `Dagen-Er-Ferdig` gir seg etter 120 sekunder. Testene feilet før koden | `85aae330` |
| ECH5 i 8.55 (D9) | «Slett linja» sletter ingenting når «Notater» er av. Testen feilet før koden | `c9142284` |
| AKF2 i 8.55 (D10) | Minst 32 px. Testen feilet før koden. Avtrykkene er regnet på nytt uten nye bilder | `37fe1e0e` |
| TH5–TH10 og TH12 (D11) | Besto med en gang, og feilet med hver sin mutant (TH8 har to) | `dda583dc` |
| TH11 (D11) | Ikke skrevet. Oppslaget viste ikke hva som mangler. Åpent i `issues.md` | – |
| AK3 i 8.57 (D8) | 19 kall står én gang i `docs/installasjon.md` | `750327cf` |
| 683, 687, 688 og 697 (D2, D3, D4 og D7) | Lukket i `issues.md` med grunnen | – |

## Gjennomgangen 29.12

Resten av storyen, fire roller i én agent som bare leste, på `37fe1e0e`: **0 høye, 0 middels og 4 lave.**

| Id | Grad | Hva | Utfall |
|---|---|---|---|
| BL1 | lav | Docstringen i `tests/test_slett_linja_8_55.py` sa at hver test feilet før koden, også TH5–TH12 | Rettet, `49053280` |
| ECH1 | lav | Går «Angre» ikke når «Notater» er slått av i en annen fane, vises ikke «Linja kunne ikke settes tilbake.» | Ført i `issues.md` |
| TH1 | lav | Testen av tidsgrensen fanget ikke en sjekk som skriver FERDIG og så henger | Rettet, `49053280`. Mutanten med kode 0 fanges nå |
| AK1 | lav | TH11 var ikke ført noe sted | Ført i `issues.md` |
