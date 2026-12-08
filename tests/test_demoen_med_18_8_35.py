"""Story 8.35: demoen starter med 18 aksjer, alle med kurser.

Spesifikasjonen er spec-8-35-demoen-med-18-aksjer.md, etter gruppens svar
07.12 kl. 01:12, 01:25, 01:35 og 08:45: de 15 og tre egne (Havrand Shipping,
Havlys Kraft og Breivik Kraft), ingen aksje uten kurs og ingen som venter fra
start, eksempeltekster skrevet for hånd merket som det, og demoindeksen
regnet av de 15.

Demobasen lages én gang for fila og kopieres til hver test under tmp_path
(regel 22). Ingen test gjør nettkall (AD-8), og ingen modell kjøres.
"""

import hashlib
import html
import json
import re
import shutil
import sqlite3
from datetime import datetime
from pathlib import Path

import pytest

import app as app_modul
import demo
import demo_ki
import hjelpetekster
import valg
from ki_dagen import kontroller_dagen
from ki_kontroll import kontroller
from lagring_sqlite import demo_sti

ROT = Path(__file__).resolve().parent.parent
HJELPEN = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")

DE_TRE = {"HAVR": "Havrand Shipping", "HVLK": "Havlys Kraft", "BRKR": "Breivik Kraft"}
# Aksjene med en eksempeltekst skrevet for hånd: Matfjord Merkevarer, som
# fikk kurser i 8.35, og de tre egne.
FOR_HAAND = ("MTFJ", *DE_TRE)
MODELLNAVNET = "skrevet for hånd"
MERKET = "Eksempeltekst skrevet for hånd i de faste setningsformene, ikke laget av KI."
# Gruppens svar 07.12 kl. 20:55 (spørsmål 2): setningen hjelpen og omvisningen har i demoen.
SETNINGEN_OM_DEMOEN = "I demoen er noen av tekstene skrevet for hånd, og merket slik."
LAGET_AV_KI_AKSJESIDEN = '<p class="merke-ki">Laget av KI.'
LAGET_AV_KI_OVERSIKTEN = '<span class="merke-ki">Laget av KI</span>'
HENTET = '<span class="statustekst">Hentet. Står i tabellen over.</span>'
FORKLARINGSLINJA = 'class="meta tallforklaring"'
# sha256 av seriene til de 14 av de 15 som hadde kurser før 8.35, og av de 13
# radene i src/demo_ki_tekster.json, regnet på koden før rettingen (bdb68971).
# Tallene er oppdiktet og lages av frøet (regel 16).
SERIENE_FOER = "0bfdfce44b88f89032037b211a32967e66a18d313d8bb73d3a149ab45a70caeb"
RADENE_FOER = "e2fd768fe8593f5e0545cfddd33d726a1b632ee28f7ef8160305867a25e22d1b"


@pytest.fixture(scope="module")
def mal(tmp_path_factory):
    """Demobasen, laget én gang med demokommandoens funksjon."""
    sti = tmp_path_factory.mktemp("demo-8-35") / "demo.db"
    demo.lag_demobase(sti, skriv=lambda _: None)
    return sti


@pytest.fixture
def base(mal):
    """En kopi av demobasen der webserveren leter (conftest flytter stien)."""
    sti = demo_sti()
    sti.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(mal, sti)
    return sti


@pytest.fixture
def klient(base, monkeypatch):
    monkeypatch.setenv(app_modul.I_DEMO, "1")
    monkeypatch.delenv(app_modul.I_DOCKER, raising=False)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 10, 13, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _side(klient, sti: str = "/") -> str:
    svar = klient.get(sti)
    assert svar.status_code == 200, sti
    return svar.data.decode("utf-8")


def _les(sti, setning: str, verdier: tuple = ()) -> list[tuple]:
    t = sqlite3.connect(sti)
    try:
        return t.execute(setning, verdier).fetchall()
    finally:
        t.close()


def _egne_radene(side: str) -> dict[str, str]:
    """Radene i tabellen «Dine egne aksjer», per symbol."""
    delen = side.split('id="dine-egne-aksjer"', 1)[1].split("</section>", 1)[0]
    radene = [rad.split("</tr>", 1)[0] for rad in delen.split('<tr class="egen-rad">')[1:]]
    return {re.search(r'href="/aksje/([A-Z0-9-]+)"', rad).group(1): rad for rad in radene}


def _synlig(side: str) -> str:
    """Teksten uten taggene, med ett mellomrom mellom ordene."""
    return " ".join(re.sub(r"<[^>]+>", " ", side).split())


