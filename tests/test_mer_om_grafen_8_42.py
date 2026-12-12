"""Story 8.42, tillegg D (gruppens svar 11.12 kl. 17:45, rådet anbefalte det
etter en skisse): «Mer om grafen» er ikke lenger ett langt grått avsnitt,
men én linje øverst og tre grupper, «Linjene», «Merkene på kurslinja» og
«Volumet», med én rad per ting og merket tegnet som i grafen (samme klasser)
til venstre. Tallene kommer fra Parametre, ingen ord fra «Ikke bruk» i
ordlista står der, og skriften er som brødteksten. Samme i demoen og den
ekte versjonen. Nettleserdelen er målt i Edge eller Chrome uten hode, med
fremgangsmåten i test_hjelpefeltet.py (AD-8). Testbasen ligger i tmp_path
(regel 22).
"""

import html
import os
import re

import pytest

from signalberegning import STANDARD
from tallformat import tall
from test_hjelpefeltet import NETTLESER, _kjoer
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401
from test_ordlista_8_42 import _funn

P = STANDARD
# Raden, klassen på merket i grafen, og teksten. BRFE i demoen har alle.
RADENE = {
    "kurs": ("kurslinje", "Kursen"),
    # Spørsmål 33 (gruppens svar 11.12 kl. 20:20): «børsdagene», som steg 15.
    "snitt": ("ma50linje", f"Trend: snittet de siste {P.ma_vindu} børsdagene. Kurs langt over eller under gir utslag."),
    "baand": (
        "baand",
        f"Bevegelse: det lyse båndet er vanlig sving de {P.volatilitet_vindu} børsdagene før. "
        "Kurs utenfor båndet gir utslag.",
    ),
    "indeks": (
        "indekslinje",
        "Hovedindeksen, regnet om så den starter på aksjens kurs. Over den stiplede = bedre enn indeksen.",
    ),
    "positiv": ("signaldag positiv", f"Positiv · signalstyrke {P.terskel} eller mer"),
    "negativ": ("signaldag negativ", "Negativ"),
    "blandet": ("signaldag blandet", "Blandet"),
    # Gjennomgangen 11.12 (L3, BL3): «ganger», som ellers i 8.42, ikke «×».
    "grense": (
        "grensestrek",
        f"Interesse: den gule streken ({tall(P.volumfaktor, 'faktor')} ganger vanlig volum). "
        "En søyle over streken gir utslag.",
    ),
    "median": ("medianstrek", f"Vanlig volum de {P.volum_vindu} børsdagene før"),
}
GRUPPENE = ["Linjene", "Merkene på kurslinja", "Volumet"]
FAGORD = ("standardavvik", "median", "sjekk 1", "sjekk 2", "sjekk 3", "×\xa0medianen")


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def mer_om_grafen(side: str) -> str:
    treff = re.search(r'<details class="mer-om-grafen">(.*?)</details>', side, re.DOTALL)
    assert treff, "ingen «Mer om grafen»"
    return treff.group(1)


def synlig(del_: str) -> str:
    del_ = re.sub(r'<span class="skjult">.*?</span>', " ", del_, flags=re.DOTALL)
    del_ = re.sub(r"<svg.*?</svg>", " ", del_, flags=re.DOTALL)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", del_))).strip()


def rad(del_: str, navn: str) -> str | None:
    treff = re.search(rf'<li class="grafrad" data-rad="{navn}">(.*?)</li>', del_, re.DOTALL)
    return treff.group(1) if treff else None


def test_linja_oeverst(versjon):
    """Ville feilet før tillegget: avsnittet begynte med datoene uten «Grafen
    viser», og sa ikke «utbytte og splitt»."""
    del_ = mer_om_grafen(versjon.get("/aksje/BRFE").get_data(as_text=True))
    topp = re.search(r'<p class="grafrad-topp">(.*?)</p>', del_, re.DOTALL)
    assert topp, del_[:300]
    assert re.fullmatch(
        r"Grafen viser \d\d\.\d\d(?:\.\d{4})? til \d\d\.\d\d(?:\.\d{4})?\. Kursen er justert for utbytte og splitt\.",
        synlig(topp.group(1)),
    ), synlig(topp.group(1))


