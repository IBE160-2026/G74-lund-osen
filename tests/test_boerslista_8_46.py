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
# Gjennomgangen av 8.46, T5: den andre setningen i hjelpen med datoen (8.38),
# alene når tabellen har rader uten en lagret liste.
NYE_AKSJER = "Nye aksjer kommer med når lista leses på nytt."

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
        """Gjennomgangen av 8.46, T14 (TH4): den nyeste etter navnet lages
        først, så en som valgte etter når fila ble skrevet (mtime), feiler."""
        ny, gammel = tmp_path / "boerslista", tmp_path / "proever"
        nyeste = _fil(ny, "2026-12-14")
        _fil(gammel, "2026-10-22")
        _fil(ny, "2026-11-01")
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
        """Gjennomgangen av 8.46, T14 (TH4): fila i boerslista/ lages først,
        så verken mtime eller rekkefølgen den ble laget i, avgjør."""
        ny, gammel = tmp_path / "boerslista", tmp_path / "proever"
        foerst = _fil(ny, "2026-12-14")
        _fil(gammel, "2026-12-14")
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

    def test_en_nyere_fil_uten_aksjer_skygger_ikke(self, tmp_path):
        """Gjennomgangen av 8.46, T7 (BL6): ville feilet hvis en nyere fil uten
        en eneste «Common Stock», en som ikke kan leses, eller en med dato fram
        i tid uten aksjer, ble valgt foran den nyeste gyldige. Den nyeste
        etter navnet lages først, så rekkefølgen filene lages i, ikke avgjør."""
        ny, gammel = tmp_path / "boerslista", tmp_path / "proever"
        _fil(ny, "2027-01-01", [])
        (ny / "symbolliste-OL-2026-12-01.json").write_bytes(b"<html>")
        _fil(ny, "2026-11-15", [{"Code": "FOND", "Name": "Et fond", "Type": "FUND"}])
        gyldig = _fil(gammel, "2026-11-01")
        _fil(ny, "2026-10-22")
        assert boerslista.listefil((ny, gammel)) == gyldig

    def test_datoen_i_hjelpen_er_den_nyeste_gyldige(self):
        """Gjennomgangen av 8.46, T7: ville feilet hvis hjelpen viste datoen
        til en nyere fil uten aksjer, eller teksten for en tom liste når en
        gyldig liste er lagret."""
        data = lagring_fil.DATA_KATALOG
        _fil(data / "db" / "boerslista", "2027-01-01", [])
        assert boerslista.boerslista_dato() is None
        assert ht.hjelpetekster()["boerslista"].tekst == IKKE_HENTET
        _fil(data / "proever", "2026-10-22")
        assert boerslista.boerslista_dato() == date(2026, 10, 22)
        assert "22.10.2026" in ht.hjelpetekster()["boerslista"].tekst

    def test_ingen_fil_gir_none(self, tmp_path):
        assert boerslista.listefil((tmp_path / "finnes-ikke", tmp_path / "heller-ikke")) is None

    def test_mappene_er_under_data(self, tmp_path):
        """Ville feilet hvis mappene ikke fulgte lagring_fil.DATA_KATALOG,
        som testene peker mot tmp_path, så en test kunne lese data/."""
        assert boerslista.mappene(tmp_path) == (tmp_path / "db" / "boerslista", tmp_path / "proever")
        assert boerslista.mappene() == (
            lagring_fil.DATA_KATALOG / "db" / "boerslista",
            lagring_fil.DATA_KATALOG / "proever",
        )

    def test_datoen_foelger_den_nyeste_fila(self):
        data = lagring_fil.DATA_KATALOG
        assert boerslista.boerslista_dato() is None
        _fil(data / "proever", "2026-10-22")
        assert boerslista.boerslista_dato() == date(2026, 10, 22)
        _fil(data / "db" / "boerslista", "2026-12-14")
        assert boerslista.boerslista_dato() == date(2026, 12, 14)

    def test_hjelpen_med_og_uten_lista(self):
        """AK6: ville feilet hvis hjelpen viste en dato uten en lagret liste,
        eller ikke fulgte den nyeste."""
        assert ht.hjelpetekster()["boerslista"].tekst == IKKE_HENTET
        assert boerslista.IKKE_HENTET == IKKE_HENTET
        _fil(lagring_fil.DATA_KATALOG / "db" / "boerslista", "2026-12-14")
        assert ht.hjelpetekster()["boerslista"].tekst == (
            "Lista over Oslo Børs er fra 14.12.2026. Nye aksjer kommer med når lista leses på nytt."
        )

    def test_hjelpen_uten_fil_med_rader_i_tabellen(self):
        """Gjennomgangen av 8.46, T5: ville feilet hvis hjelpetekster med
        boerslista_tom=False ga teksten for en tom liste, eller en dato, uten
        en lagret liste. Med en lagret liste står datoen uansett."""
        assert ht.hjelpetekster(boerslista_tom=False)["boerslista"].tekst == NYE_AKSJER
        assert ht.hjelpetekster(boerslista_tom=True)["boerslista"].tekst == IKKE_HENTET
        _fil(lagring_fil.DATA_KATALOG / "db" / "boerslista", "2026-12-14")
        for tom in (False, True):
            assert ht.hjelpetekster(boerslista_tom=tom)["boerslista"].tekst == (
                f"Lista over Oslo Børs er fra 14.12.2026. {NYE_AKSJER}"
            )

    def test_les_boerslista_leser_den_nyeste(self, capsys):
        """Ville feilet hvis --les-boerslista leste en fast fil, og ikke den
        nyeste."""
        data = lagring_fil.DATA_KATALOG
        _fil(data / "proever", "2026-10-22", [{"Code": "GML", "Name": "Gammel ASA", "Type": "Common Stock"}])
        _fil(data / "db" / "boerslista", "2026-12-14")
        fp.main(["--les-boerslista"])
        assert _kodene(lagring_sqlite.BASE_STI) == ["NYA", "NYB"]
        assert "0 kall brukt" in capsys.readouterr().out

    def test_les_boerslista_uten_fil(self, capsys):
        """Ville feilet hvis --les-boerslista uten en lagret liste gjorde
        noe annet enn å stoppe med kode 1 og 0 kall. Gjennomgangen av 8.46,
        T14 (TH6): teksten for en liste som ikke er lagret, ikke bare
        «0 kall brukt», som også står når fila ikke finnes."""
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--les-boerslista"])
        assert slutt.value.code == 1
        ut = capsys.readouterr().out
        assert "Lista over aksjene på Oslo Børs er ikke lagret ennå." in ut and "0 kall brukt" in ut
        assert not lagring_sqlite.BASE_STI.exists()

    def test_utskriften_nevner_ingen_story(self, capsys):
        """Gjennomgangen av 8.46, T11 (BL9): ville feilet med «(story 8.46)» i
        utskriften fra --les-boerslista, som brukeren ser. Ingen annen
        utskrift nevner en story."""
        with pytest.raises(SystemExit):
            fp.main(["--les-boerslista"])
        ut = capsys.readouterr().out
        assert "Lista over aksjene på Oslo Børs er ikke lagret ennå." in ut
        assert "story" not in ut.lower()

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
        # Gjennomgangen av 8.46, T14 (TH6): grunnen, ikke bare «0 kall brukt»,
        # som står i alle meldingene der målingen venter.
        ut = capsys.readouterr().out
        assert "Lista over aksjene på Oslo Børs er ikke lagret ennå." in ut and "så målingen venter" in ut

    def test_maalingen_bruker_tabellen_uten_fil(self, capsys, monkeypatch):
        """Gjennomgangen av 8.46, T6 (ECH2): ville feilet hvis målingen ventet
        når tabellen boersliste har rader, men ingen fil er lagret (fila er
        slettet, eller basen er kopiert uten data/db/boerslista/). Hentingen
        henter ikke lista da, fordi tabellen ikke er tom, så målingen ville
        ventet for alltid."""
        from test_omsetning import ONSDAG, Kvote, _fyll

        _fyll(date(2026, 10, 28))
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                tilkobling.executemany(
                    "INSERT INTO boersliste (kode, navn) VALUES (?, ?)", [("NYA", "Ny Aksje ASA"), ("NYB", "Ny B ASA")]
                )
        finally:
            tilkobling.close()
        kvote = Kvote(brukt=18)
        monkeypatch.setattr(fp, "hent_ett_symbol", kvote.hent)
        monkeypatch.setattr(fp, "hent_kvote", kvote.les)
        monkeypatch.setattr(fp, "hent_api_nokkel", lambda: "HEMMELIG")
        monkeypatch.setattr(fp, "naa", lambda: ONSDAG)
        assert boerslista.listefil() is None
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--maal-omsetning"])
        assert slutt.value.code == 0, capsys.readouterr().out
        assert kvote.kall == ["NYA.OL", "NYB.OL"]


