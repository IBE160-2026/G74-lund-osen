"""Tester for story 8.50: «Legg alle N i Min liste» når Min liste er tom.

Gruppens svar 14.12 kl. 01:53, steg 1: når Min liste er tom, står gruppens
tekst og knappen «Legg alle N i Min liste», der N er antallet aksjer appen
følger, fra koden. Knappen setter stjerne på alle dem, uten API-kall, lagres
som en vanlig stjerne (tabellen min_liste) og virker uten skript (skjema med
POST). Den står bare når Min liste er tom.

Testene bruker demobasen i tmp_path og den ekte basen fra én henting i
tmp_path (fiksturene fra test_ettertid_2_17), aldri data/db/ (regel 22).
Ingen nettverkskall (AD-8, conftest.py).
"""

import sqlite3
from pathlib import Path

import pytest

import app as app_modul
import lagring_sqlite
from lagring_sqlite import SqliteMinlistelager, aapne_base
from minliste import Minlistelager, MinneMinlistelager, UkjentAksje
from test_ettertid_2_17 import demoen, ekte, stier  # noqa: F401  (fiksturene)
from test_hoppene_8_36 import DELEN, _finn, _inni, _med_id, _plass, _side, _tre

ROT = Path(__file__).resolve().parent.parent
MALEN = ROT / "src" / "templates" / "index.html"
# Gruppens tekst, ordrett fra svaret kl. 01:53.
TEKSTEN = "Ingen aksjer i Min liste ennå. Trykk på stjernen ☆ foran et selskap for å legge det til, eller:"
RUTA = "/min-liste/legg-alle"
VERSJONENE = pytest.mark.parametrize("hvilken", ("demoen", "ekte"))
# De to visningene der Min liste er tom: siden Min liste og oversikten med
# «Min liste» over tabellen (index.html 232 og 355 på 9fda0501).
TOMME_VISNINGER = ("/min-liste", "/?vis=min")
# Merket i demoen fra start (svaret 19.10 kl. 10:29, test_min_liste.py).
MERKET_I_DEMOEN = ("BRFE", "KVST", "NLYS", "LSTF", "SGNT")


def _klient(request, hvilken: str):
    return request.getfixturevalue(hvilken)


def _basen() -> Path:
    """Basen webserveren bruker: demobasen i demoen, ellers BASE_STI."""
    return lagring_sqlite.demo_sti() if app_modul.demo_paa() else lagring_sqlite.BASE_STI


def _les(sql: str) -> list[tuple]:
    c = sqlite3.connect(f"file:{_basen().as_posix()}?mode=ro", uri=True)
    try:
        return c.execute(sql).fetchall()
    finally:
        c.close()


def _foelger() -> set[str]:
    """Aksjene appen følger, lest rett fra basen, uten koden som testes."""
    return {s for (s,) in _les("SELECT symbol FROM aksje WHERE ut IS NULL")}


def _i_min_liste() -> set[str]:
    return {s for (s,) in _les("SELECT symbol FROM min_liste")}


def _alt_utenom_min_liste() -> dict[str, list]:
    tabeller = [t for (t,) in _les("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")]
    return {t: _les(f'SELECT * FROM "{t}" ORDER BY rowid') for t in tabeller if t != "min_liste"}


def _toem(klient) -> None:
    """Tar stjernen bort fra alle som er merket, så Min liste er tom."""
    for symbol in sorted(_i_min_liste()):
        svar = klient.post("/min-liste/merk", data={"symbol": symbol, "til": "fjern", "tilbake": "/"})
        assert svar.status_code == 303, symbol
    assert _i_min_liste() == set()


def _legg_alle(klient, tilbake: str = "/min-liste", **hoder):
    return klient.post(RUTA, data={"tilbake": tilbake}, headers=hoder or None)


def _knappen(n: int) -> str:
    return f"Legg alle {n} i Min liste"


