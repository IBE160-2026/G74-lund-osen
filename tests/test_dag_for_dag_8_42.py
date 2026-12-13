"""Story 8.42, del A og B: «Signalet dag for dag» og datovalget
(spec-8-42-dag-for-dag-og-ordlista.md, gruppens svar 10.12 kl. 20:05).

Testene bruker demoen og to testbaser uten demomerket (tmp_path, regel 22):
demoens kurser (ekte, fra test_omvisningen_8_37c), og basen fra
test_historikken.py med kurser fra desember 2025 og en rad med vurdering
05.01.2026 i tillegg. Første dag med signal regnes av basen, ikke skrevet i
testen. Ingen test gjør nettkall (AD-8). At dagen vises med en gang etter et
valg i kalenderen, prøves i nettleseren i test_dag_for_dag_8_42_nettleser.py.
"""

import re
import sqlite3
from datetime import date, timedelta
from pathlib import Path

import pytest

import boersdag
import lagring_sqlite
from hjelpetekster import hjelpetekster
from test_historikken import SYMBOL, _skriv_rad, _vurdering, base, fast_klokke  # noqa: F401
from test_historikken import klient as historikk_klient  # noqa: F401
from test_omvisningen_8_37c import _klient, demomal, ekte, ektemal, klient, tekst  # noqa: F401
from vurderingsdata import Grunn

ROT = Path(__file__).resolve().parents[1]

LINJA = re.compile(
    r"Signalet regnes fra (\S+)\. Kursene før brukes til snittet\. Lengre historikk krever en betalt konto hos "
    r"EODHD og en børskalender for årene før (\d{4})\. Det er ikke med i denne versjonen\."
)
# Story 8.44 (AK33, gruppens svar 11.12 kl. 20:46 på spørsmål 23): grunnen
# til at dagen er regnet i ettertid.
ETTERTID = (
    "Stiplet ramme og «i ettertid»: appen skrev ingen vurdering den kvelden, fordi kursene ikke ble hentet da "
    "(før appen begynte å hente, før aksjen kom med i lista, eller en kveld uten henting). Signalet er regnet "
    "senere fra kursene, med regelen slik den er nå. Slike dager har ingen KI-tekst."
)


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    """Klienten for demoen eller for demoens kurser uten demomerket."""
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


@pytest.fixture
def januar(base):  # noqa: F811
    """Basen fra test_historikken med en vurdering 05.01.2026 for EQNR, så
    kursene er fra desember 2025 og signalet fra januar 2026."""
    tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
    try:
        _skriv_rad(tilkobling, SYMBOL, date(2026, 1, 5), _vurdering(1, 0, 0))
    finally:
        tilkobling.close()


def _sti(klient) -> Path:  # noqa: F811
    """Basen klienten leser: demobasen eller den ekte i tmp_path."""
    import app as app_modul

    return Path(app_modul.demo_sti() if app_modul.demo_paa() else lagring_sqlite.BASE_STI)


def _foerste_signal(klient, symbol: str | None = None) -> date:  # noqa: F811
    """Første dag med en rad med vurdering, kveld eller i ettertid, regnet av basen."""
    tilkobling = sqlite3.connect(_sti(klient))
    try:
        sql = "SELECT MIN(dato) FROM vurdering WHERE grunn IS NULL"
        verdi = tilkobling.execute(sql + (" AND symbol = ?" if symbol else ""), (symbol,) if symbol else ()).fetchone()
    finally:
        tilkobling.close()
    return date.fromisoformat(verdi[0])


def _side(klient, adresse: str) -> str:  # noqa: F811
    svar = klient.get(adresse)
    assert svar.status_code == 200, (adresse, svar.status_code)
    return svar.get_data(as_text=True)


def _delen(html: str) -> str:
    return html.split('<section class="historikk"', 1)[1].split("</section>", 1)[0]


def _forklaringen(delen: str) -> str:
    treff = re.search(r'<ul class="dagforklaring"[^>]*>(.*?)</ul>', delen, re.DOTALL)
    assert treff, "forklaringen over kalenderen mangler"
    return treff.group(1)


def _kalenderen(delen: str) -> str:
    return delen.split('<ol class="uker">', 1)[1]


