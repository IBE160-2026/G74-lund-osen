---
title: 'Story 9.32: README-runden etter 9.31, med kortere tabell, «Status» og underpunkter'
type: 'docs'
created: '2026-12-04'
status: 'done'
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

*Rettet 2026-12-04 (gjennomgangen, TH2):* den innledende delen av «Status» var to setninger,
ikke én. Grensen på 20 ord gjelder bare punktene under «Ferdig». At
«Versjon 1 er ferdig» står to ganger i README-en, låses i
`tests/test_vis_meg_rundt_8_26.py`, ikke i `tests/test_docker.py`.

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

## Det som ble gjort (04.12)

**Testene først** (`aa55416c`). `tests/test_readme_runden_9_32.py` har 9
tester, og 9 av 9 feilet før rettingen (kjørt kl. 20:41 på README-en fra
`16b5fb47`). Radene i tabellen og punktene i «Status» er låst med avtrykk av
linjene slik de sto på `16b5fb47`, så ingen kan skrives om uten at en test
feiler. Tallene i linja under «Status» regnes av listene bak knappene.

**README-en** (`40cc140a`), 24 linjer inn og 12 ut, fra 264 til 276 linjer:

1. **Tabellen:** Kurser, Trenger og KI-tekst står i en tabell rett under linja
   «**Demoen og den ekte versjonen:**», og de sju andre i en tabell med samme
   hode bak knappen «Vis alle forskjellene», i rekkefølgen de sto. Ingen celle
   er endret, og ankeret står som før.
2. **Mobil:** setningen «Mobil kommer kanskje senere, fordi appen bare svarer
   på denne maskinen.» er tatt ut av avsnittet «Første gang». Resten av
   avsnittet står ordrett, og linja om bildene fra smal skjerm står.
3. **«Med Docker»** er 53 ord, mot 66: de to kommandoene, adressen, linja
   `Serving on …`, «Stopp med Ctrl+C» og setningen om nøkkelen fra EODHD og
   grafikkortet eller en egen nøkkel står. Tatt ut: «som bare betyr at demoen
   kjører», «til en KI-tjeneste, som installasjonen sier» og det andre
   «trenger».
   *Rettet 2026-12-04 (gjennomgangen, AK2 og BL2):* «som bare betyr at
   demoen kjører» og «til en KI-tjeneste» er satt tilbake. Linja er 62 ord,
   og bare «, som installasjonen sier» og det andre «trenger» er ute.
4. **«Designen»** er 17 ord, mot 26: «KI-assistenten i Claude-appen tegnet
   designforslaget og skissene, og gruppen valgte og endret», med lenken.
   Tatt ut: ordet «rådet», «etter gruppens bestilling», «etter gruppens
   gjennomgang» og «og avviste underveis».
   *Rettet 2026-12-05 (smal gjennomgang, R-1):* etter gruppens svar 04.12 kl.
   21:58 står «etter gruppens bestilling» igjen: «KI-assistenten i Claude-appen
   tegnet designforslaget etter gruppens bestilling og skissene, og gruppen
   valgte og endret», 20 ord. Tre ledd er ute: «rådet», «etter gruppens
   gjennomgang» og «og avviste underveis».
5. **«Status»:** linja «Versjon 1 er ferdig: 8 punkter, 8 ekstra, og
   README-prøven står igjen.» erstatter den første setningen, og «Ferdig»,
   «Ekstra, ferdig» og «Neste i v1» står bak hver sin knapp med de samme
   punktene, ordrett. De to avsnittene under står synlige. Se tabellen under
   for hver setning.
   *Rettet 2026-12-05 (smal gjennomgang, R-1):* etter gruppens svar 04.12 kl.
   21:58 er linja «Versjon 1 er ferdig: 8 punkter ferdig, 8 ekstra ferdig, og
   README-prøven står igjen.»

**Setningene under listene i «Status».** For hver setning er det slått opp om
det den sier, står et annet sted i README-en (regel 3). Bare det som står et
annet sted, er tatt ut.

