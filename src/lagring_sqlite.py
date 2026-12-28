"""SQLite-adapterne for kursdata, vurderinger og KI-loggen - story 1.3, 1.6
og 4.3, FR-406, FR-408, FR-604, AD-4, AD-5 og AD-7. Story 8.3: merkingen i
Min liste (SqliteMinlistelager). Story 2.17: radene regnet i ettertid
(SqliteEttertidslager).

Skall: dette er en av filene som kjenner teknologi. Kjernen ser bare
portene, Kurslager med Kursrad og Vurderingslager med Vurdering og Grunn.

Adapteren tar en aapen tilkobling, ikke en filsti. Basen aapnes ett sted,
aapne_base (story 2.1b): den lager mappa, kobler til og kjoerer migrer(). Hvor
fila ligger, staar i BASE_STI. Hentekommandoen bruker aapne_base, og
webserveren skal gjoere det samme (2.2). Migrasjoner er ikke et eget steg.
Adapteren kjoerer ikke migrasjoner selv, men den nekter aa jobbe mot en base
som ikke staar paa siste versjon i MIGRASJONSKATALOG (story 1.5b, c). Den sjekker bare
versjonsnummeret, og bare naar den lages. Filnavn, innhold og en
skjema_versjon fra foer 1.5b kontrolleres av migrer(), som skal ha kjoert
foer adapteren tas i bruk.

Oversettelsen skjer her og ingen andre steder: dato er date inne i systemet og
"YYYY-MM-DD" i basen, hentet er datetime i UTC inne og ISO 8601 med
UTC-offset i basen. Ingen tekst slipper ut av porten.
"""

import json
import sqlite3
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import date, datetime
from pathlib import Path

from boersdag import forrige_boersdag, innevaerende_boersdag, norsk_dato
from indeksdata import HOVEDINDEKS, Indeks, kontroller_indeksskriving
from kilogg import AKSJE, DAG, Emne, IkkeInnevaerendeBoersdag, KIRad, Reservetekst, UgyldigKIRad
from kursdata import AKSJEUNIVERS, Aksje, Kursrad, kontroller_skriving, visningsnavn
from lagring_fil import DATA_KATALOG
from migrering import MigrasjonsFeil, migrer, siste_versjon, versjon
from minliste import UkjentAksje, kontroller_symbol
from notater import (
    HarKort,
    Kort,
    LikTekst,
    Notat,
    Notatlinje,
    UgyldigNotat,
    kontroller_dag,
    rens,
    sorter,
    sorter_kort,
    sorter_linjer,
)
from oversiktsdata import Oversiktspost
from vurderingsdata import Grunn, Vurdering

MIGRASJONSKATALOG = Path(__file__).resolve().parent / "migrasjoner"

# Story 2.1b: basen ligger i data/db/, oeyeblikksbildene i data/raa/ (se
# lagring_fil.RAA_KATALOG). Ingen annen kode skriver stiene.
BASE_STI = DATA_KATALOG / "db" / "ose.db"

# Story 3.4 (FR-411): demobasen er merket med PRAGMA application_id. Bare
# demokommandoen (src/demo.py) setter merket. Webserveren viser
# «Eksempeltall» naar basen har det, og hentingen nekter en base med det.
# 0x4F534544 er «OSED» i ASCII.
DEMOMERKE = 0x4F534544


def demo_sti() -> Path:
    """Demobasen ligger ved siden av den ekte basen, i data/db/demo.db.

    Regnes fra BASE_STI ved hvert kall, saa fixturen i tests/conftest.py,
    som flytter BASE_STI, ogsaa flytter demobasen.
    """
    return Path(BASE_STI).with_name("demo.db")


def les_merket(tilkobling: sqlite3.Connection) -> int:
    """application_id i basen. 0 naar den ikke er satt."""
    return tilkobling.execute("PRAGMA application_id").fetchone()[0]


def er_demobase(sti: Path) -> bool:
    """Om fila er en demobase. Leser bare, og lager aldri fila.

    En base som ikke finnes eller ikke kan leses, er ikke en demobase, saa
    hentingen gaar videre som foer (story 3.4).
    """
    sti = Path(sti)
    if not sti.is_file():
        return False
    try:
        tilkobling = aapne_base(sti, kjoer_migrasjoner=False, skrivebeskyttet=True)
        try:
            return les_merket(tilkobling) == DEMOMERKE
        finally:
            tilkobling.close()
    except (sqlite3.Error, OSError):
        return False


# Hvor lenge en tilkobling venter paa en laas foer den gir opp (story 2.2,
# BH7 i 2.1b). 5 sekunder er standarden i sqlite3, skrevet ut her saa den er et
# valg og ikke en tilfeldighet. Hentingen og webserveren kan naa bruke basen
# samtidig.
VENTETID_SEKUNDER = 5.0


def aapne_base(sti: Path, *, kjoer_migrasjoner: bool = True, skrivebeskyttet: bool = False) -> sqlite3.Connection:
    """Den ene aapningen av basen - story 2.1b og 2.2.

    Med kjoer_migrasjoner (standard) lages mappa, basen kobles til og
    migrer() kjoeres mot MIGRASJONSKATALOG, saa basen staar paa siste versjon
    naar kalleren faar den. Det gjoer hentingen, og webserveren gjoer det en
    gang per prosess (story 2.2).

    Uten kjoer_migrasjoner aapnes en base som finnes, med mode=rw: en fil som
    mangler, gir sqlite3.OperationalError i stedet for en ny, tom fil, og ingen
    mappe lages. Det bruker webserveren for hver forespoersel, fordi migrer()
    alltid tar skrivelaas. Versjonen kontrolleres av adapterne
    (_krev_siste_versjon).

    Feiler migreringen, lukkes tilkoblingen, og feilen gaar videre. Ingen
    annen kode i src/ kobler til basen selv. Kalleren eier tilkoblingen og
    lukker den.
    """
    sti = Path(sti)
    if not kjoer_migrasjoner:
        # Story 3.4: skrivebeskyttet aapner med mode=ro. Det bruker
        # er_demobase, som bare leser merket.
        modus = "ro" if skrivebeskyttet else "rw"
        return sqlite3.connect(sti.resolve().as_uri() + f"?mode={modus}", uri=True, timeout=VENTETID_SEKUNDER)
    if skrivebeskyttet:
        raise ValueError("skrivebeskyttet krever kjoer_migrasjoner=False")
    sti.parent.mkdir(parents=True, exist_ok=True)
    tilkobling = sqlite3.connect(sti, timeout=VENTETID_SEKUNDER)
    try:
        migrer(tilkobling, MIGRASJONSKATALOG)
    except BaseException:
        tilkobling.close()
        raise
    return tilkobling


def har_kurser(tilkobling: sqlite3.Connection) -> bool:
    """Om basen har minst en serie i kursserie - story 2.2.

    Webserveren viser den tomme tilstanden naar svaret er nei, i stedet for
    en oversikt uten rader.
    """
    return tilkobling.execute("SELECT 1 FROM kursserie LIMIT 1").fetchone() is not None


def _krev_siste_versjon(tilkobling: sqlite3.Connection, *, godta_en_versjon_bak: bool = False) -> None:
    """Felles for begge adapterne: basen skal staa paa siste versjon.

    Story 1.5b, c: ikke bare vaere migrert en gang. Med 0002 ville en base paa
    versjon 1 ellers blitt godtatt og lest med et skjema den ikke har.

    Story 2.8 (beslutningen 16.10 kl. 22:16): med godta_en_versjon_bak godtas
    ogsaa en base en versjon bak, til sjekken av basen foer kallene, saa den
    virker naar en ny migrasjon er flettet og basen ennaa ikke er migrert.
    Bare paa en tilkobling med PRAGMA query_only, saa en skriver aldri faar en
    base med et skjema den ikke kjenner.
    """
    if godta_en_versjon_bak and tilkobling.execute("PRAGMA query_only").fetchone()[0] != 1:
        raise ValueError("godta_en_versjon_bak krever en tilkobling med PRAGMA query_only")
    try:
        siste = siste_versjon(MIGRASJONSKATALOG)
    except MigrasjonsFeil as feil:
        raise RuntimeError(f"Migrasjonskatalogen {MIGRASJONSKATALOG} er ikke i orden: {feil}") from feil
    naa = versjon(tilkobling)
    if naa < siste - (1 if godta_en_versjon_bak else 0):
        raise RuntimeError(
            f"Basen er ikke migrert til siste versjon: den staar paa "
            f"versjon {naa}, og {MIGRASJONSKATALOG} har {siste} "
            "migrasjoner. Kjoer migrer() mot katalogen foer adapteren "
            "tas i bruk."
        )
    if naa > siste:
        raise RuntimeError(
            f"Basen er nyere enn koden: den staar paa versjon {naa}, og "
            f"{MIGRASJONSKATALOG} har bare {siste} migrasjoner. Den er "
            "migrert av en nyere utgave av koden, og migrer() avviser den "
            "ogsaa."
        )


