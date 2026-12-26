"""Story 8.54: små rettinger fra issues.md etter 4.4 (gruppens svar 20.12 kl.
21:26 og 21:57, spec-8-54-smaa-rettinger.md).

a) de lave funnene fra gjennomgangen av 4.4, uten at prompten for dagen endres;
b) dagteksten deles i bolker også med stor forbokstav i bransjen, og «0
‹retning›» stoppes; d) dagen ved endringen for en rad med eldre dag; e)
banneret sier dagen; f) «Den siste måneden» er en egen bolk; g) appens navn i
«Er du sikker?»; h) én liste der med «blir stående», «kommer inn» og
«fjernes».

Hver test lager sin egen base under tmp_path (regel 22), og ingen test gjør
nettkall (AD-8).
"""

import hashlib
import re
import sqlite3
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
import ferdige_lister
import lagring_sqlite
import test_periodevalget_min_liste_boersometer as egen_dag
from ferdige_lister import Ferdigaksje
from hjelpetekster import RESERVE_I_HJELPEN
from ki_dagen import kontroller_dagen, lag_dagsprompt, reglene, setning_om_mest_opp
from ki_eksempel import tekst_om_aksjen, tekst_om_dagen
from ki_formene import ordlyd_om_hovedindeksen
from ki_oppsett import BRANSJENE, SISTE_20_OVERSKRIFT, aksjens_oppsett, dagens_oppsett
from lagring_sqlite import aapne_base
from test_de_18_mest_omsatte_8_53 import demoen  # noqa: F401  (fiksturen)
from test_ferdige_lister import maal
from test_ferdige_setninger_4_4 import AKSJEN_MED_ALT, DAGEN, DAGEN_MED_ALT, uten
from test_periodevalget_min_liste_boersometer import _side
from test_periodevalget_oversikten import _rad
from test_valg import klient, med_boersen, stier  # noqa: F401  (fiksturene)
from test_vis_meg_rundt_8_26 import ekte, mal  # noqa: F401  (fiksturene)
from valg import Valglager

ROT = Path(__file__).resolve().parent.parent

# --- a) Prompten for dagen er den samme -------------------------------------

# sha256 av lag_dagsprompt på bad11e9d (main før 8.54), regnet med
# scratchpad-skriptet prompt_avtrykk_8_54.py. Promptversjonen er dag-5.
# Rettet 2026-12-23 (story 4.5): regnet ut på nytt for dag-6, på grenen for
# 4.5 etter koden, med de samme grunnlagene. Var c0f1b652… for DAGEN.
# Rettet 2026-12-23 (TH3 i gjennomgangen av 4.5, gruppens svar kl. 21:36): de
# gamle verdiene for dag-5 på 46b65544 var a77e6d6a… (DAGEN_MED_ALT), 95101546… (uten skilte_seg_ut_vanlig), 6429df50… (uten hovedindeksen_uka), a2610ab4… (uten bransje_mest_opp), b89cc24e… (uten bransje_mest_ned), 35d0f5f3… (uten skilte_seg_ut_navn), ff84b3c5… (uten skilte_seg_ut_andre), 4e90af2d… (uten mest).
# Tre grunnlag er lagt til for veiene dag-6 har: en retning med 0 (AK2 i
# tests/test_retningssetningen_4_5.py), uten hovedindeksen og uten «bedre enn
# indeksen». Prompten låses nå for dag-6 på grenen, ikke mot main.
PROMPTENE = {
    "DAGEN": "34bec5a373883c5ce5c497fa83b593c5722ee75ede705f0838de0bbe08ff6f07",
    "DAGEN_MED_ALT": "5b155e6744674a4bbfae044ebe01d0087825046798c2130c8ef13ada01e71457",
    "uten skilte_seg_ut_vanlig": "9571f18bbf336695ec18e1be97d11b6293f22bd332864dc0994ae4865c56e474",
    "uten hovedindeksen_uka": "2010e6c4d4ee9009d507e706c9abf57ea1178cbb08a5779258874dd17b1cbbcc",
    "uten bransje_mest_opp": "6bd53fcaf70176478c5b7a9c4d4976f6630a00d56cc11f4fb08a635a327de674",
    "uten bransje_mest_ned": "2d169913e6527be8be021f6b39597246e4759768236a036f30a916040e226b5d",
    "uten skilte_seg_ut_navn": "057b900fed022895e6a69b65b333388fef3e6d0e435e57852a9adf7cfd05c7ae",
    "uten skilte_seg_ut_andre": "d665cb2805089fbbcc8c40e96c4b18175b0d967a1492c508197df237d4594c2b",
    "uten mest": "49934d14b1fc313221069f85bb5cf25bbb6d4ac523deb0ca7447403e2ea00c34",
    # TH3 (gruppens svar 23.12 kl. 21:36): de tre nye grunnlagene, regnet på
    # grenen for 4.5 etter koden.
    "en retning med 0": "84abe7923a46f204cc8a881789111c27dd2549c15eca803f4d6f60e391ed6cff",
    "uten hovedindeksen": "328671a88d90736af77828f6d886c9293621abf879946a3a3a7cbcdf7bb1b906",
    "uten bedre_enn_indeksen": "e86d98c0f7dde82b103483b6a0f343fce3f4dc966bfdb341f023190d31d74286",
}


