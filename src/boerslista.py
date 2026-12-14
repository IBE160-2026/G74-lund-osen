"""Lista over aksjene på Oslo Børs: fila den leses fra, og datoen den er fra.

Svaret på S1 (BL1, gruppens svar 10.12 kl. 00:05): egen modul uten hentingen,
så webserveren kan vise datoen i hjelpen uten å importere omsetning.py og
fetch_prices.py, som importerer modellfilene (AD-10). omsetning.py og
fetch_prices.py finner fila herfra.

Story 8.46 (gruppens svar 13.12 kl. 21:32, funn 1, valg A): hentingen henter
lista med ett kall når tabellen boersliste er tom, og lagrer svaret urørt i
data/db/boerslista/. Fila har ingen fast dato i navnet lenger: listefil()
finner den nyeste, også den fra §40 i data/proever/. Gjennomgangen av 8.46,
T1, gruppens svar 14.12 kl. 10:50, valg (b): mappa er under data/db/, som er
volumet ose-db i Docker, fordi hent der bare kan skrive i volumene. Mappene ligger under
lagring_fil.DATA_KATALOG, slått opp når funksjonene kalles, så testene, som
peker den mot tmp_path (tests/conftest.py), aldri leser eller skriver data/.
"""

import json
import re
from collections.abc import Iterable
from datetime import date
from pathlib import Path, PurePath

import lagring_fil
import valg

# Story 8.46: teksten så lenge boersliste er tom, godkjent ordrett 13.12 kl.
# 21:32. Står på «Følg en aksje», i steg 3 og i hjelpen uten en lagret liste.
IKKE_HENTET = "Lista over aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting og bruker 1 kall."

# Story 8.38 (AK51): den andre setningen i hjelpen bak «?» med datoen.
# Gjennomgangen av 8.46, T5 (gruppens svar 14.12 kl. 10:50): alene når
# tabellen boersliste har rader, men ingen liste er lagret.
NYE_AKSJER = "Nye aksjer kommer med når lista leses på nytt."

# Story 8.46: navnet på fila, med datoen i Oslo da lista ble hentet.
PREFIKS = "symbolliste-OL-"
_NAVNET = re.compile(r"symbolliste-OL-(\d{4})-(\d{2})-(\d{2})\.json")


def mappene(data: Path | None = None) -> tuple[Path, ...]:
    """Story 8.46: mappene lista kan ligge i, under data/. Den første er der
    hentingen lagrer en ny liste. data/proever/ er der fila fra §40 ligger
    på gruppens maskin, og den blir der den er.

    Gjennomgangen av 8.46, T1, valg (b) (svaret 14.12 kl. 10:50): den første
    er data/db/boerslista/, ved siden av basen, fordi data/db/ er volumet
    ose-db i Docker, der rotfilsystemet ellers er skrivebeskyttet
    (compose.yaml). data/boerslista/ leses ikke: den fantes bare på grenen
    for 8.46 før valget, og ingen henting har lagret noe der."""
    data = lagring_fil.DATA_KATALOG if data is None else Path(data)
    return (data / "db" / "boerslista", data / "proever")


def _har_aksjer(fil: Path) -> bool:
    """Gjennomgangen av 8.46, T7 (BL6): om fila har minst én aksje («Common
    Stock»), med samme regel som valg.boersaksjene, som leser den inn."""
    try:
        return bool(valg.boersaksjene(json.loads(fil.read_bytes())))
    except (OSError, ValueError, TypeError):
        return False


def listefil(mapper: Iterable[Path] | None = None) -> Path | None:
    """Story 8.46: den nyeste lista, etter datoen i navnet
    (symbolliste-OL-ÅÅÅÅ-MM-DD.json), eller None når ingen finnes. Ved lik
    dato går den første mappa foran. Et navn uten gyldig dato hoppes over.
    Gjennomgangen av 8.46, T7 (BL6): en fil uten en eneste aksje, eller som
    ikke kan leses, hoppes også over, så den ikke skygger for den nyeste
    gyldige. Filene leses fra den nyeste, til en har aksjer."""
    kandidater: list[tuple[tuple[date, int], Path]] = []
    for rang, mappe in enumerate(mappene() if mapper is None else mapper):
        try:
            filer = sorted(Path(mappe).glob(f"{PREFIKS}*.json"))
        except OSError:
            continue
        for fil in filer:
            treff = _NAVNET.fullmatch(fil.name)
            if treff is None or not fil.is_file():
                continue
            try:
                dato = date(int(treff[1]), int(treff[2]), int(treff[3]))
            except ValueError:
                continue
            kandidater.append(((dato, -rang), fil))
    for _, fil in sorted(kandidater, key=lambda k: k[0], reverse=True):
        if _har_aksjer(fil):
            return fil
    return None


def boerslista_dato(fil: PurePath | None = None) -> date | None:
    """Story 8.38 (AK51, spørsmål 36): datoen lista over Oslo Børs er fra,
    lest av navnet på fila (ÅÅÅÅ-MM-DD), uten migrasjon. Webserveren leser
    ikke fila, og basen har ikke datoen. Story 8.46: uten fil er det den
    nyeste (listefil()), og None når ingen liste er lagret."""
    if fil is None:
        fil = listefil()
        if fil is None:
            return None
    treff = re.search(r"(\d{4})-(\d{2})-(\d{2})", fil.name)
    if treff is None:
        raise ValueError(f"Ingen dato i navnet på børslista: {fil.name}")
    return date(int(treff[1]), int(treff[2]), int(treff[3]))