def _lista() -> tuple:
    return getattr(demo, "DEMOLISTA", demo.DEMOUNIVERS)


class TestLista:
    def test_demoen_har_de_15_og_de_tre_egne(self, mal):
        """AK1. Ville feilet hvis demoen startet med 15, eller en av de tre
        var en annen enn Havrand Shipping, Havlys Kraft og Breivik Kraft."""
        i_lista = dict(_les(mal, "SELECT symbol, navn FROM aksje WHERE ut IS NULL"))
        de_15 = {a.symbol: a.navn for a in demo.DEMOUNIVERS}
        assert len(de_15) == 15 and not set(de_15) & set(DE_TRE)
        assert i_lista == {**de_15, **DE_TRE}
        assert len(i_lista) == valg.TAK == 18

    def test_alle_har_kurs_siste_demodag(self, mal):
        """AK1 og AK6. Ville feilet hvis en aksje sto uten kurs fra start, som
        Matfjord Merkevarer gjorde til 8.35."""
        med_kurs = {s for (s,) in _les(mal, "SELECT symbol FROM kurs WHERE dato = ?", (demo.SLUTTDATO.isoformat(),))}
        assert med_kurs == {s for (s,) in _les(mal, "SELECT symbol FROM aksje")}
        assert len(med_kurs) == 18

    def test_matfjord_har_kurser_alle_demodagene(self, mal):
        """AK6. Ville feilet hvis Matfjord Merkevarer bare fikk noen dager."""
        (antall,) = _les(mal, "SELECT count(*) FROM kurs WHERE symbol = 'MTFJ'")[0]
        assert antall == len(demo.handelsdager())

    def test_de_tre_er_egne_og_ingen_venter(self, mal):
        """AK2. Ville feilet hvis de tre sto i lista uten å være egne, eller
        demoen startet med et ønske som venter."""
        t = sqlite3.connect(mal)
        try:
            assert valg.egne_i_lista(t) == frozenset(DE_TRE)
        finally:
            t.close()
        assert _les(mal, "SELECT count(*) FROM oenske WHERE tatt_i_bruk IS NULL AND avvist IS NULL") == [(0,)]
        assert _les(mal, "SELECT count(*) FROM oenske WHERE handling = 'fjern'") == [(0,)]

    def test_bransjene_er_de_faste(self, mal):
        """AK1. Ville feilet hvis bransjen i demodataene var en annen enn den
        «Følg en aksje» viser for de samme selskapene (fast_bransje)."""
        import ferdige_lister

        radene = _les(mal, "SELECT symbol, sektor FROM aksje WHERE symbol IN ('HAVR', 'HVLK', 'BRKR')")
        assert len(radene) == 3
        for symbol, sektor in radene:
            assert sektor == ferdige_lister.fast_bransje(symbol), symbol

    def test_en_demobase_uten_de_tre_er_gammel(self, mal, monkeypatch):
        """AK14. Ville feilet hvis webserveren viste en demobase fra før 8.35,
        med 15 aksjer, i stedet for å be om at den lages på nytt."""
        t = sqlite3.connect(mal)
        try:
            assert demo.gammel_demobase(t) is False
            # Basen mangler en aksje demoen skal starte med.
            monkeypatch.setattr(
                demo, "EGNE_I_DEMOEN", (*demo.EGNE_I_DEMOEN, demo.Aksje("NYEN", "NYEN.OL", "Nyen", "Kraft"))
            )
            assert demo.gammel_demobase(t) is True
        finally:
            t.close()


