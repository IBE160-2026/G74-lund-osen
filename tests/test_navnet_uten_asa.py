"""Navnet uten «ASA» (gruppens funn 14.12 kl. 19:20, rådet anbefalte det).

Aksjer brukeren følger selv, vises med navnet fra børslista, for eksempel
«Atea ASA», mens de 15 vises uten. « ASA» og « ASA.» på slutten tas bort der
navnet vises: oversikten, Min liste, «Følg en aksje», aksjesiden, notatene og
KI-teksten (som får navnet fra lista appen leser, les_lista). Navnet som er
lagret i børslista, ønsket og aksje, endres ikke.

Testbasen ligger under tmp_path (regel 22), og ingen test gjør nettkall (AD-8).
"""

import pytest

from kursdata import visningsnavn
from lagring_sqlite import aapne_base, les_lista
from test_aksjer_som_venter_8_34 import _foelg, _side, base, faste_bransjer, klient  # noqa: F401


@pytest.mark.parametrize(
    ("lagret", "vist"),
    [
        ("Atea ASA", "Atea"),
        ("Solstad Maritime ASA", "Solstad Maritime"),
        ("Solstad Maritime ASA.", "Solstad Maritime"),
        ("Ny Aksje ASA ", "Ny Aksje"),
        # Gruppens funn 14.12 kl. 22:23: «Norske Skog Asa» i den ekte versjonen.
        ("Norske Skog Asa", "Norske Skog"),
        ("Norske Skog asa", "Norske Skog"),
        ("Norske Skog Asa.", "Norske Skog"),
        # Tillegget kl. 22:23: også « AS» og « As», som i boerslista.
        ("NorAm Drilling AS", "NorAm Drilling"),
        ("Norsk Titanium AS", "Norsk Titanium"),
        ("Norcod As", "Norcod"),
        ("Nordhealth AS", "Nordhealth"),
        ("Nordhealth AS.", "Nordhealth"),
        # « Ltd» og « A/S» står, og et navn som bare er endelsen.
        ("Noe Ltd", "Noe Ltd"),
        ("Noe A/S", "Noe A/S"),
        ("AS", "AS"),
        ("Kask AS Holding", "Kask AS Holding"),
        ("Atlas", "Atlas"),
        # Bare på slutten, og bare som eget ord.
        ("ASA", "ASA"),
        ("Asa Bank", "Asa Bank"),
        ("Kasa ASA Holding", "Kasa ASA Holding"),
        ("Nasa", "Nasa"),
        ("Visa asa holding", "Visa asa holding"),
        ("Hovedkasa", "Hovedkasa"),
        ("Equinor", "Equinor"),
        ("", ""),
    ],
)
def test_visningsnavnet(lagret, vist):
    """Ville feilet hvis « ASA», « Asa», « asa», « AS» eller « As» sto igjen
    på slutten, eller noe annet ble tatt bort."""
    assert visningsnavn(lagret) == vist


def _lagret(sti, sql: str, verdier: tuple = ()) -> list[tuple]:
    t = aapne_base(sti)
    try:
        return t.execute(sql, verdier).fetchall()
    finally:
        t.close()


def test_sidene_viser_navnet_uten_asa(klient, base):  # noqa: F811
    """Ville feilet hvis «Ny Aksje ASA» sto på oversikten, i Min liste, på
    «Følg en aksje», i spørsmålet «Følge …?» eller på aksjesiden etter at brukeren følger den, eller
    hvis navnet som er lagret, ble endret."""
    foer = _side(klient, "/folg")
    assert "Ny Aksje ASA" not in foer and "Ny B ASA" not in foer
    assert "Ny Aksje" in foer
    spoersmaalet = _side(klient, "/folg?kode=NYB")
    assert "Følge Ny B?" in spoersmaalet and "Ny B ASA" not in spoersmaalet
    _foelg(klient, "NYA")
    for sti in ("/", "/min-liste", "/aksje/NYA"):
        side = _side(klient, sti)
        assert "Ny Aksje ASA" not in side, sti
        assert "Ny Aksje" in side, sti
    # En aksje som følges, står ikke i lista på «Følg en aksje» lenger.
    assert "Ny Aksje ASA" not in _side(klient, "/folg")
    assert _lagret(base, "SELECT navn FROM boersliste WHERE kode = 'NYA'") == [("Ny Aksje ASA",)]


def test_lista_appen_leser_har_navnet_uten_asa(klient, base):  # noqa: F811
    """Ville feilet hvis aksjen, når den er hentet og står i aksje, hadde
    «ASA» i navnet på oversikten og i grunnlaget KI-teksten får (les_lista),
    eller hvis navnet i aksje ble endret."""
    from datetime import date

    t = aapne_base(base)
    try:
        with t:
            t.execute(
                "INSERT INTO aksje (symbol, ticker, navn, sektor) VALUES ('NYA', 'NYA.OL', 'Ny Aksje ASA', 'Kraft')"
            )
        navnene = {a.symbol: a.navn for a in les_lista(t, date(2026, 9, 23))}
    finally:
        t.close()
    assert navnene["NYA"] == "Ny Aksje"
    side = _side(klient, "/")
    assert "Ny Aksje ASA" not in side and "Ny Aksje" in side
    assert _lagret(base, "SELECT navn FROM aksje WHERE symbol = 'NYA'") == [("Ny Aksje ASA",)]


def test_egne_aksjer_og_din_egen_liste_har_navnet_uten_asa(klient, base):  # noqa: F811
    """Gruppen så 14.12 kl. 21:33 «Solstad Maritime ASA» og «Atea ASA» i
    «Dine egne aksjer» og i kortene i «Din egen liste» i den ekte versjonen.
    Ville feilet hvis _egne_regnet() brukte navnet fra aksje uten
    visningsnavn for en egen aksje som er hentet, eller hvis navnet i aksje
    ble endret."""
    _foelg(klient, "NYA")
    t = aapne_base(base)
    try:
        with t:
            t.execute(
                "INSERT INTO aksje (symbol, ticker, navn, sektor) VALUES ('NYA', 'NYA.OL', 'Ny Aksje ASA', 'Kraft')"
            )
            t.execute("UPDATE oenske SET tatt_i_bruk = '2026-09-23T12:00' WHERE symbol = 'NYA'")
    finally:
        t.close()
    for sti in ("/", "/min-liste"):
        side = _side(klient, sti)
        assert "Ny Aksje ASA" not in side, sti
        assert "Ny Aksje" in side, sti
    assert _lagret(base, "SELECT navn FROM aksje WHERE symbol = 'NYA'") == [("Ny Aksje ASA",)]
