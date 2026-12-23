"""Story 8.51: KI venter på modellen (kravet 14.12 kl. 01:52, gruppens svar
kl. 02:05).

Før første tekst laster hentingen Gemma med en egen øvre grense, og
kommandoen src/ki_last.py gjør det samme før hentingen i startvinduet.
Svarer modellen ikke innen grensen, skrives ingen rader for dagen, og neste
kjøring lager dem uten kall til EODHD. Alt går mot en falsk Ollama gjennom
den injiserbare hent i OllamaModell (AD-2). Ingen test kaller Ollama eller
EODHD (AD-8, regel 6).
"""

import io
import threading
from datetime import datetime, timezone

import pytest
import requests

import ki_anthropic
import ki_gemini
import ki_lokal
import ki_openai
import ki_tekst
from ki_lokal import MODELL, STANDARD_URL, OllamaModell
from test_ki_dagen import dagens_rad
from test_ki_lokal import FalskOllama
from test_ki_tekst import GOD_TEKST, kjoer, radene

START = "Starter språkmodellen (gemma4:e4b). Første gang etter en omstart kan det ta noen minutter."
KLAR = "Språkmodellen er klar."
LASTET = {"model": MODELL, "created_at": "2026-12-14T01:00:00Z", "response": "", "done": True}
# Kommandoen (gruppens svar kl. 02:05): linja ordrett, i to deler.
LINJA = "Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … "
TIDEN_UTE = "språkmodellen ble ikke klar innen 10 minutter"


class LasteOllama(FalskOllama):
    """FalskOllama der lastingen, /api/generate uten prompt, har sitt eget
    utfall: (status, svar) eller en feil som reises."""

    def __init__(self, lasting=(200, LASTET), **kw):
        super().__init__(tekst=GOD_TEKST, **kw)
        self.lasting = lasting
        self.lastinger: list[tuple[dict, float]] = []
        self.tekster = 0

    def __call__(self, metode, url, json, tidsfrist):
        if url.endswith("/api/generate") and isinstance(json, dict) and "prompt" not in json:
            self.kall.append((metode, url, json, tidsfrist))
            self.lastinger.append((json, tidsfrist))
            if isinstance(self.lasting, BaseException):
                raise self.lasting
            return self.lasting
        if url.endswith("/api/generate"):
            self.tekster += 1
        return super().__call__(metode, url, json, tidsfrist)


@pytest.fixture
def stier(tmp_path):
    return tmp_path / "raa", tmp_path / "db" / "ose.db"


