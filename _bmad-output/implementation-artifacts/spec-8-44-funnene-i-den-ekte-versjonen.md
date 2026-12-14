---
title: 'Story 8.44: Funnene i den ekte versjonen 11.12'
type: 'feature'
created: '2026-12-11'
updated: 2026-12-14T04:17
status: 'draft'
route: 'dispatch'
baseline_commit: '749c8778'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-11.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-6-boersometeret.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-33-angre-ved-hver-som-fjernes.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-36-hoppene.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-38-de-smaa-tekstene.md'
  - '{project-root}/_bmad-output/planning-artifacts/designregler.md'
  - '{project-root}/docs/ux-logg.md'
---

Skrevet 11.12 fra kl. 18:24 (`date`) på grenen
`story-8-44-funnene-i-den-ekte-versjonen`, som står på `749c8778`
(`origin/main`). **Ingenting er bygget:** ingen kode, ingen tester, ingen
pytest og ingen dokumenter utenom denne spesifikasjonen. Basen, DB-kopiene,
`data/` og kveldsjobbens logg er ikke lest, ingen API-kall eller modell er
brukt, og hovedmappa er ikke rørt (regel 26). Storyen bygges etter at 8.43 er
flettet (svaret 11.12 kl. 18:10). Spørsmålene på middels venter på gruppen
(regel 25), og de lave bygges med forslaget etter den stående regelen 08.12 kl.
21:43.

Linjenumrene gjelder `749c8778`, utenom der en annen gren er nevnt. 8.42 er
lest i worktreen `G74-lund-osen-8-42`, head `d0674282`, som er 37 commits
foran `origin/story-8-42-dag-for-dag-og-ordlista` (ikke pushet ved
skrivingen). 8.43 er lest på `origin/story-8-43-tre-nivaaer`, `a6193d3f`.

## Storyen

Som **bruker av den ekte versjonen** vil jeg at det som står på siden, gjelder
dagen jeg ser på, at merkene og tallene i «Signalet forklart» er lette å lese,
at jeg kan ta bort én linje i et notat og angre det, at siden sier hvorfor
dagen er uten KI-tekst, og at siden blir stående når jeg bytter mellom «Alle»
og «Min liste», så jeg ikke mister kalenderen og periodeknappene.

## Grunnlaget

Alt i tabellen er lest ordrett i denne økta.

| Kilde | Hva den avgjør |
|---|---|
| Beskjeden 11.12 kl. 18:10 (`docs/ai-prompts/2026-12-11.md` 405–430, og `instruks-1810-844.txt` i arbeidsmappa) | Storyen: «Signalet forklart» punkt 2–4, «Slett linja» med Angre, linja ved «Lagre og følg med», bunnteksten, morgensjekken, «Én dag i bildet», luften i hjelpen til Børsometer. «skriv BARE spesifikasjonen … Bygges etter at 8.43 er flettet.» |
| Svaret 11.12 kl. 18:12 (`2026-12-11.md` 432–450, og `instruks-1812.txt`) | «én kort setning per grunn, som på aksjesiden, med ordene du foreslo; ingen setning lover at teksten lages på nytt (FR-604). Morgensjekk-linja i 8.44 bruker de samme grunnene.» Bunnteksten «fjernes helt»; «README linje 91 rettes med README-prøven 14.12.» Steg 2: videre arbeid i `ux-logg.md` og `prd-endringslogg.md` om teksten om dagen 20.11, 24.11 og 10.12 |
| Beskjeden kl. 17:50, punkt 2–4 (`2026-12-11.md` 340–362) | U158–U160: merkene T, B og I, de to setningene, og «Positiv · 17 dager» |
| Statusen kl. 17:59 etter beskjeden kl. 17:57 (`2026-12-11.md` 382–403) | Funnet om 10.12: alle 18 aksjetekstene besto, teksten om dagen ble «stoppet av kontrollen», grunnen «1: … mest av bransjene med minst to aksjer, men bransje_mest_opp mangler i grunnlaget», også 20.11 og 24.11, og `bygg_dagsvisning` viser «Dagen er uten KI-tekst.» uansett grunn |
| Spørsmålet kl. 18:11 (`origin/main`, `2026-12-11.md` 452–470) | Hvert sted som sier at rammen, ringen eller streken gjelder siste børsdag, med ny tekst, og en vakttest som feiler først |
| Funnene kl. 18:14, steg 2 (`origin/main`, `2026-12-11.md` 472–492) | «Alle 18» og «Min liste»: siden blir stående som når man blar i datoene; sorteringen beholder landingen «hvis ikke annet er avtalt» |
| Svaret kl. 18:20 (`origin/main`, `2026-12-11.md` 492–508) | Dagraden: «Sammenligningen står (FR-101, FR-111).» Tallet får formen dag → siste, og setningen «Det er den samme endringen som siste børsdag.» når forrige børsdag er valgt. «Én dag i bildet» gjelder rammen, ringen og streken. «Sorteringen: lavt spørsmål som foreslått.» |
| Funnene kl. 19:00, steg 2 (`origin/main`, `2026-12-11.md` 576–594) | «i alle stegene i omvisningen med rader (merke til venstre, forklaring til høyre) får kolonnen med merkene fast bredde, så alle forklaringene starter på samme linje. Merkene tegnes i samme størrelse som i appen; «Alle» og «Min liste» skal ikke være større knapper enn i appen. Nettlesertest som måler at forklaringene i et steg starter på samme x ved 390, 1280 og 1920 bredde.» |
| Funnet kl. 19:02 (`origin/main`, `2026-12-11.md` 596–604) | «i omvisningen dekker ringen rundt «Selskap» i tabellhodet linja «★ = Min liste». Ingen ring i omvisningen skal dekke tekst; ta med en nettlesertest som sjekker at ringene ikke overlapper tekst i tabellhodet ved 390, 1280 og 1920 bredde.» |
| Funnet kl. 19:04 (`origin/main`, `2026-12-11.md` 606–614) | «utvid regelen for ringene i omvisningen fra kl. 19:02: ingen ring skal krysse eller dekke andre elementer, heller ikke kanten på kortene under (eksempel: ringen rundt periodeknappene går over kortet «Hovedindeksen»). Testen sjekker alle stegene med ring, ved 390, 1280 og 1920 bredde.» Statusen: «Regelen erstatter kriteriet fra kl. 19:02.» |
| Svarene kl. 18:40 og statusen kl. 18:51 (`origin/main`, `2026-12-11.md` 532–564) | Spørsmål 4, 5, 8 og 10 (svarene står ved spørsmålene). Morgenoppgaven «Morgensjekk OSE Signal» er «en planlagt Claude-kjøring i skyen. Den kloner det offentlige repoet i steg 1, og har derfor ikke `data/logg/`.» |
| Setningene for «Børsdagen kort fortalt» | Fire setninger, gitt ordrett i beskjeden fra vinduet til denne agenten som «setningene gruppen har godtatt». Svaret kl. 17:58, som svaret kl. 18:12 viser til, er ikke kommet inn i vinduet (`2026-12-11.md` 434), så kilden er vinduets beskjed, ikke en dagsfil |

Prosenten i eksempelet i svaret kl. 18:20 er tatt ut av dagsfila (regel 16).
Eksemplene her er fra demoen, eller står med ‹endring›.

## Det som er slått opp

### 1. «Signalet forklart» (U158–U160)

U158–U160 står ikke i `docs/ux-logg.md` på `749c8778` (søkt på «U158»);
siste rad er U157 (842). Skriptet `ux_158_160.py` i arbeidsmappa fører dem.
Ordene under er fra beskjeden kl. 17:50.

- **Merkene T, B og I (U158).** Med KI-oppsettet (8.38) har hver setning om en
  sjekk en `Linje` med `brikke` (`src/ki_oppsett.py` 276–279), og malen skriver
  `{{ brikker([l.brikke]) }} {{ l.tekst|ki_tekst }}` (`src/templates/_ki_oppsett.html`
  16). `brikker()` lager `<span class="sjekker">` (`_brikker.html` 5), og
  `.sjekker` er `display: flex; … margin-top: 4px;` (`src/static/stil.css` 278),
  så merket blir en egen blokk over setningen. Retningen bruker
  `retningspille()`, en vanlig `span` (`_brikker.html` 9), og står derfor på
  samme linje. Notatene har alt regelen `:is(.etterpaa, .notatsignal) .sjekker {
  display: inline-flex; vertical-align: middle; … }` (`stil.css` 1676), og
  `.ki-oppsett` har sine egne regler i `stil.css` 1884–1898, uten `.sjekker`.
- **Setningene i U159 er bare delvis KI-formene.**
  - «Signalet ble slik denne dagen.» er **ikke** en KI-form. Det er appens
    setning `DAGENE_EN_ANNEN` (`src/dagene.py` 75), valgt av
    `setning_om_dagene()` når rekka er 1 dag og dagen ikke er i dag (127–133),
    og vist i `<p class="dagene">` (`aksje.html` 437) over KI-teksten. Prompten
    får ikke dagene (`ki_prompt.py` 42–46), og kontrollen stopper setningen hvis
    modellen skriver den (`tests/test_ki_modell.py` 1704–1706).
  - «Aksjen gikk samme vei som hovedindeksen.» **er** en KI-form: `SAMME_VEI`
    (`src/ki_formene.py` 84), ordlyden om hovedindeksen. Setningen etter, «Aksjen
    gikk samme vei som hovedindeksen N av de N dagene som kunne telles av de
    siste 5 børsdagene.», er også en form, `SAMME_VEI_AV_FEM` (96–99). Begge
    står under «Hovedindeksen» i oppsettet (`ki_oppsett.py` 291–292). Etter
    beskjeden kl. 17:50 føres de bare opp; formene endres ikke.
- **«Positiv … positivt 17» (U160).** Setningen om de siste 20 børsdagene er
  formen «setningen om de siste 20 børsdagene» (`SISTE_20`, `ki_formene.py` 109; ordene i
  `RETNINGSORDENE` 88–93 og `setning_om_retningene` 160). Oppsettet deler den i
  hodet «Av de siste 20 børsdagene var signalet» og ett ledd per retning, der
  leddet er teksten fra modellen, «positivt 17» (`ki_oppsett.py` 240–254,
  283–288). Malen skriver pillen og så leddet: `{{ retningspille(r) }} {{ t|prikkede_tall }}`
  (`_ki_oppsett.html` 18). Pillen sier «Positiv», og teksten «positivt 17».
  Oppsettet bruker ellers modellens ord, med ett unntak: «1 andre» vises som
  «1 annen» (`ki_oppsett.py` 1–15, `en_annen` 114–123, svaret 10.12 kl. 11:40).
  «Positiv · 17 dager» blir unntak nummer to.

### 2. Notatkortet: «Slett linja» med Angre

- **Basen tillater å slette en linje.** `0017_notatlinje.sql` har triggerne
  `notatlinje_kjent_notat_insert`, `notatlinje_ikke_foer_notatet_insert`,
  `notat_slett_linjene` og `notatlinje_endres_ikke` (`BEFORE UPDATE`). Ingen
  trigger stopper `DELETE FROM notatlinje`, og kommentaren sier «Et notat og en
  linje kan slettes, men ikke endres.» En linje kan settes inn igjen med samme
  `notat`, `dato`, `tekst` og `laget` så lenge kortet finnes og dagen ikke er før
  kortets (de to `INSERT`-triggerne). `id` er `INTEGER PRIMARY KEY` uten
  `AUTOINCREMENT`, så en id kan brukes på nytt av SQLite etter en sletting.
- **Regelen om at en linje ikke kan slettes, står i koden og i PRD-en, ikke i
  basen:** `notater.py` 9–12 («En linje kan verken endres eller slettes for
  seg; «Slett» tar kortet med linjene.»), `prd.md` FR-208 959–962 («en linje kan
  ikke slettes for seg») og `docs/hjelp.md` 234–236.
- **Porten har ingen sletting av en linje.** `Notatlager` har `skriv`,
  `legg_til` og `slett` (kortet) (`notater.py` 99–128), og `SqliteNotatlager`
  det samme (`lagring_sqlite.py` 963–1090; `slett` 1047–1051 sletter kortet).
- **Angre i appen i dag (8.33)** gjelder et ønske som venter på hentingen:
  raden «Fjernes ved hentingen …» med knappen `<button type="submit" class="knapp liten">Angre</button>`
  i et skjema med POST til `/angre` (`_egne.html` 44 og 165), og ruta sletter
  ønsket i `oenske` (`app.py` 3607–3620, `valg.angre`, `valg.py` 364). Det er
  altså en ventende endring som angres, ikke noe som er slettet. Et notatkort
  slettes etter spørsmålet «Slett notatet?» (`app.py` 2466–2512,
  `bekreft_slett_notat.html`), uten Angre.
- **Kvitteringen etter lagring** kommer av adressen (`?lagret=…`) og leses i
  `_kvitteringen()` (`app.py` 2078–2108). Teksten i en slettet linje kan ikke gå
  i adressen.
- **Rutene** står i to lister: rutene som leser basen (`_RUTER_MED_BASE`,
  `app.py` 447–476) og rutene som skriver (`_SKRIVERE`, 481–494). En ny rute
  må stå i begge.
- **Demoen** har én linje: BRFE har kortet fra 22.09 og linja fra 01.10
  (`demo.py` 231–239, `skriv_demonotatene` 357–370).

**Svaret: «Slett linja» trenger ingen migrering.** Angre trenger heller ingen
migrering hvis linja settes inn igjen med de samme verdiene, men da må den
slettede linja holdes et sted utenfor basen til Angre er trykket. Skal Angre
virke som i 8.33, med linja stående som «slettes» til den er bekreftet, eller
overleve en omstart med samme id, trengs en ny migrering (0018). Da blir Angre
videre arbeid. Valget er spørsmål 4.

### 3. «Lagre og følg med»

Knappen står tre steder, alltid under linja «Notatet lagres når du trykker en
av knappene.»:

- aksjesiden, skjemaet for et nytt notat, bare uten stjerne (`aksje.html`
  584–588: `{% if not har_stjerne %}`);
- panelet «Mine notater» for aksjen siden viser, bare uten stjerne
  (`_notatpanel.html` 44–49);
- panelet med aksjen valgt i en liste, alltid (`_notatpanel.html` 63–68).

Knappen sender `foelg=1`. `skriv()` og `legg_til()` setter da stjernen i
`min_liste` i samme transaksjon som notatet (`lagring_sqlite.py` 974–994 og
1016–1045, `app.py` 2120–2123), og kvitteringen sier «Notatet er lagret, og
‹navn› har fått stjerne i Min liste.» (`app.py` 2106–2107). Siden forklarer ikke
knappen før den trykkes. `docs/hjelp.md` 232 sier «“Lagre og følg med” lagrer
det og gir aksjen stjerne i Min liste.».

### 4. Bunnteksten

- `UNDER_ARBEID = True` og `UNDER_ARBEID_TEKST = "Versjon 1 er ferdig."`
  (`app.py` 582–588), lagt i malene som `under_arbeid` (665), og skrevet i
  `<footer class="bunnlinje">` i `_ramme.html` 132–136. Stilen er
  `footer.bunnlinje` (`stil.css` 172–173).
- **Testene:** `tests/test_app.py` 1692–1718 (to tester), `tests/test_demo.py`
  551 og 632, `tests/test_docker.py` 2682–2685 (`_avtrykk_bak_bildet` tar
  teksten med i hvert avtrykk), og `tests/test_utseende.py` 458 (rekkefølgen
  `</header>` < `<main>` < `<footer class="bunnlinje">`).
- **Dokumentene:** `docs/innlevering.md` 272–278 (§5), `EXPERIENCE.md` 68
  («**Bunnlinja** sier «Versjon 1 er ferdig.» (`src/app.py:476`)»),
  `epics.md` 5273. `README.md` 91 er «Status», ikke bunnteksten, og rettes med
  README-prøven 14.12 (svaret kl. 18:12), ikke i 8.44.
  `docs/kvalitetssikring.md` 440, `docs/reflection-log.md` 3489 og
  `docs/vurderingsmatrise.md` 36 er historikk og står.

### 5. «Børsdagen kort fortalt» og grunnene

- `_boersdagen()` (`app.py` 2703–2800): uten rad i KI-loggen gir den
  `DAGEN_UTEN`, `DAGEN_UTEN_MODELL` med lenken, eller `DAGEN_MODELLEN_ER_KLAR`
  / `…_SENERE` (2741–2757). Med en rad kaller den `bygg_dagsvisning()` (2776)
  og gir `DAGEN_UTEN` for alt som ikke vises (2777–2778). En feil ved lesingen
  gir også `DAGEN_UTEN` (2773–2775).
- `bygg_dagsvisning()` (`src/ki_visning.py` 260–277) gir `Dagsvisning()` uten
  grunn i fire tilfeller: raden besto ikke eller har ingen tekst (270), raden
  er ikke for dagen eller grunnlaget er ikke det samme som det siden regner
  (272–273), og vakta mot råd (274–276). Raden har `modellen_feilet` (brukt i
  `bygg_ki_visning`, 141–142), så «modellen feilet» og «kontrollen stoppet» kan
  skilles.
- Aksjesiden har én setning per grunn i `GRUNNER` (`ki_visning.py` 78–100):
  `MODELLEN_FEILET`, `BESTO_IKKE` («teksten sa mer enn regelen»),
  `STEMMER_IKKE` og `STOPPET_AV_VAKTEN`. De fire setningene gruppen har godtatt
  for dagen, er de samme med «Dagen er uten KI-tekst:» foran, og med
  «grunnlaget» i stedet for «regelen» i den første.
- **Ingen av de fire lover en ny tekst** (FR-604: «Finnes raden, kalles ikke
  modellen på nytt. En rad kan verken endres eller slettes.», `prd.md`
  1597–1625).
- **10.12** er tilfellet `not rad.besto` uten `modellen_feilet`, altså «teksten
  sa mer enn grunnlaget». Grunnen og datoene er fra statusen kl. 17:59, ikke
  lest her.

### 6. Morgensjekken

- **Koden:** `.github/scripts/morgensjekk.py` (560 linjer) og
  `morgenrapport.py`, kjørt av `.github/workflows/morgensjekk.yml` kl. 04:47 UTC
  på GitHub. Skriptet leser bare repoet (`git`, filene; docstring 1–4), og på
  GitHub finnes ikke `data/`. Det har ingen del om KI-teksten.
- **Den planlagte Claude-kjøringen** «Morgensjekk OSE Signal» bruker det samme
  skriptet (`morgensjekk.yml` 6–7). Instruksjonen til den er ikke funnet i
  repoet eller under `~/.claude/` (se «Det som ikke er slått opp»), og
  spesifikasjonene 2.10, 2.19, 9.22 og 9.23 sier at den «endres ikke».
- **Kveldsjobbens logg:** `start/kveldshenting.ps1` skriver alt til
  `data/logg/kveldshenting-<dato>.log` i hovedkopien (28–29), og kjøringene
  22:15, 22:45, 23:15 og 23:45 (`docs/hjelp.md` 278) går til samme dag. Linjene
  om KI-teksten kommer fra `lag_ki_tekster()` i `src/ki_tekst.py`:
  - 548–562: «KI-tekst for børsdagen ‹dato› (‹tjeneste›, ‹modell›): N besto
    kontrollen, N ble stoppet av kontrollen, og modellen feilet for N. …
    Teksten om dagen: ‹om_dagen›.» `om_dagen` er «besto kontrollen», «ble
    stoppet av kontrollen», «modellen feilet» eller «sto fra før» (518–525),
    eller fra `_grunnlaget_for_dagen()`: «venter til alle aksjene har en rad
    for dagen» eller «ble ikke laget» (280–305). Uten `om_dagen` står ikke
    leddet.
  - 461–476: «Ingen KI-tekst for børsdagen ‹dato› ennå: ‹grunn›. … Teksten om
    dagen venter.» når modellen eller nøkkelen ikke er klar; 453–459 ved første
    henting.
  - 165, 177–182, 188–191 og 203: «Ingen KI-tekst i kveld.» eller «KI-teksten
    lages ikke før …» når tjenesten eller nøkkelen ikke kan brukes, og 400–403:
    uten modell skrives ingen linje om teksten.
  - 527–536: «KI-teksten stoppet …» ved en ny børsdag eller en feil.
- **Det linja kan lese uten basen,** er altså kveldsloggen for dagen. Den har
  ingen kurser eller volum. Den sier ikke det siden avgjør når den vises
  (`STEMMER_IKKE` og vakta), så morgensjekken kan si «laget», ikke «vist».

### 7. «Én dag i bildet»

**VG1** er funnet i gjennomgangen av 8.6: «VG1 rammen fulgte dagen som vises |
høy | rettet: gult følger 3 av 3 på siste børsdag, 2 av 3 merkes bare siste
børsdag (designregler §3)» (`spec-8-6-boersometeret.md` 60), med Rettet-linja
49. Regelen står i `boersometer.py` 16–19 («Rammen (designregler §3,
gjennomgangen VG1): gult betyr 3 av 3 på siste børsdag …») og som kommentar i
`app.py` 1131–1132, og i `designregler.md` §3 65–66 og 84 («Linja over om 2 av
3 bare for siste børsdag gjelder fortsatt …»). 8.17a tok den samme regelen inn
i oversikten (`markedsoversikt.py` 174–181 og 280–313).

I dag, med «Vis dagen» og en annen dag enn siste børsdag:

| Hvor | Tallet | Gul ramme / ring (3 av 3) | Mørk ramme / hvit pille (2 av 3) | Gul strek | Kilde |
|---|---|---|---|---|---|
| Børsometer, ruta | styrken den dagen, som tekst uten pille | rammen fra **siste børsdag** (`Rute.ramme`, `siste_styrke`), med merket «3 av 3 siste børsdag» | ingen | – | `boersometer.py` 168–174, 738; `boersometer.html` 112–122 |
| Børsometer, tabellen | styrken den dagen | – | – | strek (`class="gul"`) fra rammen, altså siste børsdag, uten halvfet | `boersometer.html` 159–167 |
| Oversikten, tabellen | styrken den dagen, `styrketall` uten pille | – | ikke merket | strek (`class="gul"`) og merket «3 av 3 siste børsdag» ved 3 av 3 **siste børsdag** | `index.html` 51–58, 108, 122; `markedsoversikt.py` 280–313; `app.py` 1311, 1363–1370 |
| Oversikten, søylene | endringen den dagen | gult bransjesymbol fra siste børsdag | – | – | `hovedindeks.py` 25–30; `app.py` 1311, 1454 |
| Linja over | – | Børsometer: «Gul ramme betyr 3 av 3 på siste børsdag, ‹dato›.» | – | Oversikten: «En oransje strek og «3 av 3 siste børsdag» viser aksjene som fikk 3 av 3 siste børsdag.» | `boersometer.html` 84; `index.html` 312 |

Overskriften og «N av M aksjer skilte seg ut» følger alt dagen (`app.py`
1379–1385, 8.26 tillegg 17), og det gjør også hvilke rader som skilte seg ut
(1384–1385). På siste børsdag er alt som før: rammen fra `ramme(styrke)`, pille
og ring, halvfet og strek etter terskelen. Ved en periode er signalet og rammen
siste børsdag (`boersometer.py` 337–347, `index.html` 314).

**Dagraden** i Min liste (`index.html` 127–139) er `rad.under` fra
`bygg_sammenligning()` (`markedsoversikt.py` 316–360), laget bare i Min liste
(`app.py` 1335). Endringen er fra den valgte dagen til radens siste børsdag
(349–350), vist som `‹endring›<span class="skjult"> til siste børsdag</span>`
(136). Linja over er `index.html` 203 og 205. Med forrige børsdag valgt er det
samme endring som i hovedraden, med vilje (statusen kl. 18:16). Datoene på
siden skrives med `ukedag` og `dato` (`tallformat.py`), og 8.42 gjør
kildelinja lik overalt med ukedag: «Oslo Børs · torsdag 10.12 · 18 aksjer»
(`_kildelinje.html` på 8.42). Endringen vises med `tall(…, 'endring')`, med
fortegn, bindestrek som minus og hardt mellomrom foran % (`tallformat.py` 8–9,
38–40; regel 21).

### 8. «Alle 18» og «Min liste»

- Knappene står i `nav.visvalg` to steder: oversikten (`index.html` 337–338) og
  Min liste (`index.html` 220–221). Alle fire lenkene ender på `#aksjetoppen`,
  `div.aksjetopp` med «Aksjene» og knappene (`index.html` 328 på oversikten og
  216 i Min liste), fra 8.36
  (kommentaren 322–326, gruppens svar 05.12 kl. 15:30). Stjernen sender også dit
  (`app.py` 2938, 3186–3187), og sorteringen også (`index.html` 28–29).
- **Bla i datoene:** pilene ‹ › og datofeltet i `periodevalg()` sender til
  `#{{ anker }}` (`_perioder.html` 10–11, 37, 40, 47, 59), og ankeret er
  `PERIODEANKER = "perioden"` (`app.py` 2826–2828) på `div.periodehode`
  (`index.html` 200 og 309, `boersometer.html` 79). Siden lander med
  periodeknappene øverst. Ingen skript husker hvor siden sto (søkt på
  `scrollY` og `sessionStorage` i `hjelp.js`; bare hjelpefeltet og omvisningen
  bruker dem).
- **8.42** endrer ikke ankrene. Den legger til at en dag valgt i kalenderen i
  datofeltet sendes med en gang (`hjelp.js`, siste del på 8.42), med samme
  `action` og anker, og «Til ‹måned›» på aksjesiden (tillegg F).
- Testene som låser `#aksjetoppen` på knappene: `tests/test_funnene_8_2b.py`
  475–479, `tests/test_funnene_8_23.py` 128, `tests/test_min_liste.py` 604–607,
  og flere som søkt på (`test_aksjer_som_venter_8_34.py`, `test_app.py`,
  `test_periodevalget_*.py`, `test_utseende.py`, `test_vis_meg_rundt_8_26.py`).

### 9. Hjelpen til Børsometer

Vinduet `hjelp-boersometer` (`boersometer.html` 209) har radene `ramme_gul`,
`ramme_moerk` og `ramme_uten` (`hjelpetekster.py` 359–375). Hver rad er
`<p class="merkerad">` med merket først (`_hjelp.html` 39–41). Stilen gir det
første merket `display: inline-block; min-width: 5.5rem` (`stil.css` 236), og
ruta er 13 × 13 px (237–239). Luften mellom ruta og teksten er altså det som er
igjen av 5,5 rem. 8.42 endrer høyden på merkene i `.hjelpevindu p` og
selektoren på 237, men ikke 236.

### 10. Radene i omvisningen (funnene kl. 19:00)

- **En rad** er `rad()` i `src/omvisning.py` 152–161: `<li class="omvisning-rad">`
  med `<span class="merket">` og `<span class="forklaring">`, samlet i
  `<ul class="omvisning-rader">` av `rader()` (164–165). Kortene (`kort()`,
  `kortene()`, 168–179) er ikke rader og er ikke med.
