"""Story 8.37b: notatkortet, med migreringen 0017 - gruppens svar 07.12
kl. 00:48, 10:49, 18:15 og 22:29.

Spesifikasjonen er spec-8-37-ombyggingen-av-notatene.md, del B-F og
akseptkriteriene 1-19 og 28-31. Ett kort per aksje: det første notatet, linjene
som er lagt til, «Etterpå» fra det første notatet, «Signalet nå:», «Legg til»
og «Slett». Migreringen slår sammen notatene som alt står på samme aksje.

Hver base ligger under tmp_path (conftest.py, regel 22), og vakten under
feiler hvis en sti ligger under data/. Ingen test gjør nettkall (AD-8).
Notatene, kjøpene og aksjene i testene er oppdiktet (regel 16).
"""

import re
import shutil
import sqlite3
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
import lagring_sqlite
from lagring_sqlite import SqliteNotatlager, demo_sti
from migrering import MigrasjonsFeil, migrer
from notater import MAKS_TEGN, LikTekst, MinneNotatlager, UgyldigNotat
from test_ettertid_2_17 import demoen, stier  # noqa: F401  (fiksturene)
from test_hjelpefeltet import _kjoer
from test_hoppene_8_36 import I_NETTLESER, _finn, _helt_i_vinduet, _hopp, _side, _tre

ROT = Path(__file__).resolve().parents[1]
SRC = ROT / "src"
KATALOG = SRC / "migrasjoner"
NY = "0017_notatlinje.sql"
LAGET = datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc)
AKSJE, ANNEN, TREDJE = "BRFE", "KVST", "NLYS"
SISTE = "2026-10-09"  # siste dag med kurs i demobasen

HVORFOR = "Ved hver linje står signalet den dagen du skrev, og nederst signalet nå, så du ser hva som har endret seg."
LAGRES = "Notatet lagres når du trykker en av knappene."


def _ikke_under_data(sti: Path) -> Path:
    """Vakten (regel 22, «Migreringen» punkt 4): ingen base i testene ligger
    under data/, og ingen i hovedmappa."""
    deler = [d.lower() for d in Path(sti).resolve().parts]
    assert "data" not in deler, sti
    assert Path(sti).resolve() != (ROT / "data" / "db" / "ose.db").resolve()
    return sti


@pytest.fixture(autouse=True)
def _vakten(tmp_path):
    _ikke_under_data(tmp_path)
    yield
    _ikke_under_data(lagring_sqlite.BASE_STI)


def test_vakten_feiler_for_en_sti_under_data(tmp_path):
    """Ville feilet hvis vakten slapp gjennom en base under data/."""
    with pytest.raises(AssertionError):
        _ikke_under_data(ROT / "data" / "db" / "ose.db")
    with pytest.raises(AssertionError):
        _ikke_under_data(tmp_path / "data" / "x.db")


# --- Migreringen ------------------------------------------------------------


def _katalog_til(mappe: Path, siste: int) -> Path:
    """En katalog med migrasjonene til og med nummeret siste."""
    mappe.mkdir()
    for fil in sorted(KATALOG.glob("*.sql")):
        if int(fil.name[:4]) <= siste:
            shutil.copy(fil, mappe / fil.name)
    return mappe


@pytest.fixture(scope="module")
def aksjene(tmp_path_factory):
    """Demobasen, som kilde for oppdiktede aksjer."""
    sti = tmp_path_factory.mktemp("aksjene") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


# (symbol, dato, tekst, laget). A har tre på ulike dager, B to samme dag med
# ulik laget, C ett, D ett med et åpent kjøp, E to der det seneste har kjøp og
# salg. Rekkefølgen her er ikke rekkefølgen de får som id.
# Gjennomgangen 08.12 (TH1): F har et notat som er skrevet senere, men med en
# tidligere dag enn det som ble skrevet først, G to med lik dato og lik laget,
# så id avgjør, og H er tatt ut av lista etter at notatene ble skrevet. En
# tekst har linjeskift og æøå, og en er på 280 tegn.
MED_LINJESKIFT = "f1 skrevet først\nmed linjeskift og æøå ÆØÅ"
LANG = "h2 " + "å" * (MAKS_TEGN - 3)
TATT_UT = ("VRDS", "2026-10-08")
GAMLE = [
    ("BRFE", "2026-10-01", "a2 den andre", "2026-10-01T21:00:00+00:00"),
    ("BRFE", "2026-09-22", "a1 den foerste", "2026-09-22T21:00:00+00:00"),
    ("BRFE", "2026-10-06", "a3 den tredje", "2026-10-06T21:00:00+00:00"),
    ("KVST", "2026-09-24", "b2 senere samme dag", "2026-09-24T21:30:00+00:00"),
    ("KVST", "2026-09-24", "b1 foerst samme dag", "2026-09-24T21:00:00+00:00"),
    ("NLYS", "2026-10-06", "c1 alene", "2026-10-06T21:00:00+00:00"),
    ("LSTF", "2026-10-02", "d1 med aapent kjoep", "2026-10-02T21:00:00+00:00"),
    ("SGNT", "2026-09-29", "e1 eldst", "2026-09-29T21:00:00+00:00"),
    ("SGNT", "2026-10-05", "e2 med kjoep og salg", "2026-10-05T21:00:00+00:00"),
    ("HVDO", "2026-10-05", MED_LINJESKIFT, "2026-10-05T21:00:00+00:00"),
    ("HVDO", "2026-09-25", "f2 skrevet senere med en tidligere dag", "2026-10-06T21:00:00+00:00"),
    ("FJSB", "2026-09-30", "g-z satt inn foerst", "2026-09-30T21:00:00+00:00"),
    ("FJSB", "2026-09-30", "g-a satt inn sist", "2026-09-30T21:00:00+00:00"),
    ("VRDS", "2026-09-23", "h1 foer aksjen ble tatt ut", "2026-09-23T21:00:00+00:00"),
    ("VRDS", "2026-09-28", LANG, "2026-09-28T21:00:00+00:00"),
]
ELDST = {"BRFE": "a1 den foerste", "KVST": "b1 foerst samme dag", "NLYS": "c1 alene", "LSTF": "d1 med aapent kjoep"}
ELDST["SGNT"] = "e1 eldst"
ELDST |= {
    "HVDO": "f2 skrevet senere med en tidligere dag",
    "FJSB": "g-z satt inn foerst",
    "VRDS": "h1 foer aksjen ble tatt ut",
}


def _base_paa_16(tmp_path: Path, aksjene: Path, notater=GAMLE) -> Path:
    """En oppdiktet base slik basen står før 0017: 0001-0016, aksjene fra
    demoen, flere notater på samme aksje, gamle tenkte kjøp og triggeren."""
    sti = _ikke_under_data(tmp_path / "foer" / "ose.db")
    sti.parent.mkdir()
    gammel = _katalog_til(tmp_path / "til-16", 16)
    c = sqlite3.connect(sti, isolation_level=None)
    try:
        assert migrer(c, gammel) == 16
        c.execute("ATTACH DATABASE ? AS kilde", (str(aksjene),))
        c.execute("INSERT INTO aksje SELECT * FROM kilde.aksje")
        c.execute("DETACH DATABASE kilde")
        for symbol, dato, tekst, laget in notater:
            c.execute(
                "INSERT INTO notat (symbol, dato, tekst, laget) VALUES (?, ?, ?, ?)", (symbol, dato, tekst, laget)
            )
        for tekst, solgt in (("d1 med aapent kjoep", False), ("e2 med kjoep og salg", True)):
            rad = c.execute("SELECT id, symbol, dato FROM notat WHERE tekst = ?", (tekst,)).fetchone()
            if rad is None:
                continue
            c.execute(
                "INSERT INTO tenkt_kjoep (notat, symbol, kjoept, kjoep_etter, kjoep_trend, kjoep_bevegelse,"
                " kjoep_interesse) VALUES (?, ?, ?, ?, 1, 0, 0)",
                (rad[0], rad[1], LAGET.isoformat(), rad[2]),
            )
            if solgt:
                c.execute(
                    "UPDATE tenkt_kjoep SET solgt = ?, salg_etter = '2026-10-07', salg_trend = 0,"
                    " salg_bevegelse = -1, salg_interesse = 0 WHERE notat = ?",
                    (LAGET.isoformat(), rad[0]),
                )
        if any(rad[0] == TATT_UT[0] for rad in notater):
            c.execute("UPDATE aksje SET ut = ? WHERE symbol = ?", TATT_UT[::-1])
    finally:
        c.close()
    return sti


def _alt(sti: Path, tabell: str) -> list:
    c = sqlite3.connect(_ikke_under_data(sti))
    try:
        return c.execute(f"SELECT * FROM {tabell} ORDER BY rowid").fetchall()
    finally:
        c.close()


def _migrer(sti: Path, katalog: Path = KATALOG) -> int:
    c = sqlite3.connect(_ikke_under_data(sti), isolation_level=None)
    try:
        return migrer(c, katalog)
    finally:
        c.close()


def _tekstene(sti: Path) -> list[tuple]:
    """Hver (symbol, dato, tekst, laget) i notat og notatlinje."""
    c = sqlite3.connect(sti)
    try:
        ut = c.execute("SELECT symbol, dato, tekst, laget FROM notat").fetchall()
        if c.execute("SELECT 1 FROM sqlite_master WHERE name = 'notatlinje'").fetchone():
            ut += c.execute(
                "SELECT n.symbol, l.dato, l.tekst, l.laget FROM notatlinje l JOIN notat n ON n.id = l.notat"
            ).fetchall()
        return ut
    finally:
        c.close()


