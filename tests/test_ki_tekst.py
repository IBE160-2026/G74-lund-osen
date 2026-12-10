"""Story 10.2, PR F: KI-teksten i hentekommandoen - FR-603, FR-604, FR-608,
NFR-04, AD-17.

kjoer med en falsk EODHD (hent) og en falsk modell (AD-8). Ingen test kaller
Ollama eller EODHD.
"""

import sqlite3
from datetime import date, datetime, timezone

import pytest

import fetch_prices as fp
import ki_tekst
from ki_lokal import OllamaModell
from ki_modell import ModellFeilet, Modellsvar
from ki_tekst import ki_innstillinger, lag_ki_tekster, modell_fra_miljoeet, regeltekst, velg_modell
from kilogg import Emne
from kursdata import AKSJEUNIVERS
from lagring_sqlite import SqliteKILogg, aapne_base
from test_fetch_prices import NOEKKEL, nok_kvote, serie_med_utslag, serie_til, vurderingene

TIRSDAG = date(2026, 9, 22)
OEYEBLIKK = datetime(2026, 9, 22, 20, 0, tzinfo=timezone.utc)
ONSDAG_KL_22 = datetime(2026, 9, 23, 20, 0, tzinfo=timezone.utc)
# Story 10.16: en tekst består bare når hver setning er en av formene prompten
# gir. Setningen om retningen er en form som stemmer for alle aksjene her, som
# «Trenden peker opp, og retningen er positiv.» gjorde før.
GOD_TEKST = "Signalet har en positiv retning."


class FalskModell:
    tjeneste = "lokal"
    modell = "gemma4:e4b"

    def __init__(self, tekst=GOD_TEKST, feil=None):
        self.tekst, self.feil, self.kall = tekst, feil, 0

    def lag_tekst(self, prompt):
        self.kall += 1
        if self.feil is not None:
            raise self.feil
        return Modellsvar(
            tekst=self.tekst,
            modell="gemma4:e4b",
            modell_id="dc35e8d9c606",
            seed=42,
            temperatur=0.0,
            maskinvare="gpu",
            ollama_versjon="0.35.1",
        )


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


def kjoer(raa, base, modell, hent=None, oeyeblikk=OEYEBLIKK, les_kvote=nok_kvote):
    """kjoer med utskriften samlet og kallene til EODHD talt."""
    linjer, kall = [], []

    def tell(ticker, *a):
        kall.append(ticker)
        return (hent or (lambda *_: serie_med_utslag(TIRSDAG)))(ticker, *a)

    kode = 0
    try:
        fp.kjoer(raa, base, oeyeblikk, NOEKKEL, tell, linjer.append, les_kvote=les_kvote, modell=modell)
    except SystemExit as slutt:
        kode = slutt.code
    return kode, kall, "\n".join(linjer)


def radene(base, dato=TIRSDAG):
    tilkobling = aapne_base(base)
    try:
        logg = SqliteKILogg(tilkobling, lambda: OEYEBLIKK)
        return {a.symbol: logg.les(Emne.aksje(a.symbol, dato)) for a in AKSJEUNIVERS}
    finally:
        tilkobling.close()


