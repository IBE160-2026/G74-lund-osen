"""Story 8.37c: omvisningen (spec-8-37c-omvisningen.md).

Gruppens tekst i sju deler (dagsfila 08.12) og svarene kl. 16:55, 17:44,
21:43 og 22:20. PR 1 har steg 1–21 og alt det felles. Testbasene ligger i
tmp_path (conftest.py, regel 22), og ingen test gjør nettkall (AD-8).
Logikken i skriptet kjøres med Node når Node finnes. Ringene og boksen i
nettleseren prøves i test_omvisningen_8_37c_nettleser.py.
"""

import html
import json
import re
import shutil
import sqlite3
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
import omvisning
from lagring_sqlite import demo_sti
from markedsoversikt import RETNINGSGRUPPER, Sortering, sorter
from signalberegning import BLANDET, INGEN, NEGATIV, POSITIV, STANDARD, Parametre
from tallformat import ganger
from test_raadordene_9_12 import raadene
from vurderingsdata import Vurdering

ROT = Path(__file__).resolve().parents[1]
SKRIPTET = ROT / "src" / "static" / "hjelp.js"
MALENE = ROT / "src" / "templates"
NODE = shutil.which("node")


@pytest.fixture(scope="module")
def demomal(tmp_path_factory):
    sti = tmp_path_factory.mktemp("demo837c") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture(scope="module")
def ektemal(tmp_path_factory):
    """Demoens kurser uten demomerket, så sidene leser den som den ekte."""
    sti = tmp_path_factory.mktemp("ekte837c") / "ose.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    tilkobling = sqlite3.connect(sti)
    try:
        tilkobling.execute("PRAGMA application_id = 0")
        tilkobling.commit()
    finally:
        tilkobling.close()
    return sti


def _klient(monkeypatch):
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc))
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


@pytest.fixture
def klient(demomal, monkeypatch):
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(demomal, sti)
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    return _klient(monkeypatch)


@pytest.fixture
def ekte(ektemal, monkeypatch):
    import lagring_sqlite

    sti = Path(lagring_sqlite.BASE_STI)
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(ektemal, sti)
    monkeypatch.delenv(app_modul.I_DEMO, raising=False)
    return _klient(monkeypatch)


def dataene(side: str) -> dict:
    m = re.search(
        r'<div id="omvisning" hidden data-side="([^"]*)" data-steg="([^"]*)" data-hopp="([^"]*)" '
        # Story 8.44 (AK44): versjonen står etter aksjen.
        r'data-aksjen="([^"]*)"(?: data-versjon="[^"]*")?></div>',
        side,
    )
    assert m, "dataene for omvisningen mangler"
    return {
        "side": m.group(1),
        "steg": json.loads(html.unescape(m.group(2))),
        "hopp": json.loads(html.unescape(m.group(3))),
        "aksjen": m.group(4),
    }


