"""Story 2.24: et delvis svar erstatter ikke et helt år med kurser (G6 i
kodegjennomgangen av v1, B-ECH1).

Spesifikasjonen er spec-2-24-delvis-svar-erstatter-ikke-aaret.md. Tilstandene
lages av hentingen selv: først en kveld med et helt år for alle aksjene, så
en kveld der svaret for DNB er delvis. Alle øyeblikk er faste. Hver test har
sin egen base og sine egne råfiler under tmp_path (regel 22), og ingen test
gjør nettkall (AD-8). Seriene er oppdiktede tall fra serie_til.
"""

import json
import re
from datetime import date, datetime, timedelta

import pytest

import fetch_prices as fp
from kursdata import AKSJEUNIVERS
from lagring_sqlite import aapne_base
from test_fetch_prices import (
    ETTER_30_MIN,
    MANDAG_21_09,
    NOEKKEL,
    OEYEBLIKK_22_09,
    TIRSDAG_22_09,
    kjoer_23,
    kjoer_23_kode,
    nok_kvote,
    serie_til,
    sha,
    vurderingene,
)
from vurderingsdata import Grunn, Vurdering

MANDAG_KVELD = OEYEBLIKK_22_09 - timedelta(days=1)
# Et helt år i testene: 250 rader, alle innenfor de 364 dagene hentingen dekker.
AAR = 250
DELVIS = 5
# Flest rader en serie fra serie_til kan ha i året, når den slutter mandag.
HELT_AAR = 360
KRAVET = 175
# Første dag i året en henting 22.09 skulle dekke (bygg_intervall).
FRA_22_09 = TIRSDAG_22_09 - timedelta(days=fp.DAGER_TILBAKE)
ANDRE = [a.symbol for a in AKSJEUNIVERS if a.symbol != "DNB"]


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


@pytest.fixture
def uten_kall(monkeypatch):
    """Innlesingen leser ingen nøkkel og gjør ingen kall. Hentingen i
    oppsettet får hentefunksjonen, nøkkelen og kvoten som argumenter og går
    ikke hit."""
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


def _henter(siste: date, dnb=AAR):
    """En henter der DNB får dnb rader, eller radene som er gitt, eller
    feiler når dnb er None. De andre får et helt år til og med siste."""

    def hent(ticker, *_):
        if ticker != "DNB.OL":
            return serie_til(siste, AAR)
        if dnb is None:
            raise RuntimeError("nei")
        return serie_til(siste, dnb) if isinstance(dnb, int) else dnb

    return hent


def _kurs(base, symbol: str = "DNB") -> list[tuple]:
    tilkobling = aapne_base(base)
    try:
        return tilkobling.execute("SELECT * FROM kurs WHERE symbol = ? ORDER BY dato", (symbol,)).fetchall()
    finally:
        tilkobling.close()


def _datoer(base, symbol: str = "DNB") -> list[str]:
    tilkobling = aapne_base(base)
    try:
        return [d for (d,) in tilkobling.execute("SELECT dato FROM kurs WHERE symbol = ? ORDER BY dato", (symbol,))]
    finally:
        tilkobling.close()


def _hentet(base, symbol: str = "DNB") -> str | None:
    tilkobling = aapne_base(base)
    try:
        rad = tilkobling.execute("SELECT hentet FROM kursserie WHERE symbol = ?", (symbol,)).fetchone()
        return rad[0] if rad else None
    finally:
        tilkobling.close()


def _mandag(stier, dnb=AAR) -> list[tuple]:
    """Mandag 21.09 kl. 22: kveldens henting, med et helt år for de andre og
    dnb for DNB. Gir radene basen har for DNB etterpå."""
    raa, base = stier
    # Feiler DNB, ender kvelden med kode 1 (svar 5 i 2.3).
    kjoer = kjoer_23_kode if dnb is None else kjoer_23
    kjoer(raa, base, MANDAG_KVELD, _henter(MANDAG_21_09, dnb))
    return _kurs(base)


