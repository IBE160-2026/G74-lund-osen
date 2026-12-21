"""Story 8.11 (FR-108, FR-412): de ferdige listene, ett sted i koden.

En ferdig liste er en bransje: de opptil 18 aksjene i bransjen med høyest
median omsetning i den siste målingen i omsetning (2.13), bare aksjer som er
målt med et tall og står i lista over Oslo Børs (boersliste). Rekkefølgen
regnes når siden vises, så en ny måling gir nye lister uten at koden endres.
Ingen tall herfra står i koden (regel 16), bare bransjen for hver aksje.

BRANSJE er Claude Codes forslag 08.11, ut fra navnet og det vi vet om
selskapet, sjekket av gruppen: godtatt kl. 22:01 (spørsmål 1), og kl. 22:03
ble VOIM Energi, NOSN, NTG og MVW Industri, PLCAN Shipping og NORTH Finans,
og SCOIN er tatt ut, fordi selskapet er under avvikling. En målt aksje som
ikke står her, kommer ikke i noen liste.

Story 8.22 (gruppens svar 10.11 kl. 13:38, 14:43 og 15:22): BRANSJE har nå
alle aksjene i lista over Oslo Børs, utenom MULTI (en fusjon gjør det usikkert
hva som skjer) og SCOIN, og brukeren velger ikke bransjen selv. Kontrollsjekken
står i bransjesjekk-2026-11-10.md. Her står også lista «Følg en aksje» viser.
"""

import sqlite3
from collections.abc import Collection
from dataclasses import dataclass
from datetime import date, datetime

import valg
from kursdata import visningsnavn
from omsetningsregning import regn_ut, vindu
from valg import BRANSJENE, OSLO, egne_i_lista, siste_maaling, utenfor_maalingen

