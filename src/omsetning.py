"""Maalingen av omsetning - story 2.13, FR-413, NFR-01, AD-6, AD-16.

Et eget valg i hentekommandoen: fetch_prices.py --maal-omsetning. Jobben fra
2.3d kjoerer det etter hentingen hver kveld (avgjoerelsen 28.10 kl. 22:17).
Det maaler median omsetning for de neste aksjene i lista over Oslo Boers
(malinger.md §40) med alle kallene som er igjen av dagens i GMT, og bruker
aldri bonuskvoten (NFR-01, beslutningen 08.10 kl. 08:06).

Utvalget og rekkefoelgen er de fra §50-§52: «Common Stock» i lista, i
rekkefoelgen i fila, som ikke er maalt, og uten aksjene i appens liste. Naar
alle er maalt, kommer den eldste maalingen foerst (avgjoerelsen kl. 22:17, c).
Maalt er en aksje med en rad i tabellen omsetning, eller en av de 214 som
er rangert i malinger.md (MAALT_I_MALINGER).

Hentingen og nye forsoek faar kallene foerst (b): mangler en aksje i lista
kursen for boersdagen, stopper valget med 0 kall, saa kallene staar til et
nytt forsoek. Paa en boersdag foer hentingen er det dagens kurs som mangler.
Fra kl. 23:45 i Oslo, jobbens siste kjoering, gaar maalingen likevel med
kallene som er igjen etter de nye forsoekene (avgjoerelsen kl. 23:19, d).
Story 2.4 (gruppens svar 10.11 kl. 15:30): mangler bare hovedindeksen
boersdagen, venter maalingen paa samme maate, fordi en ny kjoering av
hentingen da henter indeksen alene med ett kall.

Kvoten leses med /api/user (gratis) foer og etter hvert kall, som i §51.
Valget stopper hvis extraLimit endrer seg, hvis apiRequestsDate ikke er
dagens dato i GMT etter et kall, eller hvis datoen i GMT skifter underveis.
Foer foerste kall er en tidligere dato 0 brukt i dag (regel 15), saa valget
ogsaa gaar paa dager uten henting.

Denne modulen gjoer ingen nettkall selv. hent og les_kvote gis inn av main i
fetch_prices.py, som har de to nettfunksjonene (AD-2), og testene gir falske
(AD-8). Raadataene skrives til data/raa/ foer radene i basen (AD-6), og
utskriften har verken kurser, volumer eller medianene.

Story 2.13b (gruppens svar 10.11 kl. 13:48 og 16:31): med med_bonus maales
bare aksjene uten en rad i tabellen omsetning, i samme rekkefoelge, med
kallene som er igjen av dagens og saa bonuskvoten, og valget stopper foer
extraLimit blir under BONUSGULV. De 214 i malinger.md har ingen tall i basen
og regnes da ikke som maalt. Uten med_bonus er alt som foer, og bonuskvoten
brukes aldri.

Story 2.20 (gruppens svar 06.12 kl. 11:22 og 20:40): loerdag og soendag, etter
datoen i Oslo naar valget starter, maales foerst gruppa: de valg.KVOTE
kandidatene med hoeyest median i sin siste rad fra foer helgen. Helgen
begynner loerdag kl. 00:00 i Oslo. Gruppa velges bare av radene fra foer
helgen, saa den er den samme loerdag og soendag. Loerdagsmaalingen er
fullfoert naar hver aksje i gruppa har en rad fra helgen, med eller uten feil,
og soendag er reserven: da maales bare de i gruppa som mangler en slik rad.
Resten maales som foer, og boersdagene og med_bonus er uendret.

Story 2.30 (gruppens svar 28.12 kl. 12:18): det samme gjelder hver dag boersen
er stengt, ogsaa en hverdag. En sammenhengende stengt periode er en: gruppa
velges av radene fra foer perioden og maales en gang i den, og en vanlig helg
er en slik periode. Hentingen faar kallene foerst til 23:45, som foer.
"""

import json
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Callable

import hentelaas
import lagring_sqlite

# Story 2.20: KVOTE leses som valg.KVOTE naar maalingen gaar, ikke som et eget
# tall her.
import valg
from boersdag import OSLO, SISTE_KJOERING, UtenforKalenderen, innevaerende_boersdag, neste_boersdag, norsk_dato

# Lista over aksjene paa Oslo Boers fra §40. Svaret paa S1 (10.12 kl. 00:05):
# fila og datoen staar i boerslista.py, som webserveren kan importere. Story
# 8.46: fila er den nyeste under data/ (boerslista.listefil), og main i
# fetch_prices.py gir den inn.
from boerslista import boerslista_dato  # noqa: F401
from fetch_prices import (
    BASEFEIL,
    Kvotefoelger,
    UlesbarKvote,
    _aapne_for_sjekken,
    _uten_noekkel,
    indeksen_mangler,
    les_kvotetall,
    lista_fra_basen,
    manglende_i_basen,
    nekt_demobase,
)
from indeksdata import HOVEDINDEKS
from kursdata import AKSJEUNIVERS, Aksje