class TestKurseneOgIndeksen:
    def test_seriene_til_de_andre_er_som_foer(self):
        """AK6. Vokter: ville feilet hvis de tre nye eller Matfjord endret
        kursene til de 14 som hadde kurser før (frøet per nummer i lista)."""
        dager = demo.handelsdager()
        h = hashlib.sha256()
        for nummer, aksje in enumerate(_lista()[:15]):
            if aksje.symbol == "MTFJ":
                continue
            for r in demo.serie(nummer, aksje, dager):
                h.update(f"{aksje.symbol};{r.dato};{r.slutt!r};{r.justert_slutt!r};{r.volum}\n".encode())
        assert h.hexdigest() == SERIENE_FOER

    def test_demoindeksen_regnes_av_de_15(self, mal):
        """AK6 (gruppens svar 07.12 kl. 08:45). Ville feilet hvis de tre egne
        var med i snittet bak demoindeksen."""
        dager = demo.handelsdager()
        serier = {a.symbol: demo.serie(n, a, dager) for n, a in enumerate(demo.DEMOLISTA)}
        de_15 = {a.symbol: serier[a.symbol] for a in demo.DEMOUNIVERS}
        assert all(serier[s] for s in DE_TRE)
        ventet = demo.indeksserie(de_15, dager)
        # Med de tre egne i snittet hadde indeksen vært en annen.
        assert demo.indeksserie(serier, dager) != ventet
        i_basen = _les(mal, "SELECT dato, slutt, volum FROM indeks ORDER BY dato")
        assert i_basen == [(r.dato.isoformat(), r.slutt, r.volum) for r in ventet]

    def test_to_kjoeringer_gir_samme_kurser(self, mal, tmp_path):
        """AK15 (FR-411). Ville feilet hvis kursene til de nye ikke kom fra
        frøet, så demoen var ulik fra gang til gang."""
        en_til = tmp_path / "en-til.db"
        demo.lag_demobase(en_til, skriv=lambda _: None)
        spoerring = "SELECT symbol, dato, slutt, justert_slutt, volum FROM kurs ORDER BY symbol, dato"
        assert _les(mal, spoerring) == _les(en_til, spoerring)
        assert len({rad[0] for rad in _les(mal, spoerring)}) == 18


class TestOversikten:
    def test_overskriften_sier_av_18_uten_forklaringslinja(self, klient):
        """AK3. Ville feilet hvis en aksje manglet kurs eller ventet fra
        start, så forklaringslinja fra 8.34 sto der før brukeren har gjort
        noe, eller nevnerne øverst var ulike."""
        side = _side(klient)
        assert re.search(r"\d+ av 18 aksjer skilte seg ut fredag", _synlig(side))
        assert re.search(r"· 18 aksjer\s*<", side)
        assert re.search(r"\d+ av 18 gikk bedre enn indeksen", _synlig(side))
        assert FORKLARINGSLINJA not in side and "Tabellen har" not in side
        assert "venter på henting</span>" not in side and "ingen kurser ennå</span>" not in side

    def test_dine_egne_aksjer_viser_hentet_fra_start(self, klient):
        """AK2 og AK10. Ville feilet hvis de tre sto som «Venter på henting»,
        ikke var merket «Egen», eller var «Utenfor målingen»."""
        side = _side(klient)
        assert "3 egne · appen følger 18 av 18" in side
        radene = _egne_radene(side)
        assert set(radene) == set(DE_TRE)
        for symbol, rad in radene.items():
            assert DE_TRE[symbol] in rad and '<span class="egenmerke">Egen</span>' in rad, symbol
            assert HENTET in rad and ">Fjern</button>" in rad, symbol
            assert "Utenfor målingen" not in rad and "Venter på henting" not in rad, symbol

    def test_forklaringslinja_kommer_naar_lista_endres(self, klient):
        """AK4. Ville feilet hvis demoen ikke viste forklaringslinja når
        brukeren selv endrer lista: en egen fjernes, og en annen følges."""
        svar = klient.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"]
        side = _side(klient)
        # Aksjen som fjernes, står i lista til en henting, og demoen henter ikke.
        assert FORKLARINGSLINJA not in side and "2 egne · appen følger 18 nå, 17 etter neste henting" in side
        kode = re.search(r'href="/folg\?kode=([A-Z0-9-]+)"', _side(klient, "/folg")).group(1)
        svar = klient.post("/folg", data={"kode": kode})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"]
        side = _side(klient)
        assert "Tabellen har 19 aksjer. 1 har ikke tall fredag: 1 venter på henting." in side
        assert "3 egne · appen følger 18 av 18" in side
        assert re.search(r"\d+ av 18 aksjer skilte seg ut fredag", _synlig(side))


