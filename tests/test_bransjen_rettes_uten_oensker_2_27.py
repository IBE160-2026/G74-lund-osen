"""Story 2.27: hentingen retter bransjen til en egen aksje også når ingen
ønsker venter (gruppens svar 06.12 kl. 19:10).

Spesifikasjonen er spec-2-27-bransjen-rettes-uten-oensker.md. Tilstanden lages
med hentingen selv: kveldens henting går tirsdag 22.09, brukeren følger NYA og
NYB, og hentingen onsdag 23.09 tar dem inn og henter kursene. Så har ingen
ønsker ventet siden, som i den ekte basen. Bransjen blir «gal» ved at den
faste i BRANSJE byttes, som i testen fra 8.22. Hver test har sin egen base og
sine egne råfiler under tmp_path (regel 22), og ingen test gjør nettkall
(AD-8).
"""

import sqlite3
from datetime import date, timedelta

import pytest

import ferdige_lister
import fetch_prices as fp
from lagring_sqlite import aapne_base
from test_fetch_prices import LOERDAG_26_09_KL_12, OEYEBLIKK_22_09, kjoer_23, sha
from test_valg import FASTE, med_boersen
from valg import Valglager

ONSDAG_KVELD = OEYEBLIKK_22_09 + timedelta(days=1)
TORSDAG_KVELD = OEYEBLIKK_22_09 + timedelta(days=2)
TORSDAG_24_09 = date(2026, 9, 24)
FREDAG_25_09 = date(2026, 9, 25)
LINJA = "NYA har fått bransjen Teknologi fra kontrollsjekken (var Kraft)."


@pytest.fixture(autouse=True)
def faste_bransjer(monkeypatch):
    for kode, bransje in FASTE.items():
        monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransje)


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


@pytest.fixture
def aapnet(monkeypatch):
    """Hver åpning av basen fra fetch_prices: True for skrivebeskyttet. Satt
    opp etter at tilstanden er laget, så bare kallet under test telles."""
    kall: list[bool] = []

    def start():
        ekte = fp.aapne_base

        def spion(sti, **kw):
            kall.append(bool(kw.get("skrivebeskyttet", False)))
            return ekte(sti, **kw)

        monkeypatch.setattr(fp, "aapne_base", spion)
        return kall

    return start


def _les(base, sql: str, *verdier):
    t = sqlite3.connect(f"file:{base.as_posix()}?mode=ro", uri=True)
    try:
        return t.execute(sql, verdier).fetchall()
    finally:
        t.close()


def _sektor(base, symbol: str) -> str:
    return _les(base, "SELECT sektor FROM aksje WHERE symbol = ?", symbol)[0][0]


def _alt(base) -> dict[str, list]:
    """Hver rad i hver tabell i basen, så testen ser hva som er endret."""
    tabeller = [r[0] for r in _les(base, "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")]
    return {t: _les(base, f"SELECT * FROM {t} ORDER BY rowid") for t in tabeller}


def _egne_med_kurser(raa, base) -> None:
    """NYA (Kraft) og NYB (Helse) er egne aksjer i lista med kurser, og ingen
    ønsker venter."""
    kjoer_23(raa, base, OEYEBLIKK_22_09)
    med_boersen(base)
    lager = Valglager(aapne_base(base), lambda: OEYEBLIKK_22_09 + timedelta(hours=1))
    try:
        lager.folg("NYA", FASTE["NYA"])
        lager.folg("NYB", FASTE["NYB"])
    finally:
        lager._t.close()
    _, kall, ut = kjoer_23(raa, base, ONSDAG_KVELD)
    assert "NYA.OL" in kall and "NYB.OL" in kall, ut
    assert _sektor(base, "NYA") == "Kraft" and _sektor(base, "NYB") == "Helse"
    assert _les(base, "SELECT count(*) FROM kurs WHERE symbol IN ('NYA', 'NYB')")[0][0] > 0
    assert _les(base, "SELECT count(*) FROM oenske WHERE tatt_i_bruk IS NULL AND avvist IS NULL") == [(0,)]


