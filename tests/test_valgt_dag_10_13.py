"""Story 10.13: «Børsdagen kort fortalt» på en valgt dag bruker lista den
dagen, og stjernen på en aksje som er tatt ut - FR-607, FR-111, FR-412.

Spesifikasjonen er spec-10-13-boersdagen-kort-fortalt-paa-en-valgt-dag.md, og
funnene er G3 og G4 i kodegjennomgangen av v1 (gruppens svar 24.11 kl. 21:47
og 26.11 kl. 22:22). Tilstandene lages av hentingen og valg.ta_i_bruk selv:
en henting tirsdag 22.09 med en falsk modell, et bytte i lista (DNB ut, NYA
inn), og en henting onsdag 23.09 som tar byttet i bruk. Alle øyeblikk er
faste, hver test lager sin egen base under tmp_path (regel 22), og ingen
test gjør nettkall (AD-8).
"""

import sqlite3
from datetime import date, datetime, timedelta, timezone

import pytest

import app as app_modul
import ferdige_lister
import valg
from conftest import uten_fra
from ki_dagen import REGLER_DAGEN
from ki_modell import Modellsvar
from ki_visning import DAGEN_AV, DAGEN_UTEN, KAPSEL
from kilogg import Emne
from lagring_sqlite import SqliteKILogg, SqliteMinlistelager, aapne_base, les_lista
from test_ki_tekst import ONSDAG_KL_22, TIRSDAG, FalskModell, kjoer
from test_valg import FASTE, lager, med_boersen

MANDAG = TIRSDAG - timedelta(days=1)
ONSDAG = TIRSDAG + timedelta(days=1)
# Torsdag 24.09 kl. 12 norsk tid: siste børsdag med kurser er onsdag.
TORSDAG_KL_12 = datetime(2026, 9, 24, 10, 0, tzinfo=timezone.utc)
# Onsdag 23.09 kl. 23 norsk tid, etter kveldens henting.
ONSDAG_KL_23 = datetime(2026, 9, 23, 21, 0, tzinfo=timezone.utc)
START = TIRSDAG - timedelta(days=59)
# Aksjene som skiller seg ut tirsdag. DNB tas ut av lista onsdag.
UTSLAG_TIRSDAG = ("EQNR.OL", "DNB.OL")
OM_TIRSDAG = "Hovedindeksen steg tirsdag."
OM_ONSDAG = "Hovedindeksen steg onsdag."
VALGT = "/?periode=velg&dag="


@pytest.fixture(autouse=True)
def faste_bransjer(monkeypatch):
    for kode, bransje in FASTE.items():
        monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransje)


def kursene(ticker: str, til: date) -> list[dict]:
    """Kursene til og med en dag. Hver dag har samme verdier uansett hvilken
    kveld den hentes, så onsdagens henting ikke endrer tirsdagen. Aksjene i
    UTSLAG_TIRSDAG stiger mer tirsdag, med tre ganger volumet."""
    rader = []
    for i in range((til - START).days + 1):
        dag = START + timedelta(days=i)
        utslag = ticker in UTSLAG_TIRSDAG and dag == TIRSDAG
        slutt = 180.0 if utslag else 100.0 + i
        rader.append(
            {"date": dag.isoformat(), "close": slutt, "adjusted_close": slutt, "volume": 3000 if utslag else 1000}
        )
    return rader


class Dagsmodell(FalskModell):
    """Tekstene for aksjene som FalskModell, og en fast tekst om dagen."""

    def __init__(self, om_dagen: str):
        super().__init__()
        self.om_dagen = om_dagen

    def lag_tekst(self, prompt):
        # Rettet 2026-12-19 (gruppens prøve): første linje, fordi reglene() tar ut linjer.
        if prompt.startswith(REGLER_DAGEN.split("\n", 1)[0]):
            return Modellsvar(tekst=self.om_dagen, modell="gemma4:e4b")
        return super().lag_tekst(prompt)


def _symboler(base, dag: date) -> list[str]:
    tilkobling = aapne_base(base)
    try:
        return [a.symbol for a in les_lista(tilkobling, dag)]
    finally:
        tilkobling.close()


def _raden_for(base, dag: date):
    tilkobling = aapne_base(base)
    try:
        return SqliteKILogg(tilkobling, lambda: TORSDAG_KL_12).les(Emne.dagen(dag))
    finally:
        tilkobling.close()


