"""Story 8.49, steg 1: siden sier hvorfor KI-teksten mangler og hva som skjer -
gruppens svar 14.12 kl. 01:50, FR-601, FR-603, FR-604, FR-607, AD-10.

Grunnene lages med de ekte adapterne og en falsk hentefunksjon, saa en endret
grunn i koden gir en roed test. Ingen nettkall (AD-8), ingen modell, og basene
ligger under tmp_path (regel 22). Tekstene staar ordrett, som i
spesifikasjonen spec-8-49-ki-grunnen-og-bunnlinja.md, og hentes fra
ki_visning foerst naar testen kjoerer, saa hver test feiler for seg foer
byggingen.
"""

import inspect
import re
import shutil
import sqlite3
from datetime import date, datetime, timezone

import pytest
import requests

import app as app_modul
import demo
import demo_ki
import ki_dagen
import ki_modell
import ki_tekst
import ki_visning
from ki_anthropic import AnthropicModell
from ki_dagen import DAGSPROMPTVERSJON
from ki_gemini import GeminiModell
from ki_lokal import OllamaModell
from ki_modell import ModellFeilet
from kilogg import Emne, KIRad, _tine
from lagring_sqlite import _KI_SKRIV, aapne_base, demo_sti
from test_ki_dagen import FREDAG, TEKSTEN, forsiden_med
from test_ki_visning import GRUNNLAG, VURDERING, kirad, skriv_kirad

# De nye tekstene, ordrett fra spesifikasjonen. Gruppens svar 14.12 kl. 02:25,
# steg 1: «svarte ikke» og «ga ingen tekst» er én tekst (INGEN_TEKST), og en
# avvist noekkel og en brukt opp kvote hos en KI-tjeneste har egne tekster.
# Kontrollen og vakten staar som foreslaatt kl. 02:05.
NESTE = "Neste børsdag får KI-tekst som vanlig."
INGEN_TEKST = f"KI-teksten kunne ikke lages for denne dagen: språkmodellen ga ingen tekst. {NESTE}"
NOEKKELEN = "KI-teksten kunne ikke lages for denne dagen: KI-tjenesten avviste nøkkelen. Sjekk nøkkelen i .env."
KVOTEN = "KI-teksten kunne ikke lages for denne dagen: kvoten hos KI-tjenesten er brukt opp."
# Ordlyden kl. 01:50 og 02:05 som svaret kl. 02:25 slo sammen med INGEN_TEKST.
SVARTE_IKKE = f"KI-teksten kunne ikke lages for denne dagen: språkmodellen svarte ikke. {NESTE}"
KONTROLLEN = f"KI-teksten for denne dagen ble stoppet av kontrollen og vises ikke. {NESTE}"
VAKTEN = f"KI-teksten for denne dagen vises ikke: den kunne leses som et råd. {NESTE}"
STEMMER_IKKE = (
    f"KI-teksten for denne dagen vises ikke: vurderingen er skrevet på nytt etter at teksten ble laget. {NESTE}"
)
STEMMER_IKKE_DAGEN = (
    f"KI-teksten for denne dagen vises ikke: det modellen fikk, er ikke det samme som siden viser nå. {NESTE}"
)
# Ordlyden fra 01:50, som ikke er sann for en dag som har en rad (FR-604).
LOEFTET = "Den prøves igjen ved neste henting."


# --- Grunnene, laget av koden som skriver dem ------------------------------


def _ollama(svar):
    """OllamaModell med en falsk hentefunksjon: et unntak reises, ellers gis svaret."""

    def hent(metode, url, json, tidsfrist):
        if isinstance(svar, BaseException):
            raise svar
        return svar

    return OllamaModell(hent=hent)


def _sky(klasse, svar):
    def hent(url, headere, json, tidsfrist):
        if isinstance(svar, BaseException):
            raise svar
        return svar

    return klasse("abc123", hent=hent)


