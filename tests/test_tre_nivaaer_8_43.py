"""Story 8.43: tre nivåer for omsetning på «Følg en aksje»
(spec-8-43-tre-nivaaer.md, AK1–AK13, gruppens svar 11.12 kl. 12:15 og 12:18).

Grensen er 10 MNOK, og nivåene er «Over 32 MNOK», «10–32 MNOK» og «Under 10
MNOK», med «Ikke målt ennå» som egen knapp. Nivåene er bare visning: sjekkene,
grensene i dem og merket «Utenfor målingen» følger valg.GRENSE_MNOK som før.
Sidene leses i demoen, i en testbase med demoens kurser uten demomerket, og i
en liten testbase med fire oppdiktede aksjer, alle under tmp_path (regel 22).
Ingen nettkall (AD-8), og ingen tall fra kildene (regel 16).
"""

import html
import json
import re
import sqlite3
import subprocess
from datetime import date, datetime
from pathlib import Path

import pytest

import app as app_modul
import ferdige_lister
import hjelpetekster as ht
import lagring_sqlite
import valg
from ferdige_lister import Foelgbar, filtrer
from test_ferdige_lister import maal
from test_fetch_prices import OEYEBLIKK_22_09, kjoer_23
from test_hjelpetekster import RAADSORD, synlig_tekst
from test_omvisningen_8_37c import _klient, dataene, demomal, ekte, ektemal, klient  # noqa: F401
from test_valg import faste_bransjer, med_boersen, stier  # noqa: F401  (fiksturene)
from test_vis_meg_rundt_8_26 import NODE, _Node

ROT = Path(__file__).resolve().parents[1]
PRD = ROT / "_bmad-output" / "planning-artifacts" / "prds" / "prd-G74-lund-osen-2026-09-20"

KNAPPENE = [
    ("", "Alle"),
    ("over", "Over 32 MNOK"),
    ("mellom", "10–32 MNOK (kan følges)"),
    ("lav", "Under 10 MNOK (kan følges)"),
    ("ikke", "Ikke målt ennå"),
]
# AK7 (spørsmål 46 i 8.38): ord om hvor sikkert signalet er.
# Gjennomgangen 12.12 (L7, TH8, BL5): stammer, så «høyt», «lavere», «sikre»,
# «usikkert» og «påliteligheten» også fanges; mønsteret legger til \w*.
# Unntakene står i UNNTAKENE: «Høyst» i steg 28 i omvisningen er taket på hvor
# mange aksjer appen følger («Høyst 18 i alt»), og «høyre» i steg 29 er
# «Til høyre på hver rad». Ingen av dem sier noe om nivåene.
SIKKERHET = ("høy", "middels", "lav", "sikr", "sikker", "usikker", "pålitelig", "stole på")
UNNTAKENE = ("høyst", "høyre")


@pytest.fixture
def liten(stier, monkeypatch):  # noqa: F811
    """Testbasen fra test_valg.klient: NYA, NYC og NYD i Kraft og NYB i
    Helse, uten måling."""
    raa, base = stier
    kjoer_23(raa, base, OEYEBLIKK_22_09)
    med_boersen(base)
    monkeypatch.setattr(lagring_sqlite, "BASE_STI", base)
    monkeypatch.setattr(app_modul, "naa", lambda: datetime(2026, 9, 23, 12, 0).astimezone())
    app_modul.app.config["TESTING"] = True
    return app_modul.app.test_client()


def _side(k, adresse="/folg") -> str:
    svar = k.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.get_data(as_text=True)


def _feltet(side: str) -> str:
    return side.split('<fieldset class="omsetningsfilter">', 1)[1].split("</fieldset>", 1)[0]


def _knappene(side: str) -> list[dict]:
    """Knappene under «Målt omsetning», i rekkefølgen de står."""
    ut = []
    for m in re.finditer(
        r'<label class="valgbrikke([^"]*)"((?: data-antall="\d+")?)><input type="radio" name="omsetning" '
        r'value="([^"]*)"([^>]*)>(.*?)</label>',
        _feltet(side),
    ):
        tekst = html.unescape(re.sub(r"<[^>]+>.*", "", m[5])).strip()
        antall = re.search(r'data-antall="(\d+)"', m[2])
        ut.append(
            {
                "verdi": m[3],
                "tekst": tekst,
                "antall": int(antall[1]) if antall else None,
                "tom": "tom" in m[1].split(),
                "disabled": "disabled" in m[4],
                "checked": "checked" in m[4],
            }
        )
    return ut