# --- AK1-AK4: hentingen henter lista når tabellen er tom ---------------------


class FalskListe:
    """exchange-symbol-list/OL uten nett: svaret som bytene EODHD ga, eller
    en feil. Kallene telles med nøkkelen."""

    def __init__(self, svar: bytes | None = None, feil: Exception | None = None):
        self.svar = json.dumps(RADENE).encode("utf-8") if svar is None else svar
        self.feil = feil
        self.kall: list[str] = []

    def __call__(self, nokkel: str) -> bytes:
        self.kall.append(nokkel)
        if self.feil is not None:
            raise self.feil
        return self.svar


@pytest.fixture
def hent(tmp_path):
    """raa/ og db/ under tmp_path/data, som i test_fetch_prices, og mappene
    for lista under samme data/."""
    from test_fetch_prices import OEYEBLIKK_22_09, kjoer_23, kjoer_23_kode

    raa, base = tmp_path / "data" / "raa", tmp_path / "data" / "db" / "ose.db"
    mapper = boerslista.mappene(tmp_path / "data")

    def kjoer(liste=None, kode=False, **kw):
        kw.setdefault("listemapper", mapper)
        if liste is not None:
            kw["hent_liste"] = liste
        if kode:
            return kjoer_23_kode(raa, base, OEYEBLIKK_22_09, **kw)
        return kjoer_23(raa, base, OEYEBLIKK_22_09, **kw)

    kjoer.raa, kjoer.base, kjoer.mapper = raa, base, mapper
    return kjoer