class TestMigreringen:
    def test_fila_finnes_og_er_nummer_17(self):
        """«Migreringen»: ville feilet hvis migrasjonen manglet eller hadde
        et annet nummer.
        Rettet 2026-12-18 (story 4.4): 0018_reservetekst.sql kommer etter, så
        fila er nummer 17, ikke den siste."""
        assert [f.name for f in sorted(KATALOG.glob("*.sql"))][16] == NY

    def test_notatene_paa_samme_aksje_slaas_sammen(self, tmp_path, aksjene):
        """Akseptkriterium 28 og svaret på spørsmål 2: ville feilet hvis en
        tekst, en dato eller et tidspunkt gikk tapt eller ble endret, hvis en
        aksje fikk mer enn ett kort, eller hvis et annet notat enn det eldste
        ble kortets første."""
        sti = _base_paa_16(tmp_path, aksjene)
        foer = sorted(_tekstene(sti))
        assert len(foer) == len(GAMLE) == 15
        # Rettet 2026-12-18 (story 4.4): versjon 18 med 0018_reservetekst.sql.
        assert _migrer(sti) == 18
        assert sorted(_tekstene(sti)) == foer
        kort = _alt(sti, "notat")
        linjer = _alt(sti, "notatlinje")
        assert len(kort) == 8 and len(linjer) == 7
        assert {rad[1]: rad[3] for rad in kort} == ELDST
        # Linjene står på kortet for sin egen aksje, den eldste først.
        c = sqlite3.connect(sti)
        try:
            per_kort = c.execute(
                "SELECT n.symbol, group_concat(l.tekst, '|') FROM notat n JOIN"
                " (SELECT * FROM notatlinje ORDER BY dato, laget, id) l ON l.notat = n.id GROUP BY n.symbol"
            ).fetchall()
        finally:
            c.close()
        assert dict(per_kort) == {
            "BRFE": "a2 den andre|a3 den tredje",
            "KVST": "b2 senere samme dag",
            "SGNT": "e2 med kjoep og salg",
            "HVDO": MED_LINJESKIFT,
            "FJSB": "g-a satt inn sist",
            "VRDS": LANG,
        }

    def test_det_eldste_er_notatet_med_lavest_dato(self, tmp_path, aksjene):
        """Gjennomgangen 08.12 (TH1, GT4): ville feilet hvis det først
        skrevne notatet ble kortets første når et senere skrevet notat har en
        tidligere dag (nøkkelen (laget, id) i 0017), eller hvis en linje
        fikk en dag før kortets."""
        sti = _base_paa_16(tmp_path, aksjene)
        _migrer(sti)
        c = sqlite3.connect(sti)
        try:
            assert c.execute("SELECT dato, tekst, laget FROM notat WHERE symbol = 'HVDO'").fetchall() == [
                ("2026-09-25", "f2 skrevet senere med en tidligere dag", "2026-10-06T21:00:00+00:00")
            ]
            assert c.execute(
                "SELECT l.dato, l.tekst, l.laget FROM notatlinje l JOIN notat n ON n.id = l.notat"
                " WHERE n.symbol = 'HVDO'"
            ).fetchall() == [("2026-10-05", MED_LINJESKIFT, "2026-10-05T21:00:00+00:00")]
            assert c.execute(
                "SELECT count(*) FROM notatlinje l JOIN notat n ON n.id = l.notat WHERE l.dato < n.dato"
            ).fetchone() == (0,)
        finally:
            c.close()

    def test_lik_dato_og_lik_laget_avgjoeres_av_id(self, tmp_path, aksjene):
        """Gjennomgangen 08.12 (TH1): ville feilet hvis to notater med lik
        dato og lik laget begge ble stående, begge ble linjer, eller det med
        høyest id ble kortets første."""
        sti = _base_paa_16(tmp_path, aksjene)
        c = sqlite3.connect(sti)
        try:
            foer = c.execute("SELECT id, dato, tekst, laget FROM notat WHERE symbol = 'FJSB' ORDER BY id").fetchall()
        finally:
            c.close()
        assert len(foer) == 2 and foer[0][1::2] == foer[1][1::2]
        _migrer(sti)
        c = sqlite3.connect(sti)
        try:
            assert c.execute("SELECT id, dato, tekst, laget FROM notat WHERE symbol = 'FJSB'").fetchall() == [foer[0]]
            assert c.execute(
                "SELECT notat, dato, tekst, laget FROM notatlinje WHERE notat = ?", (foer[0][0],)
            ).fetchall() == [(foer[0][0], *foer[1][1:])]
        finally:
            c.close()

    def test_en_aksje_som_er_tatt_ut_og_de_vriene_tekstene(self, tmp_path, aksjene):
        """«Migreringen» punkt 2, gjennomgangen 08.12 (TH1): ville feilet
        hvis notatene på en aksje som er tatt ut av lista, ikke ble slått
        sammen eller gikk tapt, hvis aksjen kom inn i lista igjen, eller hvis
        en tekst på 280 tegn eller en med linjeskift og æøå ble endret."""
        sti = _base_paa_16(tmp_path, aksjene)
        assert len(LANG) == MAKS_TEGN == 280 and "\n" in MED_LINJESKIFT
        _migrer(sti)
        c = sqlite3.connect(sti)
        try:
            assert c.execute("SELECT ut FROM aksje WHERE symbol = ?", TATT_UT[:1]).fetchone() == TATT_UT[1:]
            assert c.execute("SELECT dato, tekst FROM notat WHERE symbol = 'VRDS'").fetchall() == [
                ("2026-09-23", "h1 foer aksjen ble tatt ut")
            ]
            tekstene = [rad[0] for rad in c.execute("SELECT tekst FROM notatlinje")]
            assert LANG in tekstene and MED_LINJESKIFT in tekstene
        finally:
            c.close()

    def test_appen_leser_den_migrerte_basen(self, tmp_path, aksjene):
        """Gjennomgangen 08.12 (TH1): ville feilet hvis lageret appen bruker,
        ikke kunne lese kortene med linjene etter 0017 på de gamle radene:
        et kort manglet, linjene sto på feil kort eller i feil rekkefølge,
        eller kortet for en aksje som er tatt ut, ikke kunne leses."""
        sti = _base_paa_16(tmp_path, aksjene)
        _migrer(sti)
        c = sqlite3.connect(sti, isolation_level=None)
        try:
            lager = SqliteNotatlager(c)
            kortene = {k.notat.symbol: k for k in lager.alle_kort()}
            assert {s: k.notat.tekst for s, k in kortene.items()} == ELDST
            assert {s: [linje.tekst for linje in k.linjer] for s, k in kortene.items() if k.linjer} == {
                "BRFE": ["a2 den andre", "a3 den tredje"],
                "KVST": ["b2 senere samme dag"],
                "SGNT": ["e2 med kjoep og salg"],
                "HVDO": [MED_LINJESKIFT],
                "FJSB": ["g-a satt inn sist"],
                "VRDS": [LANG],
            }
            for symbol, kortet in kortene.items():
                assert lager.kort(symbol) == kortet
                assert all(
                    linje.notat == kortet.notat.id and linje.dato >= kortet.notat.dato for linje in kortet.linjer
                )
            assert kortene["HVDO"].notat.dato == date(2026, 9, 25)
            assert kortene["HVDO"].linjer[0].dato == date(2026, 10, 5)
        finally:
            c.close()

    def test_tenkt_kjoep_staar_og_triggeren_er_borte(self, tmp_path, aksjene):
        """Akseptkriterium 30 og svaret på spørsmål 3: ville feilet hvis
        migreringen slettet eller endret en rad i tenkt_kjoep, hvis triggeren
        notat_slett_tenkt_kjoep sto igjen, eller hvis et kjøp ble slettet
        sammen med notatet etter migreringen."""
        sti = _base_paa_16(tmp_path, aksjene)
        foer = _alt(sti, "tenkt_kjoep")
        assert len(foer) == 2
        _migrer(sti)
        assert _alt(sti, "tenkt_kjoep") == foer
        c = sqlite3.connect(sti)
        try:
            triggere = {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type = 'trigger'")}
            assert "notat_slett_tenkt_kjoep" not in triggere
            (kortet,) = c.execute("SELECT id FROM notat WHERE symbol = 'LSTF'").fetchone()
            assert c.execute("SELECT count(*) FROM tenkt_kjoep WHERE notat = ?", (kortet,)).fetchone() == (1,)
            c.execute("DELETE FROM notat WHERE id = ?", (kortet,))
            c.commit()
            assert c.execute("SELECT * FROM tenkt_kjoep ORDER BY rowid").fetchall() == foer
        finally:
            c.close()

    def test_en_ny_kjoering_gjoer_ingenting(self, tmp_path, aksjene):
        """Ville feilet hvis migreringen kjørte to ganger eller flyttet noe
        den andre gangen."""
        sti = _base_paa_16(tmp_path, aksjene)
        _migrer(sti)
        foer = (_alt(sti, "notat"), _alt(sti, "notatlinje"), _alt(sti, "tenkt_kjoep"), _alt(sti, "skjema_versjon"))
        # Rettet 2026-12-18 (story 4.4): versjon 18 med 0018_reservetekst.sql.
        assert _migrer(sti) == 18
        assert (
            _alt(sti, "notat"),
            _alt(sti, "notatlinje"),
            _alt(sti, "tenkt_kjoep"),
            _alt(sti, "skjema_versjon"),
        ) == foer

    def test_en_base_uten_notater(self, tmp_path, aksjene):
        """Ville feilet hvis migreringen krevde at basen hadde notater."""
        sti = _base_paa_16(tmp_path, aksjene, notater=[])
        # Rettet 2026-12-18 (story 4.4): versjon 18 med 0018_reservetekst.sql.
        assert _migrer(sti) == 18
        assert _alt(sti, "notat") == [] and _alt(sti, "notatlinje") == []

    def test_en_feil_midt_i_fila_lar_basen_staa(self, tmp_path, aksjene):
        """«Migreringen»: ville feilet hvis en migrering som stopper, lot
        basen stå halvveis: med notater flyttet, triggeren borte eller
        tabellen laget."""
        sti = _base_paa_16(tmp_path, aksjene)
        foer = (_alt(sti, "notat"), _alt(sti, "tenkt_kjoep"), _alt(sti, "sqlite_master"))
        feil = _katalog_til(tmp_path / "med-feil", 17)
        tekst = (feil / NY).read_text(encoding="utf-8")
        (feil / NY).write_text(tekst + "\nINSERT INTO finnes_ikke VALUES (1);\n", encoding="utf-8")
        with pytest.raises((MigrasjonsFeil, sqlite3.Error)):
            _migrer(sti, feil)
        assert (_alt(sti, "notat"), _alt(sti, "tenkt_kjoep"), _alt(sti, "sqlite_master")) == foer
        assert max(rad[0] for rad in _alt(sti, "skjema_versjon")) == 16

    def test_basen_holder_paa_ett_kort_og_paa_linjene(self, tmp_path, aksjene):
        """«Migreringen»: ville feilet hvis basen godtok to kort på samme
        aksje, en linje uten et notat, en linje med en dag før notatets, en
        endring av en tekst eller en dato, eller lot linjene stå når notatet
        slettes."""
        sti = _base_paa_16(tmp_path, aksjene)
        _migrer(sti)
        c = sqlite3.connect(sti, isolation_level=None)
        try:
            (kortet,) = c.execute("SELECT id FROM notat WHERE symbol = 'BRFE'").fetchone()
            ny = "INSERT INTO notatlinje (notat, dato, tekst, laget) VALUES (?, ?, ?, '2026-10-08T21:00:00+00:00')"
            for sql, verdier in (
                ("INSERT INTO notat (symbol, dato, tekst, laget) VALUES ('BRFE', '2026-10-08', 'x', '2026-10-08')", ()),
                (ny, (99999, "2026-10-08", "uten notat")),
                (ny, (kortet, "2026-09-21", "foer notatet")),
                (ny, (kortet, "2026-10-08", " ")),
                (ny, (kortet, "2026-10-08", "x" * (MAKS_TEGN + 1))),
                (ny, (kortet, "2026-13-08", "ingen dato")),
                ("UPDATE notat SET tekst = 'endret' WHERE id = ?", (kortet,)),
                ("UPDATE notat SET dato = '2026-09-23' WHERE id = ?", (kortet,)),
                ("UPDATE notatlinje SET tekst = 'endret' WHERE notat = ?", (kortet,)),
                ("UPDATE notatlinje SET dato = '2026-10-07' WHERE notat = ?", (kortet,)),
            ):
                with pytest.raises(sqlite3.IntegrityError):
                    c.execute(sql, verdier)
            c.execute(ny, (kortet, "2026-10-08", "en gyldig linje"))
            assert c.execute("SELECT count(*) FROM notatlinje WHERE notat = ?", (kortet,)).fetchone() == (3,)
            c.execute("DELETE FROM notat WHERE id = ?", (kortet,))
            assert c.execute("SELECT count(*) FROM notatlinje WHERE notat = ?", (kortet,)).fetchone() == (0,)
            assert c.execute("SELECT count(*) FROM notatlinje").fetchone() == (5,)
        finally:
            c.close()

    @pytest.mark.parametrize(
        "kolonne, verdi",
        [
            ("id", 99999),
            ("symbol", "TROY"),
            ("dato", "2026-09-23"),
            ("tekst", "endret"),
            ("laget", "2026-10-09T21:00:00+00:00"),
        ],
    )
    def test_ingen_kolonne_i_et_notat_kan_endres(self, tmp_path, aksjene, kolonne, verdi):
        """Gjennomgangen 08.12 (BL1): ville feilet hvis regelen
        notat_endres_ikke slapp gjennom en UPDATE av en kolonne i notat, for
        eksempel symbol (kortet flyttet til en annen aksje, som her ikke har
        noe kort) eller laget."""
        sti = _base_paa_16(tmp_path, aksjene)
        _migrer(sti)
        c = sqlite3.connect(sti, isolation_level=None)
        try:
            foer = c.execute("SELECT * FROM notat ORDER BY id").fetchall()
            assert c.execute("SELECT count(*) FROM notat WHERE symbol = 'TROY'").fetchone() == (0,)
            with pytest.raises(sqlite3.IntegrityError, match="et notat kan ikke endres"):
                c.execute(f"UPDATE notat SET {kolonne} = ? WHERE symbol = 'BRFE'", (verdi,))
            assert c.execute("SELECT * FROM notat ORDER BY id").fetchall() == foer
        finally:
            c.close()

    @pytest.mark.parametrize(
        "kolonne, verdi",
        [
            ("id", 99999),
            ("notat", None),
            ("dato", "2026-10-07"),
            ("tekst", "endret"),
            ("laget", "2026-10-09T21:00:00+00:00"),
        ],
    )
    def test_ingen_kolonne_i_en_linje_kan_endres(self, tmp_path, aksjene, kolonne, verdi):
        """Gjennomgangen 08.12 (BL1): ville feilet hvis en linje kunne
        endres eller flyttes til et annet kort."""
        sti = _base_paa_16(tmp_path, aksjene)
        _migrer(sti)
        c = sqlite3.connect(sti, isolation_level=None)
        try:
            foer = c.execute("SELECT * FROM notatlinje ORDER BY id").fetchall()
            if kolonne == "notat":
                (verdi,) = c.execute("SELECT id FROM notat WHERE symbol = 'KVST'").fetchone()
            with pytest.raises(sqlite3.IntegrityError, match="en linje kan ikke endres"):
                c.execute(
                    f"UPDATE notatlinje SET {kolonne} = ? WHERE notat = (SELECT id FROM notat WHERE symbol = 'BRFE')",
                    (verdi,),
                )
            assert c.execute("SELECT * FROM notatlinje ORDER BY id").fetchall() == foer
        finally:
            c.close()

    def test_migrasjonen_roerer_ikke_andre_tabeller(self):
        """Svaret på spørsmål 3: ville feilet hvis 0017 slettet tabellen
        tenkt_kjoep eller en rad i den."""
        sql = (KATALOG / NY).read_text(encoding="utf-8")
        uten = re.sub(r"--.*", "", sql)
        assert "DROP TRIGGER notat_slett_tenkt_kjoep" in uten
        assert "DROP TABLE" not in uten and "tenkt_kjoep" not in uten.replace("notat_slett_tenkt_kjoep", "")


# --- Sidene -----------------------------------------------------------------


@pytest.fixture(scope="module")
def demomal(tmp_path_factory):
    sti = tmp_path_factory.mktemp("demomal") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture
def demobase(demomal):
    """Demobasen uten eksemplene og uten stjerner."""
    sti = _ikke_under_data(demo_sti())
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(demomal, sti)
    c = sqlite3.connect(sti)
    c.execute("DELETE FROM notat")
    c.execute("DELETE FROM min_liste")
    c.commit()
    c.close()
    return sti


@pytest.fixture
def klient(demobase, monkeypatch):
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: LAGET)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _rader(sti: Path, tabell: str = "notat") -> list:
    return _alt(sti, tabell)


