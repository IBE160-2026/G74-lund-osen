"""Story 2.23: --les-inn tar også egne aksjer (G5 i kodegjennomgangen av v1).

Spesifikasjonen er spec-2-23-les-inn-egne-aksjer.md. Tilstandene lages med
hentingen og ta_i_bruk selv: kveldens henting går, brukeren følger en aksje,
og neste henting tar den inn og skriver fila. Der basen ikke kan skrives, er
det skriv_til_basen som feiler i den ene kjøringen, så rådet «Les den inn
uten kall» kommer fra hentingen. Filene som ikke kommer fra en henting, lages
i formatet hentingen skriver, som lag_bilde i test_fetch_prices.py. Alle
øyeblikk er faste. Hver test har sin egen base og sine egne råfiler under
tmp_path (regel 22), og ingen test gjør nettkall (AD-8).
"""

import json
import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path

import pytest

import ferdige_lister
import fetch_prices as fp
from boersdag import norsk_dato
from kursdata import AKSJEUNIVERS
from lagring_sqlite import aapne_base
from test_fetch_prices import (
    FREDAG_25_09,
    LOERDAG_26_09_KL_12,
    OEYEBLIKK_22_09,
    TIRSDAG_22_09,
    alle_kursrader,
    antall_rader,
    kjoer_23,
    kjoer_23_kode,
    lager_i,
    serie_til,
)
from test_valg import FASTE, med_boersen
from valg import Valglager

MANDAG_KVELD = OEYEBLIKK_22_09 - timedelta(days=1)
ONSDAG_23_09 = date(2026, 9, 23)
ONSDAG_KVELD = OEYEBLIKK_22_09 + timedelta(days=1)
TORSDAG_KVELD = OEYEBLIKK_22_09 + timedelta(days=2)
FREDAG_KVELD = OEYEBLIKK_22_09 + timedelta(days=3)
LOERDAG_26_09 = date(2026, 9, 26)
FEMTEN = [a.symbol for a in AKSJEUNIVERS]
RAADET = "Les den inn uten kall med:\n  uv run python src/fetch_prices.py --les-inn "


@pytest.fixture(autouse=True)
def faste_bransjer(monkeypatch):
    for kode, bransje in FASTE.items():
        monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransje)


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


@pytest.fixture
def teller(monkeypatch):
    """Alt innlesingen kunne brukt til et kall eller til nøkkelen, teller.
    Hentingen i oppsettet får hentefunksjonen, nøkkelen og kvoten som
    argumenter og går ikke hit."""
    brukt: list[str] = []

    def tell(navn):
        def falsk(*a, **k):
            brukt.append(navn)
            raise AssertionError(f"{navn} ble brukt av innlesingen")

        return falsk

    monkeypatch.delenv("EODHD_API_KEY", raising=False)
    for navn in ("hent_api_nokkel", "load_dotenv", "hent_ett_symbol", "hent_kvote"):
        monkeypatch.setattr(fp, navn, tell(navn))
    monkeypatch.setattr(fp.requests, "get", tell("requests.get"))
    return brukt


def _valg(base, oeyeblikk: datetime) -> Valglager:
    return Valglager(aapne_base(base), lambda: oeyeblikk)


def _foelg(base, oeyeblikk: datetime, kode: str = "NYA") -> None:
    lager = _valg(base, oeyeblikk)
    try:
        lager.folg(kode, FASTE[kode])
    finally:
        lager._t.close()


def _fjern(base, oeyeblikk: datetime, symbol: str) -> None:
    lager = _valg(base, oeyeblikk)
    try:
        lager.fjern(symbol)
    finally:
        lager._t.close()


def _basen_feiler(base_sti, serier, hentet, fil, skriv, *resten):
    """skriv_til_basen når basen ikke kan skrives: meldingen med rådet, og
    None, som den ekte gjør i except BASEFEIL."""
    fp._basen_feilet(sqlite3.OperationalError("database is locked"), base_sti, fil, 0, skriv)
    return None


