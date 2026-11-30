"""Ordene KI-teksten for én aksje kan bruke, og ordene som gir råd - story
10.12, G2 i kodegjennomgangen av v1, NFR-06, FR-603.

Ren logikk uten modell, nett og base. Kontrollen (ki_kontroll.py) bruker
listene når teksten lages, og visningen (ki_visning.py) når den vises, så en
rad som besto en eldre kontroll, prøves mot dagens lister. Fila importerer
ingen av KI-modulene, så webserveren kan bruke den uten å importere
kontrollen eller prompten (AD-10).

ORDENE er en lukket liste: ordene i formene prompten gir, ordene kontrollen
leser i punkt 1, og ordene i tekstene som har bestått (lest 26.11: de 454
tekstene for én aksje i KI-loggen brukte 94 ulike ord). Et ord utenfor lista
stoppes, så et råd ikke består fordi ordene i det mangler i RAAD, heller
ikke på engelsk. Navn på aksjer og selskaper står ikke i lista: grunnlaget
har ingen navn (ki_grunnlag.py).
"""

import re
import unicodedata

TALLORD = {
    "null": 0,
    "to": 2,
    "tre": 3,
    "fire": 4,
    "fem": 5,
    "seks": 6,
    "sju": 7,
    "syv": 7,
    "åtte": 8,
    "ni": 9,
    "ti": 10,
    "elleve": 11,
    "tolv": 12,
    "tretten": 13,
    "fjorten": 14,
    "femten": 15,
    "seksten": 16,
    "sytten": 17,
    "atten": 18,
    "nitten": 19,
    "tjue": 20,
    "tyve": 20,
    "tretti": 30,
    "førti": 40,
    "femti": 50,
    "seksti": 60,
    "sytti": 70,
    "åtti": 80,
    "nitti": 90,
    "hundre": 100,
    "tusen": 1000,
}

RAAD = (
    r"kjøp",
    r"selg",
    r"salgs",
    r"anbefal",
    r"bør\b",
    r"råd\b",
    r"rådgiv",
    r"investerings\w*",
    r"alternativ for investorer",
    r"kursmål",
    r"behold",
    r"hold(?:e|er)?\b",
    r"oppside",
    r"nedside",
    r"undervurdert",
    r"overvurdert",
    r"attraktiv",
    r"buy\b",
    r"sell\b",
    r"should\b",
    # Story 10.10 (NFR-06): «verdt å følge» og «følg med».
    r"verdt",
    # Gjennomgangen (BH6): ogsaa «følges med», «følger med» og «fulgte med».
    r"følg\w*\s+med",
    r"fulgt\w*\s+med",
    # Story 10.12 (gjennomgangen, BH5): råd med ord som ellers er lov.
    r"(?:til|for)\s+handel",
    r"(?:ut\s+av|inn\s+i)\s+aksjen",
)

_RAAD = re.compile(r"(?<![a-zæøå])(" + "|".join(RAAD) + r")", re.IGNORECASE)

