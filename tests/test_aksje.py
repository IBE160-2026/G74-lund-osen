"""Aksjene i basen - story 1.9, AD-18, AD-21, G10 i kodegjennomgang-epic-1.md.

0003 lager tabellen aksje med de femten, og kurs, kursserie og vurdering
peker paa den med triggere. Testene som sier at basen avviser noe, bruker en
ny tilkobling som ikke har slaatt paa noe, og raa SQL. Det er det «avvises av
basen» betyr: porten er ikke eneste vakt.

Hver test lager sin egen base, i minnet eller under tmp_path. Ingen nett (AD-8).
"""

import dataclasses
import sqlite3
from datetime import date, datetime, timezone

import pytest

from kursdata import AKSJEUNIVERS, Kursrad
from lagring_sqlite import MIGRASJONSKATALOG, SqliteKurslager, SqliteVurderingslager
from migrering import MigrasjonsFeil, migrer, siste_versjon, versjon
from vurderingsdata import Vurdering

HENTET = datetime(2026, 9, 23, 16, tzinfo=timezone.utc)
# Onsdag 23.09.2026 midt paa dagen, en boersdag.
ONSDAG = datetime(2026, 9, 23, 10, tzinfo=timezone.utc)


@pytest.fixture
def basefil(tmp_path):
    sti = tmp_path / "ose.db"
    tilkobling = sqlite3.connect(sti)
    migrer(tilkobling, MIGRASJONSKATALOG)
    tilkobling.close()
    return sti


@pytest.fixture
def ny(basefil):
    """En ny tilkobling til en migrert base, uten PRAGMA eller noe annet slaatt paa."""
    tilkobling = sqlite3.connect(basefil)
    yield tilkobling
    tilkobling.close()


class TestTabellen:
    def test_tom_base_migreres_til_siste_versjon(self):
        """Versjon 13 fra story 8.26 (0013_stjerne_ved_folg.sql). Versjon 12 fra story 8.21 (0012_notat.sql). Foer det 11 fra story
        8.10 (0011_innstillinger.sql), 10 fra
        story 2.12 (0010_valg.sql), 9 fra story
        2.11 (0009_lista.sql), 8 fra story
        2.13 (0008_omsetning.sql), 7 fra story 8.3 (0007_min_liste.sql) og 6
        fra story 2.8 (0006_indeks.sql)."""
        tilkobling = sqlite3.connect(":memory:")
        try:
            # Rettet 2026-11-14 (story 2.17): versjon 14 med 0014_regnet.sql.
            # Rettet 2026-11-19 (story 2.10): versjon 15 med 0015_hoey_lav.sql.
            # Rettet 2026-11-24 (story 2.14): versjon 16 med 0016_eksdato.sql.
            # Rettet 2026-12-08 (story 8.37b): versjon 17 med 0017_notatlinje.sql.
            # Rettet 2026-12-18 (story 4.4): versjon 18 med 0018_reservetekst.sql.
            assert migrer(tilkobling, MIGRASJONSKATALOG) == 18
            # Rettet 2026-11-14 (story 2.17): versjon 14 med 0014_regnet.sql.
            # Rettet 2026-11-19 (story 2.10): versjon 15 med 0015_hoey_lav.sql.
            # Rettet 2026-11-24 (story 2.14): versjon 16 med 0016_eksdato.sql.
            # Rettet 2026-12-08 (story 8.37b): versjon 17 med 0017_notatlinje.sql.
            # Rettet 2026-12-18 (story 4.4): versjon 18 med 0018_reservetekst.sql.
            assert siste_versjon(MIGRASJONSKATALOG) == 18
        finally:
            tilkobling.close()

    def test_de_15_i_0003_er_lik_aksjeuniverset_felt_for_felt_og_i_samme_rekkefoelge(self, tmp_path):
        """Story 2.11, del D: lista kan byttes i basen, saa testen holder de 15
        i 0003_aksje.sql like AKSJEUNIVERS, lista appen starter med, ikke
        tabellen slik den er naa. SQLite lover ingen rekkefoelge uten ORDER
        BY, saa rowid gir den. Ville feilet hvis 0003 og AKSJEUNIVERS sa
        ulikt om de 15."""
        import shutil

        katalog = tmp_path / "til_0003"
        katalog.mkdir()
        for fil in sorted(MIGRASJONSKATALOG.glob("000[123]_*.sql")):
            shutil.copy(fil, katalog / fil.name)
        tilkobling = sqlite3.connect(":memory:")
        try:
            assert migrer(tilkobling, katalog) == 3
            felt = [f.name for f in dataclasses.fields(AKSJEUNIVERS[0])]
            assert felt == ["symbol", "ticker", "navn", "sektor"]
            i_basen = tilkobling.execute(f"SELECT {', '.join(felt)} FROM aksje ORDER BY rowid").fetchall()
            assert i_basen == [dataclasses.astuple(aksje) for aksje in AKSJEUNIVERS]
        finally:
            tilkobling.close()

    def test_kolonnene_er_feltene_i_aksje(self, ny):
        """Story 2.11: og inn og ut, naar aksjen kom inn i lista og gikk ut."""
        kolonner = [rad[1] for rad in ny.execute("PRAGMA table_info(aksje)")]
        assert kolonner == [f.name for f in dataclasses.fields(AKSJEUNIVERS[0])] + ["inn", "ut"]


