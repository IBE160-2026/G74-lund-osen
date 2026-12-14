"""Story 8.34: en aksje som venter på henting, får en aksjeside, og tallene
teller bare det som er målt.

Spesifikasjonen er spec-8-34-aksjer-som-venter.md, etter gruppens svar 05.12
kl. 14:16 (aksjesiden og lenken), 05.12 kl. 15:10 (overskriften på oversikten)
og 06.12 kl. 18:00 («følger 18 nå, 14 etter neste henting»). Hver test lager
sin egen base under tmp_path (regel 22), og ingen test gjør nettkall (AD-8).
"""

import re
import shutil
from datetime import date, datetime
from pathlib import Path

import pytest

import app as app_modul
import ferdige_lister
import hovedindeks
import lagring_sqlite
import markedsoversikt
import valg
from conftest import uten_fra
from kursdata import Kursrad
from lagring_sqlite import aapne_base
from markedsoversikt import maalte_aksjer
from test_fetch_prices import OEYEBLIKK_22_09, kjoer_23
from test_valg import FASTE, med_boersen

ROT = Path(__file__).resolve().parent.parent
HJELPEN = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
TABELLENE = ("aksje", "kurs", "vurdering", "oenske", "min_liste")
# Merket i raden for en aksje som venter, og formen med to tall. Ordene alene
# står også i hjelpetekstene på siden.
INGEN_VENTER = '<span class="merke mangler">venter på henting</span>'
NAA_OG_ETTER = re.compile(r"\d+ nå, \d+ etter neste henting")


@pytest.fixture(autouse=True)
def faste_bransjer(monkeypatch):
    for kode, bransje in FASTE.items():
        monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransje)


@pytest.fixture
def base(tmp_path):
    return tmp_path / "db" / "ose.db"


@pytest.fixture
def klient(tmp_path, base, monkeypatch):
    """Den ekte versjonen med 15 aksjer i lista, en onsdag kl. 12."""
    kjoer_23(tmp_path / "raa", base, OEYEBLIKK_22_09)
    med_boersen(base)
    monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 9, 23, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


@pytest.fixture
def demoklient(tmp_path, monkeypatch):
    """Demoen, med demobasen under tmp_path (conftest flytter BASE_STI)."""
    import demo
    from lagring_sqlite import demo_sti

    mal = tmp_path / "demo.db"
    demo.lag_demobase(mal, skriv=lambda _: None)
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mal, sti)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _side(klient, sti: str = "/") -> str:
    svar = klient.get(sti)
    assert svar.status_code == 200, sti
    # Story 8.41 (gruppens svar 08.12 kl. 17:44): uten leddet fra i lenkene, som
    # tests/test_tilbake_lenken_8_41.py sjekker. Testene her ser på resten.
    return uten_fra(svar.data.decode("utf-8"))


def _foelg(klient, kode: str = "NYA", **ekstra) -> None:
    svar = klient.post("/folg", data={"kode": kode, "sektor": FASTE[kode], **ekstra})
    assert svar.status_code == 303 and "feil=" not in svar.headers["Location"], svar.headers["Location"]


def _foelg_i_demoen(klient) -> tuple[str, str]:
    """Følger den første aksjen på «Følg en aksje» i demoen. Gir koden og navnet.

    Story 8.35: demoen starter med 18 aksjer, som er taket, så en av de tre
    egne (Havrand Shipping) fjernes først, som brukeren må. Den står i lista
    til en henting, og demoen henter ikke."""
    if valg.FULL in _side(klient, "/folg"):
        svar = klient.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"], svar.headers["Location"]
    kode, navn = re.search(
        r'href="/folg\?kode=([A-Z0-9-]+)" aria-label="Følg ([^"]+)"', _side(klient, "/folg")
    ).groups()
    svar = klient.post("/folg", data={"kode": kode})
    assert svar.status_code == 303 and "feil=" not in svar.headers["Location"], svar.headers["Location"]
    return kode, navn


def _tellinger(base) -> dict[str, int]:
    t = aapne_base(base)
    try:
        return {tab: t.execute(f"SELECT count(*) FROM {tab}").fetchone()[0] for tab in TABELLENE}
    finally:
        t.close()


def _sql(base, setning: str, verdier: tuple | dict = ()) -> None:
    t = aapne_base(base)
    try:
        with t:
            t.execute(setning, verdier)
    finally:
        t.close()


def _raden(side: str, symbol: str) -> str:
    """Raden for aksjen i tabellen på oversikten eller i Min liste."""
    assert f'id="rad-{symbol}"' in side, symbol
    return side.split(f'id="rad-{symbol}"', 1)[1].split("</tr>", 1)[0]


def _egne(side: str) -> str:
    """Delen «Dine egne aksjer» på oversikten."""
    return side.split('id="dine-egne-aksjer"', 1)[1].split("</section>", 1)[0]


def _overskriften(side: str) -> tuple[int, int]:
    """N og M i «N av M aksjer skilte seg ut …»."""
    n, m = re.search(r'<h1 class="overskrift"><mark>(\d+) av (\d+) aksjer?</mark> skilte seg ut', side).groups()
    return int(n), int(m)


def _linja(side: str) -> str:
    """Linja under overskriften på oversikten."""
    return re.search(r'<p class="meta">([^<]+)</p>', side).group(1)


