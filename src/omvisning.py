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

from boersometer import GRENSE_STERK
from demo import DEMOUNIVERS
from kursdata import AKSJEUNIVERS
from markedsoversikt import RETNINGSVISNING, UKJENT_RETNING, Retningsvisning, grensen_som_tekst
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, STANDARD, Parametre, bevegelsesdesimaler
from tallformat import dato as dato_tekst
from tallformat import desimaler_mot_grense, ganger, tall, ukedag
from valg import FULL, GRENSE_MNOK, INDEKSKALL, KALL_PER_AKSJE, KVOTE, TAK
from vurderingsdata import Vurdering

ANTALL_SJEKKER = 3

# Navnet på boksen på oversikten (gruppens svar 08.12 kl. 16:55, steg 1).
# Malen og steg 7 bruker det, så navnet står likt overalt.
SLIK_LESER = "Slik leser du signalet"

# Knappenavnet på aksjesiden (8.37b) som står som merke i steg 20. Unntaket
# i rådordtesten gjelder bare det (gruppens svar 08.12 kl. 22:20).
LAGRE_OG_FOELG = "Lagre og følg med"

# Sidene omvisningen går gjennom. «oversikt» er «/», og steg 8 har sin egen
# adresse med sorteringen. «aksje» og «investorside» får adressen av
# eksempelet i skriptet.
ADRESSE_OVERSIKT = "/"
ADRESSE_SORTERT = "/?sorter=endring&orden=synkende"

# Stegene bare i demoen, og stegene om notatene (borte med «Notater» av,
# spørsmål 5).
BARE_I_DEMOEN = frozenset({19})
OM_NOTATENE = frozenset({20, 26})
# Stegene som trenger eksempelet med en vurdering (spørsmål 2), og stegene
# som trenger lenken til investorsiden (spørsmål 16).
TRENGER_VURDERING = frozenset({2, 13, 14, 16})
TRENGER_INVESTORSIDE = frozenset({18, 19})

# PR 1 hadde steg 1–21. PR 2 la til 22–29.
SISTE_STEG = 29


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


def knapp(tekst: str) -> Markup:
    """En knapp fra appen, tegnet som merke (den virker ikke i boksen)."""
    return Markup('<span class="omvisning-knapp">{}</span>').format(tekst)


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


def kort(merket: Markup | str, tekst: str, navn: str = "") -> Markup:
    navnet = Markup('<span class="kortnavn">{}</span>').format(navn) if navn else Markup("")
    return Markup(
        '<li class="omvisning-kort"><span class="merket">{}</span>{}<span class="forklaring">{}</span></li>'
    ).format(merket, navnet, tekst)


def kortene(*innhold: Markup) -> Markup:
    return Markup('<ul class="omvisning-kortene">{}</ul>').format(Markup("").join(innhold))


def avsnitt(tekst: Markup | str) -> Markup:
    return Markup('<p class="omvisning-avsnitt">{}</p>').format(tekst)


def graatt(tekst: Markup | str) -> Markup:
    return Markup('<p class="omvisning-graa">{}</p>').format(tekst)


def fra_siden(velger: str) -> Markup:
    """Teksten i et element på siden, fylt inn av skriptet."""
    return Markup('<span class="fra-siden" data-tekst-fra="{}"></span>').format(velger)


def klon(velger: str) -> Markup:
    """En kopi av et element på siden, satt inn av skriptet."""
    return Markup('<span class="klon" data-klon="{}"></span>').format(velger)


# --- Setningene om eksempelet (spørsmål 2, «Til gruppen før flettingen») ------

_ORD_FOR_ANTALL = {3: "Alle tre", 2: "To av tre", 1: "Én", 0: "Ingen"}
_SMAA_ORD_FOR_ANTALL = {3: "alle tre", 2: "to av tre", 1: "én", 0: "ingen"}
_VEI = {POSITIV: "opp", NEGATIV: "ned"}


def _sjekkene(v: Vurdering) -> tuple[int, int, int]:
    return v.trend, v.bevegelse, v.interesse


