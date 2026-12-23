"""KI-teksten i hentekommandoen - story 10.2, PR F, FR-603, FR-604, FR-608,
NFR-04, AD-17.

Hentekommandoen kaller lag_ki_tekster etter at dagens vurderinger er skrevet
(AD-17), og bare da. For hver aksje med en vurdering for boersdagen og ingen
rad i KILogg kalles modellen én gang (lag_ki_rad i ki_modell.py), og raden
skrives. Finnes raden, staar den, ogsaa naar modellen feilet, og modellen
kalles ikke (FR-604, svar 2 kl. 15:53). En aksje med en grunn i stedet for
vurdering faar ingen KI-tekst: det er ingenting aa forklare.

Foer foerste kall sjekkes det at tjenesten svarer og har modellen (svar c
kl. 23:32). Story 8.51: for lokal lastes modellen ogsaa, med en egen grense
og fremdrift i utskriften (OllamaModell.last). Gjoer den ikke det, eller
blir modellen ikke klar, skrives ingen rader for dagen, og utskriften sier
hvorfor og at samme kommando kan kjoeres igjen samme kveld, med 0 kall
til EODHD. Et tidsavbrudd i lastingen gir altsaa ingen rader, mens et
tidsavbrudd i en tekst etterpaa gir rader om at modellen feilet. Formaalet
med FR-604, at en tekst ikke kan lages paa nytt til man faar en man liker,
holder, fordi ingen tekst ble laget. Svarer den, skrives
radene som foer: feiler modellen for én aksje, faar den en rad om det (svar
2), og modellen kalles ikke for resten den kvelden. De faar en rad om at den
feilet, uten aa vente paa en tidsfrist til for hver (gjennomgangen av PR F,
BH3).

Rekkefoelgen er vurdering, saa KI-rad, hver i sin transaksjon (punktet i
deferred-work.md fra 4.3). Stopper kjoeringen mellom dem, lager samme
kommando kjoert igjen radene som mangler: med 0 kall til EODHD naar basen har
kursene, og foer et nytt forsoek naar den ikke har det.

Ingenting her kan stoppe hentingen eller endre utgangskoden (NFR-04): en
feil skrives ut, med sporet paa stderr, og steget stopper. Er det blitt en
ny boersdag i Oslo, kalles ikke modellen, og steget stopper med beskjed
(punktet i deferred-work.md fra 4.2). Utskriften har antall, aldri teksten
eller tall fra kildene (regel 16).

Ingen kall til EODHD gaar herfra: steget leser bare basen.

Story 10.14 (G12 i kodegjennomgangen av v1): en egen aksje som siden merker
«Utenfor målingen», sendes med merket (ki_grunnlag), saa prompten ber modellen
si at grensene ikke er maalt paa den. Regelen er den siden bruker
(ferdige_lister.egne_utenfor): bare egne aksjer, med omsetningen under 32
MNOK eller ikke maalt. Foer 10.14 ble merket aldri sendt. Prompten er ikke
endret, saa versjonen staar.

Story 10.2e: grunnlaget faar dagen (lag_dagsbilde i ki_grunnlag.py), med
kursene, indeksen og de lagrede vurderingene fra basen. Bare fortegn og
antall sendes.

Story 10.9: grunnlaget faar ogsaa de tre moenstrene (moenstrene.py), regnet
av de samme radene og kursene. Det er antall dager, og ingen kurs eller
prosent sendes.

velg_modell leser OSE_KI_TJENESTE og OSE_KI_OLLAMA_URL (svar 5 og 8):
«av» gir ingen modell, og uten variabelen gjelder «lokal» (FR-608). Det er
én tjeneste per kjoering, uten stille overgang til en annen.

Story 10.7: «gemini», «anthropic» og «openai» bruker brukerens egen noekkel,
fra OSE_KI_GEMINI_NOKKEL, OSE_KI_ANTHROPIC_NOKKEL eller OSE_KI_OPENAI_NOKKEL.
Mangler den, faar tjenesten modellen likevel, og ingen annen. Sjekken foer
foerste kall gjelder ogsaa dem (10.7b, gruppens svar 22.10 kl. 14:38): mangler
noekkelen eller har tegn som ikke kan sendes, skrives ingen rader, og den kan
legges inn og hentingen kjoeres igjen samme kveld. Noekkelen skrives aldri ut.

Story 10.6 (FR-607): med med_dagen lages ogsaa teksten om hele boersdagen,
etter tekstene for hver aksje, med ett kall til modellen per boersdag
(NFR-02). Grunnlaget regnes av dagsgrunnlag.py, prompten og kontrollen er i
ki_dagen.py, og raden har emnet Emne.dagen. Finnes raden, staar den. Sjekken
foer foerste kall gjelder ogsaa naar bare teksten om dagen mangler, og feilet
modellen for en aksje, kalles den ikke for dagen.

Story 10.15 (G11 i kodegjennomgangen av v1, gruppens svar 24.11 kl. 21:47):
bare en feil som gjelder tjenesten, stopper resten: tidsavbrudd, nettfeil,
en status fra tjenesten, ogsaa en avvist noekkel. En feil som gjelder det
ene svaret (et tomt svar, et svar som ble kortet av, et avslag), gir aksjen
en rad om det, og modellen kalles for neste aksje og for dagen. Slaget
kommer fra lag_ki_rad_med_slag, aldri fra teksten i grunnen. Etter
GRENSE_PAA_RAD slike svar paa rad kalles modellen ikke for resten, saa en
modell som svarer tomt hver gang, ikke kalles én gang per aksje.

Gruppens svar 10.12 kl. 11:40 (T3 i gjennomgangen av 9.34): hentingen eier
merket data/ki-modell-klar som siden leser (app.modellen_er_klar). Det
slettes naar teksten ikke kan lages paa grunn av modellen eller noekkelen,
og skrives naar modellen har gitt tekst i rader som er skrevet (merk_klar).
Story 8.51 (T1 i gjennomgangen): feiler bare lastingen av modellen, staar
merket, fordi modellen er hentet og steget proeves igjen.
Vinduet skriver det fortsatt ved start, og hentingen retter det etterpaa.
"""

