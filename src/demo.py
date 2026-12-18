"""Demoversjonen - story 3.4, FR-411.

Lager demobasen data/db/demo.db med 18 oppdiktede selskaper (story 8.35: de
15 i DEMOUNIVERS og de tre egne i EGNE_I_DEMOEN), kurser etter regelen
under, og en vurdering per aksje og boersdag fra STARTDAG. Kommandoen gjoer ingen
nettkall, leser ingen noekkel og importerer verken requests, eodhd eller
fetch_prices.

    uv run python src/demo.py

Regelen for kursene (spesifikasjonen til 3.4, Boundaries):
- 195 handelsdager fra 2026-01-02 til SLUTTDATO, fredag 2026-10-09, etter
  boersdag.er_boersdag. Kalenderen dekker 2026.
- Hver aksje har sitt eget frø, FROE * 100 + nummeret i DEMOLISTA, og sin
  egen random.Random. Python lover bare at random() gir samme rekke med samme
  frø paa tvers av versjoner, saa normalfordelingen lages her med Box-Muller
  paa random(), ikke med gauss() eller normalvariate().
- Daglig logavkastning er drift + volatilitet * z, med drift og volatilitet
  etter sektor. Volumet er et nivaa per aksje ganger exp(0,3 * z), og med
  sannsynlighet 0,04 tre ganger det. adjusted_close er lik close, unntatt
  dagene foer JUSTERINGSDAG for JUSTERT_I_DEMOEN (under). Kursene avrundes til
  to desimaler og volumet til heltall.
- Story 8.39 (spoersmaal 2, gruppens svar 10.12 kl. 20:00): Brattfjell Energi
  har én oppdiktet justeringsdag, mandag 17.08. Sluttkursen dagene foer er 3 %
  hoeyere enn den justerte kursen, som naar kilden regner de eldre kursene om.
  Den justerte kursen, som signalet, grafen og endringen bruker, er som foer,
  saa vurderingene og eksempeltekstene staar.
- Siste dag faller Brattfjell Energi 6 % med tre ganger volumet, saa minst en
  aksje skiller seg ut.
- Siste dag har tre aksjer til en fast endring fra sluttkursen dagen foer og
  et volum som er en faktor av volumnivaaet i START (SISTE_DAG). Ulikt regelen
  for Brattfjell Energi, som tar 6 % av dagens trukne kurs, er endringen
  regnet fra gaarsdagens avrundede sluttkurs, saa den blir noeyaktig. Alle de 10
  fargekombinasjonene av de tre sjekkene finnes paa SLUTTDATO, fra 3 groenne
  til 3 graa (beslutningen 16.10 kl. 21:49 under story 2.12): Kvitstein Mineral
  +3,5 % med tre ganger volumet gir 3 groenne, Laksevik Sjoemat +3 % med 2,5
  ganger gir 2 groenne og 1 roed, og Lastfjord Container +2,5 % med vanlig
  volum gir 1 groenn og 2 graa. Tallene fra froeet trekkes ogsaa den dagen, og
  de andre dagene og de andre aksjene er som foer. Ingen av de tre er
  SKILLER_SEG_UT eller NYLIG_NOTERT.
- Varde Systemer har bare de siste 30 dagene (nylig notert). Da viser sidene
  ogsaa «signalet kunne ikke regnes» og «Trenger 51 dager». (En aksje uten
  siste dag ble tatt ut 10.10: den flyttet datoen over tabellen til dagen
  foer, se Spec Change Log i spesifikasjonen.)
- Story 8.35 (gruppens svar 07.12 kl. 01:12): ingen aksje er uten kurser fra
  start. Matfjord Merkevarer, som til 8.35 var uten kurser med vilje, har
  serien frøet sitt alltid har trukket, og de tre egne har hver sin, med
  numrene 15-17, saa seriene til de 15 er som foer.

Vurderingene: for hver boersdag og hver aksje er raden det vurder() gir for
serien fram til dagen, skrevet med SqliteVurderingslager.skriv uendret og
lagerets klokke stilt paa dagen (AD-7, merknaden 2026-10-03). Story 3.4c
(avgjoerelsen 21.10 kl. 23:09): bare fra STARTDAG, mandag 21.09, tre uker
foer SLUTTDATO, slik den ekte versjonen har signal bare fra foerste henting.
Story 2.17 (gruppens svar 2026-11-14 kl. 05:41-05:49): dagene foer STARTDAG
faar signalet regnet i ettertid, med samme funksjon som hentingen
(ettertid.fyll_i_ettertid) og klokka paa SLUTTDATO, og er merket «i
ettertid». Ingen kveldsrad og ingen KI-tekst endres. Kursene, de 10
fargekombinasjonene og KI-tekstene paa SLUTTDATO er som foer. En demobase fra
foer, med en kveldsrad foer STARTDAG eller uten rader i ettertid, gjenkjennes
med gammel_demobase, og webserveren ber om at den lages paa nytt.

Hovedindeksen (story 2.8, PR 1): DEMOINDEKS, «Demoindeksen», er oppdiktet,
som selskapene. Den starter paa INDEKS_START, og dagens endring er snittet av
endringen i justert sluttkurs for de 15 i DEMOUNIVERS som har kurs baade dagen
foer og dagen, saa indeksen foelger demoaksjene. Story 8.35 (gruppens svar
07.12 kl. 08:45): de tre egne er ikke med i indeksen, saa eksempeltekstene
for de 13 staar. Den har en rad for hver demodag og
lagres med SqliteIndekslager i tabellen indeks, ikke i aksje eller kurs, saa
«x av N» ikke teller den. Volumet er summen av volumet for de 15 med kurs.

De egne (story 8.35): de tre i EGNE_I_DEMOEN staar i aksje med inn satt til
FOERSTE_DAG, og hver har et oenske om aa foelge som er tatt i bruk samme dag,
slik hentingen etterlater det i den ekte versjonen (valg.ta_i_bruk). Da er de
«Egen» paa sidene og staar under «Dine egne aksjer» som «Hentet», og lista er
full (valg.TAK). Ingen oensker venter.

Min liste (story 8.3, gruppens svar 19.10 kl. 10:29): demoen starter med
fem merket, MERKET_I_DEMOEN, tre fra «Skilte seg ut» og to fra «Øvrige
aksjer» paa SLUTTDATO, saa begge delene av tabellen synes i lista. Den ekte
basen starter med en tom liste.

KI-tekstene (story 3.4b): radene for siste demodag ligger ferdige i
src/demo_ki_tekster.json, 13 laget én gang med Gemma (demo_ki.py). Story 8.35
(gruppens svar 07.12 kl. 01:25 og 08:45): radene for Matfjord Merkevarer og
de tre egne, og teksten om dagen, er skrevet for haand i de faste
setningsformene, med modellnavnet kilogg.SKREVET_FOR_HAAND, saa siden ikke
sier «Laget av KI» om dem. Kommandoen
leser fila og skriver radene i KI-loggen med klokka stilt paa SLUTTDATO, saa
aksjesiden viser KI-teksten uten Ollama og uten nett.

Merket: PRAGMA application_id = DEMOMERKE. Bare denne kommandoen setter det.
Kommandoen nekter en fil uten merket, ogsaa en tom fil, og lager en demobase
paa nytt fra bunnen. Hentingen nekter en base med merket.
"""

