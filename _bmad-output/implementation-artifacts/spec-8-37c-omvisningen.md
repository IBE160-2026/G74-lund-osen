---
title: 'Story 8.37c: Omvisningen'
type: 'feature'
created: '2026-12-08'
updated: '2026-12-11T14:32'
status: 'done'
route: 'dispatch'
baseline_commit: '11bdff84'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-37-ombyggingen-av-notatene.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-41-tilbake-lenken.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-25-spill-av-omvisningen.md'
  - '{project-root}/_bmad-output/implementation-artifacts/spec-8-26-vis-meg-rundt-spiller-av-siden.md'
  - '{project-root}/docs/ai-prompts/2026-12-08.md'
  - '{project-root}/docs/ux-logg.md'
---

Skrevet 08.12 kl. 21:43 (`date`) på grenen `story-8-37c-omvisningen`, som står
på `11bdff84` (`origin/main` med 8.41 flettet). **Ingenting er bygget:** ingen
kode, ingen tester og ingen dokumenter utenom denne spesifikasjonen og
føringen av den. Del 6 sier «spesifikasjonen først, med spørsmålene samlet og
forslag». Storyen bygges når gruppen har svart på spørsmålene på middels og
høyt (regel 25).

8.37c var del tre av ombyggingen av notatene, med delen «G. Omvisningen» i
`spec-8-37-ombyggingen-av-notatene.md`. Med den nye omvisningsteksten er den
blitt en ombygging av hele omvisningen, og har derfor egen spesifikasjon.
Nøkkelen i `sprint-status.yaml` og overskriften i `epics.md` står som før.

*Lagt til 2026-12-11 (story 8.39, gruppens svar kl. 14:25 på spørsmål 21):*
steg 15 i omvisningen er delt i to, «Linjene i grafen» og «Merkene på
kurslinja», og stegene etter har ett nummer til: 30 i demoen og 29 i den
ekte versjonen. Stegnumrene i denne spesifikasjonen er dem som gjaldt da
den ble skrevet; fra steg 16 er de ett lavere enn i appen nå.

*Lagt til 2026-12-08 (gruppens svar kl. 22:20, rådet anbefalte alle):*
spørsmålene på middels og høyt er besvart, og hvert svar står ved spørsmålet.
Storyen bygges i to PR-er: PR 1 på grenen `story-8-37c-omvisningen` med steg
1–21 og alt det felles, og PR 2 på grenen
`story-8-37c-2-omvisningen-resten` med steg 22–29. De nye ordene og
setningsformene står samlet i «Til gruppen før flettingen».

## Problemet

Brukertest 2 (05.12) viste at testpersonen ikke fant «Spill av omvisningen»
uten hjelp (U135), lurte på hvorfor det er to knapper (U136), og ikke trykket
på spørsmålstegnene før han fikk beskjed (U139). Gruppen har skrevet en ny
omvisning i sju deler, som erstatter «Vis meg rundt», «Spill av
omvisningen» og tilbudet «Første gang her?».

## Grunnlaget

Alt er lest ordrett i `docs/ai-prompts/2026-12-08.md` og i scratchpad i denne
økta. Klokkeslettene er de dagsfila har.

| Kilde | Overskrift i dagsfila | Hva den avgjør |
|---|---|---|
| Beskjeden kl. 16:15 | «16:15, skrevet rett inn: 8.37c i egen worktree, omvisningsteksten i sju deler» | «De sju delene er den nye omvisningen og erstatter G10 og G11, slik at spørsmål 22 er løst.» |
| Del 1 | «16:17, limt inn: omvisningen, del 1 av 6 (reglene og steg 1–3)» | Reglene og steg 1–3 |
| Del 2 | «16:18, gitt som fil: omvisningen, del 2 av 6 (steg 4–9 på oversikten)» | Én tittel per steg, steg 4–9, sorteringen av Retning |
| Del 3 | «16:45, gitt som fil: omvisningen, del 3 av 6 (steg 10–12, 19–21 og 22)» | Steg 10–12, 19–22 |
| Del 4 | «16:46, gitt som fil: omvisningen, del 4 av 6 (aksjesiden, steg 13–18)» | Steg 13–18 |
| Del 5 | «16:47, gitt som fil: omvisningen, del 5 av 6 (steg 23–29)» | Steg 23–29 |
| Del 6 | «16:49, gitt som fil: omvisningen, del 6 av 6 (byggingen)» | Byggingen, testene, regelen for ringene |
| 10b | «16:50, gitt som fil: notatene i omvisningen (10b), den sjuende delen» | Steg 20, notatene |
| Gruppens svar 08.12 kl. 16:55, steg 1 og 3 | «16:50, limt inn: svar på de tre åpne spørsmålene i 8.37c, og en liten story før den» | Boksen heter «Slik leser du signalet» og står øverst; svaret kl. 16:48 trekkes tilbake; 9b er egen story, nå 8.42 (9b), og steg 16 ringer boksen slik den er |
| Gruppens svar 08.12 kl. 17:44, steg 2 | «17:48, gitt som fil: svar på 8.41 og på vedtakene fra 05.–07.12» | U135, U136 og U139 føres som overtatt av 8.37c |
| Gruppens svar 08.12 kl. 21:43, steg 1–3 | Gitt som fil i scratchpad (`instruks-raskere-2143.txt`); føres i dagsfila av vinduet | Lave spørsmål og funn bygges med forslaget uten å vente («stående regel 08.12 kl. 21:43»); middels og høye legges fram (regel 25). 8.39 og 8.40 blir 8.39, og dag for dag, 9b, U144 og ordlista blir 8.42 |

Del 1 og 6 sier «seks deler». Beskjeden kl. 16:15 sier sju, og 10b er den
sjuende. Del 1, steg 1: «Erstatter tidligere beskjeder om omvisningen der de er
ulike.»

Svaret kl. 16:48 («overalt der omvisningsteksten sier «Slik leser du
signalet», skal det stå «Slik leser du tabellen» […] Appen endres ikke.») er
trukket tilbake av svaret kl. 16:55, steg 1. Den grå teksten i steg 10 leses
fortsatt fra «I år» til «ett år tilbake» (samme steg).

Instruksjonen fra 03.12 om hvor man kom fra er ikke sitert: et søk etter
«Vis meg rundt» i dagsfilene 03.12 og 04.12 fant den ikke ordrett, så det den
sa om omvisningen, står ikke her (regel 11). 8.41 er flettet i `11bdff84`, og
lenken «‹ Markedsoversikt», «‹ Børsometer» eller «‹ Min liste» står øverst på
aksjesiden (`src/templates/aksje.html`, `<a class="tilbake" …>`).

**Merk om klokkeslettene:** svaret «kl. 16:55» står under overskriften «16:50»
i dagsfila, og svaret «kl. 16:48» under «16:47». Spesifikasjonen bruker
klokkeslettet i selve svaret.

## Reglene

Fra del 1, steg 2, ordrett:

> - «Vis meg rundt» og «Første gang her?» fjernes. «Spill av omvisningen» heter «Omvisning» og står der «Vis meg rundt» sto. Åpner seg selv første gang, og valget huskes på maskinen.
> - Boksen står fast nede til høyre, knappene på samme sted i alle steg; boksen vokser oppover. Ringen tar med alt steget viser. Siste steg: Tilbake og Ferdig, med Ferdig på Nestes plass. Ingen pause midt i.
> - Boksen: én tittel, korte rader (merke – forklaring) eller små kort, og liten grå skrift nederst.
> - Ingen tellinger i teksten (antall aksjer, «x av y», indeksens endring), så den aldri strider mot siden (07.12). Bare faste tall (18, 20, 2 %, 1,5, 32 MNOK, fra parametrene) og eksemplene i steg 2 og 14.
> - Låst tekst. Navn, tall og merker (T -1, 3 av 3, ↓ Negativ, «Laget av KI», «Vis KI-tekst») hentes fra aksjen og dagen på skjermen, med de samme klassene som i appen. Mangler et tall, faller linja bort.
> - Steg 2 og aksjesiden bruker den øverste aksjen i tabellen.
> - Demoen har 29 steg, den ekte 28 (gruppen 07.12 kl. 09:40 kuttet fire tynne steg): demoens investorside er bare i demoen. Telleren regnes per versjon. I den ekte versjonen mangler demolinja i steg 1.

Fra del 2, steg 1: hvert steg har én tittel og ingen undertittel, og tittelen
er det første sitatet i steget.

Regelen for ringene, fra del 6, ordrett:

> Regel for ringene (gruppen 07.12 kl. 17:55, rådet anbefalte det): boksen står fast nede til høyre, så det ringede må ikke ligge under den. Omvisningen ruller siden så det ringede står et stykke ned, med sammenhengen over synlig (for eksempel kolonneoverskriftene), og ruller lenger, til det ringede står øverst, bare når boksen ellers dekker ringen. Ringer færre rader når det trengs.

Hva det betyr mot koden i dag (slått opp i `11bdff84`):

- **Boksen flytter seg i dag.** `vis()` i `src/static/hjelp.js` flytter boksen
  til venstre (`til-venstre`) eller øverst (`oeverst`) når den dekker det
  merkede (linje 689–708), og `stil.css` har de to klassene (linje 1642–1643).
  Etter regelen står boksen fast nede til høyre, og siden rulles i stedet.
- **Rullingen i dag** skjer bare når det merkede ikke synes helt
  (`OMVISNING.maaBla`, story 9.18, HE18), og da med det merkede øverst. Regelen
  over legger det ringede «et stykke ned», og øverst bare når boksen ellers
  dekker ringen.
- **Ringene:** i dag én ramme (`omvisning-merket`) eller en kolonne
  (`omvisning-kolonne`). Delene krever store ringer, flere små ringer i samme
  steg, og en gul ramme med lett gul bakgrunn rundt en hel kolonne (steg 8).
- **Telleren** «Steg 3 av 18» (`OMVISNING.teller`) står i dag over tittelen.
- **«Lukk»** står i dag i hvert steg (`omvisning-lukk`). Steg 3 nevner
  «Neste/Tilbake/Lukk», så den står videre (se spørsmål 22).

## Stegene

Nummer i demoen og i den ekte versjonen. «Fra appen» er det som hentes fra
siden eller koden når steget vises, aldri skrevet inn. «Ring» er det delene
sier. Hvor en verdi kommer fra, er slått opp i `11bdff84`; der et sted ikke
finnes ennå, står «nytt».

| Demo | Ekte | Side | Tittel | Ring | Fra appen, og hvorfra | Åpner, lukker, sorterer, setter tilbake | Hoppes over |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Oversikten | Velkommen til OSE Signal | ingen | 20 = `KVOTE`, 18 = `TAK`, 1 = `INDEKSKALL` (`src/valg.py` linje 51, 33, 52), 1 i reserve = `KVOTE − TAK − INDEKSKALL`; merkene T, B, I med klassene fra `_brikker.html` | – | nei; demolinja bare i demoen |
| 2 | 2 | Oversikten | Hvorfor skiller en aksje seg ut? | raden til den øverste aksjen | navn, styrke, retning (pil og ord), `trend_avvik`, `dagens_endring`, `standardavvik`, `volumforhold` fra den lagrede vurderingen (`Vurdering` i `src/vurderingsdata.py`, aldri regnet på nytt, AD-7); 50 = `MA_VINDU` (`src/signalberegning.py` linje 31) | – | se spørsmål 2 |
| 3 | 3 | Oversikten | Lurer du på noe? Trykk på ? | rundt hvert «?» på skjermen | – | åpner hjelpen for Signalstyrke til venstre uten å endre brukerens valg (`hjelpefelt-side` i sessionStorage), lukker den ved Neste, Tilbake og Lukk | ja, når hjelpen er av (se spørsmål 4) |
| 4 | 4 | Oversikten | Det viktigste først | overskriften, linja under, ingressen og «3 av 3»-linja | «2 eller 3 av 3» fra `terskel` og `ANTALL_SJEKKER`; pillen «3 av 3» med klassen fra siden | – | nei; «3 av 3»-raden faller bort uten linja |
| 5 | 5 | Oversikten | Tabellen: alle aksjene | «Aksjene» med Alle / Min liste og tabellen; liten ring rundt streken på én rad | stjernene og knappene med klassene fra siden | – | nei |
| 6 | 6 | Oversikten | Trykk på et selskap | ett navn | navnet fra tabellen | – | nei |
| 7 | 7 | Oversikten | Signalstyrke og retning | kolonnene Signalstyrke og Retning, overskriftene og de tre øverste radene | faste eksempler med klassene fra siden | – | nei |
| 8 | 8 | Oversikten | Sorter etter det som betyr noe for deg | små ringer rundt Selskap, Sluttkurs, Endring, Signalstyrke og Retning, og rundt linja «Sortert på … Standard rekkefølge»; gul ramme med lett gul bakgrunn rundt hele Endring-kolonnen | – | sorterer på Endring, størst oppgang øverst (`?sorter=endring&orden=synkende`, en ny side), setter sorteringen tilbake ved Neste | nei |
| 9 | 9 | Oversikten | Dagen med ord, av KI | hele boksen «Børsdagen kort fortalt» | merket «Laget av KI» og bryteren «Vis KI-tekst» fra siden | – | når boksen ikke står (som i dag) |
| 10 | 10 | Oversikten | Hvilken dag vil du se? | hele raden med knapper og dato | navnet på første knapp (`perioder.foerste_knapp`) | – | nei |
| 11 | 11 | Oversikten | Slo aksjene børsen? | hele boksen med tall, søyler og forklaring; liten ring rundt merket til aksjen fra steg 2 | 2 % = `GRENSE_STERK` (`src/boersometer.py` linje 85) | – | nei; den lille ringen faller bort uten merket |
| 12 | 12 | Oversikten | Aksjer appen henter fordi du har valgt dem | hele boksen «Dine egne aksjer» | 15 = `len(AKSJEUNIVERS)` (`src/kursdata.py` linje 41) eller `len(DEMOUNIVERS)` (`src/demo.py` linje 138), begge 15; 18 = `TAK`; «kl. 22» = `TIDSGRENSE` (`src/boersdag.py` linje 33) gjennom `tidsgrense()` | – | når boksen ikke står |
| 13 | 13 | Aksjesiden | Her er aksjen fra eksempelet | toppen av siden | styrke, retning og T, B, I fra aksjesiden | går til aksjesiden for aksjen i steg 2 | se spørsmål 2 |
| 14 | 14 | Aksjesiden | Hvorfor [navn] fikk [x av 3] | de tre kortene og Sum; små ringer rundt prikken i hvert kort | dag, navn, tallene i kortene; 2 % = `NOYTRALSONE`, 1,5 = `VOLUMFAKTOR`, 50 = `MA_VINDU` (`src/signalberegning.py` linje 31–36) | – | uten sjekker på siden (se spørsmål 2) |
| 15 | 15 | Aksjesiden | Kursgrafen: hva linjene betyr | hele kortet | 50 = `MA_VINDU`; merkene T, B, I grå uten tall (nytt) | – | nei |
| 16 | 16 | Aksjesiden | Signalet forklart, med og uten KI | hele boksen «Signalet forklart» slik den er (svaret kl. 16:55, steg 3) | merket «Laget av KI» og «Vis KI-tekst» fra siden | – | når boksen ikke står (som i dag) |
| 17 | 17 | Aksjesiden | Hva skjedde dag for dag? | kalenderen; små ringer rundt linja øverst, «Uka» og «… samlet» | et dagkort og et stiplet dagkort fra kalenderen | – | nei |
| 18 | 18 | Aksjesiden | Vil du vite hva som skjer i selskapet? | lenken til investorsiden | ↗ bare i den ekte; ulik grå tekst i demoen | – | se spørsmål 16 |
| 19 | – | `/investorside/[symbol]` | Slik ser det ut i demoen | ikke gitt (spørsmål 17) | symbolet til aksjen i steg 2 | går til `/investorside/[symbol]`; Neste går tilbake til aksjesiden | i den ekte; se spørsmål 16 |
| 20 | 19 | Aksjesiden | Notatene: skriv ned hva du tenker | notatkortet, eller skrivefeltet og knappene når aksjen ikke har kort | et lite notatkort med aksjens ekte tall; knappene med teksten de har i appen; «Lagre og følg med» bare når aksjen ikke har stjerne | – | se spørsmål 5 |
| 21 | 20 | Aksjesiden | Veien tilbake | lenken øverst | – | – | nei |
| 22 | 21 | Børsometer | Børsometeret: hele lista som et kart | overskriften, avsnittet, «Mål mot børsen» og «Slik leser du børsometeret» | – | går til `/boersometer` | nei |
| 23 | 22 | Børsometer | Bransjene: én rute per aksje | hele kartet; liten ring rundt ruta til aksjen fra steg 2 | symbolet til aksjen i steg 2 | – | nei |
| 24 | 23 | Børsometer | Se tallene som tabell | knappen og tabellen | et volumtall med ordet, som «2,97 (høyt)», fra tabellen | åpner og lukker tabellen (se spørsmål 11) | nei |
| 25 | 24 | Min liste | Min liste: bare aksjene med gul stjerne | fire små ringer: én gul stjerne, én tom stjerne, «Alle» og «Min liste» | – | går til `/min-liste?vis=alle` | se spørsmål 10 |
| 26 | 25 | Min liste | Mine notater: alltid for hånden | gul ring rundt panelet; liten ring rundt knappen | teksten på «Flytt»-knappen slik den står | åpner panelet på venstre side; lukker det og setter siden tilbake ved Neste | se spørsmål 5 og 6 |
| 27 | 26 | Følg en aksje | Følg flere aksjer | tittelen, søket, filtrene og sorteringen | 18 = `TAK`, 20 = `KVOTE`; full liste: `valg.FULL` | går til `/folg` | nei |
| 28 | 27 | Følg en aksje | Følg med ett trykk | overskriften og de øverste radene; små ringer rundt én «Følg» og ett «Utenfor målingen» | 18 = `TAK`, 32 = `GRENSE_MNOK` (`src/valg.py` linje 57) | – | se spørsmål 12 |
| 29 | 28 | Innstillinger | Innstillinger | de tre kortene | – | går til `/innstillinger`; Tilbake og Ferdig | nei |

