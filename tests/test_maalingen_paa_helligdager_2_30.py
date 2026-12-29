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

import re
from datetime import date, datetime, timedelta, timezone

import pytest

import valg
from boersdag import OSLO
from kursdata import AKSJEUNIVERS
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


class TestPerioden:
    """H2."""

    def test_gruppa_velges_av_radene_fra_foer_perioden(self, tmp_path, monkeypatch):
        """Ville feilet hvis gruppa ble valgt av den siste raden: F fikk den
        høyeste medianen av alle julaften, og er likevel ikke i gruppa
        dagene etter."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _basen()
        _rad("F20", 99000.5, _kl(JULAFTEN))
        kall, ut = _maal(tmp_path, 2, _kl(FOERSTE_JULEDAG))
        assert kall == ["A20", "B20"]
        assert "2 aksjer i gruppa, 0 er alt målt" in ut

    def test_en_boersdag_skiller_to_perioder(self, tmp_path, monkeypatch):
        """Ville feilet hvis helgen etter Kristi himmelfartsdag hørte til
        samme periode: fredag 07.05.2027 er børsdag, så gruppa måles både
        torsdag og lørdag."""
        monkeypatch.setattr(valg, "KVOTE", 1)
        _basen(date(2027, 5, 5))
        assert _maal(tmp_path, 1, _kl(date(2027, 5, 6)))[0] == ["A20"]
        _fyll(date(2027, 5, 7))
        assert _maal(tmp_path, 1, _kl(date(2027, 5, 8)))[0] == ["A20"]

    def test_perioden_foelger_datoen_i_oslo(self, tmp_path, monkeypatch):
        """Ville feilet hvis dagen ble regnet i GMT: natt til julaften kl.
        00:30 i Oslo er 23.12 i GMT og hører til perioden, og natt til mandag
        28.12 er søndag i GMT og er børsdag."""
        monkeypatch.setattr(valg, "KVOTE", 1)
        _basen()
        assert _maal(tmp_path, 1, _kl(JULAFTEN, 0, 30))[0] == ["A20"]
        assert _maal(tmp_path, 1, _kl(JULAFTEN))[0] == ["E20"]
        _fyll(MANDAG)
        kall, ut = _maal(tmp_path, 1, _kl(MANDAG, 0, 30))
        assert kall == ["F20"]
        assert "gruppa" not in ut

    def test_perioden_begynner_foer_sommertiden(self, tmp_path, monkeypatch):
        """Story 8.59 (TH2 i 2.30). Ville feilet hvis starten på perioden ble
        regnet med sommertid fordi måledagen har det: 24.03.2027 kl. 23:45 er
        vintertid og før perioden, så A måles 2. påskedag."""
        monkeypatch.setattr(valg, "KVOTE", 1)
        onsdag, paaskedag2 = date(2027, 3, 24), date(2027, 3, 29)
        _basen(onsdag)
        _rad("A20", 99000.5, _kl(onsdag, 23, 45))
        kall, ut = _maal(tmp_path, 1, _kl(paaskedag2))
        assert kall == ["A20"]
        assert "1 aksjer i gruppa, 0 er alt målt" in ut


class TestEnGangPerPeriode:
    """H3."""

    def test_gruppa_maales_ikke_paa_nytt_i_samme_periode(self, tmp_path, monkeypatch):
        """Ville feilet hvis lørdag 26.12 startet en ny helg med gruppa på
        nytt: den er målt julaften, og tallene er de samme hele perioden, så
        kallene går til de eldste."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _basen()
        assert _maal(tmp_path, 2, _kl(JULAFTEN))[0] == ["A20", "B20"]
        assert _maal(tmp_path, 2, _kl(FOERSTE_JULEDAG))[0] == ["E20", "F20"]
        assert _maal(tmp_path, 1, _kl(LOERDAG))[0] == ["D20"]
        kall, ut = _maal(tmp_path, 1, _kl(SOENDAG))
        assert kall == ["C20"]
        assert "2 aksjer i gruppa, 2 er alt målt" in ut

    @pytest.mark.parametrize(("julaften", "ventet"), [(0, ["A20", "B20", "C20"]), (1, ["B20", "C20", "E20"])])
    def test_resten_av_gruppa_tas_neste_stengte_dag(self, tmp_path, monkeypatch, julaften, ventet):
        """Ville feilet hvis de i gruppa som ikke ble målt julaften, måtte
        vente til lørdag: jobben gikk ikke, eller hadde bare ett kall."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _basen()
        if julaften:
            assert _maal(tmp_path, julaften, _kl(JULAFTEN))[0] == ["A20"]
        assert _maal(tmp_path, 3, _kl(FOERSTE_JULEDAG))[0] == ventet

    def test_en_rad_med_feil_teller_som_maalt(self, tmp_path, monkeypatch):
        """Ville feilet hvis en ticker som ikke finnes, fikk et kall hver dag
        i perioden."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _basen()
        _rad("A20", None, _kl(JULAFTEN), "HTTP 404 Not Found")
        assert _maal(tmp_path, 2, _kl(FOERSTE_JULEDAG))[0] == ["B20", "E20"]