import sqlite3
import sys
import traceback
from collections.abc import Callable, Mapping
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import dotenv_values

import ferdige_lister
import ki_anthropic
import ki_gemini
import ki_openai
from boersdag import forrige_boersdag, innevaerende_boersdag, norsk_dato
from dagsgrunnlag import dagsgrunnlag, vanlig_fra
from hovedindeks import valgt_indeks
from ki_anthropic import AnthropicModell
from ki_dagen import DAGSPROMPTVERSJON, dagsrad_uten_kall, kontroller_dagen, lag_dagsrad
from ki_eksempel import tekst_om_aksjen, tekst_om_dagen
from ki_formene import ordlyd_om_hovedindeksen
from ki_gemini import GeminiModell
from ki_grunnlag import ki_grunnlag, lag_dagsbilde
from ki_kontroll import kontroller
from ki_lokal import FERSK, LASTEGRENSE, LASTING_FEILET_FIL, LASTINGEN, STANDARD_URL, TIDEN_UTE, OllamaModell, varighet
from ki_modell import SVARET, TJENESTEN, Modell, lag_ki_rad_med_slag
from ki_openai import OpenAIModell
from ki_prompt import PROMPTVERSJON
from ki_visning import MODELL_KLAR_FIL
from kilogg import AKSJE, DAG, Emne, IkkeInnevaerendeBoersdag, KIRad, Reservetekst
from kursdata import AKSJEUNIVERS, Aksje
from lagring_sqlite import (
    ForrigeDag,
    SqliteIndekslager,
    SqliteKILogg,
    SqliteKurslager,
    SqliteVurderingslager,
    aapne_base,
)
from moenstrene import lag_moenstrene
from vurderingsdata import Vurdering

AV = "av"
LOKAL = "lokal"
# Tjenestene i FR-608 med egen noekkel (story 10.7): modellen og variabelen
# med noekkelen.
MED_NOEKKEL = {
    "gemini": (GeminiModell, ki_gemini.NOEKKEL_VARIABEL),
    "anthropic": (AnthropicModell, ki_anthropic.NOEKKEL_VARIABEL),
    "openai": (OpenAIModell, ki_openai.NOEKKEL_VARIABEL),
}
# Adressene som er paa maskinen eller i compose. En annen adresse sender
# prompten dit, og hentingen sier fra (gjennomgangen av PR F, BH13).
LOKALE_VERTER = ("127.0.0.1", "localhost", "::1", "ollama")
# Story 10.15 (G11 i kodegjennomgangen av v1): saa mange svar uten tekst paa
# rad, av slaget som gjelder bare det ene svaret, foer modellen ikke kalles
# for resten av aksjene og dagen.
GRENSE_PAA_RAD = 3

_NOEKLER = (
    "OSE_KI_TJENESTE",
    "OSE_KI_OLLAMA_URL",
    "OSE_KI_GEMINI_NOKKEL",
    "OSE_KI_ANTHROPIC_NOKKEL",
    "OSE_KI_OPENAI_NOKKEL",
)


