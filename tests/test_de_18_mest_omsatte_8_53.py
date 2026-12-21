"""Story 8.53: «De 18 mest omsatte», og linja om Min liste med setningen før
lista (gruppens svar 20.12 kl. 21:20 og 21:23, spec-en godkjent kl. 21:33).

Del A: den ferdige lista over de mest omsatte har like mange aksjer som taket
i appen (valg.TAK), og navnet sier antallet. Regelen for hvilke aksjer som er
med, er ellers den fra 8.28.

Del B: linja om Min liste under «Børsdagen kort fortalt» er en hel setning før
lista: «Denne aksjen i Min liste skilte seg ut: …» eller «Disse aksjene i Min
liste skilte seg ut: …». Delt opp med navnene én per linje står ingen tekst
etter siste navn. Teksten for ingen er uendret.

Hver test lager sin egen base under tmp_path (regel 22), og ingen test gjør
nettkall (AD-8).
"""

import inspect
import io
import re
import shutil
import tokenize
from datetime import date, datetime, timezone
from pathlib import Path

import pytest
from flask import render_template_string

import app as app_modul
import ferdige_lister
import lagring_sqlite
import valg
from dagsgrunnlag import min_liste_linje
from ki_oppsett import min_liste_oppsett
from lagring_sqlite import SqliteNotatlager, aapne_base, demo_sti
from signalberegning import STANDARD
from test_de_15_mest_omsatte_8_28 import TJUE, _base
from test_ferdige_lister import demoklient, maal  # noqa: F401  (fiksturen)
from test_ki_dagen import TEKSTEN, fast_klokke, forsiden_med, html  # noqa: F401
from test_ki_dagen import klient as ekte_klient  # noqa: F401
from test_rikere_ki_tekster_tillegg import LISTA
from test_rikere_ki_tekster_tillegg import vurdering as _vurdering
from test_valg import klient, med_boersen, stier  # noqa: F401  (fiksturene)
from test_vis_meg_rundt_8_26 import mal  # noqa: F401  (fiksturen)
from valg import TAK, Valglager

# Som TestMinListe.VURDERINGER i test_rikere_ki_tekster_tillegg.py.
VURDERINGER = {"S0": _vurdering(2, "Positiv"), "S1": _vurdering(3, "Negativ"), "S2": _vurdering(1, "Positiv")}
EN = "Denne aksjen i Min liste skilte seg ut:"
FLERE = "Disse aksjene i Min liste skilte seg ut:"


# --- Del A: «De 18 mest omsatte» ---------------------------------------------


class TestLista:
    def test_like_mange_som_taket(self):
        """Ville feilet med 15, eller med et eget tall som kunne gli fra taket."""
        assert TAK == 18
        # Gjennomgangen (TH1): funksjoner som leser valg.TAK, ikke konstanter.
        assert ferdige_lister.mest_omsatte_antall() == TAK
        assert ferdige_lister.mest_omsatte_navn() == "De 18 mest omsatte"
        assert ferdige_lister.MEST_OMSATTE_NOEKKEL == "mest-omsatte"

    def test_de_18_foerste_av_20_maalte(self, tmp_path, monkeypatch):
        """Ville feilet med 15 (M16–M18 manglet), eller hvis regelen fra 8.28
        var endret: høyest omsetning først. M19 og M20 faller utenfor taket
        uansett, så bransjen prøves i testen under."""
        lista = ferdige_lister.mest_omsatte(aapne_base(_base(tmp_path, monkeypatch)))
        assert [a.symbol for a in lista] == [k for k, _ in TJUE[:18]]
        assert [a.median for a in lista] == sorted((a.median for a in lista), reverse=True)

    def test_uten_bransje_midt_i_lista_gir_plass_til_neste(self, tmp_path, monkeypatch):
        """Gjennomgangen (TH2): ville feilet hvis lista ble kuttet ved taket
        før aksjene uten bransje ble tatt ut, så M05 uten bransje ga 17 og
        ikke M19."""
        base = _base(tmp_path, monkeypatch)
        monkeypatch.delitem(ferdige_lister.BRANSJE, "M05")
        lista = ferdige_lister.mest_omsatte(aapne_base(base))
        forventet = [k for k, _ in TJUE[:19] if k != "M05"]
        assert len(forventet) == 18
        assert [a.symbol for a in lista] == forventet

    def test_faerre_maalte_gir_dem_som_finnes(self, tmp_path, monkeypatch):
        """Ville feilet hvis lista krevde 18 målte aksjer for å vises."""
        base = tmp_path / "ose.db"
        med_boersen(base, TJUE[:3])
        monkeypatch.setattr(ferdige_lister, "BRANSJE", {"M01": "Kraft", "M02": "Helse", "M03": "Energi"})
        maal(base, [("M01", 9e6), ("M02", 8e6), ("M03", 7e6)])
        assert [a.symbol for a in ferdige_lister.mest_omsatte(aapne_base(base))] == ["M01", "M02", "M03"]