class TestSiden:
    """AK1, AK2, AK3 og AK9: siden for en aksje som venter."""

    def test_siden_svarer_200_med_navnet_bransjen_og_tiden(self, klient):
        """Ville feilet hvis /aksje/<symbol> ga 404 for en aksje som venter på
        hentingen (gruppens funn 05.12 kl. 13:56), eller siden manglet navnet,
        tickeren, bransjen, at aksjen venter, eller tiden for hentingen der
        kursene kommer (AK1)."""
        _foelg(klient)
        svar = klient.get("/aksje/NYA")
        assert svar.status_code == 200
        side = svar.data.decode("utf-8")
        assert '<h1 class="overskrift">Ny Aksje ASA</h1>' in side
        assert "<title>Ny Aksje ASA — OSE Signal</title>" in side
        merkene = side.split('<div class="merkene">', 1)[1].split("</div>", 1)[0]
        assert '<span class="merke">NYA</span>' in merkene and "Kraft</span>" in merkene
        assert '<p class="meta">Oslo Børs</p>' in side
        avsnittet = side.split('<p class="ingen-kurser">', 1)[1].split("</p>", 1)[0]
        tekst = " ".join(re.sub(r"<[^>]+>", "", avsnittet).split())
        assert tekst == (
            "Venter på henting: Ny Aksje ASA er ikke hentet ennå. Kursene kommer ved neste henting, "
            "tidligst i kveld etter kl. 22. Siden har derfor ingen kursgraf og ingen sjekker for Ny Aksje ASA."
        )

    def test_tiden_er_den_statusen_viser(self, klient, monkeypatch):
        """Ville feilet hvis siden sa «i kveld» en lørdag, når statusen i «Dine
        egne aksjer» sier neste børsdag (9.27), så de to tidene sprikte."""
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 9, 26, 12, 0).astimezone())
        _foelg(klient)
        assert "Venter på henting mandag etter kl. 22." in _egne(_side(klient))
        assert "Kursene kommer ved neste henting, tidligst mandag etter kl. 22." in _side(klient, "/aksje/NYA")

    def test_bransjen_er_den_faste_og_ellers_den_i_oensket(self, klient, base, monkeypatch):
        """Ville feilet hvis siden viste bransjen fra ønsket når aksjen har en
        fast bransje, som raden i «Dine egne aksjer» ikke gjør (8.22), eller
        sto uten bransje når aksjen ikke har en fast."""
        _foelg(klient)
        _sql(base, "UPDATE oenske SET sektor = 'Finans' WHERE symbol = 'NYA'")
        merkene = _side(klient, "/aksje/NYA").split('<div class="merkene">', 1)[1].split("</div>", 1)[0]
        assert "Kraft</span>" in merkene and "Finans" not in merkene
        monkeypatch.delitem(ferdige_lister.BRANSJE, "NYA")
        merkene = _side(klient, "/aksje/NYA").split('<div class="merkene">', 1)[1].split("</div>", 1)[0]
        assert "Finans</span>" in merkene and "Kraft" not in merkene

    def test_siden_har_ingen_graf_og_ingen_sjekker(self, klient):
        """Ville feilet hvis siden for en aksje som venter, hadde kursgrafen
        eller sjekkene, som ikke finnes før kursene er hentet (AK2). Siden for
        en aksje med kurser har begge, så kjennetegnene er de riktige."""
        _foelg(klient)
        med_kurser = _side(klient, "/aksje/DNB")
        venter = _side(klient, "/aksje/NYA")
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        for kjennetegn in ('<svg class="graf', 'class="sjekkort', 'aria-label="Trend"'):
            assert kjennetegn in med_kurser, kjennetegn
            assert kjennetegn not in venter, kjennetegn
        assert "ingen kursgraf og ingen sjekker" in venter and "ingen kursgraf og ingen sjekker" not in med_kurser

    def test_siden_sier_ikke_at_eodhd_ikke_ga_kurser(self, klient):
        """Ville feilet hvis siden brukte teksten for en aksje i lista uten
        kurser: ingen har spurt EODHD om en aksje som venter."""
        _foelg(klient)
        side = _side(klient, "/aksje/NYA")
        avsnittet = side.split('<p class="ingen-kurser">', 1)[1].split("</p>", 1)[0]
        assert "Ingen kurser ennå" not in avsnittet and "EODHD" not in avsnittet
        assert "er tatt inn i lista" not in avsnittet

    @pytest.mark.parametrize("symbol", ["FINNESIKKE", "NYB", "nyb", "NYA.OL"])
    def test_et_symbol_som_verken_er_i_lista_eller_venter_gir_404(self, klient, symbol):
        """Ville feilet hvis et ukjent symbol, eller en aksje på børslista som
        ingen har fulgt, fikk en side fordi en annen aksje venter (AK3)."""
        _foelg(klient)
        assert klient.get(f"/aksje/{symbol}").status_code == 404

    def test_smaa_bokstaver_gir_samme_side(self, klient):
        """Ville feilet hvis /aksje/nya ga 404 mens /aksje/NYA ga 200: ruten
        skriver symbolet med store bokstaver for aksjene i lista også."""
        _foelg(klient)
        assert klient.get("/aksje/nya").status_code == 200

    def test_etter_angre_gir_siden_404(self, klient):
        """Ville feilet hvis siden ble stående etter «Angre», for en aksje appen
        verken følger eller venter på (AK3)."""
        _foelg(klient)
        assert klient.get("/aksje/NYA").status_code == 200
        id_ = re.search(r'name="id" value="(\d+)"', _egne(_side(klient))).group(1)
        assert klient.post("/angre", data={"id": id_, "tilbake": "oversikten"}).status_code == 303
        assert klient.get("/aksje/NYA").status_code == 404

    @pytest.mark.parametrize(
        "setning",
        [
            "UPDATE oenske SET avvist = '2026-09-23: lista har 18 aksjer' WHERE symbol = 'NYA'",
            "UPDATE oenske SET tatt_i_bruk = '2026-09-23' WHERE symbol = 'NYA'",
        ],
    )
    def test_bare_et_oenske_om_aa_foelge_som_venter_gir_siden(self, klient, base, setning):
        """Ville feilet hvis et avvist ønske, eller et ønske som er tatt i
        bruk, ga en side for et symbol som ikke står i aksje (AK3)."""
        _foelg(klient)
        _sql(base, setning)
        assert klient.get("/aksje/NYA").status_code == 404

    def test_siden_skriver_ingenting(self, klient, base):
        """Ville feilet hvis det å åpne siden skrev i basen, for eksempel la
        aksjen i aksje før hentingen har tatt den inn (AK9, AD-3, AD-10)."""
        _foelg(klient)
        foer = _tellinger(base)
        assert klient.get("/aksje/NYA").status_code == 200
        assert _tellinger(base) == foer

    def test_siden_for_en_aksje_med_kurser_er_som_foer(self, klient):
        """Ville feilet hvis en aksje i lista med kurser fikk siden uten graf
        fordi en annen aksje venter."""
        _foelg(klient)
        side = _side(klient, "/aksje/DNB")
        assert "Venter på henting" not in side and '<svg class="graf' in side


class TestLenken:
    """AK4: navnet er en lenke overalt der en aksje som venter, står."""

    @pytest.mark.parametrize("sti", ["/", "/?vis=min", "/min-liste", "/min-liste?vis=alle"])
    def test_raden_i_tabellen_har_lenke_paa_navnet(self, klient, sti):
        """Ville feilet hvis navnet til en aksje som venter, sto uten lenke i
        tabellen på oversikten, på oversikten med «Min liste» eller i Min
        liste (gruppens funn 05.12 kl. 13:56)."""
        _foelg(klient)
        rad = _raden(_side(klient, sti), "NYA")
        assert '<a href="/aksje/NYA">Ny Aksje ASA</a>' in rad, sti
        # Raden sier fortsatt at aksjen venter, og har merket «Egen».
        assert '<span class="merke mangler">venter på henting</span>' in rad, sti
        assert '<span class="egenmerke">Egen</span>' in rad, sti

    def test_raden_i_dine_egne_aksjer_har_lenke_paa_navnet(self, klient):
        """Ville feilet hvis navnet sto uten lenke i «Dine egne aksjer», der
        brukeren havner rett etter «Følg» og rådet så navnet uten lenke."""
        _foelg(klient)
        egne = _egne(_side(klient))
        assert '<td class="selskap"><a href="/aksje/NYA">Ny Aksje ASA</a> <span class="egenmerke">Egen</span>' in egne
        assert "Venter på henting i kveld etter kl. 22." in egne

    def test_en_egen_aksje_i_lista_har_ogsaa_lenke_i_dine_egne_aksjer(self, klient, base):
        """Ville feilet hvis bare raden som venter, hadde lenke i «Dine egne
        aksjer», så tabellen hadde lenke på ett navn og ikke på de andre
        (spørsmål 4 i spesifikasjonen)."""
        _sql(
            base,
            "INSERT INTO oenske (handling, symbol, navn, sektor, laget, tatt_i_bruk) VALUES "
            "('folg', 'DNB', 'DNB', 'Finans', '2026-09-21T12:00:00+00:00', '2026-09-22')",
        )
        _foelg(klient)
        egne = _egne(_side(klient))
        assert len(re.findall(r'<td class="selskap"><a href="/aksje/(?:DNB|NYA)">', egne)) == 2, egne
        assert "Hentet. Står i tabellen over." in egne

    def test_foelg_en_aksje_lenker_navnet_naar_aksjen_alt_venter(self, klient):
        """Ville feilet hvis setningen på «Følg en aksje» om en aksje som alt
        venter, hadde navnet uten lenke."""
        _foelg(klient)
        side = _side(klient, "/folg?kode=NYA")
        assert 'Appen følger alt <a href="/aksje/NYA">Ny Aksje ASA</a>, eller den venter på hentingen.' in side

    @pytest.mark.parametrize("sti", ["/", "/min-liste", "/min-liste?vis=alle", "/folg?kode=NYA"])
    def test_hver_lenke_til_en_aksjeside_svarer_200(self, klient, sti):
        """Ville feilet hvis en side lenket til en aksjeside som gir 404, som
        før storyen ville skjedd med en lenke på en aksje som venter."""
        _foelg(klient)
        _foelg(klient, "NYB")
        symboler = set(re.findall(r'href="/aksje/([^"?#]+)', _side(klient, sti)))
        assert "NYA" in symboler, sti
        for symbol in sorted(symboler):
            assert klient.get(f"/aksje/{symbol}").status_code == 200, (sti, symbol)


