"""Story 4.4, del B: reserveteksten når kontrollen stopper KI-teksten -
gruppens svar 18.12 kl. 22:47, FR-603, FR-607, AD-7, AD-10,
spec-4-4-ferdige-setninger-naar-feltet-finnes.md.

Testene feiler på main (df7842b3): der finnes verken tabellen, porten eller
merket, og siden sier «stoppet av kontrollen». Ingen nettkall (AD-8), ingen
modell, og basene ligger under tmp_path (regel 22).
"""

import sqlite3
from datetime import date

import pytest

import app as app_modul
import ki_visning
import lagring_sqlite
from ki_dagen import DAGSPROMPTVERSJON
from ki_eksempel import tekst_om_aksjen, tekst_om_dagen
from ki_prompt import PROMPTVERSJON
from ki_visning import KAPSEL
from kilogg import Emne, KIRad
from kilogg_minne import MinneKILogg
from lagring_sqlite import SqliteKILogg, aapne_base
from test_ki_dagen import FREDAG, TEKSTEN, forsiden_med
from test_ki_grunnen_8_49 import KONTROLLEN, _boersdagen, _ki_delen, _side
from test_ki_tekst import TIRSDAG, FalskModell, kjoer, radene
from test_ki_visning import GRUNNLAG, VURDERING, kirad, skriv_kirad

STOPPET = "Kjøp aksjen nå."


def merket() -> str:
    """Merket fra spesifikasjonen, hentet når testen kjører."""
    return ki_visning.MERKE_RESERVE


def reserve(emne: Emne, tekst: str, besto: bool = True, grunn: str | None = None, versjon: str = PROMPTVERSJON):
    from kilogg import Reservetekst

    return Reservetekst(emne=emne, tekst=tekst, besto=besto, grunn=grunn, promptversjon=versjon)


def skriv_reserve(rad) -> None:
    """Rett i basen, med adapterens egen INSERT, uten datokontrollen."""
    tilkobling = aapne_base(lagring_sqlite.BASE_STI)
    try:
        tilkobling.execute(
            lagring_sqlite._RESERVE_SKRIV,
            (
                rad.emne.slag,
                rad.emne.dato.isoformat(),
                rad.emne.symbol,
                rad.tekst,
                int(rad.besto),
                rad.grunn,
                rad.promptversjon,
            ),
        )
        tilkobling.commit()
    finally:
        tilkobling.close()


@pytest.fixture
def klient():
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


class TestHentingen:
    """AK4: hentingen lager og lagrer reserveteksten med det samme."""

    def test_stoppet_tekst_faar_reservetekst(self, stier):
        """Ville feilet hvis hentingen ikke lagret en reservetekst når
        kontrollen stoppet teksten, eller ikke kjørte den gjennom kontrollen."""
        raa, base = stier
        _, _, ut = kjoer(raa, base, FalskModell(tekst=STOPPET))
        rader = radene(base)
        tilkobling = aapne_base(base)
        try:
            logg = SqliteKILogg(tilkobling, lambda: None)
            for symbol, rad in rader.items():
                assert rad is not None and not rad.besto and rad.tekst == STOPPET, symbol
                res = logg.les_reserve(Emne.aksje(symbol, TIRSDAG))
                assert res is not None and res.besto and res.grunn is None, symbol
                assert res.tekst == tekst_om_aksjen(rad.grunnlag, ki_visning_ordlyd(rad.grunnlag)), symbol
                assert res.promptversjon == PROMPTVERSJON
            dagen = logg.les(Emne.dagen(TIRSDAG))
            assert dagen is not None and not dagen.besto
            res = logg.les_reserve(Emne.dagen(TIRSDAG))
            assert res is not None and res.besto and res.tekst == tekst_om_dagen(dagen.grunnlag)
            assert res.promptversjon == DAGSPROMPTVERSJON
        finally:
            tilkobling.close()
        assert "15 ble stoppet av kontrollen (15 fikk reservetekst)" in ut
        assert "Teksten om dagen: ble stoppet av kontrollen, og reserveteksten besto." in ut

    def test_ingen_reservetekst_naar_teksten_besto_eller_modellen_feilet(self, stier):
        """Ville feilet hvis en tekst som besto, eller en rad uten tekst, fikk
        en reservetekst."""
        from ki_modell import ModellFeilet

        raa, base = stier
        kjoer(raa, base, FalskModell(feil=ModellFeilet("svarer ikke")))
        tilkobling = aapne_base(base)
        try:
            logg = SqliteKILogg(tilkobling, lambda: None)
            assert all(logg.les_reserve(Emne.aksje(s, TIRSDAG)) is None for s in radene(base))
        finally:
            tilkobling.close()

    def test_besto_teksten_ingen_reserve(self, stier):
        raa, base = stier
        kjoer(raa, base, FalskModell())
        tilkobling = aapne_base(base)
        try:
            logg = SqliteKILogg(tilkobling, lambda: None)
            assert all(logg.les_reserve(Emne.aksje(s, TIRSDAG)) is None for s in radene(base))
        finally:
            tilkobling.close()


