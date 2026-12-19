"""Story 2.29: lista over Oslo Børs hentes på nytt - spec-2-29-hent-boerslista-paa-nytt.md,
gruppens svar 19.12 kl. 19:40 og 20:00.

Hver test har sin egen base og sine egne mapper under tmp_path (regel 22).
lagring_fil.DATA_KATALOG og lagring_sqlite.BASE_STI peker mot tmp_path i hver
test (tests/conftest.py), så ingen test leser eller skriver data/ eller
ose.db. Ingen test gjør nettkall (AD-8): lista, kursene og kvoten kommer fra
falske funksjoner som teller kallene.
"""

import json
from datetime import datetime, timezone
from types import SimpleNamespace

import pytest

import boerslista
import ferdige_lister
import fetch_prices as fp
import lagring_fil
import lagring_sqlite
from kursdata import AKSJEUNIVERS
from lagring_sqlite import aapne_base
from test_boerslista_8_46 import FalskListe, _fil, _kodene
from test_fetch_prices import NOEKKEL, kjoer_23, kjoer_23_kode, kvote

# Fredag 02.10.2026 kl. 22:00 i Oslo (børsdag), og lørdag 03.10 kl. 13:00.
FREDAG = datetime(2026, 10, 2, 20, 0, tzinfo=timezone.utc)
FREDAG_DAGTID = datetime(2026, 10, 2, 10, 0, tzinfo=timezone.utc)
LOERDAG = datetime(2026, 10, 3, 11, 0, tzinfo=timezone.utc)
DAGENS = "symbolliste-OL-2026-10-03.json"


def _rad(kode: str, navn: str) -> dict:
    return {"Code": kode, "Country": "Norway", "Exchange": "OL", "Name": navn, "Type": "Common Stock"}


# Lista over Oslo Børs før byttet: de 15 i lista og 2020. Den nye har ikke
# EQNR, og har AHTS og en ny aksje uten bransje i appen.
GAMMEL = [_rad(a.symbol, a.navn) for a in AKSJEUNIVERS] + [_rad("2020", "2020 Bulkers Ltd")]
NY = [r for r in GAMMEL if r["Code"] not in ("EQNR", "2020")] + [
    _rad("AHTS", "AHTS Group Ltd"),
    _rad("NYA", "Ny Aksje ASA"),
]
NY_SVAR = json.dumps(NY).encode("utf-8")


def _svikter_eqnr(ticker, _nokkel, _fra, til):
    """Kursene for alle, utenom EQNR, som om tickeren var byttet ut."""
    from datetime import date

    from test_fetch_prices import serie_til

    if ticker == "EQNR.OL":
        raise RuntimeError("ingen kurser")
    return serie_til(date.fromisoformat(til))


@pytest.fixture
def uke(tmp_path):
    """En base med kursene til og med fredag 02.10 og lista over Oslo Børs
    fra en lagret fil, som fredagens henting leser inn uten kall. lagret er
    (mappe, dato) for fila: mappe 0 er data/db/boerslista/, 1 er data/proever/."""
    raa, base = tmp_path / "data" / "raa", tmp_path / "data" / "db" / "ose.db"
    mapper = boerslista.mappene(tmp_path / "data")

    def fredag(lagret=(0, "2026-09-25"), hent=None):
        _fil(mapper[lagret[0]], lagret[1], GAMMEL)
        liste = FalskListe(json.dumps(GAMMEL).encode("utf-8"))
        kw = {"hent_liste": liste, "listemapper": mapper}
        if hent is None:
            _, _, ut = kjoer_23(raa, base, FREDAG, **kw)
        else:
            _, _, ut = kjoer_23_kode(raa, base, FREDAG, hent=hent, **kw)
        return liste, ut

    def loerdag(liste, kode=False, **kw):
        kw.setdefault("listemapper", mapper)
        kw["hent_liste"] = liste
        if kode:
            return kjoer_23_kode(raa, base, LOERDAG, **kw)
        return kjoer_23(raa, base, LOERDAG, **kw)

    return SimpleNamespace(fredag=fredag, loerdag=loerdag, mapper=mapper, base=base, raa=raa)


def _bare_lista(ut: str) -> str:
    """Utskriften fra der den ukentlige hentingen begynner."""
    return ut[ut.index("Lista over Oslo Børs") :] if "Lista over Oslo Børs" in ut else ""


# --- Del b: den ukentlige hentingen (AK3, AK5) ---------------------------------


