"""Den lokale modellen: Gemma i Ollama - story 10.2, PR F, FR-604, FR-605,
FR-608, AD-2, AD-8.

Skall: én hentefunksjon mot Ollama, http, og den injiseres (AD-2). Testene gir
en falsk http, og nettsperren i conftest.py stopper en ekte (story 4.0).
Ingen test kaller Ollama.

Kallet er /api/generate med think: false, temperatur 0 og en fast seed, som i
malinger.md §19. Etter teksten leses /api/version (Ollama-versjonen),
/api/tags (modell-ID-en, de 12 foerste tegnene i digest) og /api/ps (om
modellen ligger paa grafikkortet), fordi FR-604 og FR-605 krever dem i
raden. Feiler en av de tre, blir feltet None, og teksten staar.

Alt som gaar galt med selve teksten, gir ModellFeilet (ki_modell.py), med en
kort grunn uten adressen, saa ingenting fra .env havner i loggen.

Story 8.51 (kravet 14.12 kl. 01:52): foerste tekst etter en omstart laster
modellen, og med lite ledig minne tok det mer enn tidsfristen for en tekst.
last() laster den derfor foer foerste tekst, med /api/generate uten prompt,
slik Ollamas dokumentasjon (docs/api.md, «Load a model») sier, og med en egen
grense, LASTEGRENSE. Kallet gaar i en egen traad, saa den som kaller, kan
si at den venter. Feiler lastingen eller gaar tiden ut, gir last() grunnen,
og hentingen skriver ingen rader for dagen (ki_tekst.py). Kommandoen
ki_last.py bruker last_inn() foer hentingen i startvinduet.
"""

import threading
import time
from collections.abc import Callable

import requests

from ki_modell import ModellFeilet, Modellsvar, SvaretFeilet

STANDARD_URL = "http://127.0.0.1:11434"
MODELL = "gemma4:e4b"
SEED = 42
TEMPERATUR = 0.0
# Den foerste teksten laster modellen og tok 79,9 s med grafikkort i §19.
# Story 8.51: modellen er lastet foer foerste tekst (last), saa fristen
# gjelder bare teksten. Uten grafikkort var medianen 7,7 s i §19.
TIDSFRIST = 180
# Story 8.51: oevre grense for aa laste modellen. Den verste maalte lastingen
# var 62 s (14.12, med 2,3 GB ledig minne), og 10 minutter er mer enn sju
# ganger det. Begrunnelsen staar i spec-8-51-ki-venter-paa-modellen.md.
LASTEGRENSE = 600
# Hvor ofte last() sier at den venter fortsatt.
FREMDRIFT = 60
# Hvor lenge Ollama holder modellen inne etter lastingen, til foerste tekst.
# Hver tekst etterpaa har Ollamas standard paa 5 minutter, som foer. L2 i
# gjennomgangen: 5 minutter ogsaa her, saa en lasting som gikk ut paa tid,
# men som Ollama fullfoerte, ikke holder minnet i 30 minutter.
LIGG_INNE = "5m"
# L12: lastet modellen for mindre enn saa mange sekunder siden i samme
# kjoering, lastes den ikke igjen (nytt forsoek i 2.3b), under LIGG_INNE.
NYLIG_LASTET = 4 * 60
# Grunnene fra last() begynner med dette, saa hentingen kan gi rett raad.
LASTINGEN = "språkmodellen "
# Grunnen naar tiden gikk ut i lastingen, foran grensen.
TIDEN_UTE = "språkmodellen ble ikke klar innen "
# T3 i gjennomgangen: gikk tiden ut i ki_last.py, skriver den denne fila i
# data/ med klokkeslettet, og hentingen i samme start hopper over lastingen
# naar fila er yngre enn FERSK sekunder. Fila brukes én gang.
LASTING_FEILET_FIL = "ki-lasting-feilet"
FERSK = 30 * 60

Http = Callable[[str, str, dict | None, float], tuple[int, object]]


def http(metode: str, url: str, json: dict | None, tidsfrist: float) -> tuple[int, object]:
    """Den ene hentefunksjonen mot Ollama (AD-2). Gir status og JSON-svaret."""
    svar = requests.request(metode, url, json=json, timeout=tidsfrist)
    try:
        innhold = svar.json()
    except ValueError:
        innhold = None
    return svar.status_code, innhold


def varighet(sekunder: float) -> str:
    """Grensen med vanlige ord: minutter fra ett minutt, ellers sekunder."""
    if sekunder >= 60:
        minutter = round(sekunder / 60)
        return "1 minutt" if minutter == 1 else f"{minutter} minutter"
    return f"{round(sekunder)} s"


