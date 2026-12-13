"""Story 8.17a: periodevalget i oversikten, med søylene og indekslinja.

Kontrollpunktene i spesifikasjonen spec-8-17a-periodevalget-i-oversikten.md.
Ingen nettverk (AD-8): basen ligger i tmp_path (conftest.py), og demobasen
lages der den også. Tallene er regnet for hånd fra seriene under.
"""

import os
import re
import shutil
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
import lagring_sqlite
from conftest import uten_fra
from kursdata import Kursrad
from markedsoversikt import periodeendring
from perioder import EN_MND, EN_UKE, I_AAR, TRE_MND, startdag
from test_app import (
    FREDAG_09_10,
    HENTET,
    _boersdager_til,
    _indeks,
    _legg_inn_indeks,
    _synlig,
    fotnoten,
    skriv_serie,
    skriv_vurdering,
)
from test_hjelpefeltet import NETTLESER, _kjoer
from vurderingsdata import Vurdering

ONSDAG_09_09 = date(2026, 9, 9)
FREDAG_02_10 = date(2026, 10, 2)
MANDAG_05_10 = date(2026, 10, 5)
ONSDAG_07_10 = date(2026, 10, 7)
TORSDAG_08_10 = date(2026, 10, 8)

# Den justerte kursen de dagene som teller. Alle andre dager er 100.
# Siste børsdag 09.10: 110 mot 99 dagen før gir +11,11 %. 1 uke starter
# fredag 02.10 (80), så +37,50 %. 1 mnd starter onsdag 09.09 (50), så
# +120,00 %. Sluttkursen 09.10 er 120, ikke 110, så den ujusterte vises.
# Gjennomgangen (VG6): sluttkursen 07.10 er 105 og den justerte 100, så
# «Velg dag» viser at den ujusterte er sluttkursen også en annen dag.
SLUTT = {FREDAG_09_10: 120.0, ONSDAG_07_10: 105.0}
JUSTERT = {ONSDAG_09_09: 50.0, FREDAG_02_10: 80.0, ONSDAG_07_10: 100.0, TORSDAG_08_10: 99.0, FREDAG_09_10: 110.0}


@pytest.fixture
def klient():
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 12, 12, 0, tzinfo=timezone.utc))


@pytest.fixture(autouse=True)
def utenfor_docker(monkeypatch):
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.delenv(app_modul.I_DEMO, raising=False)


def _eqnr() -> list[Kursrad]:
    return [
        Kursrad(
            dato=d,
            slutt=SLUTT.get(d, JUSTERT.get(d, 100.0)),
            justert_slutt=JUSTERT.get(d, 100.0),
            volum=1000,
        )
        for d in _boersdager_til(FREDAG_09_10, 70)
    ]


def _kort() -> list[Kursrad]:
    """En serie som begynner mandag 05.10: 200 og så 210 siste børsdag."""
    dager = [d for d in _boersdager_til(FREDAG_09_10, 5) if d >= MANDAG_05_10]
    return [
        Kursrad(
            dato=d,
            slutt=210.0 if d == FREDAG_09_10 else 200.0,
            justert_slutt=210.0 if d == FREDAG_09_10 else 200.0,
            volum=1,
        )
        for d in dager
    ]


def _vurdering(trend: int, bevegelse: int, interesse: int, slutt: float = 100.0) -> Vurdering:
    utslag = [v for v in (trend, bevegelse, interesse) if v]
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
        styrke=len(utslag),
        retning=retning,
        trend=trend,
        bevegelse=bevegelse,
        interesse=interesse,
        slutt=slutt,
        justert_slutt=slutt,
        trend_avvik=0.0,
        dagens_endring=0.0,
        standardavvik=0.01,
        volumforhold=1.0,
    )


def _basen(med_indeks: bool = False) -> None:
    """EQNR med den håndregnede serien og 3 av 3 siste børsdag, men 2 av 3
    onsdag 07.10. DNB med samme serie, 2 av 3 siste børsdag og 3 av 3
    onsdag 07.10. AKRBP med den korte serien."""
    hentet = datetime.fromisoformat(HENTET)
    skriv_serie("EQNR", _eqnr(), hentet, vurdert=False)
    skriv_serie("DNB", _eqnr(), hentet, vurdert=False)
    skriv_serie("AKRBP", _kort(), hentet, vurdert=False)
    skriv_vurdering("EQNR", FREDAG_09_10, _vurdering(1, 1, 1, 120.0))
    skriv_vurdering("EQNR", ONSDAG_07_10, _vurdering(1, 1, 0))
    skriv_vurdering("DNB", FREDAG_09_10, _vurdering(1, 1, 0, 120.0))
    skriv_vurdering("DNB", ONSDAG_07_10, _vurdering(1, 1, 1))
    if med_indeks:
        # 1 uke: 1000 fredag 02.10 og 1100 siste børsdag, så +10,00 %. Siste
        # børsdag mot torsdag: 0,00 %. Onsdag 07.10 mot tirsdag: +5,00 %.
        _legg_inn_indeks(
            _indeks(
                [
                    (FREDAG_02_10, 1000.0),
                    (date(2026, 10, 6), 1000.0),
                    (ONSDAG_07_10, 1050.0),
                    (TORSDAG_08_10, 1100.0),
                    (FREDAG_09_10, 1100.0),
                ]
            )
        )


def _rad(html: str, symbol: str) -> tuple[str, str]:
    """Klassen og den synlige teksten i raden for symbolet i tabellen.
    Story 8.41 (gruppens svar 08.12 kl. 17:44): uten leddet fra i lenkene."""
    html = uten_fra(html)
    for klasse, innhold in re.findall(
        r"<tr ?(?: class=\"([^\"]*)\")?>\s*<td class=\"selskap\">(.*?)</tr>", html, re.DOTALL
    ):
        if f'href="/aksje/{symbol}"' in innhold:
            return klasse, _synlig(innhold)
    raise AssertionError(f"ingen rad for {symbol}")