class TestHentingen:
    def test_tom_tabell_gir_ett_kall_og_lista_lagres_uroert(self, hent):
        """AK1 og AK3: ville feilet hvis lista ikke ble hentet når tabellen er
        tom, ble lagret omskrevet, eller ikke ble lest inn."""
        from test_fetch_prices import KALL, NOEKKEL

        liste = FalskListe()
        fil, kall, ut = hent(liste)
        assert fil == hent.raa / "kurser-raa-2026-09-22.json" and len(kall) == KALL
        assert liste.kall == [NOEKKEL]
        lagret = hent.mapper[0] / "symbolliste-OL-2026-09-22.json"
        assert lagret.read_bytes() == liste.svar
        assert _kodene(hent.base) == ["NYA", "NYB"]
        assert "Lista over Oslo Børs er hentet med 1 kall" in ut
        assert NOEKKEL not in ut

    def test_antallet_staar_i_linja_om_hentingen(self, hent, monkeypatch):
        """Gjennomgangen av 8.46, T9 (BL7, ECH6): ville feilet hvis antallet
        aksjer i svaret ikke sto i linja om hentingen, så et avkortet svar
        ikke syntes i loggen når innlesingen feiler. Her feiler innlesingen."""
        import sqlite3

        import valg

        def feiler(*_):
            raise sqlite3.OperationalError("i testen")

        monkeypatch.setattr(valg, "les_boerslista", feiler)
        liste = FalskListe()
        _, _, ut = hent(liste)
        assert len(liste.kall) == 1 and _kodene(hent.base) == []
        assert (
            "Lista over Oslo Børs er hentet med 1 kall og lagret i boerslista/symbolliste-OL-2026-09-22.json, "
            "med 2 aksjer." in ut
        )

    def test_tabellen_har_rader_gir_ingen_kall(self, hent):
        """AK1: ville feilet hvis lista ble hentet igjen, eller hentingen sa
        noe om lista, når tabellen har rader."""
        hent(FalskListe())
        igjen = FalskListe()
        _, kall, ut = hent(igjen)
        assert igjen.kall == [] and kall == []
        assert "Lista over Oslo Børs" not in ut

    def test_en_lagret_liste_leses_inn_uten_kall(self, hent):
        """AK1 og AK5: ville feilet hvis en lagret liste ga et kall, også den
        gamle i data/proever/."""
        _fil(hent.mapper[1], "2026-09-20")
        liste = FalskListe()
        _, _, ut = hent(liste)
        assert liste.kall == []
        assert _kodene(hent.base) == ["NYA", "NYB"]
        assert "symbolliste-OL-2026-09-20.json" in ut and "0 kall brukt" in ut
        assert not hent.mapper[0].exists()

    def test_aldri_bonuskvoten(self, hent):
        """AK2: ville feilet hvis lista ble hentet med kall nummer 21, fra
        bonuskvoten. Fra story 2.28 bruker hentingen selv den heller ikke."""
        from test_fetch_prices import KALL, kvote

        # Rettet 2026-12-22 (story 2.28, gruppens svar 20.12 kl. 21:29 og 23:00):
        # her hentet hentingen selv med KALL kall fra bonuskvoten. Hentingen
        # bruker den aldri, saa den stopper med 0 kall og kode 1. Basen lages
        # og migreres foerst, som webserveren gjoer, saa lista proeves.
        hent.base.parent.mkdir(parents=True)
        aapne_base(hent.base).close()
        liste = FalskListe()
        kode, kall, ut = hent(liste, kode=True, les_kvote=kvote(brukt=20, bonus=463))
        assert kode == 1 and kall == [] and KALL == 16
        assert liste.kall == []
        assert _kodene(hent.base) == [] and not hent.mapper[0].exists()
        assert "bonuskvoten" in ut.split("Lista over Oslo Børs", 1)[1]

    def test_kvoten_kan_ikke_leses(self, hent):
        """AK2: ville feilet hvis lista ble hentet uten at kvoten var lest.
        Rettet 2026-12-23 (story 2.28, ECH2 i gjennomgangen, gruppens svar
        kl. 13:20 og 13:35): hentingen stopper med 0 kall og kode 1, og lista
        hentes heller ikke. Var «Hentingen henter likevel, som før»."""
        import requests

        def feiler(_noekkel):
            raise requests.ConnectionError("ConnectionError")

        liste = FalskListe()
        kode, kall, ut = hent(liste, kode=True, les_kvote=feiler)
        assert kode == 1 and kall == []
        assert liste.kall == [] and _kodene(hent.base) == []
        assert "0 kall brukt" in ut

    def test_et_kall_som_feiler_endrer_ikke_hentingen(self, hent):
        """AK4: ville feilet hvis en feil i kallet stoppet hentingen, endret
        det den gir tilbake, lagret noe eller viste nøkkelen."""
        import requests

        from test_fetch_prices import KALL, NOEKKEL, antall_rader

        liste = FalskListe(
            feil=requests.ConnectionError(f"https://eodhd.com/api/exchange-symbol-list/OL?api_token={NOEKKEL}")
        )
        fil, kall, ut = hent(liste)
        assert fil == hent.raa / "kurser-raa-2026-09-22.json" and len(kall) == KALL
        assert antall_rader(hent.base, "vurdering") == 15
        assert liste.kall == [NOEKKEL]
        assert _kodene(hent.base) == [] and not hent.mapper[0].exists()
        assert NOEKKEL not in ut and "1 kall brukt" in ut

    def test_lista_hentes_ogsaa_naar_hentingen_gir_en_kode(self, hent):
        """AK4: ville feilet hvis en aksje som feilet, stoppet lista, eller
        lista endret koden hentingen gir."""
        from test_fetch_prices import serie_til

        def en_feiler(ticker, *_):
            if ticker == "EQNR.OL":
                raise RuntimeError("feil")
            return serie_til(date(2026, 9, 22))

        liste = FalskListe()
        kode, _, _ = hent(liste, kode=True, hent=en_feiler)
        assert kode == 1
        assert len(liste.kall) == 1 and _kodene(hent.base) == ["NYA", "NYB"]

    @pytest.mark.parametrize(
        "svar",
        [
            b'{"error": "ikke en liste"}',
            json.dumps([{"Code": "FOND", "Name": "Et fond", "Type": "FUND"}]).encode(),
            b"<html>",
        ],
    )
    def test_et_svar_uten_aksjer_lagres_ikke(self, hent, svar):
        """AK3: ville feilet hvis et svar uten en eneste «Common Stock» ble
        lagret, så neste henting leste det inn i stedet for å hente lista."""
        liste = FalskListe(svar=svar)
        _, _, ut = hent(liste)
        assert len(liste.kall) == 1
        assert not hent.mapper[0].exists() and _kodene(hent.base) == []
        assert "ikke lagret" in ut

    def test_en_fil_skrives_aldri_over(self, hent):
        """AK3 (AD-6): ville feilet hvis en fil med samme navn ble skrevet
        over, eller et kall ble brukt på et svar som ikke kunne lagres. Fila
        er tom, så den leses ikke inn."""
        hent.mapper[0].mkdir(parents=True)
        fil = hent.mapper[0] / "symbolliste-OL-2026-09-22.json"
        fil.write_bytes(b"[]")
        liste = FalskListe()
        _, _, ut = hent(liste)
        assert fil.read_bytes() == b"[]" and liste.kall == []
        assert "0 kall brukt" in ut.split("Lista over Oslo Børs", 1)[1]

    def test_dagens_fil_uten_aksjer_gir_en_melding(self, hent):
        """Gjennomgangen av 8.46, T8 (BL4): ville feilet hvis utskriften først
        sa at lista hentes på nytt, og rett etter at den ikke hentes, fordi
        dagens fil finnes og ikke skrives over."""
        hent.mapper[0].mkdir(parents=True)
        (hent.mapper[0] / "symbolliste-OL-2026-09-22.json").write_bytes(b"[]")
        liste = FalskListe()
        _, _, ut = hent(liste)
        assert liste.kall == []
        assert "hentes på nytt" not in ut
        assert ut.count("Lista over Oslo Børs") == 1 and "skrives ikke over (AD-6)" in ut

    def test_en_lagret_liste_uten_aksjer_hentes_paa_nytt(self, hent):
        """Ville feilet hvis en lagret liste uten aksjer låste lista, så den
        aldri ble hentet."""
        _fil(hent.mapper[1], "2026-09-20", [])
        liste = FalskListe()
        hent(liste)
        assert len(liste.kall) == 1
        assert (hent.mapper[0] / "symbolliste-OL-2026-09-22.json").read_bytes() == liste.svar
        assert _kodene(hent.base) == ["NYA", "NYB"]

    def test_ctrl_c_gir_ingen_kall_for_lista(self, hent):
        """Gjennomgangen av 8.46, T4 (BL5, ECH7): ville feilet hvis lista ble
        hentet etter at brukeren stoppet hentingen med Ctrl+C. Basen finnes
        og tabellen er tom, så uten avbruddet ville lista blitt hentet."""
        hent.base.parent.mkdir(parents=True)
        aapne_base(hent.base).close()

        def avbryt(*_):
            raise KeyboardInterrupt

        liste = FalskListe()
        with pytest.raises(KeyboardInterrupt):
            hent(liste, hent=avbryt)
        assert liste.kall == []
        assert _kodene(hent.base) == [] and not hent.mapper[0].exists()

    def test_uten_nettfunksjonen_skjer_ingenting(self, hent):
        """Ville feilet hvis kjoer hentet lista uten at den fikk
        nettfunksjonen, som testene fra før ikke gir."""
        _, _, ut = hent()
        assert "Lista over Oslo Børs" not in ut and _kodene(hent.base) == []

    def test_main_gir_nettfunksjonen_og_mappene(self, monkeypatch):
        """Ville feilet hvis main ikke ga kjoer den ekte nettfunksjonen og
        mappene under lagring_fil.DATA_KATALOG."""
        from test_fetch_prices import OEYEBLIKK_22_09

        sett = {}
        monkeypatch.setattr(fp, "kjoer", lambda *a, **kw: sett.update(kw))
        monkeypatch.setattr(fp, "naa", lambda: OEYEBLIKK_22_09)
        fp.main([])
        assert sett["hent_liste"] is fp.hent_boerslista
        assert sett["listemapper"] == boerslista.mappene(lagring_fil.DATA_KATALOG)


