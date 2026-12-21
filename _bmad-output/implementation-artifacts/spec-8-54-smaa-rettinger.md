---
title: 'Story 8.54: Små rettinger fra issues.md etter 4.4'
type: 'feature'
created: '2026-12-21'
updated: '2026-12-21T18:13'
status: 'review'
---

# Story 8.54: Små rettinger fra issues.md etter 4.4

Gruppens svar 20.12 kl. 21:26 (punktene) og kl. 21:57 (svarene). Utkastet lå i
scratchpad til 8.53 var flettet (#255), og bygges etter instruksjonen 21.12 kl. 10:25
(«#255 er flettet, start de små rettingene»), i en egen worktree fra main (`bad11e9d`) og
med egen PR. Ikke flett.

Nummeret 8.54 er valgt i økta som det neste ledige i epic 8, fordi d, e, g og h er
rettinger på sidene. Gruppen har ikke gitt et nummer og kan endre det.

Slått opp i koden på `bad11e9d`, bare med lesing.

## Det som bygges

**a) De 8 lave funnene fra gjennomgangen av 4.4** (tabellen nederst i spec-en for 4.4), som
foreslått:
- BL2: kommentarene i `ki_dagen.py` uten æ, ø og å, som fila ellers (to steder med «prøve»).
- BL3: testen `test_uten_noen_merkelapp_ingen_kolonregel` for dagen får et navn som sier hva
  den tester, og sjekker at ingen ferdig setning står i reglene uten feltene.
- ECH1: ingen kode. Formen for navnene ble ikke kopiert inn i teksten i prøve 3. Står her
  som observasjon.
- ECH2: `reglene()` tar ut linjene før setningene settes inn, så et bransjenavn med en
  feltstreng ikke kan ta ut sin egen setning.
- TH1: egenskapstesten for dagen sjekker at ingen `{…}` og ingen tom linje i lista over
  formene står igjen i reglene.
- TH2: en test sier at `RESERVE_I_HJELPEN` ikke står i demoen.
- TH3: en test binder sitatet i `docs/hjelp.md` til `RESERVE_I_HJELPEN`.
- TH4: testen sjekker «Setningene uten ‹ › er ferdige», ikke bare «ordrett».
- Endringene i `ki_dagen.py` endrer avtrykket av fila (`test_ki_oppsettet_8_38.py`), men
  ikke prompten, så versjonen står (dag-5). En test sier at prompten er den samme som på
  `bad11e9d` for de samme grunnlagene.

**b) Dagteksten deles ikke i bolker** (valg 1):
- Delingen i `ki_oppsett.py` (`_BRANSJENAVN` og formene med bransjen) godtar bransjenavnet
  med stor forbokstav, og viser det med liten, som kontrollen og reserveteksten skriver det.
- `kontroller_dagen` stopper «0 ‹retning›» (positiv, negativ, blandet), med en egen grunn.
  Reglene sier alt at bare retninger med minst én aksje tas med, og reserveteksten tar dem
  aldri med.
- Kontrollen blir strammere, ikke løsere. Prompten er den samme, så versjonen står.
- Valg 2 (kontrollen godtar bare det delingen kan lese) er ført i issues.md som videre
  arbeid.

**d) Dagen ved endringen:** når raden har en eldre dag enn tabellen, står dagen i parentes
etter endringen i tabellen, for eksempel «(tor 17.12)». «siste kurs …» under navnet står som
før. Kort ukedag med tre bokstaver (man, tir, ons, tor, fre, lør, søn) og datoen som dd.mm,
fra én funksjon i `tallformat.py` med tester (regel 21). Gjelder både demoen og den ekte
versjonen, på de samme radene som «siste kurs …» (`egne_dager`), og ikke når en dag er valgt
med «Velg dag». Lagt til i økta: heller ikke når oversikten viser en periode, fordi
endringen da gjelder perioden. I Min liste med «Sammenlign med» er øverste linje siste
børsdag, så dagen står der.

**e) Banneret i helgene:** «… venter på hentingen etter kl. 22» (`index.html`) bruker
`oensket_hentes()` (`app.py`), som Min liste, aksjesiden og «Følg en aksje»: «mandag etter
kl. 22» en lørdag, «i morgen etter kl. 22» en søndag, «i kveld etter kl. 22» en børsdag.
Demoen har «i kveld etter kl. 22» fast, som de andre stedene.

**f) Setningen om siste måned:** egen bolk med overskriften «Den siste måneden» etter
«De siste 20 børsdagene» i «Signalet forklart» (`ki_oppsett.aksjens_oppsett`).
`docs/hjelp.md` og FR-607 i `prd.md` (med en linje i `prd-endringslogg.md`) nevner bolken.
Rettet i økta: utkastet sa «ordlista»; ordlista lister ikke bolkene, men hjelpen og PRD-en
gjør det.

**g) Navnet i «Er du sikker?»:** appens navn (`aksje.navn`) først, så navnet fra
børslista, gjennom `visningsnavn`, i `ferdige_lister._radene` og `_aksjene_i_lista`.
Retter også kortene for de ferdige listene.

**h) «Er du sikker?»:** én liste, regnet i `ferdig_liste_side`, med én linje per aksje:
«blir stående», «kommer inn» eller «fjernes». Rekkefølgen er lista etter byttet (som
«Lista etter neste henting» i dag), og så de som fjernes, i rekkefølgen de har i lista di
nå. Innledningen sier antallene, «N kommer inn, M fjernes og K blir stående.», og merket
for notatkort står på samme linje som aksjen.