def ventelinje(sekunder: float, grense: float) -> str:
    """Linja last() skriver hver gang FREMDRIFT er gaatt (L7). Minuttene er
    tiden vi har ventet, ikke tall fra kildene (regel 16)."""
    return f"Venter fortsatt på språkmodellen, {round(sekunder / 60)} min så langt. Grensen er {varighet(grense)}."


def _med_tag(navn) -> str | None:
    if not isinstance(navn, str):
        return None
    return navn if ":" in navn else navn + ":latest"


class OllamaModell:
    """Modell (porten i ki_modell.py) mot Ollama, tjenesten «lokal»."""

    tjeneste = "lokal"

    def __init__(
        self,
        url: str = STANDARD_URL,
        modell: str = MODELL,
        hent: Http = http,
        seed: int = SEED,
        temperatur: float = TEMPERATUR,
        tidsfrist: float = TIDSFRIST,
        lastegrense: float = LASTEGRENSE,
        fremdrift: float = FREMDRIFT,
    ):
        self.url = url.rstrip("/")
        self.modell = modell
        self._hent = hent
        self._seed = seed
        self._temperatur = temperatur
        self._tidsfrist = tidsfrist
        self._lastegrense = lastegrense
        self._fremdrift = fremdrift
        # L12: naar last_inn sist lastet modellen, med time.monotonic.
        self._lastet_ved: float | None = None

    def _kall(self, metode: str, sti: str, json: dict | None = None, tidsfrist: float = 10):
        return self._hent(metode, self.url + sti, json, tidsfrist)

    def lag_tekst(self, prompt: str) -> Modellsvar:
        kropp = {
            "model": self.modell,
            "prompt": prompt,
            "stream": False,
            "think": False,
            "options": {"temperature": self._temperatur, "seed": self._seed},
        }
        try:
            status, svar = self._kall("POST", "/api/generate", kropp, self._tidsfrist)
        except requests.Timeout as feil:
            raise ModellFeilet(f"tidsavbrudd etter {self._tidsfrist:g} s") from feil
        except requests.ConnectionError as feil:
            raise ModellFeilet("Ollama svarer ikke (kjører den?)") from feil
        except requests.RequestException as feil:
            raise ModellFeilet(type(feil).__name__) from feil
        if status == 404:
            # Ollama svarer 404 naar modellen ikke er hentet (gjennomgangen, BH8).
            raise ModellFeilet(f"modellen er ikke hentet (ollama pull {self.modell})")
        if status != 200:
            raise ModellFeilet(f"Ollama svarte HTTP {status}")
        if not isinstance(svar, dict) or not isinstance(svar.get("response"), str):
            # Story 10.15 (G11 i kodegjennomgangen av v1): gjelder bare dette svaret.
            raise SvaretFeilet("svaret fra Ollama hadde ingen tekst")
        return Modellsvar(
            tekst=svar["response"],
            modell=self.modell,
            modell_id=self._modell_id(),
            seed=self._seed,
            temperatur=self._temperatur,
            maskinvare=self._maskinvare(),
            ollama_versjon=self._versjon(),
        )

    def sjekk(self) -> str | None:
        """Svar c kl. 23:32: svarer Ollama, og har den modellen? Gir grunnen
        naar ikke, uten adressen, ellers None. Kalles foer foerste tekst."""
        try:
            status, svar = self._kall("GET", "/api/tags")
        except requests.RequestException:
            return "Ollama svarer ikke (kjører den?)"
        if status != 200:
            return f"Ollama svarte HTTP {status} på listen over modeller"
        modeller = svar.get("models") if isinstance(svar, dict) else None
        if not isinstance(modeller, list):
            return "Ollama ga en liste over modeller som ikke kunne leses"
        # Navnet staar i name eller model, og uten tag betyr det :latest
        # (gjennomgangen av svar c, ECH, BH8).
        navn = {_med_tag(m.get(felt)) for m in modeller if isinstance(m, dict) for felt in ("name", "model")}
        if _med_tag(self.modell) not in navn:
            return f"modellen {self.modell} er ikke hentet (ollama pull {self.modell})"
        return None

    def last_inn(self, venter: Callable[[float], None] | None = None) -> str | None:
        """Story 8.51: laster modellen i minnet, med /api/generate uten
        prompt og keep_alive, og venter hoeyst LASTEGRENSE. Gir grunnen naar
        den ikke ble klar, uten adressen og uten Ollamas feiltekst, ellers
        None. venter kalles med sekundene saa langt hver gang FREMDRIFT er
        gaatt. En feil som ikke kommer fra requests, reises igjen her, som
        nettsperren i testene."""
        kropp = {"model": self.modell, "keep_alive": LIGG_INNE}
        utfall: dict[str, object] = {}

        def kall() -> None:
            try:
                utfall["svar"] = self._kall("POST", "/api/generate", kropp, self._lastegrense)
            except BaseException as feil:  # gis videre til traaden som venter
                utfall["feil"] = feil

        traad = threading.Thread(target=kall, name="last-modellen", daemon=True)
        start = time.monotonic()
        traad.start()
        while True:
            igjen = self._lastegrense - (time.monotonic() - start)
            if igjen <= 0:
                break
            traad.join(min(self._fremdrift, igjen))
            if not traad.is_alive():
                break
            ventet = time.monotonic() - start
            if venter is not None and ventet < self._lastegrense:
                venter(ventet)
        if traad.is_alive():
            return f"{TIDEN_UTE}{varighet(self._lastegrense)}"
        feil = utfall.get("feil")
        if isinstance(feil, requests.Timeout):
            return f"{TIDEN_UTE}{varighet(self._lastegrense)}"
        if isinstance(feil, requests.ConnectionError):
            # L8: sjekken fikk svar, saa Ollama sluttet aa svare under lastingen.
            return "språkmodellen kunne ikke startes: Ollama sluttet å svare"
        if isinstance(feil, requests.RequestException):
            return f"språkmodellen kunne ikke startes ({type(feil).__name__})"
        if isinstance(feil, BaseException):
            raise feil
        status, svar = utfall["svar"]
        if status == 404:
            return f"modellen {self.modell} er ikke hentet (ollama pull {self.modell})"
        if status != 200:
            return f"språkmodellen kunne ikke startes: Ollama svarte HTTP {status}"
        if not isinstance(svar, dict) or svar.get("done") is not True:
            # L1: Ollamas svar paa en lasting har "done": true.
            return "språkmodellen kunne ikke startes (uventet svar)"
        self._lastet_ved = time.monotonic()
        return None

    def last(self, skriv: Callable[[str], None] = print) -> str | None:
        """Story 8.51: lastingen foer foerste tekst i hentingen, med
        fremdriften i utskriften. Kalles av ki_tekst._ikke_klar etter
        sjekk(), og bare for lokal. L12: er modellen lastet i samme kjoering
        for mindre enn NYLIG_LASTET siden, gjoeres ingenting."""
        if self._lastet_ved is not None and time.monotonic() - self._lastet_ved < NYLIG_LASTET:
            return None
        skriv(f"Starter språkmodellen ({self.modell}). Første gang etter en omstart kan det ta noen minutter.")
        grunn = self.last_inn(lambda sekunder: skriv(ventelinje(sekunder, self._lastegrense)))
        if grunn is None:
            skriv("Språkmodellen er klar.")
        return grunn

    def _les(self, sti: str):
        try:
            status, svar = self._kall("GET", sti)
        except requests.RequestException:
            return None
        return svar if status == 200 and isinstance(svar, dict) else None

    def _versjon(self) -> str | None:
        svar = self._les("/api/version")
        versjon = svar.get("version") if svar else None
        return versjon if isinstance(versjon, str) and versjon.strip() else None

    def _modeller(self, sti: str) -> list:
        modeller = (self._les(sti) or {}).get("models")
        return modeller if isinstance(modeller, list) else []

    def _modell_id(self) -> str | None:
        for modell in self._modeller("/api/tags"):
            if isinstance(modell, dict) and modell.get("name") == self.modell:
                digest = modell.get("digest")
                kort = digest.split(":")[-1] if isinstance(digest, str) else ""
                if len(kort) >= 12:
                    return kort[:12]
        return None

    def _maskinvare(self) -> str | None:
        """gpu naar hele modellen ligger paa grafikkortet, cpu naar ingenting
        gjoer det, og None naar den er delt eller ikke kan leses."""
        for modell in self._modeller("/api/ps"):
            if isinstance(modell, dict) and modell.get("name") == self.modell:
                stoerrelse, vram = modell.get("size"), modell.get("size_vram")
                if not isinstance(stoerrelse, int) or not isinstance(vram, int) or stoerrelse <= 0:
                    return None
                if vram >= stoerrelse:
                    return "gpu"
                if vram == 0:
                    return "cpu"
                return None
        return None
