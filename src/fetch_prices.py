"""Henter sluttkurser for OSE Signal sitt aksjeunivers fra EODHD.

Dette scriptet er det eneste stedet i prosjektet som bruker API-kvote.
Ett kall per aksje i lista og ett for hovedindeksen (story 2.8): 16 kall
med de 15, og opptil 19 med en full liste paa 18 (valg.TAK, story 2.28).
Gratisnivaaet gir 20 kall i doegnet, saa det er plass til EN kjoering per
doegn i GMT. Kjoer det bevisst - ikke i loekke, og
aldri fra websiden.

Hvert kall henter et helt aar. Det koster noeyaktig det samme som aa hente
fjorten dager - ett kall per symbol uansett intervallengde, maalt og foert i
malinger.md §2 - og MA50 trenger 51 boersdager foer signalet i det hele tatt
kan regnes. Aa hente kort ville derfor kostet like mye og gitt en tom
signalkolonne.

Resultatet skrives som et tidsstemplet oeyeblikksbilde som aldri skrives om
(FR-406, NFR-07), i formatet visningen leser gjennom lagring_fil.SnapshotLeser.

Story 2.1b: fila skrives foerst, i data/raa/ (AD-6), og deretter kursene til
basen i data/db/ose.db, med samme hentet. Feiler basen, staar fila, og den kan
leses inn senere uten kall: fetch_prices.py --les-inn <fil>. Innlesingen gaar
samme vei til basen, skriver bare kurs og kursserie (aldri vurdering, AD-7),
leser ingen noekkel og gjoer ingen kall. Story 2.23 (G5 i kodegjennomgangen
av v1): innlesingen skriver for lista i basen paa boersdagen fila gjelder,
saa en egen aksje som sto i lista den dagen, leses inn.

Tid (AD-20, story 2.1): klokka leses en gang, i UTC, naar kjoeringen starter.
Datoen i filnavnet og i intervallet er norsk kalenderdato for det oeyeblikket,
og hentet er det samme oeyeblikket i UTC med offset. Ingen kode her leser
maskinens lokale sone.

Story 2.5: etter kursene skriver hentingen dagens vurdering for alle femten i
samme kjoering (AD-17), regnet av seriene den selv lagret, lest tilbake fra
basen. Kan en aksje ikke vurderes, skrives en rad med grunnen (punkt 24).
Boersdagen raden gjelder, regnes en gang, fra samme oeyeblikk som filnavnet.

Story 2.3 (FR-401, FR-402): foer foerste kall sjekker kjoer() i fast
rekkefoelge klokka, tidskontrollen, basen, filvakten, noekkelen og kvoten.
Hver sjekk som sier nei, gir 0 kall og en utskrift som sier hvorfor. Paa en
boersdag foer TIDSGRENSE, kl. 22:00, hentes ingenting uten --uten-tidskontroll
(gruppens svar 19.10 kl. 22:19, fra 20.10; 19.10 var den kl. 21:00). Har basen
alt kursene for boersdagen for alle aksjene, hentes ingenting. Kvoten leses
med /api/user (gratis), den andre nettfunksjonen mot EODHD (AD-2).

Story 2.3c (avgjoerelsen 21.10 kl. 23:33): er basen tom paa en boersdag
foer TIDSGRENSE, er det foerste henting. Den henter forrige boersdag, med
kurser til og med den dagen, saa dagens rad aldri kommer med. Fila,
vurderingene og KI-tekstene gjelder den dagen, og en base som ikke er tom,
hentes som foer.

Story 2.3b: finnes fila for boersdagen, og basen mangler dagens kurs for noen
aksjer, gjoer samme kommando et nytt forsoek for dem, eldste foerst, med
kallene som er igjen av dagens og aldri bonuskvoten. Forsoeket lagres i
forsoek<n>-raa-<dato>.json, og fila for boersdagen skrives aldri om (AD-6).
Har basen alle kursene, men mangler rader i vurdering for dagen, skrives de
uten kall.

Story 10.2 (PR F): etter vurderingene lager hentingen KI-teksten for hver
aksje med en vurdering, med modellen OSE_KI_TJENESTE velger (ki_tekst.py).
Det skjer ogsaa naar basen alt har kursene, og etter et nytt forsoek, for
radene som mangler i KILogg. Steget gjoer ingen kall til EODHD, og en feil
der endrer ikke utgangskoden (NFR-04). Uten modell (OSE_KI_TJENESTE=av)
skjer ingenting.

Story 2.8 (FR-410): etter aksjene henter kjoer() hovedindeksen OSEBX.OL med
ett kall, med samme intervall. Raadataene staar i samme oeyeblikksbilde,
under noekkelen indeks, og indeksen lagres i tabellen indeks gjennom
SqliteIndekslager, aldri i kurs eller vurdering (AD-21). Feiler kallet,
lagres og vurderes aksjene som vanlig, og indeksen faar ingen ny sjanse
i samme kjoering (AD-15). Nye forsoek henter bare aksjene. Feilet bare
indeksen, gir kjoeringen kode 3 (KODE_BARE_INDEKSEN, beslutningen 17.10
kl. 11:58).

Story 2.22 (gruppens svar 24.11 kl. 14:29): tar en senere kjoering inn en
aksje brukeren har valgt, og har det nye forsoeket ikke kall til den, gir
kjoeringen kode 4 (KODE_BARE_TATT_INN) naar ingenting annet mangler. Det er
i orden, og kursene hentes ved neste henting. Kode 1 betyr fortsatt at noe
som skulle vaert hentet, mangler.

Story 2.4 (gruppens svar 10.11 kl. 15:30): har basen kursen for
boersdagen for alle aksjene, men hovedindeksen mangler dagen, henter en
ny kjoering samme kveld eller i helgen indeksen alene med ett kall
(hent_bare_indeksen), med kall som er igjen av dagens og aldri bonuskvoten.

Story 8.46 (gruppens svar 13.12 kl. 21:32): til slutt i hver henting, foer
signalet i ettertid, hentes lista over aksjene paa Oslo Boers med ett kall
naar tabellen boersliste er tom, med kall som er igjen av dagens og aldri
bonuskvoten. Svaret lagres uroert i data/db/boerslista/ og leses inn. En lagret
liste leses inn uten kall. Feiler noe der, gaar resten som foer.

Story 2.13: --maal-omsetning maaler omsetningen for de neste aksjene i lista
over Oslo Boers med kallene som er igjen av dagens, og aldri bonuskvoten.
Logikken staar i omsetning.py, og nettfunksjonene her gis inn til den.

Story 2.17 (gruppens svar 2026-11-14 kl. 05:41-05:49): til slutt i hver
henting, etter kveldens vurderinger og KI-tekster, regnes signalet i ettertid
for boersdagene med kurser i basen som mangler rad i vurdering, for aksjene i
lista (ettertid.py, regn_signalet_i_ettertid). Aldri inneveerende boersdag, og
en kveldsrad overskrives aldri. En feil der stopper aldri kvelden og endrer
ikke utgangskoden. Dagene fra --les-inn faar signalet i ettertid ved neste
henting. --regn-ettertid-paa-nytt og --slett-ettertid roerer bare radene i
ettertid, uten kall.

Story 2.24 (G6 i kodegjennomgangen av v1): et svar med faerre enn
MINST_BOERSDAGER boersdager, 175 (FR-406, AD-5), skrives ikke til basen naar
det har under halvparten av boersdagene basen har for aksjen i aaret svaret
skulle dekke, eller har under MINST_HANDELSDAGER, 51, naar basen har minst 51
i aaret (gruppens svar 30.11 kl. 20:34-20:40). Serien som er lagret, staar,
aksjen mangler dagens kurs som etter en annen feil, og raafila har svaret
slik det kom (AD-6). En aksje uten kurser fra foer lagres med det svaret gir.
Et svar under 175 som skrives og erstatter en lengre serie, nevnes i
utskriften. Regelen staar i skriv_til_basen og gjelder hentingen, nye forsoek
og --les-inn.
"""

import argparse
import json
import os
import sqlite3
import sys
from dataclasses import dataclass, field, replace
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Callable
from urllib.parse import quote, quote_plus

import requests
from dotenv import load_dotenv

# Modulen, ikke FOERSTE_AAR alene: aaret leses naar indeksen skrives, slik
# porten gjoer, saa en test som bytter ut boersdag.FOERSTE_AAR, gjelder ogsaa her.
import boersdag
import boerslista
import hentelaas
import kvotefil
import lagring_fil
import lagring_sqlite
import valg
from boersdag import (
    OSLO,
    UtenforKalenderen,
    er_boersdag,
    forrige_boersdag,
    innevaerende_boersdag,
    norsk_dato,
)
from eodhd import UgyldigSerie, hoey_og_lav_mot_slutt, serie_fra_eodhd
from ettertid import fyll_i_ettertid
from indeksdata import HOVEDINDEKS, Indeks, bare_boersdager
from ki_modell import Modell
from ki_tekst import lag_ki_tekster, modell_fra_miljoeet, modellmerket
from kursdata import AKSJEUNIVERS, Aksje, Kursrad
from lagring_fil import (
    KURSPREFIKS,
    PROSJEKTROT,
    SnapshotKilde,
    SnapshotLeser,
    _hentet_fra_tekst,
)
from lagring_sqlite import (
    ForrigeDag,
    SqliteEttertidslager,
    SqliteIndekslager,
    SqliteKurslager,
    SqliteVurderingslager,
    aapne_base,
    les_lista,
)
from migrering import MigrasjonsFeil, siste_versjon, versjon
from signalberegning import vurder
from vurderingsdata import Grunn

BASE_URL = "https://eodhd.com/api/eod"
KVOTE_URL = "https://eodhd.com/api/user"

# Story 2.3: paa en boersdag hentes ingenting foer dette klokkeslettet i Oslo,
# uten flagget --uten-tidskontroll. En kjoering som kommer for tidlig, bruker
# dagens kall uten aa faa dagens rad. Kl. 22:00 fra 20.10 (gruppens svar 19.10
# kl. 22:19): raden fra kl. 21 var ikke endelig for DNO, volumet var endret
# kl. 22 (malinger.md §37), og en vurdering kan ikke skrives om (AD-7).
# Vurderingen for DNO ble den samme, men det kunne den ikke vaert sikker paa.
# 19.10 var grensen kl. 21:00 (beslutningen 16.10 kl. 21:09, malinger.md
# §31); foer det kl. 22:00. Navnet har ikke klokkeslettet i seg, saa i
# koden er neste endring denne linja. Tekstene for brukeren (README-en og
# docs/hjelp.md) og klokkeslettene i demoen staar for seg, og testene sier
# fra naar de ikke foelger med (gjennomgangen 17.10, ECH5). Docstringene
# her sier kl. 22:00, og ingen test leser dem (gjennomgangen 20.10, BH6).
# Story 8.19: konstanten staar i boersdag.py, saa webserveren kan bruke den.
TIDSGRENSE = boersdag.TIDSGRENSE


def _grensen() -> str:
    """TIDSGRENSE slik utskriftene viser den: «22», eller «21.30» med
    minutter, som grensen_som_tekst paa sidene (8.57, C4)."""
    return f"{TIDSGRENSE.hour}" if not TIDSGRENSE.minute else f"{TIDSGRENSE:%H.%M}"


# Story 2.3b, svar 4 (10.10): et nytt forsoek starter ingen kall fra dette
# klokkeslettet i Oslo.
KL_23_50 = time(23, 50)

# Gratisnivaaet gir ett aars historikk. 364 dager holder seg innenfor med en
# dags margin - det var intervallet som faktisk svarte 2026-09-21, og det ga
# 249 handelsdager per symbol.
DAGER_TILBAKE = 364

# MA50 spiser 50 dager. Under dette kan ingen aksje faa et signal.
MINST_HANDELSDAGER = 51

# Story 2.24 (G6 i kodegjennomgangen av v1): FR-406 og AD-5 sier at hver
# henting dekker minst 175 boersdager per symbol. Et svar under dette
# erstatter ikke en serie i basen som har mer enn dobbelt saa mange boersdager
# i samme aar (_delvis_svar). Kravet stopper ikke en aksje uten kurser fra
# foer, eller en som er notert for kort tid siden: for dem er svaret alt som
# finnes. Halvparten, og ikke «faerre enn i basen»: en kort serie som mister
# en rad eller to hos kilden, skal ikke laase seg, og et svar som mangler
# litt, rettes av neste fulle svar. Gruppens svar 30.11 kl. 20:34-20:40: et
# svar under MINST_HANDELSDAGER erstatter heller ikke en serie som har minst
# saa mange i aaret, for da kunne signalet ikke regnes.
MINST_BOERSDAGER = 175

# Story 2.8, beslutningen 17.10 kl. 11:58: aksjene er i orden, men
# hovedindeksen feilet i kjoeringen (kallet, porten eller basen). Ikke 2,
# som argparse bruker for feil i argumentene. Kode 1 gaar foran, fordi en
# aksje som mangler, kan proeves igjen samme kveld; indeksen kan ikke det.
KODE_BARE_INDEKSEN = 3

# Story 2.22 (gruppens svar 24.11 kl. 14:29, spoersmaal 3 i 9.28): det eneste
# som mangler dagens kurs, er egne aksjer som er tatt inn i lista etter
# kveldens henting, og det nye forsoeket hadde ikke kall til dem. Det er i
# orden: kursene hentes ved neste henting. Kode 1 betyr fortsatt at noe som
# skulle vaert hentet, mangler, og gaar foran, som for KODE_BARE_INDEKSEN.
KODE_BARE_TATT_INN = 4
# Story 2.28 del 3 (gruppens melding 27.12 kl. 20:24): en annen henting kjører,
# og denne stopper før kvoten leses (hentelaas.py). 5 og 6 er --sjekk-noekkel.
KODE_EN_ANNEN_HENTER = hentelaas.KODE_EN_ANNEN_HENTER


@dataclass
class Resultat:
    """Hva en kjoering endte med. Kallene telles uansett om de lyktes."""

    serier: dict[str, list[dict]] = field(default_factory=dict)
    feil: dict[str, str] = field(default_factory=dict)
    kall_brukt: int = 0


def hent_api_nokkel() -> str:
    load_dotenv(PROSJEKTROT / ".env")
    nokkel = os.getenv("EODHD_API_KEY")
    if not nokkel:
        sys.exit("EODHD_API_KEY mangler. Legg den i .env i prosjektroten.")
    return nokkel


def naa() -> datetime:
    """Klokka, i UTC. Leses en gang per kjoering, av main (AD-20).

    Egen funksjon, saa testene kan bytte den ut, slik SqliteVurderingslager
    tar klokka inn.
    """
    return datetime.now(timezone.utc)


def bygg_intervall(i_dag: date) -> tuple[str, str]:
    """Fra- og til-dato for hentingen. Begge inklusive, jf. malinger.md §2.

    i_dag er norsk kalenderdato (AD-20), regnet av kjoer.
    """
    return (i_dag - timedelta(days=DAGER_TILBAKE)).isoformat(), i_dag.isoformat()


def hent_ett_symbol(ticker: str, api_nokkel: str, fra: str, til: str) -> list[dict]:
    """Ett API-kall. Eneste funksjonen i prosjektet som roerer nettet.

    Noekkelen gaar som api_token i adressen, og requests tar med hele
    adressen i teksten til sine feil. Enhver feil fra kallet og
    raise_for_status() blir derfor en ny feil med en tekst uten adressen
    (story 2.0): statuskode og aarsak for en HTTP-feil, bare typenavnet for
    resten. from None kutter kjeden, saa heller ikke en traceback viser den
    gamle teksten. Den nye HTTPError faar ingen response, fordi response.url
    ogsaa har noekkelen. svar.json() ligger utenfor: en feil der er om
    innholdet, ikke adressen, og andre lag i hent_universet fanger resten.
    """
    try:
        svar = requests.get(
            f"{BASE_URL}/{ticker}",
            params={
                "api_token": api_nokkel,
                "fmt": "json",
                "period": "d",
                "from": fra,
                "to": til,
            },
            timeout=60,
        )
        svar.raise_for_status()
    except requests.HTTPError as feil:
        r = feil.response
        tekst = f"HTTP {r.status_code} {r.reason or ''}".strip() if r is not None else "HTTPError"
        raise requests.HTTPError(tekst) from None
    except requests.RequestException as feil:
        raise type(feil)(type(feil).__name__) from None
    return svar.json()


def hent_kvote(api_nokkel: str, tidsfrist: float = 30) -> object:
    """/api/user - story 2.3. Den andre nettfunksjonen mot EODHD (AD-2).

    Kallet er gratis og trekker ikke fra kvoten (regel 15). Feilene vaskes
    som i hent_ett_symbol (story 2.0), fordi noekkelen staar i adressen.
    Svaret gis tilbake uten tolkning; tolk_kvote leser det. Sjekken av
    noekkelen foer den lagres (story 8.47, T2) har en kortere tidsfrist.
    """
    try:
        svar = requests.get(
            KVOTE_URL,
            params={"api_token": api_nokkel, "fmt": "json"},
            timeout=tidsfrist,
        )
        svar.raise_for_status()
    except requests.HTTPError as feil:
        r = feil.response
        tekst = f"HTTP {r.status_code} {r.reason or ''}".strip() if r is not None else "HTTPError"
        raise requests.HTTPError(tekst) from None
    except requests.RequestException as feil:
        raise type(feil)(type(feil).__name__) from None
    return svar.json()


# Story 8.46 (gruppens svar 13.12 kl. 21:32, funn 1, valg A): lista over
# aksjene paa Oslo Boers, med ett kall (malinger.md §40: 1 kall, 304 rader).
LISTE_URL = "https://eodhd.com/api/exchange-symbol-list/OL"


def hent_boerslista(api_nokkel: str) -> bytes:
    """exchange-symbol-list/OL - story 8.46. Den tredje nettfunksjonen mot
    EODHD (AD-2), og ett kall av kvoten. Feilene vaskes som i
    hent_ett_symbol (story 2.0), fordi noekkelen staar i adressen. Svaret
    gis tilbake som bytene i svaret, urørt, saa det lagres slik det kom
    (AD-6), som lista i §40."""
    try:
        svar = requests.get(LISTE_URL, params={"api_token": api_nokkel, "fmt": "json"}, timeout=60)
        svar.raise_for_status()
    except requests.HTTPError as feil:
        r = feil.response
        tekst = f"HTTP {r.status_code} {r.reason or ''}".strip() if r is not None else "HTTPError"
        raise requests.HTTPError(tekst) from None
    except requests.RequestException as feil:
        raise type(feil)(type(feil).__name__) from None
    return svar.content


# Story 8.47, T2 (gruppens svar 14.12, «Sjekk med /api/user»): vinduet
# sjekker noekkelen foer den lagres, med --sjekk-noekkel og noekkelen i
# EODHD_API_KEY i miljoeet, aldri paa kommandolinja. 401 og 403 avviser den.
# Alt annet (uten nett, tidsavbrudd, 429, 5xx, et svar som ikke kan leses)
# laaser ikke brukeren ute: noekkelen lagres som foer. 10 sekunder, saa
# vinduet ikke staar stille i et halvt minutt uten nett.
SJEKK_TIDSFRIST = 10
KODE_NOEKKEL_AVVIST = 5
KODE_NOEKKEL_USJEKKET = 6


def sjekk_noekkel(api_nokkel: str, les_kvote: Callable[[str], object], skriv: Callable[[str], None] = print) -> int:
    """0 naar EODHD godtar noekkelen, KODE_NOEKKEL_AVVIST ved 401 eller 403,
    ellers KODE_NOEKKEL_USJEKKET. Utskriften gaar til loggfila og nevner
    aldri noekkelen eller svaret, bare koden eller typen feil."""
    if not api_nokkel:
        skriv("Ingen nøkkel å sjekke: EODHD_API_KEY mangler i miljøet.")
        return KODE_NOEKKEL_USJEKKET
    try:
        les_kvote(api_nokkel)
    except requests.HTTPError as feil:
        # hent_kvote vasker teksten til «HTTP <kode> <grunn>» (story 2.0).
        if str(feil).startswith(("HTTP 401", "HTTP 403")):
            skriv(f"EODHD avviste nøkkelen ved /api/user ({feil}).")
            return KODE_NOEKKEL_AVVIST
        skriv(f"Nøkkelen kunne ikke sjekkes ved /api/user ({feil}). Den lagres uten sjekk.")
        return KODE_NOEKKEL_USJEKKET
    except (requests.RequestException, ValueError) as feil:
        skriv(f"Nøkkelen kunne ikke sjekkes ved /api/user ({type(feil).__name__}). Den lagres uten sjekk.")
        return KODE_NOEKKEL_USJEKKET
    skriv("EODHD godtok nøkkelen ved /api/user.")
    return 0