def _i_min_liste(base) -> set[str]:
    """Symbolene i min_liste, lest rett fra fila uten porten."""
    c = sqlite3.connect(f"file:{base.as_posix()}?mode=ro", uri=True)
    try:
        return {s for (s,) in c.execute("SELECT symbol FROM min_liste")}
    finally:
        c.close()


def _byttet(tmp_path, merk_foer=()):
    """Hentingen tirsdag, et bytte fra siden (NYA inn, DNB ut), og hentingen
    onsdag, som tar byttet i bruk. merk_foer får stjerne før byttet."""
    raa, base = tmp_path / "raa", tmp_path / "db" / "ose.db"
    kode, _, ut = kjoer(raa, base, Dagsmodell(OM_TIRSDAG), hent=lambda t, *_: kursene(t, TIRSDAG))
    assert kode == 0 and "Teksten om dagen: besto kontrollen." in ut, ut
    med_boersen(base)
    if merk_foer:
        tilkobling = aapne_base(base)
        try:
            for symbol in merk_foer:
                SqliteMinlistelager(tilkobling).merk(symbol)
        finally:
            tilkobling.close()
    l = lager(base)
    try:
        l.folg("NYA", "Kraft", bytt_ut="DNB")
    finally:
        l._t.close()
    kode, kall, ut = kjoer(
        raa, base, Dagsmodell(OM_ONSDAG), hent=lambda t, *_: kursene(t, ONSDAG), oeyeblikk=ONSDAG_KL_22
    )
    assert kode == 0 and "Teksten om dagen: besto kontrollen." in ut, ut
    assert "NYA.OL" in kall and "DNB.OL" not in kall
    # Lista den dagen, som hentingen leste den (les_lista).
    tirsdag, onsdag = _symboler(base, TIRSDAG), _symboler(base, ONSDAG)
    assert "DNB" in tirsdag and "NYA" not in tirsdag
    assert "NYA" in onsdag and "DNB" not in onsdag
    assert len(tirsdag) == len(onsdag) == 15
    # Hentingen laget raden for hver dag av lista den dagen.
    assert _raden_for(base, TIRSDAG).tekst == OM_TIRSDAG and _raden_for(base, ONSDAG).tekst == OM_ONSDAG
    return base


@pytest.fixture
def klient(monkeypatch):
    monkeypatch.setattr(app_modul, "naa", lambda: TORSDAG_KL_12)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _side(klient, adresse: str) -> str:
    svar = klient.get(adresse)
    assert svar.status_code == 200, adresse
    # Story 8.41 (gruppens svar 08.12 kl. 17:44): uten leddet fra i lenkene, som
    # tests/test_tilbake_lenken_8_41.py sjekker. Testene her ser på resten.
    return uten_fra(svar.data.decode("utf-8"))


def _delen(side: str) -> str:
    """«Børsdagen kort fortalt» på siden."""
    # Story 8.38 (AK33): oppsettet er lengre enn teksten, så hele delen.
    return side[side.index('id="boersdagen-kort-fortalt"') :].split("</section>", 1)[0]


def _merk(klient, symbol, til="merk", tilbake="/"):
    return klient.post("/min-liste/merk", data={"symbol": symbol, "til": til, "tilbake": tilbake})


def _har_knappen(side: str, symbol: str) -> bool:
    return f'name="symbol" value="{symbol}"' in side


