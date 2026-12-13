"""Story 8.46: lista over Oslo Børs hentes, og søket viser treff fra starten
først - spec-8-46-boerslista-og-soeket.md, gruppens svar 13.12 kl. 21:32.

Hver test har sin egen base og sine egne mapper under tmp_path (regel 22).
lagring_fil.DATA_KATALOG peker mot tmp_path/data i hver test
(tests/conftest.py), så ingen test leser eller skriver data/. Ingen test gjør
nettkall (AD-8): lista og kvoten kommer fra falske funksjoner.
"""

import json
from datetime import date

import pytest

import boerslista
import fetch_prices as fp
import hjelpetekster as ht
import lagring_fil
import lagring_sqlite
from lagring_sqlite import aapne_base

# Den godkjente teksten, ordrett fra svaret 13.12 kl. 21:32.
IKKE_HENTET = "Lista over aksjene på Oslo Børs er ikke hentet ennå. Den hentes ved neste henting og bruker 1 kall."

RADENE = [
    {
        "Code": "NYA",
        "Country": "Norway",
        "Currency": "NOK",
        "Exchange": "OL",
        "Isin": "X",
        "Name": "Ny Aksje ASA",
        "Type": "Common Stock",
    },
    {
        "Code": "FOND",
        "Country": "Norway",
        "Currency": "NOK",
        "Exchange": "OL",
        "Isin": "Y",
        "Name": "Et fond",
        "Type": "FUND",
    },
    {
        "Code": "NYB",
        "Country": "Norway",
        "Currency": "NOK",
        "Exchange": "OL",
        "Isin": "Z",
        "Name": "Ny B ASA",
        "Type": "Common Stock",
    },
]


def _fil(mappe, dato: str, rader=None):
    mappe.mkdir(parents=True, exist_ok=True)
    sti = mappe / f"symbolliste-OL-{dato}.json"
    sti.write_text(json.dumps(RADENE if rader is None else rader), encoding="utf-8")
    return sti


def _kodene(base) -> list[str]:
    tilkobling = aapne_base(base)
    try:
        return [r[0] for r in tilkobling.execute("SELECT kode FROM boersliste ORDER BY kode")]
    finally:
        tilkobling.close()


