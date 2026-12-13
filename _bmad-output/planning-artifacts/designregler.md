---
title: "Designregler"
status: aktiv
created: 2026-10-01
updated: 2026-12-14T00:16
---

# Designregler

*Rettet 2026-11-09 (gruppens svar 08.11 kl. 22:14):* der en avgjørelse i dette dokumentet står som én persons, som «Marians beslutning», «godkjent av Marian» eller «Marian bestemte», var den gruppens, og svaret ble gitt i økta for gruppen. Det en person gjorde selv, som å sende en e-post eller regne for hånd, står som før.

*Lagt til 2026-12-03 (story 9.30, gruppens ønske 03.12):* «rådet» er KI-assistenten i Claude-appen.

Regler for hvordan alle skjermbildene ser ut. Kravene står i `prd.md` og `epics.md`, og her står hvordan de vises. En regel endres bare her, med dato og grunn, og ingen linje fjernes uten «Her sto» eller «Rettet» (regel 13).

## 1. Skrift

*Avgjort 2026-10-01, Marians beslutning, etter tre forslag i designtavla (i Claude, ikke i repoet).*

- IBM Plex Sans til all tekst og alle tall. Tall settes med tabelltall (`font-variant-numeric: tabular-nums`), så sifrene står rett under hverandre i kolonnene.
- Newsreader bare til overskrifter og titler, også når det står et tall i dem, som «4 av 15 aksjer skilte seg ut».
- Skriftfilene ligger i appen sammen med lisensen (SIL Open Font License 1.1), og siden henter ingen skrift fra nettet. Appen kjører lokalt (`prd.md` §2).
- Hele skriftfiler, ikke IBMs oppdelte webfiler i mappa `split`. I IBM/plex issue 162 på GitHub mangler stilvariantene `ss01` og `ss02` i Latin1-delen av de oppdelte filene. Tabelltall er også en OpenType-funksjon (`tnum`), så en test sjekker at filene vi bruker, har den.

**Hvorfor:** Tallene er det appen viser mest, og de skal kunne sammenlignes rad for rad. Newsreader er laget for lesing på skjerm (Production Type på GitHub) og gir overskriftene et rolig avispreg, som passer en app som forklarer og ikke gir råd (NFR-06). De to andre forslagene var Source Serif 4 med Source Sans 3, som gjør samme jobb, og Schibsted Grotesk, der beskrivelsen på GitHub ikke sier noe om tabelltall.

**I dag:** malene bruker systemets skrift, og noen tallceller har allerede tabelltall. Regelen tas inn i story 8.2.

**Testene når den tas inn:** ingen mal viser til en skrift på nettet, tallcellene i tabellene har tabelltall, og skriftfilene har OpenType-funksjonen `tnum`.

*Lagt til 2026-10-14 (story 8.0d, PR 1):* IBM Plex Sans har ikke `tnum`, men sifrene er like brede som standard, så tallene står rett under hverandre uten den. Testen krever like brede sifre i hver fil, og `tnum` i Newsreader, som har den. Se målingen i §5.

## 2. Periodevalg

*Avgjort 2026-10-01, Marians beslutning, etter designtavla.*

- Der man velger periode, er valget likt: samme knapper, samme rekkefølge, samme navn og samme utseende. Rekkefølgen er siste børsdag, 1 uke, 1 mnd, 3 mnd, 6 mnd, I år, 1 år og «Velg dag».
  *Rettet 2026-11-07 (story 8.20a, spørsmål 5 i spesifikasjonen for 8.20, godtatt i svaret kl. 10:33):* det siste er datoen med «Vis dagen». Knappen heter alltid «Vis dagen», fordi datoen står i feltet, og den skjulte etiketten til feltet er «Dagen siden viser».
- Den første knappen heter «I går» når siste børsdag i dataene var i går, og «I dag» når den er fra i dag. Ellers står ukedagen, for eksempel «Fredag» på en mandag. Knappen er valgt når siden åpnes. Unntaket er kursgrafen, som åpner med 6 mnd (FR-201).
- «Velg dag» åpner en kalender, og dagen som er valgt, står på knappen. Signalet den dagen vises bare når vurderingen er lagret, ellers «– ikke lagret» (NFR-08).
  *Rettet 2026-11-07 (story 8.20a, gruppens svar 06.11 kl. 22:24, 23:23, 23:30, 23:34 og 23:42, og 07.11 kl. 10:33):* datoen står i feltet, ikke på knappen. Feltet viser siste børsdag ved den første knappen og dagen som er valgt, og er tomt i en periode. Datoen står etter periodeknappene på samme linje, og er linja for smal, står den med pilene og «Vis dagen» på egen linje til venstre. Pilene for forrige og neste børsdag står bare når feltet viser en dag, og er grå ved første og siste dag feltet godtar. På aksjesiden står datovelgeren bare ved grafen (spørsmål 6).
  *Endret 2026-12-10 (story 8.42, del 1 kl. 19:15 og gruppens svar 10.12 kl. 20:05, spørsmål 8):* en dag valgt i kalenderen i feltet vises med en gang, på alle fire sidene. Skrevet med tastaturet vises dagen ved Enter eller «Vis dagen», som står, og uten skript virker «Vis dagen» som før. Er dagen før første dag med signal, står linja om grensen bakover under periodevalget, og på aksjesiden i linja øverst (spørsmål 5).
  *Rettet 2026-10-03 (story 2.2b, Marians beslutning kl. 22:30):* en dag uten rad viser «– ikke vurdert», samme tekst som oversikten og aksjedetaljen. Har raden en grunn, står grunnen i stedet.
  *Presisert 2026-10-04 (gjennomgangen av 2.2b):* «ikke vurdert» gjelder en børsdag uten rad. En dag som ikke er børsdag, viser «– ikke børsdag», så de to tilstandene i FR-409 ikke slås sammen.
- Startdagen for periodene følger én skriftlig regel, lik for alle, som skrives og testes før et periodevalg bygges (NFR-08).
  *Lagt til 2026-10-18 (story 8.16, gruppens svar kl. 21:46, 21:49 og 21:50):* regelen for startdagen:
  - 1 uke, 1 mnd, 3 mnd, 6 mnd og 1 år regnes bakover fra siste dag i grafen etter kalenderen: 7 dager, eller samme dato 1, 3, 6 eller 12 måneder før. En dato måneden ikke har, blir månedens siste dag, så 31.03 minus 1 mnd er 28.02.
  - Startdagen er første børsdag på eller etter den datoen.
  - I år starter på årets første børsdag.
  - Siste børsdag og «Velg dag» viser 6 mnd fram til dagen, med samme regel, og dagen er merket.
  - Ligger datoen i et år børskalenderen ikke dekker (`boersdag.DEKKEDE_AAR`), er startdagen første hverdag på eller etter den, og I år starter på første hverdag etter 1. januar. Grafen starter uansett på første dag kursserien har fra startdagen, og serien har bare børsdager.
    *Lagt til 2026-11-07 (story 2.16, flettet i `a1c67c1a`):* `DEKKEDE_AAR` er borte, og `boersdag.dekker` er sann fra `FOERSTE_AAR = 2026`, uten øvre grense. Regelen over gjelder nå bare en dato før 2026.
  - Har serien ikke dager tilbake til startdagen, viser grafen det serien har, og sier det.
  - Én funksjon gir startdagen for hver periode: `startdag` i `src/perioder.py`.

