"""Markedsoversikten - FR-101 til FR-103, FR-409.

Ren logikk. Faar en Oversiktspost per aksje fra Oversiktsleser og viser
vurderingen som er lagret, gjennom tilstand() (story 2.2b). Signalet regnes
aldri her: hentekommandoen regnet det og skrev det i vurdering (AD-17), og
siden og historikken skal aldri si hver sin ting. Gjoer ingen API-kall,
leser ingen filer og kjenner ingen HTML. Derfor kan hele fila testes uten
nett, og visningen kan byttes uten at noe her endres.

Kolonnene er de fem i FR-101 og ikke flere: selskap, sluttkurs, endring,
signalstyrke og retning. Hvor gamle dataene er, staar over tabellen og, for en
rad som er eldre enn de andre, under selskapsnavnet (story 1.4c).
"""

from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import boersdag
from boersdag import UtenforKalenderen
from justeringsdager import er_justeringsdag
from kursdata import Aksje, Kursrad
from kvotefil import Kvotelesing, er_fra_i_dag, igjen_i_dag, nye_kall_fra
from oversiktsdata import Oversiktspost
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, STANDARD, Parametre, nodvendige_dager
from tallformat import dato, fortegn, tall, ukedag
from tilstand import MED_SIGNAL, Art, Tilstand, tilstand
from vurderingsdata import Grunn, Vurdering


@dataclass(frozen=True)
class Retningsvisning:
    """De tre kanalene i FR-103.

    Alle tre er obligatoriske. Teksten baerer, symbol og farge forsterker.
    Farge alene utelukker fargeblinde, og blandet lar seg ikke uttrykke
    lesbart i farge i det hele tatt.
    """

    tekst: str
    symbol: str
    klasse: str


# Visningen bruker FR-704s ordforraad uendret. Det fantes en oversettelse her
# - Positiv ble vist som "Opp" - og den er fjernet, ikke dokumentert.
#
# Grunnen: "Opp" og "Ned" staar rett ved siden av kolonnen Endring og inviterer
# til aa lese pilen som kursbevegelse. Retningen sier noe annet - hva de tre
# sjekkene peker mot. Briefen slaar fast at signalstyrke ikke er en anbefaling
# om kjoep eller salg, og Opp/Ned lener seg mot nettopp den lesningen.
#
# Teksten bygges derfor AV konstanten, ikke ved siden av den. Da kan de to
# ikke drive fra hverandre senere.
_SYMBOL_OG_KLASSE: dict[str, tuple[str, str]] = {
    POSITIV: ("↑", "opp"),
    NEGATIV: ("↓", "ned"),
    BLANDET: ("↔", "blandet"),
    INGEN: ("–", "ingen"),
}

RETNINGSVISNING: dict[str, Retningsvisning] = {
    retning: Retningsvisning(retning, symbol, klasse) for retning, (symbol, klasse) in _SYMBOL_OG_KLASSE.items()
}

# Ikke en retning, men fravaeret av en vurdering. Se FR-101 og FR-102 om
# aksjer uten gyldig signal.
UKJENT_RETNING = Retningsvisning("Ukjent", "–", "ukjent")

# Tekstene under «–» naar raden ikke har en vurdering (story 2.2b, FR-409,
# NFR-08). Godkjent 03.10 kl. 22:30.
GRUNNTEKST: dict[Grunn, str] = {
    Grunn.SYMBOL_FEILET: "hentingen feilet",
    Grunn.KURS_IKKE_FRA_DAGEN: "ingen kurs fra dagen",
    Grunn.SIGNAL_IKKE_REGNET: "signalet kunne ikke regnes",
}
IKKE_VURDERT = "ikke vurdert"
IKKE_BOERSDAG = "ikke børsdag"
# Story 2.11: en dag etter at aksjen gikk ut av lista.
IKKE_I_LISTA = "ikke i lista"


def utenfor_kalenderen() -> str:
    """Story 2.16, spoersmaal 2 i spesifikasjonen (spoersmaal 18 i 8.20, U100):
    med aaret kalenderen begynner i, lest fra boersdag.py naar teksten brukes,
    saa teksten sier hva som skiller den fra «ikke vurdert» og foelger
    FOERSTE_AAR (gjennomgangen, VG1)."""
    return f"utenfor børskalenderen, som begynner i {boersdag.FOERSTE_AAR}"


# Datoen til nyeste kurs er etter dagens dato. Skjer bare med en klokke eller
# en kilde som tar feil, og vises da i stedet for en feilside.
ETTER_I_DAG = "datoen er etter i dag"


def les_tilstand(
    innhold: Vurdering | Grunn | None, dato: date, idag: date, ut: date | None = None
) -> tuple[Tilstand | None, str | None]:
    """Tilstanden for raden, og teksten som vises under «–».

    Teksten er None bare for en vurdering, ogsaa med styrke 0. En dato
    tilstand() ikke kan svare paa, gir ingen tilstand, bare teksten: en dato
    etter i dag sjekkes her foer kallet, og UtenforKalenderen fanges for seg.
    Andre feil fra tilstand() slipper gjennom.
    """
    if dato > idag:
        return None, ETTER_I_DAG
    try:
        utfall = tilstand(innhold, dato, idag, ut)
    except UtenforKalenderen:
        return None, utenfor_kalenderen()
    if utfall.art in MED_SIGNAL:
        return utfall, None
    if utfall.art is Art.GRUNN:
        return utfall, GRUNNTEKST[utfall.innhold]
    if utfall.art is Art.IKKE_KJOERT:
        return utfall, IKKE_VURDERT
    if utfall.art is Art.IKKE_I_LISTA:
        return utfall, IKKE_I_LISTA
    return utfall, IKKE_BOERSDAG