# Story 8.22 (gruppens svar 10.11 kl. 13:38, 14:43 og 15:22): alle aksjene i
# lista over Oslo Børs, utenom MULTI og SCOIN, med bransjen fra kontrollsjekken
# i bransjesjekk-2026-11-10.md, sortert etter tickeren. De 87 som ble sjekket
# 08.11 kl. 22:01 og 22:03, står med samme bransje som da. Bransjene er de 13
# i designregler.md §4.
BRANSJE: dict[str, str] = {
    "2020": "Shipping",
    "5PG": "Forbruk",
    "AASB": "Finans",
    "ABG": "Finans",
    "ABS": "Helse",
    "ABTEC": "Konsum",
    "ACED": "Teknologi",
    "ACR": "Finans",
    "ADS": "Shipping",
    "AFG": "Industri",
    "AFISH": "Sjømat",
    "AFK": "Finans",
    "AGLX": "Materialer",
    # Story 2.29 (gruppens svar 19.12 kl. 20:00): 2020 Bulkers heter AHTS Group
    # fra 10.12.2026 og driver med offshore supply, som DOFG, EIOF, HAVI og SOFF.
    # Lagt til etter kontrollsjekken, og «2020» står som før.
    "AHTS": "Energi",
    "AIX": "Teknologi",
    "AKAST": "Energi",
    "AKBM": "Konsum",
    "AKER": "Finans",
    "AKOBO": "Materialer",
    "AKRBP": "Energi",
    "AKSO": "Energi",
    "AKVA": "Industri",
    "ALNG": "Shipping",
    "ANDF": "Sjømat",
    "APR": "Teknologi",
    "AQUA": "Energi",
    "ARCH": "Energi",
    "ARR": "Teknologi",
    "ASA": "Sjømat",
    "ATEA": "Teknologi",
    "AURG": "Finans",
    "AUSS": "Sjømat",
    "AUTO": "Industri",
    "AZT": "Helse",
    "B2I": "Finans",
    "BAKKA": "Sjømat",
    "BALT": "Eiendom",
    "BARRA": "Sjømat",
    "BCS": "Materialer",
    "BEWI": "Materialer",
    "BIEN": "Finans",
    "BINT": "Finans",
    "BMA": "Industri",
    "BNOR": "Energi",
    "BOHUS": "Forbruk",
    "BONHR": "Kraft",
    "BOR": "Shipping",
    "BORR": "Energi",
    "BOUV": "Teknologi",
    "BRG": "Materialer",
    "BRUT": "Finans",
    "BSP": "Eiendom",
    "BWE": "Energi",
    "BWLPG": "Shipping",
    "BWO": "Energi",
    "CADLR": "Energi",
    "CAMBI": "Industri",
    "CAPSL": "Industri",
    "CAPT": "Shipping",
    "CAVEN": "Energi",
    "CLOUD": "Kraft",
    "CMBTO": "Shipping",
    "CODE": "Finans",
    "CONTX": "Helse",
    "COSH": "Energi",
    "CRNA": "Helse",
    "CYVIZ": "Teknologi",
    "DDRIL": "Energi",
    "DELIA": "Teknologi",
    "DFENS": "Industri",
    "DNB": "Finans",
    "DNO": "Energi",
    "DOFG": "Energi",
    "DSRT": "Materialer",
    "DVD": "Energi",
    "EAM": "Kraft",
    "EIOF": "Energi",
    "ELABS": "Teknologi",
    "ELK": "Materialer",
    "ELMRA": "Kraft",
    "ELO": "Materialer",
    "ELOO": "Materialer",
    "ENDUR": "Industri",
    "ENERG": "Kraft",
    "ENH": "Energi",
    "ENSU": "Teknologi",
    "ENTRA": "Eiendom",
    "ENVIP": "Industri",
    "EPR": "Forbruk",
    "EQNR": "Energi",
    "EQVA": "Industri",
    "EXTX": "Helse",
    "FFSB": "Finans",
    "FRO": "Shipping",
    "GEM": "Materialer",
    "GENO": "Industri",
    "GENT": "Helse",
    "GEOS": "Energi",
    "GIGA": "Sjømat",
    "GJF": "Finans",
    "GKP": "Energi",
    "GOD": "Industri",
    "GOLDR": "Materialer",
    "GRONG": "Finans",
    "GSF": "Sjømat",
    "GYL": "Forbruk",
    "HAFNI": "Shipping",
    "HAUTO": "Shipping",
    "HAV": "Industri",
    "HAVI": "Energi",
    "HBC": "Konsum",
    "HDLY": "Teknologi",
    "HELG": "Finans",
    "HERMA": "Finans",
    "HEX": "Industri",
    "HGSB": "Finans",
    "HKY": "Forbruk",
    "HPUR": "Industri",
    "HSHP": "Shipping",
    "HSPG": "Finans",
    "HUDL": "Teknologi",
    "HUNT": "Shipping",
    "HYN": "Energi",
    "HYPRO": "Energi",
    "IDEX": "Teknologi",
    "INDCT": "Teknologi",
    "INIFY": "Helse",
    "ININ": "Industri",
    "INSTA": "Finans",
    "IOX": "Energi",
    "ISLAX": "Sjømat",
    "ITERA": "Teknologi",
    "IWS": "Energi",
    "JACK": "Energi",
    "JAREN": "Finans",
    "JIN": "Shipping",
    "KCC": "Shipping",
    "KID": "Forbruk",
    "KING": "Sjømat",
    "KIT": "Industri",
    "KLDVK": "Sjømat",
    "KMAR": "Industri",
    "KOA": "Forbruk",
    "KOG": "Industri",
    "KOMPL": "Forbruk",
    "KRAB": "Finans",
    "LIFE": "Helse",
    "LINK": "Telekom",
    "LOKO": "Teknologi",
    "LSG": "Sjømat",
    "LUMI": "Forbruk",
    "LYTIX": "Helse",
    "MAS": "Sjømat",
    "MDATA": "Teknologi",
    "MEDI": "Helse",
    "MELG": "Finans",
    "MGN": "Kraft",
    "MING": "Finans",
    "MORG": "Finans",
    "MORLD": "Energi",
    "MOWI": "Sjømat",
    "MPCC": "Shipping",
    "MPCES": "Kraft",
    "MVW": "Industri",
    "NAPA": "Teknologi",
    "NAS": "Forbruk",
    "NAVA": "Helse",
    "NBX": "Finans",
    "NCOD": "Sjømat",
    "NEL": "Energi",
    "NEXT": "Teknologi",
    "NHY": "Materialer",
    "NISB": "Finans",
    "NKR": "Industri",
    "NOAP": "Sjømat",
    "NOD": "Teknologi",
    "NOFIN": "Finans",
    "NOHAL": "Sjømat",
    "NOL": "Energi",
    "NOM": "Materialer",
    "NONG": "Finans",
    "NORAM": "Energi",
    "NORBT": "Teknologi",
    "NORCO": "Industri",
    "NORDH": "Helse",
    "NORSE": "Forbruk",
    "NORTH": "Finans",
    "NOSN": "Industri",
    "NRC": "Industri",
    "NSKOG": "Materialer",
    "NTG": "Industri",
    "NTI": "Industri",
    "NYKD": "Helse",
    "OBSRV": "Helse",
    "OCEAN": "Industri",
    "ODF": "Shipping",
    "ODFB": "Shipping",
    "ODL": "Energi",
    "OET": "Shipping",
    "OKEA": "Energi",
    "OMC": "Shipping",
    "OMDA": "Helse",
    "ONCIN": "Helse",
    "ORK": "Konsum",
    "OSUN": "Energi",
    "OTEC": "Teknologi",
    "OTL": "Energi",
    "OTOVO": "Energi",
    "OUTLT": "Forbruk",
    "PARB": "Finans",
    "PEN": "Energi",
    "PEXIP": "Teknologi",
    "PHO": "Helse",
    "PLCAN": "Shipping",
    "PLGC": "Finans",
    "PLSV": "Energi",
    "PLT": "Teknologi",
    "PNOR": "Energi",
    "POL": "Forbruk",
    "POLAR": "Materialer",
    "PPG": "Eiendom",
    "PROT": "Finans",
    "PROXI": "Sjømat",
    "PRS": "Energi",
    "PSE": "Energi",
    "PUBLI": "Eiendom",
    "PYRUM": "Materialer",
    "QEC": "Energi",
    "QGAS": "Energi",
    "REACH": "Energi",
    "REFL": "Energi",
    "RING": "Finans",
    "RIVER": "Teknologi",
    "ROGS": "Finans",
    "ROM": "Eiendom",
    "ROMER": "Finans",
    "SAGA": "Finans",
    "SALM": "Sjømat",
    "SALME": "Sjømat",
    "SATS": "Forbruk",
    "SB1NO": "Finans",
    "SB68": "Finans",
    "SBNOR": "Finans",
    "SBO": "Eiendom",
    "SCANA": "Industri",
    "SCATC": "Kraft",
    "SDSD": "Energi",
    "SEA1": "Energi",
    "SKAND": "Kraft",
    "SKUE": "Finans",
    "SMOP": "Teknologi",
    "SNI": "Shipping",
    "SNM": "Energi",
    "SNOR": "Finans",
    "SNTIA": "Industri",
    "SOAG": "Finans",
    "SOFF": "Energi",
    "SOFTX": "Helse",
    "SOGN": "Finans",
    "SOMA": "Energi",
    "SPOG": "Finans",
    "SPOL": "Finans",
    "STB": "Finans",
    "STECH": "Energi",
    "STRO": "Teknologi",
    "STST": "Shipping",
    "SUBC": "Energi",
    "SWON": "Teknologi",
    "TECH": "Teknologi",
    "TEKNA": "Industri",
    "TEL": "Telekom",
    "TGS": "Energi",
    "TINDE": "Finans",
    "TOM": "Industri",
    "TRMED": "Helse",
    "TRSB": "Finans",
    "VAR": "Energi",
    "VEI": "Industri",
    "VEND": "Forbruk",
    "VISTN": "Helse",
    "VLCC": "Shipping",
    "VOIM": "Energi",
    "VOW": "Industri",
    "VTURA": "Energi",
    "VVL": "Finans",
    "WAWI": "Shipping",
    "WEST": "Shipping",
    "WSTEP": "Teknologi",
    "WWI": "Shipping",
    "WWIB": "Shipping",
    "XPLRA": "Teknologi",
    "YAR": "Materialer",
    "ZAL": "Teknologi",
    "ZAP": "Industri",
    "ZENA": "Energi",
    "ZLNA": "Helse",
    # Demoen: to av de oppdiktede selskapene som er målt (demo.DEMOMAALT).
    "HVLK": "Kraft",
    "NRDE": "Eiendom",
}
# Story 8.22 (spørsmål 2): de tre andre oppdiktede selskapene på «Demo Børs»
# (demo.DEMOBOERSEN), med bransjen som står i navnet. Ingen av dem er en
# ticker på Oslo Børs (CSV-fila 10.11).
DEMOBRANSJE: dict[str, str] = {
    "SKRH": "Helse",
    "TNDT": "Teknologi",
    "VKVF": "Forbruk",
    # Tillegget 10.11 kl. 17:16: de sju nye i demoen, med bransjen i navnet.
    "BRKR": "Kraft",
    "STRM": "Kraft",
    "LYSV": "Kraft",
    "KVEI": "Eiendom",
    "FJHE": "Helse",
    "DATN": "Teknologi",
    "HAVR": "Shipping",
}
assert set(BRANSJE.values()) <= set(BRANSJENE)
assert set(DEMOBRANSJE.values()) <= set(BRANSJENE) and not set(DEMOBRANSJE) & set(BRANSJE)
# Gjennomgangen av 8.22 (BH3, ECH3, ECH4): de to gruppen tok ut, kan ikke
# følges, heller ikke med en bransje i aksje eller i et ønske fra før 8.22.
UTE = frozenset({"MULTI", "SCOIN"})
assert not UTE & set(BRANSJE)