**Hvorfor:** Samme knapp betyr det samme overalt, så brukeren lærer valget én gang. Den første knappen sier hvilken dag tallene gjelder, med ord brukeren kjenner.

**I dag:** appen har ikke noe periodevalg. Kursgrafen har faste seks måneder (FR-201), og flere perioder står under «Hvis vi rekker».

*Rettet 2026-10-18 (story 8.16, gjennomgangen VG3):* kursgrafen har periodevalget, med regelen for startdagen over. Oversikten og Min liste får det i 8.17.

## 3. Gult betyr 3 av 3

*Avgjort 2026-10-01, Marians beslutning.*

- Ved en aksje betyr gult at den fikk 3 av 3 på siste børsdag: gul ring rundt pillen «3 av 3» i tabellen, gul ramme med hvit kant og merket «3 av 3» i børsometeret, og gult bransjesymbol over søylen under hovedindeksen (FR-105).
- Gult står også når siden viser en periode eller en annen dag, så aksjen er lett å kjenne igjen. 2 av 3 merkes uten gult, og bare for siste børsdag.

**Hvorfor:** 3 av 3 er det sterkeste signalet, og samme farge overalt gjør det lett å finne.

**I dag:** appen bruker ikke gult. Rader som skiller seg ut, har lys grå bakgrunn og merket «skiller seg ut» (index.html).

