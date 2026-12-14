"""Story 8.44, prøvd i Edge eller Chrome uten hode, med fremgangsmåten i
test_hjelpefeltet.py: ingen server og ingenting fra nettet (AD-8). Sidene er
fra demoen i en testbase i tmp_path (regel 22).
"""

import pytest

from test_hjelpefeltet import _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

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
    # Gjennomgangen 13.12 (TH11): vent til rullingen står stille tre målinger
    # på rad, 20 ms mellom, høyst 2 s, i stedet for 100 ms. Med setTimeout
    # (vent), ikke requestAnimationFrame, som ikke alltid kommer med
    # --virtual-time-budget (kjøringen 14.12 kl. 01:16).
    return (
        f"document.getElementById('{anker}').scrollIntoView();"
        " for (let y = null, like = 0, n = 0; like < 3 && n < 100; n++) {"
        " await vent(20);"
        " like = window.scrollY === y ? like + 1 : 0; y = window.scrollY; }"
    ) + PERIODEHODET


@pytest.mark.parametrize("bredde", [390, 1280, 1920])
@pytest.mark.parametrize("adresse", ["/", "/min-liste"])
@pytest.mark.parametrize("hvilken", ["klient", "ekte"])
def test_alle_og_min_liste_lar_siden_staa(request, tmp_path, bredde, adresse, hvilken):
    """AK19 (spørsmål 13): siden står som etter et trykk på en pil i datoene
    (#perioden). Etter «Alle» og «Min liste» er toppen av div.periodehode på
    samme sted (±1 px), og periodeknappene er i vinduet. Ville feilet med
    #aksjetoppen, som før. Gjennomgangen 13.12 (TH10): i demoen og i den ekte
    versjonen."""
    k = request.getfixturevalue(hvilken)
    foer = _kjoer(k.get(adresse).get_data(as_text=True), tmp_path / "foer", bredde, _rull_til("perioden"))
    assert foer["topp"] is not None and foer["knapper"], foer
    for lenke in foer["lenker"]:
        sti, _, anker = lenke.replace("&amp;", "&").partition("#")
        html = k.get(sti).get_data(as_text=True)
        etter = _kjoer(html, tmp_path / anker / str(abs(hash(sti))), bredde, _rull_til(anker))
        assert abs(etter["topp"] - foer["topp"]) <= 1, (lenke, foer["topp"], etter["topp"])
        assert etter["knapper"] and etter["felt"] == foer["felt"], (lenke, etter)


# --- AK20: luften i hjelpen til Børsometer ------------------------------------

LUFTEN = r"""
const v = document.getElementById('hjelp-boersometer');
v.showPopover();
await vent(100);
const r = {luft: []};
for (const p of v.querySelectorAll('p.merkerad')) {
  const forste = p.querySelector(':scope > .merkefelt:first-child');
  const proeve = forste && forste.querySelector(':scope > .proeve');
  if (!proeve) continue;
  const h = proeve.getBoundingClientRect().right;
  let x = null;
  for (let n = forste.nextSibling; n && x === null; n = n.nextSibling) {
    if (n.nodeType === Node.TEXT_NODE) {
      const i = n.data.search(/\S/);
      if (i < 0) continue;
      const omr = document.createRange();
      omr.setStart(n, i);
      omr.setEnd(n, i + 1);
      x = omr.getBoundingClientRect().left;
    } else if (n.nodeType === Node.ELEMENT_NODE) {
      x = n.getBoundingClientRect().left;
    }
  }
  r.luft.push(x - h);
}
ferdig(r);
"""


@pytest.mark.parametrize("bredde", [390, 1280, 1920])
def test_luften_i_hjelpen_til_boersometer(klient, tmp_path, bredde):  # noqa: F811
    """AK20 (spørsmål 15): høyst 12 px fra ruta til teksten i de tre radene
    med rammene. Ville feilet med 5,5 rem for ruta, som før."""
    r = _kjoer(klient.get("/boersometer").get_data(as_text=True), tmp_path, bredde, LUFTEN)
    assert len(r["luft"]) == 3, r
    assert all(0 <= luft <= 12 for luft in r["luft"]), (bredde, r["luft"])