# Story 8.22 (spørsmål 6): filteret på omsetning i «Følg en aksje».
# Story 8.43 (spørsmål 6, gruppens svar 11.12 kl. 12:15): tre nivåer, «over»,
# «mellom» og «lav», og «ikke». «under» fra før er et ukjent valg og gir «Alle».
OVER = "over"
MELLOM = "mellom"
LAV = "lav"
IKKE_MAALT = "ikke"
NIVAAENE = (OVER, MELLOM, LAV, IKKE_MAALT)


def nivaagrensene(grense: float | None = None, nedre: float | None = None) -> tuple[str, str]:
    """Story 8.43: valg.GRENSE_MNOK og valg.NIVAAGRENSE_MNOK som tekst, lest
    når siden vises, så en test kan bytte dem. Gjennomgangen 12.12 (L2, BL3,
    ECH2): den nedre grensen ligger strengt mellom 0 og GRENSE_MNOK, ellers
    ville knappene vist et nivå som «40–32 MNOK»."""
    import valg

    g = valg.GRENSE_MNOK if grense is None else grense
    n = valg.NIVAAGRENSE_MNOK if nedre is None else nedre
    if not 0 < n < g:
        raise ValueError(f"Den nedre grensen {n!r} ligger ikke mellom 0 og {g!r} MNOK.")
    return valg.hel_mnok(g), valg.hel_mnok(n)