def ki_innstillinger(env_fil: Path, miljoe: Mapping[str, str]) -> dict[str, str]:
    """OSE_KI_* per noekkel: miljoeet foerst, saa .env. Bare noeklene i
    _NOEKLER tas med. Sier miljoeet «av», leses ikke fila, saa testene (conftest.py)
    aldri leser den."""
    innstillinger = {n: miljoe[n] for n in _NOEKLER if n in miljoe}
    if innstillinger.get("OSE_KI_TJENESTE", "").strip().lower() == AV:
        return innstillinger
    if env_fil.is_file():
        fra_fil = dotenv_values(env_fil)
        for n in _NOEKLER:
            if n not in innstillinger and fra_fil.get(n) is not None:
                innstillinger[n] = fra_fil[n]
    return innstillinger


def velg_modell(innstillinger: Mapping[str, str], skriv: Callable[[str], None] = print) -> Modell | None:
    """Modellen for kjoeringen, eller None naar KI er av eller ikke kan brukes."""
    verdi = innstillinger.get("OSE_KI_TJENESTE")
    tjeneste = LOKAL if verdi is None else verdi.strip().lower()
    if tjeneste == AV:
        return None
    if tjeneste == LOKAL:
        url = (innstillinger.get("OSE_KI_OLLAMA_URL") or STANDARD_URL).strip()
        deler = urlsplit(url)
        if deler.scheme not in ("http", "https") or not deler.hostname:
            skriv("OSE_KI_OLLAMA_URL er ikke en adresse som http://127.0.0.1:11434. Ingen KI-tekst i kveld.")
            return None
        if deler.hostname not in LOKALE_VERTER:
            skriv(f"OSE_KI_OLLAMA_URL peker til {deler.hostname}, ikke til maskinen. Prompten sendes dit.")
        return OllamaModell(url=url)
    if tjeneste in MED_NOEKKEL:
        klasse, variabel = MED_NOEKKEL[tjeneste]
        noekkel = (innstillinger.get(variabel) or "").strip()
        modell = klasse(noekkel)
        # Bare det som er galt: om noe venter paa teksten, og om man kan
        # hente igjen, vet foerst lag_ki_tekster (gjennomgangen av 10.7b, BH2, ECH3).
        if not noekkel:
            skriv(
                f"OSE_KI_TJENESTE={tjeneste}, men {variabel} mangler i .env og i miljøet. "
                "KI-teksten lages ikke før den er lagt inn."
            )
        elif grunn := modell.sjekk():
            skriv(f"OSE_KI_TJENESTE={tjeneste}, men {grunn}. KI-teksten lages ikke før den er rettet.")
        else:
            # Som for en adresse utenfor maskinen: utskriften sier at
            # grunnlaget sendes ut (gjennomgangen av 10.7, BH8).
            skriv(f"KI-teksten lages av {tjeneste} ({modell.modell}) med nøkkelen din. Grunnlaget sendes dit.")
        return modell
    skriv(
        "OSE_KI_TJENESTE har en ukjent eller tom verdi. Bruk lokal, gemini, anthropic, openai eller av. "
        "Ingen KI-tekst i kveld."
    )
    return None


def modell_fra_miljoeet(
    env_fil: Path, miljoe: Mapping[str, str], skriv: Callable[[str], None] = print
) -> Modell | None:
    """Det main kaller. Kan innstillingene ikke leses, blir det ingen KI-tekst,
    og hentingen gaar som foer (NFR-04)."""
    try:
        return velg_modell(ki_innstillinger(env_fil, miljoe), skriv)
    except Exception as feil:  # NFR-04: KI-laget stopper aldri hentingen.
        skriv(f"KI-teksten: innstillingene kunne ikke leses ({type(feil).__name__}). Ingen KI-tekst i kveld.")
        return None


def regeltekst(vurdering: Vurdering) -> str:
    """Det regelen sa, med fortegnene, styrken og retningen (FR-604)."""

    def tegn(verdi: int) -> str:
        return f"+{verdi}" if verdi > 0 else str(verdi)

    return (
        f"Trend {tegn(vurdering.trend)}, bevegelse {tegn(vurdering.bevegelse)}, "
        f"interesse {tegn(vurdering.interesse)}. Styrke {vurdering.styrke}, "
        f"retning {vurdering.retning}."
    )


def _kursene(tilkobling, lista: tuple[Aksje, ...]):
    """Kursene for aksjene i lista og hovedindeksen, eller None for den."""
    kurser = SqliteKurslager(tilkobling, lista)
    serier = {aksje.symbol: kurser.serie(aksje.symbol) for aksje in lista}
    # Gjennomgangen av 10.2e (BH9, VG2): kan indeksen ikke leses, faar
    # grunnlaget ikke hovedindeksen, og tekstene lages likevel, som paa
    # forsiden (app._hovedindeks).
    try:
        indekser = SqliteIndekslager(tilkobling)
        symboler = indekser.symboler()
        indeksserie = indekser.serie(valgt_indeks(symboler)) if symboler else None
    except (sqlite3.Error, ValueError):
        indeksserie = None
    return serier, indeksserie


