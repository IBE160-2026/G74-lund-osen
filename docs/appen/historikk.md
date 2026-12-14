---
title: "Historikken til bildene av appen (demoen)"
status: draft
created: 2026-12-14
updated: 2026-12-14T01:46
---

# Historikken til bildene av appen (demoen)

[Til bildene av appen](bilder.md)

Siden viser bildene av appen i rekkefølge, fra det første skjermbildet 16.10.2026 til bildene som står nå, med én linje om hva som ble endret og hvorfor. Linjene er slått opp i commitmeldingene og spesifikasjonene de lenker til. Alle bildene er fra demoen, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs. Gruppen ba om siden 14.12 kl. 01:25, og mobilbildene 14.12 kl. 01:21: [dagsfila 14.12](../ai-prompts/2026-12-14.md).

## Slik er bildene valgt

- **Kilden.** Bildene er hentet fra git-historikken til `docs/appen/`, `docs/appen/mobil/`, `docs/skjermene/`, `docs/skisser/` og bildet README-en viste fra `docs/bilder/readme/`. Ingen bilder er tatt på nytt for siden.
- **Én mappe per dato.** De tidligere bildene ligger i `tidligere/ÅÅÅÅ-MM-DD/`, datert med commiten som endret dem.
- **Samme innhold én gang.** Et bilde som ikke endret seg, er bare med første gang. Bilder som står på main nå, er ikke kopiert: siden lenker til dem der de står, merket «står nå».
- **Ett bilde per side og dag.** Ble et bilde endret flere ganger samme dag, er bildet slik det var ved slutten av dagen med. Linjene for dagen nevner alle storyene som endret bildene den dagen.
- **Nesten like bilder.** Når flere bilder fra samme commit bare var endret i den samme smale stripa øverst (menyen) eller nederst, er bare ett av dem med, helst oversikten. Slik er 14 bilder tatt ut (22.10, 23.10, 09.11, 13.11 og 14.11). To bilder som ikke var synlig endret, er heller ikke med (11.11 og 13.11).
- **Bare demoen.** Hvert bilde er sett på før det ble tatt med. Ingen av de 100 tidligere bildene viser ekte selskaper, ekte kurser eller hovedindeksen på Oslo Børs. De tre skjermbildene fra installasjonen i `docs/bilder/readme/` (Docker Desktop, GitHub og PowerShell, story 3.3c) er ikke med, fordi de ikke viser appen.
- **Komprimert.** De tidligere bildene er lagret som tapsfri WebP: 16,2 MB som PNG ble 6,4 MB.

## Bildene, dato for dato

Bildene i full bredde, 1280 px. Klikk på et bilde for å se det i full størrelse.

### 16.10.2026

- 3.3b: README-en for sensor fikk et skjermbilde av oversikten i demoen, etter instruksjonen 16.10 kl. 15:59 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-3-3b-readme-for-sensor.md)).

<a href="tidligere/2026-10-16/oversikten-demo.webp"><img src="tidligere/2026-10-16/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 16.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 18.10.2026

- 3.3e: bildet av oversikten i demoen kom tilbake under «Til faglærer», 1280 × 1573 px til bunnen av «Skilte seg ut», etter gruppens svar 18.10 kl. 21:42 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-3-3e-bildet-uv-og-variablene.md)).

<a href="tidligere/2026-10-18/oversikten-demo.webp"><img src="tidligere/2026-10-18/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 18.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 19.10.2026

- 8.15b: Selskap kan sorteres A til Å, og den sorterte kolonnen får et lysere felt og en oransje strek, etter gruppens svar 18.10 kl. 22:06 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-15b-selskap-og-den-sorterte-kolonnen.md)).
- 3.3f: bildene av appen flyttet til `docs/appen/`, bak en knapp i README-en, med et nytt bilde av aksjesiden for Kvitstein Mineral (KVST), fordi appen endres hele tiden og det kommer flere bilder ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-3-3f-bildene-av-appen-bak-en-knapp.md)).

<a href="tidligere/2026-10-19/oversikten-demo.webp"><img src="tidligere/2026-10-19/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 19.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-10-19/aksjesiden-kvst-demo.webp"><img src="tidligere/2026-10-19/aksjesiden-kvst-demo.webp" width="300" alt="Aksjesiden for Kvitstein Mineral (KVST) i demoen, 19.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Aksjesiden for Kvitstein Mineral (KVST).

### 20.10.2026

- 8.3: Min liste, med stjernen i oversikten og en egen side, fordi briefen lover Min liste i v1 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-3-min-liste.md)).
- 2.3, tillegget: hentingen på børsdager går tilbake til kl. 22:00 fra 20.10, etter gruppens svar 19.10 kl. 22:19, og bildene ble tatt på nytt i samme commit ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-2-3-hentingen-fra-kl-22.md)).

<a href="tidligere/2026-10-20/oversikten-demo.webp"><img src="tidligere/2026-10-20/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 20.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-10-20/aksjesiden-kvst-demo.webp"><img src="tidligere/2026-10-20/aksjesiden-kvst-demo.webp" width="300" alt="Aksjesiden for Kvitstein Mineral (KVST) i demoen, 20.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Aksjesiden for Kvitstein Mineral (KVST).