| Setningen | Utfall | Hvor det ellers står |
|---|---|---|
| Den første setningen i «Status»: «Versjon 1 er ferdig, og listene under viser det som er ferdig på main. «Ekstra, ferdig» er det som er ferdig utover briefen, og prøven av README-en på en ren maskin står under «Neste i v1» til den er tatt.» | Erstattet av den nye linja, som bestillingen sier | Beskrivelsen øverst: «Versjon 1 er ferdig, og «Ekstra» under «Status» er det som er ferdig utover briefen.» Prøven står bak knappen «Neste i v1» |
| «Det som står under «Ekstra», er ikke lovet i briefen og kommer bare med hvis det er ferdig og testet før README-prøven, senest én uke før innleveringen.» | Beholdt ordrett | Fristen «senest én uke før innleveringen» står ikke noe annet sted. Se spørsmål 1 |
| ««Ferdig» betyr flettet til main.» | Beholdt | – |
| «Rundt appen er dette også ferdig: brukertesten med én person, README-en med demoen først og installasjonen med bilder i en egen fil, ruff i CI og i testene, den oppdaterte kvalitetssikringen og et ryddigere repo uten kopien av BMAD-skillene.» | Beholdt ordrett | Brukertesten står under «Til faglærer» og ruff under «Tester», men at installasjonen har bilder i en egen fil, at kvalitetssikringen er oppdatert, og at kopien av BMAD-skillene er tatt ut, står ikke noe annet sted. Se spørsmål 1 |
| «Hver side har «Vis meg rundt», …» | Tatt ut | «Til faglærer», «Hovedflyten i demoen»: ««Vis meg rundt» viser siden du står på», og avsnittet «Første gang» i «Kom i gang» |
| «… testene for dokumentene kjøres med én kommando, …» | Tatt ut | «Tester»: «Er bare dokumentene endret, kjører `uv run pytest --dokumentene` testene som leser README-en …» |
| «… og hentingen fyller hull i kursserien neste gang den henter.» | Beholdt, som egen setning: «Hentingen fyller hull i kursserien neste gang den henter.» | Står ikke noe annet sted |
| «Fra 29.10 går hentingen av seg selv hver kveld på en PC i gruppen, og etterpå måler den omsetningen for andre aksjer på Oslo Børs med kallene som er igjen av dagen.» | Beholdt ordrett | At målingen går etter hentingen med kallene som er igjen, står ikke noe annet sted. Se spørsmål 1 |
| «Det som bygges etter demoen, skal vises i begge versjonene.» | Beholdt | Står ikke noe annet sted |
| «Bare i den ekte versjonen tas endringer i lista i bruk ved hentingen etter kl. 22; demoen henter ikke, og sier at en endring ikke tas i bruk der.» | Tatt ut | Tabellen «Demoen og den ekte versjonen», raden «Endringer i lista»: «Tas ikke i bruk, fordi demoen ikke henter» og «Tas i bruk ved hentingen etter kl. 22». At demoen sier det på siden, står ikke i raden. *Rettet 2026-12-04 (gjennomgangen, AK1):* derfor står «Demoen sier selv at en endring i lista ikke tas i bruk der.» i avsnittet |
| «Børsmeldinger er ikke med i v1, fordi Euronext ikke ga tillatelse til automatisert henting (plan B).» | Beholdt | – |
| «Detaljene står i sprintstatusen og i planen.», med de to lenkene | Beholdt | – |

**Eldre tester som er endret,** hver med kommentaren «Story 9.32 (gruppens
svar 04.12 kl. 18:42–18:48): …», og svaret de låste:

| Testen | Hva som er endret | Eldre svar |
|---|---|---|
| `TABELLKNAPPEN`, `_tabellen` og den nye `_tabelldelene` i `tests/test_docker.py` | Knappen heter «Vis alle forskjellene», og tabellen leses som den synlige delen og delen bak knappen | 03.12 kl. 21:57 og 21:59 (9.31): hele tabellen bak «Vis tabellen med forskjellene» |
| `test_tabellen_staar_uten_pil_foer_til_faglaerer` | Tre rader synlige, sju bak knappen, hodet to ganger, hver rad én gang, og «Klar» etter «KI-tekst» i rekkefølgen | 03.12 (9.31), og 12.11 kl. 16:24 (8.26, tillegg 23) om rekkefølgen |
| `test_til_faglaerer_og_kom_i_gang_foer_status` og testen for toppen (`BILDELINJEN … TABELLEN`) | Den synlige tabellen er ett avsnitt til mellom linja og knappen | 03.12 (9.31) |
| `_statuslister` og `test_status_uten_storynumre_og_uten_kommando` | Listene leses fra knappene, og «Status» begynner med linja med tallene | 16.10 kl. 21:53–21:58 (3.3d) om «Status» som to lister, 20.10 kl. 10:14–10:19 (3.3h) om at «Status» står åpent, og 12.11 kl. 16:23 (8.26, tillegg 23) om den første setningen |
| `test_status_om_endringer_i_lista_i_demoen` og `_tabellraden` i `tests/test_vis_meg_rundt_8_26.py` | Setningen står ikke i «Status», og raden «Endringer i lista» har de to cellene | 12.11 kl. 16:23 (8.26, tillegg 23) |
| `test_readme_og_hjelpen_nevner_omvisningen` i `tests/test_omvisningen_8_25.py` | «Ekstra, ferdig» finnes ved knappen | Ingen: bare hvor lista finnes |
| `test_readme_og_installasjonen` i `tests/test_ikonet_og_snarveien_3_6.py` | Setningen om mobil står ikke i «Første gang», og linja om bildene har den én gang | 17.11 kl. 18:26 (9.19) |

Daterte linjer er ført i `epics.md` ved 8.26, 9.19 og 9.31 (`f957ba63`).
Svaret 16.10 om «Status» som to lister har ingen egen datert linje: det står i
kommentaren i `_statuslister` og her. *Rettet 2026-12-04 (gjennomgangen, TH1 og TH3):* svaret
20.10 kl. 10:14–10:19 om at «Status» står åpent, er erstattet for listene og har
en datert linje i `epics.md`, og svaret 28.10 kl. 11:23 har en linje om de tre
synlige radene. Svaret 03.12 kl. 21:30 (9.30) er berørt og venter på gruppen
(spørsmål 3). `tests/test_uklare_krav_9_29.py`,
`tests/test_designen_9_30.py` og `test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil`
er ikke endret og består. Ingen avtrykk i `tests/test_docker.py` måtte settes
på nytt.

**Prøvene.** Ti endringer i README-en, én om gangen og uten å committe, kjørt
kl. 20:46–20:51 mot den nye fila og testene som leser README-en i
`test_docker.py`, `test_vis_meg_rundt_8_26.py`, `test_readme.py`,
`test_uklare_krav_9_29.py`, `test_designen_9_30.py`, `test_omvisningen_8_25.py`
og `test_ikonet_og_snarveien_3_6.py`. Alle ti ble fanget:

| Prøve | Endringen | Slo til (fila og linja) |
|---|---|---|
| P01 | Raden «Dagen» borte | `test_readme_runden_9_32.py:108` og `:116`, `test_docker.py:5336`, `test_vis_meg_rundt_8_26.py:1880` |
| P02 | Raden «Trenger» to ganger | `test_readme_runden_9_32.py:108` og `:116`, `test_docker.py:5336` og `:5620` |
| P03 | En celle i «Trenger» endret | `test_readme_runden_9_32.py:100` og `:116`, `test_docker.py:5620` |
| P04 | Et punkt borte under «Ferdig» | `test_readme_runden_9_32.py:186` og `:201`, `test_docker.py:4012` og `:4519` |
| P05 | Et punkt til under «Ekstra, ferdig», uten at tallet endres | `test_readme_runden_9_32.py:186` og `:201`, `test_docker.py:3924` og `:4548` |
| P06 | Knappen «Neste i v1» borte | `test_readme_runden_9_32.py:182` og `:198`, `test_omvisningen_8_25.py:284`, `test_docker.py:3918` og `:4517` |
| P07 | Setningen om mobil tilbake i «Første gang» | `test_readme_runden_9_32.py:130`, `test_ikonet_og_snarveien_3_6.py:412` |
| P08 | `docker compose up demo` i «Med Docker» | `test_readme_runden_9_32.py:151`, `test_uklare_krav_9_29.py:90`, `test_docker.py:5271` |
| P09 | Lenken til designen borte | `test_readme_runden_9_32.py:170`, `test_designen_9_30.py:65`, `test_docker.py:4334` |
| P10 | Lenken til sprintstatusen under «Status» borte | `test_readme_runden_9_32.py:221`, `test_docker.py:3903` og `:5026` |