def _tirsdag(stier, dnb=DELVIS, oeyeblikk: datetime = OEYEBLIKK_22_09):
    """Tirsdag 22.09: (kode, kall, utskrift), med kode 0 når kjøringen
    fullfører. Hjelperen krever ingen kode, så testene som bare er vakter,
    ikke feiler i oppsettet."""
    raa, base = stier
    linjer, kall = [], []
    hent = _henter(TIRSDAG_22_09, dnb)

    def tell(ticker, *a):
        kall.append(ticker)
        return hent(ticker, *a)

    kode = 0
    try:
        fp.kjoer(raa, base, oeyeblikk, NOEKKEL, tell, linjer.append, les_kvote=nok_kvote)
    except SystemExit as slutt:
        kode = slutt.code
    return kode, kall, "\n".join(linjer)


def _linjene_om(ut: str, symbol: str = "DNB") -> list[str]:
    return [linje for linje in ut.splitlines() if re.search(rf"\b{symbol}\b", linje)]


class TestDelvisSvar:
    """Kontrollpunktene i storyen: året står, utskriften sier det, kode 1."""

    def test_et_delvis_svar_med_dagens_rad_erstatter_ikke_aaret(self, stier):
        """Mandag lagres et helt år for DNB. Tirsdag har svaret for DNB fem
        rader, den siste fra dagen. Ville feilet hvis de fem radene ble
        lagret over året: basen hadde da hatt 5 rader for DNB, ikke 250."""
        raa, base = stier
        foer = _mandag(stier)
        hentet_foer = _hentet(base)
        assert len(foer) == AAR

        _tirsdag(stier)

        assert _kurs(base) == foer
        assert _hentet(base) == hentet_foer == MANDAG_KVELD.isoformat()

    def test_de_andre_aksjene_skrives_som_foer(self, stier):
        """Ville feilet hvis et delvis svar for én aksje stoppet de andre
        (AD-15): de 14 andre har tirsdagens rad og tirsdagens tid."""
        raa, base = stier
        _mandag(stier)
        _tirsdag(stier)
        for symbol in ANDRE:
            assert _datoer(base, symbol)[-1] == TIRSDAG_22_09.isoformat(), symbol
            assert _hentet(base, symbol) == OEYEBLIKK_22_09.isoformat(), symbol

    def test_utskriften_sier_hva_som_skjedde_uten_kurser(self, stier):
        """Ville feilet hvis hentingen var stille om at svaret ikke ble
        skrevet, eller hvis linjene om aksjen hadde en kurs eller et volum
        (regel 16): bare antall og datoer."""
        _mandag(stier)
        _, _, ut = _tirsdag(stier)

        linja = next(linje for linje in ut.splitlines() if linje.startswith("  DNB: ikke skrevet"))
        assert f"Svaret har {DELVIS} børsdager" in linja
        assert f"under kravet på {KRAVET} (FR-406)" in linja
        assert f"basen har {AAR} fra og med {FRA_22_09.isoformat()}" in linja
        assert "serien i basen står som den var" in linja
        assert "1 aksjer ble ikke skrevet til basen: DNB." in ut
        assert fp.IGJEN_SENERE in ut
        assert f"Skrev {len(ANDRE)} serier til basen" in ut
        for linje in _linjene_om(ut):
            # Storynumrene i teksten («story 2.24») er ikke tall fra kilden.
            uten_story = re.sub(r"story \d+\.\d+\w*", "", linje)
            assert not re.search(r"\d[.,]\d", uten_story), linje
            assert "1000" not in linje, linje

    def test_kjoeringen_ender_med_kode_1_og_grunnen_symbol_feilet(self, stier):
        """Aksjen står som en som mangler dagens kurs, slik andre feil gjør.
        Ville feilet hvis kjøringen endte med 0, eller hvis DNB fikk en
        vurdering regnet av mandagens kurser som om de var tirsdagens."""
        raa, base = stier
        _mandag(stier)
        kode, kall, _ = _tirsdag(stier)

        assert kode == 1 and len(kall) == len(AKSJEUNIVERS) + 1
        rader = vurderingene(base, TIRSDAG_22_09)
        assert rader["DNB"][0] == Grunn.SYMBOL_FEILET
        assert all(isinstance(rader[symbol][0], Vurdering) for symbol in ANDRE)
        assert fp.manglende_i_basen(base, TIRSDAG_22_09) == ["DNB"]

    def test_raafila_har_svaret_slik_det_kom(self, stier):
        """AD-6: fila skrives som før, med det delvise svaret, og mandagens
        fil står. Ville feilet hvis rettingen tok svaret ut av fila eller
        førte det som en feil der."""
        raa, base = stier
        _mandag(stier)
        mandagsfila = raa / fp.filnavn(MANDAG_21_09)
        foer = sha(mandagsfila)

        _tirsdag(stier)

        bilde = json.loads((raa / fp.filnavn(TIRSDAG_22_09)).read_text(encoding="utf-8"))
        assert bilde["serier"]["DNB"] == serie_til(TIRSDAG_22_09, DELVIS)
        assert bilde["feil"] == {} and len(bilde["serier"]) == len(AKSJEUNIVERS)
        assert bilde["hentet"] == OEYEBLIKK_22_09.isoformat()
        assert sha(mandagsfila) == foer