def ki_visning_ordlyd(grunnlag):
    from ki_formene import ordlyd_om_hovedindeksen

    return ordlyd_om_hovedindeksen(grunnlag)


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


class TestLagringen:
    """AK8: tabellen fra 0018 og porten."""

    @pytest.fixture(params=["minne", "sqlite"])
    def logg(self, request, tmp_path):
        from datetime import datetime, timezone

        klokke = lambda: datetime(2026, 10, 30, 20, 0, tzinfo=timezone.utc)  # noqa: E731
        if request.param == "minne":
            yield MinneKILogg(klokke)
            return
        tilkobling = aapne_base(tmp_path / "ose.db")
        yield SqliteKILogg(tilkobling, klokke)
        tilkobling.close()

    def test_skriv_og_les(self, logg):
        rad = kirad(FREDAG, besto=False, grunn="5: formen")
        assert logg.skriv(rad)
        res = reserve(rad.emne, tekst_om_aksjen(GRUNNLAG))
        assert logg.skriv_reserve(res)
        assert logg.les_reserve(rad.emne) == res
        # Én rad per emne: den andre står ikke.
        assert not logg.skriv_reserve(reserve(rad.emne, "Signalet har ingen retning."))
        assert logg.les_reserve(rad.emne) == res

    def test_uten_stoppet_kirad_avvises(self, logg):
        """Ville feilet hvis en reservetekst kunne stå uten en KI-rad
        kontrollen stoppet."""
        emne = Emne.aksje("EQNR", FREDAG)
        with pytest.raises((ValueError, sqlite3.Error)):
            logg.skriv_reserve(reserve(emne, tekst_om_aksjen(GRUNNLAG)))
        assert logg.skriv(kirad(FREDAG))
        with pytest.raises((ValueError, sqlite3.Error)):
            logg.skriv_reserve(reserve(emne, tekst_om_aksjen(GRUNNLAG)))

    def test_endres_og_slettes_ikke(self, tmp_path):
        tilkobling = aapne_base(tmp_path / "ose.db")
        try:
            skriv_direkte(tilkobling, kirad(besto=False, grunn="5: formen"))
            tilkobling.execute(
                lagring_sqlite._RESERVE_SKRIV,
                ("aksje", "2026-10-31", "EQNR", "Signalet har ingen retning.", 1, None, PROMPTVERSJON),
            )
            with pytest.raises(sqlite3.Error, match="AD-7"):
                tilkobling.execute("UPDATE reservetekst SET tekst = 'x'")
            with pytest.raises(sqlite3.Error, match="AD-7"):
                tilkobling.execute("DELETE FROM reservetekst")
        finally:
            tilkobling.close()

    def test_typen_godtar_bare_besto_uten_grunn(self):
        emne = Emne.aksje("EQNR", date(2026, 10, 31))
        with pytest.raises(ValueError):
            reserve(emne, "x", besto=True, grunn="1: noe")
        with pytest.raises(ValueError):
            reserve(emne, "x", besto=False, grunn=None)
        with pytest.raises(ValueError):
            reserve(emne, "  ")
        with pytest.raises(ValueError):
            reserve(Emne.melding("m1", date(2026, 10, 31)), "x")


def skriv_direkte(tilkobling, rad: KIRad) -> None:
    tilkobling.execute(
        lagring_sqlite._KI_SKRIV,
        (
            rad.emne.slag,
            rad.emne.dato.isoformat(),
            rad.emne.symbol,
            rad.emne.melding_id,
            rad.grunnlag_som_json(),
            rad.regelen,
            rad.tekst,
            int(rad.besto),
            rad.grunn,
            rad.promptversjon,
            rad.tjeneste,
            rad.modell,
            rad.modell_id,
            rad.seed,
            rad.temperatur,
            rad.maskinvare,
            rad.ollama_versjon,
        ),
    )


