"""Story 3.4h: sidene for de oppdiktede selskapene i demoen.

Tegningene og bobler.json i static/investorsider/ er kopier av filene i
docs/bilder/investorsider/, godkjent 24.10 kl. 13:43, og en test krever at
de er byte for byte like. Skriften per selskap er tabellen i LESMEG.md der.
Ingenting hentes fra nettet (AD-2), og siden har ingen kurs, ingen endring
og ingen tekst om kjøp eller salg (NFR-06).

Story 8.44 (gruppens svar 11.12 kl. 20:41, AK28): alle demoaksjene har en
side. De 15 i DEMOUNIVERS og Vikvåg Forbruk har tegning, merket
«Illustrasjon laget av KI». De andre har en enkel side med samme oppsett og
teksten nederst, uten tegning og uten boble. Demoaksjene er 27, 16 med
tegning og 11 uten (gruppens svar 12.12 kl. 17:40), fordi de tre i
EGNE_I_DEMOEN også står i DEMOBOERSEN.
"""

import json
import re
from dataclasses import dataclass
from functools import cache
from html import unescape
from pathlib import Path

from demo import DEMOBOERSEN, DEMOUNIVERS, EGNE_I_DEMOEN
from ferdige_lister import fast_bransje
from kursdata import Aksje

MAPPE = Path(__file__).resolve().parent / "static" / "investorsider"
# Tegningen er 560 × 400 px, og plassen i bobler.json er piksler fra
# tegningens øvre venstre hjørne (LESMEG.md).
BREDDE = 560
HOYDE = 400


@dataclass(frozen=True)
class Skrift:
    """Skriften i navnet og symbolet i logoen. store: skriften viser navnet
    med store bokstaver, men det står med stor forbokstav i HTML-en
    (gruppens svar 24.10 kl. 13:03). sperring er i px."""

    familie: str
    vekt: int
    kursiv: bool = False
    store: bool = False
    sperring: int = 0
    kapiteler: bool = False


# Familiene har hver sin klasse i stil.css, så malen ikke skriver navnet på
# skriften.
KLASSER = {
    "Inter Display": "skrift-inter",
    "Lora": "skrift-lora",
    "Liberation Mono": "skrift-mono",
    "IBM Plex Sans": "skrift-plex",
    "Newsreader": "skrift-newsreader",
    "Newsreader 72": "skrift-newsreader-72",
}

# Tabellene «Sidene med tegning» og «Sidene uten tegning» i
# docs/bilder/investorsider/LESMEG.md.
SKRIFTER = {
    "BRFE": Skrift("Inter Display", 900, store=True),
    "HVDO": Skrift("Lora", 700),
    "NLYS": Skrift("Inter Display", 200, store=True, sperring=3),
    "SLVP": Skrift("Newsreader", 600),
    "FJSB": Skrift("Lora", 500, kapiteler=True),
    "TRHF": Skrift("IBM Plex Sans", 600),
    "VRDS": Skrift("Liberation Mono", 700),
    "KVST": Skrift("Lora", 400, store=True, sperring=4),
    "JGRD": Skrift("IBM Plex Sans", 500),
    "BLGT": Skrift("Inter Display", 800, kursiv=True),
    "LSTF": Skrift("Liberation Mono", 400, store=True),
    "SGNT": Skrift("Inter Display", 700),
    "LKSV": Skrift("Lora", 600, kursiv=True),
    "TROY": Skrift("IBM Plex Sans", 400, store=True, sperring=2),
    "MTFJ": Skrift("Newsreader 72", 500),
    # Story 8.44 (AK28): Vikvåg Forbruk med tegning, og de 11 uten, med
    # snittene appen alt har.
    "VKVF": Skrift("Lora", 700),
    "HAVR": Skrift("Inter Display", 800, kursiv=True),
    "HVLK": Skrift("Inter Display", 700),
    "BRKR": Skrift("Inter Display", 900, store=True),
    "NRDE": Skrift("Newsreader", 600),
    "SKRH": Skrift("IBM Plex Sans", 500),
    "TNDT": Skrift("Liberation Mono", 700),
    "STRM": Skrift("IBM Plex Sans", 600, store=True, sperring=2),
    "LYSV": Skrift("Lora", 400),
    "KVEI": Skrift("Lora", 500, kapiteler=True),
    "FJHE": Skrift("Newsreader 72", 500),
    "DATN": Skrift("Liberation Mono", 400, store=True),
}


def demoaksjene() -> dict[str, Aksje]:
    """Story 8.44: hver demoaksje én gang, i rekkefølgen i demo.py. Bransjen
    for dem i DEMOBOERSEN er den faste fra ferdige_lister.DEMOBRANSJE."""
    ut: dict[str, Aksje] = {}
    for a in (*DEMOUNIVERS, *EGNE_I_DEMOEN):
        ut.setdefault(a.symbol, a)
    for symbol, navn in DEMOBOERSEN:
        ut.setdefault(symbol, Aksje(symbol, f"{symbol}.OL", navn, fast_bransje(symbol) or ""))
    return ut


