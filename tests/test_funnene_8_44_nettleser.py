"""Story 8.44, prøvd i Edge eller Chrome uten hode, med fremgangsmåten i
test_hjelpefeltet.py: ingen server og ingenting fra nettet (AD-8). Sidene er
fra demoen i en testbase i tmp_path (regel 22).
"""

import pytest

from test_hjelpefeltet import _kjoer
from test_omvisningen_8_37c import _klient, demomal, klient  # noqa: F401

# --- AK1: merkene på linja (U158) ---------------------------------------------

MERKENE = r"""
const r = {linjer: []};
for (const li of document.querySelectorAll('.ki-oppsett ul.ki-linjer > li')) {
  const merket = li.querySelector(':scope > .sjekker');
  if (!merket) continue;
  const m = merket.getBoundingClientRect();
  const omr = document.createRange();
  omr.setStartAfter(merket);
  omr.setEnd(li, li.childNodes.length);
  const t = Array.from(omr.getClientRects()).find((b) => b.width > 2 && b.height > 2);
  r.linjer.push({mt: m.top, mb: m.bottom, mh: m.right, tt: t.top, tb: t.bottom, tv: t.left});
}
ferdig(r);
"""


@pytest.mark.parametrize("bredde", [390, 1280, 1920])
def test_merkene_staar_paa_linja(klient, tmp_path, bredde):  # noqa: F811
    """AK1: T, B og I står til venstre på samme linje som setningen. Ville
    feilet med merkene på en egen linje over setningen, som før (U158)."""
    html = klient.get("/aksje/BRFE").get_data(as_text=True)
    r = _kjoer(html, tmp_path, bredde, MERKENE)
    assert len(r["linjer"]) >= 3, r
    for linje in r["linjer"]:
        # Merket og første linje i setningen overlapper loddrett.
        assert linje["mt"] < linje["tb"] and linje["mb"] > linje["tt"], (bredde, linje)
        # Merket står til venstre for teksten.
        assert linje["mh"] <= linje["tv"] + 0.5, (bredde, linje)
