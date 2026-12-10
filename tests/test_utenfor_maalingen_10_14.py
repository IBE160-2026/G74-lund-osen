"""Story 10.14: hentingen sender «Utenfor målingen» for egne aksjer.

G12 i kodegjennomgangen av v1 (D-AA1 og D-VG3). Spesifikasjonen er
spec-10-14-utenfor-maalingen-i-hentingen.md. Tilstandene lages av hentingen
selv: en egen aksje følges fra valglageret, og kjoer tar den i bruk, henter
den og lager KI-radene med en falsk modell som husker prompten (AD-8). Hver
test lager sin egen base under tmp_path (regel 22), med faste øyeblikk.
Kursene og volumene er oppdiktet, ingen tall fra kildene (regel 16).
"""

import re
import sqlite3
from datetime import date, datetime, timedelta, timezone

import pytest

import app as app_modul
import ferdige_lister
import fetch_prices as fp
import ki_tekst
import lagring_sqlite
import valg
from ki_eksempel import MERKET
from ki_grunnlag import UTENFOR_MAALINGEN
from ki_i_testene import viser_teksten  # Story 8.38 (AK36): som avsnitt eller som oppsett.
from ki_prompt import PROMPTVERSJON, UTENFOR, lag_prompt
from kilogg import Emne
from kursdata import AKSJEUNIVERS
from lagring_sqlite import SqliteKILogg, aapne_base
from test_fetch_prices import NOEKKEL, nok_kvote, serie_med_utslag
from test_ki_tekst import GOD_TEKST, FalskModell
from test_valg import BOERSEN, faste_bransjer, lager, med_boersen  # noqa: F401 (de faste bransjene)

MANDAG = date(2026, 9, 21)
TIRSDAG = date(2026, 9, 22)
MANDAG_KL_22 = datetime(2026, 9, 21, 20, 0, tzinfo=timezone.utc)
TIRSDAG_KL_22 = datetime(2026, 9, 22, 20, 0, tzinfo=timezone.utc)
EGEN = "NYA"
# Omsetningen per dag for den egne aksjen, i NOK: langt under, rett under,
# rett over og langt over de 32 MNOK signalet er målt på.
LANGT_UNDER, RETT_UNDER, RETT_OVER, LANGT_OVER = 100e3, 31.9e6, 32.1e6, 500e6
LINJA = "ingen aksje får merket «Utenfor målingen»"


class HuskendeModell(FalskModell):
    """Husker hver prompt, og svarer med setningen om merket når prompten ber
    om den, som eksempelteksten (ki_eksempel.MERKET)."""

    def __init__(self):
        super().__init__()
        self.prompter: list[str] = []

    def lag_tekst(self, prompt):
        self.prompter.append(prompt)
        self.tekst = GOD_TEKST + (f" {MERKET}" if UTENFOR in prompt else "")
        return super().lag_tekst(prompt)


def serien(dag: date, omsetning: float | None = None) -> list[dict]:
    """serie_med_utslag, og med omsetning den samme omsetningen hver dag:
    volumet er omsetningen delt på kursen, så medianen blir omsetningen."""
    serie = serie_med_utslag(dag)
    if omsetning is None:
        return serie
    return [{**rad, "volume": round(omsetning / rad["close"])} for rad in serie]


def hent(raa, base, oeyeblikk, modell, omsetning=None):
    """kjoer med en falsk EODHD og modellen. Den egne aksjen får omsetningen,
    de andre serie_med_utslag. Gir (kode, tickerne det ble spurt om, utskriften)."""
    linjer, kall = [], []
    dag = oeyeblikk.astimezone(valg.OSLO).date()

    def tell(ticker, *_):
        kall.append(ticker)
        return serien(dag, omsetning if ticker.split(".")[0] == EGEN else None)

    kode = 0
    try:
        fp.kjoer(raa, base, oeyeblikk, NOEKKEL, tell, linjer.append, les_kvote=nok_kvote, modell=modell)
    except SystemExit as slutt:
        kode = slutt.code
    return kode, kall, "\n".join(linjer)