MANGLER = [{"uten": (AKSJEUNIVERS[0].symbol,)}, {"med_indeksen": False}]


@pytest.mark.parametrize("mangler", MANGLER, ids=["en aksje", "hovedindeksen"])
class TestHentingenFoerst:
    """H4 og svar 3c."""

    @pytest.mark.parametrize("dag", [JULAFTEN, FOERSTE_JULEDAG], ids=lambda dag: dag.isoformat())
    def test_venter_foer_23_45(self, tmp_path, mangler, dag):
        """Ville feilet hvis målingen på en helligdag tok kall før hentingen
        av forrige børsdag: mangler en kurs, gjøres 0 kall, også kl. 23:44."""
        _basen(**mangler)
        for klokke in (_kl(dag, 2, 15), _kl(dag), _kl(dag, 23, 44)):
            kvote = _kvote(20, klokke)
            kode, ut = _kjoer(tmp_path, kvote, klokke, SEKS)
            assert (kode, kvote.kall) == (1, [])
            assert "målingen venter. 0 kall brukt." in ut

    def test_bruker_alle_kallene_fra_23_45(self, tmp_path, monkeypatch, mangler):
        """Ville feilet hvis kall ble spart fra kl. 23:45 (svar 3c): da
        går ikke kveldsjobben mer den kvelden, og kallene ville gått tapt.
        Gruppa måles først."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _basen(**mangler)
        kall, ut = _maal(tmp_path, 3, _kl(JULAFTEN, 23, 45))
        assert kall == ["A20", "B20", "E20"]
        assert "Ingen kall blir igjen i dag." in ut


class TestBonuskvoten:
    """H5."""

    @pytest.mark.parametrize("igjen", [0, 1, 3, 20])
    def test_aldri_flere_kall_enn_dagens(self, tmp_path, igjen):
        """Ville feilet hvis en helligdag gjorde et kall til enn /api/user
        sier er igjen, eller et kall gikk fra bonuskvoten."""
        _fyll(ONSDAG)
        koder = [f"K{i:02d}" for i in range(25)]
        for i, kode in enumerate(koder):
            _rad(kode, 1000.5 + i * 10, FOER + timedelta(hours=i))
        kvote = _kvote(igjen, _kl(JULAFTEN))
        kode, ut = _kjoer(tmp_path, kvote, _kl(JULAFTEN), koder)
        assert kode == 0, ut
        assert _kall(kvote) == koder[::-1][:igjen]
        assert (kvote.brukt, kvote.bonus) == (20, 463)

    def test_stopper_naar_extraLimit_endres(self, tmp_path, monkeypatch):
        """Ville feilet hvis vakten mot bonuskvoten var borte på en
        helligdag: noe annet bruker den under første kall, og målingen
        stopper."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _basen()
        kvote = _kvote(6, _kl(JULAFTEN))

        def foer(k):
            k.bonus -= 1

        kvote.foer_kall = foer
        kode, ut = _kjoer(tmp_path, kvote, _kl(JULAFTEN), SEKS)
        assert (kode, _kall(kvote)) == (1, ["A20"])
        assert "STOPP: extraLimit er endret fra 463 til 462" in ut