def test_gruppene_radene_og_merkene(versjon):
    """Ville feilet før tillegget: ingen grupper og ingen rader, bare ett
    avsnitt i grått."""
    del_ = mer_om_grafen(versjon.get("/aksje/BRFE").get_data(as_text=True))
    overskriftene = [synlig(h) for h in re.findall(r'<h3 class="grafgruppe">(.*?)</h3>', del_, re.DOTALL)]
    assert overskriftene == GRUPPENE, overskriftene
    for navn, (klasse, tekst) in RADENE.items():
        innhold = rad(del_, navn)
        assert innhold is not None, navn
        assert re.search(rf'<svg class="omvisning-graf"[^>]*>\s*<\w+ class="{klasse}"', innhold), (navn, innhold)
        # Teksten er det som står etter merket.
        etter = innhold.split("</svg></span>", 1)[1]
        assert synlig(etter) == tekst, (navn, synlig(etter))
    # T, B og I står som grå brikker foran merket, som navnene i grafen.
    for navn, bokstav in (("snitt", "T"), ("baand", "B"), ("grense", "I")):
        assert re.search(rf'<span class="sjekk brikke graa"><abbr title="[^"]+">{bokstav}</abbr>', rad(del_, navn))


def test_justeringsdagen(versjon):
    """Ville feilet før tillegget. Raden står med merket når grafen har en
    justeringsdag (BRFE 17.08 i demoen), og «utbytte» står ikke ved merket
    (FR-407)."""
    del_ = mer_om_grafen(versjon.get("/aksje/BRFE").get_data(as_text=True))
    innhold = rad(del_, "justeringsdag")
    assert innhold is not None
    assert '<line class="justeringsdag"' in innhold
    assert re.fullmatch(r"Justeringsdag · \d+ det siste året, sist \d\d\.\d\d(?:\.\d{4})?", synlig(innhold)), synlig(
        innhold
    )
    assert "utbytte" not in synlig(innhold).lower()


def test_raden_for_ettertid(versjon):
    """Gjennomgangen 11.12 (L13, TH6): ville feilet hvis raden «Regnet i
    ettertid» manglet merket fra grafen med klassen for en dag i ettertid,
    eller tallene ikke var de samme som i lista for skjermleser. BRFE i
    demoen har dager i ettertid i grafen."""
    side = versjon.get("/aksje/BRFE").get_data(as_text=True)
    del_ = mer_om_grafen(side)
    innhold = rad(del_, "ettertid")
    assert innhold is not None, del_[:300]
    assert re.search(r'<svg class="omvisning-graf"[^>]*>\s*<circle class="signaldag positiv ettertid"', innhold), (
        innhold
    )
    tallene = re.fullmatch(r"Regnet i ettertid · (\d+) av (\d+) dager?", synlig(innhold))
    assert tallene, synlig(innhold)
    skjult = re.search(r"(\d+) dager? i grafen, (\d+) i ettertid", rad(del_, "positiv"))
    assert skjult and (tallene.group(1), tallene.group(2)) == (skjult.group(2), skjult.group(1)), skjult
    graf = side.split('<svg class="graf"', 1)[1].split("</svg>", 1)[0]
    assert re.search(r'class="signaldag [^"]*\bettertid\b', graf)


def test_ingen_fagord(versjon):
    """Ville feilet før tillegget: avsnittet sa «medianvolumet» og
    «standardavvik» (ordlista)."""
    for adresse in ("/aksje/BRFE", "/aksje/HVDO"):
        tekst = synlig(mer_om_grafen(versjon.get(adresse).get_data(as_text=True)))
        assert not _funn(tekst), (adresse, _funn(tekst))
        for ord_ in FAGORD:
            assert ord_ not in tekst.lower(), (adresse, ord_)


SKRIFTEN = r"""
const d = document.querySelector('details.mer-om-grafen');
d.open = true;
const kort = getComputedStyle(document.querySelector('figcaption p.graf-kort'));
const rader = [...d.querySelectorAll('li.grafrad, p.grafrad-topp')].map((e) => {
  const s = getComputedStyle(e); return [e.dataset.rad || 'topp', s.fontSize, s.color];
});
ferdig({kort: [kort.fontSize, kort.color], rader});
"""


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome")
@pytest.mark.parametrize("bredde", [390, 1280])
def test_skriften_er_som_broedteksten(versjon, tmp_path, bredde):
    """Ville feilet før tillegget: avsnittet var 0,85rem i grått, og hadde
    ingen rader."""
    side = versjon.get("/aksje/BRFE").get_data(as_text=True)
    r = _kjoer(side, tmp_path, bredde, SKRIFTEN)
    assert len(r["rader"]) >= len(RADENE) + 1, r
    for navn, stoerrelse, farge in r["rader"]:
        assert [stoerrelse, farge] == r["kort"], (navn, stoerrelse, farge, r["kort"])