class TestNyttForsoek:
    """Samme kveld: aksjen mangler dagens kurs, så et nytt forsøk henter den."""

    def test_et_nytt_forsoek_med_fullt_svar_bytter_serien(self, stier):
        """Ville feilet hvis det delvise svaret var lagret: DNB hadde da
        hatt dagens kurs, og ingen kjøring samme kveld hadde hentet den
        igjen. Vurderingen skrives over grunnen (2.3b)."""
        raa, base = stier
        _mandag(stier)
        _tirsdag(stier)
        kursfil = raa / fp.filnavn(TIRSDAG_22_09)
        foer = sha(kursfil)

        fil, kall, ut = kjoer_23(raa, base, ETTER_30_MIN, _henter(TIRSDAG_22_09))

        assert kall == ["DNB.OL"]
        assert fil == raa / "forsoek2-raa-2026-09-22.json"
        assert sha(kursfil) == foer
        datoer = _datoer(base)
        assert len(datoer) == AAR and datoer[-1] == TIRSDAG_22_09.isoformat()
        assert _hentet(base) == ETTER_30_MIN.isoformat()
        assert isinstance(vurderingene(base, TIRSDAG_22_09, ETTER_30_MIN)["DNB"][0], Vurdering)
        assert "Alle 15 aksjene har kursen" in ut

    def test_et_nytt_forsoek_med_delvis_svar_igjen_roerer_ikke_aaret(self, stier):
        """Regelen gjelder også i nytt_forsoek, som skriver gjennom samme
        skriv_til_basen. Ville feilet hvis forsøket lagret de fem radene.
        Kode 1, og forsøksfila har svaret (AD-6)."""
        raa, base = stier
        foer = _mandag(stier)
        _tirsdag(stier)

        kode, kall, ut = _tirsdag(stier, oeyeblikk=ETTER_30_MIN)

        assert kode == 1 and kall == ["DNB.OL"]
        assert _kurs(base) == foer
        assert "  DNB: ikke skrevet" in ut
        assert "Mangler fortsatt kursen" in ut and "1 aksjer: DNB" in ut
        bilde = json.loads((raa / "forsoek2-raa-2026-09-22.json").read_text(encoding="utf-8"))
        assert len(bilde["serier"]["DNB"]) == DELVIS
        assert vurderingene(base, TIRSDAG_22_09, ETTER_30_MIN)["DNB"][0] == Grunn.SYMBOL_FEILET