class TestFullListe:
    @pytest.mark.parametrize("sti", ["/folg", "/", "/min-liste"])
    def test_sidene_sier_at_lista_er_full(self, klient, sti):
        """AK5. Ville feilet hvis demoen startet med en ledig plass, så
        «+ Følg en aksje» sto der og teksten om full liste aldri ble vist."""
        side = _side(klient, sti)
        assert valg.FULL in side
        assert 'href="/folg">+ Følg en aksje</a>' not in side

    def test_en_nittende_avvises(self, klient, base):
        """AK5. Ville feilet hvis en aksje til kunne følges uten at en er
        fjernet først."""
        svar = klient.post("/folg", data={"kode": "NRDE"})
        assert svar.status_code == 303 and "feil=" in svar.headers["Location"]
        assert _les(base, "SELECT count(*) FROM oenske WHERE tatt_i_bruk IS NULL") == [(0,)]

    # Gruppens svar 07.12 kl. 20:55 (steg 2) og kl. 21:00: «Følg en aksje»
    # viser søket, filteret, sorteringen og lista også når lista er full.

    def test_full_liste_viser_soeket_filteret_sorteringen_og_lista(self, klient):
        """Svaret kl. 20:55. Ville feilet hvis «Følg en aksje» bare viste
        teksten om full liste, så brukeren ikke kunne se hvilke aksjer som
        finnes, og omvisningens steg «Søk» pekte på et felt som ikke står der."""
        side = _side(klient, "/folg")
        for del_ in ('id="q"', 'id="filteret"', 'name="bransje"', 'name="omsetning"', 'name="sorter"'):
            assert del_ in side, del_
        antall = int(re.search(r'<span id="antall-alle">(\d+)</span>', side).group(1))
        assert antall > 0 and side.count('<tr class="foelgbar"') == antall
        # «Vis meg rundt» står på siden, fordi søkefeltet gjør det.
        assert "vis-meg-rundt" in side

    def test_full_liste_har_lista_er_full_i_stedet_for_foelg(self, klient):
        """Svaret kl. 20:55. Ville feilet hvis radene hadde «Følg» når lista
        er full, så et trykk bare ga en avvisning."""
        side = _side(klient, "/folg")
        assert 'href="/folg?kode=' not in side and ">Følg</a>" not in side
        assert side.count('<td class="valg"><span class="lista-full">Lista er full</span></td>') == side.count(
            '<tr class="foelgbar"'
        )

    def test_full_liste_har_den_godkjente_teksten_oeverst_med_lenke(self, klient):
        """Svaret kl. 21:00: én tekst overalt, valg.FULL, og ingen ny setning.
        Ville feilet hvis siden hadde en egen setning om full liste, hvis
        teksten sto under lista, eller hvis lenken til «Dine egne aksjer»
        manglet."""
        side = _side(klient, "/folg")
        toppen = side.split('id="folg-tittel"', 1)[1].split('id="filteret"', 1)[0]
        assert f'<p class="full">{valg.FULL}</p>' in toppen
        assert '<a href="/#dine-egne-aksjer">Dine egne aksjer</a>' in toppen
        assert _synlig(side).count(valg.FULL) == 1
        assert "Lista er full med" not in side

    def test_et_avvist_forsoek_viser_samme_tekst_en_gang(self, klient):
        """Svaret kl. 21:00: den samme teksten vises når et forsøk avvises.
        Ville feilet hvis avvisningen ga en annen tekst, eller den samme
        teksten to ganger på siden."""
        svar = klient.post("/folg", data={"kode": "NRDE"})
        assert svar.status_code == 303
        side = _side(klient, svar.headers["Location"])
        assert f'<p class="full" role="alert">{valg.FULL}</p>' in side
        assert _synlig(side).count(valg.FULL) == 1
        assert 'id="q"' in side and 'class="folgskjema"' not in side

    def test_en_adresse_med_en_aksje_viser_lista_naar_lista_er_full(self, klient):
        """Følger av svaret kl. 20:55. Ville feilet hvis /folg?kode=… viste
        skjemaet «Følg aksjen» når lista er full."""
        side = _side(klient, "/folg?kode=NRDE")
        assert f'<p class="full">{valg.FULL}</p>' in side
        assert 'class="folgskjema"' not in side and 'id="q"' in side

    def test_med_en_ledig_plass_staar_foelg_som_foer(self, klient):
        """Vokter: ville feilet hvis «Lista er full» sto ved radene også når
        en plass er ledig."""
        svar = klient.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"]
        side = _side(klient, "/folg")
        assert 'href="/folg?kode=' in side and "Lista er full" not in side
        assert valg.FULL not in side

    # Gjennomgangen 08.12 (TH1): et bytte tar ingen ny plass og går som før,
    # også når lista er full.

    def test_et_bytte_har_bytt_inn_ved_radene_ogsaa_med_full_liste(self, klient):
        """TH1. Ville feilet hvis radene i et bytte fra Min liste sto med
        «Lista er full» i stedet for «Bytt inn» når appen følger 18."""
        assert valg.FULL in _side(klient, "/folg")
        side = _side(klient, "/folg?bytt=HAVR")
        assert 'href="/folg?kode=NRDE&amp;bytt=HAVR"' in side
        assert ">Bytt inn</a>" in side
        assert "Lista er full" not in side and valg.FULL not in side

    def test_et_bytte_viser_bekreftelsen_ogsaa_med_full_liste(self, klient):
        """TH1. Ville feilet hvis /folg?kode=…&bytt=… viste lista i stedet
        for skjemaet som bekrefter byttet, når appen følger 18."""
        assert valg.FULL in _side(klient, "/folg")
        side = _side(klient, "/folg?kode=NRDE&bytt=HAVR")
        assert 'class="folgskjema"' in side
        assert valg.FULL not in side

    def test_teksten_om_full_liste_vises_ikke_som_feil_naar_lista_ikke_er_full(self, klient):
        """GT1 i gjennomgangen 08.12. Ville feilet hvis en adresse med
        ?feil= lik teksten om full liste viste «… som er taket» i rødt over
        et søk som virker, etter at en plass er blitt ledig."""
        from urllib.parse import quote

        svar = klient.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"]
        side = _side(klient, f"/folg?feil={quote(valg.FULL)}")
        assert valg.FULL not in side and 'class="feil"' not in side
        assert 'href="/folg?kode=' in side
        # En annen feil vises som før.
        assert '<p class="feil" role="alert">Noe annet</p>' in _side(klient, "/folg?feil=Noe+annet")

    def test_vis_meg_rundt_har_teksten_om_full_liste(self, klient):
        """TH2 i gjennomgangen 08.12. Ville feilet hvis «Vis meg rundt» på
        «Følg en aksje» ikke fikk full fra _hjelp() i app.py, så steget bare
        hadde den første setningen mens siden sier at lista er full."""
        side = _side(klient, "/folg")
        knappen = re.search(r'class="sideknapp vis-meg-rundt" data-steg="([^"]*)"', side).group(1)
        stegene = {s["tittel"]: s["tekst"] for s in json.loads(html.unescape(knappen))}
        assert stegene["Følg en aksje"] == hjelpetekster.FOLG_STEGET_FULL
        assert valg.FULL in stegene["Følg en aksje"]