def _grunnlagene() -> dict[str, dict]:
    ut = {"DAGEN": DAGEN, "DAGEN_MED_ALT": DAGEN_MED_ALT}
    for felt in (
        "skilte_seg_ut_vanlig",
        "hovedindeksen_uka",
        "bransje_mest_opp",
        "bransje_mest_ned",
        "skilte_seg_ut_navn",
        "skilte_seg_ut_andre",
    ):
        ut[f"uten {felt}"] = uten(DAGEN_MED_ALT, felt)
    ut["uten mest"] = uten(DAGEN_MED_ALT, "bransje_mest_opp", "bransje_mest_ned")
    # TH3 (gruppens svar 23.12 kl. 21:36): veiene som er nye i dag-6.
    from test_retningssetningen_4_5 import GRUNNLAGENE

    ut["en retning med 0"] = GRUNNLAGENE["AK2"]
    ut["uten hovedindeksen"] = uten(DAGEN_MED_ALT, "hovedindeksen")
    ut["uten bedre_enn_indeksen"] = uten(DAGEN_MED_ALT, "bedre_enn_indeksen", "med_kurs")
    return ut


class TestPrompten:
    def test_prompten_for_dag_6_er_laast(self):
        """AK1: ville feilet hvis rettingene i ki_dagen.py (BL2, ECH2) endret
        prompten, så versjonen dag-5 ikke lenger skilte prøvene.

        Rettet 2026-12-23 (story 4.5): prompten er endret for dag-6, og
        PROMPTENE er regnet ut på nytt for dag-6. Testen låser nå at koden i
        ki_dagen.py kan endres uten at prompten for dag-6 endres.

        Rettet 2026-12-23 (TH3, gruppens svar kl. 21:36): het
        test_prompten_er_den_samme_som_paa_main, og har fått grunnlagene med
        en retning med 0, uten hovedindeksen og uten «bedre enn indeksen»."""
        from ki_dagen import DAGSPROMPTVERSJON

        assert DAGSPROMPTVERSJON == "dag-6"
        for navn, g in _grunnlagene().items():
            assert hashlib.sha256(lag_dagsprompt(g).encode("utf-8")).hexdigest() == PROMPTENE[navn], navn

    def test_ech2_et_feltnavn_i_bransjen_tar_ikke_ut_setningen(self):
        """ECH2: ville feilet på main, der reglene() tok ut linjene etter at
        setningene var satt inn, så en setning med teksten til et felt som
        mangler, ble tatt ut sammen med feltet."""
        g = {**uten(DAGEN_MED_ALT, "hovedindeksen_uka"), "bransje_mest_opp": "energi - hovedindeksen_uka: x"}
        setning = setning_om_mest_opp(g)
        assert "- hovedindeksen_uka:" in setning
        regler = reglene(g)
        assert f"  - «{setning}»\n" in regler, regler
        assert "\n- hovedindeksen_uka:" not in regler

    def test_bl2_kommentarene_uten_norske_bokstaver(self):
        """BL2: kommentarene og docstringen øverst i ki_dagen.py skriver uten
        æ, ø og å, som fila ellers. Det som står i «…», er sitater fra tekstene
        og står som de er. Ville feilet på main, der «prøve» sto to steder."""
        import ast
        import io
        import tokenize

        import ki_dagen

        kilde = (ROT / "src" / "ki_dagen.py").read_text(encoding="utf-8")
        kommentarer = [
            t.string for t in tokenize.generate_tokens(io.StringIO(kilde).readline) if t.type == tokenize.COMMENT
        ]
        assert kommentarer and ki_dagen.__doc__ == ast.get_docstring(ast.parse(kilde), clean=False)
        funn = [
            linje
            for linje in [*kommentarer, *ki_dagen.__doc__.split("\n")]
            if re.search(r"[æøåÆØÅ]", re.sub(r"«[^»]*»", "", linje))
        ]
        assert funn == [], funn


