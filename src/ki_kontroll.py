"""Kontrollen i FR-603: KI-teksten sier ikke mer enn grunnlaget - story 10.2.

Én ren funksjon, som hentekommandoen kaller foer teksten logges som bestaatt
(story 10.2, PR F). Den bygger paa kjennetegn som kan observeres, ikke paa en
sikkerhetsscore fra modellen. Fire punkter:

1. Retning og styrke. Sier teksten hva retningen eller styrken er, skal det
   vaere regelens. Det sjekkes der teksten sier det («retningen er blandet»,
   «to av de tre sjekkene», «ingen sjekk ga utslag»), ikke som enkeltord:
   «positiv» og «negativ» staar naturlig i en tekst om retningen Blandet, og
   «ingen» er et vanlig ord. «Trendens retning er positiv» handler om én
   sjekk, ikke signalet, og sjekkes ikke.
   Story 10.2d: retningen leses ogsaa der teksten sier den om hele
   signalet, i formene Gemma skriver: «signalet er Negativt», «signalet er
   av typen Ingen», «Signalet for MOWI er positivt», «Dagens signal er
   blandet», med opptil to fyll- eller gradsord («signalet er altsaa
   positivt», «samlet sett», «klart»), i anfoerselstegn eller fet skrift
   («Positivt», **Negativt**), med omvendt ordstilling («Samlet er signalet
   positivt», «Derfor er retningen negativ»), «retningen paa signalet er
   blandet», og «et positivt signal» naar subjektet er signalet eller
   teksten begynner med «Dette er» eller «Det er». Andre steder kan «det er
   et positivt signal» vise til én sjekk, og da sjekkes det ikke.
   «Signalet er ingen» leses bare med «av typen» foran eller et skilletegn
   eller «fordi» etter, saa «Signalet er ingen garanti» ikke er en retning.
   Styrken leses ogsaa i «av styrke tre» og «av signalstyrke tre». Det som
   gjelder én sjekk, sjekkes fortsatt ikke: «Trenden ga et positivt utslag»
   eller «signal», «Trend-signalet», «Trendens bidrag til signalet er
   positivt», «Signalet er positivt for trenden» og «Hver sjekk er av
   styrke én». Det kjennes paa ordene trend, bevegelse, interesse, sjekk,
   kurs, volum og utslag i de tre ordene foran, eller etter «for» eller
   «paa» rett etter retningen.
2. Tallene. Bare antall fra grunnlaget (styrken) og regelens faste tall er
   lov: tre sjekker, 50 i MA50, 20 dager i vinduene og 2 i terskelen. Tall
   skrevet med ord sjekkes ogsaa, som «femti», «femdagssnittet» og
   «femtifem». Et desimaltall, en prosent, et beloep eller en mengde som
   «dobbelt» er aldri lov, fordi grunnlaget ikke har dem. Fortegnene (+1, 0
   og -1) er ikke antall, og prompten ber modellen skrive dem med ord.
   Story 10.2e: et tall er lov bare naar det er et av antallene i
   grunnlaget (ANTALLENE i ki_grunnlag.py) eller et av regelens faste tall.
   Fra 10.2i er styrken det eneste antallet i grunnlaget (gjennomgangen, VG6).
3. Raad. Ingen ord som gir raad (NFR-06), ogsaa «alternativ for investorer»,
   «investerings-» og «raadgiver» fra malinger.md §19, og raad om aa holde.
4. Gjetning. Ingen ord som gjetter eller spaar, og ingen aarsak som ikke staar
   i grunnlaget, som nyheter eller kontrakter. En forklaring av regelen selv
   er lov, som «fordi ingen sjekk ga utslag» naar ingen ga det. «Resultat»
   staar ikke i lista (FR-603, 05.10), fordi det i §19 viste til sjekkene.

Story 10.2e, under punkt 1: sier teksten at hovedindeksen eller bransjen
steg, falt eller var uendret, skal det stemme med grunnlaget, og mangler
feltet, stoppes utsagnet. Det samme gjelder antallet aksjer som steg eller
falt («ni aksjer steg»), og dagene («tre børsdager på rad»). (Hovedindeksen,
bransjen og antallet er erstattet av svarene 5.11 kl. 19:13 og 23:36, nederst.)

Gruppens svar 24.10 kl. 21:49, under punkt 1: et utsagn om én sjekk, med
navnet og utslaget («interessen ga et positivt utslag», «bevegelse og
interesse ga ikke noe utslag», «ingen sjekk ga utslag på interesse»), skal
stemme med fortegnet i grunnlaget. «Ingen sjekk ga utslag på» en sjekk er et
utsagn om den sjekken, ikke om styrken. «Minst» om dagene er lov bare naar
grunnlaget har dager_merke, og med merket stoppes et eksakt antall dager.
(Erstattet av svaret kl. 23:23, under.)

Gruppens svar 24.10 kl. 23:23, under punkt 1: dagene er lov bare med
ordlyden prompten gir (ordlyd_for_dagene i ki_prompt.py), ordrett. Dagene i
annen form stoppes, ogsaa med riktig antall og med ordenstall som «det
tredje på rad». Det erstatter sjekken av antallet og «minst» fra kl. 21:49.
(Erstattet av svaret 25.10 kl. 00:51, under.)

Gruppens svar 25.10 kl. 00:51, under punkt 1: modellen faar ikke dagene og
nevner dem ikke. Appen skriver dem under KI-teksten. Kontrollen stopper
dagene i enhver form, ogsaa ordenstall, «for første gang», «fortsatt» og
«nytt signal», uansett hva grunnlaget har.

Story 10.2i, gruppens svar 5.11 kl. 19:13 og 23:36, under punkt 1: appen
skriver hovedindeksen, bransjen og antallene selv under teksten. Om
hovedindeksen er bare ordlyden fra prompten lov (ordlyd_om_hovedindeksen i
ki_prompt.py, den samme funksjonen), ordrett og som en hel setning, og bare
naar grunnlaget gir den. Alt annet om hovedindeksen, indeksen, bransjen,
sektoren, børsen (ogsaa «Oslo Børs»), markedet og antallet aksjer stoppes, og
ogsaa «samme vei» og «motsatt vei» utenfor ordlyden. Den andre ordlyden enn
den grunnlaget gir, stoppes, saa byttede retninger ikke bestaar. Regelens
vinduer («de siste 50 børsdagene») og merket om aksjene grensene er maalt paa
staar som foer.

Story 10.9, del F (gruppens svar 06.11 kl. 20:38 og 22:05, og 07.11 kl.
08:58): setningen om moenstrene. Formene prompten gir (versjon 5) leses med
tallet ved feltet sitt: «positivt 6» mot siste_20_positiv, «3 av de 4
dagene som kunne telles» mot siste_5_samme_vei og siste_5_kunne_telles, og
«skiftet retningen minst 2 ganger» mot siste_måned_skift og merket. En form
med feil tall stoppes, og en form som stemmer, tas ut foer resten av
kontrollen leser teksten, saa «ganger», «måneden» og hovedindeksen bare er
lov der. Uten moensteret i grunnlaget leses ikke formen, og ordene stoppes
som foer. Ord som sier at modellen fant et moenster selv, som «tendens»,
«pleier» og «oftere», stoppes alltid, under punkt 4. Gjennomgangen av 10.9:
formene leses bare i setningen om moenstrene, og resten av den setningen kan
bare vaere bindeord (_moenstrene). Antallene er ikke i ANTALLENE, saa de er
ikke lovlige tall andre steder (BH2, ECH5).

Story 10.9, del F: setningene om sjekkene sier ogsaa hva sjekken maaler
(versjon 5), og det skal stemme med fortegnet: «kursen ligger over
snittet» bare med trend 1, «kursen falt mer i dag enn den vanligvis
svinger» bare med bevegelse -1, «det ble ikke handlet mye mer enn vanlig»
bare med interesse 0, og «på en dag kursen steg» bare med interesse 1
(_maalingene). Proeven av demotekstene 07.11 fant «Det ble ikke handlet mer
enn vanlig, fordi interessen ga et negativt utslag», som besto foer dette.

Story 10.10 (gruppens svar 10.11 kl. 16:18), promptversjon 6: tall som er
0 tas ikke med, saa en form for moenstrene med 0 stoppes («negativt 0»,
«skiftet retningen 0 ganger»). Under punkt 3 og 4 stoppes ogsaa «verdt»
(«verdt å følge»), «følg med» og «vil» (alt om hva som vil skje, NFR-06),
for begge tekstene (ki_dagen.py bruker de samme listene).

Story 10.12 (G1 og G2 i kodegjennomgangen av v1, gruppens svar 24.11 kl.
21:47 og 26.11 kl. 22:22). Under punkt 2: et tall er lov bare der regelen
bruker det. Vinduene (20 og 50, og 5 med mønster 2) står ved «dager» eller
«børsdager» eller i «MA50», tre og styrken ved sjekkene eller styrken, og
terskelen ved «terskelen» eller «standardavvik» (_tallet_staar_riktig). Før
var regelens faste tall lov hvor som helst, så «Kursen steg med 3 i dag» og
«Kursen ligger 20 over snittet» besto. «øre», «million», «milliard»,
«doblet» og «halvert» står i _ENHETER. Under punkt 3: teksten kan bare bruke
ordene i ORDENE, en lukket liste. Før var punkt 3 bare en liste over ord som
stoppes, så et råd uten ord fra lista besto, også på engelsk. Lista er
ordene i formene prompten gir, ordene kontrollen alt leser, og ordene i
tekstene som har bestått (lest 26.11: de 454 tekstene for én aksje i
KI-loggen brukte 94 ulike ord). Visningen bruker den samme lista og lista
over råd (ki_visning.py), så en rad som besto før, også prøves. Listene
står i ordvakt.py, som webserveren kan importere uten kontrollen (AD-10).

Kontrollen er grov: den fanger ord, ikke mening (FR-603). Teksten
normaliseres (NFC, uten myk bindestrek og usynlige tegn) foer den leses, saa
et ord ikke slipper gjennom fordi det er skrevet med andre tegn.
"""

