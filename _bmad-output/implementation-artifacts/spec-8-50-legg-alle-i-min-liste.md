---
title: 'Story 8.50: Legg alle i Min liste'
type: 'feature'
created: '2026-12-14'
updated: '2026-12-14T02:01'
status: 'draft'
route: 'dispatch'
baseline_commit: '9fda0501'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-14.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-36-hoppene.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-23-funnene-fra-brukertesten.md'
---

Skrevet 14.12 kl. 02:01 (`date`) på grenen `story-8-50-legg-alle-i-min-liste`,
som står på `9fda0501` (`origin/main`), i worktreen `G74-lund-osen-8-50`.
Grunnlaget er gruppens svar 14.12 kl. 01:53, steg 1 (rådet anbefalte det),
lagret ordrett i `docs/ai-prompts/2026-12-14.md` under «Kl. 01:53: tom Min
liste får en knapp», med sluttmarkøren og stegene 0–1. Vinduet valgte en egen
story, ikke 8.48, fordi det gir minst risiko (status kl. 01:52 i dagsfila).
Storyen flettes mandag med de andre.

De lave spørsmålene under bygges med forslaget, etter den stående regelen
08.12 kl. 21:43 (steg 0 i svaret: «Lave som foreslått»). Ingen er på middels
eller over.

## Storyen

Som **bruker med en tom Min liste** vil jeg kunne legge alle aksjene appen
følger, i Min liste med ett trykk, så jeg slipper å trykke på hver stjerne når
jeg vil følge med på alle.

## Svaret, steg 1

Ordrett fra svaret kl. 01:53:

> Stjernene er tomme fra start, som i dag. Når Min liste er tom, står: «Ingen
> aksjer i Min liste ennå. Trykk på stjernen ☆ foran et selskap for å legge det
> til, eller:» og knappen «Legg alle [N] i Min liste», der N er antallet aksjer
> appen følger, fra koden. Knappen setter stjerne på alle dem, uten API-kall, og
> lagres på maskinen som en vanlig stjerne. Virker uten skript (skjema med
> POST). Den vises bare når Min liste er tom. Test i demoen og den ekte
> versjonen. Liten egen story eller i 8.48, det som gir minst risiko;
> omvisningens steg om Min liste kan nevne knappen. Flettes mandag med de andre.

## Det som er slått opp

Slått opp 14.12 på `9fda0501`, før noe ble skrevet (regel 3). Linjenumrene
gjelder `9fda0501`.

### De to tekstene for tom Min liste

`src/templates/index.html` har to tekster, i hver sin visning:

- **Linje 232, siden Min liste (`/min-liste`, uten «Alle»).** Står i delen
  `{% if aktiv == "min_liste" %}`, inni `{% if rader %}`, når tabellen ikke
  vises (`not vist_tabell`), rett etter knappene «Alle / Min liste» og inni
  `<div id="aksjene-dine">`, som lukkes rett etter avsnittet (story 8.36).
  Teksten er «Ingen aksjer i Min liste ennå. Trykk på stjernen ☆ foran et
  selskap, under «Alle» her eller i markedsoversikten, for å legge det i Min
  liste.», med `class="tom-liste"` og `id="aksjene"`.
- **Linje 355, oversikten med «Min liste» over tabellen (`/?vis=min`).** Står
  når `bare_min and not vist_tabell` (gjennomgangen av 8.23, ECH2, VG4).
  Teksten er «Ingen aksjer i Min liste ennå. Stjernen foran et selskap under
  «Alle» legger aksjen i Min liste.», med `class="tom-min-liste"` og
  `id="aksjene"`.

Begge er Min liste uten merkede aksjer, så begge får gruppens tekst og knappen
(det samme sier statusen kl. 01:52 i dagsfila: «Begge får gruppens tekst»).
`id="aksjene"` er ankeret stjernen og lenkene sender til, og klassene brukes av
stilarket (`stil.css` 642, `p.tom-liste`) og testene (`test_funnene_8_2b.py`
213, `test_funnene_8_23.py` 479, `test_hoppene_8_36.py` 279 og 306), så id-en
og klassene står.

**Når tabellen er tom, men Min liste ikke er det.** `vist_tabell` er
`rader and (har_rader or ingen_skilte_seg_ut)` (`index.html` 168). I Min liste uten «Alle» er den usann bare når ingen merket
aksje har en rad. På oversikten med «Velg dag» (`annen_dag_valgt`) står ikke
aksjene som venter etter «Følg» i tabellen (`app.py` 1423–1424), så en Min
liste med bare en slik aksje gir avsnittet uten tabell, selv om lista ikke er
tom. Der står knappen ikke (spørsmål 5).