def _rader(side: str, synlige: bool = True) -> list[str]:
    lista = side.split('<tbody id="foelgbare">', 1)[1].split("</tbody>", 1)[0]
    return [
        m[1].upper()
        for m in re.finditer(r'<tr class="foelgbar" data-kode="([^"]+)"[^>]*>', lista)
        if not (synlige and m[0].endswith(" hidden>"))
    ]


def _grupper(side: str) -> dict[str, str]:
    return {
        m[1].upper(): m[2]
        for m in re.finditer(r'<tr class="foelgbar" data-kode="([^"]+)"[^>]*data-omsetning="([^"]*)"', side)
    }


def _rad(side: str, kode: str) -> str:
    return side.split(f'data-kode="{kode.lower()}"', 1)[1].split("</tr>", 1)[0]


def _f(kode: str, mnok: float | None) -> Foelgbar:
    return Foelgbar(kode, kode, "Kraft", None if mnok is None else mnok * 1_000_000, date(2026, 10, 22), False)


# --- A. Filteret -------------------------------------------------------------


class TestAK1TreNivaaer:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_knappene_i_rekkefoelgen(self, request, versjon):
        """Ville feilet med fire knapper som før, feil rekkefølge, eller en
        knapp uten tall."""
        side = _side(request.getfixturevalue(versjon))
        knappene = _knappene(side)
        assert [(k["verdi"], k["tekst"]) for k in knappene] == KNAPPENE, knappene
        assert knappene[0]["antall"] is None and all(k["antall"] is not None for k in knappene[1:])

    def test_10_og_32_fra_konstantene(self, monkeypatch):
        """Ville feilet med 10 eller 32 skrevet inn i knappene eller grunnene:
        testen bytter begge og ser dem endre seg."""
        monkeypatch.setattr(valg, "GRENSE_MNOK", 40.0)
        monkeypatch.setattr(valg, "NIVAAGRENSE_MNOK", 15.0)
        assert ferdige_lister.omsetningsfilter() == (
            ("", "Alle"),
            ("over", "Over 40 MNOK"),
            ("mellom", "15–40 MNOK (kan følges)"),
            ("lav", "Under 15 MNOK (kan følges)"),
            ("ikke", "Ikke målt ennå"),
        )
        grunnene = app_modul.tomme_grunner()
        assert "«15–40 MNOK (kan følges)»" in grunnene["mellom"] and "mellom 15 og 40 MNOK" in grunnene["mellom"]
        assert "«Under 15 MNOK (kan følges)»" in grunnene["lav"] and "under 15 MNOK" in grunnene["lav"]

    def test_en_grense_med_desimaler_avvises(self, monkeypatch):
        """Spørsmål 8: grensene er hele MNOK. Ville feilet hvis 10,5 ble vist
        som «10» eller «11» i en knapp."""
        monkeypatch.setattr(valg, "NIVAAGRENSE_MNOK", 10.5)
        with pytest.raises(ValueError):
            ferdige_lister.omsetningsfilter()

    def test_en_knapp_med_0_er_graa_og_kan_ikke_trykkes(self, liten, stier):  # noqa: F811
        """Ville feilet hvis en ny knapp med 0 kunne trykkes eller ikke var
        grå."""
        maal(stier[1], [("NYA", 50e6)])
        knappene = {k["verdi"]: k for k in _knappene(_side(liten))}
        for verdi in ("mellom", "lav"):
            assert knappene[verdi]["antall"] == 0 and knappene[verdi]["tom"] and knappene[verdi]["disabled"]
        assert knappene["over"]["antall"] == 1 and not knappene["over"]["tom"]


