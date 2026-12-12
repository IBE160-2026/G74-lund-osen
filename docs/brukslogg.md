---
title: "Brukslogga"
status: aktiv
created: 2026-11-03
updated: 2026-12-11T19:27
---

# Brukslogga

Lista viser hvilke dager gruppen brukte appen, hva vi gjorde i den, og feilene vi så. Den er grunnlaget for to av suksessmålene i §7 i [PRD-en](../_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/prd.md): «Adopsjon», minst 4 av 5 børsdager, og «Fortsatt bruk», minst tre dager i uka de to siste ukene, loggført.

Laget 03.11 etter gruppens svar 02.11 kl. 22:15 (D, under spørsmålene i [gjennomgangen før fristen](../_bmad-output/planning-artifacts/prds/prd-G74-lund-osen-2026-09-20/gjennomganger/gjennomgang-2026-11-02-foer-fristen.md)). Logga starter 4.11. Bruken før 4.11 ble ikke logget, og regnes ikke som loggført. Jobbens logger i `data/` er hentingen, ikke bruk.

## Slik føres en linje

Én linje for hver dag gruppen bruker appen, nederst i tabellen. Ingen linje fjernes, og en feil rettes med en ny linje.

- **Dato:** dagen appen ble brukt, som `ÅÅÅÅ-MM-DD`.
- **Hvem:** den av oss som brukte appen, eller «gruppen» når vi brukte den sammen.
- **Hva vi gjorde i appen:** sidene og valgene vi brukte, for eksempel oversikten, en aksjeside, Min liste, børsometeret eller «Velg dag», og om det var den ekte versjonen eller demoen.
- **Feil vi så:** det som ikke virket eller så feil ut, eller «ingen». En feil føres også som et åpent punkt i `issues.md` under `.logs/` for den som førte linja.

Ingen kurser, volumer eller annet innhold fra kildene for en bestemt dag (regel 16 i `CLAUDE.md`).

| Dato | Hvem | Hva vi gjorde i appen | Feil vi så |
|---|---|---|---|
| 2026-11-04 | Marian Osen | Børsometeret og sjekkortene på en aksjeside i demoen, med skjermbilder kl. 10:00. | Liten tekst i rutene og under kartet, ingen ramme rundt bransjene, styrken uten ring og bare i noen ruter, «?» for periodene etter knappene, og «?» ved «Ga» og «Målt mot» bare i det første sjekkortet. Rettet samme dag i PR #109 og #110. |

*Lagt til 2026-11-15 (gruppens svar 15.11 kl. 05:20, spørsmål 9 i `spec-9-13-dokumentrunden-etter-v1-1.md`, rådet anbefalte det):* ingen linje er ført fra 05.11 til 14.11, så de dagene regnes ikke som loggført (status for SM-2 og SM-5 i §7 i PRD-en). Logga føres igjen fra 15.11, med én linje for hver dag gruppen bruker appen, i tabellen over.

*Lagt til 2026-12-10 (gruppens egne ord 10.12 kl. 13:00, punkt 1 i PRD-sjekken):* bruken 05.–10.12 er ført 10.12, i ettertid, etter gruppens egne ord: «har brukt appen ekte fra lør 5/12 og hver dag fremover, i hovedsak omvisningen, spørsmål, språket og at klikking fra sted til sted fungerer. testet både ekte og demo». «Feil vi så» har bare gruppens egne funn i appen som står i dagsfilene, med lenke. Ingen linje er ført for 15.11–04.12. Gruppen gir nye linjer hver dag fram til 14.12.

*Lagt til 2026-12-10 (Marians egne ord 10.12 kl. 13:39, med skrivefeilene rettet og samme mening):* Marian Osen, 05.–10.12: «Ja, har også brukt den for å sjekke aksjer og fulgt med, og brukt infoen i mitt daglige liv til å ta vurderinger på aksjer. Har gjort at jeg har fått øynene opp, lagt til og fjernet notater og sett om noe har endret seg. Skal også prøve å lage Min liste, men venter til jeg har fått gått igjennom punktene. Så brukt den slik som jeg tenkte og ønsket at en skulle gjøre.»

