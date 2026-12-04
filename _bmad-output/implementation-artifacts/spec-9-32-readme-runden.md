---
title: 'Story 9.32: README-runden etter 9.31, med kortere tabell, «Status» og underpunkter'
type: 'docs'
created: '2026-12-04'
status: 'in-progress'
route: 'dispatch'
baseline_commit: '16b5fb47'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-31-readme-ryddes.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-29-uklare-krav-og-docker-i-readme.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-9-30-historien-om-designen.md'
---

Skrevet 04.12 etter instruksjonen kl. 18:53 i `docs/ai-prompts/2026-12-04.md`
og gruppens svar 04.12 kl. 18:42–18:48, som rådet anbefalte. Spesifikasjonen
er første commit på grenen. Storyen flettes ikke fredag 04.12 etter kl. 21:30
og ikke lørdag 05.12 før brukertest 2 er tatt.

## Storyen

Som **faglærer eller sensor som leser README-en** vil jeg se det viktigste i
tabellen, i «Status» og under «Til faglærer» uten å lese lange avsnitt, så jeg
finner det jeg trenger, og kan åpne resten når jeg vil.

En dokumentstory: ingen kode i `src/` endres. Ingen migrasjon, ingen API-kall
og ingen modell.

## Det som er slått opp

Slått opp 04.12 på `16b5fb47`, før noe ble skrevet (regel 3).

1. **Tabellen «Demoen og den ekte versjonen»** har ti rader: Kurser, Trenger,
   Klar, KI-tekst, Dagen, Endringer i lista, Notatene, Neste henting,
   Investorsiden og «Åpne eodhd.com». Etter 9.31 står hele tabellen bak
   knappen «Vis tabellen med forskjellene», med ankeret
   `demoen-og-den-ekte-versjonen` og linja «**Demoen og den ekte versjonen:**»
   synlig over.
2. **Mobil** nevnes to steder: i linja om bildene fra smal skjerm («… så mobil
   kanskje kommer senere.») og sist i avsnittet «**Første gang**» etter stegene
   i «Kom i gang» («Mobil kommer kanskje senere, fordi appen bare svarer på
   denne maskinen.»).
3. **«Med Docker»** under «Til faglærer» er én linje med de to kommandoene for
   demoen, adressen, setningen om `Serving on …`, «Stopp med Ctrl+C», og
   setningen om nøkkelen fra EODHD og grafikkortet eller egen nøkkel (9.29,
   svarene 02.12). `tests/test_docker.py` og `tests/test_uklare_krav_9_29.py`
   låser kommandoene, adressen og setningen.
4. **«Designen»** er én linje om at rådet, KI-assistenten i Claude-appen,
   tegnet designforslaget etter gruppens bestilling og skissene etter gruppens
   gjennomgang, og at gruppen valgte, endret og avviste underveis, med lenke
   til `docs/designen.md` (9.30, svarene 03.12).
5. **«Status»** har én innledende setning, «**Ferdig**» med 8 punkter,
   «**Ekstra, ferdig**» med 8 punkter og «**Neste i v1**» med 1 punkt, og så to
   avsnitt: ett om «Ekstra», og ett langt som begynner med ««Ferdig» betyr
   flettet til main».
6. **`tests/test_docker.py` låser «Status»:** blant annet at punktene har høyst
   20 ord, ord punktene må ha, at «Versjon 1 er ferdig» står to ganger i
   README-en, og at delen ikke har storynumre eller kommandoer.

## Det som gjøres

I README-en, og ingenting annet der:

1. **Tabellen:** tre rader synlige, Kurser, Trenger og KI-tekst, i en tabell
   rett under linja «**Demoen og den ekte versjonen:**». De sju andre står bak
   knappen «Vis alle forskjellene», i en tabell med samme kolonner. Ingen rad
   fjernes eller skrives om. Ankeret står som før.
2. **Mobil:** setningen i avsnittet «Første gang» tas ut. Linja om bildene fra
   smal skjerm står.
3. **«Med Docker» og «Designen»** strammes, med de samme fakta:
   - «Med Docker» beholder de to kommandoene på linja, adressen og én kort
     setning om nøkkelen fra EODHD og om grafikkortet eller egen nøkkel.
   - «Designen» sier kort at KI-assistenten tegnet forslaget og skissene, at
     gruppen valgte og endret, og lenker til historien om designen.
4. **«Status»:** én linje synlig, «Versjon 1 er ferdig: 8 punkter, 8 ekstra, og
   README-prøven står igjen.», der tallene er antallet punkter i listene, holdt
   av en test. Under står «Ferdig», «Ekstra, ferdig» og «Neste i v1» bak hver
   sin knapp, med samme innhold. Avsnittet under kortes ned og står synlig
   under knappene. **For hver setning som tas ut, sjekkes det at den står et
   annet sted i README-en; ellers står den.** Utfallet av sjekken føres her,
   setning for setning.

Lenkene til avsnittene virker som før. Testene som låser README-en, endres
bare for disse endringene, med en kommentar om svaret, og hver prøves mot det
den låste. En ny testfil feiler før rettingen. Storyen føres i `epics.md`,
sprintstatusen, `docs/skjermene.md` og `docs/vurderingsmatrise.md`.

## Det som ikke gjøres

- Linja om brukertesten tas i en egen story etter testen.
- «Neste i v1» endres etter README-prøven, og lenken til refleksjonsrapporten
  kommer når gruppen vet hvor den leveres.
- Ingen bilder tas på nytt: ingen side i appen endres.

## Spørsmål til gruppen

Ingen før byggingen.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [ ] Tabellen har tre rader synlige og sju bak knappen, og ingen rad er borte eller endret
- [ ] Setningen om mobil står bare i linja om bildene fra smal skjerm
- [ ] «Med Docker» og «Designen» har de samme fakta som før
- [ ] «Status» har én linje med tallene fra listene, og tre knapper med samme innhold
- [ ] Hver setning som er tatt ut av avsnittet under «Status», står et annet sted i README-en
- [ ] Den nye testfila feilet før rettingen, og hver endret test fanger fortsatt det den låste
- [ ] Gjennomgangen med fire roller er tatt
- [ ] Dokumenttestene er grønne
- [ ] CI er grønn, og PR-en er flettet låst til head-en, etter brukertest 2
