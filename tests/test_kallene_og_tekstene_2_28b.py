"""Story 2.28, del 2: kallene som er igjen, og tekstene om neste henting.

Spec: _bmad-output/implementation-artifacts/spec-2-28b-kallene-og-tekstene.md.
Her er B1–B4, B7 og B8, med gruppens svar 23.12 kl. 21:42 (2a, 3a, 4a). B5 og
B6 (banneret, datoen og siste kjøring) står i test_statusene_9_27.py,
test_neste_henting.py, test_tatt_inn_9_28.py, test_smaa_rettinger_8_54.py og
test_kveldshenting.py.

Testene leser kvotefila og sidene, ikke funksjonene bak. Basen og kvotefila
ligger alltid under tmp_path (regel 22), og ingen test gjør nettkall (AD-8).
"""

import json
import re
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest
import requests

import app as app_modul
import boerslista
import fetch_prices as fp
import kvotefil
import lagring_fil
import lagring_sqlite
import test_omsetning as maalingen
from indeksdata import HOVEDINDEKS
from lagring_sqlite import aapne_base
from test_de_18_mest_omsatte_8_53 import demoen  # noqa: F401  (fiksturen)
from test_fetch_prices import (
    ETTER_30_MIN,
    KALL,
    NOEKKEL,
    OEYEBLIKK_22_09,
    base_med_atten,
    hovedhenting,
    ikke_tom,
    ingen_kall,
    ingen_noekkel,
    kjoer_23,
    kjoer_23_kode,
    kvoter,
    serie_til,
    som_api_et,
    svar,
)
from test_vis_meg_rundt_8_26 import mal  # noqa: F401  (fiksturen demoen bruker)

OSLO = ZoneInfo("Europe/Oslo")
FELTENE = {"sjekket", "dato_gmt", "brukt", "grense"}
# Tirsdag 22.09.2026 kl. 10:00 i Oslo, og mandagen er hentet eller mangler.
TIRSDAG_MORGEN = datetime(2026, 9, 22, 8, 0, tzinfo=timezone.utc)
FREDAG_KVELD = datetime(2026, 9, 18, 20, 30, tzinfo=timezone.utc)


def oslo(*deler) -> datetime:
    return datetime(*deler, tzinfo=OSLO)


@pytest.fixture
def stier(tmp_path):
    """raa/ og db/ under tmp_path/data, som i test_fetch_prices.py."""
    return tmp_path / "data" / "raa", tmp_path / "data" / "db" / "ose.db"


def kvotefila(base):
    """Svar 4a: ved siden av basen, fordi Docker bare deler data/db."""
    return base.parent / "kvote.json"


def lest(base) -> dict:
    fil = kvotefila(base)
    assert fil.is_file(), "kvote.json er ikke skrevet ved siden av basen"
    return json.loads(fil.read_text(encoding="utf-8"))


class Teller:
    """/api/user som teller kallene, som EODHD gjør det."""

    def __init__(self, brukt: int, dag: date, feiler: tuple[str, ...] = ()):
        self.brukt, self.dag, self.feiler = brukt, dag, feiler

    def les(self, _noekkel):
        return svar(brukt=self.brukt, dato=self.dag.isoformat())

    def hent(self, ticker, *_):
        self.brukt += 1
        if any(navn in ticker for navn in self.feiler):
            raise RuntimeError("nei")
        return serie_til(self.dag)