class TestSteget:
    def test_en_rad_per_aksje_etter_vurderingene(self, stier):
        """FR-604, AD-17. Ville feilet hvis steget kom foer vurderingene (F3).
        Story 10.6: 15 kall for aksjene og ett for teksten om dagen (NFR-02)."""
        raa, base = stier
        modell = FalskModell()
        kode, _, ut = kjoer(raa, base, modell)
        assert kode == 0
        rader = radene(base)
        assert all(r is not None and r.besto for r in rader.values())
        assert modell.kall == 16
        assert ut.index("Skrev 15 rader i vurdering") < ut.index("KI-tekst for børsdagen 2026-09-22")
        assert "15 besto kontrollen, 0 ble stoppet av kontrollen, og modellen feilet for 0." in ut

    def test_grunnlaget_og_regelen_er_vurderingens(self, stier):
        """Story 10.2e: ville feilet hvis steget ikke ga grunnlaget dagen.
        Alle 15 seriene og indeksen stiger siste dag (serie_med_utslag).
        Gruppens svar 25.10 kl. 00:51: dagene er ikke med. Story 10.2i
        (svarene 5.11 kl. 19:13 og 23:36): aksjen selv, og ikke bransjen og
        antallene. Ville ogsaa feilet hvis de kom med. Story 10.9: moenster
        2, fordi seriene og indeksen har kurs de siste boersdagene, men ikke
        moenster 1 og 3, fordi basen bare har vurderingen for tirsdag. Ville
        feilet hvis steget ikke ga grunnlaget moenstrene, eller ga et moenster
        med for faa dager."""
        raa, base = stier
        kjoer(raa, base, FalskModell())
        vurdering = vurderingene(base, TIRSDAG)["EQNR"][0]
        rad = radene(base)["EQNR"]
        assert dict(rad.grunnlag) == {
            "trend": vurdering.trend,
            "bevegelse": vurdering.bevegelse,
            "interesse": vurdering.interesse,
            "styrke": vurdering.styrke,
            "retning": vurdering.retning,
            "hovedindeksen": "steg",
            "aksjen": "steg",
            "siste_5_kunne_telles": 4,
            "siste_5_samme_vei": 4,
        }
        assert rad.regelen == regeltekst(vurdering)

    def test_dagene_sendes_ikke_ogsaa_med_kvelden_foer(self, stier):
        """Gruppens svar 25.10 kl. 00:51: modellen faar ikke dagene. Tirsdag og
        onsdag gir samme retning og styrke, saa dagene ville vaert 2, men grunnlaget
        onsdag har dem ikke. Ville feilet hvis dagene kom med i grunnlaget.
        Tellingen paa siden testes i test_ki_visning.py, og tell_dagene i
        test_ki_grunnlag.py (gjennomgangen, VG8)."""
        raa, base = stier
        onsdag = date(2026, 9, 23)
        kjoer(raa, base, FalskModell())
        kjoer(raa, base, FalskModell(), hent=lambda *_: serie_med_utslag(onsdag), oeyeblikk=ONSDAG_KL_22)
        tirsdag = vurderingene(base, TIRSDAG, ONSDAG_KL_22)["EQNR"][0]
        vurdering = vurderingene(base, onsdag, ONSDAG_KL_22)["EQNR"][0]
        assert (tirsdag.retning, tirsdag.styrke) == (vurdering.retning, vurdering.styrke)
        grunnlag = radene(base, onsdag)["EQNR"].grunnlag
        assert "dager" not in grunnlag and "dager_merke" not in grunnlag
        assert grunnlag["aksjen"] == "steg" and "aksjer_steg" not in grunnlag

    def test_hovedindeksen_er_osebx_ogsaa_med_en_annen_indeks(self, stier):
        """Gjennomgangen av 10.2e (VG1): ville feilet hvis grunnlaget tok
        indeksen basen sist hentet, i stedet for OSEBX som forsiden viser.
        OBX hentes etter OSEBX og faller, mens OSEBX stiger."""
        from indeksdata import HOVEDINDEKS, Indeks
        from kursdata import Kursrad
        from lagring_sqlite import SqliteIndekslager

        raa, base = stier
        kjoer(raa, base, None)
        obx = Indeks("OBX", "OBX.OL", "OBX")
        tilkobling = aapne_base(base)
        try:
            SqliteIndekslager(tilkobling, (HOVEDINDEKS, obx)).erstatt_serie(
                "OBX",
                [
                    Kursrad(dato=date(2026, 9, 21), slutt=1500.0, justert_slutt=1500.0, volum=0),
                    Kursrad(dato=TIRSDAG, slutt=1400.0, justert_slutt=1400.0, volum=0),
                ],
                ONSDAG_KL_22,
            )
            assert SqliteIndekslager(tilkobling).symboler()[0] == "OBX"
        finally:
            tilkobling.close()
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, FalskModell(), lambda _: None)
        assert radene(base)["EQNR"].grunnlag["hovedindeksen"] == "steg"

    def test_en_indeks_som_ikke_kan_leses_stopper_ikke_tekstene(self, stier, monkeypatch):
        """Gjennomgangen av 10.2e (BH9, VG2): ville feilet hvis en feil ved
        lesingen av indeksen stoppet KI-teksten for alle aksjene. Grunnlaget
        faar da ikke hovedindeksen, som forsiden, der indeksen ikke vises."""
        raa, base = stier

        def feiler(self):
            raise sqlite3.OperationalError("no such table: indeksserie")

        monkeypatch.setattr(ki_tekst.SqliteIndekslager, "symboler", feiler)
        kjoer(raa, base, FalskModell())
        rader = radene(base)
        assert all(r is not None and r.besto for r in rader.values())
        assert all("hovedindeksen" not in r.grunnlag and "dager" not in r.grunnlag for r in rader.values())

    def test_ingen_kall_til_eodhd_fra_steget(self, stier, tmp_path):
        """Ville feilet hvis KI-steget gjorde et kall til EODHD (F5)."""
        raa, base = stier
        _, med, _ = kjoer(raa, base, FalskModell())
        _, uten, _ = kjoer(tmp_path / "raa2", tmp_path / "db2" / "ose.db", None)
        assert med == uten and len(med) == 16  # 15 aksjer og indeksen (story 2.8)

    def test_uten_modell_ingen_rader(self, stier):
        """OSE_KI_TJENESTE=av (svar 5): hentingen gaar som foer."""
        raa, base = stier
        kode, _, ut = kjoer(raa, base, None)
        assert kode == 0 and "KI-tekst" not in ut
        assert all(r is None for r in radene(base).values())

    def test_teksten_skrives_ikke_ut(self, stier):
        """Regel 16: bare antall i utskriften."""
        raa, base = stier
        _, _, ut = kjoer(raa, base, FalskModell())
        assert GOD_TEKST not in ut