class TestSidene:
    @staticmethod
    def _maalt(monkeypatch):
        maal(lagring_sqlite.BASE_STI, [("NYA", 50e6), ("NYB", 2e6)])
        monkeypatch.setattr(ferdige_lister, "BRANSJE", {"NYA": "Kraft", "NYB": "Helse"})

    def test_knappen_har_det_nye_navnet(self, klient, monkeypatch):  # noqa: F811
        """Ville feilet hvis knappen i Min liste sa «De 15 mest omsatte»."""
        self._maalt(monkeypatch)
        side = klient.get("/min-liste").data.decode("utf-8")
        assert (
            '<a class="knapp ferdigknapp" href="/ferdig-liste?liste=mest-omsatte">De 18 mest omsatte '
            '<span class="antall">2</span>'
        ) in side
        assert "De 15 mest omsatte" not in side

    def test_er_du_sikker_har_det_nye_navnet(self, klient, monkeypatch):  # noqa: F811
        """Ville feilet hvis tittelen på «Er du sikker?» sa 15."""
        self._maalt(monkeypatch)
        side = klient.get("/ferdig-liste?liste=mest-omsatte").data.decode("utf-8")
        assert "<title>Er du sikker? De 18 mest omsatte — OSE Signal</title>" in side
        assert "De 15 mest omsatte" not in side

    def test_demoen_har_det_nye_navnet(self, demoklient):  # noqa: F811
        """Likt i demoen: ville feilet hvis demoen sa 15, eller hadde flere
        aksjer i lista enn taket."""
        side, _ = demoklient
        html_ = side.get("/min-liste").data.decode("utf-8")
        treff = re.search(r'De 18 mest omsatte <span class="antall">(\d+)</span>', html_)
        assert treff and 0 < int(treff[1]) <= TAK, html_
        assert "De 15 mest omsatte" not in html_


SRC = Path(__file__).resolve().parent.parent / "src"


def _uten_kommentarer(sti: Path) -> str:
    """Teksten i fila uten kommentarene: # i Python, {# #} og <!-- --> i
    malene, /* */ og // i JS og CSS. Kommentarene sier «(8.53: var 15)», og
    de vises ikke."""
    tekst = sti.read_text(encoding="utf-8")
    if sti.suffix == ".py":
        tokens = tokenize.generate_tokens(io.StringIO(tekst).readline)
        return " ".join(t.string for t in tokens if t.type != tokenize.COMMENT)
    tekst = re.sub(r"\{#.*?#\}", " ", tekst, flags=re.S)
    tekst = re.sub(r"<!--.*?-->", " ", tekst, flags=re.S)
    if sti.suffix in (".js", ".css"):
        tekst = re.sub(r"/\*.*?\*/", " ", tekst, flags=re.S)
        tekst = re.sub(r"(?<![:\\])//[^\n]*", " ", tekst)
    return tekst