def tekst(stykke: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", stykke)).split())


def steget(side: str, nr: int) -> dict:
    return next(s for s in dataene(side)["steg"] if s["nr"] == nr)


# --- Antallet og telleren -----------------------------------------------------


class TestAntallet:
    def test_30_i_demoen_og_29_i_den_ekte(self):
        """Del 1, steg 2: ville feilet hvis et steg manglet eller sto to
        ganger, eller steg 20 sto i den ekte versjonen. Story 8.39 (spørsmål
        21): steg 15 er delt i to, så det er ett steg til."""
        demoen = [s["nr"] for s in omvisning.omvisningen(demo=True)]
        den_ekte = [s["nr"] for s in omvisning.omvisningen(demo=False)]
        assert demoen == list(range(1, 31)) and len(demoen) == 30
        assert den_ekte == [n for n in range(1, 31) if n != 20] and len(den_ekte) == 29

    def test_notatene_av_tar_bort_steg_21_og_27(self):
        """Spørsmål 5: ville feilet hvis et steg om notatene sto med «Notater» av."""
        numrene = [s["nr"] for s in omvisning.omvisningen(demo=True, notater=False)]
        assert 21 not in numrene and 27 not in numrene and len(numrene) == 28

    def test_bare_stegene_paa_siden_har_teksten(self):
        steg = omvisning.omvisningen(demo=True, side="oversikt")
        assert all(s["html"] for s in steg if s["side"] == "oversikt" and s["nr"] != 2)
        assert not any(s["html"] for s in steg if s["side"] != "oversikt")

    def test_sidene_har_dataene(self, klient):
        """Ville feilet hvis en side manglet stegene, eller oversikten ikke
        sa hvor aksjesiden er."""
        oversikten = dataene(klient.get("/").data.decode("utf-8"))
        assert oversikten["side"] == "oversikt"
        assert oversikten["aksjen"].startswith("/aksje/")
        assert oversikten["hopp"] == []
        assert dataene(klient.get(oversikten["aksjen"]).data.decode("utf-8"))["side"] == "aksje"
        aksjen = oversikten["aksjen"].removeprefix("/aksje/")
        assert dataene(klient.get(f"/investorside/{aksjen}").data.decode("utf-8"))["side"] == "investorside"


# --- Tekstene, ordrett ----------------------------------------------------------

# Setninger som står ordrett i delene (dagsfila 08.12), med de nye ordene
# etter svaret kl. 22:20 der rådordene stoppet dem.
ORDRETT = {
    1: [
        # Story 8.38 (R1): siste børsdag, ikke «i dag».
        "Hvilke aksjer på Oslo Børs skilte seg ut siste børsdag – og hvorfor?",
        "Hver børsdag sjekker appen tre ting:",
        "Hvilken vei kursen har gått over tid",
        "Svingte mer enn den pleier i dag",
        "Ble handlet mer enn vanlig",
        "Alt grønt: opp på alle tre",
        "Alt rødt: ned på alle tre",
        "Jo flere som slår ut, jo mer har endret seg. Signalet sier hva som har skjedd – ikke hva du bør kjøpe "
        "eller selge.",
        "Kursene kommer fra EODHD, en tjeneste for børsdata. Gratisversjonen gir 20 kall om dagen: 18 aksjer, 1 "
        "til hovedindeksen og 1 i reserve. Du velger blant aksjene på Oslo Børs. KI kan forklare signalet med ord.",
    ],
    3: [
        "Trykk på ? ved en overskrift for å få en forklaring.",
        # Svaret på S9: «Lukk» er en kopi av knappen i hjelpen.
        "Lukk: trykk på ? igjen, eller på",
        "Kan slås av under Innstillinger.",
    ],
    4: [
        "hvor mange av aksjene som skilte seg ut siste børsdag, med 2 eller 3 av 3",
        "disse slo ut på alle tre sjekkene",
        # Gjennomgangen av 8.38 (TH13): setningen fra R4.
        "Mangler noen aksjer tall, står det under overskriften hvorfor.",
    ],
    5: [
        # Story 8.38 (R5): øverst bare i standard rekkefølge.
        "2 eller 3 av 3 står øverst i standard rekkefølge, med gul strek til venstre",
        "gul stjerne: aksjen er i Min liste",
        "tom stjerne: ikke i Min liste. Trykk for å legge den til",
        "alle aksjene appen følger",
        "bare dem med gul stjerne. Tallet på knappen er hvor mange",
        "Stjernen endrer ikke hvilke aksjer appen henter. Det velger du under «Dine egne aksjer».",
    ],
    6: [
        "navnene med strek i tabellene",
        "Trykk på et selskap for å gå rett til aksjesiden. Det virker overalt der et selskap står.",
    ],
    7: [
        # Story 8.42 (spørsmål 11, gruppens svar 10.12 kl. 20:05): retningen med +1 og -1, ikke opp og ned.
        "Slo ut, +1",
        "Slo ut, -1",
        "Slo ikke ut",
        # Story 8.38 (AK28): tre rader med merkene fra tabellen.
        "alle tre slo ut",
        "to slo ut",
        "én slo ut",
        "alle som slo ut, ga +1",
        "alle som slo ut, ga -1",
        # Story 8.42 (spørsmål 25, gruppens svar 11.12 kl. 11:20): ordlistas ord om Blandet.
        "noen ga +1 og noen -1",
        "ingen slo ut",
        "De tre teller like mye. Forklaringen står alltid i boksen «Slik leser du signalet» på oversikten. Bruk "
        "signalet til å velge hvilke aksjer du vil se nærmere på: les aksjesiden og selskapets egne sider, og gjør "
        "din egen vurdering.",
    ],
    8: [
        "Trykk på en overskrift for å sortere. Her er tabellen sortert på Endring.",
        "A til Å",
        "høyest kurs øverst",
        "størst oppgang øverst",
        "3 av 3 øverst",
        "Positiv øverst",
        "Trykk to ganger for motsatt vei. «Standard rekkefølge» tar deg tilbake: de som skilte seg ut, øverst.",
    ],
    9: [
        # Story 8.38 (R7): «Kort om dagen …» står bare med en KI-tekst på siden
        # (data-krever), og står fortsatt i html.
        "Kort om dagen: børsen, aksjene som skilte seg ut, og bransjene.",
        "skrevet av en språkmodell",
        "av og på her, eller under Innstillinger",
        "Hvordan KI holdes i sjakk, ser du på aksjesiden.",
    ],
    10: [
        # Story 8.38 (AK30, del 3 og tillegget kl. 19:42).
        "Siste børsdag",
        "Endringen over en periode",
        "Bla, eller velg en dag",
        "Alt på siden følger valget.",
        "«I år» er fra 1. januar, «1 år» de siste 12 månedene. Gratiskontoen hos EODHD gir kurser ett år tilbake.",
    ],
    11: [
        "mørk søyle: 2 % eller mer, opp eller ned",
        "lys søyle: under 2 %",
        "hovedindeksen",
        "0 %, ingen endring",
        "trykk på merket over en søyle for å gå rett til aksjen",
        "Gapet mellom 0-streken og den stiplede linja er hvor mye indeksen endret seg. En søyle som går lenger opp "
        "enn den stiplede linja, gjorde det bedre enn indeksen. Tallet under indeksen sier hvor mange som gjorde det.",
        # Story 8.38 (R8).
        "Linja er rød når indeksen falt, grønn når den steg, og grå når den sto stille.",
    ],
    # Story 8.38 (AK40 og AK43): steg 12 visuelt, som steg 10.
    12: [
        "du har lagt den til selv",
        "Legg til aksjer appen skal hente, opptil 18 i alt. De får merket Egen .",
        "Legg til",
        "Ta ut",
        "Før kl. 22",
        "Statusen følger hentingen kl. 22:",
        "Venter på henting valgt, ikke hentet ennå",
        "Tatt inn kursene kommer",
        "Hentet står i tabellen",
        "Fjernes ved hentingen tas ut etter kl. 22",
        "Taket er 18. Stjernen ★ velger bare hva som står i Min liste.",
    ],
    13: [
        "Det samme du så i steg 2, nå på aksjens egen side:",
        "de tre sjekkene, én for hver",
        "Neste steg viser tallene bak hver sjekk.",
        "Nøkkeltallene øverst: sluttkurs, endring, signalstyrke og retning for dagen.",
    ],
    15: [
        # Story 8.42 (spørsmål 19, gruppens svar 10.12 kl. 20:05): Trend, Bevegelse og Interesse og «det vanlige».
        # Story 8.44 (AK38, gruppens svar 12.12 kl. 14:08 på spørsmål 27): korte
        # linjer, uten «… gir utslag».
        "Trend: snittet de siste 50 børsdagene",
        "Bevegelse: lyst bånd, vanlig sving",
        "Interesse: gul strek i volumet",
        # Story 8.39 (spørsmål 9, gruppens svar 10.12 kl. 20:00): setningen om
        # prikkene er tatt bort, og det er en rad per merke (steg 4 kl. 19:10).
        "Mørk strek: vanlig volum de 20 børsdagene før",
    ],
    # Story 8.39 (spørsmål 21, svaret 11.12 kl. 14:25): merkene på kurslinja i
    # eget steg, med den grå linja om musa.
    16: [
        # Story 8.44 (AK38, svaret 12.12 kl. 14:08): terskelen som overlinje.
        "Dager med 2 eller 3 av 3:",
        "3 av 3: alle tre slo ut",
        # Svaret 09.12 kl. 01:35 på G7: «Før musa over grafen».
        "Før musa over grafen for å se tallene hver dag.",
    ],
    17: [
        "øverst: appen selv, etter reglene. Står alltid.",
        "under: en språkmodell forklarer de tre sjekkene med vanlige ord",
        "Slik holdes KI i sjakk:",
        "den får bare appens tall for aksjen og dagen",
        "hvert tall sjekkes, og er merket med prikket strek",
        "stemmer et tall ikke, eller står det «kjøp» eller «selg», vises ikke teksten",
        "slå KI av og på her eller under Innstillinger. Signalet blir det samme.",
        # Story 8.38 (spørsmål 12): i demoen er tekstene laget på forhånd.
        "I demoen er tekstene laget på forhånd.",
    ],
    18: [
        "hver børsdag: retningen, de tre merkene og signalstyrken. Trykk på en dag for hele siden den dagen.",
        "regnet ut fra kursene etterpå, ikke samme kveld. Signalstyrken er med, KI-teksten ikke.",
        "hvor mange ganger aksjen har hatt 3 av 3",
        "til høyre: hvor mange dager den uka skilte seg ut",
        "nederst: dagene som skilte seg ut, og hvor ofte hver sjekk slo ut",
        # Story 8.38 (AK45): merket er teksten på siden, fylt inn av skriptet.
        # Svaret 09.12 kl. 01:35 på G5: kanten står bare ved 3 av 3.
        # Story 8.42 (spørsmål 10, gruppens svar 10.12 kl. 20:05): «Gul strek», som boksen på oversikten.
        "Gul strek: 3 av 3 den dagen. KI skriver bare samme kveld, aldri i ettertid, så den ikke finner på noe selv.",
    ],
    19: [
        "Signalet bygger bare på kurs og volum. Nyheter, rapporter og planer finner du hos selskapet selv.",
        "selskapets egne sider med årsrapporter, kvartalstall og presentasjoner",
    ],
    20: ["Slik kan en investorside se ut. Denne er oppdiktet.", "Neste tar deg tilbake til aksjesiden."],
    21: [
        "Kom tilbake senere, så ser du hva som skjedde etterpå.",
        "lagrer teksten med dato og signal for dagen siden viser",
        # «Lagre og følg med» står bare uten stjerne (AKF9); se TestGjennomgangenAvPR1.
        "ny linje med dato i samme kort",
        # Story 8.38 (R15): i demoen til demoen startes på nytt.
        # Story 8.44 (T18, AK4): «Slett linja» ved hver linje.
        "Ett kort per aksje. «Slett linja» tar bort én linje, og «Slett» hele kortet. Notatene lagres bare på denne "
        "maskinen til demoen startes på nytt.",
    ],
    22: [
        "Øverst står siden du kom fra, for eksempel ‹ Markedsoversikt eller ‹ Børsometer. Trykk der for å gå tilbake."
    ],
    23: [
        # Svaret 09.12 kl. 01:35 på G16. Story 8.39 (spørsmål 7, gruppens svar
        # 10.12 kl. 20:00): overskriften sier det nå (svaret 07.12 kl. 00:50).
        "Hele lista på ett blikk. Overskriften sier hvilke bransjer som steg og falt mest. Snittet for hver bransje "
        "står over den.",
        "under: én rute per aksje, samlet etter bransje",
        "Mål mot børsen: slo aksjene hovedindeksen?",
        "Slik leser du børsometeret: fargene, rammene og størrelsen. Neste steg viser dem på kartet.",
    ],
    # Story 8.38 (AK47): små ruter som i børsometeret (spørsmål 33).
    24: [
        "opp 2 % +",
        "opp 0,5 % +",
        "under ±0,5 %",
        "ned 0,5 % +",
        "ned 2 % +",
        "mer handel enn vanlig gir større rute",
        "For en periode er alle like store.",
        "for å gå rett til aksjesiden.",
    ],
    25: [
        "Tallene bak kartet, samlet etter bransje.",
        "volum mot vanlig: lavt, vanlig eller høyt. 1,00 er som vanlig, over 1,5 kan Interesse slå ut",
        "gul strek: aksjen skilte seg ut",
        # TH9: merket som appen viser når tabellen er åpen (spørsmål 11).
        # Svaret på S9: knappen er en kopi fra siden.
        "trykk igjen for å lukke",
    ],
    # Story 8.38 (AK48, R18).
    26: [
        "alle aksjene appen følger",
        "bare aksjene med gul stjerne ★",
        "i Min liste: trykk for å ta den ut",
        "ikke i Min liste: trykk for å ta den inn",
        "Min liste lagres på denne maskinen til demoen startes på nytt.",
    ],
    27: [
        "Alle notatene dine samlet, uansett hvor du er i appen.",
        "åpner og lukker panelet",
        "flytter panelet til den andre siden",
        "slå av notatene helt, så forsvinner knappen",
    ],
    28: [
        "navn eller ticker",
        "filtrer på bransje og omsetning",
        "sorter lista",
        # Story 8.38 (AK49, spørsmål 35).
        "viser bare aksjene grensene i sjekkene er satt for.",
        "viser alle, og alle kan følges.",
        "Høyst 18 i alt, fordi gratisversjonen av kursdataene gir 20 kall om dagen. I demoen kan du velge blant noen "
        "få oppdiktede selskaper.",
    ],
    # Story 8.38 (AK50, tillegg 2, spørsmål 34): første linje og tre grupper.
    29: [
        "Alle demoselskapene i lista kan følges, også de som handles lite.",
        "Lista viser dem med mest omsatt først.",
        "Til høyre på hver rad",
        # Demolista er full (svaret 09.12 kl. 01:35 på G15).
        "Lista er full taket er 18. Fjern eller bytt ut en først.",
        "Ved navnet og omsetningen",
        # Gruppens svar 10.12 kl. 11:40 på spørsmål 46 (BL11) og kl. 15:36.
        "Utenfor målingen handles lite. Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer.",
        "ikke målt ennå måles når appen har kall til overs. Kan følges likevel, og merkes «Utenfor målingen» når den følges.",
        # Svaret på S6: demoen har full liste, så gruppen «Etter et trykk …» og raden
        # «Venter på henting» står ikke.
    ],
    30: [
        "Vis hjelp: viser ? og knappen Omvisning",
        "KI-tekst: av eller på",
        # Gjennomgangen av PR 2 (TH9): kortet «Notater» med sin forklaring.
        "Notater: av eller på",
        # Story 8.38 (R21): i demoen til demoen startes på nytt.
        "Valgene huskes på maskinen til demoen startes på nytt. Omvisningen finner du igjen under «Omvisning» øverst.",
    ],
}

TITLENE = {
    1: "Velkommen til OSE Signal",
    2: "Hvorfor skiller en aksje seg ut?",
    3: "Lurer du på noe? Trykk på ?",
    4: "Det viktigste først",
    5: "Tabellen: alle aksjene",
    6: "Trykk på et selskap",
    7: "Signalstyrke og retning",
    8: "Sorter etter det som betyr noe for deg",
    9: "Dagen med ord, av KI",
    10: "Hvilken dag vil du se?",
    11: "Slo aksjene børsen?",
    # Story 8.38 (AK40).
    12: "Dine egne aksjer",
    13: "Her er aksjen fra eksempelet",
    # Story 8.39 (spørsmål 21, svaret 11.12 kl. 14:25).
    15: "Linjene i grafen",
    16: "Merkene på kurslinja",
    17: "Signalet forklart, med og uten KI",
    18: "Hva skjedde dag for dag?",
    19: "Vil du vite hva som skjer i selskapet?",
    20: "Slik ser det ut i demoen",
    21: "Notatene: skriv ned hva du tenker",
    22: "Veien tilbake",
    23: "Børsometeret: hele lista som et kart",
    24: "Bransjene: én rute per aksje",
    25: "Se tallene som tabell",
    26: "Min liste: bare aksjene med gul stjerne",
    27: "Mine notater: alltid for hånden",
    28: "Følg flere aksjer",
    29: "Følg en aksje med ett trykk",
    30: "Innstillinger",
}


class TestTekstene:
    @pytest.fixture
    def sidene(self, klient):
        oversikten = klient.get("/").data.decode("utf-8")
        aksjen = dataene(oversikten)["aksjen"]
        symbol = aksjen.removeprefix("/aksje/")
        return {
            "oversikt": oversikten,
            "aksje": klient.get(aksjen).data.decode("utf-8"),
            "investorside": klient.get(f"/investorside/{symbol}").data.decode("utf-8"),
            "boersometer": klient.get("/boersometer").data.decode("utf-8"),
            "min_liste": klient.get("/min-liste?vis=alle").data.decode("utf-8"),
            "folg": klient.get("/folg").data.decode("utf-8"),
            "innstillinger": klient.get("/innstillinger").data.decode("utf-8"),
        }

    @pytest.mark.parametrize("nr", sorted(ORDRETT))
    def test_teksten_staar_ordrett(self, sidene, nr):
        """Ville feilet hvis en setning fra delene var endret eller manglet."""
        s = next(s for side in sidene.values() for s in dataene(side)["steg"] if s["nr"] == nr and s["html"])
        for setning in ORDRETT[nr]:
            assert setning in tekst(s["html"]), (nr, setning)

    @pytest.mark.parametrize("nr", sorted(TITLENE))
    def test_tittelen(self, nr):
        """Del 2, steg 1: ville feilet hvis tittelen ikke var det første
        sitatet i steget."""
        assert next(s for s in omvisning.omvisningen(demo=True) if s["nr"] == nr)["tittel"] == TITLENE[nr]

    def test_demolinja_i_demoen(self, klient):
        """Del 1, steg 2: ville feilet hvis demolinja manglet i demoen."""
        demoen = tekst(steget(klient.get("/").data.decode("utf-8"), 1)["html"])
        assert demoen.endswith("Demo med oppdiktede selskaper.")

    def test_ikke_demolinja_i_den_ekte(self, ekte):
        """Del 1, steg 2: ville feilet hvis demolinja sto i den ekte versjonen."""
        den_ekte = tekst(steget(ekte.get("/").data.decode("utf-8"), 1)["html"])
        assert "Demo med oppdiktede selskaper." not in den_ekte

    def test_investorsiden_ulik_i_demoen_og_den_ekte(self):
        demoen = tekst(omvisning._innhold(19, STANDARD, True, None, 2026, 15))
        den_ekte = tekst(omvisning._innhold(19, STANDARD, False, None, 2026, 15))
        assert "I demoen åpnes en oppdiktet side i samme vindu." in demoen
        assert den_ekte.startswith("Signalet bygger")
        # Svaret på S9: lenken er en kopi fra siden, med ↗ i den ekte.
        for i_demoen in (True, False):
            assert 'data-klon=".investorboble a"' in str(omvisning._innhold(19, STANDARD, i_demoen, None, 2026, 15))
        assert "↗ betyr at selskapets egen side åpnes i et nytt vindu. Appen henter ingenting derfra." in den_ekte

    def test_ingen_tenkt_kjoep(self, sidene):
        """10b: ville feilet hvis omvisningen nevnte tenkt kjøp eller salg."""
        for side in sidene.values():
            for s in dataene(side)["steg"]:
                assert "tenkt" not in tekst(s["html"]).lower(), s["nr"]

    def test_knappene_i_steg_20_heter_som_i_appen(self, sidene):
        """10b: ville feilet hvis ordene ikke var knappene i appen."""
        html_ = steget(sidene["aksje"], 21)["html"]
        # Svaret på S9 (10.12 kl. 00:05): knappene er kopier fra siden.
        for velger in (".notatknapper button:not([name])", "form.legg-til button"):
            assert f'data-klon="{velger}"' in html_
        # Gjennomgangen av PR 1 (TH14, AKF17): hvert navn står som knapp i malene.
        aksje = (MALENE / "aksje.html").read_text(encoding="utf-8")
        notat = (MALENE / "_notat.html").read_text(encoding="utf-8")
        assert '<button type="submit">Lagre notatet</button>' in aksje
        assert f'<button type="submit" name="foelg" value="1">{omvisning.LAGRE_OG_FOELG}</button>' in aksje
        assert '<button type="submit">Legg til</button>' in notat
        assert "Slett</button>" in notat


# --- Tallene mot siden og konstantene -----------------------------------------


class TestTallene:
    def test_eksempelet_er_den_oeverste_aksjen(self, klient):
        """Del 1, steg 2: ville feilet hvis eksempelet ikke var den øverste
        aksjen i tabellen."""
        side = klient.get("/").data.decode("utf-8")
        foerste = re.search(r'id="rad-([^"]+)"', side.split('id="aksjene"', 1)[1]).group(1)
        assert dataene(side)["aksjen"] == f"/aksje/{foerste}"

    def test_tallene_i_steg_2_og_14_er_tallene_paa_aksjesiden(self, klient):
        """Ville feilet hvis tallene i eksempelet var andre enn aksjesiden viser."""
        oversikten = klient.get("/").data.decode("utf-8")
        aksjesiden = klient.get(dataene(oversikten)["aksjen"]).data.decode("utf-8")
        steg2 = tekst(steget(oversikten, 2)["html"])
        steg14 = tekst(steget(aksjesiden, 14)["html"])
        regnestykkene = [tekst(m) for m in re.findall(r'<p class="regnestykke">(.*?)</p>', aksjesiden)]
        trend, bevegelse, interesse = regnestykkene
        prosent = re.search(r"-?(\d+,\d+)\s%", trend).group(1)
        assert f"{prosent} %" in steg2 and f"{prosent} %" in steg14
        dagens, vanlig = re.findall(r"(\d+,\d+)\s%", bevegelse)[:2]
        assert f"{dagens} %" in steg2 and f"{vanlig} %" in steg2
        forhold = re.search(r"(\d+,\d+)", interesse).group(1)
        assert f"handlet {forhold} ganger" in steg14
        # Gjennomgangen av PR 1 (TH13): bevegelsen også i steg 14, og veien.
        assert f"{dagens} %, mens den vanligvis svinger {vanlig} %" in steg14
        vei = "under" if trend.strip().startswith("-") else "over"
        assert f"{prosent} % {vei} snittet" in steg2 and f"{prosent} % {vei} snittet" in steg14

    def test_tallene_kommer_fra_konstantene(self, monkeypatch):
        """Del 1, steg 2: ville feilet hvis 20, 18, 1, 15, 2 %, 1,5 eller 50
        var skrevet inn i teksten."""
        monkeypatch.setattr(omvisning, "TAK", 17)
        monkeypatch.setattr(omvisning, "KVOTE", 25)
        monkeypatch.setattr(omvisning, "GRENSE_STERK", 3.0)
        p = Parametre(ma_vindu=40, noytralsone=0.03, volumfaktor=1.8, terskel=2)
        steg1 = tekst(omvisning._innhold(1, p, False, None, 2026, 15))
        assert "Gratisversjonen gir 25 kall om dagen: 17 aksjer, 1 til hovedindeksen og 7 i reserve." in steg1
        assert "opptil 17 i alt" in tekst(omvisning._innhold(12, p, False, None, 2026, 14))
        # Story 8.38 (AK40): steg 12 sier taket, ikke hvor mange appen starter med.
        assert "Taket er 17." in tekst(omvisning._innhold(12, p, False, None, 2026, 14))
        assert "mørk søyle: 3 % eller mer" in tekst(omvisning._innhold(11, p, False, None, 2026, 15))
        # Story 8.42 (spørsmål 19, gruppens svar 10.12 kl. 20:05): Trend, Bevegelse og Interesse og «det vanlige».
        assert "Trend: snittet de siste 40 børsdagene" in tekst(omvisning._innhold(15, p, False, None, 2026, 15))
        v = _vurdering(3, NEGATIV, avvik=-0.046, endring=-0.055, avvik_std=0.019, forhold=2.97)
        e = omvisning.Eksempel("Brattfjell", "BRFE", datetime(2026, 10, 9).date(), v, _r(NEGATIV))
        steg14 = tekst(omvisning._innhold(14, p, False, e, 2026, 15))
        assert "Mer enn 3 % under gir -1." in steg14 and "Over 1,8 gir utslag." in steg14
        # Gjennomgangen 11.12 (L5, AKF7): «snittet de siste … børsdagene», som
        # svaret på spørsmål 33 i 8.42, ikke «snittet siste … dager».
        assert "snittet de siste 40 børsdagene" in steg14 and "snittet siste" not in steg14

    def test_flere_konstanter(self, monkeypatch):
        """Gjennomgangen av PR 1 (TH12, BL12): INDEKSKALL, KALL_PER_AKSJE,
        vinduet i steg 2 og terskelen i steg 4 er regnet, ikke skrevet inn."""
        monkeypatch.setattr(omvisning, "INDEKSKALL", 2)
        steg1 = tekst(omvisning._innhold(1, STANDARD, False, None, 2026, 15))
        assert "18 aksjer, 2 til hovedindeksen og 0 i reserve." in steg1
        monkeypatch.setattr(omvisning, "INDEKSKALL", 1)
        monkeypatch.setattr(omvisning, "KALL_PER_AKSJE", 0)
        assert "og 19 i reserve." in tekst(omvisning._innhold(1, STANDARD, False, None, 2026, 15))
        p = Parametre(ma_vindu=40, terskel=3)
        v = _vurdering(3, NEGATIV, avvik=-0.046, endring=-0.055, avvik_std=0.019, forhold=2.97)
        e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(NEGATIV))
        assert "de siste 40 børsdagene" in tekst(omvisning._innhold(2, p, False, e, 2026, 15))
        assert "med 3 av 3" in tekst(omvisning._innhold(4, p, False, None, 2026, 15))

    def test_kl_22_fra_tidsgrensen(self, monkeypatch):
        from datetime import time

        import boersdag

        monkeypatch.setattr(boersdag, "TIDSGRENSE", time(21, 30))
        # Story 8.38 (AK40): kortet «[Angre] – Før kl. 22».
        assert "Før kl. 21.30" in tekst(omvisning._innhold(12, STANDARD, False, None, 2026, 15))

    def test_ganger_med_ord(self):
        """Spørsmål 23 (stående regel 08.12 kl. 21:43)."""
        assert ganger(2.97) == "nesten 3 ganger"
        assert ganger(3.0) == "3 ganger"
        assert ganger(3.04) == "3 ganger"
        assert ganger(2.4) == "2,4 ganger"
        assert ganger(1.6) == "1,6 ganger"
        assert ganger(1.97) == "nesten 2 ganger"
        # Gjennomgangen av PR 1 (ECH9, AKF6): med grensen skilles 1,52 fra 1,5.
        assert ganger(1.52, 1.5) == "1,52 ganger"
        assert ganger(1.6, 1.5) == "1,6 ganger"

    def test_en_flat_dag_sto_stille(self):
        """Gjennomgangen av PR 1 (ECH9): ikke «steg 0,0 %»."""
        v = _vurdering(1, POSITIV, t=1, b=0, i=0, endring=0.0)
        e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(POSITIV))
        t = tekst(omvisning._innhold(14, STANDARD, True, e, 2026, 15))
        assert "Bevegelse: sto stille, mens den vanligvis svinger" in t and "steg 0" not in t