class UlesbarKvote(ValueError):
    """Svaret fra /api/user kan ikke leses. Teksten nevner bare feltnavn,
    aldri en verdi fra svaret."""


def les_kvotetall(svar: object, i_dag_gmt: date) -> tuple[int, int, int]:
    """(brukt i dag, dailyRateLimit, extraLimit) - story 2.3 og 2.3b, regel 15.

    Kvoten nullstilles ved midnatt GMT, men /api/user viser gaarsdagens tall
    til foerste kall etter det. Staar apiRequestsDate paa en tidligere dato
    enn i_dag_gmt, er det brukt 0 i dag. i_dag_gmt er dagens dato i GMT, ikke
    i Oslo (presisert 04.10). Bare de fire feltene leses; navn og e-post i
    svaret roeres ikke. Reiser UlesbarKvote hvis et felt mangler eller har
    feil form.
    """
    if not isinstance(svar, dict):
        raise UlesbarKvote("svaret er ikke et objekt")

    def heltall(navn: str) -> int:
        verdi = svar.get(navn)
        if isinstance(verdi, bool) or not isinstance(verdi, int):
            raise UlesbarKvote(f"{navn} mangler eller er ikke et heltall")
        return verdi

    brukt = heltall("apiRequests")
    grense = heltall("dailyRateLimit")
    bonus = heltall("extraLimit")
    for navn, verdi in (("apiRequests", brukt), ("dailyRateLimit", grense), ("extraLimit", bonus)):
        if verdi < 0:
            raise UlesbarKvote(f"{navn} er negativ")
    try:
        dato = date.fromisoformat(svar.get("apiRequestsDate"))
    except (TypeError, ValueError):
        raise UlesbarKvote("apiRequestsDate mangler eller kan ikke leses") from None
    if dato < i_dag_gmt:
        brukt = 0
    return brukt, grense, bonus


class Kvotefoelger:
    """Story 2.28 del 2 (B1, B2): lagrer kvoten i kvote.json ved siden av
    basen (kvotefil.py), saa siden kan vise den uten nettkall (AD-10).

    les og hent gis til hentingen i stedet for les_kvote og hent. Hver
    vellykkede lesing av /api/user lagres. ferdig leser den en gang til
    (gratis) naar det er gjort kall etter den siste lesingen. Kan den ikke
    leses da, lagres tallet fra foer pluss kallene. En feil i skrivingen gir
    en linje og endrer aldri hentingen eller koden den slutter med."""

    def __init__(
        self,
        base_sti: Path,
        les_kvote: Callable[[str], object],
        klokke: Callable[[], datetime],
        skriv: Callable[[str], None],
        hent: Callable | None = None,
    ):
        self._base_sti, self._les_kvote, self._klokke, self._skriv = base_sti, les_kvote, klokke, skriv
        self._hent = hent
        self._nokkel: str | None = None
        self._siste: kvotefil.Kvotelesing | None = None
        self._kall = 0
        self._meldt = False

    def les(self, nokkel: str) -> object:
        svar = self._les_kvote(nokkel)
        naa_ = self._klokke().astimezone(timezone.utc)
        try:
            brukt, grense, _ = les_kvotetall(svar, naa_.date())
        except UlesbarKvote:
            return svar
        # Story 8.57 (ECH4 i gjennomgangen av 2.28 del 2): klokka kan vaere lest
        # rett foer midnatt GMT, og svaret vaere fra doegnet etter.
        dato_gmt = max(naa_.date(), date.fromisoformat(svar["apiRequestsDate"]))
        self._nokkel, self._kall = nokkel, 0
        self._siste = kvotefil.Kvotelesing(naa_, dato_gmt, brukt, grense)
        self._lagre(self._siste)
        return svar

    def hent(self, *argumenter):
        self._kall += 1
        return self._hent(*argumenter)

    def ferdig(self, les_paa_nytt: bool = True) -> None:
        if self._siste is None or not self._kall:
            return
        if les_paa_nytt:
            try:
                self.les(self._nokkel)
            except Exception:  # noqa: BLE001 - tallet regnes under i stedet
                pass
        if self._kall:
            self._lagre(replace(self._siste, brukt=self._siste.brukt + self._kall))
            self._kall = 0

    def _lagre(self, lesing: kvotefil.Kvotelesing) -> None:
        try:
            kvotefil.lagre(self._base_sti, lesing)
        except OSError as feil:
            if not self._meldt:
                self._skriv(
                    f"{kvotefil.FILNAVN} kunne ikke skrives ({type(feil).__name__}), så siden viser ikke "
                    "kallene som er igjen. Hentingen går som før."
                )
                self._meldt = True


def tolk_kvote(svar: object, i_dag_gmt: date) -> tuple[int, int]:
    """(kall igjen av dagens, bonuskvoten extraLimit) - story 2.3, regel 15.

    Leser svaret med les_kvotetall. Reiser UlesbarKvote som den.
    """
    brukt, grense, bonus = les_kvotetall(svar, i_dag_gmt)
    return max(grense - brukt, 0), max(bonus, 0)


def kall_til_nye_forsoek(igjen: int, grense: int, antall: int) -> int:
    """Kall et nytt forsoek kan bruke - story 2.3b, NFR-01.

    Det minste av kallene som er igjen av dagens (igjen) og dailyRateLimit
    minus antallet hovedhentingen trenger. antall er aksjene i lista pluss
    indeksen naar den hentes (2.8), og gis av den som kaller. Med 15 aksjer,
    indeksen og 20 er det 4, med 18 aksjer og indeksen 1. Bonuskvoten er
    aldri med (beslutningen 08.10 kl. 08:06).
    """
    return max(0, min(igjen, grense - antall))


def vurder_kvote(igjen: int, bonus: int, antall: int) -> int | None:
    """Kall fra bonuskvoten hentingen trenger, eller None - story 2.3.

    antall er aksjene i lista som hentes, og kommer som parameter, ikke som
    et fast 15 (endringsforslaget 08.10, foeringen 30.09 under AD-21). Med
    lista i basen (2.11) gis bare et annet tall. 0 betyr at dagens kall
    holder. None betyr at heller ikke bonusen dekker det, og da hentes
    ingenting. Bonusen brukes bare til aa fullfoere kveldens henting
    (NFR-01, beslutningen 08.10 kl. 08:06). Story 2.28 (svar b, 20.12 kl.
    23:00): hentingen bruker ikke lenger bonusen, og _henting stopper med 0
    kall naar svaret ikke er 0. Svaret sier fortsatt hvor mange som maatte
    vaert tatt fra bonusen.
    """
    if igjen >= antall:
        return 0
    if igjen + bonus >= antall:
        return antall - igjen
    return None


def _uten_noekkel(tekst: str, api_nokkel: str) -> str:
    """Noekkelen byttet med *** - andre lag, for feil som ikke kom fra requests.

    Ogsaa slik den ser ut URL-kodet, fordi requests koder params."""
    if not api_nokkel:
        return tekst
    for form in {api_nokkel, quote(api_nokkel, safe=""), quote_plus(api_nokkel)}:
        tekst = tekst.replace(form, "***")
    return tekst


def hent_universet(
    api_nokkel: str,
    fra: str,
    til: str,
    hent: Callable[[str, str, str, str], list[dict]] = hent_ett_symbol,
    skriv: Callable[[str], None] = print,
    aksjer: tuple[Aksje, ...] = AKSJEUNIVERS,
) -> Resultat:
    """Ett kall per aksje i aksjer. Stopper aldri paa en enkelt feil.

    Hentingen er injisert saa testene kan kjoere hele loekka uten nett.

    Et symbol som feiler gir ingen ny sjanse - det ville kostet et kall til,
    og kvoten er for liten til aa brenne kall paa en feil vi ikke har
    forstaatt. De andre symbolene hentes likevel: en halv oversikt er bedre
    enn ingen, og NFR-03 sier at manglende data for en aksje ikke skal stoppe
    hovedflyten.
    """
    resultat = Resultat()

    for aksje in aksjer:
        try:
            rader = hent(aksje.ticker, api_nokkel, fra, til)
            resultat.kall_brukt += 1
        except Exception as feil:  # noqa: BLE001 - alt som feiler har kostet kallet
            resultat.kall_brukt += 1
            resultat.feil[aksje.symbol] = _uten_noekkel(f"{type(feil).__name__}: {feil}", api_nokkel)
            skriv(f"  {aksje.symbol}: FEIL {_uten_noekkel(str(feil), api_nokkel)}")
            continue

        # Story 2.0, valg A: et svar med feil form skal ikke stoppe hele
        # hentingen etter at kallene er brukt (AD-15, NFR-03). Formen sjekkes
        # foerst, saa et tomt objekt eller None ikke fores som «tomt svar».
        # Story 1.8: formen er det SnapshotLeser kan lese, avgjort av samme
        # funksjon. En serie leseren ville droppet, lagres ikke som hentet.
        try:
            serie = serie_fra_eodhd(rader)
        except UgyldigSerie:
            resultat.feil[aksje.symbol] = "svar med feil form"
            skriv(f"  {aksje.symbol}: svar med feil form")
            continue

        if not serie:
            resultat.feil[aksje.symbol] = "tomt svar"
            skriv(f"  {aksje.symbol}: ingen data")
            continue

        # Raadataene lagres uendret. Oversettelsen er bare kontrollen.
        resultat.serier[aksje.symbol] = rader
        merknad = "" if len(serie) >= MINST_HANDELSDAGER else "  ← for kort for MA50"
        skriv(
            f"  {aksje.symbol}: {len(serie)} dager, siste {serie[-1].dato.isoformat()}"
            f"{_uten_hoey_og_lav(rader)}{merknad}"
        )

    return resultat


def _uten_hoey_og_lav(rader: list) -> str:
    """Tillegget i linja for et symbol - story 2.19, gruppens svar 19.11
    kl. 18:47: hentingen sier hvor mange rader i svaret adapteren gir uten
    hoey og lav fordi de ikke passet med sluttkursen. Tomt naar det ikke
    gjaldt noen. Antallet gjelder svaret, som «N dager» i samme linje: en
    rad som ikke lagres (en dag utenfor boersdagene for indeksen, eller et
    symbol basen avviser), er med (gjennomgangen av 2.19, ECH1). Antallet er
    regnet av oss, ikke en verdi fra kilden (regel 16)."""
    antall = hoey_og_lav_mot_slutt(rader)
    if not antall:
        return ""
    return f", {antall} {'rad' if antall == 1 else 'rader'} uten høy og lav (passet ikke med sluttkursen)"


def hent_indeksen(
    api_nokkel: str,
    fra: str,
    til: str,
    hent: Callable[[str, str, str, str], list[dict]] = hent_ett_symbol,
    skriv: Callable[[str], None] = print,
    indeks: Indeks = HOVEDINDEKS,
) -> Resultat:
    """Ett kall for indeksen - story 2.8, FR-410.

    Samme henter, samme intervall og samme kontroll av formen som aksjene.
    Resultatet har indeksens symbol i serier eller i feil. En feil stopper
    ingenting og gir ingen ny sjanse (AD-15).
    """
    resultat = Resultat()
    navn = f"{indeks.symbol} ({indeks.navn.lower()})"
    try:
        rader = hent(indeks.ticker, api_nokkel, fra, til)
        resultat.kall_brukt += 1
    except Exception as feil:  # noqa: BLE001 - alt som feiler har kostet kallet
        resultat.kall_brukt += 1
        resultat.feil[indeks.symbol] = _uten_noekkel(f"{type(feil).__name__}: {feil}", api_nokkel)
        skriv(f"  {navn}: FEIL {_uten_noekkel(str(feil), api_nokkel)}")
        return resultat
    try:
        serie = serie_fra_eodhd(rader)
    except UgyldigSerie:
        resultat.feil[indeks.symbol] = "svar med feil form"
        skriv(f"  {navn}: svar med feil form")
        return resultat
    if not serie:
        resultat.feil[indeks.symbol] = "tomt svar"
        skriv(f"  {navn}: ingen data")
        return resultat
    resultat.serier[indeks.symbol] = rader
    skriv(f"  {navn}: {len(serie)} dager, siste {serie[-1].dato.isoformat()}{_uten_hoey_og_lav(rader)}")
    return resultat


def lag_oyeblikksbilde(resultat: Resultat, fra: str, til: str, naa: str, indeks: Resultat | None = None) -> dict:
    """Formatet visningen leser gjennom lagring_fil.SnapshotLeser. Skrives
    aldri om etterpaa.

    Story 2.8: indeksen staar under noekkelen indeks, med serier og feil i
    samme form, aldri blant aksjene. Et nytt forsoek henter ikke indeksen, og
    fila har da ingen indeks.
    """
    bilde = {
        "hentet": naa,
        "from": fra,
        "to": til,
        "kilde": "EODHD /api/eod",
        "serier": resultat.serier,
        "feil": resultat.feil,
    }
    if indeks is not None:
        bilde["indeks"] = {"serier": indeks.serier, "feil": indeks.feil}
    return bilde


def filnavn(i_dag: date) -> str:
    """Datoen staar i navnet, saa oeyeblikksbilder aldri overskriver hverandre.

    i_dag er norsk kalenderdato (AD-20), regnet av kjoer.

    Prefikset kommer fra lagring_fil og skrives ikke av her. nyeste_snapshot lar
    nettopp dette prefikset vinne ved lik dato, saa de to maa ikke kunne gli
    fra hverandre.
    """
    return f"{KURSPREFIKS}-raa-{i_dag.isoformat()}.json"


FORSOEKSPREFIKS = "forsoek"


def forsoeksfil(katalog: Path, dato: date) -> Path:
    """Fila for et nytt forsoek - story 2.3b, svar 1 (10.10).

    forsoek<n>-raa-<dato>.json med foerste n fra 2 som ikke finnes. Fila
    skrives med modus "x" av den som kaller, og kursfila for dagen roeres
    aldri (AD-6). Prefikset begynner ikke med KURSPREFIKS, saa
    nyeste_snapshot lar kursfila vinne ved lik dato.
    """
    n = 2
    while (katalog / f"{FORSOEKSPREFIKS}{n}-raa-{dato.isoformat()}.json").exists():
        n += 1
    return katalog / f"{FORSOEKSPREFIKS}{n}-raa-{dato.isoformat()}.json"


# Story 2.3b: det samme kommandoen sier hver gang en aksje mangler dagens kurs.
IGJEN_SENERE = (
    "Kjør samme kommando igjen senere i kveld, så prøves aksjene som mangler, "
    "med kallene som er igjen av dagens (story 2.3b)."
)


def _kvelden(behov: int, igjen: int, naa_: datetime) -> str:
    """Story 2.3c: kveldens henting etter en henting paa dagtid, slik
    kvotesjekken gjoer det (gjennomgangen, BH1, ECH2, VG2, VG3). Story 2.28
    (svar 5a og b): hentingen bruker aldri bonuskvoten, og neste henting
    etter at kvoten er nullstilt, henter dagen som forrige boersdag. Del 2
    (AK12): med kallene som er igjen, og klokkeslettet i norsk tid."""
    foerst = f"Nå er det {igjen} kall igjen av dagens, og kveldens henting trenger {behov}. "
    if igjen >= behov:
        return foerst + f"Den kan gjøres etter kl. {_grensen()}."
    return foerst + (
        "Derfor bruker den 0 kall, fordi hentingen aldri bruker bonuskvoten (story 2.28). "
        f"Dagens børsdag hentes ved neste henting etter {kvotefil.nye_kall_fra(naa_)}, når kvoten er "
        "nullstilt ved midnatt GMT, "
        f"med vurdering og KI-tekst når den hentingen skjer før kl. {_grensen()} neste børsdag. "
        "Ellers regnes signalet for den i ettertid (story 2.17)."
    )


def _igjen_etter(foerste_henting: bool, kvelden: str, tom: bool = True) -> str:
    """Det kommandoen sier naar en aksje mangler kursen for boersdagen.
    Story 2.3c: etter foerste henting er basen ikke tom lenger, saa en ny
    kjoering paa dagtid gir 0 kall, og aksjen faar ikke kursen for den dagen.
    Story 2.28: det samme etter en henting av forrige boersdag i en base som
    ikke var tom (tom=False), fordi dagen da har rader."""
    if not foerste_henting:
        return IGJEN_SENERE
    if tom:
        grunn = "Basen er ikke tom lenger"
        story = "story 2.3c"
    else:
        grunn = "Forrige børsdag har rader nå"
        story = "story 2.28"
    return (
        f"{grunn}, så en ny henting før kl. {_grensen()} gir 0 kall, og "
        f"aksjene som mangler, får ikke kursen for den dagen ({story}). {kvelden}"
    )


# Feil som betyr at basen ikke kunne aapnes eller skrives. En ValueError fra
# erstatt_serie gjelder bare ett symbol og fanges for seg.
BASEFEIL = (sqlite3.Error, OSError, MigrasjonsFeil, RuntimeError)


def _i_aaret(lagret: list[Kursrad], hentet: datetime) -> tuple[int, date]:
    """Boersdagene basen har for aksjen i aaret et svar skulle dekke, og
    foerste dag i aaret - story 2.24 (G6 i kodegjennomgangen av v1).

    Aaret begynner DAGER_TILBAKE dager foer norsk dato for hentet, som i
    bygg_intervall. Rader i basen som er eldre, telles ikke: de er ikke med i
    et fullt svar heller.
    """
    fra = norsk_dato(hentet) - timedelta(days=DAGER_TILBAKE)
    return sum(1 for rad in lagret if rad.dato >= fra), fra


def _delvis_svar(antall: int, i_aaret: int) -> str | None:
    """Hvorfor et svar med antall boersdager ikke erstatter en serie med
    i_aaret boersdager i samme aar, eller None naar det skrives - story 2.24
    (G6 i kodegjennomgangen av v1).

    Delvis er et svar med faerre enn MINST_BOERSDAGER boersdager som enten
    har under halvparten av boersdagene basen har i aaret, eller, etter
    gruppens svar 30.11 kl. 20:34-20:40 (BH1 i gjennomgangen), har under
    MINST_HANDELSDAGER, som signalet trenger, naar basen har minst saa mange.
    Uten kurser i aaret fra foer er ingenting delvis, saa en ny aksje lagres
    med det svaret gir. Teksten har bare antall (regel 16).
    """
    if antall >= MINST_BOERSDAGER:
        return None
    if 2 * antall < i_aaret:
        return "Et svar med under halvparten av børsdagene som er lagret, erstatter dem ikke"
    if antall < MINST_HANDELSDAGER <= i_aaret:
        return (
            f"Et svar med under {MINST_HANDELSDAGER} børsdager, som signalet trenger, "
            "erstatter ikke en serie som har dem"
        )
    return None


