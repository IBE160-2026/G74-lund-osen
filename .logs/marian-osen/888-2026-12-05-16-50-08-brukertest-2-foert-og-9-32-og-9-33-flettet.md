# Brukertest 2 ført, og 9.32 og 9.33 flettet

## 2026-12-05 kl. 16:50 — Marian Osen

### Oppgave
Instruksjonene 05.12 kl. 15:17 og 15:18 i `docs/ai-prompts/2026-12-05.md`: notatene fra brukertest 2 i `docs/brukertest.md`, funnene i `docs/ux-logg.md` med forslag, og sjekken av kopien, etter at 9.32 og 9.33 var flettet.

### Plan
- Flette 9.33, så 9.32 med main flettet inn, og føre begge.
- Føre notatene som de står, og funnene som egne punkter uten å rette noe.
- Dokumenttestene før push, og CI etter.

### Resultat
**Først:** 9.33 ble flettet kl. 15:18 (`373a5697`, PR #194) og 9.32 kl. 16:14 (`e901ee89`, PR #193), begge låst til head-en og med CI grønn i alle fire jobbene. I 9.32 ble de fire lave funnene R-1 til R-4 rettet først, og main med 9.33 ble flettet inn i grenen (164 storyer i `docs/skjermene.md`, 122 i matrisen). Føringen står i `c62b4540`. **Steg 1:** notatene står i feltene under «Brukertest 2» i `docs/brukertest.md` som de ble skrevet, og felt uten notat står som «ikke notert» (`930b1fad`). Muntlig ja uten klokkeslett, linja om at B ikke teller som målingen i 10.4, og SM-1 (8 minutter, under 5 minutter: nei) er ført. Feltet i C sier nå «i raden øverst», med en Rettet-linje, slått opp i `_ramme.html` og `_rundtur.html`. De to uklare feltene i A har et forslag til ny tekst, ikke besluttet. **Steg 2:** `docs/ux-logg.md` har funnene U133–U151, hvert med oppgaven og notatet det kommer fra, et forslag og hvor lite som må endres (`8c05ec57`). Ingenting er rettet. At lenken for en aksje som venter, og «6 av 18», alt er bestemt, står der med instruksjonen som kilde; det er ikke slått opp andre steder. D er sjekket i basen med `mode=ro` og samme sha256 før og etter: «De 15 mest omsatte» ble tatt i bruk kl. 12:53 og bytter hele lista, så sju aksjer står som «Fjernes», også de tre egne, og det er grunnen til at BAKKA og ATEA står slik. Siden sier byttet i én setning over lista; ført som funnet U144. Basen viser 17 av 18 med ønskene; notatet sier 19. **Steg 3:** `ose-2026-12-05.db` finnes i mappa for kopier, og at den ekte versjonen ble startet med `uv run waitress-serve` i repo-mappa, står i feltet. Dokumenttestene på main: 3382 bestått og 20 hoppet over kl. 16:25–16:49, etter at første kjøring ble stoppet av lite minne og startet igjen. 20 hoppet over mot 7 før, fordi den ekte versjonen kjører på port 8000. Avvik: byggeagenten for 9.32 ble stoppet av bruksgrensen én gang og startet igjen. En innlimt instruksjon om en Angre-story havnet hos byggeagenten og ikke i vinduet; den er ikke utført og må limes inn på nytt.

### Åpne punkter
- Gruppen velger hvilke av U133–U151 som bygges før 14.12.
- Ønskene fra testen ligger i den ekte basen: sju aksjer står som «Fjernes» og seks venter. Gruppen avgjør om de angres.
- Instruksjonen om Angre-storyen må limes inn i vinduet; den kom bare til byggeagenten.
- 10.4 står åpen, og SM-1 og linja om brukertesten i README-en er ikke ført.