class TestMappaFoerKallet:
    """Gjennomgangen av 8.46, T1 (ECH1, BL1, ECH5): mappa lages og fila åpnes
    med x før /api/user og kallet, så en mappe som ikke kan skrives, og to
    hentinger samtidig, gir 0 kall. Testbasen og mappene er under tmp_path."""

    def _base(self, tmp_path):
        base = tmp_path / "data" / "db" / "ose.db"
        base.parent.mkdir(parents=True)
        aapne_base(base).close()
        return base

    def _hent(self, base, mapper, api_nokkel, liste, kvoter):
        from test_fetch_prices import OEYEBLIKK_22_09, nok_kvote

        linjer = []

        def les(noekkel):
            kvoter.append(noekkel)
            return nok_kvote(noekkel)

        fp.hent_boerslista_om_den_mangler(base, mapper, api_nokkel, liste, les, lambda: OEYEBLIKK_22_09, linjer.append)
        return "\n".join(linjer)

    def test_en_mappe_som_ikke_kan_skrives_gir_0_kall(self, tmp_path):
        """Ville feilet hvis kallet ble gjort før mappa ble laget: en mappe
        som ikke kan skrives, ga 1 kall i hver henting uten å lagre noe (før
        valg (b) 14.12 var det data/boerslista/ i Docker, TestDocker). Her er
        mappa en fil, så mkdir feiler på alle systemer."""
        from test_fetch_prices import NOEKKEL

        base = self._base(tmp_path)
        mapper = boerslista.mappene(tmp_path / "data")
        mapper[0].write_bytes(b"")
        liste, kvoter = FalskListe(), []
        ut = self._hent(base, mapper, NOEKKEL, liste, kvoter)
        assert liste.kall == [] and kvoter == []
        assert "0 kall brukt" in ut and "1 kall" not in ut
        assert mapper[0].read_bytes() == b"" and _kodene(base) == []

    def test_to_hentinger_samtidig_gir_ett_kall(self, tmp_path):
        """Ville feilet hvis fila ble åpnet etter kallet, eller med w i stedet
        for x: en annen henting som åpnet den samme fila i mellomtiden, ga to
        kall. Her lager «den andre» fila mens nøkkelen leses, etter at denne
        har sett at fila ikke finnes, og fila skal stå urørt."""
        from test_fetch_prices import NOEKKEL

        base = self._base(tmp_path)
        mapper = boerslista.mappene(tmp_path / "data")
        ny = mapper[0] / "symbolliste-OL-2026-09-22.json"

        def noekkel():
            mapper[0].mkdir(parents=True, exist_ok=True)
            ny.write_bytes(b"den andre")
            return NOEKKEL

        liste, kvoter = FalskListe(), []
        ut = self._hent(base, mapper, noekkel, liste, kvoter)
        assert liste.kall == [] and kvoter == []
        assert ny.read_bytes() == b"den andre"
        assert "0 kall brukt" in ut and "1 kall" not in ut