class TestTekstenOmDagen:
    """G3 (C-ECH1, C-AA1, C-VG3), FR-607: grunnlaget for en valgt dag regnes
    av lista den dagen, som i hentingen."""

    def test_en_valgt_dag_foer_byttet_viser_teksten(self, klient, tmp_path):
        """Tirsdag er dagen før byttet, og DNB var i lista da. Ville feilet
        hvis grunnlaget for en valgt dag ble regnet av lista i dag: da er DNB
        ute og NYA inne, grunnlaget er et annet enn det i raden, og teksten
        faller bort."""
        _byttet(tmp_path)
        side = _side(klient, VALGT + TIRSDAG.isoformat())
        # Radene i tabellen er lista den dagen (story 2.11).
        assert 'id="rad-DNB"' in side and 'id="rad-NYA"' not in side
        delen = _delen(side)
        # Story 8.38 (AK33): teksten om dagen følger formene, så den står som oppsett.
        from ki_i_testene import ren

        assert OM_TIRSDAG in ren(delen) and 'class="ki-tekst"' in delen
        assert DAGEN_UTEN not in delen and OM_ONSDAG not in delen

    def test_dagen_etter_byttet_viser_sin_tekst(self, klient, tmp_path):
        """Onsdag er dagen byttet gjelder fra. Ville feilet hvis en valgt dag
        ble regnet av en annen liste enn den hentingen brukte den dagen, eller
        hvis siste børsdag mistet teksten."""
        _byttet(tmp_path)
        for adresse in (VALGT + ONSDAG.isoformat(), "/"):
            side = _side(klient, adresse)
            assert 'id="rad-NYA"' in side and 'id="rad-DNB"' not in side, adresse
            delen = _delen(side)
            assert OM_ONSDAG in delen and OM_TIRSDAG not in delen and DAGEN_UTEN not in delen, adresse

    def test_linja_om_min_liste_er_av_lista_i_dag(self, klient, tmp_path):
        """Story 10.10, spørsmål 10: linja under teksten skrives av lista slik
        den er nå. EQNR og DNB skilte seg ut tirsdag og er merket, og DNB er
        tatt ut siden. Ville feilet hvis linja falt bort med teksten for en
        dag før byttet, eller hvis en aksje som er tatt ut, kom med i den."""
        _byttet(tmp_path, merk_foer=("EQNR", "DNB"))
        delen = _delen(_side(klient, VALGT + TIRSDAG.isoformat()))
        from ki_i_testene import ren

        assert OM_TIRSDAG in ren(delen)
        # Story 8.38 (AK35): linja med lista og merkene.
        linja = delen[delen.index('class="min-liste-linje"') :].split("Skrevet av appen.")[0]
        # Rettet 2026-12-20 (story 8.53): én aksje gir «Denne aksjen i Min liste
        # skilte seg ut:». Var «I Min liste skilte».
        assert "Denne aksjen i Min liste skilte seg ut:" in linja and "Equinor" in linja and "DNB" not in linja

    def test_en_dag_uten_rad_har_ingen_tekst(self, klient, tmp_path):
        """Vakt: mandag har kurser, men ingen henting og ingen rad i
        KI-loggen. Ville feilet hvis en valgt dag viste teksten for en annen
        dag."""
        _byttet(tmp_path)
        delen = _delen(_side(klient, VALGT + MANDAG.isoformat()))
        assert DAGEN_UTEN in delen and OM_TIRSDAG not in delen and OM_ONSDAG not in delen

    def test_med_ki_av_staar_bare_linja_om_det(self, klient, tmp_path):
        """Vakt: ville feilet hvis teksten for en valgt dag ble vist med
        KI-teksten slått av."""
        _byttet(tmp_path)
        klient.set_cookie(KAPSEL, "av")
        delen = _delen(_side(klient, VALGT + TIRSDAG.isoformat()))
        assert DAGEN_AV in delen and OM_TIRSDAG not in delen


