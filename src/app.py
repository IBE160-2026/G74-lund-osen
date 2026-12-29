"""Markedsoversikten for OSE Signal.

Leser kursene fra basen i data/db/ose.db (story 2.2). Denne filen gjoer
aldri API-kall, saa en nettleseroppdatering kan ikke bruke av kvoten. Nye
kurser hentes med hentekommandoen, den andre inngangen mot samme kodebase:
HENTEKOMMANDO under (FR-401, AD-10).

Alt av regning ligger i markedsoversikt.py og aksjedetalj.py, og de leser
Kursrad gjennom Kursleser (AD-3, AD-19). Denne fila gir dem SqliteKurslager
paa forespoerselens tilkobling og sender resultatet til malen.
Tidsstemplene er sist_hentet per symbol fra Kursleser, i UTC, og blir norsk
tid foerst i malen (filteret norsk_tid, AD-20). Sidens tidsstempel er det
eldste blant radene som vises (story 1.4c).

Basen (story 2.2): foerste forespoersel i en prosess mot en gitt BASE_STI
kjoerer migrer() en gang, gjennom aapne_base, under en laas. Det virker likt
med python src/app.py, flask run og en WSGI-server, og ingen import av
modulen roerer basen. Hver forespoersel aapner sin egen tilkobling uten
migrering og lukker den naar forespoerselen er ferdig, fordi en
sqlite3-tilkobling ikke kan deles mellom traadene Flask kjoerer forespoerslene
i. Kan basen ikke aapnes eller leses, svarer siden 503 med feiltypen, uten
stier. Bare de to rutene roerer basen.
"""

import hashlib
import logging
import os
import re
import secrets
import sqlite3
import sys
import threading
import unicodedata
from collections import Counter, OrderedDict
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta, timezone
from functools import partial
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote_plus, urlencode, urlsplit

from dotenv import dotenv_values
from flask import Flask, abort, g, redirect, render_template, request

import boersdag
import boerslista
import ferdige_lister
import innstillinger
import kvotefil
import lagring_sqlite
import valg
from aksjedetalj import bygg_dagen, bygg_detalj, normaliser_symbol
from boersdag import UtenforKalenderen, forrige_boersdag, innevaerende_boersdag, norsk_dato
from boersometer import (
    BRANSJER,
    GRENSE_STERK,
    UTEN_DATA,
    UTEN_SETNING,
    annen_grunn_i_kartet,
    bygg_boersometer,
    bygg_rute,
    dagen_foer,
    indeks_for_dagen,
    kart,
    skalagrenser,
    trinnforklaringer,
    vis_dagen_foer,
)
from boersometer import (
    med_perioden as rute_med_perioden,
)
from boersometer import (
    overskriften as boersometerets_overskrift,
)
from dagene import foerste_dag_i_rekka, lag_dagsbilde, setning_om_dagene, setning_om_samme_dag, tell_dagene
from dagsgrunnlag import dagsgrunnlag, min_liste_linje, vanlig_fra
from demo import DEMOKOMMANDO, DEMOKOMMANDO_DOCKER, STARTDAG, gammel_demobase
from etterpaa import bygg_kortet
from graf import LAPPBREDDE, LAPPHOYDE, bygg_graf
from historikk import (
    PARAMETER,
    Maaned,
    adresse,
    alle_sjekkene_det_siste_aaret,
    bygg_maaned,
    foerste_signal,
    kod_ledd,
    les_maaned,
    maanedsnavn,
    perioden,
)
from hjelpetekster import (
    ANTALL_SJEKKER,
    DEMO_FOR_HAAND,
    RESERVE_I_HJELPEN,
    UTEN_KURSER_HVORFOR,
    Hjelp,
    hjelpetekster,
)
from hovedindeks import Hovedindeksvisning, bygg_hovedindeks, er_bedre, valgt_indeks
from investorsider import demoside, eodhd_demoside
from justeringsdager import justeringsdager
from ki_oppsett import aksjens_oppsett, dagens_oppsett, en_annen, min_liste_oppsett
from ki_visning import (
    AV,
    DAGEN_AV,
    DAGEN_MODELLEN_ER_KLAR,
    DAGEN_MODELLEN_ER_KLAR_SENERE,
    DAGEN_UTEN,
    DAGEN_UTEN_MODELL,
    INGEN_I_DEMOEN,
    INGEN_MODELL,
    INGEN_RAD,
    KAPSEL,
    MERKE_FOR_HAAND,
    MERKE_RESERVE,
    MODELL_KLAR_FIL,
    MODELLEN_ER_KLAR,
    MODELLEN_ER_KLAR_SENERE,
    PAA,
    PERIODEN_UTEN,
    UKJENT,
    KIVisning,
    bygg_dagsvisning,
    bygg_ki_visning,
    ki_paa,
    ki_tekst,
    prikkede_tall,
)
from kilogg import Emne, UgyldigKIRad
from kursdata import Aksje, Kursleser, investorside, visningsnavn
from lagring_sqlite import (
    DEMOMERKE,
    SqliteIndekslager,
    SqliteKILogg,
    SqliteKurslager,
    SqliteMinlistelager,
    SqliteNotatlager,
    SqliteOversiktsleser,
    SqliteVurderingslager,
    aapne_base,
    andre_aksjer_har_ki_rad,
    bilde_av_forrige_dag,
    demo_sti,
    foerste_signaldag,
    har_kurser,
    les_merket,
)
from markedsoversikt import (
    RETNINGSVISNING,
    UTEN_DATA_TEKST,
    Kallgrunnlag,
    Sortering,
    antall_vurdert,
    bygg_oversikt,
    bygg_rad_for_dag,
    bygg_sammenligning,
    del_i_to,
    egne_dager,
    eldre_enn_nyeste,
    grensen_som_tekst,
    har_kurs,
    ingen_skilte_seg_ut,
    kallene_er_brukt_tekst,
    kallene_tekst,
    kursene_kommer_tekst,
    maalte_aksjer,
    med_perioden,
    neste_henting_tekst,
    neste_orden,
    norsk_tid,
    oensket_hentes_tekst,
    oppdatert,
    periodeendring,
    rader_som_venter,
    rader_uten_data,
    sidens_tidsstempel,
    sorter,
    sorter_fr102,
)
from migrering import MigrasjonsFeil
from minliste import UkjentAksje
from notater import MAKS_TEGN, HarKort, LikTekst, Notat, Notatlinje, UgyldigNotat, starten
from omvisning import SLIK_LESER, Eksempel, brikke, eksempel_fra, grafmerke, hopp, omvisningen
from oversiktsdata import Oversiktsleser
from perioder import (
    AKSEMERKER,
    MAANEDSNAVN,
    OVERSKRIFT,
    PERIODENE,
    SISTE,
    VELG,
    Valg,
    dagen_i_feltet,
    foerste_kursdag,
    graftittel,
    knappene,
    les_valg,
    pilene,
    startdag,
)
from perioder import BOERSOMETERET as BOERSOMETER_VALG
from perioder import MIN_LISTE as MIN_LISTE_VALG
from perioder import OVERSIKTEN as OVERSIKTEN_VALG
from signalberegning import BLANDET, STANDARD, nodvendige_dager
from tallformat import avrundet, dato, kort_dag, med_og, tall, ukedag
from vurderingsdata import Grunn, Vurdering, i_ettertid

# Kommandoen den tomme siden ber brukeren kjoere. Den staar ogsaa i README, og
# en test krever at de to er like (story 3.3). Kommer kommandoen for Docker i
# 3.1, endres bare denne og README. Rettet 2026-10-09 (3.3): kommandoen for
# Docker kom i 3.3, som HENTEKOMMANDO_DOCKER under.
HENTEKOMMANDO = "uv run python src/fetch_prices.py"

# Story 3.3, gruppens svar 09.10 kl. 23:13: en konstant for hver maate aa
# kjoere paa. Dockerfile setter OSE_I_DOCKER=1, og da viser den tomme siden
# kommandoen for Docker. README har begge, og en test holder dem like.
HENTEKOMMANDO_DOCKER = "docker compose run --rm hent"
I_DOCKER = "OSE_I_DOCKER"


# Story 3.4 (FR-411): bryteren som velger demobasen. Med OSE_DEMO=1, eller
# --demo til python src/app.py, aapner webserveren demo.db ved siden av
# ose.db, og den lager den aldri selv. «Eksempeltall» paa sidene avgjoeres
# av merket i basen, ikke av bryteren.
I_DEMO = "OSE_DEMO"

# Gjennomgangen av 9.34, BL6: tjenesten hentingen bruker, og .env den leser
# (fetch_prices.py og ki_tekst.ki_innstillinger).
KI_TJENESTE = "OSE_KI_TJENESTE"
ENV_FIL = Path(__file__).resolve().parent.parent / ".env"


def demo_paa() -> bool:
    """Om bryteren er paa, lest fra miljoeet (AD-12)."""
    return os.environ.get(I_DEMO) == "1"


def les_flagg(argv: list[str]) -> None:
    """--demo setter bryteren, saa kommandoen er lik i PowerShell og bash."""
    if "--demo" in argv:
        os.environ[I_DEMO] = "1"


def modellen_er_klar() -> bool:
    """Story 9.34 (gruppens svar 09.12 kl. 21:08, steg 2): startskriptet
    skriver data/ki-modell-klar naar Gemma er hentet eller en egen noekkel er
    lagret. Bare lesing av om fila finnes, ved siden av db/, uten nettverk
    (AD-8) og uten aa importere en modell.

    Gjennomgangen av 9.34, BL6: staar OSE_KI_TJENESTE=av i miljoeet eller i
    .env, lager hentingen ingen tekst, og merket teller ikke. Miljoeet foerst,
    saa .env, som ki_innstillinger i ki_tekst.py, som webserveren ikke
    importerer (AD-10). .env leses bare naar merket finnes."""
    if not (Path(lagring_sqlite.BASE_STI).parent.parent / MODELL_KLAR_FIL).is_file():
        return False
    tjeneste = os.environ.get(KI_TJENESTE)
    if tjeneste is None and ENV_FIL.is_file():
        tjeneste = dotenv_values(ENV_FIL).get(KI_TJENESTE)
    return (tjeneste or "").strip().lower() != "av"


def kan_faa_teksten(dag: date) -> bool:
    """Gruppens svar 10.12 kl. 11:40 (T1 i gjennomgangen av 9.34): KI-tekst
    kan bare lages for inneværende børsdag (AD-7), som skrivbar() i
    ki_tekst.py. Er dag en eldre dag, kommer teksten aldri, og siden sier
    at den lages fra neste henting etter kl. 22, ikke for denne dagen."""
    return _innevaerende(idag()) == dag


def _base_sti() -> Path:
    """Basen bryteren velger: demo.db eller den ekte ose.db."""
    return Path(demo_sti() if demo_paa() else lagring_sqlite.BASE_STI).resolve()


def hentekommando() -> str:
    """Kommandoen for maaten appen kjoerer paa, lest fra miljoeet (AD-10, AD-12)."""
    return HENTEKOMMANDO_DOCKER if os.environ.get(I_DOCKER) == "1" else HENTEKOMMANDO


def demokommando() -> str:
    """Kommandoen som lager demobasen, valgt som hentekommandoen (story 3.4, ECH7)."""
    return DEMOKOMMANDO_DOCKER if os.environ.get(I_DOCKER) == "1" else DEMOKOMMANDO


# Feil som betyr at basen ikke kan aapnes eller migreres, som BASEFEIL i
# hentingen. Siden svarer da 503 med grunnen i stedet for en traceback.
BASEFEIL = (sqlite3.Error, OSError, MigrasjonsFeil, RuntimeError)


def waitress_bare_feil() -> None:
    """Story 8.47 (gruppens svar 14.12 kl. 01:08): vinduet på Windows viser
    ikke adressen webserveren lytter på. waitress-serve setter loggeren
    «waitress» til INFO før den importerer app:app, og skriver så «Serving on
    http://127.0.0.1:8000». Med OSE_WAITRESS_BARE_FEIL=1, som start.ps1
    setter, viser den bare advarsler og feil. Docker og start.sh setter den
    ikke, og der står linja som før."""
    if os.environ.get("OSE_WAITRESS_BARE_FEIL") == "1":
        logging.getLogger("waitress").setLevel(logging.WARNING)


waitress_bare_feil()

app = Flask(__name__)
# Story 2.7a: all stilen paa sidene, lenket fra _ramme.html.
STILARK = Path(app.static_folder) / "stil.css"
# Story 8.0f: skriptet som gjoer hjelpen ved «?» til ett fast felt.
HJELPESKRIPT = Path(app.static_folder) / "hjelp.js"
# Story 8.0c: datoene og tidspunktene med aar bare naar aaret er et annet
# enn i dag. I dag kommer fra idag(), saa testene styrer det.
app.jinja_env.filters["norsk_tid"] = lambda tid: norsk_tid(tid, idag().year)
app.jinja_env.filters["dato"] = lambda dag: dato(dag, idag().year)
# Regel 21: tallene formateres ett sted, ikke med "%.2f" i malene (story 8.0).
app.jinja_env.filters["tall"] = tall
# Story 2.9: tallet slik det vises, til fargen ved endringen for indeksen.
app.jinja_env.filters["avrundet"] = avrundet
# Story 8.0e: ukedagen i overskriften og navnene i linja om «3 av 3».
app.jinja_env.filters["ukedag"] = ukedag
# Story 8.54 (d): «(tor 17.12)» etter endringen for en rad med eldre dag.
app.jinja_env.filters["kort_dag"] = kort_dag
# Story 8.37b: grensen for et notat og en linje, for feltet «Legg til» i kortet.
app.jinja_env.globals["notat_maks"] = MAKS_TEGN
# Story 8.55: de første ordene i en linje, i navnet på «Slett linja».
app.jinja_env.filters["starten"] = starten
app.jinja_env.filters["med_og"] = med_og
# Story 8.2b, c (U67): tallene i en KI-tekst som vises, med prikket strek.
app.jinja_env.filters["prikkede_tall"] = prikkede_tall
# Story 8.20a (U88): og navnene paa sjekkene med fet skrift.
app.jinja_env.filters["ki_tekst"] = ki_tekst
# Story 8.38 (AK33-AK37): KI-oppsettet, når hver setning er en fast form.
app.jinja_env.filters["dagens_oppsett"] = dagens_oppsett
app.jinja_env.filters["aksjens_oppsett"] = aksjens_oppsett
app.jinja_env.filters["min_liste_oppsett"] = min_liste_oppsett
# Gruppens svar 10.12 kl. 11:40 på spørsmål 45 (ECH6): «og 1 annen» også i
# teksten om dagen som står som før.
app.jinja_env.filters["en_annen"] = en_annen
# Story 2.7b: «oktober 2026» ved pilene i historikken.
app.jinja_env.filters["maanedsnavn"] = maanedsnavn
# Story 8.15: retningen et klikk på en kolonne gir.
app.jinja_env.globals["neste_orden"] = neste_orden
# Story 8.20a (del B): dagen i datofeltet og pilene ved den.
app.jinja_env.globals["dagen_i_feltet"] = dagen_i_feltet
app.jinja_env.globals["pilene"] = pilene
# Story 8.42, tillegg D: merkene fra grafen og de grå brikkene T, B og I i
# «Mer om grafen», de samme som i steg 15 og 16 i omvisningen.
app.jinja_env.globals["linjemerke"] = grafmerke
app.jinja_env.globals["graa_brikke"] = lambda bokstav: brikke(bokstav, None)
# Story 8.20a (del C): størrelsen på lappen ved musepekeren i grafen.
app.jinja_env.globals["lappbredde"] = LAPPBREDDE
app.jinja_env.globals["lapphoyde"] = LAPPHOYDE


def soeylestyrke(endring: float) -> str:
    """«sterk» fra GRENSE_STERK opp eller ned, slik endringen vises, ellers
    «lys». Gruppens svar 04.11 kl. 09:58: søylene under hovedindeksen er
    mørke fra samme grense som børsometeret (designregler §5, rettet
    04.11)."""
    return "sterk" if abs(avrundet(endring, "endring")) >= GRENSE_STERK else "lys"


app.jinja_env.filters["soeylestyrke"] = soeylestyrke
app.jinja_env.globals["soeylegrense"] = tall(GRENSE_STERK, "grense")
# Story 8.26 (tillegg 8): ordene og forklaringen for en aksje uten kurser,
# likt på alle sidene.
app.jinja_env.globals["uten_data_tekst"] = UTEN_DATA_TEKST
app.jinja_env.globals["uten_data_kort"] = UTEN_DATA
app.jinja_env.globals["uten_kurser_hvorfor"] = UTEN_KURSER_HVORFOR
# Story 8.26 (tillegg 3): beskjeden når appen følger så mange aksjer den kan.
app.jinja_env.globals["full_tekst"] = valg.FULL
# Story 8.35 (gruppens svar 07.12 kl. 20:55, spørsmål 2): setningen hjelpen
# bak «?» ved «Børsdagen kort fortalt» har i demoen, den samme som steget i
# omvisningen. Gruppens svar 07.12 kl. 23:17 (spørsmål 12): også hjelpen bak
# «?» ved «Signalet forklart» på aksjesiden, men ikke steget om den delen.
app.jinja_env.globals["demo_for_haand"] = DEMO_FOR_HAAND
# Story 4.4 (gruppens svar 20.12 kl. 18:55, d): setningen om reserveteksten i
# de samme to hjelpevinduene, bare i den ekte versjonen.
app.jinja_env.globals["reserve_i_hjelpen"] = RESERVE_I_HJELPEN
# Story 8.42 (AK3): året børskalenderen begynner, lest når linja om grensen
# bakover lages, så linja følger kalenderen.
app.jinja_env.globals["foerste_aar"] = lambda: boersdag.FOERSTE_AAR
# Story 8.42 (AK1): de fire retningene i forklaringen over kalenderen.
app.jinja_env.globals["retningene"] = tuple(RETNINGSVISNING.values())
# Story 8.35: i demoen har bare de 15 en side i investorsider.py, så boblen
# på aksjesiden står bare for dem (_investorboble.html).
app.jinja_env.globals["har_demoside"] = lambda symbol: demoside(symbol) is not None
# Story 8.35: merket på en eksempeltekst skrevet for hånd i demoen.
app.jinja_env.globals["merke_for_haand"] = MERKE_FOR_HAAND
# Story 4.4: merket rett under reserveteksten, laget av appen etter faste regler.
app.jinja_env.globals["merke_reserve"] = MERKE_RESERVE
# Story 8.26 (tillegg 3): ønsket om å følge. Eget navn, fordi oversikten har
# en parameter som heter valg.
ONSKE_FOLG = valg.FOLG
# Story 8.0d: «Oppdatert tirsdag 13.10 kl. 22.15» i stripa, i norsk tid.
app.jinja_env.filters["oppdatert"] = lambda tid: oppdatert(tid, idag().year)


def _neste_henting(kursdag: date) -> str | None:
    """Story 8.19 (U60): bak «Oppdatert …», naar nye kurser tidligst kan
    hentes, med klokka sidene bruker. kursdag er kursdag_felles fra
    _oppdatert_overalt (spoersmaal 10). Bare den ekte versjonen viser det
    (_ramme.html), fordi demoen ikke henter."""
    try:
        return neste_henting_tekst(kursdag, naa(), g.get("kallgrunnlag"))
    except ValueError:
        return None


app.jinja_env.filters["neste_henting"] = _neste_henting
# Story 9.25 (E2, gruppens svar 22.11 kl. 18:23): «kl. 22» i malene regnes
# av TIDSGRENSE ved hver visning, som i stripa, og står ikke skrevet inn.
app.jinja_env.globals["tidsgrense"] = grensen_som_tekst


def _oensket_hentes() -> str:
    """Story 9.27 (spørsmål 3 i 9.25, gruppens svar 23.11 kl. 14:49 og
    22:25): når hentingen tidligst tar et ønske, i statusene i «Dine egne
    aksjer» og «Følg en aksje», på aksjesiden, i merknaden i Min liste og i
    «Er du sikker?», regnet av klokka sidene bruker. På en børsdag står «i
    kveld» til kl. 23:45 (story 2.28 del 2), og ellers neste børsdag. Demoen henter aldri, og
    boksen under statusen sier det, så der står «i kveld» fast, og bildene
    er like fra dag til dag (svaret på spørsmål 3 i 9.27)."""
    if g.get("eksempeltall"):
        return f"i kveld etter {grensen_som_tekst()}"
    return oensket_hentes_tekst(naa())


app.jinja_env.globals["oensket_hentes"] = _oensket_hentes


def _tatt_inn_uten_kurser() -> dict[str, str]:
    """Story 9.28 (AA1 i 9.27, gruppens svar 23.11 kl. 23:27): de egne
    aksjene som er tatt inn uten kurser og ikke er forsøkt hentet
    (valg.ikke_forsoekt), med når kursene kommer, for statusen under «Dine
    egne aksjer», «?» ved «Oppdatert» og siden for aksjen. Tom når basen ikke
    har tabellene fra 0010, eller ikke kan leses: da står tekstene som før.
    Bare lesing."""
    # Gjennomgangen (BH1): regnet én gang per forespørsel, med én klokke.
    if "tatt_inn_uten_kurser" not in g:
        g.tatt_inn_uten_kurser = {}
        lager = _valglager()
        if lager is not None:
            try:
                # Gjennomgangen (BH2): en aksje som skal fjernes, hentes aldri,
                # så den sier «Fjernes …» og ikke at kursene kommer.
                fjernes = {o.symbol for o in lager.ventende() if o.handling == valg.FJERN}
                naa_ = naa()
                g.tatt_inn_uten_kurser = {
                    symbol: kursene_kommer_tekst(inn, naa_)
                    for symbol, inn in valg.ikke_forsoekt(g.tilkobling).items()
                    if symbol not in fjernes
                }
            except (sqlite3.Error, ValueError):
                g.tatt_inn_uten_kurser = {}
    return g.tatt_inn_uten_kurser


def naa() -> datetime:
    """Klokka sidene regner dagens dato av, i UTC (AD-20). Egen funksjon, saa
    testene kan stille den."""
    return datetime.now(timezone.utc)


def idag() -> date:
    """Dagens dato i Oslo, som tilstand() maaler datoen til nyeste kurs mot."""
    return norsk_dato(naa())


_migrerte: set[Path] = set()
_migrerings_laas = threading.Lock()


def _migrer_en_gang(sti: Path) -> None:
    """migrer() en gang per prosess og per base, gjennom aapne_base.

    Lager basen hvis den mangler, som hentingen gjoer. Feiler det, blir ikke
    stien merket, saa neste forespoersel proever igjen.
    """
    with _migrerings_laas:
        if sti in _migrerte:
            return
        aapne_base(sti).close()
        _migrerte.add(sti)


# Rutene som leser basen. Andre forespoersler (404, statiske filer) roerer den
# ikke. Story 8.3: Min liste og merkingen, som var den eneste ruta som skrev;
# fra 2.12, 8.10 og 8.10b skriver ogsaa oensket, innstillingene og bryteren.
# Story 3.4h: siden for et selskap i demoen leser demomerket i basen (PRAGMA
# application_id, DEMOMERKE), så den bare finnes i demoen. Rettet 2026-11-09
# (gjennomgangen av 3.4h, BH16): her sto «merket», som ogsaa er merkingen i
# Min liste, og at merkingen er den eneste ruta som skriver.
_RUTER_MED_BASE = {
    "markedsoversikt",
    "aksjedetalj",
    "min_liste",
    "merk",
    "boersometer",
    "demoselskap",
    # Story 8.26 (tillegg 12): siden for «Åpne eodhd.com» i demoen.
    "eodhd_demo",
    # Story 2.12: siden «Følg en aksje» og skjemaene for ønsket.
    "folg_side",
    # Tillegg 3 til 8.22: siden «Er du sikker?» før en ferdig liste.
    "ferdig_liste_side",
    # Story 8.10: «Innstillinger».
    "innstillinger_side",
    "lagre_innstilling",
    # Story 8.10b: bryteren ved KI-teksten skriver valget i basen.
    "ki_bryter",
    "folg",
    "fjern_egen",
    "angre",
    # Story 8.11: en ferdig liste.
    "bruk_ferdig_liste",
    # Story 8.21: «Mine notater» på aksjesiden.
    "skriv_notat",
    "slett_notat",
    # Story 8.27: et notat med aksjen valgt i panelet.
    "skriv_notat_valgt",
    # Story 8.37b: «Legg til» i notatkortet.
    "legg_til_linje",
    # Story 8.55: «Slett linja» og «Angre».
    "slett_linje",
    "angre_linje",
}

# Story 8.3: ruta som skriver merkingen. Bare den aapner en demobase for
# skriving, og bare tabellen min_liste skrives (AD-3, AD-10).
_SKRIVER = "merk"
# Story 2.12: rutene som skriver ønsket i oenske, og bare den tabellen (AD-3).
# Story 8.26 (tillegg 3, gjennomgangen VG7): «Følg» og «Angre» skriver også
# stjernen i min_liste, i samme transaksjon som ønsket (valg.py, 0013).
_SKRIVERE = frozenset((_SKRIVER, "folg", "fjern_egen", "angre", "bruk_ferdig_liste", "lagre_innstilling", "ki_bryter"))
# Story 8.21 (gruppens svar 10.11 kl. 14:32): rutene som skriver notatene, og
# bare tabellen notat (AD-3).
_SKRIVERE |= {"skriv_notat", "slett_notat"}
# Story 8.27 (del C): et notat fra panelet, med aksjen valgt der.
_SKRIVERE |= {"skriv_notat_valgt"}
# Story 8.37b (gruppens svar 07.12 kl. 10:49): «Legg til» skriver en linje i
# tabellen notatlinje fra 0017, og «Lagre og følg med» også stjernen i
# min_liste, i samme transaksjon som notatet.
_SKRIVERE |= {"legg_til_linje"}
# Story 8.55 (gruppens svar 28.12 kl. 12:20): «Slett linja» og «Angre» skriver
# bare tabellen notatlinje.
_SKRIVERE |= {"slett_linje", "angre_linje"}


def _basefeil(feil: BaseException) -> str:
    """Feiltypen, uten teksten, som kan inneholde stier paa maskinen."""
    return type(feil).__name__