def _egen_uten_kurser(raa, base, monkeypatch) -> Path:
    """NYA er tatt inn tirsdag 22.09 av kveldens henting, og fila har kursene
    for de 15 og NYA, men basen kunne ikke skrives. Basen har de 15 fra
    mandag og NYA i lista uten kurser. Gir fila rådet nevner."""
    kjoer_23(raa, base, MANDAG_KVELD)
    med_boersen(base)
    _foelg(base, MANDAG_KVELD + timedelta(hours=1))
    with monkeypatch.context() as bare_her:
        bare_her.setattr(fp, "skriv_til_basen", _basen_feiler)
        kode, kall, ut = kjoer_23_kode(raa, base, OEYEBLIKK_22_09)
    fil = raa / fp.filnavn(TIRSDAG_22_09)
    assert kode == 1 and "NYA.OL" in kall, ut
    assert "NYA er tatt inn i lista fra 2026-09-22." in ut
    assert RAADET + str(fil) in ut
    assert "NYA" in json.loads(fil.read_text(encoding="utf-8"))["serier"]
    assert _kurser(base, "NYA") == 0
    return fil


def _bilde(katalog: Path, hentet: datetime, symboler, siste: date) -> Path:
    """Et øyeblikksbilde i formatet kjoer skriver, med en serie per symbol."""
    katalog.mkdir(parents=True, exist_ok=True)
    resultat = fp.Resultat(serier={s: serie_til(siste) for s in symboler}, kall_brukt=len(symboler))
    fil = katalog / fp.filnavn(norsk_dato(hentet))
    bilde = fp.lag_oyeblikksbilde(resultat, "a", siste.isoformat(), hentet.isoformat())
    fil.write_text(json.dumps(bilde), encoding="utf-8")
    return fil


def _kurser(base, symbol: str) -> int:
    tilkobling = aapne_base(base)
    try:
        return tilkobling.execute("SELECT count(*) FROM kurs WHERE symbol = ?", (symbol,)).fetchone()[0]
    finally:
        tilkobling.close()


def _sist_hentet(base, symbol: str) -> datetime | None:
    tilkobling, lager = lager_i(base)
    try:
        return lager.sist_hentet(symbol)
    finally:
        tilkobling.close()


def _i_lista(base, dato: date) -> set[str]:
    return {a.symbol for a in fp.lista_fra_basen(base, dato)}


def _les_inn(fil, base) -> tuple[int, str]:
    """Innlesingen: (kode, utskrift). Koden er 0 når den går ferdig."""
    linjer: list[str] = []
    try:
        fp.les_inn(fil, base, linjer.append)
        kode = 0
    except SystemExit as slutt:
        kode = slutt.code
    return kode, "\n".join(linjer)


def test_klokka_i_testene_er_fast():
    """Ville feilet hvis en test leste den ekte klokka, eller hvis kveldene i
    oppsettet ikke var kl. 22:00 norsk tid på hver sin børsdag."""
    kilde = Path(__file__).read_text(encoding="utf-8")
    for ekte in ("datetime." + "now(", "date." + "today(", "time." + "time("):
        assert ekte not in kilde
    kvelder = (MANDAG_KVELD, OEYEBLIKK_22_09, ONSDAG_KVELD, TORSDAG_KVELD, FREDAG_KVELD)
    assert [norsk_dato(k) for k in kvelder] == [date(2026, 9, d) for d in (21, 22, 23, 24, 25)]
    assert norsk_dato(LOERDAG_26_09_KL_12) == LOERDAG_26_09