def _piler(delen: str) -> list[str]:
    nav = delen.split('<nav class="maanedspiler"', 1)[1].split("</nav>", 1)[0]
    return re.findall(r'<a class="pil" href="[^"]+">([^<]+)</a>', nav)


def _maaned(dag: date) -> str:
    return f"{dag:%Y-%m}"


def _boersdag_foer(dag: date) -> date:
    d = dag - timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


# --- A. «Signalet dag for dag» ---------------------------------------------------


# Merkene i kalenderen: (mønster i HTML, navnet i feilmeldingen).
MERKENE = (
    (r'class="retningspille opp"', "Positiv"),
    (r'class="retningspille ned"', "Negativ"),
    (r'class="retningspille blandet"', "Blandet"),
    (r'class="retningspille ingen"', "Ingen"),
    (r'class="sjekk brikke pluss"', "brikke +1"),
    (r'class="sjekk brikke null"', "brikke 0"),
    (r'class="sjekk brikke minus"', "brikke -1"),
    (r'class="pille tre-av-tre"', "3 av 3"),
    (r'class="pille to-av-tre"', "2 av 3"),
    (r'class="styrketall"', "1 av 3"),
    (r'class="ettertid-merke"', "i ettertid"),
    (r'class="tilstand"', "– grunnen"),
)


class TestAK1Forklaringen:
    def test_hvert_merke_i_kalenderen_er_forklart(self, versjon):
        """Ville feilet uten forklaringen over kalenderen, eller hvis et merke
        som står i en dag i kalenderen, ikke sto i forklaringen med samme klasse."""
        foerste = _foerste_signal(versjon, "BRFE")
        sett = set()
        for maaned in (_maaned(foerste), "2026-09", "2026-10"):
            delen = _delen(_side(versjon, f"/aksje/BRFE?maaned={maaned}"))
            forklaring, kalender = _forklaringen(delen), _kalenderen(delen)
            for moenster, navn in MERKENE:
                if re.search(moenster, kalender):
                    sett.add(navn)
                    assert re.search(moenster, forklaring), (maaned, navn)
            # Gjennomgangen 11.12 (L7, BL14): teksten etter «–», ikke bare klassen.
            tekstene = [tekst(t) for t in re.findall(r'<span class="tilstand">(.*?)</span>', forklaring, re.DOTALL)]
            for t in re.findall(r'<span class="tilstand">(.*?)</span>', kalender, re.DOTALL):
                assert tekst(t) in tekstene, (maaned, tekst(t))
            for klasse in ("alle", "ettertid"):
                if re.search(rf'<li class="dag[^"]*\b{klasse}\b', kalender):
                    sett.add(klasse)
                    assert re.search(rf'class="dagproeve[^"]*\b{klasse}\b', forklaring), (maaned, klasse)
        assert {"i ettertid", "ettertid", "– grunnen"} <= sett, sett

    def test_alle_merkene_staar_i_forklaringen(self, versjon):
        """Ville feilet hvis forklaringen manglet et merke, også et som ikke
        står i måneden som vises."""
        forklaring = _forklaringen(_delen(_side(versjon, "/aksje/BRFE")))
        for moenster, navn in MERKENE:
            assert re.search(moenster, forklaring), navn
        for klasse in ("alle", "ettertid"):
            assert re.search(rf'class="dagproeve[^"]*\b{klasse}\b', forklaring), klasse

    def test_setningene(self, versjon):
        """Ville feilet hvis setningen fra del 1 ikke sto ordrett, eller
        forklaringen av den gule streken ikke var forslaget i spørsmål 9."""
        forklaring = tekst(_forklaringen(_delen(_side(versjon, "/aksje/BRFE"))))
        assert ETTERTID in forklaring
        assert "Gul strek i kanten: 3 av 3 den dagen." in forklaring

    def test_ingen_merker_skrevet_som_tekst(self, versjon):
        """Ville feilet hvis en brikke eller en retning var skrevet som tekst
        i forklaringen, ikke laget av makroene i _brikker.html."""
        forklaring = _forklaringen(_delen(_side(versjon, "/aksje/BRFE")))
        uten_merker = re.sub(
            r'<span class="(?:sjekk brikke|retningspille|pille|styrketall|ettertid-merke|tilstand)[^"]*">.*?</span>'
            r"(?:</span>)?",
            "",
            forklaring,
            flags=re.DOTALL,
        )
        rest = tekst(uten_merker)
        assert not re.search(r"\b[TBI] [+-]?[01]\b", rest), rest
        assert not re.search(r"[↑↓↔]", rest), rest

    def test_mellom_linja_om_3_av_3_og_pilene(self, versjon):
        """Ville feilet hvis forklaringen sto et annet sted enn over pilene."""
        delen = _delen(_side(versjon, "/aksje/BRFE"))
        assert delen.index('class="alle-sjekkene-aaret"') < delen.index('class="dagforklaring"')
        assert delen.index('class="dagforklaring"') < delen.index('class="maanedspiler"')