class TestRettingen:
    def test_en_egen_aksje_med_gal_bransje_rettes_uten_oensker(self, stier, monkeypatch):
        """Ville feilet hvis hentingen bare rettet bransjen når et ønske
        ventet eller en egen aksje manglet kurser (AK1): slik sto de tre egne
        aksjene med den gamle bransjen i basen fra 10.11 til 06.12."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")

        linjer = fp.ta_i_bruk_oenskene(base, TORSDAG_24_09)

        assert linjer == [LINJA]
        assert _sektor(base, "NYA") == "Teknologi"

    def test_linja_staar_i_utskriften_fra_hentingen(self, stier, monkeypatch):
        """Ville feilet hvis en vanlig henting ikke rettet bransjen, eller
        rettet den uten å si det i utskriften, som er kveldsloggen (AK2)."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")

        _, _, ut = kjoer_23(raa, base, TORSDAG_KVELD)

        assert LINJA in ut.splitlines()
        assert _sektor(base, "NYA") == "Teknologi"

    def test_andre_gang_aapnes_basen_ikke_for_skriving(self, stier, monkeypatch, aapnet):
        """Ville feilet hvis rettingen ikke ble gjort første gang, eller hvis
        basen ble åpnet for skriving hver kveld etter at bransjen var rettet
        (AK7)."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")
        assert fp.ta_i_bruk_oenskene(base, TORSDAG_24_09) == [LINJA]
        foer = sha(base)
        kall = aapnet()

        assert fp.ta_i_bruk_oenskene(base, FREDAG_25_09) == []

        assert kall == [True]
        assert sha(base) == foer

    def test_bare_bransjen_til_aksjen_endres(self, stier, monkeypatch):
        """Ville feilet hvis rettingen skrev om noe som alt er lagret (AD-7,
        AK6): vurderingene, KI-loggen, kursene og hver annen rad er som før,
        og i aksje er bare sektor for NYA endret. Ville også feilet hvis en
        av de 15 eller en aksje som er tatt ut, ble rettet sammen med den
        egne (AK4)."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        with aapne_base(base) as t:
            t.execute("UPDATE aksje SET ut = '2026-09-24' WHERE symbol = 'NYB'")
        t.close()
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYB", "Kraft")
        monkeypatch.setitem(ferdige_lister.BRANSJE, "DNB", "Teknologi")
        foer = _alt(base)
        assert foer["vurdering"] and "ki_logg" in foer

        assert fp.ta_i_bruk_oenskene(base, TORSDAG_24_09) == [LINJA]

        etter = _alt(base)
        assert {t for t in foer if foer[t] != etter[t]} == {"aksje"}
        kolonner = [r[1] for r in _les(base, "PRAGMA table_info(aksje)")]
        i = kolonner.index("sektor")
        ulike = [(f, e) for f, e in zip(foer["aksje"], etter["aksje"], strict=True) if f != e]
        assert len(ulike) == 1
        f, e = ulike[0]
        assert f[kolonner.index("symbol")] == "NYA" and (f[i], e[i]) == ("Kraft", "Teknologi")
        assert f[:i] + f[i + 1 :] == e[:i] + e[i + 1 :]
        assert _sektor(base, "DNB") == "Finans" and _sektor(base, "NYB") == "Helse"