import argparse
import math
import os
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import lagring_sqlite
from boersdag import er_boersdag
from demo_ki import les_dagsraden, les_radene, sjekk_radene, skriv_radene
from ettertid import fyll_i_ettertid
from indeksdata import Indeks
from kursdata import Aksje, Kursrad
from lagring_sqlite import (
    DEMOMERKE,
    SqliteEttertidslager,
    SqliteIndekslager,
    SqliteKurslager,
    SqliteMinlistelager,
    SqliteNotatlager,
    SqliteVurderingslager,
    aapne_base,
    les_merket,
)
from migrering import siste_versjon, versjon
from signalberegning import vurder

OSLO = ZoneInfo("Europe/Oslo")

# Kommandoen den tomme siden viser naar demobasen mangler (story 3.4), en for
# hver maate aa kjoere paa, som hentekommandoen i app.py. I Docker lager
# demo-lag i compose.yaml demobasen i volumet ose-demo. README har begge, og
# en test i tests/test_docker.py holder dem like (PR 2).
DEMOKOMMANDO = "uv run python src/demo.py"
DEMOKOMMANDO_DOCKER = "docker compose run --rm demo-lag"

FROE = 20261009
FOERSTE_DAG = date(2026, 1, 2)
SLUTTDATO = date(2026, 10, 9)
# Story 3.4c: foerste dag med vurdering, mandag tre uker foer SLUTTDATO.
STARTDAG = date(2026, 9, 21)
NYLIG_NOTERT_DAGER = 30