class TestReglene:
    def test_th1_ingen_plassholder_eller_tom_linje_igjen(self):
        """TH1: for alle grunnlagene står ingen {…} igjen i reglene, og lista
        over formene har ingen tom linje der en setning er tatt ut."""
        for navn, g in _grunnlagene().items():
            regler = reglene(g)
            assert not re.search(r"\{\w+\}", regler), navn
            formene = regler.split("Regler for teksten:\n", 1)[1]
            assert "\n\n" not in formene.rstrip("\n"), navn


class TestReserveteksten:
    def test_th2_ikke_i_demoen(self, demoen):  # noqa: F811
        """TH2: demoen har ingen reservetekst, så avsnittet om den står ikke
        der, verken på forsiden eller på aksjesiden."""
        forsiden = demoen.get("/").data.decode("utf-8")
        aksjen = re.search(r'href="(/aksje/[A-Z0-9-]+)', forsiden)[1]
        for adresse in ("/", aksjen):
            svar = demoen.get(adresse)
            assert svar.status_code == 200, adresse
            assert RESERVE_I_HJELPEN not in svar.data.decode("utf-8"), adresse

    def test_th3_hjelpen_siterer_konstanten(self):
        """TH3: ville feilet hvis docs/hjelp.md og RESERVE_I_HJELPEN gled fra
        hverandre."""
        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert f"«{RESERVE_I_HJELPEN}»" in hjelpen


# --- b) Dagteksten deles i bolker --------------------------------------------


def _bransjene(oppsett) -> list[str]:
    return [l.tekst for d in oppsett.deler if d.overskrift == BRANSJENE for l in d.linjer]


class TestDelingen:
    START = (
        "Hovedindeksen falt tirsdag. 9 av 15 aksjer gjorde det bedre enn indeksen. "
        "4 skilte seg ut: 2 med positiv retning, 1 negativ og 1 blandet. "
    )

    def test_stor_forbokstav_i_bransjen(self):
        """AK2: ville feilet på main, der delingen bare godtok små bokstaver,
        så teksten sto som én tekst. Navnet vises med liten forbokstav."""
        oppsett = dagens_oppsett(self.START + "I Energi steg 3 av 4 aksjer.")
        assert oppsett is not None
        assert _bransjene(oppsett) == ["I energi steg 3 av 4 aksjer."]

    def test_stor_forbokstav_i_snittet(self):
        from ki_dagen import AV_BRANSJENE

        oppsett = dagens_oppsett(self.START + f"I snitt steg Sjømat mest {AV_BRANSJENE}.")
        assert oppsett is not None
        assert _bransjene(oppsett) == [f"I snitt steg sjømat mest {AV_BRANSJENE}."]

    def test_smaa_bokstaver_som_foer(self):
        oppsett = dagens_oppsett(self.START + "I energi steg 3 av 4 aksjer.")
        assert oppsett is not None and _bransjene(oppsett) == ["I energi steg 3 av 4 aksjer."]