class TestUendret:
    """H7."""

    @pytest.mark.parametrize("klokke", [_kl(ONSDAG), _kl(ONSDAG, 23, 45), _kl(MANDAG)], ids=str)
    def test_boersdagene_maaler_de_eldste_foerst(self, tmp_path, klokke):
        """Ville feilet hvis gruppa kom først på børsdagen før eller etter en
        stengt periode. Kl. 23:45 mangler en kurs, og alle kallene brukes."""
        sent = klokke == _kl(ONSDAG, 23, 45)
        _basen(klokke.date(), uten=(AKSJEUNIVERS[0].symbol,) if sent else ())
        kall, ut = _maal(tmp_path, 3, klokke)
        assert kall == ELDSTE_FOERST[:3]
        assert "gruppa" not in ut

    def test_med_bonuskvoten_er_uendret(self, tmp_path):
        """Ville feilet hvis endringen nådde 2.13b: med valget måles bare
        aksjene uten rad, også julaften, uten linja om gruppa."""
        _basen()
        kall, ut = _maal(tmp_path, 20, _kl(JULAFTEN), ["NY2", *SEKS, "NY1"], med_bonus=True)
        assert kall == ["NY2", "NY1"]
        assert "gruppa" not in ut


class TestLoggen:
    """H8."""

    @pytest.mark.parametrize(
        ("dag", "boersdag", "fra"),
        [
            (JULAFTEN, ONSDAG, "2026-12-24"),
            (LOERDAG, ONSDAG, "2026-12-24"),
            (SOENDAG, ONSDAG, "2026-12-24"),
            (date(2027, 5, 15), date(2027, 5, 14), "2027-05-15"),
            (date(2027, 5, 17), date(2027, 5, 14), "2027-05-15"),
            (date(2030, 1, 1), date(2029, 12, 28), "2029-12-29"),
            (date(2031, 1, 1), date(2030, 12, 30), "2030-12-31"),
        ],
        ids=str,
    )
    def test_linja_sier_perioden(self, tmp_path, monkeypatch, dag, boersdag, fra):
        """Ville feilet hvis linja sa «Lørdagsmålingen» en helligdag eller en
        helg som henger sammen med en, eller hadde et tall fra kilden: utenom
        datoene er extraLimit det eneste tallet på 100 eller mer."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _basen(boersdag)
        _, ut = _maal(tmp_path, 2, _kl(dag))
        assert ut.splitlines()[0] == (
            f"Målingen i den stengte perioden fra {fra}: 3 aksjer i gruppa, 0 er alt målt i perioden, og 2 "
            "måles i denne kjøringen. 1 venter på en ny kjøring."
        )
        uten_datoer = re.sub(r"\d{4}-\d{2}-\d{2}", "", ut)
        assert [int(t) for t in re.findall(r"\d+", uten_datoer) if int(t) >= 100] == [463]

    def test_linja_naar_alle_er_maalt_og_naar_gruppa_er_tom(self, tmp_path, monkeypatch):
        """Ville feilet hvis tilleggene fra 2.20 manglet eller sa «helgen» på
        en helligdag."""
        monkeypatch.setattr(valg, "KVOTE", 1)
        hode = "Målingen i den stengte perioden fra 2026-12-24: "
        _fyll(ONSDAG)
        _, ut = _maal(tmp_path, 1, _kl(JULAFTEN), ["NY1", "NY2"])
        assert ut.splitlines()[0] == (
            f"{hode}ingen aksje utenfor lista har en måling med omsetning fra før perioden, så gruppa er tom."
        )
        _basen()
        _maal(tmp_path, 1, _kl(JULAFTEN))
        _, ut = _maal(tmp_path, 1, _kl(FOERSTE_JULEDAG))
        assert ut.splitlines()[0] == (
            f"{hode}1 aksjer i gruppa, 1 er alt målt i perioden, og 0 måles i denne kjøringen. "
            "Alle i gruppa er målt i perioden."
        )

    @pytest.mark.parametrize(
        ("dag", "hode"),
        [(date(2026, 12, 12), "Lørdagsmålingen"), (date(2026, 12, 13), "Søndag som reserve for lørdagsmålingen")],
        ids=str,
    )
    def test_en_vanlig_helg_har_linja_fra_2_20(self, tmp_path, monkeypatch, dag, hode):
        """Ville feilet hvis en vanlig helg fikk den nye linja."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _basen(date(2026, 12, 11))
        _, ut = _maal(tmp_path, 3, _kl(dag))
        assert ut.splitlines()[0] == (
            f"{hode}: 3 aksjer i gruppa, 0 er alt målt i helgen, og 3 måles i denne kjøringen."
        )