### Stjernen og lagringen

- `POST /min-liste/merk` (`app.py` 3149–3196): Origin-sjekken (kommer
  forespørselen med `Origin`, må den være denne siden, ellers 403), så
  `g.basefeil`, `g.tilkobling`, og `SqliteMinlistelager(g.tilkobling).merk()`.
  Svaret er 303 til `tilbake_etter_merking(request.form.get("tilbake"))`, som
  bare godtar `/` og `/min-liste` med kjente valg.
- `_RUTER_MED_BASE` (`app.py` 459) og `_SKRIVERE` (497–506): en rute må stå i
  begge for å få en tilkobling som kan skrive, også demobasen.
- `SqliteMinlistelager` (`lagring_sqlite.py` 897): `merk()` (934) er
  `INSERT … ON CONFLICT (symbol) DO NOTHING` i én transaksjon, etter
  `kontroller_symbol` mot `_symboler()` (943): aksjene med `ut IS NULL` og dem
  som venter etter «Følg».
- Tabellen `min_liste` (`0007_min_liste.sql`) har bare `symbol TEXT PRIMARY
  KEY NOT NULL`. To rader for samme aksje kan ikke finnes.
- Porten `Minlistelager` og `MinneMinlistelager` står i `src/minliste.py`.

Ingen ny migrasjon trengs: knappen skriver samme tabell som stjernen
(regel 22, tillegget 19.10).

### N: antallet aksjer appen følger

Kilden er `valg.Valglager.i_lista()` (`valg.py` 226): aksjene med `ut IS
NULL`, i rowid-rekkefølge. Det er samme tall som `egne.antall_naa`
(`app.py` 3336), som «Appen følger …» og «Start med dagens …» i `_egne.html`
(17, 107, 148) viser. I demoen er det 18, og i den ekte versjonen lista i
basen (15 fra start). Tallet vises med `tall(…, 'heltall')` fra
`tallformat.py` (regel 21), som `folg.html` 56 gjør for grensen.

Aksjene som venter etter «Følg», er ikke med i N, fordi appen ikke følger dem
før hentingen (spørsmål 2).

### Dobbeltklikk

`ON CONFLICT DO NOTHING` og primærnøkkelen gjør at et nytt trykk aldri gir to
rader. I tillegg skriver knappen bare når Min liste er tom, sjekket i samme
transaksjon som innsettingen (`BEGIN IMMEDIATE`), så et dobbeltklikk, eller et
trykk fra en side som sto åpen, ikke setter stjernen tilbake på en aksje som
er tatt ut av Min liste etterpå.

## Det som gjøres

### Fil for fil

- **`src/minliste.py`:** porten får `er_tom()` og `merk_alle(symboler) ->
  bool`, og `MinneMinlistelager` begge, med samme kontrakt.
- **`src/lagring_sqlite.py`:** `SqliteMinlistelager.er_tom()`: ingen av
  aksjene i `_symboler()` er merket. En rad for en aksje som er tatt ut, teller
  ikke, fordi den ikke vises. `merk_alle(symboler)`: kontrollerer hvert symbol
  som `merk()`, og i én transaksjon (`BEGIN IMMEDIATE`) skriver alle med `ON
  CONFLICT (symbol) DO NOTHING` bare når `er_tom()`. Gir `True` når noe ble
  skrevet.
- **`src/app.py`:**
  - Ny rute `POST /min-liste/legg-alle` (`legg_alle`), rett etter `merk()`,
    med samme Origin-sjekk, og i `_RUTER_MED_BASE` og `_SKRIVERE`. Den leser
    symbolene fra `Valglager.i_lista()` og kaller `merk_alle`. Svaret er 303
    til `tilbake_etter_merking(tilbake)` med `#aksjetoppen`, så overskriften
    «Aksjene», knappene og tabellen med stjernene står øverst.
  - `_tabellsiden` sender `min_liste_tom` (`minlista.er_tom()`) og
    `antall_foelger` (`len(valglager.i_lista())`) til malen.
- **`src/templates/index.html`:** en makro `tom_min_liste(klasse, fra_foer)`
  med gruppens tekst og skjemaet, brukt på linje 232 og 355. Når
  `min_liste_tom` og `antall_foelger` er sanne, står gruppens tekst og
  knappen. Ellers står teksten som før på hvert sted (spørsmål 5).
