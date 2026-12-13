"""Story 8.39: kursgrafen, graftittelen og omvisningens steg 15
(spec-8-39-kursgrafen.md, gruppens svar 10.12 kl. 20:00).

Testene bruker demoen og en testbase med demoens kurser uten demomerket, så
sidene leser den som den ekte (tmp_path, regel 22). Ingen test gjør nettkall
(AD-8). At navnene og merkene ikke står oppå hverandre eller utenfor grafen,
prøves i nettleseren i test_kursgrafen_8_39_nettleser.py.
"""

import re
from datetime import date, timedelta
from pathlib import Path

import pytest

import demo
import graf
import omvisning
from aksjedetalj import Punkt
from justeringsdager import justeringsdager
from test_omvisningen_8_37c import _klient, dataene, demomal, ekte, ektemal, klient, steget, tekst  # noqa: F401

ROT = Path(__file__).resolve().parents[1]
STIL = (ROT / "src" / "static" / "stil.css").read_text(encoding="utf-8")
MALEN = (ROT / "src" / "templates" / "aksje.html").read_text(encoding="utf-8")

PERIODENE = {
    "siste": "6 måneder",
    "1-uke": "1 uke",
    "1-mnd": "1 måned",
    "3-mnd": "3 måneder",
    "6-mnd": "6 måneder",
    "i-aar": "i år",
}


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
    """Regelen i stilarket for velgeren, uten klammene."""
    treff = re.search(re.escape(velger) + r"\s*\{([^}]*)\}", STIL)
    assert treff, velger
    return treff.group(1)


def _merkene(svg: str) -> list[str]:
    """Bokstavene i de grå merkene i grafen, i rekkefølgen de står."""
    return re.findall(r'<text class="grafmerke-bokstav"[^>]*>([^<]*)</text>', svg)


# --- A. Kursgrafen -------------------------------------------------------------


class TestAK1Baandet:
    def test_baandet_er_sterkere_og_fortsatt_lyst(self):
        """Ville feilet med fill-opacity 0,08 som før, eller med et bånd som
        ikke lenger er lyst (over 0,2)."""
        verdi = re.search(r"--baand-styrke:\s*([0-9.]+);", STIL)
        assert verdi, "tokenet --baand-styrke mangler"
        assert 0.08 < float(verdi.group(1)) <= 0.2
        assert "fill-opacity: var(--baand-styrke)" in _regel(":where(.side-aksje) .baand")

    def test_ruta_i_omvisningen_og_ved_b_er_baandet(self, versjon):
        """Ville feilet hvis ruta i steg 15 eller ruta ved B-raden hadde en
        egen farge, som color-mix med 12 % i omvisningen før."""
        assert "color-mix(in srgb, var(--kurs) 12%" not in STIL
        side = _side(versjon)
        for klasse in ("graf", "graf smal"):
            assert re.search(r'<rect class="baand" [^>]*width="10"', _svg(side, klasse)), klasse
        femten = steget(side, 15)["html"]
        assert '<rect class="baand"' in femten


class TestAK2TVedSnittet:
    def test_t_foran_navnet(self, versjon):
        """Ville feilet med «50-dagers snitt (sjekk 1)» som før, uten T."""
        svg = _svg(_side(versjon))
        assert "50-dagers snitt (Trend)</text>" in svg and "(sjekk 1)" not in svg
        assert re.search(r'grafmerke-bokstav"[^>]*>T</text>(?:(?!</text>).)*50-dagers snitt \(Trend\)', svg, re.S)

    def test_tallet_kommer_fra_parametrene(self):
        """Ville feilet hvis 50 sto fast i malen."""
        assert 'parametre.ma_vindu ~ "-dagers snitt (Trend)"' in MALEN