class TestNullRetning:
    G = {
        **DAGEN,
        "skilte_seg_ut": 3,
        "skilte_seg_ut_positiv": 2,
        "skilte_seg_ut_negativ": 1,
        "skilte_seg_ut_blandet": 0,
    }

    def test_reserveteksten_bestaar(self):
        tekst = tekst_om_dagen(self.G)
        assert "0 blandet" not in tekst
        assert kontroller_dagen(tekst, self.G).besto, kontroller_dagen(tekst, self.G).grunn

    @pytest.mark.parametrize(
        "ledd",
        ["2 med positiv retning, 1 negativ og 0 blandet", "2 med positiv retning, 0 blandet og 1 negativ"],
    )
    def test_null_stoppes_med_egen_grunn(self, ledd):
        """AK2: ville feilet på main, der «0 blandet» besto fordi tallet stemte
        med grunnlaget. Reglene sier at bare retninger med minst én aksje tas med."""
        tekst = tekst_om_dagen(self.G).replace("2 med positiv retning og 1 negativ", ledd)
        assert ledd in tekst
        svar = kontroller_dagen(tekst, self.G)
        assert not svar.besto
        assert any("uten aksjer" in g for g in svar.grunner), svar.grunner

    @pytest.mark.parametrize("retning", ["positiv", "negativ"])
    def test_null_i_de_andre_retningene(self, retning):
        """Gjennomgangen (TH3): AK2 sier «0 negativ». Grunnlaget har 0 i
        retningen, så bare regelen om «uten aksjer» kan stoppe teksten."""
        andre = "negativ" if retning == "positiv" else "positiv"
        g = {
            **DAGEN,
            "skilte_seg_ut": 3,
            f"skilte_seg_ut_{retning}": 0,
            f"skilte_seg_ut_{andre}": 2,
            "skilte_seg_ut_blandet": 1,
        }
        tekst = tekst_om_dagen(g)
        assert kontroller_dagen(tekst, g).besto, kontroller_dagen(tekst, g).grunn
        ledd = f"0 {retning}"
        tekst = tekst.replace("1 blandet", f"{ledd} og 1 blandet", 1)
        assert ledd in tekst, tekst
        svar = kontroller_dagen(tekst, g)
        assert not svar.besto
        assert any(f"«{ledd}», en retning uten aksjer" in gr for gr in svar.grunner), svar.grunner


# --- d) Dagen ved endringen ---------------------------------------------------


class TestKortDag:
    @pytest.mark.parametrize(
        "dag, tekst",
        [
            (date(2026, 12, 14), "man 14.12"),
            (date(2026, 12, 15), "tir 15.12"),
            (date(2026, 12, 16), "ons 16.12"),
            (date(2026, 12, 17), "tor 17.12"),
            (date(2026, 12, 18), "fre 18.12"),
            (date(2026, 12, 19), "lør 19.12"),
            (date(2026, 12, 20), "søn 20.12"),
            (date(2025, 1, 2), "tor 02.01"),
        ],
    )
    def test_ukedag_og_dato(self, dag, tekst):
        """Regel 21: én funksjon i tallformat.py, tre bokstaver og dd.mm."""
        from tallformat import kort_dag

        assert kort_dag(dag) == tekst


class TestDagenVedEndringen:
    def test_raden_med_eldre_dag(self, klient_periode):
        """AK3: ville feilet på main, der endringen sto uten dagen. «siste
        kurs …» står som før, og en rad med tabellens dag har ingen dag."""
        egen_dag.TestEgenDag._basen_med_en_eldre_dag()
        for adresse in ("/", "/min-liste?vis=alle", "/min-liste?vis=alle&periode=1-uke"):
            html = _side(klient_periode, adresse)
            kog = _rad(html, "KOG")[1]
            assert "(tor 08.10)" in kog, (adresse, kog)
            assert "siste kurs torsdag 08.10" in kog, adresse
            assert "(fre 09.10)" not in html and "(tor" not in _rad(html, "EQNR")[1], adresse

    def test_ikke_ved_velg_dag_eller_en_periode(self, klient_periode):
        """Ved «Velg dag» er hver rad dagen, og ved en periode gjelder
        endringen perioden."""
        egen_dag.TestEgenDag._basen_med_en_eldre_dag()
        for adresse in ("/?periode=velg&dag=2026-10-07", "/?periode=1-uke"):
            assert "(tor 08.10)" not in _side(klient_periode, adresse), adresse

    def test_bare_i_cellen_for_endringen(self, klient_periode):
        """Dagen står i cellen for endringen, etter tallet."""
        egen_dag.TestEgenDag._basen_med_en_eldre_dag()
        html = _side(klient_periode, "/")
        rad = next(r for r in re.split(r"(?=<tr[ >])", html) if 'href="/aksje/KOG"' in r)
        celler = re.findall(r"<td[^>]*>(.*?)</td>", rad, re.S)
        assert "(tor 08.10)" in celler[2] and "%" in celler[2].split("(tor 08.10)")[0], celler[2]