class TestAK2Pilene:
    def test_ingen_pil_bakover_i_foerste_maaned_med_signal(self, versjon):
        """Ville feilet med «‹» i første måned med signal (i demoen mars 2026),
        som før, når pilene gikk så langt kursserien går."""
        foerste = _foerste_signal(versjon, "BRFE")
        delen = _delen(_side(versjon, f"/aksje/BRFE?maaned={_maaned(foerste)}"))
        piler = _piler(delen)
        assert not any(p.startswith("‹") for p in piler), piler
        assert any(p.endswith("›") for p in piler), piler

    def test_pil_bakover_til_foerste_maaned_med_signal(self, versjon):
        """Ville feilet hvis pila måneden etter ikke gikk til første måned med signal."""
        foerste = _foerste_signal(versjon, "BRFE").replace(day=1)
        neste = (foerste + timedelta(days=32)).replace(day=1)
        piler = _piler(_delen(_side(versjon, f"/aksje/BRFE?maaned={_maaned(neste)}")))
        assert piler[0].startswith("‹") and _maaned(foerste) != _maaned(neste), piler

    def test_den_ekte_med_kurser_fra_desember(self, historikk_klient, januar):  # noqa: F811
        """Ville feilet med «‹ desember 2025» i januar, når signalet er fra januar."""
        foerste = _foerste_signal(historikk_klient, SYMBOL)
        assert foerste.month == 1
        delen = _delen(_side(historikk_klient, f"/aksje/{SYMBOL}?maaned={_maaned(foerste)}"))
        assert _piler(delen) == ["februar 2026 ›"]

    def test_en_aksje_uten_vurdering_har_pilene_som_foer(self, klient):  # noqa: F811
        """Spørsmål 7: ville feilet hvis pilene forsvant for en aksje uten en
        eneste vurdering (Varde Systemer i demoen), eller linja sto der."""
        side = _side(klient, "/aksje/VRDS")
        delen = _delen(side)
        assert any(p.startswith("‹") for p in _piler(delen))
        assert not LINJA.search(tekst(delen))


class TestAK3Linja:
    def test_linja_i_foerste_maaned_og_foer(self, versjon):
        """Ville feilet uten linja i første måned med signal og i en måned før,
        eller med linja i en måned etter."""
        foerste = _foerste_signal(versjon, "BRFE")
        for maaned, med in (
            (_maaned(foerste), True),
            (_maaned(foerste.replace(day=1) - timedelta(days=1)), True),
            (_maaned((foerste.replace(day=1) + timedelta(days=32)).replace(day=1)), False),
        ):
            treff = LINJA.search(tekst(_delen(_side(versjon, f"/aksje/BRFE?maaned={maaned}"))))
            assert bool(treff) is med, maaned
            if treff:
                assert treff.group(1) in (f"{foerste:%d.%m}", f"{foerste:%d.%m.%Y}")
                assert treff.group(2) == str(boersdag.FOERSTE_AAR)

    def test_linja_under_pilene(self, versjon):
        """Spørsmål 5: ville feilet hvis linja sto et annet sted enn under pilene."""
        foerste = _foerste_signal(versjon, "BRFE")
        delen = _delen(_side(versjon, f"/aksje/BRFE?maaned={_maaned(foerste)}"))
        assert delen.index("</nav>") < delen.index('class="grensen-bakover"') < delen.index('<ol class="uker">')

    def test_aaret_og_datoen_leses(self, historikk_klient, januar, monkeypatch):  # noqa: F811
        """Ville feilet hvis året eller datoen var skrevet inn: testen bytter
        FOERSTE_AAR og første rad i basen, og linja følger."""
        side = tekst(_delen(_side(historikk_klient, f"/aksje/{SYMBOL}?maaned=2026-01")))
        assert LINJA.search(side).groups() == ("05.01", "2026")
        monkeypatch.setattr(boersdag, "FOERSTE_AAR", 2031)
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        try:
            _skriv_rad(tilkobling, SYMBOL, date(2025, 12, 15), _vurdering(0, 1, 0))
        finally:
            tilkobling.close()
        side = tekst(_delen(_side(historikk_klient, f"/aksje/{SYMBOL}?maaned=2025-12")))
        assert LINJA.search(side).groups() == ("15.12.2025", "2031")