class TestEksempeltekstene:
    def test_de_13_fra_foer_staar_uendret(self):
        """AK7. Vokter: ville feilet hvis en av de 13 tekstene fra Gemma, med
        grunnlaget og feltene om kjøringen, ble endret."""
        radene = json.loads(demo_ki.FIL.read_text(encoding="utf-8"))["radene"]
        avtrykk = hashlib.sha256(json.dumps(radene[:13], ensure_ascii=False, sort_keys=True).encode()).hexdigest()
        assert avtrykk == RADENE_FOER
        assert {r["modell"] for r in radene[:13]} == {"gemma4:e4b"}

    def test_fila_har_en_rad_for_hver_av_de_17_med_vurdering(self):
        """AK7. Ville feilet hvis Matfjord Merkevarer eller en av de tre egne
        sto uten eksempeltekst. Varde Systemer har ingen vurdering."""
        radene = demo_ki.les_radene(prompt=demo_ki.promptavtrykk())
        symbolene = [r.emne.symbol for r in radene]
        assert len(symbolene) == 17
        assert set(symbolene) == {a.symbol for a in _lista()} - {demo.NYLIG_NOTERT}
        demo_ki.sjekk_radene(radene, demo.SLUTTDATO, {a.symbol for a in _lista()})

    @pytest.mark.parametrize("symbol", FOR_HAAND)
    def test_de_nye_radene_er_skrevet_for_haand_og_bestaar_kontrollen(self, symbol):
        """AK8 (gruppens svar 07.12 kl. 01:25). Ville feilet hvis en tekst
        skrevet for hånd sto med modellens navn og feltene om kjøringen, eller
        ikke besto den strenge kontrollen fra 10.16."""
        rad = next(r for r in demo_ki.les_radene(prompt=demo_ki.promptavtrykk()) if r.emne.symbol == symbol)
        assert rad.modell == MODELLNAVNET and rad.tjeneste == "lokal"
        assert rad.modell_id is rad.seed is rad.temperatur is rad.maskinvare is rad.ollama_versjon is None
        assert rad.besto and rad.grunn is None
        svar = kontroller(rad.tekst, rad.grunnlag)
        assert svar.besto, svar.grunner

    def test_teksten_om_dagen_er_skrevet_for_haand_og_bestaar_kontrollen(self):
        """AK8. Ville feilet hvis teksten om dagen fortsatt var den for 15
        aksjer, eller sto med modellens navn."""
        rad = demo_ki.les_dagsraden(prompt=demo_ki.dagens_promptavtrykk())
        assert rad.modell == MODELLNAVNET and rad.tjeneste == "lokal"
        assert rad.modell_id is rad.seed is rad.temperatur is rad.maskinvare is rad.ollama_versjon is None
        assert rad.grunnlag["aksjer"] == rad.grunnlag["med_kurs"] == 18
        assert rad.besto and kontroller_dagen(rad.tekst, rad.grunnlag).besto

    def test_modellnavnet_staar_ett_sted(self):
        """AK8. Ville feilet hvis navnet i filene og navnet siden kjenner
        igjen, kom fra hverandre."""
        import kilogg

        assert kilogg.SKREVET_FOR_HAAND == MODELLNAVNET

    def test_ingen_modell_importeres(self):
        """AK15. Ville feilet hvis demokommandoen eller webserveren lastet en
        modell for å vise tekstene skrevet for hånd."""
        import subprocess
        import sys

        kode = (
            "import sys; import demo, app; "
            "print(sorted(m for m in ('ki_lokal', 'ki_modell', 'ki_tekst', 'ki_prompt', 'ki_eksempel', 'requests') "
            "if m in sys.modules))"
        )
        ut = subprocess.run(
            [sys.executable, "-c", kode], cwd=ROT / "src", capture_output=True, text=True, timeout=120, check=True
        )
        assert ut.stdout.strip() == "[]"