class TestNaarNoeGaarGalt:
    def test_modellen_feilet_gir_rader_og_hentingen_gaar_som_foer(self, stier):
        """NFR-04, FR-604: en rad om at modellen feilet, og kode 0."""
        raa, base = stier
        kode, _, ut = kjoer(raa, base, FalskModell(feil=ModellFeilet("Ollama svarer ikke")))
        assert kode == 0
        assert all(r.modellen_feilet for r in radene(base).values())
        assert "modellen feilet for 15." in ut
        assert len([v for v, _ in vurderingene(base, TIRSDAG).values() if v is not None]) == 15

    def test_en_annen_feil_stopper_steget_ikke_hentingen(self, stier):
        """Ville feilet hvis en feil hos modellen stoppet hentingen (F1)."""
        raa, base = stier
        kode, _, ut = kjoer(raa, base, FalskModell(feil=ZeroDivisionError()))
        assert kode == 0
        assert "KI-teksten stoppet etter 0 rader: ZeroDivisionError." in ut
        assert len([v for v, _ in vurderingene(base, TIRSDAG).values() if v is not None]) == 15

    def test_en_tekst_som_ikke_bestaar_logges_med_grunnen(self, stier):
        """FR-603: vises ikke, men logges. Ville feilet hvis den ble logget
        som bestaatt (F4)."""
        raa, base = stier
        _, _, ut = kjoer(raa, base, FalskModell("Du bør kjøpe aksjen."))
        rader = radene(base).values()
        assert all(not r.besto and r.tekst and r.grunn.startswith("3:") for r in rader)
        assert "0 besto kontrollen, 15 ble stoppet av kontrollen" in ut

    def test_en_aksje_med_grunn_faar_ingen_ki_tekst(self, stier):
        """En grunn i stedet for vurdering gir ingenting aa forklare."""
        raa, base = stier

        def hent(ticker, *a):
            return serie_til(date(2026, 9, 21)) if ticker == "EQNR.OL" else serie_med_utslag(TIRSDAG)

        modell = FalskModell()
        kjoer(raa, base, modell, hent)
        rader = radene(base)
        assert rader["EQNR"] is None
        assert (
            sum(r is not None for r in rader.values()) == 14 == modell.kall - 1
        )  # Story 10.6: og ett kall for teksten om dagen.