class TestAK2HverAksjeIEttNivaa:
    def test_grensene_hoerer_til_nivaaet_over(self):
        """Ville feilet med en aksje på 10,0 i «Under 10», en på 32,0 under
        32, eller en aksje i to nivåer."""
        rader = [_f("A", 32.0), _f("B", 31.99), _f("C", 10.0), _f("D", 9.99), _f("E", None)]
        assert [ferdige_lister.omsetningsgruppe(a) for a in rader] == ["over", "mellom", "mellom", "lav", "ikke"]
        for verdi in ("over", "mellom", "lav", "ikke"):
            assert [a.kode for a in filtrer(rader, "", (), verdi)] == [
                a.kode for a in rader if ferdige_lister.omsetningsgruppe(a) == verdi
            ]
        assert filtrer(rader, "", (), "") == rader

    def test_nyb_med_10_mnok_staar_i_10_32(self, liten, stier):  # noqa: F811
        """Ville feilet hvis NYB med 10 MNOK sto i «Under 10», eller tallene
        på knappene ikke summerte til radene."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 10e6), ("NYC", 9.99e6)])
        side = _side(liten)
        assert _grupper(side) == {"NYA": "over", "NYB": "mellom", "NYC": "lav", "NYD": "ikke"}
        assert _rader(_side(liten, "/folg?omsetning=over")) == ["NYA"]
        assert _rader(_side(liten, "/folg?omsetning=mellom")) == ["NYB"]
        assert _rader(_side(liten, "/folg?omsetning=lav")) == ["NYC"]
        assert _rader(_side(liten, "/folg?omsetning=ikke")) == ["NYD"]
        knappene = _knappene(side)
        assert sum(k["antall"] for k in knappene[1:]) == len(_rader(side)) == 4

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_tallene_summerer_til_radene(self, request, versjon):
        """Ville feilet hvis en aksje ble telt i to nivåer eller i ingen."""
        side = _side(request.getfixturevalue(versjon))
        assert sum(k["antall"] for k in _knappene(side)[1:]) == side.count('<tr class="foelgbar"')

    @pytest.mark.skipif(NODE is None, reason="trenger node")
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_skriptet_gir_de_samme_radene_som_serveren(self, request, versjon):
        """Ville feilet hvis FOLGLISTA.passer() i hjelp.js og filtrer() ga
        ulike rader for et nivå."""
        k = request.getfixturevalue(versjon)
        side = _side(k)
        rader = [
            {n: html.unescape(v) for n, v in re.findall(r'data-([a-z]+)="([^"]*)"', rad)}
            for rad in re.findall(r'<tr class="foelgbar"([^>]*)>', side)
        ]
        node = _Node()
        for verdi in ("over", "mellom", "lav", "ikke"):
            server = _rader(_side(k, f"/folg?omsetning={verdi}"))
            js = node._kjoer(
                f"{json.dumps(rader)}.filter((r) => o.FOLGLISTA.passer(r, '', [], {json.dumps(verdi)})).map((r) => r.kode)"
            )
            assert sorted(s.upper() for s in js) == sorted(server), verdi


class TestAK3DenTommeLista:
    def test_hvert_nytt_nivaa_har_sin_grunn(self, liten, stier):  # noqa: F811
        """Ville feilet med en tom liste uten grunn for «10–32» eller «Under
        10», uten skript eller med skript (data-grunn-…), eller uten «Vis
        alle»."""
        maal(stier[1], [("NYA", 50e6)])
        grunnene = app_modul.tomme_grunner()
        assert grunnene["mellom"] == (
            "Ingen av aksjene er målt mellom 10 og 32 MNOK, så ingen står under «10–32 MNOK (kan følges)»."
        )
        assert (
            grunnene["lav"]
            == "Ingen av aksjene er målt under 10 MNOK, så ingen står under «Under 10 MNOK (kan følges)»."
        )
        for verdi in ("mellom", "lav"):
            side = _side(liten, f"/folg?omsetning={verdi}")
            ingen = re.search(r'<p class="ingen" id="ingen-treff"([^>]*)><span class="grunn">([^<]*)</span>', side)
            assert ingen and "hidden" not in ingen[1], verdi
            assert html.unescape(ingen[2]) == grunnene[verdi]
            assert f'data-grunn-{verdi}="' in ingen[1]
            assert 'class="knapp vis-alle"' in side
        assert 'data-grunn-under="' not in _side(liten)

    @pytest.mark.skipif(NODE is None, reason="node finnes ikke")
    def test_skriptet_finner_grunnen(self, liten, stier):  # noqa: F811
        """Gjennomgangen 12.12 (L8, BL8, AKF4): ville feilet hvis nøkkelen
        hjelp.js lager av knappen, ikke var data-grunn-… på siden, så en tom
        liste fikk teksten fra før i stedet for grunnen. Linja med nøkkelen
        kjøres i Node, som passer() i TestAK1."""
        maal(stier[1], [("NYA", 50e6)])
        skriptet = (ROT / "src" / "static" / "hjelp.js").read_text(encoding="utf-8")
        linja = re.search(r"const noekkel = (.*);", skriptet)
        assert linja, "linja med nøkkelen finnes ikke i hjelp.js"
        for verdi in ("mellom", "lav"):
            kode = f"const omsetning = {json.dumps(verdi)}; console.log(JSON.stringify({linja[1]}));"
            svar = subprocess.run([NODE, "-e", kode], capture_output=True, text=True, timeout=60)
            assert svar.returncode == 0, svar.stderr
            noekkel = json.loads(svar.stdout)
            side = _side(liten, f"/folg?omsetning={verdi}")
            ingen = re.search(r'<p class="ingen" id="ingen-treff"([^>]*)>', side)[1]
            # Slik dataset leser data-…: bindestrek og liten bokstav blir stor bokstav.
            datasett = {
                re.sub(r"-([a-z])", lambda m: m[1].upper(), navn): html.unescape(v)
                for navn, v in re.findall(r'data-([a-z-]+)="([^"]*)"', ingen)
            }
            assert datasett.get(noekkel) == app_modul.tomme_grunner()[verdi], (verdi, noekkel)


class TestAK4Adressen:
    def test_under_fra_foer_er_alle(self, liten, stier):  # noqa: F811
        """Spørsmål 6: ville feilet med en feilside for ?omsetning=under, eller
        hvis den gamle nøkkelen fortsatt filtrerte."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 10e6)])
        side = _side(liten, "/folg?omsetning=under")
        assert len(_rader(side)) == 4
        assert next(k for k in _knappene(side) if k["verdi"] == "")["checked"]

    def test_de_nye_noeklene_beholder_bransjene_og_byttet(self, liten, stier):  # noqa: F811
        """Ville feilet hvis et nivå mistet bransjene, søket, sorteringen
        eller byttet."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 12e6), ("NYC", 15e6), ("NYD", 2e6)])
        side = _side(liten, "/folg?bransje=Kraft&omsetning=mellom&sorter=navn&bytt=DNB")
        assert _rader(side) == ["NYC"]
        assert next(k for k in _knappene(side) if k["verdi"] == "mellom")["checked"]
        # Gjennomgangen 12.12 (L8): sorteringen er valgt.
        assert '<input type="radio" name="sorter" value="navn" checked>' in side
        assert '<input type="hidden" name="bytt" value="DNB">' in side
        assert '<input type="checkbox" name="bransje" value="Kraft" checked>' in side
        assert "omsetning=mellom" in side.split('<a class="valgbrikke" href="', 1)[1].split('"', 1)[0]
        assert _rader(_side(liten, "/folg?omsetning=lav&q=ny+d")) == ["NYD"]


# --- B. Bare visning ---------------------------------------------------------


class TestAK5SjekkeneOgMerket:
    def test_merket_paa_begge_nedre_nivaaene(self, liten, stier):  # noqa: F811
        """Spørsmål 5: ville feilet hvis merket fulgte den nye grensen, eller
        sto i «Over 32»."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 12e6), ("NYC", 4e6)])
        side = _side(liten)
        assert "Utenfor målingen" not in _rad(side, "NYA")
        for kode in ("NYB", "NYC"):
            rad = _rad(side, kode)
            assert "Utenfor målingen</button>" in rad and f'title="{valg.UTENFOR_FORKLART}"' in rad, kode
        assert valg.UTENFOR_FORKLART == "Kan følges, men grensene i sjekkene er satt ut fra aksjer som handles mer."

    def test_den_nye_grensen_endrer_ikke_merket(self, monkeypatch, ektemal):  # noqa: F811
        """Ville feilet hvis merket, utenfor_maalingen() eller egne_utenfor()
        endret seg når den nye grensen byttes. Gjennomgangen 12.12 (L4): de
        egne aksjene i demoen omsettes alle for over 32 MNOK, så testen gir
        dem oppdiktede medianer, én i hvert nivå, og egne_utenfor() er ikke
        tom."""
        rader = [_f("A", 50.0), _f("B", 20.0), _f("C", 5.0), _f("D", None)]
        dag = date(2026, 10, 9)
        medianer = {"HVLK": (20e6, dag), "BRKR": (5e6, dag), "HAVR": (50e6, dag)}
        t = sqlite3.connect(f"file:{ektemal}?mode=ro", uri=True)
        try:
            foer = (
                [a.utenfor for a in rader],
                [valg.utenfor_maalingen(m) for m in (50e6, 20e6, 5e6, None)],
                ferdige_lister.egne_utenfor(t, medianer),
            )
            assert foer[2] == {"HVLK", "BRKR"}, foer[2]
            for ny in (1.0, 20.0, 31.0):
                monkeypatch.setattr(valg, "NIVAAGRENSE_MNOK", ny)
                etter = (
                    [a.utenfor for a in rader],
                    [valg.utenfor_maalingen(m) for m in (50e6, 20e6, 5e6, None)],
                    ferdige_lister.egne_utenfor(t, medianer),
                )
                assert etter == foer, ny
        finally:
            t.close()
        assert foer[0] == [False, True, True, False] and foer[1] == [False, True, True, True]
        assert valg.GRENSE_MNOK == 32.0

    def test_ki_og_sjekkene_leser_ikke_den_nye_grensen(self):
        """AK5, AK6: ville feilet hvis KI-laget, hentingen, målingen eller
        sjekkene brukte nivåene. Gjennomgangen 12.12 (L4, BL7, TH6, AKF2): alle
        ki_*.py, og hver fil må finnes, så et nytt navn ikke slipper unna."""
        filene = sorted((ROT / "src").glob("ki_*.py"))
        assert len(filene) > 5, filene
        for fil in ("signalberegning.py", "omsetning.py", "omsetningsregning.py", "fetch_prices.py"):
            sti = ROT / "src" / fil
            assert sti.exists(), fil
            filene.append(sti)
        for sti in filene:
            tekst = sti.read_text(encoding="utf-8")
            for navn in ("NIVAAGRENSE", "omsetningsgruppe", "MELLOM", "LAV"):
                assert not re.search(rf"\b{navn}\b", tekst), (sti.name, navn)


