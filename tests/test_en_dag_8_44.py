"""Story 8.44, del E: «Én dag i bildet» (AK12–AK18,
spec-8-44-funnene-i-den-ekte-versjonen.md, beskjeden 11.12 kl. 18:10,
spørsmålet kl. 18:11 og svaret kl. 18:20).

Med «Vis dagen» gjelder rammen, ringen, pillen og streken signalet den dagen
siden viser, som på siste børsdag. Dagraden i Min liste er en uttalt
sammenligning, «‹dag› → ‹siste›: ‹endring›». Hver test sier hvordan den ville
feilet mot koden fra før byggingen. Demoen og den ekte versjonen bruker
testbaser under tmp_path (regel 22), og ingen test gjør nettkall (AD-8).

Demoen har siste børsdag fredag 09.10. Torsdag 08.10 har HVLK 3 av 3 og
JGRD 2 av 3, mens BRFE, TRHF, KVST og LKSV har 3 av 3 siste børsdag og ikke
08.10.
"""

import hashlib
import html
import re
from pathlib import Path

import pytest

from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
SRC = ROT / "src"
MALENE = SRC / "templates"

DAGEN = "2026-10-08"
FOER_DAGEN = "2026-10-07"


def side(k, adresse: str) -> str:
    svar = k.get(adresse)
    assert svar.status_code == 200, (adresse, svar.status_code)
    return svar.data.decode("utf-8")


