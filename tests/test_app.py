"""Tester for Flask-ruta. Ingen nettverk, og ingen avhengighet til data/.

data/ er gitignorert, saa den finnes ikke i et ferskt klon. Testene fyller
derfor sin egen base i tmp_path (BASE_STI, pekt dit av conftest.py), og
sidene leser den gjennom de ekte portene (story 2.2 og 2.2b). monter tar et
oeyeblikksbilde med EODHDs feltnavn, oversetter det med SnapshotLeser som i
drift, skriver kursene og skriver saa vurderingen vurder() gir for nyeste
dag, slik hentekommandoen gjoer. Vurderingen skrives med adapterens egen
upsert, uten datokontrollen i skriv, fordi testseriene ikke ligger paa
inneveerende boersdag. Klokka sidene regner dagens dato av, staar fast.
"""

import json
import re
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

import pytest

import app as app_modul
import lagring_fil
import lagring_sqlite
from boersdag import UtenforKalenderen
from dokumentene import installasjonen
from kursdata import Kursleser, Kursrad
from lagring_fil import SnapshotKilde, SnapshotLeser
from lagring_sqlite import SqliteKurslager, aapne_base
from signalberegning import vurder
from vurderingsdata import Grunn, Vurdering

HENTET = "2026-09-21T15:40:00+00:00"

# Etter alle testseriene, saa ingen dato er etter i dag (tilstand).
NAA = datetime(2026, 12, 31, 12, 0, tzinfo=timezone.utc)

# Story 8.42, tillegg B: ukedagen i kildelinja.
UKEDAG = r"(?:mandag|tirsdag|onsdag|torsdag|fredag|lørdag|søndag)"


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    monkeypatch.setattr(app_modul, "naa", lambda: NAA)


@pytest.fixture(autouse=True)
def utenfor_docker(monkeypatch):
    """Testene kjoerer som med uv. En test som vil se Docker-kommandoen,
    setter OSE_I_DOCKER selv (story 3.3)."""
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)


@pytest.fixture
def klient():
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def serie(kurser, volumer=None):
    volumer = volumer or [1000] * len(kurser)
    return [
        Kursrad(
            dato=date(2026, 9, 1) + timedelta(days=i),
            slutt=kurs,
            justert_slutt=kurs,
            volum=volum,
        )
        for i, (kurs, volum) in enumerate(zip(kurser, volumer))
    ]


def eodhd(rad: Kursrad) -> dict:
    """Raden slik den staar i oeyeblikksbildet, med EODHDs feltnavn."""
    return {
        "date": rad.dato.isoformat(),
        "close": rad.slutt,
        "adjusted_close": rad.justert_slutt,
        "volume": rad.volum,
    }


def snapshot(serier: dict[str, list], hentet: str | None = HENTET) -> SnapshotKilde:
    """Et oeyeblikksbilde i minnet. Kursrad skrives som EODHD-rader, og en
    rad som allerede er en dict, staar urort - slik kan en test legge inn en
    rad oversettelsen ikke godtar."""
    return SnapshotKilde(
        hentet=hentet,
        serier={symbol: [eodhd(r) if isinstance(r, Kursrad) else r for r in rader] for symbol, rader in serier.items()},
    )


def skriv_vurdering(symbol: str, dato: date, innhold: Vurdering | Grunn) -> None:
    """Raden i vurdering, med adapterens egen upsert og uten datokontrollen
    i skriv. Bare for testene: testseriene ligger ikke paa inneveerende
    boersdag."""
    if isinstance(innhold, Vurdering):
        verdier = (*(getattr(innhold, k) for k in lagring_sqlite.VURDERINGSKOLONNER), None)
    else:
        verdier = (*(None for _ in lagring_sqlite.VURDERINGSKOLONNER), innhold.value)
    tilkobling = aapne_base(lagring_sqlite.BASE_STI)
    try:
        with tilkobling:
            tilkobling.execute(lagring_sqlite._UPSERT, (symbol, dato.isoformat(), *verdier))
    finally:
        tilkobling.close()


def skriv_serie(symbol: str, rader: list[Kursrad], hentet: datetime, vurdert: bool = True):
    """Kursene inn i basen, og vurderingen for nyeste dag slik hentekommandoen
    regner den (vurder, story 2.5). vurdert=False er som --les-inn."""
    tilkobling = aapne_base(lagring_sqlite.BASE_STI)
    try:
        SqliteKurslager(tilkobling).erstatt_serie(symbol, rader, hentet)
    finally:
        tilkobling.close()
    if vurdert:
        skriv_vurdering(symbol, rader[-1].dato, vurder(rader, rader[-1].dato))


def monter(monkeypatch, kilde, vurdert: bool = True):
    """Oeyeblikksbildet inn i basen, oversatt med SnapshotLeser slik
    filadapteren gir det, med vurderingen for nyeste dag. None gir en tom
    base, som foer foerste henting."""
    if kilde is None:
        return
    leser = SnapshotLeser(kilde)
    for symbol in kilde.serier:
        rader = leser.serie(symbol)
        if rader:
            skriv_serie(symbol, rader, leser.sist_hentet(symbol), vurdert)


def monter_lager(monkeypatch, tider: dict[str, datetime]):
    """Hvert symbol i basen med sin egen tid. Slik kan en test gi symbolene
    ulik sist_hentet, noe et oeyeblikksbilde ikke kan."""
    for symbol, tid in tider.items():
        skriv_serie(symbol, serie([100.0] * 60 + [101.0]), tid)


def fyll_basen(serier: dict[str, list[Kursrad]], hentet: str = HENTET) -> None:
    """Seriene inn i basen i BASE_STI, som conftest.py peker mot tmp_path."""
    tilkobling = aapne_base(lagring_sqlite.BASE_STI)
    try:
        lager = SqliteKurslager(tilkobling)
        for symbol, rader in serier.items():
            lager.erstatt_serie(symbol, rader, datetime.fromisoformat(hentet))
    finally:
        tilkobling.close()


TOM_TILSTAND = "Ingen kurser i basen ennå"
# Story 3.4d (gruppens svar 22.10 kl. 23:19): den ekte teksten i fotnoten
# for «ikke vurdert», uten taggene og med ett mellomrom mellom ordene.
# Rettet 2026-11-14 (story 2.17, gruppens svar kl. 05:41-05:49): her sto at
# signalet «regnes aldri ut bakover». En tidligere børsdag uten vurdering får
# det regnet i ettertid ved neste henting når aksjen har nok kurser.
EKTE_FOTNOTE = (
    "«Ikke vurdert»: appen har ingen vurdering for dagen. Signalet lagres den kvelden kursene hentes, "
    "og for en tidligere børsdag uten vurdering regner neste henting det i ettertid når aksjen er i "
    "lista og har minst 51 kursdager i basen til og med dagen."
)


def fotnoten(html: str) -> str | None:
    """Teksten i fotnoten for «ikke vurdert», uten taggene og med ett
    mellomrom mellom ordene. Gjennomgangen 23.10 (BH2): fotnoten med
    «Ikke vurdert», ikke den første fotnoten på siden."""
    treff = re.search(r'<p class="fotnote">\s*(«Ikke vurdert».*?)</p>', html, re.DOTALL)
    if not treff:
        return None
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", treff.group(1))).strip()


def test_uten_kilde_viser_beskjed_i_stedet_for_aa_feile(klient, monkeypatch):
    monter(monkeypatch, None)

    svar = klient.get("/")

    assert svar.status_code == 200
    html = svar.data.decode("utf-8")
    assert TOM_TILSTAND in html
    assert app_modul.HENTEKOMMANDO in html


def test_tom_kilde_gir_ogsaa_beskjed(klient, monkeypatch):
    monter(monkeypatch, snapshot({}))

    svar = klient.get("/")

    assert svar.status_code == 200
    assert TOM_TILSTAND in svar.data.decode("utf-8")


def test_viser_selskapsnavn_og_de_fem_kolonnene(klient, monkeypatch):
    lang = serie([100.0] * 60 + [104.0])
    monter(monkeypatch, snapshot({"EQNR": lang}))

    html = klient.get("/").data.decode("utf-8")

    for overskrift in ("Selskap", "Sluttkurs", "Endring", "Signalstyrke", "Retning"):
        # Signalstyrke har «?» etter ordet fra story 8.0b, i samme celle.
        # Story 8.0d, PR 2: «NOK» bare under Sluttkurs (svar 2, BH9).
        nok = '(<span class="under">NOK</span>)' if overskrift == "Sluttkurs" else ""
        # Story 8.3: «★ = Min liste» under Selskap.
        if overskrift == "Selskap":
            nok = '(<span class="under">★ = Min liste</span>)'
        # Story 8.15: navnet er en lenke som sorterer, med en vinkel.
        # Gjennomgangen (BH5): lenken er påkrevd ved de som kan sorteres.
        # Story 8.15b: Selskap ogsaa, saa alle fem.
        lenke = r'<a class="sorter[^"]*" href="[^"]*">'
        etter = r'<span class="skjult">[^<]*</span><svg class="vinkel"[^>]*><path[^>]*/></svg></a>'
        assert re.search(rf"<th[^>]*>{lenke}{overskrift}{etter}( <button[^<]*>\?</button>)?{nok}</th>", html), (
            overskrift
        )
    assert "Equinor" in html


def test_retningen_vises_med_baade_tekst_og_symbol(klient, monkeypatch):
    """FR-103: symbolet staar ved siden av teksten, ikke i stedet for den.

    Teksten er FR-704s ord uendret - Positiv, ikke Opp.
    """
    stigende = serie([100.0] * 60 + [110.0])
    monter(monkeypatch, snapshot({"EQNR": stigende}))

    html = klient.get("/").data.decode("utf-8")

    assert "Positiv" in html
    assert "↑" in html
    assert ">Opp<" not in html


def test_symbolet_er_skjult_for_skjermlesere(klient, monkeypatch):
    """Teksten er den baerende kanalen. Pilen skal ikke leses opp i tillegg."""
    monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [110.0])}))

    html = klient.get("/").data.decode("utf-8")

    assert 'aria-hidden="true"' in html


def test_aksje_uten_data_navngis_i_fotnoten(klient, monkeypatch):
    """Brukeren skal faa vite at oversikten er ufullstendig, ikke bare se faerre rader.
    Story 8.2a, b (U23): aksjen uten data har en rad med «uten data», ikke
    en fotnote. Navnet paa testen er det gamle, fordi dokumentene viser til
    testene ved navn."""
    monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [101.0])}))

    html = klient.get("/").data.decode("utf-8")

    assert "Uten data i denne kilden" not in html
    assert ["DNB Bank", "–", "–", "– ingen kurser ennå", "– Ukjent"] in _tabell(html).uten_data


def test_uleselig_symbol_navngis_i_fotnoten(klient, monkeypatch):
    """Et symbol med en rad oversettelsen ikke godtar, er manglende (1.4a).
    De andre vises som vanlig, og det manglende navngis, med lenke til en
    aksjeside som svarer 200 med en beskjed (gruppens svar 23.10 kl. 09:24,
    b; før uten lenke, fordi aksjesiden ga 404)."""
    ugyldig = [eodhd(r) for r in serie([100.0] * 61)]
    del ugyldig[30]["adjusted_close"]
    monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [101.0]), "DNB": ugyldig}))

    html = klient.get("/").data.decode("utf-8")

    assert "Equinor" in html
    # Story 8.2a, b (U23): en rad med «uten data», ikke en fotnote.
    assert "Uten data i denne kilden" not in html
    assert ["DNB Bank", "–", "–", "– ingen kurser ennå", "– Ukjent"] in _tabell(html).uten_data
    assert '<a href="/aksje/DNB">DNB Bank</a>' in html
    side = klient.get("/aksje/DNB")
    assert side.status_code == 200 and "ingen kursgraf og ingen sjekker for DNB Bank." in side.data.decode("utf-8")


@pytest.mark.parametrize("hentet", [None, "2026-09-21T15:40:00"], ids=["mangler", "uten-tidssone"])
def test_uleselig_hentet_gjoer_hele_oeyeblikksbildet_manglende(klient, monkeypatch, hentet):
    """SnapshotLeser (1.4a): kan hentet ikke leses, er hele oeyeblikksbildet
    manglende. Ingen rader vises, siden sier at kursdata mangler, og det
    staar ingen «data hentet». Detaljen gir 404."""
    monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [101.0])}, hentet=hentet))

    html = klient.get("/").data.decode("utf-8")

    assert 'href="/aksje/EQNR"' not in html
    assert TOM_TILSTAND in html
    assert "data hentet" not in html
    assert klient.get("/aksje/EQNR").status_code == 404


def test_datoen_skrives_som_dd_mm(klient, monkeypatch):
    """Datoen er en date i modellen, og malen skriver den som «31.10» (8.0c).
    Klokka i testene staar i 2026, saa aaret vises ikke."""
    monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [101.0])}))

    html = klient.get("/").data.decode("utf-8")

    # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
    assert re.search(rf"Oslo Børs · {UKEDAG} 31\.10 ·", html)


def test_data_hentet_leses_fra_oeyeblikksbildet(klient, monkeypatch):
    """Sidens tidsstempel er oeyeblikksbildets hentet, lest som sist_hentet
    og vist i norsk tid: 15.40 UTC er 17.40 i Oslo i september."""
    monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [101.0])}))

    html = klient.get("/").data.decode("utf-8")

    # Story 8.0d, PR 2: i stripa, som «Oppdatert» (svar 5).
    assert "Oppdatert mandag 21.09 kl. 17.40" in html
    assert 'class="hentet"' not in html


def _selskapscelle(html: str, symbol: str) -> str:
    start = html.index(f'href="/aksje/{symbol}"')
    return html[start : html.index("</td>", start)]


class TestTidsstempler:
    """Story 1.4c, FR-101: sidens tidsstempel er det eldste, og en rad som er
    eldre enn den nyeste, viser sitt eget under selskapsnavnet."""

    FERSK = datetime(2026, 9, 24, 18, 5, tzinfo=timezone.utc)
    GAMMEL = datetime(2026, 9, 22, 18, 5, tzinfo=timezone.utc)

    def test_siden_viser_det_eldste(self, klient, monkeypatch):
        monter_lager(monkeypatch, {"EQNR": self.FERSK, "DNB": self.GAMMEL})

        html = klient.get("/").data.decode("utf-8")

        assert "Oppdatert tirsdag 22.09 kl. 20.05" in html
        # BH8: det nyeste tidspunktet står ingen steder på siden.
        assert "24.09" not in _synlig(html)

    def test_den_eldste_raden_viser_sin_egen_tid_under_navnet(self, klient, monkeypatch):
        monter_lager(monkeypatch, {"EQNR": self.FERSK, "DNB": self.GAMMEL})

        html = klient.get("/").data.decode("utf-8")

        assert "hentet 22.09 kl. 20.05" in _selskapscelle(html, "DNB")
        assert "hentet" not in _selskapscelle(html, "EQNR")

    def test_alle_like_ferske_gir_ingen_egne(self, klient, monkeypatch):
        monter_lager(monkeypatch, {"EQNR": self.FERSK, "DNB": self.FERSK})

        html = klient.get("/").data.decode("utf-8")

        assert "Oppdatert torsdag 24.09 kl. 20.05" in html
        assert 'class="hentet"' not in html

    def test_fortsatt_fem_kolonner(self, klient, monkeypatch):
        """Radens tid staar i selskapscellen, ikke i en sjette kolonne."""
        monter_lager(monkeypatch, {"EQNR": self.FERSK, "DNB": self.GAMMEL})

        html = klient.get("/").data.decode("utf-8")
        hode = html[html.index("<thead>") : html.index("</thead>")]
        # Story 8.0e: to tbody, og overskriften for hver del er en egen rad.
        kropp = html[html.index("<tbody>") : html.rindex("</tbody>")]

        assert hode.count("</th>") == 5
        rader = re.findall(r'<tr(?! class="del)[^>]*>.*?</tr>', kropp, re.DOTALL)
        # Story 8.2a, b: og en rad uten data for hver av de andre aksjene i
        # migrasjonen, også med fem kolonner.
        assert len([rad for rad in rader if ">ingen kurser ennå<" not in rad]) == 2
        for rad in rader:
            assert rad.count("</td>") == 5

    def test_sommertid_over_midnatt(self, klient, monkeypatch):
        monter_lager(monkeypatch, {"EQNR": datetime(2026, 9, 24, 22, 30, tzinfo=timezone.utc)})

        html = klient.get("/").data.decode("utf-8")

        assert "Oppdatert fredag 25.09 kl. 00.30" in html

    def test_vintertid(self, klient, monkeypatch):
        """Demonstrasjonen er etter 25.10. Da er Oslo UTC+1, ikke +2."""
        monter_lager(monkeypatch, {"EQNR": datetime(2026, 11, 16, 22, 30, tzinfo=timezone.utc)})

        html = klient.get("/").data.decode("utf-8")

        assert "Oppdatert mandag 16.11 kl. 23.30" in html

    def test_detaljen_viser_symbolets_egen_tid(self, klient, monkeypatch):
        """Ikke sidens eldste: detaljen gjelder ett symbol."""
        monter_lager(monkeypatch, {"EQNR": self.FERSK, "DNB": self.GAMMEL})

        eqnr = klient.get("/aksje/EQNR").data.decode("utf-8")
        dnb = klient.get("/aksje/DNB").data.decode("utf-8")

        # Story 8.0d, PR 3: tidspunktet står bare i stripa (ECH8 i PR 2).
        assert "Oppdatert torsdag 24.09 kl. 20.05" in eqnr and "data hentet" not in eqnr
        assert "Oppdatert tirsdag 22.09 kl. 20.05" in dnb and "data hentet" not in dnb

    def test_detaljen_i_vintertid(self, klient, monkeypatch):
        monter_lager(monkeypatch, {"EQNR": datetime(2026, 11, 16, 22, 30, tzinfo=timezone.utc)})

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert "Oppdatert mandag 16.11 kl. 23.30" in html


def test_rutene_gjoer_ingen_nettverkskall(klient, monkeypatch, tmp_path):
    """Vakt mot at visningen en dag begynner aa hente selv og spiser kvoten.

    Het foer test_ruta_gjoer_ingen_nettverkskall. Den monterte hent_leser, saa
    lesingen ble aldri kjoert, og bare / ble proevd. Her monteres ingenting:
    basen i BASE_STI (tmp_path) har en serie, og begge rutene leser den
    gjennom den ekte hent_leser (story 2.2). requests.get byttes ut foer
    kallene, og sperren i conftest.py staar i tillegg.
    """
    import requests

    def eksploder(*_args, **_kwargs):
        raise AssertionError("Visningen skal aldri gjoere API-kall")

    monkeypatch.setattr(requests, "get", eksploder)
    fyll_basen({"EQNR": serie([100.0] * 60 + [101.0])})

    oversikt = klient.get("/")
    assert oversikt.status_code == 200
    assert 'href="/aksje/EQNR"' in oversikt.data.decode("utf-8"), "oversikten viser ikke dataene"

    detalj = klient.get("/aksje/EQNR")
    assert detalj.status_code == 200
    assert '<span class="verdi">101,00</span>' in detalj.data.decode("utf-8"), "detaljen viser ikke dataene"