class TestAK4IngentingFjernes:
    def test_radene_staar_og_maaneden_foer_vises(self, versjon):
        """Spørsmål 6: ville feilet hvis en rad i kurs eller vurdering var
        borte etter at siden var vist, eller en måned før første signal ga en
        feilside eller en beskjed i stedet for måneden."""

        def antall():
            tilkobling = sqlite3.connect(_sti(versjon))
            try:
                return tuple(
                    tilkobling.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("kurs", "vurdering")
                )
            finally:
                tilkobling.close()

        foer = antall()
        foerste = _foerste_signal(versjon, "BRFE")
        tidligere = foerste.replace(day=1) - timedelta(days=1)
        delen = _delen(_side(versjon, f"/aksje/BRFE?maaned={_maaned(tidligere)}"))
        assert "periodebeskjed" not in delen
        assert re.search(r'<li class="dag[^"]*">', _kalenderen(delen))
        assert antall() == foer


# --- B. Datovalget ----------------------------------------------------------------


def _fire(symbol: str = "BRFE") -> dict[str, str]:
    return {
        "oversikten": "/?periode=velg&dag={}",
        "min liste": "/min-liste?periode=velg&dag={}",
        "børsometer": "/boersometer?dag={}",
        "aksjesiden": f"/aksje/{symbol}?periode=velg&dag={{}}",
    }


def _uten_kalenderen(html: str) -> str:
    """Siden uten «Signalet dag for dag», der linja står etter AK3."""
    if '<section class="historikk"' not in html:
        return html
    foer, rest = html.split('<section class="historikk"', 1)
    return foer + rest.split("</section>", 1)[1]


class TestAK5EnDagFoerSignalet:
    @pytest.mark.parametrize("side", list(_fire()))
    def test_linja_ved_en_dag_foer_og_ikke_etter(self, versjon, side):
        """Ville feilet hvis en av de fire sidene ikke hadde linja ved en dag
        før første signal, eller hadde den ved en dag etter."""
        foerste = _foerste_signal(versjon, "BRFE" if side == "aksjesiden" else None)
        foer = _boersdag_foer(_boersdag_foer(foerste))
        etter = foerste + timedelta(days=7)
        adresse = _fire()[side]
        treff = LINJA.search(tekst(_uten_kalenderen(_side(versjon, adresse.format(foer.isoformat())))))
        assert treff, (side, foer)
        assert treff.group(1) in (f"{foerste:%d.%m}", f"{foerste:%d.%m.%Y}")
        assert not LINJA.search(tekst(_uten_kalenderen(_side(versjon, adresse.format(etter.isoformat()))))), side

    def test_den_ekte_med_kurser_fra_desember(self, historikk_klient, januar):  # noqa: F811
        """Ville feilet uten linja på oversikten for en dag i desember 2025,
        før første signal 05.01.2026."""
        side = _side(historikk_klient, "/?periode=velg&dag=2025-12-15")
        assert LINJA.search(tekst(side)).group(1) == "05.01"
        assert "ikke vurdert" in tekst(side) or "utenfor børskalenderen" in tekst(side)
        side = _side(historikk_klient, f"/aksje/{SYMBOL}?periode=velg&dag=2025-12-15")
        assert LINJA.search(tekst(_uten_kalenderen(side))).group(1) == "05.01"

    def test_paa_aksjesiden_i_linja_oeverst(self, versjon):
        """Spørsmål 5: ville feilet hvis linja på aksjesiden sto ved grafen,
        ikke i linja «Siden viser … ikke siste børsdag»."""
        foerste = _foerste_signal(versjon, "BRFE")
        side = _side(versjon, f"/aksje/BRFE?periode=velg&dag={_boersdag_foer(_boersdag_foer(foerste)).isoformat()}")
        oeverst = re.search(r'<p class="tidligere-dag"[^>]*>(.*?)</p>', side, re.DOTALL)
        assert oeverst and LINJA.search(tekst(oeverst.group(1))), "linja står ikke øverst"

    def test_linja_staar_en_gang_paa_aksjesiden(self, versjon):
        """Gjennomgangen 11.12 (L1, ECH3): ville feilet med linja både øverst
        og under pilene for en dag før første signal. Under pilene står den
        bare når linja øverst ikke står, også når pilene har bladd tilbake
        til første måned med signal fra en dag etter."""
        foerste = _foerste_signal(versjon, "BRFE")
        foer = _boersdag_foer(_boersdag_foer(foerste))
        side = _side(versjon, f"/aksje/BRFE?periode=velg&dag={foer.isoformat()}")
        assert len(LINJA.findall(tekst(side))) == 1, LINJA.findall(tekst(side))
        assert '<p class="grensen-bakover">' not in _delen(side)
        etter = foerste + timedelta(days=7)
        side = _side(versjon, f"/aksje/BRFE?periode=velg&dag={etter.isoformat()}&maaned={_maaned(foerste)}")
        assert len(LINJA.findall(tekst(side))) == 1, LINJA.findall(tekst(side))
        assert '<p class="grensen-bakover">' in _delen(side)


