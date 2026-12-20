"""MinneKILogg: KI-loggen i minnet, for testene - story 4.2.

Samme regler som SQLite-adapteren i story 4.3: bare inneveerende boersdag,
og en rad som finnes, staar. Hele porten proeves mot denne, uten database.
"""

from collections.abc import Callable
from datetime import datetime

from boersdag import innevaerende_boersdag, norsk_dato
from kilogg import Emne, IkkeInnevaerendeBoersdag, KIRad, Reservetekst, UgyldigKIRad


class MinneKILogg:
    """KILogg i minnet. Klokka leses ved hvert kall til skriv."""

    def __init__(self, klokke: Callable[[], datetime]):
        if not callable(klokke):
            raise TypeError(f"klokke maa kunne kalles, fikk {klokke!r}")
        self._klokke = klokke
        self._rader: dict[Emne, KIRad] = {}
        self._reserver: dict[Emne, Reservetekst] = {}

    def _innevaerende(self, emne: Emne) -> None:
        naa = self._klokke()
        if not isinstance(naa, datetime) or naa.tzinfo is None:
            raise TypeError(f"klokka maa gi et tidspunkt med sone, ga {naa!r}")
        dagens = innevaerende_boersdag(norsk_dato(naa))
        if emne.dato != dagens:
            raise IkkeInnevaerendeBoersdag(
                f"{emne.dato.isoformat()} er ikke inneveerende boersdag "
                f"({dagens.isoformat()}). En eldre rad kan ikke skrives (AD-7)."
            )

    def skriv(self, rad: KIRad) -> bool:
        if not isinstance(rad, KIRad):
            raise TypeError(f"rad maa vaere KIRad, fikk {rad!r}")
        self._innevaerende(rad.emne)
        if rad.emne in self._rader:
            return False
        self._rader[rad.emne] = rad
        return True

    def les(self, emne: Emne) -> KIRad | None:
        if not isinstance(emne, Emne):
            raise TypeError(f"emne maa vaere Emne, fikk {emne!r}")
        return self._rader.get(emne)

    def les_alle(self) -> list[KIRad]:
        return sorted(self._rader.values(), key=lambda rad: rad.emne.dato)

    def skriv_reserve(self, reserve: Reservetekst) -> bool:
        """Story 4.4: som triggerne i 0018_reservetekst.sql."""
        if not isinstance(reserve, Reservetekst):
            raise TypeError(f"reserve maa vaere Reservetekst, fikk {reserve!r}")
        self._innevaerende(reserve.emne)
        rad = self._rader.get(reserve.emne)
        if rad is None or rad.besto or rad.tekst is None:
            raise UgyldigKIRad("en reservetekst krever en KI-tekst kontrollen stoppet for samme emne")
        if reserve.emne in self._reserver:
            return False
        self._reserver[reserve.emne] = reserve
        return True

    def les_reserve(self, emne: Emne) -> Reservetekst | None:
        if not isinstance(emne, Emne):
            raise TypeError(f"emne maa vaere Emne, fikk {emne!r}")
        return self._reserver.get(emne)
