"""Ny tekst i steg 1 og 2 i omvisningen (gruppens svar 14.12 kl. 12:50, rådet
anbefalte det), i demoen og i den ekte versjonen.

Steg 1 «Velkommen til OSE Signal», i denne rekkefølgen: (a) setningen om OSE
og Signal øverst, (b) de tre kortene med T, B og I og spørsmålene under
navnet, (c) setningene om kursendringen under kortene, (d) setningen om at
signalet sier hva som har skjedd (NFR-06), og (e) uten eksempelradene og
«Jo flere som slår ut …», med en kort fotnote uten tall for kall. Steg 2
«Eksempelet» begynner med setningene om poengene.
"""

import re

import pytest

from test_omvisningen_8_37c import (  # noqa: F401 - fiksturene brukes av pytest
    dataene,
    demomal,
    ekte,
    ektemal,
    klient,
    steget,
    tekst,
)

A = "OSE står for Oslo Stock Exchange, mens Signal viser til de tre faktorene vi undersøker for hver aksje."
KORTENE = (
    ("T", "Trend", "Hvilken retning har aksjen beveget seg over tid?"),
    ("B", "Bevegelse", "Har aksjekursen endret seg merkbart?"),
    ("I", "Interesse", "Handles det flere aksjer enn vanlig?"),
)
C = (
    "En kursendring alene forteller ikke hele historien. Ved å se de tre faktorene i sammenheng får vi et "
    "bedre bilde av utviklingen."
)
D = "Signalet sier hva som har skjedd – ikke hva du bør kjøpe eller selge."
STEG_2 = "Hver faktor som gir utslag, gir ett poeng. Den samlede signalstyrken går fra 0 til 3."
BORTE = (
    "Alt grønt",
    "Alt rødt",
    "Jo flere som slår ut",
    "reserve",
    "kall om dagen",
    "Hver børsdag sjekker appen tre ting",
    "Hvilken vei kursen har gått over tid",
    "Svingte mer enn den pleier i dag",
    "Ble handlet mer enn vanlig",
)


@pytest.fixture(params=["demo", "ekte"])
def oversikten(request):
    klienten = request.getfixturevalue("klient" if request.param == "demo" else "ekte")
    return klienten.get("/").data.decode("utf-8")


def test_steg_1_i_rekkefoelgen(oversikten):
    """(a)–(d): ville feilet hvis en setning manglet, var endret eller sto i
    en annen rekkefølge."""
    steg1 = tekst(steget(oversikten, 1)["html"])
    assert steg1.startswith(A), steg1[:120]
    plass = [steg1.index(A)]
    for _merke, navn, spoersmaal in KORTENE:
        plass.append(steg1.index(f"{navn} {spoersmaal}"))
    plass += [steg1.index(C), steg1.index(D)]
    assert plass == sorted(plass), plass


def test_steg_1_har_kortene_med_merkene(oversikten):
    """(b): ville feilet hvis kortene eller merkene T, B og I var borte."""
    html = steget(oversikten, 1)["html"]
    assert html.count('class="omvisning-kort"') == 3
    for merke, navn, spoersmaal in KORTENE:
        assert re.search(rf">{merke}<", html), merke
        assert navn in tekst(html) and spoersmaal in tekst(html)


def test_steg_1_uten_eksempelradene_og_tallene_for_kall(oversikten):
    """(e): ville feilet hvis eksempelradene, «Jo flere som slår ut …» eller
    tall for kall sto igjen."""
    steg1 = tekst(steget(oversikten, 1)["html"])
    for ord_ in BORTE:
        assert ord_ not in steg1, ord_
    assert not re.search(r"\d+\s+kall", steg1)
    assert "Kursene kommer fra EODHD" in steg1


def test_steg_2_begynner_med_poengene(oversikten):
    """Steg 2: ville feilet hvis setningene om poengene ikke sto først, eller
    resten av steget var borte."""
    steg2 = tekst(steget(oversikten, 2)["html"])
    assert steg2.startswith(STEG_2), steg2[:120]
    assert "Et eksempel fra" in steg2