# Story 10.12 (G2): ordene teksten kan bruke. Alt annet stoppes under punkt
# 3, så et råd ikke består fordi ordene i det mangler i RAAD, heller ikke på
# engelsk. Tallordene står her og prøves under punkt 2. Navn på aksjer og
# selskaper står ikke her: grunnlaget har ingen navn (ki_grunnlag.py).
# Ordene i tekstene som har bestått, og i formene prompten gir.
_ORD_I_FORMENE = """
aksjen alle at av betyr bevegelse bevegelsen blandet ble børsdagene dag dagene dagens de den det dette eller en
endring enn er et falt for fordi ga ganger gikk handel handlet har heller hovedindeksen i ikke ingen interesse
interessen kun kunne kursen ligger med mens mer minst motsatt mye måneden negativ negativt noe nær og også over
positiv positivt på retning retningen samme sammenlignet signalet siste sjekken sjekkene skiftet skjer snittet
som steg stor svinger telles tillegg trend trenden typen under uten utslag vanlig vanligvis var vei verken
vurderte vært én
"""
# Ordene kontrollen leser i punkt 1, og merket om aksjene grensene er målt på.
_ORD_I_REGELEN = """
altså begge bevegelsens bidrag børsdag børsdager dagen dager dagers denne derfor dermed derimot
endringen ett gav gitt grensene gått hadde handelsdager hver hvert intet interessens klart lite liten litt
lå ma median målt ned noen om opp overveiende samlet samt se sett signal signalstyrke signalstyrken sjekk
sjekker slo slår snitt sterkt stort styrke styrken svakt så tabellen tett
totalt trendens tydelig uendret ut utslaget vindu vinduet volatilitet volatiliteten volum volumet
aksje aksjene andre annen blant børsdagen del gjelder grunnlaget handelsdagene hatt hverken høyere høyt lavere
lavt men mot måler måles negative positive regelen sammenlignes selskapet si signaler sin til
bare bygger da gjennomsnittet hvor kursens langt mange når omsetningen resultat resultatet rundt sjekkens større
viser trendsjekken bevegelsessjekken interessesjekken trend-sjekken bevegelse-sjekken interesse-sjekken
trend-signalet
"""
# Gjennomgangen av 10.12 (BH5): ord som er tatt ut igjen, fordi de gir en
# spådom eller et råd sammen med ordene i lista («kursen blir høyere»,
# «signalet peker opp», «ut av aksjen nå», «aksjen gir mer enn andre»), og ord
# som aldri skal inn. tests/test_kontrollen_10_12.py låser lista.
ALDRI = frozenset(
    "blir peker nå gir kan gå inn billig dyr nok bør vil tidspunkt investorer posisjonen øke kjøp selg standardavvik "
    "terskel terskelen godt veldig svært særlig".split()
)
ORDENE = frozenset((_ORD_I_FORMENE + _ORD_I_REGELEN).split()) | frozenset(TALLORD)
# Gjennomgangen (ECH3): et ord med bindestrek er ett ord, så «opp-signal»
# ikke består fordi «opp» og «signal» står i lista.
_ORD = re.compile(r"[^\W\d_]+(?:-[^\W\d_]+)*")
# Gjennomgangen (ECH1, ECH2, VG3): tegnene teksten kan bruke. Emoji, andre
# skriftsystemer og sifre utenom 0-9 stoppes.
_ANDRE_TEGN = re.compile(r"[^A-Za-zÆØÅæøåÉéÈèÒòÓóÔô0-9\s.,:;!?()«»\"'*_/%+‹›–—-]")
_USYNLIGE = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"))


def normaliser(tekst: str) -> str:
    """NFC og uten myk bindestrek og usynlige tegn."""
    return unicodedata.normalize("NFC", tekst).translate(_USYNLIGE)


def ukjente_ord(tekst: str) -> list[str]:
    """Ordene i teksten som ikke står i ORDENE, hvert én gang, i rekkefølgen
    de står. Story 10.12: kontrollen og visningen bruker den samme."""
    funnet: dict[str, None] = {}
    for ord_ in _ORD.findall(normaliser(tekst)):
        if ord_.lower() not in ORDENE:
            funnet.setdefault(ord_.lower())
    return list(funnet)


def andre_tegn(tekst: str) -> list[str]:
    """Tegnene i teksten som ikke er bokstaver, sifrene 0-9 eller vanlig
    tegnsetting, hvert én gang."""
    return list(dict.fromkeys(_ANDRE_TEGN.findall(normaliser(tekst))))


def raad_i(tekst: str) -> list[str]:
    """Ordene fra RAAD i teksten. Visningen bruker den samme lista som
    kontrollen (story 10.12, D-AA3)."""
    return [treff.group(0) for treff in _RAAD.finditer(normaliser(tekst))]