def _r(retning):
    from markedsoversikt import RETNINGSVISNING

    return RETNINGSVISNING[retning]


def _vurdering(styrke, retning, *, t=None, b=None, i=None, avvik=0.03, endring=0.03, avvik_std=0.01, forhold=1.8):
    fortegn = {POSITIV: 1, NEGATIV: -1}.get(retning, 1)
    verdier = [fortegn] * styrke + [0] * (3 - styrke)
    if retning == BLANDET:
        verdier = [1, -1, 0][: max(styrke, 2)] + [0] * (3 - max(styrke, 2))
        if styrke == 3:
            verdier = [1, -1, 1]
    t = verdier[0] if t is None else t
    b = verdier[1] if b is None else b
    i = verdier[2] if i is None else i
    return Vurdering(
        styrke=styrke,
        retning=retning,
        trend=t,
        bevegelse=b,
        interesse=i,
        slutt=100.0,
        justert_slutt=100.0,
        trend_avvik=avvik,
        dagens_endring=endring,
        standardavvik=avvik_std,
        volumforhold=forhold,
    )


class TestSetningene:
    """Spørsmål 2 (gruppens svar kl. 22:20): setningsformene for hvert utfall
    («Til gruppen før flettingen» i spesifikasjonen)."""

    def test_tre_av_tre_negativ_er_den_laaste_teksten(self):
        v = _vurdering(3, NEGATIV, avvik=-0.046, endring=-0.055, avvik_std=0.019, forhold=2.97)
        e = omvisning.Eksempel("Brattfjell Energi", "BRFE", datetime(2026, 10, 9).date(), v, _r(NEGATIV))
        t = tekst(omvisning._innhold(2, STANDARD, True, e, 2026, 15))
        # Story 8.38 (R2): dagen eksempelet er fra.
        assert "Et eksempel fra fredag 09.10: Brattfjell Energi fikk 3 av 3 ↓ Negativ ." in t
        assert "Trend: kursen er 4,6 % under snittet de siste 50 børsdagene." in t
        assert "Bevegelse: den falt 5,5 %, mens den vanligvis svinger rundt 1,9 %." in t
        assert "Interesse: det ble handlet nesten 3 ganger så mye som vanlig." in t
        assert "Alle tre slo ut, så signalstyrken er 3 av 3 . Alle ga -1, så retningen er ↓ Negativ ." in t
        assert "Derfor skiller den seg ut: når flere sjekker slår ut samme dag" in t
        assert "Signalet sier hva som skjedde, ikke hva du bør gjøre." in t

    @pytest.mark.parametrize(
        ("styrke", "retning", "forventet"),
        [
            (2, POSITIV, "To av tre slo ut, så signalstyrken er 2 av 3 . Begge ga +1, så retningen er ↑ Positiv ."),
            (1, NEGATIV, "Én slo ut, så signalstyrken er 1 av 3 . Den ga -1, så retningen er ↓ Negativ ."),
            (0, INGEN, "Ingen slo ut, så signalstyrken er 0 av 3 . Ingen pekte noen vei, så retningen er – Ingen ."),
            (
                3,
                BLANDET,
                "Alle tre slo ut, så signalstyrken er 3 av 3 . Noen ga +1 og noen -1, så retningen er ↔ Blandet .",
            ),
        ],
    )
    def test_styrken_og_retningen_tilpasses(self, styrke, retning, forventet):
        v = _vurdering(styrke, retning)
        e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(retning))
        t = tekst(omvisning._innhold(2, STANDARD, True, e, 2026, 15))
        assert forventet in t
        assert ("Derfor skiller den seg ut" in t) == (styrke >= STANDARD.terskel)

    def test_en_sjekk_med_0_slo_ikke_ut(self):
        v = _vurdering(1, POSITIV)
        e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(POSITIV))
        t = tekst(omvisning._innhold(2, STANDARD, True, e, 2026, 15))
        assert "Bevegelse: slo ikke ut." in t and "Interesse: slo ikke ut." in t

    def test_summen_i_steg_14(self):
        v = _vurdering(2, POSITIV, t=1, b=0, i=1)
        e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(POSITIV))
        t = tekst(omvisning._innhold(14, STANDARD, True, e, 2026, 15))
        assert "Sum: to av tre slo ut og ga +1: 2 av 3 ↑ Positiv ." in t
        assert "Kursen over tid og handelen var uvanlige på samme dag. Derfor skiller den seg ut." in t
        assert t.rstrip().endswith("Prikken med ring er dagen: havner den utenfor, slår sjekken ut.")
        # Gruppens svar 09.12 kl. 11:20: den siste setningen i steg 14.
        assert t.count("Signalet sier ikke om det er tid for å kjøpe eller selge: det må du vurdere selv.") == 1
        assert "Signalet sier ikke hva du bør gjøre" not in t
        assert raadene("Signalet sier ikke om det er tid for å kjøpe eller selge: det må du vurdere selv.") == []

    def test_steg_13_tilpasses(self):
        v = _vurdering(2, BLANDET)
        e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(BLANDET))
        t = tekst(omvisning._innhold(13, STANDARD, True, e, 2026, 15))
        # Story 8.42 (spørsmål 25, gruppens svar 11.12 kl. 11:20): ordlistas ord om Blandet.
        assert "signalstyrken: to av tre sjekkene slo ut" in t and "retningen: noen ga +1 og noen -1" in t

    def test_uten_vurdering_hoppes_eksempelstegene_over(self):
        """Spørsmål 2 og 16."""
        assert omvisning.hopp(None, True) == [2, 13, 14, 17]
        v = _vurdering(3, NEGATIV)
        e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(NEGATIV))
        assert omvisning.hopp(e, False) == [19, 20]
        assert omvisning.hopp(e, True) == []