class TestLastingen:
    """Punkt 1 i rettingen: lastingen i OllamaModell."""

    def test_generate_uten_prompt_med_keep_alive_og_egen_grense(self):
        """Ollamas dokumentasjon: en tom prompt laster modellen. Ville feilet
        uten lastingen, med fristen for en tekst, eller med en prompt."""
        falsk, linjer = LasteOllama(), []
        assert OllamaModell(hent=falsk).last(linjer.append) is None
        assert falsk.kall == [
            ("POST", f"{STANDARD_URL}/api/generate", {"model": MODELL, "keep_alive": "5m"}, 600),
        ]
        assert linjer == [START, KLAR]

    def test_grensene(self):
        """Grensen for lastingen er 10 minutter, og fristen for hver tekst
        står på 180 s (punkt 3)."""
        assert ki_lokal.LASTEGRENSE == 600
        assert ki_lokal.TIDSFRIST == 180

    @pytest.mark.parametrize(
        ("lasting", "grunn"),
        [
            (requests.Timeout("for sent"), TIDEN_UTE),
            ((500, {"error": "hemmelig feiltekst"}), "språkmodellen kunne ikke startes: Ollama svarte HTTP 500"),
            ((404, {"error": "hemmelig feiltekst"}), f"modellen {MODELL} er ikke hentet (ollama pull {MODELL})"),
            # L8: Ollama svarte på sjekken og døde under lastingen.
            (requests.ConnectionError("borte"), "språkmodellen kunne ikke startes: Ollama sluttet å svare"),
            # L1: 200 uten "done": true er ikke en lastet modell.
            ((200, {"response": ""}), "språkmodellen kunne ikke startes (uventet svar)"),
            ((200, None), "språkmodellen kunne ikke startes (uventet svar)"),
            (
                requests.exceptions.ChunkedEncodingError("brutt"),
                "språkmodellen kunne ikke startes (ChunkedEncodingError)",
            ),
        ],
    )
    def test_feil_gir_grunnen(self, lasting, grunn):
        """Ville feilet hvis en feil i lastingen kastet, sa at modellen var
        klar, eller skrev Ollamas feiltekst eller adressen."""
        linjer = []
        assert OllamaModell(hent=LasteOllama(lasting)).last(linjer.append) == grunn
        assert linjer == [START]
        assert not any("hemmelig" in l or "11434" in l for l in [*linjer, grunn])

    def test_ventelinja_og_grensen_naar_den_henger(self):
        """Lastingen går i en egen tråd, så utskriften sier at den venter.
        Ville feilet hvis den ventet uten en linje, eller forbi grensen."""
        slipp = threading.Event()

        def henger(metode, url, json, frist):
            slipp.wait(5)
            raise requests.Timeout("for sent")

        linjer = []
        try:
            # L16: 1 s, så testen ikke avhenger av tidene på maskinen.
            grunn = OllamaModell(hent=henger, lastegrense=1.0, fremdrift=0.2).last(linjer.append)
        finally:
            slipp.set()
        assert grunn.startswith("språkmodellen ble ikke klar innen")
        assert linjer[0] == START
        venter = [l for l in linjer if l.startswith("Venter fortsatt på språkmodellen, ")]
        assert venter and all(l.endswith(" min så langt. Grensen er 1 s.") for l in venter)
        assert KLAR not in linjer

    def test_den_oevre_grensen(self):
        """T6 i gjennomgangen: lastingen svarer «klar» først etter 5 s, men
        grensen er 1 s. Ville feilet med en mutant uten grense, som ventet på
        svaret og sa at modellen var klar."""
        import time

        slipp = threading.Event()

        def sen(metode, url, json, frist):
            slipp.wait(5)
            return 200, LASTET

        start = time.monotonic()
        try:
            grunn = OllamaModell(hent=sen, lastegrense=1.0, fremdrift=0.2).last(lambda _: None)
        finally:
            brukt = time.monotonic() - start
            slipp.set()
        assert grunn == "språkmodellen ble ikke klar innen 1 s"
        assert brukt < 2.5

    def test_varigheten_og_ventelinja(self):
        """L7: grensen og ventelinja med vanlige ord."""
        assert ki_lokal.varighet(600) == "10 minutter"
        assert ki_lokal.varighet(60) == "1 minutt"
        assert ki_lokal.varighet(30) == "30 s"
        assert (
            ki_lokal.ventelinje(60, 600) == "Venter fortsatt på språkmodellen, 1 min så langt. Grensen er 10 minutter."
        )
        assert (
            ki_lokal.ventelinje(120, 600) == "Venter fortsatt på språkmodellen, 2 min så langt. Grensen er 10 minutter."
        )

    def test_lastes_en_gang_per_kjoering(self):
        """L12: ved nytt forsøk (2.3b) kalles KI-steget to ganger i samme
        kjøring. Ville feilet hvis modellen ble lastet, og linjene skrevet,
        to ganger."""
        falsk, linjer = LasteOllama(), []
        modell = OllamaModell(hent=falsk)
        assert modell.last(linjer.append) is None and modell.last(linjer.append) is None
        assert len(falsk.lastinger) == 1 and linjer == [START, KLAR]

    def test_alle_grunnene_fra_lastingen_har_prefikset(self):
        """L3: rådet og merket velges etter LASTINGEN. Ville feilet hvis en
        grunn fra lastingen mistet prefikset."""
        for lasting in (requests.Timeout("x"), (500, None), (200, None), requests.ConnectionError("x")):
            assert OllamaModell(hent=LasteOllama(lasting)).last(lambda _: None).startswith(ki_lokal.LASTINGEN)

    def test_nettsperren_svelges_ikke(self):
        """En AssertionError i tråden (nettsperren i testene) reises igjen."""

        def sperret(*_a):
            raise AssertionError("nettverk i test")

        with pytest.raises(AssertionError):
            OllamaModell(hent=sperret).last(lambda _: None)

    def test_skytjenestene_har_ingen_lasting(self):
        """Gjelder bare lokal (punkt 2): skytjenestene røres ikke."""
        for klasse in (ki_gemini.GeminiModell, ki_anthropic.AnthropicModell, ki_openai.OpenAIModell):
            assert not hasattr(klasse, "last"), klasse