class TestEgenAksje:
    def test_raadet_virker_for_en_egen_aksje(self, stier, monkeypatch, teller):
        """Ville feilet hvis innlesingen brukte de 15 i stedet for lista i
        basen: da avvises NYA, og rådet fra hentingen ender med kode 1."""
        raa, base = stier
        fil = _egen_uten_kurser(raa, base, monkeypatch)
        vurderinger = antall_rader(base, "vurdering")

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert "avvist" not in ut
        assert "Leser inn 16 serier" in ut and "Skrev 16 serier" in ut
        assert _kurser(base, "NYA") == 60
        for symbol in (*FEMTEN, "NYA"):
            assert _sist_hentet(base, symbol) == OEYEBLIKK_22_09
        # AD-7: innlesingen skriver ingen vurdering, heller ikke for NYA.
        assert antall_rader(base, "vurdering") == vurderinger
        assert teller == []

    def test_main_med_les_inn_tar_en_egen_aksje(self, stier, monkeypatch, teller):
        """Ville feilet hvis kommandoen i rådet, --les-inn <fil>, avviste en
        egen aksje, eller hvis den leste nøkkelen eller gjorde et kall."""
        raa, base = stier
        fil = _egen_uten_kurser(raa, base, monkeypatch)

        fp.main(["--les-inn", str(fil)])

        assert _kurser(base, "NYA") == 60
        assert _sist_hentet(base, "NYA") == OEYEBLIKK_22_09
        assert teller == []

    def test_samme_fil_en_gang_til_gir_samme_innhold(self, stier, teller):
        """Ville feilet hvis en fil fra en vanlig henting med en egen aksje
        ikke kunne leses inn igjen: før rettingen ga den kode 1."""
        raa, base = stier
        kjoer_23(raa, base, MANDAG_KVELD)
        med_boersen(base)
        _foelg(base, MANDAG_KVELD + timedelta(hours=1))
        fil, kall, ut = kjoer_23(raa, base, OEYEBLIKK_22_09)
        assert "NYA.OL" in kall and _kurser(base, "NYA") == 60, ut
        foer = alle_kursrader(base)

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert alle_kursrader(base) == foer
        assert len(foer) == 16 * 60
        assert teller == []

    def test_en_aksje_utenfor_lista_avvises_og_den_egne_skrives(self, stier, monkeypatch, teller):
        """Ville feilet hvis innlesingen tok alt som står i fila, eller alt
        som står i lista over Oslo Børs: NYB kan følges, men følges ikke."""
        raa, base = stier
        fil = _egen_uten_kurser(raa, base, monkeypatch)
        bilde = json.loads(fil.read_text(encoding="utf-8"))
        bilde["serier"]["NYB"] = serie_til(TIRSDAG_22_09)
        med = raa.parent / "andre" / fil.name
        med.parent.mkdir()
        med.write_text(json.dumps(bilde), encoding="utf-8")

        kode, ut = _les_inn(med, base)

        assert kode == 1
        avvist = [l for l in ut.splitlines() if "avvist og ikke skrevet" in l]
        assert len(avvist) == 1 and avvist[0].startswith("  NYB:")
        assert _kurser(base, "NYB") == 0 and _sist_hentet(base, "NYB") is None
        assert _kurser(base, "NYA") == 60
        assert "Skrev 16 serier" in ut
        assert teller == []


