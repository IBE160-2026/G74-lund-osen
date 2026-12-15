---
title: 'Story 8.52: knappene i månedsvalget står stille'
type: 'bugfix'
created: '2026-12-15'
updated: '2026-12-15T10:09'
status: 'done'
route: 'dispatch'
baseline_commit: '50b12018'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-15.md'
  - '{project-root}/src/static/stil.css'
  - '{project-root}/src/templates/aksje.html'
---

Skrevet 15.12 kl. 09:02 (`date`) på grenen `story-8-52-maanedsknappene`, som står på
`50b12018` (`origin/main`), i worktreen `G74-lund-osen-8-52`. Storyen kommer fra
gruppens svar 15.12 kl. 08:52 og rettelsen kl. 08:55 i `docs/ai-prompts/2026-12-15.md`.
Fristen er kl. 10:15: er PR-en ikke flettet med grønn CI da, blir den stående åpen,
og hoppingen føres som videre arbeid (steg 4). Ingen migrasjon, ingen API-kall, og
basen er ikke lest.

## Storyen

Som **bruker som blar i «Signalet dag for dag»** vil jeg at knappene i månedsvalget
står på samme sted fra måned til måned, så jeg kan klikke videre uten å flytte musa.

## Feilen

Pilene og måneden fikk bredden fra teksten. «‹ april 2026» er smalere enn
«‹ august 2026», så måneden og pilen til høyre flyttet seg når man bladde. Målt i
Edge før rettingen: pilen til venstre var fra 106,5 til 116,4 px bred i april til
september.

Stor forbokstav i den valgte måneden («August 2026») er ikke en feil. Den er en
overskrift (`historikk.tittel|capitalize` i `src/templates/aksje.html`), og den
delen er tatt ut av punktet i `issues.md` (rettelsen kl. 08:55).

## Rettingen

Bare `src/static/stil.css`, og ingen tekst er endret. `.maanedspiler a.pil` har fast
bredde 10,5em, og `.maanedspiler .maaned` har 10em. Begge er sentrert og brytes
ikke inne i knappen. Bredden rommer det lengste navnet med 16 px skrift, målt i
Edge: «‹ september 2026» er 159 px og «September 2026» 149 px, med padding.
Månedsvalget er fortsatt flex med `flex-wrap: wrap`, som `test_funnene_8_2b`
krever. Ved 390 px brytes det over to linjer, likt i alle månedene.

## Akseptkriteriene

1. I april til september står hver av de tre knappene på samme sted og har samme
   bredde og høyde, ved 390 og 1280 px, i demoen og i den ekte versjonen.
2. Ingen tekst i knappene kuttes.
3. Tekstene er de samme, og den valgte måneden har fortsatt stor forbokstav.
4. Testene for 8.42 (`test_maanedslinja_8_42_nettleser.py`) og 8.2b
   (`test_funnene_8_2b.py`) går fortsatt.

## Testene

`tests/test_maanedsknappene_8_52.py` (`b1c5dc80`) måler knappene i Edge eller Chrome
uten hode, med fremgangsmåten fra `test_hjelpefeltet.py` (AD-8). Testbasene ligger
i tmp_path (regel 22). Testen feilet på koden før rettingen i alle fire
kombinasjonene (demo og ekte, 390 og 1280 px), fordi bredden på «‹ forrige»
varierte. Toppen måles fra månedsvalget, fordi høyden over det varierer med
innholdet i måneden.

## Gjennomgangen 15.12

Én agent på Opus tok de fire rollene etter hverandre, bare med lesing, på
`83f22686`: blind leser (BL), grensetilfeller (ECH), testhull (TH) og akseptkriteriene
(AKF). Agenten oppsummerte med «4 middels og 4 lave», men gradene den satte på hvert
funn, gir 5 middels og 3 lave. Tabellen følger gradene på funnene (regel 12).

| Id | Grad | Funnet | Utfall |
|---|---|---|---|
| BL1 | middels | `width` med `nowrap` lar teksten renne over naboen med mer tekstavstand (WCAG 1.4.12) eller reserveskrift | rettet: `min-width`, og testen med mer tekstavstand |
| BL2 | lav | svarene kl. 08:52 og 08:55 sto ikke i dagsfila på grenen | rettet: ført i #241, flettet kl. 09:12 |
| ECH1 | middels | i første måned mangler «‹», så måneden og «›» hoppet 10,5em til venstre | rettet: måneden holder plassen (`margin-left: 10.5em` når den står først), og 44 px høy, så den står i samme høyde alene på linja ved 390 px |
| ECH2 | lav | ved 390 px står «›» alene under «‹» | står: oppsettet er likt i alle månedene, og en ny rekkefølge på smal skjerm er en designendring utenfor storyen. Talt som avvist |
| TH1 | middels | testen hoppet over første og siste måned, og det bredeste navnet («‹ september 2026» i oktober) ble aldri målt | rettet: januar, mars og oktober er med, og delene finnes etter rolle |
| TH2 | middels | testen målte boksene, ikke pilsymbolene brukeren ser | rettet: symbolene måles med `Range` |
| TH3 | lav | at tekst ikke kuttes, ble bare prøvd med vanlig tekstavstand | rettet: `test_ingen_knapp_dekker_naboen_med_mer_tekstavstand` |
| AKF1 | middels | knappene har ingen kant, så «‹» og «›» flyttet seg med halve forskjellen i bredde | rettet: «‹» står ytterst til venstre og «›» ytterst til høyre i knappen |

Etter rettingene feilet testen først én gang til: i januar ved 390 px sto måneden
12 px høyere enn i de andre månedene, fordi linja ikke hadde noen pil. Det er rettet
med `min-height: 44px` på måneden.

## Rettingen for 320 px, lest mot de fire rollene

CI 49499370037 på `3c8e4680` feilet i `test_investorsidene_demo.py::test_boblen_paa_aksjesiden_ved_smal_skjerm[320]`
og `test_kom_i_gang_8_29.py::test_knappen_44_px_ogsaa_naar_teksten_brytes[320-True-ekte]`:
siden rullet sidelengs ved 320 px. Årsaken var ECH1-rettingen. På en aksje med bare én
måned mangler «‹», og margen og måneden (10,5em + 10em = 328 px) er bredere enn de 288 px
siden har. `a4ec4edf` gir margen bare fra 380 px (`@media (min-width: 380px)`). Ved 380 px
er det 348 px plass, og månedsvalget trenger 330 px med kanten. Rettingen kom etter
gjennomgangen og er lest i vinduet 15.12 kl. 10:09, etter gruppens svar kl. 10:09:

- **BL:** riktig for 16 px skrift. Grensen står i px og margen i em, så med større
  skrift enn 16 px kan margen rulle ved 380–420 px. Lav, står.
- **ECH:** under 380 px holder måneden ikke plassen når «‹» mangler. I de første
  månedene står måneden og «›» da annerledes enn i de andre, så ECH1 gjelder bare fra
  380 px. Månedsnavnets lengde flytter fortsatt ingenting ved noen bredde, fordi
  bredden er fast. Lav, ført som videre arbeid i `issues.md`.
- **TH:** testen for 8.52 måler 390 og 1280 px, og 320 px dekkes av de to testene som
  feilet. Ingen ny test trengs.
- **AKF:** kravet, at knappene ikke flytter seg med lengden på månedsnavnet, holder ved
  alle bredder. At «‹» mangler i første måned, er ikke en lengde på et navn.