def _forklaringen(side: str) -> str | None:
    """Linja som sier hvorfor tallene er ulike, eller None når den ikke står."""
    treff = re.search(r'<p class="meta tallforklaring">([^<]+)</p>', side)
    return treff.group(1) if treff else None


def _hovedindeksen(side: str) -> int:
    """M i «N av M gikk bedre enn indeksen»."""
    return int(re.search(r"<strong>\d+ av (\d+)</strong> gikk bedre enn indeksen", side).group(1))


def _uten_kurs_siste_dag(base, symbol: str) -> None:
    """Aksjen mister kursen for siste dag, så den er i lista uten å være målt."""
    _sql(base, "DELETE FROM kurs WHERE symbol = ? AND dato = (SELECT max(dato) FROM kurs)", (symbol,))


class TestOverskriften:
    """AK5 og AK6: overskriften teller aksjene som ble målt den dagen, som
    hovedindeksen, og en linje sier hvorfor tallene er ulike, bare når de er
    det (gruppens svar 05.12 kl. 15:10 og 06.12 kl. 22:52)."""

    def test_overskriften_teller_ikke_dem_som_venter(self, klient):
        """Ville feilet hvis «N av M aksjer skilte seg ut» talte aksjene som
        venter på hentingen, som ikke ble målt den dagen: med seks som ventet,
        sto det «6 av 24» mens bare 18 hadde et signal (gruppens funn 05.12
        kl. 15:03)."""
        foer = _overskriften(_side(klient))
        assert foer[1] == 15
        _foelg(klient)
        _foelg(klient, "NYB")
        side = _side(klient)
        assert _overskriften(side) == foer and _linja(side).endswith(" · 15 aksjer")

    def test_naar_alt_er_maalt_staar_ingen_forklaring(self, klient):
        """Ville feilet hvis linja som forklarer tallene, sto når appen følger
        like mange aksjer som ble målt, for eksempel «0 har ikke tall», eller
        overskriften og linja under endret seg (AK6)."""
        side = _side(klient)
        assert _overskriften(side)[1] == 15
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.fullmatch(r"Oslo Børs · [a-zæøå]+dag \d\d\.\d\d · 15 aksjer", _linja(side)), _linja(side)
        assert _forklaringen(side) is None
        # Story 8.38 (R4): omvisningen har velgeren .tallforklaring i data-steg.
        uten_steg = re.sub(r' data-steg="[^"]*"', "", side)
        assert "tallforklaring" not in uten_steg and "har ikke tall" not in side and INGEN_VENTER not in side

    def test_forklaringen_sier_hvor_mange_som_venter(self, klient):
        """Ville feilet hvis linja under ikke sa hvorfor overskriften teller
        færre enn appen følger, eller tok med en grunn med 0: her venter noen,
        og ingen mangler kurs."""
        _foelg(klient)
        assert _forklaringen(_side(klient)) == "Tabellen har 16 aksjer. 1 har ikke tall tirsdag: 1 venter på henting."
        _foelg(klient, "NYB")
        assert _forklaringen(_side(klient)) == "Tabellen har 17 aksjer. 2 har ikke tall tirsdag: 2 venter på henting."

    def test_en_aksje_i_lista_uten_kurs_for_dagen_telles_som_mangler_kurs(self, klient, base):
        """Ville feilet hvis en aksje i lista uten kurs for dagen ble talt som
        målt, så overskriften sa «av 15» med 14 målt, eller grunnen manglet i
        linja under (gruppens svar 06.12 kl. 22:52)."""
        _uten_kurs_siste_dag(base, "DNB")
        side = _side(klient)
        assert _overskriften(side)[1] == 14 and _linja(side).endswith(" · 14 aksjer")
        assert _forklaringen(side) == "Tabellen har 15 aksjer. 1 har ikke tall tirsdag: 1 mangler kurs."

    def test_begge_grunnene_staar_naar_begge_gjelder(self, klient, base):
        """Ville feilet hvis linja slo sammen grunnene, byttet dem om eller
        regnet summen feil: «2 har ikke tall: 1 venter på henting, 1 mangler
        kurs»."""
        _uten_kurs_siste_dag(base, "DNB")
        _foelg(klient)
        side = _side(klient)
        assert _overskriften(side)[1] == 14
        assert _forklaringen(side) == (
            "Tabellen har 16 aksjer. 2 har ikke tall tirsdag: 1 venter på henting, 1 mangler kurs."
        )
        # Tallet i linja er radene i tabellen, som «Alle» teller.
        assert '>Alle <span class="antall">16</span>' in side

    def test_et_oenske_om_aa_fjerne_endrer_ikke_overskriften(self, klient):
        """Ville feilet hvis en aksje som skal fjernes, falt ut av M eller ble
        talt som en som venter: den er i lista og ble målt."""
        foer = _side(klient)
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        side = _side(klient)
        assert _overskriften(side) == _overskriften(foer) and _linja(side) == _linja(foer)
        assert _forklaringen(side) is None

    def test_aksjene_staar_uten_tallet(self, klient):
        """Ville feilet hvis overskriften «Aksjene» over tabellen på oversikten
        fortsatt hadde antallet, som alt står på knappene ved siden av
        (gruppens svar 06.12 kl. 23:56), også med «Min liste» valgt."""
        _foelg(klient)
        for sti in ("/", "/?vis=min"):
            side = _side(klient, sti)
            topp = side.split('<div class="aksjetopp" id="aksjetoppen">', 1)[1].split("</nav>", 1)[0]
            assert '<h2 class="aksjetittel">Aksjene</h2>' in topp, sti
            assert not re.search(r"Aksjene\s*<span", side), sti
            # Gjennomgangen av 8.36 (TH3): tallene står bare på de to knappene.
            uten_knappene = re.sub(r'<a class="visknapp".*?</a>', "", topp, flags=re.DOTALL)
            assert 'class="antall"' not in uten_knappene and topp.count('class="antall"') == 2, sti

    def test_min_liste_har_ikke_tallet_ved_en_overskrift(self, klient):
        """Ville feilet hvis Min liste fikk overskriften «Aksjene» med
        antallet. Story 8.36: siden har overskriften over tabellen, som
        oversikten, uten tallet; tallene står på knappene."""
        _foelg(klient)
        for sti in ("/min-liste", "/min-liste?vis=alle"):
            side = _side(klient, sti)
            assert side.count('<h2 class="aksjetittel">Aksjene</h2>') == 1, sti
            assert not re.search(r"Aksjene\s*<span", side), sti
            # Gjennomgangen av 8.36 (TH3): tallene står bare på de to knappene.
            topp = side.split('<div class="aksjetopp" id="aksjetoppen">', 1)[1].split("</nav>", 1)[0]
            uten_knappene = re.sub(r'<a class="visknapp".*?</a>', "", topp, flags=re.DOTALL)
            assert 'class="antall"' not in uten_knappene and topp.count('class="antall"') == 2, sti

    def test_stilen_for_tallet_ved_aksjene_er_borte(self):
        """Ville feilet hvis stilarket hadde en regel for et tall som ikke
        lenger står i overskriften."""
        stil = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        assert "h2.aksjetittel {" in stil and "h2.aksjetittel .antall" not in stil

    def test_knappene_alle_og_min_liste_har_tallene(self, klient):
        """Ville feilet hvis «Alle» eller «Min liste» mistet antallet da
        overskriften «Aksjene» gjorde det, eller sluttet å telle radene i
        tabellen, også dem som venter: «Alle» er tallet linja under
        overskriften kaller «Tabellen har»."""
        _foelg(klient)
        _foelg(klient, "NYB")
        for sti in ("/", "/min-liste", "/min-liste?vis=alle"):
            side = _side(klient, sti)
            assert '>Alle <span class="antall">17</span></a>' in side, sti
            assert '>Min liste <span class="antall">2</span></a>' in side, sti
        side = _side(klient)
        assert len(re.findall(r'id="rad-', side)) == 17
        assert _forklaringen(side).startswith("Tabellen har 17 aksjer. ")

    def test_ble_vurdert_teller_aksjene_i_lista(self, klient, monkeypatch):
        """Ville feilet hvis «N av M aksjer ble vurdert.» talte dem som venter,
        så setningen sto også når alle aksjene i lista var vurdert. M er
        aksjene i lista, som etter beslutningen 14.10. Delingen i to og
        tellingen av de vurderte er byttet ut, så setningen står."""
        _foelg(klient)
        _foelg(klient, "NYB")
        monkeypatch.setattr(app_modul, "del_i_to", lambda rader: ([], list(rader)))
        monkeypatch.setattr(app_modul, "ingen_skilte_seg_ut", lambda rader: True)
        monkeypatch.setattr(app_modul, "antall_vurdert", lambda rader: 14)
        side = _side(klient)
        assert "14 av 15 aksjer ble vurdert." in side and "av 17 aksjer" not in side
        monkeypatch.setattr(app_modul, "antall_vurdert", lambda rader: 15)
        assert "aksjer ble vurdert." not in _side(klient)