def _ren(tekst: str) -> str:
    return re.sub(r"[ \t\r\n\xa0]+", " ", tekst).strip()


def _notat(klient, symbol: str = AKSJE, dag: str = "2026-10-01", tekst: str = "foerste teksten", **mer):
    svar = klient.post(f"/aksje/{symbol}/notat", data={"dag": dag, "tekst": tekst, **mer})
    assert svar.status_code == 303, svar.status_code
    return svar


def _linje(klient, symbol: str = AKSJE, tekst: str = "en linje til", **mer):
    return klient.post(f"/aksje/{symbol}/notat/linje", data={"tekst": tekst, **mer})


def _kortene(side: str, i_panelet: bool = False) -> list[dict]:
    """Kortene på siden, eller i malen for panelet."""
    mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
    kilde = mal if i_panelet else side.replace(mal, "")
    return _finn(_tre(kilde), "li", "notatkort")


def _kortet(klient, adresse: str = f"/aksje/{AKSJE}", i_panelet: bool = False) -> dict:
    kort = _kortene(_side(klient, adresse), i_panelet)
    assert len(kort) == 1, (adresse, len(kort))
    return kort[0]


def _signalene(side: str) -> list[str]:
    """Markeringen for signalet ved det første notatet, ved hver linje og
    etter «Signalet nå:», i den rekkefølgen, i kortene utenfor panelet."""
    mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
    return re.findall(r'<span class="notatsignal">(.*?)</span><!--signal-->', side.replace(mal, ""), re.S)


class TestSkjemaet:
    def test_de_to_knappene_og_linja_om_lagringen(self, klient, demobase):
        """Akseptkriterium 1 og 2: ville feilet hvis skjemaet på aksjesiden
        eller i panelet manglet «Lagre notatet» eller «Lagre og følg med», hadde
        dem i en annen rekkefølge, eller manglet linja om at notatet lagres med
        knappene."""
        side = _side(klient, f"/aksje/{AKSJE}?dag=2026-10-01")
        skjemaene = _finn(_tre(side), "form", "nytt-notat")
        assert len(skjemaene) == 2  # delen på siden og panelet
        for skjema in skjemaene:
            tekst = _ren(skjema["tekst"])
            assert "Høyst 280 tegn." in tekst and LAGRES in tekst
            assert tekst.endswith("Lagre notatet Lagre og følg med"), tekst
        assert "Notatet får datoen torsdag 01.10." in _ren(skjemaene[0]["tekst"])
        valget = _finn(_tre(_side(klient, "/")), "form", "nytt-notat")
        assert len(valget) == 1 and _ren(valget[0]["tekst"]).endswith("Lagre notatet Lagre og følg med")
        assert LAGRES in _ren(valget[0]["tekst"])

    def test_lagre_notatet_setter_ingen_stjerne(self, klient, demobase):
        """Akseptkriterium 3 og 5: ville feilet hvis «Lagre notatet» ga
        aksjen stjerne, eller kvitteringen manglet."""
        svar = _notat(klient)
        assert len(_rader(demobase)) == 1 and _rader(demobase, "min_liste") == []
        assert svar.headers["Location"].endswith("#mine-notater")
        side = _ren(_tre(_side(klient, svar.headers["Location"].split("#")[0]))[0]["tekst"])
        assert "Notatet er lagret." in side and "har fått stjerne" not in side

    def test_lagre_og_foelg_med_gir_stjerne(self, klient, demobase):
        """Akseptkriterium 4 og 5: ville feilet hvis «Lagre og følg med» ikke
        ga aksjen stjerne i min_liste, ikke lagret notatet, eller
        kvitteringen ikke sa at aksjen har fått stjerne."""
        svar = _notat(klient, foelg="1")
        assert [rad[1:4] for rad in _rader(demobase)] == [(AKSJE, "2026-10-01", "foerste teksten")]
        assert _rader(demobase, "min_liste") == [(AKSJE,)]
        side = _ren(_tre(_side(klient, svar.headers["Location"].split("#")[0]))[0]["tekst"])
        assert "Notatet er lagret, og Brattfjell Energi har fått stjerne i Min liste." in side
        # Kvitteringen følger ikke med videre fra siden.
        assert "lagret=" in svar.headers["Location"]
        assert "lagret=" not in _side(klient, svar.headers["Location"].split("#")[0])

    def test_knappen_staar_ikke_for_en_aksje_med_stjerne(self, klient, demobase):
        """Akseptkriterium 4 (spørsmål 12): ville feilet hvis «Lagre og følg
        med» sto for en aksje som alt har stjerne, eller hvis notatet for den
        ikke ble lagret når adressen likevel fikk foelg=1."""
        c = sqlite3.connect(demobase)
        c.execute("INSERT INTO min_liste (symbol) VALUES (?)", (AKSJE,))
        c.commit()
        c.close()
        for skjema in _finn(_tre(_side(klient, f"/aksje/{AKSJE}")), "form", "nytt-notat"):
            tekst = _ren(skjema["tekst"])
            assert tekst.endswith("Lagre notatet") and "følg med" not in tekst
        svar = _notat(klient, foelg="1")
        assert len(_rader(demobase)) == 1 and _rader(demobase, "min_liste") == [(AKSJE,)]
        side = _ren(_tre(_side(klient, svar.headers["Location"].split("#")[0]))[0]["tekst"])
        assert "Notatet er lagret." in side and "har fått stjerne" not in side

    @pytest.mark.parametrize(
        "data",
        [
            {"dag": "2026-10-01", "tekst": "   "},
            {"dag": "2026-10-01", "tekst": "x" * (MAKS_TEGN + 1)},
            {"dag": "2026-10-03", "tekst": "en loerdag uten kurs"},
            {"dag": "", "tekst": "uten dag"},
        ],
    )
    def test_et_ugyldig_notat_skriver_verken_notat_eller_stjerne(self, klient, demobase, data):
        """Akseptkriterium 6: ville feilet hvis stjernen ble satt når notatet
        ble avvist."""
        assert klient.post(f"/aksje/{AKSJE}/notat", data={**data, "foelg": "1"}).status_code == 400
        assert _rader(demobase) == [] and _rader(demobase, "min_liste") == []

    def test_notatet_og_stjernen_er_en_transaksjon(self, demobase):
        """Akseptkriterium 4: ville feilet hvis notatet sto igjen når
        stjernen ikke kunne skrives."""
        c = sqlite3.connect(demobase, isolation_level=None)
        try:
            c.execute(
                "CREATE TRIGGER stopp BEFORE INSERT ON min_liste BEGIN SELECT RAISE(ABORT, 'stopp i testen'); END"
            )
            with pytest.raises((UgyldigNotat, sqlite3.Error)):
                SqliteNotatlager(c).skriv(AKSJE, date(2026, 10, 1), "skal ikke staa", LAGET, foelg=True)
            assert c.execute("SELECT count(*) FROM notat").fetchone() == (0,)
            c.execute("DROP TRIGGER stopp")
            SqliteNotatlager(c).skriv(AKSJE, date(2026, 10, 1), "skal staa", LAGET, foelg=True)
            assert c.execute("SELECT symbol FROM min_liste").fetchall() == [(AKSJE,)]
        finally:
            c.close()

    def test_panelet_med_valg_av_aksje_lagrer_og_foelger(self, klient, demobase):
        """Del B: ville feilet hvis «Lagre og følg med» i panelet utenfor
        aksjesiden ikke ga stjernen, eller kvitteringen manglet i panelet."""
        svar = klient.post("/notat", data={"symbol": ANNEN, "tekst": "fra panelet", "tilbake": "/", "foelg": "1"})
        assert svar.status_code == 303 and svar.headers["Location"].endswith("#notatpanel"), svar.headers
        assert _rader(demobase, "min_liste") == [(ANNEN,)]
        side = _side(klient, svar.headers["Location"].split("#")[0])
        mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
        assert "Notatet er lagret, og Kvitstein Mineral har fått stjerne i Min liste." in _ren(
            _tre(f"<div>{mal}</div>")[0]["tekst"]
        )

    def test_lagre_og_foelg_med_gir_stjerne_ogsaa_naar_aksjen_har_et_kort(self, klient, demobase):
        """FR-208, gjennomgangen 08.12 (GT1): ville feilet hvis «Lagre og
        følg med» i panelet med valg av aksje ikke ga stjernen når aksjen
        alt har et kort og teksten blir en linje, eller kvitteringen ikke sa
        at aksjen har fått stjerne."""
        _notat(klient)
        assert _rader(demobase, "min_liste") == []
        svar = klient.post(
            "/notat", data={"symbol": AKSJE, "tekst": "en linje fra valget", "tilbake": "/", "foelg": "1"}
        )
        assert svar.status_code == 303 and svar.headers["Location"].endswith(f"#notatpanel-kort-{AKSJE}"), svar.headers
        assert len(_rader(demobase)) == 1
        assert [rad[2:4] for rad in _rader(demobase, "notatlinje")] == [(SISTE, "en linje fra valget")]
        assert _rader(demobase, "min_liste") == [(AKSJE,)]
        side = _side(klient, svar.headers["Location"].split("#")[0])
        mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
        assert "Notatet er lagret, og Brattfjell Energi har fått stjerne i Min liste." in _ren(
            _tre(f"<div>{mal}</div>")[0]["tekst"]
        )

    def test_en_gammel_fane_med_lagre_og_foelg_med_gir_stjerne(self, klient, demobase):
        """FR-208, gjennomgangen 08.12 (GT1): ville feilet hvis skjemaet på
        aksjesiden i en gammel fane ga en linje uten stjernen, eller hvis en
        aksje som alt har stjerne, fikk kvitteringen om stjernen."""
        _notat(klient)
        svar = _notat(klient, dag="2026-10-06", tekst="fra en gammel fane", foelg="1")
        assert svar.headers["Location"].endswith(f"#notatkort-{AKSJE}")
        assert len(_rader(demobase, "notatlinje")) == 1 and _rader(demobase, "min_liste") == [(AKSJE,)]
        side = _ren(_tre(_side(klient, svar.headers["Location"].split("#")[0]))[0]["tekst"])
        assert "Notatet er lagret, og Brattfjell Energi har fått stjerne i Min liste." in side
        # Med stjernen fra før: en linje til, og ingen kvittering om stjernen.
        svar = _notat(klient, dag="2026-10-07", tekst="en linje til", foelg="1")
        assert len(_rader(demobase, "notatlinje")) == 2 and _rader(demobase, "min_liste") == [(AKSJE,)]
        assert "har fått stjerne" not in _side(klient, svar.headers["Location"].split("#")[0])

    def test_linja_og_stjernen_er_en_transaksjon(self, demobase):
        """Gjennomgangen 08.12 (GT1): ville feilet hvis linja sto igjen når
        stjernen ikke kunne skrives, eller stjernen ble satt for en linje
        som ble avvist."""
        c = sqlite3.connect(demobase, isolation_level=None)
        try:
            lager = SqliteNotatlager(c)
            lager.skriv(AKSJE, date(2026, 10, 1), "kortet", LAGET)
            with pytest.raises(UgyldigNotat):
                lager.legg_til(AKSJE, date(2026, 9, 30), "foer notatet", LAGET, foelg=True)
            with pytest.raises(UgyldigNotat):
                lager.legg_til(AKSJE, date(2026, 10, 1), " ", LAGET, foelg=True)
            assert c.execute("SELECT count(*) FROM min_liste").fetchone() == (0,)
            c.execute(
                "CREATE TRIGGER stopp BEFORE INSERT ON min_liste BEGIN SELECT RAISE(ABORT, 'stopp i testen'); END"
            )
            with pytest.raises((UgyldigNotat, sqlite3.Error)):
                lager.legg_til(AKSJE, date(2026, 10, 1), "skal ikke staa", LAGET, foelg=True)
            assert c.execute("SELECT count(*) FROM notatlinje").fetchone() == (0,)
            c.execute("DROP TRIGGER stopp")
            lager.legg_til(AKSJE, date(2026, 10, 1), "skal staa", LAGET, foelg=True)
            assert c.execute("SELECT symbol FROM min_liste").fetchall() == [(AKSJE,)]
            assert c.execute("SELECT count(*) FROM notatlinje").fetchone() == (1,)
        finally:
            c.close()


