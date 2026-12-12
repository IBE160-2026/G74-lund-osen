"""Story 8.42, tillegg F (gruppens svar 11.12 kl. 17:48, funnet i den ekte
versjonen): i «Signalet dag for dag» sto lenken «Til ‹måned›» et hakk høyere
enn pilene og måneden i linja over kalenderen. Alle står på samme linje med
samme høyde. Målt i Edge eller Chrome uten hode, med fremgangsmåten i
test_hjelpefeltet.py (AD-8), på en måned der «Til ‹måned›» finnes. Testbasen
ligger i tmp_path (regel 22).
"""

import os

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

# September i demoen: siste børsdag er i oktober, så «Til oktober 2026» står.
ADRESSEN = "/aksje/BRFE?maaned=2026-09"
SLINGRE = 0.6

MAALINGEN = r"""
const nav = document.querySelector('nav.maanedspiler');
const deler = nav ? [...nav.children].map((e) => {
  const r = e.getBoundingClientRect();
  return {klasse: e.className, tekst: e.textContent.trim(), midt: (r.top + r.bottom) / 2, topp: r.top, h: r.height};
}) : [];
ferdig({deler});
"""


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [390, 1280, 1920])
def test_de_fire_paa_samme_linje(versjon, tmp_path, bredde):
    """Ville feilet før tillegget: «Til oktober 2026» sto 6 px høyere enn
    pilene (margin-bottom 12 px fra 9.18). Ved 390 px får de fire ikke plass
    på én linje (spørsmål 32), så det som står på samme linje, måles."""
    side = versjon.get(ADRESSEN).get_data(as_text=True)
    r = _kjoer(side, tmp_path, bredde, MAALINGEN)
    deler = r["deler"]
    assert [d["klasse"] for d in deler] == ["pil", "maaned", "pil", "tilbake-maaned"], deler
    assert deler[3]["tekst"].startswith("Til "), deler
    lenkene = [d for d in deler if d["klasse"] != "maaned"]
    assert max(d["h"] for d in lenkene) - min(d["h"] for d in lenkene) <= SLINGRE, deler
    linjene = {}
    for d in deler:
        linjene.setdefault(round(d["topp"] / 30), []).append(d)
    for linje in linjene.values():
        midt = [d["midt"] for d in linje]
        assert max(midt) - min(midt) <= SLINGRE, linje
    if bredde >= 1280:
        midt = [d["midt"] for d in deler]
        assert max(midt) - min(midt) <= SLINGRE, deler