@app.before_request
def _aapne_basen() -> None:
    """Migrer en gang, og aapne forespoerselens egen tilkobling.

    Mangler basefila etter at stien er migrert, for eksempel fordi den er
    slettet, glemmes stien, og migreringen proeves en gang til, som lager en
    tom base.
    """
    g.tilkobling = None
    g.basefeil = None
    g.demo_mangler = False
    g.demo_gammel = False
    g.eksempeltall = False
    if request.endpoint not in _RUTER_MED_BASE:
        return
    sti = _base_sti()
    if demo_paa():
        # Story 3.4: demobasen migreres og lages aldri av webserveren.
        # Mangler den, viser siden kommandoen som lager den.
        if not sti.is_file():
            g.demo_mangler = True
            return
        try:
            # Story 8.3: stjernen virker ogsaa i demoen. Bare merkingen
            # aapner demobasen for skriving, og den migreres fortsatt ikke.
            g.tilkobling = aapne_base(sti, kjoer_migrasjoner=False, skrivebeskyttet=request.endpoint not in _SKRIVERE)
            g.eksempeltall = les_merket(g.tilkobling) == DEMOMERKE
            # Story 3.4c: en demobase fra foer, med historikken fra 02.01,
            # vises ikke. Siden ber om at den lages paa nytt.
            if g.eksempeltall and gammel_demobase(g.tilkobling):
                g.tilkobling.close()
                g.tilkobling = None
                g.demo_mangler = g.demo_gammel = True
        except BASEFEIL as feil:
            g.basefeil = _basefeil(feil)
        return
    if lagring_sqlite.er_demobase(sti):
        # Gjennomgangen av PR 1 (BH6): en demobase der den ekte skal ligge,
        # migreres ikke. Den vises skrivebeskyttet, med «Eksempeltall».
        try:
            g.tilkobling = aapne_base(sti, kjoer_migrasjoner=False, skrivebeskyttet=request.endpoint not in _SKRIVERE)
            g.eksempeltall = True
            # Story 3.4c (gjennomgangen, BH1): en demobase fra foer vises ikke
            # her heller.
            if gammel_demobase(g.tilkobling):
                g.tilkobling.close()
                g.tilkobling = None
                g.demo_mangler = g.demo_gammel = True
        except BASEFEIL as feil:
            g.basefeil = _basefeil(feil)
        return
    try:
        _migrer_en_gang(sti)
        try:
            g.tilkobling = aapne_base(sti, kjoer_migrasjoner=False)
        except sqlite3.OperationalError:
            if sti.exists():
                raise
            with _migrerings_laas:
                _migrerte.discard(sti)
            _migrer_en_gang(sti)
            g.tilkobling = aapne_base(sti, kjoer_migrasjoner=False)
        # Merket avgjoer «Eksempeltall», ogsaa uten bryteren (FR-411).
        g.eksempeltall = les_merket(g.tilkobling) == DEMOMERKE
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)


# Story 8.0c: merket staar ett sted, ikke kopiert i tre maler, og demoen
# sier «Demoversjon.» foran det (tillegget 11.10).
# Story 8.38 (AK16, spørsmål 15): demostripa, uten ordet «Eksempeltall».
EKSEMPELTALL_MERKE = "Demoversjon: oppdiktede selskaper og kurser."
# Story 3.3i (U51): demolinja lenker til stegene for den ekte versjonen i
# README-en paa GitHub. Den staar bare i demoen, i samme blokk som merket.
EKTE_VERSJONEN_URL = "https://github.com/IBE160-2026/G74-lund-osen#den-ekte-versjonen"
# Story 3.7 (tillegg 1, spoersmaal 9): en dag uten KI-tekst i den ekte
# versjonen lenker til delen i installasjonen som sier hvordan den slaas paa.
# Appen viser ikke filene i docs/, saa lenken gaar til GitHub, som over.
KI_TEKSTEN_URL = "https://github.com/IBE160-2026/G74-lund-osen/blob/main/docs/installasjon.md#ki-teksten"

# Story 8.49 (gruppens svar 14.12 kl. 01:50, steg 2): linja nederst paa alle
# sidene, «Versjon 1 er ferdig.» (8.0c og 3.3k), er tatt bort, med UNDER_ARBEID
# og UNDER_ARBEID_TEKST. README-en beholder setningen i innledningen.


@app.context_processor
def _stilark():
    """Story 2.7a: adressen til stilarket, med de foerste 16 tegnene av sha256
    av fila. Regnes ved hver side, saa en endret fil gir ny adresse uten
    omstart, og nettleseren aldri bruker en gammel utgave. Kan fila ikke
    leses, staar lenken uten avtrykk, saa siden og feilsiden likevel vises
    (gjennomgangen, BH3). Story 8.0f: det samme for hjelpeskriptet, i
    _med_avtrykk."""
    return {"stilark": _med_avtrykk(STILARK), "hjelpeskript": _med_avtrykk(HJELPESKRIPT)}


def _med_avtrykk(fil: Path) -> str:
    """Adressen til en fil i src/static/ med avtrykket. Story 8.0f: ogsaa
    for hjelpeskriptet."""
    try:
        avtrykk = hashlib.sha256(fil.read_bytes()).hexdigest()[:16]
    except OSError:
        return f"/static/{fil.name}"
    return f"/static/{fil.name}?v={avtrykk}"


def demo_startdag() -> str:
    """Første dag med vurdering i demoen, som «mandag 21.09», regnet fra
    STARTDAG i demo.py (gruppens svar 22.10 kl. 20:11). Ukedagen og datoen
    kommer fra tallformat.py (regel 21, gjennomgangen VG2). Året står bare
    når det er et annet enn i år, som i de andre datoene på sidene
    (gjennomgangen 23.10, BH1 og ECH1)."""
    return f"{ukedag(STARTDAG)} {dato(STARTDAG, idag().year)}"


def _fotnoten(datoer: list[date], i_dag: date) -> dict[str, bool]:
    """Fotnoten for «ikke vurdert» etter datoene som er «ikke vurdert» på
    siden (story 3.4e). Demoteksten står bare i demoen, og bare når alle
    datoene er før STARTDAG. En dag fra STARTDAG uten vurdering får den
    ekte teksten, også i demoen, som en kveld uten henting. Med datoer både
    før og etter står den ekte teksten, fordi den dekker begge.
    fotnote_kan_lagres: en av datoene er inneværende børsdag, siste børsdag
    fram til i_dag, og fotnoten sier i tillegg at signalet fortsatt kan
    lagres før neste børsdag. Samme regel som lagringen bruker, så fredagen
    teller også lørdag, søndag og en helligdag (gruppens svar 23.10 kl.
    19:10, ECH1). Lagringen godtar i tillegg forrige børsdag ved første
    henting i en tom base (2.3c), men da finnes ingen rad «ikke vurdert»
    på sidene (gjennomgangen 23.10 kveld, ECH4). Kan kalenderen ikke
    avgjøre dagen, kan lagringen heller ikke skrive, og setningen står
    ikke. Ikke i demoen, der ingen henting skriver (gjennomgangen, BH1 og
    ECH3). i_dag er den samme dagen siden ellers er bygd med (ECH2)."""
    demo = bool(g.get("eksempeltall", False))
    return {
        "fotnote_demo": demo and bool(datoer) and all(d < STARTDAG for d in datoer),
        "fotnote_kan_lagres": not demo and bool(datoer) and _innevaerende(i_dag) in datoer,
    }


def _innevaerende(i_dag: date) -> date | None:
    """Inneværende børsdag for i_dag, eller None når kalenderen ikke dekker
    dagen (story 3.4e, svaret kl. 19:10)."""
    try:
        return innevaerende_boersdag(i_dag)
    except UtenforKalenderen:
        return None


@app.context_processor
def _eksempeltall():
    """«Eksempeltall» paa hver side som viser en base med demomerket, og
    linja om at appen er under arbeid."""
    return {
        "eksempeltall": g.get("eksempeltall", False),
        "eksempeltall_merke": EKSEMPELTALL_MERKE,
        "demo_startdag": demo_startdag(),
        # Story 2.17: kursdagene signalet trenger, til fotnoten for «ikke vurdert».
        "signal_trenger": nodvendige_dager(STANDARD),
        "ekte_versjonen_url": EKTE_VERSJONEN_URL,
        "ki_teksten_url": KI_TEKSTEN_URL,
    }


# Story 8.0b: tekstene bak «?», med tallene fra parametrene som gjelder i
# appen. Malene henter dem med hjelp.tekst(), og MA-vinduet i grafens
# tegnforklaring med parametre.ma_vindu. Tekstene, tegnforklaringen og
# beregningen paa sidene bruker samme Parametre (gjennomgangen av 8.0b).


@app.context_processor
def _utenfor_maalingen():
    """Story 2.12 (gjennomgangen, VG2, ECH10): «Utenfor målingen» ved navnet i
    oversikten, på aksjesiden og i børsometeret, med omsetningen og hva
    signalet er målt på når man peker på merket (utdraget 08.11 §2). Bare for
    egne aksjer; de 15 er målt (malinger.md §36). Bare lesing."""
    if request.endpoint not in _RUTER_MED_BASE:
        return {"utenfor": {}}
    egne = _egne()
    return {"utenfor": egne["utenfor_tekst"] if egne else {}}


def _lista_er_full() -> bool:
    """Story 8.35 (gruppens svar 07.12 kl. 21:00): sann når appen følger
    TAK aksjer, så steg 29 i omvisningen (PR 2 av 8.37c) har raden «Lista er
    full» med teksten siden viser (valg.FULL; svaret 09.12 kl. 11:12 på R6).
    Bare lesing, og bare på rutene som leser basen."""
    if request.endpoint not in _RUTER_MED_BASE:
        return False
    egne = _egne()
    if not (egne and egne["full"]):
        return False
    # Svaret 09.12 kl. 01:35 på G15: et bytte tar ingen ny plass, så radene på
    # «Følg en aksje» sier «Bytt inn», ikke «Lista er full» (folg.html).
    return not _et_bytte()


def _et_bytte() -> bool:
    """Story 8.37c (gjennomgangen av rettingene, TH8): sann på «Følg en aksje»
    i et bytte fra Min liste, der knappen på radene heter «Bytt inn», som
    folg_side regner det (gammel). Bare lesing."""
    if request.endpoint != "folg_side":
        return False
    egne = _egne()
    bytt = (request.args.get("bytt") or "").strip().upper()
    return bool(egne and bytt in {a.symbol for a in egne["lista"]})


# Story 8.37c: rutene som har steg i omvisningen, utenom oversikten, Min liste,
# aksjesiden og investorsiden, som setter g.omvisning_side selv.
_OMVISNINGENS_SIDER = {"boersometer": "boersometer", "folg_side": "folg", "innstillinger_side": "innstillinger"}


def _basen_har_aksjer() -> bool:
    """Story 8.37c (svaret 09.12 kl. 01:35 på G1): sann når basen har kurser,
    så oversikten har en tabell. Usann ved basefeil og uten demobasen, så en
    side som ikke får lest basen, har ingen omvisning; tilstanden i
    nettleseren står, og omvisningen fortsetter etter F5 når basen virker
    igjen. En rute utenfor _RUTER_MED_BASE leser ikke basen og regnes som
    før (gjennomgangen av rettingene, AKF4 og ECH9; investorsiden i demoen
    står i settet og prøves som de andre). Bare lesing."""
    if request.endpoint not in _RUTER_MED_BASE:
        return True
    tilkobling = g.get("tilkobling")
    if g.get("basefeil") or g.get("demo_mangler") or tilkobling is None:
        return False
    try:
        return har_kurser(tilkobling)
    except BASEFEIL:
        return False


@app.context_processor
def _omvisningen():
    """Story 8.37c: stegene i omvisningen på hver side, som skriptet leser.
    Borte når «Vis hjelp» er av i Innstillinger (FR-109). Stegene på siden
    som vises, får teksten, med eksempelet rutene har satt: den øverste
    aksjen i tabellen på oversikten (index), eller aksjen på aksjesiden
    (aksje). På oversikten står også hvilke steg eksempelet hopper over, og
    adressen til aksjesiden. Bare lesing, og ingen kall."""
    valgene = innstillinger.les(g.get("tilkobling"))
    if not valgene[innstillinger.VIS_HJELP]:
        return {"omvisning": None}
    # Svaret 09.12 kl. 01:35 på G1 og AKF13: uten aksjer i basen står verken
    # omvisningen eller «Omvisning», så den ikke åpner seg selv med tomme
    # bokser og bruker opp den første gangen.
    if not _basen_har_aksjer():
        return {"omvisning": None}
    demo = bool(g.get("eksempeltall", False))
    eksempel: Eksempel | None = g.get("omvisning_eksempel")
    # PR 2: på børsometeret, «Følg en aksje» og Innstillinger leses siden av
    # ruta (de setter ikke g.omvisning_side). «Følg en aksje» sender i tillegg
    # omvisning_side til malen, for data-side. En side med basefeil er alt
    # ute over (G1), så grenen fra BL8 i gjennomgangen av PR 2 er tatt bort
    # (gjennomgangen av rettingene, BL4 og AKF8).
    side = g.get("omvisning_side") or _OMVISNINGENS_SIDER.get(request.endpoint, "")
    steg = omvisningen(
        STANDARD,
        notater=valgene[innstillinger.VIS_NOTATER],
        demo=demo,
        side=side,
        eksempel=eksempel,
        i_aar=idag().year,
        full=_lista_er_full(),
        bytte=_et_bytte(),
        har_stjerne=bool(g.get("omvisning_har_stjerne")),
        ki_tjeneste=g.get("omvisning_ki_tjeneste", ""),
    )
    # Story 8.44 (AK44): skriptet teller gangene omvisningen åpner seg selv
    # hver for seg i demoen og den ekte versjonen.
    ut = {"steg": steg, "hopp": None, "aksjen": "", "side": side, "versjon": "demo" if demo else "ekte"}
    if side == "oversikt" and g.get("omvisning_paa_oversikten"):
        # Gjennomgangen av PR 1 (ECH12): investorsiden regnes av aksjen
        # omvisningen går til, også når den er uten vurdering. (BL11): adressen
        # kodes, så den er lik den nettleseren viser.
        symbol = eksempel.symbol if eksempel else g.get("omvisning_foerste", "")
        har_investor = bool(symbol) and (demoside(symbol) is not None if demo else bool(investorside(symbol)))
        ut["hopp"] = hopp(eksempel, har_investor)
        ut["aksjen"] = f"/aksje/{quote(symbol, safe='')}" if symbol else ""
    return {"omvisning": ut}


@app.context_processor
def _innstillingene():
    """Story 8.10 (FR-110): valgene i «Innstillinger», på hver side. Bare
    lesing. Uten basen er alt på."""
    valgene = innstillinger.les(g.get("tilkobling"))
    # Story 8.21 (tillegget kl. 14:44): «Notater» skjuler notatene på
    # aksjesidene og i Min liste, men sletter ingenting.
    return {
        "valgene": valgene,
        "vis_hjelp": valgene[innstillinger.VIS_HJELP],
        "vis_notater": valgene[innstillinger.VIS_NOTATER],
    }


@app.context_processor
def _hjelp():
    """Hjelpetekstene og parametrene paa hver side, laget av samme objekt.
    antall_sjekker er «3» i «N av 3» (story 8.0c), fra samme sted som hjelpen."""
    return {
        # Gjennomgangen av 8.46, T10 (BL8): datoen for lista over Oslo Børs
        # regnes bare i den ekte versjonen, der den står bak «?» (folg.html).
        # Gjennomgangen av 8.46, T5: teksten om at lista ikke er hentet, bare
        # når tabellen boersliste også er tom, som på sidene.
        "hjelp": Hjelp(
            hjelpetekster(
                STANDARD,
                med_boerslista=not g.get("eksempeltall", False),
                boerslista_tom=not g.get("eksempeltall", False) and valg.boerslista_er_tom(g.get("tilkobling")),
            )
        ),
        # Story 8.37c: navnet på boksen på oversikten, likt i malen og i
        # omvisningen (gruppens svar 08.12 kl. 16:55).
        "slik_leser": SLIK_LESER,
        "parametre": STANDARD,
        "antall_sjekker": ANTALL_SJEKKER,
        "blandet": BLANDET,
        # Story 8.38 (AK26): retningen som pille i boksen «Slik leser du
        # signalet», med samme makro som tabellen.
        "blandet_visning": RETNINGSVISNING[BLANDET],
    }


@app.teardown_appcontext
def _lukk_basen(_unntak) -> None:
    tilkobling = g.pop("tilkobling", None)
    if tilkobling is not None:
        tilkobling.close()


def _basen_kan_ikke_aapnes():
    return (
        render_template(
            "basefeil.html",
            feil=g.basefeil,
            base=_base_sti().name,
            demokommando=demokommando() if demo_paa() else None,
        ),
        503,
    )


def hent_leser() -> Kursleser | None:
    """Kursleseren sidene leser gjennom, eller None hvis basen ikke har en
    eneste serie (story 2.2).

    Egen funksjon, saa en test kan montere en hvilken som helst Kursleser,
    for eksempel et MinneKurslager med ulike tider per symbol.
    """
    tilkobling = g.get("tilkobling")
    if tilkobling is None:
        return None
    if not har_kurser(tilkobling):
        return None
    return SqliteKurslager(tilkobling)


def hent_oversiktsleser() -> Oversiktsleser | None:
    """Porten sidene leser selskapene og vurderingene gjennom (story 2.2b).

    None naar forespoerselen ikke har en tilkobling. app.py har ingen SQL:
    spoerringen med join ligger i SqliteOversiktsleser.
    """
    tilkobling = g.get("tilkobling")
    if tilkobling is None:
        return None
    return SqliteOversiktsleser(tilkobling)


def _kvotelesingen() -> kvotefil.Kvotelesing | None:
    """Story 2.28 del 2 (AK5): den siste lesingen av kvoten, fra kvote.json ved
    siden av basen. Bare lesing, ingen nettkall (AD-10). Demoen henter aldri."""
    return None if demo_paa() else kvotefil.les(_base_sti())


def _kallgrunnlaget(lesing: kvotefil.Kvotelesing | None, i_lista: int, poster: list) -> Kallgrunnlag | None:
    """Story 2.28 del 2 (B7, B8): om kallene rekker til neste henting. None
    naar kvoten er ukjent eller noe ikke kan leses, og da sier stripa det
    samme som foer."""
    if lesing is None or not poster:
        return None
    try:
        lager = _valglager()
        ventende = lager.ventende() if lager is not None else []
        folg = sum(o.handling == valg.FOLG for o in ventende)
        fjern = sum(o.handling == valg.FJERN for o in ventende)
        foer_kvelden, kvelden, _ = valg.kallene(i_lista, folg, fjern)
        bildet = bilde_av_forrige_dag(g.tilkobling, forrige_boersdag(idag()))
    except (sqlite3.Error, ValueError):
        return None
    return Kallgrunnlag(
        lesing, kvelden, foer_kvelden, max(post.nyeste.dato for post in poster), "vurdering" in bildet.tomme
    )


@app.context_processor
def _oppdatert_overalt():
    """Story 8.26 (tillegg 17): tidspunktet i linja «Oppdatert …» for sidene
    som ikke har sitt eget, som «Følg en aksje», «Er du sikker?»,
    Innstillinger og sidene i demoen: det eldste tidspunktet en aksje med
    kurser sist ble hentet, som på oversikten (FR-101). Bare lesing.

    Story 8.19 (spørsmål 10, svaret 12.11 kl. 20:42): kursdag_felles er den
    siste kursdagen i basen, den eldste blant aksjene i lista, slik
    sidens_dato gjør på oversikten. Linja om neste henting regnes av den på
    alle sidene, også aksjesiden, så den ser det samme som hentingen."""
    ingen = {"hentet_felles": None, "kursdag_felles": None, "kall_brukt_opp": None}
    if request.endpoint not in _RUTER_MED_BASE or g.get("basefeil"):
        return ingen
    try:
        leser = hent_oversiktsleser()
        if leser is None:
            return ingen
        alle = leser.oversikt(idag())
        poster = [post for post in alle if post.nyeste is not None]
        tider = [post.hentet for post in poster if post.hentet]
        lesing = _kvotelesingen()
        g.kallgrunnlag = _kallgrunnlaget(lesing, len(alle), poster)
        return {
            "kall_brukt_opp": kallene_er_brukt_tekst(lesing, naa()),
            "hentet_felles": min(tider) if tider else None,
            "kursdag_felles": min((post.nyeste.dato for post in poster), default=None),
        }
    except Exception:  # noqa: BLE001
        # Gjennomgangen (ECH5): linja er pynt; en feil her skal ikke gi 500 på
        # «Følg en aksje» eller Innstillinger, som før ikke leste oversikten.
        return ingen


class _BasenFeilet(Exception):
    """En feil i basen etter at tilkoblingen ble aapnet, for eksempel en base
    som en nyere henting har migrert forbi koden. Gir 503, ikke 500."""


def _leser_eller_basefeil(
    hent: Callable[[], Kursleser | Oversiktsleser | None] | None = None,
) -> Kursleser | Oversiktsleser | None:
    """Leseren fra hent (som standard hent_leser), eller 503 ved basefeil."""
    try:
        return (hent or hent_leser)()
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        raise _BasenFeilet from feil


@app.errorhandler(_BasenFeilet)
def _basen_feilet_underveis(_feil):
    return _basen_kan_ikke_aapnes()


@app.errorhandler(sqlite3.Error)
def _basen_feilet_under_lesingen(feil):
    """En sqlite3-feil mens sidene leser, etter at leseren er laget, for
    eksempel en laast base. Gir 503 med feiltypen, som de andre basefeilene,
    ikke 500 og ikke en traceback (raadet 03.10)."""
    g.basefeil = _basefeil(feil)
    return _basen_kan_ikke_aapnes()


def _hovedindeks(
    kurslager: Kursleser,
    poster: list,
    tre_av_tre: frozenset[str],
    valg: Valg | None = None,
    serier: dict[str, list] | None = None,
    slutt: date | None = None,
    start: date | None = None,
) -> tuple[Hovedindeksvisning | None, bool]:
    """Hovedindeksen over tabellen - story 2.9, FR-104.

    Har basen HOVEDINDEKS (OSEBX), er det den. Ellers er det den basen sist
    hentet (SqliteIndekslager.symboler), som DEMIX i demobasen
    (gjennomgangen, BH13). Aksjene er de i aksje i basen, i samme
    rekkefoelge, med seriene fra kurslageret. Gir (visningen, feilet).
    Visningen er None naar basen ikke har en indeks. Kan indeksen ikke
    leses, ogsaa naar en rad ikke kan tolkes (ValueError, gjennomgangen ECH1
    og ECH5), er feilet True, og tabellen vises likevel (NFR-03). Ingen
    nettkall (AD-10).

    Story 2.9b: soeylene faar de samme seriene, og tre_av_tre er symbolene
    med 3 av 3 paa siste boersdag, fra radene i tabellen.

    Story 8.17a: soeylene og linja foelger perioden og dagen i valg, og
    seriene som alt er lest for tabellen, brukes paa nytt. slutt er
    tabellens dag, som soeylene og linja foelger (gruppens svar 30.10 kl.
    10:45, VG5), og start dagen den første kursen i perioden er fra, den
    samme som i linja over tabellen (gjennomgangen 30.10, BH3 og ECH1).
    """
    try:
        lager = SqliteIndekslager(g.tilkobling)
        symboler = lager.symboler()
        if not symboler:
            return None, False
        symbol = valgt_indeks(symboler)
        lest = serier or {}
        par = [
            (post.aksje, lest[post.aksje.symbol] if post.aksje.symbol in lest else kurslager.serie(post.aksje.symbol))
            for post in poster
        ]
        aksjer = [(aksje.navn, serie) for aksje, serie in par]
        grunnlag = [(aksje, serie, aksje.symbol in tre_av_tre) for aksje, serie in par]
        periode = valg.periode if valg is not None else SISTE
        dag = valg.dag if valg is not None else None
        return bygg_hovedindeks(symbol, lager.serie(symbol), aksjer, grunnlag, periode, dag, slutt, start), False
    except (*BASEFEIL, ValueError):
        return None, True


def _indeksen_for_grafen() -> tuple[str | None, dict | None, bool]:
    """Indeksen for kursgrafen paa aksjesiden - story 2.9c.

    Gir (symbolet, {dato: justert_slutt}, feilet). Symbolet og serien er
    None naar basen ikke har en indeks. Kan indeksen ikke leses, er feilet
    True, og grafen vises uten linja (NFR-03). Bare det som er hentet, og
    ingen nettkall (AD-10).
    """
    try:
        lager = SqliteIndekslager(g.tilkobling)
        symboler = lager.symboler()
        if not symboler:
            return None, None, False
        symbol = valgt_indeks(symboler)
        return symbol, {rad.dato: float(rad.justert_slutt) for rad in lager.serie(symbol)}, False
    except (*BASEFEIL, ValueError):
        return None, None, True


def _indeksen_for_perioden(start: date, siste: date) -> float | None:
    """Endringen i hovedindeksen fra start til siste børsdag, til linja «Mål
    mot børsen» ved en periode - story 8.17b, regnet som indekslinja i
    oversikten (periodeendring). None som _indeksen_for_dagen, og når
    indeksen begynner etter start, som indekslinja (gjennomgangen, ECH1)."""
    try:
        lager = SqliteIndekslager(g.tilkobling)
        symboler = lager.symboler()
        if not symboler:
            return None
        utfall = periodeendring(lager.serie(valgt_indeks(symboler)), start, siste)
        return utfall[0] if utfall is not None and utfall[1] is None else None
    except (*BASEFEIL, ValueError):
        return None


def _indeksen_for_dagen(dag: date) -> float | None:
    """Endringen i hovedindeksen for dag, til linja «Mål mot børsen» -
    story 8.6b, b. None når basen ikke har en indeks, når indeksen ikke har
    endringen for dagen, og når den ikke kan leses: da står «–», og rutene
    vises som vanlig (NFR-03). Ingen nettkall (AD-10)."""
    try:
        lager = SqliteIndekslager(g.tilkobling)
        symboler = lager.symboler()
        if not symboler:
            return None
        return indeks_for_dagen(lager.serie(valgt_indeks(symboler)), dag)
    except (*BASEFEIL, ValueError):
        return None


@app.route("/")
def markedsoversikt():
    return _tabellsiden(OVERSIKT)


@app.route("/min-liste")
def min_liste():
    """Story 8.3, FR-101, FR-102: samme tabell som oversikten, i samme
    rekkefoelge, med bare de merkede, eller alle med ?vis=alle."""
    return _tabellsiden(MIN_LISTE_SIDE)


# Story 8.3: siden man staar paa, som knapperaden i stripa fyller.
OVERSIKT = "oversikt"
MIN_LISTE_SIDE = "min_liste"
# Story 8.6: børsometeret, mellom de to i stripa.
BOERSOMETER = "boersometer"
_DAG = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


