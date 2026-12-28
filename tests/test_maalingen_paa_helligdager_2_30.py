"""Tester for story 2.30: målingen av omsetning på helligdager.

Gruppens svar 28.12 kl. 12:18 (1a, 2a, 3c): de KVOTE mest omsatte utenfor
lista måles først hver dag børsen er stengt, også på hverdager. En
sammenhengende stengt periode er én, så gruppa måles én gang i den. Hentingen
får kallene først til kl. 23:45, og fra da går målingen med alle, som før.
Bonuskvoten brukes aldri. FR-413 og NFR-01.

Kvoten og kallene er falske og teller som EODHD (regel 15). Basen ligger i
tmp_path (conftest.py, regel 22). Ingen test bruker nett (AD-8). Medianene er
oppdiktede tall.
"""

from datetime import date, datetime, timedelta, timezone

import pytest

import valg
from boersdag import OSLO
from test_loerdagsmaalingen_2_20 import ELDSTE_FOERST, FOER, MEDIANER, SEKS, _kall, _kjoer, _kvote, _rad
from test_omsetning import _fyll


def _kl(dag: date, time: int = 22, minutt: int = 15) -> datetime:
    """Klokka i Oslo den dagen, i GMT som målingen får den."""
    return datetime(dag.year, dag.month, dag.day, time, minutt, tzinfo=OSLO).astimezone(timezone.utc)


# Jula 2026: 23.12 er siste børsdag, og 24.–27.12 er én stengt periode.
ONSDAG = date(2026, 12, 23)
JULAFTEN, FOERSTE_JULEDAG = date(2026, 12, 24), date(2026, 12, 25)
LOERDAG, SOENDAG, MANDAG = date(2026, 12, 26), date(2026, 12, 27), date(2026, 12, 28)


def _basen(boersdag: date = ONSDAG, **fyll) -> None:
    """Kursene for børsdagen, og én rad fra før perioden for hver av de seks."""
    _fyll(boersdag, **fyll)
    for i, symbol in enumerate(ELDSTE_FOERST):
        _rad(symbol, MEDIANER[symbol], FOER + timedelta(days=i))


def _maal(tmp_path, igjen: int, klokke: datetime, koder=SEKS, **valgene) -> tuple[list[str], str]:
    """(aksjene som ble målt, utskriften) for en kjøring som går bra."""
    kvote = _kvote(igjen, klokke)
    kode, ut = _kjoer(tmp_path, kvote, klokke, koder, **valgene)
    assert kode == 0, ut
    return _kall(kvote), ut


class TestStengteDager:
    """H1 og H6."""

    @pytest.mark.parametrize(
        ("dag", "boersdag"),
        [
            (JULAFTEN, ONSDAG),
            (FOERSTE_JULEDAG, ONSDAG),
            (date(2026, 12, 31), date(2026, 12, 30)),
            (date(2027, 1, 1), date(2026, 12, 30)),
            (date(2027, 3, 25), date(2027, 3, 24)),
            (date(2027, 3, 26), date(2027, 3, 24)),
            (date(2027, 3, 29), date(2027, 3, 24)),
            (date(2027, 5, 6), date(2027, 5, 5)),
            (date(2027, 5, 17), date(2027, 5, 14)),
            (date(2027, 12, 24), date(2027, 12, 23)),
            (date(2027, 12, 31), date(2027, 12, 30)),
        ],
        ids=lambda dag: dag.isoformat(),
    )
    def test_gruppa_maales_foerst_paa_en_stengt_hverdag(self, tmp_path, monkeypatch, dag, boersdag):
        """Ville feilet hvis en stengt hverdag målte de eldste først, som på
        en børsdag, eller hvis koden hadde en egen liste for jula og ikke
        brukte børskalenderen. Etter gruppa kommer de som aldri er målt, og
        så de eldste."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _basen(boersdag)
        kall, _ = _maal(tmp_path, 5, _kl(dag), ["NY1", *SEKS])
        assert kall == ["A20", "B20", "NY1", "E20", "F20"]
