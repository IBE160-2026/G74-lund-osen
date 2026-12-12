"""Story 8.41: tilbake-lenken sier hvor man kom fra.

Etter gruppens svar 08.12 kl. 16:55 (steg 2) og kl. 17:44 på spørsmål 1–10 i
spec-8-41-tilbake-lenken.md: lenkene til aksjesiden fra Markedsoversikt,
Børsometer, Min liste og notatene sier hvor de kom fra (leddet fra i
adressen). Lenken øverst på aksjesiden heter «‹ Markedsoversikt»,
«‹ Børsometer» eller «‹ Min liste» og går tilbake dit med perioden og
sorteringen, og knappen for den siden har kanten i stripa. Det man velger på
aksjesiden, beholder hvor man kom fra, og «Følg en aksje» gjør det samme.

Testene følger lenkene siden har: adressen leses fra lenken, og siden den går
til, hentes. Demoen og den ekte versjonen bygges under tmp_path (regel 22),
og ingen test gjør nettkall (AD-8).
"""

import html as html_modul
import json
import re
import sqlite3
from pathlib import Path
from urllib.parse import parse_qs, parse_qsl, quote, urlsplit

import pytest

import app as app_modul
import lagring_sqlite
from test_ettertid_2_17 import demoen, ekte, stier  # noqa: F401  (fiksturene)
from test_hjelpefeltet import _kjoer
from test_hoppene_8_36 import I_NETTLESER, _finn, _merk_tre, _tre

ROT = Path(__file__).resolve().parent.parent
VERSJONENE = pytest.mark.parametrize("hvilken", ("demoen", "ekte"))
BREDDENE = pytest.mark.parametrize("bredde", (1280, 390))
AKSJEN = {"demoen": "KVST", "ekte": "EQNR"}
# En børsdag før den siste, som «Vis dagen» kan vise i hver versjon.
DAGEN = {"demoen": "2026-10-07", "ekte": "2026-09-18"}
NAVN = {"/": "Markedsoversikt", "/boersometer": "Børsometer", "/min-liste": "Min liste"}
# En adresse med valg for hver av de tre sidene man kan komme fra.
FRA_SIDENE = (
    "/?periode=1-uke&sorter=kurs&orden=stigende",
    "/boersometer?periode=1-uke",
    "/min-liste?vis=alle&periode=1-uke&sorter=kurs&orden=stigende",
)
FRA = pytest.mark.parametrize("fra", FRA_SIDENE)
PANELMALEN = "notatpanel-mal"


def _side(klient, adresse: str) -> str:
    svar = klient.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.get_data(as_text=True)


def _med_fra(adresse: str, fra: str) -> str:
    return adresse + ("&" if "?" in adresse else "?") + "fra=" + quote(fra, safe="")


def _fra_i(adresse: str) -> list[str]:
    """Verdiene av fra i en adresse fra siden."""
    return parse_qs(urlsplit(adresse).query).get("fra", [])


def _ventet(adresse: str) -> list[str]:
    """Det lenkene fra en side har i fra. Oversikten uten valg (/) er det
    samme som ingen fra, så lenkene derfra har ikke leddet og er som før."""
    return [] if adresse == "/" else [adresse]


def _i_panelet(el: dict) -> bool:
    return any(o["id"] == PANELMALEN for o in el["over"])


def _lenker(tre: list[dict], forstavelse: str, i_panelet: bool = False) -> list[dict]:
    return [
        e
        for e in _finn(tre, "a")
        if (e["attr"].get("href") or "").startswith(forstavelse) and _i_panelet(e) == i_panelet
    ]


def _toppen(side: str) -> tuple[str, str, list[str], list[str]]:
    """Lenken øverst (teksten for øyet og adressen), og knappene i stripa med
    kanten og med fyllet."""
    tre = _tre(side)
    lenkene = _finn(tre, "a", "tilbake")
    assert len(lenkene) == 1, len(lenkene)
    knappene = _finn(tre, "a", "sideknapp")
    kant = [k["tekst"].strip() for k in knappene if k["attr"].get("aria-current") == "true"]
    fylt = [k["tekst"].strip() for k in knappene if k["attr"].get("aria-current") == "page"]
    return " ".join(lenkene[0]["tekst"].split()), lenkene[0]["attr"]["href"], kant, fylt


def _er_fra(side: str, fra: str) -> None:
    """Aksjesiden sier at man kom fra fra: navnet, adressen og kanten."""
    navn = NAVN[urlsplit(fra).path]
    assert _toppen(side) == (f"‹ {navn}", fra, [navn], []), _toppen(side)


def _felter(skjema: dict, tre: list[dict]) -> dict[str, str]:
    """De skjulte feltene i et skjema."""
    return {
        e["attr"]["name"]: e["attr"].get("value", "")
        for e in _finn(tre, "input")
        if e["attr"].get("type") == "hidden" and any(o is skjema for o in e["over"])
    }


def _skriv_notat(klient, hvilken: str, symbol: str | None = None, dag: str | None = None) -> str:
    """Et notat for aksjen, så den har et kort, med dagen siden viser (dag,
    ellers siste børsdag). Gir symbolet. Gjennomgangen (TH5): har aksjen alt
    et kort, står ikke skjemaet, og da sjekkes det at kortet står der, så
    hjelperen aldri hopper stille over."""
    symbol = symbol or AKSJEN[hvilken]
    side = _side(klient, f"/aksje/{symbol}" + (f"?dag={dag}" if dag else ""))
    tre = _tre(side)
    skjemaene = [s for s in _finn(tre, "form", "nytt-notat") if not _i_panelet(s)]
    if skjemaene:
        data = {**_felter(skjemaene[0], tre), "tekst": "Et notat til testen"}
        assert klient.post(skjemaene[0]["attr"]["action"], data=data).status_code == 303
        side = _side(klient, f"/aksje/{symbol}" + (f"?dag={dag}" if dag else ""))
    assert f'id="notatkort-{symbol}"' in side, symbol
    return symbol


def _demoen_med_plass(klient):
    """Demoen starter med full liste. En egen aksje fjernes, så «Følg en
    aksje» har «Følg» i radene."""
    symbol = re.search(r'action="/fjern"><input type="hidden" name="symbol" value="([A-Z0-9.-]+)"', _side(klient, "/"))
    assert symbol, "demoen har ingen egen aksje å fjerne"
    assert klient.post("/fjern", data={"symbol": symbol.group(1), "tilbake": "oversikten"}).status_code == 303
    return klient


