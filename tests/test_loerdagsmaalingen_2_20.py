"""Tester for story 2.20: lørdagsmålingen av de mest omsatte utenfor lista.

Gruppens svar 06.12 kl. 11:22 og 20:40: lørdag måles de KVOTE kandidatene med
høyest median i sin siste rad fra før helgen først, og søndag er reserve, så
søndag måles gruppa bare hvis lørdagsmålingen ikke ble fullført. Børsdagene
og --med-bonuskvoten er som før, og bonuskvoten brukes aldri. FR-413 og
FR-416. Stengte hverdager er i story 2.30.

Kvoten og kallene er falske og teller som EODHD (regel 15): kall nummer 21 og
videre trekker fra extraLimit. Basen ligger i tmp_path (conftest.py, regel
22). Ingen test bruker nett (AD-8). Medianene er oppdiktede tall.
"""

import ast
import re
import sqlite3
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

import lagring_fil
import lagring_sqlite
import valg
from kursdata import AKSJEUNIVERS
from omsetning import Maaling, maal_omsetning, rekkefoelge, sist_maalt_i_basen, skriv_radene
from test_omsetning import Kvote, _fyll, _lista

ROT = Path(__file__).resolve().parent.parent

FREDAG = date(2026, 12, 11)
# Kveldsjobbens første kjøring, kl. 22:15 i Oslo (21:15 GMT).
FREDAG_KVELD = datetime(2026, 12, 11, 21, 15, tzinfo=timezone.utc)
LOERDAG = datetime(2026, 12, 12, 21, 15, tzinfo=timezone.utc)
SOENDAG = datetime(2026, 12, 13, 21, 15, tzinfo=timezone.utc)
MANDAG = datetime(2026, 12, 14, 21, 15, tzinfo=timezone.utc)
# En måling fra før helgen: tirsdag 01.12 kl. 22:15 i Oslo.
FOER = datetime(2026, 12, 1, 21, 15, tzinfo=timezone.utc)

LINJA = re.compile(r"^(Lørdagsmålingen|Søndag som reserve for lørdagsmålingen): .*$", re.MULTILINE)


def _rad(symbol: str, median: float | None, maalt: datetime, feil: str | None = None) -> None:
    """En rad i omsetning, som en tidligere måling."""
    skriv_radene(
        lagring_sqlite.BASE_STI,
        maalt.isoformat(),
        date(2026, 9, 1),
        date(2026, 12, 1),
        [Maaling(symbol, 60, 0, 0, median, feil)],
    )


def _kjoer(tmp_path, kvote, klokke, koder, med_bonus=False):
    linjer: list[str] = []
    kode = maal_omsetning(
        lagring_fil.RAA_KATALOG,
        lagring_sqlite.BASE_STI,
        _lista(tmp_path, koder),
        lambda: "HEMMELIG",
        hent=kvote.hent,
        les_kvote=kvote.les,
        klokke=lambda: klokke,
        skriv=linjer.append,
        med_bonus=med_bonus,
    )
    return kode, "\n".join(linjer)


def _kall(kvote: Kvote) -> list[str]:
    return [ticker.removesuffix(".OL") for ticker in kvote.kall]


def _kvote(igjen: int, dag: datetime, grense: int = 20) -> Kvote:
    """En kvote med så mange kall igjen av dagens, på datoen i GMT."""
    return Kvote(brukt=grense - igjen, dato=dag.date(), grense=grense)


def _feilet(symbol: str) -> str | None:
    c = sqlite3.connect(f"file:{lagring_sqlite.BASE_STI.as_posix()}?mode=ro", uri=True)
    try:
        return c.execute("SELECT feil FROM omsetning WHERE symbol = ? ORDER BY maalt DESC", (symbol,)).fetchone()[0]
    finally:
        c.close()


