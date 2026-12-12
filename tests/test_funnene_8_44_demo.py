"""Story 8.44, demoen (spec-8-44-funnene-i-den-ekte-versjonen.md, AK27–AK29,
gruppens svar 11.12 kl. 20:41 på spørsmål 20).

Alle demoaksjene har en investorside: de 15 i DEMOUNIVERS og Vikvåg Forbruk
med tegning merket «Illustrasjon laget av KI», de andre med en enkel side
uten tegning. Demoaksjene er 27, 16 med tegning og 11 enkle (gruppens svar
12.12 kl. 17:40), fordi de tre egne også står i DEMOBOERSEN. Testen regner
aksjene av listene i demo.py, så en ny demoaksje kommer med av seg selv.

De lagrede KI-tekstene i demoen består kontrollen og følger ordlista utenom
KI-formene (AK27). Demosjekken (AK26) kjører målingen av kursgrafen fra 8.39
også i demoen. Sidene lages med testklienten, demobasen ligger i tmp_path
(regel 22), og ingenting går på nett (AD-8).
"""

import json
import os
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

import demo
import demo_ki
import investorsider
from ki_dagen import kontroller_dagen
from ki_kontroll import kontroller
from test_hjelpefeltet import NETTLESER, _kjoer
from test_kursgrafen_8_39_nettleser import MAAL as KURSGRAFEN_MAAL
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401
from test_ordlista_8_42 import KI_FORMENS_ORD, _moenster, ikke_bruk

ROT = Path(__file__).resolve().parent.parent
GODKJENT = ROT / "docs" / "bilder" / "investorsider"
KOPIENE = ROT / "src" / "static" / "investorsider"
KI_MERKET = "Illustrasjon laget av KI"
NEDERST = (
    "Oppdiktet selskap i demoen. I den ekte versjonen åpner lenken på aksjesiden "
    "selskapets egen investorside i en ny fane."
)


def demoaksjene() -> dict[str, str]:
    """Symbol og navn for hver demoaksje, i rekkefølgen i demo.py, uten de
    som står i to lister to ganger."""
    ut: dict[str, str] = {}
    for a in (*demo.DEMOUNIVERS, *demo.EGNE_I_DEMOEN):
        ut.setdefault(a.symbol, a.navn)
    for symbol, navn in demo.DEMOBOERSEN:
        ut.setdefault(symbol, navn)
    return ut


MED_TEGNING = {a.symbol for a in demo.DEMOUNIVERS} | {"VKVF"}


class _Siden(HTMLParser):
    """Lenkene, bildene og teksten i elementene med klassene under."""

    KLASSER = ("tilbake", "ki-merke", "oppdiktet", "boble", "investorboble")

    def __init__(self):
        super().__init__()
        self.stakk: list[tuple[str, set[str]]] = []
        self.tekst: dict[str, str] = {}
        self.attr: dict[str, dict] = {}
        self.bilder: list[dict] = []
        self.h1 = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        klasser = set((a.get("class") or "").split())
        for k in klasser & set(self.KLASSER):
            self.attr.setdefault(k, a)
            self.tekst.setdefault(k, "")
        if tag == "img":
            self.bilder.append(a)
            return
        if tag in ("meta", "link", "input", "br", "polygon", "polyline", "path", "circle", "rect"):
            return
        self.stakk.append((tag, klasser))

    def handle_endtag(self, tag):
        while self.stakk:
            t, _ = self.stakk.pop()
            if t == tag:
                break

    def handle_data(self, data):
        for _, klasser in self.stakk:
            for k in klasser & set(self.KLASSER):
                self.tekst[k] += data
        if any(t == "h1" for t, _ in self.stakk):
            self.h1 += data


def _les(html: str) -> _Siden:
    p = _Siden()
    p.feed(html.split("<main>", 1)[1].split("</main>", 1)[0])
    return p


def _ren(tekst: str) -> str:
    return " ".join(tekst.split())


# --- AK28 og AK29: en investorside for hver demoaksje ----------------------


def test_demoaksjene_er_27():
    """Ville feilet hvis listene i demo.py fikk en aksje til eller en mindre
    uten at investorsidene og denne testen ble sett på. Tallet er 27 (gruppens
    svar 12.12 kl. 17:40), fordi de tre egne også står i DEMOBOERSEN."""
    assert len(demoaksjene()) == 27
    assert len(MED_TEGNING) == 16
    assert {a.symbol for a in demo.EGNE_I_DEMOEN} <= {s for s, _ in demo.DEMOBOERSEN}