def skriv_til_basen(
    base_sti: Path,
    serier: dict[str, list[Kursrad]],
    hentet: datetime,
    fil: Path,
    skriv: Callable[[str], None] = print,
    lista: tuple[Aksje, ...] = AKSJEUNIVERS,
) -> set[str] | None:
    """Kursene fra ett oeyeblikksbilde til basen - story 2.1b.

    Den ene veien til basen, for hentingen og for innlesingen. Hvert symbol i
    serier faar erstatt_serie med samme hentet som fila. Et symbol som ikke
    er med i serier (feilet i hentingen), roeres ikke (AD-15). Bare kurs og
    kursserie skrives, aldri vurdering (AD-7).

    Per symbol sammenlignes hentet med sist_hentet i basen (svar A, 29.09):
    er fila eldre, hoppes symbolet over med en melding som nevner fila,
    symbolet og begge tidene. Lik tid godtas, saa samme fil kan leses inn to
    ganger. Et symbol som avvises (ValueError, fra porten eller basen),
    nevnes, og de andre skrives. Feiler basen etter at noen serier er
    skrevet, sier meldingen hvor mange.

    Story 2.24 (G6 i kodegjennomgangen av v1): et delvis svar (_delvis_svar)
    erstatter ikke serien som er lagret. Symbolet nevnes med antallene, uten
    kurser (regel 16), og er ikke blant de skrevne. Dagens rad skrives ikke
    alene: serien skjoetes aldri paa (AD-5). Et svar under MINST_BOERSDAGER
    som skrives og erstatter en lengre serie i aaret, nevnes ogsaa (gruppens
    svar 30.11 kl. 20:34-20:40).

    Returnerer symbolene som ble skrevet (story 2.5). Alt ble skrevet naar
    alle symbolene i serier er med. Et symbol som ble hoppet over eller
    avvist, er ikke med. None hvis basen ikke kunne aapnes eller skrives; da
    staar fila, og meldingen sier hvordan den leses inn.
    """
    try:
        tilkobling = aapne_base(base_sti)
    except BASEFEIL as feil:
        _basen_feilet(feil, base_sti, fil, 0, skriv)
        return None

    skrevne: set[str] = set()
    try:
        lager = SqliteKurslager(tilkobling, lista)
        for symbol, rader in serier.items():
            forrige = lager.sist_hentet(symbol)
            if forrige is not None and hentet < forrige:
                skriv(
                    f"  {symbol}: hoppet over. {fil.name} er hentet "
                    f"{hentet.isoformat()}, og basen har en serie hentet "
                    f"{forrige.isoformat()}. En eldre fil skriver ikke over en "
                    "nyere serie."
                )
                continue
            # Story 2.24 (G6 i kodegjennomgangen av v1). Serien i basen leses
            # bare naar den finnes og svaret er under kravet, saa en vanlig
            # kveld og en aksje uten kurser fra foer gir ingen ekstra lesing.
            i_aaret, fra = 0, None
            if forrige is not None and len(rader) < MINST_BOERSDAGER:
                i_aaret, fra = _i_aaret(lager.serie(symbol), hentet)
            delvis = _delvis_svar(len(rader), i_aaret)
            if delvis is not None:
                skriv(
                    f"  {symbol}: ikke skrevet. Svaret har {len(rader)} børsdager, under "
                    f"kravet på {MINST_BOERSDAGER} (FR-406), og basen har {i_aaret} fra og "
                    f"med {fra.isoformat()}. {delvis}, så serien i basen står som den var "
                    "(story 2.24)."
                )
                continue
            try:
                lager.erstatt_serie(symbol, rader, hentet)
            except ValueError as feil:
                skriv(f"  {symbol}: avvist og ikke skrevet: {feil}")
                continue
            skrevne.add(symbol)
            # Gruppens svar 30.11 kl. 20:34-20:40 (ECH1 i gjennomgangen): et
            # svar under kravet som erstatter en lengre serie, nevnes. Bare
            # antall og datoen aaret begynner (regel 16).
            if len(rader) < i_aaret:
                skriv(
                    f"  {symbol}: skrevet. Svaret har {len(rader)} børsdager, under kravet på "
                    f"{MINST_BOERSDAGER} (FR-406), og erstatter {i_aaret} i basen fra og med "
                    f"{fra.isoformat()} (story 2.24)."
                )
    except BASEFEIL as feil:
        _basen_feilet(feil, base_sti, fil, len(skrevne), skriv)
        return None
    finally:
        tilkobling.close()

    skriv(f"Skrev {len(skrevne)} serier til basen {base_sti.name}.")
    return skrevne


def skriv_indeksen_til_basen(
    base_sti: Path,
    rader: list[Kursrad],
    hentet: datetime,
    fil: Path,
    skriv: Callable[[str], None] = print,
    indeks: Indeks = HOVEDINDEKS,
) -> bool:
    """Indeksens serie til tabellen indeks - story 2.8, AD-5, AD-21.

    Gjennom SqliteIndekslager, aldri kurs eller vurdering. Porten tar bort
    dagene som ikke er boersdager, eller ligger foer FOERSTE_AAR, og utskriften
    sier hvor mange som ble lagret og tatt bort (BH2 i 2.8a), regnet med samme
    funksjon. En eldre fil skriver ikke over en nyere serie, som for aksjene.
    Returnerer False hvis indeksen feilet: serien ble avvist, eller basen
    feilet. En eldre fil som hoppes over, er ingen feil og gir True, som en
    serie som ble lagret. En feil her stopper ikke aksjene (AD-15).
    """
    lagret = len(bare_boersdager(rader))
    foerste = boersdag.FOERSTE_AAR
    try:
        tilkobling = aapne_base(base_sti)
    except BASEFEIL as feil:
        skriv(f"{indeks.navn} {indeks.symbol}: basen kunne ikke åpnes ({type(feil).__name__}). Ikke lagret.")
        return False
    try:
        lager = SqliteIndekslager(tilkobling, (indeks,))
        forrige = lager.sist_hentet(indeks.symbol)
        if forrige is not None and hentet < forrige:
            skriv(
                f"{indeks.navn} {indeks.symbol}: hoppet over. {fil.name} er hentet "
                f"{hentet.isoformat()}, og basen har en serie hentet "
                f"{forrige.isoformat()}. En eldre fil skriver ikke over en nyere serie."
            )
            return True
        lager.erstatt_serie(indeks.symbol, rader, hentet)
    except ValueError as feil:
        skriv(f"{indeks.navn} {indeks.symbol}: avvist og ikke lagret: {feil}")
        return False
    except BASEFEIL as feil:
        skriv(f"{indeks.navn} {indeks.symbol}: basen kunne ikke skrives ({type(feil).__name__}). Ikke lagret.")
        return False
    finally:
        tilkobling.close()
    # Forprøven 24.10 (funn 5, U4): linja sier hvorfor dagene før 2026 ikke
    # lagres. Gjennomgangen av 3.5d (BH11): de er ikke «ikke børsdager».
    skriv(
        f"{indeks.navn} {indeks.symbol}: lagret {lagret} dager og tok bort "
        f"{len(rader) - lagret}, som er dager før {foerste} eller dager børsen var "
        f"stengt. Børskalenderen i appen begynner i {foerste}, så dager før lagres ikke."
    )
    return True


def _basen_feilet(feil: BaseException, base_sti: Path, fil: Path, skrevet: int, skriv) -> None:
    alt = f"{skrevet} serier var alt skrevet; --les-inn skriver dem på nytt.\n" if skrevet else ""
    skriv(
        f"Basen {base_sti} kunne ikke skrives: {type(feil).__name__}: {feil}\n"
        f"{alt}"
        f"Fila {fil} står. Les den inn uten kall med:\n"
        f"  uv run python src/fetch_prices.py --les-inn {fil}"
    )


def _kan_skrives_til(dato: date) -> str:
    # Story 9.15 (D2): fra 2.17 faar en dag uten kveldsrad signalet i ettertid
    # i siste steg av en henting (regn_signalet_i_ettertid i finally i kjoer).
    return (
        f"Kveldsraden for {dato.isoformat()} kan bare skrives så lenge datoen er inneværende børsdag (AD-7). "
        "Når datoen ikke lenger er inneværende børsdag, regner siste steg i en henting signalet for den "
        "i ettertid, uten KI-tekst, for aksjene i lista som har nok kurser i basen til og med dagen (story 2.17)."
    )


def _stoppet_ved_midnatt(dato: date, skrevet: int, skriv, aarsak: str = "") -> None:
    skriv(
        f"Kjøringen gikk over midnatt i Oslo. Vurderingene for {dato.isoformat()} "
        f"er stoppet etter {skrevet} rader, og resten får ingen kveldsrad i denne kjøringen."
        f"{' ' + aarsak if aarsak else ''} Kursene og fila står. "
        f"{_kan_skrives_til(dato)}"
    )


def skriv_vurderinger(
    base_sti: Path,
    dato: date,
    dag: date,
    skrevne: set[str],
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None] = print,
    lista: tuple[Aksje, ...] = AKSJEUNIVERS,
    bare: set[str] | None = None,
    foerste_henting: bool = False,
    forrige_dag: ForrigeDag | None = None,
) -> bool:
    """Dagens rad for hver aksje i lista - story 2.5, FR-408, AD-17.

    dato er boersdagen raden gjelder, regnet en gang av kjoer. dag er
    kalenderdagen kjoeringen startet, og er ulik dato bare naar boersen er
    stengt. Seriene leses tilbake fra basen etter at alle er skrevet, saa
    vurderingen er regnet av det basen har fra denne kjoeringen. Bare
    symbolene i skrevne vurderes; de andre faar SYMBOL_FEILET (AD-15). En
    kjoering som fullfoerer, gir aldri en aksje uten rad. Stopper den ved
    midnatt eller fordi basen feiler, mangler resten, og meldingen sier det.

    En dag boersen er stengt, staar en rad som finnes for dato fra foer
    (svar 1, 02.10). En grunn skriver aldri over en vurdering (punkt 24).
    Lageret avgjoer det, og raden nevnes som en som sto fra foer.

    Klokka gaar til lageret, som avviser en dato som ikke lenger er
    inneveerende boersdag. Skjer det midt i universet, stopper skrivingen og
    sier fra. Returnerer True hvis hver aksje fikk eller hadde en rad.
    Utskriften har ingen kurser og ingen maalinger (regel 16).

    Story 2.3b: med bare skrives rader bare for de aksjene. Et nytt forsoek
    gir aksjene det fikk skrevet, og en aksje som feilet igjen, faar ingen ny
    rad, saa grunnen den har, staar. Returnerer True naar hver aksje i bare
    fikk eller hadde en rad.

    Story 2.3c: med foerste_henting er dato forrige boersdag, og lageret
    godtar den bare naar vurdering ikke hadde en eneste rad for den dagen i
    bildet (_foerste_dag_godtas i lagring_sqlite, AD-7). Fra 2.28 gjelder det
    ogsaa en base som ikke er tom.

    Story 2.28: forrige_dag er bildet fra starten av kjoeringen
    (les_bildet_av_forrige_dag), som lageret godtar dagen etter (gruppens
    svar 22.12 kl. 11:55, valg a).
    """
    try:
        tilkobling = aapne_base(base_sti)
    except BASEFEIL as feil:
        skriv(
            f"Basen {base_sti} kunne ikke åpnes for vurderingene: "
            f"{type(feil).__name__}: {feil}. Ingen vurdering er skrevet for "
            f"{dato.isoformat()}. {_kan_skrives_til(dato)}"
        )
        return False

    skrevet = 0
    grunner: dict[str, Grunn] = {}
    sto_fra_foer: list[str] = []
    try:
        kurslager = SqliteKurslager(tilkobling, lista)
        lager = SqliteVurderingslager(
            tilkobling, klokke, lista, foerste_dag=(forrige_dag or dato) if foerste_henting else None
        )
        for aksje in lista:
            symbol = aksje.symbol
            if bare is not None and symbol not in bare:
                continue
            if dag != dato and lager.les(symbol, dato) is not None:
                sto_fra_foer.append(symbol)
                continue
            if symbol in skrevne:
                innhold = vurder(kurslager.serie(symbol), dato)
            else:
                innhold = Grunn.SYMBOL_FEILET
            try:
                ny = lager.skriv(symbol, dato, innhold)
            except ValueError as feil:
                _stoppet_ved_midnatt(dato, skrevet, skriv, f"Lageret sa: {feil}")
                return False
            if not ny:
                sto_fra_foer.append(symbol)
                continue
            skrevet += 1
            if isinstance(innhold, Grunn):
                grunner[symbol] = innhold
    except BASEFEIL as feil:
        skriv(
            f"Basen {base_sti} feilet etter {skrevet} vurderinger: "
            f"{type(feil).__name__}: {feil}. {_kan_skrives_til(dato)}"
        )
        return False
    finally:
        tilkobling.close()

    if foerste_henting:
        # Story 2.28, BL3: ogsaa uten kall, naar kursene alt var i basen.
        stengt = f" (forrige børsdag, før kl. {_grensen()} {dag.isoformat()})"
    else:
        stengt = "" if dag == dato else f" (børsen er stengt {dag.isoformat()})"
    skriv(
        f"Skrev {skrevet} rader i vurdering for børsdagen {dato.isoformat()}"
        f"{stengt}: {skrevet - len(grunner)} vurderinger og "
        f"{len(grunner)} med grunn."
    )
    if grunner:
        skriv("  Med grunn: " + ", ".join(f"{symbol} ({grunn.value})" for symbol, grunn in grunner.items()))
    if sto_fra_foer:
        skriv(f"  Raden for {dato.isoformat()} sto fra før og er ikke skrevet over: " + ", ".join(sto_fra_foer))
    return True


def _aapne_for_sjekken(base_sti: Path) -> sqlite3.Connection:
    """Basen for sjekkene foer kallene - story 2.8, beslutningen 16.10 kl. 22:16.

    Uten migrering, skrivebeskyttet (mode=ro) og med PRAGMA query_only, saa
    ingenting skrives. Adapterne godtar da en base en versjon bak
    (godta_en_versjon_bak), slik den ekte basen staar naar en ny migrasjon er
    flettet, og foer hentingen har skrevet. Kalleren lukker tilkoblingen.
    """
    tilkobling = aapne_base(base_sti, kjoer_migrasjoner=False, skrivebeskyttet=True)
    try:
        tilkobling.execute("PRAGMA query_only = ON")
    except BaseException:
        tilkobling.close()
        raise
    return tilkobling


def les_boerslista(
    base_sti: Path,
    fil: Path | None,
    skriv: Callable[[str], None] = print,
    klokke: Callable[[], datetime] | None = None,
) -> None:
    """Story 2.12: lista over Oslo Børs inn i basen, uten kall. Basen
    migreres (AD-16). En demobase skrives ikke (FR-411). Story 8.46: fila er
    den nyeste under data/ (boerslista.listefil), og None når ingen er lagret.
    Story 2.29 (S6): utskriften sier ogsaa hvilke aksjer i lista som ikke
    lenger staar paa den (meld_endringene), med dagen fra klokke (naa). Linja
    med antallet og «0 kall brukt» kommer sist, som foer (story 2.12)."""
    nekt_demobase(base_sti, skriv)
    if fil is None:
        skriv(
            "Lista over aksjene på Oslo Børs er ikke lagret ennå. Hentingen henter den med 1 kall "
            "når den mangler. 0 kall brukt."
        )
        sys.exit(1)
    if not Path(fil).is_file():
        skriv(f"Fila {fil} finnes ikke. Den er ikke i repoet (regel 10). 0 kall brukt.")
        sys.exit(1)
    base_sti.parent.mkdir(parents=True, exist_ok=True)
    foer = _boerskodene(base_sti)
    tilkobling = aapne_base(base_sti)
    try:
        antall = valg.les_boerslista(tilkobling, fil)
    finally:
        tilkobling.close()
    meld_endringene(base_sti, foer, norsk_dato((klokke or naa)()), skriv)
    skriv(f"Lista over Oslo Børs har {antall} aksjer i basen nå. 0 kall brukt.")


def _aksjene_i(innhold: bytes) -> dict[str, str]:
    """Story 8.46: aksjene («Common Stock») i en liste, eller ingen naar den
    ikke kan leses. Samme regel som valg.les_boerslista."""
    try:
        return valg.boersaksjene(json.loads(innhold))
    except (ValueError, TypeError):
        return {}


def _les_lista_inn(base_sti: Path, fil: Path, skriv: Callable[[str], None]) -> bool:
    """Story 8.46: en lagret liste inn i basen med valg.les_boerslista. Basen
    migreres (AD-16). En feil stopper ikke hentingen. Story 2.29: gir True
    naar lista er lest inn."""
    try:
        tilkobling = aapne_base(base_sti)
        try:
            antall = valg.les_boerslista(tilkobling, fil)
        finally:
            tilkobling.close()
    except (*BASEFEIL, ValueError) as feil:
        skriv(
            f"Lista over Oslo Børs i {fil.name} kunne ikke leses inn i basen ({type(feil).__name__}). "
            "Neste henting leser den inn uten kall."
        )
        return False
    skriv(f"Lista over Oslo Børs har {antall} aksjer i basen nå.")
    return True


def hent_boerslista_om_den_mangler(
    base_sti: Path,
    mapper: tuple[Path, ...],
    api_nokkel: str | Callable[[], str],
    hent_liste: Callable[[str], bytes],
    les_kvote: Callable[[str], object],
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None] = print,
) -> None:
    """Story 8.46 (gruppens svar 13.12 kl. 21:32, funn 1, valg A): lista over
    aksjene paa Oslo Boers inn i basen naar tabellen boersliste er tom.

    kjoer kaller den til slutt i hver henting, ogsaa naar hentingen stopper
    med en kode. Webserveren henter aldri (AD-10). Har tabellen rader, eller
    finnes ikke basen, skjer ingenting og ingenting skrives ut. Finnes en
    lagret liste med aksjer (boerslista.listefil), leses den inn uten kall.
    Ellers ett kall med hent_liste, med kvotereglene fra hent_bare_indeksen:
    bare kall som er igjen av dagens i GMT, aldri bonuskvoten (NFR-01), og
    kan kvoten ikke leses, blir det 0 kall. Svaret lagres urørt i den foerste
    mappa, som symbolliste-OL-<dato i Oslo>.json, med modus x, saa en fil
    aldri skrives over (AD-6), og leses inn. Et svar uten en eneste «Common
    Stock» lagres ikke. Ingen feil her stopper hentingen eller endrer koden
    den gir (AK4). Gjennomgangen av 8.46, T1: mappa lages og fila aapnes foer
    /api/user og kallet, saa en mappe som ikke kan skrives, gir 0 kall.
    """
    if not base_sti.exists():
        return
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return
    try:
        tom = valg.boerslista_er_tom(tilkobling)
        # Gjennomgangen av 8.46, T12 (ECH3): som signalet i ettertid
        # (bare_migrert, gjennomgangen BH1) migrerer lista aldri basen fra
        # finally i kjoer. Staar basen ikke paa siste versjon, for eksempel
        # naar tidskontrollen sa nei foer hentingen roerte basen, venter
        # lista til hentingen eller webserveren har migrert den.
        migrert = versjon(tilkobling) == siste_versjon(lagring_sqlite.MIGRASJONSKATALOG)
    except BASEFEIL:
        return
    finally:
        tilkobling.close()
    if not tom or not migrert:
        return
    fil = boerslista.listefil(mapper)
    mappe = mapper[0]
    ny = mappe / f"{boerslista.PREFIKS}{norsk_dato(klokke()).isoformat()}.json"
    if fil is not None:
        try:
            innhold = fil.read_bytes()
        except OSError:
            innhold = b""
        if _aksjene_i(innhold):
            skriv(f"Lista over Oslo Børs leses inn fra {fil.name}. 0 kall brukt.")
            _les_lista_inn(base_sti, fil, skriv)
            return
        # Gjennomgangen av 8.46, T8 (BL4): finnes dagens fil, hentes lista
        # ikke, saa utskriften sier bare det (under).
        if not ny.exists():
            skriv(f"Lista over Oslo Børs i {fil.name} har ingen aksjer eller kan ikke leses, så den hentes på nytt.")
    if ny.exists():
        skriv(
            f"{ny.name} finnes alt i {mappe.name}/ og skrives ikke over (AD-6). Lista over Oslo Børs hentes ikke. 0 kall brukt."
        )
        return
    _hent_til_ny_fil(base_sti, ny, api_nokkel, hent_liste, les_kvote, klokke, skriv)


