"""Story 8.33: «Angre» ved hver aksje som står som «Fjernes ved hentingen».

Spesifikasjonen er spec-8-33-angre-ved-hver-som-fjernes.md, etter gruppens svar
05.12 kl. 15:40 (U144 i docs/ux-logg.md): også en aksje som ikke er egen, kan
angres der den står som «Fjernes», i kortene per bransje i Min liste. Hver test
lager sin egen base under tmp_path (regel 22), og ingen test gjør nettkall
(AD-8).
"""

import re
import shutil
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pytest

import app as app_modul
import ferdige_lister
import lagring_sqlite
import valg
from conftest import uten_fra
from lagring_sqlite import aapne_base
from test_fetch_prices import OEYEBLIKK_22_09, kjoer_23
from test_valg import BOERSEN, FASTE, med_boersen

ROT = Path(__file__).resolve().parent.parent
STIL = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
HJELPEN = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
SKJEMA = re.compile(
    r'<form method="post" action="/angre"><input type="hidden" name="id" value="(\d+)">'
    r'<input type="hidden" name="tilbake" value="([a-z_]+)">'
    r'<button type="submit" class="knapp liten" aria-label="([^"]+)">Angre</button></form>'
)
# Skjemaet i «Dine egne aksjer» på oversikten, slik det sto før storyen.
SKJEMA_PAA_OVERSIKTEN = (
    '<form method="post" action="/angre"><input type="hidden" name="id" value="{id}">'
    '<input type="hidden" name="tilbake" value="oversikten">'
    '<button type="submit" class="knapp liten">Angre</button></form>'
)


@pytest.fixture(autouse=True)
def faste_bransjer(monkeypatch):
    for kode, bransje in FASTE.items():
        monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransje)


@pytest.fixture
def base(tmp_path):
    return tmp_path / "db" / "ose.db"


@pytest.fixture
def klient(tmp_path, base, monkeypatch):
    kjoer_23(tmp_path / "raa", base, OEYEBLIKK_22_09)
    med_boersen(base)
    monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 9, 23, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _side(klient, sti: str = "/min-liste") -> str:
    svar = klient.get(sti)
    assert svar.status_code == 200, sti
    # Story 8.41 (gruppens svar 08.12 kl. 17:44): uten leddet fra i lenkene, som
    # tests/test_tilbake_lenken_8_41.py sjekker. Testene her ser på resten.
    return uten_fra(svar.data.decode("utf-8"))


def _kortene(side: str) -> dict[str, str]:
    """Raden for hver aksje i kortene per bransje i Min liste, etter symbol."""
    delen = side.split('id="folg-flere"', 1)[1]
    rader = re.findall(r'<ul class="bytt-lista">(.*?)</ul>', delen, flags=re.S)
    ut = {}
    for rad in re.findall(r"<li>(.*?)</li>", "".join(rader), flags=re.S):
        ut[re.search(r'href="/aksje/([^"]+)"', rad).group(1)] = rad
    return ut


def _navn(rad: str) -> str:
    return re.search(r'<a class="navn" href="/aksje/[^"]+">([^<]+)</a>', rad).group(1)


def _ventende(base) -> dict[str, int]:
    """Ønskene om å fjerne som venter, {symbol: id}, lest rett fra basen."""
    t = aapne_base(base)
    try:
        return {
            symbol: id_
            for id_, symbol in t.execute(
                "SELECT id, symbol FROM oenske WHERE handling = 'fjern' AND tatt_i_bruk IS NULL AND avvist IS NULL"
            )
        }
    finally:
        t.close()


def _tellinger(base) -> list[int]:
    t = aapne_base(base)
    try:
        return [t.execute(f"SELECT count(*) FROM {tab}").fetchone()[0] for tab in ("aksje", "kurs", "vurdering")]
    finally:
        t.close()


def _gjoer_egen(base, symbol: str) -> None:
    """En aksje i lista blir egen: et ønske om å følge som er tatt i bruk,
    som i tests/test_statusene_9_27.py."""
    t = aapne_base(base)
    try:
        with t:
            t.execute(
                "INSERT INTO oenske (handling, symbol, navn, sektor, laget, tatt_i_bruk) VALUES "
                "('folg', ?, 'Equinor', 'Energi', '2026-09-21T12:00:00+00:00', '2026-09-22')",
                (symbol,),
            )
    finally:
        t.close()


