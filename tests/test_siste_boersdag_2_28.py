"""Story 2.28, del 1: hentingen av siste boersdag naar appen aapnes.

Spec: _bmad-output/implementation-artifacts/spec-2-28-siste-boersdag-naar-appen-aapnes.md.
Del 1 er AK1, AK3 (ingen henting naar dagen alt er hentet), AK4, AK7-AK11 og
AK13 (samme vei som morgenen), etter gruppens svar 21.12 kl. 22:07.

Svarene 20.12 kl. 21:29 (1a, 2a, 5a) og kl. 23:00 (b): en henting paa dagtid
paa en boersdag, i en base som ikke er tom, henter forrige boersdag naar den
dagen ikke har noen rad i vurdering, og skriver vurderingene og KI-radene for
den gjennom unntaket fra AD-7. Hentingen bruker aldri bonuskvoten.

Ingen test gaar paa nett eller kaller en modell (AD-8), og ingen roerer
data/db/ose.db (regel 22, AK8): basen er alltid under tmp_path.
"""

from datetime import date, datetime, timezone

import pytest

import fetch_prices as fp
from boersdag import er_boersdag, forrige_boersdag, innevaerende_boersdag
from kursdata import AKSJEUNIVERS
from lagring_sqlite import SqliteVurderingslager, aapne_base
from test_fetch_prices import (
    ATTEN,
    KALL,
    base_med_atten,
    datoene_i_vurdering,
    ikke_tom,
    ingen_kall,
    ingen_noekkel,
    kjoer_23,
    kjoer_23_kode,
    kvote,
    sha,
    som_api_et,
)
from vurderingsdata import Grunn


@pytest.fixture
def stier(tmp_path):
    """raa/ og db/ under tmp_path/data, som i test_fetch_prices.py."""
    return tmp_path / "data" / "raa", tmp_path / "data" / "db" / "ose.db"


def _utc(*deler) -> datetime:
    return datetime(*deler, tzinfo=timezone.utc)


# Uke 39 i 2026 (sommertid, UTC+2): fredag 18.09, mandag 21.09, tirsdag 22.09.
FREDAG_KVELD_18_09 = _utc(2026, 9, 18, 20, 30)
MANDAG_KVELD_21_09 = _utc(2026, 9, 21, 20, 30)
TIRSDAG_MORGEN_22_09 = _utc(2026, 9, 22, 8, 0)  # kl. 10:00 i Oslo
TIRSDAG_KVELD_22_09 = _utc(2026, 9, 22, 20, 30)  # kl. 22:30 i Oslo
ONSDAG_MORGEN_23_09 = _utc(2026, 9, 23, 8, 0)  # kl. 10:00 i Oslo, nytt doegn i GMT
MANDAG_21_09 = date(2026, 9, 21)
TIRSDAG_22_09 = date(2026, 9, 22)


def kveldsrader(base, dato: date) -> dict:
    """Radene i vurdering for dato som er regnet om kvelden, per symbol."""
    tilkobling = aapne_base(base)
    try:
        return {
            r[0]: r[1]
            for r in tilkobling.execute(
                "SELECT symbol, grunn FROM vurdering WHERE dato = ? AND regnet = 'kveld'", (dato.isoformat(),)
            )
        }
    finally:
        tilkobling.close()


def ki_datoene(base) -> set[str]:
    tilkobling = aapne_base(base)
    try:
        return {r[0] for r in tilkobling.execute("SELECT DISTINCT dato FROM ki_logg")}
    finally:
        tilkobling.close()


def mandagens_kurser_uten_rader(raa, base) -> None:
    """Mandagens kurser i basen uten rader i vurdering: fila hentes mandag
    kveld til en annen base og leses inn med --les-inn, som ikke skriver
    vurderinger (AD-7)."""
    mandag = raa.parent / "mandag"
    fp.kjoer(
        mandag,
        base.parent / "kopi.db",
        MANDAG_KVELD_21_09,
        "N",
        som_api_et([], MANDAG_21_09),
        lambda _: None,
        les_kvote=kvote(),
    )
    fp.les_inn(mandag / "kurser-raa-2026-09-21.json", base, lambda _: None)
    assert not kveldsrader(base, MANDAG_21_09)