Stegene 1–29 står i delene uten hull: del 1 har 1–3, del 2 har 4–9, del 3 har
10–12 og 19–22, del 4 har 13–18 og del 5 har 23–29. Bare 19 er bare i demoen,
så den ekte versjonen har 28 (del 3: «nummer 21 (20 i den ekte)»; del 5:
«nummer i demoen; i den ekte ett lavere»). Telleren regnes per versjon.

### Tekstene ordrett

Teksten i hvert steg er låst og står her ordrett fra delen. «[…]» er verdier
fra appen. Merknadene i parentes er gruppens og er ikke tekst i boksen. Steg 7
og linja om boksen i del 3 sier «Slik leser du signalet», som svaret kl. 16:55
sier.

**Steg 1–3 (del 1, steg 3):**

> 1 Velkommen (ingen ring): «Velkommen til OSE Signal» «Hvilke aksjer på Oslo Børs skilte seg ut i dag – og hvorfor?» «Hver børsdag sjekker appen tre ting:» tre kort med merket øverst: T +1 Trend «Hvilken vei kursen har gått over tid», B +1 Bevegelse «Svingte mer enn den pleier i dag», I +1 Interesse «Ble handlet mer enn vanlig». Rader: T +1 B +1 I +1, 3 av 3 «Alt grønt: opp på alle tre»; T -1 B -1 I -1, 3 av 3 «Alt rødt: ned på alle tre». «Jo flere som slår ut, jo mer har endret seg. Signalet sier hva som har skjedd – ikke hva du bør kjøpe eller selge.» Grått: «Kursene kommer fra EODHD, en tjeneste for børsdata. Gratisversjonen gir 20 kall om dagen: 18 aksjer, 1 til hovedindeksen og 1 i reserve. Du velger blant aksjene på Oslo Børs. KI kan forklare signalet med ord. Demo med oppdiktede selskaper.» (siste setning bare i demoen; 20, 18 og 1 fra KVOTE og TAK).

> 2 Eksempelet (ring: raden): «Hvorfor skiller en aksje seg ut?» «Et eksempel fra siste børsdag: [navn] fikk [x av 3] [retning].» Én linje per sjekk med merket: «Trend: kursen er [4,6 %] under snittet de siste 50 børsdagene.» «Bevegelse: den falt [5,5 %], mens den vanligvis svinger rundt [1,9 %].» «Interesse: det ble handlet [nesten 3 ganger] så mye som vanlig.» (0 gir «slo ikke ut»). «Alle tre slo ut, så signalstyrken er [3 av 3]. Alle pekte ned, så retningen er [↓ Negativ].» «Derfor er den verdt å se nærmere på: når flere sjekker slår ut samme dag, har noe endret seg mer enn vanlig for akkurat denne aksjen. Signalet sier hva som skjedde, ikke hva du bør gjøre.» «Slik forklarer du hvilken som helst aksje: se hvor mange av de tre som slo ut, og hvilken vei de peker.» Grått: «Trykk på [navn] i tabellen, så ser du de samme tre sjekkene med tallene bak.» Faste setningsformer, ingen KI.

> 3 Spørsmålstegnene (ring rundt hvert ? på skjermen; åpner hjelpen ved Signalstyrke til venstre, uten å endre brukerens valg, og lukker den ved Neste/Tilbake/Lukk; hoppes over når hjelpen er av): «Lurer du på noe? Trykk på ?» «Trykk på ? ved en overskrift for å få en forklaring. Her er hjelpen for Signalstyrke åpnet til venstre.» «Lukk: trykk på ? igjen, eller på «Lukk».» (? og Lukk vises som knappene i appen; gruppen 07.12 kl. 17:13: kortere) Grått: «Kan slås av under Innstillinger.»

**Steg 4–9 (del 2, steg 1):**

> 4 Børsdagen kort (ring: overskriften, linja under, ingressen og «3 av 3»-linja): «Det viktigste først» Overskriften – «hvor mange av aksjene som skilte seg ut siste børsdag, med 2 eller 3 av 3»; 3 av 3 – «disse slo ut på alle tre sjekkene». Grått: «Mangler noen aksjer tall i dag, står det under hvorfor.» Ingen tall i boksen (gruppen 07.12 kl. 01:40: «x av y» var uklart).

> 5 Tabellen (ring: «Aksjene» med Alle / Min liste og tabellen): «Tabellen: alle aksjene» «Skilte seg ut» – «2 eller 3 av 3 står øverst, med gul strek til venstre» (liten ring rundt streken på én rad); gul ★ – «gul stjerne: aksjen er i Min liste»; tom ☆ – «tom stjerne: ikke i Min liste. Trykk for å legge den til»; Alle – «alle aksjene appen følger»; Min liste – «bare dem med gul stjerne. Tallet på knappen er hvor mange». Grått: «Stjernen endrer ikke hvilke aksjer appen henter. Det velger du under «Dine egne aksjer».» (gruppen 06.12 kl. 23:53: vis stjernen med og uten gul)

> 6 Navnene (ring: ett navn): «Trykk på et selskap» navn med strek – «navnene med strek i tabellene»; rute – «rutene i Børsometeret, uten strek». «Trykk på et selskap for å gå rett til aksjesiden. Det virker overalt der et selskap står.» (gruppen 07.12 kl. 01:47 og 18:00; gjentas ikke i andre steg, bare «for eksempel [symbol]» i steg 23)

> 7 Signalstyrken og retningen (ring: kolonnene Signalstyrke og Retning, overskriftene og de tre øverste radene): «Signalstyrke og retning». Kort: T +1 «Slo ut opp», T -1 «Slo ut ned», I 0 «Slo ikke ut». Rader: 2 av 3 – «hvor mange som slo ut»; ↑ Positiv – «de som slo ut, gikk opp»; ↓ Negativ – «de som slo ut, gikk ned»; ↔ Blandet – «de dro hver sin vei»; – Ingen – «ingen slo ut». (Disse merkene er faste eksempler.) Grått (gruppens svar 07.12 kl. 01:19 og 09:40, rådet anbefalte det; ingen spådom, NFR-06; «hva som skjedde» står alt i steg 1 og 2): «De tre teller like mye. Forklaringen står alltid i boksen «Slik leser du signalet» på oversikten. Bruk signalet til å velge hvilke aksjer du vil se nærmere på: les aksjesiden og selskapets egne sider, og gjør din egen vurdering.»

> 8 Sorter og finn (omvisningen sorterer på Endring, størst oppgang øverst, og setter sorteringen tilbake ved Neste; små ringer rundt overskriftene Selskap, Sluttkurs, Endring, Signalstyrke og Retning, og rundt linja «Sortert på … Standard rekkefølge»; i tillegg en gul ramme med lett gul bakgrunn rundt hele Endring-kolonnen nedover, så man ser at den er sortert; ingen stor ring over radene): «Sorter etter det som betyr noe for deg» «Trykk på en overskrift for å sortere. Her er tabellen sortert på Endring.» Radene i tabellens rekkefølge: Selskap – «A til Å»; Sluttkurs – «høyest kurs øverst»; Endring – «størst oppgang øverst»; Signalstyrke – «3 av 3 øverst»; Retning – «Positiv øverst». Grått: «Trykk to ganger for motsatt vei. «Standard rekkefølge» tar deg tilbake: de som skilte seg ut, øverst.» Retning sorteres i dag alfabetisk; endres til Positiv, Blandet, Negativ, Ingen, med test som feiler først (gruppen 07.12 kl. 10:20, rådet anbefalte det). (gruppen 07.12 kl. 01:20: ringer rundt overskriftene)

> 9 Børsdagen kort fortalt (ring: hele boksen): «Dagen med ord, av KI» «Kort om dagen: børsen, aksjene som skilte seg ut, og bransjene.» Laget av KI – «skrevet av en språkmodell»; Vis KI-tekst – «av og på her, eller under Innstillinger». Grått: «Hvordan KI holdes i sjakk, ser du på aksjesiden.»

**Steg 10–12 (del 3, steg 1):**

> Boksen «Slik leser du signalet» får ikke eget steg (gruppen 07.12 kl. 09:40); overskriften på siden heter det, og steg 7 viser til den.

> 10 Dagen og perioden (ring: hele raden med knapper og dato): «Hvilken dag vil du se?» Tre kort: [Fredag] «Siste børsdag: heter «I dag», «I går» eller ukedagen»; 1 uke 1 mnd «En periode: endringen over hele perioden»; ‹ dato › «En annen dag: bla eller velg en dato». «Alt under følger valget: indeksen, tabellen og signalet.» Grått: «I år» er fra 1. januar, «1 år» de siste 12 månedene. Gratisversjonen av kursdataene går bare ett år tilbake.» (sjekk mot den tidligste datoen kalenderen tillater).

> 11 Hovedindeksen (ring: hele boksen med tall, søyler og forklaring): «Slo aksjene børsen?» mørk grønn og rød – «mørk søyle: 2 % eller mer, opp eller ned»; lys – «lys søyle: under 2 %»; stiplet linje i indeksens farge – «hovedindeksen»; grå strek – «0 %, ingen endring»; merket med ticker over en søyle (som i appen) – «trykk på merket over en søyle for å gå rett til aksjen» (én liten ring rundt merket til aksjen fra steg 2; gruppen 07.12 kl. 10:25 og 11:21). «Gapet mellom 0-streken og den stiplede linja er hvor mye indeksen endret seg. En søyle som går lenger opp enn den stiplede linja, gjorde det bedre enn indeksen. Tallet under indeksen sier hvor mange som gjorde det.» Grått: «Linja er rød når indeksen falt, og grønn når den steg.»

> 12 Dine egne aksjer (ring: hele boksen «Dine egne aksjer», med tabellen, «+ Følg en aksje» og teksten under; erstatter «Stjerne og Følg» og «Statusen»): «Aksjer appen henter fordi du har valgt dem» «Appen starter med 15 aksjer. Her legger du til dine egne, opptil 18 i alt. De får merket «Egen».» (15 og 18 fra koden; teksten skal stemme med linja «x egne · appen følger y av 18» i boksen) + Følg en aksje – «legg til en aksje»; Fjern – «ta ut en aksje du har lagt til»; Angre – «ombestemt deg? Angre før kl. 22». «Statusen ved hver aksje:» Venter på henting – «ny i dag. Tallene kommer etter kl. 22, når børsdagen er ferdig»; Tatt inn – «med i lista. Kursene kommer ved neste henting»; Hentet – «har fått tall og står i tabellen»; Fjernes ved hentingen – «tas ut etter kl. 22». Grått: «Er det 18 aksjer, må du fjerne en før du kan legge til en ny. Stjernen ★ er noe annet: den velger bare hva som står i Min liste.» (gruppen 07.12 kl. 01:32: enklere språk) Tallene og klokkeslettet fra appen; sjekk mot koden.

**Steg 13–18 (del 4, steg 1, «Samme aksje som i steg 2»):**

> 13 Aksjesiden (ring: toppen av siden): «Her er aksjen fra eksempelet» «Det samme du så i steg 2, nå på aksjens egen side:» [3 av 3] – «signalstyrken: alle tre sjekkene slo ut»; [retning] – «retningen: alle pekte ned»; [T][B][I] – «de tre sjekkene, én for hver». «Neste steg viser tallene bak hver sjekk.» Grått: «Nøkkeltallene øverst: sluttkurs, endring, signalstyrke og retning for dagen.»

> 14 Hvorfor [navn] fikk [x av 3] (ring: de tre kortene og Sum): «Her er tallene bak eksempelet fra steg 2. Hvert kort sammenligner [dag] med det vanlige for [navn]:» [T] – «Trend: kursen er [4,6 %] under snittet siste 50 dager. Mer enn 2 % under gir -1. Viser om noe har endret seg over tid.»; [B] – «Bevegelse: falt [5,5 %], mens den vanligvis svinger [1,9 %]. Viser om dagen var uvanlig.»; [I] – «Interesse: det ble handlet [2,97] ganger så mye som vanlig. Over 1,5 gir utslag. Viser om mange flere enn vanlig handlet, altså at mange reagerte.». «Sum: alle tre slo ut og pekte ned: [3 av 3] [retning]. Kursen over tid, dagen og handelen var uvanlige på samme dag. Derfor er den verdt å følge med på. Om det er tid for å kjøpe eller selge, sier ikke signalet: det må du vurdere selv.» (NFR-06; tilpasses dagens utfall) Små ringer rundt prikken i hvert kort. Grått: «Det grå feltet er det vanlige. Prikken med ring er dagen: havner den utenfor, slår sjekken ut.»

> 15 Kursgrafen (ring: hele kortet): «Kursgrafen: hva linjene betyr» blå linje – «kursen»; stiplet – «hovedindeksen»; grå T + brun linje – «Trend: snittet siste 50 dager. Kursen langt over eller under gir utslag»; grå B + lyst bånd – «Bevegelse: lyst bånd, vanlig sving. Kursen utenfor båndet gir utslag»; grå I + gul strek – «Interesse: gul strek i volumet. Søyle over streken gir utslag». Merkene grå uten tall. Grått: «Prikkene på kurslinja er dagene som skilte seg ut, i fargen for retningen, med gul ring ved 3 av 3. Hold musa over grafen for tallene hver dag.»

> 16 Signalet forklart (ring: hele boksen; oppsett fra 9b): «Signalet forklart, med og uten KI» Uten KI – «øverst: appen selv, etter reglene. Står alltid.»; Med KI (merket Laget av KI) – «under: en språkmodell forklarer de tre sjekkene med vanlige ord». «Slik holdes KI i sjakk:» 1 – «den får bare appens tall for aksjen og dagen»; 2 – «hvert tall sjekkes, og er merket med prikket strek»; 3 – «stemmer et tall ikke, eller står det «kjøp» eller «selg», vises ikke teksten»; Vis KI-tekst – «slå KI av og på her eller under Innstillinger. Signalet blir det samme.» Grått: «Modellen kjører lokalt på maskinen.»

> 17 Dag for dag (ring: kalenderen; små ringer: linja øverst, UKA, «… samlet»): «Hva skjedde dag for dag?» Et dagkort som i kalenderen – «hver børsdag: retningen, de tre merkene og signalstyrken. Trykk på en dag for hele siden den dagen.»; et stiplet dagkort «i ettertid» – «regnet ut fra kursene etterpå, ikke samme kveld. Signalstyrken er med, KI-teksten ikke.»; Øverst – «hvor mange ganger aksjen har hatt 3 av 3»; Uka – «til høyre: hvor mange dager den uka skilte seg ut»; Måneden samlet – «nederst: dagene som skilte seg ut, og hvor ofte hver sjekk slo ut». Grått: «Gul kant: dagen skilte seg ut. KI skriver bare samme kveld, aldri i ettertid, så den ikke finner på noe selv.»

> 18 Investorsiden (ring: lenken): «Vil du vite hva som skjer i selskapet?» «Signalet bygger bare på kurs og volum. Nyheter, rapporter og planer finner du hos selskapet selv.» Investorsiden (↗ bare i den ekte) – «selskapets egne sider med årsrapporter, kvartalstall og presentasjoner». Grått, ekte: «↗ betyr at selskapets egen side åpnes i et nytt vindu. Appen henter ingenting derfra.» Demo (knappen har ingen ↗): «I demoen åpnes en oppdiktet side i samme vindu. I den ekte versjonen står ↗, og selskapets egen side åpnes i et nytt vindu. Appen henter ingenting derfra.»

