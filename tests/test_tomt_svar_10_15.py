"""Story 10.15 (G11 i kodegjennomgangen av v1): et tomt svar eller et avslag
gjelder bare den ene aksjen - FR-604, NFR-04, AD-8.

Gruppens svar 24.11 kl. 21:47 paa spoersmaal 4: en tidsfrist eller en
nettfeil stopper KI-teksten for resten av kvelden som foer, og et tomt svar
eller et avslag gjelder bare den ene aksjen.

Hentingen kjoeres selv (kjoer fra test_ki_tekst.py), med en falsk EODHD og
en falsk modell eller en falsk hentefunksjon, mot en testbase under tmp_path
(regel 22) og med et fast oeyeblikk. Ingen test kaller en modell eller nettet.

SvaretFeilet og lag_ki_rad_med_slag slaas opp med getattr, saa fila kan
samles ogsaa mot koden foer rettingen, og testene feiler da paa det koden
gjoer, ikke paa en import.
"""

import re
from datetime import datetime

import pytest
import requests

import app as app_modul
import ki_modell
import ki_tekst
from dokumentene import installasjonen
from ki_dagen import REGLER_DAGEN
from ki_lokal import OllamaModell
from ki_modell import ModellFeilet, Modellsvar, lag_ki_rad
from ki_visning import GRUNNER, INGEN_RAD, MODELLEN_FEILET, VIST, bygg_ki_visning
from kilogg import KIRad
from kursdata import AKSJEUNIVERS
from lagring_sqlite import SqliteVurderingslager, aapne_base
from test_app import HENTET, serie, skriv_serie, skriv_vurdering
from test_ki_dagen import dagens_rad
from test_ki_lokal import FalskOllama
from test_ki_tekst import GOD_TEKST, OEYEBLIKK, TIRSDAG, FalskModell, kjoer, radene
from test_ki_tjenestene import (
    EMNE,
    REGELEN,
    ROT,
    TEKST,
    TJENESTENE,
    FalskHent,
    anthropic_svar,
    gemini_svar,
    modell_for,
    noekkel_for,
    openai_svar,
)
from test_ki_visning import GRUNNLAG, VURDERING, kirad, side, skriv_kirad

SvaretFeilet = getattr(ki_modell, "SvaretFeilet", None)
TOM = "modellen feilet: tom tekst"
# Slik prompten for dagen begynner (som _Teller i test_ki_dagen.py).
DAGSSTART = REGLER_DAGEN.split("{bransjeformen}")[0]
STOPPES = "Kjøp aksjen nå, den stiger 50 % i morgen."


def bare_svaret(feil: Exception) -> bool:
    """Slaget, lest av typen. Usann mot koden foer rettingen."""
    return SvaretFeilet is not None and isinstance(feil, SvaretFeilet)


def svaret_feilet(tekst: str) -> Exception:
    if SvaretFeilet is None:
        pytest.fail("ki_modell.SvaretFeilet finnes ikke: feilen har ikke noe slag")
    return SvaretFeilet(tekst)


class Manus(FalskModell):
    """Svarer etter en liste, ett utfall per kall for en aksje: en tekst,
    en tom tekst eller en feil. Etter lista gjelder ellers. Prompten for
    dagen telles for seg og faar en tekst."""

    def __init__(self, utfall=(), ellers=GOD_TEKST):
        super().__init__()
        self.utfall, self.ellers = list(utfall), ellers
        self.aksjekall = self.dagkall = 0

    def lag_tekst(self, prompt):
        if prompt.startswith(DAGSSTART):
            self.dagkall += 1
            return Modellsvar(tekst="Hovedindeksen steg tirsdag.", modell="gemma4:e4b")
        nr = self.aksjekall
        self.aksjekall += 1
        hva = self.utfall[nr] if nr < len(self.utfall) else self.ellers
        if isinstance(hva, Exception):
            raise hva
        self.tekst = hva
        return super().lag_tekst(prompt)


class HentEtterManus:
    """Falsk hentefunksjon for tjenestene med egen noekkel: svaret, eller
    utfallet for kallet med det nummeret (status og svar, eller en feil)."""

    def __init__(self, svar, utfall=None):
        self.svar, self.utfall = svar, dict(utfall or {})
        self.kall: list[tuple] = []

    def __call__(self, url, headere, json, tidsfrist):
        nr = len(self.kall)
        self.kall.append((url, headere, json, tidsfrist))
        hva = self.utfall.get(nr, (200, self.svar))
        if isinstance(hva, Exception):
            raise hva
        return hva