### 22.10.2026

- 3.3i: README-rettingen etter gjennomgangen av demoen, med radene U8–U15, U51, U52 og U55 i [UX-loggen](../ux-logg.md), og lenken til den ekte versjonen i demolinja ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-3-3i-readme-rettingen-etter-demoen.md)).

<a href="tidligere/2026-10-22/oversikten-demo.webp"><img src="tidligere/2026-10-22/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 22.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 23.10.2026

- 8.6: børsometeret (FR-106), etter gruppens svar 23.10 kl. 09:24 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-6-boersometeret.md)).

<a href="tidligere/2026-10-23/oversikten-demo.webp"><img src="tidligere/2026-10-23/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 23.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 24.10.2026

- 8.2a: seks funn fra prøven av demoen 24.10: ankerne på aksjesiden, en rad for en aksje uten kurser, lenker fra søylene, grunnen med tall, én liste når man sorterer, og «Bare» tatt bort (svarene 24.10 kl. 11:21–11:49, [spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-2a-funn-fra-proeven-av-demoen.md)).

<a href="tidligere/2026-10-24/oversikten-demo.webp"><img src="tidligere/2026-10-24/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 24.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 25.10.2026

- 10.2e–10.2g: prompten for KI-teksten i versjon 3. Modellen nevner ikke dagene, siden sier under teksten hvor lenge signalet har vart, og retningen Ingen fikk en egen regel ([10.2e](../../_bmad-output/implementation-artifacts/spec-10-2e-prompten-versjon-3.md), [10.2f](../../_bmad-output/implementation-artifacts/spec-10-2f-grunnen-i-prompten.md), [10.2g](../../_bmad-output/implementation-artifacts/spec-10-2g-ingen-retning.md)). Bildet av aksjesiden er fra nå av Brattfjell Energi (BRFE).

<a href="tidligere/2026-10-25/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-10-25/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 25.10.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Aksjesiden for Brattfjell Energi (BRFE).

### 03.11.2026

- 8.17a: periodevalget i oversikten, med søylene og indekslinja, etter gruppens svar 02.11 kl. 17:40 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-17a-periodevalget-i-oversikten.md)).

<a href="tidligere/2026-11-03/oversikten-demo.webp"><img src="tidligere/2026-11-03/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 03.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 04.11.2026

- 8.2b: 29 funn fra [UX-loggen](../ux-logg.md), valgt av gruppen 03.11 kl. 22:01 og besvart 04.11, og rettingen samme kveld med styrken i flere ruter og «?» midt på periodeknappene, etter svaret kl. 19:21 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-2b-funnene-fra-ux-loggen.md)).

<a href="tidligere/2026-11-04/oversikten-demo.webp"><img src="tidligere/2026-11-04/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 04.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-04/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-04/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 04.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Aksjesiden for Brattfjell Energi (BRFE).

### 05.11.2026

- 8.2b: fire ting som på [designtavla](../designen.md): store ruter i børsometeret, «Se dagen» under søylene, «‹navnet› kort fortalt» og ikonene i menyknappene. README-en fikk toppen av oversikten og nye bilder av børsometeret, Min liste og de første ved 390 px, etter svarene 04.11 kl. 22:23 og 05.11 kl. 14:29 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-2b-som-designforslaget.md)).

<a href="tidligere/2026-11-05/oversikten-topp-demo.webp"><img src="tidligere/2026-11-05/oversikten-topp-demo.webp" width="300" alt="Toppen av oversikten i demoen, 05.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-05/oversikten-demo.webp"><img src="tidligere/2026-11-05/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 05.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-05/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-05/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 05.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-05/boersometeret-demo.webp"><img src="tidligere/2026-11-05/boersometeret-demo.webp" width="300" alt="Børsometeret i demoen, 05.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-05/min-liste-demo.webp"><img src="tidligere/2026-11-05/min-liste-demo.webp" width="300" alt="Min liste i demoen, 05.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Toppen av oversikten, Oversikten, Aksjesiden for Brattfjell Energi (BRFE), Børsometeret, Min liste.

Bildene ved 390 px fra samme dag står under [05.11.2026, 390 px](#05112026-390-px).

### 06.11.2026

- 10.2i: promptversjon 4. Appen skriver dagen, og modellen gir ordlyden om hovedindeksen, etter gruppens svar 05.11 og 06.11 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-10-2i-prompten-versjon-4.md)).

<a href="tidligere/2026-11-06/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-06/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 06.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Aksjesiden for Brattfjell Energi (BRFE).

### 07.11.2026

- Skissene fra 06.11, fem bilder laget av KI i chatten med oppdiktede selskaper og tall, ble lagt i repoet urørt. De står i `docs/skisser/2026-11-06/` og er ikke kopiert hit: [skissene 06.11](../skisser/2026-11-06/LESMEG.md).
- 8.20a og 8.20b: aksjesiden, periodevalget med datoen på alle sidene og børsometeret som [skissene fra 06.11](../skisser/2026-11-06/LESMEG.md), etter gjennomgangen av appen 06.11 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-20-ux-rettingene-etter-gjennomgangen-06-11.md)). Samme dag: 10.9, KI-teksten forklarer det siden viser ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-10-9-ki-teksten-forklarer-det-siden-viser.md)), 2.16, børskalenderen for alle år ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-2-16-boerskalenderen-for-alle-aar.md)), og 3.4h, investorsidene i demoen og boblen nederst på aksjesiden ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-3-4h-investorsidene-i-demoen.md)).