Steg 16 ringer boksen «Signalet forklart» slik den ser ut, med teksten fra del
4, til 8.42 (9b) er bygget (svaret kl. 16:55, steg 3). «Oppsett fra 9b»
gjelder ikke 8.37c.

**Steg 19–22 (del 3, steg 1):**

> 19 Bare i demoen: omvisningen åpner /investorside/[symbol]: «Slik ser det ut i demoen» «Slik kan en investorside se ut. Denne er oppdiktet.» Grått: «Neste tar deg tilbake til aksjesiden.» (steg 18 forklarer den ekte versjonen)

> 20 Notatene: «Notatene: skriv ned hva du tenker», ellers som blokka om notatene i omvisningen, etter at notatene er bygget om.

Blokka er 10b, ordrett:

> - Aksjesiden, «Notatene: skriv ned hva du tenker» (ring: notatkortet, eller skrivefeltet og knappene når aksjen ikke har kort): «Kom tilbake senere, så ser du hva som skjedde etterpå.» Et lite notatkort som i appen, med aksjens ekte tall: hver linje med dato, retning og «x av 3» for den dagen, «Etterpå» fra første notat, og «Signalet nå:». Notattekstene i eksempelet er korte og nøytrale («Skilte seg ikke ut, men vil følge med.»), og påstår ingenting om kursen som ikke står i appen. Så: Lagre notatet – «lagrer teksten med dato og signal for dagen siden viser»; Lagre og følg med – «lagrer og setter stjerne i Min liste» (vises ikke når aksjen alt har stjerne); Legg til – «ny linje med dato i samme kort». Grått: «Ett kort per aksje. Slett fjerner hele kortet. Notatene lagres bare på denne maskinen.»
> - Min liste har ikke lenger eget steg om notatene; det er slått sammen med «Mine notater» (se del 5 av omvisningsteksten).
> - Ordene skal være de samme som knappene i appen. Ingen omtale av tenkt kjøp eller salg noe sted i omvisningen.

> 21 Tilbake-lenken (ring: lenken): «Veien tilbake» «Øverst står siden du kom fra, for eksempel ‹ Markedsoversikt eller ‹ Børsometer. Trykk der for å gå tilbake.» (forutsetter blokka om tilbake-lenken)

> 22 Børsometeret (ring: overskriften, avsnittet, «Mål mot børsen» og «Slik leser du børsometeret»): «Børsometeret: hele lista som et kart» «Hele lista på ett blikk. Hvilke bransjer steg, og hvilke falt? Det står i overskriften.» Små bilder foran radene: noen ruter – «under: én rute per aksje, samlet etter bransje»; stiplet linje – «Mål mot børsen: slo aksjene hovedindeksen?»; to rammer – «Slik leser du børsometeret: fargene, rammene og størrelsen. Neste steg viser dem på kartet.»

**Steg 23–29 (del 5, steg 1):**

> 23 Bransjene (ring: hele kartet, og en liten ring rundt ruta til aksjen fra steg 2): «Bransjene: én rute per aksje». Tre kort: Fargen «grønn opp, rød ned; mørk = 2 % eller mer»; Størrelsen «jo mer handel enn vanlig, jo større (én dag); for en periode er alle like store»; Rammen «svart 2 av 3, gull 3 av 3». Grått: «Trykk på en rute, for eksempel [symbol], for å gå rett til aksjesiden.» Sjekk ordene mot «Slik leser du børsometeret».

> 24 Se tallene som tabell (omvisningen åpner og lukker den; ring: knappen og tabellen): «Se tallene som tabell» «Tallene bak kartet, samlet etter bransje.» [2,97 (høyt)] – «volum mot vanlig: lavt, vanlig eller høyt. 1,00 er som vanlig, over 1,5 kan Interesse slå ut»; gul strek (bare streken, uten ord) – «gul strek: aksjen skilte seg ut»; Se tallene som tabell ▲ – «trykk igjen for å lukke». Ingen grå linje.

> 25 Min liste (fire små ringer, ingen stor: én gul stjerne, én tom stjerne, «Alle» og «Min liste»): «Min liste: bare aksjene med gul stjerne» Alle – «alle aksjene appen følger»; Min liste – «bare aksjene med gul stjerne ★»; ☆ – «trykk på stjernen for å ta en aksje inn eller ut». Grått: «Min liste lagres på denne maskinen.» (resten står i steg 5)

> 26 Mine notater (omvisningen åpner panelet på venstre side, så boksen nede til høyre ikke dekker det; gul ring rundt panelet og en liten ring rundt knappen; panelet lukkes og settes tilbake ved Neste): «Mine notater: alltid for hånden» «Alle notatene dine samlet, uansett hvor du er i appen.» Mine notater – «åpner og lukker panelet»; Flytt til høyre (knappen i panelet, med den teksten den har) – «flytter panelet til den andre siden»; Innstillinger – «slå av notatene helt, så forsvinner knappen». Ingen grå linje. Test: panelet er lukket og står på brukerens side i steget etter.

> 27 Følg en aksje (ring: tittelen, søket, filtrene og sorteringen): «Følg flere aksjer» Søk – «navn eller ticker»; to filterknapper som på siden (en bransje og en omsetning) – «filtrer på bransje og omsetning»; sorteringsknappen som er valgt – «sorter lista». Full liste: samme tekst som appen viser øverst («Appen følger 18 aksjer, som er taket. …»). Grått, ekte: «Høyst 18 i alt, fordi gratisversjonen av kursdataene gir 20 kall om dagen. Du kan velge blant nesten alle aksjene på Oslo Børs.» Demo: siste setning «I demoen kan du velge blant noen få oppdiktede selskaper.» De to som er holdt utenfor (avvikling og fusjon) forklares bare i hjelpen bak ?; sjekk dem i ferdige_lister.py.

> 28 Lista (ring: overskriften og de øverste radene, ikke hele tabellen; små ringer rundt én Følg og ett «Utenfor målingen»): «Følg med ett trykk» «Lista viser alle aksjene på Oslo Børs du kan følge, mest omsatt først.» (demo: «alle demoselskapene du kan følge») Følg – «legger aksjen til»; Venter på henting – «kommer med neste henting» (demo: «… demoen henter ikke, så den blir stående»); Utenfor målingen – «handles lite, under 32 MNOK om dagen. Du kan følge den, men sjekkene er ikke prøvd ut på så lite handel»; ikke målt ennå – «omsetningen måles hver lørdag. Aksjen kan følges likevel.» (sjekk ordene mot lørdagsmålingen, 2.20). 18 og 32 fra parametrene.

> 29 Innstillinger, siste steg (ring: de tre kortene): «Innstillinger». Tre kort: ? «Vis hjelp: viser ? og knappen Omvisning»; Vis KI-tekst «KI-tekst: av eller på»; Notater «av eller på». Grått: «Valgene huskes på maskinen. Omvisningen finner du igjen under «Omvisning» øverst.» Knappene Tilbake og Ferdig.

### Oppslagene delene ber om

Slått opp i `11bdff84` 08.12 kl. 21:34–21:43. Ingenting er kjørt mot basen.

- **Steg 1, 20, 18 og 1:** `KVOTE = 20` (`src/valg.py` linje 51), `TAK = 18`
  (linje 33), `INDEKSKALL = 1` (linje 52). Reserven er 20 − 18 − 1 = 1. Stemmer
  med teksten.
- **Steg 10, den tidligste dagen kalenderen tillater:** `min` i datofeltet er
  `_foerste_valgbare` (`src/app.py` linje 1455–1460): dagen etter den første
  dagen i kursseriene i basen. Hver henting henter et helt år («Hvert kall
  henter et helt aar», `src/fetch_prices.py` linje 9; «gratisnivået gir ett
  år», `prd.md` linje 1087), og basen har etter en henting «nøyaktig radene i
  siste svar» (`prd.md` linje 1090). Kalenderen går altså om lag ett år
  tilbake i den ekte versjonen, og teksten stemmer. Demoen er ikke slått opp.
- **Steg 12:** 15 er `len(AKSJEUNIVERS)` i `src/kursdata.py` og
  `len(DEMOUNIVERS)` i `src/demo.py`, begge 15 (talt med Python i worktreen).
  18 er `TAK`. «kl. 22» er `TIDSGRENSE = time(22, 0)` (`src/boersdag.py`
  linje 33), og malene viser den med `tidsgrense()` (story 9.25, E2). Linja
  «x egne · appen følger y av 18» står i `src/templates/_egne.html` linje 15.
  Statusene i koden: «Hentet. Står i tabellen over.», «Tatt inn. Kursene
  kommer ved hentingen …», «Venter på henting {i kveld | neste børsdag}.» og
  «Fjernes ved hentingen …» (`_egne.html` linje 36–41). Se spørsmål 24.
- **Steg 14 og 15:** `NOYTRALSONE = 0.02`, `VOLUMFAKTOR = 1.5`, `MA_VINDU = 50`
  (`src/signalberegning.py` linje 31–36), og regelen er «over»: trend gir ±1
  når `abs(avvik) > 0.02`, interesse slår ut når forholdet er `> 1.5`
  (`trend` og `interesse` i samme fil). «Mer enn 2 % under gir -1» og «Over
  1,5 gir utslag» stemmer.
- **Steg 11 og 23, «2 %»:** `GRENSE_STERK = 2.0` (`src/boersometer.py`
  linje 85); søylene er mørke fra 2 % (`soeylestyrke` i `src/app.py`), og
  rutene sterke fra 2 % (`fargetrinn`). Stemmer.
- **Steg 23 mot «Slik leser du børsometeret»** (`src/templates/boersometer.html`,
  kortet med id `slik-leser`): kortet sier «Rødt er ned og grønt er opp, og jo
  mørkere, jo større.», «Den tykke rammen rundt ruta er mørk ved 2 av 3 […] og
  gul ved 3 av 3» og «Én dag: jo mer det ble handlet enn vanlig […] jo større
  rute. En periode: alle rutene er like store.» Fargen og størrelsen stemmer.
  Rammen sier «svart» og «gull» i steget og «mørk» og «gul» i kortet
  (spørsmål 14).
- **Steg 28 mot lørdagsmålingen (2.20):** lørdag og søndag måles først en
  gruppe på `KVOTE` aksjer med høyest median fra før helgen; en aksje uten
  rad er ikke i gruppa og måles «som før», og mandag til fredag går «aldri
  målt først» (`src/omsetning.py` linje 42–48; `spec-2-20-loerdagsmaalingen.md`
  linje 148–149 og 448–455). «Omsetningen måles hver lørdag» stemmer ikke for
  en aksje som ikke er målt (spørsmål 13).
- **Steg 27:** `src/ferdige_lister.py` linje 8–17: SCOIN er tatt ut fordi
  selskapet er under avvikling, og MULTI fordi en fusjon gjør det usikkert.
  `valg.FULL` er «Appen følger 18 aksjer, som er taket. Fjern en under «Dine
  egne aksjer», eller bytt ut en i Min liste, for å følge en annen.» (regnet av
  `TAK`, `src/valg.py`).
- **Steg 8, Retning i dag:** alfabetisk. `RETNINGSGRUPPER =
  tuple(sorted((POSITIV, NEGATIV, BLANDET, INGEN)))` (`src/markedsoversikt.py`
  linje 623), altså Blandet, Ingen, Negativ, Positiv, og første klikk er
  stigende (linje 621). Kommentaren sier «Retning er en gruppering i
  alfabetisk rekkefølge, A til Å først, ikke en rangering (NFR-06)» (linje
  610–611). Testen `test_retningene_i_alfabetisk_rekkefoelge`
  (`tests/test_markedsoversikt.py` linje 650–656) låser det. FR-102 i
  `prd.md` (linje 505–508) sier «Retning grupperes alfabetisk: Blandet, Ingen,
  Negativ og Positiv.», og `designregler.md` linje 275 sier «stigende (A til
  Å)» for Retning. Linja over tabellen og teksten for skjermleseren bruker
  `ordens_ord` (`src/templates/index.html` linje 15–17).
- **Steg 24:** tabellen står åpen fra start (`<details class="tallene" open>`,
  `boersometer.html`, story 8.23 tillegg 3), og merket er «▴» når den er åpen
  og «▾» når den er lukket (`stil.css` linje 1177–1178), ikke «▲».
- **Steg 26:** panelet finnes bare fra 1056 px (`NOTATPANEL.synlig`), og
  knappen er en lenke til `/min-liste#mine-notater` smalere. Siden panelet står
  på, og om det er åpent, ligger i localStorage (`ose-notatpanel-side`,
  `ose-notatpanel`). Står panelet til venstre, heter knappen «Flytt til
  høyre» (`NOTATPANEL.flyttTekst`).
- **Steg 18 og 19:** i demoen har bare de 15 en investorside, og boblen står
  ikke for de tre egne (`_investorboble.html`, story 8.35); `/investorside/<symbol>`
  svarer 404 for et symbol utenfor de 15 og i den ekte versjonen
  (`demoselskap` i `src/app.py`). I den ekte står boblen bare når
  `investorside(symbol)` gir en adresse.
- **Steg 21:** lenken finnes, men har ingen id (`aksje.html`,
  `<a class="tilbake" …>`). Ringen trenger et anker.
- **29 og 28 steg:** se over, «Stegene 1–29 står i delene uten hull».

## Det som endres utenfor omvisningen

1. **«Slik leser du tabellen» heter «Slik leser du signalet»** (svaret
   kl. 16:55, steg 1), og står øverst (spørsmål 8). Stedene i dag:
   `src/templates/index.html` (h2 med id `slik-leser`, linje 282, og
   kommentaren linje 239), `src/static/stil.css` (kommentaren linje 344),
   steget `slik-leser` i `src/hjelpetekster.py` (linje 1008, som tas bort med
   «Vis meg rundt»), `docs/hjelp.md` («Kortet «Slik leser du tabellen»», under
   oversikten), bildeteksten i `README.md` linje 26, og testene
   `test_app.py` linje 2342, `test_demo.py` linje 696, `test_utseende.py`
   linje 729, `test_halvfet_og_strek_8_32.py` og kommentarene i
   `test_docker.py`. En test som feiler først: navnet står likt i malen, i
   omvisningen (steg 7) og i `docs/hjelp.md`, og «Slik leser du tabellen» står
   ikke i noe brukeren ser.
2. **Retning sorteres Positiv, Blandet, Negativ, Ingen** (del 2, steg 8;
   gruppen 07.12 kl. 10:20), med en test som feiler først. Ukjent står sist i
   begge retninger, som før (spørsmål 9). Ordene «(A til Å)» og «(Å til A)»
   for Retning i `ordens_ord` byttes (spørsmål 9). FR-102 i `prd.md` rettes
   der den står, med en datert linje i `prd-endringslogg.md` (regel 19), og
   `designregler.md` får en datert linje.
3. **Knappen «Omvisning»** står i stripa der «Vis meg rundt» står i dag
   (`src/templates/_rundtur.html`, blokken `rundtur` i `_ramme.html`), med
   ikonet fra «Spill av omvisningen» (spørsmål 21).
4. **«Vis meg rundt» og tilbudet tas bort:** knappen `vis-meg-rundt`, stegene
   per side (`rundturer()`, `MAKS_STEG`, `GJENTATT_I_OMVISNINGEN`,
   `aksje_uten_sjekker`), `OMVISNING.TILBUDET` («Første gang her? «Vis meg
   rundt» viser deg denne siden, ett steg om gangen.»), `tilby()`,
   `videre()`, `tilNavnene()`, lenken «Spill av hele omvisningen» og
   `.omvisning-tilbud` i `stil.css`. I stedet åpner omvisningen seg selv
   første gang (spørsmål 20).
5. **Teksten under «Hjelp» i Innstillinger** (`innstillinger.html` linje 25)
   sier i dag «Av skjuler også «Vis meg rundt» og «Spill av omvisningen».»
   Forslag: «Av skjuler også knappen «Omvisning».» Steget «Hjelp» i
   `rundturer()` (linje 1076–1080) har samme ordene og tas bort med stegene.
6. **Ankrene** som stegene ringer, og som ikke finnes: lenken øverst på
   aksjesiden, de små ringene (en stjerne, en strek, et merke over en søyle,
   ruta, prikken i hvert sjekkort, «Følg», «Utenfor målingen», linja «Sortert
   på …»), og de grå merkene T, B og I i kursgrafen (steg 15).

## G10, G11 og spørsmålene i spec-8-37

- **G10 og G11** (tekstene for «Mine notater» og «Notatene») er erstattet av
  steg 20 og 26 (beskjeden kl. 16:15). **Akseptkriterium 24–27** er erstattet
  av akseptkriteriene her. **Spørsmål 15 og 16** gjaldt «Vis meg rundt» og
  steget «Notatene» i Min liste, som ikke finnes i den nye omvisningen.
  **Spørsmål 22** er løst av beskjeden kl. 16:15.