class OllamaEtterManus(FalskOllama):
    """Falsk Ollama: utfallet for kallet til /api/generate med det nummeret
    (status og svar, eller en feil), ellers en tekst. Story 8.51: lastingen
    foer foerste tekst, uten prompt, telles ikke, fordi den ikke er en tekst."""

    def __init__(self, utfall):
        super().__init__(tekst=GOD_TEKST)
        self.utfall, self.generate = dict(utfall), 0

    def __call__(self, metode, url, json, tidsfrist):
        if url.endswith("/api/generate") and "prompt" in (json or {}):
            nr = self.generate
            self.generate += 1
            if nr in self.utfall:
                self.kall.append((metode, url, json, tidsfrist))
                hva = self.utfall[nr]
                if isinstance(hva, Exception):
                    raise hva
                return hva
        return super().__call__(metode, url, json, tidsfrist)


def avslag(tjeneste):
    if tjeneste == "anthropic":
        return anthropic_svar(stopp="refusal")
    return {
        "model": "gpt-6-luna",
        "status": "completed",
        "output": [{"type": "message", "content": [{"type": "refusal", "refusal": "nei"}]}],
    }


def kortet_av(tjeneste):
    if tjeneste == "anthropic":
        return anthropic_svar(stopp="max_tokens")
    return (gemini_svar if tjeneste == "gemini" else openai_svar)(status="incomplete")


def uten_tekst(tjeneste):
    if tjeneste == "anthropic":
        return {"model": "claude-haiku-5-5", "content": [], "stop_reason": "end_turn"}
    if tjeneste == "gemini":
        return {"model": "gemini-3.5-flash-lite", "status": "completed", "steps": []}
    return {"model": "gpt-6-luna", "status": "completed", "output": []}


def feilen(modell) -> ModellFeilet:
    with pytest.raises(ModellFeilet) as info:
        modell.lag_tekst("p")
    return info.value


def ikke_kalt(rader) -> list[KIRad]:
    return [r for r in rader if r is not None and "ikke kalt" in (r.grunn or "")]


@pytest.fixture
def stier(tmp_path):
    """Som i test_ki_tekst.py: raamappa og testbasen i tmp_path (regel 22)."""
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


@pytest.fixture(params=sorted(TJENESTENE))
def tjeneste(request):
    return request.param


class TestEtTomtSvar:
    """(a) Et tomt svar gjelder bare den ene aksjen."""

    def test_de_andre_aksjene_og_dagen_faar_teksten_sin(self, stier):
        """Ville feilet hvis ett tomt svar stoppet resten: da ble modellen
        kalt 3 ganger og ikke 15, de 12 siste fikk «ikke kalt», og teksten
        om dagen ble ikke laget."""
        raa, base = stier
        modell = Manus([GOD_TEKST, GOD_TEKST, ""])
        kode, _, ut = kjoer(raa, base, modell)
        rader = radene(base)
        tomme = [s for s, r in rader.items() if r.grunn == TOM]
        assert kode == 0 and (modell.aksjekall, modell.dagkall) == (15, 1)
        assert len(tomme) == 1 and rader[tomme[0]].modellen_feilet
        assert sum(r.besto and r.tekst == GOD_TEKST for r in rader.values()) == 14
        assert ikke_kalt(rader.values()) == []
        assert dagens_rad(base).besto
        assert "14 besto kontrollen, 0 ble stoppet av kontrollen, og modellen feilet for 1." in ut
        assert "Teksten om dagen: besto kontrollen." in ut

    def test_utskriften_sier_at_det_gjaldt_bare_det_ene_svaret(self, stier):
        """Ville feilet hvis utskriften ikke skilte et tomt svar fra en
        tjeneste som feilet, eller sa at resten ikke ble kalt."""
        raa, base = stier
        _, _, ut = kjoer(raa, base, Manus(["", GOD_TEKST, ""]))
        assert "modellen feilet for 2. For 2 av dem gjaldt det bare det ene svaret" in ut
        assert "ikke kalt for resten" not in ut

    def test_ollama_med_et_tomt_svar_og_et_svar_uten_tekst(self, stier):
        """Den ekte adapteren mot en falsk Ollama. Ville feilet hvis en tom
        tekst eller et svar uten feltet response stoppet resten."""
        raa, base = stier
        hent = OllamaEtterManus({1: (200, {"response": ""}), 4: (200, {"done": True})})
        kode, _, _ = kjoer(raa, base, OllamaModell(hent=hent))
        rader = list(radene(base).values())
        assert kode == 0 and hent.generate == 16
        assert sum(r.grunn == TOM for r in rader) == 1
        assert sum(r.grunn == "modellen feilet: svaret fra Ollama hadde ingen tekst" for r in rader) == 1
        assert sum(r.besto for r in rader) == 13 and ikke_kalt(rader) == []
        assert ikke_kalt([dagens_rad(base)]) == []

    def test_en_modell_uten_slag_stopper_som_foer(self, stier):
        """En modell som reiser ModellFeilet uten slag, regnes som at
        tjenesten feilet. Ville feilet hvis hver feil ble regnet som bare
        det ene svaret, saa en adapter som ikke kjenner slaget, ble kalt
        for hver aksje."""
        raa, base = stier
        modell = Manus([ModellFeilet("noe gikk galt")])
        kjoer(raa, base, modell)
        assert (modell.aksjekall, modell.dagkall) == (1, 0)
        assert len(ikke_kalt(radene(base).values())) == 14