class TestSammeKveld:
    def test_raden_staar_og_modellen_kalles_ikke_igjen(self, stier):
        """FR-604, svar 2. Ville feilet hvis modellen ble kalt paa nytt (F2)."""
        raa, base = stier
        kjoer(raa, base, FalskModell(feil=ModellFeilet("nede")))
        foer = radene(base)
        modell = FalskModell()
        kode, kall, ut = kjoer(raa, base, modell)
        assert (kode, kall, modell.kall) == (0, [], 0)
        assert radene(base) == foer
        assert "15 rader sto fra før og er ikke laget på nytt." in ut

    def test_radene_som_mangler_lages_med_null_kall_til_eodhd(self, stier):
        """Punktet fra 4.3: stoppet kjoeringen mellom vurderingen og KI-raden,
        lager samme kommando radene som mangler, uten kall til EODHD."""
        raa, base = stier
        kjoer(raa, base, None)
        modell = FalskModell()
        kode, kall, _ = kjoer(raa, base, modell)
        assert (kode, kall, modell.kall) == (0, [], 16)  # Story 10.6: og ett kall for teksten om dagen.
        assert all(r is not None for r in radene(base).values())

    def test_midnatt_stopper_steget_med_beskjed(self, stier):
        """Punktet fra 4.2: KILogg avviser datoen etter midnatt, og steget
        stopper uten aa stoppe hentingen."""
        raa, base = stier
        kjoer(raa, base, None)
        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: ONSDAG_KL_22, FalskModell(), linjer.append)
        assert linjer and linjer[0].startswith("KI-teksten stoppet: det er blitt en ny børsdag")
        assert all(r is None for r in radene(base).values())


class TestTjenesten:
    def test_av(self):
        assert velg_modell({"OSE_KI_TJENESTE": "av"}) is None
        assert velg_modell({"OSE_KI_TJENESTE": " AV "}) is None

    def test_uten_variabelen_gjelder_lokal(self):
        """Svar 5 og FR-608."""
        modell = velg_modell({})
        assert isinstance(modell, OllamaModell) and modell.url == "http://127.0.0.1:11434"

    def test_lokal_med_adressen(self):
        """Svar 8."""
        modell = velg_modell({"OSE_KI_TJENESTE": "lokal", "OSE_KI_OLLAMA_URL": "http://ollama:11434"})
        assert modell.url == "http://ollama:11434"

    @pytest.mark.parametrize(
        "tjeneste, tekst",
        [
            ("ollama", "ukjent eller tom verdi"),
            ("chatgpt", "ukjent eller tom verdi"),
            ("", "ukjent eller tom verdi"),
            ("   ", "ukjent eller tom verdi"),
        ],
    )
    def test_ingen_stille_overgang(self, tjeneste, tekst):
        """FR-608: én tjeneste per kjoering, aldri en annen i stedet."""
        linjer = []
        assert velg_modell({"OSE_KI_TJENESTE": tjeneste}, linjer.append) is None
        assert tekst in linjer[0]

    def test_miljoeet_foer_env_og_bare_ki_noeklene(self, tmp_path):
        env = tmp_path / ".env"
        env.write_text(
            "EODHD_API_KEY=hemmelig\nOSE_KI_TJENESTE=lokal\nOSE_KI_OLLAMA_URL=http://x:1\n", encoding="utf-8"
        )
        assert ki_innstillinger(env, {}) == {"OSE_KI_TJENESTE": "lokal", "OSE_KI_OLLAMA_URL": "http://x:1"}
        assert ki_innstillinger(env, {"OSE_KI_TJENESTE": "av"}) == {"OSE_KI_TJENESTE": "av"}
        assert ki_innstillinger(tmp_path / "finnes-ikke", {}) == {}

    def test_main_gir_kjoer_modellen(self, monkeypatch, tmp_path):
        fanget = {}
        monkeypatch.setattr(fp, "kjoer", lambda *a, **k: fanget.update(k))
        monkeypatch.setattr(fp, "PROSJEKTROT", tmp_path)
        fp.main([])
        assert fanget["modell"] is None  # conftest setter OSE_KI_TJENESTE=av
        monkeypatch.delenv("OSE_KI_TJENESTE")
        fp.main([])
        assert isinstance(fanget["modell"], OllamaModell)

    def test_regeltekst(self):
        class V:
            trend, bevegelse, interesse, styrke, retning = 1, 0, -1, 2, "Blandet"

        assert regeltekst(V()) == "Trend +1, bevegelse 0, interesse -1. Styrke 2, retning Blandet."