class TestVeieneInn:
    """AK1–AK4: lenkene til aksjesiden sier hvor de kom fra, og aksjesiden
    sier det samme øverst."""

    def _alle_sier_fra(self, klient, adresse: str) -> list[dict]:
        tre = _tre(_side(klient, adresse))
        lenkene = _lenker(tre, "/aksje/")
        assert lenkene, adresse
        for lenke in lenkene:
            assert _fra_i(lenke["attr"]["href"]) == _ventet(adresse), (adresse, lenke["attr"]["href"])
        # Den første og den siste lenken følges: aksjesiden sier siden øverst.
        for lenke in (lenkene[0], lenkene[-1]):
            _er_fra(_side(klient, lenke["attr"]["href"]), adresse)
        return lenkene

    @VERSJONENE
    @pytest.mark.parametrize(
        "valg", ("", "?vis=min", "?periode=1-uke&sorter=kurs&orden=stigende", "?periode=velg&dag=")
    )
    def test_fra_markedsoversikt(self, request, hvilken, valg):
        """AK1. Ville feilet hvis en lenke til en aksje på oversikten ikke
        sa hvor den kom fra, hvis filteret, perioden, dagen eller sorteringen
        falt ut, eller hvis aksjesiden ikke hadde «‹ Markedsoversikt» til
        samme adresse med kanten på «Markedsoversikt»."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        adresse = "/" + valg + (DAGEN[hvilken] if valg.endswith("dag=") else "")
        lenkene = self._alle_sier_fra(klient, adresse)
        # Søylene under hovedindeksen (L2) og tabellen (L1) er med, også med
        # valg, der fra ikke er tom (gjennomgangen, TH4).
        assert any("etikett" in lenke["klasser"] for lenke in lenkene)
        assert any(any(o["id"] == "aksjene" for o in lenke["over"]) for lenke in lenkene)
        if hvilken == "demoen":
            # «Dine egne aksjer» (L3): demoen har tre egne.
            assert any(any(o["id"] == "dine-egne-aksjer" for o in lenke["over"]) for lenke in lenkene)

    @VERSJONENE
    @pytest.mark.parametrize("valg", ("", "?periode=1-uke", "?periode=velg&dag="))
    def test_fra_boersometer(self, request, hvilken, valg):
        """AK2. Ville feilet hvis en rute eller en rad i tabellen på
        Børsometer ikke sa hvor den kom fra, med perioden eller dagen, hvis
        dagen ikke lenger fulgte med til aksjesiden, eller hvis aksjesiden
        sa «Markedsoversikt» etter Børsometer."""
        klient = request.getfixturevalue(hvilken)
        adresse = "/boersometer" + valg + (DAGEN[hvilken] if valg.endswith("dag=") else "")
        lenkene = self._alle_sier_fra(klient, adresse)
        assert any("rute" in lenke["klasser"] for lenke in lenkene)
        assert any(any(o["tag"] == "td" for o in lenke["over"]) for lenke in lenkene)
        for lenke in lenkene:
            dag = parse_qs(urlsplit(lenke["attr"]["href"]).query).get("dag", [])
            assert dag == ([DAGEN[hvilken]] if valg.endswith("dag=") else []), lenke["attr"]["href"]

    @VERSJONENE
    def test_den_gamle_adressen_med_bare_dagen_paa_boersometer(self, request, hvilken):
        """AK2. Ville feilet hvis /boersometer?dag=… , som eldre lenker har,
        ga en lenke uten dagen, så veien tilbake viste siste børsdag."""
        klient = request.getfixturevalue(hvilken)
        tre = _tre(_side(klient, f"/boersometer?dag={DAGEN[hvilken]}"))
        for lenke in _lenker(tre, "/aksje/"):
            assert _fra_i(lenke["attr"]["href"]) == [f"/boersometer?periode=velg&dag={DAGEN[hvilken]}"]

    @VERSJONENE
    def test_en_dag_boersometer_ikke_kan_vise(self, request, hvilken):
        """AK2 (gjennomgangen, TH8). Ville feilet hvis en dag Børsometer ikke
        kan vise, fulgte med i lenkene til aksjesiden: lenkene sier bare
        Børsometer, som siden viser."""
        klient = request.getfixturevalue(hvilken)
        lenkene = _lenker(_tre(_side(klient, "/boersometer?periode=velg&dag=2026-99-99")), "/aksje/")
        assert lenkene
        for lenke in lenkene:
            assert _fra_i(lenke["attr"]["href"]) == ["/boersometer"], lenke["attr"]["href"]

    @VERSJONENE
    @pytest.mark.parametrize(
        "valg",
        (
            "",
            "?vis=alle",
            "?vis=alle&periode=1-uke&sorter=kurs&orden=stigende",
            "?sorter=signal&orden=synkende",
            "?periode=velg&dag=",
        ),
    )
    def test_fra_min_liste(self, request, hvilken, valg):
        """AK3. Ville feilet hvis en lenke til en aksje i Min liste, i
        tabellen eller i kortene, ikke sa hvor den kom fra, med «Alle»,
        perioden, dagen (gjennomgangen, TH8) og sorteringen, eller hvis
        aksjesiden ikke hadde «‹ Min liste» med kanten på «Min liste»."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        lenkene = self._alle_sier_fra(klient, "/min-liste" + valg + (DAGEN[hvilken] if valg.endswith("dag=") else ""))
        assert any(any(o["id"] == "aksjene" for o in lenke["over"]) for lenke in lenkene)

    @VERSJONENE
    def test_notatkortet_i_min_liste(self, request, hvilken):
        """AK4. Ville feilet hvis navnet i et notatkort i Min liste ikke ga
        «‹ Min liste» på aksjesiden."""
        klient = request.getfixturevalue(hvilken)
        _skriv_notat(klient, hvilken)
        tre = _tre(_side(klient, "/min-liste"))
        i_kort = [e for e in _lenker(tre, "/aksje/") if any("notatkort" in o["klasser"] for o in e["over"])]
        assert i_kort
        for lenke in i_kort:
            assert _fra_i(lenke["attr"]["href"]) == ["/min-liste"]
        _er_fra(_side(klient, i_kort[0]["attr"]["href"]), "/min-liste")

    @VERSJONENE
    @FRA
    def test_notatkortet_i_panelet_gir_siden_panelet_staar_paa(self, request, hvilken, fra):
        """AK4. Ville feilet hvis navnet i et kort i panelet ikke sa siden
        panelet er åpent på, når den er oversikten, Børsometer eller Min
        liste, eller hvis et kort i panelet på aksjesiden ikke arvet det
        aksjesiden kom fra."""
        klient = request.getfixturevalue(hvilken)
        symbol = _skriv_notat(klient, hvilken)
        for adresse in (fra, _med_fra(f"/aksje/{symbol}", fra)):
            i_panelet = _lenker(_tre(_side(klient, adresse)), "/aksje/", i_panelet=True)
            assert i_panelet, adresse
            for lenke in i_panelet:
                assert _fra_i(lenke["attr"]["href"]) == [fra], (adresse, lenke["attr"]["href"])
            _er_fra(_side(klient, i_panelet[0]["attr"]["href"]), fra)

    @VERSJONENE
    def test_notatkortet_i_panelet_paa_de_andre_sidene(self, request, hvilken):
        """AK4 og AK5. Ville feilet hvis et kort i panelet på Innstillinger,
        «Følg en aksje» eller en aksjeside man åpnet direkte, sa at man kom
        fra en av de tre sidene: der gjelder «‹ Markedsoversikt»."""
        klient = request.getfixturevalue(hvilken)
        symbol = _skriv_notat(klient, hvilken)
        for adresse in ("/innstillinger", "/folg", f"/aksje/{symbol}"):
            i_panelet = _lenker(_tre(_side(klient, adresse)), "/aksje/", i_panelet=True)
            assert i_panelet, adresse
            for lenke in i_panelet:
                assert _fra_i(lenke["attr"]["href"]) == [], (adresse, lenke["attr"]["href"])
            assert _toppen(_side(klient, i_panelet[0]["attr"]["href"])) == (
                "‹ Markedsoversikt",
                "/",
                ["Markedsoversikt"],
                [],
            )


# Verdier av fra som appen ikke kjenner. Hver gir det samme som ingen fra.
UKJENTE = (
    "//evil.example/",
    "///evil.example",
    "https://evil.example/",
    "http:evil.example",
    "/\\evil.example",
    "\\\\evil.example",
    "/min-liste\n",
    "/min-liste\r\nSet-Cookie: x=1",
    "/min-liste\t",
    " /min-liste",
    "/min-liste#mine-notater",
    "/innstillinger",
    "/aksje/EQNR",
    "/folg",
    "/min-liste/../innstillinger",
    "/min-liste?vis=alle&tull=1",
    "/min-liste?vis=tull",
    "/?sorter=kurs",
    "/?orden=stigende&sorter=kurs",
    "/?periode=tull",
    "/?periode=velg&dag=2026-13-45x",
    "/boersometer?sorter=kurs&orden=stigende",
    "/boersometer?periode=tull",
    "/min-liste?" + "vis=alle&" * 40,
    "/" + "a" * 500,
    "%2F%2Fevil.example",
    "%252Fmin-liste",
    "/min-liste%00",
    "/%0d%0amin-liste",
    "javascript:alert(1)",
    "data:text/html,x",
    "min-liste",
    "",
)