def foelg(base, kode=EGEN, bransje="Kraft"):
    """Ønsket fra siden, gjennom valglageret."""
    l = lager(base)
    try:
        l.folg(kode, bransje)
    finally:
        l._t.close()


def sql(base, setning, *argumenter):
    t = sqlite3.connect(base)
    try:
        with t:
            t.execute(setning, argumenter)
    finally:
        t.close()


def radene(base, dato=TIRSDAG) -> dict:
    """KI-radene for aksjene i lista, per symbol."""
    tilkobling = aapne_base(base)
    try:
        logg = SqliteKILogg(tilkobling, lambda: TIRSDAG_KL_22)
        symboler = [s for (s,) in tilkobling.execute("SELECT symbol FROM aksje WHERE ut IS NULL ORDER BY rowid")]
        return {s: logg.les(Emne.aksje(s, dato)) for s in symboler}
    finally:
        tilkobling.close()


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


@pytest.fixture
def siden(stier, monkeypatch):
    """Siden leser testbasen, dagen etter hentingen tirsdag."""
    _, base = stier

    def side(sti: str) -> str:
        monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 9, 23, 12, 0).astimezone())
        app_modul.app.config["TESTING"] = True
        svar = app_modul.app.test_client().get(sti)
        assert svar.status_code == 200
        return svar.data.decode("utf-8")

    return side


def med_egen(stier, omsetning=LANGT_UNDER) -> HuskendeModell:
    """NYA følges fra siden, og hentingen tirsdag tar den i bruk, henter den
    og lager KI-radene. Gir modellen med promptene."""
    raa, base = stier
    med_boersen(base)
    foelg(base)
    modell = HuskendeModell()
    kode, kall, ut = hent(raa, base, TIRSDAG_KL_22, modell, omsetning)
    assert kode == 0, ut
    assert f"{EGEN}.OL" in kall and len(kall) == len(AKSJEUNIVERS) + 2, kall
    return modell


def har_merket_paa_siden(side: str) -> bool:
    return '<p class="utenfor-linje"><span class="utenformerke"' in side


def ki_teksten(side: str) -> str:
    """KI-teksten på aksjesiden, uten uthevingen av ordene i ordlista."""
    # Story 8.38 (AK36): som avsnitt eller som oppsett.
    from ki_i_testene import ki_blokken

    blokk = ki_blokken(side)
    assert blokk, "siden har ingen KI-tekst"
    return re.sub(r"<[^>]+>", "", blokk)


class TestHentingenSenderMerket:
    def test_en_egen_aksje_utenfor_maalingen_faar_merket(self, stier):
        """(a) Ville feilet hvis hentingen sendte grunnlaget uten merket for en
        egen aksje som omsettes for under 32 MNOK (G12): grunnlaget i
        KI-raden har merket, og prompten modellen fikk for aksjen, har linja
        i UTENFOR."""
        modell = med_egen(stier, LANGT_UNDER)
        rad = radene(stier[1])[EGEN]
        assert rad is not None and rad.grunnlag.get("merke") == UTENFOR_MAALINGEN
        prompten = lag_prompt(rad.grunnlag)
        assert UTENFOR in prompten and prompten in modell.prompter
        assert sum(UTENFOR in p for p in modell.prompter) == 1

    def test_raden_med_merket_bestaar_og_har_setningen(self, stier):
        """(a) Ville feilet hvis raden med merket ble stoppet av kontrollen
        eller ikke fikk teksten modellen ga, med setningen om at grensene
        ikke er målt på aksjen. Promptversjonen er den samme som for de
        andre, fordi prompten ikke er endret."""
        med_egen(stier, LANGT_UNDER)
        rader = radene(stier[1])
        assert rader[EGEN].besto and rader[EGEN].tekst == f"{GOD_TEKST} {MERKET}"
        assert {r.promptversjon for r in rader.values()} == {PROMPTVERSJON}

    def test_en_egen_aksje_innenfor_maalingen_faar_ikke_merket(self, stier):
        """(b) Ville feilet hvis hver egen aksje fikk merket, også en som
        omsettes for over 32 MNOK: da sier siden ikke «Utenfor målingen», og
        teksten skal ikke si det heller."""
        modell = med_egen(stier, LANGT_OVER)
        rad = radene(stier[1])[EGEN]
        assert rad is not None and rad.besto and "merke" not in rad.grunnlag
        assert lag_prompt(rad.grunnlag) in modell.prompter
        assert not any(UTENFOR in p for p in modell.prompter)

    def test_de_15_faar_ikke_merket_med_en_egen_aksje_i_lista(self, stier):
        """(f) Ville feilet hvis merket for den egne aksjen også kom på de 15,
        som alle omsettes for under 32 MNOK i testbasen: merket gjelder bare
        egne aksjer, som på siden."""
        med_egen(stier, LANGT_UNDER)
        rader = radene(stier[1])
        assert set(rader) == {a.symbol for a in AKSJEUNIVERS} | {EGEN}
        for aksje in AKSJEUNIVERS:
            assert rader[aksje.symbol].besto and "merke" not in rader[aksje.symbol].grunnlag, aksje.symbol


