---
title: 'Story 9.35: README-en før innleveringen'
type: 'chore'
created: '2026-12-14'
updated: 2026-12-14T20:02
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
| Lenken til «Kort fortalt» i PRD-en og lenken rett til `prd.md` | Ikke i gruppens mal 02:00 (`ec26817d`), som går foran; «Dokumentene» lenker til mappa med PRD-en |
| Lenkene til `docs/epost-til-eodhd.md` og `docs/epost-til-euronext.md` | Ikke i malen 02:00. `docs/kilder-og-rettigheter.md`, som «Dokumentene» lenker til, lenker til e-posten til EODHD og nevner den til Euronext med stien. Åpent: ingen lenke går til e-posten til Euronext lenger (regel 19) |
| Setningen om KI-assistenten ved «Designen» («KI-assistenten i Claude-appen tegnet designforslaget …») | Ikke i malen 02:00, og ikke i `docs/designen.md`. Åpent: gruppen avgjør om den skal stå et sted |
| «Snarveien i Windows heter «OSE Signal (demo)», og begge kan ligge på samme maskin.» | Sto i «Bare se demoen?», som er tatt ut med gruppens tekst 14:05–15:10 (`bcc2f20f`); snarveiene står i tabellen i steg 6 |
| Bildet av toppen av oversikten øverst | Byttet med toppen av aksjesiden (12:55, `b487e8b1`). Fila vises ikke lenger noe sted. Åpent |

Ingen krav er tatt ut uten at en instruksjon sier det, eller at det står et annet sted.

## Testene som er endret

Rettet bare der gruppens nye tekst krever det, og ikke mildere ellers (regel 25). Testene som var låst med en regex for plassholderne for 8.46, 8.47 og de målte tallene, sjekker nå den avgjorte teksten ordrett (svaret 14.12 kl. 18:35). Plassholderne som står igjen, for 8.48, 8.49, bildehistorikken og refleksjonsrapporten, er ikke avgjort, og testene som leser dem, feiler til de er fylt, med vilje. Instruksjonene står i dagsfila 14.12; commitene er de på grenen.