class TestNyAksjeOgKortSerie:
    """Det som virker i dag, virker fortsatt: en aksje uten kurser fra før,
    og en kort serie som holder seg omtrent like lang."""

    def test_en_aksje_uten_kurser_fra_foer_lagres_med_det_svaret_gir(self, stier):
        """DNB feilet mandag og har ingen kurser. Tirsdag gir svaret 30
        rader, under kravet. Ville feilet hvis kravet om 175 børsdager
        gjaldt en aksje uten kurser fra før: en aksje som nettopp er fulgt,
        eller som er notert for kort tid siden, ville aldri blitt lagret."""
        raa, base = stier
        assert _mandag(stier, dnb=None) == []

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, 30))

        assert fil == raa / fp.filnavn(TIRSDAG_22_09)
        datoer = _datoer(base)
        assert len(datoer) == 30 and datoer[-1] == TIRSDAG_22_09.isoformat()
        assert "ikke skrevet" not in ut
        assert vurderingene(base, TIRSDAG_22_09)["DNB"][0] != Grunn.SYMBOL_FEILET

    def test_en_tom_base_tar_korte_serier_for_alle(self, stier):
        """Den første kvelden i en tom base, med 60 rader for hver aksje,
        som de fleste testene av hentingen. Ville feilet hvis regelen
        krevde 175 børsdager av alle."""
        raa, base = stier
        fil, _, ut = kjoer_23(raa, base, MANDAG_KVELD, lambda *_: serie_til(MANDAG_21_09, 60))
        assert fil is not None and "ikke skrevet" not in ut
        assert all(len(_datoer(base, a.symbol)) == 60 for a in AKSJEUNIVERS)

    @pytest.mark.parametrize("mandag, tirsdag", [(30, 31), (60, 60), (64, 63), (100, 95), (174, 174)])
    def test_en_kort_serie_skrives_ogsaa_naar_den_mister_noen_dager(self, stier, mandag, tirsdag):
        """En aksje notert for kort tid siden har under 175 børsdager kveld
        etter kveld, og kilden kan ta bort en rad eller to. Ville feilet
        hvis et svar under kravet aldri erstattet en serie som er lagret,
        eller hvis ett svar med en dag færre låste serien for alltid."""
        raa, base = stier
        _mandag(stier, dnb=mandag)

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, tirsdag))

        assert fil is not None and "ikke skrevet" not in ut
        datoer = _datoer(base)
        assert len(datoer) == tirsdag and datoer[-1] == TIRSDAG_22_09.isoformat()
        assert _hentet(base) == OEYEBLIKK_22_09.isoformat()


class TestFulltSvar:
    def test_et_fullt_svar_erstatter_serien_som_i_dag(self, stier):
        """FR-406: etter en henting har basen nøyaktig radene i siste svar,
        også når svaret har en annen justert kurs for en gammel dag. Ville
        feilet hvis rettingen lot gamle rader stå ved siden av de nye, eller
        skjøtet dagens rad på (AD-5)."""
        raa, base = stier
        foer = _mandag(stier)
        nytt = serie_til(TIRSDAG_22_09, AAR)
        nytt[10]["adjusted_close"] = nytt[10]["adjusted_close"] - 1.5

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, nytt))

        assert fil is not None and "ikke skrevet" not in ut
        etter = _kurs(base)
        assert [rad[1] for rad in etter] == [rad["date"] for rad in nytt]
        assert [rad[3] for rad in etter] == [rad["adjusted_close"] for rad in nytt]
        assert foer[0][1] not in {rad[1] for rad in etter}
        assert _hentet(base) == OEYEBLIKK_22_09.isoformat()