class TestDocker:
    """Gjennomgangen av 8.46, T1 (høy), gruppens svar 14.12 kl. 10:50, valg
    (b): lista lagres under data/db/, som er volumet ose-db i Docker. I
    compose.yaml har hent skrivebeskyttet rotfilsystem, og bare volumene
    /app/data/db og /app/data/raa kan skrives. Testen etterligner det under
    tmp_path: mkdir og open for skriving utenfor data/db/ og data/raa/ gir
    OSError (EROFS), som i containeren. Lesing er tillatt overalt."""

    @pytest.fixture
    def som_i_docker(self, hent, monkeypatch):
        import builtins
        import errno
        import pathlib

        skrivbare = (hent.base.parent.resolve(), hent.raa.resolve())

        def skrivbar(sti) -> bool:
            sti = pathlib.Path(sti).resolve()
            return any(sti == mappe or mappe in sti.parents for mappe in skrivbare)

        def nekt(sti):
            raise OSError(errno.EROFS, "Read-only file system", str(sti))

        ekte_mkdir, ekte_open = pathlib.Path.mkdir, builtins.open

        def mkdir(self, *args, **kwargs):
            if not skrivbar(self):
                nekt(self)
            return ekte_mkdir(self, *args, **kwargs)

        def aapne(fil, modus="r", *args, **kwargs):
            if isinstance(fil, (str, pathlib.PurePath)) and any(t in modus for t in "wxa+") and not skrivbar(fil):
                nekt(fil)
            return ekte_open(fil, modus, *args, **kwargs)

        # Mappene finnes før hentingen, som volumene i containeren.
        hent.raa.mkdir(parents=True, exist_ok=True)
        hent.base.parent.mkdir(parents=True, exist_ok=True)
        monkeypatch.setattr(pathlib.Path, "mkdir", mkdir)
        monkeypatch.setattr(builtins, "open", aapne)
        return skrivbar

    def test_lista_lagres_og_bruker_1_kall(self, hent, som_i_docker):
        """Ville feilet med lista under data/boerslista/, utenfor volumene:
        da kunne mappa ikke lages, hentingen brukte 0 kall, og «Den hentes ved
        neste henting og bruker 1 kall.» ble aldri sant i Docker."""
        from test_fetch_prices import NOEKKEL

        # Vakten: utenfor volumene kan ingenting lages.
        with pytest.raises(OSError):
            (hent.base.parent.parent / "boerslista").mkdir()
        liste = FalskListe()
        _, _, ut = hent(liste)
        assert liste.kall == [NOEKKEL]
        lagret = hent.mapper[0] / "symbolliste-OL-2026-09-22.json"
        assert som_i_docker(lagret)
        assert lagret.read_bytes() == liste.svar
        assert _kodene(hent.base) == ["NYA", "NYB"]
        assert "Lista over Oslo Børs er hentet med 1 kall" in ut and "0 kall brukt" not in ut

    def test_mappa_er_i_volumet_med_basen(self, tmp_path):
        """Ville feilet hvis lista ble lagret utenfor data/db/, som er
        volumet ose-db i hent i compose.yaml, der basen også ligger."""
        from test_docker import _tjenester

        data = tmp_path / "data"
        assert boerslista.mappene(data)[0] == data / "db" / "boerslista"
        assert "- ose-db:/app/data/db" in [linje.strip() for linje in _tjenester()["hent"]["volumes"]]


class TestKvotenForLista:
    """Gjennomgangen av 8.46, T14 (TH5): AK2 med en testbase og mapper under
    tmp_path, og hent_boerslista_om_den_mangler kalt direkte."""

    def _hent(self, tmp_path, les_kvote, klokke):
        from test_fetch_prices import NOEKKEL

        base = tmp_path / "data" / "db" / "ose.db"
        base.parent.mkdir(parents=True)
        aapne_base(base).close()
        mapper = boerslista.mappene(tmp_path / "data")
        liste, linjer = FalskListe(), []
        fp.hent_boerslista_om_den_mangler(base, mapper, NOEKKEL, liste, les_kvote, lambda: klokke, linjer.append)
        return liste, mapper, "\n".join(linjer)

    def test_dagen_er_dagen_i_gmt(self, tmp_path):
        """Ville feilet hvis kvoten ble lest med datoen i Oslo (regel 15,
        presisert 04.10): kl. 01:30 i Oslo 23.09 om sommeren er det 22.09 i
        GMT, og de 20 kallene fra 22.09 teller fortsatt."""
        from datetime import datetime, timezone

        from test_fetch_prices import kvote

        klokka = datetime(2026, 9, 22, 23, 30, tzinfo=timezone.utc)
        liste, mapper, ut = self._hent(tmp_path, kvote(brukt=20, dato="2026-09-22", bonus=463), klokka)
        assert liste.kall == [] and not mapper[0].exists()
        assert "0 kall igjen av dagens" in ut

    @pytest.mark.parametrize("kode", [401, 403])
    def test_en_noekkel_eodhd_avviser_gir_0_kall(self, tmp_path, kode):
        """AK2: ville feilet hvis lista ble hentet når /api/user avviste
        nøkkelen."""
        import requests

        from test_fetch_prices import OEYEBLIKK_22_09

        def avviser(_noekkel):
            raise requests.HTTPError(f"HTTP {kode} (/api/user)")

        liste, mapper, ut = self._hent(tmp_path, avviser, OEYEBLIKK_22_09)
        assert liste.kall == [] and not mapper[0].exists()
        assert "EODHD avviste nøkkelen" in ut and "0 kall brukt" in ut

    @pytest.mark.parametrize("svar", [[], {"apiRequests": "20", "dailyRateLimit": 20, "extraLimit": 0}])
    def test_en_kvote_som_ikke_kan_leses_gir_0_kall(self, tmp_path, svar):
        """AK2: ville feilet hvis lista ble hentet når svaret fra /api/user
        ikke kunne leses (UlesbarKvote)."""
        from test_fetch_prices import OEYEBLIKK_22_09

        liste, mapper, ut = self._hent(tmp_path, lambda _noekkel: svar, OEYEBLIKK_22_09)
        assert liste.kall == [] and not mapper[0].exists()
        assert "UlesbarKvote" in ut and "0 kall brukt" in ut

    def test_en_base_uten_tabellen_er_ikke_tom(self):
        """Ville feilet hvis boerslista_er_tom ga True når tabellen ikke kan
        leses, så sidene sa at lista mangler, og hentingen brukte et kall,
        uten at det var sikkert."""
        import sqlite3

        import valg

        tilkobling = sqlite3.connect(":memory:")
        try:
            assert valg.boerslista_er_tom(tilkobling) is False
            tilkobling.execute("CREATE TABLE boersliste (kode TEXT, navn TEXT)")
            assert valg.boerslista_er_tom(tilkobling) is True
        finally:
            tilkobling.close()
        assert valg.boerslista_er_tom(None) is False