# Navnene og tickerne er kontrollert for haand av en av oss mot lista over aksjer
# i Oslo hos Euronext 10.10 kl. 12:25, og raadet med et soek paa nettet
# samme dag (spesifikasjonen til 3.4). Programmet henter aldri lista.
DEMOUNIVERS: tuple[Aksje, ...] = (
    Aksje("BRFE", "BRFE.OL", "Brattfjell Energi", "Energi"),
    Aksje("HVDO", "HVDO.OL", "Havdyp Olje", "Energi"),
    Aksje("NLYS", "NLYS.OL", "Nordlysfeltet", "Energi"),
    Aksje("SLVP", "SLVP.OL", "Sølvbank Petroleum", "Energi"),
    Aksje("FJSB", "FJSB.OL", "Fjellheim Sparebank", "Finans"),
    Aksje("TRHF", "TRHF.OL", "Trygghavn Forsikring", "Finans"),
    Aksje("VRDS", "VRDS.OL", "Varde Systemer", "Industri"),
    Aksje("KVST", "KVST.OL", "Kvitstein Mineral", "Materialer"),
    Aksje("JGRD", "JGRD.OL", "Jordgrøde Gjødsel", "Materialer"),
    Aksje("BLGT", "BLGT.OL", "Bølgetopp Tankers", "Shipping"),
    Aksje("LSTF", "LSTF.OL", "Lastfjord Container", "Shipping"),
    Aksje("SGNT", "SGNT.OL", "Signalnett", "Telekom"),
    Aksje("LKSV", "LKSV.OL", "Laksevik Sjømat", "Sjømat"),
    Aksje("TROY", "TROY.OL", "Tareøy Havbruk", "Sjømat"),
    Aksje("MTFJ", "MTFJ.OL", "Matfjord Merkevarer", "Konsum"),
)

# Story 8.35 (gruppens svar 07.12 kl. 01:12, 01:25 og 08:45): demoen starter
# med 18 aksjer, som er taket (valg.TAK): de 15 og tre egne. De tre står også
# i DEMOBOERSEN, med bransjen fra ferdige_lister.DEMOBRANSJE.
EGNE_I_DEMOEN: tuple[Aksje, ...] = (
    Aksje("HAVR", "HAVR.OL", "Havrand Shipping", "Shipping"),
    Aksje("HVLK", "HVLK.OL", "Havlys Kraft", "Kraft"),
    Aksje("BRKR", "BRKR.OL", "Breivik Kraft", "Kraft"),
)
# Lista demoen starter med. DEMOUNIVERS er fortsatt de 15: demoindeksen
# regnes av dem, og sidene i investorsider.py gjelder dem.
DEMOLISTA: tuple[Aksje, ...] = (*DEMOUNIVERS, *EGNE_I_DEMOEN)

# Oppdiktet, som selskapene. Ikke sjekket mot lista hos Euronext ennå
# (spesifikasjonen 2.8a, «Valgene i PR 1»).
DEMOINDEKS = Indeks("DEMIX", "DEMIX.OL", "Demoindeksen")
INDEKS_START = 1400.0

# Story 2.12 (spørsmål 10): oppdiktede selskaper på «Demo Børs» som kan
# velges under «Følg en aksje», i tillegg til de 15. HVLK og NRDE har en
# måling av omsetningen (i MNOK), én over og én under de 32 signalet er målt
# på, så begge tekstene i dialogen vises. Story 8.43 (spørsmål 7, rettet i
# gjennomgangen 12.12, L10): VKVF har også en måling, 4 MNOK, så «Under 10
# MNOK» ikke står tom i demoen. SKRH og TNDT er ikke målt (DEMOMAALT).
DEMOBOERSEN: tuple[tuple[str, str], ...] = (
    ("HVLK", "Havlys Kraft"),
    ("NRDE", "Nordnes Eiendom"),
    ("SKRH", "Skarvik Helse"),
    ("TNDT", "Tindtopp Teknologi"),
    ("VKVF", "Vikvåg Forbruk"),
    # Story 8.22 (tillegget 10.11 kl. 17:16, svaret kl. 15:57): sju til, så
    # søket, filtrene, antallet, sorteringen og «ikke målt ennå» kan ses i
    # demoen. Kraft har tre målte og én som ikke er målt.
    ("BRKR", "Breivik Kraft"),
    ("STRM", "Strømsvik Kraft"),
    ("LYSV", "Lysvann Kraft"),
    ("KVEI", "Kvernvik Eiendom"),
    ("FJHE", "Fjordlys Helse"),
    ("DATN", "Datanes Teknologi"),
    ("HAVR", "Havrand Shipping"),
)
DEMOMAALT = {
    "HVLK": 85.0,
    "NRDE": 12.4,
    "BRKR": 48.0,
    "STRM": 21.5,
    "KVEI": 37.0,
    "FJHE": 64.0,
    "DATN": 55.0,
    "HAVR": 90.0,
    # Story 8.43 (spørsmål 7, gruppens svar 11.12 kl. 12:18): oppdiktet måling,
    # så «Under 10 MNOK» ikke står tom og grå i demoen. LYSV, SKRH og TNDT er
    # fortsatt ikke målt.
    "VKVF": 4.0,
}