class TestAK7IngenPaastandOmSikkerhet:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_knappene_linja_og_grunnene(self, request, versjon):
        """Ville feilet med et ord om sikkerhet i knappene, linja under eller
        grunnene for en tom liste."""
        side = _side(request.getfixturevalue(versjon))
        tekstene = [synlig_tekst(_feltet(side))] + list(app_modul.tomme_grunner().values())
        for tekst in tekstene:
            for ord_ in SIKKERHET:
                for treff in re.finditer(rf"(?<![\w-]){ord_}\w*", tekst, re.IGNORECASE):
                    assert treff[0].lower() in UNNTAKENE, (treff[0], tekst)

    def test_hjelpen_og_omvisningen(self, klient):  # noqa: F811
        """Ville feilet med et ord om sikkerhet i hjelpen ved «Følg en aksje»
        eller i stegene om filteret i omvisningen."""
        tekstene = [ht.hjelpetekster()[n].tekst for n in ("foelg_en_aksje", "omsetningsnivaa_folg", "ikke_maalt_folg")]
        steg = {s["nr"]: s for s in dataene(_side(klient))["steg"]}
        tekstene += [synlig_tekst(json.dumps(steg[nr], ensure_ascii=False)) for nr in (28, 29)]
        for tekst in tekstene:
            for ord_ in SIKKERHET:
                for treff in re.finditer(rf"(?<![\w-]){ord_}\w*", tekst, re.IGNORECASE):
                    assert treff[0].lower() in UNNTAKENE, (treff[0], tekst)

    def test_ordlista_har_nivaaene(self):
        """Spørsmål 16: ville feilet uten raden for nivåene, eller uten
        ordene under «Ikke bruk»."""
        tekst = (ROT / "docs" / "ordlista.md").read_text(encoding="utf-8")
        rad = re.search(r"^\| Over 32 MNOK, 10–32 MNOK, Under 10 MNOK \|.*$", tekst, re.M)
        assert rad, "raden for nivåene mangler"
        assert "bare hvor mye aksjen omsettes" in rad[0] and "«Målt omsetning»" in rad[0]
        for ord_ in ("høy", "middels", "lav", "sikker", "pålitelig", "stole på"):
            assert f"«{ord_}» om nivåene" in rad[0], ord_