class TestDagen:
    """Lista leses for børsdagen fila gjelder, regnet av hentet i fila."""

    def _tatt_ut_onsdag(self, raa, base, monkeypatch) -> Path:
        """Som _egen_uten_kurser, og NYA er fjernet og tatt ut fra onsdag
        23.09. Den sto i lista tirsdag 22.09."""
        fil = _egen_uten_kurser(raa, base, monkeypatch)
        _fjern(base, OEYEBLIKK_22_09 + timedelta(hours=1), "NYA")
        linjer = fp.ta_i_bruk_oenskene(base, ONSDAG_23_09)
        assert linjer == ["NYA er tatt ut av lista fra 2026-09-23. Det som er lagret, står."]
        assert "NYA" in _i_lista(base, TIRSDAG_22_09)
        assert "NYA" not in _i_lista(base, ONSDAG_23_09)
        return fil

    def test_en_aksje_som_er_tatt_ut_senere_leses_inn_fra_fila_fra_foer(self, stier, monkeypatch, teller):
        """Ville feilet hvis innlesingen brukte de 15, eller lista slik den
        er i dag og ikke slik den var dagen fila gjelder."""
        raa, base = stier
        fil = self._tatt_ut_onsdag(raa, base, monkeypatch)

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert _kurser(base, "NYA") == 60
        assert _sist_hentet(base, "NYA") == OEYEBLIKK_22_09
        assert teller == []

    def test_en_fil_fra_etter_at_aksjen_er_tatt_ut_avvises(self, stier, monkeypatch, teller):
        """Ville feilet hvis innlesingen tok hver aksje som står i tabellen
        aksje, uten å se på dagen: NYA er tatt ut fra 23.09."""
        raa, base = stier
        self._tatt_ut_onsdag(raa, base, monkeypatch)
        fil = _bilde(raa.parent / "andre", ONSDAG_KVELD, [*FEMTEN, "NYA"], ONSDAG_23_09)

        kode, ut = _les_inn(fil, base)

        assert kode == 1
        assert [l[:6] for l in ut.splitlines() if "avvist og ikke skrevet" in l] == ["  NYA:"]
        assert _kurser(base, "NYA") == 0
        assert _sist_hentet(base, "EQNR") == ONSDAG_KVELD
        assert teller == []

    def test_en_fil_fra_foer_aksjen_kom_inn_avvises(self, stier, monkeypatch, teller):
        """Ville feilet hvis lista ble lest for en annen dag enn den fila
        gjelder: NYA kom inn 22.09, og fila er fra mandag 21.09."""
        raa, base = stier
        _egen_uten_kurser(raa, base, monkeypatch)
        assert "NYA" not in _i_lista(base, date(2026, 9, 21))
        fil = _bilde(raa.parent / "andre", MANDAG_KVELD, [*FEMTEN, "NYA"], date(2026, 9, 21))

        kode, ut = _les_inn(fil, base)

        assert kode == 1
        assert [l[:6] for l in ut.splitlines() if "avvist og ikke skrevet" in l] == ["  NYA:"]
        assert _kurser(base, "NYA") == 0
        assert "Skrev 15 serier" in ut
        assert teller == []

    def test_en_fil_hentet_i_helgen_bruker_lista_for_fredagen(self, stier, teller):
        """Ville feilet hvis dagen var kalenderdagen i hentet og ikke
        børsdagen, som i hentingen: NYA er tatt ut fra lørdag 26.09, og et
        forsøk lørdag gjelder fredag 25.09, da den sto i lista."""
        raa, base = stier
        kjoer_23(raa, base, TORSDAG_KVELD)
        med_boersen(base)
        _foelg(base, TORSDAG_KVELD + timedelta(hours=1))
        _, kall, ut = kjoer_23(raa, base, FREDAG_KVELD)
        assert "NYA.OL" in kall and _kurser(base, "NYA") == 60, ut
        _fjern(base, FREDAG_KVELD + timedelta(minutes=30), "NYA")
        linjer = fp.ta_i_bruk_oenskene(base, FREDAG_25_09)
        assert linjer == ["NYA er tatt ut av lista fra 2026-09-26. Det som er lagret, står."]
        assert "NYA" in _i_lista(base, FREDAG_25_09) and "NYA" not in _i_lista(base, LOERDAG_26_09)
        fil = _bilde(raa.parent / "andre", LOERDAG_26_09_KL_12, [*FEMTEN, "NYA"], FREDAG_25_09)

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert _sist_hentet(base, "NYA") == LOERDAG_26_09_KL_12
        assert teller == []

    def test_en_av_de_15_som_er_tatt_ut_avvises_i_en_fil_fra_etterpaa(self, stier, teller):
        """Ville feilet hvis innlesingen brukte de 15 i stedet for lista i
        basen: DNB er tatt ut fra 23.09, og hentingen henter den ikke."""
        raa, base = stier
        kjoer_23(raa, base, OEYEBLIKK_22_09)
        _fjern(base, OEYEBLIKK_22_09 + timedelta(hours=1), "DNB")
        linjer = fp.ta_i_bruk_oenskene(base, ONSDAG_23_09)
        assert linjer == ["DNB er tatt ut av lista fra 2026-09-23. Det som er lagret, står."]
        fil = _bilde(raa.parent / "andre", ONSDAG_KVELD, FEMTEN, ONSDAG_23_09)

        kode, ut = _les_inn(fil, base)

        assert kode == 1
        assert [l[:6] for l in ut.splitlines() if "avvist og ikke skrevet" in l] == ["  DNB:"]
        assert _sist_hentet(base, "DNB") == OEYEBLIKK_22_09
        assert _sist_hentet(base, "EQNR") == ONSDAG_KVELD
        assert "Skrev 14 serier" in ut
        assert teller == []