- Nå, med denne spesifikasjonen, får spec-8-37 en linje ved spørsmål 22 og i
  tabellen «Delene etter svaret». Ved byggingen får G10, G11, spørsmål 15 og
  16 og akseptkriterium 24–27 hver en Rettet-linje som viser hit.

## Akseptkriteriene

Tekstene er låst og står i «Tekstene ordrett». Der et spørsmål under står
åpent, gjelder forslaget når gruppen har sagt ja.

### Boksen og knappene

1. Boksen står fast nede til høyre i alle steg, og «Tilbake», «Neste» og
   «Lukk» står på samme plass målt fra bunnen og høyre kant i hvert steg ved
   1366×768 og 1920×1080. Boksen vokser oppover.
2. Siste steg har «Tilbake» og «Ferdig», og «Ferdig» står der «Neste» står i
   de andre stegene.
3. Hvert steg har én tittel (det første sitatet i steget), korte rader med et
   merke og en forklaring eller små kort, og liten grå skrift nederst der
   steget har det.
4. Telleren regnes per versjon: 29 steg i demoen og 28 i den ekte når alt
   finnes på sidene (spørsmål 3).
5. Ingen tekst i boksen har en telling fra siden (antall aksjer, «x av y» fra
   siden, indeksens endring). Tallene som står, er de faste (18, 20, 1, 15,
   2 %, 1,5, 50, 32 MNOK, kl. 22) regnet av konstantene i tabellen over, og
   eksemplene i steg 2, 14 og 20 fra siden.
6. Navn, tall og merker hentes fra siden eller fra den lagrede vurderingen,
   med de samme klassene som i appen. Mangler et tall, står ikke linja.

### Ringene og rullingen

7. Hvert steg ringer det tabellen sier, med store og små ringer.
8. Ved 1366×768 og 1920×1080 ligger ingen liten ring og ingen del av en ring
   rundt en knapp eller et merke under boksen. En stor ring rundt en hel
   tabell kan gå under boksen nederst.
9. Siden rulles så det ringede står et stykke ned med sammenhengen over
   synlig, og lenger, til det ringede står øverst, bare når boksen ellers
   dekker ringen.

### Stegene som gjør noe

10. Steg 3 åpner hjelpen for Signalstyrke til venstre fra 1056 px, uten å
    endre `hjelpefelt-side` i sessionStorage, og lukker den ved «Neste»,
    «Tilbake», «Lukk» og Esc.
11. Steg 8 viser tabellen sortert på Endring, størst oppgang øverst, med den
    gule rammen rundt kolonnen, og etter «Neste» (og «Tilbake», «Lukk», Esc,
    spørsmål 18) står tabellen i standardrekkefølgen.
12. Steg 2, 11, 13, 14, 23 og stegene på aksjesiden bruker den samme aksjen:
    den øverste i tabellen på oversikten (spørsmål 2).
13. Steg 19 står bare i demoen, går til `/investorside/[symbol]`, og «Neste»
    går tilbake til aksjesiden.
14. Steg 24 viser tabellen i børsometeret åpen og lar den stå slik brukeren
    hadde den etter steget (spørsmål 11).
15. Steg 26 åpner panelet på venstre side fra 1056 px. I steget etter er
    panelet lukket og står på brukerens side, og `ose-notatpanel` og
    `ose-notatpanel-side` i localStorage er som før steget.

### Knappen og første gang

16. «Vis meg rundt», «Spill av omvisningen» og «Første gang her?» står ikke i
    noen mal, i `hjelp.js`, i `hjelpetekster.py` eller i `docs/hjelp.md` og
    README-en som noe appen har.
17. Knappen «Omvisning» står i stripa der «Vis meg rundt» sto, når «Vis
    hjelp» er på, og ikke når den er av.
18. Omvisningen åpner seg selv første gang, og at den er vist, huskes, så den
    ikke åpner seg igjen (spørsmål 20).

### Endringene utenfor omvisningen

19. Boksen på oversikten heter «Slik leser du signalet», og navnet er likt i
    malen, i steg 7 og i `docs/hjelp.md`.
20. Første klikk på Retning gir Positiv, Blandet, Negativ, Ingen, og andre
    klikk den motsatte veien; Ukjent står sist i begge.
21. Teksten under «Hjelp» i Innstillinger nevner «Omvisning», ikke «Vis meg
    rundt» eller «Spill av omvisningen».

### Det som ikke skal skje

22. Ingen tekst i omvisningen nevner tenkt kjøp eller salg.
23. Ingen tekst i omvisningen har et ord fra rådlista utenom unntakene gruppen
    godtar (spørsmål 1).
24. Omvisningen gjør ingen nettkall og skriver ingenting til basen. Brukerens
    valg (hjelpen, panelet, sorteringen, Min liste) er som før når omvisningen
    lukkes.

## Testplanen

Alle tester under skal feile før rettingen, og det føres hvor mange som
feilet. Ingen test rører `data/db/ose.db` (regel 22), og ingen gjør nettkall
(AD-8).

### Tester som feiler først

| Hva | Hvordan | Ville feilet hvis |
|---|---|---|
| Ankrene | For hvert steg i demoen og i den ekte testbasen finnes hvert anker og hver lille ring på siden steget står på | et anker manglet, som lenken øverst på aksjesiden i dag |
| Knappenes plass | I nettleseren: avstanden fra «Neste» til høyre kant og bunnen er lik i alle steg | boksen flyttet seg, som `til-venstre` og `oeverst` i dag |
| Tallene mot siden | Tallene i steg 2 og 14 er de samme som aksjesiden viser for aksjen; 15, 18, 20, 1, 2 %, 1,5, 50, 32 og kl. 22 er regnet av konstantene (en test bytter konstanten og ser teksten endre seg) | et tall var skrevet inn |
| 29 og 28 steg | `omvisningen(demo=True)` har 29 steg, `demo=False` 28, og steg 19 bare i demoen | et steg manglet eller var dobbelt |
| «Vis meg rundt» borte | Ingen mal, `hjelp.js`, `hjelpetekster.py`, `docs/hjelp.md` eller README-en har «Vis meg rundt», «Spill av omvisningen» eller «Første gang her?» som noe appen har | en av dem sto igjen |
| Navnet på boksen | «Slik leser du signalet» i `index.html`, i steg 7 og i `docs/hjelp.md`; «Slik leser du tabellen» ingen steder brukeren ser | navnet var ulikt ett sted |
| Retning | `sorter` gir Positiv, Blandet, Negativ, Ingen ved første klikk, motsatt ved andre, Ukjent sist i begge | rekkefølgen var alfabetisk |
| Panelet i steg 26 | Med Node og i nettleseren: etter steg 26 er panelet lukket, på brukerens side, og localStorage er som før | panelet sto åpent eller til venstre |
| Hjelpen i steg 3 | Etter steg 3 er hjelpen lukket, og `hjelpefelt-side` er som før | hjelpen sto åpen, eller brukerens side ble endret |
| Sorteringen i steg 8 | Etter steg 8 er adressen uten `sorter` | sorteringen sto igjen |
| Rådordene | Alle tekstene i omvisningen går gjennom `tests/test_raadordene_9_12.py` | et råd slapp gjennom |

### Nettlesertesten

For hvert steg i demoen, ved 1366×768 og 1920×1080: ingen liten ring og ingen
del av en ring rundt en knapp eller et merke ligger under boksen; en stor ring
rundt en hel tabell kan gå under boksen nederst (del 6). Testen måler også
knappenes plass (akseptkriterium 1).

**Hvordan den kjøres:** som `tests/test_hjelpefeltet.py` (story 8.0f). Siden
lages av Flasks testklient mot testbasen og skrives til en midlertidig mappe
med `src/static/`, og Edge eller Chrome uten hode åpner den med `file://` og
`--dump-dom`, i en iframe like bred som størrelsen testen gjelder, uten
server, uten port og uten noe fra nettet (`--proxy-server=127.0.0.1:9`,
`--host-resolver-rules`). Et testskript på siden trykker «Neste» og sender
målingene som JSON til rammen. Omvisningen går mellom sider, så testen lager
én fil per side og tilstand (oversikten, oversikten sortert, aksjesiden,
investorsiden, børsometeret, Min liste, «Følg en aksje», Innstillinger), og
setter omvisningens tilstand i sessionStorage før skriptet starter. Høyden
settes i iframen, fordi vinduet uten hode ikke blir akkurat så stort som
bedt om.

- **Lokalt:** `uv run pytest tests/test_omvisningen_8_37c_nettleser.py -q`
  (navnet er et forslag). Uten Edge eller Chrome hoppes testen over lokalt.
- **I CI:** i jobben `pytest`, som `test_hjelpefeltet.py`, som feiler i
  stedet for å hoppes over når nettleseren mangler (`CI` er satt).
- **Tiden:** ikke målt. Et anslag: rundt 8 sidetilstander × 2 størrelser = 16
  oppstarter av nettleseren, og med noen sekunder per oppstart 1–3 minutter.
  Jobben `pytest` har 25 minutter og bruker i dag om lag 13–15 (894,96 s på
  grenen for 8.41, dagsfila 08.12 kl. 19:40). Tiden måles ved byggingen og
  føres i PR-en.

Logikken i `hjelp.js` (telleren, `fortsett`, hvilke steg som hoppes over,
panelet og hjelpen) testes med Node, som i `tests/test_omvisningen_8_25.py`
(`TestLogikkenMedNode`), og hoppes over når Node ikke finnes. Om Node finnes
på maskinen i CI, er ikke sjekket i denne omgangen.

### Eldre tester som må endres

Talt med `grep`, ikke lest én for én (antall `def test_` i fila i parentes):

- `tests/test_vis_meg_rundt_8_9.py` (9) og `tests/test_vis_meg_rundt_8_26.py`
  (147): låser «Vis meg rundt», `rundturer()`, `MAKS_STEG`, tilbudet og
  stegene per side. Det meste tas bort eller skrives om.
- `tests/test_omvisningen_8_25.py` (34): sidene, telleren, `fortsett`,
  tilbudet og rådordene (`test_ingen_tekst_gir_raad`, linje 233–245, med
  `RAADSORD` uten unntak).
- `tests/test_notatpanel_8_27.py` (43), `tests/test_rettingene_9_18.py` (15),
  `tests/test_ux_svarene_9_25.py` (12), `tests/test_neste_henting.py` (22),
  `tests/test_hoppene_8_36.py` (16), `tests/test_innstillinger.py` (16),
  `tests/test_demoen_med_18_8_35.py` (45), `tests/test_raadordene_9_12.py`
  (4): har stegene, knappene eller tekstene i seg.
- `tests/test_app.py` og `tests/test_markedsoversikt.py`: Retning og «(A til
  Å)».
- `tests/test_app.py`, `tests/test_demo.py`, `tests/test_utseende.py`,
  `tests/test_halvfet_og_strek_8_32.py`, `tests/test_funnene_8_23.py`:
  «Slik leser du tabellen».
- `tests/test_boersometer.py`, `tests/test_designforslaget.py`,
  `tests/test_readme_runden_9_32.py`: nevner «Vis meg rundt» eller «Spill av
  omvisningen».
- **Avtrykkene i `tests/test_docker.py`:** `AVTRYKK_BAK_BILDET`,
  `AVTRYKK_BAK_AKSJESIDEN`, `AVTRYKK_BAK_DE_NYE_BILDENE` og de andre er regnet
  av filene bildene bygger på (`FILENE_BAK_*`, med malene, `hjelp.js` og
  `stil.css`), og regnes på nytt i samme commit som endrer filene, som i 8.41.
  `docs/appen/vis-meg-rundt-demo.png` står i `DE_NYE_BILDENE` (spørsmål 25).

## Dokumentene

- `docs/hjelp.md` (levende, regel 19): «Hva er «Vis meg rundt»?» skrives om
  til omvisningen, «Hva er «Innstillinger»?» nevner «Omvisning», og kortet
  heter «Slik leser du signalet».
- `README.md`: linje 13, 14 og 107 nevner «Vis meg rundt» og «Spill av
  omvisningen», og bildeteksten linje 26 «Slik leser du tabellen». Rettes i
  samme commit som koden (regel 19).
- `docs/ux-logg.md`: U135, U136 og U139 får statusen overtatt av 8.37c (svaret
  kl. 17:44, steg 2), og funnene fra nettlesertesten føres (spørsmål 26).
- `epics.md` (8.37c) og `sprint-status.yaml`.
- `prd.md` (levende) og `prd-endringslogg.md`: FR-109 beskriver «Vis meg
  rundt», «Spill av omvisningen» og tilbudet (linje 647–673, og radene i §2
  linje 234–236). FR-102 sier at Retning grupperes alfabetisk (linje 505–508).
  Begge rettes der de står, med en datert linje under «Endringer etter 12.11».
- `designregler.md`: en datert linje om rekkefølgen for Retning.
- `docs/skjermene.md`: linja for 8.37c, og hvilke bilder som viser «Vis meg
  rundt».
- `docs/appen/bilder.md`: bildeteksten for `vis-meg-rundt-demo.png`
  (spørsmål 25).
- `spec-8-37-ombyggingen-av-notatene.md`: Rettet-linjene for G10, G11,
  spørsmål 15 og 16 og akseptkriterium 24–27.

## Det som ikke gjøres

- Bildene i `docs/appen/` tas til slutt, når gruppen har godkjent omvisningen
  (del 6, 07.12 kl. 01:13).
- KI-oppsettet i «Signalet forklart» bygges i 8.42 (9b) (svaret kl. 16:55,
  steg 3, og svaret kl. 21:43, steg 1). Steg 16 ringer boksen slik den er.
  *Rettet 2026-12-10 (spørsmål 29 i 8.38):* 9b er flyttet til 8.38 (del 3, gruppens svar 09.12 kl. 19:34) og flettet i #210. 8.42 er dag for dag, U144 og ordlista.
- 8.38, 8.39 og 8.42 og de andre vedtakene fra 05.–07.12 hører ikke hit
  (svarene kl. 17:44 og 21:43).
- Ingen API-kall, ingen modell, ingen migrasjon. Den ekte versjonen,
  kveldsjobben, basen og databasekopiene røres ikke.

## Størrelsen, rekkefølgen og delingen

Storyen er stor. Den rører `hjelp.js` (boksen, ringene, rullingen, stegene
som går mellom sider og tilstander), `hjelpetekster.py` (en ny datamodell for
stegene med rader, kort og verdier fra appen), `app.py` (verdiene for steg 2
på oversikten og et anker per steg), seks maler, `stil.css`, sorteringen i
`markedsoversikt.py`, og rundt 15 eldre testfiler med til sammen over 300
tester. Anslag, ikke målt: 2 000–3 500 linjer endret i kode og tester, og en
ny nettlesertest.

Rekkefølgen for byggingen:

1. Testene som feiler først (tabellen over).
2. Navnet på boksen og sorteringen av Retning, hver i egen commit.
3. Boksen fast nede til høyre, ringene og rullingen, knappen «Omvisning», at
   den åpner seg selv første gang, og at «Vis meg rundt» og tilbudet er borte.
4. Steg 1–12 på oversikten, så 13–21 på aksjesiden og investorsiden.
5. Steg 22–29.
6. Nettlesertesten, de eldre testene og avtrykkene.
7. Dokumentene, og Rettet-linjene i spec-8-37.
8. Én runde med fire roller, regel 25, og fletting låst til head-en når CI er
   grønn, utenom pausene, senest lørdag 12.12.

**Forslag: to PR-er,** 8.37c-1 med punkt 1–4 (steg 1–21 og alt det felles) og
8.37c-2 med steg 22–29. Første PR kan flettes for seg: omvisningen ender da
på steg 21 med «Ferdig», og 22–29 føres som videre arbeid i `ux-logg.md`, som
del 6 sier. Telleren er da 21 i demoen og 20 i den ekte, og testen for 29 og
28 kommer i 8.37c-2. Se spørsmål 28.

## Til gruppen før flettingen

*Lagt til 2026-12-08 (gruppens svar kl. 22:20 på spørsmål 1 og 2):* de nye
ordene og setningsformene, samlet så gruppen kan lese dem før flettingen.
Alle er skrevet så `tests/test_raadordene_9_12.py` ikke stopper dem.

**De nye ordene (spørsmål 1).** Til venstre den låste teksten, til høyre den
nye.