class TestIkkeForHaand:
    """Gruppens svar 20.12 kl. 23:34 på TH1 i gjennomgangen."""

    def test_a_ingen_fil_i_src_har_antallet_skrevet_inn(self):
        """a) Ville feilet hvis en mal eller fil i src/ hadde «18 mest
        omsatte», eller et annet tall foran «mest omsatte», skrevet inn for
        hånd, eller hvis lista i ferdige_lister.py ble kuttet med et tall i
        stedet for taket. Bare mest_omsatte_navn() lager navnet."""
        filer = [p for p in SRC.rglob("*") if p.suffix in (".py", ".html", ".js", ".css", ".json")]
        assert any(p.name == "ferdige_lister.py" for p in filer)
        funn = [
            f"{p.relative_to(SRC)}: {treff}"
            for p in filer
            for treff in re.findall(r"\b\d+ mest omsatte", _uten_kommentarer(p), flags=re.I)
        ]
        assert funn == [], funn
        kilde = _uten_kommentarer(SRC / "ferdige_lister.py")
        assert not re.search(r"\[\s*:\s*1[58]\s*\]", kilde), "lista kuttes med et tall"
        assert inspect.getsource(ferdige_lister.mest_omsatte_antall).rstrip().endswith("return valg.TAK")
        assert 'f"De {mest_omsatte_antall()} mest omsatte"' in inspect.getsource(ferdige_lister.mest_omsatte_navn)

    def test_b_taket_12_gir_de_12_mest_omsatte(self, klient, monkeypatch):  # noqa: F811
        """b) Ville feilet hvis knappen, tittelen eller lista sa 18 eller hadde
        18 aksjer når taket er 12 der appen leser det (valg.TAK), så navnet
        eller antallet var skrevet inn eller regnet én gang ved oppstart."""
        med_boersen(lagring_sqlite.BASE_STI, TJUE)
        bransjer = ("Energi", "Finans", "Sjømat", "Kraft")
        for i, (kode, _) in enumerate(TJUE):
            monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransjer[i % 4])
        maal(lagring_sqlite.BASE_STI, [(k, 1e9 * (100 - i)) for i, (k, _) in enumerate(TJUE)])
        monkeypatch.setattr(valg, "TAK", 12)
        side = klient.get("/min-liste").data.decode("utf-8")
        assert 'De 12 mest omsatte <span class="antall">12</span>' in side, side
        assert "De 18 mest omsatte" not in side
        side = klient.get("/ferdig-liste?liste=mest-omsatte").data.decode("utf-8")
        assert "<title>Er du sikker? De 12 mest omsatte — OSE Signal</title>" in side
        lista = re.search(r'<ol class="ferdig-liste">(.*?)</ol>', side, re.S)
        # Rettet 2026-12-21 (story 8.54, h, gruppens svar 20.12 kl. 21:57): lista har
        # også aksjene som fjernes, til slutt, så linjene uten «fjernes» telles. Var <li>.
        assert lista and len(re.findall(r'<li class="(?:kommer-inn|blir-staaende)">', lista[1])) == 12, side
        assert [k for k in re.findall(r'<span class="linje">(M\d\d)', lista[1])] == [k for k, _ in TJUE[:12]]


def _i_lista(base) -> set[str]:
    t = aapne_base(base)
    try:
        return {s for (s,) in t.execute("SELECT symbol FROM aksje WHERE ut IS NULL")}
    finally:
        t.close()


def _med_kort(base) -> set[str]:
    t = aapne_base(base)
    try:
        return {kort.notat.symbol for kort in SqliteNotatlager(t).alle_kort()}
    finally:
        t.close()


