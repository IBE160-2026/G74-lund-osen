"""Signalberegningen - FR-701 til FR-705.

Ren logikk. Denne filen gjoer ingen API-kall og leser ingen filer, saa den
kan testes i sin helhet uten aa bruke av kvoten.

Alle beregninger bruker utbyttejustert kurs (FR-701), slik at et ordinaert
utbytte ikke feiltolkes som kursfall.

Terskel, volumfaktor og noytralsone er LAAST 21.09.2026, etter en test mot
199 handelsdager - 2985 aksjedager - der alle tre verdiene holdt uendret.
Metode og tall i malinger.md §7.4.

Vinduene paa 20 dager i bevegelse og interesse ble maalt 22.09.2026 mot like
mange aksjedager, 2985, i et vindu forskjoevet en handelsdag (til og med 21.09,
ikke 18.09), se malinger.md §9. Alle fem parametrene er dermed laast med
maaling bak seg.

Story 2.5: vurder gjoer en serie om til det som lagres for dagen, en
Vurdering eller en Grunn. Kjernen importerer porten vurderingsdata, slik
tilstand.py gjoer, aldri lageret.
"""

from dataclasses import dataclass
from datetime import date
from statistics import median, stdev

from kursdata import Kursrad
from tallformat import desimaler_mot_grense, desimaler_uten_null, tall
from vurderingsdata import Grunn, Vurdering

MA_VINDU = 50

# Laast 21.09.2026 mot 199 handelsdager, se malinger.md §7.4.
NOYTRALSONE = 0.02  # +/-1 % gir bare 5,6 % styrke 0, +/-4 % gir 25,7 %
VOLUMFAKTOR = 1.5  # 1,25x utloeser nesten alltid, 2,0x toemmer terskel 3
TERSKEL = 2  # gir 4,6 av 15 per dag; terskel 3 gir 1,1 og 87 tomme dager

# Maalt 22.09.2026 mot 2985 aksjedager til og med 21.09, se malinger.md §9. Alt
# mellom 15 og 30 oppfoerer seg tilnaermet likt; under 15 blir valget ustabilt.
VOLATILITET_VINDU = 20
VOLUM_VINDU = 20

POSITIV = "Positiv"
NEGATIV = "Negativ"
BLANDET = "Blandet"
INGEN = "Ingen"


@dataclass(frozen=True)
class Parametre:
    """Samlet slik at testene kan bruke korte vinduer paa haandlagde serier.

    Standardverdiene er de som gjelder i applikasjonen.
    """

    ma_vindu: int = MA_VINDU
    noytralsone: float = NOYTRALSONE
    volatilitet_vindu: int = VOLATILITET_VINDU
    volum_vindu: int = VOLUM_VINDU
    volumfaktor: float = VOLUMFAKTOR
    terskel: int = TERSKEL


STANDARD = Parametre()


@dataclass(frozen=True)
class Sjekk:
    """En av de tre sjekkene, med verdien den ga i dag.

    FR-706 krever at hver sjekk vises ved navn med sin egen verdi, ikke bare
    den samlede styrken. Derfor baerer hver sjekk navnet sitt hit ut.

    maaling og grense er tallene verdien ble avgjort av, uavrundet og i samme
    enhet som regelen regner i (broek, eller forholdstall for interesse), og
    forklaringen lages av dem (story 2.1c). Trend: maalingen er avviket fra
    snittet. Bevegelse: maalingen er dagens endring, grensen standardavviket.
    Interesse: maalingen er volumet som forholdstall mot medianen, None naar
    medianvolumet er 0. Grensene som er parametre (noytralsonen og
    volumfaktoren), staar i Parametre og gjentas ikke her.
    """

    navn: str
    verdi: int
    forklaring: str
    maaling: float | None = None
    grense: float | None = None


@dataclass(frozen=True)
class Signal:
    styrke: int
    retning: str
    sjekker: tuple[Sjekk, ...]
    skiller_seg_ut: bool


def _justerte_kurser(rader: list[Kursrad]) -> list[float]:
    """justert_slutt, uten fallback til slutt (AD-19).

    Kildens justerte kurs regnes om bakover ved hvert nytt utbytte. Det er
    grunnen til at beregningsgrunnlaget lastes ned i sin helhet ved hver
    henting (FR-406) og aldri skjoetes paa. Kursrad kan ikke mangle feltet,
    saa det finnes ingen annen kurs aa falle tilbake paa.
    """
    return [float(rad.justert_slutt) for rad in rader]