| Steg | Låst tekst | Ny tekst |
|---|---|---|
| 2 | «Derfor er den verdt å se nærmere på: når flere sjekker …» | «Derfor skiller den seg ut: når flere sjekker …» (resten som før) |
| 14 | «Derfor er den verdt å følge med på. Om det er tid for å kjøpe eller selge, sier ikke signalet: det må du vurdere selv.» | «Derfor skiller den seg ut. Signalet sier ikke om det er tid for å kjøpe eller selge: det må du vurdere selv.» *Rettet 2026-12-09 (gruppens svar kl. 11:20):* var «Signalet sier ikke hva du bør gjøre: det må du vurdere selv.» |
| 15 | «Hold musa over grafen for tallene hver dag.» | «Før musa over grafen for å se tallene hver dag.» Funnet ved byggingen: «hold» står på rådlista (`RAAD` i `ki_kontroll.py`, «hold(?:e\|er)?\b»). *Rettet 2026-12-09 (gruppens svar kl. 01:35 på G7):* var «Pek på grafen med musa for tallene hver dag.» |
| 17 | «Gul kant: dagen skilte seg ut.» | «Gul kant: 3 av 3 den dagen.» *Lagt til 2026-12-09 (gruppens svar kl. 01:35 på G5):* kanten står bare ved 3 av 3. |
| 20 | eksempelteksten «Skilte seg ikke ut, men vil følge med.» | står som gruppen skrev. *Rettet 2026-12-09 ved byggingen:* rådordtesten fra 9.12 stopper den ikke, fordi «ikke» står foran i samme setning, så spørsmål 1 tok den med ved en feil. Gruppens svar 09.12 kl. 01:35 på G6: står, fordi det er brukerens egne ord i et notat. *Rettet 2026-12-10 (spørsmål 29 i 8.38):* svaret på G6 er trukket tilbake i tillegg 2 til 8.38 (AK46, gruppens gjennomgang 09.12): eksempelnotatet er «Ser på den igjen senere.» |
| 20 | raden «Lagre og følg med – …» | står, som merke tegnet som knappen i appen (unntaket for knappenavnet) |
| 28 | tittelen «Følg med ett trykk» | «Følg en aksje med ett trykk» |
| 22 | «Hvilke bransjer steg, og hvilke falt? Det står i overskriften.» | «… Det står over hver bransje.» *Lagt til 2026-12-09 (gruppens svar kl. 01:35 på G16).* |
| 28 | raden «[Følg] – legger aksjen til» i et bytte (`/folg?bytt=…`) | «[Bytt inn] – legger aksjen til i stedet for den du bytter ut», med ordet knappen på radene har. *Lagt til 2026-12-09 (gjennomgangen av rettingene, TH8, stående regel 08.12 kl. 21:43).* Godkjent i gruppens svar 09.12 kl. 11:12. Etter R5 lukkes omvisningen på `/folg?bytt=…`, så raden vises ikke i omvisningen nå; den står, fordi den er godkjent og ikke skader. |
| 28 | raden «[Følg] – legger aksjen til» med full liste | raden «Lista er full» (tegnet som i appen) – «Appen følger 18 aksjer, som er taket. Fjern en under «Dine egne aksjer», eller bytt ut en i Min liste, for å følge en annen.» (`valg.FULL`, som siden viser). *Lagt til 2026-12-09 (gruppens svar kl. 01:35 på G15).* |
| 27 | avsnittet `valg.FULL` med full liste | tatt ut, fordi steg 28 har raden «Lista er full» med den samme teksten. Ingen ny tekst. *Lagt til 2026-12-09 (gruppens svar kl. 11:12 på R6).* |

**Setningsformene i steg 2, 13 og 14 (spørsmål 2).** [n] er antallet som slo
ut, og verdiene kommer fra den lagrede vurderingen. Ved 3 av 3 og Negativ er
setningene de låste.

- *Steg 2, styrken:* 3: «Alle tre slo ut, så signalstyrken er [3 av 3].» ·
  2: «To av tre slo ut, så signalstyrken er [2 av 3].» · 1: «Én slo ut, så
  signalstyrken er [1 av 3].» · 0: «Ingen slo ut, så signalstyrken er [0 av
  3].»
- *Steg 2, retningen:* Positiv: «Alle pekte opp» (3), «Begge pekte opp» (2),
  «Den pekte opp» (1), «…, så retningen er [↑ Positiv].» · Negativ: det samme
  med «ned» og [↓ Negativ] · Blandet: «De dro hver sin vei, så retningen er
  [↔ Blandet].» (*Rettet 2026-12-09, AKF5:* «dro», som forslaget gruppen
  godkjente og steg 7.) · Ingen: «Ingen pekte noen vei, så retningen er [– Ingen].»
- *Steg 2, sjekkene:* «Trend: kursen er [x %] over/under snittet de siste 50
  børsdagene.» · «Bevegelse: den steg/falt [x %], mens den vanligvis svinger
  rundt [y %].» · «Interesse: det ble handlet [nesten 3 ganger] så mye som
  vanlig.» En sjekk med 0 gir «Trend: slo ikke ut.» (og tilsvarende).
  *Lagt til 2026-12-09 (gjennomgangen av rettingene, AKF3):* en dag uten
  endring gir «Bevegelse: sto stille, mens den vanligvis svinger [y %].»
- *Steg 2, «Derfor skiller den seg ut: …»* står bare ved 2 eller 3 av 3.
- *Steg 13:* [styrke] – «signalstyrken: alle tre sjekkene slo ut» / «to av tre
  sjekkene slo ut» / «én av tre sjekkene slo ut» / «ingen av sjekkene slo
  ut»; [retning] – «retningen: alle pekte ned» / «begge pekte opp» / «den
  pekte ned» / «de dro hver sin vei» / «ingen slo ut».
- *Steg 14, kortene:* «Trend: kursen er [x %] over/under snittet siste 50
  dager. Mer enn 2 % over gir +1 / under gir -1. …» · «Bevegelse: steg/falt
  [x %], mens den vanligvis svinger [y %]. …» · «Interesse: det ble handlet
  [x] ganger så mye som vanlig. Over 1,5 gir utslag. …» *Lagt til
  2026-12-09 (AKF3):* en dag uten endring gir «Bevegelse: sto stille, mens den
  vanligvis svinger [y %]. Viser om dagen var uvanlig.»
- *Steg 14, Sum:* «Sum: alle tre slo ut og pekte ned: [3 av 3] [retning].» /
  «Sum: to av tre slo ut og pekte opp: …» / «Sum: to av tre slo ut, i hver sin
  retning: …» / «Sum: én slo ut og pekte ned: …» / «Sum: ingen slo ut: …».
  Så: 3: «Kursen over tid, dagen og handelen var uvanlige på samme dag.» ·
  2: «[A] og [B] var uvanlige på samme dag.» · 1: «[A] var uvanlig.» (A og B
  er «Kursen over tid», «Dagen» og «Handelen» etter sjekken) · 0: ingen
  setning. Ved 2 eller 3 av 3: «Derfor skiller den seg ut.» Alltid: «Signalet
  sier ikke om det er tid for å kjøpe eller selge: det må du vurdere selv.»
  (*Rettet 2026-12-09, gruppens svar kl. 11:20:* var «Signalet sier ikke hva
  du bør gjøre: det må du vurdere selv.»)
- Er den øverste aksjen uten vurdering, brukes den første med vurdering i
  tabellen. Finnes ingen, hoppes steg 2, 13 og 14 over.

## Spørsmål til gruppen

Hvert spørsmål har en grad og et forslag. Middels og høyt står åpne til
gruppen har svart (regel 25). De lave har svaret «stående regel 08.12
kl. 21:43»: forslaget bygges uten å vente (gruppens svar kl. 21:43, steg 2).
Der det var usikkert om et spørsmål var lavt, står det som middels.

1. **Rådordene i den låste teksten. (høy)** `tests/test_raadordene_9_12.py`
   bruker rådlista fra `src/ki_kontroll.py` (`RAAD`, linje 890–915, med
   «verdt» og «følg … med» fra story 10.10), og godtar et treff bare når
   «ikke» står foran i samme setning, eller når det er knappenavnet «Lagre og
   følg med» i en `<button>`. Disse stedene stoppes: steg 2 «Derfor er den
   verdt å se nærmere på»; steg 14 «Derfor er den verdt å følge med på» og
   «Om det er tid for å kjøpe eller selge, sier ikke signalet» («ikke» står
   etter); steg 20 eksempelteksten «Skilte seg ikke ut, men vil følge med.»
   og raden «Lagre og følg med –» i boksen; steg 28 tittelen «Følg med ett
   trykk». `test_ingen_tekst_gir_raad` i `tests/test_omvisningen_8_25.py`
   bruker en strengere liste uten unntak, og stopper også «handlet»,
   «handles», «bør» og «kjøpe eller selge» i steg 1, 2, 14 og 28.
   *Forslag:* (a) omvisningen sjekkes med reglene fra 9.12, ikke den
   strengere lista; (b) knappenavnet «Lagre og følg med» godtas også som merke
   i boksen; (c) gruppen gir nye ord for de fire andre, for eksempel «Derfor
   skiller den seg ut:» (steg 2), «Derfor skiller den seg ut. Signalet sier
   ikke om det er tid for å kjøpe eller selge: det må du vurdere selv.»
   (steg 14), «Skilte seg ikke ut, men jeg ser på den igjen senere.» (steg
   20) og «Følg en aksje med ett trykk» (steg 28). Alternativet er et unntak i
   testen for setningene gruppen har godkjent, men det svekker testen for
   NFR-06.
   *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* nye ord. Meningen i steg 14 beholdes («Signalet sier ikke hva du bør gjøre: det må du vurdere selv.»). Knappenavnet «Lagre og følg med» godtas som merke i boksen. De nye ordene står samlet i «Til gruppen før flettingen» og vises gruppen før flettingen. Omvisningen sjekkes med reglene fra 9.12, fordi den låste teksten i steg 1, 2, 14 og 28 har ord som den strengere lista stopper også der ingenting er et råd.
   *Svar 09.12 kl. 11:20 (gruppens svar, rådet anbefalte det):* den siste setningen i steg 14 blir «Signalet sier ikke om det er tid for å kjøpe eller selge: det må du vurdere selv.» Gruppen beholder «kjøpe eller selge», og «ikke» står nå foran i samme setning, så rådordtesten fra 9.12 stopper den ikke. «Derfor skiller den seg ut.» står foran som før ved 2 eller 3 av 3. Setningen i steg 2 («Signalet sier hva som skjedde, ikke hva du bør gjøre.») er ikke endret.

2. **Steg 2, 13 og 14 når den øverste aksjen ikke har 3 av 3 i samme
   retning. (middels)** Delene sier «Mangler et tall, faller linja bort» og
   «tilpasses dagens utfall», men gir bare setningene for 3 av 3 og Negativ.
   Den øverste aksjen i standardrekkefølgen har høyest styrke, men kan ha 2 av
   3, Blandet, 1 eller 0 av 3, eller ikke være vurdert. *Forslag:* faste
   setningsformer for hvert utfall, med tallene fra vurderingen: «Alle tre slo
   ut» / «To av tre slo ut» / «Én slo ut» / «Ingen slo ut», og «Alle pekte
   opp/ned» / «De dro hver sin vei» for retningen; for en sjekk med 0 «slo
   ikke ut» (del 1). Setningen «Derfor …» står bare ved 2 eller 3 av 3. Er den
   øverste aksjen uten vurdering, brukes den første med vurdering; finnes
   ingen, hoppes steg 2, 13 og 14 over. Gruppen godkjenner setningene før de
   bygges.
   *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått. Setningsformene står i «Til gruppen før flettingen» og vises gruppen før flettingen.

3. **Telleren når steg hoppes over. (middels)** «Demoen har 29 steg, den ekte
   28» og «Telleren regnes per versjon». Steg kan mangle (9 uten boksen, 16
   uten sjekker, 18 og 19 uten investorside, 20 og 26 med «Notater» av).
   *Forslag:* telleren teller stegene som vises i denne gjennomgangen, som i
   dag (8.27: «så telleren i boksen ikke teller et steg som ikke vises»), så
   den er 29 og 28 når alt finnes. Testen for 29 og 28 kjøres mot en side der
   alt finnes.
   *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått.

4. **Steg 3 når hjelpen er av. (lav)** I dag står verken knappene eller
   stegene når «Vis hjelp» er av (`_omvisningen` i `src/app.py` linje
   650–652; FR-109: «Hjelpen og omvisningen skjules når «Vis hjelp» er av»),
   og steg 29 sier at «Vis hjelp» viser «knappen Omvisning». Da kan steg 3
   bare hoppes over hvis omvisningen åpner seg selv med hjelpen av.
   *Forslag:* med hjelpen av åpner omvisningen seg ikke selv og har ingen
   knapp, som i dag; regelen om å hoppe over steg 3 bygges likevel, og
   telleren følger spørsmål 3.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

5. **Steg 20 og 26 med «Notater» av. (middels)** Delene sier det ikke.
   *Forslag:* begge hoppes over, som i dag (8.27 og 9.18) og som
   akseptkriterium 27 i spec-8-37, og telleren følger spørsmål 3. Kortet
   «Notater» i steg 29 står.
   *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått.

6. **Steg 26 smalere enn 1056 px. (middels)** Panelet finnes ikke der, og
   knappen er en lenke til notatene i Min liste. Svaret på spørsmål 15 i
   spec-8-37 gjaldt den gamle teksten. *Forslag:* smalere ringes bare knappen,
   med samme tekst, og ingenting åpnes.
   *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått.

7. **Boksen ved 390 px. (middels)** Boksen er i dag `min(360px, 100vw −
   32px)` bred (`stil.css` linje 1648). Med de nye tekstene (steg 2 har over
   100 ord og tre rader) vil den dekke det meste av en telefon. *Forslag:*
   under 640 px står boksen i full bredde nederst, høyst halve vinduet høy,
   med teksten rullbar inne i boksen og knappene fast nederst i den.
   Nettlesertesten tas også ved 390×844, men kravet om ringene gjelder bare
   1366×768 og 1920×1080, som del 6 sier. Ved 1366×768 foreslås boksen 400 px
   bred, så den blir lavere; det avgjøres når den er målt.
   *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått.

8. **Hvor «Slik leser du signalet» står. (middels)** Svaret sier «står
   øverst». I dag står kortet til høyre for overskriften fra 1056 px og under
   ingressen smalere (`index.html` linje 279–281, «Beslutning 11: kortet til
   høyre, under på smal skjerm»). Svaret 05.12 kl. 22:22 er ikke funnet i
   dagsfilene (statusen kl. 16:52). *Forslag:* fra 1056 px som i dag, til
   høyre for overskriften, og smalere over overskriften. Alternativet er over
   overskriften i full bredde på alle skjermer.
   *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* kilden er svaret 05.12 kl. 22:22, «blir stående øverst», altså der boksen står i dag. Bare navnet endres; plassen er som i dag.

9. **Ordene for Retning når den sorteres. (lav)** Linja over tabellen og
   teksten for skjermleseren sier «stigende (A til Å)» og «synkende (Å til A)»
   for Retning. *Forslag:* «Positiv først» og «Ingen først», og Ukjent sist i
   begge retninger, som FR-102 sier i dag.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

10. **Steg 25 og 5 uten en gul stjerne. (lav)** I den ekte versjonen starter
    Min liste tom (`docs/hjelp.md`), så det finnes ingen gul stjerne å ringe.
    *Forslag:* da faller den lille ringen og raden om den gule stjernen bort
    («Mangler et tall, faller linja bort»), og resten av steget står.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

11. **Steg 24: tabellen er åpen fra start. (lav)** Delen sier at omvisningen
    åpner og lukker den, og viser «▲». Tabellen står åpen fra start (story
    8.23, tillegg 3), og merket i appen er «▴». *Forslag:* steget åpner
    tabellen bare når brukeren har lukket den, og lukker den igjen ved
    «Neste» bare da; merket i boksen er det appen viser, «▴».
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

12. **Steg 28 med full liste, og «Venter på henting». (middels)** Demoen
    starter med full liste (8.35), så lista har «Lista er full» og ingen
    «Følg». «Venter på henting» står ikke i lista på «Følg en aksje», bare
    under «Dine egne aksjer». *Forslag:* raden «Følg» står alltid, med merket
    tegnet med klassen fra appen; den lille ringen går rundt «Følg» når den
    finnes, og ellers rundt «Lista er full». Raden «Venter på henting» står
    som forklaring på hva som skjer etter «Følg».
    *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått.

13. **Steg 28 «omsetningen måles hver lørdag». (middels)** En aksje som ikke
    er målt, er ikke i lørdagsgruppa (2.20) og måles først på hverdager med
    kall til overs. *Forslag:* «ikke målt ennå – «omsetningen måles når appen
    har kall til overs. Aksjen kan følges likevel.»»
    *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått, med et vanlig ord i stedet for «kall» hvis appen ikke alt sier «kall» til brukeren. Slått opp: appen sier «kall» til brukeren i «Din egen liste» (`_egne.html` linje 78, 94 og 122–125, «Gratiskontoen gir 20 kall i døgnet», «1 kall: hovedindeksen») og i steg 1 i omvisningen, så teksten blir «omsetningen måles når appen har kall til overs. Aksjen kan følges likevel.»

