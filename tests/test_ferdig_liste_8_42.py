"""Story 8.42, del C: U144, U142 og «1 egen» / «3 egne»
(spec-8-42-dag-for-dag-og-ordlista.md, spørsmål 13–15, gruppens svar 10.12
kl. 20:05).

Demoen og en testbase med demoens kurser uten demomerket (tmp_path, regel
22). Notatkortene som står i basen, leses av basen, ikke skrevet i testen.
Ingen nettkall (AD-8).
"""

import logging
import re
import sqlite3
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

import innstillinger
import lagring_sqlite
from lagring_sqlite import SqliteNotatlager
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient, tekst  # noqa: F401

ADRESSE = "/ferdig-liste?liste=mest-omsatte"


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def _sti(klient) -> Path:  # noqa: F811
    import app as app_modul

    return Path(app_modul.demo_sti() if app_modul.demo_paa() else lagring_sqlite.BASE_STI)


def _side(klient, adresse: str = ADRESSE) -> str:  # noqa: F811
    svar = klient.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.get_data(as_text=True)


def _fjernes(side: str) -> list[str]:
    """Radene under «Er du sikker?» for aksjene som fjernes.

    Rettet 2026-12-21 (story 8.54, h, gruppens svar 20.12 kl. 21:57): én liste,
    der aksjene som fjernes, har klassen «fjernes». Var en egen <ul class="fjernes">."""
    treff = re.search(r'<ol class="ferdig-liste"[^>]*>(.*?)</ol>', side, re.DOTALL)
    assert treff, "lista på «Er du sikker?» mangler"
    return re.findall(r'<li class="fjernes">(.*?)</li>', treff.group(1), re.DOTALL)


def _med_kort(klient) -> set[str]:  # noqa: F811
    tilkobling = sqlite3.connect(_sti(klient))
    try:
        return {r[0] for r in tilkobling.execute("SELECT DISTINCT symbol FROM notat")}
    finally:
        tilkobling.close()


def _lista(klient) -> dict[str, str]:  # noqa: F811
    """Aksjene i lista nå, symbol: navn, lest av basen."""
    tilkobling = sqlite3.connect(_sti(klient))
    try:
        return dict(tilkobling.execute("SELECT symbol, navn FROM aksje"))
    finally:
        tilkobling.close()