def _hoey_lav(tilkobling: sqlite3.Connection, tabell: str) -> str:
    """Uttrykkene som gir hoey og lav i en SELECT mot kurs eller indeks -
    story 2.10. En base en versjon bak (godta_en_versjon_bak, story 2.8) har
    ikke kolonnene fra 0015, og der har ingen rad dem. Som _regnet for 0014.
    Bare SqliteKurslager godtar en slik base. SqliteIndekslager bruker den
    for at de to skal vaere like (gjennomgangen av 2.10, BH4)."""
    kolonner = {rad[1] for rad in tilkobling.execute(f"PRAGMA table_info({tabell})")}
    return "hoey, lav" if {"hoey", "lav"} <= kolonner else "NULL, NULL"


class SqliteKurslager:
    """Kurslager i SQLite. Oppfyller samme kontrakt som MinneKurslager.

    erstatt_serie sletter symbolets rader, setter inn de nye og oppdaterer
    kursserie i EN transaksjon (AD-5). Feiler noe underveis - for eksempel to
    rader med samme dato, som primaernoekkelen stopper etter at DELETE alt er
    kjoert - rulles alt tilbake, og symbolet har gammel serie og gammel tid.
    """

    def __init__(
        self,
        tilkobling: sqlite3.Connection,
        univers: tuple[Aksje, ...] = AKSJEUNIVERS,
        *,
        godta_en_versjon_bak: bool = False,
    ):
        _krev_siste_versjon(tilkobling, godta_en_versjon_bak=godta_en_versjon_bak)
        self._tilkobling = tilkobling
        self._univers = univers
        self._hoey_lav = _hoey_lav(tilkobling, "kurs")

    def erstatt_serie(self, symbol: str, rader: list[Kursrad], hentet: datetime) -> None:
        rader = list(rader)
        tid = kontroller_skriving(symbol, rader, hentet, self._univers)
        if self._tilkobling.in_transaction:
            raise RuntimeError(
                "Tilkoblingen har en aapen transaksjon. Adapteren styrer transaksjonen selv - avslutt kallerens foerst."
            )

        try:
            self._tilkobling.execute("BEGIN")
            self._tilkobling.execute("DELETE FROM kurs WHERE symbol = ?", (symbol,))
            # Story 2.10: hoey og lav, NULL naar raden ikke har dem.
            self._tilkobling.executemany(
                "INSERT INTO kurs (symbol, dato, slutt, justert_slutt, volum, hoey, lav) VALUES (?, ?, ?, ?, ?, ?, ?)",
                [
                    (symbol, rad.dato.isoformat(), rad.slutt, rad.justert_slutt, rad.volum, rad.hoey, rad.lav)
                    for rad in rader
                ],
            )
            self._tilkobling.execute(
                "INSERT INTO kursserie (symbol, hentet) VALUES (?, ?) "
                "ON CONFLICT (symbol) DO UPDATE SET hentet = excluded.hentet",
                (symbol, tid.isoformat()),
            )
            self._tilkobling.execute("COMMIT")
        except sqlite3.IntegrityError as feil:
            self._rull_tilbake()
            raise ValueError(f"Serien for {symbol} ble avvist og rullet tilbake: {feil}") from feil
        except BaseException:
            self._rull_tilbake()
            raise

    def serie(self, symbol: str) -> list[Kursrad]:
        return [
            Kursrad(
                dato=date.fromisoformat(dato),
                slutt=slutt,
                justert_slutt=justert_slutt,
                volum=volum,
                hoey=hoey,
                lav=lav,
            )
            for dato, slutt, justert_slutt, volum, hoey, lav in self._tilkobling.execute(
                f"SELECT dato, slutt, justert_slutt, volum, {self._hoey_lav} FROM kurs WHERE symbol = ? ORDER BY dato",
                (symbol,),
            )
        ]

    def sist_hentet(self, symbol: str) -> datetime | None:
        rad = self._tilkobling.execute("SELECT hentet FROM kursserie WHERE symbol = ?", (symbol,)).fetchone()
        return datetime.fromisoformat(rad[0]) if rad else None

    def _rull_tilbake(self) -> None:
        if self._tilkobling.in_transaction:
            self._tilkobling.execute("ROLLBACK")


class SqliteIndekslager:
    """Indekslager i SQLite, tabellene indeks og indeksserie fra 0006 (story
    2.8). Samme kontrakt som MinneIndekslager, og samme transaksjon som
    SqliteKurslager: radene byttes ut og hentet settes i ett (AD-5). Dager
    som ikke er boersdager fra FOERSTE_AAR, tas bort i porten foer noe lagres."""

    def __init__(self, tilkobling: sqlite3.Connection, indekser: tuple[Indeks, ...] = (HOVEDINDEKS,)):
        _krev_siste_versjon(tilkobling)
        self._tilkobling = tilkobling
        self._indekser = indekser
        self._hoey_lav = _hoey_lav(tilkobling, "indeks")

    def erstatt_serie(self, symbol: str, rader: list[Kursrad], hentet: datetime) -> None:
        beholdt, tid = kontroller_indeksskriving(symbol, list(rader), hentet, self._indekser)
        if self._tilkobling.in_transaction:
            raise RuntimeError(
                "Tilkoblingen har en aapen transaksjon. Adapteren styrer transaksjonen selv - avslutt kallerens foerst."
            )
        try:
            self._tilkobling.execute("BEGIN")
            self._tilkobling.execute("DELETE FROM indeks WHERE symbol = ?", (symbol,))
            # Story 2.10: hoey og lav, som i kurs.
            self._tilkobling.executemany(
                "INSERT INTO indeks (symbol, dato, slutt, justert_slutt, volum, hoey, lav) VALUES (?, ?, ?, ?, ?, ?, ?)",
                [
                    (symbol, rad.dato.isoformat(), rad.slutt, rad.justert_slutt, rad.volum, rad.hoey, rad.lav)
                    for rad in beholdt
                ],
            )
            self._tilkobling.execute(
                "INSERT INTO indeksserie (symbol, hentet) VALUES (?, ?) "
                "ON CONFLICT (symbol) DO UPDATE SET hentet = excluded.hentet",
                (symbol, tid.isoformat()),
            )
            self._tilkobling.execute("COMMIT")
        except sqlite3.IntegrityError as feil:
            self._rull_tilbake()
            raise ValueError(f"Serien for {symbol} ble avvist og rullet tilbake: {feil}") from feil
        except BaseException:
            self._rull_tilbake()
            raise

    def serie(self, symbol: str) -> list[Kursrad]:
        return [
            Kursrad(
                dato=date.fromisoformat(dato),
                slutt=slutt,
                justert_slutt=justert_slutt,
                volum=volum,
                hoey=hoey,
                lav=lav,
            )
            for dato, slutt, justert_slutt, volum, hoey, lav in self._tilkobling.execute(
                f"SELECT dato, slutt, justert_slutt, volum, {self._hoey_lav} FROM indeks WHERE symbol = ? ORDER BY dato",
                (symbol,),
            )
        ]

    def sist_hentet(self, symbol: str) -> datetime | None:
        rad = self._tilkobling.execute("SELECT hentet FROM indeksserie WHERE symbol = ?", (symbol,)).fetchone()
        return datetime.fromisoformat(rad[0]) if rad else None

    def symboler(self) -> tuple[str, ...]:
        # Tiden sammenlignes som tidspunkt, ikke som tekst, saa en tid med
        # annen skrivemaate ikke avgjoer rekkefoelgen.
        rader = self._tilkobling.execute("SELECT symbol, hentet FROM indeksserie").fetchall()
        return tuple(s for s, _ in sorted(rader, key=lambda r: (-datetime.fromisoformat(r[1]).timestamp(), r[0])))

    def _rull_tilbake(self) -> None:
        if self._tilkobling.in_transaction:
            self._tilkobling.execute("ROLLBACK")


