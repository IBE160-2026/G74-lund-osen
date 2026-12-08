"""Demobaser for testene som trenger noe demoen ikke har fra start.

Story 8.35 (gruppens svar 07.12 kl. 01:12): demoen starter med 18 aksjer,
som er taket, alle med kurser, og ingen venter. Til 8.35 hadde den 15, og
Matfjord Merkevarer var med vilje uten kurser. Mange tester bruker demoen
som eksempelet på to ting den ikke lenger viser fra start:

- en aksje i lista uten en eneste kurs: raden nederst i tabellen, ruta på
  børsometeret og siden uten kursgraf (lag_demobase_uten_kurser), og
- «Følg en aksje» med «Følg» ved radene og skjemaet for en valgt aksje,
  som bare står når lista har en ledig plass (gjoer_plass). Søket, filteret
  og lista står også med full liste, med «Lista er full» ved hver rad
  (gruppens svar 07.12 kl. 20:55 og 21:00).

Koden for begge er den samme som før og gjelder i begge versjonene. Bare
tester bruker dette. Demokommandoen har ingen bryter for det.
"""

from datetime import datetime, timezone
from pathlib import Path

import pytest

import demo
import valg
from lagring_sqlite import aapne_base

UTEN_KURSER = "MTFJ"
FJERNES = "HAVR"


def lag_demobase_uten_kurser(sti: Path, symbol: str = UTEN_KURSER, **valgene) -> None:
    """demo.lag_demobase, men serien for symbol er tom, som Matfjord
    Merkevarer var til 8.35. Resten av demoen er som den er: 18 aksjer i
    lista og de tre egne. Demoindeksen regnes da av de 14 andre av de 15,
    som før 8.35. Teksten om dagen faller bort på oversikten, fordi
    grunnlaget ikke lenger er det teksten ble skrevet for."""
    ekte = demo.serie

    def serie(nummer, aksje, dager):
        return [] if aksje.symbol == symbol else ekte(nummer, aksje, dager)

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(demo, "serie", serie)
        demo.lag_demobase(sti, **{"skriv": lambda _: None, **valgene})


def gjoer_plass(sti: Path, symbol: str = FJERNES) -> None:
    """Skriver ønsket om å fjerne en av de tre egne (Havrand Shipping), med
    samme port som nettsiden bruker når brukeren trykker «Fjern»
    (Valglager.fjern). Da regner appen med 17 etter neste henting, og «Følg
    en aksje» har «Følg» ved radene i stedet for «Lista er full». Aksjen står
    i lista til en henting, og demoen henter ikke."""
    tilkobling = aapne_base(sti, kjoer_migrasjoner=False)
    try:
        valg.Valglager(tilkobling, lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc)).fjern(symbol)
    finally:
        tilkobling.close()