def grunn_med_tall(
    utfall: Tilstand | None, tekst: str | None, antall_dager: int | None, p: Parametre = STANDARD
) -> str | None:
    """Teksten under «–», med tallene når kursserien er for kort - story
    8.2a, d (gruppens svar 24.10 kl. 11:29).

    Raden og ruta i børsometeret sier hvorfor signalet ikke kunne regnes,
    med samme tall som aksjesiden: dagene serien har til og med dagen, og
    dagene signalet trenger (for_kort_serie i aksjedetalj.py). Bare når
    grunnen er «signalet kunne ikke regnes» og serien er kortere; ellers
    står teksten som før. Tallene formes av tall() i tallformat.py (regel 21).
    """
    trenger = nodvendige_dager(p)
    if (
        utfall is not None
        and utfall.art is Art.GRUNN
        and utfall.innhold is Grunn.SIGNAL_IKKE_REGNET
        and antall_dager is not None
        and antall_dager < trenger
    ):
        return f"for kort historikk: {tall(antall_dager, 'heltall')} av {tall(trenger, 'heltall')} dager"
    return tekst


# Bokstaven og feltet i Vurdering for hver sjekk, i samme rekkefoelge som
# paa aksjesiden (story 8.0e). Feltnavnet er ogsaa navnet som vises.
SJEKKBOKSTAVER = (("T", "trend"), ("B", "bevegelse"), ("I", "interesse"))


@dataclass(frozen=True)
class Rad:
    """En rad i markedsoversikten.

    tilstand er utfallet av tilstand() for datoen til nyeste kurs (FR-409).
    Har raden ingen vurdering, staar teksten under «–», og raden vises
    fortsatt - NFR-03 sier at manglende data for en aksje ikke skal stoppe
    hovedflyten.

    sist_hentet er naar symbolets serie sist ble hentet, i UTC (AD-20), fra
    kursserie gjennom Oversiktsleser (story 2.2b). erstatt_serie skriver kurs
    og kursserie i samme transaksjon (AD-5), saa en aksje med kurser har ogsaa
    en tid. None er den bare naar posten er laget uten tid, som i en test.
    """

    aksje: Aksje
    dato: date
    sluttkurs: float | None
    endring_prosent: float | None
    tilstand: Tilstand | None
    tekst: str | None
    skiller_seg_ut: bool = False
    sist_hentet: datetime | None = None
    # Story 8.17a: fra er dagen endringen for en periode er regnet fra, naar
    # serien ikke har startdagen. annen_dag er en dag valgt med «Velg dag»,
    # og tre_av_tre_siste er 3 av 3 paa siste boersdag, som gir gult ogsaa
    # da (designregler.md §3).
    fra: date | None = None
    annen_dag: bool = False
    tre_av_tre_siste: bool = False
    # Story 8.17b: linja under i Min liste, dagen man sammenligner med
    # («Sammenlign med», beslutningen 08.10 kl. 21:48). None uten.
    under: "Rad | None" = None
    # Story 2.6 (FR-407): endringen for dagen er fra en justeringsdag, så
    # sluttkursen og endringen stemmer ikke helt. Usann for en periode.
    justeringsdag: bool = False

    @property
    def vurdering(self) -> Vurdering | None:
        if self.tilstand is not None and self.tilstand.art in MED_SIGNAL:
            return self.tilstand.innhold
        return None

    @property
    def ettertid(self) -> bool:
        """Story 2.17: signalet er regnet i ettertid."""
        return self.tilstand is not None and self.tilstand.ettertid

    @property
    def styrke(self) -> int | None:
        return self.vurdering.styrke if self.vurdering else None

    @property
    def retning(self) -> Retningsvisning:
        if not self.vurdering:
            return UKJENT_RETNING
        return RETNINGSVISNING.get(self.vurdering.retning, UKJENT_RETNING)

    @property
    def ikke_vurdert(self) -> bool:
        return self.tekst == IKKE_VURDERT

    @property
    def sjekker(self) -> tuple[tuple[str, str, str], ...]:
        """T, B og I under «N av 3» (story 8.0e): bokstaven, navnet og
        verdien med fortegn, som «T +1». Lest fra den lagrede vurderingen,
        aldri regnet paa nytt (FR-101, AD-7). Tom uten vurdering, saa en rad
        med en grunn ikke viser noen."""
        if not self.vurdering:
            return ()
        return tuple((bokstav, felt, fortegn(getattr(self.vurdering, felt))) for bokstav, felt in SJEKKBOKSTAVER)


def endring_i_prosent(rader: list[Kursrad]) -> float | None:
    """Endring fra forrige boersdag, regnet paa utbyttejustert kurs (FR-101).

    Et ordinaert utbytte skal ikke se ut som et kursfall. Derfor justert kurs
    her, mens sluttkursen som vises er den ujusterte - det er den kursen
    aksjen faktisk omsettes til.
    """
    if len(rader) < 2:
        return None
    fra = rader[-2].justert_slutt
    til = rader[-1].justert_slutt
    return (til - fra) / fra * 100


def periodeendring(serie: list[Kursrad], start: date, slutt: date) -> tuple[float, date] | None:
    """Endringen i prosent fra startdagen til slutt, paa justert kurs som
    endringen for én dag (FR-101) - story 8.17a.

    Grunnlaget er raden paa startdagen. Har serien den ikke, er det foerste
    rad etter startdagen og foer slutt. Den andre verdien er dagen serien
    begynner, naar den begynner etter startdagen, saa raden kan si det, og
    ellers None: et hull i en lengre serie er ikke en kortere serie
    (gjennomgangen, ECH1 og ECH3). Er startdagen slutt, som I aar paa aarets
    foerste boersdag, er endringen 0 (ECH2). None naar serien ikke har
    slutt, eller ingen rad mellom."""
    paa_slutt = next((rad for rad in serie if rad.dato == slutt), None)
    if paa_slutt is None:
        return None
    if start == slutt:
        return 0.0, None
    fra = next((rad for rad in serie if start <= rad.dato < slutt), None)
    if fra is None:
        return None
    return endring_i_prosent([fra, paa_slutt]), (fra.dato if serie[0].dato > start else None)