import re
from collections.abc import Mapping
from dataclasses import dataclass

from ki_grunnlag import ANTALLENE, MOENSTER_1, MOENSTER_2, MOENSTER_3, MOENSTER_3_MERKE
from ki_prompt import ordlyd_om_hovedindeksen
from moenstrene import VINDU_RETNINGEN, VINDU_SAMME_VEI
from ordvakt import _RAAD, ORDENE, RAAD, TALLORD, normaliser, raad_i, ukjente_ord
from signalberegning import MA_VINDU, TERSKEL, VOLATILITET_VINDU, VOLUM_VINDU

ANTALL_SJEKKER = 3

# Regelens faste tall (punkt 2). Story 10.9: vinduet for moenster 1 er 20,
# som VOLATILITET_VINDU, og vinduet for moenster 2, 5, er lovlig bare naar
# grunnlaget har moensteret (kontroller).
FASTE_TALL = frozenset({ANTALL_SJEKKER, MA_VINDU, VOLATILITET_VINDU, VOLUM_VINDU, TERSKEL, VINDU_RETNINGEN})

# Ord som er et antall bare naar de staar i et utsagn om styrken (punkt 1),
# fordi de ellers er vanlige ord: «en», «ett», «én», «ingen», «alle», «begge».
STYRKEORD = {**TALLORD, "en": 1, "én": 1, "ett": 1, "ingen": 0, "alle": 3, "begge": 2}

_STAMMER = "|".join(sorted(TALLORD, key=len, reverse=True))

# Ett eller flere tallord som eget ord, eller foran «dag», «uke», «måned»,
# «år» eller «time» i et sammensatt ord («femdagssnittet», «femtifem»). Ikke
# inni andre ord, saa «trend», «tid» og «nivå» ikke regnes som tall.
_TALLORD_I_TEKST = re.compile(
    r"(?<![a-zæøå])((?:" + _STAMMER + r")+)(?=$|[^a-zæøå]|dag|uke|måned|år|time)",
    re.IGNORECASE,
)
_SIFFER = re.compile(r"\d+(?:[.,]\d+)?")
_LENGSTE_TALL = 6

# Enheter og mengder grunnlaget aldri har (punkt 2).
_ENHETER = re.compile(
    r"(?<![a-zæøå])(prosent\w*|promille|kroner|kr\b|nok\b|dobbel\w*|halvpart\w*|"
    # Story 10.12 (G1): «doblet», «halvert», «øre», «million» og «milliard».
    r"\w*dobl\w*|halver\w*|øre\b|million\w*|milliard\w*|mrd\b|mill\b|"
    r"tredobl\w*|firedobl\w*|(?:tredje|fjerde|femte|sjette|sjuende|syvende|åttende|niende|tiende)\b)",
    re.IGNORECASE,
)

_UTFYLLING = r"(?:altså\s+|derfor\s+|samlet\s+|dermed\s+)?"

# Story 10.2d: formene Gemma skriver om hele signalet.
# Opptil to fyll- eller gradsord mellom verbet og retningen.
_FYLLORD = (
    r"(?:(?:altså|derfor|samlet(?:\s+sett)?|totalt(?:\s+sett)?|dermed|nå|i\s+dag|"
    r"klart|tydelig|svakt|sterkt|overveiende)\s+){0,2}"
)
# Anfoerselstegn og markdown rundt retningen: «Ingen», "Negativt", **Positivt**.
_MERKE = r"[«»\"'*_]*"
# Ord etter retningen som sier at den gjelder én sjekk: «positivt for trenden».
_EN_SJEKK_ETTER = r"(?!(?:t|e)?" + _MERKE + r"\s+(?:for|på|i|fra|hos)\s+(?:trend|beveg|interess|sjekk|kurs|volum))"
_RETNINGSORD = r"(positiv|negativ|blandet)(?=(?:t|e)?" + _MERKE + r"(?![a-zæøå]))" + _EN_SJEKK_ETTER
_INGEN = r"(ingen)(?=" + _MERKE + r"\s*(?:[,.;:!?]|$|fordi(?![a-zæøå])))"
# Signalet som subjekt, ogsaa «Signalet for MOWI», «Signalet i dag» og
# «Dagens signal», men ikke «Trend-signalet» eller «Signalet for trenden».
_SIGNALET = (
    r"(?:(?<![\w-])signalet(?:\s+(?:for|i)\s+(?!trend|beveg|interess|sjekk|dag)(?:aksjen\s+)?[\w.-]+"
    r"(?:\s+[A-ZÆØÅ][\w.-]*)?|\s+i\s+dag)?|(?<![\w-])dagens\s+signal)"
)
# Inntil tre ord foran, i samme ledd, saa en sjekk foran kan kjennes igjen.
_FORAN = r"((?:[\w-]+\s+){0,3})"

_RETNING_UTSAGN = (
    re.compile(
        r"(?<![a-zæøå])((?:\w+\s+)?)retning(?:en)?\s+(?:er|var|blir|ble)\s+"
        + _UTFYLLING
        + r"(ikke\s+)?(positiv|negativ|blandet|ingen)",
        re.IGNORECASE,
    ),
    re.compile(r"(?<![a-zæøå])()()(positiv|negativ|blandet|ingen)\s+retning", re.IGNORECASE),
    # Story 10.2d: «Dette signalet er Negativt», «signalet er av typen Ingen»,
    # og «retningen på signalet er blandet», som leses som «signalet er».
    re.compile(
        _FORAN
        + _SIGNALET
        + r"\s+(?:er|var|blir|ble)[\s:]+"
        + _FYLLORD
        + r"(ikke\s+)?"
        + _MERKE
        + r"(?:av\s+typen\s+"
        + _MERKE
        + r"(positiv|negativ|blandet|ingen)|"
        + _RETNINGSORD
        + r"|"
        + _INGEN
        + r")",
        re.IGNORECASE,
    ),
    # Omvendt ordstilling: «Samlet er signalet positivt», «Derfor er retningen negativ».
    re.compile(
        r"()(?<![\w-])(?:altså|derfor|samlet(?:\s+sett)?|totalt(?:\s+sett)?|dermed|nå|i\s+dag)\s+"
        r"(?:er|var|blir|ble)\s+(?:signalet|retningen(?:\s+(?:på|til)\s+signalet)?)\s+"
        + _FYLLORD
        + r"(ikke\s+)?"
        + _MERKE
        + r"(?:"
        + _RETNINGSORD
        + r"|"
        + _INGEN
        + r")",
        re.IGNORECASE,
    ),
    # «et positivt signal» om hele signalet: med signalet som subjekt, eller
    # «Dette er» / «Det er» foerst i teksten. Ellers kan «det» vise til én sjekk.
    re.compile(
        r"()(?:\A\s*(?:dette|det)|(?<![\w-])signalet)\s+(?:er|var|blir|ble)\s+"
        + _FYLLORD
        + r"(ikke\s+)?et\s+(?:(?:svakt|sterkt|klart|tydelig)\s+)?"
        + _MERKE
        + r"(positiv|negativ|blandet)t?"
        + _MERKE
        + r"\s+signal(?![\w])(?!\s+(?:for|på|i|fra)\s+(?:trend|beveg|interess|sjekk|kurs|volum))",
        re.IGNORECASE,
    ),
)
# Et ord foran «retning» som sier at det gjelder én sjekk eller kursen.
_ANNEN_RETNING = re.compile(r"^(trendens|bevegelsens|interessens|kursens|dagens|sjekkens)\s+$", re.IGNORECASE)
# Story 10.2d: et ord i de tre ordene foran som sier at det gjelder én sjekk.
_EN_SJEKK_FORAN = re.compile(r"(?<![a-zæøå])(?:trend|beveg|interess|sjekk|kurs|volum|utslag)", re.IGNORECASE)

