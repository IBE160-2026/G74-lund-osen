"""Omvisningen - story 8.37c.

Gruppens tekst i sju deler (dagsfila 08.12 kl. 16:17–16:50), med svarene
kl. 16:55, 17:44, 21:43 og 22:20 (`spec-8-37c-omvisningen.md`). Omvisningen
erstatter de to knappene og tilbudet første gang fra 8.9, 8.25 og 8.26.

Ren logikk: fila leser ingen filer og gjør ingen kall. Hvert steg er en ordbok
som rammen skriver som JSON, og som `hjelp.js` leser. Teksten er låst. Navn,
tall og merker hentes fra aksjen og dagen på skjermen (eksempelet), med de
samme klassene som i appen, og de faste tallene fra konstantene (regel 21).
Bare stegene på siden som vises, får innholdet sitt (html); de andre har
bare nummeret, siden og adressen, så skriptet kan gå videre og telle.

En del merker fylles av skriptet fra siden: `data-tekst-fra` (teksten i et
element), `data-klon` (en kopi av et element) og `data-krever` (raden står
bare når elementet finnes). Da står ingen telling fra siden i teksten.
"""

from dataclasses import dataclass
from datetime import date

from markupsafe import Markup

from boersometer import GRENSE_LYS, GRENSE_STERK, _noeyaktig
from demo import DEMOUNIVERS
from kursdata import AKSJEUNIVERS
from markedsoversikt import RETNINGSVISNING, UKJENT_RETNING, Retningsvisning, grensen_som_tekst
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, STANDARD, Parametre, bevegelsesdesimaler
from tallformat import dato as dato_tekst
from tallformat import desimaler_mot_grense, ganger, tall, ukedag
from valg import KVOTE, TAK
from vurderingsdata import Vurdering

ANTALL_SJEKKER = 3

# Navnet på boksen på oversikten (gruppens svar 08.12 kl. 16:55, steg 1).
# Malen og steg 7 bruker det, så navnet står likt overalt.
SLIK_LESER = "Slik leser du signalet"

# Knappenavnet på aksjesiden (8.37b) som står som merke i steg 21. Unntaket
# i rådordtesten gjelder bare det (gruppens svar 08.12 kl. 22:20).
LAGRE_OG_FOELG = "Lagre og følg med"

# Sidene omvisningen går gjennom. «oversikt» er «/», og steg 8 har sin egen
# adresse med sorteringen. «aksje» og «investorside» får adressen av
# eksempelet i skriptet.
ADRESSE_OVERSIKT = "/"
ADRESSE_SORTERT = "/?sorter=endring&orden=synkende"

# Stegene bare i demoen, og stegene om notatene (borte med «Notater» av,
# spørsmål 5).
BARE_I_DEMOEN = frozenset({20})
OM_NOTATENE = frozenset({21, 27})
# Stegene som trenger eksempelet med en vurdering (spørsmål 2), og stegene
# som trenger lenken til investorsiden (spørsmål 16).
TRENGER_VURDERING = frozenset({2, 13, 14, 17})
TRENGER_INVESTORSIDE = frozenset({19, 20})

# PR 1 hadde steg 1–21. PR 2 la til 22–29. Story 8.39 (spørsmål 21) delte steg
# 15 i to, så stegene etter fikk ett nummer til, og det siste er 30.
SISTE_STEG = 30

# Story 8.48 (instruksjonen 13.12 kl. 23:47, steg 2): omvisningen i to deler,
# med valgsteget mellom dem. Stegene beholder numrene sine. Gruppens numre er
# fra tabellen i 8.37c, så «15 Kursgrafen» er steg 15 og 16 her
# (spec-8-48-omvisningen-i-to-deler.md, «Gruppens numre mot koden»).
VALGSTEGET = 0
GAMMEL_REKKEFOELGE = tuple(range(1, SISTE_STEG + 1))
DEL_1 = (1, 2, 6, 13, 14, 15, 16, 17, 18, 5, 12, 24, 3)
DEL_2 = (4, 7, 8, 10, 11, 9, 23, 25, 26, 19, 20, 21, 27, 22, 28, 29, 30)
TO_DELER = (*DEL_1, VALGSTEGET, *DEL_2)
# Rekkefølgen omvisningen går i. Den gamle settes tilbake med denne ene
# linja: REKKEFOELGE = GAMMEL_REKKEFOELGE
REKKEFOELGE = TO_DELER

# Del 2 går til aksjesiden fra Min liste, så lenken øverst sier «‹ Min liste»
# (app.les_fra). Steg 27 står der også, med panelet.
FRA_MIN_LISTE = "/min-liste?vis=alle"
PAA_AKSJESIDEN_FRA_MIN_LISTE = frozenset({19, 21, 27, 22})

# Valgsteget, ordrett fra instruksjonen.
VALGTITTEL = "Omvisning del 1 er ferdig"


@dataclass(frozen=True)
class Eksempel:
    """Aksjen omvisningen viser: den øverste i tabellen på oversikten, og
    aksjesiden for den. vurdering er den lagrede (AD-7), aldri regnet her."""

    navn: str
    symbol: str
    dag: date
    vurdering: Vurdering | None
    retning: Retningsvisning = UKJENT_RETNING


# --- Merkene, med klassene fra appen ------------------------------------------

_NAVN = {"T": "Trend", "B": "Bevegelse", "I": "Interesse"}


def _fortegn(verdi: int) -> str:
    return "+1" if verdi > 0 else "-1" if verdi < 0 else "0"


def brikke(bokstav: str, verdi: int | None) -> Markup:
    """Som brikker() i _brikker.html. Uten verdi er brikken grå uten tall
    (steg 15)."""
    if verdi is None:
        return Markup('<span class="sjekk brikke graa"><abbr title="{}">{}</abbr></span>').format(
            _NAVN[bokstav], bokstav
        )
    klasse = "pluss" if verdi > 0 else "minus" if verdi < 0 else "null"
    return Markup('<span class="sjekk brikke {}"><abbr title="{}">{}</abbr> {}</span>').format(
        klasse, _NAVN[bokstav], bokstav, _fortegn(verdi)
    )


# Story 8.39 (steg 4 kl. 19:10): merkene i steg 15 og 16, tegnet som i kursgrafen:
# en liten SVG med samme element og klasse som i grafen (aksje.html), så
# fargen, formen og streken kommer fra de samme reglene i stil.css.
_GRAFMERKER = {
    "kurs": '<polyline class="kurslinje" points="2,7 24,7"></polyline>',
    "indeks": '<polyline class="indekslinje" points="1,7 25,7"></polyline>',
    "snitt": '<polyline class="ma50linje" points="2,7 24,7"></polyline>',
    "baand": '<rect class="baand" x="3" y="1" width="20" height="12"></rect>',
    "grense": '<polyline class="grensestrek" points="2,7 24,7"></polyline>',
    "median": '<polyline class="medianstrek" points="2,7 24,7"></polyline>',
    "positiv": '<circle class="signaldag positiv" cx="13" cy="7" r="4"></circle>',
    "negativ": '<rect class="signaldag negativ" x="9" y="3" width="8" height="8"></rect>',
    "blandet": '<polygon class="signaldag blandet" points="13,1.8 18.2,7 13,12.2 7.8,7"></polygon>',
    "alle": '<circle class="signaldag positiv alle" cx="13" cy="7" r="5"></circle>',
    # Story 8.42, tillegg D: prikken for en dag regnet i ettertid, i «Mer om grafen».
    "ettertid": '<circle class="signaldag positiv ettertid" cx="13" cy="7" r="4"></circle>',
    "justeringsdag": '<line class="justeringsdag" x1="13" y1="3" x2="13" y2="13"></line>',
}


def grafmerke(navn: str) -> Markup:
    """Et merke fra kursgrafen til en rad i steg 15 eller 16."""
    return Markup('<svg class="omvisning-graf" viewBox="0 0 26 14" aria-hidden="true">{}</svg>').format(
        Markup(_GRAFMERKER[navn])
    )


def brikkene(t: int, b: int, i: int) -> Markup:
    return Markup('<span class="sjekker">{} {} {}</span>').format(brikke("T", t), brikke("B", b), brikke("I", i))


def styrkepille(verdi: int, p: Parametre = STANDARD) -> Markup:
    """Som styrke() i _brikker.html: 3 av 3 og fra terskelen som pille."""
    tekst = f"{verdi} av {ANTALL_SJEKKER}"
    if verdi == ANTALL_SJEKKER:
        return Markup('<span class="pille tre-av-tre">{}</span>').format(tekst)
    if verdi >= p.terskel:
        return Markup('<span class="pille to-av-tre">{}</span>').format(tekst)
    return Markup('<span class="styrketall">{}</span>').format(tekst)


def retningspille(r: Retningsvisning) -> Markup:
    """Som retningspille() i _brikker.html."""
    if r.klasse == "ukjent":
        return Markup(
            '<span class="retningstekst ukjent"><span class="symbol" aria-hidden="true">{}</span> {}</span>'
        ).format(r.symbol, r.tekst)
    return Markup('<span class="retningspille {}"><span class="symbol" aria-hidden="true">{}</span>{}</span>').format(
        r.klasse, r.symbol, r.tekst
    )


def merke(tekst: str, klasse: str = "omvisning-ord") -> Markup:
    return Markup('<span class="{}">{}</span>').format(klasse, tekst)


def rad(merket: Markup | str, forklaring: str, krever: str = "", bare_bred: bool = False) -> Markup:
    """En rad: merke – forklaring. krever er et element raden trenger på
    siden; finnes det ikke, tar skriptet bort raden («Mangler et tall, faller
    linja bort»). bare_bred: raden står bare fra 1056 px (gjennomgangen av
    PR 2, BL5)."""
    attr = Markup(' data-krever="{}"').format(krever) if krever else Markup("")
    klasse = "omvisning-rad bare-bred-rad" if bare_bred else "omvisning-rad"
    return Markup('<li class="{}"{}><span class="merket">{}</span><span class="forklaring">{}</span></li>').format(
        klasse, attr, merket, forklaring
    )


