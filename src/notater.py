"""Mine notater: porten for notatene, uten I/O - story 8.21, AD-3, AD-10,
AD-16 (gruppens svar 10.11 kl. 14:32).

Notatene er et eget datasett med webserveren som eneste skriver, som Min
liste, ønskene og innstillingene. Et notat har aksjen, dagen siden viste da
det ble skrevet, teksten og tidspunktet det ble lagret. Det kan slettes, men
ikke endres (spørsmål 7 i spec-8-21-egne-notater-paa-aksjesiden.md).

Story 8.37b (gruppens svar 07.12.2026 kl. 10:49): en aksje har ett kort. Det
første notatet står som før, og det som skrives om aksjen senere, er linjer
med hver sin dato (Notatlinje). En linje kan ikke endres, og «Slett» tar
kortet med linjene. Rettet 2026-12-13 (gjennomgangen, AKF6): før sto «En
linje kan verken endres eller slettes for seg», som 8.44 endret.

Story 8.44 (beskjeden 11.12 kl. 18:10, gruppens svar kl. 18:40 på spørsmål 4):
en linje kan slettes for seg med «Slett linja», og settes inn igjen med samme
dag, tekst og tidspunkt med «Angre» (slett_linje og sett_inn_linje). En linje
kan fortsatt ikke endres.

«Etterpå» under hvert notat står i etterpaa.py. Her står porten og
minneutgaven, uten andre importer enn standardbiblioteket, så
lagring_sqlite.py kan importere den. SQLite-adapteren er SqliteNotatlager i
lagring_sqlite.py.
"""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date, datetime
from typing import Protocol, runtime_checkable

# Spørsmål 2: høyst 280 tegn, også i CHECK i 0012.
MAKS_TEGN = 280


class UgyldigNotat(ValueError):
    """Teksten er tom eller for lang, eller aksjen står ikke i lista."""


@dataclass(frozen=True)
class Notat:
    id: int
    symbol: str
    dato: date
    tekst: str
    laget: datetime


@dataclass(frozen=True)
class Notatlinje:
    """En linje som er lagt til i et kort (story 8.37b). notat er id-en til
    kortets første notat."""

    id: int
    notat: int
    dato: date
    tekst: str
    laget: datetime


@dataclass(frozen=True)
class Kort:
    """Kortet for en aksje: det første notatet, og linjene som er lagt til,
    i den rekkefølgen de ble skrevet (gruppens svar 08.12.2026 kl. 15:27 på
    spørsmål 38), så den som ble skrevet sist, står nederst."""

    notat: Notat
    linjer: tuple[Notatlinje, ...] = ()

    @property
    def sist(self) -> tuple:
        """Nøkkelen kortene sorteres etter: når det sist ble skrevet i
        kortet (svaret på spørsmål 21 og 38), så kortet «du skrev i sist»,
        står øverst. Dagen skiller bare tekster med samme tidspunkt."""
        nyeste = self.nyeste
        return (nyeste.laget, nyeste.dato, self.notat.id)

    @property
    def nyeste(self) -> "Notat | Notatlinje":
        """Den nyeste teksten i kortet: linja som ble skrevet sist, eller
        det første notatet når kortet ikke har linjer."""
        return self.linjer[-1] if self.linjer else self.notat

    def er_dobbel_post(self, dato: date, renset: str) -> bool:
        """Er teksten, slik den lagres, og dagen lik kortets nyeste tekst
        (svaret på spørsmål 37)?"""
        return self.nyeste.dato == dato and self.nyeste.tekst == renset


class HarKort(UgyldigNotat):
    """Aksjen har alt et kort; teksten legges til som en linje i stedet."""


class LikTekst(UgyldigNotat):
    """Teksten er lik kortets nyeste tekst, med samme dag: en dobbel post.
    Ingenting lagres, og siden svarer som etter den første (gruppens svar
    08.12.2026 kl. 15:27 på spørsmål 37). er_linje sier om den nyeste teksten
    er en linje, og ikke det første notatet."""

    def __init__(self, melding: str, *, er_linje: bool):
        super().__init__(melding)
        self.er_linje = er_linje