class TestKvotefila:
    """B1: tallene etter siste kall, i fire felt."""

    def test_etter_hentingen(self, stier):
        """Ville feilet hvis tallet var det fra før kallene, som er det eneste
        hentingen leser i dag, eller hvis fila fikk navn, e-post eller bonus."""
        raa, base = stier
        t = Teller(0, date(2026, 9, 22))
        kjoer_23(raa, base, OEYEBLIKK_22_09, t.hent, les_kvote=t.les)
        fila = lest(base)
        assert set(fila) == FELTENE
        assert (fila["brukt"], fila["grense"], fila["dato_gmt"]) == (KALL, 20, "2026-09-22")
        assert datetime.fromisoformat(fila["sjekket"]) == OEYEBLIKK_22_09

    def test_uten_lesingen_etter_regnes_tallet(self, stier):
        """Ville feilet hvis en feil i den andre lesingen stoppet hentingen,
        eller lot tallet fra før kallene stå."""
        raa, base = stier
        les, _ = kvoter(svar(brukt=2), requests.ConnectionError("nei"))
        fil, kall, _ = kjoer_23(raa, base, OEYEBLIKK_22_09, les_kvote=les)
        assert fil is not None and len(kall) == KALL
        assert lest(base)["brukt"] == 2 + KALL

    def test_naar_kallene_ikke_rekker(self, stier):
        """Ville feilet hvis fila bare ble skrevet etter en henting. 19 brukt
        gir 0 kall, og siden skal vite det."""
        raa, base = stier
        les, _ = kvoter(svar(brukt=19))
        _, kall, _ = kjoer_23_kode(raa, base, OEYEBLIKK_22_09, les_kvote=les)
        assert kall == [] and lest(base)["brukt"] == 19

    def test_gaarsdagens_tall_er_0_i_dag(self, stier):
        """Regel 15: /api/user viser gårsdagens tall til første kall. Ville
        feilet hvis 20 fra dagen før ble lagret som dagens. Kallene feiler
        ved lesingen etterpå, så tallet regnes: 0 og kallene."""
        raa, base = stier
        les, _ = kvoter(svar(brukt=20, dato="2026-09-21"), requests.ConnectionError("nei"))
        kjoer_23(raa, base, OEYEBLIKK_22_09, les_kvote=les)
        fila = lest(base)
        assert (fila["brukt"], fila["dato_gmt"]) == (KALL, "2026-09-22")

    def test_det_nye_doegnet_i_svaret_vinner_over_klokka(self, tmp_path):
        """Story 8.57 (665, ECH4 i gjennomgangen av del 2): klokka ble lest
        rett før midnatt GMT, og svaret er fra det nye døgnet. Ville feilet
        hvis det nye døgnets tall ble lagret under gårsdagens dato."""
        base = tmp_path / "ose.db"
        rett_foer = datetime(2026, 12, 28, 23, 59, 58, tzinfo=timezone.utc)
        foelger = fp.Kvotefoelger(base, lambda _n: svar(brukt=3, dato="2026-12-29"), lambda: rett_foer, print)
        foelger.les(NOEKKEL)
        fila = lest(base)
        assert (fila["dato_gmt"], fila["brukt"]) == ("2026-12-29", 3)
        assert datetime.fromisoformat(fila["sjekket"]) == rett_foer

    @pytest.mark.parametrize(
        ("klokka", "i_svaret"),
        [
            # Vinter: 00:30 i Oslo er 23:30 GMT dagen før.
            (oslo(2026, 12, 29, 0, 30), "2026-12-28"),
            # Sommer: 01:30 i Oslo er 23:30 GMT dagen før.
            (oslo(2026, 9, 23, 1, 30), "2026-09-22"),
        ],
        ids=["vinter", "sommer"],
    )
    def test_etter_midnatt_i_oslo_gjelder_doegnet_i_gmt(self, tmp_path, klokka, i_svaret):
        """Story 8.57 (665, gruppens melding 28.12 kl. 12:34): klokka er i norsk
        tid. Ville feilet hvis datoen ble tatt av den uten å regne om til UTC,
        så kvoten så nullstilt ut en time eller to for tidlig."""
        base = tmp_path / "ose.db"
        fp.Kvotefoelger(base, lambda _n: svar(brukt=16, dato=i_svaret), lambda: klokka, print).les(NOEKKEL)
        assert (lest(base)["dato_gmt"], lest(base)["brukt"]) == (i_svaret, 16)
        assert kvotefil.er_fra_i_dag(kvotefil.les(base), klokka)

    def test_etter_et_nytt_forsoek(self, stier):
        """Ville feilet hvis bare hovedhentingen skrev fila."""
        raa, base = stier
        hovedhenting(stier, feiler=("DNB",))
        t = Teller(KALL, date(2026, 9, 22))
        kjoer_23(raa, base, ETTER_30_MIN, t.hent, les_kvote=t.les)
        assert lest(base)["brukt"] == KALL + 1

    def test_etter_bare_hovedindeksen(self, stier):
        """Ville feilet hvis kallet til hovedindeksen alene ikke ble talt."""
        raa, base = stier
        dag = date(2026, 9, 22)
        t = Teller(0, dag, feiler=(HOVEDINDEKS.symbol,))
        try:
            kjoer_23(raa, base, OEYEBLIKK_22_09, t.hent, les_kvote=t.les)
        except SystemExit:
            pass
        t.feiler = ()
        foer = t.brukt
        _, kall, _ = kjoer_23(raa, base, ETTER_30_MIN, t.hent, les_kvote=t.les)
        assert len(kall) == 1 and t.brukt == foer + 1
        assert lest(base)["brukt"] == t.brukt

    def test_etter_lista_over_oslo_boers(self, stier):
        """Ville feilet hvis kallet til lista ikke ble talt."""
        _, base = stier
        aapne_base(base).close()
        t = Teller(3, date(2026, 9, 22))

        def liste(_noekkel):
            t.brukt += 1
            return json.dumps([{"Code": "NYA", "Type": "Common Stock", "Name": "Ny A"}]).encode()

        fp.hent_boerslista_om_den_mangler(
            base, boerslista.mappene(base.parents[1]), NOEKKEL, liste, t.les, lambda: OEYEBLIKK_22_09, lambda _: None
        )
        assert t.brukt == 4, "lista ble ikke hentet, så testen prøver ingenting"
        assert lest(base)["brukt"] == 4

    def test_etter_maalingen(self, tmp_path):
        """Ville feilet hvis målingen, som bruker resten av kallene, ikke
        skrev fila. Da ville siden sagt 16 av 20 hele kvelden."""
        maalingen._fyll(date(2026, 10, 28))
        kvoten = maalingen.Kvote()
        maalingen._kjoer(tmp_path, kvoten)
        assert kvoten.brukt == 20
        fila = lest(lagring_sqlite.BASE_STI)
        assert set(fila) == FELTENE and fila["brukt"] == 20
        assert lagring_fil.RAA_KATALOG != lagring_sqlite.BASE_STI.parent

    def test_ctrl_c_leser_ikke_kvoten_paa_nytt(self, stier):
        """Story 8.57 (667, TH6 i gjennomgangen av del 2): Ctrl+C under det
        tredje kallet. Ville feilet hvis kvoten ble lest en gang til etterpå,
        eller de tre kallene ikke ble talt med."""
        raa, base = stier
        les, lesingene = kvoter(svar(brukt=2))
        kall = []

        def hent(ticker, *_):
            kall.append(ticker)
            if len(kall) == 3:
                raise KeyboardInterrupt
            return serie_til(date(2026, 9, 22))

        with pytest.raises(KeyboardInterrupt):
            kjoer_23(raa, base, OEYEBLIKK_22_09, hent, les_kvote=les)
        assert len(lesingene) == 1 and lest(base)["brukt"] == 5

    def test_ctrl_c_i_kallet_til_lista_leser_ikke_kvoten_paa_nytt(self, stier):
        """Story 8.57 (667): det samme når Ctrl+C kommer i kallet til lista
        over Oslo Børs."""
        _, base = stier
        aapne_base(base).close()
        les, lesingene = kvoter(svar(brukt=3))

        def avbryt(_noekkel):
            raise KeyboardInterrupt

        with pytest.raises(KeyboardInterrupt):
            fp.hent_boerslista_om_den_mangler(
                base,
                boerslista.mappene(base.parents[1]),
                NOEKKEL,
                avbryt,
                les,
                lambda: OEYEBLIKK_22_09,
                lambda _: None,
            )
        assert len(lesingene) == 1 and lest(base)["brukt"] == 4

    def test_en_kjoering_uten_lesing_roerer_ikke_fila(self, stier):
        """Vernet: ville feilet hvis en kjøring som ikke leser kvoten, skrev
        et tall den ikke har. Består også før koden."""
        raa, base = stier
        ikke_tom(raa, base, datetime(2026, 9, 21, 20, 30, tzinfo=timezone.utc))
        kvotefila(base).write_text("urørt", encoding="utf-8")
        kjoer_23(raa, base, TIRSDAG_MORGEN, ingen_kall, ingen_noekkel, ingen_kall)
        assert kvotefila(base).read_text(encoding="utf-8") == "urørt"

    @pytest.mark.parametrize(("nektes", "lagret"), [(2, True), (1000, False)], ids=["ledig_etter_litt", "alltid"])
    def test_fila_byttes_inn_selv_om_webserveren_leser_den(self, tmp_path, monkeypatch, nektes, lagret):
        """Story 8.57 (664, ECH3 i gjennomgangen av del 2): i Windows nektes
        byttet mens fila er åpen. Ville feilet hvis den siste skrivingen gikk
        tapt etter ett forsøk, eller den midlertidige fila sto igjen når byttet
        aldri går."""
        base = tmp_path / "ose.db"
        naa = datetime(2026, 9, 22, 20, 30, tzinfo=timezone.utc)
        kvotefil.lagre(base, kvotefil.Kvotelesing(naa, naa.date(), 2, 20))
        ekte, forsoek, ventet = kvotefil.os.replace, [], []

        def bytt(fra, til):
            forsoek.append(1)
            if len(forsoek) <= nektes:
                raise PermissionError(13, "fila er i bruk")
            ekte(fra, til)

        monkeypatch.setattr(kvotefil.os, "replace", bytt)
        monkeypatch.setattr(kvotefil, "sleep", ventet.append)
        ny = kvotefil.Kvotelesing(naa, naa.date(), 18, 20)
        if lagret:
            kvotefil.lagre(base, ny)
        else:
            with pytest.raises(PermissionError):
                kvotefil.lagre(base, ny)
        assert lest(base)["brukt"] == (18 if lagret else 2)
        assert [f.name for f in tmp_path.iterdir()] == ["kvote.json"]
        assert sum(ventet) <= 1, "hentingen skal ikke vente lenge på kvotefila"

    def test_en_feil_i_skrivingen_stopper_ikke_hentingen(self, stier):
        """B2: kvote.json er en mappe, så fila kan ikke byttes inn. Ville
        feilet hvis hentingen stoppet, eller ikke sa det."""
        raa, base = stier
        kvotefila(base).mkdir(parents=True)
        fil, kall, ut = kjoer_23(raa, base, OEYEBLIKK_22_09)
        assert fil is not None and len(kall) == KALL
        assert "kvote.json" in ut