class TestTekstenOgKnappen:
    """AK1, AK2 og AK6: hva som står, og hvor."""

    @VERSJONENE
    @pytest.mark.parametrize("adresse", TOMME_VISNINGER)
    def test_tom_min_liste_har_gruppens_tekst_og_knappen(self, request, hvilken, adresse):
        """AK1. Ville feilet hvis teksten ikke var gruppens ordrett, knappen
        manglet, eller N ikke var antallet aksjer appen følger."""
        klient = _klient(request, hvilken)
        _toem(klient)
        side = _side(klient, adresse)
        n = len(_foelger())
        assert n > 0
        assert TEKSTEN in side
        assert side.count(_knappen(n)) == 1
        tre = _tre(side)
        skjemaene = _finn(tre, "form", "legg-alle")
        assert len(skjemaene) == 1
        skjema = skjemaene[0]
        # Virker uten skript: et vanlig skjema med POST og en knapp som sender det.
        assert skjema["attr"].get("method") == "post" and skjema["attr"].get("action") == RUTA
        knappene = [e for e in _finn(tre, "button") if any(o is skjema for o in e["over"])]
        assert len(knappene) == 1 and knappene[0]["attr"].get("type") == "submit"
        assert knappene[0]["tekst"].strip() == _knappen(n)
        # Teksten står i avsnittet med ankeret, og knappen rett etter.
        avsnittet = _med_id(tre, "aksjene")
        assert avsnittet["tag"] == "p" and avsnittet["tekst"].strip() == TEKSTEN
        assert _plass(tre, avsnittet) < _plass(tre, skjema)

    def test_n_er_ulik_i_demoen_og_den_ekte(self, request):
        """AK1. Ville feilet hvis N var skrevet inn i malen: demoen følger 18,
        og den ekte basen etter hentingen et annet antall."""
        tallene = {}
        for hvilken in ("demoen", "ekte"):
            klient = _klient(request, hvilken)
            _toem(klient)
            n = len(_foelger())
            assert _knappen(n) in _side(klient, "/min-liste"), hvilken
            tallene[hvilken] = n
        assert tallene["demoen"] == 18
        assert tallene["demoen"] != tallene["ekte"]

    def test_tallet_vises_med_funksjonen_for_tall(self):
        """Regel 21: N vises med tall(…, 'heltall'), ikke som det står i koden."""
        malen = MALEN.read_text(encoding="utf-8")
        assert "Legg alle {{ antall_foelger|tall('heltall') }} i Min liste" in malen

    @VERSJONENE
    @pytest.mark.parametrize("adresse", ("/", "/min-liste", "/min-liste?vis=alle", "/?vis=min"))
    def test_med_en_aksje_i_min_liste_staar_verken_teksten_eller_knappen(self, request, hvilken, adresse):
        """AK2. Ville feilet hvis knappen sto når noe er merket, eller på en
        side der Min liste ikke er tom."""
        klient = _klient(request, hvilken)
        _toem(klient)
        symbol = sorted(_foelger())[0]
        assert klient.post("/min-liste/merk", data={"symbol": symbol, "til": "merk", "tilbake": "/"}).status_code == 303
        side = _side(klient, adresse)
        assert TEKSTEN not in side
        assert "Legg alle" not in side and RUTA not in side

    @pytest.mark.parametrize("adresse", ("/", "/min-liste?vis=alle"))
    def test_knappen_staar_ikke_der_tabellen_staar(self, request, adresse):
        """AK2. «Alle» og oversikten uten «Min liste» viser tabellen med
        stjernene, også når Min liste er tom, og har ikke knappen."""
        klient = _klient(request, "ekte")
        assert _i_min_liste() == set()
        side = _side(klient, adresse)
        assert 'class="tabellboks"' in side
        assert TEKSTEN not in side and RUTA not in side

    def test_den_ekte_starter_tom_med_knappen(self, request):
        """AK2: stjernene er tomme fra start, som før, og knappen står."""
        klient = _klient(request, "ekte")
        assert _i_min_liste() == set()
        side = _side(klient, "/min-liste")
        assert 'class="stjerneknapp merket"' not in _side(klient, "/min-liste?vis=alle")
        assert _knappen(len(_foelger())) in side

    def test_demoen_starter_med_fem_og_uten_knappen(self, request):
        """AK2: demoen starter med fem merket, så knappen står ikke."""
        klient = _klient(request, "demoen")
        assert _i_min_liste() == set(MERKET_I_DEMOEN)
        assert RUTA not in _side(klient, "/min-liste")

    def test_skjemaet_staar_inni_delen_som_lukkes_riktig(self, request):
        """AK6, som AK5 og AK6 i 8.36. Ville feilet hvis skjemaet sto etter at
        #aksjene-dine var lukket, eller delen ikke ble lukket."""
        klient = _klient(request, "ekte")
        tre = _tre(_side(klient, "/min-liste"))
        assert _inni(_finn(tre, "form", "legg-alle")[0], DELEN)
        assert _inni(_med_id(tre, "aksjene"), DELEN)
        for utenfor in ("din-egen-liste", "egen-liste-tittel"):
            assert not _inni(_med_id(tre, utenfor), DELEN), utenfor