class TestAksjedetalj:
    """Ruta /aksje/<symbol>. Egen kilde montert, aldri data/."""

    def test_ukjent_symbol_gir_404(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60)}))
        assert klient.get("/aksje/FINNESIKKE").status_code == 404

    def test_ticker_er_ikke_gyldig_i_ruta(self, klient, monkeypatch):
        """Ruta bruker vaart symbol, ikke EODHDs ticker."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60)}))
        assert klient.get("/aksje/EQNR.OL").status_code == 404

    def test_kjent_symbol_uten_data_gir_404(self, klient, monkeypatch):
        """Basen har ikke en eneste kurs, som før første henting, og ingen
        side lenker til aksjen. Har basen andre kurser, svarer siden 200 med
        en beskjed (gruppens svar 23.10 kl. 09:24, b; gjennomgangen 23.10,
        VG1)."""
        monter(monkeypatch, snapshot({}))
        assert klient.get("/aksje/EQNR").status_code == 404

    def test_uten_kilde_gir_404(self, klient, monkeypatch):
        monter(monkeypatch, None)
        assert klient.get("/aksje/EQNR").status_code == 404

    def test_viser_de_tre_sjekkene_ved_navn(self, klient, monkeypatch):
        """FR-706: alle tre skal staa der, ogsaa de som ga 0."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        for navn in ("Trend", "Bevegelse", "Interesse"):
            assert navn in html

    def test_viser_maalingen_bak_hvert_fortegn(self, klient, monkeypatch):
        """Det som gjoer signalet etterproevbart: ikke bare +1, men mot hva."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert "mot 50-dagers snitt" in html
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        assert "mot vanlig sving på" in html
        assert "ganger det vanlige" in html

    def test_tegner_baade_kurs_og_ma50(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0 + i for i in range(80)])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert "kurslinje" in html
        assert "ma50linje" in html
        assert "<polyline" in html

    def test_kort_serie_viser_kurs_men_sier_at_signalet_mangler(self, klient, monkeypatch):
        """Kursen vises, og siden sier at signalet mangler. Sluttkursen er
        valgt saa den bare kan staa ett sted paa siden: i noekkeltallet."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0, 101.0, 123.45])}))

        svar = klient.get("/aksje/EQNR")
        html = svar.data.decode("utf-8")

        assert svar.status_code == 200
        # Story 8.20a (del C): lappen ved musepekeren i grafen har kursen for
        # hver dag, ogsaa den siste, saa grafen telles ikke med.
        html = re.sub(r'<g class="musefelt".*?</svg>', "</svg>", html, flags=re.S)
        assert html.count("123,45") == 1, "sluttkursen skal staa noeyaktig ett sted"
        assert '<span class="verdi">123,45</span>' in html, "sluttkursen vises ikke"
        assert "kunne ikke regnes" in html, "siden sier ikke at signalet mangler"

    def test_sier_hva_som_mangler_i_skjermbildet(self, klient, monkeypatch):
        """Meldinger og KI er ikke med enda. Det skal staa, ikke bare utebli."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert "Børsmeldinger" in html
        assert "ikke med" in html

    def test_oversikten_lenker_til_detaljen(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))

        html = klient.get("/").data.decode("utf-8")

        assert 'href="/aksje/EQNR"' in html

    def test_detaljen_skriver_datoene_som_dd_mm(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0 + i for i in range(80)])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        # Story 8.0d, PR 3 (svar 18): «Oslo Børs · dato» under h1.
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.search(rf"Oslo Børs · {UKEDAG} 19\.11", html)
        assert "01.09 til 19.11" in html

    def test_uleselig_symbol_gir_404(self, klient, monkeypatch):
        """Den eneste aksjen har en rad som ikke kan leses, så basen får
        ingen kurser, og siden gir 404 som før første henting. Med andre
        kurser i basen svarer den 200 med en beskjed (gruppens svar 23.10
        kl. 09:24, b; test_uleselig_symbol_navngis_i_fotnoten; gjennomgangen
        23.10, VG1)."""
        ugyldig = [eodhd(r) for r in serie([100.0] * 61)]
        ugyldig[10]["date"] = "2026-9-11"
        monter(monkeypatch, snapshot({"EQNR": ugyldig}))

        assert klient.get("/aksje/EQNR").status_code == 404

    def test_detaljen_lenker_tilbake(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert 'href="/"' in html


class TestHentLeser:
    """hent_leser uten montering: Kursleseren er SqliteKurslager paa
    forespoerselens tilkobling (story 2.2). BASE_STI peker mot tmp_path."""

    @staticmethod
    def _i_en_forespoersel():
        with app_modul.app.test_request_context("/"):
            app_modul.app.preprocess_request()
            try:
                leser = app_modul.hent_leser()
                serie_lengde = len(leser.serie("EQNR")) if leser is not None else None
                return leser, serie_lengde
            finally:
                app_modul.app.do_teardown_appcontext()

    def test_gir_kursleser_fra_basen_med_en_serie(self):
        fyll_basen({"EQNR": serie([100.0])})

        leser, lengde = self._i_en_forespoersel()

        assert isinstance(leser, SqliteKurslager)
        assert isinstance(leser, Kursleser)
        assert lengde == 1

    def test_gir_none_fra_en_tom_base(self):
        assert self._i_en_forespoersel() == (None, None)


class TestBasenIWebserveren:
    """Story 2.2: webserveren leser kursene fra basen, migrerer en gang per
    prosess og base, og aapner en tilkobling per forespoersel."""

    def test_sidene_leser_basen_ikke_oeyeblikksbildet(self, klient, monkeypatch, tmp_path):
        """K5. Ville feilet hvis sidene fortsatt leste data/raa/ (M5)."""
        fyll_basen({"EQNR": serie([100.0] * 60 + [101.0])})
        (tmp_path / "kurser-raa-2026-09-21.json").write_text(
            json.dumps({"hentet": HENTET, "serier": {"EQNR": [eodhd(r) for r in serie([200.0] * 60 + [202.0])]}}),
            encoding="utf-8",
        )
        monkeypatch.setattr(lagring_fil, "RAA_KATALOG", tmp_path)

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert '<span class="verdi">101,00</span>' in html
        assert "202,00" not in html

    def test_tom_base_gir_tom_tilstand_med_kommandoen(self, klient):
        """K2 og K8. Basen finnes, men har ingen serie. Ville feilet med en
        feilside (M6) eller den gamle meldingen om data/ (M8)."""
        aapne_base(lagring_sqlite.BASE_STI).close()

        svar = klient.get("/")

        html = svar.data.decode("utf-8")
        assert svar.status_code == 200
        assert TOM_TILSTAND in html
        assert f"<code>{app_modul.HENTEKOMMANDO}</code>" in html
        assert "data/</code>" not in html
        assert "Ingen kursdata" not in html

    def test_basefil_som_mangler_lages_av_foerste_forespoersel(self, klient):
        """Matrisen: foerste forespoersel migrerer og lager en tom base, som
        hentingen gjoer. Siden viser tom tilstand, ikke en feil."""
        assert not lagring_sqlite.BASE_STI.exists()

        svar = klient.get("/")

        assert svar.status_code == 200
        assert TOM_TILSTAND in svar.data.decode("utf-8")
        assert lagring_sqlite.BASE_STI.is_file()

    def test_kommandoen_paa_den_tomme_siden_staar_i_readme(self):
        """Story 3.3: den tomme siden og README viser samme kommando, fra
        konstanten. Ville feilet hvis malen hadde sin egen kommando (M12).
        Story 3.5i: kommandoene staar i docs/installasjon.md."""
        readme = installasjonen()
        mal = (Path(app_modul.__file__).parent / "templates" / "index.html").read_text(encoding="utf-8")

        assert app_modul.HENTEKOMMANDO in readme
        assert app_modul.HENTEKOMMANDO_DOCKER in readme
        assert "{{ hentekommando }}" in mal
        assert "fetch_prices" not in mal and "docker compose" not in mal

    def test_den_tomme_siden_i_docker_viser_docker_kommandoen(self, klient, monkeypatch):
        """Story 3.3, svar 1: med OSE_I_DOCKER=1, som Dockerfile setter, viser
        den tomme siden kommandoen for Docker. Ville feilet hvis appen saa bort
        fra variabelen og viste uv-kommandoen i containeren."""
        monkeypatch.setenv(app_modul.I_DOCKER, "1")
        aapne_base(lagring_sqlite.BASE_STI).close()

        html = klient.get("/").data.decode("utf-8")

        assert f"<code>{app_modul.HENTEKOMMANDO_DOCKER}</code>" in html
        assert app_modul.HENTEKOMMANDO not in html

    def test_bare_verdien_1_gir_docker_kommandoen(self, monkeypatch):
        """Ville feilet hvis enhver verdi, ogsaa tom eller 0, ga Docker-kommandoen."""
        for verdi, forventet in (
            ("1", app_modul.HENTEKOMMANDO_DOCKER),
            ("0", app_modul.HENTEKOMMANDO),
            ("", app_modul.HENTEKOMMANDO),
        ):
            monkeypatch.setenv(app_modul.I_DOCKER, verdi)
            assert app_modul.hentekommando() == forventet, verdi
        monkeypatch.delenv(app_modul.I_DOCKER)
        assert app_modul.hentekommando() == app_modul.HENTEKOMMANDO

    def test_migrer_kjoeres_en_gang_for_to_forespoersler(self, klient, monkeypatch):
        """K6. Ville feilet hvis migrer() ble kjoert ved hver forespoersel,
        fordi den alltid tar skrivelaas (M2)."""
        kall = []
        ekte = lagring_sqlite.migrer

        def spion(tilkobling, katalog):
            kall.append(katalog)
            return ekte(tilkobling, katalog)

        monkeypatch.setattr(lagring_sqlite, "migrer", spion)
        fyll_basen({"EQNR": serie([100.0] * 60 + [101.0])})
        kall.clear()

        assert klient.get("/").status_code == 200
        assert klient.get("/aksje/EQNR").status_code == 200

        assert len(kall) == 1

    def test_tilkoblingen_lukkes_etter_forespoerselen(self, klient, monkeypatch):
        """K7. Ville feilet hvis tilkoblingen ble staaende aapen (M3)."""
        aapnet = []
        ekte = app_modul.aapne_base

        def spion(sti, **navngitt):
            tilkobling = ekte(sti, **navngitt)
            if navngitt.get("kjoer_migrasjoner") is False:
                aapnet.append(tilkobling)
            return tilkobling

        monkeypatch.setattr(app_modul, "aapne_base", spion)
        fyll_basen({"EQNR": serie([100.0] * 60 + [101.0])})

        assert klient.get("/").status_code == 200
        assert klient.get("/aksje/EQNR").status_code == 200

        assert len(aapnet) == 2
        for tilkobling in aapnet:
            with pytest.raises(Exception, match="closed"):
                tilkobling.execute("SELECT 1")

    def test_en_forespoersel_i_en_annen_traad_faar_egen_tilkobling(self, klient):
        """K7 og forutsetningen i storyen: sqlite3 kan ikke dele en
        tilkobling mellom traader. Ville feilet hvis tilkoblingen laa paa
        modulnivaa (M4)."""
        import threading

        fyll_basen({"EQNR": serie([100.0] * 60 + [101.0])})
        assert klient.get("/").status_code == 200
        svar = []
        traad = threading.Thread(target=lambda: svar.append(klient.get("/aksje/EQNR").status_code))
        traad.start()
        traad.join()

        assert svar == [200]

    def test_basen_nyere_enn_koden_gir_503_med_grunnen(self, klient, tmp_path):
        """Matrisen: migreringen feiler. Siden svarer 503 med en beskjed, ikke
        en traceback. Ville feilet hvis feilen ble 500 (M10)."""
        import sqlite3

        katalog = tmp_path / "nyere"
        katalog.mkdir()
        for migrasjon in lagring_sqlite.MIGRASJONSKATALOG.glob("*.sql"):
            (katalog / migrasjon.name).write_bytes(migrasjon.read_bytes())
        neste = lagring_sqlite.siste_versjon(lagring_sqlite.MIGRASJONSKATALOG) + 1
        (katalog / f"{neste:04d}_ny.sql").write_text("CREATE TABLE ny (x INTEGER);", encoding="utf-8")
        lagring_sqlite.BASE_STI.parent.mkdir(parents=True, exist_ok=True)
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        lagring_sqlite.migrer(tilkobling, katalog)
        tilkobling.close()

        for rute in ("/", "/aksje/EQNR"):
            svar = klient.get(rute)
            html = svar.data.decode("utf-8")
            assert svar.status_code == 503, rute
            assert "kan ikke åpnes" in html
            assert "MigrasjonsFeil" in html
            assert "Traceback" not in html

    @staticmethod
    def _migrer_forbi_koden(tmp_path):
        """Basen i BASE_STI migreres med en migrasjon koden ikke har."""
        import sqlite3

        katalog = tmp_path / "nyere"
        katalog.mkdir(exist_ok=True)
        for migrasjon in lagring_sqlite.MIGRASJONSKATALOG.glob("*.sql"):
            (katalog / migrasjon.name).write_bytes(migrasjon.read_bytes())
        neste = lagring_sqlite.siste_versjon(lagring_sqlite.MIGRASJONSKATALOG) + 1
        (katalog / f"{neste:04d}_ny.sql").write_text("CREATE TABLE ny (x INTEGER);", encoding="utf-8")
        lagring_sqlite.BASE_STI.parent.mkdir(parents=True, exist_ok=True)
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        lagring_sqlite.migrer(tilkobling, katalog)
        tilkobling.close()

    def test_basen_migrert_forbi_koden_etter_oppstart_gir_503(self, klient, tmp_path):
        """Gjennomgangen (BH, ECH, VG): en nyere henting migrerer basen etter
        at webserveren har migrert den. Feilen kommer i hent_leser, og siden
        svarer 503, ikke 500. Ville feilet hvis rutene kalte hent_leser uten
        aa fange feilen (M13)."""
        fyll_basen({"EQNR": serie([100.0] * 60 + [101.0])})
        assert klient.get("/").status_code == 200
        self._migrer_forbi_koden(tmp_path)

        for rute in ("/", "/aksje/EQNR"):
            svar = klient.get(rute)
            html = svar.data.decode("utf-8")
            assert svar.status_code == 503, rute
            assert "RuntimeError" in html

    def test_feil_ved_aapning_per_forespoersel_gir_503(self, klient, monkeypatch):
        """VG: migreringen gaar, men aapningen per forespoersel feiler."""
        import sqlite3

        ekte = app_modul.aapne_base

        def laast(sti, **navngitt):
            if navngitt.get("kjoer_migrasjoner") is False:
                raise sqlite3.OperationalError("database is locked")
            return ekte(sti, **navngitt)

        monkeypatch.setattr(app_modul, "aapne_base", laast)

        for rute in ("/", "/aksje/EQNR"):
            svar = klient.get(rute)
            assert svar.status_code == 503, rute
            assert "OperationalError" in svar.data.decode("utf-8")

    def test_slettet_base_lages_paa_nytt(self, klient):
        """BH og ECH: basefila slettes mens webserveren kjoerer. Neste
        forespoersel migrerer paa nytt og viser tom tilstand, i stedet for 503
        til omstart. Ville feilet uten den nye migreringen (M14)."""
        assert klient.get("/").status_code == 200
        lagring_sqlite.BASE_STI.unlink()

        svar = klient.get("/")

        assert svar.status_code == 200
        assert TOM_TILSTAND in svar.data.decode("utf-8")
        assert lagring_sqlite.BASE_STI.is_file()

    def test_mislykket_migrering_proeves_igjen(self, klient, tmp_path):
        """BH: en migrering som feiler, merkes ikke, saa neste forespoersel
        proever igjen. Ville feilet hvis stien ble merket foer migreringen
        (M15)."""
        self._migrer_forbi_koden(tmp_path)
        assert klient.get("/").status_code == 503
        lagring_sqlite.BASE_STI.unlink()

        svar = klient.get("/")

        assert svar.status_code == 200
        assert TOM_TILSTAND in svar.data.decode("utf-8")

    def test_feilsiden_viser_ingen_stier(self, klient, tmp_path):
        """BH og ECH: 503-siden viser feiltypen og filnavnet, ikke stier paa
        maskinen, og ingen paastand om kvoten. Ville feilet med hele
        feilteksten (M16)."""
        self._migrer_forbi_koden(tmp_path)

        html = klient.get("/").data.decode("utf-8")

        assert "MigrasjonsFeil" in html
        assert str(tmp_path) not in html
        assert str(lagring_sqlite.MIGRASJONSKATALOG) not in html
        assert "kvote" not in html

    def test_feil_mens_sidene_leser_gir_503(self, klient, monkeypatch):
        """Raadet 03.10: en sqlite3-feil etter at leseren er laget, her en
        laast base i SqliteKurslager.serie, gir 503 med feiltypen paa begge
        rutene. Ville feilet uten haandteringen av sqlite3.Error (M18)."""
        import sqlite3

        fyll_basen({"EQNR": serie([100.0] * 60 + [101.0])})

        def laast(self, symbol):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(SqliteKurslager, "serie", laast)
        # Story 2.2b: oversikten leser gjennom Oversiktsleser.
        monkeypatch.setattr(lagring_sqlite.SqliteOversiktsleser, "oversikt", lambda self, dag=None: laast(self, None))
        # Gjennomgangen av 2.2b: ogsaa oppslaget i aksjedetaljen (post).
        monkeypatch.setattr(lagring_sqlite.SqliteOversiktsleser, "post", laast)

        for rute in ("/", "/aksje/EQNR"):
            svar = klient.get(rute)
            html = svar.data.decode("utf-8")
            assert svar.status_code == 503, rute
            assert "kan ikke åpnes eller leses" in html
            assert "OperationalError" in html
            assert "database is locked" not in html

    def test_migrering_som_feiler_en_gang_proeves_igjen_uten_ny_fil(self, klient, monkeypatch):
        """Raadet 03.10: migrer() feiler en gang, og fila slettes ikke. Foerste
        forespoersel gir 503, neste gir 200, og migrer() er kalt to ganger.
        Ville feilet hvis stien ble merket foer migreringen (M15)."""
        from migrering import MigrasjonsFeil

        kall = []
        ekte = lagring_sqlite.migrer

        def spion(tilkobling, katalog):
            kall.append(katalog)
            if len(kall) == 1:
                raise MigrasjonsFeil("feiler en gang i testen")
            return ekte(tilkobling, katalog)

        monkeypatch.setattr(lagring_sqlite, "migrer", spion)

        assert klient.get("/").status_code == 503
        svar = klient.get("/")

        assert svar.status_code == 200
        assert TOM_TILSTAND in svar.data.decode("utf-8")
        assert len(kall) == 2

    def test_andre_ruter_roerer_ikke_basen(self, klient, monkeypatch):
        """BH: en 404 aapner ikke basen og lager ingen fil. Ville feilet hvis
        kroken gjaldt alle forespoersler (M17)."""
        kall = []
        monkeypatch.setattr(app_modul, "aapne_base", lambda *a, **k: kall.append(a))

        assert klient.get("/finnes-ikke").status_code == 404

        assert kall == []
        assert not lagring_sqlite.BASE_STI.exists()

    def test_oppstart_med_tom_base_gjoer_ingen_nettkall(self, klient, monkeypatch):
        """K1 og FR-401: foerste forespoersel, som migrerer, og sidene gjoer
        null nettkall, ogsaa med tom base. Ville feilet hvis oppstarten hentet
        (M1)."""
        import requests

        def eksploder(*_args, **_kwargs):
            raise AssertionError("Webserveren skal aldri gjoere nettkall")

        monkeypatch.setattr(requests, "get", eksploder)
        monkeypatch.setattr(requests, "request", eksploder)

        assert klient.get("/").status_code == 200
        assert klient.get("/aksje/EQNR").status_code == 404

    def test_import_av_app_roerer_ikke_basen(self):
        """Tillegget 18:05: ingen import av app kjoerer migrasjoner. En
        reload med en spion paa aapne_base gir null kall, og ingen fil."""
        import importlib

        kall = []
        try:
            with pytest.MonkeyPatch.context() as mp:
                mp.setattr(lagring_sqlite, "aapne_base", lambda *a, **k: kall.append(a))
                importlib.reload(app_modul)
                assert kall == []
                assert not lagring_sqlite.BASE_STI.exists()
        finally:
            importlib.reload(app_modul)


# --- Story 8.0: de rene feilene i de to skjermbildene -------------------------

NB = "\u00a0"


class _Tabell(HTMLParser):
    """Cellene i tbody, rad for rad, som tekst. Leser ikke stil eller farge.

    Story 8.0e: en rad med class="del" er overskriften for en del av
    tabellen, eller setningene fra 8.0c. Den staar i deler og ikke i rader,
    og del_av sier hvilken del hver rad i rader staar under ("" uten).

    Story 8.0d, PR 2: linja under navnet (ticker og bransje), antallet og
    grensen i baandene og «NOK» under kolonnenavnet staar i ekstra, med
    klassen som noekkel, og ikke i cellen. Cellen er det den var foer.

    Story 8.3: stjernen foran navnet (skjemaet med klassen stjerne) staar
    ogsaa i ekstra, saa cellen fortsatt er navnet.

    Story 8.2a, b (U23): hver aksje i lista har en rad, ogsaa de i
    migrasjonen som testen ikke gir kurser. Radene «uten data» staar i
    uten_data og ikke i rader, saa testene gjelder radene med kurs, som foer.
    Raden uten data proeves i TestStory82aRadUtenData og test_demoproeven.py.

    Story 9.18 (HE3): styrken og retningen under navnet, som bare vises paa
    smal skjerm, staar ogsaa i ekstra, saa cellen fortsatt er navnet."""

    EKSTRA = ("linje", "antall", "bak", "under", "stjerne", "smal-signal")

    def __init__(self):
        super().__init__()
        self.hode: list[str] = []
        self.rader: list[list[str]] = []
        self.deler: list[str] = []
        self.del_av: list[str] = []
        self.uten_data: list[list[str]] = []
        self.ekstra: dict[str, list[str]] = {k: [] for k in self.EKSTRA}
        self._i_kropp = False
        self._i_del = False
        self._celle: list[str] | None = None
        self._ekstra: tuple[str, int, list[str]] | None = None

    def handle_starttag(self, tag, attrs):
        # Story 8.3: <input> har ingen sluttag, saa den teller ikke i dybden.
        if self._ekstra and tag == "input":
            return
        if self._ekstra:
            navn, dybde, tekst = self._ekstra
            self._ekstra = (navn, dybde + 1, tekst)
            return
        klasser = (dict(attrs).get("class") or "").split()
        ekstra = next((k for k in self.EKSTRA if k in klasser), None)
        if ekstra and self._celle is not None:
            self._ekstra = (ekstra, 1, [])
            return
        if tag == "tbody":
            self._i_kropp = True
        elif tag == "tr" and self._i_kropp:
            self._i_del = "del" in (dict(attrs).get("class") or "").split()
            if not self._i_del:
                self.rader.append([])
                self.del_av.append(self.deler[-1] if self.deler else "")
        elif tag in ("td", "th"):
            self._celle = []

    def handle_endtag(self, tag):
        if self._ekstra:
            navn, dybde, tekst = self._ekstra
            if dybde > 1:
                self._ekstra = (navn, dybde - 1, tekst)
            else:
                self.ekstra[navn].append(re.sub(r"[ \t\r\n]+", " ", "".join(tekst)).strip())
                self._ekstra = None
            return
        if tag == "tbody":
            self._i_kropp = False
        elif (
            tag == "tr"
            and self._i_kropp
            and not self._i_del
            and self.rader
            and self.rader[-1][3:4] == ["– ingen kurser ennå"]
        ):
            self.uten_data.append(self.rader.pop())
            self.del_av.pop()
        elif tag in ("td", "th") and self._celle is not None:
            # Bare vanlige blanktegn slaas sammen. str.split() ville ogsaa
            # tatt det harde mellomrommet, som testene ser etter.
            tekst = re.sub(r"[ \t\r\n]+", " ", "".join(self._celle)).strip()
            if self._i_kropp and self._i_del:
                self.deler.append(tekst)
            elif tag == "th":
                self.hode.append(tekst)
            elif self.rader:
                self.rader[-1].append(tekst)
            self._celle = None

    def handle_data(self, data):
        if self._ekstra:
            self._ekstra[2].append(data)
        elif self._celle is not None:
            self._celle.append(data)


def _tabell(html: str) -> _Tabell:
    tabell = _Tabell()
    tabell.feed(html)
    return tabell


STATIC = Path(__file__).resolve().parent.parent / "src" / "static"
# Story 2.7a: lenken til stilarket i _ramme.html, med avtrykket av fila.
STILLENKE = re.compile(r'<link rel="stylesheet" href="/static/([a-z]+\.css)\?v=([0-9a-f]{16})">')
# Story 8.0f: det ene skriptet paa sidene, hjelpen ved «?», fra appen selv.
HJELPESKRIPT = re.compile(r'<script src="/static/hjelp\.js\?v=[0-9a-f]{16}" defer></script>')


def _uten_hjelpeskriptet(html: str) -> str:
    """Siden uten lenken til hjelpeskriptet. Story 8.0f: lenken staar én
    gang, og alt annet skal fortsatt vaere uten skript."""
    assert len(HJELPESKRIPT.findall(html)) == 1
    return HJELPESKRIPT.sub("", html)


def _uten_andre_sider(css: str, side: str) -> str:
    """Stilarket uten reglene som er avgrenset til en annen side, ogsaa inne i
    @media. Kommentarene staar, og resten er uendret."""
    ut, i = [], 0
    while i < len(css):
        if css.startswith("/*", i):
            j = css.index("*/", i) + 2
            ut.append(css[i:j])
            i = j
            continue
        if css[i].isspace():
            ut.append(css[i])
            i += 1
            continue
        j = css.index("{", i)
        velger = css[i:j]
        if velger.startswith("@"):
            dybde, k = 1, j + 1
            while dybde:
                dybde += {"{": 1, "}": -1}.get(css[k], 0)
                k += 1
            if velger.startswith("@media"):
                ut.append(velger + "{" + _uten_andre_sider(css[j + 1 : k - 1], side) + "}")
            else:
                ut.append(css[i:k])
            i = k
            continue
        k = css.index("}", j) + 1
        andre = set(re.findall(r":where\(\.(side-[a-z]+)\)", velger)) - {side}
        if not andre:
            ut.append(css[i:k])
        i = k
    return "".join(ut)


def _stil(html: str) -> str:
    """Stilen som gjelder siden. Story 2.7a: den staar i stilarket siden
    lenker til, ikke i <style>. Reglene som er avgrenset til en annen side
    (klassen paa <body>), er tatt bort, og avgrensningen til siden selv
    er tatt av velgerne, saa testene stiller de samme kravene til hver side
    som da stilen sto i siden."""
    treff = STILLENKE.search(html)
    assert treff, "siden lenker ikke til stilarket"
    side = re.search(r'<body class="(side-[a-z]+)">', html)
    assert side, "<body> har ikke klassen til siden"
    css = _uten_andre_sider((STATIC / treff.group(1)).read_text(encoding="utf-8"), side.group(1))
    # Velgerne står som de sto i siden, uten avgrensningen.
    return css.replace(f":where(.{side.group(1)}) ", "")


def _regel(stil: str, velger: str) -> str:
    treff = re.search(re.escape(velger) + r"\s*\{([^}]*)\}", stil)
    assert treff, f"ingen regel for {velger}"
    return treff.group(1)


class TestStory80:
    def test_tallene_i_oversikten_er_norske(self, klient, monkeypatch):
        """Regel 21: komma, hardt mellomrom, og aldri «-0,00»."""
        monter(monkeypatch, snapshot({"EQNR": serie([1234.5] * 60 + [1234.49])}))

        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        selskap, kurs, endring, *_ = tabell.rader[0]

        assert kurs == f"1{NB}234,49"
        assert endring == f"0,00{NB}%", "en endring som rundes til null, har ikke fortegn"

    def test_ingen_tallcelle_har_punktum(self, klient, monkeypatch):
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0]),
                    "DNB": serie([200.0] * 60 + [197.5]),
                }
            ),
        )

        tabell = _tabell(klient.get("/").data.decode("utf-8"))

        assert len(tabell.rader) == 2
        for rad in tabell.rader:
            for celle in rad[1:4]:
                assert "." not in celle, celle
                assert "-0,00" not in celle, celle

    def test_aksjen_som_skiller_seg_ut_er_merket_med_tekst(self, klient, monkeypatch):
        """Ville feilet hvis en rad med styrke 2 og en med styrke 1 saa like ut
        for en som ikke ser farger. Testen leser bare teksten i cellene."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0]),  # styrke 2
                    "DNB": serie([100.0] * 60 + [101.0]),  # styrke 1
                }
            ),
        )

        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        styrke = {rad[0]: rad[3] for rad in tabell.rader}

        # Story 8.20a (del J): det skjulte merket sier «skilte seg ut», som
        # overskriften i tabellen.
        assert styrke["Equinor"] == "2 av 3 T +1 B +1 I 0 skilte seg ut"
        assert styrke["DNB Bank"] == "1 av 3 T 0 B +1 I 0"

    def test_fortsatt_noeyaktig_fem_kolonner(self, klient, monkeypatch):
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0]),
                    "DNB": serie([100.0] * 60 + [101.0]),
                }
            ),
        )

        tabell = _tabell(klient.get("/").data.decode("utf-8"))

        assert len(tabell.hode) == 5
        assert all(len(rad) == 5 for rad in tabell.rader)

    def test_selskapsnavnet_ser_ut_som_en_lenke_og_fokus_synes(self, klient, monkeypatch):
        """Leser stilen i malen, ikke hvordan nettleseren tegner den."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))
        stil = _stil(klient.get("/").data.decode("utf-8"))

        assert "text-decoration: none" not in _regel(stil, "td.selskap a")
        assert "underline" in _regel(stil, "td.selskap a")
        assert "outline" in _regel(stil, "td.selskap a:focus-visible")

    def test_veien_tilbake_er_like_tydelig(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))
        stil = _stil(klient.get("/aksje/EQNR").data.decode("utf-8"))

        assert "text-decoration: none" not in _regel(stil, "a.tilbake")
        assert "underline" in _regel(stil, "a.tilbake")
        assert "outline" in _regel(stil, "a.tilbake:focus-visible")

    def test_datoen_er_tabellens_siste_dag_ikke_den_foerste_raden(self, klient, monkeypatch):
        """Story 8.34 (gruppens svar 07.12 kl. 08:45, GT2), før
        test_datoen_er_den_eldste_ikke_den_foerste_raden (story 8.0): datoen
        i linja over tabellen er tabellens siste dag, den tallene gjelder, og
        avhenger ikke av sorteringen. EQNR sorteres først (styrke 2) og har
        den eldre datoen, så linja sier ikke datoen til den første raden.
        Ville feilet hvis linja sa den eldste dagen, 30.10, som før."""
        # serie() starter 2026-09-01. DNB har 61 rader og slutter 31.10,
        # EQNR har 60 og slutter 30.10.
        tid = datetime(2026, 9, 24, 18, 5, tzinfo=timezone.utc)
        skriv_serie("EQNR", serie([100.0] * 59 + [104.0]), tid)
        skriv_serie("DNB", serie([100.0] * 60 + [101.0]), tid)

        html = klient.get("/").data.decode("utf-8")

        # Raden som henger etter, viser datoen sin under navnet.
        assert [rad[0] for rad in _tabell(html).rader][0] == "Equinor siste kurs fredag 30.10"
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.search(rf"Oslo Børs · {UKEDAG} 31\.10 ·", html) and "30.10 ·" not in html

    def test_fotnoten_sier_det_som_stemmer(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert "under avklaring" not in html
        assert "kurs og volum" in html

    def test_tallene_i_detaljen_er_norske(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([1234.5] * 60 + [1250.0])}))

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert f'<span class="verdi">1{NB}250,00</span>' in html
        regnestykker = re.findall(r'<p class="regnestykke">([^<]*)</p>', html)
        assert len(regnestykker) == 3
        for sjekk in regnestykker:
            assert "." not in sjekk, sjekk

        aksen = [t.strip() for t in re.findall(r'<text class="rutetekst"[^>]*>([^<]*)</text>', html)]
        assert aksen, "grafen har ingen tall paa aksen"
        for etikett in aksen:
            assert not re.search(r"\d{4}", etikett), etikett
            assert NB in etikett, etikett

    def test_endring_som_vises_som_null_har_ingen_farge(self, klient, monkeypatch):
        """+0,003 % vises som 0,00 %, og da skal cellen ikke vaere groenn."""
        monter(monkeypatch, snapshot({"EQNR": serie([1000.0] * 60 + [1000.03])}))

        html = klient.get("/").data.decode("utf-8")

        assert f"0,00{NB}%" in html
        assert 'class="tall opp"' not in html
        assert 'class="tall ned"' not in html

    def test_rad_uten_signal_er_ikke_merket(self, klient, monkeypatch):
        """Den andre veien av FR-705: uten signal staar ikke merket."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0]),  # styrke 2
                    "DNB": serie([100.0, 101.0, 102.0]),  # for kort, uten signal
                }
            ),
        )

        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        # Story 8.17b (gruppens svar 03.11 kl. 14:28): DNB har en eldre dag
        # enn siden og viser datoen sin under navnet.
        styrke = {rad[0].split(" siste kurs ")[0]: rad[3] for rad in tabell.rader}

        assert "skilte seg ut" in styrke["Equinor"]
        assert "skilte seg ut" not in styrke["DNB Bank"]

    def test_manglende_signal_forklares_med_aa(self, klient, monkeypatch):
        """NFR-05: grunnen vises i begge skjermbildene."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0, 101.0, 102.0])}))

        assert "for å regne signal" in klient.get("/aksje/EQNR").data.decode("utf-8")
        # Story 2.2b: oversikten viser grunnen fra raden i vurdering.
        # Story 8.2a, d: med tallene, fordi serien er for kort.
        assert "for kort historikk: 3 av 51 dager" in klient.get("/").data.decode("utf-8")


def _rader_per_selskap(html: str) -> dict[str, list[str]]:
    """Radene i oversikten, med selskapsnavnet (uten egen tid) som noekkel."""
    return {rad[0].split(" hentet ")[0]: rad for rad in _tabell(html).rader}


class TestVurderingenPaaOversikten:
    """Story 2.2b: oversikten viser raden i vurdering for datoen til nyeste
    kurs, gjennom tilstand(), og regner aldri signalet (FR-408, FR-409)."""

    def test_vurderingen_kommer_fra_raden_ikke_fra_kursene(self, klient):
        """En flat serie ville gitt styrke 0. Raden sier 3, og siden viser 3."""
        rader = serie([100.0] * 60 + [100.0])
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
        skriv_vurdering(
            "EQNR",
            rader[-1].dato,
            Vurdering(
                styrke=3,
                retning="Negativ",
                trend=-1,
                bevegelse=-1,
                interesse=-1,
                slutt=100.0,
                justert_slutt=100.0,
                trend_avvik=-0.05,
                dagens_endring=-0.04,
                standardavvik=0.01,
                volumforhold=0.2,
            ),
        )

        rad = _rader_per_selskap(klient.get("/").data.decode("utf-8"))["Equinor"]

        assert rad[3].startswith("3")
        assert "Negativ" in rad[4]

    def test_ikke_vurdert_med_fotnoten(self, klient, monkeypatch):
        """Kurser uten rad i vurdering, som etter --les-inn. Ville feilet hvis
        siden regnet signalet naar raden mangler (M1)."""
        # 60 rader slutter fredag 30.10, en boersdag.
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 59 + [110.0])}), vurdert=False)

        html = klient.get("/").data.decode("utf-8")
        rad = _rader_per_selskap(html)["Equinor"]

        assert rad[3] == "– ikke vurdert"
        assert "Ukjent" in rad[4]
        # Story 3.4d (gruppens svar 22.10 kl. 23:19): hele den ekte teksten.
        # Ville feilet med demoteksten i den ekte versjonen (M2), og med
        # teksten fra kl. 20:11, uten kvelder uten henting.
        assert fotnoten(html) == EKTE_FOTNOTE

    def test_ingen_fotnote_naar_alle_er_vurdert(self, klient, monkeypatch):
        """Story 3.4d: testen så etter teksten fra før 3.4d, som aldri står
        lenger. Ville feilet hvis fotnoten sto uten en rad «ikke vurdert»."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [110.0])}))
        svar = klient.get("/")
        # Gjennomgangen 23.10 (BH3): siden med tabellen, ikke en feilside.
        assert svar.status_code == 200
        html = svar.data.decode("utf-8")
        assert "Equinor" in _rader_per_selskap(html)
        assert "«Ikke vurdert»" not in html

    @pytest.mark.parametrize(
        "grunn,tekst",
        [
            (Grunn.SYMBOL_FEILET, "hentingen feilet"),
            (Grunn.KURS_IKKE_FRA_DAGEN, "ingen kurs fra dagen"),
            (Grunn.SIGNAL_IKKE_REGNET, "signalet kunne ikke regnes"),
        ],
    )
    def test_grunnen_staar_synlig_under_streken(self, klient, grunn, tekst):
        """Beslutning 3: synlig liten tekst under «–», ikke i title. Ville
        feilet hvis en rad med grunn ble vist som styrke 0 (M5)."""
        rader = serie([100.0] * 60 + [101.0])
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
        skriv_vurdering("EQNR", rader[-1].dato, grunn)

        rad = _rader_per_selskap(klient.get("/").data.decode("utf-8"))["Equinor"]

        assert rad[3] == f"– {tekst}"
        assert "Ukjent" in rad[4]

    def test_styrke_0_vises_som_0(self, klient, monkeypatch):
        """Ville feilet hvis styrke 0 ble vist som «–» (M6)."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))

        rad = _rader_per_selskap(klient.get("/").data.decode("utf-8"))["Equinor"]

        assert rad[3] == "0 av 3 T 0 B 0 I 0"
        assert "Ingen" in rad[4]

    def test_gaarsdagens_vurdering_naar_dagens_rad_har_grunn(self, klient):
        """Tillegget 22:30: hentingen feilet for aksjen i dag, saa nyeste
        kurs er fra i gaar, og dagens rad har grunnen. Siden viser
        gaarsdagens vurdering med gaarsdagens dato (FR-101). Ville feilet
        hvis raden ble lest for en annen dato enn nyeste kurs (M2)."""
        rader = serie([100.0] * 60 + [110.0])
        i_gaar = rader[-1].dato
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET))
        skriv_vurdering("EQNR", i_gaar + timedelta(days=1), Grunn.SYMBOL_FEILET)

        html = klient.get("/").data.decode("utf-8")
        rad = _rader_per_selskap(html)["Equinor"]

        assert rad[3].split()[0] == str(vurder(rader, i_gaar).styrke)
        assert "hentingen feilet" not in html
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.search(rf"Oslo Børs · {UKEDAG} {i_gaar:%d\.%m} ·", html)

    def test_selskapene_og_lista_over_manglende_kommer_fra_aksje(self, klient):
        """AD-21, merknaden 03.10: siden leser selskapene fra aksje, ikke fra
        AKSJEUNIVERS, og antar aldri 15. Ville feilet hvis lista over aksjer
        som mangler, kom fra AKSJEUNIVERS (M4)."""
        skriv_serie("EQNR", serie([100.0] * 61), datetime.fromisoformat(HENTET))
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                tilkobling.execute("DELETE FROM aksje WHERE symbol IN ('DNO', 'MPCC')")
                tilkobling.execute("UPDATE aksje SET navn = 'Bank fra basen' WHERE symbol = 'DNB'")
        finally:
            tilkobling.close()

        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            uten_kurser = [
                n for (n,) in tilkobling.execute("SELECT navn FROM aksje WHERE symbol != 'EQNR' ORDER BY rowid")
            ]
        finally:
            tilkobling.close()

        html = klient.get("/").data.decode("utf-8")
        # Navnene lenker til aksjesiden (gruppens svar 23.10 kl. 09:24, b).
        # Story 8.2a, b (U23): navnene står i radene uten data, ikke i en
        # fotnote, i rekkefølgen i aksje.
        assert "Uten data i denne kilden" not in html
        fotnote = ", ".join(rad[0] for rad in _tabell(html).uten_data) + "."
        # Story 8.0d, PR 2b (VG1): M telles fra aksje, ikke fast 15 eller
        # AKSJEUNIVERS. Basen har 13 aksjer igjen.
        # Story 8.34 (gruppens svar 06.12 kl. 22:52): overskriften teller den
        # ene som ble målt, og linja under sier at appen følger 13.
        assert "<mark>0 av 1 aksje</mark>" in html and " · 1 aksje" in _synlig(html)
        assert "Tabellen har 13 aksjer. 12 har ikke tall" in _synlig(html) and ": 12 mangler kurs." in _synlig(html)

        assert "Bank fra basen" in fotnote
        assert "DNO" not in fotnote
        assert "MPC Container Ships" not in fotnote
        # Like mange navn som aksje har uten kurser, ikke et fast tall
        # (gjennomgangen av 2.2b).
        assert fotnote.strip().rstrip(".") == ", ".join(uten_kurser)


class TestVurderingenIDetaljen:
    """Story 2.2b: aksjedetaljen tegner grafen av kurs og forklarer sjekkene
    med maalingene i raden (FR-706). Har raden ingen vurdering, er svaret 200
    med grafen og tilstanden (FR-204)."""

    LAGRET = Vurdering(
        styrke=3,
        retning="Blandet",
        trend=1,
        bevegelse=-1,
        interesse=-1,
        slutt=100.0,
        justert_slutt=100.0,
        trend_avvik=0.031,
        dagens_endring=-0.035,
        standardavvik=0.011,
        volumforhold=4.95,
    )

    def test_sjekkene_fra_raden_ikke_fra_kursene(self, klient):
        """En flat serie ville gitt tre nuller. Ville feilet hvis detaljen
        forklarte med et signal regnet av serien (M7)."""
        rader = serie([100.0] * 61)
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
        skriv_vurdering("EQNR", rader[-1].dato, self.LAGRET)

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert "3 av 3" in html
        assert "Blandet" in html
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        assert "volum 4,95 ganger det vanlige" in html
        assert "mot 50-dagers snitt" in html

    def test_rad_med_grunn_gir_200_med_grafen_og_grunnen(self, klient):
        rader = serie([100.0] * 61)
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
        skriv_vurdering("EQNR", rader[-1].dato, Grunn.KURS_IKKE_FRA_DAGEN)

        svar = klient.get("/aksje/EQNR")
        html = svar.data.decode("utf-8")

        assert svar.status_code == 200
        assert "<svg" in html
        assert f"Ingen vurdering for {rader[-1].dato:%d.%m}: ingen kurs fra dagen." in html
        # Tabellen, ikke hjelpeteksten om kolonnen (story 8.0b).
        assert "<th>Målt mot</th>" not in html

    def test_lang_serie_med_signal_ikke_regnet_sier_ikke_antall_dager(self, klient):
        """Raadet 03.10: signal_ikke_regnet paa en serie som er lang nok, for
        eksempel naar porten ikke godtar tallene. Siden sier bare at signalet
        ikke kunne regnes, ikke «Trenger N dager, fikk M» (M12)."""
        rader = serie([100.0] * 61)
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
        skriv_vurdering("EQNR", rader[-1].dato, Grunn.SIGNAL_IKKE_REGNET)

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert f"Ingen vurdering for {rader[-1].dato:%d.%m}: signalet kunne ikke regnes." in html
        assert "for å regne signal" not in html

    def test_ikke_vurdert_med_fotnoten(self, klient, monkeypatch):
        # 60 rader slutter fredag 30.10, en boersdag.
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 59 + [110.0])}), vurdert=False)

        html = klient.get("/aksje/EQNR").data.decode("utf-8")

        assert "ikke vurdert" in html
        # Story 3.4d (gruppens svar 22.10 kl. 23:19): hele den ekte teksten.
        # Ville feilet med demoteksten i den ekte versjonen (M2), og med
        # teksten fra kl. 20:11, uten kvelder uten henting.
        assert fotnoten(html) == EKTE_FOTNOTE
        # Tabellen, ikke hjelpeteksten om kolonnen (story 8.0b).
        assert "<th>Målt mot</th>" not in html

    def test_feil_i_spoerringen_gir_503_paa_begge_rutene(self, klient):
        """Gjennomgangen av 2.2b: en sqlite3-feil i selve spoerringen, her en
        base uten tabellen vurdering, gir 503 og ikke 404 eller 500. Ville
        feilet hvis oppslaget i aksjedetaljen svelget feilen (M15)."""
        skriv_serie("EQNR", serie([100.0] * 61), datetime.fromisoformat(HENTET))
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                tilkobling.execute("DROP TABLE vurdering")
        finally:
            tilkobling.close()

        for rute in ("/", "/aksje/EQNR"):
            svar = klient.get(rute)
            assert svar.status_code == 503, rute
            assert "OperationalError" in svar.data.decode("utf-8"), rute

    def test_aksjen_slaas_opp_i_basen(self, klient):
        """Merknaden 03.10 under AD-21. Ville feilet hvis aksjedetaljen slo
        opp i AKSJEUNIVERS (M8): da sto navnet derfra, og DNO ga ikke 404."""
        skriv_serie("EQNR", serie([100.0] * 61), datetime.fromisoformat(HENTET))
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                tilkobling.execute("UPDATE aksje SET navn = 'Navn fra basen' WHERE symbol = 'EQNR'")
                tilkobling.execute("DELETE FROM aksje WHERE symbol = 'DNO'")
        finally:
            tilkobling.close()

        assert "Navn fra basen" in klient.get("/aksje/eqnr").data.decode("utf-8")
        assert klient.get("/aksje/DNO").status_code == 404


def test_app_har_ingen_sql_og_regner_ikke_signalet():
    """Story 2.2b: spoerringen ligger bak porten, ikke i app.py, og sidene
    leser selskapene fra basen. Ville feilet hvis spoerringen ble flyttet inn
    i app.py (M10), eller AKSJEUNIVERS, beregn_signal eller vurder ble tatt
    inn igjen."""
    kode = Path(app_modul.__file__).read_text(encoding="utf-8")
    for ord_ in ("SELECT", "AKSJEUNIVERS", "beregn_signal", "vurder("):
        assert ord_ not in kode, ord_
    for navn in ("AKSJEUNIVERS", "beregn_signal", "vurder"):
        assert not hasattr(app_modul, navn), navn


class TestStory80c:
    """Story 8.0c, PR 1: merkingen i oversikten."""

    def test_styrken_staar_som_n_av_3(self, klient, monkeypatch):
        """Ville feilet hvis oversikten viste bare tallet, som foer 8.0c."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0]),  # styrke 2
                    "DNB": serie([100.0] * 60 + [100.0]),  # styrke 0
                }
            ),
        )
        styrke = {rad[0]: rad[3] for rad in _tabell(klient.get("/").data.decode("utf-8")).rader}
        assert styrke["Equinor"].startswith("2 av 3")
        assert styrke["DNB Bank"] == "0 av 3 T 0 B 0 I 0"

    def test_tre_av_tre_har_gul_ring_og_to_av_tre_ikke(self, klient, monkeypatch):
        """designregler §3. Ville feilet uten ringen, eller med gult ved 2 av 3."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0], [1000] * 60 + [5000]),  # 3 av 3
                    "DNB": serie([100.0] * 60 + [104.0]),  # 2 av 3
                }
            ),
        )
        html = klient.get("/").data.decode("utf-8")
        # Story 8.0e PR 2: pillen staar ogsaa i linja over tabellen.
        # Story 8.38: hjelpen og boksen har også pillen som merke, så bare tabellen.
        tabell = html[html.index("<table") : html.index("</table>")]
        assert tabell.count('class="pille tre-av-tre"') == 1
        assert '<span class="pille tre-av-tre">3 av 3</span>' in tabell
        # Story 8.0d, PR 3: hvit pille ved 2 av 3 (gruppen 14.10 kl. 19:59).
        assert '<span class="pille to-av-tre">2 av 3</span>' in html
        ring = _regel(_stil(html), ".pille.tre-av-tre")
        assert "oransje" not in _regel(_stil(html), ".pille.to-av-tre")
        # Story 8.0d, PR 2: ringen i sterk oransje (designregler §3, 14.10).
        assert "border" in ring and "var(--oransje)" in ring

    def test_to_av_tre_merkes_med_mer_enn_lys_bakgrunn(self, klient, monkeypatch):
        """Svar 2: fet skrift og en strek til venstre. Ville feilet hvis raden
        bare hadde #fafafa, som foer 8.0c.

        Story 8.0d, PR 2: streken er 4 px i lys oransje ved 2 av 3, og i
        sterk oransje bare ved 3 av 3 (designregler §3, 14.10)."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))
        html = klient.get("/").data.decode("utf-8")
        stil = _stil(html)
        assert '<tr class="utslag">' in html
        assert "font-weight: 600" in _regel(stil, "tr.utslag td")
        strek = _regel(stil, "tr.utslag td:first-child")
        assert "inset 4px 0 0 var(--lys-oransje)" in strek
        assert "#fafafa" not in stil
        assert "var(--oransje)" not in _regel(stil, "tr.utslag td") + strek

    def test_overskriftene_staar_over_tallene(self, klient, monkeypatch):
        """Tillegget 11.10. Ville feilet hvis th.tall ble venstrejustert av
        regelen for th, td, som foer 8.0c."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))
        stil = _stil(klient.get("/").data.decode("utf-8"))
        assert "text-align: right" in _regel(stil, "th.tall")
        assert stil.index("th.tall") > stil.index("th, td")

    def test_setningen_naar_ingen_skilte_seg_ut(self, klient, monkeypatch):
        """Tillegget 05.10. Ville feilet hvis setningen manglet en dag der alle
        hadde 0 eller 1."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [101.0]),  # styrke 1
                    "DNB": serie([100.0] * 61),  # styrke 0
                }
            ),
        )
        html = klient.get("/").data.decode("utf-8")
        assert "Ingen aksjer skilte seg ut: ingen fikk 2 av 3 eller mer." in html

    def test_setningen_staar_ikke_med_tre_av_tre_og_ingen_paa_to(self, klient, monkeypatch):
        """Presiseringen kl. 14:33: én aksje paa 3 av 3 og ingen paa 2. Ville
        feilet hvis setningen bare saa etter styrke 2."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0], [1000] * 60 + [5000]),  # 3 av 3
                    "DNB": serie([100.0] * 61),  # 0
                }
            ),
        )
        html = klient.get("/").data.decode("utf-8")
        assert "3 av 3" in html
        assert "Ingen aksjer skilte seg ut" not in html

    def test_setningen_staar_ikke_uten_en_eneste_vurdering(self, klient, monkeypatch):
        """Tillegget 05.10: ikke naar ingen rad har en vurdering."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}), vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        assert "Equinor" in html
        assert "Ingen aksjer skilte seg ut" not in html

    def test_terskelen_i_setningen_kommer_fra_parametre(self, klient, monkeypatch):
        """Ville feilet hvis 2 sto fast i malen."""
        import dataclasses

        import app as app_modul

        andre = dataclasses.replace(app_modul.STANDARD, terskel=3)
        monkeypatch.setattr(app_modul, "STANDARD", andre)
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))  # 2 av 3
        html = klient.get("/").data.decode("utf-8")
        assert "Ingen aksjer skilte seg ut: ingen fikk 3 av 3 eller mer." in html

    # Del b: aksjesiden og fotnotene.

    def test_ga_kolonnen_har_tallet_og_ordet(self, klient, monkeypatch):
        """Tillegget 05.10. Ville feilet hvis Ga viste bare fortegnet, eller
        sa opp eller ned."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        # Story 8.0d, PR 3: tallet og ordet i resultatpillen i hvert sjekkort.
        celler = re.findall(
            r'<span class="resultat fortegn [a-z]+">([^<]*) <span class="ord">([^<]*)</span></span>', html
        )
        assert len(celler) == 3, celler
        par = {(tall, ord_) for tall, ord_ in celler}
        assert ("+1", "positiv") in par
        assert ("0", "ingen utslag") in par
        assert not re.search(r'class="ord">\s*(opp|ned)\b', html)

    def test_sjekkene_som_slo_ut_merkes_som_i_oversikten(self, klient, monkeypatch):
        """Tillegget 11.10. Ville feilet hvis radene bare hadde #fafafa.
        Story 8.0d, PR 3: sjekkene står som kort, og resultatet står i en
        pille med farge etter fortegnet (utdraget §8)."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        stil = _stil(html)
        # Story 8.23 (tillegg 2): kortet har også klassen for resultatet.
        assert re.search(r'<section class="sjekkort (?:opp|ned) bidro"', html)
        assert "background: var(--opp-bakgrunn)" in _regel(stil, ".sjekkort .resultat.opp")
        assert "#fafafa" not in stil

    def test_fotnoten_i_oversikten_er_borte_og_forbeholdet_staar(self, klient, monkeypatch):
        """Punkt 4.4 i endringsforslaget 13.10. Ville feilet med «hvor kraftig».
        Story 8.26 (gruppens ønske 11.11 kl. 17:44, tillegg 1): fotnoten under
        tabellen er borte, og at signalet ikke er et råd, står i innledningen.
        Ville feilet hvis fotnoten sto igjen, eller forbeholdet ble borte."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))
        html = klient.get("/").data.decode("utf-8")
        assert "Sluttkursen er den ujusterte kursen" not in html
        assert "ikke hva du bør kjøpe eller selge." in html.split('<p class="innledning">', 1)[1].split("</p>", 1)[0]
        assert "hvor kraftig" not in html

    def test_fotnoten_paa_aksjesiden_har_forbeholdet(self, klient, monkeypatch):
        """Presiseringen kl. 14:33 og tillegget 11.10: forbeholdet staar
        synlig. Ville feilet med «summen av tallene uten fortegn»."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        # Story 8.20a (del A og D, spørsmål 3 og 4 i 8.20): fotnoten under
        # summen er flyttet til vinduene, og forbeholdet står nederst i rammen
        # «Signalet forklart». Ville fortsatt feilet uten forbeholdet.
        assert "Sjekkene som slo ut, teller like mye i summen." in html
        # Story 8.38 (AK25): +1 og -1 er merker, så teksten leses uten taggene.
        assert "noen +1 og noen -1." in re.sub(r"<[^>]+>", "", html)
        assert "og sier ikke om du bør kjøpe eller selge." in html
        assert "summen av tallene" not in html

    # Del c: linja nederst og linja over tabellen.

    def test_under_arbeid_staar_nederst_paa_begge_sidene(self, klient, monkeypatch):
        """Tillegget 11.10, svar 4. Ville feilet hvis linja manglet paa en side."""
        import app as app_modul

        monkeypatch.setattr(app_modul, "UNDER_ARBEID", True)
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))
        for sti in ("/", "/aksje/EQNR"):
            html = klient.get(sti).data.decode("utf-8")
            # Story 3.3k (tillegg 1): linja sier at versjon 1 er ferdig, som README-en.
            # Ville feilet hvis den fortsatt sa at appen er under utvikling.
            assert '<p class="under-arbeid">Versjon 1 er ferdig.</p>' in html, sti
            assert "under utvikling" not in html and "ikke ferdig" not in html, sti
            # Story 8.0d, PR 3: aksjesiden har sjekkort, ikke en tabell.
            # Gjennomgangen 15.10 (BH18): merket finnes, så testen feiler med
            # en melding og ikke ValueError hvis grafen mangler.
            siste = "<table" if sti == "/" else "<figure"
            assert siste in html, sti
            assert html.index('class="under-arbeid"') > html.index(siste), sti

    def test_under_arbeid_styres_av_en_innstilling(self, klient, monkeypatch):
        """Ville feilet hvis linja sto fast i malene og ikke kom fra UNDER_ARBEID."""
        import app as app_modul

        monkeypatch.setattr(app_modul, "UNDER_ARBEID", False)
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))
        for sti in ("/", "/aksje/EQNR"):
            assert '<p class="under-arbeid">' not in klient.get(sti).data.decode("utf-8"), sti

    def test_den_ekte_basen_sier_oslo_boers_over_tabellen(self, klient, monkeypatch):
        """4a gjelder bare demoen. Ville feilet hvis «Eksempeltall» sto over
        tabellen uten demomerket."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))
        html = klient.get("/").data.decode("utf-8")
        assert "Oslo Børs · " in html
        assert "Eksempeltall" not in html and "Demoversjon" not in html

    # Etter gjennomgangen av PR #35.

    def test_setningen_staar_ikke_med_to_av_tre(self, klient, monkeypatch):
        """VG1: med STANDARD og én aksje paa 2 av 3 staar ikke setningen.
        Ville feilet hvis funksjonen saa etter 3 av 3 i stedet for terskelen."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0]),  # 2 av 3
                    "DNB": serie([100.0] * 61),  # 0
                }
            ),
        )
        html = klient.get("/").data.decode("utf-8")
        assert "2 av 3" in html
        assert "Ingen aksjer skilte seg ut" not in html

    def test_bare_radene_over_terskelen_er_merket(self, klient, monkeypatch):
        """VG2: en rad med 1 av 3 skal ikke ha merkingen. Ville feilet hvis
        alle rader fikk class="utslag"."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": serie([100.0] * 60 + [104.0]),  # 2 av 3
                    "DNB": serie([100.0] * 60 + [101.0]),  # 1 av 3
                }
            ),
        )
        html = klient.get("/").data.decode("utf-8")
        assert html.count('<tr class="utslag">') == 1
        dnb = html.split("DNB Bank")[0].rsplit("<tr", 1)[1]
        assert "utslag" not in dnb

    def test_bare_sjekkene_som_slo_ut_er_merket(self, klient, monkeypatch):
        """VG2: like mange rader med class="bidro" som sjekker som slo ut."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))  # 2 av 3
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        # Story 8.23 (tillegg 2): kortet har også klassen for resultatet.
        assert len(re.findall(r'<section class="sjekkort (?:opp|ned) bidro"', html)) == 2
        assert html.count('<section class="sjekkort ingen"') == 1
        # Gjennomgangen 15.10 (BH12, ECH7): det som skiller kortene for synet,
        # er pillen med farge etter fortegnet (utdraget §8). Kortet uten
        # utslag har den grå pillen.
        kortene = re.findall(r'<section class="sjekkort (?:opp|ned|ingen)( bidro)?"(.*?)</section>', html, re.DOTALL)
        assert len(kortene) == 3
        for bidro, innhold in kortene:
            klasse = re.search(r'class="resultat fortegn ([a-z]+)"', innhold).group(1)
            assert (klasse in ("opp", "ned")) == bool(bidro), (bidro, klasse)

    def test_ringen_er_sterk_oransje_og_teksten_sier_det_samme(self, klient, monkeypatch):
        """Story 8.0d, PR 2, designregler §3 (14.10): testen fra 8.0c for 3:1
        mot hvitt er byttet ut. Ringen er tavlas #F2B53A, og teksten «3 av 3»
        sier det samme (FR-103). Ville feilet med ringen i en annen farge."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))
        stil = _stil(klient.get("/").data.decode("utf-8"))
        assert re.search(r"--oransje:\s*#F2B53A", stil)
        assert "var(--oransje)" in _regel(stil, ".pille.tre-av-tre")

    def test_forbeholdet_staar_ogsaa_uten_tabellen(self, klient, monkeypatch):
        """VG6: forbeholdet staar synlig ogsaa naar sjekkene ikke vises."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0, 101.0])}))  # for kort serie
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert "Signalet kunne ikke regnes" in html
        assert "Signalstyrken sier ikke om du bør kjøpe eller selge." in html

    # Svar 3 paa BH1/ECH2 (13.10 kl. 16:42).

    def test_noen_mangler_vurdering_gir_begge_setningene(self, klient, monkeypatch):
        """Ville feilet hvis «N av M aksjer ble vurdert.» manglet."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [101.0])}))  # 1 av 3
        monter(monkeypatch, snapshot({"DNB": serie([100.0] * 61)}), vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        assert "Ingen aksjer skilte seg ut: ingen fikk 2 av 3 eller mer." in html
        # Story 8.0d, PR 2b: M er alle de 15 aksjene i lista (14.10).
        assert "1 av 15 aksjer ble vurdert." in html
        assert html.index("Ingen aksjer skilte seg ut") < html.index("1 av 15 aksjer ble vurdert.")

    def test_alle_vurdert_gir_bare_setningen_fra_0510(self, klient, monkeypatch):
        # Story 8.0d, PR 3: alle aksjene i lista har kurser og vurdering.
        from kursdata import AKSJEUNIVERS

        monter(monkeypatch, snapshot({a.symbol: serie([100.0] * 61) for a in AKSJEUNIVERS}))
        html = klient.get("/").data.decode("utf-8")
        assert "Ingen aksjer skilte seg ut" in html
        assert "ble vurdert." not in html

    def test_ingen_ny_setning_naar_en_skiller_seg_ut_og_en_mangler(self, klient, monkeypatch):
        """VG paa svar 3: «ble vurdert.» staar bare under setningen fra 05.10.
        Ville feilet hvis den nye setningen ble flyttet ut av den ytre if-en."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0])}))  # 2 av 3
        monter(monkeypatch, snapshot({"DNB": serie([100.0] * 61)}), vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        assert "2 av 3" in html
        assert "Ingen aksjer skilte seg ut" not in html
        assert "ble vurdert." not in html

    def test_ingen_vurdert_gir_ingen_av_setningene(self, klient, monkeypatch):
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}), vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        assert "Ingen aksjer skilte seg ut" not in html
        assert "ble vurdert." not in html

    def test_antall_vurdert_teller_radene_med_styrke(self):
        """Enhetstest: 0, 1 og alle."""
        from types import SimpleNamespace

        from markedsoversikt import antall_vurdert

        rad = lambda s: SimpleNamespace(styrke=s)  # noqa: E731
        assert antall_vurdert([]) == 0
        assert antall_vurdert([rad(None), rad(1)]) == 1
        assert antall_vurdert([rad(0), rad(3)]) == 2

    # PR 2: datoene (beslutning 12).

    def test_aaret_vises_naar_det_er_et_annet_enn_i_aar(self, klient, monkeypatch):
        """Ville feilet hvis dato() aldri viste aaret, eller viste det i samme aar."""
        import app as app_modul

        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 61)}))
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2027, 1, 4, 12, 0, tzinfo=timezone.utc))
        html = klient.get("/").data.decode("utf-8")
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.search(rf"Oslo Børs · {UKEDAG} \d\d\.\d\d\.2026 ·", html)
        assert re.search(r"Oppdatert [a-zø]+ \d\d\.\d\d\.2026 kl\. \d\d\.\d\d", html)
        # VG4: aksjesiden ogsaa, med datoen i meta-linja og grafens fra-til.
        detalj = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert re.search(rf"Oslo Børs · {UKEDAG} \d\d\.\d\d\.2026", detalj)
        assert re.search(r"\d\d\.\d\d\.2026 til \d\d\.\d\d\.2026\.", detalj)

    def test_ingen_synlig_iso_dato_paa_sidene(self, klient, monkeypatch):
        """Beslutning 12: ingen synlig tekst har en dato som 2026-10-13.
        Ville feilet hvis en dato gikk utenom dato() eller norsk_tid."""
        from test_hjelpetekster import synlig_tekst

        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 60 + [104.0]), "DNB": serie([100.0, 101.0])}))
        # VG3: ulike tider, saa tidsstempelet under navnet ogsaa vises.
        monter_lager(
            monkeypatch,
            {
                "KOG": datetime(2026, 9, 20, 18, 0, tzinfo=timezone.utc),
                "TEL": datetime(2026, 9, 22, 18, 0, tzinfo=timezone.utc),
            },
        )
        assert 'class="hentet">hentet ' in klient.get("/").data.decode("utf-8")
        for sti in ("/", "/aksje/EQNR", "/aksje/DNB"):
            tekst = synlig_tekst(klient.get(sti).data.decode("utf-8"))
            assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", tekst), (sti, re.findall(r"\b\d{4}-\d{2}-\d{2}\b", tekst))

    def test_maanedsmerkene_staar_i_grafen(self, klient, monkeypatch):
        """Beslutning 13: et merke med fullt norsk maanedsnavn ved foerste
        boersdag i maaneden, i SVG-en."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0 + i for i in range(80)])}))
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        # Story 8.2c: den brede grafen. Den smale har egne tester
        # (test_kursgrafen_smal.py og TestSmalSkjerm i test_graf.py).
        svg = html.split('<svg class="graf"', 1)[1].split("</svg>", 1)[0]
        navn = re.findall(r'<text class="maanedstekst"[^>]*>([a-zæøå]+)</text>', svg)
        assert navn and all(n in ("september", "oktober", "november") for n in navn), navn
        # BH9: en strek per navn, og streken under kurslinja (ECH7).
        assert svg.count('<line class="maanedsstrek"') == len(navn)
        assert svg.index('class="maanedsstrek"') < svg.index('class="kurslinje" points')
        assert "01.09 til" in html


def _lagret(
    symbol: str,
    endring: float,
    trend: int,
    bevegelse: int,
    interesse: int,
    vurdert: bool = True,
    standardavvik: float = 0.01,
) -> None:
    """En flat serie der siste dag endrer seg med endring prosent, og en
    lagret vurdering med de tre fortegnene. Kursene ville gitt noe annet,
    saa siden viser bare det vurderingen sier. vurdert=False gir ingen rad i
    vurdering."""
    rader = serie([100.0] * 60 + [100.0 * (1 + endring / 100)])
    skriv_serie(symbol, rader, datetime.fromisoformat(HENTET), vurdert=False)
    if not vurdert:
        return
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
    skriv_vurdering(
        symbol,
        rader[-1].dato,
        Vurdering(
            styrke=len(utslag),
            retning=retning,
            trend=trend,
            bevegelse=bevegelse,
            interesse=interesse,
            slutt=rader[-1].slutt,
            justert_slutt=rader[-1].justert_slutt,
            trend_avvik=0.0,
            dagens_endring=endring / 100,
            standardavvik=standardavvik,
            volumforhold=1.0,
        ),
    )


def _deler(html: str) -> dict[str, list[str]]:
    """Selskapene under hver del, i rekkefoelgen de staar."""
    tabell = _tabell(html)
    deler: dict[str, list[str]] = {}
    for rad, del_ in zip(tabell.rader, tabell.del_av):
        deler.setdefault(del_, []).append(rad[0].split(" hentet ")[0])
    return deler


class TestStory80e:
    """Story 8.0e, PR 1: tabellen i oversikten."""

    def test_t_b_og_i_staar_under_n_av_3_fra_vurderingen(self, klient):
        """Den flate serien ville gitt T 0, B 0 og I 0. Ville feilet hvis T, B
        og I ble regnet av kursene, eller stod over «N av 3»."""
        _lagret("EQNR", 0.0, 1, -1, 0)
        html = klient.get("/").data.decode("utf-8")
        rad = _rader_per_selskap(html)["Equinor"]
        assert rad[3] == "2 av 3 T +1 B -1 I 0 skilte seg ut"
        # VG1 i gjennomgangen: navnet staar ved bokstaven.
        for bokstav, navn in (("T", "trend"), ("B", "bevegelse"), ("I", "interesse")):
            assert f'<abbr title="{navn}">{bokstav}</abbr>' in html

    def test_rad_uten_vurdering_har_ikke_t_b_og_i(self, klient):
        """Ville feilet hvis en rad med en grunn eller uten vurdering viste T,
        B og I."""
        _lagret("EQNR", 0.0, 1, 0, 0)
        _lagret("DNB", 0.0, 0, 0, 0, vurdert=False)
        rader = serie([100.0] * 61)
        skriv_serie("KOG", rader, datetime.fromisoformat(HENTET), vurdert=False)
        skriv_vurdering("KOG", rader[-1].dato, Grunn.SIGNAL_IKKE_REGNET)
        html = klient.get("/").data.decode("utf-8")
        celler = {rad[0]: rad[3] for rad in _tabell(html).rader}
        for navn in ("DNB Bank", "Kongsberg Gruppen"):
            assert celler[navn].startswith("–"), celler[navn]
            assert not re.search(r"\b[TBI] [+-]?\d", celler[navn]), celler[navn]
        assert "signalet kunne ikke regnes" in celler["Kongsberg Gruppen"]
        assert html.count('<span class="sjekker">') == 1

    def test_to_deler_hver_sortert_etter_fr_102(self, klient):
        """Styrke 2 er paa terskelen og staar under «Skilte seg ut». Ville
        feilet med > i stedet for >=, en rad med 1 av 3 under «Skilte seg
        ut», eller sorteringen snudd i én del."""
        _lagret("KOG", 0.5, 1, 1, 1)  # 3 av 3
        _lagret("EQNR", -5.0, 1, 1, 0)  # 2, stor endring
        _lagret("DNB", 1.0, -1, -1, 0)  # 2, liten endring
        _lagret("AKRBP", 0.2, 1, 0, 0)  # 1, liten endring
        _lagret("NHY", -3.0, 0, 1, 0)  # 1, stor endring
        _lagret("FRO", 10.0, 0, 0, 0)  # 0
        _lagret("VAR", 20.0, 0, 0, 0, vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        assert _tabell(html).deler == ["Skilte seg ut", "Øvrige aksjer"]
        assert _deler(html) == {
            "Skilte seg ut": ["Kongsberg Gruppen", "Equinor", "DNB Bank"],
            "Øvrige aksjer": ["Norsk Hydro", "Aker BP", "Frontline", "Vår Energi"],
        }

    def test_fortsatt_fem_kolonner_med_to_deler(self, klient):
        """FR-101. Overskriftene for delene gaar over alle fem kolonnene.
        Ville feilet med en sjette kolonne."""
        _lagret("EQNR", 1.0, 1, 1, 0)
        _lagret("DNB", 1.0, 0, 0, 0)
        html = klient.get("/").data.decode("utf-8")
        tabell = _tabell(html)
        assert len(tabell.hode) == 5 and len(tabell.rader) == 2
        assert all(len(rad) == 5 for rad in tabell.rader)
        assert html.count('<th colspan="5" scope="rowgroup">') == 2
        assert html.count('<td colspan="5">') == 0

    def test_delingen_bruker_terskelen_fra_parametre(self, klient, monkeypatch):
        """FR-705. Ville feilet hvis terskelen 2 sto fast i delingen."""
        import dataclasses

        monkeypatch.setattr(app_modul, "STANDARD", dataclasses.replace(app_modul.STANDARD, terskel=3))
        _lagret("KOG", 0.0, 1, 1, 1)
        _lagret("EQNR", 0.0, 1, 1, 0)
        html = klient.get("/").data.decode("utf-8")
        assert _deler(html) == {
            "Skilte seg ut": ["Kongsberg Gruppen"],
            "Øvrige aksjer": ["Equinor"],
        }
        # Story 8.0d, PR 2 (BH10): grensene i båndene følger terskelen.
        # Story 8.2a, b: og de 13 aksjene uten kurser (gjennomgangen 24.10, BH4).
        # Story 9.18 (HE9): ett tall per gruppe, skilt med «·».
        assert _tabell(html).ekstra["bak"] == [
            "signalstyrke 3 eller mer",
            "1 med signalstyrke 0 til 2 · 13 uten kurser",
        ]

    def test_setningene_fra_8_0c_der_skilte_seg_ut_ellers_staar(self, klient):
        """Svar 3. Ville feilet hvis «Skilte seg ut» stod sammen med
        setningen, eller setningen stod over tabellen."""
        _lagret("EQNR", 1.0, 1, 0, 0)
        _lagret("DNB", 1.0, 0, 0, 0, vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        tabell = _tabell(html)
        assert tabell.deler == [
            "Ingen aksjer skilte seg ut: ingen fikk 2 av 3 eller mer. 1 av 15 aksjer ble vurdert.",
            "Øvrige aksjer",
        ]
        assert set(tabell.del_av) == {"Øvrige aksjer"}
        assert "Skilte seg ut</th>" not in html
        assert html.index("Ingen aksjer skilte seg ut") > html.index("</thead>")

    def test_bare_setningen_fra_0510_naar_alle_er_vurdert(self, klient):
        """BH11: med alle vurdert staar bare den foerste setningen, og den
        staar i tabellen."""
        # Story 8.0d, PR 3: alle de 15 aksjene i lista er vurdert.
        from kursdata import AKSJEUNIVERS

        _lagret("EQNR", 1.0, 1, 0, 0)
        for aksje in AKSJEUNIVERS:
            if aksje.symbol != "EQNR":
                _lagret(aksje.symbol, 1.0, 0, 0, 0)
        assert _tabell(klient.get("/").data.decode("utf-8")).deler == [
            "Ingen aksjer skilte seg ut: ingen fikk 2 av 3 eller mer.",
            "Øvrige aksjer",
        ]

    def test_ble_vurdert_ogsaa_naar_en_aksje_mangler_kurser(self, klient):
        """Story 8.0d, PR 3 (BH1 i PR 2b, svar 8): alle radene er vurdert,
        men én aksje i lista har ingen kurser. Ville feilet hvis setningen
        ble regnet fra radene igjen."""
        from kursdata import AKSJEUNIVERS

        mangler, *med_kurser = AKSJEUNIVERS
        for aksje in med_kurser:
            _lagret(aksje.symbol, 1.0, 0, 0, 0)
        html = klient.get("/").data.decode("utf-8")
        m = len(AKSJEUNIVERS)
        assert _tabell(html).deler[0] == (
            f"Ingen aksjer skilte seg ut: ingen fikk 2 av 3 eller mer. {m - 1} av {m} aksjer ble vurdert."
        )
        # Story 8.2a, b (U23): en rad uten data, ikke en fotnote.
        assert [rad[0] for rad in _tabell(html).uten_data] == [mangler.navn]
        assert "Uten data i denne kilden" not in html

    def test_oevrige_sier_hvor_mange_som_er_uten_signal(self, klient):
        """Story 8.0d, PR 3 (BH2 i PR 2, svar 7): «og 1 uten signal» også når
        det er én, og pillen teller alle radene i båndet."""
        _lagret("KOG", 0.0, 1, 1, 0)
        _lagret("EQNR", 0.0, 1, 0, 0)
        _lagret("DNB", 0.0, 0, 0, 0, vurdert=False)
        # Story 8.2a, b (U23): de 12 aksjene uten kurser har en rad i båndet
        # og telles med. Gjennomgangen 24.10 (BH4): «uten data» for seg.
        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        # Story 9.18 (HE9, gruppens svar 17.11 kl. 13:03–13:33): ett tall per
        # gruppe, skilt med «·», og pillen er fortsatt summen.
        assert tabell.ekstra["bak"] == [
            "signalstyrke 2 eller mer",
            "1 med signalstyrke 0 eller 1 · 1 uten signal · 12 uten kurser",
        ]
        assert tabell.ekstra["antall"] == ["1", "14"]
        _lagret("MOWI", 0.0, 0, 0, 0, vurdert=False)
        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        # Gjennomgangen 24.10 (VG4): MOWI går fra uten data til uten signal.
        assert tabell.ekstra["bak"][1] == "1 med signalstyrke 0 eller 1 · 2 uten signal · 11 uten kurser"
        assert tabell.ekstra["antall"] == ["1", "14"] and len(tabell.uten_data) == 11

    def test_oevrige_uten_en_gruppe_nevner_den_ikke(self, klient):
        """Story 9.18 (HE9): ville feilet hvis en gruppe uten aksjer sto med 0,
        eller teksten begynte med «·»."""
        _lagret("KOG", 0.0, 1, 1, 0)
        _lagret("DNB", 0.0, 0, 0, 0, vurdert=False)
        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        assert tabell.ekstra["bak"][1] == "1 uten signal · 13 uten kurser"
        assert tabell.ekstra["antall"] == ["1", "14"]

    def test_alle_over_terskelen_gir_bare_skilte_seg_ut(self, klient):
        _lagret("EQNR", 1.0, 1, 1, 0)
        _lagret("KOG", 1.0, 1, 1, 1)
        # Story 8.2a, b (U23): bare de to står i lista, fordi en aksje uten
        # kurser har en rad under «Øvrige aksjer».
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                tilkobling.execute("DELETE FROM aksje WHERE symbol NOT IN ('EQNR', 'KOG')")
        finally:
            tilkobling.close()
        html = klient.get("/").data.decode("utf-8")
        assert _tabell(html).deler == ["Skilte seg ut"]
        assert "Øvrige aksjer" not in html

    def test_bare_aksjer_uten_kurser_under_oevrige(self, klient):
        """Story 8.2a, b (U23): er alle med kurser over terskelen, står
        aksjene uten kurser under «Øvrige aksjer», med antallet. Ville feilet
        hvis de forsvant fordi «Øvrige aksjer» ellers var tom."""
        from kursdata import AKSJEUNIVERS

        for aksje in AKSJEUNIVERS[:2]:
            _lagret(aksje.symbol, 1.0, 1, 1, 0)
        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        uten = len(AKSJEUNIVERS) - 2
        assert tabell.deler == ["Skilte seg ut", "Øvrige aksjer"]
        assert len(tabell.uten_data) == uten
        assert tabell.ekstra["antall"] == ["2", str(uten)]

    def test_uten_en_eneste_vurdering_er_det_én_del_uten_overskrift(self, klient):
        _lagret("EQNR", 1.0, 0, 0, 0, vurdert=False)
        _lagret("DNB", 1.0, 0, 0, 0, vurdert=False)
        tabell = _tabell(klient.get("/").data.decode("utf-8"))
        assert tabell.deler == [] and len(tabell.rader) == 2

    def test_tre_av_tre_har_svart_fyll_og_hvit_tekst(self, klient):
        """Svar 8. Ville feilet uten fyllet, eller med fyll ogsaa paa 2 av 3."""
        _lagret("KOG", 0.0, 1, 1, 1)
        _lagret("EQNR", 0.0, 1, 1, 0)
        html = klient.get("/").data.decode("utf-8")
        stil = _stil(html)
        fyll = _regel(stil, ".pille.tre-av-tre")
        assert "var(--oransje)" in fyll and "background: var(--fyll)" in fyll
        # Story 8.0d: hvitt står som navn i rammen (designregler §5).
        assert "color: var(--hvit)" in fyll
        # Story 8.0d: fyllet er blekk (designregler §5), ikke rent svart.
        assert re.search(r"--fyll:\s*#16181D", stil)
        assert "background" not in _regel(stil, ".pille")
        assert '<span class="pille tre-av-tre">3 av 3</span>' in html
        # Story 8.0d, PR 3: hvit pille med tekst og kant i blekk ved 2 av 3.
        to = _regel(stil, ".pille.to-av-tre")
        assert "background: var(--hvit)" in to and "solid var(--blekk)" in to and "color: var(--blekk)" in to
        assert '<span class="pille to-av-tre">2 av 3</span>' in html

    def test_kontrasten_paa_pillen_med_fyll(self, klient):
        """WCAG 1.4.3: teksten mot fyllet minst 4,5:1. WCAG 1.4.11: den gule
        ringen mot fyllet minst 3:1, som mot hvitt i 8.0c. Begge fargene i
        teksten leses fra stilen (BH1 og BH2 i gjennomgangen)."""
        _lagret("KOG", 0.0, 1, 1, 1)
        stil = _stil(klient.get("/").data.decode("utf-8"))
        fyll = re.search(r"--fyll:\s*#([0-9a-fA-F]{6})", stil).group(1)
        gul = re.search(r"--oransje:\s*#([0-9a-fA-F]{6})", stil).group(1)
        navn = re.search(r"(?<!-)color:\s*var\(--([a-z-]+)\)", _regel(stil, ".pille.tre-av-tre")).group(1)
        tekst = re.search(rf"--{navn}:\s*#([0-9a-fA-F]{{6}})", stil).group(1)

        def lys(farge):
            def lin(c):
                c = c / 255
                return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

            r, g, b = (int(farge[i : i + 2], 16) for i in (0, 2, 4))
            return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

        def kontrast(a, b):
            hoey, lav = sorted((lys(a), lys(b)), reverse=True)
            return (hoey + 0.05) / (lav + 0.05)

        assert kontrast(tekst, fyll) >= 4.5, (tekst, fyll)
        assert kontrast(gul, fyll) >= 3.0, (gul, fyll)


def _synlig(html: str) -> str:
    """Teksten paa siden uten stil, merker og ekstra blanktegn."""
    html = re.sub(r"<style>.*?</style>", "", html, flags=re.DOTALL)
    return re.sub(r"[ \t\r\n]+", " ", re.sub(r"<[^>]+>", "", html))


class TestStory80eTekst:
    """Story 8.0e, PR 2: teksten over tabellen."""

    def test_overskriften_teller_n_fra_radene_og_m_fra_lista(self, klient):
        """Svar 3: N telles fra radene. Story 8.0d, PR 2b: M er alle aksjene
        i lista, også de uten kurser (14.10). Testbasen har 15 aksjer, og 2
        har kurser."""
        _lagret("KOG", 0.0, 1, 1, 0)
        _lagret("EQNR", 0.0, 1, 0, 0)
        html = klient.get("/").data.decode("utf-8")
        # Story 8.0d, PR 2: h1, med markering og uten fet skrift (§4, 14.10).
        # Story 8.34 (gruppens svar 06.12 kl. 22:52): M er de 2 som ble målt
        # den dagen, og linja under sier at appen følger 15.
        assert '<h1 class="overskrift"><mark>1 av 2 aksjer</mark> skilte seg ut lørdag</h1>' in html
        assert "Tabellen har 15 aksjer. 13 har ikke tall lørdag: 13 mangler kurs." in html

    def test_aksjen_uten_kurser_telles_som_mangler_kurs(self, klient):
        """Story 8.34 (gruppens svar 06.12 kl. 22:52), før
        test_aksjen_uten_kurser_telles_med (8.0d, PR 2b, 14.10). Ville feilet
        hvis aksjen uten kurser ble talt i M, eller ikke sto i linja under
        som «mangler kurs»: alle aksjene i lista utenom én har kurser."""
        from kursdata import AKSJEUNIVERS

        mangler, rolig, *med_kurser = AKSJEUNIVERS
        _lagret(rolig.symbol, 0.0, 0, 0, 0)
        for aksje in med_kurser:
            _lagret(aksje.symbol, 0.0, 1, 1, 0)
        html = klient.get("/").data.decode("utf-8")
        tekst = _synlig(html)
        m = len(AKSJEUNIVERS)
        assert len(_tabell(html).rader) == m - 1
        # Story 8.34 (gruppens svar 06.12 kl. 22:52): den ene uten kurser er
        # ikke målt, så den telles i «Appen følger» og som «mangler kurs».
        assert f"<mark>{m - 2} av {m - 1} aksjer</mark>" in html
        # VG2: båndene teller radene sine som før. Story 8.2a, b (U23): den
        # ene uten kurser har en rad i «Øvrige aksjer», og telles der.
        assert _tabell(html).ekstra["antall"] == [str(m - 2), "2"]
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.search(rf"Oslo Børs · {UKEDAG} 31\.10 · {m - 1} aksjer", tekst)
        assert f"Tabellen har {m} aksjer. 1 har ikke tall lørdag: 1 mangler kurs." in tekst
        assert [rad[0] for rad in _tabell(html).uten_data] == [mangler.navn]
        assert "Uten data i denne kilden" not in tekst

    def test_ukedagen_er_datoen_i_linja_over_tabellen(self, klient):
        """Svar 5 (story 8.0): ukedagen er datoen i linja over tabellen, og
        ikke dagen siden aapnes (klokka staar paa torsdag 31.12). Story 8.34
        (gruppens svar 07.12 kl. 08:45, GT2): begge er tabellens siste dag,
        den tallene gjelder, ikke lenger den eldste dagen blant radene."""
        _lagret("KOG", 0.0, 1, 1, 0)  # siste dag 31.10, lørdag
        rader = serie([100.0] * 60)  # siste dag 30.10, fredag
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        # Story 8.34: tallet er aksjene med kurs siste dag (31.10), bare KOG.
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.search(rf"Oslo Børs · {UKEDAG} 31\.10 · 1 aksje", _synlig(html))
        assert "skilte seg ut lørdag</h1>" in html

    def test_ingen_over_terskelen_gir_0_og_ingen_setning_hos(self, klient):
        _lagret("KOG", 0.0, 1, 0, 0)
        _lagret("EQNR", 0.0, 0, 0, 0)
        tekst = _synlig(klient.get("/").data.decode("utf-8"))
        # Story 8.34: M er de 2 som ble målt den dagen.
        assert "0 av 2 aksjer skilte seg ut lørdag" in tekst
        assert "Hos " not in tekst
        # Svar 3: setningen fra 8.0c staar fortsatt i tabellen (BH4).
        assert "Ingen aksjer skilte seg ut: ingen fikk 2 av 3 eller mer." in tekst
        assert "fikk utslag på alle" not in tekst

    def test_uten_en_eneste_vurdering_staar_ingen_overskrift(self, klient):
        _lagret("KOG", 0.0, 0, 0, 0, vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        # Story 8.0d, PR 2, svar 3: «Markedsoversikt» uten tall.
        assert '<h1 class="overskrift">Markedsoversikt</h1>' in html
        assert "<mark>" not in html and "Hos " not in _synlig(html)

    def test_innledningen_med_én_aksje(self, klient):
        """Svar 4. Ville feilet med «Hos 1 aksjer»."""
        _lagret("KOG", 0.0, 1, 1, 0)
        _lagret("EQNR", 0.0, 0, 0, 0)
        # Story 8.38 (AK12, U134): den første setningen står rett under overskriften.
        synlig = _synlig(klient.get("/").data.decode("utf-8"))
        assert (
            "OSE Signal er et regelbasert signal for aksjer på Oslo Børs: 3 faste sjekker "
            "måler kurs og volum mot aksjens egen historikk."
        ) in synlig
        assert (
            "Hos 1 aksje slo minst 2 av 3 ut. Signalet viser hvor du kan se nærmere, ikke hva du bør kjøpe eller selge."
            in synlig
        )

    def test_innledningen_med_flere_og_terskelen_fra_parametre(self, klient, monkeypatch):
        import dataclasses

        _lagret("KOG", 0.0, 1, 1, 1)
        _lagret("EQNR", 0.0, -1, -1, -1)
        assert "Hos disse 2 slo minst 2 av 3 ut." in _synlig(klient.get("/").data.decode("utf-8"))
        monkeypatch.setattr(app_modul, "STANDARD", dataclasses.replace(app_modul.STANDARD, terskel=3))
        assert "Hos disse 2 slo minst 3 av 3 ut." in _synlig(klient.get("/").data.decode("utf-8"))

    def test_linja_om_3_av_3_med_navnene_fra_radene(self, klient):
        """Ville feilet hvis linja sto uten en aksje paa 3 av 3."""
        _lagret("KOG", 0.0, 1, 1, 1)
        _lagret("EQNR", 0.0, 1, 1, 0)
        tekst = _synlig(klient.get("/").data.decode("utf-8"))
        # Story 8.2a, f (gruppens svar 24.10 kl. 11:49): uten «Bare» (NFR-06).
        assert "3 av 3 Kongsberg Gruppen fikk utslag på alle 3 sjekkene." in tekst
        _lagret("DNB", 5.0, -1, -1, -1)
        tekst = _synlig(klient.get("/").data.decode("utf-8"))
        assert "3 av 3 DNB Bank og Kongsberg Gruppen fikk utslag på alle 3 sjekkene." in tekst

    def test_linja_om_3_av_3_ogsaa_naar_terskelen_er_over_3(self, klient, monkeypatch):
        """ECH3 i gjennomgangen: navnene tas fra alle radene, ikke bare fra
        «Skilte seg ut»."""
        import dataclasses

        monkeypatch.setattr(app_modul, "STANDARD", dataclasses.replace(app_modul.STANDARD, terskel=4))
        _lagret("KOG", 0.0, 1, 1, 1)
        assert "3 av 3 Kongsberg Gruppen fikk utslag på alle 3 sjekkene." in _synlig(
            klient.get("/").data.decode("utf-8")
        )

    def test_ingen_linje_uten_3_av_3(self, klient):
        _lagret("KOG", 0.0, 1, 1, 0)
        html = klient.get("/").data.decode("utf-8")
        assert "fikk utslag på alle" not in html and 'class="alle-sjekkene"' not in html

    def test_slik_leser_du_tabellen_har_3_punkter(self, klient):
        """Svar 2 og tavlas tekster (endringsforslaget 13.10, punkt 4.2).
        Ville feilet med setningen om klikk paa T, B eller I. Svaret kl. 12:15
        (15.10, BH20): de to setningene om +1 og -1. Story 8.32 (gruppens svar
        03.12 kl. 22:40): et fjerde punkt, «Halvfet og strek», etter
        «Signalstyrke». Navnet på testen står."""
        _lagret("KOG", 0.0, 1, 1, 0)
        html = klient.get("/").data.decode("utf-8")
        del_ = html.split('<section class="slik-leser"', 1)[1].split("</section>", 1)[0]
        # Story 8.0d, PR 2: symbolene er aria-hidden og ikke en del av teksten.
        # Story 8.2b, a (U24): setningene står i hver sin span, så feltet med
        # musepekeren tas bort først.
        del_ = re.sub(
            r'<span class="symbolfelt" aria-hidden="true"><svg.*?</svg></span>|'
            r'<span class="symbolfelt" aria-hidden="true">.*?</span></span>',
            "",
            del_,
            flags=re.DOTALL,
        )
        punkter = [_synlig(p).strip() for p in re.findall(r"<li>(.*?)</li>", del_, re.DOTALL)]
        assert punkter == [
            "Signalstyrke 0–3 T, B og I er trend, bevegelse og interesse, og hver gir +1, 0 eller -1. "
            "Både +1 og -1 teller som utslag. "
            "Øverst i cellen står hvor mange som slo ut, fra 0 av 3 til 3 av 3.",
            # Story 8.38 (AK26): styrkene er merker.
            # Story 8.38 (AK1): raden heter «Gul strek».
            "Gul strek Aksjen skilte seg ut, med 2 av 3 eller 3 av 3. Raden står slik også når du sorterer tabellen.",
            # Story 8.38 (AK26): Blandet er pillen fra tabellen, med symbolet.
            "Retning Om sjekkene som slo ut, ga +1 eller -1. Ga noen +1 og noen -1, står det ↔Blandet. "
            "Ikke et råd om å kjøpe eller selge.",
            "Selskapsnavnet Trykk for å se sjekkene, tallene bak og kursgrafen.",
        ]
        assert "Klikk på T" not in html
        # Story 8.37c (gruppens svar 08.12 kl. 16:55): boksen heter «Slik leser du signalet».
        assert html.index("Slik leser du signalet") < html.index("<table")


def _med_siste(foer: date, siste: date) -> list[Kursrad]:
    """60 kursrader som ender på foer, og så én rad på siste (svar 29)."""
    rader = [
        Kursrad(dato=foer - timedelta(days=59 - i), slutt=100.0, justert_slutt=100.0, volum=1000) for i in range(60)
    ]
    return rader + [Kursrad(dato=siste, slutt=101.0, justert_slutt=101.0, volum=1000)]


def _endringsforklaring(klient, symbol: str) -> str:
    svar = klient.get(f"/aksje/{symbol}")
    assert svar.status_code == 200
    endring = svar.data.decode("utf-8").split('<div class="noekkeltall endring">', 1)[1].split("</div>", 1)[0]
    return re.search(r'<span class="forklaring">(.*?)</span>', endring).group(1)


def _deler_i_rekkefoelge(html: str) -> tuple[list[str], list[str]]:
    """Symbolene i «Skilte seg ut» og i «Øvrige aksjer», i rekkefølgen de
    står - story 8.15."""
    tbody = html.split("</thead>", 1)[1].split("</table>", 1)[0]
    ut, oevrige = tbody.split("Øvrige aksjer", 1) if "Øvrige aksjer" in tbody else (tbody, "")
    # Story 8.2a, b: uten radene «uten data», som i _Tabell.
    finn = lambda del_: [
        re.search(r'<span class="linje">([A-Z0-9]+)', rad).group(1)
        for rad in re.findall(r"<tr[ >].*?</tr>", del_, re.S)
        if '<span class="linje">' in rad and '<span class="merke mangler">ingen kurser ennå</span>' not in rad
    ]
    return finn(ut), finn(oevrige)


class TestStory82aRadUtenData:
    """Story 8.2a, b og e (gjennomgangen 24.10, BH3 og VG1): radene uten data,
    som _Tabell legger for seg, står der de skal. Migrasjonen har 15
    aksjer, og testene gir kurser til noen av dem."""

    @staticmethod
    def _rekkefoelge(html: str) -> list[tuple[str, bool]]:
        """(symbol, ingen kurser ennå) for hver rad, i rekkefølgen de står."""
        tabell = html.split("<table>", 1)[1].split("</table>", 1)[0]
        return [
            (re.search(r'<span class="linje">([A-Z0-9]+)', rad).group(1), ">ingen kurser ennå<" in rad)
            for rad in re.findall(r"<tr[ >].*?</tr>", tabell, re.S)
            if '<td class="selskap">' in rad
        ]

    def test_radene_uten_data_staar_nederst_under_oevrige(self, klient):
        """Ville feilet hvis en rad uten data sto under «Skilte seg ut», midt
        blant radene med kurs, eller to ganger."""
        _lagret("KOG", 1.0, 1, 1, 1)
        _lagret("DNB", -1.0, 0, 0, 0, vurdert=False)
        html = klient.get("/").data.decode("utf-8")
        rekkefoelge = self._rekkefoelge(html)
        uten = [i for i, (_, mangler) in enumerate(rekkefoelge) if mangler]
        assert len(uten) == 13 and uten == list(range(len(rekkefoelge) - 13, len(rekkefoelge)))
        assert len({symbol for symbol, _ in rekkefoelge}) == len(rekkefoelge) == 15
        oevrige = html.split("Øvrige aksjer", 1)[1]
        assert all(f'<span class="linje">{symbol}' in oevrige for symbol, mangler in rekkefoelge if mangler)

    @pytest.mark.parametrize("orden", ["synkende", "stigende"])
    def test_radene_uten_data_staar_sist_sortert_paa_en_kolonne_med_tall(self, klient, orden):
        """Ville feilet hvis en rad uten data kom foran en rad med kurs når
        lista er sortert på endring, også bak en rad med kurs uten endring
        (gjennomgangen 24.10, ECH3)."""
        _lagret("KOG", 1.0, 1, 1, 1)
        _lagret("DNB", -1.0, 0, 0, 0, vurdert=False)
        rader = serie([100.0])
        skriv_serie("ORK", rader, datetime.fromisoformat(HENTET), vurdert=False)
        rekkefoelge = self._rekkefoelge(klient.get(f"/?sorter=endring&orden={orden}").data.decode("utf-8"))
        assert [mangler for _, mangler in rekkefoelge] == [False] * 3 + [True] * 12
        assert rekkefoelge[2][0] == "ORK"

    def test_sortert_uten_noen_som_skilte_seg_ut_er_en_liste_uten_setningene(self, klient):
        """Gjennomgangen 24.10 (VG3, BH6): ingen skilte seg ut, og lista er
        sortert. Da er tabellen én liste med alle radene, uten setningene fra
        8.0c, som står uten sortering. Ville feilet hvis rader forsvant."""
        _lagret("KOG", 1.0, 0, 0, 0)
        _lagret("DNB", -1.0, 1, 0, 0)
        standard = klient.get("/").data.decode("utf-8")
        assert "Ingen aksjer skilte seg ut" in standard
        html = klient.get("/?sorter=endring&orden=synkende").data.decode("utf-8")
        tabell = html.split("<table>", 1)[1].split("</table>", 1)[0]
        assert "Ingen aksjer skilte seg ut" not in tabell and tabell.count("<tbody>") == 1
        assert [symbol for symbol, _ in self._rekkefoelge(html)][:2] == ["KOG", "DNB"]
        assert len(self._rekkefoelge(html)) == 15


class TestStory815Sortering:
    """Story 8.15: sortering ved klikk i kolonneraden, svarene på planen kl.
    13:44 (instruksjonen kl. 14:01)."""

    @pytest.fixture
    def tabell(self, klient):
        """Fem aksjer: tre som skilte seg ut og to øvrige, den ene uten
        vurdering."""
        _lagret("KOG", 1.0, 1, 1, 1)  # 3 Positiv
        _lagret("DNB", -4.0, -1, -1, 0)  # 2 Negativ
        _lagret("EQNR", 2.0, 1, -1, 0)  # 2 Blandet
        _lagret("MOWI", 3.0, 1, 0, 0)  # 1 Positiv
        _lagret("NHY", -1.0, 0, 0, 0, vurdert=False)
        return klient

    def _side(self, klient, adresse):
        svar = klient.get(adresse)
        assert svar.status_code == 200, adresse
        return svar.data.decode("utf-8")

    def test_uten_klikk_er_rekkefoelgen_fr_102(self, tabell):
        """Ville feilet hvis ukjent eller manglende parameter ga en annen
        rekkefølge eller en feil (S7)."""
        standard = _deler_i_rekkefoelge(self._side(tabell, "/"))
        assert standard == (["KOG", "DNB", "EQNR"], ["MOWI", "NHY"])
        for adresse in (
            "/?sorter=endring",
            "/?orden=stigende",
            "/?sorter=navn&orden=synkende",
            "/?sorter=endring&orden=opp",
            "/?sorter=&orden=",
        ):
            assert _deler_i_rekkefoelge(self._side(tabell, adresse)) == standard, adresse

    @pytest.mark.parametrize(
        "adresse, liste",
        [
            ("/?sorter=endring&orden=synkende", ["MOWI", "EQNR", "KOG", "NHY", "DNB"]),
            ("/?sorter=endring&orden=stigende", ["DNB", "NHY", "KOG", "EQNR", "MOWI"]),
            ("/?sorter=signal&orden=stigende", ["MOWI", "DNB", "EQNR", "KOG", "NHY"]),
            # Story 8.37c (gruppen 07.12 kl. 10:20): Positiv, Blandet, Negativ, Ingen.
            ("/?sorter=retning&orden=stigende", ["KOG", "MOWI", "EQNR", "DNB", "NHY"]),
            ("/?sorter=retning&orden=synkende", ["DNB", "EQNR", "KOG", "MOWI", "NHY"]),
            # Story 8.15b: Selskap, A til Å og Å til A.
            ("/?sorter=selskap&orden=stigende", ["DNB", "EQNR", "KOG", "MOWI", "NHY"]),
            ("/?sorter=selskap&orden=synkende", ["NHY", "MOWI", "KOG", "EQNR", "DNB"]),
        ],
    )
    def test_hver_del_sorteres_for_seg(self, tabell, adresse, liste):
        """Rader uten verdi står sist i begge retninger (S2), og endringen har
        fortegn (S4). Story 8.2a, e (gruppens svar 24.10 kl. 11:39): sortert
        er tabellen én liste, uten delene, og ikke sortert innenfor hver del
        som i tillegget 13.10 (S1). Navnet på testen er det gamle, fordi
        dokumentene viser til testene ved navn. Ville feilet hvis MOWI, under
        «Øvrige aksjer» uten sortering, ikke kom først på endring."""
        assert _deler_i_rekkefoelge(self._side(tabell, adresse)) == (liste, [])

    def test_lenken_snur_og_aria_sort_staar_paa_kolonnen(self, tabell):
        """Første klikk synkende, A til Å for Retning, og et nytt klikk
        snur (S5). aria-sort står bare på kolonnen som er valgt (S6)."""
        html = self._side(tabell, "/")
        thead = html.split("<thead>", 1)[1].split("</thead>", 1)[0]
        assert "aria-sort" not in thead
        # Story 8.23 (A2): lenkene gikk til tabellen (#aksjene). Story 8.36: til #aksjetoppen rett over.
        lenker = dict(re.findall(r'href="/\?sorter=(\w+)&amp;orden=(\w+)#aksjetoppen"', thead))
        # Story 8.15b: Selskap A til Å foerst.
        assert lenker == {
            "selskap": "stigende",
            "kurs": "synkende",
            "endring": "synkende",
            "signal": "synkende",
            "retning": "stigende",
        }
        valgt = self._side(tabell, "/?sorter=endring&orden=synkende")
        thead = valgt.split("<thead>", 1)[1].split("</thead>", 1)[0]
        assert re.findall(
            r'<th[^>]*aria-sort="(\w+)"[^>]*><a class="sorter valgt" href="/\?sorter=(\w+)&amp;orden=(\w+)#aksjetoppen"',
            thead,
        ) == [("descending", "endring", "stigende")]
        stigende = self._side(tabell, "/?sorter=retning&orden=stigende")
        assert re.search(
            # Story 8.26 (tillegg 18): kolonnen har id-en omvisningen merker.
            r'<th id="kolonne-retning" aria-sort="ascending"><a class="sorter valgt" href="/\?sorter=retning&amp;orden=synkende#aksjetoppen">',
            stigende,
        )

    def test_skjermleseren_hoerer_kolonnen_og_retningen(self, tabell):
        """Kontrollpunktet og svar 8: «stigende (A til Å)» eller «synkende
        (Å til A)» for Retning, ikke «alfabetisk»."""
        valgt = self._side(tabell, "/?sorter=retning&orden=stigende")
        # Story 8.37c (spørsmål 9): «(Positiv først)» og «(Ingen først)».
        assert (
            'Retning<span class="skjult">, sortert stigende (Positiv først). Velg for synkende (Ingen først).</span>'
            in valgt
        )
        assert 'Retning<span class="skjult">, sorter stigende (Positiv først)</span>' in self._side(tabell, "/")
        assert "alfabetisk" not in valgt
        assert 'Endring<span class="skjult">, sorter synkende</span>' in valgt
        endring = self._side(tabell, "/?sorter=endring&orden=stigende")
        assert 'Endring<span class="skjult">, sortert stigende. Velg for synkende.</span>' in endring

    def test_linja_over_tabellen_bare_med_valg(self, tabell):
        """Svar 5. Ville feilet hvis linja sto også uten valg (S12)."""
        assert 'class="sortert"' not in self._side(tabell, "/")
        html = self._side(tabell, "/?sorter=signal&orden=stigende")
        assert (
            '<p class="sortert">Sortert på signalstyrke, stigende, i én liste. <a href="/#aksjetoppen">Standard rekkefølge</a></p>'
        ) in html
        assert html.index('<p class="sortert">') < html.index('<div class="tabellboks"')
        # Gjennomgangen (VG2): navnet for hver kolonne. Svar 9 sa «innenfor
        # hver del»; story 8.2a, e: «i én liste».
        for kolonne, navn in (("kurs", "sluttkurs"), ("endring", "endring")):
            html = self._side(tabell, f"/?sorter={kolonne}&orden=synkende")
            assert f'<p class="sortert">Sortert på {navn}, synkende, i én liste. ' in html, kolonne

    def test_linja_og_skjermleseren_sier_det_samme(self, tabell):
        """Svar 8 (BH1, ECH1): for Retning sier linja over tabellen det
        samme som teksten for skjermleseren, i begge retninger."""
        for orden, ord in (("stigende", "stigende (Positiv først)"), ("synkende", "synkende (Ingen først)")):
            html = self._side(tabell, f"/?sorter=retning&orden={orden}")
            # Story 8.2a, e: «i én liste», ikke «innenfor hver del».
            assert f'<p class="sortert">Sortert på retning, {ord}, i én liste. ' in html, orden
            assert f'Retning<span class="skjult">, sortert {ord}. ' in html, orden

    def test_vinkelen_peker_etter_retningen(self, tabell):
        """Gjennomgangen (VG1): den valgte kolonnen viser retningen som
        gjelder, og de andre retningen et klikk gir."""
        ned, opp = "M2.5 4.5 6 8l3.5-3.5", "M2.5 7.5 6 4l3.5 3.5"

        def vinkler(adresse):
            thead = self._side(tabell, adresse).split("<thead>", 1)[1].split("</thead>", 1)[0]
            return dict(re.findall(r'href="/\?sorter=(\w+)&amp;[^"]*">.*?<path d="([^"]+)"', thead))

        assert vinkler("/") == {"selskap": opp, "kurs": ned, "endring": ned, "signal": ned, "retning": opp}
        assert vinkler("/?sorter=endring&orden=synkende")["endring"] == ned
        assert vinkler("/?sorter=endring&orden=stigende")["endring"] == opp
        assert vinkler("/?sorter=retning&orden=synkende")["retning"] == ned

    def test_rad_uten_endring_sist_i_skilte_seg_ut(self, tabell, monkeypatch):
        """Gjennomgangen (BH14): en rad med vurdering, men bare én kursdag,
        står sist i «Skilte seg ut» i begge retninger. Story 8.2a, e: sist i
        den ene lista, foran radene uten data."""
        rader = serie([100.0])
        skriv_serie("ORK", rader, datetime.fromisoformat(HENTET), vurdert=False)
        skriv_vurdering(
            "ORK",
            rader[-1].dato,
            Vurdering(
                styrke=2,
                retning="Positiv",
                trend=1,
                bevegelse=1,
                interesse=0,
                slutt=100.0,
                justert_slutt=100.0,
                trend_avvik=0.0,
                dagens_endring=0.0,
                standardavvik=0.01,
                volumforhold=1.0,
            ),
        )
        for orden in ("synkende", "stigende"):
            liste, oevrige = _deler_i_rekkefoelge(self._side(tabell, f"/?sorter=endring&orden={orden}"))
            assert liste[-1] == "ORK" and len(liste) == 6 and oevrige == [], (orden, liste)

    def test_tre_av_tre_og_antallet_foelger_fr_102(self, tabell):
        """Svar 7: linja om 3 av 3 og «N av M aksjer» endres ikke av et klikk."""

        def topp(html):
            # Story 8.2b (gjennomgangen, BH7): valget «Alle / Min liste» over
            # tabellen beholder sorteringen, så det sammenlignes ikke.
            del_ = html.split('<div class="tabellboks"', 1)[0].split("<main>", 1)[1]
            del_ = re.sub(r'<div class="aksjetopp" id="aksjetoppen">.*?</nav>\s*</div>', "", del_, flags=re.DOTALL)
            # Story 8.11: filteret på signalet beholder også sorteringen.
            return re.sub(r'<nav class="signalfilter".*?</nav>', "", del_, flags=re.DOTALL)

        standard = topp(self._side(tabell, "/"))
        valgt = topp(self._side(tabell, "/?sorter=signal&orden=stigende"))
        assert valgt.split('<p class="sortert">', 1)[0].rstrip() == standard.rstrip()

    def test_tilbakelenken_paa_aksjesiden_gaar_til_standarden(self, tabell):
        """Svar 3. Story 8.41 (gruppens svar 08.12 kl. 17:44, spørsmål 1 og 2):
        svar 3 gjelder når aksjen åpnes direkte, og lenken har vinkelen foran
        navnet. Kom man fra en sortert tabell, følger sorteringen med tilbake."""
        html = self._side(tabell, "/aksje/KOG")
        assert '<a class="tilbake" href="/"><span aria-hidden="true">‹ </span>Markedsoversikt</a>' in html
        sortert = "/?sorter=signal&orden=stigende"
        html = self._side(tabell, "/aksje/KOG?fra=%2F%3Fsorter%3Dsignal%26orden%3Dstigende")
        assert '<a class="tilbake" href="/?sorter=signal&amp;orden=stigende">' in html, sortert
        # Knappen i stripa går alltid til standarden.
        assert '<a class="sideknapp" href="/" aria-current="true">' in html


class TestStory80dAksjesiden:
    """Story 8.0d, PR 3: aksjesiden etter del C og svarene 14.10 kl. 22:50."""

    def test_overskriften_med_markering_naar_aksjen_skilte_seg_ut(self, klient):
        """Beslutning 7 og designregler §3 (14.10). Ville feilet uten
        markeringen, eller med «skilte seg ut» under terskelen."""
        _lagret("KOG", 0.0, 1, 1, 0)
        _lagret("EQNR", 0.0, 1, 0, 0)
        kog = klient.get("/aksje/KOG").data.decode("utf-8")
        assert '<h1 class="overskrift">Kongsberg Gruppen <mark>skilte seg ut lørdag</mark></h1>' in kog
        eqnr = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert '<h1 class="overskrift">Equinor</h1>' in eqnr
        assert "skilte seg ut" not in _synlig(eqnr)
        assert "linear-gradient(transparent 60%, var(--lys-oransje) 60%)" in _regel(_stil(kog), "h1.overskrift mark")
        # Gjennomgangen (VG3): 3 av 3 er også over terskelen.
        _lagret("DNB", 0.0, 1, 1, 1)
        assert "<mark>skilte seg ut lørdag</mark>" in klient.get("/aksje/DNB").data.decode("utf-8")

    def test_merkene_over_h1_og_linja_under(self, klient):
        """Svar 18: ticker og bransje i merkene over h1, og «Oslo Børs ·
        dato» under."""
        _lagret("EQNR", 0.0, 1, 0, 0)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        merkene = html.index('<div class="merkene">')
        assert merkene < html.index("<h1") < html.index('<p class="meta">')
        assert re.search(
            r'<span class="merke">EQNR</span>\s*<span class="merke"><svg class="bransjesymbol"[^>]*aria-hidden="true"',
            html,
        )
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert re.search(rf'<p class="meta">Oslo Børs · {UKEDAG} 31\.10</p>', html)
        assert "data hentet" not in html

    def test_demo_boers_paa_aksjesiden_i_demoen(self, klient, monkeypatch):
        """Svar 18 og FR-411 (gjennomgangen, VG1)."""
        from demo import lag_demobase
        from lagring_sqlite import demo_sti

        sti = demo_sti()
        sti.parent.mkdir(parents=True, exist_ok=True)
        lag_demobase(sti, skriv=lambda *a: None)
        monkeypatch.setenv(app_modul.I_DEMO, "1")
        html = klient.get("/aksje/BRFE").data.decode("utf-8")
        assert re.search(rf'<p class="meta">Demo Børs · {UKEDAG} \d\d\.\d\d</p>', html)
        assert "Oslo Børs ·" not in html

    def test_endringen_er_det_fjerde_kortet_med_ukedagene(self, klient):
        """Plan 8 og svar 21. Ville feilet uten endringskortet."""
        _lagret("EQNR", 2.0, 1, 0, 0)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        kort = re.findall(r'<div class="noekkeltall[^"]*">\s*<span class="etikett">([A-Za-zæøå]+)', html)
        assert kort == ["Sluttkurs", "Endring", "Signalstyrke", "Retning"]
        endring = html.split('<div class="noekkeltall endring">', 1)[1].split("</div>", 1)[0]
        assert f'<span class="verdi opp">+2,00{NB}%</span>' in endring
        # Gjennomgangen (VG6): serien ender lørdag 31.10, og dagen før er
        # fredag. En nedgang er rød. Story 8.2b, b (U31): med datoene.
        assert "fra fredag 30.10 til lørdag 31.10" in endring
        _lagret("DNB", -2.0, 1, 0, 0)
        ned = klient.get("/aksje/DNB").data.decode("utf-8")
        assert f'<span class="verdi ned">-2,00{NB}%</span>' in ned

    def test_endringen_med_datoene_naar_en_boersdag_ligger_mellom(self, klient, monkeypatch):
        """Svar 29 (15.10, BH6 og ECH2): datoene ved ukedagene når det ligger
        en børsdag mellom de to kursradene. Fredag til mandag og en uke med
        bare stengte dager har ingen. Ville feilet med alltid ukedager,
        alltid datoer, eller kalenderdager i stedet for børsdager.

        Story 8.2b, b (U31, gruppens svar 03.11 kl. 22:01): kortet har nå
        alltid datoene, så de tre har dem."""
        monter(
            monkeypatch,
            snapshot(
                {
                    "EQNR": _med_siste(date(2026, 10, 2), date(2026, 10, 9)),
                    "DNB": _med_siste(date(2026, 10, 2), date(2026, 10, 5)),
                    "KOG": _med_siste(date(2026, 4, 1), date(2026, 4, 7)),
                }
            ),
        )
        assert _endringsforklaring(klient, "EQNR") == "fra fredag 02.10 til fredag 09.10"
        assert _endringsforklaring(klient, "DNB") == "fra fredag 02.10 til mandag 05.10"
        assert _endringsforklaring(klient, "KOG") == "fra onsdag 01.04 til tirsdag 07.04"

    def test_endringen_med_datoene_naar_kalenderen_ikke_dekker_dagene(self, klient, monkeypatch):
        """Svar 29: kan boersdag.py ikke avgjøre det (UtenforKalenderen),
        står datoene, og siden feiler ikke. Story 2.16: 2027 er i kalenderen, og
        endringen viser «fra … til …» uansett (gjennomgangen, VG2)."""
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2027, 1, 5, 12, 0, tzinfo=timezone.utc))
        monter(monkeypatch, snapshot({"EQNR": _med_siste(date(2026, 12, 30), date(2027, 1, 4))}))
        assert _endringsforklaring(klient, "EQNR") == "fra onsdag 30.12.2026 til mandag 04.01"

    def test_grensene_for_bevegelse_er_tallet_i_teksten(self, klient):
        """Svar 30 (15.10, ECH3): et standardavvik på 0,03 % står som 0,03
        både over skalaen og i teksten i kortet, ikke som 0,0."""
        _lagret("EQNR", 1.0, 0, 1, 0, standardavvik=0.0003)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        kort = html.split('aria-label="Bevegelse">', 1)[1].split("</section>", 1)[0]
        assert re.findall(r'<span class="grense"[^>]*>([^<]*)</span>', kort) == [f"-0,03{NB}%", f"+0,03{NB}%"]
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        assert f"mot vanlig sving på 0,03{NB}%" in kort
        assert "0,0" + NB not in kort
        # Gjennomgangen av svarene 15.10 (VG1): gjennom ruten med en måling
        # som må skilles fra grensen med tre desimaler.
        _lagret("DNB", 1.23, 0, 1, 0, standardavvik=0.01234)
        html = klient.get("/aksje/DNB").data.decode("utf-8")
        kort = html.split('aria-label="Bevegelse">', 1)[1].split("</section>", 1)[0]
        assert re.findall(r'<span class="grense"[^>]*>([^<]*)</span>', kort) == [f"-1,234{NB}%", f"+1,234{NB}%"]
        assert f"mot vanlig sving på 1,234{NB}%" in kort

    def test_signalstyrken_har_brikkene(self, klient):
        _lagret("EQNR", 0.0, 1, -1, 0)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        styrke = html.split('<span class="etikett">Signalstyrke', 1)[1].split("</div>", 1)[0]
        assert '<span class="sjekker stor">' in styrke
        assert re.findall(r'class="sjekk brikke ([a-z]+)"', styrke) == ["pluss", "minus", "null"]

    def test_sjekkene_staar_som_kort_foer_grafen(self, klient):
        """Del 5 og del G, mutant g: kortene med det grå feltet står foran
        grafen, og skalaen er skjult for skjermlesere."""
        _lagret("EQNR", 0.0, 1, 0, 0)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        # Gjennomgangen 11.12 (L8, AKF13): T, B og I er brikkene fra _brikker.html,
        # med verdien, som ordlista sier («brikken T +1»), ikke vanlig tekst.
        kort = re.findall(
            r'<section class="sjekkort[^"]*" aria-label="(\w+)">\s*<div class="topp">\s*'
            r'<span class="sjekker"><span class="sjekk brikke (\w+)"><abbr title="(\w+)">(\w)</abbr> ([+-]?\d)</span></span>',
            html,
        )
        assert kort == [
            ("Trend", "pluss", "trend", "T", "+1"),
            ("Bevegelse", "null", "bevegelse", "B", "0"),
            ("Interesse", "null", "interesse", "I", "0"),
        ], kort
        assert html.index('class="sjekkort') < html.index("<figure")
        skalaer = re.findall(r'<div class="skala"([^>]*)>(.*?)</div>', html, re.DOTALL)
        assert len(skalaer) == 3
        for attr, innhold in skalaer:
            assert 'aria-hidden="true"' in attr
            assert "gir 0" in innhold
            prikk = re.search(r'class="prikk [a-z]+" style="left: ([\d.]+)%;"', innhold)
            assert prikk and 0.0 <= float(prikk.group(1)) <= 100.0
            # Gjennomgangen (VG5): feltet er like bredt som avstanden mellom
            # grensene, og den lave grensen står til venstre.
            felt = re.search(r'class="felt" style="left: ([\d.]+)%; width: ([\d.]+)%;"', innhold)
            grenser = [float(x) for x in re.findall(r'class="grense" style="left: ([\d.]+)%;"', innhold)]
            assert grenser[0] < grenser[1]
            assert abs(float(felt.group(1)) + float(felt.group(2)) - grenser[1]) < 0.15
        # Prikken har fargen til resultatet i samme kort.
        for kort in re.findall(r'<section class="sjekkort.*?</section>', html, re.DOTALL):
            klasse = re.search(r'class="resultat fortegn ([a-z]+)"', kort).group(1)
            assert f'class="prikk {klasse}"' in kort

    def test_det_graa_feltet_har_fargen_fra_designreglene(self, klient):
        """Del 5 og mutant k: feltet #8A847A på sporet #F1EFEA (3,23:1)."""
        _lagret("EQNR", 0.0, 1, 0, 0)
        stil = _stil(klient.get("/aksje/EQNR").data.decode("utf-8"))
        assert re.search(r"--felt:\s*#8A847A", stil) and re.search(r"--spor:\s*#F1EFEA", stil)
        assert "var(--felt)" in _regel(stil, ".skala .felt")
        assert "#D9D5CB" not in stil.upper()

    def test_grafen_har_heltrukket_snitt_og_navnene_ved_enden(self, klient):
        """Del G, mutant b, og svar 19: ingen stiplet linje, ingen
        tegnforklaring, og navnene står i linjefargen."""
        _lagret("EQNR", 0.0, 1, 0, 0)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        stil = _stil(html)
        # Story 2.9c: stiplet bare for hovedindeksen (designregler §5), så
        # regelen for den tas ut før sjekken.
        stiplet = [
            v.strip()
            for v, innhold in re.findall(r"([^{}]+)\{([^}]*)\}", re.sub(r"/\*.*?\*/", "", stil, flags=re.DOTALL))
            if "dasharray" in innhold or "dashed" in innhold
        ]
        # Rettet 2026-11-14 (story 2.17, gruppens svar kl. 05:41-05:49): også
        # merket for en dag med signalet regnet i ettertid er stiplet, i
        # grafen, i historikken og overalt merket står (designregler §3 og §5).
        # Story 8.42 (gruppens svar 10.12 kl. 20:05): prøven av den stiplede
        # rammen i forklaringen over kalenderen (AK1) er stiplet som dagen.
        assert stiplet == [
            ".indekslinje",
            ".dagproeve.ettertid",
            ".signaldag.ettertid",
            ".ettertid-merke",
            "li.dag.ettertid",
        ], stiplet
        assert "stroke-dasharray" not in html.split("</head>", 1)[1]
        assert "stroke-width: 1.75" in _regel(stil, ".ma50linje")
        assert "stroke-width: 2.5" in _regel(stil, ".kurslinje")
        assert "tegnforklaring" not in html
        # Story 8.2b, b (U41): navnene begynner i feltet til høyre for enden.
        assert '<text class="linjenavn kurs" x=' in html
        assert '<text class="linjenavn snitt" x=' in html
        assert "var(--snitt)" in _regel(stil, ".linjenavn.snitt")
        # Story 8.42 (AK1, del 1): forklaringen over kalenderen har gruppens
        # setning «Stiplet ramme og «i ettertid»: …», så den tas ut her.
        assert "stipl" not in _synlig(re.sub(r'<ul class="dagforklaring".*?</ul>', "", html, flags=re.DOTALL)).lower()
        # Gjennomgangen 15.10 (VG4): prikken ved enden av kurslinja.
        assert '<circle class="sistepunkt"' in html
        # Gjennomgangen (VG4, BH5): etiketten sier hvilken linje som er hva,
        # med tykkelsen og ikke fargen.
        # Story 2.9c (gjennomgangen, ECH8): uten indeks sier etiketten det til slutt.
        assert re.search(
            # Story 8.42 (spørsmål 35, gruppens svar 11.12 kl. 20:20): «og splitt».
            r'aria-label="Kursutvikling for Equinor: den tykke linja er kursen justert for utbytte og splitt, '
            # Story 8.39 (spørsmål 11): «(Trend)», ikke «(sjekk 1)».
            r'og den tynne er \d+-dagers snitt \(Trend\)\. Hovedindeksen mangler for perioden"',
            html,
        )

    def test_tilbakelenken_er_markedsoversikt_uten_pil(self, klient):
        """Del C og mutant d. Story 8.41 (gruppens svar 08.12 kl. 17:44,
        spørsmål 1): regelen fra 13.10 er endret. Tilbakelenken har en vinkel,
        «‹», foran navnet, som forrige børsdag og forrige måned, skjult for
        skjermleseren. Pilene med skaft står fortsatt ikke på siden, og
        vinkelen står ikke andre steder øverst på siden. Navnet på testen
        står, fordi spesifikasjonen for 8.0d viser til det."""
        _lagret("EQNR", 0.0, 1, 0, 0)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert '<a class="tilbake" href="/"><span aria-hidden="true">‹ </span>Markedsoversikt</a>' in html
        assert not re.search(r"[←→›]", _synlig(html))
        toppen = _synlig(html.split("<main>", 1)[1].split('<h2 id="kursgrafen">', 1)[0])
        assert toppen.count("‹") == 1 and toppen.lstrip().startswith("‹ Markedsoversikt")

    def test_terskelen_i_overskriften_kommer_fra_parametre(self, klient, monkeypatch):
        """Gjennomgangen 15.10 (VG1): med terskel 3 skiller 2 av 3 seg ikke ut
        på aksjesiden heller, og 3 av 3 gjør det. Ville feilet hvis terskelen
        sto fast eller falt tilbake til standarden."""
        import dataclasses

        monkeypatch.setattr(app_modul, "STANDARD", dataclasses.replace(app_modul.STANDARD, terskel=3))
        _lagret("EQNR", 0.0, 1, 1, 0)
        _lagret("KOG", 0.0, 1, 1, 1)
        eqnr = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert '<h1 class="overskrift">Equinor</h1>' in eqnr
        assert "skilte seg ut" not in _synlig(eqnr)
        assert "<mark>skilte seg ut lørdag</mark>" in klient.get("/aksje/KOG").data.decode("utf-8")

    def test_hva_sjekken_maaler_og_regelen_kommer_fra_parametre(self, klient, monkeypatch):
        """Gjennomgangen 15.10 (VG2): kortene sier vinduene og grensene fra
        Parametre, i riktig kort. Ville feilet med faste tall, uten avsnittene
        eller med tekstene byttet mellom kortene."""
        import dataclasses

        from aksjedetalj import hva_den_maaler, regelen

        andre = dataclasses.replace(
            app_modul.STANDARD, ma_vindu=40, volatilitet_vindu=15, volum_vindu=25, noytralsone=0.03, volumfaktor=2.5
        )
        monkeypatch.setattr(app_modul, "STANDARD", andre)
        _lagret("EQNR", 0.0, 1, 0, 0)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        kortene = re.findall(r'<section class="sjekkort[^"]*" aria-label="(\w+)">(.*?)</section>', html, re.DOTALL)
        assert [navn for navn, _ in kortene] == ["Trend", "Bevegelse", "Interesse"]
        for navn, innhold in kortene:
            assert f'<p class="maaler">{hva_den_maaler(navn, andre)}</p>' in innhold, navn
            assert f'<p class="regel">{regelen(navn, andre)}</p>' in innhold, navn
        trend, bevegelse, interesse = (innhold for _, innhold in kortene)
        assert "de siste 40 børsdagene" in trend and f"Mer enn 3{NB}% over snittet gir +1" in trend
        assert "de siste 15 børsdagene" in bevegelse
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        assert "de siste 25 børsdagene" in interesse and "Mer enn 2,5 ganger det vanlige" in interesse

    def test_endringen_uten_farge_naar_den_vises_som_null_og_strek_uten_dagen_foer(self, klient, monkeypatch):
        """Gjennomgangen 15.10 (VG3): en endring som vises som 0,00 % har
        ingen farge, som i oversikten, og med én kursdag står «–» uten
        «fra … til …»."""
        _lagret("EQNR", 0.003, 1, 0, 0)
        endring = (
            klient.get("/aksje/EQNR")
            .data.decode("utf-8")
            .split('<div class="noekkeltall endring">', 1)[1]
            .split("</div>", 1)[0]
        )
        assert re.search(rf'<span class="verdi\s*">0,00{NB}%</span>', endring)
        monter(monkeypatch, snapshot({"DNB": serie([100.0])}))
        html = klient.get("/aksje/DNB").data.decode("utf-8")
        en_dag = html.split('<div class="noekkeltall endring">', 1)[1].split("</div>", 1)[0]
        assert '<span class="verdi ">–</span>' in en_dag
        assert "fra " not in en_dag


