"""Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33, rådet anbefalte det):
den grå kildelinja under overskriften skrives likt overalt, med ukedag, som
på Børsometer etter 8.39: «Oslo Børs · torsdag 10.12 · 18 aksjer». Én makro
lager linja (_kildelinje.html), og formen står i docs/ordlista.md. Den grå,
mindre skriften (p.meta) står. Testbasen ligger i tmp_path (regel 22).
"""

import html
import re
from pathlib import Path

import pytest

from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
MALENE = ROT / "src" / "templates"
UKEDAG = "(?:mandag|tirsdag|onsdag|torsdag|fredag|lørdag|søndag)"
# Siden og det som står etter dagen: antallet aksjer, og på Børsometer
# bransjene. Aksjesiden gjelder én aksje og har bare dagen.
SIDENE = {
    "/": r" · \d+ aksjer?",
    "/?vis=min": r" · \d+ aksjer?",
    "/boersometer": r" · \d+ aksjer? i \d+ bransjer?",
    "/aksje/BRFE": "",
}
MALENE_MED_LINJA = ("index.html", "boersometer.html", "aksje.html")


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.param, request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def kildelinja(side: str) -> str:
    treff = re.search(r'<p class="meta">(.*?)</p>', side, re.DOTALL)
    assert treff, "ingen kildelinje"
    return html.unescape(re.sub(r"<[^>]+>", "", treff.group(1))).strip()


@pytest.mark.parametrize("adresse", list(SIDENE))
def test_linja_har_ukedagen(versjon, adresse):
    """Ville feilet før tillegget: oversikten hadde «Oslo Børs · 10.12 · 18
    aksjer» og aksjesiden «Oslo Børs · 10.12», uten ukedag."""
    navn, klient_ = versjon
    linja = kildelinja(klient_.get(adresse).get_data(as_text=True))
    boers = "Demo Børs" if navn == "demo" else "Oslo Børs"
    assert re.fullmatch(rf"{boers} · {UKEDAG} \d\d\.\d\d{SIDENE[adresse]}", linja), linja


def test_en_makro_lager_linja():
    """Ville feilet hvis en side skrev linja selv, så formen kunne skli fra
    de andre igjen."""
    assert (MALENE / "_kildelinje.html").exists()
    for mal in MALENE_MED_LINJA:
        tekst = (MALENE / mal).read_text(encoding="utf-8")
        assert "kildelinje(" in tekst, mal
        assert not re.search(r'<p class="meta">\{\{ ?(?:boers|"Demo Børs")', tekst), mal


def test_formen_i_ordlista():
    """Ville feilet uten formen i docs/ordlista.md."""
    tekst = (ROT / "docs" / "ordlista.md").read_text(encoding="utf-8")
    assert "Oslo Børs · torsdag 10.12 · 18 aksjer" in tekst