class TestEtAvslag:
    """(b) Et avslag gjelder bare den ene aksjen."""

    @pytest.mark.parametrize("hvem", ["anthropic", "openai"])
    def test_avslaget_gjelder_bare_den_ene_aksjen(self, hvem, stier):
        """Ville feilet hvis ett avslag stoppet resten: da ble tjenesten kalt
        2 ganger og ikke 16, og 13 aksjer og dagen fikk «ikke kalt»."""
        navn = TJENESTENE[hvem][1].NAVN
        raa, base = stier
        hent = HentEtterManus(TJENESTENE[hvem][2](), {1: (200, avslag(hvem))})
        kode, _, ut = kjoer(raa, base, modell_for(hvem, hent))
        rader = list(radene(base).values())
        assert kode == 0 and len(hent.kall) == 16
        assert sum(r.grunn == f"modellen feilet: {navn} avslo" for r in rader) == 1
        assert sum(r.tekst == TEKST for r in rader) == 14
        assert ikke_kalt([*rader, dagens_rad(base)]) == []
        assert "modellen feilet for 1." in ut

    def test_et_svar_som_ble_kortet_av_gjelder_bare_den_ene_aksjen(self, tjeneste, stier):
        """Punkt 7 i spesifikasjonen. Ville feilet hvis ett svar som ble
        kortet av, stoppet resten."""
        navn = TJENESTENE[tjeneste][1].NAVN
        raa, base = stier
        hent = HentEtterManus(TJENESTENE[tjeneste][2](), {0: (200, kortet_av(tjeneste))})
        kjoer(raa, base, modell_for(tjeneste, hent))
        rader = list(radene(base).values())
        assert len(hent.kall) == 16
        assert sum(r.grunn == f"modellen feilet: svaret fra {navn} ble kortet av" for r in rader) == 1
        assert sum(r.tekst == TEKST for r in rader) == 14

    def test_et_svar_uten_tekst_gjelder_bare_den_ene_aksjen(self, tjeneste, stier):
        """Ville feilet hvis ett svar uten tekstdeler stoppet resten."""
        raa, base = stier
        hent = HentEtterManus(TJENESTENE[tjeneste][2](), {2: (200, uten_tekst(tjeneste))})
        kjoer(raa, base, modell_for(tjeneste, hent))
        rader = list(radene(base).values())
        assert len(hent.kall) == 16
        assert sum(r.tekst == TEKST for r in rader) == 14 and ikke_kalt(rader) == []


class TestTjenestenFeiler:
    """(c) Et tidsavbrudd eller en nettfeil stopper resten som foer."""

    @pytest.mark.parametrize(
        ("feil", "grunn"),
        [
            (requests.Timeout("for sent"), "modellen feilet: tidsavbrudd etter 180 s"),
            (requests.ConnectionError("borte"), "modellen feilet: Ollama svarer ikke (kjører den?)"),
        ],
    )
    def test_ollama_kalles_ikke_en_gang_per_aksje(self, feil, grunn, stier):
        """Ville feilet hvis en modell som henger, ble kalt for hver aksje:
        da ventet hentingen paa tidsfristen 15 ganger (BH3 i spec-10-2b)."""
        raa, base = stier
        hent = OllamaEtterManus({0: feil})
        kode, _, ut = kjoer(raa, base, OllamaModell(hent=hent))
        rader = list(radene(base).values())
        assert kode == 0 and hent.generate == 1
        assert sum(r.grunn == grunn for r in rader) == 1 and len(ikke_kalt(rader)) == 14
        assert ikke_kalt([dagens_rad(base)]) != []
        assert "modellen feilet for 15." in ut and "bare det ene svaret" not in ut

    def test_et_tidsavbrudd_midt_i_kjoeringen(self, stier):
        """Ville feilet hvis tekstene foer feilen ikke ble skrevet, eller
        modellen ble kalt etter tidsavbruddet."""
        raa, base = stier
        hent = OllamaEtterManus({2: requests.Timeout("for sent")})
        kjoer(raa, base, OllamaModell(hent=hent))
        rader = list(radene(base).values())
        assert hent.generate == 3
        assert sum(r.besto for r in rader) == 2 and len(ikke_kalt(rader)) == 12

    @pytest.mark.parametrize("feil", [requests.Timeout("for sent"), requests.ConnectionError("borte")])
    def test_tjenestene_med_noekkel_kalles_ikke_en_gang_per_aksje(self, tjeneste, feil, stier):
        """Ville feilet hvis et tidsavbrudd eller en nettfeil hos Gemini,
        Anthropic eller OpenAI ga ett kall per aksje."""
        raa, base = stier
        hent = HentEtterManus(TJENESTENE[tjeneste][2](), {0: feil})
        kjoer(raa, base, modell_for(tjeneste, hent))
        assert len(hent.kall) == 1
        assert len(ikke_kalt(radene(base).values())) == 14 and ikke_kalt([dagens_rad(base)]) != []

    def test_et_tomt_svar_foer_et_tidsavbrudd(self, stier):
        """Ville feilet hvis et tomt svar foerst gjorde at tidsavbruddet
        etterpaa ikke stoppet resten."""
        raa, base = stier
        hent = OllamaEtterManus({0: (200, {"response": ""}), 1: requests.Timeout("for sent")})
        kjoer(raa, base, OllamaModell(hent=hent))
        rader = list(radene(base).values())
        assert hent.generate == 2
        assert sum(r.grunn == TOM for r in rader) == 1 and len(ikke_kalt(rader)) == 13


