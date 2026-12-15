---
title: 'Story 8.52: knappene i månedsvalget står stille'
type: 'bugfix'
created: '2026-12-15'
updated: '2026-12-15T09:02'
status: 'in-review'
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