class TestSteget:
    """Punkt 1, 2 og 4: lastingen i KI-steget i hentingen."""

    def test_lasting_innen_grensen_gir_radene(self, stier):
        """Ville feilet hvis første tekst ble bedt om før modellen var
        lastet, eller lastingen ikke var med."""
        raa, base = stier
        falsk = LasteOllama()
        kode, _, ut = kjoer(raa, base, OllamaModell(hent=falsk))
        assert kode == 0
        assert all(r is not None for r in radene(base).values()) and dagens_rad(base) is not None
        assert len(falsk.lastinger) == 1 and falsk.tekster == 16
        generate = [k for k in falsk.kall if k[1].endswith("/api/generate")]
        assert "prompt" not in generate[0][2] and all("prompt" in k[2] for k in generate[1:])
        assert ut.index(START) < ut.index(KLAR) < ut.index("KI-tekst for børsdagen 2026-09-22")

    @pytest.mark.parametrize(
        ("lasting", "grunn"),
        [
            (requests.Timeout("for sent"), TIDEN_UTE),
            ((500, None), "språkmodellen kunne ikke startes: Ollama svarte HTTP 500"),
        ],
    )
    def test_lasting_som_feiler_gir_ingen_rader(self, stier, lasting, grunn):
        """Som når Ollama ikke svarer i dag: ingen rader for aksjene eller
        dagen, ingen tekst bedt om, og utskriften sier hvorfor og at steget
        prøves igjen. Ville feilet hvis alle fikk en rad om at modellen
        feilet, som 14.12 kl. 01:42."""
        raa, base = stier
        falsk = LasteOllama(lasting)
        kode, _, ut = kjoer(raa, base, OllamaModell(hent=falsk))
        assert kode == 0
        assert all(r is None for r in radene(base).values()) and dagens_rad(base) is None
        assert falsk.tekster == 0
        assert (
            f"Ingen KI-tekst for børsdagen 2026-09-22 ennå: {grunn}. Ingen rader er skrevet i KI-loggen, "
            "og 15 aksjer venter på teksten. Lukk gjerne programmer som bruker mye minne, så språkmodellen "
            "får plass. Steget prøves igjen neste gang hentingen kjøres før midnatt, også når den ekte "
            "versjonen startes på nytt. Det gir 0 kall til EODHD. Teksten om dagen venter også."
        ) in ut

    def test_neste_kjoering_lager_radene_uten_kall(self, stier):
        """Punkt 4: kursene finnes, så neste kjøring for samme børsdag lager
        radene med 0 kall til EODHD. Ville feilet hvis den hentet kursene på
        nytt, eller lot radene mangle."""
        raa, base = stier
        kjoer(raa, base, OllamaModell(hent=LasteOllama(requests.Timeout("for sent"))))
        assert all(r is None for r in radene(base).values())
        kode, kall, ut = kjoer(raa, base, OllamaModell(hent=LasteOllama()))
        assert kode == 0 and kall == []
        assert "Ingenting å hente (FR-402). 0 kall brukt." in ut
        assert all(r is not None for r in radene(base).values()) and dagens_rad(base) is not None

    def test_raadet_for_lastingen(self):
        """Rådet etter en lasting som feilet, også ved første henting."""
        assert ki_tekst._hva_naa(TIDEN_UTE) == "Lukk gjerne programmer som bruker mye minne, så språkmodellen får plass"

    def test_en_modell_uten_lasting_skriver_ingenting(self):
        """Skytjenestene og de falske modellene har ingen last, og sjekken
        er som før for dem."""

        class Sky:
            tjeneste, modell = "gemini", "gemini-x"

            def sjekk(self):
                return None

        linjer = []
        assert ki_tekst._ikke_klar(Sky(), linjer.append) is None
        assert linjer == []