class TestMerketPaaSidene:
    @pytest.mark.parametrize("symbol", FOR_HAAND)
    def test_aksjesiden_merker_teksten_som_skrevet_for_haand(self, klient, symbol):
        """AK9 (gruppens svar 07.12 kl. 08:45). Ville feilet hvis en tekst
        skrevet for hånd sto som «Laget av KI», eller med en linje om
        modellen."""
        side = _side(klient, f"/aksje/{symbol}")
        delen = side.split('<div class="ki-del">', 1)[1].split("</div>", 1)[0]
        assert MERKET in delen and 'class="ki-tekst"' in delen
        assert "Laget av KI" not in delen and "Modell:" not in delen
        assert LAGET_AV_KI_AKSJESIDEN not in side and '<p class="modell">' not in side

    def test_en_tekst_fra_gemma_er_merket_som_foer(self, klient):
        """AK9. Vokter: ville feilet hvis merket for tekstene skrevet for
        hånd også kom på en tekst en modell har laget."""
        side = _side(klient, "/aksje/BRFE")
        assert LAGET_AV_KI_AKSJESIDEN in side and '<p class="modell">Modell: gemma4:e4b, lokal</p>' in side
        assert MERKET not in side

    def test_boersdagen_kort_fortalt_er_merket_som_skrevet_for_haand(self, klient):
        """AK9. Ville feilet hvis teksten om dagen falt bort fordi
        grunnlaget ikke stemte med de 18, eller sto som «Laget av KI»."""
        side = _side(klient)
        delen = side.split('id="boersdagen-kort-fortalt"', 1)[1].split("</section>", 1)[0]
        assert MERKET in delen and 'class="ki-tekst"' in delen
        assert "av 18 aksjer gjorde det bedre enn indeksen" in re.sub(r"<[^>]+>", "", delen)
        assert LAGET_AV_KI_OVERSIKTEN not in side and "Modell:" not in delen

    def test_visningen_sier_for_haand_bare_for_modellnavnet(self):
        """AK9. Ville feilet hvis merket hang på noe annet enn modellnavnet i
        raden, så en tekst fra en modell kunne få det."""
        from ki_visning import MERKE_FOR_HAAND, bygg_dagsvisning

        assert MERKE_FOR_HAAND == MERKET
        from kilogg import KIRad

        rad = demo_ki.les_dagsraden()
        visning = bygg_dagsvisning(rad, rad.grunnlag)
        assert visning.vist and visning.for_haand is True
        feltene = {felt: getattr(rad, felt) for felt in demo_ki.FELTENE} | {"modell": "gemma4:e4b"}
        fra_modell = KIRad(emne=rad.emne, grunnlag=json.loads(rad.grunnlag_som_json()), **feltene)
        visning = bygg_dagsvisning(fra_modell, rad.grunnlag)
        assert visning.vist and visning.for_haand is False


class TestInvestorsiden:
    @pytest.mark.parametrize("symbol", DE_TRE)
    def test_de_tre_egne_har_ingen_lenke_til_en_side_som_ikke_finnes(self, klient, symbol):
        """AK11. Ville feilet hvis boblen på aksjesiden lenket til en
        investorside som svarer 404."""
        side = _side(klient, f"/aksje/{symbol}")
        assert "/investorside/" not in side
        assert klient.get(f"/investorside/{symbol}").status_code == 404

    def test_de_15_har_boblen_som_foer(self, klient):
        """AK11. Vokter: ville feilet hvis boblen forsvant for de 15."""
        for aksje in demo.DEMOUNIVERS:
            if aksje.symbol == demo.NYLIG_NOTERT:
                continue
            assert f'href="/investorside/{aksje.symbol}"' in _side(klient, f"/aksje/{aksje.symbol}"), aksje.symbol
            assert klient.get(f"/investorside/{aksje.symbol}").status_code == 200