<a href="tidligere/2026-11-07/oversikten-demo.webp"><img src="tidligere/2026-11-07/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 07.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-07/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-07/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 07.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-07/boersometeret-demo.webp"><img src="tidligere/2026-11-07/boersometeret-demo.webp" width="300" alt="Børsometeret i demoen, 07.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-07/min-liste-demo.webp"><img src="tidligere/2026-11-07/min-liste-demo.webp" width="300" alt="Min liste i demoen, 07.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Aksjesiden for Brattfjell Energi (BRFE), Børsometeret, Min liste.

Bildene ved 390 px fra samme dag står under [07.11.2026, 390 px](#07112026-390-px).

### 08.11.2026

- 10.6: KI-teksten om dagen på forsiden, «Børsdagen kort fortalt», etter gruppens svar 08.11 kl. 21:35 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-10-6-ki-teksten-om-dagen-paa-forsiden.md)). Bare bildet ved 390 px ble endret.

Bildene ved 390 px fra samme dag står under [08.11.2026, 390 px](#08112026-390-px).

### 09.11.2026

- 8.8: signaldagene i kursgrafen ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-8-signaldager-i-kursgrafen.md)). Bildet av investorsiden for BRFE kom til etter gruppens ønske 08.11 kl. 23:59. 2.12, 8.10 og 8.10b: velge og bytte aksjer, innstillingene øverst og KI-teksten, med et nytt bilde av «Din egen liste» ([2.12](../../_bmad-output/implementation-artifacts/spec-2-12-velge-og-bytte-aksjer.md), [8.10](../../_bmad-output/implementation-artifacts/spec-8-10-innstillinger-oeverst.md), [8.10b](../../_bmad-output/implementation-artifacts/spec-8-10b-vis-ki-tekst-i-innstillinger.md)).

<a href="tidligere/2026-11-09/oversikten-demo.webp"><img src="tidligere/2026-11-09/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 09.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-09/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-09/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 09.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-09/investorsiden-brfe-demo.webp"><img src="tidligere/2026-11-09/investorsiden-brfe-demo.webp" width="300" alt="Investorsiden for BRFE i demoen, 09.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-09/min-liste-demo.webp"><img src="tidligere/2026-11-09/min-liste-demo.webp" width="300" alt="Min liste i demoen, 09.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-09/din-egen-liste-demo.webp"><img src="tidligere/2026-11-09/din-egen-liste-demo.webp" width="300" alt="«Din egen liste» i Min liste i demoen, 09.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Aksjesiden for Brattfjell Energi (BRFE), Investorsiden for BRFE, Min liste, «Din egen liste» i Min liste.

Bildene ved 390 px fra samme dag står under [09.11.2026, 390 px](#09112026-390-px).

### 10.11.2026

- 8.9: «Vis meg rundt» på seks sider, med høyst 7 steg og tekstene fra endringsforslaget på [designtavla](../designen.md) 13.10 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-9-vis-meg-rundt.md)). 8.21: egne notater på aksjesiden med tenkte kjøp og salg, og bryteren «Notater» i Innstillinger ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-21-egne-notater-paa-aksjesiden.md)). Samme dag: 8.11 og 8.11b, ferdige lister ([8.11](../../_bmad-output/implementation-artifacts/spec-8-11-ferdige-lister.md), [8.11b](../../_bmad-output/implementation-artifacts/spec-8-11b-de-15-i-bransjelistene.md)), 2.6, justeringsdagene ([2.6](../../_bmad-output/implementation-artifacts/spec-2-6-justeringsdager.md)), 8.7, sjekk 2 og 3 i kursgrafen ([8.7](../../_bmad-output/implementation-artifacts/spec-8-7-sjekk-2-og-3-i-grafen.md)), og investorsiden ved 390 px etter gruppens ønske 09.11 kl. 22:01.

<a href="tidligere/2026-11-10/oversikten-topp-demo.webp"><img src="tidligere/2026-11-10/oversikten-topp-demo.webp" width="300" alt="Toppen av oversikten i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/oversikten-demo.webp"><img src="tidligere/2026-11-10/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-10/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/notatene-brfe-demo.webp"><img src="tidligere/2026-11-10/notatene-brfe-demo.webp" width="300" alt="«Mine notater» på aksjesiden for BRFE i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/boersometeret-demo.webp"><img src="tidligere/2026-11-10/boersometeret-demo.webp" width="300" alt="Børsometeret i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/min-liste-demo.webp"><img src="tidligere/2026-11-10/min-liste-demo.webp" width="300" alt="Min liste i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/din-egen-liste-demo.webp"><img src="tidligere/2026-11-10/din-egen-liste-demo.webp" width="300" alt="«Din egen liste» i Min liste i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/notatene-min-liste-demo.webp"><img src="tidligere/2026-11-10/notatene-min-liste-demo.webp" width="300" alt="Notatene i Min liste i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/innstillinger-demo.webp"><img src="tidligere/2026-11-10/innstillinger-demo.webp" width="300" alt="Innstillinger i demoen, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Toppen av oversikten, Oversikten, Aksjesiden for Brattfjell Energi (BRFE), «Mine notater» på aksjesiden for BRFE, Børsometeret, Min liste, «Din egen liste» i Min liste, Notatene i Min liste, Innstillinger.