class TestHverUke:
    def test_en_loerdag_med_en_liste_fra_8_dager_foer_gir_ett_kall(self, uke):
        """AK3: ville feilet hvis lista ikke ble hentet på nytt en lørdag når
        den lagrede er 8 dager gammel, ikke ble lagret urørt i
        data/db/boerslista/, eller ikke ble lest inn."""
        fredag, _ = uke.fredag()
        assert fredag.kall == []
        ny = FalskListe(NY_SVAR)
        _, kall, ut = uke.loerdag(ny)
        assert kall == [] and ny.kall == [NOEKKEL]
        assert (uke.mapper[0] / DAGENS).read_bytes() == NY_SVAR
        assert _kodene(uke.base) == sorted(r["Code"] for r in NY)
        assert "1 kall" in ut and NOEKKEL not in ut

    def test_ikke_paa_en_boersdag(self, uke):
        """AK3: ville feilet hvis lista ble hentet på en børsdag. Fredag er
        lista 7 dager gammel, og kursene er hentet, så bare dagen stopper den."""
        fredag, ut = uke.fredag()
        assert fredag.kall == []
        assert not (uke.mapper[0] / "symbolliste-OL-2026-10-02.json").exists()
        assert "hentes på nytt" not in ut

    @pytest.mark.parametrize("dato, kall", [("2026-09-27", 0), ("2026-09-26", 1)])
    def test_6_dager_er_ikke_nok_7_er(self, uke, dato, kall):
        """AK3 og S1: ville feilet hvis en liste fra 6 dager før ble hentet på
        nytt, eller en fra 7 dager før ikke ble det."""
        uke.fredag(lagret=(0, dato))
        ny = FalskListe(NY_SVAR)
        uke.loerdag(ny)
        assert len(ny.kall) == kall
        assert (uke.mapper[0] / DAGENS).exists() == bool(kall)

    def test_ingen_kall_igjen_gir_0_kall(self, uke):
        """AK3: ville feilet hvis lista ble hentet uten kall igjen av dagens,
        med bonuskvoten."""
        uke.fredag()
        ny = FalskListe(NY_SVAR)
        _, _, ut = uke.loerdag(ny, les_kvote=kvote(brukt=20, dato="2026-10-03", bonus=463))
        assert ny.kall == [] and not (uke.mapper[0] / DAGENS).exists()
        assert "0 kall igjen av dagens" in _bare_lista(ut)

    def test_en_aksje_uten_fredagens_kurs_stopper_ikke_lista(self, uke):
        """Gruppens svar kl. 20:00, a: ville feilet hvis en aksje i lista som
        mangler fredagens kurs, stoppet lista. En ticker som er byttet ut, får
        aldri kurs igjen, så lista ville aldri blitt hentet på nytt."""
        uke.fredag(hent=_svikter_eqnr)
        ny = FalskListe(NY_SVAR)
        kode, kall, _ = uke.loerdag(ny, kode=True, hent=_svikter_eqnr)
        assert kode == 1 and kall == ["EQNR.OL"]
        assert ny.kall == [NOEKKEL]
        assert (uke.mapper[0] / DAGENS).read_bytes() == NY_SVAR

    def test_ingen_lagret_liste_i_boerslista_gir_ett_kall(self, uke):
        """Gruppens svar kl. 20:00, b: ville feilet hvis en liste fra
        data/proever/, som er bare 2 dager gammel, stoppet lista. Uten en
        lagret liste i data/db/boerslista/ regnes lista som eldre enn 6 dager."""
        fredag, _ = uke.fredag(lagret=(1, "2026-10-01"))
        assert fredag.kall == [] and not uke.mapper[0].exists()
        ny = FalskListe(NY_SVAR)
        uke.loerdag(ny)
        assert ny.kall == [NOEKKEL]
        assert (uke.mapper[0] / DAGENS).read_bytes() == NY_SVAR

    def test_ctrl_c_gir_0_kall(self, uke):
        """S2: ville feilet hvis lista ble hentet etter at kurshentingen ble
        avbrutt med Ctrl+C."""
        uke.fredag(hent=_svikter_eqnr)

        def avbryt(*_):
            raise KeyboardInterrupt

        ny = FalskListe(NY_SVAR)
        with pytest.raises(KeyboardInterrupt):
            uke.loerdag(ny, hent=avbryt)
        assert ny.kall == [] and not (uke.mapper[0] / DAGENS).exists()

    def test_en_feil_i_kallet_endrer_ikke_hentingen(self, uke):
        """AK5: ville feilet hvis en feil i kallet for lista stoppet
        hentingen, ga en kode, lagret noe eller viste nøkkelen."""
        import requests

        uke.fredag()
        ny = FalskListe(feil=requests.ConnectionError(f"https://eodhd.com/?api_token={NOEKKEL}"))
        fil, kall, ut = uke.loerdag(ny)
        assert fil is None and kall == []
        assert ny.kall == [NOEKKEL] and not (uke.mapper[0] / DAGENS).exists()
        assert "1 kall brukt" in ut and NOEKKEL not in ut
        assert "EQNR" in _kodene(uke.base)

    def test_uten_nettfunksjonen_skjer_ingenting(self, uke):
        """AD-8: ville feilet hvis kjoer hentet lista uten hent_liste."""
        uke.fredag()
        _, _, ut = kjoer_23(uke.raa, uke.base, LOERDAG)
        assert not (uke.mapper[0] / DAGENS).exists()
        assert "Lista over Oslo Børs" not in ut