class TestKnappen:
    """AK1, AK3 og AK5: hvem som har knappen i kortene i Min liste."""

    def test_en_aksje_som_ikke_er_egen_har_angre(self, klient, base):
        """Ville feilet hvis en aksje som ikke er egen og står som «Fjernes
        ved hentingen», ikke hadde «Angre» med id-en til ønsket sitt, eller
        knappen ikke var en liten knapp som sier hvilken aksje (AK1)."""
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        rad = _kortene(_side(klient))["DNB"]
        assert '<span class="egenmerke">Egen</span>' not in rad
        assert '<span class="status">Fjernes ved hentingen i kveld etter kl. 22.</span>' in rad
        skjemaene = SKJEMA.findall(rad)
        assert len(skjemaene) == 1, rad
        id_, tilbake, etikett = skjemaene[0]
        assert int(id_) == _ventende(base)["DNB"]
        assert tilbake == "folg_flere"
        assert etikett == f"Angre at {_navn(rad)} fjernes"
        # Navnet på knappen begynner med det synlige ordet (WCAG 2.5.3).
        assert etikett.startswith("Angre")
        # Statusen står før knappen, og «Bytt ut» står ikke ved en aksje som fjernes.
        assert rad.index("Fjernes ved hentingen") < rad.index('action="/angre"')
        assert "Bytt ut" not in rad

    def test_en_aksje_som_ikke_fjernes_har_ikke_knappen(self, klient):
        """Ville feilet hvis en aksje som ikke fjernes, fikk «Angre», eller
        mistet «Bytt ut» (AK3)."""
        side = _side(klient)
        assert 'action="/angre"' not in side
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        kortene = _kortene(_side(klient))
        assert len(kortene) == 15
        for symbol, rad in kortene.items():
            if symbol == "DNB":
                continue
            assert 'action="/angre"' not in rad and "Fjernes ved hentingen" not in rad, symbol
            assert f'href="/folg?bytt={symbol}" aria-label="Bytt ut {_navn(rad)}">Bytt ut</a>' in rad, symbol

    def test_hver_aksje_som_fjernes_har_sin_egen_knapp(self, klient, base):
        """Ville feilet hvis bare én av flere aksjer som fjernes, fikk
        knappen, eller to knapper pekte på samme ønske (AK3)."""
        for symbol in ("DNB", "EQNR", "TEL"):
            assert klient.post("/fjern", data={"symbol": symbol}).status_code == 303
        ventende = _ventende(base)
        assert set(ventende) == {"DNB", "EQNR", "TEL"}
        kortene = _kortene(_side(klient))
        fra_siden = {symbol: int(SKJEMA.search(rad).group(1)) for symbol, rad in kortene.items() if SKJEMA.search(rad)}
        assert fra_siden == ventende
        assert len(set(fra_siden.values())) == 3

    def test_en_egen_aksje_har_knappen_i_kortet_og_raden_paa_oversikten_er_som_foer(self, klient, base):
        """Ville feilet hvis en egen aksje som fjernes, manglet knappen i
        kortet i Min liste, eller skjemaet i «Dine egne aksjer» på oversikten
        ble endret (AK5)."""
        _gjoer_egen(base, "EQNR")
        assert klient.post("/fjern", data={"symbol": "EQNR"}).status_code == 303
        id_ = _ventende(base)["EQNR"]
        rad = _kortene(_side(klient))["EQNR"]
        assert '<span class="egenmerke">Egen</span>' in rad
        assert SKJEMA.search(rad).group(1, 2) == (str(id_), "folg_flere")
        egne = _side(klient, "/").split('id="dine-egne-aksjer"', 1)[1].split("</section>", 1)[0]
        assert egne.count('action="/angre"') == 1
        assert SKJEMA_PAA_OVERSIKTEN.format(id=id_) in egne
        assert "aria-label" not in egne.split('<tr class="egen-rad">', 1)[1].split("</tr>", 1)[0]

    def test_aksjen_som_venter_paa_henting_er_som_foer(self, klient, base):
        """Ville feilet hvis raden for en aksje som venter på henting, i
        «Dine egne aksjer», fikk et annet skjema enn før (AK5)."""
        assert klient.post("/folg", data={"kode": "NYA", "sektor": "Kraft"}).status_code == 303
        t = aapne_base(base)
        try:
            (id_,) = t.execute("SELECT id FROM oenske WHERE symbol = 'NYA'").fetchone()
        finally:
            t.close()
        egne = _side(klient, "/").split('id="dine-egne-aksjer"', 1)[1].split("</section>", 1)[0]
        assert SKJEMA_PAA_OVERSIKTEN.format(id=id_) in egne
        # En aksje som venter, er ikke i lista, så den har ingen rad i kortene.
        assert "NYA" not in _kortene(_side(klient))