def rader(*innhold: Markup) -> Markup:
    return Markup('<ul class="omvisning-rader">{}</ul>').format(Markup("").join(innhold))


def kort(merket: Markup | str, tekst: str, navn: str = "", krever: str = "") -> Markup:
    """Et kort med merke og tekst. krever som i rad() (gjennomgangen av 8.38,
    ECH10)."""
    navnet = Markup('<span class="kortnavn">{}</span>').format(navn) if navn else Markup("")
    attr = Markup(' data-krever="{}"').format(krever) if krever else Markup("")
    return Markup(
        '<li class="omvisning-kort"{}><span class="merket">{}</span>{}<span class="forklaring">{}</span></li>'
    ).format(attr, merket, navnet, tekst)


def kortene(*innhold: Markup) -> Markup:
    return Markup('<ul class="omvisning-kortene">{}</ul>').format(Markup("").join(innhold))


def avsnitt(tekst: Markup | str) -> Markup:
    return Markup('<p class="omvisning-avsnitt">{}</p>').format(tekst)


def graatt(tekst: Markup | str) -> Markup:
    return Markup('<p class="omvisning-graa">{}</p>').format(tekst)


# Svaret på S9: elementene periodeknappene står i på siden (_perioder.html).
PERIODEVALG = "nav.periodevalg>ul>li"


def fra_siden(velger: str) -> Markup:
    """Teksten i et element på siden, fylt inn av skriptet."""
    return Markup('<span class="fra-siden" data-tekst-fra="{}"></span>').format(velger)


def klon(velger: str, klasse: str = "", uten_valg: bool = False, omslag: str = "", reserve: str = "") -> Markup:
    """En kopi av et element på siden, satt inn av skriptet. Story 8.38
    (AK41, regel 1 i tillegg 2): kontrollene i boksen er kopier av dem i
    appen, så farge, fyll, ikon og tilstand er de samme. klasse legges på
    kopien, som «valgt» på en valgbrikke (AK49). uten_valg: kopien står uten
    avkrysningen fra siden (gjennomgangen av 8.38, BL5 og ECH11).

    Svaret på S9 (10.12 kl. 00:05): også knappene er kopier. omslag er
    elementene kopien står i, som «nav.periodevalg>ul>li», så stilen fra appen,
    som er knyttet til dem, gjelder i boksen. reserve er knappen fra appen,
    med klassene derfra, når siden ikke har den, som «Angre» uten en aksje som
    venter."""
    attr = Markup(' data-klon-klasse="{}"').format(klasse) if klasse else Markup("")
    if uten_valg:
        attr += Markup(' data-klon-uten="checked"')
    if omslag:
        attr += Markup(' data-klon-omslag="{}"').format(omslag)
    if reserve:
        attr += Markup(' data-klon-reserve="{}"').format(reserve)
    return Markup('<span class="klon" data-klon="{}"{}></span>').format(velger, attr)


def avsnitt_som_krever(tekst: Markup | str, krever: str, graa: bool = False) -> Markup:
    """Story 8.38 (regel 2 i tillegg 2): et avsnitt som bare står når
    elementet finnes på siden, som en rad med krever."""
    klasse = "omvisning-graa" if graa else "omvisning-avsnitt"
    return Markup('<p class="{}" data-krever="{}">{}</p>').format(klasse, krever, tekst)


def egenmerke() -> Markup:
    """Merket «Egen» som i appen (_egne.html, index.html)."""
    return Markup('<span class="egenmerke">Egen</span>')


def utenformerke() -> Markup:
    """Merket «Utenfor målingen» som i appen."""
    return Markup('<span class="utenformerke">Utenfor målingen</span>')


def smaa_ruter(*klasser: str) -> Markup:
    """Story 8.38 (AK47): små ruter med klassene fra børsometeret."""
    return Markup("").join(Markup('<span class="omvisning-liten-rute {}"></span>').format(k) for k in klasser)


# --- Setningene om eksempelet (spørsmål 2, «Til gruppen før flettingen») ------

_ORD_FOR_ANTALL = {3: "Alle tre", 2: "To av tre", 1: "Én", 0: "Ingen"}
_SMAA_ORD_FOR_ANTALL = {3: "alle tre", 2: "to av tre", 1: "én", 0: "ingen"}
# Gjennomgangen 11.12 av 8.42 (T5, spørsmål 42, svaret 12.12 kl. 00:45):
# ordlista har valgt bort «opp» og «ned» om retningen, så sjekkene «ga +1»
# eller «ga -1», som «Noen ga +1 og noen -1». Her sto «pekte opp/ned».
_VEI = {POSITIV: "ga +1", NEGATIV: "ga -1"}


def _sjekkene(v: Vurdering) -> tuple[int, int, int]:
    return v.trend, v.bevegelse, v.interesse


def styrkesetning(v: Vurdering) -> Markup:
    return Markup("{} slo ut, så signalstyrken er {}.").format(_ORD_FOR_ANTALL[v.styrke], styrkepille(v.styrke))


def retningssetning(v: Vurdering, r: Retningsvisning) -> Markup:
    if v.retning in _VEI:
        hvem = {3: "Alle", 2: "Begge", 1: "Den"}[v.styrke]
        start = f"{hvem} {_VEI[v.retning]}"
    elif v.retning == BLANDET:
        # Story 8.42 (spørsmål 25, gruppens svar 11.12 kl. 11:20): ordlistas ord.
        start = "Noen ga +1 og noen -1"
    else:
        start = "Ingen pekte noen vei"
    return Markup("{}, så retningen er {}.").format(start, retningspille(r))


def _prosent(verdi: float, desimaler: int) -> str:
    return tall(abs(verdi) * 100, "maaling", desimaler, fortegn=False)


def trendlinje(v: Vurdering, p: Parametre, kort_form: bool = False) -> str:
    """«Trend: kursen er 4,6 % under snittet …», med desimalene fra siden
    (signalberegning._trendforklaring)."""
    if v.trend == 0 and not kort_form:
        return "Trend: slo ikke ut."
    antall = desimaler_mot_grense(v.trend_avvik * 100, p.noytralsone * 100)
    vei = "under" if v.trend_avvik < 0 else "over"
    vindu = tall(p.ma_vindu, "heltall")
    if kort_form:
        grense = tall(p.noytralsone * 100, "grense")
        gir = "-1" if v.trend_avvik < 0 else "+1"
        # Gjennomgangen 11.12 (L5, AKF7): «snittet de siste … børsdagene», som
        # svaret på spørsmål 33 i 8.42.
        return (
            f"Trend: kursen er {_prosent(v.trend_avvik, antall)} {vei} snittet de siste {vindu} børsdagene. "
            f"Mer enn {grense} {vei} gir {gir}. Viser om noe har endret seg over tid."
        )
    return f"Trend: kursen er {_prosent(v.trend_avvik, antall)} {vei} snittet de siste {vindu} børsdagene."


def bevegelseslinje(v: Vurdering, kort_form: bool = False) -> str:
    """«Bevegelse: den falt 5,5 %, mens den vanligvis svinger rundt 1,9 %.»,
    med desimalene fra siden (signalberegning.bevegelsesdesimaler)."""
    if v.bevegelse == 0 and not kort_form:
        return "Bevegelse: slo ikke ut."
    antall = bevegelsesdesimaler(v.dagens_endring, v.standardavvik)
    vei = "falt" if v.dagens_endring < 0 else "steg"
    dagens, vanlig = _prosent(v.dagens_endring, antall), _prosent(v.standardavvik, antall)
    # Gjennomgangen av PR 1 (ECH9): en dag uten endring «sto stille».
    if v.dagens_endring == 0:
        return f"Bevegelse: sto stille, mens den vanligvis svinger {vanlig}." + (
            " Viser om dagen var uvanlig." if kort_form else ""
        )
    if kort_form:
        return f"Bevegelse: {vei} {dagens}, mens den vanligvis svinger {vanlig}. Viser om dagen var uvanlig."
    return f"Bevegelse: den {vei} {dagens}, mens den vanligvis svinger rundt {vanlig}."


def interesselinje(v: Vurdering, p: Parametre, kort_form: bool = False) -> str | None:
    """«Interesse: det ble handlet nesten 3 ganger så mye som vanlig.» Uten
    forholdstall faller linja bort på aksjesiden, og på oversikten står
    «slo ikke ut» (interesse er da 0)."""
    if v.volumforhold is None:
        return None if kort_form else "Interesse: slo ikke ut."
    if kort_form:
        antall = desimaler_mot_grense(v.volumforhold, p.volumfaktor, minst=2)
        return (
            f"Interesse: det ble handlet {tall(v.volumforhold, 'forhold', antall)} ganger så mye som vanlig. "
            f"Over {tall(p.volumfaktor, 'faktor')} gir utslag. "
            "Viser om mange flere enn vanlig handlet, altså at mange reagerte."
        )
    if v.interesse == 0:
        return "Interesse: slo ikke ut."
    return f"Interesse: det ble handlet {ganger(v.volumforhold, p.volumfaktor)} så mye som vanlig."


_UVANLIG = {"trend": "Kursen over tid", "bevegelse": "Dagen", "interesse": "Handelen"}