class TestEnAvvistNoekkel:
    """(d) Punkt 6 i spesifikasjonen: en avvist noekkel gjelder tjenesten."""

    @pytest.mark.parametrize("status", [401, 403, 404, 429, 500, 503])
    def test_en_status_fra_tjenesten_stopper_resten(self, tjeneste, status, stier):
        """Ville feilet hvis en avvist noekkel, en brukt kvote eller en feil
        hos tjenesten ga ett kall per aksje, med samme svar hver gang."""
        navn = TJENESTENE[tjeneste][1].NAVN
        raa, base = stier
        hent = HentEtterManus(TJENESTENE[tjeneste][2](), {0: (status, {})})
        kjoer(raa, base, modell_for(tjeneste, hent))
        rader = list(radene(base).values())
        assert len(hent.kall) == 1
        assert sum(r.grunn == f"modellen feilet: {navn} svarte HTTP {status}" for r in rader) == 1
        assert len(ikke_kalt(rader)) == 14 and ikke_kalt([dagens_rad(base)]) != []


class TestGrensen:
    """(e) Punkt 5 i spesifikasjonen: tre svar uten tekst paa rad stopper resten."""

    def test_grensen_er_tre(self):
        """Ville feilet hvis grensen manglet eller var endret uten at
        spesifikasjonen og installasjonen ble det."""
        assert getattr(ki_tekst, "GRENSE_PAA_RAD", None) == 3

    def test_en_modell_som_alltid_svarer_tomt_kalles_tre_ganger(self, stier):
        """Ville feilet hvis modellen ble kalt én gang per aksje uten nytte,
        eller ble kalt for dagen etter at den var stoppet."""
        raa, base = stier
        modell = Manus(ellers="")
        kode, _, ut = kjoer(raa, base, modell)
        rader = radene(base)
        tomme = [s for s, r in rader.items() if r.grunn == TOM]
        stoppet = ikke_kalt(rader.values())
        assert kode == 0 and (modell.aksjekall, modell.dagkall) == (3, 0)
        assert len(tomme) == 3 and len(stoppet) == 12
        assert all(symbol in rad.grunn for rad in stoppet for symbol in tomme)
        assert all(symbol in dagens_rad(base).grunn for symbol in tomme)
        assert "modellen feilet for 15. For 3 av dem gjaldt det bare det ene svaret" in ut
        assert "Etter 3 slike på rad ble modellen ikke kalt for resten." in ut

    def test_tre_paa_rad_midt_i_lista(self, stier):
        """Ville feilet hvis bare de tre foerste aksjene ble talt."""
        raa, base = stier
        modell = Manus([GOD_TEKST, GOD_TEKST, "", "", ""])
        kjoer(raa, base, modell)
        rader = list(radene(base).values())
        assert (modell.aksjekall, modell.dagkall) == (5, 0)
        assert sum(r.besto for r in rader) == 2 and len(ikke_kalt(rader)) == 10

    def test_en_tekst_nullstiller_tellingen(self, stier):
        """Ville feilet hvis tellingen gjaldt hele kjoeringen og ikke svar
        paa rad: da stoppet det fjerde tomme svaret resten."""
        raa, base = stier
        modell = Manus(["", "", GOD_TEKST, "", "", GOD_TEKST, "", ""])
        kjoer(raa, base, modell)
        rader = list(radene(base).values())
        assert (modell.aksjekall, modell.dagkall) == (15, 1)
        assert sum(r.grunn == TOM for r in rader) == 6 and ikke_kalt(rader) == []

    def test_en_tekst_kontrollen_stopper_nullstiller_ogsaa(self, stier):
        """Modellen svarte med en tekst, saa svaret er ikke uten tekst.
        Ville feilet hvis en tekst som ikke besto kontrollen, ble talt med."""
        raa, base = stier
        modell = Manus(["", "", STOPPES, "", ""])
        kjoer(raa, base, modell)
        rader = list(radene(base).values())
        assert (modell.aksjekall, modell.dagkall) == (15, 1)
        assert sum(r.tekst == STOPPES and not r.besto for r in rader) == 1

    def test_et_tomt_svar_for_siste_aksje_og_dagen_kalles(self, stier):
        """Gjennomgangen 30.11 (VG2). Ville feilet hvis et tomt svar for den
        siste aksjen gjorde at teksten om dagen ikke ble laget."""
        raa, base = stier
        modell = Manus([GOD_TEKST] * 14 + [""])
        kjoer(raa, base, modell)
        rader = list(radene(base).values())
        assert (modell.aksjekall, modell.dagkall) == (15, 1)
        assert sum(r.grunn == TOM for r in rader) == 1 and dagens_rad(base).besto

    def test_grensen_naadd_paa_siste_aksje_og_dagen_kalles_ikke(self, stier):
        """Gjennomgangen 30.11 (VG2). Ville feilet hvis grensen bare gjaldt
        naar det var aksjer igjen, saa modellen ble kalt for dagen etter tre
        svar uten tekst paa rad."""
        raa, base = stier
        modell = Manus([GOD_TEKST] * 12 + ["", "", ""])
        kjoer(raa, base, modell)
        rader = list(radene(base).values())
        assert (modell.aksjekall, modell.dagkall) == (15, 0)
        assert sum(r.grunn == TOM for r in rader) == 3 and ikke_kalt(rader) == []
        assert ikke_kalt([dagens_rad(base)]) != []

    @pytest.mark.parametrize("hvem", ["anthropic", "openai"])
    def test_tre_avslag_paa_rad_stopper_resten(self, hvem, stier):
        """Ville feilet hvis grensen bare gjaldt tomme svar og ikke avslag."""
        raa, base = stier
        hent = HentEtterManus(avslag(hvem))
        kjoer(raa, base, modell_for(hvem, hent))
        assert len(hent.kall) == 3
        assert len(ikke_kalt(radene(base).values())) == 12 and ikke_kalt([dagens_rad(base)]) != []