def _naa_og_etter(side: str, start: str) -> tuple[int, int]:
    naa, etter = re.search(start + r" (\d+) nå, (\d+) etter neste henting", side).groups()
    return int(naa), int(etter)


class TestAppenFoelger:
    """AK7: «følger X nå, Y etter neste henting» når tallene er ulike."""

    def test_en_aksje_som_venter_gir_begge_tallene(self, klient):
        """Ville feilet hvis «Dine egne aksjer» sa «appen følger 16 av 18» med
        15 i lista og én som venter, så tallet ikke stemte med lista nå
        (gruppens svar 06.12 kl. 18:00)."""
        _foelg(klient)
        side = _side(klient)
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert '<p class="antall-egne">1 egen aksje · appen følger 15 nå, 16 etter neste henting</p>' in side
        assert "appen følger 16 av 18" not in side

    def test_aksjer_som_fjernes_gir_begge_tallene(self, klient):
        """Ville feilet hvis oversikten sa «appen følger 14 av 18» mens lista
        har 15 og Min liste viser 15 kort, som i funnet 06.12 kl. 13:35."""
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert '<p class="antall-egne">0 egne aksjer · appen følger 15 nå, 14 etter neste henting</p>' in _side(klient)
        flere = _side(klient, "/min-liste")
        assert (
            '<p class="antall-egne">Appen følger 15 nå, 14 etter neste henting. Da er 4 av 18 plasser ledige.</p>'
            in flere
        )
        assert len(re.findall(r'<a class="navn" href="/aksje/', flere)) == 15

    def test_samme_tall_paa_oversikten_og_i_min_liste(self, klient):
        """Ville feilet hvis «Dine egne aksjer» og «Følg flere aksjer» viste
        ulike tall for samme tilstand, eller bare den ene fikk den nye formen."""
        _foelg(klient)
        _foelg(klient, "NYB")
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        oversikten = _naa_og_etter(_side(klient), "appen følger")
        min_liste = _naa_og_etter(_side(klient, "/min-liste"), '<p class="antall-egne">Appen følger')
        assert oversikten == min_liste == (15, 16)

    def test_en_ledig_plass_staar_i_entall(self, klient):
        """Ville feilet hvis Min liste sa «1 av 18 plasser ledige»."""
        _foelg(klient)
        _foelg(klient, "NYB")
        assert (
            '<p class="antall-egne">Appen følger 15 nå, 17 etter neste henting. Da er 1 av 18 plasser ledig.</p>'
            in _side(klient, "/min-liste")
        )

    def test_full_etter_neste_henting_sier_taket(self, klient):
        """Ville feilet hvis Min liste sa «0 av 18 plasser ledige» i stedet
        for at lista er på taket etter neste henting."""
        for kode in ("NYA", "NYB", "NYC"):
            _foelg(klient, kode)
        assert '<p class="antall-egne">Appen følger 15 nå, 18 etter neste henting, som er taket.</p>' in _side(
            klient, "/min-liste"
        )
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert "3 egne aksjer · appen følger 15 nå, 18 etter neste henting</p>" in _side(klient)

    def test_like_tall_staar_som_foer(self, klient):
        """Ville feilet hvis den nye formen sto når lista nå og lista etter
        neste henting er like, uten ønsker eller etter et bytte."""
        vanlig_oversikt = "appen følger 15 av 18</p>"
        vanlig_min_liste = '<p class="antall-egne">Appen følger 15 av 18, 3 plasser ledige.</p>'
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert f'<p class="antall-egne">0 egne aksjer · {vanlig_oversikt}' in _side(klient)
        assert vanlig_min_liste in _side(klient, "/min-liste")
        _foelg(klient, "NYA", bytt="DNB")
        side = _side(klient)
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert f"1 egen aksje · {vanlig_oversikt}" in side and not NAA_OG_ETTER.search(side)
        flere = _side(klient, "/min-liste")
        assert vanlig_min_liste in flere and not NAA_OG_ETTER.search(flere)

    def test_steg_3_sier_lista_naa(self, klient):
        """Før 14.12: ville feilet hvis «Start med dagens N» i steg 3 sa lista
        etter neste henting. Gruppens svar 14.12 kl. 15:10 tok bort steg 3 og
        setningen; ville nå feilet hvis «dagens 14» eller «dagens 15» sto igjen
        under «Følg flere aksjer», der streken viser lista etter neste henting."""
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        side = _side(klient, "/min-liste")
        assert "Start med dagens" not in side
        assert "Følg en aksje til, bytt ut en, eller start fra en ferdig liste." in side

    def test_streken_med_plassene_foelger_lista_etter_neste_henting(self, klient):
        """Ville feilet hvis streken med én rute per plass sluttet å vise
        plassene taket regnes av: lista etter neste henting."""
        _foelg(klient)
        streken = _side(klient, "/min-liste").split('class="plassstrek"', 1)[1].split("</span></span>", 1)[0]
        assert streken.count('class="brukt"') == 16 and streken.count('class="ledig"') == 2