NYLIG_NOTERT = "VRDS"
SKILLER_SEG_UT = "BRFE"

# Story 8.39 (spoersmaal 2): den ene justeringsdagen i demoen, innenfor 6
# maaneder fra SLUTTDATO, saa den staar i kursgrafen fra start, og foer
# eksempelnotatet 22.09. Sluttkursen foer dagen er JUSTERING hoeyere enn den
# justerte (justeringsdager.py ser forskjellen i endringen den dagen).
JUSTERT_I_DEMOEN = "BRFE"
JUSTERINGSDAG = date(2026, 8, 17)
JUSTERING = 0.03

# Story 8.3: de fem som er merket i Min liste naar demoen starter. BRFE, KVST
# og NLYS skiller seg ut paa SLUTTDATO, LSTF og SGNT er blant de oevrige.
MERKET_I_DEMOEN = ("BRFE", "KVST", "NLYS", "LSTF", "SGNT")

# Story 8.21 (tillegg 2, gruppens svar 10.11 kl. 15:57): oppdiktede notater fra
# tidligere dager i demoserien, så «Etterpå» har tall. (aksje, notatdag, tekst).
# Tekstene gir ingen råd og sier aldri om noe var riktig (NFR-06).
# Story 8.37a (gruppens svar 05.12 kl. 15:54 og 07.12 kl. 10:49): eksemplene
# har ikke lenger et kjøp eller et salg ved notatet, og ingen tekst nevner det.
DEMONOTATER = (
    ("BRFE", date(2026, 9, 22), "Eksempel: to av sjekkene slo ut samme dag. Ser hva som skjer de neste ukene."),
    (
        "BRFE",
        date(2026, 10, 1),
        "Eksempel: kursen falt mer enn hovedindeksen i dag. Noterer det for å se det igjen senere.",
    ),
    ("KVST", date(2026, 9, 24), "Eksempel: høyt volum uten nyheter jeg vet om. Vil se om det varer."),
    ("NLYS", date(2026, 10, 6), "Eksempel: signalet skiftet retning. Vil se hvordan uka ender."),
)

# Siste dag for tre aksjer: (endring fra sluttkursen dagen foer, volumet som
# faktor av volumnivaaet i START). Regelen staar i modulens docstring.
SISTE_DAG = {
    "KVST": (0.035, 3.0),  # 3 groenne
    "LKSV": (0.03, 2.5),  # 2 groenne og 1 roed
    "LSTF": (0.025, 1.0),  # 1 groenn og 2 graa
}

# Daglig drift og volatilitet i logavkastningen, etter sektor.
SEKTOR = {
    "Energi": (0.0002, 0.018),
    "Finans": (0.0003, 0.012),
    "Industri": (0.0006, 0.020),
    "Materialer": (0.0001, 0.016),
    "Shipping": (0.0001, 0.022),
    "Telekom": (0.0, 0.010),
    "Sjømat": (0.0002, 0.017),
    "Konsum": (0.0001, 0.009),
    # Story 8.35: to av de tre egne.
    "Kraft": (0.0002, 0.014),
}

# Startkurs og volumnivaa per aksje, i samme rekkefoelge som DEMOLISTA.
START = (
    (212.0, 3_200_000),
    (148.5, 1_100_000),
    (36.4, 2_600_000),
    (88.0, 900_000),
    (174.2, 1_800_000),
    (205.0, 600_000),
    (61.5, 400_000),
    (119.0, 1_500_000),
    (402.0, 700_000),
    (164.0, 1_200_000),
    (27.9, 2_100_000),
    (131.5, 1_000_000),
    (226.0, 800_000),
    (79.4, 500_000),
    (102.0, 300_000),
    # Story 8.35: de tre egne. Oppdiktet, som de andre, og satt slik at
    # medianen av kurs ganger volum ligger over grensen for «Utenfor
    # målingen» (valg.GRENSE_MNOK).
    (64.0, 1_400_000),
    (94.5, 900_000),
    (137.0, 450_000),
)
assert len(START) == len(DEMOLISTA)


