"""Story 8.37a: tenkt kjøp og salg tas bort - gruppens svar 05.12 kl. 15:54 og
07.12 kl. 10:49 (U145 i docs/ux-logg.md).

Spesifikasjonen er spec-8-37-ombyggingen-av-notatene.md, del A og H og
akseptkriteriene 20-23. Notatet, «Etterpå» og «Slett» står som før. Tabellen
tenkt_kjoep fra 0012 og radene i den står urørt, og ingen kode leser eller
skriver den. Storyen har ingen migrering.

Testbasene ligger i tmp_path (conftest.py, regel 22), og ingen test gjør
nettkall (AD-8). Kjøpene i testene er oppdiktede rader, satt rett inn i
testbasen, som om de var notert før storyen.
"""

import re
import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import pytest

import app as app_modul
import demo
from lagring_sqlite import demo_sti

ROT = Path(__file__).resolve().parents[1]
SRC = ROT / "src"
LAGET = datetime(2026, 10, 13, 12, 0, tzinfo=timezone.utc)
AKSJE = "BRFE"
ANNEN = "KVST"

# Ordene sidene hadde for tenkt kjøp og salg, og adressene til de to rutene.
BORTE = (
    "Noter et tenkt kjøp",
    "Noter et tenkt salg",
    "tenkt kjøp",
    "tenkte kjøp",
    "tenkt salg",
    "Kjøpsdag",
    "Salgsdag",
    "venter på sluttkursen",
    "/notat/kjoep",
    "/notat/salg",
)

INNSTILLINGER_TEKST = (
    "Dine egne notater på aksjesiden, samlet nederst i Min liste. Under hvert notat står hva aksjen og "
    "hovedindeksen gjorde etterpå, på kurs justert for utbytte. Appen sier aldri om noe var riktig. "
    "Av skjuler notatene, men sletter ingenting."
)


@pytest.fixture(scope="module")
def demomal(tmp_path_factory):
    """Demobasen slik demokommandoen lager den, med eksemplene."""
    sti = tmp_path_factory.mktemp("demomal") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture
def demobase(demomal):
    """Demobasen uten eksemplene. Triggeren i 0012 sletter kjøpene med notatene."""
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(demomal, sti)
    c = sqlite3.connect(sti)
    c.execute("DELETE FROM notat")
    c.commit()
    c.close()
    return sti


@pytest.fixture
def klient(demobase, monkeypatch):
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: LAGET)
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _rader(sti: Path, tabell: str = "notat") -> list:
    c = sqlite3.connect(sti)
    try:
        return c.execute(f"SELECT * FROM {tabell} ORDER BY rowid").fetchall()
    finally:
        c.close()


