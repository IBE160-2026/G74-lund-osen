"""Story 8.32: halvfet skrift og strek forklares, og de to tabellene merker
likt (gruppens svar 03.12 kl. 22:40, spesifikasjonen
spec-8-32-halvfet-og-strek.md).

Testene bruker demobasen, laget i tmp_path, som i test_funnene_8_2b.py.
Ingen nett og ingen henting (AD-8, regel 22).
"""

import dataclasses
import re
import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
from lagring_sqlite import demo_sti

STIL = (Path(__file__).resolve().parent.parent / "src" / "static" / "stil.css").read_text(encoding="utf-8")

# En dag før siste børsdag i demoen, som i test_funnene_8_2b.py.
ANNEN_DAG = "2026-10-01"


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))


@pytest.fixture(scope="module")
def mal(tmp_path_factory):
    sti = tmp_path_factory.mktemp("demomal832") / "demo.db"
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


def _regel(velger: str, stil: str = STIL) -> str:
    treff = re.search(r"(?:^|\n)\s*(?::where\(\.side-[a-z]+\) )?" + re.escape(velger) + r"\s*\{([^}]*)\}", stil)
    assert treff, f"ingen regel for {velger}"
    return treff.group(1)


def _tekst(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def _punkter(html: str) -> list[str]:
    """Punktene i kortet «Slik leser du …», som HTML."""
    del_ = html.split('<section class="slik-leser"', 1)[1].split("</section>", 1)[0]
    return re.findall(r"<li>(.*?)</li>", del_, flags=re.DOTALL)


def _linja(html: str) -> str:
    """Punktet «Halvfet og strek» i «Slik leser du tabellen»."""
    # Story 8.38 (AK1): raden heter «Gul strek».
    treff = [p for p in _punkter(html) if "<strong>Gul strek</strong>" in p]
    assert len(treff) == 1, [_tekst(p)[:40] for p in _punkter(html)]
    return treff[0]


def _rader_oversikten(html: str) -> dict[str, str]:
    """Klassen på raden for hver aksje i tabellen på oversikten."""
    ut = {}
    for klasse, rad in re.findall(r'<tr\s*(?:class="([^"]*)")?\s*>(.*?)</tr>', html, re.S):
        symbol = re.search(r'id="rad-([A-Z0-9]+)"', rad)
        if symbol:
            ut[symbol.group(1)] = klasse
    return ut


def _rader_boersometeret(html: str) -> dict[str, str]:
    """Klassen på raden for hver aksje i tabellen i børsometeret."""
    tabell = html.split('<table class="boersometertabell">', 1)[1].split("</table>", 1)[0]
    ut = {}
    for klasse, rad in re.findall(r'<tr\s*(?:class="([^"]*)")?\s*>\s*(<td class="selskap">.*?)</tr>', tabell, re.S):
        ut[re.search(r'href="/aksje/([A-Z0-9]+)', rad).group(1)] = klasse
    return ut


# --- Linja i «Slik leser du tabellen» ----------------------------------------


def test_linja_staar_rett_etter_signalstyrke(klient):
    """Ville feilet uten linja, eller med linja et annet sted i kortet."""
    punkter = _punkter(_html(klient, "/"))
    titler = [re.search(r"<strong>(.*?)</strong>", p).group(1) for p in punkter]
    assert titler == ["Signalstyrke 0–3", "Gul strek", "Retning", "Selskapsnavnet"]


def test_linja_sier_hva_halvfet_og_strek_betyr(klient):
    """Ordlyden fra gruppens svar, med tallene fra terskelen og antallet
    sjekker. Hver setning står på egen linje, som de andre punktene (U24)."""
    linja = _linja(_html(klient, "/"))
    # Story 8.38 (AK26): styrkene er merker fra styrke(), så teksten leses uten taggene.
    setningene = re.findall(r'<span class="setning">(.*?)</span>(?= <span class="setning">|</span>)', linja)
    assert [re.sub(r"<[^>]+>", "", s) for s in setningene] == [
        "Aksjen skilte seg ut, med 2 av 3 eller 3 av 3.",
        "Raden står slik også når du sorterer tabellen.",
    ]


@pytest.mark.parametrize(
    ("terskel", "setning"),
    [
        # Story 8.38 (AK26): styrkene som merker.
        (1, "Aksjen skilte seg ut, med 1 av 3, 2 av 3 eller 3 av 3."),
        (3, "Aksjen skilte seg ut, med 3 av 3."),
    ],
)
def test_linja_foelger_terskelen(klient, monkeypatch, terskel, setning):
    """Ville feilet hvis «2 eller 3» sto fast i malen."""
    monkeypatch.setattr(app_modul, "STANDARD", dataclasses.replace(app_modul.STANDARD, terskel=terskel))
    linja = _linja(_html(klient, "/"))
    setningene = re.findall(r'<span class="setning">(.*?)</span>(?= <span class="setning">|</span>)', linja)
    assert re.sub(r"<[^>]+>", "", setningene[0]) == setning


def test_linja_staar_ogsaa_naar_tabellen_er_sortert(klient):
    """Linja sier at raden står slik også i en sortert tabell, og da står
    både linja og merkene. Ville feilet hvis sorteringen tok bort klassene."""
    html = _html(klient, "/?sorter=endring&orden=synkende")
    assert "Raden står slik også når du sorterer tabellen." in _linja(html)
    assert _rader_oversikten(html) == _rader_oversikten(_html(klient, "/"))


def test_symbolet_har_strek_og_halvfet_og_er_skjult_for_skjermleseren(klient):
    """Symbolet er en liten rad, pynt for synet. Ville feilet uten
    aria-hidden, uten streken eller med vanlig skriftvekt."""
    linja = _linja(_html(klient, "/"))
    felt = re.match(r'\s*<span class="symbolfelt" aria-hidden="true">(.*?)</span>\s*<span>', linja, re.S)
    assert felt, linja[:200]
    assert '<span class="radproeve">' in felt.group(0)
    regel = _regel(".symbolfelt .radproeve")
    assert "font-weight: 600" in regel
    assert re.search(r"box-shadow: inset 4px 0 0 var\(--(lys-)?oransje\)", regel), regel


# --- De to tabellene merker likt --------------------------------------------


def test_siste_boersdag_merker_de_to_tabellene_de_samme_radene(klient):
    """Ville feilet hvis tabellen i børsometeret bare hadde strek ved 3 av 3,
    eller ingen halvfet rad."""
    oversikten = _rader_oversikten(_html(klient, "/"))
    boersometeret = _rader_boersometeret(_html(klient, "/boersometer"))
    assert boersometeret and set(boersometeret) <= set(oversikten)
    assert boersometeret == {symbol: oversikten[symbol] for symbol in boersometeret}
    # Demoen har både 2 av 3 og 3 av 3 siste børsdag, så begge merkene prøves.
    assert {"utslag", "utslag alle", ""} <= set(boersometeret.values())


def test_en_periode_merker_som_siste_boersdag(klient):
    """En periode slutter på siste børsdag, så radene merkes som der, i
    begge tabellene."""
    siste = _rader_boersometeret(_html(klient, "/boersometer"))
    oversikten = _rader_oversikten(_html(klient, "/?periode=1-uke"))
    boersometeret = _rader_boersometeret(_html(klient, "/boersometer?periode=1-uke"))
    assert boersometeret == siste
    assert boersometeret == {symbol: oversikten[symbol] for symbol in boersometeret}


def test_en_annen_dag_merker_de_to_tabellene_de_samme_radene(klient):
    """Snudd i story 8.44 (AK12, svaret 11.12 kl. 18:20): en annen dag
    merkes radene i børsometeret som siste børsdag, med halvfet og strek
    fra signalet den dagen. Før 8.44 hadde de strek ved 3 av 3 siste
    børsdag, uten halvfet (story 8.17a). Navnet på testen står som før.
    Ville feilet med class="gul", som før."""
    html = _html(klient, f"/boersometer?periode=velg&dag={ANNEN_DAG}")
    boersometeret = _rader_boersometeret(html)
    # Story 8.44 (AK13): oversikten merker dagen på samme måte.
    oversikten = _rader_oversikten(_html(klient, f"/?periode=velg&dag={ANNEN_DAG}"))
    felles = set(oversikten) & set(boersometeret)
    assert felles
    assert {s: boersometeret[s] for s in felles} == {s: oversikten[s] for s in felles}
    tabell = html.split('<table class="boersometertabell">', 1)[1].split("</table>", 1)[0]
    for symbol, klasse in boersometeret.items():
        rad = tabell.split(f'href="/aksje/{symbol}', 1)[1].split("</tr>", 1)[0]
        ventet = "utslag alle" if "pille tre-av-tre" in rad else "utslag" if "pille to-av-tre" in rad else ""
        assert klasse == ventet, (symbol, klasse)
    assert {"utslag", ""} <= set(boersometeret.values())


def test_merkingen_i_boersometeret_foelger_terskelen(klient, monkeypatch):
    """Som oversikten: med terskel 3 er 2 av 3 ikke merket, og med terskel 1
    er også 1 av 3 merket (gjennomgangen, TH3). Ville feilet hvis 2 sto fast
    i malen."""
    foer = _rader_boersometeret(_html(klient, "/boersometer"))
    assert "utslag" in foer.values()
    monkeypatch.setattr(app_modul, "STANDARD", dataclasses.replace(app_modul.STANDARD, terskel=3))
    oversikten = _rader_oversikten(_html(klient, "/"))
    boersometeret = _rader_boersometeret(_html(klient, "/boersometer"))
    assert boersometeret == {symbol: oversikten[symbol] for symbol in boersometeret}
    assert set(boersometeret.values()) == {"utslag alle", ""}
    monkeypatch.setattr(app_modul, "STANDARD", dataclasses.replace(app_modul.STANDARD, terskel=1))
    oversikten = _rader_oversikten(_html(klient, "/"))
    boersometeret = _rader_boersometeret(_html(klient, "/boersometer"))
    assert boersometeret == {symbol: oversikten[symbol] for symbol in boersometeret}
    merket = lambda rader: sum(k.startswith("utslag") for k in rader.values())  # noqa: E731
    assert merket(boersometeret) > merket(foer)


def test_unntaket_en_aksje_uten_kurs_siste_boersdag(klient):
    """Gruppens svar 04.12 kl. 18:26 (gjennomgangen, GT1): et kjent unntak.
    Oversikten bygger raden av aksjens nyeste kursdag, så en aksje uten kurs
    siste børsdag kan ha utslag der, mens børsometeret viser «Ingen kurs» og
    raden i tabellen ikke har noen klasse. Testen låser unntaket: den feiler
    hvis en av tabellene endres, så unntaket må avgjøres på nytt."""
    with sqlite3.connect(demo_sti()) as tilkobling:
        siste, foer = (r[0] for r in tilkobling.execute("SELECT DISTINCT dato FROM kurs ORDER BY dato DESC LIMIT 2"))
        symbol = tilkobling.execute(
            "SELECT symbol FROM vurdering WHERE dato = ? AND styrke >= ? ORDER BY symbol LIMIT 1",
            (foer, app_modul.STANDARD.terskel),
        ).fetchone()[0]
        tilkobling.execute("DELETE FROM kurs WHERE symbol = ? AND dato = ?", (symbol, siste))
        tilkobling.execute("DELETE FROM vurdering WHERE symbol = ? AND dato = ?", (symbol, siste))
    tilkobling.close()
    oversikten = _rader_oversikten(_html(klient, "/"))
    boersometeret = _rader_boersometeret(_html(klient, "/boersometer"))
    assert oversikten[symbol].startswith("utslag")
    assert boersometeret[symbol] == ""
    # Alle de andre radene er merket likt.
    andre = set(boersometeret) - {symbol}
    assert {s: boersometeret[s] for s in andre} == {s: oversikten[s] for s in andre}


# --- Høyden og «Rammen» -----------------------------------------------------


def test_radene_i_tabellen_i_boersometeret_er_like_hoeye_som_foer():
    """Høyden på 66 px gjelder tabellen på oversikten, ikke tabellen i
    børsometeret. Ville feilet hvis radene der ble 66 px med klassen utslag."""
    assert "height: 66px" in _regel("tr.utslag td")
    regel = _regel("table.boersometertabell tr.utslag td")
    assert "height: auto" in regel
    assert "font-weight" not in regel
    # Ingen annen regel gir cellene i tabellen i børsometeret en høyde.
    for velger, innhold in re.findall(r"([^{}]*boersometertabell[^{}]*)\{([^}]*)\}", STIL):
        if re.search(r"\b(td|tr)\b", velger) and "tr.utslag td" not in velger:
            assert not re.search(r"(?<![-\w])height:", innhold), velger


def test_rammen_sier_at_tabellen_viser_de_samme_aksjene(klient):
    """Ville feilet uten setningen i «Rammen»."""
    rammen = [p for p in _punkter(_html(klient, "/boersometer")) if "<strong>Rammen</strong>" in p]
    assert len(rammen) == 1
    # Story 8.38 (AK1): «gul strek».
    assert "Tabellen under viser de samme aksjene med gul strek." in _tekst(rammen[0])


def test_rammen_en_annen_dag_sier_bare_strek(klient):
    """Snudd i story 8.44 (T2, AK16): en annen dag merkes radene som siste
    børsdag, så «Rammen» sier det samme som da. Før 8.44 hadde radene strek
    uten halvfet, og setningen sa «Tabellen under har gul strek ved aksjene
    med gul ramme.». Navnet på testen står som før."""
    html = _html(klient, f"/boersometer?periode=velg&dag={ANNEN_DAG}")
    rammen = _tekst([p for p in _punkter(html) if "<strong>Rammen</strong>" in p][0])
    assert "Tabellen under har gul strek ved aksjene med gul ramme." not in rammen
    assert "Tabellen under viser de samme aksjene med gul strek." in rammen
