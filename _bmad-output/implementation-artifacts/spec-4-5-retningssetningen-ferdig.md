---
title: 'Story 4.5: appen skriver setningene om dem som skilte seg ut, hovedindeksen og «bedre enn indeksen» ferdige, dag-6'
type: 'feature'
created: '2026-12-23'
updated: '2026-12-27T19:27'
status: 'review'
route: 'dispatch'
baseline_commit: '46b65544'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/docs/ai-prompts/2026-12-23.md'
  - '{project-root}/src/ki_dagen.py'
  - '{project-root}/src/ki_eksempel.py'
  - '{project-root}/src/ki_oppsett.py'
  - '{project-root}/src/ki_visning.py'
  - '{project-root}/tests/test_ki_dagen.py'
  - '{project-root}/tests/test_ki_oppsettet_8_38.py'
---

Skrevet 23.12 kl. 13:15 (`date`) på grenen `story-4-5-retningssetningen-ferdig` i worktreen
`G74-lund-osen-4-5`, som står på `46b65544` (`origin/main`). Storyen kommer fra
gruppens svar 23.12 kl. 13:10 på undersøkelsen av KI-teksten for 22.12 (meldingen kl.
12:40, begge i `docs/ai-prompts/2026-12-23.md` i worktreen 2-28b). Gruppen valgte forslag
1. Bare spesifikasjon: ingen kode, ingen KI-kjøring og ingen push. Basen er ikke lest i
denne økta etter svaret. Tallene under er fra undersøkelsen kl. 12:40, der basen ble lest
med `mode=ro` og sha256 var den samme før og etter.

**Nummeret:** 4.5, i Epic 4 som 4.4 (gruppens svar 23.12, spørsmål 1). Spesifikasjonen
ble først skrevet som 10.20 (`4b16d57b`), og worktreen, grenen og fila har fått nytt navn.

**Oppdatert 23.12 kl. 13:18** etter gruppens svar på spørsmål 1–9 (lista nederst).
Testene skrives først når gruppen sier fra, og prøven med Gemma venter på gruppens ja.

## Storyen

Som **bruker som leser «Børsdagen kort fortalt»** vil jeg få KI-teksten når tallene i
den er riktige, i stedet for reserveteksten. Og som **gruppen** vil vi at modellen ikke
skal velge hvilke retninger som tas med, fordi appen alt vet det.

## Bakgrunnen, slått opp 23.12

Linjenumrene gjelder `46b65544`.

- **Hva som stoppet 22.12:** `ki_logg` har raden for dagen 22.12 med dag-5, gemma4:e4b,
  seed 42 og temperatur 0. Grunnen er `1: «0 negativ», en retning uten aksjer tas ikke med`.
  Grunnlaget har `skilte_seg_ut_negativ: 0`, så tallet var riktig. Med «0 negativ og»
  tatt ut besto teksten uten grunner. Reserveteksten besto og vises.