class TestKommandoen:
    """Gruppens svar kl. 02:05: src/ki_last.py laster modellen før hentingen
    i startvinduet, med linja ordrett."""

    @pytest.fixture
    def env_fil(self, tmp_path):
        return tmp_path / ".env"

    def kjoer_kommandoen(self, env_fil, miljoe, hent, oeyeblikk=None):
        """T2: basen er alltid en i tmp_path (aldri data/db/ose.db, regel
        22), og klokka er tirsdag kl. 22 i Oslo, når KI-steget kjører for en
        base uten rader."""
        import ki_last
        from test_ki_tekst import OEYEBLIKK

        ut = io.StringIO()
        tid = oeyeblikk or OEYEBLIKK
        base = env_fil.parent / "db" / "ose.db"
        kode = ki_last.kjoer(env_fil, miljoe, ut, hent=hent, base_sti=base, klokke=lambda: tid)
        return kode, ut.getvalue()

    @pytest.mark.parametrize("miljoe", [{}, {"OSE_KI_TJENESTE": "lokal"}, {"OSE_KI_TJENESTE": " Lokal "}])
    def test_laster_og_skriver_linja(self, env_fil, miljoe):
        """Ville feilet uten linja ordrett, med en annen grense, eller uten
        lastingen. Uten variabelen gjelder lokal (FR-608)."""
        falsk = LasteOllama()
        kode, ut = self.kjoer_kommandoen(env_fil, miljoe, falsk)
        assert (kode, ut) == (0, LINJA + "ferdig\n")
        assert falsk.lastinger == [({"model": MODELL, "keep_alive": "5m"}, 600)]
        assert falsk.tekster == 0
        assert all(k[1].startswith(STANDARD_URL) for k in falsk.kall)
        # L13: sjekken først, så lastingen.
        assert [k[1].rsplit("/", 1)[1] for k in falsk.kall] == ["tags", "generate"]

    @pytest.mark.parametrize("tjeneste", ["av", "gemini", "anthropic", "openai"])
    def test_gjoer_ingenting_uten_lokal(self, env_fil, tjeneste):
        """Ville feilet hvis kommandoen skrev noe, ga en annen kode enn 0,
        eller kalte noe når tjenesten ikke er lokal."""
        falsk = LasteOllama()
        assert self.kjoer_kommandoen(env_fil, {"OSE_KI_TJENESTE": tjeneste}, falsk) == (0, "")
        assert falsk.kall == []

    def test_leser_tjenesten_fra_env(self, env_fil):
        env_fil.write_text("OSE_KI_TJENESTE=av\n", encoding="utf-8")
        falsk = LasteOllama()
        assert self.kjoer_kommandoen(env_fil, {}, falsk) == (0, "")
        assert falsk.kall == []

    @pytest.mark.parametrize(
        ("lasting", "grunn"),
        [
            (requests.Timeout("for sent"), TIDEN_UTE),
            ((500, None), "språkmodellen kunne ikke startes: Ollama svarte HTTP 500"),
        ],
    )
    def test_feil_gir_en_kort_linje_og_kode_1(self, env_fil, lasting, grunn):
        """Ville feilet hvis en lasting som feilet, ga kode 0, kastet, eller
        sto uten grunnen."""
        kode, ut = self.kjoer_kommandoen(env_fil, {"OSE_KI_TJENESTE": "lokal"}, LasteOllama(lasting))
        assert kode == 1
        assert ut == (
            LINJA + "ikke ferdig\n"
            f"Grunnen: {grunn}. Appen starter likevel, og KI-teksten prøves igjen ved neste henting.\n"
        )

    def test_ollama_som_ikke_svarer(self, env_fil):
        """Sjekken før lastingen: svarer ikke Ollama, gis grunnen, kode 1."""

        def nede(*_a):
            raise requests.ConnectionError("nede")

        kode, ut = self.kjoer_kommandoen(env_fil, {}, nede)
        assert kode == 1
        assert ut.endswith(
            "Grunnen: Ollama svarer ikke (kjører den?). Appen starter likevel, og KI-teksten "
            "prøves igjen ved neste henting.\n"
        )

    def test_uventet_feil_stopper_ikke(self, env_fil):
        """Kommandoen stopper aldri appen: en uventet feil gir kode 2 og én
        kort linje, uten sporet."""

        def feil(*_a):
            raise ValueError("noe rart")

        kode, ut = self.kjoer_kommandoen(env_fil, {}, feil)
        assert kode == 2
        assert ut == (
            LINJA + "ikke ferdig\n"
            "Grunnen: en uventet feil (ValueError). Appen starter likevel, og KI-teksten prøves igjen ved "
            "neste henting.\n"
        )