Bildene ved 390 px fra samme dag står under [10.11.2026, 390 px](#10112026-390-px).

### 11.11.2026

- 8.23: funnene fra [brukertesten](../brukertest.md) 10.11 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-23-funnene-fra-brukertesten.md)). 8.22: «Følg en aksje» og «Din egen liste» i tre steg ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-22-foelg-en-aksje-og-min-liste.md)). 8.25: «Spill av omvisningen» ved «Vis meg rundt» ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-25-spill-av-omvisningen.md)). Samme dag: 8.24, notatene ([8.24](../../_bmad-output/implementation-artifacts/spec-8-24-notatene-to-ting.md)), og 10.10, rikere KI-tekster ([10.10](../../_bmad-output/implementation-artifacts/spec-10-10-rikere-ki-tekster.md)).

<a href="tidligere/2026-11-11/oversikten-topp-demo.webp"><img src="tidligere/2026-11-11/oversikten-topp-demo.webp" width="300" alt="Toppen av oversikten i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/oversikten-demo.webp"><img src="tidligere/2026-11-11/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-11/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/investorsiden-brfe-demo.webp"><img src="tidligere/2026-11-11/investorsiden-brfe-demo.webp" width="300" alt="Investorsiden for BRFE i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/boersometeret-demo.webp"><img src="tidligere/2026-11-11/boersometeret-demo.webp" width="300" alt="Børsometeret i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/min-liste-demo.webp"><img src="tidligere/2026-11-11/min-liste-demo.webp" width="300" alt="Min liste i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/din-egen-liste-demo.webp"><img src="tidligere/2026-11-11/din-egen-liste-demo.webp" width="300" alt="«Din egen liste» i Min liste i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/folg-en-aksje-demo.webp"><img src="tidligere/2026-11-11/folg-en-aksje-demo.webp" width="300" alt="«Følg en aksje» i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/notatene-min-liste-demo.webp"><img src="tidligere/2026-11-11/notatene-min-liste-demo.webp" width="300" alt="Notatene i Min liste i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/innstillinger-demo.webp"><img src="tidligere/2026-11-11/innstillinger-demo.webp" width="300" alt="Innstillinger i demoen, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Toppen av oversikten, Oversikten, Aksjesiden for Brattfjell Energi (BRFE), Investorsiden for BRFE, Børsometeret, Min liste, «Din egen liste» i Min liste, «Følg en aksje», Notatene i Min liste, Innstillinger.

Bildene ved 390 px fra samme dag står under [11.11.2026, 390 px](#11112026-390-px).

### 12.11.2026

- 8.26: «Vis meg rundt» viser siden du står på, «Spill av omvisningen» alle sidene, knappene står øverst og stjernen ved «Følg en aksje», etter gruppens svar 12.11 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-26-vis-meg-rundt-spiller-av-siden.md)).

<a href="tidligere/2026-11-12/oversikten-topp-demo.webp"><img src="tidligere/2026-11-12/oversikten-topp-demo.webp" width="300" alt="Toppen av oversikten i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/oversikten-demo.webp"><img src="tidligere/2026-11-12/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-12/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/notatene-brfe-demo.webp"><img src="tidligere/2026-11-12/notatene-brfe-demo.webp" width="300" alt="«Mine notater» på aksjesiden for BRFE i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/investorsiden-brfe-demo.webp"><img src="tidligere/2026-11-12/investorsiden-brfe-demo.webp" width="300" alt="Investorsiden for BRFE i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/boersometeret-demo.webp"><img src="tidligere/2026-11-12/boersometeret-demo.webp" width="300" alt="Børsometeret i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/min-liste-demo.webp"><img src="tidligere/2026-11-12/min-liste-demo.webp" width="300" alt="Min liste i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/din-egen-liste-demo.webp"><img src="tidligere/2026-11-12/din-egen-liste-demo.webp" width="300" alt="«Din egen liste» i Min liste i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/folg-en-aksje-demo.webp"><img src="tidligere/2026-11-12/folg-en-aksje-demo.webp" width="300" alt="«Følg en aksje» i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/notatene-min-liste-demo.webp"><img src="tidligere/2026-11-12/notatene-min-liste-demo.webp" width="300" alt="Notatene i Min liste i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/innstillinger-demo.webp"><img src="tidligere/2026-11-12/innstillinger-demo.webp" width="300" alt="Innstillinger i demoen, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Toppen av oversikten, Oversikten, Aksjesiden for Brattfjell Energi (BRFE), «Mine notater» på aksjesiden for BRFE, Investorsiden for BRFE, Børsometeret, Min liste, «Din egen liste» i Min liste, «Følg en aksje», Notatene i Min liste, Innstillinger.