# Story 8.11b: utregningen staar i omsetningsregning.py, saa webserveren kan
# bruke den uten aa importere fetch_prices (AD-10). Navnene importeres her
# som foer.
from omsetningsregning import MAANEDER, Maaling, _tall, regn_ut, vindu  # noqa: F401

AKSJETYPE = "Common Stock"

PREFIKS = "omsetning"

# Jobbens siste kjoering er boersdag.SISTE_KJOERING. Fra da stopper ikke en
# manglende kurs maalingen (avgjoerelsen 28.10 kl. 23:19, d).

# Story 2.13b: saa mange kall staar alltid igjen i bonuskvoten med med_bonus.
BONUSGULV = 200
# Story 2.13b (gjennomgangen, ECH1): startes valget foer kl. 06:00 i Oslo,
# gjelder boersdagen foer, saa kjoeringen etter midnatt maaler til kvelden foer.
KL_06 = time(6, 0)
# Story 2.13b (gjennomgangen, ECH2): saa mange feil paa rad som ikke er 404,
# stopper valget, saa bonuskvoten ikke brukes paa kall som feiler.
FEIL_PAA_RAD = 3

# De 214 som er rangert i malinger.md: paragrafen, datoen i overskriften til
# paragrafen og symbolene som ble maalt der («Maalt i» i «Alle 206, rangert»
# i §50, og tabellene i §51 og §52). tests/test_omsetning.py holder dem like.
MAALT_I_MALINGER: dict[int, tuple[date, tuple[str, ...]]] = {
    15: (date(2026, 10, 2), ("AKER", "BWLPG", "KMAR", "STB", "SUBC")),
    16: (
        date(2026, 10, 3),
        (
            "AUTO",
            "BNOR",
            "CMBTO",
            "DOFG",
            "HAFNI",
            "HAUTO",
            "MING",
            "NAS",
            "NOD",
            "OET",
            "PROT",
            "SB1NO",
            "SBNOR",
            "SPOL",
            "TGS",
            "TOM",
            "VEI",
            "VEND",
            "WAWI",
            "WWI",
        ),
    ),
    17: (
        date(2026, 10, 3),
        ("AKRBP", "DNB", "DNO", "EQNR", "FRO", "GJF", "KOG", "MOWI", "MPCC", "NHY", "ORK", "SALM", "TEL", "VAR", "YAR"),
    ),
    18: (
        date(2026, 10, 4),
        (
            "AFG",
            "AKSO",
            "ATEA",
            "BORR",
            "BRG",
            "BWE",
            "CADLR",
            "CAPT",
            "COSH",
            "ELK",
            "ENTRA",
            "EPR",
            "KIT",
            "NONG",
            "NORCO",
            "ODL",
            "SCATC",
            "SNI",
            "SOMA",
            "SWON",
        ),
    ),
    20: (date(2026, 10, 5), ("AUSS", "BAKKA", "GSF", "LSG", "SALME")),
    21: (date(2026, 10, 6), ("AFK", "AKBM", "BONHR", "NORBT", "ODF")),
    23: (date(2026, 10, 7), ("B2I", "ELO", "HSHP", "SATS", "SNTIA")),
    24: (date(2026, 10, 8), ("BWO", "LINK", "PEXIP", "PLSV", "RING")),
    26: (date(2026, 10, 9), ("ENH", "KCC", "MORG", "SOAG", "SOFF")),
    27: (
        date(2026, 10, 10),
        (
            "AKVA",
            "BEWI",
            "BOUV",
            "ELMRA",
            "ENDUR",
            "GKP",
            "HELG",
            "HEX",
            "KID",
            "MAS",
            "MEDI",
            "MORLD",
            "NAPA",
            "NSKOG",
            "PARB",
            "PEN",
            "SEA1",
            "SMOP",
            "ZAP",
        ),
    ),
    28: (date(2026, 10, 12), ("CLOUD", "MULTI", "NEL", "OKEA", "SNM")),
    29: (date(2026, 10, 14), ("ABG", "ACR", "BOHUS", "CAMBI", "VTURA")),
    30: (date(2026, 10, 15), ("AKAST", "ANDF", "CRNA", "GENO", "ROGS")),
    33: (date(2026, 10, 16), ("BRUT", "POL", "SBO")),
    35: (
        date(2026, 10, 17),
        (
            "AGLX",
            "ARCH",
            "BINT",
            "DVD",
            "ENVIP",
            "HUNT",
            "INSTA",
            "IWS",
            "KOA",
            "NOL",
            "NORAM",
            "NORDH",
            "NRC",
            "OMC",
            "OTL",
            "PLT",
            "REACH",
            "SKUE",
            "TRMED",
            "ZAL",
        ),
    ),
    36: (
        date(2026, 10, 18),
        (
            "APR",
            "BMA",
            "DFENS",
            "ISLAX",
            "JACK",
            "JAREN",
            "MDATA",
            "MGN",
            "NKR",
            "NOAP",
            "NOHAL",
            "NTI",
            "OTEC",
            "PHO",
            "PNOR",
            "PRS",
            "PYRUM",
            "SNOR",
            "SPOG",
            "TEKNA",
        ),
    ),
    41: (date(2026, 10, 23), ("2020", "5PG", "AASB", "ABS")),
    42: (
        date(2026, 10, 24),
        (
            "ABTEC",
            "ACED",
            "ADS",
            "AFISH",
            "AIX",
            "AKOBO",
            "ALNG",
            "AQUA",
            "ARR",
            "ASA",
            "AURG",
            "AZT",
            "BALT",
            "BARRA",
            "BCS",
            "BIEN",
            "BOR",
            "BSP",
            "CAPSL",
            "CAVEN",
        ),
    ),
    50: (
        date(2026, 10, 25),
        (
            "CODE",
            "CONTX",
            "CYVIZ",
            "DDRIL",
            "DELIA",
            "DSRT",
            "EAM",
            "EIOF",
            "ELABS",
            "ELOO",
            "ENERG",
            "ENSU",
            "EQVA",
            "EXTX",
            "FFSB",
            "GEM",
            "GENT",
            "GEOS",
            "GIGA",
            "GOD",
        ),
    ),
    51: (date(2026, 10, 26), ("GOLDR", "GRONG", "GYL", "HAV")),
    52: (date(2026, 10, 28), ("HAVI", "HBC", "HDLY", "HERMA")),
}