- **Bredden:** hver rad er sitt eget rutenett,
  `.omvisning-rad { display: grid; grid-template-columns: minmax(0, auto) 1fr; gap: 4px 10px; … }`
  (`stil.css` 1697), og `.omvisning-rad .merket` er `inline-flex` med
  `flex-wrap: wrap` (1698). Kolonnen med merket er altså så bred som merket i
  hver rad for seg, og forklaringene starter på ulik x når merkene er ulike.
  Radene under en gruppe i steg 29 har `padding: 0` (1781–1784), og rader med
  `bare_bred` står bare fra 1056 px (1744 og 1747).
- **Størrelsen på merkene** i boksen: `.omvisning .pille`, `.retningspille`
  (24 px høy), `.brikke.graa`, `.omvisning-ord`, `.omvisning-strek` (4 × 18 px),
  `.omvisning-ramme`, `.omvisning-rute`, `.omvisning-graf` (26 × 14 px) og de
  andre `.omvisning-*` i `stil.css` 1703–1740. Kopiene fra siden er
  `.omvisning-klon` med `font-size: 12.5px; max-width: 170px` (1743), og i en
  rad `display: inline-block` (1762). «Alle» og «Min liste» er kopier av
  `nav.visvalg a.visknapp` (`omvisning.py` 568–570 og 1128–1129), og knappen har
  stilen fra siden, `:where(.side-oversikt) a.visknapp { … min-height: 44px; padding: 0 16px; … }`
  (`stil.css` 600–603), med skriften fra kopien. Hvor stor knappen blir i
  boksen mot på siden, er ikke målt.
- **Stegene med rader** (`nr` i `_innhold()`, som er nummeret i demoen,
  `SISTE_STEG = 30`, `omvisning.py` 52), med første `rad`/`rader` i fila:
  1 (467), 2 (480), 4 (533), 5 (551, med «Alle» og «Min liste»), 6 (581), 7
  (593), 8 (615), 9 (636), 11 (675), 12 (708), 13 (764), 14 (775), 15 (805), 16
  (839), 17 (870), 18 (899), 21 (982), 23 (1031), 25 (1107), 26 (1127, med «Alle»
  og «Min liste»), 27 (1149), 28 (1171) og 29 (1211). Telt med et skript som
  leste `omvisning.py`; steg 6 har én rad.

### 11. Ringene i omvisningen (funnene kl. 19:02 og 19:04)

- **Tabellhodet:** «Selskap» er `sorterlenke()` (`a.sorter`) i `<th>`, og
  rett under står `<span class="under">★ = Min liste</span>` i den samme
  cellen (`index.html` 360), med `display: block; font-size: 12px`
  (`stil.css` 497). `a.sorter` er `inline-flex` (565).
- **Steget som ringer «Selskap»** er steg 8, «Sorter etter det som betyr noe
  for deg»: `ringer=["#aksjene thead th a.sorter", "p.sortert"]` og
  `kolonne="#kolonne-endring"` (`omvisning.py` 1333–1340). Hver `a.sorter` får
  en liten ring.
- **Ringen** tegnes av `tegnRing()` i `hjelp.js` 675–691, `O.LUFT = 8` px
  utenfor rektangelet til det ringede (221) på alle fire sider, med kant 2,5 px
  for `.liten` og 3 px ellers (`stil.css` 1802–1805). Den nederste kanten
  rundt «Selskap» ligger altså 8–11 px under lenken, der linja «★ = Min liste»
  står. Målene kommer fra `maalene()` (698–728).
- **De andre stegene som ringer i tabellhodet:** steg 7, «Signalstyrke og
  retning», med `anker=["#kolonne-signal", "#kolonne-retning"]` og
  `kolonnerader=3` (1325–1332), som gir den store ringen rundt de to
  kolonneoverskriftene og tre rader (`hjelp.js` 703), og den gule rammen rundt
  kolonnen «Endring» i steg 8 (`kolonne-gul`, 725–733). Steg 5 ringer hele
  tabellen (`anker=["#aksjetoppen", "#aksjene"]`) og streken i raden (1310–1317).
- **Ringen rundt periodeknappene** er steg 10, «Hvilken dag vil du se?»,
  `anker=[".periodehode"]` (`omvisning.py` 1353). Rett under `div.periodehode`
  står kortet `section.hovedindeks` (`_hovedindeks.html` 14, tatt med i
  `index.html` 318), så den store ringen, 8 px utenfor, går over kanten på
  kortet. Steg 11 ringer selve kortet (`anker=["section.hovedindeks"]`, 1354–1360).
- **Stegene med ring** er alle `_steg()` med `anker`, `ringer` eller `kolonne`
  (`omvisning.py` 1298–1480), og `maalene()` i `hjelp.js` 698–728 lager
  rektanglene: den store ringen rundt alt i `anker`, en liten ring rundt hvert
  treff i `ringer`, og den gule rammen rundt `kolonne`. Steg 27 ringer panelet
  med en fast ring (722–723).
- **8.42** endrer ikke tabellhodet på oversikten, `tegnRing()` eller
  `.omvisning-ring` (lest i diffen mot main). Den endrer teksten i «Slik leser
  du tabellen» og ankeret står.

### 12. Demoen (beskjeden kl. 20:10, steg 1)

- **Demotekstene:** `src/demo_ki_tekster.json` og `src/demo_ki_dagen.json`
  finnes på main. Teksten om dagen er raden `rad` i `demo_ki_dagen.json`, med
  `modell` «skrevet for hånd» (linje 83). Merket for den står i `index.html`
  (`merke_for_haand`, story 8.35), og `app.py` 343 og 2796 setter det.
  `demo_ki_tekster.json` har også tekster med «skrevet for hånd» (linje 487).
- **Demoaksjene:** demoen starter med 18 (story 8.35). Det er de 15 i
  `DEMOUNIVERS` og de tre i `EGNE_I_DEMOEN` (`demo.py` 4 og 72). «Følg en
  aksje» viser i tillegg 12 oppdiktede selskaper i `DEMOBOERSEN` (`demo.py`
  178–195). Det er HVLK, NRDE, SKRH, TNDT, VKVF (Vikvåg Forbruk), BRKR, STRM,
  LYSV, KVEI, FJHE, DATN og HAVR.
- **Investorsidene:** 15 har en side og en tegning. Det er tegnestilene i
  `SKRIFTER` (`investorsider.py` 52–67, blant dem BRFE, Brattfjell Energi) og
  16 filer i `src/static/investorsider/`. Teksten «Illustrasjon laget av KI»
  står i `investorside.html` 42. **Det er en avgjørelse at bare de 15 har en
  side.** «Story 8.35: i demoen har bare de 15 en investorside
  (investorsider.py). De tre egne har ingen, så boblen står ikke der, i stedet
  for en lenke til en side som ikke finnes.» (`_investorboble.html` 9–11.)
  Brattfjell Energi har alt en side. Vikvåg Forbruk og de 14 andre har ingen.
- **Vikvåg Forbruk** står på main fra story 2.12. 8.43 bruker den i demoen
  som aksjen under 10 MNOK (spørsmål 7 i `spec-8-43-tre-nivaaer.md`, svaret
  11.12 kl. 12:18).

### 13. «Børsdagen kort fortalt» i demoen (beskjeden kl. 20:10, steg 2)

- **Oppsettet finnes fra 8.38.** `index.html` 484–487 viser teksten med
  `ki_oppsett()` (`_ki_oppsett.html`) når `dagens_oppsett()`
  (`ki_oppsett.py` 192) godtar hver setning som en fast form. Ellers står den
  som ett avsnitt i `<p class="ki-tekst">`. Oppsettet har små overskrifter og
  én setning per `<li>`.
- **Overskriftene** er «Børsen», «Skilte seg ut» og «Bransjene»
  (`ki_oppsett.py` 59–61). Beskjeden sier «Indeksen / Hvem skilte seg ut /
  Bransjene».
- **Demoteksten om dagen får oppsettet på main.** `dagens_oppsett()` kjørt på
  `rad.tekst` i `demo_ki_dagen.json` ga tre deler: «Børsen», «Skilte seg ut»
  og «Bransjene». Det ble kjørt med Python i føringsmappa 11.12, på
  koden fra main. Appen er ikke kjørt.
- Hovedmappa står på `fad51c3e`, der 8.38 er med. Hva gruppen så kl. 20:10, er
  ikke sett her (spørsmål 21).

### 14. «i ettertid» og «Signalnett» (beskjeden kl. 20:38)

- **Når en dag får signalet i ettertid** (`src/ettertid.py` 1–24 og PRD-en,
  FR-408, «Signalet regnet i ettertid»): til slutt i hver henting regnes
  signalet for hver børsdag med kurser i basen som mangler en vurdering fra
  kvelden. Det gjelder bare aksjer i lista som har nok kursdager. Dagen mangler
  vurdering når ingen henting skrev den kvelden. Det er dagene før appen
  begynte å hente, dagene før aksjen kom med i lista (`app.py` 2763–2764:
  «En aksje som kom inn i lista senere, kan ha en rad i ettertid for
  dagen.»), og kvelder uten henting (PRD-en: «KI-tekst for små hull, 1–3
  kvelder uten henting, er ikke i v1»).
- **«Signalet er det samme» stemmer ikke helt.** Signalet regnes med `vurder()`
  fra kvelden, men med regelen og parametrene slik de er når det regnes, og
  bare med kursene til og med dagen som står i basen (`ettertid.py` 3–8).
  PRD-en sier at en vurdering skrevet senere «ville vært *dagens* parametres
  svar, ikke datidens» (tabellen under «Kveldens vurdering etterfylles ikke»).
  De riktige ordene er derfor «regnet senere, med regelen slik den er nå, og
  bare kursene til og med dagen». «Uten KI-tekst» stemmer (FR-408: «Ingen
  KI-tekst»).
- **Tekstene i dag:** hjelpen bak ? ved «Signalet dag for dag» er
  `hjelpetekster.py`, «historikken», høyst 50 ord og én ting per setning
  (8.26). På main står «… og «i ettertid» er regnet senere.». På 8.42 står
  «… «i ettertid» er regnet senere fra kursene.» (O4). Forklaringen over
  kalenderen kommer fra 8.42 (`aksje.html`, `ul.dagforklaring`): «Stiplet
  ramme og «i ettertid»: signalet for dagen ble regnet ut senere fra kursene,
  ikke samme kveld. Slike dager har ingen KI-tekst.»
- **«Signalnett» er ingen skrivefeil.** Det er navnet på det oppdiktede
  telekomselskapet SGNT i demoen (`demo.py` 156: `Aksje("SGNT", "SGNT.OL",
  "Signalnett", "Telekom")`). Det er brukt fra story 3.4
  (`spec-3-4-demoversjonen.md` 67), og det har investorside og tegning
  (`sgnt.svg`). Oppsummeringen under kalenderen er `aksje.html` 541 på main:
  «‹Måned› samlet: ‹navnet på aksjen› skilte seg ut …». På siden for SGNT gir
  den «September samlet: Signalnett skilte seg ut …». Ordet kommer fra
  demodataene, ikke fra 8.42 eller fra en mal.

### 15. Stjernen (beskjeden kl. 21:16)

- **Stjernen er et skjema** med `id="rad-‹symbol›"`, `method="post"` og
  `action="/min-liste/merk"` (`index.html` 60). Det står både på oversikten og
  i Min liste.
- **Hvor den sender i dag** (`app.py` 3125–3137): tilbake til raden
  (`#rad-‹symbol›`, gjennomgangen BH5), så raden havner øverst i vinduet. Det
  er hoppet gruppen så. Når raden blir borte, sender den til `#aksjetoppen`
  (8.2b og 8.23, ankeret fra 8.36). Det skjer når en aksje tas ut av Min liste
  i Min liste uten «Alle», eller på oversikten med «Min liste».
  *Rettet:* punkt 8 over sa at stjernen sender til `#aksjetoppen`. Det
  gjelder bare når raden blir borte.
- **Aksjesiden har ingen stjerne.** Søkt på `stjerne` i `aksje.html`. Det som
  legger en aksje i Min liste der, er «Lagre og følg med» i notatet
  (`aksje.html` 587 og `_notatpanel.html` 48, punkt 3).
- **Omvisningen** viser stjernene som kopier fra siden (`omvisning.py`
  558–566, 8.38 AK41). Kopiene er ikke skjemaer.
- **Svaret på spørsmål 12 kl. 18:20** («sorteringen og stjernen beholder
  landingen ved «Aksjene»») gjelder ikke lenger for stjernen. Sorteringen står.

## Akseptkriteriene

Hvert kriterium har en test som feiler før byggingen, i demoen og i den ekte
versjonen (en testbase under `tmp_path`, regel 22) der det gjelder. Tekst i «…»
merket «gruppens» står ordrett. Tekst merket «forslag» er denne
spesifikasjonens, og alle nye tekster står i «Til gruppen før flettingen».

**A. «Signalet forklart» (U158–U160, beskjeden kl. 17:50)**

- **AK1 Merkene på linja (U158).** I KI-oppsettet står T, B og I til venstre på
  samme linje som setningen, som Blandet. Nettlesertest ved 390, 1280 og 1920 px
  på aksjesiden for BRFE i demoen: merket og første linje i setningen har
  overlappende loddrett utstrekning (toppen av merket er under toppen av
  linjeboksen og over bunnen), og merket er til venstre for teksten.
- **AK2 «Positiv · 17 dager» (U160).** Leddene i setningen om de siste 20
  børsdagene vises som pillen og «· N dager» (forslag; «1 dag» i entall,
  spørsmål 6). Tallet har prikket strek som før. Leddet med modellens ord
  («positivt 17») står ikke synlig, og skjermleseren får hele setningen som
  før (forslag: setningen i `<span class="skjult">`). Testen bruker en tekst i
  formen `SISTE_20` med alle fire retningene.
- **AK3 KI-formene er urørt.** `ki_formene.py`, `ki_prompt.py`,
  `ki_kontroll.py`, `ki_dagen.py` og `ki_tekst.py` er ikke i diffen, og
  `AVTRYKK` i `tests/test_ki_dagen.py` og `tests/test_ki_modell.py` er
  uendret. U159 er ført i `docs/ux-logg.md` med at «Aksjen gikk samme vei som
  hovedindeksen.» og setningen etter er KI-former og står, og hva som ble gjort
  med «Signalet ble slik denne dagen.» (spørsmål 5).

**B. Notatkortet (beskjeden kl. 18:10)**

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
- **AK6 Ingen ny migrering.** `src/migrasjoner/` er ikke i diffen. De nye rutene
  står i `_RUTER_MED_BASE` og `_SKRIVERE` (`app.py` 447–494), og skriver
  bare `notatlinje` (regel 22, tillegget 08.12).
- **AK7 Linja ved «Lagre og følg med».** Rett under knappene, der knappen står
  (de tre stedene i «Det som er slått opp» 3), står én linje: «“Lagre og følg
  med” lagrer notatet og legger aksjen i Min liste ★.» (gruppens ord fra
  beskjeden kl. 18:10). Navnet på knappen står. Der knappen ikke står (aksjen
  har stjerne), står ikke linja. Linja bruker ikke ord fra `RAADSORD`.

**C. Bunnteksten (svaret kl. 18:12)**

- **AK8 Bunnteksten er borte.** Ingen side har «Versjon 1 er ferdig.» eller
  `class="under-arbeid"`, i demoen og den ekte versjonen. `UNDER_ARBEID`,
  `UNDER_ARBEID_TEKST` og `under_arbeid` finnes ikke i `src/`, og
  `<footer class="bunnlinje">` som spørsmål 7 avgjør. Testene i `test_app.py`
  1692–1718 og `test_demo.py` 551 og 632 er snudd til å kreve at teksten ikke
  står; `_avtrykk_bak_bildet` er uten leddet.
  *Utvidet 2026-12-12 (gruppens funn kl. 18:01):* «Versjon 1 er ferdig.» sto
  også nederst på «eodhd.com i demoen» (`eodhd_demo.html`), siden «Åpne
  eodhd.com» i «Kom i gang» åpner. Linja fjernes i den felles rammen, ikke
  side for side. Alle sidene i appen bruker `_ramme.html`, også eodhd-siden,
  basefeilen og «Er du sikker?»; 404 og 405 er Flasks egne sider uten ramme.
  Testen går gjennom alle GET-adressene i `app.url_map`, med symbolet fylt
  inn av den første aksjen i tabellen, valgene på oversikten, i Min liste og
  på dagene, 404 og 405, «Er du sikker?» og basefeilen (503), i demoen og i
  den ekte versjonen med testbase. Den feiler på main før 8.44.

**D. «Børsdagen kort fortalt» og morgensjekken (svaret kl. 18:12)**

- **AK9 Én setning per grunn.** Med en rad i KI-loggen for dagen står, i
  stedet for «Dagen er uten KI-tekst.»:
  - modellen feilet: «Dagen er uten KI-tekst: modellen ga ingen tekst da hentingen gikk.»
  - teksten besto ikke kontrollen: «Dagen er uten KI-tekst: teksten sa mer enn grunnlaget, og ble ikke vist.»
  - grunnlaget i raden er ikke det siden regner: «Dagen er uten KI-tekst: grunnlaget er endret etter at teksten ble laget.» (svaret kl. 18:40 på spørsmål 10)
  - vakta mot råd: «Dagen er uten KI-tekst: teksten ble stoppet, fordi den kunne leses som et råd.»

  Setningene er gruppens (se «Grunnlaget», og svaret kl. 18:40 for den tredje). Uten rad står setningene som i
  dag (`app.py` 2741–2757). En rad som ikke gjelder dagen, og en feil ved
  lesingen, gir «Dagen er uten KI-tekst.» som før. `bygg_dagsvisning()` gir
  grunnen; den leser ikke mer enn i dag (AD-10). Testen har én rad per grunn i
  en testbase, og 10.12-tilfellet (besto ikke, modellen feilet ikke).
- **AK10 Ingen setning lover ny tekst (FR-604).** Ingen av setningene i AK9
  har «på nytt», «senere», «igjen» eller «kommer»; testen leser konstantene.
- **AK11 Morgensjekken: ingen kode, venter på gruppen.** Etter svaret kl.
  18:40 på spørsmål 8 har 8.44 ingen kode i morgensjekken: `morgensjekk.py` og
  `morgenrapport.py` er ikke i diffen. Den planlagte morgenoppgaven «Morgensjekk
  OSE Signal» skulle få én setning om å lese linja «Teksten om dagen:» i
  kveldsloggen. Men oppgaven kjører i skyen og kloner det offentlige repoet, så
  den har ikke `data/logg/` og kan ikke lese kveldsloggen (statusen kl. 18:51).
  Gruppen har fått spørsmålet om det skal bli videre arbeid. AK11 venter på
  svaret og har ingen test før det. Ordene i spørsmål 9 gjelder hvis linja kommer.
  *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* ingen setning og ingen
  kode. Morgenoppgaven kjører i skyen og ser ikke kveldsloggen. Grunnen vises
  på «Børsdagen kort fortalt» (AK7–AK10). En morgensjekk som kjører på PC-en,
  føres som videre arbeid. AK11 er da at `morgensjekk.py`, `morgenrapport.py`
  og morgenoppgaven ikke endres i 8.44. Spørsmål 9 faller bort.

**E. «Én dag i bildet» (beskjeden kl. 18:10, spørsmålet kl. 18:11, svaret kl. 18:20)**

- **AK12 Børsometer følger dagen.** Med «Vis dagen» og en annen dag enn siste
  børsdag har ruta gul ramme ved 3 av 3 **den dagen**, mørk ramme ved 2 av 3
  den dagen, og ingen ramme ellers; tallet står i pillen med ring (`tre-av-tre`)
  eller hvit pille (`to-av-tre`) som på siste børsdag. Merket «3 av 3 siste
  børsdag» finnes ikke lenger (`MERKET`, `boersometer.py` 738, og plassen det
  regnes inn i, 688, 764, 787, 880, 892). Tabellen under har halvfet og strek
  etter terskelen for dagen, som på siste børsdag (`class="utslag"`, `alle`).
  Testen bruker en dag der en aksje har 3 av 3 den dagen og ikke siste børsdag,
  og en med 3 av 3 siste børsdag og ikke den dagen.
- **AK13 Oversikten følger dagen.** Med «Vis dagen» har raden pille, halvfet og
  gul strek etter styrken den dagen, som på siste børsdag, og merket «3 av 3
  siste børsdag» (`gul-siste`) finnes ikke. Søylene som spørsmål 11 avgjør.
- **AK14 Siste børsdag og perioden er som før.** HTML-en for oversikten,
  Børsometer og Min liste uten valgt dag, og med en periode, har de samme
  klassene for rammene, pillene og radene som før byggingen. Denne testen er
  et vern og består også før byggingen; det står i testen.
- **AK15 Dagraden er en uttalt sammenligning (svaret kl. 18:20).** Rammen,
  ringen og streken i AK12–AK14 gjelder ikke dagraden. Tallet i dagraden har
  formen «‹dag› → ‹siste›: ‹endring›», for eksempel «08.10 → 09.10: ‹endring›»
  i demoen, med endringen som `tall(…, 'endring')` (spørsmål 16). Velges
  forrige børsdag i Min liste, har linja over tabellen setningen «Det er den
  samme endringen som siste børsdag.» (gruppens), og ved en annen dag eller en
  periode står den ikke. Testen feiler mot koden fra før, i demoen (08.10 og
  07.10 mot 09.10) og i en testbase.
- **AK16 Tekstene sier dagen.** Hvert sted i tabellen under «Tekstene som
  endres» har den nye teksten. Linja over tabellen på oversikten og
  Børsometer sier «den dagen», ikke «siste børsdag».
- **AK17 Vakta mot «siste børsdag».** Ny test som feiler først. Den leser
  - sidene i demoen og i en testbase: oversikten, Børsometer og Min liste,
    både siste børsdag, en valgt dag og en periode, og aksjesiden;
  - alle hjelpetekstene i `hjelpetekster.py`, slik de vises;
  - alle stegene i omvisningen, i begge versjonene;
  - malene i `src/templates/`, uten Jinja-kommentarene;
  - `docs/hjelp.md` fra «Demoen».

  Teksten tas uten tagger og med vanlige mellomrom, og deles i setninger. En
  setning feiler når den har `\b(ramm\w*|ring\w*|strek\w*)\b` og «siste
  børsdag» (i den rekkefølgen eller omvendt), eller «‹N› av ‹N› siste
  børsdag» (også `av {{ antall_sjekker }} siste børsdag` i malene). Unntak står i
  en liste i testen, med grunnen, og testen feiler også hvis et unntak ikke
  lenger finnes. Med forslaget er det ett: «dagen grafen viser, er en strek med
  datoen» i `docs/hjelp.md` 178 (kursgrafen, ikke signalet). Min liste med
  «Sammenlign siste børsdag med» har ingen setning som treffer.
  *Svar 12.12 kl. 22:32 (gruppen, rådet anbefalte det):* vakta får ingen
  unntak for T11 og T12. De to unntakene som ble lagt inn for dem, tas bort,
  og de to setningene får nye ord (se T11 og T12).
- **AK18 Hjelpen, omvisningen og PRD-en følger** (se «Dokumentene»). FR-106,
  FR-105, FR-101 og designregler §3 sier at rammen, ringen og streken gjelder
  dagen siden viser, og at dagraden er en sammenligning.

**F. «Alle 18» og «Min liste» (funnene kl. 18:14, svaret kl. 18:20)**

- **AK19 Siden blir stående.** De fire lenkene i `nav.visvalg` ender på
  `#perioden`, som pilene i datoene (forslag, spørsmål 13). Sorteringen og
  stjernen lander som før på `#aksjetoppen` (spørsmål 12). Nettlesertest ved 390,
  1280 og 1920 px, i demoen, på oversikten og i Min liste: siden åpnes slik den
  står etter et trykk på en pil i datoene (`#perioden`), «Alle» og «Min liste»
  trykkes etter tur, og toppen av `div.periodehode` er på samme sted i vinduet
  før og etter (±1 px), og periodeknappene og datofeltet er i vinduet.

**G. Hjelpen til Børsometer (beskjeden kl. 18:10)**

- **AK20 Mindre luft.** I vinduet «Børsometer» er avstanden fra høyre kant av
  ruta til første tegn i teksten høyst 12 px (forslag, spørsmål 15) i de tre
  radene, ved 390, 1280 og 1920 px. Nettlesertest som måler den før og etter.
  Radene i de andre vinduene er som før.

**H. Avtrykkene, bildene og dokumentene**

- **AK21 Avtrykkene** regnes ut på nytt i samme commit som filene (se
  «Avtrykkene og bildene»).
- **AK22 Bildene** som endres, tas på nytt i demoen, og
  `docs/skjermene.md` får en del for 8.44 med bildene før og etter av det som
  er nytt.
- **AK23 Dokumentene** følger i samme commit som endringen de beskriver
  (regel 19), og PRD-en har datert linje under «Endringer etter 12.11».

**I. Radene i omvisningen (funnene kl. 19:00)**

- **AK24 Forklaringene starter på samme x.** I hvert steg med rader har
  kolonnen med merkene fast bredde, så alle forklaringene i steget starter på
  samme x. Forslag: én bredde per steg (`.omvisning-rader` som rutenett med
  `subgrid`, eller en fast bredde som `--merkekolonne`), så et steg med korte
  merker ikke får unødig luft (spørsmål 17). Merkene tegnes i samme størrelse
  som i appen, og «Alle» og «Min liste» i steg 5 og 26 er ikke høyere eller
  bredere enn de samme knappene på siden. Nettlesertest ved 390, 1280 og 1920
  px, i demoen og i den ekte versjonen (testbase): for hvert steg med rader
  måles venstre x for `.forklaring` i hver synlige rad, og alle i steget er like
  (±1 px). I steg 5 og 26 måles høyden (og bredden) på kopien av «Alle» og «Min
  liste» i boksen mot `nav.visvalg a.visknapp` på siden, og kopien er ikke
  større (±1 px). Rader som er skjult (`bare_bred` under 1056 px, eller tatt bort
  av `data-krever`), er ikke med.