Bildene ved 390 px fra samme dag står under [12.11.2026, 390 px](#12112026-390-px).

### 13.11.2026

- 8.27: «Mine notater» i et panel fra en knapp øverst ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-27-mine-notater-i-panel.md)). 8.28: «De 15 mest omsatte» som ferdig liste ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-28-de-15-mest-omsatte.md)).

<a href="tidligere/2026-11-13/oversikten-demo.webp"><img src="tidligere/2026-11-13/oversikten-demo.webp" width="300" alt="Oversikten i demoen, 13.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-13/notatene-brfe-demo.webp"><img src="tidligere/2026-11-13/notatene-brfe-demo.webp" width="300" alt="«Mine notater» på aksjesiden for BRFE i demoen, 13.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-13/din-egen-liste-demo.webp"><img src="tidligere/2026-11-13/din-egen-liste-demo.webp" width="300" alt="«Din egen liste» i Min liste i demoen, 13.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, «Mine notater» på aksjesiden for BRFE, «Din egen liste» i Min liste.

Bildene ved 390 px fra samme dag står under [13.11.2026, 390 px](#13112026-390-px).

### 14.11.2026

- 8.29: «Din egen liste: kom i gang» som på [designtavla](../designen.md), og investorknappen 44 px ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-29-din-egen-liste-kom-i-gang.md)). 3.3k: bildene i rekkefølgen fra knapperaden, mobilbildene i egen mappe, «Versjon 1 er ferdig.» nederst, og nye bilder av notatpanelet og «Vis meg rundt» ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-3-3k-bildene-av-appen-i-readme.md)). Samme dag: 8.30, de ledige rutene i plassstreken med nok kontrast ([8.30](../../_bmad-output/implementation-artifacts/spec-8-30-plassstreken-kontrast.md)), og 2.17, signalet regnet i ettertid ([2.17](../../_bmad-output/implementation-artifacts/spec-2-17-signalet-regnet-i-ettertid.md)).

<a href="tidligere/2026-11-14/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-14/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/notatene-brfe-demo.webp"><img src="tidligere/2026-11-14/notatene-brfe-demo.webp" width="300" alt="«Mine notater» på aksjesiden for BRFE i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="investorsiden-brfe-demo.png"><img src="investorsiden-brfe-demo.png" width="300" alt="Investorsiden for BRFE i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/boersometeret-demo.webp"><img src="tidligere/2026-11-14/boersometeret-demo.webp" width="300" alt="Børsometeret i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/min-liste-demo.webp"><img src="tidligere/2026-11-14/min-liste-demo.webp" width="300" alt="Min liste i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/din-egen-liste-demo.webp"><img src="tidligere/2026-11-14/din-egen-liste-demo.webp" width="300" alt="«Din egen liste» i Min liste i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="folg-en-aksje-demo.png"><img src="folg-en-aksje-demo.png" width="300" alt="«Følg en aksje» i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/notatene-min-liste-demo.webp"><img src="tidligere/2026-11-14/notatene-min-liste-demo.webp" width="300" alt="Notatene i Min liste i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/notatpanelet-demo.webp"><img src="tidligere/2026-11-14/notatpanelet-demo.webp" width="300" alt="Panelet «Mine notater» i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/vis-meg-rundt-demo.webp"><img src="tidligere/2026-11-14/vis-meg-rundt-demo.webp" width="300" alt="«Vis meg rundt», første steg på oversikten i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Aksjesiden for Brattfjell Energi (BRFE), «Mine notater» på aksjesiden for BRFE, Investorsiden for BRFE (står nå), Børsometeret, Min liste, «Din egen liste» i Min liste, «Følg en aksje» (står nå), Notatene i Min liste, Panelet «Mine notater», «Vis meg rundt», første steg på oversikten.

Bildene ved 390 px fra samme dag står under [14.11.2026, 390 px](#14112026-390-px).

### 17.11.2026

- 9.19: grensen for linja under navnet på smal skjerm, og bildene viser rettingene fra 9.18 før brukertest 2 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-9-19-grensen-og-bildene.md)).

<a href="tidligere/2026-11-17/aksjesiden-brfe-demo.webp"><img src="tidligere/2026-11-17/aksjesiden-brfe-demo.webp" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 17.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-17/min-liste-demo.webp"><img src="tidligere/2026-11-17/min-liste-demo.webp" width="300" alt="Min liste i demoen, 17.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="din-egen-liste-demo.png"><img src="din-egen-liste-demo.png" width="300" alt="«Din egen liste» i Min liste i demoen, 17.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="innstillinger-demo.png"><img src="innstillinger-demo.png" width="300" alt="Innstillinger i demoen, 17.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-17/vis-meg-rundt-demo.webp"><img src="tidligere/2026-11-17/vis-meg-rundt-demo.webp" width="300" alt="«Vis meg rundt», første steg på oversikten i demoen, 17.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Aksjesiden for Brattfjell Energi (BRFE), Min liste, «Din egen liste» i Min liste (står nå), Innstillinger (står nå), «Vis meg rundt», første steg på oversikten.

Bildene ved 390 px fra samme dag står under [17.11.2026, 390 px](#17112026-390-px).

### 18.11.2026

- 9.21: to nye bilder, spørsmålet før et notat slettes (HE2) og «Signalet dag for dag» med lenken tilbake (HE14), etter gruppens svar 17.11 kl. 22:18 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-9-21-bildene-av-he2-og-he14.md)).

