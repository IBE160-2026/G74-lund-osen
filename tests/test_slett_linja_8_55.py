"""Story 8.55: «Slett linja» med «Angre» i notatkortet, og teksten over de
ferdige listene (gruppens svar 28.12.2026 kl. 12:20).

Spesifikasjonen er spec-8-55-slett-linja-og-bunnteksten.md, AK4-AK6 og S3, S4,
S5, S7 og S8, og ECH1, BL1-BL4 og TH1-TH4 i gjennomgangen (gruppens svar 28.12
kl. 14:58). Hver test har feilet mot koden fra før byggingen, unntatt vaktene
test_ikke_uten_lister og TH1-TH4, som dekker hull i testene, og TH5-TH10 og TH12
fra story 8.59, som er prøvd med hver sin mutant. Docstringen sier hva
hver test fanger. Basene ligger under tmp_path (regel 22), ingen test gjør
nettkall (AD-8), og notatene er oppdiktet (regel 16).
"""

import html
import re
import sqlite3
import threading
from datetime import date, datetime, time, timedelta, timezone

import pytest

import app as app_modul
import boersdag
import ferdige_lister
import innstillinger
import valg
from lagring_sqlite import SqliteNotatlager, aapne_base
from test_notatkortet_8_37b import (  # noqa: F401  (fiksturene)
    AKSJE,
    ANNEN,
    LAGET,
    ROT,
    _kortet,
    _linje,
    _notat,
    _rader,
    _ren,
    _side,
    demobase,
    demomal,
    klient,
    klokka,
    lager,
)

FEILET = "Linja kunne ikke settes tilbake."
SLETTET = "Linja fra fredag 09.10 er slettet."
AKSJESIDEN = f"/aksje/{AKSJE}"
# Skjemaene på aksjesiden, i Min liste og i panelet: feltene de sender, siden
# svaret går til, og om svaret står i panelet.
STEDENE = {
    "aksjesiden": ({"vis": ""}, AKSJESIDEN, False),
    "min liste": ({"vis": "min-liste"}, "/min-liste", False),
    "panelet": ({"vis": "", "tilbake": "/"}, "/", True),
}


@pytest.fixture(autouse=True)
def _tomt_minne():
    slettede = getattr(app_modul, "SLETTEDE", {})
    slettede.clear()
    yield
    slettede.clear()


@pytest.fixture
def kortet(klient, demobase, klokka):  # noqa: F811
    """Et kort for AKSJE med to linjer, og et for ANNEN med én."""
    _notat(klient)
    _linje(klient, tekst="den første linja")
    _linje(klient, tekst="den andre linja")
    _notat(klient, ANNEN, tekst="et annet kort")
    _linje(klient, ANNEN, tekst="linja i det andre kortet")
    return demobase


def _delene(side: str) -> tuple[str, str]:
    """(siden uten panelet, malen for panelet)."""
    mal = side.split('<template id="notatpanel-mal">', 1)[1].split("</template>", 1)[0]
    return side.replace(mal, ""), mal


def _tekst(stykke: str) -> str:
    return _ren(html.unescape(re.sub(r"<[^>]+>", " ", stykke)))


def _slett(klient, linja, symbol: str = AKSJE, sted: str = "aksjesiden", **mer):  # noqa: F811
    data = {"linje": linja[0], "laget": linja[4], **STEDENE[sted][0], **mer}
    return klient.post(f"/aksje/{symbol}/notat/linje/slett", data=data)


def _angre(klient, noekkel: str, symbol: str = AKSJE, sted: str = "aksjesiden", **mer):  # noqa: F811
    return klient.post(f"/aksje/{symbol}/notat/linje/angre", data={"angre": noekkel, **STEDENE[sted][0], **mer})


def _noekkelen(svar) -> str:
    assert svar.status_code == 303, svar.status_code
    return re.search(r"[?&]slettet=([0-9a-f]{16})", svar.headers["Location"]).group(1)


def _etter(klient, svar, sted: str) -> tuple[str, str]:  # noqa: F811
    """(delen svaret står i, den andre delen) av siden svaret går til."""
    assert svar.status_code == 303, svar.status_code
    adressen = svar.headers["Location"].split("#")[0]
    siden, panelet = _delene(_side(klient, adressen))
    return (panelet, siden) if STEDENE[sted][2] else (siden, panelet)


def _sql(sti, setning: str, *verdier) -> None:
    c = sqlite3.connect(sti)
    with c:
        c.execute(setning, verdier)
    c.close()