- **`src/static/stil.css`:** én regel for avstanden under skjemaet. Knappen
  bruker `.knapp.hoved`, som finnes.
- **`tests/test_docker.py`:** avtrykkene regnes ut på nytt i samme commit,
  med en «Var …»-linje, uten nye bilder (demoen starter med fem merket, så
  ingen av bildene viser en tom Min liste).
- **`docs/hjelp.md`:** et nytt avsnitt rett etter avsnittet om stjernen
  (linje 168), se «Til gruppen».
- **PRD-en:** FR-111 får setningen om knappen der teksten står, og en datert
  linje nederst i `prd-endringslogg.md` (regel 19, tillegget 12.11).

Skjemaet:

```html
<form class="legg-alle" method="post" action="/min-liste/legg-alle"><input type="hidden" name="tilbake" value="{{ tilbake }}"><button type="submit" class="knapp hoved">Legg alle {{ antall_foelger|tall('heltall') }} i Min liste</button></form>
```

### Akseptkriteriene

- **AK1.** Med Min liste tom står gruppens tekst ordrett og knappen «Legg alle
  N i Min liste» på `/min-liste` og `/?vis=min`, i demoen og den ekte
  versjonen. N er `len(Valglager.i_lista())`, 18 i demoen, og vises med
  `tall(…, 'heltall')`.
- **AK2.** Med minst én aksje i Min liste står verken teksten eller knappen,
  på noen side. Stjernene er tomme fra start i den ekte versjonen, som før.
- **AK3.** Et trykk (POST uten skript) gir 303 tilbake til samme side med
  `#aksjetoppen`, og alle N står i `min_liste`, med fylt stjerne. Ingen andre
  tabeller i basen er endret, og ingen nettverkskall er gjort.
- **AK4.** Et nytt trykk, som et dobbeltklikk, skriver ingenting: er Min liste
  ikke tom, er tabellen den samme før og etter, også når en aksje er tatt ut
  av Min liste mellom de to trykkene.
- **AK5.** Origin fra en annen side gir 403 og ingenting skrevet, som
  stjernen.
- **AK6.** Skjemaet står inni `#aksjene-dine` i Min liste, og delen lukkes
  riktig (som AK5 og AK6 i 8.36).
- **AK7.** Aksjene som venter etter «Følg», får ikke stjerne av knappen, og en
  slik aksje med stjerne gjør at Min liste ikke er tom.

## Testene

Ny fil `tests/test_legg_alle_8_50.py`, med fiksturene fra `test_min_liste.py`
og `test_demo.py` (demobasen kopiert til `demo_sti()`, og den ekte basen i
`tmp_path` fra `conftest.py`, aldri `data/db/ose.db`, regel 22). Testene
skrives først og committes før koden, så de kan kjøres røde mot `9fda0501`.

### Eldre tester som må endres

Ingen, etter det som er slått opp: `test_min_liste.py` 456–457 ser etter «Ingen
aksjer i Min liste ennå» og «Trykk på stjernen», som står i gruppens tekst.
`test_funnene_8_23.py` 479 ser etter `<p class="tom-min-liste"
id="aksjene">Ingen aksjer i Min liste ennå.`, og `test_hoppene_8_36.py` 280
etter et avsnitt `tom-liste` som begynner med «Ingen aksjer i Min liste
ennå.». Klassene og id-en står. Den røde og den grønne kjøringen viser om noe
er oversett.

## Kollisjoner

### Med 8.45 (`story-8-45-stjernen-paa-main`, ikke flettet)

Diffen `origin/main...origin/story-8-45-stjernen-paa-main` er lest:

- **`src/app.py`:** 8.45 legger fem linjer inni `merk()` (etter `borte = …`,
  før kommentaren om 8.36). Den nye ruta står etter `merk()`, med linjene
  `return redirect(…)` og to tomme linjer imellom, så git skal kunne flette
  uten konflikt. Prøves med `git merge-tree` før push.
- **`src/static/hjelp.js`:** 8.45 legger til en blokk som lytter på `submit`
  for skjemaer med klassen `stjerne`. Skjemaet her har klassen `legg-alle` og
  røres ikke av den. `hjelp.js` endres ikke her.
- **`docs/hjelp.md`:** 8.45 endrer linje 168 (avsnittet om stjernen, én lang
  linje). Det nye avsnittet står etter den tomme linja under, så det ikke rører
  linje 168.
- **`tests/test_docker.py`:** begge regner avtrykkene ut på nytt, så de samme
  linjene får ulike verdier. Ved flettingen regnes de ut på nytt igjen, som
  alltid.