class TestBasenEnVersjonBak:
    @pytest.mark.parametrize("med_fil", [False, True])
    def test_lista_venter_til_basen_er_migrert(self, tmp_path, med_fil):
        """Gjennomgangen av 8.46, T12 (ECH3): ville feilet hvis lista ble
        hentet eller lest inn, så basen ble migrert fra finally i kjoer, når
        basen ikke står på siste versjon, for eksempel når tidskontrollen sa
        nei før hentingen rørte basen. Som signalet i ettertid (bare_migrert)
        venter lista til hentingen eller webserveren har migrert basen. Med en
        lagret liste ville den blitt lest inn uten kall, ellers hentet."""
        from test_fetch_prices import NOEKKEL, OEYEBLIKK_22_09, SISTE, base_paa_versjon, nok_kvote, sha

        base = tmp_path / "data" / "db" / "ose.db"
        base_paa_versjon(tmp_path, base, SISTE - 1)
        foer = sha(base)
        mapper = boerslista.mappene(tmp_path / "data")
        if med_fil:
            _fil(mapper[1], "2026-09-20")
        liste, linjer = FalskListe(), []
        fp.hent_boerslista_om_den_mangler(
            base, mapper, NOEKKEL, liste, nok_kvote, lambda: OEYEBLIKK_22_09, linjer.append
        )
        assert liste.kall == [] and linjer == []
        assert sha(base) == foer and not mapper[0].exists()


class TestHentBoerslista:
    """Nettfunksjonen, med requests.get byttet ut (AD-8)."""

    def test_gir_bytene_urort_og_sender_noekkelen_som_parameter(self, monkeypatch):
        import requests

        from test_fetch_prices import NOEKKEL

        sett = {}
        innhold = json.dumps(RADENE, ensure_ascii=False).encode("utf-8")

        def get(url, params, timeout):
            sett.update(url=url, params=params)
            svar = requests.Response()
            svar.status_code = 200
            svar._content = innhold
            return svar

        monkeypatch.setattr(fp.requests, "get", get)
        assert fp.hent_boerslista(NOEKKEL) == innhold
        assert sett["url"] == "https://eodhd.com/api/exchange-symbol-list/OL"
        assert sett["params"]["api_token"] == NOEKKEL and sett["params"]["fmt"] == "json"

    def test_http_feil_uten_adresse(self, monkeypatch):
        import requests

        from test_fetch_prices import NOEKKEL, falsk_respons

        def get(url, params, timeout):
            return falsk_respons(401, "exchange-symbol-list/OL", params["api_token"])

        monkeypatch.setattr(fp.requests, "get", get)
        with pytest.raises(requests.HTTPError) as feil:
            fp.hent_boerslista(NOEKKEL)
        assert NOEKKEL not in str(feil.value) and "401" in str(feil.value)


# --- AK6 og AK8: tekstene på «Følg en aksje» og i steg 3 ---------------------

ALT_FULGT = "Aksjer appen alt følger, står ikke i lista."


@pytest.fixture
def sidene(tmp_path, monkeypatch):
    """Den ekte versjonen fra en testbase under tmp_path, etter en henting
    uten lista, så boersliste er tom. sidene.fyll() legger inn aksjer, og
    lagrer lista de kommer fra under lagring_fil.DATA_KATALOG, som peker mot
    tmp_path/data (tests/conftest.py), slik hentingen gjør. Gjennomgangen av
    8.46, T2: hjelpen bak «?» følger fila. T5 (gruppens svar 14.12 kl.
    10:50): uten fila viser hjelpen den godkjente teksten for en tom liste
    bare når tabellen også er tom, så sidene.fyll(lagre=False) gir en tabell
    med rader uten en lagret liste."""
    from datetime import datetime

    import app as app_modul
    import ferdige_lister
    from test_fetch_prices import OEYEBLIKK_22_09, kjoer_23

    raa, base = tmp_path / "data" / "raa", tmp_path / "data" / "db" / "ose.db"
    kjoer_23(raa, base, OEYEBLIKK_22_09)
    monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
    monkeypatch.delenv(app_modul.I_DEMO, raising=False)
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 9, 23, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    klient = app_modul.app.test_client()

    # Gjennomgangen av 8.46, T3 (TH2): Alba Hav ASA kommer før B i A–Å og har
    # «b» inne i navnet og tickeren, så treffene fra starten først gir en
    # annen rekkefølge enn A–Å, «omsatt» og «bransje» alene.
    def fyll(
        koder=(
            ("VIKF", "Vikvåg Forbruk ASA"),
            ("BWLPG", "BW LPG Ltd"),
            ("BAKKA", "Bakkafrost"),
            ("NYB", "Ny B ASA"),
            ("ALBA", "Alba Hav ASA"),
        ),
        lagre=True,
    ):
        for kode, _ in koder:
            monkeypatch.setitem(ferdige_lister.BRANSJE, kode, "Kraft")
        tilkobling = aapne_base(base)
        try:
            with tilkobling:
                tilkobling.executemany("INSERT INTO boersliste (kode, navn) VALUES (?, ?)", koder)
        finally:
            tilkobling.close()
        if not lagre:
            return
        _fil(
            lagring_fil.DATA_KATALOG / "db" / "boerslista",
            "2026-09-22",
            [{"Code": kode, "Name": navn, "Type": "Common Stock"} for kode, navn in koder],
        )

    def side(adresse="/folg"):
        svar = klient.get(adresse)
        assert svar.status_code == 200, adresse
        return svar.get_data(as_text=True)

    klient.fyll, klient.side = fyll, side
    return klient


