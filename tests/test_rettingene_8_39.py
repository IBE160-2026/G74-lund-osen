"""Story 8.39: rettingene etter gjennomgangen med fire roller 11.12
(spec-8-39-kursgrafen.md, «Gjennomgangen 11.12 og gruppens svar»).

Rettingen kl. 11:30 («Grense (Interesse)» med en gul strek foran), T2–T7 og
de lave funnene, med gruppens svar kl. 12:15. Testene bruker demoen og en
testbase med demoens kurser uten demomerket, så sidene leser den som den ekte
(tmp_path, regel 22). Ingen test gjør nettkall (AD-8). Det som må måles i
nettleseren, står i test_rettingene_8_39_nettleser.py.
"""

import re
import sqlite3
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace

import jinja2
import pytest

import boersometer
import demo
import graf
import hjelpetekster
import omvisning
from aksjedetalj import Punkt
from boersometer import Bransje
from signalberegning import STANDARD, Parametre
from test_omvisningen_8_37c import _klient, dataene, demomal, ekte, ektemal, klient, steget, tekst  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
STIL = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
MALEN = (ROT / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")
PRD = ROT / "_bmad-output" / "planning-artifacts" / "prds" / "prd-G74-lund-osen-2026-09-20"
FREDAG = date(2026, 10, 9)


@pytest.fixture(params=["demo", "ekte"])
def versjon(request):
    """Klienten for demoen eller for testbasen uten demomerket."""
    return request.getfixturevalue("klient" if request.param == "demo" else "ekte")


def _side(klient, adresse: str = "/aksje/BRFE") -> str:  # noqa: F811
    svar = klient.get(adresse)
    assert svar.status_code == 200, adresse
    return svar.get_data(as_text=True)


def _svg(html: str, klasse: str = "graf") -> str:
    deler = html.split(f'<svg class="{klasse}"')
    assert len(deler) == 2, f"ikke én <svg class={klasse!r}>"
    return deler[1].split("</svg>", 1)[0]


def _regel(velger: str) -> str:
    treff = re.search(re.escape(velger) + r"\s*\{([^}]*)\}", STIL)
    assert treff, velger
    return treff.group(1)


def _sql(sql: str, *parametre) -> None:
    """Skriver i testbasen (lagring_sqlite.BASE_STI, under tmp_path)."""
    import lagring_sqlite

    tilkobling = sqlite3.connect(lagring_sqlite.BASE_STI)
    try:
        tilkobling.execute(sql, parametre)
        tilkobling.commit()
    finally:
        tilkobling.close()


def _h1(html: str) -> tuple[str, str]:
    """Klassen og teksten i overskriften på Børsometer."""
    treff = re.search(r'<h1 class="([^"]*)">(.*?)<button', html, re.S)
    assert treff, "overskriften mangler"
    return treff.group(1), " ".join(treff.group(2).split())


def _b(navn: str, *endringer) -> Bransje:
    return Bransje(navn=navn, ruter=tuple(SimpleNamespace(endring=e) for e in endringer))


def _punkter(antall: int = 80, slutt: str = "midten") -> tuple[Punkt, ...]:
    """Punkter med båndet, snittet og volumet. slutt sier hvor kursen ender:
    øverst, i midten eller nederst i spennet."""
    ut = []
    for i in range(antall):
        kurs = 100.0 + 10 * ((i % 10) / 10)
        if i == antall - 1:
            kurs = {"oeverst": 130.0, "midten": 105.0, "nederst": 80.0}[slutt]
        ut.append(
            Punkt(
                date(2026, 1, 5) + timedelta(days=i),
                kurs,
                105.0 if i >= 49 else None,
                volum=100 + 40 * (i % 3),
                median=100.0,
                avvik=0.01,
                forrige=kurs,
            )
        )
    return tuple(ut)


# --- Rettingen kl. 11:30 og T2: navnene i kursgrafen --------------------------------


class TestGrenseMedGulStrek:
    def test_gul_strek_foran_grense_i_den_brede(self, versjon):
        """Rettingen kl. 11:30: ville feilet uten en liten gul strek mellom
        merket I og «Grense (Interesse)», slik B-raden har ruta i båndets
        farge mellom merket og ordene."""
        svg = _svg(_side(versjon))
        treff = re.search(
            r'>I</text></g><line class="grensestrek" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"></line>'
            r'<text class="linjenavn grense" x="([\d.]+)" y="([\d.]+)">Grense \(Interesse\)</text>',
            svg,
        )
        assert treff, "ingen gul strek mellom merket I og ordene"
        x1, y1, x2, y2, xt, yt = map(float, treff.groups())
        assert y1 == y2 == pytest.approx(yt - 4) and x1 < x2 < xt

    def test_gul_strek_foran_grense_i_den_smale(self, versjon):
        """Vokter: i forklaringen på smal skjerm står et stykke av den gule
        streken foran merket I og ordene, som før."""
        svg = _svg(_side(versjon), "graf smal")
        y = float(re.search(r'<text class="linjenavn grense" x="[\d.]+" y="([\d.]+)">Grense', svg).group(1))
        assert re.search(rf'<line class="grensestrek" [^>]*y1="{y - 4:g}"', svg)

    def test_teksten_er_brun(self):
        """Vokter: «Teksten står i brunt så den kan leses.»"""
        assert "fill: var(--brun)" in _regel(":where(.side-aksje) .linjenavn.grense")


class TestT2BNavnetHarEgenKlasse:
    def test_ingen_tekst_har_klassen_baand(self, versjon):
        """T2: ville feilet med <text class="linjenavn baand">, som arver
        båndets fill-opacity 0,16 og stroke: none fra regelen for .baand."""
        side = _side(versjon)
        for klasse in ("graf", "graf smal"):
            svg = _svg(side, klasse)
            assert not re.search(r'<text class="[^"]*\bbaand\b[^"]*"', svg), klasse
            assert len(re.findall(r'<text class="linjenavn baandnavn"', svg)) == 2, klasse

    def test_regelen_for_navnet(self):
        """T2: navnet har kursens blå i sin egen regel, og ingen regel for
        .linjenavn.baand finnes lenger."""
        assert "fill: var(--kurs)" in _regel(":where(.side-aksje) .linjenavn.baandnavn")
        assert ".linjenavn.baand {" not in STIL


# --- T3: en aksje som venter, på Børsometer -------------------------------------------


class TestT3EnSomVenter:
    def test_en_som_venter_og_en_som_mangler_kurs(self, ekte):  # noqa: F811
        """T3 (TH2): ville feilet hvis Børsometer ikke talte aksjen som venter,
        eller talte et ønske for en aksje som alt er i lista. Grunnen er den
        samme på oversikten, fra samme funksjon."""
        _sql("DELETE FROM kurs WHERE symbol = 'SGNT' AND dato = ?", FREDAG.isoformat())
        for symbol, navn, sektor in (("NYA", "Ny Aksje", "Finans"), ("BRFE", "Brattfjell Energi", "Energi")):
            _sql(
                "INSERT INTO oenske (handling, symbol, navn, sektor, laget) VALUES ('folg', ?, ?, ?, ?)",
                symbol,
                navn,
                sektor,
                "2026-10-09T10:00:00+00:00",
            )
        grunnen = "2 har ikke tall fredag: 1 venter på henting, 1 mangler kurs."
        side = _side(ekte, "/boersometer")
        assert "Oslo Børs · fredag 09.10 · 17 aksjer i 8 bransjer" in side
        assert f'<p class="meta tallforklaring">{grunnen}</p>' in side
        assert grunnen in _side(ekte, "/")


# --- T4 og T6: overskriften på Børsometer -----------------------------------------------


class TestT4AlleMedMinstToAksjer:
    def test_alle_opp_og_alle_ned(self):
        """T4 (gruppens svar kl. 12:15): ville feilet med «Alle bransjene steg
        …» uten «med minst to aksjer»."""
        opp = [_b("Energi", 1.0, 1.2), _b("Sjømat", 2.0, 3.0), _b("Telekom", -4.0)]
        assert boersometer.overskriften(opp, FREDAG) == "Alle bransjene med minst to aksjer steg fredag, sjømat mest"
        ned = [_b("Energi", -1.0, -3.0), _b("Sjømat", -1.0, -0.4)]
        assert boersometer.overskriften(ned, FREDAG) == "Alle bransjene med minst to aksjer falt fredag, energi mest"
        assert (
            boersometer.overskriften(opp, FREDAG, periode=True)
            == "Alle bransjene med minst to aksjer steg i perioden, sjømat mest"
        )


class TestT6Boersometer:
    def test_alle_som_telles_paa_null(self):
        """T6 (gruppens ja til «Børsometer» ved 0,00 %): ville feilet hvis
        bransjer som alle står på 0,00 % slik det vises, ga en setning."""
        b = [_b("Sjømat", 0.001, -0.002), _b("Energi", 0.0, 0.004), _b("Telekom", 3.0)]
        assert boersometer.overskriften(b, FREDAG) == "Børsometer"

    def test_h1_har_klassen_setning_bare_naar_den_er_en_setning(self, versjon):
        """T6: ville feilet uten en egen klasse for h1 når overskriften er en
        setning, eller med klassen når den er «Børsometer» (første dag med
        kurs, uten endring)."""
        klasse, h1 = _h1(_side(versjon, "/boersometer"))
        assert klasse == "overskrift setning" and h1 != "Børsometer", (klasse, h1)
        klasse, h1 = _h1(_side(versjon, "/boersometer?dag=2026-01-02"))
        assert (klasse, h1) == ("overskrift", "Børsometer")

    @pytest.mark.parametrize("demo_", [True, False])
    def test_steg_22_sier_det_om_overskriften_bare_naar_den_er_en_setning(self, demo_):
        """T6 (ECH2, TH3, BL9): ville feilet hvis setningen om overskriften sto
        uten krever, så steget sa noe overskriften «Børsometer» ikke sier.
        Ordene er de samme."""
        html = next(s for s in omvisning.omvisningen(demo=demo_, side="boersometer") if s["nr"] == 23)["html"]
        setningen = "Overskriften sier hvilke bransjer som steg og falt mest."
        treff = re.search(r'<p class="omvisning-avsnitt" data-krever="([^"]+)">([^<]*)</p>', html)
        assert treff and treff.group(2) == setningen, html
        assert treff.group(1) == "main h1.overskrift.setning"
        assert tekst(html).startswith(f"Hele lista på ett blikk. {setningen} Snittet for hver bransje står over den.")

    def test_hjelpen_bak_spoersmaalstegnet(self, klient):  # noqa: F811
        """T6 og BL8: ville feilet hvis hjelpen bak «?» sa at overskriften
        alltid sier hvilke bransjer som steg, eller manglet «som». TH21: ordene
        står i vinduet på siden."""
        h = hjelpetekster.hjelpetekster()["boersometeret"]
        assert "overskriften sier hvilke bransjer som steg og falt mest, når den kan" in h.tekst
        side = _side(klient, "/boersometer")
        vindu = side.split('id="hjelp-boersometer"', 1)[1].split('id="hjelp-', 1)[0]
        assert "hvilke bransjer som steg og falt mest" in vindu

    def test_hjelp_md_og_prd_tar_med_null(self):
        """T6: ville feilet uten 0,00 % i docs/hjelp.md og uten setningen i
        FR-106, med en datert linje i endringsloggen."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        boersometeret = hjelp.split("### Hva viser børsometeret?", 1)[1].split("###", 1)[0]
        assert "0,00 %" in boersometeret
        prd = (PRD / "prd.md").read_text(encoding="utf-8")
        fr106 = " ".join(prd.split("#### FR-106", 1)[1].split("#### ", 1)[0].split())
        assert "Telles ingen bransje, eller står alle som telles på 0,00 %, står «Børsometer»." in fr106
        logg = (PRD / "prd-endringslogg.md").read_text(encoding="utf-8").split("Endringer etter 12.11", 1)[1]
        assert "11.12" in logg and "T6" in logg


# --- T5: «Vis dagen» på Børsometer ------------------------------------------------------


class TestT5VisDagen:
    def test_grunnene_for_dagen(self, versjon):
        """T5 (ECH1): ville feilet uten forklaringslinja med «Vis dagen» når
        en aksje i kartet ikke har kurs den dagen (Varde Systemer har bare de
        siste 30 børsdagene)."""
        side = _side(versjon, "/boersometer?dag=2026-08-03")
        assert "mandag 03.08 · 17 aksjer i 8 bransjer" in side
        assert '<p class="meta tallforklaring">1 har ikke tall mandag: 1 mangler kurs.</p>' in side

    def test_venter_regnes_ikke_med(self, ekte):  # noqa: F811
        """T5: med «Vis dagen» telles ikke aksjene som venter, fordi kartet er
        lista i dag og ikke venter-tallet."""
        _sql(
            "INSERT INTO oenske (handling, symbol, navn, sektor, laget) VALUES ('folg', 'NYA', 'Ny Aksje', 'Finans', ?)",
            "2026-10-09T10:00:00+00:00",
        )
        side = _side(ekte, "/boersometer?dag=2026-08-03")
        assert '<p class="meta tallforklaring">1 har ikke tall mandag: 1 mangler kurs.</p>' in side

    def test_alle_maalt_med_vis_dagen_gir_ingen_linje(self, versjon):
        """Vokter: har alle aksjene kurs dagen, står ingen linje."""
        assert "tallforklaring" not in _side(versjon, "/boersometer?dag=2026-10-08")

    def test_prd_fr_106(self):
        """T5: FR-106 sier at «Vis dagen» har grunnene for dagen, med en datert
        linje i endringsloggen."""
        prd = (PRD / "prd.md").read_text(encoding="utf-8")
        fr106 = " ".join(prd.split("#### FR-106", 1)[1].split("#### ", 1)[0].split())
        # Story 8.42 (spørsmål 28, gruppens svar 11.12 kl. 20:20): samme ord som 8.42.
        assert "Med en dag valgt i datofeltet står grunnene for dagen" in fr106
        logg = (PRD / "prd-endringslogg.md").read_text(encoding="utf-8").split("Endringer etter 12.11", 1)[1]
        assert "T5" in logg


# --- T7: testhullene ---------------------------------------------------------------------


class TestT7Volumnavnene:
    def test_ved_enden_av_strekene(self):
        """T7 (TH5): ville feilet hvis «Grense (Interesse)» og «Vanlig volum»
        byttet plass, sto ved samme strek eller langt fra enden."""
        g = graf.bygg_graf(_punkter(), volumfaktor=1.5)
        assert g.grensenavn and g.mediannavn and g.grensestreker and g.medianstreker
        gul = float(g.grensestreker[-1].split()[-1].split(",")[1])
        moerk = float(g.medianstreker[-1].split()[-1].split(",")[1])
        assert gul < moerk
        assert g.grensenavn.y < g.mediannavn.y
        bunn = g.hoyde + graf.VOLUMFELT - 4
        for navn, ende in ((g.grensenavn, gul), (g.mediannavn, moerk)):
            assert g.hoyde + 12 <= navn.y <= bunn
            # Ved enden, eller skjøvet så langt navnet trenger, ikke lenger.
            assert ende + 4 - graf.NAVNEAVSTAND <= navn.y <= max(ende + 4, g.hoyde + 12) + graf.NAVNEAVSTAND
        assert g.mediannavn.y - g.grensenavn.y >= graf.NAVNEAVSTAND

    def test_i_staar_foran_grense_og_ikke_ved_vanlig_volum(self, versjon):
        """T7 (TH5): merket I står rett før «Grense (Interesse)», og «Vanlig
        volum» har ikke noe merke."""
        svg = _svg(_side(versjon))
        assert re.search(r'>I</text></g><line class="grensestrek"[^>]*></line><text class="linjenavn grense"', svg)
        foer = svg.split('<text class="linjenavn median"', 1)
        assert len(foer) == 2 and foer[0].rstrip().endswith("Grense (Interesse)</text>"), foer[0][-200:]


class TestT7Kursnavnet:
    @pytest.mark.parametrize("slutt", ["oeverst", "midten", "nederst"])
    def test_tre_linjer_innenfor_og_fra_hverandre(self, slutt):
        """T7 (TH6): ville feilet hvis kursnavnet med B-raden under seg gikk
        ut av tegneflaten, eller lå oppå snittnavnet eller indeksnavnet, når
        kursen ender øverst, i midten eller nederst."""
        g = graf.bygg_graf(_punkter(slutt=slutt), volumfaktor=1.5)
        assert g.kursnavn and g.baandnavn and g.snittnavn
        linjene = sorted(
            [g.kursnavn.y, g.baandnavn.y, g.baandnavn.y + graf.NAVNEAVSTAND, g.snittnavn.y]
            + ([g.indeksnavn.y] if g.indeksnavn else [])
        )
        for y in linjene:
            assert graf.MARG_Y <= y <= g.hoyde - graf.BUNN, (slutt, linjene)
        for a, b in zip(linjene, linjene[1:], strict=False):
            assert b - a >= graf.NAVNEAVSTAND - 0.01, (slutt, linjene)
        # B-raden står rett under kursnavnet, og snittnavnet ikke mellom dem.
        assert g.baandnavn.y == pytest.approx(g.kursnavn.y + graf.NAVNEAVSTAND)
        assert not (g.kursnavn.y < g.snittnavn.y < g.baandnavn.y + graf.NAVNEAVSTAND)


class TestT7Skriften:
    def test_ingen_tekst_i_den_brede_grafen_under_12_px(self):
        """T7 (TH7): den brede grafen vises til figuren er 690 px, og teksten
        i den skaleres med 690 / 720. Ville feilet hvis en tekst i grafen var
        mindre enn 12 px, som merkebokstaven (11 px) og datoen i lappen (11,5
        px), som da blir mindre enn 11,5 px."""
        # Alle tekstene i malen står i grafen, også merket i makroen øverst.
        klassene = {k.split()[0] for k in re.findall(r'<text class="([^"{]+)', MALEN)}
        assert {"linjenavn", "grafmerke-bokstav", "daglapptekst", "maanedstekst", "rutetekst"} <= klassene
        for klasse in sorted(klassene):
            treff = re.search(r":where\(\.side-aksje\) \." + re.escape(klasse) + r" \{[^}]*font-size: ([\d.]+)px", STIL)
            assert treff, klasse
            assert float(treff.group(1)) * 690 / 720 >= 11.5, (klasse, treff.group(1))


# --- De lave ------------------------------------------------------------------------------


class TestLaveKursgrafen:
    def test_ech8_forskyvningene_kommer_fra_graf_py(self, versjon):
        """ECH8, BL13, TH19: ville feilet hvis malen hadde tallene for merket,
        ruta og «(Bevegelse)» skrevet inn, så de kunne skli fra plassregningen."""
        assert re.search(r"\.x \+ (14|18|32|44)\b|\.y \+ 16\b|\.y - 9\b", MALEN) is None
        svg = _svg(_side(versjon))
        kurs = re.search(r'<text class="linjenavn kurs" x="([\d.]+)" y="([\d.]+)"', svg)
        b = re.search(
            r'<rect class="grafmerke-ramme" x="([\d.]+)" y="[\d.]+" width="(\d+)"[^>]*></rect><text class="grafmerke-bokstav"[^>]*>B<',
            svg,
        )
        rute = re.search(r'<rect class="baand" x="([\d.]+)" y="[\d.]+" width="(\d+)"', svg)
        linje1 = re.search(r'<text class="linjenavn baandnavn" x="([\d.]+)" y="([\d.]+)">Lyst bånd', svg)
        linje2 = re.search(r'<text class="linjenavn baandnavn" x="([\d.]+)" y="([\d.]+)">\(Bevegelse\)', svg)
        assert kurs and b and rute and linje1 and linje2
        x = float(b.group(1))
        assert int(b.group(2)) == graf.MERKEBREDDE and int(rute.group(2)) == graf.RUTEBREDDE
        assert float(rute.group(1)) == pytest.approx(x + graf.MERKEBREDDE + graf.MERKELUFT)
        assert float(linje1.group(1)) == pytest.approx(
            x + graf.MERKEBREDDE + graf.MERKELUFT + graf.RUTEBREDDE + graf.MERKELUFT
        )
        assert float(linje2.group(2)) == pytest.approx(float(kurs.group(2)) + 2 * graf.NAVNEAVSTAND)

    def test_th14_datoen_paa_egen_linje(self):
        """TH14 (svaret 10.12 kl. 22:35 på spørsmål 19): datoen i tittelen står
        på egen linje."""
        assert "display: block" in _regel(":where(.side-aksje) .grafdato")

    def test_th15_baandet_er_016(self):
        """TH15: svar 10 er 0,16."""
        assert re.search(r"--baand-styrke:\s*0\.16;", STIL)

    def test_th13_dagslinja_er_den_samme_ved_hver_knapp(self, versjon):
        """TH13: ville feilet hvis linja over grafen ved en periode hadde en
        annen endring eller et annet signal enn ved den første knappen."""

        def linja(adresse):
            treff = re.search(r'<p class="dagen">.*?</p>', _side(versjon, adresse), re.S)
            assert treff, adresse
            return " ".join(treff.group(0).split())

        foerste = linja("/aksje/BRFE")
        assert "endring" in foerste and "Signal:" in foerste
        for periode in ("1-uke", "1-mnd", "3-mnd", "6-mnd", "i-aar", "1-aar"):
            assert linja(f"/aksje/BRFE?periode={periode}") == foerste, periode

    def test_th22_den_korte_linja(self):
        """TH22: med bare bånd eller bare søyler sier den korte linja det, uten
        «sjekk 2» eller «sjekk 3»."""
        kilde = re.search(r'<p class="graf-kort">.*?</p>', MALEN, re.S).group(0)
        mal = jinja2.Environment(autoescape=True).from_string(kilde)
        felles = {"parametre": STANDARD, "signal_fra": None}
        for baand, volum, ventet in (
            (True, False, "Båndet viser Bevegelse."),
            (False, True, "Søylene viser Interesse."),
        ):
            g = SimpleNamespace(
                har_ma50=True, har_indeks=False, signaldager=(), baand=baand, volumfelt=volum, justeringsdager=()
            )
            ut = mal.render(graf=g, **felles)
            assert ventet in ut and "sjekk 2" not in ut and "sjekk 3" not in ut, ut

    def test_th23_ett_aar_fram_til(self, ekte):  # noqa: F811
        """TH23: med en serie som er lang nok, står «1 år fram til» og dagen,
        ikke «fra … til»."""
        dag = date(2025, 9, 1)
        while dag < date(2026, 1, 2):
            if dag.weekday() < 5:
                _sql(
                    "INSERT OR IGNORE INTO kurs (symbol, dato, slutt, justert_slutt, volum) VALUES ('BRFE', ?, 200, 200, 1000)",
                    dag.isoformat(),
                )
            dag += timedelta(days=1)
        side = _side(ekte, "/aksje/BRFE?periode=1-aar")
        assert 'Kursutvikling, 1 år fram til<span class="grafdato"> fredag 09.10</span>' in side


class TestLaveSteg15:
    def test_ech5_krever_paa_t_b_i_og_den_moerke_streken(self):
        """ECH5: radene for T, B, I og den mørke streken står bare når grafen
        har snittet, båndet eller strekene, som raden for justeringsdagen.
        Spørsmål 21: radene står i steg 15 og 16. Story 8.44 (AK38, gruppens
        svar 12.12 kl. 14:08 på spørsmål 27): retningene i steg 16 står bare
        når grafen har dem, og «Regnet i ettertid» bare når grafen har en slik
        dag, så de har også krever."""
        femten = "".join(s["html"] for s in omvisning.omvisningen(demo=True, side="aksje") if s["nr"] in (15, 16))
        rader = femten.split('<li class="omvisning-rad"')[1:]
        krever = [re.search(r'^ data-krever="([^"]*)"', r) for r in rader]
        assert [k.group(1) if k else None for k in krever] == [
            None,
            None,
            "svg.graf polyline.ma50linje",
            "svg.graf polygon.baand",
            "svg.graf polyline.grensestrek",
            "svg.graf polyline.medianstrek",
            "svg.graf .signaldag.positiv",
            "svg.graf .signaldag.negativ",
            "svg.graf .signaldag.blandet",
            # Gjennomgangen 13.12 (BL12, lav, bygget som foreslått): raden
            # «3 av 3: alle tre slo ut» har også krever.
            "svg.graf .signaldag.alle",
            "svg.graf .signaldag.ettertid",
            "svg.graf line.justeringsdag",
        ]

    def test_ech6_tallene_fra_tallfunksjonen(self):
        """ECH6 og TH16: ville feilet med «3 eller 3 av 3» når terskelen er 3,
        eller hvis tallene ikke fulgte parametrene."""
        # Spørsmål 21: raden for positiv står i steg 16, snittet og strekene i 15.
        # Story 8.44 (AK38, gruppens svar 12.12 kl. 14:08): terskelen står én
        # gang, i overlinja over retningene.
        tre = tekst(omvisning._innhold(16, Parametre(terskel=3), True, None, 2026, 15))
        assert "Dager med 3 av 3:" in tre and "3 eller 3 av 3" not in tre
        p = Parametre(ma_vindu=40, volum_vindu=10, terskel=1)
        andre = tekst(omvisning._innhold(15, p, True, None, 2026, 15)) + tekst(
            omvisning._innhold(16, p, True, None, 2026, 15)
        )
        # Story 8.42 (O29, spørsmål 19): «snittet de siste {n} børsdagene» i steg 15.
        assert (
            "snittet de siste 40 børsdagene" in andre
            and "de 10 børsdagene før" in andre
            and "Dager med 1 eller 3 av 3:" in andre
        )


class TestLaveBoersometer:
    def test_ech9_konstanten_og_med_og(self):
        """ECH9 og BL14: overskriften uten setning har sitt eget navn, og
        navnene bindes med tallformat.med_og."""
        kilde = (ROT / "src" / "boersometer.py").read_text(encoding="utf-8")
        assert 'UTEN_SETNING = "Børsometer"' in kilde and "def _navnene(" not in kilde and "med_og(" in kilde
        # Overskriften i malen; tittelen på hjelpevinduet er et annet navn.
        h1 = next(
            linje
            for linje in (ROT / "src" / "templates" / "boersometer.html").read_text(encoding="utf-8").splitlines()
            if '<h1 class="overskrift' in linje
        )
        assert '"Børsometer"' not in h1 and "uten_setning" in h1

    def test_th9_lik_med_ki_av_og_paa_i_innstillingene(self, ekte):  # noqa: F811
        """TH9: valget for KI står i innstillingene, slik brukeren setter det,
        og overskriften er den samme, regnet av de samme bransjene."""
        _sql(
            "INSERT INTO innstilling (navn, verdi) VALUES ('vis_ki_tekst', 1) ON CONFLICT (navn) DO UPDATE SET verdi = 1"
        )
        paa = _h1(_side(ekte, "/boersometer"))[1]
        _sql("UPDATE innstilling SET verdi = 0 WHERE navn = 'vis_ki_tekst'")
        av = _h1(_side(ekte, "/boersometer"))[1]
        assert paa == av == DEMOENS_OVERSKRIFT

    def test_th10_ingen_ki_modul_gjennom_importene(self):
        """TH10: ville feilet hvis boersometer.py fikk inn KI-laget gjennom en
        annen modul."""
        kode = (
            "import sys; sys.path.insert(0, 'src'); import boersometer; "
            "print(sorted(m for m in sys.modules if m.startswith(('ki_', 'anthropic', 'openai', 'ollama'))))"
        )
        ut = subprocess.run([sys.executable, "-I", "-c", kode], cwd=ROT, capture_output=True, text=True, check=True)
        assert ut.stdout.strip() == "[]", ut.stdout

    def test_th11_og_th12_demoens_overskrift(self, klient):  # noqa: F811
        """TH11 og TH12: demoens overskrift 09.10, med «Vis dagen» og med en
        periode."""
        assert _h1(_side(klient, "/boersometer"))[1] == DEMOENS_OVERSKRIFT
        assert _h1(_side(klient, "/boersometer?dag=2026-10-08"))[1].endswith(" torsdag")
        assert _h1(_side(klient, "/boersometer?periode=1-uke"))[1].endswith(" i perioden")


# Regnet av demoens bransjer 09.10 (TH11).
DEMOENS_OVERSKRIFT = "Sjømat steg mest, finans falt mest fredag"


class TestLaveDemoen:
    def test_ech4_demobasen_uten_justeringsdagen_er_gammel(self, tmp_path):
        """ECH4: en demobase fra før 8.39 har ingen justeringsdag, og siden
        skal si at den må lages på nytt."""
        sti = tmp_path / "demo.db"
        demo.lag_demobase(sti, skriv=lambda _: None)
        tilkobling = sqlite3.connect(sti)
        try:
            assert demo.gammel_demobase(tilkobling) is False
            tilkobling.execute(
                "UPDATE kurs SET slutt = justert_slutt WHERE symbol = ? AND dato < ?",
                (demo.JUSTERT_I_DEMOEN, demo.JUSTERINGSDAG.isoformat()),
            )
            assert demo.gammel_demobase(tilkobling) is True
        finally:
            tilkobling.close()


class TestLaveDokumentene:
    def test_bl11_datoen_i_justeringsdagen(self):
        """BL11: «mandag 17.08» som i appen, og setningen om begge versjonene
        etter avsnittet om demoen sier hva den gjelder."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        avsnitt = hjelp.split("### Hva er en justeringsdag?", 1)[1].split("###", 1)[0]
        assert "mandag 17.08" in avsnitt and "17. august 2026" not in avsnitt

    def test_th21_hjelpen_ved_grafen_og_i_hjelp_md(self):
        """TH21 (svaret 10.12 kl. 22:35): setningen om T, B og I står i
        docs/hjelp.md og ikke i vinduet ved grafen."""
        tekstene = hjelpetekster.hjelpetekster()
        assert "T, B og I" not in tekstene["grafen"].tekst and "grå merkene" not in tekstene["grafen"].tekst
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        assert "de grå merkene T, B og I" in hjelp.split("### Hva er båndet og søylene i kursgrafen?", 1)[1]
        prikkene = hjelp.split("### Hva er prikkene på kurslinja?", 1)[1].split("###", 1)[0]
        assert "grønn rund prikk" in prikkene and "rød firkant" in prikkene and "lilla rute" in prikkene

    def test_akf9_fr_201(self):
        """AKF9: FR-201 sier at tittelen har «fram til» og dagen ved alle
        knappene, og at linja over grafen står ved alle unntatt «Vis dagen»."""
        prd = (PRD / "prd.md").read_text(encoding="utf-8")
        fr201 = " ".join(prd.split("#### FR-201", 1)[1].split("#### ", 1)[0].split())
        # Story 8.42 (spørsmål 28, gruppens svar 11.12 kl. 20:20): samme ord som 8.42.
        assert "«Kursutvikling, 3 måneder fram til»" in fr201 and "unntatt med en dag valgt i datofeltet" in fr201
