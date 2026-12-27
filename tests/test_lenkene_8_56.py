"""Story 8.56 (punktet 14.11 i issues.md): ingen test sjekket lenkene i
docs/vurderingsmatrise.md eller bevisene i .logs/marian-osen/issues.md.

Lenkene regnes fra mappa fila står i, som i tests/test_readme.py. Testene
leser bare filene i repoet, ingen base og ingen nettkall (AD-8).
"""

import re
from pathlib import Path

import pytest

ROT = Path(__file__).resolve().parent.parent

LENKE = re.compile(r"\]\(([^)\s]+)\)")
UTENFOR = ("http://", "https://", "mailto:", "#")


def _som_mangler(fil: Path) -> list[str]:
    tekst = fil.read_text(encoding="utf-8")
    return [
        maal
        for maal in LENKE.findall(tekst)
        if not maal.startswith(UTENFOR) and not (fil.parent / maal.split("#", 1)[0]).exists()
    ]


@pytest.mark.parametrize("fil", ["docs/vurderingsmatrise.md", ".logs/marian-osen/issues.md"])
def test_hver_lenke_peker_paa_noe_som_finnes(fil):
    """Ville feilet hvis en lenke i fila pekte på en fil som er flyttet eller
    har fått nytt navn."""
    mangler = _som_mangler(ROT / fil)
    assert not mangler, f"Lenker i {fil} som ikke finnes: {mangler}"


def test_testen_finner_en_lenke_som_mangler(tmp_path):
    """Ville feilet hvis _som_mangler godtok alt."""
    fil = tmp_path / "x.md"
    fil.write_text("[finnes](x.md) og [borte](borte.md#anker) og [ute](https://example.org)", encoding="utf-8")
    assert _som_mangler(fil) == ["borte.md#anker"]
