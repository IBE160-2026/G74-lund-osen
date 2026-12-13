---
title: "Ordlista"
status: aktiv
created: 2026-12-10
updated: 2026-12-12T17:25
---

# Ordlista

Ordene appen, hjelpen bak «?», boksene «Slik leser du …», omvisningen og
`docs/hjelp.md` bruker, hva de betyr, merket de har i appen, og ordene som ikke
brukes om det samme. Laget i story 8.42 etter gruppens svar 10.12 kl. 20:05
(spørsmål 1 i `spec-8-42-dag-for-dag-og-ordlista.md`). Fila er levende som
`docs/hjelp.md`: teksten rettes der den står, og historikken ligger i git.

«Ikke bruk» gjelder appens tekster, hjelpen, omvisningen og appens deler av
`docs/hjelp.md`, fra «Demoen». Det gjelder ikke KI-formene og prompten, som har
egne avtrykk, og ikke installasjonen, som beskriver Windows og macOS («Klikk
«Mer informasjon»»). `tests/test_ordlista_8_42.py` leser kolonnen «Ikke bruk»
her, så et nytt ord i kolonnen gir en ny sjekk. Et ord med «om …» etter seg
gjelder bare i den sammenhengen, og testen sjekker det i setningen det står i
(«Unntakene»).

## Ordene som brukes overalt

| Ordet | Betyr | Merket | Ikke bruk |
|---|---|---|---|
| Trend (T) | kursen mot snittet de siste 50 børsdagene | brikken T +1, T 0, T -1 | «sjekk 1», «MA50» |
| Bevegelse (B) | dagens endring mot hvor mye aksjen vanligvis svinger | brikken B | «sjekk 2», «standardavvik» |
| Interesse (I) | volumet mot det vanlige | brikken I | «sjekk 3», «median», «medianen», «medianvolumet», «fortegnet» |
| Positiv | alle sjekkene som slo ut, ga +1 | ↑ Positiv | «opp» om retningen |
| Negativ | alle sjekkene som slo ut, ga -1 | ↓ Negativ | «ned» om retningen |
| Blandet | noen ga +1 og noen -1 | ↔ Blandet | «hver sin vei», «spriker» |
| Ingen | ingen av sjekkene slo ut, styrken er 0 | – Ingen | «uten retning» |
| Ukjent | ingen vurdering for dagen; grunnen står under | – Ukjent | «femte retning» |
| signalstyrke | hvor mange av de 3 sjekkene som slo ut, 0–3 | pillen «3 av 3», «2 av 3»; «1 av 3» som tekst | «hvor kraftig», «summen av tallene» |
| slo ut | ga +1 eller -1 | +1, -1 | |
| Skilte seg ut | signalstyrke 2 eller mer | gul strek i tabellen | |
| gul (strek, ring, ramme, symbol) | 3 av 3; lys gul strek ved 2 av 3 i tabellen | | «oransje» om 3 av 3 |
| «i ettertid» | signalet for dagen ble regnet ut senere fra kursene, ikke samme kveld; ingen KI-tekst | merket «i ettertid», stiplet ramme | |
| ikke vurdert | en børsdag uten lagret vurdering | «– ikke vurdert» | |
| Min liste | aksjene med gul stjerne | ★ | |
| Dine egne aksjer | aksjene du har lagt til selv, opptil 18 i alt | «Egen» | |
| Utenfor målingen | omsettes for under 32 MNOK om dagen, eller ikke målt; «Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.» | grått merke | «mindre sikkert», «Signalet er målt på» |
| Over 32 MNOK, 10–32 MNOK, Under 10 MNOK | nivåene i filteret på «Følg en aksje»: bare hvor mye aksjen omsettes, ikke hvor sikkert signalet er; under 32 MNOK får aksjen merket «Utenfor målingen» i begge nivåene | brikkene under «Målt omsetning» | «høy» om nivåene, «middels» om nivåene, «lav» om nivåene, «sikker» om nivåene, «pålitelig» om nivåene, «stole på» om nivåene |
| teller like mye | uten vekt i en sum eller et snitt | | «uten vekt», «uten vekting» |
| det vanlige | medianen eller de vanlige svingningene, i appens tekster; tallene står i `docs/hjelp.md`; «vanlig omsetning» på «Følg en aksje» | | «median», «medianen» |
| Trykk | å velge en lenke, knapp eller dag | | «Klikk» |
| Vis dagen | knappen ved datofeltet | | «Velg dag» |
| siste børsdag | siste dag med kurser i dataene | | «i går» om noe annet enn knappen, «siste børsdag» om rammen, ringen eller streken |
| hovedindeksen | OSEBX, i demoen DEMIX | stiplet linje | |
| kildelinja | den grå linja under overskriften, lik på alle sidene: «Oslo Børs · torsdag 10.12 · 18 aksjer», med ukedag; i demoen står «Demo Børs» i stedet for «Oslo Børs»; aksjesiden har bare dagen, og Børsometer «… i 9 bransjer» etter antallet | | |
| Kurs (justert) | navnet på kurslinja i grafen: kursen EODHD har regnet om bakover, justert for utbytte og splitt, fordi appen ikke kan skille dem | den tykke linja | «Kurs (justert for utbytte)» |
| Slett linja | knappen ved en linje i notatkortet: tar bort bare den linja, ikke kortet | knappen «Slett linja» | |
| Angre | knappen i kvitteringen etter «Slett linja»: setter linja tilbake med samme dag og tekst, så lenge appen ikke er startet på nytt | knappen «Angre» | |

## Unntakene

- **Tallene i `docs/hjelp.md`.** «Hva er båndet og søylene i kursgrafen?» sier
  hvordan det vanlige regnes, med standardavviket og medianen, fordi tallene
  står der og ikke i appen (spørsmål 19). Der, og bare i det avsnittet, er
  «standardavvik», «median», «medianen» og «medianvolumet» lov.
- **KI-formen i `docs/hjelp.md`.** Avsnittet om KI-teksten sier «positivt,
  negativt, blandet og uten retning», fordi det beskriver KI-formen, som ikke
  endres (O44 i spesifikasjonen for 8.42). På sidene er «uten retning» lov bare
  i KI-oppsettet, av samme grunn.
- **Ingen venter på gruppen.** Omvisningen, «Følg en aksje» og kortene for
  sjekkene på aksjesiden er rettet etter lista (spørsmål 25 og 26 i
  spesifikasjonen for 8.42, gruppens svar 11.12 kl. 11:20). Teksten i kortene
  går ikke inn i KI-grunnlaget eller kontrollen, så den er ikke et kjent avvik.
- **Ord med «om …».** Vakten sjekker dem i setningen de står i: «opp» og «ned»
  i en setning om retningen, «oransje» i en setning om 3 av 3, og «i går»
  overalt utenom knappen «I går» (spørsmål 42, svaret 12.12 kl. 00:45).