def maalt_i_malingene() -> dict[str, date]:
    """Datoen hver av de 214 ble maalt i malinger.md."""
    return {symbol: dato for dato, symboler in MAALT_I_MALINGER.values() for symbol in symboler}


def les_lista(sti: Path) -> list[str]:
    """Kodene med typen «Common Stock», i rekkefoelgen i fila, uten doble."""
    rader = json.loads(Path(sti).read_text(encoding="utf-8"))
    if not isinstance(rader, list):
        raise ValueError("lista er ikke en liste")
    koder = []
    for rad in rader:
        if isinstance(rad, dict) and rad.get("Type") == AKSJETYPE and isinstance(rad.get("Code"), str):
            if rad["Code"] and rad["Code"] not in koder:
                koder.append(rad["Code"])
    return koder


def koder_i_boerslista(base_sti: Path) -> list[str]:
    """Gjennomgangen av 8.46, T6 (ECH2): kodene i tabellen boersliste, i
    rekkefoelgen de ble lest inn, naar ingen lista er lagret som fil.
    Skrivebeskyttet og uten migrering (_aapne_for_sjekken). Ingen koder naar
    basen eller tabellen mangler, eller ikke kan leses."""
    if not Path(base_sti).is_file():
        return []
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return []
    try:
        return [rad[0] for rad in tilkobling.execute("SELECT kode FROM boersliste ORDER BY rowid")]
    except BASEFEIL:
        return []
    finally:
        tilkobling.close()


def sist_maalt_i_basen(base_sti: Path) -> dict[str, datetime]:
    """Siste maaling per symbol i omsetning. Basen migreres (AD-16)."""
    tilkobling = lagring_sqlite.aapne_base(base_sti)
    try:
        return {
            symbol: datetime.fromisoformat(maalt)
            for symbol, maalt in tilkobling.execute("SELECT symbol, MAX(maalt) FROM omsetning GROUP BY symbol")
        }
    finally:
        tilkobling.close()


def rekkefoelge(
    lista_over_boersen: list[str],
    i_basen: dict[str, datetime],
    lista: tuple[Aksje, ...] = AKSJEUNIVERS,
) -> list[str]:
    """Aksjene i den rekkefoelgen de skal maales - avgjoerelsen kl. 22:17.

    Foerst de som aldri er maalt, i rekkefoelgen i lista over Oslo Boers.
    Saa de som er maalt, eldste maaling foerst, og ved lik dato plassen i
    lista. En aksje i appens liste er aldri med.
    """
    i_appen = {aksje.symbol for aksje in lista}
    fra_malingene = maalt_i_malingene()
    kandidater = [kode for kode in lista_over_boersen if kode not in i_appen]
    plass = {kode: i for i, kode in enumerate(kandidater)}

    def sist(kode: str) -> datetime:
        datoer = [i_basen[kode]] if kode in i_basen else []
        if kode in fra_malingene:
            datoer.append(datetime.combine(fra_malingene[kode], datetime.min.time(), timezone.utc))
        return max(datoer)

    aldri = [kode for kode in kandidater if kode not in i_basen and kode not in fra_malingene]
    maalt = sorted((kode for kode in kandidater if kode not in aldri), key=lambda kode: (sist(kode), plass[kode]))
    return aldri + maalt