def summen(v: Vurdering, r: Retningsvisning, p: Parametre) -> Markup:
    """Sum-avsnittet i steg 14, tilpasset dagens utfall."""
    if v.styrke == 0:
        start = "Sum: ingen slo ut"
    elif v.retning == BLANDET:
        start = f"Sum: {_SMAA_ORD_FOR_ANTALL[v.styrke]} slo ut, i hver sin retning"
    else:
        start = f"Sum: {_SMAA_ORD_FOR_ANTALL[v.styrke]} slo ut og {_VEI.get(v.retning, 'pekte ingen vei')}"
    deler = [Markup("{}: {} {}.").format(start, styrkepille(v.styrke, p), retningspille(r))]
    slo = [navn for navn in ("trend", "bevegelse", "interesse") if getattr(v, navn) != 0]
    if len(slo) == 3:
        deler.append("Kursen over tid, dagen og handelen var uvanlige på samme dag.")
    elif len(slo) == 2:
        deler.append(f"{_UVANLIG[slo[0]]} og {_UVANLIG[slo[1]].lower()} var uvanlige på samme dag.")
    elif len(slo) == 1:
        deler.append(f"{_UVANLIG[slo[0]]} var uvanlig.")
    if v.styrke >= p.terskel:
        # Story 8.38 (AK44): i fet.
        deler.append(Markup("<strong>Derfor skiller den seg ut.</strong>"))
    # Story 8.38 (AK44, tillegg 2): summen står i en egen boks, gul ved 3 av 3,
    # og linja om kjøpe eller selge under boksen (IKKE_KJOEP_ELLER_SALG).
    klasse = "omvisning-sum tre-av-tre" if v.styrke == ANTALL_SJEKKER else "omvisning-sum"
    return Markup('<div class="{}">{}</div>').format(klasse, Markup(" ").join(deler))


# Gruppens svar 09.12 kl. 11:20: «kjøpe eller selge» står, med «ikke» foran i
# samme setning. Story 8.38 (AK44): under boksen med summen.
IKKE_KJOEP_ELLER_SALG = "Signalet sier ikke om det er tid for å kjøpe eller selge: det må du vurdere selv."


def _styrkeord(v: Vurdering) -> str:
    return {
        3: "signalstyrken: alle tre sjekkene slo ut",
        2: "signalstyrken: to av tre sjekkene slo ut",
        1: "signalstyrken: én av tre sjekkene slo ut",
        0: "signalstyrken: ingen av sjekkene slo ut",
    }[v.styrke]


def _retningsord(v: Vurdering) -> str:
    if v.retning in _VEI:
        hvem = {3: "alle", 2: "begge", 1: "den"}[v.styrke]
        return f"retningen: {hvem} pekte {_VEI[v.retning]}"
    if v.retning == BLANDET:
        return "retningen: noen ga +1 og noen -1"
    return "retningen: ingen slo ut"


def _dagen(dag: date, i_aar: int) -> str:
    return f"{ukedag(dag)} {dato_tekst(dag, i_aar)}"


# Story 8.38 (AK46, tillegg 2): eksempelnotatet sier ingenting om signalet,
# som kan ha 3 av 3. Trekker tilbake svaret på G6 09.12 kl. 01:35.
EKSEMPELNOTATET = "Ser på den igjen senere."

# Story 8.38 (spørsmål 12): tjenestene bak KI-teksten (ki_tekst.py).
LOKAL = "lokal"
TJENESTENE = {"gemini": "Gemini", "anthropic": "Anthropic", "openai": "OpenAI"}


def _lagres(start: str, demo: bool, hvor: str = "på denne maskinen") -> str:
    """Story 8.38 (R15, R18, R21, spørsmål 6): i demoen lages basen på nytt
    ved hver start (start.ps1), så det som lagres, huskes til da."""
    return f"{start} {hvor} til demoen startes på nytt." if demo else f"{start} {hvor}."


# --- Stegene ---------------------------------------------------------------


def _steg(nr: int, side: str, tittel: str, **resten) -> dict:
    """Et steg. anker er elementene den store ringen tar med (CSS-velgere,
    tom liste: ingen ring), ringer de små ringene, kolonnerader hvor mange
    rader under en kolonneoverskrift ringen tar med, og handling det steget
    gjør på siden. adresse er siden steget står på, når den ikke er sidens
    egen."""
    return {
        "nr": nr,
        "side": side,
        "tittel": tittel,
        "anker": resten.get("anker", []),
        "ringer": resten.get("ringer", []),
        "kolonne": resten.get("kolonne", ""),
        "kolonnerader": resten.get("kolonnerader", 0),
        "handling": resten.get("handling", ""),
        "adresse": resten.get("adresse", ""),
        # Story 8.38 (AK46): elementer som skal stå synlige over ringen når
        # siden rulles, uten egen ring.
        "over": resten.get("over", []),
        # Story 8.39 (spørsmål 20): "oeverst" når boksen står øverst i
        # vinduet; ellers står den nede, som i de andre stegene.
        # Story 8.42 (spørsmål 27): «smal» gir en smalere boks i steget, så
        # den står til høyre for det ringede på en bred skjerm (stil.css).
        # Funnet i testen av main 14.12 (svaret kl. 18:35, AK38 fra 8.44):
        # «grafen» er den smale boksen nede til høyre fra 640 px, og boksen
        # øverst under 640 px.
        "boks": resten.get("boks", ""),
        # Story 8.48: delen (1 eller 2, og 0 i den gamle rekkefølgen), om
        # steget er valgsteget, og fra for aksjesiden åpnet fra Min liste.
        "del": 0,
        "valg": False,
        "fra": "",
        "html": "",
    }