_STYRKE_UTSAGN = (
    re.compile(
        r"(?<![a-zæøå])(?:signal)?styrken?(?:\s+(?:på|til)\s+signalet)?\s+(?:er|var|blir|ble|på)\s+"
        + _UTFYLLING
        + r"(\w+)",
        re.IGNORECASE,
    ),
    re.compile(r"(?<![a-zæøå])(\w+)\s+av\s+(?:de\s+)?(?:tre|3)\s+sjekk", re.IGNORECASE),
    # Story 10.2d: «Dette signalet er av styrke tre», ikke «Hver sjekk er av styrke én».
    re.compile(_FORAN + r"(?<![a-zæøå])av\s+(?:signal)?styrke\s+(\w+)", re.IGNORECASE),
    re.compile(
        r"(?<![a-zæøå])(?<!de )(\w+)\s+(?:av\s+)?(?:(?:de\s+)?(?:tre|3)\s+)?sjekk\w*\s+(?:ga|slo|gir|slår)\b",
        re.IGNORECASE,
    ),
)

# Story 10.2i (svarene 5.11 kl. 19:13 og 23:36): ord om hovedindeksen,
# bransjen, boersen og antallet aksjer. «børs» foran «dag» er dagene eller
# regelens vinduer, som leses i _dagene. «aksjene (som) grensene er målt på»
# er merket fra prompten (UTENFOR), ikke et antall. Gjennomgangen (BH2, VG4,
# ECH4): ogsaa sammensatte ord og ord med bindestrek, som «Aksjemarkedet»,
# «Energisektoren», «OSEBX-indeksen» og «Oslo-børsen», og «OBX», «Euronext»,
# «listen», «selskapene», «flertallet», «de fleste» og «resten».
_OM_DAGEN = re.compile(
    r"(?<!\w)(?:[\w-]*?(?:indeks|marked|bransje|sektor|børs(?!dag))[\w-]*|[\w-]*?osebx[\w-]*|obx|euronext"
    r"|oslo\s+bors|aksjer|aksjene(?!\s+(?:som\s+)?grensene)|list(?:a|en|e|ene)|selskaper|selskapene"
    r"|flertallet|de\s+fleste|resten|samme\s+vei|motsatt\s+vei|samme\s+retning\s+som|motsatt\s+retning"
    r"|i\s+takt\s+med)(?![\w-])",
    re.IGNORECASE,
)
# Gjennomgangen (BH1, VG1, ECH1, ECH2): et verb om retningen paa en dag. Med
# «aksjen» foran skal det stemme med feltet aksjen. Med «kursen» foran er det
# regelens ord for interessen («stor handel på en dag kursen steg»). Ellers,
# som «Begge falt» etter ordlyden, er det noe om dagen, og stoppes.
_DAGSVERB = re.compile(
    r"(?<![\w-])(steg|stiger|steget|falt|faller|sank|synker|sunket|gikk\s+opp|gikk\s+ned|gått\s+opp|gått\s+ned"
    r"|var\s+uendret|er\s+uendret)(?![\w-])",
    re.IGNORECASE,
)
_RETNINGEN = {"opp": "steg", "ned": "falt", "uendret": "uendret"}
_FORAN_VERBET = re.compile(r"(?:^|[.!?;:,]\s*)?((?:[\w-]+\s+){0,3})$")
# Gjennomgangen (BH3, VG5, ECH3): en setning rett etter ordlyden som kobler den
# til signalet, som «Derfor er signalet positivt» og «Det forklarer signalet».
_SLUTNING = re.compile(r"\s*(?:derfor|dermed|følgelig|så)(?![\w-])", re.IGNORECASE)
_DET = re.compile(r"\s*(?:det|dette)(?![\w-])", re.IGNORECASE)
_KOBLER = re.compile(r"(?<![\w-])(?:forklar\w*|henger\s+sammen|skyld\w*|årsak\w*)(?![\w-])", re.IGNORECASE)


def _retningen_i(verb: str) -> str:
    """steg, falt eller uendret for et verb i _DAGSVERB."""
    verb = " ".join(verb.lower().split())
    if verb.endswith("uendret"):
        return "uendret"
    if verb.startswith(("gikk", "gått")):
        return _RETNINGEN[verb.split()[-1]]
    return "steg" if verb in ("steg", "stiger", "steget") else "falt"


def _om_dagen(tekst: str, grunnlag: Mapping[str, object]) -> list[str]:
    """Svarene 5.11 kl. 19:13 og 23:36: ordlyden om hovedindeksen tas ut naar
    den staar ordrett som en hel setning og grunnlaget gir den. Alt som staar
    igjen om hovedindeksen, bransjen, boersen og antallet aksjer, stoppes.
    Gjennomgangen: et verb om retningen er lov bare om aksjen, og da som i
    feltet aksjen, eller om kursen i regelens ord (BH1, ECH2). Hvitt rom leses
    som ett mellomrom, og ordlyden kan staa foerst paa en linje (ECH7)."""
    om = "bare appen skriver om hovedindeksen, bransjen, børsen og antallet aksjer"
    tekst = re.sub(r"\s+", " ", tekst)
    grunner: list[str] = []
    ordlyd = ordlyd_om_hovedindeksen(grunnlag)
    if ordlyd:
        moenster = re.compile(r"(?:^|(?<=[.!?]))\s*" + re.escape(ordlyd) + r"(?=\s|$)")
        for treff in moenster.finditer(tekst):
            etter = tekst[treff.end() :]
            setning = _setningen(etter, len(etter) - len(etter.lstrip())) if etter.strip() else ""
            if _SLUTNING.match(etter) or (_DET.match(etter) and _KOBLER.search(setning)):
                grunner.append(f"1: om dagen «{setning.strip()}» etter ordlyden, dagen forklarer ikke signalet")
        tekst = moenster.sub(" ", tekst)
    grunner += [f"1: om dagen «{treff.group(0)}», {om}" for treff in _OM_DAGEN.finditer(tekst)]
    for treff in _DAGSVERB.finditer(tekst):
        foran = _FORAN_VERBET.search(tekst[: treff.start()]).group(1).lower().split()
        if "kursen" in foran:
            continue
        if "aksjen" in foran:
            if grunnlag.get("aksjen") == _retningen_i(treff.group(1)):
                continue
            grunner.append(f"1: aksjen «{treff.group(0)}», grunnlaget sier {grunnlag.get('aksjen') or 'ingenting'}")
            continue
        grunner.append(f"1: om dagen «{treff.group(0)}», {om}")
    return grunner