class TestAK3OgAK4NavneneVedBaandetOgVolumet:
    def test_b_i_og_vanlig_volum(self, versjon):
        """Ville feilet uten B-raden, uten «Grense (Interesse)» eller uten
        «Vanlig volum», i den brede og den smale grafen."""
        side = _side(versjon)
        for klasse in ("graf", "graf smal"):
            svg = _svg(side, klasse)
            for navn in ("Lyst bånd: vanlig sving", "(Bevegelse)", "Grense (Interesse)", "Vanlig volum"):
                assert f">{navn}</text>" in svg, (klasse, navn)
            assert sorted(_merkene(svg)) == ["B", "I", "T"], klasse

    def test_b_raden_staar_under_kursnavnet(self, versjon):
        """Gruppens ord: «under «Kurs (justert for utbytte)» en ny linje».
        Ville feilet hvis B-raden sto et annet sted i feltet til høyre."""
        svg = _svg(_side(versjon))
        kurs = re.search(r'<text class="linjenavn kurs" x="([\d.]+)" y="([\d.]+)"', svg)
        # Lagt til 2026-12-11 (gjennomgangen, T2): klassen heter baandnavn.
        baand = re.search(r'<text class="linjenavn baandnavn" x="([\d.]+)" y="([\d.]+)">Lyst bånd', svg)
        assert kurs and baand
        assert float(baand.group(2)) == pytest.approx(float(kurs.group(2)) + graf.NAVNEAVSTAND)

    def test_uten_baand_og_streker_ingen_navn(self):
        """Ville feilet hvis navnene sto uten båndet og strekene: med median 0
        og for få dager gir grafen verken strek eller bånd (FR-202)."""
        punkter = tuple(
            Punkt(date(2026, 3, 2) + timedelta(days=i), 100.0 + i % 3, None, volum=0, median=None) for i in range(30)
        )
        g = graf.bygg_graf(punkter, volumfaktor=1.5)
        assert g.baandnavn is None and g.grensenavn is None and g.mediannavn is None
        smal = graf.bygg_graf(punkter, volumfaktor=1.5, smal=True)
        assert [f.klasse for f in smal.forklaring] == ["kurs"]

    def test_median_null_tar_bort_vanlig_volum(self):
        """Ville feilet hvis «Vanlig volum» og «Grense (Interesse)» sto når
        medianen er 0 hele veien, så strekene ikke finnes."""
        punkter = tuple(
            Punkt(
                date(2026, 3, 2) + timedelta(days=i),
                100.0 + i % 3,
                100.0,
                volum=10,
                median=0.0,
                avvik=0.01,
                forrige=100.0,
            )
            for i in range(30)
        )
        g = graf.bygg_graf(punkter, volumfaktor=1.5)
        assert g.baandnavn is not None and g.grensenavn is None and g.mediannavn is None


class TestAK5MerkeneErGraa:
    def test_samme_graa_som_brikke_graa(self):
        """Ville feilet hvis merkene i grafen hadde andre farger enn den grå
        brikken i omvisningen, eller --opp eller --ned."""
        brikke = _regel(".omvisning .brikke.graa")
        ramme, bokstav = (
            _regel(":where(.side-aksje) .grafmerke-ramme"),
            _regel(":where(.side-aksje) .grafmerke-bokstav"),
        )
        assert "background: var(--hvit)" in brikke and "fill: var(--hvit)" in ramme
        assert "border-color: var(--strek-2)" in brikke and "stroke: var(--strek-2)" in ramme
        assert "color: var(--dempet)" in brikke and "fill: var(--dempet)" in bokstav
        for regel in (ramme, bokstav):
            assert "--opp" not in regel and "--ned" not in regel

    def test_ingen_tall_i_merkene(self, versjon):
        """Ville feilet uten merkene, eller hvis et merke i grafen hadde et
        tall, som brikkene med +1 og -1."""
        side = _side(versjon)
        for klasse in ("graf", "graf smal"):
            svg = _svg(side, klasse)
            assert sorted(_merkene(svg)) == ["B", "I", "T"], klasse
            for g in re.findall(r'<g class="grafmerke">(.*?)</g>', svg, re.S):
                assert not re.search(r"\d</text>", g) and "pluss" not in g and "minus" not in g


class TestAK6DenSmaleGrafen:
    def test_en_linje_per_navn_og_hoeyden_foelger(self, versjon):
        """Ville feilet med forklaringen på tre linjer (graf.py 644), eller
        hvis den siste linja havnet under feltet for forklaringen."""
        svg = _svg(_side(versjon), "graf smal")
        navnene = re.findall(r'<text class="linjenavn (\w+)" x="[\d.]+" y="([\d.]+)">([^<]*)</text>', svg)
        # Lagt til 2026-12-11 (gjennomgangen, T2): klassen heter baandnavn.
        assert [n[0] for n in navnene] == ["kurs", "baandnavn", "baandnavn", "snitt", "indeks", "grense", "median"]
        hoyde = graf.SMAL_HOYDE + graf.FORKLARINGSLINJE * (len(navnene) - 3)
        assert f'viewBox="0 0 {graf.SMAL_BREDDE} {hoyde + graf.VOLUMFELT}"' in svg
        assert max(float(y) for _, y, _ in navnene) <= hoyde - 4

    def test_tegneflaten_er_like_hoey(self):
        """Ville feilet hvis de nye linjene i forklaringen tok plassen fra
        kurven i stedet for å gjøre SVG-en høyere."""
        punkter = tuple(
            Punkt(
                date(2026, 3, 2) + timedelta(days=i),
                100.0 + i % 3,
                100.0,
                volum=10 + i,
                median=10.0,
                avvik=0.01,
                forrige=100.0,
            )
            for i in range(30)
        )
        uten = graf.bygg_graf(punkter, smal=True)
        med = graf.bygg_graf(punkter, smal=True, volumfaktor=1.5)
        assert med.bunn - med.topp == pytest.approx(uten.bunn - uten.topp)
        assert len(med.forklaring) == len(uten.forklaring) + 4