- **`sprint-status.yaml` og `epics.md`:** begge legger til en story etter 8.43
  og endrer `last_updated`. Konflikten løses ved å ta med begge.

### Med 8.48 (omvisningen)

Omvisningen (`src/omvisning.py`) røres ikke. Den ser etter `#aksjene
button.stjerneknapp…` og `#aksjetoppen`; ingen av dem endres. Et steg om Min
liste kan nevne knappen i 8.48 etter at 8.50 er flettet, hvis gruppen
godkjenner ordlyden (svaret, steg 1, og statusen kl. 01:52).

## Spørsmål til gruppen

Alle er lave og bygges med forslaget (stående regel 08.12 kl. 21:43).

1. **Det som står i dag, og som gruppens tekst ikke har (regel 13).** Linje
   232 sier «under «Alle» her eller i markedsoversikten», og linje 355 «under
   «Alle»». I Min liste uten «Alle» står ingen stjerner, så den som vil merke
   én og én, må trykke «Alle», som står rett over. *Forslag:* gruppens tekst
   ordrett, uten tillegget. *(lav)*
2. **Aksjene som venter etter «Følg».** *Forslag:* N og knappen gjelder
   aksjene appen følger nå (`i_lista()`), som «Appen følger …». En aksje som
   venter, får stjernen sin med «Følg» som før. *(lav)*
3. **Hvor siden lander etter trykket.** *Forslag:* samme side, ved «Aksjene»
   (`#aksjetoppen`), som når stjernen tar den siste aksjen ut. *(lav)*
4. **Knappen også på oversikten med «Min liste» (`/?vis=min`).** *Forslag:*
   ja, fordi teksten der også er Min liste uten merkede (statusen kl. 01:52).
   *(lav)*
5. **Tabellen er tom, men Min liste er det ikke** (oversikten med «Velg dag»
   og bare en aksje som venter, med stjerne). *Forslag:* teksten som står der
   i dag, uten knappen, fordi knappen ikke ville skrevet noe. *(lav)*

## Til gruppen

Alle nye tekster i appen og dokumentene, ordrett. Tekstene som står ordrett i
svaret kl. 01:53, er merket «gruppens».

| Tekst | Hvor | Hvem |
|---|---|---|
| «Ingen aksjer i Min liste ennå. Trykk på stjernen ☆ foran et selskap for å legge det til, eller:» | `src/templates/index.html`, makroen `tom_min_liste`, brukt for linje 232 og 355 | gruppens |
| «Legg alle 18 i Min liste» (18 i demoen; N fra `i_lista()`) | samme sted | gruppens |
| Nytt avsnitt i `docs/hjelp.md`, etter linje 168: «Når Min liste er tom, står det «Ingen aksjer i Min liste ennå. Trykk på stjernen ☆ foran et selskap for å legge det til, eller:» og knappen «Legg alle 15 i Min liste», der tallet er hvor mange aksjer appen følger. Knappen setter stjerne på alle dem, som om du hadde trykket på hver stjerne, og lagres på denne maskinen uten API-kall. Den står i Min liste og under «Min liste» over tabellen på oversikten, bare så lenge ingen aksje har stjerne. I den ekte versjonen står den der fra start, og i demoen når du har tatt stjernen bort fra alle fem.» | `docs/hjelp.md` | egen, med gruppens tekst |
| FR-111 i `prd.md`, etter «Uten noe merket sier siden hvordan man merker»: «, og knappen «Legg alle N i Min liste» setter stjerne på alle aksjene appen følger, med ett trykk, bare når ingen er merket.» og konsekvensen «Med Min liste tom setter knappen «Legg alle N i Min liste» stjerne på alle aksjene appen følger, uten API-kall, og et nytt trykk skriver ingenting.» | `prd.md` FR-111 og `prd-endringslogg.md` | egen, etter svaret |

## Det som ikke er slått opp

- Hvordan knappen ser ut i en nettleser ved 390 og 1280 px. Ingen bilder er
  tatt, og den ekte versjonen er ikke startet.
- Om `tests/test_docker.py` eller andre dokumenttester leser avsnittet i
  `docs/hjelp.md` på en måte som krever noe mer. Den grønne kjøringen viser
  det.

## Grenser

Ingen API-kall, ingen ny migrasjon, ingen endring i omvisningen, i `hjelp.js`
eller i kveldsjobben. `data/db/ose.db`, `data/`, `.env` og `_privat/` røres
ikke. pytest kjøres av vinduet, ikke her. Ingen PR og ingen fletting.