def _volumer(rader: list[Kursrad]) -> list[float]:
    return [float(rad.volum) for rad in rader]


def _endringer(kurser: list[float]) -> list[float]:
    """Relative endringer fra dag til dag. Ett element kortere enn serien."""
    return [(ny - gammel) / gammel for gammel, ny in zip(kurser, kurser[1:]) if gammel]


def _fortegn(tall: float) -> int:
    if tall > 0:
        return 1
    if tall < 0:
        return -1
    return 0


def _nodvendige_dager(p: Parametre) -> int:
    """Lengste vinduet pluss dagen som maales mot det."""
    return max(p.ma_vindu, p.volatilitet_vindu + 1, p.volum_vindu) + 1


def _trendforklaring(avvik: float, p: Parametre) -> str:
    """Avviket fra snittet, med saa mange desimaler at det skilles fra
    noytralsonen. Ellers kunne «+2,0 % mot MA50» staa ved en sjekk som ga +1
    (story 8.0).

    Story 9.18 (HE8, gruppens svar 17.11 kl. 13:03–13:33): «mot 50-dagers
    snitt», ikke fagforkortelsen «MA50», som resten av siden. Teksten lages
    naar siden vises, og lagres verken i basen eller i KI-grunnlaget."""
    antall = desimaler_mot_grense(avvik * 100, p.noytralsone * 100)
    return f"{tall(avvik * 100, 'maaling', antall)} mot {p.ma_vindu}-dagers snitt"


def bevegelsesdesimaler(dagens: float, avvik: float) -> int:
    """Desimalene for dagens endring og standardavviket i prosent: nok til at
    de skilles (story 8.0), og nok til at et standardavvik over 0 ikke vises
    som 0,0 (svaret kl. 12:15, 15.10, ECH3). Teksten i sjekkortet og grensene
    over skalaen bruker begge denne, saa de viser samme tall."""
    return max(desimaler_mot_grense(dagens * 100, avvik * 100), desimaler_uten_null(avvik * 100))


def _bevegelsesforklaring(dagens: float, avvik: float) -> str:
    """Dagens endring mot standardavviket, det vanlige svinget, med like
    mange desimaler paa begge, nok til at de skilles. Ville feilet hvis
    «-1,2 % mot vanlig sving på 1,2 %» sto ved en sjekk som ga -1 (story
    8.0). Gjennomgangen 11.12 av 8.42 (L15, BL13): eksempelet har ordene
    fra spørsmål 26, som teksten under."""
    antall = bevegelsesdesimaler(dagens, avvik)
    # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): ordlistas ord.
    # Teksten lages naar siden vises (sjekker_fra), og er verken i basen eller
    # i KI-grunnlaget.
    return (
        f"{tall(dagens * 100, 'maaling', antall)} mot vanlig sving på "
        f"{tall(avvik * 100, 'maaling', antall, fortegn=False)}"
    )


def _interesseforklaring(forhold: float | None, p: Parametre) -> str:
    """Volumet som forholdstall mot medianen, med saa mange desimaler (minst
    to) at det skilles fra volumfaktoren (story 2.1c, FR-706). En forskjell
    under seks desimaler regnes som stoey fra flyttallene og vises med to, som
    i desimaler_mot_grense (story 8.0).

    Mangler forholdstallet, fordi medianvolumet er 0, vises «–» med grunnen,
    aldri 0 og aldri et anslag (NFR-08). Vinduet kommer fra parametrene.
    """
    # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): ordlistas ord.
    if forhold is None:
        return f"–, det vanlige volumet de {p.volum_vindu} dagene før er 0"
    antall = desimaler_mot_grense(forhold, p.volumfaktor, minst=2)
    return f"volum {tall(forhold, 'forhold', antall)} ganger det vanlige"


def trend(kurser: list[float], p: Parametre = STANDARD) -> Sjekk:
    """Sjekk 1: sluttkurs mot glidende snitt, med noytralsone (FR-702).

    Noytralsonen er obligatorisk, ikke kosmetikk. Uten den kan signalstyrke 0
    ikke forekomme - en aksje ligger alltid enten over eller under sitt eget
    snitt - og 64 % av aksjedagene havner paa styrke 1.
    """
    snitt = sum(kurser[-p.ma_vindu :]) / p.ma_vindu
    avvik = (kurser[-1] - snitt) / snitt

    # Grensen hoerer til sonen: noeyaktig 2 % over snittet gir 0, ikke +1.
    verdi = 0 if abs(avvik) <= p.noytralsone else _fortegn(avvik)
    return Sjekk(
        navn="Trend",
        verdi=verdi,
        forklaring=_trendforklaring(avvik, p),
        maaling=avvik,
    )