@pytest.fixture
def klient_periode(monkeypatch):
    """Som i test_periodevalget_min_liste_boersometer.py: klokka 12.10, ikke i Docker."""
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 12, 12, 0, tzinfo=timezone.utc))
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.delenv(app_modul.I_DEMO, raising=False)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


# --- e) Banneret sier dagen ---------------------------------------------------


def _banneret(klient_) -> str:
    side = klient_.get("/").data.decode("utf-8")
    return side.split('<p class="venter-melding" role="status">', 1)[1].split("</p>", 1)[0]


class TestBanneret:
    @staticmethod
    def _en_endring():
        with sqlite3.connect(lagring_sqlite.BASE_STI) as t:
            symbol = t.execute("SELECT symbol FROM aksje LIMIT 1").fetchone()[0]
            t.execute(
                "INSERT INTO oenske (handling, symbol, laget) VALUES ('fjern', ?, '2026-10-13T12:00:00+00:00')",
                (symbol,),
            )

    @pytest.mark.parametrize(
        "klokka, dagen",
        [
            (datetime(2026, 10, 17, 12, 0, tzinfo=timezone.utc), "mandag etter kl. 22"),
            (datetime(2026, 10, 18, 12, 0, tzinfo=timezone.utc), "i morgen etter kl. 22"),
            (datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc), "i kveld etter kl. 22"),
            # Story 2.28 del 2 (AK14): kl. 23:45 i Oslo, om sommeren og 23.12.
            (datetime(2026, 10, 13, 21, 45, tzinfo=timezone.utc), "i morgen etter kl. 22"),
            (datetime(2026, 12, 23, 22, 45, tzinfo=timezone.utc), "mandag 28.12 etter kl. 22"),
        ],
    )
    def test_dagen_i_banneret(self, ekte, monkeypatch, klokka, dagen):  # noqa: F811
        """AK4: ville feilet på main, der banneret sa «etter kl. 22» også en
        lørdag og en søndag."""
        monkeypatch.setattr(app_modul, "naa", lambda: klokka)
        self._en_endring()
        assert _banneret(ekte) == f"1 endring i lista venter på hentingen {dagen}."

    def test_hjelpen_sier_det_koden_gjoer(self):
        """Gjennomgangen (AK2–AK4, gruppens svar 21.12 kl. 17:51 og 18:03):
        hjelpen sier formene banneret har, etter oensket_hentes_tekst (tilfellene
        står i TestDagen i test_statusene_9_27.py), dagen i parentes (d) og den
        ene lista på «Er du sikker?» (h). Ville feilet med den gamle teksten
        «… venter på hentingen etter kl. 22.»."""
        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "venter på hentingen etter kl. 22." not in hjelpen
        # Rettet 2026-12-23 (story 2.28 del 2, AK14): var «hele dagen til midnatt».
        assert "«1 endring i lista venter på hentingen i kveld etter kl. 22.» til kl. 23:45" in hjelpen
        assert "«mandag 28.12 etter kl. 22»" in hjelpen and "til midnatt, også etter kl. 22" not in hjelpen
        # Rettet 2026-12-26 (story 2.28 del 2, gjennomgangen BL1, svaret 24.12 kl. 23:20):
        # statusen sier neste børsdag fra kl. 23:45, ikke «i kveld» til midnatt.
        assert "selv om statusen sier «i kveld» til midnatt" not in hjelpen
        assert "tas først neste børsdag, som statusen sier fra kl. 23:45." in hjelpen
        # Gjennomgangen BL3: «kan hentes nå» bare når kallene er sjekket og rekker.
        assert "står det også «kan hentes nå», men bare når kallene er sjekket og rekker." in hjelpen
        # Gjennomgangen BL2 (svar 3a): «Tatt inn …» sier «i morgen» fra kl. 23:45.
        assert (
            "og fra dagen etter «i kveld etter kl. 22» til kl. 23:45 og «i morgen etter kl. 22» etter det," in hjelpen
        )
        assert "«mandag etter kl. 22» lørdag og «i morgen etter kl. 22» søndag" in hjelpen
        assert "alltid med «i kveld etter kl. 22» og «(Demoen henter ikke.)» til slutt" in hjelpen
        assert "og dagen i parentes etter endringen" in hjelpen
        assert "Dagen i parentes står ikke når du har valgt en dag i datofeltet" in hjelpen
        assert "«kommer inn», «blir stående» eller «fjernes»" in hjelpen

    @pytest.mark.parametrize("dag", [17, 18])
    def test_demoen_sier_i_kveld_ogsaa_i_helgen(self, demoen, monkeypatch, dag):  # noqa: F811
        """Gjennomgangen (TH2): ville feilet hvis demoen fikk dagen fra
        kalenderen en lørdag eller søndag. Demoen henter ikke, og sier «i kveld»
        fast, som de andre stedene."""
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, dag, 12, 0, tzinfo=timezone.utc))
        with sqlite3.connect(app_modul.demo_sti()) as t:
            t.execute(
                "INSERT INTO oenske (handling, symbol, laget) VALUES ('fjern', 'BRFE', '2026-10-13T12:00:00+00:00')"
            )
        assert _banneret(demoen) == "1 endring i lista venter på hentingen i kveld etter kl. 22. (Demoen henter ikke.)"