def tekst(stykke: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", stykke)).split())


def synlig(stykke: str) -> str:
    uten = re.sub(r'<span class="skjult">.*?</span>', " ", stykke, flags=re.S)
    uten = re.sub(r'<span aria-hidden="true">', "<span>", uten)
    return tekst(uten)


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def _ruta(s: str, symbol: str) -> tuple[str, str]:
    """Klassene og innholdet i ruta for symbol i børsometeret."""
    m = re.search(rf'<a class="rute([^"]*)" href="/aksje/{symbol}[?"][^>]*>(.*?)</a>', s, re.S)
    assert m, symbol
    return m.group(1).split(), m.group(2)


def _tabellrad(s: str, symbol: str, start: str) -> tuple[str, str]:
    """Attributtene til <tr> og innholdet i raden for symbol i tabellen som
    begynner ved start."""
    t = s[s.index(start) :]
    m = re.search(rf'<tr([^>]*)>\s*<td class="selskap">(?:(?!</tr>).)*?/aksje/{symbol}[?"](.*?)</tr>', t, re.S)
    assert m, symbol
    return m.group(1).strip(), m.group(2)


# --- AK12: Børsometer følger dagen --------------------------------------------


class TestAK12Boersometer:
    def test_rammen_er_dagens(self, versjon):
        """Ville feilet med rammen fra siste børsdag: HVLK uten gul ramme og
        BRFE med gul ramme og merket «3 av 3 siste børsdag», som før."""
        s = side(versjon, f"/boersometer?dag={DAGEN}")
        klasser, innhold = _ruta(s, "HVLK")
        assert "ramme-gul" in klasser, klasser
        assert '<span class="styrke pille tre-av-tre">3 av 3</span>' in innhold
        klasser, innhold = _ruta(s, "JGRD")
        assert "ramme-moerk" in klasser, klasser
        assert '<span class="styrke pille to-av-tre">2 av 3</span>' in innhold
        klasser, innhold = _ruta(s, "BRFE")
        assert not [k for k in klasser if k.startswith("ramme-")], klasser
        assert "tre-av-tre" not in innhold

    def test_merket_er_borte(self, versjon):
        """Ville feilet med «3 av 3 siste børsdag» i rutene, som før (T4)."""
        s = side(versjon, f"/boersometer?dag={DAGEN}")
        assert "siste børsdag</span>" not in s
        assert not re.search(r'class="rute[^"]* merke-', s)

    def test_tabellen_er_dagens(self, versjon):
        """Ville feilet med class="gul" fra siste børsdag og uten halvfet, som
        før (8.17a)."""
        s = side(versjon, f"/boersometer?dag={DAGEN}")
        start = '<table class="boersometertabell"'
        assert _tabellrad(s, "HVLK", start)[0] == 'class="utslag alle"'
        assert _tabellrad(s, "JGRD", start)[0] == 'class="utslag"'
        assert _tabellrad(s, "BRFE", start)[0] == ""
        assert 'class="gul"' not in s[s.index(start) :]

    def test_merket_finnes_ikke_i_koden(self):
        """Ville feilet med MERKET og siste_styrke i boersometer.py."""
        import boersometer

        assert not hasattr(boersometer, "MERKET")
        assert "siste_styrke" not in (SRC / "boersometer.py").read_text(encoding="utf-8")
        assert "merke-{{" not in (MALENE / "boersometer.html").read_text(encoding="utf-8")


# --- AK13: oversikten følger dagen --------------------------------------------


class TestAK13Oversikten:
    def test_radene_er_dagens(self, versjon):
        """Ville feilet med strek fra 3 av 3 siste børsdag, uten pille og
        uten halvfet, som før (8.17a)."""
        s = side(versjon, f"/?periode=velg&dag={DAGEN}")
        start = 'id="aksjene"'
        attr, rad = _tabellrad(s, "HVLK", start)
        assert attr == 'class="utslag alle"' and '<span class="pille tre-av-tre">3 av 3</span>' in rad
        attr, rad = _tabellrad(s, "JGRD", start)
        assert attr == 'class="utslag"' and '<span class="pille to-av-tre">2 av 3</span>' in rad
        attr, rad = _tabellrad(s, "BRFE", start)
        assert attr == "" and 'class="pille' not in rad

    def test_merket_er_borte(self, versjon):
        """Ville feilet med «3 av 3 siste børsdag» (gul-siste) i radene (T6)."""
        s = side(versjon, f"/?periode=velg&dag={DAGEN}")
        assert "gul-siste" not in s and 'class="gul"' not in s
        assert "tre_av_tre_siste" not in (SRC / "markedsoversikt.py").read_text(encoding="utf-8")

    def test_soeylene_er_dagens(self, versjon):
        """Spørsmål 11 (som foreslått): gult bransjesymbol følger dagen. Ville
        feilet med symbolet fra siste børsdag (BRFE gul, HVLK ikke)."""
        s = side(versjon, f"/?periode=velg&dag={DAGEN}")
        gule = set(re.findall(r'<a class="etikett tre-av-tre" href="/aksje/(\w+)', s))
        assert gule == {"HVLK"}, gule


# --- AK14: siste børsdag og perioden er som før -------------------------------

SIDENE = [
    "/",
    "/min-liste",
    "/min-liste?vis=alle",
    "/boersometer",
    "/?periode=1-uke",
    "/boersometer?periode=1-uke",
    "/min-liste?periode=1-uke",
]


def _signaturen(s: str) -> list[str]:
    """Klassene for rammene, pillene og radene på siden, med symbolet."""
    ut = []
    for m in re.finditer(r'<a class="rute([^"]*)" href="/aksje/(\w+)[^>]*>(.*?)</a>', s, re.S):
        ramme = [k for k in m.group(1).split() if k.startswith("ramme-")]
        pille = re.findall(r'<span class="(styrke[^"]*)">', m.group(3))
        ut.append(f"rute {m.group(2)} {ramme} {pille}")
    for m in re.finditer(r'<tr([^>]*)>\s*<td class="selskap">(?:(?!</tr>).)*?/aksje/(\w+)[?"](.*?)</tr>', s, re.S):
        pille = re.findall(r'<span class="(pille[^"]*|styrketall)">', m.group(3))
        ut.append(f"rad {m.group(2)} {m.group(1).strip()} {pille}")
    for m in re.finditer(r'<a class="etikett([^"]*)" href="/aksje/(\w+)', s):
        ut.append(f"symbol {m.group(2)} {m.group(1).strip()}")
    return ut


# Regnet ut av koden før byggingen (84bbc7eb), i demoen og den ekte versjonen.
SIGNATUREN_FOER = {
    "demo": "cf798a625578784fbf8277f99dc3052dbbfc713cf95e407c81f6ce4c13468c93",
    "ekte": "cf798a625578784fbf8277f99dc3052dbbfc713cf95e407c81f6ce4c13468c93",
}


@pytest.mark.parametrize("hvilken", ["demo", "ekte"])
def test_ak14_siste_boersdag_og_perioden_som_foer(request, hvilken):
    """AK14, vern: rammene, pillene, radene og symbolene over søylene er de
    samme som før byggingen på siste børsdag og ved en periode. Testen besto
    også før byggingen; avtrykket er regnet ut av koden da."""
    k = request.getfixturevalue("klient" if hvilken == "demo" else "ekte")
    alt = "\n".join(f"{a}: {linje}" for a in SIDENE for linje in _signaturen(side(k, a)))
    assert hashlib.sha256(alt.encode("utf-8")).hexdigest() == SIGNATUREN_FOER[hvilken]


# --- AK15: dagraden er en uttalt sammenligning --------------------------------

SAMME = "Det er den samme endringen som siste børsdag."


class TestAK15Dagraden:
    def _dagrad(self, s: str, navn: str) -> str:
        m = re.search(
            rf'<tr class="sammenligning">\s*<td class="selskap"><span class="skjult">{navn}, .*?</tr>', s, re.S
        )
        assert m, navn
        return m.group()

    def test_formen(self, versjon):
        """Ville feilet med bare endringen og «til siste børsdag» skjult, som
        før (T15)."""
        s = side(versjon, f"/min-liste?periode=velg&dag={DAGEN}")
        rad = self._dagrad(s, "Brattfjell Energi")
        celle = re.findall(r"<td[^>]*>(.*?)</td>", rad, re.S)[2]
        assert re.fullmatch(r"08\.10 → 09\.10: -?\d+,\d\d %", synlig(celle)), synlig(celle)
        # Skjermleseren får «til» i stedet for pila.
        assert re.fullmatch(
            r"08\.10 til 09\.10: -?\d+,\d\d %", tekst(re.sub(r'<span aria-hidden="true">.*?</span>', " ", celle))
        ), celle
        assert "til siste børsdag" not in rad

    def test_samme_endring_ved_forrige_boersdag(self, versjon):
        """Spørsmål 14: setningen står når dagen er børsdagen før siste. Ville
        feilet uten setningen, som før (T14)."""
        s = side(versjon, f"/min-liste?periode=velg&dag={DAGEN}")
        linja = re.search(r'<p class="periodelinje">.*?</p>', s, re.S).group()
        assert tekst(linja).endswith(SAMME), tekst(linja)

    @pytest.mark.parametrize(
        "adresse", [f"/min-liste?periode=velg&dag={FOER_DAGEN}", "/min-liste?periode=1-uke", "/min-liste"]
    )
    def test_ikke_ellers(self, versjon, adresse):
        """Vern: ikke ved en annen dag, en periode eller uten valg."""
        assert SAMME not in side(versjon, adresse)

    def test_rammen_gjelder_ikke_dagraden(self, versjon):
        """AK15, vern: dagraden har tallet uten pille og uten strek. Besto
        også før byggingen."""
        s = side(versjon, f"/min-liste?periode=velg&dag={DAGEN}")
        for rad in re.findall(r'<tr class="sammenligning">.*?</tr>', s, re.S):
            assert 'class="pille' not in rad and 'class="utslag' not in rad
