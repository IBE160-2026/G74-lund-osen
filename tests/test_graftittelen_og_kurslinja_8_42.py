"""Story 8.42, tillegg C (gruppens svar 11.12 kl. 17:38, rådet anbefalte det):
datoen i graftittelen på aksjesiden har samme størrelse, skrift og farge som
«Kursutvikling, 6 måneder fram til», og står fortsatt på egen linje (U147).
Navnet på kurslinja er «Kurs (justert)», fordi kursen fra EODHD er justert
for både utbytte og splitt. Ordet «utbytte» står fortsatt ikke ved merket
for justeringsdagen (FR-407). Nettleserdelen er målt i Edge eller Chrome uten
hode, med fremgangsmåten i test_hjelpefeltet.py (AD-8). Testbasen ligger i
tmp_path (regel 22).
"""

import os
import re
from pathlib import Path

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

ROT = Path(__file__).resolve().parents[1]

STILEN = r"""
const h = document.querySelector('h2#kursgrafen');
const d = h && h.querySelector('.grafdato');
const stil = (e) => { const s = getComputedStyle(e); return [s.fontSize, s.fontFamily, s.fontWeight, s.color]; };
const r = {finnes: !!d};
if (d) {
  r.tittel = stil(h); r.dato = stil(d); r.visning = getComputedStyle(d).display;
  const tekst = document.createRange(); tekst.selectNodeContents(h.firstChild);
  r.tittel_topp = tekst.getClientRects()[0].top; r.dato_topp = d.getBoundingClientRect().top;
}
ferdig(r);
"""


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [390, 1280, 1920])
def test_datoen_har_tittelens_stil(versjon, tmp_path, bredde):
    """Ville feilet før tillegget: datoen var 0,75em, vanlig vekt og grå."""
    side = versjon.get("/aksje/BRFE").get_data(as_text=True)
    r = _kjoer(side, tmp_path, bredde, STILEN)
    assert r["finnes"], r
    assert r["dato"] == r["tittel"], r
    # U147: på smal skjerm står datoen på egen linje, under resten av
    # tittelen. I et bredt vindu står den på samme linje, som før.
    assert r["visning"] == "block", r
    if bredde == 390:
        assert r["dato_topp"] > r["tittel_topp"], r


def test_navnet_paa_kurslinja(versjon):
    """Ville feilet før tillegget, da navnet var «Kurs (justert for
    utbytte)»."""
    side = versjon.get("/aksje/BRFE").get_data(as_text=True)
    graf = side.split('<svg class="graf"', 1)[1].split("</figure>", 1)[0]
    assert ">Kurs (justert)<" in graf
    assert "Kurs (justert for utbytte)" not in side


def test_ordlista():
    """Ville feilet uten «Kurs (justert)» og «justert for utbytte og splitt»
    i docs/ordlista.md."""
    tekst = (ROT / "docs" / "ordlista.md").read_text(encoding="utf-8")
    assert "| Kurs (justert) |" in tekst
    assert "justert for utbytte og splitt" in tekst
    assert not re.search(r"^\| kursen justert for utbytte \|", tekst, re.M)


UTEN_SPLITT = re.compile(r"justert for utbytte(?! og splitt)")


def test_hjelpen_sier_utbytte_og_splitt(versjon):
    """Spørsmål 35 (gruppens svar 11.12 kl. 20:20): ville feilet med
    «kursen justert for utbytte» i hjelpetekstene, i docs/hjelp.md og i
    etiketten til grafen, når linja heter «Kurs (justert)» og «Mer om
    grafen» sier «justert for utbytte og splitt»."""
    from hjelpetekster import hjelpetekster

    for navn, tekst in hjelpetekster().items():
        assert not UTEN_SPLITT.search(tekst.tekst), navn
    hjelpen = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
    assert not UTEN_SPLITT.search(hjelpen)
    side = versjon.get("/aksje/BRFE").get_data(as_text=True)
    assert not UTEN_SPLITT.search(side)


def test_hjelpen_kurs_justert_nevner_splitten():
    """Gjennomgangen 11.12 (L4, BL4): ville feilet med «ved hvert nytt
    utbytte» alene i hjelpen ved «Kurs (justert)», når linja er justert for
    både utbytte og splitt."""
    from hjelpetekster import hjelpetekster

    tekst = hjelpetekster()["utbyttejustert"].ren
    assert "EODHD regner kursen om bakover ved hvert nytt utbytte og hver splitt," in tekst, tekst
