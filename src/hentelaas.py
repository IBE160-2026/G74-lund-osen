"""Én henting av gangen - story 2.28 del 3 (spec-2-28c, C1–C3, AK3 og ECH3
i gjennomgangen av del 1, gruppens svar 27.12 kl. 20:15 og 20:24).

Kursfila skrives med modus "x" først etter kallene, så to hentinger som
starter samtidig, kunne begge lese /api/user og begge bruke kall. Det kan
skje når vinduet henter kl. 22 og kveldsjobben starter kl. 22:15, eller når
to vinduer startes samtidig om morgenen. Nå tar hver kjøring som kan bruke
kall, låsen før den leser nøkkelen eller /api/user, og slipper den når den er
ferdig: hentingen (med nytt forsøk og indeksen alene), --hent-boerslista og
målingen av omsetning.

Låsen er fila henting.laas ved siden av basen, fordi Docker bare deler den
mappa (som kvote.json). Fila låses med operativsystemets fillås (msvcrt i
Windows, flock ellers). Den slippes også når prosessen stopper eller blir
drept, så det finnes ingen gammel lås å rydde. Fila står igjen, tom.

Er låsen tatt, sier kjøringen det i én linje og stopper med
KODE_EN_ANNEN_HENTER, 7, før kvoten leses og før noe kall. 5 og 6 er i bruk
av --sjekk-noekkel (gruppens melding kl. 20:24).
"""

import functools
import inspect
import os
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path

KODE_EN_ANNEN_HENTER = 7
LAASFIL = "henting.laas"


def laasfil(base_sti: Path) -> Path:
    """Låsfila ved siden av basen."""
    return Path(base_sti).parent / LAASFIL


def _ta(fil) -> bool:
    try:
        if os.name == "nt":
            import msvcrt

            fil.seek(0)
            msvcrt.locking(fil.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(fil.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return False
    return True


def _slipp(fil) -> None:
    if os.name == "nt":
        import msvcrt

        fil.seek(0)
        msvcrt.locking(fil.fileno(), msvcrt.LK_UNLCK, 1)
    else:
        import fcntl

        fcntl.flock(fil.fileno(), fcntl.LOCK_UN)


@contextmanager
def en_av_gangen(base_sti: Path, skriv: Callable[[str], None] = print) -> Iterator[None]:
    """Holder låsen mens blokka kjører. Er den tatt, eller kan fila ikke
    åpnes, stopper kjøringen med en linje og en kode før noe kall."""
    sti = laasfil(base_sti)
    try:
        sti.parent.mkdir(parents=True, exist_ok=True)
        fil = open(sti, "a+b")  # noqa: SIM115 (lukkes i finally under)
    except OSError as feil:
        skriv(f"Låsfila {sti.name} kunne ikke åpnes ({type(feil).__name__}), så det hentes ikke. 0 kall brukt.")
        sys.exit(1)
    try:
        if not _ta(fil):
            skriv(
                "En annen henting kjører nå, så denne stopper før kvoten leses. Den andre henter det "
                f"som mangler. 0 kall brukt. Kode {KODE_EN_ANNEN_HENTER} (story 2.28)."
            )
            sys.exit(KODE_EN_ANNEN_HENTER)
        try:
            yield
        finally:
            _slipp(fil)
    finally:
        fil.close()


def alene(foer: Callable[[dict], None] | None = None):
    """Pynt for en kommando med base_sti og skriv: kommandoen kjører med låsen.
    foer får argumentene og kjøres før låsen tas, for vernet mot demobasen og
    sjekken av øyeblikket, så ingen av dem lager en låsfil."""

    def pynt(funksjon):
        signatur = inspect.signature(funksjon)

        @functools.wraps(funksjon)
        def med_laasen(*args, **kwargs):
            bundet = signatur.bind(*args, **kwargs)
            bundet.apply_defaults()
            base_sti, skriv = bundet.arguments["base_sti"], bundet.arguments["skriv"]
            if foer is not None:
                foer(bundet.arguments)
            with en_av_gangen(base_sti, skriv):
                return funksjon(*args, **kwargs)

        return med_laasen

    return pynt