KVITTERING = 'class="notatkvittering"'


def _kvitteringene(side: str) -> tuple[int, int]:
    """Hvor mange ganger kvitteringen står på siden utenfor panelet, og i
    malen for panelet."""
    mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
    return side.replace(mal, "").count(KVITTERING), mal.count(KVITTERING)


class TestKvitteringen:
    """Gjennomgangen 08.12 (GT6): kvitteringen vises bare når aksjen i
    adressen har et kort (og stjerne, når den sier det), og bare ett sted."""

    FALSKE = [
        f"/?lagret={AKSJE}",
        f"/?lagret={AKSJE},panel",
        f"/?lagret={AKSJE},stjerne,panel",
        f"/aksje/{AKSJE}?lagret={AKSJE}",
        f"/aksje/{AKSJE}?lagret={AKSJE},stjerne",
        f"/aksje/{AKSJE}?lagret={AKSJE},panel",
        "/?lagret=1",
        f"/aksje/{AKSJE}?lagret=1",
    ]

    @pytest.mark.parametrize("adresse", FALSKE)
    def test_ingen_kvittering_uten_et_kort(self, klient, demobase, adresse):
        """Ville feilet hvis en adresse med lagret= viste «Notatet er
        lagret» for en aksje som ikke har noe kort."""
        side = _side(klient, adresse)
        assert _kvitteringene(side) == (0, 0) and "Notatet er lagret" not in side

    @pytest.mark.parametrize("adresse", [a for a in FALSKE if "stjerne" in a])
    def test_ingen_kvittering_om_stjernen_uten_stjernen(self, klient, demobase, adresse):
        """Ville feilet hvis kvitteringen sa at aksjen har fått stjerne når
        den har et kort, men ingen stjerne."""
        _notat(klient)
        side = _side(klient, adresse)
        assert _kvitteringene(side) == (0, 0) and "har fått stjerne" not in side

    @pytest.mark.parametrize(
        "verdi",
        ["1", "FINNESIKKE", f"{AKSJE},tull", f"{AKSJE},panel,panel,tull", ",", ",panel", f"{ANNEN}", f"{ANNEN},panel"],
    )
    def test_en_verdi_siden_ikke_kjenner_gir_ingen_kvittering(self, klient, demobase, verdi):
        """Ville feilet hvis en ukjent verdi ga en feilside eller en
        kvittering, eller hvis aksjesiden viste kvitteringen for en annen
        aksje enn sin egen."""
        _notat(klient)
        _notat(klient, ANNEN, tekst="et annet kort")
        svar = klient.get(f"/aksje/{AKSJE}?lagret={verdi}")
        assert svar.status_code == 200
        assert _kvitteringene(svar.get_data(as_text=True)) == (0, 0)

    def test_kvitteringen_staar_ett_sted(self, klient, demobase):
        """Ville feilet hvis kvitteringen sto både i delen på aksjesiden og
        i panelet, eller på feil sted: i delen etter skjemaet i delen, og i
        panelet etter skjemaet i panelet."""
        svar = _notat(klient, foelg="1")
        assert svar.headers["Location"].endswith("#mine-notater")
        assert _kvitteringene(_side(klient, svar.headers["Location"].split("#")[0])) == (1, 0)
        aksjen = f"/aksje/{ANNEN}"
        svar = klient.post(f"{aksjen}/notat", data={"dag": "2026-10-01", "tekst": "fra panelet", "tilbake": aksjen})
        assert svar.status_code == 303 and svar.headers["Location"].endswith("#notatpanel"), svar.headers
        side = _side(klient, svar.headers["Location"].split("#")[0])
        assert _kvitteringene(side) == (0, 1) and side.count("Notatet er lagret.") == 1
        svar = klient.post("/notat", data={"symbol": TREDJE, "tekst": "fra valget", "tilbake": "/", "foelg": "1"})
        side = _side(klient, svar.headers["Location"].split("#")[0])
        assert _kvitteringene(side) == (0, 1)
        assert side.count("Notatet er lagret, og Nordlysfeltet har fått stjerne i Min liste.") == 1

    def test_kvitteringen_er_borte_naar_kortet_er_slettet(self, klient, demobase):
        """Ville feilet hvis adressen fra lagringen fortsatt viste
        kvitteringen etter at kortet er slettet."""
        svar = _notat(klient)
        adresse = svar.headers["Location"].split("#")[0]
        assert _kvitteringene(_side(klient, adresse)) == (1, 0)
        ((id_, *_),) = _rader(demobase)
        slettet = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": str(id_), "bekreftet": "1"})
        assert slettet.status_code == 303 and _rader(demobase) == []
        assert _kvitteringene(_side(klient, adresse)) == (0, 0)