# Gruppens svar 24.10 kl. 21:49: dagene ogsaa i «i to børsdager», «har vært
# minst én børsdag» og «tre børsdager med samme retning». Gjennomgangen
# (BH7, ECH1, ECH2): et antall dager leses ogsaa uten «i» foran («har holdt
# seg fire børsdager»). Bare «en», «én», «ett» og «ingen» trenger «i», «har
# vaert», «minst» eller et ledd etter, fordi «en dag» er et vanlig ord, som i
# «stor handel på en dag kursen steg». Regelens vinduer etter «siste» («de
# siste 20 dager») og «20 dager» uten ledd leses ikke, og «de siste 20 dagene»
# er bestemt form. «Kursen
# falt i tre dager» leses som dagene, og stoppes hvis tallet ikke stemmer.
_DAGER_UTSAGN = re.compile(
    r"(?<![\w-])(?:(minst\s+)?(i|har\s+vært)\s+)?(?:(?:hele|totalt|nå)\s+)?(minst\s+)?(\w+)\s+"
    r"(?:børs|handels)?dag(?:er)?(?![\w-])(\s+(?:på\s+rad|med\s+samme|etter\s+hverandre))?",
    re.IGNORECASE,
)
_TVETYDIGE = frozenset(("en", "én", "ett", "ingen"))
# Regelens vinduer uten ledd, «Vinduet er 20 dager», er ikke dagene.
_VINDUENE = frozenset((MA_VINDU, VOLATILITET_VINDU, VOLUM_VINDU))
_ETTER_SISTE = re.compile(r"(?<![\w-])siste\s+$", re.IGNORECASE)
# Gjennomgangen 25.10 kl. 11 (ECH1): «de siste» er regelens vindu bare med 20
# eller 50. «De siste 3 børsdager», «de tre siste børsdagene», «de siste
# dagene» og «de siste ukene» er dagene.
_SISTE_DAGENE = re.compile(
    r"(?<![\w-])(?:(\w+)\s+)?siste\s+(?:(\w+)\s+)?((?:børs|handels)?dag(?:er|ene)|uke(?:r|ne))(?![\w-])",
    re.IGNORECASE,
)
# ECH2: et vindu etter et verb om varighet i samme setning, «har vært
# positiv 50 dager», er dagene, ogsaa naar setningen nevner snittet.
_VARIGHET = re.compile(
    r"(?<![\w-])(?:(?:har|hadde)\s+(?:vært|ligget|holdt|vart|stått)|vart|varer|varte)(?![\w-])",
    re.IGNORECASE,
)
# «Minst» ved et ord om dagene, inntil to ord imellom: «i minst to
# børsdager», «fordi feltet dager er minst». Gjennomgangen (BH6, ECH8):
# ikke «minst» om sjekkene i en setning som ogsaa nevner dagene. «I dag»,
# «dagens» og «dagene» gjelder ikke dagene.
_SETNING = re.compile(r"[^.!?]+")
_DAGORD = r"(?<![\w-])(?<!\bi\s)(?:børs)?dag(?:er)?(?![\w-])"
_MINST_OM_DAGENE = re.compile(
    r"(?<![\w-])minst(?:\s+[\w-]+){0,2}?\s+" + _DAGORD + r"|" + _DAGORD + r"(?:\s+[\w-]+){0,2}?\s+minst(?![\w-])",
    re.IGNORECASE,
)
# Gruppens svar 24.10 kl. 23:23: dagene i annen form enn ordlyden, ogsaa
# uten et antall: «på rad», «etter hverandre», «i trekk», og ordenstall ved
# «gang», «på rad» eller et ord om dagene, som «det tredje på rad», «for
# andre gang» og «femte børsdag». Leses etter at ordlyden er tatt ut.
# Ogsaa ordenstall ved «signalet», med inntil ett ord imellom: «det første
# signalet med denne retningen» (demotekstene 25.10, NLYS, SLVP og KVST).
# Gjennomgangen 25.10 (ECH1-ECH3, BH3, VG4): «andre» og «annen» er ogsaa
# «other», saa de er ordenstall bare ved «gang» og «på rad», ikke ved et ord
# om dagene eller «signalet» («de andre dagene», «andre signaler»). «I dag»
# er ikke et ord om dagene, og «1.» er et ordenstall bare foran liten
# bokstav, ikke foran «Dagen» i neste setning.
_ORDENSTALL_UTEN_ANDRE = (
    r"(?:første|tredje|fjerde|femte|sjette|sjuende|syvende|åttende|niende|tiende|"
    r"ellevte|tolvte|\d+\.(?-i:(?=\s+[a-zæøå])))"
)
_ORDENSTALL = r"(?:andre|annen|" + _ORDENSTALL_UTEN_ANDRE[3:]
_DAG_ETTER = r"(?<!\bi\s)(?:børs)?dag(?:en|er|ene)?"
# Gjennomgangen 25.10 (BH2, ECH6): dagene uten tall eller ordenstall, som
# «flere ganger», «nok en gang», «i går», «siden mandag», «flere dager»,
# «i 3 handelsdager» og «det første med denne retningen».
_UKEDAG = r"(?:mandag|tirsdag|onsdag|torsdag|fredag|forrige\s+\w+)"
_DAGENE_I_ANNEN_FORM = re.compile(
    r"(?<![\w-])(?:" + _ORDENSTALL + r"(?:\s+[\w-]+){0,2}?\s+(?:gang(?:en)?|på\s+rad)"
    r"|"
    + _ORDENSTALL_UTEN_ANDRE
    + r"(?:\s+[\w-]+){0,2}?\s+"
    + _DAG_ETTER
    + r"|"
    + _ORDENSTALL_UTEN_ANDRE
    + r"(?:\s+[\w-]+)?\s+signal(?:et|er|ene)?"
    r"|første(?:\s+[\w-]+)?\s+med\s+(?:denne|samme)\s+retning(?:en)?"
    r"|ganger|nok\s+en\s+gang|i\s+går|siden\s+"
    + _UKEDAG
    + r"|(?:flere|mange|noen|få)\s+(?:børs|handels)?dag(?:er|ene)?"
    r"|på\s+rad|etter\s+hverandre|i\s+trekk"
    # Svaret 25.10 kl. 00:51: dagene i enhver form, ogsaa uten tall.
    r"|fortsatt|fremdeles|lenge|uke(?:n|r|ne|rs|s)?|ny(?:tt|e)?\s+(?:[\w-]+\s+)?signal\w*"
    r"|signalet\s+(?:er|var|ble)\s+(?:\w+\s+)?nytt"
    # Gjennomgangen 25.10 kl. 11 (ECH3, BH4, VG3): flere former uten tall.
    r"|igjen|ennå|stadig|på\s+nytt|fortsetter|vedvarer|nylig|en\s+stund|som\s+sist"
    r"|forrige\s+(?:børs|handels)?dag(?:en)?|dagen\s+før|måned(?:en|er|ene)?"
    # Gjennomgangen 25.10 kl. 13 (ECH1): setningen appen skriver for 1 dag
    # (svaret 25.10 kl. 12:12 a). Modellen kunne skrive den om en lengre rekke.
    r"|ble\s+slik\s+(?:i\s+dag|denne\s+dagen))(?![\w-])",
    re.IGNORECASE,
)
# Gjennomgangen 25.10 (ECH5): regelens vinduer uten ledd er vinduene bare
# naar setningen sier det, «Vinduet er 20 dager», «snittet for 50 dager» og
# «Femti dager er grunnlaget for trenden». «Holdt seg 20 børsdager» stoppes.
# Gjennomgangen 25.10 kl. 11 (ECH5): ogsaa vinduene for bevegelsen og
# interessen, «Bevegelsen måles over 20 dager».
_OM_VINDUET = re.compile(
    r"(?<![\w-])(?:vindu|snitt|median|trend|ma50|volum|volatilitet|svingning|bevegelse|interesse)", re.IGNORECASE
)

