"""«Din egen liste» i begge versjonene (gruppens svar 14.12 kl. 15:10).

Den ekte versjonen: overskriften «Din egen liste», uten innledningen og
stegkortene, med statuslinja fra steg 2 og «?» for «Slik bytter du nøkkel»
øverst. Demoen: overskriften, innledningen og stegkort 1 og 2 som før, uten
stegkort 3 «Velg aksjene dine». I begge: «Følg flere aksjer» med setningen
«Følg en aksje til, bytt ut en, eller start fra en ferdig liste. Endringen
skjer ved neste henting.», én «+ Følg en aksje» og de ferdige listene rett
ved knappen. Ankrene andre sider og omvisningen bruker, står.

Demoen og den ekte versjonen bygges under tmp_path (regel 22), og ingen test
gjør nettkall (AD-8). Fiksturene er de fra 8.26: klient er demoen, ekte den
ekte versjonen.
"""

import re

import pytest

from conftest import uten_fra
from test_vis_meg_rundt_8_26 import ekte, klient, mal  # noqa: F401  (fiksturene)

VERSJONENE = pytest.mark.parametrize("hvilken", ("klient", "ekte"))
SETNINGEN = "Følg en aksje til, bytt ut en, eller start fra en ferdig liste. Endringen skjer ved neste henting."


def _versjonen(request, hvilken: str) -> str:
    k = request.getfixturevalue(hvilken)
    svar = k.get("/min-liste")
    assert svar.status_code == 200
    side = uten_fra(svar.get_data(as_text=True))
    assert ("Eksempeltall" in side) == (hvilken == "klient"), "feil versjon"
    return side


def _delen(side: str) -> str:
    start = side.index('<section class="egne" id="din-egen-liste"')
    return side[start : side.index("</section>\n", side.index('<div class="bransjekort">', start))]


FULL = "Bytt ut en aksje for å følge en annen. Byttet skjer ved neste henting."


def _full(delen: str) -> bool:
    """Demoen følger 18 av 18, som er taket; den ekte versjonen i fiksturen 15 av 18."""
    return "som er taket" in delen


def _handlingen(delen: str) -> str:
    """Fra setningen under «Følg flere aksjer» til bransjekortene."""
    return delen.split('id="folg-flere"', 1)[1].split('<div class="bransjekort">', 1)[0]


class TestBeggeVersjonene:
    @VERSJONENE
    def test_en_knapp_for_aa_foelge_en_aksje(self, request, hvilken):
        """Ville feilet med to «+ Følg en aksje» i delen, som med stegkort 3.
        Er lista full (demoen), står ingen knapp, bare setningen om å bytte."""
        delen = _delen(_versjonen(request, hvilken))
        if _full(delen):
            assert "+ Følg en aksje</a>" not in delen
        else:
            assert delen.count("+ Følg en aksje</a>") == 1
            assert "+ Følg en aksje</a>" in _handlingen(delen)
        assert (hvilken == "klient") == _full(delen), "fiksturene har endret seg"

    @VERSJONENE
    def test_ingen_stegkort_3(self, request, hvilken):
        """Ville feilet hvis «Velg aksjene dine» eller et tredje stegkort sto."""
        delen = _delen(_versjonen(request, hvilken))
        assert "Velg aksjene dine" not in delen
        assert '<span class="stegnummer" aria-hidden="true">3</span>' not in delen
        assert delen.count('<li class="kort-steg">') <= 2

    @VERSJONENE
    def test_setningen_over_knappen(self, request, hvilken):
        """Ville feilet med den gamle setningen uten de ferdige listene."""
        delen = _delen(_versjonen(request, hvilken))
        setningen = FULL if _full(delen) else SETNINGEN
        assert f'<p class="flere-setning">{setningen}</p>' in _handlingen(delen)
        assert "Følg en aksje til, eller bytt ut en." not in delen

    @VERSJONENE
    def test_de_ferdige_listene_ved_knappen(self, request, hvilken):
        """Ville feilet hvis de ferdige listene sto et annet sted enn ved
        knappen, i samme boks, rett etter den."""
        side = _versjonen(request, hvilken)
        delen = _delen(side)
        handling = _handlingen(delen)
        knappene = handling.split('<div class="flere-knapper">', 1)[1]
        if not _full(delen):
            assert knappene.lstrip().startswith('<a class="knapp hoved"')
        if hvilken == "klient":
            assert 'id="ferdige-lister"' in knappene
        assert delen.count('id="ferdige-lister"') <= 1
        if 'id="ferdige-lister"' in delen:
            assert 'id="ferdige-lister"' in knappene

    @VERSJONENE
    def test_ankrene_finnes(self, request, hvilken):
        """Ville feilet hvis et anker som app.py, ferdig_liste.html eller
        eodhd_demo.html lenker til, forsvant: #din-egen-liste, #folg-flere og
        #ferdige-lister (bare der listene finnes)."""
        side = _versjonen(request, hvilken)
        assert '<section class="egne" id="din-egen-liste" aria-labelledby="egen-liste-tittel">' in side
        assert 'id="egen-liste-tittel"' in side
        assert 'id="folg-flere"' in side
        if hvilken == "klient":
            assert 'id="ferdige-lister"' in side


class TestDenEkteVersjonen:
    def test_overskriften_uten_innledning_og_stegkort(self, request):
        """Ville feilet med «: kom i gang», innledningen eller stegkortene."""
        delen = _delen(_versjonen(request, "ekte"))
        assert '<h2 id="egen-liste-tittel">Din egen liste</h2>' in delen
        assert "kom i gang" not in delen
        assert "Appen kjører på din egen maskin" not in delen
        assert "stegkort" not in delen and "kort-steg" not in delen
        assert "Lag en gratis konto hos EODHD" not in delen

    def test_statuslinja_oeverst_med_hjelp_for_noekkelen(self, request):
        """Ville feilet hvis statuslinja fra steg 2 ikke sto øverst, før
        «Følg flere aksjer», med «?» for «Slik bytter du nøkkel»."""
        delen = _delen(_versjonen(request, "ekte"))
        status = re.search(r'<div class="statuslinje">(.*?)</div>', delen, re.S)
        assert status, "ingen statuslinje"
        assert 'class="noekkelstatus' in status.group(1)
        assert 'popovertarget="hjelp-noekkel"' in status.group(1)
        assert delen.index('<div class="statuslinje">') < delen.index('id="folg-flere"')


class TestDemoen:
    def test_overskriften_innledningen_og_to_stegkort(self, request):
        """Ville feilet hvis demoen mistet overskriften, innledningen eller
        stegkort 1 og 2."""
        delen = _delen(_versjonen(request, "klient"))
        assert '<h2 id="egen-liste-tittel">Din egen liste: kom i gang</h2>' in delen
        assert "Appen kjører på din egen maskin" in delen
        titlene = re.findall(r'<div class="steg-topp">.*?<h3>(.*?)</h3>', delen, re.S)
        assert titlene == ["Lag en gratis konto hos EODHD", "Lim inn nøkkelen i startskriptet"]
        assert '<div class="statuslinje">' not in delen

    def test_demoboksen_staar(self, request):
        """Ville feilet hvis demoboksen forsvant."""
        side = _versjonen(request, "klient")
        assert '<p class="demoboks">Demoen henter ingenting' in side.split('id="din-egen-liste"', 1)[1]
