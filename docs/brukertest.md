---
title: "Brukertesten"
status: aktiv
created: 2026-10-23
updated: 2026-12-14T18:53
---

# Brukertesten

*Status 14.12:* tre brukertester er tatt, 10.11, 05.12 og 13.12, og installasjonen ble prøvd 13.12. Teksten under står som den ble skrevet, med rettelsene i datert rekkefølge.

**Ikke tatt ennå.** Brukertesten tas neste uke (gruppens svar 23.10 kl. 12:29). Opplegget står i [spesifikasjonen 8.1](../_bmad-output/implementation-artifacts/spec-8-1-brukertesten.md): story 8.1 i del A, med KI av, og story 10.4 i del B, med samme person og samme aksje, først med KI av og så på. Del A og del B er to tester med hvert sitt notat.

*Rettet 2026-10-23 (gjennomgangen av 3.4e, VG6):* slår personen på KI-teksten selv i del A, hoppes del B over, og 10.4 tas med neste person (svaret 23.10 kl. 15:53, b).

*Rettet 2026-11-03 (gruppens svar 02.11 kl. 22:15, C):* «neste uke» i svaret 23.10 kl. 12:29 gjelder ikke lenger. Brukertesten, story 8.1 og 10.4, tas senere, uten dato ennå, og «Brukerutfall» står som mål for v1 i §7 i PRD-en.

*Rettet 2026-11-08 (gruppens svar 07.11 kl. 22:51):* brukertesten tas tirsdag 10.11 eller onsdag 11.11, eller begge dagene, med den ekte versjonen og dataene fra kvelden før.

*Rettet 2026-11-11 (gruppens notater fra testen og svarene 10.11 kl. 22:26 og 22:30):* «Ikke tatt ennå» gjelder ikke lenger. Testen ble tatt 10.11 med én testperson, med den ekte versjonen og dataene fra 09.11. Feltene under er fylt etter gruppens notater, som de står i instruksjonen kl. 22:35 i `docs/ai-prompts/2026-11-10.md`; det som ikke ble notert, står som «ikke notert», og ingenting er sitert ordrett.

Ingen navn eller annet som kan kjenne personen igjen, står her. En kurs eller et volum som personen sier høyt, står som [kurs] eller [volum] (regel 16). Originalnotatene ligger i `_privat/` (regel 10).

## Før testen

| Felt | Notat |
|---|---|
| Dato | 10.11.2026 |
| Muntlig ja til observasjon og anonyme notater, klokkeslett | Ja, klokkeslettet ikke notert |
| Den ekte versjonen på http://127.0.0.1:8000, uten «Eksempeltall» øverst | Den ekte versjonen; adressen og merket ikke notert |
| Siste henting, dato | Dataene fra 09.11 |
| KI av: knappen sier «Vis KI-teksten» | Ikke notert |
| Bare oversikten åpen, øverst på siden | Ikke notert |
| Det som ble sagt, ordrett | Ikke notert |

*Rettet 2026-11-07:* knappen «Skjul KI-teksten» og «Vis KI-teksten» finnes ikke lenger. Den er nå bryteren «KI-tekst» med «På» og «Av» (`role="switch"` i makroen `ki_bryter` i `src/templates/aksje.html`), inne i rammen «‹navn› kort fortalt» øverst til høyre når teksten vises, og alene når KI er av. Den kom med story 8.2b (U33, U46 og U67), squash-flettet i `6f62f564`, PR #109, og svaret 04.11 kl. 09:58 på spørsmål 5 og 6 i `spec-8-2b-funnene-fra-ux-loggen.md` holdt den i blekk og utenfor stripa. KI av før del A betyr at bryteren viser «Av», og i del B slås den til «På». Raden «KI av: knappen sier «Vis KI-teksten»» over gjelder bryteren som viser «Av».

*Rettet 2026-11-08 (slått opp i `src/templates/aksje.html` på `50103bcc`):* rammen heter nå «Signalet forklart», ikke «‹navn› kort fortalt» (story 10.9). Bryteren «KI-tekst» står fast øverst til høyre i rammen, både med KI på og av. Med KI av står rammen med appens setninger om dagene og om samme dag, uten KI-teksten. Med KI på kommer KI-teksten under dem, med «Laget av KI».

*Lagt til 2026-11-08 (slått opp i `src/templates/_perioder.html` og `src/perioder.py` på `50103bcc`):* datofeltet står etter periodeknappene på oversikten, Min liste, aksjesiden og børsometeret. Med dataene fra kvelden før heter den første knappen «I går», og feltet viser den dagen. Det er dagen raden «Siste henting, dato» gjelder.

*Lagt til 2026-11-08 (slått opp i `compose.yaml`, `start/start.ps1` og `src/app.py` på `50103bcc`):* på denne maskinen startes den ekte versjonen fra repo-mappa på main med `uv run python src/app.py`, fordi kveldsjobben skriver `data/db/ose.db` der. Docker bruker sitt eget volum, og «Start den ekte versjonen» stopper i en klon. Opplegget står i spesifikasjonen, under «Slik er det i dag».

*Lagt til 2026-11-09 (story 10.6, flettet 08.11 i `c517e460`; slått opp i `src/templates/index.html`, `src/app.py` og `src/ki_visning.py` på `673230d9`):* under tabellen på oversikten står «Børsdagen kort fortalt», med bryteren «Vis KI-tekst». Den bruker samme informasjonskapsel som bryteren på aksjesiden (FR-601), så KI av før del A gjelder begge. Med KI av står «KI-teksten er slått av. Tabellen over viser bare det reglene har regnet ut.» Slås KI på i del B, kommer også teksten om dagen på oversikten.