class TestDemoen:
    """AK8: demoen."""

    def test_siden_svarer_200_og_sier_at_demoen_ikke_henter(self, demoklient):
        """Ville feilet hvis adressen ga «Not Found» i demoen etter «Følg», som
        rådet så, eller siden lovet kurser demoen aldri henter."""
        kode, navn = _foelg_i_demoen(demoklient)
        svar = demoklient.get(f"/aksje/{kode}")
        assert svar.status_code == 200
        side = svar.data.decode("utf-8")
        assert f'<h1 class="overskrift">{navn}</h1>' in side and '<p class="meta">Demo Børs</p>' in side
        avsnittet = side.split('<p class="ingen-kurser">', 1)[1].split("</p>", 1)[0]
        tekst = " ".join(re.sub(r"<[^>]+>", "", avsnittet).split())
        assert tekst == (
            f"Venter på henting: {navn} er ikke hentet ennå. Demoen henter ingenting, så aksjen blir stående som "
            "«Venter på henting». I den ekte versjonen hentes aksjen ved neste henting etter kl. 22. "
            f"Siden har derfor ingen kursgraf og ingen sjekker for {navn}."
        )
        assert "Kursene kommer ved neste henting" not in side
        assert '<svg class="graf' not in side and 'class="sjekkort' not in side

    def test_hver_lenke_paa_siden_svarer_i_demoen(self, demoklient):
        """Ville feilet hvis siden for en aksje som venter, lenket til noe som
        gir 404, som investorsiden i demoen, som bare finnes for de 15
        oppdiktede selskapene i lista."""
        kode, _ = _foelg_i_demoen(demoklient)
        side = _side(demoklient, f"/aksje/{kode}")
        assert "/investorside/" not in side
        lenker = {sti.split("#", 1)[0] for sti in re.findall(r'href="(/[^"]*)"', side)}
        assert "/" in lenker
        for sti in sorted(lenker):
            assert demoklient.get(sti.replace("&amp;", "&")).status_code == 200, sti
        # En aksje i lista uten kurser har boblen som før.
        assert "/investorside/MTFJ" in _side(demoklient, "/aksje/MTFJ")

    def test_navnet_har_lenke_i_demoen(self, demoklient):
        """Ville feilet hvis navnet sto uten lenke i demoen etter «Følg»."""
        kode, navn = _foelg_i_demoen(demoklient)
        lenken = f'<a href="/aksje/{kode}">{navn}</a>'
        for sti in ("/", "/?vis=min", "/min-liste"):
            assert lenken in _raden(_side(demoklient, sti), kode), sti
        assert lenken in _egne(_side(demoklient))

    def test_et_ukjent_symbol_gir_404_i_demoen(self, demoklient):
        """Ville feilet hvis demoen ga en side for et symbol som verken er i
        lista eller venter."""
        kode, _ = _foelg_i_demoen(demoklient)
        assert demoklient.get("/aksje/FINNESIKKE").status_code == 404
        # Story 8.35: lista er full igjen etter «Følg», så «Følg en aksje»
        # lister ingen. En annen på «Demo Børs» som verken følges eller venter.
        import demo

        opptatt = {kode, *(a.symbol for a in demo.EGNE_I_DEMOEN)}
        andre = next(s for s, _ in demo.DEMOBOERSEN if s not in opptatt)
        assert andre != kode and demoklient.get(f"/aksje/{andre}").status_code == 404

    def test_overskriften_i_demoen_har_samme_tall_som_hovedindeksen(self, demoklient):
        """Ville feilet hvis overskriften i demoen og hovedindeksen hadde
        ulike nevnere (gruppens svar 06.12 kl. 22:52). Story 8.35 (gruppens
        svar 07.12 kl. 01:12): demoen starter med 18 aksjer, alle med kurs,
        så tallene er like og forklaringslinja ikke står der fra start. Til
        8.35 sto «Tabellen har 15 aksjer. 1 har ikke tall fredag: 1 mangler
        kurs.»."""
        side = _side(demoklient)
        assert _overskriften(side)[1] == _hovedindeksen(side) == 18
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert _linja(side) == "Demo Børs · fredag 09.10 · 18 aksjer"
        assert _forklaringen(side) is None
        assert len(re.findall(r'id="rad-', side)) == 18

    def test_uten_oensker_er_resten_av_demoen_som_foer(self, demoklient):
        """Ville feilet hvis «Dine egne aksjer» eller Min liste i demoen
        viste to tall uten et ønske som venter. Story 8.35: demoen starter
        med de 15 og tre egne, 18 av 18."""
        side = _side(demoklient)
        assert INGEN_VENTER not in side and not NAA_OG_ETTER.search(side)
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert '<p class="antall-egne">3 egne aksjer · appen følger 18 av 18</p>' in side
        flere = _side(demoklient, "/min-liste")
        assert '<p class="antall-egne">Appen følger 18 av 18, som er taket.</p>' in flere
        # Gruppens svar 14.12 kl. 15:10: «Start med dagens 18» i steg 3 er borte;
        # en full liste har setningen om å bytte.
        assert "Start med dagens" not in flere
        assert "Bytt ut en aksje for å følge en annen. Byttet skjer ved neste henting." in flere

    def test_tallene_i_demoen_etter_foelg(self, demoklient):
        """Ville feilet hvis demoen talte aksjen som venter, i overskriften.
        Story 8.35: lista er full fra start, så en egen fjernes først
        (_foelg_i_demoen). Da er lista 18 nå og 18 etter neste henting, og
        forklaringslinja kommer med aksjen som venter."""
        foer = _side(demoklient)
        _foelg_i_demoen(demoklient)
        side = _side(demoklient)
        assert _overskriften(side) == _overskriften(foer)
        assert _overskriften(side)[1] == _hovedindeksen(side) == 18
        assert _forklaringen(side) == "Tabellen har 19 aksjer. 1 har ikke tall fredag: 1 venter på henting."
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert "3 egne aksjer · appen følger 18 av 18</p>" in side
        assert "Demoen henter ingenting" in _egne(side)


def _merk(klient, symbol: str) -> None:
    svar = klient.post("/min-liste/merk", data={"symbol": symbol, "til": "merk", "tilbake": "/min-liste"})
    assert svar.status_code in (302, 303), symbol


def _henger_etter(base, symbol: str) -> None:
    """Aksjen henger én dag etter de andre: kursen for siste dag er borte, og
    vurderingen den hadde, står for dagen før. Raden i tabellen får da
    styrken fra aksjens egen siste dag, som er over terskelen i testbasen."""
    t = aapne_base(base)
    try:
        siste, foer = [
            d
            for (d,) in t.execute(
                "SELECT DISTINCT dato FROM kurs WHERE symbol = ? ORDER BY dato DESC LIMIT 2", (symbol,)
            )
        ]
        kolonner = [rad[1] for rad in t.execute("PRAGMA table_info(vurdering)")]
        verdier = ", ".join("?" if k == "dato" else k for k in kolonner)
        with t:
            t.execute(
                f"INSERT OR REPLACE INTO vurdering ({', '.join(kolonner)}) "
                f"SELECT {verdier} FROM vurdering WHERE symbol = ? AND dato = ?",
                (foer, symbol, siste),
            )
            t.execute("DELETE FROM kurs WHERE symbol = ? AND dato = ?", (symbol, siste))
    finally:
        t.close()


def _symbolene(base) -> list[str]:
    t = aapne_base(base)
    try:
        return [s for (s,) in t.execute("SELECT symbol FROM aksje WHERE ut IS NULL ORDER BY rowid")]
    finally:
        t.close()


class TestTellerOgNevner:
    """Gjennomgangen 07.12 (BL1 og GT1, høy, og TH1): telleren og nevneren i
    overskriften teller samme mengde, aksjene med kurs den nyeste dagen."""

    def test_en_aksje_som_henger_etter_telles_ikke_i_telleren(self, klient, base):
        """Ville feilet hvis N talte en aksje som skilte seg ut på sin egen
        siste dag, dagen før de andre, mens M bare talte dem med kurs den
        nyeste dagen: «15 av 14 aksjer skilte seg ut»."""
        assert _overskriften(_side(klient)) == (15, 15)
        _henger_etter(base, "DNB")
        side = _side(klient)
        # Raden står fortsatt i tabellen, under «Skilte seg ut».
        assert 'Skilte seg ut <span class="antall">15</span>' in side
        assert _overskriften(side) == (14, 14)
        assert "Hos disse 14 slo minst" in side

    def test_telleren_er_aldri_stoerre_enn_nevneren(self, klient, base):
        """Ville feilet hvis en henting som bare fikk én av aksjene, ga «15 av
        1 aksje skilte seg ut»."""
        for symbol in _symbolene(base):
            if symbol != "EQNR":
                _henger_etter(base, symbol)
        n, m = _overskriften(_side(klient))
        assert (n, m) == (1, 1)

    @pytest.mark.parametrize("sti", ["/min-liste", "/min-liste?vis=alle"])
    def test_min_liste_teller_ikke_en_merket_aksje_som_henger_etter(self, klient, base, sti):
        """Ville feilet hvis vakten på dagen i telleren i Min liste ble tatt
        bort: en merket aksje som skilte seg ut dagen før og ikke har kurs
        den nyeste dagen, ga «2 av 1 i Min liste»."""
        _merk(klient, "DNB")
        _merk(klient, "EQNR")
        _henger_etter(base, "DNB")
        assert "<mark>1 av 1 i Min liste</mark> skilte seg ut" in _side(klient, sti), sti