# En gyldig rad per tabell, med symbolet som parameter. Verdiene er oppdiktet.
RAD = {
    "kurs": ("INSERT INTO kurs (symbol, dato, slutt, justert_slutt, volum) VALUES (?, '2026-09-23', 1.0, 1.0, 1)"),
    "kursserie": ("INSERT INTO kursserie (symbol, hentet) VALUES (?, '2026-09-23T16:00:00+00:00')"),
    "vurdering": ("INSERT INTO vurdering (symbol, dato, grunn) VALUES (?, '2026-09-23', 'symbol_feilet')"),
}
TABELLER = list(RAD)
UKJENTE = ["EQNR.OL", "eqnr", "XXX", "", " EQNR"]


def antall(tilkobling, tabell: str) -> int:
    return tilkobling.execute(f"SELECT count(*) FROM {tabell}").fetchone()[0]


class TestBasenAvviserUkjentAksje:
    """G10: basen selv avviser et symbol som ikke staar i aksje, paa en ny
    tilkobling uten noe slaatt paa. Ville feilet hvis porten var eneste vakt."""

    def test_tilkoblingen_har_ikke_slaatt_paa_fremmednoekler(self, ny):
        assert ny.execute("PRAGMA foreign_keys").fetchone()[0] == 0

    @pytest.mark.parametrize("tabell", TABELLER)
    def test_kjent_aksje_godtas(self, ny, tabell):
        ny.execute(RAD[tabell], ("EQNR",))
        ny.commit()
        assert antall(ny, tabell) == 1

    @pytest.mark.parametrize("symbol", UKJENTE)
    @pytest.mark.parametrize("tabell", TABELLER)
    def test_ukjent_aksje_avvises_ved_insert(self, ny, tabell, symbol):
        with pytest.raises(sqlite3.IntegrityError, match=f"ukjent aksje i {tabell}$"):
            ny.execute(RAD[tabell], (symbol,))
        assert antall(ny, tabell) == 0

    def test_null_avvises_i_kursserie(self, ny):
        """kursserie.symbol er TEXT PRIMARY KEY uten NOT NULL. Med NOT IN i
        triggeren ville NULL sluppet gjennom."""
        with pytest.raises(sqlite3.IntegrityError, match="ukjent aksje i kursserie$"):
            ny.execute(RAD["kursserie"], (None,))
        assert antall(ny, "kursserie") == 0

    @pytest.mark.parametrize("tabell", TABELLER)
    def test_symbol_kan_ikke_endres_til_ukjent_aksje(self, ny, tabell):
        ny.execute(RAD[tabell], ("EQNR",))
        ny.commit()
        with pytest.raises(sqlite3.IntegrityError, match=f"ukjent aksje i {tabell}$"):
            ny.execute(f"UPDATE {tabell} SET symbol = 'EQNR.OL'")
        assert ny.execute(f"SELECT symbol FROM {tabell}").fetchall() == [("EQNR",)]

    @pytest.mark.parametrize("tabell", ["kurs", "kursserie"])
    def test_symbol_kan_endres_til_en_annen_kjent_aksje(self, ny, tabell):
        """Triggeren sjekker det nye symbolet, ikke at det staar stille.

        vurdering er med vilje ikke med: at en rad der ikke skrives om, holdes
        av porten (AD-7), ikke av basen, og en test skal ikke laase det motsatte."""
        ny.execute(RAD[tabell], ("EQNR",))
        ny.execute(f"UPDATE {tabell} SET symbol = 'DNB'")
        assert ny.execute(f"SELECT symbol FROM {tabell}").fetchall() == [("DNB",)]


