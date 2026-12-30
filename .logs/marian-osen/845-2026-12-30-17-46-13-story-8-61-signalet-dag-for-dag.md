# Story 8.61: toppen av «Signalet dag for dag»

## 2026-12-30 kl. 17:46 — Marian Osen

### Oppgave
Gruppens melding 30.12 kl. 17:00, med svarene kl. 17:16 og 17:36: bygg hele 8.61 i dag, og lag én PR. Fristen for push er kl. 20:50.

### Plan
- Spesifikasjonen, testene først, malen, stilen og «?», gjennomgang med fire roller, mutanter, bilder i demoen, avtrykk og PR.

### Resultat
- Innledningen står bare bak «?», sammendraget er én linje, og merkene er forklart i fire kort og ett langt kort. S1–S4 er besvart kl. 17:36.
- Gjennomgangen ga ett høyt funn (ECH1: steg 18 i omvisningen mistet to ringer ved 1366 × 768) og to på middels (TH1 og TH2). Alle tre er rettet etter svaret kl. 17:16, uten at testen av steg 18 er løsnet.
- 6 mutanter, ingen overlevde.
- Fire bilder er tatt på nytt: 1096, 814, 1096 og 78 px høye. 20 avtrykk er regnet på nytt.
- Demoen gikk på 127.0.0.1:8765 med basen i en midlertidig mappe, og er stoppet. Ingen kall til EODHD.

### Åpne punkter
- ECH3 og BH3 (lave) står i `issues.md`.
- PR-en er ikke flettet. Hele settet kjøres i CI.