class TestEtterGjennomgangen:
    """Gjennomgangen av PR F."""

    def test_modellen_kalles_ikke_igjen_etter_en_feil(self, stier):
        """BH3: én tidsfrist, ikke femten. Resten faar en rad om at modellen
        feilet (FR-604), uten kall."""
        raa, base = stier
        modell = FalskModell(feil=ModellFeilet("tidsavbrudd etter 180 s"))
        kode, _, ut = kjoer(raa, base, modell)
        assert kode == 0 and modell.kall == 1
        rader = radene(base)
        assert all(r.modellen_feilet for r in rader.values())
        andre = [r for s, r in rader.items() if "ikke kalt" in r.grunn]
        assert len(andre) == 14
        assert "modellen feilet for 15." in ut

    def test_et_nytt_forsoek_faar_ki_tekst(self, stier):
        """VG1: en aksje som faar kursen i et nytt forsoek samme kveld, faar
        KI-teksten der."""
        raa, base = stier

        def hent(ticker, *a):
            return serie_til(date(2026, 9, 21)) if ticker == "EQNR.OL" else serie_med_utslag(TIRSDAG)

        kjoer(raa, base, FalskModell(), hent)
        assert radene(base)["EQNR"] is None
        modell = FalskModell()
        kode, kall, _ = kjoer(raa, base, modell)
        assert kall == ["EQNR.OL"]
        assert radene(base)["EQNR"] is not None and modell.kall == 1

    def test_ki_radene_som_mangler_lages_foer_et_nytt_forsoek(self, stier):
        """ECH: vurderte aksjer faar KI-raden selv om forsoeket stopper foer
        foerste kall, her fordi dagens kvote er brukt opp. Ville feilet hvis
        radene bare ble laget etter forsoeket (FR2)."""
        raa, base = stier

        def hent(ticker, *a):
            return serie_til(date(2026, 9, 21)) if ticker == "EQNR.OL" else serie_med_utslag(TIRSDAG)

        kjoer(raa, base, None, hent)

        def brukt_opp(_noekkel):
            return {"apiRequests": 20, "apiRequestsDate": "2026-09-22", "dailyRateLimit": 20, "extraLimit": 0}

        modell = FalskModell()
        kode, kall, _ = kjoer(raa, base, modell, hent, les_kvote=brukt_opp)
        assert kode == 1 and kall == []
        rader = radene(base)
        assert sum(r is not None for r in rader.values()) == 14 and rader["EQNR"] is None
        assert modell.kall == 15  # Story 10.6: og ett kall for teksten om dagen.

    def test_main_leser_av_fra_env(self, monkeypatch, tmp_path):
        """VG2: .env.example sier av, og main maa lese det fra .env."""
        fanget = {}
        monkeypatch.setattr(fp, "kjoer", lambda *a, **k: fanget.update(k))
        monkeypatch.setattr(fp, "PROSJEKTROT", tmp_path)
        monkeypatch.delenv("OSE_KI_TJENESTE")
        (tmp_path / ".env").write_text("OSE_KI_TJENESTE=av\n", encoding="utf-8")
        fp.main([])
        assert fanget["modell"] is None

    def test_miljoeet_vinner_per_noekkel(self, tmp_path):
        """VG3 og ECH: adressen i miljoeet foer den i .env, og adressen i .env
        naar miljoeet bare har tjenesten."""
        env = tmp_path / ".env"
        env.write_text("OSE_KI_TJENESTE=lokal\nOSE_KI_OLLAMA_URL=http://x:1\n", encoding="utf-8")
        assert ki_innstillinger(env, {"OSE_KI_OLLAMA_URL": "http://y:2"})["OSE_KI_OLLAMA_URL"] == "http://y:2"
        assert ki_innstillinger(env, {"OSE_KI_TJENESTE": "lokal"})["OSE_KI_OLLAMA_URL"] == "http://x:1"

    @pytest.mark.parametrize("url", ["127.0.0.1:11434", "   ", "ftp://x", "http://"])
    def test_en_adresse_som_ikke_er_en_adresse(self, url):
        linjer = []
        assert (
            velg_modell({"OSE_KI_TJENESTE": "lokal", "OSE_KI_OLLAMA_URL": url}, linjer.append) is None
            or url.strip() == ""
        )
        if url.strip():
            assert "ikke en adresse" in linjer[0]

    def test_en_adresse_utenfor_maskinen_gir_beskjed(self):
        """BH13: prompten sendes dit, og hentingen sier fra."""
        linjer = []
        modell = velg_modell(
            {"OSE_KI_TJENESTE": "lokal", "OSE_KI_OLLAMA_URL": "http://ki.example.com:11434"}, linjer.append
        )
        assert modell is not None and "ki.example.com" in linjer[0]

    def test_innstillinger_som_ikke_kan_leses(self, tmp_path, monkeypatch):
        """ECH: en feil i innstillingene stopper ikke hentingen (NFR-04)."""
        monkeypatch.setattr(ki_tekst, "dotenv_values", lambda *_: 1 / 0)
        (tmp_path / ".env").write_text("x", encoding="utf-8")
        linjer = []
        assert modell_fra_miljoeet(tmp_path / ".env", {}, linjer.append) is None
        assert "innstillingene kunne ikke leses (ZeroDivisionError)" in linjer[0]

    def test_basen_som_ikke_kan_aapnes(self, stier, monkeypatch):
        """VG4: NFR-04 ogsaa naar basen ikke kan aapnes for steget."""
        raa, base = stier

        def feil(*_a, **_k):
            raise sqlite3.OperationalError("laast")

        monkeypatch.setattr(ki_tekst, "aapne_base", feil)
        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, FalskModell(), linjer.append)
        assert linjer == ["KI-teksten: basen kunne ikke åpnes (OperationalError). Ingen KI-tekst i kveld."]

    def test_modellen_kalles_ikke_etter_midnatt(self, stier):
        """ECH: ny boersdag sjekkes foer kallet, ikke foerst ved skriv."""
        raa, base = stier
        kjoer(raa, base, None)
        modell = FalskModell()
        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: ONSDAG_KL_22, modell, linjer.append)
        assert modell.kall == 0 and linjer[0].startswith("KI-teksten stoppet: det er blitt en ny børsdag")

    def test_nettsperren_svelges_ikke(self, stier):
        """ECH: NettverkISTest fra en ekte modell i en test skal synes."""
        from conftest import NettverkISTest

        raa, base = stier
        kjoer(raa, base, None)
        with pytest.raises(NettverkISTest):
            lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, OllamaModell(), lambda _: None)