def med_perioden(rader: list[Rad], serier: dict[str, list[Kursrad]], start: date) -> list[Rad]:
    """Radene med endringen for perioden, sortert etter FR-102 paa nytt -
    story 8.17a. start er dagen den foerste kursen i perioden er fra
    (perioder.foerste_kursdag fra startdagen, gruppens svar 30.10 kl. 10:45,
    ECH1), regnet fra sidens siste boersdag, den samme for alle radene og
    linja over tabellen (gjennomgangen, BH3 og ECH5). Endringen gaar til radens siste boersdag.
    Sluttkursen, signalet og «skiller seg ut» gjelder fortsatt siste
    boersdag (gruppens svar 23.10 kl. 12:35, a)."""
    nye = []
    for rad in rader:
        utfall = periodeendring(serier.get(rad.aksje.symbol, []), start, rad.dato)
        endring, fra = utfall if utfall is not None else (None, None)
        # Story 2.6: merket gjelder endringen for én dag, ikke perioden.
        nye.append(replace(rad, endring_prosent=endring, fra=fra, justeringsdag=False))
    return sorted(nye, key=_sorteringsnokkel)


def bygg_rad_for_dag(
    post: Oversiktspost,
    serie: list[Kursrad],
    dag: date,
    innhold: Vurdering | Grunn | None,
    idag: date,
    tre_av_tre_siste: bool,
    p: Parametre = STANDARD,
) -> Rad:
    """Raden for en dag valgt med «Velg dag» - story 8.17a.

    Sluttkursen og endringen er dagens, fra kursserien, og vurderingen er
    raden i vurdering for dagen, eller teksten for hvorfor den mangler.
    Signalet regnes aldri (AD-7). 2 av 3 merkes ikke for en annen dag enn
    siste boersdag, saa skiller_seg_ut er usann, og gult kommer fra siste
    boersdag (designregler.md §3)."""
    foer = [rad for rad in serie if rad.dato <= dag]
    paa_dagen = foer[-1] if foer and foer[-1].dato == dag else None
    utfall, tekst = les_tilstand(innhold, dag, idag)
    tekst = grunn_med_tall(utfall, tekst, len(foer), p)
    # Gjennomgangen (ECH7, BH2): en boersdag uten kurs for aksjen, for
    # eksempel foer serien begynner, er ikke «ikke vurdert», men uten kurs.
    if paa_dagen is None and utfall is not None and utfall.art is Art.IKKE_KJOERT:
        tekst = GRUNNTEKST[Grunn.KURS_IKKE_FRA_DAGEN]
    return Rad(
        aksje=post.aksje,
        dato=dag,
        sluttkurs=float(paa_dagen.slutt) if paa_dagen else None,
        endring_prosent=endring_i_prosent(foer[-2:]) if paa_dagen else None,
        tilstand=utfall,
        tekst=tekst,
        sist_hentet=post.hentet,
        annen_dag=True,
        justeringsdag=paa_dagen is not None and len(foer) >= 2 and er_justeringsdag(foer[-2], foer[-1]),
        tre_av_tre_siste=tre_av_tre_siste,
    )


def bygg_sammenligning(
    post: Oversiktspost,
    serie: list[Kursrad],
    dag: date,
    slutt: date,
    les_vurdering: Callable[[date], Vurdering | Grunn | None],
    idag: date,
    periode: bool,
    p: Parametre = STANDARD,
) -> Rad:
    """Linja under raden i Min liste: dagen man sammenligner med - story
    8.17b, «Sammenlign med» (beslutningen 08.10 kl. 21:48).

    slutt er radens siste boersdag, som oeverste linje viser. Ved en periode
    er dag dagen den foerste kursen i perioden er fra (_periodestart), og
    grunnlaget er raden paa dagen, eller foerste rad etter den og foer slutt,
    som periodeendring i 8.17a. Ved «Velg dag» er grunnlaget raden paa dagen,
    og uten den staar «–» og grunnen, som i oversikten.

    Sluttkursen er grunnlagets, og endringen er fra grunnlaget til slutt, paa
    justert kurs (FR-101). Vurderingen er den som er lagret for grunnlagets
    dag, lest med les_vurdering, og signalet regnes aldri (AD-7)."""
    paa_slutt = next((rad for rad in serie if rad.dato == slutt), None)
    if periode:
        grunnlag = paa_slutt if dag == slutt else next((rad for rad in serie if dag <= rad.dato < slutt), None)
    else:
        grunnlag = next((rad for rad in serie if rad.dato == dag), None)
    vist = grunnlag.dato if grunnlag is not None else dag
    utfall, tekst = les_tilstand(les_vurdering(vist), vist, idag)
    tekst = grunn_med_tall(utfall, tekst, sum(1 for rad in serie if rad.dato <= vist), p)
    if grunnlag is None and utfall is not None and utfall.art is Art.IKKE_KJOERT:
        tekst = GRUNNTEKST[Grunn.KURS_IKKE_FRA_DAGEN]
    endring = None
    if grunnlag is not None and paa_slutt is not None and grunnlag.dato <= slutt:
        endring = endring_i_prosent([grunnlag, paa_slutt])
    return Rad(
        aksje=post.aksje,
        dato=vist,
        sluttkurs=float(grunnlag.slutt) if grunnlag is not None else None,
        endring_prosent=endring,
        tilstand=utfall,
        tekst=tekst,
        sist_hentet=post.hentet,
        annen_dag=True,
    )


def egne_dager(rader: list[Rad], siste: date | None) -> dict[str, date]:
    """Symbolene med en eldre dag enn sidens siste boersdag, med dagen raden
    viser - story 8.17b (gruppens svar 03.11 kl. 14:28). Raden viser
    datoen sin, i oversikten og i Min liste."""
    if siste is None:
        return {}
    return {rad.aksje.symbol: rad.dato for rad in rader if rad.dato < siste}


