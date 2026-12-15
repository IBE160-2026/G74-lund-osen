"""Story 8.52 (gruppens svar 15.12 kl. 08:52 og 08:55): i «Signalet dag for
dag» på aksjesiden fikk knappene i månedsvalget bredden fra månedsnavnet, så
de flyttet seg når man bladde. «‹ april 2026» er smalere enn «‹ august 2026».
Knappene står nå på samme sted og har samme bredde uansett måned. Bare
stil.css er endret; tekstene er de samme.

Målt i Edge eller Chrome uten hode, med fremgangsmåten i test_hjelpefeltet.py
(AD-8). Testbasene ligger i tmp_path (regel 22). I demoen og i testbasen for
den ekte versjonen har januar til mars bare «›», april til september begge
pilene og oktober bare «‹», med det lengste navnet, «‹ september 2026».
"""

import os

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

# Fra første måned, uten «‹», til den siste, uten «›». Navnene i knappene går
# fra de korte («mai», «juni», «juli») til de lange («august», «september»).
MAANEDENE = ("2026-01", "2026-03", "2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10")
SLINGRE = 0.6

# Hver del får en rolle: «forrige» er pilen før måneden og «neste» pilen
# etter. Gjennomgangen (TH2): pilsymbolet måles for seg, fordi det er det
# brukeren ser. Knappen har ingen kant.
MAALINGEN = r"""
const nav = document.querySelector('nav.maanedspiler');
const n = nav.getBoundingClientRect();
const barn = [...nav.children];
const i = barn.findIndex((e) => e.classList.contains('maaned'));
const tegn = (e, siste) => {
  const t = [...e.childNodes].filter((x) => x.nodeType === 3 && x.textContent.trim()).at(siste ? -1 : 0);
  const s = t.textContent, k = siste ? s.trimEnd().length - 1 : s.length - s.trimStart().length;
  const r = document.createRange(); r.setStart(t, k); r.setEnd(t, k + 1);
  return r.getBoundingClientRect().left;
};
const deler = {};
barn.forEach((e, j) => {
  const rolle = e.classList.contains('maaned') ? 'maaned' : e.classList.contains('tilbake-maaned') ? 'tilbake'
    : j < i ? 'forrige' : 'neste';
  const r = e.getBoundingClientRect();
  deler[rolle] = {venstre: r.left, hoeyre: r.right, topp: r.top - n.top, b: r.width, h: r.height,
                  kuttet: e.scrollWidth > e.clientWidth + 1, tekst: e.textContent.trim()};
  if (rolle === 'forrige') deler[rolle].symbol = tegn(e, false);
  if (rolle === 'neste') deler[rolle].symbol = tegn(e, true);
});
ferdig({deler, rekkefoelge: barn.map((e) => e.className)});
"""


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def _maal(versjon, mappe, bredde, maaned, foer=""):
    side = versjon.get(f"/aksje/BRFE?maaned={maaned}").get_data(as_text=True)
    return _kjoer(side, mappe / maaned, bredde, MAALINGEN, foer)


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [390, 1280])
def test_knappene_flytter_seg_ikke(versjon, tmp_path, bredde):
    """Ville feilet før 8.52: «‹ april 2026» og «mai 2026 ›» i mai er smalere
    enn «‹ august 2026» og «oktober 2026 ›» i september, så måneden og pilen
    til høyre sto lenger til venstre. Hver knapp og hvert pilsymbol skal stå på
    samme sted, med samme bredde og høyde, i alle månedene der knappen finnes,
    også når «‹» eller «›» mangler (gjennomgangen, ECH1 og TH1). Ingen tekst
    skal kuttes. Høyden over månedsvalget varierer med månedens innhold, så
    toppen måles fra månedsvalget og ikke fra siden."""
    maalt = {m: _maal(versjon, tmp_path, bredde, m)["deler"] for m in MAANEDENE}
    assert set(maalt["2026-01"]) >= {"maaned", "neste"} and "forrige" not in maalt["2026-01"], maalt["2026-01"]
    assert "forrige" in maalt["2026-10"] and "neste" not in maalt["2026-10"], maalt["2026-10"]
    assert maalt["2026-10"]["forrige"]["tekst"] == "‹ september 2026"
    for m, deler in maalt.items():
        assert not any(d["kuttet"] for d in deler.values()), (m, deler)
    for rolle in ("forrige", "maaned", "neste"):
        for felt in ("venstre", "topp", "b", "h") + (("symbol",) if rolle != "maaned" else ()):
            verdier = {m: round(d[rolle][felt], 2) for m, d in maalt.items() if felt in d.get(rolle, {})}
            assert len(verdier) >= 6, (rolle, felt)
            assert max(verdier.values()) - min(verdier.values()) <= SLINGRE, (rolle, felt, verdier)


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
def test_ingen_knapp_dekker_naboen_med_mer_tekstavstand(versjon, tmp_path):
    """Gjennomgangen (BL1, TH3): med tekstavstanden WCAG 1.4.12 krever, blir
    «‹ september 2026» bredere enn 10,5em. Knappen skal da vokse og ikke
    renne over naboen. Ville feilet med width i stedet for min-width."""
    foer = "<style>* { letter-spacing: .12em !important; word-spacing: .16em !important; }</style>"
    for maaned in ("2026-09", "2026-10"):
        deler = _maal(versjon, tmp_path, 1280, maaned, foer)["deler"]
        rekke = sorted((d for d in deler.values()), key=lambda d: d["venstre"])
        for a, b in zip(rekke, rekke[1:], strict=False):
            assert a["hoeyre"] <= b["venstre"] + SLINGRE, (maaned, a, b)
        assert not any(d["kuttet"] for d in deler.values()), (maaned, deler)
