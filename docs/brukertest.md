---
title: "Brukertesten"
status: aktiv
created: 2026-10-23
updated: 2026-12-03T21:31
---

# Brukertesten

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

### Før testen (brukertest 2)

| Felt | Notat |
|---|---|
| Dato | |
| Muntlig ja til observasjon og anonyme notater, klokkeslett | |
| Kveldsjobben kvelden før testen endte med 0 eller 4 | |
| En ny kopi av databasen er tatt før den ekte versjonen startes på nytt | |
| Den ekte versjonen er startet på nytt etter 01.12, og øverst står ikke «Eksempeltall» | |
| Den ekte versjonen på http://127.0.0.1:8000, uten «Eksempeltall» øverst | |
| Siste henting, dato | |
| Én egen aksje uten notat er fjernet, og «Dine egne aksjer» har minst én ledig plass under taket på 18 | |
| Notatene gruppen skrev på tre aksjer 17.11 står i Min liste (oppgave G) | |
| KI-teksten for aksjen i oppgave B er lest: ingen tall som ikke står i tabellen, og ingen råd om å kjøpe eller selge. Ellers velges en annen aksje. | |
| KI av: bryteren «Vis KI-tekst» viser «Av» | |
| Bare oversikten åpen, øverst på siden | |
| Det som ble sagt, ordrett | |

*Lagt til 2026-11-24 (gruppens svar kl. 21:47, G1 og G2 i kodegjennomgangen av v1):* raden om KI-teksten for aksjen i oppgave B. Kontrollen av KI-teksten for én aksje slipper gjennom oppdiktede tall og råd uten ord fra listene (`_bmad-output/implementation-artifacts/kodegjennomgang-v1.md`), og det rettes i story 10.12 etter testen. Ingen kode er endret før testen, så gruppen leser teksten selv.

*Lagt til 2026-12-01 (gruppens svar kl. 17:39, rådet anbefalte det):* radene om kveldsjobben 01.12 og 02.12, om en ny kopi av databasen og om at den ekte versjonen er startet på nytt etter 01.12. Kode 0 betyr at alt er hentet, og kode 4 at det eneste som mangler, er aksjer som ble tatt inn etter kveldens henting ([hjelpen](hjelp.md)). Oppgaveplanlegging viser koden fra kveldens siste kjøring. Raden om KI-teksten for aksjen i oppgave B står som før.

*Rettet 2026-12-03 (gruppens svar kl. 20:50):* raden om kveldsjobben sa «Kveldsjobben 01.12 og 02.12 endte med 0 eller 4». Den gjelder nå kvelden før testen. Radene om en ny kopi av databasen og om at den ekte versjonen er startet på nytt etter 01.12, står som før.

### Oppgave A: KI av

| Felt | Notat |
|---|---|
| Klokkeslett da oversikten ble vist | |
| Forklaringen av hvorfor en aksje skiller seg ut, ordrett | |
| Tiden fra oversikten ble vist til forklaringen | |
| Under 5 minutter (ja eller nei) | |
| Stoppet etter 10 minutter uten forklaring (ja eller nei) | |
| Stoppet, rullet tilbake eller mistet raden, med tidspunkt | |
| Så hovedindeksen og søylene, med tidspunkt | |
| Sidene som ble åpnet, i rekkefølge | |
| Slo på KI-teksten selv med «Vis KI-tekst», med tidspunkt | |
| Forklaringen kom før KI-teksten ble slått på (ja eller nei) | |
| Spørsmål personen stilte, og svaret «Gjør det du ville gjort hvis du satt alene.» | |

### Oppgave B: samme aksje, først KI av og så på

Spørsmålet for SM-11 har sine egne felt under «Oppgave B, et ekstra spørsmål» lenger ned.

