"""U140: den gule ringen rundt alle tre sjekkene i omvisningen.

Gruppens svar 14.12 kl. 13:25 («Rettet, og flytt boksen», rådet anbefalte
det): steget «Hvorfor … fikk … av 3» på aksjesiden ringer alt inn alle tre
kortene og summen, men ved 1366 × 768 dekket boksen prikken i det tredje
kortet, så den ringen ble ikke tegnet. Boksen i steget er nå bredere og
lavere («bred»), så alle tre prikkene får ringen. Prøvd i nettleseren i
test_omvisningen_8_37c_nettleser.py, der unntaket for steg 14 er tatt bort.
Dokumenttest uten nettleser.
"""

import re
from pathlib import Path

import omvisning

STIL = Path(__file__).resolve().parents[1] / "src" / "static" / "stil.css"
HJELP = Path(__file__).resolve().parents[1] / "src" / "static" / "hjelp.js"


def _steg14():
    import inspect

    kilde = inspect.getsource(omvisning)
    m = re.search(r"_steg\(\s*14,.*?\n        \),", kilde, re.DOTALL)
    assert m, "fant ikke steg 14"
    return m.group(0)


def test_steg_14_har_den_brede_boksen():
    """Ville feilet uten boks="bred" i steg 14."""
    assert 'boks="bred"' in _steg14()


def test_steg_14_ringer_alle_tre_kortene_og_prikkene():
    """Ville feilet hvis steget ringet bare signalstyrken, ikke kortene med
    T, B og I, summen og prikkene."""
    s = _steg14()
    assert '".sjekkort-rad"' in s and '"p.sumrad"' in s and '".sjekkort .skala .prikk"' in s


def test_den_brede_boksen_i_stilen_og_skriptet():
    """Ville feilet uten regelen for .omvisning.bred i stilen, eller uten at
    hjelp.js setter klassen når steget har boks="bred"."""
    stil = STIL.read_text(encoding="utf-8")
    assert re.search(r"\.omvisning\.bred\s*\{[^}]*width:\s*min\(640px", stil)
    assert 'boksen.classList.toggle("bred", s.boks === "bred")' in HJELP.read_text(encoding="utf-8")
    assert '"omvisning-smal", "oeverst", "bred"' in HJELP.read_text(encoding="utf-8")