@pytest.fixture
def klient(stier, monkeypatch):
    """Den ekte versjonen, med kursene til og med tirsdag 22.09.2026, og uten
    kvotefil til testen skriver den."""
    raa, base = stier
    kjoer_23(raa, base, OEYEBLIKK_22_09)
    kvotefila(base).unlink(missing_ok=True)
    monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _kvoten(brukt: int, sjekket: datetime) -> None:
    utc = sjekket.astimezone(timezone.utc)
    kvotefila(lagring_sqlite.BASE_STI).write_text(
        json.dumps({"sjekket": utc.isoformat(), "dato_gmt": utc.date().isoformat(), "brukt": brukt, "grense": 20}),
        encoding="utf-8",
    )


def _siden(klient_, monkeypatch, naa: datetime, adresse: str) -> str:
    monkeypatch.setattr(app_modul, "naa", lambda: naa.astimezone(timezone.utc))
    svaret = klient_.get(adresse)
    assert svaret.status_code == 200
    side = re.sub(r"<(script|style)\b.*?</\1>", "", svaret.data.decode("utf-8"), flags=re.S)
    return side


def _synlig(side: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", side))


def _stripa(side: str) -> str:
    m = re.search(r'<div class="rad oppdatert">(.*?)</div>', side, flags=re.S)
    assert m, "stripa finnes ikke"
    return _synlig(m.group(1))


KVELD_22_20 = oslo(2026, 12, 22, 22, 20)
# En kvotefil der alle fire feltene er riktige, for TH2.
GOD_FIL = {"sjekket": "2026-09-23T09:30:00+00:00", "dato_gmt": "2026-09-23", "brukt": 2, "grense": 20}
KVELD_22_50 = oslo(2026, 12, 22, 22, 50)


class TestInnstillingerOgTallet:
    """B3 og B4, med eksemplene i spesifikasjonen."""

    @pytest.mark.parametrize(
        ("brukt", "sjekket", "naa", "teksten", "i_stripa"),
        [
            (
                16,
                KVELD_22_20,
                oslo(2026, 12, 22, 22, 30),
                "16 av 20 kall brukt i dag (sist sjekket kl. 22.20). Nye kall fra kl. 01.",
                None,
            ),
            (
                20,
                KVELD_22_50,
                oslo(2026, 12, 22, 23, 0),
                "20 av 20 kall brukt i dag (sist sjekket kl. 22.50). Nye kall fra kl. 01.",
                "alle 20 kall er brukt, nye fra kl. 01",
            ),
            # Kl. 00:30 norsk tid er det fortsatt 22.12 i GMT.
            (
                20,
                KVELD_22_50,
                oslo(2026, 12, 23, 0, 30),
                "20 av 20 kall brukt i dag (sist sjekket kl. 22.50). Nye kall fra kl. 01.",
                "alle 20 kall er brukt, nye fra kl. 01",
            ),
            # Kl. 01:00 er det et nytt døgn i GMT.
            (
                20,
                KVELD_22_50,
                oslo(2026, 12, 23, 1, 0),
                "Kallene er ikke sjekket i dag. Sist sjekket tirsdag 22.12 kl. 22.50.",
                None,
            ),
            # Sommertid: midnatt GMT er kl. 02.
            (
                20,
                oslo(2026, 9, 22, 22, 50),
                oslo(2026, 9, 23, 1, 59),
                "20 av 20 kall brukt i dag (sist sjekket kl. 22.50). Nye kall fra kl. 02.",
                "alle 20 kall er brukt, nye fra kl. 02",
            ),
            (
                20,
                oslo(2026, 9, 22, 22, 50),
                oslo(2026, 9, 23, 2, 0),
                "Kallene er ikke sjekket i dag. Sist sjekket tirsdag 22.09 kl. 22.50.",
                None,
            ),
        ],
        ids=["16_av_20", "brukt_opp", "kl_0030", "nytt_doegn", "sommer_0159", "sommer_0200"],
    )
    def test_tallet(self, klient, monkeypatch, brukt, sjekket, naa, teksten, i_stripa):
        """Ville feilet hvis en lesing fra et tidligere døgn i GMT sto som
        dagens, hvis klokkeslettet for nye kall sto fast, eller hvis tallet sto
        i stripa før kallene var brukt opp (svar 3c)."""
        _kvoten(brukt, sjekket)
        side = _siden(klient, monkeypatch, naa, "/innstillinger")
        assert "Kall til EODHD" in _synlig(side)
        assert teksten in _synlig(side)
        if i_stripa:
            assert i_stripa in _stripa(side)
        else:
            assert "kall er brukt" not in _stripa(side)

    @pytest.mark.parametrize(
        "innhold",
        [
            None,
            "",
            "{",
            "[]",
            '{"brukt": "tjue"}',
            '{"brukt": 20}',
            # Rettet 2026-12-26 (gjennomgangen av del 2, TH2, svaret 24.12 kl. 23:20):
            # alle fire feltene, men ett har feil type eller form (§1 og B2).
            json.dumps({**GOD_FIL, "brukt": "20"}),
            json.dumps({**GOD_FIL, "brukt": -1}),
            json.dumps({**GOD_FIL, "brukt": 1.5}),
            json.dumps({**GOD_FIL, "brukt": True}),
            json.dumps({**GOD_FIL, "grense": "20"}),
            json.dumps({**GOD_FIL, "sjekket": "2026-09-23T09:30:00"}),
        ],
        ids=lambda i: repr(i),
    )
    def test_uten_en_fil_som_kan_leses(self, klient, monkeypatch, innhold):
        """B2: ville feilet hvis en manglende eller ødelagt fil ga en feilside,
        eller et tall siden ikke har. De seks siste verdiene stopper først ved
        sjekken av typene i kvotefil.les."""
        if innhold is not None:
            kvotefila(lagring_sqlite.BASE_STI).write_text(innhold, encoding="utf-8")
        naa = oslo(2026, 9, 23, 12, 0)
        for adresse in ("/", "/aksje/EQNR", "/min-liste", "/boersometer"):
            assert "kall er brukt" not in _stripa(_siden(klient, monkeypatch, naa, adresse))
        side = _synlig(_siden(klient, monkeypatch, naa, "/innstillinger"))
        assert "Kallene er ikke sjekket ennå. De sjekkes ved neste henting." in side

    def test_tallene_med_tusenskille(self, klient, monkeypatch):
        """Gjennomgangen av del 2, AK1 (regel 21, svaret 24.12 kl. 23:20): ville
        feilet hvis kallene sto uten hardt mellomrom som tusenskille, som
        «100000» med en betalt grense. Kl. 22:30, så stripa sier tallet (BL5)."""
        naa = oslo(2026, 9, 23, 22, 30)
        utc = (naa - timedelta(minutes=30)).astimezone(timezone.utc)
        for brukt, adresse, ventet in (
            (12345, "/innstillinger", "12\u00a0345 av 100\u00a0000 kall brukt i dag"),
            (100000, "/", "alle 100\u00a0000 kall er brukt"),
        ):
            kvotefila(lagring_sqlite.BASE_STI).write_text(
                json.dumps(
                    {"sjekket": utc.isoformat(), "dato_gmt": utc.date().isoformat(), "brukt": brukt, "grense": 100000}
                ),
                encoding="utf-8",
            )
            assert ventet in _siden(klient, monkeypatch, naa, adresse), adresse

    def test_demoen_viser_ikke_kallene(self, demoen, monkeypatch):  # noqa: F811
        """Vernet: demoen henter aldri. Ville feilet hvis en kvotefil ved siden
        av demobasen ble vist. Består også før koden."""
        fila = app_modul.demo_sti().parent / "kvote.json"
        naa = datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc)
        fila.write_text(
            json.dumps({"sjekket": naa.isoformat(), "dato_gmt": "2026-10-13", "brukt": 20, "grense": 20}),
            encoding="utf-8",
        )
        side = _siden(demoen, monkeypatch, naa, "/innstillinger")
        assert "Kall til EODHD" not in side and "kall er brukt" not in side