LOERDAG, SOENDAG = 5, 6


def periodestart(dag: date, boersdag: date) -> datetime | None:
    """Starten paa den stengte perioden dag er i: kl. 00:00 i Oslo dagen
    etter boersdag, eller None naar dag er en boersdag - story 2.30. dag er
    datoen i Oslo naar maalingen starter, og boersdag er inneverende boersdag
    (innevaerende_boersdag), saa helligdagene kommer fra boersdag.py. For en
    vanlig helg er det loerdag kl. 00:00, som i story 2.20."""
    if boersdag >= dag:
        return None
    return datetime.combine(boersdag + timedelta(days=1), time.min, OSLO)


def radene_i_basen(base_sti: Path) -> list[tuple[str, datetime, float | None, str | None]]:
    """(symbol, maalt, median, feil) for hver rad i omsetning, eldste foerst.
    Et tidspunkt uten sone er i GMT, som maalingen skriver dem."""
    tilkobling = lagring_sqlite.aapne_base(base_sti)
    try:
        rader = tilkobling.execute(
            "SELECT symbol, maalt, median_omsetning, feil FROM omsetning ORDER BY maalt, rowid"
        ).fetchall()
    finally:
        tilkobling.close()
    ut = []
    for symbol, maalt, median, feil in rader:
        tid = datetime.fromisoformat(maalt)
        ut.append((symbol, tid if tid.tzinfo else tid.replace(tzinfo=timezone.utc), median, feil))
    return ut


def periodegruppa(
    kandidater: list[str],
    rader: list[tuple[str, datetime, float | None, str | None]],
    start: datetime,
    antall: int,
) -> tuple[list[str], list[str]]:
    """(gruppa, de i gruppa som mangler en rad fra den stengte perioden) -
    story 2.20, og 2.30 for helligdagene. start er fra periodestart.

    Gruppa er de antall kandidatene med hoeyest median i sin siste rad fra
    foer start, hoeyest foerst, og ved lik median plassen i kandidater. En
    kandidat uten rad fra foer start, eller med feil i den siste, er ikke med.
    Radene fra start og senere er aldri med i valget, saa gruppa er den samme
    gjennom hele perioden. En rad fra perioden teller som maalt ogsaa med feil.
    """
    plass = {kode: i for i, kode in enumerate(kandidater)}
    siste_foer: dict[str, tuple[float | None, str | None]] = {}
    i_perioden: set[str] = set()
    for symbol, maalt, median, feil in rader:
        if maalt >= start:
            i_perioden.add(symbol)
        else:
            siste_foer[symbol] = (median, feil)
    med_median = [
        kode
        for kode in kandidater
        if kode in siste_foer and siste_foer[kode][0] is not None and not siste_foer[kode][1]
    ]
    gruppa = sorted(med_median, key=lambda kode: (-siste_foer[kode][0], plass[kode]))[: max(antall, 0)]
    return gruppa, [kode for kode in gruppa if kode not in i_perioden]


def linja_om_gruppa(dag: date, periode: datetime, gruppa: list[str], mangler: list[str], igjen: int) -> str:
    """Logglinja en dag boersen er stengt - story 2.20 og 2.30. Bare antall,
    ingen medianer (regel 16). periode er fra periodestart. En vanlig helg,
    der mandag er boersdag, har linja fra 2.20, og en periode med en stengt
    hverdag sier hvilken dag den begynte."""
    fra = periode.date()
    if fra.weekday() == LOERDAG and neste_boersdag(dag) == fra + timedelta(days=2):
        hode = "Søndag som reserve for lørdagsmålingen" if dag.weekday() == SOENDAG else "Lørdagsmålingen"
        naar = "helgen"
    else:
        hode = f"Målingen i den stengte perioden fra {fra.isoformat()}"
        naar = "perioden"
    if not gruppa:
        return f"{hode}: ingen aksje utenfor lista har en måling med omsetning fra før {naar}, så gruppa er tom."
    naa = min(len(mangler), igjen)
    venter = len(mangler) - naa
    linje = (
        f"{hode}: {len(gruppa)} aksjer i gruppa, {len(gruppa) - len(mangler)} er alt målt i {naar}, og {naa} "
        "måles i denne kjøringen."
    )
    if not mangler:
        return linje + f" Alle i gruppa er målt i {naar}."
    return linje + (f" {venter} venter på en ny kjøring." if venter else "")


