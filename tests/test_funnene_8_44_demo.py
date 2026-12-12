"""Story 8.44, demoen (spec-8-44-funnene-i-den-ekte-versjonen.md, AK27–AK29,
gruppens svar 11.12 kl. 20:41 på spørsmål 20).

Alle demoaksjene har en investorside: de 15 i DEMOUNIVERS og Vikvåg Forbruk
med tegning merket «Illustrasjon laget av KI», de andre med en enkel side
uten tegning. Svaret sa 30 (16 med tegning og 14 enkle), men de tre egne står
også i DEMOBOERSEN, så demoaksjene er 27: 16 med tegning og 11 enkle (åpent
punkt i spesifikasjonen, regel 12). Testen regner aksjene av listene i
demo.py, så en ny demoaksje kommer med av seg selv.

De lagrede KI-tekstene i demoen består kontrollen og følger ordlista utenom
KI-formene (AK27). Demosjekken (AK26) kjører målingen av kursgrafen fra 8.39
også i demoen. Sidene lages med testklienten, demobasen ligger i tmp_path
(regel 22), og ingenting går på nett (AD-8).
"""

import json
from pathlib import Path

import pytest

import demo
import demo_ki
from ki_dagen import kontroller_dagen
from ki_kontroll import kontroller
from test_ordlista_8_42 import KI_FORMENS_ORD, _moenster, ikke_bruk

ROT = Path(__file__).resolve().parent.parent
GODKJENT = ROT / "docs" / "bilder" / "investorsider"
KOPIENE = ROT / "src" / "static" / "investorsider"
KI_MERKET = "Illustrasjon laget av KI"
NEDERST = (
    "Oppdiktet selskap i demoen. I den ekte versjonen åpner lenken på aksjesiden "
    "selskapets egen investorside i en ny fane."
)


# --- AK27: de lagrede tekstene i demoen -------------------------------------


def _radene():
    return demo_ki.les_radene(prompt=demo_ki.promptavtrykk())


@pytest.mark.parametrize("rad", _radene(), ids=lambda r: r.emne.symbol)
def test_hver_lagret_tekst_bestaar_kontrollen(rad):
    """AK27 og AK29. Ville feilet hvis en lagret demotekst ikke besto
    kontrollen, eller sto som bestått uten å bestå."""
    assert rad.besto and rad.grunn is None
    svar = kontroller(rad.tekst, rad.grunnlag)
    assert svar.besto, (rad.emne.symbol, svar.grunner)


def test_teksten_om_dagen_bestaar_kontrollen():
    """AK27 og AK29. Ville feilet hvis teksten om dagen i demoen ikke besto
    kontrollen for dagen."""
    rad = demo_ki.les_dagsraden(prompt=demo_ki.dagens_promptavtrykk())
    assert rad.besto and kontroller_dagen(rad.tekst, rad.grunnlag).besto


def _ordlista_funn(tekst: str) -> list[str]:
    return [o for o in ikke_bruk() if o not in KI_FORMENS_ORD and _moenster(o).search(tekst)]


def test_de_lagrede_tekstene_foelger_ordlista():
    """AK27. Ville feilet hvis en lagret demotekst, fra modellen eller skrevet
    for hånd, brukte et ord ordlista har valgt bort, utenom KI-formens «uten
    retning» (Unntakene i docs/ordlista.md)."""
    funn = {r.emne.symbol: _ordlista_funn(r.tekst) for r in _radene()}
    funn["dagen"] = _ordlista_funn(demo_ki.les_dagsraden().tekst)
    assert {k: v for k, v in funn.items() if v} == {}


def test_merket_for_tekstene_skrevet_for_haand_staar():
    """AK27. Vokter: ville feilet hvis en tekst skrevet for hånd mistet
    merket, eller en tekst fra modellen fikk det."""
    import kilogg

    rader = json.loads(demo_ki.FIL.read_text(encoding="utf-8"))["radene"]
    for_haand = {r["symbol"] for r in rader if r["modell"] == kilogg.SKREVET_FOR_HAAND}
    assert for_haand == {"MTFJ", *(a.symbol for a in demo.EGNE_I_DEMOEN)}
    assert demo_ki.les_dagsraden().modell == kilogg.SKREVET_FOR_HAAND
