"""Story 8.44, AK35: svaret etter stjernen uten ankeret når skriptet har
lagret plassen (vinduet 13.12 kl. 01:2x).

CI på PR #218 viste at nettleseren kunne rulle til ankeret i adressen etter
at skriptet hadde rettet plassen. Skriptet legger derfor feltet plass=lagret
i skjemaet når det har lagret plassen, og da sender appen tilbake uten
ankeret. Uten skriptet er svaret som før, med ankeret. Ingen nettkall
(AD-8), og demoen i en testbase (regel 22).
"""

from pathlib import Path

from test_omvisningen_8_37c import _klient, demomal, klient  # noqa: F401

ROT = Path(__file__).resolve().parent.parent


def _merk(klient, symbol: str, til: str, tilbake: str, **ekstra) -> str:  # noqa: F811
    svar = klient.post("/min-liste/merk", data={"symbol": symbol, "til": til, "tilbake": tilbake, **ekstra})
    assert svar.status_code == 303
    return svar.headers["Location"]


def test_uten_ankeret_naar_plassen_er_lagret(klient):  # noqa: F811
    """Ville feilet hvis svaret hadde ankeret også når skriptet har lagret
    plassen, både når raden står og når den blir borte."""
    inn = _merk(klient, "HVDO", "merk", "/", plass="lagret")
    assert "#" not in inn, inn
    ut = _merk(klient, "BRFE", "fjern", "/min-liste", plass="lagret")
    assert "#" not in ut, ut


def test_med_ankeret_uten_skriptet(klient):  # noqa: F811
    """Ville feilet hvis stjernen uten skriptet mistet ankeret: til raden, og
    til «Aksjene» når raden blir borte, som før."""
    assert _merk(klient, "HVDO", "merk", "/").endswith("#rad-HVDO")
    assert _merk(klient, "BRFE", "fjern", "/min-liste").endswith("#aksjetoppen")
    # En annen verdi enn «lagret» gir ankeret som før.
    assert _merk(klient, "HVDO", "fjern", "/", plass="nei").endswith("#rad-HVDO")


def test_skriptet_legger_feltet_i_skjemaet():
    """Ville feilet hvis skriptet ikke la plass=lagret i skjemaet etter at
    plassen var lagret i sessionStorage."""
    js = (ROT / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
    blokk = js[js.index('const NOEKKEL = "ose-stjernen";') :]
    lagre = blokk.index("sessionStorage.setItem(")
    felt = blokk.index('"lagret"')
    assert lagre < felt < blokk.index("const tilbake = ")
    assert 'name = "plass"' in blokk or "name = 'plass'" in blokk