14. **Steg 23 «svart» og «gull». (lav)** Kortet sier «mørk» og «gul», og del
    5 sier «Sjekk ordene mot «Slik leser du børsometeret»». *Forslag:* «mørk
    2 av 3, gul 3 av 3», som kortet.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

15. **«Gul strek» mot «oransje strek». (lav)** Steg 5 og 24 sier «gul strek».
    Siden sier «En oransje strek» (`index.html` linje 306) og `docs/hjelp.md`
    «Streken er lys oransje ved 2 av 3 og sterk oransje ved 3 av 3».
    *Forslag:* omvisningen sier «gul» som gruppen skrev, og de to andre
    stedene tas med ordlista i 8.42.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

16. **Steg 18 og 19 uten investorside. (middels)** I demoen har de tre egne
    ingen investorside, og i den ekte står lenken bare når adressen finnes.
    *Forslag:* steg 18 og 19 hoppes over når aksjen ikke har lenken, og
    telleren følger spørsmål 3.
    *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* som foreslått.

17. **Ringen i steg 19. (lav)** Delen sier ikke hva som ringes. *Forslag:*
    toppen av siden, med navnet og bildet.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

18. **Steg 8 og «Tilbake», «Lukk» og Esc. (lav)** *Forslag:* sorteringen
    settes tilbake også da. Omvisningen starter alltid på oversikten uten
    valg (`OMVISNING.startAdresse`), så «tilbake» er standardrekkefølgen.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

19. **Steg 3 smalere enn 1056 px. (lav)** Hjelpen står ikke i kanten der,
    men under «?» (`hjelp.js` linje 5–6). *Forslag:* smalere åpnes hjelpen
    under «?», og ordene «til venstre» står bare fra 1056 px.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

20. **«Åpner seg selv første gang, og valget huskes på maskinen». (lav)**
    *Forslag:* bare på oversikten, første gang den åpnes i nettleseren, og
    huskes i localStorage som svaret på tilbudet i dag (ingen migrasjon),
    også når den lukkes med «Lukk». I demoen husker nettleseren det også etter
    at demoen er startet på nytt.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

21. **Hvor «Omvisning» står. (lav)** I dag står knappene bare på seks sider,
    og på oversikten og Min liste bare når de har aksjer. *Forslag:* i stripa
    etter «Innstillinger» på alle sidene med stripa, når «Vis hjelp» er på og
    oversikten har aksjer, og et trykk går til oversikten først, som i dag.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

22. **«Lukk» og det siste steget. (lav)** *Forslag:* «Lukk» står i alle steg
    utenom det siste, på samme plass, og Esc lukker som i dag.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

23. **«Nesten 3 ganger». (lav)** Steg 2 skriver forholdet med ord, steg 14
    med to desimaler. *Forslag:* én funksjon med tester (regel 21): fra 0,95 n
    til under n står «nesten n ganger», fra n til under n + 0,05 «n ganger»,
    ellers én desimal, «2,4 ganger».
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

24. **Statusene i steg 12. (lav)** «Venter på henting – ny i dag. Tallene
    kommer etter kl. 22» stemmer ikke i helgen, der koden sier neste børsdag
    (`oensket_hentes`). «Angre før kl. 22»: om «Angre» virker etter kl. 22 til
    hentingen har tatt ønsket, er ikke slått opp. *Forslag:* teksten står som
    gruppen skrev, med kl. 22 fra `TIDSGRENSE`.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

25. **Bildet `vis-meg-rundt-demo.png`. (lav)** Det står i README-en, i
    `docs/appen/bilder.md` og i avtrykkene. *Forslag:* bildet står til bildene
    tas på nytt etter godkjenningen, med en linje i `bilder.md` om at det
    viser «Vis meg rundt», som er tatt bort.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

26. **Hvor funnene føres. (lav)** Del 6: «Før funnene i ux-logg.md
    (U133–U151).» U152–U154 finnes alt. *Forslag:* U135, U136 og U139 får
    statusen overtatt av 8.37c, og nye funn fra nettlesertesten får U155 og
    videre. U137, U138 og U140 endres ikke.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

27. **Navnet på storyen. (lav)** I `epics.md` heter den «Omvisningen om
    notatene». *Forslag:* overskriften og nøkkelen står, så lenkene virker, og
    den daterte linja sier at storyen nå er hele omvisningen.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

28. **To PR-er. (middels)** *Forslag:* som i «Størrelsen». Rekker 8.37c-2
    ikke lørdag 12.12, sier vinduet fra tidlig, og 22–29 føres som videre
    arbeid.
    *Svar 08.12 kl. 22:20 (gruppens svar, rådet anbefalte det):* to PR-er, PR 1 med steg 1–21 og alt det felles, PR 2 med steg 22–29. Begge flettes før 8.38 starter, og gruppen tar tiden i demoen (SM-1) når begge er flettet.

29. **Historien med det gamle navnet. (lav)** *Forslag:* bare det som
    beskriver appen nå, får «Slik leser du signalet» (`docs/hjelp.md`,
    README-en, malen og testene). Skjermene, spesifikasjonene og UX-loggen
    står som historikk.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

### Kollisjoner som delene alt avgjør

Del 1, steg 1, sier at teksten «Erstatter tidligere beskjeder om omvisningen
der de er ulike». Disse er derfor ikke spørsmål, men føres ved byggingen:

- Høyst 7 steg per side (`MAKS_STEG = 7`, `src/hjelpetekster.py` linje 857,
  endringsforslaget 13.10 punkt 4.1).
- Høyst 50 ord per steg (svaret 11.11 kl. 22:09, kommentaren i
  `src/hjelpetekster.py` linje 928–935).
- Boksen som flytter seg til venstre eller øverst (8.26, tillegg 18).
- «Vis meg rundt» og tilbudet (8.26, tillegg 21; FR-109).
- G10 og G11 og svarene på spørsmål 15 og 16 i spec-8-37.

Sorteringen av Retning kolliderer med FR-102 og svar 2 i 8.15, men delen
avgjør den med gruppens svar 07.12 kl. 10:20.

## Det som ikke er slått opp

- Demoens første kursdag og kalenderen i demoen (steg 10).
- Om «Angre» virker etter kl. 22 til hentingen har tatt ønsket (steg 12).
- Om den gule kanten i kalenderen gjelder både 2 og 3 av 3 (steg 17).
- Om Node finnes på maskinen i CI.
- Hvor lang tid nettlesertesten tar.
- Svaret 05.12 kl. 22:22 om «Slik leser du signalet» (ikke funnet i
  dagsfilene, statusen kl. 16:52).
- De eldre testene er talt med `grep`, ikke lest én for én.

## PR 1: det som ble gjort (08.12–09.12)

*Lagt til 2026-12-09 kl. 00:29 (`date`).* Bygget på grenen
`story-8-37c-omvisningen` etter gruppens svar 08.12 kl. 22:20, med origin/main
flettet inn først (`952f5695`, bare dagsfila og føringen av 8.41 hadde
flyttet seg). Commitene: `5dc28a14` testene først, `18f4336b` koden,
`f3a0741c` dokumentene, `769e2814` rettingene etter testkjøringen, og
føringen etter den.

- **Steg 1–21** i `src/omvisning.py` (ny) og `src/static/hjelp.js`, med
  tekstene ordrett fra delene og de nye ordene i «Til gruppen før
  flettingen». Telleren er 21 i demoen og 20 i den ekte; 29 og 28 kommer med
  PR 2. Siste steg er 21, med «Tilbake» og «Ferdig».
- **Knappen «Omvisning»** i stripa (`_ramme.html`), borte med «Vis hjelp»
  av. «Vis meg rundt», «Spill av omvisningen», tilbudet og `_rundtur.html`
  er tatt bort. Omvisningen åpner seg selv første gang oversikten åpnes, og
  det huskes i localStorage (`ose-omvisning-vist`).
- **«Slik leser du signalet»**: navnet står ett sted (`omvisning.SLIK_LESER`)
  og brukes av malen og steg 7. Plassen er som før (svaret på spørsmål 8).
- **Retning** sorteres Positiv, Blandet, Negativ, Ingen, og Ukjent sist, med
  «(Positiv først)» og «(Ingen først)».
- **Dokumentene**: `docs/hjelp.md`, README-en, FR-109 og FR-102 i `prd.md`
  med to linjer i endringsloggen, `designregler.md`, `docs/ux-logg.md` (U135,
  U136 og U139 overtatt), `docs/appen/bilder.md`, `prd-sporing.md`,
  `EXPERIENCE.md`, og Rettet-linjene i spec-8-37.

**Testene.** 101 nye: 89 i `tests/test_omvisningen_8_37c.py` og 12 i
`tests/test_omvisningen_8_37c_nettleser.py` (6 deler av omvisningen × 2
størrelser). Mot koden fra før (`952f5695`, med den nye `omvisning.py` og
`tallformat.ganger` lagt inn så fila kan importeres) feilet 48 av de 89 (27
feilet og 21 ga feil i oppsettet) og alle 12 i nettleseren; de 41 som besto,
prøver bare den nye modulen. Kjørt lokalt 08.12 kl. 23:51 til 09.12 kl. 00:28, én pytest om
gangen: storyfila 89 bestått, nettlesertesten 12 bestått på om lag 19
sekunder, og de eldre filene som rører omvisningen, navnet, sorteringen og
avtrykkene i fem kjøringer (185, 227, 372, 723 og 890 bestått, med 5, 1, 6,
8 og 8 som feilet og ble rettet), og til slutt 119 og 253 bestått for de
rettede. Én kjøring ble stoppet av lite minne kl. 00:01 og tatt på nytt i
mindre deler. Hele settet er ikke kjørt lokalt; det tar CI.

**Avvik fra spesifikasjonen.**

1. Koden for omvisningen, navnet på boksen og sorteringen står i samme
   commit (`18f4336b`), fordi `index.html` har alle tre.
2. En liten ring som ville stått under boksen, tegnes ikke. Ved 1366×768 i
   steg 14 og 17 får ikke alle de små ringene plass over boksen. Se
   spørsmål 30.
3. Boksen er 460 px bred med 13,5 px tekst, ikke 400 px som foreslått i
   spørsmål 7, fordi steg 14 ellers dekket prikken i det tredje kortet.
4. Telleren bruker stegene oversikten vet hoppes over (eksempelet uten
   vurdering, ingen investorside) og stegene på siden uten det de ringer.
   Et steg som mangler på en senere side, telles til omvisningen kommer dit.
5. Notatkortet i steg 20 har «Etterpå –», fordi eksempelet er fra siste
   børsdag og ingen dager er gått.
6. «Omvisning» står på alle sidene med stripa når «Vis hjelp» er på, også
   når oversikten ikke har aksjer (spørsmål 21 sa når oversikten har
   aksjer). Uten aksjer hopper omvisningen over stegene uten det de ringer.
7. Nettlesertesten sier adressen siden har i appen gjennom
   `window.omvisningAdressen`, fordi sidene åpnes fra fila.
8. Nettlesertesten ved 390×844 (spørsmål 7) er ikke laget. Boksen har
   regelen for under 640 px, men den er ikke målt.
9. Steg 15: «Hold musa over grafen» står på rådlista («hold»), og er
   «Pek på grafen med musa» (i «Til gruppen før flettingen»).
   *Rettet 2026-12-09 (gjennomgangen av rettingene, AKF9):* etter gruppens
   svar kl. 01:35 på G7 står det «Før musa over grafen for å se tallene hver
   dag.», også i «Til gruppen før flettingen».

**Nye spørsmål.**

30. **Små ringer som ikke får plass. (middels)** Del 6 sier «Ringer færre
    rader når det trengs.» Ved 1366×768 står boksen så høyt i steg 14 og 17
    at noen små ringer ville stått under den, og de tegnes ikke (prikken i
    det tredje kortet i steg 14, linja «… samlet» i steg 17). Testen krever
    minst én liten ring i hvert steg som har dem. *Forslag:* behold det, og
    korte teksten i steg 14 og 17 hvis gruppen vil ha alle ringene ved 768 px
    høyde.
    *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått (G8): ringene som ikke får plass, tegnes ikke, og
    teksten kortes ikke.
31. **Nettlesertesten ved 390 px. (lav)** *Forslag:* legges til i PR 2.
    *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges.

## PR 2: det som ble gjort (09.12)

*Lagt til 2026-12-09 kl. 00:38 (`date`).* Bygget på grenen
`story-8-37c-2-omvisningen-resten`, laget fra PR 1, med PR 1 flettet inn
(`fa8c9ddf`). Commitene: `b3019a1f` testene først, `320d0a97` koden, og
`b1367351` rettingene etter testkjøringen, og føringen etter den.

- **Steg 22–29**: børsometeret (overskriften og kortene, kartet med ruta til
  aksjen fra eksempelet, tabellen), Min liste (stjernene og «Alle» og «Min
  liste»), panelet «Mine notater», «Følg en aksje» (søket, filtrene, lista)
  og Innstillinger som siste steg. Telleren er 29 i demoen og 28 i den ekte.
- **Steg 24** åpner tabellen bare når brukeren har lukket den, og lukker den
  igjen etterpå (spørsmål 11). **Steg 26** åpner panelet til venstre fra
  1056 px, og lukker det og setter siden og valgene i localStorage tilbake
  når steget forlates (del 5). Smalere ringes bare knappen (spørsmål 6).
- **Steg 23** har kortets ord «mørk» og «gul» (spørsmål 14), og **steg 28**
  sier «omsetningen måles når appen har kall til overs» (spørsmål 13) og
  heter «Følg en aksje med ett trykk» (spørsmål 1). Med full liste har
  steg 27 teksten siden viser (`valg.FULL`), og steg 28 ringer «Lista er
  full» der «Følg» mangler (spørsmål 12).
- **Retting:** omvisningen starter nå etter resten av `hjelp.js`. Før fulgte
  trykket på «Mine notater» lenken når steg 26 åpnet panelet rett etter at
  siden var lastet, for eksempel med «Tilbake» fra steg 27, og omvisningen
  ble borte. Funnet av testen for panelet.
- `docs/hjelp.md`, README-en og FR-109 sier at omvisningen går gjennom alle
  seks sidene, med en linje i endringsloggen.

**Testene.** 34 nye, til 135 i de to filene: tekstene og titlene for steg
22–29, 29 og 28 steg, teksten om full liste, 32 MNOK fra grensen, ingen
«hver lørdag», ankrene på de fire sidene, og i nettleseren fire deler til i
to størrelser, panelet etter steg 26 i to størrelser og boksen ved 390×844
(spørsmål 31). Mot koden fra PR 1 feilet 44 av de 135. Kjørt lokalt 09.12
kl. 00:31–00:37: de to filene og rådordtesten 137 bestått og 2 feilet
(testen for panelet), og etter rettingen nettlesertesten 25 bestått på om
lag 39 sekunder; og
de eldre berørte filene 623 bestått og 2 feilet (punktet i README-en var for
langt), rettet og kjørt på nytt (17 bestått). Hele settet tar CI.

**Avvik:** samme som i PR 1, og i tillegg: i demoen er lista full, så steg
28 ringer «Lista er full» i stedet for «Følg»; og eksempelteksten for
«Venter på henting» i demoen er «kommer med neste henting; demoen henter
ikke, så den blir stående» (delen viste bare slutten).
## Gjennomgangen av PR 1 (09.12)

*Lagt til 2026-12-09 (`date`).* Fire roller leste PR #205 på `00bd179e` 09.12
kl. 00:31–00:42: blind leser (BL, 16 funn), kanttilfeller (ECH, 13), testene
(TH, 21) og akseptkriteriene (AK, 17). Like funn er slått sammen, og den
høyeste graden gjelder (regel 25).

### Til gruppen (høy og middels, regel 25)

*Rettet 2026-12-09 kl. 01:49 (`date`):* gruppen svarte 09.12 kl. 01:35 på
G1–G20, alle etter rådets anbefaling. Svarene står ved hver G, og det som
ble bygget, i «Rettingene etter svaret kl. 01:35» under.

- **G1 (høy) BL1 + ECH1:** på oversikten uten data setter `_tabellsiden`
  aldri `g.omvisning_side`, men `_ramme.html` faller tilbake til `aktiv`, så
  omvisningen åpner seg selv med tomme bokser og bruker opp den automatiske
  starten. *Forslag:* omvisningen og «Omvisning» står ikke på en side uten
  tabell (også AKF13), og `vist` settes ikke der. Med test.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått, med test. AKF13 bygges med den.