class TestNyesteFil:
    """AK5: den nyeste fila finnes uten fast dato i navnet."""

    def test_den_nyeste_etter_datoen_i_navnet(self, tmp_path):
        ny, gammel = tmp_path / "boerslista", tmp_path / "proever"
        _fil(gammel, "2026-10-22")
        _fil(ny, "2026-11-01")
        nyeste = _fil(ny, "2026-12-14")
        assert boerslista.listefil((ny, gammel)) == nyeste

    def test_den_gamle_i_proever_finnes(self, tmp_path):
        """Ville feilet hvis fila fra §40 på gruppens maskin ikke ble funnet."""
        ny, gammel = tmp_path / "boerslista", tmp_path / "proever"
        fra_40 = _fil(gammel, "2026-10-22")
        assert boerslista.listefil((ny, gammel)) == fra_40

    def test_en_nyere_i_proever_gaar_foran(self, tmp_path):
        """Ville feilet hvis mappa avgjorde og ikke datoen."""
        ny, gammel = tmp_path / "boerslista", tmp_path / "proever"
        _fil(ny, "2026-10-22")
        nyest = _fil(gammel, "2026-10-23")
        assert boerslista.listefil((ny, gammel)) == nyest

    def test_lik_dato_gir_den_foerste_mappa(self, tmp_path):
        ny, gammel = tmp_path / "boerslista", tmp_path / "proever"
        _fil(gammel, "2026-12-14")
        foerst = _fil(ny, "2026-12-14")
        assert boerslista.listefil((ny, gammel)) == foerst

    def test_navn_uten_gyldig_dato_hoppes_over(self, tmp_path):
        """Ville feilet hvis en fil med et annet navn, en ugyldig dato eller
        en mappe med navnet ble tatt for lista."""
        mappe = tmp_path / "boerslista"
        gyldig = _fil(mappe, "2026-10-22")
        _fil(mappe, "2026-13-40")
        (mappe / "symbolliste-OL-siste.json").write_text("[]", encoding="utf-8")
        (mappe / "symbolliste-OL-2027-01-01.json.tmp").write_text("[]", encoding="utf-8")
        (mappe / "symbolliste-OL-2027-02-01.json").mkdir()
        assert boerslista.listefil((mappe,)) == gyldig

    def test_ingen_fil_gir_none(self, tmp_path):
        assert boerslista.listefil((tmp_path / "finnes-ikke", tmp_path / "heller-ikke")) is None

    def test_mappene_er_under_data(self, tmp_path):
        """Ville feilet hvis mappene ikke fulgte lagring_fil.DATA_KATALOG,
        som testene peker mot tmp_path, så en test kunne lese data/."""
        assert boerslista.mappene(tmp_path) == (tmp_path / "boerslista", tmp_path / "proever")
        assert boerslista.mappene() == (lagring_fil.DATA_KATALOG / "boerslista", lagring_fil.DATA_KATALOG / "proever")

    def test_datoen_foelger_den_nyeste_fila(self):
        data = lagring_fil.DATA_KATALOG
        assert boerslista.boerslista_dato() is None
        _fil(data / "proever", "2026-10-22")
        assert boerslista.boerslista_dato() == date(2026, 10, 22)
        _fil(data / "boerslista", "2026-12-14")
        assert boerslista.boerslista_dato() == date(2026, 12, 14)

    def test_hjelpen_med_og_uten_lista(self):
        """AK6: ville feilet hvis hjelpen viste en dato uten en lagret liste,
        eller ikke fulgte den nyeste."""
        assert ht.hjelpetekster()["boerslista"].tekst == IKKE_HENTET
        assert boerslista.IKKE_HENTET == IKKE_HENTET
        _fil(lagring_fil.DATA_KATALOG / "boerslista", "2026-12-14")
        assert ht.hjelpetekster()["boerslista"].tekst == (
            "Lista over Oslo Børs er fra 14.12.2026. Nye aksjer kommer med når lista leses på nytt."
        )

    def test_les_boerslista_leser_den_nyeste(self, capsys):
        """Ville feilet hvis --les-boerslista leste en fast fil, og ikke den
        nyeste."""
        data = lagring_fil.DATA_KATALOG
        _fil(data / "proever", "2026-10-22", [{"Code": "GML", "Name": "Gammel ASA", "Type": "Common Stock"}])
        _fil(data / "boerslista", "2026-12-14")
        fp.main(["--les-boerslista"])
        assert _kodene(lagring_sqlite.BASE_STI) == ["NYA", "NYB"]
        assert "0 kall brukt" in capsys.readouterr().out

    def test_les_boerslista_uten_fil(self, capsys):
        """Ville feilet hvis --les-boerslista uten en lagret liste gjorde
        noe annet enn å stoppe med kode 1 og 0 kall."""
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--les-boerslista"])
        assert slutt.value.code == 1
        assert "0 kall brukt" in capsys.readouterr().out
        assert not lagring_sqlite.BASE_STI.exists()

    def test_maalingen_uten_lista_venter(self, capsys, monkeypatch):
        """Ville feilet hvis --maal-omsetning uten en lagret liste krasjet
        eller brukte et kall, i stedet for å vente med kode 1."""
        from test_omsetning import ONSDAG, Kvote, _fyll

        _fyll(date(2026, 10, 28))
        kvote = Kvote(brukt=0)
        monkeypatch.setattr(fp, "hent_ett_symbol", kvote.hent)
        monkeypatch.setattr(fp, "hent_kvote", kvote.les)
        monkeypatch.setattr(fp, "hent_api_nokkel", lambda: "HEMMELIG")
        monkeypatch.setattr(fp, "naa", lambda: ONSDAG)
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--maal-omsetning"])
        assert slutt.value.code == 1
        assert kvote.kall == []
        assert "0 kall brukt" in capsys.readouterr().out