| Test | Gjort | Grunn |
|---|---|---|
| `test_docker.py`: hjelperne `_tabellen`, `_statuslister`, `_knappen_med_bildene` og konstantene `TABELLHODET`, `PILENE_I_KOM_I_GANG`, `EKSTRA_FERDIG`; nye `OVERSKRIFTENE_I_KOM_I_GANG`, `TABELLOVERSKRIFTEN`, `ANBEFALINGEN_I_INSTALLASJONEN`, `SETNINGEN_OM_EKSTRA`, `TOPPBILDET`, `FLERE_BILDER`, `DEN_EKTE_BILDELINJEN`, `_kjoer_testene`, `LENKENE_ETTER_TIL_FAGLAERER`, `LENKENE_BORTE_ETTER_MALEN`; `_tabelldelene` tatt bort | skrevet om | Én tabell under ny overskrift, ekte versjon først (14:05–15:10, `bcc2f20f`); listene i «Status» under `###` (00:24, malen 02:00, `ec26817d`); pila «Demoen: uten nøkkel» (13:50 og 13:55, `f092764c`); delene på bildesiden (samlet 1 av 3, `58843c32`, og 01:21); «Ekstra, ferdig» etter malen |
| `TestReadme::test_du_trenger_versjonene` | skrevet om | Mac ordrett (15:20, `29675689`) |
| `TestReadme::test_demoen_paa_dagtid_og_helgen_i_steg_8` | skrevet om | Raden «Klar» ordrett: uten «når som helst» (regel 13, «Klar»), uten bonuskvoten (malen 02:00) og med ca. 8 minutter (18:35) |
| `TestReadme::test_demoen_foerst_og_zip_foer_kommandoene` | skrevet om | Anbefalingen ordrett (13:50 og 13:55, `f092764c`), fem overskrifter (`bcc2f20f`) |
| `TestReadme::test_testene_uten_docker` | flyttet til «Kjør testene selv» | Regel 13, «Under «Tester»: installasjonen av uv …» (01:08–01:23) |
| `TestReadme::test_forklaringen_i_tester_staar_bak_en_knapp` | flyttet til «Kjør testene selv» | Regel 13, «Under «Tester»» og «PC-en vår før hver commit» |
| `TestReadme::test_bildene_er_de_tre_fra_gjennomgangen_og_ci_merket` | skrevet om | Toppbildet (12:55, `b487e8b1`); bildene ved 390 px på bildesiden (01:21) |
| `TestBildeneAvAppen::test_knappen_staar_rett_under_beskrivelsen_og_er_lukket` | skrevet om | Innledningen (12:37, 12:50, `8476154b`; 12:58, `eabf7369`), toppbildet (12:55) og «Innhold» (01:53); regel 13, «Til faglærer» |
| `TestBildeneAvAppen::test_bildene_av_appen_staar_bare_i_knappen` | skrevet om | Toppbildet, linja om 390 px ute (regel 13), lenken til «Den ekte versjonen» på bildesiden (`58843c32`) |
| `TestBildeneAvAppen::test_mobillinja_lenker_til_mappa_med_bildene_ved_390_px` | flyttet til bildesiden | Regel 13, «Linja om 390 px» (01:21) |
| `TestBildeneAvAppen::test_hver_bildelenke_peker_paa_en_fil_som_finnes` | skrevet om | Lenker med anker til bildesiden (`58843c32`); ankeret sjekkes |
| `TestBildeneAvAppen::test_mappa_har_bare_bilder_og_video_av_appen` | skrevet om | Toppbildet er en ny fil i mappa (`b487e8b1`) |
| `TestSkjermbildet::test_bildet_staar_i_knappen_og_ikke_under_til_faglaerer` | skrevet om | Regel 13, «Til faglærer» (00:21, samlet1 01:23) |
| `TestReadmeForNybegynnere::test_til_faglaerer_begynner_med_demoen_den_ekte_versjonen_og_testene` | pensjonert | Regel 13, «Til faglærer» |
| `TestReadmeForNybegynnere::test_til_faglaerer_er_fire_punkter_med_alle_lenkene` | skrevet om | Regel 13, «Til faglærer» og «Med Docker Desktop»; hver lenke fra lista står fortsatt, eller står i `LENKENE_ETTER_TIL_FAGLAERER` med grunnen. Ankeret i en lenke til en annen fil sjekkes fortsatt (tatt ut ved en feil i første omskriving, satt tilbake) |
| `TestReadmeForNybegynnere::test_til_faglaerer_lenker_til_briefen_med_gjeldende_tag` | skrevet om | «Dokumentene» har «versjon 8», ikke taggen (malen 02:00); nummeret følger gjeldende tag i CLAUDE.md |
| `TestReadmeForNybegynnere::test_tabellen_nevner_begge_og_hvilken_som_er_anbefalt` | skrevet om | Anbefalingen er snudd (13:50 og 13:55), hodet med ekte versjon først (`bcc2f20f`) |
| `TestReadmeForNybegynnere::test_installasjonen_av_uv_staar_foer_uv_sync` | flyttet til «Kjør testene selv» | Regel 13, «Under «Tester»» og «mellom 10 og 14 minutter» |
| `TestReadmeForNybegynnere::test_til_faglaerer_og_kom_i_gang_foer_status` | skrevet om | Rekkefølgen etter innledningen, toppbildet og «Innhold»; regel 13, «Til faglærer» |
| `TestReadmeForNybegynnere::test_beskrivelsen_foelger_koden_og_gir_ikke_raad` | skrevet om | Innledningen (12:37, 12:50 og 12:58); de samme tallene fra koden |
| `TestReadmeForNybegynnere::test_innhold_lenker_til_hovedoverskriftene` | skrevet om | «Kom i gang» peker på ankeret til hele overskriften (01:53) |
| `TestReadmeForNybegynnere::test_status_uten_storynumre_og_uten_kommando` | skrevet om | Regel 13, «Neste i v1», «Det som står under «Ekstra» …» og «Børsmeldinger» (00:24, malen 02:00). Grensen på 20 ord per punkt er erstattet av punktene ordrett i `test_readme_runden_9_32.py` |
| `TestReadmeDemoenAnbefales::test_kom_i_gang_anbefaler_demoen_for_faglaerer_og_sensor` | skrevet om, nytt navn `test_kom_i_gang_anbefaler_den_ekte_versjonen`, i `OMDOEPT` | Anbefalingen er snudd (13:50 og 13:55, `f092764c`; 14:05, `0530ff51`; 14:35, `31809510`); begge avsnittene ordrett. Lenken `](#den-ekte-versjonen)` sjekkes nå bare i installasjonen; i README-en sto den under «Til faglærer» (regel 13, «Til faglærer»), og ankeret står for appen |
| `TestReadmeDemoenAnbefales::test_ingen_anbefalt_ved_den_ekte_versjonen` | pensjonert, sjekkene flyttet til testen over | Overskriften heter «Den ekte versjonen (anbefalt)» (14:35, `31809510`) |
| `TestReadmeDemoenAnbefales::test_delen_om_den_lokale_modellen_sier_at_den_er_valgfri` | skrevet om | Første setning ordrett (`f092764c`) |
| `TestReadmeDemoenAnbefales::test_interesse_handelsvolum_oeverst` | skrevet om | Punktet «Interesse – …» ordrett (12:37 og 12:50) |
| `TestReadmeDemoenAnbefales::test_ingen_av_de_ekstra_staar_under_neste_i_v1` | skrevet om | Regel 13, «Neste i v1» og «Det som står under «Ekstra» …»; sakene i `EKSTRA_FERDIG` etter malen 02:00 |
| `TestReadmeBakPiler::test_demoen_den_ekte_versjonen_dokumentlista_og_mappestrukturen_bak_hver_sin_pil` | skrevet om | «Dokumentene» uten pil (malen 02:00); lenken i «Velg versjon» (`bcc2f20f`) |
| `TestReadmeBakPiler::test_innholdet_i_pilene_er_det_samme_som_foer` | avtrykkene satt på nytt | Den ekte versjonen (`f092764c`), «Dokumentene» uten pil og «Mappestruktur» (malen 02:00). Avtrykkene har plassholderne for 8.48, bildehistorikken og refleksjonsrapporten, og settes på nytt når de fylles |
| `TestReadmeBakPiler::test_det_som_er_flyttet_bak_pilene_er_det_samme_som_foer` | avtrykkene satt på nytt | «Velg vei» (`31809510`), «Du trenger» (`29675689`), «Med Docker Desktop» (`bcc2f20f`), «Slik virker dobbeltklikket» (`cc9306ce`, `f135ae3f`) |
| `TestReadmeBakPiler::test_pila_til_demoen_sier_at_den_er_anbefalt_for_faglaerer_og_sensor` | skrevet om, nytt navn `test_pila_til_demoen_sier_at_den_er_uten_noekkel`, i `OMDOEPT` | Pila heter «Demoen: uten nøkkel» (`f092764c`) |
| `TestReadmeBakPiler::test_under_tester_staar_kommandoene_og_lenken_synlig` | flyttet til «Kjør testene selv» | Regel 13, «Under «Tester»» |
| `TestReadmeBakPiler::test_hvert_steg_hver_kommando_og_hver_lenke_fra_foer_finnes` | skrevet om | Stegene for den ekte versjonen i fet skrift (`bcc2f20f`); kommandoene for uv i kvalitetssikringen; lenkene som står færre ganger, i `LENKENE_BORTE_ETTER_MALEN` med grunnen og der de står nå |
| `test_de_fire_avsnittene_til_faglaereren_staar_ordrett` | pensjonert | Regel 13, «Til faglærer» |
| `TestReadmeEtterDemoen::test_tallene_20_og_16_stemmer_med_koden` | skrevet om | Avsnittet om kallene i pila «Den ekte versjonen» i installasjonen har tallene som README-en (13:50 og 13:55, steg 1, `f092764c`): «Med 15 aksjer brukes 16 av 20 kall, og 4 er til overs», og setningen med 18 aksjer. Setningene ordrett, og tallene regnes fortsatt av koden (`fetch_prices.py`, `valg.TAK`, `AKSJEUNIVERS`) |
| `TestHovedveien::test_dobbeltklikket_staar_foerst_og_ikke_bak_en_pil` | skrevet om | Fem overskrifter, ankrene og titlene på de seks stegene ordrett (`bcc2f20f`, `31809510`); anbefalingen i installasjonen ordrett (`f092764c`) |
| `TestHovedveien::test_tabellen_staar_uten_pil_foer_til_faglaerer` | skrevet om | 11 rader i fast rekkefølge (00:15), én tabell uten knapp (`bcc2f20f`) |
| `TestHovedveien::test_pila_og_tabellen_har_hvert_sitt_navn` | skrevet om | Tabellen heter som overskriften (`bcc2f20f`) |
| `TestHovedveien::test_linja_om_linux_lenker_til_docker_og_uv` | skrevet om | Anbefalingen over ordrett (`f092764c`) |
| `TestHovedveien::test_zip_lenken_gaar_til_main_i_dette_repoet` | skrevet om | Lenken står også i steg 1 for demoen (`bcc2f20f`) |
| `TestHovedveien::test_tabellen_og_du_trenger_sier_ikke_at_docker_trengs` | skrevet om | Raden «Trenger» ordrett, med plassen fra 8.47 (18:35) |
| `TestHovedveien::test_til_faglaerer_viser_foerst_til_dobbeltklikket_og_saa_til_docker` | skrevet om | Regel 13, «Til faglærer»; rekkefølgen i «Kom i gang» |
| `TestKortFortalt::test_readme_lenker_til_kort_fortalt_under_til_faglaerer` | pensjonert | Lenken til «Kort fortalt» er ikke i malen 02:00 (`ec26817d`); ny rad i regel 13-tabellen |
| `TestInstallasjonen::test_dokumentene_og_mappestrukturen_lenker_til_installasjonen` | skrevet om | Lenken står i linja «Plan og krav» (malen 02:00) |
| `TestInstallasjonen::test_testene_leser_delene_i_installasjonen_og_ingen_er_borte` | skrevet om | Gulvet for `test_docker.py` 156 → 155 (tre pensjonert, én slått sammen, tre nye navn er de samme testene); `_kjoer_testene` er en leser; nye navn i lista; steg 1 heter «**1. Last ned appen**» |
| `test_kvalitetssikring.py`: `OMDOEPT` | to nye linjer | De to nye navnene over; vedlegget fra 17.10 nevner de gamle |
| `test_readme_runden_9_32.py`: `test_tre_rader_staar_synlige_rett_under_linja`, `test_ingen_rad_staar_to_ganger_og_ingen_er_borte` | skrevet om | Radene ordrett i stedet for avtrykk og regex, med ekte versjon først (`bcc2f20f`), plassen fra 8.47 (`870b8036`), tiden (18:35) og 8.46; KI-tekst har de to variantene for 8.49 |
| `test_readme_runden_9_32.py`: `test_avsnittene_under_knappene_staar_synlige_med_lenkene` | skrevet om | Advarselen står i steg 3 for hver versjon, ordrett (`bcc2f20f`); feilen med indeksen 2 rettet |
| `test_readme_runden_9_32.py`: `test_status_har_tre_knapper_med_de_samme_punktene`, `test_linja_under_status_har_tallene_fra_listene` | skrevet om | «Ekstra» bare med varianten for flettet (8.46, 8.48, 8.47 avgjort 18:35); Mac (`29675689`); «Funnene som ikke ble bygget» ute (14:50, `f4bb8168`); linja med prøven 14.12 (18:35) |
| `test_readme_runden_9_32.py`: `test_mobil_staar_bare_i_linja_om_bildene_fra_smal_skjerm` | skrevet om | Rekkefølgen på overskriftene i «Kom i gang» (`bcc2f20f`) |
| `test_vis_meg_rundt_8_26.py`: `_tabellraden`, `TestTabellenOmForskjellene` (`test_notatene`, `test_neste_henting`, `test_aapne_eodhd`, `test_ki_teksten`, `test_endringer_i_lista`, `test_dagen`, `test_investorsiden`, `test_anbefalingen_som_foer`) | skrevet om | Kolonnene byttet og radene etter gruppens tekst (`bcc2f20f`, malen 02:00); anbefalingen (14:05, `0530ff51`; 14:40, `2b20ac28`) |
| `test_vis_meg_rundt_8_26.py`: `TestTilFaglaererEtterSvaret::test_hovedflyten_staar_ute_og_demoen_viser_til_omvisningen`, `test_brukertesten_med_lenke` | skrevet om | Steg 5 og demoens steg 4 ordrett (`bcc2f20f`, `2b20ac28`); lenkene i «Dokumentene» (`dae0d75b`, 13:30) |
| `test_vis_meg_rundt_8_26.py::TestReadmenSierAtV1ErFerdig::test_status_om_endringer_i_lista_i_demoen` | skrevet om | Raden «Endringer i lista» med ekte versjon først (`bcc2f20f`) |
| `test_dobbeltklikk.py::test_readme_og_hjelpen_har_advarselen_og_godkjenningen` | skrevet om | Steg 3 for begge versjonene ordrett; «Bare se demoen?» ute (`bcc2f20f`) |
| `test_demo.py::TestLenkenTilDenEkteVersjonen::test_lenken_gaar_til_ankeret_i_readme` | skrevet om | Ankeret står over «Den ekte versjonen (anbefalt)» (`bcc2f20f`, `31809510`) |
| `test_boersometer.py::TestKartet::test_hjelpen_sier_det` | skrevet om | Punktet i «Ferdig» ordrett, uten «med knappene» (malen 02:00) |
| `test_skjermene_9_26.py::test_tallene_i_readme_og_matrisen_stemmer` | skrevet om | «(N bilder)» i «Dokumentene» (malen 02:00) |
| `test_ikonet_og_snarveien_3_6.py::TestDokumentene::test_readme_og_installasjonen` | skrevet om | Snarveiene i tabellen i steg 6 og ikonet i «Ekstra» ordrett; «Senere, ikke i v1» er en overskrift. Setningen om at begge snarveiene kan ligge på samme maskin, sto i «Bare se demoen?» (`bcc2f20f`) |
| `test_designen_9_30.py::test_readme_viser_til_designen_under_til_faglaerer` | skrevet om, delvis pensjonert | Lenken i «Plan og krav» (malen 02:00). Setningen om KI-assistenten er ikke i malen; ny rad i regel 13-tabellen |
| `test_uklare_krav_9_29.py`: `_med_docker`, `test_med_docker_sier_det_installasjonen_sier_om_noekkelen_og_grafikkortet` | skrevet om | Streken under «Kom i gang» (malen 02:00); «Trenger» med ekte versjon først, hele raden ordrett, og nøkkelen i steg 4 (`bcc2f20f`, 8.47 avgjort 18:35) |
| `test_installasjonen_uten_hjelp_8_47.py::TestDokumentene::test_readme_har_setningen_om_mac_ordrett` (fra main, 8.47) | skrevet om | Setningen fra 00:28 sto i linja «Ekte kurser:», som er erstattet av gruppens «Kom i gang» (14:05–15:10, del 2, `bcc2f20f`). Gruppens setning om Mac under «KI-teksten» sjekkes ordrett, én gang og sist i delen, og setningen fra 00:28 skal ikke stå |
| `test_dobbeltklikk.py::test_uv_installeres_med_den_offisielle_installasjonen` (fletting med 8.47) | slått sammen | 8.47 sitt innhold (uten spørsmål, `OSE_START_UTEN_INSTALLASJON` før installasjonen) og stedet fra 9.35 (installasjonen av uv står i «Kjør testene selv», 01:08–01:23) |
| `test_docker.py`: `AVTRYKK_I_KOM_I_GANG["Slik virker dobbeltklikket"]` (fletting med 8.47) | avtrykket satt på nytt | Pila har både teksten fra 8.47 og `sjekk_noekkel.py` og `ki_last.py` fra 9.35 (`cc9306ce`); de andre avtrykkene i pilene er uendret |