def _rad_html(html: str, symbol: str) -> str:
    html = uten_fra(html)  # Story 8.41: uten leddet fra i lenkene.
    for innhold in re.findall(r"<td class=\"selskap\">(.*?)</tr>", html, re.DOTALL):
        if f'href="/aksje/{symbol}"' in innhold:
            return innhold
    raise AssertionError(symbol)


def _soeylelista(html: str) -> str:
    return _synlig(html.split('<figure class="soeyler">', 1)[1].split("</figure>", 1)[0])


class TestEndringenForPerioden:
    def test_startdagene_er_regelen_fra_8_16(self):
        """Ville feilet hvis oversikten hadde en egen regel for startdagen."""
        assert startdag(EN_UKE, FREDAG_09_10) == FREDAG_02_10
        assert startdag(EN_MND, FREDAG_09_10) == ONSDAG_09_09

    def test_1_uke_og_1_mnd_mot_den_haandregnede_serien(self):
        """110 mot 80 og 110 mot 50. Ville feilet hvis endringen ble regnet
        fra dagen før (11,11 %) eller på den ujusterte kursen (120)."""
        serie = _eqnr()
        uke, fra_uke = periodeendring(serie, FREDAG_02_10, FREDAG_09_10)
        mnd, fra_mnd = periodeendring(serie, ONSDAG_09_09, FREDAG_09_10)
        assert uke == pytest.approx(37.5) and fra_uke is None
        assert mnd == pytest.approx(120.0) and fra_mnd is None

    def test_hull_i_en_lengre_serie_og_i_aar_paa_aarets_foerste_dag(self):
        """Gjennomgangen (ECH3, ECH2). Mangler serien startdagen, men har
        dager før, er den ikke kortere, og «fra» står ikke. På årets første
        børsdag er I år 0,00 %. Ville feilet med «fra» ved et hull, eller «–»
        for I år 02.01."""
        uten_startdagen = [rad for rad in _eqnr() if rad.dato != FREDAG_02_10]
        endring, fra = periodeendring(uten_startdagen, FREDAG_02_10, FREDAG_09_10)
        assert fra is None and endring == pytest.approx((110 - 100) / 100 * 100)
        foerste = date(2026, 1, 2)
        rader = [Kursrad(dato=foerste, slutt=10.0, justert_slutt=10.0, volum=1)]
        assert startdag(I_AAR, foerste) == foerste
        assert periodeendring(rader, foerste, foerste) == (0.0, None)

    def test_1_uke_og_1_mnd_paa_siden(self, klient):
        """Ville feilet hvis tabellen viste endringen fra dagen før ved en
        periode, eller ikke sa hvilken periode kolonnen gjelder."""
        _basen()
        siste = _rad(klient.get("/").data.decode("utf-8"), "EQNR")[1]
        uke_html = klient.get("/?periode=1-uke").data.decode("utf-8")
        mnd_html = klient.get("/?periode=1-mnd").data.decode("utf-8")
        assert "+11,11 %" in siste
        assert "+37,50 %" in _rad(uke_html, "EQNR")[1]
        assert "+120,00 %" in _rad(mnd_html, "EQNR")[1]
        assert "Endringen gjelder 1 uke, fra 02.10 til 09.10." in _synlig(uke_html)
        assert "Endringen gjelder 1 måned, fra 09.09 til 09.10." in _synlig(mnd_html)
        # Gjennomgangen (VG2): kolonneraden sier perioden.
        assert re.search(r'Hjelp: endring.*?<span class="under">1 uke</span></th>', uke_html, re.DOTALL)

    def test_en_kortere_serie_regnes_fra_foerste_dag_og_sier_det(self, klient):
        """AKRBP begynner 05.10: 210 mot 200 er +5,00 %, og raden sier «fra
        05.10». Ville feilet hvis aksjen fikk «–», eller tallet sto uten
        datoen."""
        _basen()
        html = klient.get("/?periode=1-mnd").data.decode("utf-8")
        tekst = _rad(html, "AKRBP")[1]
        assert "+5,00 %" in tekst and "fra 05.10" in tekst
        assert 'class="fra"' not in _rad_html(html, "EQNR")

    def test_sluttkursen_og_signalet_gjelder_siste_boersdag(self, klient):
        """Svar a kl. 12:35. Ville feilet hvis sluttkursen eller signalet
        fulgte perioden: sluttkursen 09.10 er 120,00, og signalet 3 av 3."""
        _basen()
        html = klient.get("/?periode=1-uke").data.decode("utf-8")
        klasse, tekst = _rad(html, "EQNR")
        assert "120,00" in tekst and "3 av 3" in tekst
        assert klasse == "utslag alle"
        assert "Sluttkursen og signalet gjelder siste børsdag." in _synlig(html)


# Gruppens svar 30.10 kl. 10:45 (ECH1): linja over tabellen, søylene og
# kursgrafen sier dagen den første kursen i perioden er fra. 3 mnd fra
# torsdag 26.03.2026 starter etter regelen fredag 26.12.2025, som er en
# hverdag utenfor børskalenderen, men stengt. Seriene har hverdagene fra
# 01.12.2025 uten de stengte dagene i jula, og 2026 etter kalenderen.
TORSDAG_26_03 = date(2026, 3, 26)
STENGT_2025 = {date(2025, 12, 24), date(2025, 12, 25), date(2025, 12, 26), date(2025, 12, 31)}
MANDAG_29_12 = date(2025, 12, 29)


def _hverdager(fra: date, til: date) -> list[date]:
    from boersdag import UtenforKalenderen, er_boersdag

    dager, dag = [], fra
    while dag <= til:
        try:
            aapen = er_boersdag(dag)
        except UtenforKalenderen:
            aapen = dag.weekday() < 5 and dag not in STENGT_2025
        if aapen:
            dager.append(dag)
        dag += timedelta(days=1)
    return dager