class TestAksjenStaarFast:
    """En aksje med rader kan ikke slettes, og symbolet kan aldri endres."""

    @pytest.mark.parametrize("tabell", TABELLER)
    def test_aksje_med_rad_i_bare_en_tabell_kan_ikke_slettes(self, ny, tabell):
        ny.execute(RAD[tabell], ("EQNR",))
        ny.commit()
        with pytest.raises(sqlite3.IntegrityError, match="en aksje med rader slettes ikke"):
            ny.execute("DELETE FROM aksje WHERE symbol = 'EQNR'")
        assert antall(ny, "aksje") == 15

    def test_aksje_uten_rader_kan_slettes(self, ny):
        """aksje er oppsett, ikke et uerstattelig lager (godkjent 27.09)."""
        ny.execute(RAD["kurs"], ("EQNR",))
        ny.execute("DELETE FROM aksje WHERE symbol = 'DNB'")
        assert antall(ny, "aksje") == 14
        with pytest.raises(sqlite3.IntegrityError, match="ukjent aksje i kurs$"):
            ny.execute(RAD["kurs"], ("DNB",))

    def test_symbol_kan_ikke_endres_uten_rader(self, ny):
        with pytest.raises(sqlite3.IntegrityError, match="symbolet til en aksje endres ikke"):
            ny.execute("UPDATE aksje SET symbol = 'EQNR.OL' WHERE symbol = 'EQNR'")
        assert ny.execute("SELECT count(*) FROM aksje WHERE symbol = 'EQNR'").fetchone()[0] == 1

    def test_symbol_kan_ikke_endres_med_rader(self, ny):
        ny.execute(RAD["vurdering"], ("EQNR",))
        ny.commit()
        with pytest.raises(sqlite3.IntegrityError, match="symbolet til en aksje endres ikke"):
            ny.execute("UPDATE aksje SET symbol = 'EQUINOR' WHERE symbol = 'EQNR'")
        assert ny.execute("SELECT a.navn FROM vurdering v JOIN aksje a USING (symbol)").fetchall() == [("Equinor",)]

    def test_navn_og_sektor_kan_endres(self, ny):
        ny.execute(RAD["kurs"], ("EQNR",))
        # Story 2.11: sektor maa vaere en av de 13 bransjene (0009).
        ny.execute("UPDATE aksje SET navn = 'Nytt navn', sektor = 'Kraft' WHERE symbol = 'EQNR'")
        assert ny.execute("SELECT navn, sektor FROM aksje WHERE symbol = 'EQNR'").fetchone() == ("Nytt navn", "Kraft")

    @pytest.mark.parametrize(
        "sql",
        [
            "INSERT OR REPLACE INTO aksje (symbol, ticker, navn, sektor) VALUES ('NY', 'EQNR.OL', 'Ny', 'Energi')",
            "INSERT OR REPLACE INTO aksje (symbol, ticker, navn, sektor) VALUES ('EQNR', 'NY.OL', 'Ny', 'Energi')",
            "REPLACE INTO aksje (symbol, ticker, navn, sektor) VALUES ('NY', 'EQNR.OL', 'Ny', 'Energi')",
            "INSERT OR REPLACE INTO aksje (symbol, ticker, navn, sektor) VALUES ('NY', 'DNB.OL', 'Ny', 'Finans')",
            "INSERT INTO aksje (symbol, ticker, navn, sektor) VALUES ('NY', 'EQNR.OL', 'Ny', 'Energi') ON CONFLICT DO NOTHING",
            "INSERT OR IGNORE INTO aksje (symbol, ticker, navn, sektor) VALUES ('NY', 'EQNR.OL', 'Ny', 'Energi')",
            "UPDATE OR REPLACE aksje SET ticker = 'EQNR.OL' WHERE symbol = 'DNB'",
        ],
    )
    def test_aksje_erstattes_ikke(self, ny, sql):
        """REPLACE sletter raden som er i veien uten DELETE-triggeren. Triggeren
        avviser derfor enhver INSERT som kolliderer paa symbol eller ticker,
        ogsaa for en aksje uten rader (DNB her) og ogsaa ON CONFLICT DO NOTHING
        og INSERT OR IGNORE, som ikke ville slettet noe. Ingen kode legger til
        aksjer; en ny aksje er en ny migrasjon."""
        ny.execute(RAD["kurs"], ("EQNR",))
        ny.commit()
        with pytest.raises(sqlite3.IntegrityError, match="en aksje erstattes ikke"):
            ny.execute(sql)
        assert ny.execute("SELECT symbol, ticker FROM aksje WHERE symbol = 'EQNR'").fetchall() == [("EQNR", "EQNR.OL")]
        assert ny.execute("SELECT symbol, ticker FROM aksje WHERE symbol = 'DNB'").fetchall() == [("DNB", "DNB.OL")]
        assert antall(ny, "aksje") == 15

    @pytest.mark.parametrize("ticker", ["EQNR2.OL", "EQNR.OL"], ids=["ny", "samme"])
    def test_ticker_kan_endres_uten_kollisjon(self, ny, ticker):
        """Triggeren mot REPLACE stopper bare en ticker en annen aksje har."""
        ny.execute(RAD["kurs"], ("EQNR",))
        ny.execute("UPDATE aksje SET ticker = ?, navn = 'Nytt navn' WHERE symbol = 'EQNR'", (ticker,))
        assert ny.execute("SELECT ticker, navn FROM aksje WHERE symbol = 'EQNR'").fetchone() == (ticker, "Nytt navn")

    def test_ny_aksje_kan_legges_til(self, ny):
        ny.execute("INSERT INTO aksje (symbol, ticker, navn, sektor) VALUES ('NY', 'NY.OL', 'Ny', 'Energi')")
        ny.execute(RAD["kurs"], ("NY",))
        assert antall(ny, "aksje") == 16