class TestKortet:
    def test_ett_kort_per_aksje_og_rekkefoelgen_i_kortet(self, klient, demobase):
        """Akseptkriterium 7 og svaret på spørsmål 19: ville feilet hvis en
        aksje fikk to kort, eller rekkefølgen i kortet var en annen enn
        notatet, linjene, «Etterpå», «Signalet nå:», «Legg til» og «Slett»,
        på aksjesiden, i Min liste eller i panelet."""
        _notat(klient, foelg="1")
        assert _linje(klient, tekst="linje nummer en", dag="2026-10-02").status_code == 303
        assert _linje(klient, tekst="linje nummer to").status_code == 303
        _notat(klient, ANNEN, tekst="et annet kort", foelg="1")
        assert len(_rader(demobase)) == 2 and len(_rader(demobase, "notatlinje")) == 2
        for adresse, i_panelet, antall in (
            (f"/aksje/{AKSJE}", False, 1),
            ("/min-liste", False, 2),
            ("/", True, 2),
            (f"/aksje/{AKSJE}", True, 2),
        ):
            kort = _kortene(_side(klient, adresse), i_panelet)
            assert len(kort) == antall, adresse
            kortet = next(k for k in kort if "foerste teksten" in k["tekst"])
            # Rettet 2026-12-28 (story 8.55): hver linje har «Slett linja», så
            # den tas ut før plassen til «Slett» for kortet leses.
            tekst = _ren(kortet["tekst"])
            assert tekst.count("Slett linja") == 2, (adresse, tekst)
            tekst = tekst.replace("Slett linja", "")
            plass = [
                tekst.index(t)
                for t in (
                    "torsdag 01.10",
                    "foerste teksten",
                    "fredag 02.10",
                    "linje nummer en",
                    "fredag 09.10",
                    "linje nummer to",
                    "Etterpå",
                    "Aksjen fra torsdag 01.10 til fredag 09.10:",
                    "Hovedindeksen (DEMIX) samme dager:",
                    "Signalet nå:",
                    "Høyst 280 tegn.",
                    "Legg til",
                    "Slett",
                )
            ]
            assert plass == sorted(plass), (adresse, tekst)
            assert tekst.count("Legg til") == 1 and tekst.count("Slett") == 1 and tekst.count("Etterpå") == 1
            if adresse != f"/aksje/{AKSJE}" or i_panelet:
                assert tekst.startswith("Brattfjell Energi · torsdag 01.10"), tekst

    def test_teksten_og_etterpaa_er_uendret_etter_en_linje(self, klient, demobase):
        """Akseptkriterium 8 og 9: ville feilet hvis det første notatet ble
        endret da en linje ble lagt til, eller «Etterpå» ble regnet fra dagen
        for linja."""
        tekst = "Første  teksten med æøå & <tegn>"
        _notat(klient, tekst=tekst)
        foer_rad = _rader(demobase)
        foer = _ren(_finn(_tre(_side(klient, f"/aksje/{AKSJE}")), "div", "etterpaa")[0]["tekst"])
        assert "Aksjen fra torsdag 01.10 til fredag 09.10:" in foer
        assert _linje(klient, tekst="senere", dag="2026-10-06").status_code == 303
        assert _rader(demobase) == foer_rad and foer_rad[0][3] == "Første teksten med æøå & <tegn>"
        etter = _ren(_finn(_tre(_side(klient, f"/aksje/{AKSJE}")), "div", "etterpaa")[0]["tekst"])
        assert etter == foer

    def test_signalet_ved_hver_linje_leses_og_regnes_ikke(self, klient, demobase):
        """Akseptkriterium 10 (AD-7): ville feilet hvis signalet ved notatet,
        ved en linje eller etter «Signalet nå:» ble regnet av kursene i
        stedet for lest fra vurdering."""
        _notat(klient)
        assert _linje(klient, tekst="senere", dag="2026-10-06").status_code == 303
        foer = _signalene(_side(klient, f"/aksje/{AKSJE}"))
        assert len(foer) == 3 and all("retning" in s or "tilstand" in s for s in foer), foer
        # Hver dag har sitt eget signal fra vurdering: styrken står ved alle tre.
        assert all(" av 3" in _ren(re.sub(r"<[^>]+>", " ", s)) for s in foer), foer
        c = sqlite3.connect(demobase)
        c.execute("UPDATE kurs SET slutt = slutt * 3, justert_slutt = justert_slutt * 3, volum = volum * 9"
                  " WHERE symbol = ? AND dato >= '2026-10-01'", (AKSJE,))  # fmt: skip
        c.commit()
        c.close()
        assert _signalene(_side(klient, f"/aksje/{AKSJE}")) == foer

    def test_signalet_ved_linja_er_dagens_i_vurdering(self, klient, demobase):
        """Akseptkriterium 10: ville feilet hvis en linje viste signalet for
        en annen dag enn sin egen."""
        _notat(klient)
        assert _linje(klient, tekst="senere", dag="2026-10-06").status_code == 303
        c = sqlite3.connect(demobase)
        try:
            styrker = [
                c.execute("SELECT styrke FROM vurdering WHERE symbol = ? AND dato = ?", (AKSJE, dag)).fetchone()[0]
                for dag in ("2026-10-01", "2026-10-06", SISTE)
            ]
        finally:
            c.close()
        vist = [_ren(re.sub(r"<[^>]+>", " ", s)) for s in _signalene(_side(klient, f"/aksje/{AKSJE}"))]
        for styrke, tekst in zip(styrker, vist):
            assert f"{styrke} av 3" in tekst, (styrker, vist)

    def test_notatet_paa_siste_dag(self, klient, demobase):
        """Akseptkriterium 11: ville feilet hvis «Etterpå» viste tall uten en
        senere børsdag, eller «Signalet nå:» ikke var signalet ved notatet."""
        _notat(klient, dag=SISTE)
        kortet = _ren(_kortet(klient)["tekst"])
        assert "Ingen børsdager med kurs etter notatdagen ennå." in kortet and "Aksjen fra" not in kortet
        ved_notatet, naa = _signalene(_side(klient, f"/aksje/{AKSJE}"))
        assert ved_notatet == naa

    def test_setningen_om_hvorfor(self, klient, demobase):
        """Akseptkriterium 12 (spørsmål 10): ville feilet hvis setningen om
        hvorfor signalet står to steder manglet over kortene på aksjesiden, i
        Min liste eller i panelet, eller sto i hvert kort."""
        _notat(klient, foelg="1")
        _notat(klient, ANNEN, foelg="1")
        for adresse in (f"/aksje/{AKSJE}", "/min-liste"):
            side = _side(klient, adresse)
            mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
            for kilde in (side.replace(mal, ""), mal):
                tekst = _ren(_tre(f"<div>{kilde}</div>")[0]["tekst"])
                assert tekst.count(HVORFOR) == 1, adresse
        for kort in _kortene(_side(klient, "/min-liste")):
            assert HVORFOR not in _ren(kort["tekst"])

    def test_ingen_dom_ingen_kroner_og_ingen_gamle_signallinjer(self, klient, demobase):
        """Akseptkriterium 13 (NFR-06): ville feilet hvis kortet sa at noe var
        riktig eller galt, hadde kroner, eller hadde linjene «Signalet
        ⟨dag⟩:» fra før under «Etterpå»."""
        _notat(klient)
        _linje(klient)
        tekst = _ren(_kortet(klient)["tekst"]).lower()
        for ordet in ("riktig", "galt", "kroner", "anbefal", "kjøp", "salg", "selg"):
            assert ordet not in tekst, ordet
        assert not re.search(r"kr", tekst)
        assert not re.search(r"signalet (mandag|tirsdag|onsdag|torsdag|fredag) \d\d\.\d\d:", tekst)

    def test_lange_kort_viser_de_tre_nyeste_linjene(self, klient, demobase):
        """Svaret på spørsmål 21: ville feilet hvis et kort med mange linjer
        viste alle, skjulte de nyeste, eller mistet en linje."""
        _notat(klient)
        for i in range(1, 6):
            assert _linje(klient, tekst=f"linje {i}").status_code == 303
        tre = _tre(_side(klient, f"/aksje/{AKSJE}").split('<template id="notatpanel-mal">')[0])
        (skjult,) = _finn(tre, "details", "alle-linjer")
        assert "Vis alle linjene (5)" in _ren(skjult["tekst"])
        assert [t for t in (f"linje {i}" for i in range(1, 6)) if t in skjult["tekst"]] == ["linje 1", "linje 2"]
        kortet = _ren(_finn(tre, "li", "notatkort")[0]["tekst"])
        plass = [kortet.index(f"linje {i}") for i in range(1, 6)]
        assert plass == sorted(plass)

    def test_kortene_i_min_liste_har_den_nyeste_teksten_foerst(self, klient, demobase):
        """Svaret på spørsmål 21: ville feilet hvis kortene i Min liste og i
        panelet sto etter dagen for det første notatet, og ikke etter den
        nyeste linja."""
        _notat(klient, AKSJE, dag="2026-09-22", tekst="det eldste kortet", foelg="1")
        _notat(klient, ANNEN, dag="2026-10-01", tekst="det nyere kortet", foelg="1")
        foerst = [k["tekst"] for k in _kortene(_side(klient, "/min-liste"))]
        assert "det nyere kortet" in foerst[0]
        assert _linje(klient, AKSJE, tekst="en ny linje i det eldste").status_code == 303
        for i_panelet in (False, True):
            kort = [k["tekst"] for k in _kortene(_side(klient, "/min-liste"), i_panelet)]
            assert "det eldste kortet" in kort[0] and "det nyere kortet" in kort[1]

    def test_signalet_siste_dag_med_kurs_naar_aksjen_mangler_siste_boersdag(self, klient, demobase):
        """Svaret på spørsmål 11: ville feilet hvis kortet sa «Signalet nå:»
        for en aksje som ikke har kurs fra siste børsdag i basen."""
        _notat(klient)
        assert "Signalet nå:" in _ren(_kortet(klient, "/min-liste?vis=alle")["tekst"])
        c = sqlite3.connect(demobase)
        c.execute("DELETE FROM kurs WHERE symbol = ? AND dato = ?", (AKSJE, SISTE))
        c.commit()
        c.close()
        tekst = _ren(_kortet(klient, "/min-liste?vis=alle")["tekst"])
        assert "Signalet siste dag med kurs, torsdag 08.10:" in tekst and "Signalet nå:" not in tekst


class TestLeggTil:
    def test_en_linje_legges_nederst_med_dagen_siden_viser(self, klient, demobase):
        """Akseptkriterium 14 (spørsmål 7): ville feilet hvis linja ikke fikk
        dagen siden viser på aksjesiden, og siste dag med kurs i Min liste og
        i panelet, eller ikke sto nederst blant linjene."""
        _notat(klient, foelg="1")
        tre = _tre(_side(klient, f"/aksje/{AKSJE}?dag=2026-10-05").split('<template id="notatpanel-mal">')[0])
        (skjema,) = _finn(tre, "form", "legg-til")
        assert skjema["attr"]["action"] == f"/aksje/{AKSJE}/notat/linje"
        felt = {e["attr"]["name"]: e["attr"].get("value") for e in tre if e["tag"] == "input" and skjema in e["over"]}
        assert felt["dag"] == "2026-10-05" and felt["vis"] == "dag=2026-10-05"
        assert "mandag 05.10" in _ren(skjema["tekst"]) and _ren(skjema["tekst"]).endswith("Legg til")
        assert "følg med" not in skjema["tekst"]
        assert _linje(klient, tekst="fra aksjesiden", **felt).status_code == 303
        for adresse, i_panelet in (("/min-liste", False), ("/", True)):
            kilde = _side(klient, adresse)
            if i_panelet:
                kilde = kilde.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
            else:
                kilde = kilde.split('<template id="notatpanel-mal">')[0]
            tre = _tre(kilde)
            (skjema,) = _finn(tre, "form", "legg-til")
            felt = {
                e["attr"]["name"]: e["attr"].get("value") for e in tre if e["tag"] == "input" and skjema in e["over"]
            }
            assert "dag" not in felt and "fredag 09.10" in _ren(skjema["tekst"]), adresse
            assert _linje(klient, tekst=f"fra {adresse}", **felt).status_code == 303
        assert [rad[2:4] for rad in _rader(demobase, "notatlinje")] == [
            ("2026-10-05", "fra aksjesiden"),
            (SISTE, "fra /min-liste"),
            (SISTE, "fra /"),
        ]
        assert len(_rader(demobase)) == 1

    @pytest.mark.parametrize(
        "data",
        [
            {"tekst": ""},
            {"tekst": "  ​ "},
            {"tekst": "x" * (MAKS_TEGN + 1)},
            {"tekst": "en loerdag", "dag": "2026-10-03"},
            {"tekst": "foer notatet", "dag": "2026-09-30"},
            {"tekst": "ingen dato", "dag": "2026-10-32"},
        ],
    )
    def test_en_ugyldig_linje_skrives_ikke(self, klient, demobase, data):
        """Akseptkriterium 15: ville feilet hvis en tom linje, en for lang,
        en med en dag uten kurs eller en dag før notatets ble skrevet."""
        _notat(klient)
        assert klient.post(f"/aksje/{AKSJE}/notat/linje", data=data).status_code == 400
        assert _rader(demobase, "notatlinje") == []

    def test_en_linje_uten_kort_skrives_ikke(self, klient, demobase):
        """Ville feilet hvis «Legg til» laget et kort eller en linje uten
        notat."""
        assert _linje(klient).status_code == 400
        assert _rader(demobase) == [] and _rader(demobase, "notatlinje") == []

    def test_en_linje_paa_280_tegn(self, klient, demobase):
        """Akseptkriterium 14: ville feilet hvis grensen var en annen enn for
        et notat."""
        _notat(klient)
        assert _linje(klient, tekst="x" * MAKS_TEGN).status_code == 303
        assert len(_rader(demobase, "notatlinje")[0][3]) == MAKS_TEGN

    def test_dagen_foer_notatet_gir_en_setning_i_stedet_for_feltet(self, klient, demobase):
        """Svaret på spørsmål 7: ville feilet hvis aksjesiden for en dag før
        notatet hadde feltet, eller manglet setningen med dagen å velge."""
        _notat(klient, dag="2026-10-05")
        tre = _tre(_side(klient, f"/aksje/{AKSJE}?dag=2026-10-01").split('<template id="notatpanel-mal">')[0])
        assert _finn(tre, "form", "legg-til") == []
        tekst = _ren(_finn(tre, "li", "notatkort")[0]["tekst"])
        assert "En linje kan ikke få en dag før notatet. Velg 05.10 eller senere." in tekst

    def test_skjemaet_for_et_nytt_notat_staar_bare_uten_kort(self, klient, demobase):
        """Svaret på spørsmål 6: ville feilet hvis aksjesiden hadde skjemaet
        for et nytt notat for en aksje som har et kort, eller hvis en tekst
        sendt dit likevel ga et kort til eller gikk tapt."""
        _notat(klient)
        tre = _tre(_side(klient, f"/aksje/{AKSJE}"))
        assert _finn(tre, "form", "nytt-notat") == []
        svar = klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-06", "tekst": "fra en gammel fane"})
        assert svar.status_code == 303
        assert len(_rader(demobase)) == 1
        assert [rad[2:4] for rad in _rader(demobase, "notatlinje")] == [("2026-10-06", "fra en gammel fane")]

    def test_valget_i_panelet_legger_til_en_linje_naar_aksjen_har_et_kort(self, klient, demobase):
        """Svaret på spørsmål 6: ville feilet hvis panelet utenfor aksjesiden
        ga et kort til for en aksje som har ett, eller ledeteksten ikke sa
        at teksten da blir en linje."""
        _notat(klient)
        (skjema,) = _finn(_tre(_side(klient, "/")), "form", "nytt-notat")
        assert "Har aksjen alt et notat, legges teksten til som en linje i kortet." in _ren(skjema["tekst"])
        svar = klient.post("/notat", data={"symbol": AKSJE, "tekst": "fra valget", "tilbake": "/"})
        assert svar.status_code == 303 and svar.headers["Location"].endswith(f"/#notatpanel-kort-{AKSJE}")
        assert len(_rader(demobase)) == 1
        assert [rad[2:4] for rad in _rader(demobase, "notatlinje")] == [(SISTE, "fra valget")]

    def test_en_linje_kan_ikke_endres(self, klient, demobase):
        """Akseptkriterium 17 (spørsmål 8): ville feilet hvis appen hadde en
        adresse som endrer én linje. Rettet 2026-12-28 (story 8.55, gruppens
        svar kl. 12:20): «Slett linja» og «Angre» har hver sin adresse, og
        prøves i test_slett_linja_8_55.py."""
        _notat(klient)
        _linje(klient)
        (linja,) = _rader(demobase, "notatlinje")
        for adresse in ("linje/endre", f"linje/{linja[0]}/slett", f"linje/{linja[0]}"):
            svar = klient.post(f"/aksje/{AKSJE}/notat/{adresse}", data={"id": linja[0], "bekreftet": "1"})
            assert svar.status_code in (404, 405), adresse
        # «Slett» med en id som ikke er kortets, sletter ingenting.
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": linja[0] + 1000, "bekreftet": "1"})
        assert svar.status_code == 303 and len(_rader(demobase)) == 1
        assert _rader(demobase, "notatlinje") == [linja]
        regler = [str(r) for r in app_modul.app.url_map.iter_rules() if "notat" in str(r)]
        assert sorted(regler) == ["/aksje/<symbol>/notat", "/aksje/<symbol>/notat/linje", "/aksje/<symbol>/notat/linje/angre", "/aksje/<symbol>/notat/linje/slett", "/aksje/<symbol>/notat/slett", "/notat"]  # fmt: skip