@runtime_checkable
class Notatlager(Protocol):
    """Porten med skrivesiden for notatene (AD-3, navneregelen i spinen)."""

    def notater(self, symbol: str) -> list[Notat]:
        """Det første notatet for aksjen, eller ingen. Fra 8.37b har en
        aksje høyst ett."""

    def kort(self, symbol: str) -> Kort | None:
        """Kortet for aksjen, med linjene, eller None."""

    def alle_kort(self) -> list[Kort]:
        """Alle kortene, det med den nyeste teksten først."""

    def skriv(self, symbol: str, dato: date, tekst: str, laget: datetime, *, foelg: bool = False) -> Notat:
        """Lagrer det første notatet i et nytt kort. Teksten renskes med
        rens(), og en tom eller for lang tekst og et symbol som ikke står i
        lista, avvises. HarKort når aksjen alt har et kort. Med foelg får
        aksjen stjerne i Min liste i samme transaksjon."""

    def legg_til(self, symbol: str, dato: date, tekst: str, laget: datetime, *, foelg: bool = False) -> Notatlinje:
        """Legger en linje til kortet for aksjen. Avvises uten et kort, for
        en aksje som ikke står i lista, og for en dag før kortets første.
        LikTekst, uten at noe lagres, når teksten og dagen er lik kortets
        nyeste tekst (en dobbel post, svaret på spørsmål 37).
        Med foelg får aksjen stjerne i Min liste i samme transaksjon, som i
        skriv (FR-208, gjennomgangen 08.12, GT1)."""

    def slett(self, symbol: str, notat_id: int) -> bool:
        """Sletter kortet med linjene når det hører til aksjen. Gir om noe
        ble slettet."""

    def slett_linje(self, symbol: str, linje_id: int) -> Notatlinje | None:
        """Story 8.44: sletter linja når den står i kortet for aksjen, og gir
        den slettede linja, eller None når ingenting ble slettet."""

    def sett_inn_linje(self, symbol: str, linje: Notatlinje) -> Notatlinje | None:
        """Story 8.44: «Angre» setter linja inn igjen i kortet den sto i, med
        samme dag, tekst og tidspunkt, så den får samme plass (sorter_linjer).
        Id-en kan bli en annen. None når kortet ikke lenger finnes eller
        aksjen ikke står i lista."""


def rens(tekst: object) -> str:
    """Teksten slik den lagres: ett avsnitt, uten mellomrom før og etter
    (spørsmål 2). UgyldigNotat når den er tom eller over MAKS_TEGN."""
    if not isinstance(tekst, str):
        raise UgyldigNotat("notatet må være tekst")
    renset = " ".join(tekst.split())
    # Gjennomgangen (BH9, ECH5): tegn uten bredde, som U+200B, er ikke
    # mellomrom for split(), men et notat med bare dem er like tomt.
    if not any(tegn.isprintable() and not tegn.isspace() for tegn in renset):
        raise UgyldigNotat("notatet er tomt")
    if len(renset) > MAKS_TEGN:
        raise UgyldigNotat(f"notatet har over {MAKS_TEGN} tegn")
    return renset


def sorter(notater: Iterable[Notat]) -> list[Notat]:
    """Den nyeste notatdagen først, og det sist lagrede først samme dag."""
    return sorted(notater, key=lambda n: (n.dato, n.laget, n.id), reverse=True)


def sorter_linjer(linjer: Iterable[Notatlinje]) -> tuple[Notatlinje, ...]:
    """Linjene i et kort, i den rekkefølgen de ble skrevet (laget, så
    id), ikke etter dagen de har (svaret på spørsmål 38)."""
    return tuple(sorted(linjer, key=lambda linje: (linje.laget, linje.id)))


def starten(tekst: str, antall: int = 4) -> str:
    """Story 8.44 (gjennomgangen 13.12, BL10): de første ordene i en linje,
    med « …» når det er flere, så knappen «Slett linja» og kvitteringen sier
    hvilken linje det er, ikke bare dagen."""
    ordene = tekst.split()
    return " ".join(ordene[:antall]) + (" …" if len(ordene) > antall else "")