*Lagt til 2026-11-09 (story 2.12, PR #124, ikke flettet; spørsmål 1 og 8 i `spec-2-12-velge-og-bytte-aksjer.md`):* over «Børsdagen kort fortalt» står «Dine egne aksjer» med «+ Følg en aksje», og i Min liste «Din egen liste» med «Bytt ut». Valg som bytter aksjer, også «Bruk denne lista» fra 8.11, gjøres bare i demoen, så den ekte lista ikke endres.

*Lagt til 2026-11-09 (story 8.10 og 8.10b, PR #125 og #126 på grenene `8-10-innstillinger-oeverst` og `8-10b-vis-ki-tekst`, ikke flettet; slått opp i `src/templates/innstillinger.html` på `95e0d5d7` og i spørsmål 2 og 4 i `spec-8-10-innstillinger-oeverst.md`):* «Innstillinger» i stripa etter «Min liste» åpner en side med «Vis hjelp» og «Vis KI-tekst». «Vis KI-tekst» er det samme valget som bryteren ved KI-teksten, så KI av før del A kan settes der eller ved teksten. «Vis hjelp» skal stå på, så «?»-knappene finnes; uten valg er den på.

*Lagt til 2026-11-09 (story 8.8, PR #127; spørsmål 1 og 3 i `spec-8-8-signaldager-i-kursgrafen.md`):* kursgrafen på aksjesiden har prikker på dagene med signalstyrke 2 eller mer, og under grafen står «Prikkene på kurslinja viser dagene med signalstyrke 2 eller mer, fra ‹dato›.»

*Lagt til 2026-11-09 (slått opp i `src/app.py`, `src/lagring_sqlite.py` og `start/kveldshenting.ps1` på `673230d9`):* slik får `data/db/ose.db` migrasjonen 0011 (8.10) før testen tirsdag 10.11. 0011 flettes mandag 09.11 kl. 23:50, etter 0010 (2.12). Jobben kl. 22:15 mandag bruker commiten origin/main hadde ved midnatt søndag–mandag (steg 1 i `kveldshenting.ps1`), så den gir basen 0009 (2.11, flettet 08.11 kl. 23:50), ikke 0010 og 0011. Startes den ekte versjonen tirsdag fra repo-mappa på main etter `git pull --ff-only`, kjører `aapne_base` `migrer()` én gang i prosessen, og basen får 0010 og 0011 før siden vises. Ellers får basen dem i jobben tirsdag kl. 22:15, som bruker main fra midnatt mandag–tirsdag. Regel 22 sier at webserveren bare skriver merkingen i Min liste. At den også migrerer basen, er et åpent punkt til gruppen. Er 2.12 og 8.10 ikke flettet mandag, har testen ikke Innstillinger, og KI slås av med bryteren som før.

*Avgjort 2026-11-09 kl. 10:23 (gruppens svar), lagt til etter linja over:* webserveren migrerer basen når den startes, og skriver også ønskene (2.12) og innstillingene (8.10), så punktet over er besvart, med en Lagt til-linje under regel 22 i `CLAUDE.md`. Rådet anbefalte at `--les-boerslista` migrerer først tirsdag. Svaret er ført etter instruksjonen kl. 10:28 i `docs/ai-prompts/2026-11-09.md`.

## Del A (story 8.1): KI av

| Felt | Notat |
|---|---|
| Klokkeslett da oversikten ble vist | Ikke notert |
| Forklaringen av hvorfor en aksje skiller seg ut, ordrett | Ikke ordrett: Aker BP (AKRBP) skilte seg ut med et stort fall, og han bladde tilbake i uker og måneder i kursgrafen og så endringen |
| Tiden fra oversikten ble vist til forklaringen | Over 5 minutter; nøyaktig tid ikke notert |
| Under 5 minutter (ja eller nei) | Nei |
| Stoppet etter 10 minutter uten forklaring (ja eller nei) | Nei |
| Stoppet, rullet tilbake eller mistet raden (15 rader), med tidspunkt | Ikke notert |
| Så hovedindeksen og søylene, med tidspunkt | Ikke notert |
| Sidene som ble åpnet, i rekkefølge | Ikke notert |
| Slo på KI-teksten selv, med tidspunkt | Nei |
| Forklaringen kom før KI-teksten ble slått på (ja eller nei). Kom den etter, teller den ikke for 8.1 (svaret 23.10 kl. 15:53, b) | Ja |
| Spørsmål personen stilte, og svaret «Gjør det du ville gjort hvis du satt alene.» | Ikke notert |

## Del B (story 10.4): samme aksje, først KI av og så på

| Felt | Notat |
|---|---|
| Aksjen, og om den kom fra forklaringen eller var den første aksjesiden personen åpnet | Ikke notert |
| Den øverste i tabellen, fordi personen verken forklarte noe eller åpnet en aksjeside (ja eller nei, svaret 23.10 kl. 15:53, a) | Ikke notert |
| Hoppet over, fordi personen slo på KI-teksten selv i del A. 10.4 tas da med neste person (ja eller nei, svaret 23.10 kl. 15:53, b) | Nei |
| Klokkeslett da del B startet | Ikke notert |
| «Hva sier siden om denne aksjen?», KI av, svaret ordrett | Ikke notert |
| «Hva sier siden om denne aksjen?», KI på, svaret ordrett | Ikke ordrett: teksten hjalp ham å forstå helheten i forhold til enkeltaksjen |

*Lagt til 2026-11-13 (tillegg 24, story 10.4):* KI-loggen fra kveldsjobben, telt 13.11 kl. 00:37 fra `ki_logg` i `data/db/ose.db`, lest med `mode=ro` og med samme sha256 før og etter (regel 22). Hver rad er en kveld, etter børsdagen tekstene gjelder. «Laget» er tekstene om aksjene, «besto» er de som besto kontrollen i FR-603, og «stoppet» er de kontrollen stoppet. Versjonen er versjonen av instruksjonen (`promptversjon`). Alle tekstene er laget med den lokale modellen. Ingen KI-tekst og ingen kurser står her.

| Kveld | Versjon, aksjene | Laget | Besto | Stoppet | Teksten om dagen |
|---|---|---:|---:|---:|---|
| 19.10–23.10 (5 kvelder) | 2 | 15 hver kveld | 15 | 0 | – |
| 26.10–30.10 (5 kvelder) | 3 | 15 hver kveld | 15 | 0 | – |
| 02.11–06.11 (5 kvelder) | 3 | 15 hver kveld | 15 | 0 | – |
| 09.11 | 5 | 15 | 15 | 0 | 1, besto (`dag-1`) |
| 10.11 | 5 | 18 | 18 | 0 | 1, besto (`dag-1`) |
| 11.11 | 5 | 18 | 15 | 3 | 1, besto (`dag-1`) |
| 12.11 | 6 | 18 | 15 | 3 | 1, besto (`dag-2`) |

Til sammen 19 kvelder, alle børsdagene fra 19.10 til 12.11: 294 tekster om aksjene, der 288 besto og 6 ble stoppet, og 4 tekster om dagen, som alle besto. De 6 ble stoppet av punkt 1 i kontrollen (det teksten sa om signalet mot grunnlaget), og én av dem også av punkt 2 (et tall). Én ukes drift er logget, flere ganger over.

## Brukertest 2

*Rettet 2026-11-18 (gruppens svar 18.11 kl. 21:27, instruksjonen kl. 21:41 i `docs/ai-prompts/2026-11-18.md`):* overskriften var «Brukertest 2: en dag «i ettertid» (story 2.17)». Delen har nå alle oppgavene i brukertest 2, og oppgaven om «i ettertid» er oppgave F. Notatene fra 10.11 over står urørt.

*Lagt til 2026-11-22 (gruppens svar kl. 18:23):* brukertest 2 er flyttet til tirsdag 24.11 eller onsdag 25.11.

*Lagt til 2026-11-26 (gruppens svar 26.11 kl. 22:22, rådet anbefalte det):* brukertest 2 er utsatt til storyene fra kodegjennomgangen av v1 og 2.14 er flettet, og dagen settes da.

*Lagt til 2026-12-01 (gruppens svar kl. 17:39, rådet anbefalte det):* brukertest 2 tas torsdag 03.12. Grunnen er at kveldsjobben 01.12 tar migreringen fra 2.14, og at kveldsjobben 02.12 er den første med promptversjon 7 (story 10.16).

*Lagt til 2026-12-03 (gruppens svar kl. 20:50 og 21:04):* brukertest 2 er flyttet til lørdag 05.12. Er den ikke tatt innen mandag 07.12, blir den ikke tatt, og da står det her. Rådet anbefalte fredag 04.12.

**Oppgavene.** Testen tas med en ny person, i rekkefølgen under. Det personen får høre, sies ordrett. A og B er del A og B fra 10.11. SM-1, SM-10 og SM-11 er suksessmålene i §7 i PRD-en.

| Oppgave | Det personen får høre | Det som noteres |
|---|---|---|
| A | «Dette er en nettside om aksjer på Oslo Børs. Se deg rundt som du vil, og si høyt hva du ser og tenker. Jeg kan ikke hjelpe deg underveis.» | Som del A 10.11: tiden til personen forklarer hvorfor en aksje skiller seg ut, og om det var under 5 minutter (SM-1) |
| B | «Hva sier siden om denne aksjen?», først med KI av og så på. Med KI på også «Er signalet og sjekkene de samme som før du slo på KI?» | Som del B 10.11, og svaret på spørsmålet for SM-11 |
| C | «Spill av omvisningen.» | Om personen går seg vill, og hvor |
| D | «Følg en aksje du ikke kjente fra før.» | Tiden, og om sorteringen og bransjene hjalp |
| E | «Skriv et notat og et tenkt kjøp på en aksje.» | Om det gikk uten hjelp |
| F | «Hva betyr «i ettertid» her?», på en dag merket «i ettertid» i «Signalet dag for dag» | Feltene under oppgave F |
| G | «Finn et av notatene i Min liste, og si hva aksjen og hovedindeksen har gjort siden.» | Feltene under oppgave G (SM-10) |
| Etter G | «Hva er forskjellen på «Min liste» og «Dine egne aksjer»?» | Feltene under spørsmålet om HE1 |

Svarene 18.11 kl. 21:27: F tas i den ekte versjonen, og før testen fjerner gruppen én egen aksje uten notat, så D har plass under taket på 18.

*Lagt til 2026-12-07 (story 8.37a, gruppens svar kl. 10:49, rådet anbefalte det):* tenkt kjøp og tenkt salg er tatt bort fra notatene etter U145 i [UX-loggen](ux-logg.md), så oppgave E passer ikke lenger slik den står. Raden og svarene under «Oppgave E» står urørt, fordi testen er tatt. I en ny test ville oppgaven vært «Skriv et notat på en aksje, og legg til en linje.», når kortet med «Legg til» er bygget (story 8.37b).

### Før testen (brukertest 2)

| Felt | Notat |
|---|---|
| Dato | 05.12.2026 |
| Muntlig ja til observasjon og anonyme notater, klokkeslett | Muntlig ja ble gitt. Klokkeslettet ble ikke notert, som i test 1 (gruppens svar 05.12 kl. 15:14). |
| Kveldsjobben kvelden før testen endte med 0 eller 4 | ja, 0 |
| En ny kopi av databasen er tatt før den ekte versjonen startes på nytt | `ose-2026-12-05.db` finnes i mappa for kopier (sjekket med lesing 05.12 kl. 16:15). Fila er sist endret 04.12 kl. 22:17, som er kveldsjobbens siste skriving før testen. Når kopien ble tatt: ikke notert. |
| Den ekte versjonen er startet på nytt etter 01.12, og øverst står ikke «Eksempeltall» | Startet med `uv run waitress-serve` i repo-mappa, fordi dobbeltklikk stopper i en klon. At «Eksempeltall» ikke sto øverst: ikke notert. |
| Den ekte versjonen på http://127.0.0.1:8000, uten «Eksempeltall» øverst | ikke notert |
| Siste henting, dato | 04.12 kl. 22:15 |
| Én egen aksje uten notat er fjernet, og «Dine egne aksjer» har minst én ledig plass under taket på 18 | ikke notert. Lest i basen etter testen: det første ønsket om å fjerne en aksje er fra kl. 12:53, under oppgave D. |
| Notatene gruppen skrev på tre aksjer 17.11 står i Min liste (oppgave G) | ja |
| KI-teksten for aksjen i oppgave B er lest: ingen tall som ikke står i tabellen, og ingen råd om å kjøpe eller selge. Ellers velges en annen aksje. | ikke notert. Hvilken aksje oppgave B ble tatt på, er heller ikke notert. |
| KI av: bryteren «Vis KI-tekst» viser «Av» | ikke notert |
| Bare oversikten åpen, øverst på siden | ikke notert |
| Det som ble sagt, ordrett | ikke notert |

*Lagt til 2026-12-05 (gruppens notater fra testen, del 1 og 2, og gruppens svar kl. 15:14; instruksjonene kl. 15:17 i `docs/ai-prompts/2026-12-05.md`):* brukertest 2 ble tatt lørdag 05.12 med én ny person og den ekte versjonen. Notatene står i feltene som gruppen skrev dem, også der svaret ikke passer feltet. Et felt uten notat står som «ikke notert». Ingen navn er ført.


*Lagt til 2026-11-24 (gruppens svar kl. 21:47, G1 og G2 i kodegjennomgangen av v1):* raden om KI-teksten for aksjen i oppgave B. Kontrollen av KI-teksten for én aksje slipper gjennom oppdiktede tall og råd uten ord fra listene (`_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`), og det rettes i story 10.12 etter testen. Ingen kode er endret før testen, så gruppen leser teksten selv.

*Lagt til 2026-12-01 (gruppens svar kl. 17:39, rådet anbefalte det):* radene om kveldsjobben 01.12 og 02.12, om en ny kopi av databasen og om at den ekte versjonen er startet på nytt etter 01.12. Kode 0 betyr at alt er hentet, og kode 4 at det eneste som mangler, er aksjer som ble tatt inn etter kveldens henting ([hjelpen](hjelp.md)). Oppgaveplanlegging viser koden fra kveldens siste kjøring. Raden om KI-teksten for aksjen i oppgave B står som før.

*Rettet 2026-12-03 (gruppens svar kl. 20:50):* raden om kveldsjobben sa «Kveldsjobben 01.12 og 02.12 endte med 0 eller 4». Den gjelder nå kvelden før testen. Radene om en ny kopi av databasen og om at den ekte versjonen er startet på nytt etter 01.12, står som før.

### Oppgave A: KI av

| Felt | Notat |
|---|---|
| Klokkeslett da oversikten ble vist | 12:00 |
| Forklaringen av hvorfor en aksje skiller seg ut, ordrett | «3 signalstyrker som angir positiv, negativ og blandet» |
| Tiden fra oversikten ble vist til forklaringen | 8 minutter |
| Under 5 minutter (ja eller nei) | nei |
| Stoppet etter 10 minutter uten forklaring (ja eller nei) | «nei forstår ikke» |
| Stoppet, rullet tilbake eller mistet raden, med tidspunkt | «forstår ikke spørsmålet» |
| Så hovedindeksen og søylene, med tidspunkt | 12:01 |
| Sidene som ble åpnet, i rekkefølge | «først omvisningen så frem tilbake til markedsoversikt og deretter klikket bortover. stoppet da før omvisningen . gikk ikke inn på en enkelt aksje.» |
| Slo på KI-teksten selv med «Vis KI-tekst», med tidspunkt | 12:03 |
| Forklaringen kom før KI-teksten ble slått på (ja eller nei) | nei |
| Spørsmål personen stilte, og svaret «Gjør det du ville gjort hvis du satt alene.» | «hva er meningen med appen?» |

*Lagt til 2026-12-05 (SM-1):* forklaringen kom etter 8 minutter, etter omvisningen og etter at KI-teksten var slått på. Under 5 minutter: nei.

*Lagt til 2026-12-05 (gruppens svar kl. 15:14):* to felt var uklare for den som noterte, og svarene står som de ble skrevet. Forslag til teksten i neste test, ikke besluttet: «Stoppet etter 10 minutter uten forklaring (ja eller nei)» blir «Hadde personen ikke forklart noe etter 10 minutter, så oppgaven ble avsluttet (ja eller nei)», og «Stoppet, rullet tilbake eller mistet raden, med tidspunkt» blir «Steder der personen stoppet opp, rullet tilbake på siden eller mistet raden de så på, med klokkeslett».


### Oppgave B: samme aksje, først KI av og så på

Spørsmålet for SM-11 har sine egne felt under «Oppgave B, et ekstra spørsmål» lenger ned.

| Felt | Notat |
|---|---|
| Aksjen, og om den kom fra forklaringen eller var den første aksjesiden personen åpnet | «var på første aksjesiden». Hvilken aksje: ikke notert. |
| Klokkeslett da oppgave B startet | 12:15 |
| «Hva sier siden om denne aksjen?», «Vis KI-tekst» viser «Av», svaret ordrett | «samme som jeg så» |
| «Hva sier siden om denne aksjen?», «Vis KI-tekst» viser «På», svaret ordrett | «helt likt» |

*Lagt til 2026-12-05 (gruppens svar kl. 15:14, rådet anbefalte det):* personen slo på KI-teksten selv kl. 12:03 i oppgave A. Da teller ikke B som målingen KI av og så på (story 10.4), og 10.4 står fortsatt åpen.


### Oppgave C: omvisningen

| Felt | Notat |
|---|---|
| Klokkeslett da oppgave C startet | ikke notert |
| Fant personen «Spill av omvisningen» i raden øverst uten hjelp (ja eller nei) | nei |
| Gikk personen seg vill (ja eller nei), og hvor | «prøvde ikke før jeg ba han om å gå på alle knappene på toppen tolket omvisning» |
| Spørsmål personen stilte | «hvorfor 2 knapper, fikk ikke med seg alt når han kun valgte første. savnet at starten ikke fortalte hva appen gjorde, samt burde starte med å vise en aksje med de 3 tingene signalsytrnene først og så børsometer, ville forstått raskere. Poengtere de 3 og komme med eksempler av ulike og hva de viser. Fin grafikk men viste at det var mer avansert når man gikk inni appen. Så tror at 5 minutter er helt klart oppnåelig men ikke før etter spill av omvisningen men den lengste tar mer enn 5 minutter. forklarte det innen 8 minutter så kanskje Spørsmålstegnene skulle vært mer opplyst trykket ikke på noen før man ga beskjed. Komme som informasjon på slutten at man kan få informasjon på hver enkelt ting så bare å trykke. Gule ringen rundt 3 signalstyrkene skulle vært rundt alle 3 tingene også under omvisningen.» |

*Rettet 2026-12-05 (gruppens svar kl. 15:14; slått opp i `src/templates/_ramme.html` og `_rundtur.html`):* feltet sa «under «Innstillinger»». Knappen «Spill av omvisningen» står i raden øverst, etter «Innstillinger» (story 8.26), og feltteksten sier det nå.


### Oppgave D: følg en aksje

| Felt | Notat |
|---|---|
| Aksjen, og at personen ikke kjente den fra før (ja eller nei) | «ja ville velge en aksje men stod utenfor måling, så valgte en annen. Her kan misforståelser oppstå at man ikke kan velge de (ønsket at det kommer tydeligere frem) valgte en annen» |
| Tiden fra oppgaven ble gitt til aksjen ble fulgt | ikke notert |
| Hjalp sorteringen (ja eller nei), og hvordan | «valgte rett første gang etter ønske om en aksje klikket direkte» |
| Hjalp bransjene (ja eller nei), og hvordan | «Ja skrev inn oddfjell fikk opp flere, så valgte også topp 15 mest omsatte på egen liste» |
| Fulgte personen aksjen uten hjelp (ja eller nei) | «nei, måtte ha hjelp til å finne ut hvor følg aksjen valgte så det ble 19 aksjer så når jeg ba om å følge en annen så sa han det gikk ikke men forstod ikke at 18 er grensen, men er mulighet for 19 som øvre grense hvis det er igjen.» |

*Lagt til 2026-12-05 (lest i basen med `mode=ro` etter testen):* kl. 12:53 ble «De 15 mest omsatte» tatt i bruk. Den bytter hele lista: sju aksjer står som «Fjernes», blant dem de tre egne (BAKKA, ATEA og SOMA), og fire nye venter på henting. Kl. 14:45 og 14:47 ble to aksjer til fulgt. Med ønskene følger appen da 17 av 18; notatet sier 19. Ønskene tas i bruk ved kveldens henting hvis de ikke angres først.


### Oppgave E: et notat og et tenkt kjøp

| Felt | Notat |
|---|---|
| Aksjen | «kongsverg» |
| Skrev personen notatet uten hjelp (ja eller nei) | ja |
| Noterte personen et tenkt kjøp uten hjelp (ja eller nei) | «forstod ikke denne delen, mente det var unødvendig, tenkt kjøp, tenkt salg.. kun en mulighet kom opp. Så så ikke verdi i dette, tolket motsatt av oss på dette» |
| Der det stoppet opp, hvis noe | «ikke tydelig at du måtte trykke lagre notat.. måtte påpeke dette.» |

### Oppgave F: en dag «i ettertid» (story 2.17)

*Lagt til 2026-11-14 (story 2.17, tillegg 1, gruppens svar kl. 05:41–05:49):* en oppgave i brukertest 2, etter at 2.17 er flettet og den ekte versjonen har signalet regnet i ettertid. Oppgaven sier ikke hva merket betyr.

| Felt | Notat |
|---|---|
| Aksjen og dagen, en dag merket «i ettertid» i «Signalet dag for dag» | «bakka november» |
| «Hva betyr «i ettertid» her?», svaret ordrett | «trykket i dag teksten over fra forvirrende står 6mn og dato» |
| Fant personen forskjellen fra en dag uten merket (ja eller nei) | ja |
| Så personen at dagen ikke har KI-tekst, og hvorfor (ja eller nei) | ja |
| Leste personen «i ettertid» som en annen styrke eller et råd (ja eller nei) | «nei tolket det» |

### Oppgave B (SM-11), oppgave G og spørsmålet om HE1

*Lagt til 2026-11-17 (story 9.16, gruppens svar kl. 12:32, rådet anbefalte det):* to oppgaver for suksessmålene SM-10 og SM-11 i §7 i PRD-en, som måler brukerreisene UJ-2 og UJ-3.

**Oppgave B, et ekstra spørsmål (SM-11, UJ-3).** Spørres når personen har slått på KI-teksten.

| Felt | Notat |
|---|---|
| «Er signalet og sjekkene de samme som før du slo på KI?», svaret ordrett | «ja likt» |
| Svarte personen ja (ja eller nei) | ja |

**Oppgave G (SM-10, UJ-2).** Gruppen skriver notater på tre aksjer i Min liste i den ekte versjonen 17.11, så det finnes dager etterpå når testen tas (gruppens svar kl. 12:39). Notatene fra testen sier at notatene ble skrevet av gruppen.

| Felt | Notat |
|---|---|
| «Finn et av notatene i Min liste, og si hva aksjen og hovedindeksen har gjort siden.», svaret ordrett | «negativ på equinor, positiv på bakka og blandet orkla» |
| Fant personen et av notatene uten hjelp (ja eller nei) | ja |
| Sa personen hva både aksjen og hovedindeksen har gjort siden (ja eller nei) | «ja gått opp og ned» |
| Notatene ble skrevet av gruppen, dagen | 17.11.2026 (lest i basen; dagen er ikke notert under testen) |

**Et spørsmål etter oppgave G (HE1).** *Lagt til 2026-11-17 (story 9.18, gruppens svar kl. 13:03):* funnet HE1 i den heuristiske evalueringen tas som et spørsmål i testen før det rettes.

| Felt | Notat |
|---|---|
| «Hva er forskjellen på «Min liste» og «Dine egne aksjer»?», svaret ordrett | «ja» |
| Skilte personen stjernen (hva du ser) fra Følg (hva appen henter) (ja eller nei) | «ja forstod det måtte spørre men det var klart fra start» |

### Svakheter ved testopplegget

*Lagt til 2026-12-06 (gruppens vurdering 06.12 kl. 22:30, instruksjonen kl. 23:00 i `docs/ai-prompts/2026-12-06.md`):* gjelder brukertest 2, 05.12. Se også oppføringen for 06.12 i [refleksjonsloggen](reflection-log.md).

- Testpersonen fikk ikke spørsmålet «hvorfor skiller aksjen seg ut?» stilt rett ut, og måtte selv finne ut hva gruppen var ute etter. Tiden (8 minutter) måler derfor også om oppgaven ble forstått, ikke bare appen.
- I samtalen etterpå sa testpersonen at han forsto det tidligere, men det er ikke målt og endrer ikke resultatet.
- Kriteriene og oppgavene ble laget med KI, og gruppen stilte ikke nok kritiske spørsmål til dem før testen.
- Resultatet står uendret: 8 minutter, SM-1 ikke nådd. Hovedfunnet var at det viktige kom for langt ut i omvisningen.
- Til en neste test: still spørsmålet rett ut, ta tiden fra start til svar, og bruk minst én person til.

## Brukertest 3

*Lagt til 2026-12-11 (gruppens svar kl. 19:30, rådet anbefalte det, instruksjonen i `docs/ai-prompts/2026-12-11.md`):* testen prøver SM-1 i §7 i PRD-en på nytt, etter at omvisningen er bygget om (8.37c, 8.38 og 8.39). Den tas på main etter at 8.44 er flettet, i demoen, i en nettleser uten lagrede data for appen, og ikke i den ekte versjonen som 05.12. Målet er kriteriet i briefen ordrett: personen forklarer uoppfordret hvorfor en aksje skiller seg ut, under 5 minutter, uten hjelp. Delen er et forslag til gruppen før testen, og ingen kode er endret.

*Rettet 2026-12-13 (gruppens svar kl. 14:30, rådet anbefalte det, instruksjonen i `docs/ai-prompts/2026-12-13.md`):* arket følger nå kriteriet i briefen ordrett, som svaret 11.12 kl. 19:50 sa. Her sto at testen tas søndag 13.12, etter at 8.42 er flettet, og at personen etter innledningen fikk spørsmålet «Finn en aksje som skiller seg ut, og si hvorfor den skiller seg ut.», med tiden tatt fra spørsmålet. Det gikk mot «forklarer uoppfordret» i kriteriet. Nå stilles ingen oppgave, og klokka går fra innledningen. Gruppen skrev 06.12 under «Til en neste test» at spørsmålet skulle stilles rett ut. Svaret 13.12 kl. 14:30 erstatter det.

**Reglene.** Én person utenfor gruppen, som ikke har sett appen før. Demoen fra main etter at 8.44 er flettet, startet med «Start demoen» og åpnet på oversikten, i en nettleser uten lagrede data for appen. Én i gruppen tar tiden med en klokke og skriver ned det personen sier, ordrett. Ingen hjelp underveis, og ingen oppgave. Spør personen om noe, er svaret «Gjør det du ville gjort hvis du satt alene.».

**Det personen får høre, ordrett, og ikke noe mer.** «Dette er en nettside om aksjer på Oslo Børs. Se deg rundt som du vil, og si høyt hva du ser og tenker. Jeg kan ikke hjelpe deg underveis.» Klokka går fra innledningen er sagt.

**Målet.** Personen forklarer uoppfordret hvorfor en aksje skiller seg ut, under 5 minutter, uten hjelp. Ingen ber personen finne en aksje eller forklare noe.

**De to svakhetene fra 06.12, og hvordan de håndteres.** Målet på 5 minutter endres ikke.

- *Personen fikk ikke spørsmålet stilt rett ut.* Spørsmålet stilles ikke, fordi kriteriet sier «uoppfordret» (svaret 13.12 kl. 14:30). Tiden tas fra innledningen til forklaringen. Personen kan spørre om hva de skal gjøre, men får bare det faste svaret over.
- *Kriteriene og oppgaven var laget med KI.* Forslag: gruppen leser innledningen, feltene og hva som teller som et riktig svar, og godkjenner dem med egne ord før testen. Godkjenningen føres i dagsfila med klokkeslett. Et riktig svar er at personen sier at aksjen skiller seg ut fordi flere av de tre sjekkene (trend, bevegelse og interesse) slo ut samme vei, med egne ord. Gruppen avgjør det etter testen, ut fra det personen sa ordrett.

### Før testen (brukertest 3)

| Felt | Notat |
|---|---|
| Dato | 13.12.2026 |
| Muntlig ja til observasjon og anonyme notater, klokkeslett | ikke notert |
| 8.44 er flettet (commit på main), og demoen er startet fra main etter flettingen | ikke notert. 8.44 er ikke flettet på main per 14.12, så testen ble ikke tatt etter 8.44 |
| Nettleseren har ingen lagrede data for appen (ja eller nei, og hvordan: nytt privat vindu eller tømt for 127.0.0.1:8000) | ikke notert |
| Gruppen har godkjent innledningen, feltene og hva som teller som riktig svar (klokkeslett i dagsfila) | ikke notert |
| Demoen åpnet på oversikten, med «Vis KI-tekst» som demoen starter med | Demoen; resten ikke notert |

### Oppgave A (brukertest 3)

| Felt | Notat |
|---|---|
| Klokkeslett da innledningen var sagt | ikke notert |
| Ble personen bedt om å finne en aksje eller forklare noe (skal være nei) | ikke notert |
| Fikk personen annet enn innledningen og det faste svaret (skal være nei; står det ja, hva ble sagt, ordrett) | ikke notert |
| Aksjen personen valgte | ikke notert |
| Forklaringen av hvorfor aksjen skiller seg ut, ordrett | ikke notert |
| Tiden fra innledningen til forklaringen | Under 5 minutter; nøyaktig tid ikke notert |
| Under 5 minutter (ja eller nei) | Ja, «men det holdt så vidt» |
| Hadde personen ikke forklart noe etter 10 minutter, så oppgaven ble avsluttet (ja eller nei) | Nei |
| Spilte personen av omvisningen, og når | Fulgte omvisningen første gang, og kom ikke gjennom hele; når er ikke notert |
| Steder der personen stoppet opp, rullet tilbake på siden eller mistet raden de så på, med klokkeslett | I steg 2, 6 og 11 sto det «trykk på …», og personen trykket og havnet utenfor omvisningen; klokkeslett ikke notert |
| Spørsmål personen stilte | ikke notert |
| Det personen sa ellers, ordrett | ikke notert ordrett. Med gruppens ord: personen forsto poenget, og foreslo en kortere versjon med valg om å avslutte eller fortsette |
| Funn, med forslag til UX-loggen | Omvisningen i to deler, uten «trykk på» som fører ut (8.48) |

Resultatet føres etterpå her, i §7 i PRD-en (SM-1, med en datert linje i `prd-endringslogg.md`) og i vurderingsmatrisen, med det tallet testen gir, også om det er over 5 minutter.

### Resultatet 13.12 (brukertest 3)

*Lagt til 2026-12-14 (gruppens svar 13.12 kl. 23:18–23:47, instruksjonen kl. 23:47 i `docs/ai-prompts/2026-12-13.md`):* gruppen tok testen 13.12 («testen er ferdig» kl. 22:03 i samme fil). Funnet, med gruppens ord: testpersonen klarte oppgaven på under 5 minutter, «men det holdt så vidt», kom ikke gjennom omvisningen, men forsto poenget, og foreslo en kortere versjon med valg om å avslutte eller fortsette. I steg 2, 6 og 11 sto det «trykk på …», og testpersonen trykket og havnet utenfor omvisningen.

Stegnumrene er gruppens. Rettingen er story 8.48, omvisningen i to deler (`_bmad-output/implementation-artifacts/spec-8-48-omvisningen-i-to-deler.md`). Feltene i arket over er ikke fylt ut her, fordi bare funnet over er gitt.

*Rettet 2026-12-14 (gruppens svar kl. 13:05, rådet anbefalte det):* feltene i arket over er nå fylt ut fra gruppens notater 13.12 (instruksjonen kl. 23:47 i `docs/ai-prompts/2026-12-13.md`) og svaret 14.12 kl. 13:05. Det som ikke ble notert, står som «ikke notert». Svaret kl. 23:10 som svaret kl. 13:05 viser til, står ikke i dagsfila for 13.12, så ingenting er hentet derfra.

Rettet i 8.48 (#221).

SM-1 i §7 i PRD-en er nådd 13.12, med forbeholdet «så vidt»: én person utenfor gruppen, under 5 minutter, uten hjelp, i demoen. Den nøyaktige tiden er ikke notert. Statusen står også i `prd-endringslogg.md` og i vurderingsmatrisen.

## Brukertesten av installasjonen 13.12

*Rettet 2026-12-14 (gruppens svar kl. 00:12, rådet anbefalte det, instruksjonen i `docs/ai-prompts/2026-12-14.md`):* 8.47 bygges likevel. Beskjedene kl. 22:38 og 22:45 om å droppe den er trukket tilbake. Funnene under rettes hvis gruppen godtar prøven mandag 14.12 før kl. 18 ([spesifikasjonen](../_bmad-output/implementation-artifacts/spec-8-47-installasjonen-uten-hjelp.md), med sjekklista for prøven). Ellers står de som «funnet, ikke rettet», og installasjonen leveres som i dag.

*Lagt til 2026-12-13 (gruppens svar kl. 22:38, instruksjonen i `docs/ai-prompts/2026-12-13.md`):* gruppen prøvde installasjonen 13.12. Funnene er funnet, ikke rettet før innleveringen. Installasjonen og adressen leveres som i dag. Story 8.47, som skulle rette dem, bygges ikke.

*Rettet 2026-12-14:* 8.47 ble bygget likevel (gruppens svar 14.12 kl. 00:12), og flettes bare hvis gruppens test på en ny Windows-bruker før kl. 18 består.

**Funnene, med gruppens ord:**

- J og Enter var uklart.
- 30 sekunder var for kort.
- For mange valg og spørsmål («man stopper opp»).
- Gemma åpnet seg i et eget vindu.
- Det var ikke forståelig å trykke på http://127.0.0.1:5000/.

*Lagt til 2026-12-14 (gruppens svar kl. 01:44, rådet anbefalte det, instruksjonen i `docs/ai-prompts/2026-12-14.md`):* funnet fra gruppens prøve, med gruppens ord: det var vanskelig å forstå at nøkkelen skulle limes inn i vinduet, og at man høyreklikker for å lime inn; når nettsiden åpnet seg, kom ingen mer forklaring. Story 8.47 retter det med en boks med tre steg i vinduet før nettleseren åpner EODHD, hvis den flettes.

Adressen står slik gruppen skrev den. Startskriptet åpner appen på `127.0.0.1:8000` (`start/start.ps1`), så hvilken adresse testen viste, er ikke slått opp.

**Mulig videre arbeid** (gruppens forslag):

- Ett trykk uten valg.
- Fremdrift i stedet for fast tid.
- Gemma og Ollama i bakgrunnen.
- Snarvei på skrivebordet.
- Nettsiden åpnes av seg selv, med «Trykk her for å åpne OSE Signal».
- Et navn i adressen.

## README-prøvene

*Lagt til 2026-12-14 (gruppens svar kl. 00:30):* README-prøvene samlet på ett sted. Lenken fra «Status» i README-en går hit.

### 07.12

Resultatet står i [`kvalitetssikring.md` §9, «Prøven 07.12»](kvalitetssikring.md#prøven-0712-dobbeltklikket-på-en-ny-windows-bruker), og gjentas ikke her. Kort fortalt:

- Prøven ble tatt på en ny lokal Windows-bruker på Windows 11 Home.
- Demoen var oppe på under 5 minutter. Vinduet spurte om uv, og svaret var j. Snarveien ble laget, og det trengtes ingen innlogging.
- Den ekte versjonen virket med en egen konto hos EODHD.
- Funnene:
  - Nøkkelen var vanskelig å kopiere og lime inn.
  - «Hent Gemma» feilet første gang og virket andre gang.
  - KI-delen lenket til installasjonen selv når Gemma var klar.
- Forbeholdet står: prøven ble tatt på samme PC, med en ny bruker.

### 13.12

- **Funn 1:** nye brukere av den ekte versjonen fikk ingen aksjer å følge, fordi børslista bare lå hos oss.
- **Funn 2:** søket, og at aksjer appen alt følger, ikke sto i lista uten forklaring.

Begge rettes i story 8.46, som flettes mandag 14.12.

Funnene fra installasjonen samme dag står under [«Brukertesten av installasjonen 13.12»](#brukertesten-av-installasjonen-1312). Det var for mange valg og spørsmål, J og Enter var uklart, 30 sekunder var for kort, Ollama eller Gemma åpnet et eget vindu, og 127.0.0.1 var ikke forståelig. De rettes i story 8.47 hvis den flettes, og står ellers som «funnet, ikke rettet».

#### README-prøven 13.12, funnene og story 8.46

*Lagt til 2026-12-13 (gruppens svar kl. 21:32, rådet anbefalte det, instruksjonen i `docs/ai-prompts/2026-12-13.md`):* en person utenfor gruppen installerte den ekte versjonen fra README-en på egen maskin, med egen gratis nøkkel hos EODHD, og prøvde også demoen. Prøven var ikke en del av brukertest 3, og ingen tid ble tatt. Ingenting som kan kjenne personen igjen, er ført, og heller ingen kurser eller volumer (regel 16).

**Funn 1, den ekte versjonen.** «Følg en aksje» viste ingen aksjer, og de ferdige listene i steg 3 («Velg aksjene dine» i «Din egen liste: kom i gang») var tomme. Årsaken ble bekreftet ved lesing samme kveld, uten kode og uten kall: lista over aksjene på Oslo Børs (tabellen `boersliste`) fylles bare av `fetch_prices.py --les-boerslista`, fra en fil som ikke er i repoet (regel 10), og verken startfilene eller kveldshentingen kaller den.

**Funn 2, søket på «Følg en aksje».** I demoen skrev personen «b» og fikk Vikvåg Forbruk først, fordi søket treffer inne i navnet.

**Det som gjøres: story 8.46.** Hentingen henter lista over Oslo Børs med 1 kall når den mangler i basen, bare med kall som er igjen av dagens og aldri fra bonuskvoten, og lagrer svaret i `data/`. Til da står «Lista over aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting og bruker 1 kall.» på «Følg en aksje» og i steg 3. Søket viser aksjene der tickeren eller navnet begynner med det som er skrevet, først, og «Følg en aksje» sier «Aksjer appen alt følger, står ikke i lista.» Begge tekstene er godkjent ordrett. Spesifikasjonen er [spec-8-46-boerslista-og-soeket.md](../_bmad-output/implementation-artifacts/spec-8-46-boerslista-og-soeket.md). Storyen flettes ikke før mandag 14.12, og 8.44 går foran.

### 14.12

Prøven mandag 14.12 føres her etterpå.

*Lagt til 2026-12-14 kl. 18:53 (gruppens svar kl. 18:35, rådet anbefalte det):* README-prøven 14.12 var installasjonstesten av 8.47, og den føres som tatt, med forbeholdet om kursene. Kursene ble ikke hentet, fordi testkontoen hos EODHD hadde brukt kallene sine i testen av main samme ettermiddag. Resultatet står under [«Installasjonstesten av 8.47 14.12»](#installasjonstesten-av-847-1412).

#### Testen av main 14.12

*Lagt til 2026-12-14 (gruppens notater kl. 18:02–18:04, instruksjonen i `docs/ai-prompts/2026-12-14.md`):* testen ble tatt på en ny Windows-bruker med ZIP-fila fra **main**, ikke fra grenen for 8.47, fordi lenken ikke kunne limes inn hos den nye brukeren. Gruppen tar testen av 8.47 på nytt (svaret kl. 18:05). Funnene med gruppens ord:

- «måtte si J til uv»
- «Gemma ble ikke installert automatisk når man startet appen»
- «EODHD-vinduet åpnet først, så forstod ikke hva man måtte gjøre … vi skulle jo ha en hjelpetekst her før vinduet kom opp»
- «børsen for alle aksjene ble hentet»: lista over Oslo Børs fra 8.46 virket.
- Ved ny start kom spørsmålet om språkmodellen. Valg 1 ble tatt, og Gemma ble installert.
- I «Følg en aksje» ga søket ingen treff når noen bokstaver var skrevet, men med «Vis alle» kom aksjen fram (8.46). Årsaken er lagt fram for gruppen, og ingenting er rettet før gruppen har svart.

Testen var av main, ikke av 8.47. De tre første funnene er det 8.47 retter.

*Lagt til 2026-12-14 (gruppens notater kl. 18:05):* to funn til fra samme test.

- **Omvisningen:** i to steg står boksen høyere opp enn i de andre, så knappene flytter seg og musa må flyttes. Akseptkriteriet fra 12.12 er at knappene står på samme sted i alle steg. Det rettes etter testen, før 8.49 flettes.
- **«Børsdagen kort fortalt» var tom.** Det var ventet, fordi Gemma ikke ble installert der. Funnet er at siden uten modell ikke sier hvorfor teksten mangler. Det er det 8.49 retter, og testene for 8.49 har det med.

#### Installasjonstesten av 8.47 14.12

*Lagt til 2026-12-14 (gruppens svar kl. 18:35, rådet anbefalte det):* testen ble tatt på en ny Windows-bruker, med mappa `…-story-8-47-installasjonen-uten-hjelp`, altså grenen for 8.47.

- Det kom ikke noe spørsmål om uv, ikke noe «1» for Gemma og ikke noe eget vindu for Gemma.
- Nøkkelen ble godtatt, snarveien ble laget, og appen åpnet seg av seg selv.
- Tiden: ca. 1 + 4 minutter for installasjonen og 2 minutter til appen åpnet seg, 7 minutter i alt.
- Kursene ble ikke hentet, fordi testkontoen hos EODHD hadde brukt sine 20 kall i testen av main samme ettermiddag. Gruppens konto var ikke brukt.
- Funn, med gruppens ord: «vinduet åpnet seg til eodhd, jeg gikk tilbake og der stod det hva jeg skulle gjøre, men kanskje 15 sek pause før vinduet åpner seg hadde vært lurt.» Det rettes i 8.47 før flettingen: forklaringen om nøkkelen står først, og nettleseren åpnes etter 15 sekunder.

## Funnene

Føres etter testen, med dato, og også i [UX-loggen](ux-logg.md). Et funn om at KI-teksten ikke hjelper, føres som funn og ikke som feil (story 10.4).

| Dato | Funn | Det som endres | Det som ikke endres |
|---|---|---|---|
| 10.11.2026 | Han forsto ikke alt og ville ha mer KI-hjelp. | Rikere KI-tekster | – |
| 10.11.2026 | Siden hoppet, og han gikk seg vill på noen sider. | Del A, og «Vis meg rundt» fra 8.9 | – |
| 10.11.2026 | Min liste fikk flest merknader. | Del A og B | – |
| 10.11.2026 | Han likte at kursgrafen kunne vise uker og måneder, og overblikket. | – | Ingen endring |
| 10.11.2026 | Hjelpen måtte lukkes med «Lukk». | Del A | – |
| 10.11.2026 | «Følg en aksje» kunne ikke brukes uten å kjenne navnene. | Del B | – |
| 10.11.2026 | Det hakket enkelte steder. | Ført som funn | – |
| 10.11.2026 | Feiltolkninger på grunn av feil i appen. | Del A | – |
| 10.11.2026 | Han ville notere. | Notatene og de tenkte kjøpene (8.21) | – |
| 10.11.2026 | Han ønsket anbefalinger og å kunne «spå» hva man bør følge med på, og forsto hvorfor appen ikke gjør det. | – | Endres ikke (NFR-06) |
| 05.12.2026 | Forklaringen kom etter 8 minutter, etter omvisningen og etter at KI-teksten var slått på (SM-1: nei). Han spurte hva meningen med appen er. | Velges av gruppen før 14.12 (U133 og U134) | – |
| 05.12.2026 | Han fant ikke «Spill av omvisningen» uten hjelp, lurte på hvorfor det er to knapper, og fikk ikke med seg alt med bare den første. | Velges av gruppen før 14.12 (U135 og U136) | – |
| 05.12.2026 | Omvisningen sier ikke først hva appen gjør. Han ville begynt med én aksje og de tre sjekkene, med eksempler, og så børsometeret. Den lengste omvisningen tar mer enn 5 minutter. | Velges av gruppen før 14.12 (U137 og U138) | – |
| 05.12.2026 | Han trykket ikke på spørsmålstegnene før han fikk beskjed, og ville hatt den gule ringen rundt alle de tre sjekkene i omvisningen. | Velges av gruppen før 14.12 (U139 og U140) | – |
| 05.12.2026 | «Utenfor målingen» ble lest som at aksjen ikke kan velges, og han måtte ha hjelp til å finne «Følg». | Velges av gruppen før 14.12 (U141 og U142) | – |
| 05.12.2026 | Han forsto ikke at 18 er taket da en aksje til ikke kunne følges. | «6 av 18» og lenken for en aksje som venter, er alt bestemt (U143) | – |
| 05.12.2026 | «De 15 mest omsatte» byttet hele lista, også egne aksjer med notat. | Velges av gruppen før 14.12 (U144) | – |
| 05.12.2026 | Tenkt kjøp og tenkt salg ble ikke forstått og ikke sett som nyttig, og det var ikke tydelig at notatet måtte lagres med «Lagre notat». | Notatene bygges om fra søndag 06.12 (U145 og U146) | – |
| 05.12.2026 | Teksten over «Signalet dag for dag» var forvirrende, med «6 mnd» og dato. «I ettertid» ble ikke lest som et råd. | Velges av gruppen før 14.12 (U147) | – |
| 05.12.2026 | Han fant notatene i Min liste uten hjelp, sa retningen på de tre aksjene, og skilte stjernen fra Følg etter å ha spurt. Grafikken er fin. | – | Ingen endring |
| 13.12.2026 | Testpersonen klarte oppgaven på under 5 minutter, «men det holdt så vidt», kom ikke gjennom omvisningen, men forsto poenget, og foreslo en kortere versjon med valg om å avslutte eller fortsette. I steg 2, 6 og 11 sto det «trykk på …», og testpersonen trykket og havnet utenfor omvisningen. | Omvisningen i to deler, uten veier ut (8.48) | – |

*Lagt til 2026-12-05 (gruppens notater fra brukertest 2):* radene datert 05.12.2026. Hvert funn står som eget punkt med forslag i [UX-loggen](ux-logg.md), «Funnene fra brukertest 2, 05.12». Ingenting er rettet ennå.

*Status 2026-12-14 (gruppens svar kl. 13:05), for funnene fra 05.12 med «Velges av gruppen før 14.12» og de andre fra U133 til U147, slått opp i [UX-loggen](ux-logg.md) og på main:* U133 rettet gjennom U134 og U137, og SM-1 er nådd 13.12 «så vidt»; U134 rettet i 8.38 (#208–#212); U135 rettet i 8.37c (#205 og #206), omvisningen starter av seg selv; U136 rettet i 8.37c (#205 og #206), én knapp, «Omvisning»; U137 og U138 løst i 8.48 (#221); U139 rettet i 8.37c (#205 og #206), steg 3 peker på spørsmålstegnene; U140 funnet, ikke rettet; U141 rettet i 8.38 (#208–#212) og videreført i 8.43 (#217); U142 rettet i 8.42 (#215); U143 rettet i 8.34 (#198), «appen følger N av 18»; U144 rettet i 8.42 (#215); U145 rettet i 8.37a (#202); U146 rettet i 8.37b (#203); U147 rettet i 8.38 (#208–#212), med datoen på egen linje, men UX-loggen har fortsatt overskriften over kursgrafen som «venter på gruppen» (spørsmål 27, AKF13). Raden for brukertest 3, 13.12, står alt i tabellen (ført av 8.48).

*Status 2026-12-14 (gruppens svar kl. 13:25 og valgene etter dem, rådet anbefalte det):* U147 er godkjent som den står og rettet i 8.38 og 8.39 (#208–#212 og #214): overskriften over kursgrafen er «Kursutvikling, ‹perioden› fram til ‹ukedag› ‹dato›», uten kodeendring. U140: steget «Hvorfor … fikk … av 3» på aksjesiden ringer alt inn alle tre kortene og summen (8.37c, #205 og #206); boksen flyttes så den ikke dekker Interesse-kortet, i en egen liten PR, og statusen føres når den er flettet.

*Status 2026-12-14 (U140, gruppens svar kl. 13:25):* U140 er rettet i #224 (`9a4b1e2b`). Steget «Hvorfor … fikk … av 3» på aksjesiden har en bredere og lavere boks, så alle tre prikkene, i Trend, Bevegelse og Interesse, får ringen også ved 1366 × 768. Ringen rundt kortene og summen var der fra 8.37c (#205 og #206).