def standardavvik(kurser: list[float], p: Parametre = STANDARD) -> float:
    """Standardavviket sjekk 2 maaler dagens endring mot: endringene de
    p.volatilitet_vindu dagene foer, uten dagens. Story 8.7: grafen tegner
    baandet med denne, saa den viser regelen som ble brukt (FR-202)."""
    return stdev(_endringer(kurser)[-(p.volatilitet_vindu + 1) : -1])


def medianvolum(volumer: list[float], p: Parametre = STANDARD) -> float:
    """Medianvolumet sjekk 3 maaler dagens volum mot: de p.volum_vindu dagene
    foer, uten dagens. Story 8.7: grafen tegner streken med denne."""
    return median(volumer[-(p.volum_vindu + 1) : -1])


def bevegelse(kurser: list[float], p: Parametre = STANDARD) -> Sjekk:
    """Sjekk 2: dagens endring mot aksjens egen volatilitet.

    Historikken regnes uten dagens endring. Ellers ville en stor bevegelse
    vaere med paa aa heve terskelen den selv skal maales mot, og store dager
    ville systematisk undervurdere seg selv.
    """
    endringer = _endringer(kurser)
    dagens = endringer[-1]
    avvik = standardavvik(kurser, p)

    verdi = _fortegn(dagens) if abs(dagens) > avvik else 0
    return Sjekk(
        navn="Bevegelse",
        verdi=verdi,
        forklaring=_bevegelsesforklaring(dagens, avvik),
        maaling=dagens,
        grense=avvik,
    )


def interesse(kurser: list[float], volumer: list[float], p: Parametre = STANDARD) -> Sjekk:
    """Sjekk 3: dagens volum mot eget medianvolum.

    Volum har ingen retning i seg selv, saa fortegnet foelger dagens
    kursendring: hoeyt volum paa en oppgangsdag gir +1, paa en nedgangsdag -1.

    Regelen avgjoer med forholdstallet, saa tallet som lagres, er det som
    avgjorde (story 2.1c). Er medianvolumet 0, finnes ikke forholdstallet, og
    sjekken gir 0.
    """
    dagens_volum = volumer[-1]
    median_volum = medianvolum(volumer, p)
    dagens_endring = _endringer(kurser)[-1]

    volumforhold = dagens_volum / median_volum if median_volum > 0 else None
    slaar_ut = volumforhold is not None and volumforhold > p.volumfaktor
    verdi = _fortegn(dagens_endring) if slaar_ut else 0
    return Sjekk(
        navn="Interesse",
        verdi=verdi,
        forklaring=_interesseforklaring(volumforhold, p),
        maaling=volumforhold,
    )


def nodvendige_dager(p: Parametre = STANDARD) -> int:
    """Hvor mange kursdager signalet trenger. Aksjedetaljen sier det naar
    raden har grunnen signal_ikke_regnet (FR-204, story 2.2b)."""
    return _nodvendige_dager(p)


def sjekker_fra(vurdering: Vurdering, p: Parametre = STANDARD) -> tuple[Sjekk, Sjekk, Sjekk]:
    """De tre sjekkene slik de ble lagret, med forklaringen laget av
    maalingene i raden - story 2.2b, FR-706.

    Regner ingenting paa nytt: verdiene og maalingene er radens, og
    forklaringene lages av de samme funksjonene som da signalet ble regnet,
    saa teksten er den samme. Grensene som er parametre (noytralsonen og
    volumfaktoren), kommer fra p.
    """
    return (
        Sjekk(
            navn="Trend",
            verdi=vurdering.trend,
            forklaring=_trendforklaring(vurdering.trend_avvik, p),
            maaling=vurdering.trend_avvik,
        ),
        Sjekk(
            navn="Bevegelse",
            verdi=vurdering.bevegelse,
            forklaring=_bevegelsesforklaring(vurdering.dagens_endring, vurdering.standardavvik),
            maaling=vurdering.dagens_endring,
            grense=vurdering.standardavvik,
        ),
        Sjekk(
            navn="Interesse",
            verdi=vurdering.interesse,
            forklaring=_interesseforklaring(vurdering.volumforhold, p),
            maaling=vurdering.volumforhold,
        ),
    )


