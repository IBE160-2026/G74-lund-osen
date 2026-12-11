"""Story 8.39: rettingene etter gjennomgangen 11.12, målt i Edge eller Chrome
uten hode (spec-8-39-kursgrafen.md, «Gjennomgangen 11.12 og gruppens svar»).

Rettingen kl. 11:30 og T2: navnene i kursgrafen kan leses, med full dekning,
hvit kant og nok kontrast, og den gule streken foran «Grense (Interesse)» har
fargen til streken i volumet. T7 (TH4): merkene i steg 15 har fargen, fyllet og
streken til merkene i grafen. TH17: raden for justeringsdagen faller bort når
grafen ikke har en strek. Fremgangsmåten er den i test_hjelpefeltet.py og
test_omvisningen_8_37c_nettleser.py: ingen server og ingenting fra nettet
(AD-8). Testbasene ligger i tmp_path (regel 22).
"""

import os

import pytest

from test_hjelpefeltet import NETTLESER
from test_hjelpefeltet import _kjoer as _kjoer_side
from test_omvisningen_8_37c import dataene, demomal, klient  # noqa: F401
from test_omvisningen_8_37c_nettleser import _foer, _kjoer

pytestmark = pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")

NAVNENE = r"""
const svg = Array.from(document.querySelectorAll('svg.graf')).find((s) => s.getBoundingClientRect().width > 0);
const rgb = (s) => (s.match(/[\d.]+/g) || []).slice(0, 3).map(Number);
const lys = (c) => { const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const r = {klasse: svg.getAttribute('class'), navn: []};
for (const t of svg.querySelectorAll('text.linjenavn')) {
  const s = getComputedStyle(t);
  const a = Number(s.fillOpacity);
  // Fyllet blandet med hvitt etter dekkevnen, mot hvitt.
  const farge = rgb(s.fill).map((v) => v * a + 255 * (1 - a));
  r.navn.push({tekst: t.textContent.trim(), dekning: s.fillOpacity, kant: s.stroke, fyll: s.fill,
               kontrast: 1.05 / (lys(farge) + 0.05)});
}
const grense = svg.querySelector('text.linjenavn.grense');
// Streken foran ordene: et stykke av den gule streken, ikke streken i volumet.
const foran = Array.from(svg.querySelectorAll('line.grensestrek'));
const volumet = svg.querySelector('polyline.grensestrek');
r.strek = foran.map((e) => getComputedStyle(e).stroke);
r.volumstrek = volumet ? getComputedStyle(volumet).stroke : null;
r.strekForan = foran.map((e) => e.getBoundingClientRect().right <= grense.getBoundingClientRect().left + 0.5);
ferdig(r);
"""


@pytest.mark.parametrize("bredde", [1280, 390])
@pytest.mark.parametrize("adresse", ["/aksje/BRFE", "/aksje/KVST"])
def test_navnene_kan_leses_og_den_gule_streken(klient, tmp_path, adresse, bredde):  # noqa: F811
    """T2: ville feilet med B-navnet i båndets dekkevne (0,16) og uten hvit
    kant. Rettingen kl. 11:30: ville feilet uten en gul strek foran «Grense
    (Interesse)» i fargen til streken i volumet, eller med teksten i en annen
    farge enn brunt."""
    r = _kjoer_side(klient.get(adresse).get_data(as_text=True), tmp_path, bredde, NAVNENE)
    assert r["klasse"] == ("graf" if bredde == 1280 else "graf smal"), r
    assert len(r["navn"]) == 7, r
    for navn in r["navn"]:
        assert navn["dekning"] == "1", navn
        assert navn["kant"] == "rgb(255, 255, 255)", navn
        assert navn["kontrast"] >= 4.5, navn
    assert next(n for n in r["navn"] if n["tekst"] == "Grense (Interesse)")["fyll"] == "rgb(107, 78, 0)", r
    assert r["strek"] and set(r["strek"]) == {r["volumstrek"]} == {"rgb(166, 124, 0)"}, r
    assert all(r["strekForan"]), r


STEG_15 = r"""
  window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
  await vent(80);
  const boks = document.querySelector(".omvisning");
  const grafen = document.querySelector("svg.graf:not(.smal)");
  const egenskaper = ["stroke", "fill", "fillOpacity", "strokeWidth", "strokeDasharray"];
  const ulike = [];
  const merker = [];
  for (const m of boks.querySelectorAll("svg.omvisning-graf > *")) {
    const klasse = m.getAttribute("class");
    const velger = m.tagName.toLowerCase() + "." + klasse.split(" ").join(".");
    // Samme klasse, ikke flere: «signaldag positiv ettertid» er et annet merke.
    let ved = Array.from(grafen.querySelectorAll(velger)).find((e) => e.getAttribute("class") === klasse);
    let satt = false;
    // Prikkene står i grafen bare de dagene aksjen skilte seg ut: da prøves
    // et merke med samme element og klasse satt inn i grafen.
    if (!ved) { ved = m.cloneNode(true); grafen.append(ved); satt = true; }
    const a = getComputedStyle(m), b = getComputedStyle(ved);
    for (const e of egenskaper) if (a[e] !== b[e]) ulike.push([velger, e, a[e], b[e]]);
    merker.push(velger);
    if (satt) ved.remove();
  }
  ferdig({tittel: boks.querySelector("h2").textContent, rader: boks.querySelectorAll("li.omvisning-rad").length,
          merker, ulike});
"""


def _steg_15(klient, tmp_path, adresse: str) -> dict:  # noqa: F811
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get(adresse).data.decode("utf-8")
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == 15)
    return _kjoer(html, tmp_path, 1366, 768, STEG_15, _foer(adresse, i, aksjen))


def test_merkene_i_steg_15_er_tegnet_som_i_grafen(klient, tmp_path):  # noqa: F811
    """T7 (TH4): ville feilet hvis et merke i steg 15 fikk en annen farge,
    et annet fyll, en annen dekkevne eller en annen strek enn merket med samme
    element og klasse i grafen, for eksempel med en regel bare for grafen."""
    r = _steg_15(klient, tmp_path, "/aksje/BRFE")
    assert r["tittel"] == "Kursgrafen: hva linjene betyr", r
    assert len(r["merker"]) == 11 and r["ulike"] == [], r


@pytest.mark.parametrize(("adresse", "rader"), [("/aksje/BRFE", 11), ("/aksje/KVST", 10)])
def test_raden_for_justeringsdagen_bare_med_streken(klient, tmp_path, adresse, rader):  # noqa: F811
    """TH17: ville feilet hvis raden for justeringsdagen sto på en aksje uten
    strek i grafen (KVST), eller manglet på BRFE, som har streken."""
    r = _steg_15(klient, tmp_path, adresse)
    assert r["rader"] == rader, r
