"""Story 8.44: tekstene og dataene i omvisningen, uten nettleser (AK38, AK39,
AK41, AK43). Demoen og en testbase uten demomerket (den ekte versjonen) i
tmp_path (regel 22), uten nettkall (AD-8)."""

import re
from html import unescape

import pytest

import omvisning
from signalberegning import STANDARD, Parametre
from test_omvisningen_8_37c import dataene, demomal, ekte, ektemal, klient  # noqa: F401


def _forklaringene(html: str) -> list[str]:
    return [
        " ".join(unescape(re.sub(r"<[^>]+>", "", t)).split())
        for t in re.findall(r'<span class="forklaring">(.*?)</span></li>', html)
    ]


def _krever(html: str) -> list[str]:
    return [unescape(k) for k in re.findall(r'<li class="omvisning-rad"(?: data-krever="([^"]*)")?>', html)]


def _steget(nr: int, p: Parametre = STANDARD) -> str:
    return str(omvisning._innhold(nr, p, True, None, 2026, 15))


# --- AK38: steg 15 og 16 med korte linjer (svaret 12.12 kl. 14:08) -------------


def test_ak38_steg_15_har_de_korte_linjene():
    """Ville feilet hvis en linje i steg 15 hadde setningen om utslaget, som
    står i «Mer om grafen», eller liten forbokstav (spørsmål 27)."""
    assert _forklaringene(_steget(15)) == [
        "Kursen",
        "Hovedindeksen",
        "Trend: snittet de siste 50 børsdagene",
        "Bevegelse: lyst bånd, vanlig sving",
        "Interesse: gul strek i volumet",
        "Mørk strek: vanlig volum de 20 børsdagene før",
    ]


def test_ak38_steg_16_har_overlinja_og_de_korte_linjene():
    """Ville feilet hvis terskelen sto i raden for Positiv, retningene hadde
    tall eller liten forbokstav, eller raden for «Regnet i ettertid» manglet
    (svaret 12.12 kl. 14:08)."""
    html = _steget(16)
    assert '<p class="omvisning-gruppe" data-krever="svg.graf .signaldag">Dager med 2 eller 3 av 3:</p>' in html
    assert _forklaringene(html) == [
        "Positiv",
        "Negativ",
        "Blandet",
        "3 av 3: alle tre slo ut",
        "Regnet i ettertid",
        "Justeringsdag: kursen er justert",
    ]
    assert "Før musa over grafen for å se tallene hver dag." in html


def test_ak38_steg_16_med_terskel_3():
    """Ville feilet hvis overlinja sa «2 eller 3 av 3» når terskelen er 3
    (ECH6 i 8.39, merknaden ved spørsmål 27)."""
    html = _steget(16, Parametre(terskel=3))
    assert '<p class="omvisning-gruppe" data-krever="svg.graf .signaldag">Dager med 3 av 3:</p>' in html


def test_ak38_steg_16_bare_retningene_grafen_har():
    """Ville feilet hvis radene for retningene, «Regnet i ettertid» og
    justeringsdagen sto uten krever, så steget forklarte et merke grafen ikke
    har (merknaden ved spørsmål 27)."""
    krever = dict(zip(_forklaringene(_steget(16)), _krever(_steget(16)), strict=True))
    assert krever["Positiv"] == "svg.graf .signaldag.positiv"
    assert krever["Negativ"] == "svg.graf .signaldag.negativ"
    assert krever["Blandet"] == "svg.graf .signaldag.blandet"
    assert krever["Regnet i ettertid"] == "svg.graf .signaldag.ettertid"
    assert krever["Justeringsdag: kursen er justert"] == "svg.graf line.justeringsdag"
    # Gjennomgangen 13.12 (BL12 og ECH8): også den store prikken.
    assert krever["3 av 3: alle tre slo ut"] == "svg.graf .signaldag.alle"


def test_bl12_overlinja_og_justeringsdagen():
    """Gjennomgangen 13.12 (BL12 og ECH8): ville feilet hvis overlinja «Dager
    med …» sto uten krever, så den sto også når grafen ikke har en dag med
    signal, eller justeringsdagen sto i lista under overlinja, som om den var
    en dag med signal."""
    html = _steget(16)
    over, under = html.split("Dager med 2 eller 3 av 3:</p>", 1)
    assert over.endswith('<p class="omvisning-gruppe" data-krever="svg.graf .signaldag">')
    lister = re.findall(r'<ul class="omvisning-rader">(.*?)</ul>', under, re.S)
    assert len(lister) == 2, lister
    assert _forklaringene(lister[0]) == [
        "Positiv",
        "Negativ",
        "Blandet",
        "3 av 3: alle tre slo ut",
        "Regnet i ettertid",
    ]
    assert _forklaringene(lister[1]) == ["Justeringsdag: kursen er justert"]


def _grafene(side: str) -> str:
    """Kursgrafene på siden, uten merkene i omvisningen (data-steg), som
    også har den store prikken."""
    return "".join(re.findall(r'<svg class="graf[ "].*?</svg>', side, re.DOTALL))