def finn_styrke(sjekker: tuple[Sjekk, ...]) -> int:
    """Styrken er summen av absoluttverdiene til sjekkene (FR-703).

    Den maaler hvor kraftig sjekkene slaar ut, ikke hvor enige de er: +1 og
    -1 gir 2, ikke 0. Egen funksjon siden story 1.8, slik retningen har
    finn_retning, saa en test kan binde regelen i vurderingsdata.Vurdering
    til denne.
    """
    return sum(abs(sjekk.verdi) for sjekk in sjekker)


def finn_retning(sjekker: tuple[Sjekk, ...]) -> str:
    """Retningen leses av fortegnene til de sjekkene som ga utslag (FR-704).

    Blandet er et gyldig og informativt svar, ikke en feiltilstand.
    """
    utslag = [sjekk.verdi for sjekk in sjekker if sjekk.verdi != 0]
    if not utslag:
        return INGEN
    if all(verdi > 0 for verdi in utslag):
        return POSITIV
    if all(verdi < 0 for verdi in utslag):
        return NEGATIV
    return BLANDET


def beregn_signal(rader: list[Kursrad], p: Parametre = STANDARD) -> Signal:
    """Tre sjekker, hver +1, 0 eller -1. Ingen vekting og ingen fjerde sjekk.

    Radene er kronologiske med nyeste sist, slik Kursleser.serie gir dem.

    Serier som er for korte gir ValueError i stedet for et tall som ser
    plausibelt ut. Kallende kode avgjoer hva som vises - NFR-03 sier at
    manglende data ikke skal stoppe hovedflyten.
    """
    nodvendig = _nodvendige_dager(p)
    if len(rader) < nodvendig:
        raise ValueError(f"Trenger {nodvendig} dager for å regne signal, fikk {len(rader)}")

    kurser = _justerte_kurser(rader)
    volumer = _volumer(rader)

    sjekker = (
        trend(kurser, p),
        bevegelse(kurser, p),
        interesse(kurser, volumer, p),
    )

    styrke = finn_styrke(sjekker)
    return Signal(
        styrke=styrke,
        retning=finn_retning(sjekker),
        sjekker=sjekker,
        skiller_seg_ut=styrke >= p.terskel,
    )


def vurder(rader: list[Kursrad], dato: date, p: Parametre = STANDARD) -> Vurdering | Grunn:
    """Det som lagres for aksjen paa dato - story 2.5, FR-408, punkt 24.

    Den eneste omformingen fra Signal til Vurdering. Radene er serien
    kjoeringen selv lagret, kronologisk med nyeste sist. Er nyeste rad ikke
    fra dato, regnes ingenting, og grunnen er KURS_IKKE_FRA_DAGEN: et signal
    regnet av gaarsdagens kurs ville blitt lagret som dagens. Kan signalet
    ikke regnes, eller godtar ikke porten tallene, er grunnen
    SIGNAL_IKKE_REGNET (FR-204). Et symbol som feilet i hentingen, kjenner
    bare skallet, saa SYMBOL_FEILET settes der.

    Maalingene er tallene sjekkene ble avgjort av, uavrundet (story 2.1c):
    avviket fra snittet, dagens endring og standardavviket den maales mot,
    og volumforholdet.
    """
    if not rader or rader[-1].dato != dato:
        return Grunn.KURS_IKKE_FRA_DAGEN
    try:
        signal = beregn_signal(rader, p)
        trend_sjekk, bevegelse_sjekk, interesse_sjekk = signal.sjekker
        siste = rader[-1]
        return Vurdering(
            styrke=signal.styrke,
            retning=signal.retning,
            trend=trend_sjekk.verdi,
            bevegelse=bevegelse_sjekk.verdi,
            interesse=interesse_sjekk.verdi,
            slutt=siste.slutt,
            justert_slutt=siste.justert_slutt,
            trend_avvik=trend_sjekk.maaling,
            dagens_endring=bevegelse_sjekk.maaling,
            standardavvik=bevegelse_sjekk.grense,
            volumforhold=interesse_sjekk.maaling,
        )
    except (ValueError, ArithmeticError):
        return Grunn.SIGNAL_IKKE_REGNET
