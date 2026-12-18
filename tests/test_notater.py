"""Story 8.21: egne notater på aksjesiden - AD-3, AD-7, AD-10, AD-16, NFR-06,
NFR-08 (gruppens svar 10.11 kl. 14:32).

Spesifikasjonen er spec-8-21-egne-notater-paa-aksjesiden.md, med delene A-D.
Testbasene ligger i tmp_path (conftest.py, regel 22), og ingen test gjør
nettkall (AD-8).
"""

import re
import shutil
import sqlite3
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
import lagring_sqlite
from conftest import uten_fra
from etterpaa import INDEKSEN_MANGLER_DAGEN, INGEN_INDEKS, INGEN_KURS_PAA_NOTATDAGEN, bygg_etterpaa, endring
from kursdata import Kursrad
from lagring_sqlite import SqliteNotatlager, aapne_base, demo_sti
from notater import MAKS_TEGN, MinneNotatlager, Notat, Notatlager, UgyldigNotat, rens
from vurderingsdata import Grunn, Vurdering

ROT = Path(__file__).resolve().parents[1]
LAGET = datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc)
# Demobasen har kurser fra 02.01 til fredag 09.10 (demo.py).
SISTE = date(2026, 10, 9)
TIDLIGERE = date(2026, 10, 1)
AKSJE = "BRFE"
ANNEN = "KVST"


@pytest.fixture(scope="module")
def demomal(tmp_path_factory):
    """Demobasen slik demokommandoen lager den, med eksemplene (tillegg 2)."""
    sti = tmp_path_factory.mktemp("demomal") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture(scope="module")
def mal(demomal, tmp_path_factory):
    """Demobasen uten eksemplene, så testene begynner uten notater.
    Triggeren i 0012 sletter de tenkte kjøpene med notatene."""
    sti = tmp_path_factory.mktemp("tommal") / "demo.db"
    shutil.copy(demomal, sti)
    c = sqlite3.connect(sti)
    c.execute("DELETE FROM notat")
    c.commit()
    c.close()
    return sti


@pytest.fixture
def demobase(mal):
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mal, sti)
    return sti


@pytest.fixture
def klient(demobase, monkeypatch):
    """Demoen, med bryteren på, som brukeren starter den."""
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: LAGET)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _rader(sti: Path, tabell: str = "notat") -> list:
    c = sqlite3.connect(sti)
    try:
        return c.execute(f"SELECT * FROM {tabell} ORDER BY rowid").fetchall()
    finally:
        c.close()