class TestAK8TekstenUnderGrafen:
    def test_etiketten_og_den_korte_linja(self, versjon):
        """Spørsmål 11: ville feilet med «(sjekk 1)» i etiketten eller «sjekk 2
        og 3» i den korte linja."""
        side = _side(versjon)
        assert "50-dagers snitt (sjekk 1)" not in side
        assert "og den tynne er 50-dagers snitt (Trend)" in side
        assert "Båndet og søylene viser Bevegelse og Interesse." in side
        # Story 8.42 (spørsmål 19, gruppens svar 10.12 kl. 20:05): Trend, Bevegelse og Interesse og «det vanlige».
        # Story 8.42, tillegg D (gruppens svar 11.12 kl. 17:45): «Mer om grafen» i rader.
        assert "Bevegelse: det lyse båndet" in side and "Interesse: den gule streken" in side


class TestAK9OgAK10Justeringsdagen:
    def test_demoen_har_en_justeringsdag(self):
        """Spørsmål 2: ville feilet uten justeringsdag i demoen. Bare én aksje
        har den, innenfor 6 måneder fra siste demodag, og den justerte kursen
        er den samme som demoen alltid har hatt."""
        dager = demo.handelsdager()
        funnet = {}
        for nummer, aksje in enumerate(demo.DEMOLISTA):
            rader = demo.serie(nummer, aksje, dager)
            if justeringsdager(rader):
                funnet[aksje.symbol] = justeringsdager(rader)
        assert list(funnet) == [demo.JUSTERT_I_DEMOEN] and len(funnet[demo.JUSTERT_I_DEMOEN]) == 1
        dagen = funnet[demo.JUSTERT_I_DEMOEN][0]
        assert demo.SLUTTDATO - timedelta(days=182) < dagen < demo.SLUTTDATO

    def test_streken_og_raden_i_steg_15(self, versjon):
        """Ville feilet uten streken i grafen, med «utbytte» i raden, eller
        uten krever på streken, så raden står uten strek. Raden står i steg 16
        etter spørsmål 21 (svaret 11.12 kl. 14:25). Story 8.44 (AK38, gruppens
        svar 12.12 kl. 14:08 på spørsmål 27): den korte linja «Justeringsdag:
        kursen er justert»."""
        side = _side(versjon, f"/aksje/{demo.JUSTERT_I_DEMOEN}")
        assert '<line class="justeringsdag"' in _svg(side)
        femten = steget(side, 16)["html"]
        rad = [r for r in femten.split("<li class=") if "Justeringsdag:" in r]
        assert len(rad) == 1 and 'data-krever="svg.graf line.justeringsdag"' in rad[0]
        assert "Justeringsdag: kursen er justert" in tekst(rad[0]) and "utbytte" not in rad[0]


# --- B. Graftittelen ------------------------------------------------------------


class TestAK11OgAK12Tittelen:
    @pytest.mark.parametrize("periode", sorted(PERIODENE))
    def test_fram_til_dagen_ved_alle_knappene(self, versjon, periode):
        """Ville feilet med «Kursutvikling, 1 uke» uten dag, som før. Ved den
        første knappen er det en vokter: der sto dagen fra før. Datoen står i
        en egen linje (span.grafdato) som etter U147 i 8.38 (spørsmål 19 i
        spesifikasjonen)."""
        side = _side(versjon, f"/aksje/BRFE?periode={periode}")
        assert (
            f'<h2 id="kursgrafen">Kursutvikling, {PERIODENE[periode]} fram til<span class="grafdato"> fredag 09.10</span>'
            in side
        )

    def test_vis_dagen(self, versjon):
        """Vokter: med «Vis dagen» sto dagen i tittelen fra før."""
        side = _side(versjon, "/aksje/BRFE?dag=2026-10-01")
        assert (
            '<h2 id="kursgrafen">Kursutvikling, 6 måneder fram til<span class="grafdato"> torsdag 01.10</span>' in side
        )

    def test_kort_serie_som_foer(self, versjon):
        """Vokter: med kort serie står «Kursutvikling fra … til …» som i dag."""
        side = _side(versjon, "/aksje/BRFE?periode=1-aar")
        assert re.search(r'<h2 id="kursgrafen">Kursutvikling fra \d\d\.\d\d til 09\.10', side)

    @pytest.mark.parametrize("periode", sorted(PERIODENE) + ["1-aar"])
    def test_dagslinja_ved_alle_knappene(self, versjon, periode):
        """Spørsmål 4: ville feilet med linja bare ved den første knappen."""
        side = _side(versjon, f"/aksje/BRFE?periode={periode}")
        assert '<p class="dagen"><strong>Fredag 09.10:</strong>' in side

    def test_ikke_dagslinja_med_vis_dagen(self, versjon):
        """Vokter: med «Vis dagen» har kortene øverst alt dagen."""
        assert '<p class="dagen">' not in _side(versjon, "/aksje/BRFE?dag=2026-10-01")


