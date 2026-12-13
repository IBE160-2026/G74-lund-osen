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


# --- M2: en aksje uten kurs siste børsdag (gjennomgangen 13.12, ECH5) -------------


def _uten_kurs_siste_boersdag(symbol: str) -> None:
    """Aksjen mangler kurs siste børsdag, som når hentingen feilet for den,
    så raden i Min liste er fra forrige børsdag."""
    import os

    import app as app_modul
    import lagring_sqlite

    sti = lagring_sqlite.demo_sti() if os.environ.get(app_modul.I_DEMO) else lagring_sqlite.BASE_STI
    tilkobling = lagring_sqlite.aapne_base(sti)
    try:
        with tilkobling:
            tilkobling.execute("DELETE FROM kurs WHERE symbol = ? AND dato = '2026-10-09'", (symbol,))
    finally:
        tilkobling.close()


class TestM2RadenFraForrigeBoersdag:
    """Gjennomgangen 13.12, M2 (ECH5), gruppens svar kl. 13:02: «–» når dagen
    er radens egen dag, og setningen «Det er den samme endringen som siste
    børsdag.» bare når alle radene har siste børsdag."""

    def test_streken_naar_dagen_er_radens_egen(self, versjon):
        """Ville feilet med «08.10 → 08.10: 0,00 %», som før: endringen ble
        regnet fra raden til den samme raden."""
        _uten_kurs_siste_boersdag("BRFE")
        s = side(versjon, f"/min-liste?periode=velg&dag={DAGEN}")
        rad = TestAK15Dagraden()._dagrad(s, "Brattfjell Energi")
        celle = re.findall(r"<td[^>]*>(.*?)</td>", rad, re.S)[2]
        assert synlig(celle) == "–", synlig(celle)

    def test_ingen_setning_naar_en_rad_mangler_siste_boersdag(self, versjon):
        """Ville feilet med setningen, som før: den sto selv om raden for
        BRFE viste endringen 07.10 → 08.10, ikke den samme som siste børsdag."""
        _uten_kurs_siste_boersdag("BRFE")
        s = side(versjon, f"/min-liste?periode=velg&dag={DAGEN}")
        assert SAMME not in s


# --- AK16: tekstene sier dagen ------------------------------------------------

T1 = "Fargen viser endringen i perioden du velger, og rammen viser signalet den dagen du ser på."
T2 = (
    "Den tykke rammen rundt ruta er mørk ved 2 av 3 og gul ved 3 av 3 den dagen du ser på. Ringen rundt "
    "styrken i ruta viser det samme, som i tabellen på oversikten. Tabellen under viser de samme aksjene med "
    "gul strek."
)
T2_PERIODE = T2.replace("den dagen du ser på.", "den siste dagen i perioden.")
T3 = "Rammene og streken i tabellen viser signalet den dagen."
T5 = "Gul strek og halvfet skrift viser aksjene som skilte seg ut den dagen."


class TestAK16Tekstene:
    def test_boersometer(self, versjon):
        """Ville feilet med «… signalet siste børsdag.» og «Gul ramme betyr
        3 av 3 på siste børsdag, 09.10.», som før (T1–T3)."""
        siste = tekst(side(versjon, "/boersometer"))
        assert T1 in siste and T2 in siste and T3 not in siste
        dagen = tekst(side(versjon, f"/boersometer?dag={DAGEN}"))
        assert T1 in dagen and T2 in dagen and T3 in dagen
        assert "Gul ramme betyr" not in dagen
        assert T2_PERIODE in tekst(side(versjon, "/boersometer?periode=1-uke"))

    def test_oversikten(self, versjon):
        """Ville feilet med «En gul strek og «3 av 3 siste børsdag» …», som
        før (T5)."""
        s = tekst(side(versjon, f"/?periode=velg&dag={DAGEN}"))
        assert (
            f"Tabellen viser torsdag 08.10: sluttkursen, endringen den dagen og signalet som er lagret for dagen. {T5}"
            in s
        )

    def test_hjelpetekstene(self):
        """Ville feilet med «siste børsdag» i ramme_gul, ramme_moerk, soeylene
        og perioden_boersometeret, som før (T7–T10). Etter gruppens svar 13.12
        kl. 11:30 sier T7 og T8 «den dagen», og setningen om rammen er tatt ut
        av perioden_boersometeret i stedet for T9."""
        from hjelpetekster import hjelpetekster

        h = hjelpetekster()
        assert h["ramme_gul"].tekst.endswith("⟦3 av 3⟧ den dagen: gul ramme")
        assert h["ramme_moerk"].tekst.endswith("⟦2 av 3⟧ den dagen: mørk ramme")
        assert "Et gult bransjesymbol er ⟦3 av 3⟧ den dagen." in h["soeylene"].tekst
        assert h["perioden_boersometeret"].tekst.endswith("Ved en periode er rutene like store.")
        assert "Rammen" not in h["perioden_boersometeret"].tekst


# --- AK18: hjelpen sier dagen ------------------------------------------------


def test_ak18_docs_hjelp():
    """Ville feilet med setningene om merket og «rammen er fortsatt
    signalet siste børsdag», som før (T11–T13)."""
    hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
    assert "3 av 3 siste børsdag" not in hjelp
    assert (
        "Med «Vis dagen» ser du en tidligere dag, og rammen, ringen og streken viser signalet den dagen. Ved en "
        "periode viser de den siste dagen."
    ) in hjelp
    assert (
        "Med en dag valgt har aksjene som skilte seg ut den dagen, gul strek og halvfet skrift, og styrken "
        "står i pillen."
    ) in hjelp
    assert (
        "Velger du forrige børsdag, er det den samme endringen som siste børsdag, og linja over tabellen sier det."
        in hjelp
    )
    # Gruppens svar 13.12 kl. 13:25: setningen om kursgrafen er delt i to, og
    # de to setningene er godkjent ordrett (rettet etter gjennomgangen 14.12,
    # AKF10; her sto «13.12 kl. 11:30»).
    assert (
        "Den første viser 6 måneder fram til siste børsdag. Dagen grafen viser, er en strek med datoen i en svart "
        "lapp øverst." in hjelp
    )


