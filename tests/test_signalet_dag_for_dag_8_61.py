"""Story 8.61: toppen av «Signalet dag for dag» på aksjesiden
(spec-8-61-signalet-dag-for-dag.md, gruppens valg 30.12 kl. 13:18).

Innledningen står bare bak «?», sammendraget er én linje, og merkene er
forklart i fire runde kort og ett langt kort. Testene bruker demoen og
demoens kurser uten demomerket (tmp_path, regel 22), og gjør ingen nettkall
(AD-8). T9–T11 måles i Edge eller Chrome uten hode, med fremgangsmåten i
test_hjelpefeltet.py. T13 er testene av steg 18 i omvisningen, som står der
de sto.
"""

import os
import re
import sqlite3
from datetime import date

import pytest

from hjelpetekster import hjelpetekster
from test_dag_for_dag_8_42 import _delen, _forklaringen, _kalenderen, _side, _sti
from test_historikken import SYMBOL, base, fast_klokke  # noqa: F401
from test_historikken import klient as historikk_klient  # noqa: F401
from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient, tekst  # noqa: F401

KORTENE = [
    ("Styrke", "Hvor mange av de 3 sjekkene som slo ut"),
    ("Sjekkene", "Trend, Bevegelse, Interesse"),
    ("Retning", "Positiv, negativ, blandet eller ingen"),
    ("Gul strek", "3 av 3 den dagen"),
]
LINJENE = [
    "i ettertid Stiplet ramme og «i ettertid»: signalet for dagen ble regnet ut senere fra kursene, ikke samme "
    "kveld. Slike dager har ingen KI-tekst.",
    "– ikke vurdert En børsdag uten lagret vurdering.",
    "– ikke børsdag Børsen var stengt.",
]
# April 2026 har påsken (skjærtorsdag er 02.04), og september har ingen
# børsfrie hverdager.
MED_HELLIGDAG, UTEN_HELLIGDAG = "2026-04", "2026-09"


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    """Klienten for demoen eller for demoens kurser uten demomerket."""
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def _toppen(html: str) -> str:
    """Delen fra overskriften til pilene for måneden."""
    return _delen(html).split('<nav class="maanedspiler"', 1)[0]


def _kort(html: str) -> list[str]:
    return re.findall(r'<li class="dagkort[^"]*">(.*?)</li>', _forklaringen(_delen(html)), re.DOTALL)


def _langt(html: str) -> str:
    treff = re.findall(r'<li class="daglangt">(.*?)</li>', _forklaringen(_delen(html)), re.DOTALL)
    assert len(treff) == 1, treff
    return treff[0]


def _linjene(html: str) -> list[str]:
    return [tekst(p) for p in re.findall(r"<p>(.*?)</p>", _langt(html), re.DOTALL)]


def _hjelpen(html: str) -> str:
    vinduet = html.split('<div id="hjelp-historikk"', 1)[1].split('class="hjelpevindu"', 2)[1]
    return tekst(" ".join(re.findall(r"<p\b.*?</p>", vinduet, re.DOTALL)))


class TestInnledningen:
    """T1–T3, AK1."""

    def test_staar_bare_bak_spoersmaalstegnet(self, versjon):
        """Ville feilet hvis innledningen sto igjen på siden, eller var borte
        også bak «?»."""
        html = _side(versjon, "/aksje/BRFE")
        delen, hjelpen = tekst(_delen(html)), _hjelpen(html)
        for bit in ("appen skrev om", "eller hvorfor det mangler", "Trykk på en dag"):
            assert bit not in delen, bit
            assert bit in hjelpen, bit

    def test_hjelpen_gjentar_ikke_siden(self, versjon):
        """Ville feilet hvis «?» fortsatt forklarte «i ettertid» eller ringen,
        som kortene forklarer, eller hadde en av linjene i kortene."""
        html = _side(versjon, "/aksje/BRFE")
        hjelpen = _hjelpen(html).lower()
        assert not re.search(r"\b(i ettertid|ring(en)?|stiplet|3 av 3|gule?)\b", hjelpen), hjelpen
        langt = ("signalet for dagen ble regnet ut senere", "En børsdag uten lagret vurdering", "Børsen var stengt")
        assert all(bit in " ".join(LINJENE) for bit in langt)
        for linja in (*(linja for _, linja in KORTENE), *langt):
            assert linja.lower() not in hjelpen, linja

    def test_hjelpen_har_hoeyst_50_ord(self):
        """Ville feilet hvis teksten vokste da innledningen flyttet inn."""
        h = hjelpetekster()["historikken"]
        assert len(f"{h.tittel} {h.ren}".split()) <= 50


