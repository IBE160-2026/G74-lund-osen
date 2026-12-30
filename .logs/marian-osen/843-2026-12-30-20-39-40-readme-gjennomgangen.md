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