SYMBOLER = frozenset(aksje.symbol for aksje in AKSJEUNIVERS)

# Maalingene fra 0004 (story 2.1c) staar her, saa _UPSERT, skriv og les tar
# dem med uten egen kode.
VURDERINGSKOLONNER = (
    "styrke",
    "retning",
    "trend",
    "bevegelse",
    "interesse",
    "slutt",
    "justert_slutt",
    "trend_avvik",
    "dagens_endring",
    "standardavvik",
    "volumforhold",
)

# Siste vinner, med ett unntak: en grunn skriver aldri over en vurdering
# samme dag (punkt 24). WHERE-leddet gjoer da upserten til ingenting, og
# rowcount blir 0. Reglene for overskriving staar her og ingen andre steder.
# Story 2.17: raden er en kveldsrad (regnet = 'kveld'). Kveldens rad skriver
# over en rad regnet i ettertid samme dag, ogsaa med en grunn, fordi kveldens
# rad er den som gjelder. Det skjer bare om klokka har gaatt bakover:
# radene i ettertid regnes bare for dager foer inneveerende boersdag.
_UPSERT = (
    "INSERT INTO vurdering (symbol, dato, " + ", ".join(VURDERINGSKOLONNER) + ", grunn, regnet) "
    "VALUES (" + ", ".join("?" * (len(VURDERINGSKOLONNER) + 3)) + ", 'kveld') "
    "ON CONFLICT (symbol, dato) DO UPDATE SET "
    + ", ".join(f"{k} = excluded.{k}" for k in (*VURDERINGSKOLONNER, "grunn"))
    + ", regnet = 'kveld'"
    + " WHERE excluded.grunn IS NULL OR vurdering.grunn IS NOT NULL OR vurdering.regnet = 'ettertid'"
)

# Story 2.17: verdiene i kolonnen regnet (0014).
KVELD = "kveld"
ETTERTID = "ettertid"


def _regnet(tilkobling: sqlite3.Connection) -> str:
    """Uttrykket som gir regnet i en SELECT. En base en versjon bak
    (godta_en_versjon_bak, story 2.8) har ikke kolonnen fra 0014, og alle
    radene der er kveldsrader."""
    kolonner = {rad[1] for rad in tilkobling.execute("PRAGMA table_info(vurdering)")}
    return "regnet" if "regnet" in kolonner else "'kveld'"


# Story 2.28: tabellene unntaket fra AD-7 gjelder, og som bildet leser.
UNNTAKSTABELLENE = ("vurdering", "ki_logg", "reservetekst")


@dataclass(frozen=True)
class ForrigeDag:
    """Bildet av forrige boersdag, tatt i starten av kjoeringen foer noe
    skrives - story 2.28, gruppens svar 22.12 kl. 11:55 (valg a). tomme er
    tabellene i UNNTAKSTABELLENE som ikke hadde en eneste rad for dato."""

    dato: date
    tomme: frozenset[str]