class TestByttHeleLista:
    def test_to_egne_gir_18_etter_neste_henting_og_kortene_ligger(self, klient, monkeypatch):  # noqa: F811
        """Gruppens svar 20.12 kl. 23:34: ville feilet hvis «Bytt hele lista»
        med «De 18 mest omsatte» og to egne aksjer i lista ga 20 fulgte etter
        neste henting, eller ikke de 18 fra lista, eller hvis notatkortene på
        aksjene som fjernes, ble slettet."""
        base = lagring_sqlite.BASE_STI
        # To egne aksjer i lista, tatt inn ved en henting, så lista er 15 + 2.
        lager = Valglager(aapne_base(base), lambda: datetime(2026, 9, 23, 12, 0).astimezone())
        for kode in ("NYA", "NYB"):
            lager.folg(kode, "Kraft")
        lager._t.close()
        t = aapne_base(base)
        try:
            valg.ta_i_bruk(t, date(2026, 9, 23))
        finally:
            t.close()
        foer = _i_lista(base)
        assert len(foer) == 17 and {"NYA", "NYB"} <= foer, foer
        # Et notatkort på hver av de 17.
        t = aapne_base(base)
        try:
            for symbol in sorted(foer):
                SqliteNotatlager(t).skriv(
                    symbol, date(2026, 9, 23), "Et notat", datetime(2026, 9, 23, 18, tzinfo=timezone.utc)
                )
        finally:
            t.close()
        assert _med_kort(base) == foer
        # 20 målte på hele børsen med høyere omsetning enn de 17, så lista er M01–M18.
        med_boersen(base, TJUE)
        bransjer = ("Energi", "Finans", "Sjømat", "Kraft")
        for i, (kode, _) in enumerate(TJUE):
            monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransjer[i % 4])
        maal(base, [(k, 1e12 * (100 - i)) for i, (k, _) in enumerate(TJUE)])
        t = aapne_base(base)
        try:
            ferdig = [a.symbol for a in ferdige_lister.mest_omsatte(t)]
        finally:
            t.close()
        assert ferdig == [k for k, _ in TJUE[:18]], ferdig
        svar = klient.post("/ferdig-liste", data={"liste": "mest-omsatte"})
        assert svar.status_code == 303
        t = aapne_base(base)
        try:
            valg.ta_i_bruk(t, date(2026, 9, 24))
        finally:
            t.close()
        etter = _i_lista(base)
        assert len(etter) == 18 and etter == set(ferdig), sorted(etter)
        assert _med_kort(base) == foer


# --- Del B: linja om Min liste ------------------------------------------------


class TestLinja:
    def test_en_aksje(self):
        """Ville feilet med den gamle formen «I Min liste skilte … seg ut.»."""
        assert min_liste_linje(LISTA, VURDERINGER, {"S0"}) == f"{EN} Alfa (2 av 3, positiv)."

    def test_to_aksjer(self):
        """Ville feilet med entall, eller med «seg ut.» etter lista."""
        assert (
            min_liste_linje(LISTA, VURDERINGER, {"S0", "S1", "S2"})
            == f"{FLERE} Bravo (3 av 3, negativ) og Alfa (2 av 3, positiv)."
        )

    def test_sju_aksjer_med_andre(self):
        """Ville feilet hvis «og 2 andre» ikke sto sist, før punktum."""
        alle = {a.symbol: _vurdering(2, "Positiv") for a in LISTA}
        linja = min_liste_linje(LISTA, alle, {a.symbol for a in LISTA})
        assert linja.startswith(f"{FLERE} ") and linja.endswith("Echo (2 av 3, positiv) og 2 andre.")
        assert "seg ut." not in linja

    def test_ingen_er_uendret(self):
        """Ville feilet hvis teksten for ingen ble endret."""
        assert min_liste_linje(LISTA, VURDERINGER, {"S2"}) == "Ingen av aksjene i Min liste skilte seg ut."


