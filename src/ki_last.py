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

T2 i gjennomgangen av 8.51: kommandoen laster bare når KI-steget i hentingen
vil kjøre for inneværende børsdag (vil_kjoere), og ikke når brukeren har sagt
nei i startvinduet (data/ki-nei-ekte). Ellers gir den 0 uten utskrift. Basen
leses bare, som i dagen_ferdig.py, uten migrering.

T3: går tiden ut, skriver kommandoen data/ki-lasting-feilet med klokkeslettet,
og hentingen i samme start hopper over lastingen, uten rader og uten å slette
merket data/ki-modell-klar, så vinduet ikke venter 10 minutter til.
"""

import os
import sys
from collections.abc import Callable, Mapping
from datetime import datetime
from pathlib import Path
from typing import TextIO

import ki_lokal
import lagring_sqlite
from boersdag import OSLO, TIDSGRENSE, er_boersdag, norsk_dato
from ki_lokal import Http, OllamaModell

PROSJEKTROT = Path(__file__).resolve().parent.parent
# Gruppens svar 14.12 kl. 02:05, ordrett. «ferdig» eller «ikke ferdig» kommer etter.
LINJA = "Starter språkmodellen Gemma … (første gang kan det ta noen minutter) … "
KLAR = 0
IKKE_KLAR = 1
UVENTET = 2
# Story 3.7 (tillegg 3): svaret «3 Ikke nå» i startvinduet, i data/ (ki-modell.ps1).
NEI_FIL = "ki-nei-ekte"
# Det som gjør at KI-steget kjører i hentingen (dagen_ferdig.mangler_for_dagen).
MANGLER_FOER_KI = ("basen", "kurs ", "vurdering ", "KI-tekst ")


def _etter(grunn: str) -> str:
    return f"Grunnen: {grunn}. Appen starter likevel, og KI-teksten prøves igjen ved neste henting.\n"


def _merk_tiden_ute(base: Path, oeyeblikk: datetime) -> None:
    """T3: hentingen i samme start hopper over lastingen (ki_tekst.py). Kan
    fila ikke skrives, venter hentingen paa modellen som foer."""
    try:
        fil = base.parent.parent / ki_lokal.LASTING_FEILET_FIL
        fil.parent.mkdir(parents=True, exist_ok=True)
        fil.write_text(oeyeblikk.isoformat() + "\n", encoding="utf-8")
    except OSError:
        pass


def vil_kjoere(base_sti: Path, oeyeblikk: datetime) -> bool:
    """T2: om KI-steget i hentingen vil kjøre nå. En børsdag før kl. 22
    kjører det bare ved første henting i en tom base (tidskontrollen i
    fetch_prices.kjoer, story 2.3c). Ellers kjører det når inneværende
    børsdag mangler kurs, vurdering eller KI-tekst for en aksje, som
    dagen_ferdig.py avgjør det for kveldsjobben. Kan basen ikke leses, lastes
    modellen, fordi hentingen da prøver likevel."""
    from dagen_ferdig import mangler_for_dagen
    from fetch_prices import base_er_tom

    try:
        if er_boersdag(norsk_dato(oeyeblikk)) and oeyeblikk.astimezone(OSLO).time() < TIDSGRENSE:
            return base_er_tom(base_sti)
        _, mangler = mangler_for_dagen(base_sti, oeyeblikk)
    except Exception:  # NFR-04: hentingen proever selv, saa modellen lastes.
        return True
    return any(m.startswith(MANGLER_FOER_KI) for m in mangler)


def kjoer(
    env_fil: Path,
    miljoe: Mapping[str, str],
    ut: TextIO,
    hent: Http = ki_lokal.http,
    base_sti: Path | None = None,
    klokke: Callable[[], datetime] | None = None,
) -> int:
    """Laster modellen når tjenesten er lokal og KI-steget vil kjøre. Gir
    utgangskoden. Uten base_sti gjelder basen hentingen bruker, og uten
    klokke klokka (fetch_prices.naa)."""

    linja_skrevet = False

    def skriv(tekst: str) -> None:
        ut.write(tekst)
        ut.flush()

    try:
        # L5 i gjennomgangen: importene inne i try, saa en feil i dem ogsaa
        # gir en kode og ingen spor.
        from ki_tekst import ki_innstillinger, velg_modell

        try:
            innstillinger = ki_innstillinger(env_fil, miljoe)
        except Exception as feil:  # NFR-04: stopper aldri appen.
            skriv(f"KI-innstillingene kunne ikke leses ({type(feil).__name__}). Appen starter likevel.\n")
            return UVENTET
        # L4: samme tolking som hentingen. En adresse som ikke kan brukes,
        # eller en annen tjeneste, gir ingen modell her, og hentingen sier fra.
        valgt = velg_modell(innstillinger, lambda _: None)
        if not isinstance(valgt, OllamaModell):
            return KLAR
        base = Path(base_sti if base_sti is not None else lagring_sqlite.BASE_STI)
        if (base.parent.parent / NEI_FIL).exists():
            return KLAR
        if klokke is None:
            from fetch_prices import naa as klokke
        if not vil_kjoere(base, klokke()):
            return KLAR
        skriv(LINJA)
        linja_skrevet = True
        try:
            modell = OllamaModell(url=valgt.url, hent=hent)
            grunn = modell.sjekk() or modell.last_inn()
            kode = IKKE_KLAR if grunn else KLAR
            if grunn and grunn.startswith(ki_lokal.TIDEN_UTE):
                _merk_tiden_ute(base, klokke())
        except AssertionError:
            # Nettsperren i testene (NettverkISTest) skal synes, ikke svelges.
            raise
        except Exception as feil:  # NFR-04: stopper aldri appen.
            grunn, kode = f"en uventet feil ({type(feil).__name__})", UVENTET
    except KeyboardInterrupt:
        # L5: Ctrl+C i vinduet stopper bare kommandoen, ikke appen.
        if linja_skrevet:
            skriv("ikke ferdig\n" + _etter("kommandoen ble avbrutt"))
        return UVENTET
    except AssertionError:
        raise
    except Exception as feil:  # L5: ogsaa foer linja, uten spor (NFR-04).
        if linja_skrevet:
            skriv("ikke ferdig\n" + _etter(f"en uventet feil ({type(feil).__name__})"))
        else:
            skriv(f"Språkmodellen ble ikke startet: en uventet feil ({type(feil).__name__}). Appen starter likevel.\n")
        return UVENTET
    if kode == KLAR:
        skriv("ferdig\n")
    else:
        skriv("ikke ferdig\n" + _etter(grunn))
    return kode


def main() -> None:
    sys.exit(kjoer(PROSJEKTROT / ".env", os.environ, sys.stdout))


if __name__ == "__main__":
    main()