# --- Rådordene ------------------------------------------------------------------


def _eksempel():
    v = _vurdering(3, NEGATIV, avvik=-0.046, endring=-0.055, avvik_std=0.019, forhold=2.97)
    return omvisning.Eksempel("Brattfjell Energi", "BRFE", datetime(2026, 10, 9).date(), v, _r(NEGATIV))


class TestRaadordene:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_ingen_tekst_i_omvisningen_gir_raad(self, request, versjon):
        """Gruppens svar kl. 22:20 (spørsmål 1): ville feilet hvis en tekst i
        omvisningen hadde et ord fra rådlista som ikke står i en setning som
        sier at noe ikke er et råd, utenom knappenavnet «Lagre og følg med»."""
        for k in (request.getfixturevalue(versjon),):
            oversikten = k.get("/").data.decode("utf-8")
            sider = [oversikten, k.get(dataene(oversikten)["aksjen"]).data.decode("utf-8")]
            sider += [
                k.get(a).data.decode("utf-8")
                for a in ("/boersometer", "/min-liste?vis=alle", "/folg", "/innstillinger")
            ]
            for side in sider:
                for s in dataene(side)["steg"]:
                    for del_ in (s["tittel"], s["html"]):
                        assert raadene(del_) == [], (s["nr"], raadene(del_))

    def test_eksempelteksten_i_steg_20_staar_som_gruppen_skrev(self):
        """10b: teksten står ordrett, og rådordtesten fra 9.12 godtar den.
        Story 8.38 (AK46, tillegg 2): «Ser på den igjen senere.», fordi
        «Skilte seg ikke ut» sto ved eksempelet med 3 av 3."""
        assert raadene(omvisning.EKSEMPELNOTATET) == []
        assert "Ser på den igjen senere." in tekst(omvisning._innhold(21, STANDARD, True, _eksempel(), 2026, 15))

    def test_de_gamle_ordene_stoppes(self):
        """Ville feilet hvis testen ikke stoppet ordene gruppen ba om nye ord for."""
        for gammel in (
            "Derfor er den verdt å se nærmere på.",
            "Derfor er den verdt å følge med på.",
            "Om det er tid for å kjøpe eller selge, sier ikke signalet.",
            "Følg med ett trykk",
            "Hold musa over grafen for tallene hver dag.",
        ):
            assert raadene(gammel), gammel