class TestOmvisningenOgTekstene:
    FOER = "Her velger du en aksje fra Oslo Børs som appen skal hente og vurdere."

    @pytest.mark.parametrize("demoen", [False, True])
    def test_steget_om_foelg_bruker_teksten_om_full_liste(self, demoen):
        """AK12 og gruppens svar 07.12 kl. 21:00: omvisningen bruker samme
        tekst som siden, valg.FULL, i begge versjonene. Ville feilet hvis
        steget hadde en egen variant av setningen («Demoen starter med 18
        aksjer …»), eller sa at lista er full når den ikke er det."""

        def steget(full: bool) -> str:
            return next(
                s["tekst"]
                for s in hjelpetekster.omvisningen(demo=demoen, full=full)
                if (s["side"], s["anker"]) == ("folg", "folg-tittel")
            )

        assert steget(False) == self.FOER
        assert steget(True) == f"{self.FOER} {valg.FULL}"
        assert not hasattr(hjelpetekster, "FOLG_STEGET_DEMO")

    def test_steget_paa_siden_foelger_lista(self, klient):
        """Svaret kl. 21:00. Ville feilet hvis siden ga omvisningen teksten om
        full liste etter at brukeren har fjernet en aksje, eller ikke ga den
        mens lista er full."""

        def steget() -> str:
            treff = re.search(r'<div id="omvisning" hidden data-side="[^"]*" data-steg="([^"]*)"></div>', _side(klient))
            stegene = json.loads(html.unescape(treff.group(1)))
            return next(s["tekst"] for s in stegene if (s["side"], s["anker"]) == ("folg", "folg-tittel"))

        assert steget() == f"{self.FOER} {valg.FULL}"
        svar = klient.post("/fjern", data={"symbol": "HAVR", "tilbake": "oversikten"})
        assert svar.status_code == 303 and "feil=" not in svar.headers["Location"]
        assert steget() == self.FOER

    def test_omvisningen_har_de_samme_stegene_som_foer(self):
        """AK12 (svaret kl. 01:35). Vokter: ville feilet hvis steg ble slått
        sammen, lagt til eller tatt ut her; det hører til den nye omvisningen."""
        for demoen in (False, True):
            stegene = [(s["side"], s["anker"]) for s in hjelpetekster.omvisningen(demo=demoen)]
            assert len(stegene) == 26, demoen
            assert stegene[-6:-4] == [("folg", "folg-tittel"), ("folg", "q")]

    # Gruppens svar 07.12 kl. 20:55 (steg 1, spørsmål 2): i demoen får hjelpen
    # og omvisningen én setning om tekstene som er skrevet for hånd.

    def test_omvisningen_sier_i_demoen_at_noen_tekster_er_skrevet_for_haand(self):
        """Svaret kl. 20:55. Ville feilet hvis steget «Børsdagen kort
        fortalt» i demoen bare sa «skrevet av en språkmodell», eller hvis
        setningen sto i den ekte versjonen eller i andre steg. Steget
        «Signalet forklart» har den ikke (gruppens svar 07.12 kl. 23:17 på
        spørsmål 12): med den får steget 59 ord, over grensen på 50."""
        de_to = {("oversikt", "boersdagen-kort-fortalt")}
        ekte = {(s["side"], s["anker"]): s["tekst"] for s in hjelpetekster.omvisningen(demo=False)}
        demoen = {(s["side"], s["anker"]): s["tekst"] for s in hjelpetekster.omvisningen(demo=True)}
        assert de_to <= set(ekte)
        assert not [steg for steg, tekst in ekte.items() if "skrevet for hånd" in tekst]
        assert {steg for steg, tekst in demoen.items() if SETNINGEN_OM_DEMOEN in tekst} == de_to
        for steg in de_to:
            assert "språkmodell" in ekte[steg], steg
            assert demoen[steg] == f"{ekte[steg]} {SETNINGEN_OM_DEMOEN}", steg
        # Svaret kl. 23:17: steget «Signalet forklart» er det samme i demoen.
        signalet_forklart = ("aksje", "ki-teksten")
        assert demoen[signalet_forklart] == ekte[signalet_forklart]
        assert "En dag med signalet regnet i ettertid har ingen KI-tekst." in demoen[signalet_forklart]

    @pytest.mark.parametrize(
        ("sti", "vindu"), [("/", "hjelp-boersdagen"), ("/aksje/BRFE", "hjelp-ki"), ("/aksje/MTFJ", "hjelp-ki")]
    )
    def test_hjelpen_sier_i_demoen_at_noen_tekster_er_skrevet_for_haand(self, klient, sti, vindu):
        """Svarene kl. 20:55 og 23:17 (spørsmål 12). Ville feilet hvis
        hjelpen bak «?» ved «Børsdagen kort fortalt» eller «Signalet forklart»
        i demoen bare sa «språkmodell», også der teksten er merket som
        skrevet for hånd."""
        side = _side(klient, sti)
        vinduet = side.split(f'<div id="{vindu}" class="hjelpevindu"', 1)[1].split('<p class="lukkes">', 1)[0]
        assert "språkmodell" in vinduet
        assert f"<p>{SETNINGEN_OM_DEMOEN}</p>" in vinduet
        # Bare i hjelpevinduet, ikke som tekst på siden eller i et annet vindu.
        assert side.count(f"<p>{SETNINGEN_OM_DEMOEN}</p>") == 1

    def test_den_ekte_versjonen_har_ikke_setningen_om_demoen(self, klient, tmp_path, monkeypatch):
        """Svaret kl. 20:55: bare i demoen. Ville feilet hvis den ekte
        versjonen sa «I demoen …» i hjelpen eller i omvisningen."""
        import lagring_sqlite
        from test_fetch_prices import OEYEBLIKK_22_09, kjoer_23

        assert SETNINGEN_OM_DEMOEN in _side(klient)
        raa, basen = tmp_path / "raa", tmp_path / "db" / "ose.db"
        kjoer_23(raa, basen, OEYEBLIKK_22_09)
        monkeypatch.setattr(lagring_sqlite, "BASE_STI", basen)
        monkeypatch.delenv(app_modul.I_DEMO, raising=False)
        ekte = app_modul.app.test_client()
        for sti in ("/", "/aksje/EQNR"):
            assert "I demoen er noen av tekstene" not in _side(ekte, sti), sti
        # Svaret kl. 23:17: unntaket fra ordgrensen gjelder bare demoen. Vinduet
        # ved «Signalet forklart» i den ekte versjonen holder 60 ord, telt som
        # i test_ki_teksten_forklarer.py.
        vinduet = _side(ekte, "/aksje/EQNR").split('<div id="hjelp-ki" class="hjelpevindu" popover>', 1)[1]
        vinduet = vinduet.split("</div>\n", 2)[1].split('<p class="lukkes">')[0]
        assert len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", vinduet))) <= 60, vinduet

    @pytest.mark.parametrize("sti", ["/", "/aksje/MTFJ", "/boersometer", "/min-liste"])
    def test_ingen_side_sier_med_vilje_uten_kurser(self, klient, sti):
        """AK13. Ville feilet hvis teksten om aksjen som med vilje er uten
        kurser, sto igjen etter at Matfjord Merkevarer fikk kurser."""
        assert "med vilje uten kurser" not in _side(klient, sti)
        assert not hasattr(hjelpetekster, "DEMO_UTEN_KURSER")

    def test_hjelpen_sier_hva_demoen_har(self):
        """AK1 (regel 19). Ville feilet hvis docs/hjelp.md fortsatt sa 15
        selskaper og en aksje uten kurser."""
        assert "18 oppdiktede selskaper" in HJELPEN and "15 oppdiktede selskaper" not in HJELPEN
        assert "med vilje uten kurser" not in HJELPEN and "har ingen kurser i demoen" not in HJELPEN
        for navn in DE_TRE.values():
            assert navn in HJELPEN, navn
        assert MERKET in HJELPEN

    def test_hjelpen_foelger_sidene_etter_svarene_kl_20_55_og_21_00(self):
        """Regel 19. Ville feilet hvis docs/hjelp.md ikke hadde setningen om
        tekstene skrevet for hånd, eller fortsatt sa at «Følg en aksje» bare
        viser tittelen når lista er full."""
        assert SETNINGEN_OM_DEMOEN in HJELPEN
        # Svaret kl. 23:17: også vinduet ved «Signalet forklart».
        assert "ved «Børsdagen kort fortalt» og ved «Signalet forklart»" in HJELPEN
        assert "«Lista er full»" in HJELPEN