- **G2 (høy) TH1:** nettlesertesten merker ikke en ring utenfor vinduet, så
  rullingen er ikke prøvd. *Forslag:* testen sjekker at hver ring er inne i
  vinduet etter rullingen, slik HE18 gjorde.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått, med test.
- **G3 (middels) BL3 + AKF1 + ECH5:** telleren trekker bare fra `hopp`, så
  den hopper over tall når et steg mangler på siden. *Forslag:* telleren
  teller bare stegene som vises, med test.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G4 (middels) BL2 + ECH6:** Esc i et hjelpevindu brukeren selv har åpnet,
  lukker også omvisningen. *Forslag:* omvisningens lytter ser om et vindu
  var åpent før hjelpen lukket det, med test.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G5 (middels) BL4:** steg 17 sier «Gul kant: dagen skilte seg ut», men
  kanten står bare ved 3 av 3. *Forslag:* «Gul kant: 3 av 3 den dagen.»
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G6 (middels) AKF2:** eksempelteksten i steg 20 står uendret. *Forslag:*
  «Skilte seg ikke ut, men jeg ser på den igjen senere.»
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* eksempelnotatet i steg 20, «Skilte seg ikke ut, men vil følge med.»,
  står som gruppen skrev det. Det er brukerens egne ord i et notat, og
  rådordtesten stopper det ikke; spørsmål 1 kl. 22:20 tok det med ved en feil.
- **G7 (middels) AKF3:** steg 15 sier «Pek på grafen med musa» i stedet for
  gruppens «Hold musa over grafen», fordi «hold» står på rådlista. *Forslag:*
  som bygget; vises gruppen før flettingen.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* steg 15 sier «Før musa over grafen for å se tallene hver dag.»
  Stopper rådlista den, brukes «Beveg musa over grafen for å se tallene hver
  dag.» Rådordtesten stopper den ikke, så den første står.
- **G8 (middels) spørsmål 30 + TH2 + AKF4:** små ringer som ville stått under
  boksen, tegnes ikke. *Forslag:* som i spørsmål 30.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått: de små ringene som ikke får plass ved 768 px høyde,
  tegnes ikke, og teksten i steg 14 og 17 kortes ikke. Testen vokter det.
- **G9 (middels) ECH2:** ved 390 px gir ringene rundt cellene i steg 2, 3, 7
  og 8 sidelengs rulling av hele siden. *Forslag:* på smal skjerm ringes
  tabellen, med test ved 390 px.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G10 (middels) ECH3:** med tastaturet i steg 3 tar hjelpen fokus etter
  boksen. *Forslag:* boksen får fokus tilbake etter at hjelpen er åpnet.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G11 (middels) ECH4:** med «Mine notater» åpent åpnes hjelpen til høyre i
  steg 3. *Forslag:* til venstre også da.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G12 (middels) TH3–TH8:** hull i testene (`fortsett` og starten, at
  omvisningen er vist huskes, sorteringen tilbake etter steg 8, steg 3 med
  «Tilbake» og eget valg, velgerne mot siden, og fem tester om
  hjelpevinduene i demoen som ble fjernet ved en feil). *Forslag:* testene
  legges til, og de fem settes tilbake.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.

### De lave (stående regel 08.12 kl. 21:43)

*Svar: stående regel 08.12 kl. 21:43:* forslaget bygges, for hver av dem
under, med de unntakene som står ved dem. Bygget 09.12 kl. 00:46–00:52 på
grenen for PR 1.

- **Bygget:** BL5 og ECH13 (ringene og luften nederst tegnes på nytt når
  siden endrer seg, også etter at hjelpen er åpnet), BL8 (kommentarene),
  BL9 (`docs/hjelp.md`), BL10 og ECH10 (oppryddingen er én funksjon, også for
  en side fra hurtigbufferen), BL11 (adressen til aksjesiden kodes), BL12
  (reserven regnes med kallene per aksje), BL13 (klonen i steg 17 er en dag
  med vurdering), BL15 (eksempelet er fra siste børsdag), ECH7 (lagringen
  slås opp i `try`, og det som skrives, huskes i minnet for siden), ECH9 og
  AKF6 (`ganger` skilles fra grensen, og en dag uten endring «sto stille»),
  ECH11 (rader faller bort uten det de forklarer), ECH12 (investorsiden
  regnes av aksjen omvisningen går til, og aksjesiden uten kurser er en side
  i omvisningen), AKF5 («De dro hver sin vei»), AKF7 («?» i første setning i
  steg 3 er tegnet som knappen), AKF8 («Flytt»-knappen i hjelpefeltet sier
  riktig side i steg 3), AKF9 (ringen rundt kortet eller skjemaet, og «Lagre
  og følg med» bare uten stjerne), AKF10 («Etterpå» med teksten appen har),
  AKF11 (steg 19 ringer toppen med logoen), AKF12 (steg 5 ringer streken, og
  merket i steg 11 har klassen `etikett`), AKF15 (`EXPERIENCE.md`), TH10
  (ankrene også i den ekte versjonen), TH11 (rullingen: en stor ring som er
  fri, og helt til toppen), TH12 (flere av konstantene), TH13 (bevegelsen og
  veien mot aksjesiden), TH14 og AKF17a (knappene i steg 20 mot malene), TH15
  (rådordene i hvert utfall), TH16 (kommentarene ved avtrykkene), TH17 (ingen
  nettkall og ingen migrasjon), TH18 (tittelen i steg 14, hoppet for den
  ekte uten investorside), TH21 (60 s per oppstart av nettleseren).
- **AKF16:** setningen «Rekkefølgen er ikke en rangering fra godt til dårlig
  (NFR-06).» er satt tilbake i FR-102 (regel 13), med en linje i
  endringsloggen.
- **ECH8 står som den er:** den som svarte på det gamle tilbudet
  (`ose-omvisning-svar`), får den nye omvisningen én gang, fordi den er ny.
  Den gamle nøkkelen blir liggende og leses ikke.
- **AKF13 venter,** fordi den følger G1. *Rettet 2026-12-09 kl. 01:49
  (`date`):* bygget med G1 etter svaret kl. 01:35.
- **Står, med grunnen:** BL6 (to kolon i sumsetningen i steg 14) og BL14
  («dager» og «børsdagene») er gruppens låste tekst. BL7 («gul» og
  «oransje») er avgjort i spørsmål 15 og tas med ordlista i 8.42. BL16, TH19
  og TH20 tas i PR 2, som har prøven ved 390 px og steg 25 og 27. AKF14:
  demoen har kurser fra 02.01.2026 (`src/demo.py`), så kalenderen i demoen går
  ikke et helt år tilbake; setningen i steg 10 gjelder gratisversjonen og
  står. TH9 og AKF17c (knappenes plass sammenlignet mellom delene) er ikke
  bygget: hver del er en egen nettleserkjøring, og det krever et valg av hvor
  målingene samles. *Spørsmål 32 (lav):* *forslag:* målingene fra delene
  sammenlignes i én test som kjører delene etter hverandre.
  *Svar: stående regel 08.12 kl. 21:43:* forslaget bygges. Bygget i PR 2
  (`test_knappene_paa_samme_sted_i_hele_omvisningen`).

### Rettingene etter svaret kl. 01:35 (PR 1)

*Lagt til 2026-12-09 (`date`).* Bygget på grenen for PR 1 etter gruppens svar
09.12 kl. 01:35, med en test for hver. De nye testene står i
`tests/test_omvisningen_8_37c_svarene.py` (uten nettleser) og
`tests/test_omvisningen_8_37c_nettleser_svarene.py`, og vernene for G2, G8 og
G10 i `test_ringene_og_knappene` i `tests/test_omvisningen_8_37c_nettleser.py`.

- **G1 og AKF13:** `_omvisningen` i `src/app.py` gir ingen stegdata når basen
  ikke har kurser (`_basen_har_aksjer`), på alle sidene som leser basen. Da
  står verken knappen «Omvisning» eller dataene, skriptet går ut før det
  leser noe, og `ose-omvisning-vist` settes ikke. Det gjelder også Min liste
  og børsometeret uten data (G18 i PR 2). Investorsiden i demoen leser ikke
  basen og nås bare fra en aksje, så den er som før. FR-109 og
  `docs/hjelp.md` er rettet, med en linje i endringsloggen.
  *Rettet 2026-12-09 (gjennomgangen av rettingene, AKF4):* investorsiden i
  demoen (`demoselskap`) står i `_RUTER_MED_BASE` og prøves som de andre
  sidene; bare ruter utenfor settet regnes som før. Det gir det samme, fordi
  demobasen har kurser. En side med basefeil har heller ingen omvisning, og
  fordi tilstanden i nettleseren står, fortsetter omvisningen på steget
  etter F5 når basen virker igjen (ECH9).
- **G2:** testen sjekker at hver liten ring og hver ring rundt noe mindre enn
  en hel tabell står inne i vinduet etter rullingen, at en hel tabell
  begynner i vinduet, og at det første steget ikke ruller siden (HE18).
  Koden trengte ingen endring for det.
- **G3:** stegene på siden som mangler det de ringer, huskes i
  sessionStorage (`ose-omvisning-mangler`, `OMVISNING.mangler`), og telleren
  teller dem ikke, heller ikke på neste side.
- **G4:** omvisningen leser om et hjelpevindu var åpent i fangstfasen, før
  hjelpens lytter lukker det. Esc i et vindu brukeren har åpnet, lukker bare
  vinduet; i steg 3 lukker Esc begge som før.
- **G5:** steg 17 sier «Gul kant: 3 av 3 den dagen.»
- **G6:** eksempelnotatet står som gruppen skrev det.
- **G7:** steg 15 sier «Før musa over grafen for å se tallene hver dag.»
  Rådordtesten stopper den ikke.
- **G8:** koden er som før. Testen regner selv ut fra stegets velgere hvor
  mange små ringer steget har, og krever at alle er tegnet utenom dem boksen
  dekker, og at det bare skjer i steg 14 og 17 ved 768 px høyde.
- **G9:** en ring rundt noe i en boks som ruller sidelengs, går bare rundt
  det som synes i boksen; synes ingenting av den store ringen, ringes
  tabellen. Ringene går aldri utenfor kanten av vinduet sidelengs, og de
  tegnes på nytt når tabellen rulles.
- **G10:** boksen får fokus tilbake når hjelpen i steg 3 er åpnet og når den
  er lukket.
- **G11:** steg 3 setter klassen `omvisning-hjelpen`, og `stil.css` legger
  hjelpen til venstre også når «Mine notater» er åpent til høyre.
- **G12:** testene for `fortsett`, `paaSiden` og starten (den nye rene
  funksjonen `OMVISNING.startHer`), for at omvisningen åpner seg selv og
  huskes, for sorteringen etter «Lukk», Esc, «Neste» og «Tilbake» i steg 8,
  for steg 3 med «Tilbake», «Lukk» og Esc og brukerens eget valg, og for at
  merkene i boksen treffer siden. Hvor omvisningen går, fanges i testene
  gjennom `window.omvisningGaa`, som `window.omvisningAdressen`. To merker
  har ikke noe å fylle med i demoen og står som unntak i testen (steg 9,
  «Laget av KI», fordi teksten er skrevet for hånd, og steg 17, en dag i
  ettertid). De fem testene i `tests/test_demoen_med_18_8_35.py` er satt
  tilbake som de sto før 8.37c.

**Testene.** 38 nye (19 uten nettleser og 19 i nettleseren), vernene for G2,
G8 og G10 i `test_ringene_og_knappene`, de nye ordene i steg 15 og 17 i
`ORDRETT`, og de fem testene fra 8.35 (10 med parametrene) satt tilbake. Mot
koden fra før (testene i `d1c69e64`, koden fra `1e3055d4`) feilet 18 av de 38
nye, de to delene av `test_ringene_og_knappene` med steg 1–7, og
`ORDRETT` for steg 15 og 17. G2 og G8 krevde ingen endring i koden; testene
vokter at det holder. Kjørt lokalt 09.12 kl. 01:42–02:42, én pytest om
gangen: storyfila, den nye fila og 8.35 173 bestått; nettlesertestene 12 og
19 bestått; vernene og avtrykkene 498 bestått og 4 som feilet på avtrykkene
og ble regnet ut på nytt (19 bestått etterpå); testene som leser dokumentene
524 bestått; `test_app`, hjelpefeltet, panelet, innstillingene,
børsometeret og demoen 756 bestått. En kjøring av `--dokumentene` (4064
tester) ble stoppet etter 5 % fordi den tok for lang tid, og de modulene som
leser dokumentene som er endret, ble kjørt for seg i stedet.

## Gjennomgangen av PR 2 (09.12)

*Lagt til 2026-12-09 (`date`).* Fire roller leste PR #206 på `c60b7dd0` 09.12
kl. 00:47–00:57: BL 16 funn, ECH 12, TH 14 og AK 10, ingen høye.

### Til gruppen (middels, regel 25)

*Rettet 2026-12-09 (`date`):* gruppen svarte 09.12 kl. 01:35 på G13–G20, alle
etter rådets anbefaling. Svarene står ved hver G, og det som ble bygget, i
«Rettingene etter svaret kl. 01:35 (PR 2)» under.

- **G13 BL1 + AKF1 + ECH1:** steg 26 åpner panelet med et trykk på knappen,
  så panelskriptet lagrer «åpent»; F5, en lenke eller Tilbake i steg 26 gjør
  at panelet står åpent etterpå. *Forslag:* omvisningen åpner panelet uten å
  skrive brukerens valg, eller lagrer det gamle valget i sessionStorage og
  setter det tilbake ved neste lasting, med test for F5 og lenke.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G14 ECH2 + BL12 + TH3:** er panelet åpent fra før, ringes det ikke og
  flyttes ikke, og boksen dekker den nederste delen. *Forslag:* panelet
  ringes der det står, og boksen legges så den ikke dekker det.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
  *Rettet 2026-12-09 (gruppens svar kl. 11:12 på R2):* bygget annerledes enn
  forslaget og godtatt slik: et panel som alt er åpent, står til venstre i
  steg 26, som når steget åpner det, og boksen står på samme sted i alle steg.
  Etter steget står panelet åpent på brukerens side.
- **G15 BL2:** med full liste ringer steg 28 «Lista er full» mens raden sier
  «[Følg] legger aksjen til». *Forslag:* med full liste står raden «Lista er
  full» med forklaringen fra `valg.FULL` i stedet for «Følg».
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.
- **G16 BL3 + AKF3:** steg 22 sier «Det står i overskriften», men snittet
  per bransje står over hver bransje. *Forslag:* «Det står over hver
  bransje.»
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* «Det står over hver bransje.»
- **G17 AKF2:** del 5 sier at avvikling og fusjon forklares i hjelpen bak
  «?», men ingen hjelpetekst nevner dem. *Gruppen velger:* en setning i
  hjelpen, eller at delen ikke krever det.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* avvikling og fusjon kreves ikke i hjelpen nå. Det
  føres i `docs/ux-logg.md` som videre arbeid, med neste ledige nummer (U155).
- **G18 ECH3:** G1 gjelder også Min liste og børsometeret uten data.
  *Forslag:* følger G1.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* følger G1.
- **G19 ECH4:** i den ekte versjonen står den første «Utenfor målingen» langt
  nede, så den lille ringen i steg 28 tegnes utenfor vinduet. *Forslag:*
  følger G2.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* følger G2.
- **G20 TH1, TH2, TH4–TH7:** hull i testene (steg 24 åpner og lukker
  tabellen, «Neste» fra steg 26, steg 26 under 1056 px, «Ferdig» i siste
  steg, full liste gjennom appen, og det stegene henter fra siden).
  *Forslag:* testene legges til. Noen av dem er alt dekket av de lave under
  (AKF7a og c); resten venter.
  *Svar 09.12 kl. 01:35 (gruppens svar, rådet anbefalte det):* som foreslått.

### De lave (stående regel 08.12 kl. 21:43)

*Svar: stående regel 08.12 kl. 21:43:* forslaget bygges. Bygget 09.12 på
grenen for PR 2, etter at PR 1 med de lave derfra var flettet inn
(`c1e562ec`).