- **AK25 Ingen ring krysser eller dekker andre elementer (funnene kl. 19:02
  og 19:04).** Erstatter kriteriet fra kl. 19:02. I hvert steg med ring krysser
  eller dekker ingen ring noe annet synlig element på siden enn det steget
  ringer og elementene inni det, heller ikke kanten på et kort. To eksempler
  fra gruppen: ringen rundt «Selskap» i steg 8 dekker ikke «★ = Min liste», og
  ringen rundt periodeknappene i steg 10 går ikke over kortet «Hovedindeksen».
  - **Stegene:** alle stegene med `anker`, `ringer` eller `kolonne` i
    `omvisningen()`. Testen finner dem selv av dataene, så et nytt steg kommer
    med. Kjøres i demoen ved 390, 1280 og 1920 px, med tabellen rullet slik
    skriptet lar den stå.
  - **Hva som måles:** for hver `.omvisning-ring` tar testen rektangelet
    (`getBoundingClientRect`), og det indre rektangelet uten kanten
    (`border-width` fra stilen). Mot den måles hvert synlig element på siden,
    utenfor boksen og utenfor ringene: tekstene (rektanglene til tekstnodene,
    med en `Range`), og elementene som tegner noe selv (en kant, en bakgrunn
    som ikke er gjennomsiktig, en knapp, et felt, et bilde eller en SVG).
  - **Synlig:** bredde og høyde over 0, ikke `display: none`, ikke
    `visibility: hidden`, `opacity` over 0, og innenfor vinduet eller boksen
    elementet ruller i.
  - **Krysse:** ringens rektangel og elementets rektangel overlapper med mer enn
    1 px i begge retninger (marginen er 1 px), og elementet står ikke helt inne
    i det indre rektangelet (med 1 px margin). For et element med kant eller
    bakgrunn (et kort) teller det også som kryssing når ringen står inne i
    kortet, men går over kortets kant: ringen må da stå helt innenfor
    kortets indre kant.
  - **Unntak:** det ringede, elementene inni det, og kortene og boksene rundt
    det ringede så langt ringen står helt innenfor dem. Andre unntak står i en
    liste i testen med grunnen, og testen feiler hvis et unntak ikke lenger
    trengs.

- **AK26 Demosjekken (beskjeden kl. 20:10, steg 1).** Spesifikasjonen har en
  tabell med hver endring i 8.38, 8.39, 8.42, 8.43 og 8.44. Kolonnene er
  endringen, «sjekket i demoen» (ja eller nei) og testen som viser det. En
  endring som ikke virker i demoen, rettes i 8.44 eller står som funn til
  gruppen.
- **AK27 Demotekstene og ordlista.** De lagrede KI-tekstene i demoen
  (`demo_ki_tekster.json`, `demo_ki_dagen.json` og tekstene skrevet for hånd)
  får ordlistas ord der de avviker. Formene står, merket for tekster skrevet
  for hånd står, og hver tekst består fortsatt kontrollen.
- **AK28 Investorsidene i demoen** som spørsmål 20 avgjør. Hver side lages som
  de andre, med en tegning merket «Illustrasjon laget av KI». Ingen ekte
  selskaper eller kurser.
  *Svar 11.12 kl. 20:41 (gruppen, rådet anbefalte det):* alle 30 demoaksjene
  har investorside. De 15 i `DEMOUNIVERS` og Vikvåg Forbruk (VKVF) får siden
  med tegning, merket «Illustrasjon laget av KI». VKVF får en ny tegning som
  de andre. De 14 andre, altså de tre i `EGNE_I_DEMOEN` og de 11 andre i
  `DEMOBOERSEN`, får en enkel side med samme oppsett og tekst, men uten
  tegning. Ingen ekte selskaper eller kurser. Boblen «Investorsiden til …»
  står da for alle 30. Kommentaren om 8.35 i `_investorboble.html` 9–11
  rettes, og `har_demoside()` gir sant for alle demoaksjene.
  *Rettet 2026-12-12 (gruppens svar 12.12 kl. 17:40):* demoaksjene er 27,
  ikke 30: de 15 i `DEMOUNIVERS` og Vikvåg Forbruk med tegning (16), og de
  andre 11 med en enkel side. Talt i koden på grenen: 27 sider, 16 med
  tegning.
- **AK29 Testene for demoen.** En test feiler hvis en lagret demotekst ikke
  består kontrollen. En test feiler også hvis en demoaksje mangler
  investorside eller tegning, med de aksjene spørsmål 20 gir.
  *Svar 11.12 kl. 20:41:* testen går gjennom alle 30 demoaksjene. Den feiler
  hvis lenken til investorsiden er død (svarer ikke 200) eller siden mangler.
  Den sjekker også at de 16 med tegning har tegningen og merket. Testen
  finner aksjene fra `DEMOUNIVERS`, `EGNE_I_DEMOEN` og `DEMOBOERSEN`, så en ny
  demoaksje kommer med av seg selv.
- **AK30 Dagsteksten linje for linje, i begge versjonene (steg 2).** Teksten
  under «Børsdagen kort fortalt» står med én setning per linje, i grupper:
  indeksen, hvem som skilte seg ut og bransjene. Det er bare visning, så
  teksten, formene, prompten og kontrollen endres ikke. Linja om Min liste
  med «Skrevet av appen» står. Spesifikasjonen viser bilder før og etter
  under «Til gruppen før flettingen». Hva som endres, avgjør spørsmål 21.
  *Svar 11.12 kl. 20:35 (gruppen, rådet anbefalte det):* faller bort. 8.38
  viser allerede dagsteksten gruppert, og funnet ble gjort i en gammel
  ZIP-kopi fra 03.12. Overskriftene fra 8.38 står. AK26–AK29 står.
- **AK31 En ZIP har versjonen fra den dagen den ble lastet ned (svaret kl.
  20:35).** `docs/hjelp.md` får én setning under «Mappa finnes fra før.»: en
  ZIP har versjonen fra den dagen den ble lastet ned, og for å få en nyere
  versjon lastes en ny ZIP ned. Hjelpen er levende (regel 19), så setningen
  skrives der den står, uten Rettet-linje. README-en endres ikke. En test
  finner setningen under overskriften.

- **AK32 Lenke til siste børsdag i demoen (gruppens svar kl. 20:33, rådet
  anbefalte det).** I demoen står setningen «Ingen KI-tekst for denne dagen:
  demoen har KI-tekst bare for siste børsdag.» (`GRUNNER[INGEN_I_DEMOEN]`,
  `ki_visning.py` 91, satt i `app.py` 2689) i «Signalet forklart». Rett etter
  den kommer lenken «Se KI-teksten for ‹ukedag dato› ›». Den åpner samme aksje
  på siste børsdag. Appen regner datoen med de samme funksjonene som
  ellers (`ukedag` og `dato` i `tallformat.py`), i samme form som kildelinja
  med ukedag fra 8.42. Lenken står bare i demoen, og setningen endres ikke.
  Testen skrives først og feiler før koden. Den finner lenken med riktig dato
  og adresse i demoen på en eldre dag, og at lenken ikke står i den ekte
  versjonen eller på siste børsdag. Den eldre testen i
  `tests/test_funnene_8_2b.py` 242 sjekker hele `<p class="uten">` og må
  kanskje endres. Hvis den gjør det, føres det under «Eldre tester som må
  endres».

- **AK33 Grunnen til «i ettertid» (beskjeden kl. 20:38, steg 1).** Hjelpen bak
  ? ved «Signalet dag for dag» og forklaringen over kalenderen fra 8.42 sier
  hvorfor dagen er regnet i ettertid, med ordene fra punkt 14. Forslag til
  forklaringen over kalenderen: «Stiplet ramme og «i ettertid»: appen skrev
  ingen vurdering den kvelden, fordi kursene ikke ble hentet da (før appen
  begynte å hente, før aksjen kom med i lista, eller en kveld uten henting).
  Signalet er regnet senere, med regelen slik den er nå og bare kursene til og
  med dagen. Slike dager har ingen KI-tekst.» Forslag til hjelpen, innenfor 50
  ord og én ting per setning: «… «i ettertid» er regnet senere fra kursene,
  fordi appen ikke hentet den kvelden.» Begge tekstene vises i «Til gruppen
  før flettingen». Ordtellingen for hjelpen testes som før.
  *Svar 11.12 kl. 20:46 (gruppen, rådet anbefalte det; spørsmål 23):*
  forklaringen over kalenderen blir «Stiplet ramme og «i ettertid»: appen
  skrev ingen vurdering den kvelden, fordi kursene ikke ble hentet da (før
  appen begynte å hente, før aksjen kom med i lista, eller en kveld uten
  henting). Signalet er regnet senere fra kursene, med regelen slik den er nå.
  Slike dager har ingen KI-tekst.» Hjelpen bak ? kan si «bare kursene til og
  med dagen», innenfor 50 ord.
- **AK34 «Signalnett» (steg 2).** Ingen endring, fordi det er navnet på
  demoselskapet SGNT (punkt 14). Ingen test, fordi det ikke er noe å rette.
  Spørsmål 22.
  *Svar 11.12 kl. 20:46 (gruppen, rådet anbefalte det):* som foreslått, ingen
  endring.

- **AK35 Stjernen flytter ikke siden (beskjeden kl. 21:16).** Et trykk på
  stjernen, inn i eller ut av Min liste, lar siden stå der den sto, som «Alle»
  og «Min liste» i AK19. Raden havner ikke øverst. Med skript sender
  skjemaet med hvor siden sto, og siden ruller tilbake dit etter svaret. Uten
  skript lander siden som før, ved raden eller ved `#aksjetoppen` når raden
  blir borte. Det gjelder oversikten og Min liste. Aksjesiden har ingen
  stjerne, og omvisningen har bare kopier (punkt 15).
  *Nettlesertest* ved 390 og 1280 px, i demoen, på oversikten og i Min liste,
  inn og ut. Den måler at stjernens rad, eller raden over når raden blir
  borte, er på samme sted i vinduet før og etter trykket (±1 px).
  *Rader som flytter seg* fordi lista sorteres på nytt, står som før. Testen
  måler også om raden er i vinduet etter trykket, og spesifikasjonen sier fra
  der den ikke er det (spørsmål 24).
  *Tatt ut 2026-12-13 (gruppens svar kl. 11:30, rådet anbefalte det):* AK35
  er ikke med i 8.44. Stjernen oppfører seg som på main, og koden og testene
  for AK35 er fjernet. Funnet står under «Videre arbeid».
- **AK36 Den gule streken i kalenderen (beskjeden kl. 13:08, steg 1).**
  Kalenderen tegner gul strek i kanten bare ved 3 av 3: klassen `alle` settes
  når `dag.vurdering.styrke == antall_sjekker` (`src/templates/aksje.html`
  587), og streken er `li.dag.alle` i `src/static/stil.css` 958. Forklaringen
  «Gul strek i kanten: 3 av 3 den dagen.» (aksje.html 548) stemmer med den.
  «Gul strek» med «2 av 3 eller 3 av 3» i «Slik leser du signalet»
  (`src/templates/index.html` 301) gjelder radene i tabellen på oversikten.
  Etter svaret på spørsmål 26 endres ingen tekst og ingen regel. Testen feiler først og
  ser at forklaringen under kalenderen stemmer med regelen som tegner streken,
  i demoen og i den ekte versjonen (en testbase).
- **AK37 «av dem i ettertid» (beskjeden kl. 13:08, steg 2).** Linja over
  kalenderen, «3 ganger siden 13.03, sist 09.10, 1 i ettertid.», blir
  «…, 1 av dem i ettertid.», og flertall likt: «2 av dem i ettertid». Teksten
  står i `aksje.html` 539 (`{{ alle_sjekkene.ettertid }} i ettertid`). Med en
  test som feiler først. Teksten vises gruppen før flettingen.
- **AK38 Boksen ved grafen i steg 15 og 16 (beskjedene kl. 13:41 og 13:45).**
  I dag har steg 15 («Linjene i grafen») og 16 («Merkene på kurslinja»)
  `boks="oeverst"` (`src/omvisning.py` 1391–1392, svaret 11.12 kl. 13:45 på
  spørsmål 20 i 8.39). Boksen står da over kortene «Målt mot» og «Sum», mens
  grafen står lenger ned og delvis utenfor skjermen.
  - Ved 1280 px og bredere: siden ruller så grafen er synlig, og boksen står
    ved siden av eller rett under grafen uten å dekke noen del av den
    (linjene, merkene, båndet, volumet eller navnene til høyre). Boksen er
    høyst ca. 420 px bred, og teksten brytes over flere linjer. Den smale
    boksen fra steg 18 (`boks="smal"`) kan brukes.
  - Ved 390 px står boksen fortsatt øverst med grafen under, som svaret på
    spørsmål 20.
  - Det gjelder de samme stegene i den ekte versjonen (29 steg), der 15 og 16
    også er grafen.
  - Steg 16 får korte linjer (Positiv, Negativ, Blandet, regnet i ettertid,
    justeringsdag). Gammel og ny tekst legges fram for gruppen før byggingen.
    Tillegget om «korte linjer» som beskjeden kl. 13:45 viser til, har ikke
    kommet til vinduet ennå.
  - Testen feiler først: en nettlesertest ved 390, 1280 og 1920 px, i demoen
    og den ekte versjonen. Ved 1280 og 1920 står boksen innenfor grafens
    høyde eller rett under, grafen er synlig, boksen overlapper ikke grafens
    ramme, og boksen er høyst ca. 420 px bred. Ved 390 står boksen øverst.
  - Bilde før og etter legges ved «Til gruppen før flettingen».
  *Endret 2026-12-12 (gruppens ønske kl. 18:21), erstatter «ved siden av
  eller rett under grafen»:* gruppen vil trykke «Neste» og «Tilbake» gjennom
  hele omvisningen uten å flytte musa. Steg 15 og 16 får boksen på samme
  sted som de andre stegene, nede til høyre: `boks="oeverst"` tas bort, og
  «Lukk», «Tilbake» og «Neste» står på samme sted som i steg 14 og 17. Siden
  ruller så grafen står over boksen, og boksen er smal og lav, med de korte
  linjene fra spørsmål 27, og dekker verken kurslinja eller merkene på den.
  Dekker den en del av volumet eller navnene til høyre ved 1366 × 768, legges
  det fram som et spørsmål med bilde. Ved 390 px står boksen øverst som før.
  Testen feiler først: ved 1280 og 1920 px står de tre knappene på samme
  punkt i steg 14, 15, 16 og 17 og i alle stegene, som i AK43, og boksen i
  steg 15 og 16 overlapper ikke kurslinja.
- **AK39 Boksen i steg 10 «Hvilken dag vil du se?» (beskjeden kl. 14:02).**
  I dag er innholdet tre kort ved siden av hverandre (`kortene(...)` i
  `src/omvisning.py` 663–673). Den tredje kolonnen er kuttet, knappene står
  under hverandre, og det kommer et vannrett rullefelt.
  - Ny form: tre rader i en boks på ca. 420 px, med knappene til venstre og
    forklaringen til høyre. «‹Fredag›» – «Siste børsdag»; «1 uke», «1 mnd» –
    «Endringen over en periode»; ‹ dato › på én linje, og «Vis dagen» når den
    står på siden – «Bla, eller velg en dag». Under radene står «Alt på siden
    følger valget.» og den grå linja om «I år» og «1 år».
  - Navnet på den første knappen leses fra siden, som i dag (8.38, AK30).
  - Boksen står på samme sted som i dag, med samme hjørne og anker
    (`.periodehode`). Bare formen inni endres, og ingen tekst endres. Det
    gjelder demoen og den ekte versjonen.
  - `kortene()` brukes også i fem andre steg (`omvisning.py` 472, 598, 735,
    1080 og 1282). Bare steg 10 endres.
  - Testen feiler først: en nettlesertest ved 390, 1280 og 1920 px, i begge
    versjonene. Boksen står på samme sted som før, har ikke vannrett
    rullefelt, ingen kontroll er kuttet, og boksen er høyst ca. 420 px bred
    (ved 390 px: full bredde minus margen).
  - Bilde før og etter legges ved «Til gruppen før flettingen».
- **AK40 Investorsiden i steg 20 «Slik ser det ut i demoen» (beskjeden kl.
  14:10–14:12).** Steg 20 har ankeret `main header.selskap`
  (`src/omvisning.py` 1416), og boksen står nede til høyre. Når steget åpnes,
  ruller siden så slagordet og hele teksten under det («Oppdiktet selskap i
  demoen. I den ekte versjonen åpner lenken …») er synlige og ikke dekket av
  boksen. Boksen flyttes ikke.
  - Får tegningen og teksten ikke plass samtidig, gjøres tegningen mindre i
    dette steget, ikke teksten. Teksten brytes før boksen, så ingen linje går
    inn under den.
  - Testen feiler først: en nettlesertest ved 390, 1280 og 1920 px. Boksen
    står på samme sted som før, hele teksten under slagordet er synlig i steg
    20, og boksen overlapper ingen tekst. Testen gjelder alle investorsidene i
    demoen som har tegning (16 etter AK28).
  - Bilde før og etter legges ved «Til gruppen før flettingen».
- **AK41 Ringen i steg 9 tar med Min liste (beskjeden kl. 16:18, steg 1).**
  I dag ringer steg 9 bare KI-oppsettet (`anker` i `src/omvisning.py`
  1359: `#boersdagen-kort-fortalt .ki-oppsett`, etter ECH12 i 8.38). Ringen
  skal også ta med linja om Min liste med radene og «Skrevet av appen.» når
  den står der (`min_liste(...)` i `src/templates/index.html` 499), i demoen
  og den ekte versjonen. Testen feiler først: ringen omslutter Min liste-delen
  når den vises. ECH12 sa at hele delen var høyere enn plassen over boksen;
  det sjekkes ved 1366 × 768 og 1920 × 1080 som før.
- **AK42 Linja om Min liste (beskjeden kl. 16:18, steg 2).** I dag står
  «I Min liste skilte», så radene, og så «seg ut.» alene under
  (`src/ki_oppsett.py` 237, `slutt=" seg ut."`, og
  `src/templates/_ki_oppsett.html` 38). Den blir «I Min liste skilte disse
  seg ut:» over radene, med ingenting etter, og «I Min liste skilte denne seg
  ut:» når det bare er én aksje og ingen «annen» eller «andre». Det gjelder
  appens egen linje, ikke KI-teksten. Linja regnes ut når siden vises
  (`min_liste_linje` i `src/dagsgrunnlag.py` 261, kalt fra `src/app.py`
  2850), og lagres ikke, så ingen lagret vurdering endres. «Ingen av aksjene
  i Min liste skilte seg ut.» står som før. Med en test som feiler først.
  Teksten vises gruppen før flettingen.
- **AK43 Utseendet i omvisningen uten felles mal (svaret 12.12 kl. 16:30).**
  Den felles malen ble ikke valgt: prøven viste en smalere side, flere brudd
  og «Neste» som flyttet seg. Prøvegrenen og worktreen er slettet. I stedet,
  bare utseende og ingen tekst:
  - (a) Steg 18, 19, 20, 28 og 29 får merket eller knappen i en fast kolonne
    til venstre, og kortene står som rader.
  - (b) Alle steg med en grå fotnote får en tynn strek over den.
  - (c) Bredden er som nå: 460 px, og 420 px i steg 18 (`boks="smal"`).
    Boksen står nede til høyre og vokser oppover som i dag, så «Lukk»,
    «Tilbake» og «Neste» står på samme sted i alle steg.
  - AK38 og tilleggene for steg 10, 15, 16 og 20 gjelder fortsatt.
  - Testen feiler først: ved 1280 og 1920 px står knappene på samme sted i
    alle steg, streken står over fotnoten der det er en, og ingen rad i de
    fem stegene brytes mer enn på main.
  - Bilder før og etter av de fem stegene legges ved «Til gruppen før
    flettingen».

- **AK44 Omvisningen åpner seg selv tre ganger (gruppens svar 12.12 kl.
  17:55).** Før åpnet omvisningen seg selv bare første gang på oversikten,
  husket i localStorage med nøkkelen `O.VIST = "ose-omvisning-vist"`, som
  demoen og den ekte versjonen delte på 127.0.0.1:8000.
  - Den åpner seg selv de tre første gangene oversikten åpnes uten valg, som
    før bare på oversikten. Gangene telles hver for seg i demoen
    (`ose-omvisning-demo`) og den ekte versjonen (`ose-omvisning-ekte`).
    Siden sier versjonen i `data-versjon` på `div#omvisning`.
  - «Lukk», Esc og siste steg skriver `lukket`, og da åpner den seg ikke selv
    igjen i den versjonen. Knappen «Omvisning» virker som før og teller ikke.
  - Den gamle nøkkelen leses ikke, så den regnes som ingen gang. Det er det
    enkleste: ingen kode leser den, og ingen flytter den over.
  - Ingen migrering. Testen kjøres i Node (`O.skalAapneSelv`,
    `O.etterAapning`, `O.vistNoekkel`) og feiler først: gang 1, 2 og 3, ikke
    4, ikke etter `lukket`, og hver sin nøkkel. Nettlesertesten TH4 fra 8.37c
    prøver det samme på siden.
  - Tekstene som sa «første gang», rettes etter regel 19: `README.md` 15 og
    114 og `docs/hjelp.md` 222. Bare de setningene endres i README-en.

- **AK45 Linja om nøkkelen i demoen står over kortene (gruppens svar 12.12
  kl. 18:03).** I «Din egen liste: kom i gang» i demoen (`_egne.html`) står
  «✓ Slik kommer du i gang i den ekte versjonen. Demoen trenger ingen
  nøkkel.» over de tre kortene, under innledningen, i samme stil som linja
  med ✓ (`noekkelstatus virker` med `hake`). Linja «✓ Demoen trenger ingen
  nøkkel.» nederst i kort 2 er tatt bort. Kortene, knappene og teksten i den
  ekte versjonen er som før. Testen feiler først: linja står én gang i
  demoen, over kortene og ikke i kort 2, og ikke i den ekte versjonen.
  Bildet av «Din egen liste» tas i bilderunden søndag.

- **AK46 Hjelpen ved «Følg en aksje» (gruppens svar 12.12 kl. 19:00).**
  - Steg 1: en ny tekst i hjelpen bak «?», `ny_paa_boersen_folg`, fordi
    `foelg_en_aksje` alt har tre setninger (8.0c): «En aksje som er ny på
    børsen, får signal først når den har 51 børsdager med kurser. En aksje
    som tas av børsen, får ingen nye kurser og blir stående med siste dag.»
    Tallet er `nodvendige_dager()`. Begge halvdelene er slått opp i koden: en
    aksje med færre dager får grunnen `signal_ikke_regnet` (FR-204), og
    hjelpen ved signalet sier alt «Signalet trenger 51 børsdager med kurser»
    (`hjelpetekster.py` 765), og en aksje med kurser som ikke får nye, står i
    tabellen med sin siste dag og telles som «mangler kurs»
    (`markedsoversikt.maalte_aksjer`). Bare en egen aksje uten en eneste kurs
    tas ut av seg selv (`valg.uten_rader`). Appen vet ikke at en aksje er tatt
    av børsen, og prøver å hente den hver kveld så lenge den er i lista.
    Setningen står også i `docs/hjelp.md`.
  - Steg 2 (*endret av AK47, gruppens svar 12.12 kl. 19:15, som dekker
    det*): hver setning er sjekket mot siden og koden etter 8.43. «Under 32
    MNOK om dagen merkes «Utenfor målingen».» stemmer for lista
    (`Foelgbar.utenfor`: målt og under grensen, også på begge de nedre
    nivåene). `ikke_maalt_folg` manglet at merket følger omsetningen når
    kursene er hentet (`egne_utenfor` og `omsetningen`), og sier nå «… når den
    følges, til omsetningen er målt.», som linja på siden (`folg.html` 61) og
    `docs/hjelp.md`.
  - Testen feiler først, og gammel og ny tekst står i «Til gruppen før
    flettingen».

- **AK47 Hjelpetekstene etter rådets lesing (gruppens svar 12.12 kl. 19:15).**
  - Steg 1, nivåene (dekker også steg 2 i AK46): `dine_egne_aksjer`,
    `foelg_en_aksje` og `ikke_maalt_folg` sa bare «Under 32 MNOK … «Utenfor
    målingen»». De sier nå det «Følg en aksje» viser etter 8.43. «Ikke målt
    ennå» leses fra `ferdige_lister.omsetningsfilter()`, og tallene kommer fra
    `nivaagrensene()`, altså `GRENSE_MNOK`, `NIVAAGRENSE_MNOK` og
    `hel_mnok()`. Nivåene står uten «(kan følges)», som i `docs/hjelp.md`,
    fordi `foelg_en_aksje` og `omsetningsnivaa_folg` til sammen skal ha høyst
    50 ord (8.43, spørsmål 11). Med «(kan følges)» ble det 53. `dine_egne_aksjer` står på oversikten, der nivåene ikke
    vises. Den har alt tre setninger og 48 ord, så en ny tekst,
    `ikke_maalt_egne`, sier i samme vindu at en aksje som ikke er målt ennå,
    også merkes, som `egne_utenfor` gjør. `docs/hjelp.md` sier det samme.
  - Steg 2, demoord i den ekte versjonen: «I demoen heter den oppdiktede
    indeksen DEMIX.» og «Demoen henter ikke.» er egne tekster
    (`hovedindeksnavnet_demo`, `neste_henting_demo`) som bare vises i demoen.
    Testen fra AK8 som går gjennom alle adressene i `app.url_map`, sjekker nå
    også at ingen side eller hjelpetekst i den ekte versjonen, med testbase,
    har «DEMIX», «Demoen henter ikke» eller en annen setning om demoen.
    - Børslista: «Nye aksjer kommer med når lista leses på nytt.» blir «Lista
      leses ikke på nytt av seg selv, så nyere aksjer er ikke med.». Slått opp:
      `valg.les_boerslista` kalles bare fra `fetch_prices.py
      --les-boerslista`, og verken kveldshentingen, startskriptene eller
      Docker-oppsettet bruker flagget.
    - Nøkkelen: «fordi den aldri rører den» blir «fordi appen aldri viser
      eller lagrer nøkkelen på siden». Slått opp: webserveren leser ikke
      `EODHD_API_KEY` (`app.py`, AD-10), ingen mal har et felt for den, og
      statusen i steg 2 regnes av siste henting (`valg.siste_henting`).
  - Steg 3, lange innledninger: spørsmålene S1–S6 står i «Til gruppen før
    flettingen», med gammel og ny tekst. *Besvart 12.12 kl. 19:25:* S1–S5
    er bygget med ordene gruppen valgte, og S6 står.
  - Testene for steg 1 og 2 feiler først. Gammel og ny tekst står i «Til
    gruppen før flettingen».

- **AK48 Kallene som er igjen, på «Følge …?» (gruppens svar 12.12 kl.
  19:12).** Setningen i `folg.html` (66 på main) får ny slutt: «Med denne
  bruker neste henting 17, og 3 er igjen til nye forsøk og til å måle
  omsetningen for andre aksjer.» Med 1 igjen: «…, og 1 er igjen til et nytt
  forsøk og til å måle omsetningen for andre aksjer.» Med 0 igjen står bare
  «Med denne bruker neste henting 20.». Tallene kommer fra `valg.kallene()`
  som før.
  - Slått opp: målingen av omsetning (`omsetning.py`, `--maal-omsetning`,
    som jobben kjører etter hentingen hver kveld) bruker kallene som er igjen
    av dagens etter nye forsøk, aldri bonuskvoten, og måler aksjer som ikke
    er i appens liste. `kallene_lista` sier det samme.
  - Avvik fra svaret: «som før» om 0 igjen stemmer ikke. Malen hadde ingen
    egen regel for 0 og ville skrevet «og 0 er igjen til nye forsøk.». Med
    taket på 18 og 20 kall er det alltid minst 1 igjen her, fordi siden for
    bytte har sin egen tekst, så 0 kan bare komme med andre tall i `valg.py`.
  - Testen (`tests/test_valg.py`) bytter kvoten, så den dekker 3, 1 og 0
    igjen, og feiler først.