class TestGrensene:
    """Regelen: under 175 børsdager, og under halvparten av det basen har i
    samme år."""

    def test_akkurat_kravet_skrives(self, stier):
        """Basen har 360 rader for DNB i året, og svaret har 175, under
        halvparten. 175 børsdager er kravet i FR-406, så svaret skrives.
        Ville feilet hvis grensen var «175 eller færre», eller hvis bare
        halvparten ble sjekket."""
        raa, base = stier
        assert len(_mandag(stier, dnb=HELT_AAR)) == HELT_AAR

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, KRAVET))

        assert fil is not None and "ikke skrevet" not in ut
        assert len(_datoer(base)) == KRAVET

    def test_en_under_kravet_skrives_ikke_naar_det_er_under_halvparten(self, stier):
        """174 børsdager mot 360 i basen. Ville feilet hvis grensen for
        kravet var en lavere, eller hvis kravet ikke ble sjekket."""
        raa, base = stier
        foer = _mandag(stier, dnb=HELT_AAR)

        kode, _, ut = _tirsdag(stier, dnb=KRAVET - 1)

        assert kode == 1 and _kurs(base) == foer
        assert f"Svaret har {KRAVET - 1} børsdager" in ut
        assert f"basen har {HELT_AAR} fra og med {FRA_22_09.isoformat()}" in ut

    # Endret 30.11 etter gruppens svar kl. 20:34–20:40: (100, 50) og (61, 31)
    # sto her. Begge er under 51 børsdager mot minst 51 i basen og avvises
    # nå (TestUnder51). (102, 51) og (101, 51) er halvparten og akkurat 51,
    # og (40, 20) og (41, 21) har under 51 i basen.
    @pytest.mark.parametrize("lagret, svaret", [(AAR, 125), (102, 51), (101, 51), (40, 20), (41, 21)])
    def test_akkurat_halvparten_skrives(self, stier, lagret, svaret):
        """Halvparten av børsdagene i basen, eller den første over når
        antallet er odde. Ville feilet hvis grensen var «halvparten eller
        færre»."""
        raa, base = stier
        _mandag(stier, dnb=lagret)

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, svaret))

        assert fil is not None and "ikke skrevet" not in ut
        assert len(_datoer(base)) == svaret

    # Lagt til 30.11: (40, 19) og (41, 20), der basen har under 51 børsdager,
    # så bare halvparten kan stoppe svaret.
    @pytest.mark.parametrize("lagret, svaret", [(AAR, 124), (100, 49), (61, 30), (40, 19), (41, 20)])
    def test_en_under_halvparten_skrives_ikke(self, stier, lagret, svaret):
        """Ville feilet hvis grensen lå en lavere, eller hvis en serie under
        175 børsdager i basen ikke var vernet."""
        raa, base = stier
        foer = _mandag(stier, dnb=lagret)

        kode, _, ut = _tirsdag(stier, dnb=svaret)

        assert kode == 1 and _kurs(base) == foer
        assert f"Svaret har {svaret} børsdager" in ut
        assert f"basen har {lagret} fra og med {FRA_22_09.isoformat()}" in ut

    def test_rader_eldre_enn_aaret_teller_ikke(self, stier):
        """Basen har 95 rader for DNB: 50 som er eldre enn året hentingen
        dekker, og 45 i året. Et fullt svar har ikke de 50, og et svar med
        23 rader er over halvparten av de 45. Ville feilet hvis alle radene
        i basen ble talt: 23 er under halvparten av 95, og basen hadde da
        hatt minst 51. Endret 30.11 etter gruppens svar kl. 20:34–20:40: var
        60 i året og 31 i svaret, som nå avvises fordi 31 er under 51."""
        raa, base = stier
        gamle = serie_til(FRA_22_09 - timedelta(days=30), 50)
        _mandag(stier, dnb=gamle + serie_til(MANDAG_21_09, 45))
        assert len(_datoer(base)) == 95

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, 23))

        assert fil is not None and "ikke skrevet" not in ut
        assert len(_datoer(base)) == 23

    @pytest.mark.parametrize("til_mandag, svaret, skrives", [(40, 20, False), (41, 21, True)])
    def test_foerste_dag_i_aaret_teller_og_dagen_foer_ikke(self, stier, til_mandag, svaret, skrives):
        """Basen har en rad på første dag i året (22.09 minus 364 dager), en
        på dagen før, og 40 eller 41 til mandag: 41 eller 42 i året. Med 41 i
        året skrives ikke et svar med 20; ville feilet hvis første dag i året
        ikke ble talt, for 20 er halvparten av 40. Med 42 i året skrives et
        svar med 21; ville feilet hvis dagen før ble talt, for 21 er under
        halvparten av 43. Endret 30.11 etter gruppens svar kl. 20:34–20:40:
        var 61 og 62 i året, der svaret på 31 nå avvises fordi det er under
        51."""
        raa, base = stier
        foer = _mandag(stier, dnb=serie_til(FRA_22_09, 2) + serie_til(MANDAG_21_09, til_mandag))
        assert len(foer) == til_mandag + 2

        if skrives:
            fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, svaret))
            assert fil is not None and "ikke skrevet" not in ut
            assert len(_datoer(base)) == svaret
        else:
            kode, _, ut = _tirsdag(stier, dnb=svaret)
            assert kode == 1 and _kurs(base) == foer
            assert f"basen har {til_mandag + 1} fra og med {FRA_22_09.isoformat()}" in ut