def bygg_rad(post: Oversiktspost, idag: date, p: Parametre = STANDARD, antall_dager: int | None = None) -> Rad | None:
    """En rad for en aksje. None bare naar aksjen ikke har en eneste kursrad.

    En aksje uten vurdering gir en rad UTEN styrke, ikke ingen rad. Brukeren
    skal se at aksjen finnes og at vurderingen mangler, ikke at aksjen er
    borte. Endringen regnes av de to siste kursene (FR-101). Signalet regnes
    ikke: styrken og retningen er radens, og «skiller seg ut» er den lagrede
    styrken mot terskelen (FR-705).

    antall_dager er dagene i kursserien. Story 8.2a, d: med dem sier raden
    hvorfor signalet ikke kunne regnes, som aksjesiden (grunn_med_tall).
    """
    siste = post.nyeste
    if siste is None:
        return None

    utfall, tekst = les_tilstand(post.innhold, siste.dato, idag)
    tekst = grunn_med_tall(utfall, tekst, antall_dager, p)
    rader = [r for r in (post.forrige, siste) if r is not None]
    styrke = utfall.innhold.styrke if utfall is not None and utfall.art in MED_SIGNAL else None
    return Rad(
        aksje=post.aksje,
        dato=siste.dato,
        sluttkurs=float(siste.slutt),
        endring_prosent=endring_i_prosent(rader),
        tilstand=utfall,
        tekst=tekst,
        skiller_seg_ut=styrke is not None and styrke >= p.terskel,
        sist_hentet=post.hentet,
        justeringsdag=len(rader) == 2 and er_justeringsdag(*rader),
    )


def _sorteringsnokkel(rad: Rad) -> tuple[int, float]:
    """FR-102: signalstyrke fallende, absolutt kursendring som andrekriterium.

    Rader uten vurdering sorteres sist, ogsaa bak styrke 0. FR-102 sier det
    selv: «Aksjer uten gyldig signal sorteres sist, uansett kursendring.»
    (Raadet 03.10: her sto at FR-102 ikke sa hvor de hoerer hjemme.)
    """
    styrke = rad.styrke if rad.styrke is not None else -1
    endring = abs(rad.endring_prosent) if rad.endring_prosent is not None else -1.0
    return (-styrke, -endring)


def sorter_fr102(rader: list[Rad]) -> list[Rad]:
    """Radene i FR-102-rekkefoelgen, som bygg_oversikt - story 8.17a, for
    radene for en dag valgt med «Velg dag»."""
    return sorted(rader, key=_sorteringsnokkel)


def bygg_oversikt(
    poster: list[Oversiktspost], idag: date, p: Parametre = STANDARD, antall_dager: dict[str, int] | None = None
) -> list[Rad]:
    """Alle radene, sortert etter FR-102.

    Aksjer uten kurser faller ut, og navngis av uten_kurser. Hver rad faar
    symbolets egen sist_hentet (FR-101, AD-15). Antallet er det som staar i
    aksje i basen, aldri et fast tall. antall_dager er dagene i kursserien
    per symbol, for grunnen med tall (story 8.2a, d).
    """
    dager = antall_dager or {}
    rader = [
        rad for rad in (bygg_rad(post, idag, p, dager.get(post.aksje.symbol)) for post in poster) if rad is not None
    ]
    return sorted(rader, key=_sorteringsnokkel)


def uten_kurser(poster: list[Oversiktspost]) -> list[Aksje]:
    """Aksjene i aksje som ikke har en eneste kursrad (FR-101). Siden viser
    navnet med lenke til aksjesiden (gruppens svar 23.10 kl. 09:24, b)."""
    return [post.aksje for post in poster if post.nyeste is None]


# Story 8.2a, b (U23, gruppens svar 24.10 kl. 11:34 og 11:35): teksten under
# «–» i raden for en aksje uten en eneste kurs.
# Gjennomgangen 24.10 (BH13): et annet navn enn UTEN_DATA i boersometer.py,
# som har stor forbokstav.
# Story 8.26 (gruppens ønske 11.11 kl. 17:44, tillegg 2): sier hvorfor, som
# «for kort historikk». Var «uten data».
UTEN_DATA_TEKST = "ingen kurser ennå"
# Story 8.26 (gruppens svar 11.11 kl. 17:47, tillegg 3): en aksje som venter
# på hentingen etter «Følg», står nederst i tabellen som radene uten kurser.
VENTER_TEKST = "venter på henting"


@dataclass(frozen=True)
class RadUtenData:
    """Raden for en aksje uten en eneste kurs - story 8.2a, b (U23).

    Hver aksje i lista har en rad, så tallet i overskriften stemmer med
    tabellen. Raden står nederst, som Varde Systemer i demoen: navnet som
    lenke, «–» i hver kolonne og «uten data». Den har de feltene malen og
    sorteringen leser, uten verdier, så den står sist i FR-102 og i hver
    sortering på en kolonne med tall. Den har ingen dato og ingen tid, og
    er derfor ikke med blant radene datoen og tidspunktet på siden regnes av.
    """

    aksje: Aksje
    tekst: str = UTEN_DATA_TEKST
    sluttkurs: None = None
    endring_prosent: None = None
    tilstand: None = None
    dato: None = None
    sist_hentet: None = None
    skiller_seg_ut: bool = False
    vurdering: None = None
    styrke: None = None
    ikke_vurdert: bool = False
    sjekker: tuple = ()
    retning: Retningsvisning = UKJENT_RETNING
    # Story 8.26 (tillegg 3): aksjen venter på hentingen. Story 8.34: den
    # har en aksjeside som sier det, så navnet er en lenke som de andre.
    venter: bool = False


def rader_uten_data(poster: list[Oversiktspost]) -> list[RadUtenData]:
    """En RadUtenData per aksje uten kurser, i rekkefølgen i lista."""
    return [RadUtenData(aksje) for aksje in uten_kurser(poster)]