class TestDe15ErSomFoer:
    def test_uten_egne_aksjer_sendes_ikke_merket(self, stier):
        """(f) Ville feilet hvis en av de 15 fikk merket fordi omsetningen i
        basen er lav eller ikke målt, eller hvis grunnlaget for dem fikk et
        annet felt enn før."""
        raa, base = stier
        modell = HuskendeModell()
        kode, kall, ut = hent(raa, base, TIRSDAG_KL_22, modell)
        assert kode == 0 and len(kall) == len(AKSJEUNIVERS) + 1, ut
        rader = radene(base)
        assert len(rader) == len(AKSJEUNIVERS) and all(r.besto for r in rader.values())
        assert not any(UTENFOR in p for p in modell.prompter)
        assert set(rader["EQNR"].grunnlag) == {
            "trend",
            "bevegelse",
            "interesse",
            "styrke",
            "retning",
            "hovedindeksen",
            "aksjen",
            "siste_5_kunne_telles",
            "siste_5_samme_vei",
        }
        assert "15 besto kontrollen, 0 ble stoppet av kontrollen, og modellen feilet for 0." in ut
        assert LINJA not in ut

    def test_uten_egne_aksjer_regnes_ikke_medianene(self, stier, monkeypatch):
        """(f) Ville feilet hvis hentingen regnet medianene av kursene for de
        15 hver kveld uten at noen aksje kan få merket."""

        def ikke_kall(*_):
            raise AssertionError("medianene skulle ikke vært regnet uten egne aksjer")

        monkeypatch.setattr(ferdige_lister, "medianene", ikke_kall)
        raa, base = stier
        kode, _, ut = hent(raa, base, TIRSDAG_KL_22, HuskendeModell())
        assert kode == 0 and "15 besto kontrollen" in ut