*Lagt til 2026-10-13 (story 8.0c, PR #35):* oversikten har gul ring rundt «3 av 3» i fargen `#a67c00`, for kontrast på minst 3:1 mot hvitt. 2 av 3 merkes med fet skrift og en strek til venstre i tekstfargen, uten gult.

*Lagt til 2026-10-13:* linja «I dag» over gjelder før 8.0c. Den lyse grå bakgrunnen er byttet ut med fet skrift og strek, og merket «skiller seg ut» står fortsatt (index.html).

*Lagt til 2026-10-05:* tabelldelen av regelen, gul ring rundt «3 av 3» og 2 av 3 merket uten gult, tas inn i story 8.0c.

*Lagt til 2026-10-13 (story 8.0e, svar 8 kl. 21:27):* pillen «3 av 3» i oversikten har svart fyll og hvit tekst inne i den gule ringen, som i designforslaget, med kontrast på minst 4,5:1. 2 av 3 merkes som før, med fet skrift og strek, uten fyll og uten gult.

*Lagt til 2026-10-14 (gruppen 14.10 kl. 17:17 og skissen gruppen valgte like etter, instruksjonen kl. 17:31):* fargene er som i originalen, med oransje som grunnfarge. 3 av 3 har strek på 4 px til venstre i raden og ring rundt pillen i sterk oransje `#F2B53A`. 2 av 3 har strek på 4 px i lys oransje `#F8DE9C`, og fet «2 av 3» som før. 1 av 3 og 0 av 3 har ingen strek og ingen farge. **Hvorfor:** gruppen vil ha utseendet fra originalen. Teksten sier alltid det samme (FR-103), og pillen har svart fyll siden 8.0e, så ringen og strekene trenger ikke 3:1 mot hvitt.

*Lagt til 2026-10-17 (story 2.9b, spesifikasjonen `spec-2-9b-soeylene-under-hovedindeksen.md`):* bransjesymbolet over søylen under hovedindeksen er gult ved 3 av 3 i `#a67c00`, ikke i sterk oransje `#F2B53A`. Symbolet står på det hvite kortet, der `#F2B53A` har 1,83:1 og `#a67c00` 3,82:1, og grafikk som bærer mening skal ha minst 3:1 (WCAG 1.4.11). «3 av 3» står også i teksten for skjermleser.

*Lagt til 2026-11-13 (tillegg 2 til story 8.29, gruppens ønske kl. 20:35, rådet anbefalte det):* styrken for én dag i notatene og i «Signalet dag for dag» på aksjesiden vises som i tabellen på oversikten, også en tidligere dag: 3 av 3 i pillen med oransje ring, 2 av 3 i den hvite pillen og 1 og 0 av 3 som tekst uten pille, som skissen 06.11. Linja over om 2 av 3 bare for siste børsdag gjelder fortsatt summen under sjekkene og kortet «Signalstyrke».

*Lagt til 2026-11-14 (story 2.17, gruppens svar kl. 05:41–05:49):* en dag med signalet regnet i ettertid har merket «i ettertid», en tekst med stiplet kant i `--dempet-2` (`#70757D`, 4,14:1 mot Bakgrunn og 4,64:1 mot hvitt), overalt der en tidligere dag vises med signal. Teksten bærer merket, ikke bare kanten. I «Signalet dag for dag» har dagen også stiplet kant, i børsometeret ruta, og i kursgrafen har prikken hvit midte og stiplet kant i fargen for retningen. Merket endrer ikke gult: 3 av 3 har ringen som før. Med høy kontrast får kanten `CanvasText`.

*Lagt til 2026-11-22 (gruppens svar kl. 18:23, D4 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Gult i `--gul-symbol` `#a67c00` står også utenfor 3 av 3: i fyllet i den merkede stjernen og i grensestreken for interesse i kursgrafen på aksjesiden.

*Lagt til 2026-12-04 (story 8.32, gruppens svar 03.12 kl. 22:40, rådet anbefalte det):* halvfet skrift og strek forklares, og de to tabellene merker likt. Kortet «Slik leser du tabellen» på oversikten har linja «Halvfet og strek»: aksjen skilte seg ut, med 2 eller 3 av 3, og raden står slik også når tabellen er sortert. Tallene i linja følger terskelen og antallet sjekker i koden, og symbolet er en liten rad med strek og halvfet skrift. Tabellen i børsometeret merker radene som tabellen på oversikten: siste børsdag, også i en periode, halvfet skrift og lys oransje strek ved 2 av 3, og halvfet skrift og sterk oransje strek ved 3 av 3. En annen dag gjelder regelen oversikten har for en annen dag: strek ved 3 av 3 siste børsdag, uten halvfet skrift, og 2 av 3 merkes ikke. Radene i tabellen i børsometeret er like høye som før, ikke 66 px. «Rammen» i «Slik leser du børsometeret» sier at tabellen under viser de samme aksjene med halvfet skrift og strek. Rutene, rammene og ringene i børsometeret er som før.

*Lagt til 2026-12-04 (story 8.32, gjennomgangen og gruppens svar 04.12 kl. 18:26, rådet anbefalte det):* linja over endrer tabellen i børsometeret fra story 8.20b, som hadde «streken i --oransje ved 3 av 3 siste børsdag» og ingen halvfet rad. En annen dag sier «Rammen» i stedet: «Tabellen under har strek ved aksjene med gul ramme, uten halvfet skrift.» Et kjent unntak står: en aksje uten kurs siste børsdag. Oversikten bygger raden av aksjens nyeste kursdag, så raden kan ha halvfet skrift og strek der, mens børsometeret viser «Ingen kurs» og raden i tabellen ikke er merket. `tests/test_halvfet_og_strek_8_32.py` låser unntaket.

*Lagt til 2026-12-09 (story 8.38, spørsmål 1, gruppens svar kl. 20:50, rådet anbefalte det):* «?» er unntaket fra «Gult betyr 3 av 3». Spørsmålstegnene har gull ring i `--gul-symbol`, lys gul fyll (`--hjelp-bakgrunn`) og tegnet i `--blekk` på lys bakgrunn, og fyll i `--blekk` med ring og tegn i `--oransje` på mørk bakgrunn. Raden «Gul strek» i «Slik leser du signalet» heter det den viser (AK1), og brukeren leser «gul strek» overalt; tokenet heter som før.

*Lagt til 2026-12-10 (story 8.38, AK1 og AK26, AKF7 i gjennomgangen):* linjene 04.12 over siterer tekster som er endret. Linja i kortet heter nå «Gul strek»: «Aksjen skilte seg ut, med [2 av 3] eller [3 av 3].», med styrkene som merker. «Rammen» i «Slik leser du børsometeret» sier «Tabellen under viser de samme aksjene med gul strek.», og en annen dag «Tabellen under har gul strek ved aksjene med gul ramme.» Regelen for radene er den samme.

*Lagt til 2026-12-10 (story 8.38, AK4, spørsmål 14, AKF7 i gjennomgangen):* overskriftene i Børsometer, «Mål mot børsen» og «Slik leser du børsometeret», har samme stil som «Slik leser du signalet» på oversikten: IBM Plex Sans, 12,5 px, halvfet, store bokstaver og `--dempet`.

*Rettet 2026-12-13 (story 8.44, AK12–AK14, gjennomgangen 13.12, BL7):* regelen fra VG1 i 8.6 er erstattet: rammen, ringen og streken følger dagen siden viser. Med «Vis dagen» har ruta i børsometeret gul ramme ved 3 av 3 den dagen og mørk ramme ved 2 av 3 den dagen, og tabellen under har halvfet skrift og strek etter terskelen for dagen (AK12). Raden på oversikten har pille, halvfet skrift og gul strek etter styrken den dagen, som på siste børsdag (AK13), og det gule bransjesymbolet over søylene følger dagen (svaret 11.12 kl. 18:40 på spørsmål 11). Uten valgt dag og med en periode er det som før (AK14). Linjene over om at gult står for siste børsdag også en annen dag, og at 2 av 3 bare merkes for siste børsdag, gjelder ikke lenger. Rammen, ringen og streken i AK12–AK14 gjelder ikke dagraden i «Sammenlign med» i Min liste, der bare endringen har farge (AK15; lagt til etter gjennomgangen 14.12, AKF11).

## 4. Ordliste – samme ord på alle sidene (01.10)

*Lagt til 2026-12-10 (story 8.42, gruppens svar 10.12 kl. 20:05, spørsmål 1):* ordlista som gjelder nå, står i [`docs/ordlista.md`](../../docs/ordlista.md), med ordet, hva det betyr, merket og ordene som ikke brukes. Lista under står som historikk fra 01.10, og der de to spriker, gjelder `docs/ordlista.md`. `tests/test_ordlista_8_42.py` leser «Ikke bruk» derfra.

*Ført 2026-10-13 ordrett fra designtavla i Claude, versjon 1791623938-3408, med «-» for «•». Ordlista er ikke kontrollert mot koden og PRD-en etter 02.10. Det gjør den samlede endringen (samlelista punkt 8 og 10) før noe herfra brukes i appen.*

*Lagt til 2026-10-13:* kontrollert i endringsforslaget 13.10, punkt 4.3, og rettet under punktene. Punkt 21 venter til etter prøven i kveld (svar 6 og N1).

- Signalstyrke 0–3: hvor mange av de 3 sjekkene som slo ut.
- Sjekkene: trend (T), bevegelse (B) og interesse (I). Hver gir +1, 0 eller -1, skrevet «T +1» overalt, som kolonnen «Ga» i appen.
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* sjekkene skrives «T +1» i oversikten. På aksjesiden står navnet på sjekken og ordet, som i 8.0c (svar 8).
  *Rettet 2026-10-15 (gruppens svar kl. 12:15, svar 28 i 8.0d):* symbolet ved Signalstyrke i kortet «Slik leser du tabellen» er en grønn «+1» over en rød «-1», uten bokstav. Se tillegget 15.10 nederst i §5.
- Retning: Positiv, Negativ, Blandet eller Ingen, med pil (FR-103). Pilene brukes ikke til noe annet.
  *Lagt til 2026-12-08 (story 8.41, gruppens svar kl. 17:44, rådet anbefalte det):* tilbakelenken øverst på aksjesiden har nå en vinkel, «‹», foran navnet på siden man kom fra, som forrige børsdag i periodevalget og forrige måned i «Signalet dag for dag». Det endrer avgjørelsen 13.10 om tekst uten pil (story 8.0d). Lenkene tilbake på «Følg en aksje» har samme vinkel, og vinkelen er skjult for skjermleseren. Pilene med skaft er fortsatt bare for retning.
  *Lagt til 2026-11-22 (gruppens svar kl. 18:23, D13 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Stilarket setter også «▾» og «▴» etter knappene som åpner tabellen på oversikten og «Mer om grafen» på aksjesiden, og demolinja har «↗» etter lenken til den ekte versjonen.
- Skilte seg ut: signalstyrke 2 eller mer. Signalstyrken skrives «3 av 3», og 3 av 3 er fylt med gul ring.
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* 3 av 3 merkes med gul ring rundt, som i §3.
  *Lagt til 2026-10-14 (gruppen 14.10 kl. 17:17 og skissen gruppen valgte like etter, instruksjonen kl. 17:31):* ringen og streken ved 3 av 3 er sterk oransje `#F2B53A`, og streken ved 2 av 3 lys oransje `#F8DE9C` (§3).
- Tall med sifre, også små: «3 av 3 sjekker», ikke «alle tre».
  *Lagt til 2026-12-09 (story 8.38, spørsmål 3, gruppens svar kl. 20:50, rådet anbefalte det):* «alle tre slo ut» er lov bare i raden rett etter merket «3 av 3» i hjelpen for Signalstyrke og i omvisningen, der tallet står med sifre i merket. Ellers gjelder regelen. Et resultat i hjelpen står som merket fra tabellen (T -1, B +1, I 0, 3 av 3, ↓ Negativ), med bindestrek som minus.
- Endring: fra forrige børsdag, utbyttejustert, med fortegn. Kolonnehodet sier «i går», som den første knappen i periodevalget.
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* endringen gjelder siste børsdag. Kolonnehodet følger den første knappen i periodevalget, som heter «I går», «I dag» eller ukedagen (§2).
- Retning forklares med tall: «1 sjekk ga +1, 2 ga -1», ikke «peker hver sin vei». På aksjesiden står sjekkene med navn: «Trend ga +1. Bevegelse og interesse ga -1.»
- Beløp skrives i NOK, ikke «kroner» eller «kr» (Marian 01.10). Øverst på hver side, i den svarte stripa, står når dataene ble oppdatert og når neste oppdatering tidligst kan komme, med klokke.
- Egen aksje: blått merke «Egen» og blå strek. Den står i tabellen sammen med de andre og sorteres likt. Under tabellen står bare valget: hentet eller venter, og Fjern. Stjerne betyr Min liste. Gul ring, gul ramme og gult symbol betyr 3 av 3 i går, også når en periode er valgt. I børsometeret har ruta gul ramme med hvit kant og merket «3 av 3».
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* egne aksjer står i en egen del, «Dine egne aksjer» (svar 11). Gul ring, gul ramme og gult symbol betyr 3 av 3 på siste børsdag (§3).
  *Lagt til 2026-11-22 (gruppens svar kl. 18:23, D1 og D2 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Merket «Egen» har tekst og kant i `--egen` `#1D4ED8`, og en egen aksje har ingen blå strek.
- Utenfor målingen: en egen aksje som omsettes for under 32 MNOK om dagen. Grensene i signalet er målt på aksjer som omsettes for over 32 MNOK, og så mye handel gjør dem lette å kjøpe og selge (begrunnelser.md §2). Teksten sier ikke «de 15» (Marian 02.10 kl. 21.56). Ikke «krav» og ikke «omsatt for lite». Grått merke, fordi gult betyr 3 av 3.
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* «en egen aksje» blir «en aksje», fordi hele lista kan byttes (08.10). Resten står.
  *Lagt til 2026-12-12 (story 8.43, gruppens svar 11.12 kl. 12:15, rådet anbefalte det):* filteret på «Følg en aksje» deler aksjene under 32 MNOK i to nivåer, «10–32 MNOK» og «Under 10 MNOK». Nivåene er bare visning og sier bare hvor mye aksjen omsettes, ikke hvor sikkert signalet er. Merket står som før på alle under 32 MNOK, med setningen fra svaret 10.12 kl. 15:36.
- Børsen, bransjen eller selskapet: hvor dagens bevegelse ser ut til å komme fra, ikke hvorfor. Børsen er hovedindeksen, og tallet står med «for hovedindeksen». Regnes alltid av lista som er aktiv, også egne aksjer som er hentet. Svarene er «Børsen», «Bransjen», «Selskapet», «Selskapet eller bransjen» og «Liten bevegelse».
- Bransjer: 13, hver med navn og symbol (tavla «Bransjer»). De 11 hos Euronext (ICB), med sjømat og shipping for seg, som Euronexts indekser OBSFX og OBSHX. Nye: Forbruk, Teknologi, Helse, Eiendom og Kraft.
- Sortering: vinkler i den svarte kolonneraden. Pilene er bare for retning.
- Stiplet linje betyr bare hovedindeksen. 50-dagers snittet og grensen for interesse er heltrukne, og kursen er tykkere enn snittet.
- Datoer: 22.09, uten punktum til slutt, og med år bare når året er et annet: 29.09.2025.
- Knapper i en dialog: hovedvalget til høyre, det andre valget eller Avbryt til venstre for det. Samme handling har samme ord overalt, for eksempel «Følg aksjen».
- Merker ved et navn («Egen», «Utenfor målingen») har samme størrelse.
- Uten farger: retning, endring og sjekkene står alltid også som tekst, fortegn eller pil, og linjer og søyler kan leses av plassen over eller under null-linja.
- Periodevalg, likt overalt: «I går», 1 uke, 1 mnd, 3 mnd, 6 mnd, I år, 1 år og «Velg dag». Var siste børsdag ikke i går, står ukedagen, for eksempel «Fredag» på en mandag. Grafen åpner med 6 mnd (FR-201).
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* den første knappen heter «I går», «I dag» eller ukedagen, som i §2.
  *Rettet 2026-11-07 (story 8.20a):* det siste er datoen med «Vis dagen», som i §2.
- Sammenligning: hver rad får en linje til for dagen du sammenligner med: sluttkursen, endringen siden da, og T, B og I den dagen, med T rett under T. Retningen står bare for i går. Kolonnehodet sier «i går», og datoen står i gult under.
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* retningen står bare for siste børsdag. Kolonnehodet følger den første knappen i periodevalget (§2), og datoen står under, uten gult (§3).
- U ved kursen: aksjen har betalt utbytte i perioden. Endringen er justert for utbytte, sluttkursen er ikke det, så de to stemmer ikke helt med hverandre (FR-101, FR-407).
  *Rettet 2026-12-10 (story 8.39, spørsmål 1 og 16, gruppens svar 10.12 kl. 20:00):* merket heter «justeringsdag» og er en kort strek nederst i kursgrafen, uten U, fordi appen ser at kursen ble regnet om, ikke hvorfor (FR-407). U for utbytte venter på data fra kilden.
  *Rettet 2026-12-11 (gjennomgangen av 8.39, AKF7):* merket heter «justeringsdag»: ordet under endringen i oversikten og Min liste, og en kort strek nederst i kursgrafen, uten U (FR-407). Linja over beskrev bare grafen.
- Ikke vurdert: en dag uten lagret vurdering. Signalet regnes aldri ut på nytt av kursene i ettertid (designregler §2, story 2.7).
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* «Ikke vurdert: en børsdag uten lagret vurdering. Har raden en grunn, står grunnen, og en dag som ikke er børsdag, står som «ikke børsdag» (§2, FR-409). Signalet regnes aldri ut på nytt i ettertid (FR-101, story 2.7).»
- KI-tekst: tekst fra språkmodellen, alltid merket «Laget av KI». Modellnavnet står i en liten linje under teksten (FR-602).
  *Lagt til 2026-11-07 (story 8.20a, spørsmål 11 og 16 i spesifikasjonen for 8.20, og svaret kl. 12:32, 4):* på aksjesiden står «Laget av KI» over teksten og «Modell:» med navnet i en liten linje under. Navnet på hver sjekk står med fet skrift første gang det står i teksten.
- Hjelp: faste tekster vi har skrevet og sjekket.
- Gul strek: det viktigste på siden. I KI-teksten har tall som er sjekket mot grunnlaget, prikket strek og farge etter retning.
  *Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* det viktigste på siden merkes med fet skrift. I KI-teksten har tall som er sjekket mot grunnlaget, prikket strek i tekstfargen (svar 7). Gult betyr bare 3 av 3 (§3).
  *Lagt til 2026-10-14 (gruppen 14.10 kl. 17:17 og skissen gruppen valgte like etter, instruksjonen kl. 17:31):* i overskriften har det viktigste en lys oransje markering, `#F8DE9C` fra 60 % av høyden, som i originalen, uten fet skrift. I oversikten er det «N av M aksjer», og på aksjesiden «skilte seg ut <ukedag>» (PR 3 av 8.0d).
- Antall: telles alltid og står aldri fast som 15, så tallene følger lista når egne aksjer kommer med.
- Hvor mange aksjer: én grense for hele lista, «opptil 18 aksjer», vist som «16 av 18 aksjer». Ikke «opptil 3 i tillegg».
- Hjelp bak «?»: forklaringer som ellers ville stått som løs tekst, samme utseende som «Vis meg rundt».
  *Lagt til 2026-10-21 (gruppens svar kl. 22:47):* hjelpen ved «?» åpnes i et fast felt på siden, som blir stående åpent og ikke dekker det den forklarer. Hvordan feltet ser ut på smal skjerm, er ikke avgjort (under «Prioritering» og story 8.0b i `epics.md`).
  *Lagt til 2026-10-26 (gruppens svar 24.10 kl. 11:31 og 11:34):* på bred skjerm står feltet fast i høyre kant, og siden gir plass, så feltet ikke dekker noe. På smal skjerm åpnes hjelpen rett under «?». En knapp i feltet flytter det til venstre eller høyre, og valget huskes mens man blar. Det er ett felt, et nytt «?» bytter innholdet, og feltet står åpent til «Lukk» eller Esc. Bygges i 8.0f (under «Prioritering» og story 8.0b i `epics.md`).
- Ikke «v1.1» eller «(idé)» i tekster brukeren leser. De stiplede merkene på tavla («Idé til v1.1», «Ønsket», «Planlagt») er for gruppa.
- Lenken går til selskapets investorside, den norske når den finnes, uten å skrive «på norsk» (Marian 02.10 kl. 21.56 og 06.10 kl. 20.42). NewsWeb og Oslo Børs nevnes uten lenke.
- Skrift (valgt 01.10): IBM Plex Sans til all tekst og alle tall, med tabelltall. Newsreader bare til overskrifter og titler, også når det står et tall i dem.

Ord kan endres rett i tavla. I appen samles hjelpetekstene i én fil (8.0b).

*Rettet 2026-10-13, endringsforslaget 13.10 (punkt 4.3):* Ord endres her, med dato og grunn, og så i tavla.

### Bransjene

*Lagt til 2026-10-13, fra tavla «Bransjer», versjon 1791623938-3408, uten eksempelet BAKKA (en egen aksje). Tavla kaller de 5 nye «idé til v1.1», men Marian tok alle 13 inn nå (kl. 11:50). Brukeren ser «bransje», og koden sier `sektor` (svar 24).*

| Bransje | Hva som hører til | Hos Euronext (ICB) | I lista i dag |
|---|---|---|---|
| Energi | Olje og gass, oljeservice og utstyr til fornybar energi | Energy | EQNR, VAR, AKRBP, DNO |
| Finans | Banker, forsikring og andre finansselskaper | Financials | DNB, GJF |
| Industri | Forsvar, maskiner, bygg, elektronikk og transport utenom skip | Industrials, utenom shipping | KOG |
| Materialer | Metaller, gruver, kjemikalier, gjødsel og skog | Basic Materials | NHY, YAR |
| Shipping | Rederier og skipsfart | Marine Transportation, som indeksen OBSHX | FRO, MPCC |
| Telekom | Mobil, bredbånd og utstyr til nett | Telecommunications | TEL |
| Sjømat | Oppdrett og fiske | Farming, Fishing, Ranching and Plantations, som indeksen OBSFX | MOWI, SALM |
| Konsum | Mat, drikke, dagligvarer og pleieprodukter, utenom sjømat | Consumer Staples, utenom sjømat | ORK |
| Forbruk | Butikker, media, reiser, fritid og biler | Consumer Discretionary | Ny |
| Teknologi | Programvare, IT-tjenester og maskinvare | Technology | Ny |
| Helse | Legemidler, bioteknologi, medisinsk utstyr og helsetjenester | Health Care | Ny |
| Eiendom | Selskaper som eier, leier ut eller utvikler eiendom | Real Estate | Ny |
| Kraft | Strøm og fornybar kraft, vann og avfall | Utilities | Ny |

## 5. Utseendet

*Avgjort 2026-10-13 kl. 23:39, gruppen, etter planen for story 8.0d (kl. 23:27) og [utdraget fra designtavla 13.10](designutdrag-2026-10-13.md). Rettet kl. 23:43: det viktigste i en overskrift merkes med fet skrift. Ført 2026-10-14 i PR 1 av 8.0d.*

**Hvorfor:** sidene skal se ut som forslaget gruppen valgte. Der tavla ikke holder WCAG, eller strider mot §3 og §4, går reglene her foran tavla.

**Fargene.** Hver farge har ett navn i stilen, og ingen farge skrives fast i en mal.

- Blekk `#16181D`: hovedtekst, stripa, kolonneraden, fyllet i «3 av 3» og fokus.
- Tekst `#3C4048`: brødtekst og innledning.
- Dempet `#5F646C`: etiketter, linja under navnet, fotnoter og aksetekst.
- Dempet 2 `#70757D`: en sjekk som ga 0.
- Bakgrunn `#F3F2EE`, Kort `#FFFFFF`, Strek `#E4E2DB`, Strek 2 `#D6D3CA` og Rutenett `#ECEAE4`.
- Positiv `#13703C` på `#E4F4EA`, Negativ `#B42318` på `#FBE9E6`, Blandet `#6A46A0` på `#F0EBF8` og Ingen `#5F646C` på `#EEEDEA`.
  *Lagt til 2026-11-10 (story 8.23, tillegg 2, gruppens svar kl. 14:53 og 14:59):* sjekkortene under «Hvorfor signalet ble …» har en tykk kant, 4 px, i fargen for resultatet: Positiv for +1, Negativ for -1 og Dempet 2 for 0. Merket i kortet står som før, så fargen er aldri alene.
- Gul ring `#a67c00`: ringen rundt «3 av 3» og streken på 4 px til venstre i en rad med 3 av 3, på lys bakgrunn. Kontrasten er 3,82 mot hvitt, 3,41 mot Bakgrunn og 4,65 mot blekk.
  *Lagt til 2026-11-22 (gruppens svar kl. 18:23, D5 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Linjene om ringen i `#a67c00`, båndet «Skilte seg ut» i `#ECE9E1` og fet skrift i overskriften gjelder ikke på noen side, ikke bare på oversikten. Stilarket følger tillegget 14.10 lenger ned i §5 overalt: ringen i `#F2B53A`, båndet i `#FFF6DC` og overskriften uten fet skrift.
- Lys gul `#F2B53A`: bare på blekk, det vil si logoens høyeste søyle, klokka og fokus i stripa (9,68:1).
  *Lagt til 2026-11-10 (story 8.23, brukertesten 10.11, A6):* også knappen for siden man er på i stripa, som er blekk, og en bryter som er på, med svart knott, i Innstillinger, som i designforslaget. Bryterne ved KI-teksten og ved «Børsdagen kort fortalt» er i blekk som før (spørsmål 5 i spesifikasjonen for 8.2b). Bryteren er et unntak fra «bare på blekk», som streken under den sorterte kolonnen; knotten i blekk gir kontrasten.
  *Lagt til 2026-11-22 (gruppens svar kl. 18:23, D3 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. `#F2B53A` står også på lys bakgrunn: som kant på 4 px til venstre i meldingene om endringer som venter og om at lista er full, i den valgte valgbrikken, i rammen rundt det omvisningen viser, og i ringen rundt logoen på demoselskapenes sider.
- Båndet «Skilte seg ut» `#ECE9E1`, en nøytral, varm grå, med kant i Strek og tekst i blekk (14,64:1). Radene under er hvite. Båndet «Øvrige aksjer» `#F7F6F2`, med kant i Strek og tekst i Tekst (9,62:1). Gult står ved en aksje bare ved 3 av 3 (§3), og «Skilte seg ut» har også 2 av 3.
- Hjelp `#6B4E00` på `#FFF1CC`: merket «Hjelp» i hjelpevinduet (6,89:1).
- Kurs `#1F4E8C`. Snitt `#9A5A0E`, både streken og navnet (5,46:1 mot hvitt).
- Det grå feltet: sporet `#F1EFEA` og feltet `#8A847A` (3,23:1).
- I stripa: tekst `#DADDE2`, `#C9CCD2` og `#A9AEB8`, og kantene `#3A3E47` og `#2A2E36`. Under kolonnenavnene: `#B9BDC5`.
  *Lagt til 2026-11-22 (gruppens svar kl. 18:23, D8 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Teksten i stripa er `#DADDE2` (`--stripe-tekst`). `#C9CCD2` står i stilarket som `--stripe-tekst-2`, men ingen regel bruker den, og `#A9AEB8` står ikke i stilarket.

*Lagt til 2026-10-19 (story 2.7a, gruppens svar kl. 12:06):* all stilen står i én fil, `src/static/stil.css`, lenket fra `_ramme.html` med et avtrykk av fila i adressen. Fargene står som navn i `:root` der og ingen andre steder. Reglene for én side er avgrenset med klassen på `<body>` (`side-oversikt`, `side-aksje` og `side-feil`), og ingen mal har `<style>`.

*Lagt til 2026-11-22 (gruppens svar kl. 18:23, D9 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Stilarket har fire sideklasser: `side-oversikt`, `side-aksje`, `side-feil` og `side-demoselskap`, den siste for investorsidene i demoen (3.4h).

*Lagt til 2026-11-22 (gruppens svar kl. 18:23, D10 i `DESIGN.md`, rådet anbefalte det):* mørk modus er ikke i v1. Stilarket har bare det lyse temaet, og regler for tvungne farger (`forced-colors`).

**Kontrast.** Tekst har minst 4,5:1 mot bakgrunnen den står på. Streker, felt og fokus som må ses for å forstå siden, har minst 3:1 (WCAG 1.4.11). En test regner det ut fra fargene i stilen. Retningsfargene er nesten like lyse, så retningen står alltid med ord og symbol (§4).

*Lagt til 2026-11-14 (story 8.30, gruppens svar kl. 05:10–05:13):* de ledige rutene i streken under «Appen følger N av 18» har `--dempet-2`, med 4,14:1 mot bakgrunnen og 3,83:1 mot de brukte rutene i `--blekk`. `--strek-2` ga 1,34:1 på beige. `tests/test_plassstreken_8_30.py` regner det ut fra fargene i stilen.

**Skriften** følger §1. Newsreader brukes til logoen (27 px, 600), overskriftene (oversikten 52 px og aksjesiden 56 px, 500), delene på aksjesiden (36 px), navnet på en sjekk (30 px, 600) og tittelen i hjelpen (23 px, 600). Resten er IBM Plex Sans, med størrelsene i utdraget §3. Alle tall har tabelltall. Det viktigste i en overskrift har fet skrift, ikke gul understrek (§4, rettet 13.10).

*Lagt til 2026-11-22 (gruppens svar kl. 18:23, D12 i `DESIGN.md`, rådet anbefalte det):* appen gjelder der stilarket avviker fra utdraget §3: nøkkeltallene på aksjesiden er 28 px og 600, målingen i sjekkortet 22 px og 600, og innledningen på aksjesiden er høyst 640 px bred. Linjehøyden og bokstavavstanden er de i stilarket, ikke de i utdraget.

*Målt 2026-10-14, da filene ble hentet:* IBM Plex Sans har ikke OpenType-funksjonen `tnum`, i motsetning til det §1 sier. Sifrene 0–9 er like brede som standard (600 enheter i alle fire vektene), så tallene står rett under hverandre uten den. Newsreader har `tnum`. Testen krever like brede sifre i hver fil, og `tnum` der filen har proporsjonale sifre som valg (`pnum`).

**Stripa øverst.** Den har blekk over hele bredden og to rader. Den første raden er 72 px med logoen: tre søyler, den høyeste i lys gul, og «OSE Signal» i hvitt. Den andre er 38 px med klokka og «Oppdatert …». Mellom radene står en strek i `#2A2E36`. I demoen står hele merket «Demoversjon. Eksempeltall: …» som egen rad i stripa, med samme ordlyd (13,04:1). Stripa har ingen knapper før sidene de viser til, finnes (8.3, 8.9 og 8.10).

**Kolonneraden og båndene.** Kolonneraden er 64 px i blekk, med navnene i hvitt og en linje under i `#B9BDC5`. Båndet «Skilte seg ut» og båndet «Øvrige aksjer» har antallet i en pille. Radene under «Skilte seg ut» er hvite og 66 px, og en rad med 3 av 3 har en strek på 4 px i Gul ring til venstre. Radene under «Øvrige aksjer» er hvite og 54 px.

*Lagt til 2026-11-22 (gruppens svar kl. 18:23, D11 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Ingen regel i stilarket setter høyden på radene under «Øvrige aksjer», så de 54 px over er ikke bygget.

**Pillene og brikkene.**

- «3 av 3» er en pille med fyll i blekk, hvit tekst og en ring på 2 px i Gul ring.
- «2 av 3» har fet skrift og strek, uten fyll og uten gult (§3, beslutningen 13.10 kl. 21:27).
- «1 av 3» og «0 av 3» er tekst uten pille.
- T, B og I står i brikker på 34 × 24 px med radius 6. +1 har grønt fyll og -1 rødt, begge med hvit tekst. 0 er hvit med tekst i Dempet 2 og kant i Strek 2.
- Retningen står i en pille på 28 px med symbolet først.

**Avstander.** Sidemargen er 120 px ved 1280 px og 16 px ved 390 px. Det er 40–44 px mellom delene i oversikten og 60 px på aksjesiden. Kort har radius 16, kant i Strek og luft 18–22 px. Brikker har radius 6, merker 8 og piller 999. Klikkflater er minst 44 px.

*Lagt til 2026-11-22 (gruppens svar kl. 18:23, D6 i `DESIGN.md`, rådet anbefalte det):* appen gjelder. Merkene «Egen», «Utenfor målingen», «i ettertid», «Eksempeltall» og «Laget av KI» har radius 999, som pillene, ikke 8.

*Lagt til 2026-11-22 (gruppens svar kl. 18:23, D7 i `DESIGN.md`, rådet anbefalte det):* klikkflatene under 44 px står som et avvik, som vurderes etter brukertest 2. Stilarket har 36 px på periodeknappene, datofeltet i periodevalget, valgbrikkene, knappene i notatpanelet og `.knapp` i `.folgtabell` og `.bytt-lista`, 32 px på `.knapp.liten` i «Dine egne aksjer» og i bransjekortet, 30 px på brikkene i «Din egen liste», 40 px på stjernen, og ingen minstehøyde på knappene i notatene og omvisningen og på «Vis alle (N)».

*Lagt til 2026-12-09 (story 8.38, spørsmål 1, gruppens svar kl. 20:50):* avviket gjelder også «?», som har et felt på 28 × 28 px, også på mobil. Det holder WCAG 2.5.8 (minst 24 × 24 px), men ikke 44 px.

*Lagt til 2026-10-17 (story 2.9b):* **Søylene under hovedindeksen.** Fargen følger endringen slik den vises, med to desimaler, som i tabellen: over 0,00 % Positiv `#13703C`, under 0,00 % Negativ `#B42318`, og 0,00 % Ingen `#5F646C`. Det samme gjelder den stiplede linja for indeksen. Det er de eneste fargegrensene: lengden på søylen viser hvor stor endringen er, med null midt i feltet og den største endringen av søylene og indeksen på halve høyden. Stiplet linje brukes bare for indeksen. Bransjesymbolet ved 3 av 3 tegnes i `#a67c00`, Gul ring i fargelista over, og heter `--gul-symbol` i stilen (§3).

*Lagt til 2026-11-14 (story 2.17, gruppens svar kl. 05:41–05:49):* stiplet brukes også for merket for en dag med signalet regnet i ettertid (§3): prikken i kursgrafen, dagen i «Signalet dag for dag», ruta i børsometeret og merket «i ettertid». Indekslinja er fortsatt den eneste stiplede linja.
*Rettet 2026-11-04 (gruppens svar kl. 09:58, story 8.2b):* søylene har også en grense ved 2 %: lys farge under 2 % opp eller ned, og mørk fra 2 %, som i børsometeret (`spec-8-6b-som-tavla.md`, punkt c). 0,00 % er fortsatt Ingen. Lengden viser fortsatt størrelsen.

*Lagt til 2026-10-18 (story 2.9c, spesifikasjonen `spec-2-9c-hovedindeksen-i-kursgrafen.md`):* **Stiplet linje brukes bare for hovedindeksen,** under søylene på forsiden og i kursgrafen på aksjesiden. Kurslinja og snittet er heltrukne, som før. I kursgrafen er linja 1,5 px i Dempet `#5F646C` (5,96:1 mot hvitt), med 6 px strek og 4 px mellomrom, og regnet om så den starter på aksjens kurs den første dagen i grafen som indeksen har.

*Lagt til 2026-12-10 (story 8.39, steg 6 i beskjeden 07.12 kl. 11:44, gruppens svar 10.12 kl. 20:00):* **De grå merkene i kursgrafen.** Ved navnene står små grå merker T, B og I uten tall, med fargene til den grå brikken i omvisningen: hvit fyll, kant i `--strek-2` og bokstaven i Dempet. De forklarer linjene, ikke dagens utslag, så de er aldri grønne eller røde. Båndet er `--kurs` med `--baand-styrke` 0,16 (var 0,08), og ruta ved B og ruta i omvisningens steg 15 er tegnet med samme regel. Merkene i steg 15 er tegnet med klassene fra grafen.

**Fokus.** På lys bakgrunn er fokus `outline: 3px solid` i blekk med `outline-offset: 2px` (15,85:1). I stripa er fokus lys gul (9,68:1).

**Rekkefølgen av delene.**

- Oversikten: stripa, så overskriften og innledningen med kortet «Slik leser du tabellen» til høyre for dem, så tabellen, og til slutt bunnlinja. På smal skjerm står kortet under innledningen.
- Aksjesiden: stripa, så merkene med overskriften og innledningen, nøkkeltallene, de 3 sjekkene, kursgrafen, fotnotene og bunnlinja.
- Feilsiden: stripa, så meldingen og bunnlinja.
- *Rettet 2026-12-12 (story 8.44, gruppens svar 11.12 kl. 17:58 og 18:12):* bunnlinja er tatt bort, så sidene slutter med det siste i `<main>`.
- Delene som hører til senere stories, settes inn på sin plass når de bygges (utdraget §11).

**Det grå feltet.** Hvert sjekkort har et spor på 10 px med runde ender, og feltet der sjekken gir 0. Grensene står over feltet og «gir 0» under. Målingen er en prikk på 20 px i resultatfargen. Skalaen er `aria-hidden`, fordi teksten i kortet sier det samme.

*Lagt til 2026-10-14 (gruppen 14.10 kl. 17:17 og skissen gruppen valgte like etter, instruksjonen kl. 17:31, PR 2 av 8.0d):* fargene ved en aksje er som i originalen, og linjene over om gul ring `#a67c00`, båndet `#ECE9E1` og fet skrift i overskriften gjelder ikke lenger for oversikten.

- Sterk oransje `#F2B53A`: ringen rundt «3 av 3» og streken på 4 px til venstre i en rad med 3 av 3.
- Lys oransje `#F8DE9C`: streken på 4 px i en rad med 2 av 3, og markeringen under det viktigste i overskriften (fra 60 % av høyden). Overskriften har ikke fet skrift.
- 1 av 3 og 0 av 3: ingen strek og ingen farge.
- Båndet «Skilte seg ut» `#FFF6DC` med kant `#F0E3BD`, og tekst og pille i `#6B4E00`, med «signalstyrke 2 eller mer» etter pillen. «Øvrige aksjer» har «signalstyrke 0 eller 1». Tallene kommer fra Parametre. Radene er hvite.
- Kontrasten for teksten i båndet, pillen og markeringen regnes i testen. Ringen og strekene trenger ikke 3:1 mot hvitt, fordi teksten sier det samme (FR-103) og pillen har svart fyll.
- Overskriften på 52 og 56 px er Newsreader i optisk størrelse 72pt, Medium. Resten av Newsreader er 16pt.
- Under kolonnenavnene står bare «NOK» under Sluttkurs, i `#B9BDC5`.
- Tidspunktet står én gang, som «Oppdatert …» i stripa, med «?» ved siden av.

*Lagt til 2026-10-14 (gruppen 14.10 kl. 19:59, «ja til begge»):* «2 av 3» er den hvite pillen fra originalen (utdraget §6): samme form som «3 av 3», hvit, med tekst og kant i blekk og uten ring. Den lys oransje streken på 4 px til venstre i raden står som før. Linja over om at «2 av 3» har fet skrift og strek, uten fyll, gjelder ikke lenger.

*Lagt til 2026-10-15 (gruppens svar kl. 12:15, BH20 i gjennomgangen av PR 3 av 8.0d):* i kortet «Slik leser du tabellen» viser feltet ved Signalstyrke en grønn «+1» over en rød «-1», med en egen klasse i kortet, så regelen for brikkene i tabellen ikke virker inn. Teksten ved Signalstyrke sier «Både +1 og -1 teller som utslag.», og teksten ved Retning sier «Ga noen +1 og noen -1, står det Blandet.».

*Lagt til 2026-10-15 (gruppens svar 4 og 5 på planen for story 8.15, instruksjonen kl. 14:01):* kolonnene som kan sorteres, har en vinkel ved navnet i kolonneraden: dempet i `#B9BDC5` når kolonnen ikke er valgt, og hvit når den er valgt. Når en kolonne er valgt, står en linje rett over tabellen, «Sortert på <kolonne>, synkende» eller «stigende», og lenken «Standard rekkefølge» til /. Uten valg står ingen linje.

*Lagt til 2026-10-18 (story 8.15b, gruppens svar kl. 22:06):* kolonnen tabellen er sortert på, får i tillegg et lysere felt i `#3A3E47`, kanten i stripa, og en strek på 3 px nederst i sterk oransje `#F2B53A`, som på designtavla. Uten sortering har ingen kolonne det. Hvit tekst har 10,71:1 mot feltet, `#B9BDC5` 5,69:1 og streken 5,84:1. Streken står på feltet og ikke på blekk, som et unntak fra «bare på blekk» for `#F2B53A` over, og feltet har 1,66:1 mot blekk, fordi streken og `aria-sort` bærer markeringen (gjennomgangen av 8.15b, VG4). **Hvorfor:** tavla har sorteringsmerket, og fargen på vinkelen alene skilte den sorterte kolonnen for lite fra de andre.

*Lagt til 2026-10-15 (gruppens svar 8 og 9 på funnene i PR #43 for story 8.15, instruksjonen kl. 15:25):* linja over tabellen og teksten for skjermleseren i kolonneraden sier det samme. For Retning står «stigende (A til Å)» eller «synkende (Å til A)». Linja slutter med «innenfor hver del», for eksempel «Sortert på endring, synkende, innenfor hver del.»

*Lagt til 2026-12-08 (story 8.37c, del 2 av omvisningsteksten, steg 8, gruppens svar 07.12 kl. 10:20, rådet anbefalte det; spørsmål 9, stående regel 08.12 kl. 21:43):* Retning sorteres ikke lenger alfabetisk, men Positiv, Blandet, Negativ og Ingen, med Positiv først ved første klikk. Linja over tabellen og teksten for skjermleseren sier «stigende (Positiv først)» eller «synkende (Ingen først)» for Retning. Ukjent står sist i begge retninger, som før. Det som står over om «(A til Å)» for Retning, gjelder ikke lenger; for Selskap gjelder det.

*Lagt til 2026-10-18 (story 8.15b, gruppens svar kl. 22:06):* Selskap sorteres også, med vinkel og «?» ved siden av som de andre. Første klikk gir A til Å, i norsk rekkefølge med Æ, Ø og Å etter Z og uten forskjell på store og små bokstaver, og et nytt klikk snur. Linja og teksten for skjermleseren sier «stigende (A til Å)» eller «synkende (Å til A)», som for Retning.

*Lagt til 2026-10-24 (story 8.2a, e, gruppens svar kl. 11:39):* når en kolonne er valgt, er tabellen én liste, uten båndene «Skilte seg ut» og «Øvrige aksjer». Rader uten verdi i kolonnen står sist, og en rad som skilte seg ut, beholder streken til venstre. Linja over tabellen slutter med «i én liste», for eksempel «Sortert på endring, synkende, i én liste.», i stedet for «innenfor hver del». Uten en valgt kolonne er båndene som før. Gjelder oversikten og Min liste.
