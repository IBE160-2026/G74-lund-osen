"""Story 8.39 (AK7): navnene og de grå merkene i kursgrafen står innenfor
SVG-en og ikke oppå hverandre, målt i Edge eller Chrome uten hode ved 1280 og
390 px. Fremgangsmåten er den i test_hjelpefeltet.py: ingen server og
ingenting fra nettet (AD-8). Testbasen ligger i tmp_path (regel 22).
"""

import os

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_hjelpetekster import base, basemal, klient  # noqa: F401

pytestmark = pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")

MAAL = r"""
const svg = Array.from(document.querySelectorAll('svg.graf')).find((s) => s.getBoundingClientRect().width > 0);
const b = svg.getBoundingClientRect();
const r = {klasse: svg.getAttribute('class')};
// Tekstene utenfor lappene ved musa, rammene rundt merkene og rutene i
// båndets farge ved B. Et merke er bokstaven og rammen, som hører sammen.
const ting = [];
for (const t of svg.querySelectorAll('text')) {
  if (!t.textContent.trim() || t.closest('.lapp')) continue;
  ting.push({boks: t.getBoundingClientRect(), navn: t.textContent.trim(), gruppe: t.closest('.grafmerke') || t});
}
for (const e of svg.querySelectorAll('.grafmerke-ramme, rect.baand[width="10"]')) {
  ting.push({boks: e.getBoundingClientRect(), navn: e.getAttribute('class') + '@' + e.getAttribute('y'), gruppe: e.closest('.grafmerke') || e});
}
r.merker = svg.querySelectorAll('.grafmerke').length;
r.ruter = svg.querySelectorAll('rect.baand[width="10"]').length;
r.navn = ting.map((t) => t.navn);
r.utenfor = ting.filter(({boks: q}) => q.left < b.left - 0.5 || q.right > b.right + 0.5 || q.top < b.top - 0.5 || q.bottom > b.bottom + 0.5)
  .map((t) => t.navn);
r.overlapp = [];
for (let i = 0; i < ting.length; i++) for (let j = i + 1; j < ting.length; j++) {
  if (ting[i].gruppe === ting[j].gruppe) continue;
  const a = ting[i].boks, c = ting[j].boks;
  if (a.left < c.right - 0.5 && a.right > c.left + 0.5 && a.top < c.bottom - 0.5 && a.bottom > c.top + 0.5) r.overlapp.push(ting[i].navn + '/' + ting[j].navn);
}
ferdig(r);
"""


@pytest.mark.parametrize("bredde", [1280, 390])
@pytest.mark.parametrize("adresse", ["/aksje/BRFE", "/aksje/BRFE?periode=1-uke", "/aksje/KVST", "/aksje/LKSV"])
def test_navnene_og_merkene_staar_fritt(klient, base, tmp_path, adresse, bredde):  # noqa: F811
    """Ville feilet uten merkene og rutene (før byggingen), eller hvis et navn,
    et merke eller en rute gikk ut over SVG-en eller lå oppå et annet."""
    side = klient.get(adresse).get_data(as_text=True)
    r = _kjoer(side, tmp_path, bredde, MAAL)
    assert r["klasse"] == ("graf" if bredde == 1280 else "graf smal"), r
    assert r["merker"] == 3 and r["ruter"] == 1, r
    for navn in (
        "50-dagers snitt (Trend)",
        "Lyst bånd: vanlig sving",
        "(Bevegelse)",
        "Grense (Interesse)",
        "Vanlig volum",
    ):
        assert navn in r["navn"], (navn, r)
    assert r["utenfor"] == [] and r["overlapp"] == [], r