- **Regelen:** `kontroller_dagen` i `src/ki_dagen.py` 544–551, fra story 8.54 b
  (`1ca41a82`, gruppens svar 20.12 kl. 21:57). Den kom på main 21.12 kl. 20:20 (#256).
  Kveldshentingen 21.12 kjørte `515c0be4` uten regelen, og 22.12 `46b65544` med den
  (`data/logg/kveldshenting-2026-12-2{1,2}.log`).
- **Prompten:** formen i `REGLER_DAGEN` (linje 127) viser alle tre retningene:
  «‹skilte_seg_ut› skilte seg ut: ‹skilte_seg_ut_positiv› med positiv retning,
  ‹skilte_seg_ut_negativ› negativ og ‹skilte_seg_ut_blandet› blandet.» Unntaket står bare
  som tekst etter formen: «Ta bare med retningene som har minst én aksje.»
- **Hvor ofte:** blant de 20 siste dagtekstene (25.11–22.12) hadde 11 dager minst én
  retning med 0 aksjer. Gemma skrev nullen 10 av de 11 gangene. Kontrollen på
  `46b65544`, kjørt lokalt på de 20 lagrede tekstene, stopper 11 av 20: 10 for 0-regelen
  og én (10.12) fordi «mest» ble skrevet uten feltet.
- **Eksempelskriveren gjør det rett:** `tekst_om_dagen` i `src/ki_eksempel.py` 92–105
  tar bare med retningene med minst én aksje, med «med … retning» på den første.
  Reserveteksten for 22.12 er laget slik og besto.

Appen gir alt fem setninger ferdige i lista over formene: om uka, antallet mot vanlig,
navnene og de to med «mest» (`_MED_SETNING` 222–227 og `SETNINGEN_NAVN`). Storyen gjør
det samme for setningen om dem som skilte seg ut.

## Endringen

### Setningen appen skriver

- `ki_dagen.py` får `setning_om_skilte(grunnlag) -> str`, ved siden av `setning_om_uka`.
  Ordlyden er den samme som i `tekst_om_dagen` i dag, og `tekst_om_dagen` bruker den nye
  funksjonen, så formen står på ett sted (som i 4.4).
- Setningen finnes alltid, fordi `skilte_seg_ut` alltid er i grunnlaget (`lag_dagsrad`
  sjekker det, linje 633). Den gir aldri `None`.
- Regelen for setningen:
  - Er `skilte_seg_ut` 0: «Ingen aksjer skilte seg ut.»
  - Ellers: «‹N› skilte seg ut: ‹ledd›.» Leddene er retningene med minst én aksje, i
    rekkefølgen positiv, negativ, blandet. Det første leddet er «‹n› med ‹retning›
    retning», de andre «‹n› ‹retning›». To ledd bindes med «og», tre med «, » og «og».

### Akseptkriteriene for setningen

| AK | Grunnlaget (positiv, negativ, blandet) | Setningen |
|---|---|---|
| AK1 | ingen retning med 0: 1, 4, 3 | «8 skilte seg ut: 1 med positiv retning, 4 negativ og 3 blandet.» |
| AK2 | én med 0, negativ: 2, 0, 1 | «3 skilte seg ut: 2 med positiv retning og 1 blandet.» |
| AK3 | én med 0, positiv: 0, 3, 1 | «4 skilte seg ut: 3 med negativ retning og 1 blandet.» |
| AK4 | én med 0, blandet: 4, 2, 0 | «6 skilte seg ut: 4 med positiv retning og 2 negativ.» |
| AK5 | to med 0: 2, 0, 0 | «2 skilte seg ut: 2 med positiv retning.» |
| AK6 | to med 0: 0, 0, 5 | «5 skilte seg ut: 5 med blandet retning.» |
| AK7 | entall: 0, 1, 0 | «1 skilte seg ut: 1 med negativ retning.» |
| AK8 | entall i flere ledd: 1, 1, 1 | «3 skilte seg ut: 1 med positiv retning, 1 negativ og 1 blandet.» |
| AK9 | alle 0 (`skilte_seg_ut` 0) | «Ingen aksjer skilte seg ut.» |

- **Entall og flertall:** formen har ikke noe substantiv som bøyes etter tallet
  («aksje»/«aksjer»), så «1 skilte seg ut» og «1 negativ» er riktige. Bare
  «Ingen aksjer skilte seg ut.» har substantivet, og den har alltid flertall. AK7 og AK8
  låser det. Vil gruppen ha «1 aksje skilte seg ut», er det en ny form, og kontrollen
  (`_F_SKILTE` godtar «aksjer?») og delingen må følge med (spørsmål 6).
- **AK10:** hver setning i AK1–AK9 består `kontroller_dagen` med grunnlaget sitt, og
  `dagens_oppsett` i `src/ki_oppsett.py` deler den under «Skilte seg ut» (`_RETNINGSLEDD`
  og formen på linje 187 godtar alle ni). Kjørt 23.12 kl. 13:17 med funksjonene på
  `46b65544`, uten modell og uten base: `tekst_om_dagen` gir de ni setningene i tabellen,
  alle består kontrollen uten grunner, og alle passer en av formene under «Skilte seg ut».
- **AK11:** `tekst_om_dagen` gir den samme setningen som `setning_om_skilte` for alle
  grunnlagene i AK1–AK9.

### REGLER_DAGEN og PROMPTVERSJON dag-6

- **AK12:** linje 127 i `REGLER_DAGEN` byttes med en plassholder `{skilte}`, som
  `reglene()` fyller med «  - «‹setning_om_skilte›»», som de andre ferdige setningene
  (dag-5). Setningen «Ta bare med retningene som har minst én aksje. Er skilte_seg_ut 0,
  skriver du «Ingen aksjer skilte seg ut.»» går ut, fordi appen gjør begge deler.
- **AK13:** ingen prompt inneholder et ledd «0 ‹retning›» eller ‹ › rundt feltene for
  retningene. Testen går over AK1–AK9 og grunnlagene i `PROMPTENE`.
- **AK14:** rekkefølgen i lista over formene er den samme som i dag. Setningen står etter
  «bedre enn indeksen» og før antallet mot vanlig.
- **AK15:** feltene `skilte_seg_ut`, `skilte_seg_ut_positiv`, `skilte_seg_ut_negativ` og
  `skilte_seg_ut_blandet` står fortsatt i opplysningene (JSON-en), og grunnlaget er det
  samme. Da sammenligner `bygg_dagsvisning` (FR-607) som før, og `for_promptversjon` i
  `src/dagsgrunnlag.py` trenger ingen endring for dag-6.
- **AK16:** `DAGSPROMPTVERSJON = "dag-6"`, med et avsnitt i versjonsteksten øverst i
  `ki_dagen.py`, og `AVTRYKK["dag-6"]` i `tests/test_ki_dagen.py`. Den nye funksjonen
  tas med i `promptens_avtrykk()` (linje 342–356), som de andre setningsfunksjonene. De
  gamle avtrykkene står.
- **AK17:** `ki_eksempel.py` og `EksempelModell` virker med dag-6. Demotekstene
  (`demo_ki_dagen.json`, dag-3) står, og demotestene leser dem med `AVTRYKK["dag-3"]`
  som før.

### Formene for hovedindeksen og «bedre enn indeksen» (c, spørsmål 2: a)

I dag viser `REGLER_DAGEN` linje 125–126 formene med ‹ › også når feltene mangler
(`issues.md` linje 590–591). De gis ferdige, som de andre setningene:

- `ki_dagen.py` får `setning_om_indeksen(grunnlag)` og `setning_om_bedre(grunnlag)`. Begge
  gir setningen eller `None` når feltet mangler, som `setning_om_uka`. `tekst_om_dagen` i
  `ki_eksempel.py` (linje 80–91) bruker dem, så formene står på ett sted.
- De føyes til `_MED_SETNING` med plassholderne `{indeksen}` og `{bedre}`, og linjene som
  tas ut når setningen mangler: «- hovedindeksen:» og «- bedre_enn_indeksen og med_kurs:».

| AK | Grunnlaget | Setningen |
|---|---|---|
| AK25 | `hovedindeksen` steg, `ukedag` tirsdag | «Hovedindeksen steg tirsdag.» |
| AK26 | `hovedindeksen` falt | «Hovedindeksen falt tirsdag.» |
| AK27 | `hovedindeksen` uendret | «Hovedindeksen var uendret tirsdag.» |
| AK28 | uten `hovedindeksen` | ingen setning, og ingen linje om feltet i reglene |
| AK29 | `bedre_enn_indeksen` 10, `med_kurs` 15 | «10 av 15 aksjer gjorde det bedre enn indeksen.» |
| AK30 | uten `bedre_enn_indeksen` | ingen setning, og ingen linje om feltene i reglene |

- **AK31:** ingen prompt for dagen har igjen ‹ › rundt et felt med et tall eller en retning.
  Bare `BRANSJEFORMEN` står med ‹ ›, fordi modellen der velger bransjen (svaret 11.11 kl.
  19:30). Den er utenfor oppdraget.
- **AK32:** hver setning i AK25–AK29 består `kontroller_dagen` og passer formene under
  «Børsen» i `dagens_oppsett`.
- Ordlyden er den samme som i dag, også for entall («1 av 15 aksjer»). Spørsmål 6 gjaldt
  setningen om dem som skilte seg ut, og ingen ny form lages her heller.

### Kontrollen blir ikke løsere

`kontroller_dagen` endres ikke i denne storyen, og `KONTROLLER_DAGEN` i
`tests/test_ki_oppsettet_8_38.py` (`TestUendret.test_dagen`) står. Testene viser det:

- **AK18:** «0 ‹retning›» stoppes fortsatt med grunnen fra 8.54 b, også når grunnlaget
  har 0: «0 negativ», «0 med positiv retning» og «0 blandet».
- **AK19:** et feil tall stoppes: «3 skilte seg ut: 3 med positiv retning» når grunnlaget
  har 2 positive gir `2: tallet «3» ved skilte_seg_ut_positiv`. Det samme for `skilte_seg_ut`.
- **AK20:** en retning som mangler i setningen, stoppes ikke av kontrollen i dag. Den
  sjekker tallene som står, ikke at alle retningene med aksjer er med. Det er som før
  (spørsmål 5: nei nå), og står som videre arbeid i `.logs/marian-osen/issues.md`.
- **AK21:** oppdiktede opplysninger og råd stoppes som før (punkt 1, 3 og 4 i FR-603).
  Testene for dem står urørt.

### E3: hvilken kontroll som gjaldt

**Problemet:** raden i `ki_logg` har `promptversjon`, men ikke kontrollen. 21.12 og 22.12
har begge dag-5, men ble kontrollert ulikt. Commiten i 8.54 regnet avtrykket for
`kontroller_dagen` på nytt og beholdt versjonen, fordi prompten var den samme. Radene kan
ikke rettes (AD-7). Hvilken kontroll de fikk, ser man bare i kveldsloggen (commiten jobben kjørte på).

**Avgjort (spørsmål 3: ja), uten migrering:** `promptversjon` betyr fra nå *prompten og kontrollen
sammen*. En endring i en av dem gir ny versjon. Det står i versjonsteksten i `ki_dagen.py`
og `ki_prompt.py`, og i `prd-endringslogg.md` hvis FR-605 sier noe annet.

- **AK22:** `tests/test_ki_dagen.py` får `KONTROLLAVTRYKK = {"dag-6": "…"}`, regnet av
  kilden til `kontroller_dagen`, `_navnene` og `_ta_ut`, mønstrene den bruker
  (`_F_*`, `_NAA`, `_ORD`, `BINDEORD`, `_TEGN`) og listene fra `ki_kontroll.py`
  (`_RAAD`, `_GJETNING`, `_EGET_MOENSTER`, `_SIFFER`, `_ENHETER`, `_TALLORD_I_TEKST`,
  `_FELTNAVN`, og `normaliser`). Testen krever `KONTROLLAVTRYKK[DAGSPROMPTVERSJON]`.
  En endring i kontrollen uten ny versjon feiler da, med en melding som sier det.
- **AK23:** `KONTROLLER_DAGEN` i `test_ki_oppsettet_8_38.py` (`TestUendret.test_dagen`,
  AK37 i 8.38) erstattes av AK22, så det bare er én test av kontrollen for dagen
  (spørsmål 3: ja). Avtrykket av `REGLER_DAGEN` i den samme testen står.
  *Rettet 2026-12-27 (story 8.56, AK7 i gjennomgangen av 4.5, gruppens svar kl.
  12:15):* `TestUendret.test_dagen` sammenligner fortsatt med `KONTROLLAVTRYKK`,
  i tillegg til AK22 i `test_retningssetningen_4_5.py`. Begge testene står, og
  verdien står bare ett sted, i `tests/test_ki_dagen.py`.
- **AK24:** versjonsteksten for dag-6 sier at dag-5-radene fra før 22.12 er kontrollert
  uten 0-regelen, og dag-5-radene fra 22.12 med den. Det følger av kveldsloggene og
  `1ca41a82`, og det står ingen andre steder.

**Alternativer, ikke anbefalt:**

- Egen kolonne `kontrollversjon`: krever en migrasjon i `ki_logg` og `reservetekst`, og
  regel 26 om en ny fil i `src/migrasjoner`.
- Versjonen i `regelen` eller `grunnlag`: `grunnlag` sammenlignes med det siden viser
  (FR-607), og `regelen` er det appen regnet ut. Begge ville blitt blandet.

**Promptversjonen** betyr prompten og kontrollen sammen (spørsmål 3: ja).

- **AK33:** det samme gjelder teksten om én aksje, i denne storyen, men bare testen
  (spørsmål 4). `tests/test_ki_modell.py` får `KONTROLLAVTRYKK = {"8": "…"}`, regnet av
  `kontroller` i `ki_kontroll.py` med mønstrene og listene den bruker, og regel 5
  (`_stemmer` i `ki_formene.py`). Testen krever `KONTROLLAVTRYKK[PROMPTVERSJON]`.
  `PROMPTVERSJON` står som `"8"`, fordi kontrollen for én aksje ikke endres her.
- **AK34** *(lagt til 23.12 kl. 21:32, gjennomgangen AK1, svaret kl. 13:48):* setningen
  «Sett inn tallene og ordene for feltene i ‹ ›. Setningene uten ‹ › er ferdige:»
  (`INNSETTINGEN`) står bare når BRANSJEFORMEN står i prompten. Ellers står «Setningene er
  ferdige:» (`UTEN_INNSETTING`), fordi ingen annen form har ‹ › fra dag-6. Regelen «Skriv
  aldri navnet på et felt eller tegnene ‹ › i teksten» står fortsatt. Begge konstantene er med
  i `AVTRYKK`. Testen er `TestInnsettingen` i `tests/test_retningssetningen_4_5.py`
  (`08fe4ac0`), og koden er `d5de9d2f`.

## Regresjonstesten: kontrollen på de lagrede dagtekstene

Dette er det som ble kjørt i undersøkelsen 23.12, gjort til en fast måling før og etter
endringen. Den kjøres med en kopi av basen, aldri med `data/db/ose.db` direkte (regel 22,
tillegget 08.11).

1. sha256 for `data/db/ose.db` før. Kopi til en midlertidig mappe, eller `mode=ro`.
2. For hver rad i `ki_logg` med `slag = 'dag'` og en tekst:
   - lagret `besto` og `grunn`
   - `kontroller_dagen(tekst, grunnlag)` på main før endringen
   - det samme på grenen etter endringen
   - `tekst_om_dagen(grunnlag)` og de tre nye setningsfunksjonene på grenen, gjennom
     `kontroller_dagen`
   - `lag_dagsprompt(grunnlag)` på grenen: inneholder den «0 ‹retning›», eller ‹ › utenom
     `BRANSJEFORMEN`?
3. sha256 for basen etter, som skal være den samme. Mappa med kopien slettes.

**Forventet:**

- Kontrollen på de lagrede tekstene gir det samme før og etter, rad for rad (kontrollen er
  uendret). På de 20 siste: 11 stoppes, 10 av dem av 0-regelen.
- Alle eksempeltekstene og setningene fra appen består.
- Ingen prompt har en retning med 0, eller ‹ › utenom `BRANSJEFORMEN`.

**Det som skrives i repoet:** antallene og grunnene per dato, i `malinger.md` som en ny
paragraf. Tekstene skrives ikke inn, fordi de har navn med signal (regel 16, endringen
14.12). Skriptet ligger i en midlertidig mappe nå (spørsmål 7), og slettes etterpå. En kommando
i repoet (punktet i `issues.md` om en kommando som leser en kopi med `mode=ro`) kan komme
senere.

## Prøven med Gemma (kjøres først når gruppen sier ja)

**Hva:** dag-6-prompten kjøres med Gemma på gamle grunnlag der minst én retning er 0, for å
se om modellen kopierer den ferdige setningen og om teksten består.

**Det som trengs:**

- Ollama med gemma4:e4b, samme modell, seed 42 og temperatur 0 som kveldsjobben. `modell_id`
  og `ollama_versjon` noteres.
- Grunnlagene: de 11 dagene blant de 20 siste med minst én retning på 0, lest fra en kopi
  av basen (regel 22). Pluss syntetiske grunnlag for AK5–AK9, som ingen av de 20 dagene
  dekker helt, og for AK28 og AK30 (uten `hovedindeksen` og uten `bedre_enn_indeksen`).
  Det er omtrent 18 kall til den lokale modellen og ingen kall til EODHD.
- En testbase eller `MinneKILogg`. Radene skrives aldri til `ose.db`.
- Grenen, ikke main. Kveldsjobben og hovedmappa røres ikke.

**Hva som måles, per grunnlag:**

- besto ja/nei, med grunnene
- om setningen om dem som skilte seg ut står ordrett
- om `dagens_oppsett` deler teksten (ikke `None`)

**Forslag til krav for å flette:** alle består, eller de som stoppes, stoppes av noe annet
enn de ferdige setningene, og det føres som et eget funn. Bare dag-6 kjøres (spørsmål 8):
dag-5 er alt målt på de 20 dagene.

**Resultatet** føres i `malinger.md` med antall og grunner, uten tekstene (regel 16).

## Punktet om dag-6 i issues.md (c)

`.logs/marian-osen/issues.md` linje 590–591 (gruppens svar 20.12 kl. 21:57, c):
«Formene for hovedindeksen og bedre_enn_indeksen står med ‹ › i reglene også når feltene
mangler.» Neste steg der: «tas sammen med låsingen av Gemma og Ollama, med egen prøve
(dag-6)».

**Sammenhengen:** begge er det samme grepet, at appen gir setningen ferdig i stedet for en
form med ‹ ›. Begge trenger en ny promptversjon og en prøve med Gemma. Navnet dag-6 er
reservert for c i issues.md, og denne storyen tar det.

**To veier:**

- **a) c tas med her** (valgt): `setning_om_indeksen` og `setning_om_bedre` gir
  setningen eller `None` når feltet mangler, som `setning_om_uka`. Da har ingen form med
  tall igjen ‹ › i prompten for dagen, og én prøve dekker begge. Låsingen av Gemma og
  Ollama tas for seg. Hva den betyr nøyaktig, står ikke i spec-8-54 eller i issues.md, og
  er ikke slått opp nærmere.