class TestVisningen:
    def test_reserve_vises_i_stedet_for_kontrollen(self):
        """AK5: ville feilet hvis visningen sa «stoppet av kontrollen» når
        reserveteksten besto."""
        rad = kirad(besto=False, grunn="5: formen")
        res = reserve(rad.emne, tekst_om_aksjen(GRUNNLAG))
        ki = ki_visning.bygg_ki_visning(rad, VURDERING, andre_har_rader=True, reserve=res)
        assert ki.vist and ki.reserve and ki.tekst == res.tekst and ki.modell is None and not ki.for_haand

    def test_reserve_som_ikke_besto_gir_kontrollen(self):
        rad = kirad(besto=False, grunn="5: formen")
        res = reserve(rad.emne, "x y.", besto=False, grunn="5: noe")
        ki = ki_visning.bygg_ki_visning(rad, VURDERING, andre_har_rader=True, reserve=res)
        assert not ki.vist and ki.grunn == KONTROLLEN

    def test_vakta_gjelder_reserven(self):
        rad = kirad(besto=False, grunn="5: formen")
        res = reserve(rad.emne, "Dette er et kjøpssignal.")
        ki = ki_visning.bygg_ki_visning(rad, VURDERING, andre_har_rader=True, reserve=res)
        assert not ki.vist


class TestAksjesiden:
    def test_reserveteksten_med_merket_under(self, klient, aksje_dag):
        """AK5: ville feilet på main, der siden sa «stoppet av kontrollen»,
        og hvis merket ikke sto rett under teksten, eller siden sa «Laget av
        KI» eller «Modell:» ved reserveteksten."""
        rad = kirad(aksje_dag, besto=False, grunn="5: formen")
        skriv_kirad(rad)
        skriv_reserve(reserve(rad.emne, tekst_om_aksjen(GRUNNLAG)))
        del_ = _ki_delen(_side(klient, "/aksje/EQNR"))
        assert KONTROLLEN not in del_
        assert f'<p class="merke-ki reserve">{merket()}</p>' in del_
        assert del_.index("ki-tekst") < del_.index(merket())
        assert "Laget av KI" not in del_ and "Modell:" not in del_

    def test_uten_reserve_som_foer(self, klient, aksje_dag):
        skriv_kirad(kirad(aksje_dag, besto=False, grunn="5: formen"))
        del_ = _ki_delen(_side(klient, "/aksje/EQNR"))
        assert f'<p class="uten">{KONTROLLEN}</p>' in del_ and merket() not in del_

    def test_ki_av_skjuler_reserven(self, klient, aksje_dag):
        """AK6."""
        rad = kirad(aksje_dag, besto=False, grunn="5: formen")
        skriv_kirad(rad)
        skriv_reserve(reserve(rad.emne, tekst_om_aksjen(GRUNNLAG)))
        klient.set_cookie(KAPSEL, "av")
        side = _side(klient, "/aksje/EQNR")
        assert merket() not in side and "Trenden ga et positivt utslag" not in side


class TestBoersdagen:
    def test_reserveteksten_med_merket_under(self, klient):
        """AK5 for «Børsdagen kort fortalt»: ville feilet på main."""
        grunnlag = forsiden_med(TEKSTEN, besto=False)
        skriv_reserve(reserve(Emne.dagen(FREDAG), tekst_om_dagen(grunnlag), versjon=DAGSPROMPTVERSJON))
        del_ = _boersdagen(_side(klient, "/"))
        assert KONTROLLEN not in del_
        assert f'<p class="merke-ki reserve">{merket()}</p>' in del_
        assert del_.index("ki-tekst") < del_.index(merket())
        assert "Laget av KI" not in del_ and "Modell:" not in del_

    def test_ki_av_skjuler_reserven(self, klient):
        """AK6."""
        grunnlag = forsiden_med(TEKSTEN, besto=False)
        skriv_reserve(reserve(Emne.dagen(FREDAG), tekst_om_dagen(grunnlag), versjon=DAGSPROMPTVERSJON))
        klient.set_cookie(KAPSEL, "av")
        assert merket() not in _side(klient, "/")


@pytest.fixture
def aksje_dag():
    """EQNR med 61 dager og vurderingen for siste dag (31.10), som fixturen
    aksje i test_ki_visning.py."""
    from datetime import datetime

    from test_app import HENTET, serie, skriv_serie, skriv_vurdering

    rader = serie([100.0] * 61)
    skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
    skriv_vurdering("EQNR", rader[-1].dato, VURDERING)
    return rader[-1].dato
