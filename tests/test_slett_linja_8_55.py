"""Story 8.55: «Slett linja» med «Angre» i notatkortet, og teksten over de
ferdige listene (gruppens svar 28.12.2026 kl. 12:20).

Spesifikasjonen er spec-8-55-slett-linja-og-bunnteksten.md, AK4-AK6 og S3, S4,
S5 og S7. Hver test har feilet mot koden fra før byggingen, unntatt vakten
test_ikke_uten_lister, og docstringen sier hva den fanger. Basene ligger under tmp_path (regel 22), ingen test gjør
nettkall (AD-8), og notatene er oppdiktet (regel 16).
"""

import html
import re
import sqlite3
from datetime import date, datetime, timedelta, timezone

import pytest

import app as app_modul
import valg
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
        _angre(klient, noekkel, symbol=ANNEN)
        assert _rader(kortet, "notatlinje") == foer[1:]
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