def handelsdager() -> list[date]:
    """Boersdagene fra FOERSTE_DAG til SLUTTDATO, etter kalenderen."""
    dager, dag = [], FOERSTE_DAG
    while dag <= SLUTTDATO:
        if er_boersdag(dag):
            dager.append(dag)
        dag += timedelta(days=1)
    return dager


def _normal(rng: random.Random) -> float:
    """Standard normalfordelt tall med Box-Muller paa random()."""
    u1 = 1.0 - rng.random()  # i (0, 1], saa log(u1) er endelig
    u2 = rng.random()
    return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)


def serie(nummer: int, aksje: Aksje, dager: list[date]) -> list[Kursrad]:
    """Kursene for en aksje etter regelen i modulens docstring."""
    rng = random.Random(FROE * 100 + nummer)
    drift, volatilitet = SEKTOR[aksje.sektor]
    kurs, volumnivaa = START[nummer]
    rader = []
    for i, dag in enumerate(dager):
        z, z_volum = _normal(rng), _normal(rng)
        topp = rng.random() < 0.04
        if i > 0:
            kurs *= math.exp(drift + volatilitet * z)
        volum = volumnivaa * math.exp(0.3 * z_volum) * (3 if topp else 1)
        if aksje.symbol == SKILLER_SEG_UT and dag == SLUTTDATO:
            kurs *= 0.94
            volum = volumnivaa * 3
        if aksje.symbol in SISTE_DAG and dag == SLUTTDATO:
            endring, faktor = SISTE_DAG[aksje.symbol]
            kurs = rader[-1].slutt * (1 + endring)
            volum = volumnivaa * faktor
        slutt = round(kurs, 2)
        # Story 8.39: dagene før justeringsdagen har en høyere sluttkurs, og
        # den justerte kursen er den samme som før.
        ujustert = (
            round(slutt * (1 + JUSTERING), 2) if aksje.symbol == JUSTERT_I_DEMOEN and dag < JUSTERINGSDAG else slutt
        )
        rader.append(Kursrad(dato=dag, slutt=ujustert, justert_slutt=slutt, volum=int(round(volum))))
    if aksje.symbol == NYLIG_NOTERT:
        rader = rader[-NYLIG_NOTERT_DAGER:]
    return rader


def indeksserie(serier: dict[str, list[Kursrad]], dager: list[date]) -> list[Kursrad]:
    """Demoindeksen etter regelen i modulens docstring, en rad per dag, av
    seriene den faar. Story 8.35: _bygg gir den bare de 15 i DEMOUNIVERS."""
    paa_dag = {symbol: {r.dato: r for r in rader} for symbol, rader in serier.items()}
    nivaa, rader = INDEKS_START, []
    for i, dag in enumerate(dager):
        med_kurs = [d for d in paa_dag.values() if dag in d]
        if i > 0:
            endringer = [
                d[dag].justert_slutt / d[dager[i - 1]].justert_slutt - 1 for d in med_kurs if dager[i - 1] in d
            ]
            if endringer:
                nivaa *= 1 + sum(endringer) / len(endringer)
        slutt = round(nivaa, 2)
        rader.append(Kursrad(dato=dag, slutt=slutt, justert_slutt=slutt, volum=sum(d[dag].volum for d in med_kurs)))
    return rader


def skriv_demonotatene(tilkobling) -> None:
    """Story 8.21 (tillegg 2): notatene i DEMONOTATER, gjennom porten
    webserveren bruker. Story 8.37b (svaret 07.12 kl. 10:49 på spørsmål 18):
    en aksje har ett kort, så det andre eksemplet på samme aksje blir en
    linje i kortet. Demoen har da ett kort med en linje og to uten."""
    lager = SqliteNotatlager(tilkobling)
    for symbol, dag, tekst in DEMONOTATER:
        # Gjennomgangen av tilleggene (ECH2, BH8): kl. 23:00, etter hentingen
        # kl. 22:30, så siden viste dagen da notatet ble skrevet.
        laget = datetime(dag.year, dag.month, dag.day, 23, 0, tzinfo=OSLO)
        if lager.kort(symbol) is None:
            lager.skriv(symbol, dag, tekst, laget)
        else:
            lager.legg_til(symbol, dag, tekst, laget)