# --- f) «Den siste måneden» ---------------------------------------------------


class TestSisteMaaned:
    def test_egen_bolk_etter_de_siste_20(self):
        """AK5: ville feilet på main, der setningen sto under «De siste 20
        børsdagene»."""
        tekst = tekst_om_aksjen(AKSJEN_MED_ALT, ordlyd_om_hovedindeksen(AKSJEN_MED_ALT))
        oppsett = aksjens_oppsett(tekst)
        assert oppsett is not None, tekst
        overskrifter = [d.overskrift for d in oppsett.deler]
        assert "Den siste måneden" in overskrifter, overskrifter
        assert overskrifter.index("Den siste måneden") == overskrifter.index(SISTE_20_OVERSKRIFT) + 1
        maaneden = next(d for d in oppsett.deler if d.overskrift == "Den siste måneden")
        assert [l.tekst for l in maaneden.linjer] == ["Den siste måneden skiftet retningen 2 ganger."]
        siste_20 = next(d for d in oppsett.deler if d.overskrift == SISTE_20_OVERSKRIFT)
        assert all("siste måneden" not in l.tekst for l in siste_20.linjer)

    def test_hjelpen_og_prd_nevner_bolken(self):
        hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "«De siste 20 børsdagene», med retningene som merker, «Den siste måneden»" in hjelpen
        prd = next((ROT / "_bmad-output" / "planning-artifacts" / "prds").rglob("prd.md")).read_text(encoding="utf-8")
        assert "«Den siste måneden»" in prd


# --- g) Appens navn i «Er du sikker?» ----------------------------------------


def _aksje(t, symbol, navn, sektor, inn=None, ut=None):
    t.execute(
        "INSERT INTO aksje (symbol, ticker, navn, sektor, inn, ut) VALUES (?, ?, ?, ?, ?, ?)",
        (symbol, f"{symbol}.OL", navn, sektor, inn, ut),
    )


class TestNavnet:
    def test_maalt_aksje_som_appen_har_fulgt(self, tmp_path):
        """AK6: ville feilet på main, der navnet kom fra børslista («Var
        Energi»), ikke fra appen («Vår Energi»).

        VARX, fordi VAR står i aksje fra 0003_aksje.sql, og en aksje settes
        ikke inn på nytt (utløseren aksje_erstattes_ikke_insert)."""
        base = tmp_path / "ose.db"
        med_boersen(base, [("VARX", "Var Energi ASA"), ("NYA", "Ny Aksje ASA")])
        t = aapne_base(base)
        try:
            with t:
                _aksje(t, "VARX", "Vår Energi", "Energi", inn="2026-01-05", ut="2026-02-02")
        finally:
            t.close()
        maal(base, [("VARX", 9e8), ("NYA", 8e8)])
        t = aapne_base(base)
        try:
            navnene = {s: n for s, n, _, _ in ferdige_lister._radene(t)}
        finally:
            t.close()
        assert navnene["VARX"] == "Vår Energi"
        assert navnene["NYA"] == "Ny Aksje"

    def test_aksje_i_lista(self, tmp_path):
        """AK6: også for en aksje i lista, med medianen regnet av kursene."""
        base = tmp_path / "ose.db"
        med_boersen(base, [("DNOX", "Dno ASA")])
        t = aapne_base(base)
        try:
            with t:
                _aksje(t, "DNOX", "DNO", "Energi", inn="2026-09-01")
                t.executemany(
                    "INSERT INTO kurs (symbol, dato, slutt, justert_slutt, volum) VALUES (?, ?, 10, 10, 1000)",
                    [("DNOX", f"2026-10-{d:02d}") for d in range(5, 10)],
                )
            _, rader = ferdige_lister._aksjene_i_lista(t)
        finally:
            t.close()
        assert [(s, n) for s, n, *_ in rader] == [("DNOX", "DNO")]