- **b) c venter:** den blir dag-7 sammen med låsingen, og issues.md rettes fra dag-6 til
  dag-7 med en ny linje.

Gruppen valgte a (spørsmål 2). AK-ene står under «Formene for hovedindeksen og «bedre enn
indeksen»» (AK25–AK32). Linja i issues.md får en linje under seg om at c tas i 4.5, og at
låsingen står igjen.

## Brukeropplevelsen (egen story etter prøven, spørsmål 9)

Med dag-6 bør reserveteksten komme sjeldnere, men den finnes fortsatt. I dag står merket
`MERKE_RESERVE` (`src/ki_visning.py` 161) under teksten: «Teksten er laget av appen etter
faste regler, fordi KI-teksten for denne dagen ikke besto kontrollen.» Bryteren øverst sier
fortsatt «Vis KI-tekst: På».

- **U1:** Skal merket si hva slags grunn det var? Et eksempel er «… fordi KI-teksten ikke
  fulgte formene» når grunnene bare gjelder formen, og «ikke besto kontrollen» ellers. Det
  krever at grunnene deles i grupper, og webserveren leser bare `grunn`.
- **U2:** Skal det stå noe ved bryteren når teksten under er laget av appen, for eksempel
  «KI-teksten ble stoppet. Teksten er laget av appen.»?