def _mer_om_grafen(side: str) -> str:
    return side.split('<details class="mer-om-grafen">', 1)[1].split("</details>", 1)[0]


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def test_ak38_mer_om_grafen_har_3_av_3_naar_grafen_har_en_slik_dag(versjon):
    """Ville feilet hvis «Mer om grafen» manglet raden for den store prikken
    når grafen har en dag med 3 av 3 (svaret 12.12 kl. 14:08)."""
    side = versjon.get("/aksje/BRFE").data.decode("utf-8")
    assert 'class="signaldag positiv alle' in _grafene(side) or 'class="signaldag negativ alle' in _grafene(side)
    mer = _mer_om_grafen(side)
    assert re.search(r'<li class="grafrad" data-rad="alle">.*?<span>3 av 3: alle tre slo ut</span></li>', mer), mer


def test_ak38_mer_om_grafen_uten_3_av_3_naar_grafen_ikke_har_det(versjon, monkeypatch):
    """Ville feilet hvis raden for den store prikken sto i «Mer om grafen»
    uten en dag med 3 av 3 i grafen. Grafen får ingen slike dager ved at
    ingen signaldag regnes som 3 av 3."""
    from dataclasses import replace

    import app as app_modul

    gammel = app_modul.bygg_graf

    def uten_alle(*a, **k):
        g = gammel(*a, **k)
        return replace(g, signaldager=tuple(replace(s, alle=False) for s in g.signaldager))

    monkeypatch.setattr(app_modul, "bygg_graf", uten_alle)
    side = versjon.get("/aksje/BRFE").data.decode("utf-8")
    grafene = _grafene(side)
    assert "signaldag positiv" in grafene
    assert "signaldag positiv alle" not in grafene and "signaldag negativ alle" not in grafene
    assert 'data-rad="alle"' not in _mer_om_grafen(side)


def test_ak38_stegene_15_og_16_har_boksen_ved_grafen():
    """Ville feilet hvis steg 15 og 16 hadde boksen øverst på alle bredder
    (boks="oeverst"), så den sto over kortene og grafen lenger ned (AK38)."""
    stegene = {s["nr"]: s for s in omvisning.omvisningen(demo=True)}
    assert stegene[15]["boks"] == stegene[16]["boks"] == "grafen"


# --- AK39: steg 10 som tre rader ------------------------------------------------


def test_ak39_steg_10_er_tre_rader():
    """Ville feilet hvis steg 10 hadde tre kort ved siden av hverandre, som
    før 8.44, i stedet for tre rader med knappene til venstre (AK39). Ingen
    tekst er endret."""
    html = _steget(10)
    assert "omvisning-kort" not in html
    assert _forklaringene(html) == ["Siste børsdag", "Endringen over en periode", "Bla, eller velg en dag"]
    assert "Alt på siden følger valget." in html
    assert "«I år» er fra 1. januar" in html
    stegene = {s["nr"]: s for s in omvisning.omvisningen(demo=True)}
    assert stegene[10]["boks"] == "smal" and stegene[10]["anker"] == [".periodehode"]


def test_ak39_de_andre_kortene_er_som_foer():
    """kortene() brukes fortsatt i stegene 1, 7, 12, 24 og 30 (AK39: bare steg
    10 endres)."""
    for nr in (1, 7, 24, 30):
        assert "omvisning-kortene" in _steget(nr), nr


# --- AK41: ringen i steg 9 tar med Min liste ----------------------------------


def test_ak41_steg_9_ringer_min_liste():
    """Ville feilet hvis ringen i steg 9 bare tok KI-oppsettet og ikke linja
    om Min liste med radene og «Skrevet av appen.» (AK41)."""
    stegene = {s["nr"]: s for s in omvisning.omvisningen(demo=True)}
    assert "#boersdagen-kort-fortalt .min-liste-linje" in stegene[9]["anker"]


# --- AK43: steg 19 med lenken i kolonnen ---------------------------------------


@pytest.mark.parametrize("demo", [True, False])
def test_ak43_steg_19_er_en_rad(demo):
    """Ville feilet hvis lenken i steg 19 sto i linja med teksten
    (omvisning-lenkelinje) i stedet for i kolonnen til venstre (AK43 a)."""
    html = str(omvisning._innhold(19, STANDARD, demo, None, 2026, 15))
    assert "omvisning-lenkelinje" not in html
    assert _forklaringene(html) == ["selskapets egne sider med årsrapporter, kvartalstall og presentasjoner"]


def test_ech8_steg_16_krever_et_merke_paa_grafen(klient):  # noqa: F811
    """Gjennomgangen 14.12 (ECH8, lav, vinduets valg: steget hoppes over):
    ville feilet hvis steg 16 ikke krevde en dag med signal eller en
    justeringsdag på grafen, så det sto nesten tomt for en aksje uten slike
    merker. Nettlesertesten for det samme står i
    test_funnene_8_44_omvisning_nettleser.py."""
    oversikten = klient.get("/").data.decode("utf-8")
    side = klient.get(dataene(oversikten)["aksjen"]).data.decode("utf-8")
    (steg_16,) = [s for s in dataene(side)["steg"] if s["nr"] == 16]
    assert steg_16["krever"] == ["svg.graf .signaldag", "svg.graf line.justeringsdag"], steg_16