## Tekstene som endres

*Ført 2026-12-14 (gjennomgangen 14.12, AKF9):* tabellen under er
forslagene fra 11.12. Det som står i koden, er forslaget, unntatt T7–T9
(svaret 13.12 kl. 11:30, se «Åpent: T7–T9» under «Til gruppen før
flettingen»), T11 og T12 (svaret 12.12 kl. 22:32 under tabellen) og
AK33 (tekst F, svaret 13.12 kl. 12:38). T4 og T6 er tatt bort.

Alle nye tekster er **forslag** og står i «Til gruppen før flettingen» (spørsmålet
kl. 18:11). Ordene følger ordlista på 8.42: «gul», ikke «oransje», om 3 av 3;
«Trykk», ikke «Klikk»; «det vanlige», ikke «median». Linjene er `749c8778`,
med linja på 8.42 (`d0674282`) i parentes der den er en annen.

| # | Fil og linje | I dag | Ny tekst (forslag) |
|---|---|---|---|
| T1 | `boersometer.html` 40 (8.42: 43), innledningen | «… Fargen viser endringen i perioden du velger, og rammen viser signalet siste børsdag. Trykk på en rute …» (8.42) | «… Fargen viser endringen i perioden du velger, og rammen viser signalet den dagen du ser på. Trykk på en rute …» |
| T2 | `boersometer.html` 64 (8.42: 67), «Slik leser du børsometeret», «Rammen» | «Den tykke rammen rundt ruta er mørk ved ⟦2 av 3⟧ på siste børsdag og gul ved ⟦3 av 3⟧ på siste børsdag, også en annen dag. Ringen rundt styrken i ruta viser det samme for siste børsdag, som i tabellen på oversikten. ‹Tabellen under viser de samme aksjene med gul strek. / Tabellen under har gul strek ved aksjene med gul ramme.›» | «Den tykke rammen rundt ruta er mørk ved ⟦2 av 3⟧ og gul ved ⟦3 av 3⟧ den dagen du ser på. Ringen rundt styrken i ruta viser det samme, som i tabellen på oversikten. Tabellen under viser de samme aksjene med gul strek.» Ved en periode: «… den siste dagen i perioden.» |
| T3 | `boersometer.html` 84 (8.42: 89), linja over kartet en annen dag | «Gul ramme betyr ⟦3 av 3⟧ på siste børsdag, ‹dato›.» | «Rammene og streken i tabellen viser signalet den dagen.» |
| T4 | `boersometer.html` 122 (8.42: 127), i ruta | «3 av 3 siste børsdag» | tas bort (AK12) |
| T5 | `index.html` 312 (8.42: 319), linja over tabellen på oversikten | «Tabellen viser ‹ukedag dato›: sluttkursen, endringen den dagen og signalet som er lagret for dagen. En oransje strek (8.42: gul strek) og «3 av 3 siste børsdag» viser aksjene som fikk 3 av 3 siste børsdag.» | «Tabellen viser ‹ukedag dato›: sluttkursen, endringen den dagen og signalet som er lagret for dagen. Gul strek og halvfet skrift viser aksjene som skilte seg ut den dagen.» |
| T6 | `index.html` 122 (8.42: 124), i raden | «3 av 3 siste børsdag» | tas bort (AK13) |
| T7 | `hjelpetekster.py` 362 (8.42: 365), `ramme_gul` | «⟦ramme-gul⟧ ⟦3 av 3⟧ siste børsdag: gul ramme» | «⟦ramme-gul⟧ ⟦3 av 3⟧ dagen du ser på: gul ramme» |
| T8 | `hjelpetekster.py` 368 (8.42: 371), `ramme_moerk` | «⟦ramme-moerk⟧ ⟦2 av 3⟧ siste børsdag: mørk ramme» | «⟦ramme-moerk⟧ ⟦2 av 3⟧ dagen du ser på: mørk ramme» |
| T9 | `hjelpetekster.py` 808–810 (8.42: 821–823), `perioden_boersometeret` | «… Ved en periode er rutene like store. Rammen er signalet siste børsdag.» | «… Ved en periode er rutene like store. Rammen er signalet dagen du ser på, og ved en periode den siste dagen.» |
| T10 | `hjelpetekster.py` 438 (8.42: 443), `soeylene` | «Et gult bransjesymbol er ⟦3 av 3⟧ siste børsdag.» | med forslaget i spørsmål 11: «Et gult bransjesymbol er ⟦3 av 3⟧ den dagen.» |
| T11 | `docs/hjelp.md` 174, Børsometer | «En stor rute med gul ramme en annen dag har merket «3 av 3 siste børsdag» …», «… «3 av 3» og «2 av 3» i ring for siste børsdag …», «En annen dag står styrken i en rute med gul ramme bare der merket «3 av 3 siste børsdag» også får plass.», «… rammen er fortsatt signalet siste børsdag.», «Gult står da fortsatt ved 3 av 3 på siste børsdag, også en dag uten vurdering, og mørk ramme står bare for siste børsdag.», «… styrken i ring på siste børsdag.», «En annen dag har raden bare den gule streken ved 3 av 3 siste børsdag.», «… ringen rundt styrken viser det samme for siste børsdag.» | Setningene om merket tas bort. Resten: «Med «Vis dagen» ser du en tidligere dag, og rammen, ringen og streken viser signalet den dagen, som for siste børsdag. Ved en periode viser de den siste dagen.» og «… ringen rundt styrken viser det samme.» |
| T12 | `docs/hjelp.md` 178, oversikten | «Aksjene som fikk 3 av 3 siste børsdag, har gul strek og teksten «3 av 3 siste børsdag», og 2 av 3 merkes bare for siste børsdag.» | «Med en dag valgt har aksjene som skilte seg ut den dagen, gul strek og halvfet skrift, og styrken står i pillen, som for siste børsdag.» |
| T13 | `docs/hjelp.md` 178, Min liste | «… en linje under med datoen, sluttkursen den dagen, endringen derfra til siste børsdag og signalet …» | «… en linje under med sluttkursen den dagen, endringen derfra til siste børsdag, skrevet «‹dag› → ‹siste›: ‹endring›», og signalet … Velger du forrige børsdag, er det den samme endringen som siste børsdag, og linja over tabellen sier det.» |
| T14 | `index.html` 203 (8.42: 207), linja over tabellen i Min liste med en dag | «Øverst i hver rad står siste børsdag, … Linja under er ‹ukedag dato›: sluttkursen den dagen, endringen derfra til siste børsdag og signalet som er lagret for dagen.» | det samme, og når dagen er forrige børsdag: «Det er den samme endringen som siste børsdag.» (gruppens) til slutt |
| T15 | `index.html` 136 (8.42: 138), dagraden | «‹endring›» med «til siste børsdag» skjult | «‹dag› → ‹siste›: ‹endring›», med «→» skjult for skjermleseren og «til» lest i stedet (forslag) |
| T16 | `aksje.html` 586–587, `_notatpanel.html` 47–48 og 66–67 | (ingen linje) | «“Lagre og følg med” lagrer notatet og legger aksjen i Min liste ★.» (gruppens) |
| T17 | `_notat.html` 29–34, ved hver linje | (ingen knapp) | «Slett linja» (gruppens), og etter sletting «Linja fra ‹ukedag dato› er slettet.» og «Angre» |
| T18 | `omvisning.py` 1008, steget om notatene | «Ett kort per aksje. Slett fjerner hele kortet.» | «Ett kort per aksje. «Slett linja» tar bort én linje, og «Slett» hele kortet.» |
| T19 | `docs/hjelp.md` 234–236, notatene | «Det første notatet og linjene kan ikke endres, og en linje kan ikke slettes for seg.» | «Det første notatet og linjene kan ikke endres. «Slett linja» tar bort én linje, og «Angre» setter den tilbake.» |
| T20 | `docs/hjelp.md` 206, «Børsdagen kort fortalt» | «Ellers står «Dagen er uten KI-tekst.»» | «Ellers står «Dagen er uten KI-tekst.», med grunnen når den er kjent, for eksempel «Dagen er uten KI-tekst: teksten sa mer enn grunnlaget, og ble ikke vist.».» |
| T21 | `docs/hjelp.md` 232, «Lagre og følg med» | som i dag | en setning om linja under knappene |

*Svar 12.12 kl. 22:32 (gruppen, rådet anbefalte det), T11 og T12:* setningene
med «som for siste børsdag» byttes ut med kortere, og vakta i AK17 får ingen
unntak for dem.
- T11: «Med «Vis dagen» ser du en tidligere dag, og rammen, ringen og streken
  viser signalet den dagen. Ved en periode viser de den siste dagen.»
- T12: «Med en dag valgt har aksjene som skilte seg ut den dagen, gul strek og
  halvfet skrift, og styrken står i pillen.»

Kommentarene som sier det samme, rettes med koden: `boersometer.py` 16–19,
279, 307, 341 og 831; `boersometer.html` 8–11, 112–118, 148–151 og 163–167;
`index.html` 51–53 og 127–130; `markedsoversikt.py` 174–181 og 290–293;
`hovedindeks.py` 30 (med spørsmål 11); `app.py` 1131–1136.

Omvisningen har ingen setning som sier at rammen, ringen eller streken gjelder
siste børsdag (søkt i `omvisning.py` på `749c8778` og 8.42). Steg 24 og 25 viser
rammene og «gul strek: aksjen skilte seg ut» uten dag, og omvisningen går på
siste børsdag. Den endres bare i T18, og vakta i AK17 leser den.

## Testene

Nye filer `tests/test_funnene_8_44.py` og `tests/test_funnene_8_44_nettleser.py`,
hver test med en docstring som begynner «Ville feilet hvis …». Demoen og en
testbase under `tmp_path` (regel 22), ingen nettkall (AD-8), og
nettlesertestene hopper over uten nettleser, men ikke i CI, som i 8.42.
Testene skrives og kjøres før byggingen, og antallet som feilet, føres i
spesifikasjonen. Aldri to pytest samtidig.

| AK | Ville fanget |
|---|---|
| 1 | T, B og I over setningen, eller til høyre for den |
| 2 | «positivt 17» synlig etter pillen, «1 dager», eller et tall uten prikket strek |
| 3 | en endret form, prompt eller kontroll, eller et nytt `AVTRYKK` |
| 4 | en knapp som sletter kortet, en annen linje eller en linje i et annet kort, eller en rute som endrer en linje |
| 5 | en linje som kommer tilbake med en annen dato, tekst eller plass, eller en Angre som ikke virker uten skript |
| 6 | en ny fil i `src/migrasjoner/`, eller en ny rute som mangler i `_RUTER_MED_BASE` eller `_SKRIVERE` |
| 7 | linja der knappen ikke står, eller uten linja der den står |
| 8 | «Versjon 1 er ferdig.» på en side, eller `UNDER_ARBEID` i koden |
| 9, 10 | «Dagen er uten KI-tekst.» uten grunn for en rad som besto ikke, eller en setning som lover en ny tekst |
| 11 | «laget» for en dag kontrollen stoppet, en grunn fra en tidligere kjøring samme kveld, eller en kurs i linja |
| 12, 13 | gult eller mørkt fra siste børsdag en annen dag, eller merket «3 av 3 siste børsdag» |
| 14 | en endring på siste børsdag eller ved en periode |
| 15 | dagraden uten «→», eller setningen ved en annen dag enn forrige børsdag |
| 16, 17 | en tekst som sier at rammen, ringen eller streken gjelder siste børsdag |
| 18 | FR-106 eller designregler §3 med regelen fra VG1 |
| 19 | siden som hopper til «Aksjene», så periodeknappene havner over vinduet |
| 20 | luften i hjelpen som før |
| 24 | en forklaring som starter lenger til høyre enn de andre i steget, eller «Alle» og «Min liste» større i boksen enn på siden |
| 25 | ringen rundt «Selskap» over «★ = Min liste», ringen rundt periodeknappene over kanten på «Hovedindeksen», eller en annen ring som krysser et element |

### Eldre tester som må endres

Talt med søk på `749c8778`, ikke lest én for én:

- **Bunnteksten:** `test_app.py` 1692–1718, `test_demo.py` 551 og 632,
  `test_docker.py` 2682–2685, `test_utseende.py` 458 (med spørsmål 7).
- **Merket og regelen fra VG1:** treff på «av 3 siste børsdag» i
  `test_boersometer.py` (også «Gul ramme betyr»), `test_boersometeret_8_20b.py`,
  `test_funnene_8_2b.py`, `test_halvfet_og_strek_8_32.py`,
  `test_periodevalget_min_liste_boersometer.py`,
  `test_periodevalget_oversikten.py` og `test_utseende.py`.
- **Ankeret:** testene som krever `#aksjetoppen` på «Alle» og «Min liste»
  (se «Det som er slått opp» 8); de som gjelder sorteringen og stjernen, står.
- **Notatene:** `test_omvisningen_8_37c.py` («Slett fjerner hele kortet»), og
  testene for FR-208 som leser «kan ikke slettes for seg» (ingen treff i
  `tests/` på den teksten; PRD-testene leser kravet).
- **KI-oppsettet:** `test_ki_oppsettet_8_38.py` (leddene i «De siste 20
  børsdagene»).
- **Teksten om dagen:** `test_ki_dagen.py` og `test_valgt_dag_10_13.py`, som
  bruker `DAGEN_UTEN`.
- **Radene i omvisningen:** nettlesertestene for omvisningen
  (`test_omvisningen_8_37c_nettleser*.py`, `test_omvisningen_8_38_nettleser.py`),
  hvis de måler plassen i boksen eller ringene; ikke lest.

## Avtrykkene og bildene

`stil.css` tas med i alle avtrykkene (`SKRIFTFILER`, `test_docker.py` 1046), og
`_avtrykk_bak_bildet` tar med `UNDER_ARBEID_TEKST` (2682–2685), så 8.44 endrer
alle, regnet ut på nytt i samme commit som filene:

- `AVTRYKK_BAK_BILDET` (1515)
- `AVTRYKK_BAK_AKSJESIDEN` (2117)
- alle 18 i `AVTRYKK_BAK_DE_NYE_BILDENE` (2617–2638)

Uendret: `AVTRYKK_AV_BILDENE` (2803, bare hvis `docs/appen/bilder.md` endres)
og `AVTRYKK` i `test_ki_dagen.py` og `test_ki_modell.py` (AK3).

**Bildene som tas på nytt**, fra demoen, med `SLIK_TAS_DE_NYE_BILDENE` og
`SLIK_TAS_BILDET`:

| Bilde | Hvorfor |
|---|---|
| `docs/appen/aksjesiden-brfe-demo.png` | KI-teksten for BRFE: merkene på linja og «Positiv · N dager» |
| `docs/appen/notatene-brfe-demo.png`, `docs/appen/mobil/notatene-brfe-390-demo.png`, `docs/appen/notatene-min-liste-demo.png` | «Slett linja» ved linja fra 01.10 i kortet for BRFE |
| `docs/appen/boersometeret-demo.png`, `docs/appen/mobil/boersometeret-390-demo.png` | «Rammen» og innledningen (T1, T2), og bunnteksten |
| bildene av hele siden: `mobil/oversikten-390-demo.png`, `investorsiden-brfe-demo.png`, `mobil/investorsiden-brfe-390-demo.png`, `folg-en-aksje-demo.png`, `mobil/folg-en-aksje-390-demo.png`, `innstillinger-demo.png`, `slett-notatet-demo.png`, `min-liste-demo.png` | bunnteksten, hvis bildet når bunnen av siden (ikke målt; byggingen ser etter, og høyden i `DE_NYE_BILDENE` følger) |

Bildene med en valgt dag finnes ikke i `docs/appen/`, så «Én dag i bildet»
vises i `docs/skjermene.md` med egne bilder før og etter: Børsometer og
oversikten med «Vis dagen», Min liste med forrige børsdag, hjelpen til
Børsometer, og knappene «Alle» og «Min liste».

## Dokumentene

- **`prd.md`** (levende, regel 19):
  - FR-106 (596–619): rammen viser signalet den dagen siden viser; ved en
    periode den siste dagen. Konsekvens: «Med «Vis dagen» har en aksje med 3 av
    3 den dagen gul ramme, også når den ikke hadde det siste børsdag.»
  - FR-101 (Periodevalget, 416–423) og FR-105 (575–595): rammen, ringen,
    streken og symbolet (spørsmål 11) følger dagen.
  - FR-111 (709–740): dagraden er en sammenligning, med formen og setningen fra
    svaret kl. 18:20.
  - FR-208 (959–962 og konsekvensene 989–997): «Slett linja» og Angre, og
    linja under «Lagre og følg med».
  - FR-607 (1649–1679): én setning per grunn når dagen er uten tekst.

  **`prd-endringslogg.md`:** én datert linje per krav under «Endringer etter
  12.11», og linja fra steg 2 i svaret kl. 18:12 (videre arbeid: teksten om
  dagen 20.11, 24.11 og 10.12, prompten tilbyr formen også uten
  `bransje_mest_opp`, og kontrollen virket som FR-603 sier), hvis vinduet ikke
  har ført den før.
- **`docs/hjelp.md`** (levende): T11–T13 og T19–T21.
- **Omvisningen:** T18.
- **`docs/ordlista.md`** (fra 8.42, levende): «Slett linja» og «Angre», og
  «siste børsdag» får «om rammen, ringen eller streken» under «Ikke bruk».
- **`docs/ux-logg.md`:** U158–U160 får utfallet, og linja om teksten om dagen
  som videre arbeid (steg 2, kl. 18:12), hvis vinduet ikke har ført den.
- **`designregler.md`** §3 (65–66, 84 og 90–92): datert linje om at VG1 er
  erstattet: rammen, ringen og streken følger dagen siden viser.
- **`EXPERIENCE.md`** 68: datert linje om at bunnlinja er tatt bort.
- **`docs/innlevering.md`** §5 (272–278): datert linje om at linja er tatt bort.
- **`docs/skjermene.md`:** ny del «### 8.44 Funnene i den ekte versjonen».
- **`notater.py`** 9–12 og docstringene i porten: en linje kan slettes for seg.
- **`epics.md`** og **`sprint-status.yaml`:** 8.44 har verken blokk eller linje
  (søkt på «8.44» og «8-44»). De føres når storyen bygges.
- **`docs/kvalitetssikring.md`:** radene når storyen er done.

## Kollisjoner

### Med 8.42

8.42 er PR #215 på `story-8-42-dag-for-dag-og-ordlista`, med tilleggene 11.12
kl. 17:29–17:50 bygget lokalt til `d0674282`. Linja «Laget av KI» (punkt 1 i
beskjeden kl. 17:50) er ikke bygget ved `d0674282`: `aksje.html` 489 og 493 sier
fortsatt «Regelforklaringen over …». Ingenting på grenen er rørt. 8.44 bygges
oppå main etter at 8.42 og 8.43 er flettet.

1. **`boersometer.html`:** 8.42 bytter «Klikk» med «Trykk» i innledningen og
   «Ruta» (43, 71), setter inn `kildelinje()` og `grensen_bakover()` (36, 85).
   8.44 endrer den samme innledningen (T1), «Rammen» (T2, 67), linja 89 (T3),
   ruta 127 og tabellen. Samme linjer: løses for hånd, med ordene fra 8.42.
2. **`index.html`:** 8.42 bytter «oransje strek» med «gul strek» i 319 og
   setter `grensen_bakover()` inn over linjene 207 og 319. 8.44 skriver om 319
   (T5), legger setningen til 207 (T14), endrer dagraden 138 og radene 56–60 og
   124, og ankrene, som 8.42 har på 224–225 og 344–345 (main: 220–221 og
   337–338). Samme linjer i 319: løses for hånd.
3. **`hjelpetekster.py`:** 8.42 endrer `perioden_boersometeret` (821–823) og
   andre tekster rundt `ramme_*`. 8.44 endrer `ramme_gul`, `ramme_moerk`,
   `soeylene` og `perioden_boersometeret` (T7–T10). Samme oppføring i T9.
4. **`stil.css`:** 8.42 (tillegg A) gir merkene i `.hjelpevindu p` høyden
   `--merke-hoeyde` og legger `.slik-leser li .merkefelt .proeve` til regelen på
   237. 8.44 endrer `p.merkerad > .merkefelt:first-child` (236) og legger en
   regel for `.ki-oppsett .sjekker`. Luften i AK20 måles etter 8.42.
5. **`aksje.html`:** 8.42 bygger om «Mer om grafen» og, med punkt 1, linja
   «Laget av KI» ved KI-teksten (489–493). 8.44 endrer ikke de linjene, men
   KI-oppsettet rett under (`_ki_oppsett.html`) og skjemaet for notatet
   (584–588 på main). Nettlesertesten i AK1 kjøres etter punkt 1.
6. **`app.py`:** 8.42 legger til `_signalet_fra`, `_grensen_fra` og
   `grensen_fra=` i rutene for Børsometer, oversikten og aksjesiden, og «U144»
   ved «Er du sikker?». 8.44 endrer `boersometer()` (1131–1147), `_boersdagen()`,
   notatrutene, `UNDER_ARBEID` og lista over skrivere. Andre funksjoner, men samme
   ruter i Børsometer og oversikten.
7. **`lagring_sqlite.py`:** 8.42 legger til `foerste_signaldag` (+17). 8.44
   legger til sletting og innsetting av én linje i `SqliteNotatlager`. Andre
   linjer.
8. **`docs/hjelp.md`** 174, 178, 206 og 232–236 er lange linjer. 8.42 endrer
   174 og 178 («gul ring», «En dag du velger i datofeltet, vises med en gang»).
   8.44 endrer de samme linjene (T11–T13): løses for hånd.
9. **`docs/ordlista.md`** finnes bare på 8.42, og `tests/test_ordlista_8_42.py`
   leser «Ikke bruk». De nye tekstene i 8.44 sjekkes mot den: ingen «Klikk»,
   «median», «oransje» om 3 av 3 eller «sjekk 2/3».
10. **`tests/test_docker.py`**, `test_app.py`, `test_demo.py` og
    `test_boersometer.py`: 8.42 endrer dem. Avtrykkene regnes ut på nytt etter
    at 8.42 og 8.43 er flettet.
11. **Felles filer:** `prd.md`, `prd-endringslogg.md`, `docs/ux-logg.md`,
    `docs/skjermene.md`, `designregler.md`, `EXPERIENCE.md`, `epics.md` og
    `sprint-status.yaml`. 8.42 endrer FR-201 og FR-202, ikke FR-106 eller FR-208.
12. **Merkene i omvisningen og tillegg A (AK24):** tillegg A i 8.42 (svaret
    kl. 17:29) gir merkene i boksene «Slik leser du …», i forklaringen over
    kalenderen og i hjelpen bak «?» én lav høyde, `--merke-hoeyde: 18px`, med
    regelen `:is(.slik-leser li, ul.dagforklaring li, .hjelpevindu p) :is(.brikke, .retningspille, .pille)`,
    og ikonene til venstre i boksene 44 × 44 px (`--ikon`). Regelen gjelder ikke
    `.omvisning`, der `.retningspille` fortsatt er 24 px. «Samme størrelse som i
    appen» kan da bety tabellen eller boksene etter 8.42, og det er spørsmål 18.
    8.42 endrer også `.omvisning .brikke.graa` (delt med «Mer om grafen») og
    gir steg 18 en smalere boks (`.omvisning-smal`, 420 px fra 640 px), og den
    smalere boksen gir mindre plass til merkekolonnen. Teksten i radene i steg
    4, 7, 15 og 18 er endret i 8.42 («alle som slo ut, ga +1» og flere). AK24
    måles etter at 8.42 er flettet.
13. **Ringene i omvisningen (AK25):** 8.42 endrer ikke `tegnRing()`,
    `maalene()` eller `.omvisning-ring`, men endrer det som står ved de ringede:
    - linja om grensen bakover (`grensen_bakover()`) står rett under
      `div.periodehode` på oversikten, i Min liste og på Børsometer med en valgt
      dag før første dag med signal (`index.html` 205 og 317, `boersometer.html`
      85 på 8.42), så ringen i steg 10 kan krysse den linja i stedet for kortet;
    - kildelinja er en ny makro under overskriften på alle sidene (tillegg B);
    - «Mer om grafen» er bygget om i rader under grafen (tillegg D), som steg 15
      og 16 ringer rundt;
    - forklaringen over kalenderen (`ul.dagforklaring`) og «Til ‹måned›» står
      ved «Signalet dag for dag» (AK1, tillegg F), som steg 17 ringer;
    - steg 18 har en smalere boks (`.omvisning-smal`), og boksen er unntatt i
      testen, men rullingen etter boksen (`hjelp.js` 376–406) kan flytte siden.

    AK25 måles derfor etter at 8.42 er flettet. Mot AK24 er det ingen kollisjon:
    AK24 gjelder radene i boksen, AK25 ringene på siden. Begge rører `stil.css`
    nær `.omvisning-*` (1696–1806). Forslaget i spørsmål 19 gjelder alle
    ringene, også rundt kolonnene i steg 7 og 8.

### Med 8.43

8.43 har bare spesifikasjonen på `story-8-43-tre-nivaaer` (`a6193d3f`), og
bygges før 8.44. Ifølge den endrer 8.43 `folg.html`, `hjelp.js` (filteret),
`valg.py`, `ferdige_lister.py`, `demo.py`, `hjelpetekster.py`
(`foelg_en_aksje`), `docs/hjelp.md` 246, FR-415 og `docs/ordlista.md`.

1. **`hjelpetekster.py`:** andre oppføringer enn 8.44. Ingen konflikt.
2. **`docs/hjelp.md`:** 8.43 endrer 246, 8.44 174–236. Ingen konflikt.
3. **`tests/test_docker.py`:** de samme tre avtrykkene og bildene av «Følg en
   aksje» (8.43 tar dem på nytt for filteret, 8.44 for bunnteksten). Tas én gang,
   etter at begge er bygget, hvis 8.44 kommer før bildene i 8.43 er tatt.
4. **`demo.py`:** 8.43 gir VKVF en oppdiktet måling (spørsmål 7 i 8.43). 8.44
   endrer ikke `demo.py`. Ingen konflikt.
5. **Felles filer:** `prd.md` (FR-415 mot FR-106/FR-111/FR-208/FR-607),
   `prd-endringslogg.md`, `docs/ux-logg.md`, `designregler.md` (§4 mot §3),
   `docs/ordlista.md`, `docs/skjermene.md`, `epics.md`, `sprint-status.yaml`:
   hver sin linje, lagt til nederst.

## Lagt oppå main etter 8.42 og 8.43