def _alle_andre_tabeller(sti: Path) -> dict:
    c = sqlite3.connect(sti)
    try:
        navn = [n for (n,) in c.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name <> 'notat'")]
        return {n: c.execute(f"SELECT * FROM {n} ORDER BY rowid").fetchall() for n in navn}
    finally:
        c.close()


def _delen(side: str) -> str:
    start = side.index('<section class="notater"')
    return side[start : side.index("</section>", start)]


def _tekst(html: str) -> str:
    # Bare vanlige mellomrom og linjeskift, så det harde mellomrommet foran %
    # står (regel 21).
    return re.sub(r"[ \t\r\n]+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def _vurdering(trend: int, bevegelse: int, interesse: int, kurs: float = 100.0) -> Vurdering:
    sjekker = (trend, bevegelse, interesse)
    utslag = [v for v in sjekker if v]
    retning = (
        "Ingen"
        if not utslag
        else "Positiv"
        if all(v > 0 for v in utslag)
        else "Negativ"
        if all(v < 0 for v in utslag)
        else "Blandet"
    )
    return Vurdering(
        styrke=sum(abs(v) for v in sjekker),
        retning=retning,
        trend=trend,
        bevegelse=bevegelse,
        interesse=interesse,
        slutt=kurs,
        justert_slutt=kurs,
        trend_avvik=0.0,
        dagens_endring=0.0,
        standardavvik=0.01,
        volumforhold=1.0 if interesse == 0 else 2.0,
    )


# --- A) Tabellen notat og porten ---------------------------------------------


class TestTabellen:
    def test_notatet_overlever_en_omstart(self, mal, tmp_path):
        """Ville feilet hvis notatet ikke sto i basen, eller en ny
        tilkobling (en omstart) ikke så det."""
        sti = tmp_path / "demo.db"
        shutil.copy(mal, sti)
        t = aapne_base(sti, kjoer_migrasjoner=False)
        SqliteNotatlager(t).skriv(AKSJE, TIDLIGERE, "Første notat", LAGET)
        t.close()
        t = aapne_base(sti, kjoer_migrasjoner=False)
        try:
            (notat,) = SqliteNotatlager(t).notater(AKSJE)
        finally:
            t.close()
        assert (notat.symbol, notat.dato, notat.tekst, notat.laget) == (AKSJE, TIDLIGERE, "Første notat", LAGET)

    @pytest.mark.parametrize(
        "verdier",
        [
            ("UKJENT", "2026-10-01", "x"),
            (AKSJE, "2026-10-01", ""),
            (AKSJE, "2026-10-01", "   "),
            (AKSJE, "2026-10-01", "x" * (MAKS_TEGN + 1)),
            (AKSJE, "01.10.2026", "x"),
            (AKSJE, "2026-10-1", "x"),
            # Gjennomgangen (BH4): en dato som ikke finnes, og et tidspunkt som
            # ikke kan leses.
            (AKSJE, "2026-13-45", "x"),
            (AKSJE, "2026-02-30", "x"),
            (AKSJE, "2026-10-01", "x", "x"),
        ],
    )
    def test_tabellen_avviser(self, mal, tmp_path, verdier):
        """Ville feilet hvis tabellen godtok et ukjent symbol, en tom tekst,
        over 280 tegn, en dato som ikke finnes eller er på en annen form enn
        ÅÅÅÅ-MM-DD, eller et tidspunkt som ikke kan leses. Hver rad er gyldig
        utenom den ene verdien."""
        if len(verdier) == 3:
            verdier = (*verdier, LAGET.isoformat())
        sti = tmp_path / "demo.db"
        shutil.copy(mal, sti)
        t = sqlite3.connect(sti)
        try:
            with pytest.raises(sqlite3.IntegrityError):
                t.execute("INSERT INTO notat (symbol, dato, tekst, laget) VALUES (?, ?, ?, ?)", verdier)
        finally:
            t.close()

    def test_en_gyldig_rad_godtas(self, mal, tmp_path):
        """Ville feilet hvis CHECK-ene avviste en gyldig rad, så testen over
        bare viste at alt avvises."""
        sti = tmp_path / "demo.db"
        shutil.copy(mal, sti)
        t = sqlite3.connect(sti)
        try:
            t.execute(
                "INSERT INTO notat (symbol, dato, tekst, laget) VALUES (?, ?, ?, ?)",
                (AKSJE, "2026-10-01", "x", LAGET.isoformat()),
            )
        finally:
            t.close()

    def test_280_tegn_er_lov(self, mal, tmp_path):
        """Ville feilet hvis grensen i 0012 var lavere enn MAKS_TEGN."""
        sti = tmp_path / "demo.db"
        shutil.copy(mal, sti)
        t = aapne_base(sti, kjoer_migrasjoner=False)
        try:
            assert len(SqliteNotatlager(t).skriv(AKSJE, SISTE, "x" * MAKS_TEGN, LAGET).tekst) == MAKS_TEGN
        finally:
            t.close()

    def test_0012_lager_bare_notat(self):
        """AD-16: ville feilet hvis migrasjonen endret en tabell eller
        trigger som finnes."""
        sql = (ROT / "src" / "migrasjoner" / "0012_notat.sql").read_text(encoding="utf-8")
        setninger = [s for s in re.findall(r"^(CREATE|ALTER|DROP|INSERT|UPDATE|DELETE)\b.*$", sql, re.M)]
        assert setninger and all(s == "CREATE" for s in setninger)
        # Tillegget kl. 14:44: også de tenkte kjøpene og bryteren «Notater».
        assert set(re.findall(r"^CREATE (?:UNIQUE )?(?:TABLE|INDEX|TRIGGER) (\w+)", sql, re.M)) == {
            "notat",
            "notat_symbol",
            "notat_kjent_aksje_insert",
            "notat_kjent_aksje_update",
            "tenkt_kjoep",
            "tenkt_kjoep_ett_aapent",
            "tenkt_kjoep_notat_insert",
            "tenkt_kjoep_notat_update",
            "notat_slett_tenkt_kjoep",
            "notatvalg",
        }


@pytest.fixture(params=["minne", "sqlite"])
def lager(request, mal, tmp_path):
    """Samme kontrakt for begge adapterne (AD-3)."""
    if request.param == "minne":
        yield MinneNotatlager([AKSJE, ANNEN])
        return
    sti = tmp_path / "demo.db"
    shutil.copy(mal, sti)
    t = aapne_base(sti, kjoer_migrasjoner=False)
    yield SqliteNotatlager(t)
    t.close()


class TestPorten:
    def test_er_porten(self, lager):
        assert isinstance(lager, Notatlager)

    def test_nyeste_notatdag_foerst(self, lager):
        """Spørsmål 1: ville feilet hvis notatene sto i en annen rekkefølge.
        Rettet 2026-12-08 (story 8.37b): en aksje har ett kort, så de senere tekstene er
        linjer i kortet, den eldste først, og et kort til avvises."""
        lager.skriv(AKSJE, TIDLIGERE, "eldst", LAGET)
        with pytest.raises(UgyldigNotat):
            lager.skriv(AKSJE, SISTE, "et kort til", LAGET)
        lager.legg_til(AKSJE, SISTE, "nyest, lagret sist", LAGET.replace(hour=13))
        lager.legg_til(AKSJE, SISTE, "nyest", LAGET)
        assert [n.tekst for n in lager.notater(AKSJE)] == ["eldst"]
        assert [linje.tekst for linje in lager.kort(AKSJE).linjer] == ["nyest", "nyest, lagret sist"]

    def test_slett_sletter_ikke_for_en_annen_aksje(self, lager):
        """Ville feilet hvis slett kunne slette et notat for en annen aksje."""
        notat = lager.skriv(AKSJE, SISTE, "mitt", LAGET)
        assert lager.slett(ANNEN, notat.id) is False
        assert [n.tekst for n in lager.notater(AKSJE)] == ["mitt"]
        assert lager.slett(AKSJE, notat.id) is True
        assert lager.notater(AKSJE) == []
        assert lager.slett(AKSJE, notat.id) is False

    def test_ukjent_aksje_avvises(self, lager):
        with pytest.raises(UgyldigNotat):
            lager.skriv("UKJENT", SISTE, "x", LAGET)

    def test_teksten_renskes(self, lager):
        """Spørsmål 2: ville feilet hvis mellomrom og linjeskift ble lagret."""
        assert lager.skriv(AKSJE, SISTE, "  to\n\nlinjer  ", LAGET).tekst == "to linjer"


class TestRens:
    # Gjennomgangen (BH9, ECH5): også bare tegn uten bredde.
    @pytest.mark.parametrize("tekst", ["", "   ", "\n\t", "\u200b", "\u200b \u2060", "x" * (MAKS_TEGN + 1), None, 5])
    def test_avviser(self, tekst):
        with pytest.raises(UgyldigNotat):
            rens(tekst)

    def test_grensen_gjelder_teksten_etter_rensingen(self):
        assert rens("  " + "x" * MAKS_TEGN + "  ") == "x" * MAKS_TEGN


def test_en_aksje_som_er_tatt_ut_faar_ikke_nye_notater(mal, tmp_path):
    """Spørsmål 10: ville feilet hvis en aksje som er tatt ut, fikk nye notater."""
    sti = tmp_path / "demo.db"
    shutil.copy(mal, sti)
    t = aapne_base(sti, kjoer_migrasjoner=False)
    try:
        t.execute("UPDATE aksje SET ut = ? WHERE symbol = ?", (SISTE.isoformat(), AKSJE))
        t.commit()
        with pytest.raises(UgyldigNotat):
            SqliteNotatlager(t).skriv(AKSJE, TIDLIGERE, "x", LAGET)
    finally:
        t.close()


# --- B) Skjemaet og slettingen på aksjesiden ---------------------------------


class TestSkjemaet:
    @pytest.mark.parametrize(
        "adresse, dag", [(f"/aksje/{AKSJE}", SISTE), (f"/aksje/{AKSJE}?dag=2026-10-01", TIDLIGERE)]
    )
    def test_notatet_faar_dagen_siden_viser(self, klient, demobase, adresse, dag):
        """Spørsmål 3: ville feilet hvis notatet fikk en annen dag enn siden
        viste, eller skjemaet ikke sa dagen."""
        side = klient.get(adresse).data.decode("utf-8")
        skjemadag = re.search(r'<form class="nytt-notat".*?name="dag" value="([0-9-]+)"', side, re.S).group(1)
        assert skjemadag == dag.isoformat()
        assert "Notatet får datoen" in _tekst(_delen(side))
        vis = re.search(r'<form class="nytt-notat".*?name="vis" value="([^"]*)"', side, re.S).group(1)
        svar = klient.post(f"/aksje/{AKSJE}/notat", data={"dag": skjemadag, "vis": vis, "tekst": "Et notat"})
        assert svar.status_code == 303
        # Rettet 2026-12-08 (story 8.37b): med kvitteringen «Notatet er lagret.» (lagret=<symbol>).
        assert svar.headers["Location"] == adresse + ("&" if "?" in adresse else "?") + f"lagret={AKSJE}#mine-notater"
        assert [(s, d, t) for _, s, d, t, _ in _rader(demobase)] == [(AKSJE, dag.isoformat(), "Et notat")]

    @pytest.mark.parametrize(
        "data",
        [
            {"dag": "2026-10-03", "tekst": "lørdag"},
            {"dag": "2026-10-12", "tekst": "etter siste kurs"},
            {"dag": "2025-12-31", "tekst": "før første kurs"},
            {"dag": "2026-13-01", "tekst": "ingen dato"},
            {"dag": "", "tekst": "uten dag"},
            {"tekst": "uten dag"},
            {"dag": "2026-10-09", "tekst": ""},
            {"dag": "2026-10-09", "tekst": "x" * (MAKS_TEGN + 1)},
        ],
    )
    def test_avvist_skjema_skriver_ingenting(self, klient, demobase, data):
        """Ville feilet hvis en dag uten kurs for aksjen, en tom tekst eller
        en for lang tekst ble godtatt."""
        assert klient.post(f"/aksje/{AKSJE}/notat", data=data).status_code == 400
        assert _rader(demobase) == []

    def test_ukjent_aksje_gir_404(self, klient, demobase):
        assert klient.post("/aksje/UKJENT/notat", data={"dag": "2026-10-09", "tekst": "x"}).status_code == 404
        assert _rader(demobase) == []

    def test_en_annen_side_kan_ikke_skrive_eller_slette(self, klient, demobase):
        """Ville feilet hvis en annen side kunne skrive eller slette."""
        ond = {"Origin": "http://ond.example"}
        data = {"dag": "2026-10-09", "tekst": "x"}
        assert klient.post(f"/aksje/{AKSJE}/notat", data=data, headers=ond).status_code == 403
        assert _rader(demobase) == []
        assert (
            klient.post(f"/aksje/{AKSJE}/notat", data=data, headers={"Origin": "http://localhost"}).status_code == 303
        )
        (rad,) = _rader(demobase)
        assert (
            klient.post(f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": rad[0]}, headers=ond).status_code
            == 403
        )
        assert len(_rader(demobase)) == 1

    def test_get_endrer_ingenting_og_post_bare_notat(self, klient, demobase):
        """AD-3: ville feilet hvis en GET endret noe, eller skjemaet skrev en
        annen tabell enn notat."""
        foer = _alle_andre_tabeller(demobase)
        klient.get(f"/aksje/{AKSJE}")
        assert _rader(demobase) == []
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "x"})
        (rad,) = _rader(demobase)
        klient.post(f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": rad[0]})
        assert _alle_andre_tabeller(demobase) == foer

    def test_slett_sender_tilbake_til_samme_dag(self, klient, demobase):
        """Spørsmål 7: ville feilet hvis notatet ikke ble slettet, eller et
        notat for en annen aksje kunne slettes fra denne siden."""
        klient.post(f"/aksje/{ANNEN}/notat", data={"dag": "2026-10-09", "tekst": "annen"})
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "mitt"})
        annen_id, mitt_id = (rad[0] for rad in _rader(demobase))
        assert klient.post(f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": annen_id}).status_code == 303
        assert len(_rader(demobase)) == 2
        svar = klient.post(
            f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": mitt_id, "vis": "dag=2026-10-01"}
        )
        assert svar.headers["Location"] == f"/aksje/{AKSJE}?dag=2026-10-01#mine-notater"
        assert [rad[3] for rad in _rader(demobase)] == ["annen"]

    # Gjennomgangen (BH3, ECH3): også en id SQLite ikke kan ta.
    @pytest.mark.parametrize("notat_id", ["", "x", "-1", "1.0", "²", "9" * 30])
    def test_slett_med_ugyldig_id_gir_400(self, klient, demobase, notat_id):
        assert klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": notat_id}).status_code == 400

    def test_virker_i_den_ekte_versjonen(self, tmp_path, monkeypatch):
        """Ville feilet hvis notatene bare virket i demoen."""
        from test_fetch_prices import OEYEBLIKK_22_09, kjoer_23

        raa, base = tmp_path / "raa", tmp_path / "db" / "ose.db"
        kjoer_23(raa, base, OEYEBLIKK_22_09)
        monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
        monkeypatch.delenv(app_modul.I_DEMO, raising=False)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 9, 23, 12, 0).astimezone())
        k = app_modul.app.test_client()
        side = k.get("/aksje/EQNR").data.decode("utf-8")
        dag = re.search(r'<form class="nytt-notat".*?name="dag" value="([0-9-]+)"', side, re.S).group(1)
        assert k.post("/aksje/EQNR/notat", data={"dag": dag, "tekst": "ekte"}).status_code == 303
        assert "ekte" in _tekst(_delen(k.get("/aksje/EQNR").data.decode("utf-8")))