@dataclass(frozen=True)
class Demoside:
    symbol: str
    navn: str
    bransje: str
    skrift: Skrift
    # Story 8.44: en side uten tegning har heller ikke boble, så feltene
    # under er tomme.
    slagord: str = ""
    # Teksten i <desc> i tegningen, som alt (spørsmål 6).
    beskrivelse: str = ""
    tegning: str | None = None
    # Boblen i prosent av tegningen, så den følger tegningen (del C).
    venstre: float = 0.0
    topp: float = 0.0
    bredde: float = 0.0
    # Halen i tegningens piksler, til points= i en SVG med samme mål.
    flate: str = ""
    strek: str = ""

    @property
    def klasser(self) -> str:
        s = self.skrift
        return " ".join(
            [KLASSER[s.familie]]
            + (["kursiv"] if s.kursiv else [])
            + (["store"] if s.store else [])
            + (["kapiteler"] if s.kapiteler else [])
        )

    @property
    def stil(self) -> str:
        return f"--vekt: {self.skrift.vekt}; --sperring: {self.skrift.sperring}px;"

    @property
    def boblestil(self) -> str:
        return f"--venstre: {self.venstre:.4f}%; --topp: {self.topp:.4f}%; --bredde: {self.bredde:.4f}%;"


@cache
def _bobler() -> dict:
    return json.loads((MAPPE / "bobler.json").read_text(encoding="utf-8"))["selskaper"]


def _beskrivelse(fil: Path) -> str:
    treff = re.search(r"<desc[^>]*>(.*?)</desc>", fil.read_text(encoding="utf-8"), re.DOTALL)
    return " ".join(unescape(treff.group(1)).split()) if treff else ""


def _punkter(punkter: list[list[float]]) -> str:
    return " ".join(f"{x:g},{y:g}" for x, y in punkter)


def demoside(symbol: str) -> Demoside | None:
    """Siden for en demoaksje, eller None for et annet symbol. Story 8.44:
    med tegning når bobler.json har selskapet, ellers den enkle siden."""
    aksje = demoaksjene().get(symbol)
    if aksje is None:
        return None
    boble = _bobler().get(symbol)
    fil = MAPPE / f"{symbol.lower()}.svg"
    if boble is None:
        return Demoside(symbol=aksje.symbol, navn=aksje.navn, bransje=aksje.sektor, skrift=SKRIFTER[symbol])
    return Demoside(
        symbol=aksje.symbol,
        navn=aksje.navn,
        bransje=aksje.sektor,
        skrift=SKRIFTER[symbol],
        slagord=boble["slagord"],
        beskrivelse=_beskrivelse(fil),
        tegning=f"/static/investorsider/{fil.name}",
        venstre=100 * boble["boble"]["venstre"] / BREDDE,
        topp=100 * boble["boble"]["topp"] / HOYDE,
        bredde=100 * boble["boble"]["bredde"] / BREDDE,
        flate=_punkter(boble["hale"]["flate"]),
        strek=_punkter(boble["hale"]["strek"]),
    )


# Story 8.26 (gruppens svar 11.11 kl. 20:28, tillegg 12): siden for «Åpne
# eodhd.com» i demoen, med tegningen i static/demo/ og boblen etter det første
# forslaget i spesifikasjonen. Plassen er piksler i tegningen, som i bobler.json.
EODHD_BOBLE = "Nøkkelen? Den ligger under matta, sammen med de 20 kallene."
EODHD_TEGNING = Path(__file__).resolve().parent / "static" / "demo" / "eodhd.svg"


@dataclass(frozen=True)
class EodhdDemoside:
    boble: str
    beskrivelse: str
    venstre: float
    topp: float
    bredde: float
    flate: str
    strek: str

    @property
    def boblestil(self) -> str:
        return f"--venstre: {self.venstre:.4f}%; --topp: {self.topp:.4f}%; --bredde: {self.bredde:.4f}%;"


def eodhd_demoside() -> EodhdDemoside:
    """Siden knappen i steg 1 går til i demoen."""
    return EodhdDemoside(
        boble=EODHD_BOBLE,
        beskrivelse=_beskrivelse(EODHD_TEGNING),
        venstre=100 * 284 / BREDDE,
        topp=100 * 4 / HOYDE,
        bredde=100 * 270 / BREDDE,
        flate=_punkter([[378, 112], [396, 160], [414, 112]]),
        strek=_punkter([[378, 116.3], [396, 160], [414, 116.3]]),
    )