Skrevet 12.12 kl. 16:40 (`date`). Main med 8.39, 8.42 og 8.43 (`e04ff903`)
er flettet inn i grenen i `dd86504e`. Linjenumrene under gjelder `dd86504e`,
lest i denne økta. Det som har endret seg siden spesifikasjonen ble skrevet
mot `749c8778`:

1. **Linjene har flyttet seg.** Bunnteksten: `UNDER_ARBEID` og
   `UNDER_ARBEID_TEKST` i `app.py` 599–600, `under_arbeid` i 677,
   `_ramme.html` 132–136 og `footer.bunnlinje` i `stil.css` 176–177.
   «Børsdagen kort fortalt»: `_boersdagen()` i `app.py` 2762–2867,
   `DAGEN_UTEN` i `ki_visning.py` 221, `GRUNNER` i 78–100 og
   `bygg_dagsvisning()` i 260–277. Notatene: skjemaet på aksjesiden i
   `aksje.html` 640–656 (knappene 651–654), panelet i `_notatpanel.html`
   44–49 og 63–68, rutene i `app.py` 2448–2554, `_kvitteringen()` i 2114 og
   lista over ruter i 459–500. Knappene «Alle» og «Min liste» står i
   `index.html` 224–225 og 344–345, og `PERIODEANKER` i `app.py` 2887.
   Linja over kalenderen står i `aksje.html` 539, forklaringen over den i
   544–553, og regelen for streken i 587. Hjelpen «historikken» står i
   `hjelpetekster.py` 472–488, `ramme_gul`, `ramme_moerk` og `ramme_uten` i
   363–378, `soeylene` i 434 og `perioden_boersometeret` i 824. Teksten
   «Ett kort per aksje. Slett fjerner hele kortet.» står i `omvisning.py`
   1018, og `SISTE_STEG` er fortsatt 30 (61).
2. **Ordlista.** 8.42 har byttet «En oransje strek» med «En gul strek» i
   linja over tabellen på oversikten (`index.html` 319), så «I dag» i T5 er
   nå «En gul strek og «3 av 3 siste børsdag» …». De nye tekstene følger
   `docs/ordlista.md`, og vaktene `tests/test_ordlista_8_42.py` og
   `tests/test_tre_nivaaer_8_43.py` skal være grønne.
3. **Forklaringen over kalenderen** er rader fra 8.42 (L6 og L7), med raden
   om «i ettertid» i `aksje.html` 549. AK33 endrer bare teksten i den raden.
4. **«følg med» står på rådlista** (`tests/test_raadordene_9_12.py`), og
   unntaket gjelder bare navnet på en knapp. Linja i AK7 nevner knappen i
   anførselstegn, så unntaket får også navnet i «“…”» (se «Eldre tester som
   ble endret» under «Det som ble gjort»).
5. **Demoen.** VKVF har 4,0 MNOK i `DEMOBOERSEN` fra 8.43. Den er en av de
   30 demoaksjene i AK28.
6. **Avtrykkene** står i `tests/test_docker.py` 1546
   (`AVTRYKK_BAK_BILDET`), 2189 (`AVTRYKK_BAK_AKSJESIDEN`) og 2730–2750
   (`AVTRYKK_BAK_DE_NYE_BILDENE`).
7. **Delingen.** Storyen bygges med én PR, ikke to (spørsmål 2, se avvikene).
   Radene og ringene i omvisningen (AK24, AK25, AK38–AK41 og AK43) bygges på
   grenen `story-8-44-omvisning`, og investorsidene og demotekstene (AK26–AK29)
   på `story-8-44-demo`, begge fra `dd86504e`. Begge flettes inn i denne
   grenen før PR-en. Spørsmål 17, 19, 24 og 25 er lave og bygges som
   foreslått (den stående regelen 08.12 kl. 21:43).

## Spørsmål til gruppen

Hvert spørsmål har en grad, et forslag og et alternativ. Middels står åpne til
gruppen har svart (regel 25). De lave bygges med forslaget etter den stående
regelen 08.12 kl. 21:43. Ingen er høye.

1. **Tekstene (lav; AK16, T1–T21).** *Forslag:* tekstene i «Tekstene som
   endres» som de står, vist i «Til gruppen før flettingen», der gruppen kan
   bytte dem før flettingen. *Alternativ:* gruppen leser tabellen før byggingen.
   *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
2. **Delingen (lav).** *Forslag:* to PR-er: (1) «Signalet forklart»,
   notatkortet, «Lagre og følg med», bunnteksten, grunnene og morgensjekken;
   (2) «Én dag i bildet», dagraden, knappene «Alle» og «Min liste» og hjelpen
   til Børsometer, fordi (2) har flest tekster og bilder. *Alternativ:* én PR.
   *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
3. **«Slett linja» spør ikke først (lav; AK4).** *Forslag:* linja slettes med
   en gang, og Angre er veien tilbake, som 8.33. *Alternativ:* spørsmålet
   «Slett linja?» først, som for kortet, og ingen Angre.
   *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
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
5. **«Signalet ble slik denne dagen.» (middels; AK3, U159).** Setningen er
   appens (`dagene.py` 75), ikke en KI-form, så den kan endres uten å røre
   formene. *Forslag:* setningen om dagene står ikke når rekka er én dag, verken
   «Signalet ble slik i dag.» eller «… denne dagen.», fordi «Signalet dag for
   dag» viser det. *Alternativ:* setningen står og føres bare opp i U159.
   *Svar 11.12 kl. 18:40 (gruppen, rådet anbefalte det):* forslaget: setningen står ikke når rekka er én dag.
6. **Leddene i «De siste 20 børsdagene» (lav; AK2).** *Forslag:* «Positiv ·
   17 dager», «1 dag» i entall, og pillen «Ingen» for «uten retning» med «· N
   dager». *Alternativ:* «· 17» uten «dager».
   *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
7. **`<footer>` (lav; AK8).** *Forslag:* hele `<footer class="bunnlinje">` og
   stilen tas bort, og `test_utseende.py` 458 sjekker bare `</header>` <
   `<main>`; luften nederst på siden måles i bildene. *Alternativ:* `<footer>`
   står tom.
   *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
8. **Hvor morgensjekken leser KI-teksten (middels; AK11).** Skriptet kjører på
   GitHub, der `data/` ikke finnes, og den planlagte oppgaven «Morgensjekk OSE
   Signal» er sagt å ikke endres (2.10, 2.19, 9.22, 9.23). *Forslag:* en ren
   funksjon i `morgensjekk.py` som leser kveldsloggen når stien gis som
   argument; på GitHub står «KI-tekst for dagen: ikke lest (kveldsloggen er bare
   på maskinen)». Den planlagte oppgaven må da gi stien, og det er en endring i
   oppgaven, utenfor repoet. *Alternativ:* ingen kode; instruksjonen til den
   planlagte oppgaven får én setning om å lese linja «Teksten om dagen:» i
   kveldsloggen.
   *Svar 11.12 kl. 18:40 (gruppen, rådet anbefalte det), erstattet kl. 20:20:* alternativet, ingen kode. Den planlagte morgenoppgaven får én setning om å lese linja «Teksten om dagen:» i kveldsloggen og ta den med i rapporten. Setningen vises gruppen før oppgaven endres, og oppgaven endres ikke før gruppen har sagt ja.
   *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det; erstatter svarene kl. 18:40 og 18:52):* ingen setning og ingen kode, fordi morgenoppgaven kjører i skyen og ikke ser kveldsloggen. Grunnen vises på «Børsdagen kort fortalt». En morgensjekk som kjører på PC-en, er videre arbeid.
9. **Ordene i morgensjekken (lav; AK11).** *Forslag:* «Teksten om dagen:
   besto kontrollen» → «laget»; «ble stoppet av kontrollen» → «teksten sa mer
   enn grunnlaget»; «modellen feilet» → «modellen ga ingen tekst»; «Ingen
   KI-tekst … ennå» eller «Ingen KI-tekst i kveld» → «modellen var ikke klar»;
   «venter til alle aksjene …», «ble ikke laget» eller ingen linje → «ikke
   forsøkt». Linjer med «sto fra før» hoppes over, og den siste kjøringen som
   sier noe annet, gjelder. De to grunnene siden avgjør (`STEMMER_IKKE` og
   vakta), kan ikke leses av loggen. *Alternativ:* loggens egne ord.
   *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
10. **Setningen ved et grunnlag som ikke stemmer (middels; AK9).** For dagen
    sammenligner `bygg_dagsvisning()` hele grunnlaget, ikke bare vurderingene
    (`ki_visning.py` 272–273): lista den dagen, kursene og hovedindeksen er med
    (`app.py` 2758–2772). Setningen «vurderingen er skrevet på nytt etter at
    teksten ble laget» kan da være feil, for eksempel når indeksen er hentet
    senere. *Forslag:* setningen gruppen har godtatt, brukt som den står.
    *Alternativ:* «Dagen er uten KI-tekst: grunnlaget er endret etter at teksten
    ble laget.»
    *Svar 11.12 kl. 18:40 (gruppen, rådet anbefalte det):* alternativet: «Dagen er uten KI-tekst: grunnlaget er endret etter at teksten ble laget.» Den erstatter «vurderingen er skrevet på nytt …».
11. **Gult bransjesymbol over søylene (lav; AK13, T10).** *Forslag:* symbolet
    følger dagen, som rammen og streken, fordi «alt gjelder dagen du ser på».
    *Alternativ:* symbolet står for siste børsdag, og FR-105 sier det.
    *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
12. **Sorteringen (lav; AK19).** *Forslag:* sorteringen og stjernen beholder
    landingen ved «Aksjene» (`#aksjetoppen`) fra 8.36, fordi den som sorterer,
    ser på tabellen.
    *Svar 11.12 kl. 18:20 (gruppen, rådet anbefalte det):* «Sorteringen: lavt spørsmål som foreslått.»
13. **Hvordan siden blir stående (lav; AK19).** *Forslag:* «Alle» og «Min
    liste» lander på `#perioden`, som pilene i datoene, uten skript. *Alternativ:*
    et skript husker hvor siden sto og ruller dit, med `#perioden` uten skript.
    *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
14. **Setningen om forrige børsdag (lav; AK15).** *Forslag:* setningen står når
    den valgte dagen er børsdagen før siste børsdag i kalenderen
    (`boersdag.py`), også om en aksje mangler kurs en av dagene. *Alternativ:*
    bare når alle radene har kurs begge dagene.
    *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
15. **Luften i hjelpen (lav; AK20).** *Forslag:* høyst 12 px fra ruta til
    teksten i radene med rammene, med en egen bredde for ruta i stedet for 5,5
    rem. *Alternativ:* samme bredde for alle merkene i vinduet, mindre enn 5,5
    rem.
    *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
16. **Datoene og minus i dagraden (lav; AK15).** *Forslag:* «08.10 → 09.10»
    uten ukedag, fordi ukedagen og datoen alt står først i raden, og endringen
    med `tall(…, 'endring')`, altså bindestrek som minus etter regel 21, ikke
    typografisk minus. *Alternativ:* med ukedag, som
    kildelinja på 8.42.
    *Svar 11.12 kl. 18:40 (gruppen):* lav, som foreslått (stående regel 08.12 kl. 21:43).
17. **Bredden på merkekolonnen (lav; AK24).** *Forslag:* bredden følger det
    bredeste merket i hvert steg (`subgrid` eller én bredde regnet per steg), så
    forklaringene starter på samme x i steget, men ikke nødvendigvis i alle
    stegene. *Alternativ:* én fast bredde for alle stegene.
18. **«Samme størrelse som i appen» (middels; AK24).** Etter tillegg A i 8.42
    har merkene i boksene «Slik leser du …» og i hjelpen en lavere høyde (18 px)
    enn i tabellen, der for eksempel retningspillen er 24 px i KI-oppsettet og i
    omvisningen. *Forslag:* merkene i omvisningen får høyden fra boksene etter
    8.42 (`--merke-hoeyde`), fordi boksen i omvisningen er en forklaring som
    boksene. «Alle» og «Min liste» er kopier og får knappens størrelse fra
    siden. *Alternativ:* merkene får størrelsen fra tabellen, som i dag.
    *Svar 11.12 kl. 20:20 (gruppen, rådet anbefalte det):* merkene er 18 px, som i 8.42 (forslaget).
19. **Ringene i omvisningen (lav; AK25).** *Forslag:* luften rundt en ring
    (`O.LUFT`, 8 px) blir det som er ledig opp til nærmeste element, høyst 8 px
    og minst 2 px, regnet i `tegnRing()`; går det ikke, ringes en større
    helhet: i steg 8 hele kolonneoverskriften, så «★ = Min liste» står inne i
    ringen, og i steg 10 periodehodet med linja under, uten å gå inn i kortet
    «Hovedindeksen». *Alternativ:* luften settes ned til 2 px for alle ringene.
20. **Investorsider for alle demoaksjene (middels; AK28, AK29).** Beskjeden
    kl. 20:10 sier at alle demoaksjene skal ha investorside og tegning. Det
    går mot avgjørelsen i 8.35 om at bare de 15 har en side (punkt 12). Med
    alle må 15 nye sider og tegninger lages: de tre egne og de 12 i
    `DEMOBOERSEN`. Brattfjell Energi har alt en.
    *Forslag:* de 15 som i dag, pluss Vikvåg Forbruk, fordi 8.43 viser den i
    demoen. Testen sjekker de 15 i `DEMOUNIVERS` og Vikvåg Forbruk, og at
    boblen ikke står for en aksje uten side.
    *Alternativ:* alle 30, og avgjørelsen i 8.35 får en Rettet-linje. Det er
    det største arbeidet i 8.44.
    *Svar 11.12 kl. 20:41 (gruppen, rådet anbefalte det):* alle 30. De 15 og
    Vikvåg Forbruk får side med tegning, og de 14 andre en enkel side uten
    tegning (AK28 og AK29). Avgjørelsen i 8.35 om at bare de 15 har en side,
    gjelder ikke lenger.

21. **«Børsdagen kort fortalt» (middels; AK30).** På main får demoteksten
    allerede oppsettet med én setning per linje, i tre grupper (punkt 13).
    *Spørsmål:* hva så dere kl. 20:10? Det kan ha vært et avsnitt (da finnes
    en setning som ikke passer en form, og det er en feil), eller oppsettet
    med andre overskrifter.
    *Forslag:* overskriftene blir «Indeksen», «Hvem skilte seg ut» og
    «Bransjene», som i beskjeden, i begge versjonene. En test viser at
    demoteksten får oppsettet, og en annen at dagens tekst i den ekte versjonen
    får det når hver setning er en form.
    *Svar 11.12 kl. 20:35 (gruppen, rådet anbefalte det):* overskriftene fra
    8.38 («Børsen», «Skilte seg ut») står, og AK30 faller bort. Snarveien «OSE
    Signal (demo)» pekte på en ZIP-kopi fra 03.12, før 8.37c og 8.38. Kopien
    har ikke `ki_oppsett.py` (lest i mappa 11.12). AK31 kommer i stedet.

22. **«Signalnett» (lav; AK34).** Gruppen leste «September samlet:
    Signalnett skilte seg ut …» som en skrivefeil, men det er navnet på
    demoselskapet SGNT. *Forslag:* ingen endring. Navnet står i
    investorsiden, tegningen og testene, og en lignende forveksling kan skje
    med andre navn. *Alternativ:* SGNT får et navn som ikke ligner et ord i
    appen. Da endres `demo.py`, tegningen, investorsiden og avtrykkene.
    *Svar 11.12 kl. 20:46 (gruppen, rådet anbefalte det):* som foreslått, ingen endring («Signalnett» er demoselskapet SGNT).

23. **«Signalet er det samme» (middels; AK33).** Eksempelteksten i beskjeden
    sier «Signalet er det samme», men signalet i ettertid regnes med regelen
    slik den er nå, ikke den som gjaldt den kvelden (punkt 14). *Forslag:*
    «Signalet er regnet senere, med regelen slik den er nå og bare kursene til
    og med dagen.» *Alternativ:* «Signalet er regnet på samme måte, men
    senere.», som er kortere og ikke nevner regelen.
    *Svar 11.12 kl. 20:46 (gruppen, rådet anbefalte det):* forklaringen over kalenderen bruker «Signalet er regnet senere fra kursene, med regelen slik den er nå.» i stedet for den lange setningen. Resten av forslaget til AK33 står, både grunnene og «Slike dager har ingen KI-tekst.». «Bare kursene til og med dagen» kan stå i den kortere teksten i hjelpen bak ?, innenfor 50 ord.


24. **Når raden forsvinner fra synet (lav; AK35).** I Min liste uten «Alle»
    blir raden borte når aksjen tas ut, og en sortering kan flytte raden ut av
    vinduet. *Forslag:* siden står likevel der den sto, og byggeagenten fører
    hvert tilfelle testen finner, med bredde og side, i «Til gruppen før
    flettingen». *Alternativ:* når raden er ute av vinduet etter trykket,
    lander siden ved raden som før.
25. **«Lagre og følg med» på aksjesiden (lav; AK35).** Aksjesiden har ingen
    stjerne. *Forslag:* knappen i notatet lander som i dag, fordi den lagrer
    notatet og ikke er en stjerne. *Alternativ:* den lar også siden stå.
26. **Den gule streken i kalenderen (middels; AK36).** Kalenderen på
    aksjesiden har gul strek bare ved 3 av 3, og forklaringen sier det. På
    oversikten betyr gul strek 2 av 3 eller 3 av 3. Linja over kalenderen
    teller dagene med 3 av 3, så streken og tallet stemmer i dag.
    *Forslag:* kalenderen beholder streken ved 3 av 3, og forklaringen blir
    stående, så tallet i linja og strekene i kalenderen fortsatt er det samme.
    *Alternativt:* kalenderen tegner streken også ved 2 av 3, og forklaringen
    blir «Gul strek i kanten: 2 av 3 eller 3 av 3 den dagen.». Da teller linja
    over kalenderen færre dager enn strekene viser.
    *Svar 12.12 kl. 13:16 (gruppen, rådet anbefalte det):* kalenderen beholder
    gul strek bare ved 3 av 3, og forklaringen «Gul strek i kanten: 3 av 3 den
    dagen.» står som den er. AK36 blir en test som låser at forklaringen og
    regelen som tegner streken stemmer, og at antallet i linja over er likt
    antallet streker, i demoen og den ekte versjonen. AK37 som før.

27. **De korte linjene i steg 15 og 16 (middels; AK38, beskjeden kl. 13:50).**
    Hver linje skal få plass på én linje i den smale boksen. Det som tas ut,
    skal stå i «Mer om grafen» (`src/templates/aksje.html` 364–428). Gammel
    tekst er fra `src/omvisning.py` 805–866. 50 og 20 er tallene fra
    `Parametre`, slik de er i dag.

    | Steg og merke | Nå | Forslag | Det som tas ut, står i «Mer om grafen»? |
    |---|---|---|---|
    | 15, kurs | «kursen» | «Kursen» | ingenting tas ut |
    | 15, indeks | «hovedindeksen» | «Hovedindeksen» | ingenting tas ut |
    | 15, T | «Trend: snittet de siste 50 børsdagene. Kursen langt over eller under gir utslag» | «Trend: snittet de siste 50 børsdagene» | ja: «Kurs langt over eller under gir utslag.» |
    | 15, B | «Bevegelse: lyst bånd, vanlig sving. Kursen utenfor båndet gir utslag» | «Bevegelse: lyst bånd, vanlig sving» | ja: «Kurs utenfor båndet gir utslag.» |
    | 15, I | «Interesse: gul strek i volumet. Søyle over streken gir utslag» | «Interesse: gul strek i volumet» | ja: «En søyle over streken gir utslag.» |
    | 15, mørk strek | «Mørk strek: vanlig volum de 20 børsdagene før» | som nå | ingenting tas ut |
    | 16, positiv | «positiv: en dag som skilte seg ut, 2 eller 3 av 3» | «Positiv: 2 eller 3 av 3» | ja: «Dagene med signalstyrke 2 eller mer:» |
    | 16, negativ | «negativ» | «Negativ» | ingenting tas ut |
    | 16, blandet | «blandet» | «Blandet» | ingenting tas ut |
    | 16, 3 av 3 | «3 av 3: alle tre slo ut» | som nå | **nei**: «Mer om grafen» har ingen rad for den store prikken. Forslag: raden «3 av 3: alle tre slo ut» legges til der, når grafen har en slik dag |
    | 16, i ettertid | (ingen rad) | «Regnet i ettertid» (ny, når grafen har en slik dag) | står alt som «Regnet i ettertid · N av M dager» |
    | 16, justeringsdag | «justeringsdag: kursen er justert den dagen» | «Justeringsdag: kursen er justert» | ingenting nytt tas ut |
    | 16, grått | «Før musa over grafen for å se tallene hver dag.» | som nå | ingenting tas ut |

    Når terskelen er 3, blir «Positiv: 2 eller 3 av 3» til «Positiv: 3 av 3»,
    som i dag (ECH6 i 8.39). Beskjeden kl. 13:45 nevner ikke «3 av 3» for steg
    16, men grafen tegner den store prikken (`aksje.html` 289, klassen
    `alle`). *Forslag:* raden står, og «Mer om grafen» får den. *Alternativ:*
    raden tas ut av steg 16, og står bare i «Mer om grafen». Testen fra AK38
    utvides: ingen linje i boksen brytes ved 1280 og 1920 px.
    *Svar 12.12 kl. 14:08 (gruppen, rådet anbefalte det):* steg 15 som
    foreslått. Steg 16 som foreslått, med én endring: terskelen står én gang,
    som overlinje «Dager med 2 eller 3 av 3:», og så «Positiv», «Negativ» og
    «Blandet» uten tall, bare de retningene grafen har. Så «3 av 3: alle tre
    slo ut», «Regnet i ettertid» (bare når grafen har en slik dag),
    «Justeringsdag: kursen er justert» og den grå linja som nå. Brytes «Mørk
    strek: vanlig volum de 20 børsdagene før» i testen, legges en kortere
    tekst fram som spørsmål. «3 av 3: alle tre slo ut» står både i steg 16 og
    i «Mer om grafen», der bare når grafen har en slik dag, med en test som
    feiler først. De endelige tekstene vises før flettingen.
    *Merknad fra oppslaget:* steg 16 viser i dag alle tre retningene uten
    `krever` (`src/omvisning.py` 847–849). «Bare de retningene grafen har»
    krever derfor `krever` på radene, som radene i steg 15 har. Når terskelen
    er 3, blir overlinja «Dager med 3 av 3:», som i dag (ECH6 i 8.39).

## Det som ble gjort

Grenen `story-8-44-funnene-i-den-ekte-versjonen`, fra `dd86504e`. Én sak per
commit, med testen som feiler først. Klokkeslettene er fra `date` i
kjøringene. Kjøringene skjedde under låsen i
`%TEMP%\ose-vindu\pytest.lock`, i en egen worktree med testbaser (regel 22).

### Commitene

- `ee316b90` spesifikasjonen. `84bbc7eb` AK8. `4ea365f4` AK9 og AK10.
  `68ea5243` AK3. `d1276e0d` AK2. `292279cd` AK1. `e175ebac` AK42.
  `f18c2091` AK4–AK6. `20e8aaae` AK7. `5046640c` AK32. `76ffe46e` AK33.
  `b95ad9c0` AK37. `b4addcd1` AK31. `1332e9e0` AK19. `94ceb04d` AK20.
  `ca5e2cc1` AK35.
- `a58dc7a7` epics og sprint-status. `87c78a22` skjermene. `fd87312e` FR-208
  i endringsloggen.
- Rettet etter kjøringen 17:33–17:46: `be6514c1` (AK33, 50 ord),
  `4a357350` (T18, steg 21), `e69fe99f` (AK35, den øverste raden) og
  `09fcead5` (eldre tester).
- Tilleggene 12.12: `94d5bbaa` spesifikasjonen. `452a7ae4` AK33, høyst 50
  ord også med merket. `0f3c3967` AK8 på alle adressene. `2cd14188` AK44.
  `cfe9d8ef` AK45. `82c08f6b` AK46. `c230ffa3` AK47. `106e9531` AK48.
- Rettet etter kjøringen 19:16–19:35: `3bf191ab` (eldre tester) og
  `b52aec19` (AK47, nivåene uten «(kan følges)»). Så kom svaret på S1–S6:
  `e5b9bb64` spesifikasjonen og `12da4151` S1–S5.
- Rettet etter CI på PR #218 (ad53612c: 59 feilet, 8971 besto):
  - `19379f82`: AK19 i de eldre testene.
  - `84f19071`: README-en står som før.
  - `a6158549`: AK28, aksjer som venter.
  - `e6c7a98c`: AK3, rammen.
  - `b454cabc`: AK41, klassenavnet.
  - `185d66c7`: storynummeret i PRD-en.
  - `8cf444ac`: tegningen til VKVF.
  - Feilene i omvisningen retter omvisningsdelen.
- `73db3acc` fletter demodelen (AK26–AK29). `81ea5ada` demoaksjene er 27.
  `2c1488ea` testen for demoord med OSEBX. `d6c2ecbe` fletter én dag i
  bildet (AK12 og AK13). Avtrykkene er regnet ut på nytt der, uten nye
  bilder.

*Rettet:* meldingen i `ca5e2cc1` sier at raden alltid står i vinduet etter
stjernen. Det stemte ikke for den øverste raden (BRFE). Det er rettet i
`e69fe99f`, og meldingen står (regel 7).

### Kjøringene

| Tid 12.12 | Mot | Hva | Utfall |
|---|---|---|---|
| 16:38 | `dd86504e` med de nye testene | rød, AK1–AK10, AK19–AK20, AK31–AK37, AK42 | 77 feilet, 13 besto |
| – | `dd86504e` med testen for AK9 | rød, AK9 | 9 feilet, 13 besto |
| 17:16–17:18 | `dd86504e` med alle de nye testene | rød, samlet | 75 feilet, 35 besto |
| 17:33–17:46 | `ca5e2cc1` | grønn, hele suiten | 15 feilet, 1262 besto; rettet i de fire commitene over, så 676 besto i filene som feilet |
| 19:06–19:11 | `09fcead5` med de nye testene | rød, AK44–AK46, AK8 | `test_funnene_8_44.py` 11 feilet, 23 besto; eldre tester 10 feilet, 181 besto; AK8 på alle adressene mot `dd86504e` 7 feilet |
| 19:16 | `09fcead5` med de nye testene | rød, AK47, AK48 og AK33 | 11 feilet, 3 besto; `test_valg.py` 3 feilet, 1 besto |
| 19:16–19:35 | arbeidsmappa | grønn, 17 filer | 16 feilet, 1049 besto, 1 hoppet over; rettet i `3bf191ab` og `b52aec19` |
| 19:42 | `106e9531` med de nye testene | rød, S1–S5 | 7 feilet, 45 besto |
| 19:42–19:54 | arbeidsmappa | grønn, 15 filer | 3 feilet, 1014 besto: testen for demoordene (testbasen har indeksen DEMIX fra dataene, så testen gir den navnet OSEBX, `2c1488ea`) og to ringer i omvisningen (AK25, omvisningsdelen) |
| 19:56–22:14 | `73db3acc` med arbeidsmappa | grønn, hele suiten | ikke ferdig: stoppet kl. 22:14 før pausen kl. 22:15–23:50, uten utskrift, fordi utskriften gikk gjennom `tail` |