# --- Knappen, og «Vis meg rundt» borte ----------------------------------------

GAMLE = ("Vis meg rundt", "Spill av omvisningen", "Første gang her", "Spill av hele omvisningen")


class TestKnappen:
    def test_omvisning_i_stripa_med_hjelpen_paa(self, klient):
        side = klient.get("/").data.decode("utf-8")
        stripa = side.split('<nav class="rad sider"', 1)[1].split("</nav>", 1)[0]
        assert 'class="sideknapp omvisning-start" hidden' in stripa
        assert stripa.index("Innstillinger</a>") < stripa.index("Omvisning</button>")

    def test_borte_med_hjelpen_av(self, klient):
        klient.post("/innstillinger", data={"navn": "vis_hjelp", "til": "av"})
        side = klient.get("/").data.decode("utf-8")
        assert "omvisning-start" not in side and 'id="omvisning"' not in side

    @pytest.mark.parametrize("adresse", ["/", "/aksje/BRFE", "/boersometer", "/min-liste?vis=alle", "/innstillinger"])
    def test_vis_meg_rundt_er_borte_fra_sidene(self, klient, adresse):
        """Del 1, steg 2: ville feilet hvis «Vis meg rundt», «Spill av
        omvisningen» eller tilbudet sto på en side."""
        side = klient.get(adresse).data.decode("utf-8")
        for ord_ in GAMLE:
            assert ord_ not in side, (adresse, ord_)
        assert "vis-meg-rundt" not in side and "spill-av" not in side

    def test_vis_meg_rundt_er_borte_fra_koden_og_hjelpen(self):
        """Ville feilet hvis en mal, skriptet, omvisningen, hjelpen i docs eller
        README-en nevnte de gamle knappene som noe appen har."""
        filer = [*MALENE.glob("*.html"), SKRIPTET, ROT / "src" / "omvisning.py", ROT / "src" / "hjelpetekster.py"]
        filer += [ROT / "docs" / "hjelp.md", ROT / "README.md"]
        for fil in filer:
            innhold = fil.read_text(encoding="utf-8")
            for ord_ in GAMLE:
                assert ord_ not in innhold, (fil.name, ord_)
        assert not (MALENE / "_rundtur.html").exists()

    def test_innstillinger_nevner_omvisning(self, klient):
        side = klient.get("/innstillinger").data.decode("utf-8")
        # Story 8.38 (AK15): «Spørsmålstegnene og knappen «Omvisning». … Av skjuler dem.»
        assert "Spørsmålstegnene og knappen «Omvisning»." in side