def _serie_fra(fra: date, grunnlag: date, verdi: float = 50.0) -> list[Kursrad]:
    """Kurs 100 alle dager, og verdi på grunnlag, så endringen til siste dag
    er (100 - verdi) / verdi."""
    return [
        Kursrad(
            dato=d, slutt=verdi if d == grunnlag else 100.0, justert_slutt=verdi if d == grunnlag else 100.0, volum=1
        )
        for d in _hverdager(fra, TORSDAG_26_03)
    ]


class TestFoersteKursen:
    def test_en_periode_som_begynner_paa_en_stengt_dag(self, klient):
        """Ville feilet hvis linja over tabellen eller søylene nevnte
        26.12.2025, som er stengt, eller radene fikk «fra» fordi ingen serie
        har den dagen. Endringen er fra 29.12.2025 (50) til 26.03 (100)."""
        assert startdag(TRE_MND, TORSDAG_26_03) == date(2025, 12, 26)
        hentet = datetime.fromisoformat(HENTET)
        skriv_serie("EQNR", _serie_fra(date(2025, 12, 1), MANDAG_29_12), hentet, vurdert=False)
        skriv_serie("DNB", _serie_fra(date(2025, 12, 1), MANDAG_29_12), hentet, vurdert=False)
        # Indekslageret tar bort dager utenfor kalenderen, så indeksen begynner
        # 02.01.2026, og søylene står uten linje (BH4, ECH4).
        _legg_inn_indeks(_indeks([(d, 1000.0) for d in _hverdager(date(2026, 1, 2), TORSDAG_26_03)]))
        html = klient.get("/?periode=3-mnd").data.decode("utf-8")
        assert "26.12.2025" not in html
        assert "Endringen gjelder 3 måneder, fra 29.12.2025 til 26.03." in _synlig(html)
        assert "+100,00 %" in _rad(html, "EQNR")[1]
        assert 'class="fra"' not in html
        lista = _soeylelista(html)
        assert "Endring per aksje 3 måneder, fra 29.12.2025 til 26.03" in lista
        assert "Regnet fra første dag" not in lista
        assert "Ingen stiplet linje: indeksen har ingen endring for perioden." in lista

    def test_en_periode_som_begynner_foer_kursene(self, klient):
        """1 år fra 26.03.2026 starter 26.03.2025, men kursene begynner
        mandag 02.03.2026. Ville feilet hvis linja sa 26.03.2025, eller
        alle radene fikk «fra» i stedet for bare AKRBP, som begynner 16.03."""
        hentet = datetime.fromisoformat(HENTET)
        mars = date(2026, 3, 2)
        skriv_serie("EQNR", _serie_fra(mars, mars), hentet, vurdert=False)
        skriv_serie("AKRBP", _serie_fra(date(2026, 3, 16), date(2026, 3, 16), 80.0), hentet, vurdert=False)
        html = klient.get("/?periode=1-aar").data.decode("utf-8")
        assert "26.03.2025" not in html
        assert "Endringen gjelder 1 år, fra 02.03 til 26.03." in _synlig(html)
        assert 'class="fra"' not in _rad_html(html, "EQNR")
        akrbp = _rad(html, "AKRBP")[1]
        assert "+25,00 %" in akrbp and "fra 16.03" in akrbp

    def test_kursgrafen_sier_foerste_kurs_ved_en_stengt_startdag(self, klient):
        """Linja i kursgrafen fra 8.16. Ville feilet hvis grafen nevnte
        26.12.2025, eller sa at serien er kortere enn perioden."""
        skriv_serie("EQNR", _serie_fra(date(2025, 12, 1), MANDAG_29_12), datetime.fromisoformat(HENTET), vurdert=False)
        html = klient.get("/aksje/EQNR?periode=3-mnd").data.decode("utf-8")
        assert "26.12.2025" not in html
        assert "29.12.2025 til 26.03." in _synlig(html)
        assert "Kursserien begynner" not in html


