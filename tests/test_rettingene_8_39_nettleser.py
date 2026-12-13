"""Story 8.39: rettingene etter gjennomgangen 11.12, målt i Edge eller Chrome
uten hode (spec-8-39-kursgrafen.md, «Gjennomgangen 11.12 og gruppens svar»).

Rettingen kl. 11:30 og T2: navnene i kursgrafen kan leses, med full dekning,
hvit kant og nok kontrast, og den gule streken foran «Grense (Interesse)» har
fargen til streken i volumet. T7 (TH4): merkene i steg 15 har fargen, fyllet og
streken til merkene i grafen. TH17: raden for justeringsdagen faller bort når
grafen ikke har en strek. Spørsmål 20 og 21 (svarene kl. 13:45 og 14:25):
steg 15 er delt i to, og det hvert av dem forklarer, synes helt under boksen. Fremgangsmåten er den i test_hjelpefeltet.py og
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


def _steg_15(klient, tmp_path, adresse: str, nr: int = 15) -> dict:  # noqa: F811
    """Steg 15 eller 16: spørsmål 21 delte steget om kursgrafen i to."""
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get(adresse).data.decode("utf-8")
    steg = dataene(html)["steg"]
    i = next(j for j, s in enumerate(steg) if s["nr"] == nr)
    return _kjoer(html, tmp_path, 1366, 768, STEG_15, _foer(adresse, i, aksjen))


def test_merkene_i_steg_15_er_tegnet_som_i_grafen(klient, tmp_path):  # noqa: F811
    """T7 (TH4): ville feilet hvis et merke i steg 15 eller 16 fikk en annen farge,
    et annet fyll, en annen dekkevne eller en annen strek enn merket med samme
    element og klasse i grafen, for eksempel med en regel bare for grafen."""
    femten = _steg_15(klient, tmp_path / "15", "/aksje/BRFE")
    seksten = _steg_15(klient, tmp_path / "16", "/aksje/BRFE", 16)
    assert femten["tittel"] == "Linjene i grafen" and seksten["tittel"] == "Merkene på kurslinja", (femten, seksten)
    # Spørsmål 21: seks merker for linjene. Story 8.44 (AK38, gruppens svar
    # 12.12 kl. 14:08): seks for merkene på kurslinja, med «Regnet i ettertid».
    assert len(femten["merker"]) == 6 and femten["ulike"] == [], femten
    assert len(seksten["merker"]) == 6 and seksten["ulike"] == [], seksten


PLASSEN_I_STEG_15 = r"""
  window.dispatchEvent(new PageTransitionEvent("pageshow", {persisted: true}));
  await vent(80);
  const boks = document.querySelector(".omvisning");
  const r = (el) => { const x = el.getBoundingClientRect(); return [x.top, x.bottom, x.left, x.right]; };
  const svg = Array.from(document.querySelectorAll("main figure svg.graf")).find((s) => s.getBoundingClientRect().width > 0);
  const innhold = boks.querySelector(".omvisning-innhold");
  // Navnene i forklaringen, de grå merkene og navnene i volumfeltet.
  const navn = Array.from(svg.querySelectorAll("text.linjenavn, g.grafmerke, .volumfelt text.volumnavn"))
    .map((t) => ({tekst: t.textContent.trim(), m: r(t)}));
  // Merkene på kurslinja: prikkene for dagene og strekene for justeringsdagene.
  const merker = Array.from(svg.querySelectorAll(".signaldag, line.justeringsdag"))
    .filter((e) => e.getClientRects().length).map((e) => ({klasse: e.getAttribute("class"), m: r(e)}));
  const ring = document.querySelector(".omvisning-ring.stor");
  ferdig({tittel: boks.querySelector("h2").textContent, boks: r(boks), grafen: r(svg), klasse: svg.getAttribute("class"),
          navn, merker, ring: ring ? r(ring) : null, kurs: r(svg.querySelector("polyline.kurslinje")),
          rader: boks.querySelectorAll("li.omvisning-rad").length,
          soeyler: Math.min(...Array.from(svg.querySelectorAll("rect.volumsoeyle")).map((e) => e.getBoundingClientRect().top)),
          innhold: [innhold.scrollHeight, innhold.clientHeight], hoeyde: innerHeight, vid: innerWidth,
          bredest: document.documentElement.scrollWidth, rullet: scrollY});