class TestTrykket:
    """AK3, AK4 og AK5: hva knappen skriver."""

    @VERSJONENE
    @pytest.mark.parametrize("tilbake", TOMME_VISNINGER)
    def test_trykket_merker_alle_appen_foelger(self, request, hvilken, tilbake):
        """AK3. Ville feilet hvis knappen merket færre eller andre enn aksjene
        appen følger, skrev i en annen tabell, eller sendte et annet sted."""
        klient = _klient(request, hvilken)
        _toem(klient)
        foer = _alt_utenom_min_liste()
        svar = _legg_alle(klient, tilbake=tilbake)
        assert svar.status_code == 303
        assert svar.headers["Location"] == f"{tilbake}#{app_modul.AKSJETOPPEN}"
        assert _i_min_liste() == _foelger()
        assert _alt_utenom_min_liste() == foer
        # Som en vanlig stjerne: fylt i tabellen, og teksten og knappen er borte.
        alle = _side(klient, "/min-liste?vis=alle")
        assert alle.count('class="stjerneknapp merket"') == len(_foelger())
        side = _side(klient, tilbake)
        assert TEKSTEN not in side and RUTA not in side

    @VERSJONENE
    def test_et_nytt_trykk_skriver_ingenting(self, request, hvilken):
        """AK4. Ville feilet hvis et dobbeltklikk, eller et trykk fra en side
        som sto åpen, satte stjernen tilbake på en aksje som er tatt ut."""
        klient = _klient(request, hvilken)
        _toem(klient)
        assert _legg_alle(klient).status_code == 303
        assert _legg_alle(klient).status_code == 303
        assert _i_min_liste() == _foelger()
        ute = sorted(_foelger())[0]
        assert klient.post("/min-liste/merk", data={"symbol": ute, "til": "fjern", "tilbake": "/"}).status_code == 303
        etter = _i_min_liste()
        assert _legg_alle(klient).status_code == 303
        assert _i_min_liste() == etter and ute not in etter

    def test_en_post_fra_en_annen_side_gir_403(self, request):
        """AK5. Ingenting er skrevet etter 403. Ville feilet hvis Origin-sjekken
        manglet, så en annen side kunne fylt Min liste for brukeren."""
        klient = _klient(request, "ekte")
        for opphav in ("http://evil.example", "http://localhost.evil.example", "null"):
            assert _legg_alle(klient, Origin=opphav).status_code == 403, opphav
        assert _i_min_liste() == set()
        assert _legg_alle(klient, Origin="http://localhost").status_code == 303
        assert _i_min_liste() == _foelger()

    def test_en_ukjent_tilbake_gir_oversikten(self, request):
        """Som stjernen: tilbake godtar bare / og /min-liste."""
        klient = _klient(request, "ekte")
        svar = _legg_alle(klient, tilbake="https://evil.example/")
        assert svar.status_code == 303
        assert svar.headers["Location"] == f"/#{app_modul.AKSJETOPPEN}"