class TestL7TekstenEtterStreken:
    def test_hver_tekst_kalenderen_kan_vise_har_en_forklaring(self, versjon):
        """Gjennomgangen 11.12 (L7, BL14): ville feilet hvis en tekst med «–»
        som kalenderen kan vise, som «– ikke i lista», ikke hadde en rad i
        forklaringen. Tekstene leses fra markedsoversikt.py. «datoen er etter
        i dag» er ikke med, fordi en dag etter siste kurs står tom i
        kalenderen. Forklaringen har «– ikke vurdert» alltid, og de andre når
        måneden viser dem."""
        import historikk
        import markedsoversikt

        tekstene = [
            markedsoversikt.IKKE_VURDERT,
            markedsoversikt.IKKE_BOERSDAG,
            markedsoversikt.IKKE_I_LISTA,
            *markedsoversikt.GRUNNTEKST.values(),
            markedsoversikt.utenfor_kalenderen(),
        ]
        assert [t for t, _ in historikk.tekstene_etter_streken()] == tekstene
        assert all(f for _, f in historikk.tekstene_etter_streken())
        forklaring = _forklaringen(_delen(_side(versjon, "/aksje/BRFE")))
        rader = [tekst(r) for r in re.findall(r'<span class="tilstand">(.*?)</span>', forklaring, re.DOTALL)]
        assert rader[0] == f"– {markedsoversikt.IKKE_VURDERT}", rader

    def test_tekstene_i_kalenderen_med_grunnene(self, historikk_klient, base):  # noqa: F811
        """Gjennomgangen 11.12 (L7): ville feilet hvis en tekst med «–» i
        kalenderen ikke sto i forklaringen over, med samme ord. Basen fra
        test_historikken har en grunn, en manglende rad, en dag som ikke er
        børsdag og en dag utenfor børskalenderen."""
        sett = set()
        for maaned in ("2026-10", "2026-05", "2025-12"):
            delen = _delen(_side(historikk_klient, f"/aksje/{SYMBOL}?maaned={maaned}"))
            forklaring = [tekst(r) for r in re.findall(r'<span class="tilstand">(.*?)</span>', _forklaringen(delen))]
            for t in re.findall(r'<span class="tilstand">(.*?)</span>', _kalenderen(delen), re.DOTALL):
                sett.add(tekst(t))
                assert tekst(t) in forklaring, (maaned, tekst(t))
        assert len(sett) >= 4, sett

    def test_ikke_i_lista(self, historikk_klient, base):  # noqa: F811
        """Gjennomgangen 11.12 (L7): ville feilet uten raden «– ikke i
        lista» over en måned der aksjen er tatt ut av lista."""
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        try:
            with tilkobling:
                tilkobling.execute("UPDATE aksje SET ut = ? WHERE symbol = ?", ("2026-10-05", SYMBOL))
        finally:
            tilkobling.close()
        delen = _delen(_side(historikk_klient, f"/aksje/{SYMBOL}?maaned=2026-10"))
        assert "– ikke i lista" in tekst(_kalenderen(delen))
        rader = [tekst(r) for r in re.findall(r'<span class="tilstand">(.*?)</span>', _forklaringen(delen))]
        assert "– ikke i lista" in rader, rader


