# Story 8.42: flettingen med 8.39, tilleggene A–F og svarene kl. 20:20

## 2026-12-11 kl. 21:36 — Marian Osen

### Oppgave
Byggeagenten for 8.42 (worktree `G74-lund-osen-8-42`, PR #215, utkast) skulle gjøre fire ting. Først flette main med 8.39 (`12030488`) inn i grenen. Så bygge tilleggene A–F som gruppen sendte kl. 17:29–17:50, hvert med en test som feiler først. Deretter bygge svarene kl. 20:20 på spørsmålene 28–35. Til slutt pushe og vente på CI uten å flette PR-en eller merke den klar.

### Plan
- Fletting treveis mot riktig base (`5a595247`), steg 30 og «sjekk 2/3», avtrykkene på nytt med «Var …»-linjer.
- Tilleggene A–F: testen først, så CSS, maler og tekster, bilder i `docs/skjermene/`.
- Svarene kl. 20:20: én commit per spørsmål. Testene ble kjørt mot en kopi av `25e50085` (`git archive`) før rettingen.
- Spesifikasjonen: `_bmad-output/implementation-artifacts/spec-8-42-dag-for-dag-og-ordlista.md`.

### Resultat
- Flettet main med 8.39 og bygget tilleggene A, B, C, D og F, til og med `911fa954`. Tillegg A, før og etter:
  - merkene: 21,6–28 px før, 18 px etter
  - ikonene: 36 px før, 48 × 48 px etter
  - avvik i testen: 0 ved 390, 1280 og 1920 px etter rettingen
- F var ikke rettet fra før: «Til ‹måned›» sto 6 px for høyt.
- Svarene kl. 20:20:
  - `25e50085`: svarene i spesifikasjonen
  - `f35e5b1b`: E/31, linja «Regelforklaringen er kortene under «Hvorfor signalet ble …» øverst på siden.» og overskriften «Om sjekkene»
  - `d5e42490`: 33, «børsdagene»
  - `4da2265d`: 35, «justert for utbytte og splitt»
  - `ccb15ea0`: 28, «Med en dag valgt i datofeltet» i FR-106, FR-201 og hjelp.md
  - `40a1f022`: spesifikasjonen
- `20575464`: «Signalet er lagret fra» står igjen når grafen ikke har prikker (regel 13, funnet av `test_signaldager`).
- `099f972a`: main med dagsfila fra 11.12 er flettet inn. Endringsloggen for PRD-en og sprint-status har begge sidene.
- Testene:
  - feil først: 8 feilet og 2 besto (de to vokterne)
  - de berørte filene og nodene som feilet: 697 besto og 1 feilet, som er rettet i `20575464`
  - testene for dokumentene etter flettingen: 26 besto
  - hele suiten er ikke kjørt lokalt (minnet og låsen). CI kjører den.
- Pushet `099f972a` til #215 kl. 21:36. CI kjører.

### Åpne punkter
- Gjennomgangen av 8.42 med fire roller er ikke kjørt.
- Hele testsuiten er ikke kjørt lokalt etter tilleggene. Bare CI kjører den.