class TestSlettLinja:
    @pytest.mark.parametrize("adresse", [AKSJESIDEN, "/min-liste?vis=alle"])
    def test_knappen_staar_ved_hver_linje(self, klient, demobase, klokka, adresse):  # noqa: F811
        """AK4: ville feilet hvis «Slett linja» manglet ved en linje, også bak
        «Vis alle linjene (N)», på aksjesiden, i Min liste eller i panelet, eller
        sto ved det første notatet."""
        _notat(klient)
        for i in range(5):
            _linje(klient, tekst=f"linje {i} med noen flere ord")
        for del_ in _delene(_side(klient, adresse)):
            skjemaene = re.findall(r'<form class="slett-linje".*?</form>', del_, re.S)
            assert len(skjemaene) == 5, adresse
            assert [_tekst(s) for s in skjemaene] == ["Slett linja"] * 5
            bak = re.search(r'<details class="alle-linjer".*?</details>', del_, re.S).group()
            assert bak.count('class="slett-linje"') == 2
            navnene = re.findall(r'aria-label="(Slett linja[^"]+)"', del_)
            assert len(set(navnene)) == 5, navnene

    @pytest.mark.parametrize("sted", STEDENE)
    def test_sletter_bare_den_linja(self, klient, kortet, sted):  # noqa: F811
        """AK4: ville feilet hvis notatet, den andre linja, kortet for den andre
        aksjen eller «Etterpå» endret seg, eller svaret gikk et annet sted."""
        notatene, (a, b, c) = _rader(kortet), _rader(kortet, "notatlinje")
        etterpaa = re.compile(r'<div class="etterpaa">.*?</div>.*?<p class="signalet-naa">.*?</p>', re.S)
        foer = etterpaa.search(_delene(_side(klient, AKSJESIDEN))[0]).group()
        svar = _slett(klient, a, sted=sted)
        assert _rader(kortet) == notatene and _rader(kortet, "notatlinje") == [b, c]
        assert etterpaa.search(_delene(_side(klient, AKSJESIDEN))[0]).group() == foer
        adressen, anker = svar.headers["Location"].split("#")
        assert adressen.split("?")[0] == STEDENE[sted][1]
        assert anker == ("notatpanel-kort-" if STEDENE[sted][2] else "notatkort-") + AKSJE

    def test_en_linje_utenfor_kortet_slettes_ikke(self, klient, kortet):  # noqa: F811
        """AK4: ville feilet hvis en linje i et annet kort, en ukjent id eller en
        id som er brukt på nytt av en annen linje (et annet tidspunkt), ble
        slettet, eller hvis svaret sa at noe ble slettet."""
        foer = _rader(kortet, "notatlinje")
        a, _b, c = foer
        for linja in (c, (9999, *a[1:]), (*a[:4], "2026-01-01T12:00:00+00:00")):
            svar = _slett(klient, linja)
            assert svar.status_code == 303 and "slettet=" not in svar.headers["Location"]
            assert _rader(kortet, "notatlinje") == foer

    @pytest.mark.parametrize(
        "data", [{}, {"linje": "x", "laget": LAGET.isoformat()}, {"linje": "1"}, {"linje": "1", "laget": "i går"}]
    )
    def test_et_ugyldig_skjema_gir_400(self, klient, kortet, data):  # noqa: F811
        """Ville feilet med 500, eller med en sletting uten tidspunktet."""
        foer = _rader(kortet, "notatlinje")
        assert klient.post(f"{AKSJESIDEN}/notat/linje/slett", data=data).status_code == 400
        assert _rader(kortet, "notatlinje") == foer

    def test_en_aksje_som_er_tatt_ut(self, klient, kortet):  # noqa: F811
        """H-b i S4: ville feilet hvis «Slett linja» sto for en aksje som er
        tatt ut, eller en gammel side kunne slette linja."""
        _sql(kortet, "UPDATE aksje SET ut = '2026-10-12' WHERE symbol = ?", AKSJE)
        foer = _rader(kortet, "notatlinje")
        siden, _panelet = _delene(_side(klient, AKSJESIDEN))
        assert "den første linja" in siden and 'class="slett-linje"' not in siden
        assert _slett(klient, foer[0]).status_code == 400
        assert _rader(kortet, "notatlinje") == foer

    def test_en_aksje_som_er_tatt_ut_i_min_liste_og_panelet(self, klient, kortet):  # noqa: F811
        """TH1: ville feilet hvis knappen sto i Min liste eller panelet for en
        aksje som er tatt ut, eller manglet for den andre aksjen der."""
        _sql(kortet, "UPDATE aksje SET ut = '2026-10-12' WHERE symbol = ?", AKSJE)
        for del_ in _delene(_side(klient, "/min-liste?vis=alle")):
            assert "den første linja" in del_
            assert f'action="{AKSJESIDEN}/notat/linje/slett"' not in del_
            assert f'action="/aksje/{ANNEN}/notat/linje/slett"' in del_

    @pytest.mark.parametrize("sted", STEDENE)
    def test_notater_er_slaatt_av(self, klient, kortet, sted):  # noqa: F811
        """Story 8.59 (ECH5 i 8.55, D9 28.12 kl. 16:14): er «Notater» slått av i
        en annen fane, sletter «Slett linja» fra en gammel side ingenting, og
        svaret går tilbake til siden. Ville feilet hvis linja ble slettet uten
        kvittering og uten «Angre»."""
        tilkobling = aapne_base(kortet)
        try:
            innstillinger.sett(tilkobling, innstillinger.VIS_NOTATER, False)
        finally:
            tilkobling.close()
        foer = _rader(kortet, "notatlinje")
        svar = _slett(klient, foer[0], sted=sted)
        assert _rader(kortet, "notatlinje") == foer
        assert svar.status_code == 303 and "slettet=" not in svar.headers["Location"]
        assert svar.headers["Location"].split("#")[0].split("?")[0] == STEDENE[sted][1]
        assert klient.get(svar.headers["Location"].split("#")[0]).status_code == 200
        assert not app_modul.SLETTEDE

    def test_navnet_paa_knappen(self, klient, demobase, klokka):  # noqa: F811
        """Story 8.59 (TH7 i 8.55): ville feilet hvis navnet for skjermleseren
        manglet dagen eller starten av teksten, eller hadde hele den lange
        teksten."""
        _notat(klient)
        _linje(klient, tekst="kort linje")
        _linje(klient, tekst="en lang linje med mange flere ord")
        for del_ in _delene(_side(klient, AKSJESIDEN)):
            assert [html.unescape(n) for n in re.findall(r'aria-label="(Slett linja[^"]*)"', del_)] == [
                "Slett linja fra fredag 09.10, «kort linje»",
                "Slett linja fra fredag 09.10, «en lang linje med …»",
            ]

    def test_rutene_skriver_uten_ny_migrering(self):
        """AK6: ville feilet hvis en rute manglet i _RUTER_MED_BASE eller
        _SKRIVERE, så basen var skrivebeskyttet."""
        for ruta in ("slett_linje", "angre_linje"):
            assert ruta in app_modul._RUTER_MED_BASE and ruta in app_modul._SKRIVERE