@app.route("/boersometer")
def boersometer():
    """Story 8.6, FR-106: én rute per aksje i lista, ordnet etter bransje,
    for siste børsdag eller dagen fra «Velg dag» (?dag=ÅÅÅÅ-MM-DD). Kursene
    og vurderingene leses gjennom portene som finnes, uten ny tabell, og
    webserveren henter aldri (AD-10). En dag uten kurs gir den siste
    børsdagen med kurs før den. Story 8.6b, b: hovedindeksen står som et tall
    i linja «Mål mot børsen», for dagen som vises, og søylene står bare på
    oversikten."""
    # Story 8.26 (tillegg 2): teksten i en rute uten kurser, fra boersometer.py.
    # Gjennomgangen av 8.39 (ECH9): overskriften uten setning, fra boersometer.py.
    felles = {"aktiv": BOERSOMETER, "uten_kurs_kort": UTEN_DATA, "uten_setning": UTEN_SETNING}
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    if g.get("demo_mangler"):
        return render_template(
            "boersometer.html",
            bransjer=[],
            dato=None,
            hentet=None,
            demokommando=demokommando(),
            demo_gammel=g.get("demo_gammel", False),
            **felles,
        )
    leser = _leser_eller_basefeil()
    if leser is None:
        return render_template(
            "boersometer.html",
            bransjer=[],
            dato=None,
            hentet=None,
            hentekommando=hentekommando(),
            demokommando=demokommando() if demo_paa() else None,
            **felles,
        )
    oversiktsleser = _leser_eller_basefeil(hent_oversiktsleser)
    # Story 2.11 (gjennomgangen, BH1, ECH1): aksjene i lista i dag.
    poster = oversiktsleser.oversikt(idag())
    serier = {post.aksje.symbol: leser.serie(post.aksje.symbol) for post in poster}
    datoer = sorted({rad.dato for serie in serier.values() for rad in serie})
    if not datoer:
        # Gjennomgangen (ECH6): som grenen uten kurser over, med demokommandoen
        # naar bryteren er paa.
        return render_template(
            "boersometer.html",
            bransjer=[],
            dato=None,
            hentet=None,
            hentekommando=hentekommando(),
            demokommando=demokommando() if demo_paa() else None,
            **felles,
        )
    siste = datoer[-1]
    oenske = request.args.get("dag", "")
    valgt, ugyldig = None, False
    if oenske:
        if _DAG.fullmatch(oenske):
            try:
                valgt = date.fromisoformat(oenske)
            except ValueError:
                ugyldig = True
        else:
            ugyldig = True
    dagen = siste
    # Gjennomgangen (BH3, VG3, ECH1): en dag foer foerste kurs gir foerste
    # boersdag med kurs, og siden sier at den kommer etter.
    foer_foerste = False
    if valgt is not None:
        foer = [d for d in datoer if d <= valgt]
        dagen = foer[-1] if foer else datoer[0]
        foer_foerste = not foer
    i_dag = idag()
    # Story 8.17b: periodevalget fra 8.16. Dagen leses som før (?dag=), og
    # perioden med les_valg uten dag. Ved en periode er dagen siste børsdag,
    # og periodestart dagen den første kursen i perioden er fra, som i
    # oversikten (gruppens svar 30.10 kl. 10:45, a).
    # En dag som ikke kan leses, har sin egen beskjed (ugyldig), og siste
    # børsdag valgt som dag er siste børsdag, som i oversikten (8.17a, BH5).
    if ugyldig or (oenske and dagen == siste):
        valg = Valg(SISTE)
    elif oenske:
        valg = Valg(VELG, dag=dagen)
    else:
        valg = les_valg(request.args.get("periode"), None, datoer[0], i_dag, siste, BOERSOMETER_VALG)
    periodestart = None
    if valg.periode not in (SISTE, VELG):
        start = startdag(valg.periode, siste)
        periodestart = foerste_kursdag(serier.values(), start, siste) or start
    rader = bygg_oversikt(poster, i_dag, STANDARD)
    # Gjennomgangen (VG1): gult foelger 3 av 3 paa siste boersdag, ogsaa naar
    # siden viser en annen dag (designregler §3).
    # Gjennomgangen 23.10 (ECH1): bare en rad fra sidens siste boersdag,
    # saa en aksje der hentingen feilet den dagen, ikke faar gult fra
    # en eldre dag.
    siste_styrke = {rad.aksje.symbol: rad.styrke for rad in rader if rad.dato == siste}
    ruter = [
        bygg_rute(
            post.aksje,
            [rad for rad in serier[post.aksje.symbol] if rad.dato <= dagen],
            oversiktsleser.vurdering(post.aksje.symbol, dagen),
            dagen,
            i_dag,
            # Gjennomgangen 24.10 (ECH2, BH10): samme Parametre som oversikten.
            p=STANDARD,
            siste_styrke=siste_styrke.get(post.aksje.symbol),
            er_siste=dagen == siste,
        )
        for post in poster
    ]
    if periodestart is not None:
        ruter = [rute_med_perioden(rute, serier[rute.aksje.symbol], periodestart, siste) for rute in ruter]
    bransjer = bygg_boersometer(ruter)
    ikke_vurdert = any(rute.ikke_vurdert for rute in ruter)
    # Story 8.6b, d: kartet regnes av de samme bransjene som tabellen.
    # Gjennomgangen 26.10 (BH, ECH): får rutene ikke plass, står tabellen
    # alene, som indeksen i linja (NFR-03).
    try:
        kartet = kart(bransjer)
    except ValueError:
        kartet = kart([])
    # Gruppens svar 05.11 kl. 09:34, 1: en egen fotnote når en rute sier
    # «ikke vurdert» av en annen grunn, ved siden av den gamle, regnet av
    # rutene i kartet (gjennomgangen, ECH1).
    annen_grunn = annen_grunn_i_kartet(kartet)
    indeks = _indeksen_for_dagen(dagen) if periodestart is None else _indeksen_for_perioden(periodestart, siste)
    # Story 8.20b (spørsmål 14 b): «N av M gikk bedre enn indeksen» i kortet
    # «Mål mot børsen», med aksjene som har en endring, slik tallene vises
    # (er_bedre, som oversikten). Gjennomgangen (BH1, ECH2): en aksje med
    # kortere serie i perioden («fra» en senere dag) telles ikke, fordi
    # endringen gjelder et annet tidsrom enn indeksen. ECH1: uten aksjer å
    # telle står ikke tallet.
    med_endring = [rute for rute in ruter if rute.endring is not None and rute.fra is None]
    bedre = sum(er_bedre(rute.endring, indeks) for rute in med_endring) if indeks is not None and med_endring else None
    # Story 8.41: rutene og tabellen sier at de kom herfra, med dagen eller perioden.
    g.fra_aksje = boersometer_adresse(
        None if valg.beskjed else valg.periode, dagen.isoformat() if valg.periode == VELG else None
    )
    # Story 8.39 (svaret 07.12 kl. 00:50, spørsmål 6 og 12, gruppens svar
    # 10.12 kl. 20:00): linja under overskriften følger oversikten. x er
    # aksjene som ble målt dagen, talt av maalte_aksjer som der, og y
    # bransjene med minst én av dem. Forklaringslinja har grunnene uten
    # «Tabellen har …», fordi tabellen her ikke har aksjene som venter.
    # Gjennomgangen 11.12 (T5, gruppens svar kl. 12:15): med «Vis dagen»
    # står grunnene for dagen også, fordi kartet her er lista i dag og ikke
    # lista den dagen, som tabellen på oversikten. Aksjene som venter, regnes
    # ikke med da, fordi de venter i dag og ikke den dagen.
    valglager = _valglager()
    venter = rader_som_venter(
        [(o.symbol, visningsnavn(o.navn), o.sektor) for o in valglager.ventende() if o.handling == ONSKE_FOLG]
        if valglager
        else [],
        {post.aksje.symbol for post in poster},
    )
    maalte = maalte_aksjer(
        [serier[post.aksje.symbol] for post in poster], dagen, 0 if valg.periode == VELG else len(venter)
    )
    maalte_bransjer = {post.aksje.sektor for post in poster if har_kurs(serier[post.aksje.symbol], dagen)}
    return render_template(
        "boersometer.html",
        bransjer=bransjer,
        kart=kartet,
        # Story 8.39: overskriften laget av appen, uten KI (spørsmål 5 og 18).
        overskrift=boersometerets_overskrift(bransjer, dagen, periode=periodestart is not None),
        antall_aksjer=maalte.maalt,
        antall_bransjer=len(maalte_bransjer),
        tallforklaring=maalte.grunner,
        ikke_vurdert=ikke_vurdert,
        annen_grunn=annen_grunn,
        **_fotnoten([dagen] if ikke_vurdert else [], i_dag),
        dagen=dagen,
        siste=siste,
        foerste=datoer[0],
        # Gjennomgangen av 8.20a (ECH2): pilene ved datoen går til dagene med kurs.
        kursdager=datoer,
        # Gjennomgangen 26.10 (ECH4): datoen når børsdagen før er mer enn 6 dager før.
        dagen_foer=vis_dagen_foer(dagen_foer(datoer, dagen), dagen, i_dag.year),
        volum_vindu=STANDARD.volum_vindu,
        indeksendring=indeks,
        bedre=bedre,
        med_endring=len(med_endring),
        fargetrinn=trinnforklaringer(),
        skalagrenser=skalagrenser(),
        # Story 8.17b: periodevalget, og perioden i adressen.
        valg=valg,
        # Story 8.42 (AK5, spørsmål 3 og 5): linja om grensen bakover under
        # periodevalget, som på oversikten. Gjennomgangen 11.12 (L9, ECH4):
        # regnet over de samme aksjene som oversikten, lista i dag og lista
        # den dagen, så de to sidene gir samme dato.
        grensen_fra=_grensen_fra(
            dagen, _signalet_fra(post.aksje for post in (*poster, *oversiktsleser.oversikt(valg.dag)))
        )
        if valg.periode == VELG
        else None,
        knapper=knappene(siste, i_dag),
        periodestart=periodestart,
        periodenavn=OVERSKRIFT.get(valg.periode) if periodestart is not None else None,
        valgt=valgt,
        foer_foerste=foer_foerste,
        ugyldig=ugyldig,
        dato=dagen,
        hentet=sidens_tidsstempel(rader),
        **felles,
    )


def _dager_i_serien(leser: Kursleser, poster: list) -> dict[str, int]:
    """Story 8.2a, d (gruppens svar 24.10 kl. 11:29): dagene i kursserien,
    til og med dagen raden gjelder, for aksjene der signalet ikke kunne
    regnes, så raden sier hvorfor med samme tall som aksjesiden. Bare for
    dem, så siden ikke leser alle seriene.

    Gjennomgangen 24.10 (BH2): kan serien ikke leses, står aksjen uten tall,
    og raden sier grunnen uten dem, så tabellen vises likevel (NFR-03), som
    for hovedindeksen. (ECH1): bare radene til og med nyeste dato telles.
    """
    dager = {}
    for post in poster:
        if post.innhold is not Grunn.SIGNAL_IKKE_REGNET or post.nyeste is None:
            continue
        try:
            serie = leser.serie(post.aksje.symbol)
        except (*BASEFEIL, ValueError):
            continue
        dager[post.aksje.symbol] = sum(1 for rad in serie if rad.dato <= post.nyeste.dato)
    return dager


def _tabellsiden(aktiv: str):
    """Oversikten eller Min liste. Min liste filtrerer radene etter at de er
    delt eller sortert, og sorterer dem aldri paa nytt, saa rekkefoelgen er
    den samme som i oversikten, ogsaa sortert (FR-102, story 8.15)."""
    i_lista = aktiv == MIN_LISTE_SIDE
    alle = i_lista and request.args.get("vis") == ALLE
    # Story 8.23 (tillegg 2): «Min liste» over «Aksjene» på oversikten.
    bare_min = not i_lista and request.args.get("vis") == BARE_MIN
    # De merkede alene: Min liste uten «Alle», eller oversikten med «Min liste».
    bare_merkede = (i_lista and not alle) or bare_min
    sti = MIN_LISTE if i_lista else OVERSIKTEN
    felles = {"aktiv": aktiv, "sidesti": sti, "alle": alle, "bare_min": bare_min}
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    if g.get("demo_mangler"):
        return render_template(
            "index.html",
            rader=[],
            dato=None,
            hentet=None,
            mangler=[],
            eget=set(),
            demokommando=demokommando(),
            demo_gammel=g.get("demo_gammel", False),
            **felles,
        )
    leser = _leser_eller_basefeil()
    if leser is None:
        # Med bryteren er det demokommandoen som fyller basen, ikke hentingen
        # (gjennomgangen av PR 1, ECH6).
        return render_template(
            "index.html",
            rader=[],
            dato=None,
            hentet=None,
            mangler=[],
            eget=set(),
            hentekommando=hentekommando(),
            demokommando=demokommando() if demo_paa() else None,
            **felles,
        )

    oversiktsleser = _leser_eller_basefeil(hent_oversiktsleser)
    # Story 2.11 (gjennomgangen, BH1, ECH1): aksjene i lista i dag.
    poster = oversiktsleser.oversikt(idag())
    i_dag = idag()
    rader = bygg_oversikt(poster, i_dag, STANDARD, _dager_i_serien(leser, poster))
    # Story 8.15: linja om 3 av 3 og «N av M» bruker rader, som står i
    # FR-102 (svar 7). Story 8.2a, e (gruppens svar 24.10 kl. 11:39): uten
    # en valgt kolonne er tabellen delt i to, hver i FR-102-rekkefølgen, som
    # før. Med en kolonne valgt er den én liste, sortert under (sortert), og
    # ikke sortert innenfor hver del, som tillegget 13.10 sa.
    sortering = Sortering.fra_adressen(request.args.get("sorter"), request.args.get("orden"))
    tre_av_tre = frozenset(rad.aksje.symbol for rad in rader if rad.styrke == ANTALL_SJEKKER)
    # Story 8.17a: periodevalget i oversikten. Overskriften, linja om 3 av
    # 3 og tidspunktet gjelder siste børsdag, og vist er radene tabellen
    # viser: en periode gir endringen for perioden, og «Velg dag» radene for
    # dagen, lest og aldri regnet (AD-7).
    # Story 8.17b: i Min liste er periodevalget «Sammenlign med». Radene er
    # siste børsdag, og hver rad får linja under for dagen man sammenligner
    # med (beslutningen 08.10 kl. 21:48).
    serier = _seriene(leser, poster)
    valg = _valget(rader, serier, i_dag, MIN_LISTE_VALG if i_lista else OVERSIKTEN_VALG)
    vist = rader
    # Gruppens svar 30.10 kl. 10:45 (ECH1): én dag for linja, radene og
    # søylene, den første kursen i perioden.
    periodestart = _periodestart(valg, rader, serier)
    sammenligner = i_lista and valg is not None and valg.periode != SISTE and (valg.dag or periodestart)
    # Story 10.13 (G3 i kodegjennomgangen av v1): aksjene og seriene tabellen
    # og teksten om dagen bruker. Med «Vis dagen» er det lista den dagen.
    poster_dagen, serier_dagen = poster, serier
    if sammenligner:
        dag = valg.dag if valg.periode == VELG else periodestart
        etter_symbol = {post.aksje.symbol: post for post in poster}
        vist = [
            replace(
                rad,
                under=bygg_sammenligning(
                    etter_symbol[rad.aksje.symbol],
                    serier.get(rad.aksje.symbol, []),
                    dag,
                    rad.dato,
                    partial(oversiktsleser.vurdering, rad.aksje.symbol),
                    i_dag,
                    valg.periode != VELG,
                ),
            )
            for rad in rader
        ]
    elif valg is not None and valg.periode == VELG:
        # Story 2.11 (gjennomgangen, BH2): aksjene i lista den valgte dagen,
        # også en som er tatt ut siden.
        poster_dagen = oversiktsleser.oversikt(valg.dag)
        # Story 10.13 (G3): serien for en aksje som ikke er i lista i dag,
        # leses én gang, til raden og til grunnlaget for teksten om dagen.
        serier_dagen = {
            **serier,
            **{
                post.aksje.symbol: leser.serie(post.aksje.symbol)
                for post in poster_dagen
                if post.nyeste is not None and post.aksje.symbol not in serier
            },
        }
        vist = sorter_fr102(
            [
                bygg_rad_for_dag(
                    post,
                    serier_dagen[post.aksje.symbol],
                    valg.dag,
                    oversiktsleser.vurdering(post.aksje.symbol, valg.dag),
                    i_dag,
                    post.aksje.symbol in tre_av_tre,
                )
                for post in poster_dagen
                if post.nyeste is not None
            ]
        )
    elif periodestart is not None and not i_lista:
        vist = med_perioden(rader, serier, periodestart)
    annen_dag = not i_lista and valg is not None and valg.periode == VELG
    skilte_seg_ut, oevrige = del_i_to(rader if annen_dag else vist)
    # Story 8.26 (gruppens svar 11.11 kl. 22:04, tillegg 17): med «Vis dagen»
    # sier overskriften og linja om 3 av 3 dagen tabellen viser, ikke siste
    # børsdag. Radene for en annen dag merker ikke 2 av 3 (8.17a), så de som
    # skilte seg ut den dagen, regnes av styrken mot terskelen.
    dagens_rader = vist if annen_dag else rader
    if annen_dag:
        skilte_seg_ut = [rad for rad in vist if rad.styrke is not None and rad.styrke >= STANDARD.terskel]
    # Story 8.3: merkingen leses fra sin egen port, bare lesing her.
    minlista = _leser_eller_basefeil(lambda: SqliteMinlistelager(g.tilkobling))
    # Story 8.26 (tillegg 3): også stjernen på en aksje som venter.
    merkede = minlista.merkede() | minlista.merkede_som_venter()
    # Story 8.2a, b (U23): en aksje uten kurser har en rad nederst, ikke
    # bare navnet i en fotnote. Story 8.26 (gruppens svar 11.11 kl. 17:47,
    # tillegg 3): aksjene som venter på hentingen etter «Følg», står under
    # dem med «venter på henting», så de også synes under «Min liste». I
    # demoen står de der alltid, fordi demoen ikke henter.
    valglager = _valglager()
    venter = rader_som_venter(
        [(o.symbol, visningsnavn(o.navn), o.sektor) for o in valglager.ventende() if o.handling == ONSKE_FOLG]
        if valglager
        else [],
        {post.aksje.symbol for post in poster},
    )
    # Gjennomgangen (ECH7): ikke med «Velg dag», som er en dag appen ikke
    # fulgte dem.
    annen_dag_valgt = not i_lista and valg is not None and valg.periode == VELG
    alle_uten_data = [*rader_uten_data(poster), *([] if annen_dag_valgt else venter)]
    mangler = alle_uten_data
    # Story 8.38 (AK23, spørsmål 16): vinduet ved «Oppdatert» er det samme på
    # alle sidene, med én tekst om «Ingen kurser ennå» for en aksje EODHD ikke
    # ga kurser for og en som bare er tatt inn (9.28, AA1 i 9.27).
    uten = {rad.aksje.symbol for rad in rader_uten_data(poster)}
    # Gjennomgangen (BH8, ECH2): antallet er de merkede som har en rad i
    # tabellen, saa knappen og tabellen sier det samme. Story 8.2a, b: ogsaa
    # en merket aksje uten kurser, som naa har en rad.
    antall_merket = sum(rad.aksje.symbol in merkede for rad in (*rader, *alle_uten_data))
    # Gjennomgangen av 8.2b (BH2, ECH8, VG6): tittelen i Min liste står med
    # tall bare når minst én merket aksje er vurdert.
    vurdert_i_lista = sum(1 for rad in rader if rad.aksje.symbol in merkede and rad.styrke is not None)
    # Story 8.2a, e: hele lista sortert på kolonnen, med radene uten data,
    # som står sist når kolonnen ikke har en verdi for dem. None uten
    # sortering. De som skilte seg ut, beholder kanten i malen.
    sortert = sorter([*vist, *alle_uten_data], sortering) if sortering else None
    # Story 8.17a: en valgt dag er én liste uten delene, fordi «Skilte seg
    # ut» gjelder siste børsdag (gruppens svar 23.10 kl. 12:35, a).
    if annen_dag and sortert is None:
        sortert = [*vist, *alle_uten_data]
    # Gjennomgangen av 8.23 (ECH1, BH2, VG1): overskriften på oversikten
    # gjelder alle aksjene, også med «Min liste», som bare filtrerer tabellen.
    alle_som_skilte_seg_ut = skilte_seg_ut
    if bare_merkede:
        skilte_seg_ut = [rad for rad in skilte_seg_ut if rad.aksje.symbol in merkede]
        oevrige = [rad for rad in oevrige if rad.aksje.symbol in merkede]
        mangler = [rad for rad in mangler if rad.aksje.symbol in merkede]
        if sortert is not None:
            sortert = [rad for rad in sortert if rad.aksje.symbol in merkede]
    # Story 8.26 (gruppens ønske 11.11 kl. 17:48, tillegg 4): filteret på
    # signalet fra 8.11 og 8.23 er tatt bort, fordi det ikke viste noe
    # tabellen ikke alt viser under «Skilte seg ut».
    overskrift_ut = alle_som_skilte_seg_ut if bare_min else skilte_seg_ut
    # Story 8.34, gjennomgangen 07.12 (BL1, GT1): telleren i overskriften
    # teller samme mengde som nevneren, aksjene med kurs den nyeste dagen. En
    # aksje som henger en dag etter, har styrken fra sin egen siste dag og
    # står i tabellen, men telles ikke, som i Min liste. Med «Vis dagen» er
    # radene alt dagens.
    siste_dagen = sidens_siste(rader)
    if not annen_dag:
        overskrift_ut = [rad for rad in overskrift_ut if rad.dato == siste_dagen]
    har_rader = bool(skilte_seg_ut or oevrige or mangler or sortert)
    # Story 8.34 (gruppens svar 07.12 kl. 08:45, GT3): hovedindeksen teller
    # aksjene tabellen viser, så «x av N gikk bedre enn indeksen» og nevneren
    # i overskriften er samme mengde også med «Vis dagen»: lista den dagen
    # (poster_dagen, som teksten om dagen alt bruker, 10.13), ikke lista i
    # dag. Uten «Vis dagen» er poster_dagen og serier_dagen lista i dag.
    hovedindeks, indeks_feilet = (
        (None, False)
        if i_lista
        else _hovedindeks(leser, poster_dagen, tre_av_tre, valg, serier_dagen, siste_dagen, periodestart)
    )
    # Story 3.4e: datoene som er «ikke vurdert» i det siden viser, én gang.
    ikke_vurdert = [rad.dato for rad in (vist if annen_dag else (*skilte_seg_ut, *oevrige)) if rad.ikke_vurdert]
    # Story 8.17b: også dagen i linja under i Min liste.
    ikke_vurdert += [
        rad.under.dato for rad in (*skilte_seg_ut, *oevrige) if rad.under is not None and rad.under.ikke_vurdert
    ]
    ledd = periodeledd(valg)
    # Story 8.41: lenkene til aksjesiden og «Følg en aksje» sier at de kom herfra.
    g.fra_aksje = g.fra_folg = side_adresse(sti, sortering, alle, ledd, bare_min)
    # Story 8.34: aksjene som ble målt dagen tabellen viser. Siste børsdag:
    # aksjene i lista med kurs for dagen, som hovedindeksen teller dem. «Vis
    # dagen»: radene den dagen med kurs for dagen, aksjene i lista den dagen,
    # som hovedindeksen også teller da (gruppens svar 07.12 kl. 08:45, GT3).
    # Tellingen og forklaringslinja står i markedsoversikt.maalte_aksjer.
    merket_maalt = maalte_aksjer(
        [serier.get(post.aksje.symbol, []) for post in poster if post.aksje.symbol in merkede], siste_dagen
    ).maalt
    merket_ut = sum(rad.aksje.symbol in merkede and rad.dato == siste_dagen for rad in alle_som_skilte_seg_ut)
    if annen_dag:
        maalte = maalte_aksjer([serier_dagen.get(rad.aksje.symbol, []) for rad in vist], valg.dag)
    else:
        maalte = maalte_aksjer([serier.get(post.aksje.symbol, []) for post in poster], siste_dagen, len(venter))

    # Story 8.37c: siden omvisningen står på, og på oversikten uten valg
    # eksempelet: den øverste aksjen med en vurdering i tabellen (spørsmål 2).
    g.omvisning_side = aktiv
    if not i_lista and not bare_min and not sortering and not annen_dag and (valg is None or valg.periode == SISTE):
        g.omvisning_paa_oversikten = True
        # Gjennomgangen av PR 1 (BL15): steg 2 sier «fra siste børsdag», så en
        # aksje som henger en dag etter, er ikke eksempelet.
        foerste = next(
            (rad for rad in (*skilte_seg_ut, *oevrige) if rad.vurdering is not None and rad.dato == siste_dagen),
            None,
        )
        g.omvisning_eksempel = eksempel_fra(foerste) if foerste else None
        alle_radene = (*skilte_seg_ut, *oevrige, *mangler)
        g.omvisning_foerste = alle_radene[0].aksje.symbol if alle_radene else ""
    return render_template(
        "index.html",
        # Story 8.21 (tillegget kl. 14:44): alle notatene samlet nederst i Min
        # liste, nyeste først, med lenke til aksjen. Bare med bryteren på.
        alle_notater=_alle_notatene() if i_lista else None,
        alle_notater_indeks=_indeksen_for_grafen()[0] if i_lista else None,
        # Story 8.24: skjemaene ved notatene sender tilbake til samme liste.
        alle_notater_vis="min-liste-alle" if alle else "min-liste",
        rader=rader,
        hovedindeks=hovedindeks,
        indeks_feilet=indeks_feilet,
        # Story 8.34 (gruppens svar 07.12 kl. 08:45, GT2): dagen i overskriften
        # og linja under er tabellens siste dag, den tallene og forklaringslinja
        # gjelder, og ikke lenger den eldste dagen blant radene (8.0, svar 5).
        # En aksje som henger etter, telles som «mangler kurs» og viser datoen
        # sin i raden (egne_dager). Tidspunktet i stripa er fortsatt det eldste.
        dato=valg.dag if annen_dag else siste_dagen,
        hentet=sidens_tidsstempel(rader),
        eget=eldre_enn_nyeste(rader),
        # Gruppens svar 03.11 kl. 14:28: en rad med eldre dag viser datoen sin.
        egne_dager=egne_dager(rader, siste_dagen),
        mangler=mangler,
        # Antallet rader i tabellen: aksjene i lista, også de uten kurser
        # (8.2a, b), og aksjene som venter (8.26, tillegg 3). Det står på
        # knappen «Alle» og i forklaringslinja («Tabellen har N aksjer.»). Story
        # 8.34: det er ikke lenger M i «N av M aksjer» (antall_maalt under).
        # Gjennomgangen av tillegg 17 (ECH2): med «Vis dagen» er det radene den dagen.
        antall_aksjer=(len(vist) if annen_dag else len(rader)) + len(alle_uten_data),
        # Story 8.34 (gruppens svar 05.12 kl. 15:10 og 06.12 kl. 22:52):
        # overskriften teller aksjene som ble målt den dagen, med samme
        # telling som «x av N gikk bedre enn indeksen» (markedsoversikt.har_kurs).
        # Det gjelder siste børsdag og «Vis dagen» (svaret 07.12 kl. 08:45, GT3).
        # Er tallet et annet enn antallet aksjer appen følger, sier linja
        # under hvorfor: hvor mange som venter på henting, og hvor mange i
        # lista som mangler kurs for dagen. «Alle» over tabellen teller
        # radene, som før. «N av M aksjer ble vurdert.» teller aksjene
        # i lista, som etter beslutningen 14.10.
        antall_maalt=maalte.maalt,
        antall_i_lista=(len(vist) if annen_dag else len(rader)) + len(uten),
        tallforklaring=None if annen_dag else maalte.forklaring,
        # Story 8.34 (gruppens ønske 07.12 kl. 00:50): overskriften i Min
        # liste teller de merkede som ble målt siste børsdag, og hvor mange av
        # dem som skilte seg ut, fra samme funksjon som oversikten.
        merket_maalt=merket_maalt,
        merket_ut=merket_ut,
        ikke_vurdert=bool(ikke_vurdert),
        **_fotnoten(ikke_vurdert, i_dag),
        # Gjennomgangen (BH7, ECH1): «Alle» i Min liste er samme tabell som
        # oversikten, ogsaa naar ingen skilte seg ut.
        ingen_skilte_seg_ut=ingen_skilte_seg_ut(dagens_rader) and not bare_merkede,
        antall_vurdert=antall_vurdert(dagens_rader),
        skilte_seg_ut=skilte_seg_ut,
        oevrige=oevrige,
        sortert=sortert,
        sortering=sortering,
        tre_av_tre=[rad.aksje.navn for rad in dagens_rader if rad.styrke == ANTALL_SJEKKER],
        hentekommando=hentekommando(),
        merkede=merkede,
        # Story 10.13 (G4 i kodegjennomgangen av v1): en aksje som er tatt ut
        # av lista, også fra i morgen, kan ikke merkes, så raden har ikke
        # knappen. Er den alt merket, står knappen, så stjernen kan tas bort.
        tatt_ut={post.aksje.symbol for post in (*poster, *poster_dagen) if post.ut is not None},
        antall_merket=antall_merket,
        vurdert_i_lista=vurdert_i_lista,
        tilbake=side_adresse(sti, sortering, alle, ledd, bare_min),
        # Story 8.17a: periodevalget, og perioden og dagen i lenkene.
        valg=valg,
        # Story 8.42 (AK5, spørsmål 3 og 5): linja om grensen bakover under
        # periodevalget, når dagen som er valgt, er før den tidligste første
        # dagen med signal blant aksjene i lista.
        grensen_fra=_grensen_fra(valg.dag, _signalet_fra(post.aksje for post in (*poster, *poster_dagen)))
        if valg and valg.periode == VELG
        else None,
        knapper=knappene(siste_dagen, i_dag) if valg else (),
        # Gjennomgangen (ECH9): navnet midt i en setning, «i år» med liten i.
        periodenavn=OVERSKRIFT.get(valg.periode) if valg and valg.periode not in (SISTE, VELG) else None,
        periodestart=periodestart,
        foerste_valgbare=_foerste_valgbare(serier),
        siste_dag=siste_dagen,
        periodeledd=ledd,
        standard_adresse=side_adresse(sti, None, alle, ledd, bare_min),
        # Story 2.12: «Dine egne aksjer» på oversikten og «Din egen liste» i
        # Min liste, og merket «Egen» i tabellen.
        egne=_egne(),
        # Story 8.23 (tillegg 1): overskriften i Min liste med «Alle».
        overskrift_ut=overskrift_ut,
        har_rader=har_rader,
        # Story 10.6: «Børsdagen kort fortalt», bare paa oversikten.
        boersdagen=None
        if i_lista
        else _boersdagen(
            poster_dagen, serier_dagen, valg, siste_dagen, oversiktsleser, ledd, sortering, poster_naa=poster
        ),
        **felles,
    )


