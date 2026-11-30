"""Story 2.25: tre regler koden alt følger, låst av tester.

Spesifikasjonen er spec-2-25-tester-etter-kodegjennomgangen.md, og funnene
er G8, G10 og G14 i kodegjennomgangen av v1 (gruppens svar 24.11 kl. 21:47
og 26.11 kl. 22:22). Storyen endrer ingen kode utenom testene. Mutantene som
er prøvd, og hvilke tester hver av dem feller, står i spesifikasjonen. Noen
av reglene var alt låst av eldre tester, og det står der også. Alle øyeblikk er faste, hver test lager sin egen base under
tmp_path (regel 22), og ingen test gjør nettkall (AD-8).
"""

from datetime import timedelta

import pytest
import requests

import ferdige_lister
import ki_lokal
import valg
from ki_lokal import OllamaModell
from test_fetch_prices import ETTER_30_MIN, TIRSDAG_22_09, hovedhenting, kjoer_23_kode, kvoter, raa_filer, svar
from test_ki_lokal import FalskOllama
from test_valg import BOERSEN, FASTE, lager, med_boersen

ONSDAG = TIRSDAG_22_09 + timedelta(days=1)


@pytest.fixture(autouse=True)
def faste_bransjer(monkeypatch):
    for kode, bransje in FASTE.items():
        monkeypatch.setitem(ferdige_lister.BRANSJE, kode, bransje)


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "data" / "raa", tmp_path / "data" / "db" / "ose.db"


class TestKalleneUnderveis:
    """G8 (B-VG1), NFR-01: et nytt forsøk stopper når dagens kall er brukt
    underveis, så neste kall ikke tas fra bonuskvoten."""

    def test_stopper_foer_neste_kall_naar_dagens_kall_er_brukt(self, stier):
        """Tre aksjer mangler, og kvoten sier at det er kall til alle tre. En
        annen kjøring bruker kall samtidig: etter det andre kallet står
        apiRequests på grensen. Etter det første står den rett under, og da
        fortsetter forsøket. Ville feilet hvis forsøket hentet den tredje, for
        det kallet går fra bonuskvoten, eller stoppet ett kall for tidlig."""
        raa, base = stier
        hovedhenting(stier, feiler=("EQNR", "DNB", "KOG"))
        les, lest = kvoter(svar(brukt=15), svar(brukt=19), svar(brukt=20))
        kode, kall, ut = kjoer_23_kode(raa, base, ETTER_30_MIN, les_kvote=les)
        assert kall == ["EQNR.OL", "DNB.OL"], kall
        assert len(lest) == 3
        assert "Dagens 20 kall er brukt. Forsøket stopper" in ut
        assert "Bonuskvoten sank" not in ut
        assert kode == 1 and "1 aksjer: KOG" in [linje for linje in ut.splitlines() if "Mangler fortsatt" in linje][0]

    def test_det_som_ble_hentet_foer_stoppen_er_lagret(self, stier):
        """Stoppen kaster ikke kallene som er brukt: fila for forsøket
        skrives. Ville feilet hvis forsøket avsluttet uten å lagre."""
        raa, base = stier
        hovedhenting(stier, feiler=("EQNR", "DNB", "KOG"))
        les, _ = kvoter(svar(brukt=15), svar(brukt=20))
        kode, kall, ut = kjoer_23_kode(raa, base, ETTER_30_MIN, les_kvote=les)
        assert kode == 1 and kall == ["EQNR.OL"]
        assert "forsoek2-raa-2026-09-22.json" in raa_filer(raa)
        assert "API-kall brukt: 1" in ut

    def test_over_grensen_stopper_ogsaa(self, stier):
        """Står apiRequests over grensen etter et kall, stopper forsøket
        også, selv om bonuskvoten står som før: et vern mot et /api/user som
        henger etter. Ville feilet med «==» i stedet for «>=»."""
        raa, base = stier
        hovedhenting(stier, feiler=("EQNR", "DNB", "KOG"))
        les, _ = kvoter(svar(brukt=15), svar(brukt=21))
        _, kall, ut = kjoer_23_kode(raa, base, ETTER_30_MIN, les_kvote=les)
        assert kall == ["EQNR.OL"] and "Dagens 20 kall er brukt" in ut


def _full_liste(base):
    """De 15 og tre egne, tatt i bruk tirsdag: 18 i lista."""
    med_boersen(base)
    l = lager(base)
    for kode, _ in BOERSEN[:3]:
        l.folg(kode, "Kraft")
    valg.ta_i_bruk(l._t, TIRSDAG_22_09)
    assert l._t.execute("SELECT count(*) FROM aksje WHERE ut IS NULL").fetchone()[0] == valg.TAK
    return l


def _i_lista(tilkobling) -> set[str]:
    return {s for (s,) in tilkobling.execute("SELECT symbol FROM aksje WHERE ut IS NULL")}


