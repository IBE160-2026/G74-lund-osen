---
title: 'Story 9.35: README-en før innleveringen'
type: 'chore'
created: '2026-12-14'
updated: '2026-12-14T18:54'
status: 'in-progress'
route: 'dispatch'
baseline_commit: 'f92ad139'
context:
  - '{project-root}/CLAUDE.md'
  - '{project-root}/README.md'
  - '{project-root}/docs/kvalitetssikring.md'
  - '{project-root}/docs/installasjon.md'
  - '{project-root}/docs/hjelp.md'
  - '{project-root}/docs/appen/bilder.md'
  - '{project-root}/docs/ai-prompts/2026-12-14.md'
---

# Story 9.35: README-en før innleveringen

## Oppgaven

README-en skrives om etter gruppens meldinger natt til 14.12. Grenen er `readme-foer-innleveringen` i en egen worktree, med utgangspunkt i `f92ad139`. Den flettes ikke i natt. Gruppen avgjør 8.47 mandag, og storyen flettes mandag kveld før kl. 22:10, etter 8.46, 8.47 (hvis den flettes) og 8.48. Til da står det som avhenger av dem, og målingene, som plassholdere (under).

Instruksjonene, ordrett i scratchpad-mappa til vinduet og i dagsfila `docs/ai-prompts/2026-12-14.md`:

| Fil | Kl. | Hva |
|---|---|---|
| `instruks-0021-readme.txt` | 00:21 | Hovedteksten, med «Kom i gang: nedlasting og installasjon» og teksten i steg 2 |
| `instruks-0015.txt` | 00:15 | Tabellen: én tabell, 11 rader i fast rekkefølge |
| `instruks-0024.txt` | 00:24 | «Status» |
| `instruks-0028.txt` | 00:28 | Gemma, med setningen om Mac ordrett |
| `instruks-0121-mobil.txt` | 01:21 | Linja om 390 px ut, bildene i egen del på bildesiden |
| `instruks-0123-samlet1.txt` | 01:23 | Steg 1: Tester, Dokumentene og Mappestruktur, «Senere, ikke i v1», bildene og API-nøkler. Går foran meldingene 01:08–01:25 hver for seg |
| `instruks-0144.txt` | 01:44 | Siste punkt i steg 2: lenken til dashbordet i steg 1, og et bilde av vårt eget vindu i steg 5 |
| `instruks-0153-readme.txt` | 01:53 | Innledningen: «Innhold» peker på ankrene til overskriftene, setningen om «Ekstra» og «Senere» ordrett, og toppbildet etter avsnittet om navnet, før «Innhold» |

Spriket som er funnet i dagsfila, og som gruppen har svart på, følges: CI kjører hele settet bare på Linux, Gemini med ekte nøkkel er ført 04.10 (`malinger.md` §19), Børsmeldinger står med gruppens godkjente ordlyd, Mac får ikke Gemma, og `docs/innlevering.md` er allerede lenket.

## Det som er gjort

- **README.md:** Innledningen har gruppens setning fra 01:53 om «Ekstra» og «Senere», og «Kom i gang» i «Innhold» peker på ankeret til overskriften `kom-i-gang-nedlasting-og-installasjon`; ankeret `kom-i-gang` står for lenkene fra de andre dokumentene. Bildet øverst står til 8.48 er flettet, med alt-teksten som før. «Til faglærer» er tatt ut. Det den pekte på, står i «Dokumentene», og det som bare sto der (taggen `prd-ferdig-2026-11-03`, «Kort fortalt» og setningen om KI-assistenten i designen), er flyttet dit. Linja om 390 px er borte, og «Flere bilder» lenker til bildesiden. Tabellen er én tabell med 11 rader. «Kom i gang» har gruppens innledning og sju steg, «Bare se demoen?», «Første gang», avsnittet om KI-teksten og «API-nøkler» som egen overskrift. «Status» har ny første linje, ingen «Neste i v1», en ny knapp «Senere, ikke i v1» og linja om README-prøvene. «Tester» er kort, og resten står i kvalitetssikringen. «Dokumentene» og «Mappestruktur» er rettet i samme commit (regel 19).
- **docs/kvalitetssikring.md:** ny del «Kjør testene selv» (ankeret `kjoer-testene`) i §2, med det som sto under «Tester», rettet: installasjonen av uv, kommandoene, antallet og tiden fra CI, de fire jobbene, regelen fra 07.12 kl. 22:21, testene som hoppes over og hvor de kjøres, og oppsettet.
- **docs/hjelp.md:** svaret om «uv ikke funnet» lenker til den nye delen.
- **docs/appen/bilder.md:** ny del «Smal skjerm, 390 px» med de fem bildene fra `docs/appen/mobil/`, med alt-tekst og tekst under.
- «Starter bare i en kopi fra ZIP-fila» og Docker står allerede i `docs/installasjon.md` (linja om «Download ZIP» under den ekte versjonen, og «Med Docker Desktop»), så de er ikke skrevet inn på nytt der.