def _tekst(html: str) -> str:
    return re.sub(r"[ \t\r\n]+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def _notat(klient, sti: Path, symbol: str = AKSJE, dag: str = "2026-10-01", tekst: str = "mitt notat") -> int:
    assert klient.post(f"/aksje/{symbol}/notat", data={"dag": dag, "tekst": tekst}).status_code == 303
    return max(rad[0] for rad in _rader(sti))


def _gammelt_kjoep(sti: Path, notat_id: int, symbol: str = AKSJE, solgt: bool = False) -> None:
    """Et tenkt kjøp slik det sto i basen før storyen: åpent, eller med et salg."""
    c = sqlite3.connect(sti)
    c.execute(
        "INSERT INTO tenkt_kjoep (notat, symbol, kjoept, kjoep_etter, kjoep_trend, kjoep_bevegelse, kjoep_interesse)"
        " VALUES (?, ?, ?, '2026-10-02', 1, 0, 0)",
        (notat_id, symbol, LAGET.isoformat()),
    )
    if solgt:
        c.execute(
            "UPDATE tenkt_kjoep SET solgt = ?, salg_etter = '2026-10-06', salg_trend = 0, salg_bevegelse = -1,"
            " salg_interesse = 0 WHERE notat = ?",
            (LAGET.isoformat(), notat_id),
        )
    c.commit()
    c.close()


@pytest.fixture
def med_gamle_kjoep(klient, demobase):
    """To notater med hvert sitt gamle kjøp: ett åpent, og ett med et salg."""
    aapent = _notat(klient, demobase, AKSJE, tekst="med aapent")
    solgt = _notat(klient, demobase, ANNEN, dag="2026-10-01", tekst="det andre")
    _gammelt_kjoep(demobase, aapent, AKSJE)
    _gammelt_kjoep(demobase, solgt, ANNEN, solgt=True)
    return aapent, solgt


class TestSidene:
    @pytest.mark.parametrize(
        "adresse",
        [
            f"/aksje/{AKSJE}",
            f"/aksje/{ANNEN}",
            f"/aksje/{AKSJE}?dag=2026-10-01",
            "/min-liste",
            "/min-liste?vis=alle",
            "/",
        ],
    )
    def test_ingen_side_har_ordene(self, klient, demobase, med_gamle_kjoep, adresse):
        """Akseptkriterium 20: ville feilet hvis en knapp, en tekst eller en
        adresse for tenkt kjøp eller salg sto igjen på siden eller i panelet,
        også for et notat som har et gammelt kjøp i basen."""
        side = klient.get(adresse).data.decode("utf-8")
        assert "med aapent" in side, adresse
        for ordet in BORTE:
            assert ordet.lower() not in side.lower(), (adresse, ordet)

    def test_notatet_og_etterpaa_staar_som_foer(self, klient, demobase, med_gamle_kjoep):
        """Del A: ville feilet hvis notatet, «Etterpå» for aksjen og
        hovedindeksen, signalet de to dagene eller «Slett» forsvant med kjøpet."""
        side = klient.get(f"/aksje/{AKSJE}").data.decode("utf-8")
        start = side.index('<section class="notater"')
        tekst = _tekst(side[start : side.index("</section>", start)])
        assert "med aapent" in tekst and "Etterpå" in tekst
        assert re.search(r"Aksjen fra torsdag 01\.10 til fredag 09\.10: [+-]?[0-9]+,[0-9]{2}\s%", tekst)
        assert "Hovedindeksen" in tekst and "samme dager:" in tekst
        # Rettet 2026-12-08 (story 8.37b): signalet for notatdagen står ved notatet, og
        # signalet for siste dag etter «Signalet nå:».
        assert re.search(r"torsdag 01\.10 .*? [0-3] av 3 med aapent", tekst) and "Signalet nå:" in tekst
        assert "/notat/slett" in side

    def test_sletteknappen_heter_slett(self, klient, demobase, med_gamle_kjoep):
        """Del A: ville feilet hvis knappen ved et notat med et gammelt kjøp
        fortsatt het «Slett notatet og det tenkte kjøpet» eller «Slett notatet,
        kjøpet og salget», eller etiketten nevnte kjøpet."""
        for adresse in (f"/aksje/{AKSJE}", f"/aksje/{ANNEN}", "/min-liste?vis=alle"):
            side = klient.get(adresse).data.decode("utf-8")
            knappene = re.findall(
                r'<form class="slett-notat".*?<button type="submit" aria-label="([^"]*)">(.*?)</button>', side, re.S
            )
            assert knappene, adresse
            for etikett, navn in knappene:
                assert navn == "Slett", (adresse, navn)
                assert "kjøp" not in etikett and "salg" not in etikett, (adresse, etikett)

    def test_innledningene(self, klient, demobase, med_gamle_kjoep):
        """Del A: ville feilet hvis innledningen over notatene på aksjesiden
        eller i Min liste fortsatt nevnte tenkt kjøp eller salg.
        Rettet 2026-12-08 (story 8.37b): innledningene beskriver kortet."""
        aksjesiden = _tekst(klient.get(f"/aksje/{AKSJE}").data.decode("utf-8"))
        assert (
            "Notatene lagres på denne maskinen. Under notatet står hva aksjen og hovedindeksen gjorde etterpå. "
            "Ved hver linje står signalet den dagen du skrev, og nederst signalet nå, så du ser hva som har endret "
            "seg." in aksjesiden
        )
        min_liste = _tekst(klient.get("/min-liste").data.decode("utf-8"))
        assert (
            "Alle notatene dine, ett kort per aksje, med det du skrev sist, øverst. Nye notater skriver du på siden "
            "for aksjen, og her kan du legge til en linje og slette. Under notatet står hva aksjen og hovedindeksen "
            "gjorde etterpå. Ved hver linje står signalet den dagen du skrev" in min_liste
        )


class TestRutene:
    @pytest.mark.parametrize("rute", ["kjoep", "salg"])
    def test_rutene_er_borte(self, klient, demobase, rute):
        """Akseptkriterium 21: ville feilet hvis et tenkt kjøp eller salg
        fortsatt kunne noteres, og noe ble skrevet i tenkt_kjoep."""
        notat_id = _notat(klient, demobase, dag="2026-10-09")
        svar = klient.post(f"/aksje/{AKSJE}/notat/{rute}", data={"id": notat_id, "dag": "2026-10-09"})
        assert svar.status_code == 404
        assert _rader(demobase, "tenkt_kjoep") == []

    def test_rutene_staar_ikke_i_appen(self):
        """Akseptkriterium 21: ville feilet hvis appen hadde en rute for kjøp
        eller salg ved et notat."""
        reglene = [str(regel) for regel in app_modul.app.url_map.iter_rules()]
        assert not [r for r in reglene if r.endswith("/notat/kjoep") or r.endswith("/notat/salg")], reglene


class TestFjern:
    def test_fjern_spoer_ikke_om_et_gammelt_kjoep(self, klient, demobase, med_gamle_kjoep):
        """Akseptkriterium 22: ville feilet hvis en aksje med et gammelt, åpent
        kjøp i basen fortsatt ga spørsmålet om at kursene stopper."""
        foer = _rader(demobase, "oenske")
        svar = klient.post("/fjern", data={"symbol": AKSJE, "tilbake": "oversikten"})
        assert svar.status_code == 303
        assert len(_rader(demobase, "oenske")) == len(foer) + 1

    def test_bytt_ut_og_de_ferdige_listene_sier_ikke_noe_om_kjoepet(self, klient, demobase, med_gamle_kjoep):
        """Akseptkriterium 22: ville feilet hvis «Bytt ut» eller siden «Er du
        sikker?» for en ferdig liste fortsatt hadde avsnittet om et åpent kjøp."""
        assert "tenkt kjøp" not in klient.get(f"/folg?bytt={AKSJE}").data.decode("utf-8")
        lenker = re.findall(r'href="(/ferdig-liste\?[^"]+)"', klient.get("/min-liste").data.decode("utf-8"))
        assert lenker
        for lenke in lenker:
            assert "tenkt kjøp" not in klient.get(lenke.replace("&amp;", "&")).data.decode("utf-8"), lenke

    def test_malen_for_spoersmaalet_er_borte(self):
        """Akseptkriterium 22: ville feilet hvis malen for spørsmålet om et
        åpent kjøp sto igjen uten en rute som viser den."""
        assert not (SRC / "templates" / "bekreft_fjern.html").exists()


class TestSlett:
    def test_spoersmaalet_nevner_ikke_kjoepet(self, klient, demobase, med_gamle_kjoep):
        """Del A: ville feilet hvis «Slett notatet?» for et notat med et gammelt
        kjøp fortsatt sa at kjøpet eller salget slettes, eller knappen het noe
        annet enn «Slett»."""
        for symbol, notat_id in zip((AKSJE, ANNEN), med_gamle_kjoep):
            svar = klient.post(f"/aksje/{symbol}/notat/slett", data={"id": notat_id})
            assert svar.status_code == 200
            side = svar.data.decode("utf-8")
            tekst = _tekst(side)
            assert "fra 01.10 slettes, og det kan ikke angres." in tekst
            assert "kjøp" not in tekst and "salg" not in tekst, symbol
            assert ">Slett</button>" in side
        assert len(_rader(demobase)) == 2

    def test_et_notat_med_et_gammelt_kjoep_kan_slettes(self, klient, demobase, med_gamle_kjoep):
        """Del A: ville feilet hvis et notat med et gammelt kjøp ikke kunne
        slettes, eller slettingen tok et annet notat."""
        aapent, solgt = med_gamle_kjoep
        svar = klient.post(f"/aksje/{AKSJE}/notat/slett", data={"id": aapent, "bekreftet": "1"})
        assert svar.status_code == 303
        assert [rad[0] for rad in _rader(demobase)] == [solgt]
        # Gjennomgangen (TH2, spørsmål 26): til 8.37b slettet regelen
        # notat_slett_tenkt_kjoep fra 0012 raden for kjøpet med notatet.
        # Rettet 2026-12-08 (story 8.37b, akseptkriterium 30, gruppens svar
        # 07.12 kl. 22:29): 0017 fjerner regelen, så begge radene står.
        c = sqlite3.connect(demobase)
        try:
            assert c.execute("SELECT notat FROM tenkt_kjoep ORDER BY notat").fetchall() == [(aapent,), (solgt,)]
        finally:
            c.close()


class TestInnstillinger:
    def test_teksten_under_notater(self, klient, demobase):
        """Akseptkriterium 23: ville feilet hvis teksten under «Notater» i
        Innstillinger nevnte tenkt kjøp eller salg, eller mistet noe annet."""
        tekst = _tekst(klient.get("/innstillinger").data.decode("utf-8"))
        assert INNSTILLINGER_TEKST in tekst
        assert "tenkt" not in tekst and "sluttkursen" not in tekst


class TestBasenOgKoden:
    def test_ingen_kode_leser_eller_skriver_tabellen(self):
        """Svaret på spørsmål 3: ville feilet hvis en fil under src/, utenom
        migrasjonen 0012, nevnte tabellen eller et tenkt kjøp."""
        treff = []
        for fil in sorted(SRC.rglob("*")):
            if fil.suffix not in (".py", ".html", ".js", ".css") or "__pycache__" in fil.parts:
                continue
            tekst = fil.read_text(encoding="utf-8").lower()
            for ordet in ("tenkt_kjoep", "tenktkjoep", "tenkt kjøp", "tenkte kjøp", "tenkt salg"):
                if ordet in tekst:
                    treff.append((fil.relative_to(SRC).as_posix(), ordet))
        assert treff == []

    def test_ingen_migrering_roerer_tabellen(self):
        """Svaret på spørsmål 3 og 20: ville feilet hvis 8.37a hadde en
        migrering, eller en annen migrasjon enn 0012 rørte tabellen eller
        triggeren. Rettet 2026-12-08 (story 8.37b, akseptkriterium 30): 0017
        fjerner triggeren notat_slett_tenkt_kjoep, og rører ikke tabellen."""
        filene = sorted((SRC / "migrasjoner").glob("*.sql"))
        nevner = [f.name for f in filene if "tenkt_kjoep" in f.read_text(encoding="utf-8")]
        assert nevner == ["0012_notat.sql", "0017_notatlinje.sql"]
        ny = re.sub(r"--.*", "", (SRC / "migrasjoner" / "0017_notatlinje.sql").read_text(encoding="utf-8"))
        assert "DROP TRIGGER notat_slett_tenkt_kjoep;" in ny
        assert "tenkt_kjoep" not in ny.replace("DROP TRIGGER notat_slett_tenkt_kjoep;", "")
        tekst = (SRC / "migrasjoner" / "0012_notat.sql").read_text(encoding="utf-8")
        assert "CREATE TABLE tenkt_kjoep (" in tekst and "CREATE TRIGGER notat_slett_tenkt_kjoep" in tekst

    def test_radene_staar_uroert_naar_sidene_vises(self, klient, demobase, med_gamle_kjoep):
        """Svaret på spørsmål 3: ville feilet hvis en side endret eller slettet
        en rad i tenkt_kjoep."""
        foer = _rader(demobase, "tenkt_kjoep")
        assert len(foer) == 2
        for adresse in (f"/aksje/{AKSJE}", "/min-liste", "/", "/innstillinger", f"/folg?bytt={AKSJE}"):
            assert klient.get(adresse).status_code == 200, adresse
        # Gjennomgangen (TH3): bryteren «Notater» slås faktisk av, og sidene hentes uten notatene.
        assert klient.post("/innstillinger", data={"navn": "vis_notater", "til": "av"}).status_code == 303
        for adresse in (f"/aksje/{AKSJE}", "/min-liste"):
            svar = klient.get(adresse)
            assert svar.status_code == 200, adresse
            assert 'id="mine-notater"' not in svar.data.decode("utf-8"), adresse
        # Rettet 2026-12-08 (story 8.37b): aksjen har alt et kort, så teksten
        # blir en linje i det.
        assert klient.post(f"/aksje/{AKSJE}/notat", data={"dag": "2026-10-09", "tekst": "nytt"}).status_code == 303
        assert _rader(demobase, "tenkt_kjoep") == foer


class TestDemoen:
    def test_demoen_skriver_ingen_kjoep(self, demomal):
        """Første del av spørsmål 18: ville feilet hvis demoen skrev et tenkt
        kjøp, eller et eksempel nevnte kjøp eller salg."""
        assert _rader(demomal, "tenkt_kjoep") == []
        # Rettet 2026-12-08 (story 8.37b, spørsmål 18): de to eksemplene på
        # samme aksje er ett kort med en linje.
        tekstene = [rad[3] for rad in _rader(demomal)] + [rad[3] for rad in _rader(demomal, "notatlinje")]
        assert len(tekstene) == 4 and len(_rader(demomal)) == 3
        for tekst in tekstene:
            assert tekst.startswith("Eksempel:")
            assert not re.search(r"kjøp|salg|selg", tekst, re.I), tekst