def styrkesetning(v: Vurdering) -> Markup:
    return Markup("{} slo ut, så signalstyrken er {}.").format(_ORD_FOR_ANTALL[v.styrke], styrkepille(v.styrke))


def retningssetning(v: Vurdering, r: Retningsvisning) -> Markup:
    if v.retning in _VEI:
        hvem = {3: "Alle", 2: "Begge", 1: "Den"}[v.styrke]
        start = f"{hvem} pekte {_VEI[v.retning]}"
    elif v.retning == BLANDET:
        start = "De dro hver sin vei"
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
        return (
            f"Trend: kursen er {_prosent(v.trend_avvik, antall)} {vei} snittet siste {vindu} dager. "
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
        start = f"Sum: {_SMAA_ORD_FOR_ANTALL[v.styrke]} slo ut og pekte {_VEI.get(v.retning, 'ingen vei')}"
    deler = [Markup("{}: {} {}.").format(start, styrkepille(v.styrke, p), retningspille(r))]
    slo = [navn for navn in ("trend", "bevegelse", "interesse") if getattr(v, navn) != 0]
    if len(slo) == 3:
        deler.append("Kursen over tid, dagen og handelen var uvanlige på samme dag.")
    elif len(slo) == 2:
        deler.append(f"{_UVANLIG[slo[0]]} og {_UVANLIG[slo[1]].lower()} var uvanlige på samme dag.")
    elif len(slo) == 1:
        deler.append(f"{_UVANLIG[slo[0]]} var uvanlig.")
    if v.styrke >= p.terskel:
        deler.append("Derfor skiller den seg ut.")
    # Gruppens svar 09.12 kl. 11:20: «kjøpe eller selge» står, med «ikke» foran
    # i samme setning.
    deler.append("Signalet sier ikke om det er tid for å kjøpe eller selge: det må du vurdere selv.")
    return Markup(" ").join(deler)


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
        return "retningen: de dro hver sin vei"
    return "retningen: ingen slo ut"


def _dagen(dag: date, i_aar: int) -> str:
    return f"{ukedag(dag)} {dato_tekst(dag, i_aar)}"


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
) -> Markup:
    """Teksten i steg nr, ordrett fra delene, med verdiene fra appen."""
    terskel_til = [tall(n, "heltall") for n in range(p.terskel, ANTALL_SJEKKER + 1)]
    to_eller_tre = " eller ".join(terskel_til) + f" av {ANTALL_SJEKKER}"
    grense_sterk = tall(GRENSE_STERK, "grense")
    kl = grensen_som_tekst()
    v = eksempel.vurdering if eksempel else None
    r = eksempel.retning if eksempel else UKJENT_RETNING
    navn = eksempel.navn if eksempel else ""

    if nr == 1:
        reserve = KVOTE - TAK * KALL_PER_AKSJE - INDEKSKALL
        graa = (
            f"Kursene kommer fra EODHD, en tjeneste for børsdata. Gratisversjonen gir {KVOTE} kall om dagen: "
            f"{TAK} aksjer, {INDEKSKALL} til hovedindeksen og {reserve} i reserve. Du velger blant aksjene på "
            "Oslo Børs. KI kan forklare signalet med ord."
        )
        if demo:
            graa += " Demo med oppdiktede selskaper."
        tre = styrkepille(ANTALL_SJEKKER, p)
        return Markup("").join(
            [
                avsnitt("Hvilke aksjer på Oslo Børs skilte seg ut i dag – og hvorfor?"),
                avsnitt("Hver børsdag sjekker appen tre ting:"),
                kortene(
                    kort(brikke("T", 1), "Hvilken vei kursen har gått over tid", "Trend"),
                    kort(brikke("B", 1), "Svingte mer enn den pleier i dag", "Bevegelse"),
                    kort(brikke("I", 1), "Ble handlet mer enn vanlig", "Interesse"),
                ),
                rader(
                    rad(Markup("{} {}").format(brikkene(1, 1, 1), tre), "Alt grønt: opp på alle tre"),
                    rad(Markup("{} {}").format(brikkene(-1, -1, -1), tre), "Alt rødt: ned på alle tre"),
                ),
                avsnitt(
                    "Jo flere som slår ut, jo mer har endret seg. Signalet sier hva som har skjedd – "
                    "ikke hva du bør kjøpe eller selge."
                ),
                graatt(graa),
            ]
        )
    if nr == 2 and v is not None:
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
                avsnitt(
                    Markup("Et eksempel fra siste børsdag: {} fikk {} {}.").format(
                        navn, styrkepille(v.styrke, p), retningspille(r)
                    )
                ),
                rader(*linjer),
                avsnitt(Markup("{} {}").format(styrkesetning(v), retningssetning(v, r))),
                avsnitt(slutt),
                avsnitt(
                    "Slik forklarer du hvilken som helst aksje: se hvor mange av de tre som slo ut, og hvilken "
                    "vei de peker."
                ),
                graatt(f"Trykk på {navn} i tabellen, så ser du de samme tre sjekkene med tallene bak."),
            ]
        )
    if nr == 3:
        return Markup("").join(
            [
                avsnitt(
                    Markup(
                        'Trykk på <span class="hjelpeknapp omvisning-sp">?</span> ved en overskrift for å få en '
                        "forklaring. Her er hjelpen for Signalstyrke "
                        'åpnet<span class="bare-bred"> til venstre</span>.'
                    )
                ),
                avsnitt(
                    Markup("Lukk: trykk på {} igjen, eller på {}.").format(
                        Markup('<span class="hjelpeknapp omvisning-sp">?</span>'), knapp("Lukk")
                    )
                ),
                graatt("Kan slås av under Innstillinger."),
            ]
        )
    if nr == 4:
        return Markup("").join(
            [
                rader(
                    rad(
                        merke("Overskriften"),
                        f"hvor mange av aksjene som skilte seg ut siste børsdag, med {to_eller_tre}",
                    ),
                    rad(styrkepille(ANTALL_SJEKKER, p), "disse slo ut på alle tre sjekkene", krever="p.alle-sjekkene"),
                ),
                graatt("Mangler noen aksjer tall i dag, står det under hvorfor."),
            ]
        )
    if nr == 5:
        return Markup("").join(
            [
                rader(
                    rad(
                        Markup('<span class="omvisning-strek"></span>{}').format(merke("Skilte seg ut")),
                        f"{to_eller_tre} står øverst, med gul strek til venstre",
                        krever="#aksjene tr.utslag",
                    ),
                    rad(
                        merke("★", "omvisning-stjerne merket"),
                        "gul stjerne: aksjen er i Min liste",
                        krever="#aksjene button.stjerneknapp.merket",
                    ),
                    rad(merke("☆", "omvisning-stjerne"), "tom stjerne: ikke i Min liste. Trykk for å legge den til"),
                    rad(knapp("Alle"), "alle aksjene appen følger"),
                    rad(knapp("Min liste"), "bare dem med gul stjerne. Tallet på knappen er hvor mange"),
                ),
                graatt("Stjernen endrer ikke hvilke aksjer appen henter. Det velger du under «Dine egne aksjer»."),
            ]
        )
    if nr == 6:
        return Markup("").join(
            [
                rader(
                    rad(merke("Navn", "omvisning-navn"), "navnene med strek i tabellene"),
                    rad(merke("", "omvisning-rute"), "rutene i Børsometeret, uten strek"),
                ),
                avsnitt("Trykk på et selskap for å gå rett til aksjesiden. Det virker overalt der et selskap står."),
            ]
        )
    if nr == 7:
        return Markup("").join(
            [
                kortene(
                    kort(brikke("T", 1), "Slo ut opp"),
                    kort(brikke("T", -1), "Slo ut ned"),
                    kort(brikke("I", 0), "Slo ikke ut"),
                ),
                rader(
                    rad(styrkepille(2, p), "hvor mange som slo ut"),
                    rad(retningspille(RETNINGSVISNING[POSITIV]), "de som slo ut, gikk opp"),
                    rad(retningspille(RETNINGSVISNING[NEGATIV]), "de som slo ut, gikk ned"),
                    rad(retningspille(RETNINGSVISNING[BLANDET]), "de dro hver sin vei"),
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
                avsnitt("Trykk på en overskrift for å sortere. Her er tabellen sortert på Endring."),
                rader(
                    rad(merke("Selskap", "omvisning-kolonnenavn"), "A til Å"),
                    rad(merke("Sluttkurs", "omvisning-kolonnenavn"), "høyest kurs øverst"),
                    rad(merke("Endring", "omvisning-kolonnenavn"), "størst oppgang øverst"),
                    rad(merke("Signalstyrke", "omvisning-kolonnenavn"), f"{ANTALL_SJEKKER} av {ANTALL_SJEKKER} øverst"),
                    rad(merke("Retning", "omvisning-kolonnenavn"), "Positiv øverst"),
                ),
                graatt(
                    "Trykk to ganger for motsatt vei. «Standard rekkefølge» tar deg tilbake: de som skilte seg ut, "
                    "øverst."
                ),
            ]
        )
    if nr == 9:
        return Markup("").join(
            [
                avsnitt("Kort om dagen: børsen, aksjene som skilte seg ut, og bransjene."),
                rader(
                    rad(
                        merke("Laget av KI", "merke-ki"),
                        "skrevet av en språkmodell",
                        krever="#boersdagen-kort-fortalt .merke-ki:not(.for-haand)",
                    ),
                    rad(knapp("Vis KI-tekst"), "av og på her, eller under Innstillinger"),
                ),
                graatt("Hvordan KI holdes i sjakk, ser du på aksjesiden."),
            ]
        )
    if nr == 10:
        return Markup("").join(
            [
                kortene(
                    kort(
                        knapp(fra_siden(".periodevalg li:first-child a")),
                        "Siste børsdag: heter «I dag», «I går» eller ukedagen",
                    ),
                    kort(
                        Markup("{} {}").format(knapp("1 uke"), knapp("1 mnd")),
                        "En periode: endringen over hele perioden",
                    ),
                    kort(knapp("‹ dato ›"), "En annen dag: bla eller velg en dato"),
                ),
                avsnitt("Alt under følger valget: indeksen, tabellen og signalet."),
                graatt(
                    "«I år» er fra 1. januar, «1 år» de siste 12 månedene. Gratisversjonen av kursdataene går bare "
                    "ett år tilbake."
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
                        "trykk på merket over en søyle for å gå rett til aksjen",
                        krever=f'.etiketter a.etikett[aria-label$="({eksempel.symbol if eksempel else ""})"]',
                    ),
                ),
                avsnitt(
                    "Gapet mellom 0-streken og den stiplede linja er hvor mye indeksen endret seg. En søyle som går "
                    "lenger opp enn den stiplede linja, gjorde det bedre enn indeksen. Tallet under indeksen sier "
                    "hvor mange som gjorde det."
                ),
                graatt("Linja er rød når indeksen falt, og grønn når den steg."),
            ]
        )
    if nr == 12:
        return Markup("").join(
            [
                avsnitt(
                    f"Appen starter med {aksjer_fra_start} aksjer. Her legger du til dine egne, opptil {TAK} i alt. "
                    "De får merket «Egen»."
                ),
                rader(
                    rad(knapp("+ Følg en aksje"), "legg til en aksje"),
                    rad(knapp("Fjern"), "ta ut en aksje du har lagt til"),
                    rad(knapp("Angre"), f"ombestemt deg? Angre før {kl}"),
                ),
                avsnitt("Statusen ved hver aksje:"),
                rader(
                    rad(merke("Venter på henting"), f"ny i dag. Tallene kommer etter {kl}, når børsdagen er ferdig"),
                    rad(merke("Tatt inn"), "med i lista. Kursene kommer ved neste henting"),
                    rad(merke("Hentet"), "har fått tall og står i tabellen"),
                    rad(merke("Fjernes ved hentingen"), f"tas ut etter {kl}"),
                ),
                graatt(
                    f"Er det {TAK} aksjer, må du fjerne en før du kan legge til en ny. Stjernen ★ er noe annet: den "
                    "velger bare hva som står i Min liste."
                ),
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
                avsnitt(summen(v, r, p)),
                graatt(
                    "Det grå feltet er det vanlige. Prikken med ring er dagen: havner den utenfor, slår sjekken ut."
                ),
            ]
        )
    if nr == 15:
        vindu = tall(p.ma_vindu, "heltall")
        return Markup("").join(
            [
                rader(
                    rad(Markup('<span class="omvisning-linje kurs"></span>'), "kursen"),
                    rad(Markup('<span class="omvisning-stiplet"></span>'), "hovedindeksen"),
                    rad(
                        Markup('{} <span class="omvisning-linje snitt"></span>').format(brikke("T", None)),
                        f"Trend: snittet siste {vindu} dager. Kursen langt over eller under gir utslag",
                    ),
                    rad(
                        Markup('{} <span class="omvisning-baand"></span>').format(brikke("B", None)),
                        "Bevegelse: lyst bånd, vanlig sving. Kursen utenfor båndet gir utslag",
                    ),
                    rad(
                        Markup('{} <span class="omvisning-gulstrek"></span>').format(brikke("I", None)),
                        "Interesse: gul strek i volumet. Søyle over streken gir utslag",
                    ),
                ),
                graatt(
                    "Prikkene på kurslinja er dagene som skilte seg ut, i fargen for retningen, med gul ring ved "
                    f"{ANTALL_SJEKKER} av {ANTALL_SJEKKER}. Før musa over grafen for å se tallene hver dag."
                ),
            ]
        )
    if nr == 16:
        return Markup("").join(
            [
                rader(
                    rad(merke("Uten KI"), "øverst: appen selv, etter reglene. Står alltid."),
                    rad(
                        Markup("{} {}").format(merke("Med KI"), merke("Laget av KI", "merke-ki")),
                        "under: en språkmodell forklarer de tre sjekkene med vanlige ord",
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
                    rad(
                        knapp("Vis KI-tekst"), "slå KI av og på her eller under Innstillinger. Signalet blir det samme."
                    ),
                ),
                graatt("Modellen kjører lokalt på maskinen."),
            ]
        )
    if nr == 17:
        return Markup("").join(
            [
                rader(
                    rad(
                        klon("#signalet-dag-for-dag li.dag:not(.tom):not(.utenfor):not(.ettertid):has(.retningspille)"),
                        "hver børsdag: retningen, de tre merkene og signalstyrken. Trykk på en dag for hele siden den dagen.",
                        krever="#signalet-dag-for-dag li.dag:not(.tom):not(.utenfor):not(.ettertid):has(.retningspille)",
                    ),
                    rad(
                        klon("#signalet-dag-for-dag li.dag.ettertid"),
                        "regnet ut fra kursene etterpå, ikke samme kveld. Signalstyrken er med, KI-teksten ikke.",
                        krever="#signalet-dag-for-dag li.dag.ettertid",
                    ),
                    rad(merke("Øverst"), f"hvor mange ganger aksjen har hatt {ANTALL_SJEKKER} av {ANTALL_SJEKKER}"),
                    rad(merke("Uka"), "til høyre: hvor mange dager den uka skilte seg ut"),
                    rad(merke("Måneden samlet"), "nederst: dagene som skilte seg ut, og hvor ofte hver sjekk slo ut"),
                ),
                graatt(
                    f"Gul kant: {ANTALL_SJEKKER} av {ANTALL_SJEKKER} den dagen. KI skriver bare samme kveld, aldri i ettertid, så den "
                    "ikke finner på noe selv."
                ),
            ]
        )
    if nr == 18:
        if demo:
            graa = (
                "I demoen åpnes en oppdiktet side i samme vindu. I den ekte versjonen står ↗, og selskapets egen "
                "side åpnes i et nytt vindu. Appen henter ingenting derfra."
            )
            lenke = knapp("Investorsiden")
        else:
            graa = "↗ betyr at selskapets egen side åpnes i et nytt vindu. Appen henter ingenting derfra."
            lenke = knapp("Investorsiden ↗")
        return Markup("").join(
            [
                avsnitt(
                    "Signalet bygger bare på kurs og volum. Nyheter, rapporter og planer finner du hos selskapet selv."
                ),
                rader(rad(lenke, "selskapets egne sider med årsrapporter, kvartalstall og presentasjoner")),
                graatt(graa),
            ]
        )
    if nr == 19:
        return Markup("").join(
            [
                avsnitt("Slik kan en investorside se ut. Denne er oppdiktet."),
                graatt("Neste tar deg tilbake til aksjesiden."),
            ]
        )
    if nr == 20:
        notatkort = Markup("")
        if eksempel is not None and v is not None:
            notatkort = Markup(
                '<div class="omvisning-notatkort"><p class="notatlinje">{} {} {}</p>'
                '<p class="notattekst">Skilte seg ikke ut, men vil følge med.</p>'
                '<p><span class="etterpaa-tittel">Etterpå</span> Ingen børsdager med kurs etter notatdagen '
                "ennå.</p>"
                '<p><span class="etterpaa-tittel">Signalet nå:</span> {} {}</p></div>'
            ).format(
                _dagen(eksempel.dag, i_aar),
                retningspille(r),
                styrkepille(v.styrke, p),
                retningspille(r),
                styrkepille(v.styrke, p),
            )
        return Markup("").join(
            [
                avsnitt("Kom tilbake senere, så ser du hva som skjedde etterpå."),
                notatkort,
                rader(
                    rad(knapp("Lagre notatet"), "lagrer teksten med dato og signal for dagen siden viser"),
                    *([] if har_stjerne else [rad(knapp(LAGRE_OG_FOELG), "lagrer og setter stjerne i Min liste")]),
                    rad(knapp("Legg til"), "ny linje med dato i samme kort"),
                ),
                graatt("Ett kort per aksje. Slett fjerner hele kortet. Notatene lagres bare på denne maskinen."),
            ]
        )
    if nr == 21:
        return avsnitt(
            "Øverst står siden du kom fra, for eksempel ‹ Markedsoversikt eller ‹ Børsometer. Trykk der for å gå "
            "tilbake."
        )
    if nr == 22:
        return Markup("").join(
            [
                avsnitt("Hele lista på ett blikk. Hvilke bransjer steg, og hvilke falt? Det står over hver bransje."),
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
                        "Slik leser du børsometeret: fargene, rammene og størrelsen. Neste steg viser dem på kartet.",
                    ),
                ),
            ]
        )
    if nr == 23:
        return Markup("").join(
            [
                kortene(
                    kort(merke("Fargen"), f"grønn opp, rød ned; mørk = {grense_sterk} eller mer"),
                    kort(
                        merke("Størrelsen"),
                        "jo mer handel enn vanlig, jo større (én dag); for en periode er alle like store",
                    ),
                    # Spørsmål 14 (stående regel 08.12 kl. 21:43): ordene fra kortet
                    # «Slik leser du børsometeret», «mørk» og «gul».
                    kort(
                        merke("Rammen"),
                        f"mørk {ANTALL_SJEKKER - 1} av {ANTALL_SJEKKER}, gul {ANTALL_SJEKKER} av {ANTALL_SJEKKER}",
                    ),
                ),
                graatt(
                    Markup(
                        'Trykk på en rute, for eksempel <span class="omvisning-symbol" data-symbol></span>, for å '
                        "gå rett til aksjesiden."
                    )
                ),
            ]
        )
    if nr == 24:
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
                    rad(knapp("Se tallene som tabell ▴"), "trykk igjen for å lukke"),
                ),
            ]
        )
    if nr == 25:
        return Markup("").join(
            [
                rader(
                    rad(knapp("Alle"), "alle aksjene appen følger"),
                    rad(knapp("Min liste"), "bare aksjene med gul stjerne ★"),
                    rad(merke("☆", "omvisning-stjerne"), "trykk på stjernen for å ta en aksje inn eller ut"),
                ),
                graatt("Min liste lagres på denne maskinen."),
            ]
        )
    if nr == 26:
        return Markup("").join(
            [
                avsnitt("Alle notatene dine samlet, uansett hvor du er i appen."),
                rader(
                    rad(knapp("Mine notater"), "åpner og lukker panelet", bare_bred=True),
                    rad(
                        knapp(fra_siden("#notatpanel button.panelflytt")),
                        "flytter panelet til den andre siden",
                        krever="#notatpanel:not([hidden])",
                    ),
                    rad(knapp("Innstillinger"), "slå av notatene helt, så forsvinner knappen"),
                ),
            ]
        )
    if nr == 27:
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
            ),
        ]
        # Svaret 09.12 kl. 11:12 på R6: med full liste står teksten ved raden
        # «Lista er full» i steg 28, ikke også her.
        deler.append(
            graatt(f"Høyst {TAK} i alt, fordi gratisversjonen av kursdataene gir {KVOTE} kall om dagen. {siste}")
        )
        return Markup("").join(deler)
    if nr == 28:
        lista = "alle demoselskapene du kan følge" if demo else "alle aksjene på Oslo Børs du kan følge"
        venter = "demoen henter ikke, så den blir stående" if demo else "kommer med neste henting"
        return Markup("").join(
            [
                avsnitt(f"Lista viser {lista}, mest omsatt først."),
                rader(
                    # Svaret 09.12 kl. 01:35 på G15: med full liste står «Lista
                    # er full» på radene i stedet for «Følg», med teksten siden
                    # viser.
                    rad(merke("Lista er full", "lista-full"), FULL)
                    if full
                    # Gjennomgangen av rettingene (TH8): i et bytte heter
                    # knappen på radene «Bytt inn».
                    else rad(
                        merke("Bytt inn", "knapp omvisning-knapp"), "legger aksjen til i stedet for den du bytter ut"
                    )
                    if bytte
                    else rad(merke("Følg", "knapp omvisning-knapp"), "legger aksjen til"),
                    rad(merke("Venter på henting"), venter),
                    rad(
                        merke("Utenfor målingen", "utenformerke"),
                        f"handles lite, under {tall(GRENSE_MNOK, 'heltall')} MNOK om dagen. Du kan følge den, men "
                        "sjekkene er ikke prøvd ut på så lite handel",
                    ),
                    # Spørsmål 13 (gruppens svar kl. 22:20): ikke «hver lørdag».
                    rad(
                        merke("ikke målt ennå", "ikke-maalt"),
                        "omsetningen måles når appen har kall til overs. Aksjen kan følges likevel.",
                    ),
                ),
            ]
        )
    if nr == 29:
        return Markup("").join(
            [
                kortene(
                    kort(
                        Markup('<span class="hjelpeknapp omvisning-sp">?</span>'),
                        "Vis hjelp: viser ? og knappen Omvisning",
                    ),
                    kort(knapp("Vis KI-tekst"), "KI-tekst: av eller på"),
                    kort(knapp("Notater"), "av eller på"),
                ),
                graatt("Valgene huskes på maskinen. Omvisningen finner du igjen under «Omvisning» øverst."),
            ]
        )
    return Markup("")