class TestStripa:
    """B7 og B8. Basen har kursene til og med tirsdag 22.09, og hentingen
    trenger 16 kall med de 15 aksjene og hovedindeksen."""

    @pytest.mark.parametrize(
        ("naa", "brukt", "ventet"),
        [
            # Onsdag kl. 10, tirsdag ble hentet i går kveld.
            (oslo(2026, 9, 23, 10), 0, "nye kurser fra kl. 22 i kveld"),
            # Torsdag kl. 10, onsdag mangler og kan hentes nå (del 1).
            (oslo(2026, 9, 24, 10), 0, "nye kurser kan hentes nå"),
            # Onsdag kl. 10, tirsdag ble hentet i dag tidlig.
            (
                oslo(2026, 9, 23, 10),
                16,
                "4 kall igjen i dag, og kveldens henting trenger 16. "
                "Dagens kurser kommer tidligst ved neste henting etter kl. 02.",
            ),
            # Onsdag kl. 22:30, onsdag mangler.
            (oslo(2026, 9, 23, 22, 30), 0, "nye kurser kan hentes nå"),
            (oslo(2026, 9, 23, 22, 30), 16, "nye kurser tidligst etter kl. 02, når det er nye kall"),
            # Torsdag kl. 10, onsdag mangler, men kallene rekker ikke.
            (oslo(2026, 9, 24, 10), 16, "nye kurser tidligst etter kl. 02, når det er nye kall"),
        ],
        ids=["hentet", "forrige_mangler", "etter_morgen", "kveld", "kveld_uten_kall", "morgen_uten_kall"],
    )
    def test_teksten(self, klient, monkeypatch, naa, brukt, ventet):
        """Ville feilet hvis stripa lovet en henting kallene ikke rekker til,
        eller ikke sa at forrige børsdag kan hentes nå."""
        _kvoten(brukt, naa - timedelta(minutes=30))
        for adresse in ("/", "/aksje/EQNR", "/innstillinger"):
            assert ventet in _stripa(_siden(klient, monkeypatch, naa, adresse)), adresse

    @pytest.mark.parametrize(
        ("naa", "ventet"),
        [
            (oslo(2026, 9, 24, 10), "nye kurser fra kl. 22 i kveld"),
            (oslo(2026, 9, 23, 22, 30), "nye kurser kan hentes nå"),
        ],
    )
    def test_ukjent_kvote_som_foer(self, klient, monkeypatch, naa, ventet):
        """Vernet (B7): uten kvotefil sier stripa det samme som i dag. Består
        også før koden."""
        assert ventet in _stripa(_siden(klient, monkeypatch, naa, "/"))

    def test_ingen_kall_igjen_sies_en_gang(self, klient, monkeypatch):
        """Gjennomgangen av del 2, BL5 (svaret 24.12 kl. 23:20): onsdag kl. 10
        med alle kallene brukt om morgenen. Ville feilet hvis stripa sa både
        «0 kall igjen i dag …» og «alle 20 kall er brukt …»."""
        naa = oslo(2026, 9, 23, 10)
        _kvoten(20, naa - timedelta(minutes=30))
        stripa = _stripa(_siden(klient, monkeypatch, naa, "/"))
        assert "0 kall igjen i dag, og kveldens henting trenger 16." in stripa
        assert "kall er brukt" not in stripa

    def test_en_aksje_mangler_men_dagen_er_vurdert(self, klient, monkeypatch):
        """Vernet (B7): onsdag kl. 10 mangler én aksje tirsdagen, men dagen har
        vurderinger, så hentingen gir 0 kall før kl. 22. Ville feilet hvis
        stripa bare så på den eldste kursdagen. Består også før koden."""
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                n = tilkobling.execute("DELETE FROM kurs WHERE symbol = 'DNB' AND dato = '2026-09-22'").rowcount
        finally:
            tilkobling.close()
        assert n == 1
        naa = oslo(2026, 9, 23, 10)
        _kvoten(0, naa - timedelta(minutes=30))
        assert "nye kurser fra kl. 22 i kveld" in _stripa(_siden(klient, monkeypatch, naa, "/"))

    @pytest.mark.parametrize(
        ("brukt", "ventet"),
        [
            (1, "nye kurser fra kl. 22 i kveld"),
            (2, "18 kall igjen i dag, og kveldens henting trenger 19."),
        ],
    )
    def test_atten_aksjer_trenger_19_kall(self, klient, monkeypatch, brukt, ventet):
        """Story 8.57 (666, TH4 i gjennomgangen av del 2), tabellen for B7 og B8
        med full liste, onsdag kl. 10. Ville feilet hvis stripa regnet med 15
        aksjer, eller sa at 19 kall er for få til 19."""
        base_med_atten(lagring_sqlite.BASE_STI)
        naa = oslo(2026, 9, 23, 10)
        _kvoten(brukt, naa - timedelta(minutes=30))
        assert ventet in _stripa(_siden(klient, monkeypatch, naa, "/"))

    @pytest.mark.parametrize(
        ("naa", "brukt", "ventet"),
        [
            # Torsdag kl. 10, onsdag mangler, og 3 Følg venter. Morgenhentingen
            # tar ikke ønskene, så de 16 kallene rekker med 17 igjen.
            (oslo(2026, 9, 24, 10), 3, "nye kurser kan hentes nå"),
            # Onsdag kl. 10, tirsdag er hentet. Kvelden tar ønskene og trenger 19.
            (oslo(2026, 9, 23, 10), 2, "18 kall igjen i dag, og kveldens henting trenger 19."),
            # Story 8.57 (662, ECH1): lørdag kl. 10, fredag mangler. Hentingen tar
            # ønskene bare en børsdag, så de 16 kallene rekker med 17 igjen.
            (oslo(2026, 9, 26, 10), 3, "nye kurser kan hentes nå"),
            # Onsdag kl. 22:30, onsdag mangler. Hentingen tar ønskene og trenger 19.
            (oslo(2026, 9, 23, 22, 30), 3, "nye kurser tidligst etter kl. 02, når det er nye kall"),
        ],
        ids=["morgenen", "kvelden", "stengt", "etter_kl_22"],
    )
    def test_oenskene_som_venter(self, klient, monkeypatch, naa, brukt, ventet):
        """Gjennomgangen av del 2, TH1 (svaret 24.12 kl. 23:20): ville feilet
        hvis stripa regnet morgenhentingen med ønskene som venter, eller
        kveldens henting uten dem."""
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                tilkobling.executemany(
                    "INSERT INTO oenske (handling, symbol, navn, sektor, laget) VALUES ('folg', ?, ?, 'Industri', ?)",
                    [
                        (kode, f"Testselskap {kode}", (naa - timedelta(hours=1)).astimezone(timezone.utc).isoformat())
                        for kode in ("TSTA", "TSTB", "TSTC")
                    ],
                )
        finally:
            tilkobling.close()
        _kvoten(brukt, naa - timedelta(minutes=30))
        assert ventet in _stripa(_siden(klient, monkeypatch, naa, "/"))


