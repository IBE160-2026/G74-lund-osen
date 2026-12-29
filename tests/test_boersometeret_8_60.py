"""Story 8.60: tre rettinger på Børsometeret (spec-8-60-boersometeret.md,
gruppens svar 28.12 kl. 19:24 på E1–E7).

Testene bruker demobasen, laget i tmp_path av fixturen i conftest.py, som
flytter BASE_STI. Ingen nett og ingen henting.
"""

import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
from lagring_sqlite import demo_sti

ROT = Path(__file__).resolve().parent.parent
HJELPEN = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")

SISTE = "/boersometer"
PERIODE = "/boersometer?periode=1-uke"
ANNEN_DAG = "/boersometer?periode=velg&dag=2026-10-05"


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    # Som i test_demo.py: datoene på sidene avhenger ikke av året testen kjøres.
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))


@pytest.fixture(scope="module")
def mal(tmp_path_factory):
    import demo

    sti = tmp_path_factory.mktemp("demomal") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture
def klient(mal, monkeypatch):
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mal, sti)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    return app_modul.app.test_client()


def _html(klient, sti: str) -> str:
    svar = klient.get(sti)
    assert svar.status_code == 200, sti
    return svar.get_data(as_text=True)


def _tekst(html: str) -> str:
    return re.sub(r"[ \t\r\n]+", " ", re.sub(r"<[^>]+>", "", html)).strip()


# --- E3: «under vanlig» i stedet for «lavt» ----------------------------------


def test_volumordet_under_1_er_under_vanlig(klient):
    """T6. Ville feilet hvis ordet i tabellen eller for skjermleseren fortsatt
    var «lavt», eller hvis de to andre ordene ble endret."""
    from boersometer import HOEY, LAV, VANLIG, VOLUMORD

    assert VOLUMORD == {LAV: "under vanlig", VANLIG: "vanlig", HOEY: "høyt"}
    html = _html(klient, SISTE)
    tabellen = html.split('<table class="boersometertabell">', 1)[1].split("</table>", 1)[0]
    ordene = re.findall(r'([\d,]+) <span class="volumord">\(([^)]+)\)</span>', tabellen)
    under = [(tall, ord_) for tall, ord_ in ordene if float(tall.replace(",", ".")) < 1]
    assert under and all(ord_ == "under vanlig" for _, ord_ in under), under
    kartet = html.split('<div class="kart"', 1)[1].split('<details class="tallene"', 1)[0]
    # Skjermleseren får ordet i hver rute, med de samme tilfellene som tabellen.
    assert kartet.count(", volum under vanlig</span>") == len(under)
    assert not re.search(r"\blavt\b", html, re.I)


def test_hjelpen_sier_under_vanlig():
    """T9 (regel 19). Ville feilet hvis docs/hjelp.md fortsatt sa «lavt under 1»."""
    assert (
        "«Volum mot vanlig» har to desimaler: under vanlig når det er under 1, vanlig fra 1 til og med 1,5 "
        "og høyt over 1,5" in HJELPEN
    )
    assert "lavt under 1" not in HJELPEN


# --- E4: forklaringen «Rammen» -----------------------------------------------

RAMMEN = (
    "Rammen Tykk, mørk ramme rundt ruta: 2 av 3. Tykk, gul ramme: 3 av 3. Rammen viser signalet siste børsdag, "
    "også i en periode. Velger du en annen dag, står bare den gule, ved aksjene med 3 av 3 siste børsdag. "
    "Ringen rundt styrken i ruta viser det samme for siste børsdag, som i tabellen på oversikten."
)


def _rammen(html: str) -> str:
    return _tekst("<strong>Rammen</strong>" + html.split("<strong>Rammen</strong>", 1)[1].split("</li>", 1)[0])


@pytest.mark.parametrize("adresse", [SISTE, PERIODE, ANNEN_DAG])
def test_rammen_sier_det_samme_en_annen_dag(klient, adresse):
    """T12. Ville feilet hvis forklaringen fortsatt sa «også en annen dag»,
    eller var en annen siste børsdag, i en periode eller en annen dag."""
    rammen = _rammen(_html(klient, adresse))
    assert rammen.startswith(RAMMEN), rammen
    assert "også en annen dag" not in rammen


# --- E5: «Uten ramme» bare siste børsdag og i en periode ---------------------


@pytest.mark.parametrize(("adresse", "staar"), [(SISTE, True), (PERIODE, True), (ANNEN_DAG, False)])
def test_uten_ramme_staar_ikke_en_annen_dag(klient, adresse, staar):
    """T12 og E5. Ville feilet hvis «Uten ramme: 0 av 3 eller 1 av 3.» sto en
    annen dag, der en aksje med 2 av 3 siste børsdag heller ikke har ramme,
    eller hvis setningen manglet siste børsdag eller i en periode."""
    rammen = _rammen(_html(klient, adresse))
    assert ("Uten ramme: 0 av 3 eller 1 av 3." in rammen) is staar, rammen
    # Setningen om tabellen er som før.
    tabellen = "Tabellen under viser de samme aksjene" if staar else "Tabellen under har gul strek ved aksjene"
    assert tabellen in rammen