# Gruppens svar 24.10 kl. 21:49: utsagn om én sjekk, med navnet og utslaget,
# skal stemme med fortegnet i grunnlaget. Ogsaa en liste: «bevegelse og
# interesse ga ikke noe utslag», og «verken bevegelsen eller interessen ga
# utslag» (gjennomgangen, BH4, ECH3). Ikke over tankestrek, saa «ingen av de
# tre sjekkene – trend, bevegelse og interesse – ga et utslag» leses som
# styrken.
_SJEKKNAVN = r"(?:trend(?:en)?|bevegelse(?:n)?|interesse(?:n)?)(?:-?sjekken)?(?![\w-])"
_SJEKKLISTE = (
    r"(?<![\w-])(?:(?P<verken>h?verken)\s+)?(?P<liste>"
    + _SJEKKNAVN
    + r"(?:\s*,\s*"
    + _SJEKKNAVN
    + r")*(?:\s*,?\s+(?:og|samt|eller)\s+"
    + _SJEKKNAVN
    + r")?)"
)
_FORTEGNSORD = r"(?P<fortegn>positiv|negativ)(?:t|e)?"
# Gjennomgangen (ECH5): et gradsord foran utslaget, «et sterkt positivt utslag».
_GRADSORD = r"(?:(?:sterkt|klart|tydelig|svakt|stort|lite)\s+)?"
_EN_SJEKK_UTSAGN = (
    # «interessen ga et positivt utslag», «mens bevegelse og interesse ikke
    # ga noe utslag», «trenden ga ikke utslag», «interessen har ikke gitt
    # utslag» (BH2), og «interessen ga et positivt signal» (VG2).
    re.compile(
        _SJEKKLISTE + r"\s+(?:(?:også|heller|begge|derimot|dermed|i\s+dag)\s+)?(?P<ikke1>ikke\s+)?"
        r"(?:ga|gav|gir|hadde|har\s+(?:også\s+)?(?P<ikke2>ikke\s+)?gitt)\s+(?:(?:også|i\s+dag)\s+)?"
        r"(?P<ledd>ikke\s+(?:noe\s+|et\s+)?|heller\s+ikke\s+(?:noe\s+|et\s+)?|intet\s+|ingen\s+|noe\s+|et\s+|også\s+et\s+)?"
        + _GRADSORD
        + r"(?:"
        + _FORTEGNSORD
        + r"\s+)?(?:utslag(?:et)?|signal(?:et)?)(?![\w-])",
        re.IGNORECASE,
    ),
    # «interessen slo ikke ut», «trenden slo ut negativt» (ECH6).
    re.compile(
        _SJEKKLISTE
        + r"\s+(?P<ikke1>ikke\s+)?slo\s+(?P<ikke2>ikke\s+)?(?:"
        + _FORTEGNSORD
        + r"\s+)?ut(?![\w-])(?:\s+(?P<fortegn2>positiv|negativ)(?:t|e)?(?![\w-]))?",
        re.IGNORECASE,
    ),
    # «Trenden er positiv, mens interessen er negativ.»
    re.compile(
        _SJEKKLISTE + r"\s+(?:er|var|ble)\s+(?P<ikke1>ikke\s+)?" + _FORTEGNSORD + r"(?![\w-])",
        re.IGNORECASE,
    ),
    # Gjennomgangen (BH3, ECH6): genitiv, «Trendens utslag var negativt».
    re.compile(
        r"(?<![\w-])(?P<liste>trendens|bevegelsens|interessens)\s+utslag(?:et)?\s+(?:er|var|ble)\s+"
        r"(?P<ikke1>ikke\s+)?(?:et\s+)?" + _GRADSORD + _FORTEGNSORD + r"(?![\w-])",
        re.IGNORECASE,
    ),
    # Gjennomgangen (BH5, ECH7): verbet underforstaatt etter «og», «Trenden ga
    # et positivt utslag, og interessen et negativt».
    re.compile(
        r"(?<=\bog\s)"
        + _SJEKKLISTE
        + r"\s+(?:også\s+)?(?P<ledd>ikke\s+noe\s+|intet\s+|ingen\s+|et\s+)"
        + _GRADSORD
        + r"(?:"
        + _FORTEGNSORD
        + r")?(?:\s+utslag)?(?=\s*(?:[,.;:!?]|$))",
        re.IGNORECASE,
    ),
    # Gjennomgangen (VG2): «positivt for trenden», «negativt på bevegelse» og
    # «et negativt signal for interessen».
    re.compile(
        r"(?<![\w-])(?P<ikke1>ikke\s+)?"
        + _FORTEGNSORD
        + r"(?:\s+(?:signal|bidrag))?\s+(?:for|på)\s+(?:sjekken\s+)?"
        + _SJEKKLISTE,
        re.IGNORECASE,
    ),
)
# «Ingen sjekk ga utslag på interesse», «ikke noe utslag på trenden», «et
# positivt utslag på trenden».
_UTSLAG_PAA = re.compile(
    r"(?<![\w-])(?P<nei>(?:ingen(?:\s+av\s+(?:de\s+)?(?:tre\s+|3\s+)?sjekkene|\s+sjekk(?:er)?)\s+"
    r"(?:ga|gav|gir|slo|har\s+gitt)\s+|(?:ikke(?:\s+(?:noe|et))?|intet|ingen)\s+)(?:et\s+)?)?"
    r"(?:" + _FORTEGNSORD + r"\s+)?utslag(?:et)?\s+(?:på|for|fra|i)\s+(?:sjekken\s+)?" + _SJEKKLISTE,
    re.IGNORECASE,
)
_FORTEGNET = {"positiv": 1, "negativ": -1}
_IKKE_NEKTET = frozenset(("noe", "et", "også et"))


# Gjennomgangen av 10.2e (BH3, ECH1): antallet aksjer og dager leses uten
# «alle» og «begge», som i STYRKEORD gjelder de tre sjekkene.
ANTALLORD = {**TALLORD, "en": 1, "én": 1, "ett": 1, "ingen": 0}


# Story 10.9: et antall i formene for moenstrene, med siffer eller ord.
_N = r"(\d{1,6}|" + "|".join(sorted(ANTALLORD, key=len, reverse=True)) + r")(?![\w-])"
_DAGENE_ORD = r"(?:børs|handels)?dag(?:ene|er)?"
_M_VURDERT = re.compile(r"(?<![\w-])(?:av\s+)?(?:de\s+)?" + _N + r"\s+vurderte\s+" + _DAGENE_ORD, re.IGNORECASE)
_M_VINDUET = re.compile(
    r"(?<![\w-])(?:av\s+)?(?:de\s+)?siste\s+(?:20|tjue|tyve)(?:\s+" + _DAGENE_ORD + r")?(?![\w-])", re.IGNORECASE
)
_M_RETNING = re.compile(
    r"(?<![\w-])(positiv|negativ|blandet|uten\s+retning|ingen\s+retning)(?:t|e)?\s+(?:i\s+)?"
    + _N
    + r"(?:\s+(?:av\s+dem|ganger|dager|børsdager))?",
    re.IGNORECASE,
)
_M_SAMME_VEI = re.compile(
    r"(?<![\w-])(?:aksjen\s+)?(?:gikk|har\s+gått)\s+samme\s+vei\s+som\s+hovedindeksen\s+"
    + _N
    + r"\s+av\s+(?:de\s+)?"
    + _N
    + r"\s+"
    + _DAGENE_ORD
    + r"(?:\s+som\s+kunne\s+telles)?(?:\s*,?\s*av\s+de\s+siste\s+(?:5|fem)\s+"
    + _DAGENE_ORD
    + r")?",
    re.IGNORECASE,
)
_MAANEDEN = r"(?:i\s+)?den\s+siste\s+måneden"
# Gjennomgangen (ECH7): formen gjelder bare med «den siste måneden», foer eller
# etter. Gjennomgangen (ECH10): «minst» kan staa foer eller etter verbet.
_M_SKIFT = re.compile(
    r"(?<![\w-])(?:(?P<foer>" + _MAANEDEN + r")\s+)?(?:har\s+)?(?:retningen\s+)?(?:har\s+)?(?P<minst1>minst\s+)?"
    r"skiftet\s+(?:retning(?:en)?\s+)?(?P<minst2>minst\s+)?"
    + _N
    + r"\s+gang(?:er)?(?:\s+(?P<etter>"
    + _MAANEDEN
    + r"))?"
    r"(?![\w-])",
    re.IGNORECASE,
)
# Gjennomgangen (ECH1-ECH3, ECH5-ECH7, ECH12, BH2, BH3): formene leses og tas
# ut bare i setningen om moenstrene, kjent paa en hel form, og resten av den
# setningen kan bare vaere ordene som binder formene sammen.
_M_ALLE_VURDERT = re.compile(
    r"(?<![\w-])av\s+de\s+siste\s+(?:20|tjue|tyve)\s+" + _DAGENE_ORD + r"\s+var\s+signalet(?![\w-])", re.IGNORECASE
)
_ANKRENE = (_M_VURDERT, _M_SAMME_VEI, _M_SKIFT, _M_ALLE_VURDERT)
_BINDEORD = frozenset(("av", "de", "siste", "var", "signalet", "og"))
_RETNINGSFELTET = {
    "positiv": "siste_20_positiv",
    "negativ": "siste_20_negativ",
    "blandet": "siste_20_blandet",
    "uten retning": "siste_20_ingen",
    "ingen retning": "siste_20_ingen",
}
# Et feltnavn eller en plassholder fra formene i prompten (versjon 5), som
# «siste_20_positiv» eller «‹siste_måned_skift›», er ikke et tall modellen
# satte inn.
# Gjennomgangen (ECH11): ikke markdown som «__Trenden__».
_FELTNAVN = re.compile(r"[‹›]|(?<![\w-])[a-zæøå0-9]+(?:_[a-zæøå0-9]+)+(?![\w-])", re.IGNORECASE)
# Ord som sier at modellen fant et moenster selv (del F), under punkt 4.
# Gjennomgangen (BH4, VG3, ECH6): ogsaa boeyningene og ord om hvor ofte.
# «vanligvis» alene er lov, fordi formen for bevegelsen bruker det.
_EGET_MOENSTER = re.compile(
    r"(?<![\w-])(?:mønst(?:er|re)\w*|tendens\w*|pleie[rd]?|pleide|gjentar\s+seg|gjentok\s+seg|gjentatt\w*"
    r"|oftere|oftest|ofte|sjeldnere|sjeldnest|sjelden|hyppig\w*|som\s+regel|stort\s+sett|for\s+det\s+meste"
    r"|vanligvis\s+(?:vært\s+)?(?:positiv|negativ|blandet)\w*)(?![\w-])",
    re.IGNORECASE,
)