| Felt | Notat |
|---|---|
| Aksjen, og om den kom fra forklaringen eller var den første aksjesiden personen åpnet | |
| Klokkeslett da oppgave B startet | |
| «Hva sier siden om denne aksjen?», «Vis KI-tekst» viser «Av», svaret ordrett | |
| «Hva sier siden om denne aksjen?», «Vis KI-tekst» viser «På», svaret ordrett | |

### Oppgave C: omvisningen

| Felt | Notat |
|---|---|
| Klokkeslett da oppgave C startet | |
| Fant personen «Spill av omvisningen» under «Innstillinger» uten hjelp (ja eller nei) | |
| Gikk personen seg vill (ja eller nei), og hvor | |
| Spørsmål personen stilte | |

### Oppgave D: følg en aksje

| Felt | Notat |
|---|---|
| Aksjen, og at personen ikke kjente den fra før (ja eller nei) | |
| Tiden fra oppgaven ble gitt til aksjen ble fulgt | |
| Hjalp sorteringen (ja eller nei), og hvordan | |
| Hjalp bransjene (ja eller nei), og hvordan | |
| Fulgte personen aksjen uten hjelp (ja eller nei) | |

### Oppgave E: et notat og et tenkt kjøp

| Felt | Notat |
|---|---|
| Aksjen | |
| Skrev personen notatet uten hjelp (ja eller nei) | |
| Noterte personen et tenkt kjøp uten hjelp (ja eller nei) | |
| Der det stoppet opp, hvis noe | |

### Oppgave F: en dag «i ettertid» (story 2.17)

*Lagt til 2026-11-14 (story 2.17, tillegg 1, gruppens svar kl. 05:41–05:49):* en oppgave i brukertest 2, etter at 2.17 er flettet og den ekte versjonen har signalet regnet i ettertid. Oppgaven sier ikke hva merket betyr.

| Felt | Notat |
|---|---|
| Aksjen og dagen, en dag merket «i ettertid» i «Signalet dag for dag» | |
| «Hva betyr «i ettertid» her?», svaret ordrett | |
| Fant personen forskjellen fra en dag uten merket (ja eller nei) | |
| Så personen at dagen ikke har KI-tekst, og hvorfor (ja eller nei) | |
| Leste personen «i ettertid» som en annen styrke eller et råd (ja eller nei) | |

### Oppgave B (SM-11), oppgave G og spørsmålet om HE1

*Lagt til 2026-11-17 (story 9.16, gruppens svar kl. 12:32, rådet anbefalte det):* to oppgaver for suksessmålene SM-10 og SM-11 i §7 i PRD-en, som måler brukerreisene UJ-2 og UJ-3.

**Oppgave B, et ekstra spørsmål (SM-11, UJ-3).** Spørres når personen har slått på KI-teksten.

| Felt | Notat |
|---|---|
| «Er signalet og sjekkene de samme som før du slo på KI?», svaret ordrett | |
| Svarte personen ja (ja eller nei) | |

**Oppgave G (SM-10, UJ-2).** Gruppen skriver notater på tre aksjer i Min liste i den ekte versjonen 17.11, så det finnes dager etterpå når testen tas (gruppens svar kl. 12:39). Notatene fra testen sier at notatene ble skrevet av gruppen.

| Felt | Notat |
|---|---|
| «Finn et av notatene i Min liste, og si hva aksjen og hovedindeksen har gjort siden.», svaret ordrett | |
| Fant personen et av notatene uten hjelp (ja eller nei) | |
| Sa personen hva både aksjen og hovedindeksen har gjort siden (ja eller nei) | |
| Notatene ble skrevet av gruppen, dagen | |

**Et spørsmål etter oppgave G (HE1).** *Lagt til 2026-11-17 (story 9.18, gruppens svar kl. 13:03):* funnet HE1 i den heuristiske evalueringen tas som et spørsmål i testen før det rettes.

| Felt | Notat |
|---|---|
| «Hva er forskjellen på «Min liste» og «Dine egne aksjer»?», svaret ordrett | |
| Skilte personen stjernen (hva du ser) fra Følg (hva appen henter) (ja eller nei) | |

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