class SjekketModell(FalskModell):
    """En falsk modell med sjekken fra svar c. grunn er det sjekken svarer."""

    def __init__(self, grunn=None, **kw):
        super().__init__(**kw)
        self.grunn, self.sjekker = grunn, 0

    def sjekk(self):
        self.sjekker += 1
        return self.grunn


class TestForhaandssjekken:
    """Svar c kl. 23:32: svarer ikke tjenesten eller mangler modellen, skrives
    ingen rader, og samme kommando kan kjoeres igjen samme kveld."""

    @pytest.mark.parametrize(
        "grunn, hva",
        [
            # Story 3.7 (tillegg 1): ogsaa installer.
            ("Ollama svarer ikke (kjører den?)", "Start Ollama, eller installer den"),
            ("modellen gemma4:e4b er ikke hentet (ollama pull gemma4:e4b)", "Hent modellen"),
        ],
    )
    def test_ingen_rader_og_utskriften_sier_hvorfor(self, stier, grunn, hva):
        """Og hva brukeren gjoer, etter grunnen (gjennomgangen, BH1, ECH)."""
        raa, base = stier
        modell = SjekketModell(grunn)
        kode, _, ut = kjoer(raa, base, modell)
        assert kode == 0 and modell.kall == 0
        rader = radene(base)
        assert len(rader) == 15 and all(r is None for r in rader.values())
        assert (
            f"Ingen KI-tekst for børsdagen 2026-09-22 ennå: {grunn}. Ingen rader er skrevet i "
            f"KI-loggen, og 15 aksjer venter på teksten. {hva}, se «Den lokale modellen» i "
            # Story 3.5i: delen staar i docs/installasjon.md.
            f"docs/installasjon.md, og kjør samme kommando igjen før midnatt. Det gir 0 kall til EODHD."
        ) in ut

    def test_samme_kveld_etter_at_ollama_er_startet(self, stier):
        """Foerst svarer ikke Ollama, saa er den startet: samme kommando lager
        tekstene, med 0 kall til EODHD."""
        raa, base = stier
        foerste = SjekketModell("Ollama svarer ikke (kjører den?)")
        kjoer(raa, base, foerste)
        assert foerste.sjekker == 1 and all(r is None for r in radene(base).values())
        modell = SjekketModell(None)
        kode, kall, ut = kjoer(raa, base, modell)
        assert (kode, kall, modell.kall, modell.sjekker) == (
            0,
            [],
            16,
            1,
        )  # Story 10.6: og ett kall for teksten om dagen.
        assert len(radene(base)) == 15
        assert all(r is not None and r.besto for r in radene(base).values())
        assert "15 besto kontrollen" in ut

    def test_naar_den_svarer_skrives_rader_som_foer_ogsaa_naar_modellen_feiler(self, stier):
        """Svar 2 staar: sjekken gikk, men modellen feilet for en aksje."""
        raa, base = stier
        modell = SjekketModell(None, feil=ModellFeilet("tidsavbrudd etter 180 s"))
        kjoer(raa, base, modell)
        rader = radene(base)
        assert len(rader) == 15 and all(r.modellen_feilet for r in rader.values())
        assert modell.kall == 1
        assert sum("ikke kalt" in r.grunn for r in rader.values()) == 14

    def test_ingen_sjekk_naar_ingen_rader_mangler(self, stier):
        raa, base = stier
        kjoer(raa, base, FalskModell())
        modell = SjekketModell("skal ikke brukes")
        kjoer(raa, base, modell)
        assert modell.sjekker == 0

    def test_sjekken_foer_noe_kall_til_modellen(self, stier):
        raa, base = stier
        modell = SjekketModell(None)
        kjoer(raa, base, modell)
        assert modell.sjekker == 1 and modell.kall == 16  # Story 10.6: og ett kall for teksten om dagen.