# --- C. Tekstene -------------------------------------------------------------


class TestAK8Linja:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_setningen_under_maalt_omsetning(self, request, versjon):
        """Spørsmål 4: ville feilet med linja fra før, uten setningen om
        nivåene."""
        feltet = _feltet(_side(request.getfixturevalue(versjon)))
        assert (
            '<p class="omsetningslinje">Alle aksjene kan følges. Grensene i sjekkene er målt på aksjer som omsettes '
            "for over 32 MNOK om dagen. Aksjer under det får merket «Utenfor målingen». Nivåene under 32 MNOK sier "
            "bare hvor mye aksjen omsettes. Grensene i sjekkene er ikke prøvd ut på dem.</p>"
        ) in html.unescape(feltet)

    def test_hjelp_md_siterer_linja(self):
        """Regel 19: ville feilet hvis docs/hjelp.md siterte linja fra før."""
        tekst = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert (
            "Nivåene under 32 MNOK sier bare hvor mye aksjen omsettes. Grensene i sjekkene er ikke prøvd ut på dem."
            in tekst
        )

    def test_32_fra_grense_mnok(self, monkeypatch):
        """Ville feilet med 32 skrevet inn i den nye setningen."""
        monkeypatch.setattr(valg, "GRENSE_MNOK", 40.0)
        assert "Nivåene under 40 MNOK sier bare hvor mye aksjen omsettes." in valg.omsetningslinje()
        assert "32" not in valg.omsetningslinje()