def _signalet_fra_som_appen(dag: date) -> date | None:
    """Gjennomgangen 11.12 (L10, ECH9): første dag med signal over de samme
    aksjene som appen (_signalet_fra): lista i dag og lista den dagen, med
    regelen fra oversikt(). En rad med grunn teller ikke."""
    tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
    try:
        verdi = tilkobling.execute(
            "SELECT MIN(v.dato) FROM vurdering v JOIN aksje a ON a.symbol = v.symbol WHERE v.grunn IS NULL "
            "AND (a.ut IS NULL OR ((a.inn IS NULL OR a.inn <= ?) AND a.ut > ?))",
            (dag.isoformat(), dag.isoformat()),
        ).fetchone()
    finally:
        tilkobling.close()
    return date.fromisoformat(verdi[0]) if verdi[0] else None


class TestL10FoersteDagMedSignal:
    """Gjennomgangen 11.12 (L10, TH1, TH2, TH3, ECH9): tilfellene testene for
    første dag med signal ikke dekket. I testbasen med demoens kurser uten
    demomerket (tmp_path, regel 22)."""

    @pytest.mark.parametrize("side", list(_fire()))
    def test_en_grunn_foer_foerste_vurdering_teller_ikke(self, ekte, side):  # noqa: F811
        """TH1: ville feilet hvis en rad med grunn før første vurdering ga
        datoen i linja."""
        foerste = _foerste_signal(ekte)
        tidlig = _boersdag_foer(_boersdag_foer(_boersdag_foer(foerste)))
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        try:
            _skriv_rad(tilkobling, "BRFE", tidlig, Grunn.SIGNAL_IKKE_REGNET)
        finally:
            tilkobling.close()
        dag = _boersdag_foer(foerste)
        treff = LINJA.search(tekst(_uten_kalenderen(_side(ekte, _fire()[side].format(dag.isoformat())))))
        assert treff and treff.group(1) == f"{foerste:%d.%m}", (side, treff and treff.group(1))

    @pytest.mark.parametrize("side", list(_fire()))
    def test_ingen_linje_paa_selve_dagen(self, ekte, side):  # noqa: F811
        """TH2: ville feilet med <= i stedet for < i _grensen_fra, så linja
        sto på første dag med signal."""
        foerste = _foerste_signal(ekte, "BRFE" if side == "aksjesiden" else None)
        adresse = _fire()[side].format(foerste.isoformat())
        assert not LINJA.search(tekst(_uten_kalenderen(_side(ekte, adresse)))), side

    def test_den_tidligste_aksjen_er_ikke_i_lista(self, ekte):  # noqa: F811
        """TH3: ville feilet hvis linja tok med en aksje som verken er i
        lista i dag eller den dagen som er valgt. Aksjen får en vurdering
        før de andre og tas ut før dagen."""
        foerste = _foerste_signal(ekte)
        tidlig = _boersdag_foer(_boersdag_foer(_boersdag_foer(_boersdag_foer(foerste))))
        dag = _boersdag_foer(foerste)
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        try:
            symbol = tilkobling.execute(
                "SELECT MIN(symbol) FROM vurdering WHERE grunn IS NULL AND dato = ?", (foerste.isoformat(),)
            ).fetchone()[0]
            _skriv_rad(tilkobling, symbol, tidlig, _vurdering(1, 0, 0))
            with tilkobling:
                tilkobling.execute(
                    "UPDATE aksje SET ut = ? WHERE symbol = ?",
                    (_boersdag_foer(_boersdag_foer(foerste)).isoformat(), symbol),
                )
        finally:
            tilkobling.close()
        ventet = _signalet_fra_som_appen(dag)
        assert ventet and ventet > tidlig, ventet
        for navn in ("oversikten", "børsometer"):
            treff = LINJA.search(tekst(_uten_kalenderen(_side(ekte, _fire()[navn].format(dag.isoformat())))))
            assert treff and treff.group(1) == f"{ventet:%d.%m}", (navn, treff and treff.group(1))

    def test_hjelperen_regner_som_appen(self, ekte):  # noqa: F811
        """ECH9: ville feilet hvis hjelperen i testen regnet over andre
        aksjer enn appen. Uten endringer i lista gir den samme dag som
        _foerste_signal, og linja på oversikten sier den."""
        foerste = _foerste_signal(ekte)
        dag = _boersdag_foer(foerste)
        assert _signalet_fra_som_appen(dag) == foerste
        treff = LINJA.search(tekst(_side(ekte, f"/?periode=velg&dag={dag.isoformat()}")))
        assert treff and treff.group(1) == f"{foerste:%d.%m}"