LOKALE_GRUNNER = [
    ("tidsavbrudd", dict(feil=requests.Timeout("for sent")), False),
    ("svarer ikke", dict(feil=requests.ConnectionError("borte")), False),
    ("annen feil", dict(feil=requests.TooManyRedirects("rundt")), False),
    ("ikke hentet", dict(status=404), False),
    ("HTTP 401", dict(status=401), False),
    ("HTTP 500", dict(status=500), False),
    ("ingen tekst", dict(tekst=None), True),
]


def _sky_grunner():
    """Hver grunn i ki_sky.py og de tre adapterne, med slaget fra tabellen i
    spesifikasjonen: navn, tjenestene den gjelder, FalskHent og slaget."""
    alle = sorted(TJENESTENE)
    grunner = [
        ("tidsavbrudd", alle, lambda t: FalskHent(feil=requests.Timeout("for sent")), False),
        ("svarer ikke", alle, lambda t: FalskHent(feil=requests.ConnectionError("borte")), False),
        ("annen feil", alle, lambda t: FalskHent(feil=requests.TooManyRedirects("rundt")), False),
        ("kunne ikke leses", alle, lambda t: FalskHent("ikke et objekt"), False),
        ("ingen tekst", alle, lambda t: FalskHent(uten_tekst(t)), True),
        ("kortet av", alle, lambda t: FalskHent(kortet_av(t)), True),
        ("avslo", ["anthropic", "openai"], lambda t: FalskHent(avslag(t)), True),
        # Gjennomgangen 30.11 (VG1): de to grunnene som ikke var laast. En
        # enslig surrogat kan ikke skrives som UTF-8, og UnicodeError fra
        # hentefunksjonen fanges i ki_sky.kall.
        ("tegn som ikke kan lagres", alle, lambda t: FalskHent(TJENESTENE[t][2]("En tekst \udc80 her.")), True),
        ("UnicodeError i kallet", alle, lambda t: FalskHent(feil=UnicodeError("tegn")), False),
        (
            "ingen ferdig tekst",
            ["gemini", "openai"],
            lambda t: FalskHent((gemini_svar if t == "gemini" else openai_svar)(status="failed")),
            False,
        ),
    ]
    for status in (400, 401, 403, 404, 429, 500, 503):
        grunner.append((f"HTTP {status}", alle, lambda t, s=status: FalskHent({}, status=s), False))
    return [pytest.param(t, hent, slag, id=f"{t}-{navn}") for navn, hvem, hent, slag in grunner for t in hvem]