class TestDirekteOgUkjent:
    """AK5 og AK9: uten fra, og med noe appen ikke kjenner."""

    @VERSJONENE
    def test_direkte_er_markedsoversikt_i_standardrekkefoelgen(self, request, hvilken):
        """AK5 (svaret 08.12 kl. 17:44, spørsmål 2). Ville feilet hvis en
        aksjeside man åpner direkte, ikke hadde «‹ Markedsoversikt» til /
        uten sortering, eller hvis en annen knapp enn «Markedsoversikt» hadde
        kanten."""
        klient = request.getfixturevalue(hvilken)
        assert _toppen(_side(klient, f"/aksje/{AKSJEN[hvilken]}")) == (
            "‹ Markedsoversikt",
            "/",
            ["Markedsoversikt"],
            [],
        )

    @VERSJONENE
    @pytest.mark.parametrize("verdi", UKJENTE)
    def test_en_ukjent_verdi_er_som_ingen(self, request, hvilken, verdi):
        """AK5 og AK9. Ville feilet hvis en annen vert, //, \\, et
        linjeskift, en ukjent sti, et ukjent ledd, en for lang verdi eller
        prosentkodet tull i fra ga en annen lenke enn «‹ Markedsoversikt» til
        /, en feilside, eller sto igjen i en lenke eller et skjema på siden.
        Gjennomgangen (ECH2, AK5): også i panelet, der skjemaene sender med
        adressen til siden (tilbake), så verdien står ingen steder."""
        klient = request.getfixturevalue(hvilken)
        side = _side(klient, _med_fra(f"/aksje/{AKSJEN[hvilken]}", verdi))
        assert _toppen(side) == ("‹ Markedsoversikt", "/", ["Markedsoversikt"], [])
        tre = _tre(side)
        for el in tre:
            for navn in ("href", "action", "value"):
                assert "fra=" not in (el["attr"].get(navn) or ""), el["attr"]
            assert el["attr"].get("name") != "fra", el["attr"]
        # Panelet er med i siden, så testen ikke hopper over det.
        assert any(_i_panelet(e) and e["attr"].get("name") == "tilbake" for e in _finn(tre, "input"))
        assert "evil.example" not in side

    @VERSJONENE
    def test_fra_to_ganger_er_som_ingen(self, request, hvilken):
        """AK5. Ville feilet hvis appen valgte en av to fra i adressen, eller
        hvis panelet sendte dem videre (gjennomgangen, ECH2)."""
        klient = request.getfixturevalue(hvilken)
        side = _side(klient, f"/aksje/{AKSJEN[hvilken]}?fra=%2Fmin-liste&fra=%2Fboersometer")
        assert _toppen(side) == ("‹ Markedsoversikt", "/", ["Markedsoversikt"], [])
        # Story 8.38: data-tekst-fra i omvisningen er ikke leddet fra. Svaret på
        # S13 (TH3): attributtene til omvisningen tas bort først, så sjekken ser
        # også «&amp;fra=» i en lenke, som før.
        uten = re.sub(r' data-[a-z-]+="[^"]*"', "", side)
        assert "fra=" not in uten

    @VERSJONENE
    def test_html_i_verdien_avvises_og_staar_ikke_i_siden(self, request, hvilken):
        """AK9. Ville feilet hvis en verdi med HTML-tegn sto i siden, også i
        panelet, som sender med adressen til siden. Verdien avvises før
        malen, så testen sier ikke noe om kodingen i malen: det gjør testen
        under (gjennomgangen, TH6)."""
        klient = request.getfixturevalue(hvilken)
        side = _side(klient, f"/aksje/{AKSJEN[hvilken]}?fra=" + quote('"><script>alert(1)</script>', safe=""))
        assert "<script>alert(1)" not in side and '"><script>' not in side

    @VERSJONENE
    @pytest.mark.parametrize("fra", (FRA_SIDENE[0], FRA_SIDENE[2]))
    def test_en_gyldig_verdi_med_og_tegn_er_kodet_i_siden(self, request, hvilken, fra):
        """AK9 (gjennomgangen, TH6). Ville feilet hvis en gyldig verdi med &
        sto ukodet i de skjulte feltene på aksjesiden og på «Slett notatet?»,
        for eksempel med |safe i malen, eller hvis «Avbryt» der hadde verdien
        uten prosentkoding."""
        klient = request.getfixturevalue(hvilken)
        symbol = _skriv_notat(klient, hvilken)
        side = _side(klient, _med_fra(f"/aksje/{symbol}", fra))
        kodet = html_modul.escape(fra, quote=True)
        assert "&" in fra and kodet != fra
        assert f'name="fra" value="{kodet}"' in side
        assert f'value="{fra}"' not in side
        tre = _tre(side)
        slett = next(s for s in _finn(tre, "form", "slett-notat") if not _i_panelet(s))
        spoer = klient.post(slett["attr"]["action"], data=_felter(slett, tre)).get_data(as_text=True)
        assert "Slett notatet?" in spoer
        assert f'name="fra" value="{kodet}"' in spoer and f'value="{fra}"' not in spoer
        avbryt = re.search(r'<a href="([^"]*)">Avbryt</a>', spoer)
        assert avbryt and "fra=" + quote(fra, safe="") in avbryt.group(1), spoer

    def test_siden_uten_kurser_har_samme_lenke(self, demoen):  # noqa: F811
        """AK5: siden for en
        aksje som venter på hentingen, har samme lenke øverst. Ville feilet
        hvis den sto igjen med «Markedsoversikt» uten å si hvor man kom fra."""
        klient = _demoen_med_plass(demoen)
        kode = re.search(r'href="/folg\?kode=([A-Z0-9.\-]+)', _side(klient, "/folg")).group(1)
        assert klient.post("/folg", data={"kode": kode}).status_code == 303
        side = _side(klient, _med_fra(f"/aksje/{kode}", "/min-liste?vis=alle"))
        assert "Venter på henting" in side
        _er_fra(side, "/min-liste?vis=alle")
        assert _toppen(_side(klient, f"/aksje/{kode}")) == ("‹ Markedsoversikt", "/", ["Markedsoversikt"], [])


class TestFunksjonen:
    """AK9: verdien leses mot en lukket liste og bygges på nytt."""

    @pytest.mark.parametrize("verdi", UKJENTE + (None,))
    def test_ukjente_verdier_gir_markedsoversikt(self, verdi):
        """Ville feilet hvis funksjonen som leser fra, ga noe annet enn
        Markedsoversikt og / for en verdi appen ikke selv bygger."""
        kom = app_modul.les_fra(verdi)
        assert (kom.kjent, kom.side, kom.navn, kom.adresse) == (False, "oversikt", "Markedsoversikt", "/")

    def test_hver_adresse_appen_bygger_gaar_rundt(self):
        """Ville feilet hvis en kombinasjon av side, «Alle», periode, dag og
        sortering ikke kom tilbake som den var, eller ga feil navn."""
        perioder = ["", "periode=1-uke", "periode=1-aar", "periode=velg&dag=2026-10-07"]
        sorteringer = ["", "sorter=kurs&orden=stigende", "sorter=retning&orden=synkende"]
        sett = 0
        for sti, visninger in (("/", ["", "vis=min"]), ("/min-liste", ["", "vis=alle"]), ("/boersometer", [""])):
            for vis in visninger:
                for periode in perioder:
                    for sortering in sorteringer if sti != "/boersometer" else [""]:
                        ledd = "&".join(d for d in (vis, periode, sortering) if d)
                        adresse = sti + ("?" + ledd if ledd else "")
                        kom = app_modul.les_fra(adresse)
                        assert (kom.kjent, kom.adresse, kom.navn) == (True, adresse, NAVN[sti]), adresse
                        sett += 1
        assert sett == 52

    def test_navnene_kommer_fra_den_lukkede_lista(self):
        """Ville feilet hvis lista over sider man kan komme fra, fikk en
        fjerde side uten at testene og spesifikasjonen fulgte med."""
        assert {sti: navn for sti, (_, navn) in app_modul.FRA_SIDENE.items()} == NAVN