def _steg_3(side: str) -> str:
    """Det som sto i steg 3, står etter gruppens svar 14.12 kl. 15:10 under
    «Følg flere aksjer», ved «+ Følg en aksje»."""
    delen = side.split('id="din-egen-liste"', 1)[1]
    return delen.split('<div class="flere-handling">', 1)[1].split('<div class="bransjekort">', 1)[0]


class TestSidene:
    def test_folg_naar_lista_er_tom(self, sidene):
        """AK6: ville feilet hvis «Følg en aksje» med en tom boersliste sa
        «0 aksjer på Oslo Børs kan følges.», eller «Ingen aksjer passer med
        søket og filteret.» sto alene."""
        side = sidene.side()
        assert f'<p class="antall-folg boerslista-tom">{IKKE_HENTET} ' in side
        assert "kan følges." not in side.split('<p class="antall-folg', 1)[1].split("</p>", 1)[0]
        assert "aksjer på Oslo Børs kan følges." not in side
        if "Ingen aksjer passer med søket og filteret." in side:
            assert side.index(IKKE_HENTET) < side.index("Ingen aksjer passer med søket og filteret.")

    def test_folg_naar_lista_har_aksjer(self, sidene):
        """AK6: ville feilet hvis teksten sto når boersliste har rader."""
        sidene.fyll()
        side = sidene.side()
        assert IKKE_HENTET not in side
        assert '<span id="antall-alle">5</span> aksjer på Oslo Børs kan følges.' in side

    @pytest.mark.parametrize("fylt", [False, True])
    def test_hjelpen_foelger_tabellen_uten_en_lagret_liste(self, sidene, fylt):
        """Gjennomgangen av 8.46, T5 (gruppens svar 14.12 kl. 10:50): ville
        feilet hvis hjelpen bak «?» sa at lista ikke er hentet, mens tabellen
        har rader og siden viser aksjene, fordi ingen liste er lagret. Med en
        tom tabell står teksten både på siden og i hjelpen."""
        if fylt:
            sidene.fyll(lagre=False)
        assert boerslista.listefil() is None
        side = sidene.side()
        # Hjelpen står etter lista på siden, så alt fra den er etter teksten
        # over søket.
        hjelpen = side.split('id="hjelp-folg"', 1)[1]
        if fylt:
            assert IKKE_HENTET not in side
            assert NYE_AKSJER in hjelpen and "Lista over Oslo Børs er fra" not in hjelpen
            assert '<span id="antall-alle">5</span> aksjer på Oslo Børs kan følges.' in side
        else:
            assert IKKE_HENTET in hjelpen and NYE_AKSJER not in hjelpen
            assert f'<p class="antall-folg boerslista-tom">{IKKE_HENTET} ' in side

    def test_steg_3_naar_lista_er_tom(self, sidene):
        """AK6: ville feilet hvis steg 3 med tomme ferdige lister ikke sa at
        lista ikke er hentet, eller sa det når den har rader."""
        # Som i test_vis_meg_rundt_8_26.py: én aksje i Min liste først.
        sidene.post("/min-liste/merk", data={"symbol": "EQNR", "til": "merk", "tilbake": "/"})
        steg = _steg_3(sidene.side("/min-liste"))
        assert f'<p class="boerslista-tom">{IKKE_HENTET}</p>' in steg
        assert steg.index('<div class="flere-knapper">') < steg.index(IKKE_HENTET)
        sidene.fyll()
        assert IKKE_HENTET not in _steg_3(sidene.side("/min-liste"))

    @pytest.mark.parametrize("fylt", [False, True])
    def test_linja_om_aksjene_appen_foelger(self, sidene, fylt):
        """AK8: ville feilet hvis linja manglet, eller ikke sto mellom
        antallet og søket, med og uten aksjer i boersliste."""
        if fylt:
            sidene.fyll()
        side = sidene.side()
        linja = f'<p class="alt-fulgt">{ALT_FULGT}</p>'
        assert side.count(linja) == 1
        assert side.index('<p class="antall-folg') < side.index(linja) < side.index('id="filteret"')

    def test_linja_ikke_paa_siden_for_en_aksje(self, sidene):
        sidene.fyll()
        assert ALT_FULGT not in sidene.side("/folg?kode=BWLPG")


# --- AK7: treff fra starten først -------------------------------------------


def _foelgbare():
    from ferdige_lister import Foelgbar

    return [
        Foelgbar("VIKF", "Vikvåg Forbruk ASA", "Kraft", 90e6, date(2026, 9, 22), False),
        Foelgbar("NOB", "Norsk Bank ASA", "Kraft", 80e6, date(2026, 9, 22), False),
        Foelgbar("BWLPG", "BW LPG Ltd", "Kraft", 50e6, date(2026, 9, 22), False),
        Foelgbar("BAKKA", "Bakkafrost", "Kraft", 40e6, date(2026, 9, 22), False),
        Foelgbar("ANNEN", "Annen ASA", "Kraft", 30e6, date(2026, 9, 22), False),
        # Gjennomgangen av 8.46, T14 (TH3): før B i A–Å, med «b» inne i navnet,
        # så «navn» skiller treffene fra starten først fra A–Å alene.
        Foelgbar("ALBA", "Alba Hav ASA", "Kraft", 20e6, date(2026, 9, 22), False),
    ]


