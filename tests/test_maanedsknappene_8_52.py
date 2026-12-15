"""Story 8.52 (gruppens svar 15.12 kl. 08:52 og 08:55): i «Signalet dag for
dag» på aksjesiden fikk knappene i månedsvalget bredden fra månedsnavnet, så
de flyttet seg når man bladde. «‹ april 2026» er smalere enn «‹ august 2026».
Knappene står nå på samme sted og har samme bredde uansett måned. Bare
stil.css er endret; tekstene er de samme.

Målt i Edge eller Chrome uten hode, med fremgangsmåten i test_hjelpefeltet.py
(AD-8). Testbasene ligger i tmp_path (regel 22). April til september har
begge pilene i demoen og i testbasen for den ekte versjonen
(test_maanedslinja_8_42_nettleser.py bruker september).
"""

import os

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

# Månedene med begge pilene. Navnene i knappene går fra de korte («mai»,
# «juni», «juli») til de lange («august», «september», «oktober»).
MAANEDENE = ("2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09")
SLINGRE = 0.6

MAALINGEN = r"""
const nav = document.querySelector('nav.maanedspiler');
const n = nav ? nav.getBoundingClientRect() : null;
const deler = nav ? [...nav.children].map((e) => {
  const r = e.getBoundingClientRect();
  return {klasse: e.className, tekst: e.textContent.trim(), venstre: r.left, topp: r.top - n.top, b: r.width, h: r.height,
          kuttet: e.scrollWidth > e.clientWidth + 1};
}) : [];
ferdig({deler});
"""


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [390, 1280])
def test_knappene_flytter_seg_ikke(versjon, tmp_path, bredde):
    """Ville feilet før 8.52: «‹ april 2026» og «mai 2026 ›» i mai er smalere
    enn «‹ august 2026» og «oktober 2026 ›» i september, så måneden og pilen
    til høyre sto lenger til venstre. Hver knapp skal stå på samme sted og ha
    samme bredde og høyde i alle månedene, og ingen tekst skal kuttes. Høyden
    over månedsvalget varierer med månedens innhold, så toppen måles fra
    månedsvalget og ikke fra siden."""
    maalt = {}
    for maaned in MAANEDENE:
        side = versjon.get(f"/aksje/BRFE?maaned={maaned}").get_data(as_text=True)
        deler = _kjoer(side, tmp_path / maaned, bredde, MAALINGEN)["deler"]
        assert [d["klasse"] for d in deler][:3] == ["pil", "maaned", "pil"], (maaned, deler)
        assert not any(d["kuttet"] for d in deler), (maaned, deler)
        maalt[maaned] = deler[:3]
    for i, navn in enumerate(("‹ forrige", "måneden", "neste ›")):
        for felt in ("venstre", "topp", "b", "h"):
            verdier = {m: round(d[i][felt], 2) for m, d in maalt.items()}
            assert max(verdier.values()) - min(verdier.values()) <= SLINGRE, (navn, felt, verdier)