def _grunnen(modell) -> str:
    """Grunnen i raden, slik ki_modell skriver den (_grunn)."""
    with pytest.raises(ModellFeilet) as feil:
        modell.lag_tekst("prompt")
    return ki_modell._grunn(str(feil.value))


SVARTE_IKKE_GRUNNER = {
    "ollama tidsavbrudd": lambda: _grunnen(_ollama(requests.Timeout())),
    "ollama svarer ikke": lambda: _grunnen(_ollama(requests.ConnectionError())),
    "ollama annen feil fra requests": lambda: _grunnen(_ollama(requests.TooManyRedirects())),
    "ollama modellen er ikke hentet": lambda: _grunnen(_ollama((404, {}))),
    "ollama HTTP 500": lambda: _grunnen(_ollama((500, {}))),
    "tjenesten tidsavbrudd": lambda: _grunnen(_sky(GeminiModell, requests.Timeout())),
    "tjenesten svarer ikke": lambda: _grunnen(_sky(GeminiModell, requests.ConnectionError())),
    "tjenesten feil fra requests": lambda: _grunnen(_sky(GeminiModell, requests.exceptions.InvalidHeader())),
    "ikke kalt etter én aksje": lambda: (
        ki_tekst._rad_uten_kall(
            Emne.aksje("EQNR", date(2026, 10, 31)), VURDERING, GRUNNLAG, OllamaModell(), "DNB"
        ).grunn
    ),
    "dagen ikke kalt etter én aksje": lambda: (
        ki_dagen.dagsrad_uten_kall(Emne.dagen(date(2026, 10, 30)), _DAGSGRUNNLAG, OllamaModell(), "DNB").grunn
    ),
}

INGEN_TEKST_GRUNNER = {
    "ollama svar uten tekst": lambda: _grunnen(_ollama((200, {}))),
    "tjenesten svaret kunne ikke leses": lambda: _grunnen(_sky(GeminiModell, (200, "x"))),
    "tjenesten kortet av": lambda: _grunnen(_sky(GeminiModell, (200, {"status": "incomplete"}))),
    "tjenesten ingen ferdig tekst": lambda: _grunnen(_sky(GeminiModell, (200, {"status": "failed"}))),
    "tjenesten svar uten tekst": lambda: _grunnen(_sky(GeminiModell, (200, {"status": "completed", "steps": []}))),
    "tjenesten avslo": lambda: _grunnen(_sky(AnthropicModell, (200, {"stop_reason": "refusal"}))),
    "tom tekst": lambda: ki_modell._grunn("tom tekst"),
    "ikke et Modellsvar": lambda: ki_modell._grunn("svaret var ikke et Modellsvar"),
    "ugyldige verdier": lambda: ki_modell._grunn("ugyldige verdier i svaret"),
    "modellen feilet uten mer": lambda: "modellen feilet",
    "ikke kalt etter tre svar uten tekst": lambda: (
        ki_tekst._rad_uten_kall(
            Emne.aksje("EQNR", date(2026, 10, 31)), VURDERING, GRUNNLAG, OllamaModell(), "DNB, MOWI og NHY"
        ).grunn
    ),
    "dagen ikke kalt etter tre svar uten tekst": lambda: (
        ki_dagen.dagsrad_uten_kall(
            Emne.dagen(date(2026, 10, 30)), _DAGSGRUNNLAG, OllamaModell(), "DNB, MOWI og NHY"
        ).grunn
    ),
}

_DAGSGRUNNLAG = {
    "aksjer": 2,
    "ukedag": "fredag",
    "skilte_seg_ut": 0,
    "skilte_seg_ut_positiv": 0,
    "skilte_seg_ut_negativ": 0,
    "skilte_seg_ut_blandet": 0,
}