class TestMerket:
    """T1 i gjennomgangen av 8.51 (høy): feiler lastingen, står merket
    data/ki-modell-klar, så siden sier at språkmodellen er klar og teksten
    kommer ved neste henting, og ikke at maskinen mangler en modell. Svarer
    ikke Ollama, eller mangler modellen, slettes merket som før."""

    def _steget(self, stier, hent):
        from test_ki_tekst import OEYEBLIKK, TIRSDAG

        raa, base = stier
        kjoer(raa, base, None)
        merke = ki_tekst.modellmerket(base)
        merke.parent.mkdir(parents=True, exist_ok=True)
        merke.write_text("klar\n", encoding="utf-8")
        linjer = []
        ki_tekst.lag_ki_tekster(
            base, TIRSDAG, lambda: OEYEBLIKK, OllamaModell(hent=hent), linjer.append, med_dagen=True, merke=merke
        )
        return merke, linjer

    @pytest.mark.parametrize(
        "lasting", [requests.Timeout("for sent"), (500, None), requests.exceptions.ChunkedEncodingError("brutt")]
    )
    def test_merket_staar_naar_lastingen_feiler(self, stier, lasting):
        """Ville feilet hvis merket ble slettet etter en lasting som feilet."""
        merke, linjer = self._steget(stier, LasteOllama(lasting))
        assert merke.is_file()
        assert all(r is None for r in radene(stier[1]).values())
        assert any(l.startswith("Ingen KI-tekst for børsdagen 2026-09-22 ennå: språkmodellen ") for l in linjer)

    def test_merket_slettes_naar_ollama_ikke_svarer(self, stier):
        """Ville feilet hvis merket også sto når Ollama ikke svarer."""

        def nede(*_a):
            raise requests.ConnectionError("nede")

        merke, _ = self._steget(stier, nede)
        assert not merke.exists()

    def test_merket_slettes_naar_modellen_ikke_er_hentet(self, stier):
        merke, _ = self._steget(stier, LasteOllama(tags=False))
        assert not merke.exists()