class TestSammeRegelSomSiden:
    @pytest.mark.parametrize(
        "omsetning, utenfor",
        [(LANGT_UNDER, True), (RETT_UNDER, True), (RETT_OVER, False), (LANGT_OVER, False)],
    )
    def test_paa_hver_side_av_grensen(self, stier, siden, omsetning, utenfor):
        """(c) Ville feilet hvis hentingen og siden satte grensen ulikt, for
        eksempel med målingen i 2.13 i stedet for medianen av kursene
        (8.11c), eller med en annen grense enn 32 MNOK: merket i grunnlaget
        og merket på aksjesiden følger hverandre på hver side av grensen."""
        med_egen(stier, omsetning)
        rad = radene(stier[1])[EGEN]
        assert ("merke" in rad.grunnlag) is utenfor
        assert har_merket_paa_siden(siden(f"/aksje/{EGEN}")) is utenfor

    def test_en_hoey_maaling_i_2_13_gaar_ikke_foran_kursene(self, stier, siden):
        """(c) Ville feilet hvis hentingen leste den siste målingen i
        omsetning for en aksje appen har kurser for: siden regner medianen
        av kursene (8.11c), og da er aksjen utenfor."""
        raa, base = stier
        med_boersen(base)
        foelg(base)
        sql(
            base,
            "INSERT INTO omsetning (symbol, maalt, fra, til, handelsdager, dager_uten_volum, rader_uten_tall, "
            "median_omsetning, feil) VALUES (?, '2026-09-21T20:00:00+00:00', '2026-06-21', '2026-09-21', 60, 0, 0, ?, NULL)",
            EGEN,
            LANGT_OVER,
        )
        kode, _, ut = hent(raa, base, TIRSDAG_KL_22, HuskendeModell(), LANGT_UNDER)
        assert kode == 0, ut
        assert radene(base)[EGEN].grunnlag.get("merke") == UTENFOR_MAALINGEN
        assert har_merket_paa_siden(siden(f"/aksje/{EGEN}"))

    def test_en_egen_aksje_som_ikke_er_maalt(self, stier, siden):
        """(c), (d) Ville feilet hvis en egen aksje uten måling og uten en
        median av kursene ikke fikk merket, eller stoppet KI-teksten: aksjen
        er tatt inn mandag og står ikke lenger i boersliste tirsdag, så
        medianen regnes ikke av kursene, og omsetning har ingen rad for den.
        Siden sier «ikke målt ennå», og teksten lages med merket."""
        raa, base = stier
        med_boersen(base)
        foelg(base)
        kode, _, ut = hent(raa, base, MANDAG_KL_22, None, LANGT_OVER)
        assert kode == 0, ut
        sql(base, "DELETE FROM boersliste WHERE kode = ?", EGEN)
        modell = HuskendeModell()
        kode, _, ut = hent(raa, base, TIRSDAG_KL_22, modell, LANGT_OVER)
        assert kode == 0 and LINJA not in ut, ut
        rader = radene(base)
        assert len(rader) == len(AKSJEUNIVERS) + 1 and all(r is not None and r.besto for r in rader.values())
        assert rader[EGEN].grunnlag.get("merke") == UTENFOR_MAALINGEN
        assert sum(UTENFOR in p for p in modell.prompter) == 1
        side = siden(f"/aksje/{EGEN}")
        assert har_merket_paa_siden(side) and "Omsetningen er ikke målt ennå." in side

    def test_hentingen_og_siden_spoer_den_samme_funksjonen(self, stier, siden, monkeypatch):
        """(c) Ville feilet hvis hentingen eller siden hadde sin egen kopi av
        regelen: begge spør ferdige_lister.egne_utenfor. Med en annen regel
        der, her at ingen egen aksje er utenfor, følger begge den."""
        assert callable(getattr(ferdige_lister, "egne_utenfor", None)), "den felles funksjonen mangler"
        spurt = []

        def ingen_utenfor(tilkobling, medianer=None):
            spurt.append(medianer is None)
            return frozenset()

        monkeypatch.setattr(ferdige_lister, "egne_utenfor", ingen_utenfor)
        med_egen(stier, LANGT_UNDER)
        assert spurt == [True], "hentingen skulle spurt én gang"
        assert "merke" not in radene(stier[1])[EGEN].grunnlag
        assert not har_merket_paa_siden(siden(f"/aksje/{EGEN}"))
        assert len(spurt) == 2, "siden skulle spurt den samme funksjonen"

    def test_den_felles_funksjonen_gir_bare_egne_aksjer_i_lista(self, stier):
        """(c) Ville feilet hvis den felles funksjonen ga en av de 15, eller
        en egen aksje som er tatt ut av lista, eller ikke ga den egne aksjen
        i lista som omsettes for under 32 MNOK."""
        med_egen(stier, LANGT_UNDER)
        tilkobling = aapne_base(stier[1])
        try:
            assert ferdige_lister.egne_utenfor(tilkobling) == frozenset({EGEN})
            with tilkobling:
                tilkobling.execute(
                    "UPDATE aksje SET ut = ? WHERE symbol = ?", ((TIRSDAG + timedelta(days=1)).isoformat(), EGEN)
                )
            assert ferdige_lister.egne_utenfor(tilkobling) == frozenset()
        finally:
            tilkobling.close()