@pytest.fixture
def klokka(monkeypatch):
    """naa() går ett minutt fram for hvert kall, så det som skrives sist,
    også har det seneste tidspunktet."""
    tikk = iter(range(10_000))
    monkeypatch.setattr(app_modul, "naa", lambda: LAGET + timedelta(minutes=next(tikk)))


class TestDobbelPost:
    """Gruppens svar 08.12 kl. 15:27 på spørsmål 37 (GT2 og TH3 i
    gjennomgangen): et trykk med lik tekst, samme dag og samme aksje som
    kortets nyeste tekst lagrer ingenting, og gir samme svar som det første."""

    def test_et_nytt_notat_to_ganger_gir_ett_kort_uten_linje(self, klient, demobase, klokka):
        """Ville feilet hvis den andre posten av «Lagre notatet» ble en linje
        med samme tekst, eller landet et annet sted enn den første."""
        foerste = _notat(klient)
        andre = _notat(klient)
        assert len(_rader(demobase)) == 1 and _rader(demobase, "notatlinje") == []
        assert andre.headers["Location"] == foerste.headers["Location"]
        assert andre.headers["Location"].endswith(f"lagret={AKSJE}#mine-notater")
        assert _kvitteringene(_side(klient, andre.headers["Location"].split("#")[0])) == (1, 0)

    def test_lagre_og_foelg_med_to_ganger(self, klient, demobase, klokka):
        """Ville feilet hvis den andre posten av «Lagre og følg med» ga en
        linje, tok stjernen bort, eller mistet kvitteringen om stjernen."""
        foerste = _notat(klient, foelg="1")
        andre = _notat(klient, foelg="1")
        assert len(_rader(demobase)) == 1 and _rader(demobase, "notatlinje") == []
        assert _rader(demobase, "min_liste") == [(AKSJE,)]
        assert andre.headers["Location"] == foerste.headers["Location"]
        side = _ren(_tre(_side(klient, andre.headers["Location"].split("#")[0]))[0]["tekst"])
        assert "Notatet er lagret, og Brattfjell Energi har fått stjerne i Min liste." in side

    def test_valget_i_panelet_to_ganger(self, klient, demobase, klokka):
        """Ville feilet hvis den andre posten fra panelet med valg av aksje
        ga en linje, eller landet ved kortet i stedet for der den første
        landet."""
        data = {"symbol": ANNEN, "tekst": "fra panelet", "tilbake": "/", "foelg": "1"}
        foerste = klient.post("/notat", data=data)
        andre = klient.post("/notat", data=data)
        assert foerste.status_code == andre.status_code == 303
        assert andre.headers["Location"] == foerste.headers["Location"]
        assert len(_rader(demobase)) == 1 and _rader(demobase, "notatlinje") == []
        assert _rader(demobase, "min_liste") == [(ANNEN,)]

    def test_legg_til_to_ganger_gir_en_linje(self, klient, demobase, klokka):
        """Ville feilet hvis et dobbelt trykk på «Legg til» ga to like
        linjer, eller den andre posten ikke gikk tilbake til kortet."""
        _notat(klient)
        foerste = _linje(klient, tekst="  en   linje til ")
        andre = _linje(klient, tekst="en linje til")
        assert foerste.status_code == andre.status_code == 303
        assert andre.headers["Location"] == foerste.headers["Location"]
        assert andre.headers["Location"].endswith(f"#notatkort-{AKSJE}")
        assert [rad[2:4] for rad in _rader(demobase, "notatlinje")] == [(SISTE, "en linje til")]

    def test_legg_til_med_teksten_i_notatet_samme_dag(self, klient, demobase, klokka):
        """Ville feilet hvis «Legg til» med teksten og dagen til det første
        notatet ga en linje når kortet ikke har linjer."""
        _notat(klient, dag="2026-10-01", tekst="samme tekst")
        assert _linje(klient, tekst="samme tekst", dag="2026-10-01").status_code == 303
        assert _rader(demobase, "notatlinje") == []
        # En annen dag lagres.
        assert _linje(klient, tekst="samme tekst", dag="2026-10-02").status_code == 303
        assert [rad[2:4] for rad in _rader(demobase, "notatlinje")] == [("2026-10-02", "samme tekst")]

    def test_det_som_ikke_er_en_dobbel_post_lagres(self, klient, demobase, klokka):
        """Ville feilet hvis samme tekst en annen dag, en annen tekst samme
        dag, eller samme tekst som en eldre linje som ikke er den nyeste,
        ble avvist."""
        _notat(klient, dag="2026-10-01")
        for tekst, dag in (
            ("a", "2026-10-05"),
            ("a", "2026-10-06"),  # samme tekst, en annen dag
            ("b", "2026-10-06"),  # en annen tekst, samme dag
            ("a", "2026-10-06"),  # som en eldre linje, men ikke den nyeste
            ("a", "2026-10-06"),  # som den nyeste: avvises
            ("foerste teksten", "2026-10-01"),  # som notatet, men kortet har linjer
        ):
            assert _linje(klient, tekst=tekst, dag=dag).status_code == 303
        assert [rad[2:4] for rad in _rader(demobase, "notatlinje")] == [
            ("2026-10-05", "a"),
            ("2026-10-06", "a"),
            ("2026-10-06", "b"),
            ("2026-10-06", "a"),
            ("2026-10-01", "foerste teksten"),
        ]

    def test_en_gammel_fane_med_teksten_i_den_nyeste_linja(self, klient, demobase, klokka):
        """Ville feilet hvis et nytt notat fra en gammel fane, med teksten
        og dagen til kortets nyeste linje, ga en linje til."""
        _notat(klient, dag="2026-10-01")
        foerste = _notat(klient, dag="2026-10-06", tekst="fra en gammel fane")
        andre = _notat(klient, dag="2026-10-06", tekst="fra en gammel fane")
        assert andre.headers["Location"] == foerste.headers["Location"]
        assert andre.headers["Location"].endswith(f"#notatkort-{AKSJE}")
        assert len(_rader(demobase, "notatlinje")) == 1

    def test_porten_avviser_en_lik_tekst(self, lager):
        """Ville feilet hvis minneutgaven og SQLite-adapteren ikke begge sa
        LikTekst for kortets nyeste tekst samme dag, lagret noe, eller satte
        stjernen for en post som ble avvist."""
        d = date(2026, 10, 1)
        lager.skriv(AKSJE, d, "kortet", LAGET)
        with pytest.raises(LikTekst) as lik:
            lager.legg_til(AKSJE, d, "  kortet ", LAGET + timedelta(minutes=1), foelg=True)
        assert lik.value.er_linje is False and lager.kort(AKSJE).linjer == ()
        lager.legg_til(AKSJE, date(2026, 10, 6), "en linje", LAGET + timedelta(minutes=2))
        with pytest.raises(LikTekst) as lik:
            lager.legg_til(AKSJE, date(2026, 10, 6), "en  linje", LAGET + timedelta(minutes=3), foelg=True)
        assert lik.value.er_linje is True
        # Den nyeste er den som ble skrevet sist, ikke den med den seneste dagen.
        lager.legg_til(AKSJE, date(2026, 10, 2), "en tidligere dag", LAGET + timedelta(minutes=4))
        lager.legg_til(AKSJE, date(2026, 10, 6), "en linje", LAGET + timedelta(minutes=5))
        assert [x.tekst for x in lager.kort(AKSJE).linjer] == ["en linje", "en tidligere dag", "en linje"]
        if isinstance(lager, MinneNotatlager):
            assert lager.merkede == set()
        else:
            assert lager._tilkobling.execute("SELECT count(*) FROM min_liste").fetchone() == (0,)

    def test_sjekken_og_skrivingen_er_en_skrivetransaksjon(self, demobase):
        """Ville feilet hvis sjekken av den nyeste teksten ble gjort utenfor
        transaksjonen som skriver linja, eller transaksjonen ikke tok
        skrivelåsen før sjekken, så to samtidige poster begge kunne slippe
        gjennom."""
        c = sqlite3.connect(demobase, isolation_level=None)
        try:
            lager = SqliteNotatlager(c)
            lager.skriv(AKSJE, date(2026, 10, 1), "kortet", LAGET)
            setninger: list[str] = []
            c.set_trace_callback(setninger.append)
            lager.legg_til(AKSJE, date(2026, 10, 2), "en linje", LAGET)
            c.set_trace_callback(None)
            assert setninger[0] == "BEGIN IMMEDIATE" and setninger[-1] == "COMMIT", setninger
            assert sum(s.startswith(("BEGIN", "COMMIT")) for s in setninger) == 2
            inni = " ".join(setninger[1:-1])
            assert "FROM notatlinje" in inni and "INSERT INTO notatlinje" in inni
            assert inni.index("FROM notatlinje") < inni.index("INSERT INTO notatlinje")
        finally:
            c.close()


class TestRekkefoelgenPaaLinjene:
    """Gruppens svar 08.12 kl. 15:27 på spørsmål 38 (GT3 i gjennomgangen):
    linjene står i den rekkefølgen de ble skrevet, med datoen sin."""

    def test_en_linje_med_en_tidligere_dag_staar_nederst_og_synes(self, klient, demobase, klokka):
        """Ville feilet hvis en linje som legges til med «Vis dagen» på en
        tidligere dag enn de andre linjene, ikke sto nederst, ble skjult bak
        «Vis alle linjene (N)», eller mistet datoen sin."""
        _notat(klient, dag="2026-10-01")
        for i in range(1, 4):
            assert _linje(klient, tekst=f"senere {i}", dag="2026-10-08").status_code == 303
        assert _linje(klient, tekst="lagt til sist", dag="2026-10-05").status_code == 303
        for adresse, i_panelet in ((f"/aksje/{AKSJE}", False), ("/min-liste", False), ("/", True)):
            kilde = _side(klient, adresse)
            mal = kilde.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
            tre = _tre(f"<div>{mal}</div>" if i_panelet else kilde.replace(mal, ""))
            (skjult,) = _finn(tre, "details", "alle-linjer")
            assert "Vis alle linjene (4)" in _ren(skjult["tekst"]), adresse
            assert "senere 1" in skjult["tekst"] and "lagt til sist" not in skjult["tekst"], adresse
            kortet = _ren(_finn(tre, "li", "notatkort")[0]["tekst"])
            plass = [kortet.index(t) for t in ("senere 1", "senere 2", "senere 3", "lagt til sist")]
            assert plass == sorted(plass), adresse
            assert "mandag 05.10" in kortet[plass[-1] - 60 : plass[-1] + 60], adresse

    def test_kortet_det_ble_skrevet_i_sist_staar_oeverst(self, klient, demobase, klokka):
        """Ville feilet hvis kortene i Min liste og panelet sto etter dagen
        for den nyeste teksten, og ikke etter når det sist ble skrevet i
        dem, som ingressen sier."""
        _notat(klient, AKSJE, dag="2026-10-06", tekst="skrevet foerst, sen dag")
        _notat(klient, ANNEN, dag="2026-09-24", tekst="skrevet sist, tidlig dag")
        for i_panelet in (False, True):
            kort = [k["tekst"] for k in _kortene(_side(klient, "/min-liste"), i_panelet)]
            assert "skrevet sist, tidlig dag" in kort[0] and "skrevet foerst, sen dag" in kort[1]
        assert _linje(klient, AKSJE, tekst="en linje paa en tidligere dag", dag="2026-10-06").status_code == 303
        assert _linje(klient, ANNEN, tekst="saa en linje her").status_code == 303
        assert _linje(klient, AKSJE, tekst="og sist her", dag="2026-10-07").status_code == 303
        for i_panelet in (False, True):
            kort = [k["tekst"] for k in _kortene(_side(klient, "/min-liste"), i_panelet)]
            assert "skrevet foerst, sen dag" in kort[0] and "skrevet sist, tidlig dag" in kort[1]

    def test_porten_sorterer_etter_naar_det_ble_skrevet(self, lager):
        """Ville feilet hvis minneutgaven og SQLite-adapteren ga linjene
        etter dagen, eller kortene etter dagen for den nyeste teksten."""
        lager.skriv(AKSJE, date(2026, 10, 1), "a", LAGET)
        lager.skriv(ANNEN, date(2026, 10, 7), "b", LAGET + timedelta(minutes=1))
        assert [k.notat.symbol for k in lager.alle_kort()] == [ANNEN, AKSJE]
        lager.legg_til(AKSJE, date(2026, 10, 8), "sen dag", LAGET + timedelta(minutes=2))
        lager.legg_til(AKSJE, date(2026, 10, 2), "tidlig dag", LAGET + timedelta(minutes=3))
        assert [x.tekst for x in lager.kort(AKSJE).linjer] == ["sen dag", "tidlig dag"]
        assert [k.notat.symbol for k in lager.alle_kort()] == [AKSJE, ANNEN]
        lager.legg_til(ANNEN, date(2026, 10, 7), "sist", LAGET + timedelta(minutes=4))
        assert [k.notat.symbol for k in lager.alle_kort()] == [ANNEN, AKSJE]