class TestKantene:
    """Gjennomgangen 07.12 (TH2): det som kunne endres uten at en test feilet."""

    def test_en_aksje_i_aksje_uten_kurser_som_foelges_paa_nytt_sier_at_den_venter(self, klient, base):
        """Ville feilet hvis siden for en aksje som står i aksje uten kurser
        og følges på nytt, sa «Ingen kurser ennå» med EODHD-forklaringen i
        stedet for at aksjen venter (venter_paa_henting i den andre grenen)."""
        _sql(
            base,
            "INSERT INTO aksje (symbol, ticker, navn, sektor, ut) VALUES ('NYA', 'NYA.OL', 'Ny Aksje ASA', 'Kraft', '2026-09-01')",
        )
        uten_oenske = _side(klient, "/aksje/NYA")
        assert "Venter på henting" not in uten_oenske and "ingen kursgraf og ingen sjekker" in uten_oenske
        _foelg(klient)
        avsnittet = _side(klient, "/aksje/NYA").split('<p class="ingen-kurser">', 1)[1].split("</p>", 1)[0]
        assert "<strong>Venter på henting</strong>" in avsnittet and "Kursene kommer ved neste henting" in avsnittet

    def test_notatpanelet_sier_at_aksjen_ikke_har_kurser(self, klient):
        """Ville feilet hvis panelet «Mine notater» på siden for en aksje som
        venter, bød fram et skjema for et notat som ikke kan lagres uten en
        kurs, eller valget blant de andre aksjene."""
        _foelg(klient)
        side = _side(klient, "/aksje/NYA")
        panelet = side.split('id="notatpanel-mal"', 1)[1].split("</template>", 1)[0]
        assert "Ny Aksje ASA har ingen kurser ennå, så et notat kan ikke skrives for den" in panelet
        assert 'action="/aksje/NYA/notat"' not in panelet and '<select id="notatpanel-aksje"' not in panelet

    def test_et_oenske_om_aa_fjerne_gir_ingen_side(self, klient, base):
        """Ville feilet hvis filteret på ønsker om å følge ble tatt bort, så
        et ønske om å fjerne et symbol som ikke står i aksje, ga en side."""
        _sql(base, "INSERT INTO oenske (handling, symbol, laget) VALUES ('fjern', 'NYB', '2026-09-23T10:00:00+00:00')")
        assert klient.get("/aksje/NYB").status_code == 404

    def test_kan_oenskene_ikke_leses_er_siden_som_foer(self, klient, monkeypatch):
        """Ville feilet hvis en feil ved lesingen av ønskene ga en feilside
        for alle aksjesidene, i stedet for 404 for et ukjent symbol og siden
        som før for en aksje i lista."""
        import sqlite3

        def feiler(self):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(valg.Valglager, "ventende", feiler)
        assert klient.get("/aksje/FINNESIKKE").status_code == 404
        assert klient.get("/aksje/DNB").status_code == 200

    def test_med_vis_dagen_staar_ingen_forklaring(self, klient, base):
        """Ville feilet hvis forklaringslinja sto med «Vis dagen», der «Appen
        følger» ikke gjelder dagen siden viser (spørsmål GT3)."""
        _foelg(klient)
        assert _forklaringen(_side(klient)) is not None
        t = aapne_base(base)
        try:
            dagen = t.execute("SELECT DISTINCT dato FROM kurs ORDER BY dato DESC LIMIT 1 OFFSET 1").fetchone()[0]
        finally:
            t.close()
        side = _side(klient, f"/?periode=velg&dag={dagen}")
        assert f'value="{dagen}"' in side and "periodebeskjed" not in side
        assert _forklaringen(side) is None and "tallforklaring" not in re.sub(r' data-steg="[^"]*"', "", side)

    def test_med_en_periode_er_overskriften_og_forklaringen_som_for_siste_boersdag(self, klient, base):
        """Ville feilet hvis overskriften eller forklaringslinja ble en annen
        med en periode valgt: perioden gjelder endringen, ikke hvem som ble
        målt siste børsdag."""
        _uten_kurs_siste_dag(base, "DNB")
        _foelg(klient)
        siste, uke = _side(klient), _side(klient, "/?periode=1-uke")
        assert _overskriften(uke) == _overskriften(siste)
        assert (
            _forklaringen(uke)
            == _forklaringen(siste)
            == ("Tabellen har 16 aksjer. 2 har ikke tall tirsdag: 1 venter på henting, 1 mangler kurs.")
        )


def _serie(*dager: date) -> list[Kursrad]:
    return [Kursrad(dato=dag, slutt=100.0, justert_slutt=100.0, volum=1000) for dag in dager]


class TestMaalteAksjer:
    """Tellingen og forklaringslinja står i én funksjon utenfor ruten og
    malen (markedsoversikt.maalte_aksjer), så andre sider kan si det samme."""

    TORSDAG, FREDAG = date(2026, 12, 3), date(2026, 12, 4)

    def test_alt_maalt_gir_ingen_forklaring(self):
        """Ville feilet hvis funksjonen ga en forklaring når alle aksjene har
        kurs for dagen og ingen venter."""
        m = maalte_aksjer([_serie(self.TORSDAG, self.FREDAG)] * 3, self.FREDAG)
        assert (m.maalt, m.foelger, m.venter, m.mangler_kurs, m.forklaring) == (3, 3, 0, 0, None)

    @pytest.mark.parametrize(
        "venter, uten_kurs, forklaring",
        [
            (6, 0, "Tabellen har 24 aksjer. 6 har ikke tall fredag: 6 venter på henting."),
            (0, 1, "Tabellen har 18 aksjer. 1 har ikke tall fredag: 1 mangler kurs."),
            (1, 1, "Tabellen har 19 aksjer. 2 har ikke tall fredag: 1 venter på henting, 1 mangler kurs."),
            (2, 3, "Tabellen har 20 aksjer. 5 har ikke tall fredag: 2 venter på henting, 3 mangler kurs."),
        ],
    )
    def test_forklaringen_har_bare_grunnene_som_gjelder(self, venter, uten_kurs, forklaring):
        """Ville feilet hvis en grunn med 0 sto i linja, summen var feil,
        eller ukedagen ikke var dagens."""
        serier = [_serie(self.TORSDAG, self.FREDAG)] * (18 - uten_kurs) + [_serie(self.TORSDAG)] * uten_kurs
        m = maalte_aksjer(serier, self.FREDAG, venter)
        assert m.maalt == 18 - uten_kurs and m.forklaring == forklaring

    def test_en_aksje_uten_kurser_og_en_med_eldre_kurs_er_ikke_maalt(self):
        """Ville feilet hvis en aksje uten en eneste kurs, eller med siste
        kurs dagen før, ble talt som målt."""
        m = maalte_aksjer([[], _serie(self.TORSDAG), _serie(self.FREDAG)], self.FREDAG)
        assert (m.maalt, m.mangler_kurs) == (1, 2)

    def test_samme_telling_som_hovedindeksen(self):
        """Ville feilet hvis overskriften og «x av N gikk bedre enn indeksen»
        talte hver for seg, så tallene kunne sprike."""
        serier = [_serie(self.TORSDAG, self.FREDAG), _serie(self.TORSDAG), []]
        sammenligning = hovedindeks.sammenlign(self.FREDAG, 0.5, [(str(i), serie) for i, serie in enumerate(serier)])
        assert sammenligning.med == maalte_aksjer(serier, self.FREDAG).maalt == 1
        assert hovedindeks.har_kurs is markedsoversikt.har_kurs

    def test_uten_dag_er_ingenting_maalt(self):
        """Ville feilet hvis en base uten kurser ga en feil i stedet for 0."""
        m = maalte_aksjer([[], []], None)
        assert (m.maalt, m.forklaring) == (0, None)


