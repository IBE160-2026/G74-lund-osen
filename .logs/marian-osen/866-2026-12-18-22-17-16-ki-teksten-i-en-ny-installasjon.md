# KI-teksten i en ny installasjon: «gang» og snittet som mangler

## 2026-12-18 kl. 22:17 — Marian Osen

### Oppgave
Gruppens svar 18.12 kl. 11:06: lage dagsfila 18.12 med de tre tingene som gjensto fra 17.12, føre to punkter om KI-teksten i issues.md etter at de er slått opp i koden, og ta begge i én PR. Beskjeden kl. 22:09 ba om å fortsette med steg 3.

### Plan
- Slå opp hvor setningene kommer fra, og hvordan kontrollen stopper dem (regel 3).
- Arbeide i en egen worktree (`G74-lund-osen-dagsfila-18-12`, grenen `dagsfila-18-12`).
- Kjøre testene som leser dagsfilene i én pytest.

### Resultat
- a) «1 ganger»: formen i prompten har alltid «ganger» (`src/ki_prompt.py` 277), mens `setning_om_skift` i `src/ki_formene.py` gir «1 gang», og regel 5 sammenligner setningen med den (`_stemmer`).
- b) Snittet: formen står i prompten for dagteksten (`src/ki_dagen.py` 99). `skilte_seg_ut_vanlig` er borte når færre enn 10 av de 20 børsdagene før har vurderinger fra kvelden (`MINST_VANLIG` i `src/dagsgrunnlag.py`), og vurderingene som er regnet i ettertid, teller ikke (`kveldsradene` i `src/vurderingsdata.py`). Regel 1 i `kontroller_dagen` stopper setningen når feltet mangler.
- Tallene fra KI-loggen (6 av 17 aksjetekster 17.12, dagteksten 16.12 og 17.12) er gruppens og er ikke slått opp, fordi kopiene og basen ikke skulle røres.
- issues.md: `fe29ada7`. pytest med de sju testfilene som leser dagsfilene: 291 passed.
- Ingen kode er endret.

### Åpne punkter
- De to punktene om KI-teksten står i `issues.md`.