# Svaret kl. 02:25: bare naar appen vet grunnen. Ollama har ingen noekkel og
# ingen kvote, saa en kode fra Ollama er INGEN_TEKST.
TJENESTEN_GRUNNER = {
    "tjenesten HTTP 401": (lambda: _grunnen(_sky(AnthropicModell, (401, {}))), NOEKKELEN),
    "tjenesten HTTP 403": (lambda: _grunnen(_sky(GeminiModell, (403, {}))), NOEKKELEN),
    "tjenesten HTTP 429": (lambda: _grunnen(_sky(AnthropicModell, (429, {}))), KVOTEN),
    "tjenesten HTTP 500": (lambda: _grunnen(_sky(GeminiModell, (500, {}))), INGEN_TEKST),
    "ollama HTTP 401": (lambda: _grunnen(_ollama((401, {}))), INGEN_TEKST),
    "ollama HTTP 429": (lambda: _grunnen(_ollama((429, {}))), INGEN_TEKST),
}

# Gruppens svar kl. 02:25: grunnene der modellen ikke svarte, gir den samme
# teksten som et svar uten tekst.
ALLE = (
    [(navn, lag, INGEN_TEKST) for navn, lag in SVARTE_IKKE_GRUNNER.items()]
    + [(navn, lag, INGEN_TEKST) for navn, lag in INGEN_TEKST_GRUNNER.items()]
    + [(navn, lag, tekst) for navn, (lag, tekst) in TJENESTEN_GRUNNER.items()]
)
IDER = [navn for navn, _, _ in ALLE]