def _utenfor_maalingen(tilkobling, skriv: Callable[[str], None]) -> frozenset[str]:
    """Story 10.14 (G12 i kodegjennomgangen av v1): aksjene som sendes med
    merket «Utenfor målingen», fra samme funksjon som siden bruker for merket
    (ferdige_lister.egne_utenfor). Bare lesing, og ingen kall. Kan omsetningen
    ikke leses, sendes ingen med merket, som paa siden, som da ikke viser
    det, og utskriften sier det. Tekstene lages likevel (NFR-04)."""
    try:
        return ferdige_lister.egne_utenfor(tilkobling)
    except (sqlite3.Error, ValueError) as feil:
        skriv(
            f"KI-teksten: omsetningen kunne ikke leses ({type(feil).__name__}), så ingen aksje får merket "
            "«Utenfor målingen» i tekstene i kveld."
        )
        return frozenset()


def _grunnlagene(
    tilkobling,
    vurderinger: SqliteVurderingslager,
    dato: date,
    lista: tuple[Aksje, ...],
    mangler,
    skriv: Callable[[str], None] = print,
) -> dict[str, Mapping[str, object]]:
    """Grunnlaget med dagen for hver aksje som mangler raden - story 10.2e.
    Kursene, indeksen og vurderingene leses fra basen, og bare fortegn og
    antall kommer med (ki_grunnlag). Story 10.14: og merket «Utenfor
    målingen» for aksjene siden merker."""
    serier, indeksserie = _kursene(tilkobling, lista)
    # Story 10.14: leses én gang, og bare naar minst én aksje mangler raden.
    utenfor = _utenfor_maalingen(tilkobling, skriv) if mangler else frozenset()
    grunnlagene = {}
    for aksje, vurdering in mangler:
        tidligere = vurderinger.les_periode(aksje.symbol, date.min, dato)
        dagen = lag_dagsbilde(aksje, dato, vurdering, tidligere, lista, serier, indeksserie)
        # Story 10.9: de tre moenstrene, av de samme radene og kursene.
        moenstrene = lag_moenstrene(dato, vurdering, tidligere, serier.get(aksje.symbol, []), indeksserie)
        grunnlagene[aksje.symbol] = ki_grunnlag(
            vurdering, utenfor_maalingen=aksje.symbol in utenfor, dagen=dagen, moenstrene=moenstrene
        )
    return grunnlagene


def _grunnlaget_for_dagen(tilkobling, logg, vurderinger, dato, lista, skrivbar, skriv):
    """Story 10.6: grunnlaget for teksten om dagen, eller None, og hva som
    skal staa i utskriften.

    Gjennomgangen (BH4, ECH1, VG3): teksten lages bare naar hver aksje i
    lista har en rad for dagen, med vurdering eller grunn. Ellers ville en
    henting med aksjer som venter paa et nytt forsoek, skrevet raden av et
    grunnlag uten dem, og siden ville aldri vist den, fordi raden staar.
    BH5: bare for inneveerende boersdag, saa en eldre dag uten raden ikke
    stopper steget. BH11: en feil her stopper ikke tekstene for aksjene."""
    if logg.les(Emne.dagen(dato)) is not None:
        return None, "sto fra før"
    if skrivbar() != dato:
        return None, None
    try:
        radene = {a.symbol: vurderinger.les(a.symbol, dato) for a in lista}
        if any(rad is None for rad in radene.values()):
            return None, "venter til alle aksjene har en rad for dagen"
        serier, indeksserie = _kursene(tilkobling, lista)
        # Story 10.10 (tillegget kl. 17:21): vurderingene foer dagen, til antallet mot vanlig.
        tidligere = {a.symbol: vurderinger.les_periode(a.symbol, vanlig_fra(dato), dato) for a in lista}
        return dagsgrunnlag(dato, lista, radene, serier, indeksserie, tidligere=tidligere), None
    except Exception as feil:  # NFR-04: teksten om dagen stopper ikke resten.
        skriv(f"Teksten om dagen: grunnlaget kunne ikke regnes ({type(feil).__name__}).")
        return None, "ble ikke laget"


def _rad_uten_kall(
    emne: Emne, vurdering: Vurdering, grunnlag: Mapping[str, object], modell: Modell, foerste: str
) -> KIRad:
    from ki_prompt import PROMPTVERSJON

    return KIRad(
        emne=emne,
        grunnlag=grunnlag,
        regelen=regeltekst(vurdering),
        tekst=None,
        besto=False,
        grunn=f"modellen feilet: ikke kalt, fordi den feilet for {foerste} i samme kjøring",
        promptversjon=PROMPTVERSJON,
        tjeneste=modell.tjeneste,
        modell=modell.modell,
    )


