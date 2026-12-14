"""Overskriftsraden i «Dine egne aksjer» (gruppens svar 14.12 kl. 19:23,
rådet anbefalte det): den svarte raden «Selskap / Status» var for høy, med et
tomt felt under teksten. Kolonneradene er 64 px, og de andre tabellene fyller
høyden med en linje under navnet (.under) eller en hjelpeknapp; denne har bare
én linje. Raden er nå så høy som teksten og luften over og under den.

Målt i nettleseren, som de andre nettlesertestene (test_hjelpefeltet._kjoer).
Testbasen ligger under tmp_path (regel 22), og ingen test gjør nettkall (AD-8).
"""

import os

import pytest

from test_aksjer_som_venter_8_34 import _foelg, base, faste_bransjer, klient  # noqa: F401
from test_hjelpefeltet import NETTLESER, _kjoer

pytestmark = pytest.mark.skipif(
    NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome å måle tabellene i"
)

SKRIPT = """
  const h = (velger) => { const r = document.querySelector(velger); return r ? r.getBoundingClientRect().height : null; };
  const th = document.querySelector('.egnetabell thead th');
  const s = th ? getComputedStyle(th) : null;
  ferdig({egne: h('.egnetabell thead tr'), andre: h('.tabellboks:not(.egnetabell) thead tr'),
          luft: s ? [parseFloat(s.paddingTop), parseFloat(s.paddingBottom)] : null});
"""


def test_overskriftsraden_er_lav_uten_tomt_felt(klient, tmp_path):  # noqa: F811
    """Ville feilet med raden på 64 px fra de andre tabellene, der teksten
    står øverst og feltet under er tomt, eller med mer luft under teksten
    enn over."""
    _foelg(klient, "NYA")
    html = klient.get("/").data.decode("utf-8")
    r = _kjoer(html, tmp_path, 1366, SKRIPT)
    assert r["egne"] is not None and r["andre"] is not None, r
    assert r["egne"] <= 48, r
    assert r["egne"] < r["andre"], r
    topp, bunn = r["luft"]
    assert abs(topp - bunn) <= 1, r