class TestSammendraget:
    """T4, AK2."""

    @pytest.mark.parametrize("symbol", ["BRFE", "KVST", "LKSV", "SGNT"])
    def test_antallet_og_datoene_fra_basen(self, versjon, symbol):
        """Ville feilet med feil antall eller dato, med «N i ettertid» på
        slutten (S1), eller med linja delt i to avsnitt."""
        with sqlite3.connect(_sti(versjon)) as t:
            dagene = [
                d
                for (d,) in t.execute(
                    "SELECT dato FROM vurdering WHERE symbol = ? AND styrke = 3 ORDER BY dato", (symbol,)
                )
            ]
            foerste = t.execute("SELECT MIN(dato) FROM vurdering WHERE symbol = ?", (symbol,)).fetchone()[0]
            ettertid = t.execute(
                "SELECT COUNT(*) FROM vurdering WHERE symbol = 'KVST' AND styrke = 3 AND regnet = 'ettertid'"
            ).fetchone()[0]
        t.close()
        # Uten slike dager i demoen ville testen bestått også med «N i ettertid».
        assert ettertid
        antall = {0: "aldri", 1: "én gang"}.get(len(dagene), f"{len(dagene)} ganger")
        sist = f", sist {date.fromisoformat(dagene[-1]):%d.%m}" if dagene else ""
        linjer = re.findall(r"<p\b.*?</p>", _toppen(_side(versjon, f"/aksje/{symbol}")).split("<ul", 1)[0], re.DOTALL)
        assert [tekst(p) for p in linjer] == [f"3 av 3 {antall} siden {date.fromisoformat(foerste):%d.%m}{sist}."]


class TestKortene:
    """T5–T8, AK3–AK5."""

    def test_fire_kort_med_tittel_og_linje(self, versjon):
        """Ville feilet hvis et kort manglet, byttet plass eller hadde en
        annen tekst."""
        kort = _kort(_side(versjon, "/aksje/BRFE"))
        sett = [tuple(tekst(re.search(rf"<{t}>(.*?)</{t}>", k, re.DOTALL).group(1)) for t in ("h3", "p")) for k in kort]
        assert sett == KORTENE

    def test_merkene_staar_oeverst_og_er_de_fra_kalenderen(self, versjon):
        """Ville feilet hvis et merke var skrevet som tekst, sto under
        tittelen, eller en av de fire retningene manglet."""
        kort = _kort(_side(versjon, "/aksje/BRFE"))
        klassene = [
            ["pille tre-av-tre", "pille to-av-tre", "styrketall"],
            ["sjekk brikke pluss", "sjekk brikke null", "sjekk brikke minus"],
            ["retningspille opp", "retningspille ned", "retningspille blandet", "retningspille ingen"],
            ["dagproeve alle"],
        ]
        tekstene = ["3 av 3 2 av 3 1 av 3", "T +1 B 0 I -1", "↑Positiv ↓Negativ ↔Blandet –Ingen", ""]
        for k, forventet, sagt in zip(kort, klassene, tekstene, strict=True):
            merkene = k.split("<h3>", 1)[0]
            merke = r"(pille|styrketall|sjekk|retningspille|dagproeve)\b"
            funnet = [c for c in re.findall(r'class="([^"]+)"', merkene) if re.match(merke, c)]
            assert sorted(funnet) == sorted(forventet), k
            assert tekst(merkene).replace(" ", "") == sagt.replace(" ", ""), k

    def test_ingenting_kan_trykkes_paa(self, versjon):
        """Ville feilet hvis et kort hadde en lenke eller en knapp, eller
        kunne nås med Tab."""
        forklaringen = _forklaringen(_delen(_side(versjon, "/aksje/BRFE")))
        assert "dagkort" in forklaringen
        assert not re.search(r"<(a|button|summary|details|input|label)\b|tabindex|onclick|role=", forklaringen)

    @pytest.mark.parametrize("maaned", [MED_HELLIGDAG, UTEN_HELLIGDAG])
    def test_det_lange_kortet_ordrett(self, versjon, maaned):
        """Ville feilet hvis en av de tre tekstene var skrevet om, eller falt
        bort i en måned uten en slik dag."""
        html = _side(versjon, f"/aksje/BRFE?maaned={maaned}")
        assert ("– ikke børsdag" in tekst(_kalenderen(_delen(html)))) is (maaned == MED_HELLIGDAG)
        assert _linjene(html) == LINJENE

    def test_en_annen_tekst_i_maaneden_faar_en_linje_til(self, historikk_klient, base):  # noqa: F811
        """T12 (S2). Ville feilet hvis en dag viste en tekst etter «–» uten
        forklaring over kalenderen, eller hvis alle sju sto i hver måned.
        Basen fra test_historikken har en grunn og en dag utenfor
        børskalenderen."""
        faste = {"– ikke vurdert", "– ikke børsdag"}
        flere = set()
        for maaned in ("2026-10", "2026-05", "2025-12"):
            html = _side(historikk_klient, f"/aksje/{SYMBOL}?maaned={maaned}")
            merket = r'<span class="tilstand">(.*?)</span>'
            i_kalenderen = {tekst(x) for x in re.findall(merket, _kalenderen(_delen(html)), re.DOTALL)}
            forklart = {tekst(x) for x in re.findall(merket, _langt(html), re.DOTALL)}
            assert forklart == i_kalenderen | faste, maaned
            flere |= forklart - faste
        assert flere, "ingen måned har en av de fem andre tekstene"