class TestOppsettet:
    def test_flere_med_setningen_foerst(self):
        """Ville feilet hvis lista ikke ble lest, eller hadde tekst etter siste navn."""
        linje = min_liste_oppsett(f"{FLERE} Bravo (3 av 3, negativ), Alfa (2 av 3, positiv) og 1 annen.")
        assert linje is not None
        assert linje.tekst == FLERE and linje.slutt == ""
        assert [(a.navn, a.styrke) for a in linje.aksjer] == [("Bravo", 3), ("Alfa", 2)]
        assert linje.andre == "1 annen"

    def test_en_med_setningen_foerst(self):
        linje = min_liste_oppsett(f"{EN} Alfa (2 av 3, positiv).")
        assert linje is not None and linje.tekst == EN and linje.slutt == ""
        assert [a.navn for a in linje.aksjer] == ["Alfa"] and linje.andre == ""

    def test_ingen_settes_ikke_opp(self):
        assert min_liste_oppsett("Ingen av aksjene i Min liste skilte seg ut.") is None

    def test_appen_og_oppsettet_er_enige(self):
        """Ville feilet hvis det min_liste_linje skriver, ikke kunne leses av
        min_liste_oppsett, med én, to og sju aksjer."""
        alle = {a.symbol: _vurdering(2, "Positiv") for a in LISTA}
        for vurderinger, merkede in (
            (VURDERINGER, {"S0"}),
            (VURDERINGER, {"S0", "S1"}),
            (alle, {a.symbol for a in LISTA}),
        ):
            linja = min_liste_linje(LISTA, vurderinger, merkede)
            assert min_liste_oppsett(linja) is not None, linja

    @pytest.mark.parametrize("andre", ["", "2 andre"])
    def test_ingenting_etter_siste_navn(self, andre):
        """Ville feilet hvis «seg ut.» eller annen tekst sto i det siste punktet."""
        tekst = (
            f"{FLERE} Bravo (3 av 3, negativ), Alfa (2 av 3, positiv) og {andre}."
            if andre
            else f"{FLERE} Bravo (3 av 3, negativ) og Alfa (2 av 3, positiv)."
        )
        linje = min_liste_oppsett(tekst)
        assert linje is not None, tekst
        with app_modul.app.test_request_context("/"):
            ut = render_template_string(
                '{% from "_ki_oppsett.html" import min_liste with context %}{{ min_liste(l) }}',
                l=linje,
                antall_sjekker=3,
                parametre=STANDARD,
            )
        assert f"<span>{FLERE}</span>" in ut, ut
        siste = re.findall(r"<li[^>]*>(.*?)</li>", ut, re.S)[-1]
        assert "seg ut" not in siste and not siste.rstrip().endswith("."), siste


@pytest.fixture
def demoen(mal, monkeypatch):  # noqa: F811
    """Demoen, som i test_vis_meg_rundt_8_26.py: fem aksjer merket fra start."""
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mal, sti)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


class TestSiden:
    def test_den_ekte_versjonen(self, ekte_klient):  # noqa: F811
        """Ville feilet hvis forsiden viste den gamle formen."""
        forsiden_med(TEKSTEN)
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            lagring_sqlite.SqliteMinlistelager(tilkobling).merk("EQNR")
        finally:
            tilkobling.close()
        side = html(ekte_klient)
        assert "min-liste-linje" in side
        assert "I Min liste skilte" not in side
        assert f"<span>{EN}</span>" in side or f"{EN} " in side

    def test_demoen(self, demoen):
        """Likt i demoen: ville feilet hvis demoen viste den gamle formen.
        Gjennomgangen (TH4): demoen har flere aksjer i Min liste som skilte
        seg ut, så linja må ha den nye formen for flere, ikke teksten for
        ingen, som er uendret."""
        side = demoen.get("/").data.decode("utf-8")
        assert "min-liste-linje" in side
        assert "I Min liste skilte" not in side
        linja = side.split('class="min-liste-linje"', 1)[1].split("Skrevet av appen.", 1)[0]
        assert f"<span>{FLERE}</span>" in linja, linja

    def test_knappen_i_demoen(self, demoen):
        """Gjennomgangen (TH4): ville feilet hvis knappen i demomodus sa 15,
        eller hadde flere aksjer enn taket. Demoen har minst 18 målte."""
        side = demoen.get("/min-liste").data.decode("utf-8")
        assert 'De 18 mest omsatte <span class="antall">18</span>' in side
        assert "De 15 mest omsatte" not in side