# Gjennomgangen av 8.22 (BH7): grensen fra valg.GRENSE_MNOK, ikke skrevet inn.
# Story 8.38 (AK9): «(kan følges)» under grensen, regnet når siden vises, så
# en test kan bytte den. Story 8.43 (AK1, spørsmål 1–3): «Over 32 MNOK»,
# «10–32 MNOK (kan følges)», «Under 10 MNOK (kan følges)» og «Ikke målt
# ennå», med bare tall og ingen ord om nivået.
def omsetningsfilter(grense: float | None = None, nedre: float | None = None) -> tuple[tuple[str, str], ...]:
    g, n = nivaagrensene(grense, nedre)
    return (
        ("", "Alle"),
        (OVER, f"Over {g} MNOK"),
        (MELLOM, f"{n}–{g} MNOK (kan følges)"),
        (LAV, f"Under {n} MNOK (kan følges)"),
        (IKKE_MAALT, "Ikke målt ennå"),
    )


def omsetningsgruppe(a: "Foelgbar") -> str:
    """Story 8.38 (AK10): gruppen under «Målt omsetning» for en aksje, som
    filtrer() og data-omsetning i folg.html leser den. Story 8.43 (AK2,
    spørsmål 9): en aksje på en grense hører til nivået over, og nivået regnes
    av den uavrundede medianen, som merket. Over GRENSE_MNOK er det samme som
    uten merket (Foelgbar.utenfor), så merket og nivåene aldri spriker."""
    import valg

    if a.median is None:
        return IKKE_MAALT
    if not a.utenfor:
        return OVER
    return MELLOM if a.median >= valg.NIVAAGRENSE_MNOK * 1_000_000 else LAV


# Tillegg 3 til 8.22 (svarene 10.11 kl. 22:44): sorteringen erstatter kortet
# «Mest omsatt» med de tre forslagene, som testpersonen ønsket. Omsetningen
# er median omsetning, aldri kursen eller signalet (NFR-06).
OMSATT = "omsatt"
NAVN = "navn"
BRANSJEN = "bransje"
SORTERINGER = (
    (OMSATT, "Mest omsatt først"),
    (NAVN, "A–Å"),
    (BRANSJEN, "Bransje"),
)


def fast_bransje(kode: str) -> str | None:
    """Story 8.22: bransjen fra kontrollsjekken (BRANSJE), eller fra
    DEMOBRANSJE i demoen. Leses ved hvert kall, så en test kan bytte tabellen."""
    return BRANSJE.get(kode) or DEMOBRANSJE.get(kode)


def bransjen(tilkobling: sqlite3.Connection | None, kode: str) -> str | None:
    """Story 8.22 (spørsmål 1): bransjen en aksje følges med. Den faste
    bransjen, ellers bransjen i aksje for en aksje appen følger eller har
    fulgt (de 15 i demoen, en aksje som er tatt ut). None: aksjen kan ikke
    følges. Brukeren velger den aldri selv (svaret 10.11 kl. 13:38).
    MULTI og SCOIN (UTE) kan aldri følges (gjennomgangen, BH3, ECH3)."""
    if kode in UTE:
        return None
    fast = fast_bransje(kode)
    if fast is not None or tilkobling is None:
        return fast
    try:
        rad = tilkobling.execute("SELECT sektor FROM aksje WHERE symbol = ?", (kode,)).fetchone()
    except sqlite3.Error:
        return None
    return rad[0] if rad is not None and rad[0] in BRANSJENE else None


@dataclass(frozen=True)
class Foelgbar:
    """Story 8.22: en aksje «Følg en aksje» viser. median er i NOK, eller
    None når omsetningen ikke er målt; dag er dagen den ble målt i Oslo,
    eller den siste dagen med kurser når kursene er True (8.11c)."""

    kode: str
    navn: str
    bransje: str
    median: float | None
    dag: date | None
    kursene: bool

    @property
    def utenfor(self) -> bool:
        """Merket «Utenfor målingen» i lista, med samme grense som filteret
        (gjennomgangen, BH6). Ikke målt gir ikke merket her; raden sier
        «ikke målt ennå»."""
        return self.median is not None and utenfor_maalingen(self.median)