class TestOverskriftenIMinListe:
    """AK11 (gruppens ønske 07.12 kl. 00:50): overskriften i Min liste handler
    om Min liste, også med «Alle», og teller bare de merkede som ble målt."""

    @pytest.mark.parametrize("sti", ["/min-liste", "/min-liste?vis=alle"])
    def test_overskriften_handler_om_min_liste(self, klient, sti):
        """Ville feilet hvis overskriften med «Alle» talte alle aksjene («15 av
        15 skilte seg ut tirsdag, 2 av dem i Min liste»), eller uthevingen
        ikke sto på «N av M i Min liste»."""
        _merk(klient, "DNB")
        _merk(klient, "EQNR")
        side = _side(klient, sti)
        assert '<h1 class="overskrift"><mark>2 av 2 i Min liste</mark> skilte seg ut tirsdag</h1>' in side, sti
        assert "av dem i Min liste" not in side, sti

    @pytest.mark.parametrize("sti", ["/min-liste", "/min-liste?vis=alle"])
    def test_en_merket_aksje_som_venter_telles_ikke(self, klient, sti):
        """Ville feilet hvis en aksje med stjerne som venter på hentingen, ble
        talt i nevneren, så Min liste sa «2 av 3» med to målt. Knappen «Min
        liste» teller radene, også den som venter."""
        _merk(klient, "DNB")
        _merk(klient, "EQNR")
        _foelg(klient)
        side = _side(klient, sti)
        assert "<mark>2 av 2 i Min liste</mark> skilte seg ut tirsdag" in side, sti
        assert '>Min liste <span class="antall">3</span></a>' in side, sti

    @pytest.mark.parametrize("sti", ["/min-liste", "/min-liste?vis=alle"])
    def test_en_merket_aksje_uten_kurs_for_dagen_telles_ikke(self, klient, base, sti):
        """Ville feilet hvis en merket aksje uten kurs for dagen ble talt i
        nevneren eller blant dem som skilte seg ut, så tallet sprikte med
        oversikten, som bare teller de målte."""
        _merk(klient, "DNB")
        _merk(klient, "EQNR")
        _uten_kurs_siste_dag(base, "DNB")
        assert "<mark>1 av 1 i Min liste</mark> skilte seg ut" in _side(klient, sti), sti

    @pytest.mark.parametrize("sti", ["/min-liste", "/min-liste?vis=alle"])
    def test_uten_en_maalt_merket_aksje_staar_bare_min_liste(self, klient, sti):
        """Ville feilet hvis en tom Min liste, eller en med bare en aksje som
        venter, fikk «0 av 0 i Min liste», eller «Alle» falt tilbake til
        tallene for alle aksjene."""
        assert '<h1 class="overskrift">Min liste</h1>' in _side(klient, sti), sti
        _foelg(klient)
        side = _side(klient, sti)
        assert '<h1 class="overskrift">Min liste</h1>' in side and "i Min liste</mark>" not in side, sti

    def test_demoen_sier_det_samme_med_alle(self, demoklient):
        """Ville feilet hvis demoen med «Alle» sa «7 av 14 skilte seg ut
        fredag, 3 av dem i Min liste» i stedet for det Min liste sier."""
        venter = '<h1 class="overskrift"><mark>3 av 5 i Min liste</mark> skilte seg ut fredag</h1>'
        assert venter in _side(demoklient, "/min-liste") and venter in _side(demoklient, "/min-liste?vis=alle")


class TestFullListe:
    """Gruppens svar 07.12 kl. 01:25 og 01:35: teksten om full liste sier hvor
    en aksje fjernes, i begge versjonene, med tallet fra TAK."""

    TEKSTEN = (
        "Appen følger 18 aksjer, som er taket. Fjern en under «Dine egne aksjer», eller bytt ut en i Min liste, "
        "for å følge en annen."
    )

    def test_teksten_sier_hvor_en_aksje_fjernes(self):
        """Ville feilet hvis teksten om full liste ikke sa hvor en aksje kan
        fjernes, hadde tallet skrevet inn i stedet for fra TAK, eller ikke
        begynte som teksten ved «Angre», så de to leses ulikt."""
        assert valg.TAK == 18 and valg.FULL == self.TEKSTEN
        innledningen = f"Appen følger {valg.TAK} aksjer, som er taket. "
        assert valg.FULL.startswith(innledningen) and valg.FULL_ANGRE.startswith(innledningen)
        kilden = (ROT / "src" / "valg.py").read_text(encoding="utf-8")
        assert 'FULL = f"Appen følger {TAK} aksjer' in kilden

    def test_foelg_en_aksje_sier_at_lista_er_full(self, klient):
        """Ville feilet hvis «Følg en aksje» og «Dine egne aksjer» viste den
        gamle teksten når appen følger 18, eller avvisningen av en til sa noe
        annet enn siden."""
        for kode in ("NYA", "NYB", "NYC"):
            _foelg(klient, kode)
        assert f'<p class="full">{self.TEKSTEN}</p>' in _side(klient, "/folg")
        assert f'<p class="full">{self.TEKSTEN}</p>' in _egne(_side(klient))
        svar = klient.post("/folg", data={"kode": "NYD", "sektor": "Kraft"})
        assert svar.status_code == 303 and "feil=" in svar.headers["Location"]
        assert self.TEKSTEN in _side(klient, svar.headers["Location"])

    def test_demoen_sier_det_samme_naar_lista_er_full(self, demoklient):
        """Ville feilet hvis demoen hadde en annen tekst om full liste enn den
        ekte versjonen. Story 8.35: demoen starter med 18, så lista er full
        uten at noe følges først."""
        assert f'<p class="full">{self.TEKSTEN}</p>' in _side(demoklient, "/folg")


def _dagene(base) -> tuple[date, date]:
    """Tabellens siste dag og børsdagen før, fra kursene i testbasen."""
    t = aapne_base(base)
    try:
        siste, foer = [d for (d,) in t.execute("SELECT DISTINCT dato FROM kurs ORDER BY dato DESC LIMIT 2")]
    finally:
        t.close()
    return date.fromisoformat(siste), date.fromisoformat(foer)


def _linja_om_at_aksjen_venter(side: str) -> str | None:
    """Setningen øverst på den vanlige aksjesiden, eller None når den ikke står."""
    treff = re.search(r'<p class="tidligere-dag venter-linje" role="note">(.*?)</p>', side, re.S)
    return " ".join(re.sub(r"<[^>]+>", "", treff.group(1)).split()) if treff else None