class TestSlett:
    def test_siden_spoer_foerst_og_teller_linjene(self, klient, demobase):
        """Akseptkriterium 18: ville feilet hvis «Slett» slettet uten å
        spørre, eller siden ikke sa hvor mange linjer som slettes med
        notatet."""
        _notat(klient)
        (notat,) = _rader(demobase)
        ventet = [
            "Notatet om Brattfjell Energi fra 01.10 slettes, og det kan ikke angres.",
            "Notatet om Brattfjell Energi fra 01.10 og linja som er lagt til, slettes, og det kan ikke angres.",
            "Notatet om Brattfjell Energi fra 01.10 og de 2 linjene som er lagt til, slettes, og det kan ikke angres.",
        ]
        for setning in ventet:
            svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": notat[0]})
            assert svar.status_code == 200
            side = svar.get_data(as_text=True)
            tekst = _ren(_tre(side)[0]["tekst"])
            assert "Slett notatet?" in tekst and setning in tekst, tekst
            assert ">Slett</button>" in side and ">Avbryt</a>" in side
            assert _rader(demobase) == [notat]
            _linje(klient, tekst=f"linje etter {len(setning)}")
        assert len(_rader(demobase, "notatlinje")) == 3

    def test_slett_tar_kortet_med_linjene_og_ingen_andre(self, klient, demobase):
        """Akseptkriterium 19: ville feilet hvis linjene sto igjen etter
        «Slett», eller et annet kort ble rørt."""
        _notat(klient)
        _linje(klient)
        _linje(klient, tekst="og en til")
        _notat(klient, ANNEN, tekst="det andre kortet")
        _linje(klient, ANNEN, tekst="linja i det andre")
        (kortet,) = [rad for rad in _rader(demobase) if rad[1] == AKSJE]
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": kortet[0], "bekreftet": "1"})
        assert svar.status_code == 303
        assert [rad[1] for rad in _rader(demobase)] == [ANNEN]
        assert [rad[3] for rad in _rader(demobase, "notatlinje")] == ["linja i det andre"]


def _skjemafelt(tre: list[dict], skjema: dict) -> dict:
    return {e["attr"]["name"]: e["attr"].get("value", "") for e in tre if e["tag"] == "input" and skjema in e["over"]}


class TestLandingen:
    """Akseptkriterium 29 (gruppens svar 07.12 kl. 18:15): «Slett» og «Legg
    til» lander ved kortet."""

    @pytest.fixture
    def tre_kort(self, klient, demobase):
        _notat(klient, AKSJE, dag="2026-09-22", tekst="kort en", foelg="1")
        _notat(klient, ANNEN, dag="2026-09-24", tekst="kort to", foelg="1")
        _notat(klient, TREDJE, dag="2026-10-06", tekst="kort tre", foelg="1")
        # Rekkefølgen i Min liste og panelet: NLYS, KVST, BRFE.
        return {rad[1]: rad[0] for rad in _rader(demobase)}

    def test_legg_til_sender_til_kortet(self, klient, demobase, tre_kort):
        """Ville feilet hvis «Legg til» sendte til toppen av «Mine notater»
        eller av panelet, og ikke til kortet, eller hvis kortet ikke hadde
        ankeret."""
        for data, ventet in (
            ({"vis": "dag=2026-10-05", "dag": "2026-10-05"}, f"/aksje/{AKSJE}?dag=2026-10-05#notatkort-{AKSJE}"),
            ({"vis": "min-liste"}, f"/min-liste#notatkort-{AKSJE}"),
            ({"vis": "min-liste-alle"}, f"/min-liste?vis=alle#notatkort-{AKSJE}"),
            ({"tilbake": "/?vis=min"}, f"/?vis=min#notatpanel-kort-{AKSJE}"),
            ({"tilbake": f"/aksje/{ANNEN}", "vis": ""}, f"/aksje/{ANNEN}#notatpanel-kort-{AKSJE}"),
        ):
            svar = _linje(klient, **data)
            assert svar.status_code == 303 and svar.headers["Location"].endswith(ventet), (ventet, svar.headers)
        for adresse in (f"/aksje/{AKSJE}", "/min-liste"):
            side = _side(klient, adresse)
            utenfor = side.split('<template id="notatpanel-mal">')[0]
            assert utenfor.count(f'id="notatkort-{AKSJE}"') == 1, adresse
            mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
            # Panelet settes inn på samme side, så kortene der har ikke id.
            assert 'id="notatkort-' not in mal and f'data-notatkort="{AKSJE}"' in mal

    def test_avbryt_gaar_tilbake_til_kortet(self, klient, demobase, tre_kort):
        """Ville feilet hvis «Avbryt» på siden «Slett notatet?» gikk til
        toppen av «Mine notater» eller panelet, og ikke til kortet."""
        for data, ventet in (
            ({"vis": ""}, f"/aksje/{ANNEN}#notatkort-{ANNEN}"),
            ({"vis": "min-liste"}, f"/min-liste#notatkort-{ANNEN}"),
            ({"tilbake": "/"}, f"/#notatpanel-kort-{ANNEN}"),
        ):
            svar = klient.post(f"/aksje/{ANNEN}/notat/slett", data={"id": tre_kort[ANNEN], **data})
            assert svar.status_code == 200
            assert f'<a href="{ventet}">Avbryt</a>' in svar.get_data(as_text=True), ventet

    def test_slett_sender_dit_kortet_sto(self, klient, demobase, tre_kort):
        """Spørsmål 27 (forslaget): ville feilet hvis «Slett» sendte til
        toppen når et annet kort står der kortet sto, eller til et kort som
        ikke finnes."""

        def slett(symbol, **data):
            svar = klient.post(f"/aksje/{symbol}/notat/slett", data={"id": tre_kort[symbol], "bekreftet": "1", **data})
            assert svar.status_code == 303
            return svar.headers["Location"]

        # Det midterste: kortet under kommer på plassen.
        assert slett(ANNEN, vis="min-liste").endswith(f"/min-liste#notatkort-{AKSJE}")
        # Det nederste: kortet over er det nærmeste.
        assert slett(AKSJE, tilbake="/").endswith(f"/#notatpanel-kort-{TREDJE}")
        # Det eneste: toppen av «Mine notater».
        assert slett(TREDJE, vis="min-liste").endswith("/min-liste#mine-notater")
        assert _rader(demobase) == []

    def test_slett_paa_aksjesiden_og_det_eneste_i_panelet(self, klient, demobase, tre_kort):
        """Spørsmål 27 (forslaget): ville feilet hvis «Slett» på aksjesiden,
        der kortet er det eneste, ikke sendte til toppen av «Mine notater»,
        eller det eneste kortet i panelet ikke sendte til panelet."""
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": tre_kort[AKSJE], "bekreftet": "1", "vis": ""})
        assert svar.headers["Location"].endswith(f"/aksje/{AKSJE}#mine-notater")
        for symbol in (ANNEN, TREDJE):
            svar = klient.post(
                f"/aksje/{symbol}/notat/slett", data={"id": tre_kort[symbol], "bekreftet": "1", "tilbake": "/"}
            )
        assert svar.headers["Location"].endswith("/#notatpanel")


BREDDENE = pytest.mark.parametrize("bredde", (1366, 390))