def _innhold(
    nr: int,
    p: Parametre,
    demo: bool,
    eksempel: Eksempel | None,
    i_aar: int,
    aksjer_fra_start: int,
    har_stjerne: bool = False,
    full: bool = False,
    bytte: bool = False,
    ki_tjeneste: str = "",
    neste: int | None = None,
) -> Markup:
    """Teksten i steg nr, ordrett fra delene, med verdiene fra appen. neste
    er nummeret på steget etter i rekkefølgen (story 8.48), så en tekst som
    viser til neste steg, bare står når det stemmer."""
    terskel_til = [tall(n, "heltall") for n in range(p.terskel, ANTALL_SJEKKER + 1)]
    to_eller_tre = " eller ".join(terskel_til) + f" av {ANTALL_SJEKKER}"
    grense_sterk = tall(GRENSE_STERK, "grense")
    kl = grensen_som_tekst()
    v = eksempel.vurdering if eksempel else None
    r = eksempel.retning if eksempel else UKJENT_RETNING
    navn = eksempel.navn if eksempel else ""

    if nr == VALGSTEGET:
        # Story 8.48: valgsteget, ordrett fra instruksjonen. Knappene lager
        # skriptet («Utforsk selv», «Tilbake» og «Fortsett til del 2»).
        return Markup("").join(
            [
                avsnitt(
                    "Vil du utforske appen selv, eller fortsette til del 2, «Slik bruker du resten av appen»? Den "
                    "forteller om sortering, dagen med ord fra KI, hovedindeksen, notatene, Min liste, hele "
                    "Børsometeret og innstillingene."
                ),
                graatt("Omvisningen finner du igjen under «Omvisning» øverst."),
            ]
        )
    if nr == 1:
        # Gruppens svar 14.12 kl. 12:50 (rådet anbefalte det): setningen om
        # OSE og Signal øverst, spørsmålene under navnet på kortene, og ingen
        # eksempelrader. Fotnoten er kort og uten tall for kall.
        graa = "Kursene kommer fra EODHD, en tjeneste for børsdata. Du velger blant aksjene på Oslo Børs. KI kan forklare signalet med ord."
        if demo:
            graa += " Demo med oppdiktede selskaper."
        return Markup("").join(
            [
                avsnitt(
                    "OSE står for Oslo Stock Exchange, mens Signal viser til de tre faktorene vi undersøker for "
                    "hver aksje."
                ),
                kortene(
                    kort(brikke("T", 1), "Hvilken retning har aksjen beveget seg over tid?", "Trend"),
                    kort(brikke("B", 1), "Har aksjekursen endret seg merkbart?", "Bevegelse"),
                    kort(brikke("I", 1), "Handles det flere aksjer enn vanlig?", "Interesse"),
                ),
                avsnitt(
                    "En kursendring alene forteller ikke hele historien. Ved å se de tre faktorene i sammenheng "
                    "får vi et bedre bilde av utviklingen."
                ),
                avsnitt("Signalet sier hva som har skjedd – ikke hva du bør kjøpe eller selge."),
                graatt(graa),
            ]
        )
    if nr == 2 and v is not None and eksempel is not None:
        linjer = [
            rad(brikke("T", v.trend), trendlinje(v, p)),
            rad(brikke("B", v.bevegelse), bevegelseslinje(v)),
            rad(brikke("I", v.interesse), interesselinje(v, p)),
        ]
        slutt = "Signalet sier hva som skjedde, ikke hva du bør gjøre."
        if v.styrke >= p.terskel:
            slutt = (
                "Derfor skiller den seg ut: når flere sjekker slår ut samme dag, har noe endret seg mer enn "
                "vanlig for akkurat denne aksjen. " + slutt
            )
        return Markup("").join(
            [
                # Gruppens svar 14.12 kl. 12:50: steget begynner med poengene.
                avsnitt(
                    f"Hver faktor som gir utslag, gir ett poeng. Den samlede signalstyrken går fra 0 til "
                    f"{tall(ANTALL_SJEKKER, 'heltall')}."
                ),
                avsnitt(
                    # Story 8.38 (R2): dagen eksempelet er fra, som kan være en annen dag.
                    Markup("Et eksempel fra {}: {} fikk {} {}.").format(
                        _dagen(eksempel.dag, i_aar), navn, styrkepille(v.styrke, p), retningspille(r)
                    )
                ),
                rader(*linjer),
                avsnitt(Markup("{} {}").format(styrkesetning(v), retningssetning(v, r))),
                avsnitt(slutt),
                avsnitt(
                    "Slik forklarer du hvilken som helst aksje: se hvor mange av de tre som slo ut, og hvilken "
                    "vei de peker."
                ),
                # Story 8.48 (steg 3 i instruksjonen): ingen oppfordring om å
                # trykke. Setningen står bare når steg 6 er neste.
                *([graatt(f"Neste steg viser hvor du går inn på aksjesiden for {navn}.")] if neste == 6 else []),
            ]
        )
    if nr == 3:
        return Markup("").join(
            [
                # Story 8.48 (steg 3 i instruksjonen): «Når omvisningen er
                # ferdig, kan du trykke på …», og lukkingen uten oppfordring.
                avsnitt(
                    Markup(
                        "Når omvisningen er ferdig, kan du trykke på "
                        '<span class="hjelpeknapp omvisning-sp">?</span> ved en overskrift for å få en '
                        "forklaring. Her er hjelpen for Signalstyrke "
                        'åpnet<span class="bare-bred"> til venstre</span>.'
                    )
                ),
                avsnitt(
                    Markup("Den lukkes med {} igjen, eller med {}.").format(
                        Markup('<span class="hjelpeknapp omvisning-sp">?</span>'),
                        klon(
                            ".hjelpevindu button.lukk",
                            reserve="button.lukk|Lukk",
                        ),
                    )
                ),
                graatt("Kan slås av under Innstillinger."),
            ]
        )
    if nr == 4:
        return Markup("").join(
            [
                rader(
                    # Story 8.38 (R3): uten vurdering heter overskriften «Markedsoversikt».
                    rad(
                        merke("Overskriften"),
                        f"hvor mange av aksjene som skilte seg ut siste børsdag, med {to_eller_tre}",
                        krever="h1.overskrift mark",
                    ),
                    rad(styrkepille(ANTALL_SJEKKER, p), "disse slo ut på alle tre sjekkene", krever="p.alle-sjekkene"),
                ),
                # Story 8.38 (R4): linja står bare når den står på siden.
                avsnitt_som_krever(
                    "Mangler noen aksjer tall, står det under overskriften hvorfor.", ".tallforklaring", graa=True
                ),
            ]
        )
    if nr == 5:
        return Markup("").join(
            [
                rader(
                    rad(
                        Markup('<span class="omvisning-strek"></span>{}').format(merke("Skilte seg ut")),
                        # Story 8.38 (R5): øverst bare i standard rekkefølge.
                        f"{to_eller_tre} står øverst i standard rekkefølge, med gul strek til venstre",
                        krever="#aksjene tr.utslag",
                    ),
                    # Story 8.38 (AK41): stjernene og valgene er kopier fra siden.
                    rad(
                        klon("#aksjene button.stjerneknapp.merket"),
                        "gul stjerne: aksjen er i Min liste",
                        krever="#aksjene button.stjerneknapp.merket",
                    ),
                    rad(
                        klon("#aksjene button.stjerneknapp:not(.merket)"),
                        # Story 8.48: uten oppfordring om å trykke.
                        "tom stjerne: ikke i Min liste. Et trykk legger den til",
                    ),
                    rad(klon("nav.visvalg a.visknapp:nth-of-type(1)"), "alle aksjene appen følger"),
                    rad(
                        klon("nav.visvalg a.visknapp:nth-of-type(2)"),
                        "bare dem med gul stjerne. Tallet på knappen er hvor mange",
                    ),
                ),
                graatt("Stjernen endrer ikke hvilke aksjer appen henter. Det velger du under «Dine egne aksjer»."),
            ]
        )
    if nr == 6:
        return Markup("").join(
            [
                # Story 8.38 (AK27): rutene vises ikke på oversikten, så raden om dem er tatt ut.
                rader(rad(merke("Navn", "omvisning-navn"), "navnene med strek i tabellene")),
                # Story 8.48 (steg 3 i instruksjonen): mønsteret «Når omvisningen er ferdig, …».
                avsnitt(
                    "Når omvisningen er ferdig, kan du trykke på et selskap for å gå rett til aksjesiden. Det virker "
                    "overalt der et selskap står."
                ),
            ]
        )
    if nr == 7:
        return Markup("").join(
            [
                kortene(
                    kort(brikke("T", 1), "Slo ut, +1"),
                    kort(brikke("T", -1), "Slo ut, -1"),
                    kort(brikke("I", 0), "Slo ikke ut"),
                ),
                rader(
                    # Story 8.38 (AK28): tre rader med merkene fra tabellen, som hjelpen for
                    # Signalstyrke. «alle tre» bare rett etter merket (spørsmål 3).
                    rad(styrkepille(ANTALL_SJEKKER, p), "alle tre slo ut"),
                    rad(styrkepille(2, p), "to slo ut"),
                    rad(styrkepille(1, p), "én slo ut"),
                    rad(retningspille(RETNINGSVISNING[POSITIV]), "alle som slo ut, ga +1"),
                    rad(retningspille(RETNINGSVISNING[NEGATIV]), "alle som slo ut, ga -1"),
                    rad(retningspille(RETNINGSVISNING[BLANDET]), "noen ga +1 og noen -1"),
                    rad(retningspille(RETNINGSVISNING[INGEN]), "ingen slo ut"),
                ),
                graatt(
                    f"De tre teller like mye. Forklaringen står alltid i boksen «{SLIK_LESER}» på oversikten. Bruk "
                    "signalet til å velge hvilke aksjer du vil se nærmere på: les aksjesiden og selskapets egne "
                    "sider, og gjør din egen vurdering."
                ),
            ]
        )
    if nr == 8:
        return Markup("").join(
            [
                # Story 8.48: uten oppfordring om å trykke.
                avsnitt(
                    "Når omvisningen er ferdig, kan du trykke på en overskrift for å sortere. Her er tabellen "
                    "sortert på Endring."
                ),
                rader(
                    rad(merke("Selskap", "omvisning-kolonnenavn"), "A til Å"),
                    rad(merke("Sluttkurs", "omvisning-kolonnenavn"), "høyest kurs øverst"),
                    rad(merke("Endring", "omvisning-kolonnenavn"), "størst oppgang øverst"),
                    rad(merke("Signalstyrke", "omvisning-kolonnenavn"), f"{ANTALL_SJEKKER} av {ANTALL_SJEKKER} øverst"),
                    rad(merke("Retning", "omvisning-kolonnenavn"), "Positiv øverst"),
                ),
                graatt(
                    "To trykk gir motsatt vei. «Standard rekkefølge» tar deg tilbake: de som skilte seg ut, øverst."
                ),
            ]
        )
    if nr == 9:
        return Markup("").join(
            [
                # Story 8.38 (R7): bare når dagen har en KI-tekst på siden.
                avsnitt_som_krever(
                    "Kort om dagen: børsen, aksjene som skilte seg ut, og bransjene.",
                    "#boersdagen-kort-fortalt .ki-tekst",
                ),
                rader(
                    rad(
                        merke("Laget av KI", "merke-ki"),
                        "skrevet av en språkmodell",
                        krever="#boersdagen-kort-fortalt .merke-ki:not(.for-haand)",
                    ),
                    # Story 8.38 (AK41): bryteren fra siden, gul når den er på.
                    rad(klon("#boersdagen-kort-fortalt form.dagsbryter"), "av og på her, eller under Innstillinger"),
                ),
                graatt("Hvordan KI holdes i sjakk, ser du på aksjesiden."),
            ]
        )
    if nr == 10:
        return Markup("").join(
            [
                # Story 8.38 (AK30, del 3 og tillegget kl. 19:42): merket er navnet
                # knappen har den dagen, lest fra siden.
                kortene(
                    # Svaret på S9: knappene er kopier fra periodevalget på siden.
                    kort(klon(".periodevalg li:first-child a", omslag=PERIODEVALG), "Siste børsdag"),
                    kort(
                        Markup("{} {}").format(
                            klon(".periodevalg li:nth-child(2) a", omslag=PERIODEVALG),
                            klon(".periodevalg li:nth-child(3) a", omslag=PERIODEVALG),
                        ),
                        "Endringen over en periode",
                    ),
                    kort(klon(".periodevalg li.datoen", omslag="nav.periodevalg>ul"), "Bla, eller velg en dag"),
                ),
                avsnitt("Alt på siden følger valget."),
                graatt(
                    "«I år» er fra 1. januar, «1 år» de siste 12 månedene. Gratiskontoen hos EODHD gir kurser ett "
                    "år tilbake."
                ),
            ]
        )
    if nr == 11:
        return Markup("").join(
            [
                rader(
                    rad(
                        Markup(
                            '<span class="omvisning-soeyle sterk opp"></span><span class="omvisning-soeyle sterk ned"></span>'
                        ),
                        f"mørk søyle: {grense_sterk} eller mer, opp eller ned",
                    ),
                    rad(Markup('<span class="omvisning-soeyle lys opp"></span>'), f"lys søyle: under {grense_sterk}"),
                    rad(Markup('<span class="omvisning-stiplet"></span>'), "hovedindeksen"),
                    rad(Markup('<span class="omvisning-nullstrek"></span>'), f"{tall(0, 'grense')}, ingen endring"),
                    rad(
                        merke(eksempel.symbol if eksempel else "", "etikett omvisning-etikett"),
                        # Story 8.48 (steg 3 i instruksjonen): mønsteret, med liten forbokstav som radene.
                        "når omvisningen er ferdig, kan du trykke på merket over en søyle for å gå rett til aksjen",
                        krever=f'.etiketter a.etikett[aria-label$="({eksempel.symbol if eksempel else ""})"]',
                    ),
                ),
                avsnitt(
                    "Gapet mellom 0-streken og den stiplede linja er hvor mye indeksen endret seg. En søyle som går "
                    "lenger opp enn den stiplede linja, gjorde det bedre enn indeksen. Tallet under indeksen sier "
                    "hvor mange som gjorde det."
                ),
                # Story 8.38 (R8): grå når indeksen sto stille (designregler, 2.9b).
                graatt("Linja er rød når indeksen falt, grønn når den steg, og grå når den sto stille."),
            ]
        )
    if nr == 12:
        # Story 8.38 (AK40, tillegget kl. 19:42, og AK43, tillegg 2): visuelt som
        # steg 10. Statusene i rekkefølgen appen setter dem (app.py, _egne.html),
        # «valgt, ikke hentet ennå» (spørsmål 31) og «Hentet» i grått, fordi appen
        # ikke har en farge for ferdig (spørsmål 30).
        pil = Markup('<span class="omvisning-pil" aria-hidden="true">→</span>')
        return Markup("").join(
            [
                rader(
                    rad(egenmerke(), "du har lagt den til selv"),
                    # Svaret på S7 (ECH9, 10.12 kl. 00:05): merket står også på en
                    # egen aksje som ikke er målt ennå (spørsmål 40). Rådets tekst rettet.
                    # Gruppens svar 10.12 kl. 11:40 på spørsmål 46 (BL11) og kl. 15:36:
                    # forklaringen er den samme som ved merket på «Følg en aksje».
                    rad(
                        utenformerke(),
                        "handles lite, eller er ikke målt ennå. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.",
                        krever=".utenformerke",
                    ),
                ),
                avsnitt(
                    Markup("Legg til aksjer appen skal hente, opptil {} i alt. De får merket {}.").format(
                        TAK, egenmerke()
                    )
                ),
                kortene(
                    # Gjennomgangen av 8.38 (ECH10): med full liste har siden ingen
                    # «+ Følg en aksje», så kortet faller bort.
                    kort(klon("#dine-egne-aksjer a.knapp.hoved"), "Legg til", krever="#dine-egne-aksjer a.knapp.hoved"),
                    # Svaret på S9: «Fjern» og «Angre» fra lista, eller knappen fra
                    # appen når lista ikke har en slik rad.
                    kort(
                        klon(
                            '#dine-egne-aksjer form[action="/fjern"] button.knapp.liten',
                            omslag="span.egnetabell",
                            reserve="button.knapp.liten|Fjern",
                        ),
                        "Ta ut",
                    ),
                    kort(
                        klon(
                            '#dine-egne-aksjer form[action="/angre"] button.knapp.liten',
                            omslag="span.egnetabell",
                            reserve="button.knapp.liten|Angre",
                        ),
                        f"Før {kl}",
                    ),
                ),
                avsnitt(f"Statusen følger hentingen {kl}:"),
                Markup('<ol class="omvisning-statusrekke">{}{}{}</ol>').format(
                    Markup("<li>{} valgt, ikke hentet ennå</li>").format(
                        merke("Venter på henting", "omvisning-status")
                    ),
                    Markup("<li>{}{} kursene kommer</li>").format(pil, merke("Tatt inn", "omvisning-status")),
                    Markup("<li>{}{} står i tabellen</li>").format(pil, merke("Hentet", "omvisning-status hentet")),
                ),
                rader(rad(merke("Fjernes ved hentingen", "omvisning-status"), f"tas ut etter {kl}")),
                graatt(f"Taket er {TAK}. Stjernen ★ velger bare hva som står i Min liste."),
            ]
        )
    if nr == 13 and v is not None:
        return Markup("").join(
            [
                avsnitt("Det samme du så i steg 2, nå på aksjens egen side:"),
                rader(
                    rad(styrkepille(v.styrke, p), _styrkeord(v)),
                    rad(retningspille(r), _retningsord(v)),
                    rad(brikkene(*_sjekkene(v)), "de tre sjekkene, én for hver"),
                ),
                avsnitt("Neste steg viser tallene bak hver sjekk."),
                graatt("Nøkkeltallene øverst: sluttkurs, endring, signalstyrke og retning for dagen."),
            ]
        )
    if nr == 14 and v is not None and eksempel is not None:
        linjer = [
            rad(brikke("T", v.trend), trendlinje(v, p, kort_form=True)),
            rad(brikke("B", v.bevegelse), bevegelseslinje(v, kort_form=True)),
        ]
        interesse = interesselinje(v, p, kort_form=True)
        if interesse:
            linjer.append(rad(brikke("I", v.interesse), interesse))
        return Markup("").join(
            [
                avsnitt(
                    f"Her er tallene bak eksempelet fra steg 2. Hvert kort sammenligner {_dagen(eksempel.dag, i_aar)} "
                    f"med det vanlige for {navn}:"
                ),
                rader(*linjer),
                summen(v, r, p),
                avsnitt(IKKE_KJOEP_ELLER_SALG),
                graatt(
                    "Det grå feltet er det vanlige. Prikken med ring er dagen: havner den utenfor, slår sjekken ut."
                ),
            ]
        )
    if nr == 15:
        # Story 8.39 (steg 4 kl. 19:10, gruppens svar 10.12 kl. 20:00): én rad
        # per merke i kursgrafen, tegnet med klassene fra grafen (grafmerke).
        # Spørsmål 21 (svaret 11.12 kl. 14:25): linjene her, merkene på
        # kurslinja i steg 16.
        # Gjennomgangen 11.12 (ECH5): radene for T, B, I og den mørke streken
        # har krever, som raden for justeringsdagen, så steget ikke forklarer
        # en linje grafen ikke har (kort serie eller median 0).
        vindu = tall(p.ma_vindu, "heltall")
        dager = tall(p.volum_vindu, "heltall")
        return rader(
            rad(grafmerke("kurs"), "kursen"),
            rad(grafmerke("indeks"), "hovedindeksen"),
            rad(
                Markup("{} {}").format(brikke("T", None), grafmerke("snitt")),
                f"Trend: snittet de siste {vindu} børsdagene. Kursen langt over eller under gir utslag",
                krever="svg.graf polyline.ma50linje",
            ),
            rad(
                Markup("{} {}").format(brikke("B", None), grafmerke("baand")),
                "Bevegelse: lyst bånd, vanlig sving. Kursen utenfor båndet gir utslag",
                krever="svg.graf polygon.baand",
            ),
            rad(
                Markup("{} {}").format(brikke("I", None), grafmerke("grense")),
                "Interesse: gul strek i volumet. Søyle over streken gir utslag",
                krever="svg.graf polyline.grensestrek",
            ),
            rad(
                grafmerke("median"),
                f"Mørk strek: vanlig volum de {dager} børsdagene før",
                krever="svg.graf polyline.medianstrek",
            ),
        )
    if nr == 16:
        # Story 8.39 (spørsmål 21, svaret 11.12 kl. 14:25): merkene på
        # kurslinja i et eget steg, med den grå linja om musa. Raden for
        # justeringsdagen står bare når grafen har en strek (spørsmål 2), og
        # ordet «utbytte» står ikke (spørsmål 1, FR-407). ECH6: tallene går
        # gjennom tall(), og «3 av 3» står alene når terskelen er 3.
        alle = f"{tall(ANTALL_SJEKKER, 'heltall')} av {tall(ANTALL_SJEKKER, 'heltall')}"
        utslag = alle if p.terskel >= ANTALL_SJEKKER else f"{tall(p.terskel, 'heltall')} eller {alle}"
        return Markup("").join(
            [
                rader(
                    rad(
                        grafmerke("positiv"),
                        f"positiv: en dag som skilte seg ut, {utslag}",
                    ),
                    rad(grafmerke("negativ"), "negativ"),
                    rad(grafmerke("blandet"), "blandet"),
                    rad(grafmerke("alle"), f"{alle}: alle tre slo ut"),
                    rad(
                        grafmerke("justeringsdag"),
                        "justeringsdag: kursen er justert den dagen",
                        krever="svg.graf line.justeringsdag",
                    ),
                ),
                # Spørsmål 9: setningen om prikkene er borte, og setningen om
                # musa (svaret på G7) står.
                graatt("Før musa over grafen for å se tallene hver dag."),
            ]
        )
    if nr == 17:
        # Story 8.38 (spørsmål 12): det grå følger tjenesten bak teksten på siden.
        if demo:
            modellen = "I demoen er tekstene laget på forhånd."
        elif ki_tjeneste == LOKAL:
            modellen = "Modellen kjører lokalt på maskinen."
        elif ki_tjeneste in TJENESTENE:
            modellen = f"Modellen kjører hos {TJENESTENE[ki_tjeneste]}, med nøkkelen din."
        else:
            modellen = ""
        return Markup("").join(
            [
                rader(
                    rad(merke("Uten KI"), "øverst: appen selv, etter reglene. Står alltid."),
                    # Story 8.38 (R10): bare når siden viser en tekst laget av KI.
                    rad(
                        Markup("{} {}").format(merke("Med KI"), merke("Laget av KI", "merke-ki")),
                        "under: en språkmodell forklarer de tre sjekkene med vanlige ord",
                        krever=".ki .merke-ki:not(.for-haand)",
                    ),
                ),
                avsnitt("Slik holdes KI i sjakk:"),
                rader(
                    rad(merke("1", "omvisning-tall"), "den får bare appens tall for aksjen og dagen"),
                    rad(merke("2", "omvisning-tall"), "hvert tall sjekkes, og er merket med prikket strek"),
                    rad(
                        merke("3", "omvisning-tall"),
                        "stemmer et tall ikke, eller står det «kjøp» eller «selg», vises ikke teksten",
                    ),
                    # Story 8.38 (AK41): bryteren fra siden.
                    rad(
                        klon("#ki-teksten form.ki-bryter"),
                        "slå KI av og på her eller under Innstillinger. Signalet blir det samme.",
                    ),
                ),
                *([graatt(modellen)] if modellen else []),
            ]
        )
    if nr == 18:
        return Markup("").join(
            [
                rader(
                    rad(
                        klon("#signalet-dag-for-dag li.dag:not(.tom):not(.utenfor):not(.ettertid):has(.retningspille)"),
                        # Story 8.48: uten oppfordring om å trykke.
                        "hver børsdag: retningen, de tre merkene og signalstyrken. Et trykk på en dag viser hele siden "
                        "den dagen.",
                        krever="#signalet-dag-for-dag li.dag:not(.tom):not(.utenfor):not(.ettertid):has(.retningspille)",
                    ),
                    rad(
                        klon("#signalet-dag-for-dag li.dag.ettertid"),
                        "regnet ut fra kursene etterpå, ikke samme kveld. Signalstyrken er med, KI-teksten ikke.",
                        krever="#signalet-dag-for-dag li.dag.ettertid",
                    ),
                    # Story 8.38 (R12): bare når aksjen er vurdert.
                    rad(
                        merke("Øverst"),
                        f"hvor mange ganger aksjen har hatt {ANTALL_SJEKKER} av {ANTALL_SJEKKER}",
                        krever="#signalet-dag-for-dag p.alle-sjekkene-aaret .pille",
                    ),
                    rad(merke("Uka"), "til høyre: hvor mange dager den uka skilte seg ut"),
                    # Story 8.38 (AK45, R13): merket er teksten på siden, som
                    # «Desember samlet», og raden faller bort uten vurderte dager.
                    rad(
                        merke(fra_siden("#signalet-dag-for-dag p.maanedssum strong")),
                        "nederst: dagene som skilte seg ut, og hvor ofte hver sjekk slo ut",
                        krever="#signalet-dag-for-dag p.maanedssum:not(.uten-vurdering)",
                    ),
                ),
                graatt(
                    f"Gul strek: {ANTALL_SJEKKER} av {ANTALL_SJEKKER} den dagen. KI skriver bare samme kveld, aldri i ettertid, så den "
                    "ikke finner på noe selv."
                ),
            ]
        )
    if nr == 19:
        if demo:
            graa = (
                "I demoen åpnes en oppdiktet side i samme vindu. I den ekte versjonen står ↗, og selskapets egen "
                "side åpnes i et nytt vindu. Appen henter ingenting derfra."
            )
            lenke = klon(".investorboble a", omslag="p.investorboble")
        else:
            graa = "↗ betyr at selskapets egen side åpnes i et nytt vindu. Appen henter ingenting derfra."
            lenke = klon(".investorboble a", omslag="p.investorboble")
        return Markup("").join(
            [
                avsnitt(
                    "Signalet bygger bare på kurs og volum. Nyheter, rapporter og planer finner du hos selskapet selv."
                ),
                # Svaret på S9: lenken er en kopi fra siden, i linja med teksten, så
                # boksen ikke blir høyere enn plassen under ringen (steg 19).
                Markup('<p class="omvisning-avsnitt omvisning-lenkelinje">{} {}</p>').format(
                    lenke, "selskapets egne sider med årsrapporter, kvartalstall og presentasjoner"
                ),
                graatt(graa),
            ]
        )
    if nr == 20:
        return Markup("").join(
            [
                avsnitt("Slik kan en investorside se ut. Denne er oppdiktet."),
                graatt("Neste tar deg tilbake til aksjesiden."),
            ]
        )
    if nr == 21:
        notatkort = Markup("")
        if eksempel is not None and v is not None:
            notatkort = Markup(
                '<div class="omvisning-notatkort"><p class="notatlinje">{} {} {}</p>'
                '<p class="notattekst">{}</p>'
                '<p><span class="etterpaa-tittel">Etterpå</span> Ingen børsdager med kurs etter notatdagen '
                "ennå.</p>"
                '<p><span class="etterpaa-tittel">Signalet nå:</span> {} {}</p></div>'
            ).format(
                _dagen(eksempel.dag, i_aar),
                retningspille(r),
                styrkepille(v.styrke, p),
                EKSEMPELNOTATET,
                retningspille(r),
                styrkepille(v.styrke, p),
            )
        return Markup("").join(
            [
                avsnitt("Kom tilbake senere, så ser du hva som skjedde etterpå."),
                notatkort,
                rader(
                    # Svaret på S9: kopier av knappene ved notatene.
                    rad(
                        klon(".notatknapper button:not([name])", omslag="span.notatknapper"),
                        "lagrer teksten med dato og signal for dagen siden viser",
                    ),
                    *(
                        []
                        if har_stjerne
                        else [
                            rad(
                                klon('.notatknapper button[name="foelg"]', omslag="span.notatknapper"),
                                "lagrer og setter stjerne i Min liste",
                            )
                        ]
                    ),
                    rad(
                        klon(
                            "form.legg-til button",
                            omslag="span.notatknapper",
                            reserve="button|Legg til",
                        ),
                        "ny linje med dato i samme kort",
                    ),
                ),
                # Story 8.38 (R15): demobasen lages på nytt ved hver start.
                graatt(f"Ett kort per aksje. Slett fjerner hele kortet. {_lagres('Notatene lagres bare', demo)}"),
            ]
        )
    if nr == 22:
        # Story 8.48: uten oppfordring om å trykke. Gjennomgangen av 8.48
        # (L6): i del 2 står steget på aksjesiden åpnet fra Min liste.
        return avsnitt(
            "Øverst står siden du kom fra, for eksempel ‹ Min liste, ‹ Markedsoversikt eller ‹ Børsometer. Når "
            "omvisningen er ferdig, kan du trykke der for å gå tilbake."
        )
    if nr == 23:
        return Markup("").join(
            [
                # Story 8.39 (spørsmål 7, gruppens svar 10.12 kl. 20:00):
                # overskriften sier det nå (svaret 07.12 kl. 00:50), og snittet
                # står over hver bransje, som etter svaret på G16.
                # Gjennomgangen 11.12 (T6, gruppens svar kl. 12:15): setningen
                # om overskriften står bare når overskriften er en setning
                # (h1.overskrift.setning), ikke når den er «Børsometer». Ordene
                # er de samme.
                avsnitt("Hele lista på ett blikk."),
                avsnitt_som_krever(
                    "Overskriften sier hvilke bransjer som steg og falt mest.", "main h1.overskrift.setning"
                ),
                avsnitt("Snittet for hver bransje står over den."),
                rader(
                    rad(
                        Markup('<span class="omvisning-rute"></span><span class="omvisning-rute ned"></span>'),
                        "under: én rute per aksje, samlet etter bransje",
                    ),
                    rad(
                        Markup('<span class="omvisning-stiplet"></span>'), "Mål mot børsen: slo aksjene hovedindeksen?"
                    ),
                    rad(
                        Markup('<span class="omvisning-ramme moerk"></span><span class="omvisning-ramme gul"></span>'),
                        # Story 8.48: i to deler står steg 24 i del 1, så steg 23
                        # viser bare til kartet når steg 24 er neste.
                        "Slik leser du børsometeret: fargene, rammene og størrelsen."
                        + (" Neste steg viser dem på kartet." if neste == 24 else ""),
                    ),
                ),
            ]
        )
    if nr == 24:
        # Story 8.38 (AK47, tillegg 2, spørsmål 33): små ruter med klassene fra
        # børsometeret, fem fargetrinn med grensene fra boersometer.py, tre
        # størrelser og rammene. Mørk ramme er ANTALL_SJEKKER - 1, som
        # boersometer.ramme() (R17).
        # Desimalene som i skalaen i «Slik leser du børsometeret» (skalagrenser).
        lys = tall(GRENSE_LYS, "grense", desimaler=_noeyaktig(GRENSE_LYS))

        def ledd(klasser: str, tekst: str | Markup) -> Markup:
            # Gjennomgangen av 8.38 (BL6): styrken ved rammene som pille, som i
            # hjelpen for børsometeret; teksten ellers i et vanlig spenn.
            if not isinstance(tekst, Markup):
                tekst = Markup("<span>{}</span>").format(tekst)
            return Markup('<span class="omvisning-ruteledd">{}{}</span>').format(smaa_ruter(klasser), tekst)

        fargene = (
            ("trinn-opp", f"opp {grense_sterk} +"),
            ("trinn-lys-opp", f"opp {lys} +"),
            ("trinn-noeytral", f"under ±{lys}"),
            ("trinn-lys-ned", f"ned {lys} +"),
            ("trinn-ned", f"ned {grense_sterk} +"),
        )
        return Markup("").join(
            [
                kortene(
                    kort(
                        Markup('<span class="omvisning-ruteskala">{}</span>').format(
                            Markup("").join(ledd(k, t) for k, t in fargene)
                        ),
                        "",
                        "Fargen",
                    ),
                    kort(
                        Markup('<span class="omvisning-ruteskala storrelser">{}</span>').format(
                            smaa_ruter("trinn-noeytral liten", "trinn-noeytral middels", "trinn-noeytral stor")
                        ),
                        "mer handel enn vanlig gir større rute",
                        "Størrelsen",
                    ),
                    kort(
                        Markup('<span class="omvisning-ruteskala">{}{}</span>').format(
                            ledd("trinn-noeytral ramme-moerk", styrkepille(ANTALL_SJEKKER - 1, p)),
                            ledd("trinn-noeytral ramme-gul", styrkepille(ANTALL_SJEKKER, p)),
                        ),
                        "",
                        "Rammen",
                    ),
                ),
                graatt("For en periode er alle like store."),
                graatt(
                    Markup(
                        "Når omvisningen er ferdig, kan du trykke på en rute, for eksempel "
                        '<span class="omvisning-symbol" data-symbol></span>, for å gå rett til aksjesiden.'
                    )
                ),
            ]
        )
    if nr == 25:
        return Markup("").join(
            [
                avsnitt("Tallene bak kartet, samlet etter bransje."),
                rader(
                    rad(
                        merke(
                            fra_siden("table.boersometertabell tbody td.tall:nth-child(3):has(.volumord)"),
                            "omvisning-ord",
                        ),
                        f"volum mot vanlig: lavt, vanlig eller høyt. {tall(1, 'forhold')} er som vanlig, over "
                        f"{tall(p.volumfaktor, 'faktor')} kan Interesse slå ut",
                        krever="table.boersometertabell tbody td.tall:nth-child(3):has(.volumord)",
                    ),
                    rad(Markup('<span class="omvisning-strek"></span>'), "gul strek: aksjen skilte seg ut"),
                    # Spørsmål 11: merket som appen viser når tabellen er åpen.
                    rad(
                        klon("details.tallene > summary", omslag="details.tallene[open]"),
                        "et nytt trykk lukker tabellen",
                    ),
                ),
            ]
        )
    if nr == 26:
        # Story 8.38 (AK48, tillegg 2): valgene og stjernene er kopier fra siden.
        return Markup("").join(
            [
                rader(
                    rad(klon("nav.visvalg a.visknapp:nth-of-type(1)"), "alle aksjene appen følger"),
                    rad(klon("nav.visvalg a.visknapp:nth-of-type(2)"), "bare aksjene med gul stjerne ★"),
                    rad(
                        klon("#aksjene button.stjerneknapp.merket"),
                        "i Min liste: et trykk tar den ut",
                        krever="#aksjene button.stjerneknapp.merket",
                    ),
                    rad(
                        klon("#aksjene button.stjerneknapp:not(.merket)"),
                        "ikke i Min liste: et trykk tar den inn",
                        krever="#aksjene button.stjerneknapp:not(.merket)",
                    ),
                ),
                # Story 8.38 (R18): demobasen lages på nytt ved hver start.
                graatt(_lagres("Min liste lagres", demo)),
            ]
        )
    if nr == 27:
        return Markup("").join(
            [
                avsnitt("Alle notatene dine samlet, uansett hvor du er i appen."),
                rader(
                    # Story 8.38 (AK41): knappen fra stripa, med ikonet.
                    rad(klon("#notatknapp"), "åpner og lukker panelet", bare_bred=True),
                    rad(
                        klon("#notatpanel button.panelflytt"),
                        "flytter panelet til den andre siden",
                        krever="#notatpanel:not([hidden])",
                    ),
                    rad(
                        klon('header.stripe a.sideknapp[href="/innstillinger"]'),
                        "slå av notatene helt, så forsvinner knappen",
                    ),
                ),
            ]
        )
    if nr == 28:
        siste = (
            "I demoen kan du velge blant noen få oppdiktede selskaper."
            if demo
            else "Du kan velge blant nesten alle aksjene på Oslo Børs."
        )
        deler = [
            rader(
                rad(merke("Søk"), "navn eller ticker"),
                rad(
                    Markup("{} {}").format(
                        klon(".bransjefilter label.valgbrikke:not(.tom)"),
                        klon(".omsetningsfilter label.valgbrikke:nth-of-type(2)"),
                    ),
                    "filtrer på bransje og omsetning",
                ),
                rad(klon(".sorteringen label.valgbrikke:has(input:checked)"), "sorter lista"),
                # Story 8.38 (AK49, spørsmål 35): «Over 32 MNOK» tegnet valgt, og
                # teksten stemmer uansett hva som er valgt.
                rad(
                    klon(".omsetningsfilter label.valgbrikke:nth-of-type(2)", "valgt"),
                    # Gjennomgangen av 8.38 (BL5, ECH11): «Alle» uten avkrysningen
                    # fra siden, så bare «Over 32 MNOK» ser valgt ut, og raden står
                    # ikke når «Over 32 MNOK» er tom.
                    Markup(
                        "viser bare aksjene grensene i sjekkene er satt for. {} viser alle, og alle kan følges."
                    ).format(klon(".omsetningsfilter label.valgbrikke:nth-of-type(1)", uten_valg=True)),
                    krever=".omsetningsfilter label.valgbrikke:nth-of-type(2):not(.tom)",
                ),
            ),
        ]
        # Svaret 09.12 kl. 11:12 på R6: med full liste står teksten ved raden
        # «Lista er full» i steg 29, ikke også her.
        deler.append(
            graatt(f"Høyst {TAK} i alt, fordi gratisversjonen av kursdataene gir {KVOTE} kall om dagen. {siste}")
        )
        return Markup("").join(deler)
    if nr == 29:
        # Story 8.38 (AK50, tillegg 2, spørsmål 34): første linje og tre
        # grupper. «mest omsatt først» bare når den sorteringen er valgt (R20).
        venter = "demoen henter ikke, så den blir stående" if demo else "med fra neste henting"
        foerste = (
            "Alle demoselskapene i lista kan følges, også de som handles lite."
            if demo
            else "Alle aksjene i lista kan følges, også de som handles lite."
        )
        if full:
            hoeyre = rad(merke("Lista er full", "lista-full"), f"taket er {TAK}. Fjern eller bytt ut en først.")
        elif bytte:
            # Gjennomgangen av rettingene (TH8): i et bytte heter knappen på radene «Bytt inn».
            hoeyre = rad(
                klon("#foelgbare td.valg a.knapp", omslag="span.folgtabell"),
                "legger aksjen til i stedet for den du bytter ut",
            )
        else:
            hoeyre = rad(klon("#foelgbare td.valg a.knapp", omslag="span.folgtabell"), "legger aksjen til")
        return Markup("").join(
            [
                # Tett oppsett, så boksen ved 768 px høyde ikke dekker ringen rundt
                # det første «Utenfor målingen» (svaret på R3 i 8.37c).
                avsnitt(
                    Markup('{}<span data-krever="{}"> Lista viser dem med mest omsatt først.</span>').format(
                        foerste, '.sorteringen input[value="omsatt"]:checked'
                    )
                ),
                Markup('<p class="omvisning-gruppe">Til høyre på hver rad</p>'),
                rader(hoeyre),
                Markup('<p class="omvisning-gruppe">Ved navnet og omsetningen</p>'),
                rader(
                    # Gruppens svar 10.12 kl. 11:40 på spørsmål 46 (BL11) og kl. 15:36, som steg 12.
                    rad(
                        utenformerke(),
                        "handles lite. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.",
                    ),
                    rad(
                        merke("ikke målt ennå", "ikke-maalt"),
                        # Story 8.38 (spørsmål 40, og S6/BL8 i gjennomgangen): merket kommer når aksjen følges.
                        "måles når appen har kall til overs. Kan følges likevel, og merkes «Utenfor målingen» når den følges.",
                    ),
                ),
                # Svaret på S6 (ECH8, BL8, 10.12 kl. 00:05): med full liste finnes
                # ingen «Følg», så gruppen faller bort, og i et bytte heter knappen
                # «Bytt inn».
                *(
                    []
                    if full
                    else [
                        Markup('<p class="omvisning-gruppe">Etter et trykk på «{}»</p>').format(
                            "Bytt inn" if bytte else "Følg"
                        ),
                        # Gjennomgangen av 8.38 (AKF10): pila fra tillegg 2, som i
                        # statusrekka i steg 12.
                        rader(
                            rad(
                                Markup("{} {}").format(
                                    merke("Venter på henting", "omvisning-status"),
                                    Markup('<span class="omvisning-pil" aria-hidden="true">→</span>'),
                                ),
                                venter,
                            )
                        ),
                    ]
                ),
            ]
        )
    if nr == 30:
        return Markup("").join(
            [
                kortene(
                    kort(
                        Markup('<span class="hjelpeknapp omvisning-sp">?</span>'),
                        "Vis hjelp: viser ? og knappen Omvisning",
                    ),
                    # Story 8.38 (AK41): bryterne fra siden.
                    kort(klon("#ki-valget button.innstillingsbryter"), "KI-tekst: av eller på"),
                    kort(klon("#notater-valget button.innstillingsbryter"), "Notater: av eller på"),
                ),
                # Story 8.38 (R21): demobasen lages på nytt ved hver start.
                graatt(
                    f"{_lagres('Valgene huskes', demo, 'på maskinen')} Omvisningen finner du igjen under «Omvisning» "
                    "øverst."
                ),
            ]
        )
    return Markup("")