# Story 2.9 (FR-104): hovedindeksen over tabellen. Tallene er testet i
# tests/test_hovedindeks.py, og her siden.

FREDAG_09_10 = date(2026, 10, 9)
TORSDAG_08_10 = date(2026, 10, 8)


def _boersdager_til(siste: date, antall: int) -> list[date]:
    from boersdag import er_boersdag

    dager, dag = [], siste
    while len(dager) < antall:
        if er_boersdag(dag):
            dager.append(dag)
        dag -= timedelta(days=1)
    return sorted(dager)


def _aksjeserie(siste: date, endring: float) -> list[Kursrad]:
    """60 boersdager med kurs 100, og siste dag endringen i prosent."""
    dager = _boersdager_til(siste, 61)
    kurser = [100.0] * 60 + [round(100.0 * (1 + endring / 100), 4)]
    return [Kursrad(dato=d, slutt=k, justert_slutt=k, volum=1000) for d, k in zip(dager, kurser)]


def _legg_inn_indeks(rader: list[Kursrad], symbol: str = "OSEBX") -> None:
    from lagring_sqlite import SqliteIndekslager

    tilkobling = aapne_base(lagring_sqlite.BASE_STI)
    try:
        SqliteIndekslager(tilkobling).erstatt_serie(symbol, rader, datetime.fromisoformat(HENTET))
    finally:
        tilkobling.close()