def kandidatene(lista_over_boersen: list[str], lista: tuple[Aksje, ...]) -> list[str]:
    """Kandidatene: kodene i lista over Oslo Boers uten aksjene i appens
    liste, i rekkefoelgen i fila, som i rekkefoelge()."""
    i_appen = {aksje.symbol for aksje in lista}
    return [kode for kode in lista_over_boersen if kode not in i_appen]


def raafil(katalog: Path, boersdag: date) -> Path:
    """omsetning<n>-raa-<boersdag>.json med foerste n fra 1 som ikke finnes.

    Datoen er boersdagen, ikke kjoeredagen, saa fila aldri er nyere enn
    kursfila, og ved lik dato vinner kursfila (nyeste_snapshot, AD-6).
    """
    n = 1
    while (katalog / f"{PREFIKS}{n}-raa-{boersdag.isoformat()}.json").exists():
        n += 1
    return katalog / f"{PREFIKS}{n}-raa-{boersdag.isoformat()}.json"


def skriv_radene(base_sti: Path, maalt: str, fra: date, til: date, maalinger: list[Maaling]) -> None:
    """Radene i omsetning, i en transaksjon."""
    tilkobling = lagring_sqlite.aapne_base(base_sti)
    try:
        with tilkobling:
            tilkobling.executemany(
                "INSERT INTO omsetning (symbol, maalt, fra, til, handelsdager, dager_uten_volum, "
                "rader_uten_tall, median_omsetning, feil) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    (
                        m.symbol,
                        maalt,
                        fra.isoformat(),
                        til.isoformat(),
                        m.handelsdager,
                        m.dager_uten_volum,
                        m.rader_uten_tall,
                        m.median,
                        m.feil,
                    )
                    for m in maalinger
                ],
            )
    finally:
        tilkobling.close()


class Stopp(Exception):
    """Valget stopper. Teksten er det utskriften sier."""


def _les(les_kvote: Callable[[str], object], nokkel: str) -> tuple[int, int, int, date]:
    """(apiRequests, dailyRateLimit, extraLimit, apiRequestsDate) uten aa
    nullstille, saa datoen kan sjekkes. les_kvotetall kontrollerer feltene.
    Reiser Stopp."""
    try:
        svar = les_kvote(nokkel)
        brukt, grense, bonus = les_kvotetall(svar, date.min)
        return brukt, grense, bonus, date.fromisoformat(svar["apiRequestsDate"])
    except UlesbarKvote as feil:
        raise Stopp(f"Kvoten kan ikke leses: {feil}.") from None
    except Exception as feil:
        raise Stopp(f"Kvoten kan ikke leses: {_uten_noekkel(str(feil), nokkel)}") from None


# Gjennomgangen (BH3, ECH1): bare et svar som sier at tickeren ikke finnes,
# er en varig feil som lagres som maalt. En annen feil (tidsavbrudd, 5xx,
# 429) gir ingen rad, saa aksjen staar foerst ogsaa neste gang.
VARIG_FEIL = "HTTP 404"


def _lagre(
    data_katalog: Path,
    base_sti: Path,
    bilde: dict,
    boersdag: date,
    maalt: str,
    fra: date,
    til: date,
    maalinger: list[Maaling],
    skriv: Callable[[str], None],
) -> int:
    """Raadataene foerst (AD-6), saa radene. 0 naar alt er lagret, ellers 1.

    Gjennomgangen (ECH8): finnes navnet naar fila aapnes, proeves neste n.
    """
    try:
        data_katalog.mkdir(parents=True, exist_ok=True)
        while True:
            fil = raafil(data_katalog, boersdag)
            try:
                with fil.open("x", encoding="utf-8") as ut:
                    json.dump(bilde, ut, ensure_ascii=False)
                break
            except FileExistsError:
                continue
    except OSError as feil:
        skriv(f"Rådataene kunne ikke skrives ({type(feil).__name__}). Ingen rader i basen.")
        return 1
    if maalinger:
        try:
            skriv_radene(base_sti, maalt, fra, til, maalinger)
        except BASEFEIL as feil:
            skriv(f"Basen feilet ({type(feil).__name__}). Rådataene står i {fil.name}.")
            return 1
    skriv(f"Rådataene står i {fil.name}, og {len(maalinger)} rader er lagt til i omsetning.")
    return 0