class TestTrykket:
    """AK2, AK4 og AK6: hva trykket gjør."""

    def test_trykket_fjerner_oensket_og_aksjen_staar_som_foer(self, klient, base):
        """Ville feilet hvis trykket på knappen i kortet ikke slettet ønsket,
        skrev i aksje, kurs eller vurdering, eller sendte brukeren et annet
        sted enn kortene i Min liste (AK2)."""
        foer_siden = _kortene(_side(klient))["DNB"]
        foer = _tellinger(base)
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        id_, tilbake, _ = SKJEMA.search(_kortene(_side(klient))["DNB"]).groups()
        svar = klient.post("/angre", data={"id": id_, "tilbake": tilbake})
        assert svar.status_code == 303
        assert svar.headers["Location"] == "/min-liste#folg-flere"
        assert _ventende(base) == {}
        assert _tellinger(base) == foer
        side = _side(klient)
        assert _kortene(side)["DNB"] == foer_siden
        assert 'action="/angre"' not in side and "Fjernes ved hentingen" not in side

    def test_stedet_brukeren_kommer_tilbake_til_finnes(self, klient):
        """Ville feilet hvis `tilbake` fra kortene pekte på en id som ikke
        står på siden, eller de to stedene fra før ble endret (AK2)."""
        assert app_modul.VALG_TILBAKE["folg_flere"] == "/min-liste#folg-flere"
        assert app_modul.VALG_TILBAKE["oversikten"] == "/#dine-egne-aksjer"
        assert app_modul.VALG_TILBAKE["min_liste"] == "/min-liste#din-egen-liste"
        assert _side(klient).count('id="folg-flere"') == 1

    def test_et_ukjent_sted_gaar_til_oversikten_som_foer(self, klient, base):
        """Ville feilet hvis `tilbake` kunne sende brukeren til en adresse
        som ikke står i VALG_TILBAKE (AK2)."""
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        svar = klient.post("/angre", data={"id": _ventende(base)["DNB"], "tilbake": "https://annen.no"})
        assert svar.status_code == 303 and svar.headers["Location"] == "/#dine-egne-aksjer"

    def test_avvisningen_ved_taket_vises(self, klient, base):
        """Ville feilet hvis knappen i kortet kunne gi 19 aksjer, eller
        avvisningen ved taket ikke ble vist med teksten i FULL_ANGRE (AK4)."""
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        for kode, _ in BOERSEN:
            assert klient.post("/folg", data={"kode": kode, "sektor": FASTE[kode]}).status_code == 303
        rad = _kortene(_side(klient))["DNB"]
        id_, tilbake, _ = SKJEMA.search(rad).groups()
        svar = klient.post("/angre", data={"id": id_, "tilbake": tilbake})
        assert svar.status_code == 303
        adresse = urlsplit(svar.headers["Location"])
        assert adresse.path == "/folg" and parse_qs(adresse.query)["feil"] == [valg.FULL_ANGRE]
        assert f'<p class="feil" role="alert">{valg.FULL_ANGRE}</p>' in _side(klient, svar.headers["Location"])
        # Ønsket står, og knappen står fortsatt i kortet.
        assert _ventende(base) == {"DNB": int(id_)}
        assert SKJEMA.search(_kortene(_side(klient))["DNB"]).group(1) == id_

    def test_et_bytte_angres_helt_fra_kortet(self, klient, base):
        """Ville feilet hvis knappen ved aksjen som byttes ut, bare angret
        den ene halvdelen av byttet (AK6)."""
        assert klient.post("/folg", data={"kode": "NYA", "sektor": "Kraft", "bytt": "DNB"}).status_code == 303
        id_, tilbake, _ = SKJEMA.search(_kortene(_side(klient))["DNB"]).groups()
        assert klient.post("/angre", data={"id": id_, "tilbake": tilbake}).status_code == 303
        t = aapne_base(base)
        try:
            assert t.execute("SELECT count(*) FROM oenske").fetchone()[0] == 0
        finally:
            t.close()

    def test_en_annen_side_kan_ikke_angre(self, klient, base):
        """Ville feilet hvis en annen side kunne trykke knappen i kortet."""
        assert klient.post("/fjern", data={"symbol": "DNB"}).status_code == 303
        id_ = _ventende(base)["DNB"]
        svar = klient.post("/angre", data={"id": id_, "tilbake": "folg_flere"}, headers={"Origin": "https://annen.no"})
        assert svar.status_code == 403 and _ventende(base) == {"DNB": id_}

    def test_fjern_med_stedet_fra_kortene_gaar_til_den_faste_adressen(self, klient):
        """Ville feilet hvis /fjern, som slår opp i samme VALG_TILBAKE, sendte
        brukeren til noe annet enn den faste adressen for kortene, eller til
        en adresse utenfra (gjennomgangen, GT5)."""
        svar = klient.post("/fjern", data={"symbol": "DNB", "tilbake": "folg_flere"})
        assert svar.status_code == 303 and svar.headers["Location"] == "/min-liste#folg-flere"
        svar = klient.post("/fjern", data={"symbol": "EQNR", "tilbake": "//annen.no/min-liste#folg-flere"})
        assert svar.status_code == 303 and svar.headers["Location"] == "/#dine-egne-aksjer"

    def test_etter_en_ferdig_liste_stopper_angre_ved_taket(self, klient, base):
        """Ville feilet hvis veien i bestillingen oppførte seg annerledes enn
        nå (gjennomgangen, GT1 og TH2). Etter gruppens svar 05.12 kl. 21:55 sier
        avvisningen at en som venter, kan angres; taket er som før, til «Angre
        alle» kommer i en egen story. Etter en ferdig liste har ingen
        ønsker par, så taket sjekkes for hvert «Angre». Med 15 i lista, fire
        som fjernes og fire nye som venter, kan tre angres fra kortene. Det
        fjerde sendes til «Følg en aksje» med FULL_ANGRE, og går først når en
        av de nye er angret på oversikten, der de har knappen."""
        t = aapne_base(base)
        try:
            lista = [s for (s,) in t.execute("SELECT symbol FROM aksje WHERE ut IS NULL ORDER BY rowid")]
            assert len(lista) == 15
            ut, blir = lista[:4], lista[4:]
            valg.Valglager(t, lambda: datetime(2026, 9, 23, 12, 0).astimezone()).bruk_liste(
                [(s, "Kraft") for s in blir] + [(kode, FASTE[kode]) for kode, _ in BOERSEN]
            )
            assert t.execute("SELECT count(*) FROM oenske WHERE par IS NOT NULL").fetchone()[0] == 0
        finally:
            t.close()
        assert set(_ventende(base)) == set(ut)
        assert "appen følger 15 av 18" in _side(klient, "/")
        # De tre første går, og brukeren kommer tilbake til kortene.
        for symbol in ut[:3]:
            id_, tilbake, _ = SKJEMA.search(_kortene(_side(klient))[symbol]).groups()
            svar = klient.post("/angre", data={"id": id_, "tilbake": tilbake})
            assert svar.status_code == 303 and svar.headers["Location"] == "/min-liste#folg-flere", symbol
        # Story 8.34: 15 i lista, én som fjernes og fire som venter.
        assert "appen følger 15 nå, 18 etter neste henting" in _side(klient, "/")
        # Det fjerde avvises: brukeren havner på «Følg en aksje» med teksten.
        id_, tilbake, _ = SKJEMA.search(_kortene(_side(klient))[ut[3]]).groups()
        svar = klient.post("/angre", data={"id": id_, "tilbake": tilbake})
        assert urlsplit(svar.headers["Location"]).path == "/folg"
        assert f'<p class="feil" role="alert">{valg.FULL_ANGRE}</p>' in _side(klient, svar.headers["Location"])
        assert _ventende(base) == {ut[3]: int(id_)}
        # De nye som venter, står ikke i kortene. De har knappen på oversikten.
        kortene = _kortene(_side(klient))
        assert not any(kode in kortene for kode, _ in BOERSEN)
        egne = _side(klient, "/").split('id="dine-egne-aksjer"', 1)[1].split("</section>", 1)[0]
        ventende_nye = re.findall(
            r'name="id" value="(\d+)"><input type="hidden" name="tilbake" value="oversikten">', egne
        )
        assert len(ventende_nye) == 4
        assert klient.post("/angre", data={"id": ventende_nye[0], "tilbake": "oversikten"}).status_code == 303
        # Nå går det fjerde.
        svar = klient.post("/angre", data={"id": id_, "tilbake": tilbake})
        assert svar.headers["Location"] == "/min-liste#folg-flere" and _ventende(base) == {}