def _hent_til_ny_fil(
    base_sti: Path,
    ny: Path,
    api_nokkel: str | Callable[[], str],
    hent_liste: Callable[[str], bytes],
    les_kvote: Callable[[str], object],
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None],
    minst: int = 1,
    foer: int = 0,
) -> bool:
    """Story 8.46: lista hentes med ett kall til fila ny, som ikke finnes,
    og leses inn. Story 2.29: skilt ut fra hent_boerslista_om_den_mangler,
    saa kommandoen --hent-boerslista og den ukentlige hentingen bruker den
    samme. minst er hvor mange kall som maa vaere igjen av dagens
    (_hent_lista_med_kvoten). foer er antallet aksjer i tabellen foer:
    har den nye lista under halvparten av dem, lagres den, men leses ikke
    inn (_for_kort, gruppens svar 19.12 kl. 20:45). Gir True naar lista er
    lagret og lest inn."""
    mappe = ny.parent
    if callable(api_nokkel):
        try:
            api_nokkel = api_nokkel()
        except SystemExit:
            skriv("Lista over Oslo Børs hentes ikke uten nøkkel. Legg EODHD_API_KEY i .env. 0 kall brukt.")
            return False
    # Gjennomgangen av 8.46, T1 (ECH1, BL1, ECH5): mappa lages og fila aapnes
    # med x foer /api/user og kallet. En mappe som ikke kan skrives (i Docker
    # er rotfilsystemet skrivebeskyttet), gir da 0 kall, og to hentinger
    # samtidig gir ett: den andre faar FileExistsError foer kallet. Blir
    # ingenting lagret, slettes fila, og mappa hvis den ble laget her.
    laget_mappa = not mappe.exists()
    try:
        mappe.mkdir(parents=True, exist_ok=True)
        ut = open(ny, "xb")
    except OSError as feil:
        if isinstance(feil, FileExistsError) and ny.exists():
            # En annen henting har aapnet fila etter sjekken over (ECH5).
            skriv(
                f"{ny.name} finnes alt i {mappe.name}/ og skrives ikke over (AD-6). Lista over Oslo Børs hentes ikke. 0 kall brukt."
            )
        else:
            skriv(
                f"Lista over Oslo Børs kan ikke lagres i {mappe.name}/ ({type(feil).__name__}), så den hentes "
                "ikke. 0 kall brukt."
            )
            _rydd_etter_lista(None, mappe if laget_mappa else None)
        return False
    lagret = False
    foelger = Kvotefoelger(base_sti, les_kvote, klokke, skriv, hent_liste)
    # Sann til kallet har svart: ved Ctrl+C og ved enhver annen feil i kallet.
    avbrutt = True
    try:
        with ut:
            innhold = _hent_lista_med_kvoten(api_nokkel, foelger.hent, foelger.les, klokke, skriv, minst)
            avbrutt = False
            if innhold is None:
                return False
            ut.write(innhold)
        lagret = True
    except OSError as feil:
        skriv(
            f"Lista over Oslo Børs kunne ikke lagres i {mappe.name}/ ({type(feil).__name__}). "
            "1 kall brukt, og ingenting er lagret."
        )
        return False
    finally:
        if not lagret:
            _rydd_etter_lista(ny, mappe if laget_mappa else None)
        foelger.ferdig(les_paa_nytt=not avbrutt)
    # Gjennomgangen av 8.46, T9 (BL7): antallet i svaret staar i linja, saa et
    # avkortet svar synes i loggen ogsaa naar innlesingen feiler.
    antall = len(_aksjene_i(innhold))
    skriv(f"Lista over Oslo Børs er hentet med 1 kall og lagret i {mappe.name}/{ny.name}, med {antall} aksjer.")
    if _for_kort(antall, foer, skriv):
        return False
    return _les_lista_inn(base_sti, ny, skriv)


def _for_kort(antall: int, foer: int, skriv: Callable[[str], None]) -> bool:
    """Story 2.29 (gruppens svar 19.12 kl. 20:45, BH1/ECH1 i gjennomgangen):
    en ny liste med under halvparten saa mange aksjer som tabellen har, er
    trolig avkortet og leses ikke inn. Fila er lagret (AD-6), og den gamle
    lista blir staaende. Utskriften sier fra med begge antallene."""
    if antall * 2 >= foer:
        return False
    skriv(
        f"Den nye lista over Oslo Børs har bare {antall} {'aksje' if antall == 1 else 'aksjer'}, under "
        f"halvparten av de {foer} i basen, så den leses ikke inn, og den gamle lista står. Fila er lagret. "
        "Er den riktig, leses den inn med --les-boerslista."
    )
    return True


def _rydd_etter_lista(fil: Path | None, mappe: Path | None) -> None:
    """Gjennomgangen av 8.46, T1: fila som ble aapnet foer kallet, og mappa
    hvis hentingen laget den, slettes naar ingenting ble lagret, saa neste
    henting proever igjen. En mappe med andre filer blir staaende. En feil
    her stopper ikke hentingen."""
    for sti, slett in ((fil, Path.unlink), (mappe, Path.rmdir)):
        if sti is None:
            continue
        try:
            slett(sti)
        except OSError:
            pass


def _hent_lista_med_kvoten(
    api_nokkel: str,
    hent_liste: Callable[[str], bytes],
    les_kvote: Callable[[str], object],
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None],
    minst: int = 1,
) -> bytes | None:
    """Story 8.46: kvoten fra /api/user, og ett kall bare naar det er kall
    igjen av dagens i GMT, aldri bonuskvoten (NFR-01). Gir bytene i et svar
    med minst én «Common Stock», ellers None. Gjennomgangen av 8.46, T1:
    skilt ut fra hent_boerslista_om_den_mangler, som aapner fila foer.

    Story 2.29 (gruppens svar 19.12 kl. 20:00): minst er hvor mange kall som
    maa vaere igjen av dagens. Kommandoen gir KALL_FOER_LISTA_PAA_EN_BOERSDAG
    paa en boersdag, saa kursene alltid har kallene de trenger."""
    try:
        brukt, grense, _ = les_kvotetall(les_kvote(api_nokkel), klokke().astimezone(timezone.utc).date())
    except requests.HTTPError as feil:
        if str(feil).startswith(("HTTP 401", "HTTP 403")):
            skriv(f"EODHD avviste nøkkelen ved /api/user ({feil}). Lista over Oslo Børs hentes ikke. 0 kall brukt.")
        else:
            skriv(
                f"Kvoten kunne ikke leses fra /api/user ({feil}). Lista over Oslo Børs hentes bare med "
                "kall som er igjen av dagens, aldri bonuskvoten, så det blir ingen kall. 0 kall brukt."
            )
        return None
    except (requests.RequestException, ValueError) as feil:
        skriv(
            f"Kvoten kunne ikke leses fra /api/user ({type(feil).__name__}). Lista over Oslo Børs hentes bare "
            "med kall som er igjen av dagens, aldri bonuskvoten, så det blir ingen kall. 0 kall brukt."
        )
        return None
    igjen = max(grense - brukt, 0)
    if igjen < 1:
        skriv(
            "Kvoten: 0 kall igjen av dagens. Lista over Oslo Børs hentes aldri med bonuskvoten (NFR-01). 0 kall brukt."
        )
        return None
    if igjen < minst:
        skriv(
            f"Kvoten: {igjen} kall igjen av dagens. I dag er det børsdag, og da hentes lista over Oslo Børs "
            f"bare med minst {minst} kall igjen, så kursene har kallene de trenger. Kjør den en dag "
            "børsen er stengt. 0 kall brukt."
        )
        return None
    skriv(f"Kvoten: {igjen} kall igjen av dagens. Bonuskvoten brukes ikke. Henter lista over Oslo Børs med ett kall.")
    try:
        innhold = hent_liste(api_nokkel)
    except Exception as feil:  # noqa: BLE001 - alt som feiler har kostet kallet
        skriv(
            f"Lista over Oslo Børs kunne ikke hentes ({_uten_noekkel(str(feil), api_nokkel)}). "
            "1 kall brukt, og ingenting er lagret. Neste henting prøver igjen."
        )
        return None
    if isinstance(innhold, str):
        innhold = innhold.encode("utf-8")
    if not _aksjene_i(innhold):
        skriv(
            "Svaret fra EODHD har ingen aksjer med typen «Common Stock», så lista over Oslo Børs er ikke "
            "lagret. 1 kall brukt. Neste henting prøver igjen."
        )
        return None
    return innhold


# Story 2.29 (gruppens svar 19.12 kl. 19:40 og 20:00): lista hentes paa nytt
# en dag boersen er stengt, naar den nyeste i data/db/boerslista/ er eldre enn
# LISTA_ER_GAMMEL dager. Kommandoen --hent-boerslista henter paa en boersdag
# bare med minst KALL_FOER_LISTA_PAA_EN_BOERSDAG kall igjen av dagens.
LISTA_ER_GAMMEL = 6
KALL_FOER_LISTA_PAA_EN_BOERSDAG = 20
# Gruppens svar 19.12 kl. 20:45 (ECH4): dagen for det siste forsøket med den
# ukentlige hentingen, i den foerste mappa. Navnet passer ikke med
# symbolliste-OL-*.json, saa boerslista.listefil ser det aldri.
FORSOEKET = "siste-ukentlige-forsoek.txt"


def _boerskodene(base_sti: Path) -> set[str]:
    """Story 2.29: kodene i tabellen boersliste, uten migrering. Tomt naar
    basen ikke finnes eller ikke kan leses."""
    if not base_sti.exists():
        return set()
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return set()
    try:
        return {kode for (kode,) in tilkobling.execute("SELECT kode FROM boersliste")}
    except BASEFEIL:
        return set()
    finally:
        tilkobling.close()


def meld_endringene(base_sti: Path, foer: set[str], dag: date, skriv: Callable[[str], None] = print) -> None:
    """Story 2.29: etter en ny liste over Oslo Boers sier utskriften hvilke
    aksjer i lista i basen (lista_fra_basen for inneverende boersdag) som
    ikke lenger staar paa den, med navnet, og at en aksje som har byttet
    ticker, maa byttes ut for haand. Hadde tabellen rader foer (foer), nevnes
    ogsaa de nye uten en fast bransje, som ikke kan foelges (S7). Bare
    lesing. En feil stopper ingenting: gjennomgangen, BH4, en feil her kommer
    etter at lista er lest inn, og skal ikke gi en traceback eller kode 1."""
    try:
        _meld_endringene(base_sti, foer, dag, skriv)
    except Exception as feil:  # noqa: BLE001 - utskriften stopper aldri noe (BH4)
        skriv(f"Endringene i lista over Oslo Børs kunne ikke sjekkes ({type(feil).__name__}). Lista er lest inn.")


def _meld_endringene(base_sti: Path, foer: set[str], dag: date, skriv: Callable[[str], None]) -> None:
    import ferdige_lister

    try:
        lista = lista_fra_basen(base_sti, innevaerende_boersdag(dag))
        naa = _boerskodene(base_sti)
    except (UtenforKalenderen, *BASEFEIL):
        return
    if not naa:
        return
    mangler = [aksje for aksje in lista if aksje.symbol not in naa]
    for aksje in mangler:
        skriv(f"{aksje.symbol} ({aksje.navn}) står ikke lenger på lista over Oslo Børs.")
    if mangler:
        skriv(
            "En aksje som har byttet ticker, må byttes ut for hånd: bytt den ut i Min liste, eller fjern den "
            "under «Dine egne aksjer», og følg den nye tickeren i «Følg en aksje» når den har en bransje i "
            "appen. Se hjelpen."
        )
    if foer:
        nye = sorted(
            kode for kode in naa - foer if kode not in ferdige_lister.UTE and ferdige_lister.fast_bransje(kode) is None
        )
        if nye:
            skriv(
                "Nye på lista over Oslo Børs uten bransje i appen, så de kan ikke følges før bransjen er lagt "
                f"inn i appen: {', '.join(nye)}."
            )


def hent_boerslista_hver_uke(
    base_sti: Path,
    mapper: tuple[Path, ...],
    api_nokkel: str | Callable[[], str],
    hent_liste: Callable[[str], bytes],
    les_kvote: Callable[[str], object],
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None] = print,
) -> None:
    """Story 2.29, del b: lista over Oslo Boers hentes paa nytt med ett kall
    en dag boersen er stengt (helg eller helligdag), naar den nyeste lagrede
    i den foerste mappa (data/db/boerslista/) er eldre enn LISTA_ER_GAMMEL
    dager, og det er minst ett kall igjen av dagens. Finnes ingen lagret
    liste der, for eksempel naar lista i basen kom fra data/proever/, regnes
    den som eldre (gruppens svar 19.12 kl. 20:00, b). Aldri paa en boersdag.

    kjoer kaller den til slutt i hentingen, etter hent_boerslista_om_den_mangler,
    bare naar kurshentingen er ferdig og ikke avbrutt (svaret kl. 20:00, a).
    En aksje som mangler kursen, stopper ikke lista. Er tabellen boersliste
    tom, gjoer hent_boerslista_om_den_mangler jobben, og ingenting skjer her.
    Staar basen ikke paa siste versjon, venter lista, som i
    hent_boerslista_om_den_mangler, til hentingen eller webserveren har
    migrert den (gjennomgangen, ECH3). Fila aapnes med x, saa en fil aldri
    skrives over (AD-6).

    Gruppens svar 19.12 kl. 20:45: hoeyst ett forsoek per dag i Oslo, ogsaa
    naar kallet feiler (ECH4). Merket FORSOEKET i den foerste mappa faar
    dagen foer kvoten leses; kan det ikke skrives, blir det 0 kall. En ny
    liste med under halvparten saa mange aksjer som tabellen, leses ikke inn
    (_for_kort). En lagret liste med en dato etter i dag regnes som gammel
    (ECH5)."""
    dag = norsk_dato(klokke())
    try:
        if er_boersdag(dag):
            return
    except UtenforKalenderen:
        return
    if not base_sti.exists():
        return
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return
    try:
        tom = valg.boerslista_er_tom(tilkobling)
        migrert = versjon(tilkobling) == siste_versjon(lagring_sqlite.MIGRASJONSKATALOG)
    except BASEFEIL:
        return
    finally:
        tilkobling.close()
    if tom or not migrert:
        return
    mappe = mapper[0]
    fil = boerslista.listefil((mappe,))
    if fil is not None:
        fra = boerslista.boerslista_dato(fil)
        alder = (dag - fra).days
        if 0 <= alder <= LISTA_ER_GAMMEL:
            return
        if alder < 0:
            skriv(
                f"Lista over Oslo Børs i {mappe.name}/ har datoen {fra.strftime('%d.%m.%Y')}, etter i dag. "
                "Sjekk klokka på maskinen. Lista hentes på nytt."
            )
        else:
            skriv(
                f"Lista over Oslo Børs i {mappe.name}/ er fra {fra.strftime('%d.%m.%Y')}, {alder} dager gammel, "
                "så den hentes på nytt."
            )
    else:
        skriv(f"Ingen liste over Oslo Børs er lagret i {mappe.name}/, så den hentes på nytt.")
    merke = mappe / FORSOEKET
    try:
        forsoekt = merke.read_text(encoding="utf-8").strip() == dag.isoformat()
    except OSError:
        forsoekt = False
    if forsoekt:
        skriv("Lista over Oslo Børs er alt forsøkt hentet i dag, så den prøves igjen i morgen. 0 kall brukt.")
        return
    ny = mappe / f"{boerslista.PREFIKS}{dag.isoformat()}.json"
    if ny.exists():
        skriv(
            f"{ny.name} finnes alt i {mappe.name}/ og skrives ikke over (AD-6). Lista over Oslo Børs hentes ikke. 0 kall brukt."
        )
        return
    try:
        mappe.mkdir(parents=True, exist_ok=True)
        merke.write_text(dag.isoformat(), encoding="utf-8")
    except OSError as feil:
        skriv(
            f"Forsøket kan ikke merkes i {mappe.name}/ ({type(feil).__name__}), så lista over Oslo Børs "
            "hentes ikke. 0 kall brukt."
        )
        return
    foer = _boerskodene(base_sti)
    if _hent_til_ny_fil(base_sti, ny, api_nokkel, hent_liste, les_kvote, klokke, skriv, foer=len(foer)):
        meld_endringene(base_sti, foer, dag, skriv)


@hentelaas.alene(foer=lambda argumentene: _foer_laasen(argumentene))
def hent_boerslista_kommando(
    base_sti: Path,
    mapper: tuple[Path, ...],
    api_nokkel: str | Callable[[], str],
    hent_liste: Callable[[str], bytes],
    les_kvote: Callable[[str], object],
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None] = print,
) -> int:
    """Story 2.29, del a: --hent-boerslista. Lista over Oslo Boers hentes med
    ett kall, lagres urørt i den foerste mappa som
    symbolliste-OL-<dato i Oslo>.json og leses inn, som i
    hent_boerslista_om_den_mangler. Bare kall som er igjen av dagens, aldri
    bonuskvoten. En dag boersen er stengt, holder ett kall, og kursene kreves
    ikke. Paa en boersdag maa minst KALL_FOER_LISTA_PAA_EN_BOERSDAG kall vaere
    igjen, saa kursene har kallene de trenger (gruppens svar 19.12 kl. 20:00).
    Finnes dagens fil, leses den inn uten kall (AD-6). En demobase skrives
    ikke. Kode 0 naar lista er lest inn, 7 naar en annen henting har laasen
    (hentelaas.py, story 2.28 del 3), ellers 1. Gruppens svar 19.12 kl.
    20:45: en ny liste, ogsaa dagens fil, med under halvparten saa mange
    aksjer som tabellen, leses ikke inn (_for_kort), og kommandoen gir 1."""
    nekt_demobase(base_sti, skriv)
    dag = norsk_dato(klokke())
    try:
        boersdagen = er_boersdag(dag)
    except UtenforKalenderen as feil:
        skriv(f"{feil}. Sjekk klokka på maskinen. 0 kall brukt.")
        return 1
    foer = _boerskodene(base_sti)
    mappe = mapper[0]
    ny = mappe / f"{boerslista.PREFIKS}{dag.isoformat()}.json"
    base_sti.parent.mkdir(parents=True, exist_ok=True)
    if ny.exists():
        try:
            innhold = ny.read_bytes()
        except OSError:
            innhold = b""
        if not _aksjene_i(innhold):
            skriv(
                f"{ny.name} finnes alt i {mappe.name}/, uten aksjer, og skrives ikke over (AD-6). "
                "Lista over Oslo Børs hentes ikke. 0 kall brukt."
            )
            return 1
        skriv(f"{ny.name} finnes alt i {mappe.name}/ og skrives ikke over (AD-6). 0 kall brukt.")
        if _for_kort(len(_aksjene_i(innhold)), len(foer), skriv):
            return 1
        lest = _les_lista_inn(base_sti, ny, skriv)
    else:
        minst = KALL_FOER_LISTA_PAA_EN_BOERSDAG if boersdagen else 1
        lest = _hent_til_ny_fil(base_sti, ny, api_nokkel, hent_liste, les_kvote, klokke, skriv, minst, len(foer))
    if not lest:
        return 1
    meld_endringene(base_sti, foer, dag, skriv)
    return 0