def sidens_siste(rader: list) -> date | None:
    """Siste børsdag i oversikten: den nyeste datoen blant radene."""
    return max((rad.dato for rad in rader), default=None)


def _seriene(leser: Kursleser, poster: list) -> dict[str, list]:
    """Kursseriene for aksjene med kurser - story 8.17a, til perioden, «Velg
    dag» og søylene. Kan en serie ikke leses, står aksjen uten, og raden
    viser «–» for endringen (NFR-03), som _dager_i_serien."""
    serier = {}
    for post in poster:
        if post.nyeste is None:
            continue
        try:
            serier[post.aksje.symbol] = leser.serie(post.aksje.symbol)
        except (*BASEFEIL, ValueError):
            continue
    return serier


def _foerste_valgbare(serier: dict[str, list]) -> date | None:
    """Første dag «Velg dag» godtar: dagen etter den første dagen i
    seriene, fordi les_valg avviser seriens første dag (8.16, BH3), og
    godtar alle dager etter den (gjennomgangen, ECH6 og BH8)."""
    foerste = min((serie[0].dato for serie in serier.values() if serie), default=None)
    return foerste + timedelta(days=1) if foerste else None


def _valget(rader: list, serier: dict[str, list], i_dag: date, side: str = OVERSIKTEN_VALG) -> Valg | None:
    """Perioden og dagen fra adressen til oversikten - story 8.17a - eller
    Min liste (8.17b). Siste børsdag uten noe i adressen og ved en feil, med
    beskjeden. None uten rader, for da er det ingen tabell å velge for."""
    siste = sidens_siste(rader)
    if siste is None:
        return None
    foerste = min((serie[0].dato for serie in serier.values() if serie), default=siste)
    valg = les_valg(request.args.get("periode"), request.args.get("dag"), foerste, i_dag, siste, side)
    # Gjennomgangen (BH5, VG9): «Velg dag» på siste børsdag er siste børsdag,
    # med delene og 2 av 3, så samme dag aldri merkes på to måter.
    if valg.periode == VELG and valg.dag == siste:
        return Valg(SISTE)
    return valg


def _periodestart(valg: Valg | None, rader: list, serier: dict[str, list]) -> date | None:
    """Dagen den første kursen i perioden er fra, regnet fra siste børsdag,
    til linja over tabellen, radene og søylene. None for siste børsdag og
    «Velg dag». Gruppens svar 30.10 kl. 10:45 (ECH1): ikke startdagen fra
    perioder.startdag, som utenfor børskalenderen kan være en stengt dag.
    Uten en kurs i perioden er det startdagen."""
    siste = sidens_siste(rader)
    if valg is None or siste is None or valg.periode in (SISTE, VELG):
        return None
    start = startdag(valg.periode, siste)
    return foerste_kursdag(serier.values(), start, siste) or start


def periodeledd(valg: Valg | None) -> tuple[str, ...]:
    """Perioden og dagen som ledd i adressen - story 8.17a. Tomt for siste
    børsdag, som oversikten åpner med, og når adressen hadde en feil."""
    if valg is None or valg.beskjed or valg.periode == SISTE:
        return ()
    if valg.periode == VELG:
        return (f"periode={VELG}", f"dag={valg.dag.isoformat()}")
    return (f"periode={valg.periode}",)


def _venter_paa_henting(symbol: str) -> Aksje | None:
    """Story 8.34: aksjen i et ønske om å følge som venter på hentingen, med
    navnet fra ønsket og den faste bransjen, ellers den i ønsket, som raden i
    «Dine egne aksjer». None når symbolet ikke venter, når basen ikke har
    tabellene fra 0010, eller når ønskene ikke kan leses: da er siden som
    før. Bare lesing."""
    lager = _valglager()
    if lager is None:
        return None
    try:
        for o in lager.ventende():
            if o.handling == valg.FOLG and o.symbol == symbol:
                return Aksje(
                    o.symbol,
                    o.symbol,
                    visningsnavn(o.navn) or o.symbol,
                    ferdige_lister.fast_bransje(o.symbol) or o.sektor,
                )
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Ønskene kunne ikke leses: %s: %s", type(feil).__name__, feil)
    return None


@app.route("/aksje/<symbol>")
def aksjedetalj(symbol: str):
    """Forklaringsdelen av aksjedetaljen.

    Meldinger og kommende hendelser er ikke med: Euronext ga ikke
    tillatelse innen fristen, saa plan B gjelder fra 28.09 (Epic 10 i
    epics.md). KI-forklaringen av signalet staar under regelforklaringen
    (story 10.3).
    """
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    if g.get("demo_mangler"):
        abort(404)
    # Story 8.41: hvor man kom fra, til lenken øverst, kanten i stripa og
    # valgene paa siden. Panelets lenker arver det.
    g.kom_fra = _kom_fra()
    g.fra_ledd = g.fra_aksje = g.kom_fra.adresse if g.kom_fra.kjent and g.kom_fra.adresse != OVERSIKTEN else None
    leser = _leser_eller_basefeil()
    if leser is None:
        abort(404)

    # Aksjen slaas opp i aksje i basen, ikke i lista i kursdata.py (story 2.2b,
    # merknaden 03.10 under AD-21). 404 bare for et symbol som ikke staar der.
    oversiktsleser = _leser_eller_basefeil(hent_oversiktsleser)
    post = oversiktsleser.post(normaliser_symbol(symbol))
    # Story 8.34 (gruppens svar 05.12 kl. 14:16): en aksje som venter på
    # hentingen etter «Følg», står ikke i aksje ennå, men har en side som
    # svarer 200, som en aksje i lista uten kurser. 404 gjelder et symbol som
    # verken står i aksje eller venter.
    venter = _venter_paa_henting(normaliser_symbol(symbol))
    if post is None:
        if venter is None:
            abort(404)
        g.notatpanel_aksje = {"symbol": venter.symbol, "navn": venter.navn, "uten_kurser": True}
        # Gjennomgangen av PR 1 (ECH12): siden er aksjesiden i omvisningen.
        g.omvisning_side = "aksje"
        return render_template(
            "aksje_uten_kurser.html",
            aksje=venter,
            venter_paa_henting=True,
            # I demoen har bare de 15 oppdiktede selskapene en investorside,
            # så boblen står ikke når lenken ville gitt 404.
            uten_boble=bool(g.get("eksempeltall")) and demoside(venter.symbol) is None,
            kursene_kommer=None,
            hentet=None,
            aktiv="aksje",
            investorside=investorside(venter.symbol),
        )

    # Story 8.16: perioden i adressen. En feil gir 6 mnd og en kort beskjed,
    # aldri en feilside. Startdagen kommer fra perioder.startdag, regnet fra
    # siste dag i grafen: dagen for «Velg dag», ellers siste rad.
    rader = leser.serie(post.aksje.symbol)
    if not rader:
        # Gruppens svar 23.10 kl. 09:24 (b): en aksje i lista uten kurser
        # svarer 200 med en beskjed, ikke 404, som FR-204 for en aksje uten
        # gyldig signal. Rettet-linja 23.10 under siste avsnitt i FR-204 i
        # prd.md (gruppens svar kl. 11:44, a): 404 gjelder bare et symbol
        # utenfor lista, og en base uten en eneste kurs foer foerste henting,
        # naar ingen side lenker dit. Siden har ingen dag og ingen periode,
        # saa ?dag= og ?periode= leses ikke (gjennomgangen 23.10, BH6,
        # ECH3). En base uten en eneste kurs gir 404 over, foer foerste
        # henting.
        # Story 8.27, gjennomgangen (ECH3): panelet sier at aksjen ikke har
        # kurser, i stedet for å by fram valget.
        g.notatpanel_aksje = {"symbol": post.aksje.symbol, "navn": post.aksje.navn, "uten_kurser": True}
        # Gjennomgangen av PR 1 (ECH12): siden er aksjesiden i omvisningen.
        g.omvisning_side = "aksje"
        # Story 3.4h (spørsmål 5): boblen nederst også her.
        return render_template(
            "aksje_uten_kurser.html",
            aksje=post.aksje,
            # Story 8.34: en aksje som er tatt ut uten kurser og følges på
            # nytt, venter også.
            venter_paa_henting=venter is not None,
            # Story 9.28: når kursene kommer for en aksje som bare er tatt inn.
            kursene_kommer=_tatt_inn_uten_kurser().get(post.aksje.symbol),
            hentet=None,
            aktiv="aksje",
            investorside=investorside(post.aksje.symbol),
        )
    # Gjennomgangen, BH10: dagen leses én gang, saa alt i svaret gjelder samme dag.
    i_dag = idag()
    valg = les_valg(request.args.get("periode"), request.args.get("dag"), rader[0].dato, i_dag, rader[-1].dato)
    slutt = valg.dag if valg.periode == VELG else rader[-1].dato
    siste_i_grafen = max(rad.dato for rad in rader if rad.dato <= slutt)
    start = startdag(valg.periode, siste_i_grafen)

    # Siste boersdag og «Velg dag»: dagen er merket, med endringen og
    # signalet som er lagret for den. Signalet regnes aldri (AD-7).
    # Story 8.16b (gruppens svar 19.10 kl. 00:00): med «Velg dag» viser hele
    # siden dagen, med raden i vurdering lest én gang for kortene, sjekkene
    # og merket i grafen.
    dagen = None
    if valg.periode == VELG:
        innhold = oversiktsleser.vurdering(post.aksje.symbol, slutt)
        detalj = bygg_detalj(post, rader, i_dag, STANDARD, start=start, slutt=slutt, dag=slutt, innhold=innhold)
        dagen = bygg_dagen(rader, slutt, innhold, i_dag, post.ut)
    else:
        detalj = bygg_detalj(post, rader, i_dag, STANDARD, start=start, slutt=slutt)
        if valg.periode == SISTE:
            dagen = bygg_dagen(rader, slutt, oversiktsleser.vurdering(post.aksje.symbol, slutt), i_dag, post.ut)
    # Story 8.39 (spørsmål 4, gruppens svar 10.12 kl. 20:00): linja over
    # grafen med endringen og signalet står ved alle knappene unntatt «Vis
    # dagen», der kortene alt har dagen. Bare den første knappen merker dagen
    # i grafen, som før.
    dagslinja = None
    if valg.periode != VELG:
        dagslinja = dagen or bygg_dagen(
            rader, slutt, oversiktsleser.vurdering(post.aksje.symbol, slutt), i_dag, post.ut
        )
    if detalj is None:
        abort(404)

    # Story 10.3: KI-teksten under regelforklaringen, bare naar det er en
    # vurdering aa forklare og bryteren er paa (FR-601, FR-602).
    ki_er_paa = _ki_er_paa()
    ki = _ki_visning(post, detalj, rader[-1].dato) if ki_er_paa and detalj.sjekker else None
    # Gruppens svar 25.10 kl. 00:51: setningen om dagene under KI-teksten,
    # ogsaa naar KI er av eller teksten er stoppet. «I dag» bare naar dagen
    # siden viser, er i dag (gjennomgangen, BH1, ECH6, VG1).
    # Gruppens svar 5.11 kl. 19:13 og 23:36: setningen om samme dag rett under
    # setningen om dagene, av det samme dagsbildet som grunnlaget til modellen.
    # Gjennomgangen av 8.8 (BH8, ECH8): vurderingene leses én gang for
    # setningen om dagene og dagene i grafen.
    vurderingene = _vurderingene(post, rader[-1].dato)
    dagene, samme_dag = _setningene_om_dagen(
        post, detalj, leser, oversiktsleser, annen_dag=detalj.dato != i_dag, vurderingene=vurderingene
    )
    # Story 8.16b: bryteren tar deg tilbake til den samme dagen.
    tilbake = f"/aksje/{post.aksje.symbol}"
    if valg.periode == VELG:
        tilbake += f"?dag={slutt.isoformat()}"
    # Story 8.41: og dit man kom fra.
    tilbake = med_fra(tilbake, g.fra_ledd)
    indeks_symbol, indeks, indeks_feilet = _indeksen_for_grafen()
    # Story 8.42 (AK2, AK3, AK5): første dag med signal, av radene som alt er lest.
    signalet_starter = foerste_signal(vurderingene)
    historikk = _historikken(post, rader, slutt, i_dag, signalet_starter)
    # Pilene beholder dagen, eller perioden naar adressen hadde en gyldig.
    periode = valg.periode if request.args.get("periode") and not valg.beskjed and valg.periode != VELG else None
    dag = slutt if valg.periode == VELG else None

    def pil(maaned: date) -> str:
        return adresse(post.aksje.symbol, maaned, dag=dag, periode=periode, fra=g.fra_ledd)

    # Story 8.2c: den brede og den smale grafen av de samme valgene
    # (gjennomgangen, BH6).
    signal = _signaldagene(rader, vurderingene)
    # Story 8.14 (FR-407): justeringsdagene det siste året til dagen siden
    # viser, regnet av kursserien alene. Grafen får alle dagene i serien og
    # merker dem den har (gjennomgangen, BH1).
    justeringer = justeringsdager(rader, til=slutt)
    grafvalg = dict(
        justeringer=justeringsdager(rader),
        indeks=indeks,
        merker=AKSEMERKER.get(valg.periode, MAANEDSNAVN),
        merket=dagen.dato if dagen else None,
        signal=signal,
        alle=ANTALL_SJEKKER,
        # Story 8.7: baandet for sjekk 2 og volumet for sjekk 3.
        volumfaktor=STANDARD.volumfaktor,
    )
    # Story 8.27 (del C): skjemaet i panelet skriver for aksjen og dagen
    # siden viser, med samme visning som skjemaet nederst.
    g.notatpanel_aksje = {
        "symbol": post.aksje.symbol,
        "navn": post.aksje.navn,
        "dag": slutt,
        "har_kurs": any(rad.dato == slutt for rad in rader),
        "tatt_ut": post.ut is not None,
        "vis": _visningen(valg, slutt, periode),
    }
    # Story 8.37c: omvisningen bruker aksjen på siden som eksempelet.
    g.omvisning_side = "aksje"
    g.omvisning_eksempel = eksempel_fra(detalj)
    # Gjennomgangen av PR 1 (AKF9): «Lagre og følg med» vises ikke når aksjen
    # alt har stjerne (10b).
    g.omvisning_har_stjerne = post.aksje.symbol in _merkede()
    svar = app.make_response(
        render_template(
            "aksje.html",
            # Story 8.2b, b (U2): siden hører til en side i stripa, med kant.
            # Story 8.41: knappen for siden man kom fra (kom_fra), og
            # Markedsoversikt når man kom direkte (_ramme.html).
            aktiv="aksje",
            # Story 8.34 (gruppens svar 07.12 kl. 08:45, GT5): en aksje som
            # er tatt ut med kurser og følges på nytt, venter, og siden sier
            # det med én setning øverst.
            venter_paa_henting=venter is not None,
            detalj=detalj,
            graf=bygg_graf(detalj.punkter, **grafvalg),
            # Story 8.2c: den samme grafen med egne mål, som stilarket viser
            # i stedet når figuren er smal.
            graf_smal=bygg_graf(detalj.punkter, smal=True, **grafvalg),
            # Story 8.8: dagen markeringene starter. Gjennomgangen 11.12 av 8.42
            # (T4, spørsmål 41, svaret 12.12 kl. 00:45): samme dato som linja
            # under pilene i «Signalet dag for dag», første dag med signal, ikke
            # første rad med en grunn.
            signal_fra=signalet_starter,
            justeringer=justeringer,
            valg=valg,
            dagen=dagen,
            # Story 8.16b: merket øverst bare for en dag før siste børsdag.
            tidligere_dag=valg.periode == VELG and slutt != rader[-1].dato,
            # Story 8.42 (AK5, spørsmål 5): linja om grensen bakover i linja
            # øverst, når dagen som er valgt, er før første dag med signal.
            grensen_fra=_grensen_fra(slutt, signalet_starter) if valg.periode == VELG else None,
            # Story 8.39: linja over grafen ved alle knappene unntatt «Vis
            # dagen»; for en valgt dag står endringen og signalet i kortene.
            dagslinja=dagslinja,
            ki_tilbake=tilbake,
            grafanker=GRAFANKER,
            ki_anker=KI_ANKER,
            # Story 8.39 (spørsmål 4): «fram til» og dagen ved alle knappene.
            overskrift=graftittel(valg.periode),
            titteldag=slutt,
            knapper=knappene(rader[-1].dato, i_dag),
            # 1 aar og de andre periodene viser bare det serien har (FR-201).
            kort_serie=rader[0].dato > start,
            serien_begynner=rader[0].dato,
            # Datofeltet: fra andre dag i serien til siste (gjennomgangen, BH1 og BH3).
            foerste_valgbare=rader[1].dato if len(rader) > 1 else rader[0].dato,
            siste_i_serien=rader[-1].dato,
            indeks_symbol=indeks_symbol,
            indeks_feilet=indeks_feilet,
            hentet=post.hentet,
            ki=ki,
            ki_er_paa=ki_er_paa,
            dagene=dagene,
            samme_dag=samme_dag,
            ki_til=AV if ki_er_paa else PAA,
            # Story 10.5: lenken til investorsiden for aksjen siden viser,
            # slaatt opp paa symbolet. Siden henter ingenting derfra (AD-2).
            investorside=investorside(post.aksje.symbol),
            # Story 2.7b: maaneden for dagen siden viser, eller den i adressen.
            historikk=historikk,
            # Story 8.23 (tillegg 2): 3 av 3 det siste året, av radene som er lagret.
            alle_sjekkene=alle_sjekkene_det_siste_aaret(vurderingene, rader[-1].dato, ANTALL_SJEKKER),
            pil=pil,
            # Story 9.18 (HE14, gruppens svar 17.11 kl. 13:03–13:33): måneden
            # for dagen siden viser, når pilene har bladd til en annen. None
            # ellers, og da står lenken tilbake ikke.
            maaned_for_dagen=slutt.replace(day=1) if historikk.foerste != slutt.replace(day=1) else None,
            # Story 8.21: «Mine notater», med dagen et nytt notat får.
            # Tillegget kl. 14:44: bryteren «Notater» skjuler delen, og
            # notatene leses da ikke.
            notatene=_notatene(post, rader, indeks, indeks_feilet, vurderingene, i_dag, slutt)
            if innstillinger.les(g.get("tilkobling"))[innstillinger.VIS_NOTATER]
            else None,
            notatdag=slutt,
            # Gjennomgangen av tilleggene til 8.21 (ECH1, BH3) og 9.27 (AA1):
            # siden sier at aksjen fjernes og ikke får nye kurser.
            fjernes_i_kveld=post.aksje.symbol in _fjernes_i_kveld(),
            # Gjennomgangen (ECH1): «Vis dagen» godtar en dag uten kurs for
            # aksjen, som en lørdag. Da står ikke skjemaet, bare en linje.
            kan_skrive_notat=post.ut is None,
            notatdag_har_kurs=any(rad.dato == slutt for rad in rader),
            notat_visningen=_visningen(valg, slutt, periode),
            notat_maks=MAKS_TEGN,
            notat_anker=NOTATANKER,
            # Story 8.37b: «Lagre og følg med» står bare for en aksje uten stjerne.
            har_stjerne=post.aksje.symbol in _merkede(),
            **_fotnoten([detalj.dato] if detalj.ikke_vurdert else [], i_dag),
        )
    )
    # Siden avhenger av bryteren (gjennomgangen av 10.3, BH10).
    svar.vary.add("Cookie")
    return svar


# --- Story 8.21: «Mine notater» på aksjesiden ------------------------------

NOTATANKER = "mine-notater"
# Gjennomgangen (BH3, ECH3): en id med flere sifre enn SQLite tar (int64),
# gir 400, ikke OverflowError og 500.
_NOTAT_ID = re.compile(r"[0-9]{1,18}")
# Gjennomgangen (ECH2, BH7): visningen skjemaet kom fra, så svaret går tilbake
# til samme periode eller dag. Bare en dag eller en periode siden kjenner.
_VISNINGEN = re.compile(r"dag=([0-9]{4}-[0-9]{2}-[0-9]{2})|periode=([a-z0-9-]+)")
# Story 8.24 (gruppens svar 10.11 kl. 22:59): fra «Mine notater» i Min liste,
# med eller uten «Alle». Bare disse to, så adressen aldri kommer fra skjemaet.
MIN_LISTE_TILBAKE = {"min-liste": "/min-liste", "min-liste-alle": "/min-liste?vis=alle"}

# --- Story 8.27: «Mine notater» i et panel fra en knapp øverst ---------------

# Gruppens svar 11.11 kl. 21:09–21:20: panelet har id-en notatpanel, og et
# skjema i panelet sender tilbake hit på siden man sto på.
NOTATPANEL = "notatpanel"

# --- Story 8.37b: notatkortet ------------------------------------------------

# Gruppens svar 07.12 kl. 18:15 (akseptkriterium 29): «Slett» og «Legg til»
# lander ved kortet. Kortet har id-en notatkort-<symbol> på siden. Kortene i
# panelet settes inn på samme side og har derfor data-notatkort i stedet, og
# skriptet ruller til kortet når adressen ender på #notatpanel-kort-<symbol>.
KORTANKER = "notatkort-"
PANELKORT = f"{NOTATPANEL}-kort-"
# Kvitteringen etter lagring (akseptkriterium 5): lagret=<symbol>, med
# «,stjerne» når aksjen fikk stjerne med «Lagre og følg med», og «,panel» når
# skjemaet sto i panelet. Gjennomgangen 08.12 (GT6): symbolet står alltid, så
# kvitteringen bare vises når aksjen har et kort, og stedet står i verdien, så
# den bare vises ett sted.
LAGRET = "lagret"
# Story 8.55 (AK5, S3): slettet=<nøkkel> i adressen peker på en linje som er
# slettet med «Slett linja», i SLETTEDE under.
SLETTET = "slettet"
MED_STJERNE = "stjerne"
I_PANELET = "panel"
# Svaret på spørsmål 21: kortet viser de tre nyeste linjene, og resten bak
# «Vis alle linjene (N)».
LINJER_VIST = 3
# Siden man sto på: en sti i appen med eller uten spørsmål, aldri en annen
# vert («//», «/\»), mellomrom, linjeskift eller «#». Høyst 2048 tegn
# (gjennomgangen, ECH6: en lang adresse med filter og sortering).
_PANELSIDEN = re.compile(r"/(?![/\\])[^\s#\\]{0,2047}")


def _panelsiden(verdi: str | None) -> str | None:
    """Siden et skjema i panelet kom fra, eller None når verdien ikke er en
    sti i appen. Svaret går aldri til en annen vert."""
    if verdi and _PANELSIDEN.fullmatch(verdi):
        return verdi
    return None