MAALINGEN = r"""
const b = (e) => { const r = e.getBoundingClientRect(); return {v: r.left, h: r.right, t: r.top, u: r.bottom}; };
const kort = [...document.querySelectorAll('ul.dagforklaring > li.dagkort')];
const langt = document.querySelector('ul.dagforklaring > li.daglangt');
const ute = [];
for (const k of [...kort, langt].filter(Boolean)) {
  const r = b(k);
  for (const e of k.querySelectorAll('*')) {
    const x = b(e);
    if (x.h > r.h + 0.6 || x.v < r.v - 0.6 || x.u > r.u + 0.6) ute.push(e.className || e.tagName);
  }
}
const s = kort.map((k) => getComputedStyle(k));
ferdig({kort: kort.map(b), langt: langt && b(langt), ute, siden: document.documentElement.scrollWidth,
        vindu: window.innerWidth, ramme: s.map((x) => x.borderTopColor), hjoerne: s.map((x) => x.borderTopLeftRadius),
        kanten: s.map((x) => [x.borderTopWidth, x.borderLeftWidth]), pekeren: s.map((x) => x.cursor),
        gul: getComputedStyle(document.documentElement).getPropertyValue('--oransje').trim(),
        titteltopp: kort.map((k) => b(k.querySelector('h3')).t),
        titlene: kort.map((k) => getComputedStyle(k.querySelector('h3')).fontFamily)});
"""


def _farge(hex_: str) -> str:
    return "rgb({}, {}, {})".format(*(int(hex_[i : i + 2], 16) for i in (1, 3, 5)))


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [1280, 861, 860, 390, 320])
def test_kortene_i_nettleseren(versjon, tmp_path, bredde):
    """T9–T11, AK3 og AK6. Ville feilet med kortene i én kolonne på mobil, med
    siden bredere enn vinduet, med et merke utenfor kortet sitt, eller med
    den gule rammen på feil kort."""
    r = _kjoer(_side(versjon, "/aksje/BRFE"), tmp_path, bredde, MAALINGEN)
    kort, langt = r["kort"], r["langt"]
    assert len(kort) == 4 and langt, r
    rader = sorted({round(k["t"]) for k in kort})
    assert len(rader) == (1 if bredde > 860 else 2), kort
    for rad in rader:
        assert len([k for k in kort if round(k["t"]) == rad]) == 4 // len(rader), kort
    if bredde > 860:
        # Titlene står på linje, også når retningene går over to rader. Kanten
        # på kort 4 er 1 px tykkere. Ved 320 px går retningene over fire rader,
        # og der står titlene ikke på linje (ECH2).
        assert max(r["titteltopp"]) - min(r["titteltopp"]) <= 1.1, r["titteltopp"]
    assert langt["t"] > max(k["u"] for k in kort)
    assert abs(langt["v"] - kort[0]["v"]) < 1 and abs(langt["h"] - kort[-1]["h"]) < 1, r
    assert r["siden"] <= r["vindu"], r
    assert r["ute"] == [], r
    assert r["hjoerne"] == ["16px"] * 4
    gul = _farge(r["gul"])
    assert [f == gul for f in r["ramme"]] == [False, False, False, True], r
    # Nøytral og tynn kant på de tre første: den tykke kanten på sjekkortene
    # viser et resultat. Og ingenting ser ut til å kunne trykkes på.
    assert len(set(r["ramme"][:3])) == 1 and r["kanten"] == [["1px", "1px"]] * 3 + [["2px", "2px"]], r
    assert "pointer" not in r["pekeren"], r
    assert all("Newsreader" in s for s in r["titlene"]), r