def _klokke_for(dag: date):
    # Story 2.3: kl. 22:30, en halvtime etter TIDSGRENSE i hentingen, som den
    # ekte versjonen fra 20.10 (gruppens svar 19.10 kl. 22:19, og beslutningen
    # 16.10 kl. 11:46 om at demoen er lik den ekte). 19.10 var det kl. 21:30.
    oeyeblikk = datetime(dag.year, dag.month, dag.day, 22, 30, tzinfo=OSLO)
    return lambda: oeyeblikk


class IkkeEnDemobase(Exception):
    """Fila finnes og har ikke demomerket. Demokommandoen roerer den ikke."""


def lag_demobase(sti: Path, skriv=print, med_ki: bool = True) -> None:
    """Lager demobasen i sti. En demobase som finnes, lages paa nytt.

    med_ki=False lager den uten KI-radene. Bare demo_ki.py bruker det, naar
    tekstene lages paa nytt (story 3.4b).

    Reiser IkkeEnDemobase hvis fila finnes uten merket, ogsaa naar den er tom,
    foer noe er skrevet (FR-411, AD-7).

    Basen bygges i en egen fil ved siden av (demo.db.ny) og byttes inn med
    os.replace foerst naar alt er skrevet. En byggingen som stopper halvveis,
    etterlater aldri en halv demobase med merket der webserveren leter
    (gjennomgangen av PR 1, BH2 og ECH5).
    """
    sti = Path(sti)
    if sti.exists() and not lagring_sqlite.er_demobase(sti):
        raise IkkeEnDemobase(
            f"{sti.name} finnes og er ikke en demobase. Demokommandoen skriver "
            "aldri til en base uten demomerket (FR-411)."
        )
    radene = _ki_radene(skriv) if med_ki else []
    ny = sti.with_name(sti.name + ".ny")
    for rest in _med_hjelpefiler(ny):
        rest.unlink(missing_ok=True)
    try:
        _bygg(ny, radene)
    except BaseException:
        for rest in _med_hjelpefiler(ny):
            rest.unlink(missing_ok=True)
        raise
    for rest in _med_hjelpefiler(sti)[1:]:
        rest.unlink(missing_ok=True)
    os.replace(ny, sti)
    dager = handelsdager()
    skriv(
        f"Laget {sti.name}: {len(DEMOLISTA)} oppdiktede selskaper, "
        f"{len(dager)} handelsdager fra {dager[0]} til {dager[-1]}. Eksempeltall, "
        "ikke data fra Oslo Børs. Ingen nettkall."
    )
    if radene:
        aksjene = [rad for rad in radene if rad.emne.slag == "aksje"]
        skriv(f"KI-tekst for {len(aksjene)} aksjer på siste dag, fra demo_ki_tekster.json. Ingen kall til modellen.")
        if len(aksjene) < len(radene):
            skriv("KI-tekst om dagen på forsiden, fra demo_ki_dagen.json.")


def gammel_demobase(tilkobling) -> bool:
    """Story 3.4c: om demobasen er laget foer vurderingene startet paa
    STARTDAG, altsaa har en kveldsrad foer den. Story 2.17: eller er laget foer
    signalet ble regnet i ettertid, altsaa ikke har en eneste rad i ettertid.
    Story 8.35: eller er laget foer demoen fikk 18 aksjer, altsaa mangler en
    av de tre egne i aksje. Ingenting i demoen sletter en rad i aksje.
    Gjennomgangen av 8.39 (ECH4): eller mangler justeringsdagen.
    Gjennomgangen av 4.4 (ECH3): eller staar paa en eldre migrasjon enn
    koden, som foer 0018_reservetekst.sql. Webserveren migrerer ikke
    demobasen, og KI-loggen krever siste versjon.
    Leser bare."""
    if versjon(tilkobling) < siste_versjon(lagring_sqlite.MIGRASJONSKATALOG):
        return True
    kolonner = {rad[1] for rad in tilkobling.execute("PRAGMA table_info(vurdering)")}
    if "regnet" not in kolonner:
        return True
    i_basen = {symbol for (symbol,) in tilkobling.execute("SELECT symbol FROM aksje")}
    if not {a.symbol for a in EGNE_I_DEMOEN} <= i_basen:
        return True
    rad = tilkobling.execute(
        "SELECT 1 FROM vurdering WHERE dato < ? AND regnet = 'kveld' LIMIT 1", (STARTDAG.isoformat(),)
    ).fetchone()
    if rad is not None:
        return True
    # Gjennomgangen av 8.39 (ECH4): eller er laget foer demoen fikk
    # justeringsdagen, altsaa har lik sluttkurs og justert kurs for
    # JUSTERT_I_DEMOEN dagen foer JUSTERINGSDAG. Da har grafen ingen strek, og
    # siden sier at demobasen maa lages paa nytt.
    foer = tilkobling.execute(
        "SELECT slutt, justert_slutt FROM kurs WHERE symbol = ? AND dato < ? ORDER BY dato DESC LIMIT 1",
        (JUSTERT_I_DEMOEN, JUSTERINGSDAG.isoformat()),
    ).fetchone()
    if foer is not None and foer[0] == foer[1]:
        return True
    return tilkobling.execute("SELECT 1 FROM vurdering WHERE regnet = 'ettertid' LIMIT 1").fetchone() is None