def _her() -> str:
    """Siden som vises nå, med spørsmålet, som skjemaene i panelet sender
    tilbake til. Gjennomgangen (BH4): stien kodes igjen, som spørsmålet er,
    så en sti med mellomrom eller andre tegn kommer tilbake som den var."""
    sporring = request.query_string.decode("utf-8", "replace")
    # Story 8.37b: kvitteringen etter lagring (lagret=…) følger ikke med
    # videre, så den ikke står igjen etter neste skjema. Story 8.55: det
    # samme gjelder kvitteringen etter «Slett linja» (slettet=…).
    # Gjennomgangen av 8.41 (ECH2, AK5): en fra appen ikke kjenner, eller fra
    # to ganger, tas ut, så verdien ikke står i panelets skjemaer. En kjent
    # fra følger med, så panelet sender tilbake dit aksjesiden kom fra.
    fra_er_kjent = _kom_fra().kjent
    sporring = "&".join(
        del_
        for del_ in sporring.split("&")
        if del_
        and not del_.startswith((f"{LAGRET}=", f"{SLETTET}="))
        and (fra_er_kjent or unquote_plus(del_.split("=", 1)[0]) != FRA)
    )
    return quote(request.path, safe="/-._~!$&'()*+,;=:@") + (f"?{sporring}" if sporring else "")


def _navnenoekkel(navn: str) -> str:
    """Navnet sortert som i norsk: æ, ø og å etter z, i den rekkefølgen, og
    andre bokstaver med aksent som bokstaven uten (gjennomgangen, BH12), så
    «Élkem» står ved E."""
    navn = navn.casefold().translate(str.maketrans({"æ": "{", "ø": "|", "å": "}"}))
    return "".join(t for t in unicodedata.normalize("NFD", navn) if not unicodedata.combining(t))


def _aksjevalget() -> list[tuple[str, str]] | None:
    """Aksjene i valget i panelet (spørsmål 4): de i lista som ikke er tatt
    ut og har kurser, etter navnet. None når basen ikke kan leses."""
    try:
        postene = SqliteOversiktsleser(g.tilkobling).oversikt()
    except BASEFEIL as feil:
        app.logger.warning("Aksjene kunne ikke leses: %s", type(feil).__name__)
        return None
    valget = [(p.aksje.symbol, p.aksje.navn) for p in postene if p.ut is None and p.nyeste is not None]
    return sorted(valget, key=lambda a: (_navnenoekkel(a[1]), a[0]))


@app.context_processor
def _notatpanelet():
    """Story 8.27 (del B og C): innholdet i panelet, på hver side som leser
    basen: alle notatene, de nyeste først, som i Min liste, og skjemaet for
    et nytt notat. På aksjesiden skriver skjemaet for aksjen og dagen siden
    viser (g.notatpanel_aksje), ellers velges aksjen. Innholdet står i en
    <template> i rammen, som skriptet viser når panelet åpnes, så skriptet
    henter ingenting. None når bryteren «Notater» er av, eller siden ikke
    leser basen. Bare lesing (AD-3, AD-10)."""
    if request.endpoint not in _RUTER_MED_BASE or request.method != "GET" or g.get("tilkobling") is None:
        return {"notatpanel": None}
    try:
        if not innstillinger.les(g.tilkobling)[innstillinger.VIS_NOTATER]:
            return {"notatpanel": None}
    except BASEFEIL:
        return {"notatpanel": None}
    if "notatpanel" not in g:
        aksjen = g.get("notatpanel_aksje")
        # Gjennomgangen (BH2): en basefeil her gir panelet uten notater, ikke
        # 500, så siden og feilsiden vises som før.
        try:
            notatene, indeks = _alle_notatene(), _indeksen_for_grafen()[0]
        except BASEFEIL as feil:
            app.logger.warning("Panelet kunne ikke leses: %s", type(feil).__name__)
            notatene, indeks = None, None
        # Story 8.37b: skjemaet for et nytt notat står bare for en aksje
        # uten kort (spørsmål 6), og «Lagre og følg med» bare for en aksje
        # uten stjerne (spørsmål 12).
        if aksjen and notatene is not None:
            aksjen = {
                **aksjen,
                "har_kort": any(n.notat.symbol == aksjen["symbol"] for n in notatene),
                "har_stjerne": aksjen["symbol"] in _merkede(),
            }
        g.notatpanel = {
            "notatene": notatene,
            "indeks": indeks,
            "aksjen": aksjen,
            "valget": None if aksjen or notatene is None else _aksjevalget(),
            "tilbake": _her(),
            "maks": MAKS_TEGN,
        }
    return {"notatpanel": g.notatpanel}


def _merkede() -> frozenset[str]:
    """Aksjene med stjerne, for «Lagre og følg med». Tom når de ikke kan
    leses; da står knappen, og stjernen settes bare om den mangler."""
    try:
        return SqliteMinlistelager(g.tilkobling).merkede()
    except BASEFEIL as feil:
        app.logger.warning("Min liste kunne ikke leses: %s", type(feil).__name__)
        return frozenset()


# --- Story 8.55: «Slett linja» og «Angre» ------------------------------------

# Hva som er skjedd med en slettet linje: «Angre» kan sette den tilbake, har
# gjort det, eller kunne ikke.
KAN_ANGRES, ANGRET, KAN_IKKE_ANGRES = "kan_angres", "angret", "kan_ikke_angres"


@dataclass(frozen=True)
class _SlettetLinje:
    """kortet er det første notatet i kortet linja sto i, så den aldri settes
    inn i et nytt kort for aksjen. Uten linje når «Angre» ble trykket med en
    nøkkel appen ikke kjenner."""

    symbol: str
    tilstand: str
    kortet: Notat | None = None
    linje: Notatlinje | None = None


# AK5 (spørsmål 4 i 8.44, gruppens svar 11.12 kl. 18:40): linjene holdes i
# minnet, uten migrering, så «Angre» virker til appen startes på nytt. Høyst
# SLETTEDE_MAKS, og de eldste går ut først. Et «Angre» med en ukjent nøkkel
# tar ingen av plassene (BL2). Låsen holdes også mens basen
# skrives, så to trykk på samme knapp ikke gjør noe to ganger.
SLETTEDE_MAKS = 50
SLETTEDE: "OrderedDict[str, _SlettetLinje]" = OrderedDict()
_SLETTEDE_LAAS = threading.Lock()
_NOEKKEL = re.compile(r"[0-9a-f]{16}")
ANGRE_FEILET = "Linja kunne ikke settes tilbake."


def _husk(slettet: _SlettetLinje) -> str:
    """Nøkkelen til linja i minnet. Kalles med låsen. Uten linje er det bare
    meldingen om at «Angre» ikke virket, og bare den siste huskes (BL2)."""
    noekkel = secrets.token_hex(8)
    if slettet.linje is None:
        for kjent in [n for n, s in SLETTEDE.items() if s.linje is None]:
            del SLETTEDE[kjent]
    SLETTEDE[noekkel] = slettet
    linjene = [n for n, s in SLETTEDE.items() if s.linje is not None]
    for eldst in linjene[: max(0, len(linjene) - SLETTEDE_MAKS)]:
        del SLETTEDE[eldst]
    return noekkel


def _samme_linje(a: Notatlinje, b: Notatlinje) -> bool:
    """Om det er den samme linja, også når «Angre» har gitt den en ny id."""
    return replace(a, id=b.id) == b


def _nyeste_sletting(noekkel: str, lager: SqliteNotatlager) -> str | None:
    """ECH1: nøkkelen «Angre» skal bruke når linja alt er satt tilbake én gang.
    Den samme når linja står i kortet, ellers den nyeste slettingen av den
    samme linja, eller None når ingen er husket. Kalles med låsen."""
    slettet = SLETTEDE[noekkel]
    kort = lager.kort(slettet.symbol)
    if kort is not None and kort.notat == slettet.kortet:
        if any(_samme_linje(linje, slettet.linje) for linje in kort.linjer):
            return noekkel
    for kjent, s in reversed(SLETTEDE.items()):
        if s.linje is not None and s.tilstand != ANGRET and s.kortet == slettet.kortet:
            if _samme_linje(s.linje, slettet.linje):
                return kjent
    return None


def _slettet_i_adressen() -> tuple[str, _SlettetLinje, bool] | None:
    """(nøkkelen, linja, om svaret står i panelet) fra slettet=… i adressen.
    Bare en nøkkel i minnet gir noe, og på aksjesiden bare for aksjen siden
    viser, utenom i panelet, som har kortene for alle aksjene."""
    verdi = request.args.get(SLETTET)
    if not verdi or request.method != "GET" or g.get("tilkobling") is None:
        return None
    noekkel, *merker = verdi.split(",")
    if merker not in ([], [I_PANELET]):
        return None
    # BL1: uten låsen, så siden ikke venter mens en sletting venter på basen.
    slettet = SLETTEDE.get(noekkel)
    aksjen = g.get("notatpanel_aksje")
    if slettet is None or (not merker and aksjen is not None and aksjen["symbol"] != slettet.symbol):
        return None
    return noekkel, slettet, bool(merker)


def _foerste_notat(symbol: str) -> list[Notat] | None:
    """Det første notatet i kortet for aksjen, en tom liste uten kort, eller
    None når basen ikke kan leses."""
    try:
        return SqliteNotatlager(g.tilkobling).notater(symbol)[:1]
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Kortet kunne ikke leses: %s", type(feil).__name__)
        return None


@app.context_processor
def _linjekvitteringen():
    """AK5: kvitteringen i kortet etter «Slett linja», med «Angre», eller at
    linja ikke kunne settes tilbake. Er kortet borte, står det siste over
    kortene (_kvitteringen, S3). angret_linje er linja «Angre» satte tilbake,
    så «Vis alle linjene (N)» står åpen når den er der. Bare lesing."""
    ut = {"linjekvittering": None, "angret_linje": None}
    funnet = _slettet_i_adressen()
    if funnet is None:
        return ut
    noekkel, slettet, i_panelet = funnet
    if slettet.tilstand == ANGRET:
        return {**ut, "angret_linje": (slettet.symbol, slettet.linje.id)}
    kan_angres = slettet.tilstand == KAN_ANGRES
    # BL4: et nytt kort for aksjen får ikke kvitteringen for en linje i det gamle.
    if kan_angres and _foerste_notat(slettet.symbol) != [slettet.kortet]:
        return ut
    tekst = ANGRE_FEILET
    if kan_angres:
        tekst = f"Linja fra {ukedag(slettet.linje.dato)} {dato(slettet.linje.dato, idag().year)} er slettet."
    kvittering = {
        "symbol": slettet.symbol,
        "tekst": tekst,
        "angre": noekkel if kan_angres else None,
        "i_panelet": i_panelet,
    }
    return {**ut, "linjekvittering": kvittering}


@app.context_processor
def _kvitteringen():
    """Story 8.37b (akseptkriterium 5, svaret på spørsmål 9): kvitteringen
    over kortene etter lagring, så det er tydelig at notatet ble lagret med
    knappen (U146). Story 8.55 (S3, gruppens svar 28.12 kl. 12:20): også at
    «Angre» ikke kunne sette linja tilbake, når kortet er borte. Bare lesing."""
    ingen = {"notatkvittering": None, "notatkvittering_i_panelet": False}
    funnet = _slettet_i_adressen()
    if funnet is not None and funnet[1].tilstand == KAN_IKKE_ANGRES and _foerste_notat(funnet[1].symbol) == []:
        return {"notatkvittering": ANGRE_FEILET, "notatkvittering_i_panelet": funnet[2]}
    verdi = request.args.get(LAGRET)
    if not verdi or request.method != "GET" or g.get("tilkobling") is None:
        return ingen
    symbol, *merker = verdi.split(",")
    if not symbol or len(merker) != len(set(merker)) or not set(merker) <= {MED_STJERNE, I_PANELET}:
        return ingen
    # Gjennomgangen 08.12 (GT6): adressen alene gir ingen kvittering. Aksjen
    # må ha et kort, og stjerne når kvitteringen sier det, og på aksjesiden
    # må det være aksjen siden viser.
    aksjen = g.get("notatpanel_aksje")
    try:
        post = SqliteOversiktsleser(g.tilkobling).post(normaliser_symbol(symbol))
        if post is None or (aksjen is not None and aksjen["symbol"] != post.aksje.symbol):
            return ingen
        if not SqliteNotatlager(g.tilkobling).notater(post.aksje.symbol):
            return ingen
        if MED_STJERNE in merker and post.aksje.symbol not in SqliteMinlistelager(g.tilkobling).merkede():
            return ingen
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Kvitteringen kunne ikke leses: %s", type(feil).__name__)
        return ingen
    tekst = "Notatet er lagret."
    if MED_STJERNE in merker:
        tekst = f"Notatet er lagret, og {post.aksje.navn} har fått stjerne i Min liste."
    return {"notatkvittering": tekst, "notatkvittering_i_panelet": I_PANELET in merker}


def _lagre(lager, post, dag: date, tekst: str, foelg: bool) -> tuple[str | None, str | None]:
    """Lagrer teksten for aksjen: det første notatet i et nytt kort, eller
    en linje når aksjen alt har et kort (spørsmål 6), så en tekst fra en
    gammel fane ikke går tapt. Gir (kvitteringen, kortet å lande ved).
    Gjennomgangen 08.12 (GT1): «Lagre og følg med» gir stjernen også når
    teksten blir en linje (FR-208), i samme transaksjon som linja."""
    symbol = post.aksje.symbol
    faar_stjerne = foelg and symbol not in _merkede()
    try:
        lager.skriv(symbol, dag, tekst, naa(), foelg=faar_stjerne)
    except HarKort:
        try:
            lager.legg_til(symbol, dag, tekst, naa(), foelg=faar_stjerne)
        except LikTekst as lik:
            # Gruppens svar 08.12 kl. 15:27 (spørsmål 37): en dobbel post
            # lagrer ingenting, og svaret er det samme som etter den første:
            # kvitteringen for et nytt kort, eller kortet for en linje.
            med_stjerne = f"{symbol},{MED_STJERNE}" if foelg and symbol in _merkede() else None
            if lik.er_linje:
                return med_stjerne, symbol
            return med_stjerne or symbol, None
        return (f"{symbol},{MED_STJERNE}" if faar_stjerne else None), symbol
    return (f"{symbol},{MED_STJERNE}" if faar_stjerne else symbol), None


@app.post("/notat")
def skriv_notat_valgt():
    """Et nytt notat fra panelet utenfor aksjesiden (del C, spørsmål 3): for
    aksjen som er valgt, med siste dag med kurs for den. Webserveren skriver
    bare tabellen notat (AD-3), og henter aldri noe (AD-10)."""
    symbol = request.form.get("symbol", "")
    if not symbol:
        abort(400)
    post, kursdager, feilside = _notatsiden(symbol)
    if feilside is not None:
        return feilside
    # Som skjemaet på aksjesiden: ikke for en aksje som er tatt ut, og bare
    # med en dag aksjen har kurs.
    if post.ut is not None or not kursdager:
        abort(400)
    try:
        lagret, kort = _lagre(
            SqliteNotatlager(g.tilkobling),
            post,
            kursdager[-1],
            request.form.get("tekst", ""),
            request.form.get("foelg") == "1",
        )
    except UgyldigNotat:
        abort(400)
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return _basen_kan_ikke_aapnes()
    return redirect(_tilbake_til_notatene(post.aksje.symbol, None, kort=kort, lagret=lagret), code=303)


def _siste_dag_i_basen() -> date | None:
    """Siste dag noen aksje har kurs for, for «Signalet nå:» (spørsmål 11).
    None når den ikke kan leses."""
    if "siste_dag_i_basen" not in g:
        try:
            dagene = [p.nyeste.dato for p in SqliteOversiktsleser(g.tilkobling).oversikt() if p.nyeste is not None]
        except BASEFEIL as feil:
            app.logger.warning("Aksjene kunne ikke leses: %s", type(feil).__name__)
            dagene = []
        g.siste_dag_i_basen = max(dagene, default=None)
    return g.siste_dag_i_basen


def _linjedagen(post, kursdager: frozenset, notatdag: date, dag: date | None) -> tuple[date | None, str | None]:
    """Dagen en ny linje i kortet får (svaret på spørsmål 7), eller setningen
    som står i stedet for feltet. dag er dagen aksjesiden viser; uten den
    får linja siste dag med kurs for aksjen, som i Min liste og i panelet.
    (None, None) for en aksje som er tatt ut: kortet står uten «Legg til»."""
    if post.ut is not None or not kursdager:
        return None, None
    if dag is None:
        siste = max(kursdager)
        return (siste, None) if siste >= notatdag else (None, None)
    if dag not in kursdager:
        return None, (
            f"En linje får dagen siden viser, og {ukedag(dag)} {dato(dag, idag().year)} har ingen kurs for "
            f"{post.aksje.navn}. Velg en børsdag med kurs for å legge til en linje."
        )
    if dag < notatdag:
        return None, f"En linje kan ikke få en dag før notatet. Velg {dato(notatdag, idag().year)} eller senere."
    return dag, None


def _kortet(kort, post, rader, indeks, indeks_feilet: bool, vurderingene, i_dag: date, dag: date | None, merknad=None):
    """Kortet slik malen _notat.html viser det."""
    vist = bygg_kortet(kort, rader, indeks, vurderingene, i_dag, STANDARD.terskel, post.ut, indeks_feilet=indeks_feilet)
    linjedag, linjegrunn = _linjedagen(post, frozenset(rad.dato for rad in rader), kort.notat.dato, dag)
    siste = _siste_dag_i_basen()
    return _Notatet(
        kort.notat,
        vist.etter,
        aksje=post.aksje,
        merknad=merknad,
        linjer=vist.linjer,
        naa=vist.naa,
        naa_dag=vist.naa_dag,
        naa_er_siste=siste is None or vist.naa_dag >= siste,
        linjedag=linjedag,
        linjegrunn=linjegrunn,
        send_dag=dag is not None,
        kan_slette_linjer=post.ut is None,
    )


def _notatene(
    post, rader, indeks: dict | None, indeks_feilet: bool, vurderingene: dict | None, i_dag: date, dag: date
) -> list | None:
    """Kortet for aksjen, som en liste med ett eller ingen (story 8.37b: ett
    kort per aksje), med «Etterpå» fra det første notatet (etterpaa.py) og
    signalet ved hver linje. Serien, indeksen og vurderingene er de siden alt
    har lest, hele serien til siste dag, også med «Vis dagen» og en periode,
    så ingenting leses to ganger, og signalet regnes aldri (AD-7). dag er
    dagen siden viser, som en ny linje får. None når notatene ikke kan
    leses; da står delen uten skjema."""
    try:
        kort = SqliteNotatlager(g.tilkobling).kort(post.aksje.symbol)
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Notatene kunne ikke leses: %s", type(feil).__name__)
        return None
    if kort is None:
        return []
    return [_kortet(kort, post, rader, indeks, indeks_feilet, vurderingene, i_dag, dag)]


@dataclass(frozen=True)
class _Notatet:
    """Et notatkort slik malen _notat.html viser det: det første notatet,
    «Etterpå», og aksjen, for Min liste. Story 8.37a (gruppens svar 05.12
    kl. 15:54): uten kjøpet og salget ved notatet, som er tatt bort.
    Story 8.37b (gruppens svar 07.12 kl. 10:49): med linjene som er lagt
    til, hver med signalet for dagen sin, signalet nå, og dagen en ny linje
    får."""

    notat: object
    etter: object
    aksje: object
    # Gjennomgangen av 8.24 (ECH3) og 9.27 (AA2): at aksjen fjernes ved
    # hentingen og ikke får nye kurser, i kortet i Min liste og i panelet.
    merknad: str | None = None
    # ((linja, signalet den dagen), …), i den rekkefølgen de ble skrevet.
    linjer: tuple = ()
    # «Signalet nå:»: signalet for naa_dag, siste dag med kurs for aksjen.
    # naa_er_siste er False når den dagen ikke er siste dag i basen; da står
    # dagen i ledeteksten (spørsmål 11).
    naa: object = None
    naa_dag: date | None = None
    naa_er_siste: bool = True
    # Dagen en ny linje får, eller None med setningen som står i stedet.
    linjedag: date | None = None
    linjegrunn: str | None = None
    # Aksjesiden sender dagen den viser; Min liste og panelet gjør ikke det.
    send_dag: bool = False
    # Story 8.55: «Slett linja» står ikke for en aksje som er tatt ut, der
    # «Angre» ikke kan sette linja inn igjen.
    kan_slette_linjer: bool = True

    @property
    def skjulte(self) -> tuple:
        """Linjene bak «Vis alle linjene (N)»: alle utenom de tre nyeste."""
        return self.linjer[:-LINJER_VIST] if len(self.linjer) > LINJER_VIST else ()

    @property
    def viste(self) -> tuple:
        return self.linjer[-LINJER_VIST:]


def _alle_notatene() -> list | None:
    """Alle kortene i basen, for «Mine notater» nederst i Min liste og i
    panelet, det med den nyeste teksten først (spørsmål 21), hvert med
    «Etterpå», som på aksjesiden. Serien og vurderingene leses én gang per
    aksje med et kort. None når bryteren «Notater» er av, eller notatene
    ikke kan leses."""
    tilkobling = g.get("tilkobling")
    if tilkobling is None or not innstillinger.les(tilkobling)[innstillinger.VIS_NOTATER]:
        return None
    try:
        kortene = SqliteNotatlager(tilkobling).alle_kort()
        if not kortene:
            return []
        _symbol, indeks, indeks_feilet = _indeksen_for_grafen()
        oversiktsleser = SqliteOversiktsleser(tilkobling)
        kursleser = SqliteKurslager(tilkobling)
        i_dag = idag()
        fjernes = _fjernes_i_kveld()
        ut = []
        for kort in kortene:
            symbol = kort.notat.symbol
            post = oversiktsleser.post(symbol)
            if post is None:
                continue
            rader = kursleser.serie(symbol)
            vurderingene = _vurderingene(post, rader[-1].dato) if rader else None
            merknad = None
            if symbol in fjernes:
                merknad = (
                    f"{post.aksje.navn} fjernes fra lista ved hentingen {_oensket_hentes()} og får ingen nye kurser."
                )
            ut.append(_kortet(kort, post, rader, indeks, indeks_feilet, vurderingene, i_dag, None, merknad))
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Notatene kunne ikke leses: %s", type(feil).__name__)
        return None
    return ut


def _visningen(valg: Valg, slutt: date, periode: str | None) -> str:
    """Visningen siden har, som skjemaene sender med: dagen fra «Vis dagen»,
    en periode fra adressen, eller ingenting for standardvisningen."""
    if valg.periode == VELG:
        return f"dag={slutt.isoformat()}"
    return f"periode={periode}" if periode else ""


def _godtatt_visning(visningen: str | None) -> str | None:
    """Visningen fra et notatskjema når _tilbake_til_notatene kjenner den, ellers
    None (gjennomgangen av 9.18, BH4)."""
    if visningen in MIN_LISTE_TILBAKE or _VISNINGEN.fullmatch(visningen or ""):
        return visningen
    return None


def _med_kvittering(adresse: str, lagret: str | None, slettet: str | None = None) -> str:
    for navn, verdi in ((LAGRET, lagret), (SLETTET, slettet)):
        if verdi:
            adresse += ("&" if "?" in adresse else "?") + f"{navn}={quote(verdi, safe=',')}"
    return adresse


def _tilbake_til_notatene(
    symbol: str,
    visningen: str | None,
    *,
    kort: str | None = None,
    lagret: str | None = None,
    slettet: str | None = None,
) -> str:
    """Samme side, med samme periode eller dag, ved «Mine notater» (del B).
    En visning siden ikke kjenner, gir standardvisningen. Story 8.37b
    (akseptkriterium 29): med kort lander siden ved kortet for den aksjen,
    og med lagret står kvitteringen over kortene. Story 8.55: slettet er
    nøkkelen til en linje som er slettet."""
    # Story 8.27 (del C): skjemaene i panelet sender tilbake til siden man
    # sto på, med panelet åpent. Bare en sti i appen godtas.
    tilbake = _panelsiden(request.form.get("tilbake"))
    if tilbake is not None:
        i_panelet = [f"{verdi},{I_PANELET}" if verdi else None for verdi in (lagret, slettet)]
        return _med_kvittering(tilbake, *i_panelet) + (f"#{PANELKORT}{kort}" if kort else f"#{NOTATPANEL}")
    anker = f"#{KORTANKER}{kort}" if kort else f"#{NOTATANKER}"
    # Story 8.24: skjemaene i Min liste sender tilbake dit, til «Mine notater».
    if visningen in MIN_LISTE_TILBAKE:
        return _med_kvittering(MIN_LISTE_TILBAKE[visningen], lagret, slettet) + anker
    adresse_ = f"/aksje/{symbol}"
    treff = _VISNINGEN.fullmatch(visningen or "")
    sporsmaal = []
    if treff and treff.group(1) and _gyldig_dato(treff.group(1)):
        sporsmaal.append(f"dag={treff.group(1)}")
    elif treff and treff.group(2) in PERIODENE and treff.group(2) != VELG:
        sporsmaal.append(f"periode={treff.group(2)}")
    # Story 8.41: skjemaene nederst paa aksjesiden sender med hvor man kom fra.
    kom = _kom_fra(skjema=True)
    adresse_ = med_fra(adresse_ + ("?" + "&".join(sporsmaal) if sporsmaal else ""), kom.adresse if kom.kjent else None)
    return _med_kvittering(adresse_, lagret, slettet) + anker


def _etter_slettingen(symbol: str, kortene: list) -> str | None:
    """Kortet brukeren lander ved når kortet for symbol er slettet (spørsmål
    27, bygget etter forslaget): kortet som kommer på plassen, altså det
    under i lista, eller det over når kortet sto nederst. None når det var
    det eneste. kortene er symbolene i rekkefølgen sidene viser dem."""
    if symbol not in kortene:
        return None
    plass = kortene.index(symbol)
    resten = [s for s in kortene if s != symbol]
    if not resten:
        return None
    return resten[min(plass, len(resten) - 1)]


def _notatsiden(symbol: str):
    """Aksjen og kursdagene for skjemaene, eller abort. Symbolet slås opp i
    aksje i basen, som aksjesiden (404 for et symbol utenfor lista)."""
    _samme_side()
    if g.get("basefeil"):
        return None, None, _basen_kan_ikke_aapnes()
    if g.get("tilkobling") is None:
        abort(404)
    try:
        post = SqliteOversiktsleser(g.tilkobling).post(normaliser_symbol(symbol))
        rader = SqliteKurslager(g.tilkobling).serie(post.aksje.symbol) if post else []
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return None, None, _basen_kan_ikke_aapnes()
    if post is None:
        abort(404)
    return post, [rad.dato for rad in rader], None