class TestValgeneBeholderHvorManKomFra:
    """AK6: V1–V7 i spesifikasjonen, fra hver av de tre sidene."""

    def _aksjesiden(self, klient, hvilken, fra, ledd: str = "") -> tuple[str, list[dict]]:
        adresse = _med_fra(f"/aksje/{AKSJEN[hvilken]}" + (f"?{ledd}" if ledd else ""), fra)
        side = _side(klient, adresse)
        _er_fra(side, fra)
        return side, _tre(side)

    @VERSJONENE
    @FRA
    def test_periodevalget_og_vis_dagen(self, request, hvilken, fra):
        """V1. Ville feilet hvis en periodeknapp, pilene for forrige og neste
        børsdag eller skjemaet «Vis dagen» mistet hvor man kom fra, eller
        ankeret #kursgrafen."""
        klient = request.getfixturevalue(hvilken)
        _, tre = self._aksjesiden(klient, hvilken, fra)
        nav = next(e for e in _finn(tre, "nav", "periodevalg"))
        lenkene = [e for e in _finn(tre, "a") if any(o is nav for o in e["over"])]
        assert len(lenkene) >= 7
        for lenke in lenkene:
            assert _fra_i(lenke["attr"]["href"]) == [fra], lenke["attr"]["href"]
            assert urlsplit(lenke["attr"]["href"]).fragment == app_modul.GRAFANKER
            _er_fra(_side(klient, lenke["attr"]["href"]), fra)
        skjema = next(e for e in _finn(tre, "form") if any(o is nav for o in e["over"]))
        assert _felter(skjema, tre)["fra"] == fra
        # Skjemaet sendes som nettleseren gjør, med dagen.
        sporring = {**_felter(skjema, tre), "dag": DAGEN[hvilken]}
        svar = klient.get(skjema["attr"]["action"].split("#")[0], query_string=sporring)
        _er_fra(svar.get_data(as_text=True), fra)

    @VERSJONENE
    @FRA
    def test_tilbake_til_siste_boersdag_og_dagene_i_historikken(self, request, hvilken, fra):
        """V2 og V3. Ville feilet hvis «Tilbake til siste børsdag», eller en
        dag i «Signalet dag for dag», mistet hvor man kom fra."""
        klient = request.getfixturevalue(hvilken)
        _, tre = self._aksjesiden(klient, hvilken, fra, f"dag={DAGEN[hvilken]}")
        merket = next(e for e in _finn(tre, "p", "tidligere-dag"))
        siste = next(e for e in _finn(tre, "a") if any(o is merket for o in e["over"]))
        assert _fra_i(siste["attr"]["href"]) == [fra] and "dag=" not in siste["attr"]["href"]
        _er_fra(_side(klient, siste["attr"]["href"]), fra)
        dagene = _finn(tre, "a", "dato")
        assert dagene
        for lenke in dagene:
            assert _fra_i(lenke["attr"]["href"]) == [fra], lenke["attr"]["href"]
        _er_fra(_side(klient, dagene[0]["attr"]["href"]), fra)

    @VERSJONENE
    @FRA
    def test_maanedspilene_og_til_maaneden(self, request, hvilken, fra):
        """V4. Ville feilet hvis pilene for måned, eller «Til ‹måned›»,
        mistet hvor man kom fra eller ankeret #signalet-dag-for-dag."""
        klient = request.getfixturevalue(hvilken)
        _, tre = self._aksjesiden(klient, hvilken, fra)
        nav = next(e for e in _finn(tre, "nav", "maanedspiler"))
        pilene = [e for e in _finn(tre, "a", "pil") if any(o is nav for o in e["over"])]
        assert pilene
        for pil in pilene:
            assert _fra_i(pil["attr"]["href"]) == [fra], pil["attr"]["href"]
            assert urlsplit(pil["attr"]["href"]).fragment == "signalet-dag-for-dag"
        forrige = _side(klient, pilene[0]["attr"]["href"])
        _er_fra(forrige, fra)
        til = _finn(_tre(forrige), "a", "tilbake-maaned")
        assert len(til) == 1 and _fra_i(til[0]["attr"]["href"]) == [fra]
        _er_fra(_side(klient, til[0]["attr"]["href"]), fra)

    @VERSJONENE
    @FRA
    @pytest.mark.parametrize("med_dag", (False, True))
    def test_bryteren_vis_ki_tekst(self, request, hvilken, fra, med_dag):
        """V5. Ville feilet hvis bryteren «Vis KI-tekst» sendte tilbake til
        aksjesiden uten hvor man kom fra, uten dagen eller uten ankeret."""
        klient = request.getfixturevalue(hvilken)
        _, tre = self._aksjesiden(klient, hvilken, fra, f"dag={DAGEN[hvilken]}" if med_dag else "")
        skjema = next(e for e in _finn(tre, "form", "ki-bryter"))
        svar = klient.post("/ki", data=_felter(skjema, tre))
        assert svar.status_code == 303
        til = svar.headers["Location"]
        assert _fra_i(til) == [fra] and urlsplit(til).fragment == app_modul.KI_ANKER, til
        assert ("dag=" + DAGEN[hvilken] in til) == med_dag
        _er_fra(_side(klient, til.split("#")[0]), fra)

    @VERSJONENE
    @FRA
    def test_notatskjemaene_nederst(self, request, hvilken, fra):
        """V6. Ville feilet hvis «Lagre notatet», «Legg til», «Slett»,
        spørsmålet «Slett notatet?» eller «Avbryt» der sendte tilbake til
        aksjesiden uten hvor man kom fra, eller uten ankeret ved notatene."""
        klient = request.getfixturevalue(hvilken)
        symbol = AKSJEN[hvilken]
        _, tre = self._aksjesiden(klient, hvilken, fra)
        nytt = [s for s in _finn(tre, "form", "nytt-notat") if not _i_panelet(s)]
        # Gjennomgangen (TH5): «Lagre notatet» prøves i den ekte versjonen,
        # der aksjen ikke har et notat. I demoen har den alt et kort.
        assert bool(nytt) == (hvilken == "ekte"), hvilken
        if nytt:
            assert _felter(nytt[0], tre)["fra"] == fra
            svar = klient.post(nytt[0]["attr"]["action"], data={**_felter(nytt[0], tre), "tekst": "Første"})
            assert svar.status_code == 303 and _fra_i(svar.headers["Location"]) == [fra], svar.headers["Location"]
            # Det første notatet lander ved «Mine notater» eller ved kortet.
            assert urlsplit(svar.headers["Location"]).fragment in (app_modul.NOTATANKER, f"notatkort-{symbol}")
            side = _side(klient, svar.headers["Location"].split("#")[0])
            _er_fra(side, fra)
            tre = _tre(side)
        legg_til = next(s for s in _finn(tre, "form", "legg-til") if not _i_panelet(s))
        assert _felter(legg_til, tre)["fra"] == fra
        svar = klient.post(legg_til["attr"]["action"], data={**_felter(legg_til, tre), "tekst": "En linje til"})
        assert svar.status_code == 303 and _fra_i(svar.headers["Location"]) == [fra], svar.headers["Location"]
        assert urlsplit(svar.headers["Location"]).fragment == f"notatkort-{symbol}"
        side = _side(klient, svar.headers["Location"].split("#")[0])
        _er_fra(side, fra)
        tre = _tre(side)
        slett = next(s for s in _finn(tre, "form", "slett-notat") if not _i_panelet(s))
        assert _felter(slett, tre)["fra"] == fra
        svar = klient.post(slett["attr"]["action"], data=_felter(slett, tre))
        assert svar.status_code == 200
        spoer = svar.get_data(as_text=True)
        assert "Slett notatet?" in spoer
        spoertre = _tre(spoer)
        avbryt = next(e for e in _finn(spoertre, "a") if e["tekst"].strip() == "Avbryt")
        assert _fra_i(avbryt["attr"]["href"]) == [fra], avbryt["attr"]["href"]
        _er_fra(_side(klient, avbryt["attr"]["href"].split("#")[0]), fra)
        bekreft = next(s for s in _finn(spoertre, "form") if s["attr"].get("action", "").endswith("/notat/slett"))
        felter = _felter(bekreft, spoertre)
        assert felter["fra"] == fra and felter["bekreftet"] == "1"
        svar = klient.post(bekreft["attr"]["action"], data=felter)
        assert svar.status_code == 303 and _fra_i(svar.headers["Location"]) == [fra], svar.headers["Location"]
        assert urlsplit(svar.headers["Location"]).fragment == app_modul.NOTATANKER
        _er_fra(_side(klient, svar.headers["Location"].split("#")[0]), fra)

    @VERSJONENE
    @FRA
    def test_skjemaene_i_panelet(self, request, hvilken, fra):
        """V7. Vokter det som holdt før rettingen: skjemaene i panelet
        sender med hele adressen til siden. Ville feilet hvis svaret fra et
        skjema i panelet kom tilbake til aksjesiden uten hvor man kom fra."""
        klient = request.getfixturevalue(hvilken)
        symbol = _skriv_notat(klient, hvilken)
        adresse = _med_fra(f"/aksje/{symbol}", fra)
        tre = _tre(_side(klient, adresse))
        legg_til = next(s for s in _finn(tre, "form", "legg-til") if _i_panelet(s))
        felter = _felter(legg_til, tre)
        assert _fra_i(felter["tilbake"]) == [fra]
        svar = klient.post(legg_til["attr"]["action"], data={**felter, "tekst": "Fra panelet"})
        assert svar.status_code == 303 and _fra_i(svar.headers["Location"]) == [fra], svar.headers["Location"]
        assert urlsplit(svar.headers["Location"]).fragment.startswith(app_modul.NOTATPANEL)

    @VERSJONENE
    def test_et_skjema_kan_ikke_sende_til_en_annen_vert(self, request, hvilken):
        """AK9. Ville feilet hvis fra fra et skjema ble satt i adressen uten
        å være lest mot den lukkede lista: bryteren, notatskjemaet og «Følg
        en aksje» sender da aldri en adresse utenfra videre."""
        klient = request.getfixturevalue(hvilken)
        symbol = AKSJEN[hvilken]
        for ond in ("//evil.example/", "https://evil.example/", "/\\evil.example", "/min-liste\r\nX: y"):
            svar = klient.post("/ki", data={"til": "av", "tilbake": _med_fra(f"/aksje/{symbol}", ond)})
            assert svar.status_code == 303 and "evil" not in svar.headers["Location"]
            assert "fra=" not in svar.headers["Location"] and "\n" not in svar.headers["Location"]
            side = _side(klient, f"/aksje/{symbol}")
            tre = _tre(side)
            skjema = next(
                s for s in _finn(tre, "form") if not _i_panelet(s) and "/notat" in s["attr"].get("action", "")
            )
            data = {**_felter(skjema, tre), "tekst": "Et notat", "fra": ond}
            svar = klient.post(skjema["attr"]["action"], data=data)
            assert svar.status_code in (200, 303)
            if svar.status_code == 303:
                assert "evil" not in svar.headers["Location"] and "fra=" not in svar.headers["Location"]
                assert svar.headers["Location"].startswith(f"/aksje/{symbol}")
            else:
                # Gjennomgangen (TH8): spørsmålet «Slett notatet?» leses, og
                # verdien står ingen steder i det.
                spoer = svar.get_data(as_text=True)
                assert "Slett notatet?" in spoer
                assert "evil" not in spoer and 'name="fra"' not in spoer and "fra=" not in spoer
            svar = klient.post("/folg", data={"kode": "FINNESIKKE", "fra": ond})
            assert svar.status_code == 303 and svar.headers["Location"].startswith("/folg?")
            assert "evil" not in svar.headers["Location"] and "fra=" not in svar.headers["Location"]