def test_utskriften_etter_en_morgenhenting(stier):
    """B8 (AK12): ville feilet hvis utskriften bare sa «er det ikke nok igjen»,
    uten tallet og uten klokkeslettet i norsk tid."""
    raa, base = stier
    ikke_tom(raa, base, FREDAG_KVELD)
    t = Teller(0, date(2026, 9, 22))
    _, kall, ut = kjoer_23(raa, base, TIRSDAG_MORGEN, som_api_et([]), les_kvote=t.les)
    assert len(kall) == KALL
    assert "4 kall igjen av dagens, og kveldens henting trenger 16" in ut
    assert "etter kl. 02" in ut
    assert "nattkjøring" not in ut


def test_utskriften_etter_en_morgenhenting_om_vinteren(stier):
    """Gjennomgangen av del 2, TH3 (svaret 24.12 kl. 23:20): ville feilet hvis
    utskriften sa «kl. 02» om vinteren, når kvoten nullstilles kl. 01."""
    raa, base = stier
    # Fredag 06.11 kl. 22:30, og tirsdag 10.11 kl. 10 mangler mandagen.
    ikke_tom(raa, base, datetime(2026, 11, 6, 21, 30, tzinfo=timezone.utc))
    t = Teller(0, date(2026, 11, 10))
    tirsdag = datetime(2026, 11, 10, 9, 0, tzinfo=timezone.utc)
    _, kall, ut = kjoer_23(raa, base, tirsdag, som_api_et([], date(2026, 11, 10)), les_kvote=t.les)
    assert len(kall) == KALL
    assert "4 kall igjen av dagens, og kveldens henting trenger 16" in ut
    assert "etter kl. 01" in ut and "kl. 02" not in ut


