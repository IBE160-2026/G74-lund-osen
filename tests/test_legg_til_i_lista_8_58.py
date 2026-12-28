"""Story 8.58: «Legg til i lista» for bransjelistene (gruppens svar 28.12 kl.
15:17, spec-8-58-legg-til-i-lista.md) - FR-412, AD-3, AD-10.

Aksjene L01-L05 og medianene er oppdiktede. Hver test lager sin egen base
under tmp_path (regel 22), og ingen test gjør nettkall (AD-8).
"""

import html
import re
from datetime import date

import pytest

import ferdige_lister
import lagring_sqlite
import valg
from lagring_sqlite import aapne_base
from test_ferdige_lister import demoklient, maal  # noqa: F401  (fiksturen)
from test_valg import klient, lager, stier  # noqa: F401  (fiksturene)
from valg import TAK, UgyldigValg

# Mest omsatt først er L03, L01, L05, L02, L04: verken alfabetet eller plassen i basen.
FEM = {
    "L01": ("Lune To", 80e6),
    "L02": ("Lune Fire", 60e6),
    "L03": ("Lune En", 90e6),
    "L04": ("Lune Fem", 50e6),
    "L05": ("Lune Tre", 70e6),
}
REKKEN = ["L03", "L01", "L05", "L02", "L04"]
KNAPPEN = '<button type="submit" name="valg" value="legg-til" class="knapp">Legg til i lista</button>'
SIDEN = "/ferdig-liste?bransje=Telekom"
LEGG_TIL = {"bransje": "Telekom", "valg": "legg-til"}


def _telekom(monkeypatch, koder=REKKEN, ogsaa=()):
    """Børslista med de fem, målingene, og Telekom som bransjen med koder og ogsaa."""
    base = lagring_sqlite.BASE_STI
    t = aapne_base(base)
    try:
        with t:
            t.executemany(
                "INSERT INTO boersliste (kode, navn) VALUES (?, ?)",
                [(k, n) for k, (n, _) in FEM.items()] + [(k, k) for k in ogsaa],
            )
    finally:
        t.close()
    maal(base, [(k, FEM[k][1]) for k in sorted(koder)])
    monkeypatch.setattr(ferdige_lister, "BRANSJE", dict.fromkeys([*koder, *ogsaa], "Telekom"))


def _les(sql: str) -> list[tuple]:
    t = aapne_base(lagring_sqlite.BASE_STI)
    try:
        return [tuple(r) for r in t.execute(sql)]
    finally:
        t.close()


def _oenskene() -> list[tuple]:
    return _les("SELECT id, handling, symbol, navn, sektor, laget, tatt_i_bruk, avvist, par FROM oenske ORDER BY id")


def _nye(foer: list[tuple]) -> list[str]:
    return [r[2] for r in _oenskene()[len(foer) :]]


def _i_lista() -> list[str]:
    return [s for (s,) in _les("SELECT symbol FROM aksje WHERE ut IS NULL ORDER BY rowid")]


def _oensk(*handlinger) -> None:
    """handlinger: («folg», kode), («fjern», kode) eller («bytt», kode, ut)."""
    l = lager(lagring_sqlite.BASE_STI)
    try:
        for hva, kode, *ut in handlinger:
            if hva == "fjern":
                l.fjern(kode)
            else:
                l.folg(kode, "Kraft", bytt_ut=ut[0] if ut else None)
    finally:
        l._t.close()


def _side(k, adresse=SIDEN) -> str:
    svar = k.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.data.decode("utf-8")