## Plassholderne, og når de fylles

Alle står i README-en med doble hakeparenteser. Ingen av dem skal stå igjen når storyen flettes; `grep -n "\[\[" README.md` skal da ikke gi noe.

| Plassholder | Hvor | Fylles med | Når |
|---|---|---|---|
| `[[8.48: bildet under byttes …]]` | Over bildet øverst | Bildet av toppen av aksjesiden for eksempelaksjen, med teksten fra gruppen og navnet på aksjen | Når 8.48 er flettet og bildet er tatt av vinduet |
| `[[8.48: antallet telles …]] 19` | «Flere bilder» | Antallet bilder på `docs/appen/bilder.md`, talt fra fila | Etter de nye bildene |
| `[[MÅLES: ledig plass …]]` (to steder) | «Trenger» og avsnittet om KI-teksten | Ledig plass Gemma trenger, målt. Gruppen anslår ca. 5,5 GB; 8.47 krever 15,3 GB (9,5 GB når Ollama finnes), etter Ollamas egne tall, ikke målt | Etter prøven mandag |
| `[[MÅLES: målt tid …]]` (tre steder) | «Klar», steg 6 i begge variantene | Tiden første start tar, målt. Gruppen anslår 5–7 minutter | Etter prøven mandag |
| `[[8.47 flettet: … \| 8.47 ikke flettet: …]]` | «KI-tekst» i tabellen, «Bare se demoen?», Ekstra punkt 3, «Senere», «Mappestruktur» | Den ene varianten | Når gruppen har avgjort 8.47 mandag |
| `[[8.47 flettet: steg 5 og 6 under]]` … `[[/8.47]]` | Steg 5 og 6 | Ett av de to parene, uten markørene | Samme |
| `[[8.47 flettet: avsnittet under]]` … `[[/8.47]]` | Avsnittet om KI-teksten | Ett av de to avsnittene | Samme |
| `[[BILDE etter 8.47: vinduet med nøkkelfeltet …]]` | Under steg 5 | Bilde av vårt eget vindu med nøkkelfeltet, nøkkelen som stjerner. Ingen bilder av EODHD sine sider (01:44) | Når 8.47 er flettet; uten 8.47 avgjør gruppen om bildet tas av vinduet slik det er |
| `[[8.46 flettet: … \| 8.46 ikke flettet: …]]` | «Følg en aksje» i tabellen, «API-nøkler», Ekstra punkt 4 | Den ene varianten | Når 8.46 er flettet mandag |
| `[[8.48 flettet: … \| 8.48 ikke flettet: …]]` | Ekstra punkt 5, «Senere» | Den ene varianten | Når 8.48 er flettet |
| `[[8.48: telles på nytt …]] 53` | «Skjermene» i «Dokumentene» | Antallet bilder i `docs/skjermene.md` | Etter 8.48 |
| `[[8.48: lista lages på nytt …]]` | `docs/appen/` i «Mappestruktur» | Lista over filene som finnes | Etter 8.48 |
| `[[bildehistorikken: …]]` (tre steder) | «Flere bilder», «Dokumentene» (over «Skjermene») og `docs/appen/` i «Mappestruktur» | Lenken til `docs/appen/historikk.md`, og `docs/appen/tidligere/` med `historikk.md` i «Mappestruktur» (regel 19). Testen for `docs/appen/`-punktet i «Mappestruktur» har en fast liste med lenker og rettes da | Når grenen `bildehistorikken` (`39372b42`, ikke flettet) er flettet, i samme commit som tar plassholderne bort. Flettes den ikke, slettes plassholderne |
| `[[REFLEKSJONSRAPPORTEN: …]]` | «Dokumentene» | Lenken til refleksjonsrapporten | Når den er levert; den finnes ikke i repoet 14.12 |