class TestUnder51:
    """Tillegget etter gruppens svar 30.11 kl. 20:34–20:40 (BH1 i
    gjennomgangen): et svar med under 51 børsdager, som signalet trenger,
    erstatter ikke en serie som har minst 51 i året."""

    @pytest.mark.parametrize("lagret, svaret", [(100, 50), (51, 50), (60, 31)])
    def test_under_51_mot_minst_51_i_basen_skrives_ikke(self, stier, lagret, svaret):
        """Svaret er minst halvparten av basen, men under 51. Ville feilet
        hvis bare halvparten ble sjekket: aksjen hadde da hatt dagens rad
        og for få børsdager til signalet, og ingen ny kjøring hadde hentet
        den igjen."""
        raa, base = stier
        foer = _mandag(stier, dnb=lagret)

        kode, _, ut = _tirsdag(stier, dnb=svaret)

        assert kode == 1 and _kurs(base) == foer
        linja = next(linje for linje in ut.splitlines() if linje.startswith("  DNB: ikke skrevet"))
        assert f"Svaret har {svaret} børsdager" in linja
        assert f"basen har {lagret} fra og med {FRA_22_09.isoformat()}" in linja
        assert f"under {fp.MINST_HANDELSDAGER} børsdager" in linja
        assert "serien i basen står som den var" in linja
        assert fp.manglende_i_basen(base, TIRSDAG_22_09) == ["DNB"]

    @pytest.mark.parametrize("lagret, svaret", [(100, 51), (51, 51), (50, 50), (50, 49), (30, 29)])
    def test_51_i_svaret_eller_under_51_i_basen_skrives(self, stier, lagret, svaret):
        """51 børsdager er nok til signalet, og en serie i basen med under
        51 har ikke noe signal å miste. Ville feilet hvis grensen var «51
        eller færre», eller hvis en kort serie i basen ble låst av at svaret
        også er kort."""
        raa, base = stier
        _mandag(stier, dnb=lagret)

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, svaret))

        assert fil is not None and "ikke skrevet" not in ut
        assert len(_datoer(base)) == svaret

    def test_et_nytt_forsoek_foelger_samme_regel(self, stier):
        """50 mot 100 i et nytt forsøk samme kveld, etter at DNB feilet i
        kveldens henting. Ville feilet hvis tillegget bare gjaldt
        hovedhentingen."""
        raa, base = stier
        foer = _mandag(stier, dnb=100)
        _tirsdag(stier, dnb=None)

        kode, kall, ut = _tirsdag(stier, dnb=50, oeyeblikk=ETTER_30_MIN)

        assert kode == 1 and kall == ["DNB.OL"]
        assert _kurs(base) == foer and "  DNB: ikke skrevet" in ut


class TestLinjaNaarEtKortSvarErstatter:
    """Tillegget etter gruppens svar 30.11 kl. 20:34–20:40 (ECH1 i
    gjennomgangen): et svar under 175 børsdager som erstatter en lengre
    serie, nevnes i utskriften, uten kurser (regel 16)."""

    def test_126_som_erstatter_250_nevnes(self, stier):
        """Svaret skrives, fordi det er over halvparten og over 51. Ville
        feilet hvis hentingen var stille om at året i basen ble kortere."""
        raa, base = stier
        _mandag(stier)

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, 126))

        assert fil is not None and "ikke skrevet" not in ut
        assert len(_datoer(base)) == 126
        linjene = [linje for linje in ut.splitlines() if linje.startswith("  DNB: skrevet")]
        assert len(linjene) == 1
        linja = linjene[0]
        assert "Svaret har 126 børsdager" in linja
        assert f"under kravet på {KRAVET} (FR-406)" in linja
        assert f"erstatter 250 i basen fra og med {FRA_22_09.isoformat()}" in linja
        uten_story = re.sub(r"story \d+\.\d+\w*", "", linja)
        assert not re.search(r"\d[.,]\d", uten_story) and "1000" not in linja
        # Bare DNB: de andre fikk et helt år.
        assert ut.count("under kravet på") == 1

    @pytest.mark.parametrize("mandag, tirsdag", [(AAR, AAR), (HELT_AAR, KRAVET), (60, 60), (60, 61)])
    def test_ingen_linje_naar_svaret_ikke_er_kortere_eller_er_over_kravet(self, stier, mandag, tirsdag):
        """250 som erstatter 250, 175 som erstatter 360, og en kort serie
        som ikke blir kortere. Ville feilet hvis linja kom hver kveld for en
        aksje med kort historikk, eller for et svar som fyller kravet."""
        raa, base = stier
        _mandag(stier, dnb=mandag)

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, tirsdag))

        assert fil is not None and "under kravet på" not in ut

    def test_ingen_linje_i_en_tom_base(self, stier):
        """60 rader for hver aksje i en tom base erstatter ingenting. Ville
        feilet hvis linja kom for en aksje uten kurser fra før."""
        raa, base = stier
        fil, _, ut = kjoer_23(raa, base, MANDAG_KVELD, lambda *_: serie_til(MANDAG_21_09, 60))
        assert fil is not None and "under kravet på" not in ut and "erstatter" not in ut

    def test_en_kort_serie_som_mister_en_dag_nevnes(self, stier):
        """63 som erstatter 64, som i testene av etterfyllingen (2.4).
        Svaret skrives, og linja sier det. Ville feilet hvis linja bare kom
        for serier som var over kravet."""
        raa, base = stier
        _mandag(stier, dnb=64)

        fil, _, ut = kjoer_23(raa, base, OEYEBLIKK_22_09, _henter(TIRSDAG_22_09, 63))

        assert fil is not None and len(_datoer(base)) == 63
        assert "  DNB: skrevet. Svaret har 63 børsdager" in ut and "erstatter 64 i basen" in ut