# --- Navnet på boksen ------------------------------------------------------------


class TestNavnet:
    def test_slik_leser_du_signalet_overalt(self, klient):
        """Gruppens svar 08.12 kl. 16:55, steg 1: ville feilet hvis boksen,
        omvisningen eller hjelpen hadde et annet navn."""
        side = klient.get("/").data.decode("utf-8")
        assert '<h2 id="slik-leser">Slik leser du signalet</h2>' in side
        assert "«Slik leser du signalet»" in tekst(steget(side, 7)["html"])
        assert "«Slik leser du signalet»" in (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        for fil in [*MALENE.glob("*.html"), ROT / "docs" / "hjelp.md", ROT / "README.md"]:
            assert "Slik leser du tabellen" not in fil.read_text(encoding="utf-8"), fil.name

    def test_boksen_star_der_den_sto(self, klient):
        """Spørsmål 8 (svaret kl. 22:20): boksen blir stående der den står, i
        toppen ved siden av overskriften."""
        side = klient.get("/").data.decode("utf-8")
        toppen = side.split('<div class="topp-del">', 1)[1].split('<div class="periodehode"', 1)[0]
        assert 'id="dagen-kort"' in toppen and '<section class="slik-leser"' in toppen


# --- Sorteringen av Retning -----------------------------------------------------


class TestRetning:
    def test_rekkefoelgen(self):
        """Del 2, steg 8 (gruppen 07.12 kl. 10:20): ville feilet hvis Retning
        ble sortert alfabetisk."""
        assert RETNINGSGRUPPER == (POSITIV, BLANDET, NEGATIV, INGEN)

    def test_sorteringen_av_radene(self, klient):
        side = klient.get("/?sorter=retning&orden=stigende").data.decode("utf-8")
        tabellen = side.split('id="aksjene"', 1)[1].split("</table>", 1)[0]
        retningene = re.findall(r'<span class="retningspille (opp|blandet|ned|ingen)">', tabellen)
        rang = {"opp": 0, "blandet": 1, "ned": 2, "ingen": 3}
        assert retningene and [rang[r] for r in retningene] == sorted(rang[r] for r in retningene)
        assert "Sortert på retning, stigende (Positiv først), i én liste." in side
        motsatt = klient.get("/?sorter=retning&orden=synkende").data.decode("utf-8")
        assert "Sortert på retning, synkende (Ingen først), i én liste." in motsatt

    def test_ukjent_sist_i_begge_retninger(self):
        from test_markedsoversikt import _lagret, _rad

        rader = [
            _rad("Ukjent", 100.0, 1.0, None),
            _rad("Pos", 100.0, 1.0, _lagret(1, 0, 0)),
            _rad("Neg", 100.0, 1.0, _lagret(-1, 0, 0)),
        ]
        for orden in ("stigende", "synkende"):
            assert sorter(rader, Sortering("retning", orden))[-1].aksje.navn == "Ukjent"


# --- Ankrene ----------------------------------------------------------------------


def _deler(velger: str) -> list[str]:
    """Id-ene og klassene en velger krever, som tekst å slå opp i siden."""
    velger = velger.removeprefix("1:")
    ut = [f'id="{m}"' for m in re.findall(r"#([A-Za-z][\w-]*)", velger)]
    ut += [f'id="{m}"' for m in re.findall(r'\[id="([^"]+)"\]', velger)]
    ut += [f'aria:({m})"' for m in re.findall(r'aria-label\$="\(([^)]+)\)"', velger)]
    ut += [m for m in re.findall(r"\.([a-z][\w-]*)", velger)]
    return ut


def _finnes(html_: str, velger: str) -> bool:
    for del_ in _deler(velger):
        if del_.startswith("id="):
            ok = del_ in html_
        elif del_.startswith("aria:"):
            ok = del_.removeprefix("aria:") in html_
        else:
            ok = re.search(rf'class="[^"]*\b{re.escape(del_)}\b', html_) is not None
        if not ok:
            return False
    return True


class TestAnkrene:
    # Gjennomgangen av PR 1 (TH10): i demoen og i den ekte versjonen.
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_hvert_anker_finnes_paa_siden(self, request, versjon):
        """Ville feilet hvis et steg ringet noe siden ikke har, som lenken
        øverst på aksjesiden, kolonnen Endring eller toppen av oversikten."""
        klient = request.getfixturevalue(versjon)
        oversikten = klient.get("/").data.decode("utf-8")
        aksjen = dataene(oversikten)["aksjen"]
        sidene = {
            "/": oversikten,
            omvisning.ADRESSE_SORTERT: klient.get(omvisning.ADRESSE_SORTERT).data.decode("utf-8"),
            "aksje": klient.get(aksjen).data.decode("utf-8"),
            "investorside": klient.get(f"/investorside/{aksjen.removeprefix('/aksje/')}").data.decode("utf-8"),
        }
        if versjon == "ekte":
            del sidene["investorside"]
        hopp = dataene(oversikten)["hopp"]
        for side in [sidene[n] for n in ("/", "aksje", "investorside") if n in sidene]:
            for s in dataene(side)["steg"]:
                # Et steg eksempelet hopper over (steg 19 i den ekte uten
                # investorside), ringer ingenting.
                if not s["html"] or s["nr"] in hopp:
                    continue
                html_ = sidene[s["adresse"]] if s["adresse"] else side
                # Den store ringen tar med det av ankrene som finnes (steg 21:
                # kortet eller skjemaet); hver liten ring og kolonnen må finnes.
                if s["anker"]:
                    assert any(_finnes(html_, v) for v in s["anker"]), (s["nr"], s["anker"])
                for velger in [*s["ringer"], *([s["kolonne"]] if s["kolonne"] else [])]:
                    assert _finnes(html_, velger), (s["nr"], velger)


# --- Logikken i skriptet, med Node --------------------------------------------


@pytest.mark.skipif(NODE is None, reason="Node finnes ikke på maskinen")
class TestSkriptetMedNode:
    def _kjoer(self, uttrykk: str):
        kode = f"const o = require({json.dumps(str(SKRIPTET))}); console.log(JSON.stringify({uttrykk}));"
        svar = subprocess.run([NODE, "-e", kode], capture_output=True, text=True, timeout=60)
        assert svar.returncode == 0, svar.stderr
        return json.loads(svar.stdout)

    STEG = (
        '[{"nr":1,"side":"oversikt","adresse":"/","anker":[]},{"nr":2,"side":"oversikt","adresse":"/","anker":["a"]},'
        '{"nr":8,"side":"oversikt","adresse":"/?sorter=endring&orden=synkende","anker":[]},'
        '{"nr":13,"side":"aksje","adresse":"","anker":["b"]},{"nr":20,"side":"investorside","adresse":"","anker":[]}]'
    )

    def test_telleren_teller_stegene_som_vises(self):
        """Spørsmål 3: ville feilet hvis telleren talte et steg som hoppes over."""
        assert self._kjoer(f"o.teller({self.STEG}, 3, [2])") == "Steg 3 av 4"
        assert self._kjoer(f"o.teller({self.STEG}, 0, [])") == "Steg 1 av 5"

    def test_hopp_og_et_steg_uten_ankeret_hoppes_over(self):
        finnes = "(s) => !s.anker.includes('a')"
        assert self._kjoer(f"o.nesteSteg({self.STEG}, 1, 1, 'oversikt', '/', {finnes}, [])") == 2
        assert self._kjoer(f"o.nesteSteg({self.STEG}, 1, 1, 'oversikt', '/', () => true, [2])") == 2
        assert self._kjoer(f"o.nesteSteg({self.STEG}, 5, 1, 'oversikt', '/', () => true, [])") == -1

    def test_steg_8_er_en_annen_adresse(self):
        """Del 2, steg 8: ville feilet hvis sorteringen ikke var en egen
        adresse, så Neste setter den tilbake."""
        assert self._kjoer(f"o.her({self.STEG}[2], 'oversikt', '/')") is False
        assert self._kjoer(f"o.her({self.STEG}[1], 'oversikt', '/?sorter=endring&orden=synkende')") is False
        assert self._kjoer(f"o.adresse({self.STEG}[2], '/aksje/BRFE')") == "/?sorter=endring&orden=synkende"

    def test_aksjen_og_investorsiden(self):
        assert self._kjoer(f"o.adresse({self.STEG}[3], '/aksje/BRFE')") == "/aksje/BRFE"
        assert self._kjoer(f"o.adresse({self.STEG}[4], '/aksje/BRFE')") == "/investorside/BRFE"
        assert self._kjoer(f"o.adresse({self.STEG}[4], null)") is None

    def test_siste_steg_har_ferdig(self):
        assert self._kjoer(f"o.knappene({self.STEG}, 4, 'investorside', '/investorside/BRFE', () => true, [])") == {
            "tilbake": True,
            "ferdig": True,
        }

    def test_aapner_seg_selv_foerste_gang_paa_oversikten(self):
        assert self._kjoer("o.skalAapneSelv('oversikt', null, false)") is True
        assert self._kjoer("o.skalAapneSelv('oversikt', 'ja', false)") is False
        assert self._kjoer("o.skalAapneSelv('aksje', null, false)") is False

    def test_folg_med_valg_er_samme_side(self):
        """Gjennomgangen av PR 2 (ECH9): søket og filtrene skriver om adressen."""
        assert self._kjoer("o.sammeAdresse('/folg', '/folg?q=eq&sorter=navn')") is True
        # Svaret 09.12 kl. 11:12 på R5: «Følg» og «Bytt inn» går til en annen side.
        assert self._kjoer("o.sammeAdresse('/folg', '/folg?kode=EQNR')") is False
        assert self._kjoer("o.sammeAdresse('/folg', '/folg?bytt=HAVR')") is False
        assert self._kjoer("o.sammeAdresse('/folg', '/folg?q=eq&kode=EQNR')") is False
        assert self._kjoer("o.sammeAdresse('/', '/?sorter=endring&orden=synkende')") is False

    def test_stegnummeret_gaar_foran_indeksen(self):
        """Gjennomgangen av PR 2 (ECH11): med ett steg færre på siden finnes
        steget igjen ved nummeret."""
        lagret = "JSON.stringify({i: 5, retning: 1, adresse: '/innstillinger', nr: 30})"
        steg = "[{nr: 28}, {nr: 29}, {nr: 30}]"
        assert self._kjoer(f"o.fortsett({lagret}, '/innstillinger', 3, {steg})") == {"i": 2, "retning": 1}

    def test_esc(self):
        assert self._kjoer("o.skalLukke('Escape', false, false)") is True
        assert self._kjoer("o.skalLukke('Escape', true, false)") is False
        assert self._kjoer("o.skalLukke('Escape', true, true)") is True

    def test_rullingen(self):
        """Del 6: ville feilet hvis en liten ring kunne bli stående under boksen."""
        boks = '{"top":500,"bottom":752,"left":946,"right":1350}'
        # En liten ring under boksen: siden rulles.
        assert self._kjoer(f"o.rulling(null, [{{'top':600,'bottom':620,'left':1000,'right':1040}}], {boks}, 768)") > 0
        # En liten ring som synes og er fri: ingen rulling.
        assert self._kjoer(f"o.rulling(null, [{{'top':300,'bottom':320,'left':1000,'right':1040}}], {boks}, 768)") == 0
        # En stor ring rundt en hel tabell kan gå under boksen.
        stor = "{'top':100,'bottom':1400,'left':20,'right':1340}"
        # Den rulles et stykke ned (20 % av vinduet), ikke helt til toppen.
        assert self._kjoer(f"o.rulling({stor}, [], {boks}, 768)") == 100 - 8 - 154
        # Gjennomgangen av PR 1 (TH11): en stor ring som synes og er fri, gir 0.
        fri = "{'top':100,'bottom':300,'left':20,'right':900}"
        assert self._kjoer(f"o.rulling({fri}, [], {boks}, 768)") == 0
        # Dekker boksen ringen også et stykke ned, rulles det helt til toppen.
        lav = "{'top':900,'bottom':1300,'left':1000,'right':1340}"
        assert self._kjoer(f"o.rulling(null, [{lav}], {boks}, 768)") == 900 - 8 - 16

    def test_rullingen_holder_de_smaa_ringene_i_vinduet(self):
        """Story 8.44 (CI på #218): ville feilet med steg 18 ved 1366 × 768, der
        den nederste lille ringen («Desember samlet») sto under vinduet når siden
        ble rullet et stykke ned. Siden rulles lenger, men aldri forbi toppen."""
        boks = '{"top":500,"bottom":752,"left":946,"right":1350}'
        stor = "{'top':300,'bottom':920,'left':20,'right':900}"
        liten = "{'top':900,'bottom':920,'left':180,'right':300}"
        # Et stykke ned ville gitt 300 - 8 - 154 = 138, og ringen sto på 762–782.
        assert self._kjoer(f"o.rulling({stor}, [{liten}], {boks}, 768)") == 920 + 8 - 768
        # Får ringen ikke plass, rulles det til det ringede står øverst.
        hoey = "{'top':300,'bottom':1400,'left':20,'right':900}"
        nederst = "{'top':1380,'bottom':1400,'left':180,'right':300}"
        assert self._kjoer(f"o.rulling({hoey}, [{nederst}], {boks}, 768)") == 300 - 8 - 16


class TestGjennomgangenAvPR1:
    """Hullene i testene fra gjennomgangen av PR 1 (#205), de lave."""

    def test_raadordene_i_hvert_utfall(self):
        """TH15: ville feilet hvis en setningsform som demoens øverste aksje
        ikke har, fikk et ord fra rådlista (akseptkriterium 23)."""
        for styrke, retning in (
            (3, NEGATIV),
            (3, POSITIV),
            (3, BLANDET),
            (2, POSITIV),
            (2, BLANDET),
            (1, NEGATIV),
            (0, INGEN),
        ):
            v = _vurdering(styrke, retning)
            e = omvisning.Eksempel("X", "X", datetime(2026, 10, 9).date(), v, _r(retning))
            for nr in (2, 13, 14, 21):
                for er_demo in (True, False):
                    html_ = str(omvisning._innhold(nr, STANDARD, er_demo, e, 2026, 15))
                    assert raadene(html_) == [], (styrke, retning, nr, raadene(html_))
        assert raadene(str(omvisning._innhold(20, STANDARD, True, None, 2026, 15))) == []

    def test_ingen_nettkall_og_ingen_migrasjon(self):
        """TH17: ville feilet hvis omvisning.py importerte noe som kan hente
        fra nettet eller lese basen, eller fikk en migrasjon (akseptkriterium 24)."""
        import ast

        tre = ast.parse((ROT / "src" / "omvisning.py").read_text(encoding="utf-8"))
        importert = {n.module.split(".")[0] for n in ast.walk(tre) if isinstance(n, ast.ImportFrom)}
        importert |= {a.name.split(".")[0] for n in ast.walk(tre) if isinstance(n, ast.Import) for a in n.names}
        for forbudt in (
            "urllib",
            "http",
            "requests",
            "socket",
            "sqlite3",
            "lagring_sqlite",
            "migrering",
            "fetch_prices",
        ):
            assert forbudt not in importert, forbudt
        assert (
            not list((ROT / "src" / "migrasjoner").glob("*omvisning*"))
            if (ROT / "src" / "migrasjoner").exists()
            else True
        )
        skriptet = SKRIPTET.read_text(encoding="utf-8")
        # Story 8.44 (AK44): én nøkkel for demoen og én for den ekte versjonen.
        assert "ose-omvisning-demo" in skriptet and "ose-omvisning-ekte" in skriptet and "fetch(" not in skriptet

    def test_tittelen_i_steg_14(self):
        """TH18: «Hvorfor [navn] fikk [x av 3]»."""
        v = _vurdering(2, POSITIV)
        e = omvisning.Eksempel("Brattfjell Energi", "BRFE", datetime(2026, 10, 9).date(), v, _r(POSITIV))
        steg = next(s for s in omvisning.omvisningen(demo=True, eksempel=e) if s["nr"] == 14)
        assert steg["tittel"] == "Hvorfor Brattfjell Energi fikk 2 av 3"

    def test_den_ekte_uten_investorside_hopper_over_19(self, ekte):
        """TH18: ville feilet hvis den ekte versjonen gikk til steg 19 for en
        aksje uten lenke til investorsiden. Demoens symboler har ingen
        adresse i den ekte lista."""
        data = dataene(ekte.get("/").data.decode("utf-8"))
        assert 19 in data["hopp"] and 20 in data["hopp"]

    def test_eksempelet_er_fra_siste_boersdag(self, klient):
        """BL15: ville feilet hvis eksempelet var en aksje som henger en dag etter."""
        side = klient.get("/").data.decode("utf-8")
        steg2 = tekst(steget(side, 2)["html"])
        # Story 8.38 (R2): dagen eksempelet er fra, som er siste børsdag i demoen.
        assert steg2.startswith("Et eksempel fra fredag 09.10:")

    def test_strekene_i_steg_5_og_merket_i_steg_11(self):
        """AKF12 og ECH11: steg 5 ringer streken, og raden om streken og
        merket i steg 11 faller bort uten det de forklarer."""
        steg5 = next(s for s in omvisning.omvisningen(demo=True) if s["nr"] == 5)
        assert steg5["ringer"] == ["1:strek:#aksjene tr.utslag td.selskap"]
        html5 = str(omvisning._innhold(5, STANDARD, True, None, 2026, 15))
        assert 'data-krever="#aksjene tr.utslag"' in html5
        html11 = str(omvisning._innhold(11, STANDARD, True, None, 2026, 15))
        assert 'class="etikett omvisning-etikett"' in html11 and "data-krever=" in html11

    def test_lagre_og_foelg_med_bare_uten_stjerne(self):
        """AKF9: ville feilet hvis raden sto når aksjen alt har stjerne."""
        uten = str(omvisning._innhold(21, STANDARD, True, None, 2026, 15, False))
        med = str(omvisning._innhold(21, STANDARD, True, None, 2026, 15, True))
        # Svaret på S9: knappen er en kopi fra siden.
        velger = 'data-klon=".notatknapper button[name=&#34;foelg&#34;]"'
        assert velger in uten and velger not in med


class TestPR2:
    """Steg 22–29 (PR 2); fra 8.39 steg 23–30."""

    def test_full_liste_har_teksten_siden_viser(self, klient):
        """Del 5, steg 28: ville feilet hvis steget ikke hadde valg.FULL når
        lista i demoen er full (gjennom appen), eller hadde den når steget lages
        uten full liste. Gjennomgangen av PR 2 (BL14): demobasen er alltid
        full, så «ikke full» prøves på steget, ikke gjennom appen."""
        import valg

        # Svaret 09.12 kl. 11:12 på R6: med full liste står teksten bare ved
        # raden «Lista er full» i steg 29, ikke også i steg 28.
        # Story 8.38 (AK50, tillegg 2): «Lista er full – taket er 18. Fjern eller
        # bytt ut en først.» i stedet for valg.FULL.
        side = klient.get("/folg").data.decode("utf-8")
        full = "Lista er full taket er 18. Fjern eller bytt ut en først."
        assert valg.FULL not in tekst(steget(side, 28)["html"])
        assert full in tekst(steget(side, 29)["html"])
        assert "Lista er full" not in tekst(omvisning._innhold(29, STANDARD, True, None, 2026, 15, full=False))

    def test_den_ekte_har_sine_ord(self):
        steg27 = tekst(omvisning._innhold(28, STANDARD, False, None, 2026, 15))
        assert steg27.endswith("Du kan velge blant nesten alle aksjene på Oslo Børs.")
        steg28 = tekst(omvisning._innhold(29, STANDARD, False, None, 2026, 15))
        # Story 8.38 (AK50, spørsmål 34).
        assert "Alle aksjene i lista kan følges, også de som handles lite." in steg28
        # Gjennomgangen av 8.38 (AKF10): med pila.
        assert "Venter på henting → med fra neste henting" in steg28

    def test_32_mnok_fra_grensen(self):
        """Story 8.38 (AK49): 32 står i brikken, som er en kopi fra siden, så
        steget skriver ikke tallet selv."""
        assert "MNOK" not in tekst(omvisning._innhold(29, STANDARD, False, None, 2026, 15))
        assert 'data-klon=".omsetningsfilter label.valgbrikke:nth-of-type(2)"' in str(
            omvisning._innhold(28, STANDARD, False, None, 2026, 15)
        )

    def test_ikke_hver_loerdag(self):
        """Spørsmål 13 (gruppens svar kl. 22:20)."""
        assert "lørdag" not in tekst(omvisning._innhold(29, STANDARD, True, None, 2026, 15))

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_ankrene_paa_de_andre_sidene(self, request, versjon):
        """Ville feilet hvis et steg på børsometeret, i Min liste, på «Følg en
        aksje» eller i Innstillinger ringet noe siden ikke har. Gjennomgangen
        av PR 2 (TH10): i demoen og i den ekte versjonen, med symbolet til
        eksempelet, og hver side har steget sitt."""
        klient = request.getfixturevalue(versjon)
        symbol = dataene(klient.get("/").data.decode("utf-8"))["aksjen"].removeprefix("/aksje/")
        for adresse, nr in (("/boersometer", 23), ("/min-liste?vis=alle", 26), ("/folg", 28), ("/innstillinger", 30)):
            assert steget(klient.get(adresse).data.decode("utf-8"), nr)["html"], adresse
        for adresse in ("/boersometer", "/min-liste?vis=alle", "/folg", "/innstillinger"):
            side = klient.get(adresse).data.decode("utf-8")
            for s in dataene(side)["steg"]:
                if not s["html"]:
                    continue
                for velger in [*s["anker"], *s["ringer"]]:
                    for del_ in _deler(velger.replace("{symbol}", symbol)):
                        if del_.startswith("id="):
                            assert del_ in side, (s["nr"], velger, del_)
                        elif not del_.startswith("aria:"):
                            assert re.search(rf'class="[^"]*\b{re.escape(del_)}\b', side), (s["nr"], velger, del_)


class TestGjennomgangenAvPR2:
    """De lave fra gjennomgangen av PR 2 (#206)."""

    def test_konstantene_i_steg_23_24_og_27(self, monkeypatch):
        """TH8: ville feilet hvis 2 %, 1,5, 18 eller 20 var skrevet inn for hånd."""
        monkeypatch.setattr(omvisning, "GRENSE_STERK", 3.0)
        monkeypatch.setattr(omvisning, "TAK", 17)
        monkeypatch.setattr(omvisning, "KVOTE", 25)
        p = Parametre(volumfaktor=1.8)
        # Story 8.38 (AK47): «opp 3 % +» i de små rutene.
        assert "opp 3 % +" in tekst(omvisning._innhold(24, p, True, None, 2026, 15))
        assert "over 1,8 kan Interesse slå ut" in tekst(omvisning._innhold(25, p, True, None, 2026, 15))
        assert "Høyst 17 i alt, fordi gratisversjonen av kursdataene gir 25 kall om dagen." in tekst(
            omvisning._innhold(28, p, True, None, 2026, 15)
        )

    def test_merket_i_steg_24_og_kravet_er_samme_celle(self):
        """BL4, ECH8, AKF6."""
        html_ = str(omvisning._innhold(25, STANDARD, True, None, 2026, 15))
        velger = "table.boersometertabell tbody td.tall:nth-child(3):has(.volumord)"
        assert f'data-tekst-fra="{velger}"' in html_ and f'data-krever="{velger}"' in html_

    def test_mine_notater_bare_fra_1056_px(self):
        """BL5: raden om panelet står bare der panelet finnes."""
        html_ = str(omvisning._innhold(27, STANDARD, True, None, 2026, 15))
        assert '<li class="omvisning-rad bare-bred-rad">' in html_ and "åpner og lukker panelet" in html_

    def test_klonen_for_omsetning_er_ikke_alle(self):
        """AKF4."""
        assert ".omsetningsfilter label.valgbrikke:nth-of-type(2)" in str(
            omvisning._innhold(28, STANDARD, True, None, 2026, 15)
        )

    def test_en_feilside_er_ikke_en_side_i_omvisningen(self, klient, monkeypatch):
        """BL8: ville feilet hvis en feilside på /folg fikk sidenavnet."""
        import app as app_modul

        with app_modul.app.test_request_context("/folg"):
            from flask import g

            g.basefeil = True
            # Svaret 09.12 kl. 01:35 på G1: en side som ikke får lest basen,
            # har ingen omvisning i det hele tatt (gjennomgangen av rettingene,
            # AKF8 og TH6: bare det utfallet godtas).
            assert app_modul._omvisningen()["omvisning"] is None