@hentelaas.alene(foer=lambda argumentene: nekt_demobase(argumentene["base_sti"], argumentene["skriv"]))
def maal_omsetning(
    data_katalog: Path,
    base_sti: Path,
    listefil: Path | None,
    api_nokkel: Callable[[], str],
    *,
    hent: Callable[[str, str, str, str], object],
    les_kvote: Callable[[str], object],
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None] = print,
    lista: tuple[Aksje, ...] | None = None,
    med_bonus: bool = False,
) -> int:
    """Maalingen. Gir 0 naar den er ferdig eller ingen kall er igjen, og 1
    naar den stoppet. Stopper den etter et kall, eller avbrytes den, lagres
    det som er maalt (gjennomgangen, ECH3).

    hent, les_kvote og klokke har ingen standardverdi, saa en test som
    glemmer dem, feiler i stedet for aa gaa mot nettet (AD-8). Klokka leses
    rett foer hvert kall (gjennomgangen, ECH6).

    Story 2.28 del 3 (C1): maalingen tar laasen i hentelaas.py foer kvoten
    leses, saa den aldri bruker kall mens en henting kjoerer. Er laasen tatt,
    avslutter den med kode 7 (KODE_EN_ANNEN_HENTER) og 0 kall.

    Med med_bonus (story 2.13b) maales bare aksjene uten en rad i omsetning,
    og kallene etter dagens tas fra bonuskvoten til BONUSGULV staar igjen.
    """
    nekt_demobase(base_sti, skriv)
    start = klokke().astimezone(timezone.utc)
    i_dag_gmt = start.date()
    # Story 2.13b (gjennomgangen, ECH1): med valget etter midnatt i Oslo gjelder
    # kvelden foer, som om klokka var 23:45 eller senere.
    natt = med_bonus and start.astimezone(OSLO).time() < KL_06
    try:
        dag = norsk_dato(start)
        boersdag = innevaerende_boersdag(dag - timedelta(days=1) if natt else dag)
    except UtenforKalenderen as feil:
        skriv(f"{feil}. Målingen gjetter ikke på børsdagen (NFR-08). 0 kall brukt.")
        return 1
    # Story 2.11 (gjennomgangen, VG1): lista i basen paa boersdagen, som
    # hentingen bruker.
    if lista is None:
        lista = lista_fra_basen(base_sti, boersdag)
    try:
        mangler = manglende_i_basen(base_sti, boersdag, lista)
    except BASEFEIL as feil:
        skriv(f"Basen kan ikke leses ({type(feil).__name__}). Målingen venter. 0 kall brukt.")
        return 1
    # En base som ikke finnes, er ingen henting, og venter ogsaa etter 23:45
    # (gjennomgangen 29.10, BH4 og ECH6: med egen grunn i utskriften).
    if mangler and not base_sti.exists():
        skriv(
            f"Basen finnes ikke, så ingen henting er gjort for {boersdag.isoformat()}. Målingen venter. 0 kall brukt."
        )
        return 1
    if mangler and not natt and start.astimezone(OSLO).time() < SISTE_KJOERING:
        skriv(
            f"{', '.join(mangler)} mangler kursen for {boersdag.isoformat()}. Hentingen og nye forsøk får "
            "kallene først, så målingen venter. 0 kall brukt."
        )
        return 1
    # Story 2.4 (gjennomgangen, ECH1): mangler bare hovedindeksen dagen,
    # henter en ny kjoering den alene med ett kall, og maalingen venter paa
    # samme maate, saa den ikke bruker kallet foerst.
    if not mangler and start.astimezone(OSLO).time() < SISTE_KJOERING and indeksen_mangler(base_sti, boersdag):
        skriv(
            f"{HOVEDINDEKS.navn} mangler kursen for {boersdag.isoformat()}. Hentingen får kallet først "
            "(story 2.4), så målingen venter. 0 kall brukt."
        )
        return 1
    if mangler:
        skriv(
            f"{len(mangler)} av de {len(lista)} i lista mangler kursen for {boersdag.isoformat()} "
            f"({', '.join(mangler)}). Klokka er 23:45 i Oslo eller senere, så målingen går med kallene "
            "som er igjen etter nye forsøk."
        )
    # Story 8.46: uten en lagret liste venter maalingen. Hentingen henter
    # lista med 1 kall naar tabellen boersliste er tom. Gjennomgangen av
    # 8.46, T6 (ECH2): har tabellen rader, henter ikke hentingen lista, saa
    # da brukes kodene i tabellen.
    if listefil is None:
        lista_over_boersen = koder_i_boerslista(base_sti)
        if not lista_over_boersen:
            skriv(
                "Lista over aksjene på Oslo Børs er ikke lagret ennå. Hentingen henter den med 1 kall "
                "når den mangler, så målingen venter. 0 kall brukt."
            )
            return 1
    else:
        try:
            lista_over_boersen = les_lista(listefil)
        except (OSError, ValueError) as feil:
            skriv(
                f"Lista over aksjene på Oslo Børs, {Path(listefil).name}, kan ikke leses "
                f"({type(feil).__name__}). 0 kall brukt."
            )
            return 1
    try:
        i_basen = sist_maalt_i_basen(base_sti)
        plan = rekkefoelge(lista_over_boersen, i_basen, lista)
        # Story 2.20 og 2.30: hver dag boersen er stengt, etter datoen i Oslo,
        # og aldri med med_bonus. De i gruppa som mangler en rad fra den
        # stengte perioden, foerst, og resten som foer.
        periode = None if med_bonus else periodestart(dag, boersdag)
        if periode is not None:
            gruppa, mangler_i_gruppa = periodegruppa(
                kandidatene(lista_over_boersen, lista), radene_i_basen(base_sti), periode, valg.KVOTE
            )
            plan = mangler_i_gruppa + [kode for kode in plan if kode not in mangler_i_gruppa]
    except (*BASEFEIL, ValueError) as feil:
        skriv(f"Basen kan ikke leses ({type(feil).__name__}). 0 kall brukt.")
        return 1

    nokkel = api_nokkel()
    # Story 2.28 del 2 (B1): hver lesing lagres i kvote.json, for siden.
    # Maalingen leser kvoten etter hvert kall, saa det siste tallet er med.
    # Klokka leses ikke flere ganger for det: tidspunktet er det fra rett foer
    # kallet (ECH6).
    sist_lest = start

    def klokka_naa() -> datetime:
        nonlocal sist_lest
        sist_lest = klokke()
        return sist_lest

    les_kvote = Kvotefoelger(base_sti, les_kvote, lambda: sist_lest, skriv).les
    try:
        brukt, grense, bonus, dato = _les(les_kvote, nokkel)
    except Stopp as stopp:
        skriv(f"{stopp} 0 kall brukt.")
        return 1
    if dato > i_dag_gmt:
        skriv(f"Kvoten står på {dato.isoformat()}, etter dagens dato i GMT, {i_dag_gmt.isoformat()}. 0 kall brukt.")
        return 1
    if dato < i_dag_gmt:
        brukt = 0
    igjen = max(grense - brukt, 0)
    if med_bonus:
        # Story 2.13b: bare aksjene uten en rad i omsetning, i samme rekkefoelge.
        uten_maaling = [kode for kode in plan if kode not in i_basen]
        plan = uten_maaling[: igjen + max(bonus - BONUSGULV, 0)]
        # Gjennomgangen (BH1, ECH7): hver grunn for seg.
        if not uten_maaling:
            skriv("Ingen aksje i lista over Oslo Børs mangler en måling i basen. 0 kall brukt.")
            return 0
        if not plan:
            skriv(
                f"Ingen kall igjen av dagens {grense} i GMT, og bonuskvoten har {bonus}, ikke over "
                f"{BONUSGULV}. {len(uten_maaling)} aksjer uten måling venter. 0 kall brukt."
            )
            return 0
    else:
        if periode is not None:
            skriv(linja_om_gruppa(dag, periode, gruppa, mangler_i_gruppa, igjen))
        plan = plan[:igjen]
        if not plan:
            skriv(f"Ingen kall igjen av dagens {grense} i GMT, eller ingen aksje å måle. 0 kall brukt.")
            return 0

    fra, til = vindu(boersdag)
    if med_bonus:
        av_dagens = min(len(plan), igjen)
        skriv(
            f"Måler omsetningen for {len(plan)} av de {len(uten_maaling)} aksjene uten måling i basen, med "
            f"{av_dagens} av de {igjen} kallene som er igjen av dagens og inntil {len(plan) - av_dagens} fra "
            f"bonuskvoten, som har {bonus}, fra {fra.isoformat()} til {til.isoformat()}. Målingen stopper før "
            f"bonuskvoten er under {BONUSGULV}."
            + (
                ""
                if len(plan) == len(uten_maaling)
                else f" {len(uten_maaling) - len(plan)} aksjer uten måling venter til en senere kjøring."
            )
        )
    else:
        rest = igjen - len(plan)
        skriv(
            f"Måler omsetningen for {len(plan)} aksjer med {len(plan)} av de {igjen} kallene som er igjen av "
            f"dagens, fra {fra.isoformat()} til {til.isoformat()}. Bonuskvoten brukes aldri. "
            + ("Ingen kall blir igjen i dag." if rest == 0 else f"{rest} kall blir igjen i dag.")
        )

    serier: dict[str, object] = {}
    feil_ved: dict[str, str] = {}
    maalinger: list[Maaling] = []
    kall = 0
    fra_bonus = 0
    feil_paa_rad = 0
    kode = 0
    etter: tuple[int, int, int, date] | None = None
    avbrutt: BaseException | None = None
    try:
        for symbol in plan:
            brukt, grense_naa, bonus_naa, dato = _les(les_kvote, nokkel)
            if not med_bonus and bonus_naa != bonus:
                raise Stopp(f"extraLimit er endret fra {bonus} til {bonus_naa}, så bonuskvoten kan være brukt.")
            if dato > i_dag_gmt or (kall and dato != i_dag_gmt):
                raise Stopp(f"Kvoten står på {dato.isoformat()}, ikke {i_dag_gmt.isoformat()} i GMT.")
            # Gjennomgangen (BH10, ECH10): den laveste grensen som er lest.
            grense = min(grense, grense_naa)
            fra_bonusen = dato == i_dag_gmt and brukt >= grense
            if fra_bonusen and not med_bonus:
                raise Stopp(f"Alle de {grense} kallene i dag er brukt. Kall nummer {grense + 1} går fra bonuskvoten.")
            # Story 2.13b: ingen kall fra bonusen naar extraLimit da ville blitt
            # under BONUSGULV. Et kall av dagens trekker ikke fra den.
            if med_bonus and fra_bonusen and bonus_naa - 1 < BONUSGULV:
                raise Stopp(f"extraLimit er {bonus_naa}, og neste kall ville gitt under {BONUSGULV} i bonuskvoten.")
            bonus_foer = bonus_naa
            if klokka_naa().astimezone(timezone.utc).date() != i_dag_gmt:
                raise Stopp(f"Datoen i GMT er ikke lenger {i_dag_gmt.isoformat()}.")
            try:
                svar = hent(f"{symbol}.OL", nokkel, fra.isoformat(), til.isoformat())
            except Exception as feil:
                svar = None
                feil_ved[symbol] = _uten_noekkel(str(feil) or type(feil).__name__, nokkel)
            kall += 1
            if symbol not in feil_ved:
                serier[symbol] = svar
                try:
                    maaling = regn_ut(symbol, svar, fra, til)
                except (ArithmeticError, TypeError, ValueError) as feil:
                    maaling = Maaling(symbol, 0, 0, 0, None, f"radene kunne ikke regnes ut ({type(feil).__name__})")
            elif feil_ved[symbol].startswith(VARIG_FEIL):
                maaling = Maaling(symbol, 0, 0, 0, None, feil_ved[symbol])
            else:
                maaling = None
                skriv(f"{symbol}: kallet feilet ({feil_ved[symbol]}). Ingen rad, så den måles først neste gang.")
            # Gjennomgangen (ECH2): feil paa rad som ikke er 404, telles.
            feil_paa_rad = feil_paa_rad + 1 if maaling is None else 0
            if maaling is not None:
                maalinger.append(maaling)
                if maaling.feil:
                    skriv(f"{symbol}: ingen måling ({maaling.feil}).")
                else:
                    skriv(f"{symbol}: {maaling.handelsdager} handelsdager, {maaling.dager_uten_volum} uten volum.")
            etter = brukt, grense_naa, bonus_naa, dato = _les(les_kvote, nokkel)
            if dato != i_dag_gmt:
                raise Stopp(f"Kvoten står på {dato.isoformat()} etter kallet, ikke {i_dag_gmt.isoformat()} i GMT.")
            if med_bonus:
                # Gjennomgangen (BH3, ECH6): det extraLimit sank under kallet.
                fra_bonus += max(bonus_foer - bonus_naa, 0)
                # Sank extraLimit under BONUSGULV under kallet, har noe annet
                # brukt bonusen, og valget stopper.
                if bonus_naa < min(BONUSGULV, bonus_foer):
                    raise Stopp(f"extraLimit er {bonus_naa} etter kallet, under {BONUSGULV}.")
                if feil_paa_rad >= FEIL_PAA_RAD:
                    raise Stopp(f"{feil_paa_rad} kall på rad feilet uten svar om at tickeren ikke finnes.")
            elif bonus_naa != bonus:
                raise Stopp(f"extraLimit er endret fra {bonus} til {bonus_naa}, så bonuskvoten kan være brukt.")
            elif brukt > min(grense, grense_naa):
                raise Stopp(f"apiRequests er {brukt}, over dagens {min(grense, grense_naa)}.")
    except Stopp as stopp:
        skriv(f"STOPP: {stopp}")
        kode = 1
    except BaseException as feil:
        avbrutt = feil
        kode = 1

    if serier or feil_ved:
        bilde = {
            "hentet": start.isoformat(),
            "boersdag": boersdag.isoformat(),
            "fra": fra.isoformat(),
            "til": til.isoformat(),
            "serier": serier,
            "feil": feil_ved,
        }
        kode = _lagre(data_katalog, base_sti, bilde, boersdag, start.isoformat(), fra, til, maalinger, skriv) or kode
    skriv(f"API-kall brukt: {kall}.")
    if med_bonus and etter is not None:
        skriv(f"Kall fra bonuskvoten: {fra_bonus}.")
    if etter is not None:
        skriv(f"Kvoten etter: {etter[0]} av {etter[1]} brukt {etter[3].isoformat()} i GMT, extraLimit {etter[2]}.")
    if avbrutt is not None:
        raise avbrutt
    return kode