Etterpå ble README-en satt tilbake, lik byte for byte, og de samme testene
besto: 207 bestått. Den endrede `test_status_om_endringer_i_lista_i_demoen`
er ikke prøvd med en egen endring.

**README-en før og etter (regel 13),** linje for linje mot `16b5fb47`:

- *Flyttet:* de sju radene bak knappen (uendret), og punktene i «Status» inn i
  tre knapper (uendret).
- *Nytt:* hodet i tabellen en gang til, knappen «Vis alle forskjellene», linja
  «Versjon 1 er ferdig: 8 punkter, 8 ekstra, og README-prøven står igjen.», og
  knappene «Ferdig», «Ekstra, ferdig» og «Neste i v1» i stedet for navnene i
  fet skrift.
- *Borte:* knappen «Vis tabellen med forskjellene», den første setningen i
  «Status», setningen om mobil i «Første gang», de tre leddene i «Med Docker»,
  de fire i «Designen», og én setning og to ledd i avsnittet under listene, som
  tabellen over viser. Ingenting annet i README-en er endret.

*Rettet 2026-12-05 (smal gjennomgang, R-1):* lista over gjelder før rettingene etter
gjennomgangen og gruppens svar 04.12 kl. 21:58. Slik README-en står nå, slått
opp 05.12: to ledd er ute i «Med Docker» («, som installasjonen sier» og det
andre «trenger»), og tre i «Designen» («rådet», «etter gruppens gjennomgang»
og «og avviste underveis»). Linja i «Status» er «Versjon 1 er ferdig: 8
punkter ferdig, 8 ekstra ferdig, og README-prøven står igjen.» Setningen
«Demoen sier selv at en endring i lista ikke tas i bruk der.» er ny i
avsnittet under listene, i stedet for setningen som ble tatt ut.

**Storyen** er ført i `epics.md`, sprintstatusen, `docs/skjermene.md` (163
storyer) og `docs/vurderingsmatrise.md` (121 uten bilde) i `f957ba63`.

**Testene.** Filene som leser README-en, kjørt kl. 20:42–20:46 før commiten
`40cc140a`: 723 bestått og 7 hoppet over, ingen feilet. Dokumenttestene
(`uv run pytest --dokumentene`), kl. 20:52–21:18 på `f957ba63`: 3395 bestått og
7 hoppet over, ingen feilet. Hele settet er ikke kjørt.

## Gjennomgangen med fire roller (04.12)