@pytest.mark.parametrize("symbol", list(demoaksjene()))
def test_hver_demoaksje_har_en_investorside(klient, symbol):  # noqa: F811
    """AK28 og AK29. Ville feilet hvis en demoaksje manglet investorsiden
    (ikke 200), navnet var et annet enn i demo.py, teksten nederst manglet,
    lenken tilbake var død, eller en side uten tegning hadde KI-merket eller
    et bilde, eller en med tegning manglet tegningen eller merket."""
    navn = demoaksjene()[symbol]
    svar = klient.get(f"/investorside/{symbol}")
    assert svar.status_code == 200, symbol
    side = _les(svar.get_data(as_text=True))
    assert _ren(side.h1) == navn
    assert _ren(side.tekst["oppdiktet"]) == NEDERST
    tilbake = side.attr["tilbake"]["href"]
    assert klient.get(tilbake).status_code == 200, (symbol, tilbake)
    if symbol in MED_TEGNING:
        fil = f"{symbol.lower()}.svg"
        assert [b["src"] for b in side.bilder] == [f"/static/investorsider/{fil}"]
        assert (KOPIENE / fil).is_file() and (GODKJENT / "svg" / fil).is_file()
        assert klient.get(f"/static/investorsider/{fil}").status_code == 200
        assert _ren(side.tekst["ki-merke"]) == KI_MERKET
        assert _ren(side.tekst["boble"]) == investorsider._bobler()[symbol]["slagord"]
    else:
        assert side.bilder == [] and "ki-merke" not in side.tekst and "boble" not in side.tekst


def test_lenken_oeverst_gaar_til_aksjesiden_naar_aksjen_venter(klient, monkeypatch):  # noqa: F811
    """AK29. Ville feilet hvis lenken øverst på siden for en aksje fra «Demo
    Børs» som venter på hentingen etter «Følg», gikk til «Følg en aksje» og
    ikke til aksjesiden, som da svarer 200."""
    import app as app_modul
    from kursdata import Aksje

    html = klient.get("/investorside/VKVF").get_data(as_text=True)
    assert _les(html).attr["tilbake"]["href"] == "/folg"
    vkvf = Aksje("VKVF", "VKVF", "Vikvåg Forbruk", "Forbruk")
    monkeypatch.setattr(app_modul, "_venter_paa_henting", lambda s: vkvf if s == "VKVF" else None)
    side = _les(klient.get("/investorside/VKVF").get_data(as_text=True))
    assert side.attr["tilbake"]["href"] == "/aksje/VKVF"
    assert _ren(side.tekst["tilbake"]) == "Tilbake til Vikvåg Forbruk"
    assert klient.get("/aksje/VKVF").status_code == 200


@pytest.mark.parametrize("symbol", list(demoaksjene()))
def test_har_demoside_for_alle(symbol):
    """AK28. Ville feilet hvis har_demoside() ga usant for en demoaksje, så
    boblen «Investorsiden til …» ikke sto på aksjesiden."""
    import app as app_modul

    assert app_modul.app.jinja_env.globals["har_demoside"](symbol) is True
    assert investorsider.demoside(symbol).navn == demoaksjene()[symbol]


def test_boblen_paa_aksjesiden_for_alle_med_aksjeside(klient):  # noqa: F811
    """AK28. Ville feilet hvis boblen manglet for en demoaksje som har en
    aksjeside, blant dem de tre egne, som ikke hadde den etter 8.35, eller
    lenket til en investorside som ikke svarer 200."""
    med_aksjeside = [s for s in demoaksjene() if klient.get(f"/aksje/{s}").status_code == 200]
    # De 18 i lista har en aksjeside (VRDS er nylig notert, uten boble før).
    assert {a.symbol for a in demo.DEMOLISTA} <= set(med_aksjeside)
    for symbol in med_aksjeside:
        html = klient.get(f"/aksje/{symbol}").get_data(as_text=True)
        lenke = re.search(r'<p class="investorboble"><a href="([^"]+)">([^<]+)</a></p>', html)
        assert lenke, symbol
        assert lenke.group(1).split("?")[0] == f"/investorside/{symbol}"
        assert _ren(lenke.group(2)) == f"Investorsiden til {demoaksjene()[symbol]}"
        assert klient.get(lenke.group(1)).status_code == 200, symbol


def test_ekte_versjonen_har_ingen_demoside(ekte):  # noqa: F811
    """Vokter: ville feilet hvis en av de nye sidene svarte i den ekte
    versjonen."""
    for symbol in demoaksjene():
        assert ekte.get(f"/investorside/{symbol}").status_code == 404, symbol


def test_kopiene_er_de_godkjente_og_lesmeg_har_alle():
    """AK28. Ville feilet hvis tegningen for VKVF manglet i
    docs/bilder/investorsider/svg/ eller i kopiene, eller LESMEG.md ikke
    hadde en rad for hver demoaksje."""
    svg = {p.name for p in (GODKJENT / "svg").glob("*.svg")}
    assert svg == {f"{s.lower()}.svg" for s in MED_TEGNING}
    assert {p.name for p in KOPIENE.glob("*.svg")} == svg
    lesmeg = (GODKJENT / "LESMEG.md").read_text(encoding="utf-8")
    rader = set(re.findall(r"^\| ([A-Z]{4}) \|", lesmeg, re.M))
    assert rader == set(demoaksjene())