def base_paa_versjon_2(tmp_path) -> sqlite3.Connection:
    """En base migrert med bare 0001 og 0002, slik en base fra foer 1.9 ser ut."""
    katalog = tmp_path / "til_0002"
    katalog.mkdir()
    for navn in ("0001_kurs.sql", "0002_vurdering.sql"):
        (katalog / navn).write_bytes((MIGRASJONSKATALOG / navn).read_bytes())
    tilkobling = sqlite3.connect(tmp_path / "v2.db")
    assert migrer(tilkobling, katalog) == 2
    return tilkobling


def alle_rader(tilkobling) -> dict[str, list[tuple]]:
    return {tabell: tilkobling.execute(f"SELECT * FROM {tabell} ORDER BY 1, 2").fetchall() for tabell in TABELLER}


# Teksten i en CHECK-feil har varierert mellom SQLite-versjoner: uttrykket,
# kolonnen eller tabellen. Alle tre er godtatt.
KONTROLLFEIL = r"0003_aksje\.sql.*CHECK constraint failed.*(rader_uten_aksje|kontroll_0003)"


class TestBaseIVersjon2:
    """0003 paa en base som alt har rader."""

    def test_rader_for_kjente_aksjer_blir_staaende(self, tmp_path):
        tilkobling = base_paa_versjon_2(tmp_path)
        try:
            for tabell in TABELLER:
                for symbol in ("EQNR", "MPCC"):
                    tilkobling.execute(RAD[tabell], (symbol,))
            tilkobling.commit()
            foer = alle_rader(tilkobling)

            # 0005 (story 4.3) ki_logg, 0006 (story 2.8) indeks, 0007 (story 8.3)
            # min_liste, 0008 (story 2.13) omsetning, 0009 (story 2.11) lista
            # Rettet 2026-11-14 (story 2.17): versjon 14 med 0014_regnet.sql.
            # Rettet 2026-11-19 (story 2.10): versjon 15 med 0015_hoey_lav.sql.
            # Rettet 2026-11-24 (story 2.14): versjon 16 med 0016_eksdato.sql.
            # Rettet 2026-12-08 (story 8.37b): versjon 17 med 0017_notatlinje.sql.
            # Rettet 2026-12-18 (story 4.4): versjon 18 med 0018_reservetekst.sql.
            assert migrer(tilkobling, MIGRASJONSKATALOG) == 18
            # 0004 (story 2.1c) legger fire maalinger til vurdering. En rad
            # med grunn har ingen, saa de er NULL.
            # Rettet 2026-11-14 (story 2.17): og kolonnen regnet fra 0014, med
            # «kveld» for radene fra før.
            foer["vurdering"] = [rad + (None,) * 4 + ("kveld",) for rad in foer["vurdering"]]
            # Rettet 2026-11-19 (story 2.10): og hoey og lav fra 0015, NULL
            # for radene i kurs fra før.
            foer["kurs"] = [rad + (None, None) for rad in foer["kurs"]]
            assert alle_rader(tilkobling) == foer
            assert antall(tilkobling, "aksje") == 15
            assert (
                tilkobling.execute("SELECT count(*) FROM sqlite_master WHERE name = 'kontroll_0003'").fetchone()[0] == 0
            )
        finally:
            tilkobling.close()

    @pytest.mark.parametrize("tabell", TABELLER)
    def test_rad_for_ukjent_aksje_stopper_migrasjonen(self, tmp_path, tabell):
        """Godkjent 27.09: 0003 stopper og rulles tilbake, og basen staar paa
        versjon 2. Radene er uroert, og aksje finnes ikke."""
        tilkobling = base_paa_versjon_2(tmp_path)
        try:
            for t in TABELLER:
                tilkobling.execute(RAD[t], ("EQNR",))
            tilkobling.execute(RAD[tabell].replace("2026-09-23", "2026-09-24"), ("EQNR.OL",))
            tilkobling.commit()
            foer = alle_rader(tilkobling)

            with pytest.raises(MigrasjonsFeil, match=KONTROLLFEIL):
                migrer(tilkobling, MIGRASJONSKATALOG)

            assert versjon(tilkobling) == 2
            assert alle_rader(tilkobling) == foer
            assert (
                tilkobling.execute(
                    "SELECT count(*) FROM sqlite_master WHERE name IN ('aksje', 'kontroll_0003')"
                ).fetchone()[0]
                == 0
            )
        finally:
            tilkobling.close()

    def test_null_i_kursserie_stopper_migrasjonen(self, tmp_path):
        """kursserie.symbol kan vaere NULL i versjon 2. Med NOT IN i kontrollen
        ville raden sluppet gjennom."""
        tilkobling = base_paa_versjon_2(tmp_path)
        try:
            tilkobling.execute(RAD["kursserie"], (None,))
            tilkobling.commit()
            with pytest.raises(MigrasjonsFeil, match=KONTROLLFEIL):
                migrer(tilkobling, MIGRASJONSKATALOG)
            assert versjon(tilkobling) == 2
            assert tilkobling.execute("SELECT symbol FROM kursserie").fetchall() == [(None,)]
        finally:
            tilkobling.close()