class TestAngre:
    @pytest.mark.parametrize("sted", STEDENE)
    def test_kvitteringen_og_angre(self, klient, kortet, sted):  # noqa: F811
        """AK5: ville feilet hvis kvitteringen manglet i kortet eller sto to
        steder, «Angre» ikke virket som et vanlig skjema, eller linja kom
        tilbake med en annen dag, tekst, tidspunkt eller plass."""
        foer = _rader(kortet, "notatlinje")
        svar = _slett(klient, foer[0], sted=sted)
        her, der = _etter(klient, svar, sted)
        assert _tekst(her).count(SLETTET) == 1 and SLETTET not in _tekst(der)
        kortene = [k for k in her.split('<li class="notat notatkort"') if SLETTET in _tekst(k)]
        assert len(kortene) == 1 and "foerste teksten" in kortene[0]
        skjema = re.search(r'<form class="angre-linje".*?</form>', her, re.S).group()
        assert f'action="{AKSJESIDEN}/notat/linje/angre"' in skjema and _tekst(skjema) == "Angre"
        felter = dict(re.findall(r'name="(\w+)" value="([^"]*)"', skjema))
        assert felter["angre"] == _noekkelen(svar)
        svar = klient.post(f"{AKSJESIDEN}/notat/linje/angre", data=felter)
        assert _rader(kortet, "notatlinje") == foer
        her, der = _etter(klient, svar, sted)
        for del_ in (her, der):
            assert SLETTET not in _tekst(del_) and FEILET not in _tekst(del_) and "angre-linje" not in del_
        assert her.index("den første linja") < her.index("den andre linja")

    @pytest.mark.parametrize("sted", STEDENE)
    def test_angre_lander_ved_kortet(self, klient, kortet, sted):  # noqa: F811
        """Story 8.59 (TH6 i 8.55): ville feilet hvis siden etter «Angre» landet
        øverst, ved «Mine notater» eller ved et annet kort, når linja er satt
        tilbake."""
        noekkel = _noekkelen(_slett(klient, _rader(kortet, "notatlinje")[0], sted=sted))
        adressen, anker = _angre(klient, noekkel, sted=sted).headers["Location"].split("#")
        assert adressen.split("?")[0] == STEDENE[sted][1]
        assert anker == ("notatpanel-kort-" if STEDENE[sted][2] else "notatkort-") + AKSJE

    @pytest.mark.parametrize("sted", STEDENE)
    def test_kvitteringen_leses_opp_og_har_aaret(self, klient, kortet, monkeypatch, sted):  # noqa: F811
        """Story 8.59 (TH8 i 8.55): ville feilet hvis kvitteringen i kortet
        manglet role="status", eller året når linja er fra et annet år."""
        svar = _slett(klient, _rader(kortet, "notatlinje")[0], sted=sted)
        monkeypatch.setattr(app_modul, "naa", lambda: datetime(2027, 1, 4, 12, 0, tzinfo=timezone.utc))
        her, _der = _etter(klient, svar, sted)
        ((aapning, teksten),) = re.findall(
            r"<div class=\"notatkvittering linjekvittering\"([^>]*)>(.*?)<form", her, re.S
        )
        assert aapning == ' role="status"'
        assert _tekst(teksten) == "Linja fra fredag 09.10.2026 er slettet."

    def test_kortet_kan_ikke_leses(self, klient, kortet, monkeypatch):  # noqa: F811
        """Story 8.59 (TH9 i 8.55): ville feilet hvis en base som ikke kan leses
        når kvitteringen lages, ga feilsiden, eller en kvittering for et kort
        siden ikke har sett."""
        svar = _slett(klient, _rader(kortet, "notatlinje")[0], sted="min liste")
        leses = []

        def feiler(_lager, symbol):
            leses.append(symbol)
            raise sqlite3.OperationalError("disk I/O error")

        monkeypatch.setattr(SqliteNotatlager, "notater", feiler)
        siden = klient.get(svar.headers["Location"].split("#")[0])
        assert siden.status_code == 200 and set(leses) == {AKSJE}
        teksten = _tekst(siden.get_data(as_text=True))
        assert "foerste teksten" in teksten and SLETTET not in teksten and FEILET not in teksten

    def test_to_angre_samtidig(self, klient, kortet, monkeypatch):  # noqa: F811
        """Story 8.59 (TH10 i 8.55): ville feilet hvis to «Angre» på samme tid
        satte linja inn to ganger. Den første venter på den andre før den
        skriver, og med låsen kommer den andre aldri så langt."""
        foer = _rader(kortet, "notatlinje")
        noekkel = _noekkelen(_slett(klient, foer[0]))
        ekte, moetes, inne = SqliteNotatlager.sett_inn_linje, threading.Barrier(2), []

        def sett_inn(lager_, kortet_, linje):
            inne.append(1)
            try:
                moetes.wait(2)
            except threading.BrokenBarrierError:
                pass
            return ekte(lager_, kortet_, linje)

        monkeypatch.setattr(SqliteNotatlager, "sett_inn_linje", sett_inn)
        svarene = []

        def trykk():
            svarene.append(_angre(app_modul.app.test_client(), noekkel).status_code)

        traadene = [threading.Thread(target=trykk, daemon=True) for _ in range(2)]
        for traad in traadene:
            traad.start()
        for traad in traadene:
            traad.join(20)
        assert svarene == [303, 303] and len(inne) == 1
        assert _rader(kortet, "notatlinje") == foer

    def test_to_trykk(self, klient, kortet):  # noqa: F811
        """Ville feilet hvis et nytt trykk på «Slett linja» mistet «Angre»,
        eller et nytt trykk på «Angre» satte linja inn to ganger eller sa at
        den ikke kunne settes tilbake."""
        foer = _rader(kortet, "notatlinje")
        noekkel = _noekkelen(_slett(klient, foer[0]))
        assert _noekkelen(_slett(klient, foer[0])) == noekkel
        for _ in range(2):
            siden, _panelet = _etter(klient, _angre(klient, noekkel), "aksjesiden")
            assert _rader(kortet, "notatlinje") == foer
            assert FEILET not in _tekst(siden)

    def test_to_slettinger_i_panelet(self, klient, kortet):  # noqa: F811
        """Ville feilet hvis panelet sendte den forrige kvitteringen med videre,
        så «Angre» gjaldt feil linje."""
        a, b, _c = _rader(kortet, "notatlinje")
        foerste = _slett(klient, a, sted="panelet").headers["Location"].split("#")[0]
        panelet = _delene(_side(klient, foerste))[1]
        tilbake = set(re.findall(r'name="tilbake" value="([^"]*)"', panelet))
        assert tilbake == {"/"}
        svar = _slett(klient, b, sted="panelet", tilbake=tilbake.pop())
        her, _der = _etter(klient, svar, "panelet")
        assert re.findall(r'name="angre" value="([^"]*)"', her) == [_noekkelen(svar)]

    def test_igjen_etter_at_linja_er_slettet_paa_nytt(self, klient, kortet):  # noqa: F811
        """ECH1: ville feilet hvis «Angre» fra en gammel fane, etter at den
        samme linja er slettet på nytt, ikke gjorde noe og ikke sa noe."""
        foer = _rader(kortet, "notatlinje")
        gammel = _noekkelen(_slett(klient, foer[0]))
        _angre(klient, gammel)
        ny = _noekkelen(_slett(klient, foer[0]))
        assert ny != gammel and _rader(kortet, "notatlinje") == foer[1:]
        for _ in range(2):
            siden, _panelet = _etter(klient, _angre(klient, gammel), "aksjesiden")
            assert _rader(kortet, "notatlinje") == foer
            assert FEILET not in _tekst(siden) and "angre-linje" not in siden

    def test_igjen_naar_linja_fikk_en_ny_id(self, klient, kortet):  # noqa: F811
        """ECH1: ville feilet hvis en gammel «Angre» ikke kjente igjen linja
        etter at den fikk en ny id, og satte den inn to ganger eller sa at den
        ikke kunne settes tilbake mens den står i kortet."""
        c = _rader(kortet, "notatlinje")[2]
        gammel = _noekkelen(_slett(klient, c, symbol=ANNEN))
        _angre(klient, gammel, symbol=ANNEN)
        ny = _noekkelen(_slett(klient, c, symbol=ANNEN))
        _linje(klient, ANNEN, tekst="en linje som får id-en")
        _angre(klient, ny, symbol=ANNEN)
        foer = _rader(kortet, "notatlinje")
        assert len(foer) == 4
        svar = _angre(klient, gammel, symbol=ANNEN)
        assert _rader(kortet, "notatlinje") == foer
        assert FEILET not in _tekst(_side(klient, svar.headers["Location"].split("#")[0]))

    def test_id_en_er_tatt_i_bruk(self, klient, kortet):  # noqa: F811
        """TH2: ville feilet hvis «Angre» feilet, eller tok plassen til en ny
        linje som har fått id-en til den slettede."""
        c = _rader(kortet, "notatlinje")[2]
        noekkel = _noekkelen(_slett(klient, c, symbol=ANNEN))
        _linje(klient, ANNEN, tekst="en ny linje")
        ny = _rader(kortet, "notatlinje")[2]
        assert ny[0] == c[0] and "en ny linje" in ny
        assert _angre(klient, noekkel, symbol=ANNEN).status_code == 303
        etter = _rader(kortet, "notatlinje")
        assert len(etter) == 4 and ny in etter
        (satt_inn,) = [r for r in etter if r[1:] == c[1:]]
        assert satt_inn[0] != c[0]

    def test_perioden_og_hvor_man_kom_fra_foelger_med(self, klient, kortet):  # noqa: F811
        """TH3: ville feilet hvis perioden eller «Tilbake til Min liste» var
        borte etter «Slett linja» eller etter «Angre»."""
        siden = _delene(_side(klient, f"{AKSJESIDEN}?periode=1-uke&fra=/min-liste"))[0]
        for ruta in ("slett", "angre"):
            skjema = re.search(rf'<form class="{ruta}-linje".*?</form>', siden, re.S).group()
            felter = {n: html.unescape(v) for n, v in re.findall(r'name="(\w+)" value="([^"]*)"', skjema)}
            svar = klient.post(f"{AKSJESIDEN}/notat/linje/{ruta}", data=felter)
            adressen = svar.headers["Location"].split("#")[0]
            assert "periode=1-uke" in adressen, (ruta, adressen)
            assert re.search(r"[?&]fra=(/|%2F)min-liste", adressen), (ruta, adressen)
            siden = _delene(_side(klient, adressen))[0]

    def test_i_panelet_paa_siden_for_en_annen_aksje(self, klient, kortet):  # noqa: F811
        """TH4: ville feilet hvis kvitteringen og «Angre» manglet i panelet
        når siden viser en annen aksje enn kortet gjelder."""
        a = _rader(kortet, "notatlinje")[0]
        svar = _slett(klient, a, sted="panelet", tilbake=f"/aksje/{ANNEN}")
        assert svar.headers["Location"].startswith(f"/aksje/{ANNEN}?")
        her, der = _etter(klient, svar, "panelet")
        assert _tekst(her).count(SLETTET) == 1 and SLETTET not in _tekst(der)
        assert re.findall(r'name="angre" value="([^"]*)"', her) == [_noekkelen(svar)]

    def test_siden_venter_ikke_paa_laasen(self, klient, kortet):  # noqa: F811
        """BL1: ville feilet hvis en side med slettet= ventet mens en annen
        sletting venter på basen."""
        adressen = _slett(klient, _rader(kortet, "notatlinje")[0]).headers["Location"].split("#")[0]
        sidene = []
        traad = threading.Thread(target=lambda: sidene.append(_side(klient, adressen)), daemon=True)
        with app_modul._SLETTEDE_LAAS:
            traad.start()
            traad.join(10)
            ferdig = not traad.is_alive()
        traad.join(10)
        assert ferdig and SLETTET in _tekst(sidene[0])

    def test_ukjente_noekler_tar_ikke_plassene(self, klient, kortet, monkeypatch):  # noqa: F811
        """BL2: ville feilet hvis «Angre» med en ukjent nøkkel skjøv ut en
        linje som kan settes tilbake."""
        monkeypatch.setattr(app_modul, "SLETTEDE_MAKS", 1)
        foer = _rader(kortet, "notatlinje")
        noekkel = _noekkelen(_slett(klient, foer[0]))
        for i in range(3):
            siden, _panelet = _etter(klient, _angre(klient, f"{i:016x}"), "aksjesiden")
            assert _tekst(siden).count(FEILET) == 1
        assert len(app_modul.SLETTEDE) <= 2
        _angre(klient, noekkel)
        assert _rader(kortet, "notatlinje") == foer

    def test_apent_naar_linja_staar_bak_vis_alle(self, klient, demobase, klokka):  # noqa: F811
        """Ville feilet hvis linja «Angre» satte tilbake, sto skjult bak en
        lukket «Vis alle linjene (N)», eller den sto åpen ellers."""
        _notat(klient)
        for i in range(5):
            _linje(klient, tekst=f"linje {i}")
        linjene = _rader(demobase, "notatlinje")
        for linja, aapen in ((linjene[0], True), (linjene[4], False)):
            noekkel = _noekkelen(_slett(klient, linja))
            siden, _panelet = _etter(klient, _angre(klient, noekkel), "aksjesiden")
            assert ('<details class="alle-linjer" open>' in siden) is aapen
        assert '<details class="alle-linjer">' in _delene(_side(klient, AKSJESIDEN))[0]

    def test_bare_de_siste_i_minnet(self, klient, kortet, monkeypatch):  # noqa: F811
        """Ville feilet hvis minnet vokste uten grense."""
        monkeypatch.setattr(app_modul, "SLETTEDE_MAKS", 1)
        a, b, _c = _rader(kortet, "notatlinje")
        _slett(klient, a)
        siste = _noekkelen(_slett(klient, b))
        assert list(app_modul.SLETTEDE) == [siste]

    def test_adressen_alene_gir_ingenting(self, klient, kortet):  # noqa: F811
        """Ville feilet hvis en adresse med en ukjent nøkkel, eller nøkkelen
        for en annen aksje, ga en kvittering."""
        noekkel = _noekkelen(_slett(klient, _rader(kortet, "notatlinje")[0]))
        for adresse in (
            f"{AKSJESIDEN}?slettet={'0' * 16}",
            f"{AKSJESIDEN}?slettet=tull",
            f"{AKSJESIDEN}?slettet={noekkel},tull",
            f"/aksje/{ANNEN}?slettet={noekkel}",
        ):
            siden = _tekst(_side(klient, adresse))
            assert SLETTET not in siden and FEILET not in siden, adresse

    def test_en_annen_aksje_faar_ikke_linja(self, klient, kortet):  # noqa: F811
        """Ville feilet hvis nøkkelen satte linja inn i kortet for en annen
        aksje, eller var brukt opp etterpå."""
        foer = _rader(kortet, "notatlinje")
        noekkel = _noekkelen(_slett(klient, foer[0]))
        svar = _angre(klient, noekkel, symbol=ANNEN)
        assert _rader(kortet, "notatlinje") == foer[1:]
        # Story 8.59 (TH5 i 8.55): siden for den andre aksjen sier at det ikke gikk.
        siden = _delene(_side(klient, svar.headers["Location"].split("#")[0]))[0]
        assert svar.headers["Location"].startswith(f"/aksje/{ANNEN}?") and _tekst(siden).count(FEILET) == 1
        _angre(klient, noekkel)
        assert _rader(kortet, "notatlinje") == foer

    @pytest.mark.parametrize("noekkel", ["", "tull", "0" * 17])
    def test_en_ugyldig_noekkel_gir_400(self, klient, kortet, noekkel):  # noqa: F811
        assert _angre(klient, noekkel).status_code == 400