"""

# Spørsmål 21 (svaret 11.12 kl. 14:25): steg 15 er delt i to.
LINJENE = "Linjene i grafen"
MERKENE = "Merkene på kurslinja"


def _innenfor(m, bredde: int, hoeyde: int) -> bool:
    return m[0] >= -0.5 and m[1] <= hoeyde + 0.5 and m[2] >= -0.5 and m[3] <= bredde + 0.5


def _plassen(klient, tmp_path, tittel: str, bredde: int, hoeyde: int) -> dict:  # noqa: F811
    aksjen = dataene(klient.get("/").data.decode("utf-8"))["aksjen"]
    html = klient.get("/aksje/BRFE").data.decode("utf-8")
    steg = dataene(html)["steg"]
    titlene = [s["tittel"] for s in steg]
    assert tittel in titlene, titlene
    i = titlene.index(tittel)
    r = _kjoer(html, tmp_path, bredde, hoeyde, PLASSEN_I_STEG_15, _foer("/aksje/BRFE", i, aksjen))
    assert r["tittel"] == tittel, r
    assert r["klasse"] == ("graf smal" if bredde == 390 else "graf"), r
    assert r["bredest"] <= bredde, r
    return r


def _under_boksen(m, boks, bredde: int, hoeyde: int) -> bool:
    """Helt under boksen, som står øverst, og helt i vinduet."""
    return m[0] >= boks[1] - 0.5 and _innenfor(m, bredde, hoeyde)


def _fri_for_boksen(m, boks, bredde: int, hoeyde: int) -> bool:
    """Story 8.44 (AK38): helt utenfor boksen nede til høyre, og helt i vinduet."""
    utenfor = m[1] <= boks[0] + 0.5 or m[0] >= boks[1] - 0.5 or m[3] <= boks[2] + 0.5 or m[2] >= boks[3] - 0.5
    return utenfor and _innenfor(m, bredde, hoeyde)


def _boksen_og_synes(boks, bredde: int, hoeyde: int):
    """Story 8.44 (AK38, gruppens ønske 12.12 kl. 18:21): boksen står øverst
    bare ved 390 px. Ellers står den nede til høyre som i de andre stegene,
    og det som skal synes, står utenfor den. Gir testen for det som synes."""
    if bredde < 640:
        assert boks[0] <= 16.5, ("boksen øverst", boks)
        return _under_boksen
    assert boks[1] >= hoeyde - 16.5 and boks[3] >= bredde - 16.5, ("boksen nede til høyre", boks)
    return _fri_for_boksen


STOERRELSENE_21 = [(390, 844), (1280, 800), (1920, 1080)]


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE_21)
def test_linjene_i_grafen_synes_under_boksen(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Spørsmål 20 og 21 (svarene 11.12 kl. 13:45 og 14:25): ville feilet hvis
    boksen i steget om linjene ikke sto øverst, eller hvis grafen med volumet,
    et navn i forklaringen eller volumfeltet, et grått merke eller ringen ikke
    sto helt under boksen og i vinduet. Ved 390 × 844 sto seks av de sju
    navnene under boksen nederst (tabellen under «Spørsmål 13»), og med alle
    radene i én boks øverst gikk grafen under vinduet (spørsmål 21).
    Story 8.44 (AK38, ønsket 12.12 kl. 18:21): ved 1280 og 1920 står boksen
    nede til høyre, og grafen, navnene og ringen står utenfor den."""
    r = _plassen(klient, tmp_path, LINJENE, bredde, hoeyde)
    boks = r["boks"]
    synes = _boksen_og_synes(boks, bredde, hoeyde)
    assert synes(r["grafen"], boks, bredde, hoeyde), ("grafen", r)
    assert len([n for n in r["navn"] if n["tekst"] and n["tekst"] not in "TBI"]) >= 8, r
    for n in r["navn"]:
        assert synes(n["m"], boks, bredde, hoeyde), ("navn", n, r)
    assert r["ring"] and synes(r["ring"], boks, bredde, hoeyde), ("ringen", r)
    assert r["ring"][2] <= r["grafen"][2] and r["ring"][1] >= r["grafen"][1], ("ringen rundt hele grafen", r)


@pytest.mark.parametrize(("bredde", "hoeyde"), STOERRELSENE_21)
def test_merkene_paa_kurslinja_synes_under_boksen(klient, tmp_path, bredde, hoeyde):  # noqa: F811
    """Spørsmål 21 (svaret 11.12 kl. 14:25): ville feilet hvis boksen i
    steget om merkene ikke sto øverst, eller hvis kurslinja, en prikk for en
    dag, streken for justeringsdagen eller ringen rundt kurslinja ikke sto
    helt under boksen og i vinduet. Story 8.44 (AK38, ønsket 12.12 kl.
    18:21): ved 1280 og 1920 står boksen nede til høyre, og kurslinja,
    merkene og ringen står utenfor den."""
    r = _plassen(klient, tmp_path, MERKENE, bredde, hoeyde)
    boks = r["boks"]
    synes = _boksen_og_synes(boks, bredde, hoeyde)
    assert synes(r["kurs"], boks, bredde, hoeyde), ("kurslinja", r)
    assert r["merker"] and any("justeringsdag" in m["klasse"] for m in r["merker"]), r
    for m in r["merker"]:
        assert synes(m["m"], boks, bredde, hoeyde), ("merke", m, r)
    assert r["ring"] and synes(r["ring"], boks, bredde, hoeyde), ("ringen", r)
    # Ringen er rundt kurslinja, ikke rundt hele grafen.
    assert r["ring"][1] - r["ring"][0] < r["grafen"][1] - r["grafen"][0], ("ringen rundt kurslinja", r)


# Story 8.44 (AK38, gruppens svar 12.12 kl. 14:08): seks og fem rader, med
# «Regnet i ettertid». KVST har fortsatt én rad mindre, uten justeringsdagen.
@pytest.mark.parametrize(("adresse", "rader"), [("/aksje/BRFE", 6), ("/aksje/KVST", 5)])
def test_raden_for_justeringsdagen_bare_med_streken(klient, tmp_path, adresse, rader):  # noqa: F811
    """TH17: ville feilet hvis raden for justeringsdagen sto på en aksje uten
    strek i grafen (KVST), eller manglet på BRFE, som har streken. Raden står
    i steg 16 etter spørsmål 21."""
    r = _steg_15(klient, tmp_path, adresse, 16)
    assert r["rader"] == rader, r
