"""Omvisningen del 2, steg 15 «Følg en aksje med ett trykk» (steg 29 i
omvisning.py). Gruppens svar 14.12 kl. 19:03–19:06 (rådet anbefalte det):
hvert merke står på sin egen linje med én kort setning rett under, ingen tekst
ved siden av merket, og overskriftene over gruppene er borte. «handles lite»
er byttet ut: merket «Utenfor målingen» gis under GRENSE_MNOK om dagen,
grensen sjekkene er satt ut fra, eller uten måling (valg.utenfor_maalingen).
Tallet står ikke i steget (test_32_mnok_fra_grensen, AK49)."""

import re

import pytest

from test_omvisningen_8_37c import tekst
from test_omvisningen_8_38 import _html

BORTE = ("Til høyre på hver rad", "Ved navnet og omsetningen", "Etter et trykk på")
UTENFOR = "Omsettes under grensen appen bruker for sjekkene. Kan følges likevel."
IKKE_MAALT = "Måles når appen har kall til overs. Kan følges, og merkes da «Utenfor målingen»."
FOLG = "Legger aksjen til i lista di."
BYTT = "Legger aksjen til i lista di i stedet for den du bytter ut."
VENTER = {
    (False, False): "Vises etter Følg. Aksjen kommer med fra neste henting.",
    (True, False): "Vises etter Følg. Demoen henter ikke, så den blir stående.",
    (False, True): "Vises etter Bytt inn. Aksjen kommer med fra neste henting.",
    (True, True): "Vises etter Bytt inn. Demoen henter ikke, så den blir stående.",
}


def _rader(html: str) -> list[tuple[str, str]]:
    """(merket, setningen) for hver rad med setningen under merket."""
    funnet = re.findall(
        r'<li class="omvisning-rad under"><span class="merket">(.*?)</span><span class="forklaring">(.*?)</span></li>',
        html,
        re.S,
    )
    return [(tekst(m).strip(), tekst(f).strip()) for m, f in funnet]


@pytest.mark.parametrize("demo", [True, False])
@pytest.mark.parametrize(("full", "bytte"), [(False, False), (True, False), (False, True)])
def test_hvert_merke_paa_egen_linje_med_setningen_under(demo, full, bytte):
    """Ville feilet med en overskrift over gruppene, en setning ved siden av
    merket i stedet for under det, «handles lite», eller en annen tekst enn
    gruppens."""
    html = _html(29, "folg", demo=demo, full=full, bytte=bytte).replace("&#171;", "«").replace("&#187;", "»")
    t = tekst(html)
    for borte in BORTE:
        assert borte not in html, borte
    assert "handles lite" not in t
    assert "omvisning-gruppe" not in html
    assert ("Alle demoselskapene i lista" if demo else "Alle aksjene i lista") + (
        " kan følges, også de utenfor målingen."
    ) in t
    rader = _rader(html)
    setningene = [s for _, s in rader]
    assert UTENFOR in setningene and IKKE_MAALT in setningene, rader
    if full:
        assert "Fjern eller bytt ut en først." in " ".join(setningene)
        assert not any(s.startswith("Vises etter") for s in setningene), rader
    else:
        assert (BYTT if bytte else FOLG) in setningene, rader
        assert VENTER[(demo, bytte)] in setningene, rader
    # Ingen rad i steget har setningen ved siden av merket.
    assert 'class="omvisning-rad"' not in html
    assert "omvisning-pil" not in html