- **U3:** Skal `RESERVE_I_HJELPEN` (`src/hjelpetekster.py`) si at kontrollen også stopper
  en tekst som bare har brutt formen, ikke bare en med feil innhold?

## Utenfor oppdraget

- Kontrollen for teksten om én aksje. Bare testen i AK33 kommer med.
- U1–U3, som blir en egen story etter prøven.
- Radene som alt er skrevet. De står (AD-7), og 22.12 viser fortsatt reserveteksten.
- Kveldsjobben, hovedmappa og `ose.db`.

## Svarene 23.12 kl. 13:18

Gruppens svar på spørsmålene i `4b16d57b`:

1. **Nummeret:** 4.5, i Epic 4 som 4.4. Worktreen, grenen og fila har fått nytt navn.
2. **c i issues.md:** a, tas med i dag-6 (AK25–AK32).
3. **E3:** ja til begge. `promptversjon` betyr prompten og kontrollen sammen, låst med
   `KONTROLLAVTRYKK`, som erstatter `KONTROLLER_DAGEN` i 8.38-testen (AK22–AK24).
4. **E3 for én aksje:** i denne storyen, bare testen (AK33).
5. **AK20:** nei nå. Ført i `issues.md` som videre arbeid.
6. **Entall:** holder.
7. **Regresjonsskriptet:** midlertidig nå.
8. **Prøven:** bare dag-6.
9. **U1–U3:** egen story etter prøven.