class TestGrunnene:
    """AK1 og AK2: hver grunn appen skriver, gir sin tekst."""

    def test_grunnene_i_koden_er_de_testene_bruker(self):
        """Ville feilet hvis ki_modell eller ki_tekst skrev grunnene med andre
        ord enn testene lager dem med (tom tekst, ikke kalt)."""
        kilde = inspect.getsource(ki_modell)
        for grunn in ("tom tekst", "svaret var ikke et Modellsvar", "ugyldige verdier i svaret"):
            assert f'_grunn("{grunn}")' in kilde, grunn
        assert "ikke kalt, fordi den feilet for {foerste} i samme kjøring" in inspect.getsource(ki_tekst)
        assert "ikke kalt, fordi den feilet for {foerste} i samme kjøring" in inspect.getsource(ki_dagen)
        # Grensen gir tre symboler med «og», som testene over.
        assert ki_tekst.GRENSE_PAA_RAD == 3

    @pytest.mark.parametrize("navn, lag, tekst", ALLE, ids=IDER)
    def test_hver_grunn_gir_sin_tekst_paa_aksjesiden(self, navn, lag, tekst):
        """Ville feilet hvis en grunn ga «svarte ikke» i stedet for den ene
        teksten fra svaret kl. 02:25, eller en avvist noekkel eller en brukt
        opp kvote hos en KI-tjeneste ikke fikk sin tekst, eller en kode fra
        Ollama fikk dem."""
        grunn = lag()
        assert grunn.startswith("modellen feilet"), grunn
        ki = ki_visning.bygg_ki_visning(kirad(tekst=None, besto=False, grunn=grunn), VURDERING, andre_har_rader=True)
        assert ki.grunn == tekst, (navn, grunn)
        assert ki.grunn != SVARTE_IKKE
        assert ki_visning.GRUNNER[ki_visning.tjenestens_grunn(grunn)] == tekst, (navn, grunn)

    @pytest.mark.parametrize("navn, lag, tekst", ALLE, ids=IDER)
    def test_hver_grunn_gir_sin_tekst_for_dagen(self, navn, lag, tekst):
        """Ville feilet hvis «Børsdagen kort fortalt» sa «Dagen er uten
        KI-tekst.» for en rad der modellen feilet, eller en annen grunn enn
        aksjesiden."""
        rad = KIRad(
            emne=Emne.dagen(FREDAG),
            grunnlag=_DAGSGRUNNLAG,
            regelen="r",
            tekst=None,
            besto=False,
            grunn=lag(),
            promptversjon=DAGSPROMPTVERSJON,
            tjeneste="lokal",
            modell="gemma4:e4b",
        )
        visning = ki_visning.bygg_dagsvisning(rad, _DAGSGRUNNLAG)
        assert not visning.vist and visning.uten == tekst, navn

    def test_kontrollen_paa_begge_stedene(self):
        """AK3: ville feilet hvis siden ikke sa at kontrollen stoppet teksten."""
        ki = ki_visning.bygg_ki_visning(kirad(besto=False, grunn="1: retningen"), VURDERING, andre_har_rader=True)
        assert ki.grunn == KONTROLLEN and ki.tekst is None
        rad = KIRad(
            emne=Emne.dagen(FREDAG),
            grunnlag=_DAGSGRUNNLAG,
            regelen="r",
            tekst=TEKSTEN,
            besto=False,
            grunn="2: tallet",
            promptversjon=DAGSPROMPTVERSJON,
            tjeneste="lokal",
            modell="gemma4:e4b",
        )
        visning = ki_visning.bygg_dagsvisning(rad, _DAGSGRUNNLAG)
        assert not visning.vist and visning.uten == KONTROLLEN

    def test_ingen_tekst_lover_samme_dag(self):
        """Ville feilet hvis en tekst lovet at teksten prøves igjen for samme
        dag: en rad i KI-loggen står (FR-604, 0005_ki_logg.sql)."""
        for tekst in (INGEN_TEKST, NOEKKELEN, KVOTEN, KONTROLLEN, *ki_visning.GRUNNER.values()):
            assert LOEFTET not in tekst, tekst
        assert SVARTE_IKKE not in ki_visning.GRUNNER.values()
        assert not hasattr(ki_visning, "MODELLEN_SVARTE_IKKE")
        assert ki_visning.GRUNNER[ki_visning.MODELLEN_FEILET] == INGEN_TEKST
        assert ki_visning.GRUNNER[ki_visning.NOEKKELEN_AVVIST] == NOEKKELEN
        assert ki_visning.GRUNNER[ki_visning.KVOTEN_BRUKT_OPP] == KVOTEN
        assert ki_visning.GRUNNER[ki_visning.BESTO_IKKE] == KONTROLLEN
        # Gruppens svar kl. 02:05: de andre grunnene for en dag med rad, i samme form.
        assert ki_visning.GRUNNER[ki_visning.STOPPET_AV_VAKTEN] == VAKTEN
        assert ki_visning.GRUNNER[ki_visning.STEMMER_IKKE] == STEMMER_IKKE

    def test_tekstene_har_ingen_tall(self):
        """Regel 16 og 21: ville feilet med et tall i en av de nye tekstene."""
        for tekst in (INGEN_TEKST, NOEKKELEN, KVOTEN, KONTROLLEN, VAKTEN, STEMMER_IKKE, STEMMER_IKKE_DAGEN):
            assert not any(tegn.isdigit() for tegn in tekst), tekst

    def test_ingen_noekkel_skrives_ut(self):
        """Svaret kl. 02:25: ville feilet hvis teksten for en avvist noekkel
        viste noekkelen, eller grunnen fra raden (med HTTP-koden)."""
        grunn = _grunnen(_sky(AnthropicModell, (401, {})))
        ki = ki_visning.bygg_ki_visning(kirad(tekst=None, besto=False, grunn=grunn), VURDERING, andre_har_rader=True)
        assert "abc123" not in ki.grunn and "401" not in ki.grunn and "HTTP" not in ki.grunn

    def test_visningen_importerer_ikke_modellen(self):
        """AD-10 og AK6: ville feilet hvis siden leste grunnen ved å importere
        adapterne i stedet for å lese teksten i raden."""
        kilde = inspect.getsource(ki_visning)
        for navn in ("ki_modell", "ki_lokal", "ki_sky", "requests"):
            assert f"import {navn}" not in kilde and f"from {navn} " not in kilde, navn


# --- Den ekte versjonen -----------------------------------------------------


@pytest.fixture(autouse=True)
def fast_klokke(monkeypatch):
    """Som i test_ki_visning.py og test_ki_dagen.py: etter siste dag."""
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 12, 31, 12, 0).astimezone())