def _moenstrene(tekst: str, grunnlag: Mapping[str, object]) -> tuple[str, list[str]]:
    """Story 10.9: formene for moenstrene som grunnlaget har, med tallet ved
    feltet sitt. Gir teksten uten setningen om moenstrene, og grunnene.

    Gjennomgangen av 10.9: bare en setning med en hel form (_ANKRENE) er
    setningen om moenstrene, og bare der leses og tas formene ut. Det som er
    igjen av den setningen, kan bare vaere bindeordene (_BINDEORD), saa en
    paastand ved siden av formene stoppes. Formene for et moenster grunnlaget
    ikke har, tas ikke ut, og stoppes som resten. Andre setninger leses av
    resten av kontrollen som foer, ogsaa «de siste 20 børsdagene» og «den
    siste måneden» (ECH2, ECH3)."""
    tekst = re.sub(r"\s+", " ", tekst)
    grunner = [f"1: feltnavnet «{treff.group(0)}» i teksten" for treff in _FELTNAVN.finditer(tekst)]
    if not any(felter[0] in grunnlag for felter in (MOENSTER_1, MOENSTER_2, MOENSTER_3)):
        return tekst, grunner

    def lik(felt: str, ord_: str) -> str | None:
        # Story 10.10: tall som er 0, tas ikke med (versjon 6).
        if _antall(ord_) == 0:
            return "tall som er 0, tas ikke med"
        if felt not in grunnlag:
            return f"grunnlaget har ikke {felt}"
        return None if _antall(ord_) == grunnlag[felt] else f"grunnlaget sier {felt} {grunnlag[felt]}"

    def skift(m: re.Match[str]) -> str | None:
        if not (m["foer"] or m["etter"]):
            return "uten «den siste måneden»"
        if bool(m["minst1"] or m["minst2"]) != (MOENSTER_3_MERKE in grunnlag):
            return "«minst» bare med siste_måned_merke, og da alltid"
        return lik("siste_måned_skift", m.group(4))

    formene: list[tuple[str, re.Pattern[str], object]] = [
        (
            MOENSTER_2[0],
            _M_SAMME_VEI,
            lambda m: lik("siste_5_samme_vei", m.group(1)) or lik("siste_5_kunne_telles", m.group(2)),
        ),
        (MOENSTER_3[0], _M_SKIFT, skift),
        (MOENSTER_1[0], _M_VURDERT, lambda m: lik("siste_20_vurdert", m.group(1))),
        (MOENSTER_1[0], _M_RETNING, lambda m: lik(_RETNINGSFELTET[" ".join(m.group(1).lower().split())], m.group(2))),
        (
            MOENSTER_1[0],
            _M_ALLE_VURDERT,
            lambda m: None if grunnlag["siste_20_vurdert"] == 20 else "ikke alle 20 er vurdert",
        ),
        (MOENSTER_1[0], _M_VINDUET, lambda m: None),
    ]
    ut: list[str] = []
    for setning in re.split(r"(?<=[.!?])\s+", tekst):
        if not any(anker.search(setning) for anker in _ANKRENE):
            ut.append(setning)
            continue
        rest = setning
        retninger = vurdert = 0
        for felt, moenster, sjekk in formene:
            if felt not in grunnlag:
                continue
            for treff in moenster.finditer(rest):
                if (grunn := sjekk(treff)) is not None:
                    grunner.append(f"1: mønsteret «{treff.group(0).strip()}», {grunn}")
                retninger += moenster is _M_RETNING
                vurdert += moenster in (_M_VURDERT, _M_ALLE_VURDERT)
            rest = moenster.sub(" ", rest)
        # Spoersmaal 3: setningen sier hvor mange dager som er vurdert.
        if retninger and not vurdert:
            grunner.append("1: mønsteret uten antallet vurderte dager, grunnlaget sier siste_20_vurdert")
        ekstra = [ord_ for ord_ in re.findall(r"[^\W_]+", rest.lower()) if ord_ not in _BINDEORD]
        if ekstra:
            grunner.append(f"1: setningen om mønstrene sier mer enn formene: «{' '.join(ekstra)}»")
        ut.append(" ")
    return " ".join(ut), grunner


def _antall(ord_: str) -> int | None:
    ord_ = ord_.lower()
    if ord_.isdecimal() and len(ord_) <= _LENGSTE_TALL:
        return int(ord_)
    return ANTALLORD.get(ord_)


def _sjekkene(liste: str) -> list[str]:
    """«bevegelse og interessen» -> ["bevegelse", "interesse"]."""
    return [navn.lower() for navn in re.findall(r"trend|bevegelse|interesse", liste, re.IGNORECASE)]


def _stemmer(verdi: object, nei: bool, fortegn: str | None) -> bool:
    """Om utsagnet om én sjekk stemmer med fortegnet. Med fortegn: likt, eller
    ulikt med «ikke». Uten: et utslag, eller ikke noe utslag med «ikke»."""
    if fortegn:
        return (verdi == _FORTEGNET[fortegn.lower()]) != nei
    return (verdi != 0) != nei


def _en_sjekk(tekst: str, grunnlag: Mapping[str, object]) -> list[str]:
    """Utsagnene om én sjekk (gruppens svar 24.10 kl. 21:49)."""
    grunner: list[str] = []
    utsagn: list[tuple[re.Match[str], str, bool, str | None, bool]] = []
    for moenster in _EN_SJEKK_UTSAGN:
        for treff in moenster.finditer(tekst):
            deler = treff.groupdict()
            ledd = " ".join((deler.get("ledd") or "").lower().split())
            fortegn = deler.get("fortegn") or deler.get("fortegn2")
            # Ellipsen «og interessen et» uten fortegn sier ingenting.
            if ledd == "et" and not fortegn and "utslag" not in treff.group(0).lower():
                continue
            nei = bool(deler.get("ikke1") or deler.get("ikke2") or deler.get("verken"))
            nei = nei or bool(ledd and ledd not in _IKKE_NEKTET)
            utsagn.append((treff, deler["liste"], nei, fortegn, bool(deler.get("verken"))))
    for treff in _UTSLAG_PAA.finditer(tekst):
        utsagn.append((treff, treff["liste"], bool(treff["nei"]), treff["fortegn"], False))
    for treff, liste, nei, fortegn, verken in utsagn:
        sagt = treff.group(0).strip()
        # «Trenden eller interessen ga utslag» sier ikke hvilken, og kan ikke
        # sjekkes. Nektet («verken … eller», «ingen sjekk ga utslag på trenden
        # eller interessen») gjelder hver av dem.
        if re.search(r"(?<![\w-])eller(?![\w-])", liste, re.IGNORECASE) and not (nei or verken):
            grunner.append(f"1: sjekkene «{sagt}» med «eller», grunnlaget sier hver for seg")
            continue
        for navn in _sjekkene(liste):
            verdi = grunnlag.get(navn)
            # Gjennomgangen (ECH): mangler sjekken i grunnlaget, stoppes utsagnet.
            if type(verdi) is not int:
                grunner.append(f"1: sjekken {navn} «{sagt}», grunnlaget sier ingenting")
            elif not _stemmer(verdi, nei, fortegn):
                grunner.append(f"1: sjekken {navn} «{sagt}», grunnlaget sier {verdi}")
    return grunner