class TestKommandoenBareNaarStegetKjoerer:
    """T2 i gjennomgangen av 8.51: kommandoen laster bare når KI-steget i
    hentingen vil kjøre for inneværende børsdag, med samme avgjørelse som
    hentingen (tidskontrollen) og kveldsjobben (dagen_ferdig.py), og ikke når
    brukeren har sagt nei (data/ki-nei-ekte). Ellers kode 0 uten utskrift."""

    ONSDAG_KL_10 = datetime(2026, 9, 23, 8, 0, tzinfo=timezone.utc)

    def kommandoen(self, stier, oeyeblikk, hent):
        import ki_last

        _, base = stier
        ut = io.StringIO()
        kode = ki_last.kjoer(base.parent.parent / ".env", {}, ut, hent=hent, base_sti=base, klokke=lambda: oeyeblikk)
        return kode, ut.getvalue()

    def test_ikke_paa_dagtid_naar_basen_ikke_er_tom(self, stier):
        """En børsdag før kl. 22 stopper hentingen før KI-steget. Ville
        feilet hvis Gemma ble lastet likevel."""
        from test_ki_tekst import FalskModell

        raa, base = stier
        kjoer(raa, base, FalskModell())
        falsk = LasteOllama()
        assert self.kommandoen(stier, self.ONSDAG_KL_10, falsk) == (0, "")
        assert falsk.kall == []

    def test_paa_dagtid_med_tom_base(self, stier):
        """Første henting på dagtid lager KI-teksten for forrige børsdag."""
        falsk = LasteOllama()
        assert self.kommandoen(stier, self.ONSDAG_KL_10, falsk) == (0, LINJA + "ferdig\n")
        assert len(falsk.lastinger) == 1

    def test_ikke_naar_radene_finnes(self, stier):
        """Etter kl. 22 med alle KI-radene for dagen er det ingenting å lage."""
        from test_ki_tekst import OEYEBLIKK, FalskModell

        raa, base = stier
        kjoer(raa, base, FalskModell())
        falsk = LasteOllama()
        assert self.kommandoen(stier, OEYEBLIKK, falsk) == (0, "")
        assert falsk.kall == []

    def test_naar_radene_mangler(self, stier):
        from test_ki_tekst import OEYEBLIKK

        raa, base = stier
        kjoer(raa, base, None)
        falsk = LasteOllama()
        assert self.kommandoen(stier, OEYEBLIKK, falsk) == (0, LINJA + "ferdig\n")
        assert len(falsk.lastinger) == 1

    def test_ikke_naar_brukeren_sa_nei(self, stier):
        """data/ki-nei-ekte (svaret «3 Ikke nå» i startvinduet)."""
        from test_ki_tekst import OEYEBLIKK

        _, base = stier
        base.parent.parent.mkdir(parents=True, exist_ok=True)
        (base.parent.parent / "ki-nei-ekte").write_text("nei\n", encoding="utf-8")
        falsk = LasteOllama()
        assert self.kommandoen(stier, OEYEBLIKK, falsk) == (0, "")
        assert falsk.kall == []