def _alle_stegene(eksempel: Eksempel | None) -> list[dict]:
    """Stegene 1–30 med siden, tittelen og ringene (tabellen i
    spesifikasjonen)."""
    navn = eksempel.navn if eksempel else ""
    symbol = eksempel.symbol if eksempel else ""
    styrke = eksempel.vurdering.styrke if eksempel and eksempel.vurdering else 0
    raden = f'#aksjene tr:has([id="rad-{symbol}"])'
    return [
        _steg(1, "oversikt", "Velkommen til OSE Signal", adresse=ADRESSE_OVERSIKT),
        _steg(2, "oversikt", "Hvorfor skiller en aksje seg ut?", anker=[raden], adresse=ADRESSE_OVERSIKT),
        _steg(
            3,
            "oversikt",
            # Story 8.48: uten oppfordring om å trykke.
            "Lurer du på noe? Se etter ?",
            ringer=["button.hjelpeknapp"],
            handling="hjelpen",
            adresse=ADRESSE_OVERSIKT,
        ),
        _steg(4, "oversikt", "Det viktigste først", anker=["#dagen-kort"], adresse=ADRESSE_OVERSIKT),
        _steg(
            5,
            "oversikt",
            "Tabellen: alle aksjene",
            anker=["#aksjetoppen", "#aksjene"],
            ringer=["1:strek:#aksjene tr.utslag td.selskap"],
            adresse=ADRESSE_OVERSIKT,
        ),
        _steg(
            6,
            "oversikt",
            # Story 8.48: uten oppfordring om å trykke.
            "Her går du inn på aksjesiden",
            anker=[f'{raden} td.selskap a[href^="/aksje/"]'],
            adresse=ADRESSE_OVERSIKT,
        ),
        _steg(
            7,
            "oversikt",
            "Signalstyrke og retning",
            anker=["#kolonne-signal", "#kolonne-retning"],
            kolonnerader=3,
            adresse=ADRESSE_OVERSIKT,
        ),
        _steg(
            8,
            "oversikt",
            "Sorter etter det som betyr noe for deg",
            ringer=["#aksjene thead th a.sorter", "p.sortert"],
            kolonne="#kolonne-endring",
            handling="sorter",
            adresse=ADRESSE_SORTERT,
        ),
        # Story 8.38 (AK38, spørsmål 11): ringen tar med det nye oppsettet.
        _steg(
            9,
            "oversikt",
            "Dagen med ord, av KI",
            # Gjennomgangen av 8.38 (ECH12): med KI-oppsettet ringes bare det, fordi
            # hele delen er høyere enn plassen over boksen; uten oppsett hele delen.
            anker=["#boersdagen-kort-fortalt:not(:has(.ki-oppsett))", "#boersdagen-kort-fortalt .ki-oppsett"],
            adresse=ADRESSE_OVERSIKT,
        ),
        _steg(10, "oversikt", "Hvilken dag vil du se?", anker=[".periodehode"], adresse=ADRESSE_OVERSIKT),
        _steg(
            11,
            "oversikt",
            "Slo aksjene børsen?",
            anker=["section.hovedindeks"],
            ringer=[f'.etiketter a.etikett[aria-label$="({symbol})"]'],
            adresse=ADRESSE_OVERSIKT,
        ),
        _steg(
            12,
            "oversikt",
            # Story 8.38 (AK40): tittelen fra tillegget kl. 19:42.
            "Dine egne aksjer",
            anker=["#dine-egne-aksjer"],
            adresse=ADRESSE_OVERSIKT,
        ),
        _steg(13, "aksje", "Her er aksjen fra eksempelet", anker=[".merkene", "main h1.overskrift", ".sammendrag"]),
        _steg(
            14,
            "aksje",
            f"Hvorfor {navn} fikk {styrke} av {ANTALL_SJEKKER}",
            anker=[".sjekkort-rad", "p.sumrad"],
            ringer=[".sjekkort .skala .prikk"],
            # U140 (gruppens svar 14.12 kl. 13:25): bredere og lavere boks, så
            # prikken i det tredje kortet får ringen også ved 1366 × 768.
            boks="bred",
        ),
        # Story 8.39 (spørsmål 20, svaret 11.12 kl. 13:45): boksen står øverst,
        # så grafen med navnene står under den, også ved 390 px. Spørsmål 21
        # (svaret 11.12 kl. 14:25): steget er delt i to, med ringen rundt hele
        # grafen med volumet og så rundt kurslinja.
        # Funnet i testen av main 14.12 (svaret kl. 18:35, AK38 fra 8.44): fra
        # 640 px står boksen nede til høyre som i de andre stegene, smal, så
        # «Lukk», «Tilbake» og «Neste» står på samme sted. Under 640 px øverst.
        _steg(15, "aksje", "Linjene i grafen", anker=["main figure svg.graf"], boks="grafen"),
        _steg(16, "aksje", "Merkene på kurslinja", anker=["main figure svg.graf polyline.kurslinje"], boks="grafen"),
        # Gjennomgangen av 8.38 (ECH12): ringen tar hele delen, som før; med bare
        # oppsettet gikk den 5 px inn under boksen ved 1920 px, uten å være for høy.
        _steg(17, "aksje", "Signalet forklart, med og uten KI", anker=["#ki-teksten", "#ki-teksten .ki-oppsett"]),
        _steg(
            18,
            "aksje",
            "Hva skjedde dag for dag?",
            # Story 8.38 (AK45): den store ringen tar med «‹Måned› samlet».
            anker=["#signalet-dag-for-dag ol.uker", "#signalet-dag-for-dag p.maanedssum"],
            # Story 8.42 (spørsmål 27, gruppens svar 11.12 kl. 11:20): den lille
            # ringen tar «‹Måned› samlet» til venstre, ikke hele linja, så den
            # ikke går inn under boksen til høyre ved 1366 × 768 og 1920 × 1080,
            # og boksen er smalere, så den store ringen står til venstre for
            # den ved 1920 × 1080. Forklaringen over kalenderen står (AK1).
            boks="smal",
            ringer=[
                "#signalet-dag-for-dag p.alle-sjekkene-aaret",
                "#signalet-dag-for-dag .ukehode span:last-child",
                "#signalet-dag-for-dag p.maanedssum strong",
            ],
        ),
        _steg(19, "aksje", "Vil du vite hva som skjer i selskapet?", anker=["p.investorboble a"]),
        _steg(20, "investorside", "Slik ser det ut i demoen", anker=["main header.selskap"]),
        _steg(
            21,
            "aksje",
            "Notatene: skriv ned hva du tenker",
            # Story 8.38 (AK46): ringen tar med linja «Ingen notater …», og
            # overskriften står synlig over ringen.
            anker=["#mine-notater li.notatkort", "#mine-notater form.nytt-notat", "#mine-notater > p.uten"],
            over=["#notater-tittel"],
        ),
        _steg(22, "aksje", "Veien tilbake", anker=["a.tilbake"]),
        # PR 2: Børsometer, Min liste, «Følg en aksje» og Innstillinger. Det
        # skriptet setter inn {symbol}, aksjen fra eksempelet.
        _steg(
            23,
            "boersometer",
            "Børsometeret: hele lista som et kart",
            anker=["main h1.overskrift", "main p.innledning", "main .kortene"],
            adresse="/boersometer",
        ),
        _steg(
            24,
            "boersometer",
            "Bransjene: én rute per aksje",
            anker=[".kart"],
            ringer=['1:.kart a.rute[title^="{symbol}:"]'],
            adresse="/boersometer",
        ),
        _steg(
            25,
            "boersometer",
            "Se tallene som tabell",
            anker=["details.tallene"],
            handling="tabellen",
            adresse="/boersometer",
        ),
        _steg(
            26,
            "min_liste",
            "Min liste: bare aksjene med gul stjerne",
            ringer=[
                "1:#aksjene button.stjerneknapp.merket",
                "1:#aksjene button.stjerneknapp:not(.merket)",
                "nav.visvalg a.visknapp",
            ],
            adresse="/min-liste?vis=alle",
        ),
        _steg(
            27,
            "min_liste",
            "Mine notater: alltid for hånden",
            ringer=["#notatknapp"],
            handling="panelet",
            adresse="/min-liste?vis=alle",
        ),
        _steg(
            28,
            "folg",
            "Følg flere aksjer",
            anker=["#folg-tittel", "form.folgfilter .sok", ".bransjefilter", ".omsetningsfilter", ".sorteringen"],
            adresse="/folg",
        ),
        _steg(
            29,
            "folg",
            "Følg en aksje med ett trykk",
            anker=["#alle-tittel", "#foelgbare tr:nth-child(-n+3)"],
            ringer=[
                "1:#foelgbare a.knapp",
                "1:#foelgbare .lista-full",
                "1:#foelgbare .utenformerke",
            ],
            adresse="/folg",
        ),
        _steg(
            30,
            "innstillinger",
            "Innstillinger",
            anker=["#hjelp-valget", "#ki-valget", "#notater-valget"],
            adresse="/innstillinger",
        ),
    ]