# Story 10.9, del F: ordene om maalingen, mot fortegnet for sjekken.
_TREND_MAALT = re.compile(
    r"(?<![\w-])kursen\s+(?:ligger|lå|er|var)\s+(?P<ikke>ikke\s+)?(?:(?:langt|klart|godt|litt|så\s+langt)\s+)?"
    r"(?P<hvor>over|under|nær|rundt|tett\s+på)(?P<eller>\s+eller\s+(?:over|under))?\s+(?:det\s+)?snittet",
    re.IGNORECASE,
)
_BEVEGELSE_MAALT = re.compile(
    r"(?<![\w-])kursen\s+(?P<vei>steg|falt)\s+(?P<ikke>ikke\s+)?(?:(?!ikke\b)\w+\s+){0,2}?mer\s+(?:i\s+dag\s+)?enn\s+"
    r"(?:den\s+)?vanlig",
    re.IGNORECASE,
)
_ENDRINGEN_MAALT = re.compile(
    r"(?<![\w-])(?:dagens\s+endring|endringen\s+i\s+dag)\s+(?P<ikke1>ikke\s+)?(?:var|er)\s+(?P<ikke2>ikke\s+)?"
    r"(?:(?:så|veldig|svært|særlig)\s+)?(?P<hvor>stor|liten)",
    re.IGNORECASE,
)
_INTERESSEN_MAALT = re.compile(
    r"(?<![\w-])(?P<ikke1>ikke\s+)?ble\s+(?P<ikke2>ikke\s+)?handlet\s+(?:(?:mye|litt|klart)\s+)?mer\s+enn\s+vanlig"
    r"(?:\s+på\s+en\s+dag\s+kursen\s+(?P<vei>steg|falt))?",
    re.IGNORECASE,
)


def _maalingene(tekst: str, grunnlag: Mapping[str, object]) -> list[str]:
    """Story 10.9, del F: det teksten sier om maalingen bak hver sjekk, mot
    fortegnet i grunnlaget. Formene er de i prompten (versjon 5), og ord som
    ligger naer. Det som ikke er i lista, slipper gjennom (FR-603 er grov)."""
    tekst = re.sub(r"\s+", " ", tekst)
    sagt: list[tuple[str, re.Match[str], set[int]]] = []
    # Gjennomgangen (BH1, BH5, BH6, ECH8, ECH9): «ikke» snur utsagnet, og
    # «over eller under» uten «ikke» sier ingenting om fortegnet.
    for treff in _TREND_MAALT.finditer(tekst):
        hvor, ikke = treff["hvor"].lower(), bool(treff["ikke"])
        if treff["eller"]:
            if not ikke:
                continue
            ventet = {0}
        elif hvor == "over":
            ventet = {0, -1} if ikke else {1}
        elif hvor == "under":
            ventet = {0, 1} if ikke else {-1}
        else:
            ventet = {1, -1} if ikke else {0}
        sagt.append(("trend", treff, ventet))
    for treff in _BEVEGELSE_MAALT.finditer(tekst):
        vei = 1 if treff["vei"].lower() == "steg" else -1
        sagt.append(("bevegelse", treff, {0, -vei} if treff["ikke"] else {vei}))
    for treff in _ENDRINGEN_MAALT.finditer(tekst):
        stor = (treff["hvor"].lower() == "stor") != bool(treff["ikke1"] or treff["ikke2"])
        sagt.append(("bevegelse", treff, {1, -1} if stor else {0}))
    for treff in _INTERESSEN_MAALT.finditer(tekst):
        if treff["ikke1"] or treff["ikke2"]:
            ventet = {0}
        elif treff["vei"]:
            ventet = {1} if treff["vei"].lower() == "steg" else {-1}
        else:
            ventet = {1, -1}
        sagt.append(("interesse", treff, ventet))
    grunner = []
    for navn, treff, ventet in sagt:
        if grunnlag.get(navn) not in ventet:
            grunner.append(f"1: målingen for {navn} «{treff.group(0).strip()}», grunnlaget sier {grunnlag.get(navn)}")
    return grunner


def _setningen(tekst: str, i: int) -> str:
    """Setningen i tekst som posisjon i staar i."""
    return next((s.group(0) for s in _SETNING.finditer(tekst) if s.start() <= i < s.end()), "")


def _er_vinduet(tekst: str, i: int, tall: int, etter_siste: bool) -> bool:
    """Tallet ved posisjon i er regelens vindu (20 eller 50) og ikke dagene:
    etter «siste», eller i en setning om vinduet, og uten et verb om varighet
    foran i samme setning (gjennomgangen 25.10 kl. 11, ECH1, ECH2)."""
    if tall not in _VINDUENE:
        return False
    foer = next((tekst[s.start() : i] for s in _SETNING.finditer(tekst) if s.start() <= i < s.end()), "")
    if _VARIGHET.search(foer):
        return False
    return etter_siste or bool(_OM_VINDUET.search(_setningen(tekst, i)))


def _dagene(tekst: str) -> list[str]:
    """Dagene (gruppens svar 25.10 kl. 00:51): modellen faar ikke dagene og
    nevner dem ikke, saa de kjente formene for dagene stoppes: et antall
    dager, «minst» ved et ord om dagene, «på rad», «de siste dagene»,
    ordenstall som «det tredje på rad» og «for første gang», og ord som
    «fortsatt», «igjen» og «nytt signal». Kontrollen leser ord, ikke mening,
    saa en form som ikke er i lista, slipper gjennom (gjennomgangen, VG3).
    Regelens vinduer og «en dag» som vanlig ord står som før."""
    grunner: list[str] = []
    lest: list[tuple[int, int]] = []
    om = "modellen nevner ikke dagene"
    # Gjennomgangen (ECH): «i  dag» med to mellomrom er fortsatt «i dag».
    tekst = re.sub(r"[ \t]+", " ", tekst)
    for treff in _DAGER_UTSAGN.finditer(tekst):
        minst_foer, foran, minst_etter, ord_, etter = treff.groups()
        minst = minst_foer or minst_etter
        tall = _antall(ord_)
        if tall is None:
            continue
        uten_ledd = not (foran or minst or etter)
        etter_siste = bool(_ETTER_SISTE.search(tekst[: treff.start()]))
        if uten_ledd and (ord_.lower() in _TVETYDIGE or _er_vinduet(tekst, treff.start(), tall, etter_siste)):
            continue
        grunner.append(f"1: dagene «{treff.group(0).strip()}», {om}")
        lest.append(treff.span())
    for treff in _SISTE_DAGENE.finditer(tekst):
        if any(treff.start() < slutt and start < treff.end() for start, slutt in lest):
            continue
        tallene = [t for t in (_antall(treff.group(1) or ""), _antall(treff.group(2) or "")) if t is not None]
        om_dager = not treff.group(3).lower().startswith("uke")
        if om_dager and tallene and _er_vinduet(tekst, treff.start(), tallene[0], etter_siste=True):
            continue
        grunner.append(f"1: dagene «{treff.group(0).strip()}», {om}")
        lest.append(treff.span())
    for treff in _DAGENE_I_ANNEN_FORM.finditer(tekst):
        # «i to børsdager på rad» er alt stoppet over, med «på rad».
        if not any(start <= treff.start() < slutt for start, slutt in lest):
            grunner.append(f"1: dagene «{treff.group(0).strip()}», {om}")
    for setning in _SETNING.finditer(tekst):
        if _MINST_OM_DAGENE.search(setning.group(0)):
            grunner.append(f"1: «minst» om dagene «{setning.group(0).strip()}», {om}")
    return grunner


GJETNING = (
    r"trolig",
    r"sannsynlig",
    r"kan tyde på",
    r"tyder på",
    r"forvent",
    r"ventes",
    r"antyde",
    r"skyld(?:es|tes)",
    r"på grunn av",
    r"grunnet",
    r"som følge av",
    r"drevet av",
    r"kanskje",
    r"mulig",
    r"vil (?:fortsette|stige|falle|øke|synke)",
    r"kommer til å",
    r"spår",
    r"prognose",
    r"neste (?:dag|uke|måned|børsdag)",
    r"i morgen",
    r"fremover",
    r"framover",
    r"kommende",
    r"kan bety",
    r"indikerer",
    r"tegn på",
    r"likely\b",
    r"due to\b",
    r"expected\b",
    # Story 10.10 (NFR-06): alt om hva som vil skje.
    r"vil\b",
)
AARSAKER = (
    r"nyhet",
    r"kontrakt",
    r"kvartal",
    r"rapport",
    r"oppkjøp",
    r"fusjon",
    r"emisjon",
    r"utbytte",
    r"børsmelding",
    r"rente",
    r"oljepris",
)