def _ki_radene(skriv) -> list:
    """KI-radene fra fila, sjekket mot demoen. Kan fila ikke leses, eller
    stemmer den ikke, lages demoen uten KI-tekst og sier hvorfor, som
    hentingen (NFR-04): KI-laget stopper aldri demoen (gjennomgangen, BH2 og
    ECH3)."""
    try:
        radene = les_radene()
        sjekk_radene(radene, SLUTTDATO, {a.symbol for a in DEMOLISTA})
    except (OSError, ValueError) as feil:
        skriv(f"KI-tekstene i demoen kunne ikke leses ({type(feil).__name__}: {feil}). Demoen lages uten KI-tekst.")
        return []
    # Story 10.6: teksten om dagen, fra sin egen fil. Kan den ikke leses,
    # staar tekstene for aksjene, og forsiden sier at dagen er uten KI-tekst.
    try:
        dagen = les_dagsraden()
        if dagen.emne.dato != SLUTTDATO:
            raise ValueError(f"teksten om dagen gjelder {dagen.emne.dato}, ikke {SLUTTDATO}")
    except (OSError, ValueError) as feil:
        skriv(f"Teksten om dagen i demoen kunne ikke leses ({type(feil).__name__}: {feil}). Forsiden er uten den.")
        return radene
    return [*radene, dagen]


def _med_hjelpefiler(sti: Path) -> list[Path]:
    """Basen og hjelpefilene SQLite kan legge ved siden av den."""
    return [sti, *(sti.with_name(sti.name + ending) for ending in ("-journal", "-wal", "-shm"))]