Demodelen (egen gren og worktree): rød 16:35 med 27 feilet og 52 besto,
grønn 17:46–17:52 med 523 bestått.

Én dag i bildet (egen gren og worktree, fra `84bbc7eb`). Det røde er kjørt
mot en kopi av `84bbc7eb` med de nye testene:
- AK12: 7 av 7 feilet.
- AK13: 6 av 6 feilet. Den første røde kjøringen feilet av feil grunn, fordi
  testen hadde feil anker. Den ble kjørt på nytt etter rettingen.
- AK14 er et vern: 2 av 2 besto før.

Grønt ved commit:
- AK12: 389 besto og 1 feilet. Den eldre testen som feilet, ble snudd og
  besto.
- AK13: 460 besto i de ni filene.
- `test_docker.py` besto med 165 for hver.

De eldre testene som ble snudd, står i commitene `9db666b6` og `d9a1aa60`.

*Lagt til 2026-12-13 (de røde kjøringene for rettingene etter gjennomgangen, ført av vinduet):* etter at gruppen sa at brukertest 3 var ferdig, ble hver testcommit sjekket ut i en egen midlertidig worktree kl. 22:04–22:11, og bare de nye testene i commiten ble kjørt (`-k` med navnene), under pytest-låsen.

| Funn | Testcommit | Testene | Utfall |
|---|---|---|---|
| H2 | `a6507f46` | `test_her_tar_bort_slettet`, `test_to_slettinger_etter_hverandre` (`test_funnene_8_44.py`) | 4 feilet |
| M2 | `8e632643` | `test_ingen_setning_naar_en_rad_mangler_siste_boersdag`, `test_streken_naar_dagen_er_radens_egen` (`test_en_dag_8_44.py`) | 4 feilet |
| H1 | `1a64c947` | `test_angre_som_feiler_sier_fra`, `test_ingen_slett_linja_naar_aksjen_er_tatt_ut`, `test_meldingen_ikke_av_adressen_alene`, `test_slett_linja_virker_ikke_naar_aksjen_er_tatt_ut` (`test_funnene_8_44.py`) | 6 feilet, 2 besto. Utskriften tok bare vare på de siste linjene, så hvilke to som besto, er ikke slått opp |
| M1 | `2ff682b1` | `test_kvitteringen_i_kortet_i_panelet`, `test_ikke_paa_aksjesiden_for_en_annen_aksje` (`test_funnene_8_44.py`) | 2 feilet (`test_kvitteringen_i_kortet_i_panelet`, demo og ekte), 2 besto (`test_ikke_paa_aksjesiden_for_en_annen_aksje`) |
| BL12/ECH8 | `5196eea7` | `test_bl12_overlinja_og_justeringsdagen` (`test_funnene_8_44_omvisning.py`) | 1 feilet |
| ECH6 | `56b43a20` | `test_ech6_tilbake_til_oversikten_midt_i_omvisningen` (`test_omvisningen_8_37c_nettleser_svarene.py`) | 1 feilet |
| ECH7 | `17fadb9d` | `test_ech7_uten_lagring_aapner_den_seg_ikke_selv` (samme fil) | 1 feilet |
| AK33 | `7b45cc62` | `test_regelen_staar_i_hjelpen` (`test_funnene_8_44.py`) | 2 feilet |
| Steg 18, ringen | `1338a255` | `test_steg_18_den_lille_ringen_tar_bare_maaned_samlet` (`test_funnene_8_44_omvisning_nettleser.py`) | 6 feilet |

Gjenstår: `d6bdc60f` (AKF9), fordi commiten endrer en test som fantes i `test_periodevalget_min_liste_boersometer.py` og ikke legger til en ny, så den kjøres for seg etter kl. 23:50. De to testene som besto for H1 og M1, sjekkes da også. Mutantsjekkene for M3–M5, målingen av AK33 ved 1366 px og hele testsettet kjøres etter kl. 23:50.

*Lagt til 2026-12-14 (agenten, under låsen i `%TEMP%\ose-vindu\pytest.lock`):*

- 13.12 kl. 23:53, `d6bdc60f` (AKF9), i worktreen fra vinduet:
  `test_fargen_i_linja_under` feilet (1 feilet), på
  `'<td class="tall opp">' not in linja`, altså klassen på hele cellen, som
  den skulle.
- 23:53, `1a64c947` (H1) med `-rA`: 6 feilet og 2 besto. De to som besto, er
  `test_meldingen_ikke_av_adressen_alene[demo]` og `[ekte]`. Det er et vern
  som skal bestå før rettingen (adressen alene gir ingen melding). Testen
  som besto for M1, `test_ikke_paa_aksjesiden_for_en_annen_aksje`, er også
  et vern (GT6 utenfor panelet). Docstringene sier det nå (`09f6d6b0`).
- 23:54–23:56, mutantene, uten commit, i en midlertidig worktree på
  `6f7dec16`. Uten mutant besto de seks testene for M3 og M4 og de seks for
  M5.
  - M3, `O.vistNoekkel("demo")` for begge versjonene: 1 feilet
    (`test_m3_bare_tellingen_for_versjonen_oeker[ekte-demo]`).
  - M4, `avslutt()` i stedet for `lukket()` ved tasten: 1 feilet
    (`test_m4_lukk_og_esc_skriver_lukket[Esc]`).
  - M5, Min liste uten `slettet=` (TH4 i gjennomgangen 13.12): 4 feilet
    (`test_i_min_liste`, demo og ekte, begge adressene).
  - M5, panelet uten `,panel` (`slettet_i_panelet`): 2 feilet
    (`test_i_panelet`, demo og ekte).
  Alle mutantene fanges, så vilkåret i svaret 13.12 kl. 19:59 er oppfylt.
  Worktreen er tatt bort.
- 23:56, `6f7dec16`: `test_ak33_raden_i_ettertid_paa_en_linje_ved_1366`
  besto i demoen og den ekte versjonen, så tekst F står på én linje ved
  1366 px, og D brukes ikke. `test_steg_18_den_lille_ringen_tar_bare_maaned_samlet`
  besto i 6 av 6.
- 13.12 kl. 23:57, hele settet på `09f6d6b0` (`uv run pytest -q -p no:cacheprovider`):
  stoppet av systemet ved om lag 40 % (3752 av 9252 tester), fordi maskinen
  hadde lite minne. Låsen sto igjen og ble tatt bort 14.12 kl. 01:00. Til
  da feilet 201: 188 av 319 i `test_funnene_8_44_omvisning_nettleser.py`,
  12 av 18 i `test_funnene_8_44_nettleser.py` og 1 i
  `test_de_smaa_tekstene_8_38.py`.
  - De 200 i nettleseren kom fra rettingen for TH11 (`ad99ce89`): med
    `--virtual-time-budget` og `--dump-dom` kom `requestAnimationFrame` ikke
    alltid, så skriptet ble stående uten svar. Prøvd 01:16–01:19: testen
    `test_alle_og_min_liste_lar_siden_staa[klient-/-1280]` besto på
    `2b4c8304` (før TH11) og feilet på `09f6d6b0`. Rettet i `1b63910c`
    (vent med setTimeout); 01:20–01:22 besto 27 og 1 ble hoppet over
    (investorsiden i den ekte versjonen, `UTEN_STEG`).
  - **Åpent, til gruppen:** `test_de_smaa_tekstene_8_38.py::TestSvarenePr5::test_s3_hjelpen_sier_ikke_halvfet`
    feiler. T12 i `docs/hjelp.md` 178, godkjent i svaret 12.12 kl. 22:32 og
    flettet inn med `129d0525`, er «Med en dag valgt har aksjene som skilte
    seg ut den dagen, gul strek og halvfet skrift, og styrken står i
    pillen.» Testen fra S3 (svaret 10.12 kl. 00:05) sier at hjelpen ikke
    skal si «halvfet», fordi alle selskapsnavnene er halvfete. Testen er
    ikke endret (regel 25). *Forslag:* T12 uten «og halvfet skrift»: «Med en
    dag valgt har aksjene som skilte seg ut den dagen, gul strek, og
    styrken står i pillen.» *Alternativ:* gruppen opphever S3 for denne
    setningen, og testen får et unntak for den.
- 14.12 kl. 01:22–01:26, de røde kjøringene for de lave fra gjennomgangen
  14.12, hver testcommit i en midlertidig worktree, bare de nye testene:
  ECH9 `af78f43a` 1 feilet; BL6 `39e480b3` 2 feilet; ECH3 `f5725810` 2
  feilet; BL4 `c4867f58` 4 feilet; ECH6 `af8cc7fb` 4 feilet og 2 besto (vernet
  `test_ikke_aapen_uten_angre`); ECH5 `77e28855` 1 feilet; ECH7 `e0a92047`
  1 feilet; ECH8 `cc639539` 3 feilet. Alle feilet som de skulle.
- 01:28–01:30, mutantene for testene som bare er tester, uten commit, i en
  midlertidig worktree på `1b63910c`. Uten mutant besto de. TH2 («Slett
  linja» bak «Vis alle linjene» uten `kan_slette_linjer`): 2 feilet. TH3
  (ANGRE_FEILET uten aksjen og dagen): 2 feilet. TH4 (uten
  `.omvisning-rader:empty`): 2 feilet. TH5 (gaaTil uten flagget): 1 feilet.
  TH6 (kanLagre prøver sessionStorage): 1 feilet. TH7 (klassen opp ved
  minus): 1 feilet. Alle mutantene fanges. TH9 leser bare `prd.md` og har
  ingen mutant.
- 01:30, hele settet på nytt på `1b63910c`, under låsen, uten `-n`.
  Ferdig kl. 03:54 (2 t 24 min): 4 feilet, 9184 besto, 91 ble hoppet
  over. Kjøringen ble ikke stoppet, bare ventesløyfa til agenten.
  - `test_de_smaa_tekstene_8_38.py::TestSvarenePr5::test_s3_hjelpen_sier_ikke_halvfet`:
    S3 mot T12, åpent som over.
  - `test_rettingene_8_39.py::TestLaveSteg15::test_ech5_krever_paa_t_b_i_og_den_moerke_streken`:
    testen fra 8.39 ventet ingen krever på raden «3 av 3: alle tre slo
    ut», og BL12 fra gjennomgangen 13.12 (`ef77ea80`) ga raden
    `svg.graf .signaldag.alle`. Testen følger BL12 i `fdf91c57`; ingen
    sjekk er tatt bort.
  - `test_periodevalget_min_liste_boersometer.py::TestAdressen::test_perioden_i_adressen_i_min_liste`:
    testbasen har ingen aksjer i Min liste, og etter ECH9 fra
    gjennomgangen 13.12 (`da132b6e`) lander «Min liste» da ved
    `#aksjetoppen`. Testen venter `#aksjetoppen` i `2706946c`, med
    perioden og sorteringen i lenken som før.
  - `test_omvisningen_8_37c_nettleser.py::test_ringene_og_knappene[3-1366-768]`:
    steg 18, `(18, 'ring som ikke får plass', [310.33, 326.33, 1082.98,
    1186.98])`. Åpent, se «Åpent: steg 18 ved 1366×768» under «Til
    gruppen før flettingen». Testen er ikke endret (regel 25).
- 04:08–04:14, arbeidsmappa på `75e20682` med de to endrede testene, under
  låsen: de to testene og resten av klassene deres besto (6 besto), og
  `test_ringene_og_knappene[3-1366-768]` feilet med de samme tallene.
- 04:15–04:16, bare `test_ringene_og_knappene[3-1366-768]`, i en
  midlertidig worktree, under låsen:
  - `c11b55ce`: stopper før, i steg 15 (`'ring under boksen'`).
  - `948fc3bc`: steg 18, `'liten ring utenfor vinduet'`, [774.64, 794.64,
    179, 300.27].
  - `a34b32ba`: steg 18, `'liten ring under boksen'`, [721.52, 757.52, 171,
    987.92], boksen [288, 752, 930, 1350].
  - `193665c7` og `6f7dec16`: steg 18, `'ring som ikke får plass'`, de
    samme tallene som på `1b63910c`.
  Feilen i steg 18 kommer altså ikke fra de lave som er bygget 14.12. Den
  har stått siden 13.12, og tallene endret seg med `193665c7`.

### Eldre tester som ble endret

- `09fcead5`: `test_notatkortet_8_37b.py` (knappene og «Slett linja»),
  `test_funnene_8_2b.py` og `test_funnene_8_23.py` (`#perioden`),
  `test_ki_dagen.py` («denne»/«disse»), `test_hjelpetekster.py` (regelen
  med `:has(> .proeve)`).
- `3bf191ab`: `test_vis_meg_rundt_8_26.py` (`#perioden`, «De tre første
  gangene», steg 2 uten handling i demoen), `test_de_smaa_tekstene_8_38.py`
  (fire avsnitt i demoen), `test_hjelpetekster.py` (de to tekstene bare i
  demoen).
- Med AK-ene: `test_omvisningen_8_37c*.py` (AK44, nøklene),
  `test_din_egen_liste_8_22.py` og `test_vis_meg_rundt_8_26.py` (AK45),
  `test_de_smaa_tekstene_8_38.py`, `test_neste_henting.py` og
  `test_hjelpetekster.py` (AK47), `test_valg.py` (AK48) og
  `test_funnene_8_23.py` (S5).
- «følg med» på rådlista (`test_raadordene_9_12.py`): unntaket for knappen
  gjelder også navnet i «“…”» (AK7). *Rettet 13.12 (BL13):* unntaket gjelder
  nå navnet i «…» bare foran «lagrer notatet», så «Trykk «Lagre og følg
  med».» fortsatt stoppes, og “…” stoppes nå (`e585e617`).
- 13.12: `test_funnene_8_44.py::TestAK5Angre::test_etter_omstart_…` krever
  nå ingen kvittering etter en omstart (BL9, `0f387914`). Før: kvittering
  uten «Angre».
- 13.12: `test_en_og_en_annen_er_disse` godtar ikke lenger None (TH7,
  `6f9592fe`).
- 13.12: `test_readme_runden_9_32.py`, `test_docker.py` og
  `test_vis_meg_rundt_8_26.py` for README-en (`b6f5c5e2`, regel 19).

### AK26: demosjekken

Laget i demodelen. 8.44-radene står under tabellen.

| Endringen | Story | Sjekket i demoen | Testen |
|---|---|---|---|
| «Slik leser du signalet»: gul strek, signalstyrke med merkene, samme form for Retning og børsometeret (AK1, AK18–AK26) | 8.38 | ja | `test_de_smaa_tekstene_8_38.py` `TestSignalstyrkenMedMerker`, `TestSammeForm`, `TestMerkeneITekstene` (versjon `klient` = demoen og `ekte`) |
| Samme høyde i tabellene, overskriftene i Børsometer, demostripa på én linje, «?» og merket i ruta (AK2, AK4, AK16, AK18, AK21) | 8.38 | ja | `test_de_smaa_tekstene_8_38_nettleser.py` `TestUtseendet` (versjon `demoen` og `ekte`) |
| «Følg en aksje»: linja under «Målt omsetning», filterknappen og tallene, «Vis alle», merket forklart, S1 og S2 (AK7–AK11, AK31, AK32) | 8.38 | ja | `test_de_smaa_tekstene_8_38.py` `TestFoelgSiden` (demo og ekte); `test_foelg_en_aksje_8_38_nettleser.py` (demo) |
| KI-oppsettet: «Børsdagen kort fortalt» i tre deler, «I Min liste», «Signalet forklart» i tre deler, ordene urørt (AK33–AK37) | 8.38 | ja | `test_ki_oppsettet_8_38.py` (`klient` = demoen, og versjon demo og ekte) |
| Omvisningen: steg 6, 7, 10, 12, 14, 17, 18, 21, 23, 25, 26, kopiene av kontrollene (AK27–AK30, AK38, AK40–AK50) | 8.38 | ja | `test_omvisningen_8_38.py` `TestSidene` (demo og ekte), `TestRegel2` (`demo` som parameter); `test_omvisningen_8_38_nettleser.py` (demo) |
| Hjelpetekstene `kallene_lista`, `foelg_en_aksje`, `neste_henting`, `endring`, `oftere_positiv` (AK53–AK57) | 8.38 | ja | tekstene er felles for begge versjonene; vist i demoen i `test_de_smaa_tekstene_8_38.py` og `test_ordlista_8_42.py::test_sidene_og_omvisningen[demo]` |
| Kursgrafen: båndet, T, B og I, «Vanlig volum», den smale grafen, teksten under (AK1–AK6, AK8) | 8.39 | ja | `test_kursgrafen_8_39.py` (fixture `versjon` med demo og ekte) |
| Kursgrafen: ingenting står oppå noe annet ved 1280 og 390 px (AK7) | 8.39 | **nei → ja i 8.44** | `test_kursgrafen_8_39_nettleser.py` kjørte bare i testbasen uten demomerket; `test_funnene_8_44_demo.py::test_kursgrafen_i_demoen_staar_fritt` kjører samme måling i demoen |
| Justeringsdagen i demoen og streken (AK9, AK10) | 8.39 | ja | `test_kursgrafen_8_39.py` `TestAK9OgAK10Justeringsdagen::test_demoen_har_en_justeringsdag` |
| Graftittelen «fram til ‹ukedag dato›» og dagslinja (AK11, AK12) | 8.39 | ja | `test_kursgrafen_8_39.py` `TestAK11OgAK12Tittelen` (demo og ekte) |
| Steg 15 med én rad per merke, den grå setningen borte (AK14, AK15) | 8.39 | ja | `test_kursgrafen_8_39.py` `TestAK14Steg15`, `TestAK15DenGraaSetningen` (`demo_`) |
| Overskriften og linja under på Børsometer, steg 22 (AK16–AK20) | 8.39 | ja | `test_boersometeret_8_39.py::test_demoen`, `test_demoen_18_i_9_uten_forklaring`; `test_rettingene_8_39.py::test_th11_og_th12_demoens_overskrift` |
| Rettingene etter gjennomgangen (grensen med gul strek, volumnavnene, Børsometer med null) | 8.39 | ja | `test_rettingene_8_39.py` (fixture `versjon` med demo og ekte); `test_rettingene_8_39_nettleser.py` (demo) |
| Forklaringen over kalenderen, pilene, linja om grensen bakover, en dag før signalet (AK1–AK5) | 8.42 | ja | `test_dag_for_dag_8_42.py` (fixture `versjon` med demo og ekte) |
| Dagen vises med en gang i kalenderen (AK6) | 8.42 | ja | `test_dag_for_dag_8_42_nettleser.py` (demo og ekte) |
| Hjelpetekstene for periodene (AK7) | 8.42 | ja | `test_dag_for_dag_8_42.py` `TestAK7Hjelpetekstene` (tekstene er felles) |
| U144 «Bytt hele lista», U142, «1 egen» / «3 egne» (AK10–AK12) | 8.42 | ja | `test_ferdig_liste_8_42.py` (demo og ekte) |
| Ordlista og vakten (AK13–AK17) | 8.42 | ja | `test_ordlista_8_42.py::test_sidene_og_omvisningen` (demo og ekte) |
| Tillegg A: merkene i boksene er like høye | 8.42 | ja | `test_merkene_i_boksene_8_42_nettleser.py` (demo og ekte) |
| Tillegg B: kildelinja | 8.42 | ja | `test_kildelinja_8_42.py` (demo og ekte) |
| Tillegg C: graftittelens dato og «Kurs (justert)» | 8.42 | ja | `test_graftittelen_og_kurslinja_8_42.py` (demo og ekte) |
| Tillegg D: «Mer om grafen» | 8.42 | ja | `test_mer_om_grafen_8_42.py` (demo og ekte) |
| Tillegg F: månedslinja og «Til ‹måned›» | 8.42 | ja | `test_maanedslinja_8_42_nettleser.py` (demo og ekte) |
| Linja «Laget av KI» ved KI-teksten | 8.42 | ja | `test_ki_linja_8_42.py` (`klient` = demoen) |
| Filteret i tre nivåer, tom liste, adressen (AK1–AK4) | 8.43 | ja | `test_tre_nivaaer_8_43.py` (versjon `klient` og `ekte`) |
| Linja under «Målt omsetning» og hjelpen om nivåene (AK8, AK9) | 8.43 | ja | `test_tre_nivaaer_8_43.py` (versjon `klient` og `ekte`) |
| Vikvåg Forbruk med 4,0 MNOK, ingen grå knapp i demoen (AK11) | 8.43 | ja | `test_tre_nivaaer_8_43.py::test_ingen_knapp_er_graa_i_demoen` |

For 8.44 kjører disse klassene i `tests/test_funnene_8_44.py` i både demoen
og den ekte versjonen (fixture `versjon`): AK3, AK7, AK8, AK9, AK19, AK31,
AK33, AK36, AK37, AK44, AK45, AK46 og AK47. AK2 og AK42 kjører i demoen
(`klient`). AK4–AK6 tester rutene og basen, og AK32 har én test for hver
versjon. Demodelen har sine egne i `tests/test_funnene_8_44_demo.py`.

### Avvik fra spesifikasjonen

*Svar 12.12 kl. 22:32 (gruppen, rådet anbefalte alle):* de fire avvikene
under er godtatt: to i AK47, ett i AK48 og ett i AK33. Beskjeden om demotekstene
«kl. 18:20» kom aldri fram, og testen fra AK8 godtas slik den er.

- AK47: nivåene står uten «(kan følges)» i hjelpen. Med det ble det 53 ord
  mot grensen på 50 fra 8.43. `dine_egne_aksjer` står som før, og en egen
  tekst om aksjer som ikke er målt ennå, står i samme vindu.
- AK48: «som før» om 0 kall igjen stemte ikke (se AK48).
- AK33: «fra kursene» er tatt ut av hjelpen til historikken. Testen fra
  8.26 teller ordene i merket, og da var det 52.
- Demodelen: de 11 enkle sidene har ikke slagord, boble eller KI-merke.
  For 9 aksjer går lenken tilbake til «Følg en aksje».
- `e86775fc` gjorde testen for steg 15 i `test_ringene_og_knappene` mildere
  før gruppen hadde svart (regel 25). *Rettet:* det er tatt tilbake i
  `ed413607`, og testen feilet med vilje til svaret 13.12 kl. 11:30.

## Til gruppen før flettingen

### Åpent: T7–T9 i AK16 gir for mange ord i to hjelpevinduer (13.12 kl. 01:06)

Ordene er telt av delen for én dag i bildet med `\w+`, som i
`test_boersometeret_8_20b.py::test_hoeyst_60_ord_i_hvert_vindu`, i demoen.
Grensen er 60 ord per vindu.

1. **«hjelp-boersometer»: 64 ord** (60 før 8.44). T7 og T8 sier «dagen du
   ser på» (4 ord) der det før sto «siste børsdag» (2 ord). Forslagene:
   - a) T7 «⟦3 av 3⟧ den dagen: gul ramme» og T8 «⟦2 av 3⟧ den dagen: mørk
     ramme», som gir 60;
   - b) T7 «⟦3 av 3⟧: gul ramme» og T8 «⟦2 av 3⟧: mørk ramme», som gir 56;
   - c) T7 og T8 som i spesifikasjonen, og «Trykk på ruta for å se aksjen.»
     tas ut, som gir 57.
2. **«hjelp-perioden» på Børsometer: 69 ord.** T9 er «Rammen er signalet
   dagen du ser på, og ved en periode den siste dagen.» (14 ord, før 5).
   Forslagene:
   - a) T9 «Rammen er signalet den dagen.», som gir 60;
   - b) setningen om rammen tas ut, fordi T1 og T2 forklarer rammen, som
     gir 55;
   - c) T9 som i spesifikasjonen, og «Den første knappen heter etter dagen
     kursene er fra.» tas ut, som gir 60.

AK16 ligger ucommittet på `story-8-44-en-dag`. AK17 (vakta) og AK18
(om-regelen i ordlista) leser de samme tekstene og venter også. Ingen test
er gjort mildere.

*Lukket, ført 2026-12-14 (gjennomgangen 14.12, AKF9):* etter svaret 13.12
kl. 11:30 sier T7 og T8 «⟦3 av 3⟧ den dagen: gul ramme» og «⟦2 av 3⟧ den
dagen: mørk ramme» (1a), og T9 utgår, fordi setningen om rammen er tatt ut
av `perioden_boersometeret` (2b). Det står i `0747a6eb`, som ble flettet
inn i `948fc3bc` med AK17 og AK18. Testen for 60 ord er ikke endret. At
testene for AK16 feilet mot `84bbc7eb`, står i commitmeldingen; en rød
kjøring for AK17 og AK18 er ikke ført.

### Åpent: steg 18 ved 1366×768 mister en ring på grunn av AK33 (12.12 kl. 23:57)

Testen er `test_omvisningen_8_37c_nettleser.py::test_ringene_og_knappene[3-1366-768]`.
Den feiler i CI på `7458042e` og lokalt kl. 23:50. I steg 18 står den lille
ringen rundt «Desember samlet» på 775–795, under vinduet, som er 768 høyt.

Omvisningsdelen målte kl. 23:52–23:55:
- Den nye «i ettertid»-raden fra AK33 (`76ffe46e`, i forklaringen over
  kalenderen i `src/templates/aksje.html`) brytes over flere linjer ved
  1366 px. Forklaringen blir 45 px høyere.
- Spennet fra den øverste lille ringen til den nederste er 771 px. Uten
  AK33 var det 725.
- `40a20bda` (rullingen) kan derfor ikke hjelpe. Den står, fordi den retter
  et annet hull.

Testen har rett etter svaret 11.12 kl. 11:20: steg 18 skal ikke miste noen
ring. Den er ikke gjort mildere. Gruppen kan velge mellom:
1. kortere tekst i AK33-raden, om lag 45 px mindre ved 1366 px;
2. at steg 18 ved 768 px høyde slipper ringen rundt «Øverst» eller
   «‹Måned› samlet», noe som går mot svaret kl. 11:20;
3. at steget gjør forklaringen lavere mens det står åpent, som AK40 gjør i
   steg 20. Det er en ny oppførsel.

Funnet står åpent til gruppen har svart (regel 25).

*Svar 13.12 kl. 11:30 (gruppen, rådet anbefalte det):* valg 1, den kortere
teksten, og parentesen med de tre grunnene flyttes til `docs/hjelp.md`.
Gjort i `d3cb6639`. Raden er nå ordrett:
«Stiplet ramme og «i ettertid»: kursene ble ikke hentet den kvelden, så
appen skrev ingen vurdering da. Signalet er regnet senere fra kursene, med
regelen slik den er nå. Slike dager har ingen KI-tekst.» I
`docs/hjelp.md`, under «Hva sa appen om en aksje tidligere?», står ny
setning: «Kursene ble ikke hentet den kvelden fordi det var før appen
begynte å hente, før aksjen kom med i lista, eller en kveld uten henting.»
(**våre ord**). Testen fra 8.42 og testen for AK33 låser raden ordrett, og
en ny test sier at grunnene står i hjelpen og ikke på siden.