def _indeks(datoer_og_verdier) -> list[Kursrad]:
    return [Kursrad(dato=d, slutt=v, justert_slutt=v, volum=0) for d, v in datoer_og_verdier]


def _delen(html: str) -> str:
    return html.split('<section class="hovedindeks"', 1)[1].split("</section>", 1)[0]


class TestHovedindeksenPaaForsiden:
    """Kontrollen under story 2.9, paa siden. Mutantene staar i spesifikasjonen 2.9."""

    def _to_aksjer(self, siste=FREDAG_09_10):
        skriv_serie("EQNR", _aksjeserie(siste, 2.0), datetime.fromisoformat(HENTET))
        skriv_serie("DNB", _aksjeserie(siste, -1.0), datetime.fromisoformat(HENTET))

    def test_verdien_endringen_og_x_av_n_med_en_kortere_liste(self, klient):
        """To av 15 har kurs fredag, og de andre navngis. Ville feilet med N
        som et fast 15."""
        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        html = klient.get("/").data.decode("utf-8")
        delen = _delen(html)
        tekst = _synlig(delen)
        assert "Hovedindeksen OSEBX" in tekst
        assert "1\u00a0005,00" in tekst and "+0,50\u00a0%" in tekst
        # Gjennomgangen, VG1: fargen forsterker fortegnet, som i tabellen.
        assert '<span class="indeksendring opp">+0,50\u00a0%</span>' in delen
        assert "1 av 2 gikk bedre enn indeksen." in tekst
        assert "Ikke med, uten kurs 09.10:" in tekst and "Kongsberg Gruppen" in tekst
        # Story 2.9b: søylene står under, så bare linja «Ikke med» leses.
        assert "Equinor" not in _synlig(re.search(r'<p class="uten">(.*?)</p>', delen).group(1))
        # Samme dag som tabellen, saa ingen dato ved verdien.
        assert 'class="indeksdato"' not in delen

    def test_delen_staar_mellom_innledningen_og_tabellen(self, klient):
        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        html = klient.get("/").data.decode("utf-8")
        assert html.index('class="slik-leser"') < html.index('class="hovedindeks"') < html.index('class="tabellboks"')

    def test_tabellen_har_fortsatt_fem_kolonner(self, klient):
        """FR-101: indeksen er ingen kolonne."""
        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        html = klient.get("/").data.decode("utf-8")
        thead = html.split("<thead>", 1)[1].split("</thead>", 1)[0]
        assert thead.count("<th") == 5

    def test_en_indeks_en_dag_bak_tabellen_sier_at_kursen_mangler(self, klient):
        """Fram til 8.17a viste delen indeksen paa sin egen dato, torsdag, med
        datoen ved verdien. Gruppens svar 30.10 kl. 12:21 (e): hele delen
        foelger tabellens dag, fredag, og mangler indeksen kurs den dagen,
        staar det der tallet ellers staar. Ville feilet hvis verdien,
        endringen eller \u00abx av N\u00bb var for torsdag."""
        self._to_aksjer()
        _legg_inn_indeks(_indeks([(date(2026, 10, 7), 1000.0), (TORSDAG_08_10, 990.0)]))
        delen = _delen(klient.get("/").data.decode("utf-8"))
        assert '<p class="indekstall"><span class="mangler-kurs">Indeksen har ingen kurs 09.10.</span></p>' in delen
        assert 'class="indeksverdi"' not in delen and 'class="indeksendring' not in delen
        assert "gikk bedre enn indeksen" not in _synlig(delen)

    def test_et_hull_foer_indeksens_dato_gir_ingen_endring(self, klient):
        """Torsdag mangler i indeksen. Ville feilet med endringen mot forrige rad."""
        self._to_aksjer()
        _legg_inn_indeks(_indeks([(date(2026, 10, 7), 1000.0), (FREDAG_09_10, 1005.0)]))
        # Story 2.9b: søylene for aksjene står under og har prosent, så bare
        # delen over søylene leses for indeksen.
        tekst = _synlig(_delen(klient.get("/").data.decode("utf-8")).split('<figure class="soeyler">', 1)[0])
        assert "Endringen vises ikke: indeksen mangler børsdagen før." in tekst
        assert "gikk bedre" not in tekst and "%" not in tekst

    def test_uten_indeks_sier_siden_det_og_tabellen_vises(self, klient):
        """NFR-03. Ville feilet hvis siden feilet eller skjulte tabellen."""
        self._to_aksjer()
        svar = klient.get("/")
        html = svar.data.decode("utf-8")
        assert svar.status_code == 200
        assert "Hovedindeksen er ikke hentet ennå." in _synlig(_delen(html))
        assert "Equinor" in html.split('class="tabellboks"', 1)[1]

    def test_en_indeks_som_ikke_kan_leses_stopper_ikke_siden(self, klient, monkeypatch):
        import sqlite3

        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))

        def feiler(_self):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(lagring_sqlite.SqliteIndekslager, "symboler", feiler)
        svar = klient.get("/")
        html = svar.data.decode("utf-8")
        assert svar.status_code == 200
        assert "Hovedindeksen kunne ikke leses." in _synlig(_delen(html))
        assert "Equinor" in html.split('class="tabellboks"', 1)[1]

    def test_fargen_foelger_endringen_slik_den_vises_og_ingen_piler(self, klient):
        """-0,004 % vises som 0,00 % uten farge, som i tabellen (story 8.0).
        Pilene er bare for retning (FR-103)."""
        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 999.96)]))
        delen = _delen(klient.get("/").data.decode("utf-8"))
        assert '<span class="indeksendring">0,00\u00a0%</span>' in delen
        assert not any(pil in delen for pil in "↑↓↔")

    def test_delen_bryter_linjene_paa_smal_skjerm(self, klient):
        """390 px: linjene i delen brytes, og ingen regel for delen har en
        fast bredde eller hindrer at linjene brytes (gjennomgangen, BH16)."""
        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        stil = _stil(klient.get("/").data.decode("utf-8"))
        assert "flex-wrap: wrap" in _regel(stil, "section.hovedindeks .indekstall")
        assert "flex-wrap: wrap" in _regel(stil, "section.hovedindeks h2")
        regler = re.findall(r"(section\.hovedindeks[^{]*)\{([^}]*)\}", stil)
        assert len(regler) >= 8, regler
        for velger, innhold in regler:
            assert not re.search(r"(^|[;\s])(min-)?width\s*:", innhold), velger
            assert "nowrap" not in innhold, velger

    def test_en_rad_som_ikke_kan_tolkes_stopper_ikke_siden(self, klient, monkeypatch):
        """Gjennomgangen, ECH1 og ECH5: en ValueError fra en rad i indeksen
        gir «kunne ikke leses», ikke 500 (NFR-03). Ville feilet med bare
        BASEFEIL i _hovedindeks."""
        from kursdata import UgyldigKursrad

        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))

        def feiler(_self, _symbol):
            raise UgyldigKursrad("slutt er ikke et tall")

        monkeypatch.setattr(lagring_sqlite.SqliteIndekslager, "serie", feiler)
        svar = klient.get("/")
        assert svar.status_code == 200
        assert "Hovedindeksen kunne ikke leses." in _synlig(_delen(svar.data.decode("utf-8")))

    def test_hovedindeksen_vises_foran_en_annen_indeks(self, klient):
        """Gjennomgangen, BH13: har basen OSEBX og en annen indeks som er
        hentet senere, viser forsiden OSEBX."""
        from indeksdata import HOVEDINDEKS, Indeks
        from lagring_sqlite import SqliteIndekslager

        self._to_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        annen = Indeks("OBX", "OBX.OL", "OBX")
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            SqliteIndekslager(tilkobling, (HOVEDINDEKS, annen)).erstatt_serie(
                "OBX", _indeks([(FREDAG_09_10, 1200.0)]), datetime.fromisoformat(HENTET) + timedelta(hours=1)
            )
        finally:
            tilkobling.close()
        tekst = _synlig(_delen(klient.get("/").data.decode("utf-8")))
        assert "Hovedindeksen OSEBX" in tekst and "OBX " not in tekst