def _skjemadag(verdi: str | None, kursdager: list[date]) -> date:
    """Dagen fra skjemaet, som må være en dag aksjen har kurs (del B). 400
    ellers, så et notat aldri får en dag siden ikke kunne vise."""
    if not verdi or not _DAG.fullmatch(verdi) or not _gyldig_dato(verdi):
        abort(400)
    dag = date.fromisoformat(verdi)
    if dag not in kursdager:
        abort(400)
    return dag


@app.post("/aksje/<symbol>/notat")
def skriv_notat(symbol: str):
    """Lagrer et notat med dagen siden viste (spørsmål 3), og sender tilbake
    til samme side og dag (303). Webserveren skriver bare notatene her
    (AD-3), og henter aldri noe (AD-10). Story 8.37b: med foelg=1 («Lagre og
    følg med») får aksjen stjerne i samme transaksjon, og har aksjen alt et
    kort, blir teksten en linje i det."""
    post, kursdager, feilside = _notatsiden(symbol)
    if feilside is not None:
        return feilside
    dag = _skjemadag(request.form.get("dag"), kursdager)
    try:
        lagret, kort = _lagre(
            SqliteNotatlager(g.tilkobling), post, dag, request.form.get("tekst", ""), request.form.get("foelg") == "1"
        )
    except UgyldigNotat:
        abort(400)
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return _basen_kan_ikke_aapnes()
    tilbake = _tilbake_til_notatene(post.aksje.symbol, request.form.get("vis"), kort=kort, lagret=lagret)
    return redirect(tilbake, code=303)


@app.post("/aksje/<symbol>/notat/linje")
def legg_til_linje(symbol: str):
    """Story 8.37b (gruppens svar 07.12 kl. 00:48 og 10:49): «Legg til» i
    kortet. Linja får dagen fra skjemaet på aksjesiden, og siste dag med kurs
    for aksjen fra Min liste og panelet (spørsmål 7). Dagen må ha kurs og kan
    ikke være før dagen for det første notatet. Svaret går tilbake til
    kortet (303, akseptkriterium 29). Webserveren skriver bare tabellen
    notatlinje her (AD-3)."""
    post, kursdager, feilside = _notatsiden(symbol)
    if feilside is not None:
        return feilside
    if post.ut is not None or not kursdager:
        abort(400)
    dag = _skjemadag(request.form.get("dag"), kursdager) if "dag" in request.form else kursdager[-1]
    try:
        SqliteNotatlager(g.tilkobling).legg_til(post.aksje.symbol, dag, request.form.get("tekst", ""), naa())
    except LikTekst:
        # Spørsmål 37: en dobbel post lagrer ingenting, og svaret er som
        # etter den første.
        pass
    except UgyldigNotat:
        abort(400)
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return _basen_kan_ikke_aapnes()
    tilbake = _tilbake_til_notatene(post.aksje.symbol, request.form.get("vis"), kort=post.aksje.symbol)
    return redirect(tilbake, code=303)


@app.post("/aksje/<symbol>/notat/linje/slett")
def slett_linje(symbol: str):
    """Story 8.55 (AK4): «Slett linja» sletter bare den linja i kortet for
    aksjen, og sender tilbake til kortet med kvitteringen og «Angre» (303).
    En linje som ikke står i kortet, slettes ikke. En aksje som er tatt ut,
    har ikke knappen, og gir 400."""
    post, _kursdager, feilside = _notatsiden(symbol)
    if feilside is not None:
        return feilside
    linje_id = request.form.get("linje", "")
    if post.ut is not None or not _NOTAT_ID.fullmatch(linje_id):
        abort(400)
    linje_id = int(linje_id)
    try:
        laget = datetime.fromisoformat(request.form.get("laget", ""))
    except ValueError:
        abort(400)
    noekkel = None
    try:
        # Story 8.59 (ECH5 i 8.55, D9): er «Notater» slått av i en annen fane, står
        # verken kvitteringen eller «Angre» på siden, så ingenting slettes.
        if not innstillinger.les(g.tilkobling)[innstillinger.VIS_NOTATER]:
            return redirect(_tilbake_til_notatene(post.aksje.symbol, request.form.get("vis")), code=303)
        lager = SqliteNotatlager(g.tilkobling)
        with _SLETTEDE_LAAS:
            kortet = lager.kort(post.aksje.symbol)
            linje = lager.slett_linje(post.aksje.symbol, linje_id, laget)
            if linje is not None:
                noekkel = _husk(_SlettetLinje(post.aksje.symbol, KAN_ANGRES, kortet.notat, linje))
            else:
                # Et nytt trykk på knappen gir den samme kvitteringen.
                for kjent, s in SLETTEDE.items():
                    if s.tilstand == KAN_ANGRES and s.symbol == post.aksje.symbol:
                        if (s.linje.id, s.linje.laget) == (linje_id, laget):
                            noekkel = kjent
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return _basen_kan_ikke_aapnes()
    kort = post.aksje.symbol if kortet is not None else None
    tilbake = _tilbake_til_notatene(post.aksje.symbol, request.form.get("vis"), kort=kort, slettet=noekkel)
    return redirect(tilbake, code=303)


@app.post("/aksje/<symbol>/notat/linje/angre")
def angre_linje(symbol: str):
    """Story 8.55 (AK5, S3): «Angre» setter linja inn igjen, med samme dag,
    tekst og tidspunkt. Går det ikke, fordi kortet er borte, aksjen er tatt ut
    eller appen er startet på nytt, sier siden det."""
    post, _kursdager, feilside = _notatsiden(symbol)
    if feilside is not None:
        return feilside
    noekkel = request.form.get("angre", "")
    if not _NOEKKEL.fullmatch(noekkel):
        abort(400)
    try:
        lager = SqliteNotatlager(g.tilkobling)
        with _SLETTEDE_LAAS:
            slettet = SLETTEDE.get(noekkel)
            if slettet is not None and slettet.symbol == post.aksje.symbol and slettet.tilstand == ANGRET:
                noekkel = _nyeste_sletting(noekkel, lager)
                slettet = SLETTEDE.get(noekkel)
            if slettet is None or slettet.symbol != post.aksje.symbol or slettet.linje is None:
                noekkel = _husk(_SlettetLinje(post.aksje.symbol, KAN_IKKE_ANGRES))
            elif slettet.tilstand != ANGRET:
                # BL3: også etter et forsøk som ikke gikk, for aksjen kan være
                # tatt inn igjen.
                linje = lager.sett_inn_linje(slettet.kortet, slettet.linje)
                SLETTEDE[noekkel] = (
                    replace(slettet, tilstand=KAN_IKKE_ANGRES)
                    if linje is None
                    else replace(slettet, tilstand=ANGRET, linje=linje)
                )
        kort = post.aksje.symbol if lager.notater(post.aksje.symbol) else None
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return _basen_kan_ikke_aapnes()
    tilbake = _tilbake_til_notatene(post.aksje.symbol, request.form.get("vis"), kort=kort, slettet=noekkel)
    return redirect(tilbake, code=303)


@app.post("/aksje/<symbol>/notat/slett")
def slett_notat(symbol: str):
    """Sletter kortet for aksjen, det første notatet med linjene som er lagt
    til (story 8.37b, G9), og sender tilbake til samme side og dag (303). Et
    notat for en annen aksje slettes ikke.

    Story 9.18 (HE2, gruppens svar 17.11 kl. 13:03–13:33): uten bekreftet=1
    spør siden først. Ingenting er slettet før «Slett» på den siden, og
    «Avbryt» går tilbake til kortet. Et notat som ikke finnes for aksjen,
    gir ikke noe spørsmål."""
    post, _kursdager, feilside = _notatsiden(symbol)
    if feilside is not None:
        return feilside
    notat_id = request.form.get("id", "")
    if not _NOTAT_ID.fullmatch(notat_id):
        abort(400)
    vis = request.form.get("vis")
    kom = _kom_fra(skjema=True)
    try:
        lager = SqliteNotatlager(g.tilkobling)
        kort = lager.kort(post.aksje.symbol)
        if kort is None or kort.notat.id != int(notat_id):
            return redirect(_tilbake_til_notatene(post.aksje.symbol, vis), code=303)
        if request.form.get("bekreftet") != "1":
            return render_template(
                "bekreft_slett_notat.html",
                aksje=post.aksje,
                notat=kort.notat,
                linjer=len(kort.linjer),
                # Gjennomgangen av 9.18 (BH4): bare verdier _tilbake_til_notatene
                # godtar, går videre i skjemaet, som fjern_egen gjør.
                vis=_godtatt_visning(vis),
                panelside=_panelsiden(request.form.get("tilbake")),
                # Story 8.41: «Slett» og «Avbryt» beholder hvor man kom fra.
                fra=kom.adresse if kom.kjent else None,
                tilbake_adresse=_tilbake_til_notatene(post.aksje.symbol, vis, kort=post.aksje.symbol),
            )
        # Akseptkriterium 29 og spørsmål 27: på aksjesiden er kortet det
        # eneste, og siden går til toppen av «Mine notater». I Min liste og i
        # panelet lander brukeren ved kortet som kommer på plassen.
        samlet = _panelsiden(request.form.get("tilbake")) is not None or vis in MIN_LISTE_TILBAKE
        naboen = _etter_slettingen(post.aksje.symbol, [k.notat.symbol for k in lager.alle_kort()]) if samlet else None
        lager.slett(post.aksje.symbol, int(notat_id))
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return _basen_kan_ikke_aapnes()
    return redirect(_tilbake_til_notatene(post.aksje.symbol, vis, kort=naboen), code=303)


def _gyldig_dato(verdi: str) -> bool:
    try:
        date.fromisoformat(verdi)
    except ValueError:
        return False
    return True


# Story 8.26 (gruppens svar 11.11 kl. 20:28, tillegg 12): registreringen hos
# EODHD, samme adresse som startskriptet åpner (start.ps1 og start.sh).
EODHD_REGISTRERING = "https://eodhd.com/register"
app.jinja_env.globals["eodhd_registrering"] = EODHD_REGISTRERING


@app.route("/eodhd-demo")
def eodhd_demo():
    """Story 8.26 (tillegg 12): siden «Åpne eodhd.com» i steg 1 går til i
    demoen, i samme oppsett som investorsidene. Bare i demoen: den ekte
    versjonen lenker til registreringen hos EODHD, og ruta svarer 404."""
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    if g.get("demo_mangler") or not g.get("eksempeltall"):
        abort(404)
    return render_template("eodhd_demo.html", side=eodhd_demoside(), aktiv="min_liste")


@app.route("/investorside/<symbol>")
def demoselskap(symbol: str):
    """Story 3.4h: siden for et av de 15 oppdiktede selskapene, med logoen,
    tegningen laget av KI og boblen. Bare i demoen (spørsmål 1): i den ekte
    versjonen går boblen på aksjesiden til selskapets egen side, og ruta
    svarer 404. Et symbol utenfor de 15 gir 404."""
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    if g.get("demo_mangler") or not g.get("eksempeltall"):
        abort(404)
    side = demoside(normaliser_symbol(symbol))
    if side is None:
        abort(404)
    # Spørsmål 9: stripa som på aksjesiden, uten en fylt knapp.
    # Story 8.41 (svaret 08.12 kl. 17:44, spørsmål 6): og med hvor aksjesiden kom fra.
    g.kom_fra = _kom_fra()
    g.fra_aksje = g.kom_fra.adresse if g.kom_fra.kjent else None
    # Story 8.37c: steg 20 i omvisningen står på denne siden, bare i demoen.
    g.omvisning_side = "investorside"
    return render_template("investorside.html", side=side, aktiv="aksje", omvisning_side="investorside")


def _vurderingene(post, til: date) -> dict | None:
    """Gjennomgangen av 8.8 (BH8, ECH8): radene i vurdering for aksjen til og
    med den siste dagen i grafen, lest én gang per side med les_periode fra
    2.7 (AD-3), aldri regnet (AD-7). None når de ikke kan leses. Story 2.17:
    med radene regnet i ettertid, merket. Setningen om dagene leser bare
    kveldsradene (tell_dagene)."""
    try:
        return SqliteVurderingslager(g.tilkobling, naa, (post.aksje,)).les_periode(
            post.aksje.symbol, date.min, til, med_ettertid=True
        )
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Vurderingene kunne ikke leses: %s: %s", type(feil).__name__, feil)
        return None


def _signaldagene(rader, radene: dict | None) -> dict[date, tuple[int, str, bool]]:
    """Story 8.8 (FR-206): dagene aksjen skilte seg ut, {dato: (styrke,
    retning, ettertid)}. Gjennomgangen 11.12 av 8.42 (T4): dagen signalet
    regnes fra, kommer fra historikk.foerste_signal, ikke herfra. Lest med les_periode fra 2.7, aldri regnet av
    kursene (AD-7). En dag med grunn eller uten rad er ikke med. Kan
    vurderingene ikke leses, er det ingen markeringer, og grafen vises som
    før. Story 2.17: ettertid sier om signalet er regnet i ettertid."""
    if not rader or not radene:
        return {}
    signal = {
        dag: (rad.styrke, rad.retning, rad.ettertid)
        for dag, rad in radene.items()
        if isinstance(rad, Vurdering) and rad.styrke >= STANDARD.terskel
    }
    return signal


def _signalet_fra(aksjer) -> date | None:
    """Story 8.42 (spoersmaal 3, gruppens svar 10.12 kl. 20:05): den
    tidligste foerste dagen med signal blant aksjene i lista, til linja om
    grensen bakover paa oversikten, i Min liste og paa boersometeret. None
    uten en eneste vurdering, eller naar basen ikke kan leses."""
    tilkobling = g.get("tilkobling")
    if tilkobling is None:
        return None
    try:
        return foerste_signaldag(tilkobling, [aksje.symbol for aksje in aksjer])
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Første dag med signal kunne ikke leses: %s: %s", type(feil).__name__, feil)
        return None


def _grensen_fra(dagen: date | None, fra: date | None) -> date | None:
    """Story 8.42 (AK5): første dag med signal når dagen som er valgt, er
    før den, ellers None, og da står ikke linja."""
    return fra if dagen is not None and fra is not None and dagen < fra else None


def _historikken(post, rader, dagen: date, i_dag: date, signal_fra: date | None = None) -> Maaned:
    """Story 2.7b: maaneden i historikken, lest gjennom Vurderingslager i en
    spoerring (AD-3). Lista er aksjen siden viser, fra aksje i basen, saa
    ogsaa demoselskapene kan leses. Signalet regnes aldri (AD-7). Story
    8.42: signal_fra er første dag med signal (historikk.foerste_signal)."""
    maaned, beskjed = les_maaned(request.args.get(PARAMETER), dagen, rader[0].dato, rader[-1].dato)
    lager = SqliteVurderingslager(g.tilkobling, naa, (post.aksje,))
    # Story 2.17: med radene regnet i ettertid, som historikken merker.
    radene = lager.les_periode(post.aksje.symbol, *perioden(maaned), med_ettertid=True)
    return bygg_maaned(
        maaned, [rad.dato for rad in rader], radene, i_dag, STANDARD.terskel, beskjed, ut=post.ut, signal_fra=signal_fra
    )


def _setningene_om_dagen(
    post, detalj, leser, oversiktsleser, annen_dag: bool, vurderingene: dict | None
) -> tuple[str | None, str | None]:
    """Gruppens svar 25.10 kl. 00:51: hvor lenge signalet har vaert slik, med
    tellingen fra svaret 24.10 kl. 16:15 a), lest fra vurdering (AD-3, AD-10).
    None uten en vurdering for dagen, eller naar basen ikke kan leses, ogsaa
    en base fra foer siste migrasjon, som i _ki_visning (gjennomgangen, BH7,
    ECH11).

    Story 10.2i, gruppens svar 5.11 kl. 19:13 og 23:36: ogsaa setningen om
    hva hovedindeksen, bransjen og antallene gjorde samme dag, regnet av
    lag_dagsbilde i dagene.py med lista, kursene og indeksen fra basen, som
    grunnlaget i ki_tekst.py. Kan indeksen ikke leses, staar setningen uten
    den, som i grunnlaget. Gir (dagene, samme_dag).

    Story 2.17 (spoersmaal 7): ingen av setningene for en dag med signalet
    regnet i ettertid, fordi de er en del av det KI-grunnlaget leser, og
    tell_dagene teller bare kveldsradene."""
    if not detalj.vurdering or vurderingene is None or detalj.ettertid:
        return None, None
    # Gjennomgangen av 8.8 (BH8, ECH8): vurderingene er lest én gang i
    # aksjedetalj, til siste dag i grafen. Her bare til og med dagen siden viser.
    tidligere = {dag: rad for dag, rad in vurderingene.items() if dag <= detalj.dato}
    try:
        indekser = SqliteIndekslager(g.tilkobling)
        symboler = indekser.symboler()
        indeksserie = indekser.serie(valgt_indeks(symboler)) if symboler else None
    except (sqlite3.Error, ValueError, RuntimeError):
        indeksserie = None
    try:
        # Story 2.11 (gjennomgangen, ECH5): lista den dagen, som grunnlaget.
        lista = tuple(p.aksje for p in oversiktsleser.oversikt(detalj.dato))
        serier = {aksje.symbol: leser.serie(aksje.symbol) for aksje in lista}
    except (sqlite3.Error, ValueError, RuntimeError) as feil:
        app.logger.warning("Dagen kunne ikke leses: %s: %s", type(feil).__name__, feil)
        lista, serier = None, None
    dager, minst = tell_dagene(detalj.dato, detalj.vurdering, tidligere)
    # Story 10.9, del A: med datoen for den foerste dagen i rekka. tell_dagene
    # har alt gaatt de samme dagene bakover, saa kalenderen dekker dem.
    fra = foerste_dag_i_rekka(detalj.dato, dager)
    dagene = setning_om_dagene(dager, minst, annen_dag=annen_dag, fra=fra, i_aar=idag().year)
    if lista is None:
        return dagene, None
    # Gjennomgangen (BH9, BH10, ECH12): en feil i utregningen av dagen, som en
    # dag utenfor kalenderen eller en kurs paa 0, gir siden uten setningen om
    # samme dag, ikke 500.
    try:
        bildet = lag_dagsbilde(post.aksje, detalj.dato, detalj.vurdering, tidligere, lista, serier, indeksserie)
        # Story 8.23 (tillegg 2): med antallet i lista den dagen.
        return dagene, setning_om_samme_dag(bildet, len(lista))
    except (UtenforKalenderen, ValueError, ArithmeticError) as feil:
        app.logger.warning("Dagen kunne ikke regnes: %s: %s", type(feil).__name__, feil)
        return dagene, None


def _ki_visning(post, detalj, siste: date) -> KIVisning:
    """Raden i KILogg for aksjen og dagen, mot vurderingen som vises.

    Webserveren leser bare (AD-10). Kan loggen ikke leses, for eksempel i en
    base fra foer 0005, vises dagen uten KI-tekst (NFR-04).
    """
    try:
        logg = SqliteKILogg(g.tilkobling, naa)
        # Story 8.16b: dagen detaljen viser, ogsaa en valgt dag.
        rad = logg.les(Emne.aksje(post.aksje.symbol, detalj.dato))
        # Story 4.4: reserveteksten hentingen lagret, bare naar kontrollen
        # stoppet KI-teksten. Webserveren leser den bare (AD-10).
        reserve = logg.les_reserve(rad.emne) if rad is not None and not rad.besto and rad.tekst else None
        # Svar kl. 23:57: har andre aksjer rader for dagen? Bare lesing (AD-10),
        # og bare naar denne aksjen ikke har en rad.
        andre_har_rader = rad is None and andre_aksjer_har_ki_rad(g.tilkobling, detalj.dato, post.aksje.symbol)
    except (RuntimeError, sqlite3.Error, UgyldigKIRad, ValueError) as feil:
        # Siden vet ikke hvorfor, og sier ingen grunn. Loggen sier hvorfor
        # (gjennomgangen, BH6, BH19, og av PR 2, BH3, ECH, VG3).
        app.logger.warning("KI-loggen kunne ikke leses: %s: %s", type(feil).__name__, feil)
        return KIVisning(UKJENT)
    # Proevd mot vurderingen som vises, ikke den for siste boersdag (8.16b).
    visning = bygg_ki_visning(rad, detalj.vurdering, andre_har_rader=andre_har_rader, reserve=reserve)
    # Story 8.38 (spørsmål 12): omvisningen sier hvor modellen kjører, ut fra
    # tjenesten bak teksten siden viser.
    g.omvisning_ki_tjeneste = (
        rad.tjeneste if rad is not None and visning.vist and not (visning.for_haand or visning.reserve) else ""
    )
    # Story 8.2b, b (U6): i demoen er grunnen at demoen bare har KI-tekst for
    # siste boersdag. Den ekte versjonen har teksten som foer. Gjennomgangen
    # av 8.2b (BH3, ECH3): bare for en dag foer siste dag i serien, saa en
    # demobase uten KI-tekstene ikke sier det om siste dag.
    if visning.tilstand == INGEN_RAD and g.get("eksempeltall") and detalj.dato < siste:
        return KIVisning(INGEN_I_DEMOEN)
    # Story 3.7 (tillegg 1, spoersmaal 8): i den ekte versjonen er siste dag
    # uten rad en dag uten modell, og siden lenker til installasjonen. En
    # eldre dag kan ikke faa teksten senere (AD-7), saa der staar grunnen som
    # foer (gjennomgangen, ECH4, BH1).
    if visning.tilstand == INGEN_RAD and not g.get("eksempeltall") and detalj.dato == siste:
        # Story 9.34: er modellen klar, kommer teksten ved neste henting, uten lenken.
        if not modellen_er_klar():
            return KIVisning(INGEN_MODELL)
        # T1 (gruppens svar 10.12 kl. 11:40): bare naar siste dag kan faa teksten.
        return KIVisning(MODELLEN_ER_KLAR if kan_faa_teksten(siste) else MODELLEN_ER_KLAR_SENERE)
    return visning


def _boersdagen(
    poster: list,
    serier: dict[str, list],
    valg: Valg | None,
    siste: date | None,
    oversiktsleser,
    ledd,
    sortering: Sortering | None = None,
    *,
    poster_naa: list | None = None,
):
    """«Børsdagen kort fortalt» - story 10.6, FR-607, FR-601.

    Teksten er raden i KI-loggen for dagen tabellen viser, og vises bare naar
    grunnlaget i raden er det samme som grunnlaget regnet her av det siden
    viser: vurderingene som er lagret, kursene og hovedindeksen, for aksjene
    i lista (dagsgrunnlag.py). Webserveren leser bare (AD-10). En periode har
    ingen tekst (spoersmaal 1), og med KI av staar bare linja om det.
    Story 10.13 (G3 i kodegjennomgangen av v1): poster og serier er aksjene
    tabellen viser. Med «Vis dagen» er det lista den dagen, som hentingen
    laget grunnlaget i raden av (les_lista for dagen i fetch_prices.py), saa
    teksten ikke faller bort for dagene foer et bytte i lista. poster_naa er
    lista i dag, til linja om Min liste.
    Gjennomgangen av 10.6 (BH7, ECH11): bryteren tar med sorteringen
    tilbake, som perioden og dagen.
    Story 8.10b (BH3, ECH3): paa eller av leses med _ki_er_paa(), som paa
    aksjesiden, saa valget i Innstillinger gjelder begge."""
    er_paa = _ki_er_paa()
    bryter = {
        "er_paa": er_paa,
        "til": AV if er_paa else PAA,
        "tilbake": side_adresse(OVERSIKTEN, sortering, False, ledd, request.args.get("vis") == BARE_MIN),
    }
    if not er_paa:
        return {**bryter, "uten": DAGEN_AV}
    if valg is not None and valg.periode not in (SISTE, VELG):
        return {**bryter, "uten": PERIODEN_UTEN}
    dag = valg.dag if valg is not None and valg.periode == VELG else siste
    if dag is None:
        return {**bryter, "uten": DAGEN_UTEN}
    try:
        logg = SqliteKILogg(g.tilkobling, naa)
        rad = logg.les(Emne.dagen(dag))
        # Story 4.4: reserveteksten, bare naar kontrollen stoppet teksten (AD-10).
        reserve = logg.les_reserve(rad.emne) if rad is not None and not rad.besto and rad.tekst else None
        if rad is None:
            # Story 3.7 (tillegg 1, spoersmaal 8): uten rad i den ekte
            # versjonen sier linja naar teksten lages, med lenken, men bare
            # for siste dag (AD-7) og bare naar ingen aksje har en rad den
            # dagen, saa en maskin med modellen ikke faar linja (ECH4, ECH5).
            if g.get("eksempeltall") or dag != siste or andre_aksjer_har_ki_rad(g.tilkobling, dag, ""):
                return {**bryter, "uten": DAGEN_UTEN}
            # Story 9.34: er modellen klar, kommer teksten ved neste henting, uten lenken.
            if modellen_er_klar():
                # T1 (gruppens svar 10.12 kl. 11:40), som paa aksjesiden.
                klar = DAGEN_MODELLEN_ER_KLAR if kan_faa_teksten(dag) else DAGEN_MODELLEN_ER_KLAR_SENERE
                return {**bryter, "uten": klar}
            return {**bryter, "uten": DAGEN_UTEN_MODELL, "lenke": True}
        lager = SqliteIndekslager(g.tilkobling)
        symboler = lager.symboler()
        indeksserie = lager.serie(valgt_indeks(symboler)) if symboler else None
        lista = tuple(post.aksje for post in poster)

        # Story 2.17: bare kveldsradene, som grunnlaget i hentingen. En aksje
        # som kom inn i lista senere, kan ha en rad i ettertid for dagen.
        def kveldsraden(aksje):
            return None if i_ettertid(v := oversiktsleser.vurdering(aksje.symbol, dag)) else v

        vurderinger = {a.symbol: kveldsraden(a) for a in lista}
        # Story 10.10 (tillegget kl. 17:21): vurderingene foer dagen, lest som i hentingen.
        lageret = SqliteVurderingslager(g.tilkobling, naa, lista)
        tidligere = {a.symbol: lageret.les_periode(a.symbol, vanlig_fra(dag), dag) for a in lista}
        grunnlag = dagsgrunnlag(dag, lista, vurderinger, serier, indeksserie, tidligere=tidligere)
    except (RuntimeError, sqlite3.Error, UgyldigKIRad, ValueError) as feil:
        app.logger.warning("Teksten om dagen kunne ikke leses: %s: %s", type(feil).__name__, feil)
        return {**bryter, "uten": DAGEN_UTEN}
    visning = bygg_dagsvisning(rad, grunnlag, reserve)
    if not visning.vist:
        # Story 8.49 (gruppens svar 14.12 kl. 01:50 og 02:05): grunnen, når raden sier den.
        return {**bryter, "uten": visning.uten or DAGEN_UTEN}
    # Story 10.10, spoersmaal 10: Min liste er en linje appen skriver under
    # teksten, av lista slik den er naa, saa den aldri blir feil og teksten
    # ikke forsvinner naar lista endres (FR-607). Story 10.13: lista naa er
    # poster_naa, ogsaa naar grunnlaget er regnet av lista en valgt dag.
    lista_naa = lista if poster_naa is None else tuple(post.aksje for post in poster_naa)
    try:
        merkede = SqliteMinlistelager(g.tilkobling).merkede()
        vurderinger_naa = {
            a.symbol: vurderinger[a.symbol] if a.symbol in vurderinger else kveldsraden(a) for a in lista_naa
        }
    except (RuntimeError, sqlite3.Error, ValueError):
        merkede, vurderinger_naa = set(), {}
    min_liste = min_liste_linje(lista_naa, vurderinger_naa, merkede)
    # U171 (gruppens svar 14.12 kl. 19:03–19:06 og 22:26): er Min liste de
    # samme aksjene som lista, gjentar linja «Blant dem var», så den står ikke.
    if lista_naa and {a.symbol for a in lista_naa} <= set(merkede):
        min_liste = None
    return {
        **bryter,
        "tekst": visning.tekst,
        "modell": visning.modell,
        # Story 8.35: en eksempeltekst skrevet for hånd sier det, ikke «Laget av KI».
        "for_haand": visning.for_haand,
        # Story 4.4: reserveteksten har sitt eget merke, ikke «Laget av KI».
        "reserve": visning.reserve,
        "min_liste": min_liste,
    }