class TestTidenGikkUtVedStart:
    """T3 i gjennomgangen av 8.51: går tiden ut i kommandoen, skriver den
    data/ki-lasting-feilet med klokkeslettet, og hentingen i samme start
    hopper over lastingen, uten rader og uten å slette merket. Fila brukes
    én gang, og bare når den er fersk (ki_lokal.FERSK)."""

    def _kommandoen(self, stier, hent):
        import ki_last
        from test_ki_tekst import OEYEBLIKK

        _, base = stier
        ut = io.StringIO()
        kode = ki_last.kjoer(base.parent.parent / ".env", {}, ut, hent=hent, base_sti=base, klokke=lambda: OEYEBLIKK)
        return kode, base.parent.parent / ki_lokal.LASTING_FEILET_FIL

    def test_kommandoen_skriver_fila_naar_tiden_gaar_ut(self, stier):
        from test_ki_tekst import OEYEBLIKK

        kode, fil = self._kommandoen(stier, LasteOllama(requests.Timeout("for sent")))
        assert kode == 1 and fil.read_text(encoding="utf-8").strip() == OEYEBLIKK.isoformat()

    @pytest.mark.parametrize("lasting", [(200, LASTET), (500, None)])
    def test_ingen_fil_ellers(self, stier, lasting):
        """Ville feilet hvis en annen feil enn tidsavbrudd, eller en lasting
        som lyktes, fikk hentingen til å hoppe over lastingen."""
        _, fil = self._kommandoen(stier, LasteOllama(lasting))
        assert not fil.exists()

    def _steget(self, stier, skrevet_minutter_foer):
        from datetime import timedelta

        from test_ki_tekst import OEYEBLIKK, TIRSDAG

        raa, base = stier
        kjoer(raa, base, None)
        data = base.parent.parent
        merke = ki_tekst.modellmerket(base)
        merke.write_text("klar\n", encoding="utf-8")
        fil = data / ki_lokal.LASTING_FEILET_FIL
        fil.write_text((OEYEBLIKK - timedelta(minutes=skrevet_minutter_foer)).isoformat() + "\n", encoding="utf-8")
        falsk, linjer = LasteOllama(), []
        ki_tekst.lag_ki_tekster(
            base, TIRSDAG, lambda: OEYEBLIKK, OllamaModell(hent=falsk), linjer.append, med_dagen=True, merke=merke
        )
        return falsk, linjer, merke, fil

    def test_hentingen_hopper_over_lastingen(self, stier):
        """Ville feilet hvis hentingen ventet 10 minutter til, skrev rader
        eller slettet merket."""
        falsk, linjer, merke, fil = self._steget(stier, 5)
        assert falsk.lastinger == [] and falsk.tekster == 0
        assert all(r is None for r in radene(stier[1]).values()) and dagens_rad(stier[1]) is None
        assert merke.is_file() and not fil.exists()
        assert any(
            l.startswith(
                "Ingen KI-tekst for børsdagen 2026-09-22 ennå: språkmodellen ble ikke klar innen 10 minutter da "
                "appen startet. "
            )
            for l in linjer
        )

    def test_en_gammel_fil_gjelder_ikke(self, stier):
        """En fil fra en tidligere start hindrer ikke lastingen."""
        falsk, _, _, fil = self._steget(stier, 40)
        assert len(falsk.lastinger) == 1 and falsk.tekster == 16
        assert not fil.exists()


class TestDeLaveIKommandoen:
    """L4, L5 og L15 i gjennomgangen av 8.51."""

    def kommandoen(self, tmp_path, miljoe, hent, ut=None):
        import ki_last
        from test_ki_tekst import OEYEBLIKK

        ut = ut or io.StringIO()
        base = tmp_path / "db" / "ose.db"
        kode = ki_last.kjoer(tmp_path / ".env", miljoe, ut, hent=hent, base_sti=base, klokke=lambda: OEYEBLIKK)
        return kode, ut.getvalue()

    def test_linja_kommer_foer_ventingen(self, tmp_path):
        """L15: linja står i vinduet mens modellen lastes."""
        ut = io.StringIO()
        sett = []

        class Ser(LasteOllama):
            def __call__(self, metode, url, json, tidsfrist):
                sett.append(ut.getvalue())
                return super().__call__(metode, url, json, tidsfrist)

        assert self.kommandoen(tmp_path, {}, Ser(), ut)[0] == 0
        assert sett and all(s == LINJA for s in sett)

    def test_innstillinger_som_ikke_kan_leses_gir_kode_2(self, tmp_path):
        """L15: en .env som ikke kan leses."""
        (tmp_path / ".env").write_bytes(b"OSE_KI_TJENESTE=lokal" + bytes([10, 255, 254, 10]))
        falsk = LasteOllama()
        kode, ut = self.kommandoen(tmp_path, {}, falsk)
        assert (
            kode == 2
            and ut.startswith("KI-innstillingene kunne ikke leses (")
            and ut.endswith("). Appen starter likevel." + chr(10))
        )
        assert falsk.kall == []

    def test_en_adresse_som_ikke_er_en_adresse(self, tmp_path):
        """L4: samme tolking som hentingen (velg_modell). Hentingen sier fra
        om adressen, så kommandoen gjør ingenting."""
        falsk = LasteOllama()
        assert self.kommandoen(tmp_path, {"OSE_KI_OLLAMA_URL": "ikke-en-adresse"}, falsk) == (0, "")
        assert falsk.kall == []

    def test_ctrl_c_gir_kode_2_uten_spor(self, tmp_path):
        """L5: et avbrudd stopper ikke appen."""

        def avbrudd(*_a):
            raise KeyboardInterrupt

        kode, ut = self.kommandoen(tmp_path, {}, avbrudd)
        assert kode == 2
        assert ut == (
            LINJA + "ikke ferdig" + chr(10) + "Grunnen: kommandoen ble avbrutt. Appen starter likevel, og "
            "KI-teksten prøves igjen ved neste henting." + chr(10)
        )