## Svarene 23.12 kl. 13:26–19:32

*Lagt til 23.12 kl. 21:32 (gjennomgangen AK1, svaret kl. 21:32).* Ordrett i
`docs/ai-prompts/2026-12-23.md` i worktreen 2-28b.

- **13:26:** testene først, i egne commits, og vise at de feiler av riktig grunn. Så koden.
  `kontroller_dagen` endres ikke. Kjør testene for KI-delen og testene som låser tekst og
  avtrykk, med ruff grønn. Regresjonstesten med en kopi av basen, `mode=ro` og sha256 før og
  etter, og bare antall og grunner i `malinger.md`. Ingen kall til Gemma eller Ollama.
- **13:48:** setningen om ‹ › står bare med når BRANSJEFORMEN står i prompten, med test.
  Avtrykkene regnes etterpå (AK34).
- **18:20:** de 15 avtrykkene i `test_docker.py` committes som de står (`505c9832`).
  Regresjonstesten kjøres (§60 i `malinger.md`), og så KI-gruppen og `test_docker.py`.
- **19:32:** §60 committes med `updated` fra `date` (`4c914c7d`). Story 4.5 føres i
  `epics.md` og `sprint-status.yaml` som review, i en egen commit i samme PR som koden
  (`7e8df480`).

## Neste steg

*Rettet 23.12 kl. 21:32 (gjennomgangen AK1, svaret kl. 21:32):* lista under står i stedet for
den fra kl. 13:18, der testene og prøven ventet på gruppen.

- Testene og koden er skrevet (`9228923c`–`505c9832`). KI-gruppen og `test_docker.py` ga
  2890 bestått og 0 feilet 23.12.
- Prøven med Gemma er kjørt 23.12 etter gruppens ja kl. 20:46: 18 av 18 besto (§61 i
  `malinger.md`).
- Gjennomgangen med fire roller 23.12: BL1, TH3, AK2, AK4 og AK6 tas 24.12 (svaret kl.
  21:32). ECH1, ECH2, TH1, TH2, TH4, TH5, TH6, AK3, AK5 og AK7 står i `issues.md`.
- Hele testsettet og `--dokumentene` kjøres 24.12 om formiddagen.
- Ingen push før gruppen sier fra.