def sorter_kort(kort: Iterable[Kort]) -> list[Kort]:
    """Kortet med den nyeste teksten først."""
    return sorted(kort, key=lambda k: k.sist, reverse=True)


def kontroller_dag(dato: object) -> None:
    if not isinstance(dato, date) or isinstance(dato, datetime):
        raise UgyldigNotat("dagen må være en dato")


class MinneNotatlager:
    """Notatlager i minnet, for testene. Samme kontrakt som SQLite-adapteren.
    merkede er aksjene som har fått stjerne med foelg."""

    def __init__(self, symboler: Iterable[str]):
        self._symboler = frozenset(symboler)
        self._notater: dict[int, Notat] = {}
        self._linjer: dict[int, Notatlinje] = {}
        self._neste = 1
        self._neste_linje = 1
        self.merkede: set[str] = set()

    def notater(self, symbol: str) -> list[Notat]:
        return sorter(n for n in self._notater.values() if n.symbol == symbol)

    def _kortet(self, notat: Notat) -> Kort:
        return Kort(notat, sorter_linjer(linje for linje in self._linjer.values() if linje.notat == notat.id))

    def kort(self, symbol: str) -> Kort | None:
        notatene = self.notater(symbol)
        return self._kortet(notatene[0]) if notatene else None

    def alle_kort(self) -> list[Kort]:
        return sorter_kort(self._kortet(n) for n in self._notater.values())

    def skriv(self, symbol: str, dato: date, tekst: str, laget: datetime, *, foelg: bool = False) -> Notat:
        if symbol not in self._symboler:
            raise UgyldigNotat(f"{symbol!r} står ikke i lista")
        # Gjennomgangen (BH10): samme kontroll av dagen som SQLite-adapteren.
        kontroller_dag(dato)
        renset = rens(tekst)
        if self.notater(symbol):
            raise HarKort(f"{symbol!r} har alt et kort")
        notat = Notat(self._neste, symbol, dato, renset, laget)
        self._notater[notat.id] = notat
        self._neste += 1
        if foelg:
            self.merkede.add(symbol)
        return notat

    def legg_til(self, symbol: str, dato: date, tekst: str, laget: datetime, *, foelg: bool = False) -> Notatlinje:
        renset = rens(tekst)
        kontroller_dag(dato)
        notatene = self.notater(symbol)
        if symbol not in self._symboler or not notatene:
            raise UgyldigNotat(f"{symbol!r} har ikke et kort")
        if dato < notatene[0].dato:
            raise UgyldigNotat("en linje kan ikke få en dag før notatet")
        kortet = self._kortet(notatene[0])
        if kortet.er_dobbel_post(dato, renset):
            raise LikTekst(f"{symbol!r} har alt teksten", er_linje=bool(kortet.linjer))
        linje = Notatlinje(self._neste_linje, notatene[0].id, dato, renset, laget)
        self._linjer[linje.id] = linje
        self._neste_linje += 1
        if foelg:
            self.merkede.add(symbol)
        return linje

    def slett(self, symbol: str, notat_id: int) -> bool:
        notat = self._notater.get(notat_id)
        if notat is None or notat.symbol != symbol:
            return False
        del self._notater[notat_id]
        self._linjer = {id_: linje for id_, linje in self._linjer.items() if linje.notat != notat_id}
        return True

    def slett_linje(self, symbol: str, linje_id: int) -> Notatlinje | None:
        linje = self._linjer.get(linje_id)
        kort = self.kort(symbol)
        if linje is None or kort is None or linje.notat != kort.notat.id:
            return None
        del self._linjer[linje_id]
        return linje

    def sett_inn_linje(self, symbol: str, linje: Notatlinje) -> Notatlinje | None:
        kort = self.kort(symbol)
        if symbol not in self._symboler or kort is None or kort.notat.id != linje.notat:
            return None
        ny = Notatlinje(self._neste_linje, linje.notat, linje.dato, linje.tekst, linje.laget)
        self._linjer[ny.id] = ny
        self._neste_linje += 1
        return ny