@pytest.fixture
def klient(monkeypatch):
    monkeypatch.delenv(app_modul.I_DEMO, raising=False)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


@pytest.fixture
def aksje():
    """EQNR med 61 dager og vurderingen for siste dag, som i test_ki_visning.py."""
    from test_app import HENTET, serie, skriv_serie, skriv_vurdering

    rader = serie([100.0] * 61)
    skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
    skriv_vurdering("EQNR", rader[-1].dato, VURDERING)
    return rader[-1].dato


def _side(klient, adresse) -> str:
    svar = klient.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.data.decode("utf-8")


def _boersdagen(side: str) -> str:
    return side.split('id="boersdagen-kort-fortalt"', 1)[1].split("</section>", 1)[0]


def _ki_delen(side: str) -> str:
    return side.split('<section class="ki"', 1)[1].split("</section>", 1)[0]


def _ingen_lenke(del_: str) -> None:
    assert "Slik slår du den på" not in del_
    assert ki_visning.DAGEN_UTEN_MODELL not in del_
    assert ki_visning.DAGEN_UTEN not in del_


class TestDenEkteVersjonen:
    @pytest.mark.parametrize("navn, lag, tekst", ALLE, ids=IDER)
    def test_aksjesiden(self, klient, aksje, navn, lag, tekst):
        """AK1, AK2 og AK5: ville feilet hvis aksjesiden viste grunnen fra
        raden, den gamle setningen eller lenken for en dag uten modell."""
        grunn = lag()
        skriv_kirad(kirad(aksje, tekst=None, besto=False, grunn=grunn))
        del_ = _ki_delen(_side(klient, "/aksje/EQNR"))
        assert f'<p class="uten">{tekst}</p>' in del_, navn
        assert grunn not in del_ and "modellen ga ingen tekst da hentingen gikk" not in del_
        _ingen_lenke(del_)

    def test_aksjesiden_kontrollen(self, klient, aksje):
        """AK3: ville feilet hvis aksjesiden sa «sa mer enn regelen» eller
        viste teksten kontrollen stoppet."""
        from test_ki_visning import TEKST

        skriv_kirad(kirad(aksje, besto=False, grunn="1: retningen"))
        del_ = _ki_delen(_side(klient, "/aksje/EQNR"))
        assert f'<p class="uten">{KONTROLLEN}</p>' in del_
        assert TEKST not in del_ and "1: retningen" not in del_
        _ingen_lenke(del_)

    def test_aksjesiden_vakten(self, klient, aksje):
        """Gruppens svar kl. 02:05: ville feilet hvis vakten på aksjesiden ikke
        sa det i samme form som de andre grunnene."""
        skriv_kirad(kirad(aksje, tekst="Dette er et kjøpssignal."))
        del_ = _ki_delen(_side(klient, "/aksje/EQNR"))
        assert f'<p class="uten">{VAKTEN}</p>' in del_ and "kjøpssignal" not in del_
        _ingen_lenke(del_)

    def test_aksjesiden_vurderingen_er_skrevet_paa_nytt(self, klient, aksje):
        """Gruppens svar kl. 02:05: som over, for en vurdering skrevet på nytt."""
        skriv_kirad(kirad(aksje, grunnlag={**GRUNNLAG, "trend": 0, "styrke": 1}))
        del_ = _ki_delen(_side(klient, "/aksje/EQNR"))
        assert f'<p class="uten">{STEMMER_IKKE}</p>' in del_
        _ingen_lenke(del_)

    @pytest.mark.parametrize("navn, lag, tekst", ALLE, ids=IDER)
    def test_boersdagen(self, klient, navn, lag, tekst):
        """AK1 og AK2: ville feilet hvis forsiden sa «Dagen er uten KI-tekst.»
        for en rad der modellen feilet."""
        grunnlag = forsiden_med(None)
        grunn = lag()
        skriv_kirad(
            KIRad(
                emne=Emne.dagen(FREDAG),
                grunnlag=grunnlag,
                regelen="r",
                tekst=None,
                besto=False,
                grunn=grunn,
                promptversjon=DAGSPROMPTVERSJON,
                tjeneste="lokal",
                modell="gemma4:e4b",
            )
        )
        del_ = _boersdagen(_side(klient, "/"))
        assert f'<p class="uten">{tekst}</p>' in del_, navn
        assert grunn not in del_
        _ingen_lenke(del_)

    def test_boersdagen_kontrollen(self, klient):
        """AK3: ville feilet hvis forsiden ikke sa at kontrollen stoppet teksten."""
        forsiden_med(TEKSTEN, besto=False)
        del_ = _boersdagen(_side(klient, "/"))
        assert f'<p class="uten">{KONTROLLEN}</p>' in del_ and "ki-tekst" not in del_ and "ki-oppsett" not in del_
        _ingen_lenke(del_)

    def test_boersdagen_vakten(self, klient):
        """AK4: ville feilet hvis forsiden ikke sa at vakten stoppet teksten."""
        forsiden_med(TEKSTEN + " Kjøp energi.")
        del_ = _boersdagen(_side(klient, "/"))
        assert f'<p class="uten">{VAKTEN}</p>' in del_ and "Kjøp" not in del_
        _ingen_lenke(del_)

    def test_boersdagen_grunnlaget_stemmer_ikke(self, klient):
        """AK4: ville feilet hvis forsiden ikke sa at det modellen fikk, ikke er
        det siden viser."""
        grunnlag = forsiden_med(None)
        forsiden_med(TEKSTEN, grunnlag={**grunnlag, "skilte_seg_ut": 2, "skilte_seg_ut_positiv": 2})
        del_ = _boersdagen(_side(klient, "/"))
        assert f'<p class="uten">{STEMMER_IKKE_DAGEN}</p>' in del_
        _ingen_lenke(del_)

    def test_uten_rad_som_i_dag(self, klient):
        """AK5: ville feilet hvis en dag uten rad mistet lenken «Slik slår du
        den på» (ingen modell eller nøkkel, som i dag)."""
        forsiden_med(None)
        del_ = _boersdagen(_side(klient, "/"))
        assert ki_visning.DAGEN_UTEN_MODELL in del_ and "Slik slår du den på" in del_
        assert SVARTE_IKKE not in del_ and INGEN_TEKST not in del_ and NOEKKELEN not in del_