class TestMorgenhentingen:
    """AK1 (svar 1a og 5a): paa en boersdag foer kl. 22, naar forrige
    boersdag mangler og basen ikke er tom, henter appen kursene og skriver
    vurderingene og KI-radene for forrige boersdag, en gang."""

    def test_forrige_boersdag_hentes_naar_den_mangler(self, stier):
        """Basen har fredag 18.09, mandag 21.09 mangler (maskinen var av).
        Tirsdag kl. 10:00 hentes mandagen, med kurser til og med den dagen.
        Ville feilet hvis en base som ikke er tom, fikk 0 kall foer kl. 22 som
        foer 2.28, eller hvis dagens rad kom med."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        til: list[str] = []
        fil, kall, ut = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et(til))
        assert fil == raa / "kurser-raa-2026-09-21.json"
        assert len(kall) == KALL and set(til) == {"2026-09-21"}
        assert sorted(datoene_i_vurdering(base)) == ["2026-09-18", "2026-09-21"]
        rader = kveldsrader(base, MANDAG_21_09)
        assert set(rader) == {a.symbol for a in AKSJEUNIVERS}
        assert all(grunn is None for grunn in rader.values())
        assert not kveldsrader(base, TIRSDAG_22_09)
        assert "forrige børsdag, 2026-09-21" in ut and "første henting" not in ut

    def test_ki_radene_gjelder_forrige_boersdag(self, stier):
        """Ville feilet hvis KI-steget stoppet fordi mandagen ikke er
        inneveerende boersdag, eller skrev radene for en annen dag."""
        from test_ki_tekst import FalskModell

        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        foer = ki_datoene(base)
        modell = FalskModell()
        kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]), modell=modell)
        assert modell.kall == len(AKSJEUNIVERS) + 1  # og teksten om dagen (10.6)
        assert ki_datoene(base) - foer == {"2026-09-21"}

    def test_bare_en_gang(self, stier):
        """En ny start samme formiddag finner mandagen og bruker 0 kall, uten
        aa lese noekkelen. Ville feilet hvis unntaket kunne brukes to ganger."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]))
        foer = sha(base)
        fil, kall, ut = kjoer_23(raa, base, _utc(2026, 9, 22, 9, 30), ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer
        assert "klokka er ikke 22 i Oslo" in ut

    def test_kursene_finnes_men_ikke_radene(self, stier):
        """Mandagens kurser kom inn, men ingen rad i vurdering (for eksempel
        med --les-inn). Tirsdag morgen skrives radene av kursene i basen, uten
        kall. Ville feilet hvis radene ble avvist av vernet (AD-7) fordi
        morgenhentingen ikke ga unntaket videre til steget uten kall."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        mandagens_kurser_uten_rader(raa, base)
        # Rettet 2026-12-23 (TH2 i gjennomgangen, gruppens svar kl. 13:20): indeksen hentes
        # ikke alene ved en henting av forrige boersdag paa dagtid (fetch_prices.py,
        # not foerste_henting), saa kjoeringen bruker 0 kall. Var len(kall) <= 1.
        fil, kall, _ = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]))
        assert fil is None and kall == []
        assert set(kveldsrader(base, MANDAG_21_09)) == {a.symbol for a in AKSJEUNIVERS}

    def test_en_tom_base_som_foer(self, stier):
        """Story 2.3c gjelder fortsatt, med samme utskrift. Ville feilet hvis
        2.28 tok over meldingen om foerste henting."""
        raa, base = stier
        fil, kall, ut = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]))
        assert fil == raa / "kurser-raa-2026-09-21.json" and len(kall) == KALL
        assert "første henting" in ut


class TestTeksteneOgFilvakten:
    """Story 8.57 (620, TH3 i gjennomgangen av del 1): utskriften og filvakten
    naar forrige boersdag hentes i en base som ikke er tom."""

    def test_en_aksje_feiler_om_morgenen(self, stier):
        """Ville feilet hvis utskriften lovet et nytt forsoek i kveld for en
        aksje som mangler mandagen, sa at basen var tom, eller ikke sa hvilken
        dag radene og hentingen gjelder."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        hent = som_api_et([])

        def uten_dnb(ticker, *a):
            if ticker == "DNB.OL":
                raise RuntimeError("nei")
            return hent(ticker, *a)

        kode, kall, ut = kjoer_23_kode(raa, base, TIRSDAG_MORGEN_22_09, uten_dnb)
        assert kode == 1 and len(kall) >= KALL
        assert (
            "1 aksjer feilet i hentingen og mangler kursen for børsdagen 2026-09-21: DNB. "
            "Forrige børsdag har rader nå, så en ny henting før kl. 22 gir 0 kall, og aksjene som "
            "mangler, får ikke kursen for den dagen (story 2.28)."
        ) in ut
        assert "igjen senere i kveld" not in ut and "Basen er ikke tom lenger" not in ut
        assert (
            f"Skrev {len(AKSJEUNIVERS)} rader i vurdering for børsdagen 2026-09-21 (forrige børsdag, før kl. 22 "
            f"2026-09-22): {len(AKSJEUNIVERS) - 1} vurderinger og 1 med grunn."
        ) in ut
        assert "Hentingen før kl. 22 gjelder børsdagen 2026-09-21. Nå er det " in ut
        assert kveldsrader(base, MANDAG_21_09)["DNB"] == Grunn.SYMBOL_FEILET.value

    def test_kursfila_finnes_men_basen_mangler_dagen(self, stier):
        """AD-6: mandagens kursfil finnes, men kursene er ikke i basen. Ville
        feilet hvis fila ble skrevet om, kall ble brukt, eller utskriften ga
        raadet for en tom base, som ikke gir vurderinger."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        fila = raa / "kurser-raa-2026-09-21.json"
        fila.write_text("urørt", encoding="utf-8")
        foer = sha(base)
        kode, kall, ut = kjoer_23_kode(raa, base, TIRSDAG_MORGEN_22_09, ingen_kall)
        assert kode == 1 and kall == [] and sha(base) == foer
        assert fila.read_text(encoding="utf-8") == "urørt"
        assert "basen mangler kursene for den dagen. Kjør --les-inn " in ut and "og hent på nytt før kl. 22:" in ut
        assert "basen er tom" not in ut and "0 kall brukt" in ut


class TestListaMedAtten:
    """Story 8.57 (622, TH4 i gjennomgangen av del 1): full liste, 18 aksjer og
    hovedindeksen, er 19 av de 20 kallene."""

    @pytest.mark.parametrize(("brukt", "rekker"), [(1, True), (2, False)])
    def test_morgenen_trenger_19_kall_med_atten(self, stier, brukt, rekker):
        """Ville feilet hvis kvoten ble sjekket mot 16 kall, eller en av de tre
        ekstra aksjene ikke fikk rad for mandagen."""
        raa, base = stier
        base_med_atten(base)
        kjoer_23(raa, base, FREDAG_KVELD_18_09, lista=ATTEN)
        gir = {"les_kvote": kvote(brukt=brukt, bonus=463), "lista": ATTEN}
        if rekker:
            fil, kall, _ = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]), **gir)
            assert fil == raa / "kurser-raa-2026-09-21.json" and len(kall) == 19
            assert set(kveldsrader(base, MANDAG_21_09)) == {a.symbol for a in ATTEN}
        else:
            kode, kall, ut = kjoer_23_kode(raa, base, TIRSDAG_MORGEN_22_09, ingen_kall, **gir)
            assert kode == 1 and kall == [] and "0 kall brukt" in ut
            assert not kveldsrader(base, MANDAG_21_09)


class TestIngenHentingNaarDagenFinnes:
    """AK3 (del 1) og AK4: ingen henting bruker kall naar dagen alt er hentet."""

    def test_morgen_med_forrige_boersdag_gir_0_kall(self, stier):
        raa, base = stier
        foer = ikke_tom(raa, base, MANDAG_KVELD_21_09)
        fil, kall, ut = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer
        assert "klokka er ikke 22 i Oslo" in ut

    def test_en_rad_i_ettertid_regnes_som_at_dagen_finnes(self, stier):
        """Mandagens kurser kom inn uten rader, og signalet ble regnet i
        ettertid (2.17). Dagen har da rader, og faar ingen ny rad gjennom
        unntaket (AK9). Ville feilet hvis bare kveldsradene ble talt."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        mandagens_kurser_uten_rader(raa, base)
        assert fp.regn_signalet_i_ettertid(base, lambda: TIRSDAG_MORGEN_22_09, lambda _: None)
        fil, kall, _ = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == []
        assert not kveldsrader(base, MANDAG_21_09)

    def test_kvelden_med_dagen_gir_0_kall(self, stier):
        raa, base = stier
        foer = ikke_tom(raa, base, TIRSDAG_KVELD_22_09)
        fil, kall, ut = kjoer_23(raa, base, _utc(2026, 9, 22, 21, 0), ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer
        assert "Ingenting å hente" in ut

    def test_stengt_dag_med_inneveerende_gir_0_kall(self, stier):
        """AK4: loerdag 26.09 med fredagen i basen."""
        raa, base = stier
        foer = ikke_tom(raa, base, _utc(2026, 9, 25, 20, 30))
        fil, kall, _ = kjoer_23(raa, base, _utc(2026, 9, 26, 8, 0), ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer

    def test_stengt_dag_uten_inneveerende_henter_som_foer(self, stier):
        """AK4: loerdag uten fredagen henter fredagen, uten unntaket."""
        raa, base = stier
        ikke_tom(raa, base, _utc(2026, 9, 24, 20, 30))
        fil, kall, ut = kjoer_23(raa, base, _utc(2026, 9, 26, 8, 0), som_api_et([], date(2026, 9, 26)))
        assert fil == raa / "kurser-raa-2026-09-25.json" and len(kall) == KALL
        assert "forrige børsdag" not in ut


class TestJulen:
    """AK7: dagene fra 23.12.2026 til 4.1.2027 gir det tabellen i spec-en sier."""

    @pytest.mark.parametrize(
        "dag, boersdag, inneveerende",
        [
            (date(2026, 12, 23), True, date(2026, 12, 23)),
            (date(2026, 12, 24), False, date(2026, 12, 23)),
            (date(2026, 12, 25), False, date(2026, 12, 23)),
            (date(2026, 12, 26), False, date(2026, 12, 23)),
            (date(2026, 12, 27), False, date(2026, 12, 23)),
            (date(2026, 12, 28), True, date(2026, 12, 28)),
            (date(2026, 12, 29), True, date(2026, 12, 29)),
            (date(2026, 12, 30), True, date(2026, 12, 30)),
            (date(2026, 12, 31), False, date(2026, 12, 30)),
            (date(2027, 1, 1), False, date(2026, 12, 30)),
            (date(2027, 1, 2), False, date(2026, 12, 30)),
            (date(2027, 1, 3), False, date(2026, 12, 30)),
            (date(2027, 1, 4), True, date(2027, 1, 4)),
        ],
    )
    def test_tabellen(self, dag, boersdag, inneveerende):
        assert er_boersdag(dag) is boersdag
        assert innevaerende_boersdag(dag) == inneveerende

    def test_forrige_boersdag_i_jula(self):
        assert forrige_boersdag(date(2026, 12, 28)) == date(2026, 12, 23)
        assert forrige_boersdag(date(2027, 1, 4)) == date(2026, 12, 30)

    @pytest.mark.parametrize("dag", [24, 25, 26, 27])
    def test_julehelgen_med_23_12_gir_0_kall(self, stier, dag):
        raa, base = stier
        foer = ikke_tom(raa, base, _utc(2026, 12, 23, 21, 30))
        fil, kall, _ = kjoer_23(raa, base, _utc(2026, 12, dag, 9, 0), ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer

    def test_julaften_uten_23_12_henter_23_12(self, stier):
        raa, base = stier
        ikke_tom(raa, base, _utc(2026, 12, 22, 21, 30))
        # Story 8.57 (622, TH4): ogsaa vurderingene og KI-radene for dagen.
        # Rettet 28.12: serien slutter 23.12, for boersen er stengt 24.12.
        from test_ki_tekst import FalskModell

        foer = ki_datoene(base)
        fil, kall, ut = kjoer_23(
            raa, base, _utc(2026, 12, 24, 9, 0), som_api_et([], date(2026, 12, 23)), modell=FalskModell()
        )
        assert fil == raa / "kurser-raa-2026-12-23.json" and len(kall) == KALL
        assert "forrige børsdag" not in ut
        rader = kveldsrader(base, date(2026, 12, 23))
        assert set(rader) == {a.symbol for a in AKSJEUNIVERS} and not any(rader.values())
        assert ki_datoene(base) - foer == {"2026-12-23"}

    def test_28_12_foer_22_med_23_12_gir_0_kall(self, stier):
        raa, base = stier
        foer = ikke_tom(raa, base, _utc(2026, 12, 23, 21, 30))
        fil, kall, _ = kjoer_23(raa, base, _utc(2026, 12, 28, 9, 0), ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer

    def test_28_12_foer_22_uten_23_12_henter_23_12(self, stier):
        """Del 1 gjelder: forrige boersdag er onsdag 23.12."""
        raa, base = stier
        ikke_tom(raa, base, _utc(2026, 12, 22, 21, 30))
        til: list[str] = []
        fil, kall, _ = kjoer_23(raa, base, _utc(2026, 12, 28, 9, 0), som_api_et(til, date(2026, 12, 28)))
        assert fil == raa / "kurser-raa-2026-12-23.json" and len(kall) == KALL
        assert set(til) == {"2026-12-23"}
        assert "2026-12-23" in datoene_i_vurdering(base)

    def test_4_1_foer_22_med_30_12_gir_0_kall(self, stier):
        raa, base = stier
        foer = ikke_tom(raa, base, _utc(2026, 12, 30, 21, 30))
        fil, kall, _ = kjoer_23(raa, base, _utc(2027, 1, 4, 9, 0), ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer


class TestUnntaketIPorten:
    """AK9 (svar 1a): porten godtar en rad for forrige boersdag bare naar den
    dagen ikke har noen rad, og bare en gang. En rad som finnes, kan ikke
    skrives om, en eldre dag enn forrige boersdag avvises, og uten unntaket
    er vernet som foer."""

    @pytest.fixture
    def tilkobling(self, tmp_path):
        tilkobling = aapne_base(tmp_path / "ose.db")
        # Historikk: fredag 18.09, skrevet fredag kveld.
        SqliteVurderingslager(tilkobling, lambda: FREDAG_KVELD_18_09).skriv(
            "DNB", date(2026, 9, 18), Grunn.SYMBOL_FEILET
        )
        yield tilkobling
        tilkobling.close()

    def test_godtar_forrige_boersdag_uten_rad_i_en_base_med_historikk(self, tilkobling):
        """Ville feilet hvis unntaket bare gjaldt en tom tabell, som i 2.3c."""
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09)
        assert lager.skriv("DNB", MANDAG_21_09, Grunn.SYMBOL_FEILET)
        assert lager.skriv("EQNR", MANDAG_21_09, Grunn.SYMBOL_FEILET)

    def test_avviser_samme_dag_andre_gang(self, tilkobling):
        """Et nytt lager etter at dagen har en rad. Ville feilet hvis
        unntaket gjaldt hver gang dagen mangler en rad for symbolet."""
        SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09).skriv(
            "DNB", MANDAG_21_09, Grunn.SYMBOL_FEILET
        )
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09)
        with pytest.raises(ValueError, match="ikke inneveerende boersdag"):
            lager.skriv("EQNR", MANDAG_21_09, Grunn.SYMBOL_FEILET)

    def test_en_rad_som_finnes_skrives_ikke_om(self, tilkobling):
        """En grunn for mandagen, saa en vurdering gjennom et nytt lager.
        Ville feilet hvis unntaket slapp igjennom en vurdering som skriver
        over grunnen (ON CONFLICT DO UPDATE i _UPSERT)."""
        SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09).skriv(
            "DNB", MANDAG_21_09, Grunn.SYMBOL_FEILET
        )
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09)
        with pytest.raises(ValueError, match="ikke inneveerende boersdag"):
            lager.skriv("DNB", MANDAG_21_09, Grunn.KURS_IKKE_FRA_DAGEN)
        assert lager.les("DNB", MANDAG_21_09) == Grunn.SYMBOL_FEILET

    def test_samme_lager_skriver_ikke_samme_rad_to_ganger(self, tilkobling):
        """TH1 i gjennomgangen (gruppens svar 23.12 kl. 13:20): samme lager,
        med et bilde der mandagen var tom, skriver DNB én gang. Andre gang
        avvises den av sjekken for hver rad, ikke av bildet. Ville feilet hvis
        sjekken i skriv ble tatt bort, fordi _UPSERT da skrev over raden (AD-7)."""
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09)
        assert lager.skriv("DNB", MANDAG_21_09, Grunn.SYMBOL_FEILET)
        with pytest.raises(ValueError, match="ikke inneveerende boersdag"):
            lager.skriv("DNB", MANDAG_21_09, Grunn.KURS_IKKE_FRA_DAGEN)
        assert lager.les("DNB", MANDAG_21_09) == Grunn.SYMBOL_FEILET
        assert lager.skriv("EQNR", MANDAG_21_09, Grunn.SYMBOL_FEILET)

    def test_avviser_en_eldre_dag(self, tilkobling):
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=date(2026, 9, 17))
        with pytest.raises(ValueError, match="ikke inneveerende boersdag"):
            lager.skriv("DNB", date(2026, 9, 17), Grunn.SYMBOL_FEILET)

    def test_avviser_uten_unntaket(self, tilkobling):
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09)
        with pytest.raises(ValueError, match="ikke inneveerende boersdag"):
            lager.skriv("DNB", MANDAG_21_09, Grunn.SYMBOL_FEILET)

    def test_ki_loggen_som_vurderingen(self, tilkobling):
        """KI-loggen har samme unntak: godtar mandagen en gang i en base med
        historikk, og avviser den i et nytt lager etterpaa."""
        from kilogg import Emne, IkkeInnevaerendeBoersdag, KIRad
        from lagring_sqlite import SqliteKILogg

        def rad(symbol, dato):
            return KIRad(
                emne=Emne.aksje(symbol, dato),
                grunnlag={"trend": 1},
                regelen="Trend +1.",
                tekst=None,
                besto=False,
                grunn="modellen feilet: test",
                promptversjon="2",
                tjeneste="lokal",
                modell="gemma4:e4b",
            )

        SqliteKILogg(tilkobling, lambda: FREDAG_KVELD_18_09).skriv(rad("DNB", date(2026, 9, 18)))
        logg = SqliteKILogg(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09)
        assert logg.skriv(rad("DNB", MANDAG_21_09))
        assert logg.skriv(rad("EQNR", MANDAG_21_09))
        with pytest.raises(IkkeInnevaerendeBoersdag):
            SqliteKILogg(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09).skriv(
                rad("MOWI", MANDAG_21_09)
            )
        with pytest.raises(IkkeInnevaerendeBoersdag):
            SqliteKILogg(tilkobling, lambda: TIRSDAG_MORGEN_22_09).skriv(rad("MOWI", MANDAG_21_09))


