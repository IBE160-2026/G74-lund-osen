"""Laster språkmodellen før hentingen - story 8.51, gruppens svar 14.12 kl.
02:05, AD-2, AD-8, NFR-04.

uv run python src/ki_last.py laster Gemma i Ollama med den samme grensen som
KI-steget i hentingen (ki_lokal.LASTEGRENSE), og skriver én linje mens den
venter, så startvinduet aldri står stille i minutter uten forklaring:

    Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … ferdig

Første del skrives før lastingen, og «ferdig» etter. Feiler den, eller går
tiden ut, slutter linja med «ikke ferdig», og en kort linje til sier grunnen.
Kommandoen gjelder bare OSE_KI_TJENESTE=lokal, og uten variabelen gjelder
lokal, som i hentingen (FR-608). Med en annen tjeneste gjør den ingenting og
skriver ingenting.

Kodene: 0 når modellen er klar eller tjenesten ikke er lokal, 1 når Ollama
ikke svarer, modellen ikke er hentet eller ikke ble klar, og 2 ved en
uventet feil. Ingen kode skal stoppe appen: startskriptet (8.47) starter den
uansett, og KI-steget i hentingen sjekker og laster selv (ki_tekst.py), så
kveldsjobben er trygg uten denne kommandoen.

Bare OSE_KI_* leses, fra miljøet og .env (ki_tekst.ki_innstillinger). Ingen
nøkkel til EODHD leses, og ingen kall går dit. Adressen og Ollamas feiltekst
skrives aldri ut.
"""

import os
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import TextIO

import ki_lokal
from ki_lokal import STANDARD_URL, Http, OllamaModell
from ki_tekst import LOKAL, ki_innstillinger

PROSJEKTROT = Path(__file__).resolve().parent.parent
# Gruppens svar 14.12 kl. 02:05, ordrett. «ferdig» eller «ikke ferdig» kommer etter.
LINJA = "Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … "
KLAR = 0
IKKE_KLAR = 1
UVENTET = 2


def _etter(grunn: str) -> str:
    return f"Grunnen: {grunn}. Appen starter likevel, og KI-teksten prøves igjen ved neste henting.\n"


def kjoer(env_fil: Path, miljoe: Mapping[str, str], ut: TextIO, hent: Http = ki_lokal.http) -> int:
    """Laster modellen når tjenesten er lokal. Gir utgangskoden."""

    def skriv(tekst: str) -> None:
        ut.write(tekst)
        ut.flush()

    try:
        innstillinger = ki_innstillinger(env_fil, miljoe)
    except Exception as feil:  # NFR-04: stopper aldri appen.
        skriv(f"KI-innstillingene kunne ikke leses ({type(feil).__name__}). Appen starter likevel.\n")
        return UVENTET
    verdi = innstillinger.get("OSE_KI_TJENESTE")
    if (LOKAL if verdi is None else verdi.strip().lower()) != LOKAL:
        return KLAR
    url = (innstillinger.get("OSE_KI_OLLAMA_URL") or STANDARD_URL).strip()
    skriv(LINJA)
    try:
        modell = OllamaModell(url=url, hent=hent)
        grunn = modell.sjekk() or modell.last_inn()
        kode = IKKE_KLAR if grunn else KLAR
    except AssertionError:
        # Nettsperren i testene (NettverkISTest) skal synes, ikke svelges.
        raise
    except Exception as feil:  # NFR-04: stopper aldri appen.
        grunn, kode = f"en uventet feil ({type(feil).__name__})", UVENTET
    if kode == KLAR:
        skriv("ferdig\n")
    else:
        skriv("ikke ferdig\n" + _etter(grunn))
    return kode


def main() -> None:
    sys.exit(kjoer(PROSJEKTROT / ".env", os.environ, sys.stdout))


if __name__ == "__main__":
    main()