# --- C. Omvisningen, steg 15 ------------------------------------------------------

# Story 8.44 (AK38, gruppens svar 12.12 kl. 14:08 på spørsmål 27): de korte
# linjene, terskelen som overlinje i steg 16, og raden for «Regnet i ettertid».
RADENE = [
    ("polyline", "kurslinje", "Kursen"),
    ("polyline", "indekslinje", "Hovedindeksen"),
    # Story 8.42 (spørsmål 19, gruppens svar 10.12 kl. 20:05): Trend, Bevegelse og Interesse og «det vanlige».
    ("polyline", "ma50linje", "Trend: snittet de siste 50 børsdagene"),
    ("rect", "baand", "Bevegelse: lyst bånd, vanlig sving"),
    ("polyline", "grensestrek", "Interesse: gul strek i volumet"),
    ("polyline", "medianstrek", "Mørk strek: vanlig volum de 20 børsdagene før"),
    ("circle", "signaldag positiv", "Positiv"),
    ("rect", "signaldag negativ", "Negativ"),
    ("polygon", "signaldag blandet", "Blandet"),
    ("circle", "signaldag positiv alle", "3 av 3: alle tre slo ut"),
    ("circle", "signaldag positiv ettertid", "Regnet i ettertid"),
    ("line", "justeringsdag", "Justeringsdag: kursen er justert"),
]


class TestAK14Steg15:
    @pytest.mark.parametrize("demo_", [True, False])
    def test_en_rad_per_merke_i_rekkefoelgen(self, demo_):
        """Ville feilet med fem rader, som før, eller i en annen rekkefølge.
        Spørsmål 21 (svaret 11.12 kl. 14:25): linjene i steg 15 og merkene på
        kurslinja i steg 16."""
        stegene = {s["nr"]: s["html"] for s in omvisning.omvisningen(demo=demo_, side="aksje")}
        femten = stegene[15].split('<li class="omvisning-rad"')[1:]
        seksten = stegene[16].split('<li class="omvisning-rad"')[1:]
        assert (len(femten), len(seksten)) == (6, 6)
        rader = femten + seksten
        assert len(rader) == len(RADENE)
        for rad, (tag, klasse, ord_) in zip(rader, RADENE, strict=True):
            assert f'<{tag} class="{klasse}"' in rad, klasse
            assert tekst(rad.split('<span class="forklaring">', 1)[1]).startswith(ord_), ord_

    def test_merkene_er_tegnet_som_i_grafen(self, versjon):
        """Ville feilet hvis et merke i steg 15 hadde en klasse grafen ikke
        har, så fargen eller streken ble en annen."""
        side = _side(versjon, f"/aksje/{demo.JUSTERT_I_DEMOEN}")
        grafen = _svg(side)
        for tag, klasse, _ in RADENE:
            if klasse.startswith("signaldag"):
                # Prikkene står i grafen bare de dagene aksjen skilte seg ut,
                # så regelen i stilarket er det som er felles.
                for del_ in klasse.split()[1:]:
                    assert f":where(.side-aksje) .signaldag.{del_}" in STIL, del_
                continue
            assert f'<{tag} class="{klasse}"' in grafen, klasse

    def test_ingen_omvisning_linje_eller_gulstrek(self):
        """Ville feilet hvis steg 15 eller 16 fortsatt tegnet merkene med egne
        spenn som ikke er grafens."""
        femten = "".join(s["html"] for s in omvisning.omvisningen(demo=True, side="aksje") if s["nr"] in (15, 16))
        assert (
            "omvisning-linje" not in femten and "omvisning-gulstrek" not in femten and "omvisning-baand" not in femten
        )