class TestAngreKanIkke:
    """S3 (BL2, middels) og ECH4 (lav): «Linja kunne ikke settes tilbake.»"""

    @pytest.mark.parametrize("sted", STEDENE)
    def test_kortet_er_slettet(self, klient, kortet, sted):  # noqa: F811
        """S3: ville feilet hvis «Angre» etter at hele kortet er slettet, ga en
        side uten melding, meldingen sto i et annet kort eller to steder, eller
        den tilbød «Angre» igjen."""
        noekkel = _noekkelen(_slett(klient, _rader(kortet, "notatlinje")[0], sted=sted))
        klient.post(f"{AKSJESIDEN}/notat/slett", data={"id": _rader(kortet)[0][0], "bekreftet": "1"})
        igjen = _rader(kortet, "notatlinje")
        for _ in range(2):
            svar = _angre(klient, noekkel, sted=sted)
            assert svar.headers["Location"].endswith("#notatpanel" if STEDENE[sted][2] else "#mine-notater")
            her, der = _etter(klient, svar, sted)
            assert _tekst(her).count(FEILET) == 1 and FEILET not in _tekst(der)
            assert "angre-linje" not in her and "linjekvittering" not in her
            kvitteringen = her.index('<p class="notatkvittering" role="status">')
            assert 'class="notat notatkort"' not in her[:kvitteringen]
            assert _rader(kortet, "notatlinje") == igjen

    def test_et_nytt_kort_faar_ikke_linja(self, klient, kortet):  # noqa: F811
        """Ville feilet hvis linja havnet i et nytt kort for samme aksje, som kan
        ha fått den samme id-en i basen."""
        _sql(kortet, "DELETE FROM notat WHERE symbol = ?", ANNEN)
        noekkel = _noekkelen(_slett(klient, _rader(kortet, "notatlinje")[0]))
        ((gammel, *_),) = _rader(kortet)
        klient.post(f"{AKSJESIDEN}/notat/slett", data={"id": gammel, "bekreftet": "1"})
        _notat(klient, tekst="et nytt kort")
        assert _rader(kortet)[0][0] == gammel
        siden, _panelet = _etter(klient, _angre(klient, noekkel), "aksjesiden")
        assert _rader(kortet, "notatlinje") == []
        assert _tekst(siden).count(FEILET) == 1 and "linjekvittering" in siden

    def test_linja_er_satt_tilbake_foer_kortet_er_slettet(self, klient, kortet):  # noqa: F811
        """ECH1 og S3: ville feilet hvis et nytt trykk på «Angre» ikke sa noe
        når kortet er slettet etter at linja var satt tilbake."""
        noekkel = _noekkelen(_slett(klient, _rader(kortet, "notatlinje")[0]))
        _angre(klient, noekkel)
        klient.post(f"{AKSJESIDEN}/notat/slett", data={"id": _rader(kortet)[0][0], "bekreftet": "1"})
        igjen = _rader(kortet, "notatlinje")
        siden, _panelet = _etter(klient, _angre(klient, noekkel), "aksjesiden")
        assert _tekst(siden).count(FEILET) == 1 and "angre-linje" not in siden
        assert _rader(kortet, "notatlinje") == igjen

    def test_en_gammel_adresse_gir_ingen_kvittering_i_et_nytt_kort(self, klient, kortet):  # noqa: F811
        """BL4: ville feilet hvis et nytt kort for aksjen sa at linja er
        slettet, med en «Angre» som ikke kan virke."""
        svar = _slett(klient, _rader(kortet, "notatlinje")[0])
        assert SLETTET in _tekst(_etter(klient, svar, "aksjesiden")[0])
        klient.post(f"{AKSJESIDEN}/notat/slett", data={"id": _rader(kortet)[0][0], "bekreftet": "1"})
        _notat(klient, tekst="et nytt kort")
        siden, _panelet = _etter(klient, svar, "aksjesiden")
        assert "et nytt kort" in siden
        assert SLETTET not in _tekst(siden) and "angre-linje" not in siden

    def test_etter_en_omstart(self, klient, kortet):  # noqa: F811
        """ECH4: ville feilet hvis «Angre» fra en side fra før appen ble startet
        på nytt, ikke sa noe."""
        noekkel = _noekkelen(_slett(klient, _rader(kortet, "notatlinje")[0]))
        app_modul.SLETTEDE.clear()
        igjen = _rader(kortet, "notatlinje")
        siden, _panelet = _etter(klient, _angre(klient, noekkel), "aksjesiden")
        assert _tekst(siden).count(FEILET) == 1 and "angre-linje" not in siden
        assert _rader(kortet, "notatlinje") == igjen

    def test_aksjen_er_tatt_ut_etter_slettingen(self, klient, kortet):  # noqa: F811
        """Ville feilet hvis linja kom inn i kortet for en aksje som er tatt
        ut, eller siden ikke sa noe."""
        noekkel = _noekkelen(_slett(klient, _rader(kortet, "notatlinje")[0]))
        _sql(kortet, "UPDATE aksje SET ut = '2026-10-12' WHERE symbol = ?", AKSJE)
        igjen = _rader(kortet, "notatlinje")
        siden, _panelet = _etter(klient, _angre(klient, noekkel), "aksjesiden")
        assert _tekst(siden).count(FEILET) == 1
        assert _rader(kortet, "notatlinje") == igjen

    def test_aksjen_er_tatt_inn_igjen(self, klient, kortet):  # noqa: F811
        """BL3: ville feilet hvis et trykk mens aksjen var tatt ut, brukte opp
        «Angre», så linja ikke kunne settes tilbake når den er i lista igjen."""
        foer = _rader(kortet, "notatlinje")
        noekkel = _noekkelen(_slett(klient, foer[0]))
        _sql(kortet, "UPDATE aksje SET ut = '2026-10-12' WHERE symbol = ?", AKSJE)
        _angre(klient, noekkel)
        assert _rader(kortet, "notatlinje") == foer[1:]
        _sql(kortet, "UPDATE aksje SET ut = NULL WHERE symbol = ?", AKSJE)
        siden, _panelet = _etter(klient, _angre(klient, noekkel), "aksjesiden")
        assert _rader(kortet, "notatlinje") == foer and FEILET not in _tekst(siden)


