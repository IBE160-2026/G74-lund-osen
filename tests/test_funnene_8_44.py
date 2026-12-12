"""Story 8.44: funnene i den ekte versjonen 11.12
(spec-8-44-funnene-i-den-ekte-versjonen.md).

Hver test skal ha feilet mot koden fra før byggingen, og docstringen sier
hvordan. Demoen og den ekte versjonen bruker testbaser under tmp_path
(regel 22), og ingen test gjør nettkall (AD-8). Nettlesertestene står i
test_funnene_8_44_nettleser.py.
"""

import html
import re
from pathlib import Path

import pytest

from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
SRC = ROT / "src"
MALENE = SRC / "templates"


def side(k, adresse: str) -> str:
    svar = k.get(adresse)
    assert svar.status_code == 200, (adresse, svar.status_code)
    return svar.data.decode("utf-8")


def synlig(stykke: str) -> str:
    """Teksten uten tagger, uten det som bare er for skjermleseren."""
    uten = re.sub(r'<span class="skjult">.*?</span>', " ", stykke, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", uten)).split())


def tekst(stykke: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", stykke)).split())


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


# --- C. Bunnteksten ----------------------------------------------------------


class TestAK8Bunnteksten:
    @pytest.mark.parametrize("adresse", ["/", "/min-liste", "/boersometer", "/aksje/BRFE", "/folg", "/innstillinger"])
    def test_ingen_side_har_linja(self, versjon, adresse):
        """Ville feilet med «Versjon 1 er ferdig.» nederst, som før."""
        s = side(versjon, adresse)
        assert "Versjon 1 er ferdig." not in s and 'class="under-arbeid"' not in s
        assert '<footer class="bunnlinje">' not in s

    def test_konstantene_er_borte(self):
        """Ville feilet med UNDER_ARBEID i koden."""
        for fil in [*SRC.rglob("*.py"), *MALENE.rglob("*.html"), SRC / "static" / "stil.css"]:
            innhold = fil.read_text(encoding="utf-8")
            for navn in ("UNDER_ARBEID", "under_arbeid", "under-arbeid", "bunnlinje"):
                assert navn not in innhold, (fil.name, navn)