<a href="signalet-dag-for-dag-demo.png"><img src="signalet-dag-for-dag-demo.png" width="300" alt="«Signalet dag for dag» for BRFE i demoen, 18.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="slett-notatet-demo.png"><img src="slett-notatet-demo.png" width="300" alt="Spørsmålet før et notat slettes i demoen, 18.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: «Signalet dag for dag» for BRFE (står nå), Spørsmålet før et notat slettes (står nå).

### 19.11.2026

- 9.22: «51 børsdager» og ett navn på sletteknappen, etter gruppens svar 18.11 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-9-22-morgensjekken-og-to-rettinger.md)).

<a href="notatene-brfe-demo.png"><img src="notatene-brfe-demo.png" width="300" alt="«Mine notater» på aksjesiden for BRFE i demoen, 19.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="notatene-min-liste-demo.png"><img src="notatene-min-liste-demo.png" width="300" alt="Notatene i Min liste i demoen, 19.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: «Mine notater» på aksjesiden for BRFE (står nå), Notatene i Min liste (står nå).

Bildene ved 390 px fra samme dag står under [19.11.2026, 390 px](#19112026-390-px).

### 22.11.2026

- 9.25: svarene på E1, E2, E4, E5 og E6 i UX-dokumentene, etter gruppens svar 22.11 kl. 18:23 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-9-25-svarene-paa-ux-spoersmaalene.md)).

<a href="min-liste-demo.png"><img src="min-liste-demo.png" width="300" alt="Min liste i demoen, 22.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Min liste (står nå).

Bildene ved 390 px fra samme dag står under [22.11.2026, 390 px](#22112026-390-px).

### 23.11.2026

- 9.26: [skjermene](../skjermene.md), 53 bilder av demoen ordnet etter epic og story ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-9-26-skjermene.md)). Bildene står uendret i `docs/skjermene/` og er ikke kopiert hit.

### 01.12.2026

- 10.16: promptversjon 7, og teksten om én aksje består bare når hver setning er en av formene ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-10-16-teksten-bestaar-bare-med-formene.md)).

<a href="aksjesiden-brfe-demo.png"><img src="aksjesiden-brfe-demo.png" width="300" alt="Aksjesiden for Brattfjell Energi (BRFE) i demoen, 01.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Aksjesiden for Brattfjell Energi (BRFE) (står nå).

Bildene ved 390 px fra samme dag står under [01.12.2026, 390 px](#01122026-390-px).

### 04.12.2026

- 8.32: halvfet skrift og strek forklares i «Slik leser du tabellen», og tabellen i børsometeret merker radene som oversikten, etter gruppens svar 03.12 kl. 22:40 og 04.12 kl. 18:26 ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-8-32-halvfet-og-strek.md)).

<a href="oversikten-topp-demo.png"><img src="oversikten-topp-demo.png" width="300" alt="Toppen av oversikten i demoen, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="oversikten-demo.png"><img src="oversikten-demo.png" width="300" alt="Oversikten i demoen, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="boersometeret-demo.png"><img src="boersometeret-demo.png" width="300" alt="Børsometeret i demoen, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="notatpanelet-demo.png"><img src="notatpanelet-demo.png" width="300" alt="Panelet «Mine notater» i demoen, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="vis-meg-rundt-demo.png"><img src="vis-meg-rundt-demo.png" width="300" alt="«Vis meg rundt», første steg på oversikten i demoen, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Toppen av oversikten (står nå), Oversikten (står nå), Børsometeret (står nå), Panelet «Mine notater» (står nå), «Vis meg rundt», første steg på oversikten (står nå).