# --- C) «Etterpå» under hvert notat ------------------------------------------


def _serie(*dager_og_kurser) -> list[Kursrad]:
    return [Kursrad(dato=d, slutt=s, justert_slutt=j, volum=1000) for d, s, j in dager_og_kurser]


D1, D2, D3 = date(2026, 10, 5), date(2026, 10, 6), date(2026, 10, 7)


class TestEtterpaa:
    def test_endringen_er_paa_justert_kurs(self):
        """FR-101: ville feilet hvis endringen var regnet på sluttkursen i
        stedet for den justerte."""
        serie = _serie((D1, 100.0, 80.0), (D2, 100.0, 90.0), (D3, 100.0, 88.0))
        etter = bygg_etterpaa(Notat(1, AKSJE, D1, "x", LAGET), serie, {D1: 200.0, D3: 210.0}, {}, D3, 2)
        assert etter.siste == D3
        assert etter.aksjen == pytest.approx(10.0)
        assert etter.indeksen == pytest.approx(5.0)
        assert endring({D1: 80.0, D3: 88.0}, D1, D3) == pytest.approx(10.0)

    def test_signalet_leses_og_regnes_aldri(self):
        """AD-7: ville feilet hvis «Etterpå» regnet signalet på nytt i stedet
        for å vise det som er lagret. Kursene her ville aldri gitt 3 av 3."""
        lagret = _vurdering(1, 1, 1)
        serie = _serie((D1, 100.0, 100.0), (D2, 100.0, 100.0), (D3, 100.0, 100.0))
        etter = bygg_etterpaa(
            Notat(1, AKSJE, D1, "x", LAGET), serie, None, {D1: lagret, D3: Grunn.SYMBOL_FEILET}, D3, 2
        )
        assert etter.paa_dagen.vurdering is lagret
        assert etter.paa_siste.vurdering is None and etter.paa_siste.tekst == "hentingen feilet"

    def test_notatdagen_er_siste_dag(self):
        """Spørsmål 5: ville feilet hvis siden viste en endring når det ikke
        finnes en dag med kurs etter notatdagen."""
        serie = _serie((D1, 100.0, 100.0), (D2, 100.0, 100.0))
        etter = bygg_etterpaa(Notat(1, AKSJE, D2, "x", LAGET), serie, {D2: 1.0}, {}, D3, 2)
        assert (etter.siste, etter.aksjen, etter.indeksen, etter.paa_siste) == (None, None, None, None)

    def test_grunnene_naar_en_kurs_mangler(self):
        """NFR-08: ville feilet hvis en manglende kurs ga et tall, ikke «–»
        med grunnen."""
        serie = _serie((D2, 100.0, 100.0), (D3, 100.0, 110.0))
        uten_dagen = bygg_etterpaa(Notat(1, AKSJE, D1, "x", LAGET), serie, {D1: 1.0, D3: 1.0}, {}, D3, 2)
        assert (uten_dagen.aksjen, uten_dagen.aksjen_grunn) == (None, INGEN_KURS_PAA_NOTATDAGEN)
        mangler = bygg_etterpaa(Notat(1, AKSJE, D2, "x", LAGET), serie, {D2: 1.0}, {}, D3, 2)
        assert (mangler.aksjen, mangler.indeksen, mangler.indeksen_grunn) == (
            pytest.approx(10.0),
            None,
            INDEKSEN_MANGLER_DAGEN,
        )
        uten_indeks = bygg_etterpaa(Notat(1, AKSJE, D2, "x", LAGET), serie, None, {}, D3, 2)
        assert uten_indeks.indeksen_grunn == INGEN_INDEKS

    def test_uten_vurderingene_staar_ingen_signal(self):
        """Ville feilet hvis vurderinger som ikke kunne leses, ble vist som
        «ikke vurdert»."""
        serie = _serie((D1, 100.0, 100.0), (D2, 100.0, 100.0))
        etter = bygg_etterpaa(Notat(1, AKSJE, D1, "x", LAGET), serie, None, None, D3, 2)
        assert etter.paa_dagen is None and etter.paa_siste is None