class TestBasenAapnesIkke:
    def test_med_riktig_bransje_og_ingen_oensker(self, stier, aapnet):
        """Ville feilet hvis basen ble åpnet for skriving, og migrert, hver
        kveld uten at noe skulle skrives (AK3): tellingen leser
        skrivebeskyttet."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        foer = sha(base)
        kall = aapnet()

        assert fp.ta_i_bruk_oenskene(base, TORSDAG_24_09) == []

        assert kall == [True]
        assert sha(base) == foer

    def test_de_15_og_en_som_er_tatt_ut_gir_ikke_skriving(self, stier, monkeypatch, aapnet):
        """Ville feilet hvis tellingen tok med en av de 15 eller en egen
        aksje som er tatt ut, når BRANSJE sier noe annet enn aksje (AK4):
        rettingen rører dem ikke, så basen ville blitt åpnet for skriving
        hver kveld uten at noe ble rettet."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        with aapne_base(base) as t:
            t.execute("UPDATE aksje SET ut = '2026-09-24' WHERE symbol = 'NYB'")
        t.close()
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYB", "Kraft")
        monkeypatch.setitem(ferdige_lister.BRANSJE, "DNB", "Teknologi")
        foer = sha(base)
        kall = aapnet()

        assert fp.ta_i_bruk_oenskene(base, TORSDAG_24_09) == []

        assert kall == [True]
        assert sha(base) == foer
        assert _sektor(base, "DNB") == "Finans" and _sektor(base, "NYB") == "Helse"

    def test_en_egen_aksje_uten_fast_bransje_gir_ikke_skriving(self, stier, monkeypatch, aapnet):
        """Ville feilet hvis en egen aksje som ikke står i BRANSJE, ble talt
        som et avvik (AK5): den har ingen fast bransje å få, så bransjen i
        aksje står."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        monkeypatch.delitem(ferdige_lister.BRANSJE, "NYA")
        assert ferdige_lister.fast_bransje("NYA") is None
        foer = sha(base)
        kall = aapnet()

        assert fp.ta_i_bruk_oenskene(base, TORSDAG_24_09) == []

        assert kall == [True]
        assert sha(base) == foer
        assert _sektor(base, "NYA") == "Kraft"


class TestGjennomgangen:
    """Gjennomgangen med fire roller 06.12: TH-1, TH-2, TH-4 og AK-2."""

    def test_to_egne_aksjer_med_gal_bransje_rettes_begge(self, stier, monkeypatch):
        """Ville feilet hvis bare den første egne aksjen med en annen bransje
        ble rettet, eller hvis linjene ikke kom én per aksje (TH-2)."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYB", "Energi")

        linjer = fp.ta_i_bruk_oenskene(base, TORSDAG_24_09)

        assert linjer == [LINJA, "NYB har fått bransjen Energi fra kontrollsjekken (var Helse)."]
        assert _sektor(base, "NYA") == "Teknologi" and _sektor(base, "NYB") == "Energi"

    def test_en_feil_i_tellingen_stopper_ikke_hentingen(self, stier, monkeypatch):
        """Ville feilet hvis en feil fra basen i tellingen av avvikene ble
        kastet videre og stoppet hentingen (TH-1): kallet gir én linje, og
        ingenting er skrevet."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")
        foer = sha(base)

        def feiler(_tilkobling):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(fp.valg, "egne_med_annen_bransje", feiler)

        linjer = fp.ta_i_bruk_oenskene(base, TORSDAG_24_09)

        assert len(linjer) == 1 and "OperationalError" in linjer[0]
        assert sha(base) == foer and _sektor(base, "NYA") == "Kraft"

    def test_en_henting_i_helgen_retter_ikke(self, stier, monkeypatch):
        """Ville feilet hvis bransjen ble rettet av en henting som ikke går på
        selve børsdagen (TH-4): betingelsen rundt kallet er den samme som for
        ønskene, og en henting lørdag gjelder fredag."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")

        _, _, ut = kjoer_23(raa, base, LOERDAG_26_09_KL_12)

        assert "har fått bransjen" not in ut
        assert _sektor(base, "NYA") == "Kraft"

    def test_en_rad_i_ki_loggen_staar_som_foer(self, stier, monkeypatch):
        """Ville feilet hvis rettingen skrev om en KI-tekst som alt er lagret
        (AD-7, AK-2): raden i ki_logg for aksjen, med den gamle bransjen i
        grunnlaget, er lik før og etter."""
        raa, base = stier
        _egne_med_kurser(raa, base)
        with aapne_base(base) as t:
            t.execute(
                "INSERT INTO ki_logg (slag, dato, symbol, grunnlag, regelen, tekst, besto, promptversjon, "
                "tjeneste, modell) VALUES ('aksje', '2026-09-23', 'NYA', '{\"bransje\": \"Kraft\"}', 'regel', "
                "'En tekst.', 1, 'p1', 'lokal', 'modell')"
            )
        t.close()
        monkeypatch.setitem(ferdige_lister.BRANSJE, "NYA", "Teknologi")
        foer = _les(base, "SELECT * FROM ki_logg ORDER BY nr")
        assert any("NYA" in rad for rad in foer)

        assert fp.ta_i_bruk_oenskene(base, TORSDAG_24_09) == [LINJA]

        assert _les(base, "SELECT * FROM ki_logg ORDER BY nr") == foer