class TestMerketForModellen:
    """Gruppens svar 10.12 kl. 11:40 (T3 i gjennomgangen av 9.34): hentingen
    eier data/ki-modell-klar, som siden leser. Merket ligger ved siden av db/,
    her i tmp_path. Hver test ville feilet hvis hentingen lot merket være."""

    @staticmethod
    def merket(base):
        merket = base.parent.parent / "ki-modell-klar"
        assert merket == ki_tekst.modellmerket(base)
        return merket

    @staticmethod
    def med_merket(base):
        merket = TestMerketForModellen.merket(base)
        merket.parent.mkdir(parents=True, exist_ok=True)
        merket.write_text("Modellen er klar. KI-teksten lages ved neste henting.\n", encoding="utf-8")
        return merket

    @pytest.mark.parametrize(
        "grunn",
        [
            "Ollama svarer ikke (kjører den?)",
            "modellen gemma4:e4b er ikke hentet (ollama pull gemma4:e4b)",
            "OSE_KI_GEMINI_NOKKEL mangler",
        ],
    )
    def test_slettes_naar_modellen_eller_noekkelen_ikke_er_klar(self, stier, grunn):
        raa, base = stier
        merket = self.med_merket(base)
        kjoer(raa, base, SjekketModell(grunn))
        assert not merket.exists()

    def test_skrives_naar_modellen_ga_tekst(self, stier):
        """Også uten merket fra vinduet, for eksempel når modellen er hentet
        for hånd eller på Mac (ECH3)."""
        raa, base = stier
        kjoer(raa, base, SjekketModell(None))
        assert self.merket(base).read_text(encoding="utf-8") == "Modellen ga KI-tekst for børsdagen 2026-09-22.\n"

    def test_slettes_naar_modellen_feilet_for_alle(self, stier):
        raa, base = stier
        merket = self.med_merket(base)
        kjoer(raa, base, SjekketModell(None, feil=ModellFeilet("tidsavbrudd etter 180 s")))
        assert all(r.modellen_feilet for r in radene(base).values())
        assert not merket.exists()

    def test_slettes_uten_modell(self, stier):
        """OSE_KI_TJENESTE=av, eller en verdi hentingen ikke kan bruke."""
        raa, base = stier
        merket = self.med_merket(base)
        kjoer(raa, base, None)
        assert not merket.exists()

    @pytest.mark.parametrize("fra_foer", [True, False])
    def test_staar_naar_ingen_rader_mangler(self, stier, fra_foer):
        """Samme kveld igjen: ingen rader skrives, modellen sjekkes ikke, og
        merket står som det var."""
        raa, base = stier
        kjoer(raa, base, FalskModell())
        merket = self.merket(base)
        if fra_foer:
            merket.write_text("fra vinduet\n", encoding="utf-8")
        else:
            merket.unlink()
        kjoer(raa, base, SjekketModell("skal ikke brukes"))
        assert merket.exists() == fra_foer

    def test_demoen_roerer_ikke_merket(self, stier):
        """Uten merke, som demo_ki.py kaller, skrives ingen fil."""
        raa, base = stier
        kjoer(raa, base, None)
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, FalskModell(), lambda _: None)
        assert not self.merket(base).exists()

    def test_en_feil_med_merket_stopper_ikke_hentingen(self, stier):
        """NFR-04: merket er en mappe her, så det kan ikke skrives."""
        raa, base = stier
        self.merket(base).mkdir(parents=True)
        kode, _, ut = kjoer(raa, base, FalskModell())
        assert kode == 0 and "15 besto kontrollen" in ut
        assert "KI-teksten: ki-modell-klar kunne ikke skrives (" in ut