class TestPorten:
    """AK4 og AK7: er_tom() og merk_alle() i begge lagrene."""

    def _base(self, tmp_path: Path) -> sqlite3.Connection:
        sti = tmp_path / "ose.db"
        aapne_base(sti).close()
        return aapne_base(sti)

    def test_begge_lagrene_oppfyller_porten(self, tmp_path):
        c = self._base(tmp_path)
        try:
            assert isinstance(SqliteMinlistelager(c), Minlistelager)
        finally:
            c.close()
        assert isinstance(MinneMinlistelager(["EQNR"]), Minlistelager)

    def test_merk_alle_skriver_bare_naar_lista_er_tom(self, tmp_path):
        c = self._base(tmp_path)
        try:
            lager = SqliteMinlistelager(c)
            assert lager.er_tom()
            assert lager.merk_alle(["EQNR", "DNB"]) is True
            assert lager.merkede() == {"EQNR", "DNB"} and not lager.er_tom()
            lager.fjern("DNB")
            assert lager.merk_alle(["EQNR", "DNB"]) is False
            assert lager.merkede() == {"EQNR"}
        finally:
            c.close()
        minne = MinneMinlistelager(["EQNR", "DNB"])
        assert minne.er_tom() and minne.merk_alle(["EQNR", "DNB"]) is True
        minne.fjern("DNB")
        assert minne.merk_alle(["EQNR", "DNB"]) is False and minne.merkede() == {"EQNR"}

    def test_et_ukjent_symbol_avviser_alle(self, tmp_path):
        """Ville feilet hvis noen ble skrevet før et ukjent symbol ble avvist."""
        c = self._base(tmp_path)
        try:
            lager = SqliteMinlistelager(c)
            with pytest.raises(UkjentAksje):
                lager.merk_alle(["EQNR", "XXX"])
            assert c.execute("SELECT COUNT(*) FROM min_liste").fetchone()[0] == 0
        finally:
            c.close()
        minne = MinneMinlistelager(["EQNR"])
        with pytest.raises(UkjentAksje):
            minne.merk_alle(["EQNR", "XXX"])
        assert minne.er_tom()

    def test_en_aksje_som_venter_med_stjerne_gjoer_lista_ikke_tom(self, tmp_path):
        """AK7. En aksje som venter etter «Følg», med stjerne, står i Min liste
        (8.26, tillegg 3), så lista er ikke tom og knappen skriver ingenting."""
        c = self._base(tmp_path)
        try:
            c.execute(
                "INSERT INTO oenske (handling, symbol, navn, sektor, laget) "
                "VALUES ('folg', 'NYTT', 'Nytt Selskap', 'Energi', '2026-12-14T02:00')"
            )
            lager = SqliteMinlistelager(c)
            lager.merk("NYTT")
            assert not lager.er_tom()
            assert lager.merk_alle(["EQNR"]) is False
            assert lager.merkede_som_venter() == {"NYTT"} and lager.merkede() == frozenset()
        finally:
            c.close()

    def test_en_merket_aksje_som_er_tatt_ut_teller_ikke(self, tmp_path):
        """En rad for en aksje som er tatt ut, vises ikke, så Min liste er tom."""
        c = self._base(tmp_path)
        try:
            lager = SqliteMinlistelager(c)
            lager.merk("EQNR")
            c.execute("UPDATE aksje SET ut = '2026-09-01' WHERE symbol = 'EQNR'")
            assert lager.er_tom()
            assert lager.merk_alle(["DNB"]) is True
            assert {s for (s,) in c.execute("SELECT symbol FROM min_liste")} == {"EQNR", "DNB"}
        finally:
            c.close()