- **Bygget:** BL4, ECH8 og AKF6 (merket og kravet i steg 24 er samme celle),
  BL5 (raden om panelet står bare fra 1056 px), BL8 (en feilside får ikke
  sidenavnet), BL9 og ECH6 (velgerne i boksen står i `try`), BL10 og ECH10
  (ringen rundt panelet står fast i vinduet, og ringene tegnes på nytt etter
  et klikk og når tabellen åpnes eller lukkes), BL11 og ECH5 (samme måling
  av bredden som panelskriptet), BL14 og BL15 (dokstrengen og kommentaren),
  BL16 og AKF10 (README-en: «de andre sidene»), ECH7 og AKF4 (kopiene har
  ingen tellinger og kan ikke brukes, og brikken for omsetning er ikke
  «Alle»), ECH9 («Følg en aksje» med søk og filtre er samme side, og Esc i et
  søkefelt med tekst lukker ikke omvisningen), ECH11 (stegnummeret lagres,
  så «Notater» i steg 29 ikke lukker omvisningen), ECH12 og TH12 (prøven ved
  390 px også i Min liste, «Følg en aksje» og Innstillinger, i full bredde
  nederst), AKF5 («Følg» med klassen fra appen, og «ikke målt ennå» i kursiv),
  AKF7a og AKF7c (steg 24 med tabellen lukket, og «Ferdig» uten «Lukk» i
  siste steg), AKF9 (demoteksten «demoen henter ikke, så den blir stående»),
  TH8 (konstantene i steg 23, 24 og 27), TH9 (setningene i `ORDRETT`), TH10
  (ankrene også i den ekte, med symbolet til eksempelet), TH11 (fire små
  ringer og ingen stor i steg 25), TH13 (kommentarene ved avtrykkene), TH14
  (30 s per oppstart av nettleseren).
- **Står, med grunnen:** BL6 og BL7 er gruppens låste tekst i steg 29 og 22.
  BL13 («Venter på henting» står ikke på /folg) er svaret på spørsmål 12:
  raden står som forklaring på hva som skjer etter «Følg». AKF7b og d: steg
  26 under 1056 px er med i prøven ved 390 px (Min liste), men panelet
  måles ikke der; den ekte versjonen i nettleseren er ikke laget. AKF8: ordene
  fra PR 2 står i «PR 2: det som ble gjort» og i spørsmål 11, 13 og 14.

### Rettingene etter svaret kl. 01:35 (PR 2)

*Lagt til 2026-12-09 (`date`).* Bygget på grenen for PR 2 etter at PR 1 med
rettingene sine er flettet inn, med en test for hver.

- **G13:** steg 26 skriver det gamle valget for panelet tilbake i
  localStorage rett etter at det har åpnet panelet, så en ny lasting, en
  lenke eller nettleserens Tilbake i steget ikke lar panelet stå åpent
  etterpå.
- **G14:** er panelet alt åpent, ringes det og står til venstre i steget, som
  når steget åpner det, så boksen nede til høyre ikke dekker det. Etter steget
  står det åpent, på brukerens side, og valgene er som før.
- **G15:** med full liste har steg 28 raden «Lista er full» med teksten siden
  viser (`valg.FULL`) i stedet for «Følg – legger aksjen til». Funnet ved
  byggingen: i et bytte (`/folg?bytt=…`) sier radene «Bytt inn», ikke «Lista er
  full» (`folg.html`), så `_lista_er_full` i `src/app.py` regner ikke et bytte
  som full liste, og steg 27 og 28 har ikke teksten der
  (`test_et_bytte_har_bytt_inn_ved_radene_ogsaa_med_full_liste` i 8.35 fant
  det).
- **G16:** steg 22 sier «Det står over hver bransje.»
- **G17:** ført i `docs/ux-logg.md` som videre arbeid (U155).
- **G18:** følger G1: Min liste og børsometeret uten aksjer har verken
  omvisningen eller knappen (testene fra PR 1), og et steg på børsometeret
  som mangler, telles ikke (G3).
- **G19:** følger G2: testen for ringene i vinduet kjøres også mot den ekte
  versjonen på «Følg en aksje». Den lille ringen rundt «Utenfor målingen»
  står bare når merket er i de tre øverste radene steget ringer; lenger ned
  faller den bort, som i spørsmål 10, og raden om merket står. Testbasen for
  den ekte versjonen har ikke «Utenfor målingen» langt nede, så testen mot
  den besto også før rettingen; det er bare testen av stegets velger som
  feilet da.
- **G20:** testene for «Neste» fra steg 26 til «Følg en aksje» med panelet
  til høyre og til venstre, steg 26 smalere enn 1056 px, og at steg 27 og
  28 uten full liste ikke har `valg.FULL`, gjennom appen etter «Fjern» i
  demoen (testbasen for den ekte versjonen er også full). Steg 24 med
  tabellen lukket (TH1), «Ferdig» i siste steg (TH5) og merkene mot siden
  (TH7, nå for alle de ti delene) var alt prøvd.

**Testene.** 13 nye (5 uten nettleser og 8 i nettleseren), og `ORDRETT` for
steg 22 og 28. Mot koden før rettingene (flettingen `58730d4a`) feilet 5 av
de 12 første (G13, G14, G15, G16 og velgeren i G19); de andre vokter det som
alt holdt. Testen for et bytte kom etter at 8.35 fant feilen. Kjørt lokalt
09.12 kl. 02:52–03:30, én pytest om gangen: storyfilene og
nettlesertestene 86 bestått; storyfila, 8.35, avtrykkene og vernene 705
bestått og 3 som feilet (`ORDRETT` for steg 22 og 28, og bytte-feilen over)
og ble rettet; dokumentene, hjelpefeltet, panelet, innstillingene,
børsometeret, demoen og `test_app` 1269 bestått; etter rettingene
storyfilene, nettlesertestene, 8.34, 8.35, ruff og avtrykkene 390 bestått.
## Gjennomgangen av rettingene (09.12)

*Lagt til 2026-12-09 (`date`).* Fire roller leste rettingene etter svaret
kl. 01:35 på `6cfc9e75` 09.12 kl. 03:33–03:45: AKF, BL, TH og ECH, ingen
høye. Like funn er slått sammen.

### Til gruppen (middels, regel 25)

Står åpne til gruppen har svart, og er ikke bygget: R1 (to setningsdeler i
`docs/hjelp.md` som flettingen av PR 1 inn i PR 2 tok bort), R2 (G14 er
bygget annerledes enn forslaget), R3 (G19 er bygget annerledes enn svaret),
R4 (G11 gir to felt samtidig i steg 3), R5 («Følg» i steg 27 eller 28 går
til `/folg?kode=…`, og omvisningen fortsetter der). R6 (`valg.FULL` i både
steg 27 og 28) er gruppens tekst og står. AKF6 hører til R3 og venter.

*Rettet 2026-12-09 (`date`):* gruppen svarte 09.12 kl. 11:12 på R1–R6, alle
etter rådets anbefaling. Svarene står her, ved hver R:

- **R1:** *Svar 09.12 kl. 11:12 (gruppens svar, rådet anbefalte det):* setningsdelene settes tilbake i
  PR 2 som på `5289446e`, og resten av `docs/` sjekkes for flere tap.
- **R2:** *Svar 09.12 kl. 11:12 (gruppens svar, rådet anbefalte det):* G14 godtas som bygget: et
  panel som alt er åpent, står til venstre i steg 26, og boksen står på samme
  sted i alle steg. Svarlinja ved G14 får en Rettet-linje, og testen prøves
  med «Lukk» og «Neste».
- **R3:** *Svar 09.12 kl. 11:12 (gruppens svar, rådet anbefalte det):* velgeren blir
  `1:#foelgbare .utenformerke` igjen, og rullingen fra G2 tar den inn. En
  liten ring som ikke kommer i vinduet sammen med ankeret, tegnes ikke
  (spørsmål 10). Regelen gjelder også ECH4, og `xfail` tas bort. AKF6 følger
  R3.
- **R4:** *Svar 09.12 kl. 11:12 (gruppens svar, rådet anbefalte det):* i steg 3 med «Mine notater» åpent
  til høyre står panelet til venstre, som i steg 26, og hjelpen over det, så
  siden gir plass til ett felt. Med test ved 1056 og 1366 px.
- **R5:** *Svar 09.12 kl. 11:12 (gruppens svar, rådet anbefalte det):* `sammeAdresse` godtar `/folg` bare
  uten `kode=` og `bytt=`; ellers lukkes omvisningen stille, som ved en
  lenke. Med test.
- **R6:** *Svar 09.12 kl. 11:12 (gruppens svar, rådet anbefalte det):* når lista er full, tas avsnittet
  `valg.FULL` ut av steg 27, fordi steg 28 har raden. Ingen ny tekst.
- **Ordene i et bytte** i steg 28, «Bytt inn – legger aksjen til i stedet
  for den du bytter ut», er godkjent i samme svar.

På grenen for PR 1, der koden for ringene og steg 3 står:

- **R3:** `tegnRingene` i `hjelp.js` tegner ikke en liten ring som står
  utenfor vinduet etter rullingen. `test_ringene_og_knappene` krever at ingen
  liten ring i demoen faller utenfor ved 1366×768 og 1920×1080, og `xfail`
  er tatt bort fra testen ved 390 px (ECH4). Velgeren i steg 28 og testene
  for den står i PR 2.
- **R4:** klassen `omvisning-hjelpen` i steg 3 legger nå panelet til venstre
  og hjelpen over det (`stil.css`), uten å endre brukerens valg. Testen
  måler ved 1056 og 1366 px at hjelpen og panelet står til venstre, at
  siden gir plass til ett felt (432 px), og at panelet står til høyre igjen
  etter steget.

### De lave (stående regel 08.12 kl. 21:43)

*Svar: stående regel 08.12 kl. 21:43:* forslaget bygges. På grenen for PR 1:

- **AKF3:** «sto stille» står i setningsformene i «Til gruppen før
  flettingen».
- **AKF4 og ECH9:** docstringen til `_basen_har_aksjer`, kommentarene til
  `fortsett` og `paaSiden` i `hjelp.js` og linja ved G1 over sier det koden
  gjør: en side med basefeil har ingen omvisning, og omvisningen fortsetter
  etter F5 når basen virker igjen. En test krever at en side med basefeil
  ikke har omvisningen.
- **AKF9:** `updated` er satt fra `date`, og punkt 9 i «PR 1: det som ble
  gjort» har en Rettet-linje.
- **BL3:** `docs/hjelp.md` sier at tallet etter «av» kan gå ned når noe
  mangler på en side lenger ut.
- **TH2:** testen sier hvor mange små ringer som kan mangle ved 768 px: én i
  steg 14 og én i steg 17.
- **TH3:** testen ved 390 px krever at steg 2 og 7 ringer noe i tabellen, og
  at hver ring står innenfor tabellen og vinduet sidelengs.
- **TH4:** docstringen til Node-testen for telleren sier hva den vokter.
- **TH5:** testen for merkene mot siden kjøres også med den ekte versjonen,
  og en test krever at klassene i de to unntakene står i malene.
- **ECH4:** testen for ringene i vinduet kjøres også ved 390 × 844 for alle
  delene. På aksjesiden står en liten ring i steg 14 under vinduet. Rettingen
  er regelen i R3, så den delen er merket som ventende (`xfail`, strict) til
  gruppen har svart. *Rettet 2026-12-09:* `xfail` er tatt bort etter svaret
  kl. 11:12 på R3.
- **ECH5:** et steg som manglet, men finnes nå, tas ut av lista over stegene
  som mangler (`OMVISNING.oppdaterMangler`), så telleren aldri viser «Steg 0
  av N».
- **ECH8:** etter «Lukk» eller Esc i steg 3 får det omvisningen gir fokus til,
  fokuset tilbake, ikke «?» i tabellen.

På grenen for PR 2, etter at PR 1 med de lave over er flettet inn:

- **AKF5:** U155 sier «steg 27», med en datert linje under tabellen om hvor
  raden kommer fra og hvorfor den står der.
- **AKF7:** testen for steg 24 kjøres også med tabellen åpen fra før, og
  krever at den står åpen etterpå.
- **AKF8, BL4 og TH6:** testen for en side med basefeil krever at den ikke
  har omvisningen, og grenen fra BL8 i `_omvisningen`, som ikke lenger kunne
  nås, er tatt bort.
- **AKF9:** `updated` er satt fra `date` i `docs/ux-logg.md` og her.
- **BL6:** «Lista er full» i boksen er dempet og brytes ikke, som i lista
  (`stil.css`).
- **TH5:** en test krever symbolet til eksempelet i steg 23.
- **TH8:** i et bytte sier steg 28 «Bytt inn – legger aksjen til i stedet for
  den du bytter ut», med ordet knappen på radene har (`_et_bytte` i
  `src/app.py`). Ordene står i «Til gruppen før flettingen».
- **TH9:** kommentaren ved `AVTRYKK_BAK_BILDET` sier G1–G19.
- **ECH7:** når steg 26 forlates, skrives valget fra før steget tilbake bare
  der localStorage fortsatt har det omvisningen la der. Har brukeren trykket
  «Lukk» eller «Flytt» i panelet i steget, står det.

På grenen for PR 2, etter svarene kl. 11:12 (`date`):

- **R1:** setningsdelene «til venstre fra 1056 px og ellers under «?»» og
  «steget om toppen av aksjesiden» står igjen i `docs/hjelp.md`, som på
  `5289446e`. Resten av `git diff 5289446e 3b2a6d65 -- docs/` er sjekket:
  utenom tallet på steg og «stegene» om notatene er det bare det PR 2 har
  lagt til, og dagsfila.
- **R2:** svarlinja ved G14 har en Rettet-linje, og testen for G14 kjøres med
  «Lukk» og «Neste».
- **R3:** velgeren er `1:#foelgbare .utenformerke`. I demoen står det første
  merket i rad 4, og ringen tegnes rundt det. Med en testbase der det første
  merket står i rad 41 (40 oppdiktede aksjer med høy omsetning, bransjen fra
  `ferdige_lister.BRANSJE`), står ingen liten ring utenfor vinduet ved
  1366×768 og 1920×1080. AKF6 er tatt med dette.
- **R5:** `sammeAdresse` godtar `/folg` bare uten `kode=` og `bytt=`, så
  «Følg» og «Bytt inn» på en rad lukker omvisningen stille. Raden for et
  bytte i steg 28 (TH8) vises derfor ikke i omvisningen; den står, fordi
  ordene er godkjent.
- **R6:** avsnittet `valg.FULL` er tatt ut av steg 27; steg 28 har raden.
- **Hjelpen** sier også at panelet står til venstre under hjelpen i steg 3
  (R4), og at «Følg» og «Bytt inn» på en rad lukker omvisningen (R5).

## Flettet 09.12

PR #205 (steg 1–21) er squash-flettet i `382d8b30` onsdag 09.12 kl. 17:00, låst til head-en `a09a3b75`, og PR #206 (steg 22–29) i `737d151f` kl. 19:07, låst til head-en `ca0172f0`, etter gruppens svar 08.12 kl. 16:15 (delene), 16:55, 17:44, 21:43 (stående regel) og 22:20, og 09.12 kl. 01:35 (G1–G20), 11:12 (R1–R6), 11:20 (steg 14), 17:00 («lest, flett») og 18:42 (macOS-køen), i `docs/ai-prompts/2026-12-08.md` og `2026-12-09.md`. CI på head-en til PR #205 var grønn i alle fire jobbene (run 48280324850); i kjøringen på main etter flettingen (run 48343456021) ble macOS-jobben avbrutt i kø uten steg, og den var grønn da den ble kjørt på nytt. For PR #206 ble basen satt til main, og main ble flettet inn i `ca0172f0`; konfliktene etter squashingen av PR 1 ble løst med PR 2 sine filer, så treet er PR 2-head `29908790` pluss dagsfila. CI var grønn i alle fire jobbene (run 48343568988, forsøk 6), etter at macOS-jobben var avbrutt fem ganger etter om lag 15 minutter i kø uten steg (ført i spesifikasjonen for 9.33). Omvisningen har 29 steg i demoen og 28 i den ekte, med knappen «Omvisning» i stripa i stedet for «Vis meg rundt», «Spill av omvisningen» og tilbudet. Den åpner seg selv første gang oversikten åpnes, men står ikke på en side uten aksjer. Boksen på oversikten heter «Slik leser du signalet», og Retning sorteres Positiv, Blandet, Negativ, Ingen og Ukjent sist. Ingen migrering. Gjennomgangene med fire roller på Opus, som bare leste, ga 67 funn i PR 1 (G1 og G2 høye), 52 i PR 2 og 34 i rettingene. G1–G20 og R1–R6 er bygget etter gruppens svar, og de lave etter den stående regelen 08.12 kl. 21:43; G17 er utsatt som U155 i `docs/ux-logg.md`. Etter R1–R6 er ikke en ny full runde tatt. Lokalt er storyens tester og de berørte filene kjørt, én pytest om gangen; hele settet er kjørt i CI. Den ekte versjonen ble startet på nytt 09.12 etter kopien `ose-foer-8-37b-2026-12-09.db`, og webserveren migrerte basen til versjon 17 (`0017_notatlinje.sql` fra 8.37b); omvisningen virker der (gruppen 09.12 kl. 19:32). Bildene i `docs/appen/` er ikke tatt på nytt. Storyen ble bygget av byggeagenter på Opus.