def test_porten(lager):  # noqa: F811
    """Ville feilet hvis minneutgaven og SQLite-adapteren hadde ulik kontrakt
    for å slette en linje og sette den inn igjen."""
    d = date(2026, 10, 1)
    notat = lager.skriv(AKSJE, d, "notatet", LAGET)
    a = lager.legg_til(AKSJE, d, "a", LAGET + timedelta(minutes=1))
    b = lager.legg_til(AKSJE, d, "b", LAGET + timedelta(minutes=2))
    assert lager.slett_linje(ANNEN, a.id, a.laget) is None
    assert lager.slett_linje(AKSJE, a.id, b.laget) is None
    assert lager.slett_linje(AKSJE, 999, a.laget) is None
    assert lager.slett_linje(AKSJE, a.id, datetime(2026, 1, 1, tzinfo=timezone.utc)) is None
    assert lager.slett_linje(AKSJE, a.id, a.laget) == a
    assert lager.kort(AKSJE).linjer == (b,)
    assert lager.sett_inn_linje(notat, a) == a
    assert lager.kort(AKSJE).linjer == (a, b)
    # TH2: er id-en i bruk, får linja en ny, og begge står.
    ny = lager.sett_inn_linje(notat, a)
    assert ny.id not in (a.id, b.id) and (ny.dato, ny.tekst, ny.laget) == (a.dato, a.tekst, a.laget)
    assert lager.kort(AKSJE).linjer == (a, ny, b)
    lager.slett_linje(AKSJE, ny.id, ny.laget)
    lager.slett_linje(AKSJE, a.id, a.laget)
    assert lager.slett(AKSJE, notat.id)
    assert lager.sett_inn_linje(notat, a) is None
    lager.skriv(AKSJE, d, "et nytt notat", LAGET + timedelta(minutes=3))
    assert lager.sett_inn_linje(notat, a) is None
    assert lager.kort(AKSJE).linjer == ()