def foelgbare(
    tilkobling: sqlite3.Connection | None,
    opptatt: Collection[str],
    medianer: dict[str, tuple[float | None, date | None]],
) -> list[Foelgbar]:
    """Story 8.22: alle aksjene i lista over Oslo Børs som kan følges, uten
    dem i opptatt (i lista eller venter på å bli fulgt), sortert etter navnet
    (spørsmål 5, NFR-06). Siden sorterer dem med sorter() (tillegg 3). Medianen er den samme som i bransjelistene og
    merket: regnet av kursene for aksjene i medianer (medianene()), ellers
    den siste målingen i omsetning (2.13). Har den siste målingen feil, er
    aksjen ikke målt, som i Valglager.omsetning. Bare lesing."""
    if tilkobling is None:
        return []
    try:
        # Funnet 14.12 kl. 19:20: navnet uten « ASA» der det vises (kursdata.visningsnavn).
        boersen = [(k, visningsnavn(n)) for k, n in tilkobling.execute("SELECT kode, navn FROM boersliste")]
        sektorer = dict(tilkobling.execute("SELECT symbol, sektor FROM aksje").fetchall())
        maalt = {
            s: (m, t)
            for s, m, t in tilkobling.execute(
                "SELECT o.symbol, o.median_omsetning, o.maalt FROM omsetning o "
                "WHERE o.maalt = (SELECT max(maalt) FROM omsetning WHERE symbol = o.symbol)"
            )
        }
    except sqlite3.Error:
        return []
    ut = []
    for kode, navn in boersen:
        if kode in opptatt or kode in UTE:
            continue
        bransje = fast_bransje(kode) or (sektorer.get(kode) if sektorer.get(kode) in BRANSJENE else None)
        if bransje is None:
            continue
        if kode in medianer:
            median, dag = medianer[kode]
            ut.append(Foelgbar(kode, navn, bransje, median, dag, True))
            continue
        median, dag = None, None
        if kode in maalt:
            m, t = maalt[kode]
            try:
                dag = datetime.fromisoformat(t).astimezone(OSLO).date()
                median = float(m) if m is not None else None
            except (TypeError, ValueError):
                median, dag = None, None
        ut.append(Foelgbar(kode, navn, bransje, median, dag if median is not None else None, False))
    ut.sort(key=lambda a: (_norsk(a.navn), a.kode))
    return ut


# Gjennomgangen av 8.22 (ECH8): Æ, Ø og Å sist og i den rekkefølgen, som i
# norsk alfabet. Kodepunktene gir Å foran Æ og Ø.
_ALFABETET = str.maketrans({"æ": "{0", "ø": "{1", "å": "{2"})


def _norsk(navn: str) -> str:
    return navn.casefold().translate(_ALFABETET)


def filtrer(rader: list[Foelgbar], tekst: str, bransjer: Collection[str], omsetning: str) -> list[Foelgbar]:
    """Story 8.22: søket (ticker eller navn, hver for seg og uten forskjell
    på store og små bokstaver), bransjene og omsetningen (spørsmål 6). Det
    samme gjør hjelp.js i nettleseren mens man skriver, med data-kode og
    data-navn (gjennomgangen, BH5, ECH7); dette er veien uten skript.
    Tillegg 3 (svarene 10.11 kl. 22:44): flere bransjer kan velges samtidig,
    og ingen valgt er alle. Omsetningen gjelder i tillegg til bransjene.
    Story 8.46 (AK7): treffene står i soekeorden(), med dem som begynner med
    teksten først."""
    assert not isinstance(bransjer, str), "bransjene er en samling, ikke én tekst"
    tekst = tekst.strip().lower()
    ut = []
    for a in rader:
        if tekst and tekst not in a.kode.lower() and tekst not in a.navn.lower():
            continue
        if bransjer and a.bransje not in bransjer:
            continue
        # Story 8.43 (AK2): ett nivå per aksje, fra omsetningsgruppe().
        if omsetning in NIVAAENE and omsetningsgruppe(a) != omsetning:
            continue
        ut.append(a)
    return soekeorden(ut, tekst)


def begynner_med(a: Foelgbar, tekst: str) -> bool:
    """Story 8.46 (AK7): tickeren eller navnet begynner med teksten, uten
    forskjell på store og små bokstaver. FOLGLISTA.foran i hjelp.js gjør det
    samme med data-kode og data-navn."""
    tekst = tekst.strip().lower()
    return bool(tekst) and (a.kode.lower().startswith(tekst) or a.navn.lower().startswith(tekst))


def soekeorden(rader: list[Foelgbar], tekst: str) -> list[Foelgbar]:
    """Story 8.46 (AK7, funn 2 i README-prøven 13.12): med et søk står
    aksjene der tickeren eller navnet begynner med teksten, først, og treff
    inne i navnet etter. Innen hver gruppe står de som før, i sorteringen
    som er valgt (sorted er stabil). Uten søk er rekkefølgen den samme."""
    if not tekst.strip():
        return list(rader)
    return sorted(rader, key=lambda a: not begynner_med(a, tekst))