# --- h) Én liste i «Er du sikker?» ----------------------------------------------


class TestEnListe:
    def _side(self, klient_, monkeypatch) -> str:
        mest = [Ferdigaksje("EQNR", "Equinor", 1e9, "Energi"), Ferdigaksje("NYA", "Ny Aksje", 9e8, "Kraft")]
        monkeypatch.setattr(ferdige_lister, "begge", lambda _t: ({}, mest))
        svar = klient_.get("/ferdig-liste?liste=mest-omsatte")
        assert svar.status_code == 200
        return svar.data.decode("utf-8")

    def test_en_linje_per_aksje(self, klient, monkeypatch):  # noqa: F811
        """AK7: ville feilet på main, der aksjene som fjernes, sto i en egen
        liste over «Lista etter neste henting». Lista etter byttet først, så
        de som fjernes, i rekkefølgen de har i lista nå."""
        side = self._side(klient, monkeypatch)
        lista = re.search(r'<ol class="ferdig-liste">(.*?)</ol>', side, re.S)
        assert lista, side
        linjer = re.findall(r'<li class="([^"]+)">(.*?)</li>', lista[1], re.S)
        t = aapne_base(lagring_sqlite.BASE_STI)
        try:
            naa = [s for (s,) in t.execute("SELECT symbol FROM aksje WHERE ut IS NULL")]
        finally:
            t.close()
        symboler = [re.search(r'<span class="linje">([A-Z0-9-]+)', l)[1] for _, l in linjer]
        fjernes = [s for s in naa if s != "EQNR"]
        assert symboler[:2] == ["EQNR", "NYA"], symboler
        assert sorted(symboler[2:]) == sorted(fjernes) and len(symboler) == 2 + len(fjernes)
        assert [k for k, _ in linjer] == ["blir-staaende", "kommer-inn"] + ["fjernes"] * len(fjernes)
        for klasse, l in linjer:
            ord_ = {"blir-staaende": "blir stående", "kommer-inn": "kommer inn", "fjernes": "fjernes"}[klasse]
            assert f'<span class="endringen">{ord_}</span>' in l, l
        assert "Lista etter neste henting:" not in side and "Disse fjernes:" not in side

    def test_de_som_fjernes_i_rekkefoelgen_i_lista_naa(self, klient, monkeypatch):  # noqa: F811
        side = self._side(klient, monkeypatch)
        lista = re.search(r'<ol class="ferdig-liste">(.*?)</ol>', side, re.S)[1]
        fjernes = re.findall(r'<li class="fjernes">.*?<span class="linje">([A-Z0-9-]+)', lista, re.S)
        lager = Valglager(aapne_base(lagring_sqlite.BASE_STI), lambda: datetime(2026, 9, 23, 12, 0).astimezone())
        try:
            naa = [a.symbol for a in lager.i_lista()]
        finally:
            lager._t.close()
        assert fjernes == [s for s in naa if s != "EQNR"], (fjernes, naa)

    def test_innledningen_sier_antallene(self, klient, monkeypatch):  # noqa: F811
        side = self._side(klient, monkeypatch)
        fjernes = len(re.findall(r'<li class="fjernes">', side))
        assert fjernes > 1
        assert f"ved neste henting: 1 kommer inn, {fjernes} fjernes og 1 blir stående." in side, side

    def test_appens_navn_i_lista(self, klient, monkeypatch):  # noqa: F811
        """AK6 på siden: ville feilet på main, der navnet fra børslista sto.

        Gjennomgangen (TH1): var en test med begge() byttet ut, som ga navnet
        selv og ikke kunne feile. Nå leser siden de målte aksjene fra basen:
        VARX står i børslista som «Var Energi ASA» og i aksje som «Vår Energi»."""
        t = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with t:
                t.execute("INSERT INTO boersliste (kode, navn) VALUES ('VARX', 'Var Energi ASA')")
                _aksje(t, "VARX", "Vår Energi", "Energi", inn="2026-01-05", ut="2026-02-02")
        finally:
            t.close()
        maal(lagring_sqlite.BASE_STI, [("VARX", 9e12)])
        side = klient.get("/ferdig-liste?liste=mest-omsatte").data.decode("utf-8")
        lista = re.search(r'<ol class="ferdig-liste">(.*?)</ol>', side, re.S)[1]
        linja = next(l for l in re.findall(r"<li[^>]*>(.*?)</li>", lista, re.S) if ">VARX" in l)
        assert '<span class="navn">Vår Energi</span>' in linja, linja

    def test_de_som_fjernes_uten_nummer(self):
        """Gjennomgangen (ECH2, gruppens svar 21.12 kl. 17:51): de som fjernes,
        står til slutt i den samme lista uten nummer, så nummereringen gjelder
        lista etter byttet. Ville feilet uten regelen i stil.css."""
        css = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        assert ":where(.side-oversikt) ol.ferdig-liste li.fjernes { list-style: none; }" in css

    def test_ordene_og_klassene_ett_sted(self):
        """Gjennomgangen (BL1): ordet, klassen og om aksjen fjernes står ett
        sted (app.py), og malen har ingen av ordene skrevet inn selv. Ordene og
        klassene er de samme som før."""
        assert app_modul.KLASSENE == {
            "blir stående": "blir-staaende",
            "kommer inn": "kommer-inn",
            "fjernes": "fjernes",
        }
        linje = app_modul.Ferdiglinje(None, app_modul.FJERNES)
        assert linje.klasse == "fjernes" and linje.fjernes
        assert not app_modul.Ferdiglinje(None, app_modul.KOMMER_INN).fjernes
        malen = (ROT / "src" / "templates" / "ferdig_liste.html").read_text(encoding="utf-8")
        koden = re.sub(r"\{#.*?#\}", "", malen, flags=re.S)
        for ord_ in ('"fjernes"', '"kommer inn"', '"blir stående"', '"blir-staaende"', '"kommer-inn"'):
            assert ord_ not in koden, ord_