**Åpne punkter fra testene.** Testene under feiler til plassholderne er fylt: `test_docker.py` (`test_mappestrukturen_nevner_bildene`, `test_mappestrukturen_lenker_til_stier_i_repoet`, `test_bildene_av_appen_staar_bare_i_knappen`, `test_knappen_staar_rett_under_beskrivelsen_og_er_lukket`, `test_hver_bildelenke_peker_paa_en_fil_som_finnes`, `test_lenkene_virker`, `test_til_faglaerer_er_fire_punkter_med_alle_lenkene` og `test_tabellen_staar_uten_pil_foer_til_faglaerer`), `test_readme.py` (to), `test_readme_runden_9_32.py::test_de_sju_andre_staar_bak_knappen_i_samme_rekkefoelge`, `test_vis_meg_rundt_8_26.py::TestTabellenOmForskjellene::test_ki_teksten` og `test_skjermene_9_26.py::test_tallene_i_readme_og_matrisen_stemmer`. Bildet av toppen av oversikten, `docs/appen/oversikten-topp-demo.png`, vises ikke lenger noe sted etter at toppbildet ble byttet (12:55); fila står i mappa og i «Mappestruktur». Gruppen avgjør om den skal på bildesiden eller tas bort.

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

**Gruppens svar 14.12 kl. 19:59** (rådet anbefalte det): ja til alle ti punktene slik forslaget står i README-en, og ja til pausen på 15 sekunder i `docs/installasjon.md` med samme ordlyd som i vinduet. Markørene er løst etter betingelsene i dem: 8.49 og bildehistorikken er ikke flettet før README-en, og bildene for 8.48 står som filene er nå. Testene under «Åpne punkter fra testene» er kjørt på nytt etter det.