class TestNaarOmsetningenIkkeKanLeses:
    def _uleselig(self, stier):
        """NYA tatt inn mandag. Tirsdag står den ikke i boersliste, og den
        siste målingen har et tidspunkt som ikke kan leses."""
        raa, base = stier
        med_boersen(base)
        foelg(base)
        kode, _, ut = hent(raa, base, MANDAG_KL_22, None)
        assert kode == 0, ut
        sql(base, "DELETE FROM boersliste WHERE kode = ?", EGEN)
        sql(
            base,
            "INSERT INTO omsetning (symbol, maalt, fra, til, handelsdager, dager_uten_volum, rader_uten_tall, "
            "median_omsetning, feil) VALUES (?, 'ikke en dato', '2026-06-21', '2026-09-21', 60, 0, 0, ?, NULL)",
            EGEN,
            LANGT_OVER,
        )
        return raa, base

    def test_tekstene_lages_uten_merket_og_utskriften_sier_det(self, stier):
        """(d) Ville feilet hvis en måling som ikke kan leses, stoppet
        KI-teksten for alle aksjene eller hentingen (NFR-04), eller hvis
        utskriften ikke sa at merket ikke ble sendt."""
        raa, base = self._uleselig(stier)
        modell = HuskendeModell()
        kode, _, ut = hent(raa, base, TIRSDAG_KL_22, modell)
        assert kode == 0, ut
        rader = radene(base)
        assert len(rader) == len(AKSJEUNIVERS) + 1 and all(r is not None and r.besto for r in rader.values())
        assert "merke" not in rader[EGEN].grunnlag and not any(UTENFOR in p for p in modell.prompter)
        assert LINJA in ut and "ValueError" in ut
        assert "16 besto kontrollen, 0 ble stoppet av kontrollen, og modellen feilet for 0." in ut
        assert "KI-teksten stoppet" not in ut

    def test_en_basefeil_stopper_heller_ikke_tekstene(self, stier):
        """(d) Gjennomgangen 30.11 (VG1): ville feilet hvis en basefeil når
        omsetningen leses, stoppet KI-teksten for alle aksjene («KI-teksten
        stoppet»), eller hvis utskriften ikke sa feiltypen. NYA er tatt inn
        mandag og står ikke lenger i boersliste tirsdag, så målingen fra 2.13
        er eneste kilde, og tabellen omsetning er borte: oppslaget gir
        sqlite3.OperationalError."""
        raa, base = stier
        med_boersen(base)
        foelg(base)
        kode, _, ut = hent(raa, base, MANDAG_KL_22, None)
        assert kode == 0, ut
        sql(base, "DELETE FROM boersliste WHERE kode = ?", EGEN)
        sql(base, "DROP TABLE omsetning")
        modell = HuskendeModell()
        kode, _, ut = hent(raa, base, TIRSDAG_KL_22, modell)
        assert kode == 0, ut
        rader = radene(base)
        assert len(rader) == len(AKSJEUNIVERS) + 1 and all(r is not None and r.besto for r in rader.values())
        assert "merke" not in rader[EGEN].grunnlag and not any(UTENFOR in p for p in modell.prompter)
        assert LINJA in ut and "OperationalError" in ut
        assert "16 besto kontrollen, 0 ble stoppet av kontrollen, og modellen feilet for 0." in ut
        assert "KI-teksten stoppet" not in ut

    def test_siden_viser_heller_ikke_merket_da(self, stier, siden):
        """(d) Ville feilet hvis hentingen og siden gjorde ulikt når
        omsetningen ikke kan leses: siden viser ikke merket da, og hentingen
        sender det ikke."""
        raa, base = self._uleselig(stier)
        kode, _, ut = hent(raa, base, TIRSDAG_KL_22, HuskendeModell())
        assert kode == 0, ut
        assert not har_merket_paa_siden(siden(f"/aksje/{EGEN}"))

    def test_bare_lesing(self, stier):
        """(d) Ville feilet hvis oppslaget av merket skrev i basen: den
        felles funksjonen får en tilkobling som bare kan lese, og gir samme
        svar."""
        med_egen(stier, LANGT_UNDER)
        tilkobling = aapne_base(stier[1], kjoer_migrasjoner=False, skrivebeskyttet=True)
        try:
            assert ferdige_lister.egne_utenfor(tilkobling) == frozenset({EGEN})
        finally:
            tilkobling.close()