class TestDeFemtenSomFoer:
    def test_uten_base(self, stier, teller):
        """Ville feilet hvis innlesingen krevde en base med lista: før
        første henting finnes ingen, og de 15 leses inn som før."""
        raa, base = stier
        fil = _bilde(raa, OEYEBLIKK_22_09, FEMTEN, TIRSDAG_22_09)
        assert not base.exists()

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert len(alle_kursrader(base)) == 15 * 60
        assert antall_rader(base, "vurdering") == 0
        assert teller == []

    def test_en_base_foer_foerste_henting(self, stier, teller):
        """Ville feilet hvis en base som bare er migrert, uten kurser og uten
        egne aksjer, ga en tom liste eller en feil."""
        raa, base = stier
        base.parent.mkdir(parents=True)
        aapne_base(base).close()
        fil = _bilde(raa, OEYEBLIKK_22_09, FEMTEN, TIRSDAG_22_09)

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert len(alle_kursrader(base)) == 15 * 60
        assert teller == []

    def test_en_base_uten_egne_aksjer(self, stier, teller):
        """Ville feilet hvis lista fra basen ga noe annet enn de 15 i en
        base uten egne aksjer, eller hvis innlesingen etter en henting
        endret noe annet enn kursene."""
        raa, base = stier
        kjoer_23(raa, base, MANDAG_KVELD)
        vurderinger = antall_rader(base, "vurdering")
        fil = _bilde(raa.parent / "andre", OEYEBLIKK_22_09, FEMTEN, TIRSDAG_22_09)

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert "Skrev 15 serier" in ut
        for symbol in FEMTEN:
            assert _sist_hentet(base, symbol) == OEYEBLIKK_22_09
        assert antall_rader(base, "vurdering") == vurderinger
        assert teller == []

    def test_en_aksje_utenfor_de_15_avvises_med_samme_melding(self, stier, teller):
        """Ville feilet hvis en base uten egne aksjer tok en aksje utenfor
        de 15, eller hvis meldingen ikke lenger nevnte AKSJEUNIVERS der."""
        raa, base = stier
        kjoer_23(raa, base, MANDAG_KVELD)
        med_boersen(base)
        fil = _bilde(raa.parent / "andre", OEYEBLIKK_22_09, [*FEMTEN, "NYB"], TIRSDAG_22_09)

        kode, ut = _les_inn(fil, base)

        assert kode == 1
        avvist = [l for l in ut.splitlines() if "avvist og ikke skrevet" in l]
        assert len(avvist) == 1 and avvist[0].startswith("  NYB:") and "AKSJEUNIVERS" in avvist[0]
        assert _kurser(base, "NYB") == 0
        assert "Skrev 15 serier" in ut
        assert teller == []

    def test_en_fil_fra_foer_boerskalenderen(self, stier, teller):
        """Ville feilet hvis en fil med hentet før børskalenderen begynner,
        stoppet innlesingen: børsdagen kan ikke slås opp, og de 15 brukes."""
        raa, base = stier
        hentet = OEYEBLIKK_22_09.replace(year=2025)
        fil = _bilde(raa, hentet, FEMTEN, date(2025, 9, 22))

        kode, ut = _les_inn(fil, base)

        assert kode == 0, ut
        assert _sist_hentet(base, "EQNR") == hentet
        assert teller == []