*Gruppens svar 21.12 kl. 17:31:* innledningen tar bare med delene som ikke er 0, i
rekkefølgen «kommer inn», «fjernes», «blir stående», bundet med `med_og` fra
`tallformat.py` (regel 21): «2 kommer inn, 3 fjernes og 13 blir stående.», «2 kommer inn
og 15 fjernes.», «18 kommer inn.», «2 fjernes og 16 blir stående.» og «18 blir stående.».
«Ønskene som venter, forsvinner.» står etter som før. Bygget i `endringene_i_lista` i
`app.py`, med en test for hvert av de fem tilfellene, og at «0 » aldri står i
innledningen.

## Det som ikke bygges nå

**c) Formene med ‹ › for hovedindeksen og bedre_enn_indeksen:** ikke nå. Står i
issues.md: tas senere sammen med låsingen av Gemma og Ollama, med egen prøve (dag-6).

## Akseptkriteriene

- AK1: a) som over, og prompten for dagen er den samme som på `bad11e9d` (dag-5).
- AK2: en dagtekst med «I Energi steg …» deles i bolker, med «energi»; en tekst med
  «0 negativ» stoppes av kontrollen med en egen grunn.
- AK3: en rad med eldre dag har «(tor 17.12)» etter endringen; en rad med tabellens dag har
  det ikke; «siste kurs …» står som før; ikke med «Velg dag» eller en periode.
- AK4: banneret sier dagen på lørdag, søndag og børsdag.
- AK5: «Den siste måneden» er en egen bolk.
- AK6: «Er du sikker?» viser appens navn, også i lista etter byttet.
- AK7: én liste med «blir stående», «kommer inn» og «fjernes», de som fjernes til slutt,
  og antallene i innledningen.
- AK8: hjelpen, README og avtrykkene bak bildene stemmer, uten nye bilder; bildene føres i
  issues.md til neste bilderunde.

## Testene (først, de skal feile på main)

`tests/test_smaa_rettinger_8_54.py`, én test per punkt over, med grunnlag og baser laget i
testen, ingen nettkall. Testene for a ligger der testene for 4.4 står.

## Gjennomgangen

Fire roller, én agent som bare leser, og funn etter regel 25.

*Gjort 21.12 kl. 17:30–17:44:* fire roller (blind leser BL, kanttilfeller ECH, testene TH,
mot spec-en AK) i én agent som bare leste, uten pytest, på `5eaa9d8e`, og `fd79b086` kom
til underveis. Ett funn på høy (AK1), ett på middels (AK2) og elleve lave. Gruppen svarte
kl. 17:51 (presisert i meldingen kl. 17:58) og om hjelpen kl. 18:03.

| Funn | Grad | Hva | Utfall |
|---|---|---|---|
| AK1 | høy | Avtrykkene bak bildene var regnet ut før `fd79b086` endret `app.py`, så `test_docker.py` ville feilet | Rettet etter svaret kl. 17:51, punkt 7: regnet ut på nytt til slutt, etter alle rettingene, med kommentar og «Var …». Graden er ikke satt ned (regel 25) |
| AK2 | middels | `docs/hjelp.md` siterte banneret med «… hentingen etter kl. 22.» | Rettet etter svarene kl. 17:51 og 18:03: hjelpen er skrevet etter `oensket_hentes_tekst`, og tilfellene står alt i `TestDagen` i `test_statusene_9_27.py`. Graden er ikke satt ned (regel 25) |
| AK3 | lav | Hjelpen beskrev «Er du sikker?» som før h | Rettet |
| AK4 | lav | Hjelpen nevnte ikke dagen i parentes (d) | Rettet: med «Velg dag» og en periode som unntak |
| AK5 | lav | Bildene for 8.54 var ikke ført i `issues.md` | Rettet: punktet nevner bildene som viser f; d, e og h har ikke noe bilde i dag. Bildeteksten i `docs/appen/bilder.md` nevner ikke delene og er ikke endret |
| BL1 | lav | Malen hadde ordene og klassene skrevet inn selv | Rettet: `Ferdiglinje` og `KLASSENE` i `app.py`; teksten og klassene på siden er de samme |
| BL2 | lav | Docstringen i `aksjens_oppsett` manglet «Den siste måneden» | Rettet |
| BL3 | lav | Den nye docstringen i `reglene()` blandet «å» og «aa» | Rettet bare der; fila har æ, ø og å i andre docstringer, så testen er ikke utvidet. Avtrykket av fila og prompt-avtrykket for dag-5 er nye, prompten er den samme |
| ECH1 | lav | `kort_dag` tar aldri med året | Ingen endring: spec-en sier «dd.mm». Linja «siste kurs …» under navnet har året når det er et annet år, så over nyttår står året der |
| ECH2 | lav | Linjene som fjernes, fikk løpenummer etter lista | Rettet: én `<ol>`, og `li.fjernes` har `list-style: none` |
| TH1 | lav | Testen for appens navn på siden kunne ikke feile | Rettet: siden leser de målte aksjene fra basen |
| TH2 | lav | Demoen med «i kveld» i helgene var ikke testet | Rettet: lørdag og søndag |
| TH3 | lav | «0 negativ» fra AK2 var ikke testet | Rettet: «0 positiv» og «0 negativ», med grunnlag som har 0 i retningen |

*Funnet kl. 18:05 (gruppens melding):* en børsdag sier banneret og statusene «i kveld etter
kl. 22» til midnatt, også når kveldens siste henting har gått. Slått opp i koden, ikke kjørt:
kjøringene kl. 22:45, 23:15 og 23:45 tar med ønsker som kom etter kl. 22:15, fordi
`ta_i_bruk_oenskene` kalles i hver vanlig kjøring på børsdagen, og en ny aksje hentes i et
nytt forsøk. Et ønske etter at den siste kjøringen har startet, tas først med neste børsdag.
Ført i `issues.md` som middels, funksjon, og rettes i 2.28. Ingen endring i koden i 8.54.