class TestFolgEnAksje:
    """AK8: «Følg en aksje» sier hvor man kom fra."""

    def _tilbakelenkene(self, side: str) -> list[tuple[str, str]]:
        tre = _tre(side)
        del_ = next(e for e in _finn(tre, "section", "folg"))
        return [
            (" ".join(e["tekst"].split()), e["attr"]["href"])
            for e in _finn(tre, "a")
            if any(o is del_ for o in e["over"]) and e["tekst"].strip().startswith(("‹", "Tilbake", "Avbryt"))
        ]

    def _fylt(self, side: str) -> list[str]:
        return [
            k["tekst"].strip() for k in _finn(_tre(side), "a", "sideknapp") if k["attr"].get("aria-current") == "page"
        ]

    @VERSJONENE
    @pytest.mark.parametrize(
        "adresse", ("/", "/?periode=1-uke&sorter=kurs&orden=stigende", "/min-liste", "/min-liste?vis=alle")
    )
    def test_lenkene_til_foelg_sier_hvor_de_kom_fra(self, request, hvilken, adresse):
        """Ville feilet hvis «+ Følg en aksje» eller «Bytt ut» på oversikten
        eller i Min liste gikk til «Følg en aksje» uten å si hvor de kom fra,
        så siden sendte brukeren tilbake til Markedsoversikt fra Min liste."""
        klient = request.getfixturevalue(hvilken)
        _merk_tre(klient)
        lenkene = _lenker(_tre(_side(klient, adresse)), "/folg")
        if hvilken == "ekte" or adresse.startswith("/min-liste"):
            # Demoen starter med full liste, og har da bare «Bytt ut» i Min liste.
            assert lenkene, adresse
        for lenke in lenkene:
            assert _fra_i(lenke["attr"]["href"]) == _ventet(adresse), lenke["attr"]["href"]
        if adresse.startswith("/min-liste"):
            assert any("bytt=" in lenke["attr"]["href"] for lenke in lenkene)

    @pytest.mark.parametrize(
        "fra, navn, til, fylt",
        (
            ("/", "‹ Markedsoversikt", "/#dine-egne-aksjer", "Markedsoversikt"),
            (
                "/?vis=min&periode=1-uke",
                "‹ Markedsoversikt",
                "/?vis=min&periode=1-uke#dine-egne-aksjer",
                "Markedsoversikt",
            ),
            ("/min-liste", "‹ Min liste", "/min-liste#din-egen-liste", "Min liste"),
            (
                "/min-liste?vis=alle&sorter=kurs&orden=stigende",
                "‹ Min liste",
                "/min-liste?vis=alle&sorter=kurs&orden=stigende#din-egen-liste",
                "Min liste",
            ),
            (None, "‹ Markedsoversikt", "/#dine-egne-aksjer", "Markedsoversikt"),
            ("/boersometer", "‹ Markedsoversikt", "/#dine-egne-aksjer", "Markedsoversikt"),
            ("//evil.example/", "‹ Markedsoversikt", "/#dine-egne-aksjer", "Markedsoversikt"),
        ),
    )
    def test_lenken_nederst_heter_der_den_gaar(self, ekte, fra, navn, til, fylt):  # noqa: F811
        """Ville feilet hvis lenken nederst het «Tilbake», gikk til
        Markedsoversikt når man kom fra Min liste, mistet perioden eller
        sorteringen, eller hvis knappen som er fylt i stripa, ikke fulgte
        med (svaret 08.12 kl. 17:44, spørsmål 7). Børsometer og en adresse
        utenfra er ikke veier inn, og gir det samme som ingen fra."""
        side = _side(ekte, "/folg" if fra is None else _med_fra("/folg", fra))
        assert self._tilbakelenkene(side) == [(navn, til)]
        assert self._fylt(side) == [fylt]
        assert not any("evil" in (e["attr"].get("href") or "") for e in _tre(side))

    def test_et_bytte_uten_fra_er_min_liste_som_foer(self, ekte):  # noqa: F811
        """Spørsmål 7 e. Ville feilet hvis «Bytt ut» uten fra ikke lenger
        gikk tilbake til Min liste."""
        _merk_tre(ekte)
        bytt = next(
            lenke["attr"]["href"]
            for lenke in _lenker(_tre(_side(ekte, "/min-liste")), "/folg")
            if "bytt=" in lenke["attr"]["href"]
        )
        uten_fra = bytt.split("&fra=")[0].split("?fra=")[0]
        side = _side(ekte, uten_fra)
        assert self._tilbakelenkene(side) == [("‹ Min liste", "/min-liste#din-egen-liste")]
        assert self._fylt(side) == ["Min liste"]

    @pytest.mark.parametrize(
        "fra, til",
        (("/min-liste?vis=alle", "/min-liste?vis=alle#din-egen-liste"), ("/?vis=min", "/?vis=min#dine-egne-aksjer")),
    )
    def test_filteret_og_valget_beholder_hvor_man_kom_fra(self, demoen, fra, til):  # noqa: F811
        """Ville feilet hvis søket, «Alle», «Følg» i raden, «Avbryt», et
        avvist forsøk eller «Følg aksjen» mistet hvor man kom fra, så
        brukeren landet på oversikten etter å ha kommet fra Min liste
        (spørsmål 7 b)."""
        klient = _demoen_med_plass(demoen)
        side = _side(klient, _med_fra("/folg?bransje=Energi", fra))
        tre = _tre(side)
        skjema = next(e for e in _finn(tre, "form", "folgfilter"))
        assert _felter(skjema, tre)["fra"] == fra
        alle = next(e for e in _finn(tre, "a", "valgbrikke"))
        assert _fra_i(alle["attr"]["href"]) == [fra] and urlsplit(alle["attr"]["href"]).fragment == "filteret"
        radene = [e for e in _lenker(tre, "/folg?kode=")]
        assert radene
        for lenke in radene:
            assert _fra_i(lenke["attr"]["href"]) == [fra]
        valgt = _side(klient, radene[0]["attr"]["href"])
        valgt_tre = _tre(valgt)
        avbryt = [e for e in self._tilbakelenkene(valgt) if e[0] == "Avbryt"]
        assert avbryt == [("Avbryt", til)]
        folg = next(e for e in _finn(valgt_tre, "form", "folgskjema"))
        felter = _felter(folg, valgt_tre)
        assert felter["fra"] == fra
        # Et avvist forsøk: samme side, med hvor man kom fra.
        avvist = klient.post("/folg", data={**felter, "kode": "FINNESIKKE"})
        assert avvist.status_code == 303 and _fra_i(avvist.headers["Location"]) == [fra], avvist.headers["Location"]
        svar = klient.post("/folg", data=felter)
        assert svar.status_code == 303 and svar.headers["Location"] == til
        # Aksjen følges alt: lenken heter der den går.
        igjen = _side(klient, radene[0]["attr"]["href"])
        navn = "‹ Min liste" if fra.startswith("/min-liste") else "‹ Markedsoversikt"
        assert self._tilbakelenkene(igjen) == [(navn, til)]

    @VERSJONENE
    def test_ingen_lenke_heter_bare_tilbake(self, request, hvilken):
        """Ville feilet hvis en av lenkene på «Følg en aksje» fortsatt het
        «Tilbake» uten å si hvor den går."""
        klient = request.getfixturevalue(hvilken)
        for adresse in ("/folg", "/folg?fra=%2Fmin-liste"):
            for navn, _ in self._tilbakelenkene(_side(klient, adresse)):
                assert navn != "Tilbake"


class TestTekstenOgKanten:
    """AK7 og AK9: teksten for øyet og for skjermleseren, og kanten."""

    @VERSJONENE
    @FRA
    def test_vinkelen_er_skjult_for_skjermleseren(self, request, hvilken, fra):
        """AK9 (svaret 08.12 kl. 17:44, spørsmål 1). Ville feilet hvis
        lenken ikke begynte med klassen tilbake, som eldre tester og stilen
        bruker, hvis vinkelen manglet for øyet, eller hvis skjermleseren
        leste vinkelen i stedet for bare navnet på siden."""
        klient = request.getfixturevalue(hvilken)
        side = _side(klient, _med_fra(f"/aksje/{AKSJEN[hvilken]}", fra))
        navn = NAVN[urlsplit(fra).path]
        lenken = re.search(r'<a class="tilbake" href="([^"]*)">(.*?)</a>', side, re.DOTALL)
        assert lenken, "lenken begynner ikke med klassen tilbake"
        assert html_modul.unescape(lenken.group(1)) == fra
        assert re.fullmatch(rf'<span aria-hidden="true">‹ </span>{navn}', lenken.group(2).strip()), lenken.group(2)

    @VERSJONENE
    @FRA
    def test_noeyaktig_en_knapp_har_kanten(self, request, hvilken, fra):
        """AK7. Ville feilet hvis to knapper hadde kanten på aksjesiden,
        ingen hadde den, eller en knapp var fylt som om aksjesiden var siden
        selv."""
        klient = request.getfixturevalue(hvilken)
        _, _, kant, fylt = _toppen(_side(klient, _med_fra(f"/aksje/{AKSJEN[hvilken]}", fra)))
        assert kant == [NAVN[urlsplit(fra).path]] and fylt == []

    @VERSJONENE
    @FRA
    def test_knappene_i_stripa_gaar_alltid_til_siden_uten_valg(self, request, hvilken, fra):
        """Svaret 08.12 kl. 17:44, spørsmål 2. Ville feilet hvis en knapp i
        stripa tok med sorteringen, perioden eller fra, fra hver av de tre
        sidene og i begge versjonene (gjennomgangen, TH7)."""
        klient = request.getfixturevalue(hvilken)
        side = _side(klient, _med_fra(f"/aksje/{AKSJEN[hvilken]}", fra))
        knappene = {k["tekst"].strip(): k["attr"]["href"] for k in _finn(_tre(side), "a", "sideknapp")}
        assert knappene["Markedsoversikt"] == "/" and knappene["Børsometer"] == "/boersometer"
        assert knappene["Min liste"] == "/min-liste"