Bildene ved 390 px fra samme dag står under [04.12.2026, 390 px](#04122026-390-px).

## Smal skjerm, 390 px

Bildene av appen ved 390 px, slik de ligger i `docs/appen/mobil/` nå og tidligere lå i `docs/appen/`.

### 05.11.2026, 390 px

Endringene står under [05.11.2026](#05112026).

<a href="tidligere/2026-11-05/oversikten-390-demo.webp"><img src="tidligere/2026-11-05/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 05.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-05/boersometeret-390-demo.webp"><img src="tidligere/2026-11-05/boersometeret-390-demo.webp" width="120" alt="Børsometeret i demoen ved 390 px, 05.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Børsometeret.

### 07.11.2026, 390 px

Endringene står under [07.11.2026](#07112026).

<a href="tidligere/2026-11-07/oversikten-390-demo.webp"><img src="tidligere/2026-11-07/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 07.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-07/boersometeret-390-demo.webp"><img src="tidligere/2026-11-07/boersometeret-390-demo.webp" width="120" alt="Børsometeret i demoen ved 390 px, 07.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Børsometeret.

### 08.11.2026, 390 px

Endringene står under [08.11.2026](#08112026).

<a href="tidligere/2026-11-08/oversikten-390-demo.webp"><img src="tidligere/2026-11-08/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 08.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 09.11.2026, 390 px

Endringene står under [09.11.2026](#09112026).

<a href="tidligere/2026-11-09/oversikten-390-demo.webp"><img src="tidligere/2026-11-09/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 09.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-09/boersometeret-390-demo.webp"><img src="tidligere/2026-11-09/boersometeret-390-demo.webp" width="120" alt="Børsometeret i demoen ved 390 px, 09.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Børsometeret.

### 10.11.2026, 390 px

Endringene står under [10.11.2026](#10112026).

<a href="tidligere/2026-11-10/oversikten-390-demo.webp"><img src="tidligere/2026-11-10/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/investorsiden-brfe-390-demo.webp"><img src="tidligere/2026-11-10/investorsiden-brfe-390-demo.webp" width="120" alt="Investorsiden for BRFE i demoen ved 390 px, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-10/boersometeret-390-demo.webp"><img src="tidligere/2026-11-10/boersometeret-390-demo.webp" width="120" alt="Børsometeret i demoen ved 390 px, 10.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Investorsiden for BRFE, Børsometeret.

### 11.11.2026, 390 px

Endringene står under [11.11.2026](#11112026).

<a href="tidligere/2026-11-11/oversikten-390-demo.webp"><img src="tidligere/2026-11-11/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/notatene-brfe-390-demo.webp"><img src="tidligere/2026-11-11/notatene-brfe-390-demo.webp" width="120" alt="«Mine notater» på aksjesiden for BRFE i demoen ved 390 px, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/investorsiden-brfe-390-demo.webp"><img src="tidligere/2026-11-11/investorsiden-brfe-390-demo.webp" width="120" alt="Investorsiden for BRFE i demoen ved 390 px, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/boersometeret-390-demo.webp"><img src="tidligere/2026-11-11/boersometeret-390-demo.webp" width="120" alt="Børsometeret i demoen ved 390 px, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-11/folg-en-aksje-390-demo.webp"><img src="tidligere/2026-11-11/folg-en-aksje-390-demo.webp" width="120" alt="«Følg en aksje» i demoen ved 390 px, 11.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, «Mine notater» på aksjesiden for BRFE, Investorsiden for BRFE, Børsometeret, «Følg en aksje».

### 12.11.2026, 390 px

Endringene står under [12.11.2026](#12112026).

<a href="tidligere/2026-11-12/oversikten-390-demo.webp"><img src="tidligere/2026-11-12/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/notatene-brfe-390-demo.webp"><img src="tidligere/2026-11-12/notatene-brfe-390-demo.webp" width="120" alt="«Mine notater» på aksjesiden for BRFE i demoen ved 390 px, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/investorsiden-brfe-390-demo.webp"><img src="tidligere/2026-11-12/investorsiden-brfe-390-demo.webp" width="120" alt="Investorsiden for BRFE i demoen ved 390 px, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/boersometeret-390-demo.webp"><img src="tidligere/2026-11-12/boersometeret-390-demo.webp" width="120" alt="Børsometeret i demoen ved 390 px, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-12/folg-en-aksje-390-demo.webp"><img src="tidligere/2026-11-12/folg-en-aksje-390-demo.webp" width="120" alt="«Følg en aksje» i demoen ved 390 px, 12.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, «Mine notater» på aksjesiden for BRFE, Investorsiden for BRFE, Børsometeret, «Følg en aksje».

### 13.11.2026, 390 px

Endringene står under [13.11.2026](#13112026).

<a href="tidligere/2026-11-13/oversikten-390-demo.webp"><img src="tidligere/2026-11-13/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 13.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-13/investorsiden-brfe-390-demo.webp"><img src="tidligere/2026-11-13/investorsiden-brfe-390-demo.webp" width="120" alt="Investorsiden for BRFE i demoen ved 390 px, 13.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-13/boersometeret-390-demo.webp"><img src="tidligere/2026-11-13/boersometeret-390-demo.webp" width="120" alt="Børsometeret i demoen ved 390 px, 13.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, Investorsiden for BRFE, Børsometeret.

### 14.11.2026, 390 px

Endringene står under [14.11.2026](#14112026).

<a href="tidligere/2026-11-14/oversikten-390-demo.webp"><img src="tidligere/2026-11-14/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-14/notatene-brfe-390-demo.webp"><img src="tidligere/2026-11-14/notatene-brfe-390-demo.webp" width="120" alt="«Mine notater» på aksjesiden for BRFE i demoen ved 390 px, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="mobil/investorsiden-brfe-390-demo.png"><img src="mobil/investorsiden-brfe-390-demo.png" width="120" alt="Investorsiden for BRFE i demoen ved 390 px, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="mobil/folg-en-aksje-390-demo.png"><img src="mobil/folg-en-aksje-390-demo.png" width="120" alt="«Følg en aksje» i demoen ved 390 px, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten, «Mine notater» på aksjesiden for BRFE, Investorsiden for BRFE (står nå), «Følg en aksje» (står nå).

### 17.11.2026, 390 px

Endringene står under [17.11.2026](#17112026).

<a href="tidligere/2026-11-17/oversikten-390-demo.webp"><img src="tidligere/2026-11-17/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 17.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 19.11.2026, 390 px

Endringene står under [19.11.2026](#19112026).

<a href="tidligere/2026-11-19/notatene-brfe-390-demo.webp"><img src="tidligere/2026-11-19/notatene-brfe-390-demo.webp" width="120" alt="«Mine notater» på aksjesiden for BRFE i demoen ved 390 px, 19.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: «Mine notater» på aksjesiden for BRFE.

### 22.11.2026, 390 px

Endringene står under [22.11.2026](#22112026).

<a href="tidligere/2026-11-22/oversikten-390-demo.webp"><img src="tidligere/2026-11-22/oversikten-390-demo.webp" width="120" alt="Oversikten i demoen ved 390 px, 22.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten.

### 01.12.2026, 390 px

Endringene står under [01.12.2026](#01122026).

<a href="mobil/notatene-brfe-390-demo.png"><img src="mobil/notatene-brfe-390-demo.png" width="120" alt="«Mine notater» på aksjesiden for BRFE i demoen ved 390 px, 01.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: «Mine notater» på aksjesiden for BRFE (står nå).

### 04.12.2026, 390 px

Endringene står under [04.12.2026](#04122026).

<a href="mobil/oversikten-390-demo.png"><img src="mobil/oversikten-390-demo.png" width="120" alt="Oversikten i demoen ved 390 px, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="mobil/boersometeret-390-demo.png"><img src="mobil/boersometeret-390-demo.png" width="120" alt="Børsometeret i demoen ved 390 px, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: Oversikten (står nå), Børsometeret (står nå).

## Omvisningen

- **«Vis meg rundt», 10.11.2026:** knappen på seks sider, med høyst 7 steg per side og tekstene fra endringsforslaget på [designtavla](../designen.md) 13.10 ([spesifikasjonen for 8.9](../../_bmad-output/implementation-artifacts/spec-8-9-vis-meg-rundt.md)).
- **«Spill av omvisningen», 11.11.2026:** hele omvisningen gjennom sidene, ett steg om gangen, 21 steg i demoen da den ble bygget ([spesifikasjonen for 8.25](../../_bmad-output/implementation-artifacts/spec-8-25-spill-av-omvisningen.md)). Fra 12.11 viser «Vis meg rundt» siden du står på, og begge knappene står øverst ([spesifikasjonen for 8.26](../../_bmad-output/implementation-artifacts/spec-8-26-vis-meg-rundt-spiller-av-siden.md)). 07.12 hadde omvisningen 26 steg ([refleksjonsloggen](../reflection-log.md)).
- **«Omvisning», 29 steg, 09.12.2026:** én knapp i stedet for to, og omvisningen starter av seg selv første gang oversikten åpnes. Gruppen gikk gjennom forslaget steg for steg 07.12 og kortet det fra 33 til 29 steg i demoen og fra 32 til 28 i den ekte versjonen ([spesifikasjonen for 8.37c](../../_bmad-output/implementation-artifacts/spec-8-37c-omvisningen.md), [refleksjonsloggen](../reflection-log.md)). Git har ingen bilder av omvisningen med 29 steg; `vis-meg-rundt-demo.png` viser fortsatt omvisningen fra 8.26 ([bildene](bilder.md)).
- **Det brukertestene førte til:** [brukertest 2](../brukertest.md#brukertest-2) 05.12 ga funnene U135–U140 i [UX-loggen](../ux-logg.md). 8.37c tok U135, U136 og U139, mens U137 (starten sier ikke hva appen gjør) og U138 (den lengste omvisningen tar mer enn 5 minutter) står til gruppen har valgt. [Brukertest 3](../brukertest.md#brukertest-3) er ikke tatt ennå.

<a href="tidligere/2026-11-14/vis-meg-rundt-demo.webp"><img src="tidligere/2026-11-14/vis-meg-rundt-demo.webp" width="300" alt="«Vis meg rundt», steg 1 av 7 på oversikten i demoen, 14.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="tidligere/2026-11-17/vis-meg-rundt-demo.webp"><img src="tidligere/2026-11-17/vis-meg-rundt-demo.webp" width="300" alt="«Vis meg rundt», steg 1 av 7 på oversikten i demoen, 17.11.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>
<a href="vis-meg-rundt-demo.png"><img src="vis-meg-rundt-demo.png" width="300" alt="«Vis meg rundt», første steg på oversikten i demoen, 04.12.2026, med oppdiktede selskaper og kurser («Eksempeltall»), ikke data fra Oslo Børs"></a>

Bildene, fra venstre: «Vis meg rundt» 14.11, 17.11 og 04.12 (står nå). Skjermene har også [«Spill av omvisningen»](../skjermene/8-25-spill-av-omvisningen.png), [«Vis meg rundt» på aksjesiden](../skjermene/8-26-vis-meg-rundt-aksjesiden.png) og [steget om notatene](../skjermene/9-25-omvisningen-notater.png), fra 23.11.

**Del 1 og del 2 (plassholder):** bilder av hvert steg i del 1 og del 2 av omvisningen tas etter at 8.48 er flettet, og føres her.

## Etter 8.48 (plassholder)

Nye bilder av demoen tas etter at 8.48 er flettet: toppbildet til README-en (aksjesiden, «Hva signalet sier»), bildene i `docs/appen/` og `docs/appen/mobil/`, og skjermene som er utdatert. Bildene som står nå, flyttes da til `tidligere/` med datoen de ble tatt, og føres her.

[Til bildene av appen](bilder.md)
