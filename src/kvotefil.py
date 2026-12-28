"""Kallene som er igjen av dagens hos EODHD - story 2.28, del 2.

Hentingen og maalingen leser /api/user (gratis) og lagrer tallene her, i
kvote.json ved siden av basen (gruppens svar 23.12 kl. 21:42, 4a: Docker deler
bare data/db med webserveren). Webserveren leser bare fila og gjoer ingen
nettkall (AD-10). Denne modulen importerer derfor ikke fetch_prices.

Fila har fire felt: sjekket (UTC), dato_gmt, brukt og grense. Navn, e-post,
noekkel og bonuskvoten lagres ikke. Stien regnes av basens, saa en test med
basen under tmp_path aldri treffer data/.
"""

import json
import os
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from time import sleep

from boersdag import OSLO

FILNAVN = "kvote.json"
# Story 8.57 (ECH3 i gjennomgangen av 2.28 del 2): ventingen i sekunder foer
# hvert nytt forsoek paa aa bytte inn fila.
VENTINGEN = (0.05, 0.1, 0.2, 0.4)


@dataclass(frozen=True)
class Kvotelesing:
    """Den siste lesingen av /api/user. brukt gjelder doegnet dato_gmt."""

    sjekket: datetime
    dato_gmt: date
    brukt: int
    grense: int


def kvotefila(base_sti: Path) -> Path:
    return Path(base_sti).parent / FILNAVN


def lagre(base_sti: Path, lesing: Kvotelesing) -> None:
    """Skriver til en midlertidig fil og bytter den inn, saa siden aldri leser
    en halv fil. Reiser OSError, som den som kaller, tar."""
    fil = kvotefila(base_sti)
    fil.parent.mkdir(parents=True, exist_ok=True)
    ny = fil.with_name(f"{FILNAVN}.{os.getpid()}.ny")
    innhold = {
        "sjekket": lesing.sjekket.astimezone(timezone.utc).isoformat(),
        "dato_gmt": lesing.dato_gmt.isoformat(),
        "brukt": lesing.brukt,
        "grense": lesing.grense,
    }
    try:
        ny.write_text(json.dumps(innhold), encoding="utf-8")
        _bytt_inn(ny, fil)
    except OSError:
        ny.unlink(missing_ok=True)
        raise


def _bytt_inn(ny: Path, fil: Path) -> None:
    """os.replace, med nye forsoek naar Windows nekter fordi webserveren
    leser fila akkurat naa. Reiser PermissionError etter det siste."""
    for vent in VENTINGEN:
        try:
            os.replace(ny, fil)
            return
        except PermissionError:
            sleep(vent)
    os.replace(ny, fil)


def les(base_sti: Path) -> Kvotelesing | None:
    """Den lagrede lesingen, eller None naar fila mangler eller ikke har de
    fire feltene med riktig form (B2). Reiser aldri."""
    try:
        innhold = json.loads(kvotefila(base_sti).read_text(encoding="utf-8"))
        sjekket = datetime.fromisoformat(innhold["sjekket"])
        dato_gmt = date.fromisoformat(innhold["dato_gmt"])
        brukt, grense = innhold["brukt"], innhold["grense"]
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        return None
    if sjekket.tzinfo is None or any(type(tall) is not int or tall < 0 for tall in (brukt, grense)):
        return None
    return Kvotelesing(sjekket, dato_gmt, brukt, grense)


def er_fra_i_dag(lesing: Kvotelesing, naa: datetime) -> bool:
    """Om lesingen er fra doegnet naa i GMT, som kvoten regnes i (regel 15)."""
    return lesing.dato_gmt == naa.astimezone(timezone.utc).date()


def igjen_i_dag(lesing: Kvotelesing, naa: datetime) -> int:
    """Kallene som er igjen av dagens i GMT. Er lesingen fra et tidligere
    doegn, er kvoten nullstilt, og alle er igjen."""
    if not er_fra_i_dag(lesing, naa):
        return lesing.grense
    return max(lesing.grense - lesing.brukt, 0)


def nye_kall_fra(naa: datetime) -> str:
    """Naar kvoten nullstilles neste gang, midnatt GMT, i norsk tid: «kl. 01»
    om vinteren og «kl. 02» om sommeren."""
    neste = naa.astimezone(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
    return f"kl. {neste.astimezone(OSLO):%H}"
