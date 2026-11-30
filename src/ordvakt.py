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
altså begge bevegelsens bidrag blir børsdag børsdager dagen dager dagers denne derfor dermed derimot
endringen ett gav gir gitt grensene gått hadde handelsdager hver hvert intet interessens klart lite liten litt
lå ma median målt ned noen nå om opp overveiende samlet samt se sett signal signalstyrke signalstyrken sjekk
sjekker slo slår snitt standardavvik sterkt stort styrke styrken svakt så tabellen terskel terskelen tett
totalt trendens tydelig uendret ut utslaget vindu vinduet volatilitet volatiliteten volum volumet
aksje aksjene andre annen blant børsdagen del gjelder grunnlaget handelsdagene hatt hverken høyere høyt lavere
lavt men mot måler måles negative peker positive regelen sammenlignes selskapet si signaler sin til
"""
ORDENE = frozenset((_ORD_I_FORMENE + _ORD_I_REGELEN).split()) | frozenset(TALLORD)
_ORD = re.compile(r"[^\W\d_]+")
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


def raad_i(tekst: str) -> list[str]:
    """Ordene fra RAAD i teksten. Visningen bruker den samme lista som
    kontrollen (story 10.12, D-AA3)."""
    return [treff.group(0) for treff in _RAAD.finditer(normaliser(tekst))]