# Seks kandidater. Medianene synker fra A til D, og E og F har de laveste.
# E og F er målt først, så de er de eldste: E, F, D, C, B, A.
SEKS = ["A20", "B20", "C20", "D20", "E20", "F20"]
MEDIANER = {"A20": 9000.5, "B20": 8000.5, "C20": 7000.5, "D20": 6000.5, "E20": 500.5, "F20": 400.5}
ELDSTE_FOERST = ["E20", "F20", "D20", "C20", "B20", "A20"]


def _seks() -> None:
    """Kursene for fredagen, og én rad fra før helgen for hver av de seks."""
    _fyll(FREDAG)
    for i, symbol in enumerate(ELDSTE_FOERST):
        _rad(symbol, MEDIANER[symbol], FOER + timedelta(days=i))


class TestLoerdag:
    def test_gruppa_foerst_med_hoeyest_median_foerst(self, tmp_path):
        """Ville feilet hvis lørdagen fortsatt målte de eldste først, hvis
        tallet ikke var KVOTE (20), eller hvis gruppa ble valgt etter en eldre
        rad enn den siste fra før helgen: K24 har en eldre rad med den høyeste
        medianen av alle, og den siste raden har den laveste."""
        _fyll(FREDAG)
        koder = [f"K{i:02d}" for i in range(25)]
        medianer = {kode: 1000.5 + ((i * 7) % 25) * 10 for i, kode in enumerate(koder)}
        medianer["K24"] = 900.5
        _rad("K24", 99000.5, FOER - timedelta(days=3))
        for i, kode in enumerate(koder):
            _rad(kode, medianer[kode], FOER + timedelta(hours=i))
        kvote = _kvote(20, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, koder)
        assert kode == 0, ut
        ventet = sorted(koder, key=lambda k: -medianer[k])[:20]
        assert _kall(kvote) == ventet
        assert "K24" not in ventet
        assert (kvote.brukt, kvote.bonus) == (20, 463)

    @pytest.mark.parametrize("antall", [2, 3, 5])
    def test_stoerrelsen_foelger_KVOTE_i_valg(self, tmp_path, monkeypatch, antall):
        """Ville feilet hvis tallet 20 sto fast i omsetning.py: med KVOTE
        byttet i valg.py er gruppa så mange, og kallene etter dem går til de
        eldste."""
        monkeypatch.setattr(valg, "KVOTE", antall)
        _seks()
        kvote = _kvote(6, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, SEKS)
        assert kode == 0, ut
        gruppa = SEKS[:antall]
        assert _kall(kvote) == gruppa + [k for k in ELDSTE_FOERST if k not in gruppa]
        assert f"Lørdagsmålingen: {antall} aksjer i gruppa, 0 er alt målt i helgen" in ut

    def test_resten_som_foer_etter_gruppa(self, tmp_path, monkeypatch):
        """Ville feilet hvis resten ikke fulgte rekkefølgen fra 2.13 etter
        gruppa: de som aldri er målt, i rekkefølgen i lista, og så de eldste."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _seks()
        kvote = _kvote(6, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, ["NY2", *SEKS, "NY1"])
        assert kode == 0, ut
        assert _kall(kvote) == ["A20", "B20", "NY2", "NY1", "E20", "F20"]

    def test_lik_median_avgjoeres_av_plassen_i_lista(self, tmp_path, monkeypatch):
        """Ville feilet hvis rekkefølgen ved lik median fulgte rekkefølgen
        radene kom i fra basen, eller datoen: radene er lagt inn baklengs."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _fyll(FREDAG)
        koder = ["X20", "Y20", "Z20", "W20"]
        for i, symbol in enumerate(["W20", "Z20", "Y20", "X20"]):
            _rad(symbol, 3000.5, FOER + timedelta(days=i))
        kvote = _kvote(2, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, koder)
        assert kode == 0, ut
        assert _kall(kvote) == ["X20", "Y20"]

    def test_uten_rad_med_feil_eller_i_appens_liste_er_utenfor_gruppa(self, tmp_path, monkeypatch):
        """Ville feilet hvis en aksje i appens liste ble målt, hvis en rad
        med feil ble regnet som 0 eller den eldre medianen ble brukt, eller
        hvis en kandidat uten rad kom i gruppa. De måles som før i resten."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _seks()
        i_appen = AKSJEUNIVERS[0].symbol
        _rad(i_appen, 99000.5, FOER)
        _rad("FEIL", 98000.5, FOER - timedelta(days=5))
        _rad("FEIL", None, FOER - timedelta(days=4), "HTTP 404 Not Found")
        koder = [i_appen, "FEIL", "NY1", *SEKS]
        kvote = _kvote(4, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, koder)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20", "B20", "NY1", "FEIL"]
        assert "Lørdagsmålingen: 2 aksjer i gruppa" in ut

    def test_helgen_begynner_ved_midnatt_i_oslo(self, tmp_path, monkeypatch):
        """Ville feilet hvis helgen ble regnet i GMT: en rad lørdag kl. 00:30
        i Oslo er fredag i GMT, men er fra helgen, så den er ikke med i valget
        av gruppa, og aksjen er målt i helgen."""
        monkeypatch.setattr(valg, "KVOTE", 1)
        _fyll(FREDAG)
        _rad("A20", 5000.5, FOER)
        _rad("B20", 6000.5, FOER)
        _rad("C20", 100.5, FOER - timedelta(days=1))
        _rad("A20", 99000.5, datetime(2026, 12, 11, 23, 30, tzinfo=timezone.utc))
        kvote = _kvote(2, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, ["A20", "B20", "C20"])
        assert kode == 0, ut
        assert _kall(kvote) == ["B20", "C20"]


class TestNyKjoering:
    def test_samme_loerdag_maaler_ikke_de_samme_paa_nytt(self, tmp_path, monkeypatch):
        """Ville feilet hvis de samme ble målt to ganger samme lørdag: andre
        kjøring tar den i gruppa som mangler, og så de eldste."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _seks()
        kvote = _kvote(2, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20", "B20"]
        assert "Lørdagsmålingen: 3 aksjer i gruppa, 0 er alt målt i helgen, og 2 måles i denne kjøringen." in ut
        assert "1 venter på en ny kjøring." in ut
        kvote = _kvote(3, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG + timedelta(minutes=30), SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["C20", "E20", "F20"]
        assert "Lørdagsmålingen: 3 aksjer i gruppa, 2 er alt målt i helgen, og 1 måles i denne kjøringen." in ut
        kvote = _kvote(1, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG + timedelta(minutes=60), SEKS)
        assert _kall(kvote) == ["D20"]
        assert (
            "Lørdagsmålingen: 3 aksjer i gruppa, 3 er alt målt i helgen, og 0 måles i denne kjøringen. "
            "Alle i gruppa er målt i helgen."
        ) in ut


class TestSoendag:
    def test_etter_en_fullfoert_loerdag_maales_ikke_gruppa(self, tmp_path, monkeypatch):
        """Ville feilet hvis søndag målte gruppa en gang til etter at
        lørdagsmålingen ble fullført: kallene går til de eldste, og linja
        sier at alle i gruppa er målt i helgen."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _seks()
        kvote = _kvote(3, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20", "B20", "C20"]
        kvote = _kvote(2, SOENDAG)
        kode, ut = _kjoer(tmp_path, kvote, SOENDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["E20", "F20"]
        assert set(_kall(kvote)) & {"A20", "B20", "C20"} == set()
        assert (
            "Søndag som reserve for lørdagsmålingen: 3 aksjer i gruppa, 3 er alt målt i helgen, og 0 måles i "
            "denne kjøringen. Alle i gruppa er målt i helgen."
        ) in ut

    def test_etter_en_loerdag_som_ikke_gikk_maales_hele_gruppa(self, tmp_path, monkeypatch):
        """Ville feilet hvis reserven ikke fantes: uten en rad fra lørdag
        måler søndag gruppa først, med høyest median først, og så de eldste."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _seks()
        kvote = _kvote(5, SOENDAG)
        kode, ut = _kjoer(tmp_path, kvote, SOENDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20", "B20", "C20", "E20", "F20"]
        assert (
            "Søndag som reserve for lørdagsmålingen: 3 aksjer i gruppa, 0 er alt målt i helgen, og 3 måles i "
            "denne kjøringen."
        ) in ut

    def test_etter_en_delvis_loerdag_maales_bare_de_som_mangler(self, tmp_path, monkeypatch):
        """Ville feilet hvis søndag målte hele gruppa på nytt etter en lørdag
        som gikk delvis, hoppet over dem som manglet, eller målte de samme to
        ganger samme søndag."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _seks()
        kvote = _kvote(1, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20"]
        kvote = _kvote(3, SOENDAG)
        kode, ut = _kjoer(tmp_path, kvote, SOENDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["B20", "C20", "E20"]
        assert "3 aksjer i gruppa, 1 er alt målt i helgen, og 2 måles i denne kjøringen." in ut
        kvote = _kvote(2, SOENDAG)
        kode, ut = _kjoer(tmp_path, kvote, SOENDAG + timedelta(minutes=30), SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["F20", "D20"]
        assert "3 er alt målt i helgen, og 0 måles i denne kjøringen. Alle i gruppa er målt i helgen." in ut

    def test_gruppa_er_den_samme_som_loerdag(self, tmp_path, monkeypatch):
        """Ville feilet hvis gruppa søndag ble valgt av den siste raden og
        ikke av den siste fra før helgen: lørdag fikk A og B lave medianer, og
        da ville C og D blitt gruppa og fått søndagens kall."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _seks()
        _rad("A20", 1.5, LOERDAG)
        _rad("B20", 2.5, LOERDAG)
        kvote = _kvote(2, SOENDAG)
        kode, ut = _kjoer(tmp_path, kvote, SOENDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["E20", "F20"]
        assert "2 aksjer i gruppa, 2 er alt målt i helgen" in ut

    def test_en_hoey_median_fra_loerdag_gir_ikke_plass_i_gruppa(self, tmp_path, monkeypatch):
        """Ville feilet hvis en kandidat som fikk høy median lørdag, byttet ut
        en i gruppa søndag: B mangler fortsatt og måles først."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _seks()
        _rad("A20", 9100.5, LOERDAG)
        _rad("E20", 99000.5, LOERDAG)
        _rad("F20", 98000.5, LOERDAG)
        kvote = _kvote(2, SOENDAG)
        kode, ut = _kjoer(tmp_path, kvote, SOENDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["B20", "D20"]
        assert "2 aksjer i gruppa, 1 er alt målt i helgen, og 1 måles i denne kjøringen." in ut


class TestUkedagene:
    @pytest.mark.parametrize("klokke", [FREDAG_KVELD, MANDAG], ids=["fredag", "mandag"])
    def test_boersdagene_er_uendret(self, tmp_path, klokke):
        """Ville feilet hvis endringen slo inn på en børsdag: rekkefølgen er
        den rekkefoelge() gir, de eldste først, og linja om gruppa finnes
        ikke."""
        _fyll(klokke.date())
        for i, symbol in enumerate(ELDSTE_FOERST):
            _rad(symbol, MEDIANER[symbol], FOER + timedelta(days=i))
        koder = ["NY1", *SEKS]
        ventet = rekkefoelge(koder, sist_maalt_i_basen(lagring_sqlite.BASE_STI))
        assert ventet == ["NY1", *ELDSTE_FOERST]
        kvote = _kvote(4, klokke)
        kode, ut = _kjoer(tmp_path, kvote, klokke, koder)
        assert kode == 0, ut
        assert _kall(kvote) == ventet[:4]
        assert not LINJA.search(ut) and "gruppa" not in ut

    @pytest.mark.parametrize("klokke", [LOERDAG, SOENDAG], ids=["loerdag", "soendag"])
    def test_med_bonuskvoten_er_uendret_i_helgen(self, tmp_path, klokke):
        """Ville feilet hvis lørdagsmålingen endret 2.13b: med valget måles
        bare aksjene uten rad, i rekkefølgen fra 2.13, og ingen i gruppa."""
        _seks()
        kvote = _kvote(20, klokke)
        kode, ut = _kjoer(tmp_path, kvote, klokke, ["NY2", *SEKS, "NY1"], med_bonus=True)
        assert kode == 0, ut
        assert _kall(kvote) == ["NY2", "NY1"]
        assert not LINJA.search(ut) and "gruppa" not in ut

    def test_ukedagen_er_datoen_i_oslo_naar_maalingen_starter(self, tmp_path, monkeypatch):
        """Ville feilet hvis ukedagen ble regnet i GMT (gjennomgangen, L6):
        fredag kl. 23:30 GMT er lørdag kl. 00:30 i Oslo og er helg, og søndag
        kl. 23:30 GMT er mandag kl. 00:30 i Oslo og er det ikke."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _seks()
        natt_til_loerdag = datetime(2026, 12, 11, 23, 30, tzinfo=timezone.utc)
        kvote = _kvote(1, natt_til_loerdag)
        kode, ut = _kjoer(tmp_path, kvote, natt_til_loerdag, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20"]
        assert "Lørdagsmålingen: 2 aksjer i gruppa, 0 er alt målt i helgen, og 1 måles i denne kjøringen." in ut
        _fyll(date(2026, 12, 14))
        natt_til_mandag = datetime(2026, 12, 13, 23, 30, tzinfo=timezone.utc)
        kvote = _kvote(1, natt_til_mandag)
        kode, ut = _kjoer(tmp_path, kvote, natt_til_mandag, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["E20"]
        assert not LINJA.search(ut) and "gruppa" not in ut

    def test_neste_helg_er_forrige_helgs_rader_fra_foer_helgen(self, tmp_path, monkeypatch):
        """Ville feilet hvis radene fra forrige helg ble holdt utenfor valget
        av gruppa, eller telte som målt i denne helgen (gjennomgangen, L7):
        søndag 06.12 fikk C den høyeste medianen og A en feil, så gruppa
        lørdag 12.12 er C og B, og ingen av dem er målt i helgen."""
        monkeypatch.setattr(valg, "KVOTE", 2)
        _seks()
        forrige_soendag = datetime(2026, 12, 6, 22, 0, tzinfo=timezone.utc)
        _rad("C20", 99000.5, forrige_soendag)
        _rad("A20", None, forrige_soendag, "HTTP 404 Not Found")
        kvote = _kvote(3, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["C20", "B20", "E20"]
        assert "Lørdagsmålingen: 2 aksjer i gruppa, 0 er alt målt i helgen, og 2 måles i denne kjøringen." in ut


class TestKvoten:
    @pytest.mark.parametrize("klokke", [LOERDAG, SOENDAG], ids=["loerdag", "soendag"])
    @pytest.mark.parametrize("igjen", [0, 1, 3, 20])
    def test_aldri_flere_kall_enn_kvoten_sier_er_igjen(self, tmp_path, klokke, igjen):
        """Ville feilet hvis helgen gjorde et kall til enn /api/user sier er
        igjen, eller et kall gikk fra bonuskvoten: de øverste i gruppa måles
        så langt kallene rekker, og med alt brukt gjøres 0 kall."""
        _fyll(FREDAG)
        koder = [f"K{i:02d}" for i in range(25)]
        for i, kode in enumerate(koder):
            _rad(kode, 9000.5 - i * 10, FOER + timedelta(hours=i))
        kvote = _kvote(igjen, klokke)
        kode, ut = _kjoer(tmp_path, kvote, klokke, koder)
        assert kode == 0, ut
        assert _kall(kvote) == koder[:igjen]
        assert (kvote.brukt, kvote.bonus) == (20, 463)
        assert f"20 aksjer i gruppa, 0 er alt målt i helgen, og {igjen} måles i denne kjøringen." in ut
        if igjen == 0:
            assert "Ingen kall igjen av dagens 20 i GMT" in ut and "API-kall brukt" not in ut

    def test_en_lavere_grense_enn_gruppa_gir_ingen_kall_fra_bonuskvoten(self, tmp_path):
        """Ville feilet hvis antall kall fulgte KVOTE og ikke /api/user: med
        en dagsgrense på 5 måles 5 av de 20, og extraLimit er urørt."""
        _fyll(FREDAG)
        koder = [f"K{i:02d}" for i in range(25)]
        for i, kode in enumerate(koder):
            _rad(kode, 9000.5 - i * 10, FOER + timedelta(hours=i))
        kvote = _kvote(5, LOERDAG, grense=5)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, koder)
        assert kode == 0, ut
        assert _kall(kvote) == koder[:5]
        assert (kvote.brukt, kvote.bonus) == (5, 463)
        assert "15 venter på en ny kjøring." in ut

    def test_extraLimit_vakten_stopper_ogsaa_en_loerdag(self, tmp_path, monkeypatch):
        """Ville feilet hvis vakten mot bonuskvoten var borte i helgen: noe
        annet bruker ett kall fra bonuskvoten under første kall, og målingen
        stopper etter det, med raden lagret."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _seks()
        kvote = _kvote(6, LOERDAG)

        def foer(k):
            k.bonus -= 1

        kvote.foer_kall = foer
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, SEKS)
        assert kode == 1
        assert _kall(kvote) == ["A20"]
        assert "STOPP: extraLimit er endret fra 463 til 462" in ut

    def test_venter_paa_hentingen_ogsaa_i_helgen(self, tmp_path):
        """Ville feilet hvis lørdagsmålingen tok kall før de nye forsøkene:
        mangler en aksje i lista kursen for fredagen, gjøres 0 kall."""
        _fyll(FREDAG, uten=(AKSJEUNIVERS[0].symbol,))
        for i, symbol in enumerate(ELDSTE_FOERST):
            _rad(symbol, MEDIANER[symbol], FOER + timedelta(days=i))
        for klokke in (LOERDAG, SOENDAG):
            kvote = _kvote(20, klokke)
            kode, ut = _kjoer(tmp_path, kvote, klokke, SEKS)
            assert (kode, kvote.kall) == (1, [])
            assert "målingen venter. 0 kall brukt." in ut


class TestFeil:
    def test_et_kall_som_feiler_stopper_ikke_resten_av_gruppa(self, tmp_path, monkeypatch):
        """Ville feilet hvis én feil stoppet resten av gruppa, hvis aksjen
        som feilet uten 404, ikke sto først i neste kjøring, eller hvis en
        ticker som ikke finnes (404), fikk et kall til i samme helg."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _seks()
        kvote = _kvote(3, LOERDAG)
        ekte_hent = kvote.hent

        def hent(ticker, *resten):
            svar = ekte_hent(ticker, *resten)
            if ticker == "A20.OL":
                raise RuntimeError("Timeout")
            if ticker == "B20.OL":
                raise RuntimeError("HTTP 404 Not Found")
            return svar

        kvote.hent = hent
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG, SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20", "B20", "C20"]
        assert _feilet("B20") == "HTTP 404 Not Found" and _feilet("C20") is None
        assert "A20: kallet feilet (Timeout). Ingen rad, så den måles først neste gang." in ut
        kvote = _kvote(3, LOERDAG)
        kode, ut = _kjoer(tmp_path, kvote, LOERDAG + timedelta(minutes=30), SEKS)
        assert kode == 0, ut
        assert _kall(kvote) == ["A20", "E20", "F20"]
        assert "3 aksjer i gruppa, 2 er alt målt i helgen, og 1 måles i denne kjøringen." in ut
        kvote = _kvote(1, SOENDAG)
        kode, ut = _kjoer(tmp_path, kvote, SOENDAG, SEKS)
        assert _kall(kvote) == ["D20"]
        assert "Alle i gruppa er målt i helgen." in ut


class TestLoggen:
    def test_linja_har_antallene_og_ingen_tall_fra_kildene(self, tmp_path, monkeypatch):
        """Ville feilet hvis gruppen ikke kunne se i loggen at
        lørdagsmålingen gikk, eller en median, en kurs eller et volum sto i
        utskriften: utenom datoene er extraLimit det eneste tallet på 100
        eller mer."""
        monkeypatch.setattr(valg, "KVOTE", 3)
        _seks()
        kode, ut = _kjoer(tmp_path, _kvote(4, LOERDAG), LOERDAG, SEKS)
        assert kode == 0, ut
        linjer = ut.splitlines()
        assert linjer[0] == (
            "Lørdagsmålingen: 3 aksjer i gruppa, 0 er alt målt i helgen, og 3 måles i denne kjøringen."
        )
        assert linjer[1].startswith("Måler omsetningen for 4 aksjer med 4 av de 4 kallene")
        assert len(LINJA.findall(ut)) == 1
        uten_datoer = re.sub(r"\d{4}-\d{2}-\d{2}", "", ut)
        assert [int(t) for t in re.findall(r"\d+", uten_datoer) if int(t) >= 100] == [463]

    @pytest.mark.parametrize(
        ("klokke", "start"),
        [(LOERDAG, "Lørdagsmålingen"), (SOENDAG, "Søndag som reserve for lørdagsmålingen")],
        ids=["loerdag", "soendag"],
    )
    def test_en_tom_gruppe_sies_rett_ut(self, tmp_path, klokke, start):
        """Ville feilet hvis en helg uten en eneste median fra før helgen
        stoppet målingen eller ikke sa hvorfor gruppa er tom: da måles de som
        aldri er målt, som før."""
        _fyll(FREDAG)
        kvote = _kvote(2, klokke)
        kode, ut = _kjoer(tmp_path, kvote, klokke, ["NY1", "NY2", "NY3"])
        assert kode == 0, ut
        assert _kall(kvote) == ["NY1", "NY2"]
        assert ut.splitlines()[0] == (
            f"{start}: ingen aksje utenfor lista har en måling med omsetning fra før helgen, så gruppa er tom."
        )


class TestDemoen:
    @pytest.mark.parametrize("klokke", [LOERDAG, SOENDAG], ids=["loerdag", "soendag"])
    def test_demoen_henter_aldri(self, tmp_path, monkeypatch, klokke):
        """Ville feilet hvis demoen kunne hente i helgen: med en demobase
        stopper målingen med kode 1 og 0 kall, før noe leses."""
        _seks()
        monkeypatch.setattr(lagring_sqlite, "er_demobase", lambda sti: True)
        kvote = _kvote(20, klokke)
        with pytest.raises(SystemExit) as utgang:
            _kjoer(tmp_path, kvote, klokke, SEKS)
        assert (utgang.value.code, kvote.kall) == (1, [])

    def test_valg_importerer_ikke_maalingen(self):
        """Ville feilet hvis webserveren fikk med seg målingen gjennom
        valg.py, som app.py importerer og omsetning.py nå leser KVOTE fra:
        valg.py importerer verken omsetning eller hentekommandoen (AD-10)."""
        tre = ast.parse((ROT / "src" / "valg.py").read_text(encoding="utf-8"))
        importert = set()
        for node in ast.walk(tre):
            if isinstance(node, ast.Import):
                importert |= {alias.name for alias in node.names}
            elif isinstance(node, ast.ImportFrom) and node.module:
                importert.add(node.module)
        assert importert & {"omsetning", "fetch_prices"} == set()