class TestDagenUtenModell:
    """Funnet fra testen av main 14.12 (gruppens notater kl. 18:05,
    `docs/brukertest.md`): «Børsdagen kort fortalt» var tom hos en ny bruker
    uten Gemma. Med eller uten en rad i KI-loggen skal delen si hvorfor
    teksten mangler, ikke bare «Dagen er uten KI-tekst.» (DAGEN_UTEN)."""

    def test_uten_rad_sier_grunnen_og_har_lenken(self, klient):
        """Ville feilet hvis en dag uten rad og uten modell bare sa «Dagen er
        uten KI-tekst.», eller manglet lenken «Slik slår du den på»."""
        forsiden_med(None)
        del_ = _boersdagen(_side(klient, "/"))
        assert f'<p class="uten">{ki_visning.DAGEN_UTEN}</p>' not in del_
        assert ki_visning.DAGEN_UTEN_MODELL in del_ and "Slik slår du den på" in del_

    def test_modellen_er_ikke_hentet_sier_grunnen(self, klient):
        """Ville feilet hvis en dagsrad med grunnen fra Ollama når Gemma ikke
        er hentet (HTTP 404, «modellen er ikke hentet») ga «Dagen er uten
        KI-tekst.» i stedet for teksten fra svaret kl. 02:25."""
        grunnlag = forsiden_med(None)
        grunn = _grunnen(_ollama((404, {})))
        assert "modellen er ikke hentet" in grunn
        skriv_kirad(
            KIRad(
                emne=Emne.dagen(FREDAG),
                grunnlag=grunnlag,
                regelen="r",
                tekst=None,
                besto=False,
                grunn=grunn,
                promptversjon=DAGSPROMPTVERSJON,
                tjeneste="lokal",
                modell="gemma4:e4b",
            )
        )
        del_ = _boersdagen(_side(klient, "/"))
        assert f'<p class="uten">{INGEN_TEKST}</p>' in del_
        assert f'<p class="uten">{ki_visning.DAGEN_UTEN}</p>' not in del_ and grunn not in del_


