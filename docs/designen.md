---
title: "Historien om designen"
status: aktiv
created: 2026-12-03
updated: 2026-12-14T01:47
---

# Historien om designen

Siden viser i rekkefølge hva KI foreslo for designen i OSE Signal, og hva gruppen valgte, endret eller avviste. Hver linje under «Fra forslag til app» sier bare det fila den lenker til, sier. I filene heter KI «rådet»: «rådet» er KI-assistenten i Claude-appen.

Designforslaget er en tavle, «OSE Signal – designforslag», som rådet tegnet etter gruppens bestilling. Tavla ble laget 29.09 og endret til 13.10. De senere lagringene, 22.10 og 08.11, har ingen nye avgjørelser på tavla. Tavla ligger i Claude og ikke i repoet. Gruppen valgte og endret gjennom svarene sine, som står med dato i filene under.

Kilden for avsnittet over og det under er gruppens svar 03.12.2026 kl. 21:30 og 21:46, med tilleggene: [dagsfila 03.12](ai-prompts/2026-12-03.md). Svaret sier at den nyeste lappen på tavla er gruppens ønske 13.10 kl. 22:48, som står i [dagsfila 13.10](ai-prompts/2026-10-13.md), og viser til [utdraget fra tavla 08.11](../_bmad-output/planning-artifacts/designutdrag-2026-11-08.md). Filene sier ellers ikke hvem som tegnet tavla.

Designarbeidet sluttet ikke 13.10. Det fortsatte med skissene 06.11, som rådet tegnet på en egen tavle, den heuristiske evalueringen 17.11, UX-spesifikasjonen 22.11 og rettingene i appen gjennom storyene. Repoet har utdragene rådet laget fra tavla, reglene gruppen avgjorde, skissene og bildene av appen.

## Fra forslag til app

- **01.10.2026:** designtavla hadde tre forslag til skrift. Gruppen valgte IBM Plex Sans til tekst og tall og Newsreader til overskrifter, og valgte bort de to andre, med grunnen skrevet ned: [designreglene, §1](../_bmad-output/planning-artifacts/designregler.md).
- **12.10.2026:** gruppen så at hjelpen bak «?» ikke var lik designforslaget, og at teksten i forslaget ikke var helt kontrollert mot koden. Tavla lå utenfor repoet, så verken byggingen eller testene hadde sett den, og det ble startet en samleliste til én samlet endring: [refleksjonsloggen, innlegget 12.10.2026](reflection-log.md).
- **13.10.2026:** rådet leste fargene, skriften og oppsettet ut av tavla, og førte elleve avvik planen måtte avgjøre, i §13: [utdraget fra tavla 13.10](../_bmad-output/planning-artifacts/designutdrag-2026-10-13.md). Gruppen godkjente planen kl. 23:39, blant annet med en mørkere farge på snittet i grafen og på det grå feltet i sjekkortene enn tavla hadde. Regelen ble at der tavla ikke holder WCAG, eller strider mot §3 og §4 i reglene, går reglene foran tavla: [designreglene, §5](../_bmad-output/planning-artifacts/designregler.md) og [spesifikasjonen for 8.0d](../_bmad-output/implementation-artifacts/spec-8-0d-utseendet-fra-designforslaget.md).
- **04.11.2026:** gruppen avgjorde at tre avvik fra tavla står som bygget: kolonneraden, linjene i kursgrafen og at KI-bryteren ikke står i stripa. De står under «Avgjort å stå»: [DESIGN.md](../_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/DESIGN.md).
- **06.11.2026:** etter at gruppen hadde gått gjennom appen, laget rådet fem skisser i chatten, av aksjesiden, børsometeret og investorsiden i demoen. Gruppen svarte punkt for punkt samme kveld, og fila skiller gruppens svar, gruppens ønsker og forslagene fra rådet. Skissene ble bygget 07.11: [skissene 06.11](skisser/2026-11-06/LESMEG.md).
- **22.11.2026:** UX-spesifikasjonen ble laget fra det som er bygget, med tretten spørsmål der kildene var uenige eller tause. Gruppen svarte kl. 18:23: appen gjelder, klikkflatene under 44 px står som et avvik til etter brukertest 2, og mørk modus er ikke i v1: [DESIGN.md](../_bmad-output/planning-artifacts/ux-designs/ux-G74-lund-osen-2026-11-22/DESIGN.md), «Åpne spørsmål til gruppen».

*Lagt til 2026-12-04 (story 8.32):* gruppen svarte 03.12.2026 kl. 22:40, etter at rådet anbefalte det, at halvfet skrift og strek forklares i «Slik leser du tabellen», og at tabellen i børsometeret merker radene som tabellen på oversikten: [designreglene, §3](../_bmad-output/planning-artifacts/designregler.md).

## Mer

- Det som er sett om brukeropplevelsen, og hva som ble gjort med det: [UX-loggen](ux-logg.md).
- Demoen gått gjennom mot de ti heuristikkene 17.11.2026, med funn og forslag før brukertest 2: [den heuristiske evalueringen](heuristisk-evaluering.md).
- Appen slik den er bygget, story for story, med bilder fra demoen: [skjermene](skjermene.md).
- Bilder av tavla fra oktober ligger ikke i repoet.
- *Lagt til 2026-12-14 (gruppens svar kl. 01:25):* bildene av appen fra 16.10.2026 til nå, dato for dato, med hva som ble endret og hvorfor: [historikken til bildene](appen/historikk.md).