def rad(dato: str = "2026-09-23") -> Kursrad:
    return Kursrad(dato=date.fromisoformat(dato), slutt=1.0, justert_slutt=1.0, volum=1)


def vurdering() -> Vurdering:
    return Vurdering(
        styrke=2,
        retning="Positiv",
        trend=1,
        bevegelse=1,
        interesse=0,
        slutt=300.0,
        justert_slutt=290.0,
        trend_avvik=0.035,
        dagens_endring=0.021,
        standardavvik=0.012,
        volumforhold=1.2,
    )


class TestAdapterne:
    """Hva adapterne gjoer naar basen avviser. G11 staar for 2.5."""

    def test_kurslager_avviser_foer_sql_en(self, ny):
        """Story 2.1b (G10): porten sjekker symbolet, saa meldingen er
        portens, ikke triggerens. Triggeren er fortsatt proevd med raa SQL
        over, og staar som vakten i basen."""
        lager = SqliteKurslager(ny)
        lager.erstatt_serie("EQNR", [rad("2026-09-22")], HENTET)

        with pytest.raises(ValueError, match="ikke et symbol i AKSJEUNIVERS") as feil:
            lager.erstatt_serie("EQNR.OL", [rad()], HENTET)
        assert "ukjent aksje" not in str(feil.value)

        assert not ny.in_transaction
        assert ny.execute("SELECT DISTINCT symbol FROM kurs").fetchall() == [("EQNR",)]
        assert ny.execute("SELECT symbol FROM kursserie").fetchall() == [("EQNR",)]
        assert lager.sist_hentet("EQNR.OL") is None

    def test_vurderingslager_avviser_foer_sql_en(self, ny):
        """Meldingen er portens, ikke triggerens: basen blir aldri spurt."""
        lager = SqliteVurderingslager(ny, lambda: ONSDAG)
        with pytest.raises(ValueError, match="ikke et symbol i AKSJEUNIVERS") as feil:
            lager.skriv("EQNR.OL", date(2026, 9, 23), vurdering())
        assert "ukjent aksje" not in str(feil.value)
        assert antall(ny, "vurdering") == 0