class TestSjekkenEtterGjennomgangen:
    """Gjennomgangen av svar c."""

    def test_den_ekte_modellen_naar_sjekken(self, stier):
        """VG1: OllamaModell (med falsk http) gjennom hele steget."""
        from test_ki_lokal import FalskOllama

        raa, base = stier
        kjoer(raa, base, None)
        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, OllamaModell(hent=FalskOllama(tags=False)), linjer.append)
        assert all(r is None for r in radene(base).values())
        assert "ennå: modellen gemma4:e4b er ikke hentet" in linjer[0]

        def nede(*_a):
            import requests

            raise requests.ConnectionError("nede")

        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, OllamaModell(hent=nede), linjer.append)
        assert "ennå: Ollama svarer ikke (kjører den?)" in linjer[0]
        assert all(r is None for r in radene(base).values())

    def test_ikke_0_kall_naar_kurser_mangler_og_bare_en_sjekk(self, stier):
        """ECH, VG2: mangler en aksje dagens kurs, gir en ny kjoering kall,
        og sjekken kjoeres ikke paa nytt etter forsoeket."""
        raa, base = stier

        def hent(ticker, *a):
            return serie_til(date(2026, 9, 21)) if ticker == "EQNR.OL" else serie_med_utslag(TIRSDAG)

        kjoer(raa, base, None, hent)
        modell = SjekketModell("Ollama svarer ikke (kjører den?)")
        _, kall, ut = kjoer(raa, base, modell, hent)
        assert kall == ["EQNR.OL"]
        assert modell.sjekker == 1 and ut.count("Ingen KI-tekst for børsdagen") == 1
        assert "0 kall til EODHD" not in ut

    def test_datoen_sjekkes_foer_tjenesten(self, stier):
        """BH4, ECH: etter midnatt sjekkes ikke tjenesten, og beskjeden er om dagen."""
        raa, base = stier
        kjoer(raa, base, None)
        modell = SjekketModell("Ollama svarer ikke (kjører den?)")
        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: ONSDAG_KL_22, modell, linjer.append)
        assert modell.sjekker == 0 and linjer[0].startswith("KI-teksten stoppet: det er blitt en ny børsdag")

    def test_bare_de_som_mangler_og_sjekken_en_gang(self, stier):
        """BH23: noen rader finnes fra foer."""
        raa, base = stier
        kjoer(raa, base, None)
        tilkobling = aapne_base(base)
        try:
            logg = SqliteKILogg(tilkobling, lambda: OEYEBLIKK)
            from ki_grunnlag import ki_grunnlag
            from ki_modell import lag_ki_rad

            vurd = vurderingene(base, TIRSDAG)
            for aksje in AKSJEUNIVERS[:5]:
                v = vurd[aksje.symbol][0]
                logg.skriv(
                    lag_ki_rad(
                        Emne.aksje(aksje.symbol, TIRSDAG),
                        ki_grunnlag(v, utenfor_maalingen=False),
                        regeltekst(v),
                        FalskModell(),
                    )
                )
        finally:
            tilkobling.close()
        nede = SjekketModell("Ollama svarer ikke (kjører den?)")
        linjer = []
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, nede, linjer.append)
        assert nede.sjekker == 1 and "10 aksjer venter på teksten (5 har den fra før)" in linjer[0]
        oppe = SjekketModell(None)
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, oppe, lambda _: None)
        assert oppe.kall == 10 and all(r is not None for r in radene(base).values())

    @pytest.mark.parametrize("svar", ["", "  ", 0, False, ["x"]])
    def test_en_sjekk_som_ikke_gir_en_tekst_regnes_som_klar(self, stier, svar):
        raa, base = stier
        kjoer(raa, base, None)
        modell = SjekketModell(svar)
        lag_ki_tekster(base, TIRSDAG, lambda: OEYEBLIKK, modell, lambda _: None)
        assert modell.kall == 15
