# README-gjennomgangen 30.12

## 2026-12-30 kl. 20:39 — Marian Osen

### Oppgave
Gruppens meldinger 30.12 kl. 20:00 og 20:03: sjekk hver påstand i README, rett det som ikke stemmer, kort ned gjentakelser og hev grensen for pytest-jobben i CI. Før det: «ja» til å kjøre de røde CI-jobbene på nytt.

### Plan
- Slå opp påstandene, finn testene som låser tekstene, én Edit per sted, og én PR som ikke flettes.

### Resultat
- CI på main for `a5d70812`, forsøk 2: pytest besto på 19 min 13 s, og macOS-jobben ble avbrutt etter 15 minutter uten maskin, så kjøringen er fortsatt rød.
- `4964d5ae`: grensen for pytest-jobben er 40 minutter, og testen av grensen følger.
- `85769745`: README er rettet og kortet, fra 2843 til 2793 ord. Avtrykkene i `test_docker.py` og `test_readme_runden_9_32.py` er satt på nytt, og «Ekstra, ferdig» kan ha 9 punkter.
- 130 lokale lenker i README, ingen som mangler.
- Ingen middels eller høye funn.

### Åpne punkter
- Tekster som er låst ordrett av tester, er ikke endret. Gruppen avgjør. Se `issues.md`.

## 2026-12-30 kl. 21:08 — Marian Osen

### Oppgave
Gruppens melding 30.12 kl. 20:58: Windows-jobben i PR #273 feilet, fordi README manglet «Der står også snarveien på skrivebordet i Windows».

### Plan
- Én Edit i README, nytt avtrykk, og alle testfilene som nevner README, uten filter.

### Resultat
- `68b972f8`: setningen er tilbake, og avtrykket av «Mappestruktur» er satt på nytt.
- Årsaken: `test_ikonet_og_snarveien_3_6.py` ble kjørt lokalt med `-k "not Snarveien"`, så testen som feilet, var valgt bort.
- Fire filer har tester bare for Windows og leser README: `test_dobbeltklikk`, `test_ikonet_og_snarveien_3_6`, `test_installasjonen_uten_hjelp_8_47` og `test_kveldshenting`.
- 30 filer nevner README. De og fire til er kjørt hele: 3150 bestått, 7 hoppet over (krever bash, lsof og ps).

### Åpne punkter
- Ingen nye.

## 2026-12-30 kl. 21:30 — Marian Osen

### Oppgave
Gruppen sa «Begge er lukket» etter at PR #273 var flettet: hent main inn i hovedmappa etter regel 26.

### Plan
- Sjekk prosesser, basen og migrasjoner, og så ff-only.

### Resultat
- Hovedmappa gikk fra `4d5e54cb` til `e7bc8fce`. sha256 for `ose.db` er uendret (2443cf9b), lik kopien `ose-2026-12-30-1821.db`.
- Ingen endring i `src/` eller `start/`, så appmappa står på `4d5e54cb`.

### Åpne punkter
- CI på main for `e7bc8fce` var ikke ferdig da main ble hentet inn.