class TestSvarene0712:
    """Gruppens svar 07.12 kl. 08:45 på funnene fra gjennomgangen: GT2, GT3,
    GT4 og GT5, og de lave AK5, BL2 og BL4."""

    def test_overskriften_linja_og_forklaringen_bruker_tabellens_siste_dag(self, klient, base):
        """Ville feilet hvis ukedagen i overskriften og datoen i linja under
        var den eldste dagen blant radene, mens tallene og forklaringslinja
        gjaldt den nyeste: «… av 14 aksjer skilte seg ut mandag», «Oslo Børs ·
        21.09 · 14 aksjer» og «1 har ikke tall tirsdag» (GT2). Aksjen som
        henger etter, telles som «mangler kurs»."""
        siste, _ = _dagene(base)
        assert siste.isoweekday() == 2
        _henger_etter(base, "DNB")
        side = _side(klient)
        assert "<mark>14 av 14 aksjer</mark> skilte seg ut tirsdag</h1>" in side
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert _linja(side) == f"Oslo Børs · tirsdag {siste:%d.%m} · 14 aksjer"
        assert _forklaringen(side).endswith(" 1 har ikke tall tirsdag: 1 mangler kurs.")

    @pytest.mark.parametrize("sti", ["/min-liste", "/min-liste?vis=alle"])
    def test_min_liste_sier_ogsaa_tabellens_siste_dag(self, klient, base, sti):
        """Ville feilet hvis overskriften i Min liste sa dagen til aksjen som
        henger etter, mens den teller de merkede med kurs den nyeste dagen."""
        _merk(klient, "DNB")
        _merk(klient, "EQNR")
        _henger_etter(base, "DNB")
        assert "<mark>1 av 1 i Min liste</mark> skilte seg ut tirsdag</h1>" in _side(klient, sti), sti

    @pytest.mark.parametrize(
        "setning, ventet",
        [
            # DNB var i lista dagen siden viser, og er tatt ut siden.
            ("UPDATE aksje SET ut = :siste WHERE symbol = 'DNB'", 15),
            # DNB kom inn i lista etter dagen siden viser.
            ("UPDATE aksje SET inn = :siste WHERE symbol = 'DNB'", 14),
        ],
    )
    def test_med_vis_dagen_teller_overskriften_og_hovedindeksen_samme_mengde(self, klient, base, setning, ventet):
        """Ville feilet hvis overskriften med «Vis dagen» talte aksjene i
        lista den dagen, og «gikk bedre enn indeksen» aksjene i lista i dag
        med kurs den dagen, så de to tallene sprikte når lista er endret
        siden (GT3). Begge teller aksjene tabellen viser: lista den dagen."""
        siste, dagen = _dagene(base)
        _sql(base, setning, {"siste": siste.isoformat()})
        side = _side(klient, f"/?periode=velg&dag={dagen.isoformat()}")
        assert f'value="{dagen.isoformat()}"' in side and "periodebeskjed" not in side
        assert len(re.findall(r'id="rad-', side)) == ventet
        assert _overskriften(side)[1] == _hovedindeksen(side) == ventet

    def test_siste_boersdag_teller_fortsatt_lista_i_dag(self, klient, base):
        """Ville feilet hvis rettingen for «Vis dagen» endret tellingen for
        siste børsdag: en aksje som er tatt ut, er ikke med i noen av tallene."""
        siste, _ = _dagene(base)
        _sql(base, "UPDATE aksje SET ut = :siste WHERE symbol = 'DNB'", {"siste": siste.isoformat()})
        side = _side(klient)
        assert _overskriften(side)[1] == _hovedindeksen(side) == 14

    def test_forklaringslinja_sier_tabellen_har(self, klient):
        """Ville feilet hvis forklaringslinja sa «Appen følger 16.» mens «Dine
        egne aksjer» på samme side sier «appen følger 15 nå, 16 etter neste
        henting» (GT4), eller tallet sto uten «aksjer», så «15. 1» kunne leses
        som «15.1» (BL2)."""
        _foelg(klient)
        side = _side(klient)
        assert _forklaringen(side) == "Tabellen har 16 aksjer. 1 har ikke tall tirsdag: 1 venter på henting."
        assert "Appen følger 16." not in side
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert "1 egen aksje · appen følger 15 nå, 16 etter neste henting</p>" in side

    def test_forklaringslinja_i_entall(self):
        """Ville feilet hvis linja sa «Tabellen har 1 aksjer.»."""
        m = maalte_aksjer([_serie(date(2026, 12, 3))], date(2026, 12, 4))
        assert m.forklaring == "Tabellen har 1 aksje. 1 har ikke tall fredag: 1 mangler kurs."

    def test_den_vanlige_aksjesiden_sier_at_aksjen_venter(self, klient, base):
        """Ville feilet hvis siden for en aksje som er tatt ut med kurser og
        følges på nytt, viste grafen for de gamle kursene uten å si at aksjen
        venter, mens raden i tabellen sier «venter på henting» (GT5). Uten
        ønsket, og for en aksje i lista, står ikke setningen."""
        siste, _ = _dagene(base)
        t = aapne_base(base)
        try:
            navn, sektor = t.execute("SELECT navn, sektor FROM aksje WHERE symbol = 'DNB'").fetchone()
        finally:
            t.close()
        _sql(base, "INSERT INTO boersliste (kode, navn) VALUES ('DNB', ?)", (navn,))
        assert _linja_om_at_aksjen_venter(_side(klient, "/aksje/DNB")) is None
        _sql(base, "UPDATE aksje SET ut = ? WHERE symbol = 'DNB'", (siste.isoformat(),))
        assert _linja_om_at_aksjen_venter(_side(klient, "/aksje/DNB")) is None
        svar = klient.post("/folg", data={"kode": "DNB", "sektor": sektor})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"], svar.headers["Location"]
        assert f'<a href="/aksje/DNB">{navn}</a>' in _raden(_side(klient), "DNB")
        side = _side(klient, "/aksje/DNB")
        assert _linja_om_at_aksjen_venter(side) == (
            # Story 8.38 (AK5): tre korte setninger.
            f"Venter på henting: {navn} følges på nytt. Kursene under er fra sist de ble hentet. "
            "Nye kommer ved neste henting, tidligst i kveld etter kl. 22."
        )
        assert side.index("venter-linje") < side.index('<div class="merkene">')
        assert '<svg class="graf' in side
        assert _linja_om_at_aksjen_venter(_side(klient, "/aksje/EQNR")) is None

    def test_den_vanlige_aksjesiden_i_demoen_sier_at_demoen_ikke_henter(self, demoklient):
        """Ville feilet hvis setningen i demoen lovet kurser demoen aldri
        henter."""
        from lagring_sqlite import demo_sti

        t = aapne_base(demo_sti())
        try:
            symbol, navn, sektor, siste = t.execute(
                "SELECT a.symbol, a.navn, a.sektor, max(k.dato) FROM aksje a JOIN kurs k ON k.symbol = a.symbol "
                "GROUP BY a.symbol ORDER BY a.rowid LIMIT 1"
            ).fetchone()
        finally:
            t.close()
        _sql(demo_sti(), "UPDATE aksje SET ut = ? WHERE symbol = ?", (siste, symbol))
        _sql(
            demo_sti(),
            "INSERT INTO oenske (handling, symbol, navn, sektor, laget) VALUES ('folg', ?, ?, ?, '2026-10-13T10:00:00+00:00')",
            (symbol, navn, sektor),
        )
        assert _linja_om_at_aksjen_venter(_side(demoklient, f"/aksje/{symbol}")) == (
            # Story 8.38 (AK5, spørsmål 25).
            f"Venter på henting: {navn} følges på nytt. Kursene under er fra sist de ble hentet. (Demoen henter ikke.)"
        )

    def test_teksten_om_full_liste_nevner_bytt_ut_i_min_liste(self, klient):
        """Ville feilet hvis teksten om full liste bare pekte på «Dine egne
        aksjer», der en bruker uten egne aksjer ikke har noen med «Fjern»
        (AK5): veien er da «Bytt ut» i kortene i Min liste, som finnes."""
        assert "Fjern en under «Dine egne aksjer», eller bytt ut en i Min liste, for å følge en annen." in valg.FULL
        assert ">Bytt ut</a>" in _side(klient, "/min-liste")

    def test_en_egen_staar_i_entall(self, klient):
        """Ville feilet hvis «Dine egne aksjer» sa «1 egne» (BL4), eller
        entallet også sto for 0 eller 2."""
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert '<p class="antall-egne">0 egne aksjer · ' in _side(klient)
        _foelg(klient)
        side = _side(klient)
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert '<p class="antall-egne">1 egen aksje · ' in side and "1 egne" not in side
        _foelg(klient, "NYB")
        # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
        assert '<p class="antall-egne">2 egne aksjer · ' in _side(klient)


def test_hjelpen_sier_hva_siden_viser_og_hvordan_tallene_staar():
    """Ville feilet hvis docs/hjelp.md fortsatt sa at en aksje som venter,
    står uten lenke til en aksjeside, eller ikke sa hvordan tallene står når
    lista nå og lista etter neste henting er ulike."""
    assert "uten lenke til en aksjeside" not in HJELPEN
    # Story 8.42 (spørsmål 15, gruppens svar 10.12 kl. 20:05): «1 egen aksje» og «3 egne aksjer».
    assert "«1 egen aksje · appen følger 15 nå, 16 etter neste henting»" in HJELPEN
    assert "venter på henting»" in HJELPEN and "Kursene kommer ved neste henting, tidligst" in HJELPEN
    assert f"«{valg.FULL}»" in HJELPEN
    assert "«Tabellen har 16 aksjer. 2 har ikke tall fredag: 1 venter på henting, 1 mangler kurs.»" in HJELPEN
    # Svarene 07.12 kl. 08:45: dagen i overskriften, «Vis dagen» og setningen
    # på den vanlige aksjesiden.
    assert "«Appen følger 16." not in HJELPEN and "1 egne" not in HJELPEN
    assert "tabellens siste dag" in HJELPEN and "følges på nytt, og siden viser kursene som ble hentet sist" in HJELPEN