# Story 10.12 (G1): der regelen bruker tallene. Et lovlig tall er lov bare
# på plassen sin. Gjennomgangen (BH1, BH2, BH4): terskelen har ingen plass,
# fordi ingen form i prompten bruker den, «tre» og styrken må stå ved
# «sjekkene» eller etter «styrken», og et vindu ved dagene må ha ordet for
# det som måles, foran («snittet for de siste 50 børsdagene», «sammenlignet
# med de siste 20 dagene»).
ANTALL_SJEKKER = 3
VINDUENE = frozenset({5, 20, 50})
MA_VINDUET = 50
_NAER = 80
_ETTER_DAG = re.compile(r"\s*(?:(?:vurderte|siste)\s+)?(?:børs|handels)?dag(?:er|ene|en)?(?![a-zæøå-])", re.IGNORECASE)
_ETTER_DAGERS = re.compile(r"\s*-?\s*dagers[\s-]+(?:glidende\s+)?(?:gjennom)?snitt", re.IGNORECASE)
_INNLEDNING = re.compile(
    r"(?<![a-zæøå])(?:(?:gjennom)?snitt\w*|sammenlign\w*|svinger|vindu\w*|mål\w*|median\w*)(?![a-zæøå])"
    r"(?:\W+\w+){0,4}\W*$",
    re.IGNORECASE,
)
_FOERST_DAGER = re.compile(r"\s+(?:børs)?dager\s+er(?![a-zæøå])", re.IGNORECASE)
_FORAN_MA = re.compile(r"(?<![a-zæøå])ma[\s-]?$", re.IGNORECASE)
_AV_TRE_SJEKKENE = re.compile(r"\s+av\s+(?:de\s+)?(?:tre|3)\s+sjekk(?:er|ene)(?![a-zæøå-])", re.IGNORECASE)
_SJEKKENE_ETTER = re.compile(r"\s+sjekk(?:er|ene)(?![a-zæøå-])", re.IGNORECASE)
_FORAN_TRE = re.compile(r"(?<![a-zæøå])(?:alle|av\s+de|de|av|har|på)\s+$", re.IGNORECASE)
_STYRKEN = (
    r"(?<![a-zæøå])(?:signal)?styrken?(?:\s+(?:på|til)\s+signalet)?(?:\s*:|\s+(?:er|var|blir|ble|på))?\s+"
    r"(?:altså\s+|derfor\s+|samlet\s+|dermed\s+)?"
)
_FORAN_STYRKE = re.compile(_STYRKEN + r"$", re.IGNORECASE)
_STYRKE_AV = re.compile(_STYRKEN + r"[\wæøå]+\s*(?:/|\s+av\s+(?:de\s+)?)$", re.IGNORECASE)
# Leddet tallet står i: fra forrige skilletegn eller bindeord.
_LEDD = re.compile(r"(?:[.!?;:,()–—]|(?<![a-zæøå])(?:fordi|og|men|mens|at|som)(?![a-zæøå]))", re.IGNORECASE)
# Ord foran tallet i samme ledd som sier at tallet er en måling, ikke regelens.
_MAALING_FORAN = re.compile(
    r"(?<![a-zæøå])(?:steg|stiger|steget|falt|faller|sank|synker|ligger|lå|opp|ned|høyere|lavere|mer|mindre|handlet)"
    r"(?![a-zæøå])",
    re.IGNORECASE,
)
_STJERNER = str.maketrans("", "", "*")