**Åpent igjen (13.12 kl. 11:47):** steg 18 mister fortsatt ringen ved
1366×768 med den kortere teksten. `test_ringene_og_knappene[3-1366-768]`
på `564d0fdb` ga `(18, 'liten ring utenfor vinduet', [774.64, 794.64, 179,
300.27])`, de samme tallene som med den lange teksten. Det er sendt til
vinduet med tallene, og omvisningsdelen måler forklaringen i tre tilfeller
(uten raden, gammel og ny tekst). Testen er ikke gjort mildere, og vei 2
eller 3 er ikke valgt (regel 25).

*Lagt til 2026-12-14 (agenten):* steg 18 feiler fortsatt ved 1366×768 i
hele settet 14.12, nå med `(18, 'ring som ikke får plass', [310.33,
326.33, 1082.98, 1186.98])`: etter `193665c7` står den lille ringen rundt
«‹Måned› samlet» i vinduet, men under boksen (boksen er [288, 752, 930,
1350]), så den tegnes ikke. Tallene for hver commit står under
«Kjøringene». Vei 2 eller 3 er fortsatt ikke valgt, og testen er ikke
endret (regel 25).

### Åpent: steg 15 ved 1366×768, boksen dekker hjørnet av grafen (13.12 kl. 00:06)

Ønsket 12.12 kl. 18:21 sa at det skal legges fram som spørsmål, ikke rettes,
hvis boksen nede til høyre dekker volumet eller navnene ved 1366×768.
- Boksen står på [481, 752, 930, 1350] (topp, bunn, venstre, høyre), og
  ringen rundt grafen på [154, 629, 194, 1172].
- Boksen dekker det nederste høyre hjørnet av grafen, x 930–1172 og y
  481–629, altså volumet og navnene til høyre.
- I steg 16 står ringen rundt kurslinja over boksen.

Tallene er omvisningsdelens. `e86775fc` gjorde testen fra 8.37c mildere før
gruppen hadde svart. Det er tatt ut igjen i `ed413607` (regel 25), så
`test_ringene_og_knappene` feiler i steg 15 ved 1366×768 til gruppen har
svart. Bildene er `ak38-steg15-1366-foer.png` og
`ak38-steg15-1366-etter.png` i jobbmappa `tmp/bilder-8-44/`.

Fra den samme CI-kjøringen: `test_funnene_8_44_nettleser.py::test_stjernen_lar_siden_staa`
feilet 3 av 8 (raden øverst, topp -1, i stedet for på samme sted). Testen
besto i de tre CI-kjøringene før, og alle 8 besto lokalt kl. 23:50. Den er
ustabil i CI. På `d1e9de1c` feilet 2 av 8.
*Rettet 2026-12-13:* i `3e266eeb` retter skriptet plassen igjen etter 50,
150, 300 og 500 ms, til brukeren selv ruller eller trykker. Lokalt kl.
00:24–00:29 besto 171 i `test_funnene_8_44_nettleser.py`,
`test_hjelpefeltet.py` og `test_omvisningen_8_37c.py`.
*Rettet 2026-12-13 kl. 01:22:* `3e266eeb` holdt ikke. CI på `b610c761` ga
2 av 8 feil igjen. Lokalt kl. 01:20 ga testen 2 av 8 feil med en ventetid
på «load» og så 700 ms (`c3ed9664`). Siden rulles til ankeret igjen etter
at skriptet har rettet plassen. Det er tatt tilbake i `befdb07f`. **AK35 er
ustabil**, og det står som åpent funn (middels) til det er rettet eller
gruppen har svart. En mulig retting er at svaret etter stjernen ikke har
ankeret når skriptet har lagret plassen. Den er ikke prøvd.
*Rettet 2026-12-13 kl. 01:29 (vinduet kl. 01:2x ba om å prøve rettingen):*
- `ad212ffb`: skriptet legger `plass=lagret` i skjemaet, og appen sender
  da tilbake uten ankeret. De nye testene i `test_funnene_8_44_stjernen.py`
  feilet først kl. 01:22 (2 feilet, 1 besto).
- Tre kjøringer av `test_stjernen_lar_siden_staa` kl. 01:24 ga 2, 3 og 1 av
  8 feil. Siden sto da øverst, så skriptet rettet ikke plassen i de
  tilfellene, og ankeret var ikke grunnen.
- Varianten med 700 ms ble ikke kjørt slik den skulle: lappen fra
  `c3ed9664` passet ikke, så de tre kjøringene der var med 400 ms og ga 1,
  3 og 1 av 8 feil.
- `ad212ffb` er tatt tilbake i `87987f84`, og stjernen virker som før.
- Prøvd uten commit kl. 01:26–01:28: testen venter på «load» før den sender
  skjemaet, fordi skriptet på den første siden kan ta bort plassen før
  neste side åpnes. Det ga 1 av 8 feil, med raden ved ankeret. Det holder
  heller ikke, og det er ikke committet.

AK35 er fortsatt ustabil i testen, også lokalt. Funnet står åpent som
middels (regel 25). Testen er ikke gjort mildere. Grunnen er ikke funnet.

*Svar 13.12 kl. 11:30 (gruppen, rådet anbefalte det):* AK35 tas ut av 8.44.
Stjernen oppfører seg som på main, og funnet er ført under «Videre arbeid»
med det som er prøvd.

*Svar 13.12 kl. 11:30 (gruppen, rådet anbefalte det):* steg 15 ved
1366×768 er godtatt. Boksen kan dekke slutten av volumet, «oktober» og
slutten av teksten under grafen, men aldri kurslinja. `5cdb8f42` (fra
omvisningsdelen, `b06c8866`) lar ringen rundt grafen gå under boksen i steg
15 og 16 fra 640 px, og krever at `polyline.kurslinje` og merkene på den
(`.signaldag`) står utenfor boksen i begge stegene, og at kurslinja finnes.
Ellers er testen som før. Kjørt kl. 11:47: steg 15 og 16 besto ved
1366×768 og 1920×1080.

### AK47 steg 3: de lange innledningene (spørsmål S1–S6)

Gruppens svar 12.12 kl. 19:15. Ikke bygget: gruppen velger for hvert punkt
«ny», «gammel» eller en egen tekst. Innledningen er den første teksten i
vinduet bak «?», og ordene er telt med `\w+`, med tittelen. Alle er **forslag**.
Det som tas ut, står alt i `docs/hjelp.md`, eller legges til der i samme
commit (står ved punktet). Ingen ny tekst gir råd eller sier noe om kursen
framover (NFR-06), og ordene er ordlistas.

- **S1 Sjekkene** (`sjekkene`, `src/hjelpetekster.py` 746–749, aksjesiden,
  50 ord).
  - Gammel: «Hvorfor signalet ble: 3 sjekker, hver på sin del av dataene:
    kursnivå, endring og volum. «Ga» er det sjekken ga: +1, 0 eller -1, og
    «Målt mot» er tallet sjekken ble avgjort av, med prikken mot feltet der
    sjekken gir 0. Sjekkene som slo ut, teller like mye i summen.»
  - Ny (34 ord): «Hvorfor signalet ble: 3 sjekker, på kursnivå, endring og
    volum. «Ga» er +1, 0 eller -1, og «Målt mot» er tallet sjekken ble avgjort
    av. Sjekkene som slo ut, teller like mye i summen.»
  - Tas ut: «hver på sin del av dataene» (står i `docs/hjelp.md`, «Signalet har
    tre sjekker, hver på sin del av dataene»), og «med prikken mot feltet der
    sjekken gir 0», som ikke står der og legges til ved sjekkene.
- **S2 Sammenlign siste børsdag med** (`sammenlign_med`, 815–819, Min liste,
  47 ord).
  - Gammel: «Sammenlign siste børsdag med: øverst i hver rad står alltid siste
    børsdag. Med en periode eller en dag du velger, står en linje under hver
    rad: sluttkursen den dagen, endringen derfra til siste børsdag og signalet
    som er lagret for dagen. 3 av 3 gjelder siste børsdag.»
  - Ny (39 ord): «Sammenlign siste børsdag med: øverst i hver rad står siste
    børsdag. Velger du en periode eller en dag, står en linje under med
    sluttkursen den dagen, endringen derfra og signalet som er lagret. 3 av 3
    gjelder siste børsdag.»
  - Tas ut: «alltid» og «til siste børsdag», som står i `docs/hjelp.md` under
    Min liste.
- **S3 Selskap** (`selskap`, 318–321, oversikten, 46 ord).
  - Gammel: «Trykk på et selskapsnavn i tabellen for å se sjekkene, tallene bak
    og kursgrafen. Trykk på «Selskap» for å sortere A til Å, og en gang til for
    Å til A. Stjernen foran navnet legger aksjen i Min liste, og et nytt trykk
    tar den ut.»
  - Ny (33 ord): «Trykk på et navn for å se aksjen. «Selskap» sorterer A til Å, og
    et nytt trykk Å til A. Stjernen legger aksjen i Min liste, og et nytt
    trykk tar den ut.»
  - Tas ut: «sjekkene, tallene bak og kursgrafen», som `docs/hjelp.md`
    beskriver under aksjesiden, og «foran navnet».
- **S4 Periodene på oversikten** (`perioden_oversikten`, 797–801, 43 ord).
  - Gammel: «Periodene: den første knappen viser siste børsdag, og de andre
    endringen fra den første kursen i perioden til siste børsdag. En dag du
    velger i datofeltet, vises med en gang, med signalet som er lagret for den.
    Søylene følger samme periode eller dag.»
  - Ny (33 ord): «Periodene: den første knappen viser siste børsdag, og de andre
    endringen gjennom perioden. En dag du velger i datofeltet, vises med en
    gang, med signalet som er lagret for den. Søylene følger valget.»
  - Tas ut: «fra den første kursen i perioden til siste børsdag», som står
    ordrett i `docs/hjelp.md`.
- **S5 Endring på Børsometer** (`boersometer_endring`, 382–386, 41 ord).
  - Gammel: «Endring: endringen i sluttkursen fra forrige dag med kurs, eller
    for perioden du har valgt, justert for utbytte og splitt. Snitt i raden for
    bransjen er snittet av endringen for aksjene i bransjen som har kurs, og de
    teller like mye.»
  - Ny (30 ord): «Endring: endringen i sluttkursen fra forrige dag med kurs,
    eller for perioden du har valgt, justert for utbytte og splitt. Snitt er
    snittet for aksjene i bransjen som har kurs.»
  - Tas ut: «og de teller like mye», som står ordrett i `docs/hjelp.md` under
    Børsometer.
- *Svar 12.12 kl. 19:25 (gruppen, rådet anbefalte alle):* S1 ny tekst, og
  setningen om prikken står i `docs/hjelp.md`. S2: «Sammenlign siste
  børsdag med: øverst i hver rad står siste børsdag. Velger du en periode
  eller en dag, står en linje under med sluttkursen den dagen, endringen
  derfra til siste børsdag og signalet som er lagret. 3 av 3 gjelder siste
  børsdag.» S3: «Trykk på et navn for å se sjekkene, tallene bak og
  kursgrafen. «Selskap» sorterer A til Å, og et nytt trykk Å til A. Stjernen
  legger aksjen i Min liste, og et nytt trykk tar den ut.» S4: «Periodene:
  den første knappen viser siste børsdag, og de andre endringen fra første
  kurs i perioden til siste børsdag. En dag du velger i datofeltet, vises med
  en gang, med signalet som er lagret for den. Søylene følger valget.» S5 ny
  tekst, med «, og de teller like mye» på slutten. S6 står som før. Bygget
  med en test for ordlyden (`TestAK47Steg3Innledningene`).
- **S6 Disse foreslås stående**, fordi de sier noe viktig: `signalet_forklart`
  (50 ord, hva KI-teksten fikk og merket «Laget av KI»),
  `boersdagen_kort_fortalt` (50 ord, det samme for oversikten), `historikken`
  (52 ord, kortet alt i AK33), `soeylene` (43 ord, fargene og indekslinja) og
  `kallene_lista` (42 ord, hvor kallene går). `dine_egne_aksjer` og
  `foelg_en_aksje` endres i steg 1.

### Fra gjennomgangen 13.12: tekstene til gruppen

Ingen av disse er endret, og de venter på svar.

- **AKF3 (lav), «Trykk på en dag …» i hjelpen til historikken.** I
  `be6514c1` (AK33, høyst 50 ord) ble setningen i `hjelpetekster.py`
  kortet. Gammel: «Trykk på en dag med kurs for å se hele siden for den
  dagen.» Ny: «Trykk på en dag med kurs for å se dagen.» Ingressen over
  kalenderen i `aksje.html` har fortsatt «… for å se hele siden for dagen.»
- **BL11 (lav), grunnene uten KI-tekst** (`src/ki_visning.py`). Kommentaren
  sier «som på aksjesiden», men ordene er ulike:
  - aksjesiden: «Ingen KI-tekst for denne dagen: teksten sa mer enn
    regelen, og ble ikke vist.» og «Ingen KI-tekst for denne dagen:
    vurderingen er skrevet på nytt etter at teksten ble laget.»
  - «Børsdagen kort fortalt»: «Dagen er uten KI-tekst: teksten sa mer enn
    grunnlaget, og ble ikke vist.» og «Dagen er uten KI-tekst: grunnlaget
    er endret etter at teksten ble laget.»
  Vinduet foreslår ordene fra aksjesiden begge steder.
- **BL14 (lav), kallene som er igjen.** «Følg en aksje»
  (`src/templates/folg.html`) sier etter svaret 12.12 kl. 19:12 «… er
  igjen til nye forsøk og til å måle omsetningen for andre aksjer».
  Hjelpen «Følg flere aksjer» i Min liste (`src/templates/index.html`)
  sier fortsatt «… kall igjen til et nytt forsøk hvis noe feiler, og med
  ‹N› aksjer er ‹M› igjen.» Vinduet foreslår ordlyden fra 19:12 begge
  steder.
- **Merknad fra delen for én dag i bildet, ingen endring:** hjelpeteksten
  `sammenlign_med` i `hjelpetekster.py` sier «⟦3 av 3⟧ gjelder siste
  børsdag.» Vakta i AK17 fanger den ikke, fordi den hverken nevner rammen
  eller streken. I Min liste er raden øverst siste børsdag, så setningen
  er sann der.

### Nye tekster siden 13.12 kl. 01:45

- `aksje.html`, raden for «i ettertid» (svaret kl. 11:30, gruppens): se
  steg 18 over.
- `docs/hjelp.md`, «Hva sa appen om en aksje tidligere?» (**våre ord**):
  «Kursene ble ikke hentet den kvelden fordi det var før appen begynte å
  hente, før aksjen kom med i lista, eller en kveld uten henting.»
- `README.md` 15 og 114 (svaret kl. 11:30): se AK44 under.
- `docs/hjelp.md`, notatkortet (BL9, **våre ord**): ««Angre» virker bare
  til appen startes på nytt.»
- Kvitteringen og knappen (BL10, **våre ord**): «Linja fra torsdag 01.10,
  «Eksempel: kursen falt mer …», er slettet.» og aria-label «Slett linja
  fra torsdag 01.10, «Eksempel: kursen falt mer …»». Før sto bare dagen.
- Linja ved knappene (BL13): «Lagre og følg med» i «» i stedet for “”.
- `docs/hjelp.md` 178 (AK17, delt i to med de samme ordene): «Den første
  viser 6 måneder fram til siste børsdag. Dagen grafen viser, er en strek
  med datoen i en svart lapp øverst.» Før var det én setning med «, og
  dagen grafen viser, …».

### Tekstene fra demodelen (AK26–AK29, flettet i `73db3acc`)

- `src/static/investorsider/bobler.json` 650, slagordet til en av de nye
  demoaksjene (**forslag**): «Først inn, først ut. Også i kassa.»
- `src/templates/investorside.html` 24 (**egne**): lenken «Tilbake til Følg
  en aksje» på sidene for aksjer som ikke er i oversikten.
- `docs/hjelp.md` 294 (**forslag**): «Alle demoaksjene har en slik side, og
  16 av dem har også en tegning laget av KI.»
- `docs/installasjon.md` 71 (**forslag**): «16 av sidene har en tegning
  laget av KI.»

### Tekstene fra én dag i bildet (AK12 og AK13, flettet i `d6c2ecbe`)

- T4, merket i ruta i `src/templates/boersometer.html`, og T6, gul for
  siste børsdag i `src/templates/index.html`, er tatt bort. Ingen ny tekst
  står i stedet.
- Kommentarene i `boersometer.py`, `boersometer.html`, `index.html`,
  `markedsoversikt.py`, `hovedindeks.py` og `app.py` er rettet med koden
  (**egne**).
- AK15–AK18 er ikke flettet ennå. Tekstene T1–T3, T5 og T7–T15 står derfor
  ikke her.
  *Rettet 2026-12-14 (gjennomgangen 14.12, AKF9):* AK15–AK18 er flettet inn
  i `948fc3bc`. Tekstene står i tabellen «Tekstene som endres», med linja
  ført der.

### Tekstene fra omvisningen (AK24, AK25, AK38–AK41, AK43, flettet i `fd5575fe`)

Linjene er i `src/omvisning.py` på grenen etter fletten. De gamle linjene er
fra `dd86504e`. `{vindu}` og `{utslag}` er tallene fra parameterne, som før.

- **Steg 15, AK38 (gruppens svar 12.12 kl. 14:08 på spørsmål 27).** Ordene
  er fra svaret. Stor forbokstav er vår (**forslag**).
  - 832–833. Gammel (816–817): «kursen», «hovedindeksen». Ny: «Kursen»,
    «Hovedindeksen».
  - 836. Gammel (820): «Trend: snittet de siste {vindu} børsdagene. Kursen
    langt over eller under gir utslag». Ny: «Trend: snittet de siste
    {vindu} børsdagene».
  - 841. Gammel (825): «Bevegelse: lyst bånd, vanlig sving. Kursen utenfor
    båndet gir utslag». Ny: «Bevegelse: lyst bånd, vanlig sving».
  - 846. Gammel (830): «Interesse: gul strek i volumet. Søyle over streken
    gir utslag». Ny: «Interesse: gul strek i volumet».
  - Det som er tatt ut, «… gir utslag», står i «Mer om grafen».
- **Steg 16, AK38 (samme svar):**
  - 868 er ny: overlinja «Dager med {utslag}:».
  - 870–872. Gammel (852–854): «positiv: en dag som skilte seg ut,
    {utslag}», «negativ» og «blandet». Ny: «Positiv», «Negativ» og
    «Blandet», og hver står bare når grafen har en slik dag.
  - 874 er ny: «Regnet i ettertid», bare når grafen har en slik dag.
  - 877. Gammel (859): «justeringsdag: kursen er justert den dagen». Ny:
    «Justeringsdag: kursen er justert».
- **Boksen i steg 15 og 16 (ønsket 12.12 kl. 18:21):**
  - Fra 640 px står boksen nede til høyre, smal og lav, og siden ruller
    slik at kurslinja står over boksen.
  - Under 640 px står den øverst, som før.
  - Ingen tekst er endret.
- **AK39, steg 10:** tre rader i stedet for tre kort, i den smale boksen.
  Ingen tekst er endret.
- **AK40, steg 20:** slagordet, KI-merket og linja om at selskapet er
  oppdiktet står synlige og fri av boksen. Ingen tekst er endret.
- **AK41, steg 9:** ringen tar også med linja om Min liste. Ingen tekst er
  endret.
- **AK43 a, steg 19 (svaret 12.12 kl. 16:30):** lenken står i kolonnen til
  venstre (977), med samme tekst.
- **AK24, AK25 og AK43 ellers:** utseendet, ringene og x-en. Ingen tekst er
  endret.
- **«Mer om grafen», `src/templates/aksje.html` 412 (AK38, `208e262e`,
  gruppens svar kl. 14:08):** ny rad «{n} av {n}: alle tre slo ut», bare når
  grafen har en slik dag. Vakta i `tests/test_hjelpetekster.py`
  (`ALLE_TRE_ETTER_MERKET`) godtar nå kolon etter merket,
  `\b3 av 3:? alle tre slo ut\b` (`a31abd30`).
- **Omvisningsdelens egne valg (egne):**
  - «Lukk» står til høyre, og «Neste» har `min-width` (AK43 c,
    `e35c4c29`);
  - klassen `omvisning-rad-bred`;
  - `KURSLINJA` er synlig i steg 15 og 16, fri av boksen;
  - unntakene i AK25 per side og bredde, med grunn;
  - rullingen i `40a20bda`: står den nederste lille ringen under vinduet,
    ruller siden lenger, men aldri forbi det ringede øverst.
- **Bildene:** omvisningsdelen tar bildene før og etter for AK38, AK39, AK40
  og AK43 etter kl. 23:50. De legges i jobbmappa `tmp/bilder-8-44/`, ikke i
  repoet.

### Tekstene fra AK44–AK48 (tilleggene 12.12 kl. 17:55–19:25)

Merket står ved hver: **gruppens** (ordene fra svaret), **forslag** (våre ord,
til gruppen) eller **egne** (bare ordene i koden, uten nytt innhold).
Linjene er på grenen etter fletten av én dag i bildet (`d6c2ecbe`).

- **AK44, gruppens innhold, våre ord (forslag):** De to linjene i README-en
  ble tatt ut igjen i `84f19071`, fordi testene for README-en låser teksten.
  *Svar 13.12 kl. 11:30 (gruppen, rådet anbefalte det):* de rettes i 8.44,
  med testene som låser dem (regel 19). Det er gjort i `b6f5c5e2`.
  - `README.md` 15. Gammel: «Første gang åpner omvisningen seg selv, og du
    finner den igjen under «Omvisning» øverst.» Ny: «De tre første gangene
    åpner omvisningen seg selv, til du lukker den, og du finner den igjen
    under «Omvisning» øverst.»
  - `README.md` 114. Gammel: «- «Omvisning», som går gjennom oversikten og
    de andre sidene, og starter av seg selv første gang». Ny: «- «Omvisning»,
    som går gjennom oversikten og de andre sidene, og starter av seg selv de
    tre første gangene». **Endret fra forslaget:** uten «, til du lukker
    den», fordi `test_docker.py::TestReadmeDemoenAnbefales` tillater høyst
    20 ord i et punkt under «Ekstra, ferdig», og med det ble det 22. Testen
    er ikke gjort mildere.
  - Testene som fulgte: `TIL_FAGLAERER_AVSNITTENE` i `test_docker.py`,
    avtrykket av punktet i `PUNKTENE` i `test_readme_runden_9_32.py`
    (`1c9dff523b3f0487` ble `c2d21b11ab728df9`) og
    `test_hovedflyten_staar_ute_og_demoen_viser_til_omvisningen` fra 8.26.
  - `docs/hjelp.md` 222. Gammel: «Første gang oversikten åpnes i
    nettleseren, starter omvisningen av seg selv, og at den har gjort det,
    huskes i nettleseren, ikke i appen; …» Ny: «De tre første gangene
    oversikten åpnes i nettleseren, starter omvisningen av seg selv, til du
    lukker den eller går til siste steg. Demoen og den ekte versjonen teller
    hver for seg. Det huskes i nettleseren, ikke i appen; …»
- **AK45, gruppens:** `src/templates/_egne.html` 70, bare i demoen: «✓
  Slik kommer du i gang i den ekte versjonen. Demoen trenger ingen nøkkel.»
  Gammel, i kort 2 (`_egne.html` 95 på main): «✓ Demoen trenger ingen
  nøkkel.», som er tatt bort.
- **AK46, gruppens:** `src/hjelpetekster.py` 1067 (`ny_paa_boersen_folg`):
  «En aksje som er ny på børsen, får signal først når den har 51 børsdager
  med kurser. En aksje som tas av børsen, får ingen nye kurser og blir
  stående med siste dag.» Den samme setningen står i `docs/hjelp.md` under
  «Følg en aksje».
- **AK47 steg 1 (forslag, med navnene fra siden):**
  - `foelg_en_aksje` (1006). Gammel: «Under 32 MNOK om dagen merkes
    «Utenfor målingen».» Ny: «Aksjene i «10–32 MNOK» og «Under 10 MNOK» merkes
    «Utenfor målingen».» Uten «(kan følges)», så grensen på 50 ord fra 8.43
    holder.
  - `ikke_maalt_folg` (1049). Gammel: «En aksje som ikke er målt ennå, merkes
    «Utenfor målingen» når den følges.» Ny: «En aksje i «Ikke målt ennå»
    merkes «Utenfor målingen» når den følges, til omsetningen er målt.»
  - `ikke_maalt_egne` (993), ny i vinduet ved «Dine egne aksjer»: «En aksje
    som ikke er målt ennå, merkes også «Utenfor målingen», til omsetningen
    er målt.» `dine_egne_aksjer` står som før, fordi den har 48 ord og
    grensen er 50.
  - `docs/hjelp.md`: «Hjelpen bak «?» sier også «Nivåene under 32 MNOK sier
    bare hvor mye aksjen omsettes.» og «Aksjene i «10–32 MNOK» og «Under 10
    MNOK» merkes «Utenfor målingen».»»
- **AK47 steg 2 (gruppens):**
  - `hovedindeksnavnet` (i begge): «OSEBX er hovedindeksen på Oslo Børs.»
    `hovedindeksnavnet_demo` (445), bare i demoen: «I demoen heter den
    oppdiktede indeksen DEMIX.» Før sto begge setningene i én tekst i begge
    versjonene.
  - `neste_henting`: «Demoen henter ikke.» er tatt ut og står i
    `neste_henting_demo` (589), bare i demoen.
  - `boerslista` (1086). Gammel: «Nye aksjer kommer med når lista leses på
    nytt.» Ny: «Lista leses ikke på nytt av seg selv, så nyere aksjer er ikke
    med.»
  - `bytt_noekkel_docker` (944). Gammel: «… fordi den aldri rører den.» Ny:
    «… fordi appen aldri viser eller lagrer nøkkelen på siden.»
- **AK47 steg 3 (gruppens, svaret kl. 19:25):** S1–S5 over, nå i
  `src/hjelpetekster.py` 770 (`sjekkene`), 842 (`sammenlign_med`), 332
  (`selskap`), 823 (`perioden_oversikten`) og 396 (`boersometer_endring`).
  Linjetallene i spørsmålene over er fra før svaret. Setningen
  om prikken i `docs/hjelp.md`: «På aksjesiden er «Målt mot» tallet sjekken
  ble avgjort av, med prikken mot feltet der sjekken gir 0.» (forslag).