class TestSiden:
    def test_aksjesiden_viser_teksten_for_raden_med_merket(self, stier, siden):
        """(e) Ville feilet hvis en rad med merket i grunnlaget ikke ble vist
        på aksjesiden, for eksempel fordi visningen krevde at grunnlaget bare
        har feltene fra vurderingen: siden viser merket ved navnet og
        KI-teksten med setningen om at grensene ikke er målt på aksjen."""
        med_egen(stier, LANGT_UNDER)
        side = siden(f"/aksje/{EGEN}")
        assert har_merket_paa_siden(side)
        assert MERKET in ki_teksten(side)
        assert "Laget av KI." in side

    def test_en_av_de_15_har_teksten_uten_setningen(self, stier, siden):
        """(e), (f) Ville feilet hvis teksten for en av de 15 fikk setningen
        om merket, eller siden ga den merket."""
        med_egen(stier, LANGT_UNDER)
        side = siden("/aksje/EQNR")
        assert viser_teksten(side, GOD_TEKST)
        assert MERKET not in side and not har_merket_paa_siden(side)

    def test_en_eldre_rad_uten_merket_vises_som_foer(self, stier, siden):
        """(e) Ville feilet hvis en rad laget før rettingen, uten merket i
        grunnlaget, ikke lenger ble vist for en aksje siden merker: raden for
        mandag er laget med regelen fra før (her: ingen egen aksje utenfor),
        og vises på siden for mandag med merket ved navnet."""
        raa, base = stier
        med_boersen(base)
        foelg(base)
        with pytest.MonkeyPatch.context() as lapp:
            lapp.setattr(ki_tekst, "ki_grunnlag", lambda v, *, utenfor_maalingen, **kw: _uten_merket(v, **kw))
            kode, _, ut = hent(raa, base, MANDAG_KL_22, HuskendeModell(), LANGT_UNDER)
        assert kode == 0, ut
        # Gjennomgangen 30.11 (VG3): også tirsdagens henting skal ende med kode 0.
        kode, _, ut = hent(raa, base, TIRSDAG_KL_22, HuskendeModell(), LANGT_UNDER)
        assert kode == 0, ut
        assert "merke" not in radene(base, MANDAG)[EGEN].grunnlag
        assert radene(base)[EGEN].grunnlag.get("merke") == UTENFOR_MAALINGEN
        side = siden(f"/aksje/{EGEN}?periode=velg&dag={MANDAG.isoformat()}")
        assert har_merket_paa_siden(side)
        assert viser_teksten(side, GOD_TEKST)


def _uten_merket(vurdering, **kw):
    from ki_grunnlag import ki_grunnlag

    return ki_grunnlag(vurdering, utenfor_maalingen=False, **kw)


def test_tidspunktene_er_boersdager_etter_kl_22():
    """Ville feilet hvis de faste øyeblikkene ikke var kl. 22:00 i Oslo en
    mandag og en tirsdag: da ville hentingen stoppet av tidskontrollen, og
    testene over ville ikke prøvd KI-teksten."""
    for oeyeblikk, dag in ((MANDAG_KL_22, MANDAG), (TIRSDAG_KL_22, TIRSDAG)):
        lokal = oeyeblikk.astimezone(valg.OSLO)
        assert (lokal.date(), lokal.hour) == (dag, 22) and dag.weekday() < 5
    assert TIRSDAG - MANDAG == timedelta(days=1)
