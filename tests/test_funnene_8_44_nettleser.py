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


# --- AK35: stjernen lar siden stå ---------------------------------------------

STJERNEN = r"""
const skjema = document.getElementById('rad-%(symbol)s');
const tr = skjema.closest('tr');
tr.scrollIntoView({block: 'center'});
await vent(100);
const alle = Array.from(document.querySelectorAll('tr [id^="rad-"]')).map((el) => el.closest('tr'));
// Raden over, eller raden under når raden er øverst (BRFE i demoen).
const over = alle[alle.indexOf(tr) - 1] || alle[alle.indexOf(tr) + 1];
sessionStorage.setItem('test-foer', JSON.stringify({topp: tr.getBoundingClientRect().top,
  over: over.querySelector('[id^="rad-"]').id, overTopp: over.getBoundingClientRect().top}));
// Skjemaet sendes ikke herfra: hendelsen går, og neste side er svaret.
skjema.addEventListener('submit', (e) => e.preventDefault());
skjema.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
// AK35 (vinduet 13.12 kl. 01:2x): skriptet legger plass=lagret i skjemaet.
const plass = skjema.querySelector('input[name="plass"]');
sessionStorage.setItem('test-plass', plass ? plass.value : '');
location.href = 'neste.html%(hash)s';
"""

ETTER = r"""
await vent(400);
const foer = JSON.parse(sessionStorage.getItem('test-foer'));
const finn = (id) => { const el = document.getElementById(id); const tr = el && el.closest('tr');
                      return tr && tr.getClientRects().length ? tr : null; };
const tr = finn('rad-%(symbol)s');
const r = tr ? {raden: true, topp: tr.getBoundingClientRect().top, foer: foer.topp}
             : {raden: false, topp: finn(foer.over).getBoundingClientRect().top, foer: foer.overTopp};
r.i_vinduet = r.topp >= 0 && r.topp < innerHeight;
r.plass = sessionStorage.getItem('test-plass');
ferdig(r);
"""


@pytest.mark.parametrize("bredde", [390, 1280])
@pytest.mark.parametrize(
    "adresse, symbol",
    [("/", "HVDO"), ("/", "BRFE"), ("/min-liste?vis=alle", "HVDO"), ("/min-liste", "BRFE")],
)
def test_stjernen_lar_siden_staa(klient, tmp_path, bredde, adresse, symbol):  # noqa: F811
    """AK35: raden, eller raden over når raden blir borte (BRFE ut av Min
    liste uten «Alle»; raden under når den er øverst), står på samme sted i
    vinduet før og etter trykket (±1 px). Ville feilet med siden ved raden (#rad-…) eller ved
    #aksjetoppen, som før."""
    foer = klient.get(adresse).get_data(as_text=True)
    # BRFE er merket i demoen og tas ut; HVDO er ikke merket og tas inn.
    til = "fjern" if symbol == "BRFE" else "merk"
    # Skjemaet sendes med plass=lagret, som skriptet legger i det (r["plass"]),
    # og svaret har da ikke ankeret (vinduet 13.12 kl. 01:2x).
    data = {"symbol": symbol, "til": til, "tilbake": adresse, "plass": "lagret"}
    svar = klient.post("/min-liste/merk", data=data)
    assert svar.status_code == 303
    sti, _, anker = svar.headers["Location"].partition("#")
    etter = klient.get(sti).get_data(as_text=True)
    ledd = {"symbol": symbol, "hash": f"#{anker}" if anker else ""}
    r = _kjoer(foer, tmp_path, bredde, STJERNEN % ledd, neste=(etter, ETTER % ledd))
    assert r["plass"] == "lagret", (adresse, symbol, bredde, r)
    assert abs(r["topp"] - r["foer"]) <= 1, (adresse, symbol, bredde, r)
    assert r["i_vinduet"], (adresse, symbol, bredde, r)