- **AK48 (gruppens):** `src/templates/folg.html` 70–73. Gammel: «Med denne
  bruker neste henting 17, og 3 er igjen til nye forsøk.» Ny: «… og 3 er
  igjen til nye forsøk og til å måle omsetningen for andre aksjer.» Med 1:
  «… og 1 er igjen til et nytt forsøk og til å måle omsetningen for andre
  aksjer.» Med 0: «Med denne bruker neste henting 20.»
- **AK33, egne:** `historikken`: «fra kursene» er tatt ut av ««i ettertid»
  er regnet senere fra kursene», så hjelpen har høyst 50 ord også med
  ordene i merket «3 av 3», som testen fra 8.26 teller.

### Bygget etter gjennomgangen 13.12 (svarene kl. 12:38, 13:02 og 13:25)

Bygget av en agent på grenen fra `50163395`, kl. 19:24–19:43 etter
`git log` (de tidligere commitene i lista har ingen klokkeslett her).
Ingen pytest, nettlesertest eller demo er kjørt, fordi brukertest 3 gikk på
PC-en (låsen sa «brukertest 3 pågår»). Testene som skal feile først, er
skrevet i egne commiter før rettingen. Den røde kjøringen tas når pytest er
tillatt igjen: testcommiten sjekkes ut, bare den testen kjøres, og utfallet
føres her.

**Commitene:**

- `948fc3bc` fletter `origin/story-8-44-en-dag` (`129d0525`, AK16–AK18).
  Avtrykkene er regnet ut på nytt.
- AK33, tekst F (svaret kl. 12:38): `7b45cc62` testene, `a34b32ba` raden og
  hjelpen, `a35eb7d2` nettlesertesten for én linje ved 1366 px.
- Steg 18, den lille ringen: `1338a255` testen, `193665c7` rettingen i
  `luften()` (tekst rundt det ringede slås ikke sammen med det).
- H1: `1a64c947` testene, `2c9a124d` rettingen. H2: `a6507f46`, `b084a429`.
  M1: `2ff682b1`, `6606de60`. M2: `8e632643`, `52503fca`.
- M3 `1eea0942`, M4 `8e01d28f` og M5 `cdcc1ad8` er bare tester for kode som
  finnes, så de ble ikke røde; de prøves med mutanter (under).
- M6: `7d4c4544`, `prd.md` og en datert linje i endringsloggen.
- De lave: BL12 og ECH8 `5196eea7` og `ef77ea80`; AKF9 `d6bdc60f` og
  `cdf4a3c3`; ECH6 `56b43a20` og `b79e1223`; ECH7 `17fadb9d` og `b95c288f`;
  BL7 `35a3127c`; TH8 `2b4c8304`; TH11 `ad99ce89`.

**Røde kjøringer som venter (testcommiten, så testen):**

| Funn | Testcommit | Testen |
|---|---|---|
| AK33 F | `7b45cc62` | `test_dag_for_dag_8_42.py` (ETTERTID), `test_funnene_8_44.py::TestAK33IEttertid` |
| Steg 18 | `1338a255` | `test_funnene_8_44_omvisning_nettleser.py::test_steg_18_den_lille_ringen_tar_bare_maaned_samlet` |
| H1 | `1a64c947` | `test_funnene_8_44.py::TestH1AksjenErTattUt` |
| H2 | `a6507f46` | `test_funnene_8_44.py::TestH2ToSlettingerIPanelet` |
| M1 | `2ff682b1` | `test_funnene_8_44.py::TestM1EnAnnenAksjeIPanelet` |
| M2 | `8e632643` | `test_en_dag_8_44.py::TestM2RadenFraForrigeBoersdag` |
| BL12, ECH8 | `5196eea7` | `test_funnene_8_44_omvisning.py` (steg 16) |
| AKF9 | `d6bdc60f` | `test_periodevalget_min_liste_boersometer.py::...::test_fargen_i_linja_under` |
| ECH6 | `56b43a20` | `test_omvisningen_8_37c_nettleser_svarene.py::test_ech6_tilbake_til_oversikten_midt_i_omvisningen` |
| ECH7 | `17fadb9d` | `test_omvisningen_8_37c_nettleser_svarene.py::test_ech7_uten_lagring_aapner_den_seg_ikke_selv` |

Mutantene, uten commit: M3 med `O.vistNoekkel("demo")` for begge
versjonene, M4 med `avslutt()` i stedet for `lukket()` ved Esc, og M5 med
mutantene fra TH4. AK33 F måles ved 1366 px i `a35eb7d2`; står F ikke på én
linje, brukes D (svaret kl. 12:38). TH8 (lista `UTEN_STEG`) og TH11 er lest
fra koden og ikke kjørt.

**Nye tekster, ordrett, med før og etter:**

- `src/templates/aksje.html`, raden for «i ettertid» (tekst F, gruppens
  ord kl. 12:38). Før: «Stiplet ramme og «i ettertid»: kursene ble ikke
  hentet den kvelden, så appen skrev ingen vurdering da. Signalet er regnet
  senere fra kursene, med regelen slik den er nå. Slike dager har ingen
  KI-tekst.» Etter: «Stiplet ramme og «i ettertid»: appen skrev ingen
  vurdering den kvelden, så signalet er regnet senere fra kursene. Ingen
  KI-tekst.» D, hvis F ikke står på én linje: «Stiplet ramme og «i
  ettertid»: signalet for dagen ble regnet ut senere fra kursene, ikke samme
  kveld. Slike dager har ingen KI-tekst.»
- `docs/hjelp.md`, «Hva sa appen om en aksje tidligere?» (svaret kl. 12:38:
  «Med regelen slik den er nå» står i hjelpen; plasseringen er agentens).
  Før: «… får signalet regnet i ettertid ved neste henting, av kursene til
  og med dagen, når aksjen har minst 51 kursdager til og med dagen.» Etter:
  «… av kursene til og med dagen og med regelen slik den er nå, når aksjen
  har minst 51 kursdager til og med dagen.»
- H1 (godkjent kl. 13:02): «Linja kunne ikke settes tilbake.» Ny, ingen
  tekst før.
- `prd.md` (M6, **våre ord**, ikke på sidene): FR-109 «De tre første
  gangene. De tre første gangene oversikten åpnes uten valg, starter
  omvisningen av seg selv, til brukeren trykker «Lukk» eller Esc eller
  kommer til siste steg. Gangene telles hver for seg i demoen og i den ekte
  versjonen og huskes i nettleseren.» (før: «Første gang. Første gang
  oversikten åpnes, starter omvisningen av seg selv. At den har gjort det,
  huskes i nettleseren.»). FR-111: «og er dagen radens egen dag, står «–».
  Er dagen forrige børsdag, og har alle radene siste børsdag, sier linja …»
  (før: «og er dagen forrige børsdag, sier linja …»). FR-112, FR-208 og
  FR-607 står i `7d4c4544` og i den daterte linja nederst i
  endringsloggen.
- `designregler.md` §3 (BL7, **våre ord**, ikke på sidene): Rettet-linja
  13.12 om at rammen, ringen og streken følger dagen siden viser (AK12–AK14).
- BL12, ECH8, AKF9, ECH6, ECH7, TH8 og TH11 har ingen ny tekst.

**Avvik:**

- **AKF4 (lav):** luften rundt en ring kan gå ned til 0 px. `luften()` i
  `src/static/hjelp.js` (fra `27d7853d`) gir hver side det som er ledig opp
  til nærmeste hindring, minus 1 px, høyst `O.LUFT` (8 px), så en ring tett
  inntil noe annet står helt inntil det ringede. Det er valgt for at ingen
  ring skal krysse noe (AK25), og føres som avvik.
- **M2:** FR-111 i `prd.md` er rettet med «–» for radens egen dag og
  setningen bare når alle radene har siste børsdag, i samme commit som M6.
- **H1:** i tillegg til at knappen er skjult, avviser webserveren «Slett
  linja» for en aksje som er tatt ut.
- **M3–M5** har ingen rød kjøring, fordi koden fantes; mutantene står over.
- **AKF7 (gjennomgangen 14.12):** H1 er tolket smalere enn «der «Legg til»
  er skjult»: «Slett linja» skjules bare når aksjen er tatt ut
  (`kan_slette_linjer = post.ut is None`), ikke der «Legg til» er skjult av
  en annen grunn, som når dagen ikke kan få en linje.

**AKF5 (lav): de fem unntakene i testen for AK25** (`UNNTAK` i
`tests/test_funnene_8_44_omvisning_nettleser.py`). Testen feiler hvis et
unntak ikke trengs lenger på siden og bredden det står for.

1. Steg 6, `button.stjerneknapp.merket`, oversikten ved 390 px: ★ står
   øverst i cellen med navnet, inntil kanten, og ringes med navnet.
2. Steg 7, `th`, oversikten ved 1280 og 1920 px: overskriften over gruppen
   går over alle kolonnene, så ringen om to kolonner krysser den.
3. Steg 26, «3 av 3 ·», Min liste ved 390 px: linja under ★ står nederst i
   kortet.
4. Steg 26, «↔ Blandet», Min liste ved 390 px: samme grunn som 3.
5. Steg 29, `th.valg`, «Følg en aksje» ved 390 px: tabellen går helt ut til
   kanten av vinduet.

AKF3, BL11 og BL14 står under «Fra gjennomgangen 13.12: tekstene til
gruppen», og BL6 og TH12 under «Videre arbeid». De er ikke endret.

### Gjennomgangen 14.12 (fire roller, `c11b55ce..6f7dec16`)

Triagen og rapportene er fra vinduet (14.12 kl. 00:15). De lave er bygget
som foreslått (stående regel 08.12 kl. 21:43) på grenen fra `09f6d6b0`,
hver med en test som feiler først der det er en ny oppførsel. De åpne er
ikke bygget (regel 25), og de lave som trenger ny tekst, står som forslag
under. Ingen ny tekst er lagt på sidene eller i `docs/`.

| ID | Grad | Status |
|---|---|---|
| BL1 | høy | åpen, forslag under |
| BL2 = AKF4 = TH1 (ECH2) | middels | åpen, forslag under |
| BL3 | middels | åpen, ny tekst, forslag under |
| BL4 = ECH1 | lav | bygget: `c4867f58` test, `1228e15c` |
| BL5 | lav | ny tekst, forslag under |
| BL6 | lav | bygget (400, ingen ny tekst): `39e480b3` test, `293ca5c8` |
| ECH3 | lav | bygget: `f5725810` test, `c5cf3bc8` |
| ECH4 | lav | ny tekst, forslag under |
| ECH5 | lav | bygget: `77e28855` test, `42da8cc4` |
| ECH6 | lav | bygget (open på `<details>`, ingen ny tekst): `af8cc7fb` test, `9a936bb0` |
| ECH7 | lav | bygget (nøkkel per versjon): `e0a92047` test, `d8cc1b10` |
| ECH8 | lav | bygget (steg 16 hoppes over): `cc639539` test, `7f7b5d68` |
| ECH9 | lav | bygget: `af78f43a` test, `9806962e` |
| AKF1 | middels | åpen, til gruppen |
| AKF2 | middels | åpen, til gruppen |
| AKF3 | middels | åpen, til gruppen |
| AKF5 | middels | åpen, ny tekst, forslag under |
| AKF6 | middels (vilkår) | kjørt 13.12 kl. 23:53–23:56 og hele settet (se «Kjøringene») |
| AKF7 | lav | ført under «Avvik» over |
| AKF8 | lav | ny tekst, forslag under (som BL3, BL5 og H1) |
| AKF9 | lav | ført: datert linje ved T7–T9, ved AK15–AK18 og ved T1–T21 |
| AKF10 | lav | bygget: `b754203a` |
| AKF11 | lav | bygget: `8ed08761` |
| AKF12 | lav | bygget: `9392fb17` |
| TH2 | lav | bygget, bare test: `94a437ef` |
| TH3 | lav | bygget, bare test: `2b9adbc3` |
| TH4 | lav | bygget, bare test: `2f0db914` |
| TH5 | lav | bygget, bare test: `cf03e216` |
| TH6 | lav | bygget, bare test: `e51d1927` |
| TH7 | lav | bygget, bare test: `adfdb372` |
| TH8 | lav–middels, ført som middels | åpen, forslag under |
| TH9 | lav | bygget, bare test: `5fb70f15` |
| Annet (BL) | – | `stil.css`, `tr.sammenligning td.opp` og `td.ned` er død CSS etter AKF9; ikke tatt bort |

Testene som bare er tester (TH2–TH7, TH9), består på koden som fantes. De
prøves med en mutant hver under låsen.

**Forslag til retting for de åpne funnene (ikke bygget):**

- **BL1 (høy):** `samme_endring` i `src/app.py` (linje 1621 på grenen) leser
  `rad.under` for hver rad i `viste_rader`. Med sortering er `viste_rader`
  den sorterte lista, som kan ha en `RadUtenData` (en aksje som venter, eller
  uten kurs) uten `under`, og siden gir 500 når forrige børsdag er valgt i
  «Sammenlign med». *Forslag:* `getattr(rad, "under", None) is not None` i
  stedet for `rad.under is not None`, med en test: Min liste sortert, en
  aksje som venter på henting, og forrige børsdag i «Sammenlign med», som
  svarer 200 og har linja over tabellen bare når den gjelder.
- **BL2 = AKF4 = TH1 (middels):** når kortet er slettet etter «Slett linja»,
  gir «Angre» ingen melding, fordi kvitteringen bare står i kortet.
  *Forslag:* den godkjente teksten «Linja kunne ikke settes tilbake.» står i
  en kvittering over «Mine notater» når kortet er borte, med en test.
  *Alternativ:* H1 gjelder bare en aksje som er tatt ut, og det føres som
  avvik.
- **BL3 (middels), ny tekst:** `docs/hjelp.md` 222. Gammel: «Det huskes i
  nettleseren, ikke i appen; er lagringen i nettleseren slått av, starter den
  igjen neste gang.» *Forslag:* «Det huskes i nettleseren, ikke i appen. Er
  lagringen i nettleseren slått av, starter den ikke av seg selv, og har den
  vært i gang i en fane, starter den ikke av seg selv igjen der.»
- **AKF1 (middels):** `docs/hjelp.md` 174 har en setning gruppen ikke har
  godkjent ordrett: «En aksje som skilte seg ut den dagen, eller ved en
  periode den siste dagen, har gul strek til venstre, lys gul ved 2 av 3 og
  sterk gul ved 3 av 3.» (og fem kortere setninger, se rapporten). Venter på
  svar.
- **AKF2 (middels):** de nye ordene i FR-101, FR-105 og FR-106 i `prd.md` fra
  `129d0525`, og linjene i endringsloggen om dem. Venter på svar.
- **AKF3 (middels):** `docs/hjelp.md` 182 «Kursene ble ikke hentet den
  kvelden fordi det var før appen begynte å hente, før aksjen kom med i
  lista, eller en kveld uten henting.» og 234 ««Angre» virker bare til appen
  startes på nytt.» Ordlyden er ikke bekreftet. Venter på svar.
- **AKF5 (middels), ny tekst:** FR-208 i `prd.md` har ikke linja fra AK7.
  *Forslag:* «Rett under knappene for et nytt notat står ««Lagre og følg med»
  lagrer notatet og legger aksjen i Min liste ★.», bare der knappen «Lagre og
  følg med» står.»
- **TH8 (middels):** `rolig()` og `_rull_til` går stille videre når tiden er
  ute, og `rolig()` kan vente kortere enn de faste tidene før. *Forslag:*
  `rolig()` gir `false` ved tidsavbrudd, og skriptet skriver feilen «ikke
  rolig» i målingen, så testen feiler; det samme i `_rull_til`.

**Forslag til ny tekst for de lave (ikke bygget, vises kl. 07):**

- **BL5:** `docs/hjelp.md` 178. Gammel: «Velger du forrige børsdag, er det
  den samme endringen som siste børsdag, og linja over tabellen sier det.»
  *Forslag:* «Velger du forrige børsdag, og har alle radene siste børsdag,
  er det den samme endringen som siste børsdag, og linja over tabellen sier
  det.» (følger M2).
- **ECH4:** «Angre» etter en omstart, eller fra en gammel side for en aksje
  som er tatt ut, gir ingen melding. *Forslag:* den godkjente teksten «Linja
  kunne ikke settes tilbake.» også når nøkkelen ikke er kjent og ikke
  nettopp er angret.
- **AKF8:** hjelpen og README-en følger M2, H1, ECH6 og ECH7 med BL3 og BL5
  over, og for H1 i `docs/hjelp.md` 242, etter «… eller legge til en
  linje.»: *Forslag:* «Du kan heller ikke slette en linje.»

## Videre arbeid

- **BL6 (lav):** aksjesiden merker bare 3 av 3 en tidligere dag (funnet
  fra gjennomgangen 13.12, ikke slått opp her).
- **TH12 og AKF7:** bildene av sidene tas i bilderunden etter flettingen.
- **KI-rettingen fra planen** er videre arbeid, fordi 8.44 ikke ble flettet
  før kl. 12 13.12 (gruppens svar 13.12 kl. 11:30, rådet anbefalte det).
  Planen var at den skulle gjøres søndag hvis 8.42, 8.43 og 8.44 var
  flettet innen kl. 12. Det er ført i `docs/innlevering.md` på main.
- **AK35, stjernen som lar siden stå der den sto** (beskjeden 11.12 kl.
  21:16, middels). Tatt ut av 8.44 etter gruppens svar 13.12 kl. 11:30
  (rådet anbefalte det). Koden i `src/static/hjelp.js`, testen
  `test_stjernen_lar_siden_staa` og unntaket i `test_notatpanel_8_27.py` er
  fjernet, og stjernen er som på main. Det som er prøvd:
  - `ca5e2cc1`: skriptet husker i sessionStorage hvor raden sto, og ruller
    tilbake etter svaret. `e69fe99f`: raden under når raden er øverst.
  - `3e266eeb`: plassen rettes igjen etter 50, 150, 300 og 500 ms. CI ga
    fortsatt 2 av 8 feil.
  - `c3ed9664`: testen venter på «load» og så 700 ms. Lokalt 2 av 8 feil.
    Tatt tilbake i `befdb07f`.
  - `ad212ffb`: svaret etter stjernen kommer uten ankeret. Tre kjøringer ga
    2, 3 og 1 av 8 feil, med siden øverst. Ankeret var ikke grunnen. Tatt
    tilbake i `87987f84`.
  - Uten commit, 13.12 kl. 01:26–01:28: testen venter på «load» før skjemaet
    sendes. Det ga 1 av 8 feil, med raden ved ankeret.
  Grunnen er ikke funnet. I CI og med `ad212ffb` sto raden øverst, som om
  skriptet ikke hadde rettet plassen. Detaljene står i «Til gruppen før
  flettingen» under steg 15.

## Det som ikke er slått opp

- **Instruksjonen til den planlagte oppgaven «Morgensjekk OSE Signal»** er
  ikke lest her. Den står ikke i repoet eller under `~/.claude/`; at den kjører
  i skyen, er fra vinduets oppslag (statusen kl. 18:51).
- **Kveldsloggen** i `data/logg/` er ikke lest. Formen på linjene er lest i
  `ki_tekst.py`, ikke i en logg. At alle 18 besto 10.12, og grunnen fra
  KI-loggen, er fra statusen kl. 17:59.
- **Basen og DB-kopiene** er ikke lest, og heller ikke hvor ofte grunnlaget for
  dagen ikke stemmer (spørsmål 10).
- **U158–U160** står ikke på `749c8778`; ordene er fra beskjeden kl. 17:50.
- **Svaret kl. 17:58** er ikke kommet inn i vinduet; de fire setningene er fra
  vinduets beskjed til denne agenten.
- **8.42 etter `d0674282`** og linja «Laget av KI» (punkt 1) er ikke sett.
  `origin/story-8-42-dag-for-dag-og-ordlista` står 37 commits bak.
- **Bildene:** hvilke bilder som når bunnen av siden, er ikke målt, og
  høydene er ikke målt.
- **Omvisningen:** bredden på merkene og knappene i boksen er ikke målt, og
  hvilke steg som har forklaringer på ulik x i dag, er ikke sett. Hvilket steg
  som ble hoppet over i «Steg 5 av 28», er ikke avgjort (statusen kl. 19:01).
- **Ringene** er ikke målt i en nettleser. At ringene dekker «★ = Min liste» og
  kanten på «Hovedindeksen», er gruppens funn; stegene (8 og 10) er lest av
  koden. Hvilke andre steg som har en ring over et element i dag, er ikke sett.
- **Appen er ikke kjørt**, og ingen tester er kjørt. Ordene i de nye
  hjelpetekstene er ikke telt mot grensene (60 ord i vinduet på Børsometer, 50
  i periodevinduet), og luften i hjelpen og plassen for merkene på linja er
  ikke målt.

*Lagt til 2026-12-11 (gruppens svar kl. 18:40, steg 2):* svaret kl. 17:58, som vinduet ikke fikk, sa at bunnteksten «Versjon 1 er ferdig.» fjernes helt. Det står også i beskjeden kl. 18:12, steg 1. 8.44 bygges etter at 8.43 er flettet, og bildene av «Følg en aksje» tas én gang etter 8.43 og 8.44.

*Lagt til 2026-12-11 (beskjeden kl. 20:10, gruppens svar etter rådets råd):* to tillegg om demoen og KI-visningen. Det er punkt 12 og 13 under «Det som er slått opp», AK26–AK30 og spørsmål 20 og 21. Gruppen sa: «svært viktig at demoen også får endringene og sjekkene».

*Lagt til 2026-12-11 (gruppens svar kl. 20:20):* spørsmål 18 er besvart med forslaget, med merker på 18 px. Spørsmål 8 og AK11 er besvart med «ingen setning og ingen kode», og en morgensjekk på PC-en er videre arbeid. Det erstatter svarene kl. 18:40 og 18:52.

*Lagt til 2026-12-11 (gruppens svar kl. 20:35):* spørsmål 21 er besvart. AK30 faller bort, og AK31 (én setning i `docs/hjelp.md` om ZIP-kopien) er lagt til. Demosjekken (AK26–AK29) står, og spørsmål 20 venter.

*Lagt til 2026-12-11 (gruppens svar kl. 20:33, rådet anbefalte det):* AK32 er lenken til siste børsdag etter setningen om KI-tekst i demoen. Den gjelder bare demoen, og testen skrives først.

*Lagt til 2026-12-11 (gruppens svar kl. 20:41):* spørsmål 20 er besvart. Alle 30 demoaksjene har investorside, 16 med tegning og 14 uten. Testen går gjennom alle (AK28 og AK29).

*Lagt til 2026-12-11 (beskjeden kl. 20:38, gruppens svar, rådet anbefalte det):* «i ettertid» og «Signalnett». Det er punkt 14 under «Det som er slått opp», AK33–AK34 og spørsmål 22–23. «Signalnett» er navnet på demoselskapet SGNT. «Signalet er det samme» stemmer ikke helt (spørsmål 23, middels).

*Lagt til 2026-12-11 (gruppens svar kl. 20:46):* spørsmål 22 og 23 er besvart. «Signalnett» endres ikke, og forklaringen over kalenderen har den korte setningen om regelen (AK33).

*Lagt til 2026-12-11 (beskjeden kl. 21:16, gruppens svar, rådet anbefalte det):* stjernen. Det er punkt 15, AK35 og spørsmål 24 og 25. Punkt 8 er rettet i punkt 15: stjernen sender til raden, og til `#aksjetoppen` bare når raden blir borte.

*Svar 13.12 kl. 12:38 (gruppen, rådet anbefalte det), ført av vinduet:* målingen kl. 12:04–12:06 viste at raden fra `d3cb6639` brytes over to linjer ved 1366 px (186 tegn), og at ringen rundt «Desember samlet» også går inn under boksen fordi sammenslåingen i AK25 (`27d7853d`) tar med teksten etter den. AK33-raden blir F: «Stiplet ramme og «i ettertid»: appen skrev ingen vurdering den kvelden, så signalet er regnet senere fra kursene. Ingen KI-tekst.» Står F ikke på én linje ved 1366 px i testen, brukes D, teksten fra før AK33. «Med regelen slik den er nå» og de tre grunnene står i `docs/hjelp.md`. Rettingen av ringen bygges med test: den lille ringen tar bare «‹Måned› samlet», som svaret 11.12 kl. 11:20 sier. Ikke bygget ennå (agentene stoppet kl. 12:1x–12:2x).

*Svar 13.12 kl. 13:02 (gruppen, rådet anbefalte alle), ført av vinduet:* alle forslagene fra gjennomgangen på `c11b55ce` er godtatt.
- **H1 (BL1, ECH3):** «Slett linja» skjules der «Legg til» er skjult. Feiler «Angre» likevel, vises «Linja kunne ikke settes tilbake.» (godkjent tekst).
- **H2 (ECH1):** `slettet=` tas bort i `_her()` som `lagret=`, med en test for to slettinger.
- **H3 (TH1, BL2–BL4):** de fem tekstene rettes med AK16–AK18, og vakta fanger dem.
- **M1–M6:** som foreslått, også AKF1: `prd.md` rettes der den står for FR-208, FR-109, FR-112 og FR-607.
- **M7 (AKF2):** 8.44 som én PR godtas som avvik.
- **De lave:** bygges som foreslått, hver med en test som feiler først.

Gir noe av dette en ny tekst gruppen ikke har sett ordrett, flettes ikke 8.44 i natt, og teksten legges fram kl. 07. Ikke bygget ennå.

*Svar 13.12 kl. 13:25 (gruppen, rådet anbefalte det), ført av vinduet:* de to setningene fra AK17 og AK18 i `docs/hjelp.md` er godkjent ordrett:
- linje 178: «Den første viser 6 måneder fram til siste børsdag. Dagen grafen viser, er en strek med datoen i en svart lapp øverst.»
- linje 182: «Styrken står for hver dag som i tabellen på oversikten: 3 av 3 i pillen med gul ring, fra terskelen, 2 av 3, i en hvit pille, og under terskelen, 1 og 0 av 3, som tekst.»

**Avvik (godtatt 13.12 kl. 13:25):** AK17 og AK18 står i én commit (`129d0525` på `story-8-44-en-dag`), ikke to som regel 8 sier. Agenten stoppet før den delte dem, og endringene i de samme testfilene lot seg ikke dele.

*Svar 13.12 kl. 19:59 (gruppen, rådet anbefalte begge), ført av vinduet:* de tre tekstene på `c8204263` er godkjent ordrett: setningen om «i ettertid» i `docs/hjelp.md`, rettingene i `prd.md` (FR-109, FR-111, FR-208, FR-607 og FR-112, `7d4c4544`) og Rettet-linja i `designregler.md` §3 (BL7). Avvikene H1 (serveren nekter også slettingen), AKF4 (luften kan gå ned til 0 px) og M3–M5 er godtatt. For M3–M5 er det et vilkår at mutantsjekkene fanger feilen. Gjør de ikke det, flettes ikke 8.44, og funnet står åpent.