class TestAK15DenGraaSetningen:
    @pytest.mark.parametrize("demo_", [True, False])
    def test_prikkesetningen_er_borte_musa_staar(self, demo_):
        """Spørsmål 9: ville feilet med «Prikkene på kurslinja er …» i steg
        15 eller 16, eller uten setningen om musa (svaret på G7), som står i
        steg 16 etter spørsmål 21."""
        stegene = {s["nr"]: tekst(s["html"]) for s in omvisning.omvisningen(demo=demo_, side="aksje")}
        assert "Prikkene på kurslinja er dagene" not in stegene[15] + stegene[16]
        assert "Før musa over grafen" not in stegene[15]
        assert stegene[16].endswith("Før musa over grafen for å se tallene hver dag.")


# --- E. Dokumentene ----------------------------------------------------------------

PRD = ROT / "_bmad-output" / "planning-artifacts" / "prds" / "prd-G74-lund-osen-2026-09-20"


class TestDokumentene:
    def test_ak13_u157_i_ux_loggen(self):
        """Ville feilet uten U157 om graftittelen."""
        logg = (ROT / "docs" / "ux-logg.md").read_text(encoding="utf-8")
        rad = next((linje for linje in logg.splitlines() if linje.startswith("| U157 |")), "")
        assert "graftittel" in rad.lower() and "8.39" in rad

    def test_ak21_prd(self):
        """Ville feilet med «(sjekk 1)» i FR-202, uten navnene i volumet, eller
        uten fargen i FR-206."""
        prd = (PRD / "prd.md").read_text(encoding="utf-8")
        fr202 = prd.split("#### FR-202", 1)[1].split("#### ", 1)[0]
        assert "50-dagers snitt (Trend)" in fr202 and "(sjekk 1)" not in fr202
        assert "Lyst bånd: vanlig sving (Bevegelse)" in fr202 and "Grense (Interesse)" in fr202
        assert "Vanlig volum" in fr202
        fr206 = prd.split("#### FR-206", 1)[1].split("#### ", 1)[0]
        assert "grønn rund prikk" in fr206 and "rød firkant" in fr206 and "lilla rute" in fr206
        logg = (PRD / "prd-endringslogg.md").read_text(encoding="utf-8").split("Endringer etter 12.11", 1)[1]
        assert "8.39" in logg and "FR-202" in logg and "FR-206" in logg

    def test_ak22_hjelpen(self):
        """Ville feilet hvis hjelpen ikke nevnte de grå merkene, B-raden, den
        mørke streken som vanlig volum eller overskriften på børsometeret."""
        hjelp = (ROT / "docs" / "hjelp.md").read_text(encoding="utf-8")
        baandet = hjelp.split("### Hva er båndet og søylene i kursgrafen?", 1)[1].split("###", 1)[0]
        assert "grå merkene T, B og I" in baandet and "Lyst bånd: vanlig sving (Bevegelse)" in baandet
        assert "«Vanlig volum»" in baandet and "«Grense (Interesse)»" in baandet
        knappene = hjelp.split("### Hva gjør knappene over hovedindeksen?", 1)[1].split("###", 1)[0]
        assert "fram til" in knappene
        justering = hjelp.split("### Hva er en justeringsdag?", 1)[1].split("###", 1)[0]
        assert "demoen har én" in justering.lower() or "i demoen har" in justering.lower()
        boersometeret = hjelp.split("### Hva viser børsometeret?", 1)[1].split("###", 1)[0]
        assert "Overskriften sier hvilke bransjer som steg og falt mest" in boersometeret

    def test_ak23_skjermene(self):
        """Ville feilet uten avsnittet for 8.39 i skjermene, eller med «demoen
        har ingen justeringsdager» (TH20, lagt til 2026-12-11)."""
        skjermene = (ROT / "docs" / "skjermene.md").read_text(encoding="utf-8")
        assert "8.39 Kursgrafen, graftittelen og Børsometeret" in skjermene
        assert "demoen har ingen justeringsdager" not in skjermene

    def test_ak24_designreglene(self):
        """Ville feilet uten linja om «justeringsdag» under «U ved kursen» og
        uten de grå merkene i §5 (TH20, lagt til 2026-12-11)."""
        regler = (ROT / "_bmad-output" / "planning-artifacts" / "designregler.md").read_text(encoding="utf-8")
        u = regler.split("U ved kursen", 1)[1].split("\n\n", 1)[0]
        assert "8.39" in u and "justeringsdag" in u
        assert "grå merkene" in regler