# --- Utskriften etter en ny liste (AK4) ----------------------------------------


class TestUtskriften:
    def test_en_aksje_som_mangler_nevnes_med_navnet(self, uke):
        """AK4: ville feilet hvis utskriften ikke nevnte aksjen i lista som
        ikke lenger står på lista over Oslo Børs, med navnet, og hva som
        må gjøres."""
        uke.fredag()
        _, _, ut = uke.loerdag(FalskListe(NY_SVAR))
        assert "EQNR (Equinor) står ikke lenger på lista over Oslo Børs." in ut
        assert "byttes ut for hånd" in ut
        # Bare aksjene i lista: 2020 er ikke i lista i appen.
        assert "2020 (" not in ut

    def test_nye_uten_bransje_nevnes(self, uke):
        """S7: ville feilet hvis en ny aksje uten bransje i appen ikke ble
        nevnt, eller AHTS, som har en, ble nevnt."""
        uke.fredag()
        _, _, ut = uke.loerdag(FalskListe(NY_SVAR))
        linje = next(linje for linje in ut.splitlines() if "uten bransje" in linje)
        assert "NYA" in linje and "AHTS" not in linje

    def test_ingen_aksje_mangler_gir_ingen_linje(self, uke):
        """Ville feilet hvis utskriften nevnte en aksje som mangler, når alle
        står på lista."""
        uke.fredag()
        _, _, ut = uke.loerdag(FalskListe(json.dumps(GAMMEL).encode("utf-8")))
        assert "står ikke lenger" not in ut and "uten bransje" not in ut

    def test_les_boerslista_nevner_aksjen_som_mangler(self, capsys):
        """S6: ville feilet hvis --les-boerslista leste inn en ny liste uten å
        si hvilke aksjer i lista som mangler i den."""
        base = lagring_sqlite.BASE_STI
        base.parent.mkdir(parents=True, exist_ok=True)
        aapne_base(base).close()
        _fil(lagring_fil.DATA_KATALOG / "db" / "boerslista", "2026-10-03", NY)
        fp.main(["--les-boerslista"])
        ut = capsys.readouterr().out
        assert "EQNR (Equinor) står ikke lenger på lista over Oslo Børs." in ut


# --- Del a: kommandoen --hent-boerslista (AK1, AK2, AK3b) ---------------------


@pytest.fixture
def kommando(monkeypatch):
    """main med de falske nettfunksjonene. kommando(klokke, kvote) gir
    (kode, liste, utskrift)."""

    def kjoer(klokke=LOERDAG, les_kvote=None, svar=NY_SVAR):
        liste = FalskListe(svar)
        monkeypatch.setattr(fp, "hent_boerslista", liste)
        monkeypatch.setattr(fp, "hent_kvote", les_kvote or kvote(brukt=19, dato="2026-10-03"))
        monkeypatch.setattr(fp, "hent_api_nokkel", lambda: NOEKKEL)
        monkeypatch.setattr(fp, "naa", lambda: klokke)
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--hent-boerslista"])
        return slutt.value.code, liste

    return kjoer


def _mappa():
    return lagring_fil.DATA_KATALOG / "db" / "boerslista"