def test_demoen_virker_likt(tmp_path, monkeypatch):
    """Ville feilet hvis Min liste i demoen hadde skjemaet uten et ønske, så
    bildene i docs/appen/ viste noe annet, eller knappen ikke kom i demoen
    når en aksje fjernes (AK7)."""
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
    klient = app_modul.app.test_client()
    side = _side(klient)
    assert 'action="/angre"' not in side and "Fjernes ved hentingen" not in side
    symbol = next(iter(_kortene(side)))
    assert klient.post("/fjern", data={"symbol": symbol, "bekreftet": "1"}).status_code == 303
    rad = _kortene(_side(klient))[symbol]
    id_, tilbake, etikett = SKJEMA.search(rad).groups()
    assert tilbake == "folg_flere" and etikett == f"Angre at {_navn(rad)} fjernes"
    assert klient.post("/angre", data={"id": id_, "tilbake": tilbake}).headers["Location"] == "/min-liste#folg-flere"
    assert 'action="/angre"' not in _side(klient)


def test_skjemaet_staar_til_hoeyre_i_raden():
    """Ville feilet hvis skjemaet med «Angre» ikke sto til høyre i raden i
    kortet, der «Bytt ut» står. Gjennomgangen (TH1): en svak vakt, fordi
    testen bare leser teksten i stilarket og ikke måler raden i en nettleser."""
    assert re.search(r"\.bransjekortet \.bytt-lista form\s*\{[^}]*margin-left:\s*auto", STIL)