def _tiden_gikk_ut_ved_start(merke: Path | None, modell: Modell, klokke: Callable[[], datetime]) -> bool:
    """T3 i gjennomgangen av 8.51: gikk tiden ut i ki_last.py i samme start,
    staar data/ki-lasting-feilet med klokkeslettet. Fila brukes én gang og
    slettes, og den gjelder bare naar den er yngre enn FERSK. Bare for en
    modell med last (lokal), og bare med merket, saa demoen og testene uten
    merke er som foer."""
    if merke is None or not callable(getattr(modell, "last", None)):
        return False
    fil = Path(merke).parent / LASTING_FEILET_FIL
    try:
        if not fil.is_file():
            return False
        skrevet = datetime.fromisoformat(fil.read_text(encoding="utf-8").strip())
        fil.unlink(missing_ok=True)
        alder = (klokke() - skrevet).total_seconds()
    except (OSError, ValueError, TypeError):
        return False
    return 0 <= alder <= FERSK


def _ikke_klar(modell: Modell, skriv: Callable[[str], None] = print, tiden_gikk_ut: bool = False) -> str | None:
    """Grunnen til at tjenesten ikke kan brukes i kveld, eller None. Ollama
    sjekker at den svarer og har modellen, og tjenestene i 10.7 at noekkelen
    finnes og kan sendes (10.7b). En modell uten sjekk regnes som klar, som de
    falske i testene. En sjekk som ikke gir en tekst, regnes ogsaa som klar.

    Story 8.51: sa sjekken ja, og har modellen last (bare OllamaModell),
    lastes modellen, med fremdriften i skriv. Grunnen fra lastingen gjelder
    som grunnen fra sjekken."""
    sjekk = getattr(modell, "sjekk", None)
    grunn = sjekk() if callable(sjekk) else None
    if isinstance(grunn, str) and grunn.strip():
        return grunn
    last = getattr(modell, "last", None)
    if tiden_gikk_ut and callable(last):
        # T3: vinduet ventet alt paa modellen i denne starten.
        return f"{TIDEN_UTE}{varighet(LASTEGRENSE)} da appen startet"
    grunn = last(skriv) if callable(last) else None
    return grunn if isinstance(grunn, str) and grunn.strip() else None


def _hva_naa(grunn: str) -> str:
    """Det brukeren gjoer foer neste kjoering, etter grunnen (BH1, ECH)."""
    if grunn.startswith("OSE_KI_"):
        # Miljoeet gaar foran .env (ki_innstillinger), saa begge nevnes
        # (gjennomgangen av 10.7b, BH1, ECH1, ECH2).
        return (
            "Legg nøkkelen inn eller rett den i .env, eller i miljøet, som går foran, "
            "se «Egen nøkkel til Gemini, Anthropic eller OpenAI» i docs/installasjon.md"
        )
    if grunn.startswith(LASTINGEN):
        # Story 8.51: modellen ble ikke klar, oftest fordi minnet er fullt.
        return "Lukk gjerne programmer som bruker mye minne, så språkmodellen får plass"
    if "ikke hentet" in grunn:
        return "Hent modellen, se «Den lokale modellen» i docs/installasjon.md"
    # Story 3.7 (tillegg 1): paa en ny PC er Ollama kanskje ikke installert.
    return "Start Ollama, eller installer den, se «Den lokale modellen» i docs/installasjon.md"


def modellmerket(base_sti: Path) -> Path:
    """Merket ved siden av db/, der siden leser det (app.modellen_er_klar)."""
    return Path(base_sti).parent.parent / MODELL_KLAR_FIL


def merk_klar(merke: Path | None, klar: bool, dato: date, skriv: Callable[[str], None]) -> None:
    """T3 (gruppens svar 10.12 kl. 11:40): skriver merket naar modellen har
    gitt tekst, og sletter det naar teksten ikke kan lages paa grunn av
    modellen eller noekkelen. Uten merke (demoen) gjoeres ingenting. En feil
    her stopper aldri hentingen (NFR-04)."""
    if merke is None:
        return
    try:
        if klar:
            merke.write_text(f"Modellen ga KI-tekst for børsdagen {dato.isoformat()}.\n", encoding="utf-8")
        else:
            merke.unlink(missing_ok=True)
    except OSError as feil:
        skriv(f"KI-teksten: {merke.name} kunne ikke {'skrives' if klar else 'slettes'} ({type(feil).__name__}).")