class TestVelgDag:
    def test_dagen_viser_det_som_er_lagret(self, klient):
        """Onsdag 07.10: EQNR har 2 av 3 lagret, og endringen den dagen er
        0,00 % (100 mot 100). Ville feilet hvis siden viste signalet for
        siste børsdag."""
        _basen()
        tekst = _rad(klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8"), "EQNR")[1]
        assert "2 av 3" in tekst and "0,00 %" in tekst and "105,00" in tekst
        # Snudd i story 8.44 (AK13): teksten «3 av 3 siste børsdag» er tatt bort.
        assert "siste børsdag" not in tekst

    def test_dagen_er_en_liste_i_fr_102_rekkefoelgen(self, klient):
        """Gjennomgangen (VG3, VG11): 07.10 har DNB 3 av 3 og EQNR 2 av 3,
        og AKRBP har ingen rad. Ville feilet med rekkefølgen fra lista eller
        fra siste børsdag, eller med delen «Skilte seg ut» for dagen."""
        _basen()
        html = klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8")
        rekkefoelge = re.findall(r'<td class="selskap">.*?<a href="/aksje/([A-Z]+)">', uten_fra(html), re.DOTALL)
        assert rekkefoelge.index("DNB") < rekkefoelge.index("EQNR") < rekkefoelge.index("AKRBP")
        assert 'class="del ut"' not in html and 'class="del oevrige"' not in html

    def test_siste_boersdag_valgt_som_dag_er_siste_boersdag(self, klient):
        """Gjennomgangen (BH5, VG9): «Velg dag» 09.10 gir siste børsdag med
        delene og 2 av 3. Ville feilet hvis samme dag ble merket på to måter."""
        _basen()
        html = klient.get("/?periode=velg&dag=2026-10-09").data.decode("utf-8")
        assert re.findall(r'<a href="/\?periode=([a-z0-9-]+)#perioden" aria-current="true">', html) == ["siste"]
        assert _rad(html, "DNB")[0] == "utslag" and 'class="del ut"' in html

    def test_en_boersdag_foer_serien_begynner_og_sortering_paa_kurs(self, klient):
        """Gjennomgangen (ECH7, BH1, BH2): AKRBP begynner 05.10, så 02.10
        har den ingen kurs, og raden sier det. Sortering på sluttkurs tåler
        raden uten kurs. Ville feilet med «ikke vurdert» eller en feilside."""
        _basen()
        svar = klient.get("/?periode=velg&dag=2026-10-02&sorter=kurs&orden=stigende")
        assert svar.status_code == 200
        tekst = _rad(svar.data.decode("utf-8"), "AKRBP")[1]
        assert "– ingen kurs fra dagen" in tekst and "ikke vurdert" not in tekst

    def test_en_dag_uten_rad_og_en_dag_som_ikke_er_boersdag(self, klient):
        """Tirsdag 06.10 har ingen rad i vurdering, og lørdag 03.10 er ikke
        børsdag. Ville feilet hvis signalet ble regnet på nytt (AD-7)."""
        _basen()
        tirsdag = _rad(klient.get("/?periode=velg&dag=2026-10-06").data.decode("utf-8"), "DNB")[1]
        loerdag = _rad(klient.get("/?periode=velg&dag=2026-10-03").data.decode("utf-8"), "DNB")[1]
        assert "– ikke vurdert" in tirsdag and "av 3" not in tirsdag
        assert "– ikke børsdag" in loerdag

    def test_foer_vurderingene_i_demoen_uten_signal(self, klient, monkeypatch):
        """Demoen har vurderinger fra 21.09. Ville feilet hvis «Velg dag»
        15.09 viste et signal, for eksempel ett regnet av kursene.

        Rettet 2026-11-14 (story 2.17, gruppens svar kl. 05:41-05:49): 15.09
        har signalet regnet i ettertid, så testen bruker tirsdag 03.03, der
        aksjene har for få kurser og ingen vurdering."""
        sti = lagring_sqlite.demo_sti()
        sti.parent.mkdir(parents=True, exist_ok=True)
        mal = sti.with_name("demomal.db")
        demo.lag_demobase(mal, skriv=lambda _: None, med_ki=False)
        shutil.copy(mal, sti)
        monkeypatch.setenv(app_modul.I_DEMO, "1")
        # Story 8.35: tabellen over «Dine egne aksjer», og 18 aksjer i demoen.
        html = klient.get("/?periode=velg&dag=2026-03-03").data.decode("utf-8").split('id="dine-egne-aksjer"', 1)[0]
        rader = re.findall(r"<td class=\"selskap\">(.*?)</tr>", html, re.DOTALL)
        assert len(rader) == 18
        for rad in rader:
            tekst = _synlig(rad).replace("3 av 3 siste børsdag", "")
            assert "av 3" not in tekst, tekst
            # Rettet 2026-11-14 (story 2.17): Varde Systemer har ingen kurs
            # 03.03 og står med «ingen kurs fra dagen».
            assert "ikke vurdert" in tekst or "ingen kurser ennå" in tekst or "ingen kurs fra dagen" in tekst, tekst
        assert "Tabellen viser tirsdag 03.03" in _synlig(html)
        # Gjennomgangen (VG8): fotnoten om «ikke vurdert» står for dagen.
        assert fotnoten(html)


class TestGultOgToAvTre:
    def test_gult_og_2_av_3_fra_dagen_som_vises(self, klient):
        """Designregler §3. 07.10 har DNB 3 av 3 og EQNR 2 av 3, mens siste
        børsdag har EQNR 3 av 3 og DNB 2 av 3. Snudd i story 8.44 (AK13):
        raden merkes etter signalet den dagen, som på siste børsdag. Testen
        het test_gult_fra_siste_boersdag_ogsaa_en_annen_dag, og gult kom fra
        siste børsdag uten pille, og 2 av 3 ble ikke merket. Ville feilet med
        merkingen fra siste børsdag."""
        _basen()
        html = klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8")
        eqnr_klasse, eqnr = _rad(html, "EQNR")
        dnb_klasse, dnb = _rad(html, "DNB")
        assert dnb_klasse == "utslag alle" and "siste børsdag" not in dnb
        assert eqnr_klasse == "utslag" and "siste børsdag" not in eqnr
        assert '<span class="pille tre-av-tre">3 av 3</span>' in _rad_html(html, "DNB")
        assert '<span class="pille to-av-tre">2 av 3</span>' in _rad_html(html, "EQNR")

    def test_ved_en_periode_merkes_2_av_3_som_paa_siste_boersdag(self, klient):
        """Ved en periode gjelder signalet siste børsdag, så 2 av 3 merkes.
        Ville feilet hvis perioden tok bort merkingen."""
        _basen()
        html = klient.get("/?periode=1-uke").data.decode("utf-8")
        assert _rad(html, "EQNR")[0] == "utslag alle"
        assert _rad(html, "DNB")[0] == "utslag"
        assert "pille to-av-tre" in _rad_html(html, "DNB")


class TestSoeyleneOgLinja:
    def test_soeylene_og_linja_foelger_perioden(self, klient):
        """1 uke: EQNR +37,50 % og indeksen +10,00 %. Ville feilet hvis
        søylene viste endringen for siste børsdag mens tabellen viste en uke."""
        _basen(med_indeks=True)
        html = klient.get("/?periode=1-uke").data.decode("utf-8")
        lista = _soeylelista(html)
        eqnr = re.search(r"\(EQNR[^)]*\): ([^.]*)", lista).group(1)
        assert eqnr.startswith("+37,50 %"), lista
        assert "Indeksen, den stiplede linja: +10,00 %." in lista
        assert "Endring per aksje 1 uke, fra 02.10 til 09.10" in lista
        assert "Regnet fra første dag serien har, fordi den ikke går tilbake til 02.10: Aker BP." in lista
        # Gjennomgangen (VG7, VG2): linja er grønn for indeksen som steg, og
        # skjermleseren hører perioden.
        assert '<span class="indekslinje opp"' in html
        assert "Søyler for 3 aksjer 1 uke, fra 02.10 til 09.10" in lista

    def test_indeksen_som_begynner_etter_startdagen_gir_ingen_linje(self, klient):
        """Gjennomgangen (BH4, ECH4): indeksen begynner 05.10, og 1 uke
        starter 02.10. Ville feilet hvis linja gjaldt en kortere tid enn
        søylene uten at siden sa det."""
        _basen()
        _legg_inn_indeks(_indeks([(MANDAG_05_10, 1000.0), (TORSDAG_08_10, 1050.0), (FREDAG_09_10, 1100.0)]))
        html = klient.get("/?periode=1-uke").data.decode("utf-8")
        assert 'class="indekslinje' not in html
        assert "Ingen stiplet linje: indeksen har ingen endring for perioden." in html

    def test_soeylene_paa_siste_boersdag_og_en_valgt_dag(self, klient):
        """Siste børsdag: EQNR +11,11 % og indeksen 0,00 %. Onsdag 07.10:
        EQNR 0,00 % og indeksen +5,00 %. Ville feilet hvis søylene ikke
        fulgte «Velg dag»."""
        _basen(med_indeks=True)
        siste = _soeylelista(klient.get("/").data.decode("utf-8"))
        dagen = _soeylelista(klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8"))
        assert re.search(r"\(EQNR[^)]*\): \+11,11 %", siste)
        assert "Indeksen, den stiplede linja: 0,00 %." in siste
        assert re.search(r"\(EQNR[^)]*\): 0,00 %", dagen)
        assert "Indeksen, den stiplede linja: +5,00 %." in dagen
        assert "Endring per aksje 07.10" in dagen

    def test_bransjesymbolet_er_gult_ved_3_av_3_den_dagen(self, klient):
        """FR-105. Snudd i story 8.44 (AK13, spørsmål 11, som foreslått):
        symbolet følger dagen. 07.10 har DNB 3 av 3 og EQNR 2 av 3. Testen het
        test_bransjesymbolet_er_gult_ved_3_av_3_siste_boersdag, og symbolet
        var gult ved EQNR, som har 3 av 3 siste børsdag."""
        _basen(med_indeks=True)
        html = klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8")
        etiketter = {
            s: k for k, s in re.findall(r'<a class="etikett( tre-av-tre)?" href="/aksje/([A-Z]+)"', uten_fra(html))
        }
        assert etiketter["DNB"] == " tre-av-tre" and etiketter["EQNR"] == ""


class TestTabellensDag:
    """Gruppens svar 30.10 kl. 10:45 (VG5): søylene og indekslinja følger
    tabellens dag, ikke indeksens siste dato."""

    def test_indeksen_en_dag_foran_tabellen(self, klient):
        """Aksjene slutter torsdag 08.10, indeksen fredag 09.10. Indeksen
        08.10 mot 07.10 er 1100 mot 1050, +4,76 %, og 1 uke fra 01.10 (1000)
        er +10,00 %. Fra indeksens dato ville det vært +10,00 % og +21,00 %,
        og EQNR -1,00 % (99 mot 100) ville vært uten søyle. Ville feilet hvis
        søylene eller linja fulgte indeksens dato."""
        hentet = datetime.fromisoformat(HENTET)
        skriv_serie("EQNR", _eqnr()[:-1], hentet, vurdert=False)
        skriv_serie("DNB", _eqnr()[:-1], hentet, vurdert=False)
        _legg_inn_indeks(
            _indeks(
                [
                    (date(2026, 10, 1), 1000.0),
                    (FREDAG_02_10, 1000.0),
                    (date(2026, 10, 6), 1000.0),
                    (ONSDAG_07_10, 1050.0),
                    (TORSDAG_08_10, 1100.0),
                    (FREDAG_09_10, 1210.0),
                ]
            )
        )
        siste = _soeylelista(klient.get("/").data.decode("utf-8"))
        uke = _soeylelista(klient.get("/?periode=1-uke").data.decode("utf-8"))
        # Gjennomgangen 30.10 (ECH3): søylene gjelder tabellens dag, så
        # overskriften har ingen egen dato, og indeksens dato står ved indeksen.
        assert "Dagens endring per aksje" in siste
        assert "Equinor (EQNR, Energi): -1,00 %." in siste
        assert "Indeksen, den stiplede linja: +4,76 %." in siste
        assert "Endring per aksje 1 uke, fra 01.10 til 08.10" in uke
        assert "Indeksen, den stiplede linja: +10,00 %." in uke
        assert "Indeksen har ingen kurs" not in siste + uke

    @pytest.mark.parametrize("adresse", ["/", "/?periode=1-uke"])
    def test_indeksen_en_dag_bak_tabellen(self, klient, adresse):
        """Aksjene slutter fredag 09.10, indeksen torsdag 08.10. Søylene
        gjelder 09.10, uten linje, og over søylene står det at indeksen
        mangler kurs. Ville feilet hvis søylene fulgte indeksens dato (EQNR
        -1,00 % 08.10), eller linja sto uten at siden sa hvorfor."""
        _basen()
        _legg_inn_indeks(
            _indeks(
                [
                    (FREDAG_02_10, 1000.0),
                    (date(2026, 10, 6), 1000.0),
                    (ONSDAG_07_10, 1050.0),
                    (TORSDAG_08_10, 1100.0),
                ]
            )
        )
        html = klient.get(adresse).data.decode("utf-8")
        lista = _soeylelista(html)
        eqnr = re.search(r"\(EQNR[^)]*\): ([^.]*)", lista).group(1)
        assert eqnr.startswith("+37,50" if "uke" in adresse else "+11,11"), lista
        assert 'class="indekslinje' not in html
        figur = html.split('<figure class="soeyler">', 1)[1]
        assert figur.index("Indeksen har ingen kurs 09.10, så det er ingen stiplet linje.") < figur.index(
            'class="felt"'
        )
        assert "Ingen stiplet linje" not in lista

    def test_en_valgt_dag_indeksen_ikke_har(self, klient):
        """Gjennomgangen 30.10 (VG1, BH14): indeksen mangler onsdag 07.10.
        Ville feilet hvis linja var indeksens endring dagen før, eller siden
        ikke sa at indeksen mangler kurs den dagen."""
        _basen()
        _legg_inn_indeks(
            _indeks(
                [(FREDAG_02_10, 1000.0), (date(2026, 10, 6), 1000.0), (TORSDAG_08_10, 1100.0), (FREDAG_09_10, 1100.0)]
            )
        )
        html = klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8")
        lista = _soeylelista(html)
        assert "Endring per aksje 07.10" in lista
        assert 'class="indekslinje' not in html
        assert "Indeksen har ingen kurs 07.10, så det er ingen stiplet linje." in lista
        assert "Ingen stiplet linje" not in lista
        # Gjennomgangen (VG2): også tallet over søylene, og ingen «x av N».
        assert _indekstallet(html) == "Indeksen har ingen kurs 07.10."
        assert "gikk bedre enn indeksen" not in _synlig(html)


def _indekstallet(html: str) -> str:
    """Den synlige teksten i linja med tallet over søylene."""
    treff = re.search(r'<p class="indekstall">(.*?)</p>', html, re.DOTALL)
    assert treff, "linja med tallet over søylene mangler"
    return _synlig(treff.group(1))


class TestTalletOverSoeylene:
    """Gruppens svar 30.10 kl. 12:21 (e): hele delen med hovedindeksen
    følger tabellens dag, også tallet over søylene."""

    def test_indeksen_en_dag_foran_tabellen(self, klient):
        """Aksjene slutter torsdag 08.10, indeksen fredag 09.10 (1210). Tallet
        er 1 100,00 for 08.10, med +4,76 % mot 07.10 (1050), og «x av N» for
        08.10, der begge aksjene gikk 99 mot 100, -1,00 %, dårligere enn
        indeksen. Ville feilet hvis tallet, endringen eller «x av N» fulgte
        indeksens siste dag: 1 210,00, +10,00 % og 09.10."""
        hentet = datetime.fromisoformat(HENTET)
        skriv_serie("EQNR", _eqnr()[:-1], hentet, vurdert=False)
        skriv_serie("DNB", _eqnr()[:-1], hentet, vurdert=False)
        _legg_inn_indeks(_indeks([(ONSDAG_07_10, 1050.0), (TORSDAG_08_10, 1100.0), (FREDAG_09_10, 1210.0)]))
        html = klient.get("/").data.decode("utf-8")
        tallet = _indekstallet(html)
        assert tallet == "1 100,00 +4,76 %", tallet
        assert 'class="indeksdato"' not in html
        assert "0 av 2 gikk bedre enn indeksen." in _synlig(html)

    @pytest.mark.parametrize("adresse", ["/", "/?periode=1-uke"])
    def test_indeksen_en_dag_bak_tabellen(self, klient, adresse):
        """Aksjene slutter fredag 09.10, indeksen torsdag 08.10. Ville
        feilet hvis tallet var torsdagens, eller siden ikke sa at indeksen
        mangler kurs fredag der tallet ellers står og over søylene."""
        _basen()
        _legg_inn_indeks(_indeks([(ONSDAG_07_10, 1050.0), (TORSDAG_08_10, 1100.0)]))
        html = klient.get(adresse).data.decode("utf-8")
        assert _indekstallet(html) == "Indeksen har ingen kurs 09.10."
        assert "gikk bedre enn indeksen" not in _synlig(html)
        assert "Indeksen har ingen kurs 09.10, så det er ingen stiplet linje." in _soeylelista(html)
        assert 'class="indekslinje' not in html

    def test_en_valgt_dag_gir_tallet_den_dagen(self, klient):
        """«Velg dag» onsdag 07.10: 1 050,00 og +5,00 % mot tirsdag (1000),
        med datoen ved tallet. Ville feilet hvis tallet var for siste
        børsdag (1 100,00 og 0,00 %)."""
        _basen(med_indeks=True)
        html = klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8")
        assert _indekstallet(html) == "1 050,00 07.10 +5,00 %", _indekstallet(html)
        # Gjennomgangen (VG1): «x av N» for 07.10, der alle tre har 0,00 %
        # mot indeksens +5,00 %. 09.10 ville gitt 3 av 3.
        assert "0 av 3 gikk bedre enn indeksen." in _synlig(html)
        assert "3 av 3 gikk bedre" not in _synlig(html)


class TestAdressen:
    def test_siste_boersdag_er_valgt_naar_siden_aapnes(self, klient):
        """Designregler §2. Ville feilet hvis oversikten åpnet med 6 mnd som
        kursgrafen."""
        _basen()
        html = klient.get("/").data.decode("utf-8")
        valgt = re.findall(r'<a href="/\?periode=([a-z0-9-]+)#perioden" aria-current="true">', html)
        assert valgt == ["siste"]
        assert 'aria-label="Periode for oversikten"' in html

    def test_perioden_og_dagen_staar_i_adressen_ved_sortering(self, klient):
        """Ville feilet hvis et klikk i kolonneraden tok bort perioden eller
        dagen, eller «Standard rekkefølge» og stjernen gikk til siste børsdag."""
        _basen()
        uke = klient.get("/?periode=1-uke").data.decode("utf-8")
        # Story 8.23 (A2): lenkene i kolonneraden og «Standard rekkefølge» går til tabellen.
        assert 'href="/?periode=1-uke&amp;sorter=endring&amp;orden=synkende#aksjetoppen"' in uke
        sortert = klient.get("/?periode=1-uke&sorter=endring&orden=synkende").data.decode("utf-8")
        assert re.findall(r'<a href="/\?periode=([a-z0-9-]+)#perioden" aria-current="true">', sortert) == ["1-uke"]
        assert "+37,50 %" in _rad(sortert, "EQNR")[1]
        assert 'href="/?periode=1-uke#aksjetoppen">Standard rekkefølge</a>' in sortert
        assert 'name="tilbake" value="/?periode=1-uke&amp;sorter=endring&amp;orden=synkende"' in sortert
        dagen = klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8")
        assert 'href="/?periode=velg&amp;dag=2026-10-07&amp;sorter=endring&amp;orden=synkende#aksjetoppen"' in dagen

    def test_merkingen_sender_tilbake_med_perioden(self, klient):
        """Ville feilet hvis stjernen sendte tilbake til siste børsdag, eller
        godtok en ukjent periode."""
        assert app_modul.tilbake_etter_merking("/?periode=1-uke&sorter=kurs&orden=stigende") == (
            "/?periode=1-uke&sorter=kurs&orden=stigende"
        )
        assert app_modul.tilbake_etter_merking("/?periode=velg&dag=2026-10-07") == "/?periode=velg&dag=2026-10-07"
        assert app_modul.tilbake_etter_merking("/?periode=tull") == "/"
        # Story 8.17b: Min liste har periodevalget («Sammenlign med»), så
        # perioden følger med dit også.
        assert app_modul.tilbake_etter_merking("/min-liste?periode=1-uke") == "/min-liste?periode=1-uke"
        # Gjennomgangen (VG10): en dag som ikke er en dato, tas ikke med.
        assert app_modul.tilbake_etter_merking("/?periode=velg&dag=2026-1-07") == "/"

    def test_en_dag_uten_kurser_sier_hvorfor_det_ikke_er_soeyler(self, klient):
        """Gjennomgangen (VG10): lørdag 03.10. Ville feilet hvis søylene
        bare forsvant."""
        _basen(med_indeks=True)
        html = klient.get("/?periode=velg&dag=2026-10-03").data.decode("utf-8")
        assert "Ingen søyler: ingen aksje har kurs 03.10." in html

    def test_en_feil_i_adressen_gir_siste_boersdag_med_en_beskjed(self, klient):
        """Ville feilet med en feilside, eller med 6 mnd som i kursgrafen."""
        _basen()
        html = klient.get("/?periode=tull").data.decode("utf-8")
        assert (
            '<p class="periodebeskjed" role="status">Perioden «tull» finnes ikke, så oversikten viser siste børsdag.</p>'
            in html
        )
        assert "+11,11 %" in _rad(html, "EQNR")[1]

    def test_min_liste_har_periodevalget_som_sammenlign_med(self, klient):
        """Story 8.17b: Min liste har knappene, som «Sammenlign med», og
        tabellen er siste børsdag. Ville feilet hvis Min liste ikke fikk
        knappene, eller viste endringen for perioden øverst."""
        _basen()
        html = klient.get("/min-liste?vis=alle&periode=1-uke").data.decode("utf-8")
        assert '<nav class="periodevalg" aria-label="Sammenlign siste børsdag med">' in html
        assert "+11,11 %" in _rad(html, "EQNR")[1]


class TestTilgjengelig:
    def test_knappene_brytes_paa_smal_skjerm_og_har_fokus(self, klient):
        """390 px uten vannrett rulling: knappene brytes, og fokus er synlig.
        Ville feilet hvis raden med knappene ikke kunne brytes."""
        css = (Path(__file__).parent.parent / "src" / "static" / "stil.css").read_text(encoding="utf-8")
        assert "nav.periodevalg ul { display: flex; flex-wrap: wrap;" in css
        assert re.search(r"\.periodehode \{[^}]*flex-wrap: wrap", css)
        assert "nav.periodevalg a:focus-visible" in css

    def test_skjermleseren_hoerer_perioden_og_dagen(self, klient):
        """Ville feilet hvis skjermleseren bare fikk tallene uten å høre hva
        de gjelder: linja over tabellen sier det med ord."""
        _basen()
        html = klient.get("/?periode=velg&dag=2026-10-07").data.decode("utf-8")
        # Story 8.20a (del B, spørsmål 5 i 8.20): etiketten sier hva feltet
        # viser, og dagen står i feltet.
        assert '<label class="skjult" for="velg-dag">Dagen siden viser</label>' in html
        assert "Tabellen viser onsdag 07.10" in _synlig(html)
        assert 'required value="2026-10-07"' in html and 'aria-current="true">Vis dagen</button>' in html


# Gruppens svar 30.10 kl. 10:45 (VG1): 390 px prøvd i en nettleser uten
# vindu, som bildene i 3.3b og feltet i 8.0f (test_hjelpefeltet.py). Siden
# står i en iframe på 390 px, og skriptet måler bredden. Finnes ingen Edge
# eller Chrome, hoppes testen over, men ikke i CI, der pytest-jobben på
# ubuntu-latest har Chrome.
BREDDEN = """
  const b = document.documentElement.clientWidth;
  const brede = [];
  for (const el of document.querySelectorAll("body *")) {
    // Tabellen ruller i sin egen boks (story 8.2a), og hjelpefeltet er lukket.
    if (el.parentElement && el.parentElement.closest(".tabellboks")) continue;
    if (el.closest(".hjelpevindu, script")) continue;
    const r = el.getBoundingClientRect();
    if (r.width > 0 && (r.right > b + 0.5 || r.left < -0.5)) brede.push(el.tagName.toLowerCase() + "." + el.className);
  }
  ferdig({rull: document.documentElement.scrollWidth, brede: brede.slice(0, 10)});
"""


@pytest.mark.skipif(NETTLESER is None and not os.environ.get("CI"), reason="ingen Edge eller Chrome å prøve 390 px i")
class TestSmalSkjerm:
    @pytest.mark.parametrize(
        "adresse",
        ["/", "/?periode=1-uke", "/?periode=velg&dag=2026-10-07", "/?periode=i-aar&sorter=endring&orden=synkende"],
    )
    def test_ingen_vannrett_rulling_paa_390_px(self, klient, tmp_path, adresse):
        """Ville feilet hvis oversikten fikk vannrett rulling på 390 px:
        siden blir ikke bredere enn 390, og ingenting utenfor tabellens egen
        boks går ut over kanten, med periodevalget, linja, søylene og
        tabellen."""
        _basen(med_indeks=True)
        html = klient.get(adresse).data.decode("utf-8")
        assert 'class="periodehode"' in html and '<figure class="soeyler">' in html
        r = _kjoer(html, tmp_path, 390, BREDDEN)
        assert r == {"rull": 390, "brede": []}, r


# Story 9.11 (gruppens svar 12.11 kl. 18:00): prd.md har den gjeldende teksten,
# og de daterte linjene står ordrett i prd-endringslogg.md under kravet, med
# overskriften det hadde i taggen prd-vurdert-2026-11-12.
PRD_MAPPA = (
    Path(__file__).resolve().parent.parent
    / "_bmad-output"
    / "planning-artifacts"
    / "prds"
    / "prd-G74-lund-osen-2026-09-20"
)
PRD = PRD_MAPPA / "prd.md"
ENDRINGSLOGGEN = PRD_MAPPA / "prd-endringslogg.md"


def _kravet(tekst: str, overskrift: str) -> str:
    """Delen under en overskrift, til neste overskrift på samme nivå."""
    nivaa = overskrift.split(" ", 1)[0]
    return tekst.split(overskrift + "\n", 1)[1].split(f"\n{nivaa} ", 1)[0]


def test_fr_105_har_rettet_linja_om_en_dag_per_side():
    """Gruppens svar 30.10 kl. 12:21 (f): FR-105 får en Rettet-linje om at
    alle sidene følger samme regel, én dag per side, og at alt på siden,
    også indeksen, gjelder den dagen. Story 9.11: linja står i
    endringsloggen under FR-105, og regelen står i FR-105 i prd.md. Ville
    feilet hvis linja manglet, sto under et annet krav, ikke sa at indeksen
    følger tabellens dag, eller FR-105 i prd.md ikke hadde regelen."""
    fr105 = _kravet(ENDRINGSLOGGEN.read_text(encoding="utf-8"), "### FR-105 — Søylene under hovedindeksen")
    linja = " ".join(fr105.split("*Rettet 2026-10-30, gruppens svar kl. 12:21 (f):*", 1)[1].split("\n\n", 1)[0].split())
    assert linja.startswith(
        "alle sidene følger samme regel, én dag per side, og alt på siden, også indeksen, gjelder den dagen."
    )
    assert "tabellens dag" in linja and "ikke indeksens dato" in linja
    gjeldende = " ".join(_kravet(PRD.read_text(encoding="utf-8"), "#### FR-105 — Søylene under hovedindeksen").split())
    assert "En aksje uten kurs for tabellens dag får ingen søyle" in gjeldende


def test_fr_104_har_rettet_linja_om_tabellens_dag():
    """Gjennomgangen 30.10 (BH4): verdien, endringen og «x av N» står i
    FR-104, som sa indeksens siste børsdag. Story 9.11: linja står i
    endringsloggen under FR-104, og FR-104 i prd.md sier én dag per side.
    Ville feilet hvis linja manglet, eller prd.md ikke sa at alt gjelder
    tabellens dag."""
    fr104 = _kravet(ENDRINGSLOGGEN.read_text(encoding="utf-8"), "### FR-104 — Hovedindeksen i markedsoversikten")
    merke = "*Rettet 2026-10-30, gruppens svar kl. 12:21 (e og f):*"
    linja = " ".join(fr104.split(merke, 1)[1].split("\n\n", 1)[0].split())
    assert "tabellens dag" in linja and "ikke indeksens siste børsdag" in linja, linja
    gjeldende = " ".join(
        _kravet(PRD.read_text(encoding="utf-8"), "#### FR-104 — Hovedindeksen i markedsoversikten").split()
    )
    assert "Alt gjelder dagen eller perioden tabellen viser: én dag per side." in gjeldende


def test_fr_104_og_fr_105_har_unntaket_fra_en_dag_per_side():
    """Gruppens svar 02.11 kl. 17:40: tolkningen av f står, og avvikene
    beholdes som et felles unntak, slik koden er. Story 9.11: linjene står i
    endringsloggen, etter linja fra f fordi den er eldre, og unntaket står i
    FR-104 i prd.md. Ville feilet hvis linja manglet under FR-104 eller
    FR-105, sto før Rettet-linja fra f, ikke sa at raden og aksjesiden viser
    aksjens egen siste dag og at indekslinja i kursgrafen slutter ved
    indeksens siste kurs, eller unntaket manglet i prd.md."""
    tekst = ENDRINGSLOGGEN.read_text(encoding="utf-8")
    merke = "*Lagt til 2026-11-03, gruppens svar 02.11 kl. 17:40:*"
    krav = (
        ("### FR-104 — Hovedindeksen i markedsoversikten", "*Rettet 2026-10-30, gruppens svar kl. 12:21 (e og f):*"),
        ("### FR-105 — Søylene under hovedindeksen", "*Rettet 2026-10-30, gruppens svar kl. 12:21 (f):*"),
    )
    for overskrift, f in krav:
        avsnitt = _kravet(tekst, overskrift)
        assert merke in avsnitt, overskrift
        # Linja står etter regelen fra f, ikke før.
        assert avsnitt.index(f) < avsnitt.index(merke), overskrift
        linja = " ".join(avsnitt.split(merke, 1)[1].split("\n\n", 1)[0].split())
        assert "unntak" in linja and "egen siste dag" in linja, linja
        assert "indekslinja" in linja and "indeksens siste kurs" in linja, linja
    fr104 = _kravet(tekst, krav[0][0])
    linja = " ".join(fr104.split(merke, 1)[1].split("\n\n", 1)[0].split())
    assert "Min liste" in linja and "Aksjesiden" in linja and "Raden sier ikke hvilken dag" in linja, linja
    gjeldende = " ".join(
        _kravet(PRD.read_text(encoding="utf-8"), "#### FR-104 — Hovedindeksen i markedsoversikten").split()
    )
    assert "**Unntaket fra én dag per side.**" in gjeldende
    assert "Indeksen går bare til" in gjeldende