class TestBildetFraStarten:
    """Gruppens svar 22.12 kl. 11:55 (valg a): hentingen tar ett bilde i
    starten av kjoeringen, foer noe skrives, av hvilke av vurdering, ki_logg
    og reservetekst som er uten rader for forrige boersdag. Porten godtar
    dagen bare naar baade vurdering og sin egen tabell var tomme i bildet."""

    @pytest.fixture
    def tilkobling(self, tmp_path):
        tilkobling = aapne_base(tmp_path / "ose.db")
        SqliteVurderingslager(tilkobling, lambda: FREDAG_KVELD_18_09).skriv(
            "DNB", date(2026, 9, 18), Grunn.SYMBOL_FEILET
        )
        yield tilkobling
        tilkobling.close()

    @staticmethod
    def ki_rad(symbol, dato):
        from kilogg import Emne, KIRad

        return KIRad(
            emne=Emne.aksje(symbol, dato),
            grunnlag={"trend": 1},
            regelen="Trend +1.",
            tekst=None,
            besto=False,
            grunn="modellen feilet: test",
            promptversjon="2",
            tjeneste="lokal",
            modell="gemma4:e4b",
        )

    def test_kvelden_har_vurdert_mandag_og_ki_loggen_er_tom(self, stier):
        """Meldingen kl. 11:52: vurdering har rader for mandag fra kvelden,
        ki_logg har ingen. Rettet 2026-12-23 (ECH1, gruppens svar kl. 13:35):
        en henting tirsdag morgen lager KI-tekstene for mandag, med 0 kall til
        EODHD, og skriver ingen rad i vurdering om (AD-7). Var: ingen KI-rad.
        En ny start samme morgen lager ingen nye KI-rader. Ville feilet hvis
        morgenkjoeringen stoppet naar vurdering har rader for mandag."""
        from test_ki_tekst import FalskModell

        raa, base = stier
        ikke_tom(raa, base, MANDAG_KVELD_21_09)
        foer = kveldsrader(base, MANDAG_21_09)
        assert set(foer) == {a.symbol for a in AKSJEUNIVERS}
        assert "2026-09-21" not in ki_datoene(base)
        modell = FalskModell()
        fil, kall, ut = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, ingen_kall, ingen_noekkel, ingen_kall, modell=modell)
        assert fil is None and kall == [] and modell.kall > 0
        assert "2026-09-21" in ki_datoene(base)
        assert kveldsrader(base, MANDAG_21_09) == foer
        assert "0 kall brukt" in ut
        modell2 = FalskModell()
        kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, ingen_kall, ingen_noekkel, ingen_kall, modell=modell2)
        assert modell2.kall == 0

    def test_bildet_tatt_med_mandagsrader_i_vurdering_godtar_ki_raden(self, tilkobling):
        """Rettet 2026-12-23 (ECH1, gruppens svar kl. 13:35): KI-loggen ser bare
        paa sin egen tabell i bildet. Var «avviser». Ville feilet hvis KI-loggen
        ogsaa krevde at vurdering var tom. vurdering beholder sin sjekk."""
        from lagring_sqlite import SqliteKILogg, bilde_av_forrige_dag

        SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09).skriv(
            "DNB", MANDAG_21_09, Grunn.SYMBOL_FEILET
        )
        bilde = bilde_av_forrige_dag(tilkobling, MANDAG_21_09)
        assert "vurdering" not in bilde.tomme and "ki_logg" in bilde.tomme
        logg = SqliteKILogg(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=bilde)
        assert logg.skriv(self.ki_rad("DNB", MANDAG_21_09))
        with pytest.raises(ValueError):
            SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=bilde).skriv(
                "EQNR", MANDAG_21_09, Grunn.SYMBOL_FEILET
            )

    def test_bildet_fra_starten_gir_ki_radene_etter_vurderingene(self, tilkobling):
        """Bildet tas foer vurderingene skrives, og gis til begge lagrene.
        Ville feilet hvis KI-loggen leste vurdering paa nytt da den ble laget."""
        from lagring_sqlite import SqliteKILogg, bilde_av_forrige_dag

        bilde = bilde_av_forrige_dag(tilkobling, MANDAG_21_09)
        # Story 8.57 (619): to rader av hver, saa den andre feiler hvis et av
        # lagrene leser tabellen paa nytt i stedet for bildet.
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=bilde)
        logg = SqliteKILogg(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=bilde)
        for symbol in ("DNB", "EQNR"):
            assert lager.skriv(symbol, MANDAG_21_09, Grunn.SYMBOL_FEILET)
        for symbol in ("DNB", "EQNR"):
            assert logg.skriv(self.ki_rad(symbol, MANDAG_21_09))

    def test_en_dato_gir_et_bilde_naar_lageret_lages(self, tilkobling):
        """Med en dato i stedet for et bilde tas bildet naar lageret lages.
        Rettet 2026-12-23 (ECH1, gruppens svar kl. 13:35): KI-loggen ser da
        KI-radene som alt er skrevet, og avviser dagen. Var: vurderingene."""
        from kilogg import IkkeInnevaerendeBoersdag
        from lagring_sqlite import SqliteKILogg

        SqliteKILogg(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09).skriv(
            self.ki_rad("DNB", MANDAG_21_09)
        )
        with pytest.raises(IkkeInnevaerendeBoersdag):
            SqliteKILogg(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09).skriv(
                self.ki_rad("EQNR", MANDAG_21_09)
            )

    def test_vurderingen_avvises_naar_bildet_har_mandagsrader(self, tilkobling):
        from lagring_sqlite import bilde_av_forrige_dag

        SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=MANDAG_21_09).skriv(
            "DNB", MANDAG_21_09, Grunn.SYMBOL_FEILET
        )
        bilde = bilde_av_forrige_dag(tilkobling, MANDAG_21_09)
        lager = SqliteVurderingslager(tilkobling, lambda: TIRSDAG_MORGEN_22_09, foerste_dag=bilde)
        with pytest.raises(ValueError, match="ikke inneveerende boersdag"):
            lager.skriv("EQNR", MANDAG_21_09, Grunn.SYMBOL_FEILET)


