"""Story 8.38: ringene i steg 17 og 20 målt i nettleseren (AK45, AK46).

Som test_omvisningen_8_37c_nettleser.py: siden lages av Flasks testklient
mot demobasen i tmp_path og åpnes fra fila i Edge eller Chrome uten hode,
uten server og uten noe fra nettet (AD-8). Omvisningen startes på steget.
"""

import pytest

from test_omvisningen_8_37c import dataene, demomal, klient  # noqa: F401
from test_omvisningen_8_37c_nettleser import STOERRELSENE, _foer, _kjoer, pytestmark  # noqa: F401

SKRIPTET = """
  window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
  await vent(120);
  const r = (el) => { if (!el) return null; const x = el.getBoundingClientRect(); return [x.top, x.bottom, x.left, x.right]; };
  ferdig({
    tittel: document.querySelector(".omvisning h2").textContent,
    store: Array.from(document.querySelectorAll(".omvisning-ring.stor")).map(r),
    maaned: r(document.querySelector("#signalet-dag-for-dag p.maanedssum")),
    overskrift: r(document.getElementById("notater-tittel")),
    uten: r(document.querySelector("#mine-notater > p.uten")),
    hoeyde: innerHeight,
  });
"""


def _inne_i(a, b) -> bool:
    """a ligger helt inne i b, med en halv piksel å gå på."""
    return a[0] >= b[0] - 0.5 and a[1] <= b[1] + 0.5 and a[2] >= b[2] - 0.5 and a[3] <= b[3] + 0.5


def _steget(klient, nr):  # noqa: F811
    oversikten = klient.get("/").data.decode("utf-8")
    aksjen = dataene(oversikten)["aksjen"]
    html = klient.get(aksjen).data.decode("utf-8")
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == nr)
    return html, aksjen, i


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_steg_17_ringen_tar_med_maaneden(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Ville feilet hvis linja «‹Måned› samlet» lå utenfor den store ringen,
    som før 8.38 (AK45)."""
    html, aksjen, i = _steget(klient, 17)
    r = _kjoer(html, tmp_path, bredde, hoeyde, SKRIPTET, _foer(aksjen, i, aksjen))
    assert r["tittel"] == "Hva skjedde dag for dag?"
    assert r["maaned"] and r["store"]
    assert any(_inne_i(r["maaned"], ring) for ring in r["store"]), r


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE)
def test_steg_20_overskriften_over_ringen(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Ville feilet hvis rullingen ikke viste overskriften «Mine notater» over
    ringen, eller ringen kuttet linja «Ingen notater for … ennå.» (AK46)."""
    html, aksjen, i = _steget(klient, 20)
    r = _kjoer(html, tmp_path, bredde, hoeyde, SKRIPTET, _foer(aksjen, i, aksjen))
    assert r["tittel"] == "Notatene: skriv ned hva du tenker"
    assert r["overskrift"] and r["store"]
    ring = r["store"][0]
    assert r["overskrift"][0] >= 0 and r["overskrift"][1] <= ring[0] + 0.5, r
    if r["uten"]:
        assert _inne_i(r["uten"], ring), r