def test_hjelpen_har_de_godkjente_tekstene():
    """S4: ordrett fra gruppens svar 28.12 kl. 12:20. Ville feilet hvis hjelpen
    fortsatt sa at en linje ikke kan slettes for seg."""
    hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
    assert (
        "Det første notatet og linjene kan ikke endres. «Slett linja» tar bort én linje, og «Angre» setter den "
        "tilbake. «Angre» virker bare til appen startes på nytt." in hjelp
    )
    assert "men du kan ikke skrive et nytt notat, legge til en linje eller slette en linje." in hjelp
    assert "slettes for seg" not in hjelp


class TestOverDeFerdigeListene:
    """S7, ordrett fra gruppens svar 28.12 kl. 12:20."""

    def test_teksten_staar_over_knappene(self, klient, demobase, monkeypatch):  # noqa: F811
        """Ville feilet hvis teksten manglet, sto etter knappene, eller hadde
        tallet skrevet inn i stedet for valg.TAK."""
        for tak in (valg.TAK, 17):
            monkeypatch.setattr(valg, "TAK", tak)
            siden, _panelet = _delene(_side(klient, "/min-liste"))
            setningen = (
                f"Hver knapp er en ferdig liste med opptil {tak} aksjer, de mest omsatte på børsen eller i bransjen. "
                "Du ser endringen og svarer før noe skjer."
            )
            foer, etter = siden.split('id="ferdige-lister"', 1)
            assert _tekst(foer).count(setningen) == 1 and setningen not in _tekst(etter)
            assert "ferdigknapp" not in foer

    def test_ikke_uten_lister(self, klient, demobase):  # noqa: F811
        """Ville feilet hvis teksten sto uten noen knapper under."""
        c = sqlite3.connect(demobase)
        with c:
            c.execute("DELETE FROM omsetning")
            c.execute("DELETE FROM boersliste")
        c.close()
        siden = _side(klient, "/min-liste")
        assert 'id="ferdige-lister"' not in siden and "Hver knapp er en ferdig liste" not in siden

    def test_bare_de_mest_omsatte(self, klient, demobase, monkeypatch):  # noqa: F811
        """Story 8.59 (TH12 i 8.55): ville feilet hvis teksten bare sto når det
        finnes en liste for en bransje."""
        ekte = ferdige_lister.begge
        monkeypatch.setattr(ferdige_lister, "begge", lambda tilkobling: ({}, ekte(tilkobling)[1]))
        siden, _panelet = _delene(_side(klient, "/min-liste"))
        assert "/ferdig-liste?liste=" in siden and "/ferdig-liste?bransje=" not in siden
        assert _tekst(siden).count("Hver knapp er en ferdig liste med opptil") == 1