class TestOenskene:
    """AK10 (svar 2a): en henting om morgenen tar ikke oenskene fra siden i
    bruk. De tas i bruk ved kveldens henting, som naa."""

    def test_morgenen_tar_ikke_oenskene_kvelden_gjoer(self, stier, monkeypatch):
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        tatt: list[date] = []
        monkeypatch.setattr(fp, "ta_i_bruk_oenskene", lambda _sti, dato: tatt.append(dato) or [])
        kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]))
        assert tatt == []
        kjoer_23(raa, base, TIRSDAG_KVELD_22_09, som_api_et([]), les_kvote=kvote(brukt=0, dato="2026-09-21"))
        assert tatt == [TIRSDAG_22_09]


class TestKvoten:
    """AK11 (svar 5a og b): hentingen bruker aldri bonuskvoten."""

    def test_morgenen_bruker_ikke_bonuskvoten(self, stier):
        """10 kall brukt i dag og 463 i bonuskvoten: morgenen trenger 16.
        Ville feilet hvis morgenhentingen tok resten fra bonuskvoten."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        kode, kall, ut = kjoer_23_kode(
            raa, base, TIRSDAG_MORGEN_22_09, ingen_kall, les_kvote=kvote(brukt=10, bonus=463)
        )
        assert kode == 1 and kall == [] and "0 kall brukt" in ut
        assert not kveldsrader(base, MANDAG_21_09)

    def test_morgenen_med_hele_kvoten(self, stier):
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        fil, kall, _ = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]), les_kvote=kvote(brukt=0))
        assert fil is not None and len(kall) == KALL == 16

    def test_kvelden_etter_morgenen_bruker_0_kall(self, stier):
        """16 kall brukt om morgenen, 4 igjen og 463 i bonuskvoten om kvelden.
        Ville feilet hvis kvelden tok 12 kall fra bonuskvoten, som foer 2.28."""
        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]))
        kode, kall, ut = kjoer_23_kode(raa, base, TIRSDAG_KVELD_22_09, ingen_kall, les_kvote=kvote(brukt=16, bonus=463))
        assert kode == 1 and kall == [] and "0 kall brukt" in ut
        assert "tas fra bonuskvoten" not in ut
        assert not kveldsrader(base, TIRSDAG_22_09)

    @pytest.mark.parametrize("brukt", [5, 10, 19])
    def test_kvelden_tar_aldri_fra_bonuskvoten(self, stier, brukt):
        raa, base = stier
        kode, kall, ut = kjoer_23_kode(
            raa, base, TIRSDAG_KVELD_22_09, ingen_kall, les_kvote=kvote(brukt=brukt, bonus=463)
        )
        assert kode == 1 and kall == []
        assert f"{20 - brukt} kall igjen av dagens" in ut and "0 kall brukt" in ut
        assert "tas fra bonuskvoten" not in ut

    @pytest.mark.parametrize("feil", ["ulesbar", "nett", "http500"])
    def test_morgenen_stopper_naar_kvoten_ikke_kan_leses(self, stier, feil):
        """ECH2 i gjennomgangen (gruppens svar 23.12 kl. 13:20 og 13:35): kan
        /api/user ikke leses, stopper hentingen med 0 kall, saa den aldri tar
        kall fra bonuskvoten uten aa vite det. Ville feilet med «Henter
        likevel», som foer."""
        import requests

        def les(_):
            if feil == "ulesbar":
                raise fp.UlesbarKvote("mangler apiRequests")
            if feil == "nett":
                raise requests.ConnectionError("ingen forbindelse")
            raise requests.HTTPError("HTTP 500 Internal Server Error")

        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        kode, kall, ut = kjoer_23_kode(raa, base, TIRSDAG_MORGEN_22_09, ingen_kall, les_kvote=les)
        assert kode == 1 and kall == [] and "0 kall brukt" in ut
        assert "Henter likevel" not in ut
        assert not kveldsrader(base, MANDAG_21_09)
        assert list(raa.glob("kurser-raa-2026-09-21*.json")) == []

    def test_kvelden_stopper_ogsaa_naar_kvoten_ikke_kan_leses(self, stier):
        """ECH2, gruppens svar 23.12 kl. 13:35: ogsaa etter kl. 22 stopper
        hentingen med 0 kall naar kvoten ikke kan leses. Ville feilet med
        «Henter likevel», som foer."""
        import requests

        def les(_):
            raise requests.HTTPError("HTTP 500 Internal Server Error")

        raa, base = stier
        ikke_tom(raa, base, MANDAG_KVELD_21_09)
        kode, kall, ut = kjoer_23_kode(raa, base, TIRSDAG_KVELD_22_09, ingen_kall, les_kvote=les)
        assert kode == 1 and kall == [] and "0 kall brukt" in ut
        assert "Henter likevel" not in ut

    def test_utskriften_lover_ikke_bonuskvoten(self, stier):
        """Etter en morgenhenting sier utskriften ikke at kvelden tar resten
        fra bonuskvoten. Ville feilet med teksten fra foer 2.28."""
        raa, base = stier
        _, _, ut = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et([]))
        assert "tas resten fra bonuskvoten" not in ut


class TestToMorgener:
    """Rekkefoelgen i hjelpen (meldingen 23.12 kl. 11:33): morgenhenting,
    0 kall om kvelden samme doegn i GMT, og morgenhenting neste dag. Begge
    dagene ender med vurdering og KI-tekst."""

    def test_morgen_kveld_uten_kall_og_neste_morgen(self, stier):
        """Tirsdag kl. 10:00 hentes mandagen (16 kall). Tirsdag kl. 22:30 er
        samme doegn i GMT, med 4 kall igjen og 463 i bonuskvoten: 0 kall, og
        tirsdagen faar ingen rad. Onsdag kl. 10:00 er kvoten nullstilt, og
        tirsdagen hentes med vurdering og KI-tekst. Ville feilet hvis kvelden
        tok fra bonuskvoten, hvis morgenhentingen bare gjaldt foerste gang, eller
        hvis KI-steget onsdag stoppet fordi tirsdagen ikke er inneveerende
        boersdag."""
        from test_ki_tekst import FalskModell

        raa, base = stier
        ikke_tom(raa, base, FREDAG_KVELD_18_09)
        foer = ki_datoene(base)
        alle = {a.symbol for a in AKSJEUNIVERS}

        til: list[str] = []
        modell = FalskModell()
        fil, kall, _ = kjoer_23(raa, base, TIRSDAG_MORGEN_22_09, som_api_et(til), modell=modell)
        assert fil == raa / "kurser-raa-2026-09-21.json"
        assert len(kall) == KALL and set(til) == {"2026-09-21"}
        assert modell.kall == len(AKSJEUNIVERS) + 1

        kode, kall, ut = kjoer_23_kode(
            raa, base, TIRSDAG_KVELD_22_09, ingen_kall, les_kvote=kvote(brukt=KALL, bonus=463)
        )
        assert kode == 1 and kall == [] and "0 kall brukt" in ut
        assert "tas fra bonuskvoten" not in ut
        assert not kveldsrader(base, TIRSDAG_22_09)
        assert ki_datoene(base) - foer == {"2026-09-21"}

        til = []
        modell = FalskModell()
        fil, kall, ut = kjoer_23(raa, base, ONSDAG_MORGEN_23_09, som_api_et(til), modell=modell)
        assert fil == raa / "kurser-raa-2026-09-22.json"
        assert len(kall) == KALL and set(til) == {"2026-09-22"}
        assert "forrige børsdag, 2026-09-22" in ut
        assert modell.kall == len(AKSJEUNIVERS) + 1

        assert sorted(datoene_i_vurdering(base)) == ["2026-09-18", "2026-09-21", "2026-09-22"]
        for dag in (MANDAG_21_09, TIRSDAG_22_09):
            rader = kveldsrader(base, dag)
            assert set(rader) == alle
            assert all(grunn is None for grunn in rader.values())
        assert not kveldsrader(base, date(2026, 9, 23))
        assert ki_datoene(base) - foer == {"2026-09-21", "2026-09-22"}


class TestNattkjoeringen:
    """AK13 (svaret 20.12 kl. 23:00): nattkjoeringen kl. 02:15 gaar samme vei
    som morgenen. Oppsettet av jobben er del 3."""

    @pytest.mark.parametrize(
        "oeyeblikk, gaarsdagen_i_gmt, mandag",
        [
            # 02:15 en tirsdag om sommeren er 00:15 UTC, et nytt doegn i GMT.
            (_utc(2026, 9, 22, 0, 15), "2026-09-21", date(2026, 9, 21)),
            # 02:15 en tirsdag om vinteren er 01:15 UTC.
            (_utc(2026, 12, 15, 1, 15), "2026-12-14", date(2026, 12, 14)),
        ],
        ids=["sommer", "vinter"],
    )
    def test_tirsdag_kl_02_15_henter_mandagen(self, stier, oeyeblikk, gaarsdagen_i_gmt, mandag):
        """Gaarsdagens 20 kall er fra et tidligere doegn i GMT, saa kvoten er
        hel. Ville feilet hvis tirsdagen kom med, eller kvoten var gaarsdagens."""
        raa, base = stier
        fredag = forrige_boersdag(mandag)
        ikke_tom(raa, base, datetime(fredag.year, fredag.month, fredag.day, 20, 30, tzinfo=timezone.utc))
        # Story 8.57 (622, TH4): ogsaa vurderingene og KI-radene for dagen.
        from test_ki_tekst import FalskModell

        foer = ki_datoene(base)
        til: list[str] = []
        fil, kall, ut = kjoer_23(
            raa,
            base,
            oeyeblikk,
            som_api_et(til, mandag),
            les_kvote=kvote(brukt=20, dato=gaarsdagen_i_gmt),
            modell=FalskModell(),
        )
        assert fil == raa / f"kurser-raa-{mandag.isoformat()}.json" and len(kall) == KALL
        assert set(til) == {mandag.isoformat()}
        assert mandag.isoformat() in datoene_i_vurdering(base)
        assert "20 kall igjen av dagens" in ut
        rader = kveldsrader(base, mandag)
        assert set(rader) == {a.symbol for a in AKSJEUNIVERS} and not any(rader.values())
        assert ki_datoene(base) - foer == {mandag.isoformat()}

    def test_0_kall_naar_mandagen_finnes(self, stier):
        raa, base = stier
        foer = ikke_tom(raa, base, MANDAG_KVELD_21_09)
        fil, kall, _ = kjoer_23(raa, base, _utc(2026, 9, 22, 0, 15), ingen_kall, ingen_noekkel, ingen_kall)
        assert fil is None and kall == [] and sha(base) == foer

    def test_natt_til_loerdag_gir_fredagen_uten_unntaket(self, stier):
        raa, base = stier
        ikke_tom(raa, base, _utc(2026, 9, 24, 20, 30))
        fil, kall, ut = kjoer_23(raa, base, _utc(2026, 9, 26, 0, 15), som_api_et([], date(2026, 9, 26)))
        assert fil == raa / "kurser-raa-2026-09-25.json" and len(kall) == KALL
        assert "forrige børsdag" not in ut


def test_ad_7_har_unntaket_fra_2_28():
    """AK9: unntaket staar under AD-7 i ARCHITECTURE-SPINE.md (svar 1a)."""
    from pathlib import Path

    tekst = (
        Path(__file__).resolve().parent.parent
        / "_bmad-output"
        / "planning-artifacts"
        / "architecture"
        / "architecture-G74-lund-osen-2026-09-22"
        / "ARCHITECTURE-SPINE.md"
    ).read_text(encoding="utf-8")
    # Story 8.57 (622, TH4): var bare ordene «story 2.28» og «forrige børsdag»,
    # som også står andre steder. Ville feilet hvis unntaket eller en av
    # grensene for det ble tatt bort.
    unntaket = [linje for linje in tekst.splitlines() if "(story 2.28, gruppens svar 20.12 kl. 21:29" in linje]
    assert len(unntaket) == 1
    for krav in (
        "skriver vurderingene og KI-radene for forrige børsdag når den dagen mangler",
        "En rad godtas bare for børsdagen rett før inneværende",
        "En rad som finnes, kan ikke skrives om, heller ikke av unntaket",
        "en eldre dag enn forrige børsdag avvises som før",
        "Uten unntaket er vernet uendret",
    ):
        assert krav in unntaket[0], krav