class TestIngenKoblingFraVurderingTilKurs:
    """AD-18: vurdering peker paa aksje, aldri paa kurs."""

    @pytest.mark.parametrize("tabell", [*TABELLER, "aksje"])
    def test_ingen_fremmednoekler(self, ny, tabell):
        assert ny.execute(f"PRAGMA foreign_key_list({tabell})").fetchall() == []

    def test_vurdering_kan_skrives_uten_kursrader(self, ny):
        lager = SqliteVurderingslager(ny, lambda: ONSDAG)
        assert lager.skriv("DNB", date(2026, 9, 23), vurdering())
        assert antall(ny, "kurs") == 0
        assert lager.les("DNB", date(2026, 9, 23)) == vurdering()

    def test_ingen_trigger_paa_vurdering_leser_kurs(self, ny):
        triggere = ny.execute(
            "SELECT name, sql FROM sqlite_master WHERE type = 'trigger' AND tbl_name = 'vurdering'"
        ).fetchall()
        # Rettet 2026-11-14 (story 2.17): triggeren fra 0014_regnet.sql, som
        # avviser at en kveldsrad blir en rad i ettertid, er med.
        assert {navn for navn, _ in triggere} == {
            "vurdering_kjent_grunn_insert",
            "vurdering_kjent_grunn_update",
            "vurdering_kjent_aksje_insert",
            "vurdering_kjent_aksje_update",
            "vurdering_kveld_blir_ikke_ettertid",
        }
        for _, sql in triggere:
            assert "kurs" not in sql.replace("kursserie", "")


class TestEnSpoerring:
    """Storyen: historikken kan hentes sammen med aksjen i en spoerring."""

    def test_vurderingen_hentes_med_navnet_fra_aksje(self, ny):
        SqliteVurderingslager(ny, lambda: ONSDAG).skriv("EQNR", date(2026, 9, 23), vurdering())

        rader = ny.execute(
            "SELECT a.navn, a.sektor, v.dato, v.styrke, v.retning "
            "FROM vurdering v JOIN aksje a USING (symbol) "
            "WHERE v.symbol = ? ORDER BY v.dato",
            ("EQNR",),
        ).fetchall()

        assert rader == [("Equinor", "Energi", "2026-09-23", 2, "Positiv")]