def _alle_stegene(eksempel: Eksempel | None) -> list[dict]:
    """Stegene 1–21 med siden, tittelen og ringene (tabellen i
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
            "Lurer du på noe? Trykk på ?",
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
            "Trykk på et selskap",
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
        _steg(9, "oversikt", "Dagen med ord, av KI", anker=["#boersdagen-kort-fortalt"], adresse=ADRESSE_OVERSIKT),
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
            "Aksjer appen henter fordi du har valgt dem",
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
        ),
        _steg(15, "aksje", "Kursgrafen: hva linjene betyr", anker=["main figure"]),
        _steg(16, "aksje", "Signalet forklart, med og uten KI", anker=["#ki-teksten"]),
        _steg(
            17,
            "aksje",
            "Hva skjedde dag for dag?",
            anker=["#signalet-dag-for-dag ol.uker"],
            ringer=[
                "#signalet-dag-for-dag p.alle-sjekkene-aaret",
                "#signalet-dag-for-dag .ukehode span:last-child",
                "#signalet-dag-for-dag p.maanedssum",
            ],
        ),
        _steg(18, "aksje", "Vil du vite hva som skjer i selskapet?", anker=["p.investorboble a"]),
        _steg(19, "investorside", "Slik ser det ut i demoen", anker=["main header.selskap"]),
        _steg(
            20,
            "aksje",
            "Notatene: skriv ned hva du tenker",
            anker=["#mine-notater li.notatkort", "#mine-notater form.nytt-notat"],
        ),
        _steg(21, "aksje", "Veien tilbake", anker=["a.tilbake"]),
        # PR 2: Børsometer, Min liste, «Følg en aksje» og Innstillinger. Det
        # skriptet setter inn {symbol}, aksjen fra eksempelet.
        _steg(
            22,
            "boersometer",
            "Børsometeret: hele lista som et kart",
            anker=["main h1.overskrift", "main p.innledning", "main .kortene"],
            adresse="/boersometer",
        ),
        _steg(
            23,
            "boersometer",
            "Bransjene: én rute per aksje",
            anker=[".kart"],
            ringer=['1:.kart a.rute[title^="{symbol}:"]'],
            adresse="/boersometer",
        ),
        _steg(
            24,
            "boersometer",
            "Se tallene som tabell",
            anker=["details.tallene"],
            handling="tabellen",
            adresse="/boersometer",
        ),
        _steg(
            25,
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
            26,
            "min_liste",
            "Mine notater: alltid for hånden",
            ringer=["#notatknapp"],
            handling="panelet",
            adresse="/min-liste?vis=alle",
        ),
        _steg(
            27,
            "folg",
            "Følg flere aksjer",
            anker=["#folg-tittel", "form.folgfilter .sok", ".bransjefilter", ".omsetningsfilter", ".sorteringen"],
            adresse="/folg",
        ),
        _steg(
            28,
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
            29,
            "innstillinger",
            "Innstillinger",
            anker=["#hjelp-valget", "#ki-valget", "#notater-valget"],
            adresse="/innstillinger",
        ),
    ]


def hopp(eksempel: Eksempel | None, har_investorside: bool) -> list[int]:
    """Stegene som hoppes over for eksempelet: uten vurdering steg 2, 13, 14
    og 16, og uten investorside steg 18 og 19 (spørsmål 2 og 16)."""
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
) -> list[dict]:
    """Stegene i omvisningen for versjonen: 29 i demoen og 28 i den ekte
    (steg 19 bare i demoen), uten stegene om notatene med «Notater» av.
    Stegene på side får teksten (html); de andre bare det skriptet trenger
    for å gå videre. full er sann når appen følger TAK aksjer, så steg 28
    har raden «Lista er full» med teksten siden viser (valg.FULL); bytte er
    sann i et bytte, der knappen på radene heter «Bytt inn»."""
    # Året bare datoene i steg 14 og 20 trenger, og de har eksempelet. Ingen
    # dagen i dag: appen gir i_aar fra klokka den bruker (AD-20).
    i_aar = i_aar if i_aar is not None else (eksempel.dag.year if eksempel else 0)
    # Steg 12: «Appen starter med 15 aksjer», lista appen starter med i versjonen.
    if aksjer_fra_start is None:
        aksjer_fra_start = len(DEMOUNIVERS) if demo else len(AKSJEUNIVERS)
    ut = []
    for steg in _alle_stegene(eksempel):
        nr = steg["nr"]
        if nr > SISTE_STEG or (nr in BARE_I_DEMOEN and not demo) or (nr in OM_NOTATENE and not notater):
            continue
        if steg["side"] == side:
            steg["html"] = str(_innhold(nr, p, demo, eksempel, i_aar, aksjer_fra_start, har_stjerne, full, bytte))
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