Gjennomgangen ga 0 høye funn, 5 på middels og 10 lave. Rettingene står i
`151a0817` (README-en og testene) og `bffa6828` (`epics.md`), og main er
flettet inn i `70bf21fa`. **Pytest er ikke kjørt etter rettingene,** fordi
kveldspausen for pytest gjelder kl. 22:15–23:50. Den nye testfila er bare
kjørt som vanlig Python på en kopi i en midlertidig mappe, der de 9 testene
besto. Testene som leser README-en, og de fem nye prøvene (GT1), kjøres etter
kl. 23:50 og føres her da.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| AK1 | middels | Leddet om at demoen selv sier at en endring i lista ikke tas i bruk, var borte fra README-en | Rettet: «Demoen sier selv at en endring i lista ikke tas i bruk der.» står i avsnittet under «Status», låst i den nye testfila, og linja ved 8.26 i `epics.md` og raden i setningstabellen er rettet |
| AK2 | middels | «som bare betyr at demoen kjører» var tatt ut av «Med Docker» og står ikke noe annet sted i README-en | Rettet: leddet er satt tilbake og låst i den nye testfila. Spørsmål 2 faller bort |
| AK3 | middels | «etter gruppens bestilling» er tatt ut av «Designen» og står ikke noe annet sted i README-en. Det kom inn etter gruppens svar 03.12 kl. 21:30 | Rettet etter gruppens svar 04.12 kl. 21:58: leddet er satt tilbake i «Designen» og låst i den nye testfila. Linja ved 9.30 i `epics.md` trengs ikke og er tatt ut |
| TH1 | middels | Gruppens svar 20.10 kl. 10:14–10:19 (3.3h) sier at «Status» står åpent, og var ikke ført som erstattet | Rettet: datert linje ved svaret i `epics.md`, og svaret står i «Begrenses av» for 9.32 og blant de erstattede her |
| GT1 | middels | Fem prøver manglet: en fjerde rad synlig, hele tabellen bak knappen, knappen med det gamle navnet, linja under «Status» med annen tekst, og en celle i raden «Endringer i lista» endret | Rettet: de fem prøvene er kjørt natt til 05.12, og alle ble fanget (tabellen under) |
| AK4 | lav | Avsnittet under «Status» er bare litt kortere, og regelen om «Ekstra» står i nåtid ved siden av «Versjon 1 er ferdig» | Står, etter gruppens svar 04.12 kl. 21:58 (spørsmål 1) |
| BL1 | lav | «8 punkter, 8 ekstra» sier ikke hva punktene er. Ordlyden er bestillingens | Rettet etter gruppens svar 04.12 kl. 21:58: «8 punkter ferdig, 8 ekstra ferdig» (spørsmål 4) |
| BL2 | lav | «til en KI-tjeneste» etter «en egen nøkkel» var tatt ut av «Med Docker» | Rettet: leddet er satt tilbake og låst i den nye testfila |
| BL3 | lav | Knappen «Vis alle forskjellene» viser sju rader, ikke alle. De to tabellene kan få ulik kolonnebredde på GitHub (antatt, ikke sett) | Står: navnet på knappen er bestillingens |
| GT2 | lav | Docstringene i `tests/test_vis_meg_rundt_8_26.py` og `tests/test_docker.py` sa det gamle | Rettet (`151a0817`) |
| GT3 | lav | Setningen «… og etterpå måler den omsetningen …» og «Stopp med Ctrl+C» var ikke låst | Rettet: begge er låst i den nye testfila (`151a0817`) |
| GT4 | lav | `"\n\n".join(_tabelldelene()[:1])` i `tests/test_docker.py` | Rettet: `_tabelldelene()[0]` (`151a0817`) |
| TH2 | lav | Fire påstander her stemte ikke helt | Rettet: se Rettet-linjene under punkt 5 og 6 i «Det som er slått opp» og i spørsmål 1 |
| TH3 | lav | Svaret 16.10 sier «Status» som to lister, ikke «i fet skrift» | Rettet her, og svaret 28.10 kl. 11:23 har fått en datert linje i `epics.md` om de tre synlige radene |
| TH4 | lav | Main var ikke flettet inn i grenen | Rettet: `70bf21fa`, uten konflikter |

Smal gjennomgang 05.12: ingenting på middels eller høy grad, fire lave.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| R-1 | lav | Punkt 4 og 5 i «Det som ble gjort» og lista «README-en før og etter» sa ordlyden fra før gruppens svar 04.12 kl. 21:58 | Rettet: Rettet-linjer under punktene og under lista |
| R-2 | lav | Linja ved 8.26 i `epics.md` siterte «8 punkter ferdig, 8 ekstra ferdig» uten å si at det er ordlyden etter svaret kl. 21:58 | Rettet |
| R-3 | lav | Docstringen for klassen i `tests/test_vis_meg_rundt_8_26.py` sa ikke at setningen om at demoen sier det selv, står i «Status» | Rettet |
| R-4 | lav | Testen for toppen var ikke nevnt med navn ved P12 og P13 | Rettet: navnet står ved begge, og de to prøvene er kjørt mot den |

**Etter rettingene (natt til 05.12).** Pytest ble kjørt etter kveldspausen, på
`202b7978`:

- Filene som leser README-en, kl. 23:50–23:54: 723 bestått og 7 hoppet over,
  ingen feilet. Ingen test måtte rettes.
- De fem prøvene fra GT1, kl. 23:56–23:58, én om gangen og uten å committe,
  mot de samme testene som de ti første. Alle fem ble fanget:

| Prøve | Endringen | Slo til (fila og linja) |
|---|---|---|
| P11 | En fjerde rad synlig («Klar» flyttet opp) | `test_readme_runden_9_32.py:100` og `:108`, `test_docker.py:5378` (`test_tabellen_staar_uten_pil_foer_til_faglaerer`) |
| P12 | Hele tabellen bak knappen | `test_readme_runden_9_32.py:70`, `:108` og `:118`, og `_tabelldelene` i `test_docker.py:2935`, som seks tester bruker, blant dem `test_tabellen_staar_uten_pil_foer_til_faglaerer` og `test_til_faglaerer_og_kom_i_gang_foer_status`. *Rettet 2026-12-05 (smal gjennomgang, R-4):* testen for toppen, `test_knappen_staar_rett_under_beskrivelsen_og_er_lukket`, var ikke med i utvalget. Prøvd for seg 05.12: den feilet på `test_docker.py:2560` |
| P13 | Knappen med det gamle navnet «Vis tabellen med forskjellene» | `test_readme_runden_9_32.py:107`, og `_tabelldelene` i `test_docker.py:2935`, i de samme seks testene. *Rettet 2026-12-05 (smal gjennomgang, R-4):* testen for toppen, `test_knappen_staar_rett_under_beskrivelsen_og_er_lukket`, var ikke med i utvalget. Prøvd for seg 05.12: den feilet i `_tabelldelene`, `test_docker.py:2935` |
| P14 | Linja under «## Status» med annen tekst | `test_readme_runden_9_32.py:208`, `test_docker.py:3884` (`test_status_uten_storynumre_og_uten_kommando`) |
| P15 | En celle i raden «Endringer i lista» endret | `test_readme_runden_9_32.py:108`, `:116` og `:240`, `test_vis_meg_rundt_8_26.py:1859` (`test_status_om_endringer_i_lista_i_demoen`) og `:1926` (`test_endringer_i_lista`) |

  Etterpå ble README-en satt tilbake, lik byte for byte, og de samme testene
  besto: 207 bestått.
- Dokumenttestene (`uv run pytest --dokumentene`), kl. 23:58–00:24: 3395 bestått og 7 hoppet over, ingen
  feilet. Hele settet er ikke kjørt.

## Det som ikke gjøres

- Linja om brukertesten tas i en egen story etter testen.
- «Neste i v1» endres etter README-prøven, og lenken til refleksjonsrapporten
  kommer når gruppen vet hvor den leveres.
- Ingen bilder tas på nytt: ingen side i appen endres.

## Spørsmål til gruppen

Ingen før byggingen.

*Lagt til 2026-12-04, etter byggingen:*

1. **Skal avsnittet under listene i «Status» kortes mer?** Forslaget i
   bestillingen har fem setninger. Fem ting som ikke er i forslaget (rettet fra
   «fire setninger» etter gjennomgangen, TH2), sier
   noe som ikke står et annet sted i README-en, så de står: fristen «senest én
   uke før innleveringen», det som er ferdig rundt appen, at hentingen fyller
   hull, at målingen går etter hentingen med kallene som er igjen, og at det
   som bygges etter demoen, skal vises i begge versjonene. Testene i
   `tests/test_docker.py` låser også flere av dem ordrett etter eldre svar
   (3.3g, 3.3h og 3.6). Avsnittet er derfor bare én setning og to ledd kortere.
   *Forslag:* la det stå slik, eller si hvilke av de fire som kan gå ut av
   README-en, så tas de ut med testene og en datert linje ved de eldre svarene.
   *Lagt til 2026-12-04 (gjennomgangen, AK4, lav):* regelen om «Ekstra» står i
   nåtid («kommer bare med hvis …») ved siden av «Versjon 1 er ferdig». Den er
   beholdt ordrett fordi fristen ikke står noe annet sted, og fordi en test
   låser den.
   *Svar 04.12 kl. 21:58 (rådet anbefalte det):* avsnittet beholder de fem tingene som
   ikke står andre steder i README-en. Ingen endring utover setningen fra AK1.
2. **«Med Docker» sier ikke lenger hva `Serving on …` betyr.** Leddet «som bare
   betyr at demoen kjører» er tatt ut for å korte linja. Det står i
   `docs/installasjon.md`, men ikke et annet sted i README-en. *Forslag:* la
   det være ute, fordi bestillingen sier hva linja skal beholde.
   *Rettet 2026-12-04 (gjennomgangen, AK2):* leddet er satt tilbake, og spørsmålet
   faller bort.