def bilde_av_forrige_dag(tilkobling: sqlite3.Connection, dato: date) -> ForrigeDag:
    """Hvilke av UNNTAKSTABELLENE som er uten rader for dato. En tabell som
    ikke finnes ennaa (en base en versjon bak), har ingen rader. Bare lesing."""
    finnes = {r[0] for r in tilkobling.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    return ForrigeDag(
        dato,
        frozenset(
            tabell
            for tabell in UNNTAKSTABELLENE
            if tabell not in finnes
            or tilkobling.execute(f"SELECT 1 FROM {tabell} WHERE dato = ? LIMIT 1", (dato.isoformat(),)).fetchone()
            is None
        ),
    )


def _bildet(tilkobling: sqlite3.Connection, foerste_dag: date | ForrigeDag | None) -> ForrigeDag | None:
    """foerste_dag som et bilde. Er det en dato, tas bildet naa, naar
    lageret lages. Hentingen gir bildet fra starten av kjoeringen."""
    if foerste_dag is None or isinstance(foerste_dag, ForrigeDag):
        return foerste_dag
    return bilde_av_forrige_dag(tilkobling, foerste_dag)


def _foerste_dag_godtas(tabell: str, dato: date, dagens: date, bilde: ForrigeDag | None) -> bool:
    """Unntaket fra AD-7 for forrige boersdag. En rad for bilde.dato godtas
    selv om den ikke er inneveerende boersdag, bare naar den er boersdagen
    rett foer, og tabellen selv var uten rader for den dagen i bildet. Rettet 2026-12-23 (ECH1, gruppens svar kl. 13:35): hver
    tabell ser bare paa seg selv i bildet. vurdering krever fortsatt at
    vurdering var tom, men ki_logg og reservetekst godtar dagen naar deres
    egen tabell var tom, ogsaa naar vurdering har rader, saa KI-tekstene kan
    lages ved en ny start foer kl. 22 naar modellen ikke var klar.

    Story 2.3c gjaldt foerste henting i en tom base. Story 2.28 (svar 1a,
    gruppens svar 20.12 kl. 21:29) utvider det til en base med rader: en
    henting paa dagtid skriver forrige boersdag naar den dagen mangler.
    Gruppens svar 22.12 kl. 11:55 (valg a): bildet tas i starten av
    kjoeringen, foer noe skrives, og gis til begge lagrene. Har vurdering
    rader for dagen fra kvelden, faar ki_logg og reservetekst ingen rader
    for den, og et nytt bilde etter kjoeringen avviser dagen. En rad som
    finnes, skrives aldri om. Uten bilde er vernet som foer."""
    if bilde is None or dato != bilde.dato or dato != forrige_boersdag(dagens):
        return False
    return tabell in bilde.tomme


def _kontroller_noekkel(symbol: str, dato: date, symboler: frozenset[str] = SYMBOLER) -> None:
    if not isinstance(dato, date) or isinstance(dato, datetime):
        raise TypeError(f"dato maa vaere datetime.date, fikk {dato!r}")
    if symbol not in symboler:
        raise ValueError(
            f"{symbol!r} er ikke et symbol i "
            f"{'AKSJEUNIVERS' if symboler == SYMBOLER else 'lista som skrives'}. Symbolet er "
            "formen NewsWeb bruker (EQNR), ikke tickeren (EQNR.OL)"
        )


def foerste_signaldag(tilkobling: sqlite3.Connection, symboler) -> date | None:
    """Story 8.42 (spoersmaal 2 og 3, gruppens svar 10.12 kl. 20:05): foerste
    dag med en rad med vurdering, kveld eller i ettertid, blant symbolene. En
    rad med grunn teller ikke. None uten en eneste. Bare lesing, i en
    spoerring (AD-3). En egen funksjon, ikke en metode, fordi porten
    Vurderingslager bare har skriv, les og les_periode (AD-7)."""
    symboler = sorted(set(symboler))
    if not symboler:
        return None
    _krev_siste_versjon(tilkobling)
    rad = tilkobling.execute(
        "SELECT MIN(dato) FROM vurdering WHERE grunn IS NULL AND symbol IN (" + ", ".join("?" for _ in symboler) + ")",
        symboler,
    ).fetchone()
    return date.fromisoformat(rad[0]) if rad and rad[0] else None


class SqliteVurderingslager:
    """Vurderingslager i SQLite - story 1.6, AD-7, AD-18, AD-20.

    Tar en aapen tilkobling og en klokke. Klokka leses ved hvert kall til
    skriv, ikke naar lageret lages, og testene injiserer den. Dagen regnes i
    Europe/Oslo (norsk_dato), og bare inneveerende boersdag godtas. En eldre
    rad kan leses, men aldri skrives om gjennom porten.

    Det finnes ingen minneutgave. Testene bruker en base i minnet, og
    story 2.5 aapner basen med aapne_base.
    """

    def __init__(
        self,
        tilkobling: sqlite3.Connection,
        klokke: Callable[[], datetime],
        univers: tuple[Aksje, ...] = AKSJEUNIVERS,
        *,
        godta_en_versjon_bak: bool = False,
        foerste_dag: date | ForrigeDag | None = None,
    ):
        _krev_siste_versjon(tilkobling, godta_en_versjon_bak=godta_en_versjon_bak)
        self._tilkobling = tilkobling
        self._klokke = klokke
        self._regnet = _regnet(tilkobling)
        # Story 2.3c og 2.28: forrige boersdag paa dagtid (_foerste_dag_godtas).
        self._bilde = _bildet(tilkobling, foerste_dag)
        # Story 3.4: lista som skrives, med AKSJEUNIVERS som standard.
        self._symboler = SYMBOLER if univers is AKSJEUNIVERS else frozenset(aksje.symbol for aksje in univers)

    def skriv(self, symbol: str, dato: date, innhold: Vurdering | Grunn) -> bool:
        _kontroller_noekkel(symbol, dato, self._symboler)
        if isinstance(innhold, Vurdering):
            # Story 2.17: en rad i ettertid skrives aldri gjennom porten.
            if innhold.ettertid:
                raise TypeError("en vurdering regnet i ettertid skrives bare av SqliteEttertidslager")
            verdier = (*(getattr(innhold, k) for k in VURDERINGSKOLONNER), None)
        elif isinstance(innhold, Grunn):
            verdier = (*(None for _ in VURDERINGSKOLONNER), innhold.value)
        else:
            raise TypeError(f"innhold maa vaere Vurdering eller Grunn, fikk {type(innhold).__name__}")
        dagens = innevaerende_boersdag(norsk_dato(self._klokke()))
        if dato != dagens and (
            not _foerste_dag_godtas("vurdering", dato, dagens, self._bilde)
            # Story 2.28 (AK9): heller ikke unntaket skriver om en rad som finnes,
            # ogsaa ikke en rad det samme lageret skrev.
            or self._tilkobling.execute(
                "SELECT 1 FROM vurdering WHERE symbol = ? AND dato = ?", (symbol, dato.isoformat())
            ).fetchone()
        ):
            # Story 2.28, BL3 i gjennomgangen: meldingen sier ogsaa naar raden finnes.
            raise ValueError(
                f"{dato.isoformat()} er ikke inneveerende boersdag "
                f"({dagens.isoformat()}), og raden for {symbol} kan ikke skrives: den finnes alt, "
                "eller dagen er ikke forrige boersdag uten rader. En eldre rad skrives aldri om (AD-7)."
            )
        if self._tilkobling.in_transaction:
            raise RuntimeError(
                "Tilkoblingen har en aapen transaksjon. Adapteren styrer transaksjonen selv - avslutt kallerens foerst."
            )

        try:
            self._tilkobling.execute("BEGIN")
            skrevet = self._tilkobling.execute(_UPSERT, (symbol, dato.isoformat(), *verdier)).rowcount
            self._tilkobling.execute("COMMIT")
        except BaseException:
            if self._tilkobling.in_transaction:
                self._tilkobling.execute("ROLLBACK")
            raise
        return skrevet > 0

    def _bare_kveld(self, med_ettertid: bool) -> str:
        """Story 2.17: uten med_ettertid gir les og les_periode bare
        kveldsradene, som foer storyen. Hentingen, KI-laget og demoens
        KI-tekster leser slik. Visningene ber om radene i ettertid."""
        return "" if med_ettertid else f" AND {self._regnet} = 'kveld'"

    def les(self, symbol: str, dato: date, *, med_ettertid: bool = False) -> Vurdering | Grunn | None:
        # Samme kontroll som skriv: en ticker eller et tidspunkt ville ellers
        # gitt None, som leses som at kommandoen ikke ble kjoert (FR-409).
        _kontroller_noekkel(symbol, dato, self._symboler)
        rad = self._tilkobling.execute(
            "SELECT " + ", ".join(VURDERINGSKOLONNER) + f", grunn, {self._regnet} FROM vurdering "
            "WHERE symbol = ? AND dato = ?" + self._bare_kveld(med_ettertid),
            (symbol, dato.isoformat()),
        ).fetchone()
        if rad is None:
            return None
        *felt, grunn, regnet = rad
        return _innhold(felt, grunn, regnet)

    def les_periode(
        self, symbol: str, fra: date, til: date, *, med_ettertid: bool = False
    ) -> dict[date, Vurdering | Grunn]:
        # Story 2.7b: en spoerring for hele perioden, med samme kontroll som les.
        _kontroller_noekkel(symbol, fra, self._symboler)
        _kontroller_noekkel(symbol, til, self._symboler)
        # Gjennomgangen, BH12: byttet om gir en feil, ikke en tom periode.
        if fra > til:
            raise ValueError(f"fra ({fra.isoformat()}) er etter til ({til.isoformat()})")
        return {
            date.fromisoformat(dato): _innhold(felt, grunn, regnet)
            for dato, *felt, grunn, regnet in self._tilkobling.execute(
                "SELECT dato, " + ", ".join(VURDERINGSKOLONNER) + f", grunn, {self._regnet} FROM vurdering "
                "WHERE symbol = ? AND dato BETWEEN ? AND ?" + self._bare_kveld(med_ettertid) + " ORDER BY dato",
                (symbol, fra.isoformat(), til.isoformat()),
            )
        }


class SqliteEttertidslager:
    """Radene regnet i ettertid - story 2.17, AD-7 (merknaden 2026-11-14).

    Den egne veien for radene i ettertid, ved siden av SqliteVurderingslager.
    Kveldsradene er uerstattelige som foer, og denne veien roerer dem aldri:
    skriv setter bare inn en rad for en dag uten rad (ON CONFLICT DO
    NOTHING), og slett sletter bare rader med regnet = 'ettertid'. Triggeren
    fra 0014 avviser at en kveldsrad blir en rad i ettertid.

    skriv godtar bare dager foer inneveerende boersdag, regnet fra klokka ved
    hvert kall, og bare vurderinger med ettertid satt. Hver aksje skrives i en
    transaksjon.
    """

    def __init__(
        self,
        tilkobling: sqlite3.Connection,
        klokke: Callable[[], datetime],
        univers: tuple[Aksje, ...] = AKSJEUNIVERS,
    ):
        _krev_siste_versjon(tilkobling)
        self._tilkobling = tilkobling
        self._klokke = klokke
        self._symboler = SYMBOLER if univers is AKSJEUNIVERS else frozenset(aksje.symbol for aksje in univers)

    def datoer_med_rad(self, symbol: str) -> set[date]:
        """Datoene med en rad i vurdering for symbolet, kveldsrad eller rad i ettertid."""
        return {
            date.fromisoformat(dato)
            for (dato,) in self._tilkobling.execute("SELECT dato FROM vurdering WHERE symbol = ?", (symbol,))
        }

    def datoer_med_kveldsrad(self, symbol: str) -> set[date]:
        """Datoene med en kveldsrad for symbolet (gjennomgangen, ECH1)."""
        return {
            date.fromisoformat(dato)
            for (dato,) in self._tilkobling.execute(
                "SELECT dato FROM vurdering WHERE symbol = ? AND regnet = 'kveld'", (symbol,)
            )
        }

    def skriv(self, symbol: str, radene: list[tuple[date, Vurdering]], *, erstatt: bool = False) -> int:
        """Skriver radene for dager uten rad. Returnerer hvor mange som ble skrevet.

        Gjennomgangen (ECH1, BH9): med erstatt byttes en rad i ettertid for
        samme dag ut, i samme transaksjon, saa en rad som ikke kan regnes paa
        nytt (kursene for dagen er ute av vinduet), staar, og en feil midt i
        aldri etterlater et hull. En kveldsrad roeres aldri."""
        dagens = innevaerende_boersdag(norsk_dato(self._klokke()))
        verdier = []
        for dato, vurdering in radene:
            _kontroller_noekkel(symbol, dato, self._symboler)
            if not isinstance(vurdering, Vurdering) or not vurdering.ettertid:
                raise TypeError("bare en vurdering regnet i ettertid skrives her")
            if dato >= dagens:
                raise ValueError(
                    f"{dato.isoformat()} er ikke foer inneveerende boersdag ({dagens.isoformat()}). "
                    "Signalet regnes aldri i ettertid for den (AD-7, story 2.17)."
                )
            verdier.append((symbol, dato.isoformat(), *(getattr(vurdering, k) for k in VURDERINGSKOLONNER)))
        if not verdier:
            return 0

        def endring() -> int:
            if erstatt:
                self._tilkobling.executemany(
                    "DELETE FROM vurdering WHERE symbol = ? AND dato = ? AND regnet = 'ettertid'",
                    [rad[:2] for rad in verdier],
                )
            foer = self._tilkobling.total_changes
            self._tilkobling.executemany(
                "INSERT INTO vurdering (symbol, dato, " + ", ".join(VURDERINGSKOLONNER) + ", grunn, regnet) "
                "VALUES (" + ", ".join("?" * (len(VURDERINGSKOLONNER) + 2)) + ", NULL, 'ettertid') "
                "ON CONFLICT (symbol, dato) DO NOTHING",
                verdier,
            )
            return self._tilkobling.total_changes - foer

        return self._i_transaksjon(endring, telt=True)

    def slett(self, symbol: str | None = None) -> int:
        """Sletter radene i ettertid, for symbolet eller alle. Aldri en kveldsrad."""
        sql = "DELETE FROM vurdering WHERE regnet = 'ettertid'"
        argumenter: tuple = ()
        if symbol is not None:
            _kontroller_noekkel(symbol, date.min, self._symboler)
            sql += " AND symbol = ?"
            argumenter = (symbol,)
        return self._i_transaksjon(lambda: self._tilkobling.execute(sql, argumenter))

    def _i_transaksjon(self, endring, *, telt: bool = False) -> int:
        """Endringen i en transaksjon. Gir antallet rader den endret, eller
        med telt det endringen selv gir."""
        if self._tilkobling.in_transaction:
            raise RuntimeError(
                "Tilkoblingen har en aapen transaksjon. Adapteren styrer transaksjonen selv - avslutt kallerens foerst."
            )
        foer = self._tilkobling.total_changes
        try:
            self._tilkobling.execute("BEGIN")
            resultat = endring()
            self._tilkobling.execute("COMMIT")
        except BaseException:
            if self._tilkobling.in_transaction:
                self._tilkobling.execute("ROLLBACK")
            raise
        return resultat if telt else self._tilkobling.total_changes - foer

    def antall(self) -> int:
        """Hvor mange rader i ettertid basen har."""
        return self._tilkobling.execute("SELECT count(*) FROM vurdering WHERE regnet = 'ettertid'").fetchone()[0]


def _innhold(felt, grunn, regnet: str = KVELD) -> Vurdering | Grunn:
    """Raden i vurdering som Vurdering eller Grunn, ett sted for begge
    adapterne som leser den. Story 2.17: regnet sier om raden er regnet i
    ettertid."""
    if grunn is not None:
        return Grunn(grunn)
    if regnet not in (KVELD, ETTERTID):
        raise ValueError(f"ukjent verdi i regnet: {regnet!r}")
    return Vurdering(**dict(zip(VURDERINGSKOLONNER, felt)), ettertid=regnet == ETTERTID)


# Spoerringen med join for oversikten - story 2.2b. En rad per aksje i aksje,
# i rowid-rekkefoelge. Alle koblingene er LEFT JOIN, saa en aksje uten kurser
# kommer med og kan navngis under tabellen. Forrige kurs er den nyeste foer
# nyeste, og vurderingen er raden for datoen til nyeste kurs (FR-101, FR-408).
# Story 2.10 (gjennomgangen, ECH1): oversikten leser ikke hoey og lav, saa
# Kursrad-ene herfra har None der. Skal en side vise dem (FR-203), maa de
# leses her, med _hoey_lav.
_KURSFELT = "dato, slutt, justert_slutt, volum"
_OVERSIKT = (
    "SELECT a.symbol, a.ticker, a.navn, a.sektor, ks.hentet, "
    + ", ".join(f"n.{k}" for k in _KURSFELT.split(", "))
    + ", "
    + ", ".join(f"f.{k}" for k in _KURSFELT.split(", "))
    + ", "
    + ", ".join(f"v.{k}" for k in VURDERINGSKOLONNER)
    + ", v.grunn, v.regnet, a.ut "
    "FROM aksje a "
    "LEFT JOIN kursserie ks ON ks.symbol = a.symbol "
    "LEFT JOIN kurs n ON n.symbol = a.symbol "
    "AND n.dato = (SELECT MAX(dato) FROM kurs WHERE symbol = a.symbol) "
    "LEFT JOIN kurs f ON f.symbol = a.symbol "
    "AND f.dato = (SELECT MAX(dato) FROM kurs WHERE symbol = a.symbol AND dato < n.dato) "
    "LEFT JOIN vurdering v ON v.symbol = a.symbol AND v.dato = n.dato "
)


def _kursrad(dato, slutt, justert_slutt, volum) -> Kursrad | None:
    if dato is None:
        return None
    return Kursrad(dato=date.fromisoformat(dato), slutt=slutt, justert_slutt=justert_slutt, volum=volum)


class SqliteOversiktsleser:
    """Oversiktsleser i SQLite - story 2.2b, merknaden under AD-3.

    Bare lesemetoder. Leser aksje, kursserie, kurs og vurdering i en
    spoerring, og skriver aldri. Selskapene kommer fra aksje, ikke fra
    AKSJEUNIVERS (merknaden 2026-10-03 under AD-21).
    """

    def __init__(self, tilkobling: sqlite3.Connection):
        _krev_siste_versjon(tilkobling)
        self._tilkobling = tilkobling

    def oversikt(self, dag: date | None = None) -> list[Oversiktspost]:
        """Aksjene i lista. Story 2.11: med dag er det aksjene i lista den
        dagen, med samme regel som les_lista (gjennomgangen, BH1, ECH1,
        ECH2, VG2), og uten dag de som ikke er tatt ut. post gir en aksje som
        er tatt ut, til aksjesiden."""
        if dag is None:
            return [_post(rad) for rad in self._tilkobling.execute(_OVERSIKT + "WHERE a.ut IS NULL ORDER BY a.rowid")]
        d = dag.isoformat()
        return [
            _post(rad)
            for rad in self._tilkobling.execute(
                _OVERSIKT + "WHERE (a.inn IS NULL OR a.inn <= ?) AND (a.ut IS NULL OR a.ut > ?) ORDER BY a.rowid",
                (d, d),
            )
        ]

    def post(self, symbol: str) -> Oversiktspost | None:
        rad = self._tilkobling.execute(_OVERSIKT + "WHERE a.symbol = ?", (symbol,)).fetchone()
        return _post(rad) if rad is not None else None

    def vurdering(self, symbol: str, dato: date) -> Vurdering | Grunn | None:
        # Story 8.16: bare lesing, som resten av porten. Signalet regnes
        # aldri her. Story 2.17: en rad regnet i ettertid har ettertid satt.
        rad = self._tilkobling.execute(
            "SELECT " + ", ".join(VURDERINGSKOLONNER) + ", grunn, regnet FROM vurdering WHERE symbol = ? AND dato = ?",
            (symbol, dato.isoformat()),
        ).fetchone()
        if rad is None:
            return None
        *felt, grunn, regnet = rad
        return _innhold(felt, grunn, regnet)


def _post(rad) -> Oversiktspost:
    symbol, ticker, navn, sektor, hentet = rad[:5]
    nyeste = _kursrad(*rad[5:9])
    forrige = _kursrad(*rad[9:13])
    *felt, grunn, regnet, ut = rad[13:]
    har_rad = grunn is not None or felt[0] is not None
    return Oversiktspost(
        # Funnet 14.12 kl. 19:20: navnet uten « ASA» der det vises.
        aksje=Aksje(symbol, ticker, visningsnavn(navn), sektor),
        nyeste=nyeste,
        forrige=forrige,
        hentet=datetime.fromisoformat(hentet) if hentet is not None else None,
        innhold=_innhold(felt, grunn, regnet) if har_rad else None,
        ut=date.fromisoformat(ut) if ut is not None else None,
    )


def les_lista(tilkobling: sqlite3.Connection, dato: date, *, godta_en_versjon_bak: bool = False) -> tuple[Aksje, ...]:
    """Aksjene i lista paa dato - story 2.11, FR-412, AD-21.

    En aksje er i lista naar inn er NULL eller ikke etter dato, og ut er NULL
    eller etter dato. Rekkefoelgen er rowid, som i oversikten. Bare lesing."""
    _krev_siste_versjon(tilkobling, godta_en_versjon_bak=godta_en_versjon_bak)
    dag = dato.isoformat()
    # Funnet 14.12 kl. 19:20: navnet uten « ASA», også i grunnlaget KI-teksten
    # får. Navnet i aksje endres ikke.
    return tuple(
        Aksje(symbol, ticker, visningsnavn(navn), sektor)
        for symbol, ticker, navn, sektor in tilkobling.execute(
            "SELECT symbol, ticker, navn, sektor FROM aksje "
            "WHERE (inn IS NULL OR inn <= ?) AND (ut IS NULL OR ut > ?) ORDER BY rowid",
            (dag, dag),
        )
    )


# Story 4.3: KI-loggen (0005). Kolonnene i samme rekkefoelge som i tabellen.
_KI_KOLONNER = (
    "slag",
    "dato",
    "symbol",
    "melding_id",
    "grunnlag",
    "regelen",
    "tekst",
    "besto",
    "grunn",
    "promptversjon",
    "tjeneste",
    "modell",
    "modell_id",
    "seed",
    "temperatur",
    "maskinvare",
    "ollama_versjon",
)

# ON CONFLICT DO NOTHING, ikke INSERT OR IGNORE: IGNORE ville ogsaa svelget en
# CHECK som feiler. Raden som finnes, staar (FR-604, svar 2 kl. 15:53).
_KI_SKRIV = (
    "INSERT INTO ki_logg ("
    + ", ".join(_KI_KOLONNER)
    + ") VALUES ("
    + ", ".join("?" for _ in _KI_KOLONNER)
    + ") ON CONFLICT DO NOTHING"
)

_KI_LES = "SELECT " + ", ".join(_KI_KOLONNER) + " FROM ki_logg "

_KI_EMNE = "WHERE slag = ? AND dato = ? AND ifnull(symbol, '') = ? AND ifnull(melding_id, '') = ?"

# Story 4.4: reserveteksten, i tabellen fra 0018. ON CONFLICT DO NOTHING som
# for ki_logg, saa en CHECK som feiler, ikke svelges.
_RESERVE_KOLONNER = ("slag", "dato", "symbol", "tekst", "besto", "grunn", "promptversjon")
_RESERVE_SKRIV = (
    "INSERT INTO reservetekst ("
    + ", ".join(_RESERVE_KOLONNER)
    + ") VALUES ("
    + ", ".join("?" for _ in _RESERVE_KOLONNER)
    + ") ON CONFLICT DO NOTHING"
)
_RESERVE_LES = (
    "SELECT "
    + ", ".join(_RESERVE_KOLONNER)
    + " FROM reservetekst WHERE slag = ? AND dato = ? AND ifnull(symbol, '') = ?"
)


class SqliteKILogg:
    """KILogg i SQLite - story 4.3, FR-604, AD-4, AD-7, AD-16.

    Samme regler som MinneKILogg (kilogg_minne.py), og de samme testene
    (fixturen logg_lager i tests/test_kilogg.py). Tabellen lages av
    migrasjonen 0005, aldri her. Adapteren skriver bare med INSERT, og
    triggerne i 0005 avviser UPDATE og DELETE, saa en eldre rad kan leses,
    men aldri endres.
    """

    def __init__(
        self,
        tilkobling: sqlite3.Connection,
        klokke: Callable[[], datetime],
        *,
        foerste_dag: date | ForrigeDag | None = None,
    ):
        if not callable(klokke):
            raise TypeError(f"klokke maa kunne kalles, fikk {klokke!r}")
        _krev_siste_versjon(tilkobling)
        self._tilkobling = tilkobling
        self._klokke = klokke
        # Story 2.3c og 2.28: forrige boersdag paa dagtid (_foerste_dag_godtas).
        self._bilde = _bildet(tilkobling, foerste_dag)

    def _innevaerende(self, emne: Emne, tabell: str) -> None:
        naa = self._klokke()
        if not isinstance(naa, datetime) or naa.tzinfo is None:
            raise TypeError(f"klokka maa gi et tidspunkt med sone, ga {naa!r}")
        dagens = innevaerende_boersdag(norsk_dato(naa))
        if emne.dato != dagens and not _foerste_dag_godtas(tabell, emne.dato, dagens, self._bilde):
            raise IkkeInnevaerendeBoersdag(
                f"{emne.dato.isoformat()} er ikke inneveerende boersdag "
                f"({dagens.isoformat()}). En eldre rad kan ikke skrives (AD-7)."
            )
        if self._tilkobling.in_transaction:
            raise RuntimeError(
                "Tilkoblingen har en aapen transaksjon. Adapteren styrer transaksjonen selv - avslutt kallerens foerst."
            )

    def _skriv(self, sql: str, verdier: tuple) -> bool:
        try:
            self._tilkobling.execute("BEGIN")
            skrevet = self._tilkobling.execute(sql, verdier).rowcount
            self._tilkobling.execute("COMMIT")
        except BaseException:
            # En ROLLBACK som feiler, skal ikke skjule den opprinnelige feilen
            # (gjennomgangen av 4.3).
            if self._tilkobling.in_transaction:
                try:
                    self._tilkobling.execute("ROLLBACK")
                except sqlite3.Error:
                    pass
            raise
        return skrevet > 0

    def skriv(self, rad: KIRad) -> bool:
        if not isinstance(rad, KIRad):
            raise TypeError(f"rad maa vaere KIRad, fikk {rad!r}")
        self._innevaerende(rad.emne, "ki_logg")
        verdier = (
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
            rad.modell_id,
            rad.seed,
            rad.temperatur,
            rad.maskinvare,
            rad.ollama_versjon,
        )
        return self._skriv(_KI_SKRIV, verdier)

    def les(self, emne: Emne) -> KIRad | None:
        if not isinstance(emne, Emne):
            raise TypeError(f"emne maa vaere Emne, fikk {emne!r}")
        rad = self._tilkobling.execute(
            _KI_LES + _KI_EMNE,
            (emne.slag, emne.dato.isoformat(), emne.symbol or "", emne.melding_id or ""),
        ).fetchone()
        return _kirad(rad) if rad is not None else None

    def les_alle(self) -> list[KIRad]:
        return [_kirad(rad) for rad in self._tilkobling.execute(_KI_LES + "ORDER BY dato, nr")]

    def skriv_reserve(self, reserve: Reservetekst) -> bool:
        """Story 4.4: triggeren i 0018 avviser en reservetekst uten en
        KI-tekst kontrollen stoppet for samme emne (sqlite3.IntegrityError)."""
        if not isinstance(reserve, Reservetekst):
            raise TypeError(f"reserve maa vaere Reservetekst, fikk {reserve!r}")
        self._innevaerende(reserve.emne, "reservetekst")
        verdier = (
            reserve.emne.slag,
            reserve.emne.dato.isoformat(),
            reserve.emne.symbol,
            reserve.tekst,
            int(reserve.besto),
            reserve.grunn,
            reserve.promptversjon,
        )
        try:
            return self._skriv(_RESERVE_SKRIV, verdier)
        except sqlite3.IntegrityError as feil:
            # Gjennomgangen av 4.4 (BL2): samme feil som MinneKILogg, saa porten
            # har én kontrakt. Triggeren i 0018 har sagt hvorfor.
            raise UgyldigKIRad(f"reserveteksten kunne ikke skrives: {feil}") from feil

    def les_reserve(self, emne: Emne) -> Reservetekst | None:
        if not isinstance(emne, Emne):
            raise TypeError(f"emne maa vaere Emne, fikk {emne!r}")
        if emne.slag not in (AKSJE, DAG):
            return None
        rad = self._tilkobling.execute(_RESERVE_LES, (emne.slag, emne.dato.isoformat(), emne.symbol or "")).fetchone()
        if rad is None:
            return None
        _, _, _, tekst, besto, grunn, promptversjon = rad
        return Reservetekst(emne=emne, tekst=tekst, besto=bool(besto), grunn=grunn, promptversjon=promptversjon)


class SqliteMinlistelager:
    """Minlistelager i SQLite, tabellen min_liste fra 0007 - story 8.3, AD-3,
    AD-10, AD-16.

    Samme kontrakt som MinneMinlistelager. Lista er aksje i basen, saa
    demobasen og den ekte har hver sin (merknaden 2026-10-03 under AD-21).
    Webserveren er eneste skriver, og den skriver bare denne tabellen. Et
    symbol som ikke staar i aksje, avvises her foer noe skrives, og av
    triggeren i 0007 hvis noe annet proever.

    Story 8.26 (tillegg 3, gjennomgangen VG7): «Følg» og «Angre» i valg.py
    skriver ogsaa stjernen direkte, fra webserveren, og triggeren fra 0013
    godtar en aksje som venter paa hentingen etter «Følg».
    """

    def __init__(self, tilkobling: sqlite3.Connection):
        _krev_siste_versjon(tilkobling)
        self._tilkobling = tilkobling

    def merkede(self) -> frozenset[str]:
        return frozenset(
            s
            for (s,) in self._tilkobling.execute("SELECT m.symbol FROM min_liste m JOIN aksje a ON a.symbol = m.symbol")
        )

    def merkede_som_venter(self) -> frozenset[str]:
        """Story 8.26 (tillegg 3): de merkede aksjene som venter på hentingen
        etter «Følg», og derfor ikke står i aksje ennå (0013)."""
        return frozenset(
            s
            for (s,) in self._tilkobling.execute(
                "SELECT m.symbol FROM min_liste m WHERE NOT EXISTS (SELECT 1 FROM aksje a WHERE a.symbol = m.symbol) "
                "AND EXISTS (SELECT 1 FROM oenske o WHERE o.symbol = m.symbol AND o.handling = 'folg' "
                "AND o.tatt_i_bruk IS NULL AND o.avvist IS NULL)"
            )
        )

    def merk(self, symbol: str) -> None:
        self._skriv(symbol, "INSERT INTO min_liste (symbol) VALUES (?) ON CONFLICT (symbol) DO NOTHING")

    def fjern(self, symbol: str) -> None:
        # Gjennomgangen (ECH3, BH16): en rad for en aksje som er tatt ut av
        # aksje, kan ogsaa fjernes, saa den ikke er merket hvis aksjen kommer
        # tilbake.
        self._skriv(symbol, "DELETE FROM min_liste WHERE symbol = ?", self._merket_i_tabellen())

    def _symboler(self) -> list[str]:
        # Story 2.11 (gjennomgangen, VG7): bare aksjer som ikke er tatt ut.
        # Story 8.26 (tillegg 3): og aksjene som venter på hentingen etter
        # «Følg», så stjernen kan tas bort og settes igjen (0013).
        return [
            s
            for (s,) in self._tilkobling.execute(
                "SELECT symbol FROM aksje WHERE ut IS NULL UNION SELECT symbol FROM oenske "
                "WHERE handling = 'folg' AND tatt_i_bruk IS NULL AND avvist IS NULL"
            )
        ]

    def _merket_i_tabellen(self) -> list[str]:
        return [s for (s,) in self._tilkobling.execute("SELECT symbol FROM min_liste")]

    def _skriv(self, symbol: str, sql: str, ogsaa: list[str] = ()) -> None:
        kontroller_symbol(symbol, [*self._symboler(), *ogsaa])
        if self._tilkobling.in_transaction:
            raise RuntimeError(
                "Tilkoblingen har en aapen transaksjon. Adapteren styrer transaksjonen selv - avslutt kallerens foerst."
            )
        try:
            self._tilkobling.execute("BEGIN")
            self._tilkobling.execute(sql, (symbol,))
            self._tilkobling.execute("COMMIT")
        except sqlite3.IntegrityError as feil:
            self._rull_tilbake()
            raise UkjentAksje(f"{symbol!r} ble avvist av basen: {feil}") from feil
        except BaseException:
            self._rull_tilbake()
            raise

    def _rull_tilbake(self) -> None:
        if self._tilkobling.in_transaction:
            self._tilkobling.execute("ROLLBACK")


class SqliteNotatlager:
    """Notatlager i SQLite, tabellen notat fra 0012 - story 8.21, AD-3,
    AD-10, AD-16 (gruppens svar 10.11 kl. 14:32).

    Samme kontrakt som MinneNotatlager. Webserveren er eneste skriver, og den
    skriver bare denne tabellen. Et symbol som ikke står i aksje, eller en
    aksje som er tatt ut, avvises her før noe skrives (spørsmål 10), og
    triggeren i 0012 avviser et symbol som ikke står i aksje hvis noe annet
    prøver. Teksten renskes med rens() før den lagres.
    """

    def __init__(self, tilkobling: sqlite3.Connection):
        _krev_siste_versjon(tilkobling)
        self._tilkobling = tilkobling

    def notater(self, symbol: str) -> list[Notat]:
        return sorter(
            Notat(id_, s, date.fromisoformat(dato), tekst, datetime.fromisoformat(laget))
            for id_, s, dato, tekst, laget in self._tilkobling.execute(
                "SELECT id, symbol, dato, tekst, laget FROM notat WHERE symbol = ?", (symbol,)
            )
        )

    def skriv(self, symbol: str, dato: date, tekst: str, laget: datetime, *, foelg: bool = False) -> Notat:
        renset = rens(tekst)
        kontroller_dag(dato)
        # Gjennomgangen (ECH8): aksjen sjekkes i samme transaksjon som
        # innsettingen, så den ikke kan tas ut mellom de to.
        with _Transaksjon(self._tilkobling):
            self._krev_i_lista(symbol)
            # Story 8.37b: ett kort per aksje. Indeksen notat_ett_kort i 0017
            # avviser et kort til hvis noe annet prøver.
            if self._tilkobling.execute("SELECT 1 FROM notat WHERE symbol = ?", (symbol,)).fetchone():
                raise HarKort(f"{symbol!r} har alt et kort")
            markoer = self._tilkobling.execute(
                "INSERT INTO notat (symbol, dato, tekst, laget) VALUES (?, ?, ?, ?)",
                (symbol, dato.isoformat(), renset, laget.isoformat()),
            )
            # «Lagre og følg med» (del B): stjernen i samme transaksjon som
            # notatet, med setningen SqliteMinlistelager.merk bruker.
            if foelg:
                self._tilkobling.execute(
                    "INSERT INTO min_liste (symbol) VALUES (?) ON CONFLICT (symbol) DO NOTHING", (symbol,)
                )
        return Notat(markoer.lastrowid, symbol, dato, renset, laget)

    def _krev_i_lista(self, symbol: str) -> None:
        if (
            self._tilkobling.execute("SELECT 1 FROM aksje WHERE symbol = ? AND ut IS NULL", (symbol,)).fetchone()
            is None
        ):
            raise UgyldigNotat(f"{symbol!r} står ikke i lista")

    def legg_til(self, symbol: str, dato: date, tekst: str, laget: datetime, *, foelg: bool = False) -> Notatlinje:
        """Story 8.37b: en linje i kortet for aksjen, i tabellen notatlinje
        fra 0017. Triggerne der avviser en linje uten et kort og en dag før
        kortets hvis noe annet prøver. Med foelg får aksjen stjerne i samme
        transaksjon som linja (FR-208, gjennomgangen 08.12, GT1)."""
        renset = rens(tekst)
        kontroller_dag(dato)
        with _Transaksjon(self._tilkobling):
            self._krev_i_lista(symbol)
            notatene = self.notater(symbol)[:1]
            if not notatene:
                raise UgyldigNotat(f"{symbol!r} har ikke et kort")
            kortet = (notatene[0].id, notatene[0].dato.isoformat())
            if dato.isoformat() < kortet[1]:
                raise UgyldigNotat("en linje kan ikke få en dag før notatet")
            # Gruppens svar 08.12 kl. 15:27 (spørsmål 37): en dobbel post
            # lagrer ingenting. Sjekken står i samme skrivetransaksjon som
            # innsettingen, så to samtidige poster ikke begge slipper gjennom.
            (naa,) = self._kortene(notatene, bare=kortet[0])
            if naa.er_dobbel_post(dato, renset):
                raise LikTekst(f"{symbol!r} har alt teksten", er_linje=bool(naa.linjer))
            markoer = self._tilkobling.execute(
                "INSERT INTO notatlinje (notat, dato, tekst, laget) VALUES (?, ?, ?, ?)",
                (kortet[0], dato.isoformat(), renset, laget.isoformat()),
            )
            if foelg:
                self._tilkobling.execute(
                    "INSERT INTO min_liste (symbol) VALUES (?) ON CONFLICT (symbol) DO NOTHING", (symbol,)
                )
        return Notatlinje(markoer.lastrowid, kortet[0], dato, renset, laget)

    def slett(self, symbol: str, notat_id: int) -> bool:
        """Sletter kortet. Triggeren notat_slett_linjene i 0017 tar linjene."""
        with _Transaksjon(self._tilkobling):
            markoer = self._tilkobling.execute("DELETE FROM notat WHERE id = ? AND symbol = ?", (notat_id, symbol))
        return markoer.rowcount == 1

    # --- Story 8.55: «Slett linja» og «Angre», uten ny migrering ---

    def slett_linje(self, symbol: str, linje_id: int, laget: datetime) -> Notatlinje | None:
        """Bare raden i notatlinje slettes. 0017 har ingen trigger mot det:
        en linje kan slettes, men ikke endres."""
        with _Transaksjon(self._tilkobling):
            notatene = self.notater(symbol)[:1]
            linjene = self._kortene(notatene, bare=notatene[0].id)[0].linjer if notatene else ()
            linje = next((l for l in linjene if l.id == linje_id and l.laget == laget), None)
            if linje is not None:
                self._tilkobling.execute("DELETE FROM notatlinje WHERE id = ?", (linje_id,))
        return linje

    def sett_inn_linje(self, kortet: Notat, linje: Notatlinje) -> Notatlinje | None:
        """Kortet sammenlignes med hele raden, ikke bare id-en, som et nytt
        kort for aksjen kan ha fått. Id-en til linja er den samme som før når
        den er ledig."""
        with _Transaksjon(self._tilkobling):
            i_lista = self._tilkobling.execute(
                "SELECT 1 FROM aksje WHERE symbol = ? AND ut IS NULL", (kortet.symbol,)
            ).fetchone()
            if i_lista is None or self.notater(kortet.symbol)[:1] != [kortet]:
                return None
            opptatt = self._tilkobling.execute("SELECT 1 FROM notatlinje WHERE id = ?", (linje.id,)).fetchone()
            markoer = self._tilkobling.execute(
                "INSERT INTO notatlinje (id, notat, dato, tekst, laget) VALUES (?, ?, ?, ?, ?)",
                (
                    None if opptatt else linje.id,
                    kortet.id,
                    linje.dato.isoformat(),
                    linje.tekst,
                    linje.laget.isoformat(),
                ),
            )
        return replace(linje, id=markoer.lastrowid)

    # --- Tillegget kl. 14:44: alle notatene, for Min liste ---

    def alle_notater(self) -> list[Notat]:
        """De første notatene i alle kortene."""
        return sorter(
            Notat(id_, s, date.fromisoformat(dato), tekst, datetime.fromisoformat(laget))
            for id_, s, dato, tekst, laget in self._tilkobling.execute(
                "SELECT id, symbol, dato, tekst, laget FROM notat"
            )
        )

    # --- Story 8.37b: kortene, med linjene ---

    def _kortene(self, notatene: list[Notat], *, bare: int | None = None) -> list[Kort]:
        """Kortene for notatene, med linjene. Gjennomgangen 08.12 (BL3): med
        bare leses linjene for det ene kortet, med indeksen notatlinje_notat,
        og ikke hele tabellen."""
        sql = "SELECT id, notat, dato, tekst, laget FROM notatlinje"
        rader = (
            self._tilkobling.execute(sql)
            if bare is None
            else self._tilkobling.execute(f"{sql} WHERE notat = ?", (bare,))
        )
        linjer: dict[int, list[Notatlinje]] = {}
        for id_, notat, dato, tekst, laget in rader:
            linjer.setdefault(notat, []).append(
                Notatlinje(id_, notat, date.fromisoformat(dato), tekst, datetime.fromisoformat(laget))
            )
        return sorter_kort(Kort(n, sorter_linjer(linjer.get(n.id, ()))) for n in notatene)

    def kort(self, symbol: str) -> Kort | None:
        notatene = self.notater(symbol)[:1]
        return self._kortene(notatene, bare=notatene[0].id)[0] if notatene else None

    def alle_kort(self) -> list[Kort]:
        """Alle kortene, for «Mine notater» i Min liste og i panelet."""
        return self._kortene(self.alle_notater())


class _Transaksjon:
    """BEGIN IMMEDIATE og COMMIT, eller ROLLBACK ved en feil. En
    IntegrityError blir UgyldigNotat. Skrivelåsen tas før noe leses, så
    sjekkene i skriv og legg_til (ett kort per aksje, og en dobbel post)
    gjelder fortsatt når raden settes inn."""

    def __init__(self, tilkobling: sqlite3.Connection):
        self._tilkobling = tilkobling

    def __enter__(self) -> None:
        if self._tilkobling.in_transaction:
            raise RuntimeError(
                "Tilkoblingen har en aapen transaksjon. Adapteren styrer transaksjonen selv - avslutt kallerens foerst."
            )
        self._tilkobling.execute("BEGIN IMMEDIATE")

    def __exit__(self, slag, feil, spor) -> bool:
        if slag is None:
            self._tilkobling.execute("COMMIT")
            return False
        if self._tilkobling.in_transaction:
            self._tilkobling.execute("ROLLBACK")
        if isinstance(feil, sqlite3.IntegrityError):
            raise UgyldigNotat(f"notatet ble avvist av basen: {feil}") from feil
        return False


def andre_aksjer_har_ki_rad(tilkobling: sqlite3.Connection, dato: date, symbol: str) -> bool:
    """Har en annen aksje en rad i KI-loggen for dagen? Bare lesing (AD-10),
    og utenfor porten, som bare har skriv og lesemetodene for emner (svar
    kl. 23:57 15.10). Radene tolkes ikke, saa en rad som ikke kan leses for en
    annen dag eller aksje endrer ikke svaret (gjennomgangen av PR 2, BH1, ECH)."""
    return (
        tilkobling.execute(
            "SELECT EXISTS(SELECT 1 FROM ki_logg WHERE slag = ? AND dato = ? AND ifnull(symbol, '') != ?)",
            (AKSJE, dato.isoformat(), symbol),
        ).fetchone()[0]
        == 1
    )


def _kirad(rad) -> KIRad:
    (
        slag,
        dato,
        symbol,
        melding_id,
        grunnlag,
        regelen,
        tekst,
        besto,
        grunn,
        promptversjon,
        tjeneste,
        modell,
        modell_id,
        seed,
        temperatur,
        maskinvare,
        ollama_versjon,
    ) = rad
    return KIRad(
        emne=Emne(slag, date.fromisoformat(dato), symbol=symbol, melding_id=melding_id),
        grunnlag=json.loads(grunnlag),
        regelen=regelen,
        tekst=tekst,
        besto=bool(besto),
        grunn=grunn,
        promptversjon=promptversjon,
        tjeneste=tjeneste,
        modell=modell,
        modell_id=modell_id,
        seed=seed,
        temperatur=temperatur,
        maskinvare=maskinvare,
        ollama_versjon=ollama_versjon,
    )
