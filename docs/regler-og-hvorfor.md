---
title: "Reglene for KI-øktene, og hvorfor de kom"
status: aktiv
created: 2026-12-14
updated: 2026-12-14T15:07
---

# Reglene for KI-øktene, og hvorfor de kom

[Tilbake til README](../README.md)

*Lagt til 2026-12-14 (gruppens svar kl. 10:55 og 14:42, ført av vinduet):* én rad per regel i [`CLAUDE.md`](../CLAUDE.md). Datoen er commiten som først hadde regelen (`git log -S` på overskriften). «Hva som skjedde» lenker til refleksjonsloggen eller dagsfila der tilfellet står. Står det «ikke funnet», er tilfellet ikke funnet i refleksjonsloggen eller dagsfilene. Reglene 1–14 kom samlet 23.09: ti fra øktene 22.–23.09, og fire som til da bare lå i minnefiler på én maskin (commiten `5420595`).

| Regel | Kort | Kom (git) | Hva som skjedde | Hva den hindrer |
|---|---|---|---|---|
| 1 | Innlimte instruksjoner ender med en sluttmarkør; mangler den, gjøres ingenting | 23.09 (`5420595`), formen uten norske bokstaver 24.09 (`19de09e`) | Påstander og tekst fra en økt som ikke hadde hele kilden ([20.–21.09](reflection-log.md#200921092026--fem-ganger-på-to-døgn-påstander-fra-en-økt-uten-tilgang-til-kilden)) | At en avkortet instruksjon utføres halvveis |
| 2 | Vis, vent, skriv: ber gruppen om å se noe først, ender turen med visningen | 23.09 (`5420595`) | Ikke funnet i refleksjonsloggen eller dagsfilene | At noe skrives før gruppen har sett det |
| 3 | Ingen påstand uten oppslag, heller ikke i en innlimt instruksjon | 23.09 (`5420595`), instruksjonene 23.09 (`930f522`) | Fem påstander på to døgn fra en økt uten kilden ([20.–21.09](reflection-log.md#200921092026--fem-ganger-på-to-døgn-påstander-fra-en-økt-uten-tilgang-til-kilden)), og [en instruksjon er en påstand](reflection-log.md#23092026--en-instruksjon-er-en-påstand) (23.09) | Påstander om kode, filer og historikk som ingen har slått opp |
| 4 | `updated` og klokkeslett tas fra `date`, aldri for hånd | 23.09 (`5420595`), klokkeslett i Utført-linjer 13.10 | 13.10 hadde to Utført-linjer et klokkeslett etter commiten de sto i (`CLAUDE.md`, regel 4) | Tidspunkter som er gjettet |
| 5 | Memloggene er append-only; en feil rettes med en ny linje | 23.09 (`5420595`), advarselen om `memlog.py` 24.09 (`73060d9`) | En instruksjon påsto noe regelen ikke sa ([fire regler, 24.09](reflection-log.md#24092026--fire-regler-hver-med-et-tilfelle-bak)) | At historikk skrives om |
| 6 | Ingen nettverkskall i tester, og ingen API-kall uten avtale | 23.09 (`5420595`) | AD-8 i arkitekturen, håndhevet i `tests/conftest.py`. Tilfellet: ikke funnet | Tester som bruker kvoten eller avhenger av nettet |
| 7 | Aldri force-push; hent før push | 23.09 (`5420595`) | Ikke funnet | At commits andre har hentet, forsvinner |
| 8 | Én sak per commit | 23.09 (`5420595`) | Ikke funnet | Commits som ikke kan leses eller tas tilbake hver for seg |
| 9 | Ingenting bygges før det er sagt fra | 23.09 (`5420595`) | Ikke funnet | Kode gruppen ikke har bedt om |
| 10 | `_privat/`, `data/` og `.env` committes aldri | 23.09 (`5420595`) | Ikke funnet | Nøkler, rådata og private notater i repoet |
| 11 | Siter bare det du har lest i samme økt | 23.09 (`5420595`) | En klausul fra Euronexts vilkår ble gjengitt i anførselstegn uten å være lest ([tilfelle 4](reflection-log.md#tilfelle-4-et-sitat-som-ikke-fantes), 21.09) | Sitater som er rekonstruert |
| 12 | Når to dokumenter oppgir samme tall ulikt, skriv det de er enige om | 23.09 (`5420595`) | Flyttet fra en minnefil på én maskin ([23.09](reflection-log.md#23092026--regler-som-bare-fantes-i-ett-minne)) | At ett av to tall velges uten grunn |
| 13 | Diff etter omskriving, og let etter krav som er borte | 23.09 (`5420595`) | Seks krav måtte berges fra utkastmappa etter en språkvask ([20.09](reflection-log.md#20092026--seks-krav-berget-fra-utkastmappa-og-to-måter-å-miste-dem-på)) | At en omskriving fjerner krav |
| 14 | PRD-en revideres i samme mappe | 23.09 (`5420595`) | Flyttet fra en minnefil på én maskin ([23.09](reflection-log.md#23092026--regler-som-bare-fantes-i-ett-minne)) | To PRD-er side om side |
| 15 | Kvoten sjekkes ved øktstart med `/api/user` | 23.09 (`8f05a17`), GMT presisert 04.10 | [Kvoten brukt opp med vilje](reflection-log.md#23092026--kvoten-brukt-opp-med-vilje) (23.09); kvotesjekken 04.10 kl. 01:00 ([dagsfila](ai-prompts/2026-10-04.md)) | At kall brukes uten at noen vet hva som er igjen |
| 16 | Ingen rå enkeltverdier fra kildene i sporede filer | 24.09 (`19de09e`) | Verdier for én aksje ble skrevet inn etter at `CLAUDE.md` fantes ([fire regler, 24.09](reflection-log.md#24092026--fire-regler-hver-med-et-tilfelle-bak)) | At data fra EODHD deles i repoet |
| 17 | Product Brief er låst, og endres bare med en ny tag | 24.09 (`7c20365`) | Briefen ble levert som arbeidskrav ([fire regler, 24.09](reflection-log.md#24092026--fire-regler-hver-med-et-tilfelle-bak)) | At det innleverte arbeidskravet endres i ettertid |
| 18 | Hver instruksjon lagres ordrett, med en Utført-linje | 24.09 (`d244e65`), overskriften 26.09 (`77a9d1c`) | Emnesiden krever dokumentasjon av KI-bruken ([fire regler, 24.09](reflection-log.md#24092026--fire-regler-hver-med-et-tilfelle-bak)); et «ja» 26.09 ga `a23b3e5` uten å bli ført ([dagsfila](ai-prompts/2026-09-26.md)) | Prompter som ikke er dokumentert |
| 19 | README-en følger repoet | 25.09 (`05d20f5`) | Dokumentlista i README-en sto uendret fra 21.09 ([fire regler, 24.09](reflection-log.md#24092026--fire-regler-hver-med-et-tilfelle-bak)) | En README som peker på det som ikke finnes |
| 20 | Felles arbeid står på begge, med Co-authored-by | 25.09 (`601d538`) | En commit ble ført av den ene, men sto med den andre som forfatter (`b4cb9f2`, [25.09](reflection-log.md#25092026--felles-arbeid-felles-commits)) | At felles arbeid ser ut som én persons |
| 21 | Tall skrives norsk der de leses, og som tall der de regnes | 29.09 (`01adeae`) | Sidene viste punktum, mens dokumentene hadde komma ([dagsfila](ai-prompts/2026-09-29.md)) | Tall med ulikt format på sidene og i dokumentene |
| 22 | En gren bruker bare testbaser | 08.10 (`249853e`) | En vurdering som er skrevet, kan ikke slettes (AD-7); gruppen avgjorde 05.10 kl. 19:17 ([dagsfila](ai-prompts/2026-10-05.md)) | Feil fra en gren i basen som ikke kan rettes |
| 23 | `ruff` før en commit | 17.10 (`faaa36c`) | Story 9.7, gruppens svar kl. 22:38–22:42 ([dagsfila](ai-prompts/2026-10-17.md)) | Rot og feil som en linter finner |
| 24 | Sesjonsloggen skrives på slutten av hver instruksjon | 28.10 (`ae5b330`) | Gruppens svar 26.10 kl. 21:09 ([dagsfila](ai-prompts/2026-10-26.md)) | At det som ble gjort og står igjen, bare finnes i en terminal |
| 25 | Funn på middels eller over som følger av et svar, står åpne til gruppen har svart | 05.11 (`2dd03e7`) | ECH1 i PR #114 ble satt ned fra middels til lav og flettet med funnet åpent ([05.11](reflection-log.md#05112026--to-pr-er-flettet-med-designet-prd-en-låst-ferdig-for-kveldsjobben-og-regel-25)) | At graden settes ned for å kunne flette |
| 26 | Bare vinduet henter main inn i hovedmappa, etter «Begge er lukket» | 11.12 (`96199ec`) | Gruppens svar kl. 17:16, 17:22 og 17:27 ([dagsfila](ai-prompts/2026-12-11.md)) | At appen som kjører fra hovedmappa, lastes på nytt eller migrerer basen midt i bruk |

## Gruppens stående svar

Svar som gjelder til de oppheves, og som ikke er regler i `CLAUDE.md`.

| Dato | Svaret | Hvor |
|---|---|---|
| 08.12 kl. 21:43 | Lave funn og spørsmål bygges etter forslaget uten å vente; middels og høye legges fram (regel 25). Natta kan brukes til bygging, men det flettes ikke om natta. Én byggeagent om gangen | [dagsfila 08.12](ai-prompts/2026-12-08.md) |
| 08.12 | Agentene og økta på Opus til og med 13.12 | [dagsfila 08.12](ai-prompts/2026-12-08.md) |
| 08.12 | Aldri to pytest samtidig; låsen `pytest.lock` deles av vinduet og byggeagenten | [dagsfila 08.12](ai-prompts/2026-12-08.md) |
| 09.12 kl. 21:20 | Main skal være ferdig og grønn mandag 14.12 om kvelden; ingen fletting mandag kveld eller natt til tirsdag | [dagsfila 09.12](ai-prompts/2026-12-09.md) |
| 08.11 kl. 22:14 | Avgjørelser føres som gruppens, også når svaret gis av én i økta (regel 20) | [dagsfila 09.11](ai-prompts/2026-11-09.md) |

[Tilbake til README](../README.md)