class TestInvestorsidenIDemoen:
    """Spørsmål 6 (svaret 08.12 kl. 17:44): det eneste som skilte demoen og
    den ekte versjonen."""

    @FRA
    def test_investorsiden_gir_tilbake_hvor_man_kom_fra(self, demoen, fra):  # noqa: F811
        """Ville feilet hvis boblen til investorsiden i demoen ikke sendte
        med hvor man kom fra, hvis «Tilbake til ‹navn›» ikke ga det tilbake,
        eller hvis investorsiden hadde kanten på en annen knapp enn
        aksjesiden."""
        tre = _tre(_side(demoen, _med_fra("/aksje/KVST", fra)))
        boblen = next(e for e in _lenker(tre, "/investorside/"))
        assert _fra_i(boblen["attr"]["href"]) == [fra]
        investorsiden = _side(demoen, boblen["attr"]["href"])
        navn, til, kant, fylt = _toppen(investorsiden)
        assert navn.startswith("Tilbake til ") and _fra_i(til) == [fra] and til.startswith("/aksje/KVST")
        assert kant == [NAVN[urlsplit(fra).path]] and fylt == []
        _er_fra(_side(demoen, til), fra)

    def test_uten_fra_er_investorsiden_som_foer(self, demoen):  # noqa: F811
        """Ville feilet hvis investorsiden uten fra fikk et ledd i lenken
        tilbake, eller mistet kanten på «Markedsoversikt»."""
        navn, til, kant, fylt = _toppen(_side(demoen, "/investorside/KVST"))
        assert til == "/aksje/KVST" and kant == ["Markedsoversikt"] and fylt == []


class TestHeleVeien:
    """AK10 og AK11: inn fra hver av de tre sidene med en periode og en
    sortering, ett valg på aksjesiden, og tilbake med lenken øverst."""

    def _veien(self, klient, hvilken: str, fra: str) -> tuple[str, str]:
        """Aksjesiden etter ett valg, og siden lenken øverst går til."""
        _merk_tre(klient)
        inn = _lenker(_tre(_side(klient, fra)), "/aksje/")[0]["attr"]["href"]
        tre = _tre(_side(klient, inn))
        nav = next(e for e in _finn(tre, "nav", "periodevalg"))
        valget = next(
            e["attr"]["href"]
            for e in _finn(tre, "a")
            if any(o is nav for o in e["over"]) and "periode=1-mnd" in e["attr"]["href"]
        )
        aksjesiden = _side(klient, valget)
        _, til, _, _ = _toppen(aksjesiden)
        assert til == fra
        return aksjesiden, _side(klient, til)

    @VERSJONENE
    @FRA
    def test_tilbake_med_perioden_og_sorteringen(self, request, hvilken, fra):
        """AK11. Ville feilet hvis siden man kom tilbake til, ikke var den
        man kom fra, med samme periodeknapp valgt og samme linje «Sortert på
        …», etter et valg på aksjesiden."""
        klient = request.getfixturevalue(hvilken)
        _, tilbake = self._veien(klient, hvilken, fra)
        tre = _tre(tilbake)
        navn = NAVN[urlsplit(fra).path]
        fylt = [k["tekst"].strip() for k in _finn(tre, "a", "sideknapp") if k["attr"].get("aria-current") == "page"]
        assert fylt == [navn]
        nav = next(e for e in _finn(tre, "nav", "periodevalg"))
        valgt = [
            e["tekst"].strip()
            for e in _finn(tre, "a")
            if any(o is nav for o in e["over"]) and e["attr"].get("aria-current") == "true"
        ]
        assert valgt == ["1 uke"], valgt
        sortert = _finn(tre, "p", "sortert")
        if "sorter=" in fra:
            assert len(sortert) == 1 and "Sortert på sluttkurs, stigende" in " ".join(sortert[0]["tekst"].split())
        if "vis=alle" in fra:
            alle = [k for k in _finn(tre, "a", "visknapp") if k["attr"].get("aria-current") == "true"]
            assert [k["tekst"].split()[0] for k in alle] == ["Alle"]

    @I_NETTLESER
    @BREDDENE
    @VERSJONENE
    @FRA
    def test_lenken_og_kanten_synes_i_nettleseren(self, request, tmp_path, hvilken, bredde, fra):
        """AK11. Ville feilet hvis lenken øverst på aksjesiden sto utenfor
        vinduet ved 1280 eller 390 px, ikke viste «‹ ‹navn›» for øyet, eller
        hvis knappen for siden man kom fra, ikke hadde kanten på 2 px mens de
        andre hadde den."""
        klient = request.getfixturevalue(hvilken)
        aksjesiden, _ = self._veien(klient, hvilken, fra)
        skript = r"""
const lenke = document.querySelector("main a.tilbake");
const b = lenke.getBoundingClientRect();
const knapper = {};
for (const k of document.querySelectorAll("header.stripe a.sideknapp")) {
  const s = getComputedStyle(k);
  knapper[k.textContent.trim()] = [s.borderTopWidth, s.borderTopColor, k.getAttribute("aria-current")];
}
ferdig({tekst: lenke.innerText.trim(), plass: [b.top, b.bottom, b.left, b.right],
        hoeyde: innerHeight, vidde: document.documentElement.clientWidth, knapper});
"""
        r = _kjoer(aksjesiden, tmp_path, bredde, skript)
        navn = NAVN[urlsplit(fra).path]
        assert r["tekst"] == f"‹ {navn}", r
        topp, bunn, venstre, hoeyre = r["plass"]
        assert topp >= 0 and bunn <= r["hoeyde"] and venstre >= 0 and hoeyre <= r["vidde"], r
        assert bunn - topp >= 12 and hoeyre - venstre >= 40, r
        med_kant = [k for k, (_, _, gjeldende) in r["knapper"].items() if gjeldende == "true"]
        assert med_kant == [navn], r
        assert r["knapper"][navn][0] == "2px", r
        farger = {k: v[1] for k, v in r["knapper"].items() if k in NAVN.values()}
        assert all(farge != farger[navn] for k, farge in farger.items() if k != navn), json.dumps(farger)