Hvis 8.47 flettes, må denne grenen legges oppå den: 8.47 endrer også README-en, `docs/installasjon.md`, `docs/hjelp.md`, `tests/test_readme.py` og `tests/test_vis_meg_rundt_8_26.py`.

## 8.47 avgjort som flettet (gruppens svar 14.12 kl. 18:35 og 18:45)

Story 8.47 (PR #225) flettes 14.12, og markørene er avgjort etter instruksjonen kl. 18:35, steg 3: varianten «8.47 flettet» står, og varianten «8.47 ikke flettet» er tatt ut, i `README.md` og `docs/installasjon.md`. `[målt tid]` er «ca. 8 minutter» (7 målt i installasjonstesten av 8.47, pluss ca. 1 minutt for hentingen av kursene), i «Før du starter» og i raden «Klar». Steg 4 sier at vinduet først skriver de tre stegene og «Nettleseren åpner eodhd.com om 15 sekunder.», og at EODHD åpnes etter 15 sekunder, som `start/start.ps1` og `start/start.sh` på grenen for 8.47 (`ac71974d`). README-prøven 14.12 og SM-9 er ført som tatt, med forbeholdet om kursene, i «Status», `docs/brukertest.md` («README-prøvene», 14.12), `docs/kvalitetssikring.md` §9 og `docs/vurderingsmatrise.md`. Bildet av nøkkelvinduet er ikke laget; gruppen sender det hvis de har det. Markørene for 8.48, 8.49 og bildehistorikken står.

Det som er tatt ut, er bare variantene for «8.47 ikke flettet» (regel 13): uv-spørsmålet, de to spørsmålene med 30 sekunder i steg 5, snarvei-spørsmålet i demoen, tilbudet om Gemma i tabellen og i «Ekstra», spørsmålet før nettleseren i «Mappestruktur», og «Dobbeltklikket spør før det installerer uv» i `docs/installasjon.md`. Ingen av dem gjelder etter 8.47.

## Hva hver setning er sjekket mot (regel 3)

| Setning eller tall | Kilde |
|---|---|
| Én ZIP-fil har begge versjonene; «Start demoen» og «Start den ekte versjonen» | Filene i rota, `start/start.ps1`, `start/start.sh` |
| Steg 1: eodhd.com/register og dashbordet med «API token» | `start/start.ps1` åpner https://eodhd.com/register; dashbordet og knappen fra gruppens melding 01:44, ikke sjekket på siden (ingen nettkall) |
| Steg 5 uten 8.47: uv-spørsmålet (j + Enter), nøkkelen, Ctrl+V/høyreklikk, Cmd+V på Mac | `start/start.ps1`, `start/start.sh` |
| Steg 6 uten 8.47: `1` henter Gemma, `j` lager snarveien, 30 sekunder | `start/ki-modell.ps1` (`Tilby-KI`, `Svar-Frist`), `start/snarvei.ps1` |
| Steg 5–6 med 8.47: bare nøkkelen, Gemma og snarveien uten spørsmål, ikke på Mac | Grenen for 8.47 (`4859ecd7`), `start/start.ps1` og `start/start.sh` der |
| Feilet Gemma: «vinduet spør igjen neste gang» (main), «prøver igjen neste gang» (8.47) | `Ki-Senere` i `start/ki-modell.ps1` på main; grensen for plass og nytt forsøk på 8.47-grenen |
| Snarveien bare i Windows | `start/snarvei.ps1` kalles bare fra `start.ps1`; `start.sh` har ingen snarvei |
| Prøvd med 15,7 GB minne | Den gamle README-en og `malinger.md` §19 |
| Gemma «fra Google» | Lisenslenken i `malinger.md` §19 (huggingface.co/google/gemma-4-e4b-it) |
| Nøkkelnavnene | `.env.example` |
| Gemini med ekte nøkkel 04.10 | `malinger.md` §19, «Prøve av KI-modeller for teksten (2026-10-04)» |
| 20 kall, ett per aksje og ett for hovedindeksen, ett for lista med 8.46 | Den gamle README-en, `src/fetch_prices.py`, 8.46-grenen (`7ba615c6`) |
| Ett år bakover på gratiskontoen; børskalenderen fra 2026 | `src/fetch_prices.py` («Gratisnivaaet gir ett aars historikk», `DAGER_TILBAKE = 364`), `src/boersdag.py` (`FOERSTE_AAR = 2026`) |
| Børsmeldinger | Gruppens godkjente ordlyd i dagsfila; `docs/epost-til-euronext.md` linje 10 |
| U140 åpen, U142 bygget i 8.42, U137 og U138 åpne | `docs/ux-logg.md` |
| 8 punkter ferdig og 8 ekstra ferdig | Talt fra listene i README-en |
| Ekstra punkt 1 (8.43) og 2 (8.37b) | `sprint-status.yaml`: begge done |
| 8609 tester, 13 minutter, 14.12 | CI-kjøringen 49184110208 på main, `1c8ed6da`, 14.12 kl. 00:18–00:32 UTC: «8498 passed, 111 skipped in 805.06s (0:13:25)», jobben 13 min 47 s (`gh run view`, bare lest) |
| De fire CI-jobbene og hva Windows og macOS kjører | `.github/workflows/tester.yml` |
| Tre Windows-tester kjøres ikke i CI | `.github/workflows/tester.yml` mot `tests/test_dobbeltklikk.py` |
| Regelen for lokale tester | Gruppens svar 07.12 kl. 22:21 i `docs/ai-prompts/2026-12-07.md` |
| Brukertest 3, testen av installasjonen 13.12 og README-prøvene | Overskriftene i `docs/brukertest.md` |
| 53 bilder i «Skjermene» | `docs/skjermene.md` |
| Lenkene i «Innhold» | Overskriftene i README-en; testen `test_hver_lenke_i_innhold_finner_sitt_anker` (01:53) |

## Spriket (til gruppen)

1. **CI.** Gruppens ord: «CI kjører alle [N] testene på Linux, Windows og macOS ved hver push». Det stemmer ikke: hele settet kjøres bare på Linux. Windows kjører porten og sjekken i dobbeltklikket, kveldshentingen og snarveien, og macOS porten og sjekken. Tre Windows-tester kjøres ikke i CI. Forslaget mitt, som står i README-en: «CI kjører hele settet, 8609 tester, på Linux ved hver push, og testene for dobbeltklikket på Windows og macOS, uten nettkall og uten ekte data.»
2. **«alle kjøres minst ett sted».** Den gamle README-en sa det. Med regelen fra 07.12 kjøres de tre Windows-testene `test_start_ps1_stopper_den_ekte_versjonen_i_en_mappe_med_git`, `test_start_ps1_kjenner_lytteren_i_netstat_uansett_tilstand` og `test_start_ps1_finner_lytteren_naar_tilstanden_er_feil` ikke lenger fast noe sted. Den første har et eget steg i CI som gjør det samme. Setningen er tatt ut, og kvalitetssikringen sier hvilke de er.
3. **U142** er bygget i 8.42 (`docs/ux-logg.md`), så «U140 og U142 står» stemmer ikke. Bare U140 står som ikke bygget, med U137 og U138 hvis 8.48 ikke flettes.
4. **Mac** har ingen snarvei. «Neste gang: dobbeltklikk snarveien» og «Snarveien heter «OSE Signal (demo)»» gjelder bare Windows, og Mac limer inn med Cmd+V. Står slik i README-en. «Gemma og den enkle installasjonen er laget for Windows» (01:15) stemmer ikke helt, fordi Mac også har dobbeltklikket; skrevet «Gemma og snarveien på skrivebordet er laget for Windows».
5. **Ledig plass.** Gruppen anslår ca. 5,5 GB. 8.47 krever 15,3 GB, eller 9,5 GB når Ollama finnes, etter Ollamas egne tall, ikke målt. Main sjekker ikke plassen og sier «noen GB». Står som plassholder til det er målt.
6. **Uten 8.47** sier vinduet allerede «Vinduet spør igjen neste gang» når Gemma feiler, så «uten løftet om at appen prøver igjen» passer ikke helt. Skrevet «vinduet spør igjen neste gang».
7. **README-prøvene «på en ny Windows-bruker».** Stemmer for 07.12. 13.12 brukte en testperson sin egen maskin (spesifikasjonen for 8.46), og 14.12 er ikke tatt ennå. Ordene er utelatt.
8. **«dag for dag med KI-oppsettet (8.42)».** KI-oppsettet (9b) ble flyttet fra 8.42 til 8.38. Kunne ikke avgjøre hva som menes, så punktet har «signalet dag for dag» som før.
9. **T/B/I (8.39) og tilbake-lenken (8.41)** er flettet, men punkt 5 under «Ferdig» har allerede 20 ord, grensen i `test_status_uten_storynumre_og_uten_kommando`. De står ikke i «Status». Forslag: gruppen velger om et annet ord skal ut, eller om grensen skal heves.
10. **«Følg en aksje» uten 8.46** gir en tom liste for en ny bruker. Varianten uten 8.46 sier at lista må leses inn med `--les-boerslista`.
11. **Brukertest 3** har skjemaet, men ikke noe resultat ennå. Lenken står.
12. **Målingene** er lagt til i «Dokumentene», som en egen linje. Gruppen avgjør om den skal stå.
13. **Refleksjonsrapporten** finnes ikke i repoet ennå. Plassholder.
14. **«Til faglærer»** er tatt ut helt. Det er min tolkning av 00:21 og samlet1: det den pekte på, står i «Dokumentene», og det som bare sto der, er flyttet dit.
15. **«Senere, ikke i v1»** er laget av punktene 01:15 med tilleggene i samlet1. Tolkningen er min.
16. **Klar.** Instruksjonen 00:15 tar ut «som kan startes når som helst», som `test_demoen_paa_dagtid_og_helgen_i_steg_8` sjekket. Testen er rettet til gruppens nye tekst.

## Regel 13: det som er borte fra README-en

Diffen mot `origin/main` er gått gjennom linje for linje. Det som ikke står i README-en lenger:

| Borte | Hvor det står nå, eller hvorfor |
|---|---|
| «Til faglærer» med fire avsnitt og lista | «Dokumentene» og «Kom i gang» (punkt 14 over) |
| «Den starter bare i en kopi fra ZIP-fila, ikke i en klon» | `docs/installasjon.md`, flyttet etter samlet1 |
| «Med Docker Desktop»: lenkene til `#med-docker-desktop` og `#demoen` | «Docker, uv, Linux og hjelp når du står fast: [Installasjonen]» |
| «Feiler «Hent Gemma», prøv en gang til.» | Erstattet av setningen om at vinduet spør igjen (uten 8.47) eller prøver igjen (med 8.47) |
| «og «Omvisning» øverst starter den igjen» | `docs/hjelp.md`, «Hva er «Omvisning»?». README-en sier bare at omvisningen starter |
| «før nettleseren åpner appen» om snarveien | Står i Ekstra punkt 3 uten 8.47; med 8.47 spør vinduet ikke |
| Linja om 390 px, med «127.0.0.1» | Bildesiden, «Smal skjerm, 390 px», og «Senere, ikke i v1» |
| «Versjon 1 er ferdig, og «Ekstra» under «Status» er det som er ferdig utover briefen.» | Gruppens setning 01:53, ordrett |
| Klar: «som kan startes når som helst» | Instruksjonen 00:15 (punkt 16) |
| Notatene: «Lagres i basen på maskinen» | «Notatkort, lagret i basen på maskinen» (00:15) |
| «Neste i v1» og «README-prøven står igjen» | Instruksjonen 00:24 |
| «Det som står under «Ekstra» … senest én uke før innleveringen» | Instruksjonen 00:24 |
| «brukertesten med én person» | «brukertestene og README-prøvene» (00:24) |
| «README-en med demoen først» | Demoen står ikke først lenger; «README-en og installasjonen med bilder i en egen fil» |
| Børsmeldinger i «Ferdig betyr» | «Senere, ikke i v1», med gruppens ordlyd |
| «Demoen** trenger ingen nøkkel» i API-nøkler | «Bare se demoen?» sier det |
| «Startskriptet spør etter nøkkelen første gang» | «Vinduet skriver nøkkelen i `.env`» og steg 5 |
| Under «Tester»: installasjonen av uv, «Første `uv sync` laster ned Python og pakkene», `--dokumentene`, «Alle testene skal bestå», testene som hoppes over, oppsettet | `docs/kvalitetssikring.md`, «Kjør testene selv» |
| «mellom 10 og 14 minutter på maskinen vår 08.11» | Erstattet av tiden i CI 14.12 (00:24) |
| «PC-en vår før hver commit» | Gjelder ikke etter 07.12 kl. 22:21; står som historikk i kvalitetssikringen |

Ingen krav er tatt ut uten at en instruksjon sier det, eller at det står et annet sted.

## Testene som er endret

Rettet bare der gruppens nye tekst krever det, og ikke mildere ellers (regel 25). Testene er ikke kjørt i økta («IKKE kjør pytest»); vinduet kjører dem med låsen. Linjene med et tall som skal måles, eller en variant for 8.46, 8.47 eller 8.48, er låst med en regex der tallet eller valget mellom de to variantene er den eneste friheten. Plassholderne passer ikke med noen av dem, så testene feiler til plassholderne er fylt, med vilje. Lista over hver test som er endret, står i commiten med testene og i rapporten til vinduet.

## Tekster som ikke er ordrett fra gruppen

- Steg 5 og 6 uten 8.47, og tillegget «, på Mac Cmd+V» og «Gemma på Windows» / «på skrivebordet i Windows» i 8.47-varianten
- «, på Mac «Start den ekte versjonen» igjen» i steg 7
- «Snarveien i Windows heter …» og varianten med uv og snarveien i «Bare se demoen?»
- Avsnittet om KI-teksten uten 8.47
- «Prøvd med ekte nøkkel»-punktet i «API-nøkler»
- Variantene for 8.46, 8.47 og 8.48 i tabellen og «Ekstra»
- Ekstra punkt 1 («og tre nivåer for omsetning på «Følg en aksje»») og 2 («som notatkort, ett per aksje»)
- «Senere, ikke i v1», utenom Børsmeldinger og setningen om Mac fra 00:28
- Linja om README-prøvene, og «README-en og installasjonen med bilder i en egen fil»
- Setningene under «Tester», og delen «Kjør testene selv» i kvalitetssikringen
- Linjene i «Dokumentene» som er nye eller utvidet, og delen «Smal skjerm, 390 px» på bildesiden

## Til gruppen

1. CI (sprik 1): gruppens ord «CI kjører alle [N] testene på Linux, Windows og macOS ved hver push». Mitt forslag: «CI kjører hele settet, 8609 tester, på Linux ved hver push, og testene for dobbeltklikket på Windows og macOS, uten nettkall og uten ekte data.»
2. Mac (sprik 4): gruppens ord «Gemma og den enkle installasjonen er laget for Windows». Mitt forslag: «Gemma og snarveien på skrivebordet er laget for Windows.»
3. README-prøvene (sprik 7): gruppens ord «på en ny Windows-bruker». Mitt forslag: «README-prøvene ble tatt 07.12, 13.12 og 14.12: [README-prøvene](docs/brukertest.md#readme-prøvene).»
4. Uten 8.47 (sprik 6): gruppens ord «uten løftet om at appen prøver igjen». Mitt forslag: «Feiler hentingen, starter appen uten KI-tekst, og vinduet spør igjen neste gang.»
5. U142 (sprik 3): gruppens ord «U140 og U142 står». Mitt forslag: «[[8.48 flettet: U140 | 8.48 ikke flettet: U137, U138 og U140]] fra brukertest 2».
6. Punkt 8, 9, 12, 14 og 15 over trenger et svar før fletting.
