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


# --- AK19: «Alle» og «Min liste» lar siden stå --------------------------------

PERIODEHODET = r"""
const hode = document.querySelector('div.periodehode');
ferdig({topp: hode ? hode.getBoundingClientRect().top : null, y: scrollY,
        felt: !!document.getElementById('velg-dag'),
        knapper: Array.from(document.querySelectorAll('div.periodehode a, div.periodehode button'))
          .filter((k) => k.getClientRects().length)
          .every((k) => { const b = k.getBoundingClientRect(); return b.bottom > 0 && b.top < innerHeight; }),
        lenker: Array.from(document.querySelectorAll('nav.visvalg a.visknapp')).map((a) => a.getAttribute('href'))});
"""


def _rull_til(anker: str) -> str:
    """Skriptet som ruller til ankeret, som nettleseren gjør med en adresse
    som ender på #anker, og så måler."""
    return f"document.getElementById('{anker}').scrollIntoView(); await vent(100);" + PERIODEHODET


@pytest.mark.parametrize("bredde", [390, 1280, 1920])
@pytest.mark.parametrize("adresse", ["/", "/min-liste"])
def test_alle_og_min_liste_lar_siden_staa(klient, tmp_path, bredde, adresse):  # noqa: F811
    """AK19 (spørsmål 13): siden står som etter et trykk på en pil i datoene
    (#perioden). Etter «Alle» og «Min liste» er toppen av div.periodehode på
    samme sted (±1 px), og periodeknappene er i vinduet. Ville feilet med
    #aksjetoppen, som før."""
    foer = _kjoer(klient.get(adresse).get_data(as_text=True), tmp_path / "foer", bredde, _rull_til("perioden"))
    assert foer["topp"] is not None and foer["knapper"], foer
    for lenke in foer["lenker"]:
        sti, _, anker = lenke.replace("&amp;", "&").partition("#")
        html = klient.get(sti).get_data(as_text=True)
        etter = _kjoer(html, tmp_path / anker / str(abs(hash(sti))), bredde, _rull_til(anker))
        assert abs(etter["topp"] - foer["topp"]) <= 1, (lenke, foer["topp"], etter["topp"])
        assert etter["knapper"] and etter["felt"] == foer["felt"], (lenke, etter)