class TestAK10U144:
    def test_knappen_heter_bytt_hele_lista(self, versjon):
        """Ville feilet med «Bruk denne lista», som før."""
        side = _side(versjon)
        assert '<button type="submit" class="knapp hoved">Bytt hele lista</button>' in side
        assert "Bruk denne lista" not in side

    def test_aksjene_som_fjernes_staar_med_navn(self, versjon):
        """Ville feilet hvis siden bare sa antallet, som før, eller en aksje
        som fjernes, sto uten navnet og tickeren."""
        side = _side(versjon)
        rader = _fjernes(side)
        # Rettet 2026-12-21 (story 8.54, h): innledningen sier «N kommer inn, M fjernes
        # og K blir stående.». Var «og M aksjer som er i lista nå, fjernes».
        # Rettet 2026-12-21 (gruppens svar kl. 17:31): bare delene som ikke er 0, så
        # antallet leses i innledningen uansett hva som står rundt. Var
        # «kommer inn, (\d+) fjernes og».
        innledningen = re.search(r'<p class="foer-knappen">(.*?)</p>', side, re.DOTALL).group(1)
        antall = re.search(r"(\d+) fjernes", tekst(innledningen))
        assert antall and int(antall.group(1)) == len(rader) > 0, (antall, len(rader))
        lista = _lista(versjon)
        for rad in rader:
            symbol = re.search(r'<span class="linje">([^<]+)</span>', rad).group(1).strip()
            assert symbol in lista and lista[symbol] in tekst(rad), rad

    def test_notatkortet_nevnes(self, versjon):
        """Spørsmål 13: ville feilet hvis en aksje som fjernes og har et
        notatkort, ikke sa det, eller en uten kort sa det. Testen skriver et
        kort på den første som fjernes, så minst én har det."""
        foerste = re.search(r'<span class="linje">([^<]+)</span>', _fjernes(_side(versjon))[0]).group(1).strip()
        tilkobling = sqlite3.connect(_sti(versjon))
        try:
            if foerste not in _med_kort(versjon):
                SqliteNotatlager(tilkobling).skriv(
                    foerste, date(2026, 10, 1), "Et notat", datetime(2026, 10, 1, 18, tzinfo=timezone.utc)
                )
        finally:
            tilkobling.close()
        med_kort = _med_kort(versjon)
        for rad in _fjernes(_side(versjon)):
            symbol = re.search(r'<span class="linje">([^<]+)</span>', rad).group(1).strip()
            assert ("har et notatkort, som blir liggende" in tekst(rad)) is (symbol in med_kort), rad

    def test_ikke_naar_notater_er_av(self, versjon):
        """Spørsmål 13: ville feilet hvis kortet ble nevnt med bryteren «Notater» av."""
        tilkobling = sqlite3.connect(_sti(versjon))
        try:
            innstillinger.sett(tilkobling, innstillinger.VIS_NOTATER, False)
        finally:
            tilkobling.close()
        assert "notatkort" not in _side(versjon)

    def test_notatkortene_kan_ikke_leses(self, versjon, monkeypatch, caplog):
        """Gjennomgangen 11.12 (L12, TH5): ville feilet hvis siden ga en
        feil, eller sa noe om notatkortene, når de ikke kunne leses. Testen
        skriver et kort på den første som fjernes, så siden ellers ville
        sagt det, og lar lesingen feile."""
        foerste = re.search(r'<span class="linje">([^<]+)</span>', _fjernes(_side(versjon))[0]).group(1).strip()
        tilkobling = sqlite3.connect(_sti(versjon))
        try:
            if foerste not in _med_kort(versjon):
                SqliteNotatlager(tilkobling).skriv(
                    foerste, date(2026, 10, 1), "Et notat", datetime(2026, 10, 1, 18, tzinfo=timezone.utc)
                )
        finally:
            tilkobling.close()
        assert "har et notatkort" in _side(versjon)

        def feiler(self):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(SqliteNotatlager, "alle_kort", feiler)
        with caplog.at_level(logging.WARNING):
            side = _side(versjon)
        assert _fjernes(side) and "har et notatkort" not in side
        assert "Notatkortene kunne ikke leses: OperationalError: database is locked" in caplog.text


class TestAK11U142:
    def test_foelg_har_synlig_overskrift_og_hovedstil(self, versjon):
        """Spørsmål 14: ville feilet med kolonnen uten synlig overskrift, eller
        knappen i raden som en vanlig knapp. Demoen følger 18 av 18, så
        knappene prøves i et bytte, der de heter «Bytt inn»."""
        side = _side(versjon, "/folg")
        hode = re.search(r"<thead>(.*?)</thead>", side, re.DOTALL).group(1)
        assert re.search(r'<th class="valg">Følg</th>', hode), hode
        side = _side(versjon, "/folg?bytt=BRFE")
        knapper = re.findall(r'<td class="valg"><a class="([^"]+)"[^>]*>Bytt inn</a>', side)
        assert knapper and set(knapper) == {"knapp hoved"}, set(knapper)
        assert '<th class="valg">Bytt inn</th>' in side


class TestAK12Egne:
    def test_egne_med_substantiv(self, versjon):
        """Spørsmål 15: ville feilet med «1 egen» og «3 egne» uten «aksje» og
        «aksjer», som før."""
        linje = re.search(r'<p class="antall-egne">(.*?)</p>', _side(versjon, "/"), re.DOTALL)
        assert linje, "linja under «Dine egne aksjer» mangler"
        treff = re.match(r"(\d+) (egen aksje|egne aksjer) · appen følger ", tekst(linje.group(1)))
        assert treff, tekst(linje.group(1))
        assert (treff.group(2) == "egen aksje") is (treff.group(1) == "1"), treff.groups()