def rader_som_venter(oensker: list[tuple[str, str, str]], i_lista: set[str]) -> list[RadUtenData]:
    """Story 8.26 (tillegg 3): en rad per aksje som venter på hentingen etter
    «Følg», (symbol, navn, bransje) i rekkefølgen ønskene kom, uten dem som
    alt står i lista."""
    return [
        RadUtenData(Aksje(symbol, symbol, navn, sektor), tekst=VENTER_TEKST, venter=True)
        for symbol, navn, sektor in oensker
        if symbol not in i_lista
    ]


def har_kurs(serie: list[Kursrad], dag: date) -> bool:
    """Om aksjen har kurs for dagen. Story 8.34 (gruppens svar 06.12 kl.
    22:52): tellingen bak «x av N gikk bedre enn indeksen» (hovedindeks.py),
    som overskriften på oversikten også bruker, så de to tallene er like for
    siste børsdag og med «Vis dagen» (gruppens svar 07.12 kl. 08:45, GT3)."""
    return any(rad.dato == dag for rad in serie)


@dataclass(frozen=True)
class MaalteAksjer:
    """Story 8.34 (gruppens svar 06.12 kl. 22:52): hvor mange aksjer som ble
    målt dagen siden viser, og hvorfor det er færre enn appen følger. maalt
    er M i «N av M aksjer skilte seg ut», foelger er aksjene i lista og dem
    som venter på hentingen, altså radene i tabellen («Tabellen har N
    aksjer.»), og forklaring er linja under overskriften, None
    når alt er målt. Story 8.39 (spørsmål 6, gruppens svar 10.12 kl. 20:00):
    grunner er andre setning i forklaringen alene, som Børsometer viser,
    fordi tabellen der ikke har aksjene som venter."""

    maalt: int
    foelger: int
    venter: int
    mangler_kurs: int
    forklaring: str | None
    grunner: str | None = None


def maalte_aksjer(serier: list[list[Kursrad]], dag: date | None, venter: int = 0) -> MaalteAksjer:
    """Teller aksjene som ble målt dagen siden viser - story 8.34. serier er
    kursserien for hver aksje i lista, tom for en aksje uten kurser, og venter
    er antallet aksjer som venter på hentingen etter «Følg». En aksje er målt
    når den har kurs for dagen (har_kurs), samme telling som «x av
    N gikk bedre enn indeksen», så de to tallene er like når serier er aksjene
    i lista og dag er siste børsdag. Følger appen
    flere enn de målte, sier forklaringen hvorfor, med grunnene som ikke er
    0: «Tabellen har 16 aksjer. 2 har ikke tall fredag: 1 venter på henting,
    1 mangler kurs.» Regelen står bare her, så oversikten og andre sider som
    viser tallene, sier det samme."""
    maalt = sum(har_kurs(serie, dag) for serie in serier) if dag is not None else 0
    mangler_kurs = len(serier) - maalt
    foelger = len(serier) + venter
    grunner = [
        f"{antall} {grunn}"
        for antall, grunn in ((venter, "venter på henting"), (mangler_kurs, "mangler kurs"))
        if antall
    ]
    forklaring = setningen = None
    if grunner and dag is not None:
        # Gruppens svar 07.12 kl. 08:45 (GT4, BL2): «Tabellen har 16 aksjer.»,
        # ikke «Appen følger 16.», som sprikte med «appen følger 15 nå, 16
        # etter neste henting» under tabellen og kunne leses som «16.1».
        aksjer = "aksje" if foelger == 1 else "aksjer"
        setningen = f"{foelger - maalt} har ikke tall {ukedag(dag)}: {', '.join(grunner)}."
        forklaring = f"Tabellen har {foelger} {aksjer}. {setningen}"
    return MaalteAksjer(maalt, foelger, venter, mangler_kurs, forklaring, setningen)


def sidens_tidsstempel(rader: list[Rad]) -> datetime | None:
    """Det eldste sist_hentet blant radene som vises (FR-101).

    Det eldste og ikke det nyeste: med en fersk rad og fjorten foreldede
    ville det nyeste faatt hele siden til aa se fersk ut. None uten rader.
    """
    tider = [rad.sist_hentet for rad in rader if rad.sist_hentet is not None]
    return min(tider) if tider else None


def sidens_dato(rader: list[Rad]) -> date | None:
    """Den eldste datoen blant radene som vises (story 8.0).

    Samme prinsipp som sidens_tidsstempel og FR-101 («Hvor gamle dataene
    er»): siden skal aldri se ferskere ut enn den er, og datoen skal ikke
    avhenge av sorteringen. Foer 8.0 sto datoen til den foerste raden, altsaa
    den med sterkest signal. None uten rader.

    Story 8.34 (gruppens svar 07.12 kl. 08:45, GT2): overskriften og linja
    under på oversikten bruker ikke lenger denne, men tabellens siste dag,
    den tallene og forklaringslinja gjelder (app.sidens_siste). Regelen
    gjelder fortsatt kursdagen bak «nye kurser fra …» i stripa.
    """
    return min((rad.dato for rad in rader), default=None)


def ingen_skilte_seg_ut(rader: list[Rad]) -> bool:
    """Skal oversikten si at ingen aksjer skilte seg ut? - story 8.0c.

    Ja naar minst én rad har en vurdering og ingen rad har styrke paa
    terskelen eller mer (FR-705). Uten en eneste vurdering sier setningen
    ingenting sant, og da staar den ikke (tillegget 05.10).
    """
    vurdert = [rad for rad in rader if rad.styrke is not None]
    return bool(vurdert) and not any(rad.skiller_seg_ut for rad in vurdert)


def del_i_to(rader: list[Rad]) -> tuple[list[Rad], list[Rad]]:
    """Radene som skilte seg ut, og de oevrige - story 8.0e.

    Delingen er skiller_seg_ut, altsaa den lagrede styrken mot terskelen i
    Parametre (FR-705). Rekkefoelgen fra bygg_oversikt beholdes, saa hver del
    er sortert etter FR-102. Rader uten vurdering havner i de oevrige.
    """
    ut = [rad for rad in rader if rad.skiller_seg_ut]
    oevrige = [rad for rad in rader if not rad.skiller_seg_ut]
    return ut, oevrige