def test_kommentaren_om_835_er_rettet():
    """AK28. Ville feilet hvis kommentaren i _investorboble.html fortsatt sa
    at bare de 15 har en side."""
    mal = (ROT / "src" / "templates" / "_investorboble.html").read_text(encoding="utf-8")
    assert "bare de 15 har en investorside" not in mal
    assert "alle demoaksjene" in mal


# --- AK27: de lagrede tekstene i demoen -------------------------------------


def _radene():
    return demo_ki.les_radene(prompt=demo_ki.promptavtrykk())


@pytest.mark.parametrize("rad", _radene(), ids=lambda r: r.emne.symbol)
def test_hver_lagret_tekst_bestaar_kontrollen(rad):
    """AK27 og AK29. Ville feilet hvis en lagret demotekst ikke besto
    kontrollen, eller sto som bestått uten å bestå."""
    assert rad.besto and rad.grunn is None
    svar = kontroller(rad.tekst, rad.grunnlag)
    assert svar.besto, (rad.emne.symbol, svar.grunner)


def test_teksten_om_dagen_bestaar_kontrollen():
    """AK27 og AK29. Ville feilet hvis teksten om dagen i demoen ikke besto
    kontrollen for dagen."""
    rad = demo_ki.les_dagsraden(prompt=demo_ki.dagens_promptavtrykk())
    assert rad.besto and kontroller_dagen(rad.tekst, rad.grunnlag).besto


def _ordlista_funn(tekst: str) -> list[str]:
    return [o for o in ikke_bruk() if o not in KI_FORMENS_ORD and _moenster(o).search(tekst)]


def test_de_lagrede_tekstene_foelger_ordlista():
    """AK27. Ville feilet hvis en lagret demotekst, fra modellen eller skrevet
    for hånd, brukte et ord ordlista har valgt bort, utenom KI-formens «uten
    retning» (Unntakene i docs/ordlista.md)."""
    funn = {r.emne.symbol: _ordlista_funn(r.tekst) for r in _radene()}
    funn["dagen"] = _ordlista_funn(demo_ki.les_dagsraden().tekst)
    assert {k: v for k, v in funn.items() if v} == {}


def test_merket_for_tekstene_skrevet_for_haand_staar():
    """AK27. Vokter: ville feilet hvis en tekst skrevet for hånd mistet
    merket, eller en tekst fra modellen fikk det."""
    import kilogg

    rader = json.loads(demo_ki.FIL.read_text(encoding="utf-8"))["radene"]
    for_haand = {r["symbol"] for r in rader if r["modell"] == kilogg.SKREVET_FOR_HAAND}
    assert for_haand == {"MTFJ", *(a.symbol for a in demo.EGNE_I_DEMOEN)}
    assert demo_ki.les_dagsraden().modell == kilogg.SKREVET_FOR_HAAND


# --- AK26: endringene i 8.38, 8.39, 8.42 og 8.43 i demoen -------------------
# Demosjekken fant én test som bare kjørte i den ekte versjonen: AK7 i 8.39,
# navnene og merkene i kursgrafen målt i nettleseren
# (tests/test_kursgrafen_8_39_nettleser.py, med testbasen uten demomerket).
# Her kjøres den samme målingen i demoen.

KURSGRAFEN = ["/aksje/BRFE", "/aksje/BRFE?periode=1-uke", "/aksje/KVST", "/aksje/LKSV"]


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [1280, 390])
@pytest.mark.parametrize("adresse", KURSGRAFEN)
def test_kursgrafen_i_demoen_staar_fritt(klient, tmp_path, adresse, bredde):  # noqa: F811
    """AK26 (AK7 i 8.39 i demoen). Ville feilet hvis et navn, et merke eller
    en rute i kursgrafen i demoen gikk ut over SVG-en eller lå oppå et annet,
    eller merkene T, B og I og ruta manglet."""
    side = klient.get(adresse).get_data(as_text=True)
    r = _kjoer(side, tmp_path, bredde, KURSGRAFEN_MAAL)
    assert r["klasse"] == ("graf" if bredde == 1280 else "graf smal"), r
    assert r["merker"] == 3 and r["ruter"] == 1, r
    for navn in ("50-dagers snitt (Trend)", "Lyst bånd: vanlig sving", "(Bevegelse)", "Grense (Interesse)"):
        assert navn in r["navn"], (navn, r)
    assert r["utenfor"] == [] and r["overlapp"] == [], r