def _teksten(side: str) -> str:
    """Seksjonen «Er du sikker?» som ren tekst."""
    seksjonen = side.split('<section class="bekreft ferdig-bekreft"', 1)[1].split("</section>", 1)[0]
    seksjonen = re.sub(r"<svg.*?</svg>", "", seksjonen, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", seksjonen)).split())


def _staar_i_bransjelista(side: str, symbol: str) -> bool:
    """Om aksjen er i bransjelista og følges, og ikke er en av dem som fjernes."""
    return bool(re.search(rf'<li class="blir-staaende">(?:(?!</li>).)*<span class="linje">{symbol}</span>', side, re.S))


class TestKnappen:
    def test_bare_paa_bransjelistene(self, klient, monkeypatch):  # noqa: F811
        """T1 (L1): ville feilet hvis knappen manglet på en bransjeliste, ikke
        sto mellom «Avbryt» og «Bytt hele lista», eller sto på «De 18 mest
        omsatte»."""
        _telekom(monkeypatch)
        skjema = _side(klient).split('action="/ferdig-liste"', 1)[1].split("</form>", 1)[0]
        assert skjema.count(KNAPPEN) == 1
        assert skjema.index(">Avbryt<") < skjema.index(KNAPPEN) < skjema.index(">Bytt hele lista<")
        assert "Legg til i lista" not in _side(klient, "/ferdig-liste?liste=mest-omsatte")

    @pytest.mark.parametrize(
        "skjema",
        [
            {"liste": "mest-omsatte", "valg": "legg-til"},
            {"liste": "mest-omsatte", "bransje": "Telekom", "valg": "legg-til"},
            {"bransje": "Telekom", "valg": "tull"},
            {"bransje": "Helse", "valg": "legg-til"},
        ],
    )
    def test_skjemaet_godtar_bare_en_bransjeliste(self, klient, monkeypatch, skjema):  # noqa: F811
        """T2 (L1): ville feilet hvis «De 18 mest omsatte» kunne legges til
        utenom siden, eller et ukjent valg byttet hele lista."""
        _telekom(monkeypatch)
        _oensk(("folg", "NYA"))
        foer = _oenskene()
        assert klient.post("/ferdig-liste", data=skjema).status_code == 400
        assert _oenskene() == foer

    def test_borte_med_full_liste(self, klient, monkeypatch):  # noqa: F811
        """T7 (L4): ville feilet hvis knappen eller teksten sto når lista er
        full med ønskene som venter."""
        _telekom(monkeypatch)
        assert "Legg til i lista" in _side(klient)
        _oensk(("folg", "NYA"), ("folg", "NYB"), ("folg", "NYC"))
        side = _side(klient)
        assert "Legg til i lista" not in side and "får ikke plass" not in side
        assert ">Bytt hele lista</button>" in side

    def test_borte_naar_alle_foelges_eller_venter(self, klient, monkeypatch):  # noqa: F811
        """T7 (L4): ville feilet hvis knappen sto når alle i bransjelista er i
        lista eller venter på å følges."""
        i_lista = _i_lista()[0]
        _telekom(monkeypatch, ["L01"], ogsaa=[i_lista])
        side = _side(klient)
        assert "Legg til i lista" in side and _staar_i_bransjelista(side, i_lista)
        _oensk(("folg", "L01"))
        assert "Legg til i lista" not in _side(klient)

    def test_i_demoen(self, demoklient):  # noqa: F811
        """T16 (L4): ville feilet hvis knappen sto i demoen, som følger 18 av
        18, så bildene viste noe annet, eller ikke kom når en aksje venter på
        å fjernes."""
        k, _ = demoklient
        adressene = sorted(
            set(html.unescape(a) for a in re.findall(r'href="(/ferdig-liste\?bransje=[^"]+)"', _side(k, "/min-liste")))
        )
        assert len(adressene) == 13
        assert not [a for a in adressene if KNAPPEN in _side(k, a)]
        _oensk(("fjern", _i_lista()[0]))
        assert [a for a in adressene if KNAPPEN in _side(k, a)]


class TestTekstene:
    @pytest.mark.parametrize(
        ("koder", "navnene"),
        [
            (["L01"], "1: Lune To."),
            (["L01", "L03"], "2: Lune En og Lune To."),
            (["L01", "L03", "L05"], "3: Lune En, Lune To og Lune Tre."),
        ],
    )
    def test_navnene(self, klient, monkeypatch, koder, navnene):  # noqa: F811
        """T8 (L5): ville feilet hvis antallet eller navnene var feil, eller
        siden sa at noen ikke får plass når alle får det."""
        _telekom(monkeypatch, koder)
        tekst = _teksten(_side(klient))
        assert f"«Legg til i lista» beholder aksjene du har, og legger til {navnene} Avbryt" in tekst, tekst
        assert "får ikke plass" not in tekst

    def test_noen_faar_ikke_plass(self, klient, monkeypatch):  # noqa: F811
        """T8 (L5): ville feilet hvis siden ikke sa hvor mange som ikke får plass."""
        _telekom(monkeypatch)
        assert (
            "«Legg til i lista» beholder aksjene du har, og legger til 3: Lune En, Lune To og Lune Tre. "
            "2 får ikke plass, fordi appen følger høyst 18. Avbryt" in _teksten(_side(klient))
        )

    def test_tallet_kommer_fra_taket(self, klient, monkeypatch):  # noqa: F811
        """T9 (L5): ville feilet hvis 18 sto skrevet inn i teksten eller i
        utregningen."""
        _telekom(monkeypatch)
        monkeypatch.setattr(valg, "TAK", 16)
        assert "legger til 1: Lune En. 4 får ikke plass, fordi appen følger høyst 16." in _teksten(_side(klient))

    def test_innledningen(self, klient, monkeypatch):  # noqa: F811
        """T17 (svar 1a): ville feilet hvis innledningen sa at lista blir
        byttet uansett når siden har to valg, eller var endret uten knappen."""
        _telekom(monkeypatch, ["L01", "L03"])
        _oensk(("folg", "NYA"))
        assert (
            "«Bytt hele lista» gjør lista di til de 2 mest omsatte aksjene i Telekom ved neste henting: 2 kommer inn og "
            "15 fjernes. Ønskene som venter, forsvinner." in _teksten(_side(klient))
        )
        _oensk(("folg", "NYB"), ("folg", "NYC"))
        tekst = _teksten(_side(klient))
        assert "Lista di blir de 2 mest omsatte aksjene i Telekom ved neste henting: 2 kommer inn" in tekst
        assert "gjør lista di til" not in tekst

    def test_innledningen_med_en_aksje(self, klient, monkeypatch):  # noqa: F811
        """T17 (svar 1a): ville feilet hvis det sto «de 1 mest omsatte»."""
        _telekom(monkeypatch, ["L01"])
        tekst = _teksten(_side(klient))
        assert "«Bytt hele lista» gjør lista di til den mest omsatte aksjen i Telekom ved neste henting:" in tekst

    def test_naar_noen_venter_paa_aa_fjernes(self, klient, monkeypatch):  # noqa: F811
        """ECH1 i gjennomgangen (L5, svar 1a): ville feilet hvis siden bare sa
        at aksjene du har, beholdes, når en av dem fjernes, eller setningen
        sto når ingen venter på å fjernes."""
        setningen = "Aksjer som venter på å fjernes, fjernes fortsatt."
        _telekom(monkeypatch)
        _oensk(("folg", "NYA"))
        assert setningen not in _side(klient)
        _oensk(("fjern", _i_lista()[0]))
        assert (
            "legger til 3: Lune En, Lune To og Lune Tre. 2 får ikke plass, fordi appen følger høyst 18. "
            f"{setningen} Avbryt" in _teksten(_side(klient))
        )
        assert setningen not in _side(klient, "/ferdig-liste?liste=mest-omsatte")

    def test_demoboksen(self, demoklient):  # noqa: F811
        """AK1 i gjennomgangen (svar 3a): ville feilet hvis demoen sa at lista
        «byttes» når siden har to valg, eller sa «endres» når den har ett."""
        k, _ = demoklient
        endres = "I den ekte versjonen endres den ved neste henting etter kl. 22."
        byttes = "I den ekte versjonen byttes den ved neste henting etter kl. 22."
        side = "/ferdig-liste?bransje=Eiendom"
        tekst = _teksten(_side(k, side))
        assert "Legg til i lista" not in tekst and byttes in tekst and endres not in tekst
        _oensk(("fjern", _i_lista()[0]))
        tekst = _teksten(_side(k, side))
        assert "Legg til i lista" in tekst and endres in tekst and byttes not in tekst
        tekst = _teksten(_side(k, "/ferdig-liste?liste=mest-omsatte"))
        assert byttes in tekst and endres not in tekst


class TestSkrivingen:
    def test_de_mest_omsatte_foerst(self, klient, monkeypatch):  # noqa: F811
        """T3 og T11 (L2, L7): ville feilet hvis alfabetet eller plassen i
        basen avgjorde, eller siden og skrivingen regnet ulikt."""
        _telekom(monkeypatch)
        assert len(_i_lista()) == 15
        paa_siden = re.search(r"legger til 3: ([^.]+)\.", _teksten(_side(klient)))[1]
        svar = klient.post("/ferdig-liste", data=LEGG_TIL)
        assert svar.status_code == 303 and svar.headers["Location"] == "/min-liste#din-egen-liste"
        nye = _oenskene()
        assert [(r[1], r[2], r[4]) for r in nye] == [("folg", s, "Telekom") for s in REKKEN[:3]]
        assert re.split(r", | og ", paa_siden) == [r[3] for r in nye]

    @pytest.mark.parametrize(
        ("foelg", "fjern", "plasser"), [(["NYA", "NYB"], 0, 1), ([], 2, 5), (["NYA", "NYB", "NYC"], 1, 1)]
    )
    def test_oenskene_som_venter_teller(self, klient, monkeypatch, foelg, fjern, plasser):  # noqa: F811
        """T4 (L2): ville feilet hvis plassene ble regnet av lista nå, uten
        ønskene som venter, begge veier."""
        _telekom(monkeypatch)
        _oensk(*[("fjern", s) for s in _i_lista()[:fjern]], *[("folg", s) for s in foelg])
        foer = _oenskene()
        klient.post("/ferdig-liste", data=LEGG_TIL)
        assert _nye(foer) == REKKEN[:plasser]

    def test_lista_og_oenskene_staar(self, klient, monkeypatch):  # noqa: F811
        """T5 (L3): ville feilet hvis en aksje ble fjernet, eller ønskene som
        venter, ble slettet eller endret, som i «Bytt hele lista»."""
        _telekom(monkeypatch)
        en, to, *_ = lista = _i_lista()
        _oensk(("bytt", "NYA", en), ("fjern", to), ("folg", "NYB"))
        foer = _oenskene()
        assert len(foer) == 4
        klient.post("/ferdig-liste", data=LEGG_TIL)
        etter = _oenskene()
        assert etter[:4] == foer and len(etter) > 4
        assert {r[1] for r in etter[4:]} == {"folg"} and _i_lista() == lista

    def test_en_som_venter_paa_aa_fjernes(self, klient, monkeypatch):  # noqa: F811
        """T6 (L3): ville feilet hvis en aksje i bransjen ble både fjernet og
        fulgt, eller telt blant dem som ikke får plass."""
        ut = _i_lista()[0]
        _telekom(monkeypatch, ["L01"], ogsaa=[ut])
        maal(lagring_sqlite.BASE_STI, [(ut, 99e6)])
        _oensk(("fjern", ut))
        foer = _oenskene()
        side = _side(klient)
        assert _staar_i_bransjelista(side, ut)
        tekst = _teksten(side)
        assert "legger til 1: Lune To." in tekst and "får ikke plass" not in tekst
        klient.post("/ferdig-liste", data=LEGG_TIL)
        assert _nye(foer) == ["L01"]

    def test_siden_skriver_ikke(self, klient, monkeypatch):  # noqa: F811
        """T10 (L6): ville feilet hvis et ønske ble skrevet før svaret."""
        _telekom(monkeypatch)
        foer = lagring_sqlite.BASE_STI.read_bytes()
        _side(klient)
        assert lagring_sqlite.BASE_STI.read_bytes() == foer

    def test_lista_ble_full_i_mellomtiden(self, klient, monkeypatch):  # noqa: F811
        """T12 (L7): ville feilet hvis lista fikk 19, eller brukeren fikk en
        feilside. Min liste sier at lista er full (ECH2, gruppens svar kl. 16:56, 2a)."""
        _telekom(monkeypatch)
        assert KNAPPEN in _side(klient)
        _oensk(("folg", "NYA"), ("folg", "NYB"), ("folg", "NYC"))
        foer = _oenskene()
        svar = klient.post("/ferdig-liste", data=LEGG_TIL)
        assert svar.status_code == 303 and svar.headers["Location"] == "/min-liste#din-egen-liste"
        assert _oenskene() == foer
        assert html.escape(valg.FULL) in _side(klient, "/min-liste") or valg.FULL in _side(klient, "/min-liste")

    def test_skjemaet_sendt_to_ganger(self, klient, monkeypatch):  # noqa: F811
        """ECH2 i gjennomgangen (L7, svar 2a): ville feilet hvis et
        dobbeltklikk ga flere ønsker, eller sendte brukeren tilbake til «Er du
        sikker?», der bare «Bytt hele lista» sto igjen."""
        _telekom(monkeypatch)
        foerste = klient.post("/ferdig-liste", data=LEGG_TIL)
        oenskene = _oenskene()
        andre = klient.post("/ferdig-liste", data=LEGG_TIL)
        assert foerste.headers["Location"] == andre.headers["Location"] == "/min-liste#din-egen-liste"
        assert len(oenskene) == 3 and _oenskene() == oenskene

    def test_en_bransje_med_oe(self, klient, monkeypatch):  # noqa: F811
        """TH3 i gjennomgangen (L7): ville feilet hvis en bransje med ø ikke fikk
        knappen, eller ikke kunne legges til fra skjemaet."""
        _telekom(monkeypatch)
        monkeypatch.setattr(ferdige_lister, "BRANSJE", dict.fromkeys(REKKEN, "Sjømat"))
        assert KNAPPEN in _side(klient, "/ferdig-liste?bransje=Sj%C3%B8mat")
        assert klient.post("/ferdig-liste", data={"bransje": "Sjømat", "valg": "legg-til"}).status_code == 303
        assert [(r[2], r[4]) for r in _oenskene()] == [(s, "Sjømat") for s in REKKEN[:3]]

    def test_lista_er_over_taket(self, klient, monkeypatch):  # noqa: F811
        """TH2 i gjennomgangen (L2, L4): ville feilet hvis færre enn null
        plasser ble regnet som plass til noen."""
        _telekom(monkeypatch)
        monkeypatch.setattr(valg, "TAK", 13)
        assert "Legg til i lista" not in _side(klient)
        klient.post("/ferdig-liste", data=LEGG_TIL)
        assert _oenskene() == []

    def test_taket_regnes_inne_i_laasen(self, klient, monkeypatch):  # noqa: F811
        """TH1 i gjennomgangen (L7): ville feilet hvis plassene ble regnet før
        skrivelåsen var tatt, så to forespørsler samtidig kunne gi 19."""
        _telekom(monkeypatch)
        l = lager(lagring_sqlite.BASE_STI)
        regn, laast = l.som_faar_plass, []

        def med_laasen(aksjer):
            laast.append(l._t.in_transaction)
            return regn(aksjer)

        monkeypatch.setattr(l, "som_faar_plass", med_laasen)
        try:
            assert l.legg_til_liste([("L03", "Telekom")]) == 1
        finally:
            l._t.close()
        assert laast == [True]

    @pytest.mark.parametrize("aksjer", [[("L03", "Telekom"), ("BORTE", "Telekom")], [("L03", "Telekom"), ("L01", "X")]])
    def test_en_feil_midtveis(self, klient, monkeypatch, aksjer):  # noqa: F811
        """T13 (L7): ville feilet hvis den første ble lagt til når den neste
        ikke står i børslista eller har en ukjent bransje."""
        _telekom(monkeypatch)
        _oensk(("folg", "NYA"))
        foer = _oenskene()
        l = lager(lagring_sqlite.BASE_STI)
        try:
            with pytest.raises(UgyldigValg):
                l.legg_til_liste(aksjer)
        finally:
            l._t.close()
        assert _oenskene() == foer


class TestEtterpaa:
    def test_angre_for_hver_og_ingen_stjerne(self, klient, monkeypatch):  # noqa: F811
        """T14 (L8): ville feilet hvis de nye måtte angres samlet, eller fikk
        stjerne i Min liste."""
        _telekom(monkeypatch)
        stjernene = _les("SELECT symbol FROM min_liste ORDER BY symbol")
        klient.post("/ferdig-liste", data=LEGG_TIL)
        assert _les("SELECT symbol FROM min_liste ORDER BY symbol") == stjernene
        # «Dine egne aksjer» i Markedsoversikt, der ønskene etter «Bytt hele lista» også står.
        side = _side(klient, "/")
        idene = {r[2]: r[0] for r in _oenskene()}
        for symbol in REKKEN[:3]:
            assert re.search(rf'name="id" value="{idene[symbol]}"', side), symbol
        assert klient.post("/angre", data={"id": idene["L01"]}).status_code == 303
        assert [r[2] for r in _oenskene()] == ["L03", "L05"]

    def test_en_gammel_stjerne_foelger_ikke_med(self, klient, monkeypatch):  # noqa: F811
        """ECH4 i gjennomgangen (L8): ville feilet hvis stjernen fra et avvist
        ønske om å følge aksjen fulgte med, som den ikke gjør i «Bytt hele
        lista»."""
        _telekom(monkeypatch)
        _oensk(("folg", "L03"))
        t = aapne_base(lagring_sqlite.BASE_STI)
        try:
            with t:
                t.execute("UPDATE oenske SET avvist = '2026-09-22: prøvd'")
        finally:
            t.close()
        assert ("L03",) in _les("SELECT symbol FROM min_liste")
        klient.post("/ferdig-liste", data=LEGG_TIL)
        assert "L03" in [r[2] for r in _oenskene() if r[7] is None]
        assert ("L03",) not in _les("SELECT symbol FROM min_liste")

    def test_hentingen_tar_dem_i_bruk(self, klient, monkeypatch):  # noqa: F811
        """T15 (L2, L3): ville feilet hvis hentingen avviste en av de nye, tok
        ut en aksje ingen ba om, eller lista fikk mer enn 18."""
        _telekom(monkeypatch)
        lista = _i_lista()
        _oensk(("fjern", lista[0]), ("folg", "NYA"))
        klient.post("/ferdig-liste", data=LEGG_TIL)
        t = aapne_base(lagring_sqlite.BASE_STI)
        try:
            valg.ta_i_bruk(t, date(2026, 9, 23))
        finally:
            t.close()
        assert set(_i_lista()) == {*lista[1:], "NYA", *REKKEN[:3]} and len(_i_lista()) == TAK
        assert not [r for r in _oenskene() if r[7] is not None]