# --- Demoen ------------------------------------------------------------------


@pytest.fixture(scope="module")
def demomal(tmp_path_factory):
    """En demobase uten KI-radene, laget én gang og kopiert for hver test."""
    sti = tmp_path_factory.mktemp("demo-8-49") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None, med_ki=False)
    return sti


@pytest.fixture
def demoklient(monkeypatch, demomal):
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    # Som i test_demo_ki.py: datoene paa sidene uten aaret.
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(demomal, sti)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _skriv_i_demoen(rad: KIRad) -> None:
    """Raden rett i demobasen, med adapterens egen INSERT, som skriv_kirad."""
    tilkobling = aapne_base(demo_sti())
    try:
        tilkobling.execute(
            _KI_SKRIV,
            (
                rad.emne.slag,
                rad.emne.dato.isoformat(),
                rad.emne.symbol,
                rad.emne.melding_id,
                rad.grunnlag_som_json(),
                rad.regelen,
                rad.tekst,
                int(rad.besto),
                rad.grunn,
                rad.promptversjon,
                rad.tjeneste,
                rad.modell,
                None,
                None,
                None,
                None,
                None,
            ),
        )
        tilkobling.commit()
    finally:
        tilkobling.close()


def _endret(rad: KIRad, **felt) -> KIRad:
    """Raden fra demofila med andre felt. Grunnlaget tines, fordi KIRad ikke
    godtar tuplene i et frosset grunnlag."""
    verdier = {navn: getattr(rad, navn) for navn in KIRad.__dataclass_fields__}
    verdier.update(grunnlag=_tine(rad.grunnlag), **felt)
    return KIRad(**verdier)


@pytest.fixture(scope="module")
def demoraden():
    return demo_ki.les_radene()[0]


@pytest.fixture(scope="module")
def dagsraden():
    return demo_ki.les_dagsraden()


class TestDemoen:
    def test_demobasen_har_ingen_rader_foer_testen(self, demoklient):
        """Ville feilet hvis testene under leste radene fra demofila og ikke
        raden testen skriver."""
        tilkobling = sqlite3.connect(demo_sti())
        try:
            assert tilkobling.execute("SELECT COUNT(*) FROM ki_logg").fetchone() == (0,)
        finally:
            tilkobling.close()

    @pytest.mark.parametrize("navn, lag, tekst", ALLE, ids=IDER)
    def test_aksjesiden(self, demoklient, demoraden, navn, lag, tekst):
        """AK1 og AK2 i demoen: ville feilet hvis demoen sa at den bare har
        KI-tekst for siste børsdag, eller viste grunnen fra raden."""
        grunn = lag()
        _skriv_i_demoen(_endret(demoraden, tekst=None, besto=False, grunn=grunn))
        del_ = _ki_delen(_side(demoklient, f"/aksje/{demoraden.emne.symbol}"))
        assert f'<p class="uten">{tekst}</p>' in del_, navn
        assert grunn not in del_ and ki_visning.GRUNNER[ki_visning.INGEN_I_DEMOEN] not in del_
        _ingen_lenke(del_)

    def test_aksjesiden_kontrollen(self, demoklient, demoraden):
        """AK3 i demoen."""
        _skriv_i_demoen(_endret(demoraden, besto=False, grunn="1: retningen"))
        del_ = _ki_delen(_side(demoklient, f"/aksje/{demoraden.emne.symbol}"))
        assert f'<p class="uten">{KONTROLLEN}</p>' in del_ and 'class="ki-tekst"' not in del_

    @pytest.mark.parametrize("navn, lag, tekst", ALLE, ids=IDER)
    def test_boersdagen(self, demoklient, dagsraden, navn, lag, tekst):
        """AK1 og AK2 i demoen, på forsiden."""
        grunn = lag()
        _skriv_i_demoen(_endret(dagsraden, tekst=None, besto=False, grunn=grunn))
        del_ = _boersdagen(_side(demoklient, "/"))
        assert f'<p class="uten">{tekst}</p>' in del_, navn
        assert grunn not in del_
        _ingen_lenke(del_)

    def test_boersdagen_kontrollen(self, demoklient, dagsraden):
        """AK3 i demoen, på forsiden."""
        _skriv_i_demoen(_endret(dagsraden, besto=False, grunn="2: tallet"))
        del_ = _boersdagen(_side(demoklient, "/"))
        assert f'<p class="uten">{KONTROLLEN}</p>' in del_ and 'class="ki-tekst"' not in del_