# Story 8.15: kolonnene som kan sorteres ved klikk, med navnet i linja over
# tabellen («Sortert på endring, synkende») og retningen ved første klikk.
# Svar 1: synkende først, størst først. Svar 2 (8.15) ga Retning i alfabetisk
# rekkefølge. Story 8.37c (del 2, steg 8; gruppens svar 07.12 kl. 10:20, rådet
# anbefalte det): Positiv, Blandet, Negativ, Ingen, med Positiv først ved
# første klikk. Ukjent står sist i begge retninger, som før (FR-102).
# Story 8.15b (gruppens svar 18.10 kl. 22:06): Selskap sorteres A til Å
# først, i den norske rekkefølgen fra _navn.
SYNKENDE = "synkende"
STIGENDE = "stigende"
SORTERBARE: dict[str, tuple[str, str]] = {
    "selskap": ("selskap", STIGENDE),
    "kurs": ("sluttkurs", SYNKENDE),
    "endring": ("endring", SYNKENDE),
    "signal": ("signalstyrke", SYNKENDE),
    "retning": ("retning", STIGENDE),
}
RETNINGSGRUPPER = (POSITIV, BLANDET, NEGATIV, INGEN)


@dataclass(frozen=True)
class Sortering:
    """Kolonnen og retningen fra adressen - story 8.15.

    fra_adressen gir None for alt den ikke kjenner, også en kolonne uten
    retning. Da gjelder FR-102, og siden feiler ikke."""

    kolonne: str
    orden: str

    def __post_init__(self) -> None:
        # Gjennomgangen (BH9): en Sortering laget direkte, for eksempel i
        # Min liste (8.3), kan ikke ha en kolonne navn og neste_orden ikke
        # kjenner.
        if self.kolonne not in SORTERBARE or self.orden not in (SYNKENDE, STIGENDE):
            raise ValueError(f"ukjent sortering: {self.kolonne!r}, {self.orden!r}")

    @classmethod
    def fra_adressen(cls, kolonne: str | None, orden: str | None) -> "Sortering | None":
        if kolonne in SORTERBARE and orden in (SYNKENDE, STIGENDE):
            return cls(kolonne, orden)
        return None

    @property
    def navn(self) -> str:
        return SORTERBARE[self.kolonne][0]


def neste_orden(kolonne: str, valgt: Sortering | None) -> str:
    """Retningen et klikk på kolonnen gir: den motsatte når kolonnen er
    valgt, ellers første klikk (svar 1 og 2)."""
    if valgt is not None and valgt.kolonne == kolonne:
        return STIGENDE if valgt.orden == SYNKENDE else SYNKENDE
    return SORTERBARE[kolonne][1]


def _verdi(rad: Rad, kolonne: str) -> float | int | str | None:
    """Verdien raden sorteres på, eller None når den mangler. Endring er i
    prosent med fortegn (FR-101, svar 1). Retning er plassen i RETNINGSGRUPPER, og
    Ukjent har ingen. Selskap er navnet i norsk rekkefølge (story 8.15b)."""
    if kolonne == "selskap":
        return _navn(rad)
    if kolonne == "kurs":
        return rad.sluttkurs
    if kolonne == "endring":
        return rad.endring_prosent
    if kolonne == "signal":
        return rad.styrke
    if rad.vurdering is None or rad.vurdering.retning not in RETNINGSGRUPPER:
        return None
    return RETNINGSGRUPPER.index(rad.vurdering.retning)


# Gjennomgangen (ECH4): navnet ved lik verdi sorteres i norsk alfabet, med
# Æ, Ø og Å etter Z, og uten forskjell på store og små bokstaver.
_NORSK = str.maketrans({"æ": "{", "ø": "|", "å": "}"})


def _navn(rad: Rad) -> str:
    return rad.aksje.navn.casefold().translate(_NORSK)


def sorter(rader: list[Rad], sortering: Sortering | None) -> list[Rad]:
    """Radene sortert på kolonnen - story 8.15.

    Først FR-102 og så navnet, så lik verdi alltid står likt. Så kolonnen,
    der bare den snus. Rader uten verdi står sist i begge retninger. Uten
    sortering er rekkefølgen den samme som før, FR-102 fra bygg_oversikt.
    Story 8.2a, e (gruppens svar 24.10 kl. 11:39): ruten kaller den for hele
    lista, med radene uten data, så tabellen er én liste uten delene. Før
    kalte den den for hver del etter del_i_to (tillegget 13.10)."""
    if sortering is None:
        return list(rader)
    grunn = sorted(rader, key=lambda rad: (_sorteringsnokkel(rad), _navn(rad)))
    med = [rad for rad in grunn if _verdi(rad, sortering.kolonne) is not None]
    # Gjennomgangen 24.10 (ECH3): radene uten data sist blant dem uten verdi,
    # også når en rad med kurs har samme nøkkel i FR-102.
    uten = sorted(
        (rad for rad in grunn if _verdi(rad, sortering.kolonne) is None), key=lambda rad: isinstance(rad, RadUtenData)
    )
    # Gjennomgangen (BH8): sort er stabil også med reverse=True, så lik
    # verdi beholder rekkefølgen fra grunn, FR-102 og navnet, i begge
    # retninger. Snus grunn eller nøkkelen i stedet, går det tapt.
    med.sort(key=lambda rad: _verdi(rad, sortering.kolonne), reverse=sortering.orden == SYNKENDE)
    return med + uten


def antall_vurdert(rader: list[Rad]) -> int:
    """Hvor mange rader som har en vurdering - story 8.0c, svar 3 paa
    BH1/ECH2. Siden sier «N av M aksjer ble vurdert.» naar det er faerre
    enn alle."""
    return sum(1 for rad in rader if rad.styrke is not None)