def _bygg(sti: Path, radene: list | None = None) -> None:
    """Skriver hele demobasen i sti, som ikke finnes fra foer."""
    tilkobling = aapne_base(sti)
    try:
        tilkobling.execute(f"PRAGMA application_id = {DEMOMERKE}")
        # Demobasen kan alltid lages paa nytt, saa den skrives uten fsync per
        # transaksjon. Det gjelder bare denne tilkoblingen.
        tilkobling.execute("PRAGMA synchronous = OFF")
        assert les_merket(tilkobling) == DEMOMERKE
        # AD-21: de 15 fra 0003 har ingen rader og kan slettes. aksje faar
        # DEMOLISTA i samme rekkefoelge.
        dager = handelsdager()
        with tilkobling:
            tilkobling.execute("DELETE FROM aksje")
            tilkobling.executemany(
                "INSERT INTO aksje (symbol, ticker, navn, sektor) VALUES (?, ?, ?, ?)",
                [(a.symbol, a.ticker, a.navn, a.sektor) for a in DEMOLISTA],
            )
            # Story 8.35: de tre egne kom inn fra et oenske som er tatt i
            # bruk, slik valg.ta_i_bruk etterlater det: inn i aksje, og
            # tatt_i_bruk i oenske. Ingen oensker venter.
            inn = dager[0].isoformat()
            laget = datetime(dager[0].year, dager[0].month, dager[0].day, 12, 0, tzinfo=OSLO).isoformat()
            for a in EGNE_I_DEMOEN:
                tilkobling.execute("UPDATE aksje SET inn = ? WHERE symbol = ?", (inn, a.symbol))
                tilkobling.execute(
                    "INSERT INTO oenske (handling, symbol, navn, sektor, laget, tatt_i_bruk) "
                    "VALUES ('folg', ?, ?, ?, ?, ?)",
                    (a.symbol, a.navn, a.sektor, laget, inn),
                )

        serier = {a.symbol: serie(n, a, dager) for n, a in enumerate(DEMOLISTA)}
        # Kl. 22:15 fra 20.10, som hentingen (story 2.3); 19.10 var det kl. 21:15.
        hentet = datetime(SLUTTDATO.year, SLUTTDATO.month, SLUTTDATO.day, 22, 15, tzinfo=OSLO)
        kurslager = SqliteKurslager(tilkobling, DEMOLISTA)
        for symbol, rader in serier.items():
            if rader:
                kurslager.erstatt_serie(symbol, rader, hentet)
        # Story 8.35 (gruppens svar 07.12 kl. 08:45): demoindeksen regnes av
        # de 15, uten de tre egne, saa eksempeltekstene for de 13 staar.
        de_15 = {a.symbol: serier[a.symbol] for a in DEMOUNIVERS}
        SqliteIndekslager(tilkobling, (DEMOINDEKS,)).erstatt_serie(DEMOINDEKS.symbol, indeksserie(de_15, dager), hentet)

        # Story 3.4c: vurderingene bare fra STARTDAG, som den ekte fra foerste henting.
        for dag in (d for d in dager if d >= STARTDAG):
            lager = SqliteVurderingslager(tilkobling, _klokke_for(dag), DEMOLISTA)
            for aksje in DEMOLISTA:
                fram_til = [r for r in serier[aksje.symbol] if r.dato <= dag]
                lager.skriv(aksje.symbol, dag, vurder(fram_til, dag))

        # Story 2.17: dagene foer STARTDAG faar signalet i ettertid, med samme
        # funksjon som hentingen og klokka paa SLUTTDATO, kl. 22:30.
        klokke = _klokke_for(SLUTTDATO)
        fyll_i_ettertid(kurslager, SqliteEttertidslager(tilkobling, klokke, DEMOLISTA), DEMOLISTA, SLUTTDATO)

        # Story 2.12: lista over «Demo Børs» og to målinger av omsetningen.
        with tilkobling:
            tilkobling.executemany(
                "INSERT INTO boersliste (kode, navn) VALUES (?, ?)",
                sorted({*DEMOBOERSEN, *((a.symbol, a.navn) for a in DEMOLISTA)}),
            )
            maalt = hentet.astimezone(OSLO).replace(hour=22, minute=40).isoformat()
            fra = (SLUTTDATO - timedelta(days=91)).isoformat()
            tilkobling.executemany(
                "INSERT INTO omsetning (symbol, maalt, fra, til, handelsdager, dager_uten_volum, rader_uten_tall, "
                "median_omsetning, feil) VALUES (?, ?, ?, ?, 63, 0, 0, ?, NULL)",
                [(s, maalt, fra, SLUTTDATO.isoformat(), mnok * 1_000_000) for s, mnok in DEMOMAALT.items()],
            )

        # Story 8.3: fem merket i Min liste, gjennom porten webserveren bruker.
        minliste = SqliteMinlistelager(tilkobling)
        for symbol in MERKET_I_DEMOEN:
            minliste.merk(symbol)

        # Story 8.21 (tillegg 2): eksemplene på notater,
        # gjennom porten webserveren bruker.
        skriv_demonotatene(tilkobling)

        # Story 3.4b: KI-radene for siste demodag, fra fila. Alle skal skrives
        # (gjennomgangen, BH3): sjekk_radene har sett at hver aksje har én.
        if radene:
            skrevet = skriv_radene(tilkobling, radene, _klokke_for(SLUTTDATO))
            if skrevet != len(radene):
                raise RuntimeError(f"{skrevet} av {len(radene)} KI-rader ble skrevet i demobasen")
    finally:
        tilkobling.close()


def main(argv: list[str] | None = None) -> None:
    argparse.ArgumentParser(description="Lager demobasen data/db/demo.db med oppdiktede tall (FR-411).").parse_args(
        argv
    )
    sti = lagring_sqlite.demo_sti()
    try:
        lag_demobase(sti)
    except IkkeEnDemobase as feil:
        print(f"{feil} Ingenting er skrevet.")
        sys.exit(1)
    except OSError as feil:
        print(
            f"{sti.name} kunne ikke lages: {type(feil).__name__}. Er den åpen i "
            "et annet program, for eksempel webserveren?"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