# --- Steg 2: bunnlinja (gruppens svar 14.12 kl. 01:50, steg 2) ---------------

LINJA = "Versjon 1 er ferdig"
SIDENE = ("/", "/min-liste", "/folg", "/innstillinger")
# 404-sidene i appen er Flasks egen side uten rammen (abort(404)), så de har
# ingen footer; der sjekkes bare at linja ikke står.
UKJENT = "/finnes-ikke-8-49"


def _bunnen(klient, adresse: str) -> str:
    svar = klient.get(adresse)
    assert svar.status_code in (200, 404), adresse
    return svar.data.decode("utf-8")


class TestBunnlinja:
    """AK7 og AK8."""

    def test_borte_i_den_ekte_versjonen(self, klient, aksje):
        """AK7: ville feilet hvis «Versjon 1 er ferdig.» eller under-arbeid sto
        på en side i den ekte versjonen, også aksjesiden og feilsiden, eller
        footer-en som gir luften under siden, var borte."""
        for adresse in (*SIDENE, "/aksje/EQNR"):
            html = _bunnen(klient, adresse)
            assert LINJA not in html and "under-arbeid" not in html, adresse
            assert '<footer class="bunnlinje">' in html, adresse
        html = _bunnen(klient, UKJENT)
        assert LINJA not in html and "under-arbeid" not in html

    def test_borte_i_demoen(self, demoklient, demoraden):
        """AK7 i demoen."""
        for adresse in (*SIDENE, f"/aksje/{demoraden.emne.symbol}"):
            html = _bunnen(demoklient, adresse)
            assert LINJA not in html and "under-arbeid" not in html, adresse
            assert '<footer class="bunnlinje">' in html, adresse
        html = _bunnen(demoklient, UKJENT)
        assert LINJA not in html and "under-arbeid" not in html

    def test_innstillingen_og_regelen_er_tatt_bort(self):
        """AK7: ville feilet hvis UNDER_ARBEID eller UNDER_ARBEID_TEKST sto
        igjen i app.py, avsnittet i _ramme.html eller regelen i stil.css."""
        from pathlib import Path

        rot = Path(__file__).resolve().parent.parent
        assert not hasattr(app_modul, "UNDER_ARBEID") and not hasattr(app_modul, "UNDER_ARBEID_TEKST")
        assert "under_arbeid" not in (rot / "src" / "templates" / "_ramme.html").read_text(encoding="utf-8")
        assert "footer.bunnlinje p" not in (rot / "src" / "static" / "stil.css").read_text(encoding="utf-8")

    def test_readme_beholder_setningen(self):
        """AK8: ville feilet hvis README-en mistet linja om hvor mange punkter
        som er ferdige, under «Status»; det er bare bunnen av sidene i appen som
        endres. Gruppens svar 15.12 kl. 10:19: linja sier ikke lenger «Versjon 1
        er ferdig», og setningen står ikke noe sted i README-en."""
        from pathlib import Path

        readme = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")
        assert re.search(r"\d+ punkter er ferdige, i tillegg til \d+ ekstra\.", readme)
        assert "Versjon 1 er ferdig" not in readme