| Dato | Hvem | Hva vi gjorde i appen | Feil vi så |
|---|---|---|---|
| 2026-12-05 | Gruppen | «har brukt appen ekte fra lør 5/12 og hver dag fremover, i hovedsak omvisningen, spørsmål, språket og at klikking fra sted til sted fungerer. testet både ekte og demo» | Brukertest 2 med én ny person, i [`docs/brukertest.md`](brukertest.md), og: «De 15 mest omsatte» byttet sju aksjer med ett trykk, også egne aksjer med notat, uten at testpersonen forsto det ([dagsfila 05.12](ai-prompts/2026-12-05.md), kl. 20:09). Gruppens funn 05.12 kl. 13:56, 15:03 og 15:28, ført i [dagsfila 06.12](ai-prompts/2026-12-06.md) kl. 22:14–22:16: navnet til en aksje som venter, har ingen lenke, og /aksje/&lt;symbol&gt; svarer 404; overskriften på oversikten teller med aksjene som venter på henting; «Alle» og «Min liste» hopper over tabellen til #aksjene. |
| 2026-12-06 | Gruppen | «har brukt appen ekte fra lør 5/12 og hver dag fremover, i hovedsak omvisningen, spørsmål, språket og at klikking fra sted til sted fungerer. testet både ekte og demo» | I den ekte versjonen kl. 13:36 og 18:01: alle tre egne aksjer har to ulike bransjer, én i tabellen «Aksjene» og en annen i «Dine egne aksjer» og «Følg flere aksjer» ([dagsfila 06.12](ai-prompts/2026-12-06.md), kl. 18:01). |
| 2026-12-07 | Gruppen | «har brukt appen ekte fra lør 5/12 og hver dag fremover, i hovedsak omvisningen, spørsmål, språket og at klikking fra sted til sted fungerer. testet både ekte og demo» | Fra [dagsfila 07.12](ai-prompts/2026-12-07.md): Børsometeret sier «15 aksjer i 8 bransjer», mens appen følger 16 (kl. 00:47); forklaringene sier at radene som skilte seg ut har halvfet skrift, men alle selskapsnavnene er halvfete (kl. 10:53); kolonneoverskriftene står i ulik høyde (kl. 11:14); i kursgrafen var T, B og I vanskelige å finne, og båndet nesten usynlig (kl. 11:41); avsnittet om de siste 20 børsdagene i «Signalet forklart» er tungt å lese (kl. 16:16, steg 17 i omvisningen). README-prøven på en ny Windows-bruker (kl. 21:38): vanskelig å forstå at nøkkelen skulle kopieres fra eodhd.com og limes inn i vinduet; «Hent Gemma» feilet første gang; KI-delen viste «Slik slår du den på» selv om Gemma var klar. |
| 2026-12-08 | Gruppen | «har brukt appen ekte fra lør 5/12 og hver dag fremover, i hovedsak omvisningen, spørsmål, språket og at klikking fra sted til sted fungerer. testet både ekte og demo» | – |
| 2026-12-09 | Gruppen | «har brukt appen ekte fra lør 5/12 og hver dag fremover, i hovedsak omvisningen, spørsmål, språket og at klikking fra sted til sted fungerer. testet både ekte og demo» | Fra [dagsfila 09.12](ai-prompts/2026-12-09.md): steg 6 i omvisningen står på oversikten, der rutene i Børsometeret ikke vises (kl. 19:32), og gruppens gjennomgang av omvisningen i den ekte versjonen kl. 19:50–20:30 (tillegg 2 til 8.38). |
| 2026-12-10 | Gruppen | «har brukt appen ekte fra lør 5/12 og hver dag fremover, i hovedsak omvisningen, spørsmål, språket og at klikking fra sted til sted fungerer. testet både ekte og demo» | – |
| 2026-12-11 | Marian Osen | «har også testet ekte versjonen i dag og kommet med justeringer, jo mer man ser jo mer kritisk blir man. så hele uken har jeg testet.» | Gruppens funn i den ekte versjonen kl. 17:29–19:04, ført i [dagsfila 11.12](ai-prompts/2026-12-11.md) og tatt med i 8.42 og 8.44. |