class TestAK9Hjelpen:
    # Gruppens svar 12.12 kl. 12:55 på BL11: med grensen, som linja på siden.
    TEKSTEN = "Nivåene under 32 MNOK sier bare hvor mye aksjen omsettes."

    def test_setningen_om_nivaaene(self):
        """Spørsmål 11: ville feilet uten setningen, over 50 ord, med et
        rådsord, eller uten kilde i koden."""
        tekst = ht.hjelpetekster()["omsetningsnivaa_folg"]
        assert tekst.tekst == self.TEKSTEN
        foelg = ht.hjelpetekster()["foelg_en_aksje"].tekst
        assert len(re.findall(r"\w+", f"{foelg} {tekst.tekst}")) <= 50
        assert not [o for o in RAADSORD if re.search(o, tekst.tekst, re.IGNORECASE)]
        for fil, sted in tekst.kilder:
            assert sted in (ROT / fil).read_text(encoding="utf-8"), (fil, sted)

    def test_bl11_grensen_fra_grense_mnok(self, monkeypatch):
        """BL11 (gruppens svar 12.12 kl. 12:55): ville feilet med 32 skrevet
        inn i hjelpen, eller uten tallet."""
        monkeypatch.setattr(valg, "GRENSE_MNOK", 40.0)
        assert ht.hjelpetekster()["omsetningsnivaa_folg"].tekst == (
            "Nivåene under 40 MNOK sier bare hvor mye aksjen omsettes."
        )

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_setningen_staar_i_vinduet_etter_grensen(self, request, versjon):
        """Ville feilet hvis setningen ikke sto i hjelpen bak «?», eller sto
        før setningen om «Utenfor målingen»."""
        vindu = html.unescape(_side(request.getfixturevalue(versjon)).split('id="hjelp-folg"', 1)[1])
        assert self.TEKSTEN in vindu
        assert vindu.index("merkes «Utenfor målingen».") < vindu.index(self.TEKSTEN)


class TestAK10Omvisningen:
    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_knapp_nummer_to_er_over_32(self, request, versjon):
        """Spørsmål 10: steg 28 kloner knapp nummer to. Ville feilet hvis den
        ikke lenger var «Over 32 MNOK»."""
        side = _side(request.getfixturevalue(versjon))
        assert _knappene(side)[1]["tekst"] == "Over 32 MNOK"
        steg = next(s for s in dataene(side)["steg"] if s["nr"] == 28)
        assert ".omsetningsfilter label.valgbrikke:nth-of-type(2)" in json.dumps(steg)


# --- D. Demoen og PRD-en -----------------------------------------------------


class TestAK11Demoen:
    def test_ingen_knapp_er_graa_i_demoen(self, klient):  # noqa: F811
        """Spørsmål 7: ville feilet med en grå knapp i demoen, eller uten
        Vikvåg Forbruk i «Under 10 MNOK»."""
        side = _side(klient)
        knappene = _knappene(side)
        assert all(k["antall"] and not k["tom"] for k in knappene[1:]), knappene
        assert _rader(_side(klient, "/folg?omsetning=lav")) == ["VKVF"]
        assert "ca. 4,0 MNOK" in _rad(side, "VKVF")
        assert set(_rader(_side(klient, "/folg?omsetning=ikke"))) == {"LYSV", "SKRH", "TNDT"}


