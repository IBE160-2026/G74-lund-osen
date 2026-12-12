"""Story 8.44: tekstene og dataene i omvisningen, uten nettleser (AK38, AK39,
AK41, AK43). Demoen og en testbase uten demomerket (den ekte versjonen) i
tmp_path (regel 22), uten nettkall (AD-8)."""

import re
from html import unescape

import pytest

import omvisning
from signalberegning import STANDARD, Parametre
from test_omvisningen_8_37c import dataene, demomal, ekte, ektemal, klient  # noqa: F401


def _forklaringene(html: str) -> list[str]:
    return [
        " ".join(unescape(re.sub(r"<[^>]+>", "", t)).split())
        for t in re.findall(r'<span class="forklaring">(.*?)</span></li>', html)
    ]


def _krever(html: str) -> list[str]:
    return [unescape(k) for k in re.findall(r'<li class="omvisning-rad"(?: data-krever="([^"]*)")?>', html)]


def _steget(nr: int, p: Parametre = STANDARD) -> str:
    return str(omvisning._innhold(nr, p, True, None, 2026, 15))


# --- AK43: steg 19 med lenken i kolonnen ---------------------------------------


@pytest.mark.parametrize("demo", [True, False])
def test_ak43_steg_19_er_en_rad(demo):
    """Ville feilet hvis lenken i steg 19 sto i linja med teksten
    (omvisning-lenkelinje) i stedet for i kolonnen til venstre (AK43 a)."""
    html = str(omvisning._innhold(19, STANDARD, demo, None, 2026, 15))
    assert "omvisning-lenkelinje" not in html
    assert _forklaringene(html) == ["selskapets egne sider med årsrapporter, kvartalstall og presentasjoner"]