class TestDeLaveISteget:
    """L9 og L14 i gjennomgangen av 8.51."""

    def test_etter_midnatt_lover_den_ikke_midnatt(self, stier):
        """L9: går tiden ut i lastingen etter midnatt, kan dagen ikke få
        rader lenger. Ville feilet hvis linja lovet «før midnatt»."""
        from test_ki_tekst import OEYEBLIKK, ONSDAG_KL_22, TIRSDAG

        raa, base = stier
        kjoer(raa, base, None)
        naa = [OEYEBLIKK]

        class Treg:
            tjeneste, modell = "lokal", MODELL

            def sjekk(self):
                return None

            def last(self, skriv):
                naa[0] = ONSDAG_KL_22
                return TIDEN_UTE

        linjer = []
        ki_tekst.lag_ki_tekster(base, TIRSDAG, lambda: naa[0], Treg(), linjer.append, med_dagen=True)
        assert linjer and linjer[-1].startswith("KI-teksten stoppet: det er blitt en ny børsdag")
        assert not any("før midnatt" in l for l in linjer)
        assert all(r is None for r in radene(base).values())

    def test_foerste_henting_med_en_lasting_som_feiler(self, stier):
        """L14: som test_ki_tjenesten_ikke_klar_ved_foerste_henting i
        test_fetch_prices.py, men med lastingen."""
        from test_fetch_prices import DAGTID_22_09, kjoer_23, som_api_et

        raa, base = stier
        falsk = LasteOllama(requests.Timeout("for sent"))
        _, _, ut = kjoer_23(raa, base, DAGTID_22_09, som_api_et([]), modell=OllamaModell(hent=falsk))
        assert falsk.tekster == 0 and len(falsk.lastinger) == 1
        # Rettet 2026-12-23 (story 2.28, ECH1, gruppens svar kl. 13:35): var «kan ikke lages senere».
        assert f"{TIDEN_UTE}." in ut and "lages ved en ny start før kl. 22 i dag" in ut
        assert "Lukk gjerne programmer som bruker mye minne, så språkmodellen får plass." in ut
        assert "før midnatt" not in ut


class TestEnUventetFeilFoerLinja:
    """L5 i gjennomgangen av 8.51: en feil før linja, også i importen fra
    ki_tekst, gir kode 2 og én linje, ikke et spor."""

    def test_kode_2_og_en_linje(self, tmp_path, monkeypatch):
        import ki_last
        from test_ki_tekst import OEYEBLIKK

        def feiler(*_a, **_k):
            raise RuntimeError("hemmelig")

        monkeypatch.setattr(ki_tekst, "velg_modell", feiler)
        ut = io.StringIO()
        falsk = LasteOllama()
        kode = ki_last.kjoer(
            tmp_path / ".env", {}, ut, hent=falsk, base_sti=tmp_path / "db" / "ose.db", klokke=lambda: OEYEBLIKK
        )
        assert kode == 2
        assert (
            ut.getvalue() == "Språkmodellen ble ikke startet: en uventet feil (RuntimeError). Appen starter likevel.\n"
        )
        assert falsk.kall == []