class TestSlagetForHverTjeneste:
    """(f) Hver tjeneste gir slaget i tabellen i spesifikasjonen."""

    def test_svaret_feilet_er_en_modell_feilet(self):
        """Ville feilet hvis slaget ikke sto paa unntaket som en egen type,
        eller en SvaretFeilet ikke ble fanget der ModellFeilet fanges."""
        assert SvaretFeilet is not None and issubclass(SvaretFeilet, ModellFeilet)
        assert not bare_svaret(ModellFeilet("x")) and bare_svaret(SvaretFeilet("x"))

    @pytest.mark.parametrize(("oppsett", "slag"), [pytest.param(o, s, id=n) for n, o, s in LOKALE_GRUNNER])
    def test_den_lokale_modellen(self, oppsett, slag):
        """Ville feilet hvis en grunn hos Ollama fikk feil slag: et svar uten
        tekst som stoppet resten, eller et tidsavbrudd som ikke gjorde det."""
        assert bare_svaret(feilen(OllamaModell(hent=FalskOllama(**oppsett)))) is slag

    def test_ollama_med_et_svar_som_ikke_er_et_objekt(self):
        """Ville feilet hvis svaret uten tekst bare fikk slaget naar feltet
        manglet, og ikke naar hele svaret manglet."""
        assert bare_svaret(feilen(OllamaModell(hent=lambda *a: (200, None))))

    @pytest.mark.parametrize(("hvem", "hent", "slag"), _sky_grunner())
    def test_tjenestene_med_noekkel(self, hvem, hent, slag):
        """Ville feilet hvis en grunn hos Gemini, Anthropic eller OpenAI fikk
        feil slag: et avslag som stoppet resten, eller en avvist noekkel som
        ga ett kall per aksje."""
        assert bare_svaret(feilen(modell_for(hvem, hent(hvem)))) is slag

    def test_en_noekkel_som_mangler_gjelder_tjenesten(self, tjeneste):
        """Ville feilet hvis en adapter kalt uten noekkel ble kalt igjen for
        neste aksje."""
        hent = FalskHent(TJENESTENE[tjeneste][2]())
        assert not bare_svaret(feilen(modell_for(tjeneste, hent, "")))
        assert hent.kall == []

    def test_raden_og_slaget_fra_lag_ki_rad_med_slag(self):
        """Ville feilet hvis hentingen maatte lese teksten i grunnen for aa
        finne slaget, eller en tom tekst fikk slaget tjenesten."""
        med_slag = getattr(ki_modell, "lag_ki_rad_med_slag", None)
        assert med_slag is not None, "ki_modell.lag_ki_rad_med_slag finnes ikke"

        def slaget(modell):
            rad, slag = med_slag(EMNE, GRUNNLAG, REGELEN, modell)
            assert isinstance(rad, KIRad)
            return slag

        class IkkeEtSvar(FalskModell):
            def lag_tekst(self, prompt):
                return "bare en tekst"

        assert slaget(FalskModell()) is None
        assert slaget(FalskModell(tekst=STOPPES)) is None
        assert slaget(FalskModell(tekst="  \n")) == ki_modell.SVARET
        assert slaget(FalskModell(feil=svaret_feilet("avslo"))) == ki_modell.SVARET
        assert slaget(FalskModell(feil=ModellFeilet("tidsavbrudd"))) == ki_modell.TJENESTEN
        assert slaget(IkkeEtSvar()) == ki_modell.TJENESTEN

    def test_ugyldige_verdier_i_svaret_gjelder_tjenesten(self):
        """Gjennomgangen 30.11 (VG3). Ville feilet hvis et svar med verdier
        KIRad ikke godtar, som kommer fra adapteren og gjentar seg, fikk
        slaget svaret, saa modellen ble kalt for neste aksje."""
        med_slag = getattr(ki_modell, "lag_ki_rad_med_slag", None)
        assert med_slag is not None, "ki_modell.lag_ki_rad_med_slag finnes ikke"

        class UgyldigSeed(FalskModell):
            def lag_tekst(self, prompt):
                return Modellsvar(tekst=GOD_TEKST, modell="gemma4:e4b", seed="ikke et tall")

        rad, slag = med_slag(EMNE, GRUNNLAG, REGELEN, UgyldigSeed())
        assert rad.grunn == "modellen feilet: ugyldige verdier i svaret"
        assert slag == ki_modell.TJENESTEN

    def test_lag_ki_rad_gir_raden_som_foer(self):
        """Ville feilet hvis lag_ki_rad, som testene kaller direkte, ga noe
        annet enn raden, eller grunnen for en tom tekst var endret. demo_ki.py kaller lag_ki_tekster, ikke lag_ki_rad
        (gjennomgangen 30.11, AA3)."""
        rad = lag_ki_rad(EMNE, GRUNNLAG, REGELEN, FalskModell(tekst=""))
        assert isinstance(rad, KIRad) and rad.modellen_feilet and rad.grunn == TOM