def tallet_staar_riktig(
    tekst: str, start: int, slutt: int, tall: int, vinduer=VINDUENE, styrker=frozenset(range(ANTALL_SJEKKER + 1))
) -> bool:
    """Om tallet i tekst[start:slutt] står der regelen bruker det: et vindu
    ved dagene, med ordet for det som måles foran, eller i «MA50», og tre og
    styrken ved sjekkene eller etter «styrken». Fet skrift rundt tallet
    regnes ikke med. Bare teksten nær tallet leses (gjennomgangen, BH8)."""
    foran = tekst[max(start - _NAER, 0) : start].translate(_STJERNER)
    etter = tekst[slutt : slutt + _NAER].translate(_STJERNER)
    foran = re.split(r"[.!?]\s", foran)[-1]
    leddet = _LEDD.split(foran)[-1]
    if tall in vinduer:
        if tall == MA_VINDUET and _FORAN_MA.search(foran):
            return True
        if _ETTER_DAGERS.match(etter):
            return True
        if _ETTER_DAG.match(etter) and (
            _INNLEDNING.search(foran) or (not foran.strip() and _FOERST_DAGER.match(etter))
        ):
            return True
    if tall in styrker or tall == ANTALL_SJEKKER:
        if _FORAN_STYRKE.search(foran):
            return True
        if tall == ANTALL_SJEKKER and _STYRKE_AV.search(foran):
            return True
        if _MAALING_FORAN.search(leddet):
            return False
        if _AV_TRE_SJEKKENE.match(etter):
            return True
        if tall == ANTALL_SJEKKER and _FORAN_TRE.search(foran) and _SJEKKENE_ETTER.match(etter):
            return True
    return False


# Formene for mønstrene (promptversjon 5 og 6), der tallene er antall dager
# og skift fra grunnlaget. Kontrollen leser dem mot grunnlaget
# (_moenstrene i ki_kontroll.py). Visningen har ikke kontrollen, og tar dem
# bare ut før resten av tallene prøves mot plassen sin.
_TALL = r"(?:\d{1,3})"
_MOENSTERFORMENE = (
    re.compile(
        r"av\s+de\s+(?:siste\s+20(?:\s+vurderte)?|" + _TALL + r"\s+vurderte)\s+børsdagene(?:\s+av\s+de\s+siste\s+20)?"
        r"\s+var\s+signalet",
        re.IGNORECASE,
    ),
    re.compile(r"(?:positivt|negativt|blandet|uten\s+retning)\s+" + _TALL + r"(?![\w-])", re.IGNORECASE),
    re.compile(
        _TALL + r"\s+av\s+de\s+" + _TALL + r"\s+dagene\s+som\s+kunne\s+telles(?:\s+av\s+de\s+siste\s+5\s+børsdagene)?",
        re.IGNORECASE,
    ),
    re.compile(r"skiftet\s+retningen\s+(?:minst\s+)?" + _TALL + r"\s+ganger", re.IGNORECASE),
)
_SIFFER = re.compile(r"[0-9]+(?:[.,][0-9]+)?")
_TALLORDENE = re.compile(
    r"(?<![a-zæøå])((?:"
    + "|".join(sorted(TALLORD, key=len, reverse=True))
    + r")+)(?=$|[^a-zæøå]|dag|uke|måned|år|time)",
    re.IGNORECASE,
)


def tall_utenfor_plassen(tekst: str) -> list[str]:
    """Tallene i teksten som verken står i en form for mønstrene eller der
    regelen bruker dem. For visningen (gjennomgangen av 10.12, AA1): raden
    har alt bestått kontrollen mot grunnlaget, og her prøves bare plassen."""
    tekst = re.sub(r"\s+", " ", normaliser(tekst))
    for form in _MOENSTERFORMENE:
        tekst = form.sub(" ", tekst)
    funnet = []
    for treff in _SIFFER.finditer(tekst):
        tall = treff.group(0)
        if not tall.isdecimal() or len(tall) > 3 or not tallet_staar_riktig(tekst, *treff.span(), int(tall)):
            funnet.append(tall)
    for treff in _TALLORDENE.finditer(tekst):
        tall = TALLORD.get(treff.group(1).lower())
        if tall is None or not tallet_staar_riktig(tekst, *treff.span(1), tall):
            funnet.append(treff.group(1))
    return funnet