class TestL12FeilgrenenForFoersteSignal:
    def test_basen_kan_ikke_leses(self, versjon, monkeypatch, caplog):
        """Gjennomgangen 11.12 (L12, TH5): ville feilet hvis oversikten ga en
        feil, eller sto med linja om grensen bakover, når første dag med
        signal ikke kunne leses (_signalet_fra), eller feilen ikke ble
        logget."""
        import logging

        import app as app_modul

        foer = _boersdag_foer(_boersdag_foer(_foerste_signal(versjon))).isoformat()
        assert LINJA.search(tekst(_side(versjon, f"/?periode=velg&dag={foer}")))

        def feiler(tilkobling, symboler):
            raise sqlite3.OperationalError("database is locked")

        monkeypatch.setattr(app_modul, "foerste_signaldag", feiler)
        with caplog.at_level(logging.WARNING):
            side = _side(versjon, f"/?periode=velg&dag={foer}")
        assert not LINJA.search(tekst(side))
        assert "Første dag med signal kunne ikke leses: OperationalError: database is locked" in caplog.text


class TestL9BoersometerSomOversikten:
    def test_samme_dato_naar_en_aksje_er_tatt_ut(self, ekte):  # noqa: F811
        """Gjennomgangen 11.12 (L9, ECH4): ville feilet hvis Børsometer
        regnet første dag med signal bare over lista i dag, mens oversikten
        tar med aksjene i lista den dagen som er valgt. Testen gir en aksje
        en vurdering før de andre og tar den ut av lista etterpå."""
        foerste = _foerste_signal(ekte)
        tidlig = _boersdag_foer(_boersdag_foer(foerste))
        tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
        try:
            symbol = tilkobling.execute(
                "SELECT MIN(symbol) FROM vurdering WHERE grunn IS NULL AND dato = ?", (foerste.isoformat(),)
            ).fetchone()[0]
            _skriv_rad(tilkobling, symbol, tidlig, _vurdering(1, 0, 0))
            with tilkobling:
                ut = (foerste + timedelta(days=30)).isoformat()
                tilkobling.execute("UPDATE aksje SET ut = ? WHERE symbol = ?", (ut, symbol))
        finally:
            tilkobling.close()
        dag = _boersdag_foer(tidlig).isoformat()
        oversikten = LINJA.search(tekst(_side(ekte, f"/?periode=velg&dag={dag}")))
        boersometer = LINJA.search(tekst(_uten_kalenderen(_side(ekte, f"/boersometer?dag={dag}"))))
        assert oversikten and boersometer, (oversikten, boersometer)
        assert boersometer.group(1) == oversikten.group(1) == f"{tidlig:%d.%m}", (
            boersometer.group(1),
            oversikten.group(1),
        )


class TestAK7Hjelpetekstene:
    @pytest.mark.parametrize("noekkel", ["perioden_oversikten", "perioden_boersometeret", "perioden"])
    def test_dagen_vises_med_en_gang(self, noekkel):
        """Ville feilet hvis teksten sa at «Vis dagen» viser dagen, eller
        ikke sa at en dag valgt i datofeltet vises med en gang, eller var
        over 50 ord."""
        t = hjelpetekster()[noekkel]
        hele = f"{t.tittel} {t.ren}"
        assert "med en gang" in hele, hele
        assert not re.search(r"«Vis dagen» (viser|en dag)|med «Vis dagen» viser|datoen med «Vis dagen»", hele), hele
        assert len(re.findall(r"\w+", hele)) <= 50, len(re.findall(r"\w+", hele))