# Spørsmål 6: ord som sier at et notat traff eller bommet, eller som er råd.
# Tillegget kl. 14:44: også gevinst, tap og vant. Story 8.37a: knappene for
# kjøp og salg ved et notat er tatt bort, så ordene har ikke lenger et unntak.
ORDENE = (
    "riktig",
    "galt",
    "feil",
    "traff",
    "bom",
    "kjøp",
    "kjøpe",
    "selg",
    "selge",
    "bør",
    "gevinst",
    "tap",
    "vant",
)


def _uten_navnene(tekst: str) -> str:
    """Story 8.37a: teksten som den er. Før tok den bort navnet på knappene
    for kjøp og salg, som er tatt bort."""
    return tekst


class TestSiden:
    def test_etterpaa_paa_siden(self, klient, demobase):
        """Spørsmål 4: ville feilet hvis siden ikke viste endringen i aksjen
        og hovedindeksen og signalet for de to dagene. Rettet 2026-12-08 (story 8.37b):
        signalet for notatdagen står ved notatet, og signalet for siste dag
        etter «Signalet nå:»."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "Notatet"})
        tekst = _tekst(_delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")))
        assert "Etterpå" in tekst
        assert re.search(r"Aksjen fra torsdag 01\.10 til fredag 09\.10: [+-]?[0-9]+,[0-9]{2} %", tekst)
        assert re.search(r"Hovedindeksen \(DEMIX\) samme dager: [+-]?[0-9]+,[0-9]{2} %", tekst)
        assert re.search(r"torsdag 01\.10 .*? [0-3] av 3 Notatet", tekst)
        assert re.search(r"Signalet nå: .* [0-3] av 3", tekst)

    def test_samme_tall_som_basen(self, klient, demobase):
        """Ville feilet hvis endringen på siden ikke var regnet fra kolonnen
        justert_slutt i basen på de to dagene. Demoen har justert lik slutt
        (gjennomgangen, VG2), så justert mot ujustert kurs dekkes av
        test_endringen_er_paa_justert_kurs."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "Notatet"})
        c = sqlite3.connect(demobase)
        try:
            fra, til = (
                c.execute("SELECT justert_slutt FROM kurs WHERE symbol = ? AND dato = ?", (AKSJE, d)).fetchone()[0]
                for d in ("2026-10-01", "2026-10-09")
            )
        finally:
            c.close()
        forventet = app_modul.tall((til - fra) / fra * 100, "endring")
        assert f"til fredag 09.10: {forventet}" in _tekst(_delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")))

    def test_ingen_ord_om_riktig_eller_galt_og_ingen_raad(self, klient, demobase):
        """NFR-06: ville feilet hvis delen brukte et av ordene i spørsmål 6.
        Notatet selv er brukerens tekst og telles ikke."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "NOTATTEKST"})
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "NOTATTEKST"})
        tekst = _tekst(_delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8"))).replace("NOTATTEKST", "")
        tekst = _uten_navnene(tekst)
        for ord_ in ORDENE:
            assert not re.search(rf"\b{ord_}\b", tekst, re.I), ord_

    def test_notatet_vises_som_tekst(self, klient, demobase):
        """Ville feilet hvis notatet ble vist som HTML."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "<b>fet</b>"})
        delen = _delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8"))
        assert "&lt;b&gt;fet&lt;/b&gt;" in delen and "<b>fet</b>" not in delen

    def test_uten_notater(self, klient, demobase):
        tekst = _tekst(_delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")))
        assert "Ingen notater for" in tekst and "Etterpå" not in tekst


# --- D) Demoen, README-en og hjelpen ------------------------------------------


class TestDokumentene:
    def test_readme_og_hjelpen_nevner_notatene(self):
        """Regel 19: ville feilet hvis README-en eller hjelpen ikke nevnte
        notatene."""
        # Punktene i «Status» er fulle (høyst 20 ord, og ordene testene krever),
        # så README-en nevner «Mine notater» ved bildene i knappen (flettingen
        # av main med «Status» 10.11), og hjelpen har et eget avsnitt.
        readme = (ROT / "README.md").read_text(encoding="utf-8")
        # Story 9.31 (gruppens svar 03.12 kl. 21:57 og 21:59): bildene er flyttet til
        # docs/appen/bilder.md, som README-en lenker til, så tekstene under bildene
        # står der. README-en nevner notatene i tabellen om forskjellene.
        assert "](docs/appen/bilder.md)" in readme and "\n| Notatene |" in readme
        bildesiden = (ROT / "docs" / "appen" / "bilder.md").read_text(encoding="utf-8")
        # Teksten under bildet, ikke bare alt-teksten (mutant D overlevde først).
        assert (
            "\n*«Mine notater» på aksjesiden" in bildesiden and "\n*Notatene samlet nederst i Min liste" in bildesiden
        )
        assert "### Hva er «Mine notater»?" in (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")

    def test_testene_begynner_uten_notater(self, demobase):
        """Malen for testene har ikke eksemplene fra demokommandoen."""
        assert _rader(demobase) == [] and _rader(demobase, "tenkt_kjoep") == []


# --- Etter gjennomgangen ------------------------------------------------------


def _skjemaet(side: str) -> dict:
    skjema = re.search(r'<form class="nytt-notat".*?</form>', side, re.S).group(0)
    return dict(re.findall(r'name="(dag|vis)" value="([^"]*)"', skjema))


class TestEtterGjennomgangen:
    @pytest.mark.parametrize(
        "adresse",
        [f"/aksje/{AKSJE}?periode=1-mnd", f"/aksje/{AKSJE}?dag=2026-10-09", f"/aksje/{AKSJE}?periode=3-mnd"],
    )
    def test_tilbake_til_samme_visning(self, klient, demobase, adresse):
        """ECH2, BH7, VG4: ville feilet hvis svaret etter lagring og sletting
        ikke gikk tilbake til samme periode eller dag."""
        felt = _skjemaet(klient.get(adresse).data.decode("utf-8"))
        svar = klient.post(f"/aksje/{AKSJE}/notat", data={**felt, "tekst": "x"})
        # Rettet 2026-12-08 (story 8.37b): med kvitteringen (lagret=<symbol>) etter lagringen.
        assert svar.headers["Location"] == adresse + f"&lagret={AKSJE}#mine-notater"
        (rad,) = _rader(demobase)
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": rad[0], "vis": felt["vis"]})
        assert svar.headers["Location"] == adresse + "#mine-notater"

    @pytest.mark.parametrize("vis", ["periode=velg", "periode=ukjent", "dag=2026-02-30", "https://ond.example", "x"])
    def test_ukjent_visning_gir_standardvisningen(self, klient, demobase, vis):
        svar = klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "vis": vis, "tekst": "x"})
        # Rettet 2026-12-08 (story 8.37b): med kvitteringen (lagret=<symbol>) etter lagringen.
        assert svar.headers["Location"] == f"/aksje/{AKSJE}?lagret={AKSJE}#mine-notater"

    def test_dag_uten_kurs_har_ikke_skjemaet(self, klient, demobase):
        """ECH1: ville feilet hvis skjemaet sto på en dag uten kurs for aksjen,
        der lagringen ville blitt avvist."""
        delen = _delen(klient.get(f"/aksje/{AKSJE}?dag=2026-10-03").data.decode("utf-8"))
        assert 'class="nytt-notat"' not in delen
        assert "har ingen kurs for" in _tekst(delen)

    def test_etterpaa_med_vis_dagen_gaar_til_siste_dag(self, klient, demobase):
        """BH2: ville feilet hvis «Etterpå» på siden for en tidligere dag
        sluttet på den dagen i stedet for siste dag med kurser."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-09-01", "tekst": "x"})
        tekst = _tekst(_delen(klient.get(f"/aksje/{AKSJE}?dag=2026-10-01").data.decode("utf-8")))
        assert "Aksjen fra tirsdag 01.09 til fredag 09.10:" in tekst
        assert re.search(r"Hovedindeksen \(DEMIX\) samme dager: [+-]?[0-9]+,[0-9]{2} %", tekst)

    def test_signalet_paa_siden_er_det_som_er_lagret(self, klient, demobase):
        """BH11: ville feilet hvis siden viste en annen styrke eller retning
        enn raden i vurdering for dagene."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        c = sqlite3.connect(demobase)
        try:
            lagret = {
                d: c.execute(
                    "SELECT styrke, retning FROM vurdering WHERE symbol = ? AND dato = ?", (AKSJE, d)
                ).fetchone()
                for d in ("2026-10-01", "2026-10-09")
            }
        finally:
            c.close()
        tekst = _tekst(_delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")))
        # Rettet 2026-12-08 (story 8.37b): signalet står ved notatet og etter «Signalet nå:».
        for dag, foran in (("2026-10-01", r"torsdag 01\.10"), ("2026-10-09", "Signalet nå:")):
            styrke, retning = lagret[dag]
            assert re.search(rf"{foran} (?:Eksempeltall )?\S+ {retning} .*? {styrke} av 3", tekst), (dag, tekst)

    def test_indeksen_som_ikke_kunne_leses_har_egen_grunn(self):
        """BH8: ville feilet hvis en indeks som ikke kunne leses, fikk grunnen
        for en indeks som ikke er hentet."""
        from etterpaa import INDEKSEN_KUNNE_IKKE_LESES

        serie = _serie((D1, 100.0, 100.0), (D2, 100.0, 100.0))
        etter = bygg_etterpaa(Notat(1, AKSJE, D1, "x", LAGET), serie, None, {}, D3, 2, indeks_feilet=True)
        assert etter.indeksen_grunn == INDEKSEN_KUNNE_IKKE_LESES

    def test_aksje_tatt_ut_paa_siden(self, klient, demobase):
        """VG3, spørsmål 10: ville feilet hvis en aksje som er tatt ut, fikk
        skjemaet eller nye notater, eller notatene ikke kunne slettes."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "før"})
        c = sqlite3.connect(demobase)
        c.execute("UPDATE aksje SET ut = ? WHERE symbol = ?", ("2026-10-12", AKSJE))
        c.commit()
        c.close()
        delen = _delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8"))
        assert 'class="nytt-notat"' not in delen and "før" in _tekst(delen)
        assert klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "x"}).status_code == 400
        (rad,) = _rader(demobase)
        assert klient.post(f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": rad[0]}).status_code == 303
        assert _rader(demobase) == []

    def test_demobase_fra_foer_0012_vises_ikke(self, klient, demobase):
        """VG3, spørsmål 9: ville feilet hvis en demobase fra før 0012 ga en
        side med notater eller 500, ikke siden som ber om en ny demobase."""
        c = sqlite3.connect(demobase)
        c.execute("DROP TABLE notat")
        c.execute("DELETE FROM skjema_versjon WHERE versjon >= 12")  # Story 8.26: og 0013
        c.commit()
        c.close()
        svar = klient.get(f"/aksje/{AKSJE}")
        assert svar.status_code == 503
        assert "uv run python src/demo.py" in svar.data.decode("utf-8")
        assert klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "x"}).status_code == 503

    def test_demobase_fra_foer_0018_vises_ikke(self, klient, demobase):
        """Gjennomgangen av 4.4 (ECH3): ville feilet hvis en demobase fra før
        0018_reservetekst.sql ga en side uten KI-delen, og ikke 503 med
        kommandoen som lager demoen på nytt, som i testen over. Slått opp
        18.12: det gjorde den alt, så gammel_demobase er ikke endret."""
        c = sqlite3.connect(demobase)
        c.execute("DROP TABLE reservetekst")
        c.execute("DELETE FROM skjema_versjon WHERE versjon = 18")
        c.commit()
        c.close()
        for sti in ("/", f"/aksje/{AKSJE}"):
            svar = klient.get(sti)
            assert svar.status_code == 503, sti
            assert "uv run python src/demo.py" in svar.data.decode("utf-8"), sti

    def test_notatene_som_ikke_kan_leses(self, klient, demobase, monkeypatch):
        """VG5: ville feilet hvis en feil i notatene tok ned hele siden."""

        def feiler(self, symbol):
            raise sqlite3.OperationalError("låst")

        monkeypatch.setattr(SqliteNotatlager, "notater", feiler)
        svar = klient.get(f"/aksje/{AKSJE}")
        assert svar.status_code == 200
        side = svar.data.decode("utf-8")
        assert "Notatene kan ikke leses fra basen nå." in side and "Signalet dag for dag" in side

    def test_ingen_raad_i_tekstene_for_grunnene(self):
        """VG1: ville feilet hvis en av tekstene delen kan vise når en kurs,
        indeksen eller signalet mangler, eller teksten i malen, brukte et av
        ordene i spørsmål 6."""
        import etterpaa
        from markedsoversikt import GRUNNTEKST, IKKE_BOERSDAG, IKKE_I_LISTA, IKKE_VURDERT

        mal = (ROT / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")
        delen = mal[mal.index("{#- Story 8.21") : mal.index("{#- Story 2.7b (avgjørelsen")]
        # Tillegget kl. 14:44: notatet står i delmalen _notat.html.
        delen += (ROT / "src" / "templates" / "_notat.html").read_text(encoding="utf-8")
        tekster = [
            etterpaa.INGEN_KURS_PAA_NOTATDAGEN,
            etterpaa.INGEN_INDEKS,
            etterpaa.INDEKSEN_MANGLER_DAGEN,
            etterpaa.INDEKSEN_KUNNE_IKKE_LESES,
            IKKE_VURDERT,
            IKKE_I_LISTA,
            IKKE_BOERSDAG,
            *GRUNNTEKST.values(),
            re.sub(r"\{#.*?#\}", "", delen, flags=re.S),
        ]
        for tekst in tekster:
            for ord_ in ORDENE:
                assert not re.search(rf"\b{ord_}\b", _uten_navnene(tekst), re.I), (ord_, tekst[:80])

    def test_siste_dag_sier_at_det_ikke_er_dager_etter(self, klient, demobase):
        """Spørsmål 5 på siden: ville feilet hvis linja manglet."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "x"})
        tekst = _tekst(_delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")))
        assert "Ingen børsdager med kurs etter notatdagen ennå." in tekst


# --- Tillegget kl. 14:44 (del E-G) og tillegg 2 kl. 15:57 (del H) -------------


def _uten_panelet(side: str) -> str:
    """Siden uten innholdet i panelet fra 8.27 (<template>), som har de samme
    notatene. Gjennomgangen av 8.27 (VG1): testene som leser hele siden, leser
    da bare siden selv."""
    return re.sub(r'<template id="notatpanel-mal">.*?</template>', "", side, flags=re.S)


class TestBryteren:
    def test_bryteren_staar_i_innstillinger_med_hjelpen(self, klient, demobase):
        """Del E: ville feilet hvis «Notater» manglet i Innstillinger, ikke var
        på fra start, eller sto uten teksten under. Story 8.24 (gruppens svar
        10.11 kl. 22:59): uten «?», som Hjelp og KI-tekst."""
        side = klient.get("/innstillinger").data.decode("utf-8")
        assert 'value="vis_notater"' in side and "Vis notater" in side
        assert re.search(r'name="navn" value="vis_notater">\s*<input type="hidden" name="til" value="av">', side)
        # Story 8.38 (AK14): «?» står ved overskriften for hele siden, ikke ved Notater.
        notater = side.split('id="notater-valget"', 1)[1].split("</div>", 1)[0]
        assert "hjelp-notatene" not in side and 'class="hjelpeknapp"' not in notater
        assert "Appen sier aldri om noe var riktig." in _tekst(side)

    def test_av_skjuler_notatene_og_sletter_ingenting(self, klient, demobase):
        """Del E: ville feilet hvis bryteren av viste notatene på aksjesiden
        eller i Min liste, eller slettet noe."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "x"})
        assert klient.post("/innstillinger", data={"navn": "vis_notater", "til": "av"}).status_code == 303
        assert 'class="notater"' not in klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")
        assert 'id="mine-notater"' not in klient.get("/min-liste").data.decode("utf-8")
        assert len(_rader(demobase)) == 1
        klient.post("/innstillinger", data={"navn": "vis_notater", "til": "paa"})
        assert "x" in _tekst(_delen(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")))

    def test_bryteren_lagres_i_notatvalg(self, klient, demobase):
        """Del E: ville feilet hvis valget ikke sto i basen."""
        klient.post("/innstillinger", data={"navn": "vis_notater", "til": "av"})
        assert _rader(demobase, "notatvalg") == [("vis_notater", 0)]


class TestMinListe:
    def test_alle_notatene_samlet_nyeste_foerst_med_lenke(self, klient, demobase):
        """Del F: ville feilet hvis Min liste ikke viste notatene for alle
        aksjene, nyeste først, med lenke til aksjen. Story 8.24: med de samme
        knappene som aksjesiden, men uten skjemaet for et nytt notat."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "ELDST"})
        klient.post(f"/aksje/{ANNEN}/notat", data={"dag": "2026-10-09", "tekst": "NYEST"})
        # Story 8.41 (gruppens svar 08.12 kl. 17:44): uten leddet fra i lenkene.
        side = uten_fra(klient.get("/min-liste").data.decode("utf-8"))
        start = side.index('<section class="notater" id="mine-notater"')
        delen = side[start : side.index("</section>", start)]
        assert delen.index("NYEST") < delen.index("ELDST")
        assert f'href="/aksje/{ANNEN}"' in delen and f'href="/aksje/{AKSJE}"' in delen
        assert 'class="nytt-notat"' not in delen and "/notat/slett" in delen
        assert "Etterpå" in _tekst(delen)

    def test_menyen_faar_bare_knappen_fra_8_27(self, klient, demobase):
        """Del F sa at stripa øverst ikke fikk en knapp for notatene. Story
        8.27 (gruppens svar 11.11 kl. 21:09–21:20): stripa får én, «Mine
        notater». Ville feilet hvis stripa fikk en knapp til for notatene
        (tests/test_notatpanel_8_27.py tester knappen)."""
        side = klient.get("/min-liste").data.decode("utf-8")
        stripa = side[: side.index("</nav>")]
        lenkene = re.findall(r"<a [^>]*>.*?</a>", stripa, re.S)
        assert [lenke for lenke in lenkene if "otater" in lenke] == re.findall(
            r'<a class="sideknapp notatknapp".*?</a>', stripa, re.S
        )
        assert stripa.count('class="sideknapp notatknapp"') == 1


class TestDemoen:
    @pytest.fixture
    def demoklient(self, demomal, monkeypatch):
        sti = demo_sti()
        sti.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(demomal, sti)
        monkeypatch.setenv(app_modul.I_DEMO, "1")
        monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
        monkeypatch.setattr(app_modul, "naa", lambda: LAGET)
        return app_modul.app.test_client()

    def test_eksemplene_har_tall(self, demoklient, demomal):
        """Tillegg 2: ville feilet hvis demoen manglet notater fra tidligere
        dager med tall under «Etterpå». Story 8.37a: uten kjøpet og salget.
        Rettet 2026-12-08 (story 8.37b): de to eksemplene på samme aksje er ett kort
        med en linje."""
        assert len(_rader(demomal)) == 3 and len(_rader(demomal, "notatlinje")) == 1
        for symbol in {rad[1] for rad in _rader(demomal)}:
            tekst = _tekst(_delen(demoklient.get(f"/aksje/{symbol}").data.decode("utf-8")))
            assert re.search(r"Aksjen fra .* til fredag 09\.10: [+-]?[0-9]+,[0-9]{2}\s%", tekst), symbol
            assert "Eksempeltall" in tekst

    def test_eksemplene_gir_ingen_raad(self, demomal):
        """Tillegg 2, NFR-06: ville feilet hvis en eksempeltekst brukte et av
        ordene i spørsmål 6 og tillegget, og alle er merket som eksempel."""
        for rad in _rader(demomal):
            tekst = _uten_navnene(rad[3])
            assert tekst.startswith("Eksempel:")
            for ord_ in ORDENE:
                assert not re.search(rf"\b{ord_}\b", tekst, re.I), (ord_, rad[3])

    def test_notatene_samlet_i_min_liste_i_demoen(self, demoklient, demomal):
        side = _uten_panelet(demoklient.get("/min-liste").data.decode("utf-8"))
        # Rettet 2026-12-08 (story 8.37b): ett kort per aksje.
        assert side.count('<li class="notat notatkort"') == len(_rader(demomal)) == 3

    def test_ingen_kronebeloep(self, demoklient):
        """Tillegget kl. 14:44: ville feilet hvis notatene viste et kronebeløp."""
        for adresse in (f"/aksje/{AKSJE}", "/min-liste"):
            side = demoklient.get(adresse).data.decode("utf-8")
            start = side.index('<section class="notater"')
            delen = _tekst(side[start : side.index("</section>", start)])
            assert not re.search(r"\b(kr|NOK|kroner)\b", delen), adresse


# --- Etter gjennomgangen av tilleggene ---------------------------------------


class TestEtterGjennomgangenAvTilleggene:
    def test_delen_staar_nederst_etter_historikken(self, klient, demobase):
        """VG7, spørsmål 13: ville feilet hvis «Mine notater» sto et annet sted.
        Story 8.27 (tillegg 1, gruppens svar 11.11 kl. 21:36): nederst, etter
        «Signalet dag for dag» og boblen til investorsiden. Var under grafen."""
        side = klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")
        assert side.index('id="signalet-dag-for-dag"') < side.index('id="mine-notater"')

    def test_base_uten_notatvalg(self, klient, demobase):
        """VG7: ville feilet hvis bryteren kunne trykkes, eller lagringen ga
        500, i en base uten tabellen."""
        c = sqlite3.connect(demobase)
        c.execute("DROP TABLE notatvalg")
        c.commit()
        c.close()
        side = klient.get("/innstillinger").data.decode("utf-8")
        assert re.search(r'<span class="navn">Vis notater</span>', side)
        knapp = re.search(r'value="vis_notater">.*?<button([^>]*)>', side, re.S).group(1)
        assert "disabled" in knapp
        assert klient.post("/innstillinger", data={"navn": "vis_notater", "til": "av"}).status_code == 404

    def test_kolonnene_i_tenkt_kjoep(self, mal):
        """BH12, spørsmål 15: ville feilet med en kolonne for kursen eller en
        verdi ved trykket."""
        c = sqlite3.connect(mal)
        try:
            kolonnene = {rad[1] for rad in c.execute("PRAGMA table_info(tenkt_kjoep)")}
        finally:
            c.close()
        assert kolonnene == {
            "id",
            "notat",
            "symbol",
            "kjoept",
            "kjoep_etter",
            "kjoep_trend",
            "kjoep_bevegelse",
            "kjoep_interesse",
            "solgt",
            "salg_etter",
            "salg_trend",
            "salg_bevegelse",
            "salg_interesse",
        }

    def test_demoeksemplene_er_notert_etter_hentingen(self, demomal):
        """ECH2, BH8: ville feilet hvis et eksempel var notert før kursen for
        dagen var hentet, så siden ikke kunne vist dagen da."""
        for rad in _rader(demomal):
            laget = datetime.fromisoformat(rad[4])
            assert (laget.hour, laget.minute) >= (22, 30) and rad[2] == laget.date().isoformat()


# --- Story 8.24: to ting etter flettingen (gruppens svar 10.11 kl. 22:59) ------


def _min_liste_delen(klient, adresse="/min-liste") -> str:
    side = klient.get(adresse).data.decode("utf-8")
    start = side.index('<section class="notater" id="mine-notater"')
    return side[start : side.index("</section>", start)]


class TestSlettIMinListe:
    def test_slettingen_fra_min_liste(self, klient, demobase):
        """Del B i 8.24: ville feilet hvis «Slett» i Min liste ikke virket,
        eller sendte til aksjesiden. Story 8.37a: knappene for kjøp og salg,
        som delen også hadde, er tatt bort."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        slett = re.search(
            r'action="/aksje/[A-Z]+/notat/slett"><input type="hidden" name="id" value="(\d+)"><input type="hidden" name="vis" value="([^"]*)"',
            _min_liste_delen(klient),
        )
        svar = klient.post(
            f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": slett.group(1), "vis": slett.group(2)}
        )
        assert svar.headers["Location"] == "/min-liste#mine-notater"
        assert _rader(demobase) == []

    def test_slettingen_fra_min_liste_med_alle_aksjene(self, klient, demobase):
        """Gjennomgangen av 8.37a (TH1): ville feilet hvis skjemaet for «Slett» på
        /min-liste?vis=alle ikke hadde vis=min-liste-alle, så slettingen sendte
        til Min liste uten «alle». Før 8.37a ble det testet med knappene for
        kjøp og salg, som er tatt bort."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        side = klient.get("/min-liste?vis=alle").data.decode("utf-8")
        slett = re.search(
            r'action="/aksje/[A-Z]+/notat/slett"><input type="hidden" name="id" value="(\d+)"><input type="hidden" name="vis" value="([^"]*)"',
            side[side.index('<section class="notater" id="mine-notater"') :],
        )
        assert slett.group(2) == "min-liste-alle"
        svar = klient.post(
            f"/aksje/{AKSJE}/notat/slett", data={"bekreftet": "1", "id": slett.group(1), "vis": slett.group(2)}
        )
        assert svar.headers["Location"] == "/min-liste?vis=alle#mine-notater"
        assert _rader(demobase) == []


class TestUtenSpoersmaalstegn:
    def test_hjelpeteksten_for_notatene_er_borte(self):
        """Del A: ville feilet hvis hjelpeteksten bak «?» ved Notater sto igjen
        uten en side som viste den."""
        from hjelpetekster import hjelpetekster

        assert "notatene" not in hjelpetekster()


class TestMinListeEtterGjennomgangen:
    def test_aksje_tatt_ut_i_min_liste(self, klient, demobase):
        """VG3, ECH5: ville feilet hvis Min liste tok bort «Slett» for en
        aksje som er tatt ut."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        c = sqlite3.connect(demobase)
        c.execute("UPDATE aksje SET ut = ? WHERE symbol = ?", ("2026-10-12", AKSJE))
        c.commit()
        c.close()
        assert "/notat/slett" in _min_liste_delen(klient, "/min-liste?vis=alle")

    def test_aksjen_som_fjernes_i_kveld(self, klient, demobase):
        """Del B i 8.24: ville feilet hvis Min liste ikke sa at aksjen fjernes
        og ikke får nye kurser, eller tok bort «Slett»."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        klient.post("/fjern", data={"symbol": AKSJE, "tilbake": "oversikten"})
        delen = _min_liste_delen(klient)
        assert "fjernes fra lista ved hentingen i kveld etter kl. 22 og får ingen nye kurser." in _tekst(delen)
        assert "/notat/slett" in delen

    def test_merknaden_staar_en_gang_per_aksje(self, klient, demobase):
        """ECH3: ville feilet hvis merknaden sto ved hvert notat for aksjen."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-02", "tekst": "y"})
        klient.post("/fjern", data={"symbol": AKSJE, "tilbake": "oversikten"})
        assert _tekst(_min_liste_delen(klient)).count("fjernes fra lista ved hentingen i kveld") == 1

    def test_en_valgt_dag_har_slett(self, klient, demobase):
        """ECH1, VG3: ville feilet hvis Min liste for en tidligere dag tok
        bort «Slett»."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        assert "/notat/slett" in _min_liste_delen(klient, "/min-liste?dag=2026-10-01")

    def test_slett_har_navnet_paa_aksjen(self, klient, demobase):
        """ECH4: ville feilet hvis to aksjer med notat samme dag fikk like
        etiketter på «Slett» i Min liste."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        assert 'aria-label="Slett notatet om Brattfjell Energi fra 01.10"' in _min_liste_delen(klient)


class TestSlettSpoerFoerst:
    """Story 9.18 (HE2, gruppens svar 17.11 kl. 13:03–13:33): «Slett» ved et
    notat spør først. Ingenting slettes før svaret, og «Avbryt» lar alt stå.
    De andre testene som sletter et notat, sender derfor bekreftet=1, som
    skjemaet på siden med spørsmålet. Story 8.37a: spørsmålet nevner ikke
    lenger kjøp og salg (tests/test_tenkt_kjoep_tas_bort_8_37a.py)."""

    def _spoersmaalet(self, klient, data: dict) -> str:
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data=data)
        assert svar.status_code == 200
        return svar.data.decode("utf-8")

    def _skjemaet(self, side: str) -> dict:
        treff = re.search(r'<form method="post" action="/aksje/[A-Z]+/notat/slett">(.*?)</form>', side, re.S)
        return dict(re.findall(r'name="([a-z]+)" value="([^"]*)"', treff.group(1)))

    def test_foerste_trykk_sletter_ingenting_og_spoer(self, klient, demobase):
        """Ville feilet hvis «Slett» slettet notatet med en gang."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "mitt"})
        (rad,) = _rader(demobase)
        side = self._spoersmaalet(klient, {"id": rad[0], "vis": "dag=2026-10-01"})
        assert _rader(demobase) == [rad]
        assert '<h1 class="overskrift" id="bekreft-tittel">Slett notatet?</h1>' in side
        tekst = _tekst(side)
        assert "Notatet om Brattfjell Energi fra 01.10 slettes, og det kan ikke angres." in tekst
        assert "tenkte kjøpet" not in tekst
        assert '<body class="side-oversikt">' in side
        assert self._skjemaet(side) == {"id": str(rad[0]), "vis": "dag=2026-10-01", "bekreftet": "1"}
        assert ">Slett</button>" in side

    @pytest.mark.parametrize("tilbake", ["//ond.example", "https://ond.example", "javascript:alert(1)"])
    def test_avbryt_gaar_bare_til_en_side_i_appen(self, klient, demobase, tilbake):
        """Gjennomgangen av 9.18 (VG3): ville feilet hvis «Avbryt» eller
        skjemaet på siden med spørsmålet tok med en adresse utenfor appen."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        (rad,) = _rader(demobase)
        side = self._spoersmaalet(klient, {"id": rad[0], "tilbake": tilbake, "vis": tilbake})
        avbryt = re.search(r'<a href="([^"]*)">Avbryt</a>', side).group(1)
        assert avbryt.startswith("/") and not avbryt.startswith("//"), avbryt
        assert "ond.example" not in side and "javascript:" not in side
        assert len(_rader(demobase)) == 1

    def test_en_annen_side_kan_ikke_faa_spoersmaalet(self, klient, demobase):
        """Gjennomgangen av 9.18 (VG3): ville feilet hvis en annen side fikk
        spørsmålet, uten bekreftet=1, i stedet for 403."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        (rad,) = _rader(demobase)
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": rad[0]}, headers={"Origin": "http://ond.example"})
        assert svar.status_code == 403
        assert len(_rader(demobase)) == 1

    def test_bekreftet_sletter_notatet(self, klient, demobase):
        """Ville feilet hvis svaret på spørsmålet ikke slettet notatet."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "x"})
        (rad,) = _rader(demobase)
        side = self._spoersmaalet(klient, {"id": rad[0], "vis": ""})
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data=self._skjemaet(side))
        assert svar.status_code == 303
        assert svar.headers["Location"] == f"/aksje/{AKSJE}#mine-notater"
        assert _rader(demobase) == []

    @pytest.mark.parametrize(
        "data, tilbake",
        [
            ({"vis": "dag=2026-10-01"}, f"/aksje/{AKSJE}?dag=2026-10-01#notatkort-{AKSJE}"),
            ({"vis": "periode=1-mnd"}, f"/aksje/{AKSJE}?periode=1-mnd#notatkort-{AKSJE}"),
            ({"vis": "min-liste"}, f"/min-liste#notatkort-{AKSJE}"),
            ({"vis": "min-liste-alle"}, f"/min-liste?vis=alle#notatkort-{AKSJE}"),
            ({"vis": "min-liste", "tilbake": "/folg"}, f"/folg#notatpanel-kort-{AKSJE}"),
        ],
    )
    def test_avbryt_gaar_tilbake_og_lar_alt_staa(self, klient, demobase, data, tilbake):
        """Ville feilet hvis «Avbryt» gikk et annet sted enn til kortet, eller
        skjemaet mistet visningen eller panelet. Rettet 2026-12-08 (story 8.37b,
        akseptkriterium 29): «Avbryt» går til kortet, ikke til toppen av «Mine
        notater», og «Vis alle (N)» med alle=1 er borte med ett kort per
        aksje."""
        klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-01", "tekst": "x"})
        (rad,) = _rader(demobase)
        side = self._spoersmaalet(klient, {"id": rad[0], **data})
        assert f'<a href="{tilbake}">Avbryt</a>' in side
        assert self._skjemaet(side) == {"id": str(rad[0]), **data, "bekreftet": "1"}
        assert _rader(demobase) == [rad]

    def test_et_notat_som_ikke_finnes_gir_ingen_spoersmaal(self, klient, demobase):
        """Ville feilet hvis et notat for en annen aksje ga et spørsmål, eller
        ble slettet."""
        klient.post(f"/aksje/{ANNEN}/notat", data={"dag": "2026-10-09", "tekst": "annen"})
        (rad,) = _rader(demobase)
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": rad[0]})
        assert svar.status_code == 303
        assert _rader(demobase) == [rad]