class TestAK12Prd:
    def test_l5_det_uavrundede_tallet(self):
        """Gjennomgangen 12.12 (L5, BL9, ECH3): ville feilet hvis docs/hjelp.md
        eller FR-415 ikke sa at nivået regnes av det uavrundede tallet."""
        setningen = "så en aksje som vises som «ca. 10,0 MNOK», kan stå under «Under 10 MNOK»"
        assert setningen in (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        prd = (PRD / "prd.md").read_text(encoding="utf-8")
        fr = " ".join(prd.split("#### FR-415", 1)[1].split("#### FR-416", 1)[0].split())
        assert (
            "Nivået regnes av det uavrundede tallet, så en aksje som vises som «ca. 10,0 MNOK», kan stå i under 10 MNOK."
            in fr
        )
        logg = (PRD / "prd-endringslogg.md").read_text(encoding="utf-8").split("## Endringer etter 12.11", 1)[1]
        assert re.search(r"^\*Endret 2026-12-12 \(FR-415, story 8\.43, gjennomgangen 12\.12, L5", logg, re.M)

    def test_fr_415_har_nivaaene(self):
        """Ville feilet hvis FR-415 ikke nevnte nivåene og konsekvensen."""
        prd = (PRD / "prd.md").read_text(encoding="utf-8")
        fr = " ".join(prd.split("#### FR-415", 1)[1].split("#### FR-416", 1)[0].split())
        assert "på målt omsetning i tre nivåer, Over 32 MNOK, 10–32 MNOK og under 10 MNOK, og Ikke målt ennå" in fr
        assert "Nivåene er bare visning og endrer ikke sjekkene eller merket" in fr
        assert "En aksje på 10 MNOK står i 10–32 MNOK og er merket «Utenfor målingen»." in fr

    def test_datert_linje_i_endringsloggen(self):
        """Regel 19: ville feilet uten en datert linje om FR-415 under
        «Endringer etter 12.11»."""
        logg = (PRD / "prd-endringslogg.md").read_text(encoding="utf-8").split("## Endringer etter 12.11", 1)[1]
        assert re.search(r"^\*Endret 2026-12-12 \(FR-415, story 8\.43", logg, re.M)

    def test_hjelp_md_nevner_de_nye_knappene(self):
        """Regel 19: ville feilet hvis docs/hjelp.md fortsatt nevnte «Under 32
        MNOK (kan følges)», eller ikke nevnte de nye knappene."""
        tekst = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "«Under 32 MNOK (kan følges)»" not in tekst
        assert "«Over 32 MNOK», «10–32 MNOK (kan følges)», «Under 10 MNOK (kan følges)» eller «Ikke målt ennå»" in tekst


# --- Gjennomgangen 12.12 med fire roller (de lave, L1–L12) -------------------


class TestGjennomgangen:
    def test_l1_linja_og_hjelpen_avviser_en_grense_med_desimaler(self, monkeypatch):
        """L1 (BL2, TH5, AKF3): ville feilet hvis linja under «Målt omsetning»
        eller hjelpen rundet 32,5 til «32» eller «33» i stedet for å avvise den,
        som knappene."""
        monkeypatch.setattr(valg, "GRENSE_MNOK", 32.5)
        with pytest.raises(ValueError):
            valg.omsetningslinje()
        with pytest.raises(ValueError):
            ht._grense_mnok()
        with pytest.raises(ValueError):
            ht.hjelpetekster()

    @pytest.mark.parametrize("nedre", [40.0, 32.0, 0.0, -5.0])
    def test_l2_den_nedre_grensen_ligger_mellom_0_og_32(self, monkeypatch, nedre):
        """L2 (BL3, ECH2): ville feilet hvis en nedre grense på eller over 32,
        eller på eller under 0, ga knapper som «40–32 MNOK»."""
        monkeypatch.setattr(valg, "NIVAAGRENSE_MNOK", nedre)
        with pytest.raises(ValueError):
            ferdige_lister.nivaagrensene()
        with pytest.raises(ValueError):
            ferdige_lister.omsetningsfilter()

    def test_l3_ingen_knapper_regnes_ved_import(self):
        """L3 (ECH1): ville feilet hvis ferdige_lister regnet knappene da
        modulen ble importert, så en grense med desimaler stoppet hentingen og
        KI-laget, som importerer modulen."""
        import subprocess
        import sys

        kode = "import valg; valg.GRENSE_MNOK = 32.5; import ferdige_lister; print('ok')"
        svar = subprocess.run(
            [sys.executable, "-c", kode], capture_output=True, text=True, timeout=120, cwd=ROT / "src"
        )
        assert svar.returncode == 0 and svar.stdout.strip() == "ok", svar.stderr
        assert not hasattr(ferdige_lister, "OMSETNINGSFILTER")

    def test_l6_en_annen_nedre_grense(self, monkeypatch):
        """L6 (TH2): ville feilet hvis 10 sto fast i omsetningsgruppe()."""
        monkeypatch.setattr(valg, "NIVAAGRENSE_MNOK", 15.0)
        assert ferdige_lister.omsetningsgruppe(_f("A", 12.0)) == "lav"
        assert ferdige_lister.omsetningsgruppe(_f("B", 15.0)) == "mellom"

    def test_l6_grunnen_for_over_ordrett(self, monkeypatch):
        """L6 (TH3): ville feilet hvis grunnen for «Over 32 MNOK» endret seg,
        eller ikke fulgte GRENSE_MNOK."""
        assert app_modul.tomme_grunner()["over"] == (
            "Ingen av aksjene er målt over 32 MNOK, så ingen står under «Over 32 MNOK»."
        )
        monkeypatch.setattr(valg, "GRENSE_MNOK", 40.0)
        assert app_modul.tomme_grunner()["over"] == (
            "Ingen av aksjene er målt over 40 MNOK, så ingen står under «Over 40 MNOK»."
        )

    @pytest.mark.parametrize("versjon", ["klient", "ekte"])
    def test_l6_hjelpen_i_rekkefoelgen(self, request, versjon):
        """L6 (TH4): ville feilet hvis setningen om nivåene ikke sto rett
        etter foelg_en_aksje og før ikke_maalt_folg i vinduet."""
        vindu = html.unescape(_side(request.getfixturevalue(versjon)).split('id="hjelp-folg"', 1)[1])
        tekstene = ht.hjelpetekster()
        plassene = [vindu.index(tekstene[n].ren) for n in ("foelg_en_aksje", "omsetningsnivaa_folg", "ikke_maalt_folg")]
        assert plassene == sorted(plassene), plassene

    def test_l6_under_fra_foer_filtrerer_ikke(self):
        """L6 (TH7): ville feilet hvis filtrer() fortsatt filtrerte på
        «under» fra før."""
        rader = [_f("A", 50.0), _f("B", 20.0), _f("C", 5.0), _f("D", None)]
        assert filtrer(rader, "", (), "under") == rader


def _antallet_og_radene(side: str) -> tuple[dict[str, int], dict[str, int]]:
    """data-antall på hver knapp, og antallet rader med samme data-omsetning,
    også de skjulte."""
    knappene = {k["verdi"]: k["antall"] for k in _knappene(side) if k["verdi"]}
    radene = {v: list(_grupper(side).values()).count(v) for v in knappene}
    return knappene, radene


class TestTH1TalletPaaKnappene:
    """TH1 (gruppens svar 12.12 kl. 12:55): tallet på hver knapp er antallet
    rader i nivået, også på en grense og med et filter valgt."""

    def test_paa_grensen_i_testbasen(self, liten, stier):  # noqa: F811
        """Ville feilet hvis antallet ble regnet med > ved 10 MNOK, så en
        aksje på nøyaktig 10 MNOK ble telt i «Under 10»."""
        maal(stier[1], [("NYA", 50e6), ("NYB", 10e6), ("NYC", 9.99e6)])
        knappene, radene = _antallet_og_radene(_side(liten))
        assert knappene == radene == {"over": 1, "mellom": 1, "lav": 1, "ikke": 1}, (knappene, radene)

    def test_i_demoen(self, klient):  # noqa: F811
        """Ville feilet hvis tallene i demoen ikke var to i «10–32», én i
        «Under 10» og tre i «Ikke målt ennå», som radene."""
        knappene, radene = _antallet_og_radene(_side(klient))
        assert knappene == radene, (knappene, radene)
        assert (knappene["mellom"], knappene["lav"], knappene["ikke"]) == (2, 1, 3)

    def test_med_et_filter_valgt(self, klient):  # noqa: F811
        """Ville feilet hvis tallene fulgte filteret eller bransjen i stedet
        for å telle alle som kan følges (8.38, spørsmål 22)."""
        uten = _antallet_og_radene(_side(klient))
        med = _antallet_og_radene(_side(klient, "/folg?bransje=Kraft&omsetning=mellom"))
        assert med == uten, (med, uten)