class TestLesInn:
    """--les-inn går gjennom samme skriv_til_basen."""

    def test_les_inn_av_fila_med_det_delvise_svaret_erstatter_ikke_aaret(self, stier, uten_kall):
        """Tirsdagens fil har det delvise svaret for DNB. Ville feilet hvis
        innlesingen lagret de fem radene over året. Kode 1, som for en
        serie som avvises, og de andre seriene leses inn som før."""
        raa, base = stier
        foer = _mandag(stier)
        _tirsdag(stier)
        andre_foer = {symbol: _kurs(base, symbol) for symbol in ANDRE}

        linjer: list[str] = []
        with pytest.raises(SystemExit) as slutt:
            fp.les_inn(raa / fp.filnavn(TIRSDAG_22_09), base, linjer.append)
        ut = "\n".join(linjer)

        assert slutt.value.code == 1 and uten_kall == []
        assert _kurs(base) == foer
        assert "  DNB: ikke skrevet" in ut
        assert f"Skrev {len(ANDRE)} serier til basen" in ut
        assert {symbol: _kurs(base, symbol) for symbol in ANDRE} == andre_foer

    def test_samme_fil_kan_leses_inn_to_ganger_som_foer(self, stier, uten_kall):
        """Mandagens fil, med et helt år, lest inn etter mandagens henting.
        Ville feilet hvis regelen stoppet et svar med like mange børsdager
        som basen har."""
        raa, base = stier
        foer = _mandag(stier)

        linjer: list[str] = []
        fp.les_inn(raa / fp.filnavn(MANDAG_21_09), base, linjer.append)

        assert _kurs(base) == foer and uten_kall == []
        assert f"Skrev {len(AKSJEUNIVERS)} serier til basen" in "\n".join(linjer)

    def test_en_fil_med_60_rader_kan_leses_inn_to_ganger(self, stier, uten_kall):
        """Gjennomgangen 30.11 (VG1): testen over har 250 rader og kan ikke
        felle regelen. Her har hver aksje 60, under kravet. Ville feilet
        hvis et svar med like mange børsdager som basen ble stoppet, eller
        nevnt som et som erstatter en lengre serie."""
        raa, base = stier
        kjoer_23(raa, base, MANDAG_KVELD, lambda *_: serie_til(MANDAG_21_09, 60))
        foer = _kurs(base)
        assert len(foer) == 60

        for _ in range(2):
            linjer: list[str] = []
            fp.les_inn(raa / fp.filnavn(MANDAG_21_09), base, linjer.append)
            ut = "\n".join(linjer)
            assert f"Skrev {len(AKSJEUNIVERS)} serier til basen" in ut
            assert "ikke skrevet" not in ut and "under kravet på" not in ut
        assert _kurs(base) == foer and uten_kall == []

    def test_les_inn_i_en_base_uten_kurser_tar_det_fila_har(self, stier, tmp_path, uten_kall):
        """Samme fil med det delvise svaret, lest inn i en ny base. Ville
        feilet hvis en aksje uten kurser fra før ble avvist i innlesingen."""
        raa, base = stier
        _mandag(stier)
        _tirsdag(stier)
        ny_base = tmp_path / "ny" / "ose.db"

        linjer: list[str] = []
        fp.les_inn(raa / fp.filnavn(TIRSDAG_22_09), ny_base, linjer.append)

        assert len(_datoer(ny_base)) == DELVIS and uten_kall == []
        assert "ikke skrevet" not in "\n".join(linjer)