def lag_reservetekst(rad: KIRad) -> Reservetekst | None:
    """Story 4.4 (gruppens svar 18.12 kl. 22:47): teksten etter faste regler
    naar kontrollen stoppet KI-teksten, av det samme grunnlaget som modellen
    fikk (ki_eksempel.py), og kjoert gjennom den samme kontrollen. None naar
    teksten besto, eller modellen feilet."""
    if rad.besto or rad.modellen_feilet or rad.emne.slag not in (AKSJE, DAG):
        return None
    if rad.emne.slag == DAG:
        tekst, versjon = tekst_om_dagen(rad.grunnlag), DAGSPROMPTVERSJON
        svar = kontroller_dagen(tekst, rad.grunnlag)
    else:
        tekst, versjon = tekst_om_aksjen(rad.grunnlag, ordlyd_om_hovedindeksen(rad.grunnlag)), PROMPTVERSJON
        svar = kontroller(tekst, rad.grunnlag)
    return Reservetekst(emne=rad.emne, tekst=tekst, besto=svar.besto, grunn=svar.grunn, promptversjon=versjon)


def _skriv_reserve(logg: SqliteKILogg, rad: KIRad, skriv: Callable[[str], None]) -> bool | None:
    """Reserveteksten for raden som ble skrevet. Gir om den besto, eller None
    naar ingen ble lagret. En feil her stopper verken hentingen eller resten
    av KI-tekstene (NFR-04)."""
    try:
        reserve = lag_reservetekst(rad)
        if reserve is None or not logg.skriv_reserve(reserve):
            return None
        return reserve.besto
    except (IkkeInnevaerendeBoersdag, AssertionError):
        # Gjennomgangen av 4.4 (ECH2): nettsperren i testene skal synes, som i lag_ki_tekster.
        raise
    except Exception as feil:  # NFR-04
        skriv(f"Reserveteksten for {rad.emne.symbol or 'dagen'} kunne ikke lagres: {type(feil).__name__}.")
        return None


def _om_reservene(besto: int, besto_ikke: int) -> str:
    """Story 4.4, gjennomgangen (BL1): « (2 fikk en reservetekst som besto,
    og for 1 besto heller ikke reserveteksten)», med bare delene som ikke er
    0, og ingenting naar ingen reservetekst ble lagret."""
    deler = []
    if besto:
        deler.append(f"{besto} fikk en reservetekst som besto")
    if besto_ikke:
        deler.append(f"for {besto_ikke} besto heller ikke reserveteksten")
    return f" ({', og '.join(deler)})" if deler else ""