class TestKommandoen:
    def test_ett_kall_og_lista_leses_inn(self, kommando, capsys):
        """AK1: ville feilet hvis kommandoen ikke brukte ett kall, ikke lagret
        svaret urørt, eller ikke leste det inn."""
        kode, liste = kommando()
        ut = capsys.readouterr().out
        assert kode == 0 and liste.kall == [NOEKKEL]
        assert (_mappa() / DAGENS).read_bytes() == NY_SVAR
        assert _kodene(lagring_sqlite.BASE_STI) == sorted(r["Code"] for r in NY)
        assert "1 kall" in ut and NOEKKEL not in ut

    def test_kvoten_er_brukt_gir_0_kall(self, kommando, capsys):
        """AK2: ville feilet hvis kommandoen hentet lista uten kall igjen av
        dagens, eller ikke sa hvorfor."""
        kode, liste = kommando(les_kvote=kvote(brukt=20, dato="2026-10-03", bonus=463))
        ut = capsys.readouterr().out
        assert kode == 1 and liste.kall == []
        assert not (_mappa() / DAGENS).exists()
        assert "0 kall igjen av dagens" in ut and "bonuskvoten" in ut and "0 kall brukt" in ut

    @pytest.mark.parametrize("brukt, kall", [(1, 0), (0, 1)])
    def test_en_boersdag_krever_20_kall_igjen(self, kommando, capsys, brukt, kall):
        """AK3b, gruppens svar kl. 20:00, a: ville feilet hvis kommandoen
        hentet lista på en børsdag med færre enn 20 kall igjen av dagens, så
        kursene kunne mangle et kall, eller ikke hentet med 20."""
        kode, liste = kommando(klokke=FREDAG_DAGTID, les_kvote=kvote(brukt=brukt, dato="2026-10-02"))
        ut = capsys.readouterr().out
        assert len(liste.kall) == kall and kode == (0 if kall else 1)
        if not kall:
            assert "20 kall" in ut and "0 kall brukt" in ut
            assert not (_mappa() / "symbolliste-OL-2026-10-02.json").exists()

    def test_dagens_fil_leses_inn_uten_kall(self, kommando, capsys):
        """S4 (AD-6): ville feilet hvis dagens fil ble skrevet over, eller et
        kall ble brukt når den finnes."""
        _fil(_mappa(), "2026-10-03", NY)
        foer = (_mappa() / DAGENS).read_bytes()
        kode, liste = kommando()
        ut = capsys.readouterr().out
        assert kode == 0 and liste.kall == []
        assert (_mappa() / DAGENS).read_bytes() == foer
        assert _kodene(lagring_sqlite.BASE_STI) == sorted(r["Code"] for r in NY)
        assert "0 kall brukt" in ut

    def test_kommandoen_nevner_aksjen_som_mangler(self, kommando, capsys):
        """AK4: ville feilet hvis kommandoen ikke nevnte en aksje i lista som
        mangler i den nye lista over Oslo Børs."""
        base = lagring_sqlite.BASE_STI
        base.parent.mkdir(parents=True, exist_ok=True)
        aapne_base(base).close()
        kommando()
        assert "EQNR (Equinor) står ikke lenger på lista over Oslo Børs." in capsys.readouterr().out

    def test_kan_ikke_kombineres(self, capsys):
        """Ville feilet hvis --hent-boerslista ble godtatt sammen med et annet
        valg, så det ene ble gjort uten det andre."""
        with pytest.raises(SystemExit) as slutt:
            fp.main(["--hent-boerslista", "--les-boerslista"])
        assert slutt.value.code == 2


# --- Spørsmål 1: AHTS (AK3c) ---------------------------------------------------


class TestAhts:
    def test_ahts_har_samme_bransje_som_de_andre_offshoreselskapene(self):
        """Gruppens svar kl. 20:00, steg 1: ville feilet hvis AHTS manglet i
        BRANSJE, fikk en annen bransje enn DOFG, EIOF, HAVI og SOFF, eller
        2020 ble tatt bort."""
        assert ferdige_lister.fast_bransje("AHTS") == "Energi"
        assert {ferdige_lister.fast_bransje(k) for k in ("DOFG", "EIOF", "HAVI", "SOFF")} == {"Energi"}
        assert ferdige_lister.fast_bransje("2020") == "Shipping"

    def test_ahts_kan_foelges_naar_den_er_paa_lista(self, tmp_path):
        """AK3c: ville feilet hvis AHTS ikke sto i «Følg en aksje» når den er
        på lista over Oslo Børs."""
        base = tmp_path / "ose.db"
        tilkobling = aapne_base(base)
        try:
            with tilkobling:
                tilkobling.execute("INSERT INTO boersliste (kode, navn) VALUES ('AHTS', 'AHTS Group Ltd')")
            rader = ferdige_lister.foelgbare(tilkobling, [], {})
        finally:
            tilkobling.close()
        assert [(a.kode, a.bransje) for a in rader] == [("AHTS", "Energi")]

    def test_kontrollsjekken_nevner_ahts(self):
        """Ville feilet hvis AHTS sto i BRANSJE uten å stå i kontrollsjekken."""
        from test_bransjesjekk_8_22 import SJEKKEN

        tekst = SJEKKEN.read_text(encoding="utf-8")
        del_ = tekst.split("## Lagt til etter kontrollsjekken", 1)[1].split("\n## ", 1)[0]
        assert "AHTS" in del_ and "Energi" in del_ and "19.12" in del_