def sorter(rader: list[Foelgbar], sortering: str) -> list[Foelgbar]:
    """Tillegg 3 til 8.22: «Mest omsatt først» (OMSATT) ordner etter median
    omsetning de 3 siste månedene, høyest først, og de som ikke er målt, sist.
    Det er ingen rangering etter kursen eller signalet (NFR-06). «A–Å» (NAVN)
    ordner etter navnet, med Æ, Ø og Å sist, og «Bransje» (BRANSJEN) etter
    bransjen i samme rekkefølge som filteret, så navnet. Likt ordnes etter
    navnet og så tickeren. En ukjent sortering gir OMSATT."""
    if sortering == NAVN:
        return sorted(rader, key=lambda a: (_norsk(a.navn), a.kode))
    if sortering == BRANSJEN:
        # Gjennomgangen (BH4): en ukjent bransje sist, ikke en feil.
        rang = {b: i for i, b in enumerate(BRANSJENE)}
        return sorted(rader, key=lambda a: (rang.get(a.bransje, len(rang)), _norsk(a.navn), a.kode))
    return sorted(rader, key=lambda a: (a.median is None, -(a.median or 0.0), _norsk(a.navn), a.kode))


@dataclass(frozen=True)
class Ferdigaksje:
    """En aksje i en ferdig liste. Story 8.28: bransjen er aksjens egen, som
    lista over de mest omsatte trenger, fordi den har flere bransjer."""

    symbol: str
    navn: str
    median: float
    bransje: str = ""


# Story 8.28 (gruppens svar 12.11 kl. 20:04, spørsmål 15 i 9.11, FR-412): de
# mest omsatte på hele børsen, fra den samme målingen som bransjelistene, bare
# målte aksjer og uten kravet om åtte bransjer. Navnet, antallet og nøkkelen
# i adressen står her, ett sted.
# Story 8.53 (gruppens svar 20.12 kl. 21:20): like mange som taket i appen og
# bransjelistene, og navnet sier antallet. Var «De 15 mest omsatte» og 15.
# Gjennomgangen av 8.53 (TH1, gruppens svar kl. 23:34): antallet og navnet
# regnes av valg.TAK når de brukes, ikke én gang når modulen lastes, så de
# følger taket der appen leser det. Var konstantene MEST_OMSATTE_ANTALL = TAK
# og MEST_OMSATTE.
MEST_OMSATTE_NOEKKEL = "mest-omsatte"


def mest_omsatte_antall() -> int:
    """Story 8.53: like mange som taket i appen."""
    return valg.TAK


def mest_omsatte_navn() -> str:
    """Story 8.53: navnet sier antallet, som er taket i valg.TAK."""
    return f"De {mest_omsatte_antall()} mest omsatte"


def _aksjene_i_lista(tilkobling: sqlite3.Connection) -> tuple[set[str], list[tuple[str, str, float, str]]]:
    """Story 8.11b (svaret 08.11 kl. 22:06): aksjene appen foelger eller har
    fulgt, de 15 og de egne, maales ikke i 2.13. Medianen regnes her, naar
    siden vises, av kursene i basen med samme vindu og utregning som 2.13
    (omsetningsregning), til den siste dagen med kurser i basen. Gjennomgangen
    (ECH1): ogsaa en aksje som er tatt ut av lista, saa den ikke faller ut av
    bransjelistene foer 2.13 har maalt den. Bransjen er den i aksje, og bare
    aksjer som staar i boersliste er med. Gir symbolene som er regnet her, og
    [(symbol, navn, median, bransje)] for dem som fikk en median."""
    # Gjennomgangen av 8.11b (BH4, ECH4): den siste dagen leses med
    # primaernoekkelen (symbol, dato) for hver aksje, ikke ved aa lese hele kurs.
    siste = tilkobling.execute(
        "SELECT max(m) FROM (SELECT (SELECT max(dato) FROM kurs WHERE symbol = a.symbol) AS m FROM aksje a)"
    ).fetchone()[0]
    try:
        fra, til = vindu(date.fromisoformat(siste))
    except (TypeError, ValueError):
        # Ingen kurser, eller en dato som ikke kan leses (BH5): ingen lister herfra.
        return set(), []
    dag = til.isoformat()
    # Funnet 14.12 kl. 19:20: navnet uten « ASA» der det vises.
    # Story 8.54 (g, gruppens svar 20.12 kl. 21:57): appens navn (aksje.navn)
    # først, så navnet fra børslista, som «Vår Energi» og ikke «Var Energi».
    lista = [
        (s, visningsnavn(n), sektor, i)
        for s, n, sektor, i in tilkobling.execute(
            "SELECT a.symbol, COALESCE(NULLIF(a.navn, ''), b.navn), a.sektor, "
            "(a.inn IS NULL OR a.inn <= ?) AND (a.ut IS NULL OR a.ut > ?) "
            "FROM aksje a JOIN boersliste b ON b.kode = a.symbol",
            (dag, dag),
        )
    ]
    # Gjennomgangen av 8.11b (BH4, ECH4): kursene i vinduet for alle aksjene
    # i én spoerring, ikke én per aksje. CROSS JOIN holder rekkefoelgen, saa
    # kurs leses med primaernoekkelen (symbol, dato) for hver aksje og ikke
    # gaas gjennom i sin helhet (gjennomgangen av 9.10, ECH2).
    kursene: dict[str, list[dict]] = {}
    for symbol, dato, slutt, volum in tilkobling.execute(
        "SELECT k.symbol, k.dato, k.slutt, k.volum FROM aksje a JOIN boersliste b ON b.kode = a.symbol "
        "CROSS JOIN kurs k ON k.symbol = a.symbol WHERE k.dato BETWEEN ? AND ?",
        (fra.isoformat(), til.isoformat()),
    ):
        kursene.setdefault(symbol, []).append({"date": dato, "close": slutt, "volume": volum})
    ut = []
    for symbol, navn, sektor, _ in lista:
        median = regn_ut(symbol, kursene.get(symbol, []), fra, til).median
        if median is not None:
            ut.append((symbol, navn, median, sektor))
    # En aksje i lista bruker aldri en eldre maaling (BH3); en som er tatt ut
    # og ikke har kurser i vinduet, kan ha en nyere maaling fra 2.13.
    return {symbol for symbol, _, _, i_lista in lista if i_lista} | {symbol for symbol, *_ in ut}, ut