class TestBytteMedFullListe:
    """G10 (A-VG1), FR-412: et bytte tas i bruk med full liste, fordi
    ønskene om å fjerne tas før ønskene om å følge."""

    @pytest.mark.parametrize("ut", ["DNB", "NYA"])
    def test_et_bytte_tas_i_bruk_med_18_i_lista(self, tmp_path, ut):
        """«Følg» i et bytte har lavere id enn «fjern». Ville feilet hvis
        ønskene ble tatt etter id: da er lista full når «følg» kommer, og
        aksjen avvises. Prøvd med en av de 15 og med en egen aksje."""
        l = _full_liste(tmp_path / "ose.db")
        try:
            l.folg("NYD", "Kraft", bytt_ut=ut)
            folg, fjern = l._t.execute(
                "SELECT (SELECT id FROM oenske WHERE symbol = 'NYD' AND handling = 'folg'), "
                "(SELECT max(id) FROM oenske WHERE symbol = ? AND handling = 'fjern')",
                (ut,),
            ).fetchone()
            assert folg < fjern
            linjer = valg.ta_i_bruk(l._t, ONSDAG)
            i_lista = _i_lista(l._t)
            assert "NYD" in i_lista and ut not in i_lista, linjer
            assert len(i_lista) == valg.TAK
            assert l._t.execute("SELECT count(*) FROM oenske WHERE avvist IS NOT NULL").fetchone()[0] == 0
            assert not any("ikke tatt inn" in linje for linje in linjer), linjer
        finally:
            l._t.close()

    def test_foelg_uten_bytte_avvises_fortsatt_med_full_liste(self, tmp_path):
        """Taket står: et ønske om å følge uten et bytte avvises med 18 i
        lista. Ville feilet hvis rekkefølgen ble låst ved å ta bort taket."""
        base = tmp_path / "ose.db"
        l = _full_liste(base)
        try:
            l._t.execute(
                "INSERT INTO oenske (handling, symbol, navn, sektor, laget) VALUES ('folg', 'NYD', 'Ny D ASA', 'Kraft', 'x')"
            )
            l._t.commit()
            linjer = valg.ta_i_bruk(l._t, ONSDAG)
            assert "NYD" not in _i_lista(l._t) and len(_i_lista(l._t)) == valg.TAK
            assert any("lista har alt 18 aksjer" in linje for linje in linjer)
        finally:
            l._t.close()


class Henger:
    """En Ollama som gir teksten, og så henger på alt annet."""

    def __init__(self):
        self.kall: list[tuple] = []

    def __call__(self, metode, url, json, tidsfrist):
        self.kall.append((metode, url, json, tidsfrist))
        if url.endswith("/api/generate"):
            return 200, {"response": "En tekst."}
        raise requests.ReadTimeout()


class TestTidsfristenMotOllama:
    """G14 (D-VG2), NFR-04: sjekken av Ollama og oppslagene etter hver tekst
    har en tidsfrist på 10 s, så en Ollama som henger, ikke stopper
    hentingen."""

    def test_sjekken_har_10_s(self):
        """Ville feilet hvis sjekken før første tekst ventet lenger, eller
        uten frist."""
        falsk = FalskOllama()
        assert OllamaModell(hent=falsk).sjekk() is None
        assert [k[3] for k in falsk.kall] == [10]

    def test_oppslagene_etter_teksten_har_10_s(self):
        """Teksten har den lange fristen, og de tre oppslagene etterpå 10 s
        hver. Ville feilet hvis oppslagene fikk fristen til teksten."""
        falsk = FalskOllama()
        OllamaModell(hent=falsk).lag_tekst("p")
        frister = {(metode, url.rsplit("/", 1)[-1]): frist for metode, url, _, frist in falsk.kall}
        assert frister.pop(("POST", "generate")) == ki_lokal.TIDSFRIST
        assert set(frister) == {("GET", "version"), ("GET", "tags"), ("GET", "ps")}
        assert set(frister.values()) == {10}
        assert all(frist == 10 for metode, _, _, frist in falsk.kall if metode == "GET")

    def test_fristen_for_teksten_endrer_ikke_oppslagene(self):
        """En annen frist for teksten følger ikke med til oppslagene."""
        falsk = FalskOllama()
        OllamaModell(hent=falsk, tidsfrist=600).lag_tekst("p")
        assert falsk.kall[0][:2] == ("POST", "http://127.0.0.1:11434/api/generate") and falsk.kall[0][3] == 600
        assert [frist for metode, _, _, frist in falsk.kall if metode == "GET"] == [10, 10, 10]

    def test_oppslag_som_henger_gir_teksten_uten_feltene(self):
        """Ollama gir teksten og henger så på de tre oppslagene. Ville feilet
        hvis et tidsavbrudd i et oppslag stoppet teksten eller hentingen."""
        henger = Henger()
        svaret = OllamaModell(hent=henger).lag_tekst("p")
        assert svaret.tekst == "En tekst."
        assert (svaret.modell_id, svaret.ollama_versjon, svaret.maskinvare) == (None, None, None)
        assert len(henger.kall) == 4

    def test_sjekk_som_henger_gir_en_grunn(self):
        """Ville feilet hvis en sjekk som henger, kastet i stedet for å gi
        grunnen hentingen skriver."""
        henger = Henger()
        assert OllamaModell(hent=henger).sjekk() == "Ollama svarer ikke (kjører den?)"
        assert henger.kall[0][3] == 10

    def test_fristen_gaar_til_requests(self, monkeypatch):
        """Ville feilet hvis hentefunksjonen ikke ga fristen videre til
        requests, så et kall kunne vente uten grense. TestHttp i
        test_ki_lokal.py låser det samme for et kall med POST."""
        sett = {}

        class Svar:
            status_code = 200

            def json(self):
                return {}

        def request(metode, url, **kw):
            sett.update(kw)
            return Svar()

        monkeypatch.setattr(ki_lokal.requests, "request", request)
        ki_lokal.http("GET", "http://127.0.0.1:11434/api/tags", None, 7)
        assert sett["timeout"] == 7