def test_knappene_er_minst_32_px_hoeye():
    """Story 8.59 (AKF2 i 8.55, D10 28.12 kl. 16:14): ville feilet hvis «Slett
    linja» og «Angre» var lavere enn de andre små knappene (.knapp.liten)."""
    stilen = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
    ((regelen),) = re.findall(r":is\(\.slett-linje, \.angre-linje\) button \{([^}]*)\}", stilen)
    assert "min-height: 32px;" in regelen


def test_stegene_bak_spoersmaalstegnet(klient, demobase, monkeypatch):  # noqa: F811
    """S8, ordrett fra gruppens svar 28.12 kl. 14:58. Ville feilet hvis stegene
    manglet bak «?», ikke var en nummerert liste, setningen fra 8.28 sto igjen,
    eller klokkeslettet var skrevet inn i stedet for TIDSGRENSE."""
    for grensen, teksten in ((boersdag.TIDSGRENSE, "kl. 22"), (time(21, 30), "kl. 21.30")):
        monkeypatch.setattr(boersdag, "TIDSGRENSE", grensen)
        side = _side(klient, "/min-liste")
        vinduet = side.split('id="hjelp-kallene"', 1)[1].split('<p class="lukkes">', 1)[0]
        stegene = re.search(r"<strong>De ferdige listene:</strong></p>\s*<ol[^>]*>(.*?)</ol>", vinduet, re.S).group(1)
        assert [_tekst(s) for s in re.findall(r"<li>(.*?)</li>", stegene, re.S)] == [
            "Trykk på en liste.",
            "«Er du sikker?» viser hvilke aksjer som kommer inn, blir stående og fjernes.",
            # Rettet 2026-12-28 (story 8.58, H2, gruppens svar kl. 15:17): var «Velg «Bytt hele lista» eller «Avbryt».».
            "Velg «Bytt hele lista», «Legg til i lista» eller «Avbryt». «Legg til i lista» gjelder bare bransjene.",
            f"Endringen skjer ved neste henting etter {teksten} på en børsdag.",
        ]
        # Rettet 2026-12-28 (story 8.58, H2): «Legg til i lista» er bygget og står i steg 3, og bare der. Var ikke på siden.
        assert "velger du en liste, ser du den" not in side
        assert side.count("Legg til i lista") == stegene.count("Legg til i lista") == 2