# Bare aksjesiden kan vaere maalet for bryteren. Alt annet gaar til /, ogsaa
# en adresse med tabulator eller linjeskift, som nettleseren ellers ville
# lest som en annen side (gjennomgangen, BH1, ECH).
# Story 8.16b: med en valgt dag ogsaa ?dag= og en dato. Datoen leses paa nytt
# av les_valg, saa en dag som ikke kan vises, gir 6 mnd og en beskjed.
# Story 8.41: ogsaa fra, slik med_fra koder den. Verdien leses med les_fra
# foer den settes paa igjen, saa bare en adresse appen selv bygger, foelger med.
_FRA_KODET = r"fra=[A-Za-z0-9%\-]{1,300}"
_TILBAKE = re.compile(
    r"/aksje/[A-Za-z0-9.\-]{1,20}(\?dag=[0-9]{4}-[0-9]{2}-[0-9]{2}(&" + _FRA_KODET + r")?|\?" + _FRA_KODET + r")?"
)
# Story 10.6: ogsaa oversikten, med perioden eller dagen (periodeledd), til
# «Børsdagen kort fortalt».
# Gjennomgangen av 10.6 (BH7, ECH11): ogsaa sorteringen, sorter= og orden=.
_TILBAKE_OVERSIKTEN = re.compile(
    r"/(\?(periode=[a-z0-9\-]{1,10}(&dag=[0-9]{4}-[0-9]{2}-[0-9]{2})?(&sorter=[a-z_]{1,20}&orden=[a-z]{1,10})?"
    r"|sorter=[a-z_]{1,20}&orden=[a-z]{1,10}))?"
)
BOERSDAGEN_ANKER = "boersdagen-kort-fortalt"
# Story 8.2a, a (U35, U36, gruppens svar 24.10 kl. 11:21): knappene som
# endrer noe paa aksjesiden, holder plassen, som pilene i historikken.
# Periodeknappene og «Velg dag» gaar til kursgrafen, og bryteren til
# KI-teksten.
GRAFANKER = "kursgrafen"
# Story 8.26 (gruppens ønske 11.11 kl. 19:36, tillegg 6): periodevalget på
# oversikten, i Min liste og på børsometeret holder plassen på samme måte.
PERIODEANKER = "perioden"
INNSTILLINGSANKER = {
    innstillinger.VIS_HJELP: "hjelp-valget",
    innstillinger.VIS_KI_TEKST: "ki-valget",
    innstillinger.VIS_NOTATER: "notater-valget",
}
app.jinja_env.globals["periodeanker"] = PERIODEANKER
KI_ANKER = "ki-teksten"


@app.post("/ki")
def ki_bryter():
    """Bryteren for KI-teksten (FR-601, svar 4): en informasjonskapsel, og
    tilbake til siden den kom fra. Bare en sti paa samme side godtas."""
    # En annen side kan ikke slaa bryteren: kommer forespoerselen med Origin,
    # maa den vaere denne siden (gjennomgangen, BH2, ECH).
    opphav = request.headers.get("Origin")
    if opphav is not None and opphav.rstrip("/") != request.host_url.rstrip("/"):
        abort(403)
    til = AV if request.form.get("til") == AV else PAA
    # Story 8.10b (FR-110, FR-601): valget i basen, som Innstillinger viser,
    # så de to aldri viser hver sin verdi. Kapselen skrives fortsatt.
    # Gjennomgangen (BH1, ECH1, ECH2): kan valget ikke skrives i basen,
    # settes heller ikke kapselen, og siden sier at basen ikke kan brukes, så
    # bryteren og Innstillinger aldri viser hver sin verdi.
    if g.get("basefeil") or not _lagre_ki(til):
        return _basen_kan_ikke_aapnes()
    tilbake = request.form.get("tilbake", "/")
    # Gjennomgangen av 10.6 (ECH12): uten tilbake gaar bryteren til / som foer.
    if "tilbake" not in request.form:
        tilbake = ""
    if _TILBAKE.fullmatch(tilbake):
        kom = les_fra(_ett(parse_qs(urlsplit(tilbake).query), FRA))
        uten = tilbake.split(f"&{FRA}=")[0].split(f"?{FRA}=")[0]
        tilbake = med_fra(uten, kom.adresse if kom.kjent else None) + f"#{KI_ANKER}"
    elif _TILBAKE_OVERSIKTEN.fullmatch(tilbake):
        # Gjennomgangen av 10.6 (BH7, ECH11): ogsaa sorteringen. Adressen
        # bygges paa nytt av det som er kjent, som etter merkingen.
        tilbake = tilbake_etter_merking(tilbake) + f"#{BOERSDAGEN_ANKER}"
    else:
        tilbake = "/"
    svar = redirect(tilbake, code=303)
    svar.set_cookie(KAPSEL, til, max_age=365 * 24 * 3600, samesite="Lax", httponly=True, secure=request.is_secure)
    return svar


# Story 8.3: bare oversikten og Min liste kan vaere maalet etter en merking,
# med sorteringen og «Alle» i Min liste. Adressen bygges paa nytt av det som
# er kjent, og alt annet gaar til samme side uten valg, eller til /. Tegnene
# sjekkes foerst, fordi urlsplit fjerner tabulator og linjeskift, som
# nettleseren ellers kunne lest som en annen side (som _TILBAKE over).
_TILBAKE_TEGN = re.compile(r"[A-Za-z0-9/?=&\-]{1,100}")
OVERSIKTEN = "/"
MIN_LISTE = "/min-liste"
ALLE = "alle"
# Story 8.23 (tillegg 2, gruppens svar kl. 14:53 og 14:59): «Min liste» over
# «Aksjene» filtrerer tabellen på oversikten, med ?vis=min.
BARE_MIN = "min"
# Story 8.36 (gruppens svar 05.12 kl. 15:30 og 23:23): stedet hoppene ved
# tabellen lander, paa oversikten og i Min liste. Id-en staar i index.html.
AKSJETOPPEN = "aksjetoppen"
# Det skjemaet sender i «til»: merk aksjen, eller ta merket bort.
MERK = "merk"
FJERN = "fjern"


def tilbake_etter_merking(tekst: str | None) -> str:
    """Adressen merkingen sender tilbake til: samme side med sorteringen."""
    if not tekst or not _TILBAKE_TEGN.fullmatch(tekst):
        return OVERSIKTEN
    deler = urlsplit(tekst)
    if deler.scheme or deler.netloc or deler.path not in (OVERSIKTEN, MIN_LISTE):
        return OVERSIKTEN
    valg = parse_qs(deler.query)
    return side_adresse(
        deler.path,
        Sortering.fra_adressen(_ett(valg, "sorter"), _ett(valg, "orden")),
        deler.path == MIN_LISTE and _ett(valg, "vis") == ALLE,
        _periodeledd_fra(deler.path, _ett(valg, "periode"), _ett(valg, "dag")),
        deler.path == OVERSIKTEN and _ett(valg, "vis") == BARE_MIN,
    )


_DAG_I_ADRESSEN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _periodeledd_fra(sti: str, periode: str | None, dag: str | None) -> tuple[str, ...]:
    """Story 8.17a: perioden og dagen merkingen sender tilbake til, bare
    kjente koder. Siden leser dem på nytt. Story 8.17b: også Min liste."""
    if sti not in (OVERSIKTEN, MIN_LISTE) or periode not in PERIODENE or periode == SISTE:
        return ()
    if periode == VELG:
        # Gjennomgangen av 8.41 (BL3, ECH3): også en dato som finnes, som
        # boersometer_adresse, så de tre sidene leses likt i les_fra.
        gyldig = dag and _DAG_I_ADRESSEN.fullmatch(dag) and _gyldig_dato(dag)
        return (f"periode={VELG}", f"dag={dag}") if gyldig else ()
    return (f"periode={periode}",)


def _ett(valg: dict[str, list[str]], navn: str) -> str | None:
    verdier = valg.get(navn, [])
    return verdier[0] if len(verdier) == 1 else None


def side_adresse(
    sti: str, sortering: Sortering | None, alle: bool = False, periode: tuple[str, ...] = (), bare_min: bool = False
) -> str:
    """Adressen til oversikten eller Min liste, med «Alle», perioden og
    dagen (story 8.17a) og sorteringen. Story 8.23: med «Min liste» på
    oversikten (bare_min)."""
    valg = []
    if alle:
        valg.append(f"vis={ALLE}")
    if bare_min and sti == OVERSIKTEN:
        valg.append(f"vis={BARE_MIN}")
    valg += periode
    if sortering is not None:
        valg += [f"sorter={sortering.kolonne}", f"orden={sortering.orden}"]
    return sti + ("?" + "&".join(valg) if valg else "")


# --- Story 8.41: hvor man kom fra ------------------------------------------

# Gruppens svar 08.12 kl. 16:55 og 17:44: lenkene til aksjesiden og til «Følg
# en aksje» sier hvor de kom fra, i leddet fra. Verdien er adressen til siden
# man sto paa, og den brukes aldri som den er: den leses mot den lukkede lista
# under og bygges paa nytt av kjente koder, og bare en verdi som er lik det
# appen selv bygger, gjelder. Alt annet er som ingen fra: Markedsoversikt og /.
FRA = "fra"
BOERSOMETERET = "/boersometer"
# Stien, knappen i stripa (aktiv) og navnet paa lenken.
FRA_SIDENE = {
    OVERSIKTEN: (OVERSIKT, "Markedsoversikt"),
    BOERSOMETERET: (BOERSOMETER, "Børsometer"),
    MIN_LISTE: (MIN_LISTE_SIDE, "Min liste"),
}


@dataclass(frozen=True)
class KomFra:
    """Siden man kom fra: knappen i stripa, navnet og adressen. kjent er
    False naar adressen ikke hadde en fra appen kjenner."""

    side: str
    navn: str
    adresse: str
    kjent: bool


INGEN_FRA = KomFra(OVERSIKT, "Markedsoversikt", OVERSIKTEN, False)


def boersometer_adresse(periode: str | None, dag: str | None) -> str:
    """Adressen til Børsometer med dagen eller perioden, bare kjente koder."""
    if dag and _DAG_I_ADRESSEN.fullmatch(dag) and _gyldig_dato(dag):
        return f"{BOERSOMETERET}?periode={VELG}&dag={dag}"
    if periode in PERIODENE and periode not in (SISTE, VELG):
        return f"{BOERSOMETERET}?periode={periode}"
    return BOERSOMETERET


def les_fra(verdi: str | None) -> KomFra:
    """Siden man kom fra, lest av leddet fra. Tegnene og lengden sjekkes
    foerst, som i tilbake_etter_merking, saa stien mot den lukkede lista, og
    adressen bygges paa nytt. Er den ikke lik verdien, gjelder den ikke."""
    if not isinstance(verdi, str) or not _TILBAKE_TEGN.fullmatch(verdi):
        return INGEN_FRA
    deler = urlsplit(verdi)
    # _TILBAKE_TEGN har verken «:» eller «#», så verdien kan ikke ha et skjema
    # eller et anker (gjennomgangen av 8.41, BL6). «//» kan gi en vert.
    if deler.netloc or deler.path not in FRA_SIDENE:
        return INGEN_FRA
    if deler.path == BOERSOMETERET:
        valgene = parse_qs(deler.query)
        bygget = boersometer_adresse(_ett(valgene, "periode"), _ett(valgene, "dag"))
    else:
        bygget = tilbake_etter_merking(verdi)
    if bygget != verdi:
        return INGEN_FRA
    side, navn = FRA_SIDENE[deler.path]
    return KomFra(side, navn, bygget, True)


def _kom_fra(skjema: bool = False) -> KomFra:
    """fra i adressen, eller i skjemaet. Staar leddet to ganger, gjelder
    ingen av dem."""
    verdier = (request.form if skjema else request.args).getlist(FRA)
    return les_fra(verdier[0]) if len(verdier) == 1 else INGEN_FRA


def med_fra(adresse: str, fra: str | None) -> str:
    """Adressen med leddet fra, kodet. fra er en adresse les_fra har bygget.
    Oversikten uten valg (/) settes ikke paa: det er det samme som ingen fra,
    saa lenkene derfra er som foer 8.41."""
    if not fra or fra == OVERSIKTEN:
        return adresse
    return adresse + ("&" if "?" in adresse else "?") + f"{FRA}={kod_ledd(fra)}"


def aksjelenke(symbol: str, dag: str | None = None) -> str:
    """Lenken til aksjesiden fra siden som vises, med hvor den kom fra: siden
    selv paa oversikten, Børsometer og Min liste, og det aksjesiden kom fra
    paa aksjesiden. Malene bygger aldri leddet selv."""
    return med_fra(f"/aksje/{symbol}" + (f"?dag={dag}" if dag else ""), g.get("fra_aksje"))


def investorlenke(symbol: str) -> str:
    """Lenken til investorsiden i demoen, med hvor aksjesiden kom fra."""
    return med_fra(f"/investorside/{symbol}", g.get("fra_aksje"))


def folglenke(kode: str | None = None, bytt: str | None = None) -> str:
    """Lenken til «Følg en aksje» fra oversikten, Min liste og siden selv."""
    ledd = urlencode([(navn, verdi) for navn, verdi in (("kode", kode), ("bytt", bytt)) if verdi])
    return med_fra("/folg" + (f"?{ledd}" if ledd else ""), g.get("fra_folg"))


app.jinja_env.globals["aksjelenke"] = aksjelenke
app.jinja_env.globals["investorlenke"] = investorlenke
app.jinja_env.globals["folglenke"] = folglenke
# Gjennomgangen av 8.41 (BL4, ECH6): periodevalget koder leddene som med_fra.
app.jinja_env.filters["ledd"] = kod_ledd


@app.context_processor
def _hvor_man_kom_fra():
    """Lenken øverst paa aksjesiden og kanten i stripa (kom_fra), og leddet
    valgene paa aksjesiden tar med (fra_ledd)."""
    return {"kom_fra": g.get("kom_fra") or INGEN_FRA, "fra_ledd": g.get("fra_ledd")}


def _fra_til_folg(kom: KomFra) -> str | None:
    """Adressen «Følg en aksje» tar med i fra, eller None. Børsometer er ikke
    en vei inn dit, og oversikten uten valg (/) er det samme som ingen fra
    (avvik 1). Siden, skjemaet og et avvist forsøk bruker denne."""
    return kom.adresse if kom.kjent and kom.side != BOERSOMETER and kom.adresse != OVERSIKTEN else None


def _folg_tilbake(kom: KomFra, bytt: bool) -> tuple[str, str, str]:
    """Navnet, adressen og knappen i stripa for veien tilbake fra «Følg en
    aksje». Uten fra er det som foer 8.41: Min liste ved et bytte, ellers
    oversikten. Gjennomgangen av 8.41 (BL2, ECH4): fra=/ er som ingen fra,
    som i skjemaet, så et bytte med fra=/ går tilbake til Min liste."""
    if _fra_til_folg(kom) is None:
        if bytt:
            return "Min liste", VALG_TILBAKE["min_liste"], MIN_LISTE_SIDE
        return "Markedsoversikt", VALG_TILBAKE["oversikten"], OVERSIKT
    anker = "din-egen-liste" if kom.side == MIN_LISTE_SIDE else "dine-egne-aksjer"
    return kom.navn, f"{kom.adresse}#{anker}", kom.side


def _tatt_ut_av_lista(symbol: str) -> bool:
    """Story 10.13 (G4): staar symbolet i basen som en aksje som er tatt ut
    av lista? Bare lesing, gjennom porten."""
    try:
        leser = hent_oversiktsleser()
        post = leser.post(symbol) if leser is not None else None
    except (*BASEFEIL, ValueError):
        return False
    return post is not None and post.ut is not None


@app.post("/min-liste/merk")
def merk():
    """Stjernen - story 8.3, FR-101, AD-3, AD-10. Merker aksjen eller tar
    merket bort, og sender tilbake til samme side med sorteringen (303).

    Som bryteren for KI-teksten: kommer forespoerselen med Origin, maa den
    vaere denne siden. Webserveren skriver bare tabellen min_liste, gjennom
    porten, og henter aldri noe (AD-10).
    """
    opphav = request.headers.get("Origin")
    if opphav is not None and opphav.rstrip("/") != request.host_url.rstrip("/"):
        abort(403)
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    if g.get("tilkobling") is None:
        abort(404)
    til = request.form.get("til")
    if til not in (MERK, FJERN):
        abort(400)
    symbol = request.form.get("symbol", "")
    try:
        lager = SqliteMinlistelager(g.tilkobling)
        (lager.merk if til == MERK else lager.fjern)(symbol)
    except UkjentAksje:
        # Story 10.13 (G4 i kodegjennomgangen av v1): en aksje som er tatt ut
        # av lista, staar i basen, men kan ikke merkes. Knappen vises ikke
        # for den, og en side som sto aapen foer byttet, sendes tilbake uten
        # at noe skrives, ikke til en engelsk feilside. Et symbol som ikke
        # staar i basen, gir 400 som foer.
        if not _tatt_ut_av_lista(symbol):
            abort(400)
    except BASEFEIL as feil:
        g.basefeil = _basefeil(feil)
        return _basen_kan_ikke_aapnes()
    # Gjennomgangen (BH5): tilbake til raden, ikke til toppen av siden.
    # Symbolet er godtatt av porten, saa ankeret har bare kjente tegn.
    adresse = tilbake_etter_merking(request.form.get("tilbake"))
    # Story 8.2b, a (U29): tas aksjen ut av Min liste uten «Alle», er raden
    # borte, saa siden sender tilbake til tabellen.
    deler = urlsplit(adresse)
    vis = _ett(parse_qs(deler.query), "vis")
    # Story 8.23: også oversikten med «Min liste», der raden forsvinner.
    borte = til == FJERN and (
        (deler.path == MIN_LISTE and vis != ALLE) or (deler.path == OVERSIKTEN and vis == BARE_MIN)
    )
    # Story 8.36: til overskriften «Aksjene» og knappene rett over tabellen
    # (#aksjetoppen), ikke til selve tabellen, saa «Alle» og «Min liste» synes.
    return redirect(adresse + (f"#{AKSJETOPPEN}" if borte else f"#rad-{symbol}"), code=303)


# --- Story 2.12: velge og bytte aksjer -------------------------------------


def _valglager() -> valg.Valglager | None:
    """Valglageret for basen siden leser, eller None naar basen ikke har
    tabellene fra 0010 ennaa (en base en versjon bak). Bare lesing her."""
    tilkobling = g.get("tilkobling")
    if tilkobling is None or not valg.har_tabellene(tilkobling):
        return None
    return valg.Valglager(tilkobling, naa)


def _omsetningen(medianene: dict, symbol: str) -> tuple[float | None, date | None, bool]:
    """Story 8.11c (spørsmål 9 i 8.11b): medianen for merket «Utenfor
    målingen», den samme som i de ferdige listene. Gir (median i NOK eller
    None, dagen, regnet av kursene). Story 10.14 (G12 i kodegjennomgangen av
    v1): utregningen står i ferdige_lister.omsetningen, som hentingen også
    bruker."""
    return ferdige_lister.omsetningen(g.tilkobling, medianene, symbol)


def _medianene() -> dict:
    """Story 8.11c: medianene av kursene, regnet én gang per forespørsel
    (gjennomgangen, BH4, ECH2)."""
    if "medianene" not in g:
        g.medianene = ferdige_lister.medianene(g.get("tilkobling"))
    return g.medianene


def _egne() -> dict | None:
    """«Dine egne aksjer» og «Din egen liste», regnet én gang per forespørsel.
    Gjennomgangen av 8.11c (BH4, ECH2): siden og context processoren brukte
    hver sin utregning, med de ferdige listene og medianene to ganger."""
    if "egne" not in g:
        g.egne = _egne_regnet()
    return g.egne


def _egne_regnet() -> dict | None:
    """«Dine egne aksjer» og «Din egen liste» - story 2.12 (utdraget 08.11
    §1 og §2). Bare lesing (AD-10): aksjene i lista, ønskene som venter, og
    omsetningen fra 2.13."""
    lager = _valglager()
    if lager is None:
        return None
    try:
        # Gruppen så «ASA» i «Dine egne aksjer» og i kortene i «Din egen liste»
        # 14.12 kl. 21:33: navnene uten « ASA», som ellers i appen.
        lista = [replace(a, navn=visningsnavn(a.navn)) for a in lager.i_lista()]
        ventende = lager.ventende()
        egne = lager.egne()
        fjernes = {o.symbol: o.id for o in ventende if o.handling == valg.FJERN}
        # Story 9.28: en egen aksje som bare er tatt inn, står ikke som «Hentet».
        tatt_inn = _tatt_inn_uten_kurser()
        medianene = _medianene()
        # Story 10.14 (G12 i kodegjennomgangen av v1): merket for aksjene i
        # lista fra samme funksjon som hentingen sender merket til modellen med.
        merkede = ferdige_lister.egne_utenfor(g.tilkobling, medianene)
        rader = []
        for aksje in lista:
            if aksje.symbol in egne:
                omsetningen = _omsetningen(medianene, aksje.symbol)
                rader.append(
                    {
                        "symbol": aksje.symbol,
                        "navn": aksje.navn,
                        # Story 8.22 (spørsmål 3): den faste bransjen med en gang.
                        "sektor": ferdige_lister.fast_bransje(aksje.symbol) or aksje.sektor,
                        "status": "fjernes"
                        if aksje.symbol in fjernes
                        else "tatt_inn"
                        if aksje.symbol in tatt_inn
                        else "hentet",
                        "kursene_kommer": tatt_inn.get(aksje.symbol),
                        "oenske": fjernes.get(aksje.symbol),
                        "utenfor": aksje.symbol in merkede,
                        "omsetningen": omsetningen,
                    }
                )
        for o in ventende:
            if o.handling == valg.FOLG:
                omsetningen = _omsetningen(medianene, o.symbol)
                rader.append(
                    {
                        "symbol": o.symbol,
                        "navn": visningsnavn(o.navn),
                        "sektor": ferdige_lister.fast_bransje(o.symbol) or o.sektor,
                        "status": "venter",
                        "oenske": o.id,
                        "utenfor": valg.utenfor_maalingen(omsetningen[0]),
                        "omsetningen": omsetningen,
                    }
                )
        folg = sum(o.handling == valg.FOLG for o in ventende)
        antall = len(lista) + folg - len(fjernes)
        sist, neste, igjen = valg.kallene(len(lista), folg, len(fjernes))
        # Gjennomgangen (VG4): neste henting med én aksje til, regnet her og
        # ikke i malen.
        _, med_en, igjen_med_en = valg.kallene(len(lista), folg + 1, len(fjernes))
        utenfor_tekst = {}
        for rad in rader:
            if rad["utenfor"]:
                # Gjennomgangen (BH6): omsetningen fra raden, ikke lest på nytt.
                median, maalt, kursene = rad["omsetningen"]
                utenfor_tekst[rad["symbol"]] = valg.utenfor_tekst(median, maalt, kursene=kursene)
        egne_i_lista = len(egne)
        # Story 8.11: de ferdige listene, med merket for omsetningen.
        # Story 8.28 (FR-412): og «De 18 mest omsatte» (8.53: var 15) på hele børsen, av de
        # samme radene, regnet én gang.
        ferdige, mest_omsatte = ferdige_lister.begge(g.tilkobling)
        # Story 8.26 (tillegg 14): aksjene appen følger, samlet etter bransje i
        # rekkefølgen på børsometeret; en ukjent bransje sist.
        rang = {b: i for i, b in enumerate(BRANSJER)}
        grupper: dict[str, list] = {}
        for aksje in lista:
            bransje = ferdige_lister.fast_bransje(aksje.symbol) or aksje.sektor or "Uten bransje"
            grupper.setdefault(bransje, []).append(aksje)
        return {
            "grupper": sorted(grupper.items(), key=lambda par: (rang.get(par[0], len(rang)), par[0])),
            "egne_symboler": frozenset(egne),
            "ferdige": ferdige,
            # Story 8.46 (gruppens svar 13.12 kl. 21:32): så lenge boersliste
            # er tom, sier steg 3 at lista over Oslo Børs ikke er hentet ennå.
            "boerslista_tom": valg.boerslista_er_tom(g.tilkobling),
            "boerslista_ikke_hentet": boerslista.IKKE_HENTET,
            "mest_omsatte": mest_omsatte,
            # Gjennomgangen av 8.53 (TH1): navnet regnes av valg.TAK når siden vises.
            "mest_omsatte_navn": ferdige_lister.mest_omsatte_navn(),
            "mest_omsatte_noekkel": ferdige_lister.MEST_OMSATTE_NOEKKEL,
            "ferdige_utenfor": frozenset(
                a.symbol
                for liste in (*ferdige.values(), mest_omsatte)
                for a in liste
                if valg.utenfor_maalingen(a.median)
            ),
            "rader": rader,
            "symboler": frozenset(r["symbol"] for r in rader if r["status"] != "venter"),
            "utenfor": frozenset(r["symbol"] for r in rader if r["utenfor"]),
            "utenfor_tekst": utenfor_tekst,
            "antall_egne": sum(r["status"] != "fjernes" for r in rader),
            "antall": antall,
            # Story 8.34 (gruppens svar 06.12 kl. 18:00): lista nå. antall er
            # lista etter neste henting, og når de to er ulike, sier sidene
            # begge: «følger 18 nå, 14 etter neste henting».
            "antall_naa": len(lista),
            "tak": valg.TAK,
            "full": antall >= valg.TAK,
            "lista": lista,
            "fjernes": fjernes,
            # Story 8.23 (tillegg 2): alle endringene som venter på hentingen,
            # også å fjerne en av de faste og en ferdig liste, til meldingen øverst.
            "ventende": len(ventende),
            "kall": {
                "faste": len(lista) - egne_i_lista,
                "egne": egne_i_lista,
                "indeks": valg.INDEKSKALL,
                "margin": valg.KVOTE - len(lista) - valg.INDEKSKALL,
                "sist": sist,
                "neste": neste,
                "igjen": igjen,
                "med_en": med_en,
                "igjen_med_en": igjen_med_en,
                # Tillegg 4 (gjennomgangen, BH3): kvoten i steg 2. Story 8.23 (A7): tallene i
                # «Følg flere aksjer» regnes av kvoten, taket og lista, ikke skrevet for hånd.
                "kvote": valg.KVOTE,
                "per_aksje": valg.KALL_PER_AKSJE,
                "igjen_med_taket": valg.KVOTE - valg.TAK * valg.KALL_PER_AKSJE - valg.INDEKSKALL,
            },
            # Story 8.22, tillegg 4 (svaret kl. 22:50): status for nøkkelen i
            # steg 2, regnet av siste henting, uten kall og uten .env (AD-10).
            "henting": valg.siste_henting(g.tilkobling),
        }
    except (*BASEFEIL, ValueError) as feil:
        app.logger.warning("Valget kunne ikke leses: %s: %s", type(feil).__name__, feil)
        return None