def _soeylene(html: str) -> str:
    return _delen(html).split('<figure class="soeyler">', 1)[1].split("</figure>", 1)[0]


def _stolpene(figur: str) -> list[tuple[str, str]]:
    """(fargeklassen, stilen) for hver stolpe, fra venstre. Gruppens svar
    04.11 kl. 09:58: stolpen har også «lys» eller «sterk», som
    test_soeylene_er_lyse_og_moerke i test_funnene_8_2b.py prøver."""
    return re.findall(r'<span class="stolpe (\w+) (?:lys|sterk)" style="([^"]*)">', figur)


def _tickerne(figur: str) -> list[str]:
    return re.findall(r'<span class="ticker">([^<]+)</span>', figur)


class TestSoeylenePaaForsiden:
    """Story 2.9b (FR-105): kontrollen under storyen i epics.md, på siden.
    Mutantene står i spesifikasjonen 2.9b."""

    def _tre_aksjer(self):
        hentet = datetime.fromisoformat(HENTET)
        skriv_serie("EQNR", _aksjeserie(FREDAG_09_10, 2.0), hentet)
        skriv_serie("DNB", _aksjeserie(FREDAG_09_10, -1.0), hentet)
        skriv_serie("NHY", _aksjeserie(FREDAG_09_10, 0.001), hentet)

    def test_en_soeyle_per_aksje_med_kurs_fra_stoerst_fall(self, klient):
        """Tre av 15 har kurs fredag. Ville feilet med et fast antall 15 i
        teksten for skjermleser (mutant S1), eller med en annen rekkefølge
        (mutant S2)."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        figur = _soeylene(klient.get("/").data.decode("utf-8"))
        assert _tickerne(figur) == ["DNB", "NHY", "EQNR"]
        assert "Søyler for 3 aksjer 09.10, fra størst fall til størst stigning." in _synlig(figur)
        assert (
            # Story 8.2b, a (U26): søylene har sitt eget «?» i overskriften.
            '<figcaption class="soeyletittel">Dagens endring per aksje, med indeksen som stiplet linje '
            '<button type="button" class="hjelpeknapp" popovertarget="hjelp-soeylene"' in figur
        )

    def test_fargen_foelger_endringen_slik_den_vises(self, klient):
        """+0,001 % vises som 0,00 % og får ingen farge og ingen lengde, som i
        tabellen (gjennomgangen, BH7). Den største endringen fyller halve
        feltet, fra null-linja."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        figur = _soeylene(klient.get("/").data.decode("utf-8"))
        assert _stolpene(figur) == [
            ("ned", "top: 50%; height: 25.00%;"),
            ("null", "bottom: 50%; height: 0.00%;"),
            ("opp", "bottom: 50%; height: 50.00%;"),
        ]

    @pytest.mark.parametrize(
        ("slutt", "klasse", "tekst"),
        [(1005.0, "opp", "+0,50 %"), (990.0, "ned", "-1,00 %"), (999.96, "null", "0,00 %")],
    )
    def test_den_stiplede_linja_er_groenn_naar_indeksen_steg_og_roed_naar_den_falt(self, klient, slutt, klasse, tekst):
        """Ville feilet med feil farge på linja (mutant S3). 0,00 % gir
        ingen farge, som endringen ved indeksen."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, slutt)]))
        html = klient.get("/").data.decode("utf-8")
        figur = _soeylene(html)
        assert re.findall(r'<span class="indekslinje (\w+)"', figur) == [klasse]
        assert f"Indeksen, den stiplede linja: {tekst}." in _synlig(figur)
        stil = _stil(html)
        assert "dashed" in _regel(stil, ".soeyler .indekslinje")
        # Gjennomgangen (BH11, ECH4): linja står midt på verdien, også ved
        # kanten av feltet.
        assert "margin-top: -1px" in _regel(stil, ".soeyler .indekslinje")
        # Gjennomgangen (VG3): fargene på søylene.
        assert "var(--dempet)" in _regel(stil, ".soeyler .stolpe")
        # Gruppens svar 04.11 kl. 09:58: lys under 2 %, mørk fra 2 %.
        assert "var(--soeyle-lys-opp)" in _regel(stil, ".soeyler .stolpe.opp")
        assert "var(--soeyle-lys-ned)" in _regel(stil, ".soeyler .stolpe.ned")
        assert "var(--opp)" in _regel(stil, ".soeyler .stolpe.opp.sterk")
        assert "var(--ned)" in _regel(stil, ".soeyler .stolpe.ned.sterk")
        assert "var(--opp)" in _regel(stil, ".soeyler .indekslinje.opp")
        assert "var(--ned)" in _regel(stil, ".soeyler .indekslinje.ned")

    def test_uten_endring_for_indeksen_ingen_linje_og_siden_sier_det(self, klient):
        """Torsdag mangler i indeksen: søylene står, uten linje."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(date(2026, 10, 7), 1000.0), (FREDAG_09_10, 1005.0)]))
        figur = _soeylene(klient.get("/").data.decode("utf-8"))
        assert "indekslinje" not in figur and len(_stolpene(figur)) == 3
        assert "Ingen stiplet linje: indeksen har ingen endring for dagen." in _synlig(figur)
        # Gruppens svar 04.11 kl. 22:23, 2 (VG5): lenken står også uten linja.
        assert 'class="til-boersometer" href="/boersometer?periode=siste"' in figur and "Stiplet linje" not in figur
        # Gjennomgangen (BH17): delen over søylene har ingen prosent, og
        # ingenting står etter søylene.
        html = klient.get("/").data.decode("utf-8")
        assert "%" not in _synlig(_delen(html).split('<figure class="soeyler">', 1)[0])
        assert _synlig(_delen(html).split("</figure>", 1)[1]).strip() == ""

    def test_skjermleseren_faar_alle_tallene(self, klient):
        """Søylene er skjult for skjermleser, og lista har navn, ticker,
        bransje og endring for hver, og indeksens endring."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        figur = _soeylene(klient.get("/").data.decode("utf-8"))
        # Story 8.2a, c (U20): søylene er skjult, symbolene over er lenker.
        assert '<div class="felt" aria-hidden="true">' in figur
        liste = figur.split('<ol class="skjult">', 1)[1].split("</ol>", 1)[0]
        # Gjennomgangen (BH9): lista har én linje per aksje, og overskriften og
        # indeksen står utenfor.
        assert liste.count("<li>") == 3
        for linje in (
            "(DNB, Finans): -1,00\u00a0%.",
            "(NHY, Materialer): 0,00\u00a0%.",
            "Equinor (EQNR, Energi): +2,00\u00a0%.",
        ):
            assert linje in _synlig(liste), (linje, liste)
        assert '<p class="skjult">Indeksen, den stiplede linja: +0,50\u00a0%.</p>' in figur
        assert '<p class="skjult">Søyler for 3 aksjer 09.10, fra størst fall til størst stigning.</p>' in figur

    def test_bransjesymbolet_fra_malen_over_tickeren(self, klient):
        """Symbolet ligger i malen (_bransjer.html) og hentes ikke fra nettet."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        figur = _soeylene(klient.get("/").data.decode("utf-8"))
        # Story 8.2a, c (U20): etiketten er en lenke til aksjesiden.
        etiketter = re.findall(r'<a class="etikett[^"]*"[^>]*>(.*?)<span class="ticker">', figur, re.DOTALL)
        assert len(etiketter) == 3
        assert all(e.startswith('<svg class="bransjesymbol"') for e in etiketter)
        assert "http" not in figur

    def test_en_aksje_uten_rad_foer_dagen_navngis_under_soeylene(self, klient):
        hentet = datetime.fromisoformat(HENTET)
        self._tre_aksjer()
        skriv_serie("YAR", [Kursrad(dato=FREDAG_09_10, slutt=300.0, justert_slutt=300.0, volum=1000)], hentet)
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        figur = _soeylene(klient.get("/").data.decode("utf-8"))
        assert "YAR" not in _tickerne(figur)
        assert re.search(r"Uten søyle, mangler kursen dagen før: Yara[^.]*\.", _synlig(figur)), _synlig(figur)

    def test_soeylene_er_for_tabellens_dag(self, klient):
        """Indeksen står på torsdag med en endring, og aksjene har kurs
        fredag også. Fram til 8.17a var søylene for indeksens dato, torsdag.
        Gruppens svar 30.10 kl. 10:45 (VG5): søylene følger tabellens dag,
        fredag, med DNB ned, NHY 0,00 % og EQNR opp, og over søylene står
        det at indeksen ikke har kurs fredag, så det er ingen linje."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(date(2026, 10, 7), 1000.0), (TORSDAG_08_10, 990.0)]))
        figur = _soeylene(klient.get("/").data.decode("utf-8"))
        assert [k for k, _ in _stolpene(figur)] == ["ned", "null", "opp"]
        # Gjennomgangen 30.10 (ECH3): søylene gjelder tabellens dag, så
        # overskriften har ingen egen dato. Indeksens dato står ved indeksen.
        assert (
            '<figcaption class="soeyletittel">Dagens endring per aksje '
            '<button type="button" class="hjelpeknapp" popovertarget="hjelp-soeylene"' in figur
        )
        assert "Indeksen har ingen kurs 09.10, så det er ingen stiplet linje." in figur
        assert 'class="indekslinje' not in figur

    def test_ved_390_px_deler_soeylene_bredden_uten_fast_bredde(self, klient):
        """Ved 390 px ruller ikke siden sideveis. Søylene og etikettene deler
        bredden likt, tickeren står loddrett, og ingen regel for søylene har
        en fast bredde utenom bransjesymbolet. 15 symboler på 14 px med 2 px
        mellom får plass i kortet: 390 - 2 × 16 (kanten av siden) - 2 × 22
        (kortet) - 2 (rammen) = 312 px."""
        self._tre_aksjer()
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        stil = _stil(klient.get("/").data.decode("utf-8"))
        for velger in (".soeyler .etikett", ".soeyler .spor"):
            regel = _regel(stil, velger)
            assert "flex: 1 1 0" in regel and "min-width: 0" in regel, velger
        assert "writing-mode: vertical-rl" in _regel(stil, ".soeyler .ticker")
        regler = re.findall(r"((?:figure)?\.soeyler[^{]*)\{([^}]*)\}", stil)
        assert len(regler) >= 15, regler
        for velger, innhold in regler:
            bredder = re.findall(r"(?:^|[;\s])(?:min-|max-)?width\s*:\s*([^;]+)", innhold)
            if "bransjesymbol" in velger:
                assert [b.strip() for b in bredder] in ([], ["14px", "100%"]), velger
            elif "linjeprove" in velger:
                # Story 8.2b, a (U57): biten av linja i forklaringen under
                # søylene, som brytes for seg.
                assert [b.strip() for b in bredder] in ([], ["28px"]), velger
            elif "fargeprove" in velger:
                # Gruppens svar 04.11 kl. 09:58: biten av en lys og en mørk
                # søyle i forklaringen, som brytes for seg som linjeprove.
                assert [b.strip() for b in bredder] in ([], ["10px"]), velger
            else:
                assert all(b.strip() == "0" for b in bredder), (velger, bredder)
            assert "nowrap" not in innhold, velger
        # Gjennomgangen (BH5, ECH9, VG4): tallene leses fra stilen.
        side = int(re.search(r"padding: \S+ (\d+)px", _regel(stil, "main")).group(1))
        kort = re.search(r"padding: \d+px (\d+)px", _regel(stil, "section.hovedindeks")).group(1)
        ramme = re.search(r"border: (\d+)px", _regel(stil, "section.hovedindeks")).group(1)
        mellom = re.search(r"gap: (\d+)px", _regel(stil, ".soeyler .etiketter, .soeyler .felt")).group(1)
        symbol = re.search(r"width: (\d+)px", _regel(stil, ".soeyler .etikett .bransjesymbol")).group(1)
        plass = 390 - 2 * side - 2 * int(kort) - 2 * int(ramme)
        assert (side, plass) == (16, 312)
        assert 15 * int(symbol) + 14 * int(mellom) <= plass
        # Gjennomgangen (BH4): med flere enn 15 aksjer krymper symbolet.
        assert "max-width: 100%" in _regel(stil, ".soeyler .etikett .bransjesymbol")

    def test_ingen_aksje_med_rad_foer_dagen_navngis_uten_soeyler(self, klient):
        """Gjennomgangen (BH3, VG5, VG6): alle med kurs fredag mangler kursen
        torsdag. Ville feilet hvis figuren falt bort, så de ikke ble navngitt,
        eller hvis teksten om søylene sto bak «?» uten søyler."""
        hentet = datetime.fromisoformat(HENTET)
        skriv_serie("YAR", [Kursrad(dato=FREDAG_09_10, slutt=300.0, justert_slutt=300.0, volum=1000)], hentet)
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        html = klient.get("/").data.decode("utf-8")
        figur = _soeylene(html)
        assert _stolpene(figur) == [] and "Søyler for" not in figur
        assert re.search(r"Uten søyle, mangler kursen dagen før: Yara[^.]*\.", _synlig(figur))
        vinduet = html.split('<div id="hjelp-hovedindeks"', 1)[1].split('<div id="hjelp-', 1)[0]
        assert "Hovedindeksen:" in vinduet and "Søylene:" not in vinduet


def _punktene(html: str, klasse: str) -> list[tuple[float, float]]:
    treff = re.search(rf'<polyline class="{klasse}" points="([^"]*)">', html)
    if not treff:
        return []
    return [tuple(float(t) for t in par.split(",")) for par in treff.group(1).split()]


# Ordene vakten under grafen ser etter (NFR-06). Gruppens svar 11.12 kl. 11:20,
# steg 2: «bør» som eget ord, så «børsdagene» ikke stoppes.
RAADSORD_VED_GRAFEN = (r"kjøp", r"selg", r"\bbør\b")


def raadsord_ved_grafen(tekst: str) -> list[str]:
    """Mønstrene fra RAADSORD_VED_GRAFEN som treffer teksten."""
    return [ord_ for ord_ in RAADSORD_VED_GRAFEN if re.search(ord_, tekst, re.IGNORECASE)]


class TestVaktenVedGrafen:
    """Story 8.42, gruppens svar 11.12 kl. 11:20, steg 2: «bør» skal treffe som
    eget ord, ikke inne i «børsdagene», og vakten stopper fortsatt et råd."""

    def test_boersdagene_er_ikke_et_raad(self):
        """Ville feilet med «bør» som del av et ord, som før 11.12."""
        assert raadsord_ved_grafen("Den mørke streken er vanlig volum de 20 børsdagene før.") == []
        assert raadsord_ved_grafen("Børsdagene før") == []

    @pytest.mark.parametrize("raad", ["Du bør handle nå.", "bør handle", "Bør du vente?", "Det bør."])
    def test_et_raad_stoppes_fortsatt(self, raad):
        """Ville feilet hvis vakten sluttet å se «bør» som eget ord."""
        assert raadsord_ved_grafen(raad)


class TestIndekslinjaPaaAksjesiden:
    """Story 2.9c: hovedindeksen som stiplet linje i kursgrafen. Kontrollen
    under storyen i epics.md, på siden. Mutantene står i spesifikasjonen 2.9c."""

    def _aksjen(self):
        skriv_serie("EQNR", _aksjeserie(FREDAG_09_10, 2.0), datetime.fromisoformat(HENTET))

    def _indeksen(self, foer: int = 0):
        """Indeksen for de 61 dagene i aksjens serie, og foer dager til foran."""
        dager = _boersdager_til(FREDAG_09_10, 61 + foer)
        _legg_inn_indeks(_indeks([(d, 1000.0 + 10 * i) for i, d in enumerate(dager)]))

    def test_linja_starter_paa_aksjens_kurs(self, klient):
        """Ville feilet hvis indeksen ble tegnet i sine egne poeng (mutant
        C1): første punkt på den stiplede linja er første punkt på kurslinja."""
        self._aksjen()
        self._indeksen()
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        indeks, kurs = _punktene(html, "indekslinje"), _punktene(html, "kurslinje")
        assert len(indeks) == len(kurs) == 61
        assert indeks[0] == kurs[0]
        # Indeksen stiger hele veien og aksjen står stille: linja går opp.
        assert indeks[-1][1] < indeks[0][1]

    def test_startdagen_er_grafens_foerste_dag(self, klient):
        """Indeksen har 20 dager før grafen. Ville feilet med indeksens
        første dag som startdag (mutant C2)."""
        self._aksjen()
        self._indeksen(foer=20)
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert _punktene(html, "indekslinje")[0] == _punktene(html, "kurslinje")[0]

    def test_teksten_sier_hva_linja_er_uten_raad(self, klient):
        self._aksjen()
        self._indeksen()
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        start = _boersdager_til(FREDAG_09_10, 61)[0].strftime("%d.%m")
        tekst = _synlig(html.split("<figcaption>", 1)[1].split("</figcaption>", 1)[0])
        # Story 8.42, tillegg D (gruppens svar 11.12 kl. 17:45): raden for
        # indeksen i «Mer om grafen», med symbolet og startdagen for
        # skjermleser, og linja øverst om kursen.
        assert (
            # Gjennomgangen 11.12 av 8.42 (T2, spørsmål 39): fra første dag i grafen (FR-202).
            "Hovedindeksen, regnet om så den starter på aksjens kurs den første dagen i grafen. "
            "Over den stiplede = bedre enn indeksen." in tekst
        )
        assert f"Indeksen er OSEBX, og den starter på aksjens kurs {start}." in tekst
        # Gjennomgangen (BH3, VG7): tre linjer, ikke «Begge linjene».
        assert "Begge linjene" not in tekst
        assert "Kursen og snittet bruker den samme kursen, justert for utbytte og splitt." in tekst
        etikett = re.search(r'<svg class="graf"[^>]*aria-label="([^"]*)"', html).group(1)
        assert f"Den stiplede er hovedindeksen OSEBX, regnet om så den starter på aksjens kurs {start}" in etikett
        assert raadsord_ved_grafen(tekst) == [] and raadsord_ved_grafen(etikett) == []

    def test_uten_indeks_ingen_linje_og_grafen_sier_det(self, klient):
        """Ville feilet hvis en linje ble tegnet uten indeks (mutant C3)."""
        self._aksjen()
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert 'class="indekslinje"' not in html.split("</head>", 1)[1]
        assert "Hovedindeksen mangler for perioden, så den er ikke tegnet." in _synlig(html)
        assert "stiplede" not in re.search(r'<svg class="graf"[^>]*aria-label="([^"]*)"', html).group(1)

    def test_en_indeks_med_en_dag_i_grafen_gir_ingen_linje(self, klient):
        self._aksjen()
        _legg_inn_indeks(_indeks([(FREDAG_09_10, 1000.0)]))
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert _punktene(html, "indekslinje") == []
        assert "Hovedindeksen mangler for perioden, så den er ikke tegnet." in _synlig(html)

    def test_en_indeks_som_ikke_kan_leses_stopper_ikke_siden(self, klient, monkeypatch):
        """NFR-03: grafen vises uten linja, og siden sier hvorfor."""
        import sqlite3

        self._aksjen()
        self._indeksen()

        def feiler(_self):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(lagring_sqlite.SqliteIndekslager, "symboler", feiler)
        svar = klient.get("/aksje/EQNR")
        html = svar.data.decode("utf-8")
        assert svar.status_code == 200
        assert _punktene(html, "kurslinje") and not _punktene(html, "indekslinje")
        assert "Hovedindeksen kunne ikke leses, så den er ikke tegnet." in _synlig(html)

    def test_linja_er_stiplet_og_tynnere_enn_kursen(self, klient):
        self._aksjen()
        self._indeksen()
        stil = _stil(klient.get("/aksje/EQNR").data.decode("utf-8"))
        regel = _regel(stil, ".indekslinje")
        assert "stroke-dasharray: 6 4" in regel and "stroke: var(--dempet)" in regel
        assert "stroke-width: 1.5" in regel

    def test_ved_390_px_skaleres_grafen_med_linja(self, klient):
        """Grafen er en SVG med viewBox og bredde 100 %, så den stiplede linja
        skaleres med kurslinja. Testen leser bare stilen og SVG-en. At siden
        ikke ruller sideveis ved 390 px, er ikke målt i en nettleser
        (gjennomgangen, VG5)."""
        self._aksjen()
        self._indeksen()
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert "width: 100%" in _regel(_stil(html), "svg.graf")
        assert re.search(r'<svg class="graf" viewBox="0 0 \d+ \d+"', html)
        assert 'width="' not in html.split('<svg class="graf"', 1)[1].split(">", 1)[0]

    def test_en_indeks_uten_grafens_foerste_dag_starter_paa_den_neste(self, klient):
        """Gjennomgangen (BH4, ECH1, VG1): indeksen mangler grafens første dag.
        Linja starter på aksjens kurs den andre dagen, og datoen i teksten er
        den dagen."""
        self._aksjen()
        dager = _boersdager_til(FREDAG_09_10, 61)
        _legg_inn_indeks(_indeks([(d, 1000.0 + 10 * i) for i, d in enumerate(dager) if i > 0]))
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        indeks, kurs = _punktene(html, "indekslinje"), _punktene(html, "kurslinje")
        assert len(indeks) == 60 and indeks[0] == kurs[1]
        assert f"starter på aksjens kurs {dager[1].strftime('%d.%m')}." in _synlig(html)
        # Gjennomgangen 11.12 av 8.42 (T2, spørsmål 39): raden sier dagen indeksen
        # starter, ikke «den første dagen i grafen», når indeksen mangler den.
        assert f"starter på aksjens kurs {dager[1].strftime('%d.%m')}. Over den stiplede" in _synlig(html)
        assert "den første dagen i grafen" not in _synlig(html)

    def test_indeksen_som_slutter_foer_aksjen_sier_det(self, klient):
        """Gjennomgangen (BH9, ECH5): indeksen mangler de to siste dagene.
        Ville feilet uten setningen om hvor indeksen slutter."""
        self._aksjen()
        dager = _boersdager_til(FREDAG_09_10, 61)
        _legg_inn_indeks(_indeks([(d, 1000.0 + 10 * i) for i, d in enumerate(dager[:-2])]))
        tekst = _synlig(klient.get("/aksje/EQNR").data.decode("utf-8"))
        assert f"Indeksen går bare til {dager[-3].strftime('%d.%m')}." in tekst

    def test_hjelpen_for_linja_ogsaa_uten_snitt(self, klient):
        """Gjennomgangen (BH11, ECH4, VG8): 20 dager er for kort for snittet.
        «?» står ved grafen og har bare teksten om den stiplede linja. Ville
        feilet hvis hjelpen krevde sjekkene eller snittet."""
        dager = _boersdager_til(FREDAG_09_10, 20)
        skriv_serie(
            "EQNR",
            [Kursrad(dato=d, slutt=100.0, justert_slutt=100.0, volum=1000) for d in dager],
            datetime.fromisoformat(HENTET),
        )
        _legg_inn_indeks(_indeks([(d, 1000.0 + i) for i, d in enumerate(dager)]))
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert 'popovertarget="hjelp-graf"' in html
        vinduet = html.split('<div id="hjelp-graf"', 1)[1].split('<div id="hjelp-', 1)[0]
        # Story 8.20a (del E): én tekst om grafen, og uten snittet sier den
        # bare kurslinja.
        assert "Den stiplede er hovedindeksen" in vinduet and "den tynne snittet" not in vinduet

    @pytest.mark.parametrize("metode", ["symboler", "serie"])
    def test_en_feil_i_porten_gir_grafen_uten_linja(self, klient, monkeypatch, metode):
        """Gjennomgangen (VG9, ECH8): både symboler og serie, og en rad som ikke
        kan tolkes (ValueError). Ville feilet hvis en av dem ga 500, eller
        etiketten ikke sa at indeksen ikke kunne leses."""
        from kursdata import UgyldigKursrad

        self._aksjen()
        self._indeksen()

        def feiler(*_):
            raise UgyldigKursrad("slutt er ikke et tall")

        monkeypatch.setattr(lagring_sqlite.SqliteIndekslager, metode, feiler)
        svar = klient.get("/aksje/EQNR")
        html = svar.data.decode("utf-8")
        assert svar.status_code == 200 and _punktene(html, "kurslinje") and not _punktene(html, "indekslinje")
        assert "Hovedindeksen kunne ikke leses, så den er ikke tegnet." in _synlig(html)
        assert ". Hovedindeksen kunne ikke leses" in re.search(
            r'<svg class="graf"[^>]*aria-label="([^"]*)"', html
        ).group(1)

    def test_indeksen_leses_paa_justert_slutt(self, klient):
        """Gjennomgangen (VG2): slutt og justert_slutt er ulike i indeksen.
        Med justert_slutt, som stiger der slutt faller, går linja opp. Ville
        feilet hvis indeksen ble lest på slutt."""
        self._aksjen()
        dager = _boersdager_til(FREDAG_09_10, 61)
        rader = [
            Kursrad(dato=d, slutt=2000.0 - 10 * i, justert_slutt=1000.0 + 10 * i, volum=0) for i, d in enumerate(dager)
        ]
        _legg_inn_indeks(rader)
        indeks = _punktene(klient.get("/aksje/EQNR").data.decode("utf-8"), "indekslinje")
        assert indeks[-1][1] < indeks[0][1]

    def test_samme_indeks_som_forsiden(self, klient):
        """Gjennomgangen (VG3): OSEBX og en annen indeks som er hentet senere.
        Kursgrafen viser OSEBX, som forsiden. Ville feilet hvis grafen tok den
        som sist ble hentet."""
        from indeksdata import HOVEDINDEKS, Indeks
        from lagring_sqlite import SqliteIndekslager

        self._aksjen()
        self._indeksen()
        dager = _boersdager_til(FREDAG_09_10, 61)
        tilkobling = aapne_base(lagring_sqlite.BASE_STI)
        try:
            SqliteIndekslager(tilkobling, (HOVEDINDEKS, Indeks("OBX", "OBX.OL", "OBX"))).erstatt_serie(
                "OBX", _indeks([(d, 1200.0) for d in dager]), datetime.fromisoformat(HENTET) + timedelta(hours=1)
            )
        finally:
            tilkobling.close()
        tekst = _synlig(klient.get("/aksje/EQNR").data.decode("utf-8"))
        # Story 8.42, tillegg D (gruppens svar 11.12 kl. 17:45): «Mer om grafen» i rader.
        assert "Indeksen er OSEBX" in tekst and "Indeksen er OBX" not in tekst


class TestStipletBareForIndeksenPaaForsiden:
    """Gjennomgangen av 2.9c (VG4): på forsiden er bare indekslinja under
    søylene stiplet."""

    def test_bare_indekslinja_er_stiplet(self, klient):
        """Ville feilet hvis en annen regel på forsiden var stiplet."""
        skriv_serie("EQNR", _aksjeserie(FREDAG_09_10, 2.0), datetime.fromisoformat(HENTET))
        _legg_inn_indeks(_indeks([(TORSDAG_08_10, 1000.0), (FREDAG_09_10, 1005.0)]))
        html = klient.get("/").data.decode("utf-8")
        stil = _stil(html)
        stiplet = [
            v.strip()
            for v, innhold in re.findall(r"([^{}]+)\{([^}]*)\}", re.sub(r"/\*.*?\*/", "", stil, flags=re.DOTALL))
            if "dasharray" in innhold or "dashed" in innhold
        ]
        # Story 8.2b, a (U57): forklaringen under søylene har en bit av linja.
        # Rettet 2026-11-14 (story 2.17): også merket «i ettertid» og ruta i
        # børsometeret for en dag med signalet regnet i ettertid.
        assert stiplet == [".soeyler .indekslinje", ".soeyler .linjeprove", ".ettertid-merke", ".rute.ettertid"], (
            stiplet
        )


# Story 8.16: periodene i kursgrafen. Regelen for startdagen er testet i
# tests/test_perioder.py, og her siden. Mutantene staar i spesifikasjonen 8.16.


def _hele_aaret(siste: date = FREDAG_09_10) -> list[Kursrad]:
    """Alle boersdagene i 2026 til siste, med kurs som stiger litt hver dag,
    saa punktene er ulike."""
    from boersdag import er_boersdag

    dager = [date(2026, 1, 1) + timedelta(days=i) for i in range((siste - date(2026, 1, 1)).days + 1)]
    dager = [d for d in dager if er_boersdag(d)]
    return [
        Kursrad(dato=d, slutt=100.0 + i / 10, justert_slutt=100.0 + i / 10, volum=1000) for i, d in enumerate(dager)
    ]


def _knappene(html: str) -> list[tuple[str, str, bool]]:
    """(href eller «skjema», navn, valgt) for knappene i periodevalget."""
    nav = html.split('<nav class="periodevalg"', 1)[1].split("</nav>", 1)[0]
    ut = [
        (href, navn, bool(valgt))
        for href, valgt, navn in re.findall(r'<a href="([^"]*)"( aria-current="true")?>([^<]*)</a>', nav)
    ]
    knapp = re.search(r'<button type="submit"( aria-current="true")?>([^<]*)</button>', nav)
    ut.append(("skjema", knapp.group(2), bool(knapp.group(1))))
    return ut


def _valgt(html: str) -> list[str]:
    return [navn for _, navn, valgt in _knappene(html) if valgt]


def _foerste_og_siste_dag(html: str) -> str:
    # Story 8.23 (tillegg 2): datoene står først bak «Mer om grafen».
    # Story 8.42, tillegg D (gruppens svar 11.12 kl. 17:45): «Mer om grafen» i rader.
    return re.search(r'<p class="grafrad-topp">Grafen viser (\S+ til \S+)\.', html).group(1)


def _dagen(html: str) -> str:
    return _synlig(re.search(r'<p class="dagen">(.*?)</p>', html, re.S).group(1))


def _toppen(html: str) -> str:
    """Story 8.16b: teksten fra merket og kortene til grafen, med sjekkene
    og KI-teksten."""
    return _synlig(html.split('<a class="tilbake"', 1)[1].split('<h2 id="kursgrafen">Kursutvikling', 1)[0])


class TestPeriodeneIKursgrafen:
    """Kontrollen under story 8.16 i epics.md og punkt b og d i
    spesifikasjonen 8.16. Klokka i testene staar paa 31.12.2026, saa den
    foerste knappen heter «Fredag» etter siste boersdag 09.10."""

    def _aksjen(self, vurdert: bool = True):
        skriv_serie("EQNR", _hele_aaret(), datetime.fromisoformat(HENTET), vurdert=vurdert)

    def test_knappene_i_rekkefoelgen_og_med_navnene_i_paragraf_2(self, klient):
        """designregler.md §2. Ville feilet hvis en knapp manglet, sto et annet
        sted eller hadde et annet navn, eller lenka gikk til en annen periode."""
        from perioder import PERIODENE

        self._aksjen()
        knappene = _knappene(klient.get("/aksje/EQNR").data.decode("utf-8"))
        assert [navn for _, navn, _ in knappene] == [
            "Fredag",
            "1 uke",
            "1 mnd",
            "3 mnd",
            "6 mnd",
            "I år",
            "1 år",
            # Story 8.20a (del B, spørsmål 5 i 8.20): «Vis dagen» ved datoen.
            "Vis dagen",
        ]
        assert [href for href, _, _ in knappene] == [f"/aksje/EQNR?periode={p}#kursgrafen" for p in PERIODENE[:-1]] + [
            "skjema"
        ]

    def test_6_mnd_naar_siden_aapnes(self, klient):
        """FR-201. Ville feilet hvis grafen aapnet med en annen periode, eller
        den foerste knappen var valgt, som i oversikten."""
        self._aksjen()
        html = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert _valgt(html) == ["6 mnd"]
        assert '<h2 id="kursgrafen">Kursutvikling, 6 måneder ' in html
        assert _foerste_og_siste_dag(html) == "09.04 til 09.10"

    @pytest.mark.parametrize("periode", ["siste", "1-uke", "1-mnd", "3-mnd", "6-mnd", "i-aar", "1-aar"])
    def test_punktene_fra_startdagen_for_hver_periode(self, klient, periode):
        """Ville feilet hvis en periode regnet startdagen med en annen regel
        enn perioder.startdag, for eksempel 182 dager for 6 mnd."""
        from perioder import startdag

        self._aksjen()
        html = klient.get(f"/aksje/EQNR?periode={periode}").data.decode("utf-8")
        start = startdag(periode, FREDAG_09_10)
        ventet = [r.dato for r in _hele_aaret() if r.dato >= start]
        assert len(_punktene(html, "kurslinje")) == len(ventet)
        assert _foerste_og_siste_dag(html) == f"{ventet[0]:%d.%m} til 09.10"

    @pytest.mark.parametrize("periode", ["siste", "1-uke", "1-mnd", "3-mnd", "6-mnd"])
    def test_ma50_fra_foerste_punkt_for_6_mnd_og_kortere(self, klient, periode):
        """FR-406, kontrollen under 8.16. Ville feilet hvis snittet ble regnet
        bare paa perioden, saa de foerste punktene mistet det."""
        self._aksjen()
        html = klient.get(f"/aksje/EQNR?periode={periode}").data.decode("utf-8")
        assert len(_punktene(html, "ma50linje")) == len(_punktene(html, "kurslinje"))

    @pytest.mark.parametrize("periode", ["1-mnd", "i-aar", "1-aar"])
    def test_indekslinja_foelger_perioden(self, klient, periode):
        """Ville feilet hvis indekslinja sto fast paa 6 mnd: for I år og 1 år
        ville den da startet i april, ikke paa grafens foerste dag."""
        self._aksjen()
        _legg_inn_indeks(_indeks([(r.dato, 1000.0 + i) for i, r in enumerate(_hele_aaret())]))
        html = klient.get(f"/aksje/EQNR?periode={periode}").data.decode("utf-8")
        indeks, kurs = _punktene(html, "indekslinje"), _punktene(html, "kurslinje")
        assert len(indeks) == len(kurs) and indeks[0] == kurs[0]

    def test_1_aar_med_kortere_serie_sier_det(self, klient):
        """FR-201. Serien begynner 02.01, og 1 år fra 09.10 er 09.10.2025.
        Ville feilet hvis grafen ikke sa det, eller sa det for 6 mnd."""
        self._aksjen()
        aar = _synlig(klient.get("/aksje/EQNR?periode=1-aar").data.decode("utf-8"))
        assert "Kursserien begynner 02.01, så grafen viser bare det den har." in aar
        seks = _synlig(klient.get("/aksje/EQNR?periode=6-mnd").data.decode("utf-8"))
        assert "Kursserien begynner" not in seks

    def test_velg_dag_uten_vurdering_viser_ikke_vurdert(self, klient):
        """designregler.md §2 og AD-7. 01.10 er en boersdag uten rad i
        vurdering. Ville feilet hvis «Velg dag» regnet signalet for dagen."""
        self._aksjen()
        html = klient.get("/aksje/EQNR?periode=velg&dag=2026-10-01").data.decode("utf-8")
        # Story 8.16b: dagen står i kortene, ikke i en linje over grafen.
        toppen = _toppen(html)
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert "Oslo Børs · torsdag 01.10" in toppen and "Ingen vurdering for 01.10: ikke vurdert." in toppen
        assert '<p class="dagen">' not in html
        # Story 8.20a (del B): dagen står i feltet, og knappen heter «Vis dagen».
        assert _valgt(html) == ["Vis dagen"] and 'required value="2026-10-01"' in html
        # Story 8.38 (AK13, U147): datoen står i en egen linje.
        assert (
            '<h2 id="kursgrafen">Kursutvikling, 6 måneder fram til<span class="grafdato"> torsdag 01.10</span>' in html
        )
        # Story 8.20a (del C, U89): datoen i en lapp øverst på streken, uten punktet.
        assert 'class="dagstrek"' in html and 'class="daglapp"' in html and 'class="dagpunkt"' not in html
        assert _foerste_og_siste_dag(html) == "01.04 til 01.10"

    def test_velg_dag_viser_den_lagrede_vurderingen(self, klient):
        """Ville feilet hvis signalet ble regnet paa nytt: kursene gir ikke 3
        av 3 Blandet, men det er det som er lagret for 01.10."""
        self._aksjen()
        rad = next(r for r in _hele_aaret() if r.dato == date(2026, 10, 1))
        skriv_vurdering(
            "EQNR",
            rad.dato,
            Vurdering(
                styrke=3,
                retning="Blandet",
                trend=1,
                bevegelse=-1,
                interesse=1,
                slutt=rad.slutt,
                justert_slutt=rad.justert_slutt,
                trend_avvik=0.0,
                dagens_endring=0.0,
                standardavvik=0.01,
                volumforhold=1.0,
            ),
        )
        toppen = _toppen(klient.get("/aksje/EQNR?dag=2026-10-01").data.decode("utf-8"))
        assert "Signalstyrke ? 3 av 3" in toppen and "Retning ? ↔ Blandet" in toppen

    def test_velg_dag_med_grunn_og_ikke_boersdag(self, klient):
        """FR-409: en grunn vises, og en dag som ikke er boersdag, sier det,
        og at grafen slutter dagen foer (gjennomgangen, BH2). Ville feilet hvis
        en grunn eller en loerdag ga «ikke vurdert» eller et signal."""
        from markedsoversikt import GRUNNTEKST

        self._aksjen()
        skriv_vurdering("EQNR", date(2026, 10, 2), Grunn.SIGNAL_IKKE_REGNET)
        grunn = _toppen(klient.get("/aksje/EQNR?dag=2026-10-02").data.decode("utf-8"))
        assert f"Ingen vurdering for 02.10: {GRUNNTEKST[Grunn.SIGNAL_IKKE_REGNET]}." in grunn
        html = klient.get("/aksje/EQNR?dag=2026-10-03").data.decode("utf-8")
        assert "Sluttkurs ? – Endring ? – Signalstyrke ? –" in _toppen(html)
        assert "Ingen vurdering for 03.10: ikke børsdag." in _toppen(html)
        assert "03.10 har ingen kurs, så grafen slutter 02.10." in _synlig(html)

    def test_siste_boersdag_merker_dagen_med_endringen_og_signalet(self, klient):
        """Gruppens svar 18.10 kl. 21:50. Ville feilet uten dagen merket,
        endringen den dagen eller signalet som er lagret for den."""
        self._aksjen()
        html = klient.get("/aksje/EQNR?periode=siste").data.decode("utf-8")
        dagen = _dagen(html)
        assert dagen.startswith("Fredag 09.10: endring +") and "Signal: " in dagen
        assert "ikke vurdert" not in dagen
        assert _valgt(html) == ["Fredag"] and 'class="dagstrek"' in html

    @pytest.mark.parametrize(
        "spoerring, beskjed",
        [
            ("periode=tull", "Perioden «tull» finnes ikke, så grafen viser 6 mnd."),
            ("dag=2027-01-05", "05.01.2027 er fram i tid, så grafen viser 6 mnd."),
            ("dag=hei", "Datoen «hei» kunne ikke leses, så grafen viser 6 mnd."),
            ("periode=velg&dag=2026-13-01", "Datoen «2026-13-01» kunne ikke leses, så grafen viser 6 mnd."),
            ("periode=velg", "Velg en dag i feltet, så viser grafen 6 mnd fram til den."),
            ("dag=2025-06-01", "Kursserien begynner 02.01.2026, så grafen viser 6 mnd."),
            # Gjennomgangen, BH1 og BH3: etter siste dag, og seriens foerste dag.
            ("dag=2026-10-15", "Kursserien slutter 09.10.2026, så grafen viser 6 mnd."),
            ("dag=2026-01-02", "Kursserien begynner 02.01.2026, så grafen viser 6 mnd."),
        ],
    )
    def test_feil_i_adressen_gir_6_mnd_og_en_kort_beskjed(self, klient, spoerring, beskjed):
        """Ville feilet hvis en feil i adressen ga en feilside, en annen
        periode enn 6 mnd, eller ingen beskjed."""
        self._aksjen()
        svar = klient.get(f"/aksje/EQNR?{spoerring}")
        html = svar.data.decode("utf-8")
        assert svar.status_code == 200
        assert _valgt(html) == ["6 mnd"] and _foerste_og_siste_dag(html) == "09.04 til 09.10"
        assert f'<p class="periodebeskjed" role="status">{beskjed}</p>' in html

    def test_en_feil_periode_med_html_vises_som_tekst(self, klient):
        """Ville feilet hvis beskjeden satte inn det som sto i adressen uten
        aa escape det."""
        self._aksjen()
        html = klient.get("/aksje/EQNR?periode=<b>x</b>").data.decode("utf-8")
        assert "<b>x</b>" not in html and "&lt;b&gt;x&lt;/b&gt;" in html

    def test_ved_390_px_bryter_knappene_linja(self, klient):
        """Knappene ligger i en flex med wrap, og datofeltet krymper, saa
        siden ikke ruller sidelengs. Testen leser bare stilen; det er ikke
        maalt i en nettleser. Ville feilet uten wrap, eller med en fast bredde
        paa 100 px eller mer i periodevalget."""
        self._aksjen()
        stil = _stil(klient.get("/aksje/EQNR").data.decode("utf-8"))
        assert "flex-wrap: wrap" in _regel(stil, "nav.periodevalg ul")
        assert "flex-wrap: wrap" in _regel(stil, "nav.periodevalg form")
        assert "max-width: 100%" in _regel(stil, 'nav.periodevalg input[type="date"]')
        regler = stil.split("nav.periodevalg", 1)[1].split(".dagstrek", 1)[0]
        assert not re.search(r"(?<![-\w])width:\s*\d{3,}px", regler)

    def test_valgt_knapp_har_aria_current_og_fokus_synes(self, klient):
        """Ville feilet med mer enn én valgt knapp, eller uten fokusring."""
        self._aksjen()
        html = klient.get("/aksje/EQNR?periode=3-mnd").data.decode("utf-8")
        assert _valgt(html) == ["3 mnd"]
        nav = html.split('<nav class="periodevalg"', 1)[1].split("</nav>", 1)[0]
        assert nav.count("aria-current") == 1
        fokus = re.search(r"nav\.periodevalg a:focus-visible[^{]*\{([^}]*)\}", _stil(html))
        assert fokus and "outline: 3px solid" in fokus.group(1)

    def test_velg_dag_er_et_skjema_uten_skript(self, klient):
        """«Velg dag» er et datofelt i et skjema, og siden har ingen skript.
        Feltet gaar fra andre dag i serien til siste (gjennomgangen, BH1 og
        BH3). Ville feilet med et skript, uten skjemaet, eller med i dag som
        siste dag i feltet. Story 8.0f: siden har ikke noe annet skript enn
        hjelpen ved «?» (spesifikasjonen, «Avgjort»)."""
        self._aksjen()
        html = klient.get("/aksje/EQNR?dag=2026-10-01").data.decode("utf-8")
        nav = html.split('<nav class="periodevalg"', 1)[1].split("</nav>", 1)[0]
        assert '<form method="get" action="/aksje/EQNR#kursgrafen">' in nav
        assert (
            '<input type="date" id="velg-dag" name="dag" required value="2026-10-01" min="2026-01-05" max="2026-10-09">'
            in nav
        )
        assert "<script" not in _uten_hjelpeskriptet(html).lower()

    @pytest.mark.parametrize(
        "periode, ventet",
        [
            ("1-uke", ["02.10", "05.10", "06.10", "07.10", "08.10", "09.10"]),
            ("1-mnd", ["09.09", "14.09", "21.09", "28.09", "05.10"]),
            ("6-mnd", ["mai", "juni", "juli", "august", "september", "oktober"]),
            ("1-aar", ["januar", "", "mars", "", "mai", "", "juli", "", "september", ""]),
            # Gjennomgangen, BH4: I år med 10 maaneder tynnes som 1 år.
            ("i-aar", ["januar", "", "mars", "", "mai", "", "juli", "", "september", ""]),
        ],
    )
    def test_merkene_paa_aksen_passer_perioden(self, klient, periode, ventet):
        """Ville feilet med maanedsnavn paa en uke, eller navn paa alle 10
        maanedene for 1 år, der de ikke faar plass."""
        self._aksjen()
        html = klient.get(f"/aksje/EQNR?periode={periode}").data.decode("utf-8")
        # Story 8.2c: den brede grafen. Den smale tynner navnene etter plassen
        # (TestSmalSkjerm i test_graf.py).
        svg = html.split('<svg class="graf"', 1)[1].split("</svg>", 1)[0]
        assert re.findall(r'class="maanedstekst"[^>]*>([^<]*)<', svg) == ventet

    def test_overskriften_passer_perioden(self, klient):
        """Ville feilet hvis overskriften sto paa 6 måneder for en annen periode.
        Story 8.2b, b (U39): serien begynner etter starten av 1 år, så
        overskriften sier dagene grafen har."""
        self._aksjen()
        for periode, tekst in (("1-uke", "1 uke"), ("1-mnd", "1 måned"), ("i-aar", "i år")):
            html = klient.get(f"/aksje/EQNR?periode={periode}").data.decode("utf-8")
            assert f'<h2 id="kursgrafen">Kursutvikling, {tekst} ' in html, periode
        html = klient.get("/aksje/EQNR?periode=1-aar").data.decode("utf-8")
        assert re.search(r'<h2 id="kursgrafen">Kursutvikling fra \d\d\.\d\d til \d\d\.\d\d ', html)
        assert "Kursutvikling, 1 år" not in html


class TestStory816bDagenPaaHeleSiden:
    """Story 8.16b (gruppens svar 19.10 kl. 00:00): med «Velg dag» viser hele
    aksjesiden dagen, lest fra det som er lagret. Testene for KI-teksten
    står i tests/test_ki_visning.py. Mutantene står i spesifikasjonen 8.16b."""

    def _aksjen(self):
        skriv_serie("EQNR", _hele_aaret(), datetime.fromisoformat(HENTET), vurdert=True)

    def _lagret_for_01_10(self):
        """3 av 3 Blandet med målinger som kursene ikke gir, så et signal
        regnet på nytt ville vist noe annet."""
        rad = next(r for r in _hele_aaret() if r.dato == date(2026, 10, 1))
        skriv_vurdering(
            "EQNR",
            rad.dato,
            Vurdering(
                styrke=3,
                retning="Blandet",
                trend=1,
                bevegelse=-1,
                interesse=1,
                slutt=rad.slutt,
                justert_slutt=rad.justert_slutt,
                trend_avvik=0.123,
                dagens_endring=-0.05,
                standardavvik=0.01,
                volumforhold=7.0,
            ),
        )
        return rad

    def test_kortene_og_sjekkene_viser_den_valgte_dagen(self, klient):
        """Ville feilet hvis kortene, overskriften eller sjekkene viste siste
        børsdag (09.10, 2 av 3 Positiv) med en valgt dag."""
        from tallformat import tall

        self._aksjen()
        rad = self._lagret_for_01_10()
        siste = _hele_aaret()[-1]
        html = klient.get("/aksje/EQNR?periode=velg&dag=2026-10-01").data.decode("utf-8")
        toppen = _toppen(html)
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert "Equinor skilte seg ut torsdag Oslo Børs · torsdag 01.10" in toppen
        assert f"Sluttkurs ? {tall(rad.slutt, 'kurs')} NOK" in toppen
        assert tall(siste.slutt, "kurs") not in toppen
        # Story 8.2b, b (U31): med datoene.
        assert "fra onsdag 30.09 til torsdag 01.10" in toppen
        assert "Signalstyrke ? 3 av 3 T +1 B -1 I +1" in toppen and "Retning ? ↔ Blandet" in toppen
        assert "Hvorfor signalet ble 3" in toppen
        # Gruppens svar 04.11 kl. 09:58: «?» ved «Ga» i alle tre kortene.
        # Story 8.20a (del E): «?» står ved navnet, ikke ved «Ga».
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        # Gjennomgangen 11.12 av 8.42 (L8, AKF13): bokstaven er brikken med verdien.
        assert "B -1 Ga -1 negativ" in toppen and "+12,3 % mot 50-dagers snitt" in toppen
        assert "volum 7,00 ganger det vanlige" in toppen
        assert "skilte seg ut fredag" not in toppen and "Positiv" not in toppen

    @pytest.mark.parametrize(
        "dag, ventet",
        [
            ("2026-10-01", "Ingen vurdering for 01.10: ikke vurdert."),
            ("2026-10-02", "Ingen vurdering for 02.10: signalet kunne ikke regnes."),
            ("2026-10-03", "Ingen vurdering for 03.10: ikke børsdag."),
        ],
    )
    def test_en_dag_uten_vurdering_med_en_grunn_og_en_loerdag(self, klient, dag, ventet):
        """FR-409. 01.10 har ingen rad, 02.10 har en grunn, og 03.10 er en
        lørdag. Ville feilet hvis kortene viste signalet for siste børsdag,
        eller et signal ble regnet for dagen."""
        self._aksjen()
        skriv_vurdering("EQNR", date(2026, 10, 2), Grunn.SIGNAL_IKKE_REGNET)
        toppen = _toppen(klient.get(f"/aksje/EQNR?dag={dag}").data.decode("utf-8"))
        assert ventet in toppen
        assert "Signalstyrke ? – Retning ? – Ukjent" in toppen
        # Story 8.42 (spørsmål 26, gruppens svar 11.12 kl. 11:20): kortene etter ordlista.
        assert "Hvorfor signalet ble ukjent" in toppen and "Målt mot" not in toppen
        # Story 8.26 (tillegg 20): stegene i omvisningen står i data-steg på alle sidene.
        assert "kort fortalt" not in re.sub(r' data-steg="[^"]*"', "", toppen)

    def test_en_loerdag_har_ingen_sluttkurs_og_ingen_endring(self, klient):
        """Ville feilet hvis lørdagen viste kursen fra fredagen før eller fra
        siste børsdag."""
        self._aksjen()
        toppen = _toppen(klient.get("/aksje/EQNR?dag=2026-10-03").data.decode("utf-8"))
        # Story 8.2b, c (U62): innledningen sto mellom datoen og kortene.
        # Story 8.26 (tillegg 1): den er borte, så kortene kommer rett etter.
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert "Oslo Børs · lørdag 03.10 Siden viser " not in toppen and "Oslo Børs · lørdag 03.10" in toppen
        assert "Oslo Børs · lørdag 03.10 Sluttkurs ? – Endring ? – Signalstyrke ? –" in toppen
        assert "NOK" not in toppen

    def test_merket_og_lenken_tilbake(self, klient):
        """Ville feilet uten merket øverst, med en lenke som ikke gikk til
        siste børsdag, eller med merket på siden for siste børsdag."""
        self._aksjen()
        html = klient.get("/aksje/EQNR?dag=2026-10-01").data.decode("utf-8")
        # Story 8.42 (AK5, spørsmål 5, gruppens svar 10.12 kl. 20:05): basen har
        # signal bare fra 09.10, så linja om grensen bakover står i merket. Den
        # prøves i test_dag_for_dag_8_42.py og tas ut her.
        assert '<span class="grensen-bakover">Signalet regnes fra 09.10.' in html
        html = re.sub(r' <span class="grensen-bakover">.*?</span>', "", html, flags=re.DOTALL)
        merket = (
            '<p class="tidligere-dag" role="note">Siden viser torsdag 01.10, ikke siste børsdag. '
            '<a href="/aksje/EQNR">Tilbake til siste børsdag</a></p>'
        )
        assert merket in html
        assert html.index(merket) < html.index('<div class="sammendrag">')
        tilbake = klient.get("/aksje/EQNR").data.decode("utf-8")
        assert 'class="tidligere-dag"' not in tilbake and "Oslo Børs · fredag 09.10" in _toppen(tilbake)
        # Siste børsdag valgt med «Velg dag» er ikke en tidligere dag.
        siste = klient.get("/aksje/EQNR?dag=2026-10-09").data.decode("utf-8")
        assert 'class="tidligere-dag"' not in siste

    def test_endringen_og_signalet_bare_i_kortene(self, klient):
        """Ville feilet hvis linja over grafen fra 8.16 sto ved siden av
        kortene for en valgt dag, eller dagen ikke var merket i grafen."""
        self._aksjen()
        html = klient.get("/aksje/EQNR?dag=2026-10-01").data.decode("utf-8")
        assert '<p class="dagen">' not in html
        # Story 8.20a (del C, U89): datoen i en lapp øverst på streken, uten punktet.
        assert 'class="dagstrek"' in html and 'class="daglapp"' in html and 'class="dagpunkt"' not in html
        assert "Dagen er merket med en strek." in _synlig(html)

    @pytest.mark.parametrize("spoerring", ["", "?periode=siste", "?periode=1-uke", "?periode=3-mnd", "?periode=1-aar"])
    def test_med_en_periode_viser_toppen_siste_boersdag(self, klient, spoerring):
        """Ville feilet hvis en periode eller den første knappen ga kortene
        for en annen dag enn siste børsdag, eller merket om en tidligere dag."""
        self._aksjen()
        self._lagret_for_01_10()
        html = klient.get(f"/aksje/EQNR{spoerring}").data.decode("utf-8")
        toppen = _toppen(html)
        # Story 8.42, tillegg B (gruppens svar 11.12 kl. 17:33): kildelinja har ukedagen.
        assert "skilte seg ut fredag Oslo Børs · fredag 09.10" in toppen
        assert "Signalstyrke ? 3 av 3" not in toppen
        assert 'class="tidligere-dag"' not in html

    def test_endringen_er_dagens(self, klient):
        """Gjennomgangen (VG1): 01.10 stiger 5 % og ingen annen dag stiger
        mer enn 0,1. Ville feilet hvis endringen i kortet var fra siste
        børsdag, med datoene for den valgte dagen."""
        from dataclasses import replace

        from tallformat import tall

        rader = [
            replace(r, slutt=r.slutt * 1.05, justert_slutt=r.justert_slutt * 1.05) if r.dato >= date(2026, 10, 1) else r
            for r in _hele_aaret()
        ]
        skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=True)
        forrige, dagen = (r for r in rader if r.dato in (date(2026, 9, 30), date(2026, 10, 1)))
        ventet = tall((dagen.justert_slutt - forrige.justert_slutt) / forrige.justert_slutt * 100, "endring")
        toppen = _toppen(klient.get("/aksje/EQNR?dag=2026-10-01").data.decode("utf-8"))
        # Story 8.2b, b (U31): med datoene.
        assert f"Endring ? {ventet} fra onsdag 30.09 til torsdag 01.10" in toppen
        assert ventet.startswith("+5,")

    def test_en_boersdag_uten_kurs_i_serien(self, klient):
        """Gjennomgangen (ECH1 og ECH2): tirsdag 06.10 mangler i kursserien.
        Ville feilet hvis siden sa «Kursen vises likevel» eller pekte på
        --les-inn for en dag uten kurs."""
        skriv_serie(
            "EQNR",
            [r for r in _hele_aaret() if r.dato != date(2026, 10, 6)],
            datetime.fromisoformat(HENTET),
            vurdert=True,
        )
        for dag, tekst in (("2026-10-06", "ikke vurdert"), ("2026-10-03", "ikke børsdag")):
            toppen = _toppen(klient.get(f"/aksje/EQNR?dag={dag}").data.decode("utf-8"))
            assert f"Ingen vurdering for {dag[8:]}.10: {tekst}. Kursserien har ingen kurs for dagen." in toppen
            assert "Kursen vises likevel" not in toppen and "--les-inn" not in toppen

    @pytest.mark.parametrize("styrke, merket", [(2, False), (3, True)])
    def test_en_tidligere_dag_merkes_bare_ved_3_av_3(self, klient, styrke, merket):
        """Gjennomgangen (VG3): designregler.md §3 merker 2 av 3 bare for
        siste børsdag. Ville feilet hvis en tidligere dag med 2 av 3 fikk
        markeringen i overskriften, eller 3 av 3 mistet den."""
        self._aksjen()
        rad = self._lagret_for_01_10()
        if styrke == 2:
            to_av_tre = Vurdering(
                styrke=2,
                retning="Positiv",
                trend=1,
                bevegelse=1,
                interesse=0,
                slutt=rad.slutt,
                justert_slutt=rad.justert_slutt,
                trend_avvik=0.123,
                dagens_endring=0.05,
                standardavvik=0.01,
                volumforhold=1.0,
            )
            skriv_vurdering("EQNR", date(2026, 10, 2), to_av_tre)
        dag = "2026-10-01" if styrke == 3 else "2026-10-02"
        html = klient.get(f"/aksje/EQNR?dag={dag}").data.decode("utf-8")
        assert ("<mark>skilte seg ut" in html) is merket
        # Siste børsdag har 2 av 3 og er merket som før.
        assert "<mark>skilte seg ut fredag</mark>" in klient.get("/aksje/EQNR").data.decode("utf-8")

    def test_vurder_kalles_ikke_for_en_valgt_dag(self, klient, monkeypatch):
        """AD-7: signalet regnes aldri på nytt. Ville feilet hvis siden kalte
        vurder for dagen, med eller uten en rad i vurdering."""
        import sys

        import signalberegning

        self._aksjen()
        self._lagret_for_01_10()

        def regnet(*args, **kwargs):
            raise AssertionError("vurder ble kalt")

        # Overalt der vurder er importert, også i signalberegning selv.
        ekte = signalberegning.vurder
        for modul in list(sys.modules.values()):
            if getattr(modul, "vurder", None) is ekte:
                monkeypatch.setattr(modul, "vurder", regnet)
        for dag in ("2026-10-01", "2026-10-02", "2026-10-03", "2026-09-30"):
            assert klient.get(f"/aksje/EQNR?dag={dag}").status_code == 200


class TestStory815bSelskapOgMarkeringen:
    """Story 8.15b: Selskap sorteres, og den sorterte kolonnen er markert."""

    @pytest.fixture
    def tabell(self, klient):
        """Gjennomgangen (VG1): Aker BP står under «Øvrige aksjer» og først i
        alfabetet, så en sortering på tvers av delene ville flyttet den."""
        _lagret("KOG", 1.0, 1, 1, 1)
        _lagret("DNB", -4.0, -1, -1, 0)
        _lagret("MOWI", 3.0, 1, 0, 0)
        _lagret("AKRBP", 2.0, 1, 0, 0)
        return klient

    @pytest.mark.parametrize(
        "orden, liste",
        [("stigende", ["AKRBP", "DNB", "KOG", "MOWI"]), ("synkende", ["MOWI", "KOG", "DNB", "AKRBP"])],
    )
    def test_selskap_sorteres_innenfor_hver_del(self, tabell, orden, liste):
        """Story 8.2a, e (gruppens svar 24.10 kl. 11:39): sortert er tabellen
        én liste, så Aker BP, under «Øvrige aksjer» uten sortering, står
        først i alfabetet. Før sto den sist (tillegget 13.10). Navnet på
        testen er det gamle. Ville feilet hvis delene ble beholdt."""
        html = tabell.get(f"/?sorter=selskap&orden={orden}").data.decode("utf-8")
        assert _deler_i_rekkefoelge(html) == (liste, [])

    @staticmethod
    def _thead(klient, adresse):
        html = klient.get(adresse).data.decode("utf-8")
        return html, html.split("<thead>", 1)[1].split("</thead>", 1)[0]

    def test_et_nytt_klikk_snur_og_teksten_sier_a_til_aa(self, tabell):
        """Ville feilet hvis lenken på Selskap ikke snudde, eller linja og
        teksten for skjermleseren ikke sa «(A til Å)» som for Retning."""
        html, thead = self._thead(tabell, "/?sorter=selskap&orden=stigende")
        assert 'href="/?sorter=selskap&amp;orden=synkende#aksjetoppen"' in thead
        assert ", sortert stigende (A til Å). Velg for synkende (Å til A)." in thead
        # Story 8.2a, e: «i én liste».
        assert "Sortert på selskap, stigende (A til Å), i én liste." in html
        _, thead = self._thead(tabell, "/")
        assert ", sorter stigende (A til Å)" in thead
        # Gjennomgangen (VG7): og synkende.
        html, thead = self._thead(tabell, "/?sorter=selskap&orden=synkende")
        assert "Sortert på selskap, synkende (Å til A), i én liste." in html
        assert 'href="/?sorter=selskap&amp;orden=stigende#aksjetoppen"' in thead

    @pytest.mark.parametrize("orden, aria", [("stigende", "ascending"), ("synkende", "descending")])
    @pytest.mark.parametrize("kolonne", ["selskap", "kurs", "endring", "signal", "retning"])
    def test_bare_den_sorterte_kolonnen_har_aria_sort(self, tabell, kolonne, orden, aria):
        """aria-sort som før, i begge retninger (gjennomgangen, BH5), og
        markeringen følger den. Ville feilet hvis en annen kolonne enn den
        sorterte hadde aria-sort, eller verdien ikke fulgte retningen."""
        _, thead = self._thead(tabell, f"/?sorter={kolonne}&orden={orden}")
        celler = re.findall(r"<th[^>]*>.*?</th>", thead, re.S)
        merket = [c for c in celler if "aria-sort" in c.split(">", 1)[0]]
        assert len(merket) == 1 and f"sorter={kolonne}&amp;" in merket[0]
        assert f'aria-sort="{aria}"' in merket[0]

    def test_uten_sortering_har_ingen_kolonne_markeringen(self, tabell):
        """Ville feilet hvis en kolonne var markert uten sortering."""
        _, thead = self._thead(tabell, "/")
        assert "aria-sort" not in thead

    def test_markeringen_staar_bare_paa_den_sorterte_kolonnen(self, tabell):
        """Designtavla: et lysere felt og en oransje strek under. Ville feilet
        hvis markeringen sto på alle kolonnene, ikke bare den med aria-sort."""
        html, _ = self._thead(tabell, "/")
        stil = _stil(html)
        regel = _regel(stil, ".tabellboks thead th[aria-sort]")
        assert "background: var(--stripe-kant)" in regel
        assert "box-shadow: inset 0 -3px 0 var(--oransje)" in regel
        alle = _regel(stil, "thead th")
        assert "stripe-kant" not in alle and "var(--oransje)" not in alle
        # Gjennomgangen (BH3, ECH10): hver regel i kolonneraden som bruker
        # feltet, gjelder bare th[aria-sort].
        for velger in re.findall(r"([^{}]+)\{[^}]*var\(--stripe-kant\)", stil):
            if "thead" in velger:
                assert "th[aria-sort]" in velger, velger
        # BH6, ECH3: en gjennomsiktig kant som synes med tvungne farger.
        assert "outline: 3px solid transparent" in regel


class TestFotnotenForIDag:
    """Story 3.4e (b): er dagen som er «ikke vurdert», i dag, sier fotnoten i
    tillegg at signalet fortsatt kan lagres. idag settes i testen. Fra
    svaret 23.10 kl. 19:10 gjelder det inneværende børsdag, se klassen
    under."""

    SETNINGEN = " Signalet for denne dagen kan fortsatt lagres hvis hentingen kjøres ferdig før neste børsdag."

    @pytest.mark.parametrize("adresse", ["/", "/aksje/EQNR"])
    def test_setningen_naar_dagen_er_i_dag(self, klient, monkeypatch, adresse):
        """60 rader slutter fredag 30.10, og klokka er 30.10 kl. 19 i Oslo.
        Ville feilet hvis setningen om i dag manglet."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 59 + [110.0])}), vurdert=False)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 30, 18, 0, tzinfo=timezone.utc))
        html = klient.get(adresse).data.decode("utf-8")
        assert fotnoten(html) == EKTE_FOTNOTE + self.SETNINGEN

    @pytest.mark.parametrize("adresse", ["/", "/aksje/EQNR"])
    def test_ingen_setning_en_annen_dag(self, klient, monkeypatch, adresse):
        """Samme rader, og klokka er mandag 02.11. Ville feilet hvis setningen
        om i dag sto for en annen dag (M2 i 3.4e c)."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 59 + [110.0])}), vurdert=False)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 11, 2, 12, 0, tzinfo=timezone.utc))
        html = klient.get(adresse).data.decode("utf-8")
        assert fotnoten(html) == EKTE_FOTNOTE


class TestFotnotenForInnevaerendeBoersdag:
    """Story 3.4e etter gruppens svar 23.10 kl. 19:10: setningen står når
    dagen som er «ikke vurdert», er siste børsdag fram til i dag, med samme
    regel som lagringen (innevaerende_boersdag). Klokka settes i testen,
    uten nett."""

    SETNINGEN = TestFotnotenForIDag.SETNINGEN

    @pytest.mark.parametrize("adresse", ["/", "/aksje/EQNR"])
    @pytest.mark.parametrize(
        "klokka",
        [
            datetime(2026, 10, 30, 19, 0, tzinfo=timezone.utc),  # fredag kl. 20 i Oslo
            datetime(2026, 10, 31, 12, 0, tzinfo=timezone.utc),  # lørdag
            datetime(2026, 11, 1, 12, 0, tzinfo=timezone.utc),  # søndag
            datetime(2026, 10, 30, 23, 30, tzinfo=timezone.utc),  # lørdag kl. 00:30 i Oslo
        ],
        ids=["fredag-kveld", "loerdag", "soendag", "loerdag-etter-midnatt"],
    )
    def test_fredagen_i_helga(self, klient, monkeypatch, adresse, klokka):
        """60 rader slutter fredag 30.10. Ville feilet hvis setningen bare
        sto når dagen er i dag, slik vilkåret var kl. 16:06 (ECH1)."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 59 + [110.0])}), vurdert=False)
        monkeypatch.setattr(app_modul, "naa", lambda: klokka)
        html = klient.get(adresse).data.decode("utf-8")
        assert fotnoten(html) == EKTE_FOTNOTE + self.SETNINGEN

    @pytest.mark.parametrize("adresse", ["/", "/aksje/EQNR"])
    @pytest.mark.parametrize(
        "klokka",
        [
            datetime(2026, 11, 2, 19, 0, tzinfo=timezone.utc),  # mandag kl. 20 i Oslo
            datetime(2026, 11, 1, 23, 30, tzinfo=timezone.utc),  # mandag kl. 00:30 i Oslo
        ],
        ids=["mandag-kveld", "mandag-etter-midnatt"],
    )
    def test_ikke_fredagen_mandag(self, klient, monkeypatch, adresse, klokka):
        """Samme rader, og klokka er mandag 02.11 kl. 20 i Oslo, eller
        mandag kl. 00:30 i Oslo, som ennå er søndag i UTC (gjennomgangen 23.10
        kveld, ECH3). Inneværende børsdag er da mandag. Ville feilet hvis
        setningen sto for en dag før siste børsdag, eller dagen ble regnet
        i UTC."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 59 + [110.0])}), vurdert=False)
        monkeypatch.setattr(app_modul, "naa", lambda: klokka)
        html = klient.get(adresse).data.decode("utf-8")
        assert fotnoten(html) == EKTE_FOTNOTE

    @pytest.mark.parametrize("adresse", ["/", "/aksje/EQNR"])
    @pytest.mark.parametrize(
        "klokka",
        [
            datetime(2026, 10, 30, 19, 0, tzinfo=timezone.utc),  # fredag kl. 20 i Oslo
            datetime(2026, 10, 31, 12, 0, tzinfo=timezone.utc),  # lørdag
        ],
        ids=["fredag-kveld", "loerdag"],
    )
    def test_ikke_en_dag_foer_siste_boersdag(self, klient, monkeypatch, adresse, klokka):
        """59 rader slutter torsdag 29.10, og siste børsdag er fredag 30.10.
        Ville feilet hvis setningen sto for en dag før siste børsdag, som
        hentingen ikke lenger kan skrive."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 58 + [110.0])}), vurdert=False)
        monkeypatch.setattr(app_modul, "naa", lambda: klokka)
        html = klient.get(adresse).data.decode("utf-8")
        assert fotnoten(html) == EKTE_FOTNOTE

    @pytest.mark.parametrize("adresse", ["/", "/aksje/EQNR"])
    def test_siste_boersdag_foer_en_helligdag(self, klient, monkeypatch, adresse):
        """114 rader slutter onsdag 23.12, og klokka er julaften torsdag 24.12,
        da børsen er stengt (stengte_dager i boersdag.py). Ville feilet hvis
        setningen ikke fulgte kalenderen over en helligdag."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 113 + [110.0])}), vurdert=False)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 12, 24, 12, 0, tzinfo=timezone.utc))
        html = klient.get(adresse).data.decode("utf-8")
        assert fotnoten(html) == EKTE_FOTNOTE + self.SETNINGEN

    @pytest.mark.parametrize("adresse", ["/", "/aksje/EQNR"])
    def test_ingen_setning_naar_kalenderen_ikke_dekker_dagen(self, klient, monkeypatch, adresse):
        """Fredagen lest lørdag, men kalenderen reiser UtenforKalenderen, som
        for en dag før FOERSTE_AAR. Da kan lagringen heller ikke
        skrive. Ville feilet hvis siden ga feil, eller setningen sto likevel
        (gjennomgangen 23.10 kveld, BH3 og VG1)."""
        monter(monkeypatch, snapshot({"EQNR": serie([100.0] * 59 + [110.0])}), vurdert=False)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 31, 12, 0, tzinfo=timezone.utc))

        def utenfor(dag):
            raise UtenforKalenderen(f"{dag} er utenfor kalenderen")

        monkeypatch.setattr(app_modul, "innevaerende_boersdag", utenfor)
        svar = klient.get(adresse)
        assert svar.status_code == 200
        assert fotnoten(svar.data.decode("utf-8")) == EKTE_FOTNOTE