def lister(tilkobling: sqlite3.Connection | None) -> dict[str, list[Ferdigaksje]]:
    """{bransje: opptil TAK aksjer}, med høyest omsetning først, i
    rekkefølgen bransjene har i BRANSJENE. En bransje uten målte aksjer har
    ingen liste. Bare lesing. Mangler tabellene, er det ingen lister.
    Story 8.11b: aksjene i lista er med, med medianen regnet av kursene."""
    return begge(tilkobling)[0]


def mest_omsatte(tilkobling: sqlite3.Connection | None) -> list[Ferdigaksje]:
    """Story 8.28 (FR-412): de mest_omsatte_antall() aksjene med høyest median
    omsetning på hele børsen, med høyest først, fra de samme radene som
    lister(). Bare aksjer med en bransje, så hver kan følges, og uten kravet
    om åtte bransjer. Bare lesing. Mangler tabellene, er lista tom."""
    return begge(tilkobling)[1]


def begge(tilkobling: sqlite3.Connection | None) -> tuple[dict[str, list[Ferdigaksje]], list[Ferdigaksje]]:
    """Story 8.28: (lister(), mest_omsatte()) av de samme radene, regnet én
    gang, så siden regner dem én gang (gjennomgangen av 8.11c, BH4, ECH2)."""
    if tilkobling is None:
        return {}, []
    try:
        rader = _radene(tilkobling)
    except sqlite3.Error:
        return {}, []
    mest = [Ferdigaksje(s, n, float(m), b) for s, n, m, b in rader if b in BRANSJENE][: mest_omsatte_antall()]
    etter_bransje: dict[str, list[Ferdigaksje]] = {}
    for symbol, navn, median, bransje in rader:
        if bransje not in BRANSJENE:
            continue
        liste = etter_bransje.setdefault(bransje, [])
        # Gjennomgangen av 8.53 (svaret kl. 23:40, punkt 2): valg.TAK, ikke en kopi fra importen.
        if len(liste) < valg.TAK:
            liste.append(Ferdigaksje(symbol, navn, float(median)))
    return {b: etter_bransje[b] for b in BRANSJENE if b in etter_bransje}, mest