def eldre_enn_nyeste(rader: list[Rad]) -> set[str]:
    """Symbolene som skal vise sitt eget tidsstempel under selskapsnavnet.

    Det er radene som er eldre enn den nyeste. Er alle like ferske, er
    mengden tom, og bare sidens tidsstempel vises.
    """
    tider = [rad.sist_hentet for rad in rader if rad.sist_hentet is not None]
    if not tider:
        return set()
    nyeste = max(tider)
    return {rad.aksje.symbol for rad in rader if rad.sist_hentet is not None and rad.sist_hentet < nyeste}


NORSK_TID = ZoneInfo("Europe/Oslo")


def norsk_tid(tid: datetime, i_aar: int) -> str:
    """Et tidspunkt som «24.09 kl. 20.05» i norsk tid (AD-20, story 8.0c).

    Modellen har UTC; soneskiftet skjer foerst her, i visningen. Europe/Oslo
    og ikke en fast forskyvning, saa sommer- og vintertid begge blir riktige.
    Datoen formes av dato() i tallformat.py (regel 21), med aar bare naar
    aaret er et annet enn i_aar, aaret i dag fra app.idag(). i_aar er
    paakrevd, saa en kaller ikke kan miste aaret uten aa merke det.
    """
    lokal = tid.astimezone(NORSK_TID)
    return f"{dato(lokal.date(), i_aar)} kl. {lokal:%H.%M}"


def oppdatert(tid: datetime, i_aar: int) -> str:
    """Tidspunktet i stripa: «tirsdag 13.10 kl. 22.15» - story 8.0d.

    Ukedagen er dagen i norsk tid, som datoen og klokkeslettet fra
    norsk_tid. En henting kl. 22.30 UTC en torsdag om sommeren er fredag i
    Norge, og ukedagen sier fredag.
    """
    return f"{ukedag(tid.astimezone(NORSK_TID).date())} {norsk_tid(tid, i_aar)}"


def grensen_som_tekst() -> str:
    """TIDSGRENSE slik stripa og hjelpen viser den: «kl. 22», eller
    «kl. 21.30» med minutter (gjennomgangen av 8.19, ECH7)."""
    grense = boersdag.TIDSGRENSE
    return f"kl. {grense.hour}" if not grense.minute else f"kl. {grense:%H.%M}"


@dataclass(frozen=True)
class Kallgrunnlag:
    """Story 2.28 del 2 (B7, B8): det stripa trenger for aa vite om kallene
    rekker. lesing er den siste lesingen av kvoten. behov er kallene kveldens
    henting trenger, med oenskene som venter, og behov_foer_kvelden er de for
    lista som den er. nyeste_kursdag er den nyeste blant aksjene i lista.
    forrige_uten_vurdering er om forrige boersdag ikke har noen vurdering, saa
    en henting foer TIDSGRENSE henter den (del 1)."""

    lesing: Kvotelesing
    behov: int
    behov_foer_kvelden: int
    nyeste_kursdag: date
    forrige_uten_vurdering: bool


def _kallene_rekker_ikke(kursdag: date, naa: datetime, kall: Kallgrunnlag) -> str | None:
    """Teksten naar kvoten eller del 1 endrer det neste_henting sier, ellers
    None. Reiser UtenforKalenderen som neste_henting."""
    idag = boersdag.norsk_dato(naa)
    igjen = igjen_i_dag(kall.lesing, naa)
    senere = f"nye kurser tidligst etter {nye_kall_fra(naa)}, når det er nye kall"
    if boersdag.er_boersdag(idag) and naa.astimezone(boersdag.OSLO).time() < boersdag.TIDSGRENSE:
        if kall.forrige_uten_vurdering and kursdag < boersdag.forrige_boersdag(idag):
            return "nye kurser kan hentes nå" if igjen >= kall.behov_foer_kvelden else senere
        # Foer midnatt GMT, kl. 01 eller 02 norsk tid, er kvoten gaarsdagens,
        # og kvelden har nye kall.
        samme_doegn = naa.astimezone(timezone.utc).date() == idag
        if samme_doegn and igjen < kall.behov:
            return (
                f"{tall(igjen, 'heltall')} kall igjen i dag, og kveldens henting trenger {tall(kall.behov, 'heltall')}. "
                f"Dagens kurser kommer tidligst ved neste henting etter {nye_kall_fra(naa)}."
            )
        return None
    if boersdag.neste_henting(kursdag, naa) is not None:
        return None
    # Har noen av aksjene dagen, henter et nytt forsoek bare de som mangler
    # (2.3b), og det holder med ett kall.
    # Story 8.57 (ECH1 i gjennomgangen av 2.28 del 2): hentingen tar oenskene
    # bare paa en boersdag, saa en dag boersen er stengt, teller de ikke.
    trenger = kall.behov if boersdag.er_boersdag(idag) else kall.behov_foer_kvelden
    behov = 1 if kall.nyeste_kursdag >= boersdag.innevaerende_boersdag(idag) else trenger
    return senere if igjen < behov else None


def kallene_er_brukt_tekst(lesing: Kvotelesing | None, naa: datetime) -> str | None:
    """Story 2.28 del 2 (svar 3c, B4): tallet i stripa, bare naar dagens kall i
    GMT er brukt opp."""
    if lesing is None or not er_fra_i_dag(lesing, naa) or igjen_i_dag(lesing, naa) > 0:
        return None
    # Gjennomgangen av del 2, AK1: tallene etter regel 21, som «100 000».
    return f"alle {tall(lesing.grense, 'heltall')} kall er brukt, nye fra {nye_kall_fra(naa)}"


