"""Story 8.38, gjennomgangen (TH18): skriptet på «Følg en aksje» målt i
nettleseren (AK10, AK11).

Som test_omvisningen_8_37c_nettleser.py: siden lages av Flasks testklient
mot demobasen i tmp_path og åpnes fra fila i Edge eller Chrome uten hode,
uten server og uten noe fra nettet (AD-8). Omvisningen er ikke i gang.
"""

from test_omvisningen_8_37c import demomal, klient  # noqa: F401
from test_omvisningen_8_37c_nettleser import _kjoer, pytestmark  # noqa: F401
from test_omvisningen_8_37c_nettleser_svarene import _foer

GRUNNEN = """
  await vent(80);
  const felt = document.querySelector("input[data-folgsok]");
  if (window.SOEK) { felt.value = window.SOEK; felt.dispatchEvent(new Event("input", {bubbles: true})); }
  if (window.VELG) {
    const valg = document.querySelector(`input[name=omsetning][value=${window.VELG}]`);
    valg.checked = true;
    valg.form.dispatchEvent(new Event("change", {bubbles: true}));
  }
  await vent(80);
  const ingen = document.getElementById("ingen-treff");
  const vis = ingen.querySelector(".vis-alle");
  const r = vis.getBoundingClientRect();
  ferdig({
    skjult: ingen.hidden,
    grunn: ingen.querySelector(".grunn").textContent,
    ingen: ingen.dataset.ingen,
    over: ingen.dataset.grunnOver,
    vis: r.width > 0 && r.height > 0 && getComputedStyle(vis).visibility === "visible",
    alle: Array.from(document.querySelectorAll("#filteret a.valgbrikke")).map((a) => a.textContent.trim()),
  });
"""


def test_tomt_soek_gir_teksten_fra_foer_og_vis_alle(klient, tmp_path):  # noqa: F811
    """Ville feilet hvis skriptet ikke viste grunnen og «Vis alle» når et søk
    gir en tom liste (AK10, AK11)."""
    html = klient.get("/folg").data.decode("utf-8")
    r = _kjoer(html, tmp_path, 1366, 768, GRUNNEN, _foer("/folg", vist="ja", ekstra="window.SOEK = 'zzzz';"))
    assert r["skjult"] is False and r["grunn"] == r["ingen"] and r["vis"] is True, r
    assert "Vis alle" not in r["alle"], r


def test_tom_knapp_gir_sin_egen_grunn(klient, tmp_path, monkeypatch):  # noqa: F811
    """Ville feilet hvis skriptet satte teksten fra før når «Over …» velges
    og har 0 (AK10). Grensen settes over alle aksjene, så ingen er over den;
    knappen er grå, så den velges av testen."""
    import valg

    monkeypatch.setattr(valg, "GRENSE_MNOK", 10**9)
    html = klient.get("/folg").data.decode("utf-8")
    r = _kjoer(html, tmp_path, 1366, 768, GRUNNEN, _foer("/folg", vist="ja", ekstra="window.VELG = 'over';"))
    assert r["skjult"] is False and r["over"] and r["grunn"] == r["over"] and r["grunn"] != r["ingen"], r
    assert r["vis"] is True, r