class TestStjernen:
    """G4 (C-ECH2), FR-111: stjernen på en aksje som er tatt ut. Planens
    valg: knappen vises ikke, og ruten svarer aldri med en engelsk side for
    en aksje som står i basen."""

    def test_stjernen_paa_en_aksje_som_er_tatt_ut_gir_ikke_400(self, klient, tmp_path):
        """En side som sto åpen før byttet, har fortsatt knappen. Ville feilet
        hvis ruten svarte 400 med Werkzeugs engelske side for en aksje som er
        tatt ut, eller hvis den skrev stjernen."""
        base = _byttet(tmp_path)
        tilbake = VALGT + TIRSDAG.isoformat()
        svar = _merk(klient, "DNB", tilbake=tilbake)
        assert svar.status_code == 303, svar.data.decode("utf-8")[:300]
        assert svar.headers["Location"] == tilbake + "#rad-DNB"
        assert "Bad Request" not in svar.data.decode("utf-8")
        assert "DNB" not in _i_min_liste(base)
        assert 'id="rad-DNB"' in _side(klient, tilbake)

    def test_knappen_vises_ikke_for_en_aksje_som_er_tatt_ut(self, klient, tmp_path):
        """Ville feilet hvis raden for en aksje som er tatt ut, hadde knappen
        som ikke kan virke, eller hvis de andre radene mistet den."""
        _byttet(tmp_path)
        side = _side(klient, VALGT + TIRSDAG.isoformat())
        assert 'href="/aksje/DNB"' in side and not _har_knappen(side, "DNB")
        assert '<span id="rad-DNB" class="stjerneplass"></span>' in side
        assert _har_knappen(side, "EQNR") and side.count('class="stjerneplass"') == 1

    def test_en_stjerne_som_alt_staar_kan_tas_bort(self, klient, tmp_path):
        """DNB fikk stjerne før byttet. Ville feilet hvis en merket aksje som
        er tatt ut, mistet knappen, så stjernen aldri kunne tas bort, eller
        hvis den fikk knappen tilbake etterpå."""
        base = _byttet(tmp_path, merk_foer=("DNB",))
        tilbake = VALGT + TIRSDAG.isoformat()
        side = _side(klient, tilbake)
        assert 'name="symbol" value="DNB"><input type="hidden" name="til" value="fjern"' in side
        svar = _merk(klient, "DNB", til="fjern", tilbake=tilbake)
        assert svar.status_code == 303 and svar.headers["Location"] == tilbake + "#rad-DNB"
        assert "DNB" not in _i_min_liste(base)
        assert not _har_knappen(_side(klient, tilbake), "DNB")

    def test_en_aksje_som_gaar_ut_i_morgen_har_ikke_knappen(self, klient, tmp_path, monkeypatch):
        """TEL fjernes etter at onsdagens kurser er hentet, så den går ut fra
        torsdag og står i oversikten onsdag kveld. Ville feilet hvis knappen
        sto der, eller hvis stjernen ga 400."""
        base = _byttet(tmp_path)
        l = lager(base)
        try:
            l.fjern("TEL")
            linjer = valg.ta_i_bruk(l._t, ONSDAG)
        finally:
            l._t.close()
        assert any("TEL er tatt ut av lista fra 2026-09-24" in linje for linje in linjer), linjer
        monkeypatch.setattr(app_modul, "naa", lambda: ONSDAG_KL_23)
        side = _side(klient, "/")
        assert 'href="/aksje/TEL"' in side and not _har_knappen(side, "TEL")
        assert _merk(klient, "TEL").status_code == 303
        assert "TEL" not in _i_min_liste(base)

    def test_et_symbol_som_ikke_staar_i_basen_gir_400_som_foer(self, klient, tmp_path):
        """Vakt: ville feilet hvis ruten godtok et symbol som ikke står i
        aksje, eller et ukjent «til», eller skrev noe."""
        base = _byttet(tmp_path)
        # NYA fikk stjerne av «Følg» (story 8.26).
        foer = _i_min_liste(base)
        assert foer == {"NYA"}
        assert _merk(klient, "FINNESIKKE").status_code == 400
        assert _merk(klient, "").status_code == 400
        assert _merk(klient, "DNB", til="slett").status_code == 400
        assert _i_min_liste(base) == foer

    def test_stjernen_paa_en_aksje_i_lista_virker_som_foer(self, klient, tmp_path):
        """Vakt: ville feilet hvis stjernen sluttet å virke i «Vis dagen» for
        en aksje som er i lista, eller for den som kom inn med byttet."""
        base = _byttet(tmp_path)
        tilbake = VALGT + TIRSDAG.isoformat()
        svar = _merk(klient, "EQNR", tilbake=tilbake)
        assert svar.status_code == 303 and svar.headers["Location"] == tilbake + "#rad-EQNR"
        # NYA fikk stjerne av «Følg» (story 8.26), og den kan tas bort og settes igjen.
        assert _merk(klient, "NYA", til="fjern").status_code == 303
        assert _i_min_liste(base) == {"EQNR"}
        assert _merk(klient, "NYA").status_code == 303
        assert _i_min_liste(base) == {"EQNR", "NYA"}
        assert _merk(klient, "EQNR", til="fjern").status_code == 303
        assert _i_min_liste(base) == {"NYA"}

    def test_oversikten_i_dag_har_knappen_paa_hver_rad(self, klient, tmp_path):
        """Vakt: ville feilet hvis oversikten for siste børsdag mistet en
        knapp, eller fikk den tomme plassen."""
        base = _byttet(tmp_path)
        side = _side(klient, "/")
        assert "stjerneplass" not in side
        for symbol in _symboler(base, ONSDAG):
            assert _har_knappen(side, symbol), symbol