class TestIngenNoekkel:
    """(g) Ingen noekkel eller adresse i grunnen eller utskriften."""

    @pytest.mark.parametrize("hvem", ["anthropic", "openai"])
    def test_noekkelen_staar_ikke_i_radene_eller_utskriften(self, hvem, stier, capsys):
        """Ville feilet hvis noekkelen kom med i grunnen for avslaget, i
        radene for resten eller i utskriften."""
        noekkel = noekkel_for(hvem)
        raa, base = stier
        hent = HentEtterManus(TJENESTENE[hvem][2](), {0: (200, avslag(hvem)), 3: (401, {})})
        _, _, ut = kjoer(raa, base, modell_for(hvem, hent))
        fanget = capsys.readouterr()
        rader = [*radene(base).values(), dagens_rad(base)]
        assert len(hent.kall) == 4 and len(ikke_kalt(rader)) == 12
        for tekst in (ut, fanget.out, fanget.err, *(r.grunn or "" for r in rader)):
            assert noekkel[:10] not in tekst and noekkel[10:] not in tekst

    def test_en_noekkel_i_grunnen_vaskes_ogsaa_for_svaret_feilet(self, stier):
        """Ville feilet hvis grunnen fra en SvaretFeilet gikk utenom _grunn."""
        raa, base = stier
        modell = Manus([svaret_feilet("avslo, api_key=HEMMELIG-123 token: abc.def")])
        _, _, ut = kjoer(raa, base, modell)
        rader = list(radene(base).values())
        assert sum(r.grunn == "modellen feilet: avslo, api_key=*** token: ***" for r in rader) == 1
        assert not any("HEMMELIG" in (r.grunn or "") or "abc.def" in (r.grunn or "") for r in rader)
        assert "HEMMELIG" not in ut and "abc.def" not in ut

    def test_adressen_til_ollama_staar_ikke_i_radene_eller_utskriften(self, stier, capsys):
        """Ville feilet hvis adressen fra .env kom med i grunnen for et svar
        uten tekst, i radene for resten eller i utskriften."""
        raa, base = stier
        hent = OllamaEtterManus({0: (200, {"done": True}), 1: (200, {"response": " "}), 2: (200, None)})
        _, _, ut = kjoer(raa, base, OllamaModell(url="http://maskinen-min.example:11434", hent=hent))
        fanget = capsys.readouterr()
        rader = [*radene(base).values(), dagens_rad(base)]
        assert hent.generate == 3 and len(ikke_kalt(rader)) == 13
        for tekst in (ut, fanget.out, fanget.err, *(r.grunn or "" for r in rader)):
            assert "maskinen-min" not in tekst and "11434" not in tekst


class TestVisningen:
    """(h) Det siden viser for aksjen med tomt svar og for de andre."""

    def test_aksjen_uten_tekst_sier_grunnen_og_de_andre_viser_teksten(self, stier):
        """Ville feilet hvis de andre aksjene sto uten KI-tekst paa siden
        fordi én aksje fikk et tomt svar."""
        raa, base = stier
        kjoer(raa, base, Manus([GOD_TEKST, ""]))
        rader = radene(base)
        tilkobling = aapne_base(base)
        try:
            lager = SqliteVurderingslager(tilkobling, lambda: OEYEBLIKK, AKSJEUNIVERS)
            vist = {
                symbol: bygg_ki_visning(rad, lager.les(symbol, TIRSDAG), andre_har_rader=True)
                for symbol, rad in rader.items()
            }
        finally:
            tilkobling.close()
        tomme = [s for s, r in rader.items() if r.grunn == TOM]
        assert len(tomme) == 1
        assert vist[tomme[0]].tilstand == MODELLEN_FEILET and vist[tomme[0]].tekst is None
        assert vist[tomme[0]].grunn == GRUNNER[MODELLEN_FEILET]
        andre = [v for s, v in vist.items() if s != tomme[0]]
        assert len(andre) == 14 and all(v.tilstand == VIST and v.tekst == GOD_TEKST for v in andre)


# Spoersmaal 5 i spesifikasjonen, gruppens svar 30.11 kl. 20:34-20:40: modellen
# svarte, men uten tekst, saa setningen sier at den ikke ga noen tekst.
# Story 8.49 (gruppens svar 14.12 kl. 01:50, steg 1, og kl. 02:05, steg 2):
# setningen sier at teksten ikke ble laget for denne dagen, og at neste
# børsdag får tekst. Den gjelder fortsatt et tomt svar og et avslag; en grunn
# der modellen ikke svarte, har sin egen setning (SETNINGEN_SVARTE_IKKE).
SETNINGEN = (
    "KI-teksten kunne ikke lages for denne dagen: språkmodellen ga ingen tekst. Neste børsdag får KI-tekst som vanlig."
)
SETNINGEN_SVARTE_IKKE = (
    "KI-teksten kunne ikke lages for denne dagen: språkmodellen svarte ikke. Neste børsdag får KI-tekst som vanlig."
)