# --- AK17: vakta mot «siste børsdag» ------------------------------------------

DAGORDET = re.compile(r"\b(ramm\w*|ring\w*|strek\w*)\b", re.IGNORECASE)
SISTE = re.compile(r"siste børsdag", re.IGNORECASE)
N_AV_N = re.compile(r"\b\d av \d siste børsdag", re.IGNORECASE)
SETNINGSSLUTT = re.compile(r"(?<=[.!?:])\s+")

# Unntakene, med grunnen. Testen feiler også hvis et unntak ikke lenger finnes.
# Gruppens svar 12.12 kl. 22:32: vakta har ingen unntak. Setningen om
# kursgrafen er delt i to i stedet (svaret 13.12 kl. 13:25). Rettet etter
# gjennomgangen 14.12 (AKF10); her sto «13.12 kl. 11:30».
UNNTAKENE: dict[str, str] = {}

VAKTSIDENE = [
    "/",
    "/min-liste",
    "/min-liste?vis=alle",
    "/boersometer",
    f"/?periode=velg&dag={DAGEN}",
    f"/min-liste?periode=velg&dag={DAGEN}",
    f"/boersometer?dag={DAGEN}",
    "/?periode=1-uke",
    "/min-liste?periode=1-uke",
    "/boersometer?periode=1-uke",
    "/aksje/BRFE",
]


def _setningene(tekst_: str) -> list[str]:
    ren = " ".join(tekst_.replace("\xa0", " ").split())
    return [s for s in SETNINGSSLUTT.split(ren) if s]


def _treffer(setning: str) -> bool:
    return bool(N_AV_N.search(setning) or (DAGORDET.search(setning) and SISTE.search(setning)))


def _malteksten(t: str) -> str:
    """Malen uten Jinja-kommentarene, med antall_sjekker som tallet."""
    t = re.sub(r"\{#.*?#\}", " ", t, flags=re.S)
    t = re.sub(r"\{\{\s*antall_sjekker\s*\}\}", "3", t)
    t = re.sub(r"\{%.*?%\}", " ", t, flags=re.S)
    t = re.sub(r"\{\{.*?\}\}", " X ", t, flags=re.S)
    return tekst(t)


def _alle_tekstene(demo_klient, ekte_klient) -> list[tuple[str, str]]:
    import dataclasses

    from hjelpetekster import hjelpetekster
    from omvisning import omvisningen

    ut = []
    for navn, k in (("demo", demo_klient), ("ekte", ekte_klient)):
        for a in VAKTSIDENE:
            ut.append((f"{navn} {a}", tekst(side(k, a))))
    for noekkel, h in hjelpetekster().items():
        ut.append((f"hjelpetekster[{noekkel}]", f"{h.tittel} {h.ren}"))

    def strengene(obj):
        if isinstance(obj, str):
            yield obj
        elif dataclasses.is_dataclass(obj):
            for felt in dataclasses.fields(obj):
                if felt.name != "kilder":
                    yield from strengene(getattr(obj, felt.name))
        elif isinstance(obj, dict):
            for v in obj.values():
                yield from strengene(v)
        elif isinstance(obj, (list, tuple)):
            for v in obj:
                yield from strengene(v)

    for s in ("oversikt", "aksje", "investorside", "boersometer", "min_liste", "folg", "innstillinger"):
        for demo in (True, False):
            for t in strengene(omvisningen(side=s, demo=demo)):
                ut.append((f"omvisningen[{s}, demo={demo}]", tekst(t)))
    for mal in sorted(MALENE.glob("*.html")):
        ut.append((f"templates/{mal.name}", _malteksten(mal.read_text(encoding="utf-8"))))
    hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
    ut.append(("docs/hjelp.md", hjelp[hjelp.index("\n## Demoen") :]))
    return ut


def test_ak17_ingen_tekst_sier_siste_boersdag_om_rammen(klient, ekte):  # noqa: F811
    """AK17: ingen setning sier at rammen, ringen eller streken gjelder
    siste børsdag, og ingen sier «3 av 3 siste børsdag». Ville feilet med
    T1–T13 fra før byggingen."""
    funn, brukte = [], set()
    for hvor, t in _alle_tekstene(klient, ekte):
        for setning in _setningene(t):
            if not _treffer(setning):
                continue
            unntak = [u for u in UNNTAKENE if u in setning]
            if unntak:
                brukte.update(unntak)
                continue
            funn.append((hvor, setning[:200]))
    assert funn == []
    assert brukte == set(UNNTAKENE), set(UNNTAKENE) - brukte


def test_ak17_vakta_virker():
    """Vakta finner setningene den skal finne, og ikke andre."""
    assert _treffer("Gul ramme betyr 3 av 3 på siste børsdag, 09.10.")
    assert _treffer("Ringen rundt styrken viser det samme for siste børsdag.")
    assert _treffer("3 av 3 siste børsdag")
    assert not _treffer("Øverst i hver rad står siste børsdag, fredag 09.10.")
    assert not _treffer("Rammen viser signalet den dagen.")
    assert _malteksten("{{ antall_sjekker }} av {{ antall_sjekker }} siste børsdag{# rammen siste børsdag #}") == (
        "3 av 3 siste børsdag"
    )