class TestBareDelerSomIkkeErNull:
    """Gruppens svar 21.12 kl. 17:31: innledningen tar bare med delene som
    ikke er 0, i rekkefølgen «kommer inn», «fjernes», «blir stående», bundet
    med med_og. Ville feilet med «0 …» i teksten, eller en annen rekkefølge."""

    @pytest.mark.parametrize(
        ("inn", "ut", "staar", "ventet"),
        [
            (2, 3, 13, "2 kommer inn, 3 fjernes og 13 blir stående"),
            (2, 15, 0, "2 kommer inn og 15 fjernes"),
            (18, 0, 0, "18 kommer inn"),
            (0, 2, 16, "2 fjernes og 16 blir stående"),
            (0, 0, 18, "18 blir stående"),
        ],
    )
    def test_de_fem_tilfellene(self, inn, ut, staar, ventet):
        endringene = [app_modul.BLIR_STAAENDE] * staar + [app_modul.KOMMER_INN] * inn + [app_modul.FJERNES] * ut
        tekst = app_modul.endringene_i_lista(endringene)
        assert tekst == ventet
        assert not re.search(r"(?<!\d)0 ", tekst)

    def test_tom_liste(self):
        assert app_modul.endringene_i_lista([]) == ""

    def test_aldri_0_paa_siden(self, klient, monkeypatch):  # noqa: F811
        """På siden: når den ferdige lista er lista nå, blir alle stående, så
        «kommer inn» og «fjernes» står ikke, og ingen «0 »."""
        t = aapne_base(lagring_sqlite.BASE_STI)
        try:
            naa = list(t.execute("SELECT symbol, navn FROM aksje WHERE ut IS NULL"))
        finally:
            t.close()
        mest = [Ferdigaksje(s, n, 1e9 - i, "Energi") for i, (s, n) in enumerate(naa)]
        monkeypatch.setattr(ferdige_lister, "begge", lambda _t: ({}, mest))
        side = klient.get("/ferdig-liste?liste=mest-omsatte").data.decode("utf-8")
        foer = re.search(r'<p class="foer-knappen">(.*?)</p>', side, re.S)[1]
        assert f"ved neste henting: {len(naa)} blir stående." in foer, foer
        assert not re.search(r"(?<!\d)0 ", foer), foer
