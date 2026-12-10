"""Lista over aksjene på Oslo Børs: fila den leses fra, og datoen den er fra.

Svaret på S1 (BL1, gruppens svar 10.12 kl. 00:05): egen modul uten hentingen,
så webserveren kan vise datoen i hjelpen uten å importere omsetning.py og
fetch_prices.py, som importerer modellfilene (AD-10). omsetning.py og
fetch_prices.py bruker LISTEFIL herfra.
"""

import re
from datetime import date
from pathlib import PurePath

from lagring_fil import PROSJEKTROT

# Lista over aksjene paa Oslo Boers fra §40, lest lokalt uten kall. Fila er
# raadata og spores ikke (regel 10).
LISTEFIL = PROSJEKTROT / "data" / "proever" / "symbolliste-OL-2026-10-22.json"


def boerslista_dato(fil: PurePath | None = None) -> date:
    """Story 8.38 (AK51, spørsmål 36): datoen lista over Oslo Børs er fra,
    lest av navnet på fila (ÅÅÅÅ-MM-DD), uten migrasjon. Webserveren leser
    ikke fila, og basen har ikke datoen."""
    navn = (fil or LISTEFIL).name
    treff = re.search(r"(\d{4})-(\d{2})-(\d{2})", navn)
    if treff is None:
        raise ValueError(f"Ingen dato i navnet på børslista: {navn}")
    return date(int(treff[1]), int(treff[2]), int(treff[3]))