def test_stripa_om_vinteren(stier, monkeypatch):
    """Gjennomgangen av del 2, TH3: onsdag 11.11 kl. 10, tirsdagen er hentet,
    og 16 kall er brukt i dag tidlig. Ville feilet hvis stripa sa «kl. 02»
    om vinteren."""
    raa, base = stier
    kjoer_23(raa, base, datetime(2026, 11, 10, 21, 30, tzinfo=timezone.utc))
    monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
    app_modul.app.config["TESTING"] = True
    naa = oslo(2026, 11, 11, 10)
    _kvoten(16, naa - timedelta(minutes=30))
    stripa = _stripa(_siden(app_modul.app.test_client(), monkeypatch, naa, "/"))
    assert (
        "4 kall igjen i dag, og kveldens henting trenger 16. "
        "Dagens kurser kommer tidligst ved neste henting etter kl. 01."
    ) in stripa


def test_utskriften_naar_kallene_rekker(stier):
    """Gjennomgangen av del 2, TH7 (svaret 24.12 kl. 23:20): med en grense på
    40 rekker kallene til kvelden. Ville feilet hvis utskriften sa at
    hentingen bruker 0 kall, eller ikke sa når den kan gjøres."""
    raa, base = stier
    ikke_tom(raa, base, FREDAG_KVELD)
    _, kall, ut = kjoer_23(
        raa, base, TIRSDAG_MORGEN, som_api_et([]), les_kvote=lambda _n: svar(brukt=0, dato="2026-09-22", grense=40)
    )
    assert len(kall) == KALL
    assert "Nå er det 24 kall igjen av dagens, og kveldens henting trenger 16. Den kan gjøres etter kl. 22." in ut
    assert "Derfor bruker den 0 kall" not in ut


def test_vernet_ser_ogsaa_paa_kvotefila(tmp_path):
    """Story 8.57 (668, TH8 i gjennomgangen av del 2): ville feilet hvis
    vernet i conftest.py bare så på basen, så en test som skrev den ekte
    kvotefila, besto."""
    import conftest

    foer = conftest._avtrykkene(tmp_path)
    for navn in ("ose.db", "kvote.json"):
        (tmp_path / navn).write_text("endret", encoding="utf-8")
        etter = conftest._avtrykkene(tmp_path)
        assert etter != foer, navn
        foer = etter