def hopp(eksempel: Eksempel | None, har_investorside: bool) -> list[int]:
    """Stegene som hoppes over for eksempelet: uten vurdering steg 2, 13, 14
    og 17, og uten investorside steg 19 og 20 (spørsmål 2 og 16)."""
    ut: set[int] = set()
    if eksempel is None or eksempel.vurdering is None:
        ut |= TRENGER_VURDERING
    if not har_investorside:
        ut |= TRENGER_INVESTORSIDE
    return sorted(ut)


def omvisningen(
    p: Parametre = STANDARD,
    *,
    notater: bool = True,
    demo: bool = False,
    side: str = "",
    eksempel: Eksempel | None = None,
    i_aar: int | None = None,
    aksjer_fra_start: int | None = None,
    har_stjerne: bool = False,
    full: bool = False,
    bytte: bool = False,
    ki_tjeneste: str = "",
) -> list[dict]:
    """Stegene i omvisningen for versjonen i REKKEFOELGE: 30 i demoen og 29
    i den ekte (steg 20 bare i demoen), uten stegene om notatene med
    «Notater» av, og i to deler med valgsteget mellom delene (story 8.48).
    Stegene på side får teksten (html); de andre bare det skriptet trenger
    for å gå videre. full er sann når appen følger TAK aksjer, så steg 29
    har raden «Lista er full» med teksten siden viser (valg.FULL); bytte er
    sann i et bytte, der knappen på radene heter «Bytt inn»."""
    # Året bare datoene i steg 14 og 21 trenger, og de har eksempelet. Ingen
    # dagen i dag: appen gir i_aar fra klokka den bruker (AD-20).
    i_aar = i_aar if i_aar is not None else (eksempel.dag.year if eksempel else 0)
    # Steg 12: «Appen starter med 15 aksjer», lista appen starter med i versjonen.
    if aksjer_fra_start is None:
        aksjer_fra_start = len(DEMOUNIVERS) if demo else len(AKSJEUNIVERS)
    # Story 8.48: stegene i REKKEFOELGE, med delen, valgsteget og aksjesiden
    # åpnet fra Min liste når rekkefølgen er i to deler.
    alle = {s["nr"]: s for s in _alle_stegene(eksempel)}
    alle[VALGSTEGET] = _steg(VALGSTEGET, "oversikt", VALGTITTEL, adresse=ADRESSE_OVERSIKT)
    to_deler = VALGSTEGET in REKKEFOELGE
    numrene = [
        nr
        for nr in REKKEFOELGE
        if nr in alle
        and nr <= SISTE_STEG
        and not (nr in BARE_I_DEMOEN and not demo)
        and not (nr in OM_NOTATENE and not notater)
    ]
    ut = []
    for n, nr in enumerate(numrene):
        steg = alle[nr]
        if to_deler:
            steg["del"] = 2 if nr in DEL_2 else 1
            steg["valg"] = nr == VALGSTEGET
            if nr in PAA_AKSJESIDEN_FRA_MIN_LISTE:
                steg.update(side="aksje", adresse="", fra=FRA_MIN_LISTE)
        if steg["side"] == side:
            neste = numrene[n + 1] if n + 1 < len(numrene) else None
            steg["html"] = str(
                _innhold(nr, p, demo, eksempel, i_aar, aksjer_fra_start, har_stjerne, full, bytte, ki_tjeneste, neste)
            )
        ut.append(steg)
    return ut


def eksempel_fra(rad_eller_detalj) -> Eksempel:
    """Eksempelet fra en rad i oversikten eller detaljen på aksjesiden. Begge
    har aksje, dato, vurdering og retning."""
    return Eksempel(
        navn=rad_eller_detalj.aksje.navn,
        symbol=rad_eller_detalj.aksje.symbol,
        dag=rad_eller_detalj.dato,
        vurdering=rad_eller_detalj.vurdering,
        retning=rad_eller_detalj.retning,
    )