def test_hjelpen_sier_hvem_som_har_angre():
    """Ville feilet hvis docs/hjelp.md ikke sa at en aksje som fjernes, har
    «Angre» i kortene i Min liste, også når den ikke er egen (regel 19)."""
    delen = HJELPEN.split("### Hvordan følger jeg andre aksjer?", 1)[1].split("\n### ", 1)[0]
    assert "«Fjernes ved hentingen …» og knappen «Angre»" in delen
    assert "også når den ikke er en av dine egne" in delen


def test_avvisningen_sier_at_en_som_venter_kan_angres():
    """Ville feilet hvis avvisningen ved taket bare sa «Fjern en», og ikke at
    en aksje som venter, kan angres, og hvor de står (GT1, gruppens svar 05.12
    kl. 21:55). Siden avvisningen vises på, «Følg en aksje», har ingen
    «Angre», så teksten må si hvor."""
    assert valg.FULL_ANGRE == (
        "Appen følger 18 aksjer, som er taket. Dette kan angres når du har fjernet en aksje, "
        "eller angret en som venter. De som venter, står under «Dine egne aksjer» på oversikten."
    )
    assert str(valg.TAK) in valg.FULL_ANGRE
    assert 'action="/angre"' not in (ROT / "src" / "templates" / "folg.html").read_text(encoding="utf-8")