@pytest.fixture
def klient(monkeypatch):
    """Som i test_ki_visning.py: klokka fast etter siste dag."""
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 12, 31, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


@pytest.fixture
def aksje():
    """EQNR med 61 dager og vurderingen for siste dag, som i test_ki_visning.py."""
    rader = serie([100.0] * 61)
    skriv_serie("EQNR", rader, datetime.fromisoformat(HENTET), vurdert=False)
    skriv_vurdering("EQNR", rader[-1].dato, VURDERING)
    return rader[-1].dato


class TestSetningenPaaSiden:
    """Spoersmaal 5: setningen aksjesiden viser for en rad uten tekst."""

    def test_setningen_er_den_gruppen_svarte(self):
        """Ville feilet hvis setningen fortsatt sa at modellen ikke svarte,
        ogsaa naar den svarte tomt eller avslo."""
        assert GRUNNER[MODELLEN_FEILET] == SETNINGEN

    def test_setningen_for_en_dag_uten_rader_staar(self):
        """Svaret gjelder bare setningen for en rad uten tekst. Ville feilet
        hvis setningen for en dag uten rader i KI-loggen ogsaa ble endret."""
        assert GRUNNER[INGEN_RAD] == (
            "Ingen KI-tekst for denne dagen: KI var slått av, eller modellen svarte ikke da hentingen gikk."
        )

    @pytest.mark.parametrize(
        "grunn",
        [
            TOM,
            "modellen feilet: Anthropic avslo",
            # Story 8.49: ikke kalt etter tre tomme svar på rad.
            "modellen feilet: ikke kalt, fordi den feilet for DNB, MOWI og NHY i samme kjøring",
        ],
        ids=["tomt svar", "avslag", "ikke kalt etter tre tomme"],
    )
    def test_aksjesiden_sier_at_modellen_ikke_ga_noen_tekst(self, klient, aksje, grunn):
        """Ville feilet hvis aksjesiden sa «modellen svarte ikke» for en rad
        med et tomt svar eller et avslag, eller viste grunnen fra raden."""
        skriv_kirad(kirad(aksje, tekst=None, besto=False, grunn=grunn))
        html = side(klient)
        assert SETNINGEN in html
        assert "modellen svarte ikke" not in html
        assert grunn not in html

    @pytest.mark.parametrize(
        "grunn",
        [
            "modellen feilet: ikke kalt, fordi den feilet for DNB i samme kjøring",
            "modellen feilet: tidsavbrudd etter 180 s",
        ],
        ids=["ikke kalt", "tidsavbrudd"],
    )
    def test_aksjesiden_sier_at_modellen_ikke_svarte(self, klient, aksje, grunn):
        """Story 8.49 (gruppens svar 14.12 kl. 01:50, steg 1): ville feilet
        hvis aksjesiden sa «ga ingen tekst» når grunnen viser at modellen ikke
        svarte, eller viste grunnen fra raden."""
        skriv_kirad(kirad(aksje, tekst=None, besto=False, grunn=grunn))
        html = side(klient)
        assert SETNINGEN_SVARTE_IKKE in html
        assert SETNINGEN not in html
        assert grunn not in html


class TestTekstene:
    """Regel 19: installasjonen og hjelpen sier det hentingen gjoer."""

    def test_installasjonen_sier_det_begge_stedene(self):
        """Ville feilet hvis installasjonen fortsatt sa at hver feil stopper
        resten, under den lokale modellen eller under egen noekkel."""
        tekst = re.sub(r"\s+", " ", installasjonen())
        lokal = tekst.split("Hentingen sjekker først at Ollama svarer og har modellen.", 1)[1][:1500]
        egen = tekst.split("Det er én tjeneste per henting.", 1)[1][:1500]
        for del_ in (lokal, egen):
            assert "gjelder bare den ene aksjen" in del_
            assert "tre slike på rad" in del_
            assert "resten av aksjene den kvelden" in del_

    def test_hjelpen_sier_det(self):
        """Ville feilet hvis hjelpen fortsatt sa at hver feil hos tjenesten
        gir en dag uten KI-tekst for alle aksjene."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        svar = re.sub(r"\s+", " ", hjelp.split("Kan KI-teksten lages uten grafikkort?", 1)[1].split("###", 1)[0])
        assert "gjelder det bare den ene aksjen" in svar