def ta_i_bruk_oenskene(base_sti: Path, dato: date) -> list[str]:
    """Story 2.12: ønskene fra siden for børsdagen, og en egen aksje som ikke
    har fått kurser, tatt ut igjen (valg.py). Basen aapnes for skriving bare
    naar den er paa siste versjon og har et ønske som venter, eller en egen
    aksje uten kurser; ellers skrives ingenting her, og sjekkene foer foerste
    kall leser den som foer. En feil stopper ikke hentingen.

    Story 2.27 (gruppens svar 06.12 kl. 19:10): basen åpnes for skriving også
    når en egen aksje i lista har en annen bransje enn den faste, så
    ta_i_bruk retter den uten at et ønske venter. Avvikene telles
    skrivebeskyttet, med samme regel som rettingen
    (valg.egne_med_annen_bransje)."""
    if not base_sti.exists():
        return []
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
        try:
            tabeller = {r[0] for r in tilkobling.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
            if "oenske" not in tabeller:
                return []
            venter = tilkobling.execute(
                "SELECT count(*) FROM oenske WHERE tatt_i_bruk IS NULL AND avvist IS NULL"
            ).fetchone()[0]
            uten = tilkobling.execute(
                "SELECT count(*) FROM aksje WHERE inn IS NOT NULL AND inn < ? AND ut IS NULL "
                "AND NOT EXISTS (SELECT 1 FROM kurs WHERE kurs.symbol = aksje.symbol)",
                (dato.isoformat(),),
            ).fetchone()[0]
            avvik = len(valg.egne_med_annen_bransje(tilkobling))
        finally:
            tilkobling.close()
        if not venter and not uten and not avvik:
            return []
        tilkobling = aapne_base(base_sti)
        try:
            return valg.uten_rader(tilkobling, dato) + valg.ta_i_bruk(tilkobling, dato)
        finally:
            tilkobling.close()
    except (*BASEFEIL, ValueError) as feil:
        return [f"Ønskene fra siden kunne ikke tas i bruk ({type(feil).__name__}). De venter til neste henting."]


def lista_fra_basen(base_sti: Path, dato: date) -> tuple[Aksje, ...]:
    """Aksjene i lista paa dato, fra aksje i basen - story 2.11.

    Basen aapnes som i sjekkene foer foerste kall (_aapne_for_sjekken): uten
    migrering og skrivebeskyttet. En base en versjon bak, foer 0009, har ikke
    inn og ut, og da er lista alle aksjene i aksje, som foer 2.11. Finnes
    basen ikke, er lista AKSJEUNIVERS, som 0003 legger inn i en ny base.

    Gjennomgangen (BH3, ECH3, VG3): en tom liste er tom, og ikke de 15. Kan
    basen ikke leses, er lista AKSJEUNIVERS, som foer 2.11: da henter
    hentingen og skriver fila foerst (AD-6), og basen kan heller ikke
    skrives, saa ingen vurdering lagres for en aksje som er tatt ut
    (TestBasenAvgjoer og TestHentingenSkriverBasen)."""
    if not base_sti.exists():
        return AKSJEUNIVERS
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return AKSJEUNIVERS
    try:
        kolonner = {rad[1] for rad in tilkobling.execute("PRAGMA table_info(aksje)")}
        if "ut" in kolonner:
            lista = les_lista(tilkobling, dato, godta_en_versjon_bak=True)
        else:
            lista = tuple(
                Aksje(*rad)
                for rad in tilkobling.execute("SELECT symbol, ticker, navn, sektor FROM aksje ORDER BY rowid")
            )
    except BASEFEIL:
        return AKSJEUNIVERS
    finally:
        tilkobling.close()
    return lista


def manglende_i_basen(base_sti: Path, dato: date, lista: tuple[Aksje, ...] = AKSJEUNIVERS) -> list[str]:
    """Aksjene i lista som ikke har en kurs for dato i basen - story 2.3.

    Finnes ikke basen, mangler alle. Basen aapnes med _aapne_for_sjekken, saa
    ingenting skrives, og en base en versjon bak leses (story 2.8). En base
    som ikke kan aapnes eller leses, gir en feil fra BASEFEIL; kjoer henter
    da likevel.
    """
    if not base_sti.exists():
        return [aksje.symbol for aksje in lista]
    tilkobling = _aapne_for_sjekken(base_sti)
    try:
        lager = SqliteKurslager(tilkobling, lista, godta_en_versjon_bak=True)
        return [aksje.symbol for aksje in lista if not any(rad.dato == dato for rad in lager.serie(aksje.symbol))]
    finally:
        tilkobling.close()


def indeksen_mangler(base_sti: Path, dato: date, indeks: Indeks = HOVEDINDEKS) -> bool:
    """Om basen mangler raden for dato i indeks - story 2.4, gruppens svar
    10.11 kl. 15:30.

    Basen aapnes med _aapne_for_sjekken, saa ingenting skrives. Finnes ikke
    basen, eller kan den ikke aapnes eller leses (ogsaa en base uten tabellen
    indeks), er svaret False, og kjoeringen gjoer som foer: ingen kall.
    """
    if not base_sti.exists():
        return False
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return False
    try:
        rad = tilkobling.execute(
            "SELECT 1 FROM indeks WHERE symbol = ? AND dato = ?", (indeks.symbol, dato.isoformat())
        ).fetchone()
    except sqlite3.Error:
        return False
    finally:
        tilkobling.close()
    return rad is None


def base_er_tom(base_sti: Path) -> bool:
    """Om basen er tom - story 2.3c: fila finnes ikke, eller kurs og
    vurdering har ingen rader. Basen aapnes med _aapne_for_sjekken, saa
    ingenting skrives. Kan den ikke aapnes eller leses, er den ikke tom,
    saa tidskontrollen sier nei som foer."""
    if not base_sti.exists():
        return True
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return False
    try:
        return all(
            tilkobling.execute(f"SELECT 1 FROM {tabell} LIMIT 1").fetchone() is None for tabell in ("kurs", "vurdering")
        )
    except sqlite3.Error:
        return False
    finally:
        tilkobling.close()


def les_bildet_av_forrige_dag(base_sti: Path, dato: date) -> ForrigeDag | None:
    """Bildet av forrige boersdag i starten av kjoeringen, foer noe skrives -
    story 2.28 (gruppens svar 22.12 kl. 11:55, valg a). Basen aapnes med
    _aapne_for_sjekken, saa ingenting skrives. Finnes basen ikke, er alle
    tabellene tomme. Kan den ikke aapnes eller leses, er svaret None, og
    tidskontrollen sier nei som foer."""
    if not base_sti.exists():
        return ForrigeDag(dato, frozenset(lagring_sqlite.UNNTAKSTABELLENE))
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
    except BASEFEIL:
        return None
    try:
        return lagring_sqlite.bilde_av_forrige_dag(tilkobling, dato)
    except sqlite3.Error:
        return None
    finally:
        tilkobling.close()


def manglende_vurderinger(base_sti: Path, dato: date, lista: tuple[Aksje, ...] = AKSJEUNIVERS) -> list[str]:
    """Aksjene i lista uten rad i vurdering for dato - story 2.3b, svar 6.

    Basen aapnes med _aapne_for_sjekken, saa ingenting skrives, og en base en
    versjon bak leses (story 2.8). En base som ikke kan aapnes eller leses,
    gir en feil fra BASEFEIL.
    """
    tilkobling = _aapne_for_sjekken(base_sti)
    try:
        lager = SqliteVurderingslager(tilkobling, naa, lista, godta_en_versjon_bak=True)
        return [aksje.symbol for aksje in lista if lager.les(aksje.symbol, dato) is None]
    finally:
        tilkobling.close()


def nekt_demobase(base_sti: Path, skriv: Callable[[str], None] = print) -> None:
    """Stopper med kode 1 hvis base_sti er en demobase (story 3.4, FR-411).

    Hentekommandoen og --les-inn skriver aldri til en demobase (AD-7). En
    base som ikke finnes eller ikke kan leses, er ikke en demobase
    (lagring_sqlite.er_demobase).
    """
    if lagring_sqlite.er_demobase(base_sti):
        skriv(
            f"{Path(base_sti).name} er en demobase med oppdiktede tall. Hentingen "
            "skriver aldri til en demobase (FR-411). 0 kall brukt."
        )
        sys.exit(1)


def _foer_laasen(argumentene: dict) -> None:
    """Story 2.28 del 3 (C3): det som kommer foer alt annet i kjoer og
    hent_boerslista_kommando, kommer ogsaa foer laasen, saa det aldri lager en
    laasfil: vernet mot demobasen, og ValueError for et oeyeblikk uten sone."""
    nekt_demobase(argumentene["base_sti"], argumentene["skriv"])
    if "oeyeblikk" in argumentene:
        norsk_dato(argumentene["oeyeblikk"])


def regn_signalet_i_ettertid(
    base_sti: Path,
    klokke: Callable[[], datetime],
    skriv: Callable[[str], None] = print,
    *,
    paa_nytt: bool = False,
    bare_migrert: bool = False,
) -> int | None:
    """Signalet i ettertid for aksjene i lista - story 2.17, ettertid.py.

    Lista er aksjene i lista i basen paa inneveerende boersdag, regnet fra
    klokka. Gir antallet rader som ble skrevet, eller None naar noe feilet.
    En feil stopper aldri kvelden: den fanges her, og utskriften har bare
    typen, ingen kurser og ingen maalinger (regel 16). En base som ikke
    finnes, lages ikke. Med paa_nytt regnes radene i ettertid for aksjene i
    lista paa nytt med kursene som staar, og byttes ut i en transaksjon per
    aksje; kveldsradene, radene for en aksje som er tatt ut (gjennomgangen,
    BH2) og en rad som ikke kan regnes paa nytt (ECH1), roeres ikke.

    Gjennomgangen (BH1): med bare_migrert, som hentingen gir, migrerer steget
    aldri basen selv. Staar basen ikke paa siste versjon, for eksempel naar
    tidskontrollen sa nei foer hentingen roerte basen, venter steget til
    hentingen eller webserveren har migrert den.
    """
    if not Path(base_sti).is_file():
        return None
    try:
        if bare_migrert:
            sjekk = _aapne_for_sjekken(base_sti)
            try:
                migrert = versjon(sjekk) == siste_versjon(lagring_sqlite.MIGRASJONSKATALOG)
            finally:
                sjekk.close()
            if not migrert:
                return None
        tilkobling = aapne_base(base_sti)
        try:
            dagens = innevaerende_boersdag(norsk_dato(klokke()))
            lista = les_lista(tilkobling, dagens)
            lager = SqliteEttertidslager(tilkobling, klokke, lista)
            fylt = fyll_i_ettertid(SqliteKurslager(tilkobling, lista), lager, lista, dagens, paa_nytt=paa_nytt)
        finally:
            tilkobling.close()
    except Exception as feil:
        skriv(
            f"Signalet i ettertid kunne ikke regnes ({type(feil).__name__}). Kvelden er ikke stoppet, "
            "og radene fra kvelden står (story 2.17)."
        )
        return None
    if fylt.feilet:
        # Gjennomgangen (ECH2): symbolene og typen, ingen kurser (regel 16).
        skriv(
            "Signalet i ettertid kunne ikke regnes for "
            + ", ".join(f"{symbol} ({slag})" for symbol, slag in fylt.feilet)
            + ". De andre aksjene er regnet, og kvelden er ikke stoppet (story 2.17)."
        )
    if paa_nytt:
        skriv(
            f"Regnet {fylt.antall} rader i ettertid på nytt med kursene som står. Kveldsradene er ikke rørt, "
            "og en rad som ikke kan regnes med kursene som står, er beholdt (story 2.17)."
        )
    elif fylt.antall:
        skriv(
            f"Signalet er regnet i ettertid for {fylt.antall} børsdager uten rad i vurdering, for "
            f"{len(fylt.dager)} aksjer, med kursene til og med hver dag. Dagene er merket «i ettertid» "
            "(story 2.17)."
        )
    return fylt.antall


@hentelaas.alene(foer=lambda argumentene: _foer_laasen(argumentene))
def kjoer(
    data_katalog: Path,
    base_sti: Path,
    oeyeblikk: datetime,
    api_nokkel: str | Callable[[], str],
    hent: Callable[[str, str, str, str], list[dict]] = hent_ett_symbol,
    skriv: Callable[[str], None] = print,
    klokke: Callable[[], datetime] | None = None,
    *,
    uten_tidskontroll: bool = False,
    les_kvote: Callable[[str], object],
    lista: tuple[Aksje, ...] | None = None,
    modell: Modell | None = None,
    hent_liste: Callable[[str], bytes] | None = None,
    listemapper: tuple[Path, ...] | None = None,
) -> Path | None:
    """En henting (_henting), og til slutt signalet i ettertid - story 2.17.

    Signalet i ettertid regnes etter alt annet i hentingen, ogsaa naar den
    stopper med en kode, og aldri for en demobase (nekt_demobase stopper
    foer). Det endrer verken returverdien eller utgangskoden. Et oeyeblikk
    uten sone gir ValueError fra _henting, og da regnes ingenting.

    Story 8.46: foer signalet i ettertid hentes lista over Oslo Boers naar
    tabellen boersliste er tom (hent_boerslista_om_den_mangler), med
    hent_liste og mappene i listemapper, som main gir. Uten dem skjer det
    ikke, saa en test som ikke gir dem, aldri gaar mot nettet (AD-8). Ingen
    feil der endrer returverdien eller utgangskoden (AK4). Gjennomgangen av
    8.46, T4 (BL5): stoppes hentingen med Ctrl+C (KeyboardInterrupt), hentes
    ikke lista, saa ingen kvote leses og ingen kall gjoeres etterpaa.

    Story 2.28 del 3 (C1-C3): kjoeringen tar laasen i hentelaas.py foer
    noekkelen og kvoten leses, etter vernet mot demobasen. Kjoerer en annen
    henting, stopper den med KODE_EN_ANNEN_HENTER og 0 kall, uten signalet i
    ettertid og uten lista.

    Story 2.29: etter det hentes lista paa nytt en gang i uka
    (hent_boerslista_hver_uke), bare naar _henting er ferdig, ogsaa med en
    kode (SystemExit), og ikke etter Ctrl+C eller en annen feil (gruppens
    svar 19.12 kl. 20:00, a). Heller ikke den endrer returverdien eller
    utgangskoden.
    """
    nekt_demobase(base_sti, skriv)
    avbrutt = False
    ferdig = False
    # Story 2.28 del 2: kvoten lagres for siden, ogsaa naar hentingen stopper.
    # Klokka leses ikke flere ganger for det: tidspunktet er det hentingen sist
    # leste, som i maal_omsetning.
    sist_lest = oeyeblikk

    def klokka_naa() -> datetime:
        nonlocal sist_lest
        sist_lest = klokke()
        return sist_lest

    foelger = Kvotefoelger(base_sti, les_kvote, lambda: sist_lest, skriv, hent)
    try:
        resultat = _henting(
            data_katalog,
            base_sti,
            oeyeblikk,
            api_nokkel,
            foelger.hent,
            skriv,
            klokka_naa if klokke is not None else None,
            uten_tidskontroll=uten_tidskontroll,
            les_kvote=foelger.les,
            lista=lista,
            modell=modell,
        )
        ferdig = True
        return resultat
    except SystemExit:
        ferdig = True
        raise
    except KeyboardInterrupt:
        avbrutt = True
        raise
    finally:
        # Etter Ctrl+C leses ingen kvote (T4 i 8.46); da regnes tallet.
        foelger.ferdig(les_paa_nytt=ferdig)
        if oeyeblikk.tzinfo is not None:
            if hent_liste is not None and listemapper is not None and not avbrutt:
                lista_klokke = klokke if klokke is not None else (lambda: oeyeblikk)
                try:
                    hent_boerslista_om_den_mangler(
                        base_sti, listemapper, api_nokkel, hent_liste, les_kvote, lista_klokke, skriv
                    )
                except Exception as feil:  # noqa: BLE001 - lista stopper aldri hentingen (AK4)
                    skriv(f"Lista over Oslo Børs: feil ({type(feil).__name__}). Hentingen går som før.")
                if ferdig:
                    try:
                        hent_boerslista_hver_uke(
                            base_sti, listemapper, api_nokkel, hent_liste, les_kvote, lista_klokke, skriv
                        )
                    except Exception as feil:  # noqa: BLE001 - lista stopper aldri hentingen (AK5)
                        skriv(f"Lista over Oslo Børs: feil ({type(feil).__name__}). Hentingen går som før.")
            regn_signalet_i_ettertid(
                base_sti, klokke if klokke is not None else (lambda: oeyeblikk), skriv, bare_migrert=True
            )


def _henting(
    data_katalog: Path,
    base_sti: Path,
    oeyeblikk: datetime,
    api_nokkel: str | Callable[[], str],
    hent: Callable[[str, str, str, str], list[dict]] = hent_ett_symbol,
    skriv: Callable[[str], None] = print,
    klokke: Callable[[], datetime] | None = None,
    *,
    uten_tidskontroll: bool = False,
    les_kvote: Callable[[str], object],
    lista: tuple[Aksje, ...] | None = None,
    modell: Modell | None = None,
) -> Path | None:
    """En henting. Returnerer fila som ble skrevet, eller None hvis
    tidskontrollen eller basen sa nei foer foerste kall (story 2.3). Story
    2.3b: et nytt forsoek gir forsoeksfila, og radene som mangler i
    vurdering naar basen har kursene, skrives uten kall og gir None.

    Story 2.1b: fila skrives foerst (AD-6), saa kursene til basen i base_sti
    gjennom skriv_til_basen, med oeyeblikket som hentet. base_sti har ingen
    standardverdi, saa ingen test kan skrive til data/db/ ved et uhell; main
    gir BASE_STI. Feiler basen, eller blir et symbol hoppet over eller
    avvist, staar fila, og kjoeringen avslutter med kode 1.

    Et oeyeblikksbilde skrives aldri om (AD-6, story 2.0). Finnes fila for
    boersdagen, stopper kjoeringen foer foerste kall. Det er ingen feil.
    *Story 2.3b:* mangler basen dagens kurs for noen aksjer, gaar kjoeringen
    i stedet til nytt_forsoek, som skriver en egen fil. Kursfila
    skrives med modus "x", saa en fil som dukker opp mens kjoeringen paagaar,
    heller ikke skrives over. Da er kallene brukt og ingenting lagret, og
    kjoeringen avslutter med kode 1.

    Story 2.3: rekkefoelgen foer foerste kall er klokka (oeyeblikk),
    tidskontrollen, basen, filvakten, noekkelen og kvoten. Paa en boersdag
    foer TIDSGRENSE i Oslo hentes ingenting uten uten_tidskontroll. Har hver
    aksje en kurs for boersdagen i basen, hentes ingenting (FR-402); mangler
    noen, hentes det, ogsaa paa en dag som ikke er boersdag (AD-7). Kan basen
    ikke leses, hentes det. Fila heter etter boersdagen vurderingene skrives
    for (K8), og filvakten sjekker samme dato. api_nokkel kan vaere en
    funksjon, som main gir, saa noekkelen leses foerst etter filvakten.
    les_kvote har ingen standardverdi, saa en test som glemmer kvoten, feiler
    i stedet for aa gaa mot nettet (AD-8); main gir hent_kvote, slik den gir
    noekkelen. Kvoten leses med les_kvote, og vurder_kvote regner med antallet aksjer
    som hentes, ikke et fast 15: er det faerre igjen av dagens kall enn
    hentingen trenger, blir det 0 kall og kode 1, fordi hentingen aldri
    bruker bonuskvoten (story 2.28, svar b). Kan svaret ikke leses, blir det
    ogsaa 0 kall og kode 1 (ECH2 i gjennomgangen av 2.28). Tidskontrollen og
    basen gir kode 0. Filvakten
    gir kode 1, fordi basen da mangler dagen eller ikke kunne leses
    (beslutningen 08.10, BH4).
    Klokka i tidskontrollen er Oslo-tid, ogsaa i vintertid. Mangler svaret
    kursen for boersdagen for noen aksjer (FR-402), nevner utskriften dem,
    og kjoeringen gir kode 1; en ny kjoering samme kveld stopper ved
    filvakten.

    Story 2.8 (beslutningen 17.10 kl. 11:58): er aksjene i orden, men
    hovedindeksen feilet i kjoeringen (kallet feilet, porten avviste serien
    eller basen feilet), gir kjoeringen kode 3, KODE_BARE_INDEKSEN. Kode 1
    gaar foran: mangler ogsaa en aksje dagens kurs, gir kjoeringen 1. En
    eldre fil som hoppes over for indeksen, er ingen feil. Et nytt forsoek
    som fullfoerer aksjene, gir ogsaa 3 hvis indeksen feilet i kveldens
    hovedhenting (nytt_forsoek). Kodene er altsaa
    0 (alt i orden, eller ingenting aa gjoere), 1 (noe mangler eller feilet,
    eller kjoeringen ble stoppet), 2 (feil i argumentene, fra argparse), 3 og,
    fra story 2.22, 4 (KODE_BARE_TATT_INN: det eneste som mangler, er aksjer
    som er tatt inn etter kveldens henting, og det er i orden).

    Story 2.4 (gruppens svar 10.11 kl. 15:30): har basen kursen for
    boersdagen for alle aksjene i lista, men hovedindeksen mangler dagen
    (indeksen_mangler), hentes indeksen alene med ett kall
    (hent_bare_indeksen), ogsaa i helgen. Har basen ikke dagen i indeks
    etterpaa, gir kjoeringen kode 3. Mangler ogsaa en aksje dagens kurs,
    gaar kjoeringen som foer, og et nytt forsoek henter bare aksjene.

    Alt om tid utledes av oeyeblikk, som maa ha sone (AD-20, story 2.1):
    dagen er norsk kalenderdato (boersdag.norsk_dato) og gir filnavnet og
    til-datoen i intervallet, og hentet er oeyeblikket i UTC med offset.
    hentet er altsaa starten paa kjoeringen, ikke tidspunktet da siste kall
    var ferdig, saa filnavn og hentet kan aldri havne paa hver sin dag, heller
    ikke naar kjoeringen gaar over midnatt. Et oeyeblikk uten sone gir
    ValueError foer vakten og foer noe kall.

    Story 3.4: er base_sti en demobase (FR-411), stopper kjoeringen foer alt
    annet, med 0 kall og kode 1. Vakten kommer ogsaa foer ValueError for et
    oeyeblikk uten sone, som setningen over sier kommer foer vakten. En base som ikke finnes eller ikke kan
    leses, er ikke en demobase, og kjoeringen gaar videre som foer.

    Story 2.5: boersdagen vurderingene gjelder, regnes her, en gang, fra
    oeyeblikket, foer vakten og foer noe kall. Dekker ikke lista over stengte
    dager aaret, stopper kjoeringen med 0 kall (NFR-08). Etter kursene
    skrives vurderingene med skriv_vurderinger. klokke er den ekte klokka
    (main gir naa); uten den leses oeyeblikket. Den leses en gang foer
    vurderingene: er det blitt en ny dag i Oslo, stopper kjoeringen og sier
    fra. Feiler basen, skrives ingen vurdering.

    Story 2.3c: er basen tom (base_er_tom) paa en boersdag foer TIDSGRENSE,
    uten uten_tidskontroll, er det foerste henting. dato blir forrige
    boersdag, intervallet gaar til og med den, og fila, vurderingene og
    KI-tekstene gjelder den dagen (foerste_dag i lagrene, AD-7). Finnes fila
    for den dagen alt, stopper kjoeringen med 0 kall og kode 1. Story 2.28:
    det samme gjelder en base som ikke er tom, naar forrige boersdag ikke har
    en eneste rad i vurdering i bildet fra starten av kjoeringen (valg a).

    Story 2.3b: lista er aksjene som hentes, med AKSJEUNIVERS som standard
    (AD-21). Mangler en aksje i lista kursen for boersdagen etter
    kjoeringen, ogsaa naar den feilet i hentingen, gir kjoeringen kode 1
    (svar 5, ECH1), og utskriften sier at samme kommando kjoert igjen samme
    kveld proever dem.
    """
    nekt_demobase(base_sti, skriv)
    dag = norsk_dato(oeyeblikk)
    try:
        dato = innevaerende_boersdag(dag)
    except UtenforKalenderen as feil:
        skriv(f"{feil}. Sjekk klokka på maskinen. Hentingen gjetter ikke på børsdagen (NFR-08). 0 kall brukt.")
        sys.exit(1)
    if klokke is None:

        def klokke():
            return oeyeblikk

    hentet_tid = oeyeblikk.astimezone(timezone.utc)
    hentet = hentet_tid.isoformat()

    # Tidskontrollen (story 2.3): bare paa en boersdag, bare foer TIDSGRENSE.
    # Story 2.3c: er basen tom, er det foerste henting, og den henter forrige
    # boersdag. Story 2.28 (svar 1a og 5a): det samme naar forrige boersdag
    # ikke har en eneste rad i vurdering i en base som ikke er tom. Ellers
    # 0 kall som foer. foerste_henting betyr fra 2.28 at kjoeringen henter
    # forrige boersdag paa dagtid, og tom_base om det er foerste henting.
    foerste_henting = False
    tom_base = False
    forrige_dag: ForrigeDag | None = None
    # ECH1 i gjennomgangen (gruppens svar 23.12 kl. 13:35): har forrige
    # boersdag vurderinger, men ingen rader i ki_logg, lages KI-tekstene for
    # den dagen uten kall til EODHD. Ingen rad i vurdering skrives om (AD-7).
    bare_ki: ForrigeDag | None = None
    if er_boersdag(dag) and oeyeblikk.astimezone(OSLO).time() < TIDSGRENSE:
        foerste_dato = None
        if not uten_tidskontroll:
            # Gjennomgangen, ECH6: kan forrige boersdag ikke slaas opp, sier
            # tidskontrollen nei som foer.
            try:
                forrige = forrige_boersdag(dag)
            except UtenforKalenderen:
                forrige = None
            if forrige is not None:
                tom_base = base_er_tom(base_sti)
                # Gruppens svar 22.12 kl. 11:55 (valg a): bildet tas her, foer
                # noe skrives, og gis til begge lagrene.
                forrige_dag = les_bildet_av_forrige_dag(base_sti, forrige)
                if forrige_dag is not None and (tom_base or "vurdering" in forrige_dag.tomme):
                    foerste_dato = forrige
                elif forrige_dag is not None and "ki_logg" in forrige_dag.tomme:
                    bare_ki = forrige_dag
                    tom_base = False
                    forrige_dag = None
                else:
                    tom_base = False
                    forrige_dag = None
        if foerste_dato is not None and tom_base:
            dato = foerste_dato
            foerste_henting = True
            skriv(
                f"Basen er tom, så dette er første henting. Klokka er ikke {_grensen()} i Oslo "
                f"ennå, så den henter forrige børsdag, {dato.isoformat()}, med kurser til og med "
                "den dagen. Dagens kurs hentes ikke før kl. "
                f"{_grensen()} uten --uten-tidskontroll (story 2.3c)."
            )
        elif foerste_dato is not None:
            dato = foerste_dato
            foerste_henting = True
            skriv(
                f"Basen mangler forrige børsdag, {dato.isoformat()}. Klokka er ikke {_grensen()} i "
                "Oslo ennå, så den hentes nå, med kurser til og med den dagen, og får vurderingene, "
                f"og KI-tekstene når modellen er klar. Dagens kurs hentes ikke før kl. {_grensen()} (story 2.28)."
            )
        elif bare_ki is not None:
            skriv(
                f"{dag.isoformat()} er børsdag, og klokka er ikke {_grensen()} i Oslo "
                "ennå. En henting nå bruker dagens kall uten å få dagens "
                f"rad. Kjør etter kl. {_grensen()}, eller med --uten-tidskontroll "
                "for å hente likevel. 0 kall brukt."
            )
            skriv(
                f"Forrige børsdag, {bare_ki.dato.isoformat()}, har vurderingene, men ingen KI-tekster, "
                "så KI-tekstene for den dagen lages nå, uten kall til EODHD. Ingen vurdering skrives "
                "om (AD-7)."
            )
            lag_ki_tekster(
                base_sti,
                bare_ki.dato,
                klokke,
                modell,
                skriv,
                lista or lista_fra_basen(base_sti, bare_ki.dato),
                med_dagen=True,
                merke=modellmerket(base_sti),
                foerste_henting=True,
                forrige_dag=bare_ki,
            )
            return None
        elif not uten_tidskontroll:
            skriv(
                f"{dag.isoformat()} er børsdag, og klokka er ikke {_grensen()} i Oslo "
                "ennå. En henting nå bruker dagens kall uten å få dagens "
                f"rad. Kjør etter kl. {_grensen()}, eller med --uten-tidskontroll "
                "for å hente likevel. 0 kall brukt."
            )
            return None
        else:
            skriv(
                f"Henter før kl. {_grensen()} (--uten-tidskontroll). Har API-et ikke "
                "dagens kurs ennå, skrives fila likevel under dagens dato, og "
                "kveldens henting stopper da ved filvakten med 0 kall."
            )

    # Story 2.11 (FR-412): lista er aksjene i lista i basen paa boersdagen,
    # og AKSJEUNIVERS bare naar basen ikke finnes ennaa eller ikke kan leses,
    # som foer. En aksje som er tatt ut, hentes ikke (AD-21).
    if lista is None:
        # Story 2.12: ønskene fra siden tas i bruk først, og bare i en
        # vanlig henting, ikke den første på dagtid.
        # Gjennomgangen (ECH3): bare paa selve boersdagen, ikke i helgen
        # eller om natta etter, naar dato er en dag som alt er hentet.
        if not foerste_henting and dag == dato:
            for linje in ta_i_bruk_oenskene(base_sti, dato):
                skriv(linje)
        lista = lista_fra_basen(base_sti, dato)
        if not lista:
            skriv(f"Lista i basen er tom for børsdagen {dato.isoformat()}. Ingenting å hente. 0 kall brukt.")
            return None

    # Basen (FR-402): har den boersdagen for alle aksjene, er det ingenting aa hente.
    try:
        mangler = manglende_i_basen(base_sti, dato, lista)
    except BASEFEIL as feil:
        mangler = None
        skriv(
            f"Basen {base_sti.name} kunne ikke leses ({type(feil).__name__}). "
            "Henter likevel; fila skrives først og kan leses inn senere."
        )
    else:
        if not mangler:
            # Story 2.4, gruppens svar 10.11 kl. 15:30: mangler bare
            # hovedindeksen dagen, hentes den alene med ett kall.
            # Story 2.28: ikke ved en henting av forrige boersdag paa dagtid.
            # Indeksen for dagen kommer med kveldens henting, som henter aaret.
            indeksen_hentes = not foerste_henting and indeksen_mangler(base_sti, dato)
            if indeksen_hentes:
                skriv(
                    f"Basen har alt kursene for børsdagen {dato.isoformat()} for "
                    f"alle {len(lista)} aksjene, men {HOVEDINDEKS.navn.lower()} mangler "
                    "den dagen. Den hentes alene, med ett kall, når klokka og kvoten "
                    "tillater det (story 2.4)."
                )
            else:
                skriv(
                    f"Basen har alt kursene for børsdagen {dato.isoformat()} for "
                    f"alle {len(lista)} aksjene. Ingenting å hente (FR-402). "
                    "0 kall brukt."
                )
            # Story 2.3b, svar 6 (ECH8 i 2.3): radene i vurdering som mangler,
            # skrives av kursene i basen, uten kall.
            try:
                uten_rad = manglende_vurderinger(base_sti, dato, lista)
            except BASEFEIL as feil:
                skriv(f"Radene i vurdering kunne ikke leses ({type(feil).__name__}). {_kan_skrives_til(dato)}")
                sys.exit(1)
            if uten_rad:
                if norsk_dato(klokke()) != dag:
                    _stoppet_ved_midnatt(dato, 0, skriv)
                    sys.exit(1)
                skriv(
                    f"{len(uten_rad)} aksjer mangler raden i vurdering for "
                    f"børsdagen {dato.isoformat()}: {', '.join(uten_rad)}. De "
                    "skrives av kursene i basen, uten kall (story 2.3b)."
                )
                if not skriv_vurderinger(
                    base_sti,
                    dato,
                    dag,
                    set(uten_rad),
                    klokke,
                    skriv,
                    lista,
                    bare=set(uten_rad),
                    # Story 2.28: forrige boersdag gjennom unntaket fra AD-7.
                    foerste_henting=foerste_henting,
                    forrige_dag=forrige_dag,
                ):
                    sys.exit(1)
            # Story 2.4: indeksen foer KI-tekstene, saa teksten om dagen kan
            # lages med den (10.6) naar den ogsaa mangler. Gjennomgangen
            # (ECH2): KI-tekstene lages ogsaa naar hentingen av indeksen
            # stopper kjoeringen (for eksempel uten noekkel).
            raad = ""
            try:
                if indeksen_hentes:
                    raad = hent_bare_indeksen(
                        data_katalog, base_sti, oeyeblikk, dag, dato, api_nokkel, hent, skriv, klokke, les_kvote
                    )
            finally:
                # Story 10.2: KI-radene som mangler, uten kall til EODHD.
                lag_ki_tekster(
                    base_sti,
                    dato,
                    klokke,
                    modell,
                    skriv,
                    lista,
                    med_dagen=True,
                    merke=modellmerket(base_sti),
                    foerste_henting=foerste_henting,
                    forrige_dag=forrige_dag,
                )
            if raad:
                skriv(
                    f"Aksjene er i orden, men {HOVEDINDEKS.navn.lower()} mangler børsdagen "
                    f"{dato.isoformat()}. Kode {KODE_BARE_INDEKSEN} (beslutningen 17.10 kl. 11:58). {raad}"
                )
                sys.exit(KODE_BARE_INDEKSEN)
            return None

    # Filvakten (AD-6, K8): fila heter etter boersdagen, ikke kjoeredagen.
    data_katalog.mkdir(parents=True, exist_ok=True)
    fil = data_katalog / filnavn(dato)
    if fil.exists() and foerste_henting:
        # Story 2.3c: et nytt forsoek (2.3b) gjelder ikke foerste henting.
        # Story 2.28: heller ikke en henting av forrige boersdag paa dagtid.
        skriv(
            f"Øyeblikksbildet for børsdagen {dato.isoformat()}, {fil.name}, finnes "
            "allerede og skrives aldri om (AD-6), men "
            + (
                f"basen er tom. Hent etter kl. {_grensen()}. Med --les-inn {fil} kommer kursene inn, "
                "men innlesingen skriver ingen vurderinger (AD-7), så den dagen får signalet regnet i "
                "ettertid ved neste henting, uten KI-tekst (story 2.17)."
                if tom_base
                # Story 2.28, BL1 i gjennomgangen (gruppens svar 23.12 kl. 13:20): i en base som
                # ikke er tom, faar dagen vurderingene og KI-tekstene uten kall foer kl. 22.
                else f"basen mangler kursene for den dagen. Kjør --les-inn {fil}, og hent på nytt "
                f"før kl. {_grensen()}: da skrives vurderingene og KI-tekstene for dagen uten kall."
            )
            + " 0 kall brukt."
        )
        sys.exit(1)
    if fil.exists():
        if mangler is not None:
            # Story 2.3b: basen mangler dagens kurs for noen aksjer. Et nytt
            # forsoek henter dem, i en egen fil. Story 10.2: foerst KI-radene
            # som mangler for aksjene som alt er vurdert, uten kall til EODHD,
            # saa de ikke venter paa at forsoeket kommer gjennom.
            # Sa sjekken nei, sjekkes det ikke paa nytt etter forsoeket.
            if not lag_ki_tekster(
                base_sti,
                dato,
                klokke,
                modell,
                skriv,
                lista,
                basen_har_kursene=False,
                med_dagen=True,
                merke=modellmerket(base_sti),
            ):
                modell = None
            return nytt_forsoek(
                data_katalog,
                base_sti,
                oeyeblikk,
                dag,
                dato,
                mangler,
                api_nokkel,
                hent,
                skriv,
                klokke,
                les_kvote,
                lista,
                modell=modell,
            )
        skriv(
            f"Øyeblikksbildet for børsdagen {dato.isoformat()}, {fil.name}, "
            "finnes allerede og skrives aldri om (AD-6). Basen kunne ikke "
            "leses, så det er ikke kjent hvilke aksjer som mangler, og det "
            "blir ikke noe nytt forsøk (story 2.3b). 0 kall brukt."
        )
        # Beslutningen 08.10 (BH4): naar filvakten stopper, mangler basen
        # dagen eller kunne ikke leses, saa dagen er ikke komplett. Kode 1.
        sys.exit(1)

    # Noekkelen foerst naa, saa en kjoering som stoppet over, aldri leser den.
    if callable(api_nokkel):
        api_nokkel = api_nokkel()

    # Kvoten (regel 15): /api/user er gratis. Dagens dato regnes i GMT.
    # Story 2.8: aksjene i lista og hovedindeksen, 16 med de 15.
    behov = len(lista) + 1

    def ulesbar_kvote(tekst: str) -> None:
        # Story 2.28, ECH2 i gjennomgangen (gruppens svar 23.12 kl. 13:20 og
        # 13:35): kan kvoten ikke leses, stopper hentingen med 0 kall, ogsaa om
        # kvelden, saa den aldri tar kall fra bonuskvoten uten aa vite det. Var
        # «Henter likevel».
        skriv(
            f"{tekst}. Hentingen bruker aldri bonuskvoten, så den henter ikke uten å kjenne "
            "kvoten (story 2.28). Prøv igjen senere. 0 kall brukt."
        )
        sys.exit(1)

    try:
        igjen, bonus = tolk_kvote(les_kvote(api_nokkel), hentet_tid.date())
    except UlesbarKvote as feil:
        ulesbar_kvote(f"Kvoten kunne ikke leses fra /api/user: {feil}")
    except requests.HTTPError as feil:
        # hent_kvote vasker teksten til «HTTP <kode> <grunn>» (story 2.0).
        if str(feil).startswith(("HTTP 401", "HTTP 403")):
            skriv(
                f"EODHD avviste nøkkelen ved /api/user ({feil}). Hentingen ville "
                "feilet for alle aksjene og låst dagen med en fil uten kurser. "
                "Sjekk EODHD_API_KEY i .env. 0 kall brukt."
            )
            sys.exit(1)
        ulesbar_kvote(f"Kvoten kunne ikke leses fra /api/user ({feil})")
    except (requests.RequestException, ValueError) as feil:
        # Bare nett- og formfeil. En programmeringsfeil skal synes, ikke gi
        # henting uten kvotesjekk (gjennomgangen, BH3).
        ulesbar_kvote(f"Kvoten kunne ikke leses fra /api/user ({type(feil).__name__})")
    else:
        # Story 2.28 (svar 5a, og b kl. 23:00 20.12): hentingen bruker aldri
        # bonuskvoten, heller ikke kveldens. Det endrer beslutningen 08.10
        # kl. 08:06, der kvelden tok resten fra bonuskvoten.
        fra_bonus = vurder_kvote(igjen, bonus, behov)
        if fra_bonus != 0 and foerste_henting and tom_base:
            # Gjennomgangen av 2.3c, ECH3 og VG8.
            skriv(
                f"Kvoten: {igjen} kall igjen av dagens, og første henting trenger {behov}. Den "
                f"bruker ikke bonuskvoten. Hent etter kl. {_grensen()}. 0 kall brukt."
            )
            sys.exit(1)
        if fra_bonus != 0:
            skriv(
                f"Kvoten: {igjen} kall igjen av dagens og {bonus} i bonuskvoten. "
                f"Hentingen trenger {behov}. 0 kall brukt. Hentingen bruker aldri bonuskvoten "
                "(story 2.28). Kvoten nullstilles ved midnatt GMT."
            )
            sys.exit(1)
        skriv(f"Kvoten: {igjen} kall igjen av dagens.")

    # Story 2.3c: ved foerste henting til og med forrige boersdag, saa dagens
    # rad aldri kommer med.
    fra, til = bygg_intervall(dato if foerste_henting else dag)
    skriv(f"Henter {len(lista)} aksjer og {HOVEDINDEKS.navn.lower()}, {fra} til {til}.")
    skriv(f"Dette koster {behov} kall.\n")

    resultat = hent_universet(api_nokkel, fra, til, hent, skriv, lista)
    # Story 2.8: indeksen etter aksjene, med ett kall. En feil stopper ingenting.
    indeks = hent_indeksen(api_nokkel, fra, til, hent, skriv)
    kall_brukt = resultat.kall_brukt + indeks.kall_brukt
    kvelden = _kvelden(behov, max(igjen - kall_brukt, 0), oeyeblikk)

    tekst = json.dumps(lag_oyeblikksbilde(resultat, fra, til, hentet, indeks), ensure_ascii=False)
    try:
        with open(fil, "x", encoding="utf-8") as ut:
            ut.write(tekst)
    except FileExistsError:
        skriv(
            f"{fil.name} dukket opp mens hentingen pågikk, og er ikke skrevet "
            f"over (AD-6). {kall_brukt} kall er brukt, og ingenting er lagret."
        )
        sys.exit(1)

    skriv(f"\nLagret {fil.name} i {data_katalog.name}/")
    skriv(f"API-kall brukt: {kall_brukt}")
    if resultat.feil:
        skriv(f"Symboler uten data: {', '.join(sorted(resultat.feil))}")

    # Basen etter fila. Et symbol i feil er ikke med og roeres ikke (AD-15).
    serier = {symbol: serie_fra_eodhd(rader) for symbol, rader in resultat.serier.items()}
    skrevne = skriv_til_basen(base_sti, serier, hentet_tid, fil, skriv, lista)
    if skrevne is None:
        skriv(
            f"Ingen vurdering er skrevet for {dato.isoformat()}, og --les-inn "
            f"skriver ingen. {_kan_skrives_til(dato)} {HOVEDINDEKS.navn} "
            f"{HOVEDINDEKS.symbol} er heller ikke lagret, og --les-inn leser den "
            "ikke. Neste henting bytter ut hele serien."
        )
        sys.exit(1)

    # Story 2.8: indeksen til tabellen indeks. Feilet den, faar den ingen ny
    # sjanse (AD-15), og aksjene gaar videre som vanlig.
    if HOVEDINDEKS.symbol in indeks.serier:
        indeksen_feilet = not skriv_indeksen_til_basen(
            base_sti, serie_fra_eodhd(indeks.serier[HOVEDINDEKS.symbol]), hentet_tid, fil, skriv
        )
    else:
        indeksen_feilet = True
        skriv(
            f"{HOVEDINDEKS.navn} {HOVEDINDEKS.symbol} feilet i hentingen "
            f"({indeks.feil[HOVEDINDEKS.symbol]}) og får ingen ny sjanse i denne "
            "kjøringen (AD-15). Aksjene lagres og vurderes som vanlig, og et nytt "
            "forsøk for aksjene henter bare aksjene. Når alle aksjene har kursen, "
            "henter en ny kjøring samme kveld, eller en dag børsen er stengt, indeksen "
            "alene med ett kall (story 2.4)."
        )

    # Vurderingene etter kursene (AD-17), med datoen fra oeyeblikket.
    if norsk_dato(klokke()) != dag:
        _stoppet_ved_midnatt(dato, 0, skriv)
        sys.exit(1)
    if not skriv_vurderinger(
        base_sti, dato, dag, skrevne, klokke, skriv, lista, foerste_henting=foerste_henting, forrige_dag=forrige_dag
    ):
        sys.exit(1)

    # Story 10.2: KI-teksten etter vurderingene (AD-17), aldri foer. Mangler
    # noen aksjer dagens kurs, gir en ny kjoering kall til EODHD.
    alle_har_dagen = (
        not resultat.feil
        and skrevne == set(serier)
        and all(any(rad.dato == dato for rad in serier[symbol]) for symbol in skrevne)
    )
    lag_ki_tekster(
        base_sti,
        dato,
        klokke,
        modell,
        skriv,
        lista,
        basen_har_kursene=alle_har_dagen,
        foerste_henting=foerste_henting,
        forrige_dag=forrige_dag,
        med_dagen=True,
        # T3 (gruppens svar 10.12 kl. 11:40): hentingen eier merket siden leser.
        merke=modellmerket(base_sti),
    )
    if foerste_henting and tom_base:
        # Story 2.3c: hva foerste henting gir, og kallene samme kveld, slik
        # vurder_kvote gjoer det.
        # Story 2.17: dagene foer faar signalet i ettertid til slutt i hentingen.
        skriv(
            f"Første henting gjelder børsdagen {dato.isoformat()}. Signalet lagres fra den dagen, og "
            "børsdagene før får signalet regnet i ettertid av kursene, uten KI-tekst. "
            f"{kvelden}"
        )
    elif foerste_henting:
        # Story 2.28: hva hentingen av forrige boersdag gir, og kvelden.
        skriv(f"Hentingen før kl. {_grensen()} gjelder børsdagen {dato.isoformat()}. {kvelden}")

    # FR-402: svaret er ikke fra boersdagen for noen av aksjene. Kursene og
    # fila staar, og vurderingen har grunnen kurs_ikke_fra_dagen. Samme
    # kommando kjoert igjen samme kveld proever dem (story 2.3b).
    uten_dagen = sorted(symbol for symbol in skrevne if not any(rad.dato == dato for rad in serier[symbol]))
    if uten_dagen:
        skriv(
            f"Svaret har ikke kursen for børsdagen {dato.isoformat()} for "
            f"{len(uten_dagen)} aksjer: {', '.join(uten_dagen)} (FR-402). "
            f"Kursene og fila står. {_igjen_etter(foerste_henting, kvelden, tom_base)}"
        )
    # Svar 5 (ECH1): en aksje som feilet i hentingen, mangler ogsaa dagens
    # kurs, og gir kode 1 som et svar uten dagen.
    feilet = sorted(resultat.feil)
    if feilet:
        skriv(
            f"{len(feilet)} aksjer feilet i hentingen og mangler kursen for "
            f"børsdagen {dato.isoformat()}: {', '.join(feilet)}. {_igjen_etter(foerste_henting, kvelden, tom_base)}"
        )
    # Story 2.24 (G6 i kodegjennomgangen av v1): et svar som ikke ble skrevet,
    # for eksempel et delvis svar, gir ogsaa kode 1, og utskriften sier det.
    ikke_skrevet = sorted(set(serier) - skrevne)
    if ikke_skrevet:
        skriv(
            f"{len(ikke_skrevet)} aksjer ble ikke skrevet til basen: {', '.join(ikke_skrevet)}. "
            f"Basen har kursene den hadde for dem før hentingen. {_igjen_etter(foerste_henting, kvelden, tom_base)}"
        )
    if uten_dagen or feilet or skrevne != set(serier):
        sys.exit(1)
    if indeksen_feilet:
        skriv(
            f"Aksjene er i orden, men {HOVEDINDEKS.navn.lower()} feilet. Kode "
            f"{KODE_BARE_INDEKSEN} (beslutningen 17.10 kl. 11:58). Kjør samme kommando "
            "igjen senere, så hentes indeksen alene med ett kall (story 2.4)."
        )
        sys.exit(KODE_BARE_INDEKSEN)
    return fil


def _indeksen_feilet_i_kveld(kursfil: Path, base_sti: Path, indeks: Indeks = HOVEDINDEKS) -> bool:
    """Om indeksen feilet i kveldens hovedhenting - story 2.8, gjennomgangen
    av kode 3 (BH4, ECH2).

    Et nytt forsoek henter ikke indeksen. Feilet indeksen og en aksje samme
    kveld, ga hovedhentingen kode 1, og et forsoek som fullfoerer aksjene,
    skal da gi kode 3, ikke 0. Indeksen feilet naar kursfila har noekkelen
    indeks, og basen ikke har en serie hentet like sent som fila: kallet
    feilet, porten avviste serien eller basen feilet. En eldre fil som ble
    hoppet over, har en nyere serie i basen og er ingen feil. En fil fra foer
    2.8 uten noekkelen indeks, og en fil eller base som ikke kan leses, gir
    False, saa forsoeket ikke sier mer enn det vet.
    """
    try:
        bilde = json.loads(kursfil.read_text(encoding="utf-8"))
        hentet = _hentet_fra_tekst(bilde.get("hentet"))
    except (OSError, ValueError, AttributeError):
        return False
    if hentet is None or not isinstance(bilde.get("indeks"), dict):
        return False
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
        try:
            sist = SqliteIndekslager(tilkobling, (indeks,)).sist_hentet(indeks.symbol)
        finally:
            tilkobling.close()
    except BASEFEIL:
        return False
    return sist is None or sist < hentet


def eldste_foerst(base_sti: Path, symboler: list[str], lista: tuple[Aksje, ...] = AKSJEUNIVERS) -> list[str]:
    """symboler med eldste kursserie.hentet foerst - story 2.3b, svar 2.

    En aksje uten serie kommer foerst av alle, og ellers gjelder rekkefoelgen
    i lista. En aksje som feilet, faar ingen ny tid, og staar derfor foerst
    ogsaa neste gang. Basen aapnes med _aapne_for_sjekken, saa ingenting
    skrives, og en base en versjon bak leses (story 2.8).
    """
    plass = {aksje.symbol: i for i, aksje in enumerate(lista)}
    if not base_sti.exists():
        return sorted(symboler, key=plass.__getitem__)
    tilkobling = _aapne_for_sjekken(base_sti)
    try:
        lager = SqliteKurslager(tilkobling, lista, godta_en_versjon_bak=True)
        tider = {symbol: lager.sist_hentet(symbol) for symbol in symboler}
    finally:
        tilkobling.close()
    tidligst = datetime.min.replace(tzinfo=timezone.utc)
    return sorted(symboler, key=lambda s: (tider[s] or tidligst, plass[s]))


def _for_sent(naa: datetime, dag: date) -> str:
    """Svar 4 og AD-20: ingen nye kall fra kl. 23:50 i Oslo, og ingen etter
    midnatt. Gir grunnen, eller en tom tekst naar det ikke er for sent."""
    if norsk_dato(naa) != dag:
        return "Det er blitt en ny dag i Oslo siden kjøringen startet."
    if naa.astimezone(OSLO).time() >= KL_23_50:
        return "Klokka er 23:50 i Oslo eller senere."
    return ""


def _spurt_i_kveld(data_katalog: Path, dato: date) -> set[str] | None:
    """Aksjene et nytt forsoek alt har spurt EODHD om for boersdagen - story
    2.22, gjennomgangen (ECH1). Leses av forsoeksfilene for dagen, som har
    serier og feil for hvert kall (AD-6). None naar en fil ikke kan leses."""
    spurt: set[str] = set()
    for fil in sorted(data_katalog.glob(f"{FORSOEKSPREFIKS}*-raa-{dato.isoformat()}.json")):
        try:
            bilde = json.loads(fil.read_text(encoding="utf-8"))
            spurt |= set(bilde["serier"]) | set(bilde["feil"])
        except (OSError, ValueError, KeyError, TypeError):
            return None
    return spurt


def _koden_naar_noe_mangler(
    data_katalog: Path,
    kursfil: Path,
    base_sti: Path,
    dag: date,
    dato: date,
    mangler: list[str],
    skriv: Callable[[str], None],
    *,
    avbrutt: bool = False,
) -> int:
    """Koden et nytt forsoek ender med naar det ikke hadde kall til alle
    aksjene som mangler dagens kurs - story 2.22 (gruppens svar 24.11
    kl. 14:29, spoersmaal 3 i 9.28).

    KODE_BARE_TATT_INN, 4, naar alt dette gjelder: kjoeringen gaar paa selve
    boersdagen; hver aksje i mangler er en egen aksje som er tatt inn i dag
    uten aa vaere forsoekt hentet (valg.ikke_forsoekt, med inn lik
    boersdagen); ingen forsoek i kveld har spurt EODHD om den
    (_spurt_i_kveld); forsoeket stoppet ikke av en annen grunn enn at kallene
    var brukt (avbrutt); og hovedindeksen verken feilet i kveldens henting
    eller mangler dagen. Da er det eneste som mangler, aksjer som kom inn
    etter kveldens henting, og det er i orden.

    Ellers 1, som foer: en annen aksje mangler, et kall ga ikke kursen, i
    denne kjoeringen eller en tidligere i kveld (gjennomgangen, ECH1),
    indeksen feilet eller mangler dagen (ECH2), forsoeket ble avbrutt av
    klokka, kvoten eller bonuskvoten (ECH3), eller basen eller en forsoeksfil
    kan ikke leses. En dag boersen er stengt, har jobben dagens kall, saa
    mangler de da, er koden 1. Bare lesing."""
    if dag != dato or not mangler or avbrutt:
        return 1
    spurt = _spurt_i_kveld(data_katalog, dato)
    if spurt is None:
        skriv("Et forsøk fra i kveld kan ikke leses, så koden er 1.")
        return 1
    if set(mangler) & spurt:
        return 1
    try:
        tilkobling = _aapne_for_sjekken(base_sti)
        try:
            tatt_inn = valg.ikke_forsoekt(tilkobling)
        finally:
            tilkobling.close()
    except (*BASEFEIL, ValueError) as feil:
        # Gjennomgangen (BH1): loggen sier hvorfor koden ble 1.
        skriv(f"Basen {base_sti.name} kunne ikke leses for koden ({type(feil).__name__}), så koden er 1.")
        return 1
    if any(tatt_inn.get(symbol) != dato for symbol in mangler):
        return 1
    if _indeksen_feilet_i_kveld(kursfil, base_sti) or indeksen_mangler(base_sti, dato):
        return 1
    skriv(
        f"Kode {KODE_BARE_TATT_INN}: det eneste som mangler kursen for børsdagen {dato.isoformat()}, er "
        f"{len(mangler)} aksjer som ble tatt inn i lista etter kveldens henting: {', '.join(mangler)}. "
        "Det nye forsøket hadde ikke kall til dem. Det er i orden: kursene hentes ved neste henting."
    )
    return KODE_BARE_TATT_INN


def nytt_forsoek(
    data_katalog: Path,
    base_sti: Path,
    oeyeblikk: datetime,
    dag: date,
    dato: date,
    mangler: list[str],
    api_nokkel: str | Callable[[], str],
    hent: Callable[[str, str, str, str], list[dict]],
    skriv: Callable[[str], None],
    klokke: Callable[[], datetime],
    les_kvote: Callable[[str], object],
    lista: tuple[Aksje, ...] = AKSJEUNIVERS,
    modell: Modell | None = None,
) -> Path:
    """Et nytt forsoek for aksjene som mangler dagens kurs - story 2.3b.

    kjoer kaller den naar kursfila for boersdagen finnes, og basen kan
    leses og mangler kursen for dato for aksjene i mangler. Kursfila roeres
    aldri; forsoeket lagres i forsoeksfil (AD-6, svar 1).

    Foer foerste kall: klokka (ingen kall fra kl. 23:50 i Oslo, svar 4),
    noekkelen og kvoten. Kallene er kall_til_nye_forsoek, aldri bonuskvoten
    (NFR-01). Kan kvoten ikke leses, blir det 0 kall. Aksjene hentes eldste
    foerst, en runde (svar 2). /api/user leses etter hvert kall: staar
    extraLimit lavere enn foer foerste kall, eller kan svaret ikke leses,
    stopper forsoeket.

    Kursene gaar til basen gjennom skriv_til_basen, og vurderingene bare for
    aksjene forsoeket skrev. En aksje som feilet igjen, faar ingen ny rad, og
    en grunn skriver aldri over en vurdering (AD-7). En dag boersen er
    stengt, staar en rad som finnes (svar 3). Mangler noen aksje fortsatt
    dagens kurs, gir kjoeringen kode 1 (svar 5). Story 2.22: er det eneste
    som mangler, aksjer som er tatt inn etter kveldens henting og ikke
    forsoekt fordi det ikke var kall til dem, gir den kode 4,
    KODE_BARE_TATT_INN (_koden_naar_noe_mangler).

    Story 2.8: har alle aksjene kursen etter forsoeket, men indeksen feilet i
    kveldens hovedhenting (_indeksen_feilet_i_kveld), gir forsoeket kode 3,
    KODE_BARE_INDEKSEN, saa kvelden ikke ender som en vellykket kjoering.
    """
    kursfil = data_katalog / filnavn(dato)
    skriv(
        f"Øyeblikksbildet for børsdagen {dato.isoformat()}, {kursfil.name}, "
        "finnes og skrives aldri om (AD-6). Basen mangler kursen for "
        f"{len(mangler)} aksjer: {', '.join(sorted(mangler))}. Nytt forsøk med "
        "kallene som er igjen av dagens (story 2.3b)."
    )
    if grunn := _for_sent(klokke(), dag):
        skriv(f"{grunn} Et nytt forsøk starter ingen kall så sent. 0 kall brukt.")
        sys.exit(1)

    if callable(api_nokkel):
        api_nokkel = api_nokkel()
    hentet_tid = oeyeblikk.astimezone(timezone.utc)

    def kvotetall() -> tuple[int, int, int]:
        return les_kvotetall(les_kvote(api_nokkel), hentet_tid.date())

    try:
        brukt, grense, bonus = kvotetall()
    except requests.HTTPError as feil:
        if str(feil).startswith(("HTTP 401", "HTTP 403")):
            skriv(f"EODHD avviste nøkkelen ved /api/user ({feil}). Sjekk EODHD_API_KEY i .env. 0 kall brukt.")
        else:
            skriv(
                f"Kvoten kunne ikke leses fra /api/user ({feil}). Et nytt "
                "forsøk bruker aldri bonuskvoten, så det blir ingen kall. "
                "0 kall brukt."
            )
        sys.exit(1)
    except (requests.RequestException, ValueError) as feil:
        skriv(
            f"Kvoten kunne ikke leses fra /api/user ({type(feil).__name__}). Et "
            "nytt forsøk bruker aldri bonuskvoten, så det blir ingen kall. "
            "0 kall brukt."
        )
        sys.exit(1)
    igjen = max(grense - brukt, 0)
    # Story 2.8: hovedhentingen er aksjene og indeksen, len(lista) + 1, saa det
    # er 4 kall til nye forsoek med de 15 (NFR-01, tillegget 08.10). Forsoeket
    # henter bare aksjene.
    antall = kall_til_nye_forsoek(igjen, grense, len(lista) + 1)
    if antall == 0:
        skriv(
            f"Kvoten: {igjen} kall igjen av dagens, og 0 til nye forsøk. "
            "Bonuskvoten brukes aldri til nye forsøk (NFR-01). 0 kall brukt."
        )
        sys.exit(_koden_naar_noe_mangler(data_katalog, kursfil, base_sti, dag, dato, sorted(mangler), skriv))

    try:
        rekkefoelge = eldste_foerst(base_sti, list(mangler), lista)[:antall]
    except BASEFEIL as feil:
        skriv(f"Basen {base_sti.name} kunne ikke leses ({type(feil).__name__}). 0 kall brukt.")
        sys.exit(1)
    skriv(
        f"Kvoten: {igjen} kall igjen av dagens, {antall} til nye forsøk. "
        "Bonuskvoten brukes ikke. "
        f"Prøver {len(rekkefoelge)}, eldste først: {', '.join(rekkefoelge)}.\n"
    )
    fra, til = bygg_intervall(dag)
    aksjer = {aksje.symbol: aksje for aksje in lista}
    resultat = Resultat()
    # Story 2.22 (gjennomgangen, ECH3): stoppet forsoeket av en annen grunn
    # enn at dagens kall var brukt, er koden 1, ikke KODE_BARE_TATT_INN.
    avbrutt = False
    for symbol in rekkefoelge:
        if grunn := _for_sent(klokke(), dag):
            skriv(f"{grunn} Ingen flere kall.")
            avbrutt = True
            break
        en = hent_universet(api_nokkel, fra, til, hent, skriv, (aksjer[symbol],))
        resultat.serier.update(en.serier)
        resultat.feil.update(en.feil)
        resultat.kall_brukt += en.kall_brukt
        try:
            brukt_naa, _, bonus_naa = kvotetall()
        except (requests.RequestException, ValueError) as feil:
            skriv(
                f"Kvoten kunne ikke leses etter kallet ({type(feil).__name__}). "
                "Forsøket stopper, så bonuskvoten ikke brukes."
            )
            avbrutt = True
            break
        if bonus_naa < bonus:
            skriv(
                f"Bonuskvoten sank fra {bonus} til {bonus_naa}. Forsøket "
                "stopper, fordi nye forsøk aldri bruker bonuskvoten (NFR-01)."
            )
            avbrutt = True
            break
        if brukt_naa >= grense:
            skriv(f"Dagens {grense} kall er brukt. Forsøket stopper, så neste kall ikke tas fra bonuskvoten (NFR-01).")
            break
    if resultat.kall_brukt == 0:
        skriv("Ingen kall ble gjort, og ingen fil er skrevet. 0 kall brukt.")
        sys.exit(1)

    tekst = json.dumps(lag_oyeblikksbilde(resultat, fra, til, hentet_tid.isoformat()), ensure_ascii=False)
    # Navnet er fritt, saa en fil som dukker opp underveis, gir neste n.
    for _ in range(10):
        fil = forsoeksfil(data_katalog, dato)
        try:
            with open(fil, "x", encoding="utf-8") as ut:
                ut.write(tekst)
            break
        except FileExistsError:
            continue
    else:
        skriv(
            f"Ingen ledig fil for forsøket i {data_katalog.name}/ (AD-6). "
            f"{resultat.kall_brukt} kall er brukt, og ingenting er lagret."
        )
        sys.exit(1)
    skriv(f"\nLagret {fil.name} i {data_katalog.name}/")
    skriv(f"API-kall brukt: {resultat.kall_brukt}")

    serier = {symbol: serie_fra_eodhd(rader) for symbol, rader in resultat.serier.items()}
    skrevne = skriv_til_basen(base_sti, serier, hentet_tid, fil, skriv, lista)
    if skrevne is None:
        skriv(
            f"Ingen vurdering er skrevet for {dato.isoformat()} i forsøket, og "
            f"--les-inn skriver ingen. {_kan_skrives_til(dato)}"
        )
        sys.exit(1)
    if skrevne:
        if norsk_dato(klokke()) != dag:
            _stoppet_ved_midnatt(dato, 0, skriv)
            sys.exit(1)
        if not skriv_vurderinger(base_sti, dato, dag, skrevne, klokke, skriv, lista, bare=skrevne):
            sys.exit(1)
        lag_ki_tekster(
            base_sti,
            dato,
            klokke,
            modell,
            skriv,
            lista,
            basen_har_kursene=False,
            med_dagen=True,
            merke=modellmerket(base_sti),
        )

    fortsatt = sorted(
        symbol for symbol in mangler if symbol not in skrevne or not any(rad.dato == dato for rad in serier[symbol])
    )
    if fortsatt:
        skriv(
            f"Mangler fortsatt kursen for børsdagen {dato.isoformat()} for "
            f"{len(fortsatt)} aksjer: {', '.join(fortsatt)}. {IGJEN_SENERE}"
        )
        # Story 2.22: aksjene forsoeket gjorde et kall for, staar i fila det
        # nettopp skrev, og er forsoekt.
        sys.exit(_koden_naar_noe_mangler(data_katalog, kursfil, base_sti, dag, dato, fortsatt, skriv, avbrutt=avbrutt))
    skriv(f"Alle {len(lista)} aksjene har kursen for børsdagen {dato.isoformat()}.")
    if _indeksen_feilet_i_kveld(kursfil, base_sti):
        skriv(
            f"{HOVEDINDEKS.navn} {HOVEDINDEKS.symbol} feilet i kveldens henting, "
            "og et nytt forsøk for aksjene henter den ikke (AD-15). Kode "
            f"{KODE_BARE_INDEKSEN} (beslutningen 17.10 kl. 11:58). Kjør samme kommando "
            "igjen senere, så hentes indeksen alene med ett kall (story 2.4)."
        )
        sys.exit(KODE_BARE_INDEKSEN)
    return fil


# Story 2.4 (gjennomgangen, BH3): hva utskriften raader til naar indeksen
# ikke ble hentet. En ny kjoering hjelper bare naar kallet ble gjort.
PROEV_INDEKSEN_IGJEN = "Kjør samme kommando igjen senere, så hentes den alene med ett kall."
VENT_PAA_INDEKSEN = (
    "En ny kjøring henter den alene når det er kall igjen av dagens og klokka er før 23:50, "
    "og neste vanlige henting bytter ut hele serien."
)


def hent_bare_indeksen(
    data_katalog: Path,
    base_sti: Path,
    oeyeblikk: datetime,
    dag: date,
    dato: date,
    api_nokkel: str | Callable[[], str],
    hent: Callable[[str, str, str, str], list[dict]],
    skriv: Callable[[str], None],
    klokke: Callable[[], datetime],
    les_kvote: Callable[[str], object],
    indeks: Indeks = HOVEDINDEKS,
) -> str:
    """Hovedindeksen alene, med ett kall - story 2.4, gruppens svar 10.11
    kl. 15:30 (spoersmaal 6 i spesifikasjonen).

    kjoer kaller den naar basen har kursen for dato for alle aksjene i lista,
    men indeksen mangler dagen (indeksen_mangler): kallet feilet i kveldens
    hovedhenting, eller svaret manglet dagen. Kvotereglene er de samme som
    for et nytt forsoek (2.3b), uten taket fra kall_til_nye_forsoek, fordi
    aksjene alt har kursene: ingen kall fra kl. 23:50 i Oslo eller etter
    midnatt (sjekket ogsaa rett foer kallet), bare kall som er igjen av
    dagens, aldri bonuskvoten (NFR-01), og kan kvoten ikke leses, blir det 0
    kall. Kallet har samme intervall som en vanlig kveld. Svaret skrives
    foerst til en egen forsoeksfil (AD-6), og kursfila roeres aldri.
    Indeksen lagres gjennom skriv_indeksen_til_basen, aldri i kurs eller
    vurdering (AD-21).

    Returnerer en tom tekst naar basen har raden for dato i indeks etterpaa.
    Ellers raadet til utskriften (PROEV_INDEKSEN_IGJEN naar kallet ble gjort,
    VENT_PAA_INDEKSEN naar klokka, kvoten eller noekkelen sa nei), og
    utskriften har sagt hvorfor.
    """
    navn = f"{indeks.navn} {indeks.symbol}"
    if grunn := _for_sent(klokke(), dag):
        skriv(f"{grunn} {navn} hentes ikke så sent. 0 kall brukt.")
        return VENT_PAA_INDEKSEN
    if callable(api_nokkel):
        api_nokkel = api_nokkel()
    hentet_tid = oeyeblikk.astimezone(timezone.utc)
    try:
        brukt, grense, _ = les_kvotetall(les_kvote(api_nokkel), hentet_tid.date())
    except requests.HTTPError as feil:
        if str(feil).startswith(("HTTP 401", "HTTP 403")):
            skriv(f"EODHD avviste nøkkelen ved /api/user ({feil}). Sjekk EODHD_API_KEY i .env. 0 kall brukt.")
        else:
            skriv(
                f"Kvoten kunne ikke leses fra /api/user ({feil}). {navn} hentes bare med "
                "kall som er igjen av dagens, aldri bonuskvoten, så det blir ingen kall. 0 kall brukt."
            )
        return VENT_PAA_INDEKSEN
    except (requests.RequestException, ValueError) as feil:
        skriv(
            f"Kvoten kunne ikke leses fra /api/user ({type(feil).__name__}). {navn} hentes bare "
            "med kall som er igjen av dagens, aldri bonuskvoten, så det blir ingen kall. 0 kall brukt."
        )
        return VENT_PAA_INDEKSEN
    igjen = max(grense - brukt, 0)
    if igjen < 1:
        skriv(f"Kvoten: 0 kall igjen av dagens. {navn} hentes aldri med bonuskvoten (NFR-01). 0 kall brukt.")
        return VENT_PAA_INDEKSEN
    # Gjennomgangen (ECH4): klokka igjen rett foer kallet, som i nytt_forsoek.
    if grunn := _for_sent(klokke(), dag):
        skriv(f"{grunn} {navn} hentes ikke så sent. 0 kall brukt.")
        return VENT_PAA_INDEKSEN
    skriv(f"Kvoten: {igjen} kall igjen av dagens. Bonuskvoten brukes ikke. Henter {navn} med ett kall.\n")
    fra, til = bygg_intervall(dag)
    resultat = hent_indeksen(api_nokkel, fra, til, hent, skriv, indeks)
    tekst = json.dumps(lag_oyeblikksbilde(Resultat(), fra, til, hentet_tid.isoformat(), resultat), ensure_ascii=False)
    try:
        data_katalog.mkdir(parents=True, exist_ok=True)
        # Navnet er fritt, saa en fil som dukker opp underveis, gir neste n.
        for _ in range(10):
            fil = forsoeksfil(data_katalog, dato)
            try:
                with open(fil, "x", encoding="utf-8") as ut:
                    ut.write(tekst)
                break
            except FileExistsError:
                continue
        else:
            skriv(
                f"Ingen ledig fil for forsøket i {data_katalog.name}/ (AD-6). "
                f"{resultat.kall_brukt} kall er brukt, og ingenting er lagret."
            )
            return PROEV_INDEKSEN_IGJEN
    except OSError as feil:
        # Gjennomgangen (ECH2): en fil som ikke kan skrives, stopper ikke
        # KI-tekstene etter.
        skriv(
            f"Fila for forsøket kunne ikke skrives i {data_katalog.name}/ ({type(feil).__name__}). "
            f"{resultat.kall_brukt} kall er brukt, og ingenting er lagret."
        )
        return PROEV_INDEKSEN_IGJEN
    skriv(f"\nLagret {fil.name} i {data_katalog.name}/")
    skriv(f"API-kall brukt: {resultat.kall_brukt}")
    if indeks.symbol not in resultat.serier:
        skriv(f"{navn} feilet i hentingen ({resultat.feil[indeks.symbol]}).")
        return PROEV_INDEKSEN_IGJEN
    if not skriv_indeksen_til_basen(
        base_sti, serie_fra_eodhd(resultat.serier[indeks.symbol]), hentet_tid, fil, skriv, indeks
    ):
        return PROEV_INDEKSEN_IGJEN
    if indeksen_mangler(base_sti, dato, indeks):
        skriv(f"Svaret har ikke {indeks.navn.lower()} for børsdagen {dato.isoformat()} (FR-402).")
        return PROEV_INDEKSEN_IGJEN
    return ""


def _lista_for_fila(base_sti: Path, hentet: datetime) -> tuple[Aksje, ...]:
    """Lista innlesingen skriver for - story 2.23 (G5 i kodegjennomgangen av v1).

    Aksjene i lista i basen paa boersdagen fila gjelder. Boersdagen regnes av
    hentet i fila, som kjoer regner den av oeyeblikket: siste boersdag paa
    eller foer norsk dato. Basen leses som i hentingen (lista_fra_basen):
    uten migrering og skrivebeskyttet, og finnes den ikke, eller kan den ikke
    leses, er lista AKSJEUNIVERS, som foer 2.23. Ligger hentet foer
    boerskalenderen begynner, kan boersdagen ikke slaas opp, og lista er
    ogsaa da AKSJEUNIVERS. Ingen kall og ingen noekkel."""
    try:
        dato = innevaerende_boersdag(norsk_dato(hentet))
    except UtenforKalenderen:
        return AKSJEUNIVERS
    return lista_fra_basen(base_sti, dato)


def les_inn(fil: Path, base_sti: Path, skriv: Callable[[str], None] = print) -> None:
    """Et oeyeblikksbilde som finnes, inn i basen uten kall - story 2.1b.

    Leser fila med SnapshotKilde og SnapshotLeser, og hentet kommer fra fila.
    Gaar samme vei som hentingen (skriv_til_basen), skriver bare kurs og
    kursserie, leser ingen noekkel og gjoer ingen kall. Skriver ingen kurser
    ut, bare antall serier, symbolene og datoene (regel 16).

    Avslutter med kode 1 hvis fila ikke kan leses, hvis hentet i fila ikke
    kan leses (da aapnes ikke basen), eller hvis ikke alt ble skrevet til
    basen. En serie som ikke kan leses, nevnes, de andre skrives, og
    kjoeringen ender med kode 1.

    Story 3.4: nekter en demobase foer fila leses.

    Story 2.23 (G5 i kodegjennomgangen av v1): lista er den i basen for
    boersdagen fila gjelder (_lista_for_fila), ikke de 15, saa en egen aksje
    som sto i lista den dagen, leses inn, og raadet i _basen_feilet virker
    for den. En aksje som ikke sto i lista den dagen, avvises som foer.
    """
    nekt_demobase(base_sti, skriv)
    fil = Path(fil)
    try:
        kilde = SnapshotKilde.fra_fil(fil)
    except (OSError, ValueError, AttributeError) as feil:
        skriv(f"{fil} kan ikke leses: {type(feil).__name__}. Ingenting er lest inn.")
        sys.exit(1)

    # Samme regel som SnapshotLeser: uten en hentet som kan leses, er hele
    # oeyeblikksbildet manglende, og da sies aarsaken foer noe annet.
    hentet = _hentet_fra_tekst(kilde.hentet)
    if hentet is None:
        skriv(f"hentet i fila {fil.name} kan ikke leses. Ingenting er lest inn.")
        sys.exit(1)

    leser = SnapshotLeser(kilde)
    symboler = list(kilde.serier) if isinstance(kilde.serier, dict) else []
    serier: dict[str, list[Kursrad]] = {}
    alt_lest = True
    for symbol in symboler:
        rader = leser.serie(symbol)
        if rader:
            serier[symbol] = rader
        else:
            skriv(f"  {symbol}: serien i fila kan ikke leses, hoppet over")
            alt_lest = False
    if not serier:
        skriv(f"{fil.name} har ingen serie som kan leses inn. Ingenting er lest inn.")
        sys.exit(1)

    skriv(f"Leser inn {len(serier)} serier fra {fil.name}, hentet {hentet.isoformat()}.")
    for symbol, rader in serier.items():
        skriv(f"  {symbol}: {len(rader)} dager, {rader[0].dato.isoformat()} til {rader[-1].dato.isoformat()}")
    skrevne = skriv_til_basen(base_sti, serier, hentet, fil, skriv, _lista_for_fila(base_sti, hentet))
    if skrevne:
        # Story 9.15 (D4): innlesingen regner ikke selv (spoersmaal 6 i 2.17).
        skriv(
            "Innlesingen skriver ingen vurderinger (AD-7). Børsdagene før inneværende børsdag uten rad i "
            "vurdering får signalet regnet i ettertid ved neste henting, uten KI-tekst, for aksjene i lista "
            "som har nok kurser i basen til og med dagen (story 2.17)."
        )
    if skrevne is None or skrevne != set(serier) or not alt_lest:
        sys.exit(1)


def ettertid_kommando(
    base_sti: Path, klokke: Callable[[], datetime], *, slett: bool, skriv: Callable[[str], None] = print
) -> int:
    """--regn-ettertid-paa-nytt og --slett-ettertid - story 2.17.

    Roerer bare radene i ettertid, gjoer ingen kall og leser ingen noekkel.
    Nekter en demobase, som hentingen (demoen lages paa nytt med
    demokommandoen). Gir utgangskoden: 0 naar det gikk, 1 ellers."""
    nekt_demobase(base_sti, skriv)
    if not Path(base_sti).is_file():
        skriv(f"Basen {base_sti} finnes ikke. Ingenting å regne. 0 kall brukt.")
        return 1
    if not slett:
        return 0 if regn_signalet_i_ettertid(base_sti, klokke, skriv, paa_nytt=True) is not None else 1
    try:
        tilkobling = aapne_base(base_sti)
        try:
            slettet = SqliteEttertidslager(tilkobling, klokke, ()).slett()
        finally:
            tilkobling.close()
    except BASEFEIL as feil:
        skriv(f"Radene i ettertid kunne ikke slettes ({type(feil).__name__}). Ingenting er endret.")
        return 1
    skriv(
        f"Slettet {slettet} rader regnet i ettertid. Kveldsradene er ikke rørt. Neste henting regner "
        "dem på nytt for aksjene i lista (story 2.17). 0 kall brukt."
    )
    return 0


def main(argv: list[str] | None = None) -> None:
    """Uten flagg: en henting. Med --les-inn <fil>: innlesing uten kall.
    Med --uten-tidskontroll: en henting paa en boersdag foer TIDSGRENSE, kl.
    22:00 (story 2.3). Det gamle navnet, --hent-foer-kl-22, godtas ikke
    lenger. Noekkelen gaar til kjoer som funksjon og leses etter filvakten.
    Med --maal-omsetning: maalingen av omsetning (story 2.13, omsetning.py),
    med koden derfra.

    Stiene slaas opp her, naar main kalles (story 2.1b), saa fixturen i
    tests/conftest.py flytter dem.
    """
    parser = argparse.ArgumentParser(description="Henter sluttkurser fra EODHD.", allow_abbrev=False)
    parser.add_argument(
        "--les-inn",
        metavar="FIL",
        type=Path,
        help="les et øyeblikksbilde som finnes, inn i basen, uten API-kall",
    )
    parser.add_argument(
        "--uten-tidskontroll",
        action="store_true",
        help=(
            f"hent på en børsdag før kl. {_grensen()} i Oslo (story 2.3). Har "
            "API-et ikke dagens kurs ennå, låser fila dagen, og kveldens "
            "henting stopper ved filvakten"
        ),
    )
    parser.add_argument(
        "--maal-omsetning",
        action="store_true",
        help=(
            "mål omsetningen for de neste aksjene i lista over Oslo Børs med kallene som er igjen "
            "av dagens, etter hentingen (story 2.13). Bruker aldri bonuskvoten"
        ),
    )
    parser.add_argument(
        "--med-bonuskvoten",
        action="store_true",
        help=(
            "sammen med --maal-omsetning: mål bare aksjene uten en måling i basen, med kallene som er igjen "
            "av dagens og så bonuskvoten, og stopp før den er under 200 (story 2.13b, for kjøringen 10.11)"
        ),
    )
    parser.add_argument(
        "--regn-ettertid-paa-nytt",
        action="store_true",
        help=(
            "slett radene med signalet regnet i ettertid og regn dem på nytt med kursene i basen, "
            "uten API-kall. Kveldsradene røres ikke (story 2.17)"
        ),
    )
    parser.add_argument(
        "--slett-ettertid",
        action="store_true",
        help="slett radene med signalet regnet i ettertid, uten API-kall. Kveldsradene røres ikke (story 2.17)",
    )
    parser.add_argument(
        "--les-boerslista",
        action="store_true",
        help=(
            "les den nyeste lista over aksjene på Oslo Børs (data/db/boerslista/ eller data/proever/) inn i "
            "basen, uten API-kall, så aksjer kan velges på siden (story 2.12 og 8.46)"
        ),
    )
    parser.add_argument(
        "--hent-boerslista",
        action="store_true",
        help=(
            "hent lista over aksjene på Oslo Børs på nytt med 1 kall, lagre den i data/db/boerslista/ og les "
            "den inn. Bare kall som er igjen av dagens, aldri bonuskvoten, og på en børsdag bare med minst "
            f"{KALL_FOER_LISTA_PAA_EN_BOERSDAG} kall igjen (story 2.29)"
        ),
    )
    parser.add_argument(
        "--sjekk-noekkel",
        action="store_true",
        help=(
            "sjekk nøkkelen i EODHD_API_KEY i miljøet med /api/user, som er gratis, uten henting. "
            f"Kode 0: godtatt, {KODE_NOEKKEL_AVVIST}: avvist, {KODE_NOEKKEL_USJEKKET}: kunne ikke sjekkes (story 8.47)"
        ),
    )
    argumenter = parser.parse_args(argv)
    if argumenter.sjekk_noekkel:
        andre = (
            argumenter.les_inn is not None,
            argumenter.uten_tidskontroll,
            argumenter.maal_omsetning,
            argumenter.med_bonuskvoten,
            argumenter.regn_ettertid_paa_nytt,
            argumenter.slett_ettertid,
            argumenter.les_boerslista,
            argumenter.hent_boerslista,
        )
        if any(andre):
            parser.error("--sjekk-noekkel kan ikke kombineres med andre valg")
        # Bare miljoeet, ikke .env: vinduet gir noekkelen som ikke er lagret.
        sys.exit(
            sjekk_noekkel(
                os.environ.get("EODHD_API_KEY", "").strip(),
                lambda nokkel: hent_kvote(nokkel, tidsfrist=SJEKK_TIDSFRIST),
            )
        )
    if argumenter.med_bonuskvoten and not argumenter.maal_omsetning:
        parser.error("--med-bonuskvoten gjelder bare sammen med --maal-omsetning")
    if argumenter.regn_ettertid_paa_nytt or argumenter.slett_ettertid:
        # Story 2.17: bare radene i ettertid, uten kall og uten noekkel.
        andre = (
            argumenter.les_inn is not None,
            argumenter.uten_tidskontroll,
            argumenter.maal_omsetning,
            argumenter.les_boerslista,
            argumenter.hent_boerslista,
            argumenter.regn_ettertid_paa_nytt and argumenter.slett_ettertid,
        )
        if any(andre):
            parser.error("--regn-ettertid-paa-nytt og --slett-ettertid kan ikke kombineres med andre valg")
        sys.exit(ettertid_kommando(lagring_sqlite.BASE_STI, naa, slett=argumenter.slett_ettertid))
    if argumenter.hent_boerslista:
        # Story 2.29, del a: ett kall, uten kurshentingen.
        andre = (
            argumenter.les_inn is not None,
            argumenter.uten_tidskontroll,
            argumenter.maal_omsetning,
            argumenter.les_boerslista,
        )
        if any(andre):
            parser.error("--hent-boerslista kan ikke kombineres med andre valg")
        sys.exit(
            hent_boerslista_kommando(
                lagring_sqlite.BASE_STI,
                boerslista.mappene(lagring_fil.DATA_KATALOG),
                hent_api_nokkel,
                hent_boerslista,
                hent_kvote,
                naa,
            )
        )
    if argumenter.les_boerslista:
        # Story 2.12, spørsmål 2: ingen kall. Story 8.46: den nyeste lista
        # under data/, også fila fra malinger.md §40.
        les_boerslista(lagring_sqlite.BASE_STI, boerslista.listefil(boerslista.mappene(lagring_fil.DATA_KATALOG)))
        return
    if argumenter.maal_omsetning:
        # Story 2.13: et eget valg. omsetning.py importerer fra denne fila og
        # importeres derfor her. Nettfunksjonene gis inn herfra (AD-2).
        if argumenter.les_inn is not None or argumenter.uten_tidskontroll:
            parser.error("--maal-omsetning kan ikke kombineres med --les-inn eller --uten-tidskontroll")
        import omsetning

        sys.exit(
            omsetning.maal_omsetning(
                lagring_fil.RAA_KATALOG,
                lagring_sqlite.BASE_STI,
                boerslista.listefil(boerslista.mappene(lagring_fil.DATA_KATALOG)),
                hent_api_nokkel,
                hent=hent_ett_symbol,
                les_kvote=hent_kvote,
                klokke=naa,
                med_bonus=argumenter.med_bonuskvoten,
            )
        )
    if argumenter.les_inn is not None:
        les_inn(argumenter.les_inn, lagring_sqlite.BASE_STI)
        return
    # Story 10.2: tjenesten fra OSE_KI_TJENESTE (svar 5), lest foer kjoeringen.
    modell = modell_fra_miljoeet(PROSJEKTROT / ".env", os.environ)
    kjoer(
        lagring_fil.RAA_KATALOG,
        lagring_sqlite.BASE_STI,
        naa(),
        hent_api_nokkel,
        klokke=naa,
        uten_tidskontroll=argumenter.uten_tidskontroll,
        les_kvote=hent_kvote,
        modell=modell,
        # Story 8.46: lista over Oslo Boers naar tabellen boersliste er tom.
        hent_liste=hent_boerslista,
        listemapper=boerslista.mappene(lagring_fil.DATA_KATALOG),
    )


if __name__ == "__main__":
    main()