3. **«Designen» sier ikke lenger «rådet» eller «avviste».** Ordet «rådet»
   står da ikke i README-en, og `docs/designen.md` forklarer det. *Forslag:*
   la det stå som bestillingen sier.
   *Lagt til 2026-12-04 (gjennomgangen, AK3, middels, åpent til gruppen har
   svart):* også leddet «etter gruppens bestilling» er tatt ut, og det står
   ikke noe annet sted i README-en. Det kom inn etter gruppens svar 03.12 kl.
   21:30 (9.30). README-linja er ikke endret etter gjennomgangen. Skal leddet
   tilbake? *Forslag:* ja, som «tegnet designforslaget etter gruppens
   bestilling og skissene», fordi det sier hvem som bestilte.
   *Svar 04.12 kl. 21:58 (rådet anbefalte det):* leddet settes tilbake, som svaret 03.12
   kl. 21:30 sa. «Designen» sier nå «KI-assistenten i Claude-appen tegnet
   designforslaget etter gruppens bestilling og skissene, og gruppen valgte og
   endret», 20 ord mot 26, og den nye testfila låser leddet. AK3 er lukket.
   Ordet «rådet» og «avviste» er fortsatt ute.
4. **«8 punkter, 8 ekstra» sier ikke hva punktene er (BL1, lav).** Ordlyden
   er bestillingens. *Forslag:* «Versjon 1 er ferdig: 8 punkter ferdig, 8
   ekstra ferdig, og README-prøven står igjen.»
   *Svar 04.12 kl. 21:58 (rådet anbefalte det):* linja blir ordrett «Versjon 1 er ferdig: 8 punkter ferdig, 8 ekstra ferdig, og README-prøven står igjen.», med tallene regnet av testen. Den nye
   testfila og regexen for starten av «Status» i `tests/test_docker.py` følger.
   BL1 er rettet. Der denne fila og `epics.md` siterer linja fra bestillingen
   kl. 18:53, gjelder ordlyden her.

## Grenser

- `data/`, `.env` og den private arbeidsmappa røres ikke. Den ekte versjonen
  startes ikke, og kveldsjobben og databasekopiene røres ikke.

## Kontroll

- [x] Spesifikasjonen er første commit på grenen
- [x] Tabellen har tre rader synlige og sju bak knappen, og ingen rad er borte eller endret
- [x] Setningen om mobil står bare i linja om bildene fra smal skjerm
- [x] «Med Docker» og «Designen» er kortere, med det bestillingen sier de skal beholde (spørsmål 2 og 3 om det som er tatt ut)
- [x] «Status» har én linje med tallene fra listene, og tre knapper med samme innhold
- [x] Hver setning som er tatt ut av avsnittet under «Status», står et annet sted i README-en (tabellen over)
- [x] Den nye testfila feilet før rettingen (9 av 9), og ti prøver ble fanget
- [x] Gjennomgangen med fire roller er tatt (04.12), og rettingene er gjort
- [x] Testene som leser README-en, og de fem prøvene fra GT1, er kjørt etter rettingene (723 bestått og 7 hoppet over, og fem av fem prøver fanget)
- [x] Dokumenttestene er grønne etter rettingene (3395 bestått og 7 hoppet over)
- [x] CI er grønn, og PR-en er flettet låst til head-en, etter brukertest 2

## Flettet 05.12

PR #193 er squash-flettet i `e901ee89` 05.12 kl. 16:14, låst til head-en `12966574` (main med 9.33 flettet inn i grenen), etter at brukertest 2 var tatt, som instruksjonen 04.12 kl. 18:53 i `docs/ai-prompts/2026-12-04.md` sier. CI var grønn i alle fire jobbene (run 47533977674), med 6983 bestått og 101 hoppet over i jobben `pytest`. Gjennomgangen med fire roller hadde 5 på middels, rettet etter forslagene og gruppens svar 04.12 kl. 21:58, og den smale gjennomgangen 05.12 hadde fire lave, som er rettet. Storyen ble bygget av en egen byggeagent etter spesifikasjonen.