def lag_ki_tekster(
    base_sti: Path,
    dato: date,
    klokke: Callable[[], datetime],
    modell: Modell | None,
    skriv: Callable[[str], None] = print,
    lista: tuple[Aksje, ...] = AKSJEUNIVERS,
    basen_har_kursene: bool = True,
    foerste_henting: bool = False,
    med_dagen: bool = False,
    merke: Path | None = None,
    forrige_dag: ForrigeDag | None = None,
) -> bool:
    """KI-raden for hver aksje som har en vurdering og mangler raden.

    Gir False bare naar sjekken fra svar c sa nei, saa kalleren kan la vaere
    aa sjekke paa nytt i samme kjoering. basen_har_kursene sier om en ny
    kjoering samme kveld gir 0 kall til EODHD: det gjoer den bare naar basen
    har dagens kurs for alle aksjene.

    Story 2.3c: med foerste_henting er dato forrige boersdag, fra foerste
    henting paa dagtid i en tom base. Radene skrives for den dagen
    (foerste_dag i SqliteKILogg). Steget stopper hvis forrige boersdag
    regnet fra klokka ikke lenger er dato, og sier nei til tjenesten uten aa
    love en ny kjoering (gjennomgangen, BH6, ECH1).

    Story 2.28 (gruppens svar 22.12 kl. 11:55, valg a): forrige_dag er bildet
    hentingen tok i starten av kjoeringen, foer vurderingene ble skrevet, og
    loggen godtar dagen bare naar vurdering og loggens tabell var tomme i det.
    Uten bildet tas det naar loggen lages, og da har vurdering alt radene
    fra samme kjoering, saa dagen avvises.
    """

    def skrivbar() -> date:
        dagens = innevaerende_boersdag(norsk_dato(klokke()))
        return forrige_boersdag(dagens) if foerste_henting else dagens

    if modell is None:
        # T3: uten modell lages ingen tekst, og siden sier ikke at den er klar.
        merk_klar(merke, False, dato, skriv)
        return True
    besto = stoppet = feilet = sto = 0
    # Story 4.4: de stoppede som fikk en reservetekst som besto, og som ikke besto.
    reserve_besto = reserve_besto_ikke = 0
    # Story 10.15 (G11 i kodegjennomgangen av v1): feilene som gjaldt bare det
    # ene svaret, og om grensen for slike paa rad ble naadd, til utskriften.
    bare_svaret = 0
    naadde_grensen = False
    # Story 10.6: hva som skjedde med teksten om dagen, til utskriften.
    om_dagen: str | None = None

    def antall() -> str:
        tekst = f"{besto + stoppet + feilet} rader ble skrevet"
        return tekst + (f", og {sto} sto fra før" if sto else "")

    try:
        tilkobling = aapne_base(base_sti)
    except Exception as feil:  # NFR-04: KI-laget stopper aldri hentingen.
        skriv(f"KI-teksten: basen kunne ikke åpnes ({type(feil).__name__}). Ingen KI-tekst i kveld.")
        return True
    try:
        vurderinger = SqliteVurderingslager(tilkobling, klokke, lista)
        logg = SqliteKILogg(tilkobling, klokke, foerste_dag=(forrige_dag or dato) if foerste_henting else None)
        mangler: list[tuple[Aksje, Vurdering]] = []
        for aksje in lista:
            vurdering = vurderinger.les(aksje.symbol, dato)
            # Story 2.17: ingen KI-tekst for en rad regnet i ettertid.
            if not isinstance(vurdering, Vurdering) or vurdering.ettertid:
                continue
            if logg.les(Emne.aksje(aksje.symbol, dato)) is not None:
                sto += 1
                continue
            mangler.append((aksje, vurdering))
        # Story 10.6: teksten om dagen mangler naar raden mangler og minst én
        # aksje er vurdert, og da gjelder sjekken foer foerste kall ogsaa den.
        dagens_grunnlag = None
        if med_dagen:
            dagens_grunnlag, om_dagen = _grunnlaget_for_dagen(
                tilkobling, logg, vurderinger, dato, lista, skrivbar, skriv
            )
        # Svar c kl. 23:32: svarer ikke tjenesten, eller mangler modellen,
        # skrives ingen rader, og samme kommando kan kjoeres igjen.
        if (mangler or dagens_grunnlag is not None) and skrivbar() != dato:
            raise IkkeInnevaerendeBoersdag(dato.isoformat())
        # Sjekken en gang, ogsaa ved foerste henting.
        grunn = (
            _ikke_klar(modell, skriv, _tiden_gikk_ut_ved_start(merke, modell, klokke))
            if mangler or dagens_grunnlag is not None
            else None
        )
        if grunn and not grunn.startswith(LASTINGEN):
            # T3: modellen eller noekkelen er ikke klar, saa merket slettes.
            # Story 8.51 (T1 i gjennomgangen): feilet bare lastingen, er
            # modellen der, og merket staar, saa siden sier at teksten kommer
            # ved neste henting, ikke at maskinen mangler en modell.
            merk_klar(merke, False, dato, skriv)
        if grunn and not foerste_henting and skrivbar() != dato:
            # L9 i gjennomgangen av 8.51: gikk tiden ut i lastingen etter
            # midnatt, kan dagen ikke faa rader lenger, saa linja lover ikke
            # «foer midnatt».
            raise IkkeInnevaerendeBoersdag(dato.isoformat())
        if grunn and foerste_henting:
            # Gjennomgangen av 2.3c, ECH1: etter foerste henting er dagen
            # ikke inneveerende boersdag. Rettet 2026-12-23 (story 2.28, ECH1,
            # gruppens svar kl. 13:35): en ny start foer kl. 22 samme dag lager
            # teksten naar ki_logg ikke har rader for dagen. Var «kan ikke
            # lages senere».
            skriv(
                f"Ingen KI-tekst for børsdagen {dato.isoformat()}: {grunn}. Ingen rader er skrevet i "
                "KI-loggen. Teksten for den dagen lages ved en ny start før kl. 22 i dag, når modellen "
                "er klar, og ellers aldri, fordi dagen da ikke er inneværende børsdag (AD-7). "
                "Kveldens henting lager tekstene for dagens børsdag. "
                # Story 3.7 (tillegg 1): ogsaa her hvor det staar hvordan den slaas paa.
                f"{_hva_naa(grunn)}."
            )
            return False
        if grunn:
            skriv(
                f"Ingen KI-tekst for børsdagen {dato.isoformat()} ennå: {grunn}. Ingen rader er "
                f"skrevet i KI-loggen, og {len(mangler)} aksjer venter på teksten"
                + (f" ({sto} har den fra før)" if sto else "")
                + ". "
                + (
                    # Story 8.51: steget kjoeres igjen av hentingen ved neste start.
                    f"{_hva_naa(grunn)}. Steget prøves igjen neste gang hentingen kjøres før midnatt, "
                    # L6: bare den ekte versjonen henter ved start.
                    "også når den ekte versjonen startes på nytt"
                    if grunn.startswith(LASTINGEN)
                    else f"{_hva_naa(grunn)}, og kjør samme kommando igjen før midnatt"
                )
                + (". Det gir 0 kall til EODHD." if basen_har_kursene else ".")
                # Story 10.6: til slutt, saa resten av linja er som foer.
                + (
                    (" Teksten om dagen venter også." if mangler else " Teksten om dagen venter.")
                    if dagens_grunnlag is not None
                    else ""
                )
            )
            return False
        feilet_for: str | None = None
        # Story 10.15 (G11 i kodegjennomgangen av v1): aksjene paa rad der
        # feilen gjaldt bare det ene svaret.
        paa_rad: list[str] = []
        grunnlagene = _grunnlagene(tilkobling, vurderinger, dato, lista, mangler, skriv)
        for aksje, vurdering in mangler:
            emne = Emne.aksje(aksje.symbol, dato)
            if skrivbar() != dato:
                raise IkkeInnevaerendeBoersdag(dato.isoformat())
            grunnlag = grunnlagene[aksje.symbol]
            if feilet_for is None:
                rad, slag = lag_ki_rad_med_slag(emne, grunnlag, regeltekst(vurdering), modell)
                if slag == TJENESTEN:
                    feilet_for = aksje.symbol
                elif slag == SVARET:
                    bare_svaret += 1
                    paa_rad.append(aksje.symbol)
                    if len(paa_rad) >= GRENSE_PAA_RAD:
                        feilet_for = f"{', '.join(paa_rad[:-1])} og {paa_rad[-1]}"
                        naadde_grensen = True
                else:
                    paa_rad.clear()
            else:
                rad = _rad_uten_kall(emne, vurdering, grunnlag, modell, feilet_for)
            if not logg.skriv(rad):
                sto += 1
                continue
            if rad.besto:
                besto += 1
            elif rad.modellen_feilet:
                feilet += 1
            else:
                stoppet += 1
                reserve = _skriv_reserve(logg, rad, skriv)
                reserve_besto += reserve is True
                reserve_besto_ikke += reserve is False
        if dagens_grunnlag is not None:
            emne = Emne.dagen(dato)
            if skrivbar() != dato:
                raise IkkeInnevaerendeBoersdag(dato.isoformat())
            if feilet_for is None:
                rad = lag_dagsrad(emne, dagens_grunnlag, modell)
            else:
                rad = dagsrad_uten_kall(emne, dagens_grunnlag, modell, feilet_for)
            if not logg.skriv(rad):
                om_dagen = "sto fra før"
            elif rad.besto:
                om_dagen = "besto kontrollen"
            elif rad.modellen_feilet:
                om_dagen = "modellen feilet"
            else:
                om_dagen = "ble stoppet av kontrollen"
                reserve = _skriv_reserve(logg, rad, skriv)
                if reserve is not None:
                    om_dagen += ", og reserveteksten " + ("besto" if reserve else "besto heller ikke")
    except IkkeInnevaerendeBoersdag:
        skriv(
            f"KI-teksten stoppet: det er blitt en ny børsdag siden kjøringen startet, og "
            f"radene for {dato.isoformat()} kan ikke skrives lenger (AD-7). {antall()}."
        )
        return True
    except AssertionError:
        # Nettsperren i testene (NettverkISTest) skal synes, ikke svelges.
        raise
    except Exception as feil:  # NFR-04: KI-laget stopper aldri hentingen.
        skriv(f"KI-teksten stoppet etter {besto + stoppet + feilet} rader: {type(feil).__name__}. {antall()}.")
        traceback.print_exc(file=sys.stderr)
        return True
    finally:
        tilkobling.close()
    # T3: modellen ga tekst, ogsaa en tekst kontrollen stoppet, saa merket
    # skrives. Feilet modellen for alle radene som ble skrevet, slettes det.
    # Ble ingen rader skrevet, staar merket som det var.
    if besto + stoppet or (om_dagen or "").startswith(("besto kontrollen", "ble stoppet av kontrollen")):
        merk_klar(merke, True, dato, skriv)
    elif feilet or om_dagen == "modellen feilet":
        merk_klar(merke, False, dato, skriv)
    skriv(
        f"KI-tekst for børsdagen {dato.isoformat()} ({modell.tjeneste}, {modell.modell}): "
        f"{besto} besto kontrollen, {stoppet} ble stoppet av kontrollen"
        # Story 4.4: bare naar en reservetekst ble lagret. Gjennomgangen (BL1):
        # bare delene som ikke er 0.
        + _om_reservene(reserve_besto, reserve_besto_ikke)
        + f", og modellen feilet for {feilet}."
        # Story 10.15 (G11 i kodegjennomgangen av v1): bare naar det har skjedd.
        + (
            f" For {bare_svaret} av dem gjaldt det bare det ene svaret: et tomt svar, et svar som ble "
            "kortet av, eller et avslag."
            if bare_svaret
            else ""
        )
        + (f" Etter {GRENSE_PAA_RAD} slike på rad ble modellen ikke kalt for resten." if naadde_grensen else "")
        + (f" {sto} rader sto fra før og er ikke laget på nytt." if sto else "")
        + (f" Teksten om dagen: {om_dagen}." if om_dagen else "")
    )
    return True