def kallene_tekst(lesing: Kvotelesing | None, naa: datetime) -> str:
    """Story 2.28 del 2 (B3): kallene i Innstillinger. En lesing fra et
    tidligere doegn i GMT vises aldri som dagens."""
    if lesing is None:
        return "Kallene er ikke sjekket ennå. De sjekkes ved neste henting."
    sjekket = lesing.sjekket.astimezone(boersdag.OSLO)
    if not er_fra_i_dag(lesing, naa):
        dagen = f"{ukedag(sjekket.date())} {dato(sjekket.date(), boersdag.norsk_dato(naa).year)}"
        return f"Kallene er ikke sjekket i dag. Sist sjekket {dagen} kl. {sjekket:%H.%M}."
    return (
        f"{tall(lesing.brukt, 'heltall')} av {tall(lesing.grense, 'heltall')} kall brukt i dag "
        f"(sist sjekket kl. {sjekket:%H.%M}). "
        f"Nye kall fra {nye_kall_fra(naa)}."
    )


def neste_henting_tekst(kursdag: date, naa: datetime, kall: Kallgrunnlag | None = None) -> str | None:
    """Story 8.19 (U60): det som staar bak «Oppdatert …» i den ekte
    versjonen, naar nye kurser tidligst kan hentes. kursdag er den siste
    kursdagen i basen, den eldste blant aksjene i lista, som sidens_dato
    (spoersmaal 10). «i kveld» og «i morgen» naar dagen er i dag eller i
    morgen, ukedagen innen tre dager, og ellers ukedagen og datoen. None naar
    kalenderen ikke dekker dagen (NFR-08). Med kall (story 2.28 del 2) sier
    den ogsaa naar kallene ikke rekker; uten er teksten som foer."""
    # Gjennomgangen (ECH4): noe annet enn en dato gir aldri en tekst.
    if not isinstance(kursdag, date) or isinstance(kursdag, datetime):
        return None
    try:
        if kall is not None and (tekst := _kallene_rekker_ikke(kursdag, naa, kall)):
            return tekst
        dag = boersdag.neste_henting(kursdag, naa)
    except UtenforKalenderen:
        return None
    if dag is None:
        return "nye kurser kan hentes nå"
    kl = grensen_som_tekst()
    naar, foran = _dagen_som_tekst(dag, boersdag.norsk_dato(naa))
    return f"nye kurser fra {naar} {kl}" if foran else f"nye kurser fra {kl} {naar}"


# Story 2.28 del 2 (1b): fredag til mandag er tre dager og gir bare ukedagen.
DAGER_UTEN_DATO = 3


def _dagen_som_tekst(dag: date, idag: date) -> tuple[str, bool]:
    """Dagen slik stripa og statusene skriver den, og om den staar foran
    klokkeslettet: «i kveld» og «i morgen» staar etter, og ukedagen, eller
    ukedagen og datoen, staar foran (story 8.19 og 9.27). Datoen er med naar
    dagen er mer enn DAGER_UTEN_DATO fram (story 2.28 del 2, gruppens svar
    23.12 kl. 22:48, 1b). Foer det var grensen en uke."""
    dager = (dag - idag).days
    if dager == 0:
        return "i kveld", False
    if dager == 1:
        return "i morgen", False
    if dager <= DAGER_UTEN_DATO:
        return ukedag(dag), True
    return f"{ukedag(dag)} {dato(dag, idag.year)}", True


def oensket_hentes_tekst(naa: datetime) -> str:
    """Story 9.27 (spoersmaal 3 i 9.25, gruppens svar 23.11 kl. 14:49): naar
    hentingen tidligst tar et oenske fra siden, i statusene i «Dine egne
    aksjer» og «Følg en aksje» og de andre stedene som sier naar en aksje
    tas inn eller ut: «i kveld etter kl. 22» paa en boersdag til kl. 23:45
    (story 2.28 del 2, AK14), og ellers neste boersdag, som «i morgen
    etter kl. 22» en soendag eller «mandag etter kl. 22» en loerdag. Dagen
    regnes i boersdag.neste_henting_av_oensket og skrives som i stripa.
    Dekker kalenderen ikke dagen, staar bare klokkeslettet (NFR-08)."""
    kl = grensen_som_tekst()
    try:
        dag = boersdag.neste_henting_av_oensket(naa)
    except UtenforKalenderen:
        return f"etter {kl}"
    naar, _ = _dagen_som_tekst(dag, boersdag.norsk_dato(naa))
    return f"{naar} etter {kl}"


def kursene_kommer_tekst(inn: date, naa: datetime) -> str:
    """Story 9.28 (AA1 i 9.27, gruppens svar 23.11 kl. 23:27): naar kursene
    kommer for en egen aksje som er tatt inn uten kurser og ikke er forsoekt
    hentet (valg.ikke_forsoekt). inn er dagen den kom inn. Kveldens kall var
    brukt da, saa kursene kommer tidligst ved hentingen dagen etter, skrevet
    som i 9.27: «i morgen etter kl. 22» samme kveld, og «i kveld etter
    kl. 22» fra dagen etter og til kursene er hentet.

    Gjennomgangen (ECH1): dagen etter, ikke neste boersdag. Kveldsjobben gaar
    hver dag, og en dag boersen er stengt, henter et nytt forsoek aksjen som
    mangler kursen for forrige boersdag, med den nye dagens kall
    (nytt_forsoek i fetch_prices). En aksje som tas inn en fredag kveld, faar
    derfor kursene loerdag kveld, ikke mandag. Ingen dag slaas opp i
    kalenderen, saa NFR-08 er ikke i spill.

    Story 2.28 del 2 (svar 3a, 23.12 kl. 21:42): fra SISTE_KJOERING gaar ingen
    ny kjoering den dagen, saa det er tidligst dagen etter."""
    idag = boersdag.norsk_dato(naa)
    tidligst = idag
    if naa.astimezone(boersdag.OSLO).time() >= boersdag.SISTE_KJOERING:
        tidligst += timedelta(days=1)
    naar, _ = _dagen_som_tekst(max(inn + timedelta(days=1), tidligst), idag)
    return f"{naar} etter {grensen_som_tekst()}"
