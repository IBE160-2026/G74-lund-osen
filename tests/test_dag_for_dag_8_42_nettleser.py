"""Story 8.42 (AK6, spørsmål 8): en dag valgt i kalenderen i datofeltet vises
med en gang, uten «Vis dagen», på alle fire sidene. Skrevet med tastaturet
vises ingenting før Enter eller «Vis dagen», og en dato utenfor min og max
eller en halv dato sender ingenting. Prøvd i Edge eller Chrome uten hode, med
fremgangsmåten i test_hjelpefeltet.py: ingen server og ingenting fra nettet
(AD-8). Testen teller sendingene: requestSubmit og submit telles og sender
ikke, så siden blir stående. Testbasen ligger i tmp_path (regel 22).
"""

import os
import re

import pytest

from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

SIDENE = ["/", "/min-liste?vis=alle", "/boersometer", "/aksje/BRFE"]

# Før hjelp.js: sendingene telles og stoppes, så testskriptet kan fortsette.
FOER = (
    "<script>window.__sendt = 0;"
    "HTMLFormElement.prototype.requestSubmit = function () { window.__sendt++; };"
    "HTMLFormElement.prototype.submit = function () { window.__sendt++; };"
    "addEventListener('submit', (e) => { window.__sendt++; e.preventDefault(); }, true);</script>"
)

PROEVEN = r"""
const felt = document.getElementById('velg-dag');
const r = {finnes: !!felt, min: felt && felt.min, max: felt && felt.max};
const send = (verdi, taster) => {
  window.__sendt = 0;
  for (const k of taster) felt.dispatchEvent(new KeyboardEvent('keydown', {key: k, bubbles: true}));
  felt.value = verdi;
  felt.dispatchEvent(new Event('input', {bubbles: true}));
  felt.dispatchEvent(new Event('change', {bubbles: true}));
  return window.__sendt;
};
const dagFoer = (iso) => { const d = new Date(iso + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() - 1); return d.toISOString().slice(0, 10); };
if (felt) {
  r.kalender = send(felt.min, []);
  r.halv = send('', []);
  r.utenfor = send(dagFoer(felt.min), []);
  // En ny visning av siden: tastaturet først, så en gyldig dato.
  r.tastatur = send(felt.max, ['1']);
}
ferdig(r);
"""


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def test_skjemaet_og_knappen_staar_uten_skript(versjon):
    """Ville feilet hvis skjemaet med GET eller «Vis dagen» var borte, så
    datofeltet ikke virket uten skript."""
    for adresse in SIDENE:
        side = versjon.get(adresse).get_data(as_text=True)
        skjema = re.search(r'<li class="datoen">\s*<form method="get"(.*?)</form>', side, re.DOTALL)
        assert skjema, adresse
        assert '<button type="submit"' in skjema.group(1) and "Vis dagen</button>" in skjema.group(1), adresse


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("adresse", SIDENE)
def test_kalenderen_sender_tastaturet_venter(versjon, tmp_path, adresse):
    """Ville feilet før byggingen, da et valg i kalenderen ikke sendte noe
    (kalender 0), eller hvis en tast, en halv dato eller en dato utenfor min
    og max sendte skjemaet."""
    side = versjon.get(adresse).get_data(as_text=True)
    r = _kjoer(side, tmp_path, 1280, PROEVEN, foer=FOER)
    assert r["finnes"] and r["min"] and r["max"], r
    assert r["kalender"] == 1, r
    assert r["halv"] == 0 and r["utenfor"] == 0 and r["tastatur"] == 0, r


# Gjennomgangen 11.12 (L11, TH4, BL15): en tast, så et trykk i feltet og et
# valg i kalenderen, sender én gang. Enter etter tasting stoppes ikke av
# skriptet (dispatchEvent gir true), og change etterpå sender ikke en gang
# til, så nettleserens egen sending ved Enter er den eneste.
TAST_SAA_KALENDER = r"""
const felt = document.getElementById('velg-dag');
const r = {finnes: !!felt};
if (felt) {
  const tast = (k) => felt.dispatchEvent(new KeyboardEvent('keydown', {key: k, bubbles: true, cancelable: true}));
  const velg = (verdi) => {
    felt.value = verdi;
    felt.dispatchEvent(new Event('input', {bubbles: true}));
    felt.dispatchEvent(new Event('change', {bubbles: true}));
  };
  window.__sendt = 0;
  tast('1');
  felt.dispatchEvent(new PointerEvent('pointerdown', {bubbles: true}));
  velg(felt.max);
  r.tast_saa_kalender = window.__sendt;
  window.__sendt = 0;
  tast('2');
  felt.value = felt.min;
  felt.dispatchEvent(new Event('input', {bubbles: true}));
  r.enter_ikke_stoppet = tast('Enter');
  felt.dispatchEvent(new Event('change', {bubbles: true}));
  r.enter_og_change = window.__sendt;
}
ferdig(r);
"""


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("adresse", SIDENE)
def test_tast_saa_kalenderen_og_enter(versjon, tmp_path, adresse):
    """Gjennomgangen 11.12 (L11): ville feilet hvis et trykk i feltet etter
    en tast ikke lot kalenderen sende (pointerdown), hvis skriptet stoppet
    Enter, eller hvis change etter Enter sendte en gang til."""
    side = versjon.get(adresse).get_data(as_text=True)
    r = _kjoer(side, tmp_path, 1280, TAST_SAA_KALENDER, foer=FOER)
    assert r["finnes"], r
    assert r["tast_saa_kalender"] == 1, r
    assert r["enter_ikke_stoppet"] is True and r["enter_og_change"] == 0, r


RADENE = r"""
const ul = document.querySelector('ul.dagforklaring');
const li = ul ? [...ul.querySelectorAll('li.daglangt > p')].map((e) => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.bottom]; }) : [];
ferdig({finnes: !!ul, li});
"""


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [390, 1280, 1920])
def test_forklaringen_star_som_rader(versjon, tmp_path, bredde):
    """Gjennomgangen 11.12 (L6, AKF4): ville feilet med forklaringen over
    kalenderen i flere kolonner (flex-wrap), når AK1 sier rader: hver rad
    begynner ved samme venstre kant, under den forrige.

    Rettet 2026-12-30 (story 8.61): gjelder linjene i det lange kortet. De
    fire kortene over står på rad, og måles i
    test_signalet_dag_for_dag_8_61.py."""
    side = versjon.get("/aksje/BRFE").get_data(as_text=True)
    r = _kjoer(side, tmp_path, bredde, RADENE)
    assert r["finnes"] and len(r["li"]) >= 3, r
    venstre = {round(x[0]) for x in r["li"]}
    assert len(venstre) == 1, r["li"]
    for forrige, neste in zip(r["li"], r["li"][1:], strict=False):
        assert neste[1] >= forrige[2] - 0.5, (forrige, neste)