class TestDokumentene:
    """AK12: hjelpen og designreglene sier det sidene gjør."""

    def test_hjelpen_sier_hvor_kanten_staar(self):
        """Ville feilet hvis docs/hjelp.md fortsatt sa at aksjesiden hører
        til oversikten, eller ikke sa at knappen for siden man kom fra, har
        kanten, og at lenken øverst går tilbake dit."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "fordi aksjesiden hører til oversikten" not in hjelp
        assert "På aksjesiden har knappen for siden du kom fra, en oransje kant uten fyll" in hjelp
        assert "«‹ Børsometer»" in hjelp and "Åpner du en aksje direkte, er det Markedsoversikt." in hjelp

    def test_designreglene_har_linja_om_vinkelen(self):
        """Ville feilet hvis designreglene sa at pilene ikke brukes til noe
        annet, uten linja fra 08.12 om at tilbakelenken har vinkel som
        forrige børsdag og forrige måned."""
        regler = (ROT / "_bmad-output" / "planning-artifacts" / "designregler.md").read_text(encoding="utf-8")
        linjer = [
            linje for linje in regler.splitlines() if linje.strip().startswith("*Lagt til 2026-12-08 (story 8.41")
        ]
        assert len(linjer) == 1
        assert "vinkel" in linjer[0] and "forrige børsdag" in linjer[0] and "forrige måned" in linjer[0]
        epics = (ROT / "_bmad-output" / "planning-artifacts" / "epics.md").read_text(encoding="utf-8")
        under_80d = epics.split("Tilbakelenken på aksjesiden har tekst uten pil.", 1)[1].split("\n### ", 1)[0]
        assert "*Rettet 2026-12-08 (story 8.41" in under_80d


def _vinkellenker(side: str) -> list[tuple[str, str]]:
    """Lenkene med vinkelen, slik de står i HTML-en: adressen og navnet. Bare
    lenker der vinkelen står i en span med aria-hidden, telles."""
    return [
        (html_modul.unescape(href), navn)
        for href, navn in re.findall(r'<a href="([^"]*)"><span aria-hidden="true">‹ </span>([^<]+)</a>', side)
    ]


class TestGjennomgangen:
    """Funnene fra gjennomgangen med fire roller 08.12 (M2, M3, L1, L2, L4,
    L7, L8, L12 og L13 i spesifikasjonen)."""

    def test_et_bytte_med_fra_gaar_hele_veien(self, demoen):  # noqa: F811
        """M2 (TH1). Ville feilet hvis «Bytt ut» fra Min liste med «Alle» og
        en sortering mistet hvor man kom fra på veien: lenken til byttet,
        navnet og adressen nederst, knappen som er fylt, «Bytt inn» i raden,
        skjemaet, og adressen svaret går til. Mutasjonen «_folg_tilbake ser
        bort fra kom når bytt er satt» gir /min-liste#din-egen-liste."""
        fra = "/min-liste?vis=alle&sorter=kurs&orden=stigende"
        til = fra + "#din-egen-liste"
        side = _side(demoen, fra)
        bytt = next(e["attr"]["href"] for e in _lenker(_tre(side), "/folg") if "bytt=" in e["attr"]["href"])
        assert _fra_i(bytt) == [fra], bytt
        byttesiden = _side(demoen, bytt)
        assert _vinkellenker(byttesiden) == [(til, "Min liste")]
        assert TestFolgEnAksje()._fylt(byttesiden) == ["Min liste"]
        inn = [e for e in _lenker(_tre(byttesiden), "/folg?kode=") if "bytt=" in e["attr"]["href"]]
        assert inn, "ingen «Bytt inn» i radene"
        assert all(_fra_i(e["attr"]["href"]) == [fra] for e in inn)
        valgt = _side(demoen, inn[0]["attr"]["href"])
        tre = _tre(valgt)
        assert TestFolgEnAksje()._tilbakelenkene(valgt) == [("Avbryt", til)]
        assert TestFolgEnAksje()._fylt(valgt) == ["Min liste"]
        skjema = next(e for e in _finn(tre, "form", "folgskjema"))
        felter = _felter(skjema, tre)
        assert felter["fra"] == fra and felter["bytt"]
        svar = demoen.post("/folg", data=felter)
        assert svar.status_code == 303 and svar.headers["Location"] == til, svar.headers.get("Location")

    def test_velg_en_annen_beholder_hvor_man_kom_fra(self, demoen):  # noqa: F811
        """M3 (TH2). Ville feilet hvis «Velg en annen», som står ved en aksje
        utenfor målingen, gikk til /folg uten hvor man kom fra, så lenken
        nederst etterpå het «‹ Markedsoversikt» etter Min liste."""
        fra = "/min-liste?vis=alle"
        klient = _demoen_med_plass(demoen)
        tre = _tre(_side(klient, _med_fra("/folg", fra)))
        utenfor = [e for e in _finn(tre, "tr", "foelgbar") if e["attr"].get("data-omsetning") in ("mellom", "lav")]
        assert utenfor, "demoen har ingen aksje utenfor målingen å følge"
        kode = utenfor[0]["attr"]["data-kode"].upper()
        valgt = _side(klient, _med_fra(f"/folg?kode={kode}", fra))
        assert "er utenfor målingen" in valgt
        lenke = [e for e in _finn(_tre(valgt), "a", "knapp") if e["tekst"].strip() == "Velg en annen"]
        assert len(lenke) == 1
        assert _fra_i(lenke[0]["attr"]["href"]) == [fra], lenke[0]["attr"]["href"]
        tilbake = _side(klient, lenke[0]["attr"]["href"])
        assert _vinkellenker(tilbake) == [("/min-liste?vis=alle#din-egen-liste", "Min liste")]

    def test_et_bytte_med_fra_oversikten_uten_valg_er_som_ingen_fra(self, demoen):  # noqa: F811
        """L1 (BL2, ECH4). Ville feilet hvis /folg?bytt=…&fra=%2F viste
        «‹ Markedsoversikt» mens svaret etter «Bytt inn» gikk til Min liste:
        fra=/ er det samme som ingen fra (avvik 1), og et bytte uten fra er
        «‹ Min liste», som før (spørsmål 7 e)."""
        bytt = next(
            e["attr"]["href"]
            for e in _lenker(_tre(_side(demoen, "/min-liste")), "/folg")
            if "bytt=" in e["attr"]["href"]
        )
        gammel = parse_qs(urlsplit(bytt).query)["bytt"][0]
        side = _side(demoen, f"/folg?bytt={gammel}&fra=%2F")
        assert _vinkellenker(side) == [("/min-liste#din-egen-liste", "Min liste")]
        assert TestFolgEnAksje()._fylt(side) == ["Min liste"]
        kode = next(e for e in _lenker(_tre(side), "/folg?kode="))["attr"]["href"]
        valgt = _side(demoen, kode)
        assert TestFolgEnAksje()._tilbakelenkene(valgt) == [("Avbryt", "/min-liste#din-egen-liste")]
        tre = _tre(valgt)
        felter = _felter(next(e for e in _finn(tre, "form", "folgskjema")), tre)
        svar = demoen.post("/folg", data={**felter, "fra": "/"})
        assert svar.status_code == 303 and svar.headers["Location"] == "/min-liste#din-egen-liste"

    @pytest.mark.parametrize(
        "verdi",
        ("/?periode=velg&dag=2026-99-99", "/min-liste?periode=velg&dag=2026-02-30", "/?periode=velg&dag=0000-01-01"),
    )
    def test_en_dato_som_ikke_finnes_er_som_ingen_fra(self, verdi):
        """L2 (BL3, ECH3). Ville feilet hvis oversikten og Min liste godtok en
        dato som ikke finnes, når Børsometer ikke gjør det: de tre leses
        likt, og datoen gjør verdien ukjent."""
        assert app_modul.les_fra(verdi) == app_modul.INGEN_FRA
        assert app_modul.les_fra(verdi.replace(urlsplit(verdi).path, "/boersometer", 1)) == app_modul.INGEN_FRA

    @VERSJONENE
    def test_en_dato_som_ikke_finnes_gir_markedsoversikt_paa_aksjesiden(self, request, hvilken):
        """L2. Ville feilet hvis aksjesiden ga «‹ Markedsoversikt» til en
        adresse med en dato som ikke finnes, i stedet for til /."""
        klient = request.getfixturevalue(hvilken)
        side = _side(klient, _med_fra(f"/aksje/{AKSJEN[hvilken]}", "/?periode=velg&dag=2026-99-99"))
        assert _toppen(side) == ("‹ Markedsoversikt", "/", ["Markedsoversikt"], [])

    @VERSJONENE
    @pytest.mark.parametrize("ledd", ("", "dag="))
    def test_fra_er_kodet_likt_i_alle_lenkene(self, request, hvilken, ledd):
        """L4 (BL4, ECH6). Ville feilet hvis en lenke på aksjesiden kodet fra
        på en annen måte enn de andre, som periodevalget gjorde med Jinjas
        urlencode (/ sto ukodet). Alle bruker samme funksjon."""
        klient = request.getfixturevalue(hvilken)
        fra = FRA_SIDENE[2]
        ledd = f"?dag={DAGEN[hvilken]}" if ledd else ""
        side = _side(klient, _med_fra(f"/aksje/{AKSJEN[hvilken]}{ledd}", fra))
        kodet = "fra=" + quote(fra, safe="")
        hrefs = [e["attr"]["href"] for e in _finn(_tre(side), "a") if "fra=" in (e["attr"].get("href") or "")]
        assert len(hrefs) >= 10, hrefs
        for href in hrefs:
            assert re.search(r"fra=[^&#]*", href).group(0) == kodet, href

    @VERSJONENE
    @pytest.mark.parametrize("med", ("periode=1-uke", "dag="))
    def test_maanedspilene_med_perioden_eller_dagen_og_fra(self, request, hvilken, med):
        """L12 (TH8). Ville feilet hvis pilene for måned mistet perioden eller
        dagen når fra også står i adressen."""
        klient = request.getfixturevalue(hvilken)
        fra = FRA_SIDENE[1]
        ledd = f"dag={DAGEN[hvilken]}" if med == "dag=" else med
        tre = _tre(_side(klient, _med_fra(f"/aksje/{AKSJEN[hvilken]}?{ledd}", fra)))
        nav = next(e for e in _finn(tre, "nav", "maanedspiler"))
        pilene = [e for e in _finn(tre, "a", "pil") if any(o is nav for o in e["over"])]
        assert pilene
        for pil in pilene:
            assert _fra_i(pil["attr"]["href"]) == [fra] and ledd in pil["attr"]["href"], pil["attr"]["href"]

    @VERSJONENE
    def test_notatskjemaet_med_dagen_og_fra(self, request, hvilken):
        """L12 (TH8). Ville feilet hvis «Legg til» på aksjesiden for en valgt
        dag sendte tilbake uten dagen eller uten hvor man kom fra."""
        klient = request.getfixturevalue(hvilken)
        # En linje kan ikke ha en dag før det første notatet, så notatet
        # skrives for dagen, eller står fra før (demoen).
        symbol = _skriv_notat(klient, hvilken, dag=DAGEN[hvilken])
        fra = FRA_SIDENE[0]
        tre = _tre(_side(klient, _med_fra(f"/aksje/{symbol}?dag={DAGEN[hvilken]}", fra)))
        legg_til = next(s for s in _finn(tre, "form", "legg-til") if not _i_panelet(s))
        felter = _felter(legg_til, tre)
        svar = klient.post(legg_til["attr"]["action"], data={**felter, "tekst": "Med dagen"})
        til = svar.headers["Location"]
        assert svar.status_code == 303 and _fra_i(til) == [fra], til
        assert parse_qs(urlsplit(til).query).get("dag") == [DAGEN[hvilken]], til

    @VERSJONENE
    def test_slett_der_kortet_er_borte(self, request, hvilken):
        """L12 (TH8). Ville feilet hvis «Slett» for et kort som alt er borte,
        sendte tilbake til aksjesiden uten hvor man kom fra."""
        klient = request.getfixturevalue(hvilken)
        fra = FRA_SIDENE[2]
        svar = klient.post(f"/aksje/{AKSJEN[hvilken]}/notat/slett", data={"id": "999999999", "fra": fra})
        assert svar.status_code == 303 and _fra_i(svar.headers["Location"]) == [fra], svar.headers["Location"]

    def test_nytt_notat_og_slett_i_panelet(self, ekte):  # noqa: F811
        """L12 (TH8). Ville feilet hvis «Lagre notatet» eller «Slett» i
        panelet på aksjesiden sendte tilbake uten hvor aksjesiden kom fra,
        også «Avbryt» og «Slett» på «Slett notatet?»."""
        fra = FRA_SIDENE[1]
        adresse = _med_fra(f"/aksje/{AKSJEN['ekte']}", fra)
        tre = _tre(_side(ekte, adresse))
        nytt = next(s for s in _finn(tre, "form", "nytt-notat") if _i_panelet(s))
        felter = _felter(nytt, tre)
        assert _fra_i(felter["tilbake"]) == [fra]
        svar = ekte.post(nytt["attr"]["action"], data={**felter, "tekst": "Fra panelet"})
        assert svar.status_code == 303 and _fra_i(svar.headers["Location"]) == [fra], svar.headers["Location"]
        tre = _tre(_side(ekte, adresse))
        slett = next(s for s in _finn(tre, "form", "slett-notat") if _i_panelet(s))
        spoer = ekte.post(slett["attr"]["action"], data=_felter(slett, tre)).get_data(as_text=True)
        spoertre = _tre(spoer)
        avbryt = next(e for e in _finn(spoertre, "a") if e["tekst"].strip() == "Avbryt")
        assert _fra_i(avbryt["attr"]["href"]) == [fra], avbryt["attr"]["href"]
        bekreft = next(s for s in _finn(spoertre, "form") if s["attr"].get("action", "").endswith("/notat/slett"))
        svar = ekte.post(bekreft["attr"]["action"], data=_felter(bekreft, spoertre))
        assert svar.status_code == 303 and _fra_i(svar.headers["Location"]) == [fra], svar.headers["Location"]

    def test_de_tre_lenkene_paa_folg_har_vinkelen_skjult(self, demoen):  # noqa: F811
        """L7 (TH3). Ville feilet hvis en av de tre lenkene nederst på «Følg
        en aksje» (lista, en aksje appen alt følger, og en aksje uten
        bransje) hadde vinkelen uten aria-hidden, så skjermleseren leste den."""
        fra = "/min-liste?vis=alle"
        ventet = [("/min-liste?vis=alle#din-egen-liste", "Min liste")]
        klient = _demoen_med_plass(demoen)
        # Lista (linje 149 i folg.html).
        assert _vinkellenker(_side(klient, _med_fra("/folg", fra))) == ventet
        # En aksje appen alt følger (linje 46).
        fulgt = next(
            parse_qs(urlsplit(e["attr"]["href"]).query)["bytt"][0]
            for e in _lenker(_tre(_side(klient, "/min-liste")), "/folg")
            if "bytt=" in e["attr"]["href"]
        )
        side = _side(klient, _med_fra(f"/folg?kode={fulgt}", fra))
        assert "Appen følger alt" in side and _vinkellenker(side) == ventet
        # En aksje uten bransje i lista over Oslo Børs (linje 50). Demoen har
        # ingen, så MULTI, som aldri kan følges (ferdige_lister.UTE), legges i
        # lista over børsen i testens egen demobase under tmp_path.
        tilkobling = sqlite3.connect(lagring_sqlite.demo_sti())
        with tilkobling:
            tilkobling.execute("INSERT INTO boersliste (kode, navn) VALUES ('MULTI', 'Multi Test')")
        tilkobling.close()
        side = _side(klient, _med_fra("/folg?kode=MULTI", fra))
        assert "har ingen bransje" in side and _vinkellenker(side) == ventet
        # Uten fra er navnet Markedsoversikt, også i grenen uten bransje.
        assert _vinkellenker(_side(klient, "/folg?kode=MULTI")) == [("/#dine-egne-aksjer", "Markedsoversikt")]

    def test_ingen_mal_skriver_en_aksjelenke_selv(self):
        """L8 (TH4, AKF4; spesifikasjonen, «Testene»). Ville feilet hvis en
        mal fikk en lenke til /aksje/ skrevet uten aksjelenke, så den ikke sa
        hvor den kom fra. Det eneste unntaket er «Appen følger alt …» på
        «Følg en aksje» (folg.html), som står som et lavt spørsmål til gruppen
        (S1). Skjemaene (action) sender med fra selv og telles ikke."""
        # Story 8.38 (AK31, S1): «Appen følger alt …» går gjennom aksjelenke.
        unntak = set()
        funnet = set()
        for mal in sorted((ROT / "src" / "templates").glob("*.html")):
            tekst = mal.read_text(encoding="utf-8")
            for treff in re.finditer(r"""<a\b[^>]*\bhref=(["'])(?:\{\{\s*["'])?/aksje/[^>]*>""", tekst):
                funnet.add((mal.name, treff.group(0)))
        assert funnet == unntak, funnet - unntak

    @I_NETTLESER
    def test_skriptet_beholder_fra_i_filteret_og_ryddingen(self, demoen, tmp_path):  # noqa: F811
        """L13 (TH9, AKF4; spesifikasjonen, «Fil for fil»). Ville feilet hvis
        hjelp.js mistet fra når filteret på «Følg en aksje» skriver adressen
        (søket, en bransje og «Alle»), eller når ryddingen av lagret= skriver
        adressen på nytt. Skriptet kjøres i nettleseren uten hode, og
        history.replaceState fanges, så testen ser adressene skriptet skriver."""
        fra = "/min-liste?vis=alle"
        kodet = "fra=" + quote(fra, safe="")
        klient = _demoen_med_plass(demoen)
        folg = _side(klient, _med_fra("/folg", fra))
        aksjesiden = _side(klient, f"/aksje/{AKSJEN['demoen']}")
        fang = (
            "<script>window.__adresser = [];"
            "history.replaceState = (s, t, u) => { window.__adresser.push(String(u)); };</script>"
        )
        skript = (
            "const felt = document.querySelector('input[data-folgsok]');"
            "felt.value = 'a'; felt.dispatchEvent(new Event('input'));"
            "const brikke = document.querySelector('form.folgfilter input[name=bransje]:not([disabled])');"
            "brikke.checked = true; brikke.dispatchEvent(new Event('change', {bubbles: true}));"
            "document.querySelector('form.folgfilter a.valgbrikke').click();"
            "window.name = JSON.stringify(window.__adresser);"
            f"location.href = 'neste.html?lagret={AKSJEN['demoen']}&{kodet}';"
        )
        neste = aksjesiden.replace("<head>", "<head>" + fang, 1)
        r = _kjoer(
            folg,
            tmp_path,
            1280,
            skript,
            foer=fang,
            neste=(neste, "ferdig({filteret: JSON.parse(window.name), ryddingen: window.__adresser});"),
        )
        assert len(r["filteret"]) == 3, r
        for adresse in r["filteret"]:
            assert adresse.startswith("/folg?") and kodet in adresse, adresse
        assert len(r["ryddingen"]) == 1, r
        assert "lagret=" not in r["ryddingen"][0] and r["ryddingen"][0].endswith(f"?{kodet}"), r


def test_adressene_i_testene_er_dem_appen_bygger():
    """Vokter testene selv: adressene testene kommer fra, er skrevet slik
    appen bygger dem, så en skrivefeil her ikke ser ut som en feil i appen."""
    for adresse in FRA_SIDENE:
        ledd = [navn for navn, _ in parse_qsl(urlsplit(adresse).query)]
        assert ledd == [n for n in ("vis", "periode", "dag", "sorter", "orden") if n in ledd]