class TestSoeket:
    @pytest.mark.parametrize(
        "sortering, ventet",
        [
            ("omsatt", ["BWLPG", "BAKKA", "VIKF", "NOB", "ALBA"]),
            ("navn", ["BAKKA", "BWLPG", "ALBA", "NOB", "VIKF"]),
        ],
    )
    def test_filtrer_gir_treff_fra_starten_foerst(self, sortering, ventet):
        """AK7: ville feilet hvis «b» ga Vikvåg Forbruk foran aksjer der
        tickeren eller navnet begynner med b, eller hvis rekkefølgen innen
        hver gruppe ikke var sorteringen."""
        from ferdige_lister import filtrer, sorter

        rader = sorter(_foelgbare(), sortering)
        for tekst in ("b", "B", " b "):
            assert [a.kode for a in filtrer(rader, tekst, [], "")] == ventet, tekst

    def test_uten_soek_er_rekkefoelgen_som_foer(self):
        from ferdige_lister import filtrer, sorter

        rader = sorter(_foelgbare(), "omsatt")
        assert filtrer(rader, "", [], "") == rader

    def test_tickeren_eller_navnet_begynner_med_teksten(self):
        """AK7: ville feilet hvis bare tickeren eller bare navnet ble sjekket.
        TEL begynner med «te» i tickeren, Telenor i navnet, og Otello har det
        bare inne i begge."""
        from ferdige_lister import Foelgbar, filtrer, sorter

        dag = date(2026, 9, 22)
        rader = sorter(
            [
                Foelgbar("OTE", "Otello ASA", "Kraft", None, None, False),
                Foelgbar("HTE", "Telenor ASA", "Kraft", None, None, False),
                Foelgbar("TEL", "Hafslund Tele ASA", "Kraft", 1e6, dag, False),
            ],
            "navn",
        )
        assert [a.kode for a in filtrer(rader, "te", [], "")] == ["TEL", "HTE", "OTE"]

    def test_siden_uten_skript(self, sidene):
        """AK7: ville feilet hvis siden uten skript viste treffene i
        sorteringen alene. Gjennomgangen av 8.46, T3: i A–Å alene kommer
        ALBA først."""
        sidene.fyll()
        side = sidene.side("/folg?q=b&sorter=navn")
        lista = side.split('<tbody id="foelgbare">', 1)[1].split("</tbody>", 1)[0]
        import re

        synlige = [
            kode.upper()
            for kode, resten in re.findall(r'<tr class="foelgbar" data-kode="([^"]+)"([^>]*)>', lista)
            if " hidden" not in resten
        ]
        assert synlige == ["BAKKA", "BWLPG", "ALBA", "NYB", "VIKF"]

    @pytest.mark.skipif(__import__("shutil").which("node") is None, reason="trenger node")
    def test_skriptet_gir_samme_rekkefoelge(self, sidene):
        """AK7: ville feilet hvis hjelp.js mens man skriver ga en annen
        rekkefølge enn serveren, eller FOLGLISTA.foran ikke satte treffene
        fra starten først. Gjennomgangen av 8.46, T3: serveren gir BAKKA og
        BWLPG først i alle tre sorteringene, og ALBA først uten foran."""
        import html
        import re
        import shutil
        import subprocess
        from pathlib import Path

        skriptet = Path(__file__).resolve().parents[1] / "src" / "static" / "hjelp.js"
        sidene.fyll()
        for sortering in ("omsatt", "navn", "bransje"):
            side = sidene.side(f"/folg?q=b&sorter={sortering}")
            lista = side.split('<tbody id="foelgbare">', 1)[1].split("</tbody>", 1)[0]
            rader = [
                {k: html.unescape(v) for k, v in re.findall(r'data-([a-z]+)="([^"]*)"', rad)}
                for rad in re.findall(r'<tr class="foelgbar"([^>]*)>', lista)
            ]
            server = [
                kode
                for kode, resten in re.findall(r'<tr class="foelgbar" data-kode="([^"]+)"([^>]*)>', lista)
                if " hidden" not in resten
            ]
            uttrykk = (
                f"{json.dumps(rader)}.filter((r) => o.FOLGLISTA.passer(r, 'b', [], ''))"
                f".sort((a, b) => o.FOLGLISTA.foran(a, b, 'b') || o.FOLGLISTA.sammenlign(a, b, {json.dumps(sortering)}))"
                ".map((r) => r.kode)"
            )
            kode = f"const o = require({json.dumps(str(skriptet))}); console.log(JSON.stringify({uttrykk}));"
            svar = subprocess.run([shutil.which("node"), "-e", kode], capture_output=True, text=True, timeout=60)
            assert svar.returncode == 0, svar.stderr
            # data-kode står med små bokstaver i folg.html (a.kode|lower).
            assert server[:2] == ["bakka", "bwlpg"] and len(server) == 5, (sortering, server)
            assert json.loads(svar.stdout) == server, sortering

    def test_skriptet_bruker_ordenen_mens_man_skriver(self):
        """Ville feilet hvis oppdater() i hjelp.js sorterte uten treffene fra
        starten først."""
        from pathlib import Path

        kilde = (Path(__file__).resolve().parents[1] / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
        assert (
            "rader.sort((a, b) => FOLGLISTA.foran(a.dataset, b.dataset, felt.value) || "
            "FOLGLISTA.sammenlign(a.dataset, b.dataset, sortering));"
        ) in kilde