def _radene(tilkobling: sqlite3.Connection) -> list[tuple[str, str, float, str | None]]:
    """[(symbol, navn, median, bransje)] for alle målte aksjer, med høyest
    median først, som lister() og mest_omsatte() bygger på. Story 8.28:
    flyttet hit fra lister() uten endring. Reiser sqlite3.Error."""
    # Funnet 14.12 kl. 19:20: navnet uten « ASA» der det vises.
    # Story 8.54 (g): appens navn først for en aksje appen følger eller har
    # fulgt, ellers navnet fra børslista.
    maalte = [
        (s, visningsnavn(n), m)
        for s, n, m in tilkobling.execute(
            "SELECT o.symbol, COALESCE(NULLIF(a.navn, ''), b.navn), o.median_omsetning FROM omsetning o "
            "JOIN boersliste b ON b.kode = o.symbol LEFT JOIN aksje a ON a.symbol = o.symbol "
            "WHERE o.maalt = (SELECT max(maalt) FROM omsetning WHERE symbol = o.symbol) "
            "AND o.median_omsetning IS NOT NULL"
        )
    ]
    regnet, i_lista = _aksjene_i_lista(tilkobling)
    sektorer = dict(tilkobling.execute("SELECT symbol, sektor FROM aksje").fetchall())
    # Story 8.11b: for en aksje appen har kurser for, gjelder medianen regnet
    # av kursene, ogsaa om den har en eldre maaling i omsetning (spoersmaal 4).
    # Gjennomgangen (BH3, VG1): ogsaa naar den ikke fikk en median i vinduet.
    # En maalt aksje appen har fulgt, men som ikke staar i BRANSJE (de 15),
    # faar bransjen i aksje (gjennomgangen, ECH1, sektorer over).
    # Story 8.22: den faste bransjen foerst, ogsaa for aksjene i lista (spoersmaal 3).
    rader = [(s, n, float(m), fast_bransje(s) or sektorer.get(s)) for s, n, m in maalte if s not in regnet]
    rader += [(s, n, float(m), fast_bransje(s) or b) for s, n, m, b in i_lista]
    # Gjennomgangen av 8.28 (ECH1): MULTI og SCOIN (UTE) kan aldri følges, så de
    # står ikke i noen ferdig liste, heller ikke med en bransje i aksje.
    rader = [r for r in rader if r[0] not in UTE]
    rader.sort(key=lambda r: (-r[2], r[0]))
    return rader


def medianene(tilkobling: sqlite3.Connection | None) -> dict[str, tuple[float | None, date | None]]:
    """Story 8.11c (spoersmaal 9 i 8.11b): medianen lister() bruker for hver
    aksje som regnes av kursene i basen, med den siste dagen med kurser for
    aksjen: {symbol: (median i NOK eller None, dagen eller None)}. En aksje
    som ikke staar her, har bare den siste maalingen i omsetning (2.13), som
    foer. Merket «Utenfor målingen» bruker dette, saa merket og de ferdige
    listene regner likt. Bare lesing. Mangler tabellene, er den tom.
    Gjennomgangen (BH1, ECH1): dagen er aksjens egen siste dag med kurser,
    ikke basens, saa en aksje som er tatt ut, ikke staar med en dag den ikke
    har kurser for."""
    if tilkobling is None:
        return {}
    try:
        regnet, i_lista = _aksjene_i_lista(tilkobling)
        if not regnet:
            return {}
        plasser = ", ".join("?" * len(regnet))
        dagene = dict(
            tilkobling.execute(
                f"SELECT symbol, max(dato) FROM kurs WHERE symbol IN ({plasser}) GROUP BY symbol", tuple(regnet)
            ).fetchall()
        )
    except sqlite3.Error:
        return {}
    medianer = {symbol: median for symbol, _, median, _ in i_lista}
    ut = {}
    for symbol in regnet:
        try:
            dag = date.fromisoformat(dagene[symbol]) if dagene.get(symbol) else None
        except (TypeError, ValueError):
            dag = None
        ut[symbol] = (medianer.get(symbol), dag)
    return ut


def omsetningen(tilkobling: sqlite3.Connection, medianer: dict, symbol: str) -> tuple[float | None, date | None, bool]:
    """Story 8.11c (spørsmål 9 i 8.11b): medianen for merket «Utenfor
    målingen», den samme som i de ferdige listene. For en aksje som regnes av
    kursene (medianer, fra medianene()), er det medianen av kursene til den
    siste dagen med kurser; ellers den siste målingen i omsetning (2.13).
    Gir (median i NOK eller None, dagen, regnet av kursene).
    Story 10.14 (G12 i kodegjennomgangen av v1): flyttet hit fra
    app._omsetningen uten endring, så siden og hentingen leser den samme.
    Reiser sqlite3.Error, og ValueError for en måling som ikke kan leses."""
    if symbol in medianer:
        median, dag = medianer[symbol]
        return median, dag, True
    median, maalt = siste_maaling(tilkobling, symbol)
    return median, maalt, False


def egne_utenfor(tilkobling: sqlite3.Connection, medianer: dict | None = None) -> frozenset[str]:
    """Story 10.14 (G12 i kodegjennomgangen av v1): de egne aksjene i lista
    som merkes «Utenfor målingen». Én regel for merket på siden (app.py) og
    for merket hentingen sender til modellen (ki_tekst.py): aksjen er tatt
    inn fra et ønske (valg.egne_i_lista), og omsetningen() er under
    GRENSE_MNOK eller ikke målt (valg.utenfor_maalingen). De 15 er målt
    (malinger.md §36) og er aldri med. medianer er medianene() når kalleren
    alt har regnet dem. Uten egne aksjer regnes de ikke. Bare lesing.
    Reiser som omsetningen()."""
    egne = egne_i_lista(tilkobling)
    if not egne:
        return frozenset()
    if medianer is None:
        medianer = medianene(tilkobling)
    return frozenset(s for s in egne if utenfor_maalingen(omsetningen(tilkobling, medianer, s)[0]))