@I_NETTLESER
class TestLandingenINettleseren:
    """Akseptkriterium 29: målt i en nettleser i 1366 og 390 px, som
    tests/test_hoppene_8_36.py. Demoen har ett kort med en linje og to kort
    uten."""

    def _mange_kort(self, klient) -> list[str]:
        """Flere kort, så kortet det gjelder står langt nede i lista."""
        side = _side(klient, "/")
        mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
        symbolene = re.findall(r'<option value="([A-Z0-9.]+)"', mal)[:8]
        for symbol in symbolene:
            klient.post("/notat", data={"symbol": symbol, "tekst": f"Notat om {symbol} fra testen", "tilbake": "/"})
        return symbolene

    @BREDDENE
    def test_legg_til_paa_aksjesiden_og_i_min_liste(self, demoen, tmp_path, bredde):  # noqa: F811
        """Ville feilet hvis kortet med den nye linja sto utenfor vinduet
        etter «Legg til» på aksjesiden eller i Min liste, i 1366 eller
        390 px."""
        self._mange_kort(demoen)
        for vis, siden in (("", f"/aksje/{AKSJE}"), ("min-liste-alle", "/min-liste?vis=alle")):
            svar = _linje(demoen, tekst="Linja fra testen av landingen", vis=vis)
            assert svar.status_code == 303 and svar.headers["Location"].endswith(f"#notatkort-{AKSJE}"), svar.headers
            velgere = {
                "kortet": f'[id="notatkort-{AKSJE}"]',
                "linja": f'[id="notatkort-{AKSJE}"] .notatlinje:last-child',
            }
            r = _hopp(demoen, tmp_path, bredde, svar.headers["Location"], velgere)
            assert r["rullet"] > 0, (siden, r)
            assert r["deler"]["kortet"][0] >= -0.5 and r["deler"]["kortet"][0] < r["hoeyde"] / 2, (siden, r)
            assert _helt_i_vinduet(r, "linja"), (siden, r)

    @BREDDENE
    def test_avbryt_og_slett_i_min_liste(self, demoen, tmp_path, bredde):  # noqa: F811
        """Ville feilet hvis kortet sto utenfor vinduet etter «Avbryt», eller
        kortet som står på plassen etter «Slett», sto utenfor vinduet."""
        self._mange_kort(demoen)
        kort = _kortene(_side(demoen, "/min-liste?vis=alle"))
        assert len(kort) >= 6
        nest_sist = kort[-2]
        symbol = nest_sist["attr"]["id"].removeprefix("notatkort-")
        tre = _tre(_side(demoen, "/min-liste?vis=alle").split('<template id="notatpanel-mal">')[0])
        skjema = next(e for e in _finn(tre, "form", "slett-notat") if any(o is not None and o.get("id") == nest_sist["attr"]["id"] for o in e["over"]))  # fmt: skip
        felt = _skjemafelt(tre, skjema)
        spoer = demoen.post(skjema["attr"]["action"], data=felt)
        avbryt = re.search(r'<a href="([^"]+)">Avbryt</a>', spoer.get_data(as_text=True)).group(1)
        assert avbryt.endswith(f"#notatkort-{symbol}")
        r = _hopp(demoen, tmp_path, bredde, avbryt, {"kortet": f'[id="notatkort-{symbol}"]'})
        assert r["rullet"] > 0 and -0.5 <= r["deler"]["kortet"][0] < r["hoeyde"] / 2, r
        svar = demoen.post(skjema["attr"]["action"], data={**felt, "bekreftet": "1"})
        naboen = kort[-1]["attr"]["id"]
        assert svar.status_code == 303 and svar.headers["Location"].endswith(f"#{naboen}"), svar.headers
        r = _hopp(demoen, tmp_path, bredde, svar.headers["Location"], {"kortet": f'[id="{naboen}"]', "borte": f'[id="notatkort-{symbol}"]'})  # fmt: skip
        assert r["deler"]["borte"] is None and r["rullet"] > 0, r
        assert -0.5 <= r["deler"]["kortet"][0] < r["hoeyde"] - 50, r

    def test_legg_til_og_slett_i_panelet(self, demoen, tmp_path):  # noqa: F811
        """Ville feilet hvis panelet ikke sto åpent med kortet i vinduet
        etter «Legg til» eller «Slett» i panelet, ved 1366 px. Under 1056 px
        har siden ikke panelet: knappen går til Min liste (testene over)."""
        symbolene = self._mange_kort(demoen)
        maalet = symbolene[0]  # skrevet først, så kortet står langt nede
        svar = _linje(demoen, maalet, tekst="Linja fra panelet i testen", tilbake="/")
        assert svar.status_code == 303 and svar.headers["Location"].endswith(f"/#notatpanel-kort-{maalet}")
        maal = r"""
        await vent(400);
        const boks = (v) => { const el = document.querySelector(v); if (!el) return null;
                              const b = el.getBoundingClientRect(); return [b.top, b.bottom, b.left, b.right]; };
        ferdig({anker: location.hash, aapent: document.documentElement.classList.contains("notatpanel-aapent"),
                skjult: document.getElementById("notatpanel").hidden, panelet: boks("#notatpanel"),
                kortet: boks('#notatpanel [data-notatkort="%(kort)s"]'),
                linja: boks('#notatpanel [data-notatkort="%(kort)s"] .notatlinje:last-child'),
                foerste: boks("#notatpanel .notatliste > li"), hoeyde: innerHeight});
        """
        r = _kjoer(
            _side(demoen, "/"),
            tmp_path,
            1366,
            f'location.href = "neste.html#notatpanel-kort-{maalet}";',
            neste=(_side(demoen, "/"), maal % {"kort": maalet}),
        )
        assert r["aapent"] and not r["skjult"], r
        # Panelet har rullet: det første kortet står over kanten, og kortet
        # med den nye linja står i vinduet.
        assert r["foerste"][0] < r["kortet"][0], r
        assert r["panelet"][0] - 0.5 <= r["kortet"][0] < r["hoeyde"] / 2, r
        assert r["linja"] is not None and r["linja"][1] <= r["hoeyde"] + 0.5, r
        # «Slett»: kortet som står på plassen.
        kort = _kortene(_side(demoen, "/"), i_panelet=True)
        rekke = [k["attr"]["data-notatkort"] for k in kort]
        naboen = (
            rekke[rekke.index(maalet) + 1] if rekke.index(maalet) + 1 < len(rekke) else rekke[rekke.index(maalet) - 1]
        )
        c = sqlite3.connect(_ikke_under_data(demo_sti()))
        (notat_id,) = c.execute("SELECT id FROM notat WHERE symbol = ?", (maalet,)).fetchone()
        c.close()
        svar = demoen.post(f"/aksje/{maalet}/notat/slett", data={"id": notat_id, "bekreftet": "1", "tilbake": "/"})
        assert svar.status_code == 303 and svar.headers["Location"].endswith(f"/#notatpanel-kort-{naboen}")
        r = _kjoer(
            _side(demoen, "/"),
            tmp_path,
            1366,
            f'location.href = "neste.html#notatpanel-kort-{naboen}";',
            neste=(_side(demoen, "/"), maal % {"kort": naboen}),
        )
        assert r["aapent"] and r["panelet"][0] - 0.5 <= r["kortet"][0] < r["hoeyde"] - 50, r


# --- Porten, demoen og dokumentene -------------------------------------------


@pytest.fixture(params=["minne", "sqlite"])
def lager(request, demomal, tmp_path):
    if request.param == "minne":
        yield MinneNotatlager([AKSJE, ANNEN])
        return
    sti = _ikke_under_data(tmp_path / "porten" / "demo.db")
    sti.parent.mkdir()
    shutil.copy(demomal, sti)
    c = sqlite3.connect(sti, isolation_level=None)
    c.execute("DELETE FROM notat")
    c.execute("DELETE FROM min_liste")
    yield SqliteNotatlager(c)
    c.close()


class TestPorten:
    def test_kortet_linjene_og_slettingen(self, lager):
        """«Testene»: ville feilet hvis minneutgaven og SQLite-adapteren
        hadde ulik kontrakt for kortet, linjene og slettingen."""
        d = date(2026, 10, 1)
        assert lager.kort(AKSJE) is None and lager.alle_kort() == []
        notat = lager.skriv(AKSJE, d, "  det   foerste ", LAGET)
        assert notat.tekst == "det foerste"
        with pytest.raises(UgyldigNotat):
            lager.skriv(AKSJE, date(2026, 10, 2), "et kort til", LAGET)
        with pytest.raises(UgyldigNotat):
            lager.legg_til(ANNEN, d, "uten kort", LAGET)
        with pytest.raises(UgyldigNotat):
            lager.legg_til(AKSJE, date(2026, 9, 30), "foer notatet", LAGET)
        with pytest.raises(UgyldigNotat):
            lager.legg_til(AKSJE, d, " ", LAGET)
        with pytest.raises(UgyldigNotat):
            lager.legg_til(AKSJE, d, "x" * (MAKS_TEGN + 1), LAGET)
        senere = lager.legg_til(AKSJE, date(2026, 10, 6), " senere ", LAGET)
        samme = lager.legg_til(AKSJE, d, "samme dag", LAGET)
        assert senere.tekst == "senere" and senere.notat == notat.id
        kortet = lager.kort(AKSJE)
        # Rettet 2026-12-08 (gruppens svar kl. 15:27 på spørsmål 38): linjene står i den rekkefølgen
        # de ble skrevet, ikke etter dagen, og kortet det ble skrevet i sist, står først.
        assert kortet.notat == notat and [linje.tekst for linje in kortet.linjer] == ["senere", "samme dag"]
        annet = lager.skriv(ANNEN, date(2026, 10, 2), "det andre", LAGET + timedelta(minutes=1))
        assert [k.notat.symbol for k in lager.alle_kort()] == [ANNEN, AKSJE]
        assert lager.slett(ANNEN, notat.id) is False and lager.slett(AKSJE, samme.id + 1000) is False
        assert lager.slett(AKSJE, notat.id) is True
        assert lager.kort(AKSJE) is None and [k.notat for k in lager.alle_kort()] == [annet]
        # Et nytt kort på aksjen begynner uten linjene fra det gamle.
        nytt = lager.skriv(AKSJE, date(2026, 10, 7), "paa nytt", LAGET)
        assert lager.kort(AKSJE).linjer == () and nytt.dato == date(2026, 10, 7)

    def test_foelg_gir_stjerne(self, lager):
        """Del B: ville feilet hvis foelg=True ikke ga stjernen, eller ga
        den uten at det ble bedt om."""
        lager.skriv(AKSJE, date(2026, 10, 1), "uten", LAGET)
        lager.skriv(ANNEN, date(2026, 10, 1), "med", LAGET, foelg=True)
        if isinstance(lager, MinneNotatlager):
            assert lager.merkede == {ANNEN}
        else:
            assert lager._tilkobling.execute("SELECT symbol FROM min_liste").fetchall() == [(ANNEN,)]

    def test_foelg_gir_stjerne_ogsaa_for_en_linje(self, lager):
        """Gjennomgangen 08.12 (GT1): ville feilet hvis en linje med
        foelg=True ikke ga stjernen, eller en linje uten ga den."""
        d = date(2026, 10, 1)
        lager.skriv(AKSJE, d, "kortet", LAGET)
        lager.skriv(ANNEN, d, "det andre kortet", LAGET)
        lager.legg_til(ANNEN, d, "uten", LAGET)
        linje = lager.legg_til(AKSJE, d, " med ", LAGET, foelg=True)
        assert linje.tekst == "med" and [x.tekst for x in lager.kort(AKSJE).linjer] == ["med"]
        if isinstance(lager, MinneNotatlager):
            assert lager.merkede == {AKSJE}
        else:
            assert lager._tilkobling.execute("SELECT symbol FROM min_liste").fetchall() == [(AKSJE,)]


class TestDemoen:
    def test_demoen_har_ett_kort_med_en_linje(self, demomal):
        """Svaret på spørsmål 18: ville feilet hvis de to eksemplene på samme
        aksje sto som to kort, eller demoen manglet et kort uten linjer."""
        kort = _alt(demomal, "notat")
        linjer = _alt(demomal, "notatlinje")
        assert sorted(rad[1] for rad in kort) == [AKSJE, ANNEN, TREDJE]
        (linja,) = linjer
        (foerste,) = [rad for rad in kort if rad[1] == AKSJE]
        assert linja[1] == foerste[0] and (foerste[2], linja[2]) == ("2026-09-22", "2026-10-01")
        assert all(rad[3].startswith("Eksempel: ") for rad in kort) and linja[3].startswith("Eksempel: ")
        assert not any("kjøp" in rad[3] or "salg" in rad[3] for rad in [*kort, *linjer])


class TestDokumentene:
    def test_experience_beskriver_kortet(self):
        """Akseptkriterium 31: ville feilet hvis EXPERIENCE.md fortsatt
        nevnte «Noter et tenkt kjøp», eller ikke beskrev kortet."""
        (fil,) = (ROT / "_bmad-output").rglob("EXPERIENCE.md")
        tekst = fil.read_text(encoding="utf-8")
        assert "Noter et tenkt kjøp" not in tekst and "Noter et tenkt salg" not in tekst
        for ordet in ("«Legg til»", "«Signalet nå:»", "«Lagre og følg med»", "Ett kort per aksje"):
            assert ordet in tekst, ordet
        assert "*Lagt til 2026-12-08 (story 8.37b" in tekst

    def test_regel_22_nevner_den_nye_tabellen(self):
        """Svaret på spørsmål 14: ville feilet hvis regel 22 ikke sa at
        webserveren skriver tabellen fra 0017."""
        tekst = (ROT / "CLAUDE.md").read_text(encoding="utf-8")
        regel = tekst.split("22. **En gren bruker bare testbaser.**", 1)[1].split("\n23. ", 1)[0]
        assert "Lagt til 2026-12-08 (story 8.37b" in regel
        assert "`notatlinje`" in regel and "`0017_notatlinje.sql`" in regel and "`tenkt_kjoep`" in regel

    def test_hjelpen_og_prd_en_beskriver_kortet(self):
        """«Det som følger med»: ville feilet hvis hjelpen eller FR-208 ikke
        beskrev kortet, eller hjelpen fortsatt hadde beskjeden om tenkt kjøp
        og salg (svaret 08.12 kl. 11:58 på spørsmål 28)."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        del_ = hjelp.split("Hva er «Mine notater»?", 1)[1].split("\n## ", 1)[0]
        for ordet in ("«Legg til»", "«Signalet nå:»", "«Lagre og følg med»", "ett kort"):
            assert ordet in del_, ordet
        assert "tenkt kjøp" not in del_.lower() and "tenkt salg" not in del_.lower()
        (prd,) = (ROT / "_bmad-output" / "planning-artifacts").rglob("prd.md")
        krav = prd.read_text(encoding="utf-8").split("#### FR-208", 1)[1].split("#### FR-209", 1)[0]
        for ordet in ("«Legg til»", "«Signalet nå:»", "«Lagre og følg med»"):
            assert ordet in krav, ordet
        logg = (prd.parent / "prd-endringslogg.md").read_text(encoding="utf-8")
        assert "FR-208" in logg.split("Endringer etter 12.11", 1)[1]