# Bare oversikten og Min liste er maal etter et valg.
# Story 8.33: «Angre» i kortene per bransje i Min liste sender brukeren tilbake
# til overskriften rett over kortene.
VALG_TILBAKE = {
    "oversikten": "/#dine-egne-aksjer",
    "min_liste": "/min-liste#din-egen-liste",
    "folg_flere": "/min-liste#folg-flere",
}


def _samme_side() -> None:
    """Som bryteren og stjernen: kommer forespoerselen med Origin, maa den
    vaere denne siden."""
    opphav = request.headers.get("Origin")
    if opphav is not None and opphav.rstrip("/") != request.host_url.rstrip("/"):
        abort(403)


# Story 8.22 (spørsmål 1): grunnen når en aksje ikke har en bransje i lista.
INGEN_BRANSJE = "Aksjen har ingen bransje i lista over Oslo Børs, så den kan ikke følges."


# Story 8.38 (AK10): hvorfor lista på «Følg en aksje» er tom. Teksten for en
# knapp med 0, og ellers den fra før.
INGEN_TREFF = "Ingen aksjer passer med søket og filteret."


def tomme_grunner(grense: float | None = None, nedre: float | None = None) -> dict[str, str]:
    # Story 8.43 (AK3): en grunn for hvert nivå, med navnet på knappen fra
    # omsetningsfilter() og grensene fra valg.py.
    g, n = ferdige_lister.nivaagrensene(grense, nedre)
    knapp = dict(ferdige_lister.omsetningsfilter(grense, nedre))
    return {
        ferdige_lister.IKKE_MAALT: "Alle aksjene er målt, så ingen står under «Ikke målt ennå».",
        ferdige_lister.OVER: f"Ingen av aksjene er målt over {g} MNOK, så ingen står under «{knapp[ferdige_lister.OVER]}».",
        ferdige_lister.MELLOM: (
            f"Ingen av aksjene er målt mellom {n} og {g} MNOK, så ingen står under «{knapp[ferdige_lister.MELLOM]}»."
        ),
        ferdige_lister.LAV: f"Ingen av aksjene er målt under {n} MNOK, så ingen står under «{knapp[ferdige_lister.LAV]}».",
    }


def _tom_grunn(valgt_omsetning: str, per_omsetning: Counter) -> str:
    if valgt_omsetning and not per_omsetning.get(valgt_omsetning):
        return tomme_grunner()[valgt_omsetning]
    return INGEN_TREFF


@app.route("/folg")
def folg_side():
    """«Følg en aksje» og «Bytt ut» - story 2.12, utdraget §1 og §2. En side
    med skjema, ikke en dialog med skript (spørsmål 8). Bare lesing.
    Story 8.22: alle aksjene som kan følges, med filter på bransje og
    omsetning. Tillegg 3: sorteringen i stedet for de tre forslagene."""
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    lager = _valglager()
    if lager is None:
        abort(404)
    egne = _egne()
    kode = (request.args.get("kode") or "").strip().upper()
    bytt = (request.args.get("bytt") or "").strip().upper() or None
    # Story 8.41: hvor man kom fra, til lenkene tilbake og knappen i stripa.
    kom = _kom_fra()
    g.fra_folg = _fra_til_folg(kom)
    sok = (request.args.get("q") or "").strip()[:40]
    i_lista = {a.symbol: a for a in egne["lista"]} if egne else {}
    gammel = i_lista.get(bytt) if bytt else None
    valgt = lager.boersaksje(kode) if kode else None
    # Gruppens svar 14.12 kl. 19:20: navnet vises uten « ASA» på slutten, også
    # i spørsmålet «Følge …?» og teksten om byttet. Basen har navnet som før.
    if valgt is not None:
        valgt = replace(valgt, navn=visningsnavn(valgt.navn))
    # Story 8.35 (gruppens svar 07.12 kl. 20:55 og 21:00): når lista er full,
    # viser siden søket og lista med teksten om full liste øverst, også for en
    # adresse med en aksje og etter et forsøk som ble avvist. Et bytte tar
    # ingen ny plass og går som før.
    if valgt is not None and gammel is None and egne and egne["full"]:
        valgt = None
    omsetning = None
    # Story 8.11c: samme median som i de ferdige listene og merket. Story
    # 8.22: lista viser omsetningen for alle, så den regnes alltid.
    medianene = _medianene()
    if valgt is not None:
        median, maalt, kursene = _omsetningen(medianene, valgt.kode)
        omsetning = {
            "median": median / 1_000_000 if median is not None else None,
            "maalt": maalt,
            "kursene": kursene,
            "utenfor": valg.utenfor_maalingen(median),
        }
    # Story 8.22: hele lista og filteret på bransje og omsetning (spørsmål 6).
    # Tillegg 3 (svarene 10.11 kl. 22:44): sorteringen i stedet for de tre
    # forslagene. Et ukjent valg i adressen er «Alle», og en ukjent sortering
    # er «Mest omsatt først».
    # Tillegg 3: flere bransjer samtidig, i samme rekkefølge som brikkene.
    # Ukjente valg i adressen hoppes over. «Alle» er en lenke uten bransjene,
    # med søket, omsetningen, sorteringen og byttet.
    i_adressen = set(request.args.getlist("bransje"))
    valgte_bransjer = [b for b in valg.BRANSJENE if b in i_adressen]
    # Gjennomgangen (ECH4): ikke feil= eller ukjente parametre.
    uten_bransjer = urlencode(
        [(k, v) for k, v in request.args.items(multi=True) if k in ("q", "omsetning", "sorter", "bytt")]
        + ([(FRA, g.fra_folg)] if g.fra_folg else [])
    )
    valgt_omsetning = request.args.get("omsetning") or ""
    if valgt_omsetning not in {v for v, _ in ferdige_lister.omsetningsfilter()}:
        valgt_omsetning = ""
    valgt_sortering = request.args.get("sorter") or ""
    if valgt_sortering not in {v for v, _ in ferdige_lister.SORTERINGER}:
        valgt_sortering = ferdige_lister.OMSATT
    alle, rader, treff, filtrert, per_bransje, per_omsetning = [], [], set(), set(), Counter(), Counter()
    if valgt is None:
        opptatt = set(i_lista) | {o.symbol for o in lager.ventende() if o.handling == valg.FOLG}
        alle = ferdige_lister.foelgbare(g.tilkobling, opptatt, medianene)
        # Story 8.26 (gruppens svar 11.11 kl. 22:04, tillegg 17): alle radene
        # står i siden, så skriptet kan filtrere og sortere med en gang;
        # filtrert og treff sier hvilke som vises uten skriptet.
        # Story 8.46 (AK7): med et søk står treffene fra starten først, så
        # sorteringen, som filtrer() og FOLGLISTA.foran i hjelp.js.
        rader = ferdige_lister.soekeorden(ferdige_lister.sorter(alle, valgt_sortering), sok)
        filtrert = {a.kode for a in ferdige_lister.filtrer(alle, "", valgte_bransjer, valgt_omsetning)}
        treff = {a.kode for a in ferdige_lister.filtrer(alle, sok, valgte_bransjer, valgt_omsetning)}
        per_bransje = Counter(a.bransje for a in alle)
        # Story 8.38 (AK10, spørsmål 22): tallene på knappene under «Målt
        # omsetning» teller alle som kan følges, som bransjene.
        per_omsetning = Counter(ferdige_lister.omsetningsgruppe(a) for a in alle)
    # Gjennomgangen (ECH11): en aksje som alt er i lista, eller venter, kan
    # ikke følges, og siden sier det før skjemaet sendes.
    alt_fulgt = valgt is not None and (
        valgt.kode in i_lista or any(o.symbol == valgt.kode and o.handling == valg.FOLG for o in lager.ventende())
    )
    # Story 8.22 (svaret 10.11 kl. 13:38): bransjen er fast, og en aksje uten
    # bransje kan ikke følges (spørsmål 1).
    bransje = ferdige_lister.bransjen(g.tilkobling, valgt.kode) if valgt is not None else None
    # Story 8.41 (svaret 08.12 kl. 17:44, spørsmål 7): knappen som er fylt, og
    # lenkene tilbake, foelger hvor man kom fra.
    tilbake_navn, tilbake_adresse, aktiv = _folg_tilbake(kom, gammel is not None)
    # Story 8.38 (AK31, S1 fra 8.41): lenken til aksjesiden tar med det «Følg
    # en aksje» kom fra, gjennom aksjelenke.
    g.fra_aksje = g.fra_folg
    # Story 8.38 (AK11, spørsmål 23): «Vis alle» nullstiller søket og filtrene,
    # og beholder sorteringen, et bytte og hvor man kom fra.
    vis_alle = urlencode(
        [(k, v) for k, v in (("sorter", request.args.get("sorter") or ""), ("bytt", bytt or "")) if v]
        + ([(FRA, g.fra_folg)] if g.fra_folg else [])
    )
    return render_template(
        "folg.html",
        aktiv=aktiv,
        tilbake_navn=tilbake_navn,
        tilbake_adresse=tilbake_adresse,
        fra_folg=g.fra_folg,
        # Story 8.25 (spørsmål 7): siden i omvisningen er «Følg en aksje», ikke
        # oversikten, så omvisningen ikke tilbys her og stegene finner siden.
        omvisning_side="folg",
        sidesti="/folg",
        sok=sok,
        alle=alle,
        rader=rader,
        treff=treff,
        filtrert=filtrert,
        per_bransje=per_bransje,
        rang={b: i for i, b in enumerate(valg.BRANSJENE)},
        valgte_bransjer=valgte_bransjer,
        alle_bransjer="/folg" + (f"?{uten_bransjer}" if uten_bransjer else ""),
        valgt_sortering=valgt_sortering,
        sorteringer=ferdige_lister.SORTERINGER,
        omsatt=ferdige_lister.OMSATT,
        valgt_omsetning=valgt_omsetning,
        bransjene=valg.BRANSJENE,
        omsetningsfilter=ferdige_lister.omsetningsfilter(),
        omsetningsgruppe=ferdige_lister.omsetningsgruppe,
        per_omsetning=per_omsetning,
        omsetningslinje=valg.omsetningslinje(),
        utenfor_forklart=valg.UTENFOR_FORKLART,
        vis_alle="/folg" + (f"?{vis_alle}" if vis_alle else ""),
        tom_grunn=_tom_grunn(valgt_omsetning, per_omsetning),
        tomme_grunner=tomme_grunner(),
        ingen_treff=INGEN_TREFF,
        # Story 8.46: teksten i stedet for «0 aksjer …» så lenge boersliste er tom.
        boerslista_tom=valg.boerslista_er_tom(g.tilkobling),
        boerslista_ikke_hentet=boerslista.IKKE_HENTET,
        alt_fulgt=alt_fulgt,
        bransje=bransje,
        mill=1_000_000,
        valgt=valgt,
        omsetning=omsetning,
        gammel=gammel,
        egne=egne,
        grense=valg.GRENSE_MNOK,
        feil=request.args.get("feil"),
    )


@app.post("/folg")
def folg():
    """Ønsket om å følge en aksje, eller et bytte. Webserveren skriver bare
    oenske (AD-3) og henter aldri (AD-10)."""
    _samme_side()
    lager = _valglager()
    if lager is None:
        abort(404)
    kode = (request.form.get("kode") or "").strip().upper()
    bytt = (request.form.get("bytt") or "").strip().upper() or None
    # Story 8.41: skjemaet sender med hvor man kom fra.
    kom = _kom_fra(skjema=True)
    try:
        # Story 8.22 (svaret 10.11 kl. 13:38): bransjen er den faste, ikke et
        # felt i skjemaet. En aksje uten bransje avvises med grunnen.
        sektor = ferdige_lister.bransjen(g.tilkobling, kode)
        if sektor is None and lager.boersaksje(kode) is not None:
            raise valg.UgyldigValg(INGEN_BRANSJE)
        lager.folg(kode, sektor or "", bytt)
    except (valg.UgyldigValg, valg.ListaErFull) as feil:
        # Gjennomgangen (BH9, ECH9): samme side, med aksjen og byttet, og
        # grunnen. Kode og bytt er sjekket mot lista og tegnene foer de
        # settes i adressen.
        deler = {"feil": str(feil)}
        if lager.boersaksje(kode) is not None:
            deler["kode"] = kode
        if bytt and re.fullmatch(r"[A-Z0-9-]{1,20}", bytt):
            deler["bytt"] = bytt
        if fra_folg := _fra_til_folg(kom):
            deler[FRA] = fra_folg
        return redirect("/folg?" + urlencode(deler), code=303)
    return redirect(_folg_tilbake(kom, bool(bytt))[1], code=303)


# Story 8.54 (h): ordene i «Er du sikker?». Gjennomgangen (BL1, gruppens svar
# 21.12 kl. 17:51): klassen på linja står her, ved ordet, og malen får begge
# med linja, så ordene og klassene ikke er skrevet inn to steder.
BLIR_STAAENDE = "blir stående"
KOMMER_INN = "kommer inn"
FJERNES = "fjernes"
KLASSENE = {BLIR_STAAENDE: "blir-staaende", KOMMER_INN: "kommer-inn", FJERNES: "fjernes"}


@dataclass(frozen=True)
class Ferdiglinje:
    """Én linje i lista på «Er du sikker?»: aksjen og ordet, med klassen og
    om aksjen fjernes regnet av ordet (story 8.54, h, BL1)."""

    aksje: object
    endring: str

    @property
    def klasse(self) -> str:
        return KLASSENE[self.endring]

    @property
    def fjernes(self) -> bool:
        return self.endring == FJERNES


def endringene_i_lista(endringene: list[str]) -> str:
    """Antallene i innledningen på «Er du sikker?», som «2 kommer inn og 15
    fjernes». Gruppens svar 21.12 kl. 17:31: bare delene som ikke er 0, i
    rekkefølgen «kommer inn», «fjernes», «blir stående», bundet med med_og
    (regel 21). Tom når lista er tom."""
    return med_og([f"{n} {e}" for e in (KOMMER_INN, FJERNES, BLIR_STAAENDE) if (n := endringene.count(e))])


# Story 8.58: verdien knappen «Legg til i lista» sender i valg.
LEGG_TIL = "legg-til"


@app.get("/ferdig-liste")
def ferdig_liste_side():
    """Tillegg 3 til 8.22 (svarene 10.11 kl. 22:44): «Er du sikker?» før en
    ferdig liste blir lista, eller en bransjeliste legges til (8.58). Bare lesing; ingenting byttes før skjemaet
    sendes til POST /ferdig-liste. En bransje uten liste gir 404."""
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    egne = _egne()
    # Story 8.28: ?liste=mest-omsatte er «De 18 mest omsatte» (8.53: var 15), og ellers er
    # lista bransjen i ?bransje=, som før.
    mest = request.args.get("liste") == ferdige_lister.MEST_OMSATTE_NOEKKEL
    bransje = "" if mest else request.args.get("bransje", "")
    if not egne:
        aksjene = None
    elif mest:
        aksjene = egne["mest_omsatte"]
    else:
        aksjene = egne["ferdige"].get(bransje)
    if not aksjene:
        abort(404)
    # Story 8.42 (U144, spørsmål 13, gruppens svar 10.12 kl. 20:05): aksjene
    # som fjernes, står med navn, og ved hver står om den har et notatkort,
    # bare når «Notater» er på. Bare lesing.
    med_kort: frozenset[str] = frozenset()
    tilkobling = g.get("tilkobling")
    if tilkobling is not None and innstillinger.les(tilkobling)[innstillinger.VIS_NOTATER]:
        try:
            med_kort = frozenset(kort.notat.symbol for kort in SqliteNotatlager(tilkobling).alle_kort())
        except (*BASEFEIL, ValueError) as feil:
            app.logger.warning("Notatkortene kunne ikke leses: %s: %s", type(feil).__name__, feil)
    # Story 8.54 (h, gruppens svar 20.12 kl. 21:57): én liste, med én linje per
    # aksje og hva som skjer med den. Lista etter byttet først, i rekkefølgen
    # der, og så de som fjernes, i rekkefølgen de har i lista nå.
    i_lista = {a.symbol for a in egne["lista"]}
    etter = {a.symbol for a in aksjene}
    linjene = [Ferdiglinje(a, BLIR_STAAENDE if a.symbol in i_lista else KOMMER_INN) for a in aksjene]
    linjene += [Ferdiglinje(a, FJERNES) for a in egne["lista"] if a.symbol not in etter]
    # Story 8.58: hvem «Legg til i lista» legger til, regnet av den samme
    # funksjonen som skrivingen bruker. Bare for en bransje, og tom når ingen
    # kan legges til; da viser siden verken knappen eller teksten.
    legges_til: list[str] = []
    uten_plass = 0
    lager = None if mest else _valglager()
    if lager is not None:
        nye, uten_plass = lager.som_faar_plass([(a.symbol, bransje) for a in aksjene])
        navnene = {a.symbol: a.navn for a in aksjene}
        legges_til = [navnene[symbol] for symbol, _ in nye]
    return render_template(
        "ferdig_liste.html",
        legges_til=legges_til,
        legges_til_navn=med_og(legges_til),
        uten_plass=uten_plass,
        linjene=linjene,
        endringene=endringene_i_lista([l.endring for l in linjene]),
        med_kort=med_kort,
        aktiv="min_liste",
        sidesti="/ferdig-liste",
        egne=egne,
        legg_til=LEGG_TIL,
        bransje=bransje,
        mest=mest,
        aksjene=aksjene,
    )


@app.post("/ferdig-liste")
def bruk_ferdig_liste():
    """Story 8.11 (FR-108): en ferdig liste blir lista ved neste henting.
    Story 8.58: med valg=legg-til legges aksjene i en bransjeliste til i stedet.
    Bare oenske skrives (AD-3), og ingenting hentes (AD-10)."""
    _samme_side()
    lager = _valglager()
    if lager is None:
        abort(404)
    # Story 8.58: knappen «Legg til i lista» sender valg=legg-til, og «Bytt hele lista» sender ikke valg.
    legg_til = request.form.get("valg") == LEGG_TIL
    if "valg" in request.form and (not legg_til or "liste" in request.form):
        abort(400)
    # Story 8.28: «De 18 mest omsatte» (8.53: var 15) har flere bransjer, så hver aksje
    # følges med sin egen. En bransjeliste sender bransjen, som før.
    if request.form.get("liste") == ferdige_lister.MEST_OMSATTE_NOEKKEL:
        lista = ferdige_lister.mest_omsatte(g.tilkobling)
        aksjer = [(a.symbol, a.bransje) for a in lista]
    else:
        lista = ferdige_lister.lister(g.tilkobling).get(request.form.get("bransje", ""))
        aksjer = [(a.symbol, request.form["bransje"]) for a in lista or []]
    if not lista:
        abort(400)
    try:
        if legg_til:
            # Gruppens svar 28.12 kl. 16:56 (ECH2, 2a): alltid til Min liste etterpå, også når ingen ble lagt til.
            lager.legg_til_liste(aksjer)
        else:
            lager.bruk_liste(aksjer)
    except (valg.UgyldigValg, valg.ListaErFull):
        abort(400)
    return redirect(VALG_TILBAKE["min_liste"], code=303)


@app.post("/fjern")
def fjern_egen():
    """Ønsket om å fjerne en aksje fra lista ved neste henting."""
    _samme_side()
    lager = _valglager()
    if lager is None:
        abort(404)
    symbol = (request.form.get("symbol") or "").strip().upper()
    tilbake = request.form.get("tilbake")
    try:
        lager.fjern(symbol)
    except valg.UgyldigValg:
        abort(400)
    return redirect(VALG_TILBAKE.get(tilbake, VALG_TILBAKE["oversikten"]), code=303)


def _fjernes_i_kveld() -> frozenset[str]:
    """Aksjene med et ønske om å fjernes som ikke er tatt i bruk. Hentingen
    tar ønsket i bruk før kursene hentes, så de får ingen kurs i kveld."""
    try:
        lager = _valglager()
        if lager is None:
            return frozenset()
        return frozenset(o.symbol for o in lager.ventende() if o.handling == valg.FJERN)
    except (*BASEFEIL, ValueError):
        return frozenset()


@app.post("/angre")
def angre():
    """Angrer et ønske som ikke er tatt i bruk: raden i oenske slettes."""
    _samme_side()
    lager = _valglager()
    if lager is None:
        abort(404)
    try:
        lager.angre(int(request.form.get("id", "")))
    except valg.ListaErFull as feil:
        return redirect("/folg?" + urlencode({"feil": str(feil)}), code=303)
    except (ValueError, valg.UgyldigValg):
        abort(400)
    return redirect(VALG_TILBAKE.get(request.form.get("tilbake"), VALG_TILBAKE["oversikten"]), code=303)


# --- Story 8.10: «Innstillinger» -----------------------------------------


def _ki_er_paa() -> bool:
    """Story 8.10b: KI-teksten er på når raden i innstilling sier det. Uten
    raden (en base fra før 8.10b, eller ingen base) gjelder kapselen fra
    bryteren, som før, så valget ikke går tapt (spørsmål 1)."""
    rader = innstillinger.les_rader(g.get("tilkobling"))
    if innstillinger.VIS_KI_TEKST in rader:
        return rader[innstillinger.VIS_KI_TEKST]
    return ki_paa(request.cookies.get(KAPSEL))


def _lagre_ki(til: str) -> bool:
    """Valget i basen når den har tabellen. Bryteren og Innstillinger
    skriver begge her (FR-110). Gir False bare når basen har tabellen og
    skrivingen feilet; uten tabellen gjelder kapselen alene, som før 8.10b."""
    tilkobling = g.get("tilkobling")
    if not innstillinger.har_tabellen(tilkobling):
        return True
    try:
        innstillinger.sett(tilkobling, innstillinger.VIS_KI_TEKST, til == PAA)
    except sqlite3.Error as feil:
        app.logger.warning("KI-valget kunne ikke lagres: %s", type(feil).__name__)
        return False
    return True


@app.route("/innstillinger")
def innstillinger_side():
    """«Innstillinger» med «Vis hjelp» (FR-110, utdraget 08.11 §4). Bare lesing."""
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    return render_template(
        "innstillinger.html",
        aktiv="innstillinger",
        kan_lagres=innstillinger.har_tabellen(g.get("tilkobling")),
        # Story 2.28 del 2 (svar 3c): kallene til EODHD, ikke i demoen.
        kallene=None if demo_paa() else kallene_tekst(_kvotelesingen(), naa()),
        # Story 8.10b: samme verdi som bryteren ved KI-teksten.
        ki_er_paa=_ki_er_paa(),
        # Story 8.21: «Notater», i tabellen notatvalg fra 0012.
        notater_kan_lagres=innstillinger.har_tabellen(g.get("tilkobling"), "notatvalg"),
    )


@app.post("/innstillinger")
def lagre_innstilling():
    """Lagrer ett valg i tabellen innstilling, og sender tilbake til siden.
    Webserveren skriver bare den tabellen her (AD-3)."""
    _samme_side()
    if g.get("basefeil"):
        return _basen_kan_ikke_aapnes()
    tilkobling = g.get("tilkobling")
    if not innstillinger.har_tabellen(tilkobling):
        abort(404)
    navn = request.form.get("navn", "")
    til = request.form.get("til")
    # Gjennomgangen (BH7, ECH3): bare valgene siden viser. «Vis KI-tekst»
    # kommer i 8.10b.
    if navn not in innstillinger.PAA_SIDEN or til not in (PAA, AV):
        abort(400)
    # Story 8.21: «Notater» står i notatvalg, som en base fra før 0012 mangler.
    if not innstillinger.har_tabellen(tilkobling, innstillinger.TABELL[navn]):
        abort(404)
    # Story 8.26 (tillegg 6): tilbake til bryteren, så siden står i ro.
    # Gjennomgangen (ECH3): ankeret slås opp før noe skrives, med tittelen
    # for et valg uten anker.
    anker = INNSTILLINGSANKER.get(navn, "innstillinger-tittel")
    innstillinger.sett(tilkobling, navn, til == PAA)
    svar = redirect("/innstillinger#" + anker, code=303)
    if navn == innstillinger.VIS_KI_TEKST:
        # Story 8.10b: kapselen også, som bryteren ved teksten.
        svar.set_cookie(KAPSEL, til, max_age=365 * 24 * 3600, samesite="Lax", httponly=True, secure=request.is_secure)
    return svar


if __name__ == "__main__":
    # Story 3.4: --demo setter bryteren, saa kommandoen er lik i PowerShell
    # og i bash.
    les_flagg(sys.argv[1:])
    # Story 8.20c (U76, spoersmaal 20 i 8.20): uten debug, som skriptene og
    # Docker, som starter waitress.
    app.run(port=8000)