# Story 10.12 (G1): der regelen bruker tallene.
_ETTER_DAG = re.compile(r"\s*-?\s*(?:(?:vurderte|siste)\s+)?(?:(?:børs|handels)?dag|dagers)", re.IGNORECASE)
_FORAN_MA = re.compile(r"(?<![a-zæøå])ma[\s-]?$", re.IGNORECASE)
_ETTER_SJEKK = re.compile(
    r"\s+(?:av\s+(?:de\s+)?(?:tre|3)(?![\w-])(?:\s+sjekk\w*)?|(?:av\s+)?(?:de\s+)?sjekk\w*)", re.IGNORECASE
)
_FORAN_TRE = re.compile(r"(?<![a-zæøå])(?:alle|av\s+de|av|de)\s+$", re.IGNORECASE)
_FORAN_STYRKE = re.compile(
    r"(?<![a-zæøå])(?:signal)?styrken?(?:\s+(?:på|til)\s+signalet)?(?:\s+(?:er|var|blir|ble|på))?\s+"
    + _UTFYLLING
    + r"$",
    re.IGNORECASE,
)
_ETTER_TERSKEL = re.compile(r"\s+standardavvik", re.IGNORECASE)
_FORAN_TERSKEL = re.compile(r"(?<![a-zæøå])terskel(?:en)?(?:\s+(?:er|var|på))?\s+$", re.IGNORECASE)


def _tallet_staar_riktig(tekst: str, start: int, slutt: int, tall: int, styrke: int, vinduer: frozenset) -> bool:
    """Om tallet i tekst[start:slutt] står der regelen bruker det: et vindu
    ved dagene eller i «MA50», tre og styrken ved sjekkene eller styrken, og
    terskelen ved «terskelen» eller «standardavvik»."""
    foran, etter = tekst[:start], tekst[slutt:]
    if tall in vinduer and (_ETTER_DAG.match(etter) or (tall == MA_VINDU and _FORAN_MA.search(foran))):
        return True
    if tall in (ANTALL_SJEKKER, styrke) and (_ETTER_SJEKK.match(etter) or _FORAN_STYRKE.search(foran)):
        return True
    if tall == ANTALL_SJEKKER and _FORAN_TRE.search(foran):
        return True
    return tall == TERSKEL and bool(_ETTER_TERSKEL.match(etter) or _FORAN_TERSKEL.search(foran))


_GJETNING = re.compile(r"(?<![a-zæøå])(" + "|".join(GJETNING + AARSAKER) + r")", re.IGNORECASE)


@dataclass(frozen=True)
class Kontrollsvar:
    besto: bool
    grunner: tuple[str, ...]

    @property
    def grunn(self) -> str | None:
        """Grunnene som én tekst for KIRad.grunn, eller None."""
        return "; ".join(self.grunner) if self.grunner else None


def _styrketall(ord_: str) -> int | None:
    ord_ = ord_.lower()
    if ord_.isdecimal() and len(ord_) <= _LENGSTE_TALL:
        return int(ord_)
    return STYRKEORD.get(ord_)


def kontroller(tekst: str, grunnlag: Mapping[str, object]) -> Kontrollsvar:
    """De fire punktene i FR-603. Gir alle grunnene, ikke bare den foerste."""
    if not isinstance(tekst, str):
        raise TypeError("tekst maa vaere en tekst")
    styrke = grunnlag["styrke"]
    if type(styrke) is not int:
        raise TypeError("styrke i grunnlaget maa vaere et heltall")
    retning = grunnlag["retning"]
    if type(retning) is not str:
        raise TypeError("retning i grunnlaget maa vaere en tekst")
    tekst = normaliser(tekst)
    grunner: list[str] = []
    # Story 10.9: formene for moenstrene leses og tas ut foerst.
    tekst, grunner = _moenstrene(tekst, grunnlag)

    # 1. Retning og styrke, der teksten sier dem.
    for moenster in _RETNING_UTSAGN:
        for treff in moenster.finditer(tekst):
            foran, ikke = treff.group(1), treff.group(2)
            verdi = next(v for v in treff.groups()[2:] if v).lower()
            if foran and (_ANNEN_RETNING.match(foran) or _EN_SJEKK_FORAN.search(foran)):
                continue
            if (verdi == retning.lower()) == bool(ikke):
                grunner.append(f"1: retningen «{treff.group(0)[len(foran) :].strip()}», regelen sier {retning}")
    for moenster in _STYRKE_UTSAGN:
        for treff in moenster.finditer(tekst):
            # Med foran-gruppen («av styrke N») er tallet den siste gruppen.
            if moenster.groups == 2 and _EN_SJEKK_FORAN.search(treff.group(1)):
                continue
            tall = _styrketall(treff.group(moenster.groups))
            # «Ingen sjekk ga utslag på interesse» gjelder den sjekken, ikke
            # styrken (gruppens svar 24.10 kl. 21:49). Den sjekkes i _en_sjekk.
            # Gjennomgangen (BH1): bare naar utsagnet om sjekken leses helt, med
            # «ingen», saa en form med ord imellom fortsatt er styrken.
            paa = _UTSLAG_PAA.match(tekst, treff.start())
            if tall == 0 and paa and paa["nei"]:
                continue
            if tall is not None and tall != styrke:
                start = len(treff.group(1)) if moenster.groups == 2 else 0
                grunner.append(f"1: styrken «{treff.group(0)[start:]}», regelen sier {styrke}")

    # Story 10.2e: dagene. Story 10.2i: hovedindeksen, bransjen, boersen og
    # antallet aksjer.
    grunner += _om_dagen(tekst, grunnlag)
    grunner += _dagene(tekst)
    grunner += _en_sjekk(tekst, grunnlag)
    grunner += _maalingene(tekst, grunnlag)

    # 2. Tallene.
    lovlige = FASTE_TALL | {grunnlag[navn] for navn in ANTALLENE if type(grunnlag.get(navn)) is int}
    if MOENSTER_2[0] in grunnlag:
        lovlige |= {VINDU_SAMME_VEI}
    # Story 10.12 (G1): et lovlig tall er lov bare der regelen bruker det.
    vinduer = frozenset(lovlige & {MA_VINDU, VOLATILITET_VINDU, VOLUM_VINDU, VINDU_RETNINGEN, VINDU_SAMME_VEI})
    utenfor = "står ikke der regelen bruker det"
    for treff in _SIFFER.finditer(tekst):
        tall = treff.group(0)
        if "," in tall or "." in tall or len(tall) > _LENGSTE_TALL or int(tall) not in lovlige:
            grunner.append(f"2: tallet «{tall[: _LENGSTE_TALL + 1]}»")
        elif "_" in tekst[max(treff.start() - 1, 0) : treff.end() + 1]:
            # Et feltnavn som «siste_20_positiv» stoppes under punkt 1 (_FELTNAVN).
            continue
        elif not _tallet_staar_riktig(tekst, treff.start(), treff.end(), int(tall), styrke, vinduer):
            grunner.append(f"2: tallet «{tall}» {utenfor}")
    if "%" in tekst or "‰" in tekst:
        grunner.append("2: en prosent")
    for treff in _ENHETER.finditer(tekst):
        grunner.append(f"2: «{treff.group(0)}»")
    for treff in _TALLORD_I_TEKST.finditer(tekst):
        tallet = TALLORD.get(treff.group(1).lower())
        if tallet not in lovlige:
            grunner.append(f"2: tallet «{treff.group(0)}»")
        elif not _tallet_staar_riktig(tekst, treff.start(1), treff.end(1), tallet, styrke, vinduer):
            grunner.append(f"2: tallet «{treff.group(0)}» {utenfor}")

    # 3. Raad.
    for treff in _RAAD.finditer(tekst):
        grunner.append(f"3: «{treff.group(0)}»")
    # Story 10.12 (G2): bare ordene i ORDENE.
    for ord_ in ukjente_ord(tekst):
        grunner.append(f"3: ordet «{ord_}» er ikke blant ordene teksten kan bruke")

    # 4. Gjetning og aarsaker utenfor grunnlaget.
    for treff in _GJETNING.finditer(tekst):
        grunner.append(f"4: «{treff.group(0)}»")
    for treff in _EGET_MOENSTER.finditer(tekst):
        grunner.append(f"4: «{treff.group(0)}», modellen finner ikke mønstre selv")

    return Kontrollsvar(besto=not grunner, grunner=tuple(grunner))


__all__ = [
    "AARSAKER",
    "GJETNING",
    "ORDENE",
    "RAAD",
    "TALLORD",
    "Kontrollsvar",
    "kontroller",
    "normaliser",
    "raad_i",
    "ukjente_ord",
]
